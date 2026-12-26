"""Abgenutzte gelbe Vorratskiste im normalen 16er-Raster (64x64)."""
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ruhig import *
G=hx('d3932b'); METALL=hx('3a3734'); HELLM=hx('7d7970'); TIEF=hx('1d1b1a'); BRAUN=hx('7a5023'); ROT=hx('b23a2a')
rnd=random.Random(5)
def lack(f,x,y,w,h):                                   # Lackplatte: Verlauf, Fase, leichte Flecken
    for j in range(h):
        for i in range(w): f.r(x+i,y+j,1,1,mul(G,rnd.choice((.95,1,1,1.03))-.1*j/h))
    f.r(x,y,w,1,mul(G,1.17)); f.r(x,y+h-1,w,1,mul(G,.76))
    f.r(x+w-1,y+1,1,h-2,mul(G,.84))
def seite(f):
    w=f.w; lack(f,0,0,w,4); f.r(0,4,w,1,TIEF); lack(f,0,5,w,9); f.r(0,5,w,1,mul(G,.86))
def verschluss(f,x,w=1): f.r(x,3,w,1,HELLM); f.r(x,4,w,2,METALL); f.r(x,6,w,1,HELLM)
def gitter(f,x,y,w): f.r(x,y,w,3,TIEF); f.r(x,y+1,w,1,mul(METALL,1.25))
def tupfen(f,punkte,c=BRAUN):
    for x,y in punkte: f.r(x,y,1,1,c)
def gelb():
    k=flaechen(G,TIEF,hx('3d3022'))
    for n in('links','rechts'):                        # sparsam, wiederholt sich an der Wand
        f=k[n]; seite(f); verschluss(f,2); verschluss(f,11); gitter(f,5,8,4)
        tupfen(f,((0,13),(8,13),(13,9),(5,0))); tupfen(f,((2,11),(3,11),(11,8)),mul(G,.78))
    for n in('vorn','hinten'):
        f=k[n]; seite(f)
        for x in(4,25): f.r(x,6,1,7,mul(G,.7))
        verschluss(f,7,2); verschluss(f,21,2)
        for x in(1,27):
            f.r(x,7,2,5,METALL)
            for y in(8,10): f.r(x,y,2,1,TIEF)
        gitter(f,9,8,4); f.r(17,8,3,3,METALL); f.r(18,9,1,1,ROT)
        tupfen(f,((0,13),(6,13),(15,13),(16,13),(29,8),(10,0),(24,0),(23,13)))
        tupfen(f,((11,2),(12,2),(25,1),(6,11),(22,11),(23,11),(14,11)),mul(G,.78))
    f=k['oben']; lack(f,0,0,30,14)
    f.r(3,2,24,1,mul(G,.76)); f.r(3,11,24,1,mul(G,.76))
    for x in(0,27):
        for y in(0,12): f.r(x,y,3,2,METALL); f.r(x+1,y,1,1,HELLM)
    for x in(5,20):                                    # dunkle Platten mit Aussparungen
        f.r(x,4,5,6,METALL)
        for a in(1,3):
            for y in(5,8): f.r(x+a,y,1,1,mul(G,.85))
    f.r(12,4,6,1,ROT); f.r(12,6,6,2,HELLM); f.r(12,9,6,1,ROT)
    tupfen(f,((4,0),(18,0),(12,13),(29,6),(0,8))); tupfen(f,((3,5),(26,8),(11,10),(18,3),(19,3)),mul(G,.78))
    k['unten']=Flaeche(30,14,mul(METALL,.8)); k['schloss']=[HELLM,METALL,ROT,METALL]
    return k
if __name__=='__main__':
    t=bauen(gelb()); os.makedirs(f'{OUT}/gelb16',exist_ok=True)
    for h in t: t[h].save(f'{OUT}/gelb16/normal_{h}.png')
    BG=(52,41,28); ges=Image.new('RGB',(1780,1240),BG)
    ges.paste(wand(t,1100,640),(0,0)); ges.paste(render(t,680,640,38,24,0,.92,BG),(1100,0))
    ges.paste(render(t,890,600,-24,38,0,.88,BG),(0,640)); ges.paste(render(t,890,600,-20,32,80,.8,BG),(890,640))
    ges.save(f'{OUT}/gelb16_vorschau.png')
