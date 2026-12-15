"""goblin-valley: the squat stones of Goblin Valley, in the Utah series.

The picture. Dusk on a bare valley floor of pale, cracked clay. A crowd of fat, bulbous sandstone lumps stands about on
it, each a smooth chocolate-red cap, lopsided and wider than it is tall, on a softer, banded, tan pedestal that flares
into the ground. No two are alike: a broad one leans at the left, two have grown together under one long cap at the
right, a tilted pair is stacked between them, a low lump lies in front, and smaller ones crowd the distance, half hidden
by each other, below a fluted cliff. The sun is low at the left and behind, so each stone has a gold rim on that side,
a violet flank, and a long violet shadow that falls toward us and to the right.

Something alive. A cottontail, grey-brown with a white tail, sits up on the clear clay in the middle with its ears up.
It drops, darts to the right and behind the double stone, comes back farther off, stops upright in front of the
smaller stones to listen, is off again behind the leaning stone, and runs out from there to the place it started from.
Each push-off leaves a small puff of dust. While it runs, the light climbs off the stones and eases back, the shadows
lengthen by a pixel or two, and two first stars come out.

How it is drawn. The stones are small solids (`sdf`): each is placed by the column and row of its foot and sized in
panel pixels, and one sun lights them all, so that every shadow belongs to its stone. Tones are rounded to whole ramp
steps. The rabbit is a set of drawn sprites, hidden by whatever stone stands nearer to us than its feet.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the rabbit upright between the two large stones.

The face. The valley is drawn again for the lower half: the cliff's top is at row 28, and the clock and the date sit on
still dusk sky. The art version fills the panel with it.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'goblin-valley'
FRAMES, SPEED = 48, 200
META = {"title": "Goblin Valley", "category": "nature",
        "description": "The squat stone goblins of Goblin Valley throw long shadows at dusk while a cottontail darts "
                       "between them. #utah #goblinvalley #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')         # the series' pair

pk.register_ramps({
    # the series' sunrise and sunset: 0-3 violet overhead, 4-6 rose, 7-10 coral to gold at the horizon
    'ut_dawn': pk.make_ramp(['#1E1650', '#42257A', '#843C8C', '#D05C84', '#F8906C', '#FFC874', '#FFEDB4']),
    # the stones' caps: violet-brown shade, chocolate red, red-orange, gold where the low sun catches them
    'ut_goblin_cap': pk.make_ramp(['#2A1440', '#4E1F4C', '#7A2E48', '#A8443E', '#DC6A3A', '#FFA04C', '#FFDC94']),
    # their softer pedestals: plum shade, rose-tan, tan, cream
    'ut_goblin_foot': pk.make_ramp(['#3A2254', '#643C68', '#94586C', '#C27E6C', '#EAA678', '#FFCC96', '#FFE8BE']),
    # the valley's pale clay: violet in shadow, rose at its edge, pale peach in the last sun
    'ut_goblin_clay': pk.make_ramp(['#3A2A6C', '#57408A', '#845A96', '#BC7C92', '#E8A48C', '#FCC69C', '#FFE2BC']),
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


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the valley as solids

SUB = 4                                # rays a pixel, each way
FOCAL = 88.0                           # in pixels; verticals stay upright
EYE = 40.0                             # the eye's height over the clay, in world units
HORIZON = {True: 17.0, False: 33.0}    # the row of the clay's far edge at infinity

# Each stone: the column and row of its foot, then its parts in panel pixels at that distance, x to the right, y up from
# the foot, z away from us.
#   cap:  (x, y, z, half-width, half-height, half-depth, tilt in degrees; more lowers the right end)
#   foot: ([(height, radius), ...] from the ground up, lean in pixels a pixel, its bands' slope, their phase)
STONES = {
    True: [
        # broad and leaning, at the left, with a smaller lump grown on its back and a fallen piece at its foot
        dict(at=(11, 56), foot=([(0, 12.0), (2, 10.0), (6, 7.8), (10, 7.4), (15, 7.6)], 0.10, 0.22, 0.2),
             caps=[(3.0, 14.6, 0, 9.6, 6.0, 9, 14), (-4.6, 18.4, 1, 6.6, 5.0, 6, -8)]),
        dict(at=(23.5, 59.5), foot=([(0, 1), (1, 1)], 0, 0, 0), caps=[(0, 1.8, 0, 4.4, 3.4, 4, -14)]),
        # two grown together under one long cap, at the right
        dict(at=(53, 51.5), foot=([(0, 10.4), (2, 8.8), (6, 7.4), (14, 8.2)], -0.05, -0.2, 1.4),
             caps=[(-4.0, 13.6, 0, 7.4, 5.2, 7.5, -8), (7.6, 17.0, 1, 8.2, 7.0, 8, 12)]),
        # a tilted pair, one on the other
        dict(at=(37, 35), foot=([(0, 6.0), (2, 4.8), (5, 4.2)], 0.0, 0.2, 0.7),
             caps=[(0.8, 7.0, 0, 6.2, 3.6, 5, -10), (-1.4, 12.6, 0, 4.8, 3.1, 4.2, 15)]),
        # a low lump in front
        dict(at=(51, 61.5), foot=([(0, 1), (1, 1)], 0, 0, 0), caps=[(0, 1.6, 0, 5.6, 3.6, 4.5, 12)]),
        # the middle ranks
        dict(at=(19, 30.5), foot=([(0, 5.2), (2, 4.2), (5, 3.6)], 0.1, 0.2, 2.2),
             caps=[(1.6, 6.4, 0, 4.8, 3.2, 4, 12), (-2.6, 7.4, 0, 3.6, 2.8, 3, -8)]),
        dict(at=(27.5, 29), foot=([(0, 1), (1, 1)], 0, 0, 0), caps=[(0, 1.4, 0, 3.6, 2.7, 3, -10)]),
        dict(at=(47, 30), foot=([(0, 4.6), (2, 3.6), (6, 3.4)], -0.1, 0.2, 3.0),
             caps=[(-0.8, 7.6, 0, 4.8, 3.3, 4, -12)]),
        dict(at=(56, 30), foot=([(0, 3.8), (3, 3.0)], 0, 0.2, 0.5), caps=[(0.6, 4.6, 0, 4.0, 2.9, 3, 10)]),
        dict(at=(8, 28), foot=([(0, 4.2), (4, 3.2)], 0, 0.2, 0.5),
             caps=[(-1.6, 5.4, 0, 3.6, 2.9, 3, -10), (2.6, 4.6, 0, 3.0, 2.2, 3, 12)]),
        dict(at=(25, 26.5), foot=([(0, 2.6), (3, 2.2)], 0, 0.2, 0.5), caps=[(0.3, 3.4, 0, 3.0, 2.1, 3, 7)]),
        dict(at=(32, 26), foot=([(0, 2.4), (3, 1.8)], 0, 0.2, 0.5), caps=[(-0.3, 3.2, 0, 2.8, 1.9, 2, -7)]),
        dict(at=(62, 26.5), foot=([(0, 2.6), (3, 2.2)], 0, 0.2, 0.5), caps=[(0.3, 3.6, 0, 3.2, 2.2, 2, 7)]),
        dict(at=(14, 25.5), foot=([(0, 2.4), (3, 1.8)], 0, 0.2, 0.5), caps=[(0.3, 3.0, 0, 2.8, 1.8, 2, 7)]),
        dict(at=(1, 26), foot=([(0, 2.4), (3, 1.8)], 0, 0.2, 0.5), caps=[(0.3, 3.2, 0, 2.8, 2.0, 2, 7)]),
    ],
    False: [
        dict(at=(10, 59), foot=([(0, 10.8), (2, 9.0), (6, 6.9), (9, 6.5), (13, 6.7)], 0.10, 0.22, 0.2),
             caps=[(2.7, 13.0, 0, 8.6, 5.4, 8, 14), (-4.2, 16.6, 1, 5.9, 4.5, 5.5, -8)]),
        dict(at=(21.5, 62), foot=([(0, 1), (1, 1)], 0, 0, 0), caps=[(0, 1.6, 0, 3.9, 3.0, 4, -14)]),
        dict(at=(53, 56.5), foot=([(0, 9.2), (2, 7.8), (5, 6.6), (11, 7.2)], -0.05, -0.2, 1.4),
             caps=[(-3.6, 10.8, 0, 6.6, 4.5, 6.5, -8), (6.6, 14.0, 1, 7.2, 6.1, 7, 12)]),
        dict(at=(37, 47), foot=([(0, 5.0), (2, 4.0), (4, 3.5)], 0.0, 0.2, 0.7),
             caps=[(0.7, 5.8, 0, 5.2, 3.0, 4, -10), (-1.2, 10.5, 0, 4.0, 2.6, 3.6, 15)]),
        dict(at=(21, 43.5), foot=([(0, 4.2), (2, 3.4), (4, 3.0)], 0.1, 0.2, 2.2),
             caps=[(1.4, 5.2, 0, 4.0, 2.7, 4, 12), (-2.2, 6.0, 0, 3.0, 2.4, 3, -8)]),
        dict(at=(28.5, 43), foot=([(0, 1), (1, 1)], 0, 0, 0), caps=[(0, 1.2, 0, 3.0, 2.2, 3, -10)]),
        dict(at=(47, 43.5), foot=([(0, 3.8), (2, 3.0), (4, 2.8)], -0.1, 0.2, 3.0),
             caps=[(-0.7, 5.8, 0, 4.1, 2.8, 4, -12)]),
        dict(at=(56, 43), foot=([(0, 3.0), (3, 2.4)], 0, 0.2, 0.5), caps=[(0.4, 4.0, 0, 3.4, 2.4, 3, 10)]),
        dict(at=(27, 40.5), foot=([(0, 2.2), (2, 1.8)], 0, 0.2, 0.5), caps=[(0.3, 2.8, 0, 2.6, 1.8, 3, 7)]),
        dict(at=(33, 40), foot=([(0, 2.2), (2, 1.8)], 0, 0.2, 0.5), caps=[(-0.3, 2.6, 0, 2.6, 1.7, 2, -7)]),
        dict(at=(62, 41), foot=([(0, 2.4), (3, 1.9)], 0, 0.2, 0.5), caps=[(0.3, 3.0, 0, 2.8, 1.9, 2, 7)]),
        dict(at=(14, 40.5), foot=([(0, 2.2), (3, 1.7)], 0, 0.2, 0.5), caps=[(0.3, 2.8, 0, 2.6, 1.7, 2, 7)]),
    ]}

# toward the sun: left, behind the stones, and low; it sinks through these places (left, up, away) while the rabbit runs
SUN = [(-0.70, 0.46, 0.71), (-0.72, 0.42, 0.69), (-0.74, 0.38, 0.67), (-0.76, 0.345, 0.65), (-0.78, 0.315, 0.63)]


def scale_at(art, row):
    """Panel pixels a world unit, for something standing with its foot on this row."""
    return (row - HORIZON[art]) / EYE


def depth_at(art, row):
    return FOCAL / scale_at(art, row)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def sdf(stone, p):
    """The distance from points p (in the stone's own pixels) to its caps and to its foot."""
    x, y, z = p[:, 0], p[:, 1], p[:, 2]
    cap = np.full(len(x), 1e3)
    size = max([c[3] for c in stone['caps']] or [6])
    w = 5.2 / size                                              # lumps in proportion to the stone
    lump = 0.05 * size * np.sin(0.8 * w * x + stone['at'][0]) * np.cos(0.9 * w * z + 1.1 * w * y) + \
        0.02 * size * np.sin(1.3 * w * y + 0.3 * w * x + 0.7 * stone['at'][0])
    for cx, cy, cz, rx, ry, rz, tilt in stone['caps']:
        t = math.radians(tilt)
        u, v = x - cx, y - cy
        u, v = u * math.cos(t) - v * math.sin(t), u * math.sin(t) + v * math.cos(t)
        q = np.stack([u, np.where(v < 0, v * 1.25, v), z - cz], 1)        # flatter underneath
        r = np.array([rx, ry, rz])
        k0 = np.sqrt(((q / r) ** 2).sum(1)) + 1e-9
        k1 = np.sqrt(((q / r ** 2) ** 2).sum(1)) + 1e-9
        cap = smin(cap, k0 * (k0 - 1) / k1, 0.5 * size / 8)
    cap = cap + lump
    pts, lean, slope, phase = stone['foot']
    top = pts[-1][0]
    r = np.interp(y, [a for a, _ in pts], [b for _, b in pts])
    h = y + slope * x + 0.6 * np.sin(0.45 * x + phase)
    band = 0.65 * np.sin(h * 2 * math.pi / 5.4 + phase) + 0.5 * np.sin(h * 2 * math.pi / 3.1 + 2 * phase)
    foot = np.hypot(x - lean * y, z / 0.9) - r - 0.05 * r * band - 0.06 * r * np.sin(3 * np.arctan2(z, x) + phase)
    foot = np.maximum(foot * 0.8, y - top)
    return cap, foot, band


def reach(stone):
    """A ball round the stone, in its own pixels: centre and radius."""
    xs = [abs(c[0]) + c[3] for c in stone['caps']] + [stone['foot'][0][0][1]]
    top = max([c[1] + c[4] + 1 for c in stone['caps']] + [stone['foot'][0][-1][0]])
    return np.array([0, top / 2, 0]), math.hypot(max(xs) + 1, top / 2 + 1)


def march(stone, art, o, d, steps=70):
    """How far along each ray (origin o, unit direction d, in world units) the stone is, or infinity."""
    col, row = stone['at']
    s, z = scale_at(art, row), depth_at(art, row)
    base = np.array([(col - 32) / s, 0, z])
    o = (o - base) * s
    c, r = reach(stone)
    b = ((c - o) * d).sum(1)
    miss2 = ((c - o) ** 2).sum(1) - b * b
    out = np.full(len(o), np.inf)
    m = np.nonzero((miss2 < r * r) & (b + r > 0))[0]
    if not len(m):
        return out
    half = np.sqrt(r * r - miss2[m])
    t, far = np.maximum(b[m] - half, 0.0), b[m] + half
    hit = np.zeros(len(m), bool)
    for _ in range(steps):
        live = ~hit & (t < far)
        if not live.any():
            break
        cap, foot, _ = sdf(stone, o[m][live] + d[m][live] * t[live, None])
        e = np.minimum(cap, foot)
        hit[live] = e < 0.03
        t[live] += np.maximum(e, 0.03) * 0.75 * (e >= 0.03)
    out[m[hit]] = t[hit] / s
    return out


def sunward(i):
    v = np.array(SUN[i])
    return v / np.linalg.norm(v)


def cast(art):
    """What each ray sees: the stone or the clay, its place, its slope, and how much sun reaches it at each height of
    the sun."""
    g = (np.arange(N * SUB) + 0.5) / SUB
    px, py = np.meshgrid(g, g)
    d = np.stack([(px.ravel() - 32) / FOCAL, (HORIZON[art] - py.ravel()) / FOCAL, np.ones(px.size)], 1)
    long = np.linalg.norm(d, axis=1)
    d = d / long[:, None]
    o = np.zeros_like(d)
    o[:, 1] = EYE
    t = np.where(d[:, 1] < -1e-4, EYE / np.maximum(-d[:, 1], 1e-4), np.inf)
    who = np.where(np.isfinite(t), 0, -1)                       # -1 nothing, 0 clay, 1.. the stones
    for i, st in enumerate(STONES[art]):
        ti = march(st, art, o, d)
        near = ti < t
        t, who = np.where(near, ti, t), np.where(near, i + 1, who)
    p = o + d * np.where(np.isfinite(t), t, 0)[:, None]
    nrm = np.tile([0.0, 1.0, 0.0], (len(p), 1))
    kind, band, high = np.zeros(len(p)), np.zeros(len(p)), np.zeros(len(p))
    for i, st in enumerate(STONES[art]):
        m = np.nonzero(who == i + 1)[0]
        if not len(m):
            continue
        s, z = scale_at(art, st['at'][1]), depth_at(art, st['at'][1])
        q = (p[m] - np.array([(st['at'][0] - 32) / s, 0, z])) * s
        cap, foot, bd = sdf(st, q)
        kind[m], band[m], high[m] = np.where(cap < foot, 1, 2), bd, q[:, 1]
        e, grad = 0.25, []
        for ax in range(3):
            h = np.zeros(3)
            h[ax] = e
            f = [np.minimum(*sdf(st, q + sg * h)[:2]) for sg in (1, -1)]
            grad.append(f[0] - f[1])
        v = np.stack(grad, 1)
        nrm[m] = v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
    sun = []
    for i in range(len(SUN)):
        to = np.tile(sunward(i), (len(p), 1))
        dark = np.zeros(len(p), bool)
        ask = np.nonzero((who >= 0) & (t < 2500))[0]
        start = p[ask] + nrm[ask] * 0.25
        for st in STONES[art]:
            dark[ask] |= np.isfinite(march(st, art, start, to[ask], 50))
        sun.append(~dark)
    shape = px.shape
    return dict(who=who.reshape(shape), z=np.where(who >= 0, p[:, 2], np.inf).reshape(shape), p=p.reshape(shape + (3,)),
                n=nrm.reshape(shape + (3,)), kind=kind.reshape(shape), band=band.reshape(shape),
                high=high.reshape(shape), sun=[s.reshape(shape) for s in sun])


def boxes(a):
    """Each pixel's rays as its last axis."""
    return a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)


