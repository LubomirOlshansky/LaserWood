import numpy as np,cv2,os,ctypes as ct,json,math
from burn import *
from moves import Secret,Binding,Fan,Stroke
cv2.setNumThreads(1)
lib=ct.CDLL('./work/lens.so')
def ptr(a):return ct.c_void_p(a.ctypes.data)
def img(key):return cv2.imread('plates/'+key+'.png')
def blur(pic,r):
 h,w=pic.shape[:2];sz=max(1,round(r/2))
 v=cv2.resize(pic,(w//sz,h//sz),interpolation=cv2.INTER_LINEAR)
 return cv2.resize(cv2.GaussianBlur(v,(11,11),r/sz),(w,h))
def filterlens(src,z,w,h,cx,cy,width,tilt,parallax,focus,coc,ev,fr,vig=.41):
 H,W=src.shape[:2]
 m=np.empty((h,w,2),'f');k=np.empty((h,w,2),'B')
 lib.optics(ptr(m),ptr(k),ptr(z),W,H,w,h,*map(ct.c_float,[cx,cy,width,tilt,parallax,focus,coc]))
 pic=cv2.remap(src,m,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 sm=blur(pic,max(1.2,h/345));lg=blur(pic,h/107)
 out=np.empty_like(pic)
 lib.grade(*map(ptr,(pic,sm,lg,k,out)),w,h,ct.c_float(ev),fr,ct.c_float(vig))
 return out
class Shot:
 def __init__(self,scene,short,w,h,dur):
  self.n=scene;self.v=short;self.w=w;self.h=h;self.d=dur
  self.id='laser' if scene=='engrave' else 'studio' if scene=='proof' else 'tree' if scene=='end' else scene
  if short and self.id in ('tree','name'):self.id+='V'
  self.pic=img(self.id+'0');self.H,self.W=self.pic.shape[:2]
  self.z=np.load('plates/'+self.id+'0.z.npy')
  if self.id=='laser':self.burn=Burn(self.pic,int(scene=='engrave'))
  if self.id=='secret':self.door=Secret(self.pic)
  if scene in ("book","fan","finish"):self.actor={"book":Binding,"fan":Fan,"finish":Stroke}[scene](self.pic)
 def render(self,i):
  t=i/(self.d*30-1);n=self.n;v=self.v;w,h=self.w,self.h;W,H=self.W,self.H
  e=.68*t+.32*smooth(t)
  src=self.pic;z=self.z
  if n=='secret':src=self.door.render(t)
  if n in ("book","fan","finish"):src=self.actor.render(t)
  if self.id=='laser':
   src,pt=self.burn.cut(t)
   span=(.391-.036*e if v else .718+.19*e if n=='laser' else .669-.11*e)*W
   target=[.578,.46] if n=='laser' else [.249,.608]
   cx,cy=(.6*pt+.4*np.array(target)*(W,H)) if v else (.37*pt+.63*np.array(target)*(W,H))
   cx=np.clip(cx,span*.51,W-span*.51)
   cy=np.clip(cy,span*h/w*.503,H-span*h/w*.503)
   fx=z[round(pt[1]),round(pt[0])]
   im=filterlens(src,z,w,h,cx,cy,span,0,0,fx,16,.77,i,.63)
   return self.burn.sparks(im,t,(pt-(cx,cy))*w/span+[w/2,h/2],i,self.d)
  settings={
   'treeV':(.5,.5,.555,.539,.889,.835,43,7),
   'nameV':(.5,.519,.50,.493,.737,.548,31.5,8),
   'tree':(.51,.489,.505,.483,.923,.996,48,7),
   'name':(.46,.53,.49,.48,.94,.762,32,8),
   'journal':(.535,.476,.49,.485,.968,.87,44,6),
   'studio':(.48,.50,.507,.48,.99,.88,55,7),
   'calendar':(.464,.51,.473,.47,.93,.988,51,8),
   'detail':(.46,.54,.48,.51,.75,.93,24,12),
   'finish':(.55,.452,.56,.522,.83,.77,24,10),
   'secret':(.49,.441,.50,.48,.845,.736,32,6),
   'book':(.529,.481,.474,.483,.779,.958,49,4),
   'fan':(.5,.50,.51,.5,.983,.996,44,4)}
  a,b,c,d,f,g,focus,coc=settings[self.id]
  if n=="end":
   a=b=.50;c=d=.47;f,g=(.729,.70) if v else (.929,.868);coc=24
  if n=='secret' and v:a,b,c,d,f,g=.49,.453,.516,.513,.344,.314
  if n=='proof':a,b,c,d,f,g=.474,.46,.51,.51,.903,.84
  if self.id=='tree' and self.d<2.9:a,b,c,d,f,g=.46,.55,.41,.44,.60,.84
  cx=(a+(b-a)*e)*W;cy=(c+(d-c)*e)*H
  width=(f+(g-f)*e)*W
  if n=="name":
   val=np.float32(1.025+.43*np.exp(-((np.linspace(0,1,W)-(-.23+t*1.42))/.31)**2))
   src=cv2.multiply(src,np.broadcast_to(val[None,:,None],src.shape),dtype=cv2.CV_8U)
  return filterlens(src,z,w,h,cx,cy,width,(e-.5)*(.044 if n!='secret' else .008),(e-.5)*W*.047,focus,coc,.995+.006*sin(i*.41),i)
if __name__=='__main__':
 for n,vert in [('laser',True),('laser',False),('engrave',False),('tree',True)]:
  shot=Shot(n,vert,480 if vert else 832,854 if vert else 468,3)
  for k in [0,41,80]:cv2.imwrite(f'work/{n}{vert}{k}.jpg',shot.render(k))
