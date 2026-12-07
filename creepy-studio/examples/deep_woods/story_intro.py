from woods import *
import story_a, story_b, story_c, story_d
RED = ["deep woods", "after you get home"]
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: story_a.trail(t, "dusk", {4: (520, 0.8)}, thick=True, path=False), cam=(2.0, 1240, 400, 2.4, 1240, 420)),
    S(line=0, offset=1.6, draw=lambda t, T, c: story_b.stand_wide(t, deer_x=1350, deer_stand=1, deer_tilt=18, kface="scared", dface="scared"), cam=(1.6, 1350, 440, 1.9, 1360, 400), flash=True),
    S(line=1, draw=lambda t, T, c: story_c.tower_ext(t, "night", lit=True, crawler=1.0), cam=(1.6, 960, 260, 1.9, 960, 240), flash=True),
    S(line=1, offset=2.6, draw=lambda t, T, c: story_d.torch_walk(t, c, T, sweep=False, pram=1, blanket=1, people=False, steam=True), cam=(1.5, 960, 720, 1.8, 960, 700), flash=True),
]
BED = ("wind", 0.2)
SFX = [(0, "bass", 0.6), (0, "drip", 0.4, 0, 1.5), (1, "bass", 0.7), (1, "knock", 0.6, 1.0)]
