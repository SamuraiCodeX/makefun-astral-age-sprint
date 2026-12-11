#!/usr/bin/env python3
"""Build script for the Astral Age Sprint entry (make.fun).

"Astral Age" — pilot for an 80s New Age space magic fantasy series.
Original character: a hooded traveller in a violet cloak with silver
star embroidery. Original visuals, original sound, nothing borrowed.

How the video was made
-----------------------
1. Three ~10 second vertical clips were generated with the media
   pipeline (each clip is one shot of the pilot; prompts below).
   Clip 1 opens on the traveller, clip 2 is the crystal garden,
   clip 3 closes with the traveller remembered by the end.
2. This script assembles the three clips into video.mp4
   (1080x1920, H.264 + AAC, 30 seconds) and builds keyframes.jpg
   with the exact commands from the competition RULES.txt.

Clip prompts (verbatim, as given to the video generator)
--------------------------------------------------------
CLIP 1 — opening:
"Vertical 9:16 video, 1080x1920. Opening shot of an 80s New Age
space magic fantasy series pilot. An original hooded traveller in
a flowing violet cloak with silver star embroidery stands on a
glowing crystal ridge under a huge ringed planet and two moons,
pastel nebula sky in pink, violet and teal, soft glowing stars
drifting. The traveller slowly turns toward camera and raises a
small glowing orb that lights up a star map. Dreamy 1980s fantasy
film look, soft glow, gentle camera drift, no text, no real people,
no borrowed characters."

CLIP 2 — crystal garden:
"Vertical 9:16 video, 1080x1920. Same original hooded traveller in
the flowing violet cloak with silver star embroidery, same 80s New
Age space magic fantasy series. The traveller walks through a
floating garden of luminous crystal trees and drifting glowing
runes, and waves a hand to cast a spell that lights a path of small
stars across a violet nebula sky. Dreamy 1980s fantasy film look,
soft glow, gentle camera drift following the traveller, no text,
no real people, no borrowed characters."

CLIP 3 — ending:
"Vertical 9:16 video, 1080x1920. Same original hooded traveller in
the flowing violet cloak with silver star embroidery, same 80s New
Age space magic fantasy series. Final shot: the traveller stands
at the edge of a starlit cliff and holds the glowing orb up high
as a constellation forms the shape of a key in the sky, then the
traveller turns back to look at the camera with a slight warm
smile. Dreamy 1980s fantasy film look, soft glow, slow gentle
camera movement, no text, no real people, no borrowed characters."

Assembly (ffmpeg, run from the repository root)
----------------------------------------------
ffmpeg -i clips/clip1.mp4 -i clips/clip2.mp4 -i clips/clip3.mp4 \
  -filter_complex "[0:v]scale=1080:1920[v0];[1:v]scale=1080:1920[v1]; \
  [2:v]scale=1080:1920[v2]; \
  [v0][0:a][v1][1:a][v2][2:a]concat=n=3:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 20 \
  -pix_fmt yuv420p -r 24 -c:a aac -b:a 128k -movflags +faststart \
  video.mp4

Sound: each generated clip already carries its own original ambient
audio track (RMS about -24 dB), so no extra music was added and no
existing music was used.

Size note (added by the main session before submit): the first
assembly came out at 30.9 MB, above GitHub's 25 MB web-upload limit,
so video.mp4 was re-encoded with the same resolution and length
(ffmpeg -c:v libx264 -crf 26 -c:a aac -b:a 96k) to 15.2 MB, and
keyframes.jpg was regenerated from the re-encoded video with the
exact commands below. The re-encode changes only the bitrate, not
the shots, the stills or the runtime.

Keyframes (exact commands from RULES.txt, run from the root)
------------------------------------------------------------
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" \
  -frames:v 1 -q:v 3 keyframes.jpg

Usage: python3 build_video.py
  Expects clips/clip1.mp4, clips/clip2.mp4, clips/clip3.mp4 in this
  directory (the generated clips; not committed to the repository).
  Writes video.mp4 and keyframes.jpg, then removes still-*.png.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLIPS = [ROOT / "clips" / f"clip{i}.mp4" for i in (1, 2, 3)]
# The media pipeline writes long generated filenames; prepare_clips()
# normalises them to clips/clip1.mp4, clip2.mp4, clip3.mp4 first.
SOURCE_GLOBS = [
    "media-generation-clip1-*.mp4",
    "media-generation-clip2-*.mp4",
    "media-generation-clip3-*.mp4",
]

CLIP_PROMPTS = {
    1: "Vertical 9:16 video, 1080x1920. Opening shot of an 80s New Age "
       "space magic fantasy series pilot. An original hooded traveller in "
       "a flowing violet cloak with silver star embroidery stands on a "
       "glowing crystal ridge under a huge ringed planet and two moons, "
       "pastel nebula sky in pink, violet and teal, soft glowing stars "
       "drifting. The traveller slowly turns toward camera and raises a "
       "small glowing orb that lights up a star map. Dreamy 1980s fantasy "
       "film look, soft glow, gentle camera drift, no text, no real people, "
       "no borrowed characters.",
    2: "Vertical 9:16 video, 1080x1920. Same original hooded traveller in "
       "the flowing violet cloak with silver star embroidery, same 80s New "
       "Age space magic fantasy series. The traveller walks through a "
       "floating garden of luminous crystal trees and drifting glowing "
       "runes, and waves a hand to cast a spell that lights a path of small "
       "stars across a violet nebula sky. Dreamy 1980s fantasy film look, "
       "soft glow, gentle camera drift following the traveller, no text, "
       "no real people, no borrowed characters.",
    3: "Vertical 9:16 video, 1080x1920. Same original hooded traveller in "
       "the flowing violet cloak with silver star embroidery, same 80s New "
       "Age space magic fantasy series. Final shot: the traveller stands "
       "at the edge of a starlit cliff and holds the glowing orb up high "
       "as a constellation forms the shape of a key in the sky, then the "
       "traveller turns back to look at the camera with a slight warm "
       "smile. Dreamy 1980s fantasy film look, soft glow, slow gentle "
       "camera movement, no text, no real people, no borrowed characters.",
}


def run(cmd, **kwargs):
    print("+", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True, **kwargs)


def prepare_clips():
    """Normalise the media pipeline's long filenames to clip1/2/3.mp4."""
    import shutil

    clips_dir = ROOT / "clips"
    for target, pattern in zip(CLIPS, SOURCE_GLOBS):
        if target.is_file():
            continue
        matches = sorted(clips_dir.glob(pattern))
        if not matches:
            sys.exit(f"missing clip matching {pattern} in {clips_dir}")
        shutil.copyfile(matches[0], target)
        print(f"prepared {target.name} from {matches[0].name}")


