import bpy as b,sys,random,os,time,json,math
from math import sin,cos,pi,radians as rad
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
root=os.getcwd()
scene=sys.argv[1]; size=int(sys.argv[2]);samples=int(sys.argv[3]);frames=[int(k) for k in sys.argv[4:]] or [0]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.max_bounces=2;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=1
s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.14;s.cycles.adaptive_min_samples=min(5,samples)
s.cycles.adaptive_threshold=.32;s.cycles.adaptive_min_samples=min(4,samples)
s.cycles.sample_clamp_indirect=3
s.render.threads_mode='FIXED';s.render.threads=int(os.getenv('THREADS',4))
s.render.use_persistent_data=True
s.view_layers[0].use_pass_z=True
s.render.resolution_x=size;s.render.resolution_y=round(size*(1.35 if scene.endswith('V') else .625))
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=10
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Dusk');s.world.color=(.072,.082,.117)
random.seed(22)
def empty(name,at=(0,0,0),parent=None):
 o=b.data.objects.new(name,None);s.collection.objects.link(o);o.parent=parent;o.location=at;return o
def rgb(v):return tuple((i/255)**2.2 for i in bytes.fromhex(v))+(1,)
def mat(n,c,rough=.42,metal=0,grain=None,engr=None,ink='421904',power=1):
 m=b.data.materials.new(n);m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new
 p=nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(c);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 def new(n):return nodes.new('ShaderNode'+n)
 def tex(name,uv):
  node=new('TexImage');node.image=b.data.images.load(root+'/assets/'+name+'.png',check_existing=True);node.image.colorspace_settings.name='Non-Color'
  vec=new('UVMap');vec.uv_map=uv;link(vec.outputs[0],node.inputs[0]);return node.outputs[0]
 def bump(t,a,strength):
  u=new('Bump');u.inputs['Strength'].default_value=strength;u.inputs['Distance'].default_value=a;link(t,u.inputs['Height'])
  if p.inputs['Normal'].links:link(p.inputs['Normal'].links[0].from_socket,u.inputs['Normal'])
  link(u.outputs[0],p.inputs['Normal']);return u
 color=None
 if grain:
  g=tex(grain,'Grain');ramp=new('ValToRGB');link(g,ramp.inputs[0])
  for idx,k in enumerate([.34,1.68]):
   e=ramp.color_ramp.elements[idx];e.position=[.49,.82][idx] if grain=='alder' else [.29,.69][idx];e.color=tuple(t*k for t in rgb(c)[:3])+(1,)
  color=ramp.outputs[0];link(color,p.inputs[0])
  bump(tex('rough','Grain') if grain=='alder' else g,.019*power,.48)
 if engr:
  e=tex(engr,'Art')
  mix=new('MixRGB');mix.inputs[1].default_value=rgb(c);mix.inputs[2].default_value=rgb(ink)
  if color:link(color,mix.inputs[1])
  link(e,mix.inputs[0]);link(mix.outputs[0],p.inputs[0])
  bump(e,.016,.84).invert=True
  if grain:
   k=new('MapRange');k.inputs[3].default_value=rough;k.inputs[4].default_value=.66;link(e,k.inputs[0]);link(k.outputs[0],p.inputs['Roughness'])
 return m
def wood(c='d09865',a=None,i='391505',rough=.38):return mat(a or c,c,rough,grain='alder',engr=a,ink=i)
alder=wood();walnut=wood('794029');coal=wood('302524');dark=wood('442923');timber=wood('302524',rough=.54)
brass=mat('Antique brass','d49b52',.27,.84);metal=mat('Gunmetal','493c34',.34,.78)
page=mat('Cotton','ebc992',.65,grain='alder',power=.27);red=mat('Wax','8e2212',.31)
def assign(o,at,m,parent,rot):
 o.parent=parent;o.location=at;o.rotation_euler=tuple(map(rad,rot));o.data.materials.append(m)
def bevel(o,r,seg=3):
 if r:
  v=o.modifiers.new('Soft arris','BEVEL');v.width=r;v.segments=seg;v.harden_normals=True;v.limit_method='ANGLE'
  v=o.modifiers.new('Face weights','WEIGHTED_NORMAL')
