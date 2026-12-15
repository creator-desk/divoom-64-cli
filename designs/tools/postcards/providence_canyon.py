"""providence-canyon: Providence Canyon, Georgia's small wooded canyon of soft banded clay.

The picture. An early spring morning on the canyon's floor. Fins of crumbling clay reach out from the upland, sharp
and fluted: white kaolin at the foot, then bands of pink and white, then orange to the top, at one set of levels
right through the canyon. The sun is low at the upper right, so each fin has a lit side and a violet one, and each throws
its shade on the next. Pines stand along the rim against a peach sky, a young one grows on the floor in front of the
middle fin, and a tall one and fresh green shrubs close the view at the sides. The floor is pale sand with damp patches.

Something alive. A hiker in a red cap, with a little pack, walks in from behind the shrubs on the left, stops under the
great fin to look up, and walks on behind the shrubs on the right. While the hiker stands there a bluebird crosses. Then
the soft shade of a small cloud drifts over the walls, and the tall pine leans a pixel in the breeze.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the hiker on open sand under the white fin, mid-stride.

The face. The same canyon, two thirds as high (PLAN), so that the clock and the date have open sky; the tall pine
stands at the left and the bird flies lower, across the orange clay. Nothing beside the text moves.

How it is made. land() is a small height field: a plateau with a fluted edge, and fins, each a crest line with steep
fluted sides. look() marches one ray per part of a pixel, and each pixel takes the one clay it shows most of and the mean
of its light; rock() rounds that light to whole steps of the clay's own ramp. A cloud's shade moves it down the ramp.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'providence-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Providence Canyon", "category": "nature",
        "description": "A hiker in a red cap walks the sandy floor of Providence Canyon, under clay walls banded "
                       "orange, pink and white with pines along the rim. #georgia #canyon #pixelart"}
TEXT = ('#17103C', '#4A0A38')

# the series' ramps, as savannah_azaleas.py sets them, then this design's own clays
pk.register_ramps({
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    'ga_clay': pk.make_ramp(['#46223E', '#843C48', '#BC604C', '#DE8C66', '#F4BC92', '#FFE8C8']),
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # white kaolin clay: ga_stone with more violet in its shade and peach in its light
    'ga_canyon_white': pk.make_ramp(['#54508C', '#8880B0', '#BCA8C4', '#EED2CC', '#FFEEDE', '#FFFCF2']),
    'ga_canyon_pink': pk.make_ramp(['#543A7A', '#8A5690', '#C47C96', '#F0A29A', '#FFC8B4', '#FFE8D4']),
    'ga_canyon_orange': pk.make_ramp(['#4A2458', '#86385A', '#C05040', '#EA7C3C', '#FFAC62', '#FFDC9C']),
    'ga_canyon_red': pk.make_ramp(['#3E1C48', '#702C4C', '#A83E3A', '#D45E38', '#F48C54', '#FFC08C']),
    'ga_canyon_sand': pk.make_ramp(['#6A5C90', '#9C84A4', '#CCA8A4', '#EECCAC', '#FCE2C2', '#FFF4DC']),
})


# ---- helpers, from savannah_azaleas.py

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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


# ---- the canyon as a small height field: x to the right, z away from us, height up

def flutes(u, seed):
    """Gullies along a wall, 0 in the bottom of one and 1 on the rib between two: sharp, wide and narrow by turns."""
    a = np.abs(2 * vn(u, 0 * u + seed, 1.0, seed) - 1) ** 0.7
    b = np.abs(2 * vn(u * 2.3, 0 * u + seed, 1.0, seed + 5) - 1) ** 0.7
    return 0.68 * a + 0.32 * b


def fin(x, z, pts, seed, cut=0.34, every=3.4, rough=1.6):
    """A fin of clay under the crest pts [(x, z, height, half its width at the foot)]: steep fluted sides, a broken
    crest, a little apron of washed-out clay."""
    best = np.full(x.shape, 1e9)
    h, w, run = np.zeros(x.shape), np.ones(x.shape), np.zeros(x.shape)
    start = 0.0
    for (x0, z0, h0, w0), (x1, z1, h1, w1) in zip(pts, pts[1:]):
        dx, dz = x1 - x0, z1 - z0
        long = math.hypot(dx, dz)
        t = np.clip(((x - x0) * dx + (z - z0) * dz) / long ** 2, 0, 1)
        ax, az = x - x0 - t * dx, z - z0 - t * dz
        d = np.hypot(ax, az)
        on = d < best
        best = np.where(on, d, best)
        h, w = np.where(on, h0 + t * (h1 - h0), h), np.where(on, w0 + t * (w1 - w0), w)
        run = np.where(on, start + t * long + 2.4 * np.arctan2(az, ax), run)
        start += long
    off = best / (w * (1 - cut + 1.6 * cut * flutes(run / every, seed)))
    crest = h + rough * (vn(x + z, x - z, 2.2, seed + 9) - 0.5) * 2
    q = np.clip(off, 0, 1.6)
    return np.where(q < 1, crest * (1 - (0.30 * q + 0.70 * q ** 2)), 0) + np.clip(1.5 - off, 0, 0.5) * 2.4


def plateau(x, z, line, rim, seed, steep=3.0, every=4.2, amp=2.4):
    """The wooded upland: flat at `rim` behind the line [(x, z)], a fluted wall in front of it."""
    d = z - np.interp(x, [a for a, _ in line], [b for _, b in line]) + amp * 2 * (flutes(x / every, seed) - 0.5)
    return rim * np.clip(d / steep, 0, 1) ** 0.8 + np.where(d < 0, np.clip((d + 5) / 5, 0, 1) ** 2 * 1.6, 0)


def floor(x, z):
    return 0.9 * (vn(x, z, 7, 3) - 0.5)


def land(x, z, tall=1.0, lean=1.0):
    """The whole canyon: the wooded upland, a fin from the left, a middle one, the great one with its pinnacle, and a
    near one at the right. tall and lean scale the heights and the fins' widths: the face has a lower canyon."""
    def ridge(pts, seed, cut=0.34):
        return fin(x, z, [(a, b, tall * h, lean * w) for a, b, h, w in pts], seed, cut, rough=1.6 * tall)
    h = np.maximum(floor(x, z), plateau(x, z, [(-60, 50), (-30, 56), (-16, 66), (-5, 76), (6, 73), (22, 60), (40, 40)],
                                        33 * tall, 14, 3.4, 8.5, 5.0))
    h = np.maximum(h, ridge([(-46, 46, 35, 11), (-25, 41, 33, 8.4), (-18, 37, 27, 6.6), (-13.4, 33, 14, 4.6)], 21))
    h = np.maximum(h, ridge([(-8, 74, 33, 7), (-6, 62, 24, 5.4), (-3.4, 56, 14, 4.4)], 52))
    h = np.maximum(h, ridge([(27, 66, 33, 9), (18, 54, 33, 8), (12.5, 47, 30, 6.6), (9.4, 43, 20, 4.6),
                             (6.6, 40, 21.5, 4.6), (3, 36, 9, 4)], 31, 0.42))
    return np.maximum(h, ridge([(46, 34, 33, 9), (30, 30, 25, 6), (23, 27, 12, 4.4)], 41))


