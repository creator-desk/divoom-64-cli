"""cumberland-gap: Cumberland Gap, dawn fog pouring through a notch in the mountains, in the Kentucky series.

The picture. One long dark blue-green mountain wall crosses the panel, cut by a single deep notch left of the middle: a low
round shoulder on its left, a high steep one on its right. Beyond it blue and lilac ridges fade into a rose and gold dawn.
The fog that fills the country behind has reached the sill of the gap. It spills over, slides down the near slope like a slow
waterfall and spreads through the valley below. In the near corner is an overlook: a low stone wall with a flat top, and
a spray of new leaves beside it.

Something alive. A wild turkey on the wall: a dark bronze body with copper and green lights, a bare blue-pink head and neck.

The story, once a loop (48 frames at 200 ms). Frame 0: the turkey stands on the wall and looks toward the gap. It walks a
few steps along the stones, stops, spreads its tail once, folds it, turns and walks back to where it was. The fog swells
in the gap, the swell travels down the stream, and the light on it warms a step and returns.

The face. The same view with a lower mountain wall: the clock and the date sit on open sky, and nothing at x 10-54 above row 28
changes.

How the fog is made. It is a train of rounded tongues (`tongues`), each a billow with a lit crest and a silver-blue underside,
set in lanes along one path (`PLAN[...]['path']`: column, row, half width and billow size at each point). Far ones are painted
first, so each lower tongue overlaps the one above it. All of them slide along the path by whole pixels; in a loop each
moves exactly to the place of the one LAPS ahead of it, which has the same shape, so the stream closes on itself.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cumberland-gap'
FRAMES, SPEED = 48, 200
META = {"title": "Cumberland Gap", "category": "nature",
        "description": "Dawn fog pours through the notch of Cumberland Gap and down into the valley, blue ridges behind, while a "
                       "wild turkey walks the overlook wall. #kentucky #mountains #pixelart"}
# the series' day pair, dark on pale, and the lowest ky_sky step that is safe behind it
TEXT = ('#3C1A0A', '#06304A')
SAFE_SKY = 1.3

pk.register_ramps({
    # the series' ramps (bluegrass_foals.py)
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    'ky_stone': pk.make_ramp(['#2C2844', '#56506A', '#887C82', '#B8A48E', '#E2CCA0', '#FBEEC8']),
    'ky_mist': pk.make_ramp(['#44587C', '#7488A8', '#A2B4C8', '#CCD4D6', '#F0E6D0', '#FFF8E2']),
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    # the mountain wall's forest before sunrise: ink blue (0-2), blue-green (3-5), green in first light (6-8), gold rim (9-10)
    'ky_gap_wood': pk.make_ramp(['#0C2238', '#123A4C', '#1E5560', '#37766E', '#7FA77C', '#EBCB90']),
})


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


def lay(im, on, name, step, per=2):
    """Paint the mask `on` of a picture with a ramp at an array of steps."""
    im[on] = colours(name, whole(np.broadcast_to(step, (N, N)), per))[on]


# ---- sky, ridges and the mountain wall

def sky(im, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, reach, up = P['warm']
    s = s + up * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (0.5 * reach)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(P['clouds']):        # long thin drifts, lit along the lower edge
        u, y0 = (XX - cx) / half, cy - 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 0.9 + 1.1 * (YY >= np.round(y0)), s)
    lay(im, YY < N, 'ky_sky', np.clip(s, SAFE_SKY, 9.4), 4)


def ridge(im, line, step, seed, warm):
    """One far ridge: a nearly flat tone, paler toward its foot, with a thin rose rim near the glow."""
    top = np.round(curve(line, XX) - 0.8 * vn(XX, 0 * XX, 3.2, seed))
    d = YY - top
    s = step + 0.30 * np.clip(d, 0, 7) + (d < 1) * 1.6 * np.exp(-((XX - warm) / 16) ** 2)
    lay(im, d >= 0, 'ky_hill', s)


def mountain(P):
    """The wall: its mask and its tones. Spurs (P['spurs']: polylines from the crest to the foot) have a side toward the
    gap's light and a side in shade; ragged crowns break every edge; the foot pales where the fog lies."""
    top = np.round(curve(P['wall'], XX) - 0.9 * vn(XX, 0 * XX, 2.1, 7))
    on = YY >= top
    d = YY - top
    s = np.full((N, N), 3.2)
    rag = 3.4 * (vn(XX, YY, 2.0, 12) - 0.5)
    for pts, toward, reach in P['spurs']:                # toward: 1 when its lit side is on the right, -1 on the left
        ys, xs = [p[1] for p in pts], [p[0] for p in pts]
        off = (XX + rag - np.interp(YY, ys, xs)) * toward
        ok = (YY >= ys[0] - 1) & (YY <= ys[-1] + 3)
        fade = ease((YY - ys[0] + 2) / 4)
        s = np.where(ok & (off >= 0) & (off < reach), s + fade * 1.8 * (1 - off / reach), s)
        s = np.where(ok & (off < 0) & (off > -0.8 * reach), s - fade * 1.3 * (1 + off / (0.8 * reach)), s)
    s = s + 1.1 * (vn(XX, YY * 1.2, 1.7, 14) - 0.5) + 1.2 * (vn(XX - 0.5 * YY, YY, 5.5, 16) - 0.5)
    s = s + 1.2 * ease((YY - P['foot'] + 14) / 14)
    gx = P['sill'][0]
    s = s + (d < 1) * np.where(np.abs(XX - gx) < 24, 2.8, 1.2) * (0.5 + 0.8 * vn(XX, YY, 2.6, 15))
    return on, np.clip(s, 0.4, 8.4)


