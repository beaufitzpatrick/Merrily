import json,subprocess,urllib.request,urllib.error,os,re,time,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
D='/home/user/w/v'; VO=json.load(open('/home/user/w/voices.json'))
def say(t):
    t=re.sub(r'Tewitfield','Tyoo-it-field',t); t=re.sub(r'\bcill(s?)\b',r'sill\1',t); t=re.sub(r'\bwinding hole','winnding hole',t)
    t=re.sub(r'^\.\.\. ?','',t); t=re.sub(r'\s*\bx+$','',t); return t
def tts(v,t):
    vid,m,cue,st=VO[v]; h=hashlib.md5((vid+m+cue+json.dumps(st)+t).encode()).hexdigest()[:14]; fn=f'{D}/{h}.part.mp3'
    if os.path.exists(fn): return fn
    for a in range(6):
        try:
            body={'text':cue+t,'model_id':m}
            if st: body['voice_settings']=st
            b=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128',data=json.dumps(body).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json'}),timeout=90).read(); open(fn,'wb').write(b); return fn
        except urllib.error.HTTPError as e:
            x=e.read()[:300]; print(e.code,x,file=sys.stderr)
            if b'quota' in x: os._exit(3)
            time.sleep(3*(a+1))
        except Exception as e: print(e,file=sys.stderr); time.sleep(3)
    raise SystemExit('fail '+t)
def parts(v,t):
    t=say(t); ps=[]
    for p in (re.split(r'(?<=[.!?]) ',t) if v=='F' and len(t)>70 else [t]):
        if ps and len(ps[-1])<28: ps[-1]+=' '+p
        else: ps.append(p)
    return ps
def line(v,t,out):
    if os.path.exists(out): return
    fs=[tts(v,p) for p in parts(v,t)]
    fc=''.join(f'[{i}:a]apad=pad_dur={0.12 if i<len(fs)-1 else 0}[a{i}];' for i in range(len(fs)))+''.join(f'[a{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1'
    tmp=out+'.tmp.wav'; subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i',f] for f in fs],[]),'-filter_complex',fc,'-ar','44100','-ac','1',tmp],check=True); os.rename(tmp,out)
if __name__=='__main__':
    want=set(sys.argv[1].split(',')); L=[l for l in json.load(open('/home/user/w/lines.json')) if l['v'] in want and '{' not in l['t']]
    n=int(sys.argv[2]) if len(sys.argv)>2 else 10**9; L=L[:n]; t0=time.time(); c=[0]
    def f(l): line(l['v'],l['t'],f"{D}/{l['k']}.wav"); c[0]+=1
    with ThreadPoolExecutor(8) as ex: list(ex.map(f,L))
    print('done',c[0],round(time.time()-t0),'s')
