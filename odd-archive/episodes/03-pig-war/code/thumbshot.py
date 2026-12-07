from pigscenes import *
RED = []
def scene(t, T, c):
    bg = sky("day", 60, 0) + mountains(480, "#9aaec0", True, 3, 240) + sea(470, 0)
    bg += "".join(warship(1.0, 1000 + k * 250, 560 + k * 30, 0.3, flip=True, ports_open=1, guns_out=1, fire=0.6 if k % 2 else 0, seed=k) for k in range(4))
    fg = beach(700) + g(pig(1.0, look=-1.0, chew=0), 860, 790, 1.75)
    fg += flag("us", 140, 160, 300, 180, 0.5, 600) + flag("uk", 1560, 180, 300, 180, 0.7, 600, 2)
    return bg, fg
SHOTS = [dict(line=0, draw=scene, cam=(1.0, 960, 540, 1.0, 960, 540), dof=1.5)]
