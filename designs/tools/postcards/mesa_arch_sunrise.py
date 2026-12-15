"""mesa-arch-sunrise: Mesa Arch at sunrise, in the Utah series.

The picture. A long, low arch of sandstone on the very edge of a cliff, seen from the rim just behind it, so that it is a
wide window on Canyonlands. Its near face is turned away from the sun, plum-brown under a ragged top edge with a little
snow in a crease. The light comes back up from the cliff below and sets the underside glowing: deep red at both ends,
orange and then gold at the crown, over slabs and dark seams that run along the arch. The two ends are unlike: the left
drops steeply behind a block of the rim, the right tapers away into rising ledges. Through the opening the sun stands half
over the skyline, small and without rays, beside the snowy La Sal Mountains; below them lie hazy tablelands, three buttes
with one side in the sun, and a rose-violet bench cut by winding canyons, each with a pale rim and a wall going down into
the dark. The sun falls through the arch on one slab of the rim in front.

Something alive. A collared lizard, blue-green with a black collar, stands in that patch of sun with its head raised.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the glow at its fullest, the sun all the way down the buttes,
the lizard's head up. The glow eases toward red while the lizard does two push-ups, darts a little way along the slab and
looks out; a bank of thin haze drifts through the canyons; then the glow comes back from the crown outward, the light
creeps down the buttes again and the lizard runs home.

How it is drawn. The arch is three hand-set lines, its top (`TOP`), the lower lip of its near face (`LIP`) and the opening
(`HOLE`); what lies between the last two is the underside, shaded by how far along and how deep under the arch a pixel is.
The canyons are lines on the bench (`CANYONS`), widened toward us, with the wall drawn under each far brink.

The face. The arch is drawn again, lower and whole, from row 29 down, under a still blue sky for the clock and the date.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mesa-arch-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "Mesa Arch", "category": "nature",
        "description": "Sunrise sets the underside of Mesa Arch glowing over the canyon maze of Canyonlands, while a "
                       "lizard does its morning push-ups on the rim. #utah #mesaarch #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')               # the series' pair

# The series' ramps (from delicate_arch_snow.py), and this place's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_pink': pk.make_ramp(['#48264E', '#82405A', '#C0605C', '#E68A6A', '#F8B088', '#FFD0AC', '#FFECD4']),
    'ut_snow': pk.make_ramp(['#363C80', '#5A68B4', '#8698D8', '#BCC4EC', '#F0DEE4', '#FFF2E0', '#FFFCF2']),
    # the morning sky: the series' deep blue overhead, through violet and rose to gold on the skyline
    'ut_mesa_sky': pk.make_ramp(['#0C1E62', '#173A8E', '#3A54AE', '#7C70BE', '#C88CB4', '#F8AC92', '#FFD28A', '#FFEAB0']),
    # the arch's near face, turned away from the sun: plum-brown, rose where the sky lights a ledge
    'ut_mesa_face': pk.make_ramp(['#2A1436', '#3E1E42', '#56304C', '#744252', '#985C5C', '#CC8870', '#FFC898']),
    # the wide benches between the canyons: plum-violet near, rose far off
    'ut_mesa_bench': pk.make_ramp(['#3A2C74', '#5C4490', '#8660A0', '#B27EA8', '#D8A0B0', '#F4C6BA']),
    # cliffs and canyons the sun has not reached: indigo to lilac haze
    'ut_mesa_gulf': pk.make_ramp(['#1E1C58', '#302C74', '#4A4290', '#6A5CA8', '#9480BC', '#C4A4C8', '#ECC8C8']),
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


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def along(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the sky, the sun and the mountains on the skyline

HORIZON = {True: 33, False: 46}
SUN_AT = {True: (19.5, 32), False: (18.5, 45)}


def sky(art):
    s = ([(0, 0.6), (8, 2.0), (16, 3.6), (22, 5.2), (27, 6.8), (33, 8.4), (63, 8.4)] if art else
         [(0, 0.4), (14, 1.7), (25, 2.8), (29, 3.8), (34, 5.0), (41, 6.0), (46, 8.4), (63, 8.4)])
    st = np.round(np.interp(YY, [a for a, _ in s], [b for _, b in s]) * 3) / 3
    cx, cy = SUN_AT[art]
    st = st - np.round(np.clip((XX - 30) / 22, 0, 1.4) * np.clip((YY - (20 if art else 36)) / 6, 0, 1) * 2) / 2
    near = np.hypot(XX - cx, (YY - cy) * 1.5)
    st = st + np.where(YY > (22 if art else 38), np.round(np.clip(1.7 - near / 7, 0, 2) * 2) / 2, 0)
    im = colours('ut_mesa_sky', st)
    im[np.hypot(XX - cx, YY - cy - .4) < (2.3 if art else 1.9)] = arr('#FFF8DC')
    return im


# the La Sal Mountains, small and far: their skyline in rows above the horizon, and the columns of the summits
LASAL = {True: (28, '1122345' '4334565' '4433432' '21111', (6, 12, 18)), False: (27, '1123432' '3455433' '22111', (4, 10, 15))}


def mountains(im, art):
    x0, tall, tops = LASAL[art]
    tall, h = [int(c) for c in tall], HORIZON[art]
    for i, t in enumerate(tall):
        for d in range(t):
            peak = min(tops, key=lambda q: abs(q - i + .6))
            lit = i <= peak + (d == 2) - (d == 3)
            im[h - t + d, x0 + i] = arr(ramp('ut_snow', (8.6 if d < 3 else 6.4) if lit else (4.2 if d < 3 else 5.0)))


# ---- the canyon maze

# The tablelands under the skyline, two ranks of them: their top rows from the horizon, column by column in runs (column, row).
TABLES = {True: [([(0, 0), (14, -1), (18, 0), (25, 0), (26, 1), (28, 0), (64, 0)], 7.6, 1),
                 ([(0, 3), (12, 2), (19, 3), (22, 4), (31, 2), (40, 3), (43, 4), (49, 2), (64, 2)], 5.8, 2)],
          False: [([(0, 0), (14, -1), (18, 0), (25, 0), (26, 1), (28, 0), (64, 0)], 7.4, 1),
                  ([(0, 2), (11, 1), (17, 2), (20, 3), (30, 1), (39, 2), (41, 3), (46, 1), (64, 1)], 5.6, 1)]}
# The canyons that wind through the wide bench below them: lines over the picture (column, rows below the horizon) and how
# many rows wide each is, seen so flat that a canyon is three times as wide as it looks deep.
CANYONS = {True: [([(4, 18), (13, 17), (21, 15.4), (31, 16.4), (38, 14.2), (34, 11.4), (40, 9.4), (49, 10), (60, 8)], 3.0),
                  ([(21, 15.4), (15, 12.4), (20, 9.6), (13, 8), (4, 8.4)], 1.9),
                  ([(34, 11.4), (28, 8.2), (36, 6.6), (50, 6.6)], 1.0)],
           False: [([(4, 15), (12, 14.6), (20, 12.6), (30, 13.4), (36, 10.6), (43, 10.8), (54, 8)], 4.4),
                   ([(20, 12.6), (14, 9.6), (4, 9.2)], 3.4),
                   ([(36, 10.6), (31, 8.2), (38, 7.0), (52, 7.2)], 2.2)]}
DEEP = {True: 1.0, False: .62}                             # how far down the face's smaller window the same land reaches


def maze(art):
    """The land through the arch: hazy tablelands, then the bench, rose-violet, and the canyons cut into it. Under the far
    brink of each canyon, which has a pale rim, its wall shows: two or three rows of cliff, and then the dark."""
    h, deep = HORIZON[art], DEEP[art]
    im, on = np.zeros((N, N, 3)), np.zeros((N, N), bool)
    for runs, tone, tall in TABLES[art]:
        for x in range(N):
            top = h + max((r for r in runs if r[0] <= x), key=lambda r: r[0])[1]
            for y in range(top, N):
                # a lit brow, a ribbed cliff in shade, a paler skirt
                cliff = -1.7 + .8 * (vn(x, 0, 1.6, 147) > .5) if 0 < y - top <= tall else 0
                im[y, x] = arr(ramp('ut_mesa_gulf', tone + (1.3 if y == top else cliff)))
                on[y, x] = True
    r = (YY + .5 - h) / deep
    bench = r > 5.2 + .8 * (vn(XX, YY * 0, 5, 141) - .5)
    tone = 6.4 - .28 * (r - 5) + 1.2 * (vn(XX, r * 3, 9, 142) - .5)
    im[bench] = colours('ut_mesa_bench', np.round(tone))[bench]
    px, pr = XX + .5 + 1.2 * (vn(XX, r * 2.6, 5, 143) - .5), r
    gap = np.full((N, N), 9.0)
    for line, wide in CANYONS[art]:
        way = [(x / 3, y) for x, y in spline(line, 8)]
        gap = np.minimum(gap, off(way, px / 3, pr) - wide * np.clip(pr / 15, .35, 1.2) / 2)
    cut = (gap < 0) & bench
    down = np.zeros((N, N))                                  # rows below the far brink
    for y in range(1, N):
        down[y] = np.where(cut[y], down[y - 1] + 1, 0)
    near = np.clip(r / 16, 0, 1)
    wall = np.where(down <= np.round(1 + 1.6 * near), 2.4 + .8 * (vn(XX, YY * 0, 2.4, 145) > .55), .7)
    im[cut] = colours('ut_mesa_gulf', wall + 1.3 * (1 - near))[cut]
    brink = bench & ~cut & np.roll(cut, -1, 0)
    im[brink] = colours('ut_mesa_bench', 9.2 - 1.6 * near)[brink]
    haze = arr(ramp('ut_mesa_sky', 5.4)) * .5 + arr(ramp('ut_mesa_gulf', 7)) * .5
    a = np.round(np.clip(.44 - r * .05, 0, .4) * 10)[..., None] / 10
    return on, im * (1 - a) + haze * a


def spline(pts, n=10):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


# The buttes that stand in the maze, drawn by hand: a sheer tower on a spreading skirt. l the side in the sun, r a rose
# half-light beside it, s shade, d deep shade, k the skirt, m its sunward slope; and how hazy each is.
BUTTES = {True: [(45, 34, .40, ['.lrss...',
                                '.lrssd..',
                                'mmkkddd.']),
                 (36, 34, .20, ['.rss..',
                                '.rssd.',
                                '.rssd.',
                                '.rsdd.',
                                'mkkddd']),
                 (22, 32, .06, ['...lrss....',
                                '..lrrsssd..',
                                '..lrrsssd..',
                                '..lrrsssd..',
                                '..lrrsssd..',
                                '..lrrssdd..',
                                '.mmrkssddd.',
                                'mmmkkkkdddd'])],
          False: [(22, 47, .28, ['.rssd.', 'mkkdd.']),
                  (37, 46, .10, ['..rsss...', '.lrsssd..', '.lrsssd..', 'mmkkkdddd'])]}


def buttes(im, art, low):
    """The buttes, with the sun down to row `low` of each."""
    haze = arr(ramp('ut_mesa_gulf', 7))
    for x0, y0, far, rows in BUTTES[art]:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == '.':
                    continue
                sun = float(np.clip(low - j, 0, 1))
                c = arr(ramp('ut_mesa_gulf', {'s': 2.4, 'd': .8, 'k': 3.0, 'l': 4.0, 'r': 3.2, 'm': 3.8}[ch]))
                if ch in 'lrm':
                    c = c * (1 - sun) + arr(ramp('ut_pink', {'l': 7.6, 'r': 5.4, 'm': 5.0}[ch])) * sun
                im[y0 + j, x0 + i] = c * (1 - far) + haze * far


# ---- the arch: its ragged top, the lower lip of its near face, and the opening behind

TOP = {True: [(0, 8), (4, 7.2), (8, 5.4), (15, 5), (20, 5.8), (25, 5.4), (29, 7), (36, 7.6), (39, 9), (46, 9.4), (49, 11), (55, 11.8),
              (58, 14), (64, 15)],
       False: [(0, 46), (1.6, 43), (3, 38), (5, 35), (8, 33.6), (10, 31), (14, 29.6), (21, 29.4), (25, 30.4), (30, 30), (34, 31.2),
               (42, 31.4), (45, 32.8), (51, 33.2), (54, 35), (58, 35.8), (60, 38), (64, 39)]}
LIP = {True: [(-4, 60), (-4, 30), (-2, 22), (3, 18), (10, 16), (20, 15.6), (30, 16.4), (39, 17.6), (47, 19.4), (54, 22.4), (59, 27),
              (61.4, 34), (61, 41), (62, 60)],
       False: [(4, 62), (4, 50), (4.4, 44), (6.4, 39), (11, 36), (20, 34.8), (30, 35), (39, 35.8), (46, 37.4), (51.4, 40), (55, 44.4),
               (55.4, 49), (56.6, 62)]}
HOLE = {True: [(9, 60), (9, 45), (6.4, 41), (9.6, 37), (9, 32), (11.6, 27.4), (15, 24.6), (21, 23.4), (28, 23.8), (32, 25), (38, 24.8),
               (44, 26.2), (48.6, 28), (51.6, 31.6), (52.6, 36), (51.8, 39.4), (54, 44), (55, 60)],
        False: [(9, 62), (9, 53), (8, 50), (10, 47.6), (9.6, 44), (11.6, 41.4), (16, 39.6), (24, 39), (29, 39.8), (35, 39.4), (41, 40.6),
                (45, 42.4), (47.6, 45.6), (47, 48.6), (49, 52), (50, 62)]}
CROWN = {True: (24.0, 17.0), False: (22.0, 14.0)}


def inside(poly, x, y):
    """Whether (x, y) lies in a polygon."""
    out = np.zeros(np.shape(x), bool)
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        hits = (ay > y) != (by > y)
        out ^= hits & (x < (bx - ax) * (y - ay) / ((by - ay) or 1e-9) + ax)
    return out


def off(line, x, y):
    """The distance from (x, y) to an open line."""
    d = np.full(np.shape(x), 1e9)
    for (ax, ay), (bx, by) in zip(line, line[1:]):
        dx, dy = bx - ax, by - ay
        t = np.clip(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        d = np.minimum(d, np.hypot(x - ax - t * dx, y - ay - t * dy))
    return d


def shape(art):
    """Where the arch's parts are: face, under (its lit underside) and hole; and how far down each a pixel lies."""
    x, y = XX + .5, YY + .5
    wob = .9 * (vn(XX, YY * 0, 2.3, 71) - .5)
    hole = inside(HOLE[art], x, y + wob)
    lip = inside(LIP[art], x, y + .7 * wob)
    top = along(TOP[art], x) + 1.1 * (vn(XX, YY * 0, 1.9, 72) - .5)
    a, b = off(LIP[art], x, y), off(HOLE[art], x, y)
    return dict(hole=hole, under=lip & ~hole, face=~lip & ~hole & (y > top), top=top, t=a / (a + b + 1e-6), a=a)


