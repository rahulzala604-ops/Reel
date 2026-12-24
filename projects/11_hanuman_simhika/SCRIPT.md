# Chhaya Ka Jaal (Hanuman ji aur Simhika) — 45 sec Reel Script

Style: cinematic 3D animated film look, dark ocean vs golden glow, vertical 9:16.
Format: koi dialogue ya caption nahi, sirf music + sound effects. Aakhir mein title.
Reference se sirf mood liya hai (andhera, glow, bada rakshas, sunrise ending).
Characters, jagah, kahani aur shots apne hain.

## Kahani

Sundara Kanda, sarga 1: Lanka jaate hue rakshasi Simhika samudra se Hanuman ji ki
parchhai pakad leti hai. Woh bade hote hain, phir chhote hokar uske munh mein
jaate hain, use andar se haraate hain aur Lanka ki taraf nikal jaate hain.

- https://www.greenmesg.org/bharatavarsha/scriptures/itihasas/valmiki_ramayana/sundara_kanda/southern_sea_to_lanka-hanuman_encountering_simhika.php
- https://en.wikipedia.org/wiki/Simhika

Khoon nahi dikhana: rakshasi sunehri roshni mein bikhar jaati hai.

## Characters

| Character | Look | Personality |
|---|---|---|
| **Hanuman ji** | young strong vanara, warm golden-brown fur, noble monkey face, long tail, amber eyes, orange tilak, small gold crown, gold earrings, saffron dhoti, gold gada | shaant, nidar, bhakti se bhare |
| **Simhika** | colossal sea demoness, blue-black barnacled skin, coral horns, kelp hair, pale crimson glowing eyes, huge jaws | chaalaak, bhookhi |

## Prompts

STYLE (har prompt ke end mein): original character design, cinematic 3D animated
feature film, volumetric light, rich detail, vertical 9:16, no text, no watermark, no blood.

Sheet A: character model sheet of Hanuman ji (look upar ki table se), front, side, back, 4 expressions, plain grey background.
Sheet B: character model sheet of Simhika (look upar ki table se), full body, head close-up, open jaws, plain grey background.

Sheet ko har shot mein reference ki tarah jodna hai.

## Shots (9 x 5 sec)

| # | Time | Visual / image prompt | Motion | Audio |
|---|---|---|---|---|
| 1 | 0–5s | Wide: Hanuman tiny and glowing gold, flying over an endless dark indigo ocean under storm clouds | camera rushes over waves, catches up with him | hawa, dheemi drum |
| 2 | 5–10s | Extreme close-up of Hanuman's calm face, amber eyes, fur in the wind | eyes narrow, he senses danger | hawa ruk jaati hai |
| 3 | 10–15s | Top view: his shadow on the water, a giant clawed hand rising from below to grip the shadow | claws close on the shadow, he jerks to a stop | gehra boom |
| 4 | 15–20s | Simhika's colossal head rises from the sea, crimson eyes, water pouring off coral horns, Hanuman a gold speck before her | she rises, jaws begin to open | dahaad |
| 5 | 20–25s | Hanuman grown mountain-sized among the clouds, gada on shoulder, facing Simhika | he grows, lightning behind him | drums tez |
| 6 | 25–30s | Tiny glowing Hanuman diving into the vast dark jaws | he shrinks and shoots in, jaws slam shut, black | sannata |
| 7 | 30–35s | Simhika's dark silhouette with golden cracks of light spreading across her | cracks spread, light bursts out | dil ki dhadkan, phir blast |
| 8 | 35–40s | Hanuman bursts upward through a column of golden water and sparks | slow motion, sparks scatter over the sea | shankh |
| 9 | 40–45s | Sunrise, calm sea, Hanuman flying with folded hands toward the golden city of Lanka on the horizon | slow pull back | shaant bansuri, ghanti |

Music prompt: epic Indian cinematic instrumental, dhol and taiko, conch shell, low
strings, silence at 28s, golden burst at 33s, peaceful bansuri ending, no vocals, 47 seconds.

## Free 3D version (Blender, ElevenLabs credits nahi lagte)

Upar ke prompts AI video ke liye hain. Free version `film/` mein hai, 10 shots, 45 sec:
Python 3.13 venv mein `pip install bpy numpy scipy scikit-image pillow`, phir is folder se:

1. `python film/sculpt.py` characters banata hai
2. `BPY=<venv python> film/render_all.sh` saare frames (`film/jobs.txt` ko `build/` mein copy karke), ~1h40 on 4 cores
3. `python film/score.py` music + sound effects
4. `python film/finish.py final/hanuman_simhika.mp4` glow, title, final mp4
