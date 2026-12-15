"""balmorhea-pool: Desert Spring, in the Texas series.

The picture. We stand a little above one corner of a huge, plain, concrete-edged pool on the dry plain of West Texas,
late in the afternoon. The spring water is turquoise and so clear that the bed shows: pale stones, dark green weed and
a soft net of light. A woman sits on the left edge with her feet in the water, one person swims a slow crawl, one lies
back in a white and violet ring and one stands far out, in to the shoulders. Little blue-green fish hang in loose schools
deep in the near water over faint shadows, two schools in the art version and one on the face. Cottonwoods stand past the far side, then gold grass with low scrub, a line
of blue-mauve mountains, a warm band of sky and the deep blue-violet above it.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
The swimmer crosses the pool, turns upright, swims back and turns again. The ring drifts and turns a little and comes
back. A school darts as one, turns with a brief glint, comes
back and settles, and then the other. The net of light moves slowly and with
low contrast: the centres of its cells go once round a small circle.

How it is drawn. The pool is laid out in metres (`PLAN`) and seen through one level camera: 16 rays a pixel find the
ground, the deck, the wall or the water, and a ray that meets the water bends there and goes on to the bed (`look`), so
that stones, weed and the net all lie in true perspective under the surface. Each pixel shows the one material most of
its rays meet, in half steps of that material's ramp. The far lip of the pool is drawn by hand as two clean rows. The
people, the fish, the ring's sleeper and the ladder are drawn by hand at their own size, a little larger than life. On
the face the same camera looks higher, so the pool lies below the clock and the sky behind the text stays still.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'balmorhea-pool'
FRAMES, SPEED = 48, 200
META = {"title": "Desert Spring", "category": "nature",
        "description": "A huge spring-fed pool shines turquoise in the West Texas desert at Balmorhea, with small "
                       "swimmers on top and schools of little fish over the pale stones below. #texas #swimming #pixelart"}
# the series' pair, and the highest relative luminance behind it
TEXT = ('#FFF6E0', '#FFD080')
TEXT_MAX_LUMA = 0.112

pk.register_ramps({
    # from the series' opener
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # this pool's own: water weed seen through clear water, and spring cottonwood leaves
    'tx_spring_weed': pk.make_ramp(['#0E3C58', '#12586A', '#1E7C74', '#3CA284', '#78C896', '#C0E8B0']),
    'tx_spring_leaf': pk.make_ramp(['#10283C', '#1C4A40', '#3C7440', '#7CA044', '#C4C854', '#F6EC98']),
})


# ---- helpers shared with the series

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
    return np.round(np.asarray(step, float) * per) / per


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


# ---- the place, in metres

# cam: the horizon's row, the eye's height over the deck, the focal length in pixels; left: the column where the left
# edge of the pool would vanish; corner: the panel's place of the near corner; size: the pool's length away and across
PLAN = {
    True: dict(horizon=20.0, eye=8.0, focal=66.0, left=-1.0, corner=(15, 67), size=(46.0, 33.0),
               sky=[(0, 0.8), (5, 2.0), (8, 3.6), (10.5, 5.4), (13, 7.6), (17, 9.2)]),
    False: dict(horizon=33.0, eye=6.0, focal=66.0, left=-1.0, corner=(13, 68), size=(46.0, 33.0),
                sky=[(0, 0.5), (12, 1.8), (24, 3.4), (26, 5.2), (28, 7.4), (30, 9)]),
}
DROP, DEEP, SUB = 0.7, 3.4, 4          # the wall above the water, the water's depth, samples a side in each pixel


def rect(P, X, Z):
    """Ground (across, away) to the pool's own axes: along its left edge, and along its near edge."""
    cx, f = 31.5, P['focal']
    a = np.array([P['left'] - cx, f])
    a = a / np.hypot(*a)
    b = np.array([a[1], -a[0]])
    z0 = P['eye'] * f / (P['corner'][1] - P['horizon'])
    x0 = (P['corner'][0] - cx) / f * z0
    return (X - x0) * a[0] + (Z - z0) * a[1], (X - x0) * b[0] + (Z - z0) * b[1]


