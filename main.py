"""A very innocent cat, a toppled mug, and a trail of coffee paw prints."""
import os
from PIL import Image, ImageDraw

W = 1024
img = Image.new("RGB", (W, W), (250, 238, 214))
d = ImageDraw.Draw(img, "RGBA")

# room: wall, floor, rug, window light
d.rectangle([0, 700, W, W], fill=(196, 141, 96))
for y in range(730, W, 72):
    d.line([0, y, W, y], fill=(172, 118, 76), width=5)
d.ellipse([90, 760, 940, 1010], fill=(238, 199, 160))
d.ellipse([150, 790, 880, 980], outline=(214, 154, 105), width=8)
d.rounded_rectangle([700, 70, 960, 360], 24, fill=(190, 224, 238), outline=(255, 255, 255), width=14)
d.line([830, 70, 830, 360], fill=(255, 255, 255), width=10)
d.ellipse([760, 110, 850, 200], fill=(255, 226, 130))

# coffee spill first, so cat and mug sit on top of it
d.ellipse([470, 830, 930, 950], fill=(92, 52, 28))
d.ellipse([560, 800, 860, 905], fill=(116, 68, 36))
for box in ([880, 900, 970, 950], [430, 880, 520, 925], [720, 925, 800, 965]):
    d.ellipse(box, fill=(92, 52, 28))

# tail curling behind the cat, tip up like a question mark
d.arc([90, 430, 420, 820], start=95, end=330, fill=(238, 132, 52), width=58)
d.ellipse([118, 452, 205, 545], fill=(255, 244, 224))

# body: a calm, upright orange tabby
d.ellipse([210, 470, 590, 900], fill=(246, 150, 62))
d.ellipse([300, 590, 505, 880], fill=(255, 226, 184))
for x in (255, 315, 500, 545):
    d.line([x, 540, x - 18, 650], fill=(205, 105, 38), width=16)
# front paws placed neatly together, one with a coffee paw-print trail
d.ellipse([300, 845, 405, 915], fill=(255, 226, 184))
d.ellipse([405, 845, 510, 915], fill=(255, 226, 184))
for cx, cy in ((545, 905), (610, 880), (665, 905)):
    d.ellipse([cx, cy, cx + 42, cy + 30], fill=(92, 52, 28))
    for dx in (-8, 12, 32):
        d.ellipse([cx + dx, cy - 20, cx + dx + 16, cy - 4], fill=(92, 52, 28))

# head with ears, wide innocent eyes staring straight at the viewer
d.polygon([(245, 330), (285, 165), (390, 285)], fill=(246, 150, 62))
d.polygon([(475, 285), (580, 165), (620, 330)], fill=(246, 150, 62))
d.polygon([(278, 300), (300, 215), (355, 278)], fill=(250, 190, 175))
d.polygon([(512, 278), (567, 215), (590, 300)], fill=(250, 190, 175))
d.ellipse([215, 250, 650, 640], fill=(250, 166, 78))
for x in (365, 432, 498):
    d.line([x, 275, x, 345], fill=(205, 105, 38), width=15)
d.ellipse([300, 470, 565, 625], fill=(255, 232, 196))
for cx in (350, 515):
    d.ellipse([cx - 52, 375, cx + 52, 485], fill=(255, 255, 255))
    d.ellipse([cx - 30, 395, cx + 30, 470], fill=(64, 145, 92))
    d.ellipse([cx - 13, 405, cx + 13, 462], fill=(25, 25, 25))
    d.ellipse([cx - 20, 402, cx - 2, 424], fill=(255, 255, 255))
d.polygon([(415, 505), (450, 505), (432, 530)], fill=(232, 110, 125))
d.arc([375, 505, 432, 565], start=15, end=165, fill=(120, 70, 45), width=7)
d.arc([432, 505, 490, 565], start=15, end=165, fill=(120, 70, 45), width=7)
for y, dy in ((500, -18), (535, 0), (570, 18)):
    d.line([300, y, 150, y + dy], fill=(255, 255, 255), width=6)
    d.line([565, y, 715, y + dy], fill=(255, 255, 255), width=6)

# the knocked-over mug on its side, handle up, coffee pouring out
d.rounded_rectangle([640, 720, 905, 855], 42, fill=(54, 132, 168))
d.ellipse([640, 720, 725, 855], fill=(38, 105, 138))
d.ellipse([658, 742, 708, 833], fill=(92, 52, 28))
d.arc([745, 640, 905, 770], start=180, end=360, fill=(54, 132, 168), width=34)
d.ellipse([745, 758, 830, 812], fill=(255, 255, 255))
d.ellipse([768, 770, 808, 800], fill=(250, 166, 78))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
