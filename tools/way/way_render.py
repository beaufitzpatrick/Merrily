# voices for way.js: ElevenLabs renders, joined into audio/way2.mp3; prints WAY_VO (key -> [seconds, byte offset, length])
import json,subprocess,urllib.request,urllib.error,os,re,time,sys
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/vox'; os.makedirs(D,exist_ok=True)
L=json.load(open(H+'/way_lines.json'))
V={'A':('dz40BqDw09W1t5J5NiLE','eleven_multilingual_v2'),'F':('iQp7gUSN85HYesMAcg3y','eleven_v3'),'N':('cjloLl0WnpclxFDaJEAR','eleven_v3')}  # N: Hattie narrates (Beau, 2026-12-24)
def tts(w,t,fn):
    if os.path.exists(fn): return
    vid,m=V[w]; m='eleven_v3' if t.startswith('[') else m; txt=('[strong Italian accent] ' if w=='F' else '')+t
    for a in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64',data=json.dumps({'text':txt,'model_id':m}).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json'}),timeout=90).read(); open(fn,'wb').write(b); return
        except urllib.error.HTTPError as e: print(e.code,e.read()[:200],file=sys.stderr); time.sleep(3*(a+1))
    raise SystemExit('fail '+fn)
def one(j):
    k,w=j[:2]; t=j[-1]; out=f'{D}/{k}.mp3'
    if os.path.exists(out): return
    parts=[t]
    if w=='F' and len(t)>70:
        parts=[]
        for p in re.split(r'(?<=[.!?]) ',t):
            if parts and len(parts[-1])<28: parts[-1]+=' '+p
            else: parts.append(p)
    fs=[]
    for i,p in enumerate(parts): f=f'{D}/{k}_{i}.part.mp3'; tts(w,p,f); fs.append(f)
    subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i',f] for f in fs],[]),'-filter_complex',''.join(f'[{i}:a]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1','-ar','44100','-ac','1','-b:a','64k','-map_metadata','-1','-id3v2_version','0','-write_xing','0',out],check=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(one,L))
buf=b''; M={}
for k,w in [x[:2] for x in L]:
    b=open(f'{D}/{k}.mp3','rb').read(); d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{D}/{k}.mp3'])); M[k]=[round(d,2),len(buf),len(b)]; buf+=b
open(H+'/way2.mp3','wb').write(buf); print(json.dumps(M)); print(len(buf),file=sys.stderr)
