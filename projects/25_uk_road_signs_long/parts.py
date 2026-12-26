"""The long 16:9 road signs video: the 26 quizzes of project 22, 8 questions each.
`python3 parts.py` writes script_en.json (the lines only this video has) and build/parts.json, which project 22's soundtrack.py --wide reads.
Every part ends with its own line here instead of the "tell us in the comments" line of the short video."""
import json, pathlib, re
P = [  # name in the list, line at the end of the part. Part n is episode n of project 22
 ("Warnings: bends", "That was part one. Next, hills, water and wind."),
 ("Warnings: hills, water", "Now, warnings about people and animals."),
 ("Warnings: who's ahead", "Next, the red circles."),
 ("Red circles", "Now, signs that give orders."),
 ("Orders and limits", "Next, signs about your speed."),
 ("Speed signs", "Now, how high is your vehicle?"),
 ("Low bridges", "Next, level crossings."),
 ("Level crossings", "Now, signs for trams."),
 ("Tram signs", "Next, bus lanes."),
 ("Bus signs", "Now, signs for cyclists."),
 ("Cycle signs", "Next, streets that slow you down."),
 ("Traffic calming", "Now, where can you stop and load?"),
 ("Waiting and loading", "That is half way. How many did you get so far?"),
 ("Parking signs", "Next, red routes and special zones."),
 ("Red routes and zones", "Now, look down. The markings on the road."),
 ("Road markings", "Next, look up. The signals over the motorway."),
 ("Motorway signals", "Now, the blue motorway signs."),
 ("Motorway signs", "Next, signs that show you the way."),
 ("Direction signs", "Now, the brown signs."),
 ("Brown signs", "Next, signs that give you information."),
 ("Information signs", "Now, traffic lights and signals."),
 ("Traffic signals", "Next, crossings for people."),
 ("Crossings", "Now, road works."),
 ("Road works", "Next, big road works with closed lanes."),
 ("Road works: lanes", "Last part. Charges and zones."),
 ("Charges and zones", "That is the last sign. Watch the hard parts again before your test. Good luck."),
]
OPEN = [("intro", "{208|Two hundred and eight} questions about UK road signs, signals and markings."), ("s1", "Look at the sign, and choose your answer before the time runs out. Then watch what it means on the road."), ("outro", "Count your score as you go. Ready? Let's start.")]
OPEN_SCENES = [(1, 0), (3, 2), (8, 1), (9, 1), (17, 0), (25, 1)]  # episode and question whose worlds are shown behind the opening
NOTE = "Our own practice questions, not the official ones. Signs: Know Your Traffic Signs, gov.uk © Crown copyright · Open Government Licence v3.0 · Not connected to DVSA"
said = lambda t: re.sub(r"\{[^|]*\|([^}]*)\}", r"\1", t)  # {on screen|spoken}
LINES = [(i, said(t)) for i, (_, t) in enumerate(OPEN)] + [(100 + i, p[1]) for i, p in enumerate(P, 1)]
if __name__ == "__main__":
    json.dump({"title": "UK road signs, long video", "takes": [{"take": "long", "lines": [{"id": i, "text": t, "spoken": t} for i, t in LINES]}]}, open("script_en.json", "w"), indent=1)
    pathlib.Path("build").mkdir(exist_ok=True)
    json.dump({n: dict(part=n, parts=[x[0] for x in P], outro=t, wav=f"../25_uk_road_signs_long/audio/en/{100 + n:02d}.wav", first=(n - 1) * 8 + 1, total=len(P) * 8, note=NOTE) for n, (_, t) in enumerate(P, 1)}, open("build/parts.json", "w"))
    assert len(P) == 26 and all(len(p[0]) <= 24 for p in P); print(len(LINES), "lines")
