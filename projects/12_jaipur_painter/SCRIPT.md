# Maharani Ki Moochh — 30 sec Reel Script

Style: 3D animated cartoon film look (soft light, bade expressive chehre), Jaipur ki purani haveli, vertical 9:16.
Format: narrator + Hindi dialogue + bold Hinglish captions + Rajasthani comedy music.
Kahani: painter Maharani ki tasveer bana raha hai. Jealous pati ghunghat odh ke khud model ban jaata hai, par moochh bahar reh jaati hai.

## Characters

Ye English description har image prompt mein **bina badle** paste karna hai, tabhi chehra same rahega.

| Character | Look (Hinglish) | Personality |
|---|---|---|
| **Ustad Banwari** (painter, 65) | Chhota, gol-matol, badi safed daadhi, narangi bandhani pagdi, kaan ke peeche brush | Mast, seedha-saadha, kala ka deewana |
| **Chandrika** (Maharani, 35) | Lambi, gulabi-peela leheriya lehenga, chaandi ka borla, lambi choti | Smart, shararati |
| **Bhanwar Singh** (pati, 42) | Bahut lamba, patla, HUGE handlebar moochh, chhoti peeli pagdi | Jealous, drama king |

- **BANWARI:** `a short, round 65-year-old Indian painter with a big fluffy white beard, an orange bandhani turban, a sky-blue kurta covered in paint splashes, and a thin paintbrush tucked behind his ear`
- **CHANDRIKA:** `a tall, graceful 35-year-old Rajasthani woman with a long black braid, a silver borla on her forehead, a small nose ring, and a pink-and-yellow striped leheriya lehenga with a matching veil`
- **BHANWAR:** `a very tall, skinny 42-year-old Rajasthani man with an enormous curled black handlebar moustache, thick eyebrows, a small yellow turban, a white angarkha and a mustard waistcoat`

**STYLE** (har prompt ke end mein): `Stylized 3D animated feature film look, big expressive eyes, soft skin shading, detailed fabric. Warm amber and rose color grade. Vertical 9:16. No text, no logos.`

**SETTING:** `an old Jaipur haveli painting studio with pink sandstone arches, carved jali windows, brass pots and canvases`

**NEGATIVE** (sirf Kling 3, `negative_prompt`): `text, subtitles, logo, extra fingers, distorted hands, morphing face, changing clothes, flicker`

## Beat sheet

| # | Time | Kya hota hai | Kyun | Audio |
|---|---|---|---|---|
| 1 | 0–4s | Ghunghat wali "Maharani" pose mein, achanak moochh bahar uchhalti hai | **Hook** | **Narrator:** "Ye Maharani nahi... Maharani ke pati hain!" |
| 2 | 4–8s | Ek ghanta pehle: Ustad asli Maharani ki tasveer bana raha hai | Setup | **Banwari:** "Waah! Hilna mat, Maharani!" |
| 3 | 8–12s | Pati khambe ke peeche se dekh ke jal raha hai | Problem | **Narrator:** "Pati Bhanwar Singh ko... ho gayi jalan!" |
| 4 | 12–16s | Khaali kursi pe Bhanwar ghunghat odh leta hai | Plan | **Narrator:** "Biwi gayi chai peene, aur inhone odh liya ghunghat!" |
| 5 | 16–22s | Ustad paas aake moochh dekhta hai | **Punchline** | **Banwari:** "Maharani... aapki moochh?" **Bhanwar (patli awaaz):** "Ji... khandaani hai!" |
| 6 | 22–26s | Mahal mein moochh wali Maharani ki badi tasveer, bheed taaliyan baja rahi | Payoff | **Narrator:** "Aur wahi tasveer... poore Jaipur mein mashhoor ho gayi!" |
| 7 | 26–30s | Ab Chandrika painter hai, Bhanwar ghunghat mein model | **Loop**: seedha clip 1 se judta hai | **Chandrika:** "Hilna mat, Maharani!" |

## Clips

Har clip ke 2 step: pehle **start frame** (`gemini-3-pro-image`, character sheet reference ke saath), phir wahi photo Kling mein **start frame** banegi.
Prompt mein `[NAAM]`, `[SETTING]`, `[STYLE]` ki jagah upar wala poora text daalna hai.

