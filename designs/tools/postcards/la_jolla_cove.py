"""la-jolla-cove: sea lions on the golden rocks above a small green cove at sunset, in the California series.

The picture. A high view down into a small steep bay. Honey sandstone cliffs in tilted beds run round it from the headland on the left to the
wall on the right, gold where they face the sun and plum where they turn away, with one sea cave and one narrow cleft at the
water. The water is clear green and glows over pale sand. Beyond it lies the open sea, with the sun low over it and a short
gold path. Two worn ledges slope into the water in front of us, and five sea lions lie about on them: one scratches its neck
with a hind flipper, one rests below it, one looks up at the pelicans, one lies on its back, and one sleeps with its chin on the rock
at the low end. Two snorkelers float in the cove.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: three brown pelicans glide over in a loose
line. A long swell comes in from the sea, lifts the snorkelers a pixel and runs up the ledges in a thin white line. The lowest
sea lion lifts its head, gets wet, humps two steps up the rock and flops down beside the one on its back, which waves a flipper. It slides
back as the rock dries, and the pelicans that come in next take the places of the first ones.

The face. The horizon lies lower and the cliff climbs in the right side column, so that the clock and the date sit on plain
sky. The pelicans fly under the date, over the sea, and pass behind the headland. Nothing at x 10-54 above row 28 changes.

Helpers to copy:
- beds and cliff: hand-laid planes that share one set of tilted beds; `jut` lets hard beds stand out at every corner of a plane.
- shelf: a near ledge with a sunlit top in two worn steps over a shaded, bedded face. tops in still(): how far each of its pixels lies
  from the water, for a swell running up it (RUN) and for wet rock that dries.
- BEAST and beast: nine sea lion drawings, 12 to 13 px, in brown on pale rock. DIVER: a snorkeler of 6 px. PELICAN: three sizes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'la-jolla-cove'
FRAMES, SPEED = 48, 200
META = {"title": "La Jolla Cove", "category": "nature",
        "description": "Sea lions sprawl on golden sandstone above La Jolla Cove at sunset, while two snorkelers drift in the clear green water "
                       "and pelicans glide over. #lajolla #sealions #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair, dark on pale
TEXT_MIN_LUMA = 0.34

SKY, SEA, COVE, ROCK = 'ca_lajolla_sky', 'ca_lajolla_sea', 'ca_lajolla_cove', 'ca_lajolla_rock'
SCRUB, LION = 'ca_lajolla_scrub', 'ca_lajolla_lion'
pk.register_ramps({
    # sunset sky: soft blue (0-2), cream (3-5), apricot gold (6-8), pale gold (9-10); safe behind the day pair at every step
    SKY: pk.make_ramp(['#6EA4D8', '#9CC4E0', '#E8DCCC', '#FFD498', '#FFBE68', '#FFE8A4']),
    # the open sea: blue (0-4), silver (5-6), the sun on it (7-10)
    SEA: pk.make_ramp(['#1E4E80', '#2C6C9A', '#5894B0', '#E0B898', '#FFCC70', '#FFF0B4']),
    # the cove over pale sand: deep green-blue (0-2), emerald (3-5), jade (6-7), light on the sand (8-10)
    COVE: pk.make_ramp(['#0C4462', '#0C6C76', '#109480', '#3CBE8C', '#98E0A0', '#ECF6C0']),
    # honey sandstone: plum shade (0-3), rust (4), honey (5-7), pale gold (8-10)
    ROCK: pk.make_ramp(['#3E2050', '#70405E', '#AC6A4C', '#DA9C4E', '#F6CC7C', '#FFF0BC']),
    # low scrub and palms: blue shade (0-2), deep green (3-5), lit leaf (6-8)
    SCRUB: pk.make_ramp(['#14203C', '#1C4444', '#3A6A3C', '#7C9440', '#D0C45C', '#FFE890']),
    # sea lions: wet black-brown (0-2), warm brown (3-5), tan (6-7), lit fur (8-10)
    LION: pk.make_ramp(['#241228', '#4A2630', '#7C4430', '#AC6E40', '#DCA868', '#FFE4B0']),
})
FINE = (SKY,)                         # ramps laid in quarter steps; the others in half steps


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


def poly(pts, push=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners. push: columns each pixel's rock juts out to the left."""
    on, x = np.zeros((N, N), bool), XX + push
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (x < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- the cliffs: hand-laid planes that share one set of tilted beds

# the beds from the top down: (rows, steps lighter or darker). A dark one is a soft bed worn back under the hard one over it.
BEDS = [(2.2, 0.8), (3.0, 0.0), (1.1, -2.2), (2.0, 1.0), (3.6, 0.2), (1.2, -1.2), (2.8, 0.6), (1.3, -2.6), (2.2, 1.0), (4.2, -0.2), (1.2, -2.0), (3.0, 0.4), (5.0, -0.4)]


def beds(y):
    """The bed each height belongs to and its tone; y: rows below the beds' own top line."""
    ends = np.cumsum([h for h, _ in BEDS])
    n = np.clip(np.searchsorted(ends, np.mod(y, ends[-1]), side='right'), 0, len(BEDS) - 1)
    return n, np.array([s for _, s in BEDS])[n]


def cliff(T, K):
    """K: top (a bent line the beds follow), planes (corners, step, strength of the beds, seed), caves and pockets."""
    y = YY - np.interp(XX, *zip(*K['top'])) + 0.8 * (vn(XX, YY, 7, 5) - 0.5)
    n, _ = beds(y)
    jut = np.round(2.4 * (_hash(n, 4, 8) - 0.5))         # a hard bed stands out at every corner, a soft one is worn back
    for pts, step, strong, seed in K['planes']:
        on = poly(pts, jut)
        low = max(r for _, r in pts)
        high = min(r for _, r in pts)
        n, tone = beds(y + 0.6 * _hash(0, 1, seed))
        block = _hash(np.floor((XX + 0.35 * YY + 9 * _hash(n, 1, seed)) / (4.5 + 4 * _hash(n, 2, seed))), n, seed) - 0.5
        s = step + strong * tone + 1.1 * block - 1.0 * np.clip((YY - high) / (low - high), 0, 1)
        T.put(on, ROCK, whole(np.clip(s, 0.6, 9.6), 2))
    for pts, step in K['caves']:                         # each one a hollow by hand: dark heart, then its lit sill if given
        T.put(poly(pts), ROCK, step)


def scrub(T, tufts):
    """Low wind-cut shrubs along the cliff top: (x, row of the foot, half width, rows, step)."""
    for i, (x, foot, wide, tall, step) in enumerate(tufts):
        h = foot - YY
        top = tall * np.sqrt(np.clip(1 - ((XX - x) / (wide + 0.4)) ** 2, 0, 1)) * (0.75 + 0.5 * vn(XX, 0 * XX, 1.6, i))
        on = (h >= 0) & (h < np.round(top))
        T.put(on, SCRUB, whole(np.clip(step - 2.6 + 3.0 * h / max(1, tall) - 0.22 * (XX - x), 0.6, 8.5)))


# a palm's head: a lit frond, b frond, d its shaded underside
PALM = {'tall': ['..bb.bb..',
                 '.lbbbbbb.',
                 'l.lbdbb.b',
                 'l.b.d.b.b',
                 '.l..d..b.'],
        'low': ['..b.bb..',
                'lbbbbbb.',
                'l.lbd..b',
                '.l..d.b.']}


def palm(T, kind, x, foot, tall, lean):
    """A palm: a thin leaning trunk and a ragged head of drooping fronds."""
    rows = PALM[kind]
    for j in range(tall):
        T.dot(x + lean * (j / tall) ** 2, foot - j, SCRUB, 1.0)
    T.sprite(rows, int(round(x + lean)) - rows[-1].index('d'), foot - tall + len(rows) - 1, dict(l=(SCRUB, 5.4), b=(SCRUB, 2.8), d=(SCRUB, 1.0)))


def shelf(T, L):
    """One near ledge: its sunlit top plane in a few worn steps, and its broken face in the shade, with the same tilted beds."""
    for pts, step, seed in L['face']:
        on = poly(pts)
        y = YY - np.interp(XX, *zip(*L['rim']))
        n, tone = beds(y + L.get('from', 0))
        block = _hash(np.floor((XX + 7 * _hash(n, 1, seed)) / (5 + 5 * _hash(n, 2, seed))), n, seed) - 0.5
        T.put(on, ROCK, whole(np.clip(step + 0.6 * tone + 1.0 * block - 0.06 * y, 0.4, 9), 2))
    for pts, step, seed in L['top']:
        on = poly(pts)
        s = step + 1.2 * (vn(XX + 2.2 * YY, YY * 2.0, 5.0, seed) - 0.5)
        T.put(on, ROCK, whole(np.clip(s, 1, 10), 1))
    for pts, step in L['lines']:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for x in range(int(x0), int(x1) + 1):
                T.dot(x, y0 + (y1 - y0) * (x - x0) / max(1, x1 - x0), ROCK, step)


# ---- water

def light_path(P, p):
    """The light's broken dashes on the water at pose p: {(x, row): strength 0..1}. P: the light's column (x), its rows
    (top, foot), its half width at both (half), a seed. Dashes lie on every second row, far ones touching; each slips a whole
    pixel out and back once a loop and brightens once, at a time of its own."""
    out = {}
    top, foot = P['rows']
    for r in range(top, foot + 1):
        t = (r - top) / max(1, foot - top)
        if r > top + 2 and (r - top) % 2:
            continue
        half = P['half'][0] + (P['half'][1] - P['half'][0]) * t
        h = float(_hash(r, 1, P['seed']))
        slip = int(round(1.3 * math.sin(2 * math.pi * (p / BEATS + h))))
        bright = 0.5 + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.37 * r))
        for n in range(3 if t > 0.3 else 1):
            q = (n - 1) * 0.9 * half if t > 0.3 else 0.0
            w = half * (0.95 if t <= 0.3 else 0.30 + 0.34 * float(_hash(r, n, P['seed'] + 1)))
            if t > 0.3 and float(_hash(r, n, P['seed'] + 2)) < 0.24:
                continue
            c = P['x'] + P.get('lean', 0) * t + q + 1.4 * (h - 0.5) + slip
            for x in range(int(round(c - w)), int(round(c + w)) + 1):
                if 0 <= x < N and 0 <= r < N:
                    out[x, r] = (0.72 + 0.28 * round(2 * bright) / 2) * (1 - 0.35 * t)
    return out