def at(P, u, v, up=0.0):
    """The panel's place (column, row) of a point in the pool's axes, `up` metres over the deck."""
    cx, f = 31.5, P['focal']
    a = np.array([P['left'] - cx, f])
    a = a / np.hypot(*a)
    b = np.array([a[1], -a[0]])
    z0 = P['eye'] * f / (P['corner'][1] - P['horizon'])
    x0 = (P['corner'][0] - cx) / f * z0
    X, Z = x0 + u * a[0] + v * b[0], z0 + u * a[1] + v * b[1]
    return cx + f * X / Z, P['horizon'] + f * (P['eye'] - up) / Z


_LOOK = {}


def look(art):
    """What each of a pixel's samples sees: 0 sky, 1 ground, 2 deck, 3 pool wall, 4 water; with places in pool axes."""
    if art in _LOOK:
        return _LOOK[art]
    P = PLAN[art]
    o = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    sy, sx = np.meshgrid(o, o, indexing='ij')
    down = np.maximum((sy - P['horizon']) / P['focal'], 1e-6)
    side = (sx - 31.5) / P['focal']
    L, W = P['size']
    Z = P['eye'] / down
    u, v = rect(P, side * Z, Z)
    kind = np.where(sy < P['horizon'], 0, 1)
    out = np.maximum(np.maximum(-u, u - L), np.maximum(-v, v - W))
    kind[(kind == 1) & (out < 4.2)] = 2
    inside = (out < 0) & (kind == 2)
    Zw = (P['eye'] + DROP) / down
    uw, vw = rect(P, side * Zw, Zw)
    wet = (uw > 0) & (uw < L) & (vw > 0) & (vw < W)
    kind[inside] = 3
    kind[inside & wet] = 4
    # the ray bends at the surface and goes on to the bed
    run = np.hypot(1, side) / down
    cos = run / np.hypot(run, 1) / 1.33
    further = DEEP * cos / np.sqrt(1 - cos ** 2)
    Zb = Zw + further / np.hypot(1, side)
    ub, vb = rect(P, side * Zb, Zb)
    _LOOK[art] = dict(kind=kind, out=out, u=u, v=v, uw=uw, vw=vw, ub=ub, vb=vb, far=Zw, Z=Z, sx=sx, sy=sy)
    return _LOOK[art]


def pool_pixels(a):
    return a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)


def most(kind):
    k = pool_pixels(kind)
    n = np.stack([(k == i).sum(2) for i in range(5)])
    return n.argmax(0)


def mean(a, on, none=6.0):
    """Average over the samples of each pixel that are part of what the pixel shows."""
    a, on = pool_pixels(a), pool_pixels(on)
    n = on.sum(2)
    return np.where(n, (a * on).sum(2) / np.maximum(1, n), none)


# pale stones and weed on the bed: (along the left edge, along the near edge, half length, half width, turn)
STONES = [(5.2, 9.6, 1.5, .9, .2), (3.2, 13.6, 1.1, .8, 1.0), (8.4, 13.0, 1.0, .7, .5), (7.4, 25, 1.6, 1.1, .3),
          (13, 10, 1.8, 1.1, .4), (12, 23.5, 1.4, 1.0, .8), (21, 23, 2.4, 1.5, .1)]
WEED = [(3.6, 4.4, 1.3, 1.5, .1), (9.6, 5.0, 1.7, 2.2, .3), (17.5, 13.5, 2.4, 3.6, .1),
        (20, 18.4, 2.6, 2.4, .1), (27, 8, 3.4, 3.0, .1), (4.8, 21.6, 1.6, 2.0, .2), (14, 28, 3, 2.4, .2)]


def blob(u, v, s, rag=0.0, seed=0):
    cu, cv, a, b, t = s
    du, dv = (u - cu) * math.cos(t) + (v - cv) * math.sin(t), -(u - cu) * math.sin(t) + (v - cv) * math.cos(t)
    return np.hypot(du / a, dv / b) + rag * (vn(u, v, 0.9, seed) - 0.5)


_STILL = {}


