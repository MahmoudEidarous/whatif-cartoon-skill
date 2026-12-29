"""Every sound is made by code. In sound.py:  from soundkit import *   then place sounds with m.add(sound, second, loudness, left/right -1..1, room 0..1) and end with save()."""
import os,sys,json,subprocess,numpy as np
C=json.load(open("cues.json"));SR=48000;N=int(SR*C["total"]);rng=np.random.default_rng(4)
class Mix:
    def __init__(s):s.d=np.zeros((N+SR*4,2));s.w=np.zeros((N+SR*4,2))
    def add(s,x,t,g=1,pan=0,wet=.25):
        i=int(t*SR);n=min(len(x),len(s.d)-i)
        if i<0 or n<=0:return
        st=np.stack([x[:n]*np.cos((pan+1)*np.pi/4),x[:n]*np.sin((pan+1)*np.pi/4)],1)*g*1.41;s.d[i:i+n]+=st;s.w[i:i+n]+=st*wet
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def filt(x,lo,hi):
    f=np.fft.rfftfreq(len(x),1/SR);X=np.fft.rfft(x);return np.fft.irfft(X/np.sqrt(1+(lo/np.maximum(f,1))**6)/np.sqrt(1+(f/hi)**6),len(x))
def noise(d,lo,hi):x=filt(rng.standard_normal(int(d*SR)),lo,hi);return x/np.abs(x).max()
def pluck(m,d=1.6,br=1.,n=14):t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*(1+.0002*k*k)*t+k)*np.exp(-t*(2.2+1.7*k/br))*np.sin(k*1.9)/k**.9 for k in range(1,n) if f*k<15000);return x*np.minimum(1,t*900)*.5
def bell(m,d=2.6):t=T(d);f=hz(m);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in[(1,1,1.6),(2.0,.45,2.6),(3.01,.25,4),(5.4,.16,8),(8.9,.06,14)])*np.minimum(1,t*2000)*.4
def pad(ms,d,a=.9,r=1.2,hi=1500):
    t=T(d);x=sum(np.sin(2*np.pi*hz(m)*k*(1+dt)*t+rng.random()*6)/k**1.4 for m in ms for k in range(1,8) for dt in(-.0018,.0016));x=filt(x,60,hi);return x/np.abs(x).max()*np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def flute(m,d):t=T(d);v=1+.005*np.sin(2*np.pi*5.2*t)*np.clip(t*2-.4,0,1);f=hz(m);p=2*np.pi*np.cumsum(f*v)/SR;return(np.sin(p)+.22*np.sin(2*p)+.08*np.sin(3*p)+noise(d,f*.9,f*4)*.10)*np.clip(t*9,0,1)*np.clip((d-t)*5,0,1)*.4
def drum(f=90,d=.5,s=.3):t=T(d);return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*30))/30*8))*np.exp(-t*11)+noise(d,300,3500)*np.exp(-t*60)*s
def tick(lo=1800,hi=7000,d=.09):t=T(d);return noise(d,lo,hi)*np.exp(-t*70)
def knock(f):t=T(.16);return(np.sin(2*np.pi*f*t)*np.exp(-t*42)+.6*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*70)+noise(.16,500,5000)*np.exp(-t*120)*.6)
def swell(d,lo,hi,pk=.6):t=T(d)/d;return noise(d,lo,hi)*np.where(t<pk,(t/pk)**2,((1-t)/(1-pk))**1.5)
def metal(m,d=2.2,a=1):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*r*t+r)*np.exp(-t*(1.6+r*.9))/(1+r*.35) for r in(1,1.52,2.31,2.97,4.13,5.68,7.2))*.35*a
def gliss(a,b,d):t=T(d);f=hz(a)*(hz(b)/hz(a))**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*.4

S={s["n"]:s["s"] for s in C["shots"]};DU={s["n"]:s["d"] for s in C["shots"]};VO={l["id"]:l["s"] for l in C["lines"]};m=Mix()   # start and length of every shot, start of every line
def crash(t,g=1):
    m.add(noise(.5,900,11000)*np.exp(-T(.5)*13),t,.55*g,.3,.4);m.add(drum(70,.4,.5),t,.35*g)
    for i in range(16):m.add(bell(rng.uniform(92,112),.5),t+rng.random()**2*.55,.07*g,rng.uniform(-.2,.8),.4)
def whoosh(t,d=.5,g=.3,lo=300,hi=3200,p=0):m.add(swell(d,lo,hi,.55),t,g,p,.3)
def pop(t,g=.25):m.add(gliss(66,84,.09),t,g);m.add(tick(1500,6000,.05),t,g*.5)
def boing(t,g=.2):x=T(.5);m.add(np.sin(2*np.pi*(190*x+26*np.sin(2*np.pi*13*x)*np.exp(-x*5)/2))*np.exp(-x*6),t,g)
def tune(t0,t1,bpm,notes,bass,g=.2,perc=0,br=.8):
    b=30/bpm;i=0;t=t0
    while t<t1-.08:
        k=notes[i%len(notes)]
        if k:m.add(pluck(k,.6,br),t,g,(-1)**i*.3,.2)
        if i%2==0:m.add(pluck(bass[(i//2)%len(bass)],.7,.5),t,g*1.5,0,.1)
        if perc:
            if i%4==0:m.add(drum(66,.3,.3),t,.36*perc)
            if i%4==2:m.add(noise(.12,900,8000)*np.exp(-T(.12)*32),t,.22*perc,.1)
            m.add(tick(6000,14000,.04),t,.06*perc,.4)
        i+=1;t+=b
def save(out="sound.wav"):
    """adds the room, lowers the music under the voice, evens the loudness"""
    t=T(1.6);ir=np.stack([filt(rng.standard_normal(len(t)),200,5200)*np.exp(-t*4.2) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));LL=len(m.d)+len(ir);wet=np.stack([np.fft.irfft(np.fft.rfft(m.w[:,c],LL)*np.fft.rfft(ir[:,c],LL),LL)[:len(m.d)] for c in(0,1)],1);bed=(m.d+wet*.9)[:N];bed=np.tanh(bed*1.3);bed/=np.abs(bed).max();v=np.zeros(N)
    for l in C["lines"]:
        x=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"vo/{l['id']}.wav","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32);x=x/np.sqrt((x**2).mean())*.13;i=int(l["s"]*SR);n=min(len(x),N-i);v[i:i+n]+=x[:n]
    e=np.convolve(np.abs(v),np.ones(4800)/4800,"same");duck=1-.5*np.clip(e*12,0,1);y=bed*duck[:,None]*.6+np.tanh(v*1.2)[:,None]*.85;y*=np.clip((N-np.arange(N))/SR*5,0,1)[:,None];y=np.tanh(y)*.93
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","loudnorm=I=-14:TP=-1.5","-ar","48000",out],stdin=subprocess.PIPE);p.communicate(y.astype(np.float32).tobytes());print("sound ok",round(N/SR,2),"s")
