"""terlingua-ghost-town: Terlingua, for the Texas series.

The picture. Blue hour over the ruins of an old desert mining town. The roofless walls of a few stone and adobe houses
stand on pale gravel with broken, stepped tops; the dusk shows through an empty doorway. One small house still has its
roof, and its one window is lit. That lamp is the only strong warm light: it lies on the gravel in front of the house
and on the wall that faces it. Behind are soft ranks of desert hills, a thin ember of rose along the horizon, and the
first few stars.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): a small grey fox comes in from
the right, stops at the edge of the lamplight with its ears up, and slips on behind the low wall at the left. The
lamp's glow swells and settles once and a few stars come out and fade. Frame 0 is the middle of that stop, so the
gallery shows the fox first; the quiet stretch, with no fox, comes half-way through the loop.

How it is made. The walls stand in a small model of the ground in metres (`WALLS`, `solid`), looked at along one ray
per pixel (`look`), so that their angles, their thickness and the lamp's shadows agree. Each pixel keeps a ramp and a
step, rounded to whole steps. The walls and the ground use two ramps that run from evening blue through mauve and rose
to amber, so that lamplight on stone never turns grey. The fox is a set of hand-drawn poses, hidden only by what stands
nearer. The face looks at the same place with a lower horizon, and nothing at x 10-54 above row 28 moves.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'terlingua-ghost-town'
FRAMES, SPEED = 48, 200
META = {"title": "Terlingua", "category": "nature",
        "description": "Roofless stone and adobe walls in the Terlingua ghost town at blue hour, with the first stars "
                       "out, one window lamplit and a grey fox slipping past. #texas #desert #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

pk.register_ramps({
    # the series' ramps (bluebonnets_hill_country.py)
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: stone and adobe, and pale gravel, from evening blue through mauve and rose to lamplight
    'tx_terlingua_adobe': pk.make_ramp(['#17143E', '#2E2860', '#51427E', '#80608C', '#B87E7E', '#EBA45E', '#FFD27C',
                                        '#FFF0B8']),
    'tx_terlingua_gravel': pk.make_ramp(['#1E1A48', '#383068', '#5C4E82', '#877294', '#B89290', '#E8B07A', '#FFD68C',
                                         '#FFF2C0']),
})
SKY, ADOBE, GRAVEL = 'tx_sky', 'tx_terlingua_adobe', 'tx_terlingua_gravel'


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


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
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the place, in metres: x to the right, z away from us, y up

# Each wall: its two ends (x, z), thickness, the stepped top as (metres along, height from there on), openings as
# (from, to, sill, head), and a seed for its stones.
WALLS = [
    # the big roofless house: its front, with an empty doorway that has lost its lintel
    dict(a=(-4.75, 7.3), b=(-1.25, 9.3), thick=0.5, seed=3, tone=0.0, rough=1.0,
         top=[(0, 3.9), (1.0, 4.1), (1.35, 3.75), (1.75, 3.35), (2.35, 3.5), (2.75, 3.1), (3.05, 2.6), (3.4, 2.2),
              (3.7, 1.5)],
         holes=[(1.7, 2.6, 0.0, 2.75)]),
    # a far broken wall between the two houses, low under the ember
    dict(a=(-1.85, 16.6), b=(1.7, 15.2), thick=0.5, seed=5, tone=0.5, rough=0.6,
         top=[(0, 2.5), (0.5, 2.8), (1.1, 2.3), (1.5, 1.75), (2.3, 2.0), (2.9, 1.6)], holes=[]),
    # the low wall near us that the fox slips behind
    dict(a=(-3.2, 4.7), b=(-0.85, 4.4), thick=0.45, seed=12, tone=-0.3, rough=1.1, stone=(0.3, 0.17),
         top=[(0, 1.0), (0.75, 1.1), (1.15, 0.92), (1.5, 1.04), (1.85, 0.84), (2.1, 0.5), (2.25, 0.2)], holes=[]),
]
# The face shows the big ruin smaller, so there it is plainer: square ends, level breaks, a square doorway and faint
# courses, with the lamplit end one clean plane.
FACE_RUIN = dict(a=(-4.2, 7.55), b=(-1.3, 9.3), thick=0.5, seed=3, tone=0.2, rough=0.0, ragged=0.0, course=0.42,
                 top=[(0, 4.1), (0.62, 3.6), (1.95, 3.15), (2.5, 2.6), (2.95, 1.95)], holes=[(0.92, 1.86, 0.0, 2.95)])


def ruins(art):
    return WALLS if art else [FACE_RUIN] + WALLS[1:]


HOUSE = dict(a=(0.95, 11.3), b=(3.65, 9.35), deep=3.2, high=2.5, window=(0.95, 1.85, 0.95, 1.85),
             door=(2.4, 3.0, 0.0, 1.8))
# fallen stones at the walls' feet: (x, z, radius)
RUBBLE = [(-.95, 9.1, .32), (-.55, 8.8, .2), (-1.7, 8.6, .26), (-.62, 4.25, .17), (-.4, 4.7, .12), (4.7, 8.7, .26)]

VIEW = {True: dict(f=62.0, eye=1.6, row=34.0, mid=31.0), False: dict(f=54.0, eye=1.6, row=42.0, mid=32.0)}


def frame_of(a, b):
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    ln = math.hypot(*d)
    d = d / ln
    return a, d, ln, np.array([d[1], -d[0]]) if d[0] * a[1] - d[1] * a[0] > 0 else np.array([-d[1], d[0]])


def inside(w, x, y, z):
    """Whether points lie in wall w, with their metres along it, and across it from its front."""
    a, d, ln, out = frame_of(w['a'], w['b'])
    u = (x - a[0]) * d[0] + (z - a[1]) * d[1]
    v = -((x - a[0]) * out[0] + (z - a[1]) * out[1])
    rag = 0.10 * w.get('ragged', 1.0) * (vn(u * 9, y * 0, 1.6, w['seed']) - 0.5)
    starts, highs = [t[0] for t in w['top']], np.array([t[1] for t in w['top']])
    top = highs[np.clip(np.searchsorted(starts, u, side='right') - 1, 0, len(highs) - 1)] + rag
    on = (u >= 0) & (u <= ln) & (v >= 0) & (v <= w['thick']) & (y <= top) & (y >= 0)
    for u0, u1, y0, y1 in w['holes']:
        e = 0.16 * w.get('ragged', 1.0) * (vn(y * 5, 0 * y, 1.3, w['seed'] + 4) - 0.5)
        on &= ~((u > u0 + e) & (u < u1 + e * 0.7) & (y > y0) & (y < y1))
    return on, u, v, top


def house(x, y, z):
    a, d, ln, out = frame_of(HOUSE['a'], HOUSE['b'])
    u = (x - a[0]) * d[0] + (z - a[1]) * d[1]
    v = -((x - a[0]) * out[0] + (z - a[1]) * out[1])
    walls = (u >= 0) & (u <= ln) & (v >= 0) & (v <= HOUSE['deep']) & (y >= 0) & (y <= HOUSE['high'])
    r = y - HOUSE['high'] + 0.12 * (HOUSE['deep'] - v) / HOUSE['deep']      # it falls a little toward us
    roof = (u >= -0.22) & (u <= ln + 0.22) & (v >= -0.4) & (v <= HOUSE['deep'] + 0.2) & (r >= 0) & (r <= 0.2)
    return walls, roof, u, v


def stones(x, y, z):
    on = np.zeros(np.shape(x), bool)
    for i, (cx, cz, r) in enumerate(RUBBLE):
        on |= ((x - cx) / (1.5 * r)) ** 2 + ((z - cz) / r) ** 2 + (y / (0.95 * r)) ** 2 < 1
    return on


def solid(art, x, y, z):
    """0 for air, 1.. for a wall, then the house's walls, its roof and the fallen stones."""
    kind = np.zeros(np.shape(x), int)
    for i, w in enumerate(ruins(art)):
        kind[inside(w, x, y, z)[0]] = i + 1
    walls, roof, _, _ = house(x, y, z)
    n = len(WALLS)
    kind[walls], kind[roof] = n + 1, n + 2
    kind[stones(x, y, z) & (kind == 0)] = n + 3
    return kind


