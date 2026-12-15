"""art-deco-night: Ocean Drive, the Florida series' night scene.

The picture. A warm, clear night just after dusk on a beachfront street, seen from across the road. A short row of
three low Art Deco buildings runs away from us to the right, at a slight angle: a pink one, near and tall, a small
mint one and a pale blue one. Each has a rounded near corner, a stepped roofline and level "eyebrow" ledges over its
windows, and tubes of neon trace its ledges and the edge of its canopy: aqua on the pink wall, pink on the mint,
amber on the blue. The pink one has a flat-topped fin with two upright pink tubes of unlike height. The windows lie in
unlike groups, a few of them lit, and warm light comes from the ground floors. The neon washes the stucco, the pavement
and the road with its colour. Palms with full crowns stand at the kerb, their trunks and the undersides of their
fronds lit from below. The sky goes from deep blue to violet, with a few still stars. The buildings are invented: no
real facade, no name, sign or lettering anywhere.

Something alive. An open-top car in coral comes in from the left, its headlights sliding along the road ahead of it
and each building's neon colouring its bonnet and flanks in turn, and leaves at the right. The pink building's neon
then brightens one band at a time, canopy first, and eases back. The palms' fronds stir, a pixel at a time, and two
friends in present-day clothes stroll along the pavement.

The loop. 48 frames at 200 ms on the shared beat of three frames, two that may change and one that holds, so there
are 32 poses. Frame 0: the quiet street with the two friends. The car crosses in clean steps (CAR_IN, CAR_STEP); the
bands come up in turn (SEQ) and go back together (SEQ_OUT); then all is as in frame 0. The friends walk exactly one
panel's width a loop, so they come in at the right as they leave at the left.

How it is drawn. Each building is painted column by column: a height over the eye's level is scaled by the column's
distance from the vanishing point, so ledges, windows and tubes slope together, and they bend back round the near
corner. The raised parts of the rooflines are kept level. The tubes are collected apart, blurred twice and laid over
the walls by each wall's own colour, so the glow follows the neon as it brightens.

The face. Two storeys and lower roofs keep the buildings under the date, the palms stand in the side columns, and
nothing changes at x 10-54 above row 28. The art version brings the street closer: another storey, taller roofs.

The series' look (manatee_spring.py): its clock and date pair (TEXT) and its palm greens. This picture adds the
fl_deco_ ramps: the night sky, the pastel stucco (pink, mint, blue) from indigo shade to its lit side, window glass,
pavement, road and palm trunks.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'art-deco-night'
FRAMES, SPEED = 48, 200
META = {"title": "Ocean Drive", "category": "creative",
        "description": "Pastel art deco buildings glow with neon along Ocean Drive on a warm Florida night, palms "
                       "swaying as an open-top car cruises past. #florida #artdeco #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' own (manatee_spring.py): the palms' green
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    # the night sky just after dusk: deep blue overhead, indigo, violet, a last plum glow low down
    'fl_deco_sky': pk.make_ramp(['#101E66', '#1A2678', '#2C2C86', '#46328E', '#683C94', '#8E4A96', '#B46094']),
    # pastel stucco under night light: indigo shade, the pastel itself, its lit side
    'fl_deco_pink': pk.make_ramp(['#3A2258', '#6A3A72', '#A25A86', '#D6849C', '#F4AEB4', '#FFD6CC']),
    'fl_deco_mint': pk.make_ramp(['#1C2C5C', '#2C5476', '#48868E', '#74B8A6', '#A6DEC2', '#DCF8E0']),
    'fl_deco_blue': pk.make_ramp(['#1E2460', '#34488A', '#5478B4', '#80A8D6', '#B0D0EC', '#E0F2FA']),
    # window glass: unlit night blue to warm lamplight, through plum and rose
    'fl_deco_glass': pk.make_ramp(['#141A4C', '#26306C', '#4A3C7C', '#8E4C74', '#D87C58', '#FFB85C', '#FFE49C']),
    # pavement and road, taking the neon's colour
    'fl_deco_walk': pk.make_ramp(['#2A2458', '#4A3C74', '#74588E', '#A07CA0', '#D0A8B4', '#F6D8CC']),
    'fl_deco_road': pk.make_ramp(['#16143C', '#221E50', '#322A62', '#483874', '#665088']),
    # palm trunks lit from the foot
    'fl_deco_trunk': pk.make_ramp(['#2C2048', '#4C3458', '#7C5464', '#B08070', '#E8B888', '#FFE2B0']),
})
PINK, AQUA, AMBER = '#FF4FA8', '#38ECE8', '#FFA63C'
HOT = {PINK: '#FFA8D8', AQUA: '#B4FFF4', AMBER: '#FFE09A'}


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- noise and arrays (as in manatee_spring.py)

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


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def stamp(im, x0, y0, rows, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


def blur(a, sigma):
    """A soft glow: an N x N x 3 picture blurred by a Gaussian, dark beyond the panel's edges."""
    r = int(3 * sigma) + 1
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    k /= k.sum()
    p = np.pad(a, ((r, r), (r, r), (0, 0)), mode='edge')
    p = sum(w * p[i:i + N] for i, w in enumerate(k))
    return sum(w * p[:, i:i + N] for i, w in enumerate(k))


