"""fire-escape-garden: the garden on a New York fire escape at golden hour, fourth of the New York series.

The picture. We stand on the iron landing. Two staked tomato plants in a terracotta and a blue pot crowd it, red and orange fruit among broad leaves that the low sun shines through, with a tub of basil
beside them and a copper-green watering can by the wall. On the left our own brick wall, violet-wine in shade and warm at its corner, one steep flight of iron steps down it, and an open window with a lamp,
a curtain and a pot of ivy on the sill. Laundry sags across to the house over the way. Beyond the rail lie low invented roofs and chimneys in lilac haze under a lilac, rose and gold sky.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A breeze passes: the curtain lifts, then the tomato leaves lean, then the laundry swings, and all come to rest. Meanwhile the
pigeons wheel once over the roofs as one shape, turning pale together and dark again. At the end one drop falls from the can's spout and leaves a short wet gleam. Frame 0 is the quiet before.

The face. The same garden, smaller, under a plain sky; one laundry line, behind the plants. Nothing at x 10-54 above row 28 moves, and the text stands on sky alone.

Crosses. The rail's uprights end under the top rail, the treads end at the strings, the stakes stand clear of the laundry lines, and the window has no bars.

The ramps and the first helpers are the opener's (brooklyn_bridge_dawn.py). New here: leaf and plant, FRUIT, basil, trailer, WASH with washing, PIGEON with flock, bricks, window, stairs, railing, landing, gust.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fire-escape-garden'
FRAMES, SPEED = 48, 200
META = {"title": "Fire Escape Garden", "category": "creative",
        "description": "Golden hour on a New York fire escape crowded with tomato plants and basil, laundry swaying between the buildings and pigeons "
                       "wheeling over the roofs. #newyork #garden #pixelart"}
# the series' day and sunset pair, dark on pale: a wine-brown clock and a harbour-teal date
TEXT = ('#43102A', '#062C3C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunset sky: violet (0-1), orchid (2-3), rose (4-5), coral (6-7), gold (8), pale gold (9-10)
    'ny_sunset': pk.make_ramp(['#8A78C4', '#B890CC', '#E29CBC', '#FBA890', '#FFC67C', '#FFEAA8']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # pale city haze, far blocks: violet-blue (0-2), lilac (3-5), rose lilac (6-7), peach (8), pale gold (9-10)
    'ny_haze': pk.make_ramp(['#5C64A0', '#8484BC', '#AE9CCC', '#D6AEC8', '#F8C4B4', '#FFE6B8']),
    # brownstone: plum shade (0-2), chocolate (3-4), brownstone (5-6), rosy tan (7-8), sunlit edge (9-10)
    'ny_brownstone': pk.make_ramp(['#2A1638', '#542840', '#844040', '#B4644C', '#E29C6C', '#FFDCA0']),
    # red brick: wine shade (0-2), brick (3-4), red brick (5-6), coral (7-8), sunlit edge (9-10)
    'ny_brick': pk.make_ramp(['#34143E', '#6C2444', '#A83C40', '#D86448', '#F49C68', '#FFDCA2']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # fern and moss: deep teal (0-1), moss shade (2-3), moss (4-5), bright fern (6-8), wet light (9-10)
    'ny_fern': pk.make_ramp(['#0C2C40', '#185044', '#36803C', '#78B03C', '#C4DC5C', '#F6F6AC']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # sail cloth: blue-violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), sunlit (9-10)
    'ny_sail': pk.make_ramp(['#6468A8', '#9C94CC', '#D0B8D8', '#F4D4CC', '#FFEACC', '#FFFCEC']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # violet flowers (lilac, petunia): deep violet (0-2), violet (3-5), lilac (6-7), pale (8-10)
    'ny_petunia': pk.make_ramp(['#3C2480', '#6C40B0', '#9C6CD4', '#C89CE8', '#E8C8F4', '#FFF0FA']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
})
FINE = ('ny_sunset',)          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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



def sky(T, stops, glow=None, ramp='ny_sunset'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def skyline(T, blocks, foot, ramp='ny_haze', step=5.0, sun_x=None, edge=1.4):
    """A far city in haze, invented: (from column, width, rows tall, tone added), far ones first. One flat tone a block and a paler edge on the side toward the sun; no windows, no spires, no two
    neighbours alike. sun_x: blocks near that column melt into the glow."""
    for x, w, tall, tone in blocks:
        on = (XX >= x) & (XX < x + w) & (YY > foot - tall) & (YY <= foot)
        near = 0 if sun_x is None else 2.2 * np.exp(-((XX - sun_x) / 9.0) ** 2)
        T.put(on, ramp, whole(step + tone + near + edge * (XX < x + 1), 2))


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


# ---- the garden, all laid by hand

def leaf(T, x, y, ang, long, wide, tone, droop=0.12, ramp='ny_leaf', glow=0.0):
    """One tomato leaf from its stalk at (x, row): ang in degrees (0 right, 90 down), bending down toward its tip, its edge cut into lobes. Two flat tones either side of a pale rib;
    glow: steps added toward the tip, where the low sun comes through it."""
    a = math.radians(ang)
    sub = (np.arange(3) - 1) / 3
    hit = np.zeros((N, N))
    for ox in sub:
        for oy in sub:
            dx, dy = XX + ox - x, YY + oy - y
            side = 1 if math.cos(a) >= 0 else -1
            u = dx * math.cos(a) + dy * math.sin(a)
            v = (-dx * math.sin(a) + dy * math.cos(a)) * side
            t = np.clip(u / long, 0, 1)
            v = v - droop * long * t * t
            half = wide / 2 * np.sin(math.pi * t ** 0.72) ** 0.75 * np.where((t * 3.2 + 0.25 * (v > 0)) % 1 > 0.72, 0.62, 1.0)
            hit += (u >= 0) & (u <= long) & (np.abs(v) <= half)
    dx, dy = XX - x, YY - y
    u = dx * math.cos(a) + dy * math.sin(a)
    t = np.clip(u / long, 0, 1)
    v = (-dx * math.sin(a) + dy * math.cos(a)) * side - droop * long * t * t
    s = tone + np.where(np.abs(v) < 0.5, 1.5, np.where(v < 0, 0.6, -0.9)) + glow * t
    T.put(hit >= 5, ramp, whole(np.clip(s, 0.3, 9.4), 2))


# tomatoes: l the lit side, r red, d shade, w the shine, g the green star on top
FRUIT = {5: ['..gg.',
             'rggrl',
             'rwrrl',
             'drrrl',
             '.drr.'],
         4: ['.gg.',
             'rwrl',
             'drrl',
             '.dr.'],
         3: ['.g.',
             'wrl',
             'drr']}
RIPE = {'red': dict(l=('ny_tomato', 7.2), r=('ny_tomato', 5.0), d=('ny_tomato', 2.6), w=('ny_tomato', 9.2), g=('ny_leaf', 2.0)),
        'orange': dict(l=('ny_marigold', 5.6), r=('ny_marigold', 3.4), d=('ny_marigold', 1.0), w=('ny_marigold', 8.6), g=('ny_leaf', 2.0)),
        'green': dict(l=('ny_leaf', 8.4), r=('ny_leaf', 6.8), d=('ny_leaf', 4.0), w=('ny_leaf', 9.6), g=('ny_leaf', 1.6))}


def pot(T, x0, x1, top, foot, ramp='ny_brownstone', step=6.0, rim=3):
    """A plain flower pot: a rim a pixel wider than the body, its shadow, sides closing toward the foot, light from the right."""
    mid, half = (x0 + x1) / 2, (x1 - x0) / 2
    for y in range(top, foot + 1):
        w = half if y < top + rim else half - 1 - 0.22 * (y - top - rim)
        u = (XX - mid) / max(1, w)
        s = step + np.where(u > 0.55, 2.2, np.where(u > -0.3, 0.2, np.where(u > -0.7, -1.4, -2.4))) - 1.8 * (y == top + rim)
        T.put((YY == y) & (np.abs(XX - mid) <= w + 0.01), ramp, np.clip(s, 0.4, 9.4))


def plant(T, P, sway):
    """A staked tomato plant: the far leaves, stake and stem, the near leaves, then the fruit. sway: 0 .. 1, the lean of the breeze at its top."""
    pot(T, *P['pot'])
    top, foot = P['stem'][-1][1], P['stem'][0][1]

    def lean(y):
        return sway * 1.6 * (foot - y) / (foot - top)
    for i, (x, y, a, long, wide, tone, glow) in enumerate(P['leaves']):
        if i == P['near']:
            for (sx, sy) in trace(P['stake'], False):
                T.dot(sx, sy, 'ny_wood', 7.4)
            for (sx, sy) in trace([(qx + lean(qy), qy) for qx, qy in P['stem']]):
                T.dot(sx, sy, 'ny_leaf', 3.4)
        leaf(T, x + round(lean(y)), y, a - sway * 9 * math.cos(math.radians(a)), long, wide, tone, glow=glow)
    for x, y, size, ripe in P['fruit']:
        T.sprite(FRUIT[size], x + round(lean(y) * 0.8), y, RIPE[ripe])


def basil(T, x, foot, mound, sway):
    """A tub of basil: a low mound of round shiny leaves, a few cupped pairs on top."""
    for i, (a, b, r, tone) in enumerate(mound):
        cx, cy = x + a + round(sway * (b < -4)), foot + b
        d = np.hypot((XX - cx) / r, (YY - cy) / (r * 0.78))
        T.put(d <= 1, 'ny_fern', whole(tone + np.where(YY - cy < -0.2, 1.5, np.where(XX > cx + 0.4, 0.2, -1.2)), 2))


# the watering can: t tin, T its lit side, d shade, k the dark of its mouth and handle
CAN = ['...kkk......',
       '..k...k.....',
       '.kdttTkk..TT',
       '.kdtttTk.tT.',
       '..dtttT.tT..',
       '..dtttTtT...',
       '..dtttTT....',
       '..dtttT.....']
CAN_INKS = dict(t=('ny_copper', 5.4), T=('ny_copper', 8.2), d=('ny_copper', 2.6), k=('ny_copper', 3.6))

# the wash, hung by its top row: a b c the cloth in shade, plain and with the sun through it
WASH = {'sheet': ['bbbbbbbb', 'abbbcbbb', 'abbbcbbc', 'abbbcbbc', 'abbbbcbc', 'abbbbcbc', 'aabbbbbc'],
        'tee': ['.bbb.bbb.', 'abbbbbbbc', 'aabbbbbcc', '..abbbc..', '..abbbc..', '..abbbc..', '..abbbc..'],
        'towel': ['bbbb', 'abbc', 'abbc', 'abbc', 'abbc', 'aabc'],
        'trousers': ['abbbc', 'abbbc', 'abbbc', 'ab.bc', 'ab.bc', 'ab.bc', 'ab.bc', 'ab.bc'],
        'shorts': ['abbbbc', 'abbbbc', 'ab.bbc', 'ab..bc'],
        'cloth': ['bbbbb', 'abbbc', 'abbbc', 'aabbc']}
DYE = {'cream': ('ny_sail', 4.6, 6.6, 8.6), 'coral': ('ny_tomato', 3.8, 5.8, 7.6), 'blue': ('ny_steel', 3.0, 4.4, 6.2), 'teal': ('ny_copper', 3.2, 4.8, 6.6),
       'gold': ('ny_marigold', 3.6, 5.8, 7.6), 'violet': ('ny_petunia', 2.6, 4.0, 5.8), 'pink': ('ny_geranium', 5.0, 6.8, 8.2)}


def washing(T, line, pieces, wind):
    """A sagging line and what hangs on it; wind(x): how far, in pixels, the hem at column x swings."""
    px = dict(reversed(trace(line)))
    for x, y in trace(line):
        T.dot(x, y, 'ny_iron', 4.0)
    for what, x, dye in pieces:
        ramp, *tone = DYE[dye]
        rows = WASH[what]
        w = wind(x)
        mid = px.get(x + len(rows[0]) // 2, line[0][1])
        for j, row in enumerate(rows):
            dx = round(w * (j / (len(rows) - 1)) ** 1.3)
            for i, ch in enumerate(row):
                if ch in 'abc':
                    T.dot(x + i + dx, mid + 1 + j, ramp, tone['abc'.index(ch)])


# pigeons, 4 px across: wings up, banking with one long wing, wings down
PIGEON = [['k..k', '.kk.'], ['..kk', 'kkk.'], ['.kk.', 'k..k'], ['..kk', 'kkk.']]


def flock(T, P, p):
    """The pigeons wheel once round a loop as one shape; all turn pale together on one side of the ring and dark on the other, in slow steps."""
    cx, cy, rx, ry, places = P
    t = 2 * math.pi * p / BEATS
    turn = math.sin(t - 0.6)
    ramp, tone = ('ny_white', 9.2) if turn > 0.6 else ('ny_white', 6.6) if turn > 0.3 else ('ny_white', 3.6) if turn > 0.0 else ('ny_iron', 5.0) if turn > -0.3 else ('ny_iron', 3.0)
    x, y = int(math.floor(cx + rx * math.cos(t) + 0.5)), int(math.floor(cy + ry * math.sin(t) + 0.5))
    for i, (a, b) in enumerate(places):
        T.sprite(PIGEON[((p // 3 if p < 30 else 0) + (i % 3 == 1)) % 4], x + a - 2, y + b, dict(k=(ramp, tone)), flip=math.sin(t) > 0)


# ---- the houses

def bricks(T, x0, x1, top, foot, tone, seed=0, ramp='ny_brick'):
    """A plain brick wall, a tone to each 4 x 2 px brick, courses out of step, no joints; tone: an array of steps."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    row = np.floor((YY - top) / 2)
    b = np.floor((XX + 2 * (row % 2)) / 4)
    T.put(on, ramp, whole(np.clip(tone + 1.3 * (_hash(b, row, seed) - 0.5), 0.4, 9), 2))


