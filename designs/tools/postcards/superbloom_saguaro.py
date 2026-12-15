"""superbloom-saguaro: Desert in Bloom, the first design of the Arizona series.

The picture. Late afternoon in the Sonoran Desert after a wet winter. A hillside pours down toward us in rivers of
bloom: orange poppies and purple lupine in broad masses, narrow at the crest and widening as they come, parted by
seams of grey-green leaves, with single cups and spikes standing out only nearer to us. Saguaros of unlike shapes
stand above it at different distances: a plain young club, one with a short arm, specks on the crest, and a great one
close by, ribbed, its sunny side edged in gold and its other side blue-green. Behind lies a range of violet mountains,
rose where the sun strikes their spurs, under a sky of deep blue that warms quickly to a pale horizon. Across the foot
of the slope runs a bare sandy gap with two red sandstone boulders, and in front of it stand the nearest flowers, each
drawn by hand. The low sun comes from the left.

Something alive. A Gambel's quail family scurries across the gap: the cock in front, with his chestnut cap, black face
and curled topknot leaning forward, five chicks, and the hen behind. They go in four short runs with stops between;
the chicks peck while they wait. The birds run behind the near flowers. A breeze crosses the hill once as one
wide wave of light, bending each near flower a pixel as it passes; a pale yellow butterfly leaves the lupine, flits
over the slope and settles again; and the sun on the cactus ribs warms a little and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the family in the middle of the gap, the air still. Each
bird runs LAP columns in a loop, off the right edge and in again from the left, so the family is back in its places as
the loop ends. The birds are fixed hand-drawn sprites moved by whole pixels, never turned.

The Arizona series' shared look, for the designs that follow. Light: a low warm desert gold from one side, red rock and
violet dusk; never flat midday glare. Lit edges go gold, shade goes blue-green or violet, and distance goes violet.
Clock and date: a warm white clock and a soft apricot-gold date (TEXT) on the still sky, no box. They read at 4.5:1 or
better wherever the sky behind them (rows 4-25) stays at or below step 3.4 of az_sky by day or step 4.0 of az_dusk
at dusk; the date is the one that sets the limit. This face reads at 8.0:1 and 5.8:1 at worst on its day sky, and the
pair at 7.5:1 and 5.5:1 on SKY_DUSK, the dusk sky the later designs can start from. Frame-0 luma about 92-110. The ramps
(11 steps each, shadow .. full light, make_ramp()):

    az_sky      a clear desert day: deep blue overhead, periwinkle, a breath of rose, a warm pale horizon
    az_dusk     dusk: violet, plum, rose, coral, gold
    az_rock     red sandstone: violet-brown shade, brick, a lit orange-red, a pale gold edge
    az_sand     washes and bare ground: mauve in shade, rose-tan, warm gold, cream
    az_cactus   saguaro and other cactus: blue-green shade, green, an olive-gold lit side (steps 8-10 for the rim)
    az_scrub    sage, palo verde and leaves: teal shade, grey-green, a sunlit yellow-green
    az_poppy    Mexican gold poppies: rust, pure orange, glowing gold (step 5 a mass, 7-9 a lit petal)
    az_lupine   desert lupine: indigo, violet, lilac, a pale pink tip (step 5 a mass, 7-9 a lit tip)
    az_far      mountains far off: deep violet in shade, hazy mauve, rose where the sun strikes

The face. The clock and the date sit on still deep-blue sky. Above row 28 the saguaros keep to the side columns
(x 0-9 and 55-63), and nothing changes at x 10-54 above row 28. The art version raises the hill, brings the great
saguaro in off-centre before it, with three arms leaving the trunk at three heights, and gives the flowers the rest.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'superbloom-saguaro'
FRAMES, SPEED = 48, 200
META = {"title": "Desert in Bloom", "category": "nature",
        "description": "Saguaros stand over a hillside of orange poppies and purple lupine in the low Arizona sun, "
                       "while a Gambel's quail family scurries through. #arizona #saguaro #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

# ---- the Arizona series' light: low warm gold from one side, violet distance, a deep blue sky warm at its foot

pk.register_ramps({
    # a clear desert day: deep blue overhead, through periwinkle and a breath of rose to a warm pale horizon
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # dusk: violet through rose and coral to gold
    'az_dusk': pk.make_ramp(['#1E1450', '#3E1E6A', '#6C2C7C', '#A23E7E', '#D65C74', '#F48664', '#FFB25C', '#FFD88A']),
    # red sandstone: violet-brown in shade, brick, lit orange-red, a gold edge
    'az_rock': pk.make_ramp(['#321634', '#5C2440', '#8E3640', '#BE5040', '#E07448', '#F69E62', '#FFCE92']),
    # desert sand: mauve in shade, rose-tan, warm gold, cream
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    # saguaro: blue-green in shade, a warm olive-gold where the low sun rakes the ribs
    'az_cactus': pk.make_ramp(['#0C2230', '#143840', '#1E5048', '#34704E', '#629450', '#A8B85C', '#F2DE8C']),
    # sage, palo verde and the leaves under the flowers: teal shade, grey-green, yellow-green
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    # Mexican gold poppies: deep rust, pure orange, glowing gold
    'az_poppy': pk.make_ramp(['#7A2214', '#B83A10', '#E65A0C', '#FA7E14', '#FF9E2A', '#FFC04E', '#FFE492']),
    # desert lupine: deep indigo, violet, lilac, a pale pink tip
    'az_lupine': pk.make_ramp(['#22164E', '#3C267E', '#5C3CAA', '#7E58CA', '#A47EE0', '#CAA8EE', '#F0D6F6']),
    # mountains far off: deep violet, hazy mauve, rose where the sun strikes
    'az_far': pk.make_ramp(['#33285E', '#4A3A7C', '#665298', '#866EAE', '#AA8CBE', '#D0ACC4', '#F0CCC4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the series' skies


def sky_stops(art):
    """Top to bottom: deep blue overhead and behind the clock and date, then warming quickly to the pale horizon.
    The art version, with less sky, warms sooner."""
    if art:
        return [(0, ramp('az_sky', 1.0)), (7, ramp('az_sky', 2.0)), (11, ramp('az_sky', 3.4)),
                (14, ramp('az_sky', 6.0)), (17, ramp('az_sky', 8.0)), (63, ramp('az_sky', 8.6))]
    return [(0, ramp('az_sky', 1.0)), (10, ramp('az_sky', 1.5)), (19, ramp('az_sky', 2.1)), (25, ramp('az_sky', 2.6)),
            (27, ramp('az_sky', 5.0)), (29, ramp('az_sky', 7.6)), (31, ramp('az_sky', 8.4)),
(63, ramp('az_sky', 8.6))]


# a violet-to-gold dusk for the series' later designs: its rows 4-25 are what the pair must read on
SKY_DUSK = [(0, ramp('az_dusk', 0.6)), (12, ramp('az_dusk', 1.8)), (25, ramp('az_dusk', 3.4)),
            (38, ramp('az_dusk', 6.5)), (63, ramp('az_dusk', 9.0))]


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
MATS = ['az_scrub', 'az_poppy', 'az_lupine', 'az_sand', 'az_rock', 'az_cactus', 'az_far']
SCRUB, POPPY, LUPINE, SAND, ROCK, CACTUS, FAR = range(7)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)


class Picture:
    """The land as materials: each pixel a ramp, a step on it, how much the breeze's light moves it and how much
    of the far haze lies over it. `on` marks the pixels painted at all (the rest is sky)."""

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step = np.zeros((N, N))
        self.sway = np.zeros((N, N))          # 1: a flower, lit by the passing breeze
        self.rib = np.zeros((N, N))           # 1: a cactus's sunny side, warmed by the sun
        self.haze = np.zeros((N, N))
        self.on = np.zeros((N, N), bool)

    def copy(self):
        p = Picture()
        for k, v in self.__dict__.items():
            setattr(p, k, v.copy())
        return p

    def put(self, x, y, mat, step, sway=0.0, rib=0.0, haze=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.mat[y, x], self.step[y, x], self.sway[y, x] = mat, step, sway
            self.rib[y, x], self.haze[y, x], self.on[y, x] = rib, haze, True

    def render(self, sky, breeze, warm):
        s = np.clip(self.step + self.sway * breeze + self.rib * warm, 0, 9.9999)
        i = np.floor(s).astype(int)
        t = (s - i)[..., None]
        c = _TABLE[self.mat, i] * (1 - t) + _TABLE[self.mat, i + 1] * t
        c = c + (arr(HAZE) - c) * self.haze[..., None]
        return np.where(self.on[..., None], c, sky)


HAZE = '#C69CC0'


# ---- the layout of each version

# ridge: the hill's crest (x, row), a soft curve; fan: the column the rivers of flowers
# fall from; gap: the sandy gap's middle row and half-height
LAY = {
    True: dict(ridge=[(-6, 28.0), (8, 27.5), (22, 28.5), (36, 26.0), (50, 22.5), (70, 20.5)], fan=58.0,
               gap=(50.6, 5.0)),
    False: dict(ridge=[(-6, 35.8), (8, 35.4), (22, 36.2), (36, 34.0), (50, 31.6), (70, 29.6)], fan=60.0,
                gap=(52.4, 4.6)),
}


def curve(pts, x):
    """A smooth curve through points (x, y), at x: cosine-eased between them."""
    x = np.asarray(x, float)
    px, py = [p[0] for p in pts], [p[1] for p in pts]
    d = np.gradient(np.array(py), np.array(px))
    out = np.full(x.shape, float(py[-1]))
    for i in range(len(pts) - 1):
        h = px[i + 1] - px[i]
        t = (x - px[i]) / h
        m = (t >= 0) & (t <= 1)
        v = ((2 * t ** 3 - 3 * t ** 2 + 1) * py[i] + (t ** 3 - 2 * t ** 2 + t) * h * d[i]
             + (-2 * t ** 3 + 3 * t ** 2) * py[i + 1] + (t ** 3 - t ** 2) * h * d[i + 1])
        out = np.where(m, v, out)
    return out


def ridge(art, x):
    return curve(LAY[art]['ridge'], x)


def near(art, x, y):
    """How near a place on the slope is: 0 at the crest, 1 at the panel's foot."""
    r = ridge(art, x)
    return np.clip((np.asarray(y, float) - r) / (63 - r), 0, 1)


