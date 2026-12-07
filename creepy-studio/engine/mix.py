# mix.py module name -> _{name}_final.mp4 (video copied; audio = processed voice + original score (ducked under the
# voice) + ambience bed + sound effects). Story modules may set:
#   BED = ("wind", 0.2)          ambience loop from the kit (or None)
#   SFX = [(line, sound, vol[, offset[, dur]]), ...]
#   MUSIC = True | False          original procedural score (default True); MUSIC_LEVEL = 0.28 (default)
#   SCARES = [line, ...]          optional; lines where the score builds tension then drops out (default: lines of 'bass' SFX)
import sys, os, json, subprocess, importlib, zlib, soundfile as sf
sys.path.insert(0, '.')
from sfx import KIT
import music
modname, name = sys.argv[1], sys.argv[2]
mod = importlib.import_module(modname)
times = json.load(open(f"{name}_times.json"))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"_{name}_video.mp4"], capture_output=True, text=True).stdout)

# voice: warm and close (slight low boost, gentle compression, a touch of room)
VOICE_FX = "aresample=44100,highpass=f=70,equalizer=f=110:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=0.12:ratio=3:attack=10:release=180:makeup=2,aecho=0.9:0.95:45|90:0.10|0.06,volume=1.15"
cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"_{name}_video.mp4", "-i", f"{name}_voice.wav"]
af = [f"[1:a]{VOICE_FX},asplit=2[vo][vkey]"]; mix = ["[vo]"]; k = 2

if getattr(mod, "MUSIC", True):
    scare_lines = getattr(mod, "SCARES", None)
    if scare_lines is None:
        scare_lines = sorted({s[0] for s in getattr(mod, "SFX", []) if s[1] == "bass" and s[0] > 0})
    scare_t = [times[l][0] + (next((s[3] for s in getattr(mod, "SFX", []) if s[0] == l and s[1] == "bass" and len(s) > 3), 0)) for l in scare_lines if l < len(times)]
    music.make_score(dur, scare_t, f"_{name}_music.wav", seed=zlib.crc32(name.encode()) % 997)
    cmd += ["-i", f"_{name}_music.wav"]
    lvl = getattr(mod, "MUSIC_LEVEL", 0.28)
    af.append(f"[{k}:a]aresample=44100,volume={lvl}[mus];[mus][vkey]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=500:makeup=1[musd]")
    mix.append("[musd]"); k += 1
else:
    af.append("[vkey]anullsink")

bed, bv = getattr(mod, "BED", ("room", 0.12))
if bed:
    cmd += ["-stream_loop", "-1", "-i", f"{KIT}/{bed}.wav"]
    af.append(f"[{k}:a]volume={bv},atrim=0:{dur:.2f},afade=t=in:d=1.5,afade=t=out:st={dur-1.5:.2f}:d=1.5[bed]"); mix.append("[bed]"); k += 1
for s in getattr(mod, "SFX", []):
    line, snd, vol = s[0], s[1], s[2]; off = s[3] if len(s) > 3 else 0; d = s[4] if len(s) > 4 else None
    at = max(0, times[line][0] + off); ms = int(at * 1000)
    cmd += ["-i", f"{KIT}/{snd}.wav"]
    tr = f",atrim=0:{d},afade=t=out:st={max(0, d - 0.6)}:d=0.6" if d else ""
    af.append(f"[{k}:a]aresample=44100{tr},volume={vol},adelay={ms}|{ms}[s{k}]"); mix.append(f"[s{k}]"); k += 1
af.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{dur:.3f},alimiter=limit=0.9:level=0[a]")
cmd += ["-filter_complex", ";".join(af), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "1", f"_{name}_final.mp4"]
subprocess.run(cmd, check=True); print("mixed", name, round(dur, 1))
