"""Part 4: five warships."""
from pigscenes import *
RED = ["Harney sent help", "Silas Casey", "earthen fort", "Eight heavy naval guns", "four hundred and sixty-one", "fourteen cannons", "five British warships",
       "one hundred and sixty-seven guns", "two thousand men", "eye to eye", "a pig", "One shot", "watched", "He chose to wait", "Robert Baynes", "refused to attack",
       "squabble about a pig", "nobody knew", "September", "shocked", "Winfield Scott", "October"]
S = lambda **k: k
NT = lambda b, a, sub, t: (b[0], b[1] + nametag(a, sub, 160, 120, clamp((t - 0.3) / 0.5)))
SHOTS = [
    S(line=0, draw=lambda t, T, c: march(t + 7), cam=(1.1, 960, 580, 1.15, 1000, 580)),
    S(line=1, draw=lambda t, T, c: (lambda b: (b[0], b[1] + year_stamp("AUGUST 10, 1859", 1500, 200, clamp((t - 0.4) / 1.0), -6).replace('font-size="140"', 'font-size="60"')))(landing(t + 1, clamp(t / 3))), cam=(1.0, 960, 560, 1.06, 1000, 580)),
    S(line=1, offset=3.4, draw=lambda t, T, c: NT(portrait(t, CASEY, bg_island_hill, face="neutral", look=(0.3, 0)), "LT. COL. SILAS CASEY", "9th U.S. Infantry", t), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=2, draw=lambda t, T, c: haul(t), cam=(1.0, 1000, 560, 1.08, 1100, 520)),
    S(line=2, offset=2.6, draw=lambda t, T, c: redoubt(t, ships=0, guns=0, dig=True), cam=(1.0, 960, 600, 1.08, 960, 620)),
    S(line=3, draw=lambda t, T, c: redoubt(t, ships=2, men=0, guns=clamp(t / 4.5) * 5), cam=(1.0, 960, 600, 1.1, 960, 640)),
    S(line=4, draw=lambda t, T, c: tally(t, [(461, "SOLDIERS", "man"), (14, "CANNONS", "gun")], "us"), cam=(1.05, 960, 540, 1.12, 960, 540)),
    S(line=4, offset=3.9, draw=lambda t, T, c: redoubt(t, ships=0, men=3, guns=4), cam=(1.0, 960, 600, 1.1, 960, 640)),
    S(line=5, draw=lambda t, T, c: redoubt(t, ships=5, men=0, guns=0), cam=(1.3, 1300, 520, 1.15, 1250, 560)),
    S(line=6, draw=lambda t, T, c: tally(t, [(5, "WARSHIPS", "ship"), (167, "GUNS", "gun"), (2000, "MEN", "man")], "uk"), cam=(1.05, 960, 560, 1.12, 960, 560)),
    S(line=6, offset=3.0, draw=lambda t, T, c: gunport_close(t, out=clamp(t / 1.4)), cam=(1.0, 960, 500, 1.1, 960, 480)),
    S(line=7, draw=lambda t, T, c: eye_split(t), cam=(1.0, 960, 540, 1.06, 960, 540)),
    S(line=8, draw=lambda t, T, c: pig_portrait(t), cam=(1.0, 960, 520, 1.15, 960, 500)),
    S(line=9, draw=lambda t, T, c: nervous(t), cam=(1.0, 900, 560, 1.15, 800, 520)),
    S(line=10, draw=lambda t, T, c: redoubt(t, ships=5, men=0, guns=2, scope=True), cam=(1.0, 960, 560, 1.1, 1000, 540)),
    S(line=11, draw=lambda t, T, c: sailor_watch(t), cam=(1.0, 960, 560, 1.1, 900, 540)),
    S(line=12, draw=lambda t, T, c: marines_ready(t + 2), cam=(1.0, 960, 560, 1.1, 960, 600)),
    S(line=13, draw=lambda t, T, c: deck(t, HORNBY, face="neutral", look=(-0.3, 0.2)), cam=(1.2, 960, 480, 1.3, 960, 470)),
    S(line=14, draw=lambda t, T, c: ganges(t), cam=(1.0, 960, 560, 1.06, 960, 580)),
    S(line=14, offset=2.3, draw=lambda t, T, c: NT(deck(t, BAYNES, ships=0), "REAR ADM. ROBERT BAYNES", "Royal Navy, Pacific", t), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=15, draw=lambda t, T, c: deck(t, BAYNES, scope=1 - seg(t, 1.8, 2.4), face="neutral" if t < 2 else "angry", ships=1, look=(0.8, -0.2) if t < 2 else (0, 0), mode="day"), cam=(1.1, 960, 520, 1.2, 960, 500)),
    S(line=16, draw=lambda t, T, c: deck(t, BAYNES, face="neutral", mouth=0.4 * c.talk, gesture=0.6 + 0.2 * math.sin(t * 2), look=(0, 0), ships=0), cam=(1.2, 960, 470, 1.35, 960, 440)),
    S(line=16, offset=2.5, draw=lambda t, T, c: quote_card(t, ["I will not involve", "two great nations in a war", "over a squabble about a pig."], "Rear Admiral Robert Baynes, 1859"), cam=(1.0, 960, 540, 1.08, 960, 540)),
    S(line=17, draw=lambda t, T, c: buchanan(t, "calm"), cam=(1.0, 960, 520, 1.08, 960, 520)),
    S(line=18, draw=lambda t, T, c: calendar(t), cam=(1.0, 960, 500, 1.06, 960, 500)),
    S(line=18, offset=3.8, draw=lambda t, T, c: NT(buchanan(t, "read"), "PRESIDENT JAMES BUCHANAN", "", t), cam=(1.0, 960, 520, 1.1, 960, 520)),
    S(line=19, draw=lambda t, T, c: buchanan(t, "shock"), cam=(1.15, 960, 480, 1.25, 960, 460), shake=6),
    S(line=20, draw=lambda t, T, c: NT(scott_portrait(t), "GEN. WINFIELD SCOTT", "U.S. Army", t), cam=(1.0, 960, 520, 1.1, 960, 500)),
    S(line=20, offset=3.2, draw=lambda t, T, c: steamer(t), cam=(1.0, 960, 560, 1.06, 1060, 580)),
    S(line=21, draw=lambda t, T, c: (lambda b: (b[0], b[1] + year_stamp("OCTOBER 1859", 1500, 200, clamp((t - 0.2) / 0.8), -6).replace('font-size="140"', 'font-size="66"')))(scott_arrives(t)), cam=(1.0, 960, 560, 1.08, 1000, 560)),
]
BED = ("wind", 0.07)
MUSIC_LEVEL = 0.24
SFX = [(2, "scrape", 0.4, 0.4), (3, "knock", 0.5, 0.6), (3, "knock", 0.5, 1.6), (3, "knock", 0.5, 2.6), (4, "coins", 0.3, 0.3), (6, "creak", 0.5, 3.1),
       (7, "heartbeat", 0.6, 0), (9, "heartbeat", 0.5, 0), (14, "whoosh", 0.3, 0), (19, "crash", 0.4, 0.1), (21, "ding", 0.3, 0.2)]
SCARES = [7]
