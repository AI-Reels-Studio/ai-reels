# mix.py module name -> _{name}_final.mp4 (video copied, audio = voice + bed + sfx)
import sys, json, subprocess, importlib, soundfile as sf
sys.path.insert(0, '.')
from sfx import KIT
modname, name = sys.argv[1], sys.argv[2]
mod = importlib.import_module(modname)
times = json.load(open(f"{name}_times.json"))
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"_{name}_video.mp4"],capture_output=True,text=True).stdout)
cmd = ["ffmpeg","-v","error","-y","-i",f"_{name}_video.mp4","-i",f"{name}_voice.wav"]
af = ["[1:a]aresample=44100,volume=1.0[vo]"]; mix=["[vo]"]; k=2
bed, bv = getattr(mod, "BED", ("room", 0.12))
if bed:
    cmd += ["-stream_loop","-1","-i",f"{KIT}/{bed}.wav"]
    af.append(f"[{k}:a]volume={bv},atrim=0:{dur:.2f},afade=t=in:d=1.5,afade=t=out:st={dur-1.5:.2f}:d=1.5[bed]"); mix.append("[bed]"); k+=1
for s in getattr(mod, "SFX", []):
    line, snd, vol = s[0], s[1], s[2]; off = s[3] if len(s) > 3 else 0; d = s[4] if len(s) > 4 else None
    at = max(0, times[line][0] + off); ms = int(at*1000)
    cmd += ["-i", f"{KIT}/{snd}.wav"]
    tr = f",atrim=0:{d},afade=t=out:st={max(0,d-0.6)}:d=0.6" if d else ""
    af.append(f"[{k}:a]aresample=44100{tr},volume={vol},adelay={ms}|{ms}[s{k}]"); mix.append(f"[s{k}]"); k+=1
af.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{dur:.3f},alimiter=limit=0.9:level=0[a]")
cmd += ["-filter_complex",";".join(af),"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-ar","44100","-ac","1",f"_{name}_final.mp4"]
subprocess.run(cmd, check=True); print("mixed", name, round(dur,1))
