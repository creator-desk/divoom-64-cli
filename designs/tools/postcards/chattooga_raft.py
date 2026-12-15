"""chattooga-raft: Chattooga Rapids, for the Georgia series.

The picture. A yellow raft tips over the lip of a rapid and drops down its tongue, four paddlers in blue helmets and red
life jackets aboard, every paddle up. The river comes out of the morning mist between two wooded banks in new green
leaf, with hemlocks and mountain laurel in pink; it slides smooth and jade green over the lip between mossy boulders,
runs white on both sides of the tongue, and at its foot stands in a wave whose lip curls back upstream. Below, deep
green water carries streaks of foam away under the near rocks.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the raft comes round from behind
the big boulder on the left, tips over the lip, noses into the wave while the spray leaps past its bow, rides up over
the crest and away to the right; the river runs on alone; and the raft comes round again. Frame 0: the drop, with the
first spray up.

The face. The same river is laid out again, lower and a little farther off (`PLAN`): the lip lies at row 42, the clock
and the date stand on open sky, and nothing moves above row 28 there. The smaller raft carries three paddlers, so that
each stays clear.

How it is drawn. The raft is a small solid: a rounded ring of tube that rises at bow and stern, a floor and two
thwarts, turned to each pose and seen from a little above (`raft_points`, `turn`); each pixel takes the one tone it
shows most of, so the edges stay crisp. The paddlers are hand-drawn and sit where the turned raft puts them. The white
water and the tongue are strands with a width (`strands`): a pixel knows how far along its strand it lies and how far
across, so the dashes slide down the flow, two pixels a pose over a period of sixteen. The raft's steps (`WHERE`) are
even and small where all of it shows, which keeps every change well under a flash.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chattooga-raft'
FRAMES, SPEED = 48, 200
META = {"title": "Chattooga Rapids", "category": "nature",
        "description": "A raft drops through a white rapid on the Chattooga River between mossy boulders, paddles up, "
                       "spray flying. #georgia #rafting #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')
SKY_TEXT_MIN = 2.5                    # the lowest step of ga_sky allowed behind the text for 4.5:1

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # morning sky: 0-2 dusk blue, 3-4 morning blue, 5-6 lilac to rose, 7-8 peach, 9-10 pale gold
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    # azalea, cherry and peach blossom: violet shade, rose, pink, palest pink
    'ga_pink': pk.make_ramp(['#3C1650', '#841C64', '#CE3480', '#F2669E', '#FFA2C2', '#FFE2E4']),
    # fresh spring green: lawns, new leaves, crops
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    # evergreen: live oak, pine, cypress, palmetto
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    # distance: blue hills, lilac trees, peach haze
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # this river: deep green-blue pools, clear jade where the sun comes through, a pale shine
    'ga_chattooga_river': pk.make_ramp(['#08283E', '#0E4A5C', '#1C747C', '#44A296', '#94D0B8', '#E4F2DA']),
    # its white water: slate-blue hollows, ice blue, morning cream
    'ga_chattooga_foam': pk.make_ramp(['#2C5878', '#5C92B2', '#9CC6DA', '#D2E8EC', '#F8F6EE', '#FFFDF4']),
    # its boulders: wet plum-black feet, grey-brown sides, a warm dry top
    'ga_chattooga_rock': pk.make_ramp(['#1C1A30', '#383244', '#5E5458', '#8C7E76', '#BAA892', '#E8D4B4']),
})


# ---- helpers the series shares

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
SUN = (0.64, -0.77)                   # toward the sun: upper right


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


def spline(pts, n=24):
    """A smooth line through points of any length (Catmull-Rom), n rows a span."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


# ---- the layout of each version

