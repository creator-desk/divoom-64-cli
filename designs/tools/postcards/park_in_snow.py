"""park-in-snow: Snow in the Park, Winter Postcards (a spare idea, undated). The low sun of a late winter afternoon stands
between the towers of a city of our own and pours over a park hill. The snow is gold where the light lies and clear blue in
the long shadows of bare trees, which fan out from under the sun and stripe the whole slope. At the foot of the hill a small
stone bridge crosses a frozen stream, with an old park lamp at its far end and a grey squirrel on the low end stone of its wall.

The story, once a loop (48 frames at 200 ms): frame 0 shows a child in a raspberry snowsuit on a wooden sledge in the middle of the slope. She
swings out over the bridge in a fan of snow and is gone (3-12). Two friends follow on a long sledge (5), lean too far (11) and
roll off into a drift (14); two hats come up out of it (20), then two happy faces (23). Past them, slowest of all and very
upright, comes a grown-up in a bottle-green coat and a beret, seated on a tea tray (15-33), hands on the knees, turning once on the way, and stops in front
of the squirrel. They look at each other, and the squirrel raises a nut like a mark out of ten (36-39). The park lamp warms to
amber (31-38) and sinks again (41-48). The grown-up glides on over the bridge as straight as before, the friends run back up
the hill with their sledge (35-46), and the first sledge comes out from behind the great tree (36) and down to where the loop
began.

How it is drawn: each tree is one list of limbs, used for the tree and again for its shadow on the snow (skeleton(),
shadow_strokes()), and small swells of the ground bend the shadows so that none is a bar. Every limb forks and rises: nothing
crosses. Snow is one ramp in the sun and another in shadow, with a lilac edge between them. A rider takes the light of the
place under the sledge in three soft steps (light_at()). Everything moves on the shared beat of three frames, two that may
change and a third that holds; the friends keep it a frame early and the grown-up a frame late, so that less moves at once.
The sun's gold deepens by a step and eases back (16-46).

The face keeps the sky above row 28 still between columns 10 and 54: there the towers stand low, and only one tower and the
great tree rise, in the side columns. The art version raises the towers to row 8 and lifts the hill."""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'park-in-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Snow in the Park", "category": "creative",
        "description": "Sledges race through long blue shadows on a golden hill in a city park, and the last rider comes "
                       "down on a tea tray. #sledding #snow #pixelart"}
TEXT = pk.TEXT
SKY = {False: [(0, '#86B4E8'), (10, '#A6C4EA'), (19, '#CFD2E2'), (27, '#F2D8C4'), (34, '#FFDC9C'), (44, '#FFCC80'),
               (63, '#FFCC80')],
       True: [(0, '#78AAE6'), (7, '#9CBEEA'), (14, '#CDD0E2'), (21, '#F4D6BE'), (28, '#FFDA98'), (40, '#FFCA7E'),
              (63, '#FFCA7E')]}

pk.register_ramps({
    # snow in the sun: peach where the ground turns away, gold, then cream; and snow in shadow, clear blue throughout
    'wp_park_gold': pk.make_ramp(['#E89A86', '#F6B488', '#FFCC8A', '#FFDE9C', '#FFEDBE', '#FFF8DE']),
    'wp_park_blue': pk.make_ramp(['#3A50A8', '#5068C0', '#6A86D6', '#86A4E6', '#A8C0F0', '#CCDAF6']),
})

SUN = {False: (25.5, 32.5, 3.3), True: (25.5, 25.5, 4.2)}


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds. 32 steps a loop."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = 32


def curve(points, x):
    """A smooth height through points sorted by x."""
    if x <= points[0][0]:
        return float(points[0][1])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            t = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * (t * .5 + smoothstep(t) * .5)
    return float(points[-1][1])


# ---- the land

CREST = {False: [(0, 47), (14, 46), (26, 46), (32, 44.5), (40, 41), (50, 37.5), (58, 35.5), (64, 34.5)],
         True: [(0, 46), (14, 45), (26, 44.5), (32, 42), (40, 36.5), (50, 31), (58, 28), (64, 26.5)]}


def crest(x, art):
    return curve(CREST[art], x)


def lift(x, y, art):
    """How far the art version raises a place on the hill drawn for the face: all of it at the crest, nothing at the foot."""
    if not art:
        return y
    a, b = crest(x, False), crest(x, True)
    return y - (a - b) * max(0.0, min(1.0, (58 - y) / (58 - a)))


# ---- bare trees: one skeleton each, used for the tree and again for its shadow

# Limbs as lines of (height, sideways) points out of 20, with a width at each end. Every limb rises and forks off at its own
# height, so nothing crosses.
LIMBS = {
    'd': [([(0, 0), (9, .2)], 2.0, 1.6), ([(8, 0), (13, -3.2), (20, -5)], 1.3, .9), ([(9, .2), (13, 3), (17, 7.5)], 1.2, .9)],
    'a': [([(0, 0), (5, .2), (8.5, -.3)], 1.9, 1.5), ([(8, -.2), (11.5, -2.4), (15, -3.4), (20, -2.9)], 1.2, .8), ([(12.5, -2.8), (16, -7)], .9, .8),
          ([(7, 0), (11, 2.6), (18, 3.6)], 1.2, .8), ([(12.6, 2.9), (15.4, 6.6)], .9, .8)],
    'b': [([(0, 0), (5, -.3), (7, .2)], 1.9, 1.5), ([(6.5, .1), (11, -2.8), (16, -4)], 1.2, .8),
          ([(6.5, .2), (11, 2), (15, 2.2), (20, 3.6)], 1.2, .8), ([(13, 2.2), (17, 7)], .9, .8)],
    'c': [([(0, 0), (5, .1), (8.2, -.3)], 2.5, 2.0), ([(7.6, -.2), (11, -1.9), (15, -2.3), (19, -3.2)], 1.5, .9),
          ([(11.5, -2.0), (14.6, -4.2)], 1.0, .8), ([(8, -.3), (12, 1.2), (16, .9), (20, 1.6)], 1.6, .9), ([(12, 1.2), (15, 3.4), (18, 3.7)], 1.1, .8),
          ([(5.5, .2), (9, -3.6), (11.5, -5.4)], 1.2, .8), ([(6.4, .2), (9.4, 3.2), (11, 5)], 1.2, .8)],
}


