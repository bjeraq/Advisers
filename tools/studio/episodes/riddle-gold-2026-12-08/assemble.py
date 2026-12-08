#!/usr/bin/env python3
"""Ep29 riddle assembly (local, 0 credits).
usage: assemble.py <intone.mp4> <cutA_end> <cutD_start>  -> build/riddle29_draft720.mp4
A = intone[0:cutA_end] + question overlay; B = options screen + 03D; C = 5s countdown + tick; D = intone[cutD_start:] + closing overlay."""
import os, sys, subprocess
D=os.path.dirname(os.path.abspath(__file__)); B=f'{D}/build'
src,a_end,d_start=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
V="-r 30 -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -ac 2"
def run(c): subprocess.run(c,shell=True,check=True)
SC="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30"
run(f"ffmpeg -v error -y -i {src} -i {B}/ov_question.png -t {a_end} -filter_complex \"[0:v]{SC}[v];[v][1:v]overlay=0:0\" {V} {B}/sA.mp4")
run(f"ffmpeg -v error -y -ss {d_start} -i {src} -i {B}/ov_closing.png -filter_complex \"[0:v]{SC}[v];[v][1:v]overlay=0:0\" {V} {B}/sD.mp4")
run(f"ffmpeg -v error -y -loop 1 -i {B}/options_full.png -i {D}/lines/03D.mp3 -filter_complex \"[1:a]apad=pad_dur=0.4[a]\" -map 0:v -map \"[a]\" -shortest -vf fps=30 {V} {B}/sB.mp4")
lst=''.join(f"file '{B}/cd_{k}.png'\nduration 1\n" for k in range(5,0,-1))+f"file '{B}/cd_1.png'\n"
open(f'{B}/cd.txt','w').write(lst)
tick="0.5*sin(2*PI*1800*t)*exp(-40*t)"
run(f"ffmpeg -v error -y -f concat -safe 0 -i {B}/cd.txt -f lavfi -t 1 -i \"aevalsrc='{tick}':s=44100\" -filter_complex \"[1:a]aloop=loop=4:size=44100,atrim=0:5,aformat=channel_layouts=stereo,volume=-6dB[a];[0:v]fps=30,format=yuv420p[v]\" -map \"[v]\" -map \"[a]\" -t 5 {V} {B}/sC.mp4")
open(f'{B}/all.txt','w').write(''.join(f"file '{B}/s{x}.mp4'\n" for x in 'ABCD'))
run(f"ffmpeg -v error -y -f concat -safe 0 -i {B}/all.txt -c copy {B}/riddle29_draft720.mp4")
print(f'{B}/riddle29_draft720.mp4')
