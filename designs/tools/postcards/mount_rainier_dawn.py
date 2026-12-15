"""mount-rainier-dawn: Mount Rainier, in the Washington series.

The picture. First light on Mount Rainier, the ice-covered volcano that stands alone over the Cascades, seen from the
north-east. The top is a broad dome of three rounded summits, the middle one highest; the shoulders run off both sides
of the panel, with the small sharp tooth of Little Tahoma Peak on the left one. Dark ribs of rock part the glaciers. The
sun is low on the left: ice that faces it is rose, peach and cream, ice that faces away is blue-violet. Below the
mountain the valleys are full of fog in level silver-lilac layers, between a hazy far rank of firs, a blue-green middle
one and dark evergreens near us.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The pink light begins on the upper half of the mountain, slides down
to its foot and eases back. A raven comes out from behind the firs on the left, crosses in front of the fog and leaves
on the right, with quiet before and after. The fog drifts once round the panel. Frame 0: the summit lit, the foot still
in blue shade.

The face. The same view from further back: the whole mountain stands below the date, under an open dawn sky, and nothing
at x 10-54 above row 28 changes. The art version comes closer, so that the mountain fills the sky.

Text: the series' dark pair on the dawn sky; every step of wa_rainier_sky is light enough for it. The small helpers
(colours, whole, vn, ease, beat) and wa_fir are the opener's (skagit_tulips.py). This design's own:
- volcano: the mountain as how far each pixel faces the sun, from hand-placed ribs and folds, and where rock shows;
- dawn: how far the light has come down, so that one ramp carries the ice from blue shade through rose to cream;
- fog: a level layer with long streaks; rank: a rank of firs; near: the dark firs, with no scraps of fog in them;
- RAVEN: three hand-drawn poses, both wings in each.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-rainier-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Mount Rainier", "category": "nature",
        "description": "Pink dawn light slides down the glaciers of Mount Rainier above a forest of firs and valley fog, as "
                       "a raven crosses. #washington #mountrainier #pixelart"}
# the series' pair, from the opener (skagit_tulips.py): dark on a pale sky, at relative luminance 0.275 or more
TEXT = ('#0A2440', '#520832')
TEXT_MIN_LUMA = 0.275

pk.register_ramps({
    # fir, cedar, hemlock: the opener's evergreen, blue-black to a wet mossy green
    'wa_fir': pk.make_ramp(['#0A1E34', '#0F3442', '#174E4C', '#2C7052', '#5E9A58', '#B4CC74']),
    # the dawn sky, safe behind the text at every step: periwinkle (0-3), lilac (4-5), rose (6-8), peach (9-10)
    'wa_rainier_sky': pk.make_ramp(['#84A2DA', '#98ABE0', '#B2B4E4', '#CFBCE2', '#ECC5D8', '#FFD4CC', '#FFE6CE']),
    # glacier at dawn: blue-violet shade (0-3), lilac (4), rose (5-7), peach to cream (8-10)
    'wa_rainier_snow': pk.make_ramp(['#4A5098', '#656CB4', '#8A8ECE', '#BC9CD0', '#F19AB4', '#FFBDB8', '#FFEBDD']),
    # the dark ribs between the glaciers: indigo (0-3), plum (4-6), warm rose-brown in the sun (8-10)
    'wa_rainier_rock': pk.make_ramp(['#26295A', '#383669', '#544476', '#83527A', '#B8697A', '#E29280']),
    # valley fog: blue-violet hollows (0-3), silver-lilac (4-7), warm silver (8-10)
    'wa_rainier_fog': pk.make_ramp(['#5A669C', '#7F8ABA', '#A5AAD2', '#C8C6E2', '#E4DAE8', '#FAEAE4']),
    # firs in the haze, the farthest rank (pale blue) and the middle one (blue-green)
    'wa_rainier_haze': pk.make_ramp(['#3A4C80', '#4C6292', '#6A80AA', '#8E9FC2']),
    'wa_rainier_mid': pk.make_ramp(['#123048', '#1C4458', '#2F6070', '#52848A', '#88AEB0']),
})


# ---- the series' small helpers, as in the opener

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


def line(pts, x):
    """Straight runs through (x, row) points."""
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the picture's plan, for the art version and the face

PLAN = {
    # ribs: the dark cleavers that part the glaciers: (points (x, row) downhill, width of rock at its widest, rows where
    # ice breaks over it)
    True: dict(
        sky=[(0, 0.6), (8, 2.0), (16, 3.8), (24, 6.0), (32, 8.6)],
        top=[(-1, 29), (3, 27.4), (5, 25), (6, 24.2), (7, 25), (9, 26), (12, 24.2), (16, 20.4), (20, 16.4), (23, 13.8), (26, 12.8), (28, 11.8),
             (30, 10), (32, 9), (36, 9), (38, 10), (40, 11.4), (42, 11.6), (44, 11), (46, 11.2), (48, 12.6), (51, 15.6), (54, 18),
             (58, 20.4), (64, 23)],
        ribs=[([(6, 24), (4, 29), (-3, 37)], 2.4, ()), ([(11, 29), (9, 33), (4, 40)], 1.6, ()),
              ([(22, 15), (18, 20), (11, 26)], 2.2, ()), ([(25, 20), (21, 26), (15, 32), (12, 42)], 2.6, (28, 35)),
              ([(31, 24), (29, 29), (24, 35), (22, 42)], 2.8, (33,)), ([(39, 14), (40, 19), (38, 25)], 2.0, ()),
              ([(37, 29), (38, 33), (36, 42)], 2.4, ()), ([(46, 13), (48, 19), (47, 25), (50, 31), (49, 42)], 3.0, ()),
              ([(54, 19), (57, 25), (61, 31), (65, 36)], 2.6, (28,)), ([(60, 22), (64, 26)], 2.0, ())],
        folds=[(30, 14, 25, 21, 1.6, -0.3), (36, 12, 35, 20, 1.8, -0.28), (33, 12, 30, 21, 1.6, 0.3), (24, 15, 19, 22, 1.4, 0.2)],
        mid=35, half=30, foot=42, lit=(25, 43), hill=[(0, 36.5), (10, 38.5), (24, 40), (38, 39), (48, 37), (56, 36), (64, 37)],
        fogs=[(42, 3.0), (53.5, 4.0)], far=39, middle=50.5, near=60, wisp=(35, 1.4), sides=[(-1, 30, 5), (5, 40, 4.5), (63, 25, 6), (57, 41, 4.5)],
        raven=[(-9, 43), (12, 46), (34, 46), (52, 44), (74, 37)]),
    False: dict(
        sky=[(0, 0.8), (10, 1.6), (20, 3.0), (30, 5.2), (40, 8.4)],
        top=[(-1, 41.4), (3, 40.4), (6, 38), (7, 37.6), (8, 38.4), (10, 39.4), (13, 37.8), (17, 34.4), (20, 32), (23, 30.4), (26, 30), (28, 29),
             (30, 28), (32, 27.2), (36, 27.2), (38, 28), (40, 29.2), (42, 29.4), (44, 29), (46, 29.2), (48, 30.4), (51, 32.6), (54, 34.4),
             (58, 36), (64, 38)],
        ribs=[([(7, 38), (5, 41), (0, 46)], 1.8, ()), ([(11, 41), (9, 44), (5, 49)], 1.2, ()),
              ([(22, 31), (18, 35), (12, 39)], 1.8, ()), ([(25, 35), (21, 40), (16, 44), (14, 50)], 2.0, (41,)),
              ([(31, 38), (29, 42), (25, 47)], 2.0, ()), ([(40, 31), (41, 34), (39, 38)], 1.6, ()),
              ([(38, 41), (38, 45), (37, 50)], 1.8, ()), ([(46, 31), (48, 36), (48, 41), (50, 48)], 2.2, ()),
              ([(54, 35), (57, 40), (62, 46)], 2.0, (42,))],
        folds=[(30, 30, 26, 35, 1.2, -0.3), (36, 30, 35, 35, 1.4, -0.28), (33, 30, 30, 36, 1.2, 0.3)],
        mid=35, half=30, foot=50, lit=(38.5, 51), hill=[(0, 44.5), (10, 46), (24, 47.5), (38, 47), (48, 45.5), (64, 45)],
        fogs=[(49, 2.6), (58.5, 3.0)], far=47, middle=56, near=63.5, wisp=(43, 1.1), sides=[(-1, 38, 4.2), (4, 47, 4), (63, 35, 5), (58, 48, 4)],
        raven=[(-9, 48), (14, 51), (34, 51), (52, 50), (74, 44)]),
}


# ---- the mountain

def volcano(P, seed=4):
    """The mountain as three layers per pixel: whether it is there, how much it faces the sun (0 away to 1 toward), and
    whether it is rock. The summit is one smooth dome of ice. Lower down the ribs part the glaciers: just right of a rib
    the ice lies in its shade, then it tilts into the light as it climbs to the next."""
    top = np.round(line(P['top'], XX))
    on = (YY >= top) & (YY <= P['foot'])
    face, rock = np.zeros((N, N)), np.zeros((N, N), bool)
    for y in range(N):
        here = []
        for i, (pts, wide, gaps) in enumerate(P['ribs']):
            if pts[0][1] <= y <= pts[-1][1]:
                x = float(np.interp(y, [p[1] for p in pts], [p[0] for p in pts])) + 1.6 * (float(vn(y, i * 7.0, 2.6, seed)) - 0.5)
                down, left = y - pts[0][1], pts[-1][1] - y
                w = wide * min(1, 0.3 + down / 5, 0.45 + left / 4) * (0.6 + 0.8 * float(vn(y * 1.0, i * 5.0 + 3, 2.0, seed + 9)))
                here.append((x, 0 if y in gaps else w, min(1.0, 0.25 + down / 7) * min(1, (left + 1) / 4)))
        here.sort()
        for x in range(N):
            lft = [h for h in here if h[0] <= x]
            rgt = [h for h in here if h[0] > x]
            if lft:
                h = lft[-1]
                d = x - h[0]
                face[y, x] -= 0.50 * h[2] * float(ease(1 - d / 6.0))
                rock[y, x] = d < h[1]
            if rgt:
                h = rgt[0]
                face[y, x] += 0.30 * h[2] * float(ease(1 - (h[0] - x) / 5.0))
    around = np.clip((XX + 0.35 * (YY - P['top'][13][1]) - P['mid']) / P['half'], -1, 1)
    face = 0.72 + face - 0.34 * around - 0.10 * ease((around - 0.1) / 0.15)
    for x0, y0, x1, y1, wide, deep in P['folds']:         # broad hollows and swells of the summit ice
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0))
        face += deep * ease(1.3 - d / wide)
    face += 0.22 * (vn(XX + 0.9 * YY, 2.0 * YY, 2.6, seed + 21) - 0.5)
    crest = (YY - top < 1.0) & (XX < P['mid'] + 14)      # the rounded tops catch the light first
    face = np.where(crest & ~rock, np.maximum(face, 0.8), face)
    return on, np.clip(face, 0, 1), rock


def dawn(P, reach):
    """How far the pink light has come at each pixel, 0..1: from the summit down, earlier on the side toward the sun."""
    a, b = P['lit']
    front = a + (b - a) * reach
    edge = YY + 0.10 * (XX - 32) + 2.4 * (vn(XX, YY, 6.0, 61) - 0.5)
    return ease((front - edge) / 9.0 + 0.5)


# ---- fog and firs

def fog(im, row, deep, p, way, seed, top=7.0, thick=1.0):
    """A level layer of fog: it thickens over `deep` rows down to `row`, its crest pale and its body silver-lilac, with long
    level streaks. Everything in it drifts once round the panel in a loop."""
    u = (XX - way * N * p / BEATS) * 2 * np.pi / N
    swell = 1.1 * np.sin(u + seed) + 0.9 * np.sin(2 * u + 2.1 * seed)
    h = YY - row - swell
    r = np.floor(YY / 2)                                  # streaks two rows deep
    streak = np.sin(u + 2.3 * r + seed) + 0.8 * np.sin(2 * u - 1.4 * r + 1.7 * seed) + 0.5 * np.sin(3 * u + 3.1 * r)
    a = thick * ease((h + deep) / deep - 0.22 * streak * (h < 1))
    s = top - 3.6 * ease((h - 0.5) / 5.0) + 0.75 * streak
    a = np.round(np.clip(a, 0, 1) * 6) / 6
    im[:] = im * (1 - a[..., None]) + colours('wa_rainier_fog', whole(np.clip(s, 3.2, 9.4), 2)) * a[..., None]


def rank(im, foot, trees, name, base, seed, lit=1.0, slim=5.5):
    """One rank of firs, back to front: trees (x, top row, half width). Narrow, with drooping boughs on unlike rows left
    and right and the dawn side a little lighter."""
    for i, (x, top, half) in enumerate(trees):
        top = int(round(top))
        h = max(6, min(foot - top, int(half * slim)))
        for y in range(max(0, top), N):
            u = min(1.0, (y - top) / h)
            for sd in (-1, 1):
                tier = ((y - top + (2 if sd > 0 else 0)) % 4) / 3.0
                w = half * u ** 0.9 * (0.55 + 0.55 * tier) + 0.1
                for k in range(0 if sd < 0 else 1, int(round(w)) + 1):
                    px = x + sd * k
                    if 0 <= px < N:
                        s = base + (lit if sd < 0 and k >= w - 1 and u > 0.1 else 0) - 0.7 * (sd > 0 and k > 0)
                        s += 0.3 * (float(_hash(px, y, seed + i)) - 0.5)
                        im[y, px] = colours(name, np.array(whole(max(0, s))))


def row_of(foot, seed, every, half, rise, dip=0.0):
    """A rank's trees across the panel: uneven in place and height, lower in the middle by dip rows."""
    out, x, i = [], -1.0, 0
    while x < N + 2:
        r = 0.35 + 0.65 * float(_hash(i, 1, seed))
        out.append((int(round(x)), foot - rise * r + dip * (1 - abs(x - 32) / 32) ** 1.0, half * (0.8 + 0.4 * float(_hash(i, 2, seed)))))
        x += every * (0.7 + 0.6 * float(_hash(i, 3, seed)))
        i += 1
    return out


