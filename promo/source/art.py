import cairosvg,math,random
from math import sin,cos,pi,tau
from PIL import Image,ImageDraw,ImageFont
def start(h=1000):
 global s,H
 H=h
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}"><rect width="1000" height="{h}"/><g fill="none" stroke="white" stroke-linejoin="round" stroke-linecap="round">'
def end(n,letters=[]):
 global s
 s+='</g></svg>'
 open('assets/'+n+'.svg','w').write(s)
 cairosvg.svg2png(bytestring=s.encode(),write_to='assets/'+n+'.png',scale=2.4)
 im=Image.open('assets/'+n+'.png').convert('L')
 d=ImageDraw.Draw(im)
 for x,y,size,t in letters:d.text((x*2.4,y*2.4),t,font=ImageFont.truetype('assets/Cormorant.ttf',round(size*2.4)),anchor='mm',fill=255)
 im.save('assets/'+n+'.png')
def path(p,w=4,c='white',f='none'):
 global s
 s+=f'<path d="{p}" stroke-width="{w}" stroke="{c}" fill="{f}"/>'
def line(a,w=4,c='white'):path('M'+' '.join('%.2f,%.2f'%v for v in a),w,c)
def circle(x,y,r,w=4,c='white',f='none'):
 global s
 s+=f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{f}"/>'
def op(t):
 global s
 s+='<g transform="'+t+'">'
def close():
 global s
 s+='</g>'
def knot(x,y,r):
 for j in [0,1]:
  pts=[]
  for i in range(361):
   a=(i/180)*pi
   b=r+13*sin(32*a+j*pi)
   pts.append((x+cos(a)*b,y+sin(a)*b))
  line(pts,10)
  line(pts,3,'black')
 for R,W in [(r-27,4),(r+27,4),(r-36,2),(r+36,2)]:circle(x,y,R,W)
 for i in range(32):
  a=tau*(i+.5)/32
  circle(x+cos(a)*r,y+sin(a)*r,3,1,'white','white')
def edge(h):
 for j,w in [(20,3),(30,7),(84,4),(93,2)]:path(f'M{j} {j} H{1000-j} V{h-j} H{j}Z',w)
 for x,y,a,L in [(0,0,0,1000),(1000,0,90,h),(1000,h,180,1000),(0,h,270,h)]:
  op(f'translate({x},{y}) rotate({a})')
  for m in (-1,1):
   pts=[(90+(L-180)*i/600,57+m*14*sin(i*tau*round(L/103)/600)) for i in range(601)]
   line(pts,9);line(pts,2,'black')
  path('M57 29 L84 57 57 84 30 57Z',5)
  circle(57,57,9,4)
  close()
def tri(x,y,r):
 op(f'translate({x},{y}) scale({r/100})')
 pts=[]
 for i in range(361):
  a=i*pi/180
  pts.append((33*(sin(a)+2*sin(2*a)),33*(cos(a)-2*cos(2*a))))
 for w,c in [(20,'black'),(12,'white'),(3,'black')]:line(pts,w,c)
 circle(0,0,54,5);close()
def spiral(x,y,r):
 op(f'translate({x},{y}) scale({r/100})')
 for j in range(3):
  op(f'rotate({j*120})')
  pts=[]
  for i in range(281):
   a=i*.041
   b=49*(1-i/310)
   pts.append((49-b*cos(a),b*sin(a)))
  line(pts,7);close()
 close()
def tree():
 random.seed(66)
 op('translate(500,347)')
 def branch(x,y,a,l,w,n):
  b=a+random.uniform(-.25,.25)
  X=x+cos(b)*l;Y=y+sin(b)*l
  path(f'M{x},{y} Q{x+cos(a)*l*.64},{y+sin(a)*l*.64} {X},{Y}',w)
  if n==0:
   op(f'translate({X},{Y}) rotate({b*180/pi})')
   path('M-4 0Q5 -12 23 0Q6 11 -4 0',1,'white','white')
   path('M-2 0L13 0',1.5,'black')
   close();return
  for j in [-1,1]:branch(X,Y,b+j*random.uniform(.32,.84),l*random.uniform(.62,.79),w*.69,n-1)
 for m in [-1,1]:
  op(f'scale({m},1)')
  for a,l in [(-.31,82),(-.88,76),(-1.37,67)]:branch(0,9,a,l,21,5)
  path('M0 169 Q65 153 115 171 Q169 187 219 131 Q203 183 141 197 Q96 205 50 186 Q4 182 0 210Z',3,'white','white')
  for i in range(3):
   op(f'translate({i*30},{-i*15}) scale({1-i*.08})')
   path('M0 166 Q39 170 62 202 T127 212 Q109 239 80 226 T46 207 Q88 242 61 262 Q70 229 18 211 Q-6 208 0 166Z',2,'white','white')
   close()
  close()
 path('M-122 187 C78 130 -121 19 -98 -89 C-62 -22 -12 -28 0 -81 C8 -17 51 -32 90 -74 Q23 -3 37 65 Q52 145 120 177 Q62 169 20 198 L0 241 L-22 199Z',4,'white','white')
 for i in range(3):
  op(f'translate({i*16-20},0)')
  path('M-50 -28 C38 34 -54 94 43 171',4,'black')
  path('M-29 161 Q14 136 -4 51',3,'black');close()
 close()
