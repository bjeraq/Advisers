"""ريل «محادثة القروب»: محادثة كويتية مكتوبة تطلع رسالة رسالة، بدون صوت مولّد ولا فيديو ذكاء اصطناعي.

    python3 tools/studio/chatreel.py SPEC.json OUT.mp4

SPEC.json:
{
  "hook": "سطر الهوك فوق (يبقى طول الفيديو)",
  "group": "اسم القروب", "group_sub": "سطر تحت الاسم",
  "me": "مفتاح الشخص اللي رسايله على الجهة الثانية",
  "people": {"key": {"name": "الاسم", "color": "#3cc2b0"}},
  "messages": [{"from": "key", "text": "..."}],
  "end": {"title": "ميزان الاستثمار", "line": "...", "cta": "..."}
}
الإطارات ترسمها Playwright من صفحة HTML (حتمية، إطار إطار)، والصوت «بوب» خفيف مع كل رسالة.
"""

from __future__ import annotations

import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
FPS = 30
W, H = 1080, 1920


def timeline(spec: dict) -> tuple[list[dict], float]:
    t = 1.2  # الهوك لحاله أول ثانية
    out = []
    for m in spec["messages"]:
        n = len(m["text"])
        typing = 0.0 if m["from"] == spec["me"] else min(0.5 + n * 0.02, 1.2)
        t += typing
        out.append({**m, "at": round(t, 3), "typing": round(typing, 3)})
        t += min(0.8 + n * 0.04, 2.3)  # وقت القراءة
    return out, t


