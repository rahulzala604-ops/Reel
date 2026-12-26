"""Collects the on-screen hits (tags, stamps, photos, ...) so sound effects land exactly on them -> build/events.json"""
import json, cairo
import kd, scenes, sets
from plan import SC
ev = {}; KIND = dict(tag='pop', stamp='thud', photo='slide', paper='slide', typed='type', bigyear='boom', scrawl='pen')
def wrap(n, k):
    o = getattr(kd, n)
    def f(c, T, t0, *a, **q):
        if T >= t0 and T-t0 < .6 and t0 > .3: ev.setdefault((k, round(t0, 1)), t0)
        return o(c, T, t0, *a, **q)
    setattr(scenes, n, f); setattr(sets, n, f)
for n, k in KIND.items(): wrap(n, k)
op = kd.pop
def pop(T, t0, d=.38):
    if 0 < T-t0 < .6 and t0 > .3: ev.setdefault(('pop', round(t0, 1)), t0)
    return op(T, t0, d)
scenes.pop = sets.pop = pop
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 320, 180)
for n, a, b in SC:
    for f in range(a, b, 9): c = cairo.Context(s); c.scale(.25, .25); getattr(scenes, n)(c, f/30, (f-a)/30, (f-a)/(b-a))
E_ = sorted([t, k] for (k, _), t in ev.items()); json.dump(E_, open(kd.P+'/build/events.json', 'w'))
from collections import Counter; print(len(E_), Counter(k for _, k in E_))
