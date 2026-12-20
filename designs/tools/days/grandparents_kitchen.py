"""grandparents-kitchen: Grandparents' Kitchen, Days to Mark (12 September 2027, Grandparents Day in the US).

A grandmother's kitchen late on a September afternoon. A cream range with a glowing oven window stands
between a mint fridge, its door hung with small coloured photographs, and a wooden counter dusted with
flour, a rolling pin and the flour sack beside it. An old box radio plays on a shelf. The grandmother, in
a sage cardigan and red oven mitts, waits by the oven; her grandchild stands at the counter beside a pie
that has already cooled. The art version adds the window over the counter, gold with the low sun, and
the cupboard over the range.

The loop (48 frames at 200 ms, 9.6 s) is one bake. The child lifts the cooled pie and carries it out of
the picture to the table; the grandmother opens the oven, lifts the next pie out with her mitts, turns
and sets it where the first one stood, and closes the door. The child comes back, leans in to smell it,
and the two of them smile at each other while the steam rises and thins. The oven window glows from
the first frame, so the loop joins honestly: one pie leaves as the next comes out.

The figures are built from heads in letters and limbs in shaded strokes, with one dark outline round
each. They, the door and the pies change only on even frames, so every pose lasts two frames. The
steam is soft puffs mixed into what is behind them, each brightening once and fading once.

Frames are composed whole, fitted to one palette and calmed, then pressed into a still scene and one
moving layer. The checks, calm(), settle(), press() and the review views are copied from juneteenth.py
(this series has no kit).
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

SLUG = 'grandparents-kitchen'
FRAMES = 48
SPEED = 200
META = {"title": "Grandparents' Kitchen", "category": "holiday",
        "description": "A grandmother lifts a pie out of the oven in her warm kitchen while her grandchild leans in "
                       "to smell it, the radio playing. #grandparentsday #baking #pixelart"}

# Clock in warm cream, date in soft apricot, on the kitchen's shaded wall.
TEXT = ('#FFF0D4', '#FFC890')
MIN_TEXT_CONTRAST = 4.5
LUMA_RANGE = (45, 100)          # a lamplit or late-afternoon room

# The comfort rule: no pixel brightens and dims faster than this; no pixel goes on, off and on
# again (each change >= FLICKER_DELTA luma) in under FLICKER_SECONDS; no more than FLASH_SHARE
# of the panel jumps 20 L* in one step.
MAX_HZ = 2.0
FLICKER_DELTA = 12
FLICKER_SECONDS = 0.5
FLASH_SHARE = 0.05

INK = '#2A1824'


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


def stroke(points, wide, tones):
    """A rounded limb through points, `wide` px across: tones (light, base, shade) from its upper
    left to its lower right. (From fathers_day.py.)"""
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


# ---- the story, in poses of two frames
#
# pose (k // 2): 0-2 quiet; 3 the child takes hold of the cooled pie; 4-6 steps down and carries it out to
# the right while the grandmother opens the oven; 6-10 she reaches in, lifts the next pie out and turns;
# 11 sets it where the first one stood; 12-14 the child comes back up onto the stool; 15 she closes the
# door; 17-18 the child leans in to smell it; 17-19 they smile at each other; then quiet while the steam thins.

POSES = FRAMES // 2
GRAN_POSE = 'sss' + 'hhh' + 'b' + 'r' + 'l' + 'u' + 'U' + 'd' + 'RRR' + 'k' + 's' + 'www' + 'ssss'
DOOR = 'cccc' + 'h' + 'oooooooooo' + 'h' + 'cccccccc'
KID_POSE = ['stand', 'stand', 'stand', 'grab', 'carry', 'carry', 'carry', None, None, None, None, None,
            'walk', 'walk', 'step', 'stand', 'stand', 'sniff', 'sniff', 'glad', 'stand', 'stand', 'stand', 'stand']
KID_X = {5: 63, 6: 68, 12: 68, 13: 63}
KID_HOME = 59
assert len(GRAN_POSE) == len(DOOR) == len(KID_POSE) == POSES

# the steam: how strong it is in each frame (0..1): it starts when the pie is set down and thins away
STEAM_ON, STEAM_FULL, STEAM_FADE, STEAM_OFF = 22, 28, 36, 46


def steam_strength(k):
    k = k // 2 * 2
    return ease((k - STEAM_ON) / (STEAM_FULL - STEAM_ON)) * (1 - ease((k - STEAM_FADE) / (STEAM_OFF - STEAM_FADE)))


# ---- the kitchen's rows and columns

FLOOR = 59                 # the first row of floor
COUNTER = 48               # the counter's top surface
SPLASH = 40                # the tiles' top row
RANGE_X = (12, 30)
FRIDGE_X = (0, 10)
PIE_SPOT = (43, 42)        # the pie's top left on the counter
OVEN = (14, 50, 28, 57)    # the oven door's box: x0, y0, x1, y1

WALL = {False: [(0, '#4E3638'), (26, '#5A3C3A'), (39, '#6A4640')],
        True: [(0, '#30222A'), (24, '#3E2A2E'), (39, '#563836')]}
TILE = ('#CDB894', '#B29E7E', '#8A7458')                  # light, base, grout
CAB = ('#5C9290', '#447676', '#325A5E', '#203E44')       # lit, base, shade, deep
WOOD = ('#E0AC6C', '#C08850', '#8E5A34', '#643C26')
ENAMEL = ('#F2E6CA', '#DCCCAC', '#B8A484', '#8C7A62')
CHROME = ('#F0F2F8', '#B4BAC8', '#7C8498')
MINT = ('#A2C8B2', '#84B29C', '#64907E', '#466A5A')
FLOOR_T = ('#A08A6C', '#3E2E32', '#8A7458', '#30242A')
GLOW = ('#FFE098', '#FFB054', '#E8702C', '#9C3A1C', '#3A1610')
SUN = '#FFC870'


def wall(y, art):
    stops = WALL[art]
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if y <= b:
            return mix(p, q, round((y - a) / (b - a) * 6) / 6)
    return stops[-1][1]


def tiles(f, x0, x1, y0, y1):
    """Cream subway tiles, 6 by 3 with the rows offset, so the grout meets only in Ts."""
    for y in range(y0, y1 + 1):
        row = (y - y0) // 3
        for x in range(x0, x1 + 1):
            grout = (y - y0) % 3 == 2 or (x + 3 * (row % 2)) % 6 == 0
            lit = (y - y0) % 3 == 0 and not grout
            put(f, x, y, TILE[2] if grout else TILE[0] if lit else TILE[1])


def floor(f):
    """Cream and dark linoleum squares in two rows, wider towards the front, spreading from the middle."""
    rect(f, 0, FLOOR - 1, N - 1, FLOOR - 1, '#2A1C20')
    for band, (y0, y1, w) in enumerate(((FLOOR, FLOOR + 1, 6.0), (FLOOR + 2, N - 1, 7.5))):
        for y in range(y0, y1 + 1):
            for x in range(N):
                cell = (math.floor((x - 32 + w / 2) / w) + band) % 2
                put(f, x, y, FLOOR_T[(2 if y == y0 else 0) if cell == 0 else (3 if y == y0 else 1)])


def fridge(f):
    """A rounded mint fridge at the left edge, its door hung with photographs."""
    x0, x1 = FRIDGE_X
    top = 8
    for y in range(top, FLOOR):
        for x in range(x0, x1 + 1):
            if y < top + 2 and x >= x1 - (1 - (y - top)):
                continue
            c = MINT[1]
            if x == x1 or y == FLOOR - 1:
                c = MINT[3]
            elif x == x1 - 1:
                c = MINT[2]
            elif y < top + 2 or x <= 1:
                c = MINT[0]
            put(f, x, y, c)
    rect(f, x0, top + 12, x1 - 1, top + 12, MINT[3])        # the freezer's seam
    rect(f, x1 - 3, top + 4, x1 - 3, top + 9, CHROME[1])    # handles
    rect(f, x1 - 3, top + 15, x1 - 3, top + 24, CHROME[1])
    put(f, x1 - 3, top + 15, CHROME[0])
    put(f, x1 - 3, top + 4, CHROME[0])
    # photographs: small coloured rectangles in white borders, no faces in them
    shots = [(1, 24, 5, 4, ('#7CB8E8', '#5CA050')), (2, 31, 4, 5, ('#F0A070', '#C86A4C')),
             (1, 39, 5, 4, ('#9C8CD8', '#E8D070')), (2, 46, 4, 3, ('#E88CA0', '#68C0C8'))]
    for x, y, w, h, (sky_, ground_) in shots:
        rect(f, x - 1, y - 1, x + w, y + h, '#F4F0E4')
        rect(f, x, y, x + w - 1, y + h - 1, sky_)
        rect(f, x, y + h // 2 + (h % 2), x + w - 1, y + h - 1, ground_)
    for x, y, c in ((3, 22, '#E8443C'), (5, 29, '#F4C040'), (3, 37, '#4C8CE0')):
        put(f, x, y, c)


def range_(f, door):
    """The cream range: backguard with knobs, cooktop, the oven door with its glowing window."""
    x0, x1 = RANGE_X
    rect(f, x0 + 1, SPLASH + 1, x1 - 1, COUNTER - 2, ENAMEL[1])            # the backguard
    rect(f, x0 + 1, SPLASH + 1, x1 - 1, SPLASH + 1, CHROME[1])
    rect(f, x0 + 1, SPLASH + 2, x1 - 1, SPLASH + 2, ENAMEL[0])
    rect(f, x1 - 1, SPLASH + 2, x1 - 1, COUNTER - 2, ENAMEL[2])
    for kx in (x0 + 3, x0 + 7, x0 + 11):
        rect(f, kx, SPLASH + 4, kx + 1, SPLASH + 5, '#3A2E30')
        put(f, kx, SPLASH + 4, '#7A6E70')
    rect(f, x1 - 4, SPLASH + 4, x1 - 3, SPLASH + 5, GLOW[2])                 # the oven's lamp
    put(f, x1 - 4, SPLASH + 4, GLOW[1])
    rect(f, x0, COUNTER - 1, x1, COUNTER - 1, '#3A2E30')                     # the cooktop
    rect(f, x0 + 2, COUNTER - 2, x0 + 6, COUNTER - 2, '#2E2428')
    rect(f, x0 + 11, COUNTER - 2, x0 + 15, COUNTER - 2, '#2E2428')
    rect(f, x0, COUNTER, x1, COUNTER, ENAMEL[0])
    rect(f, x0, COUNTER + 1, x1, COUNTER + 1, CHROME[2])
    for y in range(COUNTER + 2, FLOOR - 1):
        for x in range(x0, x1 + 1):
            put(f, x, y, ENAMEL[3] if x == x1 else ENAMEL[2] if x == x1 - 1 else ENAMEL[0] if x == x0 else ENAMEL[1])
    rect(f, x0, FLOOR - 1, x1, FLOOR - 1, '#2A1C20')
    put(f, x0 + 1, FLOOR, '#2A1C20')
    put(f, x1 - 1, FLOOR, '#2A1C20')
    oven(f, door)


def oven_inside(f):
    x0, y0, x1, y1 = OVEN
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = (y - y0) / (y1 - y0)
            put(f, x, y, mix(GLOW[2], GLOW[4], min(1, 0.3 + 0.8 * t)))
    rect(f, x0 + 1, y0, x1 - 1, y0, GLOW[1])                  # the element's glow
    rect(f, x0, y1 - 1, x1, y1 - 1, '#5C4C48')                # the rack


def oven(f, door):
    x0, y0, x1, y1 = OVEN
    if door == 'c':
        rect(f, x0, y0, x1, y1, ENAMEL[1])
        rect(f, x1, y0, x1, y1, ENAMEL[2])
        rect(f, x0 + 1, y0, x1 - 1, y0, CHROME[0])                  # the handle
        put(f, x0 + 1, y0 + 1, CHROME[2])
        put(f, x1 - 1, y0 + 1, CHROME[2])
        rect(f, x0 + 2, y0 + 2, x1 - 2, y1 - 1, '#4C3A36')          # the window's frame
        for y in range(y0 + 3, y1 - 1):
            for x in range(x0 + 3, x1 - 2):
                t = (y - y0 - 3) / max(1, y1 - y0 - 5)
                put(f, x, y, mix(GLOW[1], GLOW[3], min(1, t * 0.9 + 0.1)))
        rect(f, x0 + 3, y0 + 3, x1 - 3, y0 + 3, GLOW[0])
        return
    oven_inside(f)
    if door == 'h':                                             # half open: tilted, shorter
        rect(f, x0 - 1, y1 - 1, x1 + 1, y1 + 1, ENAMEL[2])
        rect(f, x0 - 1, y1 - 1, x1 + 1, y1 - 1, CHROME[1])
        rect(f, x0 + 2, y1, x1 - 2, y1, '#5C4A44')
    else:                                                       # open, down towards us
        rect(f, x0 - 1, y1 + 1, x1 + 1, y1 + 2, ENAMEL[2])
        rect(f, x0 - 1, y1 + 1, x1 + 1, y1 + 1, ENAMEL[0])
        rect(f, x0 + 2, y1 + 2, x1 - 2, y1 + 2, '#7A6458')
        rect(f, x0 - 2, y1 + 3, x1 + 2, y1 + 3, CHROME[2])


def counter(f):
    x0 = RANGE_X[1] + 1
    tiles(f, x0, N - 1, SPLASH, COUNTER - 2)
    rect(f, x0, COUNTER - 1, N - 1, COUNTER - 1, WOOD[0])
    rect(f, x0, COUNTER, N - 1, COUNTER, WOOD[1])
    rect(f, x0, COUNTER + 1, N - 1, COUNTER + 1, WOOD[2])
    rect(f, x0, COUNTER + 2, N - 1, COUNTER + 2, WOOD[3])
    for y in range(COUNTER + 3, FLOOR - 1):
        for x in range(x0, N):
            door = (x - x0) % 11
            c = CAB[1]
            if door in (0, 10):
                c = CAB[3] if door == 0 else CAB[2]
            elif y in (COUNTER + 3, FLOOR - 2):
                c = CAB[2]
            elif door == 1 or y == COUNTER + 4:
                c = CAB[0]
            put(f, x, y, c)
    rect(f, x0, FLOOR - 1, N - 1, FLOOR - 1, '#2A1C20')
    for x in range(x0 + 8, N, 11):
        rect(f, x, COUNTER + 6, x, COUNTER + 7, '#E8C060')
    # the flour sack, the rolling pin, flour on the wood
    sack = ['.wwww.', 'wWwWww', 'wwwwww', 'wwwwwv', 'wwwwvv', 'wwwwvv']
    lay(f, rimmed(stamp(sack, {'w': '#ECE4D4', 'W': '#D2C6B2', 'v': '#B8AA94'}, 32, COUNTER - 6), '#5A4034'))
    lay(f, rimmed(stroke([(35.5, COUNTER - 1.5), (41.5, COUNTER - 1.5)], 2.2, ('#F4D49C', '#D8AC70', '#A87C48')), '#5A3A2A'))
    for x, y in ((39, COUNTER - 1), (40, COUNTER - 1), (42, COUNTER - 1), (56, COUNTER - 1), (57, COUNTER - 1),
                 (59, COUNTER - 1), (55, COUNTER), (58, COUNTER), (61, COUNTER - 1), (37, COUNTER)):
        put(f, x, y, '#FFF4E4')


def stool(f):
    """The child's little wooden step stool at the counter: its top on row 57."""
    rect(f, 53, 57, 63, 57, WOOD[0])
    rect(f, 53, 58, 63, 58, WOOD[2])
    for x in (54, 61):
        rect(f, x, 59, x + 1, N - 2, WOOD[1])
        put(f, x + 1, 59, WOOD[3])
    rect(f, 54, 61, 62, 61, WOOD[2])
    rect(f, 53, N - 1, 63, N - 1, '#2A1C20')


