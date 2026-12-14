from camera import *
from moves import atmosphere
from cards import Typeset,script
import sys,time,subprocess,os
def movie(film,rev,sample=False,spanrange=None):
 v=film=='short';typ=Typeset(v,rev);w,h=typ.w,typ.h
 clips=script[film]['shots']
 for j,item in enumerate(clips):
  n=item['scene'];start=round(item['start_s']*30);count=round(item['end_s']*30)-start
  if spanrange and j not in spanrange:continue
  tick=time.time()
  try:shot=Shot(n,v,w,h,count/30)
  except Exception as err:
   if not sample:raise
   print(n,err);continue
  if not sample:
   fn=f'work/{film}_{j:02d}.mp4'
   enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-threads','1','-filter_threads','1','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','pipe:0','-vf','scale=out_color_matrix=bt709,format=yuv420p','-vcodec','libx264','-crf','15','-preset','veryfast','-threads','2','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',fn],stdin=subprocess.PIPE)
  for i in ([round((.72 if n in ('book','secret','fan') else .43)*count)] if sample else range(count)):
   frame=shot.render(i)
   if rev>=2:frame=atmosphere(frame,n,i/count,i/30)
   frame=typ.drawon(frame,n,i+start,i,count)
   if sample:
    cv2.imwrite(f'work/r{rev}_{film}{j:02d}.jpg',cv2.resize(frame,(405,720) if v else (768,432),interpolation=cv2.INTER_AREA))
   else:enc.stdin.write(frame.tobytes())
  if not sample:
   enc.stdin.close();assert enc.wait()==0
  print(film,n,round(time.time()-tick,2),flush=True)
 json.dump(typ.bounds,open(f'work/{film}_glyphs_{rev}.json','w'))
if __name__=='__main__':movie(sys.argv[1],int(sys.argv[2]),sys.argv[3]=='test',list(map(int,sys.argv[4:])))
