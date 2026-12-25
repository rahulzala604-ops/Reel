# 12 — Lift Ki Rassi Toot Jaye To?

What-if explainer, 8 shots, ~65 s.

## Changed from the production script, after checking the facts
- "Bijli girne se bhi kam chance" had no source, so the video says "behad durlabh". "Sabse surakshit sawari" became "sabse surakshit sawariyon mein se ek".
- "Ek cable akeli poori lift utha sakti hai" became "ek toote, toh baaki sambhal leti hain".
- Buffer is described as absorbing the last jolt, not as stopping a full free fall.

Sources: 4-8 ropes, governor, safeties: https://science.howstuffworks.com/science-vs-myth/everyday-myths/question730.htm
Lie flat (Eliot Frank, MIT) and why jumping fails: https://www.livescience.com/33445-how-survive-falling-elevator.html , https://van.physics.illinois.edu/ask/listing/139

## Build (free, offline: no ElevenLabs credits)
```
pip install bpy piper-tts                      # Blender 5.3 as a Python module, Hindi voice
python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium
python3 tools/piper_voice.py projects/12_lift_rassi/voice_lines.txt projects/12_lift_rassi/audio --pace 0.92 --pause 0.22
tools/render_all.sh projects/12_lift_rassi               # 3D shots, resumable (scene.py, timing.json)
python3 tools/finish_story.py projects/12_lift_rassi     # captions.txt + edit.py -> final/
```
`timing.json` holds each shot's length (voice + 0.4 s); re-make it if the voice changes.
