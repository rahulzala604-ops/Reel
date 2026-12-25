# 23 · UK theory test: video clip questions

9:16, English, Voice C (VoxCPM2, free). 11 videos, each with one driving clip of 21 to 23 seconds from the driver's seat, then three questions with four answers each, like the video part of the multiple-choice test.
Our own 3D clip, place names and questions. Nothing is copied from the DVSA or from an app; the video says that it is not connected to the DVSA.

| Clip time | What happens | Question | Answer | Rule |
|---|---|---|---|---|
| 2-10 s | Cyclist ahead, two cars come the other way, then the driver passes with room | Why did the driver wait before passing the cyclist? | Cars were coming the other way | Highway Code 163 |
| 10-17 s | Someone waits at a zebra crossing, the driver stops | The person was still on the pavement. Why did the driver stop? | To give way to someone waiting | Highway Code 195 |
| 17-21 s | Direction sign and lane arrows before a roundabout | You want to go to Hillford. Which lane should you use? | The right-hand lane | Highway Code 186 |

## Clips 02 to 11

Times are seconds of the clip that the question replays.

| No. | Topic | Question | Answer | Rule | Clip |
|---|---|---|---|---|---|
| 02 | Motorway | After passing the lorry, why did the driver move back to the left? | To return to the left lane | 264 | 2.5-9.6 |
| 02 |  | What does the red X above a lane mean? | The lane is closed | 258 | 8.4-11.6 |
| 02 |  | The signs showed 50 in a red circle. What does that mean? | Do not go faster than 50 mph | 261 | 7.8-11.2 |
| 03 | School road | Lights were flashing under the school sign. What should you do? | Drive very slowly | 208 | 0.2-3.2 |
| 03 |  | The school crossing patrol shows this sign. What must you do? | Stop | 210 | 5.4-9 |
| 03 |  | May you stop on these yellow zigzags to drop off a child? | No, not when signs forbid it | 238 | 16.6-20.8 |
| 04 | Level crossing | The amber light comes on before you reach the white line. What must you do? | Stop behind the white line | 293 | 1-5.4 |
| 04 |  | A train has passed, but the red lights still flash. What now? | Keep waiting | 293 | 9.6-13.4 |
| 04 |  | The lights are off, but cars are queuing ahead. When can you cross? | When the road beyond is clear | 291 | 18.6-23 |
| 05 | Night drive | Why did the driver dip the headlights? | Not to dazzle the other driver | 114 | 1.4-6.2 |
| 05 |  | Oncoming headlights dazzle you. What should you do? | Slow down, and stop if needed | 115 | 8-12 |
| 05 |  | How fast should you drive on a dark road like this? | So you can stop in the space you see | 126 | 14-18.6 |
| 06 | Heavy rain | How much space should you leave behind the lorry in the rain? | At least double the dry gap | 126 | 1-6 |
| 06 |  | Heavy spray, and you can see less than 100 metres. Which lights? | Headlights | 226 | 7-12 |
| 06 |  | On deep water, the steering stops responding. What should you do? | Ease off the accelerator | 227 | 13.2-16.4 |
| 07 | Buses | The bus signals to pull away from the stop. What should you do? | Let it go if it is safe | 223 | 1-6 |
| 07 |  | You pass a bus at a stop. What should you look out for? | People crossing the road | 223 | 9-13 |
| 07 |  | It is Monday, 8:30 am. Why did the driver not use the left lane? | The bus lane was in operation | 141 | 15.4-22 |
| 08 | Roadworks | What does the 30 sign at the roadworks mean? | Do not go faster than 30 mph | 288 | 0.4-3.2 |
| 08 |  | The road looks empty, but the temporary light is red. What must you do? | Wait for the green light | 109 | 5.4-10 |
| 08 |  | What does the blue sign with the arrow tell you? | Keep to the right of it | Know Your Traffic Signs | 11.6-14 |
| 09 | Country road | How should you pass a horse and rider? | Slowly, with plenty of room | 215 | 0.6-5.6 |
| 09 |  | Why did the driver not overtake the tractor? | The nearest white line was solid | 129 | 10-14.6 |
| 09 |  | A sharp bend is ahead. When should you slow down? | Before the bend | 125 | 16.6-20.6 |
| 10 | Junctions | Why did the driver wait before turning left? | The cyclist was going ahead | H3 | 1.4-7 |
| 10 |  | Someone is crossing the side road you turn into. What should you do? | Give way and let them cross | H2 | 7-9.6 |
| 10 |  | What do these broken white lines across the road tell you? | Give way to the main road | 172 | 16-22 |
| 11 | Blue lights | An ambulance comes up behind you. What should you do? | Let it pass where it is safe | 219 | 1-6.4 |
| 11 |  | The light is red and a police car is behind you. Can you cross the line? | No, stay behind the line | 219 | 10.6-14 |
| 11 |  | What does the flashing amber light on this vehicle mean? | Slow or stopped vehicle | 225 | 17.6-22 |

## Sources (checked 25 December 2026)

- 50 questions in 57 minutes, three about a short, silent video that can be watched as often as you like: https://www.gov.uk/theory-test/multiple-choice-questions
- Pass mark 43 out of 50: https://www.gov.uk/theory-test/pass-mark-and-result
- Rules 163, 186 and 195: https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203
- The other rules: https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273, https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225, https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252, https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307, https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158, https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237, https://www.gov.uk/guidance/the-highway-code/introduction
- Blue arrow sign: https://www.gov.uk/government/publications/know-your-traffic-signs

## Build

Texts are in `episodes.py`, the clips in `world1.js` to `world11.js`, the layout in `scene.js`. Uses the stage of project 22.

```
python3 episodes.py                      # script_en.json
cd ../.. && VOICE_LANG=en $VS/.venv/bin/python tools/voicestudio_batch.py projects/23_uk_video_clip_questions/script_en.json projects/17_uk_road_signs/audio/ref_c.wav projects/23_uk_video_clip_questions/audio/en 215
cd - && python3 words.py 1 && bash build.sh 1   # final/UK_Video_Clip_01.mp4
```
A new clip = `ep(...)` in `episodes.py` (texts and the seconds each question replays) and a `worldN.js` listed in `scene.js`. A world gives the road and traffic, the answer cameras (`ans`), signs to zoom to (`look`) and the intro and end views. Helpers are in `ui.js`. Sign pictures come from project 22 (`signs`).
