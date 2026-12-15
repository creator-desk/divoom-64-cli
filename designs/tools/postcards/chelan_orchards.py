"""chelan-orchards: Orchards above Lake Chelan, the last of the Washington series.

The picture. A fresh, bright April morning on the slopes above Lake Chelan. Rows of round apple trees in full blossom,
white in the sun and shell-pink in their own shade, step down the hill toward the water, big and ragged near us and
smaller with every row, with wet green grass between. Orchard ladders lean into the near trees: wide at the foot, narrow
at the top, with a third leg behind. Below lies the lake, long and narrow and deep blue, running away between dry
golden-brown hills that close in from both sides, toward blue mountains with a little snow.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, 32 poses in all. A barn swallow comes over the rise on the left, skims down along the tree
tops, banks, and flies out over the lake until it is a speck. A breath of wind crosses the blossom, which leans a pixel
and shows its pale side, and a few petals drift down. A slow glint slides along the water. Frame 0: the swallow low over
the crowns; the loop ends as it comes over the rise again.

The face. The same slope seen from a little higher: the mountains keep below the date, the orchard fills the lower half,
and nothing at x 10-54 above row 28 moves. The art version comes closer, with the whole reach of the lake and the sky.

Text and the `wa_*` ramps are the series' own, from the opener (skagit_tulips.py). Added here: `wa_chelan_blossom`,
`wa_chelan_hill` (dry spring hills) and `wa_chelan_lake` (deep clear blue).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chelan-orchards'
FRAMES, SPEED = 48, 200
META = {"title": "Orchards above Lake Chelan", "category": "nature",
        "description": "Apple orchards in white blossom step down to long blue Lake Chelan, ladders leaning in the rows, "
                       "as a swallow skims the trees. #washington #orchard #pixelart"}
TEXT = ('#0A2440', '#520832')         # the series' pair
TEXT_MIN_LUMA = 0.275                 # the lowest relative luminance behind it

pk.register_ramps({
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    'wa_mist': pk.make_ramp(['#2E5674', '#4E7E98', '#7FAABE', '#AFCFDA', '#DAE8E8', '#FBF3E0']),
    'wa_snow': pk.make_ramp(['#39487C', '#5A70AC', '#88A2D4', '#B8CAEA', '#EEDCE6', '#FFEADB', '#FFFCF2']),
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    'wa_soil': pk.make_ramp(['#1E1630', '#36243E', '#573A4A', '#82605E', '#B59480', '#E4CBAA']),
    'wa_wood': pk.make_ramp(['#221C34', '#44384C', '#6E5F6A', '#9C8F90', '#C8BDB2', '#F0E6D2']),
    # apple blossom: plum among the boughs (0-1), rose shade (2-4), shell pink (5-6), white in the sun (8-10)
    'wa_chelan_blossom': pk.make_ramp(['#573560', '#94608E', '#CC92B4', '#EFC0D0', '#FCE6E6', '#FFF6EC', '#FFFFFA']),
    # dry hills in April: violet-brown gullies (0-2), golden brown (3-6), pale dry grass (8-10)
    'wa_chelan_hill': pk.make_ramp(['#4C3A5C', '#7C5A62', '#A87E5E', '#CFA566', '#E8C882', '#F8E6B4']),
    # the lake: deep blue (0-3), clear blue (4-6), the sky's shine (8-10)
    'wa_chelan_lake': pk.make_ramp(['#0E2C66', '#164690', '#2264B4', '#3F8ACE', '#82BCE4', '#CCE8F2', '#FFF8E2']),
})
BLOOM, HILL, LAKE, GRASS, SNOW, MIST, SOIL, WOOD = ('wa_chelan_blossom', 'wa_chelan_hill', 'wa_chelan_lake', 'wa_grass',
                                                    'wa_snow', 'wa_mist', 'wa_soil', 'wa_wood')


# ---- helpers from the opener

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
SUN = (-0.70, -0.71)                  # toward the sun: high on the left


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 1.8), (8, 3.2), (14, 5.0), (20, 7.2)],
        clouds=[(50, 3.4, 6, 2.2), (56, 2.6, 6, 3), (61.5, 4, 5, 2.2)],
        peaks=[(0, 12), (8, 10), (15, 11.5), (21, 8.4), (27, 5.2), (32, 8), (37, 6.4), (43, 10), (50, 9), (57, 12), (64, 11)],
        spurs=[[(27, 5), (26, 10), (28, 18)], [(27, 7), (32, 13), (33, 18)], [(37, 6), (36, 11), (38, 18)],
               [(21, 8), (19, 13), (20, 18)], [(38, 8), (43, 14), (44, 18)], [(8, 10), (9, 18)], [(50, 9), (49, 18)]],
        base=18,
        # the hills, far to near: (crest, shore, haze, ribs down the face)
        hills=[('r', [(34, 18), (39, 15.4), (46, 13), (54, 13.6), (64, 12)], [(34, 18.6), (46, 19.4), (64, 20)], .42),
               ('l', [(0, 10), (8, 12), (16, 13.4), (24, 16), (31, 18.6)], [(0, 20.4), (20, 19.8), (31, 19)], .34),
               ('r', [(38, 20.4), (43, 18), (50, 15), (57, 12.4), (64, 9.6)], [(38, 20.6), (48, 24), (64, 29)], .12),
               ('l', [(0, 14), (7, 15.8), (14, 18.6), (20, 21), (26, 22.6)], [(0, 28.4), (14, 26), (26, 23)], .05)],
        lake=18,
        # the orchard, far to near: ranks of trees (middle, foot row, crown width), and the ladders
        shore=[(0, 27.6), (16, 28.6), (32, 30.6), (48, 33), (64, 35.4)],
        ranks=[[(0, 30.8, 4.6), (4.4, 31.2, 5), (8.8, 31.6, 4.6), (13.8, 32, 5), (18.4, 32.6, 4.6), (23, 33, 5), (28, 33.6, 4.4),
                (32.2, 34.2, 4.8), (37, 34.8, 5), (41.6, 35.4, 4.4), (46, 36, 5), (51, 36.6, 4.6), (55.4, 37.2, 5), (60.4, 37.8, 4.6)],
               [(2.6, 36.4, 7.4), (9.8, 37, 6.6), (16.6, 38, 7.2), (24, 39, 7), (31.2, 40, 7.4), (38.6, 41, 6.6), (45.6, 42, 7.2),
                (53, 43, 7), (60.4, 44, 7.4)],
               [(-1, 43.6, 9.6), (23.6, 46.8, 10.4), (44.4, 48.6, 10), (61.6, 49, 9)],
               [(34.4, 56, 14.4)],
               [(8.6, 63.6, 22), (51.4, 67.4, 23)]],
        seeds={(2, 2): 204, (4, 1): 205},                                          # crowns chosen by eye
        ladders=[((24.6, 62), (18.4, 43), 8.4, (32, 60))],
    ),
    False: dict(
        sky=[(0, 2.4), (10, 3.1), (19, 4.4), (27, 6.8), (33, 8.2)],
        clouds=[(58, 5, 4, 2), (62, 4.4, 4, 2.6)],
        peaks=[(0, 29), (8, 27.6), (15, 28.8), (21, 27.4), (27, 25.8), (32, 28), (37, 27), (43, 29), (50, 28), (57, 29.6), (64, 28)],
        spurs=[[(27, 25), (26, 29), (28, 34)], [(27, 27), (31, 31), (32, 34)], [(37, 27), (36, 30), (38, 34)],
               [(21, 27), (19, 31), (20, 34)], [(38, 28), (42, 32), (43, 34)], [(8, 27), (9, 34)], [(50, 28), (49, 34)]],
        base=34,
        hills=[('r', [(34, 33), (39, 31.4), (46, 30), (54, 30.6), (64, 28)], [(34, 33.6), (46, 34.4), (64, 35)], .42),
               ('l', [(0, 27), (8, 29), (16, 30.4), (24, 32), (31, 33.6)], [(0, 35.4), (20, 34.8), (31, 34)], .34),
               ('r', [(42, 35), (47, 33), (52, 31.4), (58, 29.4), (64, 25)], [(42, 35.4), (50, 37), (64, 39)], .12),
               ('l', [(0, 29), (7, 31), (14, 33.4), (20, 35.4), (25, 37)], [(0, 41), (14, 39.6), (25, 37.6)], .05)],
        lake=33,
        shore=[(0, 40.6), (16, 41.2), (32, 42.6), (48, 44.4), (64, 46)],
        ranks=[[(0, 43.4, 4.2), (4.2, 43.6, 4.6), (8.8, 43.8, 4.2), (13, 44.2, 4.6), (17.4, 44.6, 4.2), (21.6, 45, 4.6), (26, 45.4, 4.2),
                (30.4, 45.8, 4.6), (35, 46.2, 4.2), (39.2, 46.6, 4.6), (43.6, 47, 4.2), (48, 47.6, 4.6), (52.4, 48, 4.2), (56.8, 48.4, 4.6),
                (61.4, 49, 4.4)],
               [(2, 48.6, 6.8), (9, 49, 6.2), (15.8, 49.8, 6.8), (22.8, 50.6, 6.4), (29.6, 51.4, 6.8), (36.6, 52.2, 6.2), (43.4, 53, 6.8),
                (50.4, 53.8, 6.4), (57.4, 54.6, 6.8), (64, 55.4, 6.4)],
               [(1.4, 56, 9.6), (36.4, 59.4, 10.6), (62.6, 61, 10.6)],
               [(13.4, 64.4, 16.6), (52.4, 68.2, 17.4)]],
        seeds={(2, 1): 204, (3, 1): 204},
        ladders=[((25.4, 63), (20.6, 49), 6.6, (31, 61))],
    ),
}


# ---- sky, mountains, hills and water

def sky(P):
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im[:] = colours('wa_sky', whole(s, 3))
    return im


def cloud(im, puffs, low=5.0):
    """A small fair-weather cloud: puffs (x, y, radius across, radius down) melted into one form with a level base."""
    total = sum(np.exp(8 * np.clip(1 - ((XX - x) / r) ** 2 - ((YY - y) / h) ** 2, -3, 1)) for x, y, r, h in puffs)
    h = np.log(total) / 8
    gy, gx = np.gradient(h * 4)
    s = 7.6 + 2.6 * np.clip(gx * .5 + gy * .8, -1.2, 1)
    on = (h > 0) & (YY <= max(y + .6 * d for _, y, _, d in puffs))
    im[on] = colours('wa_cloud', whole(np.clip(s, low, 9.6)))[on]


def mountains(im, P):
    """Blue mountains up the lake: rock in blue haze, a little snow high on the faces toward the sun."""
    top = np.round(curve(P['peaks'], XX) - .7 * (vn(XX, 0 * XX, 2.1, 3) - .5) * 2)
    on = (YY >= top) & (YY <= P['base'] + 1)
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for i, pts in enumerate(P['spurs']):
        ys = [p[1] for p in pts]
        sx = np.interp(YY, ys, [p[0] for p in pts]) + 1.3 * (vn(YY, 0 * YY + i, 2.4, 8 + i) - .5)
        d = XX - np.round(sx)
        near = np.abs(d) + np.where((YY < ys[0]) | (YY > ys[-1] + 1), 40, 0)
        take = near < best
        best, side = np.where(take, near, best), np.where(take, d, side)
    deep = np.clip((YY - top) / np.maximum(1, P['base'] - top), 0, 1)
    lit = side <= 0
    rock = np.where(lit, 2.9, 1.5) + 2.2 * deep
    im[on] = colours(MIST, whole(np.clip(rock, 0, 8), 2))[on]
    snow = on & (deep < .42 - .34 * vn(XX + .6 * YY, YY, 2.0, 31) + .10 * lit)
    im[snow] = colours(SNOW, np.where(lit, 8.6, 4.8))[snow]


def hills(im, P):
    """Dry golden hills that close in on the lake from both sides, far to near. Gullies run down each face, the side of
    every fold toward the sun pale gold, the other violet-brown; hazier with distance."""
    for i, (sd, crest, shore, haze) in enumerate(P['hills']):
        x0, x1 = crest[0][0], crest[-1][0]
        top, foot = curve(crest, XX), curve(shore, XX)
        top = np.round(top - .5 * (vn(XX, 0 * XX, 2.6, 40 + i) - .5) * 2)
        on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= np.round(foot))
        u = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
        lean = (1 if sd == 'l' else -1)
        a = XX - lean * 5.5 * u + 1.6 * vn(XX, YY, 4, 50 + i)        # folds fan down toward the water
        wave = vn(a, 0 * a, 4.6 - 1.0 * haze, 60 + i)
        slope = vn(a + .9, 0 * a, 4.6 - 1.0 * haze, 60 + i) - wave
        s = (5.8 if sd == 'r' else 5.0) - 13 * slope * (1 - .4 * haze) - 1.0 * u + 1.2 * (1 - u) ** 3
        c = colours(HILL, whole(np.clip(s, 1.6, 8.8)))
        c = c * (1 - haze) + arr(ramp(MIST, 4.6)) * haze
        im[on] = c[on]
        hem = np.round(foot) - YY < np.round(.4 + 1.7 * vn(XX, 0 * XX, 3.1, 66 + i))    # a broken green hem along the shore
        green = on & hem & (haze < .2) & (foot - top > 2)
        im[green] = colours(GRASS, whole(3.0 + 2.2 * vn(XX, YY, 2.4, 67)))[green]


def lake(P, p):
    """The water: deep blue near us, paler up the lake, in calm level bands, with one slow glint sliding along it."""
    d = np.clip((YY - P['lake']) / 14, 0, 1)
    s = 6.2 - 3.4 * d ** .55 + 1.3 * (vn(XX * .16, YY * 1.0, 1.5, 71) - .5)
    lap = 104.0
    off = (XX - 1.0 * (YY - P['lake']) - (46 - lap * p / BEATS) + lap / 2) % lap - lap / 2
    shine = np.where(np.abs(off) < 22, .5 + .5 * np.cos(np.pi * off / 22), 0) * ease((YY - P['lake']) / 3)
    bars = ease((vn(XX * .24, YY * 1.9, 1.2, 77) - .50) / .16) * ((YY.astype(int) - P['lake']) % 2)
    return colours(LAKE, whole(np.clip(s + bars * (.5 + 3.2 * shine), 1.5, 9.2), 2))


# ---- the orchard

def tufts(cx, cy, w, h, seed):
    """The tufts of one crown: (x, y, radius, depth 0 back .. 1 front), strung along boughs that spread from a low fork."""
    rnd = np.random.RandomState(seed)
    out = []
    n = 11 if w > 18 else 9 if w > 12 else 7
    for b in range(n):
        a = math.pi * (-.10 + 1.2 * (b + .5 + .6 * (rnd.rand() - .5)) / n)
        reach = .78 + .26 * rnd.rand()
        for t in (.35, .62, .88):
            out.append((cx + math.cos(a) * reach * t * w / 2 + (rnd.rand() - .5) * w * .06,
                        cy + h * .20 - math.sin(a) * reach * t * h * .68 + (rnd.rand() - .5) * h * .06,
                        (.085 + .05 * rnd.rand()) * w, rnd.rand()))
    for _ in range(n):                                                # low skirts
        out.append((cx + .8 * w * (rnd.rand() - .5), cy + h * (.22 + .22 * rnd.rand()), (.08 + .05 * rnd.rand()) * w,
                    .6 * rnd.rand()))
    return sorted(out, key=lambda s: s[3])


TONES = np.array([1.2, 3.2, 5.0, 6.4, 8.0, 9.6])


def tree(im, own, x, foot, w, seed, gust):
    """One apple tree: its trunk and fork, then ragged tufts back to front: white where they face the sun, shell pink
    and rose beneath, plum and bare bough in the gaps, with a few new leaves."""
    h = .80 * w
    tall = h + max(1, .20 * w)
    cx, cy = x, foot - tall + h / 2
    haze = float(np.clip((7 - w) / 14, 0, .25))

    def lay(on, name, step):
        c = colours(name, np.broadcast_to(step, (N, N)))
        im[on] = (c * (1 - haze) + arr(ramp(MIST, 6.6)) * haze)[on]

    tw = max(1, int(round(.12 * w)))
    for r in range(int(round(cy)), int(round(foot)) + 1):
        for i in range(tw):
            c = int(round(x - tw / 2 + i + .01 + (.8 * math.sin(r * .45 + seed) if tw > 1 else 0)))
            if 0 <= c < N and 0 <= r < N:
                im[r, c] = colours(SOIL, np.array(4.6 if i == 0 and tw > 1 else 1.6))
    if w < 7.5:                                                       # far off: one small ragged round
        ux, uy = (XX - cx) / (w / 2), (YY - cy) / (h / 2)
        on = np.hypot(ux, uy) < 1 + .3 * (_hash(XX, YY, seed) - .5)
        s = 6.2 + 3.0 * (ux * SUN[0] + uy * SUN[1]) + 1.2 * (_hash(XX, YY, seed + 1) - .5)
        lay(on, BLOOM, TONES[np.argmin(np.abs(s[..., None] - TONES), -1)])
        rim(im, own, on)
        own |= on
        return
    inner = np.hypot((XX - cx) / (w * .40), (YY - cy) / (h * .38)) < 1
    lay(inner, BLOOM, 1.2)
    crown, front = inner.copy(), np.zeros((N, N), bool)
    for i, (tx, ty, r, depth) in enumerate(tufts(cx, cy, w, h, seed)):
        g = gust(tx, ty)
        dx = 1 if w > 12 and g > .45 + .3 * float(_hash(float(i), 0.0, 61)) else 0
        ux, uy = (XX - tx - dx) / max(r, .9), (YY - ty) / max(r, .9)
        rag = _hash(np.round(XX - dx), np.round(YY), 62.0 + seed)
        on = np.hypot(ux, uy * 1.15) < .78 + .42 * rag
        form = (tx - cx) / (w / 2) * SUN[0] + (ty - cy) / (h / 2) * SUN[1]
        s = 5.95 + 2.0 * (depth - .6) + 2.7 * form + 2.7 * (ux * SUN[0] + uy * SUN[1]) + .5 * g
        lay(on, BLOOM, TONES[np.argmin(np.abs(s[..., None] - TONES), -1)])
        crown |= on
        if depth > .5:
            front |= on
        if w > 12 and _hash(float(i), 1.0, 64 + seed) < .34:          # a new leaf or two at the tuft's foot
            c, rr = int(round(tx + .7 * r)), int(round(ty + .8 * r))
            if 0 <= c < N - 1 and 0 <= rr < N:
                im[rr, c] = colours(GRASS, np.array(6.2))
                im[rr, c + 1] = colours(GRASS, np.array(4.4))
    if w > 12:
        fork(im, x, foot, w, h, front)
    rim(im, own, crown)
    own |= crown


def fork(im, x, foot, w, h, front):
    """The boughs that rise from a near tree's low fork, hidden by the front tufts; only wood that still joins the trunk
    is drawn, because a loose dark speck in a crown reads as a bird."""
    wood = np.zeros((N, N), bool)
    for lean, up in ((-.40, .46), (-.12, .66), (.20, .60), (.42, .40)):
        for t in np.linspace(0, 1, 60):
            c, r = int(round(x + lean * w * t ** .9)), int(round(foot - .2 * w - up * h * t))
            if 0 <= c < N and 0 <= r < N:
                wood[r, c] = True
    wood &= ~front
    seen = wood & (YY >= foot - .2 * w - 1)
    for _ in range(30):
        e = np.pad(seen, 1)
        e = sum(np.roll(np.roll(e, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1] > 0
        seen = e & wood
    im[seen] = colours(SOIL, 2.0 + 0 * XX)[seen]


def rim(im, own, crown):
    """The shade a crown casts on the blossom right behind it, which keeps tree from tree."""
    e = np.pad(crown, 1)
    edge = (e[1:-1, :-2] | e[1:-1, 2:] | e[2:, 1:-1] | e[:-2, 1:-1]) & ~crown & own
    c = im[edge]
    im[edge] = c * .62 + arr(ramp(BLOOM, 2.0)) * .38


def ladder(im, foot, top, wide, leg):
    """An orchard ladder leaning left into a tree: two pale rails that close toward the top, slanted rungs between them
    and a third leg out behind."""
    (fx, fy), (tx, ty) = foot, top
    n = int(round(fy - ty))
    rails = []
    for i in range(n + 1):
        u = i / n                                                     # 0 at the top
        mx, half = tx + (fx - tx) * u, 1.1 + (wide / 2 - 1.1) * u
        rails.append((int(round(mx - half)), int(round(mx + half)), int(round(ty + i))))

    def put(c, r, name, st):
        if 0 <= c < N and 0 <= r < N:
            im[r, c] = colours(name, np.array(float(st)))
    for c, r in pk.line(tx + 2, ty + 2, *leg):                        # the third leg, in shade
        put(c, r, SOIL, 2.4)
    for i, (a, b, r) in enumerate(rails):                             # deep shade inside, so that the rungs show
        for c in range(a + 1, b):
            if 0 <= c < N and 0 <= r < N and im[r, c, 1] > im[r, c, 0] + 20:
                put(c, r, GRASS, 3.0)
    for i in range(3, n - 1, 4):                                      # rungs fall a row from left to right
        a, b, r = rails[i]
        for c in range(a + 1, b):
            put(c, r + (c - a > (b - a) / 2), HILL, 7.4)
    for a, b, r in rails:
        put(a, r, HILL, 9.0)
        put(b, r, HILL, 6.0)


def grass(im, P):
    """Wet spring grass: strips between the ranks, yellow-green in the sun, with each tree's shade lying to its right."""
    top = np.round(curve(P['shore'], XX))
    on = YY >= top
    s = 5.2 + 1.7 * (vn(XX * .5 + YY * .4, YY * 1.3, 2.2, 82) - .5)
    for i, rank in enumerate(P['ranks']):
        for x, foot, w in rank:
            d = np.hypot((XX - x - .30 * w) / (.62 * w), (YY - foot + .02 * w) / max(1.0, .15 * w))
            s = np.where(d < 1, 3.0, s)
    im[on] = colours(GRASS, whole(np.clip(s, 1, 8.4)))[on]


