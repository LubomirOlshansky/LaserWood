import sys,json,subprocess as sp,os
for n in sys.argv[1:]:
 s=json.load(open('script.json'))[n]
 files=[f'work/{n}_{i:02d}.mp4' for i in range(len(s['shots']))]
 for fn,shot in zip(files,s['shots']):
  frames=int(sp.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',fn]))
  assert frames==round((shot['end_s']-shot['start_s'])*30),(frames,shot)
 open('work/'+n+'.txt','w').write(''.join('file '+os.path.basename(fn)+'\n' for fn in files))
 dim='1080x1920' if n=='short' else '1920x1080'
 fn=f'out/laserwood_{n}_{dim}.mp4'
 sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',f'work/{n}.txt','-i',f'work/{n}_mix.wav','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title=LaserWoodUA | A secret with their name on it',fn],check=True)
