import json,urllib.request,urllib.error,base64,sys,subprocess,os,numpy as np,parselmouth,time
from concurrent.futures import ThreadPoolExecutor
import acc
Y='very thick, broad West Yorkshire accent'; L='very thick, broad East Lancashire accent'
D={'dot':('woman of 68, a retired district nurse from Todmorden',Y,'warm, brisk, dry, no-nonsense'),
'sol':('Black British man of 67, a retired railway signalman who has lived in Leeds all his life',"very thick, broad Leeds Yorkshire accent",'deep, gentle, unhurried, quietly amused'),
'wren':('woman of 34 from Halifax, a shy fiddle repairer',Y,'soft, low, gentle, a bit awkward'),
'C.bev':('woman of 50, a market stall holder from Skipton','very thick, broad Yorkshire Dales accent','loud, cheeky, warm'),
'C.harold':('man of 78, a canal angler from Burnley',L,'gruff, grudging, gravelly, slow'),
'C.ibb':('man of 74, a retired doctor from Blackburn',L,'kindly, bumbling, enthusiastic'),
'C.col':('big man of 55, a coal boatman from Wigan','very thick, broad Wigan Lancashire accent','deep, friendly, slow'),
'C.lin':('Black British woman of 42, a volunteer organiser from Leeds','very thick, broad Leeds Yorkshire accent','fast, bossy, cheerful'),
'C.nas':('British Asian woman of 66, a retired maths teacher born in Preston','very thick, broad Preston Lancashire accent','precise, dry, dignified'),
'C.kyle':('boy of about 18 from Lancaster','very thick, broad Lancashire accent','shy, mumbling, earnest, light voice'),
'C.edna':('woman of 74 who runs a tea room in Burscough','very thick, broad Lancashire accent','stern, clipped, deadpan, secretly kind'),
'C.niamh':('woman of 32 from Glasgow, a country vet','very thick, broad Glasgow Scottish accent','capable, tired, good-humoured'),
'C.gareth':('man of 45, an absent-minded ecologist from Kendal','very thick, broad Cumbrian accent','flustered, breathless, sweet'),
'C.dev':('British Asian man of 29, a software developer from Liverpool','very thick, broad Liverpool Scouse accent','quick, friendly, baffled'),
'C.ffion':('woman of 38, an anxious potter','very thick, broad Yorkshire accent','nervous, funny, warm'),
'C.callum':('man of 30, a shy painter from Aberdeen','very thick, broad Aberdeen Scottish accent','hesitant, quiet, gentle'),
'C.agnes':('woman of 88 from Ayrshire','very thick, old-fashioned broad Ayrshire Scottish accent','small, slow, soft, a little frail, twinkling'),
'C.priya':('British Asian woman of 28, a night nurse from Bradford','very thick, broad Bradford Yorkshire accent','tired, quick, kind'),
'C.nell':('woman of 52, a newspaper reporter from Huddersfield',Y,'shrewd, warm, direct'),
'C.sandra':('woman of 58, a local radio presenter from Oldham','very thick, broad Oldham Lancashire accent','bright, chatty, big-hearted'),
'eleanor':('woman of 60, a solicitor from Skipton','very thick, broad Yorkshire accent','calm, clever, dry, reassuring'),
'richard':('man of 61, a businessman','very thick, broad Yorkshire accent','blunt, impatient, loud'),
'margaret':('woman of 59, a former carer','very thick, broad Yorkshire accent','weary, hurt, steady'),
'david':('man of 56, an accountant','very thick, broad Yorkshire accent','dry, exact, flat'),
'helen':('woman of 52','very thick, broad Yorkshire accent','soft, tearful, affectionate'),
'hattie':('woman of 26 from Newcastle upon Tyne, a boat electrician','very thick, broad working-class Geordie accent from Tyneside','bright, quick, cheeky, warm, light and fairly high, not husky')}
TX="Come on up, love, and mind the mud. I've had nowt but a cup of tea and a buttered crumpet since Sunday. The farmer parked his car near the harbour for four hours, and my mother never heard a word. Cup. Put. Bus. Bush. Luck. Look. Mud. Good."
ACC=lambda k:'[strong '+{'hattie':'Geordie accent, Newcastle','C.dev':'Scouse accent, Liverpool','C.callum':'Scottish accent, Aberdeen','C.agnes':'Scottish accent, Ayrshire','C.niamh':'Scottish accent, Glasgow'}.get(k,('Cumbrian' if 'Cumbrian' in D[k][1] else 'Lancashire' if 'Lancashire' in D[k][1] else 'Yorkshire')+' accent')+'] '
def design(k,tag=''):
    a,b,c=D[k]; sc="Scottish" in b; d=f"{chr(65)} {'Scottish' if sc else 'Northern English'} {a}. {b[0].upper()+b[1:]}, unmistakably {'Scottish' if sc else 'Northern English working class'}, never Southern English and never American.{'' if sc else ' Flat northern vowels.'} {c[0].upper()+c[1:]}. Natural conversational speech. Studio quality."
    for t in range(6):
        try:
            r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-voice/design',data=json.dumps({'voice_description':d,'text':TX,'model_id':'eleven_ttv_v3'}).encode(),headers={'xi-api-key':'x','Content-Type':'application/json'})
            P=json.load(urllib.request.urlopen(r,timeout=120))['previews']; break
        except urllib.error.HTTPError as e: print(k,e.code,e.read()[:160]); time.sleep(5*(t+1))
    O=[]
    for p in P:
        f=f"v/c_{k}_{p['generated_voice_id']}.mp3"; open(f,'wb').write(base64.b64decode(p['audio_base_64'])); O.append({'id':p['generated_voice_id'],'f':f,'us':acc.rho(f)})
    return k,{'d':d,'p':O}
if __name__=='__main__':
    R=json.load(open('cast_dz.json')) if os.path.exists('cast_dz.json') else {}
    K=[k for k in (sys.argv[1:] or D) if k not in R or sys.argv[1:]]
    with ThreadPoolExecutor(5) as ex:
        for k,v in ex.map(design,K): R[k]=v; json.dump(R,open('cast_dz.json','w')); print(k,[p['us'] for p in v['p']],flush=True)
