# lines with a place in them: each line once as head + tail, each place name in two tunes (end of a sentence, and running on), cut at the word boundary from the service's own timings
import json,re,base64,urllib.request,urllib.error,time,os,hashlib,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
V=json.load(open('voices.json')); D=json.load(open('inv.json')); SR=44100
VO={'dot':'dot','sol':'sol','wren':'wren','hattie':'H'}
PL=[]
for f in('p_ll','p_lt'):
    for x in json.load(open(f+'.json')): 
        if x not in PL: PL.append(x)
PL.append('the towpath')
say=lambda t:t.replace('Tewitfield','Tyoo-it-field')
def ts(v,t,salt=''):
    vid,m,cue,st=V[v]; h=hashlib.md5((vid+m+cue+json.dumps(st)+t+salt).encode()).hexdigest()[:14]; fn=f'v/ts_{h}.json'
    if not os.path.exists(fn):
        b={'text':cue+say(t),'model_id':m}
        if st: b['voice_settings']=st
        for a in range(6):
            try:
                r=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128',data=json.dumps(b).encode(),headers={'xi-api-key':'x','Content-Type':'application/json'}),timeout=90).read(); open(fn,'wb').write(r); break
            except urllib.error.HTTPError as e:
                x=e.read()[:200]; print(e.code,x,file=sys.stderr)
                if b'quota' in x: os._exit(3)
                time.sleep(3*(a+1))
    d=json.load(open(fn)); a=d['alignment']; c=''.join(a['characters']); off=len(cue) if c.startswith(cue) and cue else 0
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-f','f32le','-ac','1','-ar',str(SR),'pipe:1'],input=base64.b64decode(d['audio_base64']),capture_output=True).stdout,np.float32)
    return x,c[off:],a['character_start_times_seconds'][off:],a['character_end_times_seconds'][off:]
def quiet(x,t,lo=.05,hi=.03):
    # the quietest 8 ms close to time t
    a=int(max(0,t-lo)*SR); b=int((t+hi)*SR); w=int(.008*SR); e=np.convolve(x[a:b+w]**2,np.ones(w),'valid'); return a+int(np.argmin(e))+w//2 if len(e) else int(t*SR)
CH=lambda L,n:[L[i:i+n] for i in range(0,len(L),n)]
E1={'at':'We had a brew at {}.'}
MID={'dot':'That cowl at {} hasn\'t moved.','sol':'Did the stretch past {} hold up?','H':'That tin at {} is mine now.'}
def names(v):
    O={}; J=[(k,c,g) for k,c in (('e',E1['at']),('m',MID.get(v))) if c for g in CH(PL,6)]
    def one(j):
        k,c,g=j; t=' '.join(c.format(p) for p in g); x,s,a,b=ts(v,t); i=0; R={}
        for p in g:
            i=s.index(' '+say(p),i)+1; z=i+len(say(p)); s0=quiet(x,a[i]); 
            e0=int(b[z]*SR)+int(.10*SR) if k=='e' else quiet(x,a[z],.02,.06)
            R[(k,p)]=x[s0:e0].copy(); i=z
        return R
    with ThreadPoolExecutor(3) as ex:
        for R in ex.map(one,J): O.update(R)
    return O
def lines(v,n):
    O={}
    def one(kt):
        k,t=kt
        if '{pl}' not in t: return k,None
        x,s,a,b=ts(v,t.replace('{pl}','Burscough')); i=s.index('Burscough'); z=i+9; fin=s[z]; tl=x[int(a[z+1]*SR)-int(.06*SR):] if fin in '.,?' else x[quiet(x,a[z],.02,.06):]
        if fin in '.,?': tl=np.concatenate([np.zeros(int(min(.55,max(.12 if fin==',' else .25,a[z+1]-b[z-1]-.16))*SR),np.float32),tl])
        return k,(x[:quiet(x,a[i])].copy(),tl.copy(),fin)
    with ThreadPoolExecutor(3) as ex:
        for k,r in ex.map(one,n.items()):
            if r: O[k]=r
    return O
def fade(x,a=.004,b=.006):
    x=x.copy(); n=int(a*SR); m=int(b*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def rms(x):
    e=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); return np.sqrt(np.mean(x[e>.2*e.max()]**2))