# ---- what is alive, drawn by hand. Sea lions face right: l lit back, m coat, s shade, b pale belly, n muzzle, k nose, eye and flippers, p lit flipper

BEAST = {
    # stretched out, its chin on the rock, seen a little from above
    'flat': ['...lllll.....',
             '.mmmmmmmmlll.',
             'ffmmmmmmmmmkn',
             'ffssssmmmmmnk',
             '......fffs...',
             '........ff...'],
    # at rest with its head just raised
    'rest': ['.........ll..',
             '........lmkn.',
             'f...llllmmmnk',
             'ffllmmmmmmm..',
             '.fmmmmmmmmm..',
             '..ssssssfff..',
             '.........fff.'],
    'head': ['.........ll..',
             '........lmkn.',
             '.......lmmmnk',
             '.......lmmm..',
             '..llllmmmmm..',
             '.lmmmmmmmmm..',
             'fmmmmmmmmmm..',
             'ff.sssssfff..',
             '.........fff.'],
    # humping along: its back arched, the chest thrown forward
    'hump': ['.........ll..',
             '...lll..lmkm.',
             '..lmmmllmmmnk',
             '.lmmmmmmmmm..',
             '.mmmmmmmmmm..',
             'fmms..smmmf..',
             'ff......fff..'],
    # on its back, belly to the sun, its flippers flung wide
    'back': ['......f....k.',
             '.....ff...nn.',
             '..bbbbfb..nm.',
             '.bbbbbbbbmmm.',
             'fmbbbbbbmmkm.',
             'ffmmmmmmmmm..',
             '.fssssssss...'],
    'wave': ['........f....',
             '.......ff....',
             '.......f...k.',
             '......ff..nn.',
             '..bbbbfb..nm.',
             '.bbbbbbbbmmm.',
             'fmbbbbbbmmkm.',
             'ffmmmmmmmmm..',
             '.fssssssss...'],
    # propped up, scratching its neck with a hind flipper
    'itch': ['........ll..',
             '.....f.lmkn.',
             '....ff.mmmnk',
             '...ff.lmmm..',
             '..fmmmmmmm..',
             '.mmmmmmmmm..',
             '.mmmmmmmmm..',
             'fmmsss.fff..',
             '........ff..'],
    'itch2': ['........ll..',
              '.......lmkn.',
              '...fff.mmmnk',
              '...ff.lmmm..',
              '..fmmmmmmm..',
              '.mmmmmmmmm..',
              '.mmmmmmmmm..',
              'fmmsss.fff..',
              '........ff..'],
    # half raised, nose to the sky
    'gaze': ['........nk..',
             '.......mnn..',
             '.......lkm..',
             '.......lmm..',
             '......lmmm..',
             '...lllmmmmm.',
             '.llmmmmmmmm.',
             'fmmmmmmmmm..',
             'ff.ssssffff.',
             '......ff....'],
}
BEAST_INK = dict(l=6.4, m=3.8, s=1.8, b=6.2, n=4.6, f=1.6, k=0.3)

