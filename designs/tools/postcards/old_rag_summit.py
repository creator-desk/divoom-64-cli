"""old-rag-summit: Old Rag, in the Virginia series.

The picture. Early on an April morning on the bare granite top of Old Rag, in the Blue Ridge. Huge weathered blocks are
stacked and leaning on each other: pale warm grey with green lichen, lilac where the sun has not reached, split by dark
slanting cracks. Three hikers stand tiny on top in bright jackets and packs. Beyond them fog fills every valley, a pale
sea lying in level banks, and only the dark blue-green ridge tops stand out of it. A raven hangs on the wind.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The raven hangs on the wind and a hiker points at it. It tilts, slides
down over the fog and slips away behind the rocks; the hiker lowers her arm and turns to look after it. The fog
swells round the ridge tops and sinks again. Then a raven comes in from the right on the wind, the hiker turns back and
points, and it hangs where it began. Frame 0: raven and pointing hiker.

How it is drawn. The boulders are solids (`ROCKS`): rounded blocks, each with its own size, lean and cracks, seen a
little from above, with one low sun on the right that also casts their shadows. Tones are rounded to whole ramp steps.
Fog banks and ridge tops are laid one over another, far to near. Hikers and raven are drawn by hand.

The face. The same summit, lower and smaller: open sky behind the clock and the date, and the fog's horizon below them.
Nothing at x 10-54 above row 28 moves.

Text, sky, mist and green ramps and the helpers are the series' own, from virginia_bluebells.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'old-rag-summit'
FRAMES, SPEED = 48, 200
META = {"title": "Old Rag", "category": "nature",
        "description": "Hikers stand tiny on the granite boulders of Old Rag's summit in Virginia while fog fills the "
                       "valleys of the Blue Ridge and a raven rides the wind. #virginia #blueridge #pixelart"}
TEXT = ('#083624', '#600840')

pk.register_ramps({
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # this design's own. Granite: violet-black cracks (0), lilac shade (2-4), warm grey (5-7), first sun (8-10)
    'va_old_rag_granite': pk.make_ramp(['#2A2348', '#4A4472', '#716A94', '#92869A', '#B4A298', '#D6C0A6', '#F8E4C6']),
    # lichen on it, step for step as light as the granite
    'va_old_rag_lichen': pk.make_ramp(['#24304A', '#3C5264', '#5A7870', '#7A906E', '#98A87C', '#B8C294', '#DEE0B8']),
    # ridge tops above the fog: deep blue-green (0-3), blue with distance (4-7), and haze (8-10)
    'va_old_rag_ridge': pk.make_ramp(['#0E3446', '#1C5060', '#347486', '#5E98B0', '#94BAD2', '#C8D8EA']),
    # fog: blue-lilac hollows (0-3), pale lilac body (4-6), rose and cream crests (7-10)
    'va_old_rag_fog': pk.make_ramp(['#6484BE', '#869ED0', '#A6B6E0', '#C4C8EA', '#E2D2E4', '#FCE4D6']),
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


# ---- the boulders as solids. In panel pixels: x to the right, y up (minus the row), z toward us.

SUB = 4                                             # rays a pixel, each way
SUN = np.array([0.74, 0.52, 0.42]) / np.linalg.norm([0.74, 0.52, 0.42])

# Each block: the column and row of its middle, its depth; half its width, height and thickness; its lean (degrees, more
# lowers the right end), how far it is turned to the side and how far its top tips toward us; how round its edges are
# (a share of its smallest half); its cracks in its own plane: (slant in degrees from upright, place along it, width).
ROCKS = [
    # the great back of the summit, and the long block on it where the hikers stand
    dict(at=(17, 47, 0), half=(21, 12.5, 14), turn=(7, -24, 20), soft=0.5, cracks=[(24, 5, 0.75), (-52, -10, 0.6)]),
    dict(at=(21.5, 31.5, -3), half=(13.5, 6.4, 9), turn=(-7, -30, 22), soft=0.4, cracks=[(-32, 4.5, 0.6)]),
    # a tall one leaning in from the left
    dict(at=(1, 29, 2), half=(7.5, 12, 8), turn=(17, 22, 12), soft=0.42, cracks=[(70, 1, 0.5)]),
    # one leaning back against the great one, on the right
    dict(at=(42, 47.5, 1), half=(8.6, 12.5, 9), turn=(-24, -34, 16), soft=0.4, cracks=[(62, -3, 0.6)]),
    # fallen blocks below, running off the panel
    dict(at=(57, 59, 5), half=(11, 8, 9), turn=(13, -20, 24), soft=0.42, cracks=[]),
    dict(at=(27, 64, 13), half=(19, 7.5, 9), turn=(-5, 18, 22), soft=0.45, cracks=[(-38, 4, 0.7)]),
    dict(at=(3, 62, 15), half=(8.5, 7, 8), turn=(15, -16, 18), soft=0.45, cracks=[]),
]
# the face looks from farther off: (scale, columns, rows) laid on every block
VIEW = {True: (1.0, 0.0, 0.0), False: (0.82, 0.0, 16.0)}


def placed(art):
    k, dx, dy = VIEW[art]
    return [dict(r, at=(r['at'][0] * k + dx, r['at'][1] * k + dy, r['at'][2] * k), half=tuple(h * k for h in r['half']),
                 cracks=[(a, b * k, w * (0.5 + 0.5 * k)) for a, b, w in r['cracks']]) for r in ROCKS]


def turned(a):
    """The rotation that takes view axes to a block's own axes: lean, side turn, tip."""
    r, y, p = (math.radians(v) for v in a)
    rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    return rz @ ry.T @ rx.T


