# pf.py N fxfile t1,t2,.. : quick look at finished frames with a given label file
import sys,os,runpy
from PIL import Image
n,fx,T=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')]; os.environ['OUT']=f'/root/work/ep{n}/out'; sys.argv=['compose3.py',fx,'x']; sys.path.insert(0,'/root/work/kit')
g=runpy.run_path('/root/work/kit/compose3.py',run_name='q'); print('END',g['END'])
L=[Image.frombytes('RGB',(1080,1920),g['frame'](int(t*24))).resize((324,576)) for t in T]; c=6; W=Image.new('RGB',(330*c,582*((len(L)+c-1)//c)),'white'); [W.paste(x,(330*(i%c),582*(i//c))) for i,x in enumerate(L)]; W.save('/tmp/pf.png')
