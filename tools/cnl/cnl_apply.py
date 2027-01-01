# lifelike canal (1 January 2027). Run after lean_apply.py, before pie_apply.py; safe to run twice.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p).read(); n0=len(s)
def rep(old,new):
    global s
    if new in s: return
    assert s.count(old)==1,(s.count(old),old[:80]); s=s.replace(old,new)
def ins(tag,text,anchor,after=False):
    global s
    s=re.sub(r'/\*<%s>\*/.*?/\*</%s>\*/'%(tag,tag),'',s,flags=re.S); assert s.count(anchor)==1,(tag,s.count(anchor)); b='/*<%s>*/%s/*</%s>*/'%(tag,text,tag); s=s.replace(anchor,anchor+b if after else b+anchor)
ins('CNJS','\n'+open(D+'/cnlgrass.js').read(),'R_.gb=GB;',True)
ins('CNGA',' if(PUB||E.tun>0.5||E.snow>0||!cnOn()) CN.vis=[]; else cnGather();','genVeg(); genObjects();')
ins('CNDR',' cnDraw(vp,[ex,ey,ez]);','  scenePass(vp,[ex,ey,ez],-1e9,1,false);',True)
a0="              else addGrass(x,y,z,hh*3.14,0.75+hh*0.4,(tall?0.75:0.34+hh*0.3)"
if '/*<CNPL>*/' not in s: assert s.count(a0)==1; s=s.replace(a0,a0.replace("else addGrass","/*<CNPL>*//*</CNPL>*/else addGrass"))
s=re.sub(r'/\*<CNPL>\*/.*?/\*</CNPL>\*/',lambda m:"/*<CNPL>*/else if(CN.vis.length) cnPlant(x,y,z,hh,fade*gk_,season,ll,hw,ss,h2(j*17+k,Math.round(l*10)+77*m),h2(Math.floor((sm+l*3)/5),Math.floor(l/2)+31*m)*0.6+h2(j*19+k,Math.round(l*10)+5)*0.4,mc3(fc,0.8+0.5*hh));/*</CNPL>*/",s)
# the ground: fields, lawns and setts
ins('CNSH',open(D+'/cnlsurf.glsl').read(),'/*</HXW>*/',True)
# leaves and twigs between the camera and the boat drop away one by one instead of turning to dots
rep("if(uA2C>0.5) cov*=clamp(fd+(dz-0.5)*0.22*step(fd,0.98),0.,1.); else if(fd<dz) discard;","{ float kl=smoothstep(0.30,0.70,texture(uNoise,vUV*vec2(2.3,2.9)+vVar*7.).r); kl=0.30+0.62*kl; cov*=smoothstep(kl-0.07,kl+0.07,fd); if(uA2C<0.5&&fd<kl) discard; }")
rep("  else { if(dot(N,V)<0.) N=-N; vec3 al; float g=texture(uNoise,vec2(vUV.x*0.9,vUV.y*0.12)).r","  else { /*CNBR*/if(uHx.x>0.5&&vK.z>0.25){ float fd=smoothstep(1.2,5.5,length(uEye-vW)); vec3 ab=uBO-uEye; float L2=dot(ab,ab); if(L2<2500.){ float q=clamp(dot(vW-uEye,ab)/L2,0.,1.); fd*=mix(1.,smoothstep(0.8,2.6,length(uEye+ab*q-vW)),step(0.02,q)*step(q,0.96)); } if(fd<0.15+0.7*smoothstep(0.3,0.7,texture(uNoise,vec2(vVar,vUV.y*0.11)).r)) discard; } if(dot(N,V)<0.) N=-N; vec3 al; float g=texture(uNoise,vec2(vUV.x*0.9,vUV.y*0.12)).r")
# leaves on the water: gathered in drifts and along the banks, each with a leaf's shape
if 'FIX1218 leaves lie in drifts' in s: rep("+1.4*bank*smoothstep(0.3,0.65,clump));","+1.4*bank*smoothstep(0.3,0.65,clump)); if(uHx.x>0.5) { float c2=texture(uNoise,vUV*vec2(0.017,0.083)+0.63).r*0.6+texture(uNoise,vUV*0.29+0.2).g*0.4; dens=uLeaf*(0.006+3.6*smoothstep(0.55,0.72,c2)*smoothstep(0.38,0.62,clump)+3.4*bank*smoothstep(0.40,0.60,c2)); }")
if 'FIX1218 leaves lie in drifts' in s: rep("float dd=length(q*vec2(1.,1.7+h4*0.8))-(0.025+0.045*h3)*sc*0.8;","float dd=length(q*vec2(1.,1.7+h4*0.8))-(0.025+0.045*h3)*sc*0.8; if(uHx.x>0.5){ float R_l=(0.030+0.045*h3*h3)*sc, k_l=R_l*(0.50+0.22*h4); dd=length(vec2(q.x+q.y*q.y*3.,abs(q.y)+k_l))-R_l; }")
if 'FIX1218 leaves lie in drifts' in s: rep("h2)*(0.75+0.4*h4); c=mix(c,tone(","h2)*(0.75+0.4*h4); if(uHx.x>0.5) lc=mix(lc,mix(vec3(0.34,0.13,0.03),vec3(0.46,0.28,0.06),h3),0.65)*(0.55+0.6*h4)*(1.-0.35*smoothstep(0.006,0.001,abs(q.y))); c=mix(c,tone(")
# the low outer ground of a town is paved like the rest of it (it shone pale blue)
rep("grd=up*(1.-smoothstep(1.0,1.8,abs(vL.z)))*(1.-dark);","grd=up*(1.-smoothstep(1.0,1.8,uHx.x>0.5?vL.z:abs(vL.z)))*(1.-dark);")
ins('CNTM'," if(an.z>0.93&&ac.b>ac.r*0.6&&ac.b>ac.g*0.72){ float l_=dot(ac,vec3(0.3,0.59,0.11)); ac=vec3(l_)*vec3(1.18,1.0,0.74)*0.55/(1.+max(l_-0.16,0.)*3.2); }",' vec2 q=an.x>an.y?vL.yz:vL.xz; if(wl>0.01&&kf>0.01){ vec4 c=hxT(3,q);')
open(p,'w').write(s); print('cnl ok',len(s)-n0)
