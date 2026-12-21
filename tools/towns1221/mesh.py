import numpy as np, struct
from PIL import Image
def read(path):
    px=np.asarray(Image.open(path).convert('RGB')).reshape(-1); n_=int.from_bytes(px[:4].tobytes(),'little'); buf=px[4:4+n_]
    nV=int.from_bytes(buf[:4].tobytes(),'little'); assert nV>=0x80000000; nV&=0x7fffffff; nI=int.from_bytes(buf[4:8].tobytes(),'little'); src=buf[8:]; o_=0; cols=[]
    for off in range(5):
        lo=src[o_:o_+nV].astype(np.uint32); hi=src[o_+nV:o_+2*nV].astype(np.uint32); o_+=2*nV; cols.append((np.cumsum(lo+(hi<<8))&65535).astype(np.uint16))
    nrm=[]
    for off in range(3): nrm.append((np.cumsum(src[o_:o_+nV].astype(np.uint32))&255).astype(np.uint8)); o_+=nV
    b_=[src[o_+i*nI:o_+(i+1)*nI].astype(np.uint64) for i in range(4)]; I=(np.cumsum(b_[0]|(b_[1]<<8)|(b_[2]<<16)|(b_[3]<<24))&0xffffffff).astype(np.int64).reshape(-1,3)
    P=np.stack([c.view(np.int16) for c in cols[:3]],1).astype(np.float64)/32767*160; UV=np.stack(cols[3:5],1).astype(np.float64)/65535; N=np.stack(nrm,1).view(np.int8).astype(np.float64)/127
    return P,UV,I,N
def write(Pn,Nn,Un,In,path):
    vp=np.round(np.clip(Pn/160,-1,1)*32767).astype(np.int16).view(np.uint16); vu=np.round(np.clip(Un,0,1)*65535).astype(np.uint16); vn=np.round(np.clip(Nn,-1,1)*127).astype(np.int8).view(np.uint8)
    planes=[]
    for c in [vp[:,0],vp[:,1],vp[:,2],vu[:,0],vu[:,1]]:
        dv=np.diff(c,prepend=np.uint16(0)).astype(np.uint16); planes+=[(dv&255).astype(np.uint8),(dv>>8).astype(np.uint8)]
    for k in range(3): planes.append(np.diff(vn[:,k],prepend=np.uint8(0)).astype(np.uint8))
    ix=In.reshape(-1).astype(np.uint32); di=np.diff(ix,prepend=np.uint32(0)).astype(np.uint32)
    for k in range(4): planes.append(((di>>(8*k))&255).astype(np.uint8))
    out=struct.pack('<II',len(Pn)|0x80000000,len(ix))+b''.join(p.tobytes() for p in planes)
    data=struct.pack('<I',len(out))+out; Wd=2048; Ht=-(-len(data)//(Wd*3)); a2=np.zeros(Wd*Ht*3,np.uint8); a2[:len(data)]=np.frombuffer(data,np.uint8)
    Image.fromarray(a2.reshape(Ht,Wd,3)).save(path)
