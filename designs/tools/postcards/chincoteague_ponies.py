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
crosses the grass. Then, the foal first, each turns round, wades back to where it began and turns again.

The steps. Each body is one fixed hand-drawn shape in a few flat tones, cut narrower while it turns. Only its
legs move, two by two, and a leg that stands keeps the same pixels of water while the body passes
over it (see `STEPS`). The legs end at the waterline with a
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
# the poses at which each makes its six steps, out and back: the foal last out, first back. Each turns in the two poses
# before it goes back, and in two once it is home (AROUND).
GOES = {'chestnut': (range(2, 8), range(22, 28)), 'pinto': (range(3, 9), range(19, 25)),
        'foal': (range(4, 10), range(17, 23))}
AROUND = {who: (back[0] - 2, back[-1] + 2) for who, (_, back) in GOES.items()}
HEAD = {9: 'half', 17: 'half', **{p: 'low' for p in range(10, 17)}}


# where a turning pony is cut narrower: from which column of its barrel, and by how many
TURN = {'big': {'up': (3, 4), 'foal': (2, 1)}, 'mid': {'up': (3, 3), 'foal': (2, 1)}}


def turned(rows, hips, at, cut):
    """A pony half way round, narrower: `cut` columns of its barrel from column `at` are out of sight."""
    a = cut // 2
    h0, h1, f0, f1 = [h + a - (cut if h >= at + cut else 0) for h in hips]
    f0 = f0 if f0 > h1 + 1 else f1                               # no room: the far foreleg is behind the near one
    return ['.' * a + row[:at] + row[at + cut:] + '.' * (cut - a) for row in rows], (h0, h1, f0, f1)


def pony(im, P, who, p):
    """One pony at pose p: its soft broken mirror, its legs down to the waterline with their ripples, then its body."""
    S, pal = SPRITE[P['size']], COAT[who]
    kind = 'foal' if who == 'foal' else 'up'
    rows, hips = S[HEAD.get(p, 'up')] if who == 'chestnut' else S[who], S['hips'][kind]
    out, back = GOES[who]
    there, home = AROUND[who]
    if p - there in (0, 1) or p - home in (0, 1):
        rows, hips = turned(rows, hips, *TURN[P['size']][kind])
    right = there < p <= home                                    # facing the way back
    steps = sum(q <= p for q in back)
    gone, near, far = STEPS[steps or sum(q <= p for q in out)]
    x0, line = P['ponies'][who]
    x0 += gone - STEPS[-1][0] if steps else -gone
    w, n = len(rows[0]), S['legs'][kind]

    def col(i):
        return x0 + (i if right else w - 1 - i)

    px = {}
    h0, h1, f0, f1 = hips
    for hip, pair, side in ((h1, near, 'far'), (f0, far, 'far'), (h0, far, 'near'), (f1, near, 'near')):
        lean = pair - gone                                       # forward is the way it faces
        for j in range(n):
            x = col(hip + int(round(lean * (j + 1) / n)))
            px[x, line - n + 1 + j] = pal[side]
            if j == n - 1 and side == 'near':
                for d in (-1, 0, 1, 2, 3):                       # a short light ripple where the leg meets the water
                    ripple(im, x + d, line + 1, 8.4 if abs(d) < 2 else 6.8)
    body = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                body[col(i), line - n - len(rows) + 1 + j] = pal[ch]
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