### Clip 1 (0–4s) — Hook | `kling-3-pro`, 4s, `generate_audio: false`
**Start frame:** Medium close-up, eye level. [BHANWAR] disguised as a queen, sitting very upright on a carved wooden chair, a pink-and-yellow leheriya veil covering his face down to the chin, moustache completely hidden, hands folded daintily. [SETTING], late afternoon. Warm sunlight through the jali from the left. [STYLE]
**Video:** Medium close-up of the veiled figure sitting perfectly still, then the enormous curled moustache springs out from both sides of the veil and wobbles, then settles. The figure freezes. Warm sunlight through the carved window from the left, dust floating in the light. Slow push-in. Playful 3D animated comedy, warm amber and rose color grade.

### Clip 2 (4–8s) — Setup | `kling-4`, 4s, awaaz ke saath
**Start frame:** Medium shot, slight low angle. [BANWARI] standing at a large wooden easel, brush raised, delighted face clearly visible. Behind him, softly out of focus, [CHANDRIKA] poses on a carved wooden chair. [SETTING], bright midday. Soft daylight from the left window. [STYLE]
**Video:** Medium shot of the round old painter with the white beard and orange turban, dabbing paint on the canvas with a flourish while looking towards the seated woman. Static camera. Soft daylight from the left window. Playful 3D animated comedy, warm amber and rose color grade. Audio: the old painter says cheerfully in Hindi: "वाह! हिलना मत, महारानी!" Quiet room, soft brush sounds, no music.

### Clip 3 (8–12s) — Jalan | `kling-3-pro`, 4s, `generate_audio: false`
**Start frame:** Close-up. [BHANWAR] peeking out from behind a pink sandstone pillar, only half his face and one side of the moustache visible, eyes narrowed. [SETTING] blurred behind him. Warm side light from the right, cool shadow on the pillar. [STYLE]
**Video:** Close-up of the skinny man peeking from behind the pillar, his eyes widen and his moustache tips slowly curl upward and tremble with jealousy, then stop. His fingers grip the edge of the pillar. Slow push-in. Warm side light from the right. Playful 3D animated comedy, warm amber and rose color grade.

### Clip 4 (12–16s) — Plan | `kling-3-pro`, 4s, `generate_audio: false`
**Start frame:** Medium shot, eye level. [BHANWAR] sitting on the carved wooden chair, holding a pink-and-yellow leheriya veil above his head with both hands, sly grin. Chair area otherwise empty. [SETTING], late afternoon. Warm sunlight through the jali from the left. [STYLE]
**Video:** Medium shot of the skinny man on the chair pulling the pink-and-yellow veil down over his face in one quick move, then sitting up straight like a queen and holding still. Static camera. Warm sunlight from the left window. Playful 3D animated comedy, warm amber and rose color grade.

### Clip 5 (16–22s) — Punchline | `kling-4`, 6s, awaaz ke saath
**Start frame:** Medium two-shot from the side. On the left [BANWARI] leaning forward, squinting. On the right [BHANWAR] sitting on the carved wooden chair, wearing the pink-and-yellow leheriya veil over his turban and eyes, huge moustache sticking out below it, mouth visible. [SETTING], late afternoon. Warm sunlight from the left. [STYLE]
**Video:** Side two-shot. The round old painter leans in and points his brush at the moustache, the veiled skinny man shyly tilts his head. Static camera. Warm sunlight from the left. Playful 3D animated comedy, warm amber and rose color grade. Audio: the old painter asks slowly in Hindi, confused: "महारानी... आपकी मूँछ?" After a short pause the veiled man replies in Hindi in a fake high-pitched voice: "जी... ख़ानदानी है!" Quiet room, no music.

### Clip 6 (22–26s) — Payoff | `kling-3-pro`, 4s, `generate_audio: false`
**Start frame:** Wide shot from behind a small crowd in colorful Rajasthani clothes, looking up at a huge gold-framed oil painting of a veiled queen with an enormous curled black moustache. Grand Jaipur palace hall with painted arches and brass lamps, evening. Warm lamp light from above. [STYLE]
**Video:** Wide shot of the crowd clapping and raising their hands in front of the huge gold-framed painting. The painting itself stays still. Slow crane up towards the painting. Warm lamp light from above. Playful 3D animated comedy, warm amber and rose color grade.

