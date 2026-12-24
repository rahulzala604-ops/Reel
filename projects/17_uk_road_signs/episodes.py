"""Road signs series: every question, answer and spoken line. `python3 episodes.py` writes script_en.json (all voice lines).
Sign: (official file number, [three options], index of the right one, spoken answer). Meanings follow the gov.uk sign image list."""
import json
EP = {
 1: dict(title="RED CIRCLES", sub="What you must NOT do", intro="Red circle signs tell you what you must not do. Can you get all eight?", place="town", signs=[
  ("616", ["Road closed ahead", "No entry", "Stop and give way"], 1, "No entry for vehicles."),
  ("617", ["No vehicles", "End of speed limit", "Roundabout ahead"], 0, "No vehicles at all. You may push a bicycle."),
  ("619", ["Motorbikes have priority", "Car park ahead", "No motor vehicles"], 2, "No motor vehicles."),
  ("632", ["No overtaking", "Two lanes ahead", "Keep your distance"], 0, "No overtaking."),
  ("615", ["You have priority", "Two-way traffic", "Give way to oncoming traffic"], 2, "Give priority to vehicles coming towards you."),
  ("642", ["No stopping", "No entry", "Crossroads ahead"], 0, "No stopping. This is a clearway."),
  ("612", ["Bend to the right", "No right turn", "Turn right only"], 1, "No right turn."),
  ("614", ["No U-turns", "Diversion", "Turn around here"], 0, "No U-turns.")]),
 2: dict(title="BLUE CIRCLES", sub="Plus STOP and GIVE WAY", intro="Blue circles mostly tell you what you must do. Here are eight signs every learner needs.", place="town", signs=[
  ("609", ["Bend to the left", "Turn left ahead", "No left turn"], 1, "You must turn left ahead."),
  ("610", ["Keep left", "One-way street", "Get in the right lane"], 0, "Keep left of this sign."),
  ("611", ["Road splits ahead", "Two-way traffic", "Pass either side"], 2, "You can pass on either side."),
  ("611.1", ["Mini-roundabout", "Ring road", "No U-turns"], 0, "Mini-roundabout. Give way to traffic from the right."),
  ("672", ["Maximum speed 30", "Minimum speed 30", "Road number 30"], 1, "Blue means minimum speed. Thirty miles an hour."),
  ("671", ["No speed limit", "End of motorway", "National speed limit"], 2, "The national speed limit applies."),
  ("602", ["Give way", "Stop every time", "Warning, bend ahead"], 0, "Give way to traffic on the major road."),
  ("601.1", ["Slow down only", "Give way if busy", "Stop at the line"], 2, "Stop at the line, every time, even if the road looks clear.")]),
 3: dict(title="WARNING TRIANGLES", sub="What is the road doing?", intro="Red triangles give you a warning. Do you know what the road does next?", place="country", signs=[
  ("504.1", ["Hospital ahead", "Crossroads ahead", "Church ahead"], 1, "Crossroads ahead."),
  ("505.1", ["T-junction ahead", "Dead end", "No through road"], 0, "T-junction ahead."),
  ("516", ["Two lanes ahead", "Bridge ahead", "Road narrows on both sides"], 2, "The road narrows on both sides."),
  ("520", ["Dual carriageway ends", "Lanes cross over", "Slip road ahead"], 0, "The dual carriageway ends ahead."),
  ("521", ["Overtake here", "Two-way traffic", "One-way street"], 1, "Two-way traffic straight ahead."),
  ("522", ["Turn left or right", "Railway ahead", "Two-way traffic crosses ahead"], 2, "Two-way traffic crosses your road ahead."),
  ("557", ["Winding road", "Slippery road", "Car wash ahead"], 1, "Slippery road. Slow down, and leave a bigger gap."),
  ("528", ["Hump bridge", "Tunnel ahead", "Speed hump"], 0, "Hump bridge ahead.")]),
 4: dict(title="PEOPLE & ANIMALS", sub="Warning triangles, part 2", intro="These triangles warn you about people, animals and trains. Ready?", place="country", signs=[
  ("544", ["No pedestrians", "Zebra crossing ahead", "Footpath only"], 1, "Zebra crossing ahead. Be ready to stop."),
  ("545", ["Children ahead", "No running", "Bus stop ahead"], 0, "Children going to or from school, or a playground."),
  ("544.2", ["Hospital ahead", "No walking", "Frail people may cross"], 2, "Frail or disabled people may cross the road ahead."),
  ("950", ["No cycling", "Cycle route ahead", "Cycle shop ahead"], 1, "Cycle route ahead. Watch for cyclists."),
  ("551", ["Wild animals", "Deer park only", "No animals"], 0, "Wild animals may be in the road."),
  ("550.1", ["No horse riding", "Racecourse", "Horses may be in the road"], 2, "Horses and riders may be in the road. Pass wide and slow."),
  ("770", ["Level crossing with barrier", "Farm gate ahead", "Road closed"], 0, "Level crossing with a gate or barrier ahead."),
  ("771", ["Railway station", "Level crossing, no barrier", "Steam museum"], 1, "Level crossing with no gate or barrier. Look, and listen.")]),
}
OUTRO = {1: "How many did you get out of eight? Follow for part two.", 2: "What was your score out of eight? Tell us in the comments.", 3: "How many did you know? Follow for part four.", 4: "What was your score out of eight? Send this to a learner driver."}
def lines(n):
    e = EP[n]; return [("intro", e["intro"])] + [(f"s{i+1}", s[3]) for i, s in enumerate(e["signs"])] + [("outro", OUTRO[n])]
if __name__ == "__main__":
    for e in EP.values(): assert len(e["signs"]) == 8 and all(len(s[1]) == 3 for s in e["signs"])
    json.dump({"title": "UK road signs", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": t, "spoken": t} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