# the clays, by height: (up to, ramp, brighter by). One set of levels for the whole canyon
BEDS = [(0, 'ga_canyon_sand', 0.3), (10.8, 'ga_canyon_white', 0), (13.4, 'ga_canyon_pink', 0.2),
        (15.6, 'ga_canyon_white', -0.3), (18.6, 'ga_canyon_pink', -0.4), (22.6, 'ga_canyon_orange', 0.4),
        (24.2, 'ga_canyon_orange', -0.8), (28.4, 'ga_canyon_orange', 0.3), (99, 'ga_canyon_red', 0.2)]
TO_SUN = np.array([0.76, 0.56, -0.40]) / math.sqrt(0.76 ** 2 + 0.56 ** 2 + 0.40 ** 2)


def look(S, fine=3):
    """Ray-march the land: each panel pixel takes the one clay it shows most of and the mean of its light.
    Returns (clay, light 0..10, distance)."""
    def ground(x, z):
        return land(x, z, S['tall'], S['lean'])
    n = N * fine
    X, Y = np.meshgrid((np.arange(n) + 0.5) / fine, (np.arange(n) + 0.5) / fine)
    dx, dy = (X - S['cx']) / S['f'], (S['horizon'] - Y) / S['f']
    far = np.full((n, n), np.inf)
    z = 8.0
    while z < 115:
        hit = np.isinf(far) & (S['eye'] + dy * z <= ground(dx * z, np.full((n, n), z)))
        far[hit] = z
        z += 0.04 + 0.004 * z
    seen = np.isfinite(far)
    z = np.where(seen, far, 115)
    x, y = dx * z, S['eye'] + dy * z
    e = 0.25
    gx = (ground(x + e, z) - ground(x - e, z)) / (2 * e)
    gz = (ground(x, z + e) - ground(x, z - e)) / (2 * e)
    face = (-gx * TO_SUN[0] + TO_SUN[1] - gz * TO_SUN[2]) / np.sqrt(gx ** 2 + gz ** 2 + 1)
    top = np.minimum(y, ground(x, z))
    sun = np.ones((n, n))
    for t in np.geomspace(0.5, S.get('cast', 14), 26):
        over = ground(x + TO_SUN[0] * t, z + TO_SUN[2] * t) - (top + 0.3 + TO_SUN[1] * t)
        sun = np.minimum(sun, np.clip(1 - over / (0.12 * t + 0.2), 0, 1))
    shut = np.zeros((n, n))                                     # how far a pixel lies inside a gully
    for a in range(8):
        for r in (1.2, 2.6):
            shut += np.clip((ground(x + r * math.cos(a * math.pi / 4), z + r * math.sin(a * math.pi / 4)) - y) / r, 0, 2) / 16
    light = 2.0 + 7.0 * (np.clip(face, 0, 1) * sun) ** 0.8 - 2.7 * np.clip(shut - 0.12, 0, 1) + 1.0 * np.clip(face, -0.2, 0.4)
    level = y / S.get('beds', 1) + 1.3 * 2 * (vn(x, z, 9, 61) - 0.5) + 0.6 * 2 * (vn(x, z, 2.5, 62) - 0.5)
    clay = np.searchsorted([b[0] for b in BEDS], level)
    clay = np.where(y < floor(x, z) + 0.6, 0, np.maximum(clay, 1))

    def cells(a):
        return a.reshape(N, fine, N, fine).swapaxes(1, 2).reshape(N, N, fine * fine)
    seen, clay, light, z = cells(seen), cells(clay), cells(light), cells(z)
    out = np.full((N, N), -1), np.zeros((N, N)), np.full((N, N), 1e9)
    for j, i in np.ndindex(N, N):
        on = seen[j, i]
        if on.mean() >= 0.5:
            out[0][j, i] = int(np.bincount(clay[j, i][on]).argmax())
            out[1][j, i] = light[j, i][on].mean()
            out[2][j, i] = np.median(z[j, i][on])
    return out


