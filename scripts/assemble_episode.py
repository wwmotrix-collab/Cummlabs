#!/usr/bin/env python3
"""Assemble optional licensed B-roll or original graphics, narration and subtitles into MP4."""
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EP=ROOT/"production/human-code/episode-001"
BUILD=EP/"build"
SCENES=BUILD/"scenes"
STOCK=EP/"assets/stock"
AUDIO=BUILD/"narration.mp3"
SRT=BUILD/"narration.srt"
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
    for path in (AUDIO,SRT):
        if not path.exists():
            raise SystemExit(f"Missing required file: {path}")
    frames=sorted(SCENES.glob("scene-*.png"))
    if not frames:
        raise SystemExit("No scene images. Run scripts/render_episode.py first.")
    duration=probe_duration(AUDIO)
    per_scene=duration/len(frames)
    segments=BUILD/"segments"
    segments.mkdir(parents=True,exist_ok=True)
    segment_paths=[]
    for index,frame in enumerate(frames, start=1):
        clip=STOCK/f"scene-{index:02d}.mp4"
        segment=segments/f"segment-{index:02d}.mp4"
        common=["-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
                "-an","-c:v","libx264","-preset","veryfast","-crf","22","-t",f"{per_scene:.3f}"]
        if clip.exists():
            run(["ffmpeg","-y","-stream_loop","-1","-i",str(clip),*common,str(segment)])
            print(f"Scene {index:02d}: using optional stock B-roll {clip.name}")
        else:
            run(["ffmpeg","-y","-loop","1","-framerate","30","-i",str(frame),*common,str(segment)])
            print(f"Scene {index:02d}: using original motion-graphic card")
        segment_paths.append(segment)
    concat=BUILD/"segments.txt"
    with concat.open("w",encoding="utf-8") as f:
        for segment in segment_paths:
            f.write(f"file '{segment.resolve()}'\\n")
    subtitle_path=str(SRT.resolve()).replace("\\\\","/").replace(":","\\\\:")
    vf=(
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
    print("REVIEW REQUIRED: inspect subtitle timing, pronunciation, facts, audio, stock licenses and thumbnail before publishing.")

if __name__=="__main__":
    main()
