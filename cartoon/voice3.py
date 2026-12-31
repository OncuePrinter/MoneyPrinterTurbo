"""Channel voice, step 1: full-quality Supertonic 3 (never the int8 build: it muffles), natural speed. Voice M2. Run with vs/bin/python."""
import re,os,json,numpy as np,soundfile as sf
from supertonic import TTS
R=os.path.expanduser('~/work/tts/st3'); O=os.environ['OUT']+'/'
t=TTS(model_dir=R,auto_download=False,intra_op_num_threads=4); st=t.get_voice_style_from_path(R+f"/voice_styles/{os.environ.get('VOICE','M2')}.json"); only=os.environ.get('ONLY','').split(',')
for name,line in json.load(open(os.environ['SCRIPT'])):
    if only!=[''] and name not in only: continue
    for k in range(int(os.environ.get('TAKES','2'))):
        a,_=t.synthesize(re.sub(r"\b[A-Z]{2,}\b",lambda m:m[0].lower() if m[0]!='NO' else 'No',line),st,total_steps=16,speed=float(os.environ.get('SPEED','1.08')),lang='en'); sf.write(O+f'take_{name}_{k}.wav',np.asarray(a).ravel(),44100)
