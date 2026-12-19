"""butte-headframes: old mine headframes outlined in red lights above a brick town on a hillside, a gibbous moon over the valley, on a 64x64 LED panel.

The picture. Dusk over Butte, Montana, seen from the hill. The old mines' headframes still stand above the town: a tall upright tower of black steel, a long slanting leg on the side of the hoist house, and two big sheave wheels on the deck at
the top, with the hoist ropes running down from them. Small red lamps outline their legs and decks. One stands near us, a second further along the hill. Their shape follows the common pattern of Butte's headframes and is no one of them. Below
them flat-roofed blocks of brick and stone step down the hill on both sides of a steep street with lamps. Far below lie the dry flat and a line of blue mountains; a gibbous moon stands in the clear sky. There are no names and no signs.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A tiny train with a chain of warm windows slides along the flat, goes behind the hill, and comes in again from the right on the same lap. A car climbs the street once
and goes over the crest, and two windows light slowly and go dark again. The red lamps swell a little and settle; the wheels stand still.

The face. The headframe is a little smaller and lower at the left side, the whole view seven or eight rows lower, and the moon stands in the right corner. Nothing at x 10-54 above row 28 changes.

Ramps: the series' mt_* ramps, copied from going_to_the_sun.py, and five of this design's own, mt_butte_*."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'butte-headframes'
FRAMES, SPEED = 48, 200
META = {"title": "Butte at Dusk", "category": "creative",
        "description": "Old steel mine headframes outlined in red lights stand over the brick town of Butte, Montana, at dusk, a gibbous moon in the sky and a tiny train crossing the valley far below. "
                       "#montana #butte #pixelart"}
# the series' light pair, for dusk and night: a clock in warm cream and a date in apricot
TEXT_LIGHT = ('#FFF2D4', '#FFD0A0')
TEXT_LIGHT_MAX_LUMA = 0.112

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # ---- the series' ramps, from going_to_the_sun.py
    # the far range in haze: blue (0-1), slate lilac (2-4), mauve (5), rose apricot (6-7), apricot light (8-10)
    'mt_range': pk.make_ramp(['#34509C', '#5870B8', '#8C8AC8', '#CCA0B8', '#FCC6A0', '#FFEAC4']),
    # old brick: ink plum (0-1), plum red (2-3), brick (4-5), rosy brick (6-7), peach (8-10)
    'mt_brick': pk.make_ramp(['#2A1448', '#5C2454', '#98404E', '#CC6C5A', '#F4A888', '#FFE2C8']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mt_lamp': pk.make_ramp(['#1C1E5C', '#602A6C', '#C0504E', '#FF983C', '#FFD26C', '#FFF8D6']),
    # red outline lights: plum dark (0-2), crimson (3-4), red light (5-7), rose light (8-9), pink-white heart (10)
    'mt_glow': pk.make_ramp(['#200E48', '#5C1254', '#B81648', '#FF3848', '#FF8C84', '#FFE4DA']),
    # ---- this design's own
    # dusk after a clear day: deep blue (0-1), violet blue (2-3), violet (4-5), rose (6-7), apricot (8-10)
    'mt_butte_sky': pk.make_ramp(['#142468', '#27409A', '#5252AE', '#A868B0', '#F28E90', '#FFC080']),
    # the dry hill and the flat below it at dusk: ink plum (0-1), violet brown (2-4), dusty rose (5-6), straw in lamplight (7-10)
    'mt_butte_hill': pk.make_ramp(['#1E1844', '#3A2C5C', '#64486E', '#966C78', '#D09C78', '#FFD898']),
    # old dressed stone at dusk: ink violet (0-1), mauve (2-4), warm stone (5-6), cream (7-10)
    'mt_butte_stone': pk.make_ramp(['#2E2458', '#5E4878', '#94708C', '#C8A090', '#F0CCA4', '#FFF0D0']),
    # the street at dusk and in the light of its lamps: night violet (0-1), slate violet (2-4), mauve rose (5-6), honey (7-8), pale gold (9-10)
    'mt_butte_road': pk.make_ramp(['#221E54', '#443E7C', '#74609A', '#B8807C', '#F4B468', '#FFE6A4']),
    # the moon: lilac shade (0-3), pearl (4-6), cream (7-10)
    'mt_butte_moon': pk.make_ramp(['#8C80C0', '#B8A4CC', '#E0C8CC', '#F8E4C8', '#FFF4D8', '#FFFBEC']),
})
FINE = ('mt_butte_sky',)                 # ramps laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the sky, the moon, the mountains and the flat

# the moon a few days before full, by hand: its right limb is round, its left one worn away. c cream, p pearl, s the soft seas, d the dim edge
MOON = ['...ccc..',
        '..dcccc.',
        '.dccsccc',
        '.dcssscc',
        'dpccsscc',
        'dpcccscc',
        'dpcscccc',
        '.dpcccc.',
        '..dccc..']


def sky(T, P):
    """Deep blue falling through violet and rose to apricot, warmer toward the right, where the sun went down."""
    s = np.interp(YY, *zip(*P['sky']))
    warm = np.clip((YY - P['warm']) / 10.0, 0, 1)
    T.put(YY < N, 'mt_butte_sky', whole(np.clip(s + warm * 0.9 * (XX - 32) / 32, 0, 10), 4))
    x, y = P['moon']
    T.sprite(MOON, x, y + len(MOON) - 1, dict(c=('mt_butte_moon', 8.0), p=('mt_butte_moon', 6.0), s=('mt_butte_moon', 4.0), d=('mt_butte_moon', 0.5)))


def far(T, P):
    """A line of blue mountains, and the flat below it."""
    top = np.round(np.interp(XX, *zip(*P['range'])))
    T.put(YY >= top, 'mt_range', np.where(YY - top < 1, 1.6, np.where(vn(XX * 1.0 - 0.8 * YY, YY, 5.0, 4) > 0.55, 0.9, 0.3)))
    low = P['flat']
    T.put(YY >= low, 'mt_butte_hill', whole(5.2 - 0.12 * (YY - low) + 1.2 * (vn(XX, YY * 3.2, 7.0, 8) - 0.5), 2))
    for x, y in P['farm']:
        T.dot(x, y, 'mt_lamp', 6.6)


def train_at(p):
    """The train's first column at pose p: two pixels a pose to the left on a lap of 64, so the loop closes with no second train."""
    return (41 - 2 * p) % 64


