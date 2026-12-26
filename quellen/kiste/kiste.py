"""Sci-Fi-Doppelkiste: malt drei Entwuerfe, schreibt normal_left/right.png (64x64) und Vorschauen.
Flaechen werden fuer die ganze Kiste gemalt (30x14x14) und ueber die Vanilla-UVs auf beide Haelften verteilt."""
import os, random
from math import cos, sin, radians
from PIL import Image, ImageDraw, ImageFont
OUT=os.path.dirname(os.path.abspath(__file__))
def hx(s): return tuple(int(s[i:i+2],16) for i in(0,2,4))
def mul(c,f): return tuple(max(0,min(255,round(v*f))) for v in c)

AUFL=1   # Aufloesung: 1 = 64x64, 2 = 128x128 (Flaechen dann doppelt so gross malen)
class Flaeche:
    def __init__(s,w,h,c): s.w,s.h=w,h; s.p=[[c]*w for _ in range(h)]; s.fix=set()
    def r(s,x,y,w,h,c,fix=False):
        for j in range(y,y+h):
            for i in range(x,x+w):
                if 0<=i<s.w and 0<=j<s.h:
                    s.p[j][i]=c; (s.fix.add if fix else s.fix.discard)((i,j))
    def panel(s,x,y,w,h,c,hi=1.16,lo=.78):           # Platte mit Licht- und Schattenkante
        s.r(x,y,w,h,c); s.r(x,y,w,1,mul(c,hi)); s.r(x,y+h-1,w,1,mul(c,lo))
        s.r(x,y+1,1,h-2,mul(c,(1+hi)/2)); s.r(x+w-1,y+1,1,h-2,mul(c,(1+lo)/2))
    def spiegel(s):                                  # linke Haelfte nach rechts spiegeln
        for y in range(s.h):
            for x in range(s.w//2):
                s.p[y][s.w-1-x]=s.p[y][x]
                (s.fix.add if (x,y) in s.fix else s.fix.discard)((s.w-1-x,y))
    def rauschen(s,rnd,a=.05):
        for y in range(s.h):
            for x in range(s.w):
                if (x,y) not in s.fix: s.p[y][x]=mul(s.p[y][x],1+rnd.uniform(-a,a))

def flaechen(bg,dunkel,innen):
    k={n:Flaeche(w,14,bg) for n,w in(('oben',30),('vorn',30),('hinten',30),('links',14),('rechts',14),('unten',30))}
    k['deckel']=Flaeche(30,14,dunkel); k['deckel'].panel(1,1,28,12,innen,.8,1.2)
    k['innen']=Flaeche(30,14,dunkel); k['innen'].r(1,1,28,12,(8,9,12),True)
    k['unten'].r(1,1,28,12,mul(bg,.8))
    return k

def station():
    G=hx('262c35');P=hx('4b5666');M=hx('8794a5');C=hx('3fe3ff');C2=hx('1b8fb0');D=hx('161a20')
    k=flaechen(G,D,hx('39424f'))
    for n in('vorn','hinten'):
        f=k[n]
        f.panel(3,0,12,4,P); f.panel(3,6,12,6,P)
        f.r(0,4,15,1,D); f.r(4,4,9,1,C,True); f.r(3,4,1,1,C2,True)
        f.panel(0,0,3,4,M); f.panel(0,5,3,8,M); f.r(1,8,1,2,D)
        f.r(5,8,6,1,D); f.r(5,10,6,1,D)
        f.r(0,13,15,1,D); f.r(0,13,4,1,mul(M,.6))
        f.spiegel(); f.r(24,8,1,1,hx('ff7a3c'),True); f.r(22,8,1,1,hx('6dff9a'),True)
    for n in('links','rechts'):
        f=k[n]; f.panel(2,0,10,4,P); f.panel(2,6,10,6,P); f.r(0,4,14,1,D); f.r(4,4,6,1,C,True)
        for x in(0,12): f.panel(x,0,2,4,M); f.panel(x,5,2,8,M)
        f.r(4,7,6,3,D); f.r(4,8,6,1,M); f.r(0,13,14,1,D)
    f=k['oben']; f.panel(3,1,11,12,P); f.r(14,0,1,14,D)
    for y in(0,11): f.panel(0,y,4,3,M)
    f.r(5,3,7,8,D); f.panel(6,4,5,6,mul(P,1.15)); f.r(5,3,7,1,C2,True); f.r(5,10,7,1,C,True)
    f.r(0,5,2,4,mul(M,.75)); f.spiegel()
    k['schloss']=[C,C,hx('d8fbff'),M]
    return k

def rebellen():
    G=hx('55585a');P=hx('d3cdbd');R=hx('b43a26');M=hx('8d9092');D=hx('26282a');A=hx('ffb347')
    k=flaechen(G,D,hx('77797a'))
    for n in('vorn','hinten'):
        f=k[n]
        f.panel(2,0,12,4,P); f.panel(2,5,12,7,P); f.r(0,4,15,1,D)
        f.panel(0,0,2,4,M); f.panel(0,5,2,8,M)
        f.r(4,0,3,4,R); f.r(4,0,3,1,mul(R,1.2)); f.r(4,3,3,1,mul(R,.78)); f.r(4,5,3,7,R); f.r(4,11,3,1,mul(R,.78))
        f.r(8,0,1,4,R); f.r(8,5,1,7,R)
        f.r(10,7,3,3,G); f.r(10,8,3,1,D)
        f.r(0,12,15,1,G); f.r(0,13,15,1,D); f.r(14,0,1,13,G); f.spiegel()
        f.r(17,7,3,1,G); f.r(17,8,3,1,P); f.r(17,9,2,1,G); f.r(19,9,1,1,P)   # rechts Beschriftung statt Lueftung
        for x,y in((3,10),(12,6),(26,6),(20,10),(25,2),(7,9)): f.r(x,y,1,1,M)  # Abplatzer
    for n in('links','rechts'):
        f=k[n]; f.panel(1,0,12,4,P); f.panel(1,5,12,7,P); f.r(0,4,14,1,D)
        f.r(1,2,12,1,R); f.panel(4,6,6,4,G,.7,1.2); f.r(5,7,4,1,M); f.r(5,8,4,1,D)
        f.r(0,12,14,1,G); f.r(0,13,14,1,D); f.r(2,10,1,1,M); f.r(11,1,1,1,M)
    f=k['oben']; f.panel(1,1,13,12,P); f.r(4,0,3,14,R); f.r(8,0,1,14,R)
    f.r(0,0,2,2,M); f.r(0,12,2,2,M); f.panel(10,4,4,6,M); f.r(11,6,2,2,D); f.r(14,0,1,14,G); f.spiegel()
    for x,y in((5,3),(2,9),(12,2),(24,8),(27,4),(20,11),(23,12)): f.r(x,y,1,1,M)
    k['schloss']=[M,A,hx('ffe0a0'),M]
    return k

def fracht():
    G=hx('2e312c');P=hx('606754');M=hx('83887a');D=hx('1a1b19');Y=hx('e8b021');A=hx('ff6a2a')
    k=flaechen(G,D,hx('45493e'))
    def gefahr(f,x,y,w,h):
        for j in range(h):
            for i in range(w): f.r(x+i,y+j,1,1,Y if (i+j)%4<2 else D,True)
    for n in('vorn','hinten'):
        f=k[n]
        f.panel(1,0,28,2,P); gefahr(f,1,2,28,2); f.r(0,4,30,1,D)
        for x in(1,8,17,24): f.panel(x,5,5,7,P)
        for x in(6,13,16,22): f.panel(x,5,2 if x in(6,22) else 1,8,M)
        f.r(0,12,30,1,G); f.r(0,13,30,1,D)
        for x in(0,29): f.r(x,0,1,4,M); f.r(x,5,1,8,M)
        f.r(18,7,4,3,hx('d9d6c4')); [f.r(x,7,1,3,D) for x in(18,20)]     # Strichcode
        f.r(9,7,3,1,D); f.r(9,9,3,1,D); f.r(2,6,1,1,A,True)
    for n in('links','rechts'):
        f=k[n]; f.panel(1,0,12,2,P); gefahr(f,1,2,12,2); f.r(0,4,14,1,D); f.panel(1,5,12,7,P)
        f.r(3,7,8,3,D); f.r(3,8,8,1,M); f.r(0,13,14,1,D)
        for x in(0,13): f.r(x,0,1,4,M); f.r(x,5,1,8,M)
    f=k['oben']; f.panel(1,1,28,12,P)
    for x in(6,22): f.panel(x,0,2,14,M)
    f.r(9,3,12,8,D); gefahr(f,9,3,12,1); gefahr(f,9,10,12,1); f.panel(10,4,10,6,mul(P,.85))
    f.r(12,6,6,2,M); f.r(12,7,6,1,D)
    for x in(0,28):
        for y in(0,12): f.r(x,y,2,2,M)
    k['schloss']=[M,A,hx('ffd0a0'),M]
    return k

# --- Vanilla-Geometrie (Doppelkiste): Box-Ecken und UV-Reihenfolge ---
def seiten(box,u,v):
    x0,y0,z0,w,h,d=box; x1,y1,z1=x0+w,y0+h,z0+d
    a,b,c,e=(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)
    f,g,i,j=(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)
    return {'unten':((g,f,a,b),u+d,v,u+d+w,v+d),'oben':((c,e,j,i),u+d+w,v+d,u+d+2*w,v),
      'links':((a,f,j,e),u,v+d,u+d,v+d+h),'hinten':((b,a,e,c),u+d,v+d,u+d+w,v+d+h),
      'rechts':((g,b,c,i),u+d+w,v+d,u+2*d+w,v+d+h),'vorn':((f,g,i,j),u+2*d+w,v+d,u+2*d+2*w,v+d+h)}
def ort(ec,s,t):   # s,t in 0..1: Ecken liegen auf (u2,v1),(u1,v1),(u1,v2),(u2,v2)
    p,q,r,o=ec
    return tuple((p[n]*s+q[n]*(1-s))*(1-t)+(o[n]*s+r[n]*(1-s))*t for n in range(3))
def texel(face):
    ec,*uv=face; u1,v1,u2,v2=(c*AUFL for c in uv); W,H=abs(u2-u1),abs(v2-v1); sv=1 if v2>v1 else -1
    for j in range(H):
        for i in range(W):
            yield u1+i,(v1+j if sv>0 else v1-1-j),i/W,j/H,1/W,1/H,ec
TEILE=lambda dx:[('basis',(dx,0,1,15,10,14),0,19),('deckel',(dx,9,1,15,5,14),0,0)]
HAELFTEN={'left':(0,0),'right':(-15,-1)}            # Weltversatz Kiste / Schloss
def farbe(k,teil,n,p):
    X,Y,Z=p; A=AUFL; x=int((X+15)*A); z=int((Z-1)*A); y=14*A-1-int(Y*A)
    if teil=='schloss':
        c=k['schloss'][max(0,min(3,10-int(Y)))]
        return mul(c,.7) if n in('links','rechts','unten') else c
    if n=='oben': return k['innen' if teil=='basis' else 'oben'].p[z][x]
    if n=='unten': return k['unten' if teil=='basis' else 'deckel'].p[z][x]
    if n=='vorn': return k[n].p[y][x]
    if n=='hinten': return k[n].p[y][30*A-1-x]
    return k[n].p[y][z if n=='links' else 14*A-1-z]
def boxen(h):
    dx,lx=HAELFTEN[h]
    return TEILE(dx)+[('schloss',(lx,7,15,1,4,1),0,0)]
def bauen(k):
    t={}
    for h in HAELFTEN:
        im=Image.new('RGBA',(64*AUFL,64*AUFL),(0,0,0,0))
        for teil,box,u,v in boxen(h):
            for n,fc in seiten(box,u,v).items():
                if teil!='schloss' and n==('links' if h=='left' else 'rechts'): continue   # Trennfläche, unsichtbar
                for px,py,s,q,ds,dq,ec in texel(fc):
                    im.putpixel((px,py),farbe(k,teil,n,ort(ec,s+ds/2,q+dq/2))+(255,))
        t[h]=im
    return t

# --- Vorschau: rendert die fertigen PNGs ueber dieselben UVs ---
LICHT={'oben':1,'vorn':.86,'hinten':.86,'links':.68,'rechts':.68,'unten':.8}
def render(t,W,H,yaw,pitch,offen=0,zoom=1,bg=(120,128,138)):
    S=2; im=Image.new('RGB',(W*S,H*S),bg); d=ImageDraw.Draw(im)
    cy,sy,cp,sp=cos(radians(yaw)),sin(radians(yaw)),cos(radians(pitch)),sin(radians(pitch))
    mitte=11 if offen else 7
    def proj(p,lid):
        x,y,z=p
        if lid and offen:
            a=radians(offen); Y,Z=y-9,z-1; y=9+Y*cos(a)+Z*sin(a); z=1+Z*cos(a)-Y*sin(a)
        y-=mitte; z-=8; x,z=x*cy-z*sy,x*sy+z*cy; y,z=y*cp-z*sp,y*sp+z*cp
        f=W*S*zoom*1.55/(70-z); return W*S/2+x*f, H*S/2-y*f
    folge=['deckel','schloss','basis'] if offen else ['basis','deckel','schloss'] if pitch>=0 else ['deckel','basis','schloss']
    for teil in folge:
        for h in(('right','left') if yaw>0 else ('left','right')):
            for tl,box,u,v in boxen(h):
                if tl!=teil: continue
                for n,fc in seiten(box,u,v).items():
                    q=[proj(c,teil!='basis') for c in fc[0]]
                    if sum(q[i][0]*q[(i+1)%4][1]-q[(i+1)%4][0]*q[i][1] for i in range(4))>=0: continue
                    for px,py,s,r,ds,dr,ec in texel(fc):
                        c=t[h].getpixel((px,py))
                        if c[3]: d.polygon([proj(ort(ec,a,b),teil!='basis') for a,b in((s,r),(s+ds,r),(s+ds,r+dr),(s,r+dr))],fill=mul(c[:3],LICHT[n]))
    return im.resize((W,H),Image.LANCZOS)

if __name__=='__main__':
    E=[('A','Raumstation',station),('B','Rebellen-Fracht',rebellen),('C','Schwerlast',fracht)]
    F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    ges=Image.new('RGB',(1800,1650),(120,128,138)); dr=ImageDraw.Draw(ges)
    for i,(b,name,fn) in enumerate(E):
        k=fn(); rnd=random.Random(7)
        for f in k.values():
            if isinstance(f,Flaeche): f.rauschen(rnd,.035)
        t=bauen(k); os.makedirs(f'{OUT}/{b}',exist_ok=True)
        for h in t: t[h].save(f'{OUT}/{b}/normal_{h}.png')
        ges.paste(render(t,1000,550,-28,26,0,.88),(0,i*550)); ges.paste(render(t,800,550,-20,32,80,.88),(1000,i*550))
        dr.text((30,i*550+22),f'{b}  {name}',font=F(38),fill=(255,255,255))
    ges.save(f'{OUT}/uebersicht.png')
