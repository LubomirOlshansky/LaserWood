def book(at,turn):
 p=empty('Black book',at);p.rotation_euler.z=rad(turn)
 box((0,0,.27),(10,14.6,.54),coal,.105,p)
 for z in (.6,):box((0,0,z),(9.62,14.18,.14),walnut,.025,p)
 box((0,0,1.67),(9.6,14.12,2.12),coal,.05,p)
 velvet=mat('Lining','50190b',.86,grain='hide')
 box((0,0,2.75),(9.24,13.79,.12),velvet,.05,p)
 for a in (-1,1):
  box((a*4.59,0,2.39),(.55,14.03,3.5),coal,.045,p)
  box((0,a*6.8,2.38),(8.7,.54,3.5),coal,.043,p)
  for j in range(17):
   z=.77+j*.19
   box((0,a*7.065,z),(8.78,.035,.156),dark if j%4==0 else walnut,.009,p)
   box((4.865,0,z),(.035,14.07,.152),dark if j%4==0 else walnut,.011,p)
  for y in (-5.75,-4.8,4.8,5.75):
   disk((-4.9,y,2.27),.6,.24,brass,p,(90,0,0))
  disk((-4.9,4.22*a,4.15),.19,1.6,brass,p,(90,0,0))
  box((4.95,0,3.55),(.22,1.45,1.05),brass,.07,p)
  disk((5.076,a*.43,3.45),.082,.09,metal,p,(0,90,0))
 disk((-4.93,0,2.29),.56,14.49,coal,p,(90,0,0))
 for j in range(4):box((-5.19,0,1.33+j*.62),(.52,14.4,.63),coal,.17,p)
 for j in range(2):
  for y in (-4.9,4.9):box((-5.17,y+j*.88,2.24),(.71,.22,3.62),brass,.09,p)
 lid=empty('Binding',(-4.95,0,4.18),p)
 box((4.95,0,.31),(10,14.6,.62),coal,.09,lid,art=wood('18181c','hammer','e1a969',.53))
 box((4.95,0,-.018),(9.22,13.82,.07),walnut,.045,lid,art=wood('804325','hammer','321605'),side=-2)
 letter(-.05,.76,2.85,p,1.17)
 for j in (0,1):tor((-.7+j*1.36,-3.21,2.94+j*.17),.91,.12,brass,p,(0,12*j,0))
 return lid
def journal(at,turn):
 p=empty('Celtic journal',at);p.rotation_euler.z=rad(turn)
 cover=mat('Cordovan','7e351d',.39,grain='hide',power=2)
 face=mat('Emboss','904425',.4,grain='hide',engr='leather',ink='260f09',power=2)
 box((0,0,.18),(11,15.2,.36),cover,.17,p)
 box((0,0,1.25),(10.65,14.8,2),page,.04,p)
 for j in range(48):
  box((random.uniform(-.05,.05),random.uniform(-.042,.042),.36+j*.041),(10.61+random.uniform(0,.14),14.83,.036),page,.011,p)
 box((0,0,2.51),(11,15.2,.46),cover,.21,p,art=face)
 box((-5.32,0,1.38),(.88,15.16,2.65),cover,.39,p)
 for y in [-6.5,-5.7,-.44,.44,5.7,6.5]:
  box((-5.29,y,1.36),(1.1,.28,2.8),cover,.138,p)
 for j in range(2):
  for k in range(35):box((5.33*(-1)**j,k*.41-7,2.717),(.036,.285,.034),page,.013,p)
 box((3.8,-7.8,1.36),(.62,2.73,.046),red,.012,p,(0,0,6))
 return p
def cal(at,turn):
 p=empty('Perpetual calendar',at);p.rotation_euler=(rad(72),0,rad(turn))
 disk((0,0,0),7.8,1.35,walnut,p,N=128)
 for j,(r,c,n,ink) in enumerate([(7.55,'e1aa74','dates','351504'),(6.05,'6c3724','months','ffcc87'),(4.53,'d7a064','days','361701'),(3.22,'a86539','compass','251309')]):
  z=.75+j*.21
  disk((0,0,z),r,.28,dark,p,N=128,art=wood(c,n,ink))
  tor((0,0,z+.14),r-.085,.035,brass,p)
 disk((0,0,1.61),.19,.16,brass,p)
 for a in (-1,1):
  curve([(a*.77,7.71,1.06),(a*.75,6.08,1.17),(a*1.58,6.02,1.35),(a*1.46,4.45,1.45),(a*1.24,3.25,1.65),(0,2.88,1.72)],brass,.061,p)
 box((at[0],at[1],.39),(12,4.7,.78),walnut,.17,rot=(0,0,turn))
 box((at[0],at[1],.91),(11.47,4.3,.35),alder,.11,rot=(0,0,turn))
 return p
