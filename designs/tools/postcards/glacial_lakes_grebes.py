"""glacial-lakes-grebes: two western grebes race side by side over a prairie lake at sunrise, for the South Dakota series on a 64x64 LED panel.

The picture. A broad low lake lies under a rose and gold sky, with a thin flat green shore far off and no tree on it. The sun is just up at the left and lays a broken gold path on the water. Two western grebes run
upright across the lake toward it, half a body apart and one pose out of step: slate back and crown, white throat and belly, a long neck in an S, a thin yellow bill, a red eye, wings held back, feet pattering in small
splashes. Cattails lean at the right, with a red-winged blackbird on the tallest. Three white pelicans rest far out.

The story, once a loop (48 frames at 200 ms). The grebes rush to the left, dive one after the other, and rings spread where they went under. While the lake is quiet the blackbird leans
forward, flares its red shoulder and calls. The grebes come up behind the cattails, rise, and start again.

The face. The horizon is lower and the grebes are smaller, so that their heads stay below the date; the cattails and the blackbird stand in the right side column. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'glacial-lakes-grebes'
FRAMES, SPEED = 48, 200
META = {"title": "Glacial Lakes", "category": "nature",
        "description": "Two western grebes race side by side across a South Dakota prairie lake at sunrise, dive together, and come up again behind the cattails while a "
                       "red-winged blackbird calls. #southdakota #birds #pixelart"}
# the series' day pair: a clock in night violet and a date in deep wine, dark on pale
TEXT = ('#1C1250', '#520A30')

# The series' ramps, as the opener sets them (badlands_sunrise.py): shadow .. full light, 11 steps (0-10).

pk.register_ramps({
    # dawn sky: blue violet (0-2), lilac (3-4), rose (5-6), peach (7-8), pale gold (9-10)
    'sd_dawn': pk.make_ramp(['#5468C8', '#8890E2', '#BCA4E2', '#F2B0C4', '#FFCE9E', '#FFF0B8']),
    # lake and river in low sun: violet blue (0-2), blue violet (3-4), mauve (5-6), rose peach (7-8), gold shine (9-10)
    'sd_water_evening': pk.make_ramp(['#263C86', '#4660B0', '#7E86D0', '#C69CD0', '#FFBC9E', '#FFEAA8']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
})
FINE = ('sd_dawn',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='sd_dawn'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the birds

# a western grebe heading left. k slate back and crown, K wing, g its lit edge, w sunlit white, v lilac white, l lilac shade, e red eye, y bill, f foot
GREBE_INKS = dict(k=('sd_steel', 0.6), K=('sd_steel', 2.4), g=('sd_steel', 5.4), w=('sd_white', 9.2), v=('sd_white', 6.4), l=('sd_white', 3.6), e=('sd_barn', 5.2), y=('sd_clover', 6.6), f=('sd_hide', 5.6))
GREBE = {
    # running, two poses: for the art version 18 rows, for the face 15
    'run a': ['......kkkk..........', 'yyyyyekkkkk.........', '....ywwwwkkk........', '........wwkk........', '.........wwkk.......', '.........wwkk.......', '.........wwkk..gKKK.', '........wwwkk.gKKKKK',
              '......wwwwwkkgKKkKKk', '.....wwwwwvkkKKkKKk.', '.....wwwwwwvkKkKKk..', '.....wwwwwwvkkkkk...', '......wwwwwwvkkkk...', '.......wwwwwvkkkk...', '........wwwwwvkkkk..', '.........fwwvvkkk..',
              '.......ff...lvvkk...', '....ffff......ff....'],
    'run b': ['......kkkk..........', 'yyyyyekkkkk.........', '....ywwwwkkk........', '........wwkk........', '.........wwkk.......', '.........wwkk..gKKK.', '........wwwkk.gKKKKK', '.......wwwwkkgKKkKKk',
              '......wwwwvkkKKkKKk.', '.....wwwwwvkkKkKKk..', '.....wwwwwwvkkkkk...', '.....wwwwwwvkkkkk...', '......wwwwwwvkkkk...', '.......wwwwwvvkkkk..', '.........wwwwvvkkk..', '...........lwwvkkk..',
              '.........fff..vkk.ff', '..............ff.fff'],
    'small a': ['.....kkkk.......', '.yyyekkkk.......', '....wwwkk.......', '......wwk.......', '......wwk.......', '......wwkk..gKK.', '.....wwwkk.gKKKK', '....wwwvkkgKkKK.', '...wwwwvkkKkKK..', '...wwwwwvkkkk...',
                '....wwwwvkkkk...', '.....wwwwvkkk...', '......wwwvvkkk..', '.....ff.lvvkk...', '..ffff.....ff...'],
    'small b': ['.....kkkk.......', '.yyyekkkk.......', '....wwwkk.......', '......wwk..gKK..', '......wwk.gKKKK.', '......wwkkKKkKKK', '.....wwwkkKkKKK.', '....wwwvkkkKKk..', '...wwwwvkkkkk...', '...wwwwwvkkkk...',
                '....wwwwvkkkk...', '.....wwwwvkkk...', '......wwwvvkkk..', '.......ff.vkkff.', '..........ff.fff'],
    # coming up: the head alone, swimming, half risen
    'head': ['....kkkk', '.yyyekkkk', '....wwwkk', '.....wwkk'],
    'swim': ['.....kkkk.......', '.yyyekkkk.......', '....wwwkk.......', '......wwk.......', '......wwk.......', '......wwk.......', '......wwkk.gg...', '.....wwwkkkkkkk.', '....wwwwvkkkkkkk', '.....wwwwvvkkkk.'],
    'half': ['.....kkkk.........', '.yyyekkkk.........', '....wwwkk.........', '......wwk.........', '......wwk.........', '......wwkk...gK...', '.....wwwkk.gKKKKK.', '....wwwwvkkKkKKKKK', '....wwwwwvkkkKKKK.', '....wwwwwwvvkkkkk.',
             '.....wwwwwwwvvkkk.'],
    # going under: the lunge, the back, the last of it
    'lunge': ['..............gKK.', '...........kkgKKKK', '........kkkkkkKKK.', '.....kkkkkwkkkkkk.', '...kkkkwwwwwvkkkk.', '.yyekkwwwwwwwwvvk.', 'yy.wwwwwwwwwwwwv..'],
    'back': ['........kgK.', '......kkkKKK', '....kkkkkKKk', '..kkkkkkkkk.', '.kkwwvkkkkk.', 'kwwwwwvvkk..'],
    'last': ['......kK..', '....kkkKK.', '...kkkkkk.']}

# the red-winged blackbird on its stem, heading left: k black, K its blue edge, r red shoulder, y yellow edge, b bill, f foot
BIRD_INKS = dict(k=('sd_steel', 0.4), K=('sd_steel', 2.6), r=('sd_barn', 5.6), y=('sd_clover', 6.4), b=('sd_steel', 1.4), f=('sd_steel', 1.0))
BLACKBIRD = {'rest': ['.kkk....', 'bkkkk...', '..kkkkK.', '..krrkkK', '..kyykkk', '...kkkkk', '....f..kk'],
             'lean': ['........', '.kkk....', 'bkkkkkK.', '..krrkkK', '..krrykk', '...kyykkk', '....f...k'],
             'call': ['b.......', '.bkk..K.', 'bbkkkrrK', '..krrrrk', '..krrryk', '...yyykkk', '....f..kkk']}

# white pelicans at rest, far off: w white, v lilac, y bill, k wing tip
PELICANS = [['....ww....', '..yyww....', '.yy.ww....', 'yy..wwwwv.', 'y..wwwwwvv', '...wwwwwv.', '....vvvv..'], ['...ww..', '.yyww..', 'yy.wwv.', 'y.wwwwv', '...vvv.'], ['..ww..', '.yww..', 'yy.wwv', '..vvv.']]
PELICAN_INKS = dict(w=('sd_white', 9.0), v=('sd_white', 4.6), y=('sd_lamp', 5.8))

# ---- the picture

PLAN = {
    True: dict(rose=[(57, 21, 12), (59, 35, 9), (61, 13, 14)], sky=[(0, 0.5), (8, 2.0), (14, 4.5), (18, 6.75), (22, 8.75)], glow=(8, 20, 20, 1.8, 0.5), sun=(8.5, 17.5, 4.2), shore=21,
               bands=[(23, 4.6), (25, 6.6), (28, 7.6), (31, 6.4), (35, 5.0), (41, 4.0), (48, 3.1), (56, 2.4)],
               start=15, gap=(12, -3), foot=52, run=('run a', 'run b'), up=(1, -1),
               pelicans=[(24, 27), (36, 25), (45, 26)], bird=(51, 17),
               path=[(23, 6, 6), (24, 3, 9), (26, 5, 9), (27, 2, 5), (28, 7, 7), (30, 3, 9), (32, 5, 8), (33, 3, 5), (35, 4, 8), (36, 8, 4), (38, 2, 8), (40, 5, 6), (42, 1, 7), (45, 4, 6), (48, 1, 6), (52, 3, 6), (56, 1, 5), (60, 3, 6)]),
    False: dict(rose=[(56, 27, 13), (59, 12, 9), (61, 34, 12)], sky=[(0, 2.0), (12, 2.75), (20, 4.25), (25, 6.5), (30, 8.75)], glow=(5, 28, 17, 1.6, 0.5), sun=(6.5, 26, 3.6), shore=29,
                bands=[(31, 4.6), (33, 6.6), (35, 7.4), (37, 6.2), (40, 5.0), (45, 4.0), (51, 3.2), (58, 2.5)],
                start=14, gap=(11, -2), foot=53, run=('small a', 'small b'), up=(0, 0),
                pelicans=[(31, 34), (42, 32), (21, 32)], bird=(55, 18),
                path=[(31, 4, 6), (32, 1, 8), (34, 4, 7), (35, 1, 6), (37, 2, 8), (38, 5, 4), (40, 1, 8), (42, 4, 6), (44, 1, 6), (47, 3, 6), (50, 0, 6), (54, 2, 5), (58, 1, 5), (62, 3, 5)])}

# cattails: (foot column, column and row of the tip, bend, length of the brown head)
STEMS = {True: [(61, 62.4, 5, 0.3, 10), (59, 56, 18, -0.8, 9), (56, 51, 29, 0.8, 8)],
         False: [(62, 62.4, 29, 0.2, 8), (60, 59.4, 19, -0.5, 8), (57, 53, 33, 0.6, 7)]}
# blades: (foot column, column and row of the tip, bend, how light)
BLADES = {True: [(59, 64, 28, 1.5, 1.4), (57, 52, 41, -1.5, 1.6), (62, 59, 24, 1.2, 1.8), (61, 64, 40, 0.8, 3.8), (55, 47, 48, -1.6, 2.6), (59, 58, 39, -0.8, 4.2)],
          False: [(60, 64, 30, 1.2, 1.4), (58, 54, 43, -1.2, 1.6), (62, 61, 27, 0.8, 1.8), (62, 64, 44, 0.6, 3.8), (56, 49, 50, -1.4, 2.6), (60, 59, 44, -0.6, 4.2)]}


def blade(T, foot, x1, y1, bend, light):
    """One long leaf from the bottom of the panel to its tip, lit on the sun's side."""
    for y in range(int(y1), N):
        u = (N - y) / (N - y1)
        x = foot + (x1 - foot) * u ** 1.5 + bend * math.sin(math.pi * u)
        T.dot(x, y, 'sd_grass', light + 1.6)
        if u < 0.72:
            T.dot(x + 1, y, 'sd_grass', light - 0.4)


