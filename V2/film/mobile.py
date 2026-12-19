"""Encode the sharing copy from the finished HD picture and the original music."""

from pathlib import Path
import subprocess
import os

root = Path(__file__).resolve().parent.parent
os.chdir(root)
video = "outputs/原住址 - 温暖的房子 MV（精修版）.mp4"
mobile = "outputs/原住址 - 温暖的房子 MV（精修轻量版）.mp4"
subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-y",
        "-i",
        video,
        "-i",
        "华晨宇 - 温暖的房子.mp3",
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-vf",
        "scale=1280:-2:flags=lanczos",
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p7",
        "-tune",
        "hq",
        "-multipass",
        "fullres",
        "-rc",
        "vbr",
        "-b:v",
        "1980k",
        "-maxrate",
        "3500k",
        "-bufsize",
        "6000k",
        "-rc-lookahead",
        "32",
        "-spatial_aq",
        "1",
        "-g",
        "72",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-movflags",
        "+faststart",
        mobile,
    ],
    check=True,
)
