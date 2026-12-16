"""prairie-thunderstorm: a shelf cloud rolls over a small prairie town's main street at evening, for the Manitoba series on a 64x64 LED panel.

The picture. One long, low shelf cloud sweeps right across the panel in three curved layers like stacked plates seen from below, blue-black to slate violet, each with a torn, pale teal rim. Under it lies a slot of
yellow-gold evening light along the horizon, sinking to violet behind the town where far rain hangs. A wide main street runs away to the left under it: low one- and two-storey fronts of brick, ochre, teal and cream, and a row of elms at
the far end. In front, on a wooden porch, stand an empty rocking chair and a brown and white dog.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cloud's layers creep forward by whole columns and back in one slow breath. A gust sends leaves and dust down the street and rocks the
chair. Windows and street lamps come on one after another. Far back in the rain a pale violet glow swells slowly round one thin bolt and fades. The dog pricks its ears, turns its head toward the glow and lies down; the
lamps go out gently in another order, and the dog sits up again.

The face. The town and the porch stand five rows lower and the cloud's plain dark upper side lies behind the text (the series' light pair); its rims pass below the date and rise at the right. Nothing at x 10-54 above
row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'prairie-thunderstorm'
FRAMES, SPEED = 48, 200
META = {"title": "Prairie Thunderstorm", "category": "nature",
        "description": "A shelf cloud rolls over the main street of a small prairie town in Manitoba at evening: lights come on, a dog watches from a porch, and lightning glows far back. "
                       "#manitoba #prairie #storm #pixelart"}
TEXT = ('#FFF9E2', '#FFDC5E')          # the series' light pair
TEXT_MAX_LUMA = 0.115

pk.register_ramps({
    # storm sky, and night sky: ink blue (0-1), storm blue (2-4), blue (5-6), pale blue (7-8), silver (9-10)
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # marsh reeds and cattails, dry grass: violet (0-1), plum brown (2-3), russet (4-5), straw gold (6-7), pale (8-10)
    'mb_reed': pk.make_ramp(['#2C2A5C', '#62446A', '#A46A56', '#DCA04C', '#F8D070', '#FFF2B6']),
    # river water: deep teal blue (0-2), teal (3-4), green blue (5-6), pale jade (7-8), cream shine (9-10)
    'mb_river': pk.make_ramp(['#103458', '#185C7C', '#328A9C', '#6CB8B8', '#B4DECC', '#FCF6D6']),
    # lamps, lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), amber (7), yellow (8), cream (9-10)
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # old concrete, steel: navy shade (0-2), blue slate (3-4), blue grey (5-6), silver lilac (7-8), cream (9-10)
    'mb_concrete': pk.make_ramp(['#26306A', '#4C5C94', '#7A8AB4', '#AAB2CE', '#DCD4D4', '#FAF0DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # prairie grass and canola leaf: night blue (0-1), blue green (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    # this shelf cloud: blue-black (0-1), deep blue violet (2-3), slate violet (4-5), slate blue (6-7), teal grey (8), pale teal rim (9-10)
    'mb_thunder_shelf': pk.make_ramp(['#0E1440', '#20265E', '#3C4280', '#5C709E', '#8CB4BC', '#D4ECDE']),
    # the slot of evening light under it: violet (0-1), rose (2-3), apricot (4-5), yellow gold (6-7), lemon gold (8), pale (9-10)
    'mb_thunder_light': pk.make_ramp(['#4C4488', '#9C6490', '#E8946C', '#FFC23C', '#FFDC58', '#FFF2A8']),
    # rain far off, with lightning inside it: dark violet (0-2), violet (3-5), lilac (6-7), lilac white (8-10)
    'mb_thunder_glow': pk.make_ramp(['#34346E', '#4E4C8E', '#7470B4', '#A79CDA', '#D8CCF6', '#FBF4FF']),
    # old brick at dusk: plum (0-1), wine (2), brick (3-5), rose orange (6-7), apricot (8-10)
    'mb_thunder_brick': pk.make_ramp(['#2C1C50', '#642E56', '#984450', '#CC7252', '#F0AE7C', '#FFE0B8']),
    # the street at dusk, and lamplight on it: night violet (0-1), slate violet (2-3), lilac slate (4-5), rose (6), amber (7-8), pale gold (9-10)
    'mb_thunder_road': pk.make_ramp(['#232558', '#43457C', '#6E6A9A', '#BE8488', '#F6B868', '#FFE8A8']),
})
FINE = ('mb_thunder_light',)          # ramps laid in quarter steps; the others in half steps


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- the shelf cloud

PLAN = {
    # edge: the lower rims of the three plates, far (upper) to near (lower), as (column, row); down: rows the town stands lower
    True: dict(down=0, porch=0, lift=(4.2, 4.6, 4.6), edges=[[(-8, 22), (8, 16), (24, 11), (42, 7), (56, 6), (72, 8)], [(-8, 29), (8, 24.5), (24, 20), (42, 16), (56, 15), (72, 17)], [(-8, 35), (8, 32), (24, 28.5), (42, 25), (56, 24), (72, 25)]]),
    False: dict(down=5, porch=3, lift=(1.3, 4.0, 4.4), edges=[[(-8, 31), (8, 28.5), (24, 27), (42, 26.6), (51, 24), (58, 16), (72, 6)], [(-8, 34.5), (8, 32.5), (24, 30.5), (42, 29), (54, 27), (63, 23), (72, 18)],
                                [(-8, 38.5), (8, 37), (24, 35), (42, 33.5), (56, 32), (72, 30)]]),
}
HORIZON = 42
RIMS = {True: [7.4, 8.4, 9.4], False: [5.8, 7.8, 9.2]}      # how pale each plate's rim is, art and face


def creep(p, far=4):
    """Whole columns the cloud has crept forward at pose p: out and back once a loop."""
    return int(round(far * math.sin(math.pi * p / BEATS) ** 2))


def shelf(T, edges, p=0, lift=(4.2, 4.6, 4.6)):
    """Three curved plates, each dark under the rim of the one above and paler toward its own torn rim; above the first lies the plain dark deck."""
    above = upper = np.full(N, -14.0)
    for i, pts in enumerate(edges):
        at = XX[0] + creep((p - 1.5 * (2 - i)) % BEATS, 3 + (i == 2)) * (i > (0 if lift[0] > 2 else 1))         # on the face only the nearest plate moves
        low = curve(pts, np.clip(at, pts[0][0], pts[-1][0])) + [1.8, 2.4, 2.8][i] * (vn(at, 0 * at, 9.0, 21 + i) - 0.5) + [0.8, 1.1, 1.5][i] * (vn(at, 0 * at, 3.4, 31 + i) - 0.5)
        deep = np.maximum(low - upper, 1)
        u = np.clip((YY - upper) / deep, 0, 1)
        upper, low = low, np.round(low)
        along = vn((XX + at - XX[0] + 1.6 * YY) / 13.0 + u * 0.6, u * deep / 2.0, 1.0, 41 + i)
        s = [0.8, 0.9, 1.0][i] + lift[i] * np.interp(u, [0, 0.25, 0.6, 1.0], [0, 0.22, 0.62, 1.0]) + 1.7 * (along - 0.5) * (0.3 if i == 0 and lift[0] < 2 else 1)
        on = (YY <= low) & (YY > above - 0.5)
        T.put(on, 'mb_thunder_shelf', np.clip(whole(s, 1), 0, 10))
        tear = vn(at, 0 * at, 4.0, 51 + i)
        rim = RIMS[lift[0] > 2][i]
        T.put(on & (YY == low) & (tear > 0.16), 'mb_thunder_shelf', whole(np.broadcast_to(rim - 1.6 * (tear < 0.40), (N, N)), 1))
        T.put(on & (YY == low - 1) & (tear > 0.30), 'mb_thunder_shelf', whole(np.broadcast_to(rim - 1.6 - 1.2 * (tear < 0.55), (N, N)), 1))
        above = low
    return above


def light(T, low, horizon, p):
    """The slot under the shelf: yellow gold along the horizon, rose just under the cloud, sinking to violet behind the town where far rain hangs; and the cloud's dark torn underside."""
    q = np.clip((YY - low) / np.maximum(horizon - low, 1), 0, 1)
    slot = (YY > low) & (YY < horizon + 4)
    rain = ease((XX + 0.15 * (YY - horizon) - 24 + 2.2 * (vn(XX + 0.15 * YY, YY / 9, 2.0, 63) - 0.5)) / 17.0)               # 0 clear evening, 1 the thick of the rain
    s = np.interp(q, [0, 0.16, 0.32, 0.55, 0.85, 1.0], [1.0, 2.4, 4.6, 6.2, 7.6, 8.6])
    T.put(slot, 'mb_thunder_light', np.maximum(whole(s - rain * (s - 0.6), 4), 0.5))
    T.put(slot & (rain > 0.76), 'mb_thunder_glow', whole(1.8 + 1.4 * q - 0.8 * (vn(XX + 0.2 * YY, 0 * YY, 1.6, 64) > 0.5), 1))
    at = XX + creep(p, 4)
    rag = np.round(0.6 + 2.8 * vn(at, 0 * at, 4.4, 61))
    T.put((YY > low) & (YY <= low + rag), 'mb_thunder_shelf', 1.0)
    T.put((YY > low) & (YY == low + rag), 'mb_thunder_light', 0.5 + 0.0 * XX)