# ---- the fog

LAPS = 2                              # tongues that pass any place in a loop


def along(P, v):
    """The fog's path at v (its points are numbered 0, 1, 2 ..): column, row, half width, billow width and height."""
    pts = np.array(P['path'], float)
    return [float(np.interp(v, np.arange(len(pts)), pts[:, j])) for j in range(pts.shape[1])]


def tongues(P, p):
    """Every tongue at pose p, far to near: (along the path, column, row of its crest, half width, depth, shape)."""
    out, last = [], len(P['path']) - 1
    for lane, (u, shift, full, start) in enumerate(P['lanes']):
        for i in range(-LAPS, int(last / P['gap']) + 2):
            v = (i + shift + LAPS * p / BEATS) * P['gap']
            grow = float(ease((v - start) / 0.8 + 0.1)) if start else 1.0          # a lane that begins part-way grows out of the fog
            if not start <= v <= last or grow < 0.3:
                continue
            size = full * grow
            cx, cy, half, rx, ry = along(P, v)
            kind = (i % LAPS) * 7 + lane
            g, h = float(_hash(kind, 3, 5)), float(_hash(kind, 9, 8))
            swell = 1 + P['swell'] * math.cos(2 * math.pi * (p / BEATS - 0.09 * v))
            out.append((v, round(cx + (u + 0.2 * (g - 0.5)) * half * swell), round(cy), rx * size * (0.8 + 0.45 * h) * swell, ry * size, kind))
    return sorted(out, key=lambda t: (t[2], t[1]))


def fog(im, P, p, front, gap):
    """Paint the fog behind the sill (front False: only inside the gap) or the stream in front of it. A tongue is a round head
    over a body that thins out below; its tone falls with the depth under its own crest, so each lit crest lies on the
    silver-blue underside of the one behind it."""
    warm = 0.5 * round(1 - math.cos(2 * math.pi * p / BEATS))
    if not front:                                        # the still sea of fog beyond, level and silver
        d = YY - (P['path'][0][1] - 1 + np.round(1.2 * vn(XX, 0 * XX, 3.5, 61)))
        lay(im, gap & (d >= 0), 'ky_mist', 8.0 - 0.8 * d, 1)
    else:                                                # the sill itself is never bare
        x0, y0 = P['sill']
        lay(im, (np.abs(XX - x0) <= 3) & (YY >= y0 - 1) & (YY <= y0 + 3), 'ky_mist', 7.6 - 0.5 * (YY - y0), 1)
    for v, cx, cy, rx, ry, kind in tongues(P, p):
        if (v >= P['over']) != front:
            continue
        x = (XX - cx) / rx
        lump = 0.2 * min(max(rx - 4, 0), 4) * (vn(XX - cx, 0 * XX, 2.4, 40 + kind) - 0.5)
        crest = np.round(cy + ry * (1 - np.sqrt(np.clip(1 - x ** 2, 0, 1))) * 0.9 + lump)
        base = cy + ry * (0.9 + 0.5 * np.sqrt(np.clip(1 - x ** 2, 0, 1)))
        on = (np.abs(x) < 1) & (YY >= crest) & (YY <= base) & (gap if not front else True)
        far = float(ease((v - P['over']) / (len(P['path']) - 1 - P['over'])))
        side = 0.4 * x * (1 if cx < P['sill'][0] else -1)          # the flank toward the gap's light is brighter
        s = 9.6 - P['cool'] * far + 0.5 * warm - (P['shade'] - 0.1 * far) * (YY - crest) * 3.4 / ry + side
        under = im.copy()
        lay(im, on, 'ky_mist', np.clip(s, P['deep'], 10), 1)
        if front and far < 0.5:                          # in the fall the flanks are thin: the slope shows through them
            thin = on & (np.abs(x) > 1 - 1.3 / rx)
            im[thin] = 0.6 * im[thin] + 0.4 * under[thin]


