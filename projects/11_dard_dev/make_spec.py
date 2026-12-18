# Builds the padded voice tracks (build/), shots.json and cues.txt for this reel.
# Run: python3 make_spec.py, then python3 ../../tools/assemble_reel.py shots.json
import json, re, subprocess
from pathlib import Path
P = Path(__file__).resolve().parent
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
def speech(f):
    """speech start/end and the longest inner pause (mid point) from silencedetect"""
    out = subprocess.run(["ffmpeg","-i",str(f),"-af","silencedetect=n=-38dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    d = dur(f); start = 0.0; end = d
    pairs = list(zip(s, e + [d]))
    if pairs and pairs[0][0] < 0.05: start = pairs[0][1]; pairs = pairs[1:]
    if pairs and pairs[-1][1] >= d - 0.05: end = pairs[-1][0]; pairs = pairs[:-1]
    mid = max(pairs, key=lambda p: p[1]-p[0]) if pairs else None
    return start, end, ((mid[0]+mid[1])/2 if mid else None)
# shot: image, voice files, caption halves, zoom, pan, extra hold
shots = [
 ("01_meeting_panic_tag", ["01"], ["Nahi... nahi... abhi nahi!", "Presentation ke beech mein?!"], "in", None),
 ("02_dard_dev_lands_tag", ["02"], ["Ha ha ha!", "Mahine ka mera din aa gaya!"], "out", None),
 ("03_twisting_hills", ["03"], ["Marodo!", "Aur zor se marodo!"], "in", None),
 ("04_desk_pain", ["04"], ["Bas paanch minute ka break...", "please!"], "in", None),
 ("05_maa_bag", ["05"], ["Maa...", "tum sach mein genius ho."], "in", "down"),
 ("06_adrak_entry", ["06"], ["Daro mat!", "Adrak Bhai aa gaya!"], "out", "up"),
 ("07_haldi_nani", ["07"], ["Beta, garam haldi doodh...", "sab theek ho jayega."], "in", None),
 ("08_ajwain_attack", ["08"], ["Ajwain ka tadka!", "Le jhatka!"], "in", None),
 ("09_dard_melts", ["09"], ["Arre arre... ye garmi...", "main pighal raha hoon!"], "in", None),
 ("10_victory_lift", ["10a", "10b"], ["Agle mahine phir aaunga!", "Hum bhi yahin hain!"], "in", None),
 ("11_presenting_tag", ["11"], ["Toh... jaisa main keh rahi thi!"], "in", None),
 ("12_chai_end", ["12"], ["Apni us dost ko tag karo", "jo har mahine ye jung ladti hai!"], "in", None),
]
GAP = 0.35
# where the 2nd caption half starts in each voice file (WhisperX word starts, build/words.json)
SPLIT = {"01": 2.62, "02": 1.6, "03": 1.22, "04": 2.55, "05": 1.6, "06": 1.3, "07": 3.05, "08": 2.75, "09": 2.35, "12": 2.05}
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02}:{int(m):02}:{s:06.3f}"
spec_shots, cues, t = [], [], 0.0
for i, (img, voices, caps, zoom, pan) in enumerate(shots):
    parts = []
    # build one padded voice track per shot
    out = P / f"build/voice_{i+1:02}.m4a"
    inputs, filt, cur = [], [], 0.0
    lead = 0.15
    for j, v in enumerate(voices):
        f = P / f"audio/{v}.mp3"; d = dur(f); s, e, mid = speech(f)
        parts.append((cur + lead, d, s, e, mid)); cur += lead + d; lead = 0.25
    hold = GAP + (2.0 if i == len(shots) - 1 else 0)
    total = cur + hold
    cmd = ["ffmpeg","-v","error","-y"]
    for v in voices: cmd += ["-i", str(P / f"audio/{v}.mp3")]
    delays = "".join(f"[{j}]adelay={int(parts[j][0]*1000)}:all=1,apad[a{j}];" for j in range(len(voices)))
    mix = "".join(f"[a{j}]" for j in range(len(voices))) + f"amix=inputs={len(voices)}:normalize=0,atrim=0:{total:.3f}"
    subprocess.run(cmd + ["-filter_complex", delays + mix, "-ac","2","-ar","44100","-c:a","aac","-b:a","192k",str(out)], check=True)
    # captions
    if len(voices) == 2:
        for (off, d, s, e, mid), c in zip(parts, caps):
            cues.append((t + off + s, t + off + e + 0.1, c))
    else:
        off, d, s, e, mid = parts[0]
        mid = SPLIT.get(voices[0], mid)
        if len(caps) == 1 or mid is None:
            cues.append((t + off + s, t + off + e + 0.1, " ".join(caps)))
        else:
            cues.append((t + off + s, t + off + mid, caps[0]))
            cues.append((t + off + mid + 0.02, t + off + e + 0.1, caps[1]))
    if i == len(shots) - 1:
        cues.append((t + total - 1.9, t + total - 0.1, "Dard bahut zyada ho toh doctor se zaroor milo."))
    sh = {"image": f"images/{img}.png", "duration": round(total, 3), "voice": f"build/voice_{i+1:02}.m4a",
          "zoom": zoom, "zoom_amount": 1.15 if zoom == "in" else 1.12}
    if pan: sh["pan"] = pan
    spec_shots.append(sh); t += total
spec = {"output": "final/Dard_Dev_vs_Desi_Heroes.mp4", "size": [1080, 1920], "cues": "cues.txt",
        "music": "audio/music.mp3", "music_volume": -17, "caption_size": 18, "shots": spec_shots}
(P / "shots.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
(P / "cues.txt").write_text("".join(f"{ts(a)} --> {ts(b)} {c}\n" for a, b, c in cues))
print(f"total {t:.2f}s, {len(cues)} cues")
