"""Generates public/og.png (1200x630), the link preview card.

Run: python3 scripts/make-og-image.py <font-dir>
<font-dir> holds the site's Google Fonts as .ttf files named as below.
Requires Pillow. The PNG is committed; rerun only when the masthead changes.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

fd = sys.argv[1]
W, H = 1200, 630
PAPER, INK, SEPIA, RED = "#f3ecdc", "#241C14", "#83694A", "#a63325"
def f(name, size): return ImageFont.truetype(os.path.join(fd, name), size)
BLACK = f("WWXPlieVYwiGNomYU-ciRLRvEmK7oaVunw.ttf", 150)
OST_I = f("MwQsbh3o1vLImiwAVvYawgcf2eVer1q9.ttf", 34)
OST_B = f("MwQrbh3o1vLImiwAVvYawgcf2eVWEX-dTA.ttf", 30)
OSW = f("TK3_WkUHHAIjg75cFRf3bXL8LICs18NvgUE.ttf", 26)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def center(y, text, font, fill, spacing=0):
    if spacing:
        w = sum(d.textlength(c, font=font) + spacing for c in text) - spacing
        x = (W - w) / 2
        for c in text:
            d.text((x, y), c, font=font, fill=fill)
            x += d.textlength(c, font=font) + spacing
    else:
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)

def double_rule(y):
    d.line([(48, y), (W - 48, y)], fill=INK, width=4)
    d.line([(48, y + 9), (W - 48, y + 9)], fill=INK, width=1)

# page border
d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=2)

# top strip
d.text((48, 52), "VOL. I", font=OSW, fill=INK)
center(52, "ESTABLISHED FOR THE REGULAR", OSW, INK, spacing=3)
tw = d.textlength("PRICE: ONE FLUSH", font=OSW)
d.text((W - 48 - tw, 52), "PRICE: ONE FLUSH", font=OSW, fill=INK)
double_rule(100)

# masthead
center(150, "The Daily Dump", BLACK, INK)

# rules and tagline
d.line([(48, 350), (W - 48, 350)], fill=INK, width=2)
center(372, "A BROADSHEET OF GUT CONDITIONS", OSW, RED, spacing=4)
d.line([(48, 428), (W - 48, 428)], fill=INK, width=2)

center(470, "Dispatches, Bristol types, letters to the editor,", OST_I, SEPIA)
center(520, "and the field guide. Gut conditions: variable.", OST_I, SEPIA)
double_rule(H - 70)

img.save("public/og.png", optimize=True)
print(os.path.getsize("public/og.png"))
