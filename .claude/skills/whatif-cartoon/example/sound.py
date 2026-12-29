import sys;sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else ".claude/skills/whatif-cartoon/engine")
from soundkit import *
# vase
s=S["vase"];tune(s+.02,s+1.05,132,[69,0,72,0,71,0,68,0],[45,40],.16);m.add(drum(110,.2,.6),s+.03,.4);m.add(knock(700),s+.37,.5,.2);m.add(bell(88,.7),s+.37,.12,.3)
for i in range(4):m.add(knock(900-i*60),s+.55+i*.16,.10,.3)
m.add(gliss(86,62,.6),s+1.3,.10,.3);crash(s+DU["vase"]-.5)
# stare, door, hand
s=S["stare"];m.add(tick(700,3000,.08),s+.42,.10);m.add(knock(1200),s+.02,.0)
s=S["door"];m.add(drum(42,1.2,.2),s,.9,0,.5);m.add(pad([33,40,45,46],DU["door"]+DU["hand"]+.1,.1,.2,520),s,.42);m.add(metal(38,2),s,.13,0,.6)
s=S["hand"]
for i in range(3):m.add(drum(50,.4,.1),s+.05+i*.42,.5);m.add(drum(46,.4,.1),s+.2+i*.42,.3)
whoosh(s+.25,.9,.16,200,1500);m.add(metal(86,1.6),s+1.18,.13,.3,.8);m.add(bell(100,1.4),s+1.2,.09,.3,.8)
# run and safe
s=S["run"];tune(s,s+DU["run"],176,[69,72,76,72,77,76,72,69],[45,45,41,40],.2,1);whoosh(s,.4,.35)
for i in range(7):m.add(knock(240+(i%2)*70),s+.05+i*.165,.14)
s=S["safe"]
for i in range(3):m.add(swell(.3,700,2600,.5),s+.05+i*.35,.12)
tune(s+1.1,S["corner"]+.95,112,[72,76,79,76,74,77,76,72],[48,43],.13,.25);m.add(bell(84,1.2),s+1.55,.10,.2,.5)
# corner: the tune stops dead
s=S["corner"];whoosh(s+.35,1.3,.38,350,2600,.4);m.add(swell(.22,1200,7000,.3),s+.98,.22);m.add(gliss(70,46,.35),s+1.0,.10);boing(s+1.38,.14)
# chalk
s=S["chalk"];m.add(pad([45,52,57],DU["chalk"],.2,.4,700),s,.20)
for a in(VO["v7"],):
    for i in range(16):m.add(noise(.07,1800,6500)*np.exp(-T(.07)*22),a+i*.07+rng.random()*.02,.10,rng.uniform(-.5,.5))
for i in range(26):m.add(tick(2500,8000,.04),VO["v8"]+i*.05,.09);m.add(pluck(57+i*.7,.2,1),VO["v8"]+i*.05,.05)
whoosh(VO["v7"]+.55,1.0,.14,400,2600);m.add(knock(500),VO["v7"]+1.55,.4,.5);m.add(drum(60,.6,.4),VO["v9"],.6);m.add(bell(76,2),VO["v9"],.14,0,.6);m.add(bell(83,2),VO["v9"]+.05,.10,0,.6)
# plane, wing
s=S["plane"];m.add(noise(DU["plane"],70,480),s,.10,0,.05);tune(s,s+DU["plane"],120,[72,0,76,79,0,76,71,0,74,77,0,74],[48,55,47,43],.13,.3);pop(s+1.35);m.add(noise(.7,1200,4200)*(np.sin(2*np.pi*17*T(.7))>0),s+.95,.035,.2)
s=S["wing"];m.add(noise(DU["wing"],160,1500),s,.16,0,.05);m.add(pad([45,51,57],DU["wing"],1.2,.2,900),s,.24);whoosh(s,2.4,.3,300,2500);m.add(tick(700,3000,.07),s+.87,.14);pop(s+.95);boing(s+1.62,.16)
# moon: almost nothing
s=S["moon"];m.add(pad([57,64,69,71,76],DU["moon"]+.7,.7,.5,1700),s,.24,0,.8)
for i,k in enumerate([81,88,86,83,81]):m.add(bell(k,2.6),s+.25+i*.62,.06,(-1)**i*.5,.9)
s=S["almost"];m.add(swell(DU["almost"]+.4,120,1900,.93),s,.5);m.add(gliss(40,64,DU["almost"]),s,.12)
s=S["nose"];whoosh(s,.44,.55,400,4200,.4);m.add(drum(48,.9,.3),s+.42,.8,0,.5);boing(s+.44,.3);pop(VO["v14"]+.75,.2)
for i in range(5):m.add(drum(52,.3,.05),s+1.0+i*.36,.22)
s=S["note"];whoosh(s+.2,.5,.16);m.add(noise(.18,1800,7000)*np.exp(-T(.18)*18),s+.72,.14,.3);m.add(pad([53,60,64,69],DU["note"]-.4,1.0,.6,1500),s+.6,.25,0,.6)
for i,k in enumerate([72,76,81,79,76]):m.add(bell(k,2),VO["v16"]-.1+i*.42,.08,(-1)**i*.3,.8)
# home
s=S["dinner"];tune(s,S["second"]+.5,104,[72,76,79,84,79,76,77,74],[48,53,55,43],.17,.2)
for i in range(3):m.add(bell(100,.25),s+.2+i*.6,.05,.1)
s=S["second"];m.add(knock(800),s+.5,.4,.3);m.add(gliss(84,60,.7),s+.62,.10,.3);crash(s+1.42)
s=S["last"];m.add(drum(42,1.2,.2),s+.02,.9,0,.5);m.add(pad([33,40,45,46],2.2,.1,.3,520),s,.42);whoosh(s+.3,.5,.28);m.add(metal(86,1.6),s+.85,.13,.3,.8)
e=s+DU["last"]-1.45
for i,k in enumerate([57,57,64]):m.add(pluck(k,.9,1.4),e+i*.12,.5);m.add(pluck(k-12,.9,.7),e+i*.12,.5);m.add(drum(66,.4,.4),e+i*.12,.6)
m.add(pad([45,52,57,61],1.1,.02,.7,1800),e+.24,.35)
save()
