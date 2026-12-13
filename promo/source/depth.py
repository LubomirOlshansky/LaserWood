import bpy as b,numpy as np,sys,os,ctypes as ct
def depth(path):
 s=b.context.scene;cam=s.camera;graph=b.context.evaluated_depsgraph_get()
 w=s.render.resolution_x;h=s.render.resolution_y;F=w*cam.data.lens/36
 d=np.full((h,w),200,np.float32);dll=ct.CDLL(os.getcwd()+'/work/depth.so')
 for ob in graph.objects:
  if ob.type not in ('MESH','CURVE') or ob.hide_render:continue
  m=ob.to_mesh();A=np.asarray(cam.matrix_world.inverted()@ob.matrix_world,dtype='f')
  v=np.empty((len(m.vertices),3),'f');m.vertices.foreach_get('co',v.ravel())
  v=v@A[:3,:3].T+A[:3,3]
  v[:,2]*=-1
  v[:,0]=w*.5+v[:,0]*F/v[:,2];v[:,1]=h*.5-v[:,1]*F/v[:,2]
  ix=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',ix)
  if len(ix):dll.draw(ct.c_void_p(d.ctypes.data),w,h,ct.c_void_p(v.ctypes.data),len(ix)//3,ct.c_void_p(ix.ctypes.data))
  ob.to_mesh_clear()
 np.save(path+'.z',d)
if __name__=='__main__':
 for n in sys.argv[1:]:
  b.ops.wm.open_mainfile(filepath=os.path.abspath('models/'+n+'.blend'))
  depth('plates/'+n+'0')
