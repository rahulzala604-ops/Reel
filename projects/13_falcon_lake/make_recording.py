"""SCRIPT.md ki narration -> RECORDING.txt, fact corrections ke saath. Har badlaav exactly ek baar milna chahiye."""
import re
from pathlib import Path
H = Path(__file__).parent
FIX = [
 ("uske pet par ek aisa nishaan bana hota hai — barabar doori par bane jale hue gol nishaan — jaise kisi machine ne uske shareer par apni mohar laga di ho. Lekin",
  "uske pet par jalne ke nishaan hote hain — sikke jitne bade. Aur uski jali hui baniyaan par ek jaali jaisa nishaan — jaise kisi machine ne apni mohar laga di ho. Kam se kam, us aadmi ne duniya ko yahi bataya. Lekin"),
 ("to 58 saal baad bhi Canada ki sarkaar ki file me iske aage \"unsolved\" kyun likha hai?",
  "to lagbhag 60 saal baad bhi koi pakka jawab kyun nahi mila?"),
 ("UFO shabd usne nahi bola. Kyunki use pata tha — woh shabd bolte hi koi uski baat par yakeen nahi karega. Lekin do din baad, jab ek akhbaar wala uske ghar ki ghanti bajayega, to",
  "Doctor ko usne poori baat nahi batayi. Jabki kuch hi ghante pehle, woh constable ko do \"spaceship\" ki baat bata chuka tha. Aur do din baad, jab uski kahani akhbaar me chhapegi, to"),
 ("ghatna se pichhli raat Michalak ne baar me kai beer pi thi. Yahi",
  "ghatna se pichhli raat Michalak ne baar me kai beer pi thi. Constable Solotki ne bhi report me likha tha ki woh hangover me lag raha tha — halaanki sharab ki badbu use nahi aayi. Yahi"),
 ("26 June ko, adhikariyon ke", "June ke aakhir me, adhikariyon ke"),
 ("Lekin ek baat tay ho gayi — us chattaan par kuch to tha jo wahan hona nahi chahiye tha.",
  "Us chattaan par radiation thi, yeh tay ho gaya. Woh wahan aayi kaise — yeh kabhi tay nahi hua."),
 ("Raksha Mantri ne sansad me keh diya", "Raksha Mantri ne keh diya"),
 ("Andhere me chamakne wala. Canada ke itihaas ka pehla aisa sikka. Sirf", "Andhere me chamakne wala. Sirf"),
 ("Lekin asal file? Canada ke Department of National Defence ki file me is case ke aage aaj bhi ek hi shabd likha hai — unsolved. CBC",
  "Lekin asal sawaal? Uska pakka jawab aaj tak kisi file me nahi hai. CBC"),
 ("Nishaan asli the — ye doctor kehte hain. Mitti me radiation asli tha — ye lab kehta hai.",
  "1967 ki jalan asli thi — ye hospital ka record kehta hai. Mitti me radiation asli tha — ye lab kehta hai."),
 ("wohi pal: — jungle", "wohi pal — jungle"),
]
s = (H/'SCRIPT.md').read_text().split('## SCRIPT\n')[1].split('**[Samapt]**')[0]
import sys
ORIG = '--spoken' in sys.argv   # the voiceover was read from the first script, so timing uses its words
for a, b in ([] if ORIG else FIX):
    assert s.count(a) == 1, (s.count(a), a[:60])
    s = s.replace(a, b)
out = []; words = 0
for part in re.split(r'\*\*\[(.+?)\]\*\*', s)[1:]:
    part = part.strip()
    if re.match(r'(COLD|Chapter)', part): out.append(f'\n=== {part} ===\n'); continue
    words += len(part.split())
    out += [x.strip() for x in re.split(r'(?<=[.?!])(?<!A\.)(?<!\bG\.)(?<!\.\.\.)\s+(?=[A-Z"0-9])', part)]
if ORIG:   # short lines for captions and cues
    L = []
    for x in [x for x in out if not x.startswith('\n')]:
        q = [x]
        while max(len(y.split()) for y in q) > 15:
            i = max(range(len(q)), key=lambda i: len(q[i].split())); w = q[i].split(); n = len(w)
            c = [j for j in range(3, n-2) if w[j-1][-1] in ',—:.?"' or w[j] == '—' or w[j] in ('aur', 'lekin', 'to', 'jo', 'ki', 'jab', 'jahan', 'jisme')]
            j = min(c, key=lambda j: abs(j-n/2)-(3 if w[j-1][-1] in ',—.?"' or w[j] == '—' else 0)) if c else n//2
            q[i:i+1] = [' '.join(w[:j]), ' '.join(w[j:])]
        L += [re.sub(r'^— ', '', y).replace(' —', ',').replace(',,', ',').strip() for y in q]
    (H/'SPOKEN.txt').write_text('\n'.join(L)+'\n'); print(len(L)); sys.exit()
(H/'RECORDING.txt').write_text('\n'.join(out).strip()+'\n'); print(words, 'shabd', len(out), 'lines')