def cattail(T, foot, x1, y1, bend, long):
    """A stem with its brown head and the thin spike above it."""
    for y in range(int(y1), N):
        u = (N - y) / (N - y1)
        x = foot + (x1 - foot) * u + bend * math.sin(math.pi * u)
        d = y - int(y1)
        if d < 2:
            T.dot(x, y, 'sd_hide', 6.0)
        elif d < 2 + long:
            for q, s in ((-1, 5.6), (0, 3.8), (1, 2.0)):
                if q != -1 or 2 < d < 1 + long:
                    T.dot(x + q, y, 'sd_hide', s)
        else:
            T.dot(x, y, 'sd_grass', 5.2)


def lake(T, P):
    """The water: level bands with broken edges, the sky turned over; rose streaks, and the sun's path."""
    top = P['bands'][0][0]
    s = np.full((N, N), float(P['bands'][0][1]))
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + np.floor(3 * vn(XX / 9.0, YY * 0.9, 1.0, 5)) - 1, step, s)
    T.put(YY >= top, 'sd_water_evening', s)


def sunpath(T, P, k):
    """The broken gold path under the sun: level pieces laid by hand, each swelling a little once a loop."""
    for i, (y, x, long) in enumerate(P['path']):
        lift = 0.4 * math.sin(2 * math.pi * k / FRAMES + 1.9 * i)
        fade = 10.0 - 1.6 * i / len(P['path']) + lift
        for q in range(x, x + long):
            T.dot(q, y, 'sd_water_evening', fade - (1.1 if q in (x, x + long - 1) else 0))