def underside(art, s, glow):
    """The underside's colours: deep red at its ends, orange to gold at the crown; `glow` 0..1 is the morning's strength."""
    cx, w = CROWN[art]
    c = np.exp(-(np.abs(XX - cx) / w) ** 2.2) * np.clip((44 if art else 56) - YY, 0, 16) / 16
    # slabs that have scaled off it, long along the arch, each with its own tone, and dark seams between some of them
    u, v = XX + 2.5 * (vn(XX, YY, 6, 83) - .5), s['t'] * (4.2 if art else 3) + .05 * (XX - cx) + .9 * (vn(XX, YY, 7, 84) - .5)
    row = np.floor(v)
    col = np.floor(u / 8.5 + .37 * row)
    slab = _hash(col, row, 85) - .5
    seam = ((v - row) < .26) & (_hash(col, row, 86) > .45) & (s['t'] > .12) & (s['t'] < .9)
    t = 2.0 + (3.5 + 2.3 * glow) * c + 1.4 * (s['t'] - .5) + 1.9 * slab - 1.6 * seam + .6 * glow
    return colours('ut_rock', np.round(np.clip(t, 1, 9)))


def near_face(art, s):
    """The shaded near face: beds that follow the arch's bend, a lit top edge, a dark lower lip."""
    u = (YY + .5 - s['top'])
    beds = vn(XX / 8.0, (u - .12 * XX) / 1.5, 1.0, 91) - .5
    t = 3.6 + 3.6 * beds - .12 * u + .35 * np.clip(3 - u, 0, 3)
    t = np.where(s['a'] < 1.3, np.minimum(t, 1.6), t)
    im = colours('ut_mesa_face', np.round(np.clip(t, .5, 6)))
    edge = (u < 1.0) & (vn(XX, XX * 0, 3.5, 92) > .3)
    im[edge] = arr(ramp('ut_mesa_face', 8.4))
    return im


