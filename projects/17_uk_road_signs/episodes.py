"""Road signs series: every question, answer and spoken line. `python3 episodes.py` writes script_en.json (all voice lines).
Sign: (official file number, [three options], index of the right one, spoken answer). Meanings follow the gov.uk sign image list."""
import json
EP = {
 1: dict(title="RED CIRCLES", sub="What you must NOT do", intro="Red circle signs tell you what you must not do. Can you get all eight?", place="town", signs=[
  ("616", ["Road closed ahead", "No entry", "Stop and give way"], 1, "No entry for vehicles. A plate underneath may allow buses or cycles."),
  ("617", ["No vehicles", "End of speed limit", "Roundabout ahead"], 0, "No vehicles at all, although you can push a bicycle. A plate may show the times it applies."),
  ("619", ["Motorbikes have priority", "Car park ahead", "No motor vehicles"], 2, "No motor vehicles. That includes cars, vans and motorbikes."),
  ("632", ["No overtaking", "Two lanes ahead", "Keep your distance"], 0, "No overtaking. The rule lasts until you pass a sign that cancels it."),
  ("615", ["You have priority", "Two-way traffic", "Give way to oncoming traffic"], 2, "Give priority to vehicles coming towards you. Wait at the give way line, if there is one."),
  ("642", ["No stopping", "No entry", "Crossroads ahead"], 0, "No stopping. On a clearway, you can't even stop to drop off a passenger."),
  ("612", ["Bend to the right", "No right turn", "Turn right only"], 1, "No right turn. A plate underneath may show it only applies at certain times."),
  ("614", ["No U-turns", "Diversion", "Turn around here"], 0, "No U-turns. Avoid them at mini-roundabouts too, even without this sign.")]),
 2: dict(title="BLUE CIRCLES", sub="Plus STOP and GIVE WAY", intro="Blue circles mostly tell you what you must do. Here are eight signs every learner needs.", place="town", signs=[
  ("609", ["Bend to the left", "Turn left ahead", "No left turn"], 1, "You must turn left ahead. Signal in good time, and check for cyclists on your left."),
  ("610", ["Keep left", "One-way street", "Get in the right lane"], 0, "Keep left of this sign. If the arrow points the other way, keep right."),
  ("611", ["Road splits ahead", "Two-way traffic", "Pass either side"], 2, "You can pass on either side. Both ways lead to the same place."),
  ("611.1", ["Mini-roundabout", "Ring road", "No U-turns"], 0, "Mini-roundabout. Give way to traffic from the right, and go around the white circle."),
  ("672", ["Maximum speed 30", "Minimum speed 30", "Road number 30"], 1, "Blue means minimum speed. Drive at thirty or more, unless it is unsafe."),
  ("671", ["No speed limit", "End of motorway", "National speed limit"], 2, "The national speed limit applies. In a car, that is sixty on single carriageways, and seventy on dual carriageways."),
  ("602", ["Give way", "Stop every time", "Warning, bend ahead"], 0, "Give way to traffic on the major road. You can keep moving only if the way is clear."),
  ("601.1", ["Slow down only", "Give way if busy", "Stop at the line"], 2, "Stop behind the line, every time. Then wait for a safe gap before you move off.")]),
 3: dict(title="WARNING TRIANGLES", sub="What is the road doing?", intro="Red triangles give you a warning. Do you know what the road does next?", place="country", signs=[
  ("504.1", ["Hospital ahead", "Crossroads ahead", "Church ahead"], 1, "Crossroads ahead. The thicker line shows which route has priority."),
  ("505.1", ["T-junction ahead", "Dead end", "No through road"], 0, "T-junction ahead. The thick line turns left, so that is the priority route."),
  ("516", ["Two lanes ahead", "Bridge ahead", "Road narrows on both sides"], 2, "The road narrows on both sides. Don't overtake here."),
  ("520", ["Dual carriageway ends", "Lanes cross over", "Slip road ahead"], 0, "The dual carriageway ends ahead. Be ready for traffic coming towards you."),
  ("521", ["Overtake here", "Two-way traffic", "One-way street"], 1, "Two-way traffic straight ahead. Keep left, and expect vehicles coming towards you."),
  ("522", ["Turn left or right", "Railway ahead", "Two-way traffic crosses ahead"], 2, "Two-way traffic crosses your road ahead. Look both ways before you go."),
  ("557", ["Winding road", "Slippery road", "Car wash ahead"], 1, "Slippery road. In the wet, leave at least double the normal gap."),
  ("528", ["Hump bridge", "Tunnel ahead", "Speed hump"], 0, "Hump bridge ahead. Never overtake here. You can't see what is coming.")]),
 4: dict(title="PEOPLE & ANIMALS", sub="Warning triangles, part 2", intro="These triangles warn you about people, animals and trains. Ready?", place="country", signs=[
  ("544", ["No pedestrians", "Zebra crossing ahead", "Footpath only"], 1, "Zebra crossing ahead. You must give way once someone has stepped onto the crossing."),
  ("545", ["Children ahead", "No running", "Bus stop ahead"], 0, "Children going to or from school, or a playground. Slow down, and be ready to stop."),
  ("544.2", ["Hospital ahead", "No walking", "Frail people may cross"], 2, "Frail or disabled people may cross the road ahead. Be patient, and give them plenty of time."),
  ("950", ["No cycling", "Cycle route ahead", "Cycle shop ahead"], 1, "Cycle route ahead. When you overtake a cyclist, leave at least one and a half metres."),
  ("551", ["Wild animals", "Deer park only", "No animals"], 0, "Wild animals may be in the road. Drive slowly, and don't sound your horn at them."),
  ("550.1", ["No horse riding", "Racecourse", "Horses may be in the road"], 2, "Horses and riders may be in the road. Pass at under ten miles an hour, and leave two metres."),
  ("770", ["Level crossing with barrier", "Farm gate ahead", "Road closed"], 0, "Level crossing with a gate or barrier ahead. You must stop when the red lights flash."),
  ("771", ["Railway station", "Level crossing, no barrier", "Steam museum"], 1, "Level crossing with no gate or barrier. Look both ways, listen, and make sure no train is coming.")]),
 # Part 5: "@name" is a 3D prop in scene.js instead of a sign image; a 5th item is the on-screen hint (any part).
 5: dict(title="LIGHTS & POLICE", sub="What does the signal mean?", intro="Red means stop. But do you know what these eight signals mean?", place="town", word="SIGNAL",
  note="Rules: Highway Code, gov.uk © Crown copyright · Open Government Licence v3.0", signs=[
  ("@redamber", ["Get ready and go", "Stop, wait for green", "The lights are broken"], 1, "Red and amber together still means stop. Do not start until green shows.", "Red and amber together"),
  ("@amber", ["Stop at the line", "Speed up", "Keep going"], 0, "Amber means stop at the line, unless you are so close that stopping might cause a crash.", "Amber on its own"),
  ("@arrow", ["Wait for full green", "Go in any direction", "Go left if it is clear"], 2, "If the way is clear, you can go, but only in the direction of the arrow.", "Red light, green arrow"),
  ("@pelican", ["Wait for green", "Give way to people crossing", "The signal is faulty"], 1, "Give way to anyone on the crossing. If it is clear, carry on with caution.", "Flashing amber, pelican crossing"),
  ("@flashred", ["You must stop", "Slow down and look", "Go if no train is near"], 0, "You must stop. If the lights keep flashing after a train goes by, another one is coming.", "Flashing red, level crossing"),
  ("@stopfront", ["Come forward", "Turn right", "Stop"], 2, "A raised arm facing you means stop. You must obey signals from police officers.", "Officer facing you"),
  ("@stopback", ["Drive past", "Stop behind the officer", "Turn left"], 1, "Stop. This signal is for traffic coming from behind the officer.", "Officer facing away from you"),
  ("@beckon", ["Come forward", "Slow down", "Stop here"], 0, "The officer is waving you on. Move forward when it is safe.", "Officer facing you, waving")]),
 # Part 6: "#name" is a marking drawn on the road in marks.js.
 6: dict(title="ROAD MARKINGS", sub="Can you read the road?", intro="The road is talking to you. Can you read these eight markings?", place="town", word="MARKING",
  note="Rules: Highway Code, gov.uk © Crown copyright · Open Government Licence v3.0", signs=[
  ("#giveway", ["Stop every time", "Give way", "No entry"], 1, "Give way to traffic on the main road. The triangle warns you just before the line.", "Double broken lines across your lane"),
  ("#hazard", ["Hazard ahead", "Overtake now", "Road is ending"], 0, "When the lines get longer and the gaps get shorter, there is a hazard ahead.", "The centre line gets longer"),
  ("#broken", ["Never cross it", "Park here", "Cross only if it is safe"], 2, "The line nearer to you is broken, so you may cross to overtake, if it is safe.", "Broken line on your side"),
  ("#solid", ["Do not cross it", "Cross to overtake cars", "Bus lane"], 0, "The line nearer to you is solid, so do not cross it. There are only a few exceptions, like passing a stationary vehicle.", "Solid line on your side"),
  ("#chevron", ["Overtaking lane", "Emergencies only", "Waiting area"], 1, "Chevrons with solid edges. You must not enter, except in an emergency.", "Chevrons with solid edges"),
  ("#box", ["Wait in the box", "Parking space", "Enter only if your exit is clear"], 2, "Do not enter until your exit is clear. You may wait in the box to turn right, if only oncoming traffic is stopping you.", "Yellow box junction"),
  ("#yellow", ["No waiting at any time", "No waiting at night", "Loading bay"], 0, "Double yellow lines mean no waiting at any time, even if there is no sign.", "Double yellow lines"),
  ("#zigzag", ["Short stops only", "No parking, no overtaking", "School entrance"], 1, "Never park on the zigzag lines, and never overtake the moving vehicle nearest the crossing.", "White zigzag lines")]),
 7: dict(title="MOTORWAY SIGNS", sub="And what the colours mean", intro="Would you know where to go on a motorway? Try these eight signs.", place="motorway", signs=[
  ("2901", ["Motorway starts here", "Bridge ahead", "Railway station"], 0, "The motorway starts here. Learners need an approved instructor, and a car with dual controls."),
  ("823", ["Three lanes ahead", "Steep hill", "300 yards to the exit"], 2, "Each bar means about one hundred yards, so the exit is about three hundred yards away."),
  ("6031.1", ["Slow down only", "Do not use this lane", "Services closed"], 1, "This lane is closed. You must not drive in it, even if it looks empty.", "Shown above your lane"),
  ("2713", ["Nearest emergency phone", "No phones allowed", "Call centre"], 0, "The arrow points to the nearest emergency telephone. Use it if you break down."),
  ("2931", ["Motorway closed", "No entry", "End of motorway"], 2, "The motorway ends here. Check your speedometer, because you may be going faster than you think."),
  ("2025", ["Motorway", "Primary route", "Tourist route"], 1, "Green signs are for primary routes. White signs are for non-primary routes.", "What does a green sign mean?"),
  ("2209", ["Tourist attraction", "Motorway services", "Road works"], 0, "Brown signs show the way to tourist attractions.", "What does a brown sign mean?"),
  ("2703V", ["Loading area", "No through road", "Diversion route"], 2, "This is a diversion route. Keep following the same symbol.")]),
}
OUTRO = {1: "How many did you get out of eight? Follow for part two.", 2: "What was your score out of eight? Tell us in the comments.", 3: "How many did you know? Follow for part four.", 4: "What was your score out of eight? Send this to a learner driver.", 5: "How many did you get out of eight? Follow for more signs and signals.", 6: "What was your score out of eight? Send this to a learner driver.", 7: "How many did you get out of eight? Follow for more signs and signals."}
def lines(n):
    e = EP[n]; return [("intro", e["intro"])] + [(f"s{i+1}", s[3]) for i, s in enumerate(e["signs"])] + [("outro", OUTRO[n])]
if __name__ == "__main__":
    for e in EP.values(): assert len(e["signs"]) == 8 and all(len(s[1]) == 3 for s in e["signs"])
    json.dump({"title": "UK road signs", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": t, "spoken": t} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