def cracks(x, z, size=15.0):
    """The clay's polygon cracks: how near each place is to the border between two cells."""
    gx, gz = x / size, z / size
    ix, iz = np.floor(gx), np.floor(gz)
    best, second = np.full(x.shape, 9.0), np.full(x.shape, 9.0)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cx, cz = ix + a + _hash(ix + a, iz + b, 5), iz + b + _hash(ix + a, iz + b, 6)
            d = np.hypot(gx - cx, gz - cz)
            second = np.where(d < best, best, np.minimum(second, d))
            best = np.minimum(best, d)
    return second - best


def tones(art, C, i):
    """The valley's picture at the sun's height i: an N x N x 3 array, and where it has anything."""
    to = sunward(i)
    sun, who, kind = C['sun'][i], C['who'], C['kind']
    lit = np.clip((C['n'] * to).sum(-1), 0, 1) * sun
    up = C['n'][..., 1]
    left = -C['n'][..., 0]
    late = i / (len(SUN) - 1)
    # the stones: the sky's violet from above, a little rose from the glow at the left, then the sun
    size = np.array([1.0] + [max([c[1] + c[4] for c in s['caps']] + [12]) for s in STONES[art]])[np.maximum(who, 0)]
    climb = np.clip((C['high'] / size - 1.1 * late + 0.35) / 0.35, 0.45, 1)      # the light leaves the feet first
    shade = 1.9 + 1.7 * up + 1.0 * left
    stone = shade + (1.6 + 6.4 * lit ** 0.7) * (lit > 0.06) * climb
    stone = np.where(kind == 1, stone + 0.5, stone)
    stone = np.where(kind == 2, stone + 0.8 * np.sign(C['band']) * (np.abs(C['band']) > 0.2) + 0.2, stone)
    x, z = C['p'][..., 0], C['p'][..., 2]
    clay = 6.25 - 0.25 * late + 1.1 * (vn(x, z * 0.6, 26, 11) - 0.5)
    gap = cracks(x, z)
    clay = np.where((gap < 0.05) & (z < 180), clay - 0.9, clay)
    clay = np.where(sun, clay, 2.5 + 0.5 * (vn(x, z, 20, 12) - 0.5))
    w, st, cl, kd = boxes(who), boxes(stone), boxes(clay), boxes(kind)
    im, on = np.zeros((N, N, 3)), np.zeros((N, N), bool)
    owner, step = np.full((N, N), -1), np.zeros((N, N))
    for r in range(N):
        for c in range(N):
            ids, count = np.unique(w[r, c], return_counts=True)
            me = ids[np.argmax(count)]
            owner[r, c] = me
            if me < 0:
                continue
            m = w[r, c] == me
            on[r, c] = True
            if me == 0:
                step[r, c] = round(float(cl[r, c][m].mean()))
                im[r, c] = arr(ramp('ut_goblin_clay', step[r, c]))
            else:
                k2 = (kd[r, c][m] == 2).mean() > 0.5
                step[r, c] = round(float(st[r, c][m].mean()))
                im[r, c] = arr(ramp('ut_goblin_foot' if k2 else 'ut_goblin_cap', step[r, c]))
    far = np.clip((boxes(C['z']).min(-1) - 180) / 500, 0, 0.55)[..., None]        # the evening's haze
    im = np.where(on[..., None], im * (1 - far) + arr(ramp('ut_dawn', 4.6)) * far, im)
    return im, on