RADIO = {'o': '#2E1A1E', 'w': '#9C5C34', 'W': '#C07C48', 'd': '#6C3A22', 'g': '#D8C49C', 'G': '#B09A74',
         'a': '#FFE6A0', 'n': '#C0282C', 'K': '#8C7468'}
RADIO_ROWS = [
    "..ooooooo..",
    ".oWWWWWWWo.",
    "oWwwwwwwwdo",
    "owGgGgwaaao",
    "owgGgGwanao",
    "owGgGgwaaao",
    "owwwwwwwwdo",
    "owKwwwwwKdo",
    ".ooooooooo.",
]


def radio(f):
    """An old box radio on a shelf at the right: a grille, a lit dial with its needle, two knobs."""
    lay(f, stamp(RADIO_ROWS, RADIO, 53, 24))
    rect(f, 51, 33, N - 1, 33, WOOD[1])
    rect(f, 51, 34, N - 1, 34, WOOD[3])
    put(f, 53, 35, WOOD[3])
    put(f, 62, 35, WOOD[3])


def window(f):
    """Art only: the window over the counter, gold with the low sun over far trees, one sash rail."""
    x0, y0, x1, y1 = 33, 7, 50, 29
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = (y - y0) / (y1 - y0)
            put(f, x, y, mix('#C87A4C', '#E8AC6C', t))
    for y in range(y1 - 9, y1 + 1):                               # the low sun, half behind the hill
        for x in range(x0 + 8, x0 + 18):
            d = math.hypot(x - (x0 + 12.5), y - (y1 - 3.5))
            if d <= 4.6:
                put(f, x, y, '#FFE6A8' if d <= 3.4 else '#FFD088')
    for x in range(x0, x1 + 1):                                   # a far hill
        h = 3.0 + 2.2 * math.sin((x - x0) / (x1 - x0) * math.pi * 0.9 + 0.3)
        for y in range(int(round(y1 - h)), y1 + 1):
            put(f, x, y, '#A86E5C' if y < y1 - h + 1 else '#90604E')
    for x in range(x0 - 2, x1 + 3):
        for y in (y0 - 2, y0 - 1, y1 + 1, y1 + 2):
            put(f, x, y, ENAMEL[1] if y in (y0 - 2, y1 + 1) else ENAMEL[2])
    for y in range(y0, y1 + 1):
        for x in (x0 - 2, x0 - 1, x1 + 1, x1 + 2):
            put(f, x, y, ENAMEL[1] if x in (x0 - 2, x1 + 1) else ENAMEL[2])
    mid = (y0 + y1) // 2
    rect(f, x0, mid, x1, mid, ENAMEL[1])
    rect(f, x0, mid + 1, x1, mid + 1, ENAMEL[2])
    rect(f, x0 - 3, y1 + 3, x1 + 3, y1 + 3, WOOD[1])          # the sill
    rect(f, x0 - 3, y1 + 4, x1 + 3, y1 + 4, WOOD[3])
    for x in range(x0 - 3, x1 + 4):                            # a valance of plain cloth
        for y in range(y0 - 4, y0 + 1 + (1 if (x - x0) % 4 in (1, 2) else 0)):
            put(f, x, y, '#C85A52' if y < y0 else '#A04440')


