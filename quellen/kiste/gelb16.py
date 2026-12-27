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
def schatten(f,x): f.r(x,7,2,1,mul(G,.62)); f.r(x+2,4,1,3,mul(G,.7)); f.r(x+2,4,1,1,TIEF)   # unter dem 3D-Schloss
def scharnier(f,x):                                    # klein: 3 breit, Rolle auf der Fuge
    f.r(x,3,3,1,METALL); f.r(x,4,3,1,HELLM); f.r(x+1,4,1,1,mul(HELLM,1.2)); f.r(x,5,3,1,METALL)
def falle(k):                                          # Trapped Chest: Signallampe an der Deckelecke vorne links
    A,B,C=hx('dd6a4c'),hx('b8321f'),hx('8a2418')       # klein und matt, sitzt auf dem Eckbeschlag
    for f,x,y,z in((k['vorn'],0,0,((A,B),(METALL,METALL))),(k['links'],12,0,((C,B),(METALL,METALL))),(k['oben'],0,12,((C,B),(B,A)))):
        for b,r in enumerate(z):
            for a,c in enumerate(r): f.r(x+a,y+b,1,1,c)
    return k
def gitter(f,x,y,w): f.r(x,y,w,3,TIEF); f.r(x,y+1,w,1,mul(METALL,1.25))
def tupfen(f,punkte,c=BRAUN):
    for x,y in punkte: f.r(x,y,1,1,c)
def boden():                                           # Unterseite: gelber Rand, Metallplatte, zwei Kufen
    f=Flaeche(30,14,G); lack(f,0,0,30,14); P=hx('4a4743')
    for y in range(2,12):
        for x in range(2,28): f.r(x,y,1,1,mul(P,rnd.choice((.95,1,1,1.04))))
    f.r(2,2,26,1,mul(P,.62)); f.r(2,3,1,9,mul(P,.7))    # Platte sitzt vertieft im Rand
    for y in(3,8):                                     # Kufen mit Lichtkante, Schatten und Nieten
        f.r(3,y,24,1,mul(HELLM,1.12)); f.r(3,y+1,24,1,mul(HELLM,.82)); f.r(3,y+2,24,1,mul(P,.6))
        for x in(4,14,15,25): f.r(x,y,1,1,TIEF)
    f.r(9,6,2,2,mul(G,.8)); f.r(19,6,2,2,mul(G,.8))      # Lackreste zwischen den Kufen
    tupfen(f,((6,0),(17,0),(0,5),(29,9),(11,13),(24,13),(1,12))); tupfen(f,((12,4),(21,9),(7,9)),mul(HELLM,.6))
    return f
def gelb():
    k=flaechen(G,TIEF,hx('3d3022'))
    for n in('links','rechts'):                        # sparsam, wiederholt sich an der Wand
        f=k[n]; seite(f); verschluss(f,2); verschluss(f,11); gitter(f,5,8,4)
        tupfen(f,((0,13),(8,13),(13,9),(5,0))); tupfen(f,((2,11),(3,11),(11,8)),mul(G,.78))
    for n in('vorn','hinten'):
        f=k[n]; seite(f)
        (schatten(f,14),verschluss(f,7),verschluss(f,22)) if n=='vorn' else [scharnier(f,x) for x in(6,21)]
        gitter(f,3,8,4); gitter(f,23,8,4)              # Griffe wie an den Schmalseiten
        if n=='vorn':                                  # Mitte: Frachtschild und Schaltfeld, hinten frei
            S=hx('c4b68f'); f.r(11,8,5,3,S); f.r(11,10,5,1,mul(S,.8))
            f.r(12,9,3,1,mul(S,.5))
            f.r(17,8,3,3,METALL); f.r(18,9,1,1,ROT)
        tupfen(f,((0,13),(6,13),(15,13),(16,13),(29,8),(10,0),(24,0),(24,13)))
        tupfen(f,((11,2),(12,2),(25,1),(8,11),(21,7),(22,12),(14,12)),mul(G,.78))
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
    k['unten']=boden(); k['schloss']=[mul(HELLM,1.15),HELLM,METALL,HELLM]
    return k
if __name__=='__main__':
    os.makedirs(f'{OUT}/gelb16',exist_ok=True)
    for art,k in(('normal',gelb()),('trapped',falle(gelb()))):
        for h,i in bauen(k).items(): i.save(f'{OUT}/gelb16/{art}_{h}.png')