# ---- sky and cliff

DUSK = {True: [(0, 0.5), (6, 1.3), (12, 3.2), (20, 7.2), (63, 8)],
        False: [(0, 1.0), (12, 2.2), (25, 3.5), (29, 5.4), (34, 7.6), (63, 8)]}      # row, step of ut_dawn


def sky_stops(art):
    return [(r, ramp('ut_dawn', s)) for r, s in DUSK[art]]


CLIFF = {True: ([(0, 15), (6, 14), (9, 12), (20, 11), (22, 13), (30, 13), (33, 14), (41, 14), (43, 12), (50, 10),
                 (58, 9), (64, 9)], 23),
         False: ([(0, 31), (7, 30), (10, 29), (20, 28), (22, 30), (32, 30), (34, 31), (42, 30), (45, 29), (52, 28),
                  (56, 27), (64, 26)], 38)}


def cliff(im, art):
    """A fluted wall of grey-red rock across the valley's far side, hazed with rose, over a slope of its own rubble."""
    pts, foot = CLIFF[art]
    for x in range(N):
        top = int(round(np.interp(x, [a for a, _ in pts], [b for _, b in pts]) + 1.2 * (vn(x, 0, 2.2, 3) - 0.5)))
        flute = float(vn(x, 0, 1.5, 8))
        skirt = 3 + int(round(2.2 * float(vn(x, 0, 5, 14))))               # the rubble reaches up to here
        for y in range(top, foot + 1):
            j = y - top
            bed = float(vn(x * 0.12, y + 0.06 * x, 1.1, 9))
            st = 5.0 if j == 0 else 3.9 if bed > 0.6 else 3.2
            if j and flute < 0.36:
                st -= 1.0
            if y > foot - skirt:
                st = 4.0
            c = arr(ramp('ut_goblin_cap', st))
            im[y, x] = c * 0.62 + arr(ramp('ut_dawn', 3.4)) * 0.38


