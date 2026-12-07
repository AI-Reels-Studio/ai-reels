import sys
from PIL import Image, ImageDraw, ImageFont
im = Image.open(sys.argv[1]).convert("RGB"); d = ImageDraw.Draw(im)
f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 170)
y = 1180
for words in (("DANCE", "#ff2a2a"),), (("IT OUT", "#ffffff"),):
    for w, col in words:
        tw = d.textlength(w, font=f); x = (im.width - tw) / 2
        d.text((x, y), w, font=f, fill=col, stroke_width=14, stroke_fill="#000")
    y += 200
im.save(sys.argv[2], quality=92)