def haze(im, P):
    """The thin veil that hangs along the stream and over the valley floor: it softens the mountain's foot, and lies under
    the tongues as the valley's still fog."""
    pts = np.array(P['path'], float)
    mid, half = np.interp(YY, pts[:, 1], pts[:, 0]), np.interp(YY, pts[:, 1], pts[:, 2])
    stream = 0.5 * ease((YY - P['sill'][1] + 1) / 7) * ease(1.6 - np.abs(XX - mid) / (half + 5))
    lift = YY + 2.5 * (vn(XX, 0 * XX, 7.0, 51) - 0.5)
    floor = 0.62 * ease((lift - P['floor'] + 11) / 13)
    a = whole(np.maximum(stream, floor), 6)[..., None]
    im[:] = im * (1 - a) + colours('ky_mist', np.full((N, N), 4.6)) * a
    lay(im, lift >= P['floor'] + 3, 'ky_mist', 6.4 - 0.3 * (lift - P['floor'] - 3), 1)


# ---- the overlook: wall and new leaves

def stones(im, P):
    """The overlook's wall: a row of long flat capstones, then unlike blocks in broken courses, each one flat tone with a lit top
    edge. P['stones']: (left, top, right, bottom, step)."""
    lay(im, (XX >= P['stones'][0][0] + 1) & (YY >= P['top'] + 1), 'ky_stone', 1.4)
    for x0, y0, x1, y1, step in P['stones']:
        y0, y1 = y0 + P['dy'], y1 + P['dy']
        on = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
        s = np.full((N, N), float(step))
        s[(YY == y0)] += 1.3
        s[(YY == y1) & (y1 - y0 > 1)] -= 1.0
        s[(XX == x0)] += 0.4
        lay(im, on, 'ky_stone', s)


def bank(im, P):
    """The dark brushy slope in the corner, its edge in rounded crowns."""
    top = np.round(curve(P['bank'], XX) - 1.6 * np.abs(np.sin(XX / 2.3 + 2 * vn(XX, 0 * XX, 5, 31))))
    s = 2.4 + 2.2 * (vn(XX, YY, 2.2, 33) - 0.5) + 1.4 * (YY - top < 1)
    lay(im, YY >= top, 'ky_leaf', s, 1)


def leaves(im, P):
    """New leaves on dark twigs: each leaf three or four pixels, lit on its upper side."""
    for pts in P['twigs']:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n = int(max(abs(xb - xa), abs(yb - ya))) + 1
            for t in np.linspace(0, 1, n):
                x, y = int(round(xa + (xb - xa) * t)), int(round(ya + (yb - ya) * t)) + P['dy']
                if 0 <= x < N and 0 <= y < N:
                    im[y, x] = colours('ky_oak', np.array(1.6))
    for x, y, way, step in P['leaves']:
        y += P['dy']
        for dx, dy, up in ((0, 0, 0), (way, 0, 0.6), (way, -1, 1.6), (2 * way, -1, 1.2)):
            if 0 <= x + dx < N and 0 <= y + dy < N:
                im[y + dy, x + dx] = colours('ky_leaf', np.array(min(9.5, step + up)))


