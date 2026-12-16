"""chuckwagon-supper: a trail supper cooking at a canvas wagon below the mountains at dusk, part of the Wyoming series on a 64x64 LED panel.

The picture. A chuckwagon stands a little turned, its back toward the fire. Its white canvas glows from a lantern inside; at its back the tall pantry box is open, with shelves of tins and a pan, and its door is let down as a table
with a second lantern on it. In front, a black kettle hangs from an iron tripod over a camp fire, steam rising in thin lilac veils lit orange from below. The cook, in a down vest and a plain cap, stands
beside it and a friend in a fleece sits on a log. Two horses are tied at the wagon's front, dark against an ember band of sky. Behind are a dark pine belt, a calm blue-violet range and the first stars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cook lifts the kettle's lid and steam rolls up and glows; the cook stirs, takes a friend's bowl, fills it and hands it back; the friend lifts it and eats.
Meanwhile a horse tosses its head and swings its tail, and the canvas glow breathes very slightly. The friend holds the same bowl at the start and at the end, so nothing has to be put back.

The face. The same camp, lower: the sky behind the text is plain. Nothing at x 10-54 above row 28 changes. The text is the series' dusk pair, light on dark.

Helpers new here: Wagon (laid by hand from a few corners for each version), wheel (an odd number of spokes), steam_veils, horse."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chuckwagon-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Chuckwagon Supper", "category": "nature",
        "description": "A kettle steams over the fire beside a glowing canvas chuckwagon at dusk in Wyoming, while the cook fills a friend's bowl and two horses wait below the mountains. "
                       "#wyoming #campfire #pixelart"}
# the series' dusk and night pair, light on dark: a clock in canvas cream and a date in campfire amber
TEXT_DARK = ('#FFF6E0', '#FFC68C')
SAFE_NIGHT = 5.3                      # the highest step of wy_night that is safe behind TEXT_DARK

# Ramps of 11 steps, shadow (0) to full light (10). Those not named wy_chuck_* are the series' own, from teton_meadow.py.
pk.register_ramps({
    # dusk and night sky: ink blue (0-2), night blue (3-4), blue (5-6), violet (7-8), ember rose (9-10)
    'wy_night': pk.make_ramp(['#08123A', '#12245E', '#244086', '#4C5CAC', '#9478BC', '#F29C94']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # flames, coals, lamps, lit panes: plum (0-1), red (2-3), orange (4-5), amber (6-7), yellow (8), cream (9-10)
    'wy_fire': pk.make_ramp(['#4A1650', '#A02A50', '#EC5A30', '#FF9E30', '#FFD468', '#FFF8D2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # the range at dusk: ink violet (0-2), blue violet (3-5), mauve (6-7), last rose (8-10)
    'wy_chuck_range': pk.make_ramp(['#161A4C', '#262E6C', '#3C4488', '#5E5CA4', '#8C72B0', '#C890B4']),
    # canvas lit from inside: violet shade (0-2), mauve (3-4), rose cream (5-6), warm cream (7-8), lantern white (9-10)
    'wy_chuck_canvas': pk.make_ramp(['#3A3470', '#75639E', '#BC94B4', '#F2C4A6', '#FFE6B8', '#FFFAE2']),
    # ground and sagebrush flats round a fire: night blue-green (0-2), violet (3-4), copper (5-6), amber (7-8), cream (9-10)
    'wy_chuck_ground': pk.make_ramp(['#10204A', '#24406A', '#54487A', '#A85E5A', '#EE9C4E', '#FFE2A0']),
    # silver sagebrush from dusk to firelight: blue (0-2), silver blue-green (3-5), rose silver (6), apricot (7-8), cream (9-10)
    'wy_chuck_sage': pk.make_ramp(['#1A3058', '#3C6280', '#7298A4', '#BCA49C', '#F4C088', '#FFE8B8']),
    # wagon boards, spokes and table: plum (0-1), red brown (2-4), honey (5-7), lamplit gold (8-10)
    'wy_chuck_wood': pk.make_ramp(['#24183E', '#58304A', '#9A5440', '#D88C4A', '#FFC670', '#FFEEB4']),
    # steam at dusk: lilac shade (0-3), lilac (4-5), rose (6-7), lit from the fire (8-10)
    'wy_chuck_steam': pk.make_ramp(['#38407E', '#6062A0', '#9488BE', '#C8A8C4', '#F4B49A', '#FFD6A0']),
    # enamel bowls and cups in firelight: violet shade (0-2), grey rose (4-5), cream (7-10)
    'wy_chuck_enamel': pk.make_ramp(['#3A3C78', '#7E7CB0', '#C8B4C8', '#F6DCC6', '#FFF6E2']),
})
FINE = ('wy_night',)                  # laid in quarter steps; the others in half steps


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


def firelight(x, y, reach=16.0, steps=5.0, flat=0.45):
    """The steps a fire at (x, y) adds at each pixel, for Tones.lay(lift=..., only=('wy_firelit', ...)): a soft pool, flatter than wide on the ground (flat), in half steps."""
    return whole(steps * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (flat * reach)) ** 2), 2)


# ---- sky, range and ground

def sky(T, stops, glow):
    """The sky: stops of (row, step of wy_night), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies), the ember band's brightest place."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up, flat = glow
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, 'wy_night', whole(np.clip(s, 0, 9.5), 4))


