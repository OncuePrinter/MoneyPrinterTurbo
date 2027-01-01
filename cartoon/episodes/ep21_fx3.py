BT=cq('bite',1)+.10; NK=cq('end',2,.55)+.42; AV=cq('hosp',2); WR=cq('tie',1); HAPPY=S['hosp']['t']; DROPS=[(cq('end',2)+.2,NK)]
HITS=[(BT,14),(WR+.1,8),(cq('end',2)+.3,10),(NK,12)]
def draw(im,t):
    if cq('away',1)+.1<=t<cq('away',2): cross(im,W/2,290,.62*popk(t-cq('away',1)-.1))
    note(im,t,cq('away',2),S['suck']['t'],'Color? Size? Shape?',230,62)
    if S['suck']['t']+.15<=t<cq('suck',1): cross(im,W/2,290,.62*popk(t-S['suck']['t']-.15))
    for a,b in((S['tie']['t'],cq('tie',0,.36)),(cq('tie',0,.36),cq('tie',0,.68)),(cq('tie',0,.68),WR)):
        if a+.18<=t<b: cross(im,W/2,270,.6*popk(t-a-.18))
    big(im,t,S['still']['t'],cq('still',1),'KEEP STILL',230,120)
    if cq('still',1)+.1<=t<S['hosp']['t']: cross(im,W/2,290,.62*popk(t-cq('still',1)-.1))
def his(t,d=1.0,g=.5,i=2): play('hiss',t,g,i,d)
def sound3():
    a=S['away']['t']; s=S['suck']['t']; r=cq('ring',0,.42); l=S['still']['t']; h=S['hosp']['t']; e=cq('end',2); cuts3(); amb('wind',0,cq('hosp',1),.10,8,lo=150)
    his(0,BT,.7); play('rattle',0,.35,0,BT); play('whip',BT-.06,.8); play('bone',BT,.8); squawk(BT+.05,.6); play('thud2',BT+.02,.5); steps3(BT+.35,a,.19,.45)
    steps3(a+.05,cq('away',1)-.1,.2,.4,'mud'); his(cq('away',1),1.2,.5,0); play('rattle',cq('away',1)+.1,.25,0,1); play('mud',cq('away',2)+.2,.35,0,1); cluck3(cq('away',2)+.3,.45)
    [play('pop1',s+.4+k*.32,.4,k%4) for k in range(3)]; play('bubbles',cq('suck',1)+.2,.5,1,1.3,.8); cluck3(cq('suck',1)+1.2,.4); [play('bubbles',cq('suck',1)+1.2,.4,0)]
    for i,t in enumerate((S['tie']['t'],cq('tie',0,.36),cq('tie',0,.68))): play(('cloth1','whip','crunch')[i],t+.12,.6)
    play('thud3',WR+.1,.6); play('woodcrack',WR+.15,.3,2,.8,.5); play('pop2',r,.6); play('bell',r+.34,.45,0,.5,1.4); play('flutter',cq('ring',1)+.1,.35)
    [play('heart',l+.1+k*.6,.8,k) for k in range(1)]; steps3(cq('still',1),h,.196,.5); [play('heart',cq('still',1)+k*.38,.6,k) for k in range(5)]; squawk(cq('still',1)+.4,.45)
    steps3(h,cq('hosp',1),.17,.4); play('carhorn',h+.2,.15,0,.6,1.3); play('door',cq('hosp',1),.4); cheer3(AV+.05,.35)
    cluck3(S['end']['t']+.4,.4); his(e+.28,1.6,.7); play('rattle',e+.5,.4,0,1.2); play('thud2',e+.3,.4); squawk(NK,.8); squawk(NK+.5,.6,1); steps3(NK,END,.16,.4); end3()
ENDY=1420