def cupboard(f):
    """Art only: the cupboard over the range."""
    x0, x1, y0, y1 = 12, 30, 3, 22
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            door = x - x0
            c = CAB[1]
            if x in (x0, x1) or y in (y0, y1) or door == 9:
                c = CAB[3] if y == y1 or x == x1 else CAB[2]
            elif door in (1, 10) or y == y0 + 1:
                c = CAB[0]
            put(f, x, y, c)
    for x in (x0 + 7, x0 + 11):
        rect(f, x, y1 - 4, x, y1 - 3, '#E8C060')
    rect(f, x0 - 1, y1 + 1, x1 + 1, y1 + 1, '#2A1C20')


def sunlight(f, art):
    """The low sun through the window, a slanting band of gold on the tiles and the counter."""
    for (x, y), c in list(f.items()):
        if SPLASH <= y <= COUNTER + 1 and x > RANGE_X[1]:
            u = (x - 0.9 * (y - SPLASH)) - 44
            if 0 <= u < 9:
                f[(x, y)] = mix(c, SUN, 0.30 if 1 <= u < 8 else 0.15)


def room_light(x, y):
    """How much of the low sun and the lamp reaches a spot: most by the window, least at the far left."""
    return 0.70 + 0.30 * math.exp(-(x - 46) ** 2 / (2 * 22 ** 2) - (y - 32) ** 2 / (2 * 28 ** 2))


