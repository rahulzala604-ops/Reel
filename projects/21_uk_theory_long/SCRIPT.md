# UK theory test: one long 16:9 video

The 21 theory quizzes (projects 17, 18, 19) in DVSA topic order: 168 questions, about 28 minutes, English, Voice C, 0 credits.
The picture sits on the right, the question, answers and countdown on the left (`tools/drive3d/wide.js`). The 9:16 videos stay as they were.

- `parts.py`: order of the parts, the opening, the line at the end of each part. The questions themselves are in projects 17, 18 and 19.
- Voice: record `script_en.json` with `tools/voicestudio_batch.py` (`VOICE_LANG=en`), then `python3 words.py` compares the recording with the text.
- `bash build.sh`: soundtracks, 22 renders (three at a time, finished ones are kept), one file. Then `python3 notes.py` writes `POST_LONG.md`.