# ---- the rim rock in front, slab by slab from the back: its top edge, how many rows of it the sun reaches, how bright that is
SLABS = {True: [([(31, 56), (35, 51.6), (39, 49.6), (44, 48.4), (47, 45.4), (53, 44.4), (57, 41.6), (64, 40.4)],
                 [(31, 5), (46, 4), (54, 2.2), (64, 1)], 5),
                ([(8, 56), (13, 53), (19, 52.4), (24, 51), (34, 50.6), (41, 50.2), (46, 49.4), (54, 48.6), (59, 46), (64, 45.6)],
                 [(8, 1), (13, 5), (18, 10), (42, 9), (48, 5), (56, 1.6), (64, 1)], 6),
                ([(0, 39.6), (4, 40.4), (8, 41), (10.6, 44), (11.4, 48), (14, 52), (16, 57), (20, 60.6), (24, 64)],
                 [(0, 1), (8, 1.6), (24, 1.4)], 5),
                ([(12, 64), (21, 61.6), (33, 60.4), (44, 58.6), (51, 56), (64, 52)], [(14, 1), (30, 1.4), (64, 1)], 4)],
         False: [([(32, 60), (36, 57), (39, 54.6), (44, 53.6), (47, 51.6), (53, 51), (57, 48), (64, 47)], [(31, 3), (46, 2.6), (64, 1)], 5),
                 ([(8, 61), (12, 58), (18, 57.2), (26, 56), (36, 55.8), (43, 55.4), (48, 54.6), (56, 54), (60, 51.4), (64, 51)],
                  [(8, 1), (13, 4), (18, 7.4), (40, 7), (48, 4), (56, 1.6), (64, 1)], 6),
                 ([(0, 45), (4, 46.4), (7, 49), (8, 53), (11, 56), (13, 60.4), (17, 64)], [(0, 1), (17, 1.4)], 5),
                 ([(22, 64.4), (32, 63.6), (45, 62), (53, 60), (64, 56.4)], [(14, 1), (64, 1)], 4)]}