def bed(art):
    """The still pool: ramp (0 water, 1 weed) and step for each pixel, before the light moves over it."""
    q = look(art)
    u, v, far = q['ub'], q['vb'], q['far']
    L, W = PLAN[art]['size']
    wet = q['kind'] == 4
    haze = ease((far - 14) / 30)
    s = 5.5 + 0.4 * (vn(u, v, 5.0, 3) - 0.5) * (1 - haze)
    for i, b in enumerate(STONES):
        d = blob(u, v, b, 0.3, i)
        s = np.where(d < 1, 7.6 - 0.9 * ((v - b[1]) / b[3]) * 0.6, np.where(d < 1.3, np.minimum(s, 5.4), s))
    s = np.where((u > L) | (v > W), 5.2, s)                                    # the far walls, under water
    shade = ease((1.6 - q['vw']) / 0.5)                                       # the left edge's shadow
    s = s - 1.3 * shade
    s = s + (6.5 - s) * haze * 0.85 + 0.7 * haze * (vn(u * 0.5, v * 0.5, 2.6, 15) - 0.5)
    weedy = np.zeros(u.shape)
    for i, b in enumerate(WEED):
        weedy = np.maximum(weedy, (blob(u, v, b, 0.5, 20 + i) + 0.7 * (vn(u * 0.5, v * 3.2, 1.0, 40) - 0.5) < 1))
    w = 4.4 + 3.2 * (vn(u * 0.5, v * 3.2, 1.0, 40) - 0.5) + 1.3 * haze - 0.8 * shade
    weed = mean(weedy, wet, 0.0) > 0.5
    return mean(s, wet), mean(w, wet), weed


def net(art, p):
    """The moving net of light on the bed at pose p, 0..1: the bright seams between cells whose centres each go once
    round a small circle in a loop."""
    q = look(art)
    u, v = q['ub'] / 3.0, q['vb'] / 3.0
    wet = q['kind'] == 4
    iu, iv = np.floor(u), np.floor(v)
    one, two = np.full(u.shape, 9.0), np.full(u.shape, 9.0)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b
            t = 2 * np.pi * (p / BEATS + _hash(cu, cv, 1.0))
            du = cu + 0.2 + 0.6 * _hash(cu, cv, 2.0) + 0.22 * np.cos(t) - u
            dv = cv + 0.2 + 0.6 * _hash(cu, cv, 3.0) + 0.22 * np.sin(t) - v
            d = np.hypot(du, dv)
            two = np.where(d < one, one, np.minimum(two, d))
            one = np.minimum(one, d)
    line = ease(1 - (two - one) / 0.30)
    return mean(line * ease((30 - q['far']) / 14), wet, 0.0)


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    return ys[i] + (ys[i + 1] - ys[i]) * np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)


# the mountains: (column, rows above the horizon) of two ranks
FAR = [(0, 5), (5, 6.4), (10, 5.6), (17, 3.6), (24, 4.4), (30, 3.2), (38, 3.6), (46, 4), (52, 5.4), (57, 5.8), (63, 4)]
NEAR = [(0, 1), (12, 1.4), (17, 2), (21, 3.4), (25, 2.2), (31, 2.6), (35, 4.6), (39, 6.4), (42, 5.6), (45, 7), (48, 6.8), (51, 4.6),
        (54, 2.6), (63, 2)]


def hills(im, P):
    H = P['horizon']
    for pts, base, fade in ((FAR, 3.6, 0.35), (NEAR, 2.2, 0.35)):
        up = np.round(curve(pts, XX))
        on = (YY >= H - up) & (YY < H + 1)
        ahead, behind = curve(pts, np.minimum(63, XX + 1.5)), curve(pts, np.maximum(0, XX - 1.5))
        deep = YY - (H - up)
        lean = np.sign(vn(XX + 0.9 * deep, 0 * XX, 4.0, 6) - 0.52)                  # spurs lean away from the summits
        lit = np.where(ahead - behind > 0.25, 1.5, np.where(ahead - behind < -0.6, -0.6, 0.5 * lean))
        im[on] = colours('tx_haze', whole(base + lit + fade * deep))[on]


