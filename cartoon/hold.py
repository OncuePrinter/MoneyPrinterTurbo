import json,sys
o,h=sys.argv[1],float(sys.argv[2]); v=json.load(open(o+'/out/voice.json')); v[-1][1]=v[-1][2][-1][2]+h
for f in('voice','timing','timing_old'): json.dump(v,open(f'{o}/out/{f}.json','w'),indent=1)