# The colours the picture had when it was approved, each as whole.fraction (RRGGBB.rrggbb, the fraction in 256ths). The
# kit fits a palette at every build, so a pony in a new place would shift sky and water by a level; with these the
# scenery keeps the approved colours to the last pixel. KEEP stays exact.
KEEP = {hexc(c) for c in sky(PLAN[False])[0:28, 32]} | {c for pal in COAT.values() for c in pal.values()}
PALETTE = """
9680BD.000000 807A3A.000000 FEBC97.FC0203 B9A248.000000 FEFAF0.000000 DC90AC.000000 463E42.000000 E0C365.000000
B889B7.000000 9C8E3E.000000 FFE7B9.00F604 6F547F.000000 7674B9.000000 686539.000000 F1A79F.000000 CFD5E8.001CFB
FFD8A2.000000 FCA63E.000000 D4B857.000000 916D92.000000 54513D.000000 F1D782.000000 CA8CB2.000000 5A63AD.000000
D6B9A8.000000 7497D8.000000 C6AD50.000000 50737B.000000 E69CA6.000000 EBCE73.000000 AA9843.000000 BD7D7A.000000
8E843C.000000 A784BA.000000 F7DADE.000000 913C3F.000000 6F8E8C.000000 F8B19B.00FD02 FFD099.000004 5F7DC7.000000
885E80.A82C04 754968.000000 7368A5.00F500 74703A.000000 F7E092.000000 FFF0C6.000000 9173A6.04FFFE C98596.000000
B85744.000000 867ABB.000000 FFC698.000000 FFE0AC.000000 EABFA7.000000 A4BFE4.000000 5E5B3B.000000 A5728F.000000
D4A3A2.000000 65436F.000000 E7D9E7.000000 79608E.1FE13E 3A5A6D.000000 AE6C7A.3B4AD4 59528F.000000 B1819D.000000
9588B4.28E001 E0BCA9.000000 5C8082.000000 7B597E.000000 4F3C43.F1F5F9 698AD1.000000 DEA7A4.000000 5671BD.000000
7F76AC.F00010 446674.000000 E9B1A1.CDF60A 4D4840.000000 FBDBCD.000000 895263.000080 A376A3.BBDE00 836392.E7B419
9E6980.000000 C89581.000000 997FAF.1600D3 A08AB8.000000 829D97.000000 F4C1A4.000000 806AA2.6A2300 66598E.000000
9A7793.000000 86739E.005500 686CB3.000000 876EA7.06FDCC FDDEC1.A52C2F 8C82B5.BCBCD2 B0748C.000000 8C6790.0DDBEE
DFD8EC.000000 B18FAD.000000 EFD9E3.000000 956C87.000000 B8CEE9.000000 FBE8A3.000000 E8AAA2.000000 726196.000000
C38977.001600 824F65.1C47B9 C37E9A.000000 B47380.000000 6C63A0.9E8A00 B490B5.000000 9C8AAF.000000 B77675.000000
D6D7EC.F619D8 AA8DB6.000000 98698E.000000 BC7E86.2B9515 E0B0A3.000000 8D6EA1.317259 624C79.000000 5A599B.000000
756DAB.AA8472 FBC99F.E4568E F9DBD5.000000 94627E.002FBA D08D92.000000 A47085.000000 7C75B1.000000 8C75AF.000000
A4667A.000000 7767A0.6ACE00 876898.C6CECE F8B99B.8D0BF0 99799E.000000 796496.000000 A06C8D.4AA258 B0C6E2.005555
BC90B0.E080A0 7A4C67.B7607A 6C65A4.E5D303 F3AC9E.000000 C5D2DE.000000 715D8F.000000 966B95.E54CB4 9B6F91.000000
83567E.2C009C 7C6FA5.000000 706BAC.000000 765780.000000 A18BB0.64CC00 6E5279.000000 7B5480.331100 71659F.877DB6
695687.000000 F4B49E.000000 BD839A.000000 8C71A8.E6E600 A98EAE.EC00C5 DDDEE1.000000 9AB8E1.000000 9378AF.000000
93668E.000019 9C627B.00BABA 6F4667.000000 7E6191.E17DC2 9183B2.46DD69 5E416E.000000 FFDC8E.000000 E5BEA8.000000
C7D5EA.000000 9880B5.000000 B18CB3.000000 B47B9F.000000 C38783.000000 8E6C98.000000 786AA4.000000 C08278.000000
8A587C.000080 856CA3.636C00 FBF5EB.000000 816599.808080 8C7191.000000 AA6D8C.000000 EFB3A0.000000 C690AC.80AB55
9479A1.000000 E3A8A3.000000 9D688B.000000 EFC0A6.000000 F8C5A2.000000 835D82.000000 9E88B4.1D1DE3 7B4F6F.004000
FBB699.000000 A66B7C.2B0095 926994.000000 DBBBA9.000000 EDABA0.000000 D6ACA2.000000 AD7F9B.000000 C0D2E9.663300
7D5981.000000 AE708E.802BD5 D9A5A3.000000 B8787D.000000 C88E80.000000 9C8CB5.000000
"""


def fitted(fr):
    """The film in the approved colours, each pixel in the nearest one."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    cols, at = np.unique(fr.astype(int).reshape(-1, 3), axis=0, return_inverse=True)
    near = pal[np.argmin(((cols[:, None] - pal[None]) ** 2).sum(-1), axis=1)].round()
    kept = [i for i, c in enumerate(cols) if hexc(c) in KEEP]
    near[kept] = cols[kept]
    return near[at.reshape(-1)].reshape(fr.shape)


def paint_version(v):
    fr = fitted(film(v.art))
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'ponies')


if __name__ == '__main__':
    skies = {'sunrise': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=KEEP)
    pk.finish(problems, code)
