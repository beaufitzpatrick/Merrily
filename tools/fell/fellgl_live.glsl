  if(uHx.x>0.5){ /* the hillsides, 2026-12-31: outcrops and ledges, gullies, trodden terraces and rough grass, worked out from the place on the ground, with light and shade of their own */
    float fk=smoothstep(35.,170.,dist), wl=1.-smoothstep(0.25,0.6,wd), px=max(length(fwidth(vW.xz)),0.01); vec2 dn2=normalize(N.xz+vec2(1e-4)); vec2 pA=vW.xz, pB=vec2(vW.x*0.79-vW.z*0.61,vW.x*0.61+vW.z*0.79);
    // on really steep ground the pattern is laid from the side, so a cliff is not a smear
    float stK=smoothstep(0.30,0.46,sl); vec2 pS=vec2(abs(N.x)>abs(N.z)?vW.z:vW.x,vW.y*1.15);
    float a1=texture(uNoise,pA*0.0031+0.13).r, a2=mix(texture(uNoise,pB*0.0113).g,texture(uNoise,pS*0.0113).g,stK), a3=mix(texture(uNoise,pA*0.041+0.3).b,texture(uNoise,pS*0.041).b,stK), a4=mix(texture(uNoise,pB*0.149).r,texture(uNoise,pS*0.149).r,stK);
    float rd1=1.-abs(2.*a2-1.)*1.6, rd2=1.-abs(2.*a3-1.)*1.5, led=texture(uNoise,vec2(vW.y*0.0125+a1*0.9+a2*0.35,a1*0.4)).g;
    // where rock shows: steep ground first, then bands along the slope, never the walled fields
    float ex=sl*2.1+(a1-0.5)*1.5+(a2-0.5)*0.75+(led-0.5)*0.75+smoothstep(330.,680.,vW.y)*0.10+rockK*0.16, oc=smoothstep(0.64,0.84,ex)*(1.-smoothstep(0.2,0.5,mc.r))*wl*(1.-scrK*0.7);
    float hR=(rd1*5.5+rd2*2.6*smoothstep(26.,9.,px)+a4*0.9*smoothstep(3.,1.,px))*smoothstep(0.52,0.98,ex)*wl*(1.-smoothstep(0.2,0.5,mc.r)), hG=(a2*2.2+a3*0.8*smoothstep(26.,9.,px))*(1.-oc)*smoothstep(0.02,0.12,sl)*wl;
    // runnels straight down the slope, gathering into gullies
    float rn2=texture(uNoise,vec2(dot(vW.xz,vec2(-dn2.y,dn2.x))*0.0165+a1*0.22,dot(vW.xz,dn2)*0.0017)).b, gu=smoothstep(0.60,0.74,rn2)*smoothstep(0.10,0.28,sl)*wl; hG-=gu*2.4;
    float hW=wd>0.05?texture(uNoise,pA*0.026).r*0.6+texture(uNoise,pB*0.071).g*0.4:0.; float hT=(hR+hG)*fk+hW*7.*wd*cK;
    vec3 N0=N; N=normalize(mix(N,hxN(N,hT*0.7,vW),mix(0.85,0.55,smoothstep(1.5,7.,px))));
    float bare=oc*smoothstep(0.30,0.62,rd1*0.35+rd2*0.35+(led-0.3)*0.5+(a4-0.5)*0.35*smoothstep(8.,2.,px)+(sl-0.20)*0.9); // turf stays on the ledges, the risers are bare
    vec3 rc=mix(C(.33,.345,.33),C(.51,.51,.47),a3*0.7+a4*0.3)*(0.42+0.42*rd2+0.22*rd1)*(0.75+0.5*a4); rc=mix(rc,C(.30,.33,.22),smoothstep(0.5,0.72,a1*0.5+a4*0.5)*0.45); rc=mix(rc,rc*vec3(1.16,1.,0.82),smoothstep(0.55,0.75,a2)*0.4);
    al=mix(al,rc,bare*fk*0.92*(1.-phK*0.35)); float dk=smoothstep(0.42,0.12,rd1*0.6+rd2*0.4)*oc; al*=1.-fk*dk*0.5; ao=mix(ao,max(ao,0.5),fk)*(1.-fk*(dk*0.4+gu*0.3)); al*=1.+0.9*fk*(1.-smoothstep(0.,0.35,dot(N0,uSunDir))); // a slope in shade still has the whole sky on it
    // the sward from far off: mat grass, bilberry and rush in drifts, dark wet flushes in the gullies, bracken on the lower slopes
    float gk=fk*(1.-bare)*wl; al*=mix(1.,(0.72+0.56*a3)*(0.82+0.36*a4),gk); al=mix(al,al*vec3(1.42,1.20,0.80),gk*smoothstep(0.50,0.70,a2*0.6+a1*0.4)*0.65); al=mix(al,C(.13,.21,.09),gk*smoothstep(0.52,0.70,1.-a2*0.5-a3*0.5)*0.50); al=mix(al,C(.14,.23,.08),gk*gu*0.55);
    al=mix(al,brk*0.62,gk*clamp(bkK,0.,1.)*seas(vec3(0.12),vec3(0.3),vec3(0.42),vec3(0.42)).x*smoothstep(0.35,0.6,a3));
    if(wd>0.05){ al*=mix(1.,0.45+1.05*smoothstep(0.25,0.75,hW),wd*cK); ao*=mix(1.,0.5+0.7*hW,wd*cK); }
    rockK=max(rockK*(1.-fk),bare); n2=mix(n2,clamp(0.5+(a1-0.5)*0.9+(a2-0.5)*0.6+(a3-0.5)*0.35,0.,1.),fk); /* the snow line wanders with the ground, not in rows of dots */ }
