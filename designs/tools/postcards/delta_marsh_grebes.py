"""delta-marsh-grebes: a huge prairie reed marsh at sunrise on a 64x64 LED panel, with yellow-headed blackbirds on the cattails and a pair of western grebes at their floating nest.

The picture. Low among the reeds, the sun just up on the right over a dead-level far shore. Still water, gold and peach far off and periwinkle near us, runs back between islands of reed under thin lilac mist. Tall cattails
frame the left side, with a yellow-headed blackbird singing on one and a second bird on another. In the open water one grebe sits on a low heap of brown and green reed and its mate brings a fresh green reed; behind them a
person in a plain blue jacket and cap poles a small flat punt.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The mate holds out the reed, the sitting grebe takes it and tucks it in, and the mate turns and swims off to the right, out of sight. The second
blackbird flies over the water to a cattail on the far side and comes home by another path. The singer gives three phrases, its stem sinking under it; the mist and the punt drift; the light warms and eases. The mate comes back
with the next reed, and the last one has gone brown.

The face. The horizon is eight rows lower. The text stands on plain sky, safe for the series' dark pair at every step of `mb_marsh_sky`; nothing at x 10-54 above row 28 changes. The light comes from the right."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'delta-marsh-grebes'
FRAMES, SPEED = 48, 200
META = {"title": "Prairie Marsh", "category": "nature",
        "description": "Sunrise over a huge reed marsh in Manitoba: a yellow-headed blackbird sings on a cattail while a western grebe carries a green reed to its mate on their floating nest. "
                       "#manitoba #birds #pixelart"}
# the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT = ('#101E5A', '#5C0E34')
TEXT_MIN_LUMA = 0.315

# Ramps: shadow .. full light, 11 steps (0-10). The first group is the series' own, from canola_horizon.py.
pk.register_ramps({
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # canola in bloom, gold: russet (0-1), amber (2-3), gold (4-5), canola yellow (6-7), lemon (8), pale (9-10)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    # marsh reeds and cattails, dry grass: violet (0-1), plum brown (2-3), russet (4-5), straw gold (6-7), pale (8-10)
    'mb_reed': pk.make_ramp(['#2C2A5C', '#62446A', '#A46A56', '#DCA04C', '#F8D070', '#FFF2B6']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # this sunrise's sky, safe behind the dark pair at every step: periwinkle (0-1), lilac blue (2-3), lilac (4), rose (5-6), peach (7-8), pale gold (9-10)
    'mb_marsh_sky': pk.make_ramp(['#7E9AE2', '#A4ACE6', '#CEB2E0', '#F6B6C0', '#FFC892', '#FFEA9E']),
    # the same light in still water: deep blue violet (0-1), periwinkle (2-3), lilac (4), rose (5-6), peach (7-8), gold (9-10)
    'mb_marsh_water': pk.make_ramp(['#32469A', '#5A6EC0', '#8E88CE', '#D494BE', '#FEB48E', '#FFE08C']),
    # living reeds with the sun behind them: ink violet (0-1), blue green (2-3), green (4-5), yellow green (6), gold (7-8), pale gold (9-10)
    'mb_marsh_reed': pk.make_ramp(['#1C2254', '#1A4C5E', '#2C7A52', '#78A440', '#E0C04A', '#FFEC92']),
    # reeds far off in the haze: violet blue (0-2), blue green (3-4), soft green (5-6), straw (7-8), gold (9-10)
    'mb_marsh_far': pk.make_ramp(['#5A5CA6', '#5C78A4', '#6C9C8C', '#AEBC74', '#F2CC78', '#FFE8A2']),
    # thin mist on the water: violet (0-2), lilac (3-5), rose (6-7), peach (8-10)
    'mb_marsh_mist': pk.make_ramp(['#8C8CD4', '#AAA0DE', '#C6B2E4', '#E0C4E4', '#F6D4DC', '#FFE6D0']),
    # black feathers with a blue sheen: ink (0-2), blue black (3-5), slate (6-8), blue grey (9-10)
    'mb_marsh_black': pk.make_ramp(['#080A24', '#12183C', '#243060', '#46588E', '#7C8CBC', '#B4BEE0']),
    # a grebe's grey-brown back: plum (0-2), brown grey (3-5), warm grey (6-8), pale (9-10)
    'mb_marsh_back': pk.make_ramp(['#1C1836', '#38304C', '#5C4E62', '#88767E', '#B8A6A2', '#E2D6CA']),
    # white feathers: blue shade (0-2), lilac (3-5), cream (7-8), white (9-10)
    'mb_marsh_white': pk.make_ramp(['#6474C0', '#98A0DA', '#C8C6EC', '#F2E4EC', '#FFF8EA', '#FFFFFA']),
    # a damp heap of reed: plum (0-1), dark brown (2-3), russet brown (4-5), straw (7-8), pale (9-10)
    'mb_marsh_nest': pk.make_ramp(['#261838', '#4C2C3E', '#7C4A3C', '#AC7442', '#DCAC5C', '#FCE09A']),
})
FINE = ('mb_marsh_sky', 'mb_marsh_water')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mb_marsh_sky'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop

# ---- the marsh


def water(T, P):
    """Still water: the sky turned over, gold far off and periwinkle toward us, in level bands whose edges break into long dashes."""
    rows = P['water']
    s = np.interp(YY, [r for r, _ in rows], [v for _, v in rows])
    s = s + 0.8 * (vn(XX / 9.0, YY, 1.0, 5) - 0.5) + 0.5 * np.exp(-((XX - P['sun'][0]) / 15.0) ** 2)
    T.put(YY >= P['top'], 'mb_marsh_water', whole(s, 2))


def bed(T, x0, x1, foot, tall, ramp='mb_marsh_reed', light=0.0, seed=1, ends=(5.0, 5.0), glass=0.5):
    """An island of reeds standing in the water from column x0 to x1 on the row `foot`, up to `tall` rows high: single upright blades in unlike tones from dark feet to ragged tips, every few of them gilded by the sun behind,
    and their broken image in the water below (`glass`: how long, as a share of their height). ends: the columns over which each end tapers."""
    for x in range(max(0, int(x0)), min(N - 1, int(x1)) + 1):
        taper = min(1.0, (x - x0 + 1) / ends[0], (x1 - x + 1) / ends[1]) ** 0.6
        a, b, c = (float(_hash(float(x), float(k), seed)) for k in (1, 2, 5))
        h = max(1, int(round(tall * taper * (0.62 + 0.14 * math.sin(x / 3.1 + seed) + 0.30 * a * a + 0.08 * b))))
        if tall < 5:
            h = max(1, int(round(tall * taper * (0.75 + 0.35 * float(vn(float(x), 0.0, 2.6, seed))))))
        f = foot + (int(round(1.3 * float(vn(float(x), 3.0, 5.0, seed + 8)) - 0.5)) if tall > 5 else 0)
        tone = (1.4, 2.6, 3.6, 4.6)[int(c * 3.999)]
        for j in range(h):
            u = j / max(1, h - 1)                                      # 0 at the foot, 1 at the tip
            if tall < 5:
                s = (7.6 if j == h - 1 else 4.2) - 2.4 * (j == 0 and h > 1) + 1.2 * (b - 0.5)
            else:
                s = min(tone, 0.8 + 7.0 * u) + 1.5 * u + (2.2 if j >= h - 1 - (b > 0.5) and a > 0.35 else 0)
            T.dot(x, f - j, ramp, whole(min(8.6, max(0.4, s + light)), 1))
        deep = int(round(h * glass))
        for j in range(1, deep + 1):
            if f + j < N and _hash(float((x + 3 * (j % 2)) // 5), float(foot + j), seed) > 1.5 * (j / (deep + 1) - 0.4):
                T.dot(x, f + j, ramp, whole(0.8 + light + 1.6 * j / (deep + 1), 1))


def mist(T, P, p):
    """Thin lilac mist lying on the water: long level veils of one or two rows, thin at both ends, each drifting a few columns and back."""
    for x, y, half, step, reach in P['mist']:
        shift = int(round(reach * math.sin(2 * math.pi * p / BEATS)))
        for q in range(-half, half + 1):
            T.dot(x + q + shift, y, 'mb_marsh_mist', step - (1.5 if abs(q) > half - 3 else 0))
            if abs(q + half // 4) < half * 0.45:
                T.dot(x + q + shift, y - 1, 'mb_marsh_mist', step + 1)


def sun(T, P):
    """The sun just up: a pale disc cut by the horizon."""
    x, y, r = P['sun']
    d = np.hypot(XX - x, YY - y)
    T.put((d <= r) & (YY < P['top']), 'mb_lemon', np.where(d < r - 1, 9.6, 8.4))


def path(T, P):
    """The sun's light on the far water: level dashes laid by hand, (row, first column, length, step)."""
    for y, x, long, step in P['path']:
        for q in range(long):
            T.dot(x + q, y, 'mb_marsh_water' if step < 9.4 else 'mb_lemon', step if step < 9.4 else 8.4)


