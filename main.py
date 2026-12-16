"""Entry: draws the picture with a small pure-stdlib rasterizer
(no third-party packages, no network) and writes /output/entry.png."""
import os
import math, zlib, struct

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
# warm kitchen bg gradient bands
top=(250,214,165); bot=(238,164,110)
for i in range(64):
    t=i/63; c=tuple(int(top[k]+(bot[k]-top[k])*t) for k in range(3))
    cv.rect(0,i*16,1024,17,c)
# arched window left, shelf right
cv.rrect(70,90,250,340,110,(255,240,205))
cv.rrect(92,112,206,296,92,(173,216,220))
cv.circle(235,190,42,(255,226,130))
cv.poly([(92,408),(170,300),(235,360),(298,290),(298,408)],(140,190,165))
cv.line([(195,112),(195,408)],10,(255,240,205)); cv.line([(92,265),(298,265)],10,(255,240,205))
# shelf + jars right
cv.rrect(700,210,260,22,10,(150,95,60))
for x,c,h in [(725,(214,90,80),85),(800,(90,160,150),105),(880,(240,180,80),75)]:
    cv.rrect(x,210-h,58,h,12,c); cv.rrect(x+6,196-h,46,18,8,(120,75,50))
# hanging lamp
cv.line([(512,0),(512,80)],8,(90,60,45))
cv.poly([(452,150),(572,150),(535,78),(489,78)],(214,90,80))
cv.circle(512,158,20,(255,230,150))
# floor / counter
cv.rect(0,800,1024,224,(176,110,70))
cv.rect(0,800,1024,26,(205,140,90))
for x in range(0,1024,128): cv.line([(x,826),(x-40,1024)],5,(150,92,58))
# flour sack tipped left
cv.poly([(150,800),(300,800),(285,690),(190,655),(150,720)],(240,230,210))
cv.ellipse(222,672,62,26,(255,252,245),rot=-0.25)
cv.blob(330,795,55,(255,252,245),seed=3)
cv.blob(180,815,45,(255,252,245),seed=4)
# mixing bowl right
cv.poly([(720,730),(920,730),(880,815),(760,815)],(90,160,150))
cv.ellipse(820,730,100,24,(70,130,122))
cv.ellipse(820,726,84,18,(255,248,235))
cv.line([(870,720),(940,640)],16,(150,95,60))
cv.blob(760,820,40,(255,252,245),seed=5)

INK=(70,48,40)
# robot legs/feet
cv.rrect(452,742,44,70,16,(90,120,130)); cv.rrect(528,742,44,70,16,(90,120,130))
cv.ellipse(468,822,52,20,(70,95,105)); cv.ellipse(556,822,52,20,(70,95,105))
# body
cv.rrect(405,520,214,245,70,(120,190,185))
cv.rrect(405,520,214,245,70,(120,190,185))
# apron
cv.poly([(452,545),(572,545),(600,750),(424,750)],(255,246,230))
cv.line([(452,545),(512,600),(572,545)],10,(230,120,100))
cv.rrect(478,665,68,52,10,(245,225,200))
# flour dust on apron
for (x,y,r,s) in [(470,610,26,11),(555,640,30,12),(505,715,24,13),(575,720,18,14)]:
    cv.blob(x,y,r,(255,255,255),seed=s)
# arms raised holding board (behind board, over body)
cv.line([(420,575),(325,450),(298,352)],44,(120,190,185))
cv.line([(604,575),(700,450),(728,352)],44,(120,190,185))
cv.circle(298,350,30,(90,120,130)); cv.circle(728,350,30,(90,120,130))
# head
cv.rrect(408,300,208,205,80,(245,238,225))
# ears / antenna
cv.circle(402,405,26,(214,90,80)); cv.circle(622,405,26,(214,90,80))
cv.line([(512,300),(512,248)],10,(90,120,130)); cv.circle(512,238,18,(255,200,80))
# face screen
cv.rrect(438,335,148,130,55,(52,64,78))
# eyes: left wide glowing, right squinting arc (proud)
cv.circle(482,392,17,(140,240,220)); cv.circle(488,386,6,(255,255,255))
cv.arc(545,398,20,14,math.pi*1.08,math.pi*1.92,9,(140,240,220))
# proud smile + cheeks
cv.arc(512,418,26,18,math.pi*0.15,math.pi*0.85,8,(140,240,220))
cv.ellipse(462,428,14,8,(240,150,140)); cv.ellipse(562,428,14,8,(240,150,140))
# flour dust on face/head
for (x,y,r,s) in [(455,320,30,21),(575,330,26,22),(512,300,22,23),(430,470,24,24),(600,465,20,25)]:
    cv.blob(x,y,r,(255,255,255),seed=s)
cv.blob(470,355,16,(255,255,255),seed=26)
# board held high
cv.rrect(255,305,515,34,16,(190,130,80))
cv.rrect(255,305,515,12,6,(215,160,105))
# lopsided loaf leaning right, sagging
cv.ellipse(535,252,205,88,(222,160,90),rot=0.10)
cv.ellipse(425,222,118,66,(235,180,105),rot=-0.14)
cv.ellipse(665,285,100,58,(205,140,75),rot=0.42)  # sagging droop
# scoring slashes
for (x,y) in [(415,205),(500,192),(585,208)]:
    cv.arc(x,y,34,16,math.pi*1.15,math.pi*1.85,10,(255,240,210))
# flour dust on loaf
for (x,y,r,s) in [(465,218,26,31),(570,230,22,32),(655,262,18,33)]:
    cv.blob(x,y,r,(255,250,238),seed=s)
# flour cloud puffs around
for (x,y,r,s) in [(250,300,42,41),(790,285,48,42),(330,180,34,43),(700,165,38,44),(512,140,30,45)]:
    cv.blob(x,y,r,(255,252,246),seed=s)
# sparkles of pride
for (x,y) in [(205,470),(825,455),(760,120),(265,120)]:
    cv.poly([(x,y-26),(x+7,y-7),(x+26,y),(x+7,y+7),(x,y+26),(x-7,y+7),(x-26,y),(x-7,y-7)],(255,205,85))
# scattered flour dots floor
import random; rnd=random.Random(7)
for i in range(60):
    cv.circle(rnd.uniform(60,964),rnd.uniform(835,990),rnd.uniform(3,9),(255,250,240))

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
size = cv.save(output_path)
print(f"Wrote {output_path}: 1024x1024 PNG, {size} bytes")
