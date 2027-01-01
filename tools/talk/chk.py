import json,sys,os,re,subprocess,difflib,numpy as np
from multiprocessing import Pool
M='/home/user/w/asr/sherpa-onnx-whisper-base.en/'
def init():
    global R; import sherpa_onnx
    R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'base.en-encoder.int8.onnx',decoder=M+'base.en-decoder.int8.onnx',tokens=M+'base.en-tokens.txt',num_threads=1)
def nz(s): return re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
def f(a):
    k,t=a; b=subprocess.run(['ffmpeg','-v','error','-i',f'/home/user/w/v/{k}.wav','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32); s=R.create_stream(); s.accept_waveform(16000,np.concatenate([x,np.zeros(8000,np.float32)])); R.decode_stream(s); h=s.result.text
    return k,t,h,round(difflib.SequenceMatcher(None,nz(t),nz(h)).ratio(),2),round(len(x)/16000,2)
if __name__=='__main__':
    L=[(l['k'],l['t']) for l in json.load(open(sys.argv[1])) if os.path.exists(f"v/{l['k']}.wav") and l['k'] not in (json.load(open('chk.json')) if os.path.exists('chk.json') else {})]
    L=L[:int(sys.argv[2])]
    with Pool(4,init) as p: O=p.map(f,L,chunksize=8)
    D=json.load(open('chk.json')) if os.path.exists('chk.json') else {}
    for o in O: D[o[0]]=o[1:]
    json.dump(D,open('chk.json','w')); print(len(D),'checked'); 
