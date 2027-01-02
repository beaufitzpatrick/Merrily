#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int W,N; float *H,*K,*M,*S,*F; static unsigned long long s=88172645463325252ULL; static double rnd(){ s^=s<<13; s^=s>>7; s^=s<<17; return (s>>11)*(1.0/9007199254740992.0);} 
#define I(x,y) ((y)*W+(x))
int main(int c,char**v){ int drops=atoi(v[1]); FILE*f=fopen("/tmp/w/crag/in.bin","rb"); fread(&W,4,1,f); fread(&N,4,1,f); int n=W*N; H=malloc(4*n);K=malloc(4*n);M=malloc(4*n);S=calloc(n,4);F=calloc(n,4); fread(H,4,n,f);fread(K,4,n,f);fread(M,4,n,f); fclose(f);
 for(int d=0;d<drops;d++){ double x=2+rnd()*(W-5),y=2+rnd()*(N-5),dx=0,dy=0,sp=1,w=1,sd=0; if(M[I((int)x,(int)y)]<0.05) continue;
  for(int t=0;t<130;t++){ int i=x,j=y; double u=x-i,q=y-j; int k=I(i,j); double a=H[k],b=H[k+1],e=H[k+W],g=H[k+W+1]; double gx=((b-a)*(1-q)+(g-e)*q)/2,gy=((e-a)*(1-u)+(g-b)*u)/2, h=(a*(1-u)+b*u)*(1-q)+(e*(1-u)+g*u)*q;
   dx=dx*0.12-gx*0.88; dy=dy*0.12-gy*0.88; double l=hypot(dx,dy); if(l<1e-4) break; dx/=l;dy/=l; double nx=x+dx,ny=y+dy; if(nx<2||ny<2||nx>W-4||ny>N-4) break; int i2=nx,j2=ny; double u2=nx-i2,q2=ny-j2; int k2=I(i2,j2); double h2=(H[k2]*(1-u2)+H[k2+1]*u2)*(1-q2)+(H[k2+W]*(1-u2)+H[k2+W+1]*u2)*q2, dh=h2-h;
   double cap=fmax(-dh/2,0.02)*sp*w*2.2; F[k]+=w; double wt[4]={(1-u)*(1-q),u*(1-q),(1-u)*q,u*q}; int o[4]={k,k+1,k+W,k+W+1};
   if(dh>0||sd>cap){ double dp=dh>0?fmin(dh,sd):(sd-cap)*0.10; sd-=dp; for(int z=0;z<4;z++){ H[o[z]]+=dp*wt[z]*M[o[z]]; S[o[z]]+=dp*wt[z]; } }
   else { double hard=0.35+0.65*(1-K[k]); double er=fmin((cap-sd)*0.16*hard,-dh*0.6); if(er>0.35) er=0.35; sd+=er; for(int z=0;z<4;z++) H[o[z]]-=er*wt[z]*M[o[z]]; }
   sp=sqrt(fmax(0.05,sp*sp-dh*0.35)); if(sp>4) sp=4; w*=0.985; x=nx;y=ny; } }
 // rockfall settles below the faces at its angle of rest (about 36 degrees)
 float *D=calloc(n,4); for(int j=2;j<N-2;j++) for(int i=2;i<W-2;i++){ int k=I(i,j); if(K[k]>0.5&&M[k]>0.5){ float mx=0; for(int a=-1;a<2;a++) for(int b=-1;b<2;b++) mx=fmaxf(mx,H[k]-H[k+a+b*W]); if(mx>3.4) D[k]=(0.5f+1.9f*(float)rnd()); } }
 float *T=malloc(4*n); for(int i=0;i<n;i++) T[i]=D[i]; const float tal=0.73f*2; for(int it=0;it<700;it++){ for(int j=1;j<N-1;j++) for(int i=1;i<W-1;i++){ int p=(it&1)?j:N-1-j, r=(it&2)?i:W-1-i, k=I(r,p); if(T[k]<=0.001f) continue; float bs=0; int bk=-1; for(int a=-1;a<2;a++) for(int b=-1;b<2;b++){ if(!a&&!b) continue; int k2=k+a+b*W; float L=(a&&b)?1.414f:1.f, df=(H[k]+T[k]-H[k2]-T[k2])-tal*L; df/=L; if(df>bs){bs=df;bk=k2;} } if(bk>=0){ float mv=fminf(T[k],bs*0.5f); T[k]-=mv; T[bk]+=mv; } } }
 f=fopen("/tmp/w/crag/out.bin","wb"); fwrite(H,4,n,f); fwrite(T,4,n,f); fwrite(F,4,n,f); fwrite(S,4,n,f); fclose(f); return 0; }
