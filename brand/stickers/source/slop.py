"""Director Slop, drawn from parts: shapes, faces, arms."""
import math
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity as A
K='#ff4fa3';KD='#c2186b';KL='#ff8cc6';I='#0d0a12';SU='#2b2040';SL='#40305c';W='#ffffff'
def bez(p,n=40):
    o=[]
    for i in range(0,len(p)-1,3):
        a,b,c,d=p[i:i+4]
        for k in range(n+1):
            t=k/n;u=1-t
            o.append(tuple(u**3*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t**3*d[j] for j in(0,1)))
    return o
def blob(p): return Polygon(bez(p)).buffer(0)
def limb(pts,rs,n=50):
    L=LineString(bez(pts));o=[]
    for k in range(n+1):
        t=k/n;x=t*(len(rs)-1);i=min(int(x),len(rs)-2);r=rs[i]+(rs[i+1]-rs[i])*(x-i)
        o.append(L.interpolate(t,normalized=True).buffer(max(r,.5),16))
    return unary_union([o[i].union(o[i+1]).convex_hull for i in range(n)])
def drip(x,y0,y1,w,b): return limb([(x,y0),(x,y0+(y1-y0)*.4),(x,y0+(y1-y0)*.7),(x,y1)],[w/2,w/2*.9,w/2*.85,b])
def goo(s,r=16): return s.buffer(r,16).buffer(-r,16)
def ell(x,y,a,b): return A.scale(Point(x,y).buffer(1,40),a,b,origin=(x,y))
def bar(x,y,w,h): return LineString([(x+h/2,y),(x+w-h/2,y)]).buffer(h/2,16)
def mir(g): return A.scale(g,-1,1,origin=(500,0))
def d(p):
    s=''
    for q in (p.geoms if hasattr(p,'geoms') else [p]):
        if q.geom_type!='Polygon': continue
        for r in [q.exterior,*q.interiors]:
            s+='M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in list(r.simplify(.15).coords)[:-1])+'Z'
    return s
def P(s,f,o=0,ex=''):
    r=f'<path d="{d(s.buffer(o,16))}" fill="{I}"/>' if o else ''
    return r+f'<path d="{d(s)}" fill="{f}" fill-rule="evenodd" {ex}/>'
def St(p,w,c=W): return '<path d="M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in bez(p))+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def G(body,tr): return f'<g transform="{tr}">{body}</g>'
def flip(body): return G(body,'translate(1000 0) scale(-1 1)')
def gear(cx,cy,R,n,inner):
    p=[Point(cx,cy).buffer(R*.92,60)]
    for i in range(n):
        c=math.pi/2+math.pi/n+2*math.pi*i/n;h=math.pi/n
        q=lambda r,a:(cx+r*math.cos(c+a),cy+r*math.sin(c+a))
        p.append(Polygon([q(R*.89,-h*.62),q(R,-h*.41),q(R,h*.41),q(R*.89,h*.62)]))
    return unary_union(p).difference(Point(cx,cy).buffer(inner,60))
def heart(x,y,s): return A.translate(A.scale(blob([(0,40),(-70,-5),(-50,-60),(-22,-52),(-8,-48),(0,-38),(0,-28),(0,-38),(8,-48),(22,-52),(50,-60),(70,-5),(0,40)]),s,s,origin=(0,0)),x,y)

HEAD=goo(unary_union([blob([(560,62),(540,120),(600,160),(655,215),(740,290),(760,420),(690,510),(640,566),(560,572),(500,572),(440,572),(360,566),(310,510),(240,420),(262,300),(340,215),(400,150),(470,140),(560,62)]),
    drip(372,500,612,46,27),drip(632,500,596,42,24),drip(440,530,596,36,20)]),18)
def shell(c=K,cd=KD):
    return P(HEAD,c,11)+P(HEAD.difference(A.translate(HEAD,-34,-16)).buffer(-3).buffer(3),cd,0,'opacity=".55"')+St([(318,330),(328,278),(352,248),(386,224)],15)+St([(414,206),(416,205),(417,204),(418,203)],15)
