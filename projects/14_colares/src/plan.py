"""Cut list in VOICE seconds; gaps = silent breaths added to the film (voice itself is never changed)."""
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS = 30
GAPS = [(54.0, 5.6), (115.95, 3.3), (190.7, 3.3), (268.75, 3.3), (337.35, 2.8)]; TAIL = 8.6; VO = 384.288
CUT = [('vill_dawn', 0), ('hut_calm', 4.6), ('hut_beam', 8.5), ('hut_face', 14.85), ('hut_mark', 21.35), ('vill_beams', 31.45), ('camp_dark', 40.0), ('files_a', 44.2), ('orbman', 47.9), ('title', 54.0), ('map', 54.01), ('bay', 58.1), ('nights', 61.6), ('skylights', 65.7), ('beam_down', 69.1), ('frozen', 74.0), ('marks_a', 82.2), ('chupa', 89.75), ('blood', 95.3), ('boats', 99.8), ('fire', 104.5), ('leave', 107.55), ('queue', 111.1),
 ('ch2', 115.95), ('doctor', 115.96), ('patient', 123.5), ('marks_b', 127.2), ('statement', 141.0), ('four', 150.9), ('docsight_a', 167.2), ('docsight_b', 172.3), ('register', 183.75), ('ch3', 190.7), ('letter', 190.71), ('jeeps', 197.6), ('troop', 202.1), ('plate', 207.65), ('mosq', 216.15), ('mapdesk', 218.7), ('sketches', 223.1), ('filmcam', 228.1), ('look', 233.0), ('cyl', 241.25), ('formation', 251.4), ('noanswer', 261.2),
 ('ch4', 268.75), ('shutdown', 268.76), ('seal', 273.6), ('corridor', 282.85), ('interview', 285.8), ('tape', 295.0), ('empty', 302.5), ('open', 314.6), ('papers', 323.6), ('frames', 331.2), ('ch5', 337.35), ('orbit', 337.36), ('meteor', 346.4), ('marks_c', 351.75), ('register_b', 355.5), ('vault', 359.3), ('statue', 366.2), ('finale', 368.4), ('plane', 370.35)]
def film(t, after=True): return t+sum(d for g, d in GAPS if (t >= g if after else t > g))
SH = {}; ks = CUT+[('end', VO)]
for i, (n, t) in enumerate(ks):
    a = film(t, after=not any(abs(t-g) < 1e-6 for g, _ in GAPS)); SH[n] = [a, 0]
o = list(SH); 
for a, b in zip(o, o[1:]): SH[a][1] = SH[b][0]
SH['end'][1] = SH['end'][0]+TAIL; END = SH['end'][1]
F = {n: (round(a*FPS), round(b*FPS)) for n, (a, b) in SH.items()}; NF = F['end'][1]
if __name__ == '__main__':
    json.dump(dict(gaps=GAPS, shots=SH), open(P+'/build/plan.json', 'w')); print(len(SH), 'shots', round(END, 1), 's'); print({n: round(b-a, 1) for n, (a, b) in SH.items()}); assert all(b > a for a, b in F.values())