# ---- cattails

def bend(x0, foot, x1, top, bow=0.0):
    """The column of a stem or leaf for each row from its foot up to its tip; bow: how far its middle swings out."""
    out = []
    for y in range(foot, top - 1, -1):
        u = (foot - y) / max(1, foot - top)
        out.append((x0 + (x1 - x0) * u ** 1.6 + bow * 4 * u * (1 - u), y))
    return out


def cattail(T, x0, foot, x1, top, size=6, spike=2, bow=0.0, light=0.0, push=0):
    """One cattail: a slim stem with its velvety head at the tip, `size` rows long and 2 px wide, warm toward the sun on the right. push: columns its upper half leans in the wind or under a bird."""
    line = bend(x0, foot, x1, top, bow)
    n = len(line)
    body = int(math.floor(line[n - 1 - spike - size // 2][0] + 0.5))     # the head is stiff: it steps sideways once at most
    for k, (x, y) in enumerate(line):
        j = n - 1 - k                                              # rows below the tip
        x = (body if j < spike + size else int(math.floor(x + 0.5))) + (push if k > n * 0.45 else 0)
        if j < spike:
            T.dot(x, y, 'mb_reed', 6.4 + light)
        elif j < spike + size:
            T.dot(x, y, 'mb_marsh_nest', (2.0 if j < spike + size - 1 else 1.0) + light)
            T.dot(x + 1, y, 'mb_marsh_nest', (5.0 if j < spike + size - 1 else 3.4) + light)
        else:
            T.dot(x, y, 'mb_marsh_reed', (5.2 if j < n * 0.6 else 4.0) + light)


def blade(T, x0, foot, x1, top, bow=0.0, wide=0.45, light=0.0, droop=None):
    """One long leaf, 2 px wide in its lower part, pale toward the sun; droop: (columns, rows) its tip folds over."""
    line = [(int(math.floor(x + 0.5)), y) for x, y in bend(x0, foot, x1, top, bow)]
    n = len(line)
    for k, (x, y) in enumerate(line):
        u = k / n
        s = 2.2 + 3.6 * u + light
        for q in range(min(x, line[k - 1][0] + 1), max(x, line[k - 1][0] - 1) + 1) if k else (x,):           # no gap where it leans far over
            T.dot(q, y, 'mb_marsh_reed', s)
        if u < wide:
            T.dot(x + 1, y, 'mb_marsh_reed', s + 1.4)
    if droop:
        x, y = line[-1]
        for k in range(1, abs(droop[0]) + 1):
            T.dot(x + int(math.copysign(k, droop[0])), y + int(round(droop[1] * (k / abs(droop[0])) ** 1.7)), 'mb_marsh_reed', 6.4 + light)


# ---- birds
# yellow-headed blackbird facing right: Y golden yellow, y its shade, K black, k its blue sheen, w white wing patch, b bill, e eye, f feet
BLACKBIRD = {
    'sing': ['........b..',
             '....YYYb...',
             '...YYeYY...',
             '...YYYYYbb.',
             '...YYYYY...',
             '..kYYYYY...',
             '..KKYYYy...',
             '.KkwwKy....',
             '.KKkwKK....',
             '.KKKKK.....',
             'KKKKf......',
             'KK.KK......',
             'K..KK......'],
    'hush': ['...........',
             '....YYYb...',
             '...YYeYbb..',
             '...YYYYb...',
             '...YYYYY...',
             '..kYYYYY...',
             '..KKYYYy...',
             '.KkwwKy....',
             '.KKkwKK....',
             '.KKKKK.....',
             '.KKKf......',
             '.KK........',
             '.KK........'],
    'rest': ['...YYY...',
             '..YYeYbb.',
             '..YYYYb..',
             '..kYYYY..',
             '.kKYYYY..',
             '.KwwKYy..',
             '.KkwKK...',
             'KKKKKK...',
             'KKKKf....',
             'KK.......',
             'KK.......'],
    'up': ['..KK......',
           '..KkK.....',
           '...KwK.YY.',
           '...KKKYeYb',
           '.KKKKKYYY.',
           'KKKKKKYy..',
           'KK..KK....'],
    'down': ['.......YYY.',
             '......YYeYb',
             '..KKKKKYYY.',
             'KKKKKwKKy..',
             '...KKkK....',
             '...KKk.....',
             '..KKK......'],
}
BLACKBIRD_INK = dict(Y=('mb_canola', 6.2), y=('mb_canola', 3.6), K=('mb_marsh_black', 0.6), k=('mb_marsh_black', 4.6), w=('mb_marsh_white', 9.0), b=('mb_marsh_black', 2.4), e=('mb_marsh_black', 0.2), f=('mb_marsh_black', 2.0))

# western grebe facing right: K black cap and hind neck, W white, w its lilac shade, D dark back, d its paler feathers, B yellow bill, e red eye
GREBE = {
    'sit': ['.........KKK...',
            '........KKKKK..',
            '........KKeWBBB',
            '........KWWW...',
            '........KWW....',
            '.........KW....',
            '........KWW....',
            '.....dDKKWW....',
            '..dDdDDdKWWW...',
            'DdDDdDDdDWWW...',
            'DDDdDDDDDwWW...',
            '.DDDDDDDwww....'],
    'reach': ['................',
              '................',
              '................',
              '..........KKK...',
              '.........KKKKK..',
              '.........KKeWBBB',
              '........KKWWWW..',
              '.....dDKKWWW....',
              '..dDdDDdKWWW....',
              'DdDDdDDdDWWW....',
              'DDDdDDDDDwWW....',
              '.DDDDDDDwww.....'],
    'tuck': ['...............',
             '...............',
             '...............',
             '...............',
             '..........KKK..',
             '........KKKKKK.',
             '.......KKWWKeW.',
             '.....dDKWWWWWBB',
             '..dDdDDdWW...BB',
             'DdDDdDDdDWWW...',
             'DDDdDDDDDwWW...',
             '.DDDDDDDwww....'],
    'swim': ['.........KKK...',
             '........KKKKK..',
             '........KKeWBBB',
             '........KWWW...',
             '........KWW....',
             '.........KW....',
             '........KWW....',
             '.......KKWW....',
             '.d..DdDDKWWW...',
             'DdDDdDDdDWWW...',
             '.DDDDDDDDwww...'],
    'turn': ['....KKK...',
             '...KKKKK..',
             '...KKeWBB.',
             '...KWWW...',
             '...KWW....',
             '....KW....',
             '...KWW....',
             '.ddKWWW...',
             'dDDKWWWd..',
             'DDDDWWWDD.',
             '.DDDwwwD..']}
GREBE_INK = dict(K=('mb_marsh_black', 0.6), W=('mb_marsh_white', 9.0), w=('mb_marsh_white', 4.6), D=('mb_marsh_back', 1.4), d=('mb_marsh_back', 5.4), B=('mb_canola', 5.4), e=('mb_warm', 4.0))

# the nest: a low wide heap of damp reed; digits of tone in letters j .. s (steps 0 .. 9) of mb_marsh_nest, g G green reed
NEST = ['..p....p...o...q..p....q..',
        '...oqpp.onppqonnp.qopoo...',
        '..qoonnpGmmnoopnmlGGnqp...',
        'q.nmlGGnmlkmnnoplmmnnlnopq',
        '.pplkmmGnnplkmmnloppllmn..',
        '..nmkj.klllnk.jkmlnn.jk.n.']


def nest(T, x, foot, strand=0.0):
    """The floating nest. strand: how green the newest reed still is, 1 when it has just been tucked in; below 0.1 it is one of the old brown ones."""
    ink = {ch: ('mb_marsh_nest', i) for i, ch in enumerate('jklmnopqrs')}
    ink.update(g=('mb_marsh_reed', 3.4), G=('mb_marsh_reed', 5.4))
    T.sprite(NEST, x, foot, ink)
    if strand > 0.1:
        for q, up in enumerate((5, 5, 4, 4, 4, 3)):
            T.dot(x + 16 + q, foot - up, *(('mb_marsh_reed', 7.0) if strand > 0.8 else ('mb_marsh_reed', 5.6) if strand > 0.5 else ('mb_marsh_nest', 6.0)))


def reed(T, pts):
    """A fresh green reed carried in a bill: hand-laid pixels, its tip paler."""
    for i, (x, y) in enumerate(pts):
        T.dot(x, y, 'mb_marsh_reed', 6.4 if i < len(pts) - 2 else 7.4)


def image(T, rows, ink, x, foot, flip=False, deep=6, p=0):
    """A bird or the nest in the water under its lowest row: turned over, pressed, darkened along the water's own ramp, in rows that slip in pairs."""
    n = len(rows)
    for j in range(min(deep, n)):
        row = rows[n - 1 - int(j * 1.5)] if int(j * 1.5) < n else ''
        row = row[::-1] if flip else row
        sway = int(round(0.8 * math.sin(2 * math.pi * p / BEATS + (j // 2) * 1.9)))
        for i, ch in enumerate(row):
            if ch in ink and ch not in 'Be' and not (j > 2 and (i + j) % 5 == 0):
                white = ink[ch][0] == 'mb_marsh_white'
                T.dot(x + i + sway, foot + 1 + j, 'mb_marsh_water', 4.4 if white else 0.3 + 0.16 * j)


# ---- the punt
PUNT = {'push': ['...cc........',
                 '...cco.......',
                 '...hs........',
                 '..JJj........',
                 '.sJJj........',
                 '..JJjs.......',
                 '..qtt........',
                 'AAq.t......AA',
                 'Baaaaaaaaaaab',
                 '.BbbbbbbbbbB.',
                 '..kkkkkkkkk..']}
PUNT_INK = dict(c=('mb_cool', 1.8), o=('mb_cool', 0.6), h=('mb_bison', 1.0), s=('mb_skin', 5.6), J=('mb_cool', 4.0), j=('mb_cool', 5.6), q=('mb_bison', 0.8), t=('mb_bison', 2.2),
                A=('mb_wood', 7.6), a=('mb_wood', 6.6), B=('mb_wood', 4.0), b=('mb_wood', 4.0), k=('mb_wood', 0.6))


def punt(T, x, foot, p):
    T.sprite(PUNT['push'], x, foot, PUNT_INK)
    for dy in range(-13, 0):                                       # the pole, aslant behind him and clear of the hull
        T.dot(x + math.floor(2.5 - 0.45 * (dy + 13)), foot + dy, 'mb_wood', 3.0)
    for j, (a, b) in enumerate(((1, 11), (2, 9), (4, 10))):
        for q in range(a, b):
            T.dot(x + q, foot + 1 + j, 'mb_marsh_water', 1.6 + j)


# ---- what happens, pose by pose

def at(table, p):
    """The entry of a table of (first pose, value) in force at pose p."""
    return [v for k, v in table if k <= p][-1]


SONG = [(0, 'sing'), (2, 'hush'), (8, 'sing'), (12, 'hush'), (21, 'sing'), (25, 'hush'), (30, 'sing')]
LEAN = [(0, 0), (9, -1), (13, 0), (22, -1), (26, 0)]                     # the singer's cattail gives under each phrase
SITTER = [(0, 'sit'), (2, 'reach'), (5, 'tuck'), (8, 'sit')]
STRAND = [(0, 0.0), (6, 1.0), (14, 0.7), (19, 0.3), (25, 0.0)]
OUT, BACK = 12, 24                                                       # the second blackbird leaves its stem, and comes home
PUSH = [(0, 0), (13, 1), (15, 2), (23, 1), (28, 0)]                      # the punt glides two columns and drifts back


def mate_at(p):
    """The swimming grebe at pose p: (drawing, columns from its place by the nest, facing right, reed in its bill), or None while it is off the panel."""
    if p < 5 or p >= 29:
        return 'swim', 0, False, p != 4
    if p == 5:
        return 'turn', 2, True, False
    if p <= 14:
        return 'swim', 2 * (p - 5), True, False
    return ('swim', 2 * (29 - p), False, True) if p >= 20 else None


def warmth(P, p):
    """The steps the rising light adds round the sun: up once a loop and back."""
    up = math.sin(math.pi * p / BEATS) ** 2
    return 0.9 * up * np.exp(-((XX - P['sun'][0]) / 34.0) ** 2 - ((YY - P['top']) / 22.0) ** 2)


PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.5), (18, 3.5), (23, 5.5), (27, 7.0), (30, 7.75)], glow=(51, 29, 15, 0.8, 0.5), top=30, sun=(51, 30, 4.6),
        water=[(30, 8.0), (34, 7.25), (38, 6.25), (42, 5.0), (46, 3.5), (50, 2.5), (56, 1.5), (63, 0.5)],
        path=[(31, 48, 7, 9.5), (33, 47, 5, 9.5), (34, 50, 5, 9.5), (36, 45, 7, 9.0), (38, 42, 4, 9.0), (39, 50, 4, 8.5)],
        beds=[(-4, 37, 33, 3.4, 'mb_marsh_far', 0.0, 3, (2, 9)), (57, 68, 34, 4.2, 'mb_marsh_far', 0.0, 4, (5, 2)),
              (18, 41, 37, 5.6, 'mb_marsh_reed', 0.4, 6, (2, 10)), (54, 68, 43, 12.0, 'mb_marsh_reed', 0.4, 10, (5, 2)), (-4, 29, 46, 13.0, 'mb_marsh_reed', 0.2, 9, (2, 7))],
        mist=[(16, 34, 14, 5, 2), (60, 35, 9, 6, -2), (32, 39, 9, 4.5, 3)],
        punt=(44, 42), nest=(21, 58), mate=(45, 59),
        tails=[(1, 64, 1, 12, 6, 3, 0), (4, 64, 9, 18, 7, 0, -0.6), (8, 64, 14, 26, 6, 2, 0), (17, 64, 23, 23, 6, 0, 0), (0, 64, 5, 31, 5, 2, 0), (13, 64, 19, 38, 5, 2, 0)],
        right=[(60, 48, 59, 23, 6, 0, 0), (62, 48, 62, 30, 5, 2, 0)],
        blades=[(1, 64, 6, 25, 0, None), (3, 64, -2, 30, 1, None), (7, 64, 12, 33, 0, None), (9, 64, 5, 42, 1, None), (15, 64, 20, 54, 0, None), (2, 64, 2, 44, 0, None)],
        fly={12: (26, 22, 'up'), 13: (33, 18, 'down'), 14: (40, 15, 'up'), 15: (47, 15, 'down'), 16: (51, 19, 'up'), 24: (50, 19, 'up'), 25: (43, 21, 'down'), 26: (37, 21, 'up'), 27: (31, 20, 'down'), 28: (25, 20, 'up')},
    ),
    False: dict(
        sky=[(0, 0.0), (16, 0.75), (24, 2.25), (29, 4.0), (33, 5.75), (36, 7.0), (38, 7.5)], glow=(51, 37, 13, 0.8, 0.4), top=38, sun=(51, 38, 4.6),
        water=[(38, 7.75), (41, 7.0), (44, 6.0), (47, 4.75), (50, 3.25), (54, 2.0), (59, 1.0), (63, 0.25)],
        path=[(39, 48, 7, 9.5), (41, 47, 5, 9.5), (42, 50, 5, 9.5), (44, 45, 7, 9.0), (46, 41, 3, 8.5)],
        beds=[(-4, 37, 41, 3.4, 'mb_marsh_far', 0.0, 3, (2, 9)), (57, 68, 41, 3.6, 'mb_marsh_far', 0.0, 4, (5, 2)),
              (18, 36, 44, 5.0, 'mb_marsh_reed', 0.4, 6, (2, 10)), (55, 68, 49, 11.0, 'mb_marsh_reed', 0.4, 10, (5, 2)), (-4, 28, 51, 12.0, 'mb_marsh_reed', 0.2, 9, (2, 7))],
        mist=[(14, 40, 14, 5, 2), (60, 42, 9, 6, -2), (32, 45, 8, 4.5, 3)],
        punt=(44, 48), nest=(20, 61), mate=(44, 62),
        tails=[(1, 64, 1, 30, 6, 3, 0), (4, 64, 4, 22, 7, 0, 0.4), (9, 64, 14, 17, 7, 3, 0), (17, 64, 22, 37, 6, 0, 0), (7, 64, 9, 34, 5, 2, 0), (13, 64, 18, 46, 5, 2, 0)],
        right=[(60, 52, 59, 31, 6, 0, 0), (62, 52, 62, 36, 5, 2, 0)],
        blades=[(1, 64, 7, 29, 0, None), (3, 64, -2, 40, 1, None), (6, 64, 11, 36, 0, None), (9, 64, 6, 46, 1, None), (2, 64, 2, 48, 0, None)],
        fly={12: (25, 36, 'up'), 13: (32, 35, 'down'), 14: (39, 34, 'up'), 15: (46, 34, 'down'), 16: (51, 34, 'up'), 24: (50, 35, 'up'), 25: (43, 34, 'down'), 26: (37, 35, 'up'), 27: (31, 36, 'down'), 28: (25, 37, 'up')},
    ),
}
LIT = ('mb_marsh_sky', 'mb_marsh_water', 'mb_marsh_reed', 'mb_marsh_far')


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    top = P['top']
    sky(T, P['sky'], P['glow'])
    sun(T, P)
    water(T, P)
    rim = top - (vn(XX, 0 * XX, 5.0, 4) > 0.55)
    near = np.abs(XX - P['sun'][0])
    T.put((YY >= rim) & (YY <= top) & ((YY == top) | (near > 5)), 'mb_marsh_far', np.where(YY < top, 5.6, 3.0) + 3.0 * (near < 5.5) + 1.5 * ((near >= 5.5) & (near < 9)))       # the far shore: reeds to the horizon
    path(T, P)
    for i, (x0, x1, foot, tall, ramp, light, seed, ends) in enumerate(P['beds']):
        if i == 3:
            mist(T, P, p)
        if i == 4:
            for x0_, foot_, x1_, top_, size, spike, bow in P['right']:
                cattail(T, x0_, foot_, x1_, top_, size, spike, bow)
            bed(T, 56, 68, P['beds'][3][2], 6, 'mb_marsh_reed', 0.2, 15, (4, 2), 0)
        bed(T, x0, x1, foot, tall, ramp, light, seed, ends, 0.22 if i == 2 else 0.5)
    punt(T, P['punt'][0] + at(PUSH, p), P['punt'][1], p)
    # the pair at the nest
    nx, nf = P['nest']
    image(T, NEST, {c: ('mb_marsh_nest', 0) for c in 'jklmnopqrsgG'}, nx, nf, deep=4, p=p)
    pose = at(SITTER, p)
    T.sprite(GREBE[pose], nx + 3, nf - 4, GREBE_INK)
    nest(T, nx, nf, at(STRAND, p))
    mx, mf = P['mate']
    if pose == 'tuck':
        reed(T, [(nx + 17 + q, nf - 6 + (q + 1) // 3) for q in range(6)])
    elif p == 4:
        reed(T, [(nx + 19 + q, nf - 10 + q // 2) for q in range(5)])
    m = mate_at(p)
    if m:
        draw, dx, right, has = m
        image(T, GREBE[draw], GREBE_INK, mx + dx, mf, not right, 5, p)
        T.sprite(GREBE[draw], mx + dx, mf, GREBE_INK, flip=not right)
        if has:
            reed(T, [(mx + dx - a, mf - b) for a, b in ((0, 9), (1, 9), (2, 10), (3, 10), (4, 11), (5, 11))])
    bed(T, 58, 68, 66, 9, 'mb_marsh_reed', -0.2, 21, (6, 1), 0)
    # the cattails in front, and the blackbirds on them
    bed(T, -2, 17, 66, 17, 'mb_marsh_reed', -1.2, 12, (1, 8), 0)
    for x0, foot, x1, tip, bow, droop in P['blades']:
        blade(T, x0, foot, x1, tip, bow, droop=droop)
    lean = at(LEAN, p)
    for i, (x0, foot, x1, tip, size, spike, bow) in enumerate(P['tails']):
        cattail(T, x0, foot, x1, tip, size, spike, bow, push=lean if i == 1 else 0)
    uncross(T)
    _, _, x, y = P['tails'][1][:4]
    T.sprite(BLACKBIRD[at(SONG, p)], x - 4 + lean, y + 1, BLACKBIRD_INK)
    if p < OUT or p > max(P['fly']):
        _, _, x, y = P['tails'][3][:4]
        T.sprite(BLACKBIRD['rest'], x - 5, y + 1, BLACKBIRD_INK, flip=True)
    elif p in P['fly']:
        x, y, wings = P['fly'][p]
        T.sprite(BLACKBIRD[wings], x, y, BLACKBIRD_INK, flip=p >= BACK)
    else:
        _, _, x, y = P['right'][0][:4]
        T.sprite(BLACKBIRD['rest'], x - 5, y + 1, BLACKBIRD_INK, flip=True)
    return T


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im, warmth(P, p) * (art | (YY > 28)), LIT)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunrise')


if __name__ == '__main__':
    behind = frame_at(0, False)[4:25, 17:46] / 255                # the text's rows and columns and 2 px round them
    lin = np.where(behind <= 0.04045, behind / 12.92, ((behind + 0.055) / 1.055) ** 2.4)
    assert (lin @ np.array([0.2126, 0.7152, 0.0722])).min() >= TEXT_MIN_LUMA
    skies = {'sunrise': [(y, pk.shade('mb_marsh_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
