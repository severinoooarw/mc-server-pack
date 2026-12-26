"""Ruhigere Varianten der Rebellen-Fracht, Vorschau als Lagerwand 9x5 (Schmalseiten sichtbar)."""
import os, random, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kiste import *
def ruhig(P,seam,kante,griff,akzent,innen,schloss,art):
    k=flaechen(P,seam,innen)
    for n in('vorn','hinten','links','rechts'):
        f=k[n]; w=f.w
        f.r(0,0,w,14,P); f.r(0,0,w,1,mul(P,1.07)); f.r(0,13,w,1,kante)
        f.r(0,1,1,13,kante); f.r(w-1,1,1,13,kante)
        f.r(0,4,w,1,seam)
        if w==14:
            if art=='hell': f.r(5,8,4,1,griff); f.r(5,9,4,1,mul(P,1.06)); f.r(10,2,2,1,akzent)
            if art=='dunkel': f.r(5,8,4,1,griff); f.r(4,2,6,1,akzent)
            if art=='holz':
                f.r(1,8,12,1,mul(P,.93)); f.r(6,3,2,3,griff); f.r(6,3,2,1,mul(griff,1.2)); f.r(6,5,2,1,mul(griff,.7))
        else:
            if art=='hell': f.r(25,2,2,1,akzent)
            if art=='dunkel': f.r(4,2,7,1,akzent); f.r(19,2,7,1,akzent)
            if art=='holz': f.r(1,8,28,1,mul(P,.93))
    f=k['oben']; f.r(0,0,30,14,P); f.r(0,0,30,1,kante); f.r(0,13,30,1,kante); f.r(0,0,1,14,kante); f.r(29,0,1,14,kante)
    if art=='holz':
        for y in(4,9): f.r(1,y,28,1,mul(P,.93))
    else: f.r(3,3,24,1,mul(P,.94)); f.r(3,10,24,1,mul(P,.94)); f.r(3,3,1,8,mul(P,.94)); f.r(26,3,1,8,mul(P,.94))
    k['unten']=Flaeche(30,14,mul(P,.8))
    k['schloss']=[schloss]*3+[mul(schloss,.75)]
    return k
H=hx('b9bcba'); D=hx('41464d'); W=hx('6b563c')
VAR=[('1','Reduziert',lambda:ruhig(H,mul(H,.74),mul(H,.87),mul(H,.6),hx('a8483a'),hx('6f7271'),hx('8d9092'),'hell')),
 ('2','Dunkel',lambda:ruhig(D,mul(D,.68),mul(D,.86),mul(D,.55),hx('8e3a30'),hx('2c3035'),hx('6a7079'),'dunkel')),
 ('3','Holznah',lambda:ruhig(W,mul(W,.7),mul(W,.86),hx('85898c'),W,hx('3d3225'),hx('85898c'),'holz'))]
def textur(k):
    rnd=random.Random(7)
    for f in k.values():
        if isinstance(f,Flaeche): f.rauschen(rnd,.03)
    return bauen(k)
def wand(t,W=1100,H=640):
    S=2; im=Image.new('RGB',(W*S,H*S),(52,41,28)); d=ImageDraw.Draw(im)
    dist=95; fok=W*S*.6
    def proj(p,cx,cy):                               # Blick entlang +x, rechts = +z
        x,y,z=p; tiefe=x+15+dist
        return W*S/2+(z-8+cx)*fok/tiefe, H*S/2-(y-7+cy)*fok/tiefe
    pos=sorted(((c*16,r*16) for c in range(-4,5) for r in range(-2,3)),key=lambda q:-(q[0]**2+q[1]**2))
    for cx,cy in pos:
        for h in('left','right'):
            for tl,box,u,v in boxen(h):
                if tl=='schloss': continue
                for n,fc in seiten(box,u,v).items():
                    q=[proj(c,cx,cy) for c in fc[0]]
                    if sum(q[i][0]*q[(i+1)%4][1]-q[(i+1)%4][0]*q[i][1] for i in range(4))>=0: continue
                    if n=='rechts' or (tl=='basis' and n=='oben') or (tl=='deckel' and n=='unten'): continue
                    li={'links':.95,'oben':.85,'unten':.3}.get(n,.35)
                    for px,py,s,r,ds,dr,ec in texel(fc):
                        c=t[h].getpixel((px,py))
                        if c[3]: d.polygon([proj(ort(ec,a,b),cx,cy) for a,b in((s,r),(s+ds,r),(s+ds,r+dr),(s,r+dr))],fill=mul(c[:3],li))
    return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    alt={h:Image.open(f'{OUT}/B/normal_{h}.png').convert('RGBA') for h in HAELFTEN}
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
    ges=Image.new('RGB',(2220,1420),(24,24,26)); dr=ImageDraw.Draw(ges)
    for i,(b,name,fn) in enumerate([('','Jetzt im Paket',None)]+VAR):
        t=textur(fn()) if fn else alt
        if fn:
            os.makedirs(f'{OUT}/ruhig_{b}',exist_ok=True)
            for h in t: t[h].save(f'{OUT}/ruhig_{b}/normal_{h}.png')
        x,y=(i%2)*1120,(i//2)*710
        ges.paste(wand(t),(x,y+60)); dr.text((x+20,y+12),f'{b}  {name}'.strip(),font=F,fill=(255,255,255))
    ges.save(f'{OUT}/ruhig_wand.png')
