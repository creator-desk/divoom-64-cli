"""chincoteague-ponies: Island Ponies, in the Virginia series.

The picture. Sunrise on the salt marsh of Assateague. We stand at the water's edge and look across a tidal channel that
winds away between stands of olive-gold cordgrass, the far ones thin strips, the near ones tall enough to hide a pony's
knees. The water holds the sky turned over: pale gold far off, rose in the middle, violet near us, with a broken path of
gold under the sun, which is just off the panel to the right. On the horizon runs a low line of pines, and over it, tiny
and far away, stands a tapering lighthouse in broad red and white bands, its lamp glowing softly and never flashing.

Something alive. Two small shaggy ponies and a foal wade from right to left: a chestnut with a pale mane in front, a
brown and white pinto behind her, and the pinto's foal close at its tail. Two white egrets fish near them, one with its
neck up in front of the grass, one stooping over the water.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: all three stand in the channel, heads up. They wade a few
short steps, the foal last, and stop at a tussock of tall grass. The chestnut lowers her head into it, pulls, and
lifts it again; the tall egret takes a step. Meanwhile the gold of the sun creeps over the water and a breath of air
crosses the grass. Then, the foal first, they step back to where they began.

The steps. Each body is one fixed hand-drawn shape in a few flat tones. Only its legs move, two by two, and a leg that
stands keeps the same pixels of water while the body passes over it (see `STEPS`). The legs end at the waterline with a
short light ripple.

The face. The scene is painted again with a lower horizon and smaller ponies; the clock and the date sit on open sky,
and nothing at x 10-54 above row 28 changes.

The va_* ramps, the text pair and the small helpers (ramp, arr, beat, vn, ease, colours, whole, curve, Tones) are the
series' own, from its opener, Bluebells by the River.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chincoteague-ponies'
FRAMES, SPEED = 48, 200
META = {"title": "Island Ponies", "category": "nature",
        "description": "Wild ponies and a foal wade a salt marsh on Assateague at sunrise, egrets fishing beside them "
                       "and a lighthouse far behind. #virginia #ponies #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, dark on a pale sky
TEXT = ('#083624', '#600840')

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own: marsh water at sunrise, the sky turned over: blue (0-1), violet (2-3), rose (4-5), peach
    # and gold (6-10)
    'va_ponies_water': pk.make_ramp(['#40509C', '#6C70B8', '#A084BE', '#DC90AC', '#FFB696', '#FFD69A', '#FFF0C6']),
    # and cordgrass in the sun's long light: plum-brown mud (0-1), olive (3-5), gold (7-8), pale tips (10)
    'va_ponies_grass': pk.make_ramp(['#3A2C48', '#4E4A3E', '#6E6C38', '#9C8E3E', '#CDB04E', '#F2D67C', '#FFEFB4']),
    # far pines in morning haze: blue-green shade to a lilac edge
    'va_ponies_pines': pk.make_ramp(['#2C4460', '#3E6070', '#5C8082', '#8CA49C', '#C8C4C0']),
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


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.80, -0.60)                   # toward the sun: low on the right, over the river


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        horizon=23, sun=51.0, sky=[(0, 1.3), (6, 2.6), (12, 4.3), (17, 6.2), (23, 8.4)],
        clouds=[(44, 5, 13, 1.0), (27, 9, 8, .7), (56, 11, 9, .8)],
        pines=[(1, 4.4, 5.4), (8, 4, 4.2), (14, 3.6, 4.6), (19, 3, 3.4), (24, 4, 6),
               (30, 3.4, 4.4), (35, 3.4, 5), (41, 3.2, 3), (46, 3, 1.8)],
        light=(11, 19),
        strips=[(8, 25, 15, 1.0), (40, 26, 17, 1.0), (14, 28, 13, 1.2), (62, 28.6, 12, 1.4)],
        banks=[dict(x=(-4, 37), foot=[(-4, 36), (14, 35.4), (28, 33.4), (37, 32)],
                     high=[(-4, 5), (10, 5.4), (28, 3), (37, 1)]),
               dict(x=(29, 68), foot=[(29, 35), (40, 37.2), (52, 39.6), (68, 41)],
                     high=[(29, 1), (38, 4), (50, 6), (68, 7.4)])],
        front=[dict(x=(-6, 8), foot=[(-6, 53), (3, 52), (8, 50)], high=[(-6, 12), (1, 11), (5, 8), (8, 3)], heart=-1),
               dict(x=(36, 70), foot=[(36, 64), (44, 66), (70, 70)], high=[(36, 1), (43, 5), (54, 9), (70, 14)]),
               dict(x=(-6, 15), foot=[(-6, 70), (15, 65)], high=[(-6, 10), (6, 7), (15, 1)])],
        size='big', ponies=dict(chestnut=(10, 46), pinto=(27, 50), foal=(44, 51)),
        tall=(55, 46), stoop=(19, 59)),
    False: dict(
        horizon=37, sun=52.0, sky=[(0, 2.5), (9, 3.0), (18, 4.1), (27, 5.4), (37, 8.0)], clouds=[],
        pines=[(1, 4.4, 4.8), (8, 4, 3.8), (14, 3.6, 4.2), (19, 3, 3.2), (24, 4, 5.4),
               (30, 3.4, 4), (35, 3.4, 4.6), (41, 3.2, 2.8), (46, 3, 1.6)],
        light=(11, 33),
        strips=[(8, 38.6, 13, .8), (42, 39.4, 16, .8)],
        banks=[dict(x=(-4, 34), foot=[(-4, 45), (14, 44.4), (26, 42.6), (34, 41.6)],
                     high=[(-4, 4), (10, 4), (26, 2.4), (34, 1)]),
               dict(x=(33, 68), foot=[(33, 44.6), (40, 45.4), (52, 47), (68, 48)],
                     high=[(33, 1), (40, 3.2), (50, 4.6), (68, 5.6)])],
        front=[dict(x=(-6, 7), foot=[(-6, 58), (3, 57.4), (7, 56)],
                     high=[(-6, 10), (1, 9), (4, 6.6), (7, 2.4)], heart=-1),
               dict(x=(40, 70), foot=[(40, 64), (48, 66), (70, 69)], high=[(40, 1), (47, 3), (56, 5), (70, 9)]),
               dict(x=(-6, 8), foot=[(-6, 69), (8, 65)], high=[(-6, 6), (2, 4), (8, 1)])],
        size='mid', ponies=dict(chestnut=(9, 53), pinto=(24, 56), foal=(39, 57)),
        tall=(54, 53), stoop=(12, 61)),
}


# ---- air and the far shore

def sky(P):
    """The sunrise: lilac-blue high up, rose, then pale gold at the horizon, brightest toward the sun on the right."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    warm = 1.1 * np.exp(-((XX - 66) / 26) ** 2 - ((YY - P['horizon']) / 9.0) ** 2)
    for x, y, half, a in P['clouds']:                            # long thin clouds, lit from below
        u = (XX - x) / half
        warm = warm + 1.7 * a * ease((1 - np.abs(u) ** 2 - ((YY - y - 0.06 * (XX - x)) / (0.9 + 0.5 * vn(XX, 0 * XX, 3, y))) ** 2) * 1.6)
    return colours('va_sky', whole(s + warm, 3))


