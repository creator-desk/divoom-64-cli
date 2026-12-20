"""mid-autumn-moon: Mid-Autumn Moon, Days to Mark (15 September 2027, the Mid-Autumn Festival).

A full moon over a family courtyard on the night of the Mid-Autumn Festival. A tiled eave runs across the top
of the picture and plain round paper lanterns of differing sizes, pale gold and warm white, hang from it on
cords, glowing softly. Below the moon is the courtyard's
white wall with its dark tiled coping and evenly spaced piers, and sweet osmanthus in flower leans over it at
both ends. A grandfather stands behind a round stone table laid with a plate of mooncakes, a clay teapot and two
cups, and his grandchild stands beside it holding a rabbit lantern on a bamboo stick: a white paper rabbit with
a small red eye, pink-lined ears and two wheels, two thirds the height of the child's torso. On the face the moon rises just over the wall; the art version
raises it high into the space the clock takes, and hangs two more lanterns. No words or characters
anywhere.

The loop (48 frames at 200 ms, 9.6 s) is one small moment. The lantern rests on its wheels; the child lifts it
up high toward the moon, and it swings a little on its string and settles. While it is up the
grandfather lifts the teapot and pours a cup, and sets the pot down. Then the lantern
comes down to rest on its wheels again, so the loop joins where it began. The paper lanterns sway a pixel on
their cords all the while and glow steadily; nothing blinks.

Everyone is on one scale and at true proportions: the grandfather is 27 px high (his legs behind the table)
with a head of 5 rows, a sixth of his height; the child is 18 px with a head of 4 rows, about a fifth, and the
top of the child's head is level with his chest. The table is 10 px high. The heads have eyes and no mouths: at
this size a mouth pixel reads as a beard. The lantern rises in seven even steps, so no step moves much of the panel at once.

The moon's seas are two broad soft patches, upper left and centre, so they make no face or letter. Every
figure and the lantern change only on even frames, so every pose lasts two frames.

Frames are composed whole, fitted to one palette and calmed, then pressed into a still scene and one moving
layer. The checks, calm(), settle(), press() and the review views are copied from juneteenth.py by way of
last_swim.py (this series has no kit).
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'landscape'))
from night_kit import rgb, mix, contrast, fit_palette  # noqa: E402
from landkit import DESIGNS  # noqa: E402
from lib import render_frames  # noqa: E402
import paint_kit  # noqa: E402
from paint_kit import N, C, near_calm, finish  # noqa: E402

SLUG = 'mid-autumn-moon'
FRAMES = 48
SPEED = 200
META = {"title": "Mid-Autumn Moon", "category": "holiday",
        "description": "A child lifts a rabbit lantern to the full moon in a lantern-hung courtyard while grandpa "
                       "pours tea beside the mooncakes. #midautumnfestival #mooncake #pixelart"}

# Clock in warm cream, date in soft gold, on the deep night sky.
TEXT = ('#FFF4DC', '#FFD488')
MIN_TEXT_CONTRAST = 4.5
LUMA_RANGE = (45, 100)          # night, lamplit

# The comfort rule: no pixel brightens and dims faster than this; no pixel goes on, off and on
# again (each change >= FLICKER_DELTA luma) in under FLICKER_SECONDS; no more than FLASH_SHARE
# of the panel jumps 20 L* in one step.
MAX_HZ = 2.0
FLICKER_DELTA = 12
FLICKER_SECONDS = 0.5
FLASH_SHARE = 0.05

INK = '#1A1426'

# where things are in each version: the wall's coping (first row), the wall's foot, the moon (x, y, r),
# the hanging paper lanterns (column, length of cord, half width, half height, paper)
LAY = {
    False: {'cope': 40, 'foot': 49, 'moon': (27, 34, 6),
            'lanterns': [(4, 3, 3, 3, 'gold'), (59, 4, 2, 2, 'white')]},
    True: {'cope': 32, 'foot': 46, 'moon': (32, 16, 9),
           'lanterns': [(7, 8, 4, 4, 'gold'), (19, 2, 2, 2, 'white'), (45, 3, 3, 3, 'gold'), (57, 7, 3, 3, 'white')]},
}
GROUND = 61                     # the row everyone's feet and the table's foot stand on


def luma(c):
    r, g, b = rgb(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


def rect(f, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(f, x, y, c)


def lay(f, layer):
    for (x, y), c in layer.items():
        put(f, x, y, c)


def stamp(rows, pal, x0, y0, flip=False):
    """{(x, y): colour} of rows of letters with their top left at (x0, y0)."""
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch not in '. ':
                out[(x0 + i, y0 + j)] = pal[ch]
    return out


def line(points, c):
    """A one-pixel line through points."""
    out = {}
    for a, b in zip(points, points[1:]):
        n = max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)
        for i in range(n + 1):
            out[(round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n))] = c
    return out


def stroke(points, wide, tones):
    """A rounded limb through points, `wide` px across: tones (light, base, shade) from its upper
    left to its lower right. (From grandparents_kitchen.py.)"""
    out = {}
    r = wide / 2
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    for y in range(int(min(ys) - r - 1), int(max(ys) + r + 2)):
        for x in range(int(min(xs) - r - 1), int(max(xs) + r + 2)):
            best = None
            for (x0, y0), (x1, y1) in zip(points, points[1:] or points):
                ll = (x1 - x0) ** 2 + (y1 - y0) ** 2 or 1
                u = max(0, min(1, ((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ll))
                px, py = x0 + u * (x1 - x0), y0 + u * (y1 - y0)
                d = math.hypot(x - px, y - py)
                if best is None or d < best[0]:
                    best = (d, (x - px) * 0.5 + (y - py) * 0.85)
            if best[0] <= r:
                s = best[1] / r
                out[(x, y)] = tones[0] if s < -0.45 else tones[2] if s > 0.45 else tones[1]
    return out


def rimmed(layer, dark=INK):
    """The layer with a one-pixel dark outline round it."""
    out = dict(layer)
    for x, y in layer:
        for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if p not in layer:
                out[p] = dark
    return out


def glow(f, cx, cy, reach, colour, much, only=None):
    """Warm light mixed into what is near (cx, cy), in eighth steps, fading to nothing at `reach`."""
    for y in range(int(cy - reach), int(cy + reach) + 1):
        for x in range(int(cx - reach), int(cx + reach) + 1):
            d = math.hypot(x - cx, (y - cy) * 1.15) / reach
            if d < 1 and (x, y) in f and (only is None or (x, y) in only):
                t = round(much * (1 - d) ** 1.5 * 8) / 8
                if t > 0:
                    f[(x, y)] = mix(f[(x, y)], colour, t)


# ---- the story, in poses of two frames
#
# pose (k // 2): 0 quiet, the lantern resting on its wheels; 1-7 the child lifts it; 7-14 holds it high toward the
# moon while it swings and settles; 15-21 lowers it; 21-23 quiet again. While it is up, the grandfather reaches
# for the pot at 8, lifts it at 9, pours at 10-12, lifts it back at 13 and sets it down at 14.

LIFT = [0] + [i / 7 for i in range(1, 8)] + [1] * 7 + [i / 7 for i in range(6, -1, -1)] + [0, 0]
SWING = {8: 1, 9: 1, 10: 0, 11: -1, 12: -1}
GPA = 'rrrrrrrr' + 'a' + 'L' + 'ppp' + 'L' + 'a' + 'rrrrrrrrr'


# ---- the sky, the moon and the eave

SKY = {False: [(0, '#0E1234'), (24, '#151C46'), (34, '#1E2856'), (40, '#26305E')],
       True: [(0, '#0C1030'), (12, '#121A44'), (26, '#1C2452'), (32, '#242E5C')]}


def sky(y, art):
    stops = SKY[art]
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if y <= b:
            return mix(p, q, round((y - a) / (b - a) * 6) / 6).upper()
    return stops[-1][1]


MOON = ('#FBF5E2', '#F0E8D0', '#DDD2B8', '#D4CAB2')       # lit, body, sea, limb shade
SEAS = [(-0.38, -0.30, 0.36, 0.26, -0.5), (0.06, 0.10, 0.34, 0.24, 0.3)]   # broad soft patches: middle, radii, tilt


def moon(f, art):
    cx, cy, r = LAY[art]['moon']
    halo = r + (6 if art else 4)
    for y in range(int(cy - halo), int(cy + halo) + 1):
        for x in range(int(cx - halo), int(cx + halo) + 1):
            if (x, y) not in f:
                continue
            d = math.hypot(x - cx, y - cy)
            if d <= r + 0.35:
                u, v = (x - cx) / r, (y - cy) / r
                c = MOON[1]
                if u * -0.6 + v * -0.8 > 0.35 and d < r - 1.2:
                    c = MOON[0]
                for mx, my, rx, ry, tilt in SEAS:
                    a, b = u - mx, v - my
                    a, b = a * math.cos(tilt) + b * math.sin(tilt), -a * math.sin(tilt) + b * math.cos(tilt)
                    e = (a / rx) ** 2 + (b / ry) ** 2
                    if e < 0.55:
                        c = MOON[2]
                    elif e < 1.0 and c != MOON[2]:
                        c = mix(MOON[1], MOON[2], 0.5)
                if u * 0.6 + v * 0.8 > 0.78:
                    c = MOON[3]
                f[(x, y)] = c
            elif d < halo:
                t = round(0.30 * (1 - (d - r) / (halo - r)) ** 2 * 8) / 8
                if t > 0:
                    f[(x, y)] = mix(f[(x, y)], '#8C9AC8', t)


EAVE = {'t': '#20243A', 'T': '#2C3250', 'e': '#4A5274', 'E': '#626C90', 'b': '#6E2A2C', 'B': '#8A3A34', 'd': '#4C1C22'}
EAVE_ROWS = ['tttttttt',
             'TTTTTTTT',
             'tEEttEEt',
             'BBBBBBBB',
             'bbbbbbbb',
             'dddddddd']


def eave(f):
    """The veranda's eave across the top: tile undersides, round tile ends every four columns, a lacquered beam."""
    for y, row in enumerate(EAVE_ROWS):
        for x in range(N):
            put(f, x, y, EAVE[row[x % 8]])