def far_range(T, crest, faces, step):
    """One calm rank of mountains: crest, its skyline as (column, row) corners; faces: (corners, step) of broad slopes turned toward the afterglow or away from it."""
    top = np.round(np.interp(XX, *zip(*crest)))
    on = YY >= top
    jog = np.round(1.4 * (_hash(np.floor(YY / 3), 0 * YY, 4) - 0.5))
    haze = np.round(2.6 * np.clip((XX - 30) / 18, 0, 1), 1)
    T.put(on, 'wy_chuck_range', whole(step + haze, 2))
    for pts, s in faces:
        T.put(on & poly(pts, jog), 'wy_chuck_range', whole(s + haze, 2))


def belt(T, line, foot, seed=3):
    """A closed belt of pines with an uneven soft top: line, (column, row) points of its top."""
    top = np.round(np.interp(XX, *zip(*line)) - 2.6 * (vn(XX, 0 * XX, 2.6, seed) - 0.5))
    clump = vn(XX, YY * 1.3, 2.2, seed + 4)
    T.put((YY >= top) & (YY <= foot), 'wy_pine', whole(1.2 + 1.5 * (clump - 0.45) + 0.8 * (YY == top) * (clump > 0.4), 1))


def flats(T, line, seed=6):
    """The camp's ground from its far edge (line) to the panel's foot: trodden earth with low tufts in broad soft patches."""
    top = np.round(np.interp(XX, *zip(*line)))
    d = np.clip((YY - top) / (N - top), 0, 1)
    patch = vn(XX * 0.6, YY * 1.5, 3.4, seed) - 0.5
    T.put(YY >= top, 'wy_chuck_ground', whole(2.1 - 0.9 * d + 1.5 * patch, 2))


# sagebrush by hand: letters j to s are steps of wy_chuck_sage
SAGE = {'near': ['...on..n..', '.noonmom..', 'omnonmnnm.', 'nnlmnmlmml', '.llkmlkkl.', '...kk.k...'], 'mid': ['..n.m..', '.nonmm.', 'nmlnmll', '.lkklk.'], 'far': ['.nm.', 'nmll', '.kk.'], 'tuft': ['n.m', 'mln', '.k.']}


def legend(ramp, light=0.0, **more):
    return inks(ramp, light, **more)


# ---- the wagon

def wheel(T, x, y, r, spokes, turn, light=0.0):
    """A wooden wheel seen a little from one side: a 1 px rim, an odd number of spokes (so that none makes an upright cross), a 2 px hub, the dusk showing between the spokes."""
    d = np.hypot((XX - x) / 0.94, YY - y)
    T.put(d < r - 0.6, 'wy_chuck_ground', 1.3)
    ax, ay = (XX - x) / 0.94, YY - y
    for i in range(spokes):
        a = turn + 2 * math.pi * i / spokes
        along, off = ax * math.cos(a) + ay * math.sin(a), np.abs(ay * math.cos(a) - ax * math.sin(a))
        on = (along > 0) & (d < r - 0.4)
        T.put(on & (off < 0.5), 'wy_chuck_wood', 5.6 + light - 0.8 * (math.cos(a) > 0.3))
    rim = np.abs(d - r) < 0.55
    T.put(rim, 'wy_chuck_wood', whole(5.2 + light - 1.8 * (XX > x + 1) + 0.8 * (YY < y - 2), 1))
    for q, s in ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(x - 1 + q, y - 1 + s, 'wy_chuck_wood', 6.6 + light - 1.4 * q)


# the open pantry at the wagon's back: f lit frame, g shelf, i its dark inside, j warm inside near the lantern; tins r red, b blue, c cream, y gold, t steel, u steel in shade, e teal
PANTRY = {True: ['ffffffffff',
                 'fjrrjccibf',
                 'fjrrjccibf',
                 'gggggggggf',
                 'fyyieeeitf',
                 'fyyieeeitf',
                 'gggggggggf',
                 'fiitttuiif',
                 'fcittuuirf'],
          False: ['fffffffff',
                  'fjrrjccbf',
                  'fjrrjccbf',
                  'ggggggggf',
                  'fyyieeitf',
                  'fyyieeitf',
                  'ggggggggf',
                  'fittuiicf']}
