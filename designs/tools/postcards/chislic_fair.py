"""chislic-fair: skewers of chislic over the coals of a county fair stand at dusk, in the South Dakota series on a 64x64 LED panel.

The picture. We stand inside an open fair stand. A long charcoal grill runs across the counter with five skewers side by side on it, each four small browned cubes of meat with a lit top and a dark side, over glowing
coals. A plate with two skewers and saltine crackers waits at the left. Behind the grill a cook in a plain apron works with tongs. Beyond the counter lies the fairground at dusk: a small Ferris wheel with lit
spokes, the dark line of the prairie, and a child beside a grown-up with a red balloon on a string. A striped awning edge and a sagging string of round bulbs frame the top.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The tongs turn one skewer, then the next, then a third: each rolls over to its browned side with a lick of flame and a puff of smoke, and
the shine on it fades again. The balloon bobs and tugs and the child looks up at it. The coals breathe. The wheel turns a third of the way round, which brings each cabin to the place of one of its own colour.

The face. The same stand with three cubes to a skewer, the wheel small in the left side column and the cook at the right, all below the date. Nothing at x 10-54 above row 28 changes.

Text: the series' dusk pair, light on dark. The ramps `sd_night` to `sd_clover` and the helpers down to `inks` are the opener's (badlands_sunrise.py); the `sd_fair_*` ramps are this design's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chislic-fair'
FRAMES, SPEED = 48, 200
META = {"title": "County Fair Supper", "category": "creative",
        "description": "Skewers of chislic brown over the coals at a county fair stand at dusk, while a small Ferris wheel turns behind and a child looks up at a red balloon. #southdakota #countyfair #pixelart"}
TEXT = ('#FFF2DC', '#FFB4A4')         # the series' dusk pair: cream of lit rock, badlands pink

pk.register_ramps({
    # dusk and night sky: ink (0-2), night blue (3-4), blue violet (5-6), violet rose (7-8), ember peach (9-10)
    'sd_night': pk.make_ramp(['#0A1034', '#161E5C', '#2C3488', '#5A50AC', '#A474BC', '#F2A4A4']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # ground, boards and walls near a lamp by night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'sd_lamplit': pk.make_ramp(['#141850', '#3C2C6C', '#7C4272', '#C46C5C', '#F8AC5C', '#FFEAAC']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),    # meat on the grill: plum char (0-1), dark brown (2-3), red brown (4-5), golden brown (6-7), glaze (8-10)
    'sd_fair_meat': pk.make_ramp(['#2A1034', '#5C2232', '#96442E', '#CC7638', '#F4B062', '#FFE6B4']),
    # coals: ash plum (0-2), dull red (3-4), red orange (5-6), orange (7-8), yellow heart (9-10)
    'sd_fair_coal': pk.make_ramp(['#1C1038', '#4A1640', '#A02638', '#F0562C', '#FF9C34', '#FFE486']),
    # the wheel's lights on the dusk sky: blue violet (0-2), violet rose (3-4), peach (5-6), gold (7-8), cream (9-10)
    'sd_fair_light': pk.make_ramp(['#4A46A0', '#8C62B4', '#DC88AC', '#FFB888', '#FFDC94', '#FFF6D4']),
    # smoke at dusk: violet (0-2), lilac (3-5), rose white (6-10)
    'sd_fair_smoke': pk.make_ramp(['#4C4AA4', '#7068BC', '#9A88CC', '#C2A8DA', '#E6CCE6', '#FFF0F0']),
    # green cloth: deep (0-2), sea green (3-5), mint (6-8), cream (9-10)
    'sd_fair_green': pk.make_ramp(['#142A58', '#14566C', '#1E8C7C', '#58C094', '#B4E6B4', '#FFF8DC']),
})
FINE = ('sd_night',)                  # ramps laid in quarter steps; the others in half steps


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

YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the fairground

def sky(T, stops):
    T.put(YY < N, 'sd_night', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


def ground(T, P):
    """The dark line of the prairie and the trodden ground of the fair, with a pool of lamplight where the child stands."""
    h = P['horizon']
    T.put(YY >= h - 1 - (vn(XX, 0 * XX, 7.0, 4) > 0.55), 'sd_fair_green', 1.2)
    x, y = P['child'][0] + 1, P['child'][1]
    pool = np.exp(-((XX - x) / 15) ** 2 - ((YY - y) / 5) ** 2)
    T.put(YY >= h + 1, 'sd_lamplit', whole(2.2 + 4.4 * pool + 0.5 * (vn(XX, YY * 2.5, 3.5, 8) - 0.5), 2))


CABINS = [('sd_barn', 5.6), ('sd_clover', 6.6), ('sd_fair_green', 6.6)]


def wheel(T, P, p):
    """The Ferris wheel: nine lit spokes, so that none stands opposite another, and nine cabins in three colours. A third of a turn closes the loop."""
    cx, cy, r, flat = P['wheel']
    foot = P['horizon'] + 1
    for side in (-1, 1):
        for x, y in pk.line(round(cx), round(cy), round(cx + side * r * 0.52), foot):
            T.dot(x, y, 'sd_steel', 3.2 if side < 0 else 4.4)
    turn = 2 * math.pi * (p / BEATS / 3) + 0.2
    S = 5
    fy, fx = np.mgrid[0:N * S, 0:N * S].astype(float)
    fx, fy = (fx + 0.5) / S - 0.5 - cx, (fy + 0.5) / S - 0.5 - cy
    fx = fx / flat
    d = np.hypot(fx, fy)
    rim = np.abs(d - r) < 0.55
    cover = lambda m: m.reshape(N, S, N, S).mean((1, 3))  # noqa: E731
    ends = [(cx + flat * r * math.cos(turn + i * 2 * math.pi / 9), cy + r * math.sin(turn + i * 2 * math.pi / 9)) for i in range(9)]
    for x, y in ends:
        for q in pk.line(round(cx + 0.3 * (x - cx)), round(cy + 0.3 * (y - cy)), round(x), round(y)):
            T.dot(*q, 'sd_fair_light', P['spoke'])
    c = cover(rim)
    T.put(c > 0.36, 'sd_fair_light', np.where(c > 0.6, P['rim'], P['rim'] - 1.8))
    for dx in (0, 1):
        for dy in (0, 1):
            T.dot(math.floor(cx) + dx, math.floor(cy) + dy, 'sd_fair_light', 9.6 - dy)
    for i, (x, y) in enumerate(ends):
        x, y = int(round(x)), int(round(y))
        ramp, s = CABINS[i % 3]
        for dx in range(-1, P['cabin'] - 1):
            T.dot(x + dx, y, ramp, s + 1.6)
            T.dot(x + dx, y + 1, ramp, s - 0.2)
            if P['cabin'] > 2:
                T.dot(x + dx, y + 2, ramp, s - 2.2)


# the child, 10 px, from behind and a little from the side: h hair, s skin, c shirt, d its shade, t leg, q far leg, b shoe
CHILD = {'ahead': ['.hhh.', '.hhs.', '.hhs.', '.ccd.', 'cccd.', 'sccd.', '.ccd.', '.ttq.', '.t.q.', '.b.b.'],
         'up': ['.hhs.', 'hhhs.', '.hh..', '.ccd.', 'cccd.', 'sccd.', '.ccd.', '.ttq.', '.t.q.', '.b.b.']}
CHILD_INKS = dict(h=('sd_hide', 2.4), s=('sd_skin', 8.0), c=('sd_clover', 6.6), d=('sd_clover', 5.0), t=('sd_cool', 4.6), q=('sd_cool', 3.2), b=('sd_hide', 1.0))
ADULT = ['..hhh.', '.hhhh.', '.hhhss', '..hss.', '.cccd.', 'ccccdd', 'ccccdd', 'ccccdd', 'cccc.d', '.ccc.s', '.ttq..', '.ttq..', '.ttq..', '.t.q..', '.b.b..']
ADULT_INKS = dict(h=('sd_hide', 0.8), s=('sd_skin', 5.6), c=('sd_cool', 6.0), d=('sd_cool', 4.4), t=('sd_hide', 3.0), q=('sd_hide', 1.8), b=('sd_steel', 1.0))
BALLOON = ['.ppo.', 'prqpo', 'pqppn', 'oppon', '.onm.', '..m..']
TUG = [0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, -1, -1, -1, -1, 0, 0, 0]
BOB = [0, 0, 0, 0, 0, -1, -1, -1, 0, 0, 0, 0, 0, -1, -1, -1, -1, -1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0]
LOOK = range(10, 25)


def family(T, P, p):
    x, foot = P['child']
    T.sprite(ADULT, x - 6, foot, ADULT_INKS)
    rows = CHILD['up' if p in LOOK else 'ahead']
    T.sprite(rows[:6] + rows[6 + P['small']:], x, foot, CHILD_INKS)
    hand = (x + 4, foot - 5 + P['small'])
    T.dot(*hand, 'sd_skin', 7.4)
    bx, by = P['balloon'][0] + min(P['tug'], TUG[p]), P['balloon'][1] + min(P['dip'], BOB[p])
    string = pk.line(hand[0], hand[1] - 1, bx + 2, by + 1)
    for sx, sy in string:
        T.dot(sx, sy, 'sd_white', 6.4)
    T.sprite(BALLOON, bx, by, inks('sd_barn'))


# ---- the cook

COOK = ['....hhhhhh......', '...hhhhhhhh.....', '...sshhhhhh.....', '..sessshhhh.....', '.sssssSshhh.....', '..sssssShh......', '..sssSSSS.......', '....SSSS........',
        '...LbSSbdd......', '.LLdbddbdddD....', 'LLddbwwbbddDD...', 'LdddwwwwwddDDD..', 'dddwwwwwwWddDD..', 'dddwwwwwwWddDDD.', '.ddWWWWWWWVdDDD.', '.ddwwwwwwWWdDDD.', '.ddwVVVVwwWWdDD.',
        '.ddwwwwwwwWWdDD.', '.ddwwwwwwwWWdDD.', '.ddwwwwwwwWWdDD.']
COOK_INKS = dict(h=('sd_hide', 1.8), s=('sd_skin', 6.8), S=('sd_skin', 5.0), e=('sd_hide', 0.2), L=('sd_cool', 6.4), d=('sd_cool', 4.8), D=('sd_cool', 3.2), b=('sd_white', 6.0),
                 w=('sd_white', 7.4), W=('sd_white', 4.8), V=('sd_white', 3.0))


def stroke(T, a, b, ra, rb, ramp, lit, dark):
    """A limb from a to b, its half width going from ra to rb, lit along its upper left edge."""
    (ax, ay), (bx, by) = a, b
    ux, uy = bx - ax, by - ay
    n = max(0.01, math.hypot(ux, uy))
    t = np.clip(((XX - ax) * ux + (YY - ay) * uy) / n ** 2, 0, 1)
    d = np.hypot(XX - ax - t * ux, YY - ay - t * uy)
    w = ra + (rb - ra) * t
    up = (YY - ay - t * uy) + 0.5 * (XX - ax - t * ux)
    T.put(d <= w, ramp, np.where(up < 0.25, lit, dark))


def cook(T, P, p):
    x, foot = P['cook']
    T.sprite(COOK, x + P['walk'][p], foot, COOK_INKS)


# ---- the grill

CUBES = [['pqrqo', 'qqqpn', 'pqopm', 'oonnm', 'nmnml'], ['qrqqn', 'pqqpn', 'qoppm', 'nonnm', 'mnmll'], ['pqrqn', 'qqpqm', 'qqpom', 'oonnm', 'nnmml'],
         ['qrqp.', 'qqqon', 'pqqom', 'noonm', 'nmnml']]
EDGE = ['..q..', '.qro.', 'pqqnl', '.pnm.', '..l..']          # a cube half way round, standing on its edge


def lean(j):
    """How far a skewer has come to the left, j rows down."""
    return -int(math.floor(0.3 * j + 0.5))


def skewer(T, P, i, roll=0, shine=0.0):
    """Skewer i: cubes of meat on a stick that leans away from us. roll 1: standing on its edges and lifted; shine: the fresh browned side."""
    x, top, n = P['skewers'][i], P['bed'] + (i * 2 % 3) // 2, P['cubes']
    up = 1 if roll else 0
    for j in range(-3, 5 * n + P['handle']):                                 # the stick
        T.dot(x + lean(j), top + j - up, 'sd_wood', 8.8)
        if j > 5 * n:
            T.dot(x + lean(j) + 1, top + j - up, 'sd_wood', 4.4)
    for c in range(n):
        rows = EDGE if roll else CUBES[(i * 3 + c) % 4]
        T.sprite(rows, x - 2 + lean(5 * c + 2), top + 5 * c + 4 - up, inks('sd_fair_meat', shine - 0.6 * ((i + 2 * c) % 3 == 0)))
        T.dot(x + lean(5 * c), top + 5 * c - up, 'sd_wood', 8.4)


def grill(T, P, p):
    """The long steel trough on the counter and its bed of coals."""
    top, n = P['bed'], P['cubes']
    end = top + 5 * n + 1
    left = P['end'] + (end - YY) * 0.3
    inside = (YY >= top - 2) & (YY <= end) & (XX >= left)
    T.put((YY >= top - 3) & (YY <= end + 4) & (XX >= left - 1.6), 'sd_steel', 1.6)
    T.put((YY == top - 3) & (XX >= left - 1), 'sd_steel', 5.0)
    heat = vn(XX, YY * 1.3, 3.0, 21)
    breath = 0.5 * np.sin(2 * math.pi * (p / BEATS + vn(XX, YY, 9.0, 5) * 1.6))
    gap = np.min([np.abs(XX - x + 0.3 * (YY - top)) for x in [P['skewers'][0] - 9] + P['skewers']], axis=0)        # how far from the nearest skewer: the coals glow between them
    heat = 0.62 * heat + 0.13 * np.clip(gap - 2, 0, 3)
    T.put(inside, 'sd_fair_coal', whole(np.select([heat > 0.77, heat > 0.65, heat > 0.53], [6.6, 5.2, 3.8], 1.0) + np.where(heat > 0.53, breath * 1.4, 0), 2))
    T.put((YY == end + 1) & (XX >= left - 1.6), 'sd_steel', 4.0)


def counter(T, P):
    top = P['bed'] - 3
    T.put(YY >= top, 'sd_lamplit', whole(4.8 + 0.8 * (vn(XX * 0.3, YY * 1.3, 2.0, 3) - 0.5) - 0.02 * (YY - top), 2))
    T.put(YY == top, 'sd_lamplit', 7.4)
    for r in P['seams']:
        T.put(YY == r, 'sd_lamplit', 3.2)


def plate(T, P):
    """A white plate with two skewers and saltine crackers."""
    x, y = P['plate']
    d = ((XX - x) / 8.4) ** 2 + ((YY - y) / 5.6) ** 2
    T.put(((XX - x) / 8.4) ** 2 + ((YY - y - 1.4) / 5.6) ** 2 <= 1, 'sd_lamplit', 2.0)
    T.put(d <= 1, 'sd_white', 7.4)
    T.put((d <= 0.62), 'sd_white', 5.6)
    T.put((d <= 0.62) & (YY > y - 1), 'sd_white', 6.4)
    for sx, sy in P['crackers']:
        T.sprite(SALTINE, sx, sy, SALTINE_INKS)
    sx, sy = P['served']
    for k in range(0, 16):
        T.dot(sx + k, sy - k // 4, 'sd_wood', 5.0)
    for c in range(3):
        T.sprite(['.qr.', 'qrqm', 'pqok', '.lk.'], sx + 4 * c, sy + 2 - c, inks('sd_fair_meat'))


SALTINE = ['cccccs', 'cococs', 'cccccs', 'occocs', 'cccccs', 'ssssss']
SALTINE_INKS = dict(c=('sd_wood', 9.6), o=('sd_wood', 7.2), s=('sd_wood', 6.0))


def lights(T, P):
    """The string of round bulbs: each hangs below the cord, 2 px wide and 2 deep, so none makes a cross with it."""
    for x0, y0, x1, y1, sag, n in P['strings']:
        y = lambda x: y0 + (y1 - y0) * (x - x0) / (x1 - x0) + 4 * sag * (x - x0) * (x1 - x) / (x1 - x0) ** 2  # noqa: E731,B023
        for x in range(max(0, x0), min(N, x1 + 1)):
            T.dot(x, int(round(y(x))), 'sd_night', 0.5)
        for k in range(n):
            x = int(round(x0 + (x1 - x0) * (k + 0.5) / n))
            r = int(round(max(y(x), y(x + 1)))) + 1
            halo = np.exp(-((XX - x - 0.5) ** 2 + (YY - r - 0.5) ** 2) / 9.0)
            on = (halo > 0.1) & (T.name == T.index('sd_night')) & (T.step > 1)
            T.step[on] += 1.2 * halo[on]
            for dx in (0, 1):
                T.dot(x + dx, r, 'sd_lamp', 7.4)
                T.dot(x + dx, r + 1, 'sd_lamp', 9.4)


FLAME = [['..q..', '.qr..', '.rsq.'], ['...q.', '.q.q.', '.qrrq', '.rssr', '..ss.'], ['..q..', '.qq..', '.qr.q', 'qrsrq', 'qrssr', '.rssr']]
WORK = [(1, 2), (10, 1), (20, 3)]     # the cook's round: (pose, skewer). Poses from there: open over it, close, roll, roll, down on its browned side, open, lift away


def hold(P, p):
    """Where the tongs' tip is at pose p, how far they are open, and the skewer being rolled (or None)."""
    spot = lambda i: (P['skewers'][i] + lean(7), P['bed'] + 6)  # noqa: E731
    for k, (s, i) in enumerate(WORK):
        q = (p - s) % BEATS
        after = (WORK[(k + 1) % 3][0] - s) % BEATS
        if q < after:
            x, y = spot(i)
            if q < 7:
                return (x, y - [1, 0, 1, 1, 0, 0, 2][q]), [4, 3, 3, 3, 3, 4, 4][q], i if q in (2, 3) else None
            u = float(ease((q - 6) / (after - 6)))
            x1, y1 = spot(WORK[(k + 1) % 3][1])
            return (round(x + (x1 - x) * u), round(y + (y1 - y) * u - 2 + (u > 0.9))), 4, None


