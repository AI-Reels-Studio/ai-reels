"""Part 2: the pig."""
from pigscenes import *
RED = ["staked his claim", "free land", "potato patch", "pigs", "potatoes", "great annoyance", "June 15th", "rifle", "aim", "dead", "feel bad",
       "Charles Griffin", "ten dollars", "a hundred", "refused", "arrest", "outrageous", "American soil", "armed themselves", "protection", "much, much bigger"]
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: stake(t), cam=(1.0, 960, 560, 1.08, 1000, 560)),
    S(line=1, draw=lambda t, T, c: vista(t), cam=(1.0, 960, 560, 1.12, 1100, 520)),
    S(line=2, draw=lambda t, T, c: hoeing(t), cam=(1.0, 960, 560, 1.1, 900, 600)),
    S(line=3, draw=lambda t, T, c: pigs_roam(t), cam=(1.0, 960, 580, 1.06, 1060, 600)),
    S(line=4, draw=lambda t, T, c: pig_fence(t), cam=(1.1, 700, 680, 1.2, 860, 700)),
    S(line=5, draw=lambda t, T, c: chase(t), cam=(1.0, 960, 600, 1.05, 960, 600)),
    S(line=5, offset=2.4, draw=lambda t, T, c: annoyed(t), cam=(1.05, 960, 540, 1.18, 960, 500)),
    S(line=6, draw=lambda t, T, c: dawn_cabin(t), cam=(1.0, 960, 560, 1.12, 960, 600), look=DUSK),
    S(line=6, offset=3.2, draw=lambda t, T, c: rooting(t), cam=(1.05, 960, 680, 1.25, 1000, 720)),
    S(line=7, draw=lambda t, T, c: grab_rifle(t), cam=(1.1, 960, 520, 1.2, 960, 520)),
    S(line=8, draw=lambda t, T, c: aim(t), cam=(1.0, 900, 600, 1.2, 1100, 640)),
    S(line=9, draw=lambda t, T, c: aim(t, fire=clamp(1 - t / 0.35)) if t < 0.35 else bang(t - 0.35), cam=(1.15, 1100, 640, 1.0, 960, 560), flash=True, shake=10),
    S(line=10, draw=lambda t, T, c: regret(t), cam=(1.0, 960, 560, 1.1, 960, 580)),
    S(line=11, draw=lambda t, T, c: walk_to_farm(t), cam=(1.0, 900, 560, 1.06, 1000, 580)),
    S(line=11, offset=2.6, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("CHARLES GRIFFIN", "Hudson's Bay Company farm manager", 160, 120, clamp((t - 0.3) / 0.5))))(griffin_close(t)), cam=(1.0, 1100, 540, 1.1, 1150, 520)),
    S(line=12, draw=lambda t, T, c: cutlar_offer(t, clamp(t / 0.5)), cam=(1.05, 860, 520, 1.15, 860, 500)),
    S(line=13, draw=lambda t, T, c: griffin_close(t, "$100", clamp(t / 0.5), "smile"), cam=(1.05, 1200, 520, 1.15, 1250, 500)),
    S(line=14, draw=lambda t, T, c: refuse(t), cam=(1.1, 960, 520, 1.2, 960, 500)),
    S(line=15, draw=lambda t, T, c: warrant(t), cam=(1.0, 900, 520, 1.1, 900, 520)),
    S(line=16, draw=lambda t, T, c: outraged(t), cam=(1.0, 960, 560, 1.08, 960, 540)),
    S(line=17, draw=lambda t, T, c: court(t), cam=(1.0, 960, 520, 1.12, 960, 480)),
    S(line=17, offset=2.8, draw=lambda t, T, c: defiant(t), cam=(1.05, 1000, 520, 1.15, 1000, 500)),
    S(line=18, draw=lambda t, T, c: armed(t), cam=(1.0, 960, 560, 1.08, 960, 560)),
    S(line=18, offset=2.6, draw=lambda t, T, c: quill_letter(t, ("To the U.S. Army,", "~", "We ask for", "protection."), clamp(t / 2.4)), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=19, draw=lambda t, T, c: quiet_pig(t), cam=(1.0, 960, 600, 1.1, 960, 640), look=DUSK),
    S(line=20, draw=lambda t, T, c: horizon(t), cam=(1.25, 960, 560, 1.0, 960, 540), look=DUSK),
]
BED = ("wind", 0.06)
MUSIC_LEVEL = 0.2
SFX = [(0, "knock", 0.4, 0.3), (0, "knock", 0.4, 0.9), (0, "knock", 0.4, 1.5), (5, "whoosh", 0.3, 0.2), (7, "click", 0.6, 0.6), (8, "click", 0.5, 0.4),
       (9, "bass", 0.5, 0), (9, "crash", 0.5, 0), (12, "coins", 0.5, 0.2), (13, "ding", 0.3, 0.2), (15, "tap", 0.5, 0.4), (17, "knock", 0.6, 0.3), (17, "knock", 0.6, 0.8),
       (20, "bass", 0.4, 1.0)]
SCARES = []