def shade(f, skip=()):
    """The room's light on what is in it, a little warmer as it dims."""
    for (x, y), c in list(f.items()):
        if (x, y) in skip:
            continue
        s = room_light(x, y)
        r, g, b = rgb(c)
        f[(x, y)] = '#%02X%02X%02X' % (round(r * s), round(g * s * 0.97), round(b * s * 0.92))


def kitchen(art):
    f = {(x, y): wall(y, art) for y in range(N) for x in range(N)}
    tiles(f, RANGE_X[0], RANGE_X[1], SPLASH, COUNTER - 2)
    if art:
        window(f)
        cupboard(f)
    radio(f)
    counter(f)
    sunlight(f, art)
    fridge(f)
    floor(f)
    stool(f)
    shade(f)
    return f


# ---- the pies

PIE_PAL = {'c': '#FCE0A0', 'C': '#E8A850', 'v': '#8C4A24', 'a': '#FFE6A8', 'A': '#C07A34', 'd': '#3C5C9C', 'D': '#6A8CCC'}
PIE = ["...cccccc...",
       ".cCCCCCCCCc.",
       "cCCvCCvCCvCC",
       "aaAaaAaaAaaA",
       "DDDDDDDDDDDD",
       ".dddddddddd."]


def pie(x, y):
    return rimmed(stamp(PIE, PIE_PAL, x, y), '#4A2618')


