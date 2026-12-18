import json,sys,urllib.request,subprocess,os,time
d=json.load(open(sys.argv[1])); out=sys.argv[2]
V={'A':('dz40BqDw09W1t5J5NiLE','eleven_multilingual_v2'),'F':('iQp7gUSN85HYesMAcg3y','eleven_v3')}
dur=[]
for i,x in enumerate(d['x']):
  fn=f"{out}/l{d['n']:02d}_{i:02d}.mp3"
  vid,model=V[x['w']]
  txt=((f"[strong Italian accent, {x['d']}] " if x.get('d') else '[strong Italian accent] ') if x['w']=='F' else (f"[{x['d']}] " if x.get('d') and model=='eleven_v3' else ''))+x['t']
  if not os.path.exists(fn):
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64",data=json.dumps({'text':txt,'model_id':model}).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json','Accept':'audio/mpeg'})
    for a in range(4):
      try: b=urllib.request.urlopen(req,timeout=90).read(); break
      except urllib.error.HTTPError as e:
        print('HTTP',e.code,e.read()[:300],flush=True); time.sleep(3*(a+1))
    else: sys.exit('fail '+fn)
    open(fn,'wb').write(b)
  dur.append(round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',fn]).decode()),2))
  print(i,dur[-1],flush=True)
json.dump(dur,open(f"{out}/dur.json",'w')); print('total',sum(dur))
