"""Item Frames zur gelben Vorratskiste: drei Paare (normal, leuchtend) im 16er-Raster, mit 3D-Schattierung.
Licht kommt von oben links: Rahmen erhaben, Innenflaeche vertieft.
Ring 2 der Rahmentextur ist die sichtbare Front, Ring 0 sind die Aussen- und Innenseiten."""
from PIL import Image
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
mul=lambda c,f:tuple(max(0,min(255,round(v*f))) for v in c)
def rahmen(kante,ecke,mitte=None,tiefe=.24):
    im=Image.new('RGBA',(16,16),mul(hx(kante),.8)+(255,))
    for i in range(2,14):
        for x,y,f in((i,2,1+tiefe),(2,i,1+tiefe*.6),(i,13,1-tiefe*1.25),(13,i,1-tiefe)):
            e=i in(2,3,12,13); c=hx(ecke if e else mitte if mitte and 6<=i<=9 else kante)
            im.putpixel((x,y),mul(c,f)+(255,))
    im.putpixel((13,2),mul(hx(ecke),1)+(255,)); im.putpixel((2,13),mul(hx(ecke),.92)+(255,))
    im.putpixel((2,2),mul(hx(ecke),1+tiefe*1.2)+(255,)); im.putpixel((13,13),mul(hx(ecke),1-tiefe*1.5)+(255,))
    return im
def flaeche(grund,ring=None):
    g=hx(grund); im=Image.new('RGBA',(16,16),mul(g,.9)+(255,))
    for y in range(3,13):
        for x in range(3,13):
            f=1.03-.01*(x+y-6)/2*.6
            if y==3 or x==3: f=.62 if y==3 else .72            # Schatten des Rahmens
            elif y==12 or x==12: f=1.2                          # Lichtkante unten rechts
            elif y==4 or x==4: f=.88                            # weicher Auslauf des Schattens
            c=g
            if ring and (x in(3,12) or y in(3,12)): c=hx(ring); f=.84 if y==3 or x==3 else 1.04
            im.putpixel((x,y),mul(c,f)+(255,))
    return im
DUNKEL='4b4844'
def kante(grund,licht='ffc766'):                       # schmale Lichtkante rund um die Innenflaeche
    im=flaeche(grund,licht)
    return im
def punkte(licht='ffd27d'):                            # kleine Lichtpunkte in den Rahmenecken
    im=rahmen(DUNKEL,DUNKEL)
    for x in(2,13):
        for y in(2,13): im.putpixel((x,y),hx(licht)+(255,))
    return im
def schein(grund,licht='ffd27d'):                      # Widerschein der Lichtpunkte auf der Innenflaeche
    im=flaeche(grund); l=hx(licht)
    for x in(3,12):
        for y in(3,12): im.putpixel((x,y),tuple((a+b)//2 for a,b in zip(hx(grund),l))+(255,))
    return im
FLAECHEN=[('A','Helle Fläche','a89f8e'),('B','Mittlere Fläche','7d766b')]
def satz(grund):
    """normal, leuchtend mit Lichtkante, leuchtend mit Lichtpunkten"""
    r=rahmen(DUNKEL,DUNKEL)
    return (r,flaeche(grund)),(r,kante(grund)),(punkte(),schein(grund))
def bauen(ziel):
    """schreibt Texturen und die vier Modelle (normal/leuchtend, mit und ohne Karte) nach ziel/assets"""
    import json, os
    T=f'{ziel}/assets/server/textures/block'; M=f'{ziel}/assets/minecraft/models/block'
    os.makedirs(T,exist_ok=True); os.makedirs(M,exist_ok=True)
    (r,innen),(_,licht),_=satz(FLAECHEN[0][2])
    r.save(f'{T}/item_frame_rahmen.png'); innen.save(f'{T}/item_frame_flaeche.png'); licht.save(f'{T}/item_frame_flaeche_leuchtend.png')
    for pre,back in(('','item_frame_flaeche'),('glow_','item_frame_flaeche_leuchtend')):
        for karte in('','_map'):
            m={'parent':f'minecraft:block/template_item_frame{karte}','textures':{'particle':'server:block/item_frame_rahmen','wood':'server:block/item_frame_rahmen','back':f'server:block/{back}'}}
            with open(f'{M}/{pre}item_frame{karte}.json','w') as d: json.dump(m,d,indent=2)
if __name__=='__main__':
    import os
    bauen(os.path.join(os.path.dirname(os.path.abspath(__file__)),'item_frame'))
