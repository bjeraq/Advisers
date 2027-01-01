"""ريل «خبر سريع» 30 ثانية: بطاقات أرقام بدون شخصيات، بموسيقى ومؤثرات (ممنوع ريل صامت).

    python3 tools/studio/newsreel.py SPEC.json SOUNDS_DIR OUT.mp4

SOUNDS_DIR فيه: music.mp3 boom.mp3 darkboom.mp3 whoosh.mp3 pop.mp3 riser.mp3 tick.mp3 bell.mp3
(المؤثرات من إبدميك ساوند عن طريق هيغزفيلد، تحميل جديد لكل فيديو؛ الموسيقى مولّدة).

SPEC.json: انظر tools/studio/episodes/mu-2026-12-17/reel.json
  scenes: قائمة مشاهد، كل مشهد {"t": بداية بالثواني, "kind": hook|info|bars|move|chips|lesson|ask, ...}
  [[..]] = أخضر (صعود)، {{..}} = أحمر (نزول)، ((..)) = ذهبي.
الأرقام لازم تكون حقيقية ومتأكد منها (تريدنق فيو + مصدر أخبار).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from soundmix import mix  # noqa: E402
from moneyreel import RENDER_JS  # noqa: E402

FONTS = os.path.join(HERE, "fonts")
FPS = 30
W, H = 1080, 1920


def esc(s: str) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\[\[(.+?)\]\]", r'<b class="up">\1</b>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<b class="dn">\1</b>', s)
    s = re.sub(r"\(\((.+?)\)\)", r'<b class="gd">\1</b>', s)
    return s


def scene_html(i: int, s: dict) -> str:
    k = s["kind"]
    a = f'class="sc {k}" id="s{i}"'
    if k == "hook":
        lines = "".join(f'<p class="it">{esc(x)}</p>' for x in s["lines"])
        return f'<div {a}>{lines}</div>'
    if k == "info":
        head = f'<div class="it tag">{esc(s["tag"])}</div>' if s.get("tag") else ""
        rows = "".join(f'<p class="it">{esc(x)}</p>' for x in s["lines"])
        big = f'<div class="it big">{esc(s["big"])}</div>' if s.get("big") else ""
        sub = f'<p class="it sub">{esc(s["sub"])}</p>' if s.get("sub") else ""
        return f'<div {a}>{head}{rows}{big}{sub}</div>'
    if k == "bars":
        mx = max(b["v"] for b in s["bars"]) * 1.06
        bars = "".join(
            f'<div class="it bar"><div class="val">{esc(b["label_v"])}</div>'
            f'<div class="col {b.get("tone","")}" data-h="{b["v"]/mx:.4f}"></div>'
            f'<div class="lab">{esc(b["label"])}</div></div>' for b in s["bars"])
        return (f'<div {a}><p class="it ttl">{esc(s["title"])}</p><div class="row">{bars}</div>'
                f'<p class="it note">{esc(s["note"])}</p></div>')
    if k == "move":
        steps = "".join(f'<div class="it step {x.get("tone","")}"><span>{esc(x["label"])}</span>'
                        f'<b>{esc(x["value"])}</b></div>' for x in s["steps"])
        return f'<div {a}><p class="it ttl">{esc(s["title"])}</p>{steps}</div>'
    if k == "chips":
        chips = "".join(f'<div class="it chip {x.get("tone","dn")}"><span>{esc(x["name"])}</span>'
                        f'<b class="{x.get("tone","dn")}">{esc(x["value"])}</b></div>' for x in s["items"])
        return f'<div {a}><p class="it ttl">{esc(s["title"])}</p>{chips}</div>'
    if k == "lesson":
        return (f'<div {a}><div class="it tag">{esc(s["tag"])}</div>'
                f'<p class="it no">{esc(s["no"])}</p><p class="it yes">{esc(s["yes"])}</p></div>')
    if k == "options":
        opts = "".join(f'<div class="it opt"><span class="k">{esc(o["k"])})</span><span>{esc(o["text"])}</span></div>'
                       for o in s["options"])
        cd = (f'<div class="cd" data-from="{s["count_from"]}" data-n="{s.get("count_n", 5)}"></div>'
              if "count_from" in s else "")
        ttl = "<br>".join(esc(x) for x in s["title"].split("\n"))
        return f'<div {a}><p class="it ttl qn">{ttl}</p>{opts}{cd}</div>'
    if k == "ask":
        return (f'<div {a}><p class="it q">{esc(s["q"])}</p><div class="it cta">{esc(s["cta"])}</div>'
                f'<div class="it brand2">{esc(s["brand"])}</div></div>')
    raise ValueError(k)


def html(spec: dict) -> str:
    scenes = spec["scenes"]
    body = "".join(scene_html(i, s) for i, s in enumerate(scenes))
    data = json.dumps({"starts": [s["t"] for s in scenes], "total": spec["total"],
                       "steps": [s.get("steps_at", []) for s in scenes],
                       "shakes": spec.get("shakes")})
    return f"""<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Medium.ttf');font-weight:500}}
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0f1a1c;font-family:Plex,'Noto Color Emoji',sans-serif;color:#e9efed}}
#stage{{position:absolute;inset:0;overflow:hidden}}
#bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#1b3134 0%,#0f1a1c 65%)}}
#brand{{position:absolute;top:300px;left:0;right:0;text-align:center;font-size:38px;color:#9fb0ad;font-weight:500}}
#ticker{{position:absolute;top:360px;left:0;right:0;text-align:center}}
#ticker span{{display:inline-block;font-size:34px;font-weight:700;background:#182a2c;border:3px solid #3cc2b0;border-radius:30px;padding:4px 30px;margin:0 8px}}
#disc{{position:absolute;left:60px;right:60px;top:1400px;text-align:center;font-size:30px;line-height:1.5;color:#9fb0ad;font-weight:500}}
.up{{color:#3cc2b0}} .dn{{color:#ff7a57}} .gd{{color:#d8b25e}}
b.up,b.dn,b.gd{{direction:ltr;unicode-bidi:isolate}}
.sc{{position:absolute;left:60px;right:60px;top:460px;height:900px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0}}
.it{{opacity:0}}
.hook p{{font-weight:700;font-size:104px;line-height:1.3}} .hook p+p{{font-size:150px;margin-top:10px}}
.tag{{font-weight:700;font-size:40px;background:#d8b25e;color:#0f1a1c;border-radius:26px;padding:8px 34px;margin-bottom:34px}}
.info p{{font-weight:700;font-size:62px;line-height:1.4}}
.info .big{{font-weight:700;font-size:150px;margin:20px 0 6px}}
.info .sub{{font-size:46px;color:#9fb0ad;font-weight:500}}
.ttl{{font-weight:700;font-size:60px;line-height:1.35;margin-bottom:40px}}
.row{{display:flex;flex-direction:row;gap:46px;align-items:flex-end;height:470px}}
.bar{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;width:250px}}
.col{{width:170px;height:0;border-radius:22px 22px 6px 6px;background:#3cc2b0}}
.col.gd{{background:#d8b25e}} .col.mute{{background:#3d5b5e}}
.val{{font-weight:700;font-size:56px;margin-bottom:12px;direction:ltr}}
.lab{{font-size:38px;font-weight:700;margin-top:14px;color:#cfdad7;line-height:1.3}}
.note{{font-weight:700;font-size:56px;margin-top:40px;background:#182a2c;border-radius:30px;padding:16px 36px}}
.step{{display:flex;justify-content:space-between;align-items:center;width:900px;font-weight:700;background:#182a2c;border-radius:34px;padding:26px 44px;margin:14px 0;border:4px solid #3cc2b0}}
.step span{{font-size:50px}} .step b{{font-size:96px;direction:ltr}}
.step.dn{{border-color:#ff7a57}} .step.up b{{color:#3cc2b0}} .step.dn b{{color:#ff7a57}}
.chip{{display:flex;justify-content:space-between;align-items:center;width:880px;font-weight:700;background:#182a2c;border-radius:34px;padding:22px 44px;margin:12px 0;border:4px solid #ff7a57}}
.chip.up{{border-color:#3cc2b0}} .chip span{{font-size:58px}} .chip b{{font-size:84px;direction:ltr}}
.lesson{{background:#d8b25e;color:#0f1a1c;border-radius:44px;padding:60px 40px;height:auto;top:620px}}
.lesson .tag{{background:#0f1a1c;color:#d8b25e}}
.lesson .no{{font-weight:700;font-size:54px;line-height:1.45;text-decoration:line-through;text-decoration-thickness:4px;opacity:.55}}
.lesson .yes{{font-weight:700;font-size:72px;line-height:1.4;margin-top:24px}}
.ask .q{{font-weight:700;font-size:72px;line-height:1.4}}
.ask .cta{{margin-top:40px;font-weight:700;font-size:56px;background:#3cc2b0;color:#0f1a1c;border-radius:34px;padding:18px 50px}}
.ask .brand2{{margin-top:50px;font-size:44px;color:#d8b25e;font-weight:700}}
.opt{{display:flex;gap:30px;align-items:center;width:900px;font-weight:700;font-size:66px;background:#182a2c;border-radius:34px;padding:24px 44px;margin:14px 0;border:4px solid #d8b25e}}
.opt .k{{color:#d8b25e}}
.qn{{font-size:58px;margin-bottom:24px}} .options .opt{{margin:11px 0}} .options .cd{{margin-top:26px;width:200px;height:200px;font-size:120px}}
.cd{{width:230px;height:230px;border-radius:50%;border:10px solid #d8b25e;background:#182a2c;margin-top:40px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:140px;opacity:0}}
#flash{{position:absolute;inset:0;opacity:0;pointer-events:none}}
</style></head><body><div id="stage"><div id="bg"></div>
<div id="brand">{esc(spec['brand'])}</div>
<div id="ticker">{''.join(f'<span>{esc(x)}</span>' for x in spec.get('badges', []))}</div>
{body}
<div id="disc">{esc(spec['disclaimer'])}</div>
<div id="flash"></div></div>
<script>
const D={data};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const lin=(t,a,b)=>clamp((t-a)/(b-a));
const SC=[...document.querySelectorAll('.sc')];
function pop(el,t,at,dur=0.3){{const p=lin(t,at,at+dur);if(t<at){{el.style.opacity=0;return}}
 const s=p<0.6?0.6+0.55*(p/0.6):1.15-0.15*((p-0.6)/0.4);el.style.opacity=clamp(p*2.5);el.style.scale=s}}
window.setT=function(t){{
 let shake=0,flash=0,fc='#fff';
 SC.forEach((el,i)=>{{const a=D.starts[i],b=i+1<D.starts.length?D.starts[i+1]:D.total+1;
  const vis=t>=a-0.05&&t<b;const pin=lin(t,a,a+0.25),pout=lin(t,b-0.25,b);
  el.style.opacity=vis?Math.min(pin,1-pout):0;el.style.translate=`${{(1-pin)*-140+pout*140}}px 0`;
  const items=[...el.querySelectorAll('.it')];
  const at=D.steps[i].length?D.steps[i]:items.map((_,j)=>a+0.15+j*0.45);
  items.forEach((e,j)=>pop(e,t,at[Math.min(j,at.length-1)]));
  el.querySelectorAll('.col').forEach((c,j)=>{{const st=at[Math.min(j+1,at.length-1)];
   c.style.height=(470-150)*parseFloat(c.dataset.h)*Math.pow(lin(t,st,st+0.7),0.6)+'px'}});
 }});
 document.querySelectorAll('.cd').forEach(c=>{{const f=+c.dataset.from,n=+c.dataset.n,k=Math.floor(t-f);
  if(t<f||k>=n){{c.style.opacity=t<f?0:1;c.textContent=t<f?'':'⏱️';return}}
  c.style.opacity=1;c.textContent=String(n-k);c.style.scale=1+0.18*Math.max(0,1-(t-f-k)/0.25)}});
 (D.shakes||[[0,0.35,26],[D.starts[3]+2.4,0.35,22],[D.starts[4],0.3,14]]).forEach(([s,d,m])=>{{if(t>=s&&t<s+d){{shake=Math.max(shake,m*(1-(t-s)/d));flash=0.35*(1-(t-s)/d);fc='#ff7a57'}}}});
 document.getElementById('flash').style.cssText=`opacity:${{flash}};background:${{fc}}`;
 document.getElementById('stage').style.transform=shake?`translate(${{Math.sin(t*93)*shake}}px,${{Math.cos(t*71)*shake}}px)`:'';
}};
</script></body></html>"""


def main(argv: list[str]) -> int:
    spec = json.load(open(argv[1], encoding="utf-8"))
    sounds, out = argv[2], argv[3]
    keep = os.environ.get("KEEP_FRAMES")
    work = tempfile.mkdtemp(prefix="newsreel-")
    try:
        hp = os.path.join(work, "reel.html")
        open(hp, "w", encoding="utf-8").write(html(spec))
        js = os.path.join(work, "render.js")
        open(js, "w").write(RENDER_JS)
        frames = os.path.join(work, "frames")
        os.makedirs(frames)
        n = int(spec["total"] * FPS)
        wav = os.path.join(work, "mix.wav")
        mix(spec["sound"], spec["total"], wav, sounds)
        subprocess.run(["node", js, hp, frames, str(n), str(FPS)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"),
                        "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
        if keep:
            shutil.copytree(frames, keep, dirs_exist_ok=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"out": out, "seconds": spec["total"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
