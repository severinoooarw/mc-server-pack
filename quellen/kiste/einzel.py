"""Gelbe Vorratskiste als Einzelkiste (64x64): normal.png, gilt auch fuer das Icon in Hotbar und Inventar."""
from gelb16 import *
import kiste
BOX=[('basis',(-7,0,1,14,10,14),0,19),('deckel',(-7,9,1,14,5,14),0,0),('schloss',(-1,7,15,2,4,1),0,0)]
def einzel():
    k=gelb()                                           # Schmalseiten und Schloss wie bei der Doppelkiste
    for n in('vorn','hinten'):
        f=k[n]=Flaeche(14,14,G); seite(f)
        if n=='vorn': verschluss(f,3); verschluss(f,10); schatten(f,6)
        else: scharnier(f,2); scharnier(f,9)
        tupfen(f,((0,13),(7,13),(13,8),(11,0),(3,0))); tupfen(f,((6,2),(7,2),(12,2),(2,10),(3,10),(11,11)),mul(G,.78))
    f=k['oben']=Flaeche(14,14,G); lack(f,0,0,14,14)
    f.r(3,2,8,1,mul(G,.76)); f.r(3,11,8,1,mul(G,.76))
    for x in(0,11):
        for y in(0,12): f.r(x,y,3,2,METALL); f.r(x+1,y,1,1,HELLM)
    f.r(2,4,5,6,METALL)
    for x in(3,5):
        for y in(5,8): f.r(x,y,1,1,mul(G,.85))
    f.r(8,4,4,1,ROT); f.r(8,6,4,2,HELLM); f.r(8,9,4,1,ROT)
    tupfen(f,((5,0),(9,13),(13,6),(0,8))); tupfen(f,((1,5),(12,8),(9,3),(4,12)),mul(G,.78))
    alt=k['unten']; f=k['unten']=Flaeche(14,14,G)      # Unterseite: Enden der grossen, Mitte weggelassen
    for y in range(14): f.p[y]=alt.p[y][:7]+alt.p[y][-7:]
    k['deckel']=Flaeche(14,14,TIEF); k['deckel'].panel(1,1,12,12,hx('3d3022'),.8,1.2)
    k['innen']=Flaeche(14,14,TIEF); k['innen'].r(1,1,12,12,(8,9,12))
    return k
def falle1(k):                                         # Trapped Chest: kleine Signallampe vorne in der Mitte
    f=k['vorn']; f.r(6,8,2,4,METALL); f.r(5,9,4,2,METALL)
    f.r(6,9,2,2,hx('b8321f')); f.r(6,9,1,1,hx('dd6a4c')); f.r(7,10,1,1,hx('8a2418'))
    return k
def farbe1(k,teil,n,p):
    X,Y,Z=p; x=int(X+7); z=int(Z-1); y=13-int(Y)
    if teil=='schloss': return kiste.farbe(k,teil,n,p)
    if n in('oben','unten'): return k[{'oben':('innen','oben'),'unten':('unten','deckel')}[n][teil!='basis']].p[z][x]
    if n in('vorn','hinten'): return k[n].p[y][x if n=='vorn' else 13-x]
    return k[n].p[y][z if n=='links' else 13-z]
def bauen1(k):
    im=Image.new('RGBA',(64,64),(0,0,0,0))
    for teil,box,u,v in BOX:
        for n,fc in seiten(box,u,v).items():
            for px,py,s,q,ds,dq,ec in texel(fc): im.putpixel((px,py),farbe1(k,teil,n,ort(ec,s+ds/2,q+dq/2))+(255,))
    return im
if __name__=='__main__':
    BG=(52,41,28); ges=Image.new('RGB',(1500,1000),BG); alt=kiste.boxen
    for r,(art,k) in enumerate((('normal',einzel()),('trapped',falle1(einzel())))):
        t=bauen1(k); t.save(f'{OUT}/gelb16/{art}.png'); y=500*r
        d={h:Image.open(f'{OUT}/gelb16/{art}_{h}.png') for h in('left','right')}; kiste.boxen=alt
        ges.paste(render(d,560,300,-28,26,0,.8,BG),(0,y)); kiste.boxen=lambda h:alt(h)[:2]
        ges.paste(render(d,560,200,180-28,20,0,.6,BG),(0,y+300))
        kiste.boxen=lambda h:BOX if h=='left' else []; e={'left':t}
        ges.paste(render(e,340,300,-28,26,0,1.1,BG),(560,y)); kiste.boxen=lambda h:BOX[:2] if h=='left' else []
        ges.paste(render(e,340,200,180-28,20,0,.9,BG),(560,y+300))
        kiste.boxen=lambda h:BOX if h=='left' else []
        slot=Image.new('RGB',(18,18),(139,139,139)).resize((432,432)); ic=render(e,64,64,-45,30,0,1.75,(139,139,139))
        slot.paste(ic.resize((384,384),0),(24,24)); ges.paste(slot,(1000,y+34))
    ges.save(f'{OUT}/gelb16/trapped_vorschau.png')