# ridge: the far hills' skyline. lip: the row where the river breaks. far, gap: the row and the two edges where it comes
# out of the mist. strands: the running water, each a smooth run of (x, row, width across the flow) with its kind, back
# to front. foam: how far down a white strand falls into shade, and over what length. wave: the curling wave's place.
# hit: where the bow throws the spray up. pool: how many rows lower the pool below lies. size: the raft's and the wave's
# scale. trees: (kind, x, row, height, haze). rocks, near: boulders behind and before the raft, (x, row, half width, half
# height, seed). track: the raft's middle along its way, (x, row, how far the bow dips in degrees).
PLAN = {
    True: dict(
        sky=[(0, 2.0), (5, 3.6), (9, 5.6), (14, 7.8), (63, 7.8)],
        ridge=[(0, 12), (12, 9), (24, 13), (34, 15.4), (44, 12), (56, 8), (64, 9)],
        lip=31, far=19, gap=(27, 35), bank=6,
        strands=[('white', [(34, 30, 9), (43, 34, 11), (50, 40, 13), (56, 47, 15)]),
                 ('white', [(2, 33, 12), (10, 40, 13), (18, 47, 13), (28, 53, 13)]),
                 ('tongue', [(10, 30, 8), (20, 33, 11), (31, 41, 14), (41, 48, 15), (50, 51, 15)])],
        foam=(13, 9), wave=(38, 45), hit=(48, 46), pool=0, size=0.94,
        trees=[('fir', 55, 3, 18, 0.12), ('fir', 14.4, 8, 11, 0.4), ('fir', 49.6, 9, 10, 0.4),
               ('pink', 6, 18, 0, 0.05), ('pink', 60, 21, 0, 0.05)],
        rocks=[(48, 31, 7, 6, 3), (62, 37, 8, 9, 5), (33, 30.4, 5, 4, 8)],
        near=[(2, 36, 12, 13, 1), (10, 58, 11, 8, 2), (60, 62, 7, 6, 6)],
        track=[(-19, 30, 2), (4, 30, 3), (11, 30.4, 8), (18, 32, 20), (30, 38, 31), (37, 41.6, 26), (42, 42.4, 8),
               (46, 40.4, -10), (51, 37.6, -19), (56, 37.4, -10), (62, 40.4, 7), (70, 44.6, 8), (83, 47, 2)]),
    False: dict(
        sky=[(0, 2.6), (9, 4.0), (18, 6.0), (28, 8.0), (63, 8.0)],
        ridge=[(0, 22), (12, 21), (22, 25), (34, 27), (44, 24.4), (56, 20), (64, 20)],
        lip=42, far=31, gap=(27, 36), bank=8,
        strands=[('white', [(34, 41, 10), (42, 45, 12), (49, 49.6, 12), (57, 54, 13)]),
                 ('white', [(4, 43, 13), (11, 49, 14), (18, 55, 13), (26, 60, 12)]),
                 ('tongue', [(11, 41, 7), (20, 43.4, 9), (30, 50, 11), (39, 56, 12), (48, 59, 12)])],
        foam=(12, 8), wave=(38, 53), hit=(46, 53), pool=6, size=0.8,
        trees=[('fir', 59, 13, 20, 0.12), ('fir', 8, 18, 14, 0.4), ('fir', 53, 21, 10, 0.5),
               ('pink', 4, 31, 0, 0.05), ('pink', 60, 34, 0, 0.05)],
        rocks=[(47, 41.6, 6, 4.6, 3), (61, 47, 8, 7, 5), (33, 41.6, 4.4, 3.2, 8)],
        near=[(2, 46, 10.6, 10, 1), (8, 63, 10, 6, 2)],
        track=[(-19, 41, 2), (5, 41, 3), (11, 41.2, 8), (18, 42.6, 19), (30, 47.6, 30), (36, 49.6, 23), (41, 49.8, 7),
               (45, 49.6, -10), (50, 47.4, -18), (55, 47, -10), (61, 49.4, 7), (69, 53, 8), (83, 55, 2)]),
}


# ---- the sky, the hills and the banks

def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


def crown(im, name, x, y, r, seed, haze, more=0.0, tall=1.0):
    """One tree's head: overlapping ragged clumps lit from the upper right, melted `haze` into the morning haze."""
    rnd = np.random.RandomState(seed)
    parts = [(0, 0.25, 0.78)] + [(0.62 * math.cos(a), 0.55 * math.sin(a), 0.5 + 0.14 * rnd.rand())
                                 for a in (2.4, 0.6, 3.6, 5.6, 4.6)]
    low, gain, top = {'ga_leaf': (4.3, 2.3, 8.2), 'ga_oak': (2.6, 2.0, 5.6)}[name]
    for i, (dx, dy, k) in enumerate(parts):
        cx, cy, cr = x + dx * r, y + dy * r * tall, k * r
        ux, uy = XX - cx, (YY - cy) / tall
        g = _hash(XX, YY, seed % 97 + 3.0 * i)
        on = np.hypot(ux, uy) < cr * (0.83 + 0.34 * g)
        form = ((XX - x) * SUN[0] + (YY - y) * SUN[1]) / r
        s = low + more + 0.9 * gain * (ux * SUN[0] + uy * SUN[1]) / cr + 0.7 * gain * form + 0.7 * (g - 0.5)
        c = colours(name, whole(np.clip(s, 1.2, top)))
        mist = arr(ramp('ga_haze', 7.0)) * 0.62 + arr(ramp('ga_leaf', 8)) * 0.38
        im[on] = (c + (mist - c) * haze)[on]


