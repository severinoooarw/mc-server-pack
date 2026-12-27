"""Gelbe Vorratskiste als Einzelkiste (64x64): normal.png, gilt auch fuer das Icon in Hotbar und Inventar."""
from gelb16 import *
import kiste
BOX=[('basis',(-7,0,1,14,10,14),0,19),('deckel',(-7,9,1,14,5,14),0,0),('schloss',(-1,7,15,2,4,1),0,0)]
def einzel():
    k=gelb()                                           # Schmalseiten und Schloss wie bei der Doppelkiste
    for n in('vorn','hinten'):
        f=k[n]=Flaeche(14,14,G); seite(f)
        verschluss(f,3); verschluss(f,10)
        for x in(1,11):
            f.r(x,7,2,5,METALL)
            for y in(8,10): f.r(x,y,2,1,TIEF)
        gitter(f,4,8,4); f.r(9,8,1,3,METALL); f.r(9,9,1,1,ROT)
        tupfen(f,((0,13),(7,13),(13,8),(11,0),(3,0))); tupfen(f,((2,2),(3,2),(12,2),(6,12),(10,12)),mul(G,.78))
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
    t=bauen1(einzel()); t.save(f'{OUT}/gelb16/normal.png')
    BG=(52,41,28); ges=Image.new('RGB',(1500,1000),BG)
    d={h:Image.open(f'{OUT}/gelb16/normal_{h}.png') for h in('left','right')}
    ges.paste(render(d,800,500,-28,26,0,.8,BG),(0,0))
    kiste.boxen=lambda h:BOX if h=='left' else []; e={'left':t}
    ges.paste(render(e,700,500,-28,26,0,.92,BG),(800,0))
    ges.paste(render(e,600,500,-24,32,75,.85,BG),(0,500)); ges.paste(render(e,500,500,-40,-35,0,1.1,BG),(600,500))
    slot=Image.new('RGB',(18,18),(139,139,139)).resize((288,288)); ic=render(e,64,64,-45,30,0,1.75,(139,139,139))
    slot.paste(ic.resize((256,256),0),(16,16)); ges.paste(slot,(1150,600))
    ges.save(f'{OUT}/gelb16/einzelkiste_vorschau.png')
