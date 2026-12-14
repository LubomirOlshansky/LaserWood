import numpy as np, cv2,math,os
cv2.setNumThreads(2)
np.random.seed(782)
w,h=4096,2048
y,x=np.indices((h,w),dtype=np.float32)
def field(a,b):
 return cv2.resize(np.random.randn(b,a).astype('f'),(w,h),interpolation=cv2.INTER_CUBIC)
def warped(f,d):return cv2.remap(f,x,d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def save(n,a):
 cv2.imwrite('assets/'+n+'.png',np.clip(a,0,255).astype('uint8'))
d=y+field(5,4)*27+field(10,16)*5+field(17,70)*1.25+field(80,190)*.48
f=d/68+field(4,12)*.32
for X,Y,R in [(650,753,63),(2930,1440,87),(1800,214,45)]:
 r=np.sqrt(((x-X)*.45)**2+(y-Y)**2)
 f+=(y-Y)/R*1.1*np.exp(-r*r/(3*R**2))
 d+=(y-Y)*1.45*np.exp(-r*r/(4*R**2))
l=np.cos(f*6.283)
g=field(11,18)*4+field(4,4)*4+warped(field(10,112),d)*3+l*4-((l+1)*.5)**8*9
fib=warped(field(23,1000)*5+field(59,1670)*5+field(320,1590)*6,d)
pores=np.clip(warped(field(300,1900),d)-1.12,0,4)
grain=g+fib-pores*24+field(w,h)*4
save('alder',170+grain*1.28)
save('rough',136+fib*2-pores*40+g*.48)
tex=field(w,h)*8+field(1310,740)*6+field(670,370)*10+field(30,15)*6+field(161,83)*5
for n in (490,180):
 a=np.zeros((h,w),np.uint8)
 for i in range(n*n//2):
  cv2.circle(a,(np.random.randint(w),np.random.randint(h)),1,255,-1)
 dt=cv2.distanceTransform(255-a,cv2.DIST_L2,5)
 tex+=np.clip(dt*n/w,.3,2)*-22
save('hide',tex+167)
