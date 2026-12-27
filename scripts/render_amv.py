import json, pathlib, subprocess, sys, tempfile
from urllib.parse import urlparse

DURATIONS = [45, 150, 135, 135, 165, 120, 150, 120, 150, 30]
FILTERS = [
    "eq=contrast=1.12:saturation=1.15,unsharp=5:5:0.6",
    "eq=contrast=1.16:saturation=1.1,unsharp=5:5:0.5",
    "eq=brightness=0.03:saturation=1.34",
    "hue=s=0,eq=contrast=1.4",
    "eq=contrast=0.96:saturation=0.86,colorbalance=rs=.06:bs=-.04",
    "eq=contrast=1.12:saturation=1.3",
    "chromashift=cbh=4:crh=-4,eq=contrast=1.1:saturation=1.25",
    "eq=brightness=-0.07:saturation=0.62,vignette",
    "zoompan=z='1.015+0.028*on/(on+120)':d=1:s=1920x1080:fps=30,unsharp=5:5:0.4",
    "eq=brightness=-0.09:saturation=0.7",
]


def run(*args):
    subprocess.run(args, check=True)


def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)
    ]))


def validate(plan):
    assets = plan["assets"]
    chapters = plan["chapters"]
    if len(chapters) != 10:
        raise ValueError("Plan needs ten ordered chapter entries")
    cursor = 0
    for duration, chapter in zip(DURATIONS, chapters):
        if (chapter["start_seconds"], chapter["end_seconds"], chapter["frames"]) != (cursor, cursor + duration, 30 * duration):
            raise ValueError("Chapter boundary or frame count differs from the edit script")
        cursor += duration
    print(f"Chapter timing valid: {len(chapters)} chapters, {cursor} seconds, {30 * cursor} frames")
    for kind, target in {"scene": 24, "song": 16, "meme": 4}.items():
        entries = [a for a in assets.values() if a["kind"] == kind and a.get("verified") is True]
        if len({a["url"] for a in entries}) != target:
            raise ValueError(f"Need {target} unique verified {kind} URLs; found {len({a['url'] for a in entries})}")
    for a in assets.values():
        u = urlparse(a["url"])
        if u.scheme != "https" or u.netloc != "archive.org" or not u.path.startswith("/download/"):
            raise ValueError("Use explicit Internet Archive HTTPS download URLs")
    if any(a.get("verified") is not True for a in assets.values()):
        raise ValueError("Unverified assets cannot enter the edit")
    used = set()
    for duration, chapter in zip(DURATIONS, chapters):
        if sum(s["frames"] for s in chapter["shots"]) != 30 * duration:
            raise ValueError("Shot lengths must equal chapter duration at 30 fps")
        for shot in chapter["shots"]:
            key = shot["source"]
            used.add(key)
            if assets[key]["kind"] not in {"scene", "meme"} or type(shot["frames"]) != int or shot["frames"] < 12 or shot["start"] < 0 or not 0.5 <= shot.get("rate", 1) <= 2:
                raise ValueError("Invalid shot or retime")
        for cue in chapter["music"]:
            key = cue["source"]
            used.add(key)
            if assets[key]["kind"] != "song" or not 0 <= cue["at"] < duration or cue["start"] < 0 or not 0 < cue["length"] <= duration - cue["at"]:
                raise ValueError("Invalid music cue")
    if used != set(assets):
        raise ValueError("Every manifest asset must be used in the edit")
    return assets, chapters


def concat(paths, out):
    listing = out.with_suffix(".txt")
    listing.write_text("".join(f"file '{p}'\n" for p in paths))
    run("ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(out))


def main():
    assets, chapters = validate(json.loads(pathlib.Path(sys.argv[1]).read_text()))
    if "--validate-only" in sys.argv:
        return
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp)
        media = {}
        parts = []
        offsets = {}
        for i, (key, asset) in enumerate(assets.items()):
            p = base / f"source{i}"
            window = asset.get("remote_window")
            offsets[key] = 0
            if window is not None:
                lo, hi = window
                if not (0 <= lo < hi and hi - lo <= 300):
                    raise ValueError(f"Invalid remote seek window: {key}")
                p = p.with_suffix(".mp4")
                subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-rw_timeout", "30000000", "-protocol_whitelist", "https,tls,tcp", "-ss", str(lo), "-i", asset["url"], "-t", str(hi-lo), "-map", "0:v:0", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(p)], check=True, timeout=600)
                offsets[key] = lo
            else:
                run("curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https", "--retry", "1", "--max-time", ("900" if key == "tanjiro-nezuko-daki" else "240"), "--max-filesize", ("1300000000" if key == "tanjiro-nezuko-daki" else "800000000"), "-o", str(p), asset["url"])
            streams = probe(p)["streams"]
            if asset["kind"] in {"scene", "meme"} and not any(s["codec_type"] == "video" and s.get("height", 0) >= 720 for s in streams):
                raise ValueError(f"Video quality gate failed: {key}")
            if asset["kind"] == "song" and not any(s["codec_type"] == "audio" for s in streams):
                raise ValueError(f"No audio stream: {key}")
            media[key] = p
        for i, (chapter, duration) in enumerate(zip(chapters, DURATIONS)):
            clips = []
            for j, s in enumerate(chapter["shots"]):
                p = base / f"shot{i}-{j}.mp4"
                n = s["frames"]
                rate = s.get("rate", 1)
                tail = max(0, (n-3)/30)
                treatment = FILTERS[i] + ",noise=alls=3:allf=t,vignette=PI/7"
                if s.get("impact"):
                    treatment += ",eq=contrast=1.18:enable='lt(t,0.075)'"
                vf = f"setpts=(PTS-STARTPTS)/{rate},scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,{treatment},tpad=stop_mode=clone:stop_duration=1,fade=in:d=0.06,fade=out:st={tail}:d=0.07,format=yuv420p"
                run("ffmpeg", "-v", "error", "-ss", str(s["start"]-offsets[s["source"]]), "-i", str(media[s["source"]]), "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(p))
                clips.append(p)
            vid = base / f"video{i}.mp4"
            concat(clips, vid)
            args = ["ffmpeg", "-v", "error", "-i", str(vid), "-f", "lavfi", "-t", str(duration), "-i", "anullsrc=r=48000:cl=stereo"]
            graph = []
            for j, cue in enumerate(chapter["music"]):
                args += ["-ss", str(cue["start"]), "-t", str(cue["length"]), "-i", str(media[cue["source"]])]
                graph.append(f"[{j+2}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.12,afade=t=out:st={max(0,cue['length']-.3)}:d=0.3,volume=0.75,adelay={int(cue['at']*1000)}:all=1[a{j}]")
            graph.append("[1:a]"+"".join(f"[a{j}]" for j in range(len(chapter["music"])))+f"amix=inputs={1+len(chapter['music'])}:duration=first:normalize=0,alimiter=limit=0.9[a]")
            part = base / f"chapter{i}.mp4"
            run(*args, "-filter_complex", ";".join(graph), "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(duration), str(part))
            parts.append(part)
        out = pathlib.Path("anime-amv.mp4").resolve()
        concat(parts, out)
        data = probe(out)
        video = next(s for s in data["streams"] if s["codec_type"] == "video")
        if (video["width"], video["height"]) != (1920,1080) or abs(float(data["format"]["duration"]) - 1200) > 0.25:
            raise ValueError("Final resolution or duration failed validation")


if __name__ == "__main__":
    main()
