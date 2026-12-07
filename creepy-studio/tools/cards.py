"""tools/cards.py titles.json -> card1.mp4..cardN.mp4 (3.5 s chapter cards, 24 fps, mono aac, matches story parts)
titles.json: [{"title": "THE TRAIL MARKERS", "bg_video": "_a_final.mp4", "at": 5.0}, ...]"""
import sys, json, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine", "kit")
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
if not os.path.exists(F): F = os.path.expanduser("~/.fonts/Poppins-Bold.ttf")
for i, c in enumerate(json.load(open(sys.argv[1])), 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(c.get("at", 5)), "-i", c["bg_video"], "-frames:v", "1", f"_cardbg{i}.png"], check=True)
    im = Image.open(f"_cardbg{i}.png").convert("RGB").filter(ImageFilter.GaussianBlur(12))
    im = ImageEnhance.Brightness(im).enhance(0.35); d = ImageDraw.Draw(im)
    d.text((960, 420), f"STORY {i}", font=ImageFont.truetype(F, 70), fill="#FF2A2A", anchor="mm", stroke_width=6, stroke_fill="black")
    size = 130
    while ImageFont.truetype(F, size).getlength(c["title"]) > 1700: size -= 6
    d.text((960, 560), c["title"], font=ImageFont.truetype(F, size), fill="white", anchor="mm", stroke_width=9, stroke_fill="black")
    im.save(f"card{i}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "24", "-i", f"card{i}.png", "-i", f"{KIT}/whoosh.wav", "-i", f"{KIT}/sting.wav",
        "-filter_complex", "[0:v]scale=2880:1620,zoompan=z='1+0.04*on/84':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,fade=t=in:d=0.3,fade=t=out:st=3.2:d=0.3,format=yuv420p[v];"
        "[1:a]volume=0.5[a1];[2:a]adelay=150|150,volume=0.9[a2];[a1][a2]amix=inputs=2:normalize=0,apad,atrim=0:3.5,aresample=44100[a]",
        "-map", "[v]", "-map", "[a]", "-frames:v", "84", "-t", "3.5", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "1", f"card{i}.mp4"], check=True)
    print("card", i)