def block(rock, i, p):
    """The distance from points p to one block, weathered: rounded edges, broad hollows, and its cracks cut in."""
    q = (p - np.array([rock['at'][0], -rock['at'][1], rock['at'][2]])) @ turned(rock['turn']).T
    half = np.array(rock['half'], float)
    r = rock['soft'] * half.min()
    # the block narrows a little upward and swells in places
    taper = 1 + 0.10 * q[:, 1] / half[1]
    u = np.stack([q[:, 0] * taper, q[:, 1], q[:, 2]], 1)
    e = np.abs(u) - (half - r)
    d = np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
    w = 7.0 / half.max()
    d = d + 0.055 * half.min() * (np.sin(w * 0.9 * q[:, 0] + 2.1 * i) * np.cos(w * 0.8 * q[:, 2] + i)
                                 + 0.7 * np.sin(w * 1.3 * q[:, 1] + w * 0.5 * q[:, 0] + 1.3 * i))
    for slant, place, wide in rock['cracks']:
        a = math.radians(slant)
        away = np.abs(q[:, 0] * math.cos(a) + q[:, 1] * math.sin(a) - place + 0.8 * np.sin(0.5 * q[:, 1] + i)) - wide
        d = np.maximum(d, -np.maximum(away, -(d + 4.0)))
    return d


def march(rocks, o, d, reach, steps=90):
    """How far along each ray the first block is, and which (-1: none)."""
    t, who, live = np.zeros(len(o)), np.full(len(o), -1), np.arange(len(o))
    for _ in range(steps):
        if not len(live):
            break
        p = o[live] + d * t[live, None]
        e = np.stack([block(rk, i, p) for i, rk in enumerate(rocks)], 1)
        near = e.min(1)
        hit = near < 0.05
        who[live[hit]] = e[hit].argmin(1)
        t[live] += np.where(hit, 0, np.maximum(near, 0.05) * 0.8)
        live = live[~hit & (t[live] < reach)]
    return t, who


def boxes(a):
    """Each pixel's rays as its last axis."""
    return a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)