def assemble():
    for clip in CLIPS:
        if not clip.is_file():
            sys.exit(f"missing clip: {clip} (generate the 3 clips first)")
    filt = (
        "[0:v]scale=1080:1920[v0];[1:v]scale=1080:1920[v1];"
        "[2:v]scale=1080:1920[v2];"
        "[v0][0:a][v1][1:a][v2][2:a]concat=n=3:v=1:a=1[v][a]"
    )
    run([
        "ffmpeg", "-v", "error", "-y",
        "-i", str(CLIPS[0]), "-i", str(CLIPS[1]), "-i", str(CLIPS[2]),
        "-filter_complex", filt,
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", "24",
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        str(ROOT / "video.mp4"),
    ])
    print("wrote video.mp4")


def keyframes():
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(ROOT / "video.mp4")],
        check=True, capture_output=True, text=True,
    )
    duration = float(out.stdout.strip())
    for i in range(8):
        t = (i + 0.5) * duration / 8
        run([
            "ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}",
            "-i", str(ROOT / "video.mp4"), "-frames:v", "1",
            "-vf", "scale=248:441:force_original_aspect_ratio=decrease,"
                   "pad=248:441:(ow-iw)/2:(oh-ih)/2:black",
            str(ROOT / f"still-{i}.png"),
        ])
    run([
        "ffmpeg", "-v", "error", "-y",
        "-i", str(ROOT / "still-%d.png"),
        "-vf", "tile=4x2:padding=4:color=black",
        "-frames:v", "1", "-q:v", "3",
        str(ROOT / "keyframes.jpg"),
    ])
    for i in range(8):
        (ROOT / f"still-{i}.png").unlink(missing_ok=True)
    print("wrote keyframes.jpg")


if __name__ == "__main__":
    print("clip prompts used:")
    for n, prompt in CLIP_PROMPTS.items():
        print(f"--- clip {n} ---\n{prompt}\n")
    prepare_clips()
    assemble()
    keyframes()
    print("done: video.mp4 + keyframes.jpg")
