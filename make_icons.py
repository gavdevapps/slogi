# -*- coding: utf-8 -*-
"""Генерация иконок PWA (192 и 512) в стиле кубиков СЛОГИ."""
from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("icons", exist_ok=True)

SKY = (142, 209, 242)
CORAL = (255, 138, 112)
LEMON = (255, 211, 92)
INK = (43, 58, 85)
WHITE = (255, 255, 255)

def font(size):
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Helvetica.ttc",
              "/Library/Fonts/Arial Bold.ttf"):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def rounded(d, box, r, fill):
    d.rounded_rectangle(box, radius=r, fill=fill)

def make(size, path):
    img = Image.new("RGB", (size, size), SKY)
    d = ImageDraw.Draw(img)
    u = size / 512.0  # масштаб

    # тень + кубик 1 (коралловый, "СЛО")
    rounded(d, (70*u, 130*u, 270*u, 330*u), 40*u, (33, 48, 75))
    rounded(d, (60*u, 118*u, 260*u, 318*u), 40*u, CORAL)
    # тень + кубик 2 (жёлтый, "ГИ"), чуть внахлёст
    rounded(d, (240*u, 210*u, 440*u, 410*u), 40*u, (33, 48, 75))
    rounded(d, (230*u, 198*u, 430*u, 398*u), 40*u, LEMON)

    f1 = font(int(92*u))
    d.text((160*u, 218*u), "СЛО", font=f1, fill=WHITE, anchor="mm")
    d.text((330*u, 298*u), "ГИ", font=f1, fill=INK, anchor="mm")

    img.save(path, "PNG")
    print("ok", path, img.size)

make(512, "icons/icon-512.png")
make(192, "icons/icon-192.png")
