from PIL import Image,ImageDraw,ImageFont
from math import *
for n,ls,k in [('dates',list(map(str,range(1,32))),17),('months','JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(),12),('days','MON TUE WED THU FRI SAT SUN'.split(),4)]:
 a=Image.new('L',(2400,2400))
 d=ImageDraw.Draw(a)
 for r,w in [(1170,9),(1150,3),(876 if n=='days' else 915 if n=='months' else 969,6)]:d.ellipse((1200-r,1200-r,1200+r,1200+r),outline=255,width=w)
 for j in range(len(ls)):
  b=Image.new('L',(510,230))
  ImageDraw.Draw(b).text((255,102),ls[(j+k-1)%len(ls)],font=ImageFont.truetype('assets/Cormorant.ttf',147 if n=='dates' else 161),fill=255,anchor='mm')
  c=b.rotate(-j*360/len(ls),expand=True,resample=2)
  r={'dates':1060,'days':1010,'months':1035}[n];u=j*2*pi/len(ls)
  a.paste(c,(int(1200+r*sin(u)-c.width/2),int(1200-r*cos(u)-c.height/2)),c)
 a.save('assets/'+n+'.png')
