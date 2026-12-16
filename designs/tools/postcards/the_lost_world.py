"""The Lost World: explorers on a jungle plateau duck as a huge long-necked dinosaur looks over the trees.

After Arthur Conan Doyle's novel (1912) and the silent film of 1925, both in the public domain: the situation, not a frame
of the film. One amber tint with green-black shade, as silent films were tinted, and no scratches, flicker or title card.

Four depths: near-black leaves, the clearing with four explorers, the treetops, and a table-topped cliff with a waterfall
in pale mist. In the art the animal is drawn at about 6 px to the metre (22 m long, so its back runs off the panel, its
head about 8 m up) and the explorers, nearer, at about 8 (1.7 m, 14 px standing, 10 ducking). On the face it stands
further off, at about 4 px to the metre, so that its head stays below row 28.

The story, one a loop: it looks down at the explorers, looks round, leans to a tree fern, pulls off a mouthful and chews;
it sinks, the ferns at its shoulder spring up and one explorer stands; the treetops stir and it rises again. Its back
stays in sight all through, like a mossy rock.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'the-lost-world'
FRAMES, SPEED = 48, 200
META = {"title": "The Lost World", "category": "creative",
        "description": "After Arthur Conan Doyle's novel The Lost World (1912) and the silent film of 1925. Explorers on a jungle plateau duck among the ferns as a huge long-necked dinosaur rises over the trees for a mouthful of leaves. "
                       "#dinosaur #silentfilm #pixelart"}
# a dark pair for warm mist: the clock in green-black ink, the date in deep wine
TEXT = ('#06120F', '#3A040C')

# Ramps, 11 steps, 0 shadow to 10 light: one amber tint over the whole picture, with green-black in the shade
pk.register_ramps({
    # warm mist and sky: umber (0-1), amber (2-5), honey (6-7), pale cream (8-10)
    'fm_lost_mist': pk.make_ramp(['#4A3018', '#80552A', '#B07E3C', '#D6A654', '#F0CE86', '#FFF0C4']),
    # near leaves: green-black (0-2), bottle green (3-4), olive (5-7), gold-green (8-10)
    'fm_lost_leaf': pk.make_ramp(['#050E0E', '#0C211C', '#1C3E2C', '#446036', '#8C8C3C', '#DCC264']),
    # jungle further off, green going to amber mist
    'fm_lost_far': pk.make_ramp(['#203426', '#42502E', '#6E6C38', '#9A8644', '#C4A458', '#E8CA7E']),
    # the animal's hide: ink (0-1), slate (2-4), grey olive (5-7), buff (8-10)
    'fm_lost_hide': pk.make_ramp(['#10191E', '#26343A', '#465452', '#75796A', '#B4A67E', '#F0DCA6']),
    # cliffs in the mist
    'fm_lost_rock': pk.make_ramp(['#5C3E2C', '#825C3E', '#A87E50', '#C89E66', '#E2BE84', '#F8E2B0']),
    # skin: deep brown (0-2), brown (3-5), tan (6-7), light (8-10)
    'fm_lost_skin': pk.make_ramp(['#3A1C18', '#6A3826', '#985834', '#C88450', '#ECB47C', '#FFDCAC']),
    # plain clothes, hats and packs
    'fm_lost_cream': pk.make_ramp(['#5A4638', '#8C7050', '#BEA072', '#E6CE9C', '#FAEAC4', '#FFFAE6']),
    'fm_lost_blue': pk.make_ramp(['#0C1C2C', '#17384A', '#2A5C6C', '#4A8890', '#82B4AC', '#C4DCC8']),
    'fm_lost_rust': pk.make_ramp(['#2A0E10', '#5C1E1A', '#963420', '#CC5C30', '#EE9450', '#FFCC8C']),
    'fm_lost_brown': pk.make_ramp(['#140C0C', '#2E1C16', '#523420', '#805632', '#B08048', '#DEB272']),
})
FINE = ('fm_lost_mist',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky, water and trees

def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- plants

def spine(pts, n=80):
    """n points along a smooth line through hand-set (x, row) points, and the distance run at each."""
    t = np.linspace(0, len(pts) - 1, n)
    k = [(i, p[0]) for i, p in enumerate(pts)], [(i, p[1]) for i, p in enumerate(pts)]
    return curve(k[0], t), curve(k[1], t)


def leaf(T, pts, wide, lit, dark, rib=None, ramp='fm_lost_leaf', cuts=0.0):
    """One broad leaf: its midrib through pts, `wide` half its width at the middle, the upper side `lit`, the lower `dark`, a rib tone; cuts: how deep the notches in its edge go."""
    x, y = spine(pts)
    d2 = (XX[..., None] - x) ** 2 + (YY[..., None] - y) ** 2
    i = d2.argmin(-1)
    t = i / (len(x) - 1.0)
    dx, dy = np.gradient(x)[i], np.gradient(y)[i]
    side = (dx * (YY - y[i]) - dy * (XX - x[i])) / np.hypot(dx, dy)
    half = wide * np.sin(np.pi * np.clip(t, 0, 1) ** 0.75) ** 0.8
    half = half * (1 - cuts * (np.mod(t * 9 + 0.12 * np.abs(side), 1.0) < 0.30))
    on = (np.sqrt(d2.min(-1)) <= np.maximum(half, 0.35)) & (t < 0.995)
    up = side * np.sign(dx[on].mean() if on.any() else 1) < 0
    T.put(on, ramp, np.where(up & (np.abs(side) > half - 1.2), lit, dark))
    if rib is not None:
        for a, b in zip(x[6:-8], y[6:-8]):
            T.dot(a, b, ramp, rib)


def frond(T, pts, long, step, ramp='fm_lost_leaf', every=2, light=1.4):
    """A fern frond: a rib through pts with leaflets hanging below it and shorter ones above, longest a third of the way along."""
    x, y = spine(pts, 120)
    run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
    for s in range(1, int(run[-1]) + 1):
        i = int(np.searchsorted(run, s))
        t = s / run[-1]
        if s % every == 0 or long > 2:
            k = (1.0 if s % every == 0 else 0.6) * long * np.sin(np.pi * min(1, 0.22 + 0.78 * t)) ** 0.8
            dx = np.sign(x[-1] - x[0])
            for j in range(1, int(round(k)) + 1):
                T.dot(x[i] + dx * 0.45 * j, y[i] + j, ramp, step - 0.5 - 0.25 * j)
            for j in range(1, int(round(0.5 * k)) + 1):
                T.dot(x[i] + dx * 0.6 * j, y[i] - j, ramp, step + 0.3)
    for s in range(0, int(run[-1]) + 1):
        i = int(np.searchsorted(run, s))
        T.dot(x[min(i, 119)], y[min(i, 119)], ramp, step + light)


def canopy(T, domes, ramp, step, seed=3, lift=1.8):
    """A rank of treetops: domes of (x, top row, half width), ragged with tufts, lit on the upper left, dark below."""
    for i, (x, top, half) in enumerate(domes):
        e = top + 0.5 * half * ((XX - x) / half) ** 2 + 1.7 * (vn(XX, 0 * XX, 1.7, seed + i) - 0.5)
        on = (np.abs(XX - x) <= half + 0.6 * vn(YY, 0 * XX, 2.0, seed)) & (YY >= e)
        tuft = vn(XX + 0.4 * YY, YY * 1.3, 2.3, seed + 7 * i)
        deep = (YY - e) / (0.8 * half)
        T.put(on, ramp, whole(step + lift * np.clip(1 - deep, 0, 1) - 0.8 * (XX - x) / half + 2.0 * (tuft - 0.5) - 1.0 * np.clip(deep - 1, 0, 1.5), 1))


def tree_fern(T, x, crown, foot, wide, fronds, step, ramp, long=3):
    """A tree fern: a slender ringed trunk leaning a little, and hand-set arching fronds from one crown: (tip x, tip row, how high it arches)."""
    if wide:
        for y in range(int(crown), foot + 1):
            for i in range(wide):
                T.dot(x + i, y, ramp, step - 1.0 + (0.8 if i == 0 else 0) - (0.8 if (y + i) % 4 == 0 else 0))
    for tx, ty, up in fronds:
        mx, my = (x + tx) / 2 + 0.5, min(crown, ty) - up
        frond(T, [(x + wide / 2, crown), (mx, my), (tx, ty)], long, step, ramp)


def vine(T, x, top, foot, step, sway=0.0, seed=3):
    """A hanging vine: a wandering 1 px stem with single leaves on alternate sides."""
    for y in range(top, foot + 1):
        c = x + 1.1 * np.sin(y / 5.0 + seed) + sway * (y - top) / max(1, foot - top)
        T.dot(c, y, 'fm_lost_leaf', step)
        n = int(17 * _hash(y, 3, seed))
        if n < 5:                         # leaves in unlike bunches, 1 to 3 px long, now one side, now the other
            for i in range(1, 2 + n % 3):
                T.dot(c + (i if n % 2 else -i), y + i // 2, 'fm_lost_leaf', step + 1.2)


# ---- the far plateau

def plateau(T, P, p):
    """The table-topped mountain in the mist: a sheer cliff with hand-set faces, and the fall from its edge."""
    top, foot, left = P['top'], P['foot'], P['edge']
    c = np.interp(YY[:, 0], [r for r, _ in left], [v for _, v in left])[:, None]
    crest = top + np.interp(XX, [a for a, _ in P['crest']], [b for _, b in P['crest']])
    on = (XX >= c) & (YY >= np.round(crest)) & (YY <= foot)
    u = XX - c
    s = np.full((N, N), 5.6)
    for a, b, v in P['faces']:
        s = np.where((u >= a + 0.10 * (YY - top)) & (u < b + 0.10 * (YY - top)), v, s)
    s = s - 0.7 * ((vn(XX, YY * 1.5, 3.0, 4) > 0.70))
    s = s + (9.3 - s) * np.clip((YY - (foot - P['fade'])) / P['fade'], 0, 1) ** 1.2 * 0.75
    T.put(on, 'fm_lost_rock', whole(s, 2))
    T.put(on & (YY <= np.round(crest) + 0.5), 'fm_lost_far', 5.0)
    for i, (dx, a, b, v) in enumerate(P['fall']):
        for y in range(a, b + 1):
            soft = 0.5 * np.sin(2 * np.pi * ((y - p) / 8.0 + 0.4 * i))
            T.dot(P['fall_x'] + dx, y, 'fm_lost_cream', v + soft)
    for x, y, rx, ry in P['spray']:
        T.put(((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 <= 1, 'fm_lost_mist', 9.0)


# far flying reptiles, facing left: beak, crest, two long narrow wings of unlike length
FLYER = {'near': ['a.......aa',
                  'aa....aaa.',
                  '.aaa.aaa..',
                  '..aaaab...',
                  '.b.aaa....',
                  'aaab......'],
         'small': ['a.....aa',
                   'aa..aaa.',
                   '.aaaab..',
                   '.b.aa...',
                   'aab.....'],
         'far': ['.....aa',
                 'a..aab.',
                 '.aaab..',
                 'b.aa...',
                 'aab....']}


# ---- the animal

def tube(T, path, light=0.0, ramp='fm_lost_hide', seed=5):
    """A neck or a tail as one solid: path of (x, row, half width). Light from the upper left, in five flat tones, with soft folds of skin across it."""
    k = len(path)
    t = np.linspace(0, k - 1, 160)
    x, y, r = (curve([(i, q[j]) for i, q in enumerate(path)], t) for j in range(3))
    d = np.hypot(XX[..., None] - x, YY[..., None] - y) / r
    i = d.argmin(-1)
    on = d.min(-1) <= 1.0
    nx, ny = (XX - x[i]) / r[i], (YY - y[i]) / r[i]
    f = -0.80 * nx - 0.50 * ny
    s = np.select([f > 0.72, f > 0.30, f > -0.18, f > -0.62], [7.6, 5.8, 4.6, 3.2], 2.0)
    run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])[i]
    s = s - 0.6 * ((np.mod(run + 1.6 * f + 1.5, 8.0) < 1.0) & (f < 0.1) & (f > -0.6))
    T.put(on, ramp, s + light)
    return on


def back(T, P):
    """The great rounded back behind the trees, lit along its top."""
    e = curve(P['back'], XX)
    on = (YY >= np.round(e)) & (XX >= P['back'][0][0])
    deep = YY - e
    s = np.select([deep < 1.2, deep < 4, deep < 9], [7.4, 5.8, 4.6], 3.2)
    s = s - 1.0 * (vn(XX + 0.5 * YY, YY, 4.0, 8) > 0.66) * (deep > 1.2) - np.clip((XX - P['back'][0][0] - 14) / 14, 0, 1.6)
    T.put(on, 'fm_lost_hide', s)




# heads, facing left: j .. s are steps 0 .. 9 of the hide; e the eye, g and h the leaves in its mouth
HEADS = {
    'level': ['...qrqqp..',
              '.qrrrqqppo',
              'qrrpeqqppo',
              'qrqqqqqppo',
              'nmqqqqppoo',
              '.nmmnppoon',
              '..ppooon..'],
    'down': ['....qrqp..',
             '..qrrrqppo',
             '.qrrpeqppo',
             'qrrqqqqppo',
             'qrqqqqppoo',
             'nmqqnpoon.',
             '.nmmooon..',
             '..ooon....'],
    'reach': ['.qq.......',
              'qrrrqqqp..',
              'qrqpeqqppo',
              'nmqqqqqppo',
              '.nmmqqppoo',
              '..ppnppoon',
              '...pooonn.'],
    'bite': ['.qq.......',
             'grrrqqqp..',
             'hgqpeqqppo',
             'ghhqqqqppo',
             'hgkkmqppoo',
             'gppkknpoon',
             '.pppooon..',
             '...poon...'],
    'chew': ['...qrqqp..',
             '.qrrrqqppo',
             'qrrpeqqppo',
             'qrqqqqqppo',
             'hmqqqqppoo',
             'ghkkkppoon',
             'h.pppooon.',
             '...pooon..'],
    'shut': ['...qrqqp..',
             '.qrrrqqppo',
             'qrrpeqqppo',
             'qrqqqqqppo',
             'hmqqqqppoo',
             'ghmmnppoon',
             '..ppooon..'],
}
# the same head for the face, where the animal stands further off
SMALL = {
    'level': ['..qrqp.', '.rrpeqp', 'rrqqqpo', 'nmmqppo', '.poooo.'],
    'down': ['...qrqp', '.rrpeqp', 'rrqqqpo', 'nqqqpo.', '.mnoo..'],
    'reach': ['.qrqq..', 'rrrpeqp', 'rqqqqpo', 'nmmqppo', '.ppooo.'],
    'bite': ['.qrqq..', 'grrpeqp', 'hgqqqpo', 'gkmmppo', 'h.pkooo', '..poo..'],
    'chew': ['..qrqp.', '.rrpeqp', 'rrqqqpo', 'hmkqppo', 'g.kkpoo', '..pooo.'],
    'shut': ['..qrqp.', '.rrpeqp', 'rrqqqpo', 'hmmqppo', 'gpoooo.'],
}


def ink(light=0.0):
    d = inks('fm_lost_hide', light)
    return dict(d, e=('fm_lost_hide', 0.0), g=('fm_lost_leaf', 7.0), h=('fm_lost_leaf', 4.6))


# explorers, facing right. h H hat, s f skin in shade and light, e eye, k hair, c d shirt, p P pack, t u trousers, b boots, g G field glasses
EXPLORERS = {
    'hat': {                      # one hand holds the hat on
        'duck': ['..hhhs....',
                 '.hhhHHsss.',
                 'HHHkkfef.s',
                 'H.kkkfff.c',
                 '..kkssf.cc',
                 '.pPdccccc.',
                 'ppPcccc...',
                 'ppPdcc....',
                 '.Pttttt...',
                 '.uttuttt..',
                 '.bb..bbb..'],
        'calm': ['..hhhh...',
                 '.hhhhhh..',
                 'HHHHHHHH.',
                 '..kkfef..',
                 '.pkksff..',
                 'ppPdcc...',
                 'ppPccccs.',
                 '.Pttttt..',
                 '.uttuttt.',
                 '.bb..bbb.'],
    },
    'glasses': {                  # looks up through field glasses
        'duck': ['..hhh.....',
                 '.hhhHf.ggG',
                 'HHHkkfggg.',
                 'H.kkkffsc.',
                 '..kkssfcd.',
                 '.pPdcccd..',
                 'ppPcccc...',
                 '.Pttttt...',
                 '.uutttt...',
                 'uubb.bbb..'],
        'calm': ['..hhh....',
                 '.hhhhh...',
                 'HHHHHHHH.',
                 '..kkfef..',
                 '.pkksff..',
                 'ppPdccgG.',
                 'ppPccsg..',
                 '.Pttttt..',
                 '.uutttt..',
                 'uubb.bbb.'],
    },
    'low': {                      # bent low, an arm over the hat
        'duck': ['..hhh....',
                 '.hhhHff..',
                 'HHHkkfef.',
                 'H.kkkfff.',
                 '..kkssf..',
                 '.pPdccc..',
                 'ppPccccd.',
                 '.Ptttt.cs',
                 '.uuttutt.',
                 '.bbb.bbb.'],
        'calm': ['..hhhh...',
                 '.hhhhhh..',
                 'HHHHHHHHH',
                 '..kkfef..',
                 '.pkksff..',
                 'ppPdcccc.',
                 '.Ptttttts',
                 '.uuttuttt',
                 '.bbb.bbb.'],
    },
    'stander': {                  # ducks, hands on one knee, and is the first to stand again
        'duck': ['..hhh....',
                 '.hhhHff..',
                 'HHHkkfef.',
                 'H.kkkfff.',
                 '..kkssf..',
                 '.pPdcc...',
                 'ppPcccc..',
                 'ppPccdcs.',
                 '.tttttt..',
                 '.uuttutt.',
                 '.bbb.bbb.'],
        'half': ['..hhhh...',
                 '.hhhhhh..',
                 'HHHHHHHH.',
                 '..kkfef..',
                 '.kkksff..',
                 '.pPdcc...',
                 'ppPcccc..',
                 'ppPcddcs.',
                 '..tttt...',
                 '..utttt..',
                 '..uu.tt..',
                 '..bbbbbb.'],
        'stand': ['..hhhh...',
                  '.hhhhhh..',
                  'HHHHHHHH.',
                  '..kkfef..',
                  '..kksff..',
                  '.pPdcc...',
                  'ppPcccc..',
                  'ppPcdcc..',
                  '.PPcdcs..',
                  '..tttt...',
                  '..uutt...',
                  '..uu.tt..',
                  '..uu.tt..',
                  '..bbbbbb.'],
    },
}
LOOKS = {
    'hat': dict(h=('fm_lost_cream', 8.0), H=('fm_lost_cream', 5.4), s=('fm_lost_skin', 2.8), f=('fm_lost_skin', 4.0), e=('fm_lost_skin', 0.0), k=('fm_lost_brown', 0.4), c=('fm_lost_blue', 8.0), d=('fm_lost_blue', 6.0),
                p=('fm_lost_rust', 5.0), P=('fm_lost_rust', 3.0), t=('fm_lost_brown', 5.4), u=('fm_lost_brown', 3.4), b=('fm_lost_brown', 1.6)),
    'glasses': dict(h=('fm_lost_leaf', 6.2), H=('fm_lost_leaf', 4.0), s=('fm_lost_skin', 6.4), f=('fm_lost_skin', 8.6), e=('fm_lost_skin', 1.0), k=('fm_lost_rust', 3.4), c=('fm_lost_cream', 8.0), d=('fm_lost_cream', 5.6),
                    p=('fm_lost_brown', 6.0), P=('fm_lost_brown', 3.6), t=('fm_lost_brown', 4.2), u=('fm_lost_brown', 2.4), b=('fm_lost_brown', 1.0), g=('fm_lost_hide', 0.4), G=('fm_lost_mist', 9.0)),
    'low': dict(h=('fm_lost_blue', 3.8), H=('fm_lost_blue', 2.0), s=('fm_lost_skin', 4.6), f=('fm_lost_skin', 6.0), e=('fm_lost_skin', 0.2), k=('fm_lost_brown', 0.2), c=('fm_lost_leaf', 9.2), d=('fm_lost_leaf', 7.4),
                p=('fm_lost_brown', 7.0), P=('fm_lost_brown', 4.6), t=('fm_lost_brown', 5.0), u=('fm_lost_brown', 3.0), b=('fm_lost_brown', 1.6)),
    'stander': dict(h=('fm_lost_brown', 4.6), H=('fm_lost_brown', 2.8), s=('fm_lost_skin', 7.0), f=('fm_lost_skin', 9.0), e=('fm_lost_skin', 1.4), k=('fm_lost_brown', 1.6), c=('fm_lost_rust', 6.0), d=('fm_lost_rust', 4.2),
                    p=('fm_lost_cream', 5.4), P=('fm_lost_cream', 3.4), t=('fm_lost_hide', 4.4), u=('fm_lost_hide', 2.8), b=('fm_lost_brown', 1.2)),
}


# ---- the story, in 32 poses

# the animal's height and head in each pose; a pose not named keeps the last one
NECK_AT = {0: ('up', 'down'), 3: ('tall', 'level'), 4: ('up', 'level'), 5: ('lean', 'reach'), 6: ('bite', 'bite'), 8: ('lean', 'chew'), 9: ('up', 'chew'), 10: ('tall', 'shut'), 12: ('tall', 'chew'), 14: ('tall', 'shut'), 15: ('up', 'level'),
           16: ('s5', 'level'), 17: ('s4', 'level'), 18: ('s3', 'level'), 19: ('s2', 'level'), 20: ('s1', 'level'), 21: None, 26: ('s1', 'level'), 27: ('s2', 'level'), 28: ('s3', 'level'), 29: ('s4', 'level'), 30: ('s5', 'down')}
# how far the fronds at its shoulder are bent aside (0 upright, 1 down, under 0 sprung past)
BENT = {0: 1.0, 18: 0.9, 19: 0.7, 20: 0.4, 21: 0.0, 22: -0.25, 23: 0.0, 24: 0.15, 25: 0.05, 26: 0.35, 27: 0.6, 28: 0.85, 29: 1.0}
STIR = {0: 0, 19: 1, 21: 0, 24: 1, 25: 0, 26: 1}                                  # treetops over the hidden neck lifted by a row
PULL = {0: 0.0, 6: 1.0, 7: 1.4, 8: -0.5, 9: 0.2, 10: 0.0}        # the frond it bites
WHO_AT = {'hat': {0: 'duck', 18: 'calm', 28: 'duck'}, 'glasses': {0: 'duck', 20: 'calm', 27: 'duck'}, 'low': {0: 'duck', 22: 'calm', 29: 'duck'}, 'stander': {0: 'duck', 21: 'half', 22: 'stand', 27: 'half', 28: 'duck'}}


GLIDE = {0: 0, 5: -1, 10: -2, 16: -1, 22: 0, 27: 1, 30: 0}                  # the flyers hang on the wind


def at(table, p):
    """What a table of changes says at pose p."""
    return table[max(k for k in table if k <= p)]


ART_NECK = {                      # control points (x, row, half width) from the shoulders up
    'up': ((52, 50, 12), (42, 38, 8.8), (34, 27, 5.8), (30.5, 18, 4.5), (28.5, 11.5, 3.9)),
    'tall': ((52, 50, 12), (43, 38, 8.8), (36, 27, 5.8), (33, 18, 4.5), (30.5, 10.5, 3.9)),
    'lean': ((52, 50, 12), (41, 38, 8.8), (33, 28, 5.8), (28, 20, 4.5), (25, 14.5, 3.9)),
    'bite': ((52, 50, 12), (40, 38, 8.8), (31, 29, 5.8), (25.5, 22, 4.5), (22, 17.5, 3.9)),
    's5': ((52, 50, 12), (42, 39, 8.8), (34.5, 30, 5.8), (31, 22, 4.5), (29, 15.5, 3.9)),
    's4': ((52, 50, 12), (43, 41, 8.8), (35.5, 33, 5.8), (32, 26, 4.5), (30, 20, 3.9)),
    's3': ((52, 50, 12), (43, 43, 8.8), (36, 37, 5.8), (32.5, 31, 4.5), (30.5, 25.5, 3.9)),
    's2': ((52, 50, 12), (44, 46, 8.4), (37, 41, 5.6), (33.5, 36, 4.5), (31, 31.5, 3.9)),
    's1': ((52, 50, 12), (44, 48, 8.0), (38, 46, 5.4), (34.5, 43, 4.5), (32, 39, 3.9)),
}


def smaller(necks, to, by, thin):
    """The same necks for the face: seen from further off, the shoulders at `to`."""
    return {k: tuple((to[0] + by * (x - 52), to[1] + by * (y - 50), thin * r) for x, y, r in v) for k, v in necks.items()}


PLAN = {
    True: dict(
        sky=((0, 2.6), (8, 3.6), (18, 5.0), (30, 6.6), (44, 7.4)), sun=(10, 24, 24, 1.3, 0.9),
        plateau=dict(top=13, foot=36, edge=((13, 47), (16, 46), (20, 47), (27, 45), (36, 42)), crest=((46, 1.6), (49, 0), (55, 0.4), (57, 1), (63, 0.2)), fade=13,
                     faces=((0, 2, 7.4), (2, 5, 5.8), (5, 7, 4.2), (7, 11, 5.6), (11, 13, 3.8), (13, 20, 5.4)), fall_x=52,
                     fall=((0, 14, 32, 9.0), (1, 15, 33, 7.6), (-1, 25, 33, 6.8)), spray=((53, 33, 4, 1.6), (49, 35, 5, 2))),
        flyers=((40, 4, 'near'), (47, 9, 'far')),
        mist_trees=((3, 33, 8), (14, 35, 7), (25, 34, 7), (44, 36, 8)), far_trees=((-1, 38, 8), (10, 40, 8), (36, 43, 9), (22, 41, 8)),
        back=((40, 42), (45, 37), (51, 33), (57, 32), (64, 34.4)), neck=ART_NECK, heads=HEADS, hang=(-8, 3),
        food=(4, 25, 50, 2, ((-5, 24, 4), (-3, 33, 3), (12, 32, 4), (-5, 18, 5), (12, 21, 5)), (15, 22, 4), 4.0),
        near_trees=((0, 45, 8), (12, 46, 7), (25, 45, 7), (40, 43, 8), (52, 41, 8), (63, 42, 7), (33, 44, 6)), stirred=(2, 3),
        parted=(38, 50, ((24, 44, 7), (28, 40, 6), (33, 38, 4), (42, 37, 4), (46, 41, 6), (51, 46, 6)), ((24, 47, 4), (26, 43, 4), (32, 42, 4), (44, 42, 4), (48, 44, 4), (53, 48, 4))),
        ground=52, hidden=(), shade=1.4, pale=4.2, dim=1.6, people=(('hat', 7, 59, False), ('glasses', 18, 58, False), ('low', 30, 60, True), ('stander', 41, 58, True)),
        leaves=(([(64, 50), (57, 45), (48, 47)], 3.4, 2.2, 0.8, 4.2), ([(65, 56), (58, 51), (50, 55)], 3.2, 1.6, 0.5, 3.4), ([(52, 66), (54, 60), (50, 56)], 2.4, 2.4, 1.0, 4.0), ([(60, 66), (61, 59), (56, 57)], 2.6, 1.2, 0.4, 3.0),
                ([(-2, 60), (2, 54), (8, 53)], 2.6, 2.0, 0.8, 3.8), ([(0, 66), (4, 61), (11, 62)], 2.6, 1.4, 0.5, 3.2), ([(14, 67), (18, 62), (25, 62)], 2.2, 1.8, 0.8, 3.4), ([(44, 67), (39, 62), (32, 63)], 2.2, 1.6, 0.6, 3.2)),
        fronds=(([(-2, 3), (6, 0), (17, 6)], 4, 1.4), ([(-2, 8), (4, 7), (9, 14)], 3, 1.0), ([(66, 1), (60, -1), (50, 3)], 3, 1.2), ([(66, 6), (62, 5), (57, 11)], 3, 0.8)),
        vines=((61, 0, 30, 1.6, 1), (57, 0, 13, 2.2, 2), (1, 0, 34, 1.4, 4))),
    False: dict(
        sky=((0, 4.1), (14, 4.2), (24, 4.6), (30, 4.8), (40, 5.2)), sun=(12, 38, 18, 1.0, 0.5),
        plateau=dict(top=30, foot=44, edge=((30, 48), (34, 47), (40, 47), (44, 45)), crest=((47, 1.4), (49, 0), (55, 0.4), (63, 0)), fade=9,
                     faces=((0, 2, 6.6), (2, 5, 5.0), (5, 7, 3.6), (7, 11, 4.8), (11, 20, 3.8)), fall_x=53,
                     fall=((0, 31, 41, 9.0), (1, 32, 41, 7.6), (-1, 37, 41, 6.8)), spray=((54, 42, 3, 1.2),)),
        flyers=((16, 29, 'small'), (57, 23, 'far')),
        mist_trees=((3, 41, 7), (14, 43, 7), (25, 42, 6), (44, 44, 7)), far_trees=((-1, 45, 7), (10, 47, 7), (36, 48, 9), (22, 47, 7)),
        back=((42, 50), (46, 46), (51, 43.4), (56, 43), (64, 45)), neck=smaller(ART_NECK, (48, 57), 0.63, 0.68), heads=SMALL, hang=(-6, 2),
        food=(5, 38, 56, 2, ((-4, 37, 3), (-2, 44, 2), (13, 43, 3), (-3, 33, 4)), (15, 36, 2), 4.0),
        near_trees=((0, 51, 7), (12, 52, 7), (25, 51, 7), (38, 50, 7), (50, 48, 8), (62, 49, 7)), stirred=(2, 3),
        parted=(37, 55, ((27, 50, 5), (30, 47, 4), (34, 45, 3), (41, 44, 3), (44, 47, 4), (48, 51, 4)), ((26, 52, 3), (28, 49, 3), (32, 48, 3), (43, 48, 3), (46, 50, 3), (49, 53, 3))),
        ground=56, hidden=('s1',), shade=0.6, pale=2.6, dim=2.6, people=(('hat', 7, 61, False), ('glasses', 18, 60, False), ('low', 30, 62, True), ('stander', 41, 60, True)),
        leaves=(([(65, 54), (58, 48), (50, 51)], 3.2, 2.2, 0.8, 4.2), ([(65, 60), (59, 55), (52, 58)], 2.8, 1.6, 0.5, 3.4), ([(58, 67), (59, 62), (54, 60)], 2.4, 1.2, 0.4, 3.0),
                ([(-2, 61), (2, 56), (8, 56)], 2.4, 2.0, 0.8, 3.8), ([(0, 67), (4, 63), (11, 64)], 2.2, 1.4, 0.5, 3.2), ([(15, 68), (19, 64), (27, 64)], 2.0, 1.6, 0.6, 3.2), ([(46, 69), (41, 64), (33, 65)], 2.0, 1.6, 0.6, 3.2)),
        fronds=(([(-2, 2), (3, 1), (8, 9)], 3, 1.4), ([(-2, 9), (2, 9), (6, 18)], 3, 1.0), ([(66, 1), (60, 0), (56, 8)], 3, 1.2), ([(66, 9), (62, 8), (59, 17)], 2, 0.8)),
        vines=((62, 0, 20, 1.6, 1), (1, 0, 40, 1.4, 4))),
}


def animal(T, P, p):
    now = at(NECK_AT, p)
    back(T, P)
    if now and now[0] not in P['hidden']:
        path = P['neck'][now[0]]
        tube(T, path)
        x, y, _ = path[-1]
        T.sprite(P['heads'][now[1]], int(round(x)) + P['hang'][0], int(round(y)) + P['hang'][1], ink())


def mixed(a, b, t):
    return tuple(tuple(u + t * (v - u) for u, v in zip(q, r)) for q, r in zip(a, b))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['sun'], 'fm_lost_mist')
    T.step = T.step - P['dim'] * ease((np.hypot((XX - 31.5) / 32, (YY - 34) / 36) - 0.72) / 0.6)           # the corners a little darker, as in an old print
    plateau(T, P['plateau'], p)
    for i, (x, y, kind) in enumerate(P['flyers']):
        T.sprite(FLYER[kind], x + at(GLIDE, (p + 11 * i) % BEATS), y + 3, dict(a=('fm_lost_rock', 0.0), b=('fm_lost_rock', 1.8)))
    canopy(T, P['mist_trees'], 'fm_lost_mist', P['pale'], 4, 1.2)
    canopy(T, P['far_trees'], 'fm_lost_far', P['pale'] + 0.4, 6, 1.4)
    x, crown, foot, wide, fronds, bitten, step = P['food']
    pull = at(PULL, p)
    tree_fern(T, x, crown, foot, wide, fronds + ((bitten[0] + pull, bitten[1] - 0.8 * pull, bitten[2]),), step, 'fm_lost_far')
    animal(T, P, p)
    up = at(STIR, p)
    T.put((YY >= P['ground'] - 5) & (XX < 46), 'fm_lost_far', 1.4)
    canopy(T, tuple((x, y - (up if i in P['stirred'] else 0), h) for i, (x, y, h) in enumerate(P['near_trees'])), 'fm_lost_far', P['shade'], 9, 1.8)
    x, crown, a, b = P['parted']
    tree_fern(T, x, crown, 0, 0, mixed(a, b, at(BENT, p)), 2.6, 'fm_lost_far')
    T.put(YY >= P['ground'] + 0.8 * vn(XX, 0 * XX, 6, 2), 'fm_lost_far', whole(2.8 + P['shade'] + 1.6 * (vn(XX / 1.6, YY * 1.6, 2.2, 6) - 0.5), 1))
    for who, x, foot, flip in P['people']:
        T.sprite(EXPLORERS[who][at(WHO_AT[who], p)], x, foot, LOOKS[who], flip=flip)
    for pts, half, lit, dark, rib in P['leaves']:
        leaf(T, pts, half, lit, dark, rib)
    for q in P['vines']:
        vine(T, *q[:4], seed=q[4])
    for pts, long, step in P['fronds']:
        frond(T, pts, long, step)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'jungle')


if __name__ == '__main__':
    skies = {'mist': [(y, pk.shade('fm_lost_mist', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
