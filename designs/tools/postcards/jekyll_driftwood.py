"""jekyll-driftwood: Driftwood Beach, in the Georgia series.

The picture. Sunrise on the north end of Jekyll Island, where the sea has taken the edge of the forest and the old
oaks lie where they fell. One great trunk lies across the flat sand on a slant, bleached silver and smooth: its root
plate stands up at the left, broken roots and all, and at the other end the bare limbs curve up and fork against the
sky. The side toward the sun is peach and cream, the other violet, and its foot is dark and wet. Two smaller trees lie
far off in the shallows. The sun itself stays behind the wood: only its glow shows, low and to the right, and the wet
sand holds it.

Something alive. A sanderling, small, pale and round, with a black bill and quick black legs.

The story, once a loop (48 frames at 200 ms). Frame 0: the beach is still, the bird stands on the damp sand. The tide
slides in from the right as one thin bright sheet with a foam lip, round the limbs and the foot of the trunk. The
bird runs ahead of it to the left, waits, and when the water drains runs back down after it and pecks. Then the beach
is still again.

The motion. The bird moves on the even frames and the water on the odd ones, so every pixel holds at least two frames
between changes, and the bird is whole in each.

The face. The same tree, drawn again lower and longer under a higher sky, with one limb climbing the right edge; the
clock and the date sit on open sky, and nothing at x 10-54 above row 28 changes.

The ramps (ga_*), the text pair and the small helpers are the series' own, from savannah_azaleas.py; ga_jekyll_* are
this picture's.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jekyll-driftwood'
FRAMES, SPEED = 48, 200
META = {"title": "Driftwood Beach", "category": "nature",
        "description": "Bleached fallen oaks lie on Jekyll Island's beach at sunrise while the tide slides between the "
                       "branches and a sanderling runs ahead of it. #georgia #beach #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')

# Shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the series' sea and foam
    'ga_marsh': pk.make_ramp(['#0A2A42', '#125064', '#2A7E86', '#62AEA8', '#B0D8C4', '#FAECD0']),
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    # this morning's sky: lilac, rose, peach, pale gold
    'ga_jekyll_sky': pk.make_ramp(['#6C68AC', '#9088C6', '#B4A2D4', '#DCB4CC', '#F8BEB0', '#FFD2A2', '#FFEBC2']),
    # bleached oak: wet plum, violet shade, silver, peach, cream
    'ga_jekyll_wood': pk.make_ramp(['#221A3C', '#463A64', '#746A92', '#A89CB0', '#E4C4B4', '#FFE8CA']),
    # damp sand: violet-brown to a rosy shine
    'ga_jekyll_sand': pk.make_ramp(['#4C3C62', '#6C5072', '#90687C', '#B48486', '#D8A294', '#F6C4A4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def spline(pts, n=24):
    """A smooth line through (x, y, width) points (Catmull-Rom), as n rows a span."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        horizon=33, glow=(44, 31, 27),
        sky=[(0, 1.3), (8, 2.6), (16, 4.2), (24, 5.9), (33, 7.6)],
        # the great oak's limbs, back to front: (x, y, width) along each
        limbs=[
            # the leader: up out of the trunk's end, an elbow, then a long reach to the upper right
            [(33, 46, 6), (41, 42.6, 5.6), (47.6, 36.4, 4.7), (49, 28, 3.9), (55, 19.6, 3),
             (54.4, 11.6, 2.2), (60, 3, 1.5)],
            [(49, 30, 3), (43.6, 24, 2.3), (44.6, 17.6, 1.8), (41, 13, 1.4)],
            [(54, 20.6, 2.4), (59.4, 21.4, 1.9), (63.6, 17, 1.4)],
            # the second limb, lower on the trunk: leans back over it, then bends up, its boughs leaving by turns
            [(25, 43, 5.4), (27, 34.6, 4.4), (21.6, 26, 3.4), (24.4, 16.6, 2.5), (19, 7, 1.5)],
            [(24, 31, 2.6), (17, 26.4, 2), (14.6, 19.6, 1.4)],
            [(23.4, 21, 2.3), (29.4, 18, 1.8), (31, 12, 1.4)],
        ],
        trunk=[(10, 37, 13), (18, 40.6, 10.8), (27, 44.4, 9), (36, 48, 7.4), (42, 50.4, 5.8)],
        # where it thins out and lies along the sand
        prop=[(40, 49.6, 6), (47.6, 52.2, 4.4), (54.4, 50, 3), (60, 50.8, 2), (63, 49.6, 1.4)],
        plate=(7.6, 38.6, 6.4, 11),
        # its torn roots, from the middle out past the rim: direction in degrees (-90 up), length, width, bend
        roots=[(-152, 14, 3.2, 2), (-130, 12.4, 3, -1.4), (-105, 16.6, 3.4, -1.6), (-84, 13, 3, 1.8),
               (-54, 10.4, 2.6, 1.6), (-34, 8.6, 2.2, -1), (-172, 12, 3.4, -2),
               (160, 12, 3.4, 2), (122, 13, 3.6, -2), (86, 12, 3.8, 2)],
        base=[(-2, 48), (5, 48.6), (11, 49.4), (20, 51), (30, 51.4), (38, 54), (48, 54.6), (56, 52.4), (63, 52)],
        pools=[(20, 55.2, 13, 1.5), (58, 55.6, 7, 1.0)],
        far=[(34, 40), (58, 39)],
        shore=(40.4, 43.4), reach=13),
}
PLAN[False] = dict(
    horizon=41, glow=(43, 39, 25),
    sky=[(0, 1.5), (10, 2.5), (20, 4.0), (30, 5.9), (41, 7.6)],
    limbs=[
        [(32, 50.6, 5), (40, 48, 4.8), (46.6, 43, 4.1), (49.6, 37, 3.5), (56.4, 32, 2.9), (59.4, 24, 2.3), (58, 16, 1.8),
         (61.6, 8, 1.4)],
        [(49, 40, 2.6), (44, 35.6, 2), (43.6, 30.6, 1.4)],
        [(59, 26.4, 2), (64, 22, 1.4)],
        [(23, 46, 4.8), (25, 40.6, 3.8), (19.8, 35.8, 2.8), (21, 31.6, 2), (18, 28.6, 1.4)],
        [(24.4, 41, 2.5), (29, 38.6, 1.9), (30.6, 34.6, 1.4)],
    ],
    trunk=[(10, 41.8, 10.8), (18, 45, 9.2), (27, 48.6, 7.6), (36, 52, 6), (42, 53.4, 4.6)],
    prop=[(40, 52.8, 4.6), (47.6, 53.6, 3.3), (54, 51.8, 2.4), (60, 52.4, 1.8), (63, 51.4, 1.3)],
    plate=(7.4, 43.4, 5.8, 9.2),
    roots=[(-152, 12, 2.9, 1.8), (-131, 14, 2.9, -1.6), (-109, 13, 3, 1.8), (-82, 12, 2.6, -1.4), (-58, 13, 2.8, 1.8),
           (-38, 9, 2.2, -1), (-172, 10, 3, -1.6),
           (160, 10, 3, 1.6), (122, 10.6, 3.2, -1.6), (86, 10, 3.3, 1.6)],
    base=[(-2, 51), (5, 51.6), (11, 52.4), (20, 54), (30, 54.6), (38, 55.4), (48, 55.2), (54, 53.8), (63, 53.4)],
    pools=[(22, 57.4, 11, 1.0), (57, 57.4, 6, 0.9)],
    far=[(38, 47), (57, 46)],
    shore=(46.6, 49), reach=8.4)