def window(T, W, p):
    """The open window of the garden's owner: a pale frame, a lamplit room, and a curtain the breeze lifts over the sill."""
    x0, x1, top, foot = W['box']
    T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= top - 2) & (YY <= foot), 'ny_stone', np.where(YY < top, 6.6, np.where(XX > x1, 7.6, 4.4)))
    r = np.hypot((XX - W['lamp'][0]) / 1.0, (YY - W['lamp'][1]) / 1.2)
    T.put((XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot), 'ny_lamp', whole(np.clip(7.9 - 0.34 * r, 4.4, 7.0), 2))
    for j, row in enumerate(('..k..', '.ccc.', 'ccccc')):             # the lamp, hung from above
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(W['lamp'][0] - 2 + i, W['lamp'][1] - 2 + j, 'ny_lamp' if ch == 'c' else 'ny_wood', 9.8 if ch == 'c' else 3)
    T.put((XX >= x0) & (XX <= x1) & (YY == top), 'ny_lamp', 3.6)
    T.put((XX >= x0 - 2) & (XX <= x1 + 2) & (YY == foot + 1), 'ny_stone', 8.0)
    T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY == foot + 2), 'ny_brick', 1.0)
    up = gust(p, *W['when'])
    tall = foot - top
    for y in range(top, foot + 1):                         # the curtain hangs from the window's right end and swells out
        t = (y - top) / tall
        left = x1 - W['cloth'] + 0.6 * math.sin(3.4 * t) + 1.2 * up * t
        right = x1 + round(W['blow'] * up * math.sin(min(1, t * 1.02) * math.pi * 0.62) ** 1.6)
        for x in range(int(round(left)), right + 1):
            u = (x - left) / max(1, right - left)
            fold = 8.4 if u > 0.72 else 5.6 if 0.42 < u < 0.62 else 7.2
            T.dot(x, y - (1 if up > 0.6 and t > 0.9 else 0), 'ny_sail', fold - 0.8 * (t > 0.85))