# ---- lightning far back

FLASH = {10: 0.2, 11: 0.45, 12: 0.75, 13: 1.0, 14: 1.0, 15: 0.85, 16: 0.65, 17: 0.45, 18: 0.28, 19: 0.12}
BOLT = [(43, -13), (43, -12), (42, -11), (42, -10), (43, -9), (43, -8), (42, -7), (41, -6), (41, -5), (40, -4), (40, -3)]
TWIG = [(44, -7), (45, -6)]


def lightning(T, low, horizon, p):
    k = FLASH.get(p, 0)
    if not k:
        return
    d = np.hypot((XX - 43) / 7.5, (YY - (horizon - 12)) / 6.0)
    up = 4.2 * k * np.clip(1.15 - d, 0, 1)
    for name in ('mb_thunder_glow', 'mb_thunder_shelf'):
        on = T.name == T.index(name)
        T.step[on] = np.clip(T.step[on] + whole(up * (1.0 if name == 'mb_thunder_glow' else 0.7), 1)[on], 0, 8.5)
    if k >= 0.6:
        for x, r in BOLT + TWIG:
            if T.name[horizon + r, x] == T.index('mb_thunder_glow') or r < -8:
                T.dot(x, horizon + r, 'mb_thunder_glow', 10 if k >= 0.85 else 7.5)