# ---- the turkey

# Drawn by hand facing right, the belly on the last row; the legs are added below it. B bronze body, C copper light, G green
# light, D belly and shade, T tail, P the tail's pale band, N neck, H head, e eye, r wattle, k bill.
TURKEY = {
    'fold': ['...........HH.',
             '...........Hek',
             '...........Nr.',
             '...........Nr.',
             '..........NN..',
             '......CCCBBB..',
             '...CCCCGGBBBB.',
             '..CBBGGGGGBBB.',
             '.TTBBBGGBBBBB.',
             'PTTTDBBBBBBB..',
             'PT..DDDDDDD...'],
    'half': ['...........HH.',
             '...........Hek',
             '...........Nr.',
             '..PPP......Nr.',
             '.PTTTP....NN..',
             'PTTTTTCCCBBB..',
             'PTTTCCGGCBBBB.',
             '.PTBBGGGGBBBB.',
             '..TBBBBBBBBBB.',
             '...DBBBBBBBB..',
             '....DDDDDDD...'],
    'fan': ['..PPPPP.......',
            '.PDDDDDPP.....',
            'PDTTTTTDDP....',
            'PDTTTTTTTDPHH.',
            'PDTTTTTTTT.Hek',
            'PDTTTTTCCBNNr.',
            '.PDTTCCGGCBNr.',
            '..PTCGGGGCBBB.',
            '...BBBGGBBBBB.',
            '...DBBBBBBBB..',
            '....DDDDDDD...'],
    'turn': ['......HH......',
             '......Hek.....',
             '......Nr......',
             '......Nr......',
             '.....NNB......',
             '....CCBBB.....',
             '...CGGCBBB....',
             '...BGGBBBB....',
             '...TBBBBBB....',
             '...TTBBBB.....',
             '....PDDD......'],
}
SMALL = {
    'fold': ['.........HH.',
             '.........Hek',
             '.........Nr.',
             '.....CC.NN..',
             '..CCCCGBBB..',
             '..CBGGGGBBB.',
             '.TTBBBBBBBB.',
             'PTTDBBBBBB..',
             'PT..DDDDD...'],
    'half': ['.........HH.',
             '..PP.....Hek',
             '.PTTP....Nr.',
             'PTTTTCC.NN..',
             'PTTCGGCBBB..',
             '.PTBGGBBBBB.',
             '..BBBBBBBBB.',
             '...DBBBBBB..',
             '....DDDDD...'],
    'fan': ['..PPPP......',
            '.PDDDDPP....',
            'PDTTTTDP.HH.',
            'PDTTTTTT.Hek',
            'PDTTTCCBNNr.',
            '.PDTCGGCBN..',
            '..PCGGGBBBB.',
            '...BBBBBBB..',
            '....DDDDD...'],
    'turn': ['.....HH.....',
             '.....Hek....',
             '.....Nr.....',
             '....NNB.....',
             '...CCBBB....',
             '...GGBBBB...',
             '...BBBBBB...',
             '...TTBBB....',
             '....PDD.....'],
}
# the legs, hip in the sprite's middle: Y near leg, F far leg. a..d: one stride, a foot on the ground keeps its place
LEGS = {
    'stand': ['......F.Y.....', '......F.Y.....', '......FFYY....'],
    'a': ['......F.Y.....', '.....F...Y....', '.....FF..YY...'], 'b': ['.......FY.....', '......F.Y.....', '........YY....'],
    'c': ['......Y.F.....', '.....Y...F....', '.....YY..FF...'], 'd': ['.......YF.....', '......Y.F.....', '........FF....'],
}
# the story: (pose, columns walked toward the gap, legs, facing the gap), one entry a pose
STORY = ([('fold', 0, 'stand', 1)] * 4 + [('fold', 2 * i + 2, 'abcda'[i], 1) for i in range(5)] + [('fold', 10, 'stand', 1)] * 2
         + [('half', 10, 'stand', 1)] + [('fan', 10, 'stand', 1)] * 6 + [('half', 10, 'stand', 1)] + [('fold', 10, 'stand', 1)] * 2
         + [('turn', 10, 'stand', 0)] + [('fold', 8 - 2 * i, 'abcda'[i], 0) for i in range(5)] + [('fold', 0, 'stand', 0)] * 2
         + [('turn', 0, 'stand', 1)] + [('fold', 0, 'stand', 1)] * 2)