_NEAR = {}


def near(im, P):
    """The dark firs near us. No scrap of fog is left between their boughs."""
    key = P['near']
    if key not in _NEAR:
        t = np.full((N, N, 3), -1.0)
        rank(t, N, row_of(P['near'], 33, 4.8, 3.2, 9.0, 1.0), 'wa_fir', 2.2, 32, 1.8, 7.5)
        rank(t, N, P['sides'], 'wa_fir', 1.8, 42, 2.0, 6.5)
        t[N - 1:][t[N - 1:, :, 0] < 0] = colours('wa_fir', np.array(1.0))
        for _ in range(4):
            have = np.pad(t[..., 0] >= 0, 1, mode='edge').astype(int)
            around = have[:-2, 1:-1] + have[2:, 1:-1] + have[1:-1, :-2] + have[1:-1, 2:]
            t[(t[..., 0] < 0) & (around >= 3)] = colours('wa_fir', np.array(1.0))
        _NEAR[key] = t
    on = _NEAR[key][..., 0] >= 0
    im[on] = _NEAR[key][on]


# ---- the raven

INK = {'k': '#0B0F22', 's': '#262C4C', 'h': '#46527E'}
RAVEN = {
    'up': ['k.......s.',
           'kk.....sss',
           '.kk....ss.',
           '.kkk..sss.',
           '..kkksss..',
           '...kkksk..',
           '.kkkkkkkkk',
           '..kkkk....'],
    'glide': ['kk.......ss',
              '.kkk...sss.',
              '..kkkksss..',
              '...kkksshk.',
              '.kkkkkkkkkk',
              '..kkkk.....'],
    'down': ['.......sss.',
             '.....ssss..',
             '.kk.kksshk.',
             'kkkkkkkkkkk',
             '.kkkkkkk...',
             '...kkkk....',
             '..kkkk.....',
             '..kkk......',
             '.kk........'],
}
MIDDLE = {'up': 6, 'glide': 4, 'down': 3}                 # the body's row in each drawing
FLAP = ['glide', 'glide', 'up', 'glide', 'down', 'glide', 'up', 'glide', 'down', 'glide', 'glide', 'glide', 'up', 'glide', 'down', 'glide', 'glide',
        'glide']
