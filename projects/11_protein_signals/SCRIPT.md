# 11 — Protein ke 5 Signal (2D animation explainer)

Style: code se bani flat 2D animation (canvas, koi AI image nahi), original characters, 9:16, 63 s.
Awaaz: Piper hi_IN-pratham-medium (free). Music + sound effects: build_audio.py mein synth (free, original).

Banane ke liye (repo root se):
`python3 projects/11_protein_signals/build_audio.py && node projects/11_protein_signals/render.js`
Preview: anim.html browser mein kholo. Text/voice badalna: voice_lines.txt, phir build_audio.py --revoice.

## Prompt 1 + 2: symptom, nazarandaaz karne ki keemat, galat dhaarna
| # | Dost ko kaise bolenge | Ignore kiya toh | Galat dhaarna | Sahi baat |
|---|---|---|---|---|
| 1 | "Yaar, abhi toh khaaya tha, phir bhookh!" | Din bhar biscuit-namkeen, extra calories | "Main laalchi hoon" | Protein pet bhara hone ka ehsaas badhata hai (short-term studies) |
| 2 | "Har taraf mere hi baal!" | Mehnge shampoo par paisa, asli wajah chhupi rehti hai | "Shampoo kharab hai" | Protein ya iron ki kami bhi ek wajah ho sakti hai |
| 3 | "Bas, do minute ruk jao" (seedhi par) | Taakat ghatti hai, roz ke kaam bhaari lagte hain | "Umar ho gayi" | Kam protein se muscles kamzor pad sakti hain |
| 4 | "Phir se zukaam? Seriously?" | Chhuttiyan, baar-baar dawai | "Mausam kharab hai" | Immune system ko bhi protein chahiye |
| 5 | "Ye chot ab tak theek nahi hui?" | Infection ka khatra | "Cream laga lo" | Ghaav bharne mein protein lagta hai; diabetes bhi jaanchein |

## Prompt 3: 10 hooks (har ek 15 shabd se kam)
1. Ek ghante mein phir bhookh? Laalach nahi, plate mein protein kam ho sakta hai.
2. Kanghi mein guchha? Sirf shampoo nahi, protein ya iron kam ho sakta hai.
3. Do manzil mein thak gaye? Sirf umar nahi, protein bhi kam ho sakta hai.
4. Baar-baar zukaam? Sirf mausam nahi, khaane mein protein bhi dekho.
5. Chot bharti nahi? Sirf cream nahi, protein aur sugar dono check karo.
6. Shaam ko biscuit chahiye? Willpower nahi, lunch mein protein kam ho sakta hai.
7. Diet mein baal jhade? Sirf stress nahi, protein bhi kam ho sakta hai.
8. Weight ghata, taakat bhi? Sirf fat nahi, muscle bhi ghati ho sakti hai.
9. Dibba kholne mein dikkat? Sirf umar nahi, muscles ko protein kam pad sakta hai.
10. Nashte ke baad jaldi bhookh? Pet kharab nahi, protein kam ho sakta hai.

## Sources
Page khol kar milaye gaye: AAD, Cleveland Clinic, Newcastle 85+. Sirf search summary se: Harvard (ghaav), PubMed (bhookh), ICMR-NIN (3:1).
Cleveland Clinic: protein ki asli kami mein aksar ek nahi, kai lakshan saath dikhte hain.
- Bhookh: https://pubmed.ncbi.nlm.nih.gov/32768415/ (long-term asar abhi pakka nahi)
- Baal: https://www.aad.org/public/diseases/hair-loss/treatment/tips
  Dhyan: Harvard ke mutabik theek se khaane wale logon mein baal jhadne ki aam wajah protein nahi hoti:
  https://www.health.harvard.edu/skin-and-hair-health/can-insufficient-protein-intake-cause-hair-loss
- Kamzori, ghaav, energy: upar wala Harvard page; bujurgon mein taakat: https://pmc.ncbi.nlm.nih.gov/articles/PMC6295979/
- Immunity: https://health.clevelandclinic.org/protein-deficiency-symptoms (saboot zyada-tar gambhir kami ka hai)
- Anaaj:daal 3:1: https://www.nin.res.in/dietaryguidelines/pdfjs/locale/DGI24thJune2024fin.pdf
