# lighter game, same picture (1 January 2027). Run before pie_apply.py; safe to run twice.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p).read(); n0=len(s)
def rep(old,new):
    global s
    if new in s: return
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def ins(tag,text,anchor,after=False):
    global s
    s=re.sub(r'/\*<%s>\*/.*?/\*</%s>\*/'%(tag,tag),'',s,flags=re.S); assert s.count(anchor)==1,(tag,s.count(anchor)); b='/*<%s>*/%s/*</%s>*/'%(tag,text,tag); s=s.replace(anchor,anchor+b if after else b+anchor)
# one file a lesson: voice, then pictures, byte for byte (was base64 text, a third larger)
ins('LNPK','const LSN_PI='+open(D+'/pics.json').read().strip()+';','function lsnLoad(L){')
rep("const f='lessons/'+lsnKey(L), get=","const f='lessons/p'+String(L.n).padStart(2,'0'), get=")
rep("return k.p=Promise.all([get(f+'.json','json'),get(f+'.mp3','arrayBuffer').catch(()=>null)]).then(([j,b])=>{","return k.p=get(f+'.mp3','arrayBuffer').then(b=>{")
rep("k.i=j.i.map(s=>URL.createObjectURL(new Blob([bin(s)],{type:'image/webp'})));","k.i=LSN_PI[L.n].map(o=>URL.createObjectURL(new Blob([b.slice(o[0],o[0]+o[1])],{type:'image/webp'})));")
# houses kept between frames
rep('function buildingGL(b,p,d,nightOn,sl){ if(b.poly)','function buildingGL(b,p,d,nightOn,sl){ return mzBuilding(b,p,d,nightOn,sl); }\nfunction buildingGL_(b,p,d,nightOn,sl){ if(b.poly)')
ins('LNJS',open(D+'/lean.js').read(),'function buildingGL(b,p,d,nightOn,sl){ return')
a=s.index('function profile(i,tun){'); z=s.index('return g[key]=P; }',a); f=s[a:z]
if 'mzProf' not in f:
    g=f.replace('const P=new Array(NP); const put=(j,l,h)=>{ P[j]=WP(s,l,h); };','const Q=mzProf(s,tun,()=>{ const Q=new Array(NP); const put=(j,l,h)=>{ Q[j]=[l,h]; };'); assert g!=f
    s=s[:a]+g+'return Q; }); const P=new Array(NP); for(let j=0;j<NP;j++) P[j]=WP(s,Q[j][0],Q[j][1]); '+s[z:]
rep('function personGL(F0,a,b,c,w,o){  o=o||{};','function personGL(F0,a,b,c,w,o){  MZ.no++; o=o||{};')
# trees: per pass
rep("inst:new Float32Array(4096*8),n:0,gen:2}; }","inst:new Float32Array(4096*8),n:0,gen:2,...vcBound(out)}; }")
ins('LNVB','function vcBound(out){ let a=1e9,b=-1e9,r=0; for(let i=0;i<out.length;i+=11){ a=Math.min(a,out[i+1]); b=Math.max(b,out[i+1]); } const cy=(a+b)/2; for(let i=0;i<out.length;i+=11) r=Math.max(r,out[i]**2+(out[i+1]-cy)**2+out[i+2]**2); return {cy,rad:Math.sqrt(r)}; }\n','const TREES=[]; for(let sp=0;')
rep("  for(const T of TREES){ if(!T.n) continue; if(!depthOnly){ gl.uniform1f(P.u.uSpecies","  vcPlanes(vp); const ps_=depthOnly?0:refl?1:2; for(const T of vcTrees(ps_,eye)){ const tn=vcTree(T,ps_); if(!depthOnly){ gl.uniform1f(P.u.uSpecies")
rep("gl.bindVertexArray(T.vao); if(!T.up){ gl.bindBuffer(gl.ARRAY_BUFFER,T.ib); gl.bufferSubData(gl.ARRAY_BUFFER,0,T.inst,0,T.n*8); T.up=1; } if(T.nN&&hxOn()){ gl.drawArraysInstanced(gl.TRIANGLES,0,T.nW,T.n); gl.drawArraysInstanced(gl.TRIANGLES,T.nv,T.nN,T.n); } else gl.drawArraysInstanced(gl.TRIANGLES,0,T.nv,T.n); }","if(T.nN&&hxOn()){ gl.drawArraysInstanced(gl.TRIANGLES,0,T.nW,tn); gl.drawArraysInstanced(gl.TRIANGLES,T.nv,T.nN,tn); } else gl.drawArraysInstanced(gl.TRIANGLES,0,T.nv,tn); }")
# people: shared corners
ins('LNBM','\n'+open(D+'/bm.js').read(),'function meshDraw(Mh,F,o){')
rep('function drawBatch(b){ if(!b.n) return;','function drawBatch(b){ if(b===BW) bmDraw(); if(!b.n) return;')
rep('function upload(b){ gl.bindBuffer','function upload(b){ if(b===BW) bmUpload(); gl.bindBuffer')
if 'BW.n=0; bmReset();' not in s: assert s.count('BW.n=0; BW.max=')==2; s=s.replace('BW.n=0; BW.max=','BW.n=0; bmReset(); BW.max=')
new=open(D+'/bm_loop.js').read().strip()
a=s.find('  for(let mi=0;mi<L.tc.length;mi++){ const rest=TX&&mi>2&&mi<9, mat=rest||mi<3?mats[mi]:151')
if '/*LNLOOP*/' not in s: assert a>0; s=s[:a]+'  '+new+'\n  else'+s[a+1:]
open(p,'w').write(s); print('lean ok',len(s)-n0)
