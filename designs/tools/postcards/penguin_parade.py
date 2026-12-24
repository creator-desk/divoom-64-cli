"""penguin-parade: little penguins come out of the sea after sunset at Phillip Island, Victoria, and hurry up the sand to their burrows; Australia, on a 64x64 LED panel.

The picture. A southern beach on a blue evening. The sun has gone; one band of apricot lies low over Bass Strait, three stars are out, long swells come in, and the pale wash runs up sand that still holds a little of the light.
At the left a dune with tussock grass comes down to the beach: the burrows are in there. Low basalt lies at the water's edge at the right. We look south-west, low over the sand, so the last light stands at the right of the middle. Nobody else is there.

The story, once a loop (48 frames at 200 ms). A wave has left seven penguins on the wet sand. They look about; nobody wants to be first. One takes three steps and the others lean after it. It stops, looks back, loses its nerve, and all of them run back into the foam
of the next wave. That wave brings them in again, farther up, and now the bunch runs, leaning forward, flippers out behind, up to the grass and in behind it one after the other. A small one is last: it stops to shake itself, then hurries after them.

How the loop closes. Nobody walks backwards and nothing is reset. Whoever reaches the grass is home. While the small one is still running, the next wave brings in the next group, as it goes all evening, and that group is the seven of frame 0. The small one slips into the grass
as the loop begins again. The waves come every 12 steps, twice a loop, and the far swells close on themselves.

Time. The water moves in patches and the penguins in two sets, each on its own frames, every second frame. So no frame moves everything at once, and no more than a twentieth of the panel jumps in brightness in one step.

The penguins. Hand-drawn: slate blue above, white below, a dark bill, pinkish feet. The run has four drawings in which the feet change over, the body rocks and the flipper swings. Farther ones lose whole rows and a column of the trunk, never of the head or the feet.
The white front turns grey blue towards the feet. A penguin in front of another lays a dark line round itself, and foam next to an outline is darkened, so that white never meets white.

Facts, from written sources. The little penguin is the smallest of its family, about 33 cm tall (sources say 30 to 40), slate blue above and white below, with a dark bill about 3 to 4 cm long and pinkish feet. At Summerland Beach they gather off the shore in groups called rafts and cross the sand after sunset
to burrows in the dunes. That they hesitate at the water's edge and run back is general knowledge, not taken from a source here. The swell, the rocks and the dune are not a portrait of one spot.

Scale. The nearest penguin is 13 rows tall, so about 39 px a metre there; the farthest is 9 rows. The small one is 9 to 10 rows where the others are 10 to 13.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'penguin-parade'
FRAMES, SPEED = 48, 200
META = {"title": "Penguins Coming Home", "category": "nature",
        "description": "Little penguins come in from the sea at Phillip Island, Victoria, after sunset. One is brave, then none are, and with the next wave the whole bunch hurries up the sand to its burrows in the grass. "
                       "#australia #penguins #pixelart"}
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')                                # the series' light text pair

pk.register_ramps({
    # from the series' opener
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    'au_penguin': pk.make_ramp(['#0E1636', '#1E3260', '#3C5E8E', '#7A98B0', '#C6D2D2', '#FAF6E8']),
    # new here: a blue evening after the sun has gone
    'au_lastlight': pk.make_ramp(['#0E2A4A', '#1B4A66', '#417386', '#A48E96', '#F2A878', '#FFDCA8']),
    'au_evesea': pk.make_ramp(['#0E2848', '#1A4866', '#3B7288', '#7E98A2', '#DCAC92', '#FFD8AC']),
    'au_evesand': pk.make_ramp(['#28284A', '#454862', '#6E6E7E', '#A3979A', '#DEB69C', '#FBD9B2']),
    'au_evefoam': pk.make_ramp(['#3A5A7C', '#668CA2', '#98B4BE', '#C2D2D0', '#E6E2D2', '#FBF2DE']),
    'au_evedune': pk.make_ramp(['#262848', '#48425A', '#766868', '#A8927E', '#D6B894', '#F4DEB4']),
    'au_tussock': pk.make_ramp(['#101E34', '#1F3646', '#40564E', '#767C58', '#B4A86E', '#E6D49A']),
    'au_penguinfoot': pk.make_ramp(['#2A2240', '#544058', '#8A6474', '#BC8E92', '#E2BCB4', '#F8E2D6']),
})
FINE = ('au_lastlight', 'au_evesea', 'au_evesand', 'au_evefoam')   # quarter steps


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])




# ---- the penguins, drawn facing left, 14 rows for the nearest. c cap, b back, d shade, f flipper, w white front, s front in shade, g grey cheek, k bill, e eye, p foot, t tail; the light on top edges is laid on by `bird`
BIRD = {
    'stand': ['...cccc...',
              '..cccccc..',
              '..ccecccb.',
              'kkgwgcccb.',
              '..wwwccbb.',
              '..wwwwbbbd',
              '.wwwwffbbd',
              '.wwwwffbbd',
              '.wwwwwffbd',
              '.wwwwwffbd',
              '.swwwwsfbd',
              '..swwwssdd',
              '...sssddtt',
              '..ppp.pp..'],
    'turn': ['...cccc...',          # half towards us, one flipper out
             '..cccccc..',
             '..ccecccb.',
             'kkgwgwccb.',
             '..wwwwwbb.',
             '.bwwwwwwbb',
             '.bwwwwwwbb',
             'bbwwwwwwfb',
             'b.wwwwwwfb',
             'f.wwwwwwfb',
             '..swwwwsfd',
             '..sswwssd.',
             '...ssssd..',
             '..pp..ppp.'],
    'back': ['....cccc..',          # from behind, the head turned to the sea
             '...cccccc.',
             '..bcceccc.',
             '..bcccggkk',
             '..bbbccw..',
             '.bbbbbbbb.',
             'fbbbbbbbbf',
             'fbbbbbbbbf',
             'fbbbdbbbbf',
             'f.bbdbbbdf',
             '..bbdbbbd.',
             '..dbddbdd.',
             '...ddttd..',
             '..pp..pp..'],
    'over': ['....cccc..',          # a look over the shoulder
             '...cccccc.',
             '...bceccc.',
             '...bccggkk',
             '..wwwccwb.',
             '..wwwwbbbd',
             '.wwwwffbbd',
             '.wwwwffbbd',
             '.wwwwwffbd',
             '.wwwwwffbd',
             '.swwwwsfbd',
             '..swwwssdd',
             '...sssddtt',
             '..ppp.pp..'],
    'lean': ['...cccc.......',
             '..cccccc......',
             '..cceccccb....',
             'kkgwgcccbb....',
             '...wwwccbbb...',
             '...wwwwbbbbf..',
             '...wwwwwbbbff.',
             '...wwwwwwbbbff',
             '....wwwwwwbbd.',
             '....wwwwwwbbd.',
             '....swwwwsbbd.',
             '.....swwwsddt.',
             '......sssddtt.',
             '.....ppp.pp...'],
    'run0': ['...cccc.......',          # near foot forward
             '..cccccc......',
             '..cceccccb....',
             'kkgwgcccbbb...',
             '...wwwccbbbf..',
             '...wwwwwbbbbff',
             '...wwwwwwbbb.f',
             '...wwwwwwbbbd.',
             '....wwwwwwbbd.',
             '....swwwwwbbd.',
             '.....swwwsbdt.',
             '.....ssssdddt.',
             '....pp...sd...',
             '...ppp....pp..'],
    'run1': ['..............',          # up on one foot, the other passing
             '...cccc.......',
             '..cccccc......',
             '..cceccccb..ff',
             'kkgwgcccbbbff.',
             '...wwwccbbbbf.',
             '...wwwwwbbbb..',
             '...wwwwwwbbbd.',
             '...wwwwwwwbbd.',
             '....swwwwwbbd.',
             '....sswwwsbdt.',
             '.....ssssddtt.',
             '.......pppd...',
             '......ppp.....'],
    'run2': ['....cccc......',          # far foot forward
             '...cccccc.....',
             '...cceccccb...',
             '.kkgwgcccbbb..',
             '....wwwccbbbb.',
             '....wwwwwbbbf.',
             '...wwwwwwbbbff',
             '...wwwwwwwbbdf',
             '....wwwwwwbbd.',
             '....swwwwwbbd.',
             '.....swwwsbdt.',
             '.....ssssdddt.',
             '.....sp..pp...',
             '....pp....pp..'],
    'run3': ['...cccc.......',
             '..cccccc......',
             '..cceccccb....',
             'kkgwgcccbbb...',
             '...wwwccbbbb..',
             '...wwwwwbbbbf.',
             '...wwwwwwbbbff',
             '...wwwwwwwbbdf',
             '....wwwwwwbbd.',
             '....swwwwwbbd.',
             '....sswwwsbdt.',
             '.....ssssddtt.',
             '......pp.pd...',
             '.....ppp......'],
    'belly': ['...cccc.......',          # flat on the foam
              '..cceccccbbb..',
              'kkgwccbbbbbbbd',
              '...wwwfffbbbdt',
              '....sswwffssd.'],
    'shake0': ['...cccc....',          # shaking the water off, flippers out
               '..cccccc...',
               '..ccecccb..',
               'kkgwgcccb..',
               '..wwwccbb..',
               '..wwwwbbb.f',
               '.fwwwwbbbff',
               'ffwwwwwbbf.',
               '..wwwwwbbd.',
               '..wwwwwbbd.',
               '..swwwwsbd.',
               '..sswwssdd.',
               '...sssddtt.',
               '..ppp..pp..'],
    'shake1': ['....cccc...',
               '...cccccc..',
               '...bceccc..',
               '...bccggkk.',
               '...wcccw...',
               '..bwwwwwb..',
               '.ffwwwwbbf.',
               'ff.wwwwbbff',
               'f..wwwwbbdf',
               '..swwwwwbd.',
               '..swwwwsbd.',
               '..sswwssdd.',
               '...ssssdtt.',
               '..ppp..pp..'],
}
FOOT = {'stand': 4, 'turn': 5, 'back': 5, 'over': 4, 'lean': 7, 'run0': 7, 'run1': 7, 'run2': 7, 'run3': 7, 'belly': 6, 'shake0': 5, 'shake1': 5}    # the column over the feet
SPARE = (7, 9, 8, 5, 10)                                              # rows of the trunk a smaller, farther bird goes without, in this order
COAT = dict(c=('au_penguin', 3.8), b=('au_penguin', 3.4), d=('au_penguin', 2.5), f=('au_penguin', 2.0), w=('au_penguin', 8.6), s=('au_penguin', 6.4), g=('au_penguin', 6.4),
            k=('au_penguin', 0.2), e=('au_penguin', 0.0), p=('au_penguinfoot', 6.0), t=('au_penguin', 1.0))


def bird(kind, x, foot, high=14, flip=False):
    """A penguin as {(x, y): (ramp, step)}: `high` rows tall when it stands (9 to 14), its feet over column x on row `foot`, a lighter pixel along the top of its cap and back."""
    rows = list(BIRD[kind])
    if len(rows) == 14:
        gone = set(SPARE[:14 - high])
        rows = [r for j, r in enumerate(rows) if j not in gone]
    a = FOOT[kind]
    if high < 12:                                                  # a narrower one: a column of the trunk goes as well
        k = a + 1 if len(rows[0]) > 10 else a
        rows = [r[:k] + r[k + 1:] for r in rows]
    w = len(rows[0])
    if flip:
        rows, a = [r[::-1] for r in rows], w - 1 - a
    out = {}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == '.':
                continue
            name, s = COAT[ch]
            if ch == 'w' and len(rows) - j < 5:                    # the front turns under, away from the sky
                s = (6.8, 6.8, 6.8, 7.4, 8.0)[len(rows) - j]
            if ch in 'cb' and (j == 0 or rows[j - 1][i] == '.'):
                s += 1.5
            out[(int(x) - a + i, int(foot) - len(rows) + 1 + j)] = (name, s)
    return out


# ---- the plan of each version

# hor: the sea's first row; rest: the row the water comes back to; reach: rows the wash runs up the sand; sky: (row, step) stops on au_lastlight; glow: the column over which the last light lies
PLAN = {
    True: dict(hor=21, rest=36, reach=22.5, glow=45, sky=[(0, 0.6), (8, 2.0), (14, 3.6), (17, 5.6), (20, 7.8)], stars=[(9, 5, 8.6), (52, 3, 7.6), (33, 9, 6.6)],
               dune=[(0, 28), (5, 30), (10, 35), (15, 43), (19, 52), (22, 64)]),
    False: dict(hor=29, rest=41, reach=17.5, glow=45, sky=[(0, 0.5), (12, 1.6), (23, 2.9), (25, 3.1), (28, 7.8)], stars=[(6, 5, 8.6), (57, 9, 7.6), (60, 3, 6.4)],
                dune=[(0, 34), (5, 35.6), (10, 40), (15, 46), (19, 53), (22, 64)]),
}
DRIFTS = {True: [(47, 15.2, 11, 0.8), (26, 17.0, 9, 0.6), (58, 12.0, 8, 0.7)], False: [(50, 25.6, 9, 0.6), (30, 26.6, 7, 0.5)]}      # thin cloud: (column, row, half its width, half its height)


def down(art, row):
    """A row of the face's beach as a row of the art's, which is deeper."""
    return row if not art else 21 + (row - 29) * 1.28


# Time. The loop has 24 steps of two frames (0.4 s). The water and half of the penguins change on even frames, the others on odd ones, so that no single frame moves everything.
STEPS = FRAMES // 2
# the sea keeps a rhythm of 12 steps, given here in sixteenths: a swell stands up (6-9), folds (10), runs up the sand (11-14) and drains away
WASH = (.80, .62, .45, .30, .18, .09, .03, 0, 0, 0, .10, .32, .60, .86, 1.0, .95)
BORE = (4, 3, 2, 2, 1, 1, 1, 1, 1, 1, 2, 4, 5, 6, 6, 5)            # rows of white water behind the edge
FULL = (.52, .42, .34, .22, .1, 0, 0, 0, 0, .2, .5, .75, .9, .9, .8, .66)      # how closed it is
DEEP = (.78, .64, .50, .36, .2, .05, 0, 0, 0, .4, 1, 1, 1, 1, 1, .92)             # how much of the film behind it shows the sea's own blue
WALL = ((5, 9.0, 1.0), (6, 7.6, 1.2), (7, 6.0, 1.8), (8, 4.4, 2.6), (9, 2.6, 3.4), (10, 1.6, 2.0))      # the swell that will break: when, rows short of the edge, rows high


def tide(table, j):
    """A table of the wave at step j, between its sixteenths."""
    u = j * 16 / 12 % 16
    a = int(u)
    return table[a] + (table[(a + 1) % 16] - table[a]) * (u - a)


def edge(art, p):
    """The row of the water's edge in each column: shallow lobes, less far up at the dune's side."""
    P, w = PLAN[art], tide(WASH, p)
    lobe = 1.1 * np.sin(XX / 6.1 + 0.8) + 0.8 * np.sin(XX / 3.3 + 2.0)
    return P['rest'] - 0.05 * (XX - 32) + (P['reach'] * (0.60 + 0.40 * ease((XX - 12) / 30.0)) + lobe) * w + 0.5 * lobe * (1 - w)


def sky(T, art):
    P = PLAN[art]
    on = YY < P['hor']
    side = np.exp(-((XX - P['glow']) / 26.0) ** 2)
    st = sky_steps(P['sky'], YY)
    st = np.where(st > 3.2, 3.2 + (st - 3.2) * (0.55 + 0.45 * side), st)
    T.put(on, 'au_lastlight', whole(st, 4))
    for i, (x, y, a, b) in enumerate(DRIFTS[art]):
        u = (XX - x) / a
        thick = b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.6 + 0.9 * vn(XX / 3.4, 0 * XX, 1.0, 40 + i))
        T.put(on & (np.abs(YY - y) < thick), 'au_lastlight', whole(np.minimum(st + 1.6, 9), 4))
    for x, y, s in P['stars']:
        T.dot(x, y, 'au_lastlight', s)


def mirror(art):
    """The step of wet sand: the last light far out, under the glow, blue towards us."""
    P = PLAN[art]
    d = (YY - P['hor']) / (63 - P['hor'])
    side = np.exp(-((XX - P['glow'] + 6 * d) / (9.0 + 10 * d)) ** 2)
    return 4.9 - 1.5 * d + 1.5 * side * np.exp(-((d - 0.35) / 0.30) ** 2) + 0.7 * (vn(XX / 15.0, YY / 3.0, 1.0, 14) - 0.5)


def sands(T, art):
    P = PLAN[art]
    on = YY >= P['hor']
    d = np.maximum(YY - P['hor'], 0)
    n = vn(XX / (5.0 + 0.22 * d), YY * 1.0, 1.0, 33) + 0.35 * (vn(XX / 17.0, YY / 6.0, 1.0, 34) - 0.5)
    st = mirror(art)
    T.put(on, 'au_evesand', whole(st, 4))
    T.put(on & (n > 0.76), 'au_evesand', whole(st - 0.6, 4))
    T.put(on & (n < 0.17), 'au_evesand', whole(st + 0.7, 4))


def sea(T, art, p):
    """The sea to its last thin film: level swells with the light on them, the wave that stands up and folds, white water behind the edge and a broken lace that it leaves."""
    P, q, w = PLAN[art], p * 16 / 12 % 16, tide(WASH, p)
    ed = edge(art, p)
    d = YY - P['hor']
    gap = ed - YY                                                  # rows to the edge
    water = (d >= 0) & (gap > 0)
    span = P['rest'] - P['hor']
    side = np.exp(-((XX - P['glow']) / (8.0 + 0.5 * np.maximum(d, 0))) ** 2)
    st = mirror(art)
    T.put(water, 'au_evesand', whole(st + 0.5, 4))                 # the film
    thick = tide(DEEP, p)                                          # and while it is deep, the sea's own blue
    T.put(water & (vn(XX / 7.0, YY / 1.3, 1.0, 76) < thick), 'au_evesea', whole(4.3 - 0.5 * (YY - P['rest']) / P['reach'] + 1.7 * side + 0.8 * (vn(XX / 8.0, YY * 1.0, 1.0, 77) - 0.5), 4))
    deep = (d >= 0) & (YY < P['rest'] - 1 - 0.05 * (XX - 32))
    base = 3.5 - 0.10 * d + 3.6 * side * np.exp(-np.maximum(d, 0) / 5.0) + 1.2 * np.exp(-np.maximum(d, 0) / 1.2)
    T.put(deep, 'au_evesea', whole(base + 1.3 * (vn(XX / 9.0, YY * 1.0, 1.0, 3) - 0.5), 4))
    # far swells: long level lines that come nearer and grow, one after the other
    for k in range(3):
        t = (p / STEPS + k / 3) % 1
        y = P['hor'] + 1 + (span - 5) * t ** 1.4 + 0.5 * np.sin(XX / 9.0 + k)
        there = vn(XX / 10.0, 0 * XX + 5 * k, 1.0, 50) > 0.36
        T.put(deep & (np.abs(YY - y) < 0.5) & there, 'au_evesea', whole(base + 1.5 * np.sin(np.pi * t) + 0.3, 4))
        T.put(deep & (np.abs(YY - y - 1) < 0.5) & there, 'au_evesea', whole(base - 1.1 * np.sin(np.pi * t), 4))
    if 5 <= q <= 10:                                               # the next wave: a dark face under a light lip that starts to spill
        short, high = (float(np.interp(q, [a[0] for a in WALL], [a[n] for a in WALL])) for n in (1, 2))
        lip = P['rest'] - 0.05 * (XX - 32) - short - high + 0.8 * np.sin(XX / 11.0 + 0.6) + 1.1 * np.abs(XX - 38) / 30.0
        on = water & (YY >= lip) & (YY < lip + high + 1)
        T.put(on, 'au_evesea', whole(2.7 + 0.35 * (YY - lip) + 0.9 * side, 4))
        T.put(on & (YY < lip + 1), 'au_evesea', whole(3.2 + 0.4 * (q - 5) + 1.6 * side, 4))
        if q >= 7.5:
            T.put(on & (YY < lip + 1 + (q - 7) * vn(XX / 3.0, 0 * XX, 1.0, 81)), 'au_evefoam', whole(1.6 + 0.30 * (q - 7) + 1.2 * vn(XX / 2.0, YY, 1.0, 82) + 0.7 * side, 4))
    high, full = tide(BORE, p) * (1.2 if art else 1.0), tide(FULL, p)      # white water, thinning as it drains
    turn = int(p >= STEPS // 2 + 5) + int(p < 5)                   # the two waves of a loop are not alike
    n = vn(XX / 3.4, gap / 1.5, 1.0, 61 + turn)
    T.put(water & (gap <= high + 1.4 * (n - 0.5)) & (vn(XX / 2.6, gap / 1.3, 1.0, 71 + turn) < full), 'au_evefoam', whole(2.3 + 1.3 * (n - 0.4), 4))
    T.put(water & (gap > high) & (gap < high + 7) & (vn(XX / 4.6, gap / 0.9, 1.0, 73 + turn) < 0.34 * full), 'au_evefoam', whole(2.1 + 0.0 * XX, 4))
    broad = 1.0 + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, 62) > 0.55) * (w > 0.3)
    T.put(water & (gap <= broad) & (vn(XX / 4.0, 0 * XX + 1, 1.0, 63) > (0.12 if w > 0.2 else 0.34)), 'au_evefoam', whole(2.7 + 0.5 * min(1, 2 * w) + 0.6 * side + 1.2 * (vn(XX / 3.6, 0 * XX, 1.0, 66) > 0.62), 4))
    T.put((d > 1) & (gap <= 0) & (gap > -1.0), 'au_evesand', whole(st - 1.0, 4))
    return water


def on_dune(art):
    return YY + 0.5 > curve(PLAN[art]['dune'], XX + 0.5) + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, 5) - 0.5)


def dune(T, art):
    """The dune at the left: dry pale sand in dusk, its crest edged by the last light."""
    on = on_dune(art)
    top = curve(PLAN[art]['dune'], XX + 0.5)
    k = YY - top
    st = 4.3 - 0.05 * k + 0.8 * (vn((XX + 0.8 * YY) / 9.0, (YY - 0.7 * XX) / 2.6, 1.0, 17) - 0.5)
    T.put(on, 'au_evedune', whole(st, 2))
    T.put(on & (k < 1.6), 'au_evedune', whole(st + 1.5, 2))


def tussock(T, x, foot, tall, wide, seed, lit=0.0):
    """A clump of long grass: a dense dark heart, blades that bow outwards, unlike in length and tone, lighter on the side of the last light."""
    count = int(wide * 2.0)
    order = sorted(range(count), key=lambda i: float(_hash(i, 1, seed)))
    for i in order:
        u = (i + 0.5) / count * 2 - 1
        h = tall * (1 - 0.40 * u * u) * (0.62 + 0.48 * float(_hash(i, 2, seed)))
        bend = u * wide * 0.75 + 0.28 * wide * (float(_hash(i, 3, seed)) - 0.4)
        tone = (1.8, 3.0, 4.4)[int(_hash(i, 4, seed) * 3)] + 0.8 * u + lit
        steps = int(h * 2)
        for j in range(steps + 1):
            t = j / steps
            bx = x + u * wide * 0.36 + bend * t ** 2.0
            by = foot - h * (t - 0.16 * abs(u) * t ** 4)
            T.dot(bx, by, 'au_tussock', round(2 * (tone - 1.6 * (1 - t) + 0.8 * (t > 0.75))) / 2)


BACK = {True: [(2, 30, 9, 8, 21), (10, 36, 6, 5, 22)], False: [(2, 36, 9, 8, 21), (10, 41, 5, 5, 22)]}
NEAR = [(1, 57, 18, 8, 31), (9, 58, 16, 7, 36), (5, 63, 15, 9, 38), (14, 63, 14, 6, 41), (1, 68, 15, 8, 43), (10, 69, 15, 8, 47), (18, 67, 10, 5, 51)]      # rows of the face; the farthest first


def grass(T, art, near):
    """The clumps on the dune, or the near ones that hide whoever comes home: no light shows through their hearts."""
    if (art, near) not in _GRASS:
        G = Tones()
        for x, foot, tall, wide, seed in ([(x, down(art, f), h, w, s) for x, f, h, w, s in NEAR] if near else BACK[art]):
            if near:                                               # the dark heart of each clump
                u = (XX - x) / (0.85 * wide)
                G.put((np.abs(u) < 1) & (YY > foot - 0.62 * tall * np.sqrt(np.clip(1 - u * u, 0, 1))), 'au_tussock', whole(1.0 + 1.0 * vn(XX / 1.5, YY / 3.0, 1.0, seed), 2))
            tussock(G, x, foot, tall, wide, seed, 0.4 if near else 0.5)
        for _ in range(3):
            on = G.step >= 0
            n = shifted(on, 1, 0).astype(int) + shifted(on, -1, 0) + shifted(on, 0, 1) + shifted(on, 0, -1) + ((XX == 0) | (YY == N - 1))
            G.put(~on & (n >= 3), 'au_tussock', 1.8)
        if near:
            top = down(art, 45.0) + 0.035 * XX ** 2 + 2.0 * vn(XX / 1.7, 0 * XX, 1.0, 13)
            G.put((G.step < 0) & (XX < 16) & (YY > top), 'au_tussock', whole(1.2 + 1.4 * vn(XX / 1.3, YY / 4.0, 1.0, 12), 2))
        _GRASS[art, near] = G
    G = _GRASS[art, near]
    T.put(G.step >= 0, 'au_tussock', G.step)


_GRASS = {}
ROCKS = [(60, 40.0, 5.6, 4.2, 3), (53, 40.6, 2.6, 2.6, 8), (64, 43.5, 4.0, 3.2, 6)]      # low basalt at the water's edge: column, foot (a row of the face), half width, height


def rocks(T, art):
    for x, foot, half, high, seed in ROCKS:
        f = down(art, foot)
        high = high * (1.25 if art else 1)
        top = f - high * np.clip(1 - ((XX - x) / half) ** 4, 0, 1) ** 0.6 * (0.62 + 0.6 * vn(XX / 2.2, 0 * XX, 1.0, seed))
        on = (YY >= top) & (YY <= f) & (np.abs(XX - x) < half)
        T.put(on, 'au_darkrock', whole(2.2 + 1.6 * (vn(XX / 1.8, YY / 1.5, 1.0, seed) - 0.5), 2))
        T.put(on & ~shifted(on, 0, 1), 'au_darkrock', whole(5.2 + 1.2 * (vn(XX / 2.0, YY, 1.0, seed + 1) - 0.5), 2))
        T.put(on & (YY > f - 1) & (vn(XX / 2.0, 0 * XX, 1.0, seed + 2) > 0.45), 'au_evefoam', 3.4)


# ---- what each penguin does. Rows are the face's; `down` gives the art's

def height(foot):
    return int(np.clip(9 + (foot - 44) / 3.0, 9, 13))


# the first landing: column, row of the feet, the step at which it runs back, and its drawings (from step, drawing, turned to the right)
FIRST = [
    (34, 46, 9, [(0, 'back', 1), (2, 'stand', 0), (4, 'over', 0), (5, 'lean', 0), (6, 'over', 0)]),
    (47, 45, 8, [(0, 'stand', 0), (1, 'turn', 0), (2, 'stand', 0), (4, 'lean', 0), (6, 'stand', 0)]),
    (58, 48, 7, [(0, 'stand', 0), (3, 'turn', 0), (5, 'lean', 0), (7, 'over', 0)]),
    (20, 48, 7, [(0, 'stand', 1), (2, 'stand', 0), (3, 'over', 0), (4, 'stand', 0), (5, 'over', 0)]),
    (43, 53, 9, [(0, 'over', 0), (2, 'turn', 0), (3, 'stand', 0), (4, 'lean', 0)]),
    (54, 56, 7, [(0, 'turn', 0), (2, 'stand', 0), (3, 'over', 0), (4, 'turn', 0), (6, 'lean', 0)]),
    (32, 57, 8, [(0, 'stand', 0), (2, 'lean', 0)]),                # the brave one
]
BOLD = 6
TURN = (0, 0, 0, 1, 1, 0, 1), (1, 1, 1, 0, 0, 1, 0)              # who moves on odd frames, in each landing
# the second landing: column, row, the step at which it stands up, the step at which it sets off, columns a step, the row at which it reaches the grass
SECOND = [
    (19, 47, 12, 13, 3.6, 57), (24, 51, 11, 12, 3.4, 60), (30, 47, 12, 14, 3.8, 57), (35, 54, 13, 14, 3.8, 61), (41, 48, 13, 14, 3.8, 57), (46, 56, 14, 15, 4.0, 61),
    (52, 52, 14, 15, 2.6, 58),
]
SMALL = 6                                                          # the last one: smaller, stops to shake itself
TROT = ('run0', 'run1', 'run2', 'run3')


def flock(k):
    """Every penguin of frame k: (drawing, column, row, height, turned right, rows under water). Times run on past the loop's end for whoever is not home by then."""
    out = []
    for i, (x, y, flee, acts) in enumerate(FIRST):                 # the first landing, from the foam of the wave before
        q = (k + TURN[0][i]) // 2
        q = q - STEPS if q > STEPS - 4 else q
        if q > 10:
            continue
        h = height(y)
        if q < 0:
            sink = 3 * (-q) + i % 2                                # they come up out of it one after the other
            if sink < h - 1 and not (i == BOLD and q < -1):
                out.append(('stand' if i % 3 else 'turn', x - q // 2 * (i % 2), y, h, i % 4 == 3, sink))
            continue
        kind, right = [(a[1], a[2]) for a in acts if a[0] <= q][-1]
        if i == BOLD and q >= 3:
            n = min(q, 5) - 2
            x, y, kind = x - 2.3 * n, y + 0.4 * n, TROT[n % 4] if q < 6 else 'over'
        if q >= flee:
            n = q - flee + 1
            x, y = x + 3.2 * n, y - 1.8 * n
            kind, right = TROT[(n + i) % 4], 1
            wet = tide(WASH, k // 2) * 17 + 41 - y
            if wet > 6:
                continue
            if wet > 1:                                            # it dives into the foam
                kind = 'belly'
        out.append((kind, x, y, height(y), right, 0))
    for i, (x, y, up, go, pace, goal) in enumerate(SECOND):
        j = (k + TURN[1][i]) // 2
        j = j + STEPS if j < 6 else j
        h = height(y) if i != SMALL else 9
        if j < up:
            if (up - j) * 3 < h - 1:
                out.append(('stand' if i % 3 else 'turn', x + (up - j), y, h, i in (2, 5), (up - j) * 3))
            continue
        if j < go:
            out.append((('lean', 'over', 'stand', 'turn', 'stand', 'lean', 'stand')[i], x, y, h, 0, 0))
            continue
        n = j - go + 1
        kind = TROT[(n + i) % 4]
        if i == SMALL:
            if 16 <= j <= 18:
                kind = 'shake0' if j != 17 else 'shake1'
            n = min(n, 2) if j < 19 else 2 + (j - 18) * 2.35
        nx = x - pace * n
        if nx < 7:
            continue
        ny = y + (goal - y) * min(1, (x - nx) / (x - 11))
        out.append((kind, nx, ny, height(ny) if i != SMALL else 9 + (ny > 55), 0, 0))
    return out


def stand(T, art, body, foot, wet):
    """Lay a penguin: a dark line where its outline meets another's white front or foam, and on wet sand an image one or two steps from the sand's own tone, broken by a ripple."""
    here = np.zeros((N, N), bool)
    for x, y in body:
        if 0 <= x < N and 0 <= y < N:
            here[y, x] = True
    ring = (shifted(here, 1, 0) | shifted(here, -1, 0) | shifted(here, 0, -1)) & ~here
    T.step[ring & T.isa('au_penguin') & (T.step > 5)] = 3.6
    m = ring & T.isa('au_evefoam')
    T.step[m] = np.minimum(T.step[m], 2.6)
    if wet:
        for k, up in ((1, 2), (2, 4), (4, 7), (5, 9)):
            r = foot + k
            if r >= N:
                continue
            for x in range(N):
                b = body.get((x, foot - up))
                if b and T.name[r, x] == T.index('au_evesand') and not (k > 2 and _hash(x, r, 72) < 0.35):
                    T.dot(x, r, 'au_evesand', T.step[r, x] + (0.8 if b[1] > 5 else -0.7))
    for (x, y), (name, s) in body.items():
        T.dot(x, y, name, s)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        sands(T, art)
        _STILL[art] = T
    return _STILL[art]


def scraps(on, most=4):
    """The pixels of a mask that hang together in groups of no more than `most`."""
    left, out = set(zip(*np.nonzero(on))), []
    while left:
        group = [left.pop()]
        for y, x in group:
            near = {(y + j, x + i) for j in (-1, 0, 1) for i in (-1, 0, 1)} & left
            left -= near
            group += near
        if len(group) <= most:
            out += group
    return out


def scene(k, art):
    T = still(art).copy()
    water = sea(T, art, k // 2)
    if k % 2:                                                      # on odd frames half of the water, in patches, is a step ahead
        U = still(art).copy()
        more = sea(U, art, (k // 2 + 1) % STEPS)
        ahead = vn(XX / 6.0, YY / 5.0, 1.0, 95) > 0.5
        for name in U.names:
            m = ahead & U.isa(name)
            T.put(m, name, U.step)
        water = np.where(ahead, more, water)
    rocks(T, art)
    dune(T, art)
    grass(T, art, False)
    dry, bare = on_dune(art), T.copy()
    for kind, x, y, h, right, sink in sorted(flock(k), key=lambda b: b[2]):
        x, foot = int(round(x)), int(round(down(art, y)))
        if sink > 6 and not water[foot, min(63, max(0, x))]:           # the wave has not come this far yet
            continue
        body = bird(kind, x, foot + sink, h, bool(right))
        body = {k: v for k, v in body.items() if k[1] <= foot and (k[0] > 7 or x > 16)}
        stand(T, art, body, foot, not dry[min(foot, 63), min(63, max(0, x))])
        if sink or kind == 'belly' or (0 <= x < N and water[foot, x]):      # foam round what stands in the water
            for i in range(-6, 7):
                if (sink or kind == 'belly' or abs(i) < 5) and _hash(x + i, foot, 91) < (0.8 if sink or kind == 'belly' else 0.35):
                    T.dot(x + i, foot, 'au_evefoam', 3.6 + 1.2 * float(_hash(x + i, foot, 92)))
    grass(T, art, True)
    for y, x in scraps(T.isa('au_penguin')):                       # what shows past a nearer penguin and belongs to nothing
        T.step[y, x], T.name[y, x] = bare.step[y, x], bare.name[y, x]
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def calm(film_):
    """Hold the few pixels that several penguins and the water cross in quick turn: any that would come and go more than twice a second takes the middle one of each three frames."""
    for _ in range(4):
        light = pk.lightness(list(film_))
        fast = []
        for y, x in zip(*np.nonzero(np.ptp(light, axis=0) > 6)):
            at = pk._peaks(light[:, y, x], 6.0)
            if len(at) > 1 and min([b - a for a, b in zip(at, at[1:])] + [FRAMES - at[-1] + at[0]]) < 3:
                fast.append((y, x))
        if not fast:
            break
        for y, x in fast:
            row, lum = film_[:, y, x].copy(), light[:, y, x]
            for k in range(FRAMES):
                near = [(k - 1) % FRAMES, k, (k + 1) % FRAMES]
                film_[k, y, x] = row[sorted(near, key=lambda i: (lum[i], i))[1]]
    return film_


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = calm(np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


if __name__ == '__main__':
    skies = {'last light': [(y, pk.shade('au_lastlight', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