# ---- the town

VX = 24
# from far to near: first and last column, height (1: two storeys), ramp, step, columns of side wall seen above the next roof
FRONTS = [(27, 29, 0.75, 'mb_wood', 3.0, 0), (30, 32, 1.15, 'mb_thunder_brick', 3.0, 1), (33, 36, 0.75, 'mb_white', 2.6, 0), (37, 42, 1.08, 'mb_river', 2.6, 3), (43, 51, 0.70, 'mb_reed', 4.4, 0), (52, 64, 0.90, 'mb_thunder_brick', 3.4, 0)]


def rows_at(x, h, horizon):
    k = (x - VX) / 39.0
    return int(round(horizon - h * 16 * k)), int(round(horizon + 12.5 * k))


def town(T, horizon):
    for x0, x1, h, ramp, step, side in FRONTS:
        top1 = rows_at(x1, h, horizon)[0]
        for x in range(x1 + 1, x1 + 1 + side):
            for y in range(top1 + 1, horizon + 4):
                T.dot(x, y, ramp, step - 1.4)
        for x in range(x0, x1 + 1):
            top, foot = rows_at(x, h, horizon)
            for y in range(top, foot + 1):
                T.dot(x, y, ramp, step + (1.6 if y == top else 0) - (1.0 if y == top + 2 and x > 32 else 0) - (1.2 if x == x1 and x1 < 63 else 0))


