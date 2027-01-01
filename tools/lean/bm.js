// The people's bodies, each corner sent to the graphics card once instead of once for every triangle that meets there (1 January 2027). Same triangles, same colours
var BM=null, BMV=420000, BMI=1900000;
function bmReset(){ if(BM){ BM.n=0; BM.in=0; } }
function bmMake(){ const b=mkBatch(Math.ceil(BMV/4)); b.in=0; b.ix=new Uint32Array(BMI); b.ib=gl.createBuffer(); gl.bindVertexArray(b.vao); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b.ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,b.ix.byteLength,gl.DYNAMIC_DRAW); gl.bindVertexArray(null); return BM=b; }
function bmUpload(){ if(!BM||!BM.in) return; gl.bindBuffer(gl.ARRAY_BUFFER,BM.buf); gl.bufferSubData(gl.ARRAY_BUFFER,0,BM.d,0,BM.n*STR); gl.bindVertexArray(BM.vao); gl.bufferSubData(gl.ELEMENT_ARRAY_BUFFER,0,BM.ix,0,BM.in); gl.bindVertexArray(null); }
function bmDraw(){ if(!BM||!BM.in) return; gl.bindVertexArray(BM.vao); gl.drawElements(gl.TRIANGLES,BM.in,gl.UNSIGNED_INT,0); }
// which corners a model has, once colours and materials are told apart; kept with the model
function bmTable(L,key,look){ const M=L.bmT||(L.bmT=new Map()); let T=M.get(key); if(T) return T; if(M.size>=6) M.clear();
  const nt=L.t.length/3, ix=new Uint32Array(nt*3), vs=[], st=[], seen=new Map(), t=L.t, o=[0,0,0,0]; let ti=0;
  for(let mi=0;mi<L.tc.length;mi++) for(let q=0;q<L.tc[mi];q++,ti++) for(let c=0;c<3;c++){ const vi=t[ti*3+c]; look(mi,ti,vi,o); const k=vi+'|'+o[0]+'|'+o[1]+'|'+o[2]+'|'+o[3]; let i=seen.get(k); if(i===undefined){ i=vs.length; seen.set(k,i); vs.push(vi); st.push(o[0],o[1],o[2],o[3]); } ix[ti*3+c]=i; }
  T={ix,vs:new Uint32Array(vs),st:new Float32Array(st)}; M.set(key,T); return T; }
