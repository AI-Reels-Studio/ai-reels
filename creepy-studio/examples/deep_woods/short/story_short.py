import sys, os; sys.path.insert(0, os.environ.get("STUDIO_ENGINE", "engine"))
from woods import *
import story_b as B
RED = ["stood up", "Don't look at it", "Something was climbing", "breathing", "claw marks", "one foot below", "three a.m.", "into the camera"]
HOOK = {"text": "DON'T LOOK AT IT", "red": ["LOOK"], "seconds": 2.6}
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: B.stand_wide(t, deer_x=1350, deer_stand=seg(t, 0.6, 3.5), deer_tilt=14 * seg(t, 3.5, 4.5), kface="scared", dface="scared"), cam=(1.0, 1330, 540, 1.1, 1330, 520)),
    S(line=1, draw=lambda t, T, c: B.stand_wide(t, deer_x=1350, deer_stand=1, dad_hand=True, dmouth=c.talk, kface="scared", dface="scared", dlook=(-1, 0)), cam=(1.4, 620, 380, 1.5, 620, 360)),
    S(line=2, draw=lambda t, T, c: B.boots(t, c), cam=(1.0, 960, 540, 1.1, 960, 600)),
    S(line=3, draw=lambda t, T, c: B.stand_wide(t, scratches=seg(t, 0, T) * 0.6, climber=seg(t, 0, T) * 0.4, kface="scared", dface="scared", klook=(0, 1), dlook=(0, 1)), cam=(1.0, 620, 700, 1.15, 620, 720)),
    S(line=4, draw=lambda t, T, c: B.stand_wide(t, scratches=0.6 + seg(t, 0, T) * 0.2, climber=0.4 + seg(t, 0, T) * 0.3, kface="scared", dface="scared", klook=(0, 1), dlook=(0, 1)), cam=(1.1, 640, 640, 1.25, 640, 620), flash=True),
    S(line=5, draw=lambda t, T, c: B.stand_wide(t, scratches=0.85, climber=0.7 + seg(t, 0, T) * 0.3, kface="sleep", dface="sleep"), cam=(1.3, 620, 520, 1.5, 620, 500)),
    S(line=6, draw=lambda t, T, c: B.close_face(t, "kid", "sleep", (0, 0), 0, "dawn", tilt=-6), cam=(1.0, 960, 500, 1.1, 960, 470)),
    S(line=7, draw=lambda t, T, c: B.stand_wide(t, "day", 0.0, scratches=0.95, people=False), cam=(1.0, 600, 700, 1.3, 590, 560)),
    S(line=8, draw=lambda t, T, c: B.kitchen(t, c, "dad"), cam=(1.0, 1040, 540, 1.1, 1040, 520)),
    S(line=9, draw=lambda t, T, c: B.trail_cam_screen(t, c), cam=(1.0, 900, 480, 1.1, 900, 500)),
    S(line=10, draw=lambda t, T, c: B.trail_cam_screen(t, c, stamp="11/15  03:00 AM"), cam=(1.0, 1200, 600, 1.1, 1300, 700)),
    S(line=11, draw=lambda t, T, c: B.trail_cam_screen(t, c, last=True, stamp="11/15  03:01 AM"), cam=(1.0, 960, 480, 1.4, 960, 460), flash=True),
]
BED = ("wind", 0.15)
SFX = [(0, "bass", 0.6, 0.6), (3, "scrape", 0.6, 0.2), (3, "scrape", 0.6, 1.4), (4, "scrape", 0.6, 0.3), (5, "heartbeat", 0.45, 0, 5),
       (7, "bass", 0.6), (9, "click", 0.4), (9, "click", 0.3, 0.6), (11, "static", 0.4), (11, "bass", 0.9)]
