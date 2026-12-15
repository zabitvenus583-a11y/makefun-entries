"""Entry: draws the picture with a small pure-stdlib rasterizer
(no third-party packages, no network) and writes /output/entry.png."""
import os
import math, random, zlib, struct

SS=2; W=1024; H=1024
class Canvas:
    def __init__(self):
        self.w=W*SS; self.h=H*SS
        self.buf=bytearray(self.w*self.h*3)
    def _span(self,y,x0,x1,c):
        if y<0 or y>=self.h: return
        x0=max(0,x0); x1=min(self.w-1,x1)
        if x1<x0: return
        i=(y*self.w+x0)*3
        self.buf[i:i+(x1-x0+1)*3]=bytes(c)*(x1-x0+1)
    def poly(self,pts,c):
        p=[(x*SS,y*SS) for x,y in pts]
        ys=[q[1] for q in p]; y0=max(0,int(min(ys))); y1=min(self.h-1,int(max(ys)))
        n=len(p)
        for y in range(y0,y1+1):
            yc=y+0.5; xs=[]
            for i in range(n):
                x1,y1e=p[i]; x2,y2e=p[(i+1)%n]
                if (y1e<=yc<y2e) or (y2e<=yc<y1e):
                    xs.append(x1+(yc-y1e)*(x2-x1)/(y2e-y1e))
            xs.sort()
            for i in range(0,len(xs)-1,2):
                self._span(y,int(math.ceil(xs[i]-0.5)),int(math.floor(xs[i+1]-0.5)),c)
    def ellipse(self,cx,cy,rx,ry,c,rot=0,seg=72):
        pts=[]
        cr,sr=math.cos(rot),math.sin(rot)
        for i in range(seg):
            a=2*math.pi*i/seg; ex,ey=rx*math.cos(a),ry*math.sin(a)
            pts.append((cx+ex*cr-ey*sr,cy+ex*sr+ey*cr))
        self.poly(pts,c)
    def circle(self,cx,cy,r,c): self.ellipse(cx,cy,r,r,c,seg=56)
    def rect(self,x,y,w,h,c): self.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)
    def rrect(self,x,y,w,h,r,c):
        self.rect(x+r,y,w-2*r,h,c); self.rect(x,y+r,w,h-2*r,c)
        for cx,cy in [(x+r,y+r),(x+w-r,y+r),(x+r,y+h-r),(x+w-r,y+h-r)]:
            self.circle(cx,cy,r,c)
    def line(self,pts,width,c):
        r=width/2
        for i in range(len(pts)-1):
            (x1,y1),(x2,y2)=pts[i],pts[i+1]
            d=math.hypot(x2-x1,y2-y1); steps=max(1,int(d/2))
            for s in range(steps+1):
                self.circle(x1+(x2-x1)*s/steps,y1+(y2-y1)*s/steps,r,c)
    def arc(self,cx,cy,rx,ry,a0,a1,width,c):
        pts=[]; steps=40
        for i in range(steps+1):
            a=a0+(a1-a0)*i/steps
            pts.append((cx+rx*math.cos(a),cy+ry*math.sin(a)))
        self.line(pts,width,c)
    def blob(self,cx,cy,r,c,seed=1):
        # cloud of circles
        import random; rnd=random.Random(seed)
        for i in range(9):
            a=rnd.uniform(0,6.283); d=rnd.uniform(0,r*0.55)
            self.circle(cx+d*math.cos(a),cy+d*math.sin(a)*0.7,r*rnd.uniform(0.42,0.62),c)
        self.circle(cx,cy,r*0.62,c)
    def save(self,path):
        # downscale SSxSS box
        out=bytearray(W*H*3); buf=self.buf; sw=self.w
        for y in range(H):
            r0=(y*SS)*sw*3; r1=r0+sw*3; o=y*W*3
            for x in range(W):
                i=r0+x*SS*3; j=r1+x*SS*3
                out[o]= (buf[i]+buf[i+3]+buf[j]+buf[j+3])>>2
                out[o+1]=(buf[i+1]+buf[i+4]+buf[j+1]+buf[j+4])>>2
                out[o+2]=(buf[i+2]+buf[i+5]+buf[j+2]+buf[j+5])>>2
                o+=3
        raw=b"".join(b"\x00"+bytes(out[y*W*3:(y+1)*W*3]) for y in range(H))
        def chunk(t,data):
            return struct.pack(">I",len(data))+t+data+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
        png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b"")
        with open(path,"wb") as f: f.write(png)
        return len(png)