def evergreen(im, x, y, h, haze):
    """A hemlock: a narrow dark spire of drooping boughs, unlike on its left and right."""
    mist = arr(ramp('ga_haze', 5.6))
    for j in range(h):
        left = 0.18 * j + (1.6 if j % 4 == 2 else 0.8 if j % 4 == 3 else 0) * min(1, j / 5)
        right = 0.18 * j + (1.6 if j % 5 == 4 else 0.8 if j % 5 == 0 else 0) * min(1, j / 5)
        for px in range(int(round(x - left)), int(round(x + right)) + 1):
            s = 1.9 + 2.0 * (px > x) * (j % 5 in (2, 3, 4)) + 0.9 * (px == round(x - left)) * (j % 4 == 2)
            c = arr(ramp('ga_oak', s))
            dot(im, px, y + j, c + (mist - c) * haze)


# sprays of blossom, hand-drawn: small open clusters on rising twigs, B the sunniest, c in shade
SPRAY = ['....aB..',
         '.aB.bb..',
         'abb...aB',
         '.c.aB.bb',
         'ab.bbb.c',
         '.c..c...']
PETAL = {'B': 1.3, 'a': 0.5, 'b': -0.4, 'c': -1.7}


def blossom(im, x, y, seed, haze):
    """A mountain laurel or redbud in flower: a leafy head with one open spray over it."""
    crown(im, 'ga_leaf', x, y + 0.6, 3.4, seed, haze, -1.2)
    for j, row in enumerate(SPRAY):
        for i, ch in enumerate(row):
            if ch in PETAL:
                c = arr(ramp('ga_pink', 7.2 + PETAL[ch]))
                dot(im, round(x - 4) + i, round(y - 3) + j, c + (arr(ramp('ga_haze', 7)) - c) * haze)


def shoreline(P):
    """The upstream river's left and right edge for every pixel."""
    a, b = P['gap']
    t = np.clip((YY - P['far']) / (P['lip'] - P['far']), 0, 1) ** 1.25
    rag = 2.0 * (vn(YY, 0 * YY, 2.0, 77) - 0.5)
    return a - (a + 2) * t + rag, b + (66 - b) * t - rag


def banks(im, art):
    """Two unlike wooded hills in the haze, then the river's banks coming nearer on both sides."""
    P = PLAN[art]
    top = np.round(curve(P['ridge'], XX)
                   + 1.2 * vn(XX, 0 * XX, 2.5, 71))
    on = YY >= top
    im[on] = colours('ga_haze', 4.6 + 0.35 * (YY - top))[on]
    a, b = P['gap']
    rnd = np.random.RandomState(7)
    rows = []
    for side in (-1, 1):
        for i in range(34):
            t = (i + 0.5) / 34
            reach = (a if side < 0 else 63 - b)
            x = reach * (1 - t ** 0.8) + 3.0 * (rnd.rand() - 0.5)
            y = P['far'] - 3 + 9 * t * rnd.rand() + 1.5 * t
            rows.append((y, x if side < 0 else 63 - x, t, rnd.rand(), rnd.rand(), i))
    shore = shoreline(P)
    for lo, hi in ((shore[0], None), (None, shore[1])):
        near = np.clip((YY - P['far'] + 2) / 13, 0, 1)
        g = (XX < lo) if hi is None else (XX > hi)
        on = g & (YY >= P['far'] - 2)
        c = colours('ga_oak', whole(1.6 + 2.2 * (1 - near) + 1.4 * vn(XX, YY, 2.5, 14)))
        im[on] = (c + (arr(ramp('ga_haze', 5.5)) - c) * 0.6 * (1 - near)[..., None])[on]
    for y, x, t, g, d, i in sorted(rows):
        crown(im, 'ga_oak' if d < 0.22 else 'ga_leaf', x, y - P['bank'] * t, 2.0 + 2.6 * t, 20 + i + int(x),
              0.62 * (1 - t) ** 1.3, 0.5 if d < 0.22 else 1.3 * (g - 0.6))
    for i, (kind, x, y, h, haze) in enumerate(P['trees']):
        if kind == 'fir':
            evergreen(im, x, y, h, haze)
        else:
            blossom(im, x, y, 60 + i, haze)


