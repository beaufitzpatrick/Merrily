import re,json,subprocess,urllib.request,os,time,base64
from concurrent.futures import ThreadPoolExecutor
src=open('/mnt/project-files/game/pat/craft.js').read(); blk=src[src.index('const TEA_X='):src.index('// ---- a list for every other lesson')]
X=json.loads(subprocess.check_output(['node','-e',blk.replace('const TEA_X=','const T=')+';console.log(JSON.stringify(T))']))
V={'A':('dz40BqDw09W1t5J5NiLE','eleven_multilingual_v2'),'F':('iQp7gUSN85HYesMAcg3y','eleven_v3')}
D='/mnt/project-files/lessons/tea/vox'
def tts(w,t,fn):
    if os.path.exists(fn): return
    vid,model=V[w]; txt=('[strong Italian accent] ' if w=='F' else '')+t
    for a in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64',data=json.dumps({'text':txt,'model_id':model}).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json'}),timeout=90).read(); open(fn,'wb').write(b); return
        except urllib.error.HTTPError as e: print(e.code,e.read()[:200]); time.sleep(3*(a+1))
    raise SystemExit('fail '+fn)
def one(j):
    k,w,t=j; out=f'{D}/{k}.mp3'
    if os.path.exists(out): return
    parts=[t]
    if w=='F' and len(t)>90:
        parts=[]
        for p in re.split(r'(?<=[.!?]) ',t):
            if parts and len(parts[-1])<28: parts[-1]+=' '+p
            else: parts.append(p)
    fs=[]
    for i,p in enumerate(parts): f=f'/tmp/tea_{k}_{i}.mp3'; tts(w,p,f); fs.append(f)
    inp=sum([['-i',f] for f in fs],[]); subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',''.join(f'[{i}:a]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1','-ar','44100','-b:a','64k',out],check=True)
jobs=[(k+(str(i) if len(x)>1 else ''),w,t) for k,x in X.items() for i,(w,t) in enumerate(x)]
with ThreadPoolExecutor(3) as ex: list(ex.map(one,jobs))
J={k:base64.b64encode(open(f'{D}/{k}.mp3','rb').read()).decode() for k,_,_ in jobs}
for k,_,t in jobs: print(k,subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{D}/{k}.mp3']).decode().strip()[:5],t[:50])
json.dump(J,open('/home/user/merrily/audio/tea.json','w')); print(os.path.getsize('/home/user/merrily/audio/tea.json'))
