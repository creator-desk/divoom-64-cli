"""moose-willow-pond: a moose cow and her calf wade a still pond in a pink evening, one of the Wyoming series on a 64x64 LED panel.

The picture. A still pond fills the lower half and mirrors a pink evening sky. A dark moose cow stands knee-deep in it, with a high shoulder, a long drooping nose and big ears, and no antlers; her russet calf
stands close behind her. On the far side lies a beaver lodge, a low shaggy dome of pale sticks. Round the pond grow rounded green and gold willows before a dark belt of spruce, and beyond them lies a low, calm
range in blue-violet with the last rose light on one summit.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cow, a water plant hanging from her mouth, chews; the calf takes two steps toward her; a beaver swims in from the right,
its V widening behind it; the cow lowers her nose into the water, and rings spread; the calf lifts its head to watch the beaver and steps back; the beaver slips under beside its lodge; the cow lifts her nose
with a dripping plant.

The face. The same picture with the land lower, and open evening sky behind the clock. Nothing at x 10-54 above row 28 changes.

New here: COW and CALF in their poses, hill (a low calm mountain from a skyline and hand-laid folds), shore, lodge, rings (open arcs that spread), beaver and wake, turned (an animal's dim reflection)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'moose-willow-pond'
FRAMES, SPEED = 48, 200
META = {"title": "Moose Pond", "category": "nature",
        "description": "A moose and her calf wade a willow pond in Wyoming on a pink evening, rings spreading round them, while a beaver swims home to its lodge. "
                       "#wyoming #moose #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')
SAFE_EVENING = 2.4                    # the lowest step of wy_evening that is safe behind TEXT

# The series' ramps used here, and the pond's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), rose (6-7), apricot (8), gold (9-10)
    'wy_evening': pk.make_ramp(['#5470CC', '#8488DE', '#B898DA', '#F0A2BC', '#FFBE96', '#FFE0A0']),
    # the same rock at first or last light: blue shade (0-3), mauve (4-5), rose (6), pink (7-8), peach (9-10)
    'wy_alpenglow': pk.make_ramp(['#20305C', '#465E90', '#7C7CB2', '#D8789E', '#FF9E94', '#FFDCBE']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # willow, aspen, reeds: teal shade (0-2), leaf green (3-4), willow (5-6), yellow green (7-8), sunlit (9-10)
    'wy_willow': pk.make_ramp(['#123A56', '#1E6A64', '#4A9C5C', '#8CC458', '#CCE26C', '#FFF6B4']),
    # river and lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), lilac rose (6-7), peach (8), gold shine (9-10)
    'wy_water_evening': pk.make_ramp(['#203C88', '#3E62B8', '#7886D6', '#C498D2', '#FFB2AA', '#FFE6AC']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # the moose cow's coat: ink brown (0-1), dark brown (2-3), mauve brown (4-5), grey brown (6-7), pale (8-10)
    'wy_pond_moose': pk.make_ramp(['#1A1030', '#442636', '#643E48', '#8A6058', '#B8927E', '#E8C8A8']),
    # the calf's coat: ink brown (0-1), dark russet (2-3), russet (4-5), red gold (6-7), buff (8-10)
    'wy_pond_calf': pk.make_ramp(['#1E143A', '#5A2C3C', '#9A5038', '#C87C4C', '#EAAC74', '#FFDCB0']),
    # the pond under the pink sky: deep blue-violet (0-2), violet (3-4), orchid (5-6), rose pink (7-8), pale rose to cream (9-10)
    'wy_pond_water': pk.make_ramp(['#2C3C80', '#5A5CAE', '#9078C8', '#D690C0', '#FFB2BA', '#FFE6D0']),
})
FINE = ('wy_evening', 'wy_pond_water')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_pines(T, line, tall=2.4, step=2.4, seed=1, light=0.0):
    """A far belt of pines: line, its foot as (column, row) points; a closed dark band with a soft uneven top, never single tips."""
    foot = np.round(np.interp(XX, *zip(*line)))
    top = foot - np.round(tall * (0.65 + 0.75 * vn(XX, 0 * XX, 3.4, seed)))
    row = top[0].copy()
    row[1:-1] = np.maximum(row[1:-1], np.minimum(top[0, :-2], top[0, 2:]))                # no tip one column wide
    top = np.broadcast_to(row, (N, N))
    T.put((YY >= top) & (YY <= foot), 'wy_pine', whole(step + light + 0.9 * (YY == top) + 0.8 * (vn(XX, YY, 2.2, seed + 3) - 0.5), 2))


def pine(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14):
    """A narrow lodgepole pine or spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'wy_log', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'wy_pine', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))


