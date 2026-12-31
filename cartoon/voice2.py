"""Channel voice, step 1 (sherpa-onnx 2.0.4): three takes of every scene line, whole line at once for natural flow."""
import sherpa_onnx as s,glob,os,json,numpy as np,soundfile as sf
u=glob.glob(os.path.expanduser('~/work/tts/d_sherpa*/*/'))[0]; O=os.environ['OUT']+'/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(u+'duration_predictor.int8.onnx',u+'text_encoder.int8.onnx',u+'vector_estimator.int8.onnx',u+'vocoder.int8.onnx',u+'tts.json',u+'unicode_indexer.bin',u+'voice.bin'),num_threads=4)))
for name,line in json.load(open(os.environ['SCRIPT'])):
    for k in range(int(os.environ.get('TAKES','3'))):
        g=s.GenerationConfig(); g.sid=6; g.speed=float(os.environ.get('SPEED','1.18')); g.num_steps=10; g.extra={'lang':'en'}; a=t.generate(line,g); sf.write(O+f'take_{name}_{k}.wav',np.array(a.samples),a.sample_rate)
