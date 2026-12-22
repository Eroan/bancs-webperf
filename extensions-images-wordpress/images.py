import random
from PIL import Image, ImageDraw, ImageFilter
random.seed(7)
for n, (a, b) in {"avant-1": ((20,60,120),(240,180,90)), "avant-2": ((30,90,40),(200,220,240)), "apres-1": ((90,20,60),(250,230,200))}.items():
    im = Image.linear_gradient("L").resize((2000, 1333)); im = Image.composite(Image.new("RGB", im.size, a), Image.new("RGB", im.size, b), im)
    d = ImageDraw.Draw(im)
    for _ in range(900):
        x, y, r = random.randrange(2000), random.randrange(1333), random.randrange(4, 60)
        d.ellipse((x-r, y-r, x+r, y+r), fill=tuple(random.randrange(256) for _ in range(3)))
    im.filter(ImageFilter.GaussianBlur(1.5)).save(f"images/{n}.jpg", quality=90)
