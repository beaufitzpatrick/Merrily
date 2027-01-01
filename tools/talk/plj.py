# joins measured against the same sentence spoken whole: pitch step and loudness step across the cut, and the words by speech recognition
import random,chk,parselmouth,difflib,soundfile as sf
from plc import *
random.seed(4); chk.init()
def f0(x,t,side):
    s=parselmouth.Sound(x.astype(float),SR); p=s.to_pitch(.01,70,450); xs=p.xs(); f=p.selected_array['frequency']; w=[q for a,q in zip(xs,f) if q>0 and (t-.22<a<t if side<0 else t<a<t+.22)]; return np.median(w) if w else None
def asr(x):
    y=np.interp(np.arange(0,len(x),SR/16000),np.arange(len(x)),x).astype(np.float32); s=chk.R.create_stream(); s.accept_waveform(16000,np.concatenate([y,np.zeros(8000,np.float32)])); chk.R.decode_stream(s); return s.result.text
def build(N,Q,k,p):
    h,t,f=Q[k]; m=N[('e' if f in '.,?' else 'm',p)]; m=m*min(2,max(.5,rms(h)/rms(m))); return np.concatenate([fade(h),fade(m),fade(t)]),len(h)/SR
if __name__=='__main__':
    A=[];B=[]
    for nb,v in VO.items():
        n=next(x for x in D['NEIGH'] if x['id']==nb)['recall']; N=names(v); Q=lines(v,n)
        for k in Q:
            p=random.choice(PL); y,c=build(N,Q,k,p); a,b=f0(y,c,-1),f0(y,c,1); st=12*np.log2(b/a) if a and b else 99; t=n[k].replace('{pl}',p); h=asr(y); r=difflib.SequenceMatcher(None,chk.nz(t),chk.nz(h)).ratio()
            vid=V[v]; x,s,sa,_=ts(v,n[k].replace('{pl}','Burscough')); cc=sa[s.index('Burscough')]; a,b=f0(x,cc,-1),f0(x,cc,1); st0=12*np.log2(b/a) if a and b else 99
            A.append(st);B.append(st0); print(nb,k,p,'step %.1f whole %.1f'%(st,st0),round(r,2),round(len(N[('e',p)])/SR,2),'' if r>.85 else h); sf.write(f'v/plj_{nb}_{k}.wav',y,SR)
    f=lambda L:[round(float(np.percentile(np.abs([x for x in L if x!=99]),q)),1) for q in(50,90)]; print('joined',f(A),'whole',f(B))
