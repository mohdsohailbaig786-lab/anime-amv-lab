# 20:00 heavy-edit script — server-side FFmpeg


Target: 1920x1080, 16:9, 30 fps, 36,000 output frames; stereo 48 kHz. This is an editorial script, not a rendered video. Choose exact shot in/out points and beat times after source verification. Apply a layered treatment throughout, including quieter chapters and credits; heavy does not mean constant flashes or a transition on every beat.


| Time | Chapter | Cut, effects and audio direction |
|---|---|---|
| 00:00–00:45 | Hook | Start on a held eye close-up, accelerate into a burst of silhouettes and title fragments; use a luma reveal, 1–2-frame impact accent, sub hit and a brief dropout before the title settles. |
| 00:45–03:15 | Action AMV | Naruto, JJK and Demon Slayer motion chains; slow the wind-up, speed through travel, land the sharp key pose on a kick. Secondary motion on snares; directional whip blends, selective blur and decaying shake. |
| 03:15–05:30 | Aura/velocity | DBZ, Bleach and Gear 5 reveals; match poses across cuts, animate bloom only on aura layers, leave eyes and faces crisp; layer risers, energy crackle and low-end impacts. |
| 05:30–07:45 | Manga/typography | Halftone panels, iris crops, luma/ink mattes and animated text accents. Use short freeze frames at panel boundaries, blend back into full color, and time page snaps to snares. |
| 07:45–10:30 | Romance/slice-of-life | Violet Evergarden emotional beats; gentle 2.5D pushes, texture overlays, light leaks and matched-object transitions. Keep density through layered movement and captions, preserve dialogue through J/L cuts and music ducking. |
| 10:30–12:30 | Chibi/meme | Gear 5, One Punch Man and Nani/Omae reaction candidates. Snap zoom, freeze captions, asymmetric crops and comic inserts; cut to silence before the punchline, then accent the reaction with Foley. |
| 12:30–15:00 | Cyberpunk/mecha | Edgerunners velocity and HUD overlays; glitch only on intentional accents, brief RGB offset, chopped percussion and electric ambience. No mecha footage is verified; use original mech-interface graphics unless sourced. |
| 15:00–17:00 | Suspense | Death Note and AOT buildup; animate shadows/vignettes and split frames, mask landings behind hard cuts; build a pulse under voice, then remove it ahead of the reveal. |
| 17:00–19:30 | 2.5D finale | Composite prepared foreground, midground and background plates with separate eased drifts; call back to Frieren magic, battle poses and drama reactions, culminating in a beat-locked match-cut run. |
| 19:30–20:00 | Credits | Sync masked credit reveals and layered background drift to the outro; hold readable source cards, keep last card stable, fade both music and picture by 20:00. |


## FFmpeg implementation map
1. Shot manifest: asset ID, source start/end, output frames, segment rates, transition overlap frames, beat anchors, effects, dialogue/music stem and credits. Keep overlap lengths in the timing math, not added on top of 20:00.
2. Normalize intermediates with scale/pad, setsar, fps, setpts and aresample. Preserve dialogue pitch with atempo when needed; isolate untreated dialogue where the visual ramp is aggressive.
3. Build ramps with trimmed subsegments and setpts with eased timing. Test interpolation on line art; use short directional blur only during travel, with no blur on the impact pose. Use crop/overlay keyframes for decaying shake; screen-blend a blurred aura matte and protect faces with masks.
4. Use xfade for short same-direction transitions, hard cuts for matched silhouettes, and maskedmerge or prepared alpha mattes for ink wipes. Use short chromatic offsets only in the digital treatment. Composite 2.5D plates via separately animated overlays. Prerender chapters to keep Actions jobs manageable.
5. Build kick/snare markers from the actual song; keep primary landings on kicks, secondary gestures on snares. Mix dialogue, music, ambience and impacts as separate stems with sidechaincompress/amix; check integrated loudness, true peak and dialogue intelligibility.
6. QA: require exactly 36,000 frames, full chapter boundaries after overlaps, A/V sync, readable credits, no unintended flash clusters, no line doubling or smeared faces on ramps, and a clean 1080p H.264/AAC MP4. Render only after the source and audio manifests are complete.

## Cinematic treatment — all 10 chapters

Apply a filmic contrast curve, per-chapter grade, fine grain and subtle vignette. Protect faces, line art, and text. Use speed ramps with motion blur on travel only, motivated smooth transitions, selective glow and readable typography. Let dialogue and musical phrases breathe; land major poses on kicks and secondary actions on snares. The meme chapter is graded and paced, not pasted raw. These are treatment notes, not a claim that the effects have rendered.

- **Hook**: cool shadows and warm silhouette highlights; a held opening image.
- **Action AMV**: teal-orange action contrast; hold anticipation and land the key pose on the kick.
- **Aura / velocity**: aura-hue contrast with protected skin tones; slower charge into fast travel.
- **Manga / typography**: deep monochrome paper blacks and selective warm ink; let type settle before the reveal.
- **Romance / slice-of-life**: warm pastel highlights and soft cool shadows; breathe through J/L cuts.
- **Chibi / meme**: cohesive warm reaction grade; smooth eyeline matches, dry pause, then punchline Foley.
- **Cyberpunk / mecha**: cyan-magenta neon, preserved black levels and short glitch accents only.
- **Suspense**: desaturated cool shadows and restrained vignette; hold the reveal before the music drop.
- **2.5D finale**: warm/cool magic contrast and eased depth drift; build to kick-locked match cuts.
- **Credits**: soft neutral grade with low grain behind type; stable end card and resolved music fade.
