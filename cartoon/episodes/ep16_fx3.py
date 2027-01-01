GV=cq('end',2,.80); B1=cq('bag',2)-.25; J=cq('bag',3); HAPPY=S['wash']['t']; DROPS=[(cq('end',1),GV)]; DV=cq('dog',1,.46)
HITS=[(DV,10),(B1,14),(J+.02,12),(cq('ball',0,.7),16),(GV+.2,8)]
def draw(im,t):
    if S['run']['t']+.12<=t<cq('run',1): cross(im,W/2,290,.62*popk(t-S['run']['t']-.12))
    big(im,t,S['tree']['t'],cq('tree',1),'FREEZE',230,140); big(im,t,cq('bag',1),B1+1.0,'BLOCK IT',230,140); big(im,t,cq('ball',1),S['wash']['t'],'PROTECT YOUR NECK',230,96,Wt)
    note(im,t,S['wash']['t'],cq('wash',1),'Soap + water: 15 minutes',230,58); note(im,t,cq('wash',1),S['end']['t'],'Rabies shots work if you go FAST',230,54)
def bark(t,g=.8,i=0,rate=.86): play(('bark2','bark3','bark5')[i%3],t,g,0,.42,rate)
def growl3(t,d,g=.6): play('growl2',t,g,2,min(d,1.25),.85)
def sound3():
    amb('birds2',0,HAPPY,.10,lo=300); cuts3(); r=S['run']['t']; t=S['tree']['t']; bk=S['back']['t']; bg=S['bag']['t']; bl=S['ball']['t']; w=S['wash']['t']; e=S['end']['t']
    growl3(0,.6,.7); [bark(x,.8,i) for i,x in enumerate((.18,.62,1.02,1.55,2.0,2.4))]; steps3(0,r,.17,.40,rate=.8); squawk(.08,.6); squawk(DV+.02,.6,1); play('whoosh2',DV-.05,.5,0,.5,1.2)
    steps3(r,t,.157,.45); [bark(r+.35+k*.62,.7,k) for k in range(4)]; play('pop2',cq('run',1),.6)
    play('cloth1',t+.25,.5); play('runleaf',t+.35,.55,2,.5); [play('birds',t+.9+k*.55,.16,k,.35,1.3) for k in range(3)]; growl3(t+1.0,1.2,.55)
    steps3(cq('back',1),bg,.40,.28); play('pant1',bk+.1,.4,0,.8)
    [bark(bg+.03+k*.30,.9,k) for k in range(3)]; play('bone',B1,.8); growl3(B1+.05,1.2,.9); play('cloth2',B1+.2,.5); play('crunch',J,.7); play('rip1',J+.25,.7); growl3(J+.1,.7,.8)
    bark(bl+.05,.9); play('fall1',bl+.42,.9); play('thud2',bl+.42,.6); play('cloth1',cq('ball',1),.5); play('pant2',cq('ball',1,.3),.5,0,1.3)
    amb('flow',w,cq('wash',1),.32); play('splash3',w+.1,.3,5,.4); [play('cloth2',w+.25+k*.28,.25,0,None,1.3) for k in range(7)]; steps3(cq('wash',1),e,.225,.35)
    growl3(e+.15,1.0,.5); growl3(cq('end',1)+.2,1.2,.75); cluck3(cq('end',2)-.15,.55); play('pop1',GV+.16,.5,2); play('bone',GV+.5,.5); bark(GV+.75,.5,2,1.05); play('pant2',GV+1.0,.45,0,1.6); end3()