def train(T, P, p):
    """One tiny train: a lamp in front, a dark engine, then a chain of warm windows."""
    (shift, y), x0 = P['train'], train_at(p)
    x0 += shift
    for i in range(13):
        for x in (x0 + i, x0 + i - 64):
            if i == 0:
                T.dot(x, y, 'mt_lamp', 9.6)
                continue
            T.dot(x, y, 'mt_lamp', 7.6 if i % 2 == 0 and i > 3 else 1.0)
            T.dot(x, y - 1, 'mt_range', 1.5 if i > 3 else 1.0)


def hill(T, P):
    """The dry hill: its crest, then plain dark ground behind the houses."""
    top = np.round(np.interp(XX, *zip(*P['crest'])))
    T.put(YY >= top, 'mt_butte_hill', np.where(YY - top < 1, 3.2, whole(1.9 + 0.9 * (vn(XX, YY * 1.5, 5.0, 3) - 0.5), 2)))


# ---- the headframes

def leg(T, x0, y0, x1, y1, wide=2, lit=-1, every=3, glow=0.0, start=1, steel=1.0):
    """One steel leg from (x0, y0) down to (x1, y1): `wide` columns of black steel; its outer column (lit: -1 left, 1 right, 0 none) carries the red outline, a lamp every `every` rows and their glow on the steel between."""
    for y in range(y0, y1 + 1):
        x = math.floor(x0 + (x1 - x0) * (y - y0) / (y1 - y0) + 0.5)
        for i in range(wide):
            edge = (lit < 0 and i == 0) or (lit > 0 and i == wide - 1)
            if not edge:
                T.dot(x + i, y, 'mt_steel', steel)
            else:
                T.dot(x + i, y, 'mt_glow', (6.6 + swell_at(T, x + i, y, glow)) if (y - y0) % every == start else 3.4)


