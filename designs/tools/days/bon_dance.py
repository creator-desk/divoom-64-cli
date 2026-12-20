"""bon-dance: Bon Dance, Days to Mark (13 August 2027, during Obon, about 13 to 16 August).

A summer night at an Obon festival by a river. A wooden yagura stands in the middle of the plaza: a plain
platform tower on evenly spaced posts, its deck hung with a red and white curtain, a low roof over it, and
strings of paper lanterns running from the roof's corners out to the edges of the picture. A drummer on the
deck plays a taiko drum. A ring of dancers of many ages and skin tones, in light summer yukata and happi
coats, circles the tower in one direction with the same gentle hand gesture. In front, paper lanterns float
slowly downstream on the dark water, each a small glowing square with a soft reflection. No words, no crests.

The loop (48 frames at 200 ms, 9.6 s) is one turn of the dance. The ring moves a third of the way round the
tower, so each dancer ends where the one of the same kind three places ahead began: the ring is four kinds
of dancer, three times over, and the loop joins with nothing out of place. Every dancer claps, lifts both
hands forward, opens them and lets them fall, four times a loop, a frame or two after their neighbours. The drummer's
sticks rise and fall on the beat, left and right in turn. The floating lanterns drift a pixel at a time,
and the hanging lanterns at the sides sway a little.

Each dancer changes only on every third frame, a third of the ring on each, so every pose lasts three
frames (0.6 s) and no more than a third of the ring moves in any one step (the flash rule). The tower is
symmetrical: its deck is flush with the outer posts, the posts stop at the deck and the roof, and there is
no bracing, so nothing on it makes a cross. The raised sticks lean outward from raised arms in a V.

Frames are composed whole, fitted to one palette and calmed, then pressed into a still scene and one
moving layer. The checks, calm(), settle(), press() and the review views are copied from juneteenth.py by
way of grandparents_kitchen.py (this series has no kit), with grandparents_kitchen.py's unplus().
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

SLUG = 'bon-dance'
FRAMES = 48
SPEED = 200
META = {"title": "Bon Dance", "category": "holiday",
        "description": "Dancers circle a lantern-hung tower to a taiko drum on a summer night of Obon, while paper "
                       "lanterns float down the river beside them. #obon #bonodori #pixelart"}

# Clock in warm cream, date in soft lantern gold, on the deep blue night sky.
TEXT = ('#FFF0CC', '#FFC46C')
MIN_TEXT_CONTRAST = 4.5
LUMA_RANGE = (45, 100)          # a lantern-lit night

# The comfort rule: no pixel brightens and dims faster than this; no pixel goes on, off and on
# again (each change >= FLICKER_DELTA luma) in under FLICKER_SECONDS; no more than FLASH_SHARE
# of the panel jumps 20 L* in one step.
MAX_HZ = 2.0
FLICKER_DELTA = 12
FLICKER_SECONDS = 0.5
FLASH_SHARE = 0.05

INK = '#120E1E'
POSES = FRAMES // 2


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


def line(a, b):
    """The pixels of a straight line from a to b."""
    n = max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)
    return [(round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)) for i in range(n + 1)]


def glow_on(f, cx, cy, r, tone, much):
    """A soft round glow mixed into what is there, strongest in the middle."""
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            d = math.hypot(x - cx, y - cy) / r
            if d < 1 and (x, y) in f:
                f[(x, y)] = mix(f[(x, y)], tone, round(much * (1 - d * d) * 4) / 4)


# ---- where things are, in each version

# down: how far the tower stands below the art version's; ring: the dancers' feet go round an ellipse
# (middle x, middle y, half width, half depth); trees: the far tree line's foot; river: its first row.
# On the face the ring is shallower, so that the far side's heads stay below the deck, as in the art version.
GEO = {True: {'down': 0, 'ring': (31.5, 49, 25, 5), 'trees': 40, 'river': 55},
       False: {'down': 11, 'ring': (31.5, 56, 25, 3), 'trees': 47, 'river': 60}}


# ---- the sky, the trees, the plaza and the river

SKY = {True: [(0, '#121A40'), (14, '#1A2650'), (28, '#26385E'), (38, '#33496C')],
       False: [(0, '#121A40'), (24, '#1C2A54'), (36, '#2A3E62'), (44, '#33496C')]}
TREE = ('#0E1626', '#152036', '#1E2A40')
GROUND = ('#2A2230', '#34283A', '#3E2E3A', '#4C343C', '#5A3E3E', '#68483F', '#76523F', '#835C42')
BANK = ('#6A5450', '#4A3A40')
WATER = ('#0C1630', '#0F1B38', '#16264A', '#1E3256')


def sky(y, art):
    stops = SKY[art]
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if y <= b:
            return mix(p, q, round((y - a) / (b - a) * 6) / 6)
    return stops[-1][1]


STARS = {True: [(5, 3), (27, 2), (40, 8), (58, 4), (51, 12), (11, 13), (34, 5)],
         False: [(4, 4), (59, 6), (7, 15), (57, 17)]}


def trees(f, art):
    """The far tree line behind the plaza: soft round crowns in two depths."""
    foot = GEO[art]['trees']
    crowns = [(-2, 6), (6, 5), (13, 6), (21, 4), (28, 5), (36, 5), (43, 4), (50, 6), (57, 5), (65, 6)]
    for i, (cx, r) in enumerate(crowns):
        cy = foot - 4 - (i * 7 % 3)
        for y in range(cy - r, foot + 1):
            for x in range(cx - r, cx + r + 1):
                d = math.hypot((x - cx) * 0.9, y - cy)
                if d <= r or (y > cy and abs(x - cx) <= r):
                    if 0 <= x < N and 0 <= y < N:
                        old = f[(x, y)]
                        tone = TREE[0] if (y - cy) > -r * 0.4 else TREE[1]
                        if old not in TREE or TREE.index(old) > TREE.index(tone):
                            f[(x, y)] = tone
    # a lit rim where the crowns face the festival's light
    for x in range(N):
        for y in range(N):
            if f[(x, y)] in TREE and f.get((x, y - 1)) not in TREE and y > 4:
                f[(x, y)] = TREE[2]


def plaza(f, art):
    g = GEO[art]
    cx, cy, a, b = g['ring']
    top, river = g['trees'], g['river']
    for y in range(top + 1, river):
        for x in range(N):
            d = ((x - cx) / 36) ** 2 + ((y - cy + 2) / 11) ** 2
            lit = max(0.0, 1 - d)
            f[(x, y)] = GROUND[min(len(GROUND) - 1, int(lit * len(GROUND)))]
    track = set()                                           # the dancers' path, worn a little paler
    for i in range(720):
        th = 2 * math.pi * i / 720
        track.add((round(cx + a * math.cos(th)), round(cy + b * math.sin(th)) + 1))
    for p in track:
        if p in f and top < p[1] < river - 1:
            f[p] = mix(f[p], '#C89A68', 0.22)
    for x in range(N):                                      # the bank's stone edge
        f[(x, river - 1)] = BANK[0] if (x // 5) % 3 else BANK[1]


def water(f, art):
    river = GEO[art]['river']
    for y in range(river, N):
        for x in range(N):
            f[(x, y)] = WATER[1] if y < river + 2 else WATER[0]
    # still ripples: short lighter dashes, and the festival's light lying on the water by the bank
    for i in range(14):
        y = river + 1 + (i * 5) % (N - river - 1)
        x = (i * 23 + 7) % 60
        for d in range(3 + i % 3):
            if (x + d, y) in f:
                f[(x + d, y)] = WATER[2]
    for x in range(14, 50):
        u = 1 - abs(x - 31.5) / 18
        f[(x, river)] = mix(WATER[1], '#C07848', round(0.36 * u * 4) / 4)
        if x % 3 != 1:
            f[(x, river + 1)] = mix(WATER[1], '#A86444', round(0.22 * u * 4) / 4)


# ---- the yagura

WOOD = ('#2E1E22', '#4A2E26', '#6E4630', '#946038')       # shade .. lit
RED = ('#B02A30', '#D23C3A')
WHITE = ('#D8D0D4', '#F2ECE6')
ROOF = ('#1E1A2C', '#2C2840', '#3E3852', '#7A5A48')
POSTS_UP = (20, 42)            # the outer posts' left columns, two wide
POSTS_LOW = (20, 31, 42)       # under the deck, evenly spaced


def tower(f, art):
    """Roof rows 14-18, upper posts 19-31, the deck's beam 32, the curtain 33-37, the posts below to the
    ground at the ring's middle row (art rows; the face's are `down` lower)."""
    g = GEO[art]
    dy = g['down']
    ground = int(g['ring'][1])
    # the roof: a low hip, wider row by row, its eave lit from below by the lanterns
    for j, (x0, x1) in enumerate(((23, 40), (21, 42), (19, 44), (17, 46))):
        for x in range(x0, x1 + 1):
            c = ROOF[2] if j == 0 else ROOF[1] if j < 3 else ROOF[2]
            put(f, x, 14 + j + dy, c)
    rect(f, 18, 18 + dy, 45, 18 + dy, ROOF[3])
    # the upper posts, from under the roof to the deck
    for x0 in POSTS_UP:
        rect(f, x0, 19 + dy, x0, 31 + dy, WOOD[1] if x0 > 31 else WOOD[2])
        rect(f, x0 + 1, 19 + dy, x0 + 1, 31 + dy, WOOD[0] if x0 > 31 else WOOD[1])
    # the deck's beam, flush with the outer posts
    rect(f, 20, 32 + dy, 43, 32 + dy, WOOD[3])
    # the red and white curtain, in stripes symmetrical about the middle
    for x in range(20, 44):
        stripe = int(abs(x - 31.5) // 2) % 2
        for y in range(33, 38):
            tone = (RED if stripe == 0 else WHITE)[0 if y == 37 or y == 33 else 1]
            put(f, x, y + dy, tone)
    # the posts below, down to the ground
    for x0 in POSTS_LOW:
        rect(f, x0, 38 + dy, x0, ground - 1, WOOD[2])
        rect(f, x0 + 1, 38 + dy, x0 + 1, ground - 1, WOOD[1])
        rect(f, x0, ground, x0 + 1, ground, WOOD[0])


DRUM = ['wLLLLLLw',
        'bbBBBBbb',
        'bBBbbBBb',
        '.bbbbbb.']
DRUM_PAL = {'w': '#5C3424', 'L': '#E8D8B4', 'b': '#8C4428', 'B': '#B05E34'}
DRUMMER = {'h': '#1E1418', 'H': '#4A3640', 's': '#B07650', 'S': '#8C5A3C', 'c': '#2C4C9C', 'C': '#20387A',
           'w': '#EEEAF0', 'k': '#E6CC98'}
HEAD_FRONT = ['.HH.',
              'hssh',
              '.sS.']
HAPPI = ['cwwC',
         'cwCC',
         'ccCC',
         'ccCC']


def drummer(f, art, k):
    """The drummer behind the drum, facing us; the sticks rise and fall in turn on the beat: one up in
    a V beside the head while the other strikes, four frames each."""
    dy = GEO[art]['down']
    side = ((k - 3) // 4) % 2                  # 0: the left stick is up; 1: the right (frames 3, 7, ...)
    lay(f, stamp(HAPPI, DRUMMER, 30, 24 + dy))
    lay(f, stamp(HEAD_FRONT, DRUMMER, 30, 21 + dy))
    for s in (-1, 1):
        sh = (29 if s < 0 else 34, 24 + dy)
        up = (s < 0) == (side == 0)
        if up:                                  # the arm out and up, the stick leaning further out
            elbow, hand = (sh[0] + 2 * s, sh[1] - 1), (sh[0] + 3 * s, sh[1] - 3)
            tip = (hand[0] + 1 * s, hand[1] - 2)
        else:                                   # the arm down to the drum, the stick on its head
            elbow, hand = (sh[0] + 2 * s, sh[1] + 1), (sh[0] + 2 * s, sh[1] + 3)
            tip = (hand[0] - 1 * s, hand[1] + 1)
        for p in line(sh, elbow)[1:]:
            put(f, *p, DRUMMER['C'] if s > 0 else DRUMMER['c'])
        for p in line(elbow, hand)[1:]:
            put(f, *p, DRUMMER['s'])
        for p in line(hand, tip)[1:]:
            put(f, *p, DRUMMER['k'])
    lay(f, stamp(DRUM, DRUM_PAL, 28, 28 + dy))


# ---- the hanging lanterns

LANTERN = ['.cc.',
           'lRRl',
           'lRRl',
           '.cc.']
LANTERN_PAL = {'red': {'c': '#2A1618', 'l': '#C8382E', 'R': '#FF7448'},
               'white': {'c': '#2A1618', 'l': '#E8D4B0', 'R': '#FFF6DC'}}
WIRE = '#0A0812'
# each string: its far end at the panel's edge and how much it sags; the lanterns' places along it (0..1 from
# the roof's corner)
# the roof's corner it starts from (art rows, left side; the right is its mirror)
STRINGS = {True: [((22, 14), (0, 3), 2.0, (0.30, 0.58, 0.86)), ((17, 17), (0, 26), 2.0, (0.30, 0.62, 0.94))],
           False: [((17, 17), (0, 23), 2.0, (0.34, 0.66, 0.98))]}


def string_row(x0, y0, x1, y1, sag, u):
    return y0 + (y1 - y0) * u + 4 * sag * u * (1 - u)


def lanterns(f, art, k):
    """Strings from the roof's corners to the edges, each with lanterns hanging on it. Those clear of the
    clock's space on the face sway a pixel, slowly, out of step with each other."""
    dy = GEO[art]['down']
    n = 0
    for s in (-1, 1):
        for (ax, ay), (ex, ey), sag, places in STRINGS[art]:
            x0, y0 = (ax if s < 0 else N - 1 - ax), ay + dy
            x1 = ex if s < 0 else N - 1 - ex
            for x in range(min(x0, x1), max(x0, x1) + 1):
                u = (x - x0) / (x1 - x0)
                put(f, x, round(string_row(x0, y0, x1, ey, sag, u)), WIRE)
            for i, u in enumerate(places):
                x = round(x0 + (x1 - x0) * u)
                y = round(string_row(x0, y0, x1, ey, sag, u)) + 1
                n += 1
                left = x - 2 if s < 0 else x - 1
                free = art or left + 4 < 10 or left > 54
                phase = (n * 13) % 24
                sway = s if free and ((k // 2 + phase) % 24) < 8 else 0
                kind = 'red' if (i + (s > 0)) % 2 == 0 else 'white'
                glow_on(f, left + 1.5 + sway, y + 1.5, 3.4, '#9C5060', 0.45)
                lay(f, stamp(LANTERN, LANTERN_PAL[kind], left + sway, y))


# ---- the floating lanterns

FLOAT_NEAR = ['tTTt',
              'pPPp',
              'pPPp',
              'bbbb']
FLOAT_FAR = ['tTt',
             'ppp',
             'bbb']
FLOAT_PAL = {'cream': {'t': '#FFE8B8', 'T': '#FFF6DA', 'p': '#F4BE6C', 'P': '#FFD890', 'b': '#3C281E'},
             'rose': {'t': '#FFD0C0', 'T': '#FFE8DC', 'p': '#E8906C', 'P': '#F8B48C', 'b': '#3C281E'}}
# rows: (body's first row below the river's first, sprite, period in px, lanterns per period (offset, colour),
# how far it drifts in a loop: one period)
FLOATS = {True: [(1, FLOAT_FAR, 16, [(5, 'cream')]),
                 (4, FLOAT_NEAR, 24, [(0, 'cream'), (13, 'rose')])],
          False: [(1, FLOAT_NEAR, 24, [(3, 'cream'), (15, 'rose')])]}


def floats(f, art, k):
    """Paper lanterns drifting left to right, downstream, each with a soft reflection under it. A row
    drifts one period a loop, so the loop joins; the near row moves on even frames, the far one on odd."""
    river = GEO[art]['river']
    for row, (top, rows, period, which) in enumerate(FLOATS[art]):
        par = 0 if rows is FLOAT_NEAR else 1
        step = ((k - par) // 2) % POSES
        shift = round(period * step / POSES)
        w = len(rows[0])
        y = river + top
        for off, colour in which:
            for j in range(-1, N // period + 2):
                x = off + shift + j * period - period
                if x + w < 0 or x >= N:
                    continue
                ref = y + len(rows)
                mid = [x + w // 2 - 1, x + w // 2] if w == 4 else [x + 1]
                for i, much in enumerate((0.42, 0.20)):
                    for c in mid:
                        if (c, ref + i) in f and ref + i < N:
                            f[(c, ref + i)] = mix(f[(c, ref + i)], '#F0A058', much)
                lay(f, stamp(rows, FLOAT_PAL[colour], x, y))


# ---- the dancers

# who: skin, its shade, hair, its lit edge, cloth, its shade, obi, collar, legs
KINDS = {
    'elder': dict(s='#DDA880', S='#BC8862', h='#9C98A8', H='#D8D6E2', y='#E6E2F4', Y='#B4B2D4', o='#6A3A62',
                  w='#4A5AA0', t='#4A5AA0', k='#2A1E24'),
    'happi': dict(s='#6E4430', S='#56342A', h='#1C1418', H='#4C3C44', y='#3E6CC0', Y='#2C5096', o='#E8E4EE',
                  w='#F2F0F6', t='#26263C', k='#1A1420'),
    'child': dict(s='#C48654', S='#A06A42', h='#2E1E1A', H='#5C4038', y='#F8A8BC', Y='#D8849C', o='#FFD24C',
                  w='#FFF0F4', t='#D8849C', k='#2A1E24'),
    'woman': dict(s='#8E5C3E', S='#704630', h='#1A1218', H='#5A4250', y='#A6E0D2', Y='#74B4A8', o='#D24848',
                  w='#F4FAF8', t='#74B4A8', k='#2A1E24'),
}
ORDER = ('elder', 'happi', 'child', 'woman')
# facing right; the shoulder is at (2, 3) (the child's at (2, 3) too)
BODY = {
    'elder': ['.HHH.',
              'Hhss.',
              '.hsS.',
              '.yyw.',
              '.yyY.',
              '.ooo.',
              '.ywY.',
              '.yyY.',
              '.wyY.',
              '.yyY.',
              '.k.k.'],
    'happi': ['.HHH.',
              '.hss.',
              '.hsS.',
              '.yyw.',
              '.yyw.',
              '.ooo.',
              '.yyY.',
              '.ttt.',
              '.t.t.',
              '.t.t.',
              '.k.k.'],
    'child': ['.HHH.',
              '.hss.',
              '.hsS.',
              '.yyw.',
              '.ooo.',
              '.yyY.',
              '.yyY.',
              '.k.k.'],
    'woman': ['.HHH.',
              'hhss.',
              'hhsS.',
              '.yyw.',
              '.yyY.',
              '.ooo.',
              '.yyY.',
              '.yYY.',
              '.yyY.',
              '.yyY.',
              '.k.k.'],
}
# the gesture, one pose a step: clap at the chest, both hands up in front, open (front hand forward, back
# hand back and low), hands down. Each: the sleeve's pixels, then the hands', from the shoulder (2, 3).
GESTURE = [
    ([(3, 4)], [(4, 4)]),
    ([(3, 2)], [(4, 1)]),
    ([(4, 3), (0, 4)], [(5, 2), (-1, 5)]),
    ([(3, 5)], [(4, 6)]),
]
M = 12                      # dancers in the ring: the four kinds, three times round
TURN = 2 * math.pi / 3      # how far the ring goes in a loop: four places, one whole set of kinds
GROUPS = 3                  # dancer i changes on frames i % 3, 3 + i % 3, ...: each pose lasts three frames
STEPS = FRAMES // GROUPS    # 16 poses a loop: the gesture four times


def dancer(kind, x, feet, pose, flip):
    """A dancer with the middle of their feet at (x, feet), facing right (or left when flip)."""
    rows = BODY[kind]
    pal = KINDS[kind]
    top = feet - len(rows) + 1
    out = stamp(rows, pal, x - 2, top, flip)
    sleeves, hands = GESTURE[pose]
    sx = -1 if flip else 1
    for (dx, dy), c in [(p, pal['Y']) for p in sleeves] + [(p, pal['s']) for p in hands]:
        out[(x + sx * (dx - 2), top + dy)] = c
    return out


def ring(k, art):
    """Every dancer this frame: (feet row, x, kind, pose, flip), back ones first."""
    cx, cy, a, b = GEO[art]['ring']
    out = []
    for i in range(M):
        step = (k - i % GROUPS) // GROUPS            # -1 .. 15: not wrapped, so the ring stays even
        th = 2 * math.pi * i / M + 0.12 - TURN * step / STEPS
        x = round(cx + a * math.cos(th))
        y = round(cy + b * math.sin(th))
        front = math.sin(th) > 0
        out.append((y, x, ORDER[i % 4], step % 4, not front))
    return sorted(out)


# ---- the picture

def ground_plane(art):
    f = {(x, y): sky(y, art) for y in range(N) for x in range(N)}
    for x, y in STARS[art]:
        f[(x, y)] = mix(sky(y, art), '#E8ECFF', 0.55)
    trees(f, art)
    plaza(f, art)
    water(f, art)
    return f


PLANE = {art: ground_plane(art) for art in (False, True)}


def picture(k, art):
    f = dict(PLANE[art])
    lanterns(f, art, k)
    cy = GEO[art]['ring'][1]
    people = ring(k, art)
    for y, x, kind, pose, flip in people:
        if y < cy:
            lay(f, dancer(kind, x, y, pose, flip))
    tower(f, art)
    drummer(f, art, k)
    for y, x, kind, pose, flip in people:
        if y >= cy:
            lay(f, dancer(kind, x, y, pose, flip))
    floats(f, art, k)
    unplus(f)
    return f


def unplus(f):
    """Where outlines meet in a small plus (a pixel and its four neighbours all darker, or all lighter,
    than its four diagonals), the middle takes the commonest diagonal colour, so no cross is left.
    (From grandparents_kitchen.py.)"""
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
    press(v, frames, name='dance')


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
    bg = sky(0, False)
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
    print('bon dance checks:', found or 'clean')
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




def heads_view(frames=(0, 9, 19), scale=14):
    """Every dancer's head and the drummer's alone at 14x, one row a frame, to judge them as heads."""
    fr = _frames('art')
    rows = []
    for k in frames:
        boxes = []
        for y, x, kind, pose, flip in ring(k, True):
            tall = len(BODY[kind])
            boxes.append((x - 3, y - tall, x + 3, y - tall + 4))
        boxes.append((25, 19, 38, 26))
        tiles = []
        for x0, y0, x1, y1 in boxes:
            x0, y0, x1, y1 = max(0, x0), max(0, y0), min(N - 1, x1), min(N - 1, y1)
            crop = Image.fromarray(fr[k][y0:y1 + 1, x0:x1 + 1].astype('uint8'))
            tiles.append(crop.resize((crop.width * scale, crop.height * scale), Image.NEAREST))
        rows.append(tiles)
    w = max(sum(t.width + 6 for t in r) for r in rows)
    h = max(t.height for r in rows for t in r) + 6
    sheet = Image.new('RGB', (w, h * len(rows)), (36, 36, 36))
    for i, r in enumerate(rows):
        x = 0
        for t in r:
            sheet.paste(t, (x, i * h))
            x += t.width + 6
    out = os.path.join(DESIGNS, SLUG, 'heads-14x.png')
    sheet.save(out)
    return out


KEYS = (0, 4, 8, 12, 18, 24, 32, 42)


def review():
    out = [key_frames(KEYS, 'face'), key_frames(KEYS, 'art'), seam_view('face'), seam_view('art'),
           every_frame('face'), every_frame('art'), panel_view((0, 16, 32)), heads_view()]
    print('review:', ', '.join(out))
    return out


if __name__ == '__main__':
    _, problems, code = build()
    review()
    finish(problems, code)
