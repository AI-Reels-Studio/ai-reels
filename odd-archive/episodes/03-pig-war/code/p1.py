"""Part 1: one island, two owners."""
from pigscenes import *
RED = ["1846", "forty-ninth parallel", "middle of the channel", "one problem", "two channels", "Haro Strait", "Rosario Strait", "San Juan Islands",
       "settled nothing", "sheep farm", "thirty-five", "gold", "two dozen", "American", "Lyman Cutlar"]
S = lambda **k: k
M = map_scene
SHOTS = [
    S(line=0, draw=lambda t, T, c: M(t, labels=clamp(t / 2)) + year_stamp("1846", 1520, 760, clamp((t - 2.5) / 1.5)), cam=(1.3, 960, 560, 1.0, 960, 540)),
    S(line=1, draw=lambda t, T, c: treaty(t, sign=1), cam=(1.0, 960, 560, 1.12, 960, 620)),
    S(line=1, offset=3.2, draw=lambda t, T, c: treaty(t, shake=1), cam=(1.25, 960, 560, 1.35, 960, 560)),
    S(line=2, draw=lambda t, T, c: M(t, par=clamp(t / 3.5)), cam=(1.2, 1350, 450, 1.3, 1150, 450)),
    S(line=3, draw=lambda t, T, c: M(t, par=1, chan=clamp(t / 3)), cam=(1.25, 1050, 560, 1.15, 820, 700)),
    S(line=4, draw=lambda t, T, c: M(t, par=1, chan=1, quest=clamp(t / 0.6)), cam=(1.3, 980, 640, 1.5, 980, 640)),
    S(line=5, draw=lambda t, T, c: M(t, par=1, haro=clamp(t / 1.2), rosa=clamp(t / 1.2)), cam=(1.5, 990, 650, 1.6, 990, 650)),
    S(line=6, draw=lambda t, T, c: M(t, par=1, haro=clamp(t / 2.4)), cam=(1.6, 880, 650, 1.75, 840, 660)),
    S(line=7, draw=lambda t, T, c: M(t, par=1, haro=1, rosa=clamp(t / 2)), cam=(1.6, 1100, 650, 1.75, 1150, 660)),
    S(line=8, draw=lambda t, T, c: M(t, par=1, haro=1, rosa=1, uk_flag_=clamp(t / 0.6), us_flag_=clamp((t - 1.8) / 0.6)), cam=(1.4, 980, 620, 1.55, 980, 620)),
    S(line=9, draw=lambda t, T, c: M(t, par=1, haro=1, rosa=1, islands_hi=1), cam=(1.5, 990, 660, 2.0, 980, 680)),
    S(line=10, draw=lambda t, T, c: lookout(t), cam=(1.0, 960, 560, 1.1, 1060, 600)),
    S(line=11, draw=lambda t, T, c: commission(t, "argue"), cam=(1.0, 960, 560, 1.08, 960, 560)),
    S(line=11, offset=2.2, draw=lambda t, T, c: commission(t, "argue"), cam=(1.5, 560, 520, 1.6, 620, 520)),
    S(line=12, draw=lambda t, T, c: commission(t, "sulk"), cam=(1.1, 960, 540, 1.0, 960, 540)),
    S(line=13, draw=lambda t, T, c: M(t, haro=1, rosa=1, uk_flag_=1, us_flag_=1, labels=0.6), cam=(1.4, 980, 620, 1.3, 980, 600)),
    S(line=13, offset=2.0, draw=lambda t, T, c: clock_wall(t, 3), cam=(1.0, 960, 540, 1.1, 960, 500)),
    S(line=14, draw=lambda t, T, c: (bg_farm(t), ""), cam=(1.4, 1500, 520, 1.6, 1520, 520)),
    S(line=15, draw=lambda t, T, c: sheep_field(t, 6), cam=(1.0, 960, 560, 1.1, 1100, 560)),
    S(line=15, offset=4.3, draw=lambda t, T, c: sheep_field(t, who=SETTLER_M), cam=(1.2, 1300, 600, 1.3, 1350, 600)),
    S(line=16, draw=lambda t, T, c: sheep_field(t, close=True), cam=(1.0, 960, 600, 1.08, 960, 640)),
    S(line=17, draw=lambda t, T, c: sheep_field(t, 5, glare=True), cam=(1.0, 960, 560, 1.06, 960, 560)),
    S(line=18, draw=lambda t, T, c: sheriff_sheep(t), cam=(1.0, 900, 560, 1.06, 1000, 580)),
    S(line=18, offset=3.3, draw=lambda t, T, c: sheriff_sheep(t, close=True) if True else None, cam=(1.15, 960, 560, 1.25, 1060, 560)),
    S(line=18, offset=6.0, draw=lambda t, T, c: sheriff_sheep(t, shock=True), cam=(1.1, 960, 520, 1.25, 960, 500)),
    S(line=19, draw=lambda t, T, c: gold_river(t), cam=(1.0, 960, 560, 1.1, 960, 600)),
    S(line=19, offset=2.8, draw=lambda t, T, c: gold_river(t, close=True), cam=(1.1, 960, 760, 1.25, 960, 780)),
    S(line=20, draw=lambda t, T, c: miners_walk(t), cam=(1.0, 900, 560, 1.06, 1100, 580)),
    S(line=21, draw=lambda t, T, c: settlement(t), cam=(1.0, 960, 560, 1.15, 1200, 560)),
    S(line=21, offset=3.6, draw=lambda t, T, c: settlement(t, laundry=True), cam=(1.0, 960, 560, 1.08, 1060, 560)),
    S(line=22, draw=lambda t, T, c: building(t), cam=(1.05, 900, 600, 1.15, 900, 600)),
    S(line=22, offset=1.4, draw=lambda t, T, c: building(t, plant=True), cam=(1.0, 960, 600, 1.08, 960, 640)),
    S(line=23, draw=lambda t, T, c: proud_flag(t), cam=(1.0, 960, 560, 1.12, 960, 520)),
    S(line=24, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("LYMAN CUTLAR", "American settler, 1859", 160, 120, clamp((t - 0.6) / 0.5))))(
        portrait(t, CUTLAR, bg_homestead, face="smile", look=(0.3, 0.1), ra=(lerp(12, 150, seg(t, 0.8, 1.4)), lerp(40, 150, seg(t, 0.8, 1.4))))), cam=(1.0, 960, 540, 1.1, 960, 520)),
]
BED = ("wind", 0.06)
MUSIC_LEVEL = 0.2
SFX = [(4, "ding", 0.3, 0), (5, "ding", 0.3, 0.2), (11, "knock", 0.4, 0.3), (12, "knock", 0.4, 0), (13, "tap", 0.4, 2.0), (18, "scrape", 0.3, 0.3),
       (19, "coins", 0.4, 3.0), (22, "knock", 0.5, 0.4), (22, "knock", 0.5, 0.9), (24, "chime", 0.3, 0.6)]
SCARES = []
