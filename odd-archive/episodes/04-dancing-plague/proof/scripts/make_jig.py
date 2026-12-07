"""own 5 s tabor-and-pipe jig for the stage scene (procedural, no samples)"""
import numpy as np, soundfile as sf, sys
SR = 44100; bpm = 150; beat = 60 / bpm
# D dorian folk tune, eighth notes (semitones from D5), -99 = rest
mel = [0, 2, 3, 5, 7, 5, 3, 2, 0, 0, 7, 7, 10, 9, 7, 5, 3, 5, 7, 5, 3, 2, 0, 2, 3, 2, 0, -2, 0, 0, 7, 7, 10, 9, 7, 5, 3, 2]
dur = len(mel) * beat / 2
out = np.zeros(int(SR * (dur + 0.5)))
for i, s in enumerate(mel):
    t0 = int(i * beat / 2 * SR); n = int(beat / 2 * SR * 0.92); t = np.arange(n) / SR
    f = 587.33 * 2 ** (s / 12) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph) + 0.03 * np.random.randn(n)
    env = np.minimum(1, t / 0.015) * np.minimum(1, (n / SR - t) / 0.03)
    out[t0:t0 + n] += 0.3 * tone * env
for b in range(int(dur / beat)):          # tabor: boom on beats, tick on offbeats
    t0 = int(b * beat * SR); n = int(0.18 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (110 - 40 * t / 0.18) * t) * np.exp(-t * 22) + 0.4 * np.random.randn(n) * np.exp(-t * 60)
    out[t0:t0 + n] += (0.55 if b % 2 == 0 else 0.35) * boom
    t1 = t0 + int(beat / 2 * SR); m = int(0.05 * SR)
    out[t1:t1 + m] += 0.18 * np.random.randn(m) * np.exp(-np.arange(m) / SR * 90)
out = out / np.abs(out).max() * 0.9
sf.write(sys.argv[1], out, SR); print("jig", round(dur, 1), "s")