BONE = 7.0                            # the cook's upper arm and forearm
STEP = {True: [3] * 8 + [2, 1] + [0] * 6 + [1, 2, 3, 4] + [5] * 8 + [4, 4, 3, 3],            # the cook walks along the grill with the tongs, a column a pose at most
        False: [0] * 16 + [1, 2, 3, 4] + [5] * 8 + [4, 3, 2, 1]}


def grip(P, p):
    """The hand on the tongs. They keep their length and stand steeper the nearer the skewer, so the hand is always in front of the shoulder."""
    (tx, ty), _, _ = hold(P, p)
    far, mid, near = (P['skewers'][i] + lean(7) for i in (1, 2, 3))
    dx = round(float(np.interp(tx, (far, mid, near), P['slant'])))
    return tx + dx, ty - round(math.sqrt(P['tongs'] ** 2 - dx ** 2))


def arm(T, P, p):
    """The cook's working arm, two equal bones, and the tongs. The elbow is always behind the hand and below the line from the shoulder."""
    (tx, ty), wide, _ = hold(P, p)
    x, foot = P['cook']
    s, h = (x + 2 + P['walk'][p], foot - 9), grip(P, p)
    ax, ay = h[0] - s[0], h[1] - s[1]
    d = math.hypot(ax, ay)
    if d > 2 * BONE or ax >= 0:
        raise ValueError(f'pose {p}: the hand is {ax}, {ay} from the shoulder; the arm is {2 * BONE} long and reaches to the left')
    out = math.sqrt(BONE ** 2 - d * d / 4) / d
    e = ((s[0] + h[0]) / 2 + ay * out, (s[1] + h[1]) / 2 - ax * out)
    stroke(T, s, e, 2.1, 1.7, 'sd_cool', 6.4, 4.4)
    stroke(T, e, h, 1.5, 1.2, 'sd_skin', 7.2, 5.4)
    for side, step in ((1, 6.4), (-1, 8.4)):
        knee = (tx + side * wide, ty - 3)
        for a, b in ((h, knee), (knee, (tx + side * (wide - 0.6), ty + 1))):
            for q in pk.line(round(a[0]), round(a[1]), round(b[0]), round(b[1])):
                T.dot(*q, 'sd_steel', step)
    for dx, dy, v in ((-1, 0, 7.4), (0, 0, 6.8), (1, 0, 5.4), (0, 1, 6.0), (-1, 1, 7.0), (0, -1, 6.6)):
        T.dot(h[0] + dx, h[1] + dy, 'sd_skin', v)


