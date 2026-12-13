from burn import *
from PIL import Image,ImageDraw
class Secret:
 def __init__(self,base):
  self.base=base;h,w=base.shape[:2]
  self.shut=cv2.imread('plates/secretShut0.png')
  self.a,self.b=np.float32(json.load(open('plates/secret0.json')))*np.float32((w,h))
  self.mask=np.zeros((h,w),np.uint8)
  cv2.fillConvexPoly(self.mask,self.a.astype('i'),255,cv2.LINE_AA)
  self.map=perspective([(0,0),(11,0),(11,3.13),(0,3.13)],self.a)
 def render(self,t):
  h,w=self.base.shape[:2]
  a=8.26*smooth((t-.105)/.56)
  if a<.02:a=0
  dst=trans(self.map,[(a,0),(a+11,0),(a+11,3.13),(a,3.13)])
  m=perspective(self.a,dst)
  mask=cv2.warpPerspective(self.mask,m,(w,h))
  shadow=cv2.GaussianBlur(cv2.resize(mask,(w//6,h//6)),(15,15),3.)
  shadow=cv2.resize(shadow,(w,h))
  src=cv2.warpPerspective(self.shut,m,(w,h))
  res=cv2.multiply(self.base,cv2.cvtColor(255-cv2.convertScaleAbs(shadow,alpha=.69),cv2.COLOR_GRAY2BGR),scale=1/255)
  alpha=cv2.cvtColor(mask,cv2.COLOR_GRAY2BGR)
  return cv2.add(cv2.multiply(res,255-alpha,scale=1/255),cv2.multiply(src,alpha,scale=1/255))
def atmosphere(im,scene,t,seconds):
 h,w=im.shape[:2]
 if scene in ('end','proof','laser','engrave'):return im
 rng=np.random.default_rng(sum(map(ord,scene)))
 light=np.zeros((h//3,w//3,3),np.uint8)
 for j in range(38):
  a,b,c,d,g=rng.random(5)
  x=int(w/3*(a+.023*seconds*(c-.5)+.021*sin(2*pi*t*g+9*d)))
  y=int(h/3*(b+.09-(.02+.041*g)*seconds))
  r=round(1+g**7*4)
  k=(.45+.45*sin(16*c+seconds*g*4))*(1 if r==1 else .27)*(.5+d)
  cv2.circle(light,(x,y),r,(44*k,90*k,129*k),-1,cv2.LINE_AA)
 m=cv2.resize(cv2.GaussianBlur(light,(5,5),.8),(w,h))
 im=cv2.add(im,m)
 return im
class Binding:
 def __init__(self,src):
  self.shut=src;self.bare=cv2.imread('plates/book20.png');self.open=cv2.imread('plates/book18.png')
  self.h,self.w=src.shape[:2];self.q=np.float32(json.load(open('plates/poses.json')))*np.float32((self.w,self.h))
  self.base=self.q[0,:4]
  self.shade=np.zeros((self.h,self.w),'B')
  cv2.fillConvexPoly(self.shade,self.q[0,4:].astype('i'),255)
  self.shade=cv2.cvtColor(cv2.GaussianBlur(self.shade,(31,31),9),cv2.COLOR_GRAY2BGR)
  self.reverse=cv2.resize(cv2.imread('assets/hammer.png'),(600,876))
  self.reverse=cv2.subtract(np.full_like(self.reverse,(15,30,52)),self.reverse//10)
 def render(self,t):
  a=smooth((t-.312)/.412)*108
  if a<.02:return self.shut
  if a>107.95:return self.open
  h,w=self.h,self.w
  i=int(a);q=self.q[i]+(a-i)*(self.q[i+1]-self.q[i])
  pic=cv2.multiply(self.bare,255-cv2.convertScaleAbs(self.shade,alpha=.86*(1-smooth(a/76))),scale=1/255)
  def face(p,img,verts,ex=1):
   mask=np.zeros((h,w),'B')
   cv2.fillConvexPoly(mask,np.int32(p),255,cv2.LINE_AA)
   tex=cv2.warpPerspective(img,perspective(verts,p),(w,h))
   if ex!=1:tex=cv2.convertScaleAbs(tex,alpha=ex)
   cv2.copyTo(tex,mask,pic)
  poly=cv2.convexHull(np.int32(q));cv2.fillConvexPoly(pic,poly,(16,17,23),cv2.LINE_AA)
  if cv2.contourArea(q[:4],oriented=True)>0:
   face(q[:4],self.shut,self.base,1-.45*smooth(a/51))
  else:face(q[4:],self.reverse,np.float32([(599,0),(0,0),(0,875),(599,875)]))
  cv2.polylines(pic,[q[[2,3,7,6]].astype('i')],True,(24,26,37),2,cv2.LINE_AA)
  cv2.polylines(pic,[q[[1,2,6,5]].astype('i')],True,(22,24,32),2,cv2.LINE_AA)
  if a>94:
   # Use the shaded reverse from the open Cycles pose
   tx=perspective(self.q[108,4:],q[4:])
   mat=cv2.warpPerspective(self.open,tx,(w,h),borderMode=cv2.BORDER_REPLICATE)
   mask=np.zeros((h,w),'B');cv2.fillConvexPoly(mask,q[4:].astype('i'),255)
   cv2.copyTo(cv2.addWeighted(pic,1-smooth((a-94)/10),mat,smooth((a-94)/10),0),mask,pic)
   if a>105:pic=cv2.addWeighted(pic,1-smooth((a-105)/3),self.open,smooth((a-105)/3),0)
  return pic
class Fan:
 def __init__(self,src):
  self.full=src;self.h,self.w=src.shape[:2]
  self.empty=cv2.imread('plates/fanBase0.png')
  self.q=self.pose(12,1)
  self.atlas=cv2.warpPerspective(src,perspective(self.q,[(0,0),(349,0),(349,489),(0,489)]),(350,490))
  self.mask=np.full((490,350),255,'B')
  y,x=np.indices((self.h,self.w),'f')
  reflection=np.exp(-((x/self.w-.257)**2/.049+(y/self.h-.23)**2/.089))
  self.rim=np.uint8(reflection[:,:,None]*np.float32([50,75,105]))
  self.atlas=cv2.copyMakeBorder(self.atlas[2:-2,2:-2],2,2,2,2,cv2.BORDER_CONSTANT,value=(108,156,194))
 def pose(self,j,t):
  a=(-62+j*10.33*t)*pi/180
  x,y=np.float32([[-3.175,3.175,3.175,-3.175],[4.445,4.445,-4.445,-4.445]])
  y+=8.4
  X=x*cos(a)+y*sin(a)+2.66228;Y=y*cos(a)-x*sin(a)+10.90898;Z=j*.08+.068-40.5731
  b=pi*(-9)/180;u=X*cos(b)+Y*sin(b);v=Y*cos(b)-X*sin(b)
  c=rad=23*pi/180
  z=v*sin(c)-Z*cos(c);f=self.w*56/36
  return np.stack((self.w*.5+f*u/z,self.h*.5-f*(v*cos(c)+Z*sin(c))/z),1).astype('f')
 def render(self,t):
  h,w=self.h,self.w
  r=smooth((t-.073)/.63)
  if r>=.998:return self.full
  im=self.empty.copy()
  for j in range(13):
   q=self.pose(j,r);l,u,x,y=cv2.boundingRect(q)
   l=max(0,l-6);u=max(0,u-6);x=min(x+16,w-l);y=min(y+16,h-u)
   p=im[u:u+y,l:l+x]
   m=perspective([(0,0),(349,0),(349,489),(0,489)],q-(l,u))
   mask=cv2.warpPerspective(self.mask,m,(x,y))
   cast=cv2.GaussianBlur(cv2.resize(mask,(x//4,y//4)),(9,9),1.6)
   sh=cv2.resize(np.roll(cast,2,axis=0),(x,y))
   p[:]=cv2.multiply(p,cv2.cvtColor(255-cv2.convertScaleAbs(sh,alpha=.54),cv2.COLOR_GRAY2BGR),scale=1/255)
   tex=cv2.warpPerspective(self.atlas,m,(x,y))
   tex=cv2.add(tex,self.rim[u:u+y,l:l+x])
   cv2.copyTo(tex,mask,p)
  if r>.984:im=cv2.addWeighted(im,1-smooth((r-.984)/.016),self.full,smooth((r-.984)/.016),0)
  return im
class Stroke:
 def __init__(self,base):
  self.src=base;self.br=cv2.imread('plates/brush0.png',-1)
  self.br=cv2.copyMakeBorder(self.br,240,0,0,0,cv2.BORDER_REPLICATE)
 def render(self,t):
  h,w=self.src.shape[:2]
  p=smooth((t-.023)/.941)
  x=w*(-.72+1.55*p);y=h*(-.22+.365*p)
  # moving, flexed bristles leave a warmer swath in the surface
  alpha=np.float32(np.clip(((x+.41*w)-np.arange(w))/(.16*w)+.14,0,1))
  gain=(1-alpha[:,None]*np.float32([.225,.138,.05])).astype('f')
  im=cv2.multiply(self.src,np.broadcast_to(gain[None],self.src.shape),dtype=cv2.CV_8U)
  sh=np.zeros((h//5,w//5),'B')
  cv2.ellipse(sh,(int((x+w*.41)/5),int((y+h*.48)/5)),(53,21),-27,0,360,190,-1,cv2.LINE_AA)
  sh=cv2.resize(cv2.GaussianBlur(sh,(29,29),6),(w,h))
  im=cv2.multiply(im,cv2.cvtColor(255-sh,cv2.COLOR_GRAY2BGR),scale=1/255)
  layer=cv2.warpAffine(self.br,np.float32([[1,0,x],[0,1,y-240]]),(w,h))
  a=cv2.cvtColor(layer[:,:,3],cv2.COLOR_GRAY2BGR)
  im=cv2.add(cv2.multiply(layer[:,:,:3],a,scale=1/255),cv2.multiply(im,255-a,scale=1/255))
  return im