def boulders(art):
    """The rocks' picture, and where they are: granite or lichen at whole ramp steps, dark in the cracks."""
    rocks = placed(art)
    g = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    px, py = np.meshgrid(g, g)
    o = np.stack([px.ravel(), -py.ravel(), np.full(px.size, 40.0)], 1)
    t, who = march(rocks, o, np.array([0, 0, -1.0]), 90)
    on = who >= 0
    p = o[on] + np.array([0, 0, -1.0]) * t[on, None]
    field = lambda q: np.stack([block(rk, i, q) for i, rk in enumerate(rocks)], 1).min(1)  # noqa: E731
    nrm = np.stack([field(p + h) - field(p - h) for h in np.eye(3) * 0.3], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    _, hid = march(rocks, p + nrm * 0.4, SUN, 45, 60)
    sun = hid < 0
    # how open each place is: close blocks shade each other
    open_ = np.mean([np.clip(field(p + nrm * h) / h, 0, 1) for h in (1.2, 2.6, 5.0)], axis=0)
    lit = np.clip(nrm @ SUN, 0, 1) * sun
    s = 1.4 + 1.5 * nrm[:, 1] + 1.6 * open_ + 0.9 * nrm[:, 0] + (1.0 + 4.4 * lit) * (lit > 0.05)
    s = np.where(open_ < 0.42, np.minimum(s, 1.2), s)
    step, mine, moss = np.full(px.size, np.nan), np.full(px.size, -1), np.zeros(px.size)
    step[on], mine[on] = s, who[on]
    # lichen: broad patches that keep to each block and like the tops
    k, dx, dy = VIEW[art]
    x, y, z = (p[:, 0] - dx) / k, (p[:, 1] + dy) / k, p[:, 2] / k
    a = vn(x + 9 * who[on] + 0.5 * z, 1.25 * y + 7 * who[on], 5.0, 31)
    b = vn(x + 3 * who[on], y + 0.6 * z, 2.2, 37)
    moss[on] = (0.68 * a + 0.32 * b + 0.06 * nrm[:, 1]) > 0.625
    m, st, mo = boxes(mine), boxes(step), boxes(moss)
    im, cover = np.zeros((N, N, 3)), np.zeros((N, N), bool)
    for r in range(N):
        for c in range(N):
            ids, count = np.unique(m[r, c], return_counts=True)
            me = ids[np.argmax(count)]
            if me < 0:
                continue
            q = m[r, c] == me
            cover[r, c] = True
            tone = 1.35 * round(float(np.nanmean(st[r, c][q])) / 1.35)
            im[r, c] = arr(ramp('va_old_rag_lichen' if mo[r, c][q].mean() > 0.5 and tone > 1
                                else 'va_old_rag_granite', tone))
    # no lone pixel standing up from an edge
    pad = np.pad(cover, 1, mode='edge')
    return im, cover & (pad[1:-1, :-2] | pad[1:-1, 2:] | pad[:-2, 1:-1])


# ---- sky, ridge tops and fog

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['warm']
    s = s + 1.6 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.4 * r)) ** 2)
    return colours('va_sky', whole(s, 3))


def swell(p):
    """How high the fog stands at pose p: 0 low, 1 high."""
    return 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)


def ridge(im, line, near, seed):
    """A wooded ridge top out of the fog: one dark tone, the first sun along its right-hand slopes."""
    top = np.round(curve(line, XX) - (0.7 * vn(XX, 0 * XX, 2.6, seed) if near < 6 else 0))
    on = YY >= top
    d = YY - top
    falls = curve(line, XX + 1) - curve(line, XX - 1)
    s = near + 0.35 * d + 1.5 * (d < 1) * (falls > 0.1) + 0.9 * (vn(XX - 0.8 * YY, YY, 3.2, seed + 3) > 0.62)
    im[on] = colours('va_old_rag_ridge', whole(s, 1))[on]


def bank(im, row, high, deep, p, seed, light, way=1):
    """One bank of fog from its soft crest down: low billows, cream where the sun meets them, lilac-blue hollows in level
    streaks below. It drifts once a loop. high: how many rows it swells; deep: rows from its crest to its hollows."""
    u = 2 * math.pi * (XX / 64.0 - way * p / BEATS)
    v = 2 * math.pi * XX / 64.0
    crest = row - high * swell(p) + 0.8 * np.sin(v + seed) \
        - (1.0 + 0.5 * np.sin(u + seed)) * np.abs(np.sin(1.5 * u + 1.1 * seed + 0.6 * np.sin(v + seed))) ** 0.7
    d = YY - crest
    two = np.floor(YY / 2)
    streak = np.sin(u + 2.2 * two + seed) + 0.6 * np.sin(2 * u - 1.7 * two + seed)
    s = light - 5.8 * ease((d - 0.6) / deep) + 0.9 * np.round(streak) * (d > 2)
    a = whole(ease((d + 1.2) / 2.2), 4)[..., None]
    im[:] = im * (1 - a) + colours('va_old_rag_fog', whole(s, 1)) * a