def smoke(T, P, p, near):
    """After each roll a soft puff climbs and thins. Beyond the grill it is lilac, each tone a whole step by its thickness; over the
    coals (near) it only lifts what lies beneath."""
    thick = np.zeros((N, N))
    for s, i in WORK:
        for late, dx, size in ((0, -3, 1.0), (1.5, 2, 0.8), (3, -1, 0.7)):
            q = (p - s - 3 - late) % BEATS
            if q < 12:
                x0 = P['skewers'][i] + lean(7) + dx
                x = x0 + (P['draught'] + 0.6 * dx - x0) * float(ease(q / 7)) + 1.6 * math.sin(q * 0.6 + i + dx)        # every puff leans into the gap between the child and the cook
                y = P['bed'] + 4 - P['climb'] * q
                r = (2.4 + 0.26 * q) * size
                thick += size * float(ease(min(q / 2, (12 - q) / 7))) * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.85 * r)) ** 2)
    thick = np.clip(thick, 0, 1) * ease((YY - P['smoke_top']) / 4) * (0.55 + 0.75 * vn(XX, YY + P['climb'] * p, 3.2, 13))
    over_grill = np.isin(T.name, [T.index(n) for n in ('sd_fair_coal', 'sd_fair_meat', 'sd_wood', 'sd_steel')]) & (YY > P['bed'] - 3)
    if near:
        T.step = np.where(over_grill, np.minimum(T.step + whole(1.4 * thick, 2), 9.5), T.step)
    else:
        for low, step in ((0.22, 3.4), (0.4, 4.8), (0.6, 6.2), (0.78, 7.4)):
            T.put(thick > low, 'sd_fair_smoke', step)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    ground(T, P)
    wheel(T, P, p)
    lights(T, P)
    smoke(T, P, p, False)
    family(T, P, p)
    cook(T, P, p)
    counter(T, P)
    grill(T, P, p)
    rolled = hold(P, p)[2]
    for i in range(5):
        shine = 0.0
        for s, k in WORK:
            if k == i:
                q = (p - s - 4) % BEATS
                shine = max(0.0, 1.25 - 0.1 * q) if q < 12 else 0.0
        skewer(T, P, i, int(rolled == i), whole(shine, 2))
    for s, i in WORK:
        q = (p - s - 2) % BEATS
        if q < 6:
            x, y = P['skewers'][i] + lean(11), P['bed'] + 12
            T.sprite(FLAME[[0, 1, 2, 2, 1, 0][q]], x - 7, y, inks('sd_fair_coal', 0.8))
            if 0 < q < 5:
                T.sprite(FLAME[[0, 0, 1, 1, 0][q]], x + 4, y - 4, inks('sd_fair_coal', 0.8), flip=True)
    smoke(T, P, p, True)
    plate(T, P)
    arm(T, P, p)
    awning(T, P)
    uncross(T)
    return T


