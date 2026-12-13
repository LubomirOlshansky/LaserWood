import numpy as np,cv2,math,json
from math import sin,cos,pi
def perspective(a,b):return cv2.getPerspectiveTransform(np.float32(a),np.float32(b))
def trans(m,a):return cv2.perspectiveTransform(np.float32(a).reshape(1,-1,2),m)[0]
def smooth(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
class Burn:
 def __init__(self,image,index):
  h,w=image.shape[:2];self.im=image.copy()
  coords=np.array(json.load(open('plates/laser0.json')))[:,:2]*(w,h)
  p=perspective([(0,0),(1000,0),(1000,550),(0,550)],coords)
  # paths travel in the engraved plane
  if index==0:seq=[(-67,-86),(0,-11),(67,-86),(0,-11),(0,-100),(0,100)];x=610
  else:seq=[(0,100),(0,-100),(-62,-36),(0,-100),(62,-36)];x=385
  self.path=trans(p,np.float32(seq)*1.24+(x,275))
  self.ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(self.path,axis=0),axis=1))]
  mask=np.zeros((h,w),np.uint8)
  cv2.polylines(mask,[self.path.astype('i')],False,255,88)
  mask[image[:,:,2]>128]=0
  mask=cv2.dilate(mask,np.ones((13,13),'B'))
  # replace untraced wood by adjacent fibres, which will be uncovered along the beam
  base=cv2.inpaint(cv2.resize(image,(w//4,h//4)),cv2.resize(mask,(w//4,h//4)),7,cv2.INPAINT_NS)
  base=cv2.resize(base,(w,h))
  noisy=cv2.subtract(image,cv2.blur(image,(7,7)))
  self.plain=image.copy();self.plain[mask>0]=cv2.add(base,np.roll(noisy,120,axis=1))[mask>0]
  self.noise=np.random.default_rng(129).normal(size=(280,300)).astype('f')
 def point(self,t):
  v=self.ds[-1]*(.035+min(.965,max(-.035,t)*1.01))
  return np.float32([np.interp(v,self.ds,u) for u in self.path.T])
 def cut(self,t):
  p=self.point(t);d=self.ds[-1]*(.035+t*1.01)
  mask=np.zeros(self.im.shape[:2],np.uint8)
  cv2.polylines(mask,[np.vstack([self.path[self.ds<d],p]).astype('i')],False,255,69)
  im=self.plain.copy();cv2.copyTo(self.im,mask,im)
  return im,p
 def sparks(self,im,t,pt,f,dur):
  h,w=im.shape[:2];u=h/720 if w>h else w/680
  x,y=[round(i) for i in pt]
  # smoke ribbons follow the earlier points of the scan and break into vortices
  s=t*dur
  mw,mh=round(w*.32),round(h*.32)
  Y,X=np.indices((mh,mw),dtype='f')
  q=(y*.32-Y)/u
  wave=10*np.sin(.077*q-6*s)+6*np.sin(.162*q-13*s)
  vx=(X-.32*x)/u
  smoke=np.zeros_like(X)
  for j in range(3):
   dd=np.maximum(0,q)
   wind=(.1+.12*j)*dd+wave*(1+j*.2)*np.minimum(1,dd*.03)+.00079*dd*dd*sin(5*s+j)
   r=vx-wind
   b=1.1+dd*.034
   a=cv2.remap(self.noise,vx*.34+wave,Y*.26+26*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
   smoke+=np.exp(-.5*((r+a*b*.6)/b)**2)*np.clip((180-q)/155,0,1)*np.clip(q/20,0,1)*(.7+a*.14)
  mask=cv2.GaussianBlur(np.uint8(np.clip(smoke*46,0,145)),(5,5),.94)
  im=cv2.add(im,cv2.cvtColor(cv2.resize(mask,(w,h)),cv2.COLOR_GRAY2BGR))
  fx=np.zeros_like(im)
  hot=1-.6*smooth((t-.955)*30)
  def line(a,b,c,r):cv2.line(fx,tuple(map(round,a)),tuple(map(round,b)),c,max(1,round(r*u)),cv2.LINE_AA)
  line((x+.13*y,-5),(x,y),(1,21,177),2.1);line((x+.13*y,-5),(x,y),(65,138,255),.75)
  for i in range(18):
   g=np.random.default_rng(max(0,f+110-i))
   for k in range(5):
    vx=g.normal()*9;vy=-g.uniform(3,23)
    age=i+g.random();p0=(self.point(t-age/(30*dur))-self.point(t))*w/(1380 if w>h else 1050)
    a=x+(vx*age)*u+p0[0];b=y+(vy*age+.54*age**2)*u+p0[1]
    if g.random()>.83:continue
    k=max(0,1-age/18)**1.2
    line((a,b),(a-vx*.42,b-(vy+age)*.42),(36*k,210*k,310*k),.65+1.22*g.random())
  cv2.ellipse(fx,(x,y),(round(16*u),round(8*u)),-14,0,360,(207,255,255),-1,cv2.LINE_AA)
  cv2.circle(fx,(x,y),round(6*u),(255,255,255),-1)
  mini=cv2.resize(fx,(mw,mh),interpolation=cv2.INTER_AREA)
  b=cv2.GaussianBlur(mini,(11,11),2.3)
  im=cv2.addWeighted(im,1,cv2.resize(b,(w,h)),1.46,0)
  im=cv2.add(im,fx)
  rr=((X-x*.32)**2+((Y-y*.32)*1.43)**2)/(u*u)
  glow=np.exp(-rr/1250)*.61+np.exp(-rr/105)*1.2
  glow=glow*hot*(.93+.11*sin(2.4*f))
  fl=np.exp(-((Y-y*.32)/(.64*u))**2-((X-x*.32)/(93*u))**2)
  light=np.uint8(np.clip(glow[:,:,None]*[22,88,216]+fl[:,:,None]*[16,43,112],0,255))
  return cv2.add(im,cv2.resize(light,(w,h)))