def sagebrush(T, x, foot, wide, tall, light=0.0, seed=0, ramp='wy_sage'):
    """One silver sagebrush: overlapping round tufts, wider than tall, pale at the upper left, dark between the tufts, its lowest row ragged. light=-3 or so in shade."""
    tufts = [(0.0, 0.50, 0.50), (-0.34, 0.36, 0.34), (0.34, 0.34, 0.36), (-0.12, 0.76, 0.32), (0.22, 0.70, 0.28)]
    for i, (u, v, r) in enumerate(tufts):
        cx, cy, rx, ry = x + u * wide, foot + 0.5 - v * tall, max(1.0, r * wide * 0.62), max(0.9, r * tall)
        d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
        on = (d <= 1.0 + 0.5 * (_hash(XX, YY, seed + i) - 0.5)) & (YY <= foot - (_hash(XX, 0 * XX, seed + 9) > 0.6))
        lit = -0.7 * (XX - cx) / rx - (YY - cy) / ry
        T.put(on, ramp, whole(np.select([lit > 0.55, lit > -0.15], [6.6, 5.0], 3.2) + light, 1))


# ---- the land

def hill(T, line, folds, foot, shade=3.2, light=None):
    """A low calm mountain: line, its skyline as (column, row) points; folds: (corners, step) for the shaded sides of its spurs, each starting at a point on the skyline and widening downward; light: (corners, step) for
    the last sun on one summit. Haze lightens its foot."""
    top = np.round(np.interp(XX, *zip(*line)))
    jog = np.round(1.4 * (_hash(np.floor(YY / 3), 0 * YY, 7) - 0.5))
    tone = np.full((N, N), float(shade))
    for pts, step in folds:
        tone[poly(pts, jog)] = step
    haze = 1.3 * np.clip((YY - foot + 7) / 7, 0, 1)
    on = (YY >= top) & (YY <= foot)
    T.put(on, 'wy_alpenglow', whole(tone + haze + 0.5 * (vn(XX + YY, YY, 4.2, 5) > 0.62), 2))
    for pts, step in light or ():
        T.put(on & poly(pts, jog), 'wy_alpenglow', step)


def lodge(T, x, foot):
    """The beaver lodge, 13 px wide, its first column x and its lowest row foot: a low shaggy heap of peeled sticks in short slanting runs, a few ends standing out, dark at the water."""
    T.sprite(LODGE, x, foot, dict(a=('wy_log', 7.8), b=('wy_log', 6.2), c=('wy_log', 4.6), d=('wy_log', 3.0), e=('wy_log', 1.4)))


LODGE = ['........a....',
         '...b..dab..b.',
         '.a.ab.abdcb..',
         '..abdcbdabbd.',
         '.cbdabbcaadab',
         'abdaabdbbdabd',
         'edeeddeedeede']