def upstream(im, art):
    """The quiet river above the rapid: it comes out of the mist, pale with the sky, and darkens toward the lip."""
    P = PLAN[art]
    t = np.clip((YY - P['far']) / (P['lip'] - P['far']), 0, 1)
    lo, hi = shoreline(P)
    on = (YY >= P['far']) & (XX >= lo) & (XX <= hi)
    s = 8.2 - 4.4 * t + 2.0 * (vn(XX + 0.5 * YY, YY * 3.2, 5.0, 61) - 0.5)
    im[on] = colours('ga_chattooga_river', whole(np.clip(s, 2.2, 8.6), 2))[on]


def mist(im, art):
    """Morning mist where the river comes out of the hills."""
    P = PLAN[art]
    a, b = P['gap']
    d = np.hypot((XX - (a + b) / 2) / 19, (YY - P['far'] - 0.5) / 4.2)
    k = 0.85 * np.clip(1.25 - d, 0, 1) * (0.75 + 0.5 * vn(XX, YY * 2, 7.0, 9))
    im += (arr(ramp('ga_haze', 8.4)) - im) * np.clip(k, 0, 0.9)[..., None]


# ---- the rapid

def bed(im, art):
    """The dark wet ledge under the rapid, and the pool below it."""
    P = PLAN[art]
    on = YY >= P['lip']
    s = 1.6 + 2.6 * (vn(XX + 0.6 * YY, YY * 1.8, 5.0, 33) - 0.4)
    im[on] = colours('ga_chattooga_rock', whole(np.clip(s, 0.4, 4)))[on]
    deep = (YY > P['lip'] + 10) & (XX > 24)                # nearer us the rock lies under deep water
    im[deep] = arr(ramp('ga_chattooga_river', 2))


_FLOW = {}


def flow(pts):
    """For every pixel: how far along the strand it lies, its place across it (-1 .. 1), and the mask."""
    line = spline([(x, y, w) for x, y, w in pts])
    seg = np.hypot(np.diff(line[:, 0]), np.diff(line[:, 1]))
    run = np.concatenate([[0], np.cumsum(seg)])
    d = np.hypot(XX[..., None] - line[:, 0], YY[..., None] - line[:, 1])
    i = d.argmin(-1)
    j = np.clip(i, 1, len(line) - 2)
    tx, ty = line[j + 1, 0] - line[j - 1, 0], line[j + 1, 1] - line[j - 1, 1]
    n = np.hypot(tx, ty)
    across = ((XX - line[i, 0]) * -ty + (YY - line[i, 1]) * tx) / n
    along = run[i] + ((XX - line[i, 0]) * tx + (YY - line[i, 1]) * ty) / n
    side = across / (line[i, 2] / 2)
    end = run[-1] + 1 + 5 * vn(across, 0 * across, 2.4, 31)
    on = (np.abs(side) <= 1 + 0.3 * (vn(XX, YY, 2.5, 5) - 0.5)) & (along > -1) & (along < end)
    for _ in range(3):                                     # no pinholes
        full = np.pad(on, 1, mode='edge').astype(int)
        on = on | (full[:-2, 1:-1] + full[2:, 1:-1] + full[1:-1, :-2] + full[1:-1, 2:] >= 3)
    return along, side, across, on


def strands(art):
    if art not in _FLOW:
        _FLOW[art] = [(kind,) + flow(pts) for kind, pts in PLAN[art]['strands']]
    return _FLOW[art]


def dashes(along, across, p, seed, wide=2.0):
    """Soft broken dashes that slide down the threads two pixels a pose: -1 .. 1."""
    thread = np.floor(across / wide + 0.8 * vn(along, across, 6.0, seed))
    ph = 16 * _hash(thread, 2.0, seed)
    return np.cos(2 * np.pi * (along - 2 * p + ph) / 16), _hash(thread, 5.0, seed) - 0.5


_WET = {}


def gaps(im, art):
    """Lone specks of rock inside the white water, which would read as eyes, go under the foam."""
    if art not in _WET:
        wet = np.zeros((N, N), bool)
        for _, _, _, _, on in strands(art):
            wet |= on & (YY >= PLAN[art]['lip'])
        first = wet.copy()
        for _ in range(4):
            q = np.pad(wet, 1, mode='edge').astype(int)
            round_it = sum(q[1 + j:N + 1 + j, 1 + i:N + 1 + i] for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j)
            wet = wet | ((round_it >= 5) & (YY > PLAN[art]['lip'] + 1))
        _WET[art] = wet & ~first
    im[_WET[art]] = arr(ramp('ga_chattooga_foam', 6))


