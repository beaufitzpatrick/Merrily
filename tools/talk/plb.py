# pack: every piece as its own little mp3, padded at the end; the page decodes them, joins the sound and plays one file
import glob
from plc import *
from k36 import key
S24=24000; buf=bytearray(); REF={}
def ref(v):
    L=[l for l in json.load(open('lines.json')) if l['v']==v and os.path.exists(f"v/{l['k']}.out.mp3")][:25]
    return float(np.median([rms(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"v/{l['k']}.out.mp3",'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)) for l in L]))
def enc(x):
    pcm=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','pipe:0','-ar','24000','-f','f32le','pipe:1'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout; n=len(pcm)//4
    pcm+=bytes(4*1900); m=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar','24000','-i','pipe:0','-c:a','libmp3lame','-b:a','32k','-compression_level','0','-map_metadata','-1','-id3v2_version','0','-write_xing','0','-f','mp3','pipe:1'],input=pcm,capture_output=True,check=True).stdout
    return m,n
Z=[]
def add(x): r=[]; Z.append((r,x)); return r
cal=np.zeros(int(.3*SR),np.float32); cal[int(.1*SR):]=.5*np.sin(2*np.pi*600*np.arange(len(cal)-int(.1*SR))/SR); T={'c':add(cal),'n':{},'q':{},'d':{},'p':PL}
lim=lambda x,g:x*min(g,.89/np.abs(x).max())
for nb,v in VO.items():
    R=ref(v); n=next(x for x in D['NEIGH'] if x['id']==nb)['recall']; N=names(v); Q=lines(v,n)
    T['n'][nb]=[[add(fade(lim(N[(c,p)],R/rms(N[(c,p)])))) if (c,p) in N else 0 for c in('e','m')] for p in PL]
    T['q'][nb]={}
    for k,(h,t,f) in Q.items(): g=R/rms(np.concatenate([h,t])); T['q'][nb][k]=[add(fade(lim(h,g))),add(fade(lim(t,g))),0 if f in '.,?' else 1]
    T['d'][nb]={}
    for a in [*(f'{i} days' for i in range(2,10)),'weeks']:
        x,s,b,e=ts(v,f'That was {a} back, at Burscough. And here we both are at Skipton. It\'s a small canal.'); i=s.index('Burscough'); z=i+9; h=x[:quiet(x,b[i])]; g=R/rms(h); T['d'][nb][a]=add(fade(lim(h,g)))
        if a=='3 days':
            j=s.index('Skipton'); y=j+7; g1=np.zeros(int(.3*SR),np.float32); m=np.concatenate([g1,x[int(b[z+1]*SR)-int(.06*SR):quiet(x,b[j])]]); u=np.concatenate([g1,x[int(b[y+1]*SR)-int(.06*SR):]]); T['d'][nb]['m']=add(fade(lim(m,g))); T['d'][nb]['t']=add(fade(lim(u,g)))
    print(nb,round(R,3),len(buf))
with ThreadPoolExecutor(4) as ex:
    for (r,_),(m,n) in zip(Z,ex.map(lambda z:enc(z[1]),Z)): r+=[len(buf),len(m),n]; buf.extend(m)
open('/home/user/pub/audio/vox-t2r.mp3','wb').write(buf); T['len']=len(buf); json.dump(T,open('/mnt/project-files/game/pat/talk_places.json','w'),separators=(',',':')); print(len(buf)/2**20,len(json.dumps(T)))