# ---- the moose: seen from the side, facing right; its feet's row is the waterline at its knees
# k eye and nostril, d shade, b coat, h light along the back, n muzzle, m its underside, e ear, i inside the ear, p near legs, q far legs, g G a water plant
COW = {
    'up': ['..........ee.......', '..........iee.ee...', '.....hhhh..eeee....', '...hhbbbbb.bbbbb...', '..hhbbbbbbbbbbkbb..', '.hbbbbbbbbbbbbbbnn.', 'hbbbbbbbbbbbb.bbnnn', 'bbbbbbbbbbbb...bnnn', 'bbbbbbbbbbb....dmmk', '.bbbbbbbbbb....d...', '.bbb.dddbbb........', '.pbd...pbd.........', '.p.q...p.q.........', '.p.q...p.q.........', '.p.q...p.q.........', '.p.q...p.q.........'],
    'mid': ['.....hhhh..ee......', '...hhbbbbb.iee.ee..', '..hhbbbbbbb.eeee...', '.hbbbbbbbbbbbbbb...', 'hbbbbbbbbbbbbbkb...', 'bbbbbbbbbbbbbbbbn..', 'bbbbbbbbbbb..bbbnn.', '.bbbbbbbbbb...bbnn.', '.bbb.dddbbb...dbnnn', '.pbd...pbd.....mnnk', '.p.q...p.q......m..', '.p.q...p.q.........', '.p.q...p.q.........', '.p.q...p.q.........'],
    'low': ['.....hhhh..........', '...hhbbbbb.........', '..hhbbbbbbb........', '.hbbbbbbbbbbb......', 'hbbbbbbbbbbbbb.ee..', 'bbbbbbbbbbbbbbeei..', 'bbbbbbbbbbb.bbbbee.', '.bbbbbbbbbb..bbkb..', '.bbb.dddbbb...bbb..', '.pbd...pbd....bbbn.', '.p.q...p.q.....nnn.', '.p.q...p.q.....nnnn', '.p.q...p.q.....mnnn', '.p.q...p.q.........']}
CALF = {
    'stand': ['......e.e..', '......eie..', '...hh.bbb..', '.hhbbbbkbn.', 'hbbbbbb.bnn', 'bbbbbbd..nm', '.b.d.bd....', '.p.q.p.q...', '.p.q.p.q...', '.p.q.p.q...', '.p.q.p.q...'],
    'step': ['......e.e..', '......eie..', '...hh.bbb..', '.hhbbbbkbn.', 'hbbbbbb.bnn', 'bbbbbbd..nm', '.bd..bd....', '..pq.p.q...', '..pq.p..q..', '..pq.p..q..', '..pq.p..q..'],
    'look': ['.......e.e.', '.......eie.', '.......bbb.', '...hh.bbkbn', '.hhbbbbbbnm', 'hbbbbbb....', 'bbbbbbd....', '.b.d.bd....', '.p.q.p.q...', '.p.q.p.q...', '.p.q.p.q...', '.p.q.p.q...']}
_M, _K = 'wy_pond_moose', 'wy_pond_calf'
COW_INKS = dict(k=(_M, 0.0), d=(_M, 1.0), b=(_M, 2.0), h=(_M, 4.0), n=(_M, 5.0), m=(_M, 3.4), e=(_M, 3.0), i=(_M, 7.4), p=(_M, 7.0), q=(_M, 5.4))
CALF_INKS = dict(k=(_K, 0.0), d=(_K, 3.0), b=(_K, 4.8), h=(_K, 6.8), n=(_K, 5.6), m=(_K, 2.0), e=(_K, 3.6), i=(_K, 7.8), p=(_K, 7.0), q=(_K, 4.6))


