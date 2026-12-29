"""Records every line of story.py and lays the shots around them: python3 engine/voice.py  ->  vo/*.wav and cues.json
Only lines that changed are recorded again."""
import subprocess,json,os,sys,time,shutil,hashlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.getcwd());import story
ED=[shutil.which("edge-tts")] if shutil.which("edge-tts") else [sys.executable,"-m","edge_tts"];VO=getattr(story,"VOICES",{"you":"en-US-AndrewNeural"});os.makedirs("vo",exist_ok=True)
def rec(k):
    text,*r=story.LINES[k];who=r[0] if r else "you";rate=r[1] if len(r)>1 else "+8%";h=hashlib.md5(f"{text}{VO[who]}{rate}".encode()).hexdigest();f=f"vo/{k}.wav"
    if not(os.path.exists(f) and os.path.exists(f+".id") and open(f+".id").read()==h):
        for x in(f,f+".id",f"vo/{k}.mp3"):os.path.exists(x) and os.remove(x)  # never keep the old sound of a changed line
        for n in range(8):
            try:subprocess.run([*ED,"--voice",VO[who],"--rate="+rate,"--text",text,"--write-media",f"vo/{k}.mp3"],capture_output=True,timeout=25)
            except subprocess.TimeoutExpired:pass
            subprocess.run(["ffmpeg","-v","error","-y","-i",f"vo/{k}.mp3","-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ar","48000","-ac","1",f],capture_output=True)
            if os.path.exists(f) and os.path.getsize(f)>20000:open(f+".id","w").write(h);os.remove(f"vo/{k}.mp3");break
            time.sleep(1+2*n)  # the free voice service is sometimes busy: wait a little longer each time
        else:raise RuntimeError("The voice service is busy. Finished lines are kept, so wait a minute and run this again. Missing: "+k)
    return k,(os.path.getsize(f)-78)/96000
with ThreadPoolExecutor(3) as p:dur=dict(p.map(rec,story.LINES))
t=0;shots=[];lines=[]
for name,before,ls,after in story.SHOTS:
    s=t;t+=before
    for k,gap in ls:lines.append(dict(id=k,s=round(t,3),d=round(dur[k],3),text=story.LINES[k][0]));t+=dur[k]+gap
    t=round((t+after)*24)/24;shots.append(dict(n=name,s=s,d=t-s))
json.dump(dict(shots=shots,lines=lines,total=t,frames=round(t*24)),open("cues.json","w"),indent=1)
print(f"{t:.2f} seconds, {round(t*24)} pictures, {len(shots)} shots");print("  ".join(f"{x['n']} {x['s']:.2f}+{x['d']:.2f}" for x in shots));miss=set(story.LINES)-{l["id"] for l in lines};miss and print("never used:",miss)
