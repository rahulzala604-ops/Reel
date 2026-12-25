"""The long 16:9 theory video: the 21 quizzes of projects 17, 18 and 19 in DVSA topic order, 8 questions each.
`python3 parts.py` writes script_en.json (the lines only this video has) and build/parts.json, which soundtrack.py --wide of each project reads.
Every part ends with its own line here instead of the "follow for more" line of the short video."""
import json, pathlib
R, M, S = "17_uk_road_signs", "18_uk_safety_margins", "19_uk_theory_quiz"
P = [  # project, episode, name in the list, line at the end of the part
 (S, 1, "Alertness", "That is part one. Next, your attitude on the road."),
 (S, 2, "Attitude", "Keep count of your score. Next, is your car safe?"),
 (S, 3, "Your vehicle", "Now, how long does a car take to stop?"),
 (M, 1, "Stopping distances", "Learn this chart for your test. Next, skids and bad weather."),
 (M, 2, "Skids and bad weather", "Now, let's look for hazards."),
 (S, 4, "Hazard awareness", "Next, people who need more space."),
 (S, 5, "Vulnerable road users", "Now, lorries, buses and trams."),
 (S, 6, "Other vehicles", "Next, how to control the car."),
 (S, 7, "Vehicle handling", "Now, are you ready for the motorway?"),
 (S, 8, "Motorway rules", "You are nearly half way. Next, who goes first?"),
 (S, 9, "Rules of the road", "Now, road signs. First, the red circles."),
 (R, 1, "Signs: red circles", "Next, the blue circles."),
 (R, 2, "Signs: blue circles", "Now, the warning triangles."),
 (R, 3, "Signs: warnings", "Next, warnings about people and animals."),
 (R, 4, "Signs: people, animals", "Now, traffic lights and police signals."),
 (R, 5, "Signals and police", "Next, the markings on the road."),
 (R, 6, "Road markings", "Now, signs on the motorway."),
 (R, 7, "Motorway signs", "That is all the signs. Next, your documents."),
 (S, 10, "Documents", "Now, what to do in an emergency."),
 (S, 11, "Incidents", "Last part. Loads, trailers and passengers."),
 (S, 12, "Vehicle loading", "That is all of the questions. In the real test, you need forty three out of fifty to pass this part. Keep practising, and good luck."),
]
OPEN = [("intro", "One hundred and sixty eight questions for the UK theory test."), ("s1", "Every topic, from road signs to first aid. Choose your answer before the time runs out."), ("outro", "Count your score as you go. Ready? Let's start.")]
OPEN_SCENES = [(2, 2), (4, 0), (5, 1), (6, 2), (8, 3), (11, 0)]  # episode and question of project 19 whose worlds are shown behind the opening
NOTE = "Our own practice questions, not the official ones. Rules and signs: gov.uk © Crown copyright · Open Government Licence v3.0 · Not connected to DVSA"
LINES = [(i, t) for i, (_, t) in enumerate(OPEN)] + [(100 + i, p[3]) for i, p in enumerate(P, 1)]
if __name__ == "__main__":
    json.dump({"title": "UK theory test, long video", "takes": [{"take": "long", "lines": [{"id": i, "text": t, "spoken": t} for i, t in LINES]}]}, open("script_en.json", "w"), indent=1)
    pathlib.Path("build").mkdir(exist_ok=True)
    json.dump({f"{p[:2]}:{n}": dict(part=i, parts=[x[2] for x in P], outro=t, wav=f"../21_uk_theory_long/audio/en/{100 + i:02d}.wav", first=(i - 1) * 8 + 1, total=len(P) * 8, note=NOTE) for i, (p, n, _, t) in enumerate(P, 1)}, open("build/parts.json", "w"))
    assert len(P) == 21 and all(len(p[2]) <= 24 for p in P); print(len(LINES), "lines")
