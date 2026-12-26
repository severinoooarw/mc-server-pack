"""Runde 3: ruhige Kisten mit Form (Schattierung, Fasen, vertiefte Flaechen)."""
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ruhig import *
def koerper(f,x,y,w,h,c,oben=1.14,unten=.86):        # gewoelbter Block: Verlauf, Fasen, abgeschraegte Ecken
    for j in range(h):
        q=j/max(1,h-1); f.r(x,y+j,w,1,mul(c,1.04-.1*q))
    f.r(x,y,w,1,mul(c,oben)); f.r(x,y+h-1,w,1,mul(c,unten))
    for j in range(1,h-1): f.r(x,y+j,1,1,mul(c,1.0-.06*j/h)); f.r(x+w-1,y+j,1,1,mul(c,.9-.06*j/h))
    for a,b,k in((x,y,.92),(x+w-1,y,.88),(x,y+h-1,.74),(x+w-1,y+h-1,.7)): f.r(a,b,1,1,mul(c,k))
def mulde(f,x,y,w,h,c):                             # vertiefte Platte: oben Schatten, unten Lichtkante
    for j in range(h): f.r(x,y+j,w,1,mul(c,.84+.1*j/max(1,h-1)))
    f.r(x,y,w,1,mul(c,.68)); f.r(x,y+1,1,h-1,mul(c,.76)); f.r(x+w-1,y+1,1,h-1,mul(c,1.02)); f.r(x,y+h-1,w,1,mul(c,1.12))
def form(c,art,licht=None):
    fuge=mul(c,.5); k=flaechen(c,fuge,mul(c,.55))
    for n in('vorn','hinten','links','rechts'):
        f=k[n]; w=f.w
        koerper(f,0,0,w,4,c); f.r(0,4,w,1,fuge); koerper(f,0,5,w,9,c)
        if art=='panzer': mulde(f,3,6,w-6,6,c)
        if art=='rillen':
            for x in range(1,w-1):
                q=(1.1,1.0,.84)[(x-1)%3]
                for y in(*range(1,3),*range(6,12)): f.r(x,y,1,1,mul(c,q*(1.03-.08*(y%5)/5)))
            for x in(0,w-1): f.r(x,1,1,2,mul(c,.95)); f.r(x,6,1,7,mul(c,.92))
        if art=='licht':
            f.r(2,4,w-4,1,licht,True)
            f.r(2,3,w-4,1,mul(c,1.0)); f.r(2,5,w-4,1,mul(c,1.22))
            mulde(f,2,11,w-4,2,mul(c,.98))
    f=k['oben']; koerper(f,0,0,30,14,c,1.08,1.1)
    if art=='rillen':
        for x in range(1,29): f.r(x,1,1,12,mul(c,(1.1,1.0,.86)[(x-1)%3]))
    else: mulde(f,3,3,24,8,c)
    k['unten']=Flaeche(30,14,mul(c,.7))
    s=mul(c,1.12); k['schloss']=[licht]*3+[s] if licht else [s,mul(c,1.0),mul(c,.9),mul(c,.75)]
    return k
VAR=[('a','Panzerkiste',lambda:form(hx('868a8c'),'panzer')),
     ('b','Frachtcontainer',lambda:form(hx('8c8171'),'rillen')),
     ('c','Leuchtkante',lambda:form(hx('565b62'),'licht',hx('bfe9ee')))]
if __name__=='__main__':
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
    ges=Image.new('RGB',(1780,1980),(24,24,26)); dr=ImageDraw.Draw(ges)
    for i,(b,name,fn) in enumerate(VAR):
        t=textur(fn()); os.makedirs(f'{OUT}/form_{b}',exist_ok=True)
        for h in t: t[h].save(f'{OUT}/form_{b}/normal_{h}.png')
        y=i*660; ges.paste(wand(t,1000,590),(0,y+60)); ges.paste(render(t,760,590,38,24,0,.88,(52,41,28)),(1020,y+60))
        dr.text((20,y+12),f'{b}  {name}',font=F,fill=(255,255,255))
    ges.save(f'{OUT}/form_wand.png')
