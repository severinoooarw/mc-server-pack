"""Inventarfenster der Doppelkiste (176x222) im Look der gelben Vorratskiste."""
import os, random
from PIL import Image, ImageDraw
# Gelb nach Severins Screenshot (Kiste mit Shader etwa #967e39, Farbton 44), nicht nach der Rohtextur
OUT=os.path.dirname(os.path.abspath(__file__))
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4)); mul=lambda c,f:tuple(max(0,min(255,round(v*f))) for v in c)
G=hx('b29747'); METALL=hx('3a3734'); HELLM=hx('7d7970'); TIEF=hx('1d1b1a'); BRAUN=hx('6b5128'); ROT=hx('b23a2a')
def overlay():
    im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im); P=im.load(); Y=126
    r=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    r(0,0,176,222,(0,0,0)); rnd=random.Random(5)
    F={}
    for y in range(1,Y):                               # Lack in 3er-Koernung wie beim Karton
        for x in range(1,175):
            k=(x//3,y//3); F.setdefault(k,rnd.choice((.96,1,1,1,1.03))); P[x,y]=mul(G,F[k]*(1.1 if y<17 else 1))+(255,)   # Kopfzeile heller, damit der Name lesbar bleibt
    r(1,1,174,2,mul(G,1.2)); r(1,1,2,Y-1,mul(G,1.12)); r(173,3,2,Y-3,mul(G,.76))
    for x,y,w,h in((60,1,3,2),(131,1,2,1),(1,52,2,3),(173,34,2,3),(1,97,2,2),(173,88,2,2)): r(x,y,w,h,BRAUN)   # Abplatzer
    # Kopfzeile: links bleibt Platz fuer den Namen, rechts Lueftungsgitter und Kontrollfeld
    r(130,4,24,10,mul(G,.6)); r(131,5,22,8,TIEF)
    for y in(6,8,10): r(133,y,18,1,mul(METALL,1.3))
    r(157,4,12,10,mul(G,.6)); r(158,5,10,8,METALL); r(158,5,10,1,HELLM); r(160,8,3,2,ROT); r(164,8,2,2,HELLM)
    def slot(x,y,bg,lo,hi):
        r(x,y,18,18,bg); r(x,y,17,1,lo); r(x,y,1,17,lo); r(x+1,y+17,17,1,hi); r(x+17,y+1,1,17,hi)
    for j in range(6):
        for c in range(9): slot(7+18*c,17+18*j,hx('75623a'),hx('42351c'),mul(G,1.05))
    # Inventarteil wie beim Karton
    r(1,Y,174,1,TIEF); r(1,Y+1,174,94,(198,198,198)); r(1,Y+1,2,93,(255,255,255)); r(173,Y+2,2,93,(85,85,85)); r(3,219,172,2,(85,85,85))
    for j in range(4):
        for c in range(9): slot(7+18*c,(139,157,175,197)[j],(139,139,139),(55,55,55),(255,255,255))
    for x,y in((0,0),(1,0),(0,1),(175,0),(174,0),(175,1),(0,221),(1,221),(0,220),(175,221),(174,221),(175,220)): P[x,y]=(0,0,0,0)
    for x,y in((1,1),(174,1),(1,220),(174,220)): P[x,y]=(0,0,0,255)
    return im
if __name__=='__main__':
    os.makedirs(f'{OUT}/overlay',exist_ok=True); overlay().save(f'{OUT}/overlay/chest_large.png')