# The two versions. tall, lean: the land's scale (land()); beds: the same scale for the clays' levels; cast: how far a
# fin throws its shade. belt: the rim woods' height. rim: single pines there (column, height, tone, crown width).
# trees: (column, foot row, height, distance, seed, ramp, tone, crown width), hidden by nearer clay; near: the same with no
# distance. bushes, cover, corner: shrubs as (x, y, radius). hiker: his left column and his feet's row in frame 0.
# bird: its highest row and how far it dips.
PLAN = {
    True: dict(tall=1.0, lean=1.0, cx=31, f=62, horizon=46, eye=4.2,
               sky=[(0, 4.2), (8, 5.4), (16, 7.2), (26, 8.8), (63, 9.4)],
               belt=4.5, rim=[(10, 9, 4.6, 1), (13, 13, 5.0, 1), (18, 8, 4.4, 1), (22, 11, 5.0, 1), (28, 7, 4.6, 1),
                              (32, 10, 5.0, 1), (37, 8, 4.6, 1), (41, 10, 4.8, 1), (54, 8, 4.4, 1)],
               trees=[(26, 49, 14, 52, 3, 'ga_oak', 5.0, 0.9)],
               bushes=[((30.6, 47.6, 2.4), (28, 48.6, 1.8), (33.4, 48.8, 1.6))],
               near=[(59, 54, 40, 12, 'ga_oak', 5.0, 0.74)],
               cover=[(61, 50, 5), (56, 53, 4), (60, 56, 4.6), (54.6, 57.6, 3.6), (63, 59, 4), (58, 61, 4), (53.6, 61.8, 2.6)],
               corner=[(1, 53, 3.6), (4.6, 56, 3.4), (0, 58, 3.8), (4.4, 60.4, 3.6), (0.6, 63, 3.4)],
               hiker=(14, 61), bird=(1, 1.0)),
    False: dict(tall=0.68, lean=0.88, cx=31, f=62, horizon=48, eye=4.2, beds=0.68,
                sky=[(0, 4.0), (10, 5.2), (20, 6.8), (30, 8.4), (40, 9.4), (63, 9.4)],
                belt=2.5, rim=[(12, 6, 4.6, 1), (16, 8, 5.0, 1), (21, 5, 4.4, 1), (25, 7, 5.0, 1), (30, 6, 4.6, 1),
                               (34, 5, 5.0, 1), (60, 9, 4.6, 1)],
                trees=[(26, 51, 11, 52, 3, 'ga_oak', 4.8, 0.9)],
                bushes=[((30, 50, 2.2), (28, 50.6, 1.6), (32.4, 51, 1.4))],
                near=[(3, 56, 34, 12, 'ga_oak', 4.6, 0.8)],
                cover=[(61, 51, 4.8), (56, 54, 4), (60, 57, 4.6), (54.6, 58.4, 3.6), (63, 60, 4), (58, 62, 4), (53.6, 62.4, 2.6)],
                corner=[(1, 54, 3.6), (4.6, 57, 3.4), (0, 59, 3.8), (4.4, 61, 3.6), (0.6, 63.4, 3.4)],
                hiker=(14, 62), bird=(32, 1.0)),
}


