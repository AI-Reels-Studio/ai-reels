"""Part 3: Captain Pickett."""
from pigscenes import *
RED = ["General William Harney", "just acted", "infantry", "George Pickett", "July 27th", "United States territory", "furious", "warships", "thirty-one guns",
       "avoid a fight", "Royal Marines", "bloodshed", "guns pointed", "gone", "refused", "fight", "against a fleet", "help"]
S = lambda **k: k
SHOTS = [
    S(line=0, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("GEN. WILLIAM HARNEY", "U.S. Army, Department of Oregon", 160, 120, clamp((t - 0.4) / 0.5))))(harney_office(t)), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=1, draw=lambda t, T, c: harney_office(t, slam=True), cam=(1.1, 960, 520, 1.2, 960, 500), shake=4),
    S(line=2, draw=lambda t, T, c: march(t), cam=(1.0, 960, 560, 1.06, 960, 580)),
    S(line=3, draw=lambda t, T, c: march(t + 3), cam=(1.3, 800, 600, 1.4, 900, 600)),
    S(line=3, offset=2.3, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("CAPT. GEORGE PICKETT", "9th U.S. Infantry", 160, 120, clamp((t - 0.2) / 0.5))))(pickett_close(t, "smile")), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=4, draw=lambda t, T, c: (lambda b: (b[0], b[1] + year_stamp("JULY 27, 1859", 1500, 200, clamp((t - 0.5) / 1.0), -6).replace('font-size="140"', 'font-size="64"')))(landing(t, clamp(t / 3.5))), cam=(1.0, 960, 560, 1.08, 1000, 600)),
    S(line=4, offset=3.6, draw=lambda t, T, c: camp_scene(t, raise_=clamp(t / 3)), cam=(1.0, 960, 540, 1.1, 1100, 500)),
    S(line=5, draw=lambda t, T, c: notice_board(t), cam=(1.1, 920, 500, 1.25, 920, 480)),
    S(line=6, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("GOV. JAMES DOUGLAS", "Colony of Vancouver Island", 160, 120, clamp((t - 0.4) / 0.5))))(douglas_office(t, clamp(t / 5))), cam=(1.0, 900, 540, 1.12, 860, 520)),
    S(line=7, draw=lambda t, T, c: douglas_office(t, point=True), cam=(1.15, 1100, 480, 1.2, 1150, 470), shake=5),
    S(line=8, draw=lambda t, T, c: frigate_hero(t), cam=(1.0, 960, 560, 1.1, 1060, 600)),
    S(line=9, draw=lambda t, T, c: (lambda b: (b[0], b[1] + nametag("CAPT. GEOFFREY HORNBY", "HMS Tribune", 160, 120, clamp((t - 0.4) / 0.5))))(deck(t, HORNBY, scope=1)), cam=(1.0, 960, 560, 1.1, 1000, 520)),
    S(line=9, offset=3.4, draw=lambda t, T, c: deck(t, HORNBY, face="worried", gesture=0.8, look=(0, 0.3)) if False else (lambda b: (b[0], b[1] + paper(480, 560, 520, 380, ("Remove the Americans.", "Avoid a fight", "if you can."), "ORDERS", 1, -3, tsize=56)))(deck(t, HORNBY, face="worried")), cam=(1.1, 960, 520, 1.2, 960, 560)),
    S(line=10, draw=lambda t, T, c: marines_ready(t), cam=(1.0, 960, 560, 1.08, 1000, 600)),
    S(line=11, draw=lambda t, T, c: officers_warn(t), cam=(1.0, 960, 540, 1.1, 960, 520)),
    S(line=12, draw=lambda t, T, c: wide_island(t, ships=3, camp=1, ports=clamp(t / 2), ship_x0=1050), cam=(1.0, 960, 560, 1.15, 1050, 600)),
    S(line=13, draw=lambda t, T, c: deck(t, HORNBY, face="angry", gesture=1, look=(-0.8, 0)), cam=(1.1, 960, 520, 1.15, 960, 520)),
    S(line=14, draw=lambda t, T, c: pickett_close(t, "angry", arms=True), cam=(1.1, 960, 520, 1.2, 960, 500)),
    S(line=15, draw=lambda t, T, c: pickett_men(t), cam=(1.0, 960, 560, 1.1, 960, 560)),
    S(line=16, draw=lambda t, T, c: wide_island(t, ships=4, camp=1, ports=1, ship_x0=1000), cam=(1.6, 560, 460, 1.0, 960, 540)),
    S(line=17, draw=lambda t, T, c: quill_letter(t, ("General Harney,", "~", "~", "Send help.", "G. E. Pickett"), clamp(t / 3)), cam=(1.0, 960, 540, 1.1, 960, 520)),
]
BED = ("wind", 0.06)
MUSIC_LEVEL = 0.22
SFX = [(1, "knock", 0.7, 0.25), (1, "knock", 0.7, 1.3), (2, "tap", 0.3, 0), (4, "whoosh", 0.3, 0.4), (5, "knock", 0.5, 0.2), (5, "knock", 0.5, 0.6),
       (7, "crash", 0.3, 0), (8, "whoosh", 0.4, 0), (12, "creak", 0.5, 0.5), (14, "bass", 0.4, 0), (16, "bass", 0.5, 0.2)]
SCARES = []