# ---- the race

LAP = FRAMES // 2             # each bird changes on every second frame, the near one on even frames and the far one on odd ones, so only one moves at a time
RUN_IN, STEP = 17, 3          # the pose at which the race starts, and the columns it covers a pose


def place(p, late):
    """What one grebe does at pose p of its LAP: (drawing, columns from its place in pose 0). late: 1 for the farther bird, which rises and dives a pose behind."""
    q = (p - late) % LAP
    if p < 4 + late:
        return 'run', -STEP * p
    if q in (4, 5, 6):
        return ('lunge', 'back', 'last')[q - 4], -STEP * (3 + late) + (-1, 2, 5)[q - 4]
    far = STEP * (LAP - RUN_IN)
    if q == 12:
        return 'head', far + 4
    if q in (13, 14):
        return 'swim', far + (3, 2)[q - 13]
    if q == 15:
        return 'half', far + 1
    if q >= 16:
        return 'run', STEP * (LAP - max(p, RUN_IN))
    return None, 0


# drops thrown back by the feet, by age
SPLASH = [['.......q..', '....r...q.', '..r..q.r..', '.rq.rr.q..', 'rrrrrqrrq.'], ['......r..q', '..q..q....', '.r.rr.qr..', 'rrrqrrrrq.'], ['.....q..q.', '.q.rr.q...', 'pqrqqrqpq.'], ['..p..p.p..', '.oqpqoqpo.'], ['..oo.po.o.'], ['...n..n...']]
# the water thrown up where a bird goes under
PLUNGE = {'back': ['..q.........', 'q...r.......', '.rq.r...q...', 'rrrqrr.rr.q.', '.prrrqrrrrp.'], 'last': ['q......q....', '..q..q....q.', '.rrq.rr.rq..', 'prrrqrrrqrrp']}


