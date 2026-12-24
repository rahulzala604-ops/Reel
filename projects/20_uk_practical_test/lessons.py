"""The 12 practical test lessons. S(key, title, spoken line, points shown as cards, source). `python3 lessons.py` writes script_en.json for tools/voicestudio_batch.py.
kind = word on the step label. world "one" = the whole lesson is one continuous 3D scene (the car really drives the manoeuvre); otherwise every step has its own scene.
think = seconds the question stays on screen before the answer is spoken."""
import json
TEST, DT1, RES, TOP, SMTM, HC = "driving-test", "dt1", "result", "top10", "smtm", "hc"
def S(key, t, say, pts, src, tip=None): return dict(key=key, t=t, say=say, pts=pts, src=src, tip=tip or t)
EP = {
 1: dict(topic="HOW IT WORKS", title="THE DRIVING TEST", sub="Every part, explained", kind="PART", intro="What happens in the UK practical driving test? Here is every part.", steps=[
  S("eyes", "The eyesight check", "First, the eyesight check. Read a number plate from twenty metres. If you cannot, the test ends.", ["Read a number plate", "From 20 metres away"], TEST, "Eyesight: 20 metres"),
  S("tellme", "One tell me question", "Next, one tell me question. You explain a safety check, before you drive.", ["Before you drive", "You explain a safety check"], SMTM, "Tell me: explain a check"),
  S("drive", "The drive", "Then you drive for around thirty five minutes, but not on motorways.", ["About 35 minutes", "No motorways"], TEST, "Driving: about 35 minutes"),
  S("showme", "One show me question", "On the way, one show me question. You use a control, like the horn, when it is safe.", ["While you drive", "Only when it is safe"], SMTM, "Show me: use a control"),
  S("indep", "Independent driving", "For part of the drive, you follow a sat nav or road signs, without step by step help.", ["20 to 35 minutes", "Sat nav or road signs"], TEST, "Independent: sat nav or signs"),
  S("pullover", "Pulling over and moving off", "You also pull over and move off again. Once on a hill, and once from behind a parked car.", ["A normal stop", "A hill start", "Behind a parked car"], TEST, "Stops: normal, hill, parked car"),
  S("onereverse", "One reversing exercise", "And one reversing exercise. A parallel park, a bay park, or pulling up on the right.", ["Parallel park", "Bay park", "Pull up on the right"], TEST, "Reversing: one exercise"),
  S("passmark", "How to pass", "To pass, make no more than fifteen driving faults, and no serious or dangerous ones.", ["15 driving faults at most", "0 serious or dangerous"], TEST, "Pass: 15 small faults at most")]),
 2: dict(topic="TELL ME 1 TO 7", title="TELL ME!", sub="Car safety questions, part 1", kind="TELL ME", think=2.2, intro="Tell me questions. Your examiner will ask one of these before you drive.", steps=[
  S("t_brakes", "Are the brakes working?", "The brakes should not feel spongy or slack. Test them as you set off. The car should not pull to one side.", ["Not spongy or slack", "Test as you set off", "No pulling to one side"], SMTM, "Brakes: not spongy or slack"),
  S("t_pressure", "Where are the tyre pressures?", "In the car's handbook. Use a reliable gauge, when the tyres are cold. And do not forget the spare.", ["In the handbook", "Gauge, when tyres are cold", "Check the spare too"], SMTM, "Tyre pressures: handbook"),
  S("t_head", "Is the head restraint right?", "The rigid part should be at least as high as your eyes, or the top of your ears. And close to your head.", ["As high as eyes or ears", "Close to your head"], SMTM, "Head restraint: eye or ear height"),
  S("t_tread", "Are the tyres safe?", "No cuts and no bulges. And at least one point six millimetres of tread across the middle three quarters.", ["No cuts or bulges", "1.6 mm of tread", "All the way round"], SMTM, "Tyres: 1.6 mm, no cuts"),
  S("t_lights", "Do the lights work?", "Switch on the headlights, with the ignition if you need it. Then walk round the car and look.", ["Switch them on", "Walk round the car"], SMTM, "Lights: switch on, walk round"),
  S("t_abs", "Is there a fault with the ABS?", "A warning light comes on, if there is a fault with the anti lock brakes.", ["Look for the warning light"], SMTM, "ABS fault: warning light"),
  S("t_ind", "Do the indicators work?", "Switch them on, with the ignition if you need it. Then walk round the car and check each one.", ["Switch them on", "Walk round the car"], SMTM, "Indicators: on, walk round")]),
 3: dict(topic="TELL ME 8 TO 14", title="TELL ME MORE!", sub="Car safety questions, part 2", kind="TELL ME", first=8, think=2.2, intro="Seven more tell me questions. Can you answer them all?", steps=[
  S("t_brakelights", "Do the brake lights work?", "Press the brake pedal. Look for the light in a window or a door, or ask someone to help.", ["Press the brake pedal", "Look for a reflection", "Or ask for help"], SMTM, "Brake lights: use a reflection"),
  S("t_steer", "Is the power steering working?", "Press gently on the steering wheel as you start the engine. It should move a little.", ["Gentle pressure", "Start the engine", "It moves a little"], SMTM, "Power steering: it moves a little"),
  S("t_fog", "How do you use rear fog lights?", "Turn on the headlights, then the fog light switch. Check the warning light. Use it only when it is hard to see.", ["Headlights on first", "Check the warning light", "Only if hard to see"], SMTM, "Fog light: only if hard to see"),
  S("t_beam", "Is the main beam on?", "Use the light switch, with the ignition on. Then look for the main beam light on the dashboard.", ["Use the light switch", "Look for the blue light"], SMTM, "Main beam: blue light"),
  S("t_oil", "Is there enough oil?", "Open the bonnet and find the dipstick. The oil should be between the minimum and maximum marks.", ["Open the bonnet", "Find the dipstick", "Between min and max"], SMTM, "Oil: between min and max"),
  S("t_coolant", "Is there enough coolant?", "Open the bonnet and find the coolant tank. Check the high and low marks, and top it up if it is low.", ["Open the bonnet", "Check high and low marks", "Top up if it is low"], SMTM, "Coolant: high and low marks"),
  S("t_fluid", "Is the brake fluid safe?", "Open the bonnet and find the brake fluid tank. Check the level against the high and low marks.", ["Open the bonnet", "Find the brake fluid tank", "Check the marks"], SMTM, "Brake fluid: check the marks")]),
 4: dict(topic="SHOW ME QUESTIONS", title="SHOW ME!", sub="All 7 questions, while driving", kind="SHOW ME", intro="Show me questions. You do one of these while you drive, when it is safe.", steps=[
  S("s_rear", "Wash the rear windscreen", "Wash and clean the rear windscreen. Use the rear washer and the rear wiper.", ["Rear washer", "Rear wiper"], SMTM, "Rear windscreen: wash and wipe"),
  S("s_front", "Wash the front windscreen", "Wash and clean the front windscreen. In many cars, you pull the wiper stalk towards you.", ["Washer and wipers", "Often: pull the stalk"], SMTM, "Front windscreen: wash and wipe"),
  S("s_lights", "Switch on dipped headlights", "Switch on your dipped headlights. Know where the switch is, without looking down for long.", ["Know the switch", "Eyes back on the road"], SMTM, "Dipped headlights: on"),
  S("s_rdemist", "Set the rear demister", "Set the rear demister. Look for the rectangle with three wavy lines.", ["Rectangle, wavy lines"], SMTM, "Rear demister: rectangle"),
  S("s_horn", "Sound the horn", "Sound the horn. One short press in the middle of the wheel is enough.", ["One short press"], SMTM, "Horn: one short press"),
  S("s_fdemist", "Demist the front windscreen", "Demist the front windscreen. Look for the curved window with three wavy lines.", ["Curved window, wavy lines"], SMTM, "Front demister: curved window"),
  S("s_window", "Open and close the side window", "Open and close the side window. And if it is not safe yet, wait. Safe driving comes first.", ["Use the window switch", "Wait until it is safe"], SMTM, "Side window: open and close")]),
 5: dict(topic="MOVING OFF AND STOPPING", title="MOVE OFF SAFELY", sub="And stop in the right place", kind="STEP", intro="Moving off and stopping. You will do this many times in your test.", steps=[
  S("m_ready", "Get ready", "First, check the handbrake is on and the gear is in neutral. Then start the engine.", ["Handbrake on", "Gear in neutral"], DT1, "Handbrake on, neutral, start"),
  S("m_look", "Mirrors and blind spots", "Check all your mirrors. Then look round, to see the blind spots.", ["All the mirrors", "Look round: blind spots"], HC + "159", "Mirrors, then blind spots"),
  S("m_signal", "Signal and look again", "Signal if you need to. Then look round for a final check.", ["Signal if necessary", "One final look"], HC + "159", "Signal, and look again"),
  S("m_angle", "Behind a parked car", "Behind a parked car, you pull out at an angle. So watch for traffic coming towards you too.", ["Pull out at an angle", "Look ahead and behind"], DT1, "Parked car: look both ways"),
  S("m_hill", "The hill start", "On a hill, keep control of the car. It must not roll back.", ["Keep control", "No rolling back"], DT1, "Hill start: no rolling back"),
  S("m_stop", "The normal stop", "To pull over, check your mirrors, signal in good time, and stop close to the kerb.", ["Mirrors, then signal", "Close to the kerb"], RES, "Stop: mirrors, signal, kerb"),
  S("m_where", "Choose a safe place", "And choose a safe place. Never block a driveway, and keep off the pavement.", ["Do not block a driveway", "Keep off the pavement"], RES, "Never block a driveway")]),
 6: dict(topic="PARALLEL PARK", title="PARALLEL PARK", sub="Step by step", kind="STEP", world="one", intro="The parallel park. Here is one simple way to do it.", steps=[
  S("p1", "Stop beside the car", "Stop beside the parked car. Leave about one metre between you.", ["About 1 metre apart"], DT1, "Stop beside it, 1 metre apart"),
  S("p2", "Look all around", "Select reverse, and look all around. Check your mirrors and both blind spots.", ["All mirrors", "Both blind spots"], HC + "202", "Look all around"),
  S("p3", "Turn left", "Reverse slowly. When the backs of the two cars are level, turn the wheel fully left.", ["Backs of the cars level", "Wheel fully LEFT"], DT1, "Backs level: wheel left"),
  S("p4", "Straighten", "When your car is at about forty five degrees, straighten the wheels.", ["About 45 degrees", "Wheels STRAIGHT"], DT1, "45 degrees: straighten"),
  S("p5", "Turn right", "When your front has passed the back of the parked car, turn the wheel fully right.", ["Front is clear", "Wheel fully RIGHT"], DT1, "Front clear: wheel right"),
  S("p6", "Straighten and stop", "When you are parallel with the kerb, straighten the wheels, and stop.", ["Parallel with the kerb", "STOP"], RES, "Parallel: straighten, stop"),
  S("p7", "Check the finish", "You must finish within two car lengths, and not touch the pavement. Keep looking round the whole time.", ["Within 2 car lengths", "Do not touch the kerb", "Keep looking round"], RES, "Within 2 car lengths")]),
 7: dict(topic="REVERSE BAY PARK", title="REVERSE BAY PARK", sub="Step by step", kind="STEP", world="one", intro="Reverse into a parking bay. Here is one simple way to do it.", steps=[
  S("r1", "Drive past the bay", "Drive past the bay you want. Then stop, with your wheels straight.", ["Drive past the bay", "Wheels straight"], DT1, "Drive past, wheels straight"),
  S("r2", "Look all around", "Select reverse, and look all around. Check your mirrors and both blind spots.", ["All mirrors", "Both blind spots"], HC + "202", "Look all around"),
  S("r3", "Turn towards the bay", "Reverse slowly, and turn the wheel fully towards the bay.", ["Go slowly", "Wheel fully LEFT"], DT1, "Slowly, wheel to the bay"),
  S("r4", "Stop for people", "Somebody is walking behind you. Stop, and let them pass.", ["STOP", "Let them pass"], HC + "202", "People behind: stop"),
  S("r5", "Straighten", "Carry on slowly. When your car is in line with the bay, straighten the wheels.", ["In line with the bay", "Wheels STRAIGHT"], DT1, "In line: straighten"),
  S("r6", "Inside the lines", "Reverse until the whole car is inside the lines, and stop.", ["Inside the lines", "STOP"], DT1, "Finish inside the lines"),
  S("r7", "Not straight?", "Not straight? Pull forward and correct it. But try not to need many corrections.", ["Pull forward", "Correct it"], RES, "Not straight? Correct it")]),
 8: dict(topic="FORWARD BAY PARK", title="FORWARD BAY PARK", sub="Drive in, reverse out", kind="STEP", world="one", intro="Drive forward into a bay, and reverse out. Here is how.", steps=[
  S("f1", "Keep wide", "Choose an empty bay, and drive slowly. Keep well away from the parked cars.", ["Drive slowly", "Keep wide"], DT1, "Go slowly, keep wide"),
  S("f2", "Turn into the bay", "When you reach the bay, turn the wheel fully towards it.", ["Wheel fully LEFT"], DT1, "At the bay: turn fully"),
  S("f3", "Straighten and stop", "When the car is in line with the bay, straighten the wheels. Stop inside the lines.", ["Wheels STRAIGHT", "Stop inside the lines"], DT1, "Straighten, inside the lines"),
  S("f4", "Look before you reverse", "Now you reverse out. First look all around, through the rear window and both sides.", ["Rear window", "Both sides"], HC + "202", "Look all around first"),
  S("f5", "Let others go first", "A car is coming. Wait, and let it pass.", ["WAIT", "Let it pass"], HC + "202", "Let others go first"),
  S("f6", "Reverse out", "Reverse out slowly and straight. When your front is almost clear of the cars, turn the wheel.", ["Straight at first", "Turn when it is clear"], DT1, "Reverse out slowly"),
  S("f7", "Drive away", "Stop, select first gear, check all around, and drive away.", ["First gear", "Check, then go"], DT1, "Check again, drive away")]),
 9: dict(topic="PULL UP ON THE RIGHT", title="PULL UP ON THE RIGHT", sub="Then reverse 2 car lengths", kind="STEP", world="one", intro="Pull up on the right, and reverse two car lengths. Here is how.", steps=[
  S("u1", "Mirrors and signal", "Choose a safe, straight piece of road. Check your mirrors, and signal right.", ["Safe, straight road", "Mirrors, signal right"], DT1, "Mirrors, signal right"),
  S("u2", "Wait for a gap", "Let oncoming traffic pass first. Then move across.", ["Oncoming traffic first", "Then move across"], RES, "Oncoming traffic first"),
  S("u3", "Stop by the right kerb", "Stop close to the right hand kerb, but do not touch it.", ["Close to the kerb", "Do not touch it"], RES, "Stop close to the kerb"),
  S("u4", "Look all around", "Select reverse, and look all around. Do not use only the mirrors.", ["Look all around", "Not only the mirrors"], RES, "Not only the mirrors"),
  S("u5", "Reverse 2 car lengths", "Reverse slowly, in a straight line, for about two car lengths. Look mainly through the rear window.", ["About 2 car lengths", "Look through the rear window"], HC + "202", "Reverse 2 car lengths"),
  S("u6", "Check before you go", "Select first gear, signal left, and check all around. Is anything coming, in front or behind?", ["Signal left", "In front and behind"], HC + "159", "Check in front and behind"),
  S("u7", "Rejoin the traffic", "When it is clear, move back to the left side of the road.", ["Only when it is clear"], TEST, "Rejoin when it is clear")]),
 10: dict(topic="EMERGENCY STOP", title="EMERGENCY STOP", sub="Can you stop in time?", kind="STEP", world="one", intro="The emergency stop. Not everyone gets it, but everyone must be ready.", steps=[
  S("e1", "Will you get it?", "The examiner asks for it in about one test in seven.", ["About 1 test in 7"], DT1, "About 1 test in 7"),
  S("e2", "Wait for the signal", "The examiner explains it first. Then drive normally, and wait for the signal.", ["Drive normally", "Wait for the signal"], RES, "Wait for the signal"),
  S("e3", "Brake at once", "Stop! Brake at once, firmly. But try not to lock the wheels.", ["Brake at once", "Do not lock the wheels"], HC + "118", "Brake at once, firmly"),
  S("e4", "Keep it straight", "Keep both hands on the wheel, and keep the car straight.", ["Both hands on the wheel", "Keep straight"], HC + "160", "Both hands, stay straight"),
  S("e5", "Make the car safe", "Once you have stopped, put the handbrake on, and select neutral.", ["Handbrake on", "Neutral"], DT1, "Handbrake on, neutral"),
  S("e6", "Look all around", "Before you move, look all around. You are not at the side of the road, so check both blind spots.", ["Both sides", "Both blind spots"], HC + "159", "Check both blind spots"),
  S("e7", "Drive on", "When it is safe, move off again.", ["Only when it is safe"], HC + "159", "Move off when safe")]),
 11: dict(topic="TOP 10 MISTAKES", title="WHY PEOPLE FAIL", sub="The official top 10 reasons", kind="REASON", intro="These are the top ten reasons people fail the driving test.", steps=[
  S("w1", "Not looking at junctions", "Not looking properly at junctions. Make sure it is safe before you go.", ["Look, and look again"], TOP, "Junctions: look properly"),
  S("w2", "Not using the mirrors", "Not using the mirrors before changing direction.", ["Mirrors before you move"], TOP, "Mirrors: before you turn"),
  S("w3", "Not moving off safely", "Not moving off safely. Check your blind spots.", ["Mirrors and blind spots"], TOP, "Moving off: blind spots"),
  S("w4", "Bad position turning right", "Being in the wrong place to turn right. Keep just left of the centre.", ["Just left of the centre"], TOP, "Turning right: near the centre"),
  S("w5", "Ignoring traffic lights", "Not reacting to traffic lights. Stop at red.", ["Red means stop"], TOP, "Traffic lights: react"),
  S("w6", "Poor steering", "Poor control of the steering. Do not swing wide.", ["Smooth and steady"], TOP, "Steering: smooth"),
  S("w7", "Ignoring road markings", "Not following road markings, like the arrows in your lane.", ["Follow the arrows"], TOP, "Road markings: follow them"),
  S("w8", "Missing traffic signs", "Not reacting to traffic signs, like a new speed limit.", ["See it, and act"], TOP, "Signs: see and act"),
  S("w9", "Too close to the kerb", "Driving too close to the kerb, or to the centre of the road.", ["Keep a steady position"], TOP, "Position: not too close"),
  S("w10", "The wrong speed", "Driving at the wrong speed. Too fast, or much too slow.", ["Not too fast, not too slow"], TOP, "Speed: safe and reasonable")]),
 12: dict(topic="FAULTS AND RESULT", title="PASS OR FAIL?", sub="How the examiner marks you", kind="POINT", intro="How does the examiner decide if you pass or fail?", steps=[
  S("x1", "The driving fault", "There are three kinds of fault. A driving fault is small, and not dangerous.", ["Small, not dangerous"], TEST, "Driving fault: small"),
  S("x2", "How many can you have?", "You can make up to fifteen driving faults, and still pass.", ["Up to 15 is a pass"], TEST, "15 driving faults: still a pass"),
  S("x3", "The same one again?", "But if you keep making the same one, it can become a serious fault.", ["Do not repeat it"], "dt11", "Do not repeat the same one"),
  S("x4", "The serious fault", "A serious fault is something that could be dangerous. Just one, and you fail.", ["Could be dangerous", "1 is a fail"], TEST, "1 serious fault: fail"),
  S("x5", "The dangerous fault", "A dangerous fault means real danger to people or property. Just one, and you fail.", ["Real danger", "1 is a fail"], TEST, "1 dangerous fault: fail"),
  S("x6", "A wrong turn?", "A wrong turn is not a fault. The examiner helps you back to the route.", ["Not a fault", "Stay calm"], TEST, "Wrong turn: not a fault"),
  S("x7", "If you do not pass", "If you do not pass, you can book again. Choose a date at least ten working days away.", ["Book again", "10 working days or more"], TEST, "Try again: 10 working days"),
  S("x8", "If you pass", "If you pass, you get a pass certificate. And you can start driving straight away.", ["Pass certificate", "Drive straight away"], TEST, "Pass: drive straight away")]),
}
OUTRO = "Practise it with your instructor. And follow for the next lesson."
def lines(n):
    e = EP[n]; return [("intro", e["intro"])] + [(f"s{i+1}", s["say"]) for i, s in enumerate(e["steps"])] + [("outro", OUTRO)]