def html(spec: dict, msgs: list[dict], end_at: float) -> str:
    people = spec["people"]
    data = json.dumps({"msgs": msgs, "me": spec["me"], "people": people, "end_at": end_at}, ensure_ascii=False)
    def esc(s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    end = spec.get("end", {})
    return f"""<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Medium.ttf');font-weight:500}}
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0f1a1c;font-family:Plex,'Noto Color Emoji',sans-serif;color:#e9efed}}
#hook{{position:absolute;top:70px;left:60px;right:60px;min-height:230px;display:flex;align-items:center;justify-content:center;text-align:center;
 font-weight:700;font-size:66px;line-height:1.35;text-wrap:balance;background:#d8b25e;color:#0f1a1c;border-radius:36px;padding:26px 34px}}
#head{{position:absolute;top:340px;left:40px;right:40px;height:130px;display:flex;align-items:center;gap:26px;background:#182a2c;border-radius:30px 30px 0 0;padding:0 34px}}
#ava{{width:86px;height:86px;border-radius:50%;background:#3cc2b0;display:flex;align-items:center;justify-content:center;font-size:48px}}
#gname{{font-weight:700;font-size:44px}} #gsub{{font-size:30px;color:#9fb0ad;margin-top:2px}}
#chat{{position:absolute;top:470px;left:40px;right:40px;bottom:330px;background:#132225;border-radius:0 0 30px 30px;overflow:hidden}}
#roll{{position:absolute;left:0;right:0;top:0;padding:30px 26px 40px;display:flex;flex-direction:column;gap:22px}}
.m{{max-width:80%;padding:18px 26px 20px;border-radius:30px;font-size:44px;line-height:1.45;font-weight:500;display:none;transform-origin:bottom}}
.o{{align-self:flex-start;background:#21393c;border-top-right-radius:8px}}
.me{{align-self:flex-end;background:#1d6f66;border-top-left-radius:8px}}
.who{{font-size:30px;font-weight:700;margin-bottom:4px}}
.typing{{align-self:flex-start;background:#21393c;border-radius:30px;padding:18px 30px;display:none;gap:12px}}
.typing span{{width:18px;height:18px;border-radius:50%;background:#9fb0ad;display:inline-block;margin:0 5px}}
#end{{position:absolute;inset:0;background:#0f1a1c;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;opacity:0;text-align:center;padding:0 80px}}
#end .t{{font-weight:700;font-size:92px;color:#d8b25e}} #end .l{{font-size:48px;color:#9fb0ad}} #end .c{{font-weight:700;font-size:56px;background:#3cc2b0;color:#0f1a1c;border-radius:30px;padding:22px 44px}}
</style></head><body>
<div id="hook">{esc(spec['hook'])}</div>
<div id="head"><div id="ava">⚖️</div><div><div id="gname">{esc(spec['group'])}</div><div id="gsub">{esc(spec.get('group_sub',''))}</div></div></div>
<div id="chat"><div id="roll"></div></div>
<div id="end"><div class="t">{esc(end.get('title','ميزان الاستثمار'))}</div><div class="l">{esc(end.get('line',''))}</div><div class="c">{esc(end.get('cta',''))}</div></div>
<script>
const D={data};
const roll=document.getElementById('roll'),chat=document.getElementById('chat');
const els=D.msgs.map(m=>{{const d=document.createElement('div');const mine=m.from===D.me;d.className='m '+(mine?'me':'o');
 const p=D.people[m.from]||{{name:m.from,color:'#3cc2b0'}};
 d.innerHTML=(mine?'':'<div class="who" style="color:'+p.color+'">'+p.name+'</div>')+m.text.replace(/&/g,'&amp;').replace(/</g,'&lt;');roll.appendChild(d);return d}});
const ty=document.createElement('div');ty.className='typing';ty.innerHTML='<span></span><span></span><span></span>';roll.appendChild(ty);
let scroll=0;
window.setT=function(t){{
 let typingFor=null;
 D.msgs.forEach((m,i)=>{{const e=els[i];
  if(t>=m.at){{e.style.display='block';const p=Math.min(1,(t-m.at)/0.22);const s=0.85+0.15*(1-Math.pow(1-p,3));e.style.transform='scale('+s+')';e.style.opacity=p}}
  else{{e.style.display='none'; if(m.typing>0&&t>=m.at-m.typing&&typingFor===null) typingFor=i}}
 }});
 if(typingFor!==null){{roll.insertBefore(ty,els[typingFor]);ty.style.display='flex';
  const dots=ty.querySelectorAll('span');dots.forEach((d,k)=>{{d.style.opacity=0.35+0.65*Math.max(0,Math.sin(t*9-k*0.9))}})}}
 else ty.style.display='none';
 const over=Math.max(0,roll.scrollHeight-chat.clientHeight);scroll+= (over-scroll)*0.35;roll.style.transform='translateY('+(-scroll)+'px)';
 const e=document.getElementById('end');e.style.opacity=Math.max(0,Math.min(1,(t-D.end_at)/0.5));
}};
</script></body></html>"""


RENDER_JS = r"""
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [htmlPath,outDir,frames,fps]=process.argv.slice(2);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await pg.goto('file://'+htmlPath);await pg.waitForTimeout(400);
for(let i=0;i<+frames;i++){await pg.evaluate(t=>window.setT(t),i/+fps);
 await pg.screenshot({path:outDir+'/f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
"""


def audio(path: str, times: list[float], dur: float, sr: int = 44100) -> None:
    n = int(dur * sr)
    buf = [0.0] * n
    for t0 in times:
        start = int(t0 * sr)
        for k in range(int(0.09 * sr)):
            i = start + k
            if i >= n:
                break
            x = k / sr
            env = math.exp(-x * 45)
            buf[i] += 0.35 * env * (math.sin(2 * math.pi * 1240 * x) + 0.5 * math.sin(2 * math.pi * 1860 * x))
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 30000)) for v in buf))


def main(argv: list[str]) -> int:
    spec_path, out = argv[1], argv[2]
    spec = json.load(open(spec_path, encoding="utf-8"))
    msgs, end_at = timeline(spec)
    total = end_at + 3.0
    work = tempfile.mkdtemp(prefix="chatreel-")
    try:
        hp = os.path.join(work, "reel.html")
        open(hp, "w", encoding="utf-8").write(html(spec, msgs, end_at))
        js = os.path.join(work, "render.js")
        open(js, "w").write(RENDER_JS)
        frames = os.path.join(work, "frames")
        os.makedirs(frames)
        n = int(total * FPS)
        subprocess.run(["node", js, hp, frames, str(n), str(FPS)], check=True)
        wav = os.path.join(work, "pop.wav")
        audio(wav, [m["at"] for m in msgs], total)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"),
                        "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out], check=True)
        cover = os.path.splitext(out)[0] + "_cover.jpg"
        shutil.copy(os.path.join(frames, "f%05d.jpg" % min(n - 1, int((msgs[2]["at"] + 0.5) * FPS))), cover)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"out": out, "seconds": round(total, 1), "messages": len(msgs)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
