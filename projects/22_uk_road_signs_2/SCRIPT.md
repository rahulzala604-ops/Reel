# UK road signs 2: 26 topics, 208 signs

3D animation, English voice (Voice C), 9:16, about 80 seconds each, 0 credits. The first 56 signs are in project 17.
Source: [Know Your Traffic Signs](https://www.gov.uk/government/publications/know-your-traffic-signs), 2023 edition (Department for Transport and DVSA). The page number in the tables is the page printed in the book. Rules: [The Highway Code](https://www.gov.uk/guidance/the-highway-code).
Sign images © Crown copyright, reproduced accurately and unchanged ([rules for using them](https://www.gov.uk/guidance/traffic-sign-images)). Text sources: Open Government Licence v3.0. All questions are our own, not from the DVSA question bank, and the videos are not connected to DVSA.
Pictures whose name starts with `x_` are not official sign drawings: they are cut from our own 3D scene (road markings, lights, crossings).

Files: `episodes.py` questions and spoken lines, `acts1.js` to `acts6.js` the 3D action of each question, `stage2.js` + `places.js` + `models.js` the world builder, `scene.js` the quiz on top.
Build: `python3 episodes.py`, record `script_en.json` with `tools/voicestudio_batch.py`, `python3 words.py 1 2 ...`, `bash bundle.sh`, `bash thumbs.sh` (little pictures), `bash build.sh 1 2 ...`.

## 1. Warning signs 1: WHAT'S AHEAD?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What is ahead? | A roundabout | 10 |  |
| 2 | What does this warn you about? | A side road on the right | 10 |  |
| 3 | This sign means... | Staggered junction ahead | 10 |  |
| 4 | What should you expect? | Traffic joining from the left | 10 |  |
| 5 | Which way does the road go? | It bends to the right | 10 |  |
| 6 | How does the road bend? | First left, then right | 10 |  |
| 7 | What is on this bend? | A side road | 10 |  |
| 8 | What should you be ready to do? | Stop at traffic lights | 10 |  |

## 2. Warning signs 2: WATCH THE ROAD!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What is coming up? | A steep hill down | 12 |  |
| 2 | What does 20% mean here? | A climb of 1 in 5 | 12 |  |
| 3 | Where might you see this? | After a ford | 12 | [Rule 121](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | What is a ford? | Water across the road | 12 |  |
| 5 | What is the danger here? | The edge of water | 12 |  |
| 6 | What may happen ahead? | The bridge may open | 12 |  |
| 7 | What does the windsock warn of? | Strong side winds | 12 | [Rule 232](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 8 | What is the risk here? | Ice on the road | 13 | [Rule 230](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |

## 3. Warning signs 3: WHO'S ON THE ROAD?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What could block the road? | Cattle | 15 | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 2 | Sheep ahead. What do you do? | Slow down, no horn | 14 | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 3 | Is anyone riding these horses? | No, they are wild | 14 | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 4 | What crosses the road here? | Toads | 14 |  |
| 5 | What could be in the road? | Ducks and other wild fowl | 14 | [Rule 214](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 6 | What is a cattle grid? | Metal bars across the road | 15 |  |
| 7 | What should you expect? | Slow farm vehicles | 14 | [Rule 225](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 8 | What is the danger? | Falling or fallen rocks | 13 |  |

## 4. Red circles: WHO CAN'T GO IN?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Who can still go in? | Motorbikes | 17 |  |
| 2 | Who is banned here? | Motorbikes | 17 |  |
| 3 | A 10-tonne lorry is empty. Can it go in? | No, it's still banned | 17 |  |
| 4 | Which lorry is banned? | One that bends in the middle | 17 |  |
| 5 | What is not allowed? | A horse pulling a cart | 17 |  |
| 6 | What does this one ban? | Riding or leading a horse | 17 |  |
| 7 | You are towing a caravan. What now? | Find another route | 17 |  |
| 8 | Who must not go here? | Pedestrians | 17 |  |

## 5. Orders and limits: CAN YOU PASS?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What must you not do? | Turn left | 19 |  |
| 2 | What does this order mean? | Go the way the arrow points | 19 |  |
| 3 | What kind of street is this? | A one-way street | 20 | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | What does this limit? | Width | 18 |  |
| 5 | You tow a trailer. What counts? | Car and trailer together | 18 |  |
| 6 | Can an empty 20-tonne lorry cross? | Yes, empty ones may | 18 |  |
| 7 | Who can show you this sign? | A police officer | 19 |  |
| 8 | When may you drive on? | When the road is clear | 19 | [Rule 210](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |

## 6. Speed signs: HOW FAST?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What should you expect in this zone? | Speed humps | 21 |  |
| 2 | What is the limit now? | 30 mph | 21 |  |
| 3 | What does the red line mean? | The minimum speed ends | 23 |  |
| 4 | You see this sign. What should you do? | Check your speed | 22 |  |
| 5 | How do these cameras work? | They time you over a distance | 22 |  |
| 6 | Is this 30 a legal limit? | No, it's advice | 23 |  |
| 7 | What starts at this village sign? | A 30 mph limit | 21 |  |
| 8 | Why can the limit change here? | To match the traffic | 23 |  |

## 7. Low bridges: WILL IT FIT?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Your van is 4.6 m high. Can it pass? | No, it's too high | 24 |  |
| 2 | What does this triangle warn of? | A low bridge ahead | 25 |  |
| 3 | How is this bridge different? | It's an arch bridge | 26 |  |
| 4 | A tall lorry comes the other way. You... | Give way to it | 26 |  |
| 5 | Why is this sign so early? | So lorries can change route | 25 |  |
| 6 | Which vehicle should worry? | A tall lorry | 26 |  |
| 7 | This sign lights up. Who is it for? | A vehicle that is too high | 24 |  |
| 8 | Why is this bridge striped? | So drivers see it in time | 26 |  |

## 8. Level crossings: TRAIN COMING!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What does this cross mark? | A crossing with no barrier | 32 | [Rule 297](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 2 | One train has passed. The lights still flash. | Keep waiting | 31 | [Rule 293](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 3 | Which vehicle is at risk here? | A long, low one | 29 | [Rule 294](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 4 | What is above the road? | Live electric cables | 29 |  |
| 5 | What do the red bars count down to? | A level crossing | 30 |  |
| 6 | Your load moves at 5 mph. What first? | Phone the signal operator | 29 | [Rule 294](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 7 | When do you use this phone? | If you break down on the crossing | 30 | [Rule 299](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 8 | No lights, no barrier. What do you do? | Give way to trains | 32 | [Rule 298](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |

## 9. Tram signs: TRAM AHEAD!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What crosses the road ahead? | Trams | 33 | [Rule 301](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 2 | Can you drive here in a car? | No, trams only | 33 | [Rule 300](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 3 | Who may use this route? | Trams and buses | 33 |  |
| 4 | What must you do here? | Give way to trams | 33 | [Rule 301](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 5 | Who is this sign for? | People on foot | 33 |  |
| 6 | This white light is for... | Tram drivers | 34 | [Rule 301](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 7 | What does this diamond mean? | 30 km/h, for trams only | 34 |  |
| 8 | What do the lines by the rails show? | The space a tram needs | 34 | [Rule 302](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |

## 10. Bus signs: BUS LANE!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Which vehicle must not go in? | Buses | 35 |  |
| 2 | Who may use this road? | Buses, bikes and taxis | 36 |  |
| 3 | What starts ahead? | A bus lane | 35 | [Rule 141](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | It's Sunday. Can you use this lane? | Yes, outside the times | 35 | [Rule 141](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | What comes towards you in that lane? | Buses | 37 | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 6 | What can you do after this sign? | Use both lanes | 37 |  |
| 7 | Can you drop a friend here at noon? | No, buses only | 38 | [Rule 243](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 8 | What is a bus gate? | A short road just for buses | 37 |  |

## 11. Cycle signs: SHARE THE ROAD

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What does this red circle mean? | No cycling | 40 |  |
| 2 | Same bike, but blue. What now? | Cycles only | 40 |  |
| 3 | Who shares this path? | Cyclists and walkers | 40 |  |
| 4 | How is this path different? | Each has their own side | 40 |  |
| 5 | A blue rectangle with a bike means... | A good route for cyclists | 39 | [Rule 163](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 6 | Can you drive in this lane? | No, it's for cycles | 39 | [Rule 140](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 7 | One-way street. Who comes towards you? | Cyclists | 39 | [Rule 143](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 8 | Where do you wait at a red light? | Behind the first line | 41 | [Rule 178](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 12. Traffic calming: SLOW STREETS

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Can you drive in to go shopping? | No, only to load | 42 |  |
| 2 | Grey with black lines means... | The ban ends | 43 |  |
| 3 | What is ahead? | Road humps | 85 | [Rule 153](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 4 | Who uses this street? | People and cars together | 88 | [Rule 206](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 5 | What might you meet here? | Walkers, horses, cyclists | 88 | [Rule 206](https://www.gov.uk/guidance/the-highway-code/road-users-requiring-extra-care-204-to-225) |
| 6 | What does traffic calmed mean? | Humps and narrow places | 85 | [Rule 153](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 7 | Who goes first here? | You do | 86 |  |
| 8 | Why does the road rumble here? | To warn you of a hazard | 89 |  |

## 13. Waiting and loading: CAN YOU STOP HERE?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | One red bar on blue. What is banned? | Waiting | 45 |  |
| 2 | It's 7 pm. Can you park here? | Yes, the ban is over | 44 | [Rule 238](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 3 | Which kerb mark goes with this sign? | Two yellow marks | 46 | [Rule 247](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 4 | You want to unload at 10 am. Can you? | Yes, outside those times | 46 | [Rule 247](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 5 | Where must you never park here? | On the grass or pavement | 64 | [Rule 244](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 6 | Where is loading always banned? | To the right | 47 |  |
| 7 | Who may stop here at midnight? | Only taxis | 70 | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 8 | When may you use this lay-by? | Only in an emergency | 65 | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |

## 14. Parking signs: CAN I PARK HERE?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What does the white P mean? | You can park here | 135 |  |
| 2 | You parked and left. When can you return? | After 40 minutes | 52 |  |
| 3 | Who can park here? | Blue Badge holders | 52 | [Rule 241](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 4 | You have no permit. Can you park? | No | 52 | [Rule 241](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 5 | What do you do first? | Buy a ticket | 52 |  |
| 6 | Can you park here for lunch? | No, only to load | 59 |  |
| 7 | Where may you park here? | Partly on the pavement | 58 | [Rule 244](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 8 | It's Monday noon. Can a petrol car park? | No, only charging cars | 54 |  |

## 15. Red routes and zones: DON'T STOP!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What may you still do here? | Drop off a passenger | 65 | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 2 | What do double red lines mean? | No stopping at any time | 66 | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 3 | It's 9 pm. May you stop here? | Yes, after 7 pm | 66 |  |
| 4 | There are no red lines. May you stop? | No, the sign is enough | 69 | [Rule 240](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 5 | Who is this space for? | Buses | 68 |  |
| 6 | Why read this sign as you drive in? | Its times cover the whole zone | 61 | [Rule 245](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 7 | What do the grey lines tell you? | The zone ends | 61 | [Rule 245](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |
| 8 | Who can't wait in this zone overnight? | Lorries over 5 tonnes | 62 |  |

## 16. Road markings: LINES AND WORDS

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | A solid white line across your lane. | Stop behind it | 80 | [Rule 175](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | May you drive on these stripes? | Only if it's safe | 74 | [Rule 130](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | Traffic has stopped. Where do you wait? | Before the words | 84 |  |
| 4 | You want to go straight on. Which lane? | The middle lane | 83 | [Rule 134](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 5 | Why do the bars get closer? | To make you slow down | 81 |  |
| 6 | Which studs mark the left edge? | Red | 84 |  |
| 7 | Your tyres start to rumble. Why? | You crossed the edge line | 78 |  |
| 8 | Can you stop here to drop off a child? | No, not even briefly | 65 | [Rule 238](https://www.gov.uk/guidance/the-highway-code/waiting-and-parking-238-to-252) |

## 17. Motorway signals: LOOK UP!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | This 50 has no red circle. What is it? | The advised top speed | 105 |  |
| 2 | Now the number has a red circle. | It's the law | 106 | [Rule 258](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 3 | What must you do? | Leave at the next exit | 105 |  |
| 4 | Which lane is closed ahead? | The left lane | 107 |  |
| 5 | What do you do now? | Stop, don't go past | 105 |  |
| 6 | The road looks clear. Do you slow down? | Yes, fog may be ahead | 105 | [Rule 234](https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237) |
| 7 | What does this signal mean? | The restrictions are over | 105 | [Rule 257](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 8 | What are the arrows on the road for? | To keep a safe gap | 103 |  |

## 18. Motorway signs: BLUE SIGNS

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | How far away is the exit? | Half a mile | 93 |  |
| 2 | How far is Leeds? | 59 miles | 102 |  |
| 3 | Services 10 m. How far is that? | 10 miles | 99 |  |
| 4 | What happens ahead? | A new lane joins on the left | 96 |  |
| 5 | Which lane ends? | The right-hand lane | 134 |  |
| 6 | What is the orange sign for? | A safe place if you break down | 109 | [Rule 270](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 7 | When do you need these numbers? | When you call for help | 168 |  |
| 8 | Your engine fails. Is this a good place? | No, there's nowhere to stop | 102 |  |

## 19. Direction signs: WHICH WAY?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | You want Leeds. Which exit? | The second exit | 112 |  |
| 2 | Why is A1 in brackets? | This road leads to it | 113 |  |
| 3 | You park here. What next? | Take the bus into town | 124 |  |
| 4 | Where does this arrow lead? | To a ferry for vehicles | 128 |  |
| 5 | Who is the black sign for? | Lorry drivers | 124 |  |
| 6 | How do you get to Southbridge? | Turn back at the roundabout | 113 |  |
| 7 | Where does a red border lead? | To a military site | 127 |  |
| 8 | You see this red sign. Do you follow it? | No, keep the route clear | 129 |  |

## 20. Brown signs: GUESS THE SIGN

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Where does this take you? | To a theme park | 118 |  |
| 2 | What is this helmet? | Roman remains | 118 |  |
| 3 | What do these leaves mean? | A National Trust place | 118 |  |
| 4 | A lion on a brown sign? | A safari park | 118 |  |
| 5 | A duck again, but this one is brown. | A nature reserve | 118 |  |
| 6 | Where does this sign lead? | To the beach | 118 |  |
| 7 | What can you do here? | Camp or bring a caravan | 122 |  |
| 8 | What is 150 yards ahead? | A picnic area | 122 |  |

## 21. Information signs: GOOD TO KNOW

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Can you drive through? | No, there's no way out | 134 |  |
| 2 | How do you use this place? | Pull in to let others pass | 134 | [Rule 156](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158) |
| 3 | It's 3 am. Can you count on this A&E? | No, it isn't open 24 hours | 137 |  |
| 4 | What is a dual carriageway? | A road split down the middle | 134 |  |
| 5 | Is this a ban? | No, it's advice | 134 |  |
| 6 | Where would you see this? | In a road tunnel | 137 |  |
| 7 | The police put this out. Why? | There is danger ahead | 138 |  |
| 8 | You drive here every day. Why take care? | The road layout has changed | 139 |  |

## 22. Traffic signals: WHAT DOES IT MEAN?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Green light. Can you always go? | Only if the way is clear | 140 | [Rule 176](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | This light is broken. The far one is red. | Stop | 140 | [Rule 176](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 3 | The right arrow lights up. What now? | Turning right is easier | 140 |  |
| 4 | Who are these small lights for? | Cyclists | 141 |  |
| 5 | A green arrow above your lane means... | This lane is open | 142 |  |
| 6 | A red cross above your lane means... | The lane is closed to you | 142 | [Rule 258](https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273) |
| 7 | What does the white arrow tell you? | Move to the lane on the left | 142 |  |
| 8 | The lights are out. Who goes first? | Nobody, so take care | 161 | [Rule 176](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |

## 23. Crossings: ZEBRA, PUFFIN, TOUCAN

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | People are waiting. What should you do? | Give way to them | 148 | [Rule 195](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 2 | What is clever about a puffin crossing? | It can sense people crossing | 144 | [Rule 23](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 3 | Who can cross here? | Walkers and cyclists | 145 | [Rule 25](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 4 | Who is this button for? | Horse riders | 146 | [Rule 27](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 5 | The green figure flashes. Start to cross? | No, don't start | 147 |  |
| 6 | What is next to this zebra? | A crossing for cycles | 149 | [Rule 195](https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203) |
| 7 | The island is offset. One crossing or two? | Two crossings | 148 | [Rule 28](https://www.gov.uk/guidance/the-highway-code/rules-for-pedestrians-1-to-35) |
| 8 | What does this number show? | Seconds left to cross | 149 |  |

## 24. Road works 1: ROAD WORKS!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What is ahead? | Road works | 150 | [Rule 288](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 2 | Why slow down here? | Loose stones may fly up | 160 |  |
| 3 | What does RAMP mean here? | The road level changes | 160 |  |
| 4 | There is no white line. Where do you stop? | At this sign | 158 |  |
| 5 | The worker turns the board to GO. | Drive on with care | 158 |  |
| 6 | Who can stop you with this sign? | A road worker | 161 |  |
| 7 | What will you not see for two miles? | White lines | 161 |  |
| 8 | What is on the road ahead? | Fresh, wet tar | 161 |  |

## 25. Road works 2: LANE CLOSED!

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | Which lane is closed ahead? | The right lane | 151 | [Rule 289](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 2 | Which lane is closed on this road? | The centre lane | 160 |  |
| 3 | What does the road do ahead? | It bends sharply | 160 |  |
| 4 | What opens up ahead? | An extra lane | 160 |  |
| 5 | You break down in the road works. | Wait, recovery is free | 160 |  |
| 6 | Can you follow the lorry in here? | No, works vehicles only | 155 |  |
| 7 | How do you pass this lorry? | On the right | 157 | [Rule 289](https://www.gov.uk/guidance/the-highway-code/road-works-level-crossings-and-tramways-288-to-307) |
| 8 | The road is clear. Can you overtake it? | No, stay behind it | 156 |  |

## 26. Charges and zones: DO YOU HAVE TO PAY?

| # | Question | Answer | Book page | Also see |
|---|---|---|---|---|
| 1 | What does the white C mean? | You may have to pay | 163 |  |
| 2 | Class A zone. Does a private car pay? | No, only class D can charge cars | 164 | [Clean Air Zones](https://www.gov.uk/guidance/driving-in-a-clean-air-zone) |
| 3 | When do you pay in the ULEZ? | If your car pollutes too much | 165 |  |
| 4 | Scotland. Your car fails the standard. | You can't drive in | 166 | [Low Emission Zones Scotland](https://www.lowemissionzones.scot/) |
| 5 | You're alone. Can you use the 2+ lane? | No, you need a passenger | 162 |  |
| 6 | No toll booth. How do you pay? | Online, after you cross | 163 | [Dart Charge](https://www.gov.uk/pay-dartford-crossing-charge) |
| 7 | Green light, the bus goes. Follow it? | No, one at a time | 167 |  |
| 8 | This sign lights up as you come. Why? | You are going too fast | 168 |  |