# ---- the rivers of flowers

def drift(art, x, y):
    """Which flower grows at (x, y): rivers that start narrow at the crest, pour down the slope in a long curve and
    widen toward us, wandering and parting as they come. Returns POPPY, LUPINE or SCRUB."""
    v = float(near(art, x, y))
    fx = LAY[art]['fan']
    # across the slope: 0 under the fan's head, growing to the left; the rivers bend as they fall
    a = (fx - x + 15.0 * math.sin(2.6 * v + 0.2)) / (0.42 + 0.95 * v)
    a += 7.0 * (float(vn(x, y * 1.4, 11.0, 5)) - 0.5) + 2.5 * (float(vn(x, y, 3.5, 6)) - 0.5)
    for edge, kind in RIVERS:
        if a < edge:
            return kind
    return POPPY


RIVERS = [(-4, LUPINE), (9, POPPY), (12, SCRUB), (21, LUPINE), (38, POPPY), (41, SCRUB), (51, LUPINE), (68, POPPY),
          (71, SCRUB), (82, LUPINE), (104, POPPY), (116, LUPINE)]


def gap_row(art, x):
    """The gap's middle row at column x: it dips a little toward the right, following the hill."""
    return LAY[art]['gap'][0] + 0.05 * (x - 32) + 1.5 * np.sin((x - 16) / 11.0)