def lamp_at():
    a, d, ln, out = frame_of(HOUSE['a'], HOUSE['b'])
    u0, u1, y0, y1 = HOUSE['window']
    p = a + d * (u0 + u1) / 2 + out * 0.55
    return np.array([p[0], (y0 + y1) / 2 + 0.2, p[1]]), np.array([out[0], 0, out[1]])


_LOOK = {}


def look(art):
    """One ray per pixel: what it meets (solid's kinds, 0 for the open ground, -1 for the sky), where, and how near."""
    if art in _LOOK:
        return _LOOK[art]
    V = VIEW[art]
    dx, dy = (XX + 0.5 - V['mid']) / V['f'], (V['row'] - YY - 0.5) / V['f']
    kind, depth = np.full((N, N), -1), np.full((N, N), 99.0)
    zs = np.arange(3.0, 21.0, 0.02)
    live = np.ones((N, N), bool)
    for z in zs:
        x, y = dx * z, V['eye'] + dy * z
        down = live & (y <= 0)
        kind[down], depth[down] = 0, z
        live &= ~down
        k = solid(art, x, y, z * np.ones((N, N)))
        hit = live & (k > 0)
        kind[hit], depth[hit] = k[hit], z
        live &= ~hit
    far = live & (dy < -0.002)
    kind[far], depth[far] = 0, -V['eye'] / dy[far]
    P = np.stack([dx * depth, np.maximum(0, V['eye'] + dy * depth), depth], -1)
    _LOOK[art] = kind, depth, P
    return _LOOK[art]


