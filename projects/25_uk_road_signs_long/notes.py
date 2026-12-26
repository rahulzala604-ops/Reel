"""python3 notes.py (after build.sh) -> POST_LONG.md: title and description of the long road signs video, with chapters."""
import pathlib
d = ["208 practice questions about UK road signs, signals and road markings, with answers, acted out in 3D. Warning signs, red circles, speed limits, low bridges, level crossings, trams, bus lanes, parking plates, red routes, motorway signs, road works and more. Choose your answer before the time runs out, and count your score.", "",
     "CHAPTERS", pathlib.Path("build/chapters.txt").read_text().strip(), "",
     "These are our own practice questions, not the official ones.", "", "SOURCES", "Know Your Traffic Signs: https://www.gov.uk/government/publications/know-your-traffic-signs", "The Highway Code, traffic signs: https://www.gov.uk/guidance/the-highway-code/traffic-signs", "",
     "Sign images © Crown copyright. Contains public sector information licensed under the Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "Not connected to DVSA.", "", "#UKRoadSigns #TheoryTest #LearnerDriver"]
t = "\n".join(d); assert len(t) < 5000, "YouTube allows 5,000 characters"
pathlib.Path("POST_LONG.md").write_text("\n".join(["# Long road signs video (16:9)", "", "**Title:** UK Road Signs: 208 Questions and Answers in 3D (Theory Test)", "", "**Description** (paste all of it, the times become chapters):", "", "```", t, "```", ""])); print(len(t), "characters")