# ---- the courtyard

WALL = ('#8C96B8', '#7A84A8', '#687296', '#566082')         # lit, base, shade, deep
COPE = ('#2A2E46', '#3A4062', '#525A80')
PAVE = ('#4A4458', '#544C60', '#3C3648', '#5E566A')
LEAF = ('#1A3230', '#24443C', '#2E5646')
BLOSSOM = ('#F0C050', '#D8A040')


def wall(f, art):
    top, foot = LAY[art]['cope'], LAY[art]['foot']
    for y in range(top + 3, foot + 1):
        for x in range(N):
            c = WALL[1] if y < foot - 1 else WALL[2]
            if (x - 8) % 16 in (0, 1, 2):                    # the piers, evenly spaced
                c = WALL[0] if (x - 8) % 16 == 0 else WALL[1] if (x - 8) % 16 == 1 else WALL[2]
            put(f, x, y, c)
        if y == top + 3:
            rect(f, 0, y, N - 1, y, WALL[3])                 # the coping's shadow on the wall
    rect(f, 0, top, N - 1, top, COPE[2])
    rect(f, 0, top + 1, N - 1, top + 1, COPE[1])
    rect(f, 0, top + 2, N - 1, top + 2, COPE[0])
    for x in range(N):                                       # the coping's tile ridges
        if x % 4 == 1:
            put(f, x, top, COPE[1])


