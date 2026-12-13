from PIL import Image,ImageDraw,ImageFont
import cv2,json,glob,sys,numpy as np,subprocess as sp
cv2.setNumThreads(1)
for n in sys.argv[1:]:
 v=n=='short'
 fn=glob.glob('out/*'+n+'*.mp4')[0]
 times=[.24,1.24,2.3,3.91,4.86,5.89,7.83,9.22,10.64,11.95,13.72,14.68] if v else [.61,3.45,7.55,11.22,14.72,17.7,19.6,21.4,22.55,25.65,28.55,32.52,35.83,38.32,41.32,45.8,49.12,51.6]
 w,h=(348,618) if v else (536,302);nx=4 if v else 3;ny=len(times)//nx
 im=Image.new('RGB',((w+18)*nx+18,(h+49)*ny+102),(22,18,16))
 d=ImageDraw.Draw(im);font=ImageFont.truetype('assets/Cormorant.ttf',48)
 small=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',19)
 d.text((20,18),'LaserWoodUA',fill='#efc08b',font=font)
 d.text((im.width-25,48),('PORTRAIT     /     15 S' if v else 'LANDSCAPE     /     52 S')+'     /     30 FPS',font=small,anchor='rm',fill='#e4d7cf')
 cap=cv2.VideoCapture(fn)
 for k,t in enumerate(times):
  f=round(t*30);cap.set(cv2.CAP_PROP_POS_FRAMES,f);ok,a=cap.read();assert ok
  a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
  x=(w+18)*(k%nx)+18;y=88+(h+49)*(k//nx)
  im.paste(Image.fromarray(a[:,:,::-1]),(x,y))
  d.text((x+1,y+h+8),'00:%02d:%02d'%(f//30,f%30),fill='#dcb982',font=small)
 im.save('out/contact_sheet_'+n+'.jpg',quality=94)
 res=sp.run(['ffmpeg','-hide_banner','-threads','2','-i',fn,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_frames,duration,sample_rate,channels','-of','json',fn]))
 assert info['streams'][0]['nb_frames']==('450' if v else '1560')
 log=json.dumps(info,indent=2)+'\n'+res.stderr.split('Summary:')[-1]
 open('work/'+n+'_qc.txt','w').write(log);print(log)