PANTRY_INKS = dict(f=('wy_chuck_wood', 5.6), g=('wy_chuck_wood', 7.6), i=('wy_chuck_wood', 0.8), j=('wy_chuck_wood', 2.0), r=('wy_warm', 4.4), b=('wy_cool', 6.0), c=('wy_chuck_canvas', 8.0), y=('wy_fire', 7.0),
                   t=('wy_steel', 7.4), u=('wy_steel', 4.6), e=('wy_chuck_sage', 4.2))
LANTERN = ['.t.', 'tct', 'hch', 'hwh', '.t.']
LANTERN_INKS = dict(t=('wy_steel', 1.6), c=('wy_fire', 9.6), h=('wy_fire', 7.4), w=('wy_fire', 8.6))


def wagon(T, P, art, glow=0.0):
    """The chuckwagon. P: back (left column, right column, top row of its arch, the pantry's first row, the floor's row), front (column, top row, foot row of the canvas), hoops (columns), wheels (two of column, row, radius, spokes, turn)."""
    x0, x1, top, shelf, floor = P['back']
    xf, tf, ff = P['front']
    mid = (x0 + x1) / 2
    # under the wagon it is dark
    T.put(poly([(x0 + 1, floor), (xf - 1, ff + 3), (xf - 1, ff + 9), (x0 + 1, floor + 7)]), 'wy_chuck_ground', 0.6)
    wx, wy, wr = P['wheels'][0][:3]
    far = np.abs(np.hypot((XX - x0 - 2) / 0.55, YY - wy + 0.5) - wr + 1) < 0.8
    T.put(far & (YY > floor), 'wy_chuck_wood', 1.2)
    # the side of the canvas: its top line sags between the hoops, its foot is tied down in shallow scallops
    u = np.clip((XX - mid) / (xf - mid), 0, 1)
    hoops = [x1] + P['hoops'] + [xf]
    near = np.min([np.abs(XX - h) for h in hoops], axis=0)
    bay = np.min([np.where(XX >= a, np.where(XX <= b, 1 - np.abs(2 * (XX - a) / (b - a) - 1), 1), 1) for a, b in [(hoops[i], hoops[i + 1]) for i in range(len(hoops) - 1)]], axis=0)
    crest = np.round(top + (tf - top) * u + 0.9 * bay * (XX > x1))
    side = shelf + 2 + (ff - shelf - 2) * u
    hem = np.round(side + 0.4 * bay)
    on = (XX >= mid) & (XX <= xf) & (YY >= crest) & (YY <= hem) & ~((XX == xf) & (YY < crest + 2))
    v = np.clip((YY - crest) / np.maximum(1, hem - crest), 0, 1)
    lamp = np.exp(-((XX - P['lamp'][0]) / P['lamp'][2]) ** 2 - ((YY - P['lamp'][1]) / (0.75 * P['lamp'][2])) ** 2)
    tone = 4.3 + (4.3 + glow) * lamp - 1.1 * (v < 0.16) - 0.8 * (v > 0.86)
    hoop = np.zeros((N, N), bool)
    for h in hoops[1:-1]:
        hoop |= np.round(h + 1.6 * np.sin(v * math.pi) - 0.6) == XX
    tone = tone - 0.9 * (XX >= xf)
    T.put(on, 'wy_chuck_canvas', whole(tone - 1.5 * hoop + 0.5 * (near > 2), 2))
    # the box under it, two boards and a dark joint
    w = np.round(side) + 1
    depth = YY - w
    box = (XX > x1) & (XX <= xf - 1) & (depth >= 0) & (depth <= P['box'])
    T.put(box, 'wy_chuck_wood', whole(np.where(depth == 2, 1.6, np.where(depth == 0, 5.0, 3.6)) - 1.0 * u, 1))
    # the back: the arch of canvas, its rim in the lantern's light, the inside warm
    row = np.clip(YY - top, 0, 4).astype(int)
    far_in = np.minimum(XX - x0, x1 - XX)
    open_ = (YY >= top) & (YY < shelf)
    T.put(open_ & (far_in >= np.array([3, 1, 1, 0, 0])[row]), 'wy_chuck_canvas', 7.6)
    inner = open_ & (far_in >= np.array([9, 3, 2, 1, 1])[row])
    glim = np.exp(-((XX - mid) / 4.5) ** 2 - ((YY - top - 5) / 4.5) ** 2)
    T.put(inner, 'wy_chuck_wood', whole(2.0 + 3.6 * glim, 1))
    T.sprite(PANTRY[art], x0, floor, PANTRY_INKS)
    lx = int(mid)
    T.sprite(['t.', 'cc', 'wc', 'tt'], lx, top + 6, LANTERN_INKS)
    # the pantry's door let down as a table
    reach, drop = P['table']
    for k in range(drop + 1):
        a0, a1 = (int(round(e - reach * k / drop)) for e in (x0, x1))
        for q in range(a0, a1 + 1):
            T.dot(q, floor + 1 + k, 'wy_chuck_wood', 3.6 if k == drop else 8.0 - 0.8 * (q > a1 - 3))
    leg = int(x0 - reach + 1)
    for r in range(floor + drop + 2, floor + drop + 6):
        T.dot(leg + (r - floor - drop) // 3, r, 'wy_chuck_wood', 3.2)
    for q in P['wheels']:
        wheel(T, *q)


# ---- horses

# a small saddle horse facing left, 12 px, at rest: m coat, l its lit back, d shade, k mane, tail and hooves, z muzzle, h halter. The first rows change with the head, the last with the legs
HORSE_HEAD = {'up': ['..m.........', '.mmk........', 'mhmmk.......', 'zzhmmk......', '...mmmlllll.'],
              'low': ['............', '..m.........', '.mmkk.......', 'mhmmmkk.....', 'zzhmmmlllll.'],
              'toss': ['..m.........', 'mmmkk.......', 'zmhmkk......', '..mhmkk.....', '...mmmlllll.']}
HORSE_BODY = {'hang': ['...mmmmmmmmk', '...mmmmmmmmk', '....mdddmmmk', '....m.d.dm.k'], 'swing': ['...mmmmmmmmk', '...mmmmmmmmkk', '....mdddmmm.k', '....m.d.dm..k']}
HORSE_LEGS = {'stand': ['....m.d.d.m.', '....m.d.d.m.', '....k.k.k.k.'], 'rest': ['....m.d.dm..', '....m.d.d.m.', '....k.k.kk..']}


def horse(T, x, foot, inks_, head='up', swing=False, rest=False):
    T.sprite(HORSE_HEAD[head] + HORSE_BODY['swing' if swing else 'hang'] + HORSE_LEGS['rest' if rest else 'stand'], x, foot, inks_)


BAY = dict(m=('wy_coat', 2.6), l=('wy_coat', 4.4), d=('wy_coat', 1.4), k=('wy_coat', 0.2), z=('wy_coat', 1.2), h=('wy_cool', 4.4))
BUCKSKIN = dict(m=('wy_coat', 5.6), l=('wy_coat', 7.2), d=('wy_coat', 3.8), k=('wy_coat', 0.8), z=('wy_coat', 2.6), h=('wy_coat', 4.6))

# ---- fire, kettle and steam

FLAMES = [['....o....', '..o.a.r..', '.ra.ya.o.', '.oyaycao.', 'raycccyar', 'oyccccyao'],
          ['...o.....', '..oa..o..', '.ray.oar.', '.oyyayao.', 'oaycccyar', 'oycccyyao'],
          ['.....o...', '..r.ao...', '.oa.ya.r.', '.oyayyao.', 'rayccyyao', 'oyyccccar'],
          ['...o.....', '..oa..o..', '.ray.oar.', '.oyyayao.', 'oaycccyar', 'oycccyyao']]
FIRE_INKS = dict(r=('wy_fire', 2.8), o=('wy_fire', 4.4), a=('wy_fire', 6.2), y=('wy_fire', 7.8), c=('wy_fire', 9.2))
# the kettle: b black iron, e its blue upper edge, w warm side, h the ember glow on its foot, n the bail
KETTLE = ['eeeeeeeee', '.bbbbbbb.', 'ebbbbbbbw', 'bbbbbbbbw', '.bbbhhhw.']
KETTLE_INKS = dict(b=('wy_steel', 0.4), e=('wy_steel', 4.4), w=('wy_fire', 3.4), h=('wy_fire', 4.6), n=('wy_steel', 3.4), k=('wy_steel', 5.4), s=('wy_coat', 5.6))


def tripod(T, x, top, foot):
    """An iron tripod: two legs set wide and a third, shorter and off the middle, going back behind the kettle."""
    for q, r in pk.line(x, top + 6, x + 3, foot - 5):
        T.dot(q, r, 'wy_steel', 2.4)
    for a, b, tone in ((x - 7, foot, 0.6), (x + 5, foot - 4, 0.6)):
        for q, r in pk.line(x, top, a, b):
            T.dot(q, r, 'wy_steel', tone)
    T.dot(x, top - 1, 'wy_steel', 0.8)
    T.dot(x - 1, top - 1, 'wy_steel', 0.8)


def hearth(T, x, foot, p, lid=0):
    """The fire and, hung over it, the kettle; lid: 0 on, 1 ajar, 2 lifted clear (the cook holds it)."""
    for q, s in zip(range(-5, 6), 'kl.lkk.lkl.'):
        if s != '.':
            T.dot(x + q, foot + 1, 'wy_chuck_wood', 1.4 + (s == 'l') * 1.6)
    T.sprite(FLAMES[p // 2 % 4], x - 4, foot, FIRE_INKS)
    k = foot - 4
    for r in range(k - 8, k - 6):
        T.dot(x, r, 'wy_steel', 2.6)
    for q, r in ((-1, -6), (1, -6), (-2, -5), (2, -5), (-3, -5), (3, -5)):
        T.dot(x + q, k + r, 'wy_steel', 3.6)
    T.sprite(KETTLE, x - 4, k, KETTLE_INKS)
    if lid == 0:
        T.sprite(['...kkk...', '.eeeeeee.'], x - 4, k - 4, dict(KETTLE_INKS, e=('wy_steel', 2.6)))
    # front tongues licking up before the kettle's foot
    for q, r, c in ((-4, 0, 'a'), (-3, 1, 'y'), (4, 0, 'o'), (3, 1, 'a'), (0 + p // 4 % 2, 1, 'c')):
        T.dot(x + q, k + r, *FIRE_INKS[c])


# veils of steam: pose of birth, strength, first column beside the kettle's middle, how far each one leans
VEILS = [(0, 1.1, 1.0, 0.16), (2, 1.2, -1.5, 0.10), (4, 1.5, 1.5, 0.20), (6, 1.6, -0.5, 0.12), (8, 1.6, 1.5, 0.22), (10, 1.5, -1.5, 0.08), (12, 1.4, 1.0, 0.18), (14, 1.3, -1.0, 0.10),
         (17, 1.2, 1.0, 0.18), (19, 1.1, -1.5, 0.10), (21, 1.1, 1.0, 0.16), (23, 1.1, -0.5, 0.10), (25, 1.1, 1.5, 0.18), (27, 1.1, -1.0, 0.12), (30, 1.1, 0.5, 0.16)]


def steam(T, x, y, p, clear, rise=2.2, life=14, top=0, still=None):
    """Thin veils rising from (x, y), one by one: each climbs `rise` rows a pose along one line that wavers slowly for all of them (on lines of their own they part and close into rings), widens, tears and thins; its tone falls from the fire's orange to lilac with height. Nothing above row `top`; clear: how freely it may stand at
    each pixel, 0 to 1, so that it never hides the lantern or the pantry; still: a mask it never enters."""
    thick = np.zeros((N, N))
    for born, k, dx, lean in VEILS:
        age = (p - born) % BEATS
        if age >= life:
            continue
        u = age / life
        cy = y - rise * age
        cx = x + 0.6 * dx + (0.09 + 0.35 * lean) * (y - YY) + np.clip((y - YY) / 9, 0.3, 1.7) * np.sin(YY / 4.6 + 2 * math.pi * p / BEATS) + 0.5 * math.sin(born * 1.7)
        a, b = 1.2 + 2.0 * u, 3.2 + 2.6 * u
        thick += k * min(1, (age + 1) / 3) * (1 - u) ** 0.7 * np.exp(-((XX - cx) / a) ** 2 - ((YY - cy) / b) ** 2)
    thick = thick * np.clip((YY - top) / 7, 0, 1) * (YY <= y) * clear
    warm = np.clip(1 - (y - YY) / 13.0, 0, 1)
    on = thick > 0.26
    if still is not None:
        on &= ~still
    T.put(on, 'wy_chuck_steam', whole(np.clip(1.2 + 3.4 * np.clip(thick, 0, 0.9) + 4.2 * warm * np.clip(thick + 0.1, 0, 1), 0, 9), 2))


# ---- people

# The two people, at the wagon's own scale: 15 px standing, 13 px with the log when seated, heads a quarter of that. Each is a still body for each way of facing, with the arm and what it holds laid over it by joints. The pixel nearest the fire in each row
# is lit and the last one is in blue shade. c cap, k hair, s face, v vest, a sleeve, t jeans, o shoes; f fleece, h its hood lying on the shoulders, p trousers, L and l the upright log, d the dark gap before it
COOK = {'left': ['.ccc..', 'cccck.', '.sskk.', '.ssk..', '..sv..', '.vvvv.', '.vvvv.', '.vvvv.', '.vvvv.', '.tttt.', '.tttt.', '.tttt.', '.tt.t.', '.t..t.', 'oo.oo.'],
        'right': ['..ccc.', '.kcccc', '.kkss.', '..kss.', '..vs..', '.vvvv.', '.vvvv.', '.vvvv.', '.vvvv.', '.tttt.', '.tttt.', '.tttt.', '.t.tt.', '.t..t.', '.oo.oo']}
COOK_INKS = dict(c=('wy_cool', 3.4), k=('wy_coat', 3.4), s=('wy_skin', 7.2), v=('wy_chuck_sage', 3.6), a=('wy_chuck_enamel', 5.6), t=('wy_cool', 3.2), o=('wy_coat', 1.6), g=('wy_skin', 7.6))
FRIEND = ['....kk...', '...kkkk..', '...sskk..', '...sss...', '....ffhh.', '....ffff.', '....ffff.', '.ppppfff.', '.pppppff.', '.ppdLLLLL', '.ppdlllll', '.ppdlllll', 'ooodlllll']
FRIEND_INKS = dict(k=('wy_chuck_wood', 2.0), s=('wy_skin', 5.0), f=('wy_pine', 4.8), h=('wy_pine', 6.4), p=('wy_steel', 4.6), o=('wy_coat', 0.8), d=('wy_coat', 0.2), L=('wy_chuck_wood', 6.6), l=('wy_chuck_wood', 3.6), g=('wy_skin', 5.6), a=('wy_pine', 6.4))
# each arm as shoulder, elbow, hand: columns from the body's first one, rows up from the feet
ARMS = {'rest': ((3, 8), (4, 6), (2, 5)), 'lift': ((3, 8), (1, 7), (-1, 10)), 'stir0': ((3, 8), (2, 6), (-1, 8)), 'stir1': ((3, 8), (3, 6), (0, 8)), 'dip': ((3, 8), (2, 6), (-1, 8)), 'pour': ((3, 8), (3, 7), (1, 8)), 'give': ((2, 8), (4, 6), (6, 4)),
        'hold': ((5, 8), (6, 7), (4, 6)), 'offer': ((5, 8), (3, 7), (0, 8)), 'eat': ((5, 8), (4, 7), (2, 8))}


def body(T, rows, x, foot, inks_):
    """A person's still body, its last row on row `foot`: every row's first pixel toward the fire lit, its last in shade."""
    for j, row in enumerate(rows):
        on = [i for i, ch in enumerate(row) if ch != '.']
        for i in on:
            name, step = inks_[row[i]]
            T.dot(x + i, foot - len(rows) + 1 + j, name, step + (1.9 if i == on[0] else -1.2 if i == on[-1] and len(on) > 2 else 0))


def arm(T, x, foot, pose, inks_):
    """One sleeve, two pixels deep where it bends, and the hand at its end. Returns the hand's place."""
    (a, b), (c, d), (e, g) = ((x + q, foot - r) for q, r in ARMS[pose])
    line = pk.line(a, b, c, d) + pk.line(c, d, e, g)
    for q, r in line:
        T.dot(q, r + 1, inks_['a'][0], inks_['a'][1] - 1.6)
    for q, r in line:
        T.dot(q, r, *inks_['a'])
    T.dot(e, g, *inks_['g'])
    return e, g


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (10, 1.75), (20, 3.5), (28, 5.5), (36, 8.25)], glow=(54, 36, 24, 2.2, 0.36),
        stars=[(38, 5, 7.5), (56, 9, 6.5), (27, 11, 6.0), (49, 18, 6.5)],
        crest=[(-1, 19), (2, 16), (4, 12), (6, 9.6), (7, 9), (9, 11), (12, 15), (15, 18), (17, 20), (20, 17), (22, 16), (24, 18), (28, 22), (31, 25), (34, 26), (38, 30), (44, 33), (50, 35), (56, 34), (63, 36)],
        faces=[([(6.6, 8), (8, 15), (6.4, 20), (10, 26), (9, 40), (27, 40), (21, 31), (16, 23), (12, 14), (8, 8)], 4.4), ([(22.4, 15), (24, 21), (22, 27), (28, 34), (28, 40), (56, 40), (44, 33), (30, 22)], 4.4),
               ([(13, 15), (14, 22), (19, 30), (20, 40), (24, 40), (21, 30), (17, 20)], 2.2), ([(2, 16), (4, 24), (0, 31), (3, 40), (-2, 40), (-2, 16)], 1.8), ([(30, 23), (32, 29), (37, 34), (40, 34), (34, 26)], 2.8)],
        belt=[(0, 31), (10, 33), (20, 32), (32, 34), (42, 36), (48, 39), (63, 39)], flats=[(0, 41), (30, 41), (44, 39), (63, 40)],
        wagon=dict(back=(19, 28, 24, 36, 44), front=(41, 27, 38), hoops=[32, 37], lamp=(31, 32, 9), box=4, table=(3, 2), wheels=[(33, 46, 6.0, 7, 0.06), (42, 45, 4.6, 5, 0.16)]),
        lantern=(16, 45), fire=(5, 59), cook=(10, 58), friend=(21, 62), horses=[(43, 39), (52, 41)],
        sage=[('near', 54, 59), ('mid', 45, 54), ('mid', 57, 50), ('far', 50, 46), ('tuft', 44, 62), ('far', 1, 46), ('near', 46, 66)], top=8),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.0), (12, 2.25), (24, 4.25), (30, 6.0), (38, 8.25)], glow=(54, 39, 24, 2.2, 0.34),
    stars=[(4, 6, 7.0), (60, 11, 7.0), (57, 3, 6.0)],
    crest=[(-1, 24), (2, 21), (4, 17), (5, 16), (6, 16), (9, 19), (12, 23), (15, 26), (17, 28), (20, 26.6), (22, 26), (25, 28), (30, 31), (36, 33), (44, 35), (50, 37), (56, 36), (63, 38)],
    faces=[([(5.6, 15), (7, 21), (5.4, 26), (9, 32), (8, 44), (26, 44), (20, 37), (15, 29), (9, 18)], 4.4), ([(22.4, 25), (24, 30), (22, 34), (28, 44), (54, 44), (42, 37), (28, 29)], 4.4),
           ([(12, 22), (13, 29), (18, 37), (19, 44), (23, 44), (20, 37), (16, 28)], 2.2), ([(2, 21), (4, 29), (0, 36), (3, 44), (-2, 44), (-2, 20)], 1.8)],
    belt=[(0, 35), (10, 37), (20, 36), (32, 37), (42, 39), (48, 41), (63, 41)], flats=[(0, 43), (30, 43), (44, 41), (63, 42)],
    wagon=dict(back=(19, 27, 30, 39, 46), front=(41, 33, 41), hoops=[32, 37], lamp=(30, 36, 8), box=3, table=(3, 2), wheels=[(32, 48, 5.4, 7, 0.06), (41, 47, 4.2, 5, 0.16)]),
    lantern=(16, 47), fire=(5, 61), cook=(10, 60), friend=(21, 63), horses=[(43, 41), (52, 43)],
    sage=[('near', 54, 60), ('mid', 45, 55), ('mid', 57, 51), ('far', 50, 47), ('tuft', 44, 63), ('far', 1, 48)], top=28)


