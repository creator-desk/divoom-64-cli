"""fishing-stage: a red fishing stage on crooked stilts over still water at moonrise, for the Newfoundland and Labrador series.

The picture. Dusk, a violet-blue sky with the last rose at the horizon. One wooden shed stands at the end of a rough wharf: its long side in the last light, its gable end in shade, white boards at the corners and
round the door, one small window lit. Thin poles of unlike slant and spacing carry it over the water, and the water turns it all over: poles, wharf, red wall and window. On the wharf are two half-round lobster
traps of bent hoops and laths and an orange float; a yellow dory with a green rail hangs on a slack line; a gull stands on the ridge. On the right a full moon stands just over a low far shore, with its broken path on the water.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet; the gull looks over its shoulder and shuffles a pixel along the ridge; a small fish breaks the surface and one ring spreads
through the shed's reflection; the dory swings out on its line and comes back; the gull stretches a wing; the window warms; all is as it was. The moon keeps its place and its path shimmers slowly all the while.

The face. The same stage, lower, with the sky plain behind clock and date; the gull and the moon keep to the side columns. The reflection is foreshortened more (squash), so that the red wall still shows.

Ramps. The series' own (from iceberg_alley.py) for paint, wood, roof and lamp; nl_stage_sky, nl_stage_water and nl_stage_moon for a dusk with more violet in it. nl_stage_sky is safe behind the text to step 4.25.

Helpers of its own: shed, deck with rails, pots, dory, mirror (a still mirror in which paint keeps its own ramp and wood and roof go to the water's), PATH with glitter, ripple.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fishing-stage'
FRAMES, SPEED = 48, 200
META = {"title": "Fishing Stage", "category": "nature",
        "description": "The moon rises over a red fishing stage on crooked stilts in Newfoundland, with lobster pots on the wharf, a dory on its line and "
                       "a gull on the roof, all mirrored in still water. #newfoundland #moonrise #pixelart"}
TEXT = ('#D6F4FF', '#FFD262')                  # the series' dusk and night pair, light on dark
TEXT_DARK_MAX_LUMA = 0.095                     # no pixel behind the text may be lighter than this

# The series' ramps (from iceberg_alley.py), shadow .. full light, 11 steps (0-10), and this design's own nl_stage_* ones.
pk.register_ramps({
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # house green: deep (0-2), bottle green (3-4), painted green (5-6), mint (7-8), sunlit (9-10)
    'nl_paint_green': pk.make_ramp(['#0C3448', '#105C58', '#1C8C68', '#54B87C', '#A8DC9C', '#F4F8C8']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # weathered wood, stages and wharves: plum (0-2), silver brown (3-5), driftwood (6-7), sunlit (8-10)
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    # this design's dusk sky: deep violet-blue (0-2), violet-blue (3-4), violet (5-6), rose (7-8), last peach (9-10)
    'nl_stage_sky': pk.make_ramp(['#16245C', '#24347C', '#3E4A9C', '#7868B0', '#C88CB0', '#FFBE9C']),
    # the same sky in still water, a little deeper and bluer
    'nl_stage_water': pk.make_ramp(['#0C1C4C', '#16306C', '#2C4A90', '#5C62A8', '#A880B0', '#F0AC9C']),
    # honey-coloured laths of the lobster traps: plum (0-1), brown (2-4), honey (5-7), moonlit edge (8-10)
    'nl_stage_honey': pk.make_ramp(['#2A1838', '#6A3C40', '#A46844', '#D49850', '#F2C87C', '#FFECBC']),
    # the moon and its light on the water: violet (0-2), mauve (3-4), rose (5-6), pale gold (7-8), cream (9-10)
    'nl_stage_moon': pk.make_ramp(['#4C5CA4', '#8C74B0', '#D898A8', '#FFC890', '#FFE6A4', '#FFF8D8']),
})
FINE = ('nl_stage_sky',)                       # laid in quarter steps; the other ramps in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def far_coast(T, crest, foot, step=2.0, ramp='nl_fog'):
    """A low far shore in one flat tone: crest (column, row) points, a level foot, its lowest row a step and a half paler in the haze."""
    top = np.round(curve(crest, XX))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    T.put(on, ramp, step + 1.5 * (YY == foot))


def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


# ---- the stage

def shed(T, P):
    """The shed on its corner: the long side on the left in the last light, the gable end on the right in shade, one pitched roof."""
    x, side, gable, ridge, eave, foot = (P[k] for k in ('x', 'side', 'gable', 'ridge', 'eave', 'foot'))
    c, e = x + side, x + side + gable - 1                  # the corner column, the last column
    top = (c + e) / 2
    for y in range(eave, foot + 1):                        # the long side: level boards
        for q in range(x, c):
            T.dot(q, y, 'nl_red', 4.1 - 0.7 * ((y - eave) % 3 == 2) - 1.4 * (y == eave) - 0.7 * (y == foot))
    for y in range(ridge, foot + 1):                       # the gable end: upright boards
        half = (gable / 2) * min(1, (y - ridge + 1) / (eave - ridge))
        for q in range(c, e + 1):
            if abs(q - top) <= half:
                T.dot(q, y, 'nl_red', 2.7 - 0.5 * ((q - c) % 3 == 2) - 0.5 * (y == foot))
    rows = eave - ridge
    for k in range(rows + 1):                              # the roof's long slope: courses of shingle
        y = ridge + k
        a = x + (gable / 2) * (1 - k / rows) - 1
        b = c + (gable / 2) * (1 - k / rows) - 0.5
        for q in range(int(math.floor(a + 0.5)), int(math.floor(b + 0.5)) + 1):
            T.dot(q, y, 'nl_roof', 4.0 - 0.6 * (k % 3 == 2) + 0.5 * (_hash(float((q + k) // 4), float(k // 3), 5) > 0.6))
    for k in range(rows + 2):                              # white boards up the gable
        for s in (-1, 1):
            q = int(math.floor(top + s * (gable / 2) * k / rows + 0.5 * (s > 0)))
            T.dot(q, ridge + k, 'nl_white', 4.5 if s < 0 else 6.0)
    for q in range(int(round(x + gable / 2 - 1)), int(round(top)) + 1):
        T.dot(q, ridge, 'nl_roof', 7.0)
    for y in range(eave + 1, foot + 1):                    # corner boards
        T.dot(c, y, 'nl_white', 5.0)
        T.dot(e, y, 'nl_white', 4.0)
        T.dot(x, y, 'nl_white', 4.0)
    a, w, h = P['door']                                    # the door, framed in white
    for y in range(foot - h, foot + 1):
        for q in range(a, a + w):
            edge = q in (a, a + w - 1) or y == foot - h
            T.dot(q, y, 'nl_white' if edge else 'nl_red', 5.5 if edge else 0.8)
    T.dot(a + w - 2, foot - h // 2 + 1, 'nl_white', 4)
    a, b, w, h = P['window']
    for y in range(b - 1, b + h + 1):
        for q in range(a - 1, a + w + 1):
            T.dot(q, y, 'nl_white', 5.5 if y < b + h else 4.0)


def lamp(T, P, up):
    """The lit pane; up: the steps it warms by."""
    a, b, w, h = P['window']
    for y in range(b, b + h):
        for q in range(a, a + w):
            T.dot(q, y, 'nl_lamp', 6.4 + 0.5 * (y - b) + 0.6 * (q > a) + up)


def rails(T, P):
    """A few level rails between the stilts, each (number of the stilt on its left, row) in one bay only and ending on a stilt, so that none crosses one. They are too thin to show in the water."""
    at = lambda i, y: math.floor(P['posts'][i][0] + (P['posts'][i][1] - P['posts'][i][0]) * (y - P['deck'] - 2) / (P['water'] - P['deck'] - 2) + 0.5)
    for i, y in P['rails']:
        for q in range(at(i, y) + P['posts'][i][2], at(i + 1, y)):
            T.dot(q, y, 'nl_wood', 2.0)


def deck(T, P):
    """The wharf: a top of loose planks, a dark edge, and the stilts under it, far ones first."""
    d, end, W = P['deck'], P['end'], P['water']
    for q0, q1, w in P['far']:
        for y in range(d + 2, W - 2):
            u = (y - d - 2) / (W - d - 2)
            T.dot(q0 + (q1 - q0) * u, y, 'nl_wood', 0.6)
    for q0, q1, w, step in P['posts']:
        for y in range(d + 2, W):
            u = (y - d - 2) / (W - d - 2)
            q = math.floor(q0 + (q1 - q0) * u + 0.5)
            for j in range(w):
                T.dot(q + j, y, 'nl_wood', (step if j == 0 else 0.8) - 0.8 * (y >= W - 2))
    for q in range(-1, end + 1):
        T.dot(q, d, 'nl_wood', 5.0 - 1.2 * (q % 5 == 2))
        T.dot(q, d + 1, 'nl_wood', 3.4)
        T.dot(q, d + 2, 'nl_wood', 1.0)


# a half-round wooden lobster trap from its long side: t the top lath in the moon, l the long laths in front of the bent hoops h (the middle one steps aside under them, or it would make crosses),
# d the dark inside, b the flat base board
POT = ['..tttttt..',
       '.hddhdddh.',
       'hddddhdddh',
       'llllllllll',
       'hdddhddddh',
       'llllllllll',
       'hddddhdddh',
       'bbbbbbbbbb']
POT_INKS = dict(t=('nl_stage_honey', 8.0), l=('nl_stage_honey', 6.4), h=('nl_stage_honey', 4.4), d=('nl_stage_honey', 0.3), b=('nl_stage_honey', 5.0))


def pots(T, P):
    """Two traps side by side on the wharf, the right one a little nearer, a dark line where it stands before the other."""
    (a, b), (x, y) = P['pots']
    T.sprite(POT, a, b, POT_INKS)
    for j, row in enumerate(POT):
        T.dot(x + len(row) - len(row.lstrip('.')) - 1, y - len(POT) + 1 + j, 'nl_stage_honey', 0.0)
    T.sprite(POT, x, y, POT_INKS)


# a dory seen from the side and a little above. g rail, y lit plank, o lower plank, k inside, t a thwart, w waterline
DORY = ['gg............g',
        'yggggggggggggggy'[:15],
        '.ygkkkttkkkkgy.',
        '.yyggggggggyyy.',
        '..yyyyyyyyyyy..',
        '...ooooooooo...',
        '...wwwwwwwww...']
DORY_INKS = dict(g=('nl_paint_green', 5.6), y=('nl_yellow', 5.4), o=('nl_yellow', 3.4), k=('nl_wood', 0.8), t=('nl_wood', 5.0), w=('nl_stage_water', 0.4))


def dory(T, x, y):
    """The dory, its waterline on row y, and its reflection."""
    T.sprite(DORY, x, y, DORY_INKS)
    for d in range(1, 5):                                  # plain dark water under it, then its colours in pieces
        for q in range(x + 3, x + 12):
            T.dot(q, y + d, 'nl_stage_water', 2.0)
    for d, a, b, name, step in ((1, 3, 11, 'nl_yellow', 2.6), (2, 4, 7, 'nl_yellow', 3.2), (2, 8, 12, 'nl_yellow', 2.4), (3, 3, 10, 'nl_paint_green', 3.4), (4, 5, 8, 'nl_paint_green', 2.8)):
        for q in range(a, b):
            T.dot(x + q, y + d, name, step)


# the gull on the ridge, seen from its left side (drawn flipped, so that it looks toward the moon)
GULL = {'stand': ['.ww......', 'yww......', '.wwgg....', '.wwgggk..', '..www....', '..o......'],
        'back': ['.ww......', '.wwy.....', '.wwgg....', '.wwgggk..', '..www....', '..o......'],
        'half': ['.ww......', 'yww..gg..', '.wwgggg..', '.wwggk...', '..www....', '..o......'],
        'open': ['.ww...ggk', 'yww.gggk.', '.wwggg...', '.wwgg....', '..www....', '..o......']}
GULL_INKS = dict(w=('nl_white', 8.4), g=('nl_white', 4.4), k=('nl_roof', 1.4), y=('nl_yellow', 4.6), o=('nl_yellow', 3.0))


PLAN = {
    True: dict(sky=[(0, 1.0), (12, 2.75), (20, 4.5), (27, 6.25), (32, 8.0), (35, 9.0)], horizon=35,
               coast=[(50, 34.4), (54, 32.8), (59, 31.6), (64, 32)],
               bands=[(36, 8.5), (37, 7.5), (39, 6.5), (43, 5.5), (47, 4.5), (52, 3.5), (58, 2.5)],
               moon=(56.5, 17.5, 6.45), stars=[(45, 4, 4), (59, 7, 3), (36, 2, 2.5), (5, 3, 3.5)],
               x=2, side=18, gable=15, ridge=7, eave=16, foot=30, door=(26, 6, 11), window=(7, 20, 4, 5),
               deck=31, end=54, water=42, squash=1.15, seed=3,
               far=[(18, 17, 1), (44, 45, 1)],
               rails=[(1, 37), (3, 39)],
               posts=[(1, -1, 1, 1.4), (7, 9, 2, 3.4), (14, 13, 1, 1.4), (22, 21, 2, 3.4), (28, 29, 1, 1.4), (35, 34, 2, 3.4), (41, 41, 1, 1.4), (51, 52, 2, 3.6)],
               pots=[(35, 30), (44, 31)], float=(42, 31), dory=(40, 51), rope=[(35, 36), (36, 41), (38, 44)], gull=(14, 6), fish=(17, 56)),
    False: dict(sky=[(0, 1.5), (12, 2.75), (24, 4.0), (31, 5.5), (37, 7.0), (42, 8.75)], horizon=43,
                coast=[(44, 42.4), (49, 41.4), (54, 40.4), (59, 39.6), (64, 40)],
                bands=[(44, 8.5), (45, 7.5), (47, 6.5), (50, 5.5), (53, 4.5), (58, 3.5)],
                moon=(56.5, 29.5, 5.45), stars=[(5, 5, 4), (58, 9, 3), (62, 3, 3)],
                x=1, side=16, gable=13, ridge=26, eave=33, foot=43, door=(22, 5, 8), window=(6, 36, 3, 4),
                deck=44, end=49, water=51, squash=1.5, seed=5,
                far=[(16, 15, 1), (40, 41, 1)],
                rails=[(1, 48), (3, 48)],
                posts=[(1, -1, 1, 1.4), (7, 8, 2, 3.4), (13, 12, 1, 1.4), (20, 20, 2, 3.4), (25, 26, 1, 1.4), (32, 31, 2, 3.4), (37, 38, 1, 1.4), (46, 47, 2, 3.6)],
                pots=[(30, 43), (39, 44)], float=(37, 44), dory=(38, 60), rope=[(32, 48), (33, 51), (35, 53)], gull=(1, 25), fish=(13, 58)),
}


def mirror(T, S, W, squash, seed, pane):
    """What stands in the water turned over in it: every material on its own ramp, darker and fading toward us. The lit window (pane) stays whole: cut or slipped, so small a block is a letter."""
    for y in range(W, N):
        d = y - W
        up = W - 1 - int(d * squash + 0.5)
        if up < 0:
            break
        u = d / (N - W)
        sl = 1 if d in (10, 11, 20) else 0
        for x in range(N):
            lit = pane[0] - 1 <= x <= pane[0] + pane[2] and pane[1] - 1 <= up <= pane[1] + pane[3]
            q = x if lit else x + sl
            if not 0 <= q < N or S.step[up, q] < 0:
                continue
            if not lit and _hash(float((x + 5 * y) // 6), float(y), seed) < 0.30 * u - 0.02:
                continue
            name = S.names[S.name[up, q]]
            s = S.step[up, q]
            if name in ('nl_wood', 'nl_roof', 'nl_stage_honey'):
                hoop = (name, s) == POT_INKS['h']              # the traps' hoops are lost in the water, where they would cross the laths
                name, s = 'nl_stage_water', 0.4 + 0.35 * (0 if hoop else s)
            else:
                s = s * 0.75 - 0.2 if name != 'nl_lamp' else s - 1.4
            T.dot(x, y, name, s)


# the moon's broken path: for each row below the horizon, pieces of (first column from the middle, length)
PATH = [[(-3, 8)], [(-5, 9)], [(-2, 6)], [(-6, 3), (-1, 5)], [], [(-4, 7), (5, 2)], [(-1, 4)], [], [(-5, 4), (1, 5)], [], [(-2, 3), (3, 2)], [(-6, 2)], [(-3, 6)], [], [(0, 5)], [(-5, 3)], [], [(-2, 5), (5, 2)], [],
        [(-6, 3), (0, 3)], [], [(-3, 4)], [(3, 3)], [], [(-5, 2), (-1, 4)], [], [(1, 3)]]


def glitter(T, P, p):
    """The moon's light on the water: broken level pieces in their places, each swelling a pixel and dimming a step once a loop, one row after the other."""
    x, top = int(P['moon'][0]), P['horizon'] + 1
    for d, pieces in enumerate(PATH[:N - top]):
        for i, (a, long) in enumerate(pieces):
            w = math.sin(2 * math.pi * p / BEATS + 1.3 * d + 2.2 * i)
            for q in range(a, a + long + (w > 0.3)):
                end = q in (a, a + long - 1 + (w > 0.3)) and long > 2
                T.dot(x + q, top + d, 'nl_stage_moon', 8.8 - 0.14 * d + 0.7 * w - 1.6 * end)


