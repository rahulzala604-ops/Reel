# Diya aur Toofan — 11.5 sec short film

Style: clay-miniature gali, raat ka toofan, vertical 9:16. Koi dialogue nahi; end mein "Shubh Deepavali".
Poori film code se bani hai (GLSL renderer + synthesised sound), ElevenLabs credits: 0.

**Kahani:** Toofan ek chhote diye ko lagbhag bujha deta hai, par wahi hawa uski aakhri
chingaari udakar gali ke pehle diye par gira deti hai. Ek se doosra jalta hai, mandir tak
gali roshan ho jaati hai, aur ek chingaari ghar lautkar pehle diye ko phir se jala deti hai.

| Time | Visual | Sound |
|---|---|---|
| 0–1.3s | Diya akela, hawa shuru | hawa, baarish |
| 1.3s | Bijli: gali ke bujhe diye dikhte hain | thunder |
| 1.7–4.3s | Jhonke, lau chhoti hoti hai, sirf angaara bachta hai | hawa, phir khamoshi + dhadkan |
| 4.35s | Hawa chingaari uda le jaati hai | shimmer |
| 5.25–7.5s | 14 diye ek ke baad ek | har diye par santoor note |
| 7.66s | Mandir roshan | ghanti |
| 8.42s | Chingaari laut aati hai, diya bhadakta hai | poora chord |
| 8.95–9.95s | Diye ki chingaari aasman mein "Shubh Deepavali" likhti hai | shimmer, do notes |
| 10.55s | Diya muskurata hai | halka note |

## Banana

`pip install moderngl opencv-python-headless scipy`, phir `bash make.sh workprint` (540p) ya `bash make.sh master` (1080p).
Saare events ka time `story.py` mein hai; picture aur sound dono wahi padhte hain.