if scene in ('book','hammer'):
 lid=book((0,0,0),-7)
 if scene=='hammer':camera((0,0,4.2),21.8,58,24,58)
 else:
  camera((-1.3,0,3.4),30.8,42,23,58)
  def animate(k):
   lid.rotation_euler.y=rad(-k*6);lid.hide_render=k==20
   for child in lid.children:child.hide_render=k==20
elif scene=='journal':
 journal((0,0,0),-12)
 letter(9,-5,.06,None,.95)
 camera((0,-.8,1.6),28,45,18,57)
elif scene=='calendar':
 cal((0,0,7.93),-5)
 letter(9,-3,.06)
 camera((0,0,7.65),35,24,14,53)
elif scene in ('studio','proof'):
 tree((3,1,0),-9,True);journal((-10,-1,0),14)
 book((1,13,0),11)
 letter(6,-9,.04)
 camera((0,1,2.94),34 if scene=='proof' else 36,54 if scene=='proof' else 32,16 if scene=='proof' else -17,57)
elif scene=='detail':
 tree()
 camera((-.75,-.4,6),12,35,-34,74)
elif scene=='finish':
 tree()
 camera((-1,-4.5,6),12.2,23,28,70)
elif scene.startswith('secret'):
 p=tree()
 for ob in list(p.children):
  if ob.location.z==0:continue
  if abs(ob.location.z-2.93)<.001 or abs(ob.location.z-2.85)<.001:ob.hide_render=True
 box((0,.65,2.93),(15.34,9.7,4.62),walnut,.055,p)
 for a in (-1,1):
  box((a*6.55,-4.88,2.93),(2.24,1.32,4.62),alder,.034,p)
  for z in [1.32,4.44]:disk((a*5.89,-5.55,z),.10,.12,brass,p,(90,0,0))
 for z in (1,4.86):box((0,-4.9,z),(15.3,1.37,.71),walnut,.05,p)
 for z in (1.31,4.54):box((0,-5.64,z),(15.34,.33,.13),alder,.025,p)
 letter(-.66,-4.55,2.93,p,.749)
 for o in p.children:
  if o.name.startswith('Letter'):o.rotation_euler=(rad(85),rad(-5),rad(2))
 light((-3,-9,3.33),(1,.66,.36),155,3,(0,-4.28,3))
 if scene=='secretShut':
  box((0,-5.67,2.925),(11,.19,3.12),alder,.035,p,art=wood('ba7643','side'),side=1)
  for x in [-4.97,4.97]:disk((x,-5.79,2.93),.155,.07,brass,p,(90,0,0))
 camera((0,-5,3),20,15,12,58)
elif scene.startswith('fan'):
 def card(at,turn):
  p=empty('Card',at);p.rotation_euler.z=rad(turn)
  face=mat('Playing card','201f23',.5,engr='card',ink='e8b173')
  box((0,0,.034),(6.35,8.89,.068),page,.024,p,art=face)
  return p
 if scene=='fan':
  for j in range(13):
   k=rad(-62+j*10.33)
   card((8.4*sin(k),8.4*cos(k)-6,.08*j),-math.degrees(k))
 camera((0,-.1,.48),28,67,-9,56)
if scene=='secretShut':
 s.render.use_border=True;s.render.border_min_x=.18;s.render.border_max_x=.83;s.render.border_min_y=.27;s.render.border_max_y=.67
elif scene=='brush':
 for ob in s.objects:
  if ob.type!='LIGHT':ob.hide_render=True
 camera((-1,-4.5,6),12.2,23,28,70)
 s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
 p=empty('Finishing brush',(-1,-4.5,6.03));p.rotation_euler.z=rad(17)
 ferrule=mat('Brushed metal','a78c66',.32,.78)
 box((-.9,0,2.86),(.82,3.82,1.8),ferrule,.105,p,(0,-14,0))
 for j in range(4):box((-.745-j*.097,0,2.23+j*.39),(.88,3.87,.075),metal,.035,p,(0,-14,0))
 hair=[mat('Bristle '+c,c,.69) for c in ['6e411f','ae7336','754527','c5905b','603a23','b07543','e6bb7b']]
 # individual curved strands, with a flex toward the trailing edge
 for j in range(1050):
  x=random.uniform(-.38,.38);y=random.uniform(-1.83,1.83);q=random.uniform(.82,1.35)
  curve([(-.86+x,y,2.69),(-.43+x,y,1.44),(-.41+x,y*1.02,.85),(-.61+x,y*1.06,.35),(-.93*q+x,y*1.1,.04,.65)],random.choice(hair),.024,p)
