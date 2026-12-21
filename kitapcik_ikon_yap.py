"""TA7OZY Kitapcik PWA ikonu (192x192 ve 512x512) uretir."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = r'd:\__TELSİZLERİM\Baofeng UV5R mini\konum'

def make_icon(size):
    img = Image.new('RGBA', (size, size), (11, 16, 27, 255))
    d = ImageDraw.Draw(img)
    s = size / 512.0

    # Arka plan yumusak cerceve
    d.rounded_rectangle([int(16*s), int(16*s), int(496*s), int(496*s)], radius=int(88*s), fill=(18, 28, 48, 255), outline=(59, 130, 246, 255), width=max(2, int(8*s)))

    # Kitap govdesi
    bx1, by1, bx2, by2 = int(102*s), int(78*s), int(414*s), int(434*s)
    # Kitap golgesi
    d.rounded_rectangle([bx1+int(10*s), by1+int(12*s), bx2+int(10*s), by2+int(12*s)], radius=int(26*s), fill=(6, 10, 18, 220))
    # Kitap kapagi
    d.rounded_rectangle([bx1, by1, bx2, by2], radius=int(24*s), fill=(24, 42, 76, 255), outline=(103, 200, 255, 255), width=max(2, int(6*s)))
    # Kitap sirti (sol serit)
    d.rounded_rectangle([bx1, by1, bx1+int(42*s), by2], radius=int(18*s), fill=(37, 99, 235, 255))
    # Kitap alt sayfa cizgisi
    d.rounded_rectangle([bx1+int(48*s), by2-int(26*s), bx2-int(14*s), by2-int(10*s)], radius=int(6*s), fill=(226, 236, 250, 255))

    # Ustte kirmizi/mavi telsiz dalga simgesi
    cx, cy = int(275*s), int(168*s)
    for r, col in [(int(54*s), (59, 130, 246, 255)), (int(36*s), (103, 200, 255, 255))]:
        d.arc([cx-r, cy-r, cx+r, cy+r], start=210, end=330, fill=col, width=max(2, int(8*s)))
    d.ellipse([cx-int(14*s), cy-int(14*s), cx+int(14*s), cy+int(14*s)], fill=(239, 68, 68, 255))
    d.rectangle([cx-int(4*s), cy+int(12*s), cx+int(4*s), cy+int(44*s)], fill=(245, 158, 11, 255))

    # Yazi: TA7OZY ve KILAVUZ
    def load_font(pt):
        for fn in ('arialbd.ttf', 'segoeuib.ttf', 'calibrib.ttf'):
            fp = os.path.join(r'C:\Windows\Fonts', fn)
            if os.path.exists(fp):
                return ImageFont.truetype(fp, max(10, int(pt * s)))
        return ImageFont.load_default()

    f1 = load_font(62)
    f2 = load_font(34)
    t1 = 'TA7OZY'
    t2 = 'KİTAPÇIK'
    bb1 = d.textbbox((0, 0), t1, font=f1)
    bb2 = d.textbbox((0, 0), t2, font=f2)
    w1, w2 = bb1[2] - bb1[0], bb2[2] - bb2[0]
    d.text((cx - w1 // 2, int(235*s)), t1, font=f1, fill=(255, 255, 255, 255))
    # Altin alt rozet
    d.rounded_rectangle([cx - w2 // 2 - int(18*s), int(316*s), cx + w2 // 2 + int(18*s), int(366*s)], radius=int(12*s), fill=(245, 158, 11, 255))
    d.text((cx - w2 // 2, int(320*s)), t2, font=f2, fill=(11, 16, 27, 255))

    return img

for sz in (192, 512):
    p = os.path.join(OUT, f'kitapcik-icon-{sz}.png')
    make_icon(sz).save(p, 'PNG')
    print('yazildi:', p)