# cottonwoods: crown clumps (across, up, radius, brighter by) about the foot
TREES = {
    'wide': [(-5, 5, 2.8, -1), (0, 5, 3.2, -1.2), (5, 5, 2.8, -1.4), (-6, 8, 2.8, 0), (-2, 9, 3.2, 0), (3, 8.6, 3.2, -.4),
             (7, 7, 2.4, -.6), (-3, 12, 2.6, .6), (1.6, 12.4, 2.4, .4), (-6.4, 10, 1.8, .8), (-1, 7, 1.8, .8),
             (4.4, 10.6, 1.8, .5)],
    'tall': [(-2, 4.6, 2.2, -1), (2, 5, 2.4, -1.4), (-3, 8, 2.4, 0), (1, 8.4, 2.6, -.4), (3, 10.6, 1.8, -.5),
             (-1.4, 11.6, 2.2, .5), (-.6, 14, 1.6, .6)],
    'small': [(-1.6, 2.6, 1.6, -.6), (1.4, 2.8, 1.7, -1.2), (-.6, 4.8, 1.7, .4)],
}


def tree(im, kind, x, foot, z, seed):
    """A cottonwood: a short pale trunk under ragged overlapping clumps of leaves lit from the left."""
    blobs = TREES[kind]
    for j in range(int(round(5 * z))):
        for i in range(2 if z > 0.75 else 1):
            dot(im, int(x) + i, int(foot) - j, ramp('tx_wood', 6.2 - 2.6 * i))
    for i, (dx, up, r, more) in enumerate(blobs):
        ux, uy = XX - x - dx * z, YY - foot + up * z
        g = _hash(XX, YY, seed + i % 5)
        on = np.hypot(ux, uy * 1.2) < r * z * (0.86 + 0.34 * g)
        tone = 4.6 + more - 1.9 * (0.8 * ux + 0.6 * uy) / (r * z) + 0.8 * (g - 0.5) - 0.12 * (XX - x)
        im[on] = colours('tx_spring_leaf', whole(np.clip(tone, 0.5, 8.5)))[on]


SCENE = {
    True: dict(trees=[('tall', 10.4, 27, .8, 3), ('wide', 3, 28, .9, 1), ('small', 24, 25, .8, 5), ('small', 29, 25, .6, 8),
                      ('tall', 54, 28, .7, 4), ('wide', 60, 30, .9, 2)],
               scrub=[(15, 23), (20, 22), (35, 23), (40, 25), (46, 24), (33, 21), (44, 21), (17, 26), (50, 26)]),
    False: dict(trees=[('tall', 10.4, 39, .7, 3), ('wide', 3.4, 40, .78, 1), ('small', 24, 37, .75, 5),
                       ('small', 29, 37, .55, 8), ('tall', 54, 39, .6, 4), ('wide', 60, 41, .78, 2)],
                scrub=[(16, 36), (20, 35), (35, 36), (40, 37), (46, 36), (33, 34), (44, 34), (50, 38)]),
}