def rapid(im, art, p):
    P = PLAN[art]
    for n, (kind, along, side, across, on) in enumerate(strands(art)):
        wave, tone = dashes(along, across, p, 40 + n)
        on = on & (YY >= PLAN[art]['lip'] - (kind != 'white') * 1)
        if kind == 'white':
            s = 5.9 + 1.2 * wave + 3.4 * tone + 2.2 * (vn(along, across * 2, 5.0, 8 + n) - 0.5) - 1.4 * side
            s = s - 2.6 * np.clip((along - P['foam'][0]) / P['foam'][1], 0, 1)
            # and it boils up bright again at its foot
            s = s + 3.4 * np.clip((along - P['foam'][0] - 13 - 2 * vn(XX, YY, 2.0, 12)) / 3, 0, 1)
            c = colours('ga_chattooga_foam', whole(np.clip(s, 1.5, 9.4)))
        else:
            # a smooth tongue: deep jade in the middle, brighter where it bends over the lip, foam along both sides
            s = 4.4 + 2.4 * np.exp(-((along - 5) / 4.0) ** 2) + 0.7 * wave + 1.6 * tone - 1.0 * side
            c = colours('ga_chattooga_river', whole(np.clip(s, 1.6, 8.4)))
            rim = (np.abs(side) > 0.84 - 0.008 * along) & (along > 10)
            f = colours('ga_chattooga_foam', whole(np.clip(7.6 + 1.2 * wave + 2.0 * tone - 1.2 * side, 3, 9.4)))
            c = np.where(rim[..., None], f, c)
        im[on] = c[on]


def pool(im, art, p):
    """The run below the rapid: deep green water with foam streaks that stream away to the right."""
    P = PLAN[art]
    top = P['pool'] + curve([(0, 55), (20, 56), (40, 54), (52, 50), (64, 45)], XX)
    on = YY > top
    d = YY - top
    x = XX + 2.2 * np.sin(YY * 0.9) - p
    s = 3.6 - 0.12 * d + 1.6 * (vn(XX, YY * 2.5, 5, 63) - 0.5)
    c = colours('ga_chattooga_river', whole(np.clip(s, 1.5, 6)))
    row = np.floor(YY / 2 + 0.4 * np.sin(XX / 7.0))
    w = np.cos(2 * np.pi * (x + 32 * _hash(row, 1.0, 3)) / 32) + 0.5 * _hash(row, 4.0, 3)
    fo = colours('ga_chattooga_foam', whole(np.clip(3.2 + 8.0 * (w - 0.45), 2.4, 8.6)))
    streak = (w > 0.55) & ((YY + np.floor(XX / 9)) % 4 < 2)
    c = np.where(streak[..., None], fo, c)
    im[on] = c[on]


def boulder(im, x, y, rx, ry, seed, foam=True, tone=4.6):
    """A rounded boulder: a warm top where the sun lands, moss over its crown, a dark wet foot and a collar of foam."""
    ux, uy = (XX - x) / rx, (YY - y) / ry
    a = np.arctan2(uy, ux)
    r = np.hypot(ux, uy)
    edge = 0.97 + 0.22 * (vn(a * 1.7 + 6, seed, 1.0, seed) - 0.5)
    on = (r < edge) & (uy < 0.74)
    z = np.sqrt(np.clip(1 - (r / edge) ** 2, 0, 1))
    big = vn(XX + 0.5 * YY, YY * 1.5, 4.5, seed) - 0.5    # a few broad worn faces, no speckle
    s = tone - 1.6 + 3.2 * (ux * 0.50 - uy * 0.62) + 1.8 * z + 2.2 * big
    wet = 0.74 - (2.2 + 1.2 * vn(XX, 0 * YY, 2.0, seed + 2)) / ry
    s = np.where(uy > wet, np.minimum(s, 1.2), s)
    im[on] = colours('ga_chattooga_rock', whole(np.clip(s, 0.6, 8.4)))[on]
    hang = -0.34 + 0.34 * (vn(XX, 0 * YY, 2.6, seed + 4) - 0.3)
    hang += 0.5 * np.clip(-ux - 0.1, 0, 1) - 0.3 * np.clip(ux, 0, 1)
    cap = on & (uy < hang)
    g = 4.4 + 2.4 * ux - 2.0 * (uy + 0.6) + 1.2 * (_hash(XX, YY, seed) - 0.5) - 1.6 * (uy > hang - 1.2 / ry)
    im[cap] = colours('ga_leaf', whole(np.clip(g, 1.6, 7.6)))[cap]
    if foam:
        low = np.round(y + 0.74 * ry + 0.8 * np.sin(XX * 0.9 + seed) - 1.8 * ux ** 2)
        c = on & (YY >= low)
        im[c] = colours('ga_chattooga_foam', whole(7.4 + 1.6 * ux - 1.8 * (YY > low)))[c]