### Clip 7 (26–30s) — Loop | `kling-4`, 4s, awaaz ke saath
**Start frame:** Medium shot. [CHANDRIKA] at the wooden easel holding a brush and palette, mischievous smile, face clearly visible. Behind her, softly out of focus, a veiled figure in a pink-and-yellow leheriya veil sits very upright on the carved wooden chair, moustache hidden. [SETTING], late afternoon. Warm sunlight through the jali from the left. [STYLE]
**Video:** Medium shot of the woman at the easel pointing her brush playfully towards the veiled figure behind her, then smiling. Slow push-in. Warm sunlight from the left. Playful 3D animated comedy, warm amber and rose color grade. Audio: the woman says teasingly in Hindi: "हिलना मत, महारानी!" Quiet room, no music.

## Kling 3 aur Kling 4 dono kyun
Kling 3 ki awaaz Hindi support nahi karti; Kling 4.0 karta hai (https://kling.ai/blog/kling-4-vs-3).
Isliye jahan munh se dialogue bolna hai (2, 5, 7) wahan Kling 4, baaki jagah sasta Kling 3 bina awaaz.

- Ustad ki awaaz clip 2 aur 5 mein alag lag sakti hai. Tab dono lines `eleven_v4` se banao (Sanjay, `PboFIQ6kckfADmG3UQYF`) aur `eleven_lipsync_v1` se munh match karo. Uska kharcha alag hai, abhi estimate nahi hua.

## Voice aur music
- **Narrator (1, 3, 4, 6):** Anand Bhidu `9nC1whdLrvjfHf0WgaUY`, `eleven_v4`. Text `voice_lines.txt` mein.
- **Free option:** `python3 tools/piper_voice.py projects/12_jaipur_painter/voice_lines.txt projects/12_jaipur_painter/audio --pace 1.0`
- **Music:** `eleven_music_v2_5`, instrumental, 32s: `Playful Rajasthani folk comedy, bouncy dholak, morchang twang, plucky ravanahatha, sneaky pauses, bright happy ending`
- **Sound effects (optional):** clip 1 moochh par "boing", clip 6 taaliyan.

## Kharcha (ElevenLabs credits, 26 Dec 2026 ka estimate)

| Kaam | Hisaab | Credits |
|---|---|---|
| Character sheets + start frames | 10 images × ~1,890 | ~18,900 |
| Kling 3 bina awaaz (1, 3, 4, 6) | 4 × 2,806 | ~11,230 |
| Kling 4 Hindi (2, 5, 7) | 5,889 + 8,833 + 5,889 | ~20,610 |
| Narrator + music | | ~530 |
| **Total, sab pehli baar mein sahi** | | **~51,300** |

Kuch clips dobara banane padte hain, isliye ~80,000 credits rakh ke chalo. Har paid step se pehle poochna hai.

## Banane ka order
1. 3 character sheets. Chehre pasand aane par hi aage.
2. 7 start frames → `images/01.png` … `07.png`.
3. Pehle **sirf clip 5** banao: isme Hindi, lip-sync aur joke teeno test ho jaate hain.
4. Baaki clips → `clips/01.mp4` … `07.mp4`.
5. Kling 4 clips ki awaaz nikaalo (assemble tool clip ki apni awaaz hata deta hai):
   `for n in 02 05 07; do ffmpeg -y -i clips/$n.mp4 -vn -c:a libmp3lame audio/${n}_clip.mp3; done`
6. `cues.txt` ke time clip 2, 5, 7 ki asli awaaz se milao.
7. `python3 tools/assemble_reel.py projects/12_jaipur_painter/shots.json`

## Caption style
Moti white font, black outline, neeche-beech mein; har line 2–4 shabd.

## Free 2D version (bina credits)
Yahi kahani code se bane 2D cartoon mein: `cartoon2d/`. Awaaz Piper, music aur effects synth. Kling version isse alag hai (`shots.json`).

```
python3 cartoon2d/make_audio.py                      # awaaz, music, munh ka data, cues
python3 cartoon2d/render.py                          # clips/2d_film.mp4 (sirf kuch frame: render.py 5:3.6)
python3 ../../tools/assemble_reel.py shots_2d.json   # final/maharani_ki_moochh_2d.mp4
```
Piper voices chahiye: hi_IN-pratham-medium, hi_IN-priyamvada-medium.
