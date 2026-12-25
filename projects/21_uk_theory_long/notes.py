"""python3 notes.py (after build.sh) -> POST_LONG.md: title and description of the long theory video, with chapters and the gov.uk pages the questions were checked on."""
import pathlib, re
U = set()
for p in ("17_uk_road_signs", "18_uk_safety_margins", "19_uk_theory_quiz"):
    for f in pathlib.Path("..", p).glob("*.md"): U |= {u.rstrip(",.;") for u in re.findall(r"https://www\.gov\.uk/[^\s)>|\"]+", f.read_text())}
U -= {"https://www.gov.uk/guidance/the-highway-code"}
d = ["168 practice questions for the UK car theory test, with answers, acted out in 3D. Every DVSA topic is here: alertness, attitude, your vehicle, stopping distances, hazards, vulnerable road users, motorway rules, road signs, road markings, documents, first aid and vehicle loading. Choose your answer before the time runs out, and count your score.", "",
     "In the real car test the multiple choice part has 50 questions in 57 minutes, and you need 43 to pass. The hazard perception part is separate, and you must pass both.", "",
     "CHAPTERS", pathlib.Path("build/chapters.txt").read_text().strip(), "",
     "These are our own practice questions, not the official ones.", "", "SOURCES", "https://www.gov.uk/theory-test/multiple-choice-questions", "https://www.gov.uk/theory-test/pass-mark-and-result", *sorted(U), "",
     "Contains public sector information licensed under the Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "Not connected to DVSA.", "", "#UKTheoryTest #TheoryTest #LearnerDriver"]
t = "\n".join(d); assert len(t) < 5000, "YouTube allows 5,000 characters"
pathlib.Path("POST_LONG.md").write_text("\n".join(["# Long theory video (16:9)", "", "**Title:** UK Theory Test: 168 Questions and Answers in 3D (All Topics)", "", "**Description** (paste all of it, the times become chapters):", "", "```", t, "```", ""])); print(len(t), "characters,", len(U) + 2, "sources")