def turned(T, rows, x, foot, legend, deep, seed=2):
    """The dim reflection of a sprite whose feet stand at row foot: pressed a little, laid two to three steps under the water's own tone, its rows slipped in pairs, gone after `deep` rows."""
    for d in range(deep):
        y, up = foot + 1 + d, len(rows) - 1 - int(round(d * 1.35))
        if y >= N or up < 0:
            return
        s = [0, 0, 1, 0, -1, 0, 1, -1][(d // 2 + seed) % 8]
        for i, ch in enumerate(rows[up]):
            if ch in legend and 0 <= x + i + s < N and _hash(float((i + d // 2 * 3) // 4), float(y), seed) > 0.3 * d / deep - 0.02:
                T.dot(x + i + s, y, 'wy_pond_water', T.step[y, x + i + s] - (1.2 if ch in 'pq' else 2.6) * (1 - 0.4 * d / deep))


def rings(T, x, y, half, strength=1.0, gap=(), tilt=0.24):
    """One spreading ring on the pond: its near arc pale, its far arc violet, both open at the sides. half: half its width; gap: columns where a leg stands, left clear a pixel each side."""
    if half < 2 or strength <= 0.15:
        return
    cols = [math.floor(x + q + 0.5) for q in range(int(round(-0.84 * half)), int(round(0.84 * half)) + 1)]
    free = {c for c in cols if 0 <= c < N and all(abs(c - g) >= 2 for g in gap)}
    for c in cols:
        if not any(all(c + a + b in free or not 0 <= c + a + b < N for b in range(3)) for a in (-2, -1, 0)):
            continue                                    # no piece shorter than three pixels
        if c not in free:
            continue
        q = c - x
        r = tilt * half * math.sqrt(max(0.0, 1 - (q / half) ** 2))
        for row, lift in ((int(round(y + r)), 2.4), (int(round(y - 0.8 * r)), -1.9)):
            if 0 <= row < N and T.names[T.name[row, c]] == 'wy_pond_water':
                T.dot(c, row, 'wy_pond_water', min(9.2, T.step[row, c] + lift * strength))


# ---- the picture

def SUMMIT(x, y):
    """The last rose light on the sunny side of the summit at (x, y): the shadow has climbed aslant to it, through mauve and rose to pink at the crest."""
    return [([(x + 1, y - 2), (x + 1, y + 7), (x - 3, y + 8), (x - 7, y + 11), (x - 12, y + 10), (x - 9, y + 2)], 4.6), ([(x + 1, y - 2), (x + 1, y + 5), (x - 2, y + 5), (x - 6, y + 8), (x - 11, y + 8), (x - 8, y + 1)], 6.0),
            ([(x + 1, y - 2), (x + 1, y + 2.4), (x - 2, y + 2.6), (x - 5, y + 5), (x - 8, y + 5), (x - 6, y - 1)], 7.6)]


PLAN = {
    True: dict(
        sky=[(0, 2.25), (8, 4.0), (15, 5.75), (21, 7.25), (27, 8.5)], foot=28,
        clouds=[(10, 7, 14, 1.3), (25, 5, 9, 0.9), (41, 11, 9, 1.0), (59, 4, 10, 0.6)],
        hills=[dict(line=[(0, 14), (4, 12), (8, 12), (10, 13), (14, 15), (20, 18), (27, 21), (34, 22), (40, 20), (47, 16), (50, 14), (53, 13), (55, 13.6), (60, 17), (63, 18)], foot=28,
                    folds=[([(7, 11), (12, 11), (24, 21), (26, 30), (13, 30), (11, 21)], 2.2), ([(53, 11), (70, 11), (70, 30), (57, 30), (58, 23), (54, 18)], 2.0), ([(40, 19), (43, 24), (44, 30), (36, 30), (38, 24)], 2.4),
                           ([(1, 13), (4, 20), (3, 30), (-2, 30)], 2.4), ([(29, 21), (32, 25), (33, 30), (28, 30)], 2.6)],
                    light=SUMMIT(53, 12))],
        belt=[(0, 28), (20, 29), (40, 29), (63, 28)], pines=[(3, 30, 11), (8, 30, 8), (59, 30, 12), (63, 30, 9), (54, 30, 8)], up=-5, cow=(17, 56), calf=(2, 55), beaver=[(65, 46), (50, 40)])}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 2.75), (12, 4.25), (22, 6.0), (30, 7.5), (36, 8.5)], foot=36, clouds=[],
    hills=[dict(line=[(0, 22), (3, 21), (8, 21), (13, 24), (20, 27), (28, 29), (36, 29.4), (43, 28), (49, 25), (53, 22), (56, 20.6), (58, 21), (60, 23), (63, 24)], foot=36,
                folds=[([(6, 19), (12, 20), (22, 29), (25, 38), (12, 38), (10, 29)], 2.2), ([(56, 18), (70, 18), (70, 38), (60, 38), (61, 31), (57, 26)], 2.0), ([(43, 27), (46, 32), (47, 38), (38, 38), (41, 32)], 2.4),
                       ([(1, 22), (4, 28), (3, 38), (-2, 38)], 2.4), ([(30, 28), (34, 33), (35, 38), (29, 38)], 2.6)],
                light=SUMMIT(56, 20))],
    belt=[(0, 36), (20, 37), (40, 37), (63, 36)], pines=[(3, 38, 11), (8, 38, 8), (59, 38, 12), (63, 38, 9)], up=2, cow=(17, 59), calf=(2, 58), beaver=[(65, 51), (50, 45)])
SHORE = [(0, 40), (8, 39), (16, 37.8), (30, 37), (44, 37), (54, 37.8), (63, 39)]                # moved by `up` rows
# willows on the far bank: column, lowest row, width, height, light
BUSHES = [(13, 37, 9, 5, 0.6), (20, 37, 8, 4, -1.4), (28, 36, 8, 4, -0.8), (35, 36, 7, 3, -1.4), (43, 36, 8, 4, 0.8), (50, 37, 8, 5, -1.2), (57, 38, 10, 6, 0.8), (64, 39, 9, 8, -1.0), (6, 38, 10, 6, 0.2), (-1, 40, 9, 7, -1.0)]
LODGE_AT = (37, 42)
# the near willow in the right corner, far to near
NEAR = [(60, 62, 9, 8, -1.2, 3), (65, 61, 8, 10, -0.2, 8), (52, 65, 8, 6, -1.2, 5), (57, 66, 9, 7, 0.2, 4), (64, 67, 9, 8, -0.6, 6)]

# what each animal does: the pose from which each drawing holds
HEADS = [(0, 'up'), (12, 'mid'), (13, 'low'), (23, 'mid'), (24, 'up')]
CHILD = [(0, 'stand', 0), (6, 'step', 1), (8, 'stand', 2), (14, 'look', 2), (22, 'step', 1), (24, 'stand', 0)]
SWIM = (5, 20)                        # the poses in which the beaver swims
PLANT = {24: 3, 25: 3, 26: 3, 27: 3, 28: 3, 29: 3, 30: 3, 31: 3, 0: 3, 1: 3, 2: 2, 3: 2, 4: 1, 5: 1}          # how much of the water plant hangs from her mouth


def at(table, p):
    return [q for q in table if p >= q[0]][-1]


_STILL = {}


def still(art):
    """All that never moves: sky, range, spruce, willows and the plain pond with the land mirrored in it."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    sky(T, P['sky'], ramp='wy_evening')
    for x, y, a, b in P['clouds']:
        d = ((XX - x) / a) ** 2 + ((YY - y - 0.05 * (XX - x)) / b) ** 2 + 0.9 * (vn(XX / 2.6, YY, 1.6, 8) - 0.5)
        T.put(d < 1, 'wy_evening', whole(np.minimum(9, T.step + 2.2 + 1.0 * (YY > y)), 4))
    for h in P['hills']:
        hill(T, **h)
    far_pines(T, P['belt'], 3.4, 2.0, 4)
    for x, foot, tall in P['pines']:
        pine(T, x, foot, tall, seed=x, light=-1.6)
    edge = np.round(np.interp(XX, *zip(*SHORE))) + P['up']
    T.put((YY >= P['foot'] + 1) & (YY < edge), 'wy_willow', whole(2.0 + 1.4 * (vn(XX, YY, 2.4, 9) > 0.5), 1))
    for i, (x, foot, wide, tall, light) in enumerate(BUSHES):
        sagebrush(T, x, foot + P['up'], wide, tall, light, i, ramp='wy_willow')
    # the pond: the sky turned over, rose at the far shore, orchid and violet toward us, in broad level bands
    d = YY - edge
    wet = d >= 0
    s = np.interp(YY, [P['foot'] + 3, P['foot'] + 9, P['foot'] + 17, P['foot'] + 25, N], [8.6, 8.0, 7.2, 6.2, 5.2]) + 0.35 * (vn(XX / 6.0, YY, 1.0, 2) > 0.6)
    T.put(wet, 'wy_pond_water', whole(s, 4))
    # the bank's and the willows' dark mirror, short, with a ragged lower edge
    reach = 1.6 + 2.6 * vn(XX, 0 * XX, 4.0, 12) + 1.6 * (np.abs(XX - 32) > 22)
    T.put(wet & (d < reach), 'wy_pond_water', whole(1.4 + 2.6 * d / reach, 2))
    T.put(d == 0, 'wy_willow', whole(0.8 + 0.8 * (vn(XX, YY, 3.0, 6) > 0.5), 1))
    x, foot = LODGE_AT[0], LODGE_AT[1] + P['up']
    for j, (a, b, step) in enumerate(((0, 13, 1.8), (1, 12, 3.4), (3, 12, 4.4), (4, 9, 5.2))):
        for q in range(x + a, x + b):
            T.dot(q, foot + 1 + j, 'wy_pond_water', step)
    lodge(T, x, foot)
    _STILL[art] = T
    return T


def scene(art, p=0):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    cx, cy = P['cow']
    _, pose, dx = at(CHILD, p)
    kx, ky = P['calf'][0] + dx, P['calf'][1]
    head = at(HEADS, p)[1]
    turned(T, COW[head], cx, cy, COW_INKS, 7)
    turned(T, CALF[pose], kx, ky, CALF_INKS, 5, 4)
    legs = (cx + 1, cx + 3, cx + 7, cx + 9)
    # rings from the cow's legs: two a loop, each a pixel wider every two poses
    for born in (0, 16):
        age = (p - born) % BEATS
        rings(T, cx + 5, cy + 0.5, 7 + age // 2, 1 - age / 22, legs)
    for born in (6, 22):              # and from the calf's when it steps
        age = (p - born) % BEATS
        rings(T, kx + 4, ky + 0.5, 4 + age // 2, 0.9 * (1 - age / 14), (kx + 1, kx + 3, kx + 5, kx + 7))
    for born in (13, 18, 23):         # and from her nose, going in and coming out
        age = (p - born) % BEATS
        rings(T, cx + 16.5, cy - 1 + 0.5, 3 + age // 2, 1.1 * (1 - age / 15), legs)
    beaver(T, P, p)
    T.sprite(CALF[pose], kx, ky, CALF_INKS)
    T.sprite(COW[head], cx, cy, COW_INKS)
    uncross(T)
    plant(T, cx, cy, head, p)
    for q, r, wide, tall, light, s in NEAR:
        sagebrush(T, q, r, wide, tall, light, s, ramp='wy_willow')
    return T


def plant(T, x, foot, head, p):
    """The water plant in her mouth, and the drops that fall from it."""
    n = PLANT.get(p, 3 if head == 'mid' and p > 20 else 0)
    mx, my = (x + 16, foot - 6) if head == 'up' else (x + 16, foot - 3)
    for i, (a, b, s) in enumerate(((0, 0, 4.0), (1, 1, 6.4), (0, 2, 5.0), (-1, 1, 4.0), (1, 3, 6.4))[:{0: 0, 1: 1, 2: 3, 3: 5}[n]]):
        T.dot(mx + a, my + b, 'wy_willow', s)
    for born, c in ((24, 1), (27, 0), (30, 1)):
        age = p - born
        if 0 <= age < 2 and head == 'up':
            T.dot(mx + c, my + 4 + age, 'wy_pond_water', 9.6)


def beaver(T, P, p):
    """The beaver swimming home: a dark head, a gap and a low back at the point of a V that widens behind it, then a last ring where it dives."""
    (x0, y0), (x1, y1) = P['beaver']
    a, b = SWIM
    if a <= p:
        u = min(1.0, (p - a) / (b - a))
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        fade = 1.0 if p <= b else 1 - (p - b) / 7
        if fade > 0:
            for q in range(2, 20):                       # the two arms of the V
                for fall in (0.04, 0.66):
                    c, r = int(round(x + q)), int(round(y + 0.6 * (fall > 0.5) + fall * (q - 1)))
                    if c < N and 0 <= r < N and T.names[T.name[r, c]] == 'wy_pond_water':
                        if fall > 0.5 or q > 6:
                            T.dot(c, r, 'wy_pond_water', min(9.4, T.step[r, c] + 1.8 * fade * (1 - q / 24)))
        if p <= b:
            X, Y = int(round(x)), int(round(y))
            T.sprite(['.bbb.....', 'nbkbb.bbb'] if p < b else ['......bb'], X, Y, dict(b=('wy_coat', 2.6), n=('wy_coat', 4.6), k=('wy_coat', 1.2)))
    if b < p < b + 9:
        rings(T, x1 + 2, y1, 2 + (p - b) // 2, 1.0 * (1 - (p - b) / 10))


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pond')


if __name__ == '__main__':
    assert min(s for _, s in PLAN[False]['sky']) >= SAFE_EVENING
    skies = {'evening': [(y, pk.shade('wy_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