def orchard(im, P, art, gust):
    grass(im, P)
    own = np.zeros((N, N), bool)
    for i, rank in enumerate(P['ranks']):
        for j, (x, foot, w) in enumerate(rank):
            tree(im, own, x, foot, w, P['seeds'].get((i, j), 11 * i + j + (0 if art else 100)), gust)
    for l in P['ladders']:
        ladder(im, *l)


# ---- the breath of wind and the petals

def since(p, start):
    """Poses since `start`, 0..BEATS."""
    return (p - start) % BEATS


def breath(p):
    """How hard the wind blows at a place, 0..1: one soft front that crosses from the left after the swallow has gone."""
    c = -22 + 7.0 * since(p, 13)

    def at(x, y):
        d = abs(x + .3 * (y - 44) - c)
        return .5 + .5 * math.cos(math.pi * d / 20) if d < 20 else 0.0
    return at


# each petal: (column, row it leaves, pose, rows it falls, sway)
PETALS = {
    True: [(22, 55, 15, 7, 1), (41, 55.4, 19, 7, -1), (31, 57, 17, 6, 1), (39, 59, 23, 4, 1), (4, 59, 14, 4, 1), (28, 46, 18, 5, 1),
           (57, 50, 23, 5, -1)],
    False: [(23.6, 56, 16, 6, 1), (42, 56, 19, 6, -1), (32, 58, 18, 5, 1), (40.6, 60, 23, 3, 1), (6, 59, 14, 4, 1)],
}


