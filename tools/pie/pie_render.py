# voices for pie.js: ElevenLabs renders joined into audio/pie1.mp3, with pie_vo.json (id -> [seconds, byte offset, length])
# lines come from the game text itself (page given as argument), so the voices always match what is on screen
import json,subprocess,urllib.request,urllib.error,os,re,time,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/vox'; os.makedirs(D,exist_ok=True)
s=open(sys.argv[1],encoding='utf-8').read()
js=lambda t: t.replace("\\'","'").replace('\\n','\n')
sc=re.search(r"const EL_SCENE=\[(.*?)\];\n",s,re.S).group(1)
L=[['s%d'%i,w,js(t)] for i,(w,t) in enumerate(re.findall(r"\['([NFA])','((?:[^'\\]|\\.)*)'\]",sc))]; assert len(L)==8
L+=[['l%d'%n,'F',js(re.search(r"const EL_L%d='((?:[^'\\]|\\.)*)';"%n,s).group(1)).replace('&','and')] for n in (1,2,3)]
of="That was toast. This is a matter for pastry. %s does a steak and ale with a proper lid, and I have my reasons. I will not be moved on this. I weigh a great deal."
L+=[['o1','F','Arthur. Burscough. I must insist on a pie.'],['o2','A','We ate at breakfast.'],['o3_bur','F',of%'The Slipway'],['o3_bsj','F',of%'The Ship Inn'],
 ['e1','N','Arthur signs each page where Eleanor has pencilled a cross. Figaro blots them with a beer mat.'],['e2','F','Signed, dated, and only one gravy stain. I shall post them before you change your mind.'],['e3','A','Figaro.'],['e4','F','Yes?'],['e5','A','Good pie.']]
CUE={'N':'[warm, quiet, unhurried] ','F':'[strong Italian accent] ','A':''}
V={'A':('dz40BqDw09W1t5J5NiLE','eleven_multilingual_v2'),'F':('iQp7gUSN85HYesMAcg3y','eleven_v3'),'N':('cjloLl0WnpclxFDaJEAR','eleven_v3')}
def tts(w,t):
    fn=f"{D}/{hashlib.md5((w+t).encode()).hexdigest()[:12]}.part.mp3"
    if os.path.exists(fn): return fn
    vid,m=V[w]
    for a in range(5):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64',data=json.dumps({'text':CUE[w]+t,'model_id':m}).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json'}),timeout=90).read(); open(fn,'wb').write(b); return fn
        except urllib.error.HTTPError as e: print(e.code,e.read()[:200],file=sys.stderr); time.sleep(3*(a+1))
    raise SystemExit('fail '+t)
def parts(w,t):  # Figaro is voiced a sentence at a time, or his accent drifts (Beau, 2026-12-22)
    out=[]
    for para in re.split(r'\n\n',t):
        para=para.replace('\n','. ').replace(',. ','. '); ps=[]
        for p in (re.split(r'(?<=[.!?]) ',para) if w=='F' and len(para)>70 else [para]):
            if ps and len(ps[-1])<28: ps[-1]+=' '+p
            else: ps.append(p)
        out+=[[p,0.12] for p in ps]; out[-1][1]=0.55
    out[-1][1]=0; return out
J={k:parts(w,t) for k,w,t in L}
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda x:tts(*x),{(w,p) for k,w,t in L for p,_ in J[k]}))
buf=b''; M={}
for k,w,t in L:
    fs=[(tts(w,p),g) for p,g in J[k]]; out=f'{D}/{k}.mp3'
    fc=''.join(f'[{i}:a]apad=pad_dur={g}[a{i}];' for i,(_,g) in enumerate(fs))+''.join(f'[a{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1'
    subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i',f] for f,_ in fs],[]),'-filter_complex',fc,'-ar','44100','-ac','1','-b:a','64k','-map_metadata','-1','-id3v2_version','0','-write_xing','0',out],check=True)
    b=open(out,'rb').read(); d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out])); M[k]=[round(d,2),len(buf),len(b)]; buf+=b
    print(k,w,round(d,1),'s',round(len(t)/d,1),'chars/s')
open(H+'/pie1.mp3','wb').write(buf); json.dump(M,open(H+'/pie_vo.json','w')); json.dump(L,open(H+'/pie_lines.json','w'),ensure_ascii=False,indent=0); print(len(buf),sum(len(x[2]) for x in L),'chars')