def in_gap(art, x, y):
    """The sandy gap: a bare patch lying across the slope, open on the left and closing to the right, its edges
    wandering in tongues and bays. > 0 inside, in rows from the edge."""
    c, h = gap_row(art, x), LAY[art]['gap'][1]
    h = h * (1.0 - 0.8 * smoothstep((x - 46) / 18.0) - 0.15 * smoothstep((14 - x) / 16.0))
    side = 0 if y < c else 40                               # the two edges wander apart from each other
    h += 2.4 * (float(vn(x, side, 7.0, 21)) - 0.5) + 2.2 * (float(vn(x, side, 2.6, 24)) - 0.5)
    return h - abs(y + 0.5 - c)


def form(art, x, y):
    """The slope's own light: long soft folds down the hill, their left sides turned to the low sun."""
    v = float(near(art, x, y))
    fx = LAY[art]['fan']
    a = (fx - x + 15.0 * math.sin(2.6 * v + 0.2)) / (0.42 + 0.95 * v)
    return (-0.45 if art else 0.0) + 1.1 * math.sin(a / 9.5 + 0.7) + 0.9 * (float(vn(x, y, 9.0, 31)) - 0.5)


def slope(P, art):
    """The hillside: the rivers of bloom in broad masses, their tones in soft level streaks that grow finer toward the
    crest, leaves showing through in clumps; nearer, single cups and little spikes stand out of the mass."""
    rnd = np.random.RandomState(11)
    for x in range(N):
        r = float(ridge(art, x))
        for y in range(int(round(r)), N):
            v = float(near(art, x, y))
            g = in_gap(art, x, y)
            hz = 0.30 * (1 - v) ** 2
            f = form(art, x, y)
            if g > 0:
                s = 5.5 + 1.4 * (float(vn(x, y * 2.2, 7.0, 22)) - 0.5) - 0.8 * (float(vn(x, y, 3.0, 23)) > 0.68)
                if g < 1.2 and y < gap_row(art, x):
                    s = 3.2                                # the shade under the flowers above
                P.put(x, y, SAND, s)
                continue
            kind = drift(art, x, y)
            size = 1.6 + 2.2 * v
            streak = float(vn(x / 1.7, y, size, 13)) - 0.5
            leaf = float(vn(x * 0.8, y * 1.2, 1.5 + 1.6 * v, 14))
            if y > gap_row(art, x):
                f -= 1.5                                   # the mass behind the near flowers, in their shade
            low = y > gap_row(art, x)
            if low and y < 58 + 2 * math.sin(x / 3.0):
                kind = SCRUB                               # the leaves the near flowers stand out of
            lush = 0.25 if low else 0.10 * v
            if kind == SCRUB or leaf < 0.20 + lush or -0.9 < g:
                P.put(x, y, SCRUB, 3.6 + f + 2.0 * streak, 0.5, haze=hz)
            elif kind == POPPY:
                P.put(x, y, POPPY, 4.9 + f + 2.6 * streak, 1, haze=hz)
            else:
                P.put(x, y, LUPINE, 4.6 + f + 2.6 * streak, 1, haze=hz)
    # cups and spikes, in loose ranks, from the middle distance down
    y = float(ridge(art, np.arange(N)).min()) + 8
    while y < 64:
        x = rnd.uniform(0, 3)
        v0 = max(0.0, min(1.0, (y - 30) / 33))
        while x < N:
            xi, yi = int(round(x)), int(round(y + rnd.uniform(-1, 1)))
            x += rnd.uniform(2.2, 4.0) + 1.2 * v0
            if yi > gap_row(art, xi) or yi <= ridge(art, xi) + 5 or in_gap(art, xi, yi + 1) > -1.2:
                continue
            kind, v, f = drift(art, xi, yi), float(near(art, xi, yi)), form(art, xi, yi)
            if kind == POPPY:
                P.put(xi, yi, POPPY, 7.2 + f, 1)
                if v > 0.45:
                    P.put(xi + 1, yi, POPPY, 6.6 + f, 1)
                    P.put(xi + 1, yi + 1, POPPY, 2.8 + f, 1)
                    P.put(xi, yi + 1, POPPY, 4.4 + f, 1)
            elif kind == LUPINE:
                P.put(xi, yi, LUPINE, 7.4 + f, 1)
                if v > 0.45:
                    P.put(xi, yi + 1, LUPINE, 6.0 + f, 1)
                    P.put(xi + 1, yi + 1, LUPINE, 2.8 + f, 1)
        y += 1.5 + 1.2 * v0