def skeleton(name):
    """Strokes (h0, u0, h1, u1, w0, w1) of a bare tree 20 high."""
    out = []
    for pts, w0, w1 in LIMBS[name]:
        n = len(pts) - 1
        for i in range(n):
            (h0, u0), (h1, u1) = pts[i], pts[i + 1]
            out.append((h0, u0, h1, u1, w0 + (w1 - w0) * i / n, w0 + (w1 - w0) * (i + 1) / n))
    return out


def ink(strokes, over=4):
    """How much of each pixel the strokes (x0, y0, x1, y1, w0, w1) cover."""
    q = (np.arange(N * over) + .5) / over
    X, Y = np.meshgrid(q, q)
    full = np.zeros_like(X, bool)
    for x0, y0, x1, y1, w0, w1 in strokes:
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((X - x0) * dx + (Y - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        full |= np.hypot(X - x0 - t * dx, Y - y0 - t * dy) < (w0 + (w1 - w0) * t) / 2
    return full.reshape(N, over, N, over).mean(axis=(1, 3))


# (x, base row on the face, height on the face, height in the art, limbs, thickness)
TREES = [(26.5, 46.6, 8.5, 10, 'd', .7), (47.5, 41.0, 13, 22, 'b', .85), (59.5, 40.0, 30, 36, 'c', 1.2)]
FROM = (22.0, 14.0)                 # the shadows fan out from under the sun, seen on ground that tilts towards us


def tree_strokes(t, art):
    x, y, hf, ha, name, w = t
    g = (ha if art else hf) / 20
    y = lift(x, y, art)
    return [(x + u0 * g, y - h0 * g, x + u1 * g, y - h1 * g, max(.9, w0 * w), max(.85, w1 * w)) for h0, u0, h1, u1, w0, w1 in skeleton(name)]


def shadow_strokes(x, y, name, length, width=1.0):
    """The same tree lying on the snow: away from the sun, longer than the tree is tall and wider as it nears us."""
    dx, dy = x - FROM[0], y - FROM[1]
    d = math.hypot(dx, dy)
    dx, dy = dx / d, dy / d
    out = []
    for h0, u0, h1, u1, w0, w1 in skeleton(name):
        p = []
        for h, u in ((h0, u0), (h1, u1)):
            g = 1 + h / 20
            along = h / 20 * length * (.75 + .25 * h / 20)
            p.append((x + dx * along + dy * u * g * width, y + dy * along - dx * u * g * width * .8, g))
        (ax, ay, ga), (bx, by, gb) = p
        out.append((ax, ay, bx, by, (.5 + w0) * ga * width, (.5 + w1) * gb * width))
    return out


# ---- the city

MAT = {  # face, its darker side, the edge that takes the sun, windows in shade
    'rose': ('#C08AA6', '#A8749A', '#FFC49C', '#A06C96'),
    'honey': ('#D2A08E', '#B98690', '#FFD69A', '#B07E8A'),
    'lilac': ('#A48CBE', '#8C78B2', '#F6BCA8', '#866FAC'),
    'far': ('#E6B8AE', '#DAA8AC', '#FFD8A8', '#D6A4AA'),
}
# (x0, x1, top, shape, material, lit windows); the first are the far ones
CITY = {
    False: [(11, 15, 30, 'flat', 'far', ()), (30, 34, 31, 'flat', 'far', ()), (39, 44, 29, 'step', 'far', ()),
            (52, 56, 30, 'flat', 'far', ()),
            (0, 8, 9, 'step', 'lilac', ((3, 22), (5, 22), (3, 30))),
            (15, 21, 28, 'step', 'rose', ((17, 35), (19, 39))), (8, 13, 34, 'flat', 'honey', ((10, 37),)),
            (32, 38, 29, 'spire', 'honey', ((36, 35),)), (43, 49, 31, 'slab', 'lilac', ((45, 34),)),
            (55, 63, 22, 'flat', 'rose', ((57, 26), (61, 30)))],
    True: [(10, 14, 22, 'flat', 'far', ()), (30, 34, 21, 'flat', 'far', ()), (41, 45, 16, 'step', 'far', ()),
           (52, 56, 17, 'flat', 'far', ()),
           (0, 8, 11, 'step', 'lilac', ((3, 20), (5, 20), (3, 28))),
           (14, 21, 14, 'step', 'rose', ((16, 24), (18, 24), (18, 32))), (9, 13, 30, 'flat', 'honey', ((10, 34),)),
           (32, 39, 8, 'spire', 'honey', ((34, 22), (36, 27), (34, 32))), (44, 50, 19, 'slab', 'lilac', ((46, 23),)),
           (55, 63, 13, 'flat', 'rose', ((57, 18), (61, 23)))]}


def roof(shape, x, x0, x1, top):
    """The first row of a tower in column x."""
    i = min(x - x0, x1 - x)
    if shape == 'step':
        return top + (6 if i == 0 else 3 if i == 1 else 0)
    if shape == 'spire':                                   # a steep pyramid on a shoulder, its tip one pixel and no side arm
        return top + (0, 2, 4, 6)[min(3, abs(2 * x - x0 - x1) // 2)] if i else top + 9
    if shape == 'slab':
        return top + (x - x0) // 3
    return top


def city(im, art, warm):
    for x0, x1, top, shape, mat, lights in CITY[art]:
        face, dark, edge, win = MAT[mat]
        sunny = x1 if x1 < SUN[art][0] else x0             # the side towards the sun
        for x in range(x0, x1 + 1):
            t = roof(shape, x, x0, x1, top)
            for y in range(t, 50):
                haze = max(0.0, min(.6, (y - (30 if not art else 24)) / 26))
                c = face
                if x == sunny:
                    c = edge
                elif mat != 'far' and abs(x - sunny) >= x1 - x0 - 1:
                    c = dark
                elif mat != 'far' and (x - x0) % 2 == 1 and (y - top) % 3 == 1 and y > t + 1:
                    c = win
                put(im, x, y, mix(c, '#FFD0A0', round(haze * 6) / 6))
            put(im, x, t, '#FFF2D8' if abs(x - sunny) < (x1 - x0) / 2 else '#E6D4EC')   # snow on the roof
        for x, y in lights:
            for q in range(2):
                for r in range(2):
                    put(im, x + q, y + r, mix('#FFD060', '#FFC040', warm) if r else mix('#FFE890', '#FFD860', warm))


def sun(im, art, warm):
    sx, sy, r = SUN[art]
    for y in range(N):
        for x in range(N):
            if not art and y < 28 and 10 <= x <= 54:
                continue
            d = math.hypot(x + .5 - sx, y + .5 - sy)
            if d < r:
                put(im, x, y, '#FFFCE4' if d < r - 1 else '#FFF0B4')
            elif d < r * 3.6:
                q = 1 - (d - r) / (r * 2.6)
                fade = 1 if art else min(1.0, (y - 27) / 3)
                put(im, x, y, '#FFEDA6', .75 * q ** 1.5 * fade)


# ---- the ground

PATH = [(64, 35.0), (57, 38.0), (50, 43.0), (42, 47.5), (35, 50.0), (27, 49.2), (22, 47.6), (14, 47.0), (9, 47.0), (0, 49.4),
        (-14, 53.0)]
DRIFT = (49.0, 55.5)                # the snowdrift: its middle and its top row


def drift_top(x):
    u = x - DRIFT[0]
    return DRIFT[1] + (.045 * u * u if u < 0 else .024 * u * u) + .7 * math.sin(x / 2.3)


def relief(x, y):
    """Small swells of the slope, in rows: they bend the long shadows, so that no stripe is a bar."""
    return 1.5 * math.sin(x / 5.5 + y / 9) + 1.0 * math.sin(y / 4.2 - x / 11 + 1)


_LAND = {}


def land(art):
    """How much of each pixel of snow lies in the trees' shadow, 0..1, worked out once for each version."""
    if art in _LAND:
        return _LAND[art]
    strokes = []
    for x, y, name, far, width in SHADOWS:
        strokes += shadow_strokes(x, lift(x, y, art), name, far, width)
    flat = ink(strokes)
    shade = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            q = int(round(x + .9 * math.sin(y / 3.6 + 1))), int(round(y - relief(x, y) * .7))
            if 0 <= q[0] < N and 0 <= q[1] < N:
                shade[y, x] = flat[q[1], q[0]]
    _LAND[art] = shade
    return shade


# (where a tree stands, its limbs, how long its shadow is, how broad); two of them stand just behind the crest
SHADOWS = [(27.0, 46.6, 'd', 30, 1.0), (41.0, 41.5, 'b', 40, 1.15), (47.5, 41.0, 'b', 44, 1.1), (53.5, 37.0, 'a', 46, 1.2),
           (59.5, 40.0, 'c', 40, 1.2)]


def snow(level, shade, warm):
    """Snow at a light level 0..10, in the sun (shade 0), in shadow (1) or at its edge. The late sun is a step or so deeper when warm."""
    gold = arr(pk.shade('wp_park_gold', level - 1.1 * warm))
    if shade <= 0:
        return gold
    blue = arr(pk.shade('wp_park_blue', level * .72))
    return blue if shade >= 1 else (gold + blue) / 2 + np.array([4.0, -14.0, 14.0])      # the edge is lilac, not grey


def ground(im, art, warm):
    shade = land(art)
    for x in range(N):
        top = crest(x, art)
        for y in range(int(math.floor(top)), N):
            d = y - top
            lv = 8.0 - .07 * d + 1.1 * math.sin(x / 6.5 + y / 5.0 + .4 * math.sin(y / 3)) * min(1, d / 5)
            if d < 1.2:
                lv = 9.6
            s = shade[y, x]
            s = 1.0 if s > .55 else .5 if s > .25 else 0.0
            if x < 20 and y < 60:                          # the towers' own shadow lies over the far bank
                e = 17.5 + (y - top) * .2
                s = 1.0 if x < e else .5 if x < e + 1 else s
                lv = 7.4 if d < 1.2 else 5.6 - .25 * d
            put(im, x, y, snow(round(lv * 1.5) / 1.5, s, warm), 1.0 if d >= 0 else 1 - (top - y))


def far_bank(im, art, warm):
    """The park beyond the stream: a low haze of bare bushes at the foot of the towers."""
    for x in range(0, 36):
        t = crest(x, art) - 2.4 - 1.6 * vnoise(x, 1, 3.2, 4)
        for y in range(int(t), int(crest(x, art)) + 1):
            put(im, x, y, mix('#C88C96', '#FFC890', max(0, 1 - abs(x - SUN[art][0]) / 12)), min(1, y + 1 - t))


ARCH = (11.5, 59.0, 6.2)


def ice(im, warm):
    """The frozen stream: blue in the shade of the bridge, with the low sun coming through under the arch."""
    for y in range(50, N):
        t = max(0, (y - 56) / 8)
        a, b = 6.0 - 5.0 * t * t, 17.0 + 4.0 * t * t
        for x in range(N):
            if a <= x + .5 <= b:
                edge = min(x + .5 - a, b - x - .5)
                put(im, x, y, '#4A78C0' if edge < 1 or y < 55 else '#5E9CD2' if edge < 2.4 else '#86C4E0')
    for y, x0, x1 in ((55, 8, 15), (56, 8, 15), (57, 9, 15), (59, 9, 14), (60, 9, 15), (62, 8, 13)):
        for x in range(x0, x1 + 1):
            put(im, x, y, '#FFE2A2' if y < 60 else '#E8E4C4', 1 if x0 < x < x1 else .6)


def parapet(x):
    """The wall's top row: a low hump over the arch."""
    return 48.6 + 3.4 * ((x - 11.5) / 11.5) ** 2


def bridge(im, warm):
    """One round arch, its near side in shade; snow lies along the wall and catches the sun."""
    cx, cy, r = ARCH
    for x in range(0, 20):
        t = int(parapet(x + .5))
        foot = 60.4 + .8 * math.sin(x * 1.3)
        for y in range(t, N):
            d = math.hypot(x + .5 - cx, y + .5 - cy)
            if d < r or y > foot or (y >= cy and abs(x + .5 - cx) < r):
                continue
            if d < r + 1.7:                                # the ring of wedge stones, one tone lighter than the wall
                c = '#D8A8A8' if int((math.atan2(y + .5 - cy, x + .5 - cx) + 4) * 4.3) % 2 else '#C090A2'
            else:
                row = (y - t) // 2
                c = '#735A92' if (x + row * 2) % 5 == 0 else '#8A6CA0' if row % 2 else '#80649A'
            put(im, x, y, c)
        for y, c in ((t - 2, snow(9.6, 0, warm)), (t - 1, snow(6.5, 0, warm)), (t, '#66508A')):
            put(im, x, y, c)
    for y in range(int(parapet(19.5)) + 1, 61):            # its end takes a little of the sun
        put(im, 19, y, '#C898A0')
    for x in range(20, 27):                                # the wall steps down to a low end stone, where the squirrel sits
        for y in range(56, 62):
            put(im, x, y, snow(9.6, 0, warm) if y == 56 else snow(6.5, 0, warm) if y == 57 and x < 26 else
                '#E0B0A4' if x == 26 else '#66508A' if y == 58 else '#735A92' if (x + y // 2) % 4 == 0 else '#8A6CA0')


def lamp(im, art, g):
    """An old park lamp at the bridge's far end: iron, a little roof of snow, glass that warms by way of rose."""
    x, top = 4, 28 if not art else 25
    for y in range(top + 8, 50):
        put(im, x, y, '#2E2450')
    for y in range(44, 50):
        for q in (x - 1, x + 1):
            put(im, q, y, '#4C3A68')
    rows = ['..S..', '.SSS.', 'iiiii', '.ohh.', '.hwh.', '.ohh.', '.iii.', '..i..']
    cold = {'o': '#7C86BC', 'h': '#A8B2DA', 'w': '#C6CEEA'}
    mid = {'o': '#C0688A', 'h': '#E08A86', 'w': '#F4AC94'}
    full = {'o': '#F0902C', 'h': '#FFBC48', 'w': '#FFF2B4'}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            q = x - 2 + i, top + j
            if ch == 'i':
                put(im, *q, '#2E2450')
            elif ch == 'S':
                put(im, *q, '#FFF0D2')
            elif ch != '.':
                put(im, *q, mix(cold[ch], mid[ch], g * 2) if g < .5 else mix(mid[ch], full[ch], g * 2 - 1))


def halo(im, art, g):
    top = 28 if not art else 25
    for y in range(N):
        for x in range(0, 18):
            d = math.hypot(x - 4, y - top - 4) / 11
            if d < 1 and (art or x < 9 or y >= 29):
                put(im, x, y, '#FFB04C', .62 * g * (1 - d) ** 1.3)


def trees(im, art, which):
    for i in which:
        t = TREES[i]
        if art not in _TREE:
            _TREE[art] = {}
        if i not in _TREE[art]:
            _TREE[art][i] = ink(tree_strokes(t, art))
        c = _TREE[art][i]
        for y, x in zip(*np.nonzero(c > .28)):
            if not art and y < 28 and 10 <= x <= 54:
                continue
            edge = c[y, x - 1] < .28 if x else False
            put(im, x, y, '#B46A5E' if edge and y > 12 and c[y, min(63, x + 1)] > .28 else '#5A3A62' if c[y, x] > .5 else '#7A5474')


_TREE = {}


# ---- the story: where everyone is at each step of the beat

def along(points, u):
    """The place at a share u of a path's length, and the path's slope there (rows per column)."""
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:])]
    d = max(0.0, min(1.0, u)) * sum(seg)
    for (a, b), q in zip(zip(points, points[1:]), seg):
        if d <= q:
            t = d / q
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (b[1] - a[1]) / (b[0] - a[0])
        d -= q
    a, b = points[-2:]
    return b[0], b[1], (b[1] - a[1]) / (b[0] - a[0])


def route(x):
    """The sledge run at column x: (row on the face, slope)."""
    for (x0, y0), (x1, y1) in zip(PATH, PATH[1:]):
        if x1 <= x <= x0:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0), (route_y(x + 3) - route_y(x - 3)) / 6
    return PATH[-1][1], 0.0


def route_y(x):
    for (x0, y0), (x1, y1) in zip(PATH, PATH[1:]):
        if x1 <= x <= x0:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return PATH[0][1] if x > PATH[0][0] else PATH[-1][1]


# the red sledge's column at steps 24..40 (32 is frame 0), and the tea tray's at steps 8..35
RED_X = [61, 59, 57, 54.5, 52, 49.5, 47, 44.4, 40, 36, 31, 26, 21, 15, 9, 2, -5]
TRAY_X = [61, 59, 57, 54.5, 53, 51.5, 50, 48.5, 47, 45, 42.5, 40, 38, 36.5, 35, 35, 35, 35, 33, 30.5, 27.5, 24, 20.5, 16.4, 13, 8.5, 2, -7]
PAIR = [(60, 37.5), (56.5, 40.8), (54.4, 43.6), (54, 44.6), (52, 48.3), (50.5, 52)]          # steps 4..9


def at_step(b, first, places):
    """What a list that starts at step `first` holds at step b of the loop, or None."""
    for q in (b, b + STEPS):
        if first <= q < first + len(places):
            return places[q - first]
    return None


# ---- people

RED = {'p': '#FFF4DC', 'h': '#4CCFA8', 'H': '#FFF4DC', 's': '#FFC89C', 'S': '#F09A84', 'd': '#3A1838', 'r': '#5E2C34', 'k': '#4CCFA8',
       'j': '#DE2C70', 'J': '#A01C5C', 'm': '#4CCFA8', 'l': '#C4246A', 'b': '#7A4628'}
TEAL = {'p': '#FFF2D8', 'h': '#12A8A0', 'H': '#0A7484', 's': '#E8AC84', 'S': '#D08478', 'd': '#2A1430', 'r': '#54303C', 'k': '#FF7A3C',
        'j': '#1CB8AC', 'J': '#0C7C8C', 'm': '#FF7A3C', 'l': '#3C3C78', 'b': '#22204C'}
YELLOW = {'p': '#E8447C', 'h': '#FFC81E', 'H': '#E0901C', 's': '#A8684C', 'S': '#945048', 'd': '#200E24', 'r': '#22121E', 'k': '#E8447C',
          'j': '#FFCE28', 'J': '#E0941E', 'm': '#E8447C', 'l': '#5A3C80', 'b': '#22204C'}
ELDER = {'n': '#C4502C', 'N': '#943424', 's': '#FFCCA4', 'S': '#F0A088', 'd': '#2E1230', 'r': '#C2BED0', 'R': '#8E8AA6', 'y': '#FFF4DC',
         'Y': '#DDB488', 'e': '#C05A50', 'P': '#1E7050', 'Q': '#12503F', 'L': '#3C9468', 'm': '#C4502C', 'k': '#5868A0', 'b': '#4A2A34'}

# facing left, the way they ride
KID = ['..pp.....',
       '..hhh....',
       '.HHHHH...',
       '.hhhhhr..',
       '.sdssr...',
       '.sSss....',
       '..kkkk.kk',
       '..jjjjJk.',
       '.mjjjjJ..',
       '.lljjjJ..',
       'bblllJJ..']
KID_SMALL = ['..p..', '.hhh.', '.HHH.', '.sdr.', '.kkkk', 'mjjJ.', 'bllJ.']
BEHIND = ['..pp.....',
          '..hhh....',
          '.HHHHH...',
          '.hhhhhr..',
          '.sdssr...',
          '.sSss....',
          '..kkkk.kk',
          '..jjjjJk.',
          '.jjjjjJ..',
          '.jjjjjJ..',
          '..lllJJ..']
TUMBLE_A = ['..bb.....', '..ll..hh.', '.jjjjshhh', '.jjjjssdh', '.mJJJ.sh.', '...m.....']          # head over heels
TUMBLE_B = ['.hh......', 'hhsjjj..b', 'hdssjjjll', '.hhsjjJll', '...mJJ..b']
RUN = {'a': ['.phhh.', '.hhhhh', 'rHHHHH', '.rSsds', 'k.ssss', '.kkkk.', 'mjjjj.', '.Jjjjm', '.Jjjj.', '.ll.l.', 'bb..bb'],
       'b': ['.phhh.', '.hhhhh', 'rHHHHH', '.rSsds', '.kssss', 'kkkkk.', '.jjjj.', '.Jjjm.', '.Jjjj.', '..lll.', '..bbb.']}
PEEK = {'hat': ['..pp..', '.hhhh.', 'hhhhhh', 'HHHHHH'],
        'face': ['..pp..', '.hhhh.', 'hhhhhh', 'HHHHHH', 'rdssdr', 'rSssSr', '.seos.']}

# the grown-up on the tea tray, from its sides: seated, with knees drawn up and a hand on each, the coat's hem spread on the tray
SITTER = {
    'side': ['....nnnnn...', '...nnnnnnN..', '....sssrrRR.', '....sdsrrRR.', '....Ssssr...', '.....yYyYy..', '....LPPPPQyY', '.mmLLPPPPQy.',
             '.kkkPPPPPQ..', '.kkkkPPPPQ..', '.kk.kkPPPQ..', '.kk..kPPPQQ.', 'bbb..PPPPQQQ'],
    'front': ['....nnnnn...', '...nnnnnnN..', '...rssssr...', '...rdssdr...', '....SeeS....', '...yYyYyY...', '...LyYPPQ...', '..LPyYPPQQ..',
              '..LmmPPmmQ..', '..PkkPPkkQ..', '.LPkkPPkkQQ.', '.LPkkPPkkQQ.', 'LLPbbPPbbQQQ'],
    'back': ['....nnnnn...', '...nnnnnnN..', '...rrrrrr...', '...rrRRrr...', '....rRRr....', '...yYyYyY...', '...LPPPPQ...', '..LPPPPPPQ..',
             '..LPPPPPPQ..', '..LPPPPPPQ..', '.LPPPQPPPQQ.', 'LLPPPQPPPPQQ', 'LPPPPQPPPPQQ']}
# what the sitter shows at steps 8..35: one slow turn on the way down
TURN = 'LLLLFFRRRBBBLLLLLLLLLLLLLLLL'

SQUIRREL = {'g': '#5C5878', 'G': '#8480A0', 't': '#6E6A90', 'T': '#9A94B4', 'w': '#F0DCD0', 'd': '#1C1230', 'n': '#9A4C24', 'N': '#D07C38'}
SQUIRREL_ROWS = {'sit': ['.tT....', 'tTT..g.', 'tT..ggg', 'tT..gdg', 'tTgggg.', '.tggwnn', '..ggGg.'],
                 'nut': ['.tT..NN', 'tTT..nn', 'tT..ggg', 'tT..gdg', 'tTggg.g', '.tggww.', '..ggGg.']}


def toned(c, lit):
    """A colour in the sun (1), at the edge of a shadow (.5) or in shadow (0)."""
    a = arr(c)
    return a + (a * np.array([.60, .66, .86]) + np.array([8.0, 14.0, 34.0]) - a) * (1 - lit)


def stamp(im, rows, legend, x, foot, lit=1.0, flip=False, lean=0.0, keep=None):
    """A figure with its middle at column x and its last row at `foot`; lean shifts the upper rows (columns a row)."""
    h, w = len(rows), len(rows[0])
    for j, r in enumerate(rows):
        dx = int(round(lean * (h - 1 - j)))
        for i, ch in enumerate(r[::-1] if flip else r):
            q = int(round(x)) - w // 2 + i + dx, int(round(foot)) - h + 1 + j
            if ch in legend and (keep is None or keep(*q)):
                put(im, *q, toned(legend[ch], lit))


def light_at(x, y, art):
    """How sunlit a figure is that stands at (x, y): three soft steps, taken over the width of its feet."""
    if x < 20:
        return .75
    shade = land(art)
    xs = [int(round(x + i)) for i in range(-4, 5)]
    ys = [int(round(y + j)) for j in (-1, 0, 1)]
    v = [shade[b, a] for a in xs for b in ys if 0 <= a < N and 0 <= b < N]
    m = float(np.mean(v)) if v else 0.0
    return 1.0 if m < .34 else .75 if m < .62 else .5


def cast(im, x, y, length, half, art):
    """A rider's own shadow: short, blue, falling away from the sun."""
    for i in range(int(length * 2)):
        q = i / 2
        for w in range(-half, half + 1):
            a, b = int(round(x + q * .8 + w)), int(round(y + 1 + q * .5))
            if 20 <= a < N and 0 <= b < N and b > crest(a, art):
                put(im, a, b, snow(7, 1, 0), .9)


def sled(im, x, y, half, slope, lit, curl=2):
    """A wooden sledge on two runners, its nose curled up at the left."""
    m = max(-.6, min(.6, slope))
    for i in range(-half, half + 1):
        r = int(round(y + i * m))
        put(im, int(round(x)) + i, r - 2, toned('#E0A050' if i % 3 else '#C07A3C', lit))
        if i in (-half + 2, half - 1):
            put(im, int(round(x)) + i, r - 1, toned('#8C4A34', lit))
        put(im, int(round(x)) + i, r, toned('#7A3440', lit))
    r = int(round(y - half * m))
    for j in range(curl + 1):
        put(im, int(round(x)) - half - 1, r - 1 - j, toned('#A85838', lit))
    return int(round(y)) - 3


def puff(im, x, y, seed, size, age, art, count=5, spread=5.0, away=1):
    """A soft fan of snow thrown up at (x, y): uneven blobs that rise, spread and thin out with age 0..1."""
    rnd = random.Random(seed)
    for i in range(count):
        a = rnd.uniform(.25, 1.25)
        far = spread * (.35 + .75 * age) * rnd.uniform(.6, 1.1)
        px, py = x + away * math.cos(a) * far, y - math.sin(a) * far * .8 + 3.0 * age * age
        r = size * rnd.uniform(.6, 1.0) * (1 - .35 * age)
        for yy in range(int(py - r) - 1, int(py + r) + 2):
            for xx in range(int(px - r * 1.3) - 1, int(px + r * 1.3) + 2):
                d = math.hypot((xx + .5 - px) / 1.25, yy + .5 - py) / r
                if d < 1 and (art or yy > 28):
                    put(im, xx, yy, '#FFFFFF' if yy + .5 < py + r * .3 and d < .7 else '#A6BEF2', min(1, 2.2 * (1 - d)) * (1 - .6 * age))


# ---- each of them in turn

def red(im, b, art):
    x = at_step(b, 24, RED_X)
    if x is None:
        return
    y, m = route(x)
    fy = lift(x, y, art)
    lit = light_at(x, fy, art)
    if x > 53:                                             # far up the hill she is small
        cast(im, x, fy, 3, 1, art)
        seat = sled(im, x, fy, 3, m, lit, 1)
        stamp(im, KID_SMALL, RED, x, seat, lit)
        return
    cast(im, x, fy, 5, 2, art)
    if x > 26:
        puff(im, x + 6, fy + 1, b, 1.6, .35, art, 2, 4.5)
    seat = sled(im, x, fy, 5, m, lit)
    stamp(im, KID, RED, x + 1, seat, lit)


def fan(im, b, art):
    """The fan of snow where the red sledge swings on to the bridge."""
    age = at_step(b, 34, [0, .3, .6, .9])
    if age is not None:
        puff(im, 30, 52, 77, 2.5, age, art, 7, 8)
        puff(im, 33, 53, 78, 2.0, age, art, 3, 7)


def pair_ride(im, b, art):
    i = b - 4
    if 0 <= i < len(PAIR):
        x, y = PAIR[i]
        fy = lift(x, y, art)
        lit = light_at(x, fy, art)
        lean = (0, 0, 0, .12, .3, .5)[i]
        if i < 2:
            seat = sled(im, x, fy, 4, -.4, lit, 1)
            stamp(im, KID_SMALL, YELLOW, x + 2, seat - 1, lit)
            stamp(im, KID_SMALL, TEAL, x - 2, seat + 1, lit)
            return
        cast(im, x, fy, 5, 3, art)
        puff(im, x + 7, fy, b, 1.7, .3, art, 3, 4)
        seat = sled(im, x, fy, 7, -.35 + lean, lit)
        stamp(im, BEHIND, YELLOW, x + 4, seat - 1 + lean * 4, lit, lean=lean)
        stamp(im, KID, TEAL, x - 2, seat + lean, lit, lean=lean)
    elif b == 10:
        stamp(im, TUMBLE_A, YELLOW, 55, 51, 1.0)
        stamp(im, TUMBLE_B, TEAL, 48, 53, 1.0)
        puff(im, 51, 55, 5, 2.0, .2, art, 5, 6)


def empty(im, b, art):
    """Their sledge goes on a little way without them, and waits."""
    if 10 <= b < 23:
        x, y, m = ((45, 56, -.35), (39, 58.5, -.3), (34, 60, -.1))[min(2, b - 10)]
        sled(im, x, y, 6 if b < 12 else 5, m, 1.0)


def drift(im, b, art, warm):
    """The snowdrift the two roll into; they come up out of it behind its crest."""
    cx, cy = DRIFT
    peek = at_step(b, 14, [2, 3, 5, 7, 7, 7, 7, 7, 7])
    if peek:
        for legend, x, late in ((YELLOW, cx + 4, 0), (TEAL, cx - 4, 1)):
            n = max(0, min(7, peek - late * (peek < 7)))
            rows = PEEK['face'][:n] if n > 4 else PEEK['hat'][:n]
            stamp(im, rows, dict(legend, e='#B83A50', o='#B83A50'), x, round(drift_top(x)) - 1 + (n < 7), 1.0)
    for x in range(36, N):                                 # a low heap: sun on its left and its crest, blue on the side away from it
        t = drift_top(x)
        for y in range(int(round(t)), N):
            d = y - t
            lv = 9.8 if d < 1.3 else 8.6 - .35 * d
            turn = x - cx + 3 + (y - cy) * .25 + 1.6 * math.sin(y * 1.1 + x * .3)     # how far round from the sun
            s = 0.0 if d < 1.8 + .6 * math.sin(x * .8) else 1.0 if turn > 1 else .5 if turn > 0 else 0.0
            put(im, x, y, snow(lv, s, warm))
    if 11 <= b < 15:
        age = (b - 11) / 4
        puff(im, cx - 3, cy + 1, 21, 3.0, age, art, 7, 8, 1)
        puff(im, cx - 1, cy + 1, 22, 3.0, age, art, 7, 8, -1)
        if b < 13:                                         # two pairs of boots, for a moment
            for x, c, boots in ((cx - 5, TEAL, ['bb...b', '.l..lb', '.jl.l.', '..jjj.', '..jjj.']), (cx + 5, YELLOW, ['b...bb', '.l..l.', '.ll.l.', '..jjj.', '..jjj.'])):
                stamp(im, boots[:5 - 2 * (b - 11)], c, x, cy + 1, 1.0)


def pair_run(im, b, art):
    """They climb out and run back up the hill, pulling the sledge."""
    i = b - 23
    if not 0 <= i < 9:
        return
    x = (50, 51, 54, 58, 62, 67, 72, 78, 84)[i]
    y = 58 - .3 * max(0, x - 50)
    pose = 'ab'[i % 2]
    back = x - 16
    sled(im, back, y + 2, 5, -.1, 1.0)
    if i == 0:                                             # waist-deep, on the way out
        stamp(im, RUN['a'][:8], TEAL, x - 5, DRIFT[1], 1.0)
        stamp(im, RUN['b'][:8], YELLOW, x + 3, DRIFT[1], 1.0)
        return
    for q in pk.line(back + 6, y - 1, x - 9, y - 4):
        put(im, *q, '#7A3440')
    stamp(im, RUN[pose], TEAL, x - 6, y + 1, 1.0)
    stamp(im, RUN['ba'[i % 2]], YELLOW, x + 1, y, 1.0)


def tray(im, b, art):
    x = at_step(b, 8, TRAY_X)
    if x is None:
        return
    y, _ = route(x)
    fy = int(round(lift(x, y, art)))
    lit = light_at(x, fy, art)
    side = at_step(b, 8, TURN)
    cast(im, x, fy, 7, 2, art)
    cx = int(round(x))
    for i in range(-7, 8):                                 # a silver tray with a light rim, wider than the coat
        put(im, cx + i, fy, toned('#F2F8FF' if abs(i) > 5 else '#B4C2E4' if i < 2 else '#98A8D4', lit))
        if abs(i) < 7:
            put(im, cx + i, fy + 1, toned('#6472A8', lit))
    for i in (-8, 8):
        put(im, cx + i, fy - 1, toned('#F2F8FF', lit))
    rows = SITTER['front' if side == 'F' else 'back' if side == 'B' else 'side']
    if x > 52:                                             # smaller, further up the hill
        rows = rows[:9] + rows[10:]
        rows = rows[:6] + rows[7:]
    stamp(im, rows, ELDER, x, fy - 1, lit, flip=side == 'R')


def squirrel(im, b, art):
    stamp(im, SQUIRREL_ROWS['nut' if 24 <= b < 27 else 'sit'], SQUIRREL, 23, 55)


# ---- a frame

def lamp_level(k):
    return min(smoothstep((k - 31) / 7), 1 - smoothstep((k - 41) / 7))


def warmth(k):
    return pk.hold(k, FRAMES, (16, 28), (33, 46))


def frame(k, art):
    b, j = beat(k), k - (k % 3 == 2)                       # the light keeps to the beat as well
    two, sitter = beat((k + 1) % FRAMES), beat((k - 1) % FRAMES)   # each keeps the beat a frame apart: less moves at once
    g, warm = lamp_level(j), round(warmth(j) * 4) / 4
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.sky_at(SKY[art], 0, y))
    sun(im, art, warm)
    city(im, art, warm)
    far_bank(im, art, warm)
    ground(im, art, warm)
    halo(im, art, g)
    lamp(im, art, g)
    trees(im, art, (0, 1))
    red(im, b, art)
    tray(im, sitter, art)
    trees(im, art, (2,))
    ice(im, warm)
    bridge(im, warm)
    fan(im, b, art)
    squirrel(im, b, art)
    pair_ride(im, two, art)
    drift(im, two, art, warm)
    empty(im, two, art)
    pair_run(im, two, art)
    return np.clip(im, 0, 255)


def steady(film):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    weights = np.array([.299, .587, .114])
    luma = film @ weights
    for y, x in zip(*np.nonzero(np.ptp(luma, axis=0) >= 9)):
        for _ in range(40):
            tones, fast = film[:, y, x] @ weights, None
            for step in (9, 11, 13):
                turns = []
                for k in range(3 * FRAMES):             # three laps, so that a turn across the loop's join counts right
                    d = tones[k % FRAMES] - tones[(k - 1) % FRAMES]
                    if abs(d) >= step and (not turns or (turns[-1][1] > 0) != (d > 0)):
                        turns.append((k, d))
                fast = fast or next(((a[0], b[0], c[0]) for a, b, c in zip(turns, turns[1:], turns[2:])
                                     if c[0] - a[0] < 3 and a[0] >= FRAMES), None)
            if not fast:
                break
            a, b, c = fast
            for k in range(b, c) if c - b < b - a else range(a, b):
                film[k % FRAMES, y, x] = film[(k - 1) % FRAMES, y, x]
    for y, x in zip(*np.nonzero(np.ptp(luma, axis=0) >= 9)):       # and fill a dip that lasts one frame only
        for _ in range(4):
            light = pk.lightness(film[:, y:y + 1, x:x + 1])[:, 0, 0]
            near = []
            for seen in (light, np.round(light / 2.5) * 2.5):      # as painted, and as the colour fit may level it
                tops = [(int(np.argmin(seen)) + p) % FRAMES for p in pk._peaks(seen, 7.5)]
                near += [a for a in tops if (a + 2) % FRAMES in tops]
            if not near:
                break
            film[(near[0] + 1) % FRAMES, y, x] = film[near[0], y, x]
    return film


def paint(v):
    raw = np.stack([frame(k, v.art).round() for k in range(FRAMES)])
    film = steady(raw.copy())
    print('art' if v.art else 'face', 'held:', int(np.any(film != raw, axis=3).sum()), 'pixel frames')
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film], 'story')


if __name__ == '__main__':
    keep = {pk.sky_at(SKY[False], 0, y) for y in range(0, 34, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'park': SKY[False]}, keep=keep)
    pk.finish(problems, code)
