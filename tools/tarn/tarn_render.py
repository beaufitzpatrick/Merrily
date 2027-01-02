# voices for the lines that no longer name the tarn: writes l3/vox/<key>.mp3 and tarn_vo.json (key -> seconds)
import json,subprocess,urllib.request,os
H=os.path.dirname(os.path.abspath(__file__)); OUT=H+'/../../l3/vox'
V={'A':('dz40BqDw09W1t5J5NiLE','eleven_multilingual_v2',''),'N':('U6ZLV4CsqWmXiRGw9RVX','eleven_v3','[warm, quiet, unhurried] ')}
def key(t):
    x=5381
    for c in t: x=((x*33)&0xffffffff)^ord(c)
    o=''
    while x: o='0123456789abcdefghijklmnopqrstuvwxyz'[x%36]+o; x//=36
    return o
M={}
for w,t in json.load(open(H+'/tarn_lines.json')):
    k=key(w+'|'+t); vid,m,tag=V[w]; out=f'{OUT}/{k}.mp3'
    if not os.path.exists(out):
        say=tag+t.replace('Tewitfield','Tyoo-it-field')   # Beau's pronunciation for the narrator
        b=urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64',data=json.dumps({'text':say,'model_id':m}).encode(),headers={'xi-api-key':'dummy','Content-Type':'application/json'}),timeout=90).read(); open(out,'wb').write(b)
    M[k]=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out])),2)
json.dump(M,open(H+'/tarn_vo.json','w')); print(M)
