"""Abgenutzte gelbe Vorratskiste, 128x128 (doppelte Aufloesung)."""
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kiste
from ruhig import *
kiste.AUFL=2
G=hx('d3932b'); METALL=hx('3a3734'); HELLM=hx('77736c'); TIEF=hx('1d1b1a'); BRAUN=hx('6b4520'); ROT=hx('b23a2a')
rnd=random.Random(21)
def lack(f,x,y,w,h,c=G):
    """Lackplatte: weiche Flecken, Verlauf, Fase, abgeplatzte Kanten."""
    gx,gy=w//5+2,h//5+2; N=[[rnd.uniform(-1,1) for _ in range(gx+1)] for _ in range(gy+1)]
    for j in range(h):
        for i in range(w):
            a,b=i/5,j/5; ia,ib=int(a),int(b); a-=ia; b-=ib
            n=(N[ib][ia]*(1-a)+N[ib][ia+1]*a)*(1-b)+(N[ib+1][ia]*(1-a)+N[ib+1][ia+1]*a)*b
            f.r(x+i,y+j,1,1,mul(c,1.04-.12*j/h+.07*n))
    for i in range(w): f.r(x+i,y,1,1,mul(c,1.2)); f.r(x+i,y+h-1,1,1,mul(c,.72))
    for j in range(1,h-1): f.r(x,y+j,1,1,mul(c,1.06)); f.r(x+w-1,y+j,1,1,mul(c,.8))
    for i in range(w):                                 # Abplatzer an den Kanten
        if rnd.random()<.13: f.r(x+i,y,1,1,BRAUN)
        if rnd.random()<.2: f.r(x+i,y+h-1,1,1,BRAUN)
    for j in range(h):
        for a in(x,x+w-1):
            if rnd.random()<.13: f.r(a,y+j,1,1,BRAUN)
def kratzer(f,n,x,y,w,h):
    for _ in range(n):
        a,b=rnd.randrange(x,x+w),rnd.randrange(y,y+h); L=rnd.choice((1,2,2,3))
        for i in range(L):
            if a+i<x+w: f.r(a+i,b-(i//2 if b>y else 0),1,1,mul(G,.74))
def fuge(f,x,y,w,h):                                   # feine Blechfuge mit Lichtkante
    f.r(x,y,w,h,mul(G,.66)); f.r(x+(w==1),y+(h==1),w,h,mul(G,1.1))
def platte(f,x,y,w,h,c=METALL):
    f.r(x,y,w,h,c); f.r(x,y,w,1,mul(c,1.45)); f.r(x,y+h-1,w,1,mul(c,.6)); f.r(x+w-1,y+1,1,h-1,mul(c,.75))
def gitter(f,x,y,w,h):
    f.r(x,y,w,h,mul(G,.55)); f.r(x+1,y+1,w-2,h-2,TIEF)
    for j in range(y+2,y+h-1,2): f.r(x+2,j,w-4,1,METALL)
def verschluss(f,x,w=3):
    platte(f,x,5,w,3,HELLM); platte(f,x,8,w,6); f.r(x+1,10,w-2,2,HELLM)
def seite(f):
    w=f.w; lack(f,0,0,w,8); f.r(0,8,w,1,mul(BRAUN,.75)); f.r(0,9,w,1,TIEF); lack(f,0,10,w,18)
    f.r(1,10,w-2,1,mul(G,.8))                          # Schatten unter dem Deckel
def gelb():
    k={n:Flaeche(w,28,G) for n,w in(('oben',60),('vorn',60),('hinten',60),('links',28),('rechts',28),('unten',60),('deckel',60),('innen',60))}
    for n in('links','rechts'):                        # Schmalseite: sparsam, sie wiederholt sich an der Wand
        f=k[n]; seite(f); kratzer(f,3,2,12,24,13); kratzer(f,1,3,2,20,4)
        verschluss(f,4); verschluss(f,21); gitter(f,9,16,10,7)
    for n in('vorn','hinten'):
        f=k[n]; seite(f); kratzer(f,8,2,12,56,13); kratzer(f,3,3,2,54,4)
        fuge(f,10,11,1,16); fuge(f,48,11,1,16); fuge(f,12,25,35,1)
        verschluss(f,13,4); verschluss(f,43,4)
        for x in(3,52): 
            platte(f,x,14,5,11)
            for y in(16,18,20,22): f.r(x+1,y,3,1,TIEF)
        gitter(f,19,15,9,8); platte(f,34,15,8,7); f.r(36,17,4,3,TIEF); f.r(37,18,2,1,ROT)
    f=k['oben']; lack(f,0,0,60,28); kratzer(f,9,3,3,54,22)
    f.r(5,4,50,1,mul(G,.66)); f.r(5,5,50,1,mul(G,1.1)); f.r(5,23,50,1,mul(G,.66)); f.r(5,24,50,1,mul(G,1.1))
    for x in(0,53):
        for y in(0,23): platte(f,x,y,7,5); f.r(x+2,y+2,3,1,HELLM)
    for x in(10,37):                                   # zwei dunkle Platten mit Aussparungen
        platte(f,x,8,13,12)
        for a in range(3):
            for b in range(2): f.r(x+2+a*3+(a>0),10+b*4,2,3,mul(G,.8)); f.r(x+2+a*3+(a>0),10+b*4,2,1,TIEF)
    for i,y in enumerate((8,11,14,17)): f.r(26,y,8,2,ROT if i%2==0 else HELLM); f.r(26,y+1,8,1,mul(ROT if i%2==0 else HELLM,.75))
    f=k['deckel']; f.r(0,0,60,28,TIEF); f.r(2,2,56,24,hx('3d3022')); f.r(2,2,56,1,hx('241c14')); f.r(2,25,56,1,hx('57442f'))
    f=k['innen']; f.r(0,0,60,28,TIEF); f.r(1,1,58,26,mul(BRAUN,.8)); f.r(2,2,56,24,(8,9,12))
    k['unten'].r(0,0,60,28,mul(METALL,.8))
    k['schloss']=[HELLM,METALL,ROT,METALL]
    return k
if __name__=='__main__':
    t=bauen(gelb()); os.makedirs(f'{OUT}/gelb',exist_ok=True)
    for h in t: t[h].save(f'{OUT}/gelb/normal_{h}.png')
    BG=(52,41,28); ges=Image.new('RGB',(1780,1240),BG)
    ges.paste(wand(t,1100,640),(0,0)); ges.paste(render(t,680,640,38,24,0,.92,BG),(1100,0))
    ges.paste(render(t,890,600,-24,38,0,.88,BG),(0,640)); ges.paste(render(t,890,600,-20,32,80,.8,BG),(890,640))
    ges.save(f'{OUT}/gelb_vorschau.png')