def splash(T, x, foot, age, light=0.0):
    """Drops thrown back by the feet, settling where they were raised."""
    T.sprite(SPLASH[age], int(x), foot + (1 if age > 3 else 0), {c: ('sd_water_evening' if c in 'no' else 'sd_white', s) for c, s in zip('nopqr', (5.4, 6.4, 5.6 - 0.5 * (age > 2), 7.2 - 0.8 * (age > 1), 9.2 - 0.9 * age))}, light=light)


def ring(T, x, row, age):
    """A ring where a bird went under: a near and a far arc only, spreading and fading into the water."""
    a = 3.6 + 0.75 * age
    b = a * 0.34
    for side, light in ((-1, 2.6), (1, 4.2)):
        for c in range(int(math.ceil(x - 0.93 * a)), int(x + 0.93 * a) + 1):
            y = int(round(row + side * b * math.sqrt(1 - ((c - x) / a) ** 2)))
            if 0 <= c < N and 0 <= y < N:
                T.dot(c, y, 'sd_water_evening', min(9.5, T.step[y, c] + light * (1 - age / 9.0)))


def reflect(T, x, foot, wide):
    """A grebe's broken reflection: level pieces, white toward the sun and slate behind."""
    for d, a, long, dark in ((1, 7, 4, 4), (2, 5, 6, 5), (4, 5, 5, 4), (5, 7, 2, 4), (7, 4, 4, 4), (9, 6, 3, 2)):
        a, long = round(a * wide), round(long * wide)
        for q in range(long + dark):
            T.dot(x + a + q, foot + d, *(('sd_water_evening', 5.4 - 0.12 * d) if q < long else ('sd_water_evening', 1.4 + 0.1 * d)))