def sky_stops(art):
    return [(y, ramp('ga_jekyll_sky', s)) for y, s in PLAN[art]['sky']] + [(63, ramp('ga_jekyll_sky', 8.4))]


def sky_tone(P):
    """The sky's step at each pixel: lilac high up, peach low, and the hidden sun's soft glow."""
    s = curve(P['sky'], YY)
    gx, gy, gr = P['glow']
    d = np.hypot(XX - gx, (YY - gy) * 1.5) / gr
    return whole(s + 2.3 * np.clip(1 - d, 0, 1) ** 1.3, 2)


# ---- the wood

SUN = (0.72, -0.69)                   # toward the light: up and to the right


def limb(tone, pts, seed=0, bite=0.0):
    """One length of bleached wood into `tone` (NaN where there is none): a tapering tube, cream on its sunward side,
    silver along its middle and violet on the other, with a few long grain lines."""
    q = spline(pts)
    d = np.gradient(q[:, :2], axis=0)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))])
    best, side, along, wide = np.full((N, N), 9.0), np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for (x, y, w), (dx, dy), r in zip(q, d, run):
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        if nx * SUN[0] + ny * SUN[1] < 0:
            nx, ny = -nx, -ny
        half = max(0.7, w / 2 * (1 + (0.2 * float(vn(r, seed, 5, 5)) - 0.08) * (w > 3)))
        ux, uy = XX - x, YY - y
        far = np.hypot(ux, uy) / half
        on = far < best
        best = np.where(on, far, best)
        side = np.where(on, (ux * nx + uy * ny) / half, side)
        along, wide = np.where(on, r, along), np.where(on, half, wide)
    mask = best < 1.0
    s = np.select([side > 0.45, side > 0.0, side > -0.5], [8.6, 6.6, 4.4], 2.6)
    s = np.where(wide < 1.1, np.where(side > 0.1, 6.2, 2.8), s)
    grain = (wide > 2.2) & (vn(along * 0.22, side * wide * 1.1, 1.0, seed + 3) > 0.64)
    s = np.where(grain, s - 1.5, s)
    tone[mask] = s[mask]


