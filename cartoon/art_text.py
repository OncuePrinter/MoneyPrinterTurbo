from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import os
W=os.path.expanduser('~/work/'); P='/mnt/project-files/danger-channel/'
F=lambda s:ImageFont.truetype(W+'font/L.ttf',s)
a=ImageEnhance.Color(Image.open(W+'out/art_avatar.png').convert('RGB')).enhance(1.2); a.save(P+'kevin-profile-picture.png')
b=ImageEnhance.Color(Image.open(W+'out/art_banner.png').convert('RGB')).enhance(1.15); d=ImageDraw.Draw(b); k=dict(stroke_width=12,stroke_fill=(20,18,30))
d.text((425,425),"DON'T PANIC,",font=F(104),fill=(255,255,255),**k); d.text((425,535),"KEVIN",font=F(150),fill=(255,176,32),**k)
d.text((427,695),"Cartoon survival stories",font=F(44),fill=(255,255,255),stroke_width=6,stroke_fill=(20,18,30))
b.save(P+'youtube-banner.png')
c=b.copy(); ImageDraw.Draw(c).rectangle((406,407,1642,745),outline=(255,0,0),width=3); s=Image.new('RGB',(1824,576)); s.paste(c.resize((1024,576)),(0,0)); s.paste(a.resize((576,576)),(1030,0)); s.paste(a.resize((98,98)),(1650,100)); s.save(W+'out/sheet.png')
