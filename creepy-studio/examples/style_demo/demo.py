import sys, subprocess; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
from woods import *
from anim import render_frame, Ctx, FPS
class M: RED = ["SOMETHING"]; DEFS = ""; LOOK = "night"
HIKER = dict(top="#3a5a8a", hair="#3a2618", style="short", legs="#2e2e38", shoes="#5a4a3a")
def hiker(t, **k):
    d = dict(HIKER); d.update(k); return person(t, **d)

def s1(t, T, c):   # wide establishing: walking with torch, foreground framing
    x = 600 + t * 70
    o = forest(t, "night", 0.5, 2, path=True, leaves=False, fg=True)
    o += g(hiker(t, walk=t * 0.9, la=(8, 10), ra=(70, -30), look=(1, 0.3), face="worried"), x, 900, 0.55)
    o += torch_beam(x + 62, 900 - 330, 18, 700, 16, 0.18)
    return o
def s1L(t, T, c):
    x = 600 + t * 70
    return [(x + 460, 980, 260, "#ffe6b0", 1.3), (1500, 170, 300, "#9fb4ff", 0.5), (x + 60, 720, 160, "#ffe6b0", 0.4)]

def s2(t, T, c):   # medium close-up reaction, under-lit by the torch
    o = forest(t, "night", 0.3, 5, path=False, leaves=False)
    o += g(hiker(t, face="scared", look=(0.9, -0.2), la=(10, 20), ra=(40, 90), mouth=0.2 + 0.2 * abs(osc(t, 2.5))), 900, 1700, 2.2, rot=osc(t, 0.6, 1.2))
    return o
def s2L(t, T, c): return [(980, 620, 330, "#ffdca0", 1.5), (900, 1150, 300, "#ffdca0", 0.9)]

def s3(t, T, c):   # over-the-shoulder: eyes between the trees
    o = forest(t, "night", 0.6, 9, path=False, leaves=False)
    ey = 0.5 + 0.5 * seg(t, 0.6, 1.4)
    o += E(1330, 560, 10, 5, "#ffe9a0", 0, f'opacity="{ey:.2f}" stroke="none"') + E(1366, 560, 10, 5, "#ffe9a0", 0, f'opacity="{ey:.2f}" stroke="none"')
    o += g(hiker(t, back=True, la=(10, 10), ra=(10, 10), tilt=osc(t, 0.4, 2)), 470, 1500, 2.0)
    return o
def s3L(t, T, c): return [(1348, 560, 120, "#ffcf6a", 0.9 * (0.5 + 0.5 * seg(t, 0.6, 1.4))), (600, 700, 260, "#7f95d0", 0.35)]

def s4(t, T, c):   # reveal in the torch beam
    o = forest(t, "night", 0.4, 11, path=False, leaves=False)
    o += shadow_man(t, 1180, 960, 1.0, 1.0, osc(t, 0.5, 3))
    o += torch_beam(200, 1100, -28, 1400, 13, 0.16)
    return o
def s4L(t, T, c): return [(1150, 520, 330, "#fff0c8", 1.6), (700, 850, 240, "#fff0c8", 0.6)]

SHOTS = [dict(draw=s1, lights=s1L, cam=(1.0, 960, 540, 1.08, 1000, 560), dur=4.0),
         dict(draw=s2, lights=s2L, cam=(1.0, 960, 540, 1.12, 960, 500), dur=3.5),
         dict(draw=s3, lights=s3L, cam=(1.0, 960, 540, 1.15, 1100, 520), dur=3.5),
         dict(draw=s4, lights=s4L, cam=(1.25, 1150, 500, 1.4, 1150, 470), dur=3.0, flash=True, look="dread")]
caps = [[0, 3.9, "I only had the torch."], [4.0, 7.4, "Something moved."], [7.5, 10.9, "Two lights. Not moving."], [11.0, 14.0, "It was SOMETHING tall."]]
out = sys.argv[1]
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-framerate", "24", "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
tg = 0; f = 0
for sh in SHOTS:
    n = int(sh["dur"] * FPS)
    for i in range(n):
        t = i / FPS; c = Ctx(); c.tg = tg; c.amp = 0; c.talk = 0; c.speaking = False; c.line = 0
        ff.stdin.write(render_frame(M, sh, t, sh["dur"], c, caps, tg, f).tobytes()); tg += 1 / FPS; f += 1
ff.stdin.close(); ff.wait()
