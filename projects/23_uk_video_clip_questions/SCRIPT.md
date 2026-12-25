# 23 · UK theory test: video clip questions (demo)

9:16, English, Voice C (VoxCPM2, free). One 21 second driving clip from the driver's seat, then three questions with four answers each, like the video part of the multiple-choice test.
Our own 3D clip, place names and questions. Nothing is copied from the DVSA or from an app; the video says that it is not connected to the DVSA.

| Clip time | What happens | Question | Answer | Rule |
|---|---|---|---|---|
| 2-10 s | Cyclist ahead, two cars come the other way, then the driver passes with room | Why did the driver wait before passing the cyclist? | Cars were coming the other way | Highway Code 163 |
| 10-17 s | Someone waits at a zebra crossing, the driver stops | The person was still on the pavement. Why did the driver stop? | To give way to someone waiting | Highway Code 195 |
| 17-21 s | Direction sign and lane arrows before a roundabout | You want to go to Hillford. Which lane should you use? | The right-hand lane | Highway Code 186 |

## Sources (checked 25 December 2026)

- 50 questions in 57 minutes, three about a short, silent video that can be watched as often as you like: https://www.gov.uk/theory-test/multiple-choice-questions
- Pass mark 43 out of 50: https://www.gov.uk/theory-test/pass-mark-and-result
- Rules 163, 186 and 195: https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203

## Build

Texts are in `episodes.py`, the world of the clip in `world1.js`, the layout in `scene.js`. Uses the stage of project 22.

```
python3 episodes.py                      # script_en.json
cd ../.. && VOICE_LANG=en $VS/.venv/bin/python tools/voicestudio_batch.py projects/23_uk_video_clip_questions/script_en.json projects/17_uk_road_signs/audio/ref_c.wav projects/23_uk_video_clip_questions/audio/en 215
cd - && python3 words.py 1 && bash build.sh 1   # final/UK_Video_Clip_01.mp4
```
A new clip = a new entry in `EP`, its times in `SEG` (soundtrack.py), a `worldN.js` and its answer cameras in `scene.js`.
