"""Part 5: twelve years of peace."""
from pigscenes import *
RED = ["made a deal", "go home", "a hundred men", "rebuked", "American Camp", "English Camp", "gardens", "nothing happened", "twelve years", "got along",
       "whisky and cigars", "races", "picnics", "Civil War", "Confederacy", "Gettysburg", "peace", "1871", "Kaiser Wilhelm the First", "Geneva",
       "October 21st, 1872", "Haro Strait", "American", "sailed away", "chopped down", "national park", "English Camp", "Five warships", "one life", "The pig"]
S = lambda **k: k
NT = lambda b, a, sub, t: (b[0], b[1] + nametag(a, sub, 160, 120, clamp((t - 0.3) / 0.5)))
ST = lambda b, txt, t, sz=66: (b[0], b[1] + year_stamp(txt, 1500, 200, clamp((t - 0.3) / 0.8), -6).replace('font-size="140"', f'font-size="{sz}"'))
SHOTS = [
    S(line=0, draw=lambda t, T, c: deal(t, shake=seg(t, 1.5, 1.8)), cam=(1.0, 960, 540, 1.1, 960, 540)),
    S(line=1, draw=lambda t, T, c: sail_away(t), cam=(1.0, 960, 560, 1.06, 1060, 560)),
    S(line=2, draw=lambda t, T, c: hundred_card(t), cam=(1.0, 960, 540, 1.08, 960, 540)),
    S(line=2, offset=3.4, draw=lambda t, T, c: map_scene(t, haro=1, rosa=1, uk_flag_=1, us_flag_=1, labels=0.5), cam=(1.6, 980, 640, 1.8, 980, 660)),
    S(line=3, draw=lambda t, T, c: harney_sad(t), cam=(1.0, 960, 520, 1.06, 1100, 520)),
    S(line=4, draw=lambda t, T, c: american_camp(t), cam=(1.0, 960, 560, 1.1, 1100, 560)),
    S(line=5, draw=lambda t, T, c: ST(sail_away(t, marines=True) if False else landing_marines(t), "MARCH 21, 1860", t, 60), cam=(1.0, 960, 560, 1.06, 960, 580)),
    S(line=5, offset=3.6, draw=lambda t, T, c: english_camp(t), cam=(1.0, 960, 540, 1.1, 960, 540)),
    S(line=6, draw=lambda t, T, c: gardener(t), cam=(1.05, 860, 620, 1.15, 860, 620)),
    S(line=7, draw=lambda t, T, c: english_camp(t, drill=False), cam=(1.0, 960, 540, 0.98, 960, 540)),
    S(line=8, draw=lambda t, T, c: years(t), cam=(1.0, 960, 500, 1.05, 960, 500)),
    S(line=9, draw=lambda t, T, c: handshake(t), cam=(1.05, 960, 540, 1.12, 960, 520)),
    S(line=10, draw=lambda t, T, c: toast(t), cam=(1.0, 960, 520, 1.1, 960, 520)),
    S(line=11, draw=lambda t, T, c: race(t), cam=(1.0, 960, 560, 1.06, 1060, 580)),
    S(line=11, offset=2.6, draw=lambda t, T, c: picnic(t), cam=(1.05, 960, 620, 1.12, 960, 640)),
    S(line=12, draw=lambda t, T, c: civil_war(t), cam=(1.0, 960, 560, 1.08, 960, 600), look=DUSK),
    S(line=13, draw=lambda t, T, c: pickett_leaves(t), cam=(1.0, 960, 560, 1.1, 1060, 600), look=DUSK),
    S(line=14, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("GETTYSBURG", "July 3, 1863", 160, 120, clamp((t - 0.5) / 0.5))))(gettysburg(t)), cam=(1.0, 960, 560, 1.12, 960, 600), look=DUSK),
    S(line=15, draw=lambda t, T, c: fishing(t), cam=(1.0, 760, 560, 1.08, 800, 580), look=DUSK),
    S(line=16, draw=lambda t, T, c: ST(treaty(t, sign=1, title="TREATY · 1871"), "1871", t, 120), cam=(1.0, 960, 560, 1.1, 960, 600)),
    S(line=16, offset=3.2, draw=lambda t, T, c: map_scene(t, haro=1, rosa=1, quest=clamp(t / 0.6), labels=0.5), cam=(1.5, 980, 640, 1.7, 980, 650)),
    S(line=17, draw=lambda t, T, c: NT(portrait(t, KAISER, bg_geneva, face="neutral", look=(0.2, 0)), "KAISER WILHELM I", "German Emperor", t), cam=(1.0, 960, 520, 1.1, 960, 500)),
    S(line=18, draw=lambda t, T, c: geneva(t), cam=(1.0, 960, 540, 1.08, 960, 540)),
    S(line=19, draw=lambda t, T, c: award_stamp(t), cam=(1.05, 960, 520, 1.15, 1060, 600), shake=0),
    S(line=20, draw=lambda t, T, c: map_scene(t, haro=1, rosa=1 - clamp(t / 1.2), labels=0.5), cam=(1.5, 900, 660, 1.65, 880, 660)),
    S(line=21, draw=lambda t, T, c: map_scene(t, haro=1, owner="us" if t > 0.4 else None, us_flag_=clamp((t - 0.4) / 0.5), labels=0.5), cam=(1.7, 980, 660, 1.9, 990, 660)),
    S(line=22, draw=lambda t, T, c: sail_away(t, marines=True), cam=(1.0, 960, 560, 1.08, 1060, 580)),
    S(line=23, draw=lambda t, T, c: stump(t), cam=(1.0, 900, 560, 1.06, 960, 580)),
    S(line=23, offset=3.6, draw=lambda t, T, c: stump(t, close=True), cam=(1.0, 1100, 560, 1.08, 1150, 600)),
    S(line=24, draw=lambda t, T, c: tourists(t), cam=(1.0, 960, 560, 1.08, 1000, 580)),
    S(line=25, draw=lambda t, T, c: english_camp(t, garden=True, drill=False), cam=(1.1, 900, 660, 1.2, 900, 680)),
    S(line=25, offset=3.0, draw=lambda t, T, c: tourists(t, hill=True), cam=(1.0, 960, 560, 1.08, 1000, 560)),
    S(line=26, draw=lambda t, T, c: wide_island(t, ships=5, camp=1, fort=1, mode="dusk", ship_x0=1050), cam=(1.0, 960, 560, 1.1, 1000, 580), look=DUSK),
    S(line=27, draw=lambda t, T, c: grave(t), cam=(1.0, 960, 580, 1.12, 960, 640), look=DUSK),
    S(line=28, draw=lambda t, T, c: grave(t, close=True), cam=(1.1, 960, 600, 1.3, 960, 600), look=DUSK),
]
BED = ("wind", 0.06)
MUSIC_LEVEL = 0.22
SFX = [(0, "tap", 0.3, 1.6), (6, "bubbles", 0.2, 1.0, 2), (8, "spin", 0.3, 0), (10, "ding", 0.4, 0.6), (12, "bass", 0.3, 0), (19, "knock", 0.8, 0.75),
       (21, "chime", 0.3, 0.4), (23, "creak", 0.3, 3.8), (28, "chime", 0.3, 0.3)]
SCARES = []
