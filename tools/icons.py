import cairocffi as c, os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','helmet-oath','Content','sprites','helmetoath','')
P={'basic':((.45,.47,.52),(.68,.71,.76),None),'advanced':((.55,.60,.68),(.85,.89,.94),(.75,.16,.14)),'expert':((.72,.50,.12),(.97,.80,.33),(.80,.16,.14))}
def draw(w,h,l):
    d,m,pl=P[l]; s=c.ImageSurface(c.FORMAT_RGB24,w,h); x=c.Context(s)
    x.set_source_rgb(.10,.15,.32); x.paint()
    k=min(w,h); x.translate(w/2,h/2+k*.02); x.scale(k/100,k/100)
    x.set_source_rgb(.20,.30,.55); x.arc(0,-4,46,0,7); x.fill()
    if l!='basic':
        for sx in(1,-1):
            x.save(); x.scale(sx,1); x.set_source_rgb(.96,.97,1)
            x.move_to(22,18); x.curve_to(30,-8,38,-26,47,-32); x.curve_to(48,-18,46,-8,43,-4); x.curve_to(45,4,40,10,37,12); x.curve_to(36,20,28,24,22,24); x.close_path(); x.fill(); x.restore()
    if pl:
        x.set_source_rgb(*pl); x.set_line_width(11); x.set_line_cap(c.LINE_CAP_ROUND); x.move_to(-20,-16); x.curve_to(-14,-38,14,-38,20,-16); x.stroke()
    x.set_source_rgb(*m); x.move_to(-25,36); x.line_to(-25,2); x.curve_to(-25,-34,25,-34,25,2); x.line_to(25,36); x.line_to(0,44); x.close_path(); x.fill()
    x.set_source_rgb(*d); x.move_to(0,-25); x.curve_to(18,-25,25,-14,25,2); x.line_to(25,36); x.line_to(0,44); x.close_path(); x.fill()
    x.set_source_rgb(.06,.07,.12); x.rectangle(-20,2,40,8); x.fill(); x.rectangle(-3,2,6,32); x.fill()
    x.save(); x.translate(0,-38); x.scale(1,.3); x.set_source_rgb(1,.86,.35); x.arc(0,0,21,0,7); x.restore(); x.set_source_rgb(1,.86,.35); x.set_line_width(5); x.stroke()
    x.identity_matrix(); x.set_line_width(2); x.set_source_rgb(.72,.56,.24); x.rectangle(1,1,w-2,h-2); x.stroke()
    return s
S={'32':(32,32),'44':(44,44),'82':(82,93),'58':(58,64)}
sh=c.ImageSurface(c.FORMAT_RGB24,720,340); X=c.Context(sh); X.set_source_rgb(.3,.3,.3); X.paint()
for i,l in enumerate(P):
    for n,(w,h) in S.items(): draw(w,h,l).write_to_png(O+l+n+'.png')
    X.set_source_surface(draw(200,227,l),20+i*235,10); X.paint(); X.set_source_surface(draw(44,44,l),20+i*235,260); X.paint(); X.set_source_surface(draw(32,32,l),80+i*235,260); X.paint()
sh.write_to_png('icon-preview.png')