def at(p, table):
    """The entry that holds at pose p, from a table of (first pose, value)."""
    return [v for q, v in table if p >= q][-1]


# the story by pose: which way the cook faces, what the cook's arm does, where the lid is (0 on, 1 leaning on the rim, 2 in the hand), what the friend's arm does, who has the bowl, and while it is full
FACING = [(0, 'left'), (11, 'right'), (14, 'left'), (18, 'right'), (21, 'left')]
COOKING = [(0, 'rest'), (3, 'lift'), (6, 'stir0'), (8, 'stir1'), (10, 'stir0'), (11, 'give'), (14, 'dip'), (16, 'pour'), (18, 'give'), (21, 'lift'), (23, 'rest')]
LID = [(0, 0), (3, 2), (6, 1), (21, 2), (23, 0)]
EATING = [(0, 'hold'), (11, 'offer'), (14, 'hold'), (18, 'offer'), (21, 'hold'), (22, 'eat'), (27, 'hold')]
BOWL = [(0, 'friend'), (12, 'cook'), (19, 'friend')]
FULL = [(0, False), (17, True), (25, False)]
HEADS = [(0, 'up'), (9, 'toss'), (11, 'up'), (23, 'low'), (28, 'up')]
TAIL = [(0, False), (14, True), (16, False), (18, True), (20, False)]


