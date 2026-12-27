# Verified scene leads — hunter A
















| Slot | Anime | Scene | ffprobe frame size | Media | Evidence |
|---|---|---|---|---|---|
| AOT-ALT-02 | Attack on Titan | Levi vs. Zeke, round 2 (separate encounter from round 1; substitute for an open AoT slot) | 1920×1080 | [Archive MP4](https://archive.org/download/attack-on-titan-levi-vs-zeke-the-beast-titan/Attack%20On%20Titan%20Levi%20Vs%20Zeke%20(The%20Beast%20Titan)%20Round%202.ia.mp4) | [ffprobe rerun](../../actions/runs/52140674171), job `levi-zeke-round-2` |
| DS-DAKI-01 | Demon Slayer | Tanjiro & Nezuko vs. Daki (source is a longer cut; select the fight segment during edit) | 1920×1080 | [Archive MP4](https://archive.org/download/tanjiro-vs-daki/tanjiro%20vs%20daki.mp4) | [ffprobe run](../../actions/runs/52140674171), job `tanjiro-nezuko-daki` |




## Trailer and opening substitutes




Five proposed slot assignments; ALT rows are backups, not extra slots. Dimensions verified by ffprobe; exact highlight footage and cut timestamps have not been reviewed.




| Slot | Anime | Scene | ffprobe frame size | Media | Evidence |
|---|---|---|---|---|---|
| JJK-GOJO | Jujutsu Kaisen | Season 1 official trailer — trailer substitute; Gojo/Hollow Purple timestamp not verified | 1280×720 | [Archive file](https://archive.org/download/jujutsu-kaisen-official-trailer/JUJUTSU%20KAISEN%20_%20OFFICIAL%20TRAILER.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `jjk-s1-trailer` |
| ALT-JJK-01 | Jujutsu Kaisen | The Culling Game official trailer — alternate trailer; do not count as a second slot | 1920×1080 | [Archive file](https://archive.org/download/jujutsu-kaisen-the-culling-game-official-trailer-crunchyroll-1080p/JUJUTSU%20KAISEN%20The%20Culling%20Game%20_%20Official%20Trailer%20_%20Crunchyroll_1080p.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `jjk-culling` |
| AOT-EREN-MIKASA | Attack on Titan | Final Season official trailer — trailer substitute; exact Eren/Mikasa cut not verified | 1920×1080 | [Archive file](https://archive.org/download/attack-on-titan-season-4-final-season-official-trailer-1080p-online-video-cutter.com/Attack%20on%20Titan%20Season%204%20(Final%20Season)%20-%20Official%20Trailer_1080p%20(online-video-cutter.com).mp4) | [Run 52145612525](../../actions/runs/52145612525), job `aot-final-trailer` |
| ALT-DN-OP1 | Death Note | Creditless OP1 — opening alternate, not the confrontation | 1920×1080 | [Archive file](https://archive.org/download/death-note-nc-op-1-2-bdrip-1080p/Death%20Note%20NCOP1%20BDRIP%201080p.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `death-note-op1` |
| ALT-DN-OP2 | Death Note | Creditless OP2 — opening alternate, not the confrontation | 1920×1080 | [Archive file](https://archive.org/download/death-note-nc-op-1-2-bdrip-1080p/Death%20Note%20NCOP2%20BDRIP%201080p.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `death-note-op2` |
| DN-LIGHT-L | Death Note | Crunchyroll anime trailer — trailer substitute, not a verified standalone confrontation | 1920×1080 | [Archive file](https://archive.org/download/death-note-official-trailer-crunchyroll-1080p/Death%20Note%20OFFICIAL%20TRAILER%20-%20Crunchyroll%20(1080p).ia.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `death-note-trailer` |
| OPM-SAITAMA | One Punch Man | Season 1 opening excerpt (17.8 seconds) — opening substitute, not a full fight | 1920×1080 | [Archive file](https://archive.org/download/one-punch-man-opening-one-punch-the-hero-season-1/One%20Punch%20Man%20-%20Opening%20%5BONE%20PUNCH%20-%20THE%20HERO!!%5D%20Season%201.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `opm-op1` |
| FRIEREN-01 | Frieren | Season 2 official trailer — trailer substitute, not the clone fight | 1920×1080 | [Archive file](https://archive.org/download/frieren-beyond-journey-s-end-season-2-official-trailer/Frieren_%20Beyond%20Journey_s%20End%20Season%202%20_%20OFFICIAL%20TRAILER.mp4) | [Run 52145612525](../../actions/runs/52145612525), job `frieren-s2-trailer` |


## Source-time preview windows (FFmpeg frame review)


[Extraction run 52146712839](../../actions/runs/52146712839) completed all eight files. Frames were sampled every four seconds (every second for OPM). These are approximate source-time trim windows for a first scrub, not frame-accurate in/out points or proof every shot in a window is continuous.


| Source job | Preview window | What the extracted frames show |
|---|---|---|
| jjk-s1-trailer | 00:46–00:54 | Blue-toned combat/energy shot and debris; possible Gojo glimpse around 00:48, not confirmed as Hollow Purple. |
| jjk-culling | 01:22–01:26 | White-uniformed fighter lunges; use as a combat insert, not a verified Gojo shot. |
| aot-final-trailer | 01:18–01:27; alternate 01:50–01:54 | Golden transformation and fiery Titan battle imagery; separate roaring Titan close-up at the second window. Not verified as the Rumbling or a specific Mikasa shot. |
| death-note-trailer | 01:10–01:22 | Light and L juxtaposed near 01:12, followed by L eye and face close-ups; trailer montage, not their meeting. |
| death-note-op1 | 00:24–00:34 | Red apple into Light imagery; opening montage backup. |
| death-note-op2 | 00:18–00:25 | L crouched in a neon frame, then a blue-toned cut; opening montage backup. |
| opm-op1 | 00:06–00:09 | Saitama reveal and forward punch around 00:07–00:08; strongest clean action insert in the excerpt. Not Boros footage. |
| frieren-s2-trailer | 00:22–00:34 | Frieren in the forest around 00:24, followed by warm and cool close-ups; not the clone fight. |

## Preview windows for B-UP-01/02/03

Remote FFmpeg input seeks only (no full-file download). [Coarse pass](../../actions/runs/52147713589) located the action; [30-second refinement](../../actions/runs/52148485524) sampled the windows below. Times are relative to these exact Archive files. These are suggested scrub ranges, not the full fight boundaries or frame-accurate edits; the longer compilations cut away from the action.

| ID | Fight | Approximate preview window | What the frames show |
|---|---|---|---|
| B-UP-01 | [Ichigo vs. Byakuya](https://archive.org/metadata/329149893-637223131494688-2639289690915939514-n_202302) | **00:09:30–00:11:30**; setup **00:01:30–00:02:30** | Pink blade arena and wounded Ichigo at 09:30–10:00; winged white aura at 10:30–11:00; cut back to Ichigo under blue sky by 11:30. |
| B-UP-02 | [Luffy vs. Lucci](https://archive.org/metadata/luffyvslucci) | **01:34:00–01:36:30**; late burst **01:38:00–01:39:30** | Transformed Luffy and leopard-form Lucci in combat; Luffy attacking amid white speed lines around 01:36:00. There is a ship cutaway around 01:37:00. |
| B-UP-03 | [Zoro vs. King](https://archive.org/metadata/z-v-k) | **01:00:00–01:04:30**; strongest insert **01:03:00–01:04:00** | Sword clash at 01:00:00; fiery attack around 01:03:00 and green slash around 01:03:30–01:04:00. The following samples move into aftermath. |
