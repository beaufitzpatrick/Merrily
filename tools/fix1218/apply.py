# Fixes of 2026-12-18 (Beau's play-through). Apply after remember, people, wild.
import sys,re
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
if 'FIX1218' in s: sys.exit('already applied')
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit('count %d != %d for: %s'%(c,n,a[:90]))
    s=s.replace(a,b)
# 1. service buildings never share a spot (Skipton shop and pub overlapped at Pinder Bridge and flickered)
rep("if(HM) for(const q of o){ if(q.mk) continue; let n=0; while(o.some(r=>r!==q&&Math.abs(r.s-q.s)<6)&&n++<10) q.s+=7; } return p._sp=o; }",
    "/*FIX1218 service buildings apart*/ { const SW={shop:6.6,pub:8.4,yard:9.5,elsan:2.6,jobs:1.8,water:1.6,fuel:2.6}, badS=x=>lockDist(x)<34||Math.abs(bridgeDist(x))<12||aqF(x)>0; for(let i=0;i<o.length;i++){ const q=o[i]; if(q.mk) continue; const dr=q.s>=p.x?1:-1; let n=0; while(n++<60&&(o.some((r,j)=>j<i&&Math.abs(r.s-q.s)<((SW[q.k]||2)+(SW[r.k]||2))/2+1.6)||(n>1&&badS(q.s)))) q.s+=dr*2.5; } } return p._sp=o; }")
# 2. bridge name plate stands proud of the keystone on a stone backing
rep("if(K==='arch'&&d<110&&b.name){ const sf=VD>0?s1-0.07:s2+0.07, w=2.6; signQuad(",
    "if(K==='arch'&&d<110&&b.name){ const sf=VD>0?s1-0.23:s2+0.23, w=2.6; /*FIX1218 plaque*/ box(VD>0?sf+0.012:s2+0.04,VD>0?s1-0.04:sf-0.012,1.55-w/2-0.07,1.55+w/2+0.07,gb+4.68,gb+5.47,4,mc3(capC,1.04)); signQuad(")
# 3. no limb droops to the ground like a leg: a limb never sinks more than 0.6 m (branch 1.2 m) below where it leaves, nor below 30% of the tree's height
rep("p=add(p,d,L/n); pts.push(p);","p=add(p,d,L/n); if(lvl>0){ /*FIX1218 no legs*/ const fl=Math.min(p0[1],Math.max(p0[1]-(lvl>1?1.2:0.6),H*0.3)); if(p[1]<fl){ p=[p[0],fl,p[2]]; d=N3(d[0],Math.max(d[1],0.05),d[2]); } } pts.push(p);")
rep("(a[0]===0?trunks:a[0]===1?L1:L2).push(b); }","(a[0]===0?trunks:a[0]===1?L1:L2).push(b); } /*FIX1218 traced limbs*/ for(const b of L1.concat(L2)){ const y_=b.pts[0][1], fl=Math.min(y_,Math.max(y_-(b.lvl>1?1.2:0.6),H*0.3)); for(const p of b.pts) if(p[1]<fl) p[1]=fl; }")
# 4. hedges: many more leafy sprigs over the faces, fewer dark haws, sprigs the hedge's own green, and leafy tufts along the foot so the hedge grows out of the grass
rep("if(d<90){ const nk=d<40?15:7;","if(d<90){ /*FIX1218 hedge blend*/ const nk=d<40?42:14;")
rep("season===2&&h2(j*5+k,92)<0.5?22","season===2&&h2(j*5+k,92)<0.18?22")
rep("mc3(hc,cl===16?1.3:1.45)); } } } } }","mc3(hc,cl===16?1.1:1.25)); if(k%2===0){ const fb=pt(ss,h2(j*17+k,95+m)<0.5?0:8), tw=0.7+hk*0.6; addGrass(fb[0],hb-0.06,fb[2],hk*6.28,tw,0.45+hk*0.35,16,0,mc3(hc,0.95+0.2*hk)); } } } } } }")
# 5. paving with order: the model's ground is read per 2.4 m plot laid square to the street, each plot lawn or paved, every lawn plot edged by a straight kerb where it meets paving
rep("float k2=1.-smoothstep(9.,34.,dC);","float k2=1.-smoothstep(9.,34.,dC); /*FIX1218 ordered paving*/ vec2 pqX=dFdx(vL.xy), pqY=dFdy(vL.xy), puX=dFdx(vUV), puY=dFdy(vUV); float pdt=pqX.x*pqY.y-pqX.y*pqY.x; mat2 PM=abs(pdt)>1e-9?mat2(puX,puY)*inverse(mat2(pqX,pqY)):mat2(0.);")
rep("vec3 gc=pow(textureLod(uBT,vUV,4.5).rgb,vec3(2.2)); float gr=gc.g-max(gc.r,gc.b), e1=0.022, gk=step(e1,gr), kb=step(0.008,gr)*(1.-gk);",
    "const float PCS=2.4; vec2 pq=vL.xy, pc=floor(pq/PCS), pf=pq/PCS-pc; float gk=tmLawn(vUV+PM*((pc+0.5)*PCS-pq)), kb=0.; if(gk>0.5){ float kw=0.17/PCS; if(pf.x<kw&&tmLawn(vUV+PM*((pc+vec2(-0.5,0.5))*PCS-pq))<0.5) kb=1.; if(pf.x>1.-kw&&tmLawn(vUV+PM*((pc+vec2(1.5,0.5))*PCS-pq))<0.5) kb=1.; if(pf.y<kw&&tmLawn(vUV+PM*((pc+vec2(0.5,-0.5))*PCS-pq))<0.5) kb=1.; if(pf.y>1.-kw&&tmLawn(vUV+PM*((pc+vec2(0.5,1.5))*PCS-pq))<0.5) kb=1.; gk*=1.-kb; }")