# windows and lamps: panes as (column, rows below the horizon, columns, rows); on: the pose it starts to come on; off: the pose it starts to go out (None: lit all loop)
LIGHTS = [
    dict(panes=[(54, 2, 4, 5)], on=None, off=None, step=8.6),                     # the near shop
    dict(panes=[(54, -5, 2, 3)], on=8, off=20, step=8.0),
    dict(panes=[(59, -7, 2, 4)], on=29, off=24, step=8.4),
    dict(panes=[(44, 2, 4, 3)], on=28, off=19, step=8.4),
    dict(panes=[(38, -3, 1, 2)], on=5, off=23, step=8.0),
    dict(panes=[(41, -4, 1, 3)], on=None, off=None, step=8.2),
    dict(panes=[(38, 2, 3, 2)], on=2, off=18, step=8.0),
    dict(panes=[(34, 1, 2, 2)], on=31, off=25, step=8.0),
    dict(panes=[(31, -2, 1, 2)], on=None, off=None, step=7.6),
    dict(panes=[(28, 0, 1, 1)], on=3, off=26, step=7.6),
    dict(panes=[(21, 0, 1, 1)], on=30, off=17, step=7.6),
]
# street lamps: column of the post, its top and foot below the horizon, how far the arm reaches toward the street, reach of its pool, on, off
LAMPS = [dict(x=50, top=-13, foot=10, arm=3, pool=13.0, on=27, off=22), dict(x=36, top=-8, foot=5, arm=2, pool=6.5, on=30, off=21)]


def glow_of(L, p):
    """How bright a light is at pose p, 0 to 1: up over three poses, out over four."""
    if L['on'] is None:
        return 1.0
    since, long = (p - L['on']) % BEATS, (L['off'] - L['on']) % BEATS
    return min((since + 1) / 3, 1.0) if since < long else max(0.0, 1 - (since - long + 1) / 4)


def details(T, horizon):
    """Awnings, doors and cornices, by hand."""
    for x in range(53, 60):                                       # a striped awning over the near shop
        y = horizon + (1 if x > 56 else 0)
        for j in range(2):
            T.dot(x, y + j, 'mb_white' if x % 2 else 'mb_river', (4.4 if x % 2 else 4.0) - j)
    for j in range(8):                                             # its door
        for x in (61, 62):
            T.dot(x, horizon + 4 + j, 'mb_wood', 1.4 if x == 61 else 2.2)
    for x in range(43, 49):                                        # a plain awning
        T.dot(x, horizon + 1, 'mb_red', 4.4)
    for j in range(5):
        T.dot(50, horizon + 3 + j, 'mb_wood', 1.2)
    for j in range(4):
        T.dot(42, horizon + 1 + j, 'mb_river', 0.8)


def panes(T, horizon, p):
    for L in LIGHTS:
        g = glow_of(L, p)
        for x, y, w, h in L['panes']:
            for i in range(w):
                for j in range(h):
                    T.dot(x + i, horizon + y + j, 'mb_lamp', whole(np.float64(1.0 + (L['step'] - 1.0 - 0.9 * (j == h - 1)) * g), 1))