# ---- the far mountains

PEAKS = {
    True: ([(-4, 17), (4, 14.5), (9, 12), (12, 13.2), (17, 10.5), (21, 13), (26, 15.5), (31, 14), (37, 17), (46, 18),
            (54, 15.5), (59, 13.5), (63, 15), (70, 17)],
           [(-4, 22), (6, 20.5), (13, 22.5), (20, 21), (28, 23), (38, 21.5), (48, 20.5), (70, 20)]),
    False: ([(-4, 29), (3, 26), (8, 27.4), (14, 31), (19, 29.6), (24, 28.4), (28, 30.4), (33, 31.6), (39, 29.6),
             (44, 31.4), (50, 30.8), (55, 28), (60, 26), (70, 28)],
            [(-4, 32.4), (6, 31.8), (13, 33.4), (20, 32.6), (28, 33.6), (38, 32.6), (48, 32), (70, 30)]),
}


def mountains(P, art):
    """Two violet ranges: a far one of rugged peaks with sunlit rose on their left faces and violet gullies, and low
    foothills before it, hazier at the foot."""
    back, front = PEAKS[art]
    for x in range(N):
        t = float(np.interp(x, [p[0] for p in back], [p[1] for p in back])) + 0.9 * (float(vn(x, 3, 2.2, 41)) - 0.5)
        for y in range(int(round(t)), 46):
            d = y - t
            g = float(vn(x + 0.8 * d, y * 0.45, 2.6, 42))            # gullies slanting down from the crest
            # the spurs splay out from the summits: each place takes the slope of the crest up and to its left
            e = np.interp([x - 0.55 * d - 1.5, x - 0.55 * d + 1.5], [q[0] for q in back], [q[1] for q in back])
            rise = float(e[0] - e[1])                   # > 0: the crest climbs to the right, so it faces the sun
            s = 4.0 + 1.9 * np.clip(rise, -1, 1) + 2.2 * (g - 0.5) + 0.12 * d
            P.put(x, y, FAR, min(7.6, s))
        t = float(curve(front, x)) + 0.8 * (float(vn(x, 9, 3.0, 43)) - 0.5)
        for y in range(int(round(t)), 46):
            P.put(x, y, FAR, 2.8 + 0.14 * (y - t) + 1.0 * (float(vn(x + y, y, 3.0, 44)) - 0.5))