def rim(im, art):
    """The rim's slabs: each a rounded tongue of sandstone, sunlit on top, plum on its front, a dark crack beneath."""
    for n, (edge, deep, tone) in enumerate(SLABS[art]):
        x = XX + .5
        d = YY + .5 - along(edge, x) - .9 * (vn(XX, YY * 0, 2.6, 101 + n) - .5)
        lit = along(deep, x) + 1.2 * (vn(XX, YY * 0, 3.1, 111 + n) - .5)
        t = np.where(d < lit, tone - .8 * (d > lit - 1.2), 2.6 - .16 * (d - lit) + 1.6 * (vn(XX, YY * 2.4 - XX * .3, 5, 121 + n) - .5))
        t = np.where((d < 1) & (lit > 1.2), tone + 1.6, t)
        on = (d > 0) & (x >= edge[0][0] - .5) & (x <= edge[-1][0] + .5)
        im[on] = colours('ut_pink', np.round(np.clip(t, .4, 9)))[on]
        under = (d <= 0) & (d > -1) & on.any(0) & (n > 0)
        im[under] = arr(ramp('ut_pink', .6))


# a little snow left where the sun does not reach: thin stepped runs, (column, row, length)
SNOW = {True: [(38, 11, 2), (40, 12, 6), (46, 13, 3), (2, 47, 2), (4, 48, 5), (8, 49, 2), (54, 52, 3), (57, 51, 5)],
        False: [(12, 33, 3), (15, 32, 5), (0, 50, 2), (2, 51, 3), (54, 57, 2), (56, 56, 4)]}

