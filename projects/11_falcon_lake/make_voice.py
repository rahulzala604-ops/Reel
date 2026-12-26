#!/usr/bin/env python3
"""Pilot narration: lines -> script.json + free Piper voice clips + audio/segments.json.
Run, then cinematic-film's build_narration.py. To use another voice, replace audio/lines/segNN.wav."""
import json, pathlib, subprocess, sys
P = pathlib.Path(__file__).resolve().parent
MODEL = pathlib.Path.home() / ".piper/models/hi_IN-pratham-medium.onnx"
FX = ("highpass=f=70,equalizer=f=160:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=1.5,"
      "acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2,aecho=0.8:0.4:40:0.10")
# (caption in Hinglish, spoken in Devanagari, gap after)
LINES = [
 ("20 May 1967. Canada ka ek ghana jungle.", "बीस मई, उन्नीस सौ सड़सठ। कनाडा का एक घना जंगल।", .7),
 ("Pachaas saal ka ek mechanic, chattaan ke saamne khada hai.", "पचास साल का एक मैकेनिक, चट्टान के सामने खड़ा है।", .6),
 ("Uske bayaan ke mutabik, saamne ek chamakti hui cheez hai. Kareeb 35 foot lambi.", "उसके बयान के मुताबिक, सामने एक चमकती हुई चीज़ है। करीब पैंतीस फुट लंबी।", .6),
 ("Aur uske andar se, insaani awaazein aa rahi hain.", "और उसके अंदर से, इंसानी आवाज़ें आ रही हैं।", 1.1),
 ("Woh use chhoota hai, aur dastana pighal jaata hai.", "वो उसे छूता है, और दस्ताना पिघल जाता है।", .6),
 ("Phir garam gas ka ek jhoka, aur uski shirt jal uthti hai.", "फिर गरम गैस का एक झोंका, और उसकी शर्ट जल उठती है।", 1.3),
 ("Yahan tak, ye sirf uska bayaan hai. Koi doosra gavaah nahi tha.", "यहाँ तक, ये सिर्फ़ उसका बयान है। कोई दूसरा गवाह नहीं था।", .7),
 ("Lekin iske baad jo hua, woh record mein hai.", "लेकिन इसके बाद जो हुआ, वो रिकॉर्ड में है।", .7),
 ("Usi dopahar, ek constable ne uski topi par jalne ka nishaan dekha.", "उसी दोपहर, एक कॉन्स्टेबल ने उसकी टोपी पर जलने का निशान देखा।", .6),
 ("Usi raat, Winnipeg ke hospital mein uske jalne ka ilaaj hua.", "उसी रात, विनिपेग के हॉस्पिटल में उसके जलने का इलाज हुआ।", .6),
 ("Do din baad akhbaar mein chhapa: mujhe UFO ne jalaya.", "दो दिन बाद अख़बार में छपा, मुझे यू एफ ओ ने जलाया।", .6),
 ("Aur November mein, Raksha Mantri ne kaha: jaanch ki report public nahi hogi.", "और नवंबर में, रक्षा मंत्री ने कहा, जाँच की रिपोर्ट पब्लिक नहीं होगी।", .9),
 ("To us din, us jungle mein, asal mein hua kya tha?", "तो उस दिन, उस जंगल में, असल में हुआ क्या था?", 1.4),
 ("Ye kahani hai, Stefan Michalak ki.", "ये कहानी है, स्टेफ़ान मिखालक की।", 0),
]
def main():
    (P / "audio/lines").mkdir(parents=True, exist_ok=True)
    segs, lines = [], []
    for i, (cap, hi, gap) in enumerate(LINES, 1):
        raw, dst = P / "audio/lines/raw.wav", P / f"audio/lines/seg{i:02d}.wav"
        subprocess.run([sys.executable, "-m", "piper", "-m", str(MODEL), "-f", str(raw), "--length-scale", "1.18",
                        "--sentence-silence", "0.35"], input=hi, text=True, check=True, capture_output=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", FX, "-ar", "48000", "-ac", "1", str(dst)], check=True)
        raw.unlink()
        segs.append(dict(id=i, scene="cold_open", caption=cap, vo=cap, gap_after=gap))
        lines.append(dict(id=i, text=cap, spoken=cap, devanagari=hi, gap_after=gap))
    (P / "audio/segments.json").write_text(json.dumps({"segments": segs}, ensure_ascii=False, indent=1))
    (P / "script.json").write_text(json.dumps({"title": "Falcon Lake - cold open pilot", "takes": [{"take": "cold_open", "lines": lines}]}, ensure_ascii=False, indent=1))
main()