def lamp_light(art, P, normal):
    """How much lamplight falls on each point, 0..1, with the walls' own shadows."""
    L, out = lamp_at()
    to = L - P
    d = np.sqrt((to ** 2).sum(-1))
    facing = np.clip((to * normal).sum(-1) / d, 0, 1)
    ahead = np.clip(-(to * out).sum(-1) / d + 0.22, 0, 1) ** 0.8
    amount = facing ** 0.6 * ahead / (1 + (d / 3.9) ** 2)
    dark = np.zeros(d.shape, bool)
    start = P + normal * 0.09
    for t in np.linspace(0.02, 0.97, 70):
        q = start + (L - start) * t
        dark |= solid(art, q[..., 0], q[..., 1], q[..., 2]) > 0
    return np.where(dark, 0, amount)


def masonry(u, y, seed, wide, high):
    """Rubble courses: a tone for each stone, in courses that wander, each cut at its own places."""
    yy = y + 0.10 * (vn(u, 0 * u, 1.3, seed + 1) - 0.5)
    course = np.floor(yy / high)
    off = _hash(course, 3 * course, seed) * wide
    stone = np.floor((u + off) / (wide * (0.75 + 0.6 * _hash(course, course, seed + 5))))
    return _hash(stone, course, seed + 2)


def paint_place(art):
    """Every pixel's ramp, its step by evening light, and how much lamplight it takes."""
    kind, depth, P = look(art)
    n = len(WALLS)
    base = np.zeros((N, N))
    name = np.full((N, N), '', dtype=object)
    normal = np.zeros((N, N, 3))
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    # open gravel: paler near us, with broad drifts
    g = kind == 0
    name[g], normal[g] = GRAVEL, (0, 1, 0)
    near = np.clip((15 - z) / 10, 0, 1)
    pebbles = np.select([_hash(XX // 2, YY, 41) > 0.93, _hash((XX + 1) // 2, YY, 43) > 0.93], [0.9, -0.9], 0.0)
    drifts = (0.4 + 1.5 * near) * (vn(x * 1.1, z * 0.55, 0.9, 31) - 0.5)
    base[g] = (2.3 + 0.7 * near + drifts + pebbles * ease(near * 1.6 - 0.6))[g]
    for i, w in enumerate(ruins(art)):
        a, d, ln, out = frame_of(w['a'], w['b'])
        on = kind == i + 1
        _, u, v, top = inside(w, x, y, z)
        flat = on & (y > top - 0.07)
        side = on & ~flat & (v > 0.05)
        name[on] = ADOBE
        normal[on] = (out[0], 0, out[1])
        normal[flat] = (0, 1, 0)
        normal[side] = (d[0], 0, d[1])
        plaster = ease((vn(u * 1.3, y * 1.3, 1.2, w['seed'] + 9) - 0.62) / 0.06) * (w['a'][1] > 5)
        tone = masonry(u, y, w['seed'], *w.get('stone', (0.36, 0.25)))
        rough = np.select([tone > 0.72, tone < 0.3], [0.9, -0.9], 0.0) * w['rough']
        if 'course' in w:
            plaster = 0 * u
            rough = np.where((np.mod(y, w['course']) < 0.15) & (u < w['holes'][0][1]), -0.5, 0.0)
        s = 2.9 + w['tone'] + 0.5 * np.clip(y / 3, 0, 1) + rough * (1 - plaster) + 0.5 * plaster
        s = np.where(side, 1.4, s)
        s = np.where(flat, 4.7 + 0.6 * w['tone'], s)
        base[on] = (s - 0.05 * np.clip(z - 8, 0, 8))[on]
    a, d, ln, out = frame_of(HOUSE['a'], HOUSE['b'])
    walls, roof, u, v = house(x, y, z)
    on = kind == n + 1
    side = on & (v > 0.05)
    name[on], normal[on], normal[side] = ADOBE, (out[0], 0, out[1]), (d[0], 0, d[1])
    base[on] = (3.5 + 1.5 * (vn(u * 2, y * 2.4, 1.0, 17) - 0.5))[on]
    base[side] -= 0.8
    on = kind == n + 2
    name[on], normal[on] = 'tx_limestone', (0, 0.25, 0)
    base[on] = np.where(v > -0.35, 3.2, 1.0)[on]
    on = kind == n + 3
    name[on], normal[on] = ADOBE, (0.2, 0.9, -0.4)
    base[on] = (3.0 + 1.6 * (y > 0.12) - 0.5)[on]
    lit = lamp_light(art, P, normal) * (kind >= 0)
    return dict(kind=kind, depth=depth, P=P, base=base, lit=lit, name=name, u=u, v=v)


# ---- the sky and the hills

PLAN = {
    True: dict(sky=[(0, 0.3), (10, 1.3), (19, 2.6), (24, 3.8), (28, 5.2), (31, 6.4), (34, 7.0)],
               far=[(0, 31), (8, 32), (16, 31.6), (24, 32.4), (34, 32), (40, 30), (45, 30), (52, 28.6),
                    (58, 27), (64, 28.4)],
               near=[(0, 33.6), (12, 34), (22, 33.4), (30, 34), (40, 33), (50, 33), (64, 32)],
               stars=[(8, 5, 9.5, 0), (21, 10, 8, 1), (33, 4, 9.8, 0), (45, 11, 7.5, 2), (57, 6, 9.2, 0),
                      (52, 15, 6.5, 3),
                      (27, 15, 6.5, 4), (39, 8, 6, 0), (61, 13, 7, 5), (14, 2, 6.2, 6)]),
    False: dict(sky=[(0, 0.3), (12, 1.4), (24, 2.9), (30, 4.0), (35, 5.2), (38, 6.4), (42, 7.0)],
                far=[(0, 39), (8, 40), (16, 39.6), (24, 40.4), (34, 40), (40, 38), (45, 38), (52, 37),
                     (58, 35.6), (64, 37)],
                near=[(0, 41.6), (12, 42), (22, 41.4), (30, 42), (40, 41), (50, 41), (64, 40)],
                stars=[(7, 4, 9.5, 0), (4, 14, 7.5, 1), (57, 5, 9.2, 0), (61, 12, 7.5, 2), (58, 21, 6.5, 3),
                       (31, 2, 7.5, 0),
                       (10, 22, 6.5, 0)]),
}


def curve(pts, x):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return np.interp(x, xs, ys)


def heavens(art):
    P = PLAN[art]
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im = colours(SKY, whole(s, 4))
    for line, name, top, foot, deep, rag, seed in ((P['far'], 'tx_haze', 2.2, 3.4, 5, 1.6, 4),
                                                   (P['near'], 'tx_haze', 0.8, 1.6, 4, 0.8, 9)):
        edge = np.round(curve(line, XX) - rag * (vn(XX, 0 * XX, 2.3, seed) - 0.5))
        on = YY >= edge
        step = top + (foot - top) * np.clip((YY - edge) / deep, 0, 1) + 0.8 * (vn(XX + YY, 2 * YY, 4, seed) - 0.5)
        im[on] = colours(name, whole(step))[on]
    return im


# when each group of stars is out: 0 always, the others fade in and out once a loop, at unlike times
STAR_TIME = {1: (3, 9, 18, 25), 2: (8, 15, 24, 31), 3: (12, 18, 22, 29), 4: (2, 8, 14, 21), 5: (10, 16, 25, 31),
             6: (5, 12, 20, 27)}


def stars(im, art, p):
    for x, y, s, when in PLAN[art]['stars']:
        here = float(np.interp(y, *zip(*PLAN[art]['sky'])))
        out = 1.0
        if when:
            a, b, c, d = STAR_TIME[when]
            out = float(ease((p - a) / (b - a)) * (1 - ease((p - c) / (d - c))))
            out = 0.15 + 0.85 * out
        if look(art)[0][y, x] < 0:
            im[y, x] = colours(SKY, np.array(here)) * (1 - out) + arr('#FFF4E2' if s > 7 else '#C9C6F4') * out


# ---- plants, hand-drawn

CREOSOTE = {'a': ['..d...d.', 'c..c.d.c', '.cb.cb.d', '.abcb.b.', '..abab..', '...aa...'],
            'b': ['.d..c.', 'c.cb.d', '.abac.', '..ab..'],
            'c': ['c.d', '.bc', '.a.']}
LEAF = {'a': 0.8, 'b': 2.2, 'c': 3.6, 'd': 5.0}
PLANTS = {True: [('a', 42, 62), ('b', 22, 58), ('b', 59, 59)],
          False: [('b', 44, 63), ('b', 22, 62)]}
# ocotillo: long thin wands from one root, placed by hand as (rows up, columns across). Each is one pixel to a row and
# clear of its neighbours from the fourth row up, so that the wall and the sky show between them.
WANDS = [[(0, 0), (4, -4), (8, -6), (13, -8)], [(0, 0), (4, -2), (9, -3.4), (15, -4), (20, -6)],
         [(0, 0), (8, -1), (17, -1), (24, -2)], [(0, 0), (4, 2), (14, 2), (21, 1.6)],
         [(0, 0), (4, 4), (8, 4.6), (16, 5), (23, 7)], [(0, 0), (3, 4), (4, 6), (10, 7)]]
OCOTILLO = {True: (56, 47), False: (56, 54)}


def ocotillo(im, art):
    x0, y0 = OCOTILLO[art]
    for i, wand in enumerate(WANDS):
        high = wand[-1][0]
        for up in range(high + 1):
            x = x0 + int(math.floor(np.interp(up, *zip(*wand)) + 0.5))
            if x < N:
                leaf = (up + 3 * i) % 6 == 3 and up > 5
                im[y0 - up, x] = arr(ramp('tx_canyon', 5.4) if up >= high - 1 and i != 3
                                     else ramp('tx_oak', 6.4 if leaf else 5.0))


def plants(im, art, near=None):
    """The plants beyond the fox's path (near False), this side of it (True), or all of them."""
    if not near:
        ocotillo(im, art)
    for kind, x, foot in PLANTS[art]:
        if near is not None and near != (foot > FEET[art]):
            continue
        rows = CREOSOTE[kind]
        warm = 5 * float(still(art)[1]['lit'][min(63, foot), min(63, x + 2)])
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                px, py = x + i, foot - len(rows) + 1 + j
                if ch in LEAF and 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(ramp('tx_oak', LEAF[ch] + (warm if ch in 'cd' else 0)))


# ---- the fox

# four flat tones: slate back, rufous flank and legs, white cheek and chest, and dark for the nose and the line along the
# tail. 'm' is the slate's lit edge, toward the lamp.
FOX = {'s': '#45426A', 'r': '#96422E', 'w': '#FFF0DC', 'k': '#15112C', 'm': '#8C84AA'}
POSES = {
    'a': ['.s.s........',
          '.sss........',
          'kwssmmmm....',
          '.wwssssskkk.',
          '..wrrrrrsskk',
          '..rr..rrssss',
          '.r..r..r....'],
    'b': ['.s.s........',
          '.sss........',
          'kwssmmmm....',
          '.wwssssskkk.',
          '..wrrrrrsskk',
          '...rr.rrssss',
          '...r...r....'],
    'stop': ['.s.s........',
             '.sss........',
             'kwss........',
             '.wwsmmmm....',
             '..wssssskk..',
             '..wrrrrrsskk',
             '...rr.rrssss',
             '...r...r.ss.'],
}
FEET = {True: 52, False: 58}          # the row its feet walk on
STOP = {True: 26, False: 26}          # the column of its nose while it stands
STRIDE = 4


def fox_at(p, art):
    """The fox's pose and the column of its nose in pose p, or None when it is out of the picture."""
    if p >= 28 or p <= 3:
        return 'stop', STOP[art]
    if p <= 14:
        return 'ab'[p % 2], STOP[art] - STRIDE * (p - 3)
    if p >= 18:
        return 'ab'[p % 2], STOP[art] + STRIDE * (28 - p)
    return None


FOX_Z = 5.6


def shaded(art):
    """Where a plant stands, so that the fox's shade is not laid over leaves."""
    probe = np.zeros((N, N, 3))
    plants(probe, art)
    return probe.any(-1)


def fox(im, art, p):
    at = fox_at(p, art)
    if at is None:
        return
    rows, x0, foot = POSES[at[0]], at[1], FEET[art]
    place = still(art)[1]
    for x in range(max(0, x0 + 3), min(N, x0 + 10)):              # its shade, toward us
        y = foot + 1
        if place['kind'][y, x] == 0 and not shaded(art)[y, x]:
            im[y, x] = colours(GRAVEL, np.array(max(0.0, round(place['base'][y, x] + LAMP * place['lit'][y, x]) - 1.0)))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch not in FOX or not (0 <= x < N and 0 <= y < N):
                continue
            if place['kind'][y, x] > 0 and place['depth'][y, x] < FOX_Z:
                continue
            im[y, x] = arr(FOX[ch])


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = heavens(art), paint_place(art)
    return _STILL[art]


def window(im, art, place, glow):
    """The lit window: cream in the middle, amber at its edges, a wooden frame; and the dark plank door."""
    kind, u, v = place['kind'], place['u'], place['v']
    y = place['P'][..., 1]
    front = (kind == len(WALLS) + 1) & (v < 0.06)
    u0, u1, y0, y1 = HOUSE['window']
    pane = front & (u > u0) & (u < u1) & (y > y0) & (y < y1)
    frame = front & (u > u0 - .16) & (u < u1 + .16) & (y > y0 - .16) & (y < y1 + .18) & ~pane
    im[frame] = arr(ramp('tx_wood', 2.0))
    s = 9.4 - 2.6 * np.hypot((u - (u0 + u1) / 2) / (u1 - u0), (y - y0 - 0.3) / (y1 - y0)) * 1.6
    im[pane] = colours('tx_lamp', whole(s + 0.5 * glow))[pane]
    a, b, c, d = HOUSE['door']
    door = front & (u > a) & (u < b) & (y < d)
    im[door] = colours('tx_wood', np.where(u > b - 0.16, 1.4, 2.4))[door]


def swell(p):
    return 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)


LAMP = 12.0                           # ramp steps the lamp adds at full strength


def frame_at(p, art):
    sky, place = still(art)
    im = sky.copy()
    stars(im, art, p)
    glow = swell(p)
    step = place['base'] + LAMP * (1 + 0.10 * glow) * place['lit']
    for nm in (GRAVEL, ADOBE, 'tx_limestone'):
        on = place['name'] == nm
        fine = np.where((place['kind'] == 1) & (not art), whole(step, 2), whole(step))     # faint courses on the face
        im[on] = colours(nm, np.clip(fine, 0, 9.4))[on]
    window(im, art, place, glow)
    plants(im, art, False)
    fox(im, art, p)
    plants(im, art, True)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'ruins')


if __name__ == '__main__':
    skies = {'blue hour': [(y, ramp(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in heavens(False)[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