def edge_row(P, x, side):
    """The row where a far side of the pool crosses column x: side 'end' or 'right'."""
    L, W = P['size']
    best = None
    for i in range(1200):
        t = i / 1199
        c, r = at(P, L, t * W) if side == 'end' else at(P, t * L, W)
        if best is None or abs(c - x) < best[0]:
            best = (abs(c - x), r)
    return best[1] if best[0] < 0.6 else None


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, q = PLAN[art], look(art)
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im[:] = colours('tx_sky', whole(s, 4))
    k = most(q['kind'])
    hills(im, P)
    H = P['horizon']
    g = q['kind'] == 1
    d = 5.6 + 2.0 * (vn(XX + 2.2 * YY, 2.6 * YY, 9, 4) - 0.5) + 1.3 * ease((H + 4 - YY) / 4)
    im[k == 1] = colours('tx_grass', whole(d))[k == 1]
    for i, (x, y) in enumerate(SCENE[art]['scrub']):
        w = 2 + (i % 3 == 0)
        for j in range(w):
            dot(im, x + j, y, ramp('tx_oak', 7.0 - 1.4 * j))
        for j in range(w + 1):
            dot(im, x + w + j, y, ramp('tx_grass', 3.6))
        if w == 3:
            dot(im, x + 1, y - 1, ramp('tx_oak', 7.6))
    g = q['kind'] == 2
    d = np.where(q['out'] < 0.8, 8.7, 7.0 + 0.0 * q['u'])
    d = mean(d, g)
    d = np.where(d > 7.9, 8.7, 7.0 - 0.8 * (vn(XX + 2 * YY, YY - 0.4 * XX, 13, 6) > 0.55))
    im[k == 2] = colours('tx_limestone', d)[k == 2]
    im[k == 3] = colours('tx_water', 6.5 + 0 * XX)[k == 3]
    k = np.where(k == 3, 4, k)
    mirror = np.zeros((N, N))
    L, W = P['size']
    corner = at(P, L, W)[0]
    for x in range(N):                                                    # the far sides: a pale lip over a shaded wall
        r = edge_row(P, x, 'end' if x < corner else 'right')
        if r is None or k[min(63, int(r) + 2), x] != 4:
            continue
        r = int(round(r))
        im[r - 1, x] = arr(ramp('tx_limestone', 8.6))
        im[r, x] = arr(ramp('tx_limestone', 5.2 if x < corner else 6.2))
        k[r - 1:r + 1, x] = 2
        for y in range(r - 3, r - 1):
            if k[y, x] in (2, 4):
                im[y, x] = arr(ramp('tx_grass', 6.4))
                k[y, x] = 1
    for kind, x, foot, z, _ in SCENE[art]['trees']:                        # the trees' dark broken mirror
        for i in range(3):
            row = int(foot) + 4 + i + (kind == 'wide')
            for c in range(N):
                if abs(c - x) < (7 * z if kind == 'wide' else 3 * z) - i and row < N and k[row, c] == 4 and (c + i) % 5:
                    mirror[row, c] = 1.2 - 0.3 * i
    for t in SCENE[art]['trees']:
        tree(im, *t)
    s, w, weed = bed(art)
    _STILL[art] = (im, k, (s - mirror, w, weed))
    return _STILL[art]


# ---- the people and the fish, drawn by hand

INK = {'h': '#2E1B30', 'H': '#7A4030', 's': '#E3A070', 'S': '#FFCB98', 'd': '#A8664E', 'r': '#F2543F', 'R': '#FF8A66',
       'n': '#28307E', 'N': '#4354B4', 'm': '#B23A86', 'M': '#E069A6', 'w': '#EFFBEA', 'b': '#7A4436', 'B': '#A86244',
       'y': '#FFC22E', 'Y': '#FFE27A', 'k': '#16485E'}
CRAWL = {
    'reach': ['..............',
              '..........hh..',
              'ss.nnRRRRShhSS',
              '.ssnnrrrrss...',
              '.k.kkkkkkk....'],
    'pull': ['..............',
             '..........hh..',
             'ss.nnRRRRShh..',
             '.ssnnrrrrss...',
             '.k.kkkkSSk....'],
    'lift': ['.......S......',
             '......SS..hh..',
             'ss.nnRRRRShh..',
             '.ssnnrrrrss...',
             '.k.kkkkkkk....'],
    'over': ['........SSS...',
             '.......SS.hhS.',
             'ss.nnRRRRShh..',
             '.ssnnrrrrss...',
             '.k.kkkkkkk....'],
}
UPRIGHT = ['.hh.', '.hS.', 'RrrS', 'SrrS', 'kkkk']


def sprite(im, rows, x0, y0, flip=False, ink=INK, wet=('k',), strength=1.0):
    for j, row in enumerate(rows):
        if flip:
            row = row[::-1]
        for i, ch in enumerate(row):
            if ch in ink:
                dot(im, x0 + i, y0 + j, ink[ch], 0.45 if ch in wet else strength)


SWIM = {True: (13, 43, 22), False: (14, 48, 18)}     # where it starts, and how far it goes