def compass(x,y,r):
 op(f'translate({x},{y}) scale({r/270})')
 for i in range(8):
  op(f'rotate({i*45})')
  path('M0 0 V-248',12)
  for j in range(1+i%3):
   z=-235+j*30
   if i%2:path(f'M-49 {z-18} Q0 {z+34} 49 {z-18}',8)
   else:path(f'M-39 {z-15} V{z} H39 V{z-15}',8)
  if i in [2,3,6]:circle(0,-122,23,8)
  else:path('M-20 -105 H20 M-17 -130 H17',8)
  close()
 circle(0,0,30,7,'white','black');circle(0,0,11,4);close()
def rune(i,x,y,scale):
 op(f'translate({x},{y}) scale({scale})')
 path(['M-40 100 V-100 M-40 -24 L53 -94 M-40 34 L53 -35','M0 100 V-100 M-62 -36 L0 -100 62 -36','M0 100 V-100 M-67 -86 L0 -11 67 -86','M-43 100 V-100 L48 -41 -43 14 53 100'][i],15)
 close()
if __name__=='__main__':
 start(550)
 for i in range(4):rune(i,160+i*225,275,1.24)
 for z in [66,88,462,484]:line([(0,z),(1000,z)],6 if z in (88,462) else 3)
 for i in range(17):
  for z in (34,516):path(f'M{i*60} {z} l15 -14 15 14 -15 14Z',5)
 end('runes')
 for name in ['tree','dedicate']:
  start(727);edge(H);op('translate(137,101) scale(.726)');knot(500,347,317);tree();close()
  for x in (189,811):
   for y in (190,536):spiral(x,y,55);circle(x,y,66,4)
   tri(x,363,72)
  end(name)
 start(1460);edge(H);knot(500,730,351)
 for x in (210,790):
  for y in (212,1248):spiral(x,y,75);circle(x,y,87,4)
 for y in (220,1240):tri(500,y,118)
 op('translate(500,730)')
 hammer='M-88 -286 L0 -327 88 -286 64 -213 64 67 222 94 276 202 164 236 0 301 -164 236 -276 202 -222 94 -64 67 -64 -213Z'
 path(hammer,13,'white','black');op('scale(.917)');path(hammer,5);close()
 circle(0,-256,34,9);circle(0,-256,16,5)
 for i in range(5):
  y=-200+i*50;path(f'M-41 {y} l82 50 M41 {y} l-82 50',9)
 tri(0,159,88)
 for x in [-154,154]:spiral(x,154,46);circle(x,154,57,5)
 close()
 for i,(x,y) in enumerate([(178,450),(822,450),(178,1010),(822,1010)]):rune(i,x,y,.6)
 end('hammer')
 start(1380);edge(H);knot(500,690,349);tri(500,690,280)
 for y in (225,1155):spiral(500,y,83)
 end('leather')
 start();knot(500,500,447);compass(500,500,375);end('compass')
 start(1400);edge(H);knot(500,700,349);spiral(500,700,269)
 for y in (220,1180):tri(500,y,90)
 end('card')
 start(240)
 for x in (120,880):tri(x,120,75)
 for y in (16,25,215,224):line([(21,y),(979,y)],4)
 end('name',[(500,102,166,'Elin')])
 start(190)
 for i in range(14):rune(i%4,48+i*69,95,.41)
 for y in (20,28,162,170):line([(4,y),(996,y)],3)
 end('side')
 for n,txt,h in [('month','DECEMBER',240),('one','1',1000),('two','7',1000)]:
  start(h);end(n,[(500,h*.405,h*(.7 if h==240 else .97),txt)])