rep("float tmN(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(tmH(i),tmH(i+vec2(1,0)),f.x),mix(tmH(i+vec2(0,1)),tmH(i+vec2(1,1)),f.x),f.y); }",
    "float tmN(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(tmH(i),tmH(i+vec2(1,0)),f.x),mix(tmH(i+vec2(0,1)),tmH(i+vec2(1,1)),f.x),f.y); } float tmLawn(vec2 uv){ vec3 g=pow(textureLod(uBT,uv,5.).rgb,vec3(2.2)); return step(0.02,g.g-max(g.r,g.b)); }")
# 6. a boat ploughs the water: a foaming bow cushion pushed up either side of the bow, deeper Kelvin arms and transverse waves, more churn behind the prop
rep("tr=smoothstep(1.,0.3,e)*0.3*sin(ds*1.25-uTime*3.2)","tr=smoothstep(1.,0.3,e)*0.55*sin(ds*1.25-uTime*3.2)*exp(-max(ds,0.)*0.02)")
rep("float pw=B.z*smoothstep(1.4,0.2,abs(dl))*exp(-max(ds,0.)*0.08)*step(-1.,ds);","float pw=B.z*smoothstep(1.6,0.2,abs(dl))*exp(-max(ds,0.)*0.05)*step(-1.,ds); /*FIX1218 bow wave*/ float bw=min(1.,B.z*1.6)*smoothstep(-10.,-9.2,ds)*(1.-smoothstep(-8.6,-6.4,ds))*exp(-(abs(dl)-1.2)*(abs(dl)-1.2)*5.), bwn=texture(uNoise,uv*vec2(1.7,2.3)+vec2(uTime*0.21*B.w,uTime*0.13)).b; n+=vec2(-B.w*1.3,sign(dl)*1.6)*bw*(0.6+0.4*sin(abs(dl)*7.-uTime*6.)); lap.x=max(lap.x,bw*smoothstep(0.25,0.65,bwn)*1.2);")
rep("n+=vec2(wk*0.9,sign(dl)*wk*0.9)+tb*pw*1.6; lap.x=max(lap.x,pw*0.35*","n+=vec2(wk*1.5,sign(dl)*wk*1.5)+tb*pw*2.4; lap.x=max(lap.x,pw*0.75*")
rep("clamp(wk*1.5-0.3,0.,0.42)","clamp(wk*1.8-0.25,0.,0.62)")
rep("n.x*a+nw.x*0.3,1.,n.y*a+nw.y*0.3","n.x*a+nw.x*0.45,1.,n.y*a+nw.y*0.45")
# 7. autumn leaves on the canal lie in irregular drifts, not an even grid
i=s.find('if(uLeaf>0.&&dist<70.&&uIce<0.5){ vec2 lp=vUV*1.6'); j=s.find("  o=vec4(c,1.); }`;",i)
if i<0 or j<0 or s.count('if(uLeaf>0.&&dist<70.&&uIce<0.5){ vec2 lp=vUV*1.6')!=1: sys.exit('leaf block not found')
s=s[:i]+'if(uLeaf>0.&&dist<70.&&uIce<0.5){ /*FIX1218 leaves lie in drifts and rafts, gathered by the banks, with open water between: three scattered layers at different sizes and angles, no grid */ float clump=texture(uNoise,vUV*0.031).g*0.65+texture(uNoise,vUV*0.11+vec2(0.37,0.11)).b*0.35, bank=hw>0.?smoothstep(hw-2.6,hw-0.2,abs(vUV.y)):0., dens=uLeaf*(0.03+2.4*smoothstep(0.5,0.85,clump)+1.4*bank*smoothstep(0.3,0.65,clump)); vec2 dr=vec2(uTime*0.012,sin(uTime*0.05+vUV.x*0.2)*0.05);\n    for(int L=0;L<3;L++){ float fl=float(L), sc=1.25+fl*0.55, ra=fl*1.9+0.4; mat2 RR=mat2(cos(ra),sin(ra),-sin(ra),cos(ra)); vec2 lp=RR*(vUV+dr*(1.+fl*0.3))*sc+fl*vec2(17.3,5.9), id=floor(lp), lf=fract(lp); float h=fract(sin(dot(id,vec2(127.1+fl*13.,311.7-fl*7.)))*43758.5453), h2=fract(h*91.7), h3=fract(h*37.3), h4=fract(h*53.9);\n      if(h<dens*0.17){ vec2 q=lf-vec2(0.12+0.76*h2,0.12+0.76*h4); float an=h3*6.28+h*3.; q=vec2(q.x*cos(an)-q.y*sin(an),q.x*sin(an)+q.y*cos(an)); float dd=length(q*vec2(1.,1.7+h4*0.8))-(0.025+0.045*h3)*sc*0.8; float m=1.-smoothstep(0.,(fwidth(lp.x)+fwidth(lp.y))*0.9+0.002,dd); m*=smoothstep(70.,35.,dist);\n        vec3 lc=mix(vec3(0.42,0.24,0.04),mix(vec3(0.5,0.4,0.05),vec3(0.2,0.25,0.05),h3),h2)*(0.75+0.4*h4); c=mix(c,tone(fog(lc*(uAmbSky*0.9+uSunCol*sh*max(uSunDir.y,0.05)),vW)),m*0.92); } } }\n  o=vec4(c,1.); }`;'+s[j+len("  o=vec4(c,1.); }`;"):]
# 8. autumn: trees shed about two and a half times as many leaves
rep("const rate=0.12*(0.35+Math.min(1.6,ws*gust/4));","const rate=/*FIX1218 more leaves*/0.3*(0.35+Math.min(1.6,ws*gust/4));")
rep("if(LVS.air.length>=420) break;","if(LVS.air.length>=760) break;")
# 9. rule-built town ground: lawns laid out as kerbed rectangular beds in the line of the setts with sett paths between, not noise blobs
rep("float gm=smoothstep(0.33,0.4,p1*0.6+p2*0.4+(p3-0.5)*0.06+(p4-0.5)*0.03); float fr=gm*(1.-gm)*4.;",
    "/*FIX1218 ordered beds*/ const vec2 BSZ=vec2(9.6,6.4); vec2 bcu=vUV/BSZ, bci=floor(bcu), bcf=fract(bcu)*BSZ; float bkeep=step(0.1,fract(sin(dot(bci,vec2(41.37,17.71)))*43758.5453)); vec2 be2=min(bcf-0.55,BSZ-0.55-bcf); float bed_=min(be2.x,be2.y), gq=vCol.g/max(vCol.r,0.001)-1.12, gcut=gq/max(fwidth(gq),1e-4); float inb=bkeep*step(0.,bed_)*step(0.,gq); float kb_=inb*max(1.-step(0.12,bed_),1.-step(2.2,gcut)); float gm=inb*(1.-kb_); float fr=0.;")
rep("al=mix(al,vec3(0.86,0.89,0.93),uSnow*gm); spec*=1.-gm; N=normalize(N+vec3(p5-0.5,0.,p4-0.5)*0.3*gm); } }",
    "al=mix(al,vec3(0.86,0.89,0.93),uSnow*gm); spec*=1.-gm; N=normalize(N+vec3(p5-0.5,0.,p4-0.5)*0.3*gm); al=mix(al,vec3(0.3,0.29,0.26)*(0.85+0.3*p4)*(0.9+0.2*p5),kb_); } }")
# 10. the town quarter's paved verge changes width only at regular 12 m bays, so its edge runs straight with square corners
rep("if(j>=18&&j<=22&&townQ(sm)&&townF(sm,24)>0.5&&!inCh&&(j<22||Math.abs(sm-townQ(sm).tq.c)<27)){ mat=83; col=vergeC; }",
    "if(j>=18&&j<=22&&townQ(sm)&&townF(Math.round(sm/12)*12,24)>0.5&&!inCh&&(j<22||Math.abs(Math.round(sm/12)*12-townQ(sm).tq.c)<27)){ /*FIX1218 bays*/ mat=83; col=vergeC; }")
open(f,'w',encoding='utf-8').write(s); print('ok')
