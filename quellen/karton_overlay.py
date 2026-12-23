import random
from PIL import Image, ImageDraw
W=[(201,160,110),(198,157,107),(204,163,113)]
ICON={
'pfeile':["..#.....#..",".###...###.","#####.#####","..#.....#..","..#.....#..","..#.....#..","..#.....#..","...........","###########"],
'glas':["#######","#.....#","#######",".#####.","..###..","...#...","...#...","...#...",".#####."],
'schirm':["....#....","..#####..",".#######.","#########","#.#.#.#.#","....#....","....#....","..#.#....","..###...."]}
def make(named,fn,deco=0):
    random.seed(5)
    im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im); P=im.load(); Y=71
    d.rectangle([0,0,175,165],fill=(0,0,0,255))
    for y in range(1,Y):
        for x in range(1,175):
            bx,by=x//3,y//3; random.seed(bx*977+by*31); r=random.random()
            P[x,y]=(W[0] if r<.7 else W[1] if r<.85 else W[2])+(255,)
    d.rectangle([1,1,174,2],fill=(222,184,137)); d.rectangle([1,1,2,Y-1],fill=(222,184,137))
    d.rectangle([173,3,174,Y-1],fill=(163,122,76))
    # Klebeband
    if named!='A': d.rectangle([77,1,98,16],fill=(221,193,146)); d.line([77,1,77,16],fill=(205,175,127)); d.line([98,1,98,16],fill=(205,175,127))
    INK=(112,78,46,255)
    def icon(n,x0,y0,c):
        for j,r in enumerate(ICON[n]):
            for i,ch in enumerate(r):
                if ch=='#': P[x0+i,y0+j]=c
    L={'H':['##..##']*3+['######']*2+['##..##']*3,
       'O':['.####.','######','##..##','##..##','##..##','##..##','######','.####.'],
       'B':['#####.','##..##','##..##','#####.','#####.','##..##','##..##','#####.'],
       'S':['.#####','##....','##....','#####.','.#####','....##','....##','#####.']}
    def word(x,y,c):
        for ch in 'HOBBS':
            for j,r in enumerate(L[ch]):
                for i,p in enumerate(r):
                    if p=='#': P[x+i,y+j]=c
            x+=7
    BOX=['.########.','##########','#...##...#','#...##...#','#........#','#........#','#........#','##########']
    def box(x,y,c):
        for j,r in enumerate(BOX):
            for i,p in enumerate(r):
                if p=='#': P[x+i,y+j]=c
    L['K']=['##..##','##.##.','####..','###...','###...','####..','##.##.','##..##']
    L['L']=['##....']*6+['######']*2
    L['Ö']=['##..##','......','.####.','######','##..##','##..##','######','.####.']
    L['I']=['##']*8
    L['T']=['######']*2+['..##..']*6
    L['A']=['.####.','######','##..##','##..##','######','######','##..##','##..##']
    def wort(t,x,y,c):
        for ch in t:
            for j,r in enumerate(L[ch]):
                for i,p in enumerate(r):
                    if p=='#': P[x+i,y+j]=c
            x+=len(L[ch][0])+1
    def block(x,y):           # kleiner Erdblock mit Gras
        for j in range(8):
            for i in range(8):
                g=j<2 or (j==2 and i in(0,1,3,6)) or (j==3 and i in(1,6))
                c=((112,178,72) if (i+j)%3 else (92,154,58)) if g else ((134,96,67) if (i*3+j*5)%7 else (108,76,52))
                P[x+i,y+j]=c+(255,)
    def sticker(bg,hi):
        d.rectangle([118,3,169,14],fill=bg); d.line([118,3,169,3],fill=hi); d.line([119,15,169,15],fill=(163,122,76))
    CR=(240,230,206,255)
    if deco==6: sticker((58,58,66),(84,84,94)); block(121,5); wort('BLÖKK',132,5,CR)
    if deco==7:
        for j in range(8):
            for i in range(8):
                if j in(0,7) or i in(0,7) or j==2 or (j==3 and i in(2,5)): P[121+i,5+j]=INK
        wort('BLÖKK',132,5,INK)
    if deco==8: sticker((166,70,48),(194,98,72)); block(122,5); wort('KISTA',133,5,CR)
    if deco==4: box(120,5,INK); word(133,5,INK)
    if deco==5:
        d.rectangle([116,3,169,14],fill=(52,98,74)); d.line([117,15,169,15],fill=(163,122,76)); d.line([116,3,169,3],fill=(76,126,98))
        C=(240,230,206,255); box(119,5,C); word(132,5,C)
    if deco==1:                          # aufgedruckte Kartonsymbole
        icon('glas',129,4,INK); icon('schirm',141,4,INK); icon('pfeile',155,4,INK)
    if deco==2:                          # grosses Griffloch mit Tiefe
        X0,X1=124,165
        d.rectangle([X0+2,4,X1-2,13],fill=(178,137,89)); d.rectangle([X0,6,X1,11],fill=(178,137,89)); d.rectangle([X0+1,5,X1-1,12],fill=(178,137,89))
        d.rectangle([X0+3,5,X1-3,12],fill=(62,41,23)); d.rectangle([X0+1,7,X1-1,10],fill=(62,41,23)); d.rectangle([X0+2,6,X1-2,11],fill=(62,41,23))
        d.line([X0+3,5,X1-3,5],fill=(40,26,14)); d.line([X0+3,12,X1-3,12],fill=(112,80,48)); d.line([X0+3,14,X1-3,14],fill=(222,184,137))
    if deco==3:                          # roter Aufkleber "zerbrechlich"
        d.rectangle([126,3,167,14],fill=(186,58,48)); d.line([127,15,167,15],fill=(163,122,76)); d.line([126,3,167,3],fill=(208,86,72))
        icon('glas',129,5,(250,240,228,255)); icon('schirm',142,5,(250,240,228,255)); icon('pfeile',155,5,(250,240,228,255))
    def slot(x,y,bg,lo,hi):
        d.rectangle([x,y,x+17,y+17],fill=bg); d.line([x,y,x+16,y],fill=lo); d.line([x,y,x,y+16],fill=lo)
        d.line([x+1,y+17,x+17,y+17],fill=hi); d.line([x+17,y+1,x+17,y+17],fill=hi)
    # Inventarteil
    d.rectangle([1,Y+1,174,164],fill=(198,198,198)); d.line([1,Y,174,Y],fill=(92,66,40))
    d.rectangle([1,Y+1,2,163],fill=(255,255,255)); d.rectangle([173,Y+2,174,164],fill=(85,85,85)); d.rectangle([3,163,174,164],fill=(85,85,85))
    for r in range(3):
        for c in range(9):
            slot(7+18*c,17+18*r,(168,127,82),(112,80,48),(222,184,137)); slot(7+18*c,83+18*r,(139,139,139),(55,55,55),(255,255,255))
    for c in range(9): slot(7+18*c,141,(139,139,139),(55,55,55),(255,255,255))
    if named=='A':      # direkt auf den Karton gedruckt: Schreiblinie, kein Kleber
        pass
    if named=='B':      # Malerkreppband mit gerissenen Enden
        for y in range(4,15):
            l=4+[1,0,2,1,0,1,2,0,1,2,1][y-4]; r=112-[0,2,1,0,1,2,0,1,2,0,1][y-4]
            for x in range(l,r): P[x,y]=((236,220,178) if (x+y)%7 else (229,212,168))+(255,)
        for x in range(6,111): P[x,15]=(172,131,84,255)
    if named=='C':      # schlichtes Papieretikett, runde Ecken
        d.rectangle([5,4,111,14],fill=(238,226,202))
        for x in range(6,111): P[x,15]=(172,131,84,255); P[x,4]=(247,238,219,255)
        for x,y in((5,4),(111,4),(5,14),(111,14)): P[x,y]=W[0]+(255,)
    for x,y in((0,0),(1,0),(0,1),(175,0),(174,0),(175,1),(0,165),(1,165),(0,164),(175,165),(174,165),(175,164)): P[x,y]=(0,0,0,0)
    for x,y in((1,1),(174,1),(1,164),(174,164)): P[x,y]=(0,0,0,255)
    im.save(fn)

if __name__=='__main__':
    F=Image.open('assets/minecraft/textures/font/ascii.png').convert('RGBA')
    def text(im,x,y,t,scale=1):
        for ch in t:
            if ch==' ': x+=4; continue
            c=ord(ch); g=F.crop((c%16*8,c//16*8,c%16*8+8,c//16*8+8)); w=g.getbbox()[2]
            for j in range(8):
                for i in range(w):
                    if g.getpixel((i,j))[3]: im.putpixel((x+i,y+j),(64,64,64,255))
            x+=w+1
    o=Image.new('RGB',(1610,340),(60,90,60))
    for k in(6,7,8):
        for r,v in enumerate((False,'B')):
            make(v,f'd{k}_{v}.png',k); im=Image.open(f'd{k}_{v}.png').crop((0,0,176,54))
            if v: text(im,8,6,'Redstone Kram')
            im=im.resize((528,162),0); o.paste(im,((k-6)*538+4,r*170+4),im)
    o.save('marke_prev.png')
