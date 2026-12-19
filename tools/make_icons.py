"""Make the favicon, app icons and default link-preview card from the headshot.

Usage: python make_icons.py assets/images/avatar.jpg SpaceGrotesk.ttf Inter.ttf OUTDIR
(TTFs from github.com/google/fonts; outputs favicon.ico, icon-192.png,
apple-touch-icon.png and og-default.png.)
"""
import sys
from PIL import Image, ImageDraw, ImageFont
avatar, sg_ttf, inter_ttf, out = sys.argv[1:5]
src = Image.open(avatar).convert("RGB")
TEAL = (15, 118, 110)

def circle(img, size, ring=0, ring_color=(255, 255, 255)):
    big = size * 4  # draw at 4x, then downsample for smooth edges
    face = img.resize((big, big), Image.LANCZOS)
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, big - 1, big - 1), fill=255)
    outimg = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    if ring:
        ImageDraw.Draw(outimg).ellipse((0, 0, big - 1, big - 1), fill=ring_color + (255,))
        r = ring * 4
        inner = img.resize((big - 2 * r, big - 2 * r), Image.LANCZOS)
        m2 = Image.new("L", inner.size, 0)
        ImageDraw.Draw(m2).ellipse((0, 0, inner.size[0] - 1, inner.size[1] - 1), fill=255)
        outimg.paste(inner, (r, r), m2)
    else:
        outimg.paste(face, (0, 0), mask)
    return outimg.resize((size, size), Image.LANCZOS)

# Favicon (circle with a thin teal ring) and Android/PWA icon
fav = circle(src, 256, ring=14, ring_color=TEAL)
fav.save(f"{out}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
circle(src, 192, ring=10, ring_color=TEAL).save(f"{out}/icon-192.png", optimize=True)
# iOS rounds the corners itself and dislikes transparency: plain square
src.resize((180, 180), Image.LANCZOS).save(f"{out}/apple-touch-icon.png", optimize=True)

# Link preview card, 1200x630
W, H = 1200, 630
card = Image.new("RGB", (W, H), TEAL)
d = ImageDraw.Draw(card)
head = circle(src, 340, ring=8)
card.paste(head, (110, (H - 340) // 2), head)
def font(path, size, wght):
    f = ImageFont.truetype(path, size)
    axes = f.get_variation_axes()
    f.set_variation_by_axes([wght if a["name"] in (b"Weight", "Weight") else a["default"] for a in axes])
    return f
x = 110 + 340 + 70
d.text((x, 205), "Mark A. Wilson", font=font(sg_ttf, 78, 700), fill="white")
d.text((x, 310), "Senior Software Engineer", font=font(inter_ttf, 36, 500), fill=(220, 245, 241))
d.text((x, 360), "Charlotte, NC", font=font(inter_ttf, 36, 400), fill=(220, 245, 241))
d.text((x, 445), "developerinfra.github.io", font=font(inter_ttf, 28, 600), fill=(153, 246, 228))
card.save(f"{out}/og-default.png", optimize=True)
print("ok")