def moon(T, P):
    """The full moon, plain, with a narrow glow of one sky step round it."""
    x, y, r = P['moon']
    f = np.hypot(XX - x, YY - y)
    i = T.index('nl_stage_sky')
    glow = 0.75 * np.exp(-((f - r) / 3.5) ** 2) * (f > r)
    on = (T.name == i) & (f > r)
    T.step = np.where(on, whole(T.step + glow, 4), T.step)
    T.put(f <= r, 'nl_stage_moon', 9.4)
    for a, b, c, e in ((-2.2, -1.6, 2.6, 1.5), (0.4, -3.0, 1.6, 1.2), (-3.4, 1.2, 1.4, 1.7)):      # three soft seas run together on one side, never two spots
        T.put((f <= r - 0.8) & (((XX - x - a) / c) ** 2 + ((YY - y - b) / e) ** 2 < 1), 'nl_stage_moon', 8.6)


# the story, by pose (32 a loop)
HEAD = {5: 'back', 6: 'back', 7: 'back', 18: 'half', 19: 'open', 20: 'open', 21: 'open', 22: 'half'}        # the gull's poses
STEP = {p: -1 for p in range(8, 27)}                                                                        # it shuffles a pixel along the ridge, and back
SWING = {12: 1, 13: 1, 14: 2, 15: 2, 16: 2, 17: 2, 18: 2, 19: 2, 20: 1, 21: 1, 22: 1}                       # how far the dory lies off its place
FISH = {8: ['.op.'], 9: ['..op.', '.oqqj', 'lqqo.'], 10: ['.oop.', 'oqqqj'], 11: ['.oo..']}       # a small fish breaks the surface and slips back
WARM = {22: 0.4, 23: 0.9, 24: 1.4, 25: 1.8, 26: 1.8, 27: 1.8, 28: 1.2, 29: 0.6}                             # the window's light


