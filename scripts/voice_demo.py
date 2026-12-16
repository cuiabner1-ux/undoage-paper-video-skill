#!/usr/bin/env python3
"""Offline timing demo only. Requires espeak and ffmpeg/ffprobe; not neural narration."""
import argparse, subprocess as sp, tempfile, wave, math, re
from pathlib import Path
from check_srt import read_srt

def run(args): sp.run(args,check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
def spoken(s):
    s=s.replace('Omega-3','欧米伽三').replace('Heliyon','赫利昂')
    return re.sub(r'\d+(?:\.\d+)?',lambda m: ''.join('零一二三四五六七八九'[int(c)] if c.isdigit() else '点' for c in m.group()),s)
def main():
    p=argparse.ArgumentParser(); p.add_argument('srt'); p.add_argument('output'); p.add_argument('--duration',type=float,default=50); a=p.parse_args()
    cues=read_srt(a.srt); sr=24000; total=round(a.duration*sr); audio=bytearray(total*2)
    if cues[-1][1]>a.duration*1000: raise ValueError('cue exceeds duration')
    with tempfile.TemporaryDirectory() as d:
        for i,(start,end,text) in enumerate(cues):
            raw=Path(d)/f'{i}.wav'; fitted=Path(d)/f'{i}.pcm'
            run(['espeak','-v','zh+f3','-s','185','-w',str(raw),spoken(text)])
            with wave.open(str(raw)) as w: actual=w.getnframes()/w.getframerate()
            window=(end-start)/1000; ratio=max(1,actual/max(.1,window-.07)); factors=[]
            while ratio>2: factors.append(2); ratio/=2
            factors.append(ratio)
            filt=','.join(f'atempo={x:.5f}' for x in factors)
            run(['ffmpeg','-y','-i',str(raw),'-af',filt,'-ar',str(sr),'-ac','1','-f','s16le',str(fitted)])
            b=fitted.read_bytes()[:round(window*sr)*2]; offset=round(start/1000*sr)*2; audio[offset:offset+len(b)]=b
    with wave.open(a.output,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(audio)
    print('Generated offline timing demo, not final voice:',a.output)
if __name__=='__main__': main()
