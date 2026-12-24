# UK practical driving test: 12 lessons

3D animation, English voice (Voice C), 9:16, about 50 to 80 seconds each, 0 credits. Every fact was checked on www.gov.uk (Open Government Licence v3.0). The steering points in the parking lessons (when to turn the wheel) are one common teaching method, not a DVSA rule: the examiner marks control, accuracy and observation, not the method.

Files: `lessons.py` steps and spoken lines, `scenes.js` one small 3D scene per step, `moves.js` the five manoeuvres (one continuous scene each), `drive.js` a car that really steers, `icons.js` dashboard symbols, `scene.js` the lesson on top. The world builder comes from `../19_uk_theory_quiz`.
Build: record with `tools/voicestudio_batch.py`, then `python3 words.py N` and `bash build.sh N`. `node render.js info` prints the smallest gap between the learner car and everything else.
Long 16:9 video: record `script_wide.json`, `python3 words.py wide`, then `bash build_wide.sh` (all 12 lessons in one file, text panel on the left, chapter times in `POST_LONG.md`).

## 1. How it works

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | The eyesight check | First, the eyesight check. Read a number plate from twenty metres. If you cannot, the test ends. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 2 | One tell me question | Next, one tell me question. You explain a safety check, before you drive. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 3 | The drive | Then you drive for around thirty five minutes, but not on motorways. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 4 | One show me question | On the way, one show me question. You use a control, like the horn, when it is safe. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 5 | Independent driving | For part of the drive, you follow a sat nav or road signs, without step by step help. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 6 | Pulling over and moving off | You also pull over and move off again. Once on a hill, and once from behind a parked car. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 7 | One reversing exercise | And one reversing exercise. A parallel park, a bay park, or pulling up on the right. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 8 | How to pass | To pass, make no more than fifteen driving faults, and no serious or dangerous ones. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |

## 2. Tell me 1 to 7

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Are the brakes working? | The brakes should not feel spongy or slack. Test them as you set off. The car should not pull to one side. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 2 | Where are the tyre pressures? | In the car's handbook. Use a reliable gauge, when the tyres are cold. And do not forget the spare. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 3 | Is the head restraint right? | The rigid part should be at least as high as your eyes, or the top of your ears. And close to your head. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 4 | Are the tyres safe? | No cuts and no bulges. And at least one point six millimetres of tread across the middle three quarters. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 5 | Do the lights work? | Switch on the headlights, with the ignition if you need it. Then walk round the car and look. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 6 | Is there a fault with the ABS? | A warning light comes on, if there is a fault with the anti lock brakes. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 7 | Do the indicators work? | Switch them on, with the ignition if you need it. Then walk round the car and check each one. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |

## 3. Tell me 8 to 14

| # | Step | Spoken line | Source |
|---|---|---|---|
| 8 | Do the brake lights work? | Press the brake pedal. Look for the light in a window or a door, or ask someone to help. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 9 | Is the power steering working? | Press gently on the steering wheel as you start the engine. It should move a little. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 10 | How do you use rear fog lights? | Turn on the headlights, then the fog light switch. Check the warning light. Use it only when it is hard to see. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 11 | Is the main beam on? | Use the light switch, with the ignition on. Then look for the main beam light on the dashboard. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 12 | Is there enough oil? | Open the bonnet and find the dipstick. The oil should be between the minimum and maximum marks. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 13 | Is there enough coolant? | Open the bonnet and find the coolant tank. Check the high and low marks, and top it up if it is low. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 14 | Is the brake fluid safe? | Open the bonnet and find the brake fluid tank. Check the level against the high and low marks. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |

## 4. Show me questions

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Wash the rear windscreen | Wash and clean the rear windscreen. Use the rear washer and the rear wiper. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 2 | Wash the front windscreen | Wash and clean the front windscreen. In many cars, you pull the wiper stalk towards you. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 3 | Switch on dipped headlights | Switch on your dipped headlights. Know where the switch is, without looking down for long. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 4 | Set the rear demister | Set the rear demister. Look for the rectangle with three wavy lines. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 5 | Sound the horn | Sound the horn. One short press in the middle of the wheel is enough. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 6 | Demist the front windscreen | Demist the front windscreen. Look for the curved window with three wavy lines. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |
| 7 | Open and close the side window | Open and close the side window. And if it is not safe yet, wait. Safe driving comes first. | [Show me, tell me questions](https://www.gov.uk/government/publications/car-show-me-tell-me-vehicle-safety-questions/car-show-me-tell-me-vehicle-safety-questions) |

## 5. Moving off and stopping

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Get ready | First, check the handbrake is on and the gear is in neutral. Then start the engine. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Mirrors and blind spots | Check all your mirrors. Then look round, to see the blind spots. | [Highway Code rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | Signal and look again | Signal if you need to. Then look round for a final check. | [Highway Code rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 4 | Behind a parked car | Behind a parked car, you pull out at an angle. So watch for traffic coming towards you too. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 5 | The hill start | On a hill, keep control of the car. It must not roll back. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 6 | The normal stop | To pull over, check your mirrors, signal in good time, and stop close to the kerb. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 7 | Choose a safe place | And choose a safe place. Never block a driveway, and keep off the pavement. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |

## 6. Parallel park

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Stop beside the car | Stop beside the parked car. Leave about one metre between you. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Look all around | Select reverse, and look all around. Check your mirrors and both blind spots. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | Turn left | Reverse slowly. When the backs of the two cars are level, turn the wheel fully left. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 4 | Straighten | When your car is at about forty five degrees, straighten the wheels. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 5 | Turn right | When your front has passed the back of the parked car, turn the wheel fully right. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 6 | Straighten and stop | When you are parallel with the kerb, straighten the wheels, and stop. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 7 | Check the finish | You must finish within two car lengths, and not touch the pavement. Keep looking round the whole time. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |

## 7. Reverse bay park

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Drive past the bay | Drive past the bay you want. Then stop, with your wheels straight. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Look all around | Select reverse, and look all around. Check your mirrors and both blind spots. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | Turn towards the bay | Reverse slowly, and turn the wheel fully towards the bay. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 4 | Stop for people | Somebody is walking behind you. Stop, and let them pass. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | Straighten | Carry on slowly. When your car is in line with the bay, straighten the wheels. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 6 | Inside the lines | Reverse until the whole car is inside the lines, and stop. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 7 | Not straight? | Not straight? Pull forward and correct it. But try not to need many corrections. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |

## 8. Forward bay park

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Keep wide | Choose an empty bay, and drive slowly. Keep well away from the parked cars. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Turn into the bay | When you reach the bay, turn the wheel fully towards it. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 3 | Straighten and stop | When the car is in line with the bay, straighten the wheels. Stop inside the lines. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 4 | Look before you reverse | Now you reverse out. First look all around, through the rear window and both sides. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | Let others go first | A car is coming. Wait, and let it pass. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Reverse out | Reverse out slowly and straight. When your front is almost clear of the cars, turn the wheel. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 7 | Drive away | Stop, select first gear, check all around, and drive away. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |

## 9. Pull up on the right

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Mirrors and signal | Choose a safe, straight piece of road. Check your mirrors, and signal right. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Wait for a gap | Let oncoming traffic pass first. Then move across. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 3 | Stop by the right kerb | Stop close to the right hand kerb, but do not touch it. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 4 | Look all around | Select reverse, and look all around. Do not use only the mirrors. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 5 | Reverse 2 car lengths | Reverse slowly, in a straight line, for about two car lengths. Look mainly through the rear window. | [Highway Code rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Check before you go | Select first gear, signal left, and check all around. Is anything coming, in front or behind? | [Highway Code rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | Rejoin the traffic | When it is clear, move back to the left side of the road. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |

## 10. Emergency stop

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Will you get it? | The examiner asks for it in about one test in seven. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 2 | Wait for the signal | The examiner explains it first. Then drive normally, and wait for the signal. | [Understanding your result](https://www.gov.uk/guidance/understanding-your-driving-test-result/car-driving-test) |
| 3 | Brake at once | Stop! Brake at once, firmly. But try not to lock the wheels. | [Highway Code rule 118](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Keep it straight | Keep both hands on the wheel, and keep the car straight. | [Highway Code rule 160](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | Make the car safe | Once you have stopped, put the handbrake on, and select neutral. | [Examiner guidance DT1, car test](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/1-car-driving-test) |
| 6 | Look all around | Before you move, look all around. You are not at the side of the road, so check both blind spots. | [Highway Code rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | Drive on | When it is safe, move off again. | [Highway Code rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 11. Top 10 mistakes

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | Not looking at junctions | Not looking properly at junctions. Make sure it is safe before you go. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 2 | Not using the mirrors | Not using the mirrors before changing direction. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 3 | Not moving off safely | Not moving off safely. Check your blind spots. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 4 | Bad position turning right | Being in the wrong place to turn right. Keep just left of the centre. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 5 | Ignoring traffic lights | Not reacting to traffic lights. Stop at red. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 6 | Poor steering | Poor control of the steering. Do not swing wide. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 7 | Ignoring road markings | Not following road markings, like the arrows in your lane. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 8 | Missing traffic signs | Not reacting to traffic signs, like a new speed limit. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 9 | Too close to the kerb | Driving too close to the kerb, or to the centre of the road. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |
| 10 | The wrong speed | Driving at the wrong speed. Too fast, or much too slow. | [Top 10 reasons for failing](https://www.gov.uk/government/publications/top-10-reasons-for-failing-the-driving-test/top-10-reasons-for-failing-the-driving-test-in-great-britain) |

## 12. Faults and result

| # | Step | Spoken line | Source |
|---|---|---|---|
| 1 | The driving fault | There are three kinds of fault. A driving fault is small, and not dangerous. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 2 | How many can you have? | You can make up to fifteen driving faults, and still pass. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 3 | The same one again? | But if you keep making the same one, it can become a serious fault. | [Examiner guidance DT1, marking](https://www.gov.uk/guidance/guidance-for-driving-examiners-carrying-out-driving-tests-dt1/11-guide-to-assessment-and-marking) |
| 4 | The serious fault | A serious fault is something that could be dangerous. Just one, and you fail. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 5 | The dangerous fault | A dangerous fault means real danger to people or property. Just one, and you fail. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 6 | A wrong turn? | A wrong turn is not a fault. The examiner helps you back to the route. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 7 | If you do not pass | If you do not pass, you can book again. Choose a date at least ten working days away. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
| 8 | If you pass | If you pass, you get a pass certificate. And you can start driving straight away. | [What happens during the test](https://www.gov.uk/driving-test/what-happens-during-test) |