# snorkelers: h hair, o snorkel, s a tanned back, w a blue swim shirt, f bright fins
DIVER = {'left': [['.o....', 'hhss..', '.ssssf', '......'], ['.o...f', 'hhss..', '.sssf.', '......']],
         'right': [['....o.', '..vvhh', 'fvwwv.', '......'], ['f...o.', '..vvhh', '.fwwv.', '......']]}
DIVER_INK = dict(h='#3A1E30', o='#FFF4DC', s='#E8A878', v='#C47C58', w='#F0603C', f='#FFD84C')

# pelicans seen from below, gliding to the right: k dark wing, d far wing, b body, n bill
PELICAN = {
    'big': ['......d......',
            '......dd.....',
            '.......dd....',
            '...bbkkkbbbb.',
            '...kkkkk..nnn',
            '..kkk........',
            '.kk..........',
            'k............'],
    'mid': ['.....d.....',
            '......d....',
            '..bkkkbbb..',
            '..kkkk..nn.',
            '.kk........',
            'k..........'],
    'small': ['...d....',
              '....d...',
              '.bkkbbn.',
              '.kkk...n',
              'k.......'],
}
PELICAN_INK = dict(k='#3A2444', d='#7A5058', b='#4A2C48', n='#8A5448')


def ink(im, rows, x, foot, legend, flip=False, where=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`. legend: {letter: colour}."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in legend and 0 <= q[0] < N and 0 <= q[1] < N and (where is None or where[q[1], q[0]]):
                im[q[1], q[0]] = rgb(legend[ch])


def beast(im, pose, x, foot, coat=0.0, flip=False, slope=0.0):
    """Lay one sea lion. coat: steps lighter or darker; slope: rows the rock climbs for each column, followed in whole rows."""
    rows = BEAST[pose]
    wide = len(rows[0])
    cells = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in BEAST_INK:
                up = int(round(slope * (i - wide / 2)))
                cells[x + i, foot - len(rows) + 1 + j - up] = ch
    for (a, r) in cells:                                 # its shade on the rock: below, and to the right, away from the sun
        for q in ((a, r + 1), (a + 1, r + 1)):
            if q not in cells and 0 <= q[0] < N and 0 <= q[1] < N and (a, r + 1) not in cells and r >= foot - 2:
                im[q[1], q[0]] = colours(ROCK, np.array(3.4))
    for (a, r), ch in cells.items():
        if 0 <= a < N and 0 <= r < N:
            im[r, a] = colours(LION, np.array(min(10.0, max(0.0, BEAST_INK[ch] + (coat if ch in 'lmsb' else 0)))))


# ---- the plan, for the art version and the face

# the one on the low end of the rock: (from this pose on, its drawing, columns and rows up the rock, how wet it is)
CLIMB = [(0, 'flat', 0, 0, 0.5), (11, 'head', 0, 0, 0.0), (14, 'head', 0, 0, 1.6), (16, 'hump', 2, 0, 1.6), (17, 'head', 3, 1, 1.6), (19, 'hump', 5, 1, 1.5),
         (20, 'head', 6, 1, 1.4), (22, 'flat', 7, 1, 1.3), (27, 'flat', 5, 1, 1.0), (28, 'flat', 3, 0, 0.9), (29, 'flat', 1, 0, 0.8), (30, 'flat', 0, 0, 0.7)]
# how far the swell runs up the rock, pose by pose from when it comes, in pixels
RUN = [0.8, 2.2, 3.6, 4.4, 4.0, 3.0, 1.8, 0.8]

PLAN = {
    True: dict(
        hor=13, sky=[(0, 0.4), (4, 2.0), (7, 4.0), (10, 6.4), (13, 7.6)], sun=(9.5, 10.5, 2.9),
        sea=[(1, 4.6), (3, 3.6), (8, 2.6), (14, 2.0)], path=(9.5, 15, 24, 1.8, 4.5),
        cove=dict(mid=(39, 39), rx=24, ry=12, edge=22),
        cliff=dict(top=[(20, 15), (32, 12.6), (46, 11), (65, 7)],
                   planes=[([(32, 12.6), (40, 11.6), (47, 11), (49, 31), (40, 29.6), (32, 27)], 4.4, 0.7, 3),
                           ([(22.6, 24), (23, 19), (25.4, 16), (28, 14), (32, 12.6), (33.6, 16), (33, 20), (34.4, 27.6), (28, 26.4)], 7.6, 1.15, 4),
                           ([(52, 9.6), (60, 8), (62, 38), (56, 34), (52, 32)], 3.8, 0.7, 5),
                           ([(45, 11.2), (49, 10.4), (53, 9.8), (54, 16), (53.4, 22), (56, 33.6), (51, 32.6), (47.6, 31), (47, 22)], 7.6, 1.15, 6),
                           ([(59, 8.4), (65, 7), (65, 42), (61.6, 39), (60, 26)], 7.6, 1.15, 7)],
                   caves=[([(37.6, 29.6), (37, 26), (38.6, 23), (41, 21.4), (44, 22.6), (45.6, 26), (45.6, 31)], 0.8), ([(56, 34), (56.6, 31.4), (59, 31.6), (60, 37)], 1.2),
                          ([(50, 19), (52.4, 18.4), (52.4, 21), (51, 21.6)], 2.6), ([(62, 24), (64, 23.4), (64, 26)], 2.8)]),
        scrub=[(27, 13, 2.4, 2, 4.4), (34, 12, 3.2, 2.4, 4.6), (41, 11, 3, 2, 4.2), (48, 11, 3, 2, 4.6), (56, 9, 3, 1.6, 4.4), (63, 7, 3, 2.4, 4)],
        palms=[('tall', 53, 10, 9, -2)],
        shelves=[
            dict(rim=[(-1, 46), (8, 49), (16, 50), (20, 47)],
                 face=[([(-1, 46), (8, 48), (16, 49), (20, 46.4), (21, 52), (19, 58), (21, 65), (-1, 65)], 3.0, 2)],
                 top=[([(-1, 36), (5, 37.4), (11, 41), (17, 44), (20.6, 46.6), (16, 50), (8, 49), (-1, 46.6)], 8.0, 3), ([(-1, 43), (4, 43.6), (9, 46), (15, 47), (18, 48.6), (16, 50), (8, 49), (-1, 46.6)], 6.8, 4)], lines=[]),
            dict(rim=[(24, 57), (34, 59), (46, 57), (56, 55), (65, 53)], **{'from': 5},
                 face=[([(24, 56), (34, 57), (46, 56), (56, 54), (65, 52), (65, 65), (27, 65), (24, 60)], 2.8, 8)],
                 top=[([(23.6, 56.6), (28, 52.4), (35, 48.6), (44, 45.6), (52, 42), (58, 40.4), (65, 39), (65, 53), (56, 55), (46, 57), (34, 59)], 8.0, 9),
                      ([(24, 57), (30, 55), (37, 54.6), (41, 52), (47, 50.6), (53, 50), (59, 47), (65, 46), (65, 53), (56, 55), (46, 57), (34, 59)], 6.9, 11)],
                 lines=[([(37, 54.6), (41, 52)], 4.6), ([(53, 50), (59, 47)], 4.6), ([(38, 48), (42, 47.6)], 6)]),
        ],
        lions=dict(itch=(0, 43), rest=(6, 48), gaze=(45, 47), back=(49, 56), climb=(28, 57)), divers=[('left', 32, 41), ('right', 19, 35)],
        swell=(14, 16, 2, 4.6), surf=[(0, 10), (1, 12)], birds=[('big', 28, 9), ('mid', 15, 7), ('small', 5, 4)]),
    False: dict(
        hor=33, sky=[(0, 0.0), (12, 0.3), (20, 0.9), (26, 2.6), (33, 6.6)], sun=(16, 33.2, 3.7),
        sea=[(1, 4.6), (3, 3.6), (8, 2.6), (14, 2.0)], path=(16, 35, 41, 1.6, 4.0),
        cove=dict(mid=(38, 49), rx=22, ry=9, edge=39, glow=-0.8),
        cliff=dict(top=[(20, 35), (36, 32), (50, 29), (65, 26)],
                   planes=[([(34, 32), (42, 30.6), (47, 30), (48, 44), (41, 43), (34, 41.6)], 4.4, 0.7, 3),
                           ([(25.6, 40), (25.6, 37), (27.4, 34.6), (30, 33), (34, 32), (35, 35), (34.6, 38), (35.6, 42), (30, 41.4)], 7.6, 1.15, 4),
                           ([(52, 28.6), (55, 24), (56, 17), (60, 12), (62, 50), (57, 47), (52, 45)], 3.8, 0.7, 5),
                           ([(45, 30), (49, 29.4), (53, 28.6), (54, 34), (53.4, 39), (56, 47), (51, 45.6), (47.6, 44), (47, 38)], 7.0, 1.15, 6),
                           ([(59, 12.6), (62, 11), (65, 10.6), (65, 53), (61.6, 50), (60, 40)], 6.4, 1.15, 7)],
                   caves=[([(38, 42.6), (37.6, 40), (39, 38), (41.4, 37), (44, 38), (45.4, 41), (45.4, 44)], 0.8), ([(56, 47), (56.6, 44.4), (59, 44.6), (60, 50)], 1.2),
                          ([(62, 30), (64.6, 29), (64.6, 32), (63, 32)], 2.8)]),
        scrub=[(36, 32, 3.2, 2.8, 4.6), (43, 30, 1.6, 2, 4.2), (49, 29, 2.4, 2.4, 4.6), (59, 13, 2.6, 2, 4.4), (64, 11, 3, 2.6, 4)],
        palms=[('tall', 61, 12, 10, -1)],
        shelves=[
            dict(rim=[(-1, 59), (8, 60.4), (16, 60), (20, 57)],
                 face=[([(-1, 59), (8, 60), (16, 59.6), (20, 56), (21, 65), (-1, 65)], 3.0, 2)],
                 top=[([(-1, 46), (5, 47), (11, 50), (17, 53.4), (20.6, 56.6), (16, 60.4), (8, 60.4), (-1, 59)], 7.3, 3), ([(-1, 52), (4, 53), (9, 56), (15, 57), (18, 58.6), (16, 60.4), (8, 60.4), (-1, 59)], 6.2, 4)], lines=[]),
            dict(rim=[(24, 63), (34, 64), (65, 63)], **{'from': 5},
                 face=[([(24, 62), (65, 62), (65, 65), (25, 65)], 2.8, 8)],
                 top=[([(23.6, 62.6), (28, 58.4), (35, 55.4), (44, 52.6), (52, 50), (58, 48.6), (65, 48), (65, 63), (46, 64.4), (34, 64.4)], 7.3, 9),
                      ([(24, 63), (30, 61), (37, 60.6), (41, 58), (47, 57), (53, 56.6), (59, 54), (65, 53), (65, 65), (34, 65)], 6.4, 11)],
                 lines=[([(37, 60.6), (41, 58)], 3.6), ([(53, 56.6), (59, 54)], 3.6)]),
        ],
        lions=dict(itch=(0, 52), rest=(4, 58), gaze=(44, 55), back=(50, 63), climb=(29, 62)), divers=[('left', 32, 52), ('right', 18, 47)],
        swell=(14, 30, 2, 4.6), surf=[(0, 10), (1, 12)], birds=[('mid', 20, 33), ('small', 5, 32), ('small', -4, 33)]),
}

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    hor = P['hor']
    T = Tones()
    sx, sy, r = P['sun']
    s = np.interp(YY, *zip(*P['sky'])) + 1.6 * np.exp(-((XX - sx) / 12) ** 2 - ((YY - sy) / 5) ** 2)
    T.put(YY <= hor, SKY, whole(np.clip(s, 0, 9), 4))
    T.put((np.hypot(XX - sx, YY - sy) <= r) & (YY <= hor), SKY, 10)
    d = YY - hor
    bar = vn(XX * 0.2, YY, 1.15, 9) - 0.5
    T.put(YY > hor, SEA, whole(np.clip(np.interp(d, *zip(*P['sea'])) + 1.6 * bar, 0, 5.4), 2))
    C = P['cove']
    cx, cy = C['mid']
    q = np.sqrt(((XX - cx) / C['rx']) ** 2 + ((YY - cy) / C['ry']) ** 2)
    t = np.interp(q, [0, 0.3, 0.6, 0.9, 1.2, 1.5, 2], [8.8, 8.0, 6.6, 5.2, 4.0, 3.0, 2.2]) + C.get('glow', 0) + 1.3 * (vn(XX * 0.4, YY, 2.2, 12) - 0.5)
    T.put(YY > C['edge'] - 1 + np.round(4.0 * vn(XX + 5 * (YY % 2), 0 * XX, 5.0, 4)), COVE, whole(np.clip(t, 1, 9.4), 1))
    F = Tones()
    for tree in P['palms']:
        palm(F, *tree)
    scrub(F, P['scrub'])
    cliff(F, P['cliff'])
    rock = F.step >= 0
    foot = rock & ~np.roll(rock, -1, 0) & (YY > hor + 4)                             # the wet dark line the tide leaves along the cliffs' foot
    F.step[foot] = np.maximum(0.6, F.step[foot] - 3.0)
    under = ~rock & np.roll(rock, 1, 0) & (YY > hor + 4)
    T.put(under & (_hash(XX // 3, YY, 7) > 0.3), COVE, 9.6)                              # a thin broken line of foam against it
    for L in P['shelves']:
        shelf(F, L)
    wet = (YY > hor) & (F.step < 0)
    # for each pixel of each near ledge, how far it lies from the water
    far = np.full((N, N), 99.0)
    ys, xs = np.nonzero(wet)
    for y, x in zip(*np.nonzero(F.step >= 0)):
        far[y, x] = np.sqrt((xs - x) ** 2 + (1.5 * (ys - y)) ** 2).min()
    tops = []
    for L in P['shelves']:
        on = np.zeros((N, N), bool)
        for pts, *_ in L['top']:
            on |= poly(pts)
        tops.append(np.where(on, far + 1.6 * (vn(XX, YY, 3.4, 21) - 0.5), 99.0))
    _STILL[art] = T, F, wet, tops
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T, F, wet, tops = still(art)
    im = np.zeros((N, N, 3))
    x0, y0, first, fast = P['swell']                     # one long swell comes in from the sea and opens round the cove
    out = np.hypot(XX - x0, 1.5 * (YY - y0))
    crest = 6 + fast * (p - first)
    d = out - crest
    lift = np.where(np.abs(d + 1.2) <= 1.3, 1.5, np.where((d > 0.1) & (d <= 3), -1.0, 0.0)) * (first <= p <= 15)
    T.lay(im, np.where(wet, lift, 0), only=(COVE,))
    for (x, r), a in light_path(dict(x=P['path'][0], rows=P['path'][1:3], half=P['path'][3:], seed=4), p).items():
        if wet[r, x]:
            im[r, x] = colours(SEA, np.array(7.0 + 2.4 * a))
    sky = (F.step < 0) & (YY <= P['hor'] + 2)
    for kind, x, foot in P['birds']:                     # the line passes once a loop, then keeps out of sight for a while
        x, rows = (x + 3 * p + 30) % 96 - 30, PELICAN[kind]
        on = [sky[foot - len(rows) + 1 + j, x + i] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.' and 0 <= x + i < N]
        if on and np.mean(on) >= 0.75:                    # none once it is mostly behind the cliff or the palm: no loose scraps
            ink(im, rows, x, foot, PELICAN_INK, where=sky)
    damp = np.zeros((N, N))
    foam, film_ = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for n, start in P['surf']:
        q = p - start
        if q < 0:
            continue
        reach = RUN[q] * (1 if n else 0.6) if q < len(RUN) else 0
        most = max(RUN[:q + 1]) * (1 if n else 0.6)
        dry = np.clip((31 - p) / 9, 0, 1)
        damp = np.maximum(damp, np.where(tops[n] <= most + 0.6, 2.0 * dry, 0))
        film_ |= tops[n] <= reach
        foam |= (tops[n] <= reach) & (tops[n] > reach - 1.2)
    F.lay(im, -whole(damp, 2), only=(ROCK,))
    im[film_] = colours(COVE, np.array(8.4))
    im[foam] = colours(COVE, np.array(10.0)) * 0.3 + np.array([255, 250, 232]) * 0.7
    for i, (who, x, foot) in enumerate(P['divers']):
        when = first + (math.hypot(x + 2 - x0, 1.5 * (foot - 1 - y0)) - 6) / fast
        up = 1 if when <= p < when + 3 else 0
        dx = int(round(1.4 * math.sin(2 * math.pi * p / BEATS + i)))
        for a, b, c in ((-1, 1, 8.6), (0, 2, 9.0), (1, 2, 9.0), (2, 2, 9.0), (5, 2, 8.6), (6, 1, 9.0), (6, 0, 8.6)):       # an open ring of ripples
            a = a if who == 'left' else 5 - a
            im[foot - 1 - up + b, x + dx + a] = colours(COVE, np.array(min(10, c + (1 if i == 0 else -1))))
        ink(im, DIVER[who][p // 2 % 2], x + dx, foot - up + 1, DIVER_INK)
    L = P['lions']
    beast(im, 'itch2' if p // 2 % 2 and (2 <= p < 10 or 22 <= p < 28) else 'itch', *L['itch'], 0.8)
    beast(im, 'rest', *L['rest'], -0.5, True)
    beast(im, 'head' if 10 <= p < 23 else 'gaze', *L['gaze'], 0.7)
    beast(im, 'wave' if 22 <= p < 26 else 'back', *L['back'], -0.4)
    _, pose, dx, up, wet_ = [c for c in CLIMB if c[0] <= p][-1]
    x, foot = L['climb']
    beast(im, pose, x + dx, foot - up, -wet_)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cove')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {c for legend in (DIVER_INK, PELICAN_INK) for c in legend.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