def pines(im, P):
    """The low far line of pines: rounded uneven crowns in haze, sinking away to the right."""
    rise, s = np.full((N, N), -1.0), np.zeros((N, N))
    for i, (x, half, high) in enumerate(P['pines']):             # each crown round, its sunny side to the right
        u = (XX - x) / (half + 0.4)
        h = high * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (np.abs(u) < 1)
        over = h > rise
        rise = np.where(over, h, rise)
        s = np.where(over, 2.6 + 1.5 * u + 0.5 * (i % 3), s)
    rise = np.maximum(rise, 1.2 * (XX < P['pines'][-1][0]))
    up = P['horizon'] - YY
    on = (up >= 0) & (up < np.round(rise))
    s = s + 1.2 * (up >= np.round(rise) - 1) - 1.0 * (up < 1) + 0.03 * XX
    im[on] = colours('va_ponies_pines', whole(s))[on]


# the lighthouse, 4 columns from shade to sun, top to foot: d lantern roof and gallery, l lamp, then red and white bands
TOWER = ['.dd.', '.ll.', 'ddd.', '.Rr.', '.Rr.', '.Ww.', '.Ww.', 'RRr.', 'RRr.', 'WWw.', 'WWw.']
PAINT = {'d': ('va_bark', 1.2), 'l': ('va_lamp', 8.4), 'R': ('va_brick', 3.4), 'r': ('va_brick', 5.0),
         'W': ('va_white', 5.4), 'w': ('va_white', 8.8)}