FROM, POSES = 7, 18                   # the raven's first pose in the loop, and how many it takes to cross


def raven_at(P, p):
    """(pose, x, y of the body's row), or None while the raven is away."""
    i = p - FROM
    if not 0 <= i < POSES:
        return None
    x = -12 + (N + 12) * i / (POSES - 1)
    xs, ys = [q[0] for q in P['raven']], [q[1] for q in P['raven']]
    return FLAP[i], int(round(x)), int(round(float(np.interp(x + 6, xs, ys))))


def raven(im, P, p):
    at = raven_at(P, p)
    if at is None:
        return
    pose, x, y = at
    for j, row in enumerate(RAVEN[pose]):
        for i, ch in enumerate(row):
            px, py = x + i, y + j - MIDDLE[pose]
            if ch in INK and 0 <= px < N and 0 <= py < N:
                im[py, px] = arr(INK[ch])


# ---- the whole picture

def reach(p):
    """How far down the light is, 0..1: still at first, down to the foot of the mountain, and back."""
    if p < 18:
        return float(ease((p - 3) / 13))
    return 1 - float(ease((p - 18) / 13))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        sky = colours('wa_rainier_sky', whole(line(P['sky'], YY), 2))
        _STILL[art] = sky, volcano(P)
    return _STILL[art]