FEATHER = dict(B='#4C2E26', C='#B8703C', G='#3C6C50', D='#2C1C26', T='#6C3C2A', P='#EAC48C', N='#8C7CA4', H='#6C8CC0', e='#1C1420',
               r='#CC2C38', k='#C89C5C', Y='#A85C50', F='#6C3C40')


def bird(im, P, p):
    pose, gone, legs, left = STORY[p]
    art = P['big']
    body = (TURKEY if art else SMALL)[pose]
    cut = 0 if art else 1                                # the small bird's legs are a row shorter and stand a column further in
    rows = body + [r[cut:][:len(body[0])] for r in LEGS[legs][cut:]]
    w = len(rows[0])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                xx, yy = P['bird'] - gone + (w - 1 - i if left else i), P['top'] - len(rows) + j
                if 0 <= xx < N and 0 <= yy < N:
                    im[yy, xx] = rgb(FEATHER[ch])


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.6), (5, 4.2), (10, 6.2), (14, 7.8), (20, 8.8)], warm=(23, 15, 17, 0.9), clouds=[(44, 3.4, 13, 1.7)],
        ridges=[([(0, 11.5), (10, 12.6), (22, 14.6), (36, 12.8), (64, 12)], 6.4, 21), ([(0, 15), (8, 14), (16, 16.4), (26, 18), (36, 16), (64, 17)], 4.0, 22),
                ([(0, 22), (14, 19), (22, 20.6), (34, 18.6), (64, 20)], 2.2, 23)],
        wall=[(0, 17.4), (5, 16.2), (10, 17.2), (14, 20.4), (18, 25.2), (21, 28), (25, 28.4), (28.5, 25), (33, 18.6), (38, 13.6), (43, 10), (49, 8.4), (56, 9.6), (64, 8)],
        sill=(23, 28), foot=46, floor=44,
        spurs=[([(5, 16), (2, 26), (-3, 38)], 1, 7), ([(11, 18), (11, 28), (7, 38), (5, 46)], 1, 5), ([(17, 25), (18, 33), (14, 46)], 1, 4),
               ([(32, 26), (33, 32), (38, 42)], -1, 4), ([(40, 12), (39, 21), (44, 31), (47, 46)], -1, 6), ([(49, 9), (50, 18), (56, 28), (60, 46)], -1, 7),
               ([(46, 24), (51, 32), (53, 42)], -1, 4), ([(59, 10), (61, 20), (66, 32)], -1, 6)],
        # column, row of the crest, half width, half width and depth of one tongue
        path=[(24, 21.4, 3, 6.5, 4), (23, 24, 2, 5, 4.4), (22.8, 28, 1.3, 3.9, 6.4), (23.8, 33, 1.7, 4.2, 6.4), (26.2, 37.6, 4, 5.6, 5.6), (30, 42, 17, 8.5, 4.6), (33, 46, 30, 10, 5), (34, 50, 36, 12, 5), (34, 55, 38, 12, 5)],
        # across the stream (-1 to 1), how far along it starts, size, where the lane begins
        lanes=[(-0.3, 0.0, 1.0, 0), (0.9, 0.5, 0.9, 0), (-0.95, 0.62, 0.75, 1.6), (0.5, 0.25, 0.9, 3.6), (-0.5, 0.8, 0.95, 3.6)],
        gap=1.4, over=1.2, swell=0.12, cool=1.4, shade=1.8, deep=3.6,
        bank=[(0, 54), (8, 57), (16, 58), (24, 59), (64, 64)], stones=[], twigs=[], leaves=[], top=53, bird=40, big=True, dy=0),
}
PLAN[True]['stones'] = [(24, 53, 34, 55, 7), (35, 53, 43, 55, 6.4), (44, 53, 55, 55, 7), (56, 53, 63, 55, 6.5),
                        (25, 56, 31, 59, 4.4), (32, 56, 40, 58, 5.2), (41, 56, 47, 59, 4.2), (48, 56, 57, 58, 5), (58, 56, 63, 60, 4.4),
                        (24, 60, 35, 63, 4.8), (36, 59, 40, 63, 3.8), (41, 60, 52, 63, 4.9), (53, 59, 57, 63, 4), (58, 61, 63, 63, 4.6)]
