import os
# voice2.py name voice -> name_voice.wav + name_times.json [[start,end],...] (seconds, speech only)
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models")
k = Kokoro(os.path.join(MD, "kokoro-v1.0.onnx"), os.path.join(MD, "voices-v1.0.bin"))
name, voice = sys.argv[1], sys.argv[2]
L = json.load(open(f"{name}_lines.json")); parts=[]; times=[]; pos=0; sr=24000
lead = np.zeros(int(sr*0.25), dtype=np.float32); parts.append(lead); pos += len(lead)
for item in L:
    t, p = item[0], item[1]; sp = (item[2] if len(item) > 2 else 1.0) * 0.9
    s, sr = k.create(t, voice=voice, speed=sp, lang="en-us" if voice[0]=="a" else "en-gb")
    s = s.astype(np.float32)
    # trim silence edges
    nz = np.where(np.abs(s) > 0.01)[0]
    if len(nz): s = s[max(0, nz[0]-480): nz[-1]+960]
    times.append([pos/sr, (pos+len(s))/sr]); parts.append(s); pos += len(s)
    z = np.zeros(int(sr*p*1.15), dtype=np.float32); parts.append(z); pos += len(z)
a = np.concatenate(parts); a = a/np.abs(a).max()*0.9
sf.write(f"{name}_voice.wav", a, sr); json.dump(times, open(f"{name}_times.json","w"))
print(name, round(pos/sr,1))
