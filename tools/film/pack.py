import sys,json,re,subprocess,os,hashlib
sys.path.insert(0,'/tmp/fm'); from keys import s,key,D
c=open('/mnt/project-files/game/audio/vox-c2.mp3','rb').read(); c=c[len(c)-2755776:]; print('c2 sha',hashlib.sha256(c).hexdigest()[:8],'want 28b705cd')
i=s.index('const VOX_CH='); CH=json.JSONDecoder().raw_decode(s,i+13)[0]; old=[c_ for c_ in CH if c_['n']==6][0]
L=json.load(open('/mnt/project-files/figaro-film/tools/lines.json'))['lancaster']
new=[{'w':w,'t':t,'d':None} for k,w,t,_,_ in L]; new.insert(8,{'w':'-','d':'pause; the night, and the sound of water'}); new[-2]['d']=[x for x in old['x'] if x.get('t')=='Every time.'][0]['d']
nk={key(x['w'],x['t']) for x in new if 't' in x}
dead=[key(x['w'],x['t']) for x in old['x'] if 't' in x and len(x['t'])>30 and key(x['w'],x['t']) not in nk and s.count(json.dumps(x['t'])[1:-1])==1]
dead=[k for k in dead if k in D and D[k][1]=='c2']; print('dropped',len(dead),sum(D[k][3] for k in dead))
AF='silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse,loudnorm=I=-17:TP=-1.5:LRA=11'
def enc(f,o):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',AF,'-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','32k','-compression_level','0','-map_metadata','-1','-id3v2_version','0','-write_xing','0',o],check=True); return open(o,'rb').read()
buf=bytearray(); M={}
for k,e in sorted(((k,e) for k,e in D.items() if e[1]=='c2' and k not in dead),key=lambda x:x[1][2]): M[k]=[e[0],'c3',len(buf),e[3]]; buf+=c[e[2]:e[2]+e[3]]
add=[(k,w,t,'/mnt/project-files/figaro-film/vox/'+k+'.mp3') for k,w,t,_,_ in L if key(w,t) not in M]
add+=[('ti','N','Chapter 6. Lancaster. A Newspaper.','title.mp3')]+[(k,w,t,f'/tmp/rv/{k}.mp3') for k,w,t in (('n1','N','Figaro steps off the edge and vanishes up to the moustache.'),('n2','F','I say: just? I have a moustache.'),('n3','N','Figaro adjusts his moustache, which means he is enjoying himself.'))]
for k,w,t,f in add: b=enc(f,k+'.o.mp3'); M[key(w,t)]=[round(len(b)/4000,2),'c3',len(buf),len(b)]; buf+=b; print(k,len(b)/4000,t[:50])
os.makedirs('/home/user/pub/out/film/audio',exist_ok=True); open('/home/user/pub/out/film/audio/vox-c3.mp3','wb').write(buf)
json.dump({'vo':M,'dead':dead,'len':len(buf),'x':new},open('film_vo.json','w'),separators=(',',':'),ensure_ascii=False); print(len(buf))
