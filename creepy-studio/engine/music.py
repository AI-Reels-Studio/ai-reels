"""Original procedural horror score (no samples, no copyright): dark drone + slow minor pads + sparse piano,
rising tension before each scare, a dip to silence right before it hits, and a channel 'sting' motif.

make_score(duration, scare_times, out_wav, seed=0, intensity_curve=None)
make_sting(out_wav)   # ~3.5 s three-note channel identity (used on intro, chapter cards, outro)
"""
import numpy as np, soundfile as sf

SR = 44100
A1 = 55.0


def note(semi):            # semitones above A1
    return A1 * 2 ** (semi / 12)


def env_adsr(n, a, r, sr=SR):
    e = np.ones(n, np.float32)
    na, nr = min(int(a * sr), n // 2), min(int(r * sr), n // 2)
    if na: e[:na] = np.linspace(0, 1, na, dtype=np.float32)
    if nr: e[-nr:] *= np.linspace(1, 0, nr, dtype=np.float32)
    return e


def lowpass(x, cutoff, sr=SR):
    a = np.exp(-2 * np.pi * cutoff / sr)
    y = np.empty_like(x); acc = 0.0
    # vectorised one-pole via lfilter-like recursion in chunks (simple loop is fine for <15M samples in float32)
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x).astype(np.float32)


def pad_voice(freq, n, t0, detune=0.004):
    t = (np.arange(n, dtype=np.float32) + t0) / SR
    s = np.zeros(n, np.float32)
    for d in (-detune, 0, detune):
        f = freq * (1 + d)
        for h, amp in ((1, 1.0), (2, 0.45), (3, 0.25), (4, 0.12)):
            s += amp * np.sin(2 * np.pi * f * h * t, dtype=np.float32)
    return s / 6


def piano(freq, dur=4.0):
    n = int(dur * SR); t = np.arange(n, dtype=np.float32) / SR
    s = np.zeros(n, np.float32)
    for h, amp, dec in ((1, 1.0, 1.6), (2, 0.5, 2.4), (3, 0.28, 3.5), (4, 0.15, 5.0), (5.02, 0.08, 7)):
        s += amp * np.exp(-dec * t) * np.sin(2 * np.pi * freq * h * t)
    s *= np.minimum(1, t / 0.004)
    return s * 0.5


# minor-key progression (scale degrees in semitones from root): i, VI, iv, v / i, iv, VI, VII
PROGS = [[0, 8, 5, 7], [0, 5, 8, 10], [0, 3, 8, 7]]
CHORD = {0: [0, 3, 7], 3: [3, 7, 10], 5: [5, 8, 12], 7: [7, 10, 14], 8: [8, 12, 15], 10: [10, 14, 17]}
PENTA = [0, 3, 5, 7, 10]


def make_score(duration, scare_times, out_wav, seed=0, intensity_curve=None):
    rng = np.random.default_rng(seed)
    n = int(duration * SR)
    root = int(rng.choice([0, 2, 5, 7]))           # A, B, D, E minor
    prog = PROGS[seed % len(PROGS)]
    bar = 14.0                                     # seconds per chord
    out = np.zeros(n, np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    # intensity: quiet opening, builds to the end (or custom)
    inten = (0.55 + 0.45 * np.clip(t / max(duration, 1), 0, 1)) if intensity_curve is None else intensity_curve(t)
    # 1) drone: root + fifth, very low, slow breathing
    drone = 0.55 * np.sin(2 * np.pi * note(root - 12 + 12) * t) + 0.3 * np.sin(2 * np.pi * note(root + 7) * t)
    drone += 0.15 * np.sin(2 * np.pi * note(root) * 0.5 * t)
    drone *= (0.75 + 0.25 * np.sin(2 * np.pi * t / 11.0)).astype(np.float32)
    noise = lowpass(rng.standard_normal(n).astype(np.float32), 220) * 0.6
    out += (drone * 0.35 + noise * 0.25).astype(np.float32)
    # 2) pads following the progression, cross-faded per bar
    k = 0; pos = 0
    while pos < n:
        deg = prog[k % len(prog)]; seg_n = min(int(bar * SR), n - pos)
        seg = np.zeros(seg_n, np.float32)
        for iv in CHORD[deg]:
            seg += pad_voice(note(root + 12 + iv), seg_n, pos)
        seg *= env_adsr(seg_n, 3.0, 3.5)
        out[pos:pos + seg_n] += lowpass(seg, 900) * 0.32
        pos += int(bar * SR) - int(2.5 * SR); k += 1
    # 3) sparse piano notes (minor pentatonic, upper register)
    tt = 3.0
    while tt < duration - 4:
        f = note(root + 36 + int(rng.choice(PENTA)) + 12 * int(rng.integers(0, 2)))
        p = piano(f, 4.5); a = int(tt * SR); b = min(n, a + len(p))
        out[a:b] += p[:b - a] * float(rng.uniform(0.10, 0.18))
        tt += float(rng.uniform(4.0, 8.5))
    out *= inten.astype(np.float32) if hasattr(inten, "astype") else inten
    # 4) tension before scares: rising high tremolo for 4 s, then 0.5 s of near-silence before the hit
    for s in scare_times:
        a = int(max(0, s - 4.5) * SR); b = int(max(0, s - 0.5) * SR)
        if b > a:
            m = b - a; tl = np.arange(m, dtype=np.float32) / SR
            f0 = note(root + 48); sweep = f0 * (1 + 0.5 * tl / (m / SR))
            ph = 2 * np.pi * np.cumsum(sweep) / SR
            trem = (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tl))
            out[a:b] += (np.sin(ph) * trem * np.linspace(0, 0.22, m)).astype(np.float32)
        c, d = int(max(0, s - 0.5) * SR), int(min(duration, s + 0.15) * SR)
        out[c:d] *= 0.08
    out = lowpass(out, 6000)
    out /= max(1e-6, np.abs(out).max()); out *= 0.8
    # fades
    fi, fo = int(2 * SR), int(3 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    sf.write(out_wav, out, SR)
    return out_wav


def make_sting(out_wav, seed=1):
    """three descending minor notes over a low hit: the channel's sound identity (~3.5 s)"""
    n = int(3.6 * SR); out = np.zeros(n, np.float32); t = np.arange(n, dtype=np.float32) / SR
    for i, semi in enumerate([36 + 7, 36 + 3, 36 - 1]):    # E5, C5, G#4 over A (eerie leading tone)
        p = piano(note(semi), 3.2); a = int(i * 0.42 * SR); out[a:a + len(p)] += p[:n - a] * 0.9
    hit = (np.sin(2 * np.pi * 41 * t) * np.exp(-2.2 * t) + 0.5 * np.sin(2 * np.pi * 55 * t) * np.exp(-1.6 * t)).astype(np.float32)
    out += hit * 0.7
    out = lowpass(out, 7000); out /= np.abs(out).max(); out *= 0.85
    sf.write(out_wav, out, SR)
    return out_wav


if __name__ == "__main__":
    import sys
    make_score(float(sys.argv[1]) if len(sys.argv) > 1 else 60, [20, 45], "score_test.wav")
    make_sting("sting_test.wav")
    print("ok")
