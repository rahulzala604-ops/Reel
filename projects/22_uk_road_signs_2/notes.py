"""python3 notes.py -> SCRIPT.md (208 questions, answers, book pages, Highway Code rules) and, if missing, POST_EN.md (titles and captions; the current one was edited by hand), written from episodes.py."""
import os
from episodes import EP
HC = "https://www.gov.uk/guidance/the-highway-code/"; BOOK = "https://www.gov.uk/government/publications/know-your-traffic-signs"
PAGES = [(1, 35, "rules-for-pedestrians-1-to-35"), (103, 158, "general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158"), (159, 203, "using-the-road-159-to-203"), (204, 225, "road-users-requiring-extra-care-204-to-225"), (226, 237, "driving-in-adverse-weather-conditions-226-to-237"), (238, 252, "waiting-and-parking-238-to-252"), (253, 273, "motorways-253-to-273"), (274, 287, "breakdowns-and-incidents-274-to-287"), (288, 307, "road-works-level-crossings-and-tramways-288-to-307")]
url = lambda n: HC + next(p for a, b, p in PAGES if a <= n <= b)
# Highway Code rule that says the same as the answer (every one was read next to the question)
RULE = {2: dict(brakes=121, wind=232, ice=230), 3: dict(cattle=214, sheep=214, wild=214, duck=214, farm=225), 5: dict(oneway=143, patrol=210), 8: dict(cross=297, another=293, ground=294, slow=294, phone=299, loco=298),
        9: dict(tramx=301, tramonly=300, tramgw=301, bar=301, swept=302), 10: dict(lanea=141, sunday=141, contra=143, nostop=243), 11: dict(recom=163, cyclane=140, contrac=143, asl=178), 12: dict(hump=153, home=206, quiet=206, calm=153),
        13: dict(at7=238, noload=247, oneload=247, verge=244, taxi=240, layby=240), 14: dict(badge=241, permit=241, pave=244), 15: dict(urban=240, dred=240, clearw=240, zone=245, zoneend=245), 16: dict(stopline=175, hatch=130, lanes=134, school=238),
        17: dict(ring=258, fog=234, endr=257), 18: dict(emerg=270), 21: dict({"pass": 156}), 22: dict(green=176, broken=176, redx=258, out=176),
        23: dict(zebra2=195, puffin=23, toucan=25, eques=27, parallel=195, stagger=28), 24: dict(works=288), 25: dict(rclosed=289, kright=289)}
MORE = {"caz": ("Clean Air Zones", "https://www.gov.uk/guidance/driving-in-a-clean-air-zone"), "toll": ("Dart Charge", "https://www.gov.uk/pay-dartford-crossing-charge"), "lez": ("Low Emission Zones Scotland", "https://www.lowemissionzones.scot/")}  # gov.uk's own clean air zone page links to it
POST = {  # title, first line of the caption, extra hashtag
 1: ("What's Round the Corner? 8 UK Junction and Bend Signs", "Roundabout, side road or double bend? You get three seconds, then the 3D road shows you.", "#warningsigns"),
 2: ("Steep Hill, Ford or Ice? 8 UK Warning Signs", "Hills, water, wind and ice, all in one quiz. One of them asks you to test your brakes.", "#warningsigns"),
 3: ("Toads, Ducks and Wild Horses: 8 Real UK Road Signs", "Yes, there really is a UK sign for toads. Can you read these eight?", "#animalsigns"),
 4: ("Who Can't Go In? 8 Red Circle Road Signs", "A red circle usually means no. But no to whom?", "#redcircle"),
 5: ("Order or Ban? 8 UK Signs You Must Obey", "Blue circles tell you what to do. Red circles tell you what not to do.", "#signsgivingorders"),
 6: ("20 Zone, Cameras, Village 30: 8 UK Speed Signs", "One of these numbers is only advice. Which one?", "#speedlimit"),
 7: ("Would Your Van Fit? 8 Low Bridge Signs", "Know your height before you drive under. Eight signs that save roofs.", "#lowbridge"),
 8: ("Train Coming! 8 Level Crossing Signs", "One train has passed and the lights still flash. What do you do?", "#levelcrossing"),
 9: ("What Does the Diamond Mean? 8 UK Tram Signs", "Trams have their own signs and their own lights. Here is how to read them.", "#tram"),
 10: ("Can You Use the Bus Lane on Sunday? 8 UK Bus Signs", "The small words on the sign decide it. Read them before you move over.", "#buslane"),
 11: ("Red Bike or Blue Bike? 8 UK Cycle Signs", "Same bike, two colours, two opposite meanings.", "#cycling"),
 12: ("Home Zone, Quiet Lane, Humps: 8 Slow Street Signs", "Some streets are made for people first. These signs tell you where.", "#trafficcalming"),
 13: ("Can You Stop Here? 8 UK Waiting and Loading Signs", "Waiting, loading and stopping are three different things. The plate tells you which one is banned.", "#parkingrules"),
 14: ("Can You Park Here? 8 UK Parking Signs", "You found a space. Read the sign before you lock the car.", "#parking"),
 15: ("Red Lines and Clearways: 8 Signs That Say Don't Stop", "One of these roads has no red lines at all, and you still can't stop.", "#redroute"),
 16: ("The Road Is Talking to You: 8 UK Road Markings", "Look down as well as up. These eight markings are all orders or warnings.", "#roadmarkings"),
 17: ("50 With No Red Circle? 8 Motorway Signals", "The red circle makes the number the law. Without it, it is advice.", "#motorway"),
 18: ("How Far Is 1/2 m? 8 UK Motorway Signs", "On a UK sign the letter m means miles. Ready for seven more?", "#motorway"),
 19: ("Why Is A1 in Brackets? 8 UK Direction Signs", "Green, white, black, yellow and red: every colour on a direction sign has a job.", "#roadtrip"),
 20: ("Guess the Brown Sign! 8 UK Tourist Signs", "Oak leaves, a helmet and a lion. Where do they lead?", "#daysout"),
 21: ("Red H or Blue H? 8 UK Information Signs", "These signs don't order you about. They help you, if you know them.", "#didyouknow"),
 22: ("Can You Always Go on Green? 8 Traffic Light Questions", "Green, broken, tiny, or switched off. What does each light mean for you?", "#trafficlights"),
 23: ("Zebra, Puffin, Toucan: 8 UK Crossings", "Who can ride across? Who must press the button twice? Eight crossings in 3D.", "#pedestriancrossing"),
 24: ("STOP, GO, RAMP: 8 UK Road Works Signs", "Red and yellow signs are temporary, but you still have to follow them.", "#roadworks"),
 25: ("Can You Overtake the Convoy? 8 Big Road Works Signs", "Closed lanes, an extra lane, free recovery and a convoy. What do you do?", "#roadworks"),
 26: ("Who Pays in a Clean Air Zone? 8 UK Charge Signs", "Congestion Charge, clean air zones, ULEZ and tolls. Do you have to pay?", "#cleanair")}