# ---- the collared lizard, drawn by hand, facing the sun on the left. h head, e eye, c its black collar, b body, s the lighter
# back, p pale throat and belly, f legs, t tail
LIZARD = {True: {
    'up': ['...hhh..................', '.hhehhc.................', 'hhhhhhcbs...............', '..pppcbbsss.............',
           '....pcbbbbsss...........', '...ff.pbbbbbss..........', '..ff.f..fffbbbtt........', '.ff..ff..ff..bttttt.....',
           '........ff......tttttttt'],
    'low': ['', '', '...hhh..................', '.hhehhcsss..............', 'hhhhhhcbbssss...........',
            '..pppcbbbbbbsss.........', '...fff.pbfffbbttt.......', '.fff..ff..ff.bttttt.....', '........ff......tttttttt'],
    'run1': ['', '', '', '...hhh..................', '.hhehhcssssss........tt.', 'hhhhhhcbbbbbbsstt..tttt.',
             '..pppfcbbbfffbbttttttt..', '....ff..ff..ff..ttt.....', '...f......f...f.........'],
    'run2': ['', '', '', '...hhh..................', '.hhehhcssssss...........', 'hhhhhhcbbbbbbssttt......',
             '..pppfcbbbffbbttttttttt.', '......ff..f.ff.tt...tttt', '.....f...f....f.........'],
    'turn': ['', '', '......hhhh..............', '.....hhehhc.............', '.....hhhhhcss...........',
             '......ppcbbbss..........', '.....ff.bbfbtt..........', '....ff..ff..tttttt......', '.......ff......ttttt....']},
          False: {
    'up': ['..hh..............', 'hhehc.............', 'hhhhcbss..........', '..ppcbbbss........', '..ff.pbbbbstt.....',
           '.ff.ff.ff..ttttt..', '......ff.....ttttt'],
    'low': ['', '', '..hhcss...........', 'hhehcbbsss........', 'hhhpcbbbbbsst.....', '..ff.ff.ffbtttt...', '.f..f..ff....ttttt'],
    'run1': ['', '', '..hhc.............', 'hhehcsssss......t.', 'hhhpcbbbbbsttttt..', '..ff..f.ff.ttt....', '.f...f....f.......'],
    'run2': ['', '', '..hhc.............', 'hhehcsssss........', 'hhhpcbbbbbstttttt.', '....ff.ff.f.tt..tt', '...f..f....f......'],
    'turn': ['', '', '....hhh...........', '...hhehc..........', '....hhcbss........', '....ffbbbtt.......', '...f..ff.ttttt....']}}
