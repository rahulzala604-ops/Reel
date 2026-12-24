"""Safety margins series: every question, answer, spoken line and 3D scenario. `python3 episodes.py` writes script_en.json (all voice lines).
Question: q (on screen), opts, ok (index of the right one), say (spoken answer), do (what the 3D cars show, see scene.js).
do: stop = real stopping distance from the Highway Code chart: mph, think and brake in metres, road dry/wet/ice; gap = two-second gap; cutin = a car pulls into the gap."""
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
}
OUTRO = {1: "How many did you get out of eight? Save this chart for your theory test."}
def lines(n):
    e = EP[n]; return [("intro", e["intro"])] + [(f"s{i+1}", s["say"]) for i, s in enumerate(e["signs"])] + [("outro", OUTRO[n])]
if __name__ == "__main__":
    for e in EP.values(): assert len(e["signs"]) == 8 and all(len(s["opts"]) == 3 for s in e["signs"])
    json.dump({"title": "UK safety margins", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": t, "spoken": t} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
