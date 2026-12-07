"""Part 0: cold open."""
from pigscenes import *
RED = ["went to war", "Hundreds", "Five warships", "a pig", "Pig War"]
HOOK = {"text": "WAR OVER A PIG?", "red": ["PIG"], "seconds": 2.8}
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: (sky("day", 1, t) + sea(700, t), flag("us", 260, 220, 640, 384, t, 900) + flag("uk", 1100, 240, 620, 372, t, 900, 3)), cam=(1.15, 960, 520, 1.0, 960, 540)),
    S(line=0, offset=2.9, draw=lambda t, T, c: wide_island(t, ships=5, camp=1, fort=1, ports=1), cam=(1.0, 960, 560, 1.12, 1100, 600)),
    S(line=1, draw=lambda t, T, c: redoubt(t, ships=4), cam=(1.0, 960, 560, 1.1, 960, 600)),
    S(line=2, draw=lambda t, T, c: gunport_close(t, out=clamp(t / 1.8)), cam=(1.0, 960, 500, 1.15, 960, 480), shake=5),
    S(line=3, draw=lambda t, T, c: (bg_homestead(t), potato_rows(860, t, 200, 1720, 3) + g(pig(t, root=0.5 + 0.5 * math.sin(t * 3), chew=1), 900, 1010, 1.25) + potato(1240, 960, 1.2)), cam=(1.0, 960, 600, 1.2, 1060, 700)),
    S(line=4, draw=lambda t, T, c: title_card(t), cam=(1.08, 960, 520, 1.0, 960, 540)),
]
BED = ("wind", 0.08)
MUSIC_LEVEL = 0.22
SFX = [(0, "whoosh", 0.4, 0), (2, "creak", 0.5, 0.2), (2, "knock", 0.5, 1.2), (3, "bass", 0.6, 0.6), (4, "whoosh", 0.5, -0.2)]
SCARES = []