def uv(o,d):
 mesh=o.data
 for name in ['Grain','Art']:
  a=mesh.uv_layers.new(name=name)
  offx=random.random()*.42;offy=random.random()*.42
  for poly in mesh.polygons:
   k=max(range(3),key=lambda i:abs(poly.normal[i]))
   j,l=[(1,2),(0,2),(0,1)][k]
   for idx in poly.loop_indices:
    v=mesh.vertices[mesh.loops[idx].vertex_index].co
    X,Y=v[j],v[l]
    if k==0 and poly.normal[k]<0 or k==1 and poly.normal[k]>0:X=-X
    if k==2 and poly.normal[k]<0:Y=-Y
    a.data[idx].uv=(X/26+offx+.5,Y/13+offy+.5) if name=='Grain' else (X/d[j]+.5,Y/d[l]+.5)
def box(at,d,m=alder,r=.04,parent=None,rot=(0,0,0),art=None,side=2):
 a,h,z=[i/2 for i in d]
 verts=[(i*a,j*h,k*z) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 faces=[(0,2,3,1),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6),(4,5,7,6)]
 mesh=b.data.meshes.new(m.name);mesh.from_pydata(verts,[],faces);mesh.update()
 o=b.data.objects.new(m.name,mesh);s.collection.objects.link(o);assign(o,at,m,parent,rot)
 if art:
  mesh.materials.append(art);mesh.polygons[{2:5,1:1,0:2,-2:0}[side]].material_index=1
 if m.node_tree.nodes.get('Image Texture') or art:uv(o,d)
 bevel(o,r);return o
def disk(at,r,h,m,parent=None,rot=(0,0,0),round=.025,N=56,art=None):
 b.ops.mesh.primitive_cylinder_add(vertices=N,radius=r,depth=h)
 o=b.context.object;assign(o,at,m,parent,rot)
 for f in o.data.polygons:
  if abs(f.normal.z)<.8:f.use_smooth=True
  elif art and f.normal.z>.8:f.material_index=1
 if art:o.data.materials.append(art)
 if art or m.node_tree.nodes.get('Image Texture'):uv(o,(r*2,r*2,h))
 bevel(o,round);return o
def tor(at,r,t,m=brass,parent=None,rot=(0,0,0)):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=64,minor_segments=10)
 o=b.context.object;assign(o,at,m,parent,rot)
 for f in o.data.polygons:f.use_smooth=True
 return o
def light(at,color,energy,sz,aim=(0,0,2),typ='AREA'):
 d=b.data.lights.new('Glow',typ);d.energy=energy;d.color=color
 if typ=='AREA':d.shape='DISK';d.size=sz
 else:d.shadow_soft_size=sz
 o=b.data.objects.new('Glow',d);s.collection.objects.link(o);o.location=at;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
def camera(at,width,elev=45,az=20,lens=60):
 a=rad(az);e=rad(elev);cam=b.data.cameras.new('Prime');cam.lens=lens;cam.sensor_fit='HORIZONTAL'
 o=b.data.objects.new('Camera',cam);s.collection.objects.link(o);s.camera=o
 v=Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))*width*lens/36
 o.location=Vector(at)+v;o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
def stage():
 for j in range(-5,6):box((0,j*8,-.5),(105,7.98,1),timber,.028,rot=(0,0,-.12))
 light((-13,-9,22),(1,.77,.53),8300,13)
 light((13,-7,12),(.64,.78,1),3100,11)
 light((-7,14,13),(1,.5,.2),10500,9)
 light((8,16,5),(1,.32,.075),3100,5)
def letter(x,y,z,parent=None,scale=1):
 p=empty('Letter',(x,y,z),parent);p.scale=(scale,)*3;p.rotation_euler.z=rad(-8)
 box((0,0,.055),(6.2,3.65,.11),page,.035,p)
 me=b.data.meshes.new('flap');me.from_pydata([(-3.05,1.8,.125),(0,-.53,.15),(3.05,1.8,.125)],[],[(0,1,2)])
 o=b.data.objects.new('Flap',me);s.collection.objects.link(o);assign(o,(0,0,0),page,p,(0,0,0))
 disk((0,-.29,.19),.58,.14,red,p,round=.063);tor((0,-.29,.25),.48,.047,red,p)
 for j in range(3):
  a=j*2*pi/3;tor((.14*cos(a),-.29+.14*sin(a),.263),.16,.024,red,p)
