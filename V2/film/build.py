"""Make the complete music video, or remux already-rendered parts with --mux."""

from pathlib import Path
import sys, os, subprocess, json, math

root = Path(__file__).resolve().parent.parent
os.chdir(root)
music = "华晨宇 - 温暖的房子.mp3"
output = "outputs/原住址 - 温暖的房子 MV（精修版）.mp4"
marks = [0, 49.44, 97.93, 147.29, 196.98, 231.88, 271.27, 295.42, 325.65, 341.557]
parts = ["01b", "02", "03", "04", "05", "06", "07a", "07b", "07c"]
for d in ["work/test", "work/parts", "outputs"]:
    Path(d).mkdir(parents=True, exist_ok=True)


def run(*cmd):
    subprocess.run([str(v) for v in cmd], check=True)


if "--analysis" in sys.argv:
    run(
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        music,
        "-vn",
        "-ac",
        1,
        "-ar",
        12000,
        "-f",
        "f32le",
        "work/music.raw",
    )
    run(sys.executable, "film/audio.py")
items = ["ffconcat version 1.0"]
for p, a, b in zip(parts, marks, marks[1:]):
    start, end = math.ceil(a * 24), math.ceil(b * 24)
    name = "work/parts/" + p + ".mp4"
    if "--mux" not in sys.argv and ("--part" not in sys.argv or sys.argv[sys.argv.index("--part") + 1] == p):
        run(sys.executable, "film/movie.py", "render", start, end, p)
    info = json.loads(
        subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", name])
    )
    st = info["streams"][0]
    assert (int(st["nb_frames"]), st["width"], st["height"], st["r_frame_rate"]) == (
        end - start,
        1920,
        1080,
        "24/1",
    ), p
    items.extend(["file '" + p + ".mp4'", f"duration {(end - start) / 24:.8f}"])
Path("work/parts/cuts.ffconcat").write_text("\n".join(items) + "\n", encoding="ascii")
run(
    "ffmpeg",
    "-y",
    "-v",
    "warning",
    "-f",
    "concat",
    "-safe",
    0,
    "-i",
    "work/parts/cuts.ffconcat",
    "-i",
    music,
    "-map",
    "0:v:0",
    "-map",
    "1:a:0",
    "-map_metadata",
    -1,
    "-c:v",
    "copy",
    "-c:a",
    "aac",
    "-b:a",
    "256k",
    "-ar",
    48000,
    "-metadata",
    "title=原住址｜温暖的房子 · 精修版",
    "-metadata",
    "comment=虚构动画短片。歌曲《温暖的房子》由华晨宇作曲、演唱，吕易秋作词。",
    "-movflags",
    "+faststart",
    "-video_track_timescale",
    24000,
    output,
)
print(Path(output).resolve())
