exec(open('/tmp/fs/mk.py').read().split("y=L('y2.mp3')")[0])
y=L('y2.mp3'); n=L('n1.mp3'); o=y.copy()
def xf(a,b,A,B):  # A until a, B after b, equal gain
    i,j=s(a),s(b); w=((1-np.cos(np.linspace(0,np.pi,j-i)))/2)[:,None]; return A[i:j]*(1-w)+B[i:j]*w
o[s(73.46):s(80.3)]=n[s(73.46):s(80.3)]
o[s(73.46):s(73.60)]=xf(73.46,73.60,y,n); o[s(80.1):s(80.3)]=xf(80.1,80.3,n,y)
W(o,'old.mp3'); z=L('old.mp3'); print(len(y)/R,len(z)/R,'peak',abs(z).max())
d=abs(z[:min(len(z),len(y))]-y[:min(len(z),len(y))]).max(1); k=np.where(d>.15)[0]/R; print('changed',k.min(),k.max())
for a,b in((73,74.3),(79.8,80.6)):
    print([round(float(20*np.log10(np.sqrt((z[i:i+2205].mean(1)**2).mean())+1e-9))) for i in range(s(a),s(b),2205)])