def swell_at(T, x, y, glow):
    """The lamps' small slow swell; on the face it is nothing at all beside the clock."""
    return glow * (1.0 if not T.face else float(np.clip((y - 28) / 6, 0, 1)) if 9 < x < 55 else 1.0)


# the near sheave wheel, 9 px, and the one behind it: r the rim, l the rim's lit side, s the four slanting spokes, h the hub
WHEEL = ['..lllll..',
         '.l...s.l.',
         'l....s..l',
         'lss.....l',
         'r...h...l',
         'r.....ssl',
         'r..s....l',
         '.r.s...r.',
         '..rrrrr..']


def headframe(T, x, foot, H, glow=0.0):
    """The near headframe from the side. x: the column of its upright leg; foot: the row it stands on; H: its measures."""
    deck = foot - H['leg']
    S = 'mt_steel'
    mid, run = H['mid'], H['run']
    wx, wy = H['wheel']
    # the hoist ropes, from the top of the wheel down to the hoist house
    hx, hy = H['house']
    line(T, x + wx + 7, deck + wy - 5, x + hx, deck + hy, S, 4.6)
    for j, row in enumerate(['...kk...', '.kkkkkk.', 'kkkkkkkk', 'bbbbbbbb', 'boobbobb', 'bbbbbbbb']):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + hx - 1 + i, foot - 4 + j, *dict(k=(S, 2.6), b=('mt_brick', 3.4), o=('mt_lamp', 7.6))[ch])
    # thin braces, one zigzag in each half: they meet the legs only at their ends
    for (ax, ay), (bx, by) in H['brace']:
        line(T, x + ax, deck + ay, x + bx, deck + by, S, 3.4)
    # the two upright legs and the slanting one
    leg(T, x + mid, deck + 2, x + mid, foot, lit=0)
    leg(T, x + mid + 1, deck + 2, x + mid + 1, foot, 1, lit=0, steel=2.6)
    leg(T, x + mid + 3, deck + 2, x + run, foot, lit=1, glow=glow)
    leg(T, x, deck + 2, x, foot, lit=-1, glow=glow)
    # the wheels, the far one half behind the near one, on their bearers
    T.sprite([r.replace('s', '.').replace('h', '.') for r in WHEEL], x + wx - 3, deck + wy - 1, dict(r=(S, 1.0), l=(S, 2.0)))
    for j in range(9):
        for i in range(9):
            if (i - 4) ** 2 + (j - 4) ** 2 < 15:
                T.step[deck + wy - 8 + j, x + wx + i] = T.clear[0][deck + wy - 8 + j, x + wx + i]
                T.name[deck + wy - 8 + j, x + wx + i] = T.clear[1][deck + wy - 8 + j, x + wx + i]
    T.sprite(WHEEL, x + wx, deck + wy, dict(r=(S, 7.2), l=(S, 8.6), s=(S, 7.0), h=(S, 8.2)))
    # the deck: one row of red lamps over one of black steel
    for i in range(H['deck'][0], H['deck'][1] + 1):
        T.dot(x + i, deck, 'mt_glow', (6.6 + swell_at(T, x + i, deck, glow)) if (i - H['deck'][0]) % 3 == 1 else 3.4)
        T.dot(x + i, deck + 1, S, 1.0)


# its two wheels: k the far one's rim, l the near one's, s its four spokes' ends, h the hub
SMALL_WHEEL = ['..kkk....',
               '.k..lll..',
               'k..l..sl.',
               'k.ls....l',
               'k.l..h..l',
               '.kl....sl',
               '...ls..l.',
               '....lll..']