STARS = {True: [(44, 5), (12, 3)], False: [(5, 9), (59, 14)]}

# ---- the cottontail, facing right: d dark, b grey-brown, m the lighter face and back, e the eye, w the white tail

RABBIT = {
    'sit': ['....d.d..',
            '....d.d..',
            '....d.db.',
            '....bbbm.',
            '....bbebm',
            '...bbbbb.',
            '..bbbbm..',
            '.bbbbbm..',
            'wbbbbbb..',
            'wwbbbddd.'],
    'crouch': ['....dd....',
               '.....ddbb.',
               '..bbbbmbem',
               '.bbbbbbbb.',
               'wbbbbbbbb.',
               'wwdddd.dd.'],
    'push': ['.....dd...',
             '......dbb.',
             '...bbb.bem',
             '..bbbbbbb.',
             '.wbbbbbb..',
             'wwbbbb.dd.',
             '.bbb......',
             'dd........'],
    'stretch': ['.....dd....',
                '......ddbb.',
                '..bbbbbmbem',
                'wbbbbbbbbb.',
                'wwbbbbbbb..',
                '.bb....bbd.',
                'dd.......d.'],
    'land': ['....dd....',
             '.....ddbb.',
             '.bbbbmbbem',
             'bbbbbbbbb.',
             'wbbbbbbb..',
             'ww.bbdbd..',
             '....dd.d..'],
}
FUR = {'d': '#3E2C3C', 'b': '#543F4B', 'm': '#8A6A66', 'e': '#140C1C', 'w': '#FFFAF0'}
# the run, pose by pose: (sprite, column of its middle, its feet's rows below HOME, to the right?); no entry: hidden
WAY = {0: ('sit', 31, 0, 1), 1: ('sit', 31, 0, 1), 2: ('sit', 31, 0, 1), 3: ('crouch', 31, 0, 1),
       4: ('push', 33, -1, 1), 5: ('stretch', 38, -2, 1), 6: ('land', 43, -3, 1), 7: ('stretch', 49, -4, 1),
       8: ('land', 55, -5, 1),
       10: ('stretch', 51, -8, 0), 11: ('land', 45, -7, 0), 12: ('stretch', 40, -8, 0), 13: ('land', 35, -7, 0),
       14: ('sit', 31, -7, 0), 15: ('sit', 31, -7, 0), 16: ('sit', 31, -7, 0), 17: ('sit', 31, -7, 0),
       18: ('crouch', 31, -7, 0), 19: ('push', 29, -7, 0), 20: ('stretch', 24, -7, 0), 21: ('land', 18, -6, 0),
       22: ('stretch', 12, -6, 0),
       25: ('land', 13, -1, 1), 26: ('stretch', 18, -1, 1), 27: ('land', 23, 0, 1), 28: ('stretch', 27, -1, 1),
       29: ('crouch', 31, 0, 1), 30: ('sit', 31, 0, 1), 31: ('sit', 31, 0, 1)}
