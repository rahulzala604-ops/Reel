# 13 — Chor Banam Bank: ATM Ki Ladai

Awareness reel, 10 shots, ~74 s. No real bank name or logo, the thief stays masked, no device is explained.

## Changed from the production script
- "Machine chehra pehchanti hai, turant alarm" became "shak wali harkat record ho jaati hai" (not every ATM has AI cameras).
- Added the 1930 cyber-fraud helpline to the ending.

Sources: never share PIN/OTP: https://en.vikaspedia.in/viewcontent/financial-education/financial-frauds/modus-operandi-and-precautions-to-be-taken-against-fraudulent-transactions-banks?lgn=en
QR cash withdrawal (ICCW): https://www.npci.org.in/what-we-do/nfs/product-overview/interoperable-cardless-cash-withdrawal , https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12321

## Build (free, offline: no ElevenLabs credits)
```
pip install bpy piper-tts                      # Blender 5.3 as a Python module, Hindi voice
python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium
python3 tools/piper_voice.py projects/13_chor_vs_bank/voice_lines.txt projects/13_chor_vs_bank/audio --pace 0.92 --pause 0.2
tools/render_all.sh projects/13_chor_vs_bank               # 3D shots, resumable (scene.py, timing.json)
python3 tools/finish_story.py projects/13_chor_vs_bank     # captions.txt + edit.py -> final/
```
`timing.json` holds each shot's length (voice + 0.4 s); re-make it if the voice changes.