def trailer(T, x, foot, sway):
    """A small clay pot on the sill, its ivy hanging down the bricks in three strands of unlike length."""
    pot(T, x, x + 4, foot - 3, foot, 'ny_brownstone', 7.0, 1)
    for i, row in enumerate(('..l..', '.lmll.', 'lmlmll')):
        for j, ch in enumerate(row):
            if ch != '.':
                T.dot(x - 1 + j, foot - 6 + i, 'ny_leaf', 7.4 if ch == 'l' else 4.4)
    for a, long, seed in ((0, 11, 1), (4, 7, 4)):
        for k in range(long):
            at = x + a + (k + seed) // 3 % 2 + round(sway * k / 9)
            T.dot(at, foot - 2 + k, 'ny_leaf', (6.8, 4.4, 3.0)[(k + seed) % 3])
            if (k + seed) % 3 == 0:
                T.dot(at + 1, foot - 2 + k, 'ny_leaf', 8.0)


def drop(T, x, y0, y1, p, start=22):
    """One drop from the can's spout: it swells, falls, and leaves a short wet gleam on the slat."""
    q = p - start
    if 0 <= q < 3:
        T.dot(x, y0, 'ny_foam', 8.4)
    elif 3 <= q < 5:
        T.dot(x, y0 + 2 * (q - 2), 'ny_foam', 8.4)
    elif 5 <= q < 9:
        for i in range(-1, 3):
            T.dot(x + i, y1, 'ny_foam', 8.0 - 0.8 * (q - 5))


