"""Safety margins series: every question, answer, spoken line and 3D scenario. `python3 episodes.py` writes script_en.json (all voice lines).
Question: q (on screen), opts, ok (index of the right one), say (spoken answer), do (what the 3D cars show, see scene.js).
do: stop = real stopping distance from the Highway Code chart: mph, think and brake in metres, road dry/wet/ice/fog; gap = two-second gap; cutin = a car pulls into the gap; the other kinds are acted out with v = [seconds after the answer, mph].
tip = the line in the summary at the end."""
import json
EP = {
 1: dict(title="CAN YOU STOP?", sub="Stopping distances quiz", intro="How far does a car travel before it stops? Try these eight questions.", signs=[
  dict(q="Stopping distance at 20 mph?", opts=["6 metres", "12 metres", "20 metres"], ok=1, say="Twelve metres. That is about three car lengths.", do=dict(kind="stop", mph=20, think=6, brake=6)),
  dict(q="Stopping distance at 30 mph?", opts=["23 metres", "14 metres", "9 metres"], ok=0, say="Twenty three metres. You travel nine metres before you even start to brake.", do=dict(kind="stop", mph=30, think=9, brake=14)),
  dict(q="Stopping distance at 50 mph?", opts=["28 metres", "38 metres", "53 metres"], ok=2, say="Fifty three metres. That is more than double the distance at thirty.", do=dict(kind="stop", mph=50, think=15, brake=38)),
  dict(q="Stopping distance at 70 mph?", opts=["55 metres", "96 metres", "73 metres"], ok=1, say="Ninety six metres. Braking alone takes about seventy five metres.", do=dict(kind="stop", mph=70, think=21, brake=75)),
  dict(q="Smallest gap on a fast, dry road?", opts=["Half a second", "One second", "Two seconds"], ok=2, say="At least two seconds. Start counting when the car ahead passes a sign.", do=dict(kind="gap", mph=50)),
  dict(q="A car pulls into your gap. What now?", opts=["Drop back", "Flash your lights", "Overtake it"], ok=0, say="Drop back, until you have a two second gap again.", do=dict(kind="cutin", mph=50)),
  dict(q="Stopping distance on a wet road?", opts=["The same", "At least double", "A little longer"], ok=1, say="At least double. Wet tyres have less grip on the road.", do=dict(kind="stop", mph=30, think=9, brake=37, road="wet", dry=23)),
  dict(q="Stopping distance on ice?", opts=["Twice as long", "Three times longer", "Up to 10 times greater"], ok=2, say="Up to ten times greater. Drive slowly, and brake very gently.", do=dict(kind="stop", mph=30, think=9, brake=221, road="ice", dry=23))]),
 2: dict(title="LOSING CONTROL?", sub="Skids, water, fog and wind", icons=["557", "581", "523.1"], intro="Would you know what to do in a skid? Try these eight questions.", signs=[
  dict(q="What usually causes a skid?", opts=["Old headlights", "Harsh braking or steering", "A full fuel tank"], ok=1, tip="Skids: be smooth", say="Harsh braking, steering or accelerating. Or going too fast for the road.", do=dict(kind="spin", mph=40, v=[[0, 40], [.3, 40], [2.6, 0]])),
  dict(q="The rear slides to the right. Steer...", opts=["Left", "Straight ahead", "Right"], ok=2, tip="Rear slides right: steer right", say="Steer right, the same way as the skid. And come off the brake.", do=dict(kind="skid", mph=30, v=[[0, 30], [3, 24]])),
  dict(q="Emergency stop with ABS brakes?", opts=["Pump the pedal", "Press firmly and hold", "Pull the handbrake"], ok=1, tip="ABS: press firmly and hold", say="Press firmly, and hold it down. You can still steer, but may not stop any sooner.", do=dict(kind="abs", mph=40, v=[[0, 40], [.3, 40], [2.9, 0]])),
  dict(q="You drove through deep water. Next?", opts=["Test your brakes", "Speed up", "Switch off the engine"], ok=0, tip="After deep water: test brakes", say="Test your brakes gently. Light pressure at low speed helps to dry them.", do=dict(kind="water", mph=20, v=[[0, 20], [3, 11], [5, 11]])),
  dict(q="Heavy rain. The steering feels light.", opts=["Brake hard", "Steer more", "Ease off the accelerator"], ok=2, tip="Light steering: ease off", say="Ease off the accelerator. Water is stopping your tyres from gripping the road.", do=dict(kind="aqua", mph=60, road="wet", v=[[0, 60], [4.5, 38]])),
  dict(q="Why is coasting downhill risky?", opts=["Less control of the car", "It uses more fuel", "The lights go off"], ok=0, tip="Coasting: less control", say="You have less control. There is no engine braking, so the car speeds up.", do=dict(kind="coast", mph=30, v=[[0, 30], [4.5, 45]])),
  dict(q="In fog, when must headlights be on?", opts=["Only at night", "If you can't see past 100 m", "Only on motorways"], ok=1, tip="Can't see 100 m: headlights on", say="When you cannot see for more than one hundred metres. Fog lights must go off when it clears.", do=dict(kind="fog", mph=30, road="fog", v=[[0, 30], [4, 26]])),
  dict(q="Which is affected most by strong wind?", opts=["Small cars", "High-sided vehicles", "Buses at a stop"], ok=1, tip="Strong wind: watch tall vehicles", say="High sided vehicles. But strong gusts can blow cars and cyclists off course too.", do=dict(kind="wind", mph=50, v=[[0, 50], [5, 46]]))]),
}
OUTRO = {1: "How many did you get out of eight? Save this chart for your theory test.", 2: "How many did you get out of eight? Follow for more theory test questions."}
def lines(n):
    e = EP[n]; return [("intro", e["intro"])] + [(f"s{i+1}", s["say"]) for i, s in enumerate(e["signs"])] + [("outro", OUTRO[n])]
if __name__ == "__main__":
    for e in EP.values(): assert len(e["signs"]) == 8 and all(len(s["opts"]) == 3 for s in e["signs"])
    json.dump({"title": "UK safety margins", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": t, "spoken": t} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
