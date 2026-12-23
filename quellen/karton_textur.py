import random
from PIL import Image
random.seed(11)
W=[(201,160,110),(198,157,107),(204,163,113)]
EDGE=(194,153,104); SEAM=(182,141,93); LI=(210,170,121)
TP=[(219,190,143),(216,186,139)]
HOLE=(70,47,27); HR=(181,139,91); INK=(92,72,54); IN2=(150,116,80)
im=Image.new('RGBA',(64,64),(0,0,0,0)); P=im.load()
def put(x,y,c): P[x,y]=c+(255,)
def base(x0,y0,w,h):
    for y in range(h):
        for x in range(w): put(x0+x,y0+y,W[0] if random.random()<.6 else random.choice(W))
def cap(x0,y0):
    base(x0,y0,16,16)
    for i in range(16):
        for a,b in((i,0),(i,15),(0,i),(15,i)): put(x0+a,y0+b,EDGE)
        for x in(6,7,8,9): put(x0+x,y0+i,random.choice(TP))
cap(16,0); cap(32,28)
for f in range(4):
    x0=16*f; front=f in(1,3)
    base(x0,16,16,8); base(x0,44,16,8)
    for y in list(range(16,24))+list(range(44,52)):
        put(x0,y,EDGE); put(x0+15,y,EDGE)
    for x in range(16): put(x0+x,16,LI); put(x0+x,23,SEAM); put(x0+x,51,EDGE)
    if front:
        for y in(16,17,18):
            for x in(6,7,8,9): put(x0+x,y,random.choice(TP))
        for y in(45,47,49):                       # Beschriftungsfeld: Kaestchen + Linie
            put(x0+3,y,INK)
            for x in range(5,13 if y<49 else 10): put(x0+x,y,IN2)
    else:
        for x in range(5,11): put(x0+x,20,HOLE); put(x0+x,19,SEAM); put(x0+x,21,LI)
        for x in(4,11): put(x0+x,20,HR)
im.save('karton.png')
b=Image.new('RGBA',(16,16)); random.seed(3)
for y in range(16):
    for x in range(16): b.putpixel((x,y),random.choice(W)+(255,))
b.save('particle.png')
# Vorschau
from PIL import ImageDraw
S=14; o=Image.new('RGB',(1240,560),(126,178,120)); d=ImageDraw.Draw(o)
def scene(cx,cy,lift,fx,fz):
    def pr(x,y,z): return(cx+(x-z)*S*.866,cy+(x+z)*S*.5-y*S)
    def face(u,v,w,h,fn,sh):
        for j in range(h):
            for i in range(w):
                c=im.getpixel((u+i,v+j))
                if c[3]: d.polygon([pr(*fn(i+a,j+b)) for a,b in((0,0),(1,0),(1,1),(0,1))],fill=tuple(int(k*sh) for k in c[:3]))
    if lift: d.polygon([pr(*p) for p in((0,8,0),(16,8,0),(16,8,16),(0,8,16))],fill=(60,40,22))
    face(fx*16,44,16,8,lambda i,j:(16,8-j,16-i),.62); face(fz*16,44,16,8,lambda i,j:(i,8-j,16),.8)
    face(fx*16,16,16,8,lambda i,j:(16,16-j+lift,16-i),.62); face(fz*16,16,16,8,lambda i,j:(i,16-j+lift,16),.8)
    face(16,0,16,16,lambda i,j:(i,16+lift,j),1)
scene(220,250,0,0,1); scene(630,250,6,0,1)
o.paste(im.resize((384,384),0).convert('RGB'),(846,90),im.resize((384,384),0)); o.save('prev.png')