HOME = {True: 51, False: 57}                                    # the row of its feet where the run starts and ends
DEPTH = {True: 1.0, False: 0.62}                                # the face's floor is shallower
RUN = {art: {p: (name, x, HOME[art] + round(dy * DEPTH[art]), right) for p, (name, x, dy, right) in WAY.items()}
       for art in HOME}
PUFFS = [4, 19]                                                 # the pose of each push-off
PUFF = [[(0, 0, 0.8), (-1, 0, 0.6), (0, -1, 0.5)],
        [(-1, 0, 0.8), (0, 0, 0.6), (-2, 0, 0.5), (-1, -1, 0.75), (-2, -1, 0.5), (0, -1, 0.4)],
        [(-2, -1, 0.55), (-1, -1, 0.4), (-3, -1, 0.4), (-2, -2, 0.45), (-1, -2, 0.3), (-3, 0, 0.3)],
        [(-3, -2, 0.3), (-2, -2, 0.25), (-4, -1, 0.2)]]


def rabbit(im, L, art, p):
    z = L['z']
    for at in PUFFS:
        if 0 <= p - at < len(PUFF):
            _, x, y, right = RUN[art][at - 1]
            sg = 1 if right else -1
            for dx, dy, a in PUFF[p - at]:
                xx, yy = x + sg * (dx - 3), y + dy
                if 0 <= xx < N and depth_at(art, y + 1) < z[yy, xx] + 4:
                    im[yy, xx] += (arr('#FFF0DC') - im[yy, xx]) * a
    if p not in RUN[art]:
        return
    name, x, y, right = RUN[art][p]
    rows = RABBIT[name]
    near = depth_at(art, y + 1) - 3
    wide = len(rows[0])
    # its shadow, short, on the clay behind it as the sun sees it
    for i in range(1, 6):
        for dy in (0,) if i > 3 else (0, 1):
            xx, yy = x + wide // 2 - 3 + i, y + dy + (0 if name in ('sit', 'crouch') else 1)
            if 0 <= xx < N and yy < N and near < z[yy, xx] and L['clay'][yy, xx]:
                im[yy, xx] = np.minimum(im[yy, xx], arr(ramp('ut_goblin_clay', 4.0)))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row if right else row[::-1]):
            xx, yy = x - wide // 2 + i, y - len(rows) + 1 + j
            if ch in FUR and 0 <= xx < N and 0 <= yy < N and near < z[yy, xx]:
                im[yy, xx] = arr(FUR[ch])