def lighthouse(im, P):
    """The far lighthouse behind the pines, with a soft steady glow round its lamp."""
    x0, foot = P['light']
    top = foot - len(TOWER) + 1
    g = 0.5 * np.exp(-((XX - x0 - 1.5) ** 2 + (YY - top - 1) ** 2) / 5.0)
    g = (whole(g, 8) * (YY < foot))[..., None]
    im[:] = im * (1 - g) + colours('va_sky', 9.8 + 0 * XX) * g
    for j, row in enumerate(TOWER):
        for i, ch in enumerate(row):
            if ch in PAINT:
                im[top + j, x0 + i] = colours(PAINT[ch][0], np.array(PAINT[ch][1]))


# ---- the marsh

def water_step(P):
    """The channel: the sky turned over, gold far off, rose, then violet near us, in long level strokes, with the
    sun's broken path. Returns the ramp step per pixel."""
    H = P['horizon']
    v = np.clip((YY - H) / (63.0 - H), 0, 1)
    streak = vn(XX * 0.20 + 5 * _hash(0 * XX, YY, 3), YY * 1.0, 1.0, 14) - 0.5
    s = 7.4 - 5.0 * ease(0.10 + v * 1.05) + 2.0 * streak
    half = 4.0 + 9.0 * v
    path = np.exp(-((XX - P['sun'] + 6 * v - 5 * streak) / half) ** 2)
    return s + 2.7 * path * np.where(YY % 2 == 0, 1.0, 0.35)


def stand(T, b, seed, base=7.3):
    """One stand of cordgrass: its foot in the water, its ragged tips in the sun. b: x range, foot line, height line."""
    foot, high = curve(b['foot'], XX), curve(b['high'], XX)
    rag = (_hash(XX, 0 * XX, seed) - 0.5) * np.clip(0.28 * high, 0, 2.2) \
        + (vn(XX, 0 * XX, 4.5, seed + 1) - 0.5) * np.minimum(3.0, 0.34 * high)
    top = np.round(foot - high - rag)
    on = (XX >= b['x'][0]) & (XX <= b['x'][1]) & (YY >= top) & (YY <= np.round(foot)) & (high > 0.4)
    d = np.clip((YY - top) / np.maximum(1.0, foot - top), 0, 1)  # 0 at the tips, 1 at the foot
    d = d * np.clip(high / 3.2, 0.3, 1)                         # a stand's thin end stays light
    blade = vn(XX + 0.30 * YY, YY * 0.22, 1.25, seed + 2) - 0.5
    s = base - 5.2 * d ** 0.85 + 2.8 * blade * (0.45 + 0.55 * d) + 0.7 * (vn(XX, YY, 7, seed + 3) - 0.5)
    T.put(on, 'va_ponies_grass', whole(np.clip(s, 0.8, 9)))
    return on


def tall_blades(T, b, seed, near, light=0.0):
    """Single long blades over a near stand, each bending away from the middle of the tussock, its tip in the sun."""
    rnd = np.random.RandomState(seed)
    x0, x1 = max(-2, b['x'][0]), min(66, b['x'][1])
    mid = b.get('heart', (x0 + x1) / 2)
    for x in np.arange(x0, x1 + 0.1, 1.7):
        high, foot = float(curve(b['high'], x)) * (0.75 + 0.5 * rnd.rand()), float(curve(b['foot'], x))
        lean = 0.030 * (x - mid) + 0.10 * (rnd.rand() - 0.5) + 0.08
        tone = 5.2 + 2.0 * rnd.rand() + light
        for j in range(int(round(high)) + 1):
            f = j / max(1.0, high)
            px, py = int(min(63, max(0, round(x + lean * high * f ** 2.0)))), int(min(63, max(0, round(foot - j))))
            if f > 0.25 and near[py, px]:                        # no loose specks beside the stand
                T.dot(x + lean * high * f ** 2.0, foot - j, 'va_ponies_grass', tone - 3.0 + 4.4 * f)


