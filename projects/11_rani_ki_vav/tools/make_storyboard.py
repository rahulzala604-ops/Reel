"""stills + timestamps -> storyboard/storyboard.json and previews/storyboard.html"""
import json,base64,subprocess,html
from pathlib import Path
B=Path(__file__).resolve().parent.parent; m=json.load(open(B/"build/stills/meta.json")); T=m["T"]; st=m["st"]+[T["duration"]]
P=["Cold open","Setup","Build-up","Twist","Khoj aur rahasya","Ending"]; ps=[0,6,13,23,30,36]
f=lambda x:f"{int(x//60)}:{x%60:04.1f}"
J=[];h=[]
for i,(b,l) in enumerate(zip(m["meta"],T["lines"])):
    J.append(dict(beat=i+1,start=round(st[i],2),end=round(st[i+1],2),line=l["text"],visual=b["type"],on_screen_text=b["text"],camera=b["cam"],sound=b["sfx"]))
    if i in ps: h.append(f"<h2>{P[ps.index(i)]}</h2>")
    img=subprocess.run(["ffmpeg","-v","error","-i",B/f"build/stills/{i:02d}.jpg","-vf","scale=640:-1","-q:v","4","-f","mjpeg","-"],capture_output=True,check=True).stdout
    e=html.escape
    h.append(f'<article><img alt="Beat {i+1}" src="data:image/jpeg;base64,{base64.b64encode(img).decode()}"><div><p class=t><b>{i+1}</b> {f(st[i])} – {f(st[i+1])} · {e(b["type"])}</p><p class=l>{e(l["text"])}</p><p class=m>Camera: {e(b["cam"])}<br>Sound: {e(b["sfx"])}</p></div></article>')
json.dump(J,open(B/"storyboard/storyboard.json","w"),ensure_ascii=False,indent=1)
bad=[i+1 for i in range(1,len(J)) if J[i]["visual"]==J[i-1]["visual"]]; print("same type twice:",bad,"| lengths",min(x["end"]-x["start"] for x in J),max(x["end"]-x["start"] for x in J))
(B/"previews/storyboard.html").write_text(f"""<!doctype html><html lang=hi-Latn><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Rani ki Vav storyboard</title><style>
body{{margin:0;background:#0B1320;color:#EDE6D6;font:16px/1.5 system-ui,sans-serif;padding:24px 16px 60px}}main{{max-width:1320px;margin:auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px}}
h1{{font-size:34px;margin:0;grid-column:1/-1}}h2{{grid-column:1/-1;margin:22px 0 0;color:#F2A541;font-size:22px}}.s{{grid-column:1/-1;margin:0}}article{{background:#15181E;border-radius:8px;overflow:hidden}}img{{width:100%;display:block;aspect-ratio:16/9}}article div{{padding:12px 14px 14px}}p{{margin:0 0 6px}}.t{{font-size:14px;color:#c9bfa9}}.t b{{color:#F2A541}}.m{{font-size:14px;color:#b5ad9c;margin:0}}</style><main><h1>Rani ki Vav: storyboard</h1><p class=s>{len(J)} beats, {f(T["duration"])}, 16:9. Tasveerein video ke asli scenes se li gayi hain.</p>{"".join(h)}</main></html>""")
