import sys,os; os.chdir('/root/work'); sys.path.insert(0,'kit'); f=sys.argv[1]; src=open('kit/compose2.py').read().split("if __name__=='__main__':")[0]
sys.argv=['compose2.py',f,'/tmp/x.mp4']; g={'__name__':'x','__file__':'/root/work/kit/compose2.py'}; exec(compile(src,'compose2','exec'),g)
from PIL import Image
im0=Image.new('RGB',(1080,1920),(90,110,130)); D=g.get('END',25); t=0
while t<D+1:
    im=im0.copy(); (g.get('fx').draw if 'fx' in g and hasattr(g['fx'],'draw') else g['draw'])(im,t); g['captions'](im,t); t+=.4
g['audio'](); print('DT OK',f,D)
