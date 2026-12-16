"""riding-mountain-bison: bison graze a clearing below the wooded escarpment at Riding Mountain while a thunderhead turns pink, for the Manitoba series on a 64x64 LED panel.

The picture. One towering cumulonimbus stands far off over a long, level wooded ridge: about ten large unlike heads, each shaded round its own sunlit brow at the upper left, a spreading top drawn out to the right and a
flat dark base over a strip of peach sky. In the golden-green clearing below are four bison with long evening shadows: a bull grazing, a cow standing, her calf, and one lying down. Three white aspens stand at the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A deeper pink climbs the cloud head by head, holds and goes back; two gusts shake the aspen leaves, a few pixels a step; the bull lifts its
head, shakes it twice and grazes again; the calf walks to its mother and back; a cowbird hops four columns and returns.

The face. The cloud climbs the right side column and runs out below the date, so the text has plain storm-blue sky and the series' light pair. Nothing at x 10-54 above row 28 changes: there the deeper pink fades out.

Helpers of its own: lobe and thunderhead (the cloud), blush (how pink each head is, two ramps equally bright), escarpment, meadow, shadow, aspen with shimmer, bison."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'riding-mountain-bison'
FRAMES, SPEED = 48, 200
META = {"title": "Riding Mountain", "category": "nature",
        "description": "Bison graze a clearing below the wooded escarpment at Riding Mountain in Manitoba, aspen leaves shake in the wind and a huge thunderhead turns pink in the evening sun. "
                       "#manitoba #bison #pixelart"}
# the series' light pair, for storm, dusk and night: a clock in warm white and a date in canola yellow
TEXT = ('#FFF9E2', '#FFDC5E')

# Ramps: shadow .. full light, 11 steps (0-10). The first six are the series' own (canola_horizon.py), the mb_riding_ ones belong to this picture.
pk.register_ramps({
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # thunderhead in low sun: blue violet (0-2), lilac (3-4), rose (5), coral (6-7), peach (8), cream (9-10)
    'mb_riding_cloud': pk.make_ramp(['#2A3078', '#5450A0', '#9072B4', '#D888A4', '#FFA08C', '#FFC8A2', '#FFE9CA']),
    # the same cloud when the pink has deepened, tone for tone as bright: violet (0-2), orchid (3-4), deep rose (5), hot pink (6-7), pink (8), shell (9-10)
    'mb_riding_rose': pk.make_ramp(['#2C2E7A', '#604CA8', '#A866BC', '#EE7CB0', '#FF94AE', '#FFBCC0', '#FFE2DC']),
    # evening sky: storm blue (0-2), periwinkle (3-4), lilac (5-6), rose (7-8), peach gold (9-10)
    'mb_riding_sky': pk.make_ramp(['#1C3880', '#2C529E', '#5078C0', '#9C9CD4', '#E8ACC0', '#FFD09C']),
    # evening grass: blue shade (0-1), deep green (2-3), leaf green (4-5), golden green (6-7), gold (8-10)
    'mb_riding_grass': pk.make_ramp(['#14385C', '#1A6258', '#34904E', '#74B846', '#CCDC50', '#FFF09A']),
})
FINE = ('mb_storm', 'mb_riding_sky')          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def sky(T, stops, glow=None, ramp='mb_storm'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the thunderhead

def lobe(T, own, i, x, y, a, b, step, base, seed=0):
    """One head of the cloud, shaded as its own ball round its sunlit brow at the upper left, in five flat tones; its edge is a little knobbed. own records which head each pixel belongs to."""
    u, v = (XX - x) / a, (YY - y) / b
    turn = np.arctan2(v, u)
    d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed) - 0.05 * np.sin(9 * turn + 2.9 * i)
    face = np.hypot(u + 0.42, v + 0.60)
    tone = np.select([face < 0.48, face < 0.82, face < 1.12, face < 1.42], [2.0, 1.0, -0.5, -2.0], -2.0 if x < 40 else -3.5)          # no deep clefts on the sunny side: short dark ones make it a brain
    on = (d < 1) & (YY <= base)
    T.put(on, 'mb_riding_cloud', whole(np.clip(step + tone, 0.5, 9.5), 2))
    own[on] = i


def thunderhead(T, P):
    """The whole cloud: a spreading top drawn out to the right, heads painted far to near, and a flat dark base. Returns the head each pixel belongs to (0 the spreading top, -1 none)."""
    own = np.full((N, N), -1)
    top, under = (np.interp(XX, *zip(*P[k])) for k in ('top', 'under'))
    on = (YY >= np.round(top)) & (YY <= np.round(under)) & (XX >= P['top'][0][0])
    share = (YY - top) / np.maximum(under - top, 1)
    streak = 0.22 * (vn(XX / 9.0, YY * 1.1 + XX * 0.12, 1.0, 5) - 0.5)
    T.put(on, 'mb_riding_cloud', np.select([share + streak < 0.22, share + streak < 0.5, share + streak < 0.8], [8.0, 6.5, 5.0], 3.5) - 1.0 * (XX > P['fade']))
    own[on] = 0
    for i, (x, y, a, b, s) in enumerate(P['lobes'], 1):
        lobe(T, own, i, x, y, a, b, s, P['base'])
    left = int(np.nonzero((own > 0).any(0))[0][0])                         # the flat dark base: the last rows of every column fall into shade, its end ragged
    for x in range(left + 2, N):
        first = P['base'] - 2 - int(round(2.2 * float(vn(x, 0.0, 7.0, 12))))
        for y in range(first, P['base'] + 1):
            if x < left + 2 + 3 * (y - first):
                if own[y, x] > 0:
                    T.step[y, x] = max(2.0, 5.5 - 0.8 * (y - first))
                continue
            own[y, x] = own[y, x] if own[y, x] > 0 else own[first - 1, x]
            T.dot(x, y, 'mb_riding_cloud', (3.0 if x < 46 else 2.5) if y == first else 1.8 if y < P['base'] - (vn(x, 1.0, 9.0, 14) > 0.5) else 1.0)
    return own


# ---- escarpment, clearing

def escarpment(T, P):
    """The long level wooded ridge, with a band of paler aspens at its foot. Behind the near trunks at the left the band has no bright rim, which would cross them."""
    crest = np.round(np.interp(XX, *zip(*P['crest'])) + 1.2 * (vn(XX, 0 * XX, 11.0, 8) - 0.5))
    on = (YY >= crest) & (YY <= P['foot'])
    woods = vn(XX - 0.8 * YY, YY * 1.5, 4.0, 21)
    T.put(on, 'mb_spruce', whole(np.select([YY == crest], [5.6], 2.6 + 2.0 * (woods > 0.58) - 0.8 * (woods < 0.3)), 2))
    band = P['foot'] - np.round(1.3 + 2.2 * vn(XX, 0 * XX, 4.2, 31))
    on = (YY >= band) & (YY <= P['foot'])
    lit = vn(XX + YY, YY * 1.3, 2.6, 33)
    T.put(on, 'mb_aspen', whole(np.where((YY == band) & (XX > 18), 6.0, 4.0) + 0.8 * (lit > 0.6) * (XX > 18) - 1.4 * (YY == P['foot']), 2))


def meadow(T, P):
    """Evening grass in long low swells, golden where the sun rakes it, deeper green toward us."""
    q = YY - P['foot']
    on = q > 0
    deep = np.clip(q / (N - P['foot']), 0, 1)
    swell = vn(XX * 0.5 + 0.6 * YY, YY * 1.25, 5.0, 41) + 0.45 * (vn(XX * 0.8 - 1.4 * YY, YY * 2.0, 4.0, 43) - 0.5)
    T.put(on, 'mb_riding_grass', whole(np.clip(7.4 - 2.4 * deep ** 1.4 + 2.6 * (swell - 0.5), 3.5, 8.0), 1))


def shadow(T, x0, x1, row, deep=1, steps=2.4):
    """A long evening shadow on the grass, from the hooves away to the right, one or two rows deep and thin at its end."""
    for x in range(x0, x1 + 1):
        for j in range(deep + 1):
            if 0 <= x < N and 0 <= row - j < N and (x - x0) > 2 * j - 1 and x1 - x >= 3 * j - 1 and T.names[int(T.name[row - j, x])] == 'mb_riding_grass':
                T.step[row - j, x] = max(1.5, T.step[row - j, x] - steps)


# ---- aspens

def aspen(T, trunk, leaves, p, seed, still, shows=()):
    """One aspen: trunk of (row, column, width) points from the foot up, joined; leaves: clumps of (column, row, radius across, radius up), far ones first. still: pixels whose leaves never move."""
    ys, xs, ws = (np.array([t[i] for t in trunk], float) for i in range(3))
    for y in range(int(ys[-1]), int(ys[0]) + 1):
        x, w = int(round(np.interp(y, ys[::-1], xs[::-1]))), int(round(np.interp(y, ys[::-1], ws[::-1])))
        for i in range(w):
            T.dot(x + i, y, 'mb_white', 8.0 if i == 0 else 3.4 if i == w - 1 else 6.5)
        if _hash(float(y), 3.0, seed) < 0.20:
            side = int(_hash(float(y), 5.0, seed) < 0.5) if w > 1 else 0
            T.dot(x + side * (w - 1), y, 'mb_bison', 1.6)
    x0, x1 = min(c[0] - c[2] for c in leaves), max(c[0] + c[2] for c in leaves)
    for k, (x, y, a, b) in enumerate(leaves):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.55 * (_hash(XX, YY, seed + k) - 0.5) * (np.hypot(u, v) > 0.45)
        on = d < 1
        form = 6.6 - 3.0 * np.clip((XX - x0) / (x1 - x0), 0, 1) - 1.2 * u - 1.3 * v + 2.2 * (_hash(XX, YY, seed + 60 + k) - 0.5)
        T.put(on, 'mb_aspen', whole(np.clip(form + shimmer(p, seed) * ~still, 1.5, 8.5), 1))
    for y0, y1 in shows:                                     # the pale stem and a limb show between the leaves
        for y in range(y0, y1 + 1):
            x = int(round(np.interp(y, ys[::-1], xs[::-1])))
            T.dot(x, y, 'mb_white', 7.5 if y % 5 else 6.0)


def shimmer(p, seed):
    """The steps a gust adds to the aspen leaves at pose p: two gusts a loop, each turning its own few leaves for two poses, from left to right and from the top down."""
    out = np.zeros((N, N))
    for start, lot in ((4, 0), (18, 1)):
        pick = _hash(XX, YY, 7 * lot + 90)
        t = p - start - np.floor(7 * _hash(XX, YY, 7 * lot + 91) + XX / 6.0)
        out += np.where((pick < 0.34) & (t >= 0) & (t < 3), np.where(pick < 0.2, 1.6, -1.4), 0)
    return out


# ---- bison. Letters j to s are steps 0 to 9 of mb_bison; H a dull horn

BULL = ['......onn....',
        '....oonnmm...',
        '...ponnnmmm..',
        '.qpponnnmmml.',
        'rqpppoonnmmm.',
        'qqpppoonnmml.',
        'oppppoonnmml.',
        'o.oo..nnmml..',
        'n.n...nmml...',
        'n..m..m.l....',
        'm..l..m.l....']
BULL_HEADS = {'graze': (9, 4, ['.mmH.', 'mllkH', 'mlkkk', 'llkkk', '.lkkk', '..kk.']),
              'half': (10, 2, ['mmH.', 'mlkH', 'mlkkk', 'llkkk', 'mlkkk', '.lkk.', '..k..']),
              'left': (10, 1, ['mHm.', 'mlkk', 'mlkkk', 'mllkk', 'mlkkk', '.lkk.', '..kk.']),
              'up': (10, 0, ['.mmH.', 'mllkH', 'mlkkkk', 'mllkkk', 'mlkk..', '.lkk..', '..k...'])}
COW = ['....onm...',
       '..qponnm..',
       'rqppoonnm.',
       'qqppoonmm.',
       'opppoonmm.',
       'o.oo.nml..',
       'n.n..nm...',
       'm..m.m.l..']
COW_HEADS = {'stand': (7, 1, ['.mH.', 'mlkH', 'mlkkk', 'lkkk.', '.kk..', '.k...'])}
LYING = ['..........mH..',
         '....oon..mllkH',
         '..qponnmmmlkkk',
         'rqpponnnmmlkkk',
         'qqpponnnmm.kk.',
         'pqpponnnmm.k..',
         '.ommnnm.ppoonn']
CALF = {'stand': ['.....o.', 'qrqrrqo', 'rqqqqpm', 'pqqpp..', 'p.o.p..', 'o.n.o..'],
        'walk': ['.....o.', 'qrqrrqo', 'rqqqqpm', 'pqqpp..', '.po.po.', 'o..n.n.'],
        'turn': ['..o...', '.qrqo..', '.rqqm..', '.pqq...', '.p.o...', '.o.n...']}


def bison(T, kind, x, foot, pose='graze', flip=False, light=0.0):
    """A bison with its lowest hooves on row foot; x: the leftmost column of its body. Drawn facing right."""
    ink = inks('mb_bison', H=('mb_bison', 6.4))
    body, heads = dict(bull=(BULL, BULL_HEADS), cow=(COW, COW_HEADS), lying=(LYING, {}), calf=(CALF.get(pose), {}))[kind]
    rows = [list(r) + ['.'] * 6 for r in body]
    if heads:
        hx, hy, head = heads[pose]
        while len(rows) < hy + len(head):
            rows.append(['.'] * len(rows[0]))
        for j, r in enumerate(head):
            for i, ch in enumerate(r):
                if ch != '.':
                    rows[hy + j][hx + i] = ch
    wide = max(i for r in rows for i, ch in enumerate(r) if ch != '.') + 1
    T.sprite([''.join(r[:wide]) for r in rows], x, foot + len(rows) - len(body), ink, flip=flip, light=light - 0.7 * (kind == 'calf'))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (14, 2.0), (26, 4.0), (34, 7.0), (39, 9.5)],
        top=[(18, 7), (24, 3), (32, 1), (48, 0), (64, 2)], under=[(18, 10), (30, 20), (44, 19), (52, 12), (64, 6)], fade=50,
        lobes=[(39, 10, 10, 8, 6.4), (28, 9, 10, 7, 7.2), (21, 16, 8, 6, 6.8), (46, 20, 8, 7, 4.4), (35, 20, 11, 9, 6.0), (16, 24, 9, 7, 6.4), (51, 29, 10, 6, 3.8), (27, 29, 11, 8, 5.4), (41, 31, 10, 7, 4.2), (12, 31, 8, 5, 5.2), (60, 32, 7, 4, 3.6)],
        base=35, crest=[(0, 39), (20, 38), (44, 39), (63, 41)], foot=46,
        aspens=[dict(trunk=[(57, 7, 1), (36, 7, 1), (28, 8, 1)], leaves=[(8, 26, 3.4, 4), (9, 31, 3.6, 3)], seed=5),
                dict(trunk=[(63, 13, 2), (50, 12, 2), (38, 13, 1), (28, 14, 1)], leaves=[(14, 28, 3.6, 4.4), (11, 33, 3.6, 3.4), (15.5, 36, 3.8, 4), (12, 40, 3.6, 2.6)], seed=3, shows=((31, 34), (37, 41))),
                dict(trunk=[(66, 2, 3), (52, 3, 3), (40, 4, 2), (24, 3, 1)], leaves=[(4, 20, 3.6, 4), (1, 25, 4.4, 4), (6, 28, 4, 4), (0, 32, 4.4, 4), (5, 36, 4.4, 3.4)], seed=9, shows=((22, 25), (30, 33), (37, 40)))],
        bison=[('cow', 37, 49, 'stand', False), ('lying', 18, 55, '', False), ('bull', 46, 63, 'graze', True)], calf=(53, 49), bird=(34, 60), tufts=[(19, 62), (27, 60), (38, 64), (37, 56)], still=False),
    False: dict(
        sky=[(0, 0.75), (14, 1.5), (24, 2.0), (30, 4.0), (36, 7.0), (41, 9.5)],
        top=[(48, 7), (51, 3), (56, 1), (64, 0)], under=[(48, 8), (52, 14), (64, 12)], fade=60,
        lobes=[(58, 8, 8.4, 6, 7.2), (63, 16, 8, 7, 5.0), (55, 16, 9, 7, 6.8), (61, 25, 10, 7, 4.8), (54, 25, 8.6, 7, 6.6), (46, 29.6, 7, 4.8, 6.4), (36, 31.6, 8, 4.6, 6.2), (55, 34, 11, 6, 4.6), (25, 34, 8, 3.6, 5.6), (42, 35, 10, 4.5, 4.6)],
        base=37, crest=[(0, 42), (20, 41), (44, 42), (63, 43)], foot=48,
        aspens=[dict(trunk=[(59, 7, 1), (40, 7, 1), (33, 8, 1)], leaves=[(8, 31, 3, 3.4), (9, 35, 3, 2.6)], seed=5),
                dict(trunk=[(64, 13, 2), (52, 12, 2), (42, 13, 1), (34, 14, 1)], leaves=[(14, 33, 3.2, 3.6), (11, 37, 3.2, 3), (15, 40, 3.4, 3.2)], seed=3, shows=((36, 38), (42, 43))),
                dict(trunk=[(66, 2, 3), (54, 3, 2), (42, 4, 2), (28, 3, 1)], leaves=[(4, 24, 3.4, 3.6), (1, 28, 4, 3.8), (6, 31, 3.8, 3.6), (0, 35, 4.2, 3.6), (5, 38, 4, 3)], seed=9, shows=((26, 28), (33, 35), (40, 41)))],
        bison=[('cow', 37, 50, 'stand', False), ('lying', 18, 56, '', False), ('bull', 46, 63, 'graze', True)], calf=(53, 50), bird=(34, 61), tufts=[(19, 63), (27, 61), (37, 57)], still=True),
}


# the bull at each pose: it lifts its head, shakes it twice and grazes again; the rest of the loop it grazes
NOD = {10: 'half', 11: 'up', 12: 'up', 13: 'left', 14: 'left', 15: 'up', 16: 'up', 17: 'left', 18: 'left', 19: 'up', 20: 'up', 21: 'half'}
# the calf from a pose on: (pose, columns nearer its mother, drawing, facing left)
CALF_WAY = [(0, 0, 'stand', True), (5, 1, 'walk', True), (7, 3, 'walk', True), (9, 4, 'stand', True), (19, 4, 'turn', False), (20, 4, 'stand', False), (21, 3, 'walk', False), (23, 1, 'walk', False), (25, 0, 'stand', False), (28, 0, 'turn', False), (29, 0, 'stand', True)]
# the cowbird, hopping out and back: (pose, columns, rows up, facing left)
HOPS = [(0, 0, 0, False), (3, 1, 1, False), (4, 2, 0, False), (12, 3, 1, False), (13, 4, 0, False), (22, 3, 1, True), (23, 2, 0, True), (27, 1, 1, True), (28, 0, 0, True), (30, 0, 0, False)]


def at(table, p):
    """The last row of a table of poses that has begun at pose p."""
    return [row for row in table if row[0] <= p][-1]


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='mb_riding_sky')
    own = thunderhead(T, P)
    escarpment(T, P)
    meadow(T, P)
    for x, y in P['tufts']:                                   # tufts of longer grass near us
        for i, (up, step) in enumerate(((1, 5.0), (3, 8.0), (2, 6.0), (2, 4.0))):
            for j in range(up):
                T.dot(x + i, y - j, 'mb_riding_grass', step - 2.2 * (j == 0))
    for a in P['aspens']:
        foot, x, w = a['trunk'][0]
        if foot < N:
            shadow(T, x + w, x + w + 8, foot, 0, 1.6)
    _, near, pose, left = at(CALF_WAY, p)
    cx, cy = P['calf']
    herd = P['bison'] + [('calf', cx - near, cy, pose, left)]
    for k, x, y, q, f in herd:
        w, long = dict(bull=(14, 10), cow=(11, 8), lying=(13, 5), calf=(7, 4))[k]
        shadow(T, x + 2, x + w + long, y)
    for k, x, y, q, f in sorted(herd, key=lambda h: h[2]):
        bison(T, k, x, y, NOD.get(p, 'graze') if k == 'bull' else q, f)
    _, dx, up, left = at(HOPS, p)
    bx, by = P['bird']
    T.sprite(['.kn', 'kk.'], bx + dx, by - up, inks('mb_bison'), flip=left)
    still = np.array([[P['still'] and pk.paint_kit.near_calm(x, y) for x in range(N)] for y in range(N)], bool)
    for a in P['aspens']:
        aspen(T, a['trunk'], a['leaves'], p, a['seed'], still, a.get('shows', ()))
    return T, own


def blush(P, p):
    """How deep the pink is in each head of the cloud at pose p, 0 to 1: it climbs from the lowest head to the spreading top, holds, and goes back the same way round."""
    low = P['base']
    rows = [4.0] + [l[1] for l in P['lobes']]
    out = []
    for y in rows:
        late = np.clip((low - y) / (low - 4.0), 0, 1)
        out.append(0.4 + 0.6 * float(ease((p - 1 - 10 * late) / 5.0) * (1 - ease((p - 18 - 7 * late) / 6.0))))
    return np.round(np.array(out + [0.4]) * 10) / 10


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    P = PLAN[art]
    T, own = scene(art, p)
    T.lay(im)
    cloud = (T.step >= 0) & (T.name == T.index('mb_riding_cloud'))
    w = blush(P, p)[own] * cloud
    if P['still']:                                            # on the face the change fades out before it reaches the clock's ground
        w = 0.4 * cloud + (w - 0.4) * cloud * np.clip(np.maximum((XX - 54) / 4.0, (YY - 27) / 3.0), 0, 1)
    rose = colours('mb_riding_rose', whole(T.step, 2))
    return im * (1 - w[..., None]) + rose * w[..., None]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    skies = {'storm': [(y, pk.shade('mb_riding_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
