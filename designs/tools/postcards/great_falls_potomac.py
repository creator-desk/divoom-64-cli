"""great-falls-potomac: Great Falls, in the Virginia series.

The picture. An April morning over the Potomac. The whole wide river comes out of a hazy far bank in new leaf, with a
few redbuds, breaks on a ledge and crashes down through jagged black rocks in stepped chutes at unlike heights and
slants. The widest, in the middle, drops over three bright lips and lands in a heap of foam at the head of a green-blue
pool. The rocks are violet-black in shade and warm where the low sun on the right catches them. A great blue heron
stands on the near rock.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A kayaker comes along the top of the falls from the right, tips over
the ledge, drops down the main chute, lands in the foam, paddles across the pool and slips away behind the near rock on
the left; the river runs on alone; and the kayaker comes round again. The heron never moves. Frame 0: the drop.

How it is drawn. Each rock is a set of flat faces placed by hand (`LAYERS`), every pixel whole to the face it shows most
of. A chute (`chute`) is given by its two edges and its lips: cream on each lip, blue shade below it, with threads that
follow its course and soft light that slides down them, two rows a pose in the main chute and one in the others, over a
period of sixteen. `boil` heaps the foam at the foot. Kayak and heron are drawn by hand.

The face. The same falls from farther off: the rows are drawn together (`down`), under open sky for the clock and the
date. Nothing at x 10-54 above row 28 moves.

Text, sky, mist, green and redbud ramps and the helpers are the series' own, from virginia_bluebells.py.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'great-falls-potomac'
FRAMES, SPEED = 48, 200
META = {"title": "Great Falls", "category": "nature",
        "description": "A kayaker drops through the white water of Great Falls on the Potomac between black rocks, "
                       "while a heron stands unmoved. #virginia #waterfall #pixelart"}
TEXT = ('#083624', '#600840')

pk.register_ramps({
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    'va_bluebells_far': pk.make_ramp(['#2E6470', '#4E8C84', '#82B29A', '#B6D4B8', '#E0EEDC']),
    # this design's own. Rock: violet-black cracks (0), deep violet shade (1-3), mauve (4-5), dry lit stone (6-8), rims (9-10)
    'va_great_falls_rock': pk.make_ramp(['#17122E', '#2A224C', '#42386A', '#665678', '#947A80', '#C49E8A', '#F2D0AC']),
    # the pool: deep green-blue (0-3), clear jade (4-6), pale shine (7-10)
    'va_great_falls_pool': pk.make_ramp(['#0A3450', '#125A6C', '#22868A', '#58B4A6', '#A4D8C6', '#E6F4E4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the layout, in the art version's columns and rows

# The river from the far ledge to the pool, back to front. A crag: flat faces placed by hand, each its step on the rock ramp
# and its corners (x, row), painted in order; the first is the whole outline in shade. A chute: its edges (row, left, right)
# down its course, its lips' rows, their tilt in rows a column, and how many rows its light slides a pose.
LAYERS = [
    ('crag', [(1.4, [(-1, 21), (9, 20), (14, 21), (22, 19.4), (31, 20.6), (38, 19), (50, 20), (64, 19), (64, 48), (-1, 48)]),
              (4.4, [(21, 20), (28, 19.4), (27, 25), (23, 27), (20, 25)]), (3.0, [(8, 24), (13, 22), (12, 33), (9, 30)])]),
    ('chute', dict(seed=3, edge=[(19, 5, 10), (26, 7, 12), (34, 8, 12), (40, 9, 13)], lips=[19.5, 28], tilt=-0.2, slow=1)),
    ('chute', dict(seed=5, edge=[(18, 11, 23), (24, 11, 22), (31, 10, 20), (39, 8, 18), (49, 8, 19)],
                   lips=[19.5, 26, 36], tilt=0.14, slow=1)),
    ('chute', dict(seed=7, edge=[(18, 55, 62), (25, 54, 61), (33, 51, 58), (48, 45, 55)], lips=[19.5, 27, 37],
                   tilt=0.16, slow=1)),
    ('chute', dict(seed=1, edge=[(17, 33, 47), (24, 31, 47), (33, 27, 46), (49, 19, 42)], lips=[18.5, 25, 34],
                   tilt=0.16, slow=2)),
    # the left bank
    ('crag', [(2.0, [(-1, 14), (3, 12), (5, 16), (7, 20), (7, 25), (8, 29), (8, 36), (11, 40), (12, 50), (-1, 50)]),
              (7.0, [(3, 12), (5, 16), (5, 23), (2, 20)]), (5.0, [(5, 16), (7, 20), (7, 25), (5, 23)]),
              (6.4, [(5, 23), (7, 25), (8, 29), (8, 36), (5, 33)]), (4.4, [(5, 33), (8, 36), (11, 40), (12, 50), (7, 50)]),
              (3.4, [(0, 22), (3, 25), (4, 35), (0, 33)])]),
    # the great middle rock
    ('crag', [(2.4, [(26, 20), (23, 22), (22, 26), (19, 29), (18, 34), (14, 38), (13, 43), (11, 50), (21, 50), (25, 46),
                     (25, 41), (30, 37), (29, 33), (32, 30), (31, 26), (29, 22)]),
              (1.0, [(22, 26), (19, 29), (18, 34), (20, 34), (24, 29)]), (1.0, [(14, 38), (13, 43), (11, 50), (16, 50), (18, 42)]),
              (7.2, [(26, 20), (29, 22), (31, 26), (28, 30), (25, 25)]), (5.6, [(31, 26), (32, 30), (29, 33), (30, 37), (28, 30)]),
              (3.8, [(25, 25), (28, 30), (30, 37), (24, 39), (22, 33)]), (6.2, [(30, 37), (25, 41), (25, 46), (21, 45), (24, 39)]),
              (4.4, [(21, 45), (25, 46), (21, 50), (18, 50)]), (5.2, [(18, 34), (21, 33), (20, 37), (14, 38)])]),
    # the rock between the main chute and the right one
    ('crag', [(2.2, [(53, 18), (51, 19), (49, 23), (46, 25), (45, 30), (43, 33), (43, 38), (41, 43), (40, 50), (48, 50),
                     (49, 45), (48, 41), (52, 37), (51, 32), (55, 28), (54, 24), (56, 21)]),
              (1.0, [(46, 25), (45, 30), (43, 33), (45, 35), (48, 27)]), (1.0, [(43, 38), (41, 43), (40, 50), (43, 50), (44, 41)]),
              (7.2, [(53, 18), (56, 21), (54, 24), (51, 27), (51, 21)]), (5.4, [(54, 24), (55, 28), (51, 32), (49, 31), (51, 27)]),
              (3.6, [(51, 21), (51, 27), (49, 31), (47, 33), (48, 26)]), (6.6, [(49, 31), (51, 32), (52, 37), (48, 41), (46, 37)]),
              (4.4, [(46, 37), (48, 41), (49, 45), (48, 50), (44, 50), (44, 42)])]),
    # small rocks that split the stream
    ('crag', [(1.6, [(36, 17), (34, 19.4), (32, 20.4), (38.4, 20.6), (37.6, 18)]), (6.0, [(36, 17), (37.6, 18), (38.4, 20.6), (36, 20)])]),
    ('crag', [(1.6, [(14, 16.6), (11, 18.4), (9, 20), (17, 20), (16, 18)]), (6.0, [(14, 16.6), (16, 18), (17, 20), (14.4, 19.6)])]),
    ('crag', [(1.4, [(13, 25), (11, 27), (10, 31), (13, 32.6), (15.6, 30), (15, 27)]), (5.6, [(13, 25), (15, 27), (15.6, 30), (13.4, 31)])]),
    ('crag', [(1.4, [(58.4, 24.6), (56.6, 27), (56, 30), (60, 30.6), (60, 27)]), (4.6, [(58.4, 24.6), (60, 27), (60, 30), (58.4, 29)])]),
    # the right bank, all in shade
    ('crag', [(1.8, [(53, 50), (53, 45), (54, 39), (55, 33), (58, 30), (60, 24), (62, 20), (62, 15), (64, 12), (64, 50)]),
              (3.2, [(62, 22), (64, 20), (64, 31), (61, 33), (60, 30)]), (0.8, [(59, 33), (61, 33), (60, 44), (56, 46), (57, 38)]),
              (5.0, [(62, 15), (64, 12), (64, 19), (62, 20)])]),
    # the two near rocks
    ('near', [(2.4, [(-1, 43), (4, 41), (7, 44), (12, 46), (14, 51), (18, 54), (19, 59), (23, 65), (-1, 65)]),
              (8.0, [(-1, 43), (4, 41), (7, 44), (12, 46), (9, 49), (3, 47), (-1, 48)]),
              (5.8, [(12, 46), (14, 51), (18, 54), (19, 59), (23, 65), (14, 65), (12, 57), (9, 49)]),
              (3.6, [(3, 47), (9, 49), (12, 57), (8, 60), (5, 55)]), (1.2, [(8, 60), (12, 57), (14, 65), (7, 65)])]),
    ('near', [(2.0, [(64, 45), (56, 45), (50, 46), (46, 50), (45, 54), (41, 57), (40, 61), (36, 65), (64, 65)]),
              (3.6, [(48, 50), (57, 51), (58, 58), (51, 62), (49, 57)]), (1.2, [(51, 62), (58, 58), (56, 65), (47, 65)]),
              (5.4, [(57, 51), (64, 49), (64, 65), (56, 65), (58, 58)]),
              (8.0, [(50, 46), (64, 45), (64, 49), (57, 51), (48, 50)])]),
]
PLAN = {
    True: dict(sky=[(0, 2.6), (5, 3.6), (10, 5.6), (15, 7.6)], warm=(52, 11, 22), far=13.0, at=(0.0, 1.0), heron=(53, 47),
               pool=47),
    False: dict(sky=[(0, 2.5), (8, 3.0), (18, 4.2), (25, 5.8), (30, 7.6)], warm=(52, 27, 20), far=26.0, at=(16.6, 0.74),
                heron=(53, 47), pool=47),
}


def down(art, row):
    """A row of the art version's layout in this version: the face draws the same falls lower and from farther off."""
    a, k = PLAN[art]['at']
    return a + k * np.asarray(row, float)