def root_plate(t, P):
    """The root plate stood on edge at the trunk's thick end: one ragged upright mass, dark where the sand has washed out
    of it, webbed with torn roots that bend and break off past its rim, its foot sunk in the sand."""
    cx, cy, rx, ry = P['plate']
    u, v = (XX - cx) / rx, (YY - cy) / ry
    ang, d = np.arctan2(v, u), np.hypot(u, v)
    on = d < 0.86 + 0.26 * vn(ang * 3.4 + 12, 0 * ang, 1.0, 51)
    t[on] = np.where(vn(XX, YY, 2.2, 52) > 0.55, 2.8, 1.7)[on]
    for i, (deg, far, w, bend) in enumerate(P['roots']):
        a = math.radians(deg)
        c, n = math.cos(a), math.sin(a)

        def at(f, off):
            return cx + f * far * c - off * n, cy + f * far * n + off * c
        layer = np.full((N, N), np.nan)
        limb(layer, [(*at(0.22, 0), w * 0.7), (*at(0.55, bend * 0.6), w), (*at(0.8, bend * 0.3), w * 0.72),
                     (*at(1, bend), 1.5)], 40 + i)
        near = ~np.isnan(layer)
        t[near] = (layer - 0.8 * (d < 0.8))[near]          # in the plate's own shade until it passes the rim


def oak(P):
    """The great fallen oak as steps of its ramp, NaN where the sky or the sand shows."""
    t = np.full((N, N), np.nan)
    for i, pts in enumerate(P['limbs']):
        limb(t, pts, 20 + i)
    limb(t, P['trunk'], 3)
    root_plate(t, P)
    limb(t, P['prop'], 9)
    base = curve(P['base'], XX)
    t = np.where(YY > base, np.nan, t)
    wet = np.clip((YY - base + 3.4) / 3.0, 0, 1)                   # the foot is dark and wet
    return t - wet * 2.6 * (t > 2)


# One far tree, lying in the shallows on its roots, its few limbs leaning up and away; the other is the same mirrored.
FAR = ['........S....', '...S....S....', '....S..SS..S.', '....SSSS..S..', 'D.....SSSSS..', 'DD...SSD.....',
       '.DDSSSD......', '.DSSSDD......', 'DDDDD........', '.D...........']


