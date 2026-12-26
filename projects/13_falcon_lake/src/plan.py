from kd import TM, FPS, cue
START = [('d3_cold', 0), ('d3_ctouch', 8), ('d3_cblast', 11), ('burnrun', 13), ('mohar', 14), ('skyq', 18), ('unsolved', 19), ('titlecard', 23),
 ('name', 25), ('route', 26), ('factory', 27), ('threecards', 29), ('trek', 30), ('quartz', 32), ('motel', 33), ('bar', 35), ('remember', 37), ('dawnout', 40), ('policefile', 42),
 ('hammer', 44), ('geese', 47), ('statement', 49), ('d3_descend', 50), ('spyplane', 58), ('sketch', 62), ('d3_rock', 64), ('halfhour', 70), ('d3_door', 71), ('langs', 75), ('silence', 82), ('d3_touch', 83),
 ('d3_turn', 92), ('gridclose', 93), ('d3_blast', 95), ('burnshirt', 99), ('d3_takeoff', 101), ('sick', 104), ('road', 105), ('solotki', 108), ('capburn', 111), ('bus', 113), ('hospital', 115), ('whisper', 118), ('doorbell', 120), ('twocountries', 122),
 ('tribune', 124), ('investigators', 126), ('crowdwant', 130), ('photo23', 131), ('onefoot', 134), ('weight', 137), ('headok', 138), ('labitems', 139), ('thermal', 141), ('turnpoint', 144), ('helisearch', 145), ('found', 146), ('beerproof', 149), ('truthq', 151), ('sneak', 154), ('samples', 158), ('radioactive', 160), ('housescan', 162), ('crevice', 163), ('theories', 167), ('y1968', 172), ('compare', 176), ('mayo', 177), ('silver', 181), ('condon', 186), ('verdicts', 188), ('d3_empty', 191),
 ('cadieux', 193), ('pamphlet', 197), ('stanq', 200), ('smellmorn', 205), ('bookstan', 208), ('coin', 209), ('archive', 215), ('tour', 218), ('dndfile', 219), ('cbc', 223), ('maybe', 224), ('evidence', 229), ('d3_empty2', 232), ('cooper', 233), ('endcard', 237)]
CHAP = (25, 44, 87, 124, 193)
END = 887.4
F = [0]+[round((TM[l]['s']-.14)*FPS) for _, l in START[1:]]+[round(END*FPS)]
SC = [(n, F[i], F[i+1]) for i, (n, _) in enumerate(START)]
S = {n: (a/FPS, b/FPS) for n, a, b in SC}
# 3D shots: seconds of the events inside each shot, then which scene shows which shot from which second
_q = lambda n, *t: [round(x-S[n][0], 2) for x in t]
Q3 = [_q('d3_cold', 14, cue(7, 'awaazein')), [0]+_q('d3_descend', cue(52), cue(55, 'udi'), cue(57)+.2), _q('d3_rock', cue(65)+.3, cue(66, 'baingani'), cue(67)), _q('d3_door', cue(71, 'darwaza'), cue(73), cue(74, 'awaaz')),
 _q('d3_touch', cue(83, 'band')+.5, cue(88)+.6, cue(89, 'chhua')+.1, cue(90, 'pighal'), cue(91)+.1), _q('d3_turn', cue(92, 'ghumne')-1.2, cue(94), cue(97)-.05, cue(98, 'chhaati')), _q('d3_takeoff', cue(101, 'uthi')-.3, cue(101, 'door')-.4, cue(102, 'gayab')), []]
D3S = [S['d3_cold'], S['d3_descend'], S['d3_rock'], S['d3_door'], S['d3_touch'], (S['d3_turn'][0], S['d3_blast'][1]+4.2), S['d3_takeoff'], max(S['d3_empty'], S['d3_empty2'], key=lambda s: s[1]-s[0])]
D3L = [b-a for a, b in D3S]
D3 = dict(d3_cold=(0, 0), d3_descend=(1, 0), d3_rock=(2, 0), d3_door=(3, 0), d3_touch=(4, 0), d3_turn=(5, 0), d3_blast=(5, S['d3_blast'][0]-S['d3_turn'][0]), d3_takeoff=(6, 0), d3_empty=(7, 0), d3_empty2=(7, 0),
 d3_ctouch=(4, Q3[4][3]-(cue(10, 'pighal')-S['d3_ctouch'][0])), d3_cblast=(5, Q3[5][3]-(cue(12, 'lapet')-S['d3_cblast'][0])))
if __name__ == '__main__':
    print([(n, round((b-a)/30, 1)) for n, a, b in SC]); print(Q3, D3L, D3, sep='\n')
    for n, (i, o) in D3.items(): assert o >= 0 and o+S[n][1]-S[n][0] <= D3L[i]+.05, n