# ---- sky and the far bank

# round crowns in new leaf along the far bank: x, rows below its top, radius
CROWNS = [(1, 1, 3.6), (7, 2.2, 3), (13, 1.0, 3.4), (19, 2.4, 2.6), (23, 1.2, 3.2), (29, 2.0, 3.2), (36, 1.4, 3.4), (42, 2.6, 2.6),
          (47, 1.4, 3.6), (53, 2.4, 2.8), (59, 0.8, 3.8), (64, 1.8, 3)]

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['warm']
    s = s + 1.4 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.4 * r)) ** 2)
    return colours('va_sky', whole(s, 3))


def far_bank(im, row):
    """The wooded far bank in the morning haze, in new leaf, with two or three redbuds."""
    top = row - (2.8 if row < 20 else 0.8) + 1.4 * np.cos(XX / 11.0 + 5)            # a hill beyond, plain and blue
    on = YY >= np.round(top)
    im[on] = colours('va_mist', whole(5.4 + 0.2 * (YY - top), 2))[on]
    floor = YY >= row + 2
    im[floor] = colours('va_bluebells_far', 3.0 + 0 * XX)[floor]
    for i, (x, y, r) in enumerate(CROWNS):
        d = np.hypot(XX - x, 1.15 * (YY - row - y)) + 0.8 * (_hash(XX, YY, i) - 0.5)
        form = (0.7 * (XX - x) - (YY - row - y)) / r
        ball = (d < r) & (YY < row + 5)
        im[ball] = colours('va_bluebells_far', whole(4.6 + 1.4 * form, 1))[ball]
    for x, y, r in ((16, 2.2, 2.3), (19.5, 3.2, 1.6), (41, 2.4, 2.0)):
        g = _hash(XX, YY, 17)
        ball = np.hypot(XX - x, 1.2 * (YY - row - y)) < r * (0.7 + 0.5 * g)
        im[ball] = (0.75 * colours('va_redbud', whole(7.2 + 1.2 * (XX - x - YY + row + y) / r, 2))
                    + 0.25 * colours('va_mist', 8.0 + 0 * XX))[ball]


