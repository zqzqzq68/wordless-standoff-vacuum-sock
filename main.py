#!/usr/bin/env python3
"""Draw one wordless picture: a robot vacuum in a high-noon standoff
with one stubborn sock on a living-room rug. No text anywhere.

The scene is drawn with Pillow at 2x and downscaled to 1024x1024 for
smooth edges. Running this file writes entry.png (and /output/entry.png
when that directory is available, as the judging harness expects).
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersampling factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (247, 222, 178))
d = ImageDraw.Draw(img, "RGBA")
random.seed(3859)


def sc(box):
    return [v * S for v in box]


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def rect(box, **kw):
    d.rectangle(sc(box), **kw)


def rrect(box, radius, **kw):
    d.rounded_rectangle(sc(box), radius=radius * S, **kw)


def poly(points, **kw):
    d.polygon([(x * S, y * S) for x, y in points], **kw)


def line(points, fill, width=4):
    d.line([(x * S, y * S) for x, y in points], fill=fill,
           width=int(width * S), joint="curve")


def arc(box, start, end, fill, width=4):
    d.arc(sc(box), start, end, fill=fill, width=int(width * S))


def pieslice(box, start, end, **kw):
    d.pieslice(sc(box), start, end, **kw)


INK = (58, 38, 28)
WALL = (250, 226, 183)
WALL_SHADOW = (238, 205, 155)

# ---------------------------------------------------------------- room
rect([0, 0, W, 620], fill=WALL)
# wallpaper stripes, very faint
for x in range(0, W, 86):
    rect([x, 0, x + 34, 620], fill=(252, 232, 196))
# wainscot line
rect([0, 596, W, 622], fill=(214, 170, 118))
rect([0, 596, W, 604], fill=(232, 192, 140))

# wooden floor with perspective planks
poly([(0, 622), (W, 622), (W, H), (0, H)], fill=(176, 118, 72))
for i, y in enumerate(range(648, H + 40, 52)):
    line([(0, y), (W, y)], (150, 96, 56), 3)
for x in range(-200, W + 200, 150):
    line([(512 + (x - 512) * 0.55, 622), (x, H)], (158, 104, 62), 3)
for i in range(260):  # grain specks
    x, y = random.uniform(0, W), random.uniform(630, H)
    line([(x, y), (x + random.uniform(14, 42), y)], (196, 140, 92), 2)

# ------------------------------------------------- window, blazing noon
# sun rays fanning across the room from the window
for ang, alpha in [(-38, 46), (-24, 60), (-10, 74), (4, 60), (18, 44)]:
    a = math.radians(ang)
    cx, cy = 512, 210
    pts = [(cx - 60, cy - 30), (cx + 60, cy - 30),
           (cx + 60 + 900 * math.sin(a + 0.10), cy + 900 * math.cos(a + 0.10)),
           (cx - 60 + 900 * math.sin(a - 0.10), cy + 900 * math.cos(a - 0.10))]
    poly(pts, fill=(255, 236, 160, alpha))

rrect([392, 46, 632, 372], 14, fill=(255, 244, 200), outline=(150, 104, 62), width=10 * S)
rect([500, 46, 524, 372], fill=(150, 104, 62))
rect([392, 198, 632, 220], fill=(150, 104, 62))
# the sun itself, dead centre: high noon
ell([452, 96, 572, 216], fill=(255, 196, 64))
ell([470, 114, 554, 198], fill=(255, 216, 102))
for k in range(12):
    a = k * math.pi / 6
    x1, y1 = 512 + 74 * math.cos(a), 156 + 74 * math.sin(a)
    x2, y2 = 512 + 96 * math.cos(a), 156 + 96 * math.sin(a)
    line([(x1, y1), (x2, y2)], (255, 176, 48), 9)
# distant rooftops silhouettes in the window panes
poly([(392, 372), (392, 318), (446, 286), (492, 318), (492, 372)], fill=(240, 196, 138))
poly([(532, 372), (532, 330), (580, 298), (632, 330), (632, 372)], fill=(240, 196, 138))
# curtains
for side in (-1, 1):
    cx = 512 + side * 128
    for i in range(5):
        x = cx + side * i * 13
        poly([(x, 40), (x + side * 26, 40), (x + side * 16, 392),
              (x - side * 4, 392)], fill=(196, 84, 70) if i % 2 else (210, 98, 82))
    ell([cx - 20, 352, cx + 20, 384], fill=(170, 66, 56))
rect([356, 30, 668, 48], fill=(120, 80, 48))
ell([344, 26, 372, 54], fill=(120, 80, 48))
ell([652, 26, 680, 54], fill=(120, 80, 48))

# wall clock, both hands straight up: noon, no numbers
ell([108, 92, 232, 216], fill=(255, 250, 238), outline=INK, width=7 * S)
for k in range(12):
    a = k * math.pi / 6
    line([(170 + 46 * math.cos(a), 154 + 46 * math.sin(a)),
          (170 + 54 * math.cos(a), 154 + 54 * math.sin(a))], INK, 4)
line([(170, 154), (170, 112)], INK, 8)
line([(170, 154), (170, 104)], (198, 60, 48), 5)
ell([162, 146, 178, 162], fill=INK)

# crooked picture frame (a tiny cactus portrait), knocked askew by tension
frame = Image.new("RGBA", (190 * S, 150 * S), (0, 0, 0, 0))
fd = ImageDraw.Draw(frame)
fd.rounded_rectangle([4 * S, 4 * S, 186 * S, 146 * S], 8 * S,
                     fill=(222, 238, 226), outline=(120, 80, 48), width=10 * S)
fd.ellipse([128 * S, 22 * S, 162 * S, 56 * S], fill=(255, 196, 64))
fd.rounded_rectangle([78 * S, 52 * S, 104 * S, 128 * S], 12 * S, fill=(86, 156, 92))
fd.rounded_rectangle([52 * S, 74 * S, 80 * S, 96 * S], 10 * S, fill=(86, 156, 92))
fd.rounded_rectangle([102 * S, 64 * S, 130 * S, 88 * S], 10 * S, fill=(86, 156, 92))
fd.rectangle([16 * S, 126 * S, 174 * S, 138 * S], fill=(226, 186, 130))
frame = frame.rotate(7, expand=True, resample=Image.BICUBIC)
img.paste(frame, (742 * S, 84 * S), frame)
d = ImageDraw.Draw(img, "RGBA")

# ------------------------------------------------------------- furniture
# sofa along the back, low and wide
rrect([36, 452, 452, 640], 34, fill=(112, 140, 168), outline=(84, 110, 138), width=5 * S)
rrect([36, 516, 452, 640], 30, fill=(126, 154, 182))
rrect([58, 478, 228, 566], 24, fill=(136, 164, 192), outline=(96, 124, 152), width=4 * S)
rrect([240, 478, 410, 566], 24, fill=(136, 164, 192), outline=(96, 124, 152), width=4 * S)
rrect([16, 496, 92, 648], 28, fill=(100, 128, 156))
rrect([396, 496, 472, 648], 28, fill=(100, 128, 156))
rrect([120, 500, 196, 572], 18, fill=(232, 164, 88))       # cushion
poly([(120, 572), (196, 500), (196, 572)], fill=(216, 146, 72))

# two terrified socks peeking over the sofa back, only eyes + tops showing
for hx, col in [(322, (240, 120, 150)), (362, (120, 200, 170))]:
    rrect([hx, 408, hx + 36, 486], 16, fill=col, outline=INK, width=4 * S)
    rect([hx, 436, hx + 36, 448], fill=(255, 250, 240))
    ell([hx + 5, 414, hx + 16, 430], fill=(255, 255, 255))
    ell([hx + 20, 414, hx + 31, 430], fill=(255, 255, 255))
    ell([hx + 10, 420, hx + 15, 427], fill=INK)
    ell([hx + 25, 420, hx + 30, 427], fill=INK)
    line([(hx + 8, 442), (hx + 28, 442)], INK, 4)   # trembling mouths

# floor lamp, right side, shade tilted like it is ducking
line([(920, 640), (920, 380)], (90, 70, 60), 9)
ell([884, 628, 956, 652], fill=(90, 70, 60))
poly([(862, 386), (978, 386), (946, 292), (894, 292)], fill=(244, 190, 96),
     outline=(190, 140, 66))
line([(862, 386), (978, 386)], (190, 140, 66), 6)

# potted plant, far right, leaves leaning away from the duel
poly([(806, 640), (884, 640), (870, 560), (820, 560)], fill=(198, 104, 66),
     outline=(160, 78, 48))
rect([812, 546, 878, 572], fill=(214, 122, 80), outline=(160, 78, 48), width=4 * S)
for ang, ln in [(-70, 120), (-45, 150), (-18, 165), (8, 150), (34, 125)]:
    a = math.radians(ang - 90)
    x2, y2 = 845 + ln * math.cos(a), 552 + ln * math.sin(a)
    line([(845, 552), ((845 + x2) / 2 + 14, (552 + y2) / 2), (x2, y2)], (74, 138, 84), 8)
    ell([x2 - 20, y2 - 13, x2 + 20, y2 + 13], fill=(92, 162, 98))

# ------------------------------------------------------------------- rug
# big rug in perspective, western diamond pattern
rug = [(150, 668), (874, 668), (986, 986), (38, 986)]
poly(rug, fill=(178, 66, 58))
inner = [(196, 692), (828, 692), (920, 958), (104, 958)]
poly(inner, fill=(196, 84, 68))
core = [(300, 722), (724, 722), (800, 930), (224, 930)]
poly(core, fill=(226, 170, 110))
line(rug + [rug[0]], (128, 44, 40), 7)
line(inner + [inner[0]], (244, 214, 160), 5)
# diamond motifs along the border
for t in [i / 9 for i in range(10)]:
    x = 196 + (828 - 196) * t
    poly([(x, 700), (x + 17, 716), (x, 732), (x - 17, 716)], fill=(244, 214, 160))
    x = 104 + (920 - 104) * t
    poly([(x, 928), (x + 19, 946), (x, 964), (x - 19, 946)], fill=(178, 66, 58))
for cx, cy, r in [(512, 826, 58), (330, 826, 34), (694, 826, 34)]:
    poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
         outline=(178, 66, 58), width=6 * S)
    poly([(cx, cy - r // 2), (cx + r // 2, cy), (cx, cy + r // 2), (cx - r // 2, cy)],
         fill=(178, 66, 58))
# fringe at the near edge
for x in range(52, 980, 26):
    line([(x, 984), (x - 6, 1014)], (244, 224, 190), 5)

# pool of noon sunlight on the rug between the duelists
ell([372, 742, 652, 902], fill=(255, 238, 170, 120))
ell([410, 766, 614, 882], fill=(255, 244, 190, 110))

# long dramatic shadows stretching toward the viewer
poly([(210, 856), (420, 856), (470, 1006), (150, 1006)], fill=(90, 40, 34, 90))
poly([(640, 856), (742, 856), (800, 1006), (610, 1006)], fill=(90, 40, 34, 90))

# ------------------------------------------------------- the robot vacuum
# body: a wide disc seen from slightly above, left of centre
VX, VY = 318, 786           # centre of the disc
ell([VX - 178, VY - 58, VX + 178, VY + 92], fill=(52, 56, 66))          # shadowed rim
ell([VX - 178, VY - 78, VX + 178, VY + 72], fill=(74, 80, 94))          # side wall
ell([VX - 172, VY - 104, VX + 172, VY + 46], fill=(196, 204, 216),
    outline=INK, width=6 * S)                                            # top shell
ell([VX - 140, VY - 88, VX + 140, VY + 30], fill=(214, 222, 234))
# front bumper stripe facing the sock
arc([VX - 172, VY - 104, VX + 172, VY + 46], -38, 38, (240, 120, 70), 16)
# lidar turret
ell([VX - 118, VY - 118, VX - 30, VY - 58], fill=(96, 104, 120), outline=INK, width=5 * S)
ell([VX - 104, VY - 112, VX - 44, VY - 72], fill=(120, 130, 148))
ell([VX - 88, VY - 104, VX - 60, VY - 82], fill=(70, 200, 220))         # glowing eye-sensor
# buttons
for bx in (-6, 34, 74):
    ell([VX + bx, VY - 76, VX + bx + 24, VY - 56], fill=(150, 160, 178), outline=INK, width=3 * S)
# dustbin holster on its right flank, brush-hand hovering over it
poly([(VX + 132, VY - 6), (VX + 196, VY + 16), (VX + 188, VY + 96),
      (VX + 128, VY + 74)], fill=(122, 82, 50), outline=INK)
poly([(VX + 132, VY - 6), (VX + 196, VY + 16), (VX + 192, VY + 40),
      (VX + 130, VY + 20)], fill=(150, 104, 62))
ell([VX + 152, VY + 40, VX + 176, VY + 64], fill=(232, 190, 92), outline=INK, width=3 * S)

# the face: big narrowed gunslinger eyes on the front shell, glaring right
for ex in (VX + 30, VX + 98):
    ell([ex, VY - 26, ex + 56, VY + 22], fill=(255, 255, 255), outline=INK, width=5 * S)
    ell([ex + 32, VY - 14, ex + 52, VY + 10], fill=INK)                  # pupils hard right
    ell([ex + 40, VY - 10, ex + 47, VY - 3], fill=(255, 255, 255))
    poly([(ex - 4, VY - 34), (ex + 60, VY - 22), (ex + 60, VY - 6),
          (ex - 4, VY - 14)], fill=(196, 204, 216))                      # lowered lids
    line([(ex - 8, VY - 38), (ex + 62, VY - 20)], INK, 11)               # angry brows
line([(VX + 34, VY + 52), (VX + 112, VY + 48)], INK, 8)                  # grim mouth
line([(VX + 112, VY + 48), (VX + 124, VY + 38)], INK, 7)                 # snarl corner
for tx in (VX + 58, VX + 80):                                            # gritted teeth ticks
    line([(tx, VY + 44), (tx, VY + 56)], INK, 4)

# cowboy hat perched on the shell, tilted low over the eyes
hat = Image.new("RGBA", (340 * S, 190 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
hd.ellipse([8 * S, 96 * S, 332 * S, 176 * S], fill=(150, 104, 58), outline=INK, width=6 * S)
hd.ellipse([34 * S, 104 * S, 306 * S, 164 * S], fill=(172, 124, 72))
hd.pieslice([96 * S, 6 * S, 244 * S, 176 * S], 180, 360, fill=(160, 112, 64), outline=INK, width=6 * S)
hd.rectangle([96 * S, 86 * S, 244 * S, 118 * S], fill=(110, 66, 40))     # hat band
hd.ellipse([152 * S, 88 * S, 188 * S, 116 * S], fill=(240, 200, 92), outline=INK, width=4 * S)
hat = hat.resize((252 * S, 141 * S), Image.LANCZOS)
hat = hat.rotate(-11, expand=True, resample=Image.BICUBIC)
img.paste(hat, ((VX - 176) * S, (VY - 202) * S), hat)
d = ImageDraw.Draw(img, "RGBA")

# side brush = the gunslinger's hand, fingers twitching over the holster
HX, HY = VX + 204, VY + 6
for k, ang in enumerate((-58, -30, -2, 26, 54)):
    a = math.radians(ang + 24)
    x2, y2 = HX + 80 * math.cos(a), HY + 80 * math.sin(a)
    mx, my = HX + 44 * math.cos(a - 0.24), HY + 44 * math.sin(a - 0.24)
    line([(HX, HY), (mx, my), (x2, y2)], INK, 15)
    line([(HX, HY), (mx, my), (x2, y2)], (248, 206, 92), 10)
    ell([x2 - 8, y2 - 8, x2 + 8, y2 + 8], fill=(248, 206, 92), outline=INK, width=3 * S)
ell([HX - 24, HY - 24, HX + 24, HY + 24], fill=(96, 104, 120), outline=INK, width=5 * S)
ell([HX - 9, HY - 9, HX + 9, HY + 9], fill=(70, 200, 220))
# twitch marks around the brush-hand
for ang in (-78, -44, 66, 96):
    a = math.radians(ang)
    x1, y1 = HX + 102 * math.cos(a), HY + 102 * math.sin(a)
    x2, y2 = HX + 124 * math.cos(a), HY + 124 * math.sin(a)
    line([(x1, y1), (x2, y2)], INK, 7)

# a bead of sweat flying off the vacuum
poly([(VX - 150, VY - 150), (VX - 128, VY - 104), (VX - 172, VY - 104)],
     fill=(110, 200, 240))
ell([VX - 174, VY - 122, VX - 126, VY - 86], fill=(110, 200, 240))
ell([VX - 162, VY - 114, VX - 148, VY - 100], fill=(210, 240, 255))

# ------------------------------------------------------------ the sock
# one lone sock standing its ground: upright leg, heel, toe planted
SX = 700
sock = [(SX - 46, 560), (SX + 52, 560), (SX + 46, 736),
        (SX + 118, 772), (SX + 136, 820), (SX + 118, 862),
        (SX - 34, 862), (SX - 58, 826), (SX - 44, 736)]
poly(sock, fill=(250, 246, 238), outline=INK)
line(sock + [sock[0]], INK, 7)
# stripes on the leg
for i, (yy, col) in enumerate([(584, (214, 70, 60)), (612, (240, 170, 60)),
                               (640, (70, 150, 190))]):
    poly([(SX - 45 + i, yy), (SX + 51 - i, yy), (SX + 50 - i, yy + 20),
          (SX - 44 + i, yy + 20)], fill=col)
# ribbed cuff
rrect([SX - 52, 540, SX + 58, 590], 12, fill=(214, 70, 60), outline=INK, width=5 * S)
for x in range(SX - 40, SX + 52, 14):
    line([(x, 546), (x, 584)], (176, 48, 42), 4)
# heel patch and toe cap
poly([(SX - 44, 742), (SX - 6, 756), (SX - 16, 824), (SX - 50, 828)],
     fill=(240, 170, 60))
arc([SX + 62, 772, SX + 144, 868], -80, 80, (214, 70, 60), 22)
# a darned patch with stitches on the foot: this sock has seen things
rrect([SX + 6, 786, SX + 50, 826], 6, fill=(150, 196, 150), outline=INK, width=3 * S)
for x in range(SX + 12, SX + 46, 11):
    line([(x, 788), (x + 6, 796)], INK, 3)
    line([(x, 816), (x + 6, 824)], INK, 3)

# defiant face, glaring left
for ex in (SX - 34, SX + 12):
    ell([ex, 656, ex + 38, 688], fill=(255, 255, 255), outline=INK, width=4 * S)
    ell([ex + 2, 664, ex + 18, 682], fill=INK)                           # pupils hard left
    line([(ex - 4, 648), (ex + 42, 660)], INK, 9)                        # brows slanted in
line([(SX - 18, 716), (SX + 26, 710)], INK, 7)                           # set jaw
line([(SX - 18, 716), (SX - 26, 706)], INK, 6)

# yarn arms crossed in defiance
line([(SX - 44, 700), (SX + 44, 748)], (214, 70, 60), 17)
line([(SX + 48, 700), (SX - 40, 750)], (190, 54, 48), 17)
ell([SX + 36, 738, SX + 62, 764], fill=(250, 246, 238), outline=INK, width=4 * S)
ell([SX - 56, 740, SX - 30, 766], fill=(250, 246, 238), outline=INK, width=4 * S)

# tiny bandana knot at the cuff, outlaw style, tails hanging down
poly([(SX + 54, 572), (SX + 80, 590), (SX + 62, 624), (SX + 52, 596)],
     fill=(70, 150, 190), outline=INK)
poly([(SX + 50, 586), (SX + 68, 606), (SX + 50, 634)], fill=(56, 128, 168), outline=INK)
ell([SX + 42, 556, SX + 68, 582], fill=(56, 128, 168), outline=INK, width=4 * S)

# ------------------------------------------------- tension between them
# staring-contest sight lines: two taut dashed glares meeting mid-rug
for y1, y2 in [(VY - 2, 664), (VY + 14, 680)]:
    x = VX + 168
    while x < SX - 86:
        t0 = (x - (VX + 168)) / ((SX - 64) - (VX + 168))
        t1 = (x + 18 - (VX + 168)) / ((SX - 64) - (VX + 168))
        line([(x, y1 + (y2 - y1) * t0), (x + 18, y1 + (y2 - y1) * t1)],
             (240, 170, 40, 210), 5)
        x += 34
# a crackle star where the glares collide
CX, CY = 592, 700
for ang in range(0, 360, 45):
    a = math.radians(ang)
    line([(CX + 8 * math.cos(a), CY + 8 * math.sin(a)),
          (CX + 26 * math.cos(a), CY + 26 * math.sin(a))], (240, 170, 40), 6)
# anger vein pop on the sock, steam puff on the vacuum
for ang in range(0, 360, 60):
    a = math.radians(ang)
    line([(SX + 66 + 12 * math.cos(a), 632 + 12 * math.sin(a)),
          (SX + 66 + 26 * math.cos(a), 632 + 26 * math.sin(a))], (214, 70, 60), 7)

# tumbleweed (a ball of yarn) rolling through the middle of the duel
TX, TY, TR = 512, 912, 52
ell([TX - TR, TY - TR, TX + TR, TY + TR], fill=(238, 208, 156, 160))
for k in range(9):
    a = k * math.pi / 4.5
    arc([TX - TR, TY - TR * 0.55, TX + TR, TY + TR * 0.55],
        math.degrees(a), math.degrees(a) + 200, (150, 108, 58), 7)
    arc([TX - TR * 0.55, TY - TR, TX + TR * 0.55, TY + TR],
        math.degrees(a) + 40, math.degrees(a) + 240, (170, 128, 74), 7)
arc([TX - TR, TY - TR, TX + TR, TY + TR], 0, 360, (150, 108, 58), 6)
line([(TX + TR - 4, TY + 18), (TX + TR + 44, TY + 34), (TX + TR + 78, TY + 26)],
     (196, 152, 96), 5)                                                  # loose strand
for dx in (-120, -84, -52):                                              # motion puffs
    ell([TX + dx - 22, TY + 16, TX + dx + 22, TY + 44], fill=(244, 226, 196, 170))

# dust puffs kicked up around both duelists' feet
for cx, cy, r in [(150, 880, 40), (206, 902, 30), (452, 896, 34), (486, 868, 24),
                  (622, 884, 30), (836, 880, 38), (884, 906, 26)]:
    ell([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=(246, 230, 202, 190))
    ell([cx - r * 0.6, cy - r * 0.75, cx + r * 0.6, cy + r * 0.3],
        fill=(250, 238, 216, 190))
# floating dust motes in the sunbeam
for _ in range(90):
    x, y = random.uniform(300, 724), random.uniform(240, 860)
    r = random.uniform(2, 5)
    ell([x - r, y - r, x + r, y + r], fill=(255, 240, 190, 150))

# soft vignette to focus the duel
vig = Image.new("L", (W * S, H * S), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-260 * S, -200 * S, (W + 260) * S, (H + 240) * S], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120 * S))
dark = Image.new("RGB", (W * S, H * S), (70, 40, 30))
img = Image.composite(img, dark, vig)

out = img.resize((W, H), Image.LANCZOS)
here = os.path.dirname(os.path.abspath(__file__))
out.save(os.path.join(here, "entry.png"), optimize=True)
if os.path.isdir("/output"):
    out.save("/output/entry.png", optimize=True)
print("wrote entry.png", out.size)