def shade_below(s, b, deep=3.2):
    """The dark broken mirror of a stand in the water at its foot, in ramp steps."""
    foot, high = np.round(curve(b['foot'], XX)), curve(b['high'], XX)
    long_ = np.minimum(deep, 0.7 * high) + 1.2 * (vn(XX, 0 * XX, 2.4, 41) - 0.5)
    d = (YY - foot) / np.maximum(0.6, long_)
    on = (XX >= b['x'][0]) & (XX <= b['x'][1]) & (d > 0) & (d <= 1)
    return np.where(on, s - 2.6 * (1.15 - d) * np.where((YY - foot) % 2 == 1, 1.0, 0.45), s)


def strips(T, P):
    """Far marsh: thin level islands with water between them."""
    for i, (x, y, half, deep) in enumerate(P['strips']):
        u = (XX - x) / half
        t = deep * (1 - u ** 2) + 0.9 * (vn(XX, 0 * XX, 3, 50 + i) - 0.5)
        on = (YY <= y) & (YY > y - 1 - t) & (np.abs(u) < 0.8 + 0.2 * (np.round(y - YY) < 1))
        T.put(on, 'va_ponies_grass', whole(5.6 - 1.5 * (YY >= y - 0.6) + 1.2 * (vn(XX, YY, 2.2, 60 + i) - 0.5)))


def sunlight(P, p):
    """How far the sun has crept over the marsh at pose p, 0..1 per pixel: out from the right and back, once a loop."""
    way = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    edge = 78 - 64 * way
    return ease((XX + 0.7 * (P['horizon'] + 20 - YY) - edge) / 26.0) * way ** 0.5


def breath(p):
    """One slow breath of air over the grass, 0..1 per pixel: a soft band that crosses from the right, once a loop."""
    d = (XX - 0.4 * (YY - 45) - (92 - 5.4 * p)) / 22.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)


# ---- the ponies

