
// Pitched paths on the steep ground (1 January 2027): each step is a row of two flat, worn slabs, level-topped and a short rise above the one below, with their backs buried in the hill. Picture only: the ground walked on is the same.
function c2Step(x,z,ux,uz,g,h1,h2,ha,hb,near){ // centre; the way uphill; ground height; two chance numbers; half depth, half width
  const e=0.3, gF=g(x-ux*e,z-uz*e), gB=g(x+ux*e,z+uz*e), gL=g(x-uz*hb,z+ux*hb), gR=g(x+uz*hb,z-ux*hb), sl=Math.max(0,Math.min(0.8,(gB-gF)/(2*e))), sc=(gL-gR)/(2*hb), y0=(gF+gB+g(x,z))/3+0.045+0.02*h2, n=near?14:8, tl=0.30+0.16*h1, cs=Math.cos((h1-0.5)*0.22), sn=Math.sin((h1-0.5)*0.22);
  const V=(a,b,y,u)=>{ const a2=a*cs-b*sn, b2=a*sn+b*cs; return [x+ux*a2-uz*b2,y,z+uz*a2+ux*b2,0,0,0,u,h2*7.9]; }, T=[], M=[], D=[], col=[0.30+0.34*h2,0.30+0.34*h2,0.30+0.34*h2];
  for(let k=0;k<n;k++){ const t=(k+0.5)/n*6.28318, c=Math.cos(t), s=Math.sin(t), r=Math.pow(Math.pow(Math.abs(c),5)+Math.pow(Math.abs(s),5),-0.2)*(0.93+0.13*((Math.sin(k*12.9898+h1*78.2+h2*31.7)*43758.5453%1+1)%1)), a=c*ha*r, b=s*hb*r, yt=y0+a*sl*tl+b*sc*0.6+(c*(h2-0.5)+s*(h1-0.5))*0.03;
    T.push(V(a-c*0.045,b-s*0.045,yt,0.75)); M.push(V(a,b,yt-0.028,0.42)); D.push(V(a+c*0.012,b+s*0.012,y0+a*sl-0.16,0)); }
  const ct=V(0,0,y0+0.004,1); for(let k=0;k<n;k+=2) quad(ct,T[k],T[(k+1)%n],T[(k+2)%n],90,col,3);
  for(let k=0;k<n;k++){ const q=(k+1)%n; quad(M[k],M[q],T[q],T[k],90,col,3); quad(D[k],D[q],M[q],M[k],90,col,3); } }
function c2Row(x0,z0,dx,dz,L,al,nx,nz,W,ix,odd,rise,g){ const up=rise>=0?1:-1, ux=dx/L*up, uz=dz/L*up, h1=l3ih(ix,ix*3+7), h2=l3ih(ix+5,ix*7+1), h3=l3ih(ix+11,ix*5+3), f=0.50+0.22*h1, side=odd?1:-1, near=L<9, P=[[side*(W/2-W*f/2),W*f/2-0.012,h1,h2],[-side*(W/2-W*(1-f)/2),W*(1-f)/2-0.012,h3,h1]];
  for(const [b,hb,p,q] of P){ const x=x0+dx*al+nx*b, z=z0+dz*al+nz*b; c2Step(x,z,ux,uz,g,p,q,0.35+0.03*q,hb,near); } }
