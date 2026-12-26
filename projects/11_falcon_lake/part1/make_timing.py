#!/usr/bin/env python3
"""Cut the supplied full voiceover down to Cold Open + Chapter 1 and write audio/narration.m4a + timing.json.
CUTS remove two phrases the fact-check could not support; both cuts sit inside silences."""
import json, pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent
CUTS = [(52.00, 55.65),    # "barabar doori par bane jale hue gol nishaan"  (May 1967 marks were irregular)
        (72.16, 75.74)]    # "58 saal baad bhi Canada ki sarkaar ki file mein"  (59 years; no source for the file)
END, LEAD, TAIL = 158.55, .8, 4.0
new = lambda t: LEAD + t - sum(min(max(t - a, 0), b - a) for a, b in CUTS)
SEG = [  # original start, end, caption
 (0, 5.1, "20 May 1967. Dopahar ke 12 bajkar 15 minute."), (5.36, 10.0, "Canada ke Manitoba rajya mein, Falcon Lake ke ghane jungle ke beech,"),
 (10.1, 13.8, "ek 50 saal ka aadmi ek chattaan ke saamne khada hai."), (14.4, 15.9, "Uske haath kaanp rahe hain."),
 (16.3, 22.7, "Saamne, ek 35 foot chaudi, chaandi jaisi chamakti hui cheez khadi hai."), (23.2, 26.2, "Aur uske andar se insaanon ki awaazein aa rahi hain."),
 (26.8, 28.6, "Aadmi dheere se aage badhta hai."), (29.0, 32.1, "Apna dastana wala haath uski satah par rakhta hai."), (32.7, 34.3, "Dastana pighal jaata hai."),
 (34.9, 42.0, "Phir woh cheez ghoomti hai, aur aag ki ek aisi lapet aati hai ki uski shirt jal uthti hai."),
 (42.6, 46.0, "Woh shirt faad kar phenkta hai, zameen par lot-ta hai."), (46.3, 51.9, "Aur jab woh jungle se bahar nikalta hai, uske pet par ek aisa nishaan bana hota hai,"),
 (56.0, 59.5, "jaise kisi machine ne uske shareer par apni mohar laga di ho."), (60.3, 64.5, "Lekin sabse bada sawaal ye nahi hai ki aasmaan se kya utra tha."),
 (65.2, 66.7, "Sabse bada sawaal ye hai:"), (67.2, 72.1, "jab police, fauj aur doctor, teeno ne is case ki jaanch ki,"), (75.9, 78.1, "to iske aage \u201cunsolved\u201d kyun likha hai?"),
 (78.8, 83.4, "Iska jawab us din chhupa hai, jis din ek aam mechanic jungle gaya tha."), (84.0, 86.3, "Kahani shuru hoti hai, usi subah se."),
 (86.9, 89.4, "Us aadmi ka naam tha Stefan Michalak."), (89.9, 93.1, "Woh Poland se aakar Canada basa hua ek immigrant tha."),
 (93.7, 99.4, "Winnipeg shahar mein rehta tha, Inland Cement company mein industrial mechanic ka kaam karta tha."), (100.0, 105.6, "Umar 50 ke aas-paas. Na scientist, na sainik, bas ek aam mazdoor,"),
 (106.0, 108.9, "jiska ek shauk tha: sona-chaandi dhoondhna."), (109.4, 114.8, "Har khaali weekend par woh apna jhola uthata, aur Whiteshell ke jungle ki ore nikal padta."),
 (115.3, 118.8, "Wahan ki chattaano mein quartz aur chaandi ki ummeed milti thi."), (119.6, 126.0, "19 May 1967, shukravaar ki shaam, woh Falcon Lake ke ek chhote se motel mein ruka."),
 (126.6, 132.3, "Hotel ke karmchariyon ne baad mein police ko bataya, ki us raat usne bar mein kuch beer pi thi."), (132.5, 135.5, "Michalak ne khud hamesha kaha ki woh hosh mein tha."),
 (136.1, 142.1, "Ye chhoti si baat yaad rakhiye, kyunki yahi uske khilaf sabse badi daleel banegi."), (142.8, 147.2, "Agli subah 5 bajkar 30 minute par, jab poora motel so raha tha,"),
 (147.7, 150.5, "Michalak apne auzaar lekar jungle mein ghus gaya."), (151.2, 158.4, "Use nahi pata tha ki dopahar tak uska naam Canada ke itihaas ki sabse ajeeb police file mein likha jayega."),
]
segs = [dict(id=i, scene="p1", caption=c, vo=c, start=round(new(a), 3), end=round(new(b), 3), duration=round(new(b) - new(a), 3)) for i, (a, b, c) in enumerate(SEG, 1)]
total = round(new(END) + TAIL, 3)
(P / "audio/timing.json").write_text(json.dumps(dict(total_duration=total, lead_in=LEAD, tail_out=TAIL, tempo=1, segments=segs), ensure_ascii=False, indent=1))
keep, a0 = [], 0
for a, b in CUTS + [(END, END)]:
    keep.append((a0, a)); a0 = b
fc = "".join(f"[0]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.02,afade=t=out:st={b-a-.02:.3f}:d=0.02[a{i}];" for i, (a, b) in enumerate(keep))
fc += "".join(f"[a{i}]" for i in range(len(keep))) + (f"concat=n={len(keep)}:v=0:a=1,highpass=f=60,equalizer=f=170:t=q:w=1:g=1.5,adelay={int(LEAD*1000)},apad=pad_dur={TAIL},"
      "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(P / "audio/full_voiceover.mp3"), "-filter_complex", fc, "-c:a", "aac", "-b:a", "192k", str(P / "audio/narration.m4a")], check=True)
print("total", total)
