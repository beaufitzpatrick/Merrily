# lesson voices at 24 kHz mono 32 kbps, like the other speech; pictures byte for byte as they were: lessons/pNN.mp3 -> lessons/qNN.mp3 and talk_lsn.json
import json,os,subprocess
from concurrent.futures import ThreadPoolExecutor
s=open('c.html').read(); J=json.JSONDecoder().raw_decode; d=J(s,s.index('LSN_DATA=')+9)[0]; P=J(s,s.index('LSN_PI=')+7)[0]; T={}; O='/home/user/pub/lessons/'; os.makedirs(O,exist_ok=True)
def enc(a):
    n,i,b=a; o=f'lesq/{n}_{i}.mp3'
    if not os.path.exists(o):
        r=subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','32k','-compression_level','0','-map_metadata','-1','-id3v2_version','0','-write_xing','0','-f','mp3','pipe:1'],input=b,capture_output=True,check=True).stdout; open(o,'wb').write(r)
    return open(o,'rb').read()
for L in d:
    n=L['n']; B=open(f'les/p{n:02d}.mp3','rb').read(); v=L['pk']['v']
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(enc,[(n,i,B[a:a+l]) for i,(a,l) in enumerate(v)]))
    b=b''; nv=[]
    for r in R: nv.append([len(b),len(r)]); b+=r
    sh=len(b)-P[str(n)][0][0]; np=[[a+sh,l] for a,l in P[str(n)]]; b+=B[P[str(n)][0][0]:]
    assert b[np[-1][0]:np[-1][0]+np[-1][1]]==B[P[str(n)][-1][0]:P[str(n)][-1][0]+P[str(n)][-1][1]] and len(b)==np[-1][0]+np[-1][1]
    for i,x in enumerate(L['x']):
        if x.get('s') and abs(len(R[i])/4000-x['s'])>.2: print('len',n,i,x['s'],len(R[i])/4000)
    open(O+f'q{n:02d}.mp3','wb').write(b); T[n]={'o':v,'v':nv,'po':P[str(n)],'p':np}
json.dump(T,open('talk_lsn.json','w'),separators=(',',':')); print(sum(os.path.getsize('les/'+f) for f in os.listdir('les'))/2**20,'->',sum(os.path.getsize(O+f) for f in os.listdir(O))/2**20)
