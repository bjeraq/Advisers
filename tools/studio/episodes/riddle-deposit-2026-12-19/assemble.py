#!/usr/bin/env python3
"""Ep38 deposit riddle assembly (local, 0 credits). Based on ep29 assemble.py + music/SFX (rules: no silent reel).
usage: assemble.py <intone.mp4> <cutA_end> <cutD_start> <sounds_dir>  -> build/riddle38_draft720.mp4
A = intone[0:cutA_end] + question overlay; B = options screen + line 02; C = 5s countdown; D = intone[cutD_start:] + closing overlay.
Voices stay at their own level; music under (-20 dB), whoosh into options, ticks under countdown, pop on closing."""
import os, sys, subprocess, json
D=os.path.dirname(os.path.abspath(__file__)); B=f'{D}/build'
src,a_end,d_start,S=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
sys.path.insert(0,os.path.join(D,'../..'))
from soundmix import mix
V="-r 30 -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -ac 2"
def run(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}",shell=True))
SC="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30"
run(f"ffmpeg -v error -y -i {src} -i {B}/ov_question.png -t {a_end} -filter_complex \"[0:v]{SC}[v];[v][1:v]overlay=0:0\" {V} {B}/sA.mp4")
run(f"ffmpeg -v error -y -ss {d_start} -i {src} -i {B}/ov_closing.png -filter_complex \"[0:v]{SC}[v];[v][1:v]overlay=0:0\" {V} {B}/sD.mp4")
run(f"ffmpeg -v error -y -loop 1 -i {B}/options_full.png -i {D}/lines/02.mp3 -filter_complex \"[1:a]apad=pad_dur=0.4[a]\" -map 0:v -map \"[a]\" -shortest -vf fps=30 {V} {B}/sB.mp4")
open(f'{B}/cd.txt','w').write(''.join(f"file '{B}/cd_{k}.png'\nduration 1\n" for k in range(5,0,-1))+f"file '{B}/cd_1.png'\n")
run(f"ffmpeg -v error -y -f concat -safe 0 -i {B}/cd.txt -f lavfi -t 5 -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -vf fps=30,format=yuv420p -t 5 {V} {B}/sC.mp4")
open(f'{B}/all.txt','w').write(''.join(f"file '{B}/s{x}.mp4'\n" for x in 'ABCD'))
run(f"ffmpeg -v error -y -f concat -safe 0 -i {B}/all.txt -c copy {B}/voice_only.mp4")
tA,tB,tC=dur(f'{B}/sA.mp4'),dur(f'{B}/sB.mp4'),5.0; T=dur(f'{B}/voice_only.mp4')
run(f"ffmpeg -v error -y -i {B}/voice_only.mp4 -vn -ac 2 -ar 44100 {S}/voice.wav")
cues=[{"f":"voice.wav","at":0,"db":0},
      {"f":"music.mp3","at":0,"until":T,"db":-20,"fade_in":0.4,"fade_out":1.2},
      {"f":"whoosh.mp3","at":max(tA-0.25,0),"db":-6},
      {"f":"tick.mp3","at":tA+tB,"until":tA+tB+tC,"db":-12},
      {"f":"pop.mp3","at":tA+tB+tC,"db":-8}]
json.dump({"cuts":[a_end,d_start],"tA":tA,"tB":tB,"T":T,"cues":cues},open(f'{B}/mix.json','w'),indent=1)
mix(cues,T,f'{B}/mix.wav',S)
run(f"ffmpeg -v error -y -i {B}/voice_only.mp4 -i {B}/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k {B}/riddle38_draft720.mp4")
print(f'{B}/riddle38_draft720.mp4', T)