def lamps(T, horizon, p):
    for L in LAMPS:
        g = glow_of(L, p)
        x, top = L['x'], horizon + L['top']
        for y in range(top + 1, horizon + L['foot'] + 1):
            T.dot(x, y, 'mb_storm', 0)
        for i in range(1, L['arm']):
            T.dot(x - i, top, 'mb_storm', 0)
        big = L['arm'] > 2
        for i in range(2 if big else 1):
            T.dot(x - L['arm'] + i, top + 1, 'mb_lamp', whole(np.float64(2.0 + 7.6 * g), 1))
            if big:
                T.dot(x - L['arm'] + i, top, 'mb_storm', 0)
                T.dot(x - L['arm'] + i, top + 2, 'mb_lamp', whole(np.float64(1.6 + 5.0 * g), 1))


def ground(T, horizon, p):
    """The wide street: evening light at its far end, dusk near us, with the lit windows' and lamps' warm pools laid on as steps."""
    q = YY - horizon
    on = q >= 0
    s = np.interp(q, [0, 1, 3, 7, 14, 22], [7.2, 6.2, 5.0, 4.2, 3.4, 2.8])
    s = s + 0.9 * (vn((XX - VX) / (q.clip(0) + 3) * 6, np.log(q.clip(0) + 1.5) * 6, 1.0, 71) - 0.5)
    kerb = VX + (q + 0.6) * 2.55
    s = np.where(XX > kerb, s + 0.9, s)                            # the pavement on the right
    s = np.where(np.abs(XX - kerb) < 0.7, s - 1.2, s)
    pool = np.zeros((N, N))
    for L in LAMPS:
        pool += 2.2 * glow_of(L, p) * np.exp(-((XX - L['x'] + L['arm']) / L['pool']) ** 2 - ((YY - horizon - L['foot'] - 1) / (0.34 * L['pool'])) ** 2)
    for L in LIGHTS:
        x, y, w, h = L['panes'][0]
        if y > 0 and w > 2:
            pool += 1.8 * glow_of(L, p) * np.exp(-((XX - x - w / 2 + 2) / (w + 1.5)) ** 2 - ((YY - horizon - y - h - 2) / 2.6) ** 2)
    dust = 0
    for start, row, wide in ((1, 7, 8.0), (4, 13, 11.0)):           # dust that the gust drives down the street
        at = -14 + 7.0 * ((p - start) % BEATS)
        dust = dust + 1.6 * np.exp(-((XX - at) / wide) ** 2 - ((YY - horizon - row - 1.5 * np.sin(XX / 6.0)) / 2.4) ** 2) * (0.5 + vn(XX - at, YY, 3.0, 75))
    T.put(on, 'mb_thunder_road', np.clip(whole(np.minimum(s + pool, 7.6) + dust, 1), 0, 8))
    verge = VX - 4 - (q + 0.6) * 2.1 + 1.6 * (vn(XX, YY, 2.0, 76) - 0.5)
    T.put(on & (XX < verge), 'mb_prairie', whole(np.interp(q, [0, 4, 12], [3.2, 2.4, 1.6]) + 1.2 * (vn(XX * 0.7, YY * 1.3, 2.2, 77) - 0.5), 1))


def far_side(T, horizon):
    """The far end and left side of the street: a row of elms shrinking toward the horizon, one low roof."""
    line = horizon - np.round(0.6 + 2.2 * vn(XX, 0 * XX, 5.0, 81) * (XX < 12))
    T.put((YY >= line) & (YY <= horizon) & (XX < 27), 'mb_spruce', whole(2.4 + 1.2 * (YY == line), 1))
    for x, y, a, b in [(0, -5, 4.6, 4.6), (7, -4, 3.4, 3.2), (12.5, -3.2, 2.7, 2.5), (17, -2.2, 2.2, 1.9), (25, -1.6, 2.0, 1.8)]:
        d = np.hypot((XX - x) / a, (YY - horizon - y) / b) + 0.35 * (vn(XX, YY, 1.6, 82) - 0.5)
        T.put(d < 1, 'mb_spruce', whole(2.2 + 1.6 * ((XX - x) / a * 0.6 - (YY - horizon - y) / b > 0.45), 1))
    for x in range(20):                                            # no sky shows through the row of elms
        own = np.where(T.name[:horizon, x] == T.index('mb_spruce'))[0]
        for y in range(own[0], horizon):
            if T.name[y, x] != T.index('mb_spruce'):
                T.dot(x, y, 'mb_spruce', 2.0)
    for x0, x1, h, ramp, step in [(20, 22, 2, 'mb_concrete', 1.4)]:
        for x in range(x0, x1 + 1):
            for y in range(horizon - h, horizon + 1):
                T.dot(x, y, ramp, step + 1.4 * (y == horizon - h))