# Drawn by hand, facing right (they are mirrored to wade left), without legs. B coat, L back in the light, D belly in
# shade, m mane, t tail, e ear, h muzzle, d eye, W white patch, S white in shade.
SPRITE = {
    'big': {
        'up': ['..........mme...', '.........mmmBBB.', '........mmmBBdBB', '.......mmmBBBBBh', '..LLLLLmmBBBB.hh',
               '.LBBBBBBmBBBB...', 'tBBBBBBBBBBBB...', 'tBBBBBBBBBBB....', 'tBBBBBBBBBBB....', 't.BDDDDDDBB.....'],
        'half': ['................', '................', '..........mme...', '........mmmmBB..', '..LLLLLmmmBBBBB.',
                 '.LBBBBBBmBBBdBBh', 'tBBBBBBBBBBB.Bhh', 'tBBBBBBBBBBB....', 'tBBBBBBBBBBB....', 't.BDDDDDDBB.....'],
        'low': ['................', '................', '................', '.........mmme...', '..LLLLLmmmmBBB..',
                '.LBBBBBBmBBBBBB.', 'tBBBBBBBBBBBBdB.', 'tBBBBBBBBBBB.BBh', 'tBBBBBBBBBB..Bhh', 't.BDDDDDDBB.....'],
        'pinto': ['..........mme...', '.........mmmBBB.', '........mmmBBdBB', '.......mmmBBBBBh', '..BBBWWmmBBBB.hh',
                  '.BBBBWWWmBBBB...', 'tBBBBBWWWWBBB...', 'tBBBBBWWWWWB....', 'tWBBBWWWWWWB....', 't.SSSSSSSSW.....'],
        'foal': ['......me..', '.....mBBB.', '.....mBdBh', '.LLLLBB.h.', 'tBBBBBB...', 'tBBBBBB...', '.BDDDDB...'],
        'hips': {'up': (2, 3, 9, 10), 'foal': (1, 2, 5, 6)}, 'legs': {'up': 3, 'foal': 3}},
    'mid': {
        'up': ['.........me...', '.......mmmBB..', '......mmmBdBB.', '.LLLLLmmBBBBh.', 'LBBBBBmBBB.hh.', 'tBBBBBBBBBB...',
               'tBBBBBBBBB....', 'tBBBBBBBBB....', 't.DDDDDDB.....'],
        'half': ['..............', '..............', '........mme...', '.LLLLLmmmBBB..', 'LBBBBBmmBBdBBh', 'tBBBBBBBBB.Bhh',
                 'tBBBBBBBBB....', 'tBBBBBBBBB....', 't.DDDDDDB.....'],
        'low': ['..............', '..............', '.......mmme...', '.LLLLLmmmBBB..', 'LBBBBBmBBBBBB.', 'tBBBBBBBBBBdB.',
                'tBBBBBBBB.BBBh', 'tBBBBBBBB..Bhh', 't.DDDDDDB.....'],
        'pinto': ['.........me...', '.......mmmBB..', '......mmmBdBB.', '.BBBWWmmBBBBh.', 'BBBBWWmBBB.hh.', 'tBBBBWWWBBB...',
                  'tBBBBWWWWB....', 'tWBBWWWWWB....', 't.SSSSSSW.....'],
        'foal': ['.....me..', '....mBBB.', '....mBdBh', '.LLLBB.h.', 'tBBBBB...', 'tBBBBB...', '.DDDDB...'],
        'hips': {'up': (1, 2, 7, 8), 'foal': (1, 2, 4, 5)}, 'legs': {'up': 3, 'foal': 2}},
}
COAT = {
    'chestnut': dict(B='#A04A26', L='#DE8C4A', D='#6E2E2C', m='#EDBB80', t='#DDA068', e='#6E2E2C', h='#54242C',
                     d='#341622', near='#7E3628', far='#54283A'),
    'pinto': dict(B='#76382A', L='#A85C3C', D='#4E2430', m='#381A28', t='#F0E2DE', e='#4E2430', h='#381A28', d='#2A1220',
                  W='#FFF4E6', S='#CDB8D2', near='#EFDFDE', far='#A890BC'),
    'foal': dict(B='#B8622E', L='#EDA25A', D='#7E3A2C', m='#5E2A2A', t='#5E2A2A', e='#5E2A2A', h='#4E2430', d='#341622',
                 near='#8A4228', far='#8C5266'),
}
# How far the body and each pair of legs (near fore with far hind, then the other two) have gone after each short
# step, in pixels. A leg that stands keeps its place while the body passes over it.
STEPS = [(0, 0, 0), (1, 2, 0), (2, 2, 3), (3, 4, 3), (4, 4, 5), (5, 6, 5), (6, 6, 6)]
# the poses at which each makes its six steps, out and back: the foal last out, first back
GOES = {'chestnut': (range(2, 8), range(22, 28)), 'pinto': (range(3, 9), range(21, 27)),
        'foal': (range(4, 10), range(20, 26))}
HEAD = {9: 'half', 17: 'half', **{p: 'low' for p in range(10, 17)}}


def pony(im, P, who, p):
    """One pony at pose p: its soft broken mirror, its legs down to the waterline with their ripples, then its body."""
    S, pal = SPRITE[P['size']], COAT[who]
    kind = 'foal' if who == 'foal' else 'up'
    rows = S[HEAD.get(p, 'up')] if who == 'chestnut' else S[who]
    out, back = GOES[who]
    gone, near, far = STEPS[sum(q <= p for q in out) - sum(q <= p for q in back)]
    x0, line = P['ponies'][who]
    w, n = len(rows[0]), S['legs'][kind]
    px = {}
    h0, h1, f0, f1 = S['hips'][kind]
    for hip, pair, side in ((h1, near, 'far'), (f0, far, 'far'), (h0, far, 'near'), (f1, near, 'near')):
        lean = pair - gone                                       # forward is to the left
        for j in range(n):
            x = x0 + (w - 1 - hip) - gone - int(round(lean * (j + 1) / n))
            px[x, line - n + 1 + j] = pal[side]
            if j == n - 1 and side == 'near':
                for d in (-1, 0, 1, 2, 3):                       # a short light ripple where the leg meets the water
                    ripple(im, x + d, line + 1, 8.4 if abs(d) < 2 else 6.8)
    body = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                body[x0 + (w - 1 - i) - gone, line - n - len(rows) + 1 + j] = pal[ch]
    px.update(body)
    for (x, y), c in px.items():                                 # the mirror: half height, broken on every third row
        d = int((line - y) * 0.6) + 1
        if d % 3 != 2 and 0 <= x < N and line + 1 + d < N and d < 9:
            mirror(im, x, line + 1 + d, arr(c), 0.62 - 0.07 * d)
    for (x, y), c in px.items():
        if 0 <= x < N:
            im[y, x] = arr(c)