def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


def rock(view, shade=0.0):
    """The walls and floor in whole tones; shade: steps down under a cloud."""
    clay, light, far = view
    im = np.zeros((N, N, 3))
    damp = vn(XX + 0.6 * YY, 3.2 * YY, 11, 31)                  # wet patches on the sand, lying level
    light = light - (clay == 0) * ((damp > 0.56) * 1.0 + (damp > 0.74) * 1.0)
    for m, (_, name, more) in enumerate(BEDS):
        on = clay == m
        s = np.clip(np.round(light + more) - shade, 0.6, 9.4)
        im[on] = colours(name, s)[on]
    haze = np.clip((far - 55) / 60, 0, 0.3) * (clay >= 0)
    return im + (arr(ramp('ga_haze', 8)) - im) * haze[..., None], clay >= 0


def tufts(lay, name, blobs, seed, base, flat=0.62):
    """Leaves or needles as ragged flat rounds (x, y, radius), later ones in front, lit from the upper right."""
    for i, (cx, cy, r) in enumerate(blobs):
        g = _hash(XX, YY, seed + i)
        on = np.hypot((XX - cx) / r, (YY - cy) / max(0.8, r * flat)) < 0.82 + 0.4 * g
        s = base + 2.0 * (XX - cx) / r - 1.5 * (YY - cy) / (r * flat + 0.5) + 0.9 * (g - 0.5)
        lay[on] = colours(name, np.round(np.clip(s, 1.0 if name == 'ga_oak' else 2.4, 8)))[on]