def awning(T, P):
    h = P['awning']
    stripe = ((XX + 3) // 7).astype(int) % 2 == 0
    u = (XX + 3) % 7
    low = h - ((u < 1) | (u > 5))
    on = YY <= low
    T.put(on & stripe, 'sd_fair_green', np.where(YY >= low, 3.4, 4.8))
    T.put(on & ~stripe, 'sd_white', np.where(YY >= low, 4.8, 7.4))


PLAN = {
    True: dict(sky=[(0, 2.5), (8, 3.75), (18, 6.0), (26, 8.0), (31, 9.5)], horizon=30, wheel=(12.5, 20.5, 9.5, 0.94), cabin=3, spoke=7.0, rim=8.8, child=(29, 34), balloon=(35, 17), draught=42, dip=1, tug=3, small=0, cook=(45, 35), walk=STEP[True], tongs=10.4, slant=(7, 4, 1), bed=38, cubes=4, handle=6,
               skewers=[23, 33, 42, 52, 61], end=11, seams=(44, 53), plate=(5, 57), crackers=[(0, 53), (6, 55)], served=(1, 59), awning=4, climb=2.2, smoke_top=6,
               strings=[(-6, 2, 37, 5, 5, 6), (37, 5, 70, 2, 5, 5)]),
    False: dict(sky=[(0, 1.5), (12, 3.0), (24, 4.75), (30, 7.0), (37, 9.5)], horizon=38, wheel=(8.5, 35.5, 7.0, 0.95), cabin=2, spoke=5.4, rim=7.6, child=(27, 42), balloon=(31, 34), draught=42, dip=0, tug=1, small=1, cook=(44, 47), walk=STEP[False], tongs=7.8, slant=(5, 5, 1), bed=46, cubes=3, handle=3,
                skewers=[22, 32, 41, 51, 60], end=12, seams=(52,), plate=(5, 58), crackers=[(0, 54), (6, 56)], served=(1, 60), awning=3, climb=1.5, smoke_top=28,
                strings=[(-1, 21, 64, 21, 4.6, 8)])}


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('sd_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