# ---- the raft

def turn(v, pitch, yaw=-16.0, lift=30.0):
    """From the raft's own axes (forward, up, toward us) to the panel: (across, down, nearness)."""
    a, b, e = (math.radians(q) for q in (pitch, yaw, lift))
    x, y, z = v
    x, z = x * math.cos(b) + z * math.sin(b), z * math.cos(b) - x * math.sin(b)
    x, y = x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)
    return x, -(y * math.cos(e)) + z * math.sin(e), z * math.cos(e) + y * math.sin(e)


HULL = dict(half=13.4, beam=6.4, tube=2.5, rise=3.6)


def rise(x, size):
    return HULL['rise'] * size * np.abs(x / (HULL['half'] * size)) ** 3.0


_RAFT = {}


def raft_points(size):
    """The raft as points with normals and a part: 0 tube, 1 floor, 2 thwart."""
    if size in _RAFT:
        return _RAFT[size]
    L, B, r = (HULL[k] * size for k in ('half', 'beam', 'tube'))
    out = []
    u = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    q = 3.0                                                # a rounded oblong
    cx = L * np.sign(np.cos(u)) * np.abs(np.cos(u)) ** (2 / q)
    cz = B * np.sign(np.sin(u)) * np.abs(np.sin(u)) ** (2 / q)
    run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(cx, append=cx[0]), np.diff(cz, append=cz[0])))])
    even = np.linspace(0, run[-1], 600, endpoint=False)    # evenly spaced round the hull
    cx, cz = np.interp(even, run, np.append(cx, cx[0])), np.interp(even, run, np.append(cz, cz[0]))
    cy = rise(cx, size)
    tx, tz = np.roll(cx, -1) - np.roll(cx, 1), np.roll(cz, -1) - np.roll(cz, 1)
    n = np.hypot(tx, tz)
    nx, nz = tz / n, -tx / n
    flip = np.where(nx * cx + nz * cz < 0, -1, 1)
    nx, nz = nx * flip, nz * flip
    for w in np.linspace(0, 2 * np.pi, 90, endpoint=False):
        c, s = math.cos(w), math.sin(w)
        out.append(np.stack([cx + r * c * nx, cy + r * s, cz + r * c * nz, c * nx, 0 * cx + s, c * nz, 0 * cx], 1))
    gx, gz = np.meshgrid(np.linspace(-1, 1, 120), np.linspace(-1, 1, 60))
    m = np.abs(gx) ** q + np.abs(gz) ** q < 1
    gx, gz = gx[m] * L * 0.94, gz[m] * B * 0.94
    out.append(np.stack([gx, rise(gx, size) - 0.8 * r, gz, 0 * gx, 0 * gx + 1, 0 * gx, 0 * gx + 1], 1))
    for at in (-0.36, 0.34):
        for w in np.linspace(0, 2 * np.pi, 24, endpoint=False):
            z = np.linspace(-B, B, 60)
            c, s = math.cos(w), math.sin(w)
            k = 0.62 * r
            out.append(np.stack([0 * z + at * L + k * c, 0 * z + k * s + 0.2, z, 0 * z + c, 0 * z + s, 0 * z,
                                 0 * z + 2], 1))
    _RAFT[size] = np.concatenate(out)
    return _RAFT[size]


def raft(im, x, y, pitch, size):
    """The raft itself, each pixel taking the part and the tone it shows most of."""
    q = raft_points(size)
    sx, sy, sz = turn((q[:, 0], q[:, 1], q[:, 2]), pitch)
    nx, ny, nz = turn((q[:, 3], q[:, 4], q[:, 5]), pitch)
    light = 0.50 * nx - 0.80 * ny + 0.25 * nz
    part = q[:, 6]
    tone = np.where(part == 1, 0, np.where(light > 0.80, 4, np.where(light > 0.15, 3, np.where(light > -0.35, 2, 1))))
    S = 4
    px, py = np.floor((sx + x + 0.5) * S).astype(int), np.floor((sy + y + 0.5) * S).astype(int)
    ok = (px >= 0) & (px < N * S) & (py >= 0) & (py < N * S) & (sz > -99)
    order = np.argsort(sz[ok], kind='stable')
    big = np.full((N * S, N * S), -1)
    big[py[ok][order], px[ok][order]] = tone[ok][order]
    cells = big.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    votes = np.stack([(cells == t).sum(-1) for t in range(5)], -1)
    on = votes.sum(-1) >= S * S / 2
    best = votes.argmax(-1)
    for t, c in enumerate(RAFT):
        im[on & (best == t)] = arr(c)
    return on


