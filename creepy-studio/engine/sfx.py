import subprocess, os
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit")
SR = 44100
DEF = {
 "knock": ("aevalsrc=exprs='0.9*sin(2*PI*95*t)*exp(-38*t)+0.45*(random(0)*2-1)*exp(-110*t)':d=0.3", "lowpass=f=900"),
 "bass": ("aevalsrc=exprs='0.9*sin(2*PI*46*t)*exp(-1.8*t)+0.5*sin(2*PI*34*t)*exp(-1.2*t)+0.3*(random(0)*2-1)*exp(-30*t)':d=3", "lowpass=f=400"),
 "ding": ("aevalsrc=exprs='0.5*sin(2*PI*1320*t)*exp(-2.5*t)+0.25*sin(2*PI*2640*t)*exp(-4*t)':d=2", None),
 "chime": ("aevalsrc=exprs='0.4*sin(2*PI*1050*t)*exp(-3*t)+0.4*sin(2*PI*1400*(t-0.25))*exp(-3*(t-0.25))*gte(t,0.25)':d=2", None),
 "click": ("aevalsrc=exprs='0.8*sin(2*PI*1800*t)*exp(-180*t)+0.6*(random(0)*2-1)*exp(-250*t)':d=0.12", None),
 "static": ("anoisesrc=d=0.8:c=white:a=0.35", "highpass=f=1800,afade=t=out:st=0.5:d=0.3"),
 "whoosh": ("anoisesrc=d=0.9:c=pink:a=0.6", "bandpass=f=900:w=1200,afade=t=in:d=0.35,afade=t=out:st=0.45:d=0.45"),
 "heartbeat": ("aevalsrc=exprs='0.9*sin(2*PI*52*t)*exp(-22*mod(t,0.9))+0.7*sin(2*PI*48*t)*exp(-22*mod(t-0.28,0.9))*gte(mod(t,0.9),0.28)':d=14", "lowpass=f=200"),
 "room": ("anoisesrc=d=200:c=brown:a=0.5", "lowpass=f=180"),
 "hum": ("aevalsrc=exprs='0.08*sin(2*PI*60*t)+0.05*sin(2*PI*120*t)+0.02*(random(0)*2-1)':d=200", "lowpass=f=600"),
 "wind": ("anoisesrc=d=200:c=pink:a=0.5", "bandpass=f=420:w=300,tremolo=f=0.15:d=0.7,volume=1.6"),
 "squawk": ("aevalsrc=exprs='0.5*sin(2*PI*(1600+900*sin(2*PI*11*t))*t)*exp(-5*t)':d=0.6", None),
 "ring": ("aevalsrc=exprs='0.25*(sin(2*PI*440*t)+sin(2*PI*480*t))*lt(mod(t,3),1.6)':d=4.5", None),
 "creak": ("aevalsrc=exprs='0.5*sin(2*PI*(110+50*sin(2*PI*2.5*t))*t)*(1+0.6*sin(2*PI*31*t))*exp(-1.3*t)':d=1.8", "lowpass=f=900"),
 "siren": ("aevalsrc=exprs='0.35*sin(2*PI*(700+250*sin(2*PI*0.8*t))*t)':d=6", "lowpass=f=2500,afade=t=in:d=1,afade=t=out:st=4.5:d=1.5"),
 "engine": ("anoisesrc=d=8:c=brown:a=0.8", "lowpass=f=160,tremolo=f=9:d=0.3,afade=t=in:d=0.8,afade=t=out:st=6.5:d=1.5"),
 "beep": ("aevalsrc=exprs='0.4*sin(2*PI*1250*t)*lt(mod(t,0.25),0.12)':d=0.5", None),
 "crackle": ("aevalsrc=exprs='(random(0)*2-1)*0.5*gt(random(1),0.6)':d=6", "highpass=f=1200,lowpass=f=5000"),
 "coins": ("aevalsrc=exprs='0.3*sin(2*PI*3200*t)*exp(-25*mod(t,0.2))+0.2*sin(2*PI*4100*t)*exp(-30*mod(t,0.2))':d=0.9", None),
 "whir": ("aevalsrc=exprs='0.25*sin(2*PI*170*t)*(1+0.4*sin(2*PI*38*t))':d=2.5", "lowpass=f=800,afade=t=out:st=2:d=0.5"),
 "drip": ("aevalsrc=exprs='0.5*sin(2*PI*(1100-700*mod(t,0.7)/0.7)*t)*exp(-28*mod(t,0.7))':d=5", None),
 "bubbles": ("aevalsrc=exprs='0.3*sin(2*PI*(350+900*mod(t*3.3,1))*t)*exp(-7*mod(t*3.3,1))':d=6", "lowpass=f=1800"),
 "spin": ("aevalsrc=exprs='0.22*sin(2*PI*58*t)+0.5*sin(2*PI*42*t)*exp(-7*mod(t,0.72))+0.05*(random(0)*2-1)':d=10", "lowpass=f=500"),
 "tap": ("aevalsrc=exprs='0.8*sin(2*PI*520*t)*exp(-70*mod(t,0.6667))*lt(mod(t,0.6667),0.12)':d=8", "lowpass=f=2500"),
 "crash": ("anoisesrc=d=0.7:c=pink:a=0.9", "lowpass=f=1800,afade=t=out:st=0.1:d=0.6"),
 "scrape": ("anoisesrc=d=1.2:c=pink:a=0.6", "bandpass=f=700:w=500,afade=t=in:d=0.2,afade=t=out:st=0.8:d=0.4"),
 "fire": ("aevalsrc=exprs='(random(0)*2-1)*0.6*gt(random(1),0.93)+0.05*(random(2)*2-1)':d=10", "lowpass=f=4000,highpass=f=300"),
}
def make():
    os.makedirs(KIT, exist_ok=True)
    for n, (src, flt) in DEF.items():
        out = f"{KIT}/{n}.wav"
        if os.path.exists(out): continue
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", src + (f":s={SR}" if src.startswith("aeval") else "")]
        if flt: cmd += ["-af", flt]
        subprocess.run(cmd + ["-ac", "1", "-ar", str(SR), out], check=True)
if __name__ == "__main__":
    make(); print(len(os.listdir(KIT)), "sounds")