# ---- rock

SUB = 4


def crag_tones(art, faces):
    """A crag of hand-placed flat faces, each pixel whole to the face it shows most of: steps, -1 for none. Faces that catch
    the sun have a bright top edge, and broad worn patches break them up a little."""
    im = Image.new('L', (N * SUB, N * SUB))
    draw = ImageDraw.Draw(im)
    for n, (_, pts) in enumerate(faces):
        draw.polygon([((x + 0.5) * SUB, (float(down(art, y)) + 0.5) * SUB) for x, y in pts], fill=n + 1)
    cells = np.asarray(im).reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)
    votes = np.stack([(cells == t).sum(-1) for t in range(1, len(faces) + 1)], -1)
    on, face = votes.sum(-1) >= SUB * SUB / 2, votes.argmax(-1)
    s = np.array([t for t, _ in faces])[face]
    wear = vn(XX + 0.55 * YY + 9 * face, YY * 0.6, 2.8, 9)
    s = s + np.where(wear > 0.70, 1.0, np.where((wear < 0.27) & (s > 1.5), -1.0, 0))
    above = np.roll(on, 1, 0)
    above[0] = True
    s = s + np.where(on & ~above, np.where(s > 4.6, 2.0, 2.4), 0)
    return np.where(on, np.clip(np.round(s), 0, 10), -1.0)


