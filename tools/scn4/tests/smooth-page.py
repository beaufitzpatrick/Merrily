import re
s=open('/tmp/w/srv/nc.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
H='if(window.__cap) return; '
r('function quad(a,b,c,d,mat,col,uvm,v0){ ','function quad(a,b,c,d,mat,col,uvm,v0){ '+H)
r('function cyl(F,a0,b0,c0,a1,b1,c1,r0,r1,mat,col,n){ ','function cyl(F,a0,b0,c0,a1,b1,c1,r0,r1,mat,col,n){ '+H)
r('function ball(F,a,b,c,ra,rb,rc,mat,col,n){ ','function ball(F,a,b,c,ra,rb,rc,mat,col,n){ '+H)
r('function fx(p,size,r,g,b,a){ ','function fx(p,size,r,g,b,a){ '+H)
r('function lamp(p,k){ ','function lamp(p,k){ '+H)
r('function duckGL(F,kind,ph,far){ ','function duckGL(F,kind,ph,far){ '+H)
r('function fxArt(G,o,ps){ ',"window.__K={get FXSC(){return FXSC;},get R_(){return R_;}}; function fxArt(G,o,ps){ if(window.__cap){ window.__cap.push(['A',G,ps]); if(ps.post) ps.post({pt:(i,p)=>i===1?G(0.024,-0.03,1.33):G(0.3,-0.2,0.8)},0.97); return; } ")
r('function fxFig(G,o,ps){ ',"function fxFig(G,o,ps){ if(window.__cap){ window.__cap.push(['F',G,ps]); return; } ")
open('/tmp/w/srv/kt.html','w').write(s)