def osmanthus(f, art):
    """Sweet osmanthus in flower, leaning over the wall at both ends: round dark crowns, small gold clusters."""
    top = LAY[art]['cope']
    blobs = [(4, top - 3, 6), (12, top - 1, 4), (60, top - 3, 6), (52, top - 1, 4)]
    crown = {}
    for cx, cy, r in blobs:
        for y in range(int(cy - r), top + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, (y - cy) * 1.1)
                if d <= r:
                    t = ((x - 32) / 32 * -0.3 + (y - cy) / r)
                    crown[(x, y)] = LEAF[2 if t < -0.55 else 1 if t < 0.25 else 0]
    for p, c in crown.items():
        if 0 <= p[0] < N and 0 <= p[1] < N:
            f[p] = c
    for x, y in ((2, -6), (6, -4), (9, -2), (13, -3), (3, -2), (61, -6), (57, -4), (54, -2), (50, -3), (60, -2)):
        if not art and x < 16:                           # none beside the grandfather's head on the face
            continue
        if (x, top + y) in crown:
            put(f, x, top + y, BLOSSOM[0])
            put(f, x + (1 if x < 32 else -1), top + y + 1, BLOSSOM[1])


def paving(f, art):
    foot = LAY[art]['foot']
    rows = []
    y, h = foot + 1, 2
    while y < N:
        rows.append((y, min(N - 1, y + h - 1)))
        y += h + 1
        h += 1
    for i, (a, b) in enumerate(rows):
        w = 6 + 3 * i
        off = (i % 2) * w // 2
        for y in range(a, b + 1):
            for x in range(N):
                c = PAVE[1] if (i + (x + off) // w) % 2 else PAVE[0]
                if (x + off) % w == 0:
                    c = PAVE[2]
                put(f, x, y, c)
        if b + 1 < N:
            rect(f, 0, b + 1, N - 1, b + 1, PAVE[2])


# ---- the hanging paper lanterns

PAPER = {'gold': ('#FFF2C4', '#F6D88E', '#E0B466', '#B88848'),       # glow, paper, rib, edge
         'white': ('#FFFAEC', '#FBEBCC', '#E6CCA4', '#BEA07C')}
CAP = '#5A3A2A'


def lantern_sway(i, k):
    """How far lantern i's body sits from under its hook, in whole pixels, changing on even frames only."""
    k = k // 2 * 2
    return int(round(1.0 * math.sin(2 * math.pi * (k / FRAMES + i * 0.31))))


def paper_lantern(cx, top, rx, ry, paper):
    """A plain round paper lantern: a dark cap above and below, the paper lit from inside, brightest a little up
    and left of the middle, with faint level ribs toward its edges. No tassel and no upright stripe, so nothing on
    it crosses."""
    g, base, rib, edge = PAPER[paper]
    out = {}
    cy = top + 1 + ry
    for x in range(cx - rx + 1, cx + rx):
        out[(x, top)] = CAP
        out[(x, cy + ry)] = CAP
    for y in range(top + 1, cy + ry):
        for x in range(cx - rx, cx + rx + 1):
            u, v = (x - cx) / (rx + 0.5), (y - cy) / (ry + 0.5)
            d = u * u + v * v
            if d > 1.0:
                continue
            c = edge if d > 0.78 else rib if d > 0.5 and (y - cy) % 2 else base
            if (u + 0.25) ** 2 + (v + 0.2) ** 2 < 0.22:
                c = g
            out[(x, y)] = c
    return out, cy


def lanterns(f, k, art):
    for i, (x, cord, rx, ry, paper) in enumerate(LAY[art]['lanterns']):
        dx = lantern_sway(i, k)
        top = 6 + cord
        cx = x + dx
        body, cy = paper_lantern(cx, top, rx, ry, paper)
        near = None if art else {q for q in f if not quiet(*q)}
        glow(f, cx, cy, rx + ry + 4, '#FFD890', 0.30, near)
        lay(f, line([(x, 6), (cx, top - 1)], '#2A1E2A'))
        lay(f, body)


# ---- the table, the mooncakes and the tea

STONE = ('#B4B0C0', '#9894A8', '#7A768C', '#5C586E')
CAKE_PAL = {'L': '#E8B060', 'm': '#C08040', 'M': '#D89C54', 'D': '#A0602C', 'd': '#7C4422'}
CAKE = ['.LL.',
        'LmML',
        'DdDd',
        '.dd.']
PLATE = ('#C4DCD0', '#90B4A8')
POT_PAL = {'o': '#9C4A34', 'O': '#B86048', 'd': '#6C3024', 'k': '#4A2018', 'h': '#D88068'}
POT = {'up': ['..dd...',
              '.dOOd.o',
              'kOhOOoo',
              'kOOOOd.',
              '.dood..'],
       'tilt': ['.dd....',
                'dOOd...',
                'kOhOd..',
                'kOOOOd.',
                '.dooodo',
                '......o']}
CUP_PAL = {'w': '#F2EEE2', 'W': '#C8C2B4', 'b': '#5A84B4'}
CUP = ['wwb', 'wWW']
TABLE_X, TABLE_TOP = 22, 52          # the table's middle and its top's first row
CUPS = (27, 30)
POT_AT = (20, TABLE_TOP - 5)


def table(f):
    cx, top = TABLE_X, TABLE_TOP
    for y in range(top, top + 4):                        # the round top seen from a little above
        half = {0: 9, 1: 10, 2: 10, 3: 9}[y - top]
        for x in range(cx - half, cx + half + 1):
            put(f, x, y, STONE[0] if y < top + 2 else STONE[2])
        put(f, cx - half, y, STONE[1] if y < top + 2 else STONE[3])
        put(f, cx + half, y, STONE[2] if y < top + 2 else STONE[3])
    for y in range(top + 4, GROUND + 1):                 # the drum
        half = 3 if y < GROUND - 1 else 5
        for x in range(cx - half, cx + half + 1):
            put(f, x, y, STONE[1] if x < cx - 1 else STONE[2] if x < cx + 2 else STONE[3])
    rect(f, cx - 9, top - 1, cx + 9, top - 1, INK)
    for x in (cx - 10, cx + 10):
        put(f, x, top, INK)
    for x in (cx - 11, cx + 11):
        for y in (top + 1, top + 2):
            put(f, x, y, INK)


def cakes(f):
    for x in range(12, 21):
        put(f, x, TABLE_TOP + 1, PLATE[1])
    for x in range(13, 20):
        put(f, x, TABLE_TOP, PLATE[0])
    for x0, y0 in ((14, TABLE_TOP - 6), (12, TABLE_TOP - 4), (16, TABLE_TOP - 4)):     # one behind, two in front
        lay(f, rimmed(stamp(CAKE, CAKE_PAL, x0, y0), '#4A2418'))


def cups(f):
    for x in CUPS:
        lay(f, stamp(CUP, CUP_PAL, x, TABLE_TOP - 1))


# ---- the people

SKIN = {'gpa': ('#E4B490', '#CC9874', '#A87454', '#7A4E38'), 'kid': ('#C89068', '#AE7650', '#8A5838', '#5C3826')}
HAIR = {'gpa': ('#C8C5CC', '#9E9AA6', '#5E5C70'), 'kid': ('#6A4C4C', '#4A3236', '#1E1218')}
CARDIGAN = ('#6E9A78', '#527C60', '#3C5E4A')
JUMPER = ('#84B4EC', '#5C90D4', '#4470B0')
TROUSERS = ('#4A4C70', '#363856', '#262840')
STICK = ('#D8BC78', '#A8904C')
EYE = {'gpa': '#1A0C14'}
HAIR_RIM = '#3E3C46'    # a dark grey edge round the grandfather's hair: near-black above a white bar read as a cap

# Heads at true proportions: the grandfather's about a sixth of his height (5 of 27 rows), the child's about a
# fifth (4 of 18). No mouths at this size: a mouth pixel this low reads as a beard.
HEAD = {
    'gpa': [".hHHh.",              # a grey-white cap following the skull, grey at the temples
            "hSSSSh",
            "SsssSd",
            "SsssSd",
            ".sssd."],
    'kid': [".hHh.",
            "HSSSh",
            "SsSsS",
            ".ssd."],
}
EYES = {'gpa': ((1, 4), 2), 'kid': ((), 2)}          # the eyes' columns and row. The child has none: on his
# darker skin two eyes, black or dark brown, read at 1x and 2x as one band across the face, like sunglasses


def head(who, x, y):
    """A small head with its top left at (x, y)."""
    s, hr = SKIN[who], HAIR[who]
    pal = {'H': hr[0], 'h': hr[1], 'S': s[0], 's': s[1], 'd': s[2]}
    out = stamp(HEAD[who], pal, x, y)
    cols, row = EYES[who]
    for e in cols:
        out[(x + e, y + row)] = EYE[who]
    return out


def torso(cx, top, rows, half, tones, opening=None):
    """Shoulders and body from row `top`: lit on the left, shaded on the right, a darker line down the
    middle (a cardigan's opening) if asked."""
    out = {}
    for j in range(rows):
        w = half - (1 if j == 0 else 0)
        for x in range(cx - w, cx + w + 1):
            c = tones[0] if x == cx - w else tones[2] if x >= cx + w - 1 else tones[1]
            out[(x, top + j)] = c
        if opening:
            out[(cx, top + j)] = opening
    return out


def fist(at, tones, small=False):
    """A hand: three by two pixels (two by two for the child), lit at the top left. A round stroke this small
    comes out as a plus."""
    x, y = at
    if small:
        return {(x, y): tones[0], (x + 1, y): tones[1], (x, y + 1): tones[1], (x + 1, y + 1): tones[2]}
    return {(x - 1, y): tones[0], (x, y): tones[0], (x + 1, y): tones[1],
            (x - 1, y + 1): tones[1], (x, y + 1): tones[1], (x + 1, y + 1): tones[2]}


def limb(points, sleeve, hand, wide=2.4):
    out = {}
    for a, b in zip(points, points[1:]):
        out.update(stroke([a, b], wide, sleeve))
    out.update(fist(points[-1], hand))
    return out


GPA_X, GPA_TOP = 15, 35        # his middle column and the top of his head: 27 px tall, his legs behind the table


def grandpa(pose, p):
    """The grandfather standing behind the stone table: head, neck, cardigan and arms; returns (body layers, arms,
    where the teapot is and which way it leans)."""
    cx, top = GPA_X, GPA_TOP
    neck = top + 5
    body = torso(cx, neck + 1, TABLE_TOP - neck - 1, 4, CARDIGAN, '#2E4A3A')
    body[(cx, neck)] = SKIN['gpa'][1]
    body[(cx - 1, neck)] = SKIN['gpa'][1]
    body[(cx, neck + 1)] = '#EEE6D4'
    body[(cx - 1, neck + 1)] = '#EEE6D4'
    sl, sr = (cx - 4, neck + 2), (cx + 3, neck + 2)
    pot = ('up', POT_AT)
    rest_l = [sl, (cx - 5, neck + 6), (cx - 6, TABLE_TOP - 2)]          # at his side, clear of the plate
    if pose in 'ru':
        arms = [rest_l, [sr, (cx + 4, neck + 6), (POT_AT[0], TABLE_TOP - 2)]]   # by the pot's handle
    elif pose == 'a':
        arms = [rest_l, [sr, (cx + 4, neck + 6), (POT_AT[0] + 1, POT_AT[1] + 3)]]
    elif pose == 'L':
        arms = [rest_l, [sr, (cx + 4, neck + 5), (POT_AT[0] + 1, POT_AT[1])]]
        pot = ('up', (POT_AT[0] + 1, POT_AT[1] - 3))
    else:                                                # pouring
        arms = [rest_l, [sr, (cx + 4, neck + 5), (POT_AT[0] + 2, POT_AT[1] - 1)]]
        pot = ('tilt', (POT_AT[0] + 2, POT_AT[1] - 4))
    back = {}
    for a in arms:
        back.update(limb(a, CARDIGAN, SKIN['gpa'][:3], wide=2.0))
    hd = head('gpa', cx - 3, top)
    hair = {q for q, c in hd.items() if c in HAIR['gpa']}
    rim = {q: (HAIR_RIM if any((q[0] + a, q[1] + b) in hair for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) else c)
           if q not in hd else c for q, c in rimmed(hd).items()}
    return [rimmed(body), rim], rimmed(back), pot


KID_BODY = [".yyyyY.",
            "yyyyyyY",
            "yyyyyyY",
            "yyyyyYY",
            "yyyyyYY",
            ".yyyyY.",
            ".bbbbB.",
            ".bbbbB.",
            ".bb.bB.",
            ".bb.bB.",
            ".bb.bB.",
            ".bb.bB.",
            ".ss.sd.",
            "rrR.rrR"]
KID_PAL = {'y': JUMPER[1], 'Y': JUMPER[2], 'b': TROUSERS[1], 'B': TROUSERS[2], 's': SKIN['kid'][1],
           'd': SKIN['kid'][2], 'r': '#E8E4DC', 'R': '#A8A0A0'}
KID_X = 54
KID_TOP = GROUND - 17           # 18 px tall: the top of the child's head is level with the grandfather's chest


def kid(pose, p):
    """The grandchild, middle at column KID_X, feet on GROUND, the lantern lifted `pose` of the way (0..1).
    Returns (layers, arms, hand, stick tip)."""
    x, top = KID_X, KID_TOP
    body = stamp(KID_BODY, KID_PAL, x - 3, top + 4)
    sl, sr = (x - 3, top + 5), (x + 3, top + 5)
    right = [sr, (x + 4, top + 8), (x + 4, top + 10)]
    low = ((x - 4, top + 8), (x - 5, top + 10), (x - 14, top + 8))
    high = ((x - 5, top + 2), (x - 5, top - 2), (x - 11, top - 13))
    elbow, hand, tip = [(round(a[0] + (b[0] - a[0]) * pose), round(a[1] + (b[1] - a[1]) * pose)) for a, b in zip(low, high)]
    rest = GROUND - len(RABBIT) + 1 + RABBIT_HOOK[1] - 1
    if pose == 0:
        tip = (tip[0], rest)
    elif pose < 1:                                       # the lantern rises evenly from where it rests
        tip = (tip[0], int(math.floor(rest + (high[2][1] - rest) * pose + 0.5)))
    left = [sl, elbow, hand]
    back = {}
    for a in (left, right):
        back.update(stroke(a, 1.6, JUMPER))               # long sleeves on an autumn night
        back.update(fist(a[-1], SKIN['kid'][:3], small=True))
    layers = [rimmed(body), rimmed(head('kid', x - 2, top))]
    arms_layer = {q: c for q, c in rimmed(back, '#28305A').items() if q in back or q not in body}   # edged in the
    # jumper's own dark where it meets the body's outline: a black edge there made a small dark plus
    return layers, arms_layer, left[-1], tip


# ---- the rabbit lantern

RABBIT_PAL = {'W': '#FFFBF0', 'w': '#F6EAD8', 's': '#DCC8B8', 'n': '#F4A0AC', 'e': '#D8283C', 'r': '#E04850',
              'k': '#3A2A30', 'h': '#9A8A80', 'o': '#C8B4A8'}
RABBIT = ['...wn.....',
          '..wn.wn...',
          '.wwwwwo...',
          'wewWWWwww.',
          'nwWWWWWWWw',
          '.wWWWWWWws',
          '..rrrrrr..',
          '.kk...kk..',
          '.kk...kk..']
RABBIT_HOOK = (6, 2)              # where its string is tied, in the sprite


def rabbit(tip, dx=0):
    """The rabbit lantern hanging on a short string from the stick's tip (dx swings it), or resting on its
    wheels on the ground when the stick is low."""
    hx, hy = RABBIT_HOOK
    x0, y0 = tip[0] + dx - hx, min(GROUND - len(RABBIT) + 1, tip[1] + 3 - hy)
    out = line([tip, (tip[0] + dx, y0 + hy - 1)], '#3A2A30')
    out.update(stamp(RABBIT, RABBIT_PAL, x0, y0))
    return out, (x0 + 5, y0 + 4)


# ---- the picture

_STILL = {}


def still(art):
    if art not in _STILL:
        f = {(x, y): sky(y, art) for y in range(N) for x in range(N)}
        moon(f, art)
        osmanthus(f, art)
        wall(f, art)
        paving(f, art)
        eave(f)
        _STILL[art] = f
    return _STILL[art]


def picture(k, art):
    k = k // 2 * 2
    p = k // 2
    f = dict(still(art))
    lanterns(f, k, art)
    layers, arms, pot = grandpa(GPA[p], p)
    for layer in layers:
        lay(f, layer)
    table(f)
    cakes(f)
    cups(f)
    kind, (px, py) = pot
    lay(f, rimmed(stamp(POT[kind], POT_PAL, px, py)))
    if kind == 'tilt':
        lay(f, line([(px + 7, py + 6), (CUPS[0] + 1, TABLE_TOP - 2)], '#C88A50'))   # it arcs out a little
    lay(f, arms)
    kl, karms, hand, tip = kid(LIFT[p], p)
    hang, light = rabbit(tip, SWING.get(p, 0))
    glow(f, light[0], light[1], 9, '#FFD890', 0.26)
    lay(f, line([hand, tip], STICK[0]))
    for layer in kl:
        lay(f, layer)
    lay(f, karms)
    lay(f, rimmed(hang, '#2A1E26'))
    lay(f, hang)
    unplus(f, (0, 28, N - 1, N - 1))
    return {q: c.upper() for q, c in f.items()}


def unplus(f, box, rounds=3):
    """Where outlines meet, a pixel and its four neighbours can come out all darker (or all lighter) than its four
    diagonals: a small plus at 1x. The middle pixel takes the colour of its nearest diagonal in brightness, which
    breaks it. Only figures and the lantern meet like this; the still scene has none."""
    x0, y0, x1, y1 = box
    for _ in range(rounds):
        changed = 0
        for y in range(y0 + 1, y1):
            for x in range(x0 + 1, x1):
                c = [f[(x, y)]] + [f[(x + i, y + j)] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                d = [f[(x + i, y + j)] for i, j in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
                lc, ld = [luma(q) for q in c], [luma(q) for q in d]
                if max(lc) < min(ld) - 12:
                    f[(x, y)] = d[ld.index(min(ld))]
                    changed += 1
                elif min(lc) > max(ld) + 12:
                    f[(x, y)] = d[ld.index(max(ld))]
                    changed += 1
        if not changed:
            break


def quiet(x, y):
    """The face's unchanging space: the clock's, and everything above row 28 between the side columns."""
    return near_calm(x, y) or (10 <= x <= 54 and y < 28)


def frames_of(art):
    out = []
    first = picture(0, art)
    for k in range(FRAMES):
        f = picture(k, art)
        if not art:
            moved_ = [p for p, c in f.items() if quiet(*p) and c != first[p]]
            assert not moved_, (k, moved_[:6])
        out.append(f)
    return out


def calm(frames, step=6):
    """Where a pixel would turn lighter, darker and lighter again (or the other way) in three
    frames running, by `step` luma or more each time, one of them takes the colour it has a
    frame before or after, or a neighbour's: the choice that looks most like the pixels round it,
    so that no stray dot is left. (From juneteenth.py.)"""
    n, held = len(frames), 0

    def alike(k, p, c):
        here = rgb(c)
        near = [frames[k].get((p[0] + i, p[1] + j)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
        return sum(sum(abs(a - b) for a, b in zip(here, rgb(q))) < 70 for q in near if q)

    def bad(seq):
        lum = [luma(c) for c in seq]
        turn = [lum[(k + 1) % n] - lum[k] for k in range(n)]
        return [k for k in range(n) if min(abs(turn[(k + i) % n]) for i in range(3)) >= step
                and turn[k] * turn[(k + 1) % n] < 0 and turn[(k + 1) % n] * turn[(k + 2) % n] < 0]
    for p in frames[0]:
        for _ in range(12):
            seq = [f[p] for f in frames]
            now = bad(seq)
            if not now:
                break
            k = now[0]
            best = None
            for to in range(4):
                a = (k + to) % n
                beside = [frames[a].get((p[0] + i, p[1] + j)) for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1))]
                for c in [seq[(a - 1) % n], seq[(a + 1) % n]] + [q for q in beside if q]:
                    trial = seq[:a] + [c] + seq[a + 1:]
                    score = (-len(bad(trial)), alike(a, p, c) - alike(a, p, seq[a]))
                    if c != seq[a] and (best is None or score > best[0]):
                        best = (score, a, c)
            frames[best[1]][p] = best[2]
            held += 1
    return held


def settle(frames, swing=8.0):
    """Where a pixel would brighten twice, or go on, off and on, within FLICKER_SECONDS, a frame there keeps the
    colour of the one before or after: the change that leaves the fewest such places. Returns how many.
    (From juneteenth.py.)"""
    n, held = len(frames), 0
    L = lightness([np.array([[rgb(f[(x, y)]) for x in range(N)] for y in range(N)]) for f in frames])

    def close(li):
        pk, i0 = _peaks(li, swing), int(np.argmin(li))
        return [(a + i0) % n for a, b in zip(pk, pk[1:] + pk[:1]) if len(pk) > 1 and (b - a) % n * SPEED < 1000 / MAX_HZ]

    def alike(k, x, y, c):
        near = [frames[k].get((x + i, y + j)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
        return sum(sum(abs(a - b) for a, b in zip(rgb(c), rgb(q))) < 70 for q in near if q)

    def quick(seq):
        d = [luma(seq[(k + 1) % n]) - luma(seq[k]) for k in range(n)]
        s = [0 if abs(v) < FLICKER_DELTA - 1 else 1 if v > 0 else -1 for v in d]
        return [k for k in range(n) if s[k] and s[(k + 1) % n] == -s[k] and s[(k + 2) % n] == s[k]]
    for y in range(N):
        for x in range(N):
            for _ in range(10):
                seq, li = [f[(x, y)] for f in frames], L[:, y, x]
                at = close(li) + quick(seq)
                if not at:
                    break
                best = None
                for t in range(at[0] - 2, at[0] + 5):
                    for by in (t - 1, t + 1):
                        t_, by_ = t % n, by % n
                        if seq[t_] == seq[by_]:
                            continue
                        new, nl = list(seq), li.copy()
                        new[t_], nl[t_] = seq[by_], li[by_]
                        score = (len(close(nl)) + len(quick(new)), alike(t_, x, y, seq[t_]) - alike(t_, x, y, seq[by_]),
                                 abs(li[t_] - li[by_]))
                        if best is None or score < best[0]:
                            best = (score, t_, by_)
                if best is None:
                    break
                _, t_, by_ = best
                frames[t_][(x, y)] = seq[by_]
                L[t_, y, x] = li[by_]
                held += 1
    return held


_FITTED = {}


def all_frames():
    """Both versions' frames, fitted to one set of colours and then calmed, in that order."""
    if not _FITTED:
        for art in (False, True):
            _FITTED[art] = frames_of(art)
        fit_palette(_FITTED[False] + _FITTED[True], 236, keep={sky(y, False).upper() for y in range(30)} | set(TEXT))
        for art, frames in _FITTED.items():
            print('art' if art else 'face', 'pixels held back:', calm(frames, 12), '+', settle(frames))
    return _FITTED


# ---- composed frames into a version (from last_swim.py, after juneteenth.py)

def still_and_moving(frames):
    keys = set().union(*frames)
    st = {p: frames[0][p] for p in keys if all(p in f and f[p] == frames[0][p] for f in frames)}
    moving = [{p: c for p, c in f.items() if p not in st} for f in frames]
    return st, moving


def press(v, frames, name='motion', role='anim'):
    """Pixels the same in every frame go into the still scene as fixed colours, the ones that
    change into one layer `name`. On the face nothing is printed in the clock's space, and a
    changing pixel beside it (paint_kit.near_calm) is refused."""
    st, moving = still_and_moving(frames)
    for (x, y), c in st.items():
        if v.free(x, y):
            v.base.put(x, y, C(c))
    if not v.art:
        near = sorted({p for f in moving for p in f if near_calm(*p)})
        if near:
            raise ValueError(f'{name}: {len(near)} pixels change beside the clock on the face, e.g. {near[:6]}')
    if any(moving):
        v.anim(name, moving, role=role, lit=False)
    return st, moving


def paint(v):
    """The face's backdrop is its first frame over the whole panel (the clock's space shows only that sky); everything
    else is pressed over it. The art version has no backdrop."""
    frames = all_frames()[v.art]
    if not v.art:
        for p, c in frames[0].items():
            if paint_kit.in_calm(*p):
                assert all(f[p] == c for f in frames), p
            v.back.put(*p, C(c))
    press(v, frames, name='moonlit')


# ---- checks (from last_swim.py, after juneteenth.py)

def lightness(frames):
    a = np.stack(frames).astype(float) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    y = lin @ np.array([0.2126, 0.7152, 0.0722])
    f = np.where(y > 216 / 24389, np.cbrt(y), (24389 / 27 * y + 16) / 116)
    return 116 * f - 16


def _peaks(seq, swing):
    n = len(seq)
    if seq.max() - seq.min() < swing:
        return []
    i0 = int(np.argmin(seq))
    peaks = []
    rising, ext, ext_s = True, seq[i0], 0
    for s in range(1, n + 1):
        val = seq[(i0 + s) % n]
        if rising:
            if val > ext:
                ext, ext_s = val, s
            elif val < ext - swing:
                peaks.append(ext_s)
                rising, ext, ext_s = False, val, s
        else:
            if val < ext:
                ext, ext_s = val, s
            elif val > ext + swing:
                rising, ext, ext_s = True, val, s
    return peaks


def blink_report(scene, frames, swing=8.0):
    """How fast the pixels blink (one over the shortest time between two peaks of `swing` L*),
    how many are over MAX_HZ, and the biggest share of the panel that jumps 20 L* in a step."""
    n = len(frames)
    step = scene.get('speed_ms', 150) / 1000.0
    L = lightness(frames)
    rates = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            pk = _peaks(L[:, y, x], swing)
            if len(pk) >= 2:
                gaps = [b - a for a, b in zip(pk, pk[1:])] + [n - pk[-1] + pk[0]]
                rates[y, x] = 1.0 / (min(gaps) * step)
            elif pk:
                rates[y, x] = 1.0 / (n * step)
    jumps = [float((np.abs(L[(k + 1) % n] - L[k]) >= 20).mean()) for k in range(n)]
    changes = [float(np.any(frames[(k + 1) % n] != frames[k], axis=2).mean()) for k in range(n)]
    y, x = np.unravel_index(int(np.argmax(rates)), rates.shape)
    return {'fastest_hz': float(rates[y, x]), 'where': (int(x), int(y)) if rates[y, x] else None,
            'over': int((rates > MAX_HZ + 1e-9).sum()), 'flash': max(jumps), 'step': max(changes)}


def flicker_report(scene, frames, delta=FLICKER_DELTA, seconds=FLICKER_SECONDS):
    """The library's flicker.py rule: every pixel whose luma goes on, off and on again, each
    change at least `delta`, in under `seconds`, round the loop. Empty is a pass."""
    dt = scene.get('speed_ms', 150) / 1000.0
    lum_ = [0.299 * f[..., 0].astype(float) + 0.587 * f[..., 1] + 0.114 * f[..., 2] for f in frames]
    n = len(lum_)
    steps = np.stack([lum_[(k + 1) % n] - lum_[k] for k in range(n)])
    out = {}
    ys, xs = np.nonzero(np.abs(steps).max(axis=0) >= delta)
    for y, x in zip(ys, xs):
        turns = []
        for k in range(n):
            d = steps[k, y, x]
            if abs(d) >= delta and (not turns or turns[-1][1] != np.sign(d)):
                turns.append((k, np.sign(d)))
        if len(turns) >= 2 and turns[0][1] == turns[-1][1]:
            turns = turns[1:]
        if len(turns) < 3:
            continue
        ks = [k for k, _ in turns] + [k + n for k, _ in turns]
        best = min((ks[i + 2] - ks[i]) * dt for i in range(len(turns)))
        if best < seconds:
            out[(int(x), int(y))] = best
    return out


def text_contrast(text=TEXT):
    """The clock's and the date's least contrast with the sky in their own rows."""
    f = all_frames()[False][0]
    return tuple(min(contrast(rgb(c), rgb(f[(x, y)])) for y in rows for x in range(12, 53))
                 for c, rows in zip(text, (range(5, 18), range(17, 25))))


def build(n=FRAMES, speed_ms=SPEED):
    bg = sky(0, False)
    path, problems, code = paint_kit.build(SLUG, paint, META, TEXT, bg, n=n, speed_ms=speed_ms)
    found = []
    cl, dt = text_contrast()
    print(f'text on the sky: clock {TEXT[0]} {cl:.2f}:1, date {TEXT[1]} {dt:.2f}:1')
    if min(cl, dt) < MIN_TEXT_CONTRAST:
        found.append(f'text contrast {min(cl, dt):.2f}:1 under {MIN_TEXT_CONTRAST}:1')
    for name, rel in (('face', 'scene.json'), ('art', os.path.join('art', 'scene.json'))):
        with open(os.path.join(DESIGNS, SLUG, rel)) as fh:
            sc = json.load(fh)
        fr = render_frames(dict(sc, device_text=[]))
        mean = float(np.mean(0.299 * fr[0][..., 0] + 0.587 * fr[0][..., 1] + 0.114 * fr[0][..., 2]))
        print(f'{name} frame 0 mean luma {mean:.1f}')
        if not LUMA_RANGE[0] <= mean <= LUMA_RANGE[1]:
            found.append(f'{name}: frame 0 mean luma {mean:.0f} outside {LUMA_RANGE[0]}-{LUMA_RANGE[1]}')
        r = blink_report(sc, fr)
        print(f"{name} blinks: fastest {r['fastest_hz']:.2f} Hz at {r['where']}, {r['over']} px over {MAX_HZ:g} Hz; "
              f"biggest step {100 * r['step']:.1f}% of the panel changes, {100 * r['flash']:.1f}% jumps 20 L*")
        if r['over']:
            found.append(f"{name}: {r['over']} px blink faster than {MAX_HZ:g} Hz")
        if r['flash'] > FLASH_SHARE:
            found.append(f"{name}: {100 * r['flash']:.0f}% of the panel jumps in one step (a flash)")
        fl = flicker_report(sc, fr)
        if fl:
            worst = min(fl, key=fl.get)
            found.append(f'{name}: {len(fl)} px flicker on-off-on in under {FLICKER_SECONDS:g} s, worst {worst}')
        print(f'{name} flicker:', f'{len(fl)} px' if fl else 'none')
    print('mid-autumn checks:', found or 'clean')
    return path, problems + found, code


# ---- review views (from last_swim.py, after juneteenth.py)

def _frames(version):
    rel = 'scene.json' if version == 'face' else os.path.join('art', 'scene.json')
    with open(os.path.join(DESIGNS, SLUG, rel)) as fh:
        return render_frames(json.load(fh))


def _label(im, text, x, y):
    ImageDraw.Draw(im).text((x, y), text, fill=(200, 200, 200))


def key_frames(keys, version='face', scale=8, name=None, frames=None):
    """The listed frames at `scale`, four to a row, numbered, as zoom-moments-<version>.png."""
    fr = frames or _frames(version)
    side = N * scale
    sheet = Image.new('RGB', (4 * (side + 8) - 8, -(-len(keys) // 4) * (side + 16)), (36, 36, 36))
    for i, k in enumerate(keys):
        im = Image.fromarray(fr[k % len(fr)].astype('uint8')).resize((side, side), Image.NEAREST)
        x, y = i % 4 * (side + 8), i // 4 * (side + 16)
        sheet.paste(im, (x, y + 16))
        _label(sheet, f'{version} frame {k % len(fr)}', x + 2, y + 2)
    out = os.path.join(DESIGNS, SLUG, name or f'zoom-moments-{version}.png')
    sheet.save(out)
    return out


def seam_view(version='face', scale=8):
    fr = _frames(version)
    n = len(fr)
    return key_frames([n - 2, n - 1, 0, 1], version, scale, f'seam-{version}.png', fr)


def panel_view(frames=(0, 20)):
    """The face and the art version at 1x and 2x on a dark ground."""
    face, art = _frames('face'), _frames('art')
    rows = len(frames)
    w = 2 * (N + 16) + 2 * (2 * N + 16) + 16
    sheet = Image.new('RGB', (w, rows * (2 * N + 24) + 24), (24, 24, 24))
    for r, k in enumerate(frames):
        x, top = 16, 24 + r * (2 * N + 24)
        for scale in (1, 2):
            for im in (face[k], art[k]):
                sheet.paste(Image.fromarray(im.astype('uint8')).resize((N * scale, N * scale), Image.NEAREST), (x, top))
                x += N * scale + 16
        _label(sheet, f'frame {k}', 16, top - 12)
    _label(sheet, '1x face, art   2x face, art', 16, 2)
    out = os.path.join(DESIGNS, SLUG, 'panel.png')
    sheet.save(out)
    return out


def crop_view(box, frames, version='face', scale=8, name=None):
    fr = _frames(version)
    x0, y0, x1, y1 = box
    w, h = (x1 - x0 + 1) * scale, (y1 - y0 + 1) * scale
    sheet = Image.new('RGB', (len(frames) * (w + 8) - 8, h + 16), (36, 36, 36))
    for i, k in enumerate(frames):
        crop = Image.fromarray(fr[k % len(fr)][y0:y1 + 1, x0:x1 + 1].astype('uint8'))
        sheet.paste(crop.resize((w, h), Image.NEAREST), (i * (w + 8), 16))
        _label(sheet, f'{version} {k % len(fr)}', i * (w + 8) + 2, 2)
    out = os.path.join(DESIGNS, SLUG, name or f'crop-{version}.png')
    sheet.save(out)
    return out


def every_frame(version='face', scale=3, across=8):
    fr = _frames(version)
    side = N * scale + 4
    sheet = Image.new('RGB', (across * side, -(-len(fr) // across) * (side + 12)), (36, 36, 36))
    for k, im in enumerate(fr):
        x, y = k % across * side, k // across * (side + 12)
        sheet.paste(Image.fromarray(im.astype('uint8')).resize((N * scale, N * scale), Image.NEAREST), (x, y + 12))
        _label(sheet, str(k), x + 2, y)
    out = os.path.join(DESIGNS, SLUG, f'frames-{version}.png')
    sheet.save(out)
    return out


KEYS = (0, 8, 10, 14, 18, 22, 28, 32)


def review():
    out = [key_frames(KEYS, 'face'), key_frames(KEYS, 'art'), seam_view('face'), seam_view('art'),
           every_frame('face'), every_frame('art'), panel_view((0, 18, 28))]
    print('review:', ', '.join(out))
    return out


if __name__ == '__main__':
    _, problems, code = build()
    review()
    finish(problems, code)