def pine(im, x, foot, tall, seed=0, name='ga_oak', base=3.2, wide=1.0, ok=None, sway=0.0):
    """A loblolly pine: a bare trunk and an open crown of unlike flat tufts on alternate sides, lit on the right.
    sway: how far the breeze leans its top, in pixels."""
    rnd = np.random.RandomState(seed)
    lay = im.copy()
    lean = rnd.uniform(-0.8, 0.8)
    thick = 2 if tall > 20 else 1                               # a near one
    for j in range(int(tall * 0.9)):
        for i in range(thick):
            dot(lay, round(x + lean * j / tall) + i, foot - j, ramp('ga_wood', 2.6 + 2.4 * i + (j % 4 == 1)))
    big = tall > 20
    n = 8 if big else max(3, int(round(2 + tall / 3.4)))
    blobs = []
    for i in range(n):                                          # lowest tuft first
        t = i / (n - 1)
        r = wide * (1.0 + 0.135 * tall * (1 - 0.5 * t) * rnd.uniform(0.7, 1.15))
        side = (1 if i % 2 else -1) * (1 - 0.85 * t)
        blobs.append((x + (thick - 1) / 2 + lean * (0.4 + 0.6 * t) + side * r * 0.8 + sway * t,
                      foot - tall * (0.46 + 0.52 * t), r))
    tufts(lay, name, blobs, seed, base, 0.42 if big else 0.62)
    ok = np.ones((N, N), bool) if ok is None else ok
    im[ok] = lay[ok]


_STILL = {}


def still(art):
    """What never changes: the sky, the canyon as look() sees it, and the trees behind and on it as a layer."""
    if art not in _STILL:
        P = PLAN[art]
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        view = look(P)
        clay, _, far = view
        open_sky = clay < 0
        top = np.argmax(~open_sky, axis=0)
        im = np.full((N, N, 3), -1.0)
        back = open_sky | (far > 200)
        # the woods along the rim: a low ragged belt, then single pines standing out of it
        line = top - P['belt'] * (0.35 + 0.75 * vn(XX[0], 0 * XX[0], 2.6, 71))
        woods = back & (YY >= np.round(line)) & far_rim(view, top)
        s = 3.2 + 1.8 * (vn(XX, YY, 1.7, 72) - 0.5) + 1.2 * np.clip(1 - (YY - line) / 3, 0, 1)
        im[woods] = colours('ga_oak', np.round(s))[woods]
        for i, (x, tall, base, wide) in enumerate(P['rim']):
            pine(im, x, int(top[x]) + 1, tall, 200 + x, 'ga_oak', base, wide, back)
        for x, foot, tall, z, seed, name, base, wide in P['trees']:
            pine(im, x, foot, tall, seed, name, base, wide, far > z)
        for i, blobs in enumerate(P['bushes']):
            tufts(im, 'ga_leaf', blobs, 40 + 7 * i, 4.6, 0.8)
        _STILL[art] = dict(sky=sky, view=view, trees=im, wood=im[..., 0] >= 0)
    return _STILL[art]


def far_rim(view, top):
    """Where the skyline belongs to the wooded upland, not to a fin."""
    far = view[2]
    edge = np.array([np.median(far[min(63, int(t) + 2):min(64, int(t) + 4), x]) for x, t in enumerate(top)])
    return np.broadcast_to(edge > 57, (N, N))


# ---- the hiker

HIKER = {
    'apart': ['..rrr..', '..rRRRr', '..hss..', '.ytts..', 'yyTtt..', 'yyTtta.', '.yTttas', '..bbb..', '..b.bb.', '.bb..b.',
              '.k...kk'],
    'close': ['..rrr..', '..rRRRr', '..hss..', '.ytts..', 'yyTtt..', 'yyTat..', '.yTas..', '..bbb..', '..bbb..', '..bb...',
              '..kkk..'],
    'up':    ['.rrrrR.', '.rRRs..', '.hhss..', '.ytts..', 'yyTtt..', 'yyTat..', '.yTast.', '..bbb..', '..bbb..', '..b.b..',
              '..kkkk.'],
    'stand': ['..rrr..', '..rRRRr', '..hss..', '.ytts..', 'yyTtt..', 'yyTat..', '.yTast.', '..bbb..', '..bbb..', '..b.b..',
              '..kkkk.'],
}
WEAR = {'r': '#E0242E', 'R': '#B4142C', 'h': '#3A2028', 's': '#C88860', 't': '#2C7C90', 'T': '#1C566E', 'a': '#3C98A8',
        'y': '#4A2A5C', 'b': '#5C4038', 'k': '#2A1824'}

