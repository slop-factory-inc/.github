"""Renders the Telegram stickers: python build.py <path to Chrome or Edge>"""
import pathlib,subprocess,sys,tempfile
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt
from slop import *
src=pathlib.Path(__file__).resolve().parent;here=src.parent
chrome,work=sys.argv[1],pathlib.Path(tempfile.mkdtemp(prefix='slop-'))
FONT=(src/'archivo-black.woff2').as_uri()
clip=lambda b,y:f'<g clip-path="url(#c{y})">{b}</g>'
body=lambda y=960:clip(torso(),y)
def hearts(): return P(heart(150,190,1.1),K,10)+P(heart(868,150,1.5),K,10)+P(heart(905,330,.75),KD,9)
def steam():
    p=goo(unary_union([ell(110,230,62,50),ell(60,180,44,38),ell(150,170,48,42)]),12);return P(p,W,10)+flip(P(p,W,10))
def crate():
    b=box(300,640,700,900);top=goo(unary_union([box(292,612,708,668)]+[drip(x,650,y,w,w*.62) for x,y,w in[(330,742,38),(410,712,30),(590,770,40),(664,716,32)]]),12)
    s=P(b,SL,11)+P(box(300,760,700,776),I)+P(gear(500,790,76,12,34),K,8)+P(top,K,10)
    grip=''.join(P(bar(262,690+i*33,92,33),K,7) for i in range(5))
    sl=P(limb([(240,640),(120,720),(130,820),(262,780)],[74,62,56,50]),SU,11)+P(ell(268,764,44,80),W,9)
    return s+sl+grip+flip(sl+grip)
def melted():
    pud=goo(unary_union([ell(500,800,500,92),ell(160,836,170,52),ell(850,836,180,56)]),30)
    h=G(shell()+mouth('wobble')+eye('half',1,0,6)+eye('half',-1,0,6),'translate(-130 392) scale(1.26 .74)')
    a=P(goo(hand(885,560,10,.9,-1).union(limb([(880,790),(884,700),(888,650),(886,580)],[46,36,34,38])),10),K,11)
    return P(pud,K,11)+a+h+P(ell(500,838,330,30),K)+G(P(Polygon([(474,560),(526,560),(516,600),(532,770),(500,815),(468,770),(484,600)]),KD,6),'translate(-420 690) rotate(-62 500 690) scale(.9)')+St([(70,800),(120,776),(190,768),(240,764)],11)
def peek(): return G(clip(face('angry','grin',-17,4),9),'translate(0 215)')
def grip():
    f=''.join(P(limb([(x,y),(x,y-25),(x,y-50),(x,y-72)],[24]*4),K,9) for x,y in((-4+i*56,776-i*3+abs(i-2)*4) for i in range(6)))
    g=''.join(P(limb([(x,y),(x,y-25),(x,y-50),(x,y-72)],[24]*4),K,9) for x,y in((722+i*56,734-i*3+abs(i-3)*4) for i in range(6)))
    return f+g
def big_hand(): return P(hand(735,610,8,1.95,-1),K,13)+St([(690,620),(694,580),(710,560),(734,548)],14)
def chest():
    return P(limb([(770,650),(920,800),(820,880),(690,810)],[74,64,56,48]),SU,11)+P(ell(690,806,40,48),W,9)+P(hand(610,770,-78,.9,-1),K,10)
bored=P(limb([(770,660),(950,820),(900,700),(790,640)],[74,64,56,50]),SU,11)+P(limb([(800,640),(790,632),(784,626),(776,618)],[48]*4),W,9)+G(fist(905,440),'translate(-155 90)')
up,hip=arm_up(),arm_hip()
S=[ # file, emoji, lines (* marks the pink line), drawing
('01-greetings','👋',['GREETINGS,','*RESOURCE'],flip(hip)+body()+up+face()),
('02-approved','👍',['APPROVED','*UNREAD'],flip(hip)+body()+arm_fist(1)+face('angry','smirk',e2='happy')),
('03-denied','👎',['DENIED','*WITH JOY'],flip(hip)+body()+G(arm_fist(-1),'translate(0 -40)')+face('angry','laugh')),
('04-mwahaha','😈',['*MWAHAHA'],flip(up)+body()+up+face('happy','laugh')),
('05-fired','🔥',["YOU'RE",'*FIRED'],flip(hip)+body()+face()+G(arm_point(),'translate(40 -185)')),
('06-ship-it','🚀',['SLOP IT.','*SHIP IT.'],body()+face('happy','grin')+G(crate(),'translate(0 -95)')),
('07-high-six','🖐',['*HIGH SIX'],flip(hip)+body()+face('happy','laugh')+big_hand()),
('08-generating','⏳',['*GENERATING...'],P(gear(500,375,400,16,318),SL,11)+hip+flip(hip)+body()+face('spiral','wobble')),
('09-nobody-asked','🤷',['NOBODY','*ASKED'],G(arm_shrug(),'translate(-75 -30)')+flip(G(arm_shrug(),'translate(-75 -30)'))+body()+face('half','smirk')),
('10-im-done','🫠',["I'M *DONE"],melted()),
('11-love-it','😍',['HORRIBLE.','*I LOVE IT'],hearts()+body()+face('heart','laugh')+arm_cheek()+flip(arm_cheek())),
('12-redo','😡',['REDO IT.','*WORSE'],steam()+body()+arm_fist()+flip(arm_fist())+face('rage','grit',c='#f0277f',cd='#8f1450')),
('13-watching','👀',['I CAN SEE','*NO WORK'],peek()),
('14-who-made-this','😱',['WHO MADE','*THIS?!'],flip(up)+body()+up+face('wide','o')),
('15-a-prompt','🥱',['COULD HAVE','*BEEN A PROMPT'],flip(hip)+body()+face('half','flat',0,8)+bored),
('16-thanks','🙏',['THANKS.','*I HATE IT'],flip(hip)+body()+face('wide','strain',e2='half')+G(chest(),'translate(0 -75)')),
]
def caption(lines):
    rows=[(l,min(1060/width(l.replace('*',''))*100,205)) for l in lines]
    y=1085-sum(s*.73+26 for _,s in rows[1:]);back=front=''
    for i,(l,s) in enumerate(rows):
        if i: y+=s*.73+26
        at=f'x="500" y="{y:.0f}" font-size="{s:.1f}" text-anchor="middle"'
        back+=f'<text {at} fill="{I}" stroke="{I}" stroke-width="46" stroke-linejoin="round">{l.replace("*","")}</text>'
        pre,_,hot=l.partition('*')
        front+=f'<text {at} fill="{W}">{pre}<tspan fill="{K}">{hot}</tspan></text>'
    return f'<g transform="rotate(-3 500 1000)">{back}{front}</g>'
