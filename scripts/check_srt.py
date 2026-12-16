#!/usr/bin/env python3
"""Validate single-line Chinese SRT; allow numeric decimals and technical hyphens."""
import re, argparse
from pathlib import Path

def ms(s):
    h,m,sec,frac=map(int,re.split('[:,]',s)); return ((h*60+m)*60+sec)*1000+frac

def read_srt(path):
    blocks=re.split(r'\n\s*\n',Path(path).read_text(encoding='utf-8-sig').strip())
    result=[]; previous=0
    for i,b in enumerate(blocks,1):
        lines=b.splitlines()
        if len(lines)!=3 or lines[0]!=str(i): raise ValueError(f'Cue {i}: require index, time, exactly one text line')
        match=re.fullmatch(r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})',lines[1])
        if not match: raise ValueError(f'Cue {i}: invalid timestamp')
        start,end=map(ms,match.groups()); text=lines[2]
        if start<previous or end<=start: raise ValueError(f'Cue {i}: overlapping or nonpositive duration')
        if re.search(r'[，。！？；：、…“”‘’《》,.!?;:]',re.sub(r'(?<=\d)\.(?=\d)','',text)):
            raise ValueError(f'Cue {i}: punctuation')
        previous=end; result.append((start,end,text))
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('srt'); p.add_argument('--duration',type=float,default=50); a=p.parse_args()
    cues=read_srt(a.srt)
    if cues[-1][1]>a.duration*1000+1: raise SystemExit('Subtitle beyond video')
    print(f'PASS {len(cues)} cues; ends at {cues[-1][1]/1000:.3f}s; visually inspect width separately')
