# 11 — Uttarkashi: 41 Mazdoor, 17 Din

3D recreation, 9 shots, ~73 s. Characters are stylised and are nobody's likeness.

## Changed from the production script, after checking the facts
| Script said | Video says | Source |
|---|---|---|
| Machine broke at 57 m | ~47 m (46.9 m reported; other outlets say 45-47 m) | https://www.thenewsminute.com/news/uttarakhand-tunnel-rescue-comes-to-halt-after-auger-machine-breaks |
| "Andar na roshni thi" | Line removed: the tunnel had electricity and light | https://www.cbsnews.com/news/india-tunnel-collapse-uttarakhand-silkyara-dandalgaon-workers-trapped-rescue-effort/ |
| Rat-hole miners | Kept | https://www.tribuneindia.com/news/india/rat-hole-mining-technique-behind-successful-rescue-566912 |
| Camera through the 6-inch pipe, 21 Nov | Kept | https://scroll.in/latest/1059377/scroll_in |
| 41 rescued on day 17, 28 Nov 2023 | Kept | https://www.wikipedia.org/wiki/Uttarakhand_tunnel_rescue |

## Build (free, offline: no ElevenLabs credits)
```
pip install bpy piper-tts                      # Blender 5.3 as a Python module, Hindi voice
python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium
python3 tools/piper_voice.py projects/11_uttarkashi_41/voice_lines.txt projects/11_uttarkashi_41/audio --pace 1.05 --pause 0.35
tools/render_all.sh projects/11_uttarkashi_41               # 3D shots, resumable (scene.py, timing.json)
python3 tools/finish_story.py projects/11_uttarkashi_41     # captions.txt + edit.py -> final/
```
`timing.json` holds each shot's length (voice + 0.4 s); re-make it if the voice changes.