def far_oaks(im, P):
    """Two more trees far off in the shallows, small and hazed by the morning."""
    for n, (x, foot) in enumerate(P['far']):
        for j, row in enumerate(FAR):
            for i, ch in enumerate(row[::-1] if n else row):
                xx, yy = x + i - 6, foot - len(FAR) + 1 + j
                if ch != '.' and 0 <= xx < N:
                    im[yy, xx] = arr(ramp('ga_jekyll_wood', 5.2 if ch == 'S' else 2.6))


# ---- sea, sand and tide

def edge(P, r, wob=0.0):
    """The water's edge in each column when the tide stands at r (0 out, 1 in): it comes from the right."""
    a, b = P['shore']
    u = XX / 63
    lobes = (0.5 + 0.9 * r) * np.sin(XX / 5.3 + 1.0 + wob) + 0.5 * r * np.sin(XX / 2.9 + 2.2)
    return np.round(a + (b - a) * u + r * P['reach'] * (0.72 + 0.36 * u) + lobes)


def sand(im, P):
    """The wet flat: it mirrors the peach sky far off, and goes to damp violet-brown near us, in long level patches."""
    H = P['horizon']
    v = np.clip((YY - H) / (63 - H), 0, 1)
    s = 8.8 - 7.0 * v ** 0.75 + 2.3 * (vn(XX * 0.32, YY * 1.25, 2.4, 31) - 0.5)
    gx = P['glow'][0]
    s += 1.8 * np.clip(1 - np.abs(XX - gx) / (9 + 14 * v), 0, 1) * (1 - 0.6 * v)
    on = YY >= H
    im[on] = colours('ga_jekyll_sand', whole(np.clip(s, 1.0, 9), 1))[on]
    for x, y, half, deep in P['pools']:                           # shallow pools left round the trees hold the sky
        u = np.abs((XX - x) / half) ** 2 + np.abs((YY - y - 0.05 * (XX - x)) / (deep + 0.4)) ** 2
        pool = u < 0.6 + 0.8 * vn(XX, YY * 2, 3.4, int(x))
        tone = colours('ga_jekyll_sky', whole(4.6 + 1.4 * np.clip(1 - np.abs(XX - gx) / 20, 0, 1), 1))
        im[pool] = (im * 0.35 + tone * 0.65)[pool]


def sea(im, P, p):
    """A low strip of sea: blue-green, the glow lying on it, with broken foam lines that drift a little."""
    H, gx = P['horizon'], P['glow'][0]
    e = edge(P, 0)
    on = (YY >= H) & (YY < e)
    s = 3.4 + 0.5 * (YY - H) + 0.9 * (vn(XX * 0.4, YY * 2, 1.7, 61) - 0.5)
    im[on] = colours('ga_marsh', whole(s, 1))[on]
    shine = on & (np.abs(XX - gx + 1.5 * np.sin(YY * 2.1)) < 2 + 0.9 * (YY - H)) & ((YY - H) % 2 == 1)
    shine &= (vn(XX + 7 * YY, YY, 2.6, 66) > 0.46)
    im[shine] = colours('ga_jekyll_sky', np.full((N, N), 9.0))[shine]
    foam = on & (YY == np.round(H + 2 + 0.02 * XX))
    foam &= vn(XX + 1.2 * math.sin(2 * math.pi * p / 24), 0 * XX, 4.2, 64) > 0.56
    im[foam] = colours('ga_stone', np.full((N, N), 8.4))[foam]


def tide(p):
    """How far in the water stands at water pose p, and how bright its lip is."""
    if 3 <= p <= 10:
        return float(ease((p - 2) / 8.0)), 1.0
    if p == 11:
        return 1.0, 0.8
    if 11 < p <= 18:
        return 1 - float(ease((p - 11) / 8.0)), max(0.25, 0.8 - (p - 11) / 8)
    return 0.0, 1.0