SKIN = {'h': '#2C6460', 'e': '#FFE7A4', 'c': '#160E22', 'b': '#1F4C54', 's': '#3C8478', 'p': '#C08A78', 'f': '#2A5A5A', 't': '#275A5C'}
HOME = {True: (22, 51), False: (23, 56)}
# what it does at each pose: (drawing, steps to the left of home, facing: 1 left, -1 right)
ACT = ([('up', 0, 1)] * 5 + [('low', 0, 1)] * 2 + [('up', 0, 1)] * 2 + [('low', 0, 1)] * 2 + [('up', 0, 1)] * 5
       + [('low', 0, 1), ('run1', 3, 1), ('run2', 6, 1), ('low', 8, 1)] + [('up', 8, 1)] * 4 + [('turn', 7, -1), ('run1', 5, -1),
       ('run2', 2, -1), ('low', 0, -1)] + [('turn', 0, 1), ('low', 0, 1)] + [('up', 0, 1)] * 2)


def lizard(im, art, p):
    drawing, gone, way = ACT[p]
    wide = 24 if art else 18
    rows = [row.ljust(wide, '.') for row in LIZARD[art][drawing]]
    x0, y0 = HOME[art]
    x0 -= gone if art else int(round(gone * .7))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in SKIN:
                im[y0 + j, x0 + (i if way > 0 else wide - 1 - i)] = arr(SKIN[ch])
    foot = rows[-1]
    y = y0 + len(rows)
    for i in range(1, wide - 1):                                  # its shadow, falling toward us
        x = x0 + (i if way > 0 else wide - 1 - i)
        if y < N and foot[max(0, i - 1):i + 2].strip('.'):
            im[y, x] = arr(ramp('ut_pink', 4))