def swimmer(im, art, p):
    """Across and back once a loop, with a slow crawl of four poses a stroke."""
    x, y, span = SWIM[art]
    strokes = ('reach', 'pull', 'lift', 'over')
    if p <= 13:
        step, right = max(0, p - 2), True
    elif p <= 16:
        step, right = 11, None
    elif p <= 29:
        step, right = 11 - min(11, p - 17), False
    else:
        step, right = 0, None
    x += int(round(span * step / 11))
    if right is None:
        sprite(im, UPRIGHT, x + 5, y - 1, p in (15, 16, 30))
        return
    i = p if right else p + 1
    sprite(im, CRAWL[strokes[i % 4]], x, y, not right)
    for a, b, c in ((-2, 2, .55), (-3, 3, .4), (-5, 2, .3), (-6, 3, .25)):              # a thin wake
        if 2 < p < 15 or 17 < p < 30:
            dot(im, x + a if right else x + 13 - a, y + b, INK['w'], c)


# the floater, lying back with knees over the rim: three headings as the ring turns
FLOATER = [['.hh..........',
            '.hhBy........',
            '..ByYYyy.BB..',
            '.BBdyyyyBBBB.',
            '.......bb..BB'],
           ['...hh........',
            '...hhB.......',
            '..BByYYy.....',
            '.BB.dyyyBBB..',
            '.......bB.BB.'],
           ['.....hh......',
            '....BhhB.....',
            '...BByYYBB...',
            '.....yyyy.B..',
            '.....bBBBB...',
            '......b..BB..']]
VIOLET = ('#6A54B8', '#7E62D6', '#A88CEC')
WHITE = ('#C4BEDC', '#F0E8E4', '#FFFBEE')


def ring(im, art, p):
    """A white and violet ring with a person lying back in it, turning a little and drifting a little, and back."""
    cx, cy = {True: (48, 36), False: (48, 46)}[art]
    u = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    cx += int(round(3 * u))
    pose = int(round(2 * u))
    ux, uy = XX - cx, (YY - cy) * 1.75
    r = np.hypot(ux, uy)
    shadow = (np.hypot(ux - 2, uy - 4.6) < 6.4) & (r >= 6.7)
    im[shadow] = im[shadow] * np.array([.50, .72, .84])
    ang = (np.arctan2(uy, ux) + 0.35 + 0.5 * pose) % (2 * math.pi / 3)
    tone = np.where(uy > 3.2, 0, np.where(0.6 * ux + uy < -2, 2, 1))
    for i in range(3):
        on = (r < 6.7) & (r >= 2.9) & (tone == i)
        im[on] = arr(WHITE[i])
        im[on & (ang < 0.62)] = arr(VIOLET[i])
    im[r < 2.9] = arr(ramp('tx_water', 4.4))
    sprite(im, FLOATER[pose], cx - 6, cy - 3)


# one more, far off, standing in the water to the shoulders
WADER = [['.HH.', '.Hs.', 'sYYs'], ['.HH.', '.Hs.', '.YY.']]


def wader(im, art, p):
    x, y = {True: (23, 32), False: (23, 43)}[art]
    sprite(im, WADER[1 if p % 16 in (3, 4, 5, 10, 11, 12) else 0], x, y)
    for i in range(4):
        dot(im, x + i, y + 3, ramp('tx_water', 4.6), 0.7)


SITTER = [['..hh..',
           '.hhb..',
           '..bb..',
           '.MmB..',
           '.MmmB.',
           '.Bmm..',
           'B.BBBB',
           '....bB',
           '.....B',
           '.....b'],
          ['..hh..',
           '.hhb..',
           '..bb..',
           '.MmB..',
           '.MmmB.',
           '.Bmm..',
           'B.BBBB',
           '....Bb',
           '....B.',
           '....b.']]
SEAT = {True: (5, 41), False: (5, 49)}


def sitter(im, art, p):
    x, y = SEAT[art]
    sprite(im, SITTER[1 if p % 16 in (5, 6, 9, 10) else 0], x, y)


# the fish, seen through the water: a small body that tapers to a raised, lighter tail. This one heads away to the
# right; turned half round, the same drawing heads back
FISH = {'D': '#125A7C', 'd': '#176688', 'g': '#FFEFB8', 'G': '#E6BE6C'}
AWAY = ['d.DD',
        '.DDD']
