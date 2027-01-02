import numpy as np,subprocess,sys; sys.path.insert(0,'/tmp/fs')
R=44100
def L(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def W(x,f): subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar','44100','-i','-',*([] if f.endswith('wav') else ['-b:a','192k']),f],input=x.astype(np.float32).tobytes())
s=lambda t:int(t*R)
def hit(x,a,b):
    m=x[s(a):s(b)].mean(1); e=np.abs(np.diff(m)); k=np.convolve(e,np.ones(220)/220,'same'); r=k[440:]/(k[:-440]+1e-4); return a+np.argmax(r)/R
y=L('y2.mp3')[:s(55.95)]; n=s(.55); y[-n:]*=(np.cos(np.linspace(0,np.pi,n))[:,None]+1)/2
W(y,'ys1.mp3')
x=L('y1.mp3'); h0=hit(x,55.72,55.95); h1=hit(x,163.85,164.1); print('hits',h0,h1)
t=x[s(h1)-s(.01):]; a=x[:s(h0)+s(.09)].copy(); k=s(.10); a[-k:]*=np.linspace(1,0,k)[:,None]; t=t.copy(); q=s(.01); t[:q]*=np.linspace(0,1,q)[:,None]
at=s(h0)-s(.01); o=np.zeros((at+len(t),2),np.float32); o[:len(a)]+=a; o[at:]+=t; o=np.clip(o,-1,1); o=o[:at+s(4.5)]; f=s(1); o[-f:]*=np.linspace(1,0,f)[:,None]
print('peak',np.abs(o).max(),'max near join',np.abs(o[at-2000:at+8000]).max()); W(o,'ys2.mp3')
for f in('ys1.mp3','ys2.mp3'):
    z=L(f); m=z[s(53.5):].mean(1); print(f,len(z)/R,[round(20*np.log10(np.sqrt((m[i:i+4410]**2).mean())+1e-9)) for i in range(0,len(m)-4409,4410)])
