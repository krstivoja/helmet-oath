"""Builds the 12 skill icons: tools/icons-cutout.webp on tools/leather.png. Needs Pillow."""
import os

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'helmet-oath', 'Content', 'sprites', 'helmetoath')
SIZES = {'32': (32, 32), '44': (44, 44), '58': (58, 64), '82': (82, 93)}
# The artwork of each level inside the cut-out image: left, top, right, bottom
PANELS = {
    'basic': (24, 418, 389, 830),
    'advanced': (421, 396, 782, 830),
    'expert': (810, 396, 1237, 830),
}


def icon(cutout, leather, level, size):
    w, h = size
    image = leather.crop((0, 0, w * 2, h * 2)).resize(size, Image.LANCZOS)

    # Fit the artwork into the icon and centre it
    art = cutout.crop(PANELS[level])
    scale = min(w / art.width, h / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    layer = Image.new('RGBA', size)
    layer.paste(art, ((w - art.width) // 2, (h - art.height) // 2))
    layer = layer.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=0))

    # Soft shadow on the leather, down and to the right
    offset = max(1, round(w / 30))
    shadow = Image.new('L', size)
    shadow.paste(layer.getchannel('A'), (offset, offset))
    shadow = shadow.filter(ImageFilter.GaussianBlur(w / 40)).point(lambda v: round(v * 0.75))
    image = ImageChops.multiply(image, Image.merge('RGB', [ImageChops.invert(shadow)] * 3))
    image.paste(layer, (0, 0), layer)

    # Thin bevelled edge: light on the top and left, dark on the bottom and right
    draw = ImageDraw.Draw(image, 'RGBA')
    draw.line([(0, h - 1), (0, 0), (w - 1, 0)], fill=(255, 255, 255, 60))
    draw.line([(w - 1, 1), (w - 1, h - 1), (1, h - 1)], fill=(0, 0, 0, 130))
    return image


if __name__ == '__main__':
    cutout = Image.open(os.path.join(HERE, 'icons-cutout.webp')).convert('RGBA')
    leather = Image.open(os.path.join(HERE, 'leather.png')).convert('RGB')
    for level in PANELS:
        for name, size in SIZES.items():
            icon(cutout, leather, level, size).save(os.path.join(OUT, level + name + '.png'), optimize=True)
