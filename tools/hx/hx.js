// ---- lifelike plants and surfaces (Beau 2026-12-30: "I just want everything to be hyperrealistic"). Plants are pictures of small 3D models, surfaces are seven tileable
// materials; all made by Claude in tools/hx, nothing bought or borrowed. If a file is missing, or the switch is off, the game draws as before.
const HX={bd:null,at:null,su:null,no:null,U:new Float32Array(4)};
{ const mk=(w,h,n)=>{ const t=gl.createTexture(); gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); HX.bd=null; gl.texStorage3D(gl.TEXTURE_2D_ARRAY,w>1?11:1,gl.RGBA8,w,h,n); return t; };
  HX.no=mk(1,1,1); gl.activeTexture(gl.TEXTURE0);
  const pic=u=>new Promise((y,n)=>{ const i=new Image(); i.onload=()=>y(i); i.onerror=()=>n(new Error(u)); i.src=u; });
  const an=gl.getExtension('EXT_texture_filter_anisotropic');
  HX.load=()=>{ if(HX.go) return HX.go; return HX.go=(async()=>{
    try{ const im=await pic('art/hx/plants.webp'), big=gl.getParameter(gl.MAX_TEXTURE_SIZE)>=4096; if(big){ const t=gl.createTexture(); gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D,t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAX_LEVEL,6); if(an) gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4); gl.bindTexture(gl.TEXTURE_2D,null); gl.activeTexture(gl.TEXTURE0); HX.at=t; } }catch(e){ console.warn('new plants unavailable',e); }
    try{ const [a,b]=await Promise.all([pic('art/hx/surf.webp'),pic('art/hx/surfh.webp')]), c=document.createElement('canvas'); c.width=c.height=1024; const g=c.getContext('2d',{willReadFrequently:true}), t=mk(1024,1024,7);
      for(let k=0;k<7;k++){ g.drawImage(b,0,k*1024,1024,1024,0,0,1024,1024); const h=g.getImageData(0,0,1024,1024).data; g.drawImage(a,0,k*1024,1024,1024,0,0,1024,1024); const p=g.getImageData(0,0,1024,1024).data; for(let i=0;i<p.length;i+=4) p[i+3]=h[i]; gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); HX.bd=null; gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,k,1024,1024,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(p.buffer)); gl.activeTexture(gl.TEXTURE0); await new Promise(r=>setTimeout(r,0)); }
      gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); if(an) gl.texParameterf(gl.TEXTURE_2D_ARRAY,an.TEXTURE_MAX_ANISOTROPY_EXT,8); gl.activeTexture(gl.TEXTURE0); HX.su=t; HX.bd=null; }catch(e){ console.warn('new surfaces unavailable',e); } })(); };
  setTimeout(()=>{ if(FXO.on&&FXO.real) HX.load(); },60); }
const hxOn=()=>!!(FXO.on&&FXO.real&&HX.su&&HX.at), hxAtlas=()=>hxOn()?HX.at:atlasTex;
function hxCommon(u){ if(u.uHx!=null){ const o=hxOn(); if(FXO.on&&FXO.real&&!HX.go) HX.load(); HX.U[0]=o?1:0; HX.U[1]=E.season; HX.U[2]=(typeof LVS!=='undefined'&&LVS&&LVS.k)||0; HX.U[3]=E.go?1:0; gl.uniform4fv(u.uHx,HX.U); }
  if(u.uHA!=null){ const w=hxOn()?HX.su:HX.no; if(HX.bd!==w){ const pa=gl.getParameter(gl.ACTIVE_TEXTURE); gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D_ARRAY,w); gl.activeTexture(pa); HX.bd=w; } gl.uniform1i(u.uHA,27); } }
R_.hx=HX;