def ladle(T, a, b):
    """A steel ladle from its handle's end a to its cup at b."""
    for q, r in pk.line(*a, *b):
        T.dot(q, r, 'wy_steel', 7.6)
    T.dot(b[0] - 1, b[1], 'wy_steel', 8.4)


def supper(T, P, p):
    """The cook and the friend, the lid, the ladle and the one enamel bowl that goes from hand to hand and back."""
    fx, ff = P['fire']
    rim = ff - 8
    (cx, cf), (gx, gf) = P['cook'], P['friend']
    way, does, lid, eats, who, full = (at(p, t) for t in (FACING, COOKING, LID, EATING, BOWL, FULL))
    if lid == 1:                                                                  # leaning on the far side of the rim
        for q, r in pk.line(fx - 6, rim + 2, fx - 4, rim - 2):
            T.dot(q, r, 'wy_steel', 5.6)
            T.dot(q + 1, r, 'wy_steel', 3.4)
        if does == 'give':                                                        # the ladle waits in the kettle
            ladle(T, (fx + 4, rim - 4), (fx + 2, rim))
    body(T, COOK[way], cx, cf, COOK_INKS)
    body(T, FRIEND, gx, gf, FRIEND_INKS)
    if who == 'cook' and does != 'give':
        bowl(T, cx - 1, cf - 5, full)
        T.dot(cx + 2, cf - 4, *COOK_INKS['g'])
    if does.startswith('stir') or does == 'dip':
        hx, hy = cx + ARMS[does][2][0], cf - ARMS[does][2][1]
        ladle(T, (hx, hy - 1), (fx + (1 if does == 'stir1' else 3 if does == 'stir0' else 2), rim))
    elif does == 'pour':
        ladle(T, (cx + 1, cf - 9), (cx - 1, cf - 7))
        T.dot(cx - 1, cf - 6, 'wy_fire', 5.0)
    elif does in ('rest', 'lift'):                                                # the ladle hangs from the other hand
        ladle(T, (cx + 5, cf - 5), (cx + 5, cf - 3))
        T.dot(cx + 5, cf - 6, *COOK_INKS['g'])
    hand = arm(T, cx, cf, does, COOK_INKS)
    if lid == 2:
        for q in range(7):
            T.dot(hand[0] - 5 + q, hand[1] + 1 - (q > 2), 'wy_steel', 7.0 - 1.4 * (q > 4))
        T.dot(hand[0] - 2, hand[1] - 1, 'wy_steel', 8.4)
        T.dot(*hand, *COOK_INKS['g'])
    if who == 'cook' and does == 'give':
        bowl(T, hand[0] + 1, hand[1] - 1, full)
    hx, hy = arm(T, gx, gf, eats, FRIEND_INKS)
    if who == 'friend':
        bowl(T, hx - 3, hy - 1, full)
        T.dot(hx, hy, *FRIEND_INKS['g'])
        if eats != 'offer':                                                       # both hands under it in the lap and at the sip
            T.dot(hx - 3, hy, *FRIEND_INKS['g'])


