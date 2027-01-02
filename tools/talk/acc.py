# how American does a voice sound? American speakers curl the r in "farm, hour, four": the third formant drops towards the second. Compared with known American and British voices.
import json,sys,numpy as np,parselmouth,subprocess,os,render
from concurrent.futures import ThreadPoolExecutor
S="The farmer parked his car near the harbour for four hours. Her mother heard the girl turn towards the door. First, the nurse burnt her fingers on the burner."
def rho(f):
    w=f+'.a.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1',w],check=True); s=parselmouth.Sound(w); os.remove(w)
    p=s.to_pitch(0.01); f0=p.selected_array['frequency']; m=np.median(f0[f0>0]); ce=5000 if m<155 else 5500
    F=s.to_formant_burg(0.01,5,ce,0.025,50); I=s.to_intensity(50,0.01); mx=I.values.max(); r=[]
    for t,h in zip(p.xs(),f0):
        if h<=0 or (I.get_value(t) or 0)<mx-20: continue
        a,b=F.get_value_at_time(2,t),F.get_value_at_time(3,t)
        if a==a and b==b: r.append((b-a,b))
    r=np.array(r); sc=(m<155) and 1.0 or 1.12
    # share of voiced time with F3 low AND close to F2 (bunched r)
    return round(float(np.mean((r[:,1]<2050*sc)&(r[:,0]<650*sc))),3)
if __name__=='__main__':
    V=render.VO; us={'US Sarah':'EXAVITQu4vr4xnSDxMaL','US Brian':'nPczCjzI2devNBz1zQrb','US Matilda':'XrExE9yKIg1WjnnlVkGX','US Eric':'cjVigY5qzO86Huf0OWal','UK George':'JBFqnCBsd6RMkjVDRZzb','UK Alice':'Xb7hH8MSUJpSbSDYk0k2','UK Daniel':'onwK4e9ZLuTAKqWW03F9','UK Lily':'pFZP5JQG7iQjIQuC4Bku'}
    J=[]
    for n,i in us.items(): V[n]=[i,'eleven_v3','',None]; V[n+' v2']=[i,'eleven_multilingual_v2','',None]
    for k in list(V):
        if k=='ann': continue
        J.append(k)
        if not k.startswith(('US','UK')) and V[k][1]=='eleven_v3' and k!='F': V[k+' v2']=[V[k][0],'eleven_multilingual_v2','',None]; J.append(k+' v2')
    def go(k):
        try: return k,rho(render.tts(k,S))
        except BaseException as e: return k,str(e)[:60]
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(go,J+[n+' v2' for n in us]))
    for k,r in R: print(k,r)
