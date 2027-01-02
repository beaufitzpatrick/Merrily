
  if(uHx.x>0.5&&uHx.w<0.5&&inC<0.5){
    bool grn=vCol.g>vCol.r*1.12;
    if((m==83||m==84)&&!grn&&N.y>0.7&&uSnow<0.5){ /* setts: worn grey and brown gritstone, no longer pale blue */ float l_=dot(al,vec3(0.3,0.59,0.11)), a1=texture(uNoise,vG.xz*0.37).r, a2=texture(uNoise,vG.xz*0.061+0.3).g; vec3 st=mix(vec3(1.06,1.0,0.90),vec3(0.98,1.0,1.0),smoothstep(0.35,0.65,a1)); al=mix(al,vec3(l_)*st,0.85); al=al/(1.+max(l_-0.16,0.)*2.4)*(0.74+0.42*a2); }
    else if(m==1&&N.y>0.6&&uSnow<0.5){ /* pasture: tussocks, worn places and weeds strewn at random, sized for the distance they are seen from */ vec2 p=vG.xz; float fw=max(length(dFdx(vG.xz)),length(dFdy(vG.xz))); vec3 k=vec3(1.); float s1=0.;
      vec4 f1=texture(uHA,vec3(p/46.,7.)), f2=texture(uHA,vec3(mat2(0.8,0.6,-0.6,0.8)*p/17.+0.31,7.)), f3=texture(uHA,vec3(mat2(0.6,0.8,-0.8,0.6)*p/170.+0.57,7.));
      float n_=smoothstep(6.,26.,dist)*(1.-0.75*smoothstep(0.25,0.8,V.y)), w2=n_*(1.-smoothstep(0.05,0.35,fw)), w1=n_*(1.-smoothstep(0.2,1.4,fw)); 
      float t2=smoothstep(0.62,0.95,f2.r), t1=smoothstep(0.66,0.97,f1.r), t3=smoothstep(0.60,0.96,f3.r);
      al*=1.-0.30*t2*w2; al*=1.-0.34*t1*w1; al=mix(al,al*vec3(1.30,1.12,0.72),smoothstep(0.55,0.95,f1.b)*0.55*w1); al=mix(al,al*vec3(0.74,0.84,0.72),t3*0.55*n_); al=mix(al,al*vec3(1.22,1.06,0.70),smoothstep(0.6,0.95,f3.b)*0.45*n_); al*=1.+0.16*(f2.g-0.5)*w2; }
    if(grn&&N.y>0.7&&(m==83||m==84)&&uSnow<0.5){ float l_=dot(al,vec3(0.3,0.59,0.11)); vec4 f1=texture(uHA,vec3(vG.xz/7.3,7.)), f2=texture(uHA,vec3(mat2(0.8,0.6,-0.6,0.8)*vG.xz/23.,7.)); al=mix(vec3(l_),al,0.66)*vec3(1.10,1.0,0.95); al*=(0.86+0.28*f1.g)*(1.-0.20*smoothstep(0.7,0.97,f1.r)); al=mix(al,al*vec3(1.32,1.12,0.7),smoothstep(0.55,0.95,f2.b)*0.45); }
  }
