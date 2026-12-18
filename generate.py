"""Draw the one-frame gag: cat caught on the keyboard, denying everything.
Composition for thumbnail legibility: glowing monitor with gibberish behind,
a huge innocent cat face in the middle, one paw planted on a big ENTER key,
and the twist on screen -- the gibberish email has already been sent.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
img = Image.new("RGB", (W, H), (38, 34, 64))
d = ImageDraw.Draw(img, "RGBA")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(p, s):
    try:
        return ImageFont.truetype(p, s)
    except Exception:
        return ImageFont.load_default()

# wall glow + floor/desk
for i in range(28):
    d.ellipse([512-560+i*8, 330-430+i*6, 512+560-i*8, 330+430-i*6],
              fill=(58, 52, 96, 10))
d.rectangle([0, 800, W, H], fill=(92, 58, 44))
d.rectangle([0, 800, W, 824], fill=(116, 76, 56))

# monitor
d.rounded_rectangle([112, 64, 912, 560], 28, fill=(18, 20, 34), outline=(0, 0, 0), width=6)
d.rounded_rectangle([140, 92, 884, 532], 16, fill=(16, 42, 58))
d.rectangle([452, 560, 572, 612], fill=(18, 20, 34))
d.rounded_rectangle([372, 606, 652, 634], 12, fill=(18, 20, 34))
# screen header + gibberish lines (glowing)
d.rectangle([140, 92, 884, 150], fill=(24, 66, 88))
d.text((168, 104), "NEW EMAIL", font=font(FB, 34), fill=(160, 230, 255))
d.ellipse([820, 106, 850, 136], fill=(255, 96, 96))
gib = ["asdfghjkl; qwertyuiop", "zxcvbnm,,,, 1234567890",
       "ppppooooiiii uuuuyyyy", ";;;;llllkkkk jjjjhhhh"]
for i, line in enumerate(gib):
    d.text((172, 292 + i * 52), line, font=font(FR, 40), fill=(140, 255, 190))
# the twist banner, high on the screen so the cat cannot hide it
d.rounded_rectangle([222, 166, 802, 268], 18, fill=(255, 196, 0), outline=(0, 0, 0), width=5)
d.text((512, 217), "EMAIL SENT  \u2713", font=font(FB, 62), fill=(30, 24, 0), anchor="mm")

# keyboard (big, foreground, slight perspective via trapezoid-ish rows)
d.rounded_rectangle([86, 806, 938, 1006], 26, fill=(32, 34, 48), outline=(0, 0, 0), width=6)
key_rows = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
for r, row in enumerate(key_rows):
    y = 826 + r * 56
    x0 = 118 + r * 22
    for c, ch in enumerate(row):
        x = x0 + c * 76
        if r == 2 and c >= 7:
            continue  # space where the paw + ENTER sit
        d.rounded_rectangle([x, y, x + 64, y + 44], 9, fill=(226, 230, 240), outline=(90, 96, 120), width=3)
        d.text((x + 32, y + 22), ch, font=font(FB, 26), fill=(40, 44, 64), anchor="mm")
# giant ENTER key under the paw
d.rounded_rectangle([648, 912, 906, 986], 14, fill=(255, 84, 84), outline=(0, 0, 0), width=5)
d.text((777, 949), "ENTER \u21b5", font=font(FB, 40), fill=(255, 255, 255), anchor="mm")

# cat body sitting on the keyboard
ORANGE, DARK, CREAM = (245, 158, 62), (196, 108, 34), (255, 238, 214)
d.ellipse([286, 560, 738, 920], fill=ORANGE, outline=DARK, width=7)          # body
d.ellipse([392, 660, 632, 906], fill=CREAM)                                   # belly
# tail curling round the side, tip up like a question mark
d.arc([690, 620, 920, 900], start=300, end=170, fill=ORANGE, width=52)
d.arc([690, 620, 920, 900], start=300, end=170, fill=DARK, width=6)
d.ellipse([838, 612, 900, 674], fill=CREAM, outline=DARK, width=5)
# stripes on body
for i, yy in enumerate((620, 680, 740)):
    d.arc([330, yy, 470, yy + 90], start=200, end=320, fill=DARK, width=13)
    d.arc([554, yy, 694, yy + 90], start=220, end=340, fill=DARK, width=13)
# left paw resting innocently, right paw planted on ENTER
d.ellipse([318, 852, 452, 936], fill=ORANGE, outline=DARK, width=6)
for dx in (-34, 0, 34):
    d.line([385 + dx, 896, 385 + dx, 926], fill=DARK, width=6)
d.line([640, 760, 742, 918], fill=ORANGE, width=86)                           # reaching arm
d.line([640, 760, 742, 918], fill=DARK, width=6)
d.ellipse([672, 884, 816, 968], fill=ORANGE, outline=DARK, width=6)          # paw on ENTER
for dx in (-40, 0, 40):
    d.line([744 + dx, 928, 744 + dx, 958], fill=DARK, width=6)

# head: huge, front-facing, caught-in-the-act innocent
d.polygon([(330, 420), (356, 232), (486, 344)], fill=ORANGE, outline=DARK)   # left ear
d.polygon([(694, 420), (668, 232), (538, 344)], fill=ORANGE, outline=DARK)   # right ear
d.polygon([(362, 392), (376, 286), (448, 350)], fill=(255, 170, 180))
d.polygon([(662, 392), (648, 286), (576, 350)], fill=(255, 170, 180))
d.ellipse([282, 300, 742, 700], fill=ORANGE, outline=DARK, width=7)          # face
d.ellipse([392, 520, 632, 688], fill=CREAM)                                   # muzzle
for dx in (-70, 0, 70):                                                       # forehead stripes
    d.line([512 + dx, 322, 512 + dx, 386], fill=DARK, width=15)
# wide innocent eyes looking straight at the viewer, brows raised
for cx in (414, 610):
    d.ellipse([cx - 62, 428, cx + 62, 552], fill=(255, 255, 255), outline=DARK, width=6)
    d.ellipse([cx - 40, 452, cx + 40, 536], fill=(58, 168, 92))
    d.ellipse([cx - 17, 462, cx + 17, 528], fill=(12, 12, 16))
    d.ellipse([cx - 26, 458, cx + 2, 486], fill=(255, 255, 255))
    d.arc([cx - 66, 392, cx + 66, 470], start=200, end=340, fill=DARK, width=11)
# nose + tiny open "who, me?" mouth
d.polygon([(482, 566), (542, 566), (512, 598)], fill=(240, 110, 140), outline=DARK)
d.ellipse([486, 606, 538, 652], fill=(120, 44, 52), outline=DARK, width=5)
d.ellipse([498, 628, 526, 650], fill=(240, 130, 150))
# whiskers, slightly frazzled
for sgn in (-1, 1):
    for i, dy in enumerate((-26, 0, 26)):
        d.line([512 + sgn * 108, 584 + dy, 512 + sgn * 300, 566 + dy * 2],
               fill=(255, 255, 255), width=6)
# sweat drop of guilt
d.polygon([(716, 330), (748, 398), (684, 398)], fill=(120, 210, 255), outline=(40, 110, 170))
d.ellipse([684, 384, 748, 448], fill=(120, 210, 255), outline=(40, 110, 170), width=4)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, img.size, os.path.getsize(out))
