# canal walls, towpaths and town lawns (1 January 2027). Run after cnl_apply.py, before pie_apply.py; safe to run twice.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p).read(); n0=len(s)
def rep(old,new):
    global s
    if new in s: return
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def ins(tag,text,anchor,after=False):
    global s
    s=re.sub(r'/\*<%s>\*/.*?/\*</%s>\*/'%(tag,tag),'',s,flags=re.S); assert s.count(anchor)==1,(tag,s.count(anchor)); b='/*<%s>*/%s/*</%s>*/'%(tag,text,tag); s=s.replace(anchor,anchor+b if after else b+anchor)
ins('C2GL',open(D+'/cn2surf.glsl').read(),'/*</CNSH>*/',True)
# the walls and the towpath get surfaces of their own while the lifelike switch is on; their pattern is counted from every 64th metre, so it stays sharp far from the start of the map
ins('C2GT'," if(c2on&&((j===12||j===14)&&hard&&mat!==3||j===16&&mat===2)){ const c0=Math.floor(Math.min(A.s,B.s)/64+1e-6)*64, pth=j===16, Q_=(p,i)=>{ const r=p.slice(0,6); r[6]=p[3]-c0; r[7]=pth?(p===pa[16]||p===pb[16]?0.9:2.9):p[5]-v0; return r; }; quad(Q_(pa[j]),Q_(pb[j]),Q_(pb[j+1]),Q_(pa[j+1]),pth?86:85,pth?vergeC:col,3); continue; } ","quad(pa[j],pb[j],pb[j+1],pa[j+1],mat,col,uvm,v0); }\n    // water")
rep("const stoneC=HL('#b4ad9c'), gravelC=HL('#a8987a'), paveC=HL('#a59e8e');\n  for(let i=0;i<GN-1;i++)","const stoneC=HL('#b4ad9c'), gravelC=HL('#a8987a'), paveC=HL('#a59e8e'); const c2on=cnOn()&&!window.__NOC2;\n  for(let i=0;i<GN-1;i++)")
# the old dark strips painted over the wet lock sides are not needed: the walls know where the water has been
rep("if(!isLow&&d<200&&st.c<k.hi-0.12){ const wet=","if(!isLow&&d<200&&st.c<k.hi-0.12&&!(cnOn()&&!window.__NOC2)){ const wet=")
ins('C2HZ',open(D+'/cn2sky.glsl').read(),'/*</FRHZ>*/',True)
ins('C2TM','\n'+open(D+'/cn2town.glsl').read(),'/*</CNTM>*/',True)
# work the new surfaces do themselves is not done twice
rep("if(N.y>0.8&&al.g>al.r*1.2&&kf>0.){ vec4 t_=hxT(0,vG.xz);","if(N.y>0.8&&al.g>al.r*1.2&&kf>0.&&(uHx.w>0.5||uSnow>0.49)){ vec4 t_=hxT(0,vG.xz);")
# the lanes on the fells: a strip a little wider than before, whose edge is then broken by the grass
rep("const cc=road?col:mc3(col,0.85+0.3*l3vn(mx*0.2,mz*0.2)); quad(a,b,c,e,mat,cc,0); }); }","const cc=road?col:mc3(col,0.85+0.3*l3vn(mx*0.2,mz*0.2)); if(road&&hxOn()&&!window.__NOC2){ for(const [p,sg] of [[a,-1],[b,-1],[c,1],[e,1]]){ const ex=(sg>0)*2-1; p[0]+=nx*ww*0.16*ex; p[2]+=nz*ww*0.16*ex; p[1]=l3ground(p[0],p[2])+lift; p[6]=ex*1.16; p[7]=0; } quad(a,b,c,e,mat,cc,3); return; } quad(a,b,c,e,mat,cc,0); }); }")
# twigs take the colour of the leaves they carry, and a bough right beside the camera goes as a whole instead of leaving bits of itself in the air
ins('C2TW'," if(uHx.x>0.5&&uHx.w<0.5&&uSnow<0.5) al=mix(al,mix(vec3(0.085,0.078,0.038),vec3(0.150,0.140,0.060),g2)*(uSpecies>6.5?1.9:1.1),smoothstep(0.10,uSpecies>6.5?0.45:1.0,vK.z)*0.9); ",'/*</FRTK>*/',True)
ins('C2BR'," if(uHx.x>0.5&&uHx.w<0.5&&vK.z>0.25){ vec3 ab=uBO-uEye; float fd=smoothstep(1.2,6.0,length(uEye-vW)), L2=dot(ab,ab); if(L2<2500.){ float q=clamp(dot(vW-uEye,ab)/L2,0.,1.); fd*=mix(1.,smoothstep(0.8,2.6,length(uEye+ab*q-vW)),step(0.02,q)*step(q,0.96)); } if(fd<0.93) discard; }",'g2=texture(uNoise,vUV*vec2(2.,0.6)).g;',True)
# wide water: the ripples and the clouds of silt repeated every few metres and showed as rows far away; there they come from larger, turned patterns
ins('C2WN'," if(uHx.x>0.5){ float ff=smoothstep(14.,70.,dist)*(1.-uIce); if(ff>0.){ mat2 R_=mat2(0.80,0.60,-0.60,0.80); vec2 q_=R_*vUV, r_=R_*q_; n=mix(n,(texture(uNoise,q_*vec2(0.031,0.047)+uTime*vec2(0.004,0.002)).rg-0.5)*0.9+(texture(uNoise,r_*vec2(0.0117,0.0173)-uTime*0.0015).gb-0.5)*0.9+(texture(uNoise,q_*0.173-uTime*vec2(0.011,0.007)).rb-0.5)*0.35,ff); } } ","  // the wakes of Merrily and up to three passing boats" if s.count("  // the wakes of Merrily and up to three passing boats")==1 else "  // the boat's wake: a spreading V astern")
ins('C2WS'," if(uHx.x>0.5&&uFx.x>0.5){ vec2 q_=mat2(0.74,0.67,-0.67,0.74)*vW.xz; float f2=mix(fxs,texture(uNoise,q_*0.0113+0.2).g*0.6+texture(uNoise,q_.yx*0.031-uTime*0.001).r*0.4,0.35+0.5*smoothstep(20.,80.,dist)); vec3 sa=vec3(0.82,0.95,0.92), sb=vec3(1.5,1.16,0.72); body*=mix(sa,sb,smoothstep(0.35,0.65,f2))/mix(sa,sb,smoothstep(0.35,0.65,fxs)); } ","  vec2 suv=gl_FragCoord.xy/uRes+N.xz*vec2(0.035,0.09)/(1.+dist*0.03);")
# the stone arch bridges get a surface of their own (89), so the house stone Beau has already approved stays as it is
rep("wm= TWB?80: K==='motor'","wm= TWB?(cnOn()&&!window.__NOC2?89:80): K==='motor'")
# the steep pitches on the fells get real steps
ins('C2SJ',open(D+'/cn2step.js').read(),"function quad(a,b,c,d,mat,col,uvm,v0){")
ins('C2SR',"if(frOn()&&hxOn()&&!window.__NOC2){ c2Row(x0,z0,dx,dz,L,al,nx,nz,W,hi*3+hj*5+r_*17,sd>0,l3ground(x1,z1)-l3ground(x0,z0),l3ground); continue; } ","stone(al,sd*(W/2-bw/2),0.23+0.06*h,")
ins('C2SG',open(D+'/cn2step.glsl').read(),'/*</C2GL>*/',True)
open(p,'w').write(s); print('cn2 ok',len(s)-n0)
