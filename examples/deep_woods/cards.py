import sys, io, cairosvg, subprocess
sys.path.insert(0, '.')
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from anim import frame_svg
import story_a, story_b, story_c, story_d
class C: pass
c = C(); c.talk = 0; c.line = 0; c.amp = 0; c.speaking = False
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
CARDS = [(lambda: story_a.trail(1, "dusk", {4: (520, 0.8)}, thick=True, path=False), "THE TRAIL MARKERS"),
         (lambda: story_b.stand_wide(1, deer_x=1350, deer_stand=1, deer_tilt=15), "THE DEER THAT STOOD UP"),
         (lambda: story_c.tower_ext(1, "night", lit=True), "THE FIRE TOWER"),
         (lambda: story_d.torch_walk(1, c, 1, sweep=False, pram=1, people=False), "THE CRYING IN THE WOODS")]
for i, (fn, title) in enumerate(CARDS, 1):
    svg = frame_svg(fn(), (1, 960, 540, 1, 960, 540), 0, 1, None, [])
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB").filter(ImageFilter.GaussianBlur(12))
    im = ImageEnhance.Brightness(im).enhance(0.35); d = ImageDraw.Draw(im)
    d.text((960, 420), f"STORY {i}", font=ImageFont.truetype(F, 70), fill="#FF2A2A", anchor="mm", stroke_width=6, stroke_fill="black")
    size = 130
    while ImageFont.truetype(F, size).getlength(title) > 1700: size -= 6
    d.text((960, 560), title, font=ImageFont.truetype(F, size), fill="white", anchor="mm", stroke_width=9, stroke_fill="black")
    im.save(f"card{i}.png")
    K = "kit"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "24", "-i", f"card{i}.png", "-i", f"{K}/whoosh.wav", "-i", f"{K}/bass.wav",
        "-filter_complex", "[0:v]scale=2880:1620,zoompan=z='1+0.04*on/84':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,fade=t=in:d=0.3,fade=t=out:st=3.2:d=0.3,format=yuv420p[v];"
        "[1:a]volume=0.5[a1];[2:a]adelay=250|250,volume=0.8[a2];[a1][a2]amix=inputs=2:normalize=0,apad,atrim=0:3.5,aresample=44100[a]",
        "-map", "[v]", "-map", "[a]", "-frames:v", "84", "-t", "3.5", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "1", f"card{i}.mp4"], check=True)
    print("card", i)
