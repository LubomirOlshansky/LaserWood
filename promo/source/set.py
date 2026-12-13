def curve(pts,material,r,parent=None):
 data=b.data.curves.new('Sweep','CURVE');data.dimensions='3D';data.bevel_depth=r;data.bevel_resolution=2;data.resolution_u=3
 k=data.splines.new('POLY');k.points.add(len(pts)-1)
 for j,v in enumerate(pts):k.points[j].co=(*v[:3],1);k.points[j].radius=v[3] if len(v)>3 else 1
 o=b.data.objects.new('Sweep',data);s.collection.objects.link(o);o.parent=parent;o.data.materials.append(material)
 return o
wax=mat('Beeswax','ce9056',.59)
flame=mat('Flame','ffbf62');bs=flame.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=(1,.4,.066,1);bs.inputs['Emission Strength'].default_value=26
def candle(x,y,h,r):
 disk((x,y,.2),r*1.33,.36,metal);tor((x,y,.4),r*1.29,.11)
 disk((x,y,.36+h*.5),r,h,wax,round=.16)
 disk((x,y,.44+h),.05,.55,coal)
 curve([(x,y,h+.62,.45),(x,y,h+.85,1),(x,y,h+1.12,.82),(x+.08,y,h+1.5,.37),(x+.15,y,h+1.84,.04)],flame,.21)
 light((x,y,h+1.11),(1,.32,.045),180,.69,typ='POINT')
def pine(at,a,L):
 p=empty('Fir',at);p.rotation_euler.z=rad(a)
 curve([(j*.1,0,.1+.11*sin(j*.2)) for j in range(round(L*10))],walnut,.064,p)
 for i in range(int(L*23)):
  k=random.uniform(0,L);l=random.uniform(.7,1.9)*(1-.53*k/L)
  g=random.uniform(-1,1);w=random.uniform(.6,1.35)
  curve([(k,0,.18,.72),(k+l*.42,g*l*.68,.22+.32*w,.95),(k+l*.86,g*l,.24+max(.15,1-abs(g))*w,.03)],random.choice(fir),.047,p)
fir=[mat('Fir'+c,c,.43) for c in ['33412a','4c5a36','253824','596037']]
candle(-12,8,5.6,1.52);candle(-16,9,8,1.86);candle(-10,12,7,1.25)
candle(6,18,4,1.67);candle(10,17,7,1.71)
for j in range(3):pine((9+j*3,12,.08),-56-14*j,8+j)
for j in range(2):pine((-17+j*2,-2-j*2,.04),-45+18*j,9)
if scene not in ('studio','proof','fan','fanBase','journal','book'):
 letter(10,-9,.02,None,1.2)
 for a in (0,1):
  tor((-8+a*1.27,-8.4,.14+a*.22),.88,.105,brass,None,(a*16,0,0))
 for x,y,R in [(-12,-1,1.2),(-11,1,1.7),(14,-4,1.6)]:
  disk((x,y,.25),R,.48,walnut);tor((x,y,.5),R*.87,.025)
