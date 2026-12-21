import json,math,sys
mesh,X,Y,A=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); pids=[int(v) for v in sys.argv[5].split(',')]
ppl=[]
for i,pid in enumerate(pids):
    off=(i-(len(pids)-1)/2)*0.5; d=2.4+(i%2)*1.2
    hd=[A+math.pi, A+math.pi/2, A, A-math.pi/2, A+math.pi*0.75, A+math.pi*1.25][i%6]
    ppl.append([X+d*math.cos(A+off),Y+d*math.sin(A+off),hd,pid])
ev="(()=>{const T=tmW().find(t=>t.mesh==='%s'); const q=tmInv(T,%.2f,%.2f); S.foot.s=q[0]; S.foot.l=q[1]; const st=window.__TLS[T.mesh+T.s]; const L=%s; L.forEach((p,i)=>{ const P=st.P[i]; P.a=p[0]; P.q=p[1]; P.hd=p[2]; P.rest=1e6; P.w.pp=p[3]; ppDress(P.w); }); for(let i=L.length;i<st.P.length;i++){ st.P[i].a=-999; } })()"%(mesh,X,Y,json.dumps(ppl))
print(json.dumps([{'foot':[0,20,A],'ev':ev}]))