# ---- the street's geometry

VX = 190.0          # the facades' vanishing point lies far off to the right
FOOT = 52           # the pavement's back edge at the near building
KERB = 56           # the kerb's row; the road begins under it
LANE = 62
EYE = {True: 46, False: 47}


def scale(x):
    return (VX - x) / (VX - 8.0)


class Building:
    """One building: its wall runs from its rounded near corner (xc) to xr, and turns away to the left of xc down to
    xl. Heights v are in rows above the eye at the near building's corner."""

    def __init__(self, art, xl, xc, xr, wall, top, **kw):
        self.art, self.xl, self.xc, self.xr, self.wall, self.top = art, xl, xc, xr, wall, top
        self.__dict__.update(kw)

    def turn(self, x):
        """0 on the front, growing to 1 where the rounded corner turns out of sight."""
        return max(0.0, (self.xc - x) / max(1, self.xc - self.xl))

    def row(self, x, v):
        t = min(0.97, self.turn(x))
        s = scale(max(x, self.xc)) * (1 - 0.011 * (self.xc - self.xl) * (1 - math.sqrt(1 - t * t)))
        return int(round(EYE[self.art] - v * s))


def sky_stops(art):
    if art:
        return [(0, ramp('fl_deco_sky', 0.3)), (12, ramp('fl_deco_sky', 2.4)), (24, ramp('fl_deco_sky', 5.0)),
                (36, ramp('fl_deco_sky', 7.6)), (63, ramp('fl_deco_sky', 8.0))]
    return [(0, ramp('fl_deco_sky', 0.4)), (12, ramp('fl_deco_sky', 1.8)), (25, ramp('fl_deco_sky', 4.0)),
            (34, ramp('fl_deco_sky', 7.0)), (63, ramp('fl_deco_sky', 8.0))]


# Each storey: (glass foot, glass head, ledge) heights. lit: for each run of columns, how warm its glass is (a step of
# fl_deco_glass); runs are of unlike width, with a pier of wall between them. steps: the stepped roofline's raised
# parts, (first column, last column, height). tower: a flat-topped fin, (first column, last column, height).
# bays: the ground floor's glass, (first column, last column, warmth).
def buildings(art):
    blue = dict(wall='fl_deco_blue', neon=AMBER, tower=None, door=(56, 58), bays=[(50, 54, 5.4), (60, 68, 6.6)])
    mint = dict(wall='fl_deco_mint', neon=PINK, tower=None, door=(43, 45), bays=[(31, 35, 6.0), (37, 41, 7.6)])
    pink = dict(wall='fl_deco_pink', neon=AQUA, door=(18, 22), bays=[(-1, 8, 6.4), (10, 15, 7.8), (25, 28, 5.6)])
    if art:
        return [
            Building(art, 50, 53, 68, top=31, steps=[(57, 68, 34)], canopy=(6, 8),
                     storeys=[(11, 15, 16), (20, 24, 25)],
                     lit=[[(50, 55, 1), (57, 60, 8.5), (62, 68, 1.4)], [(50, 55, 8), (57, 60, 1), (62, 68, 1.4)]],
                     **blue),
            Building(art, 31, 35, 48, top=22, steps=[(37, 47, 25), (40, 46, 28)], canopy=(6, 8),
                     storeys=[(11, 15, 16)], lit=[[(31, 37, 8.2), (39, 41, 1.2), (43, 47, 1.0)]], **mint),
            Building(art, -1, 8, 29, top=39, steps=[(13, 27, 42)], tower=(17, 24, 45), canopy=(6, 8),
                     storeys=[(11, 15, 16), (20, 24, 25), (29, 33, 34)],
                     lit=[[(-1, 10, 1.0), (12, 15, 8.6), (26, 28, 1.2)], [(-1, 10, 8.2), (12, 15, 1.2), (26, 28, 7.4)],
                          [(-1, 6, 1.4), (8, 15, 1.0), (26, 28, 1.2)]], **pink),
        ]
    return [
        Building(art, 50, 53, 68, top=17, steps=[(57, 68, 19)], canopy=(5, 6), storeys=[(8, 11, 12)],
                 lit=[[(50, 55, 8), (57, 60, 1), (62, 68, 1.4)]], **blue),
        Building(art, 31, 35, 48, top=16, steps=[(37, 47, 18), (40, 46, 20)], canopy=(5, 6), storeys=[(8, 11, 12)],
                 lit=[[(31, 37, 8.2), (39, 41, 1.2), (43, 47, 1.0)]], **mint),
        Building(art, 4, 9, 29, top=19, steps=[(14, 27, 21)], tower=(17, 24, 23), canopy=(5, 6),
                 storeys=[(7, 9, 10), (13, 15, 16)],
                 lit=[[(-1, 10, 1.0), (12, 15, 8.6), (26, 28, 1.2)], [(-1, 10, 8.2), (12, 15, 1.2), (26, 28, 7.4)]],
                 **pink),
    ]


