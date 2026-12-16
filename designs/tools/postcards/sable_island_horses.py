"""sable-island-horses: wild horses on the dunes of Sable Island on a bright windy evening, from the Nova Scotia series.

The picture. The last hour of a bright windy evening, the sun low on the right and off the panel. The island is a thin crescent of pale sand and marram: it starts under our feet, bends over two dunes and runs out to
the left as a spit, with blue sea and level lines of surf on both sides and nothing else out to the horizon. Four horses, each in its own pose: a bay near us, a chestnut with a pale mane against the sea, a near-black one
on the far dune against the sky, and a dark bay out on the spit. Along the inner beach, far below, grey seals lie in loose groups at the water's edge: one asleep, one on its side with both ends up, one looking up at the horses, one out to sea.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A gust runs along the island from the right: it bends the grass and lifts each mane and tail in turn. The far horse turns, walks a few steps
along the spit, looks out to sea, turns and walks back. The near bay lowers its head to graze and lifts it. One seal hitches down into the water and swims off, and later another comes out and lies down in its place.

The face. The horizon lies lower (lower), so that clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

Sky, sea, surf and Tones come from the opener, lupin_road.py. New and worth copying: horse (two sizes, BIG and MID, with loose manes and tails in three states of wind), SMALL (a far horse that walks and turns), dune
(sand and marram from one crest line), blade and tuft (separate arching blades), gusts, shadow (a sprite's long shadow laid on sand and grass), and SEAL."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sable-island-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Sable Island", "category": "nature",
        "description": "Wild horses on the grassy dunes of Sable Island, manes blowing in the evening wind, grey seals along the beach and nothing but "
                       "ocean around. #novascotia #horses #pixelart"}
# the series' day pair, dark on pale: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')

pk.register_ramps({
    # evening sky: periwinkle (0-2), lilac (3-4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ns_evening': pk.make_ramp(['#7C90DC', '#A8A4E4', '#D6B2DE', '#FAB8B8', '#FFCC90', '#FFEEB4']),
    # this design's own. Evening sea: deep blue (0-2), clear blue (3-4), blue lilac (5-6), rose silver (7-8), gold shine (9-10)
    'ns_sable_sea': pk.make_ramp(['#2A4496', '#3C68B8', '#6090D4', '#9CB2E0', '#E0C4D8', '#FFE6C2']),
    # pale sand: violet shade (0-2), mauve (3-4), rose (5-6), peach gold (7-8), cream (9-10)
    'ns_sable_sand': pk.make_ramp(['#4E4C94', '#8270B4', '#BC94C2', '#F0BAAC', '#FFDCAA', '#FFF4D2']),
    # marram grass: violet blue (0-1), teal (2-3), green (4-5), gold green (6-7), gold to cream (8-10)
    'ns_sable_grass': pk.make_ramp(['#2C3A74', '#2A6478', '#3E8E68', '#8ABC52', '#DCD85E', '#FFF4A4']),
    # coats, each from violet shade to the sun on its edge: bay, chestnut, near-black
    'ns_sable_bay': pk.make_ramp(['#2E1838', '#5A2434', '#8E3A2C', '#C0602E', '#EC9A50', '#FFD490']),
    'ns_sable_chestnut': pk.make_ramp(['#5A2440', '#93382E', '#C85A2A', '#EE8A3C', '#FFBE70', '#FFE6B0']),
    'ns_sable_black': pk.make_ramp(['#18122E', '#2A2146', '#40325C', '#6A4A6C', '#B47C78', '#F4BC90']),
    # grey seals, warm: violet (0-2), mauve grey (3-4), silver (5-6), pale silver (7-8), cream (9-10)
    'ns_sable_seal': pk.make_ramp(['#40365A', '#6E6274', '#9E9290', '#CDC0B2', '#F4E6CC', '#FFF8E4']),
})
FINE = ('ns_evening', 'ns_sable_sand')          # ramps laid in quarter steps; the others in half steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


# ---- sky and sea (from the opener)

def sky(T, stops, glow=None, ramp='ns_evening'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud_bars(T, bars, ramp='ns_evening'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, lit on top."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.2 * (YY <= row - tall + 1) * (tall > 1), 2))


def sea(T, top, bands, ramp='ns_sable_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='ns_sable_sea', swell=0.9):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by `swell` steps once a loop, one row after the other: the sea glints."""
    for i, (y, marks, step) in enumerate(rows):
        for j, (x, long) in enumerate(marks):
            lift = swell * math.sin(2 * math.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


# ---- the horses, by hand, facing right, on one canvas a size: body with head, then mane, tail and legs laid on it. B coat, L back in the sun, R rim of sun on breast and face, D belly in shade,
# H head, h muzzle, e ear, k eye; M mane, m its lit strands; K near leg, F far leg, o hoof. The wind comes from the right, so manes and tails stream to the left.

BIG = {
    'up': ['....................e...',
           '..................HHH...',
           '.................HHkHR..',
           '................BHHHHHR.',
           '...............BBBBHHHHR',
           '.....LLLLL....BBBBB.Hhh.',
           '....LLLLLLLLLBBBBBR.....',
           '....BBBBBBBBBBBBBBR.....',
           '....BBBBBBBBBBBBBBR.....',
           '....BBBBBBBBBBBBBR......',
           '....BBDDDDDDDBBBB.......'],
    'nod': ['........................',
            '........................',
            '....................e...',
            '.................HHHH...',
            '...............BHHHkHR..',
            '.....LLLLL....BBBBHHHHR.',
            '....LLLLLLLLLBBBBB.HHHR.',
            '....BBBBBBBBBBBBBR..hh..',
            '....BBBBBBBBBBBBBBR.....',
            '....BBBBBBBBBBBBBR......',
            '....BBDDDDDDDBBBB.......'],
    'half': ['........................',
             '........................',
             '........................',
             '........................',
             '.....LLLLL.......e......',
             '....LLLLLLLLLBBBBHHR....',
             '....BBBBBBBBBBBBBHHHR...',
             '....BBBBBBBBBBBBB.HkHR..',
             '....BBBBBBBBBBBBB..HHhR.',
             '....BBBBBBBBBBBBR...hh..',
             '....BBDDDDDDDBBBB.......'],
    'low': ['........................',
            '........................',
            '........................',
            '........................',
            '.....LLLLL..............',
            '....LLLLLLLLLBB.........',
            '....BBBBBBBBBBBBB.......',
            '....BBBBBBBBBBBBBBB.....',
            '....BBBBBBBBBBBBBBBe....',
            '....BBBBBBBBBBBBR.HHR...',
            '....BBDDDDDDDBBB..HkR...',
            '..................HHR...',
            '..................Hhh...',
            '...................hh...']}
BIG_LEGS = {'stand': ['....KKK.F.....FKK.......', '....KK..F.....F.KK......', '...KK...F.....F.KK......', '...oo...o.....o.oo......'],
            'square': ['....KKKF......KKF.......', '....KK.F......KKF.......', '....KK.F......KK.F......', '....oo.o......oo.o......']}
# mane and tail in three states: 0 in the steady wind, 1 lifting, 2 streaming in the gust
BIG_MANE = {
    'up': [['...................M....', '.................MM.....', '...............mMM......', '..............MMM.......', '.............mMMM.......', '............MMMM........', '...........m.MM.........'],
           ['.................mMM....', '...............mMMM.....', '.............m.MMM......', '............mMMMM.......', '..........m..MMM........', '...........mMMM.........', '.............MM.........'],
           ['...............mMMMM....', '.............mm.MMM.....', '...........mmMMMM.......', '..........m..MMMM.......', '.........mmMMMM.........', '............MMM.........', '.............M..........']],
    'nod': [['', '', '..................MM....', '...............mMMM.....', '..............MMMM......', '.............mMMM.......', '............MMMM........', '...........m.MM.........'],
            ['', '', '................mMMM....', '..............mMMMM.....', '............mMMMM.......', '..........m..MMM........', '...........mMMM.........', '.............MM.........'],
            ['', '', '..............mMMMM.....', '............mm.MMMM.....', '..........mmMMMM........', '.........m..MMMM........', '..........mMMM..........', '.............M..........']],
    'half': [['', '', '', '', '...............MM.......', '.............MMMMM......', '............m.MMMMM.....', '...............MMm......', '................m.......'],
             ['', '', '', '..............mMM.......', '..............MMMM......', '............mMMMMM......', '..............MMMM......', '...............MM.......', '................m.......'],
             ['', '', '............mm.MM.......', '.............mMMMM......', '............mMMMMM......', '..............MMMM......', '...............MM.......', '...............m........']],
    'low': [['', '', '', '', '', '.............MMM........', '............MMMMMM......', '...........m.MMMMMM.....', '..............M.MMM.....', '................m.......'],
            ['', '', '', '', '.............mMM........', '............mMMMMM......', '...........m.MMMMMM.....', '..............MMMM......', '...............m........'],
            ['', '', '', '...........mm.M.........', '..........m.MMMMM.......', '...........mMMMMMM......', '.............MMMMM......', '...............MM.......']]}
BIG_TAIL = [['', '', '', '', '', '...MM...................', '..MMM...................', '.MMM....................', '.MMm....................', 'MMm.....................', 'MM......................', 'M.m.....................', 'm.......................'],
            ['', '', '', '', '', '..MMM...................', '.MMM....................', 'MMMm....................', 'MMm.....................', 'Mm......................', 'm.......................'],
            ['', '', '', '', '', 'mMMMM...................', 'MMMM....................', 'MMmm....................', 'mM......................', 'm.......................']]

MID = {
    'up': ['................e.',
           '..............HHH.',
           '.............HHkHR',
           '............BHHHHHR',
           '...........BBBB.Hhh',
           '....LLLL..BBBBR...',
           '...LLLLLLBBBBBR...',
           '...BBBBBBBBBBBR...',
           '...BBBBBBBBBBBR...',
           '...BDDDDDDBBB.....'],
    'nod': ['..................',
            '................e.',
            '..............HHH.',
            '............BHHkHR',
            '...........BBBHHHR',
            '....LLLL..BBBB.hhh',
            '...LLLLLLBBBBR....',
            '...BBBBBBBBBBBR...',
            '...BBBBBBBBBBR....',
            '...BDDDDDDBBB.....']}
MID_LEGS = {'stand': ['...KK.F...FKK.....', '...K..F...F.K.....', '..KK..F...F.K.....', '..oo..o...o.oo....'],
            'square': ['...KKF....KKF.....', '...K.F....K.F.....', '...K.F....K.F.....', '...oo.o...oo.o....']}
MID_MANE = {
    'up': [['...............M..', '.............MM...', '...........mMM....', '..........MMM.....', '.........mMMM.....', '........m.MM......'],
           ['.............mMM..', '...........mMMM...', '.........m.MMM....', '........mMMMM.....', '.........MMM......', '..........M.......'],
           ['...........mMMMM..', '..........m.MMM...', '........mMMMMM....', '.......m..MMM.....', '........mMMM......', '..........M.......']],
    'nod': [['', '..............MM..', '...........mMMM...', '..........MMMM....', '.........mMMM.....', '........m.MM......'],
            ['', '............mMMM..', '..........mMMMM...', '........m.MMM.....', '.......mMMMM......', '..........M.......'],
            ['', '..........mMMMM...', '........mm.MMMM...', '.......m.MMMM.....', '........MMMM......', '..........M.......']]}
MID_TAIL = [['', '', '', '', '', '..MM..............', '.MMM..............', '.MM...............', 'MMm...............', 'MM................', 'Mm................', 'm.................'],
            ['', '', '', '', '', '.MMM..............', 'MMM...............', 'MMm...............', 'Mm................', 'm.................'],
            ['', '', '', '', 'm.................', 'MMMM..............', 'MMm...............', 'Mm................', 'm.................']]
# the far one, that walks
SMALL = {
    'up': ['.........e..', '.......MHHR.', '......MBBHHR', '.....MMBBRHh', '.LLLLMBBBR..', 'MBBBBBBBB...', 'MBBBBBBBB...', 'M.DDDDDB....'],
    'legs': [['.KK.F.FKK...', '.K..F.F.K...', 'K...F.F..K..'], ['.KKF..FK....', '.K.F..F.K...', '.K.F..F.K...'], ['.KKF..FK....', '..KF..FK....', '..KF..FK....'], ['.KKF..FK....', '.K.F..F.K...', '.K.F..F.K...']],
    'turn': ['......e.....', '....MHHR....', '...MBBHHR...', '...MBBRHh...', '..LBBBR.....', '.MBBBB......', '.MBBBB......', '..DDDB......', '..KF.K......', '..KF.K......', '..KF.K......']}


def coat(ramp, mane, lit, light=0.0):
    """The legend of a horse: the ramp of its coat, its mane's and tail's (ramp, step), and the steps of their lit strands."""
    r = 'ns_sable_' + ramp
    return dict(B=(r, 4.4 + light), L=(r, 6.6 + light), R=(r, 8.0 + light), D=(r, 2.2), H=(r, 4.8 + light), h=(r, 1.8), e=(r, 3.0), k=(r, 0.0), M=mane, m=lit, K=(r, 3.0 + light), F=(r, 1.6), o=(r, 0.8))


COATS = {'bay': coat('bay', ('ns_sable_black', 1.4), ('ns_sable_black', 4.6)), 'chestnut': coat('chestnut', ('ns_sable_sand', 7.6), ('ns_sable_sand', 9.2)),
         'black': coat('black', ('ns_sable_black', 0.8), ('ns_sable_black', 4.4)), 'dark': coat('bay', ('ns_sable_black', 1.0), ('ns_sable_black', 3.6), -1.0)}


def horse(T, size, look, x, foot, head='up', legs='stand', wind=0, flip=False):
    """One horse: x the column of its canvas's left edge, foot the row it stands on; wind: the state of its mane and tail."""
    S, L_, M_, T_ = (BIG, BIG_LEGS, BIG_MANE, BIG_TAIL) if size == 'big' else (MID, MID_LEGS, MID_MANE, MID_TAIL)
    ink, w = COATS[look], 19 if size == 'mid' else 24
    top = foot - len(L_[legs]) - len(S['up']) + 1
    px = [(x + (w - 1 - i if flip else i), top + j) for j, row in enumerate(S[head] + L_[legs]) for i, ch in enumerate(row) if ch in ink]
    shadow(T, px, foot)
    for rows, at in ((T_[wind], top), (L_[legs], foot - len(L_[legs]) + 1), (S[head], top), (M_[head][wind], top)):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in ink:
                    T.dot(x + (w - 1 - i if flip else i), at + j, *ink[ch])


# ---- the island

# the island in plan, as edges on the panel: a long thin crescent that starts under our feet, bends away to the right and then runs out to the left, sea on both sides. (column, row), far tip first
PLAN = {
    True: dict(
        horizon=23, sky=[(0, 0.0), (10, 0.5), (16, 2.5), (20, 5.0), (23, 7.75)],
        bars=[(3, 25, 6, 2, 5.0), (40, 60, 4, 2, 4.5), (33, 50, 10, 1, 6.0)],
        bands=[(23, 7.25), (25, 5.5), (28, 4.5), (33, 3.5), (41, 2.5), (51, 1.5)],
        inner=[(0, 28), (6, 29.6), (14, 30.2), (18.4, 31.6), (18.6, 33.6), (15.6, 36.6), (11.6, 40.4), (8, 45), (5.4, 50), (3.6, 56), (3, 64)],
        beach=[(26, 1), (30, 2), (34, 6), (42, 10), (50, 14), (58, 14), (64, 13)],
        outer=[(0, 25.4), (12, 25.6), (24, 26.4), (34, 28), (41, 31), (45, 35), (47, 40), (49, 46), (50, 64)],
        far=[(4, 27), (9, 26), (15, 26.4), (21, 25.6), (28, 26.6), (34, 28), (40, 31)],
        mid=[(20, 42), (23, 37.8), (27, 34.8), (32, 33.4), (39, 33.2), (43, 34.8), (46, 38), (48, 42), (50, 47)],
        near=[(13, 62), (18, 57), (24, 53.4), (31, 50.6), (38, 48), (46, 46.8), (54, 47), (61, 48.8), (66, 51)],
        black=(25, 34), chestnut=(39, 48), bay=(19, 61), walker=(12, 29),
        blow=[(38, 66), (40, 60), (45, 56), (52, 53.6), (59, 54), (66, 56), (66, 66)],
        tufts=[(62, 57, 6, 4), (48, 60, 7, 4), (60, 65, 13, 6), (50, 66, 9, 5), (41, 65, 6, 3), (22, 67, 7, 4)],
        rest=(9, 45), seals=[(18, 33, 'far', 'dark'), (14, 38, 'far', 'dark'), (10, 52, 'watch', 'dark'), (4, 55, 'asleep', 'cream'), (5, 62, 'watch', 'silver', True)],
        surf=[(26, [(47, 5), (56, 6)], 9.4), (29, [(52, 5), (60, 4)], 9.4), (32, [(57, 7)], 9.4), (31, [(2, 7), (12, 4)], 8.8), (35, [(0, 5), (8, 5)], 9.0), (40, [(1, 6)], 9.0)],
    ),
}


def lower(y):
    """A row of the art version's sea and land, moved to where it lies on the face, whose horizon is lower."""
    return 32 + (y - 23) * 31 / 40.0


F = dict(PLAN[True])
PLAN[False] = dict(
    F, horizon=32, sky=[(0, 0.75), (16, 1.0), (23, 2.5), (28, 5.0), (32, 7.75)], bars=[], bands=[(round(lower(y)), s) for y, s in F['bands']],
    **{k: [(x, lower(y)) for x, y in F[k]] for k in ('inner', 'outer', 'far')}, beach=[(lower(y), w) for y, w in F['beach']],
    mid=[(20, 48), (23, 44.8), (27, 42.4), (32, 41.4), (39, 41.2), (43, 42.6), (46, 45), (48, 48), (50, 52)],
    near=[(13, 64), (18, 61), (24, 58), (31, 55), (38, 51.6), (46, 50), (54, 50.2), (61, 52), (66, 54)],
    black=(25, 42), chestnut=(40, 51), bay=(19, 62), walker=(12, 38),
    seals=[(18, 40, 'far', 'dark'), (14, 43, 'far', 'dark'), (10, 54, 'watch', 'dark'), (4, 57, 'asleep', 'cream'), (4, 63, 'watch', 'silver', True)], rest=(8, 48),
    surf=[(34, [(47, 5), (56, 6)], 9.4), (36, [(52, 5), (60, 4)], 9.4), (39, [(57, 7)], 9.4), (38, [(2, 7), (12, 4)], 8.8), (41, [(0, 5), (8, 5)], 9.0), (45, [(1, 6)], 9.0)],
    blow=[(38, 66), (40, 62), (45, 59), (52, 57.6), (59, 58), (66, 59), (66, 66)],
    tufts=[(62, 59, 5, 4), (49, 62, 6, 4), (60, 66, 11, 6), (51, 67, 8, 5), (42, 65, 5, 3), (22, 67, 5, 3)])


def wind(p, x):
    """The gust at pose p over column x, 0 to 1: one a loop, running along the island from the right, up quickly and dying slowly."""
    t = p - 6 - 9.0 * (N - x) / N
    return float(ease(t / 2.5) if t < 2.5 else 1 - ease((t - 4.0) / 5.0))


def gusts(p):
    return np.array([[wind(p, x + 0.5 * y) for x in range(N)] for y in range(N)])


def blade(T, x, foot, tall, lean, step, gust=0.0):
    """One blade of marram: up from its foot and over to the left in one arch, more in the gust; its tip in the sun."""
    reach = lean + gust * 0.45 * tall
    up = tall - gust * 0.2 * tall
    n = int(tall * 2)
    for j in range(n + 1):
        u = j / n
        T.dot(x - reach * u ** 1.9, foot - up * (u - 0.22 * u ** 3), 'ns_sable_grass', whole(step + 5.6 * u ** 1.2, 2))


def tuft(T, x, foot, tall, seed, gust, step=3.4, many=6):
    """A tuft of marram: separate blades of unlike length from one foot, all leaning one way."""
    for i in range(many):
        h = tall * (0.55 + 0.55 * _hash(float(i), 1.0, seed))
        blade(T, x + (i - many / 2) * 1.7, foot, h, h * (0.35 + 0.35 * _hash(float(i), 2.0, seed)), step + 1.2 * (_hash(float(i), 3.0, seed) - 0.5), gust)


def streaks(size, seed):
    """Fine streaks that lean to the left as the grass does, 0 to 1."""
    return vn(XX - 0.75 * YY, YY * 0.28, 1.5 * size, seed)


def dune(T, crest, inside, seed, sand=7.4, cover=0.5, size=1.0, reach=5.0, bare=None):
    """One dune: pale sand lit from the right and violet where it turns away to the left, marram on its crest and in patches down its side. crest: its skyline; cover: how much grass; reach: rows it covers below the crest."""
    top = np.round(curve(crest, XX))
    on = inside & (YY >= top) & (XX >= crest[0][0]) & (XX <= crest[-1][0])
    d = YY - top
    climb = np.clip(curve(crest, XX - 2) - curve(crest, XX + 2), -2.5, 2.5)          # above 0 where the crest climbs to the right, so that it faces away from the sun
    fold = vn(XX * 0.5 + YY * 0.45, YY * 0.9 - XX * 0.22, 5.0 * size, seed)
    s = sand - 0.9 * np.clip(climb, 0, 2) - 0.07 * d - 2.6 * (fold < 0.33)
    T.put(on, 'ns_sable_sand', whole(s, 1))
    g = vn(XX * 0.45 + YY * 0.5, YY * 0.8, 4.5 * size, seed + 3) + 0.55 * np.exp(-(d / reach) ** 2)
    g = g + 0.22 * (streaks(size, seed + 4) - 0.5)
    grass = on & (g > 1 - cover)
    if bare is not None:
        grass &= ~bare
    above = grass & ~np.roll(grass, 1, 0)
    t = 6.2 - 0.5 * np.clip(climb, 0, 2) - 0.10 * d + 3.0 * (streaks(size, seed + 5) - 0.5)
    T.put(grass, 'ns_sable_grass', whole(np.clip(np.where(above, t + 1.6, t), 2, 9), 1))
    foot = on & ~grass & np.roll(grass, 1, 0)                       # the violet shade at the lower edge of each patch
    T.put(foot, 'ns_sable_sand', whole(s - 2.2, 1))
    for x, y in zip(*np.where(above.T)):                             # blades that stand above the edge, all bent one way
        if _hash(float(x), float(y), seed) > 0.45:
            T.dot(x - 1, y - 1, 'ns_sable_grass', 6.5 + 1.5 * _hash(float(x), 1.0, seed))
    return on


def shadow(T, px, foot, long=1.7, fall=0.22):
    """The long violet shadow of what stands on row foot: it lies on sand and grass to the left and a little toward us. px: its pixels."""
    seen = np.zeros((N, N), bool)
    for x, y in px:
        h = foot - y
        for q in (0.0, 0.5):
            sx, sy = int(round(x - long * (h + q))), int(round(foot + fall * (h + q)))
            if 0 <= sx < N and 0 <= sy < N:
                seen[sy, sx] = True
    for name, less in (('ns_sable_sand', 3.4), ('ns_sable_grass', 2.4)):
        if name in T.names:
            on = seen & (T.name == T.index(name))
            T.step[on] = np.clip(T.step[on] - less, 1, 10)


# grey seals by hand, facing right: smooth fat bodies, widest in front, a round head lifted clear of the neck, two tips to the tail, one short fore flipper. l back in the sun, g coat, o spots,
# b pale belly, n eye and nose, f flipper; 'banana' lies on its side with both ends up, 'watch' looks up at the horses, 'asleep' is flat, 'hitch' humps its back to move; 'far' ones are plump commas
SEAL = {'banana': ['g.......ll.', 'gg.....lgng', '.gg..llggg.', '.ggggogggb.', '...ggggbb..'],
        'watch': ['......ll.', '.....lgng', '....lggg.', 'g.llgggb.', 'ggggogggb', '.gggggff.'],
        'asleep': ['g..llll....', 'ggggggggll.', '.ggoggggfgg', '..ggggffgb.'],
        'hitch': ['...lll.ll.', '..lgggggngg', 'ggggoggggb.', 'g.gggggff..'],
        'far': ['...gn', 'g.lg.', '.ggg.'], 'head': ['.ll', 'ggn']}


def pelt(l, g, o, b, f):
    r = 'ns_sable_seal'
    return dict(l=(r, l), g=(r, g), o=(r, o), b=(r, b), n=(r, 0.0), f=(r, f))


PELTS = {'silver': pelt(4.3, 2.8, 2.0, 5.6, 1.5), 'cream': pelt(9.2, 7.6, 6.2, 9.0, 5.0), 'dark': pelt(3.4, 1.5, 0.8, 4.0, 0.6)}


def seal(T, x, y, pose, look='silver', flip=False):
    """A seal, its lowest row on row y: a soft violet shadow on the sand under it and to its left; where it lies over the sea its lowest row is under water."""
    rows, ink = SEAL[pose], PELTS[look]
    w, sand, sea_ = max(len(q) for q in rows), T.index('ns_sable_sand'), T.index('ns_sable_sea')
    px = [(x + (w - 1 - i if flip else i), y - len(rows) + 1 + j, ch, j == len(rows) - 1) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in ink]
    px = [q for q in px if 0 <= q[0] < N and 0 <= q[1] < N]
    low = [q for q in px if q[3] and not (T.name[q[1], q[0]] == sea_ and T.step[q[1], q[0]] < 9)]
    for i, j, _, _ in low:
        for sx, sy in ((i, j + 1), (i - 1, j)):
            if 0 <= sx < N and 0 <= sy < N and T.name[sy, sx] == sand:
                T.step[sy, sx] = 4.2
    for i, j, ch, _ in [q for q in px if not q[3]] + low:
        T.dot(i, j, *ink[ch])


def traveller(T, P, p):
    """The seal of the story: it lies with head and tail raised, turns, hitches down into the water and swims off; a little later another comes out and hitches up to the same place."""
    (x, y), out = P['rest'], p < 17
    gone = p - 7 if out else 27 - p
    if gone <= 0:
        return seal(T, x, y, 'banana', flip=out and p >= 4)
    if gone < 6:
        return seal(T, x - gone, y, 'hitch' if gone % 2 else 'banana', flip=out)
    if gone < 9:
        q = x - gone + (0 if out else 2)
        T.sprite(SEAL['head'], q, y - 1, PELTS['dark'], flip=out)
        for i in (-1, 0, 2, 3):
            T.dot(q + i, y, 'ns_sable_sea', 9.0)


def land(P):
    """Which pixels are island: between the inner shore (the bay on the left) and the outer one."""
    return poly(P['outer'] + [(70, 70)] + P['inner'][::-1])


# the far horse's walk along the spit: at each pose how far it has gone to the left, which way it looks
WALK = {**{7 + i: (i, True) for i in range(7)}, **{20 + i: (6 - i, False) for i in range(7)}}


def walker(T, P, p):
    """The far horse: it stands, turns, walks a few steps out along the spit, stands looking out, turns and comes back."""
    x, y = P['walker']
    gone, left = WALK.get(p, (6, True) if 7 <= p < 20 else (0, False))
    if p in (6, 19):
        rows = SMALL['turn']
        gone = 0 if p == 6 else 6
    else:
        rows = SMALL['up'] + SMALL['legs'][gone % 4 if p in WALK else 1]
    T.sprite(rows, x - gone, y, COATS['dark'], flip=left)


GRAZE = {10: 'half', 11: 'half', 22: 'half', 23: 'half'}         # the bay lowers its head to graze and lifts it

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, A = PLAN[art], Tones()
    sky(A, P['sky'])
    cloud_bars(A, P['bars'])
    sea(A, P['horizon'], P['bands'])
    isle = land(P)
    A.put(isle, 'ns_sable_sand', 7.6)
    rows, wide = zip(*P['beach'])
    ix, iy = zip(*P['inner'])
    out = XX - np.interp(YY, iy, ix) + 2 * (vn(XX, YY, 3.0, 6) - 0.5)
    beach = isle & (out < np.interp(YY, rows, wide))
    wet = isle & ~(np.roll(isle, 1, 1) & np.roll(isle, 2, 1) & np.roll(isle, -1, 0))
    A.put(wet, 'ns_sable_sand', 5.2)
    foam = ~isle & (YY > P['horizon'] + 2) & (np.roll(isle, -1, 1) | np.roll(isle, 1, 0) | np.roll(isle, -1, 0))
    A.put(foam, 'ns_sable_sea', 9.6)
    dune(A, P['far'], isle, 3, 7.4, 0.62, 0.7, 1.5, beach)
    dune(A, P['mid'], isle, 8, 7.2, 0.46, 1.0, 4, beach)
    A.put(beach & (A.name == A.index('ns_sable_sand')), 'ns_sable_sand', whole(6.2 + 0.8 * (vn(XX + 1.2 * YY, YY * 0.5, 5.0, 12) > 0.5), 1))
    A.put(wet, 'ns_sable_sand', 5.4)
    A.put(foam, 'ns_sable_sea', 9.6)
    uncross(A)
    _STILL[art] = A, isle, beach
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, isle, beach = still(art)
    T = Tones()
    over(T, A)
    dashes(T, P['surf'], p, swell=0.5)
    for q in P['seals']:
        seal(T, *q)
    traveller(T, P, p)
    state = lambda x: int(round(2 * wind(p, x)))
    walker(T, P, p)
    x, y = P['black']
    horse(T, 'mid', 'black', x, y, 'up', 'stand', state(x + 8))
    dune(T, P['near'], YY < N, 21, 6.6, 0.48, 1.5, 6, beach | poly([(x + 0.0, y) for x, y in P['blow']]) & (vn(XX - YY, YY, 2.5, 4) > 0.12))
    x, y = P['bay']
    horse(T, 'big', 'bay', x, y, GRAZE.get(p, 'low' if 12 <= p < 22 else 'nod'), 'square', state(x + 10))
    x, y = P['chestnut']
    horse(T, 'big', 'chestnut', x, y, 'up', 'stand', state(x + 10))
    for i, (x, y, tall, many) in enumerate(P['tufts']):
        tuft(T, x, y, tall, i + 2, wind(p, x), 2.2, many)
    im = np.zeros((N, N, 3))
    T.lay(im, lift=np.round(1.6 * gusts(p)), only=('ns_sable_grass',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'island')


if __name__ == '__main__':
    skies = {'windy evening': [(y, pk.shade('ns_evening', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