def ripple(im, x, y, step):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * 0.3 + colours('va_ponies_water', np.array(step)) * 0.7


def mirror(im, x, y, c, a):
    tint = c * 0.5 + arr('#5C3F7C') * 0.5
    im[y, x] += (tint - im[y, x]) * max(0.0, a)


# ---- the egrets

# W white, w white in shade, y bill, k legs; both face left.
EGRETS = {
    'tall': ['yyWW...', '...W...', '..W....', '..W....', '..WW...', '..WWWW.', '...WWWw', '....kkw', '...k.k.', '...k.k.', '...k...'],
    'step': ['yyWW...', '...W...', '..W....', '..W....', '..WW...', '..WWWW.', '...WWWw', '....kkw', '...k.k.', '..k..k.', '..k....'],
    'stoop': ['....WWW..', '..WWWWWW.', '.W..WWWww', 'WW...k..w', 'y....k.k.', 'y....k.k.'],
}
FEATHER = {'W': ('va_white', 9.6), 'w': ('va_white', 5.4), 'y': ('va_lamp', 6.0), 'k': ('va_bark', 1.4)}


def egret(im, pose, x0, line):
    rows = EGRETS[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, line - len(rows) + 1 + j
            if ch in FEATHER and 0 <= x < N and 0 <= y < N:
                im[y, x] = colours(FEATHER[ch][0], np.array(FEATHER[ch][1]))
    for i in range(rows[-2].index('k') - 1, rows[-2].rindex('k') + 2):
        ripple(im, x0 + i, line + 1, 7.4)


def egrets(im, P, p):
    """The tall one takes one step to the left and, much later, steps back; the other stoops over the water."""
    x, line = P['tall']
    dx = {13: -1, 29: -1}.get(p, -2 if 13 < p < 29 else 0)
    egret(im, 'step' if p in (13, 29) else 'tall', x + dx, line)


# ---- one frame

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        lighthouse(im, P)
        pines(im, P)
        A = Tones()
        s = water_step(P)
        for b in P['banks'] + P['front']:
            s = shade_below(s, b)
        A.put(YY > P['horizon'] - 0.5, 'va_ponies_water', whole(np.clip(s, 0.6, 9.4)))
        strips(A, P)
        for i, b in enumerate(P['banks']):
            stand(A, b, 20 + 7 * i)
        F = Tones()
        for i, b in enumerate(P['front']):
            on = stand(F, b, 70 + 7 * i, 6.0)
            near = on | np.roll(on, 1, 0) | np.roll(on, -1, 0) | np.roll(on, -2, 0)
            tall_blades(F, b, 15 + i, near)
        _STILL[art] = im, A, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, A, F = still(art)
    im = back.copy()
    sun, air = sunlight(P, p), breath(p)
    lift = np.where(A.name == A.index('va_ponies_water'), 1.5 * sun, 0.8 * sun + 0.9 * air)
    A.lay(im, lift)
    egrets(im, P, p)
    for who in ('chestnut', 'pinto', 'foal'):
        pony(im, P, who, p)
    egret(im, 'stoop', *P['stoop'])
    F.lay(im, 0.8 * sun + 0.9 * air)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'ponies')


if __name__ == '__main__':
    skies = {'sunrise': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 32]} | {c for pal in COAT.values() for c in pal.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
