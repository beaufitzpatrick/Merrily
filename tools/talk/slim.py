# older 64 kbps speech (the Cream Teas, the Honesty Box, the pie at Burscough) at the same 24 kHz mono 32 kbps as the rest
import json,re,base64,subprocess,os,glob
from concurrent.futures import ThreadPoolExecutor
S='/home/user/w/src/'; O='/home/user/pub/audio/'; os.makedirs(O+'hb2',exist_ok=True)
def enc(b): return subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','32k','-compression_level','0','-map_metadata','-1','-id3v2_version','0','-write_xing','0','-f','mp3','pipe:1'],input=b,capture_output=True,check=True).stdout
with ThreadPoolExecutor(4) as ex:
    T=json.load(open(S+'tea.json')); R=dict(zip(T,ex.map(lambda v:base64.b64encode(enc(base64.b64decode(v))).decode(),T.values()))); json.dump(R,open(O+'tea2.json','w'),separators=(',',':'))
    F=glob.glob(S+'hb/*.mp3'); [open(O+'hb2/'+os.path.basename(f),'wb').write(b) for f,b in zip(F,ex.map(lambda f:enc(open(f,'rb').read()),F))]
    s=open('/home/user/w/t_c.html',encoding='utf-8').read(); V=json.loads(re.search(r'^const PIE_VO=(\{.*?\}), PIE_LEN',s,re.M).group(1)); b=open(S+'pie1.mp3','rb').read(); N={}; buf=b''
    for (k,e),r in zip(V.items(),ex.map(lambda e:enc(b[e[1]:e[1]+e[2]]),V.values())): N[k]=[e[0],len(buf),len(r)]; buf+=r; assert abs(len(r)/4000-e[0])<.25,(k,e,len(r)/4000)
open(O+'pie2.mp3','wb').write(buf); json.dump({'old':V,'vo':N,'len':len(buf)},open('/mnt/project-files/game/pat/talk_pie.json','w'))
print(os.path.getsize(O+'tea2.json'),sum(map(os.path.getsize,glob.glob(O+'hb2/*'))),len(buf),len(F))