def grebes(T, P, k):
    """Both grebes, the farther one first, with their splashes, reflections and rings."""
    big = P['run'][0] == 'run a'
    for late in (1, 0):
        p = (k - late) % FRAMES // 2
        dx, dy = (P['gap'][0] * late, P['gap'][1] * late)
        x0, foot = P['start'] + dx, P['foot'] + dy
        under = x0 - STEP * (3 + late) + 8
        for age in range(9):                       # rings after the dive
            if p == 6 + late + age:
                ring(T, under, foot - late, age)
        pose, sx = place(p, late)
        for age in (5, 4, 3, 2, 1, 0):                # the water thrown up by the feet
            q = p - age
            if place(q % LAP, late)[0] == 'run':
                splash(T, x0 + place(q % LAP, late)[1] + (15 if big else 12), foot + 1, age)
        if pose is None:
            continue
        name = P['run'][(p + late) % 2] if pose == 'run' else pose
        rows = GREBE[name]
        if pose == 'run':
            reflect(T, x0 + sx, foot, 1.0 if big else 0.8)
        T.sprite(rows, x0 + sx, foot, GREBE_INKS)
        if pose in PLUNGE:
            T.sprite(PLUNGE[pose], x0 + sx - 2, foot + 1, dict(q=('sd_white', 8.0), r=('sd_white', 9.4), p=('sd_white', 6.4)))


# the blackbird by pairs of frames: it leans, flares its shoulder and calls twice while the lake is empty
CALLS = {8: 'lean', 9: 'call', 10: 'call', 11: 'lean', 12: 'call', 13: 'call', 14: 'call', 15: 'lean'}


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    x, y, r = P['sun']
    d = np.hypot(XX - x, YY - y)
    T.put(d < r, 'sd_dawn', 10.0)
    top = P['shore'] + np.floor(2.2 * vn(XX, 0 * XX, 13.0, 8)) - 1
    T.put(YY >= top, 'sd_prairie', np.where(YY <= top, 7.0, 4.4))
    lake(T, P)
    sunpath(T, P, k // 3 * 3)
    for rows, (x, foot) in zip(PELICANS, P['pelicans']):
        T.sprite(rows, x, foot, PELICAN_INKS)
        for q in range(3, len(rows[0]) - 1):
            T.dot(x + q, foot + 1, 'sd_water_evening', 8.8)
    for y, x, long in P['rose']:                   # rose streaks of the sky in the near water
        for q in range(x, x + long):
            T.dot(q, y, 'sd_water_evening', 5.6)
    grebes(T, P, k)
    for b in BLADES[art][:3]:
        blade(T, *b)
    for s in STEMS[art]:
        cattail(T, *s)
    for b in BLADES[art][3:]:
        blade(T, *b)
    T.sprite(BLACKBIRD[CALLS.get(k // 2, 'rest')], *P['bird'], BIRD_INKS)
    uncross(T)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'grebes')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('sd_dawn', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
