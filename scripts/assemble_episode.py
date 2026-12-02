#!/usr/bin/env python3
"""Assemble storyboard frames, narration and subtitles into an MP4."""
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EP=ROOT/"production/human-code/episode-001"
BUILD=EP/"build"
SCENES=BUILD/"scenes"
AUDIO=BUILD/"narration.mp3"
VTT=BUILD/"narration.vtt"
OUTPUT=BUILD/"human-code-episode-001.mp4"

def run(cmd):
    print("+", " ".join(str(x) for x in cmd), flush=True)
    subprocess.run(cmd,check=True)

def probe_duration(path):
    result=subprocess.run([
        "ffprobe","-v","error","-show_entries","format=duration",
        "-of","default=noprint_wrappers=1:nokey=1",str(path)
    ],check=True,capture_output=True,text=True)
    return float(result.stdout.strip())

def main():
    for path in (AUDIO,VTT):
        if not path.exists():
            raise SystemExit(f"Missing required file: {path}")
    frames=sorted(SCENES.glob("scene-*.png"))
    if not frames:
        raise SystemExit("No scene images. Run scripts/render_episode.py first.")
    duration=probe_duration(AUDIO)
    per_scene=duration/len(frames)
    concat=BUILD/"scenes.txt"
    with concat.open("w",encoding="utf-8") as f:
        for frame in frames:
            f.write(f"file '{frame.resolve()}'\n")
            f.write(f"duration {per_scene:.4f}\n")
        f.write(f"file '{frames[-1].resolve()}'\n")
    subtitle_path=str(VTT.resolve()).replace("\\","/").replace(":","\\:")
    vf=(
        "scale=1920:1080:force_original_aspect_ratio=decrease,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x0d121e,"
        "fps=30,format=yuv420p,"
        f"subtitles='{subtitle_path}':force_style='FontName=DejaVu Sans,FontSize=22,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H90000000,BorderStyle=1,"
        "Outline=2,Shadow=0,MarginV=48'"
    )
    run([
        "ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),
        "-i",str(AUDIO),"-vf",vf,"-map","0:v:0","-map","1:a:0",
        "-c:v","libx264","-preset","veryfast","-crf","21",
        "-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",
        str(OUTPUT)
    ])
    print(f"Rendered: {OUTPUT} ({duration:.1f}s)")
    print("REVIEW REQUIRED: inspect subtitle timing, pronunciation, facts, audio and thumbnail before publishing.")

if __name__=="__main__":
    main()
