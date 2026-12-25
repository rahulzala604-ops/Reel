"""All text of the video-clip question demos. python3 episodes.py -> script_en.json (voice lines). Questions and clips are our own, not DVSA material."""
import json, re
EP = {1: dict(topic="VIDEO CLIP QUESTIONS", title="VIDEO CLIP", sub="1 clip · 3 questions", col="#1f6fd1",
    intro="In the theory test, three questions are about one short video. Can you get all three?",
    watch="Watch the road, the signs and the people. In the real test, the video is silent.",
    qs=[dict(q="Why did the driver wait before passing the cyclist?", opts=["The cyclist was signalling right", "Cars were coming the other way", "The cyclist was in a cycle lane", "Overtaking is banned at 30 mph"], ok=1, rule="Highway Code rule 163",
             ask="Question one. Why did the driver wait before passing the cyclist?",
             say="Cars were coming the other way. Up to thirty miles an hour, leave a cyclist at least one and a half metres. So wait until there is room."),
        dict(q="The person was still on the pavement. Why did the driver stop?", opts=["You must always stop at a zebra", "The person had a green light", "To let the cyclist catch up", "To give way to someone waiting"], ok=3, rule="Highway Code rule 195",
             ask="Question two. The person was still on the pavement. Why did the driver stop?",
             say="To give way to someone waiting. You should give way to people waiting to cross. And once they step onto the crossing, you must."),
        dict(q="You want to go to Hillford. Which lane should you use?", opts=["The right-hand lane", "The left-hand lane", "The middle lane", "Either lane"], ok=0, rule="Highway Code rule 186",
             ask="Question three. You want to go to Hillford. Which lane should you use at the roundabout?",
             say="The right-hand lane. The sign shows Hillford to the right. Signal right as you approach, then signal left after the exit before yours.")],
    outro="In the real test, you can watch the video as many times as you like. So look twice, then answer.")}
TOK = re.compile(r"\{([^|{}]*)\|([^{}]*)\}")
shown, spoken = lambda s: TOK.sub(lambda m: m[1], s), lambda s: TOK.sub(lambda m: m[2], s)
def lines(n):
    e = EP[n]; return [("intro", e["intro"]), ("watch", e["watch"])] + [x for i, q in enumerate(e["qs"], 1) for x in ((f"q{i}", q["ask"]), (f"a{i}", q["say"]))] + [("outro", e["outro"])]
if __name__ == "__main__": json.dump({"title": "UK video clip questions", "takes": [{"take": f"E{n}", "lines": [{"id": n * 100 + i, "key": f"{n}:{k}", "text": shown(t), "spoken": spoken(t)} for i, (k, t) in enumerate(lines(n))]} for n in EP]}, open("script_en.json", "w"), indent=1)
