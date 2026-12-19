"""خلاط صوت بسيط للريلز: موسيقى + مؤثرات على توقيتات محددة، بدون مكتبات خارجية.

    from soundmix import mix
    mix(cues, total_seconds, "out.wav", sounds_dir)

cues: قائمة عناصر، كل عنصر:
  {"f": "boom.mp3", "at": 2.9, "db": -3}            مؤثر مرة وحدة
  {"f": "tick.mp3", "at": 3.3, "until": 11.8, "loop": true, "db": -16, "db_end": -8}
  {"f": "musicA.mp3", "at": 0, "until": 13.1, "db": -10, "fade_in": 0.3, "fade_out": 0.05}
  {"f": "scratch.mp3", "at": 13.1, "dur": 1.2, "db": -3, "fade_out": 0.3}
  {"f": "x.mp3", "at": 1, "offset": 0.4}             يبدأ من نص الملف

الناتج يتطبع على مستوى صوت إنستغرام (‎-14 LUFS) عن طريق ffmpeg.
"""

from __future__ import annotations

import array
import os
import subprocess
import tempfile

SR = 44100


def _decode(path: str) -> array.array:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    a = array.array("f")
    a.frombytes(raw)
    return a


def mix(cues: list[dict], total: float, out_wav: str, sounds_dir: str, lufs: float = -14.0) -> str:
    n = int(total * SR)
    buf = array.array("f", bytes(8 * n))  # stereo float32 zeros
    cache: dict[str, array.array] = {}
    for c in cues:
        src = cache.get(c["f"])
        if src is None:
            src = cache[c["f"]] = _decode(os.path.join(sounds_dir, c["f"]))
        frames = len(src) // 2
        start = int(c["at"] * SR)
        off = int(c.get("offset", 0) * SR)
        if "until" in c:
            length = int((c["until"] - c["at"]) * SR)
        elif "dur" in c:
            length = int(c["dur"] * SR)
        else:
            length = frames - off
        if not c.get("loop"):
            length = min(length, frames - off)
        length = min(length, n - start)
        if length <= 0:
            continue
        g0 = 10 ** (c.get("db", 0) / 20)
        g1 = 10 ** (c.get("db_end", c.get("db", 0)) / 20)
        fi = int(c.get("fade_in", 0.005) * SR)
        fo = int(c.get("fade_out", 0.02) * SR)
        for i in range(length):
            j = (off + i) % frames if c.get("loop") else off + i
            g = g0 + (g1 - g0) * (i / length)
            if i < fi:
                g *= i / fi
            if i > length - fo:
                g *= max(0.0, (length - i) / fo)
            k = 2 * (start + i)
            buf[k] += src[2 * j] * g
            buf[k + 1] += src[2 * j + 1] * g
    work = tempfile.mkdtemp(prefix="soundmix-")
    raw = os.path.join(work, "mix.f32")
    with open(raw, "wb") as fh:
        buf.tofile(fh)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw,
                    "-af", f"alimiter=limit=0.9:level=false,loudnorm=I={lufs}:TP=-1.5:LRA=11",
                    "-ar", str(SR), out_wav], check=True)
    os.remove(raw)
    os.rmdir(work)
    return out_wav