# ---- water

def chute(art, C, p):
    """White water running down a stepped course: its mask and its steps on va_mist at pose p. Every lip is bright; below it
    the sheet falls into blue shade and boils up pale again at its foot, and soft light bands slide down it."""
    rows = [float(down(art, r)) for r, _, _ in C['edge']]
    lo, hi = np.interp(YY, rows, [q[1] for q in C['edge']]), np.interp(YY, rows, [q[2] for q in C['edge']])
    rag = 0.9 * (vn(YY, 0 * YY, 2.5, 3) - 0.5)
    on = (XX >= np.round(lo + rag)) & (XX <= np.round(hi + rag)) & (YY >= np.floor(rows[0])) & (YY <= rows[-1])
    u = (XX - lo) / np.maximum(1, hi - lo)
    lips = [float(down(art, v)) for v in C['lips']] + [rows[-1]]
    y = YY - C['tilt'] * (XX - (lo + hi) / 2) * 1.0 + 0.8 * (vn(XX, 0 * XX, 2.2, 11) - 0.5)
    s = np.full((N, N), 7.0)
    width = np.interp(YY, rows, [(q[2] - q[1]) for q in C['edge']])
    count = max(2, round(float(width.mean()) / 2.2))
    thread = np.floor(np.clip(u, 0, 0.99) * count + 0.35 * np.sin(YY / 4.0 + C['seed']))
    tone = _hash(thread, 3.0, C['seed']) - 0.5
    for i, (a, b) in enumerate(zip(lips, lips[1:])):
        last = i == len(lips) - 2
        in_ = (y >= a - 0.5) & ((y < b - 0.5) | last)
        d = (y - a) / (b - a)
        t = 7.6 - 3.7 * ease(d * 1.1) + 3.0 * tone * ease(d * 4)
        t = np.where(y - a < 0.8, 9.8, t)
        t = np.where((b - y < 1.6) & (not last), 3.0, t)
        s = np.where(in_, t, s)
    wave = np.cos(2 * math.pi * ((YY - C['slow'] * p) / 16.0 + 0.16 * np.sin(2.1 * thread + C['seed'])))
    s = s + 1.0 * wave * (s < 9.5) - 0.9 * (u < 0.14)
    return on, np.clip(whole(s), 2, 10)


# streaks of foam on the pool: middle, share of the way down it, length, columns drifted a loop, phase
STREAKS = [(27, 0.28, 9, -6, 0.05), (38, 0.36, 7, 5, 0.45), (21, 0.46, 6, -5, 0.65), (33, 0.60, 10, 6, 0.85),
           (26, 0.74, 7, -5, 0.35), (36, 0.86, 6, 4, 0.2), (30, 0.95, 5, 3, 0.6)]


def pool(art, p):
    """The green-blue pool: level strokes, and a few long streaks of foam that drift apart, each brightening once a loop."""
    top = float(down(art, PLAN[art]['pool']))
    d = np.clip((YY - top) / (63 - top), 0, 1)
    s = 4.8 - 2.2 * d + 1.8 * (vn(XX * 0.3 + 3 * _hash(0 * XX, YY, 3), YY, 1.0, 14) - 0.5)
    for x, share, long_, drift, ph in STREAKS:
        t = (p / BEATS + ph) % 1.0
        half = long_ / 2 * math.sin(math.pi * t) ** 0.5
        on = (YY == round(top + share * (63 - top))) & (np.abs(XX - x - round(drift * (t - 0.5))) <= half)
        s = np.where(on, s + 5.0 * math.sin(math.pi * t), s)
    return colours('va_great_falls_pool', whole(np.clip(s, 1, 8.5), 2))