def brow(f,dy=0,rot=0): return P(f(A.translate(A.rotate(Polygon([(322,262),(345,256),(486,322),(488,352),(470,352),(330,296)]).buffer(4),rot,origin=(405,300)),0,dy)),I)
def eye(kind,m,px=0,py=0):
    f=(lambda g:g) if m==1 else mir
    e=ell(412,345,62,50);pup=lambda a=9,b=27,x=434,y=362:A.translate(f(ell(x,y,a,b)),px,py)
    if kind=='angry':
        e=f(e.difference(Polygon([(320,240),(520,240),(520,366),(478,352),(330,302)])))
        return P(e,W,8)+P(pup().intersection(e),I)+brow(f)
    if kind=='rage':
        e=f(e.difference(Polygon([(320,230),(540,230),(540,392),(478,368),(330,300)])))
        return P(e,W,8)+P(pup(6,17,430,372).intersection(e),I)+brow(f,8,8)
    if kind=='half':
        e=f(e.intersection(box(300,345,520,420)))
        return P(e,W,8)+P(pup(10,24,418,362).intersection(e),I)+P(f(bar(344,338,136,18)),I)+brow(f,-26,-22)
    if kind=='wide':
        e=f(ell(408,338,64,70))
        return P(e,W,8)+P(pup(8,13,414,342).intersection(e),I)+brow(f,-78,-44)
    if kind=='happy':
        p=[(350,372),(372,312),(446,312),(470,372)]
        if m!=1: p=[(1000-x,y) for x,y in p]
        return St(p,19,I)+brow(f,-18)
    if kind=='heart': return P(f(heart(405,358,1.18)),W,9)+brow(f,-52,-30)
    if kind=='spiral':
        c=(408,345) if m==1 else (592,345);pts=[(c[0]+r*math.cos(a*m),c[1]+r*math.sin(a*m)) for r,a in ((4+i*.58,i*.2) for i in range(86))]
        return P(ell(*c,62,62),W,8)+'<path d="M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="none" stroke="{I}" stroke-width="10" stroke-linecap="round"/>'
def tooth(x,w,y0,y1): return Polygon([(x-w/2,y0),(x+w/2,y0),(x,y1)]).buffer(2)
def mouth(k):
    if k=='grin':
        g=blob([(338,416),(420,452),(580,452),(668,408),(655,492),(560,515),(500,515),(430,515),(352,492),(338,416)])
        T=unary_union([tooth(x,w,400,y) for x,w,y in [(372,34,452),(410,42,500),(450,38,472),(488,38,474),(526,38,474),(564,38,470),(604,42,498),(640,32,448)]]+[Polygon([(x-15,520),(x+15,520),(x,496)]) for x in(432,470,508,546,582)])
        return P(g,I,3)+P(T.intersection(g.buffer(-5)),W)+St([(322,402),(328,414),(336,420),(348,420)],9,I)+St([(684,394),(678,406),(670,412),(658,412)],9,I)
    if k=='laugh':
        g=blob([(322,402),(420,426),(580,426),(678,402),(680,520),(600,566),(500,566),(400,566),(320,520),(322,402)])
        T=unary_union([tooth(x,46,396,y) for x,y in [(366,446),(410,482),(456,458),(500,462),(544,458),(590,482),(634,446)]])
        return P(g,I,4)+P(ell(500,566,92,48).intersection(g.buffer(-6)),KD)+P(T.intersection(g.buffer(-5)),W)
    if k=='grit':
        g=blob([(352,500),(350,420),(420,418),(500,418),(580,418),(650,420),(648,500),(600,478),(400,478),(352,500)]).buffer(8)
        z='M350 462 '+' '.join(f'L{x} {y}' for x,y in zip(range(372,660,22),[448,474]*7))
        return P(g,W,10)+f'<path d="{z}" fill="none" stroke="{I}" stroke-width="9" stroke-linejoin="round"/>'
    if k=='strain':
        g=blob([(344,420),(420,436),(580,436),(656,420),(650,500),(580,506),(500,506),(420,506),(350,500),(344,420)])
        return P(g,W,10)+''.join(St([(x,436),(x,450),(x,480),(x,500)],7,I) for x in range(392,640,36))+St([(352,466),(420,476),(580,476),(648,466)],7,I)
    if k=='flat': return St([(410,474),(450,466),(540,466),(592,478)],15,I)+P(tooth(446,26,474,502),W,5)
    if k=='smirk': return St([(392,462),(470,500),(570,492),(636,424)],15,I)+St([(620,414),(632,418),(644,424),(650,434)],12,I)+P(tooth(566,28,488,520),W,5)
    if k=='o': return P(ell(500,486,44,54),I,3)+P(unary_union([tooth(478,26,430,462),tooth(522,26,430,462)]).intersection(ell(500,486,40,50)),W)
    if k=='wobble': return St([(386,474),(430,440),(450,510),(500,474),(540,440),(570,510),(618,468)],15,I)
def face(e='angry',m='grin',px=0,py=0,c=K,cd=KD,e2=None):
    return shell(c,cd)+mouth(m)+eye(e,1,px,py)+eye(e2 or e,-1,px,py)