def stairs(T, S):
    """One steep flight: two parallel strings and level treads between them, lit on their right ends; nothing crosses a string."""
    (x0, y0), (x1, y1), wide, every = S
    far, near = trace([(x0, y0), (x1, y1)], False), trace([(x0 + wide, y0), (x1 + wide, y1)], False)
    left = {y: x for x, y in far}
    right = {y: x for x, y in near}
    for y in range(min(y0, y1), max(y0, y1) + 1):
        if y in left and y in right:
            if (y - y1) % every == 1:
                for x in range(left[y] + 1, right[y]):
                    T.dot(x, y, 'ny_iron', 6.6)
    for x, y in far:
        T.dot(x, y, 'ny_iron', 1.4)
    for x, y in near:
        T.dot(x, y, 'ny_iron', 2.0)
        T.dot(x + 1, y, 'ny_iron', 7.6)


def railing(T, R):
    """The landing's rail behind the pots: a top rail, clean uprights that stop under it, a foot rail; no bar runs past another."""
    x0, x1, top, foot, every = R
    for x in range(x0, x1 + 1):
        T.dot(x, top, 'ny_iron', 3.2)
        T.dot(x, top - 1, 'ny_iron', 8.0)
        T.dot(x, foot, 'ny_iron', 1.6)
        if (x - x0) % every == every - 1:
            for y in range(top + 1, foot):
                T.dot(x, y, 'ny_iron', 2.2)


