"""tools/thumbnail.py frame.png out.jpg "LINE ONE" "RED LINE"  -> 1280x720 thumbnail, text at the bottom over a dark gradient.
Make frame.png by drawing one strong scene with anim.frame_svg + cairosvg (single focal point, high contrast)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
if not os.path.exists(F): F = os.path.expanduser("~/.fonts/Poppins-Bold.ttf")
im = Image.open(sys.argv[1]).convert("RGB").resize((1920, 1080))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.25)).enhance(1.15)
ov = Image.new("L", im.size, 0); od = ImageDraw.Draw(ov)
for y in range(700, 1080): od.line([(0, y), (1920, y)], fill=int(220 * (y - 700) / 380))
im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, ov); d = ImageDraw.Draw(im)
def put(text, y, size, col):
    while ImageFont.truetype(F, size).getlength(text) > 1760: size -= 6
    d.text((960, y), text, font=ImageFont.truetype(F, size), fill=col, anchor="mm", stroke_width=max(8, size // 13), stroke_fill="black")
put(sys.argv[3], 860, 190, "white")
if len(sys.argv) > 4: put(sys.argv[4], 995, 140, "#FF2A2A")
im.resize((1280, 720), Image.LANCZOS).save(sys.argv[2], quality=92)
