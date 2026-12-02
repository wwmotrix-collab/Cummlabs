#!/usr/bin/env python3
"""Assemble vertical doodle scenes, narration and subtitles into a short MP4."""
import subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; EP=ROOT/"production/human-code/episode-002"; BUILD=EP/"build"
def run(cmd): print("+"," ".join(map(str,cmd)),flush=True); subprocess.run(cmd,check=True)
def duration(p):
 r=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(p)],check=True,capture_output=True,text=True); return float(r.stdout.strip())
def main():
 audio=BUILD/"narration.mp3"; srt=BUILD/"narration.srt"; frames=sorted((BUILD/"scenes").glob("scene-*.png"))
 if not audio.exists() or not srt.exists() or len(frames)!=6: raise SystemExit("Missing audio/subtitles or six scene images")
 total=duration(audio); per=total/len(frames); segments=BUILD/"segments"; segments.mkdir(exist_ok=True); paths=[]
 for i,frame in enumerate(frames,1):
  seg=segments/f"segment-{i:02d}.mp4"; frames_count=max(1,round(per*30))
  vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0007,1.035)':d={frames_count}:s=1080x1920:fps=30,format=yuv420p"
  run(["ffmpeg","-y","-loop","1","-framerate","30","-i",str(frame),"-t",f"{per:.3f}","-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","23",str(seg)])
  paths.append(seg)
 concat=BUILD/"segments.txt"
 concat.write_text("".join(f"file '{p.resolve()}'\n" for p in paths),encoding="utf-8")
 sub=str(srt.resolve()).replace("\\","/").replace(":","\\:")
 vf=f"subtitles='{sub}':force_style='FontName=DejaVu Sans,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H90000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=170'"
 out=BUILD/"human-code-economica-episode-002.mp4"
 run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-i",str(audio),"-vf",vf,"-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast","-crf","22","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",str(out)])
 print(f"Rendered {out} ({total:.1f}s); human review required")
if __name__=="__main__": main()