# ---- the saguaros

def tube(P, path, r0, r1, ribs, warm=1.0, clip=None, foot=64):
    """One limb of a saguaro: a ribbed tube along a path of points, radius r0 at its foot to r1 at its rounded tip,
    lit from the left: a gold edge, warm green, then blue-green shade, with darker grooves between the ribs."""
    pts = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) * 4))
        for i in range(n):
            pts.append((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, (x1 - x0), (y1 - y0)))
    pts.append((path[-1][0], path[-1][1], *pts[-1][2:]))
    m = len(pts)
    cells = []
    for y in range(N):
        for x in range(N):
            best = None
            for i, (px, py, tx, ty) in enumerate(pts):
                r = r0 + (r1 - r0) * i / (m - 1)
                dx, dy = x + 0.5 - px, y + 0.5 - py
                d = math.hypot(dx, dy)
                if d <= r and (best is None or d / r < best[0]):
                    best = (d / r, dx, dy, tx, ty, r)
            if best is None or y > foot or (clip and not clip(x, y)):
                continue
            _, dx, dy, tx, ty, r = best
            ln = math.hypot(tx, ty)
            # across the limb: -1 its sunny (left or upper) edge, 1 its shaded one
            c = (dx * -ty + dy * tx) / ln / r
            c = max(-0.999, min(0.999, c))
            k = (math.asin(c) / math.pi + 0.5) * ribs       # ribs look narrower toward the edges
            cells.append((x, y, c, (k % 1.0) > 0.5 and abs(c) < 0.9, warm * max(0.0, 0.9 - 1.0 * (c + 1))))
    own = {(x, y) for x, y, *_ in cells}
    for x, y, c, groove, w in cells:
        s = 4.6 - 2.6 * c - (1.7 if groove else 0.0)
        if (x - 1, y) not in own and c < -0.2:          # the sun's gold edge
            s, w = 8.8, warm
        elif (x + 1, y) not in own:
            s = 1.6
        P.put(x, y, CACTUS, max(1.0, s), 0, w)


# small saguaros, drawn by hand: g gold edge, l lit green, m middle, d shade
SMALL = {
    # a tall one with a single arm on the right
    'onearm': ['.lm..', 'gmd..', 'gmd..', 'gmd.l', 'gmd.m', 'gmd.m', 'gmdmd', 'gmmd.', 'gmd..', 'gmd..', 'gmd..',
               'gmd..'],
    # a young one with no arms, a plain club
    'young': ['.m.', 'gmd', 'gmd', 'gmd', 'gmd', 'gmd', '.md'],
    # far off, one short arm on the left
    'far': ['..l.', '..md', 'l.md', 'mmmd', '..md', '..md', '..md'],
    'speck': ['l', 'm', 'm', 'd'],
}
LEG = {'g': 8.6, 'l': 6.6, 'm': 4.0, 'd': 2.0}


def small(P, name, x, foot, haze=0.0):
    rows = SMALL[name]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in LEG:
                P.put(x + i, foot - len(rows) + 1 + j, CACTUS, LEG[ch], 0, 0.6 if ch in 'gl' else 0, haze)


def shadow(P, art, x, y, ln, w, drop=0.22):
    """The long shadow a saguaro lays across the flowers, away from the low sun."""
    for i in range(int(ln)):
        yy = y + drop * i
        for j in range(N):
            c = abs(j + 0.5 - yy)
            if c < w / 2 + 0.3 and 0 <= x + i < N and P.on[j, x + i] and P.mat[j, x + i] != CACTUS:
                P.step[j, x + i] = max(0.6, P.step[j, x + i] - 2.0 * (1 - 0.5 * i / ln))