RAFT = ['#8C4428', '#A44A20', '#EC9822', '#F9B62C', '#FFDC62']

# a paddler from the side, looking ahead: h helmet, H its lit top, s skin, v life jacket, V its lit side, a sleeve
PADDLER = {True: ['.hH.',
                  'hhhH',
                  '.kss',
                  'vVVa',
                  'vvVa',
                  'vvV.',
                  '.ll.'],
           False: ['.hH.',
                   'hhhH',
                   '.kss',
                   'vVVa',
                   'vvVa',
                   '.ll.']}
KIT = {'v': '#DC3A2E', 'V': '#FF6E48', 'a': '#4878D8', 'l': '#B0601E', 's': '#F2B48E', 'k': '#A05C4C'}
HELMET = {'h': '#4684EC', 'H': '#A8D8FF'}
SHAFT, BLADE, BLADE2 = '#5E4450', '#FF7A2C', '#DC501E'
# where they sit: along the raft, toward us or away; and each one's paddle, up: its angle from ahead and its length.
# Four of them close by, three in the smaller raft under the clock
CREW = {True: [(-9.5, 1.5, 128, 9), (-3.4, -4.6, 98, 9), (2.6, 4.6, 62, 10), (8.4, -4.0, 38, 9)],
        False: [(-9.0, 1.0, 126, 10), (-0.6, -3.6, 106, 10), (7.6, 3.0, 42, 11)]}


def stroke(im, x0, y0, angle, length):
    """A paddle from a hand: a dark shaft and a broad bright blade at its end."""
    a = math.radians(angle)
    dx, dy = math.cos(a), -math.sin(a)
    for i in range(int(length) * 2 + 1):
        t = i / 2
        x, y = x0 + dx * t, y0 + dy * t
        if t < length - 3:
            dot(im, round(x), round(y), SHAFT)
    for i in range(7):
        t = length - 3 + i / 2
        for w, c in ((0.5, BLADE2), (-0.5, BLADE)):
            dot(im, round(x0 + dx * t - dy * w), round(y0 + dy * t + dx * w), c)


def crew(im, x, y, pitch, size):
    """The paddlers, the farther ones first, each with a paddle held up beside them."""
    seats = []
    people = CREW[size > 0.9]
    for i, (along, side, _, _) in enumerate(people):
        sx, sy, near = turn((along * size, rise(along * size, size) + 2.2, side * size), pitch)
        seats.append((near, i, int(round(x + sx)), int(round(y + sy))))
    for near, i, sx, sy in sorted(seats):
        rows = PADDLER[size > 0.9]
        ang, ln = people[i][2:]
        hx, hy = sx + (2 if ang < 90 else -1), sy - (3 if size > 0.9 else 2)
        stroke(im, hx, hy, ang, ln * size)
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                c = KIT.get(ch) or HELMET.get(ch)
                if c:
                    dot(im, sx - 1 + k, sy - len(rows) + 1 + j, c)


# the raft's middle at each pose: quick while it is half hidden, steady down the tongue and over the wave, so that no step
# changes too much of the panel at once
WHERE = {15: None, 16: None, 17: None, 18: None, 19: None, 20: -18, 21: -10, 22: -3, 23: 3, 24: 7, 25: 11, 26: 15, 27: 19,
         28: 23, 29: 26, 30: 28, 31: 30, 0: 32, 1: 34, 2: 36, 3: 38, 4: 40, 5: 43, 6: 45, 7: 47, 8: 50, 9: 53, 10: 56, 11: 60,
         12: 66, 13: 73, 14: 81}


def place(art, p):
    """The raft's middle and how far its bow dips at pose p, or None while the river runs on alone."""
    x = WHERE[p % BEATS]
    t = PLAN[art]['track']
    return None if x is None else (x, round(float(curve([q[:2] for q in t], x))), curve([(q[0], q[2]) for q in t], x))


# ---- the wave and the spray