def boil(im, art, p, near):
    """The heap of foam where each chute lands, cream on top and blue below, and the thin foam along the rocks' feet."""
    row = float(down(art, PLAN[art]['pool']))
    k = PLAN[art]['at'][1]
    for x, half, high, seed in BOIL:
        u = (XX - x) / half
        knob = np.abs(np.sin(XX * 0.75 + seed)) + 0.8 * vn(XX, 0 * XX, 2.0, seed)
        crest = row + 1 - k * high * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (0.55 + 0.35 * knob)
        foot = row + 2.6 * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + 0.8 * vn(XX, 0 * XX, 2.4, seed + 2)
        on = (np.abs(u) < 1) & (YY >= np.round(crest)) & (YY <= np.round(foot)) & ~near
        d = (YY - crest) / np.maximum(foot - crest, 1)
        wave = np.cos(2 * math.pi * (p / 16.0 + 0.11 * XX + 0.1 * YY))
        s = 9.6 - 3.4 * d + 0.8 * wave - 0.8 * (vn(XX, YY, 2.2, seed + 4) > 0.6)
        im[on] = colours('va_mist', np.clip(whole(s), 5, 9))[on]


def mist(im, art, p, rock):
    """Soft spray hanging over the foot of the falls, drifting and thinning once a loop."""
    for x, row, rx, ry, a, ph in SPOTS:
        y = float(down(art, row))
        u = 2 * math.pi * (p / BEATS + ph)
        cx = x + 2.0 * math.sin(u)
        q = np.hypot((XX - cx) / rx, (YY - y) / (ry * (1 + 0.15 * math.cos(u))))
        k = a * (0.75 + 0.25 * math.cos(u)) * ease(1.25 - q + 0.9 * (vn(XX - cx, YY * 1.3, 4, 21) - 0.5))
        k = whole(k * ~rock, 8)[..., None]
        im[:] = im * (1 - k) + arr(ramp('va_mist', 9)) * k


# the heaps of foam: middle, half width, height, seed
BOIL = [(51, 6.5, 3.5, 4), (12, 6, 3.5, 9), (30, 13, 5.5, 2)]
SPOTS = [(30, 43, 11, 4.5, 0.55, 0.0), (14, 44, 5, 3.2, 0.45, 0.3), (50, 44, 5, 3.2, 0.4, 0.6)]

# ---- the kayaker and the heron

BOAT = {'r': '#F0542C', 'R': '#A82838', 'o': '#FF8A4C', 'h': '#FFD23C', 'H': '#C88A24', 's': '#D8987A', 'j': '#1E6E9C',
        'k': '#174468', 'p': '#2A2148', 'P': '#E89018'}
KAYAK = {
    'far': ['..h....', '..jk.p.', 'rrjrrr.', '.RRRR..'],
    'tip': ['.......rr', '..hh.rrR.', '..hsrrR..', '.pjkrR...', '.rjrR....', 'rrrR.....', 'rR.......'],
    'mid': ['........rrr',
            '..hh...rrR.',
            '..hH.orrR..',
            'P.sk.rrR...',
            '.pjjkrR....',
            '..jjkR.....',
            '.orrR......',
            'orrR.......',
            'rRR........'],
    'drop': ['...........rrr',
             '....hhh...rrrR',
             '.P..hhH..rrrR.',
             '.PP.ssk.rrrR..',
             '..ppjjjkrrR...',
             '....jjjkrR....',
             '...orjkrR.....',
             '..orrrrR......',
             '.orrrrR.......',
             'orrrRR........',
             'rrrR..........',
             '.RR...........'],
    'land': ['....hh......',
             '....hH...P..',
             '...jjk..p...',
             '..jjjkorrrR.',
             '.pjjorrrRR..',
             'Poorrrrr....',
             'orrrRR......',
             '.RR.........'],
    'glide': ['.....hh.....',
              '.....hH..P..',
              '....jjk.p...',
              '...jjjkk....',
              '.ppojkrrrrr.',
              'PoorrrrrrRR.',
              '..RRRRRRR...'],
    'pull': ['.....hh.....',
             '.....hH.....',
             '..P.jjk.....',
             '...pjjkk....',
             '..oorjjkrrr.',
             '.orrrrrpRRR.',
             '..RRRRRRPR..'],
}
HERON = ['...wwwk...',
         'yybwwwwkk.',
         '....ww.k..',
         '....ww....',
         '...ww.....',
         '..www.....',
         '..wwgg....',
         '..wwgggG..',
         '...wgggGG.',
         '...wggGGGd',
         '....gGGGdd',
         '.....gG..d',
         '.....l.l..',
         '.....l.l..',
         '.....l.l..']