def saguaros(P, art):
    if art:
        small(P, 'far', 5, int(ridge(art, 6)) + 2, 0.16)
        small(P, 'young', 25, int(ridge(art, 26)) + 5, 0.06)
        small(P, 'speck', 18, int(ridge(art, 18)) + 1, 0.2)
        small(P, 'onearm', 11, 39, 0.0)
        shadow(P, art, 47, 44, 17, 5.0, 0.12)
        # the great one: a trunk and three arms, each leaving it at its own height
        tube(P, [(44, 26), (38.5, 25.6), (36.2, 24), (35.5, 21.5), (35.5, 10)], 2.0, 1.9, 3)
        tube(P, [(44, 36), (50, 35.6), (52.6, 34), (53.5, 31.5), (53.5, 25)], 2.0, 1.9, 3, warm=0.6)
        tube(P, [(45, 21), (49.4, 20.6), (50.8, 19.4), (51.3, 18), (51.3, 16)], 1.5, 1.5, 2, warm=0.6)
        tube(P, [(44, 46), (44, 5)], 4.0, 3.5, 5, foot=45)
    else:
        small(P, 'far', 19, int(ridge(art, 21)) + 3, 0.16)
        small(P, 'speck', 13, int(ridge(art, 13)) + 1, 0.2)
        small(P, 'young', 36, int(ridge(art, 37)) + 5, 0.04)
        clip = (lambda x, y: y >= 28 or x >= 55 or x <= 9)
        tube(P, [(4, 34.5), (6.4, 34), (7.8, 32.4), (8, 30), (8, 27)], 1.3, 1.2, 2, warm=0.6)
        tube(P, [(3.5, 45), (3.5, 19)], 2.0, 1.8, 3, foot=44)
        shadow(P, art, 62, 46, 3, 5.0, 0.1)
        tube(P, [(61, 29.5), (58, 29.3), (56.6, 28), (56.5, 18)], 1.5, 1.5, 2, clip=clip)
        tube(P, [(61, 48), (61, 8)], 3.0, 2.7, 4, clip=clip, foot=46)
    # flowers crowd round the foot of the near ones: single cups and spikes of unlike height over leaves
    for cx, foot, w in ([(44, 46, 7)] if art else [(61, 47, 6), (3.5, 45, 5)]):
        for i in range(-w, w + 1):
            x = int(cx + i)
            h = (1, 3, 2, 0, 2, 1, 3, 1, 0, 2, 1)[(i + w) % 11] if abs(i) < w - 1 else 0
            for y in range(foot - h, foot + 2):
                if 0 <= x < N and (abs(i) <= w - 2 or P.mat[y, x] != SAND):
                    P.put(x, y, SCRUB, 3.4, 0.5)
            if h:
                kind = LUPINE if (i + w) % 5 in (1, 2) else POPPY
                P.put(x, foot - h, kind, 7.6, 1)
                P.put(x, foot - h + 1, kind, 4.6, 1)


ROCKS = {True: [(24, 46), (30, 47)], False: [(27, 48), (33, 49)]}
BOULDER = [['.hhl..', 'hllmm.', 'lmmmdd', '.mddd.'], ['.hl.', 'hlmd', 'lmdd']]


def rocks(P, art):
    """Two red sandstone boulders at the gap's upper edge, lit from the left, wider than tall."""
    for (x, foot), rows in zip(ROCKS[art], BOULDER):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    P.put(x + i, foot - len(rows) + 1 + j, ROCK, {'h': 8.6, 'l': 6.4, 'm': 4.4, 'd': 2.4}[ch])
        for i in range(1, len(rows[0]) + 2):
            if x + i < N and P.mat[foot + 1, x + i] == SAND:
                P.step[foot + 1, x + i] = 3.2


# ---- the flowers close to us: each drawn by hand