def steam(f, k, art, cx, top):
    """Soft puffs rising from the pie, each brightening once and fading once; on the face they stay
    below row 30."""
    s = steam_strength(k)
    if s <= 0:
        return
    k = k // 2 * 2
    ceiling = 20 if art else 30
    life = 20
    for i in range(9):
        born = STEAM_ON - 6 + 3 * i
        u = (k - born) / life
        if not 0 < u < 1:
            continue
        py = top - (top - ceiling) * u
        px = cx + 2.2 * math.sin(math.pi * (u * 1.1 + 0.25 * (i % 3))) - 1
        r = 1.5 + 1.5 * u
        a = 0.65 * math.sin(math.pi * min(1, u * 1.3)) * s
        for y in range(int(py - r - 1), int(py + r + 2)):
            for x in range(int(px - r - 1), int(px + r + 2)):
                d = math.hypot(x - px, (y - py) * 0.75) / r
                if d < 1 and (x, y) in f and y > ceiling:
                    f[(x, y)] = mix(f[(x, y)], '#FFEAD4', round(a * (1 - d * d) * 8) / 8)


def oven_light(f, door):
    """With the door open, the oven's glow falls on what stands in front of it."""
    if door == 'c':
        return
    much = 0.08 if door == 'h' else 0.16
    for (x, y), c in list(f.items()):
        d = math.hypot(x - 22, (y - 57) * 1.5)
        if d < 13 and y > COUNTER and not (OVEN[0] <= x <= OVEN[2] and y <= OVEN[3]):
            f[(x, y)] = mix(c, '#FF9A48', round(much * (1 - d / 13) * 8) / 8)


# ---- the people

SKIN = {'gran': ('#DCA67C', '#C08A62', '#9A6646', '#6E4230'), 'kid': ('#B07858', '#966044', '#724830', '#4A2A20')}
HAIR = {'gran': ('#F2F0F8', '#BEBACE', '#6A6278'), 'kid': ('#7A5040', '#4A2E2C', '#24141A')}
SAGE = ('#A8C494', '#84A274', '#5E7C56')
PLUM = ('#7A5478', '#5C3C5C', '#422A44')
MITT = ('#F06A58', '#D63C34', '#A82A2C')
SHIRT = ('#C4B0F0', '#9C80DC', '#7258B4')
DENIM = ('#5A5E94', '#3E4274', '#2C2E58')
EYE, MOUTH = '#1A0C14', {'gran': '#8A3C38', 'kid': '#4E1820'}

HEAD = {
    'gran': ["...oooo...",
             ".ooHHHHoo.",
             "oHHhHHhHHo",
             "oHhSssShHo",
             "ohSsssssdo",
             "ohSsssssdo",
             ".OSssssdO.",
             "..OssssO..",
             "...OOOO..."],
    'kid': ["..oooooo..",
            ".oHHHhHHo.",
            "oHhHhhHhho",
            "ohSsssssho",
            "oSssssssdo",
            ".OSssssdO.",
            "..OssssO..",
            "...OOOO..."],
}
EYE_ROW = {'gran': 4, 'kid': 3}


