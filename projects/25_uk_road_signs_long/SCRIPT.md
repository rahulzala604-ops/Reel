# UK road signs: one long 16:9 video

The 26 road sign quizzes of project 22 in one video: 208 questions, about 35 minutes, English, Voice C, 0 credits.
The picture sits on the right, the question, answers and countdown on the left (`tools/drive3d/wide.js`). The 9:16 videos stay as they were.

- `parts.py`: names of the parts, the opening, the line at the end of each part. The questions themselves are in `../22_uk_road_signs_2/episodes.py`.
- Voice: record `script_en.json` with `tools/voicestudio_batch.py` (`VOICE_LANG=en`), then `python3 words.py` compares the recording with the text.
- `bash build.sh`: soundtracks (delete `build/sound.ok` to make them again), 27 renders (three at a time, finished ones are kept), one file. Then `python3 notes.py` writes `POST_LONG.md`.
