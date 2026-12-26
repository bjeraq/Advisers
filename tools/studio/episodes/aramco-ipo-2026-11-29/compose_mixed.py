# Bader 29 Nov: each explaining line = character talking (seedance, lips synced from t=0 of the line audio)
# then the board (static, no zoom) — or board first then the character (line 07). Output: src/ar/m<line>.mp4
import subprocess, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else '/root/majlis_local/src/ar'
FPS = 30
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
# line -> (audio, talk clip, board, split seconds, order)
PLAN = {
    '03': ('03.mp3', 't03.mp4', 'board_03.png', 2.45, 'talk_first'),
    '04': ('04.mp3', 't04.mp4', 'board_04.png', 3.45, 'talk_first'),
    '05': ('05.mp3', 't05.mp4', 'board_05.png', 3.45, 'talk_first'),
    '06': ('06.mp3', 't06.mp4', 'board_06.png', 3.45, 'talk_first'),
    '07': ('07C.mp3', 't07.mp4', 'board_07.png', 3.75, 'board_first'),
    '08': ('08.mp3', 't08.mp4', 'board_08.png', 3.60, 'talk_first'),
}
for k, (a, t, b, sp, order) in PLAN.items():
    total = round(dur(f'{SRC}/{a}') + 0.4, 2)
    tv = f"[0:v]scale=720:1280,fps={FPS},trim=0:{{d}},setpts=PTS-STARTPTS[t]"
    bv = f"[1:v]scale=720:1280,fps={FPS},trim=0:{{d}},setpts=PTS-STARTPTS[s]"
    if order == 'talk_first':
        fc = tv.format(d=sp) + ';' + bv.format(d=round(total - sp, 2)) + ';[t][s]concat=n=2:v=1,format=yuv420p[v]'
    else:
        fc = bv.format(d=sp) + ';' + tv.format(d=round(total - sp, 2)) + ';[s][t]concat=n=2:v=1,format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{SRC}/{t}', '-loop', '1', '-i', f'{SRC}/{b}',
                    '-filter_complex', fc, '-map', '[v]', '-t', str(total), '-c:v', 'libx264', '-crf', '18', f'{SRC}/m{k}.mp4'], check=True)
    print(k, total, order)
