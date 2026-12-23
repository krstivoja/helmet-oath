"""Cuts tools/icons-source.webp into the 12 skill icons. Needs Pillow."""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'helmet-oath', 'Content', 'sprites', 'helmetoath')
SIZES = {'32': (32, 32), '44': (44, 44), '58': (58, 64), '82': (82, 93)}
# Panel edges in the source image: left, top, right, bottom
PANELS = {
    'basic': (24, 379, 389, 852),
    'advanced': (421, 379, 782, 852),
    'expert': (810, 379, 1237, 852),
}
# Top and bottom of the artwork inside each panel, with a small margin
ROWS = {'basic': (418, 830), 'advanced': (396, 830), 'expert': (396, 830)}


def icon(source, level, size):
    left, _, right, _ = PANELS[level]
    top, bottom = ROWS[level]
    image = source.crop((left, top, right, bottom))
    # Widen narrow panels by mirroring the background at the sides
    extra = round((bottom - top) * size[0] / size[1]) - (right - left)
    if extra > 0:
        a = extra // 2
        art, mirrored = image, ImageOps.mirror(image)
        image = Image.new('RGB', (art.width + extra, art.height))
        image.paste(mirrored, (a - art.width, 0))
        image.paste(mirrored, (a + art.width, 0))
        image.paste(art, (a, 0))
    elif extra < 0:
        a = -extra // 2
        image = image.crop((a, 0, image.width + extra + a, image.height))
    image = image.resize(size, Image.LANCZOS)
    image = image.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=0))
    # Thin bevelled edge: light on the top and left, dark on the bottom and right
    w, h = size
    draw = ImageDraw.Draw(image, 'RGBA')
    draw.line([(0, h - 1), (0, 0), (w - 1, 0)], fill=(255, 255, 255, 70))
    draw.line([(w - 1, 1), (w - 1, h - 1), (1, h - 1)], fill=(0, 0, 0, 130))
    return image


if __name__ == '__main__':
    source = Image.open(os.path.join(HERE, 'icons-source.webp')).convert('RGB')
    for level in PANELS:
        for name, size in SIZES.items():
            icon(source, level, size).save(os.path.join(OUT, level + name + '.png'), optimize=True)