# ---- hikers and raven

# hikers face right: h hair or cap, s skin, j jacket, l its lit side, k pack, t trousers, b boots
HIKER = {
    'stand': ['.hh..', '.hs..', 'kjl..', 'kjl..', '.jl..', '.tt..', '.tt..'],
    'half': ['.hh..', '.hs..', 'kjl..', 'kjll.', '.jl.s', '.tt..', '.tt..'],
    'point': ['.hh.s', '.hsl.', 'kjl..', 'kjl..', '.jl..', '.tt..', '.tt..'],
}
WEAR = [dict(h='#7A2E28', s='#E8A888', j='#D8342C', l='#FF6A48', k='#1E4E9C', t='#2A2850'),
        dict(h='#342030', s='#B87858', j='#1C7C9C', l='#34B4C4', k='#F08828', t='#3A2C40'),
        dict(h='#2E2030', s='#D89878', j='#F0A81C', l='#FFD848', k='#8C2A78', t='#264060')]

# the raven flies left, seen a little from above and banking: d black, m its sheen, b bill
RAVEN = {
    'hang': ['.........d.',
             '......dddd.',
             '....ddddd..',
             '...ddddd...',
             '.dddmmd....',
             'bddmmmdd...',
             '...dddmddd.',
             '...ddd.dddd',
             '..dddd..dd.',
             '..ddd......',
             '.dd........'],
    'lift': ['.......ddd.',
             '.....dddddd',
             '....ddddd..',
             '....dddd...',
             '.dddmmd....',
             'bddmmmd....',
             '..dddmddd..',
             '...ddddddd.',
             '..dddd.dddd',
             '.ddd....dd.',
             '.d.........'],
    'tilt': ['dd.........',
             'dddd.......',
             '.ddddd.....',
             '..ddddd....',
             '.dddmmd....',
             'bddmmmmd...',
             '...ddmddd..',
             '...ddd.dddd',
             '....ddd.dd.',
             '......d....'],
    'slip': ['........ddd',
             '......ddddd',
             '.....ddddd.',
             '...ddddd...',
             '..ddmmddd..',
             '.ddmmmddddd',
             'dddmmddddd.',
             'b..ddd..dd.',
             '....ddd....',
             '.....dd....'],
}
INK = {'d': '#17162E', 'm': '#3C4270', 'b': '#05060F'}


