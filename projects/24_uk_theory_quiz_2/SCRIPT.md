# UK theory quiz 2: 30 episodes, 240 questions that the earlier videos do not have

3D animation, English voice (Voice C), 9:16, about 80 seconds each, 0 credits.
The user sent a list of 750 theory questions (kept out of this repo). These 240 cover the points from it that projects 17 to 23 did not have yet.
All questions are in our own words, not from the DVSA question bank. Every answer was checked on the page in the Source column.

Files: `episodes.py` + `episodes_b.py` + `episodes_c.py` + `episodes_d.py` questions and spoken lines, `sets_a.js` + `sets_b.js` + `sets_c.js` + `sets_d.js` the 3D action of each question, `lib.js` helpers on top of the stage of project 22 and the quiz screen of project 19.
Build: record with `tools/voicestudio_batch.py`, then `python3 words.py N` and `bash build.sh N`. `bash qa.sh N` makes test pictures without the voice.

## 1. Seeing: CAN YOU SEE IT?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | What is a blind spot? | An area mirrors don't show | [Rule 161](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | What can this windscreen pillar hide? | A whole motorbike | [Rule 211](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 3 | Something hangs from your mirror. | Take it down | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 4 | You wait in a queue at night. | Use the handbrake | [Rule 114](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | Parked cars hide the main road. | Edge forward and look | [Rule 170](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | A lorry turns into your road. | Wait, it may hide a car | [Rule 170](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | A car signals left. Can you pull out? | Wait until it turns | [Rule 170](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | Is a hands-free call always safe? | No, it still distracts | [Rule 149](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 2. Fit to drive: FIT TO DRIVE?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | You will drink at a party tonight. | Take a taxi or bus | [Rule 95](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 2 | Eye disease in both eyes. Tell who? | The DVLA | [Eyesight rules](https://www.gov.uk/driving-eyesight-rules) |
| 3 | You need glasses to read a number plate. | Wear them every time | [Rule 92](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 4 | You must read a number plate from... | 20 metres | [Rule 92](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 5 | Dark glasses for driving at night? | Never, you see less | [Rule 94](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 6 | Which shoes should you drive in? | Shoes that control pedals | [Rule 97](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 7 | You feel very angry while driving. | Stop and calm down | [Rule 147](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | After a drink-drive conviction, insurance... | Costs much more | [Drink-drive penalties](https://www.gov.uk/drink-driving-penalties) |

## 3. Patience: KEEP YOUR COOL

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | A driver is too close behind you. | Leave more room ahead | [Rule 235](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 2 | A learner stalls in front of you. | Be patient and wait | [Rule 217](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 3 | An older driver reacts slowly. | Give them more time | [Rule 216](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 4 | A car pulls out in front of you. | Slow down, let it go | [Rule 147](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | Your light is green. People still cross. | Wait for them | [Rule 198](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Hazard lights on. Can you park anywhere? | No, never | [Rule 116](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 7 | Another driver wants to race you. | Let them go | [Rule 147](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | You passed! How can you improve? | Take extra training | [Annex 8](https://www.gov.uk/guidance/the-highway-code/annex-8-safety-code-for-new-drivers) |

## 4. Finding your way: WRONG TURN?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Wrong direction! Where do you turn round? | In a quiet side road | [Rule 200](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | One-way street. You missed your turn. | Carry on forwards | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | Wrong lane at a busy junction! | Follow that lane | [Rule 184](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 4 | Just before a U-turn, always... | Look all round again | [Rule 159](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | A long trip tomorrow. What helps most? | Planning route and breaks | [Rule 97](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 6 | One-way street. You will turn right. | Use the right lane | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 7 | In a one-way street, cars can pass you... | On both sides | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | You will stop just after a side road. | Signal as you pass it | [Rule 103](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 5. Save fuel: SAVE FUEL!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | What uses the most fuel in town? | Speeding up hard | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 2 | Your roof box is empty. | Take it off | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 3 | Your tyres are too soft. The car... | Uses more fuel | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 4 | At 70 mph, not 60, a car uses... | About 10% more fuel | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 5 | You are parked, waiting for a friend. | Turn the engine off | [Rule 123](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | To save fuel, change up a gear... | Early, by 2,000 revs | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 7 | How do you waste less fuel in jams? | Avoid the busy times | [Fuel tips (DfT)](https://www.gov.uk/government/news/save-money-on-your-holiday-driving) |
| 8 | Where does an old car battery go? | To a council waste site | [Hazardous waste](https://www.gov.uk/hazardous-waste-disposal) |

## 6. Warning signs: WARNING LIGHT!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Low brake fluid can cause... | Brake failure | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 2 | The ABS light stays on as you drive. | Get it checked soon | [MOT manual: brakes](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/1-brakes) |
| 3 | This light stays on. What is wrong? | Stability control | [MOT manual: equipment](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/7-other-equipment) |
| 4 | The battery light comes on. Maybe... | It is not charging | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 5 | You smell petrol in the car. | Stop and check at once | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 6 | One side of the tyre is worn. | Wheels may be out of line | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 7 | This blue light is on. It means... | Full beam is on | [MOT manual: lamps](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/4-lamps-reflectors-and-electrical-equipment) |
| 8 | The steering wheel shakes at speed. | Wheels not balanced | [RAC: wheel balance](https://www.rac.co.uk/drive/advice/car-maintenance/what-will-happen-if-your-cars-wheels-are-unbalanced) |

## 7. Car care: CHECK YOUR CAR

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | What does the head restraint protect? | Your neck | [Rule 97](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 2 | Your seat belt has a deep cut. | Replace the belt | [MOT manual: equipment](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/7-other-equipment) |
| 3 | A deep cut in the side of a tyre. | Change the tyre | [MOT manual: tyres](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/5-axles-wheels-tyres-and-suspension) |
| 4 | What does a catalytic converter do? | Cleans the exhaust gas | [Catalytic converters](https://www.kwik-fit.com/catalytic-converters.asp) |
| 5 | Mud covers your lights and plates. | Clean them first | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 6 | At a petrol pump, you must never... | Smoke or use a phone | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 7 | Spilled diesel is most dangerous for... | Motorcyclists | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 8 | Before winter, check the battery and... | Antifreeze | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |

## 8. Parking: CAN YOU PARK HERE?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Parked at night on a 40 mph road. | Parking lights on | [Rule 249](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 2 | Parking on a road at night, face... | The way traffic goes | [Rule 248](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 3 | Who may use a Blue Badge space? | Only badge holders | [Rule 241](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 4 | You have to park on a road in fog. | Leave parking lights on | [Rule 251](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 5 | Double white lines. You may stop only... | To drop off a passenger | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 6 | Can you park across a driveway? | No, keep it clear | [Rule 243](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 7 | When may you drive over a pavement? | To enter a property | [Rule 145](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | Can you park in a passing place? | No, never | [Rule 156](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 9. Car security: STOP THE THIEF!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Safest place to leave the car at night? | A well-lit, secure place | [Police: car theft](https://www.met.police.uk/cp/crime-prevention/keeping-vehicles-safe/preventing-car-vehicle-theft/) |
| 2 | Where should you keep the log book? | At home | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 3 | Which number on the windows stops thieves? | The registration number | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 4 | You take out the key. What else? | Lock the steering | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 5 | It is hot. You leave the car. Windows? | Fully closed | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 6 | Which extra helps against theft? | Alarm or immobiliser | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 7 | An old shopping bag on the seat. | Take it or hide it | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 8 | A cold morning. Warm up the car and... | Stay with the car | [Rule 123](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 10. Night driving: LIGHTS AT NIGHT

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Night. You follow another car. | Dipped headlights | [Rule 114](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 2 | Overtaking at night. Full beam from... | When you are level | [Rule 115](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | A town at night with street lights. | Dipped headlights | [Rule 115](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Night, no street lights. Headlights... | Must be on | [Rule 113](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | Bright headlights dazzle you. | Slow down, or stop | [Rule 115](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | The fog has gone. Your fog lights? | Turn them off | [Rule 236](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 7 | Rear fog lights on. They can hide your... | Brake lights | [Rule 236](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 8 | For drivers, night starts... | 30 min after sunset | [Rule 113](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 11. Bad weather: SNOW, FOG, WIND

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Heavy snow is coming. Your trip? | Go only if essential | [Rule 228](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 2 | Snow on your car. What must you clear? | All the windows | [Rule 229](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 3 | An icy bend. Where do you brake? | Before it, gently | [Rule 231](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 4 | It is freezing. Your tyres go silent. | You may be on ice | [Rule 231](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 5 | Very hot day. The road surface can... | Become soft | [Rule 237](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 6 | A cyclist ahead in strong wind. | Leave extra room | [Rule 232](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 7 | Before a long, steep hill down... | Choose a lower gear | [Rule 160](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | There is a bank of fog ahead. | Mirrors, then slow down | [Rule 234](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |

## 12. Motorway colours: COLOUR CODE

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | White studs show... | The lanes | [Rule 132](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 2 | Where are the amber studs? | By the central barrier | [Rule 132](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | Green studs show... | A slip road or lay-by | [Rule 132](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Green and yellow studs show... | Road works | [Rule 132](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | An extra lane on a hill is for... | Slow vehicles | [Rule 139](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | A slow queue. Your left lane moves faster. | Keep up in your lane | [Rule 268](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 7 | Motorway traffic stops suddenly ahead. | Hazard lights, briefly | [Rule 116](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | Who must not use a motorway? | Cyclists | [Rule 253](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |

## 13. Motorway trouble: STUCK ON THE M-WAY

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | You get sleepy on the motorway. | Next services or exit | [Rule 262](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 2 | At the emergency phone, stand... | Facing the traffic | [Rule 277](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 3 | What do the numbers on these posts tell? | Where you are | [Rule 277](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 4 | Broken down in a lane, not safe to get out. | Belts on, call 999 | [Rule 277](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 5 | Leaving the hard shoulder. First... | Build up speed on it | [Rule 278](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 6 | A flat tyre on the motorway. | Stop left, call for help | [Rule 277](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 7 | This blue sign with an orange phone? | An emergency area | [Rule 270](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 8 | On the hard shoulder. Which door? | The left-hand door | [Rule 277](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |

## 14. Road works: LANE CLOSED!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | A red X above every lane. | Stop, road closed | [Rule 258](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 2 | When may you drive on the hard shoulder? | When it shows a speed | [Rule 269](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 3 | Amber lights flash on a motorway sign. | Danger ahead, slow down | [Rule 257](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 4 | You enter a contraflow. You should... | Slow down, more space | [Rule 290](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 5 | Road works, but nobody is working. | Still obey the limit | [Rule 288](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 6 | A lane closes. Traffic is very slow. | Take turns to merge | [Rule 134](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 7 | A crash on the other side of the road. | Look at your own road | [Rule 282](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 8 | Towing on a motorway. Speed limit? | 60 mph | [Rule 124](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |

## 15. Overtaking: PASS OR WAIT?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | A slow van, and the top of a hill. | Wait behind it | [Rule 166](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | Can you overtake near a junction? | No, stay behind | [Rule 167](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | Three lanes, two directions. The middle is... | To overtake or turn right | [Rule 135](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Solid white line. A horse at 5 mph. | Pass it if it is safe | [Rule 129](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | A lorry is slowly passing you. | Slow down a little | [Rule 168](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | The car ahead signals right for a mile. | Wait behind it | [Rule 167](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | The car ahead overtakes. Do you follow? | Only if you see it's safe | [Rule 163](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | A car has stopped at a crossing. | Never overtake it | [Rule 165](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 16. Roundabouts: WHICH LANE?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Going straight on. When do you signal? | Left, just before my exit | [Rule 186](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | Going right at the roundabout. | Right lane, signal right | [Rule 186](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | A long lorry on the roundabout. | Give it lots of room | [Rule 187](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 4 | A cyclist in the left lane signals right. | They are not leaving yet | [Rule 186](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | At a mini-roundabout, you must... | Go round the centre | [Rule 188](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Two mini-roundabouts together. | One at a time | [Rule 189](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | When do you choose your lane? | Before you get there | [Rule 184](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | The car ahead starts, then stops again. | Check it before you go | [Rule 185](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 17. Junctions: TURNING RIGHT

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Dual carriageway. The middle is wide. | You can wait in the middle | [Rule 173](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | Your car does not fit in the middle. | Cross both in one go | [Rule 173](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | Turning right. Where do you wait? | Just left of the middle | [Rule 179](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 4 | Just before you turn right, check... | Mirror and blind spot | [Rule 180](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | You and another car both turn right. | Pass behind each other | [Rule 181](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Turning right into a side road. Never... | Cut the corner | [Rule 180](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | Red light, and a box for cyclists. | Stop at the first line | [Rule 178](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | Green light, but the exit is full. | Wait behind the line | [Rule 176](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 18. Tight spaces: NO SPACE!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | The passing place is on your right. | Wait opposite it | [Rule 155](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 2 | Narrow hill. Who should you let go? | Vehicles coming uphill | [Rule 155](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | The parked cars are on your side. | Give way to oncoming | [Rule 163](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 4 | On a right-hand bend, keep... | Well to the left | [Rule 160](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 5 | Reversing. A person walks behind you. | Stop and let them pass | [Rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | When you turn in reverse, the front... | Swings out | [Rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | Reversing, but you cannot see behind. | Ask someone to guide you | [Rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | How far may you reverse? | Only as far as needed | [Rule 203](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 19. Two wheels: LOOK FOR BIKES

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | A pothole ahead of a cyclist. They may... | Swerve suddenly | [Rule 213](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 2 | What is easiest to miss at a junction? | A motorbike | [Rule 211](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 3 | A cycle lane with a solid white line. | Keep out of it | [Rule 140](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | A cycle lane with a broken line. | Keep out if you can | [Rule 140](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | Wet tram rails are most dangerous for... | Cyclists | [Rule 306](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 6 | Turning right through a queue. Look for... | Bikes passing the queue | [Rule 211](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 7 | A cyclist in the middle of a narrow lane. | It is allowed, wait | [Rule 213](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 8 | Open your car door with... | The hand further away | [Rule 239](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |

## 20. People and animals: WHO IS ON THE ROAD?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | No pavement. People should walk... | Facing the traffic | [Rule 2](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 2 | A red light held low at night. Maybe... | People walking in a group | [Rule 5](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 3 | Sheep fill the whole road. | Stop, engine off | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 4 | You have just passed a horse. Now... | Drive away gently | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 5 | A slow amber light on a dual carriageway. | A mobility scooter | [Rule 220](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 6 | A stopped bus shows this sign. | Children may cross | [Rule 209](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 7 | A dog in a burgundy coat. The owner... | Is deaf | [Hearing Dogs](https://www.hearingdogs.org.uk/support/hearingdogs/adult) |
| 8 | In a Home Zone, expect... | Children in the road | [Rule 218](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |

## 21. Signals: WHO MAY STOP YOU?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | A car with a flashing green light. | A doctor | [Rule 219](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 2 | Police behind you flash and point left. | Pull over and stop | [Rule 106](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | Who else has the power to stop you? | DVSA officers | [Rule 107](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | A driver's arm moves up and down. | They slow down or stop | [Signals](https://www.gov.uk/guidance/the-highway-code/signals-to-other-road-users) |
| 5 | A round sign gives you... | An order | [Traffic signs](https://www.gov.uk/guidance/the-highway-code/traffic-signs) |
| 6 | A red triangle sign gives you... | A warning | [Traffic signs](https://www.gov.uk/guidance/the-highway-code/traffic-signs) |
| 7 | Which sign has eight sides? | Stop | [Traffic signs](https://www.gov.uk/guidance/the-highway-code/traffic-signs) |
| 8 | An orange plate on a tanker means... | Dangerous goods | [Rule 284](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |

## 22. After a crash: CRASH! NOW WHAT?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | You hit a parked car. Nobody saw it. | You must stop | [Rule 286](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 2 | After a crash, you must give your... | Name, address, reg number | [Rule 286](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 3 | No details given at the crash. Tell police... | Within 24 hours | [Rule 286](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 4 | Unconscious, but breathing. | Recovery position | [Annex 7](https://www.gov.uk/guidance/the-highway-code/annex-7-first-aid-on-the-road) |
| 5 | CPR on an adult. Press down... | 5 to 6 cm | [Annex 7](https://www.gov.uk/guidance/the-highway-code/annex-7-first-aid-on-the-road) |
| 6 | How do you open someone's airway? | Lift the chin | [Annex 7](https://www.gov.uk/guidance/the-highway-code/annex-7-first-aid-on-the-road) |
| 7 | CPR on a baby. Press down... | One third of the chest | [Baby CPR (Resus Council UK)](https://www.resus.org.uk/about-us/news-and-events/rcuk-updates-baby-and-child-cpr-book-reflect-major-2025-guideline-changes) |
| 8 | An injured person sits in a car. | Leave them in the car | [Rule 283](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |

## 23. Tunnels: IN THE TUNNEL

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | You drive into a tunnel. First... | Dipped headlights on | [Dartford tunnel](https://www.connectplusm25.co.uk/wp-content/uploads/2020/02/S160265_Dartford_Tunnel_Safety_Poster_-_Update.pdf) |
| 2 | Sunglasses in a tunnel? | Take them off | [Dartford tunnel](https://www.connectplusm25.co.uk/wp-content/uploads/2020/02/S160265_Dartford_Tunnel_Safety_Poster_-_Update.pdf) |
| 3 | Traffic stops in a tunnel. Leave... | At least 5 metres | [Rule 126](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Smoke behind you in the tunnel. | Drive on and out | [Tunnel safety](https://traffic.wales/driving-safely-tunnels) |
| 5 | Your tyre bursts as you drive. | Hold the wheel firmly | [Annex 6](https://www.gov.uk/guidance/the-highway-code/annex-6-vehicle-maintenance-safety-and-security) |
| 6 | A tanker leaks fuel. Your phone? | Call from far away | [Rule 285](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 7 | What is the SOS button in a new car for? | Calling for help | [Rule 283](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |
| 8 | Broken down at night. Wear... | Something reflective | [Rule 276](https://www.gov.uk/guidance/the-highway-code/breakdowns-and-incidents-274-to-287) |

## 24. Papers: NO INSURANCE?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | No insurance. In court, the fine is... | Unlimited | [No insurance](https://www.gov.uk/vehicle-insurance/driving-without-insurance) |
| 2 | How long does an MOT last? | One year | [MOT rules](https://www.gov.uk/getting-an-mot) |
| 3 | No MOT. You may only drive to... | A booked MOT test | [MOT rules](https://www.gov.uk/getting-an-mot) |
| 4 | A friend lends you their car. First... | Check you are insured | [Learner insurance](https://www.gov.uk/driving-lessons-learning-to-drive/practising-with-family-or-friends) |
| 5 | How long does a SORN last? | Until you tax or sell it | [Annex 3](https://www.gov.uk/guidance/the-highway-code/annex-3-motor-vehicle-documentation-and-learner-driver-requirements) |
| 6 | Whose name is in the log book? | The registered keeper | [Log book](https://www.gov.uk/vehicle-registration/new-registrations) |
| 7 | Car insurance excess of 200 pounds. It is... | What you pay in a claim | [RAC: excess](https://www.rac.co.uk/drive/advice/insurance/excess-car-insurance/) |
| 8 | A new illness can affect your driving. | Tell the DVLA | [Rule 90](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |

## 25. Towing and children: FAMILY TRIP

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Who may sit in a caravan on the road? | Nobody | [Construction and Use, reg. 90](https://www.legislation.gov.uk/uksi/1986/1078/regulation/90) |
| 2 | Tyre tread on a trailer: at least... | 1.6 mm | [Towing checks](https://www.gov.uk/guidance/tow-a-trailer-with-a-car-safety-checks) |
| 3 | The caravan is wider than your car. | Fit towing mirrors | [Rule 98](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 4 | What does a breakaway cable do? | Stops a loose trailer | [Towing checks](https://www.gov.uk/guidance/tow-a-trailer-with-a-car-safety-checks) |
| 5 | Caravan on a country road. Speed limit? | 50 mph | [Rule 124](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | A two-year-old in your own car. | Always in a child seat | [Child seats](https://www.gov.uk/child-car-seats-the-rules/when-a-child-can-travel-without-a-car-seat) |
| 7 | Which door should children use? | The kerb side | [Rule 102](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |
| 8 | Children in the back. Use the... | Child locks | [Rule 102](https://www.gov.uk/guidance/the-highway-code/rules-for-drivers-and-motorcyclists-89-to-102) |

## 26. Town driving: WHAT LIMIT?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Street lights in England, no speed signs. | 30 mph | [Rule 124](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 2 | This light has been green for a long time. | Be ready to stop | [Traffic lights (theorytest.org.uk)](https://theorytest.org.uk/youre-approaching-traffic-lights-what-should-you-do-if-the-green-light-has-been-showing-for-some-time/) |
| 3 | You queue in traffic beside a side road. | Leave it clear | [Rule 151](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | A car reverses off a drive towards you. | Horn, and be ready to stop | [Rule 112](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | After a turn, your indicator still flashes. | Cancel it | [Rule 103](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | The pavement is closed for repairs. | Expect people in the road | [Rule 206](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 7 | A horse in the left lane of a roundabout. | It may go any way | [Rule 187](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 8 | Children play behind your car. You reverse. | Get out and check | [Rule 202](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 27. Signals and big roads: READ THE ROAD!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | The driver's arm goes round and round. | Turning left | [Signals](https://www.gov.uk/guidance/the-highway-code/signals-to-other-road-users) |
| 2 | Red lights come on in front of you. | It is braking | [Signals](https://www.gov.uk/guidance/the-highway-code/signals-to-other-road-users) |
| 3 | Dual carriageway, national speed limit. Car? | 70 mph | [Rule 124](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Cars join from the slip road on your left. | Make room if it is safe | [Joining a motorway (RAC)](https://www.rac.co.uk/drive/advice/driving-advice/middle-lane-hogging/) |
| 5 | A motorway sign shows 25 on black. | The junction number | [Traffic signs](https://www.gov.uk/guidance/the-highway-code/traffic-signs) |
| 6 | An electronic sign says: long delays ahead. | Think of another route | [Rule 230](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 7 | Red and yellow boards on the back. | A large, heavy vehicle | [Vehicle markings](https://www.gov.uk/guidance/the-highway-code/vehicle-markings) |
| 8 | You are over the line. The amber comes on. | Keep going | [Rule 293](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |

## 28. See and grip: DAZZLED!

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Bright lights in your mirror at night. | Set it to anti-dazzle | [Dazzle (Wheels within Wales)](https://www.wheelswithinwales.uk/avoiding-reducing-dangerous-dazzle/) |
| 2 | Why are many door mirrors curved? | They show a wider view | [Door mirrors (How a Car Works)](https://www.howacarworks.com/advanced-driving/using-the-mirrors) |
| 3 | A motorbike with its lights on by day. Why? | To be seen | [Rule 86](https://www.gov.uk/guidance/the-highway-code/rules-for-motorcyclists-83-to-88) |
| 4 | Parked cars block your view. What helps? | Shop window reflections | [Blocked view (theorytest.org.uk)](https://theorytest.org.uk/youre-waiting-to-emerge-at-a-junction-your-view-is-restricted-by-parked-vehicles-what-can-help-you-to-see-traffic-on-the-road-youre-joining/) |
| 5 | ABS brakes on loose gravel. | May need more distance | [Braking distances (AA)](https://www.theaa.com/breakdown-cover/advice/stopping-distances) |
| 6 | What is better with four-wheel drive? | Grip when you pull away | [4x4 in winter (Beyond Driving)](https://www.beyonddriving.co.uk/a-guide-to-driving-4x4s-in-the-winter/) |
| 7 | Worn tyres on a wet road. You will... | Need longer to stop | [Worn tyres (TyreSafe)](https://www.tyresafe.org/about-tyresafe/latest-news/drip-drip-drop-little-april-showers-bring-a-big-risk-on-the-roads/) |
| 8 | A heavy load on the roof. The car is... | Less stable | [Roof load (theorytest.org.uk)](https://theorytest.org.uk/how-will-a-heavy-load-on-your-roof-rack-affect-your-vehicles-handling/) |

## 29. Car care: TOO MUCH OIL?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Too much oil in the engine can cause... | Oil leaks | [Too much oil (Jalopnik)](https://jalopnik.com/1840003/overfill-engine-oil-dangers/) |
| 2 | Where does old engine oil go? | Council recycling site | [Engine oil (Warwickshire Council)](https://www.warwickshire.gov.uk/waste-recycling/restricted-waste/8) |
| 3 | Regular servicing helps your car to... | Use less fuel | [Fuel tips (AA)](https://www.theaa.com/driving-advice/fuels-environment/drive-smart) |
| 4 | Fourth gear left out: third to fifth. | It can save fuel | [Gears (Fleet News)](https://www.fleetnews.co.uk/fleet-management/simple-steps-to-cutting-your-fuel-consumption/41294) |
| 5 | Uphill, your car slows down. What helps? | A lower gear | [Gears on hills (RAC)](https://www.rac.co.uk/drive/advice/learning-to-drive/how-to-drive-a-manual/) |
| 6 | Four very short car trips every day... | Waste fuel | [Short trips (NZTA)](https://nzta.govt.nz/vehicles/choosing-the-right-vehicle/fuel-efficient-driving) |
| 7 | What comes out of an electric car's exhaust? | Nothing: it has none | [Electric cars (Defra AQEG)](https://uk-air.defra.gov.uk/research/aqeg/zero-emission-vehicles) |
| 8 | In the MOT, the garage also tests... | The exhaust fumes | [MOT manual: exhaust](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/8-nuisance) |

## 30. Trips and papers: READY TO GO?

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Wind pushes your caravan. What helps? | A stabiliser | [Stabilisers (Camping Club)](https://www.campingandcaravanningclub.co.uk/advice/equipment/towing-safe-for-the-road) |
| 2 | How much weight may push on the tow ball? | Look in the car handbook | [Nose weight (Caravan Club)](https://www.caravanclub.co.uk/advice-and-training/technical-advice/noseweights) |
| 3 | Emergency trip, no child seat. Age five. | Use the adult belt | [Child seats](https://www.gov.uk/child-car-seats-the-rules/when-a-child-can-travel-without-a-car-seat) |
| 4 | What do you need before you tax a car? | Insurance | [Car tax (Ageas)](https://www.ageas.co.uk/solved/your-car/everything-you-need-to-know-about-car-tax/) |
| 5 | Who must tax a car? | The registered keeper | [Who pays (DVLA)](https://insidedvla.blog.gov.uk/2023/03/28/5-myth-busting-facts-about-taxing-your-vehicle) |
| 6 | You drive with no MOT. What can happen? | Insurer may not pay | [No MOT (MoneySuperMarket)](https://www.moneysupermarket.com/car-insurance/insurance-without-mot/) |
| 7 | Your car breaks down in a tunnel. | Hazards on, call for help | [Dartford tunnel](https://www.connectplusm25.co.uk/wp-content/uploads/2020/02/S160265_Dartford_Tunnel_Safety_Poster_-_Update.pdf) |
| 8 | A crash. Pale, cold skin, fast breathing. | Shock | [Shock (St John Ambulance)](https://www.sja.org.uk/first-aid-advice/shock/) |