def landing(T, top):
    """The slatted floor: level iron slats with the light from below between them, gold where the sun falls."""
    for i, y in enumerate(range(top, N)):
        s = (7.0, 3.6, 1.2)[i % 3]
        T.put(YY == y, 'ny_iron', whole(np.clip(s + (1.6 * np.exp(-((XX - 50) / 14) ** 2) if i % 3 == 0 else 0), 0, 9.4), 2))


def gust(p, start, long):
    """The breeze at one place: up, a little back, up, and still again, 0 .. 1."""
    t = (p - start) / long
    return float(ease(min(t / 0.3, 1)) * ease(min((1 - t) / 0.45, 1)) * (0.82 + 0.18 * math.cos(4 * math.pi * t))) if 0 < t < 1 else 0.0


PLAN = {
    True: dict(
        sky=[(0, 2.0), (8, 3.25), (18, 5.0), (28, 7.0), (38, 8.75)], glow=(46, 42, 20, 1.0, 0.7), horizon=56,
        blocks=[(33, 5, 25, 1.2), (50, 4, 22, 1.2), (18, 40, 16, 0), (21, 6, 22, .4), (24, 2, 25, .4), (36, 4, 20, 0), (44, 4, 19, .4), (52, 5, 17, 0), (54, 2, 20, 0)],
        wall=(0, 17, 0, 56), other=(57, 63, 5, 56), pane=(60, 63, 22, 31),
        window=dict(box=(1, 8, 25, 40), lamp=(4, 29), cloth=3, blow=3, when=(2, 12)), trailer=(0, 40),
        stairs=((0, -2), (20, 56), 5, 4), rail=(26, 63, 44, 56, 4), floor=57,
        lines=[([(18, 8), (40, 14), (57, 12)], [('cloth', 34, 'gold'), ('shorts', 41, 'teal'), ('towel', 50, 'pink')]),
               ([(18, 1), (36, 4), (57, 0)], [('tee', 20, 'coral'), ('sheet', 31, 'cream'), ('trousers', 45, 'blue')])],
        flock=(46.4, 26.8, 3.0, 2.4, [(0, 0), (5, -2), (-5, 1), (2, 4), (-4, 4), (6, 2), (-1, -4)]),
        plants=[dict(pot=(37, 46, 48, 56, 'ny_steel', 3.6), stem=[(42, 47), (42, 40), (43, 35)], stake=[(45, 32), (44, 47)], near=4,
                     leaves=[(42, 45, 200, 8, 5, 2.6, 0), (43, 43, -10, 9, 5, 2.8, 1), (43, 39, 190, 8, 5, 3.0, 0),
                             (43, 36, 215, 7, 4, 4.0, 1), (43, 36, -55, 6, 4, 6.6, 2), (43, 40, 5, 9, 6, 5.4, 2.4), (42, 42, 165, 8, 5, 4.6, 0), (43, 37, 175, 7, 5, 5.6, 1)],
                     fruit=[(44, 40, 4, 'red'), (39, 46, 4, 'orange'), (48, 45, 3, 'green'), (44, 45, 3, 'red')]),
                dict(pot=(21, 33, 46, 56), stem=[(27, 45), (27, 34), (28, 17)], stake=[(31, 14), (29, 45)], near=7,
                     leaves=[(27, 42, 195, 10, 6, 2.4, 0), (28, 41, -8, 11, 6, 2.6, 1), (27, 34, 205, 10, 6, 2.8, 0), (28, 32, -20, 11, 6, 3.0, 2), (28, 25, 200, 9, 6, 3.4, 0),
                             (28, 23, -35, 9, 5, 4.4, 2), (28, 19, 225, 8, 5, 4.4, 1),
                             (28, 18, -65, 7, 4, 6.8, 2), (28, 28, 10, 11, 6, 5.6, 2.6), (27, 38, 160, 10, 6, 4.4, 0), (28, 22, 165, 9, 6, 5.4, 1), (27, 30, 170, 9, 6, 4.8, 0.6),
                             (28, 38, 20, 10, 6, 5.2, 2)],
                     fruit=[(29, 29, 4, 'orange'), (22, 34, 5, 'red'), (30, 36, 5, 'red'), (26, 40, 5, 'red'), (20, 41, 4, 'green'), (32, 43, 4, 'red'), (24, 27, 4, 'red')])],
        basil=(55, 49, (49, 61, 49, 56)), can=(5, 56), drop=(17, 51, 57)),
    False: dict(
        sky=[(0, 1.5), (8, 2.25), (16, 3.5), (24, 5.0), (32, 7.0), (40, 8.75)], glow=(46, 44, 20, 1.0, 0.6), horizon=56,
        blocks=[(28, 5, 17, 1.2), (43, 5, 16, 1.2), (13, 45, 11, 0), (29, 5, 13, 0), (31, 2, 15, 0), (46, 4, 14, .4), (51, 6, 12, 0), (54, 2, 15, 0)],
        wall=(0, 13, 0, 56), other=(57, 63, 14, 56), pane=(60, 63, 30, 37),
        window=dict(box=(0, 5, 29, 41), lamp=(2, 33), cloth=2, blow=2, when=(2, 12)), trailer=(0, 41),
        stairs=((-3, -2), (15, 56), 4, 4), rail=(22, 63, 46, 56, 4), floor=57,
        lines=[([(14, 34), (42, 38), (57, 36)], [('cloth', 35, 'blue'), ('sheet', 43, 'cream'), ('towel', 52, 'coral')])],
        flock=(45, 30, 2.6, 1.2, [(-6, 1), (0, 0), (6, 0), (-3, 4), (3, 3), (8, 3)]),
        plants=[dict(pot=(34, 43, 49, 56, 'ny_steel', 3.6), stem=[(39, 49), (39, 47), (40, 44)], stake=[(42, 42), (41, 48)], near=3,
                     leaves=[(39, 49, 195, 7, 5, 2.6, 0), (40, 49, -8, 8, 5, 2.8, 1), (40, 45, 205, 7, 4, 4.0, 1), (40, 45, -50, 5, 4, 6.6, 2), (40, 46, 8, 8, 5, 5.4, 2.4),
                             (39, 47, 168, 7, 5, 4.8, 0.6)],
                     fruit=[(42, 50, 4, 'red'), (35, 50, 4, 'orange')]),
                dict(pot=(17, 28, 47, 56), stem=[(23, 46), (23, 38), (24, 31)], stake=[(27, 28), (25, 46)], near=5,
                     leaves=[(23, 43, 195, 9, 6, 2.4, 0), (24, 42, -8, 10, 6, 2.6, 1), (23, 37, 205, 9, 6, 2.8, 0), (24, 36, -25, 9, 6, 3.4, 2), (24, 33, 215, 8, 5, 4.4, 1),
                             (24, 33, -50, 6, 4, 6.8, 2), (24, 38, 12, 10, 6, 5.6, 2.6), (23, 40, 162, 9, 6, 4.4, 0), (24, 35, 170, 8, 5, 5.4, 1)],
                     fruit=[(25, 38, 4, 'orange'), (18, 40, 5, 'red'), (26, 44, 5, 'red'), (21, 46, 4, 'red'), (16, 46, 3, 'green')])],
        basil=(53, 50, (47, 59, 50, 56)), can=(2, 56), drop=(14, 51, 57)),
}
MOUND = [(-4, 0, 2.6, 2.4), (4, 0, 2.6, 2.6), (0, -1, 3.2, 2.8), (-3, -3, 2.4, 3.8), (3.4, -3, 2.4, 4.6), (0, -5, 2.4, 5.2), (-1, -1.6, 2.2, 5.0), (4, -0.6, 2.0, 6.2), (-4, -0.8, 1.8, 4.6), (1.6, -2.8, 1.9, 6.4)]


