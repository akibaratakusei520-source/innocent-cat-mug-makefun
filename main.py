"""Clearly innocent cat beside a toppled mug; pure-stdlib PNG."""
import os, struct, zlib

W = 1024  # square entry image
px = bytearray(W * W * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry):
        for x in range(cx - rx, cx + rx):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                setp(x, y, c)

def tri(p1, p2, p3, c):
    xs = [p[0] for p in (p1, p2, p3)]; ys = [p[1] for p in (p1, p2, p3)]
    def sign(a, b, q):
        return (q[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (q[1] - b[1])
    for y in range(min(ys), max(ys)):
        for x in range(min(xs), max(xs)):
            d1, d2, d3 = sign(p1, p2, (x, y)), sign(p2, p3, (x, y)), sign(p3, p1, (x, y))
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)):
                setp(x, y, c)

rect(0, 0, W, W, (250, 238, 214))
rect(0, 700, W, W, (196, 141, 96))
ellipse(515, 885, 425, 125, (238, 199, 160))
rect(700, 70, 960, 360, (190, 224, 238))
ellipse(805, 155, 45, 45, (255, 226, 130))
ellipse(700, 890, 230, 60, (92, 52, 28))          # coffee spill
ellipse(400, 685, 190, 215, (246, 150, 62))       # body
ellipse(402, 735, 102, 145, (255, 226, 184))
ellipse(352, 880, 52, 35, (255, 226, 184))        # paws
ellipse(457, 880, 52, 35, (255, 226, 184))
for cx, cy in ((566, 920), (631, 895), (686, 920)):
    ellipse(cx, cy, 21, 15, (92, 52, 28))         # paw prints
tri((245, 330), (285, 165), (390, 285), (246, 150, 62))   # ears
tri((475, 285), (580, 165), (620, 330), (246, 150, 62))
ellipse(432, 445, 217, 195, (250, 166, 78))       # head
ellipse(432, 547, 132, 77, (255, 232, 196))
for cx in (350, 515):                              # wide innocent eyes
    ellipse(cx, 430, 52, 55, (255, 255, 255))
    ellipse(cx, 432, 30, 37, (64, 145, 92))
    ellipse(cx, 433, 13, 28, (25, 25, 25))
    ellipse(cx - 11, 413, 9, 11, (255, 255, 255))
tri((415, 505), (450, 505), (432, 530), (232, 110, 125))  # nose
rect(640, 720, 905, 855, (54, 132, 168))          # toppled mug
ellipse(682, 787, 42, 67, (92, 52, 28))
ellipse(787, 785, 42, 27, (255, 255, 255))

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(W))
def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
os.chmod("/output/entry.png", 0o644)