def torso():
    b=blob([(390,540),(300,560),(205,575),(185,660),(170,760),(255,900),(272,1105),(400,1135),(600,1135),(728,1105),(745,900),(830,760),(815,660),(795,575),(700,560),(610,540),(540,545),(460,545),(390,540)])
    s=P(b,SU,11)+P(Polygon([(408,540),(592,540),(505,830),(495,830)]),W,6)
    s+=P(Polygon([(474,560),(526,560),(516,600),(532,770),(500,815),(468,770),(484,600)]).buffer(3),KD,5)+P(Polygon([(472,556),(528,556),(514,602),(486,602)]).buffer(3),K,5)
    for f in(lambda g:g,mir):
        s+=P(f(Polygon([(402,530),(352,556),(300,650),(352,672),(332,702),(494,868),(500,850),(428,660)]).buffer(3)),SL,7)
        s+=P(f(Polygon([(402,522),(380,548),(432,628),(484,570)]).buffer(3)),W,6)
    return s+P(Point(500,920).buffer(13),K,4)+P(gear(655,690,34,8,12),K)
def hand(cx,cy,rot,sc=1,fl=1):
    fs=[ell(0,0,58,62)]
    for a,l,r in [(-98,112,17),(-58,140,18),(-30,158,19),(-4,164,19),(22,156,19),(48,136,18)]:
        q=math.radians(a-72);c=lambda t:(math.cos(q)*t,math.sin(q)*t)
        fs.append(limb([c(20),c(l*.5),c(l*.75),c(l)],[24,r,r,r+3],24))
    return A.translate(A.rotate(A.scale(goo(unary_union(fs),9),sc*fl,sc,origin=(0,0)),rot,origin=(0,0)),cx,cy)
# all arms are drawn on the viewer's right; flip() gives the other one
def arm_up():
    sl=limb([(760,640),(880,720),(960,640),(905,500)],[74,66,56,50]);cuff=limb([(908,508),(906,500),(903,492),(900,482)],[46]*4)
    return P(goo(hand(893,390,0,.98,-1).union(limb([(900,490),(898,470),(896,450),(893,400)],[34,34,36,40])),10),K,11)+St([(868,392),(870,372),(878,362),(890,356)],8)+P(cuff,W,9)+P(sl.difference(cuff.buffer(9)),SU,11)
def arm_hip(): return P(mir(limb([(240,640),(120,740),(110,850),(262,890)],[74,64,56,48])),SU,11)
def arm_shrug():
    sl=limb([(770,640),(850,800),(930,810),(985,720)],[74,66,56,50]);cuff=limb([(980,728),(988,716),(994,706),(1000,696)],[46]*4)
    return P(hand(1030,618,38,.98,-1),K,11)+P(cuff,W,9)+P(sl.difference(cuff.buffer(9)),SU,11)
def fist(cx,cy,thumb=0):
    """side fist, five curled fingers; thumb: 1 up, -1 down, 0 wrapped"""
    s=''
    if thumb: s+=P(limb([(cx+10,cy-20*thumb),(cx+4,cy-90*thumb),(cx-4,cy-130*thumb),(cx-18,cy-172*thumb)],[40,33,30,33]),K,11)
    s+=P(ell(cx+6,cy,84,88),K,11)
    for i in range(5): s+=P(bar(cx-88+abs(i-2)*6,cy-62+i*31,104,31),K,6)
    if not thumb: s+=P(limb([(cx+50,cy-60),(cx,cy-96),(cx-50,cy-84),(cx-64,cy-40)],[28,26,24,24]),K,8)
    return s+St([(cx+44,cy-44),(cx+62,cy-28),(cx+66,cy-8),(cx+62,cy+10)],8)
def arm_fist(thumb=0):
    sl=limb([(760,640),(890,770),(975,720),(915,560)],[74,66,56,52]);cuff=limb([(918,572),(916,560),(914,550),(912,538)],[48]*4)
    return P(cuff,W,9)+P(sl.difference(cuff.buffer(9)),SU,11)+fist(905,440,thumb)
def arm_cheek():
    sl=limb([(770,660),(930,800),(960,660),(800,610)],[74,62,54,46]);return P(sl,SU,11)+P(limb([(806,606),(798,600),(790,594),(782,588)],[46]*4),W,9)+P(hand(735,520,-18,.86,-1),K,10)
def arm_point():
    s=P(limb([(760,640),(880,740),(860,860),(760,850)],[74,72,78,88]),SU,11)+P(ell(742,846,84,92),W,9)
    back=Polygon([(640,770),(790,750),(810,930),(650,950)]).buffer(34,16);s+=P(back,K,11)
    for y,x,w in [(968,636,150),(928,622,172),(886,614,184),(842,612,188)]: s+=P(bar(x,y+23,w,50),K,7)
    s+=P(limb([(800,905),(740,925),(680,895),(640,868)],[34,31,28,25]),K,9)
    return s+P(Point(690,782).buffer(76,40),K,11)+P(Point(685,777).buffer(57,40),KL)+St([(648,774),(650,750),(668,738),(686,737)],9)
