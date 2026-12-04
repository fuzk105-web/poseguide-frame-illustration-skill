"""Raster drawing primitives only. No reusable completed artwork or actors."""
import math
import numpy as np
from PIL import Image,ImageDraw

def rgba(c):
    if isinstance(c,tuple): return c if len(c)==4 else (*c,255)
    c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))+(255,)

class Surface:
    def __init__(self,w=512,h=768,scale=2):
        self.w,self.h,self.s=w,h,scale
        self.im=Image.new('RGBA',(int(w*scale),int(h*scale)),(0,0,0,0))
        self.d=ImageDraw.Draw(self.im)
    def polygon(self,pts,fill,stroke=None,sw=1):
        p=[(x*self.s,y*self.s) for x,y in pts]
        if fill:self.d.polygon(p,fill=rgba(fill))
        if stroke:self.d.line(p+[p[0]],fill=rgba(stroke),width=max(1,round(sw*self.s)),joint='curve')
    def line(self,pts,color,sw=1):
        p=[(x*self.s,y*self.s) for x,y in pts]
        self.d.line(p,fill=rgba(color),width=max(1,round(sw*self.s)),joint='curve')
        r=sw*self.s/2
        for x,y in (p[0],p[-1]):self.d.ellipse((x-r,y-r,x+r,y+r),fill=rgba(color))
    def ellipse(self,x,y,rx,ry,fill,stroke=None,sw=1):
        box=((x-rx)*self.s,(y-ry)*self.s,(x+rx)*self.s,(y+ry)*self.s)
        self.d.ellipse(box,fill=rgba(fill) if fill else None,outline=rgba(stroke) if stroke else None,width=max(1,round(sw*self.s)))
    def path(self,commands,fill=None,stroke=None,sw=1,transform=None):
        p=[];parts=[];cur=(0,0)
        for cmd in commands:
            if cmd[0]=='M':
                if p:parts.append(p)
                cur=cmd[1:3];p=[cur]
            elif cmd[0]=='L':cur=cmd[1:3];p.append(cur)
            elif cmd[0]=='C':
                a,b,c=np.array(cur),np.array(cmd[1:3]),np.array(cmd[3:5]);end=np.array(cmd[5:7])
                steps=max(10,int((np.linalg.norm(b-a)+np.linalg.norm(c-b)+np.linalg.norm(end-c))/3))
                for t in np.linspace(0,1,steps)[1:]:p.append(tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*end))
                cur=tuple(end)
            elif cmd[0]=='Z':p.append(p[0])
        if p:parts.append(p)
        rendered=[]
        for part in parts:
            if len(part)<2:continue
            if transform:part=[transform(x,y) for x,y in part]
            if fill:self.polygon(part,fill,stroke,sw)
            elif stroke:self.line(part,stroke,sw)
            rendered.extend(part)
        return rendered
    def composite(self,other):
        self.im.alpha_composite(other.im);self.d=ImageDraw.Draw(self.im)
    def finish(self,longedge=960,paint=False,seed=31):
        im=self.im
        if paint:
            a=np.array(im).astype(np.float32)
            rng=np.random.default_rng(seed)
            grain=rng.normal(0,1.4,a.shape[:2])
            blot=rng.normal(0,1,(max(2,a.shape[0]//18),max(2,a.shape[1]//18))).astype(np.float32)
            blot=np.asarray(Image.fromarray(blot).resize((a.shape[1],a.shape[0]),Image.Resampling.BICUBIC))*2.8
            a[:,:,:3]=np.clip(a[:,:,:3]+(grain+blot)[:,:,None],0,255)
            im=Image.fromarray(a.astype(np.uint8),'RGBA')
        ratio=longedge/max(self.w,self.h)
        return im.resize((round(self.w*ratio),round(self.h*ratio)),Image.Resampling.LANCZOS)

def placement(x,y,sx=1,sy=None,angle=0):
    sy=sx if sy is None else sy
    co,si=math.cos(angle),math.sin(angle)
    return lambda a,b:(x+a*sx*co-b*sy*si,y+a*sx*si+b*sy*co)

def save_board(frames,path,cols=6,bg='#f1eee6',tile=(256,384)):
    board=Image.new('RGB',(cols*tile[0],math.ceil(len(frames)/cols)*(tile[1]+22)),bg)
    d=ImageDraw.Draw(board)
    for k,f in enumerate(frames):
        f=f.resize(tile,Image.Resampling.LANCZOS);x=k%cols*tile[0];y=k//cols*(tile[1]+22)
        board.paste(f,(x,y),f);d.text((x+8,y+tile[1]+3),str(k),fill='#353c40')
    board.save(path,quality=93)