def ripple(T, W, x, y, r, strength, flat=0.34):
    """One ring spreading over the still water: two open arcs, pale water laid through the reflection, fading as it widens; it stays a pixel clear of white boards and the lit window, or they would make crosses."""
    i = T.index('nl_stage_water')
    for t in np.linspace(0, 2 * math.pi, int(16 * r) + 8, endpoint=False):
        a = (t / math.pi) % 2
        if 0.27 < a < 0.73 or 1.32 < a < 1.64:
            q, w = int(math.floor(x + r * math.cos(t) + 0.5)), int(math.floor(y + r * flat * math.sin(t) + 0.5))
            if 0 <= q < N and W < w < N and all(T.names[T.name[w, c]] not in ('nl_white', 'nl_lamp') for c in (max(0, q - 1), q, min(N - 1, q + 1))):
                T.step[w, q], T.name[w, q] = strength, i


def frame_at(p, art):
    """The picture at pose p."""
    P = PLAN[art]
    T, S = Tones(), Tones()
    sky(T, P['sky'], ramp='nl_stage_sky')
    for x, y, step in P['stars']:
        T.dot(x, y, 'nl_white', step)
    moon(T, P)
    far_coast(T, P['coast'], P['horizon'], step=3.5, ramp='nl_stage_sky')
    sea(T, P['horizon'] + 1, P['bands'], ramp='nl_stage_water')
    glitter(T, P, p)
    deck(S, P)
    shed(S, P)
    lamp(S, P, WARM.get(p, 0))
    pots(S, P)
    mirror(T, S, P['water'], P['squash'], P['seed'], P['window'])
    x, y = P['fish']
    if 10 <= p < 20:
        ripple(T, P['water'], x, y, 3.5 + 1.8 * (p - 10), 7.0 - 0.42 * (p - 10))
    if p in FISH:
        T.sprite(FISH[p], x - 2, y, inks('nl_white', light=0.5))
    over(T, S)
    rails(T, P)
    x, y = P['float']                                      # an orange float against the traps
    T.sprite(['.b.', 'aac', 'aac'], x, y, dict(a=('nl_red', 6.6), b=('nl_white', 5), c=('nl_red', 4.6)))
    x, y = P['dory']
    off = SWING.get(p, 0)
    rope = P['rope'] + [(x + 1 + off, y - 6)]
    for a, b in trace(rope):
        T.dot(a, b, 'nl_wood', 7.5)
    dory(T, x + off, y)
    x, y = P['gull']
    T.sprite(GULL[HEAD.get(p, 'stand')], x + STEP.get(p, 0) + (1 if art else 0), y, GULL_INKS, flip=True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stage')


if __name__ == '__main__':
    assert all(0.2126 * a + 0.7152 * b + 0.0722 * c <= TEXT_DARK_MAX_LUMA for a, b, c in
               ([(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in px] for px in film(False)[0][4:25, 17:46].reshape(-1, 3) / 255))
    skies = {'dusk': [(y, pk.shade('nl_stage_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