PLAN = {
    True: dict(sky=[(0, 1.6), (7, 2.4), (13, 3.4), (18, 5.2), (22, 7.2)], warm=(60, 20, 22),
               layers=[('ridge', [(0, 22), (14, 20.6), (30, 21.6), (44, 19.8), (54, 20.6), (64, 22)], 7.2, 2),
                       ('bank', 23.2, 0.5, 5, 1, 9, 1),
                       ('ridge', [(26, 31), (36, 27), (43, 24.4), (50, 26), (57, 27), (64, 30)], 3.4, 5),
                       ('bank', 30.2, 2.0, 6, 3, 9.6, -1),
                       ('bank', 35, 1.4, 6, 4, 9.4, 1),
                       ('ridge', [(44, 44), (52, 38), (58, 34.6), (64, 33)], 1.0, 8),
                       ('bank', 42, 2.4, 6, 5, 10, 1),
                       ('bank', 48, 1.4, 6, 7, 10, -1)],
               hikers=[(13, 24, 0), (19, 23, 1), (27, 24, 2)], raven=(47, 6), behind=(25, 31), far=(64, 13)),
    False: dict(sky=[(0, 2.4), (6, 2.65), (18, 3.0), (25, 4.4), (30, 7.0)], warm=(62, 29, 20),
                layers=[('ridge', [(0, 31), (14, 29.6), (30, 30.6), (44, 28.8), (54, 29.6), (64, 31)], 7.2, 2),
                        ('bank', 32.4, 0.5, 5, 1, 9, 1),
                        ('bank', 36, 1.0, 6, 2, 9.6, -1),
                        ('ridge', [(36, 47), (43, 44), (51, 40.6), (58, 41.4), (64, 43)], 3.0, 5),
                        ('bank', 45.4, 1.8, 6, 3, 9.6, -1),
                        ('ridge', [(48, 60), (55, 51.4), (60, 49), (64, 48)], 1.0, 8),
                        ('bank', 54, 2.0, 6, 5, 10, 1)],
                hikers=[(8, 35, 0), (13, 35, 1), (24, 35, 2)], raven=(45, 28), behind=(18, 42), far=(64, 32)),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = sky(PLAN[art]), *boulders(art)
    return _STILL[art]


def put(im, rows, x0, y0, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = arr(legend[ch])


def raven_at(P, p):
    """The raven's pose and place at pose p: it hangs on the wind, tilts and slides down behind the rocks, is away, and
    comes in from the right."""
    (x, y), (bx, by), (fx, fy) = P['raven'], P['behind'], P['far']
    if p <= 4:
        return ('hang', 'hang', 'lift', 'lift', 'hang')[p], x, y
    if p <= 14:
        f = (0.04, 0.14, 0.26, 0.38, 0.50, 0.62, 0.74, 0.86, 0.95, 1)[p - 5]
        return 'tilt' if p < 8 else 'slip', round(x + (bx - x) * f), round(y + (by - y) * f)
    if p >= 22:
        f = (1, 0.80, 0.60, 0.42, 0.26, 0.12, 0.04, 0, 0, 0)[p - 22]
        return 'lift' if p in (24, 25) else 'hang', round(x + (fx - x) * f), round(y + (fy - y) * f)
    return None


def raven(im, pose, x0, y0, cover):
    """Lay the raven where the rocks do not hide it: one piece of it at most, and nothing once only a scrap shows."""
    left = {(x0 + i, y0 + j): ch for j, row in enumerate(RAVEN[pose]) for i, ch in enumerate(row)
            if ch in INK and 0 <= x0 + i < N and 0 <= y0 + j < N and not cover[y0 + j, x0 + i]}
    pieces, todo = [], list(left)
    while todo:
        piece, edge = [], [todo.pop(0)]
        while edge:
            x, y = edge.pop()
            piece.append((x, y))
            near = [q for q in todo if abs(q[0] - x) <= 1 and abs(q[1] - y) <= 1]
            todo = [q for q in todo if q not in near]
            edge += near
        pieces.append(piece)
    best = max(pieces, key=len, default=[])
    for x, y in best if len(best) > 30 else []:
        im[y, x] = arr(INK[left[x, y]])


def hikers_at(p):
    """Each hiker's pose, and whether she faces left."""
    last = ('point', False) if p <= 5 or p >= 27 else ('half', False) if p in (6, 26) else \
        ('stand', 12 <= p <= 21)
    return ('stand', False), ('stand', False), last


def frame_at(p, art):
    P = PLAN[art]
    back, rocks, cover = still(art)
    im = back.copy()
    for kind, *a in P['layers']:
        if kind == 'ridge':
            ridge(im, *a)
        else:
            row, high, deep, seed, light, way = a
            bank(im, row, high, deep, p, seed, light, way)
    bird = raven_at(P, p)
    if bird:
        raven(im, *bird, cover)
    im[cover] = rocks[cover]
    for (x, foot, who), (pose, left) in zip(P['hikers'], hikers_at(p)):
        rows = [r[::-1] for r in HIKER[pose]] if left else HIKER[pose]
        put(im, rows, x - (1 if left else 0), foot - 6, WEAR[who])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'summit')


if __name__ == '__main__':
    skies = {'morning': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:26, 24]} | {c for w in WEAR for c in w.values()} | set(INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
