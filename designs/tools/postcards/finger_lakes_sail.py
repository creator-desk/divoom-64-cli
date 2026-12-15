"""finger-lakes-sail: Finger Lakes, in the New York series.

The picture. A June afternoon on a vineyard slope above one of the long Finger Lakes. The lake is the bold shape: a deep blue ribbon that fills the left of the panel near us and runs away between
round green hills, past a low wooded point, to a pale far end and two hazy ridges. The vine rows curve down the slope to it, wide near us, with warm earth between; the end of the nearest row stands
in the corner, a post, a few large leaves and two bunches of young green grapes. A red barn with a slate roof and a pale silo stands on the slope, a tiny one across the water. Four sailboats lean to
one wind, the nearest 13 px tall. Fair-weather clouds with flat bases. The sun is on the left: the right-hand hill is yellow-green, the left-hand one blue-green with lit fields.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the near boat clear on the water, the right-hand hill in the sun. Cloud shadows slide to the right over the
hills, the lake and the vines; the near boat glides on, its sails filling in a gust, and passes behind the vines as its double comes in on the left; a breeze runs up the vine rows; two swallows cross
(one on the face).

How the loop closes: each ground has its own lap of shadows, 32 px at 1 px a pose on the hills and 64 px at 2 px on the lake and the vines, so each shadow ends in the place of the next. The boats are
32 px apart and sail 32 px.

The face. The same view drawn lower: plain blue sky behind the clock and date, with clouds only in the side columns. Nothing at x 10-54 above row 28 changes.

How it is made. hill: a round hill lit by the slope of its own skyline. fields, woods: plots and trees on it. lake: level bands between two hand-laid shores. rows_of_vines: straight rows on a tilted
plane with a bend, so that they curve and narrow together. shadows: steps taken away on each material's own ramp, so nothing turns grey. rimmed: a leaf or a bunch inside a 1 px dark rim, which keeps
it clear of the rows behind. The helpers from beat to poly are the series' own, from brooklyn_bridge_dawn.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'finger-lakes-sail'
FRAMES, SPEED = 48, 200
META = {"title": "Finger Lakes", "category": "nature",
        "description": "Sailboats lean into a June breeze on a long blue Finger Lake, cloud shadows sliding over the vineyards, the green hills and a red barn. "
                       "#newyork #fingerlakes #pixelart"}
# the series' day pair, dark on pale: a wine-brown clock and a harbour-teal date
TEXT = ('#43102A', '#062C3C')

# shadow .. full light, 11 steps (0-10); the ny_ ramps without the design's name are the series' own, from brooklyn_bridge_dawn.py
pk.register_ramps({
    # lake water: navy (0-2), deep blue (3-5), lake blue (6-7), sky shine (8), white sparkle (9-10)
    'ny_lake': pk.make_ramp(['#0C1C4C', '#143A7C', '#2260A8', '#4A90CC', '#9CCCE8', '#F4FAEC']),
    # mist and far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ny_mist': pk.make_ramp(['#5474AC', '#8098CC', '#AEB8E0', '#D6CCE4', '#F6DCD4', '#FFF2DC']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # grass and vineyard rows: teal shade (0-2), grass (3-5), bright grass (6-7), sunlit (8-10)
    'ny_grass': pk.make_ramp(['#17465A', '#1E7054', '#42984A', '#86BE4A', '#D0DA62', '#FCF0A4']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # red barn boards: plum (0-2), barn shade (3-4), barn red (5-6), sunlit red (7-8), pale edge (9-10)
    'ny_barn': pk.make_ramp(['#361242', '#70203E', '#AC2E3A', '#D8503C', '#F4905C', '#FFD8A4']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # sail cloth: blue-violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), sunlit (9-10)
    'ny_sail': pk.make_ramp(['#6468A8', '#9C94CC', '#D0B8D8', '#F4D4CC', '#FFEACC', '#FFFCEC']),
    # June afternoon sky: clear blue (0-3), pale blue (4-6), warm haze (7-8), cream (9-10)
    'ny_finger_sky': pk.make_ramp(['#6C9CDC', '#84B2E6', '#A4CAEC', '#C8DEE8', '#F0E6D0', '#FFF2CC']),
    # summer cloud: blue shade (0-2), lilac (3-5), warm white (6-8), sunlit cream (9-10)
    'ny_finger_cloud': pk.make_ramp(['#7C98D0', '#A4B4E0', '#CCCCE8', '#EEE0E4', '#FFF2DC', '#FFFCEC']),
    # hills far down the lake: blue (0-2), blue-green (3-5), hazy sage (6-8), pale (9-10)
    'ny_finger_far': pk.make_ramp(['#4C78A8', '#5C92AC', '#7CAEAC', '#A4C8A8', '#CCDCB0', '#F2ECC4']),
    # young green grapes: deep jade (0-3), pale jade (4-7), light through them (8-10)
    'ny_finger_grape': pk.make_ramp(['#165A50', '#3C9068', '#80C890', '#C4ECAC', '#F8FFD4']),
    # the earth between the vines: plum shade (0-2), rose-brown (3-5), warm tan (6-8), sunlit (9-10)
    'ny_finger_earth': pk.make_ramp(['#4A2C50', '#7A4654', '#AC6A56', '#D4945E', '#F0BE7C', '#FFE2A8']),
})
FINE = ('ny_finger_sky',)          # ramps laid in quarter steps; the others in half steps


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


# ---- sky and land

def clouds(T, heaps):
    """Fair-weather clouds with flat bases: each (row of the base, [(column, height above the base, radius), ...]). Every head is shaded as its own ball, cream
    toward the sun on the left and lilac below; the base is one level line."""
    for base, heads in heaps:
        s = np.full((N, N), -1.0)
        for x, up, r in heads:
            dx, dy = (XX - x) / r, (YY - base + up) / r
            on = (np.hypot(dx, dy) <= 1) & (YY <= base)
            s = np.where(on, np.where(-0.6 * dx - 0.8 * dy > 0.18, 9.4, np.where(-0.6 * dx - 0.8 * dy > -0.22, 7.4, 5.0)), s)
        s = np.where((s >= 0) & (YY >= base), 3.4, np.where((s >= 0) & (YY >= base - 1), np.minimum(s, 5.4), s))
        T.put(s >= 0, 'ny_finger_cloud', s)


def hill(T, crest, foot, ramp, shade, sun, seed=0, reach=9.0, under=0):
    """One round hill between its crest and its shoreline, both hand-laid (column, row). Where the crest climbs to the right it faces the sun and is yellow-green;
    where it falls it is blue-green, in four broad tones that follow the round of the hill."""
    top, low = np.round(curve(crest, XX)), np.round(curve(foot, XX)) + under
    on = (YY >= top) & (YY <= low) & (XX >= crest[0][0]) & (XX <= crest[-1][0])
    d = YY - top
    face = (curve(crest, XX - 2 + 0.5 * d) - curve(crest, XX + 2 + 0.5 * d)) / 4       # + facing the sun
    q = np.clip(0.5 + 1.5 * face - 0.35 * d / reach + 0.22 * (vn(XX + YY, 1.6 * YY, 5.0, seed) - 0.5), 0, 1)
    T.put(on, ramp, whole(shade + (sun - shade) * whole(q, 4) + 0.8 * (YY == top), 2))
    return on


def fields(T, land, plots):
    """Plots on the hills: (corners, ramp, step, rows): rows None for one flat crop, else (columns a row of vines spans, lean) for fine stripes."""
    for corners, ramp, step, rows in plots:
        s = np.full((N, N), float(step))
        if rows:
            s = s + np.where(np.floor((XX + rows[1] * YY) / 1) % rows[0] < rows[0] / 2, 1.0, -1.0)
        T.put(land & poly(corners), ramp, s)


def woods(T, clumps_, ramp='ny_forest', step=3.0):
    """Round-headed trees, far ones first: (column, foot row, radius, tone added)."""
    for x, foot, r, up in clumps_:
        dx, dy = (XX - x) / r, (YY - foot + r) / r
        on = (np.hypot(dx, dy) <= 1.05) & (YY <= foot)
        T.put(on, ramp, whole(step + up + np.where(-0.7 * dx - 0.7 * dy > 0.3, 3.0, np.where(-0.7 * dx - 0.7 * dy > -0.35, 1.2, 0)), 2))


# the red barn and its silo, seen from below on the slope. r R boards in the sun, b boards in shade, e the eave's shadow, d the open door, D the door leaf, s S t roof, w W q silo, c C its cap
BARN = {'near': ['...........cC.',
                 '..........cCCC',
                 '...ssssss.wWWq',
                 '..sSSSSSSSwWWq',
                 '.rrSSSSSSSwWWq',
                 'rRRrtttttttWWq',
                 'rRRrbbbbbbbWWq',
                 'rdDrbbbbbbbWWq',
                 'rdDrbbbbbbbWWq',
                 'gdDggbbbbbbgqg'],
        'far': ['.sss', 'rSSS', 'rbbb', 'rbbb']}
BARN_INKS = dict(r=('ny_barn', 6.6), R=('ny_barn', 7.2), b=('ny_barn', 4.4), e=('ny_barn', 2.4), d=('ny_barn', 1.0), D=('ny_barn', 3.4), s=('ny_iron', 6.8), S=('ny_iron', 4.8),
                 t=('ny_iron', 2.6), w=('ny_white', 9), W=('ny_white', 7), q=('ny_white', 4), c=('ny_iron', 7), C=('ny_iron', 5), g=('ny_grass', 2.6))


# ---- the lake

def lake(T, P):
    """The long lake between two hand-laid shores, each (row, column): pale with sky light at its far end and deeper toward us in broad level bands, with a dark broken
    line of shade under the left shore."""
    left, right = (np.round(curve(P[k], YY)) for k in ('left', 'right'))
    on = (YY >= P['left'][0][0]) & (XX >= left) & (XX <= right)
    s = np.full((N, N), float(P['bands'][0][1]))
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    near = np.clip((YY - P['left'][0][0]) / 14, 0.15, 1)
    s = s - 1.2 * (XX - left < 5 * near + 3 * near * (vn(XX * 0, YY, 1.0, 4) - 0.5))
    T.put(on, 'ny_lake', whole(s, 2))
    return on


# the boats, all leaning to the same wind from the left. w sail in the sun, v its folds, u its shaded foot, m mast, j J jib, r rail, h hull, k waterline
BOATS = {'near': [['.......m....',
                   '......wm....',
                   '......wmj...',
                   '.....wwmj...',
                   '.....wvmj...',
                   '....wwvmjj..',
                   '....wwmjjj..',
                   '...wwvmjjJ..',
                   '...wwvmjjJ..',
                   '..wwvumjjJJ.',
                   '......m.....',
                   '.rrrrrrrrrrr',
                   '.hhhhhhhhhh.',
                   '..kkkkkkkk..'],
                  ['.......m....',
                   '......wm....',
                   '.....wwmj...',
                   '.....wwmj...',
                   '....wwvmjj..',
                   '...wwwvmjj..',
                   '...wwvmjjjj.',
                   '..wwwvmjjjJ.',
                   '..wwvvmjjjJ.',
                   '..wwvumjjJJ.',
                   '......m.....',
                   '.rrrrrrrrrrr',
                   '.hhhhhhhhhh.',
                   '..kkkkkkkk..']],
         'mid': [['...w..', '..ww..', '..wwj.', '.wwvj.', '.wwvjj', '..m...', 'rrrrrr', '.kkkk.'],
                 ['...w..', '..ww..', '.wwwj.', '.wwvjj', 'wwwvjj', '..m...', 'rrrrrr', '.kkkk.']],
         'far': [['.w.', '.wj', 'wwj', 'kkk'], ['.w.', 'wwj', 'wwj', 'kkk']]}
BOAT_INKS = dict(w=('ny_sail', 9.4), v=('ny_sail', 6.4), u=('ny_sail', 3.6), m=('ny_sail', 2.4), j=('ny_sail', 8.4), J=('ny_sail', 5.4), r=('ny_wood', 8.0), h=('ny_wood', 3.6),
                 k=('ny_lake', 0.6))


# ---- the vineyard

def rows_of_vines(T, P):
    """The near vineyard: a slope that falls to the left, its rows laid on a tilted plane. slant: the row where that plane would meet the sky at column 0, and how far that climbs per column.
    Across each row: the leafy top in the sun, its shaded side, the shadow on the earth, then warm earth. Returns (mask, how far along each row, the row's number)."""
    a, b = P['slant']
    deep = np.maximum(0.5, YY - (a - b * XX))
    D = 30.0 / deep
    u = ((XX - P['to']) * D / 30 - P['bend'] * (D - 1) ** 2 / 30) / P['gap']
    n = np.floor(u)
    v = u - n
    brow = np.round(curve(P['brow'], XX))
    on = YY >= brow
    rag = 0.09 * (vn(D * 9, n * 3.1, 1.0, 8) - 0.5) * np.clip(deep / 14, 0, 1)
    v = v + rag
    leaf = np.where(v < 0.20, 8.0, np.where(v < 0.40, 6.2, np.where(v < 0.56, 3.6, 1.6)))
    T.put(on, 'ny_grass', whole(leaf, 2))
    earth = on & (v >= 0.66)
    T.put(earth, 'ny_finger_earth', np.where(v < 0.76, 2.6, 6.4))
    T.put(on & (YY == brow), 'ny_grass', 7.0)
    return on, D, n


# the near vine at the edge of the picture, by hand: lobed leaves, l the half in the sun, n the other half, and bunches of small green grapes, G a grape's lit side, g a grape, o its shade
LEAF = [['..l.n..',
         '.lllnn.',
         'lllllnn',
         '.lllnn.',
         'llllnnn',
         '.l.lnn.',
         '...n...'],
        ['.l..n.',
         'llllnn',
         '.lllnn',
         'lllnnn',
         '.l.nn.',
         '...n..'],
        ['.l.n.',
         'lllnn',
         '.llnn',
         'llnn.',
         '..n..']]
BUNCH = [['.GgGg.',
          'GgoGgo',
          'goGggo',
          '.GgoG.',
          '.gGgo.',
          '..goo.',
          '...g..'],
         ['.GgG.',
          'GgoGg',
          'goGgo',
          '.Ggo.',
          '..g..']]


def rimmed(T, rows, x, y, legend, rim, flip=False):
    """A sprite, its top row on row y, inside a dark rim one pixel wide, so that it stands clear of what lies behind."""
    for dx, dy in ((-1, 0), (1, 0), (0, 1), (0, -1)):
        T.sprite(rows, x + dx, y + dy + len(rows) - 1, {ch: rim for ch in legend}, flip=flip)
    T.sprite(rows, x, y + len(rows) - 1, legend, flip=flip)


def near_vine(T, P):
    """The end of the nearest row: a weathered post, the vine's trunk, a few large leaves over a dark heart, and grapes hanging below them."""
    x, top, foot = P['post']
    T.put((XX >= x) & (XX <= x + 1) & (YY >= top) & (YY <= foot), 'ny_stone', np.where(XX == x, 6.6, 2.6) + 1.4 * (YY == top))
    for x, y0, y1 in P['trunk']:
        for y in range(y0, y1 + 1):
            T.dot(x + (y // 5) % 2, y, 'ny_wood', 2.0)
            T.dot(x - 1 + (y // 5) % 2, y, 'ny_wood', 4.6)
    for x, y, rx, ry in P['heart']:
        T.put(np.hypot((XX - x) / rx, (YY - y) / ry) < 1, 'ny_forest', 1.6)
    for kind, x, y in P['bunches']:
        rimmed(T, BUNCH[kind], x, y, {'G': ('ny_finger_grape', 8.0), 'g': ('ny_finger_grape', 6.4), 'o': ('ny_finger_grape', 4.2)}, ('ny_forest', 1.6))
    for kind, x, y, up, flip in P['leaves']:
        rimmed(T, LEAF[kind], x, y, {'l': ('ny_grass', 7.6 + up), 'n': ('ny_grass', 4.6 + up)}, ('ny_forest', 1.6), flip)


# a swallow, wings up and wings down, heading left: k its blue-black back, b the pale belly, t the rust throat
SWALLOW = [['.....k.', '...kk..', 'kkkkk..', '.tbb.kk'],
           ['.......', 'kkkkk..', '.tbkkkk', '...kk..', '....k..']]
SWALLOW_INKS = dict(k=('ny_iron', 1.6), b=('ny_white', 6.0), t=('ny_barn', 5.6))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (8, 2.0), (14, 4.5), (20, 7.0), (24, 8.2)],
        clouds=[(10, [(1, 0, 3.5), (22, 0, 3.4), (17, 2, 4.4), (5, 2, 4.4), (11, 4, 5.4)]), (7, [(34, 0, 3.4), (53, 0, 3.4), (39, 1.6, 4.4), (48, 1.5, 4.4), (43, 3, 5.4)]),
                (16, [(26, 0, 2.4), (40, 0, 2.4), (35, 1, 3.4), (30, 1, 3.4)]), (4, [(58, 0, 2.4), (64, 1, 4.4)])],
        hills=[([(14, 21), (26, 18.4), (38, 20), (56, 17)], [(14, 26), (56, 26)], 'ny_finger_far', 2.0, 5.5, 1),
               ([(8, 21), (18, 16.6), (25, 19), (33, 22)], [(8, 27), (33, 25)], 'ny_finger_far', 0.6, 6.0, 2),
               ([(-12, 17), (-2, 15.4), (6, 15.6), (14, 18), (21, 21.6), (27, 25)], [(-12, 34), (0, 33), (8, 31), (14, 28), (27, 25)], 'ny_grass', 3.4, 8.0, 3),
               ([(36, 24), (43, 20.6), (51, 17), (60, 14.2), (72, 13)], [(36, 24), (43, 26.5), (47, 30), (52, 34), (72, 44)], 'ny_grass', 3.6, 8.0, 4)],
        left=[(23, 30), (24, 29), (25, 27), (27, 19), (29, 14), (31, 9), (33, 0), (34, -2), (63, -2)],
        right=[(23, 37), (24, 38), (26, 43), (29, 47), (32, 51), (36, 60), (63, 60)],
        bands=[(23, 7.4), (24, 6.6), (26, 5.6), (29, 4.8), (33, 4.0), (38, 3.4), (46, 2.8)],
        plots=[(2, [(-1, 22), (6, 20), (12, 22), (9, 26), (-1, 28)], 'ny_grass', 5.5, (3, 0.5)),
               (3, [(51, 20), (58, 17), (61, 24), (52, 27)], 'ny_grass', 6.0, (3, 0.6)), (3, [(59.5, 16), (66, 15), (66, 22), (62, 23)], 'ny_grass', 8.6, None)],
        woods=[(2, 17, 2.4, 0), (5, 17, 2.2, .5), (1, 32, 2.4, -.5), (5, 31, 2.2, 0), (13, 27, 1.8, 0), (16, 27, 1.6, .5), (21, 25, 1.4, .5), (57, 16, 2.0, .5), (61, 15, 2.4, 0),
               (42, 25, 1.6, .5), (45, 27, 1.8, 0), (50, 20, 1.5, .5), (47, 22, 1.4, 0)],
        barn=(49, 34), barn_far=(13, 23),
        brow=[(0, 61), (14, 57), (27, 50), (39, 41), (52, 35.4), (64, 33)], slant=(39, 0.22), to=26, bend=2.4, gap=0.50,
        boat=(10, 48), mid=(19, 33), far=[(34, 26), (40, 29)],
        points=[(0, 25, 15, 26), (0, 26, 12, 30), (0, 24, 18, 26)],
        post=(48, 40, 60), trunk=[(57, 54, 63)], heart=[(56, 50, 4, 5), (61, 50, 4, 5)],
        leaves=[(2, 60, 52, -1, 1), (2, 51, 50, -.6, 0), (1, 59, 45, -.4, 0), (0, 52, 42, .4, 0)], bunches=[(0, 50, 56), (0, 59, 57)],
        birds=[(0, 0), (13, -5)], track=[(-8, 3), (8, 7), (24, 12), (40, 12), (54, 8), (72, 4)]),
}
PLAN[False] = dict(PLAN[True],
        sky=[(0, 0.0), (12, 0.75), (20, 1.75), (27, 3.5), (32, 6.0), (36, 7.5)],
        clouds=[(9, [(0, 2, 4.4), (12, 0, 2.4), (7, 2, 4.4)]), (24, [(0, 1, 3.4), (9, 0, 2.4), (5, 1, 3.4)]), (15, [(50, 0, 2.4), (64, 1, 3.4), (55, 2, 4.4), (60, 4, 5.4)])],
        hills=[([(12, 34), (26, 32), (38, 33.4), (56, 31)], [(12, 39), (56, 39)], 'ny_finger_far', 2.0, 5.5, 1),
               ([(6, 34), (15, 30), (23, 32.4), (32, 35)], [(6, 40), (32, 38)], 'ny_finger_far', 0.6, 6.0, 2),
               ([(-12, 34), (-3, 28), (4, 27), (12, 30.6), (19, 35), (26, 38)], [(-12, 47), (0, 46), (8, 43.6), (14, 41), (26, 38)], 'ny_grass', 3.4, 8.0, 3),
               ([(37, 37), (43, 34), (50, 30.6), (56, 28), (62, 26), (72, 25)], [(37, 37), (44, 39.5), (48, 42), (54, 46), (72, 54)], 'ny_grass', 3.6, 8.0, 4)],
        left=[(36, 29), (37, 28), (38, 26), (40, 18), (42, 13), (44, 8), (46, 0), (47, -2), (63, -2)],
        right=[(36, 38), (37, 39), (39, 44), (42, 48), (45, 53), (49, 60), (63, 60)],
        bands=[(36, 7.4), (37, 6.6), (39, 5.6), (42, 4.8), (46, 4.0), (51, 3.2), (57, 2.6)],
        plots=[(2, [(-1, 34), (6, 32), (11, 34), (8, 38), (-1, 40)], 'ny_grass', 5.5, (3, 0.5)), (3, [(56, 31), (61, 28.5), (66, 29), (66, 35), (57, 36)], 'ny_grass', 6.0, (3, 0.6))],
        woods=[(1, 30, 2.4, 0), (4, 29, 2.0, .5), (1, 45, 2.4, -.5), (5, 44, 2.0, 0), (14, 40, 1.8, 0), (19, 38, 1.4, .5), (57, 29, 1.6, .5), (61, 27, 2.2, 0), (43, 38, 1.5, .5), (46, 40, 1.7, 0)],
        barn=(50, 46), barn_far=(12, 36),
        brow=[(0, 65), (14, 62), (28, 57), (40, 50.6), (52, 46.6), (64, 44.6)], slant=(48, 0.18), to=26, bend=2.4, gap=0.56,
        boat=(10, 57), mid=(19, 42), far=[(34, 39), (40, 41)],
        points=[(0, 38, 14, 25), (0, 39, 12, 29), (0, 37, 17, 24)],
        post=(50, 50, 63), trunk=[(59, 59, 63)], heart=[(57, 57, 4, 3), (62, 57, 3, 4)],
        leaves=[(2, 60, 58, -.8, 1), (1, 59, 52, -.4, 0), (1, 52, 51, .4, 0)], bunches=[(1, 53, 58)],
        birds=[(0, 0)], track=[(-8, 27), (72, 27)])
SHADED = ('ny_grass', 'ny_forest', 'ny_leaf', 'ny_lake', 'ny_finger_earth', 'ny_finger_far', 'ny_barn', 'ny_white', 'ny_iron', 'ny_wood')
_STILL = {}


def still(art):
    """What never moves: the sky, the hills and lake with the barns, and which ground each pixel belongs to (0 sky and far hills, 1 left hill, 2 lake, 3 right hill)."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    T.put(YY < N, 'ny_finger_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    clouds(T, P['clouds'])
    land = [hill(T, *h[:5], h[5], under=3 * (i == 2)) for i, h in enumerate(P['hills'][:3])]
    part = np.where(land[2], 1, 0)
    wet = lake(T, P)
    part[wet] = 2
    for _, row, a, b in P['points']:                        # a low wooded point that reaches out from the left shore, with open water beyond it
        on = (YY == row) & (XX >= a) & (XX <= b)
        T.put(on, 'ny_forest', np.where(vn(XX, YY, 2.0, 3) > 0.5, 5.0, 3.4))
        part[on] = 1
    slope = hill(T, *P['hills'][3][:5], P['hills'][3][5])
    part[slope] = 3
    for i, *plot in P['plots']:
        fields(T, part == (1 if i == 2 else 3), [plot])
    woods(T, P['woods'])
    T.sprite(BARN['far'], *P['barn_far'], BARN_INKS)
    T.sprite(BARN['near'], *P['barn'], BARN_INKS)
    _STILL[art] = T, part
    return _STILL[art]


# the cloud shadows on each ground: the distance after which they repeat, the pixels they slide in a pose, and their rounds (column, row, half width, half height)
CAST = {1: (32, 1, [(0, 20, 7, 12), (6, 26, 7, 6)]),
        2: (64, 2, [(30, 36, 16, 5), (46, 40, 14, 6), (18, 33, 9, 3)]),
        3: (32, 1, [(60, 18, 7, 10), (66, 24, 6, 8)]),
        4: (64, 2, [(12, 10, 13, 8), (26, 14, 10, 7)])}


def shadows(art, p, part):
    """The steps the cloud shadows take away at pose p. Every ground carries its own shadows, which slide by whole pixels and move exactly on to the place of the next ones in a loop."""
    P, lift = PLAN[art], np.zeros((N, N))
    down = 0 if art else 12.5
    brow = np.round(curve(P['brow'], XX))
    for ground, (lap, pace, rounds) in CAST.items():
        y = YY - brow if ground == 4 else YY - down
        f = np.zeros((N, N))
        for cx, cy, rx, ry in rounds:
            dx = (XX - cx - pace * p + 0.5 * (y - cy) + lap / 2) % lap - lap / 2
            f = np.maximum(f, 1.45 - np.hypot(dx / rx, (y - cy) / ry))
        f = np.clip(f / 0.45, 0, 1)
        lift = np.where(part == ground, -whole((1.3 if ground == 2 else 2.4) * f, 2 if ground == 2 else 1), lift)
    return lift


def birds(T, art, p):
    """Two swallows (one on the face) cross to the left once a loop, wings up and down by turns."""
    P = PLAN[art]
    for i, (behind, below) in enumerate(P['birds']):
        x = 70 + behind - 5 * (p - 5)
        if -8 < x < N:
            T.sprite(SWALLOW[(p + i) % 2], x, int(round(float(curve(P['track'], x)))) + below + 4, SWALLOW_INKS)


def frame_at(p, art):
    P = PLAN[art]
    A, part = still(art)
    T = Tones()
    over(T, A)
    part = part.copy()
    for i, (x, y) in enumerate(P['far']):
        T.sprite(BOATS['far'][1 if 3 + 8 * i <= p < 14 + 8 * i else 0], x, y, BOAT_INKS)
    T.sprite(BOATS['mid'][1 if 7 <= p < 20 else 0], *P['mid'], BOAT_INKS)
    x, y = P['boat']
    q = (p + x) % 32
    for at in (q - 32, q, q + 32):
        if at > 36:                                       # behind the vines: only a tip of the sail would show
            continue
        fill = 1 if 11 <= (at - x) % 32 < 25 else 0
        T.sprite(BOATS['near'][fill], at, y, BOAT_INKS)
        for dx, dy, long in ((1, 1, 4), (7, 1, 3), (3, 2, 5), (4, 3, 2), (7, 4, 2)):      # the sails in the water, broken
            for k in range(long):
                T.dot(at + dx + k, y + dy, 'ny_lake', 7.6 - 0.8 * dy)
    on, D, n = rows_of_vines(T, P)
    part[on] = 4
    lift = shadows(art, p, part)
    if not art:
        lift[:28, 10:55] = 0
    gust = np.abs((XX - 0.8 * (YY - 50) - 4 * p + 10) % 64 - 32)                # a breeze runs up the rows twice a loop: the leaf tops brighten as it passes
    lift = lift + np.where(on & (gust > 26) & (T.name == T.index('ny_grass')), 1.0, 0)
    V = Tones()
    near_vine(V, P)
    birds(V, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im, lift, SHADED)
    V.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sail')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ny_finger_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
