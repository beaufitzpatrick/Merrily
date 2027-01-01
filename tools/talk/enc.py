# packs of speech at 24 kHz mono 32 kbps: old packs (p,c,d) re-encoded slice by slice, and the new lines
import json,subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor
A='/mnt/project-files/game/audio/'; W='/home/user/w/'; OUT='/home/user/pub/audio/'
s=open(W+'c.html',encoding='utf-8').read()
VD=json.loads(re.search(r'^const VOX_DUR=(\{.*?\});',s,re.M).group(1)); PK=json.loads(re.search(r'^const VOX_PK=(\{.*?\});',s,re.M).group(1)); print(PK,len(VD))
def enc(src,dst,af=None):
    if not os.path.exists(dst): subprocess.run(['ffmpeg','-v','error','-y','-i',src,*(['-af',af] if af else []),'-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','32k','-compression_level','0','-map_metadata','-1','-id3v2_version','0','-write_xing','0',dst],check=True)
    return open(dst,'rb').read()
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def old():
    F={'p':'vox-p.2026-12-04.bin','c':'vox-c.published.bin','d':'vox-d.mp3'}; M={}; PK2={}
    for i,fn in F.items():
        b=open(A+fn,'rb').read(); sh=len(b)-PK[i]; K=[(k,e) for k,e in VD.items() if e[1]==i]; K.sort(key=lambda x:x[1][2])
        def one(x):
            k,e=x; a=e[2]+sh if e[2] else 0; p=f'{W}old/{k}.src.mp3'; open(p,'wb').write(b[a:e[2]+sh+e[3]]); return enc(p,f'{W}old/{k}.mp3')
        with ThreadPoolExecutor(4) as ex: R=list(ex.map(one,K))
        buf=b''
        for (k,e),r in zip(K,R): M[k]=[i,e[2],e[3],e[0],i+'2',len(buf),len(r)]; buf+=r
        open(OUT+f'vox-{i}2.mp3','wb').write(buf); PK2[i+'2']=len(buf); print(i,len(b),'->',len(buf))
    json.dump({'m':M,'pk':PK2},open(W+'talk_old.json','w'),separators=(',',':'))
def new():
    L=[l for l in json.load(open(W+'lines.json')) if os.path.exists(f"{W}v/{l['k']}.wav")]
    pk=lambda l:'p' if l['src'].startswith('pub') else 'q' if l['src'].startswith('post') else 'j' if re.match(r'jobs|rev',l['src']) else 'v' if l['src'].startswith('neigh') else 'm' if l['src'].startswith('mem') else 'l' if l['src'].startswith('let') else 'n'
    # level every line to the same loudness, trim dead air at both ends
    af='silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse,loudnorm=I=-17:TP=-1.5:LRA=11'
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda l:(enc(f"{W}v/{l['k']}.wav",f"{W}v/{l['k']}.out.mp3",af),os.path.getsize(f"{W}v/{l['k']}.out.mp3")/4000),L))
    B={}; M={}; 
    for l,(r,d) in zip(L,R): i=pk(l); b=B.setdefault(i,bytearray()); M[l['k']]=[round(d,2),VER+i,len(b),len(r)]; b+=r
    for i,b in B.items(): open(OUT+f'vox-{VER}{i}.mp3','wb').write(b); print(i,len(b)/2**20)
    json.dump({'d':M,'pk':{VER+i:len(b) for i,b in B.items()}},open(W+'talk_new.json','w'),separators=(',',':')); print(len(M),sum(v[0] for v in M.values()),'s',sum(len(b) for b in B.values())/2**20,'MiB')
VER='t2'
if 'old' in sys.argv: old()
if 'new' in sys.argv: new()
