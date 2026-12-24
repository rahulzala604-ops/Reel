import sys; from kit import *; import kit
w = sys.argv[1]; sc, cam = reset(400, 520, 8)
sky((.12, .07, .16), (.07, .05, .14), (.02, .02, .06), (.1, .06, .12), (.02, .02, .04))
if w == 'demon':
    d = Simhika(); d.open(.6); light('AREA', (3, -5, 5), (0, 0, 0), (.6, .8, 1), 500, 3); light('AREA', (-3, 4, 4), (0, 0, 0), (.1, 1, .8), 700, 3); look(cam, (1.6, -7, .4), (0, 0, 0), 45)
elif w == 'claw':
    load('claw', mat('c', vcol=True, rough=.35, coat=.5, bump=.6, bscale=8, rim=(.05, .5, .42), rs=.5)); light('AREA', (3, -5, 5), (0, 0, 0), (.6, .8, 1), 500, 3); look(cam, (2, -6, 1.5), (0, 0, 0), 40)
else:
    h = Hanuman('stand' if w == 'face' else w, .8, gada=None if w == 'namaste' else ('L' if w == 'fly' else 'R')); h.expr(.25)
    if w == 'stand': h.gada.rotation_euler = (.15, -.35, 0)
    if w == 'fly': h.gada.rotation_euler = (1.9, 0, .2)
    light('AREA', (1.5, -3, 2.5), (0, 0, .8), (1, .85, .7), 70, 1.5); light('AREA', (-2, 2, 2), (0, 0, .5), (1, .45, .1), 160, 1.5); light('AREA', (2, 2, .5), (0, 0, .5), (.3, .3, 1), 80, 1.5)
    look(cam, *(((.25, -1.7, 1.02), (0, 0, 1.0), 70) if w == 'face' else ((1.6, -4.6, .6), (0, 0, .15), 55)))
sc.render.filepath = f'{HERE}/../build/pv_{w}.png'; bpy.ops.render.render(write_still=True)
