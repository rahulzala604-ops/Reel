# UK driving test in 3D: hazard perception (English)

58 s, 1080x1920. Two original clips from the driver's seat; the viewer taps first, then sees the replay. 0 credits.

- Clip 1: a parked car signals right and pulls out. Clip 2: a ball, then a child, from in front of an ice cream van.

## Facts (gov.uk, read 24 Dec 2026)
- 14 clips, one has 2 developing hazards, up to 5 points each, click as soon as it starts to develop,
  no score for clicking continuously or in a pattern; the parked car example:
  https://www.gov.uk/theory-test/hazard-perception-test
- Pass mark 44 of 75, and both parts must be passed: https://www.gov.uk/theory-test/pass-mark-and-result
- Children near parked vehicles and ice cream vans, Highway Code Rule 206:
  https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225
- The 5-4-3-2-1 row is an illustration. gov.uk only says up to 5 points, and that early clicks score high.

## Build
`npm i three esbuild`, voice lines with tools/voicestudio_take.py (`VOICE_LANG=en`), `words.py`, then `bash build.sh`.
Shared 3D parts (cars, houses, people, captions) are in tools/drive3d/kit.js.