# a small plain pickup parked at the kerb, its tailgate toward us and its side running up the street: w cab, g glass, h the side's lit rail, s side, u tailgate rail, t tailgate, r lamps, k tyres
TRUCK = ['...wwwwww...', '..wgwggggw..', '.hwgwggggw..', 'hhhhhuuuuuuu', 'sssssutttttu', 'skksssttttts', '.kk..rkkkkkr', '.....kk...kk']


def truck(T, x, foot):
    T.sprite(TRUCK, x, foot, dict(w=('mb_cool', 3.2), g=('mb_storm', 0.6), h=('mb_cool', 5.0), s=('mb_cool', 3.0), u=('mb_cool', 5.6), t=('mb_cool', 4.0), k=('mb_bison', 0.2), r=('mb_red', 4.4)))


# ---- the porch, the chair and the dog

def porch(T, down):
    """The near corner of a wooden porch: planks running toward us, a step down to the street."""
    top = 52 + down
    edge = 27 + np.round((YY - top) * 0.55)
    deck = (YY >= top) & (XX <= edge)
    seam = np.floor((XX - 34) / (1 + 0.045 * (YY - top)) / 4.0)
    frac = (XX - 34) / (1 + 0.045 * (YY - top)) / 4.0 - seam
    tone = 3.2 + 0.6 * (_hash(seam, 0 * seam, 91) - 0.5) - 1.0 * (frac < 0.26) - 0.6 * (XX > 15) * np.clip((XX - 15) / 14, 0, 1)
    T.put(deck, 'mb_wood', whole(tone, 2))
    T.put(deck & (YY == top), 'mb_wood', 4.8)
    for i, (dx, dy) in enumerate([(0, 3), (5, 6)]):
        on = (XX > edge + dx) & (XX <= edge + dx + 5) & (YY >= top + dy)
        T.put(on, 'mb_wood', whole(2.8 - 0.8 * i + 1.2 * (YY == top + dy), 1))