def wash(im, P, p, mirror):
    """The thin bright sheet that slides in between the limbs, its lip of foam, and the tree's mirror in it."""
    r, foam = tide(p)
    e0, e = edge(P, 0), edge(P, r, 0.8 * r)
    sheet = (YY >= e0) & (YY < e)
    H = P['horizon']
    v = np.clip((YY - H) / (63 - H), 0, 1)
    s = 8.2 - 3.6 * v + 1.4 * (vn(XX * 0.3, YY * 1.4, 2, 91) - 0.5)
    col = colours('ga_jekyll_sky', whole(s, 1)) * np.array([0.93, 1.0, 1.02])
    im[sheet] = np.clip(col, 0, 255)[sheet]
    m = sheet & mirror
    im[m] = im[m] * 0.42 + arr('#5A4C7C') * 0.58
    lip = YY == e
    im[lip] += (arr(ramp('ga_stone', 9.4)) - im[lip]) * foam
    return sheet


# ---- the sanderling

BIRD = {
    'stand': ['.....gg...', '....gwkw..', '.ggggwwkkk', 'kgggwww...', '..wwwww...', '...k.k....', '...k.k....'],
    'runa': ['.....gg...', '....gwkw..', '.ggggwwkkk', 'kgggwww...', '..wwwww...', '..k...k...', '.k.....k..'],
    'runb': ['.....gg...', '....gwkw..', '.ggggwwkkk', 'kgggwww...', '..wwwww...', '....kk....', '....k.....'],
    'peck': ['..........', '.ggg......', 'kggggg....', '.ggwwwgg..', '..wwwgwwk.', '...k.k..k.', '...k.k...k'],
}
INK = {'g': '#B4A2AC', 'w': '#FFF6E8', 'k': '#1C1430'}
# (frame it takes up, x of its left side, pose, facing)
MOVES = [(0, 41, 'stand', 1), (2, 41, 'peck', 1), (6, 41, 'stand', -1), (8, 36, 'runa', -1), (10, 31, 'runb', -1),
         (12, 26, 'runa', -1), (14, 21, 'runb', -1), (16, 16, 'runa', -1), (18, 12, 'stand', -1), (24, 12, 'stand', 1),
         (28, 17, 'runa', 1), (30, 22, 'runb', 1), (32, 22, 'peck', 1), (34, 27, 'runa', 1), (36, 32, 'runb', 1),
         (38, 32, 'peck', 1), (40, 37, 'runa', 1), (42, 41, 'stand', 1)]
FOOT = 62


def sanderling(im, k):
    _, x, pose, way = [m for m in MOVES if m[0] <= k][-1]
    rows = BIRD[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row if way > 0 else row[::-1]):
            y = FOOT - len(rows) + 1 + j
            if ch != '.' and 0 <= x + i < N and 0 <= y < N:
                im[y, x + i] = arr(INK[ch])


# ---- one frame

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = colours('ga_jekyll_sky', sky_tone(P))
        sand(im, P)
        wood = oak(P)
        has = ~np.isnan(wood)
        base = np.round(curve(P['base'], XX))
        # the mirror: each column of the tree turned over at its own foot and shortened
        src = np.clip(np.round(base - (YY - base) / 0.42), 0, N - 1).astype(int)
        ripple = np.clip(XX + np.where(YY % 4 == 1, 1, 0), 0, N - 1).astype(int)
        mirror = (YY > base) & has[src, ripple] & (YY % 4 != 3)
        shade = (YY > base - 6) & (YY <= base + 1) & (XX < 40)         # the trunk's own shade on the sand under it
        shade &= YY > curve([(0, base[0, 0] - 5), (38, base[0, 38])], XX)
        im[shade] = im[shade] * 0.45 + arr('#3A2C56') * 0.55
        dark = mirror & (YY - base < 9)
        im[dark] = im[dark] * 0.55 + arr('#4A3C66') * 0.45
        _STILL[art] = im, wood, has, mirror
    return _STILL[art]


def frame_at(k, art):
    ground, wood, has, mirror = still(art)
    P, p = PLAN[art], (k + 1) // 2 % (FRAMES // 2)
    im = ground.copy()
    sea(im, P, p)
    wash(im, P, p, mirror)
    far_oaks(im, P)
    im[has] = colours('ga_jekyll_wood', np.clip(np.nan_to_num(wood), 0, 9.6))[has]
    sanderling(im, k)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'beach')


if __name__ == '__main__':
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
