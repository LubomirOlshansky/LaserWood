import subprocess as sp,numpy as np,json,glob
from scipy.signal import correlate
def mono(fn):
 a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',fn,'-vn','-ar','16000','-ac','1','-f','f32le','-']),'f')
 return a
for n,film in json.load(open('script.json')).items():
 movie=glob.glob('out/*'+n+'*.mp4')[0]
 x=mono(movie)
 marks=[]
 for item in film['captions']:
  y=mono('audio/'+item['file'])
  s=round(item['start_s']*16000)
  begin=max(0,s-3200)
  end=min(len(x),s+len(y)+3200)
  scores=correlate(x[begin:end],y,mode='valid',method='fft')
  a=begin+np.argmax(scores);off=(a-s)/16
  assert abs(off)<10,(item,off)
  marks.append([item['file'],int(a)/16000,float(off),float(np.corrcoef(y,x[a:a+len(y)])[0,1])])
 print(n,marks)
 json.dump(marks,open('work/'+n+'_sync.json','w'),indent=2)
