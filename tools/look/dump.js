// dump Arthur's packed mesh (after armFix) to raw arrays
const fs=require('fs'), {PNG}=(()=>{try{return require('pngjs')}catch(e){return {}}})();
const src=fs.readFileSync('/tmp/w/c.html','utf8').split('\n');
const mp=src.findIndex(l=>l.startsWith('function meshParse(')), af=src.findIndex(l=>l.startsWith('function armFix('));
let e1=mp; while(!src[e1].trim().endsWith('return FIGM; }')) e1++; let e2=af; while(!src[e2].includes("console.warn('armFix',e)")) e2++;
const window={}; const code=src.slice(mp,e1+1).join('\n')+'\n'+src.slice(af,e2+1).join('\n');
const f=new Function('window','TextDecoder',code+';return {meshParse,armFix};')(window,TextDecoder);
const raw=fs.readFileSync('/tmp/w/a/art.bin'); const buf=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.length);
const M=f.meshParse(buf); f.armFix(M);
M.lod.forEach((L,i)=>{ fs.writeFileSync(`/tmp/w/a/l${i}.json`,JSON.stringify({nv:L.nv,tc:L.tc,p:Array.from(L.p),n:Array.from(L.n),c:Array.from(L.c),bw:Array.from(L.bw),t:Array.from(L.t)})); console.log(i,L.nv,L.nt,JSON.stringify(L.tc)); });
fs.writeFileSync('/tmp/w/a/J.json',JSON.stringify({J:M.J,k:M.k,dz:M.dz,aAdd:M.aAdd})); console.log(JSON.stringify(M.J));