def wave(im, art, p):
    """The wave that stands at the tongue's foot: its white lip curls back upstream over a hollow of clear jade, and
    behind the lip the foam tumbles away to the right."""
    dx, dy = PLAN[art]['wave']
    k = PLAN[art]['size']
    x, y = np.floor((XX - dx) / k), np.round((YY - dy) / k)
    top = curve([(0, 2.4), (3, -0.6), (7, -2.4), (12, -2.6), (18, -0.6), (24, 2.4), (30, 5)], x)
    top = np.round(top + 1.2 * (vn(x - p, 0 * x, 3.0, 91) - 0.5) * (x > 8))
    foot = np.round(curve([(0, 4.4), (2, 10.6), (8, 12), (15, 11), (22, 10), (30, 8)], x)
                    + 2.4 * (vn(x, 0 * x, 2.6, 17) - 0.5))
    on = (x >= 0) & (x < 30) & (y >= top) & (y <= foot)
    s = 9.4 - 0.78 * (y - top) + 2.4 * (vn(x - p, y * 1.5 + 0.4 * x, 3.5, 23) - 0.5)
    im[on] = colours('ga_chattooga_foam', whole(np.clip(s, 3.4, 9.4)))[on]
    # the hollow opens to the left, where the tongue's clear water slides in under the lip
    edge = curve([(2.4, -9), (3.4, 2), (4.6, 4.6), (6, 5.4), (7.4, 5), (8.6, 3), (9.4, -2), (10, -9)], y)
    hollow = (x <= np.round(edge)) & (x >= -6) & (y >= 3) & (y <= 9)
    s = 2.2 + 0.45 * (y - 3) + 0.22 * x
    im[hollow] = colours('ga_chattooga_river', whole(np.clip(s, 1.6, 6)))[hollow]
    for i, j, t in ((-3, 4, 9), (-3, 5, 7), (-2, 3, 9), (-2, 4, 9), (-1, 2, 9), (-1, 3, 9), (0, 3, 8), (1, 3, 8), (-2, 5, 7),
                    (-1, 4, 8)):                           # the lip, falling back upstream
        dot(im, dx + i, round(dy + j * k), ramp('ga_chattooga_foam', t))


# tongues of spray: (angle, length, root width), no two alike, and loose drops past their ends: (angle, reach)
SPRAY_TONGUES = [(150, 10, 5), (128, 17, 6), (106, 15, 5), (88, 23, 7), (69, 17, 6), (51, 22, 7), (31, 14, 6)]
SPRAY_DROPS = [(122, 21), (99, 25), (62, 23), (57, 27.5), (40, 24)]
SPRAY_SIZE = {27: 0.14, 28: 0.28, 29: 0.42, 30: 0.56, 31: 0.67, 0: 0.76, 1: 0.83, 2: 0.88, 3: 0.90, 4: 0.87, 5: 0.80, 6: 0.70,
              7: 0.58, 8: 0.45, 9: 0.32, 10: 0.20, 11: 0.10}


def spray(im, art, p):
    """The splash where the bow meets the wave: it leaps in three poses and sinks in six."""
    k = SPRAY_SIZE.get(p % BEATS, 0) * PLAN[art]['size']
    if not k:
        return
    x, y = PLAN[art]['hit']
    for i, (ang, ln, w) in enumerate(SPRAY_TONGUES):
        a = math.radians(ang)
        ux, uy = math.cos(a), -math.sin(a)
        along = (XX - x) * ux + (YY - y) * uy
        across = np.abs(-(XX - x) * uy + (YY - y) * ux)
        t = along / (ln * k)
        wide = 0.5 * w * np.clip(1 - t, 0, 1) ** 0.6 * (0.8 + 0.6 * vn(along, 0 * along + i, 2.0, i))
        on = (t >= 0) & (t < 1) & (across <= np.maximum(wide, 0.4))
        s = 9.4 - 4.4 * (across / np.maximum(wide, 0.5)) * ((-(XX - x) * uy + (YY - y) * ux) < 0) - 1.6 * t
        im[on] = colours('ga_chattooga_foam', whole(np.clip(s, 5, 9.4)))[on]
    if k > 0.3 * PLAN[art]['size']:
        for i, (ang, far) in enumerate(SPRAY_DROPS):
            a = math.radians(ang)
            q = (round(x + math.cos(a) * far * k), round(y - math.sin(a) * far * k))
            dot(im, *q, ramp('ga_chattooga_foam', 8.6))
            if i % 3 == 0:
                dot(im, q[0] + 1, q[1], ramp('ga_chattooga_foam', 6))


# ---- putting it together

_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        banks(im, art)
        _STILL[art] = im
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = still(art).copy()
    upstream(im, art)
    mist(im, art)
    bed(im, art)
    rapid(im, art, p)
    gaps(im, art)
    pool(im, art, p)
    for b in P['rocks']:
        boulder(im, *b)
    spray(im, art, p)
    at = place(art, p)
    if at:
        x, y, pitch = at
        raft(im, x, y, pitch, P['size'])
        crew(im, x, y, pitch, P['size'])
    wave(im, art, p)
    for b in P['near']:
        boulder(im, *b, foam=False)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