def frame_at(p, art, bird=True):
    P = PLAN[art]
    sky, (on, face, rock) = still(art)
    im = sky.copy()
    light = dawn(P, reach(p))
    if not art:                                          # nothing beside or above the summit may change behind the text
        light = np.where(YY < 28, 1.0, light)
    snow = colours('wa_rainier_snow', whole(0.6 + 3.2 * face + light * (0.6 + 6.0 * face ** 1.1), 2))
    stone = colours('wa_rainier_rock', whole(0.6 + 2.2 * face + light * 4.2 * face, 2))
    m = np.where(rock[..., None], stone, snow)
    im[on] = m[on]
    wr, wd = P['wisp']                                   # a thin veil of fog across the mountain's foot
    u = (XX - N * p / BEATS) * 2 * np.pi / N
    veil = np.exp(-((YY - wr - 1.2 * np.sin(u + 0.6)) / wd) ** 2) * np.clip(0.45 + 0.5 * np.sin(u - 1.2) + 0.3 * np.sin(2 * u), 0, 0.8)
    veil = np.round(veil * 6)[..., None] / 6
    im = im * (1 - veil) + colours('wa_rainier_fog', 6.6 + 0 * XX) * veil
    hill = YY >= np.round(line(P['hill'], XX) - 1.2 * vn(XX, 0 * XX, 1.6, 71))
    im[hill] = colours('wa_rainier_haze', 1.6 + 0.5 * vn(XX, YY, 2, 72))[hill]
    (r1, d1), (r2, d2) = P['fogs']
    rank(im, int(P['far']) + 5, row_of(P['far'], 11, 2.6, 1.4, 4.6, 1.0), 'wa_rainier_haze', 2.2, 12, 0.8)
    fog(im, r1, d1, p, 1, 1.0, 7.4)
    rank(im, int(P['middle']) + 8, row_of(P['middle'], 23, 2.3, 2.0, 6.0, 0.5), 'wa_rainier_mid', 3.2, 22, 1.8)
    fog(im, r2, d2, p, -1, 2.6, 7.6)
    if bird:
        raven(im, P, p)
    near(im, P)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'rainier')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('wa_rainier_sky', i / 10))) for t in TEXT for i in range(101)) >= 4.5
    skies = {'dawn': [(y, ramp('wa_rainier_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in still(False)[0][0:28, 32]} | set(INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