def tree(at=(0,0,0),turn=0,personal=False):
 p=empty('Tree of Life',at);p.rotation_euler.z=rad(turn)
 box((0,0,.26),(16,11.63,.52),walnut,.095,p)
 box((0,0,.58),(15.68,11.25,.18),alder,.04,p)
 box((0,0,2.93),(15.34,10.99,4.62),wood('b67441'),.065,p)
 box((0,0,5.25),(15.63,11.25,.19),dark,.038,p)
 box((0,0,5.68),(16,11.63,.7),alder,.10,p,art=wood('dca069','tree'))
 for a in [-1,1]:
  box((a*7.69,0,2.95),(.048,10.83,4.4),walnut,.021,p,art=wood('a26138','side'),side=0)
  for j in range(5):
   for k in [-1,1]:
    box((a*7.39,k*5.46,1+j*.91),(.55,.16,.4),dark,.025,p)
  for z in [1,4.78]:
   box((0,0,z),(15.44,11.12,.083),dark,.02,p)
  for z in [1.19,4.59]:
   disk((a*6.94,-5.55,z),.1,.11,brass,p,(90,0,0))
 box((0,-5.54,2.85),(12.44,.13,2.96),alder,.055,p,art=wood('d3a06f','name' if personal else 'side'),side=1)
 return p
s.view_settings.exposure=-.86
stage()
if scene!='laser':exec(open('set.py').read())
if scene.startswith('tree'):
 tree()
 camera((0,0,3),27.7 if scene=='treeV' else 30,47,23,60)
elif scene.startswith('name'):
 tree(personal=True)
 camera((0,-4.7,3.5),18.7 if scene=='nameV' else 19,19,-16,63)
elif scene=='laser':
 box((0,0,1),(20,11,2),alder,.07,art=wood('c48550','runes','2e1005'))
 camera((.84,0,2),12.5,34,-23,71)
else:
 exec(open('objects.py').read())
b.context.view_layer.update()
def project(v):
 q=world_to_camera_view(s,s.camera,Vector(v))
 return [q.x,1-q.y,q.z]
def poses():
 data=[]
 for i in range(109):
  lid.rotation_euler.y=rad(-i);b.context.view_layer.update()
  data.append([project(lid.matrix_world@Vector((x,y,z)))[:2] for z in (.62,0) for x,y in [(-.05,7.3),(9.95,7.3),(9.95,-7.3),(-.05,-7.3)]])
 json.dump(data,open("plates/poses.json","w"))
if scene=="book" and 0 in frames:poses()
def render(k):
 key=scene+str(k)
 folder=os.getenv('DIR','plates')
 path=root+'/'+folder+'/'+key
 if scene.startswith('secret'):json.dump([[project((x+j,-5.78,z))[:2] for x,z in [(-5.5,4.49),(5.5,4.49),(5.5,1.36),(-5.5,1.36)]] for j in (0,8)],open(path+'.json','w'))
 if scene=='fan':json.dump([project((x,y,0))[:2] for x,y in [(-10,10),(10,10),(10,-10),(-10,-10)]],open(path+'.json','w'))
 if scene=='laser':json.dump([project((x,y,2)) for x,y in [(-10,5.5),(10,5.5),(10,-5.5),(-10,-5.5)]],open(path+'.json','w'))
 if k==0 and size>900:b.ops.wm.save_as_mainfile(filepath=root+'/models/'+scene+'.blend',compress=True)
 s.render.filepath=path+'.png'
 t=time.time();b.ops.render.render(write_still=True)
 if not 'animate' in globals() or k==0:
  from depth import depth;depth(path)
  json.dump([s.camera.data.lens,list(s.camera.location),list(s.camera.rotation_euler)],open(path+'.cam','w'))
 print(key,round(time.time()-t,2),flush=True)
for k in frames:
 if 'animate' in globals():animate(k)
 render(k)