# where he is at each pose: (pose name, columns from his place in frame 0); None: behind the near shrubs
WALK = {}
for _p in range(32):
    if 8 <= _p < 16:
        WALK[_p] = ('stand' if _p in (8, 15) else 'up', 20)
    elif 22 < _p < 26:
        WALK[_p] = None
    else:
        _k = _p if _p < 8 else _p - 7 if _p < 26 else _p - 32   # steps of 3 and 2 columns by turns
        WALK[_p] = ('close' if _k % 2 else 'apart', (5 * _k + 1) // 2)


def hiker(im, p, at):
    if WALK[p] is None:
        return
    pose, dx = WALK[p]
    x0, foot = at[0] + dx, at[1]
    for i, a in ((-3, .2), (-2, .34), (-1, .42), (0, .5), (1, .5), (2, .5), (3, .5), (4, .34)):      # his shade on the sand
        dot(im, x0 + i + 1, foot + 1, ramp('ga_canyon_sand', 1.6), a)
    for j, row in enumerate(HIKER[pose]):
        for i, ch in enumerate(row):
            if ch in WEAR:
                dot(im, x0 + i, foot - 10 + j, WEAR[ch])


# ---- a bluebird, the cloud's shade, the breeze

BIRD = {
    'high': ['.ww....', '..ww...', '..wwbb.', 'bbbbbbk', '...oo..', '.......'],
    'low':  ['.......', '.......', '....bb.', 'bbbbbbk', '..wwo..', '.ww....'],
}
PLUME = {'w': '#2450A8', 'b': '#3468CC', 'o': '#E8936C', 'k': '#1A2448'}
FLIGHT = {5 + i: ('high', 'low')[i % 2] for i in range(12)}


def bird(im, p, P, art):
    if p not in FLIGHT:
        return
    i = p - 5
    row, dip = P['bird']
    x0, y0 = -6 + 6 * i, round(row + dip * math.sin(0.62 * i))
    for j, line in enumerate(BIRD[FLIGHT[p]]):
        for c, ch in enumerate(line):
            if ch in PLUME:
                dot(im, x0 + c, y0 + j, PLUME[ch])


def cloud(p):
    """How deep a small cloud's shade lies on the canyon at pose p, 0..1: one soft patch drifting to the right."""
    mid = -34 + 5.2 * (p - 9)
    d = np.hypot((XX + 0.35 * YY - 14 - mid) / 19, (YY - 34) / 46) + 0.28 * (vn(XX - mid, YY, 11, 81) - 0.5)
    return ease((1.15 - d) / 0.75)


def frame_at(p, art):
    P, L = PLAN[art], still(art)
    im = L['sky'].copy()
    dark = cloud(p)
    if not art:                                                 # nothing beside the clock changes
        dark = dark * ((YY >= 28) | (XX < 9) | (XX > 55))
    walls, on = rock(L['view'], np.round(dark * 4) / 2)
    im[on] = walls[on]
    wood = L['trees'] + (arr(ramp('ga_oak', 1.4)) - L['trees']) * (np.round(dark * 4) / 4 * 0.4)[..., None]
    im[L['wood']] = wood[L['wood']]
    bird(im, p, P, art)
    hiker(im, p, P['hiker'])
    sway = 1.0 if 19 <= p <= 25 else 0.0
    for x, foot, tall, seed, name, base, wide in P['near']:
        pine(im, x, foot, tall, seed, name, base, wide, sway=-sway)
    tufts(im, 'ga_leaf', P['cover'], 91, 4.4, 0.85)
    tufts(im, 'ga_leaf', P['corner'], 105, 4.0, 0.85)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