if __name__ == "__main__":
    s = ["# UK road signs 2: 26 topics, 208 signs", "", "3D animation, English voice (Voice C), 9:16, about 80 seconds each, 0 credits. The first 56 signs are in project 17.",
         f"Source: [Know Your Traffic Signs]({BOOK}), 2023 edition (Department for Transport and DVSA). The page number in the tables is the page printed in the book. Rules: [The Highway Code]({HC.rstrip('/')}).",
         "Sign images © Crown copyright, reproduced accurately and unchanged ([rules for using them](https://www.gov.uk/guidance/traffic-sign-images)). Text sources: Open Government Licence v3.0. All questions are our own, not from the DVSA question bank, and the videos are not connected to DVSA.",
         "Pictures whose name starts with `x_` are not official sign drawings: they are cut from our own 3D scene (road markings, lights, crossings).", "",
         "Files: `episodes.py` questions and spoken lines, `acts1.js` to `acts6.js` the 3D action of each question, `stage2.js` + `places.js` + `models.js` the world builder, `scene.js` the quiz on top.",
         "Build: `python3 episodes.py`, record `script_en.json` with `tools/voicestudio_batch.py`, `python3 words.py 1 2 ...`, `bash bundle.sh`, `bash thumbs.sh` (little pictures), `bash build.sh 1 2 ...`.", ""]
    p = ["# Titles and captions: UK road signs 2, 26 videos", "", "Add your own page name. Do not write that the page is official or connected to DVSA.", ""]
    for n, e in EP.items():
        R = RULE.get(n, {}); assert not set(R) - {q["key"] for q in e["signs"]}, (n, set(R) - {q["key"] for q in e["signs"]})
        s += [f"## {n}. {e['topic'].capitalize()}: {e['title']}", "", "| # | Question | Answer | Book page | Also see |", "|---|---|---|---|---|"]
        for i, q in enumerate(e["signs"], 1):
            also = [f"[Rule {R[q['key']]}]({url(R[q['key']])})"] if q["key"] in R else []
            if n == 26 and q["key"] in MORE: also.append("[{}]({})".format(*MORE[q["key"]]))
            s.append(f"| {i} | {q['q']} | {q['opts'][q['ok']]} | {q['page']} | {', '.join(also)} |")
        t, hook, tag = POST[n]; t += " #shorts"; assert len(t) <= 100, t
        s.append(""); p += [f"## {n}. {e['topic'].capitalize()} (UK_Signs_{n:02d}.mp4)", "", f"**Title:** {t}", "", "**Caption:**", "", hook, "", e["outro"], "", *[f"✅ {i}. {q['tip']}" for i, q in enumerate(e["signs"], 1)], ""]
        if n == 26: p += ["Charges and zones can change. Check before you travel: gov.uk/guidance/driving-in-a-clean-air-zone, gov.uk/pay-dartford-crossing-charge, lowemissionzones.scot", ""]
        p += ["Source: Know Your Traffic Signs, gov.uk/government/publications/know-your-traffic-signs", "Sign images © Crown copyright. Contains public sector information licensed under the Open Government Licence v3.0.", "These are original practice questions. This page is not connected to the DVSA.", "", f"#roadsigns #theorytest #ukdriving #learnerdriver {tag}", ""]
    open("SCRIPT.md", "w").write("\n".join(s))
    if not os.path.exists("POST_EN.md"): open("POST_EN.md", "w").write("\n".join(p))  # edited by hand since: do not overwrite
    print(len(s), "lines in SCRIPT.md,", sum(len(r) for r in RULE.values()), "Highway Code rules"); print("\n".join(sorted({url(r) for d in RULE.values() for r in d.values()} | {u for _, u in MORE.values()} | {BOOK, HC.rstrip("/"), "https://www.gov.uk/guidance/traffic-sign-images"})))