# the empty rocking chair, turned a little toward the street: h lit wood, s seat, d far legs
CHAIR = ['.hh........', 'h.hhh......', 'h.h.hh.....', 'h.h.h.h....', 'h.h.h.h....', 'h.h.h.h....', 'h.h.h.hhhhh', 'h.h.h.h...h', 'hhhhhhhhhhh', '.sssssssssh', '....d...d.h', '....d...d.h', 'h...d...d.h', '.hhhh..hhhh', '....hhhh...']
# the dog: b brown, d its dark ear, w white, k eye and nose
DOG = {
    'up': ['.......wwk..', '.....bbwww..', '....bbkbww..', '...dbbbww...', '..ddbbww....', '..ddbww.....', '...bbww.....', '..bbbbww....', '.bbbbwww....', '.bbwbbww....', 'bbwwwb.w....', 'wwwwww.ww...'],
    'ears': ['.......wwk..', '..d..bbwww..', '..ddbbkbww..', '...dbbbww...', '....bbww....', '...bbww.....', '...bbww.....', '..bbbbww....', '.bbbbwww....', '.bbwbbww....', 'bbwwwb.w....', 'wwwwww.ww...'],
    'look': ['...d........', '...ddbbb....', '....dbbbw...', '....bbkbww..', '....bbwwwwk.', '.....wwww...', '...bbwww....', '..bbbbww....', '.bbbbwww....', '.bbwbbww....', 'bbwwwb.w....', 'wwwwww.ww...'],
    'half': ['....d.........', '....ddbbb.....', '.....dbbbw....', '.....bbkbww...', '.....bbwwwwk..', '...bbbwwww....', '..bbbbwww.....', '.bbbbbbwww....', '.bbwwbb.ww....', 'bwwwwww..www..'],
    'down': ['......bbbb....', '.....ddbbbw...', '.....ddbkbww..', '.....ddbwwwwk.', '..bbbbdbwww...', '.bbbbbbbbww...', 'bbbwwwbbbww...', 'wwwwwwbbwwwww.'],
}
DOG_INK = dict(b=('mb_bison', 4.8), d=('mb_bison', 2.4), w=('mb_white', 7.2), k=('mb_bison', 0.2))
DOG_AT = [(0, 'up'), (8, 'ears'), (10, 'look'), (15, 'half'), (17, 'down'), (26, 'half'), (28, 'look'), (30, 'ears'), (31, 'up')]
# how far the empty chair leans at each pose: -1 back, 1 forward
ROCK = {5: -1, 6: -1, 7: 0, 8: 1, 9: 1, 10: 0, 11: -1, 12: -1, 13: 0, 14: 1, 15: 1}
# leaves in the gust: the pose each enters, its first column and row below the horizon, columns and rows a pose
BLOWN = [(3, -2, 5, 5, 0.5, 'mb_reed', 6.6), (4, -3, 9, 6, -0.4, 'mb_reed', 5.6), (5, 0, 6, 5, 0.7, 'mb_reed', 7.2), (7, -2, 12, 6, 0.3, 'mb_reed', 6.0), (8, -1, 3, 5, 0.8, 'mb_lamp', 5.0), (10, -2, 12, 6, -0.5, 'mb_reed', 6.8)]


def chair(T, x, foot, lean):
    rows = CHAIR
    for j, row in enumerate(rows):
        slide = lean if j < 8 else 0 if j < 12 else -lean
        T.sprite([row], x + slide, foot - len(rows) + 1 + j, dict(h=('mb_wood', 7.0), s=('mb_wood', 5.6), d=('mb_wood', 1.6)))


def blown(T, horizon, p, dog):
    """Leaves in the gust; dog: the lowest row of the dog, behind which they pass out of sight."""
    for i, (start, x, y, dx, dy, ramp, step) in enumerate(BLOWN):
        k = (p - start) % BEATS
        x, y = x + dx * k, horizon + int(round(y + dy * k + 1.4 * math.sin(1.1 * k + i)))
        if k < 13 and y < N and not (14 < x < 31 and y > dog - 14):
            T.dot(x, y, ramp, step)
            T.dot(x + 1, y - (k + i) % 2, ramp, step - 1.5)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = HORIZON + P['down']
    T.put(YY < N, 'mb_thunder_road', 2)
    low = shelf(T, P['edges'], p, P['lift'])
    light(T, low, H, p)
    lightning(T, low, H, p)
    ground(T, H, p)
    far_side(T, H)
    town(T, H)
    details(T, H)
    panes(T, H, p)
    lamps(T, H, p)
    blown(T, H, p, 59 + P['porch'])
    truck(T, 44, H + 13)
    porch(T, P['porch'])
    chair(T, 3, 57 + P['porch'], ROCK.get(p, 0))
    T.sprite(DOG[[d for q, d in DOG_AT if q <= p][-1]], 17, 59 + P['porch'], DOG_INK)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:
            for im in poses.values():                              # nothing changes beside the clock
                im[:28, 10:55] = poses[0][:28, 10:55]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'storm')


if __name__ == '__main__':
    under = np.unique(film(False)[:, 4:25, 17:46].reshape(-1, 3), axis=0)                     # every colour behind the text and within 2 px of it
    assert min(pk.contrast(rgb(t), tuple(c)) for t in TEXT for c in under) >= 4.55
    skies = {'cloud': [(y, pk.shade('mb_thunder_shelf', s)) for y, s in ((0, 1), (12, 2), (25, 3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