def bowl(T, x, y, full):
    """A white enamel bowl, 4 by 2 px, with stew showing over its rim when it is full."""
    for q in range(4):
        T.dot(x + q, y, *(('wy_fire', 4.6 + q % 2) if full and q in (1, 2) else ('wy_chuck_enamel', 9.0 - 0.8 * (q == 3))))
    T.dot(x + 1, y + 1, 'wy_chuck_enamel', 7.4)
    T.dot(x + 2, y + 1, 'wy_chuck_enamel', 6.0)


def breathing(p):
    """How the fire breathes: two slow swells of unlike height a loop, in steps."""
    return 0.42 * math.sin(2 * math.pi * p / BEATS) + 0.28 * math.sin(4 * math.pi * p / BEATS + 1.0)


def scene(art, p=0):
    P, T = PLAN[art], Tones()
    sky(T, P['sky'], P['glow'])
    for x, y, s in P['stars']:
        T.dot(x, y, 'wy_night', s)
    far_range(T, P['crest'], P['faces'], 2.8)
    belt(T, P['belt'], int(P['flats'][0][1]) + 2)
    flats(T, P['flats'])
    (bx, bf), (ax, af) = P['horses']
    horse(T, bx, bf, BAY, 'up')
    for q, r in ((0, -8), (-1, -7), (-1, -6), (-2, -5), (-2, -4)):                 # its lead, tied to the wagon
        T.dot(bx + q, bf + r, 'wy_chuck_wood', 6.0)
    horse(T, ax, af, BUCKSKIN, at(p, HEADS), at(p, TAIL), rest=True)
    for kind, x, foot in P['sage']:
        T.sprite(SAGE[kind], x, foot, inks('wy_chuck_sage', -1.4))
    wagon(T, P['wagon'], art, 0.45 * math.sin(2 * math.pi * p / BEATS + 2.0))
    T.sprite(LANTERN, *P['lantern'], LANTERN_INKS)
    uncross(T)
    fx, ff = P['fire']
    lift = firelight(fx, ff, 25, 5.4 + breathing(p), 0.42) + firelight(P['lantern'][0] + 1, P['lantern'][1] + 4, 9, 1.4, 0.6)
    on = np.isin(T.name, [T.index(n) for n in ('wy_chuck_ground', 'wy_chuck_sage')]) | (T.name == T.index('wy_chuck_wood')) & (YY > P['wagon']['back'][4] + 4)
    T.step = np.where(on, np.clip(T.step + lift * np.where(T.name == T.index('wy_chuck_wood'), 0.35, 1), 0, 9), T.step)
    lx, lf = P['lantern']
    clear = np.clip((np.where((YY > lf - 7) & (YY < lf + 4), lx, P['wagon']['back'][0]) - XX) / 2.5, 0, 1)
    steam(T, fx, ff - 9, p, clear, top=P['top'], still=None if art else (YY < 29) & (XX > 8) & (XX < 56))
    tripod(T, fx, ff - 16, ff + 1)
    hearth(T, fx, ff, p, at(p, LID))
    supper(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('wy_night', i / 10))) for t in TEXT_DARK for i in range(round(SAFE_NIGHT * 10) + 1)) >= 4.5
    skies = {'dusk': [(y, pk.shade('wy_night', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
