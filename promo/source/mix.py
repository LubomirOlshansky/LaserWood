import numpy as np,soundfile as sf,json,subprocess as sp
from scipy import signal as sig
import math,os
assert os.path.exists('audio/READY')
rate=48000
def read(name):
 a,r=sf.read('audio/'+name,dtype='float32',always_2d=True)
 if r!=rate:
  g=math.gcd(r,rate);a=sig.resample_poly(a,rate//g,r//g,axis=0)
 return a
def norm(a,db,peak=-2):
 return a*min(10**(db/20)/(np.mean(a*a)**.5+1e-7),10**(peak/20)/(np.max(np.abs(a))+1e-7))
def put(x,a,t,g=.0):
 i=round(rate*t);a=a.copy()
 if i<0:a=a[-i:];i=0
 a=a[:len(x)-i]
 n=min(len(a)//4,int(.006*rate))
 a[:n]*=np.linspace(.01,1,n)[:,None];a[-n:]*=np.linspace(1,.01,n)[:,None]
 x[i:i+len(a)]+=a*np.array([1-min(1,max(0,g)),1+max(-1,min(0,g))])
def high(a,f):
 return sig.sosfilt(sig.butter(2,f,'highpass',fs=rate,output='sos'),a,axis=0)
def master(n):
 film=json.load(open('script.json'))[n];short=n=='short';L=15 if short else 52
 vo=np.zeros((rate*L,2),'f');fx=np.zeros_like(vo);music=np.zeros_like(vo)
 t=np.arange(len(vo))/rate
 duck=np.zeros(len(vo))
 for o in film['captions']:
  a=high(read(o['file']),72)
  a=norm(a,-18.6,0)
  a=np.tanh(a*1.6)/1.6
  a=norm(a,-17.6,-2.2)
  start=o['start_s'];put(vo,a,start)
  duck=np.maximum(duck,np.interp(t-start,[-.21,.01,len(a)/rate-.15,len(a)/rate+.35],[0,1,1,0]))
 music[:]=read('music_'+n+'.mp3')[:len(vo)]
 if not short:
  put(music,music[:round(7.9*rate)]*.67,44.5)
  put(music,music[round(10*rate):round(13.95*rate)]*.42,47.67)
  music[round(50.22*rate):]*=np.linspace(1,0,len(music)-round(50.22*rate))[:,None]
 music=norm(music,-21.7 if short else -22.3,-5.2)
 music*=10**((-4.4*duck[:,None])/20)
 def sound(k,at,level,pan=0,offset=0,duration=12):
  a=read('sfx_'+str(k)+'.mp3')[round(rate*offset):round((offset+duration)*rate)]
  a=norm(high(a,55),level,min(-7,level+18))
  put(fx,a,at,pan)
 for j in range(0,L,12):sound(2,j,-40)
 sound(1,0,-28,0,.78,1.77 if short else 2.28)
 if short:
  sound(11,1.8,-30);sound(5,4.12,-26,-.09);sound(4,5.31,-34,.18);sound(10,5.56,-34,.07)
  sound(8,6.9,-33);sound(11,11.33,-34)
 else:
  sound(10,2.67,-33);sound(11,5.32,-31);sound(1,9.61,-28,-.1,.51,3.06);sound(6,13.38,-29,.11)
  sound(4,17.71,-30,.16);sound(3,18.48,-27,-.14);sound(11,20.39,-33);sound(5,23.99,-26,.08);sound(10,25.26,-34)
  sound(7,26.78,-30,-.12);sound(8,30.44,-32);sound(9,34.35,-26,.09);sound(11,37,-34);sound(6,40.04,-38);sound(11,48.34,-30)
 total=vo+music+fx
 total[-12000:]*=np.linspace(1,0,12000)[:,None]
 sf.write('work/'+n+'_premix.wav',total,rate,subtype='FLOAT')
 opt='loudnorm=I=-14.0:TP=-1.65:LRA=8:print_format=json'
 cmd=['ffmpeg','-hide_banner','-nostats','-y','-i','work/'+n+'_premix.wav','-af']
 first=sp.run(cmd+[opt,'-f','null','-'],capture_output=True,text=True,check=True).stderr
 m=json.loads(first[first.rindex('{'):])
 for k,K in [('i','I'),('lra','LRA'),('tp','TP'),('thresh','thresh')]:opt+=':measured_'+K+'='+m['input_'+k]
 opt+=':offset='+m['target_offset']+':linear=true'
 result=sp.run(cmd+[opt,'-ar','48000','-c:a','pcm_s24le','work/'+n+'_mix.wav'],capture_output=True,text=True,check=True).stderr
 print(n,result[result.rindex('{'):])
for n in ('short','long'):master(n)
