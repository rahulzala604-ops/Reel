import cairo, json, random
G=json.load(open('build/geo.json'))
def draw(w,h,x0,x1,y0,y1,sea,land,hi,line,lw,out,grid=None,only=None):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h);c=cairo.Context(s);c.set_source_rgb(*sea);c.paint();X=lambda a:(a-x0)/(x1-x0)*w;Y=lambda b:(y1-b)/(y1-y0)*h
    if grid:
        c.set_source_rgba(*grid[0]);c.set_line_width(grid[2])
        i=int(x0/grid[1])*grid[1]-grid[1]
        while i<=x1: c.move_to(X(i),0);c.line_to(X(i),h);c.stroke();i+=grid[1]
        i=int(y0/grid[1])*grid[1]-grid[1]
        while i<=y1: c.move_to(0,Y(i));c.line_to(w,Y(i));c.stroke();i+=grid[1]
    for f in G:
        for p in f['g']:
            if max(a for a,_ in p[0])<x0-1 or min(a for a,_ in p[0])>x1+1: continue
            for r in p:
                for k,(a,b) in enumerate(r): (c.line_to if k else c.move_to)(X(a),Y(b))
                c.close_path()
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.set_source_rgb(*(hi if f['n']=='Brazil' else land));c.fill_preserve();c.set_source_rgba(*line);c.set_line_width(lw);c.set_line_join(1);c.stroke()
    s.write_to_png(out)
draw(4096,2048,-180,180,-90,90,(.012,.03,.05),(.07,.11,.13),(.12,.21,.20),(.35,.55,.6,.8),1.2,'images/earth.png',((.2,.4,.5,.25),15,1))
draw(4096,4096,-62,-38,-12,12,(.012,.03,.05),(.07,.11,.13),(.12,.21,.20),(.45,.75,.8,.9),2.5,'images/amazon.png',((.2,.4,.5,.18),2,1.5))
draw(2400,1600,-49.6,-46.6,-1.9,.1,(.66,.66,.55),(.80,.72,.54),(.83,.76,.58),(.25,.17,.10,1),3,'images/estuary.png',((.3,.2,.1,.3),.5,1.5))
