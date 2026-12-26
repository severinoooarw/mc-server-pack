"""Panzerkiste mit Kontrolllaempchen: Endfassung fuer die Doppelkiste."""
import os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from form import *
GRUEN,BERN,TUERK=hx('6fd08a'),hx('e0a045'),hx('6fb9c4')
def panzer():
    c=hx('868a8c'); k=form(c,'panzer'); tief=mul(c,.45)
    for n in('vorn','hinten','links','rechts'):
        f=k[n]; w=f.w
        f.r(w-5,2,1,1,GRUEN,True); f.r(w-3,2,1,1,BERN,True)            # Laempchen am Deckel
        lang=3 if w==14 else 6
        for y in(8,10): f.r(4,y,lang,1,mul(c,.7))                      # Lueftungsschlitze
        f.r(w-6,8,2,2,tief,True); f.r(w-6,8,2,1,TUERK,True)            # kleine Anzeige
    k['schloss'][1]=GRUEN
    return k
if __name__=='__main__':
    t=textur(panzer()); os.makedirs(f'{OUT}/panzer',exist_ok=True)
    for h in t: t[h].save(f'{OUT}/panzer/normal_{h}.png')
    ges=Image.new('RGB',(1780,1240),(52,41,28))
    ges.paste(wand(t,1100,640),(0,0)); ges.paste(render(t,680,640,38,24,0,.92,(52,41,28)),(1100,0))
    ges.paste(render(t,890,600,-28,24,0,.8,(52,41,28)),(0,640)); ges.paste(render(t,890,600,-20,32,80,.8,(52,41,28)),(890,640))
    ges.save(f'{OUT}/panzer_vorschau.png')
