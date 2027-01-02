import json,cast
TX="Well now. Arthur, isn't it? Off Merrily. Your chair by the fire's free, if you want it. Nobody else is allowed it. Three times now. We'll have to put your name on a stool. Ta-ra, Arthur. Don't leave it so long next time."
S='very thick, broad '
D={'P.liv':('man of 58, a pub landlord from the Liverpool docks',S+'working-class Scouse accent','quick, wry, warm'),
'P.lam':('man of 63, a pub landlord from Chorley',S+'Lancashire accent','big, slow, jovial, gravelly'),
'P.laf':('woman of 55, a pub landlady from Wigan',S+'Wigan Lancashire accent','loud, motherly, cheerful'),
'P.elf':('woman of 66, a pub landlady from Burnley',S+'East Lancashire accent','dry, deadpan, fond'),
'P.daf':('woman of 49, a pub landlady from Skipton',S+'Yorkshire Dales accent','bright, brisk, friendly'),
'P.yom':('man of 70, a pub landlord from Bingley',S+'West Yorkshire accent','gruff, blunt, kind underneath'),
'P.lem':('man of 44, a pub landlord from Leeds',S+'Leeds Yorkshire accent','easy, joking, lively'),
'P.prf':('woman of 61, a pub landlady from Preston',S+'Preston Lancashire accent','gentle, husky, unhurried'),
'P.lcm':('man of 67, a pub landlord from Garstang',S+'rural North Lancashire accent','soft, slow, twinkling'),
'P.scm':('man of 52, a pub landlord from Glasgow',S+'Glasgow Scottish accent','deep, warm, teasing'),
'P.scf':('woman of 57, a pub landlady from Dundee',S+'Dundee Scottish accent','bright, sharp, welcoming')}
TAG={'P.liv':'strong Scouse accent, Liverpool','P.lam':'strong Lancashire accent','P.laf':'strong Lancashire accent, Wigan','P.elf':'strong Lancashire accent, Burnley','P.daf':'strong Yorkshire accent','P.yom':'strong Yorkshire accent','P.lem':'strong Yorkshire accent, Leeds','P.prf':'strong Lancashire accent, Preston','P.lcm':'strong Lancashire accent','P.scm':'strong Scottish accent, Glasgow','P.scf':'strong Scottish accent, Dundee'}
AT={'P.liv':'ll:liv ll:mag','P.lam':'ll:bur ll:adl ll:cho ll:bnl lt:bsj','P.laf':'ll:par ll:wig ll:bla ll:chu','P.elf':'ll:bar ll:fou','P.daf':'ll:gar ll:ski ll:kil','P.yom':'ll:ema ll:sil ll:bin','P.lem':'ll:app ll:rod ll:lee','P.prf':'lt:ruf lt:tar lt:prj lt:bol','P.lcm':'lt:gar lt:bil lt:lan lt:car','P.scm':'lt:sal lt:gal','P.scf':'ll:bwk lt:hes lt:tew'}
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    cast.D.update(D); cast.TX=TX; R={}
    with ThreadPoolExecutor(5) as ex:
        for k,v in ex.map(cast.design,D): R[k]=v; json.dump(R,open('pub_dz.json','w')); print(k,[p['us'] for p in v['p']],flush=True)
