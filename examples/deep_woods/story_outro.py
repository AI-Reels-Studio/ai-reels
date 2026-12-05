from woods import *
import story_b
RED = ["comments"]
SHOTS = [dict(line=0, draw=lambda t, T, c: story_b.stand_wide(t, "night", 0.6, deer_x=1350, deer_stand=1, deer_tilt=15 * math.sin(t * 0.7), people=False, glow_=True), cam=(1.0, 960, 540, 1.6, 1330, 420))]
BED = ("wind", 0.25)
SFX = [(0, "bass", 0.6, 2.0)]
