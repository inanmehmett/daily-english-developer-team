import cairocffi as cairo, math, random
S=1024
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); c=cairo.Context(surf)
def rgb(h,a=1):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))+(a,)
cx=S/2
# saucer shadow
c.save(); c.translate(cx,800); c.scale(1,0.22); c.arc(0,0,330,0,2*math.pi); c.restore()
c.set_source_rgba(*rgb('#E9A27A',0.35)); c.fill()
# saucer
c.save(); c.translate(cx,770); c.scale(1,0.24); c.arc(0,0,300,0,2*math.pi); c.restore()
c.set_source_rgba(*rgb('#2E6E6A')); c.fill()
c.save(); c.translate(cx,760); c.scale(1,0.2); c.arc(0,0,200,0,2*math.pi); c.restore()
c.set_source_rgba(*rgb('#3F8580')); c.fill()
# tulip glass profile (right half), x offsets from center, y
prof=[(150,170),(122,300),(92,430),(118,560),(142,660),(118,750)]
def glass_path(scale=1.0, inset=0):
    pts=[(cx+(x-inset)*scale,y) for x,y in prof]
    c.move_to(*pts[0])
    P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    c.line_to(cx-(prof[-1][0]-inset)*scale,prof[-1][1])
    Q=[(2*cx-x,y) for x,y in pts][::-1]
    P=[Q[0]]+Q+[Q[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    c.close_path()
# tea fill (clip glass, from y=260)
c.save(); glass_path(inset=10); c.clip()
g=cairo.LinearGradient(cx-150,0,cx+150,0)
g.add_color_stop_rgba(0,*rgb('#9C3A16')); g.add_color_stop_rgba(0.45,*rgb('#C9541F')); g.add_color_stop_rgba(1,*rgb('#8A3012'))
c.rectangle(0,262,S,S); c.set_source(g); c.fill()

c.restore()
# glass body tint + outline
glass_path(); c.set_source_rgba(*rgb('#DDEBE6',0.25)); c.fill_preserve()
c.set_line_width(9); c.set_source_rgba(*rgb('#5E8C86',0.85)); c.stroke()
# rim
c.save(); c.translate(cx,170); c.scale(1,0.12); c.arc(0,0,150,0,2*math.pi); c.restore()
c.set_line_width(8); c.set_source_rgba(*rgb('#5E8C86',0.9)); c.stroke()
# highlight
c.move_to(cx+100,220); c.curve_to(cx+85,300,cx+62,380,cx+58,420); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1,1,1,0.55); c.stroke()
# steam
for dx,a in ((-30,0.55),(35,0.4)):
    c.move_to(cx+dx,140); c.curve_to(cx+dx-50,90,cx+dx+50,60,cx+dx,10)
    c.set_line_width(16); c.set_source_rgba(1,1,1,a); c.stroke()
# spoon
c.move_to(cx+160,770); c.line_to(cx+290,720); c.set_line_width(10); c.set_source_rgba(*rgb('#C9A05A')); c.stroke()
surf.write_to_png('cay_vektor.png')
# preview on cream + small sizes
from PIL import Image, ImageFilter
im=Image.open('cay_vektor.png'); im=im.filter(ImageFilter.GaussianBlur(1.2))
bg=Image.new('RGBA',(S,S),'#F6EEDF'); bg.alpha_composite(im); bg.convert('RGB').save('cay_prev.png')