# poppies: h the lit rim, O orange, o deep orange, r the rust of the cup's foot, s stem
CUP = {
    'open': ['h.hO', 'hOOo', 'OOor', '.or.', '.s..', '.s..', '.s..'],
    'side': ['hOo.', 'OOor', '.or.', '..s.', '..s.', '..s.'],
    'bud': ['h.', 'Oo', 'or', 's.', 's.'],
    'wide': ['.hhO.', 'hOOOo', 'OOoor', '..s..', '..s..', '.s...'],
}
# lupine: w the pale tip, p lilac, v violet, i indigo
SPIKE = {
    'tall': ['.w..', '.pw.', 'pvp.', '.pvi', 'pvi.', '.vpi', 'pvi.', '.vii', '..s.', '..s.'],
    'mid': ['.w.', 'pp.', '.vi', 'pvi', '.vi', 'pvi', '.s.', '.s.'],
    'low': ['w.', 'pv', 'vi', 'pi', 's.'],
}
FLOWER = {'h': (POPPY, 8.8), 'O': (POPPY, 6.6), 'o': (POPPY, 4.6), 'r': (POPPY, 2.2), 's': (SCRUB, 5.6),
          'w': (LUPINE, 9.2), 'p': (LUPINE, 7.2), 'v': (LUPINE, 5.2), 'i': (LUPINE, 3.0)}

NEAR = {
    True: [('wide', 1, 59), ('tall', 1, 64), ('mid', 5, 64), ('tall', 8, 65), ('mid', 12, 64), ('open', 17, 63),
           ('wide', 22, 64), ('side', 28, 63), ('open', 33, 65),
           ('low', 38, 62), ('tall', 41, 65), ('mid', 45, 63), ('tall', 49, 64), ('mid', 57, 60), ('wide', 54, 63),
           ('side', 61, 60), ('open', 60, 65)],
    False: [('open', 1, 60), ('wide', 0, 64), ('open', 6, 63), ('side', 11, 65), ('low', 16, 63), ('tall', 19, 65),
            ('mid', 23, 64), ('tall', 27, 65), ('mid', 31, 64),
            ('open', 36, 64), ('wide', 41, 65), ('side', 47, 64), ('open', 52, 65), ('low', 55, 60),
            ('side', 60, 60), ('mid', 57, 64), ('tall', 60, 65)],
}


def lean_at(x, p):
    """Whether the breeze is bending a near flower at column x at pose p: 1 px, once a loop."""
    c = breeze_at(p)
    return 1 if c is not None and -2 < c - x < 16 else 0


def near_flowers(P, art, p):
    for name, x, foot in NEAR[art]:
        rows = CUP.get(name) or SPIKE[name]
        lean = lean_at(x, p)
        for j, row in enumerate(rows):
            dx = lean if j < len(rows) * 0.6 else 0
            for i, ch in enumerate(row):
                if ch in FLOWER:
                    m, s = FLOWER[ch]
                    P.put(x + i + dx, foot - len(rows) + 1 + j, m, s, 0.6)


# ---- the breeze: one wave of light through the flowers

BLOW = (5, 29)                                     # poses


def breeze_at(p):
    """The wave's column at pose p, from beyond the left edge to beyond the right one; None when the air is still."""
    if not BLOW[0] <= p < BLOW[1]:
        return None
    return -34 + (64 + 78) * (p - BLOW[0] + 1) / (BLOW[1] - BLOW[0] + 1)


def breeze(p):
    c = breeze_at(p)
    if c is None:
        return np.zeros((N, N))
    d = (XX + 0.45 * (YY - 40) + 3 * (vn(XX, YY, 8.0, 61) - 0.5) - c) / 24.0
    return np.where(np.abs(d) < 1, 1.7 * (0.5 + 0.5 * np.cos(math.pi * d)), 0)


def warmth(p):
    """The sun on the cactus ribs: it warms a little and eases, once a loop."""
    return 1.1 * smoothstep(0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS))


# ---- the quail

# Hand-drawn, facing right, never turned. K black, C chestnut, g grey, G darker grey, w cream, b beak, l leg; the
# chicks: c a brown back, m the buff face and breast
COCK = {'stand': ['.....KK.', '....K...', '...CCC..', '...wKKb.', '..ggwg..', 'GGggggg.', '.GCCwwg.', '..Cwww..',
                  '...l.l..'],
        'run1': ['......KK', '.....K..', '....CCC.', '....wKKb', '..gggwg.', 'GGggggg.', '.GCCwwg.', '..Cwww..',
                 '.l...l..'],
        'run2': ['......KK', '.....K..', '....CCC.', '....wKKb', '..gggwg.', 'GGggggg.', '.GCCwwg.', '..Cwww..',
                 '...ll...']}
