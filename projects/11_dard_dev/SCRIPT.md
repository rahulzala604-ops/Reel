# 11 — Dard Dev vs Desi Heroes (~45 sec Reel)

Idea: the user's reference reel (period cramps shown as characters inside the body)
set the theme and mood only. Story, characters, setting and jokes here are our own.

Style: high-quality 3D animated movie look, warm and funny. Real world = a Bengaluru
startup office. Inside world = "Pet Nagar", a soft cartoon town of rounded peach and
coral hills, warm glowing lanterns, at night under a stormy purple sky.
Format: character dialogue in Hindi (Devanagari for the voice) + bold Roman-Hinglish
captions + light comedy music.

## Characters

| Character | Look | Personality |
|---|---|---|
| **Priya** (25) | Indian woman, warm brown skin, big brown eyes, long black hair in a loose side braid, small black bindi, silver jhumkas, mustard-yellow cotton kurta with tiny white flowers, blue office ID lanyard | Hard-working, funny, doesn't give up |
| **Dard Dev** | Grumpy dark violet-grey storm cloud, thick angry eyebrows, tiny arms, holds crackling yellow lightning bolts like twisted ropes, tiny dented golden crown tilted on top | Loud, dramatic, a bully who melts in warmth |
| **Adrak Bhai** | Dented steel chai kettle, ginger-root moustache, red-checked gamchha round his neck, steam puffing from the spout | Tapori hero, big entry |
| **Haldi Nani** | Small steel tumbler of golden turmeric milk, round gold glasses, little white hair bun on top, cardamom-green shawl | Sweet, calm, wise |
| **Ajwain Chacha** | Small brown paper pouch of carom seeds, white handlebar moustache, Gandhi cap, throws seeds like sparkly confetti | Funny uncle, firecracker energy |

## Shots

| # | Image | Line (voice) | Caption |
|---|---|---|---|
| 01 | Priya presenting in meeting, freezes, hand on belly [OFFICE, 11:30 AM] | Priya: "नहीं... नहीं... अभी नहीं! प्रेज़ेंटेशन के बीच में?!" | Nahi... nahi... abhi nahi! / Presentation ke beech mein?! |
| 02 | Pet Nagar: Dard Dev lands on a hill in a lightning flash | Dard Dev: "हा हा हा! महीने का मेरा दिन आ गया!" | Ha ha ha! / Mahine ka mera din aa gaya! |
| 03 | Dard Dev twisting the coral hills with lightning ropes | Dard Dev: "मरोड़ो! और ज़ोर से मरोड़ो!" | Marodo! / Aur zor se marodo! |
| 04 | Priya slumped at her desk, wincing, colleagues blurred | Priya: "बस पाँच मिनट का ब्रेक... प्लीज़!" | Bas paanch minute ka break... / please! |
| 05 | Priya opens her tote: steel flask, turmeric-milk tumbler, ajwain pouch, sticky note "Maa" with heart | Priya: "माँ... तुम सच में जीनियस हो।" | Maa... / tum sach mein genius ho. |
| 06 | Adrak Bhai flies into Pet Nagar on a steam jet | Adrak Bhai: "डरो मत! अदरक भाई आ गया!" | Daro mat! / Adrak Bhai aa gaya! |
| 07 | Haldi Nani glows golden, warm light over the hills | Haldi Nani: "बेटा, गरम हल्दी दूध... सब ठीक हो जाएगा।" | Beta, garam haldi doodh... / sab theek ho jayega. |
| 08 | Ajwain Chacha throws sparkling seeds at Dard Dev | Ajwain Chacha: "अजवाइन का तड़का! ले झटका!" | Ajwain ka tadka! / Le jhatka! |
| 09 | Dard Dev melting/shrinking in the warm steam, crown slipping | Dard Dev: "अरे अरे... ये गर्मी... मैं पिघल रहा हूँ!" | Arre arre... ye garmi... / main pighal raha hoon! |
| 10 | Tiny Dard Dev puff flies away; three heroes cheer | Dard Dev: "अगले महीने फिर आऊँगा!" Adrak Bhai: "हम भी यहीं हैं!" | Agle mahine phir aaunga! / Hum bhi yahin hain! |
| 11 | Priya back at the screen, confident, colleagues clapping | Priya: "तो... जैसा मैं कह रही थी!" | Toh... jaisa main keh rahi thi! |
| 12 | Priya relaxed with chai at her desk, the 3 heroes as tiny steam-shapes | Priya: "अपनी उस दोस्त को टैग करो, जो हर महीने ये जंग लड़ती है!" | Us dost ko tag karo / jo har mahine ye jung ladti hai! 💪 |

End text (small): "Dard bahut zyada ho toh doctor se zaroor milo."

## Voices (ElevenLabs, eleven_v4)
Priya: Samayra (Ua4R1CJiAyEuel77KL9B). Dard Dev: Devrath (m5FhT9sHR5LhnjO9zFtk).
Adrak Bhai: Anand Bhidu (9nC1whdLrvjfHf0WgaUY). Haldi Nani + Ajwain Chacha: see shots.json notes.

## Caption style
Bold white, black outline, lower-middle, karaoke pop, 2-4 words per line.

## Build notes
- ElevenLabs flow: S0abFPVCMZlbUE2wqvJA (sheet nodes: Priya SsPTO7sttVIv0iy4MCiV,
  Dard Dev QEh2SlppBsr0m2p2MviB, heroes BhGLrtiiQHWgr3olhJLJ).
- Haldi Nani voice: Dulari Didi (wSMP2ehaozb5I36yi8vg). Ajwain Chacha: Sanjay (PboFIQ6kckfADmG3UQYF).
- Tags (tools/story_overlay.py tag): 01 "OFFICE, 11:30 AM", 02 "PET NAGAR", 11 "10 MINUTE BAAD".
- 10_victory_lift.png = 10_victory.png moved up 480 px (the heroes sat under the Reels UI),
  bottom filled with blurred ground (see git history of this file for the PIL snippet).
- `python3 make_spec.py` pads each voice (0.15 s lead, 0.35 s tail, 2 s on the last shot)
  and splits captions at WhisperX word times (SPLIT in make_spec.py).
- Output: final/Dard_Dev_vs_Desi_Heroes.mp4, 58.1 s, -14.1 LUFS, check.py passes.

## Cost (ElevenLabs credits)
3 sheets (flash, 16:9) 1,260 · 9 scenes with 1 reference 5,670 · 3 scenes with 2 references
2,517 · 13 voice lines 386 · music 442. Total ~10,275. Note: flash images with a
reference cost 630 (839 with two), not 315.