cv=Canvas()
INK=(58,42,36)
# wall + floor
cv.rect(0,0,1024,760,(246,232,205))
cv.rect(0,760,1024,264,(196,150,105))
for x in range(-200,1200,170): cv.line([(x,760),(x-90,1024)],6,(175,130,88))
# picture frame crooked (aftermath)
cv.poly([(760,95),(945,125),(925,285),(742,252)],(150,95,60))
cv.poly([(778,118),(925,142),(910,262),(762,238)],(173,216,220))
cv.circle(880,175,26,(255,226,130))
# rug
cv.ellipse(512,905,430,95,(214,120,105))
cv.ellipse(512,905,350,72,(232,160,140))
# sofa back
cv.rrect(110,300,804,330,80,(62,140,140))
cv.rrect(110,300,804,330,80,(62,140,140))
# back cushions (side ones intact, middle burst)
cv.rrect(150,335,215,250,45,(78,160,158))
cv.rrect(660,335,215,250,45,(78,160,158))
# burst middle back cushion: torn fabric flaps
cv.poly([(385,345),(640,345),(640,585),(385,585)],(70,150,148))
cv.poly([(385,345),(512,470),(400,585),(385,585)],(52,120,120))
cv.poly([(640,345),(512,470),(625,585),(640,585)],(52,120,120))
cv.blob(512,430,95,(255,252,246),seed=51)
cv.blob(450,500,70,(255,252,246),seed=52)
cv.blob(580,505,72,(255,252,246),seed=53)
# seat base
cv.rrect(95,565,834,190,55,(56,128,128))
# exploded seat cushion center: jagged hole + fluff mound
cv.poly([(330,600),(420,565),(512,600),(610,562),(700,605),(660,700),(512,735),(365,700)],(44,105,105))
cv.blob(512,640,130,(255,252,246),seed=61)
cv.blob(400,665,85,(255,252,246),seed=62)
cv.blob(625,665,88,(255,252,246),seed=63)
# armrests
cv.rrect(70,470,130,300,55,(62,140,140))
cv.rrect(824,470,130,300,55,(62,140,140))
cv.ellipse(135,478,62,34,(78,160,158)); cv.ellipse(889,478,62,34,(78,160,158))
# sofa feet
cv.rrect(150,745,34,55,8,(110,70,45)); cv.rrect(840,745,34,55,8,(110,70,45))
# fluff drifts on floor / sofa
for (x,y,r,s) in [(210,800,55,71),(820,805,60,72),(512,845,70,73),(300,880,45,74),(730,885,48,75),(160,620,38,76),(865,625,40,77)]:
    cv.blob(x,y,r,(255,252,246),seed=s)

GOLD=(232,170,85); GOLD_D=(205,140,62); CREAM=(250,220,170)
# tail wagging out side
cv.line([(630,690),(735,680),(800,640)],56,GOLD)
cv.blob(805,635,38,CREAM,seed=81)
# body sitting proudly center
cv.ellipse(512,615,150,140,GOLD)
cv.ellipse(512,660,105,100,CREAM)
# haunches + front legs straight, paws planted in fluff
cv.ellipse(395,700,72,58,GOLD_D); cv.ellipse(630,700,72,58,GOLD_D)
cv.rrect(448,620,46,130,22,GOLD); cv.rrect(530,620,46,130,22,GOLD)
cv.ellipse(468,758,48,24,CREAM); cv.ellipse(556,758,48,24,CREAM)
for x in (468,556):
    for dx in (-18,0,18): cv.line([(x+dx,745),(x+dx,762)],5,GOLD_D)
# head held high
cv.ellipse(512,425,128,112,GOLD)
# ears floppy
cv.ellipse(398,445,48,95,GOLD_D,rot=0.25)
cv.ellipse(626,445,48,95,GOLD_D,rot=-0.25)
# muzzle
cv.ellipse(512,478,72,52,CREAM)
cv.ellipse(512,452,30,21,INK)  # nose
cv.line([(512,472),(512,492)],6,INK)
cv.arc(488,488,24,16,math.pi*0.1,math.pi*0.9,6,INK)   # smug half-smile left
cv.arc(536,488,24,16,math.pi*0.1,math.pi*0.9,6,INK)
# eyes: calm side-glance denial (looking away)
for cx in (462,562):
    cv.ellipse(cx,415,25,27,(255,255,255))
    cv.circle(cx+11,412,11,INK)      # pupils shifted right = looking away
    cv.circle(cx+15,408,4,(255,255,255))
    cv.arc(cx,392,28,14,math.pi*1.15,math.pi*1.85,7,GOLD_D)  # raised brow
# fluff on head + ear (evidence)
cv.blob(512,322,42,(255,252,246),seed=91)
cv.blob(618,385,30,(255,252,246),seed=92)
cv.blob(430,700,36,(255,252,246),seed=93)
# flying fluff bits
rnd=random.Random(9)
for i in range(46):
    x=rnd.uniform(90,934); y=rnd.uniform(180,760)
    if 380<x<645 and 300<y<560: continue
    cv.blob(x,y,rnd.uniform(10,24),(255,252,246),seed=100+i)

# torn cushion flaps + stuffing spilling over seat front edge
cv.poly([(300,640),(395,700),(330,760),(275,705)],(52,120,120))
cv.poly([(724,640),(630,700),(695,760),(750,705)],(52,120,120))
for (x,y,r,s) in [(512,770,62,201),(395,755,52,202),(632,758,54,203),(300,730,42,204),(725,732,44,205)]:
    cv.blob(x,y,r,(255,252,246),seed=s)
cv.blob(512,700,40,(255,252,246),seed=206)

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
size = cv.save(output_path)
print(f"Wrote {output_path}: 1024x1024 PNG, {size} bytes")