HEN = {'stand': ['.....K..', '....K...', '...ggg..', '...gwgb.', '..gggg..', 'GGggggg.', '.GCggww.', '..wwww..',
                 '...l.l..'],
       'run1': ['......K.', '.....K..', '....ggg.', '....gwgb', '..ggggg.', 'GGggggg.', '.GCggww.', '..wwww..',
                '.l...l..'],
       'run2': ['......K.', '.....K..', '....ggg.', '....gwgb', '..ggggg.', 'GGggggg.', '.GCggww.', '..wwww..',
                '...ll...']}
CHICK = {'stand': ['.cm', 'ccm', '.l.'], 'run1': ['.cm', 'ccm', 'l.l'], 'run2': ['.cm', 'ccm', '.l.'],
         'peck': ['cc.', 'ccm', '.l.']}
BIRD = {'K': '#1C1628', 'C': '#A2482C', 'g': '#8C90A6', 'G': '#62647E', 'w': '#F6E4C8', 'b': '#4C3C40',
'l': '#6A4A44',
        'c': '#6E4430', 'm': '#B87840'}

# (sprite set, left column at frame 0, rows from the gap's middle to its feet, poses it starts after the first:
# never fewer than the bird ahead of it, so that no two run into each other)
FAMILY = [(COCK, 43, 3, 0), (CHICK, 38, 3, 0), (CHICK, 33, 1, 0), (CHICK, 28, 3, 0), (CHICK, 24, 1, 1),
          (CHICK, 19, 3, 1), (HEN, 9, 3, 1)]
LAP = 76                     # how far each bird runs in a loop: off the right edge and back in from the left
RUNS = [(3, 5), (11, 5), (18, 5), (25, 4)]      # (first pose, poses) of each scurry
STRIDE = 4


def run_at(p, late):
    """(pixels run, whether running) at pose p of a bird that starts `late` poses after the first."""
    d, running = 0, False
    for a, n in RUNS:
        q = p - a - late
        d += STRIDE * min(n, max(0, q + 1))
        running = running or 0 <= q < n
    return d, running


def quail(im, art, p):
    for n, (who, x0, dy, late) in enumerate(FAMILY):
        d, running = run_at(p, late)
        x = (x0 + d + 10) % LAP - 10
        feet = int(round(gap_row(art, x + 3))) + dy
        pose = ('run1' if (p + n) % 2 else 'run2') if running else 'stand'
        if who is CHICK and not running and (p // 3 + n) % 3 == 0:
            pose = 'peck'
        rows = who[pose]
        w = len(rows[0])
        for i in range(w + 1 if w > 3 else 2):         # its shadow on the sand, away from the sun
            xx = x + i + 1
            if 0 <= xx < N and 0 <= feet + 1 < N:
                im[feet + 1, xx] += (arr(ramp('az_sand', 2.6)) - im[feet + 1, xx]) * 0.55
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in BIRD and 0 <= x + i < N:
                    im[feet - len(rows) + 1 + j, x + i] = arr(BIRD[ch])


# ---- a butterfly

FLY = {True: (19, 39), False: (22, 43)}


def butterfly(im, art, p):
    """A pale yellow butterfly: it sits on the lupine, flits up and round over the slope once, and settles again."""
    x, y = FLY[art]
    up = 0.0
    if 12 <= p < 28:
        u = (p - 12 + 1) / 17
        x += int(round(-9 * math.sin(2 * math.pi * u)))
        up = math.sin(math.pi * u)
        y -= int(round(5 * up))
    open_ = p % 2 == 0 if up else True
    put = ((0, 0, '#FFF6C4'), (1, 0, '#FFE07A')) if open_ else ((0, 0, '#FFF0A8'), (0, -1, '#FFE07A'))
    for dx, dy, c in put:
        im[y + dy, x + dx] = arr(c)


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        P = Picture()
        mountains(P, art)
        slope(P, art)
        saguaros(P, art)
        rocks(P, art)
        _STILL[art] = (sky, P)
    return _STILL[art]


def frame_at(p, art):
    sky, P = still(art)
    Q = P.copy()
    near_flowers(Q, art, p)
    im = Q.render(sky, breeze(p), warmth(p))
    before = im.copy()
    quail(im, art, p)
    # the flowers below the gap stand nearer than the birds, so the family runs behind them
    nearer = (Q.mat != SAND) & (YY > gap_row(art, XX))
    im[nearer] = before[nearer]
    butterfly(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bloom')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:5], 'dusk': SKY_DUSK}, keep=keep)
    pk.finish(problems, code)