# ---- the long 16:9 video: part 0 opens it, and every lesson ends with its own line instead of OUTRO ----
OPEN = dict(topic="THE WHOLE TEST", title="THE DRIVING TEST", sub="Start to finish, in 12 parts", kind="", intro="The UK practical driving test, explained from start to finish.", steps=[
  S("drive", "In this video", "The safety questions, every manoeuvre, the emergency stop, and the mistakes that make people fail.", [], TEST)])
RECAP = {0: "Twelve short parts. Jump to the one you need, or watch them all.",
 1: "Remember these eight. Now, let's look at the tell me questions.", 2: "Remember these seven. There are seven more.",
 3: "That is all fourteen tell me questions. Next, the show me questions.", 4: "Those are the seven show me questions. Now, let's start driving.",
 5: "Keep these seven in mind. Next, the parallel park.", 6: "Here are the seven steps again. Next, reversing into a parking bay.",
 7: "Take a look at all seven steps. Next, driving forward into a bay.", 8: "That is the forward bay park. Next, pulling up on the right.",
 9: "Here is the full list. Next, the emergency stop.", 10: "Remember these seven steps. Next, the mistakes that make people fail.",
 11: "Check yourself against this list. Last part, how the examiner marks you.", 12: "That is the whole test. Practise each part with your instructor, and good luck on the day."}