INK = {'k': '#5868B4', 'w': '#F2F0F4', 'y': '#FFC24A', 'b': '#F0A030', 'g': '#B4C0E2', 'G': '#8898C8', 'd': '#4C5490', 'l': '#4A3A5C'}

# the kayak's way: pose of the loop, sprite, its middle (x, row in the art layout)
WAY = {21: ('far', 63, 16.5), 22: ('far', 60, 16.5), 23: ('far', 57, 16.5), 24: ('far', 54, 16.5), 25: ('far', 51, 16.5),
       26: ('far', 48.5, 16.5), 27: ('far', 46, 17), 28: ('tip', 44, 19.5), 29: ('tip', 43, 23), 30: ('mid', 41.5, 26.5),
       31: ('drop', 40, 30), 0: ('drop', 38, 33), 1: ('drop', 36, 37.5), 2: ('drop', 33.5, 42), 3: ('drop', 31, 46),
       4: ('land', 29, 49.5), 5: ('land', 27, 51), 6: ('glide', 25, 52.5), 7: ('glide', 23, 53), 8: ('pull', 20.5, 53.5),
       9: ('pull', 18, 54), 10: ('glide', 15, 54.5), 11: ('glide', 12, 55)}
# spray thrown up where the bow goes in: pose, (columns and rows from the kayak's middle, step on va_mist)
SPRAY = {3: [(-8, 2, 9), (-9, 0, 8), (-7, 4, 9), (-6, 5, 8)],
         4: [(-7, 1, 9), (-8, -1, 9), (-9, -3, 8), (-7, 3, 9), (-6, 4, 9), (-5, 4, 8), (-10, 1, 7), (5, 3, 8), (6, 2, 9)],
         5: [(-8, 2, 9), (-9, 0, 8), (-7, 4, 8), (-11, 2, 7), (6, 3, 9), (7, 3, 8), (8, 2, 8)],
         6: [(-9, 3, 7), (7, 3, 8), (8, 3, 8), (9, 2, 7)]}


def stamp(im, rows, x0, y0, legend, ok=None):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch in legend and 0 <= x < N and 0 <= y < N and (ok is None or ok[y, x]):
                im[y, x] = arr(legend[ch])


def kayak(im, art, p, ok):
    """The kayaker at pose p where no rock hides it, and nothing at all once only a scrap would show."""
    if p not in WAY:
        return
    pose, x, row = WAY[p]
    rows = KAYAK[pose]
    x0, y0 = int(round(x - len(rows[0]) / 2)), int(round(float(down(art, row)) - len(rows) / 2))
    if not art:
        y0 = max(y0, 28)                                    # nothing moves above row 28 beside the clock
    all_ = [(x0 + i, y0 + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch in BOAT]
    seen = [q for q in all_ if 0 <= q[0] < N and 0 <= q[1] < N and ok[q[1], q[0]]]
    if len(seen) < 0.6 * len(all_):
        return
    stamp(im, rows, x0, y0, BOAT, ok)
    for dx, dy, s in SPRAY.get(p, ()):
        q = int(round(x + dx)), int(round(float(down(art, row)) + dy))
        if ok[q[1], q[0]]:
            im[q[1], q[0]] = arr(ramp('va_mist', s))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        far_bank(im, P['far'])
        _STILL[art] = im, [(kind, crag_tones(art, v) if kind != 'chute' else v) for kind, v in LAYERS]
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, layers = still(art)
    im = back.copy()
    top = float(down(art, 16.2))
    on = YY >= round(top)
    im[on] = colours('va_mist', whole(7.2 - 0.3 * (YY - top), 2))[on]
    done = False
    cover = np.zeros((N, N), bool)
    for kind, v in layers:
        if kind == 'near' and not done:
            on = YY >= float(down(art, P['pool']))
            done = True
            im[on] = pool(art, p)[on]
            near = v >= 0
            mist(im, art, p, cover | near)
            boil(im, art, p, near)
            kayak(im, art, p, ~near & ~cover)
        if kind == 'chute':
            on, s = chute(art, v, p)
            im[on] = colours('va_mist', s)[on]
            cover &= ~on
        else:
            on = v >= 0
            im[on] = colours('va_great_falls_rock', v)[on]
            cover |= on
    x, foot = P['heron']
    foot = int(round(float(down(art, foot))))
    stamp(im, HERON, x, foot - len(HERON) + 1, INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    skies = {'morning': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:26, 32]} | set(BOAT.values()) | set(INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
