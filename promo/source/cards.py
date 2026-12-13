import numpy as np,cv2,json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
from burn import smooth
face='assets/Cormorant.ttf'
label='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
ink=(255,245,222,255);gold=(241,193,124,255)
script=json.load(open('script.json'))
class Typeset:
 def __init__(self,short,rev=2):
  self.v=short;self.w,self.h=(1080,1920) if short else (1920,1080);self.rev=rev
  self.film=script['short' if short else 'long'];self.cache={};self.bounds=[]
  self.maps={f:set(TTFont(f).getBestCmap()) for f in (face,label)}
 def txt(self,t,x,y,size,maxw=1600,color=ink,track=0):
  f=label if track else face
  assert set(map(ord,t))<=self.maps[f],t
  while True:
   font=ImageFont.truetype(f,size)
   width=font.getlength(t) if not track else sum(font.getlength(i) for i in t)+track*(len(t)-1)
   if width<=maxw:break
   size-=1
  if not track:self.draw.text((x,y),t,font=font,fill=color,anchor='mm')
  else:
   x-=width/2
   for i in t:
    self.draw.text((x,y),i,font=font,fill=color,anchor='lm');x+=font.getlength(i)+track
 def mark(self,x,y,scale=1):
  for j in [-1,1]:
   self.draw.line((x+j*85*scale,y,x+j*282*scale,y),gold,2)
   q=x+j*69*scale
   self.draw.polygon([(q-5,y),(q,y-5),(q+5,y),(q,y+5)],fill=gold)
  pts=[]
  for a in np.arange(0,6.291,.01):pts.append((x+scale*18*(np.sin(a)+2*np.sin(2*a)),y+scale*18*(np.cos(a)-2*np.cos(2*a))))
  self.draw.line(pts,gold,round(4*scale))
 def create(self,n,text):
  w,h=self.w,self.h;x=w//2;v=self.v;rev=self.rev
  im=Image.new('RGBA',(w,h));self.draw=ImageDraw.Draw(im)
  if n=='end':
   y=865 if v else 448
   self.mark(x,y-93,1.08)
   self.txt('Find us on Etsy:',x,y+59,61 if v else 63,760)
   self.txt('LaserWoodUA',x,y+194,143 if v else 175,748 if v else 1280,gold)
  elif n=='proof':
   if rev<2:
    self.mark(x,240,.91)
    self.txt('Etsy Star Seller',x,416,128)
    self.txt('4.9 average    ·    About 7,900 sales',x,584,75,1480,gold)
   else:
    self.mark(501,249,.89)
    self.txt('Etsy Star Seller',501,419,115,830)
    self.txt('4.9 average',501,565,72,750,gold)
    self.txt('About 7,900 sales',501,664,72,750,gold)
   if text:self.txt(text,x,915,64)
  else:
   if n=='fan':self.txt('DECK PREVIEW',1505,112,31,540,ink,6)
   if text:
    if v:
     lines={'What if their gift could keep a secret?':['What if their gift','could keep a secret?'],'Engrave their name in any language.':['Engrave their name','in any language.']}.get(text,[text])
     for j,l in enumerate(lines):self.txt(l,x,1381+(j-(len(lines)-1)/2)*87,86 if rev else 69,780)
    else:self.txt(text,x,930 if rev else 972,67 if rev else 54,1635)
  box=im.getbbox()
  if not box:return None
  if v:assert box[0]>=140 and box[1]>=250 and box[2]<=940 and box[3]<=1500,box
  self.bounds.append((n,text,box))
  area=(max(0,box[0]-22),max(0,box[1]-22),min(w,box[2]+22),min(h,box[3]+22))
  im=im.crop(area)
  alpha=np.asarray(im)[:,:,3].copy()
  shadow=cv2.GaussianBlur(alpha,(29,29),6)
  shadow=np.roll(shadow,4,axis=0)
  fg=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGBA2BGR)
  return area,fg,cv2.cvtColor(alpha,cv2.COLOR_GRAY2BGR),cv2.cvtColor(shadow,cv2.COLOR_GRAY2BGR)
 def drawon(self,pic,n,f,local,count):
  w,h=self.w,self.h;v=self.v;t=f/30
  text='';op=1.
  for item in self.film['captions']:
   a,b=item['start_s'],item['end_s']
   if a-.045<=t<b:
    text=item['text'];op=min(smooth((t-a+.07)*10),smooth((b-t)*10));break
  if n=='end':text='';op=smooth((local+1)/10)
  if n=='proof' and self.rev>=2:
   k=np.float32(.168+.78*np.clip((np.arange(w)-565)/810,0,1))
   a=np.float32(1-.82*np.clip((np.arange(h)-683)/260,0,1))
   pic=cv2.multiply(pic,np.broadcast_to((k[None,:]*a[:,None])[:,:,None],pic.shape),dtype=cv2.CV_8U)
  elif n in ['end','proof']:
   small=cv2.resize(pic,(w//12,h//12))
   background=cv2.resize(cv2.GaussianBlur(small,(7,7),1.3),(w,h))
   pic=cv2.addWeighted(pic,.11,background,.205,1.4)
  else:
   # graduated edge density
   start=1020 if v else 665
   a=np.arange(start,h)
   y=np.float32(1-.76*np.clip((a-start)/(300 if v else 275),0,1)**1.65)
   if v:y[a>1490]=np.linspace(.24,.46,len(a[a>1490]))
   if self.rev==0:y=.55+.45*y
   pic[start:]=cv2.multiply(pic[start:],np.broadcast_to(y[:,None,None],pic[start:].shape),dtype=cv2.CV_8U)
  key=(n,text)
  if key not in self.cache:self.cache[key]=self.create(n,text)
  if self.cache[key]:
   (l,u,r,b),fg,alpha,shadow=self.cache[key]
   if n in ('proof','fan'):op=1
   bg=pic[u:b,l:r]
   if op<1:alpha=cv2.convertScaleAbs(alpha,alpha=op)
   bg[:]=cv2.multiply(bg,255-shadow,scale=1/255)
   bg[:]=cv2.add(cv2.multiply(bg,255-alpha,scale=1/255),cv2.multiply(fg,alpha,scale=1/255))
  if n=='end' and local>count-9:pic=cv2.convertScaleAbs(pic,alpha=.15+.85*smooth((count-local)/9))
  return pic
if __name__=='__main__':
 for v in (True,False):
  d=Typeset(v)
  for c in d.film['captions']:d.create('cap' if 'Etsy' not in c['text'] else 'end',c['text'])
  print(d.bounds)