def frame_at(p, art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'], 'ny_sunset')
    skyline(T, P['blocks'], P['horizon'], step=4.2, edge=1.2)
    flock(T, P['flock'], p)
    x0, x1, top, foot = P['other']
    bricks(T, x0, x1, top, foot, 3.0 + 3.4 * (XX <= x0 + 1), 3, 'ny_brownstone')
    T.put((XX >= x0 - 1) & (YY >= top - 1) & (YY <= top), 'ny_stone', 6.4 - 2 * (YY == top))
    a, b, c, d = P['pane']
    T.put((XX >= a) & (XX <= b) & (YY >= c) & (YY <= d), 'ny_iron', np.where(YY - c < XX - a + 2, 4.4, 2.4))
    T.put((XX >= a - 1) & (XX <= b) & (YY == d + 1), 'ny_stone', 5.6)
    for line, pieces in P['lines']:
        washing(T, line, pieces, lambda x: 2.4 * gust(p, 11 + x / 14, 13))
    x0, x1, top, foot = P['wall']
    bricks(T, x0, x1, top, foot, 2.6 + 2.4 * ((XX - x0) / (x1 - x0)) ** 1.5 + 2.0 * (XX >= x1 - 1), 1)
    window(T, P['window'], p)
    trailer(T, *P['trailer'], gust(p, 4, 12))
    landing(T, P['floor'])
    railing(T, P['rail'])
    stairs(T, P['stairs'])
    for i, Q in enumerate(P['plants']):
        plant(T, Q, gust(p, 6 + Q['stem'][0][0] / 10, 12))
    x, foot, tub = P['basil']
    pot(T, *tub)
    basil(T, x, foot, MOUND, gust(p, 11, 12))
    T.sprite(CAN, *P['can'], CAN_INKS)
    uncross(T)
    drop(T, *P['drop'], p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'garden')


if __name__ == '__main__':
    skies = {'golden hour': [(y, pk.shade('ny_sunset', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
