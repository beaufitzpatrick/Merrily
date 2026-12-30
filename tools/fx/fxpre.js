//<FXPRE>
// ---------- the enhancement layer (Beau, 2026-12-26): switches ----------
// Every part of the graphics, weather, menu and camera work can be turned off on its own on the Options page, and "Original graphics"
// turns the whole picture back to how it was. The choices live in their own key and never touch a saved game.
const FXO_KEY='merrily-fx', FXO_DEF={on:1,real:1,post:1,water:1,light:1,wet:1,ground:1,cabin:1,life:1,mem:1,persist:0,menu:1,intro:1,idle:1,trans:1,fps:0};
const FXO=(()=>{ try{ return Object.assign({},FXO_DEF,JSON.parse(localStorage.getItem('merrily-fx')||'{}')); }catch(e){ return Object.assign({},FXO_DEF); } })();
const fxOn=k=>!!(FXO.on&&FXO[k]);
function fxSet(k,v){ FXO[k]=v; try{ localStorage.setItem(FXO_KEY,JSON.stringify(FXO)); }catch(e){} }
// the living menu, the walk back to the helm and the observation views share one camera override: a full camera [s,l,h,ts,tl,th,half angle]
const FXCAM={pm:null,cine:0,focus:0,dof:0};
const MM={live:false,S:null,sc:null,t:0};
//</FXPRE>