def petals(im, art, p):
    """Loose petals: each rocks down for 12 poses, a row every other pose or slower, then lies in the grass and fades."""
    for x, y, start, fall, sway in PETALS[art]:
        t = since(p, start)
        if not 0 < t < 17:
            continue
        u = min(1, t / 12)
        c = int(round(x + sway * (1.6 * u + .9 * math.sin(2.2 * math.pi * u))))
        r = int(round(y + fall * u))
        a = .9 * min(1, t / 2) * min(1, (17 - t) / 5)
        if 0 <= c < N and 0 <= r < N:
            im[r, c] = im[r, c] * (1 - a) + colours(BLOOM, np.array(7.4)) * a


# ---- the swallow

FEATHER = {'b': '#1B2F78', 'B': '#3C5CB4', 'd': '#121A48', 'r': '#B04A30', 'w': '#FFD2A4', 'k': '#0C1030', 't': '#121A48'}
# each pose drawn by hand, flying right: long swept wings, always one longer than the other, and a deep fork
SWALLOW = {
    'glide': ['..dd........',
              '...ddd......',
              '....ddBb....',
              't..bbBBbbr..',
              '.ttbbbbbrrk.',
              'tt..wdwww...',
              '...ddd......',
              '.ddd........'],
    'up': ['..d.........',
           '..dd........',
           '...ddd......',
           '....ddBb....',
           't..bbBBbbr..',
           '.ttbbbbbrrk.',
           'tt...wwww...'],
    'down': ['t...dd......',
             '.tbbbBBbbr..',
             'ttbbbbbbrrk.',
             '....ddwww...',
             '...ddd......',
             '..dd........',
             '.d..........'],
    'bank': ['.dd.....k.',                                          # climbing away to the right
             '..dd..bbr.',
             '...ddBbbw.',
             '...bBbbww.',
             '..bbbbw...',
             'ttbb......',
             '.t........',
             '.t........'],
    'rear': ['d.........',                                          # seen from behind in the turn, one wing high
             '.dd.......',
             '..ddbb....',
             '...bBbdd..',
             '...bbb.ddd',
             '...t.t....'],
    'turn': ['.....ddd.',                                           # heading out over the lake, to the left
             '...ddd...',
             '.bbBbb..t',
             'krbbbbbt.',
             '..wwdd.tt',
             '.....dd..'],
    'off': ['...dd.',
            '.bdd..',
            'kbbbbt',
            '..wd.t'],
    'far': ['..dd', 'bbb.', '...t'],
    'speck': ['.d', 'bb'],
    'dot': ['b'],
}
# pose of the loop, sprite, middle (column, row)
FLIGHT = {
    True: [(-8, 'glide', 6, 27), (-7, 'up', 12.4, 32), (-6, 'glide', 18.6, 36), (-5, 'down', 24.6, 39.4), (-4, 'glide', 30.4, 42),
           (-3, 'up', 36, 43.6), (-2, 'glide', 41, 44.8), (-1, 'down', 46, 45.4), (0, 'glide', 51, 44.6), (1, 'bank', 55.6, 40.6),
           (2, 'rear', 58, 35.4), (3, 'turn', 56, 31.4), (4, 'turn', 51, 28.6), (5, 'off', 46.4, 26.6), (6, 'off', 42.6, 25),
           (7, 'far', 39.6, 23.8), (8, 'far', 37.2, 22.8), (9, 'speck', 35.4, 22), (10, 'dot', 34, 21)],
    False: [(-8, 'glide', 6, 40), (-7, 'up', 12.4, 44), (-6, 'glide', 18.6, 47), (-5, 'down', 24.6, 49.6), (-4, 'glide', 30.4, 51.6),
            (-3, 'up', 36, 52.8), (-2, 'glide', 41, 53.8), (-1, 'down', 46, 54), (0, 'glide', 51, 53), (1, 'bank', 55.6, 49.6),
            (2, 'rear', 58, 45.6), (3, 'turn', 55.4, 42.4), (4, 'turn', 50.4, 40.4), (5, 'off', 46, 39), (6, 'off', 42.2, 37.8),
            (7, 'far', 39, 37), (8, 'far', 36.4, 36.2), (9, 'speck', 34.4, 35.4), (10, 'dot', 33, 35)],
}


def swallow(im, art, p):
    for at, name, x, y in FLIGHT[art]:
        if at % BEATS == p:
            rows = SWALLOW[name]
            x0, y0 = int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2))
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N:
                        im[y0 + j, x0 + i] = arr(FEATHER[ch])


def frame_at(p, art, bird=True):
    P = PLAN[art]
    im = sky(P)
    cloud(im, P['clouds'])
    mountains(im, P)
    w = lake(P, p)
    on = YY >= P['lake']
    im[on] = w[on]
    hills(im, P)
    orchard(im, P, art, breath(p))
    petals(im, art, p)
    if bird:
        swallow(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'swallow')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('wa_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in film(False)[0][0:26, 32]} | set(FEATHER.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
