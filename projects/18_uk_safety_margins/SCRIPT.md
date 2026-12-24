# UK safety margins quiz (English, theory topic "Safety margins")

8 questions per episode. The 3D car covers the real distance in metres: blue = thinking, red = braking.
Questions are our own, not from the DVSA question bank.

| Q | Question | Answer | Source |
|---|---|---|---|
| 1-4 | Stopping distance at 20, 30, 50, 70 mph | 12, 23, 53, 96 m | Rule 126 chart |
| 5 | Smallest gap on a fast, dry road | 2 seconds | Rule 126 |
| 6 | A car pulls into your gap | Drop back to a 2 second gap | Rule 168 |
| 7 | Stopping distance on a wet road | At least double | Rule 227 |
| 8 | Stopping distance on ice | Up to 10 times greater | Rules 126, 230 |

Part 2, "Losing control?" (the car acts out each answer):

| Q | Question | Answer | Source |
|---|---|---|---|
| 1 | What usually causes a skid? | Harsh braking or steering | Rule 119 |
| 2 | The rear slides to the right | Steer right | Rule 119 |
| 3 | Emergency stop with ABS | Press firmly and hold | Rule 120 |
| 4 | After deep water | Test your brakes | Rule 121 |
| 5 | Heavy rain, light steering | Ease off the accelerator | Rule 227 |
| 6 | Why is coasting risky? | Less control of the car | Rule 122 |
| 7 | Fog: when must headlights be on? | If you can't see past 100 m | Rules 226, 236 |
| 8 | Affected most by strong wind | High-sided vehicles | Rule 232 |

- Rules 119-122, 126: https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158
- Rule 168: https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203
- Rules 226-236: https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237
- Highway Code text: © Crown copyright, Open Government Licence v3.0

Long stops (wet, ice) are played a little faster than real time so they fit the answer. The distances stay exact.

## Build

`python3 episodes.py`, voice lines to `audio/en` with tools/voicestudio_take.py (reference voice `audio/ref_c.wav`),
`python3 words.py large-v3-turbo script_en.json audio/en en`, then `bash build.sh 1`.
`TIMING=timing_1.json node render.js info` prints the metres each stop really covers.
