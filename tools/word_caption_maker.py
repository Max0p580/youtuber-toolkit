#!/usr/bin/env python3
"""Make word-highlight ASS captions from plain text (inspired by ShortGPT/WhisperX ideas, original code)."""
import argparse
def ts(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60
    return f"{h}:{m:02d}:{sec:05.2f}"
p=argparse.ArgumentParser(); p.add_argument("text"); p.add_argument("--wps",type=float,default=2.5); p.add_argument("--out",default="captions.ass")
a=p.parse_args(); words=a.text.split(); dur=1/a.wps
lines=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","[V4+ Styles]","Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding","Style: Default,Arial,72,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,0,2,60,60,300,1","[Events]","Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
for i in range(0,len(words),4):
    chunk=words[i:i+4]
    for j,w in enumerate(chunk):
        start=(i+j)*dur; end=start+dur
        txt=" ".join((f"{{\\c&H00FFFF&}}{x}{{\\c&HFFFFFF&}}" if k==j else x) for k,x in enumerate(chunk))
        lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Default,,0,0,0,,{txt}")
open(a.out,"w").write("\n".join(lines)+"\n"); print(f"Wrote {a.out} ({len(words)} words)")
