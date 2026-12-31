  if(uHx.x>0.5){ /* the hillsides, 2026-12-31: outcrops and ledges, gullies, trodden terraces and rough grass, worked out from the place on the ground, with light and shade of their own */
    { float dl_=smoothstep(0.050,0.012,dot(al,vec3(0.3,0.59,0.11)))*(1.-smoothstep(0.3,0.7,wd))*(1.-smoothstep(0.15,0.5,water)); al=mix(al,grass*vec3(0.36,0.62,0.30)*(0.55+0.6*n4)*(0.7+0.5*n5),dl_*0.92); ao=max(ao,0.42*dl_); } // where the photograph is only shadow, the ground is peaty turf, never a black hole
    al*=mix(vec3(1.),vec3(1.05,0.98,0.90),smoothstep(0.2,0.6,mc.r)*0.85); // pasture is a yellower green than paint
    al*=mix(vec3(1.),vec3(0.70,0.86,0.92),wd*(1.-cK)*0.85); // leaf litter is brown, not red
    float fk=smoothstep(35.,170.,dist), wl=1.-smoothstep(0.25,0.6,wd), px=max(length(fwidth(vW.xz)),0.01); vec2 dn2=normalize(N.xz+vec2(1e-4)); vec2 pA=vW.xz, pB=vec2(vW.x*0.79-vW.z*0.61,vW.x*0.61+vW.z*0.79);
    // on really steep ground the pattern is laid from the side, so a cliff is not a smear
    float stK=smoothstep(0.30,0.46,sl); vec2 pS=vec2(abs(N.x)>abs(N.z)?vW.z:vW.x,vW.y*1.15);
    float a1=texture(uNoise,pA*0.0031+0.13).r, a2=mix(texture(uNoise,pB*0.0113).g,texture(uNoise,pS*0.0113).g,stK), a3=mix(texture(uNoise,pA*0.041+0.3).b,texture(uNoise,pS*0.041).b,stK), a4=mix(texture(uNoise,pB*0.149).r,texture(uNoise,pS*0.149).r,stK);
    float rd1=1.-abs(2.*a2-1.)*1.6, rd2=1.-abs(2.*a3-1.)*1.5, led=texture(uNoise,vec2(vW.y*0.0125+a1*0.9+a2*0.35,a1*0.4)).g;
    // where rock shows: steep ground first, then bands along the slope, never the walled fields
    float ex=sl*2.1+(a1-0.5)*1.5+(a2-0.5)*0.75+(led-0.5)*0.75+smoothstep(330.,680.,vW.y)*0.10+rockK*0.16, oc=smoothstep(0.64,0.84,ex)*(1.-smoothstep(0.2,0.5,mc.r))*wl*(1.-scrK*0.7);
    float hR=(rd1*5.5+rd2*2.6*smoothstep(26.,9.,px)+a4*0.9*smoothstep(3.,1.,px))*smoothstep(0.52,0.98,ex)*wl*(1.-smoothstep(0.2,0.5,mc.r)), hG=(a2*2.2+a3*0.8*smoothstep(26.,9.,px))*(1.-oc)*smoothstep(0.02,0.12,sl)*wl;
    // runnels straight down the slope, gathering into gullies
    vec4 gw_=pow(abs(vec4(dn2.x,dn2.y,dot(dn2,vec2(0.7071)),dot(dn2,vec2(0.7071,-0.7071)))),vec4(8.)); gw_/=gw_.x+gw_.y+gw_.z+gw_.w; vec2 pD=vec2(pA.x+pA.y,pA.x-pA.y)*0.7071; // four fixed directions, blended: turning one pattern with the slope smeared it
    float rn2=0.5+(dot(gw_,vec4(texture(uNoise,vec2(pA.y*0.0165+a1*0.22,pA.x*0.0021)).b,texture(uNoise,vec2(pA.x*0.0165+a1*0.22+0.4,pA.y*0.0021)).b,texture(uNoise,vec2(pD.y*0.0165+a1*0.22+0.7,pD.x*0.0021)).b,texture(uNoise,vec2(pD.x*0.0165+a1*0.22+0.2,pD.y*0.0021)).b))-0.5)*1.1, gu=smoothstep(0.60,0.74,rn2)*smoothstep(0.10,0.28,sl)*wl; hG-=gu*2.4;
    float hW=0., hV=0.; if(wd>0.05){ /* woods seen from across the valley: crowns of many sizes, not a grid of dots */ vec2 wq=(vec2(texture(uNoise,pB*0.013+0.2).r,texture(uNoise,pA*0.013+0.7).g)-0.5)*46.; hW=texture(uNoise,(pB+wq)*0.021).r*0.34+texture(uNoise,(pA+wq*0.6)*0.047+0.3).g*0.36+texture(uNoise,(pB-wq*0.3)*0.113).b*0.30; hW=0.5+(hW-0.5)*1.35; hV=texture(uNoise,(pA-wq)*0.0171+0.55).b*0.6+texture(uNoise,(pB+wq)*0.039).r*0.4; } float hT=(hR+hG)*fk+hW*7.*wd*cK;
    vec3 N0=N; N=normalize(mix(N,hxN(N,hT*0.8,vW),mix(0.75,0.5,smoothstep(1.5,7.,px))*(1.-0.45*oc)));
    float bare=oc*smoothstep(0.30,0.62,rd1*0.35+rd2*0.35+(led-0.3)*0.5+(a4-0.5)*0.35*smoothstep(8.,2.,px)+(sl-0.20)*0.9); // turf stays on the ledges, the risers are bare
    vec3 rc=vec3(1.03,1.,0.93)*mix(C(.33,.345,.33),C(.51,.51,.47),a3*0.7+a4*0.3)*(0.42+0.42*rd2+0.22*rd1)*(0.75+0.5*a4); rc=mix(rc,C(.30,.33,.22),smoothstep(0.5,0.72,a1*0.5+a4*0.5)*0.45); rc=mix(rc,rc*vec3(1.16,1.,0.82),smoothstep(0.55,0.75,a2)*0.4);
    al=mix(al,rc,bare*fk*0.92*(1.-phK*0.35)); float dk=smoothstep(0.42,0.12,rd1*0.6+rd2*0.4)*oc; al*=1.-fk*dk*0.5; ao=mix(ao,max(ao,0.5),fk)*(1.-fk*(dk*0.4+gu*0.3)); al*=1.+2.3*fk*(1.-smoothstep(0.,0.35,dot(N0,uSunDir))); // a slope in shade still has the whole sky on it
    // the sward from far off: mat grass, bilberry and rush in drifts, dark wet flushes in the gullies, bracken on the lower slopes
    float fq=max(fk,smoothstep(5.,34.,dist)*0.85), gk=fq*(1.-bare)*wl; al*=mix(1.,(0.72+0.56*a3)*(0.82+0.36*a4),gk); al=mix(al,al*vec3(1.28,1.20,0.80),gk*smoothstep(0.50,0.70,a2*0.6+a1*0.4)*0.45); al=mix(al,C(.13,.21,.09),gk*smoothstep(0.52,0.70,1.-a2*0.5-a3*0.5)*0.50); al=mix(al,C(.14,.23,.08),gk*gu*0.55);
    al=mix(al,brk*0.62,gk*clamp(bkK,0.,1.)*seas(vec3(0.12),vec3(0.3),vec3(0.42),vec3(0.42)).x*smoothstep(0.34,0.62,a3*0.32+a2*0.30+a4*0.18+led*0.20));
    // fine cover that stays crisp at any distance: patches fixed to the ground, laid from the side on slopes, the size chosen by how far away they are
    if(fq>0.01&&uClipY<-1e8){ // tussocks stand up, so on ground seen at a slant they still look round, not like streaks: across and along the line of sight each have their own size, both fixed to the ground
      vec2 ev=normalize(vW.xz-uEye.xz+1e-4), gx=dFdx(vW.xz), gy=dFdy(vW.xz), en=vec2(-ev.y,ev.x); float pc=max(max(abs(dot(gx,en)),abs(dot(gy,en))*0.5),0.012), pa=clamp(max(abs(dot(gx,ev))*0.5,abs(dot(gy,ev))),pc*0.5,pc*8.);
      float lc=clamp(-log2(pc*30.),-12.,1.), c0=floor(lc), ct=smoothstep(0.15,0.85,lc-c0), la=clamp(-log2(pa*30.),-13.,2.), a0_=floor(la), at=smoothstep(0.15,0.85,la-a0_); vec4 D=vec4(0.); float fi=0., wS=0.;
      for(int k=0;k<4;k++){ float an=float(k)*0.7853982; vec2 u=vec2(cos(an),sin(an)); float w=pow(abs(dot(u,ev)),14.); if(w<0.06) continue; w-=0.06; vec2 q=vec2(dot(vW.xz,u),dot(vW.xz,vec2(-u.y,u.x)))+float(k)*17.3;
        vec4 e=vec4(0.); float f=0.; for(int i=0;i<4;i++){ float ia=float(i&1), ic=float(i>>1), wt=mix(1.-at,at,ia)*mix(1.-ct,ct,ic); if(wt<0.03) continue; vec2 fr=vec2(exp2(a0_+ia),exp2(c0+ic)); e+=wt*texture(uNoise,q*fr); f+=wt*texture(uNoise,q*fr*2.3+0.4).g; } D+=w*e; fi+=w*f; wS+=w; }
      D/=max(wS,1e-3); fi/=max(wS,1e-3); float tf=smoothstep(0.28,0.68,fi);
      float tu=smoothstep(0.30,0.66,D.g*0.62+D.r*0.38), gp=smoothstep(0.42,0.26,D.b*0.7+D.g*0.3), kk=fq*wl;
     
      al*=mix(1.,(0.70+0.56*tu)*(1.-0.32*gp),kk*(1.-bare*0.4)); al*=mix(1.,0.74+0.47*tf,kk*0.85); al=mix(al,al*vec3(1.35,1.16,0.72),kk*(1.-bare)*smoothstep(0.52,0.64,D.r)*0.26);
      float cr=smoothstep(0.47,0.55,D.b*0.55+D.r*0.45+(a2-0.5)*0.5)*(1.-gp); al=mix(al,rc*(0.55+0.8*tu),kk*cr*smoothstep(0.52,0.70,ex)*(1.-bare)*0.75); // small outcrops and stones through the turf
      N=normalize(N+(vec3(D.r,0.5,D.b)-0.5)*0.55*kk); }
    { float gd_=smoothstep(0.02,0.16,(al.g-al.r*0.72)/max(al.g,1e-3))*(1.-bare)*wl*fq*(1.-clamp(bkK,0.,1.)); float l_=dot(al,vec3(0.3,0.59,0.11)); al=mix(al,l_*vec3(0.84,1.22,0.34),gd_*0.75); } // rich greens on every fell
    if(wd>0.05){ al*=mix(1.,0.50+0.95*smoothstep(0.22,0.78,hW),wd*cK); al=mix(al,al*vec3(0.66,0.98,0.80),wd*cK*fk*smoothstep(0.46,0.60,hV)*0.85); al=mix(al,al*vec3(0.80,0.62,0.60),wd*cK*fk*smoothstep(0.46,0.34,hV)*0.7); ao*=mix(1.,0.5+0.7*hW,wd*cK); }
    rockK=max(rockK*(1.-fk),bare); n2=mix(n2,clamp(0.5+(a1-0.5)*0.9+(a2-0.5)*0.6+(a3-0.5)*0.35,0.,1.),fk); /* the snow line wanders with the ground, not in rows of dots */ }