def sun_at(p):
    """Which height of the sun a pose has: it sinks while the rabbit runs, holds, and eases back."""
    for i, (a, b) in enumerate([(5, 29), (8, 27), (11, 25), (14, 23)]):
        if not a <= p < b:
            return i
    return 4


_STILL = {}


def still(art):
    if art not in _STILL:
        foot = CLIFF[art][1]
        rows, steps = zip(*DUSK[art])
        near = np.exp(-((XX + 2) / 30) ** 2) * ease((YY - foot + (21 if art else 12)) / 11)     # where the sun went
        sky = colours('ut_dawn', np.interp(YY, rows, steps) + 3.2 * near)
        cliff(sky, art)
        C = cast(art)
        pics = []
        for i in range(len(SUN)):
            im, on = tones(art, C, i)
            on = on & ((YY >= CLIFF[art][1] - 1) | (boxes(C['who']).max(-1) > 0))
            pics.append(np.where(on[..., None], im, sky))
        z = np.where(boxes(C['who']).max(-1) > 0, np.median(boxes(C['z']), axis=-1), np.inf)
        z = np.where(np.median(boxes(C['who']), axis=-1) > 0, z, np.inf)
        _STILL[art] = dict(pics=pics, z=z, clay=np.median(boxes(C['who']), axis=-1) == 0)
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im = L['pics'][sun_at(p)].copy()
    for i, (x, y) in enumerate(STARS[art]):
        a = float(np.clip(min((p - 10 - 3 * i) / 7, (30 - 2 * i - p) / 6), 0, 1)) * (0.95 - 0.25 * i)
        im[y, x] += (arr('#FFF4E0') - im[y, x]) * a
    rabbit(im, L, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'valley')


if __name__ == '__main__':
    skies = {'dusk': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)} | set(FUR.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