# ---- what changes

def swell(p, late=0.0):
    """The morning's strength at pose p, 0..1: fullest at frame 0, it eases and comes back once a loop."""
    return .5 + .5 * np.cos(2 * np.pi * (p / BEATS - late))


def drift(im, art, p):
    """A thin haze that drifts through the canyons, one bank of it a loop."""
    r = (YY + .5 - HORIZON[art]) / DEEP[art]
    bank = np.cos(2 * np.pi * (XX / 64 - p / BEATS + .25 * vn(XX, r * 2, 14, 161) + r * .02))
    a = np.round(.42 * np.clip(bank, 0, 1) * np.exp(-((r - 7) / 3.6) ** 2) * 10) / 10
    return im * (1 - a[..., None]) + arr('#D8A8C4') * a[..., None]


_STILL = {}


def stills(art):
    if art not in _STILL:
        back = sky(art)
        mountains(back, art)
        front = np.zeros((N, N, 3)) - 1
        s = shape(art)
        front[s['face']] = near_face(art, s)[s['face']]
        rim(front, art)
        for x, y, n in SNOW[art]:
            front[y, x:x + n] = arr(ramp('ut_snow', 4.4))
            front[y, x + n - 1] = arr(ramp('ut_snow', 2.6))
        _STILL[art] = back, maze(art), s, front
    return _STILL[art]


def frame_at(p, art):
    back, (on, land), s, front = stills(art)
    im = back.copy()
    im[on] = land[on]
    buttes(im, art, (1.5 + 7 * swell(p, .04)) * (1 if art else .65))
    im[on] = drift(im, art, p)[on]
    cx = CROWN[art][0]
    im[s['under']] = underside(art, s, swell(p, np.abs(XX - cx) / 320))[s['under']]
    im[front[..., 0] >= 0] = front[front[..., 0] >= 0]
    lizard(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    rows = [(y, hexc(sky(False)[y, 30])) for y in range(0, 28)]
    skies = {'sunrise': rows[:26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep={c for _, c in rows[::2]} | {SKIN['e'], SKIN['s'], SKIN['c']})
    pk.finish(problems, code)