def draw_building(im, em, b):
    """Paint one building into im; em collects its neon tubes as {(x, y): (colour, band)}."""
    for x in range(max(0, b.xl), min(N - 1, b.xr) + 1):
        t = b.turn(x)
        lit = (4.2 if b.art else 5.0) + (0.8 if b.neon == PINK else 0) - 2.8 * t ** 1.3 - (0.8 if x == b.xr else 0)
        top, at = max([(b.top, x)] + [(h, a) for a, z, h in b.steps if a <= x <= z])
        tower = b.tower and b.tower[0] <= x <= b.tower[1]
        if tower:
            top = b.tower[2]
            lit += 1.6 if x == b.tower[0] else -1.4 if x == b.tower[1] else -0.2
        r0, foot = b.row(x, top), b.row(x, -(FOOT - EYE[b.art]))
        if tower or at != x:
            r0 = b.row(b.tower[0] if tower else at, top)              # raised parts are level: flat caps, no point
        for y in range(r0, foot + 1):
            h = (foot - y) / max(1, foot - r0)
            put(im, x, y, ramp(b.wall, lit - 1.7 * h))
        put(im, x, r0, ramp(b.wall, lit + 1.6))                       # the coping catches the light
        # the ground floor: warm glass in unlike bays over a low wall, and the open door
        c0, c1 = b.canopy
        g0 = b.row(x, c0) + 1
        warm = [w for a, z, w in b.bays if a <= x <= z]
        if b.door[0] <= x <= b.door[1]:
            for y in range(g0 + 1, foot + 1):
                edge = x in b.door[::b.door[1] - b.door[0] or 1]
                put(im, x, y, ramp('fl_deco_glass', (7.4 if edge else 8.4 if x == sum(b.door) // 2 else 10) - 1.6 * (y - g0) / (foot - g0)))
        elif warm:
            for y in range(g0, foot - 2):
                u = (y - g0) / max(1, foot - 3 - g0)
                low = 1.5 * (vn(x * 1.3, 0, 3.0, 5) > 0.5) * (u > 0.6)        # tables and plants inside
                put(im, x, y, ramp('fl_deco_glass', warm[0] - 2.0 * t - 0.8 * u - low))
        # the canopy over it, its edge a tube of neon
        yc = b.row(x, c1)
        put(im, x, yc, ramp(b.wall, lit + 2.2))
        for y in range(yc + 1, b.row(x, c0) + 1):
            put(im, x, y, ramp(b.wall, lit - 2.6))
        em[(x, yc + 1)] = (b.neon, 0)
        if tower:
            if b.art:
                em[(x, r0 + 1)] = (b.neon, 9)
            continue
        for i, (v0, v1, vl) in enumerate(b.storeys):
            for (a, z, warm) in b.lit[i]:
                if a <= x <= z:
                    y0, y1 = b.row(x, v1), b.row(x, v0)
                    for y in range(y0, y1 + 1):
                        u = (y - y0) / max(1, y1 - y0)
                        w = warm + (0.6 * (1 - u) if warm > 4 else 0.9 * (1 - u)) - 1.4 * t * (warm > 4)
                        put(im, x, y, ramp('fl_deco_glass', w))
            yl = b.row(x, vl)
            if i == 2 and x > b.tower[1]:
                continue                                              # the palm's crown hides this end
            em[(x, yl)] = (b.neon, i + 1)                             # the eyebrow ledge, its edge a tube
            if b.art:
                put(im, x, yl + 1, ramp(b.wall, lit - 2.4))           # and the shade under it
        if b.neon != AQUA:
            em[(x, r0 + 1)] = (b.neon, 9)
    if b.tower:
        a, z, v = b.tower
        r0 = b.row(a, v)
        for x, drop in ((a + 2, 3), (a + 5, 8)):
            for y in range(r0 + (drop if b.art else 1 + drop // 3), b.row(x, b.canopy[1] + (3 if b.art else 2))):
                em[(x, y)] = (PINK, 8)


# ---- the pavement and the road

def ground(im, art):
    bs = buildings(art)
    for x in range(N):
        back = int(round(EYE[art] + (FOOT - EYE[art]) * scale(x)))
        for y in range(back + 1, N):
            if y < KERB:
                put(im, x, y, ramp('fl_deco_walk', 4.6 - 0.35 * (y - back) - 0.5 * ((x + 2 * y) % 9 == 0)))
            elif y == KERB:
                put(im, x, y, ramp('fl_deco_walk', 7.0))
            else:
                put(im, x, y, ramp('fl_deco_road', 5.4 - 0.3 * (y - KERB)))
                if y == LANE and (x + 3) % 14 < 7:                    # the lane's broken line
                    put(im, x, y, ramp('fl_deco_walk', 6.6))
    return bs


def pools(bs):
    """The colour each column of the ground takes from the building over it: an N x 3 array, soft across."""
    col = np.zeros((N, 3))
    for b in bs:
        for x in range(max(0, b.xl), min(N, b.xr + 1)):
            col[x] = arr(b.neon)
            if b.door[0] - 1 <= x <= b.door[1] + 1:
                col[x] = arr('#FFC070')
    k = np.exp(-0.5 * (np.arange(-6, 7) / 2.2) ** 2)
    k /= k.sum()
    p = np.pad(col, ((6, 6), (0, 0)), mode='edge')
    return sum(w * p[i:i + N] for i, w in enumerate(k))


# ---- palms

# the warm light from the pavement on the fronds' undersides
UPLIGHT = '#E0E478'
# fronds: the angle each leaves the crown at (degrees, 90 up), its length, how far it droops
FRONDS = [(168, 1.0, .75), (140, 1.02, .62), (112, .86, .45), (84, .78, .35), (58, .9, .48), (34, 1.04, .62),
          (8, 1.0, .75), (200, .8, .55), (-22, .8, .55)]


def palm(im, x0, foot, x1, top, size, p, seed, glow):
    """A palm from its foot to its crown: a curved trunk 2 px thick lit from the pavement, and a full crown of
    drooping fronds, lit along their undersides."""
    n = foot - top
    for i in range(n + 1):
        u = i / n
        x = x0 + (x1 - x0) * u ** 1.7
        y = foot - i
        s = 8.4 - 6.0 * u ** 0.7 + (0.8 if i % 3 == 0 else 0)
        a = int(round(x))
        put(im, a, y, ramp('fl_deco_trunk', s))
        put(im, a + 1, y, ramp('fl_deco_trunk', s - 2.6))
        if i < 2:
            put(im, a - 1, y, ramp('fl_deco_trunk', s - 1))
    order = [7, 8, 3, 2, 4, 1, 5, 0, 6]
    for j in order:
        ang, ln, droop = FRONDS[j]
        stir = STIR[(p - j - 3 * seed) % BEATS]
        L = size * ln
        a = math.radians(ang)
        m = int(L * 2.2)
        seen = set()
        for i in range(m + 1):
            u = i / m
            fx = x1 + 0.5 + math.cos(a) * L * u + stir * u * u * 1.1
            fy = top - math.sin(a) * L * u + droop * L * u * u * 1.15
            q = (int(math.floor(fx)), int(round(fy)))
            if q[0] in seen and abs(math.cos(a)) > 0.35:
                continue
            seen.add(q[0])
            put(im, *q, ramp('fl_palm', 6.2 + 1.8 * u))
            d = 1 + (size > 6 and 0.2 < u < 0.8) + (size > 7 and .3 < u < .75 and q[0] % 3 != 0)
            if u > 0.93:
                d = 0
            for e in range(1, int(d) + 1):
                c = arr(ramp('fl_palm', 4.0 - 0.7 * e + 2.2 * (e == int(d))))
                put(im, q[0], q[1] + e, c + (arr(glow) - c) * (0.30 if e == int(d) else 0.08))
    put(im, x1, top, ramp('fl_deco_trunk', 3.4))
    put(im, x1 + 1, top, ramp('fl_deco_trunk', 2.4))


# the breeze: each frond leans a pixel at its tip and comes back, twice a loop
STIR = [0] * BEATS
for _a in (4, 19):
    for _i, _s in enumerate((.5, 1, 1, 1, .5)):
        STIR[_a + _i] = _s


# ---- the car and the walkers

CAR = ['...........kk...qq..........',
       '...........kkf..qqf..w......',
       '..........cccc.jjjj...w.....',
       '.hHHHHHHHuuuuuuuuuuuuuwHHHHh..',
       'hBBBBBBBBBBBBBBBBBBBBBBBBBBBl',
       'rBBBBBBBBBBBBBBBBBBBBBBBBBBBl',
       'DDDDDDDDDDDDDDDDDDDDDDDDDDDD.',
       '..DDDDDDDDDDDDDDDDDDDDDDDD...']
CAR_LEN = 28
CAR_IN, CAR_STEP, CAR_FROM = 2, 5, -42
CAR_ROW = 53


def car_x(p):
    x = CAR_FROM + CAR_STEP * (p - CAR_IN)
    return x if p >= CAR_IN and x < N + 4 else None


def car(im, p, pool):
    x = car_x(p)
    if x is None:
        return
    base = CAR_ROW + 9
    # the headlights' light on the road ahead
    for yy in range(KERB + 1, N):
        for xx in range(x + CAR_LEN, x + CAR_LEN + 18):
            d = (xx - x - CAR_LEN) / 17.0
            h = 1.2 + 2.6 * d
            a = max(0.0, 1 - abs(yy - (base - 1)) / (h + 0.8)) * (1 - d) ** 0.8
            put(im, xx, yy, '#FFDC98', 0.92 * a)
    for xx in range(x + 3, x + CAR_LEN - 4):                          # its shadow, and its colour in the road's sheen
        put(im, xx, base - 2, '#14122C', 0.85)
        put(im, xx, base - 1, '#14122C', 0.7)
        put(im, xx, base, '#14122C', 0.4)
        put(im, xx, base + 1, '#C8503C', 0.30)
    paint = {'h': '#FF9A6C', 'H': '#FF8A58', 'B': '#E8583C', 'D': '#A03044', 'u': '#3A1838', 'w': '#BFE6F0',
             'k': '#2A1830', 'q': '#8A5030', 'f': '#E8A880', 's': '#E8A880', 'c': '#F4ECDC', 'j': '#2E6E9C',
             'l': '#FFF6D0', 'r': '#FF3850'}
    for j, row in enumerate(CAR):
        for i, ch in enumerate(row):
            if ch in paint and 0 <= x + i < N:
                c = arr(paint[ch])
                w = {'H': 0.5, 'h': 0.5, 'B': 0.22 if j == 4 else 0.08}.get(ch, 0.0)
                put(im, x + i, CAR_ROW + j, c + (pool[x + i] - c) * w)
    for cx in (5, 21):
        for dy, (a, z) in enumerate(((1, 2), (0, 3), (0, 3), (1, 2))):
            for i in range(a, z + 1):
                put(im, x + cx + i - 1, CAR_ROW + 5 + dy, '#14122C')
        for i in (0, 1):
            for dy in (1, 2):
                put(im, x + cx + i, CAR_ROW + 5 + dy, '#A8A4C0')


WALK = [['kk', 'sk', 'cc', 'cc', 'cc', 'tt', 'tt'], ['kk', 'sk', 'cc', 'cc', 'cc', 'tt', 't.t']]
WALKERS = [(0, '#2A1830', '#FFF0DC', '#2C3C80'), (4, '#6A3428', '#E0447C', '#3A2458')]
WALK_X0 = 46


def walkers(im, art, p):
    """Two friends stroll to the left, a panel's width a loop, so they leave at one edge as they come in at the
    other."""
    for off, hair, coat, legs in WALKERS:
        x = (WALK_X0 - 2 * p + off) % N
        for xx in (x, x - N):
            stamp(im, xx, 47, WALK[p % 2], {'k': hair, 's': '#C88868', 'c': coat, 't': legs})


# ---- one pose

# each band of the near building brightens in turn, canopy first, and all ease back together
SEQ = {0: 12, 1: 15, 2: 18, 3: 21}
SEQ_OUT = 26


def level(band, p):
    if band not in SEQ:
        return 0.0
    up = sstep((p - SEQ[band]) / 4.0)
    return float(up * (1 - sstep((p - SEQ_OUT) / 4.0)))


# a few still stars
STARS = [(5, 3), (57, 7), (61, 2), (46, 4), (52, 12), (38, 2)]
_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y] = arr(pk.stops_colour(sky_stops(art), y))
        for x, y in STARS:
            if art or not 11 < x < 53:
                put(im, x, y, '#C8C4F4', 0.55)
        for x in range(N):                                            # a low dark hedge closes the gaps
            for y in range(EYE[art] - 5 + x % 2, FOOT + 1):
                put(im, x, y, ramp('fl_palm', 1.4 + 0.5 * (y - EYE[art] < -3)))
        bs = ground(im, art)
        tubes = []
        for b in bs:
            em = {}
            draw_building(im, em, b)
            tubes.append((b, em))
        _STILL[art] = (im, bs, tubes)
    return _STILL[art]


def lit_scene(art, levels):
    """The street with its neon on: levels, how much brighter each band of the near building is (0..1)."""
    base, bs, tubes = still(art)
    im = base.copy()
    em = np.zeros((N, N, 3))
    core = {}
    for b, t in tubes:
        hero = b is bs[-1]
        for (x, y), (c, band) in t.items():
            if not (0 <= x < N and 0 <= y < N):
                continue
            g = levels.get(band, 0.0) if hero else 0.0
            em[y, x] = arr(c) * (0.4 if band == 8 else 0.7 + 0.9 * g)
            core[(x, y)] = pk.mix(c, HOT[c], 0.25 + 0.75 * g)
    halo = 1.5 * blur(em, 1.1) + 1.0 * blur(em, 3.2)
    albedo = 0.18 + 0.5 * im / 255.0
    im = im + halo * albedo * np.clip((58 - YY) / 6, 0, 1)[..., None]
    pool = pools(bs)
    up = 0.25 * sum(levels.values()) / len(levels)
    for y in range(FOOT - 2, N):
        for x in range(N):
            back = int(round(EYE[art] + (FOOT - EYE[art]) * scale(x)))
            if y <= back:
                continue
            if y <= KERB:
                a = 0.25 if y < KERB else 0.12
            else:                        # on the road the light lies in level broken bars, fading toward us
                a = 0.66 * (1 - (y - KERB) / 9.0) * float(0.35 + 0.65 * sstep(1.8 * vn(x, y * 4.1, 7.0, 11) - 0.4))
            near = 1.0 + up * (x <= bs[-1].xr + 2)
            put(im, x, y, pool[x], min(0.8, a * near))
    for (x, y), c in core.items():
        put(im, x, y, c)
    return np.clip(im, 0, 255)


_LIT = {}


def frame_at(p, art):
    """The picture at pose p."""
    levels = {b: round(level(b, p), 3) for b in SEQ}
    key = (art, tuple(levels.values()))
    if key not in _LIT:
        _LIT[key] = lit_scene(art, levels)
    im = _LIT[key].copy()
    if not art:                          # nothing beside the clock changes
        calm = (YY < 28) & (XX >= 10) & (XX <= 54)
        zero = (art, (0.0,) * len(SEQ))
        if zero not in _LIT:
            _LIT[zero] = lit_scene(art, {b: 0.0 for b in SEQ})
        im[calm] = _LIT[zero][calm]
    pool = pools(still(art)[1])
    walkers(im, art, p)
    if art:
        palm(im, 30, 55, 33, 11, 10, p, 1, UPLIGHT)
        palm(im, 59, 54, 60, 14, 8, p, 2, UPLIGHT)
    else:
        palm(im, 2, 55, 1, 18, 7, p, 0, UPLIGHT)
        palm(im, 59, 55, 62, 16, 7, p, 2, UPLIGHT)
    car(im, p, pool)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'street')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(art), y) for art in (False, True) for y in range(0, 37, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'night': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