PLAN[True]['twigs'] = [[(0, 60), (6, 55), (10, 49), (12, 46)], [(6, 55), (13, 52), (17, 51)], [(3, 63), (12, 59), (19, 57)]]
PLAN[True]['leaves'] = [(11, 46, 1, 6), (10, 48, -1, 5), (11, 50, 1, 6.4), (7, 52, -1, 5.4), (14, 51, 1, 7), (16, 53, 1, 5.4), (9, 55, 1, 5), (4, 55, -1, 5),
                        (12, 57, 1, 6.4), (18, 57, 1, 7), (8, 60, 1, 4.6), (15, 60, 1, 5.4), (2, 59, 1, 4.4), (4, 62, 1, 4), (12, 62, 1, 4.4), (19, 61, 1, 5)]
PLAN[False] = dict(
    sky=[(0, 1.5), (10, 2.8), (20, 4.8), (27, 6.6), (32, 8.0), (40, 8.8)], warm=(23, 33, 14, 0.7), clouds=[],
    ridges=[([(0, 29.6), (10, 30.2), (22, 31.4), (36, 30.4), (64, 30)], 6.4, 21), ([(0, 32), (8, 31.4), (16, 33.4), (26, 34.4), (36, 33), (64, 33)], 4.0, 22),
            ([(0, 37), (14, 35.4), (22, 36.4), (34, 35), (64, 36)], 2.2, 23)],
    wall=[(0, 34), (5, 33), (10, 33.6), (14, 35.8), (18, 39.4), (21, 41.4), (25, 41.8), (28.5, 39), (33, 34.4), (38, 31.4), (44, 30), (52, 30), (57, 27.4), (64, 25)],
    sill=(23, 41), foot=54, floor=52,
    spurs=[([(5, 33), (2, 41), (-3, 50)], 1, 7), ([(11, 35), (11, 43), (7, 52)], 1, 5), ([(17, 40), (18, 46), (14, 54)], 1, 4),
           ([(32, 38), (33, 43), (38, 50)], -1, 4), ([(40, 32), (39, 38), (44, 46), (47, 54)], -1, 6), ([(51, 31), (51, 37), (56, 45), (60, 54)], -1, 7),
           ([(46, 39), (51, 46), (53, 52)], -1, 4), ([(59, 27), (61, 37), (66, 46)], -1, 6)],
    path=[(24, 36.6, 3, 6, 3.4), (23, 38.4, 2, 4.6, 3.8), (22.8, 41, 1.3, 3.9, 5.6), (23.6, 44.4, 1.7, 4.2, 5.4), (26, 47.4, 4, 5.4, 4.8), (30, 50, 17, 8.5, 4), (33, 53, 30, 10, 4),
          (34, 56, 36, 12, 4.4), (34, 60, 38, 12, 4.4)],
    lanes=PLAN[True]['lanes'], gap=1.4, over=1.2, swell=0.12, cool=2.0, shade=2.0, deep=3.6,
    bank=[(0, 57), (8, 60), (16, 61), (24, 62), (64, 66)], top=57, bird=42, big=False, dy=4)
for q in ('stones', 'twigs', 'leaves'):
    PLAN[False][q] = PLAN[True][q]

_STILL = {}


def still(art):
    """What never changes: the sky with its ridges, and the mountain wall."""
    if art not in _STILL:
        P = PLAN[art]
        back = np.zeros((N, N, 3))
        sky(back, P)
        for line, step, seed in P['ridges']:
            ridge(back, line, step, seed, P['sill'][0])
        _STILL[art] = back, mountain(P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, (wall, tone) = still(art)
    im = back.copy()
    fog(im, P, p, False, ~wall)
    lay(im, wall, 'ky_gap_wood', tone, 1)
    front = im.copy()
    haze(front, P)
    im[wall] = front[wall]
    fog(im, P, p, True, ~wall)
    bank(im, P)
    stones(im, P)
    leaves(im, P)
    bird(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'gap')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(FEATHER.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
