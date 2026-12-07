"""tools/thumbnail_short.py frame.png out.jpg "WHITE WORDS" "RED WORDS" [text_center_y]
-> 1080x1920 Shorts thumbnail (JPEG, well under YouTube's 2 MB limit). Text sits over a dark band centred on
text_center_y (default 1300, just below where close-up faces sit). Make frame.png with ANIM_PORTRAIT=1 and
anim.render_frame (no captions). If you must use a frame grabbed from the finished video, keep text_center_y
around 1250-1300 so the band hides the burned-in caption."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F = next(p for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
                     os.path.expanduser("~/.fonts/Poppins-Bold.ttf"), "/tmp/Poppins-Bold.ttf"] if os.path.exists(p))
im = Image.open(sys.argv[1]).convert("RGB").resize((1080, 1920))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.2)).enhance(1.15)
cy = int(sys.argv[5]) if len(sys.argv) > 5 else 1300
ov = Image.new("L", im.size, 0); od = ImageDraw.Draw(ov)
for y in range(1920):
    dist = abs(y - cy)
    a = 252 if dist < 230 else max(0, int(252 * (1 - (dist - 230) / 220)))
    od.line([(0, y), (1080, y)], fill=a)
im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, ov); d = ImageDraw.Draw(im)
def put(text, y, size, col):
    while ImageFont.truetype(F, size).getlength(text) > 980: size -= 4
    d.text((540, y), text, font=ImageFont.truetype(F, size), fill=col, anchor="mm",
           stroke_width=max(6, size // 13), stroke_fill="black")
put(sys.argv[3], cy - 90, 150, "white")
if len(sys.argv) > 4: put(sys.argv[4], cy + 90, 170, "#FF2A2A")
im.save(sys.argv[2], quality=90)
assert os.path.getsize(sys.argv[2]) < 2_000_000, "thumbnail over 2 MB"