def small_frame(T, x, foot, tall, run, glow=0.0):
    """A headframe further up the hill, from the same side: an upright tower, one slanting leg, a deck with its lamps and two small wheels."""
    S, deck = 'mt_steel', foot - tall + 8
    for (ax, ay), (bx, by) in (((4, 5), (7, 9)), ((4, 13), (7, 9))):
        line(T, x + ax, deck + ay, x + bx, deck + by, S, 3.4)
    leg(T, x + 3, deck + 1, x + 3, foot, 1, lit=0)
    leg(T, x + 4, deck + 1, x + run, foot, 2, lit=1, every=2, glow=glow)
    leg(T, x, deck + 1, x, foot, 1, lit=-1, every=2, glow=glow)
    T.sprite(SMALL_WHEEL, x - 2, deck - 1, dict(k=(S, 1.0), l=(S, 5.4), s=(S, 4.4), h=(S, 4.4)))
    for i in range(-2, 8):
        T.dot(x + i, deck, 'mt_glow', 3.4 if i % 2 else 6.4 + swell_at(T, x + i, deck, glow))


# ---- the town

def block(T, x0, x1, roof, foot, paint, step, floors, storey=4, size=(1, 2), gap=3, left=2, side=0, wall=2, cap=1, chimney=None, lights=(0, 0)):
    """One building. x0..x1: its front; roof: its cornice's row; paint, step: its wall; floors: its windows from the top storey down, one letter each, o lit, a amber, d dim, . dark, _ none;
    storey: rows from storey to storey; size: a window's columns and rows; gap: columns from window to window; left: the first window's column; side: which way its shaded side wall turns (1 right, -1 left), `wall` columns wide."""
    for y in range(roof, min(N, foot + 1)):
        for x in range(x0, x1 + 1):
            T.dot(x, y, paint, step - 0.5 * ((x * 2 + (y % 2) * 3 + y // 2) % 7 == 0))
        for i in range(1, wall + 1 if side else 0):
            T.dot((x1 + i) if side > 0 else (x0 - i), y, paint, max(0.5, step - 2.2))
    a, b = (x0, x1 + wall) if side > 0 else (x0 - wall, x1) if side < 0 else (x0, x1)
    for x in range(a, b + 1):                         # the flat roof behind the cornice, the cornice, its shadow
        own = x0 <= x <= x1
        if a < x < b:
            T.dot(x, roof - 1, 'mt_steel', 3.4)
        for c in range(cap):
            T.dot(x, roof + c, paint, step + (2.4 if own else -0.6))
        T.dot(x, roof + cap, paint, step - (1.4 if own else 2.6))
    if chimney:
        for cx in chimney:
            for y in (roof - 3, roof - 2):
                T.dot(cx, y, 'mt_brick', 3.4 if y > roof - 3 else 4.6)
                T.dot(cx + 1, y, 'mt_brick', 1.6)
    tones = dict(o=8.0, a=6.4, d=4.4)
    for j, row in enumerate(floors):
        for i, ch in enumerate(row):
            if ch == '_':
                continue
            for u in range(size[0]):
                for v in range(size[1]):
                    x, y = x0 + left + i * gap + u, roof + cap + 2 + j * storey + v
                    if y <= foot and x <= x1:
                        if ch in tones:
                            T.dot(x, y, 'mt_lamp', tones[ch] - 0.6 * (v == size[1] - 1 and size[1] > 1))
                        elif ch in '12' and lights[int(ch) - 1] > 0.04:
                            T.dot(x, y, 'mt_lamp', 1.4 + 6.6 * lights[int(ch) - 1])
                        else:
                            T.dot(x, y, 'mt_steel', 3.6 if v == 0 else 2.8)


def street(T, P):
    """The steep street: it climbs away from us between the houses and narrows to the crest."""
    L, R = np.interp(YY, *zip(*[(r, a) for r, a, b in P['street']])), np.interp(YY, *zip(*[(r, b) for r, a, b in P['street']]))
    on = (YY >= P['street'][0][0]) & (XX >= np.round(L)) & (XX <= np.round(R))
    T.put(on, 'mt_butte_road', 2.6)
    T.put(on & ((XX == np.round(L)) | (XX == np.round(R))) & (YY > P['street'][0][0] + 4), 'mt_butte_road', 4.0)


def lamplight(P):
    """The steps the street lamps add on the ground and the walls beside them."""
    up = np.zeros((N, N))
    for x, y, r in P['lamps']:
        up = np.maximum(up, 4.4 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2))
    return whole(up, 2)


def lamps(T, P):
    for x, y, r in P['lamps']:
        tall = int(round(r * 0.7)) + 1
        for j in range(1, tall):
            T.dot(x, y - j, 'mt_steel', 2.8)
        T.dot(x, y - tall, 'mt_lamp', 7.4)
        T.dot(x, y - tall - 1, 'mt_lamp', 9.6)


# the car from behind as it climbs: (the last row it is this size, rows). k its dark body, w its back window, t its lamps
CAR = [(44, ['kk']), (49, ['kkk', 'tkt']), (56, ['.kkk.', 'kwwwk', 'tkkkt']), (70, ['.kkkk.', 'kwwwwk', 'kkkkkk', 'tkkkkt', 'k....k'])]


def car(T, P, p):
    a, b = P['drive']
    if not a <= p <= b:
        return
    u = (p - a) / (b - a)
    y = int(round(66 + (P['street'][0][0] + 2 - 66) * (1 - (1 - u) ** 1.35)))
    L, R = np.interp(y, *zip(*[(r, q) for r, q, _ in P['street']])), np.interp(y, *zip(*[(r, q) for r, _, q in P['street']]))
    rows = next(q for low, q in CAR if y <= low)
    w = len(rows[0])
    x = int(round(L + (R - L) * 0.70 - w / 2))
    for j in range(1, 3 + w // 2):                    # its lamps on the road ahead
        for i in range(0, w):
            q = y - len(rows) - j + 1
            if q > P['street'][0][0] and T.names[T.name[q, min(63, x + i)]] == 'mt_butte_road':
                T.step[q, x + i] = min(7.5, T.step[q, x + i] + 3.0 - 0.6 * j - 0.8 * (i in (0, w - 1)))
    T.sprite(rows, x, y, dict(k=('mt_steel', 2.0), w=('mt_steel', 5.4), t=('mt_glow', 5.6)))


# ---- the two layouts

# the town, far houses first
TOWN = (
    dict(x0=1, x1=8, roof=38, foot=46, paint='mt_butte_stone', step=3.6, floors=('o.o', '..a'), storey=3, size=(1, 1), left=1, gap=3, side=1, chimney=(2,)),
    dict(x0=12, x1=19, roof=36, foot=46, paint='mt_brick', step=4.0, floors=('.oo', 'a..', '.o.'), storey=3, size=(1, 1), left=1, gap=3, side=1, chimney=(17,)),
    dict(x0=23, x1=29, roof=39, foot=48, paint='mt_brick', step=5.0, floors=('o.', '.a', 'o.'), storey=3, size=(1, 1), left=1, gap=3, side=1),
    dict(x0=41, x1=47, roof=41, foot=48, paint='mt_brick', step=3.6, floors=('.o', 'a.'), storey=3, size=(1, 1), left=2, gap=3, side=-1, chimney=(45,)),
    dict(x0=50, x1=57, roof=44, foot=52, paint='mt_butte_stone', step=3.8, floors=('o.o', '.a.'), storey=3, size=(1, 1), left=1, gap=3),
    dict(x0=0, x1=10, roof=45, foot=56, paint='mt_brick', step=3.4, floors=('.oo', 'o..', 'a..'), left=2, side=1),
    dict(x0=16, x1=28, roof=44, foot=58, paint='mt_brick', step=4.4, floors=('o..o', '.oa1', '..o.'), left=2, side=1, wall=3),
    dict(x0=46, x1=55, roof=49, foot=60, paint='mt_brick', step=4.6, floors=('2o.', 'o.a', '.o.'), left=2, side=-1, wall=3),
    dict(x0=59, x1=63, roof=48, foot=63, paint='mt_brick', step=3.4, floors=('o.', '.o', 'a.'), left=1, side=-1, chimney=(61,)),
    dict(x0=0, x1=14, roof=54, foot=63, paint='mt_butte_stone', step=4.2, floors=('.oo.', 'o..a'), left=2, gap=3, side=1, storey=5),
    dict(x0=20, x1=29, roof=56, foot=63, paint='mt_brick', step=3.6, floors=('o.o', '...'), left=2, side=1, wall=3, storey=5),
    dict(x0=54, x1=63, roof=57, foot=63, paint='mt_brick', step=5.0, floors=('.oo', '...'), left=2, side=-1, wall=3, storey=5),
)
ROAD = ((40, 34, 35), (46, 34, 38), (52, 34, 41), (63, 34, 49), (74, 34, 58))
LAMPS = ((33, 44, 3.0), (40, 49, 4.0), (33, 54, 5.0), (46, 60, 7.0))


def lowered(rows):
    """The town moved down by `rows`, for the face."""
    return (tuple(dict(b, roof=b['roof'] + rows, foot=b['foot'] + rows) for b in TOWN), tuple((r + rows, a, b) for r, a, b in ROAD), tuple((x, y + rows, r) for x, y, r in LAMPS))


PLAN = {
    True: dict(
        sky=((0, 1.5), (8, 2.75), (16, 4.75), (22, 7.0), (27, 9.0), (31, 9.75)), warm=14,
        moon=(39, 5),
        range=((0, 30), (8, 28), (16, 29), (24, 27), (31, 29), (38, 28), (44, 26), (49, 27), (54, 29), (59, 28), (63, 27)), flat=32,
        farm=((47, 34), (60, 40), (62, 34)), train=(-1, 36),
        crest=((0, 34), (35, 34), (40, 37), (44, 40), (52, 43), (63, 45)),
        near=(5, 34), H=dict(leg=22, mid=6, run=26, deck=(-2, 12), wheel=(2, -1), house=(29, 18),
                             brace=(((2, 9), (5, 2)), ((2, 9), (5, 16)), ((2, 22), (5, 16)), ((8, 8), (10, 4)), ((8, 8), (17, 13)), ((8, 19), (17, 13)))),
        small=((50, 43, 25, 11),),
        street=ROAD, lamps=LAMPS, blocks=TOWN, drive=(6, 24)),
}
_town, _road, _lamps = lowered(7)
PLAN[False] = dict(
    sky=((0, 1.0), (12, 2.0), (22, 3.25), (26, 5.0), (31, 7.5), (35, 9.0), (39, 9.75)), warm=26,
    moon=(53, 7),
    range=tuple((x, r + 8) for x, r in PLAN[True]['range']), flat=40,
    farm=tuple((x, r + 8) for x, r in PLAN[True]['farm']), train=(0, 44),
    crest=tuple((x, r + 7) for x, r in PLAN[True]['crest']),
    near=(2, 41), H=dict(leg=20, mid=6, run=23, deck=(-2, 12), wheel=(2, -1), house=(25, 16),
                         brace=(((2, 8), (5, 2)), ((2, 8), (5, 14)), ((2, 20), (5, 14)), ((8, 7), (10, 4)), ((8, 7), (16, 12)), ((8, 17), (16, 12)))),
    small=((51, 50, 24, 10),),
    street=_road, lamps=_lamps, blocks=_town, drive=(6, 24))


def lights_at(p):
    """How bright the two windows that come and go are at pose p, 0 to 1."""
    return tuple(float(ease((p - a) / 5) * (1 - ease((p - b) / 5))) for a, b in ((3, 20), (11, 26)))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    T.face = not art
    glow = 0.5 * math.sin(2 * math.pi * p / BEATS)
    sky(T, P)
    T.clear = T.step.copy(), T.name.copy()
    far(T, P)
    train(T, P, p)
    hill(T, P)
    for x, foot, tall, run in P['small']:
        small_frame(T, x, foot, tall, run, glow)
    headframe(T, *P['near'], P['H'], glow)
    street(T, P)
    on = lights_at(p)
    for b in P['blocks']:
        block(T, lights=on, **b)
    up = lamplight(P)
    warm = np.isin(T.name, [T.index(n) for n in ('mt_butte_road', 'mt_butte_hill')])
    wall = np.isin(T.name, [T.index(n) for n in ('mt_brick', 'mt_butte_stone')])
    T.step = np.where(warm, np.minimum(T.step + up, 8.5), np.where(wall, np.minimum(T.step + whole(0.4 * up, 2), 7), T.step))
    car(T, P, p)
    lamps(T, P)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'town')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('mt_butte_sky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