def head(who, x, y, look=0, mood='smile'):
    """A head with its top left at (x, y); look turns the face a pixel left (-1) or right (1)."""
    s, hr = SKIN[who], HAIR[who]
    pal = {'o': hr[2], 'H': hr[0], 'h': hr[1], 'S': s[0], 's': s[1], 'd': s[2], 'O': s[3]}
    out = stamp(HEAD[who], pal, x, y)
    ey = EYE_ROW[who]
    ex = (3 + look, 6 + look)
    for e in ex:
        out[(x + e, y + ey)] = EYE
    m = MOUTH[who]
    out[(x + ex[0], y + ey + 2)] = mix(m, s[1], 0.45)        # the smile's corners, softer
    out[(x + ex[1], y + ey + 2)] = mix(m, s[1], 0.45)
    out[(x + ex[0] + 1, y + ey + 3)] = m
    out[(x + ex[0] + 2, y + ey + 3)] = m
    if mood == 'glad':                                   # rosy cheeks
        out[(x + ex[0] - 1, y + ey + 1)] = mix(s[1], '#E04848', 0.4)
        out[(x + ex[1] + 1, y + ey + 1)] = mix(s[1], '#E04848', 0.4)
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


def limb(points, sleeve, hand, wide=2.4, hand_wide=3.0):
    """An arm through points: the sleeve to the elbow and on, then the hand (or mitt)."""
    out = {}
    for a, b in zip(points, points[1:]):
        out.update(stroke([a, b], wide, sleeve))
    out.update(stroke([points[-1], points[-1]], hand_wide, hand))
    return out


def gran(pose):
    """The grandmother, middle at column 37, feet on row 61; returns (layers, where the pie she holds is)."""
    cx, top = 37, 37
    look = 1 if pose in 'URdw' else -1
    lean = {'b': -1, 'r': -2, 'l': -1}.get(pose, 0)
    drop = {'b': 1, 'r': 2, 'l': 1}.get(pose, 0)
    legs = {}
    for side in (-1, 1):
        legs.update(stroke([(cx + 2 * side, 54), (cx + 2 * side, 59)], 3.0, PLUM))
        legs.update(stroke([(cx + 2 * side, 60.5), (cx + 2 * side + side, 60.5)], 2.2, ('#6A4A40', '#4A3030', '#341E22')))
    body = torso(cx + lean, top + 9 + drop, 9 - drop, 4, SAGE, '#4E6A48')
    for j in range(2):                                   # the blouse at her neck
        body[(cx + lean, top + 9 + drop + j)] = '#F4ECDC'
    body[(cx + lean - 1, top + 9 + drop)] = '#F4ECDC'
    body[(cx + lean + 1, top + 9 + drop)] = '#E0D4C0'
    for j in range(drop):
        for x in range(cx - 4, cx + 5):
            body[(x, top + 18 - drop + j)] = SAGE[1] if x < cx + 3 else SAGE[2]
    ls, rs = (cx + lean - 4, top + 10 + drop), (cx + lean + 4, top + 10 + drop)
    down_l, down_r = [ls, (ls[0] - 1, 50), (ls[0] - 1, 53)], [rs, (rs[0] + 1, 50), (rs[0] + 1, 53)]
    arms = {'s': (down_l, down_r), 'R': (down_l, down_r), 'w': (down_l, down_r),
            'h': ([ls, (cx - 7, 49), (29, 51)], down_r),
            'k': ([ls, (cx - 7, 51), (29, 56)], down_r),
            'b': ([ls, (cx - 7, 50), (28, 53)], [rs, (cx - 1, 52), (29, 55)]),
            'r': ([ls, (cx - 8, 51), (25, 53)], [rs, (cx - 2, 53), (26, 55)]),
            'l': ([ls, (cx - 6, 51), (24, 51)], [rs, (cx + 1, 53), (35, 52)]),
            'u': ([ls, (cx - 5, 50), (31, 49)], [rs, (cx + 5, 50), (42, 49)]),
            'U': ([ls, (cx - 5, 50), (31, 49)], [rs, (cx + 5, 50), (42, 49)]),
            'd': ([ls, (cx, 50), (42, 46)], [rs, (cx + 5, 49), (43, 48)])}[pose]
    held = {'l': (23, 47), 'u': (31, 45), 'U': (31, 45), 'd': PIE_SPOT}.get(pose)
    back = {}
    for a in arms:
        back.update(limb(a, SAGE, MITT))
    layers = [rimmed(legs), rimmed(body), head('gran', cx + lean - 5, top + drop, look, 'glad' if pose in 'Rw' else 'smile')]
    arms_layer = rimmed(back)
    return layers, arms_layer, held


KID_BODY = {
    'still': ["..yyyyY..",
              ".yyyyyyY.",
              ".yyyyyyY.",
              ".yyyyyYY.",
              ".bbbbbbB.",
              ".bbB.bbB.",
              "..ss.sd..",
              "..ss.sd..",
              ".rrR.rrR."],
    'stride': ["..yyyyY..",
               ".yyyyyyY.",
               ".yyyyyyY.",
               ".yyyyyYY.",
               ".bbbbbbB.",
               ".bbB.bbB.",
               ".ss...sd.",
               ".ss...sd.",
               "rrR....rR"],
}
KID_PAL = {'y': SHIRT[1], 'Y': SHIRT[2], 'b': DENIM[1], 'B': DENIM[2], 's': SKIN['kid'][1], 'd': SKIN['kid'][2],
           'r': '#C83C3C', 'R': '#8C2430'}