TURN = ['.DD',
        '.d.']
GLINT = ['.gG',
         '.d.']
# each school is one loose teardrop. where, the places of its fish, how late it goes, the dart (across, down), the way
# it heads first, and which of its fish catch the light as they turn
SCHOOLS = {
    True: [((20, 50), [(9, 0), (4, 1), (10, 3), (0, 4), (5, 5), (2, 8)], 0, (5, -1), 1, (1, 4)),
           ((42, 49), [(6, 0), (1, 1), (7, 3), (2, 4), (0, 7)], 13, (-3, 1), -1, (3,))],
    False: [((23, 55), [(11, 0), (6, 2), (13, 3), (0, 2), (8, 5), (2, 5)], 0, (8, -1), 1, (1, 4))],
}
# how far along its dart the school is, and its heading (1 as at first, 0 turning, -1 going back), from its own start
ROUTE = ([(0, 1)] * 5 + [(.2, 1), (.6, 1), (.9, 1), (1, 1), (1, 0), (1, 0), (1, -1), (.8, -1), (.4, -1), (.1, -1), (0, -1),
                         (0, 0), (0, 0)])
ROUTE = ROUTE + [(0, 1)] * (BEATS - len(ROUTE))


def shoal(art, p):
    """Every fish at pose p: (column, row, drawing)."""
    out = []
    for (x, y), places, late, (across, down), first, bright in SCHOOLS[art]:
        far, way = ROUTE[(p - late) % BEATS]
        for i, (a, b) in enumerate(places):
            rows = AWAY if way * first > 0 else [r[::-1] for r in AWAY[::-1]] if way else GLINT if i in bright else TURN
            out.append((x + a + int(round(far * across)), y + b + int(round(far * down)), rows))
    return out


def fish(im, k, art, p):
    """The schools, each darting as one, turning with a brief glint and settling, over faint shadows on the bed."""
    here = shoal(art, p)
    shade = np.zeros((N, N), bool)
    for x, y, rows in here:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i + 2 < N and 0 <= y + j + 2 < N:
                    shade[y + j + 2, x + i + 2] = True
    shade &= k == 4
    im[shade] = im[shade] * np.array([.84, .91, .94])
    for x, y, rows in here:
        sprite(im, rows, x, y, False, FISH, ())


def ladder(im, art):
    """Two bent steel rails that rise from the near edge and go down into the water."""
    x, y = {True: (55, 47), False: (55, 52)}[art]
    for i, up in ((0, 0), (5, 1)):
        for dx, dy, t in ((3, 1, 6.4), (3, 2, 5.6), (3, 3, 4.6), (1, 0, 9.6), (2, 0, 9.0), (0, 1, 9.0), (0, 2, 8.0),
                          (0, 3, 7.0), (0, 4, 6.0), (0, 5, 5.0), (0, 6, 4.0), (0, 7, 3.4)):
            dot(im, x + i + dx, y - up + dy, ramp('tx_limestone', t))


def frame_at(p, art):
    ground, k, (s, w, weed) = still(art)
    im = ground.copy()
    n = net(art, p)
    wet = k == 4
    im[wet] = colours('tx_water', whole(s + 1.6 * n, 2))[wet]
    on = wet & weed
    im[on] = colours('tx_spring_weed', whole(w + 1.3 * n, 2))[on]
    fish(im, k, art, p)
    wader(im, art, p)
    ring(im, art, p)
    swimmer(im, art, p)
    sitter(im, art, p)
    ladder(im, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'pool')


if __name__ == '__main__':
    behind = {hexc(c) for c in film(False)[:, 5:24, 18:45].reshape(-1, 3)}       # every pixel the clock and date can meet
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT for c in behind) >= 4.5
    assert max(1.05 / pk.contrast((255, 255, 255), rgb(c)) - 0.05 for c in behind) <= TEXT_MAX_LUMA
    skies = {'late afternoon': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = sorted({hexc(c) for c in film(False)[0, 0:28, 40]}) + [INK[c] for c in 'rRyMm'] + [FISH['D'], FISH['g']]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