PARTS = ["How the test works", "Tell me questions 1 to 7", "Tell me questions 8 to 14", "Show me questions", "Moving off and stopping", "Parallel park", "Reverse bay park", "Forward bay park", "Pull up on the right", "Emergency stop", "Top 10 mistakes", "Faults and result"]
def ep(n): return EP[n] if n else OPEN
def wide_lines(n):
    """[(key, text, wav name)] of part n of the long video"""
    L = lines(n) if n else [("intro", OPEN["intro"]), ("s1", OPEN["steps"][0]["say"]), ("outro", "")]
    return [(k, t, f"{n * 100 + i:02d}") if k != "outro" else (k, RECAP[n], f"{n * 100 + 50}" if n else "50") for i, (k, t) in enumerate(L)]
if __name__ == "__main__":
    json.dump({"title": "UK practical test", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": t, "spoken": t} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
    new = {int(w): t for n in RECAP for k, t, w in wide_lines(n) if k == "outro" or not n}
    json.dump({"title": "UK practical test, long video", "takes": [{"take": "wide", "lines": [{"id": i, "text": t, "spoken": t} for i, t in new.items()]}]}, open("script_wide.json", "w"), indent=1)
    for n, e in EP.items():
        for s in e["steps"]: assert len(s["t"]) <= 32 and len(s["tip"]) <= 34 and all(len(p) <= 30 for p in s["pts"]), s
        L = lines(n); print(n, e["topic"], len(L), "lines, about", round(sum(len(t) / 15.5 + .7 for _, t in L) + e.get("think", 0) * len(e["steps"]) + 2.5), "s")
