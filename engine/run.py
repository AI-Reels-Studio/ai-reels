import sys, time; sys.path.insert(0, '.')
import importlib, anim
mod = importlib.import_module(sys.argv[1]); t = time.time()
anim.render_story(mod, sys.argv[2], workers=int(sys.argv[3]) if len(sys.argv) > 3 else 2)
print("rendered", sys.argv[2], round(time.time() - t), "s")