WIDE={'W':1.0,'M':.94,'I':.39,' ':.25,'.':.33,',':.33,"'":.28,'!':.36,'J':.64,'?':.64,'L':.62,'F':.63,'E':.69}
def width(t): return sum(WIDE.get(c,.76) for c in t)*100
N=1024;R=-(-len(S)//4) # cell size, rows of four; the icon gets its own last row
defs=''.join(f'<clipPath id="c{y}"><rect x="-400" y="-400" width="1800" height="{h+400}"/></clipPath>' for y,h in((960,960),(9,560)))
cells=''.join(f'<svg x="{i%4*N}" y="{i//4*N}" width="{N}" height="{N}" viewBox="-130 -60 1260 1260">{b}{caption(l)}{grip() if n.startswith('13') else ''}</svg>' for i,(n,_,l,b) in enumerate(S))
cells+=f'<svg x="0" y="{R*N}" width="{N}" height="{N}" viewBox="160 10 680 680">{face("angry","grin")}</svg>'
(work/'sheet.html').write_text(f'<!doctype html><meta charset=utf-8><style>@font-face{{font-family:AB;src:url({FONT})}}body{{margin:0}}svg{{display:block;font-family:AB;letter-spacing:-.02em}}</style><svg width="{4*N}" height="{(R+1)*N}"><defs>{defs}</defs>{cells}</svg>',encoding='utf-8')
subprocess.run([chrome,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={work/"chrome"}','--default-background-color=00000000',f'--window-size={4*N},{(R+1)*N}','--virtual-time-budget=3000',f'--screenshot={work/"sheet.png"}',(work/'sheet.html').as_uri()],check=True,capture_output=True,timeout=90)
sheet=Image.open(work/'sheet.png').convert('RGBA');out=here/'png';out.mkdir(exist_ok=True)
pv=Image.new('RGB',(4*300,R*300),'#7d93a8')
for i,(name,_,_,_) in enumerate(S):
    im=sheet.crop((i%4*N,i//4*N,i%4*N+N,i//4*N+N));pad=Image.new('RGBA',(N+80,N+80));pad.paste(im,(40,40))
    a=np.asarray(pad)[...,3]/255;dist=distance_transform_edt(a<.5);edge=np.clip(17-dist,0,1)
    base=Image.new('RGBA',pad.size,'white');base.putalpha(Image.fromarray((edge*255).astype('uint8')));base.alpha_composite(pad)
    c=base.crop(base.getbbox());k=512/max(c.size);c=c.resize((max(1,round(c.width*k)),max(1,round(c.height*k))),Image.LANCZOS)
    f=Image.new('RGBA',(512,512));f.paste(c,((512-c.width)//2,(512-c.height)//2));f.save(out/f'{name}.png',optimize=True)
    t=f.resize((288,288),Image.LANCZOS);pv.paste(t,(i%4*300+6,i//4*300+6),t)
pv.save(here/'preview.png')
# pack icon: 100x100, the round emblem is unreadable that small, so just his face
icon=sheet.crop((0,R*N,N,(R+1)*N));pad=Image.new('RGBA',(N+80,N+80));pad.paste(icon,(40,40))
edge=np.clip(25-distance_transform_edt(np.asarray(pad)[...,3]<128),0,1)
base=Image.new('RGBA',pad.size,'white');base.putalpha(Image.fromarray((edge*255).astype('uint8')));base.alpha_composite(pad)
c=base.crop(base.getbbox());k=100/max(c.size);c=c.resize((round(c.width*k),round(c.height*k)),Image.LANCZOS)
icon=Image.new('RGBA',(100,100));icon.paste(c,((100-c.width)//2,(100-c.height)//2));icon.save(here/'icon-100.png',optimize=True)
(here/'emoji.txt').write_text('\n'.join(f'{n}.png  {e}' for n,e,_,_ in S)+'\n',encoding='utf-8')
