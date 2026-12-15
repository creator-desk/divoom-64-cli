"""mangrove-tunnel: Mangrove Tunnel, a design of the Florida series.

The picture. Late morning in a mangrove creek, looking along it from just above the water. Red mangroves stand on both
sides on their prop roots, which spring from the trunks, arch over and come down steeply into the creek, rust red and
lit along the side that faces the light; the trunks lean in and their branches meet overhead. Leaves close the roof:
blue-green in the shade, fresh green where the sun gets in, and glowing yellow-green round the far end, where the sun
comes through them. There the tunnel opens, through a ragged gap to the right of the middle, on a pale sky, a low far
island and bright turquoise water. The creek itself is calm and dark, tannin olive to teal, with the tunnel's light
lying down it and flat dapples of sun where the roof has gaps. A coral kayak, small, seen from behind and a little to
one side, carries a paddler in a yellow vest toward the light. A green heron sits hunched on a near root at the right:
a dark cap and bill, a chestnut neck, a blue-green back. No signs, no lettering.

Something alive. The kayak glides up the creek in clean steps, its paddle dipping on alternate sides, a thin wake
behind it; the dapples drift and swell slowly; a breath of wind passes light over the leaves; a fish turns under the
surface and leaves one ring; the heron leans out over the water and settles back.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses in 16 beats. Frame 0: the kayak in the middle distance, the heron
hunched. The kayak goes on up the creek, smaller with each beat (T), until it is lost in the light of the
open water; the creek is quiet, the fish leaves its ring (`ripple`) and the heron leans out (`heron`); then a kayak
comes in at the front and glides up to where frame 0 has it. The kayak moves once a beat and is drawn afresh at each of
its sizes, always at the same heading.

The set. The sky, the aqua water and the text pair are the Florida series' (manatee_spring.py). This picture adds
fl_mangrove_leaf, fl_mangrove_root, fl_mangrove_creek, fl_mangrove_heron and fl_mangrove_kayak.

The face. The clock and the date sit on the still, evenly shaded leaves of the roof; the tunnel's end lies below them,
and all that moves is in the creek, or in the leaves of the side columns. The art version raises the opening, so that
the branches meet above it and the creek fills the lower half.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'mangrove-tunnel'
FRAMES, SPEED = 48, 200
META = {"title": "Mangrove Tunnel", "category": "nature",
        "description": "A coral kayak glides through a tunnel of arching mangrove roots toward bright turquoise "
                       "water, sunlight dappling the creek, a small green heron on a root. #florida #kayak #pixelart"}
# the Florida series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' sky and aqua (manatee_spring.py), for the open water at the tunnel's end
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
    # red mangrove leaves: blue-green shade, a waxy mid green, the yellow-green of leaves with the sun through them
    'fl_mangrove_leaf': pk.make_ramp(['#08221E', '#103A2C', '#1A5236', '#2A6C3C', '#4A8C3E', '#86B644', '#C4DA5C',
                                      '#F0F2A0']),
    # prop roots and trunks: a wet red-brown, rust, a sunlit tan
    'fl_mangrove_root': pk.make_ramp(['#24120E', '#46241A', '#6E3C28', '#96583A', '#BE8052', '#E2B27C', '#FADCAE']),
    # the creek under the trees: tannin olive in the shade, dark teal, teal, a pale sunlit jade
    'fl_mangrove_creek': pk.make_ramp(['#0C2A24', '#134038', '#1A5A50', '#22786C', '#36988A', '#66BCA4', '#AEDFBE',
                                       '#F8F4C0']),
    # the green heron: a near-black green cap, a blue-green back, a chestnut neck
    'fl_mangrove_heron': pk.make_ramp(['#0E1E26', '#17363C', '#235450', '#3A7468', '#6E9E8C']),
    # the kayak's coral hull
    'fl_mangrove_kayak': pk.make_ramp(['#6E1E2A', '#B03A38', '#EC5C48', '#FF8A6C', '#FFC4A4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop, 16 beats


# ---- noise and arrays


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return r[i] + (r[i + 1] - r[i]) * (s - i)[..., None]


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


# ---- the layout of each version

# wl: the far waterline's row. gap: the opening's outline, hand-placed and lopsided, down to the waterline.
# trees: (trunk x at the foot, foot row, scale, haze 0..1, the trunk's bend and tip, roots), back to front;
# roots: (reach, height on the trunk), in px, + to the right. path: the kayak's way, from the front to the bend.
LAY = {
    True: dict(
        wl=34,
        gap=[(31, 35), (30, 29), (33, 26), (32, 21), (36, 18), (39, 19), (42, 15), (46, 17), (47, 21), (51, 24),
             (50, 29), (52, 35)],
        trees=[
            (28, 36, 0.5, 0.62, (28, 20), (33, 14), [(-5, 8), (4, 6), (-2, 5)]),
            (54, 36, 0.5, 0.62, (54, 20), (48, 13), [(-4, 7), (4, 8), (2, 4)]),
            (21, 40, 0.8, 0.34, (21, 14), (36, 9), [(-8, 13), (7, 11), (4, 7), (-4, 8)]),
            (59, 41, 0.9, 0.30, (59, 14), (45, 8), [(-5, 8), (5, 13)]),
            (11, 47, 1.3, 0.10, (12, 10), (31, 2), [(-12, 18), (11, 16), (7, 10), (-6, 11), (3, 6)]),
            (64, 53, 1.9, 0.0, (63, 8), (46, -2), [(-18, 26), (-10, 16), (-5, 9)]),
            (0, 60, 2.2, 0.0, (1, 14), (14, -3), [(17, 25), (11, 17), (5, 10)]),
        ],
        heron=(45, 31), ring=(38, 52),
        path=((20.0, 74.0), (42.0, 34.6))),
    False: dict(
        wl=41,
        gap=[(30, 42), (29, 37), (32, 34), (31, 31), (35, 29), (39, 30), (42, 28), (46, 29), (48, 32), (51, 34),
             (50, 38), (52, 42)],
        trees=[
            (27, 43, 0.5, 0.62, (27, 31), (32, 26), [(-5, 7), (4, 6), (-2, 4)]),
            (54, 43, 0.5, 0.62, (54, 31), (48, 26), [(-4, 6), (4, 7), (2, 4)]),
            (19, 46, 0.8, 0.34, (19, 28), (29, 22), [(-8, 12), (7, 10), (4, 6), (-4, 7)]),
            (60, 47, 0.9, 0.30, (60, 28), (51, 20), [(-5, 7), (5, 12)]),
            (8, 51, 1.3, 0.10, (7, 22), (16, 1), [(-10, 17), (11, 15), (7, 9), (-5, 10), (3, 5)]),
            (64, 57, 1.8, 0.0, (62, 20), (55, -3), [(-18, 23), (-10, 14), (-5, 8)]),
            (0, 63, 2.1, 0.0, (0, 24), (5, -3), [(16, 22), (10, 15), (5, 9)]),
        ],
        heron=(45, 38), ring=(39, 56),
        path=((20.0, 74.0), (42.0, 41.6))),
}


def inside(poly, px, py):
    hit = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def gap_cover(art, ss=4):
    poly = LAY[art]['gap']
    out = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            out[y, x] = sum(inside(poly, x + (i + .5) / ss, y + (j + .5) / ss)
                            for i in range(ss) for j in range(ss)) / ss / ss
    return out


def gap_distance(cov):
    ys, xs = np.where(cov > 0.5)
    d = np.full((N, N), 99.0)
    for y in range(N):
        for x in range(N):
            d[y, x] = np.sqrt(((xs - x) ** 2 + (ys - y) ** 2).min())
    return d


# ---- the still picture: the opening, the leaves, the trees


def opening(art):
    """Beyond the tunnel: a pale morning sky, a low far island of mangroves, and open turquoise water."""
    wl = LAY[art]['wl']
    top = min(y for _, y in LAY[art]['gap'])
    im = np.zeros((N, N, 3))
    for y in range(N):
        t = min(1.0, max(0.0, (y - top) / max(1, wl - 6 - top)))
        im[y] = arr(ramp('fl_sky', 6.6 + 3.0 * t))
    for x in range(N):
        h = 0.6 + 2.4 * smoothstep((x - 33) / 9.0) * (0.55 + 0.45 * float(vn(x, 0, 2.6, 5)))
        for y in range(wl - 8, wl - 3):
            if wl - 4 - y < h:
                im[y, x] = arr(mix(ramp('fl_mangrove_leaf', 5.4), ramp('fl_sky', 7.5), 0.45))
        for y in range(wl - 3, wl + 1):
            im[y, x] = arr(ramp('fl_aqua', 6.4 + 0.7 * (y - wl + 3)))
    return im


def leaves(im, art, dist):
    """The canopy: overlapping sprays of small pointed leaves. Those round the opening glow with the sun coming
    through them; overhead they are in a soft green shade, with sunlit sprays where the sun gets in."""
    wl = LAY[art]['wl']
    glow = np.exp(-np.maximum(dist - 1, 0) / 5.0)
    sun = sstep((vn(XX, YY, 11.0, 21 if art else 29) - (0.56 if art else 0.40)) / 0.2)
    if not art:                                  # behind the clock and date the shade is even
        calm = sstep((np.minimum(np.minimum(XX - 7, 57 - XX), 30 - YY)) / 4.0)
        sun = sun * (1 - calm)
    else:
        calm = np.zeros((N, N))
    base = 3.0 + 0.75 * calm + 3.8 * glow + 2.8 * sun
    low = sstep((YY - (wl - 13)) / 12.0)         # the shade under the trees, at the water
    base = base - 1.7 * low * (1 - glow)
    field = base - 0.9 + 0.8 * (vn(XX, YY, 3.0, 22) - 0.5)
    im[:] = ramp_img('fl_mangrove_leaf', field)
    rnd = np.random.RandomState(23)
    spots = [(rnd.uniform(-2, 66), rnd.uniform(-2, wl)) for _ in range(330)]
    spots.sort(key=lambda s: s[1])
    for cx, cy in spots:
        ix, iy = int(min(63, max(0, cx))), int(min(63, max(0, cy)))
        s = base[iy, ix] + rnd.uniform(-0.7, 1.0) * (1 - 0.55 * calm[iy, ix])
        way = rnd.choice((-1, 1))
        for dx, dy, ds in ((0, 0, 0.6), (way, 0, 0.5), (2 * way, 1, 0.1), (-way, 1, -0.3), (0, 1, -0.9),
                           (way, 1, -0.8)):
            put(im, int(cx) + dx, int(cy) + dy, ramp('fl_mangrove_leaf', s + ds * (1 - 0.5 * calm[iy, ix])))


def stroke(im, mask, pts, w0, w1, haze, lit, dark=0.0):
    """A root or trunk along dense points, w0 to w1 px half-wide, lit along the side `lit` points to."""
    n = len(pts)
    best = {}
    for i, (px, py) in enumerate(pts):
        w = w0 + (w1 - w0) * i / (n - 1)
        for y in range(int(py - w - 1), int(py + w + 2)):
            for x in range(int(px - w - 1), int(px + w + 2)):
                if 0 <= x < N and 0 <= y < N:
                    dx, dy = x + .5 - px, y + .5 - py
                    d = math.hypot(dx, dy)
                    c = w + 0.5 - d
                    if c > 0 and (x, y) not in best or (x, y) in best and c > best[(x, y)][0]:
                        best[(x, y)] = (c, (dx * lit[0] + dy * lit[1]) / max(w, 0.5), i / n)
    for (x, y), (c, side, u) in best.items():
        a = 1.0 if c > 0.5 else (c * 1.2 if c > 0.22 else 0.0)
        s = 3.9 + 2.5 * max(-1, min(1, side)) - dark + 0.7 * (float(vn(x, y, 2.5, 31)) - 0.5)
        col = mix(ramp('fl_mangrove_root', s), ramp('fl_mangrove_leaf', 6.2), 0.75 * haze)
        put(im, x, y, col, a)
        mask[y, x] = max(mask[y, x], a)


def arch(x0, y0, x1, y1, n=60):
    """A prop root: out from the trunk, over, and steeply down into the water."""
    out = []
    for i in range(n + 1):
        t = i / n * math.pi / 2
        out.append((x0 + (x1 - x0) * math.sin(t) ** 1.15, y0 + (y1 - y0) * (1 - math.cos(t)) ** 0.95))
    return out


def trees(im, mask, art, which=slice(None)):
    for tx, foot, sc, haze, (cx, cy), (ex, ey), roots in LAY[art]['trees'][which]:
        right = tx > 41
        lit = (-0.75, -0.66) if right else (0.75, -0.66)       # the light comes from the opening and above
        # the trunk: it starts at its roots, not at the water, rises and arches over the creek into the leaves
        hi = max(h for _, h in roots)
        y0 = foot - hi * 0.45
        pts = []
        for i in range(160):
            u = i / 159
            pts.append(((1 - u) ** 2 * tx + 2 * u * (1 - u) * cx + u * u * ex,
                        (1 - u) ** 2 * y0 + 2 * u * (1 - u) * cy + u * u * ey))
        stroke(im, mask, pts, 0.75 * sc + 0.1, 0.40 * sc + 0.15, haze, lit, 0.3)
        for reach, h in sorted(roots, key=lambda r: -abs(r[0])):
            end = foot + (0.18 * abs(reach) if sc > 1 else 0)
            stroke(im, mask, arch(tx, foot - h, tx + reach, end), 0.42 * sc + 0.12, 0.28 * sc + 0.12, haze, lit,
                   0.0 if abs(reach) > 6 else 0.8)


def sprays(im, art, dist, count, seed):
    """Sprays of leaves hanging in front of the branches, so that they come and go overhead."""
    rnd = np.random.RandomState(seed)
    wl = LAY[art]['wl']
    for _ in range(count):
        cx, cy = rnd.uniform(0, 64), rnd.uniform(0, wl - 14)
        if not art and 9 < cx < 55 and cy > 25:
            continue
        if dist[int(cy), int(min(63, cx))] < 2 or (cx < 4 or cx > 60) and cy > 12:
            continue
        still_zone = not art and 9 <= cx <= 55
        near = math.exp(-dist[int(cy), int(min(63, cx))] / 6.0)
        s = (2.9 if still_zone else rnd.choice((3.2, 4.2, 5.4))) + 2.6 * near
        way = rnd.choice((-1, 1))
        for dx, dy, ds in ((0, 0, 0.8), (way, 0, 0.6), (2 * way, 1, 0.2), (-way, 1, -0.2), (0, 1, -0.7),
                           (way, 1, -0.5)):
            put(im, int(cx) + dx, int(cy) + dy, ramp('fl_mangrove_leaf', s + ds * (0.5 if still_zone else 1)))


def shafts(im, art):
    """Two soft shafts of sun slanting down from the gaps overhead to the creek."""
    if not art:
        return im
    for x0, w, a in ((10.0, 1.7, 0.26), (17.0, 1.1, 0.20)):
        c = np.exp(-((XX - x0 - 0.42 * YY) / w) ** 2)
        c = c * sstep((YY - 5) / 8.0) * (1 - sstep((YY - 36) / 12.0))
        im = im + (arr('#DCF08C') - im) * (a * c)[..., None]
    return im


def shaded(im):
    """Behind the clock and date no leaf is brighter than the text pair can stand on: the light round the opening
    fades in below the date."""
    lin = np.where(im / 255 <= 0.04045, im / 255 / 12.92, ((im / 255 + 0.055) / 1.055) ** 2.4)
    lum = lin @ np.array([0.2126, 0.7152, 0.0722])
    beside = np.maximum(np.maximum(13 - XX, XX - 49), 0)
    cap = 0.094 + 0.05 * np.maximum(YY - 24, 0) ** 1.5 + 0.03 * beside
    return im * (np.minimum(1.0, cap / np.maximum(lum, 1e-4)) ** (1 / 2.2))[..., None]


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    wl = LAY[art]['wl']
    cov = gap_cover(art)
    dist = gap_distance(cov)
    back = np.zeros((N, N, 3))
    leaves(back, art, dist)
    back += (opening(art) - back) * cov[..., None]
    front = back.copy()
    mask = np.zeros((N, N))
    trees(front, mask, art, slice(0, 4))
    sprays(front, art, dist, 80, 51)
    trees(front, mask, art, slice(4, None))
    sprays(front, art, dist, 20, 52)
    front += (opening(art) - front) * (cov * (mask < 0.1))[..., None]
    front += (shafts(front, art) - front) * (1 - cov)[..., None]
    if not art:
        front = shaded(front)
    mask[:wl + 1] = 1.0
    mask[YY > 64] = 0
    _STILL[art] = dict(back=back, front=front, mask=mask, dist=dist, cov=cov)
    return _STILL[art]


# ---- the creek


def dapples(art):
    """Where the sun comes through: flat patches of light on the creek, larger toward us. (x, y, rx, ry, phase)"""
    wl = LAY[art]['wl']
    spots = [(0.10, 35, 3), (0.16, 43, 3), (0.24, 30, 4), (0.30, 47, 4), (0.36, 37, 4), (0.45, 26, 5), (0.50, 45, 5),
             (0.58, 34, 5), (0.66, 25, 5), (0.70, 48, 6), (0.76, 30, 6), (0.86, 41, 7), (0.92, 27, 6), (0.97, 42, 6)]
    return [(x, wl + v * (63 - wl), r * 0.8, 0.6 + 1.3 * v, (i * 0.381) % 1) for i, (v, x, r) in enumerate(spots)]


def creek(art, p):
    L = LAY[art]
    wl = L['wl']
    v = np.clip((YY - wl) / (63 - wl), 0, 1)
    sq = 0.6 + 1.2 * v
    # still bars of ripple, and the tunnel's light lying down the creek
    bars = vn(XX / sq, (YY - wl) / (0.35 + 0.5 * v), 3.2, 41)
    cx = 41 - 8 * v
    path = np.exp(-((XX - cx) / (7 + 9 * v)) ** 2) * (1 - 0.62 * v)
    s = 2.9 + 1.3 * (bars - 0.5) + 4.6 * path * (0.6 + 0.6 * bars)
    # shade under the roots at either side
    s -= 1.1 * sstep((np.abs(XX - 36) - 13 - 10 * v) / 10.0)
    slow = 2 * math.pi * p / BEATS
    s += 0.5 * np.sin(2 * math.pi * ((YY - wl) / (4 + 7 * v) + 0.10 * XX / sq) - 2 * slow) * (0.3 + 0.7 * path)
    light = np.zeros((N, N))
    for x, y, rx, ry, ph in dapples(art):
        dx = 1.3 * math.sin(slow + 2 * math.pi * ph)
        power = 0.80 + 0.20 * math.cos(slow + 5 * ph)
        edge = 0.55 * (vn(XX - dx, YY * 2.2, 2.4, 43) - 0.5)
        r = np.hypot((XX + .5 - x - dx) / rx, (YY + .5 - y) / ry) + edge
        light = np.maximum(light, power * sstep((1.15 - r) / 0.5))
    s = s + (9.7 - s) * 0.88 * light
    return ramp_img('fl_mangrove_creek', np.round(s * 3) / 3)


def mirror(im, art, p):
    """The roots' reflections: short dark broken bars under each, slid sideways a little row pair by row pair."""
    wl = LAY[art]['wl']
    for tx, foot, sc, haze, _, _, roots in LAY[art]['trees']:
        for reach, h in roots:
            x = tx + reach
            y0 = foot + (0.18 * abs(reach) if sc > 1 else 0)
            for q in range(int(2 + 3.2 * sc)):
                y = int(round(y0)) + q
                off = int(round(0.8 * math.sin(q * 1.9 + x) + (0.5 if q > 2 else 0) * math.sin(
                    2 * math.pi * p / BEATS + q // 2)))
                a = 0.62 * (1 - q / (3 + 3.4 * sc))
                if y > wl:
                    put(im, int(round(x)) + off, y, ramp('fl_mangrove_root', 1.6 + haze * 2), a)
                    if sc > 1.5:
                        put(im, int(round(x)) + off + 1, y, ramp('fl_mangrove_root', 1.6), a * 0.8)


# ---- the kayak


# its way up the creek by beat (16 a loop): frame 0 in the middle distance, smaller and smaller, lost in the light of
# the open water, quiet, and in again at the front
T = [0.52, 0.61, 0.70, 0.79, 0.88, 0.96, 1.0, 1.0, None, None, None, 0.095, 0.18, 0.265, 0.35, 0.435]
# the last two beats, out on the bright water: a few pixels, paling into the glare
FAR = {6: ((0, -2, '#3A2420'), (0, -1, '#E8B040'), (-1, 0, '#EC5C48'), (0, 0, '#EC5C48'), (1, 0, '#FF8A6C')),
       7: ((0, -1, '#E0A070'), (0, 0, '#F09A84'), (1, 0, '#FFB49A'))}


def kayak_at(art, p):
    """(x, y, size, which side the paddle dips) at pose p, or None. It moves once a beat, on its second frame."""
    j = ((p - 1) // 2) % 16
    t = T[j]
    if t is None:
        return None
    (x0, y0), (x1, y1) = LAY[art]['path']
    wl = LAY[art]['wl']
    u = 1 - (1 - t) ** 1.35
    y = y0 + (y1 - y0) * u
    x = x0 + (x1 - x0) * (1 - (1 - t) ** 1.1)
    size = 3.2 + 17.0 * (y - wl) / (63 - wl)
    return round(x), round(y) - (j == 7), size, 1 if j % 2 else -1, FAR.get(j)


def kayak(im, at, ss=5):
    """A coral kayak seen from behind and a little to one side, its bow toward the light: a slim pointed hull, its
    near side in shade, and a paddler's back in a yellow vest, dark-haired, the paddle slanting down to the water."""
    x, y, ln, side, far = at
    if far:
        for dx, dy, c in far:
            put(im, x + dx, y + dy, c)
        return
    h = (0.80, -0.60)
    half = max(0.75, ln * 0.125)
    R = int(ln) + 4
    # wake and reflection
    for q in range(1, int(ln * 0.45) + 1):
        for sgn in (-1, 1):
            wx = x - h[0] * (ln * 0.42 + q) + sgn * q * 0.55
            wy = y - h[1] * (ln * 0.42 + q) * 0.9 + (0.5 if sgn > 0 else -0.6)
            put(im, int(round(wx)), int(round(wy)), '#E4F6DC', 0.62 * (1 - q / (ln * 0.45 + 1)))
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            n = deck = 0
            for a in range(ss):
                for b in range(ss):
                    px, py = i + (a + .5) / ss, j + (b + .5) / ss
                    s = (px * h[0] + py * h[1]) / (ln / 2)
                    t = -px * h[1] + py * h[0]
                    w = half * max(0.0, 1 - abs(s) ** 2.4) ** 0.8
                    if abs(s) < 1 and abs(t) < w + 0.2:
                        n += 1
                        deck += t < w * 0.25
            c = n / ss / ss
            if c > 0.3:
                put(im, x + i, y + j + 1, ramp('fl_mangrove_creek', 1.2), 0.5)
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            n = deck = 0
            for a in range(ss):
                for b in range(ss):
                    px, py = i + (a + .5) / ss, j + (b + .5) / ss
                    s = (px * h[0] + py * h[1]) / (ln / 2)
                    t = -px * h[1] + py * h[0]
                    w = half * max(0.0, 1 - abs(s) ** 2.4) ** 0.8
                    if abs(s) < 1 and abs(t) < w + 0.2:
                        n += 1
                        deck += t < w * 0.2
            c = n / ss / ss
            if c > 0.38:
                put(im, x + i, y + j, ramp('fl_mangrove_kayak', 7.0 if deck > n / 2 else 3.6))
    # the paddler
    bw = max(1, round(ln * 0.24))
    bh = max(1, round(ln * 0.26))
    hd = max(1, round(ln * 0.17))
    bx, by = x - bw // 2, y - bh
    # the paddle: down to the water on the dipping side, the other blade short behind the shoulder, so that the
    # shaft never makes an X with the hull
    if ln >= 5:
        reach = ln * 0.52
        hand = (x + side * bw * 0.5, by + bh * 0.4)
        drop = 0.62 if side > 0 else 0.30
        tip = (hand[0] + side * reach * 0.8, hand[1] + reach * drop)
        up = (hand[0] - side * (bw + reach * 0.30), hand[1] - reach * 0.26)
        for px, py in pk.line(*up, *tip):
            put(im, px, py, '#EAD6AC')
        tx, ty = int(round(tip[0])), int(round(tip[1]))
        for dx, dy in ((0, 0), (side, 0)) + (((side, 1), (0, 1)) if ln > 11 else ()):
            put(im, tx + dx, ty + dy, '#FFF8E0')
        ux, uy = int(round(up[0])), int(round(up[1]))
        put(im, ux, uy, '#FFF8E0')
        if ln > 9:
            put(im, ux - side, uy, '#FFF8E0')
    for j in range(bh):
        for i in range(bw):
            put(im, bx + i, by + j, '#F8C83C' if i >= bw / 2 or bw == 1 else '#D8962C')
    hx = x - hd // 2
    for j in range(hd):
        for i in range(hd):
            put(im, hx + i, by - hd + j, '#3A2420' if j < hd - 1 or hd == 1 else '#B87850',
                0.35 if hd > 2 and j == 0 and i in (0, hd - 1) else 1.0)


# ---- the heron

HERON = {
    # hunched on the root, facing left over the water: dark cap and dagger bill, a slim chestnut neck folded on the
    # breast, the back sloping down to a short tail
    'rest': ['...KKK....',
             'bbbKcGG...',
             '....ccGGG.',
             '....ccGGGG',
             '.....cGGdd',
             '......y.y.'],
    # leaning out, its neck let out low and forward
    'lean': ['..........',
             '...KK.GG..',
             'bbbKccGGG.',
             '....cccGGG',
             '.....cGGdd',
             '......y.y.'],
}
HERON_KEY = {'K': ('fl_mangrove_heron', 0.6), 'G': ('fl_mangrove_heron', 8.0), 'd': ('fl_mangrove_heron', 5.0)}


def heron(im, art, p):
    b = (p // 2) % 16
    lean = b in (8, 9, 10, 11)
    x0, y0 = LAY[art]['heron']
    x0 -= 1 if lean else 0
    for j, row in enumerate(HERON['lean' if lean else 'rest']):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            c = {'b': '#3A3A34', 'c': '#A8482C', 'y': '#D0983C'}.get(ch) or ramp(*HERON_KEY[ch])
            put(im, x0 + i + (1 if lean and ch == 'y' else 0), y0 + j, c)


def ripple(im, art, p):
    """A fish turns under the surface: one flat ring, widening and fading."""
    q = p // 2 - 8
    if not 0 <= q < 4:
        return
    x, y = LAY[art]['ring']
    r = 1.6 + 1.5 * q
    turn = [t / 20 * math.pi for t in range(40)]
    for px, py in {(int(round(x + r * math.cos(a))), int(round(y + 0.4 * r * math.sin(a)))) for a in turn}:
        put(im, px, py, '#EAF8DC', (0.95 - 0.2 * q) * (1.0 if py != y else 0.6))


def frame_at(p, art):
    S = still(art)
    wl = LAY[art]['wl']
    im = creek(art, p)
    mirror(im, art, p)
    ripple(im, art, p)
    at = kayak_at(art, p)
    if at:
        kayak(im, at)
    front = S['front']
    # a breath of wind: a soft band of light passes over the leaves
    u = (XX + 0.4 * YY - (p - 6) * 6.0) / 22.0
    gust = np.where(np.abs(u) < 1, 0.5 + 0.5 * np.cos(math.pi * np.clip(u, -1, 1)), 0)
    if not art:
        gust = gust * sstep(np.maximum(np.maximum(9 - XX, XX - 55), YY - 28) / 4.0)
    front = front * (1 + 0.16 * gust * (YY < wl - 4) * (1 - S['cov']))[..., None]
    above = YY <= wl
    im = im + (front - im) * S['mask'][..., None]
    if at and at[1] - 3 <= wl:          # the far kayak shows against the opening, before the far roots
        tmp = S['back'].copy()
        tmp[wl + 1:] = im[wl + 1:]
        kayak(tmp, at)
        m = S.setdefault('rootmask', root_mask(art))
        im = np.where((above & (m < 0.3) & (S['cov'] > 0.5))[..., None], tmp, im)
    heron(im, art, p)
    return im


def root_mask(art):
    m = np.zeros((N, N))
    trees(np.zeros((N, N, 3)), m, art)
    return m


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'creek')


if __name__ == '__main__':
    shade = [(0, ramp('fl_mangrove_leaf', 3.4)), (63, ramp('fl_mangrove_leaf', 3.4))]
    keep = {hexc(opening(art)[y, 33]) for art in (False, True) for y in range(14, 42)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'leaf shade': shade}, keep=keep)
    pk.finish(problems, code)