def kid(pose, x):
    """The grandchild, middle at column x: on the stool (soles on row 56) or the floor (row 61).
    Returns (layers, arms, where the pie they carry is)."""
    up = pose in ('stand', 'grab', 'sniff', 'glad')
    top = 40 if up else 45 if pose != 'step' else 42
    stride = pose in ('carry', 'walk') and (x // 2) % 2 == 1
    body = stamp(KID_BODY['stride' if stride else 'still'], KID_PAL, x - 4, top + 8)
    look = 1 if pose == 'walk' or (pose == 'carry' and x > KID_HOME) else -1
    sh_l, sh_r = (x - 3, top + 9), (x + 3, top + 9)
    held = None
    if pose in ('stand', 'glad', 'step'):
        arms = [[sh_l, (x - 4, top + 11), (x - 4, top + 13)], [sh_r, (x + 4, top + 11), (x + 4, top + 13)]]
    elif pose == 'sniff':
        arms = [[sh_l, (x - 5, top + 10), (x - 6, COUNTER)], [sh_r, (x + 1, top + 11), (x - 2, COUNTER)]]
    elif pose == 'grab':
        arms = [[sh_l, (x - 5, top + 10), (x - 6, COUNTER - 2)], [sh_r, (x + 1, top + 11), (x - 4, COUNTER - 2)]]
    elif pose == 'carry':
        arms = [[sh_l, (x - 4, top + 11), (x - 5, top + 11)], [sh_r, (x + 4, top + 11), (x + 5, top + 11)]]
        held = (x - 6, top + 7)
    else:                                                # walking back, empty-handed
        swing = 1 if stride else -1
        arms = [[sh_l, (x - 4, top + 11), (x - 4 - swing, top + 12)], [sh_r, (x + 4, top + 11), (x + 4 + swing, top + 12)]]
    back = {}
    for a in arms:
        back.update(stroke(a[:2], 2.0, SHIRT))
        back.update(stroke(a[1:], 2.0, SKIN['kid']))
    dx, dy = (-1, 1) if pose == 'sniff' else (0, 0)
    layers = [rimmed(body), head('kid', x - 5 + dx, top + dy, look, 'glad' if pose in ('sniff', 'glad') else 'smile')]
    arms_layer = {p: c for p, c in rimmed(back).items() if p in back or p not in body}     # no outline inside the shirt
    return layers, arms_layer, held


# ---- the picture

KITCHEN = {art: kitchen(art) for art in (False, True)}


def picture(k, art):
    f = dict(KITCHEN[art])
    p = k // 2
    door = DOOR[p]
    stove = {}
    range_(stove, door)
    x0, y0, x1, y1 = OVEN
    glowing = {(x, y) for x in range(x0 + 3, x1 - 2) for y in range(y0 + 3, y1 - 1)} if door == 'c' else \
        {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
    glowing |= {(RANGE_X[1] - i, SPLASH + j) for i in (3, 4) for j in (4, 5)}         # the oven's lamp
    shade(stove, glowing)
    f.update(stove)
    gpose, kpose = GRAN_POSE[p], KID_POSE[p]
    if door == 'o' and gpose in 'hbr':                # the next pie waits on the rack
        lay(f, pie(15, 50))
    oven_light(f, door)
    q = (k - 1) // 2 % POSES
    if q <= 3 or q == POSES - 1 or p >= 11:
        # the cooled pie (until the child lifts it), then the new one, on the counter
        lay(f, pie(*PIE_SPOT))
    steam(f, k, art, PIE_SPOT[0] + 6, PIE_SPOT[1] - 1)
    layers, arms, held = gran(gpose)
    for layer in layers:
        lay(f, layer)
    if held and held != PIE_SPOT:
        lay(f, pie(*held))
    lay(f, arms)
    q = (k - 1) // 2 % POSES                      # the child moves on odd frames, between her steps
    kpose = KID_POSE[q]
    if kpose:
        x = KID_X.get(q, KID_HOME)
        (body, face), arms, held = kid(kpose, x)
        lay(f, body)
        if held:
            lay(f, pie(*held))
        lay(f, arms)
        lay(f, face)                                 # the face over the arms and the pie
    unplus(f)
    return f


def unplus(f):
    """Where outlines meet in a small plus (a pixel and its four neighbours all darker, or all lighter,
    than its four diagonals), the middle takes the commonest diagonal colour, so no cross is left."""
    for _ in range(3):
        found = False
        for y in range(1, N - 1):
            for x in range(1, N - 1):
                c = [luma(f[p]) for p in ((x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))]
                diag = [(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1)]
                d = [luma(f[p]) for p in diag]
                if min(c) > max(d) + 10 or max(c) < min(d) - 10:
                    cols = [f[p] for p in diag]
                    f[(x, y)] = max(cols, key=cols.count)          # ties go to the first diagonal, so every run agrees
                    found = True
        if not found:
            break


STILL = picture(0, False)


def quiet(x, y):
    """The face's unchanging space: the clock's, and everything above row 28 between the side columns."""
    return near_calm(x, y) or (10 <= x <= 54 and y < 28)


def frames_of(art):
    out = []
    for k in range(FRAMES):
        f = picture(k, art)
        if not art:
            moved = [p for p, c in f.items() if quiet(*p) and c != STILL[p]]
            assert not moved, (k, moved[:6])
        out.append(f)
    return out


def mean_luma(art):
    f = all_frames()[art][0]
    return sum(luma(c) for c in f.values()) / len(f)

def calm(frames, step=6):
    """Where a pixel would turn lighter, darker and lighter again (or the other way) in three
    frames running, by `step` luma or more each time, one of them takes the colour it has a
    frame before or after, or a neighbour's: the choice that looks most like the pixels round it,
    so that no stray dot is left. (From cave_explorer.py.)"""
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
    """Where a pixel would brighten twice, or go on, off and on, within FLICKER_SECONDS (a hand, the
    flag's hem), a frame there keeps the colour of the one before or after: the
    change that leaves the fewest such places. Returns how many."""
    n, held = len(frames), 0
    L = lightness([np.array([[rgb(f[(x, y)]) for x in range(N)] for y in range(N)]) for f in frames])

    def close(li):
        pk, i0 = _peaks(li, swing), int(np.argmin(li))        # peaks are counted from the darkest frame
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
        fit_palette(_FITTED[False] + _FITTED[True], 236)
        for art, frames in _FITTED.items():
            print('art' if art else 'face', 'pixels held back:', calm(frames, 12), '+', settle(frames))
    return _FITTED


# ---- composed frames into a version (from juneteenth.py)

def still_and_moving(frames):
    keys = set().union(*frames)
    still = {p: frames[0][p] for p in keys if all(p in f and f[p] == frames[0][p] for f in frames)}
    moving = [{p: c for p, c in f.items() if p not in still} for f in frames]
    return still, moving


def press(v, frames, name='motion', role='anim'):
    """Pixels the same in every frame go into the still scene as fixed colours, the ones that
    change into one layer `name`. On the face nothing is printed in the clock's space, and a
    changing pixel beside it (paint_kit.near_calm) is refused."""
    still, moving = still_and_moving(frames)
    for (x, y), c in still.items():
        if v.free(x, y):
            v.base.put(x, y, C(c))
    if not v.art:
        near = sorted({p for f in moving for p in f if near_calm(*p)})
        if near:
            raise ValueError(f'{name}: {len(near)} pixels change beside the clock on the face, e.g. {near[:6]}')
    if any(moving):
        v.anim(name, moving, role=role, lit=False)
    return still, moving


def paint(v):
    """The face's backdrop is its first frame over the whole panel (the clock's space shows only that sky); everything
    else is pressed over it. The art version has no backdrop."""
    frames = all_frames()[v.art]
    if not v.art:
        for p, c in frames[0].items():
            if paint_kit.in_calm(*p):
                assert all(f[p] == c for f in frames), p
            v.back.put(*p, C(c))
    press(v, frames, name='kitchen')


# ---- checks (from juneteenth.py)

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
    bg = wall(0, False)
    path, problems, code = paint_kit.build(SLUG, paint, META, TEXT, bg, n=n, speed_ms=speed_ms)
    found = []
    cl, dt = text_contrast()
    print(f'text on the sky: clock {TEXT[0]} {cl:.2f}:1, date {TEXT[1]} {dt:.2f}:1')
    if min(cl, dt) < MIN_TEXT_CONTRAST:
        found.append(f'text contrast {min(cl, dt):.2f}:1 under {MIN_TEXT_CONTRAST}:1')
    lo, hi = LUMA_RANGE
    for art in (False, True):
        m = mean_luma(art)
        print(f"{'art' if art else 'face'} frame 0 mean luma {m:.1f}")
        if not lo <= m <= hi:
            found.append(f"{'art' if art else 'face'}: mean luma {m:.1f} outside {lo}-{hi}")
    for name, rel in (('face', 'scene.json'), ('art', os.path.join('art', 'scene.json'))):
        with open(os.path.join(DESIGNS, SLUG, rel)) as fh:
            sc = json.load(fh)
        fr = render_frames(dict(sc, device_text=[]))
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
    print('grandparents kitchen checks:', found or 'clean')
    return path, problems + found, code


# ---- review views (from juneteenth.py)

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


KEYS = (0, 8, 12, 16, 18, 22, 30, 36)


def review():
    out = [key_frames(KEYS, 'face'), key_frames(KEYS, 'art'), seam_view('face'), seam_view('art'),
           every_frame('face'), every_frame('art'), panel_view((0, 18, 36))]
    print('review:', ', '.join(out))
    return out


if __name__ == '__main__':
    _, problems, code = build()
    review()
    finish(problems, code)
