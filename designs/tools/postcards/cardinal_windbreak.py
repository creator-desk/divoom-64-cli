"""cardinal-windbreak: a dozen cardinals in a snowy cedar windbreak keep dropping snow on one another, until one hen sits down on the very top; a farm in Iowa, held for 11 February 2029, on a 64x64 LED panel.

The picture. A still winter day with cream light low in a grey-violet sky and a few slow flakes. A row of dark, shaggy cedars stands under thick snow, and red birds sit all over it like fruit. Beside it is a plain white farmhouse with a gable, a porch and warm windows. Close to us a feeder full of corn swings on its cord from a snowy bough, with a buff hen on its tray.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A male flies up and lands on a bough, and its snow comes down on the male below. He shakes himself, flies up higher still and does the same to the first. The hen has watched this from the feeder. She leaves it swinging, flies to the very top of the tree and sits down. Nothing happens. Then the whole tree lets go: every bough goes white, the two rivals are carried down with the snow, and in the end there are only heaps with red crests sticking out. The hen looks down at them and flies back to her corn.

How the loop closes. In view, and with nothing put back by magic. The slide carries both males down to the two places the tale began from; it is the other one each time, and they look alike. The birds shake, the snow slips off the lower boughs and leaves their usual caps, the feeder swings again because the hen has landed on it, and the falling snow whitens the bare top.

The face. Clock and date stand on plain snow sky between a tall cedar on either side, with the dark text pair; the great cedar keeps below row 28. The tale is the same in both versions. Twelve birds in each: two hens and ten males on the face, three hens and nine males in the art.

Facts. Iowa State University Extension describes the eastern redcedar as 30 to 40 feet high and 10 to 20 wide, dark green, pyramidal when young and irregular with age, and widely planted for windbreaks and wildlife. The Missouri Department of Conservation describes the northern cardinal: 8 3/4 inches long, the male bright red with black around a large red bill, the female buffy and greyish brown with red in crest, wings and tail; both have a crest and come to feeders. A county conservation board in northeast Iowa names cracked corn among the foods for tray feeders.

Sizes. A sitting bird is 10 to 11 px high, the great cedar about 46 px in the art. A real cedar of that shape would leave a bird of one to three pixels, so the birds are drawn several times too large, or they would be red dots.

Where it departs from them. The bills are orange, not red, to show against the red faces. Snow does not fall from a whole tree because one small bird sits down on it, and no bird here is hurt or buried for more than a second or two. The feeder is a plain box with a long tray, made up, and so is the farm. How many cardinals gather in one windbreak was not checked.

New here: the ramps ia_snowsky, ia_hencardinal and ia_cardinalbill; `bird` with MALE, HEN, BIRD and LITTLE; `bough`, `crown`, `cedar`, `great`, `cover` and `buried` (two whole pictures, green and white, cross-faded pixel by pixel), `flock`, `threads`, `cloud`, `feeder`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cardinal-windbreak'
FRAMES, SPEED = 48, 200
META = {"title": "Red Birds in the Cedars", "category": "nature",
        "description": "Soft snow over an Iowa farmyard: a dozen cardinals flit in and out of the cedar windbreak, and whoever lands high up dumps the snow on somebody lower down. Then the hen from the corn feeder sits down on the very top. "
                       "#cardinal #iowa #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_creamsnow': pk.make_ramp(['#3E3A6C', '#6E6496', '#A494B4', '#D6C0BE', '#F4E2C6', '#FFF8E6']),
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_flour': pk.make_ramp(['#6A6284', '#A296A8', '#D2C4BE', '#ECE2D0', '#FAF4E4', '#FFFEF8']),
    'ia_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
    'ia_cardinal': pk.make_ramp(['#2E0A1E', '#6C1222', '#B41E26', '#E23E2C', '#F88058', '#FFD0A8']),
    'ia_snowsky': pk.make_ramp(['#544E6A', '#7C758C', '#A89FA9', '#D2C3B4', '#F2E2C6', '#FFF4DA']),
    'ia_hencardinal': pk.make_ramp(['#3A2230', '#74504A', '#AE8662', '#D2AE80', '#EED2A6', '#FCF0D4']),
    'ia_cardinalbill': pk.make_ramp(['#4A2030', '#9A4420', '#E07424', '#FA9C3A', '#FFC468', '#FFF0C0']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
})
# drawn in quarter steps
FINE = ('ia_creamsnow', 'ia_snowsky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the birds, drawn by hand, all looking to the left; the last row of a sitting bird is where it touches the snow
MALE = dict(l=('ia_cardinal', 7.0), R=('ia_cardinal', 5.6), C=('ia_cardinal', 5.6), r=('ia_cardinal', 4.4), d=('ia_cardinal', 3.2), D=('ia_cardinal', 2.4), k=('ia_cardinal', .2), m=('ia_cardinal', .8),
            O=('ia_cardinalbill', 6.0), o=('ia_cardinalbill', 4.4), s=('ia_creamsnow', 8.4), t=('ia_creamsnow', 6.4))
HEN = dict(MALE, l=('ia_hencardinal', 7.0), R=('ia_hencardinal', 5.4), r=('ia_hencardinal', 4.0), C=('ia_cardinal', 4.8), d=('ia_cardinal', 3.8), D=('ia_cardinal', 2.8), k=('ia_hencardinal', .2), m=('ia_hencardinal', 2.0))
BIRD = {
    'sit': ['....C......',
            '..CCr......',
            '.lRRR......',
            '.RkRr......',
            'OmmRr......',
            '.mRRRr.....',
            '.lRRRrd....',
            '..RRRrdd...',
            '...Rr..dDD.',
            '........DDD'],
    'up': ['O..CCC.....',
           'OoRRRC.....',
           '.mkRRr.....',
           '.mmRr......',
           '.lRRRr.....',
           '.lRRRrd....',
           '..RRRrdd...',
           '...Rr..dDD.',
           '........DDD'],
    'shut': ['....C......',
             '..CCr......',
             '.lRRR......',
             '.RdRr......',
             'OmmRr......',
             '.mRRRr.....',
             '.lRRRrd....',
             '..RRRrdd...',
             '...Rr..dDD.',
             '........DDD'],
    'down': ['...CCC.....',
             '..RRRr.....',
             '.RkRRRr....',
             '.mmRRRrd...',
             'OOlRRRrdd..',
             '...Rr..dDD.',
             '........DDD'],
    # under a load of snow: only crest, eye and bill look out
    'snowed': ['....C......',
               '..CCr......',
               '.lRRss.....',
               '.RkRsss....',
               'Ommsssss...',
               '.tsssssss..',
               '.sssssssss.',
               '.tssssssst.',
               '..tttttttt.'],
    'dusted': ['....s......',
               '..ssss.....',
               '.lRRR......',
               '.RkRr......',
               'OmmRss.....',
               '.mRRsss....',
               '.lRRRsss...',
               '..RRRrdd...',
               '...Rr..dDD.',
               '........DDD'],
    'high': ['.......rrd..',
             '......RRrd..',
             '..CC.RRrd...',
             '.lRRRRRr....',
             '.RkRRRr.....',
             'OmmRRRRrdd..',
             '.m.lRRr..dDD'],
    'level': ['..CC........',
              '.lRR.rrrd...',
              '.RkRRRrrrd..',
              'OmmRRRRrdd..',
              '.m.lRRr..dDD'],
    'low': ['..CC........',
            '.lRRRr......',
            '.RkRRRRrddDD',
            'OmmRRRrr....',
            '.m.RRRrd....',
            '....RRrrd...',
            '.....rrd....'],
}
# the ones farther off, in the other cedars
LITTLE = {
    'sit': ['..C....',
            '.CR....',
            'RkRr...',
            'OmRrr..',
            '.lRrdd.',
            '..Rr.DD'],
    'turn': ['..CC...',
             '.RRr...',
             '.RRrr..',
             '.lRrr..',
             '.lRrdd.',
             '..Rr.DD'],
}


def bird(T, x, y, look, hen=False, right=False, little=False, dim=0.0):
    """One bird, its foot in column x and on row y; right: it looks to the right."""
    rows = (LITTLE if little else BIRD)[look]
    ink = {k: (r, s - (dim if s < 8 else 0)) for k, (r, s) in (HEN if hen else MALE).items()}
    w, at = len(rows[0]), 3 if little else 4
    return T.sprite(rows, x - (w - 1 - at if right else at), y, ink, right)


# ---- the plan of each version

# sky: (row, step) stops; ground: the row where the trees stand
PLAN = {
    True: dict(sky=[(0, 2.0), (10, 3.0), (20, 4.6), (28, 6.4), (36, 7.6)], ground=57),
    False: dict(sky=[(0, 3.0), (12, 3.05), (25, 3.2), (30, 3.7), (35, 5.2), (40, 6.8)], ground=59),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def bough(T, x, y, wide, deep, snow, side=0, seed=0, dim=0.0):
    """One shaggy bough seen from outside: a tuft of cedar with snow on its back. (x, y): the middle of its upper edge; side: -1 or 1 droops outward; snow: 0 bare, 1 a cushion, 2.5 buried."""
    u = (XX - x) / (wide / 2.0)
    on = np.abs(u) <= 1
    top = np.round(y + 1.7 * np.maximum(0, u * side) ** 1.5 + 1.1 * u ** 4 + .8 * (vn(XX / 2.6, YY * 0, 1.0, seed) - .5))
    round_ = np.sqrt(np.clip(1 - u ** 2, 0, 1))
    low = top + np.round(deep * (.35 + .65 * round_) + 2.6 * (vn(XX / 1.15, YY * 0, 1.0, seed + 40) - .5))
    leaf = on & (YY >= top) & (YY <= low)
    d = (YY - top) / np.maximum(1, low - top)
    T.put(leaf, 'ia_cedar', whole(4.9 - 2.9 * d + 1.5 * (vn(XX / 1.4 + YY * .5 * (side or .4), YY / 1.1, 1.0, seed + 7) - .5) - dim, 2))
    up = np.round(min(snow, 1.35) * (.6 + 1.5 * vn(XX / 2.2, YY * 0, 1.0, seed + 3)) * (.35 + .75 * round_))
    down = np.round(max(0, snow - 1) * deep * .55 * (.5 + 1.0 * vn(XX / 1.6, YY * 0, 1.0, seed + 9)) * (.4 + .6 * round_))
    if snow > 0:
        q = YY - (top - up + 1)
        white = on & (q >= 0) & (YY <= top + down) & (up + down > 0)
        T.put(white, 'ia_creamsnow', whole(np.where(q < 1, 8.4, np.where(q < 2, 6.4, 4.6)) - .9 * (YY >= top + down) * (up + down > 1) - .5 * dim, 4))


def crown(T, x, top, foot, wide, seed, dim=0.0):
    """The dark inside of a cedar: broad, uneven, its outline torn."""
    u = np.clip((YY - top) / float(foot - top), 0, 1)
    half = wide / 2.0 * np.clip(u * 1.5 + .06, 0, 1) ** .62 * (1 - .22 * np.clip((u - .82) / .18, 0, 1)) + 2.4 * (vn(YY / 2.3, XX * 0 + (XX > x), 1.0, seed) - .5)
    on = (np.abs(XX - x) < np.maximum(half, 2.4)) & (YY >= top) & (YY <= foot)
    T.put(on, 'ia_cedar', whole(1.7 + 1.3 * (vn(XX / 1.6, YY / 2.4, 1.0, seed + 2) - .4) - dim, 2))


# the great cedar in the middle: name: (column, row) in the art, (column, row) on the face, width, depth, droop
BOUGHS = {
    'top': ((30, 13), (31, 37), 7, 5, 0), 'a': ((21, 18), (23, 40), 9, 5, -1), 's5': ((37, 24), (39, 43), 11, 5, 1),
    'h': ((31, 20), (33, 40), 9, 5, 0), 'i': ((29, 27), (31, 47), 10, 5, 0), 'b': ((20, 27), (19, 45), 12, 5, -1), 's4': ((28, 33), (28, 46), 13, 5, 0), 'c': ((41, 32), (43, 49), 10, 5, 1),
    'm3': ((18, 37), (20, 58), 12, 5, -1), 'g': ((38, 39), (38, 51), 10, 5, 1), 'd': ((25, 41), (24, 50), 10, 5, 0),
    's2': ((31, 44), (32, 53), 13, 5, 0), 's1': ((42, 47), (42, 56), 12, 5, 1), 'm4': ((17, 49), (14, 59), 12, 6, -1), 'e': ((29, 55), (28, 60), 14, 5, 0), 'f': ((39, 54), (39, 61), 10, 4, 0),
}
# the cedars beside it, back to front: column, top and foot (art, face), near, width, seed, dim, boughs (column, share of the height, width)
SIDES = [
    (13, (27, 30), 0, 19, 76, 1.0, [(12, .10, 6), (9, .30, 8), (16, .38, 8), (12, .56, 10)]),
    (47, (24, 29), 0, 19, 83, 1.0, [(47, .06, 5), (44, .22, 7), (50, .34, 8), (45, .48, 9), (51, .62, 9)]),
    (61, (7, 3), 0, 20, 97, .3, [(60, .02, 5), (57, .13, 7), (63, .17, 7), (59, .27, 9), (55, .38, 8), (63, .42, 9), (57, .52, 9), (62, .62, 10), (54, .66, 9)]),
    (3, (17, 5), 1, 25, 55, 0.0, [(3, .02, 6), (0, .12, 8), (6, .17, 8), (2, .27, 9), (9, .33, 8), (-1, .40, 9), (3, .55, 9), (11, .55, 9), (1, .60, 10), (7, .70, 11), (13, .76, 9), (2, .82, 11), (9, .90, 12)]),
]


def at(name, art):
    return BOUGHS[name][0 if art else 1]


def sky(T, art):
    st = sky_steps(PLAN[art]['sky'], YY)
    T.put(YY < 64, 'ia_snowsky', whole(st, 4))


def ground(T, art):
    G = PLAN[art]['ground']
    c = G - 5 + 1.6 * np.sin((XX - 6) / 11.0)
    T.put(YY >= np.round(c), 'ia_creamsnow', whole(np.clip(3.5 - .20 * (YY - c), 2.2, 8), 4))


def drift(T, art):
    """The snow at the foot of the trees, in front of the lowest boughs, with a cream crest."""
    G = PLAN[art]['ground']
    c = np.round(G + 3.4 + (0 if art else .4) - 1.9 * np.exp(-((XX - 24) / 13.0) ** 2) + .7 * np.sin(XX / 5.0 + 1) - .8 * np.exp(-((XX - 1) / 8.0) ** 2) + .6 * np.clip((XX - 44) / 8.0, 0, 1))
    lit = 5.4 + 2.2 * np.cos((XX - 20) / 9.0)                                  # cream only where the drift swells toward the light
    T.put(YY >= c, 'ia_creamsnow', whole(np.clip(np.where(YY - c < 1, lit, 4.4 - .45 * (YY - c)), 3.0, 8), 4))


HOUSE = ['..........ss.........',
         '........ssssss.CC....',
         '......sssttttssqq....',
         '....sssttwwwwttsss...',
         '...ssttwwwwwwwwttss..',
         '...ttwwwwwyywwwwwtt..',
         '....vvvvvvyyvvvvvv...',
         '....wwwwwwaawwwwww...',
         '....vvvvvvvvvvvvvv...',
         '....wwwwwwwwwwwwww...',
         '..ssssssssssssssssss.',
         '.ssssssssssssssssssss',
         '.tttttttttttttttttttt',
         '..pzzzzzzzzpzzzzzzzp.',
         '..pzyyyyzzzpzzzzddzp.',
         '..pzyyyyzzzpzzzzddzp.',
         '..pzaaaazzzpzzzzddzp.',
         '..pzzzzzzzzpzzzzddzp.',
         '.ffffffffffffffffffff']
INK = dict(s=('ia_creamsnow', 8.6), t=('ia_creamsnow', 3.4), w=('ia_flour', 4.5), v=('ia_flour', 3.5), z=('ia_flour', .8), y=('ia_lamp', 7.6), a=('ia_lamp', 5.6), p=('ia_flour', 5.0), d=('ia_barnred', 2.4), f=('ia_creamsnow', 4.6),
           Y=('ia_corngold', 6.8), c=('ia_corngold', 5.4), C=('ia_creamsnow', 8.6), q=('ia_barnred', 3.0), n=('ia_corngold', 4.0), b=('ia_darkwood', 4.6), B=('ia_darkwood', 3.0))


def house(T, art):
    T.sprite(HOUSE, 44, 53 if art else 56, INK)


def cedar(T, art, x, tops, near, wide, seed, dim, boughs):
    top = tops[0 if art else 1]
    foot = PLAN[art]['ground'] - (0 if near else 5)
    crown(T, x, top, foot, wide, seed, dim)
    for i, (bx, s, w) in enumerate(boughs):
        bough(T, bx, top + s * (foot - top), w, 5, 1.0 + .4 * _hash(i, seed, 3), np.sign(bx - x) * (abs(bx - x) > 2), seed + i, dim)


# the near bough on the left, and the feeder that hangs from it
HANG = {True: (8, 6), False: (8, 27)}                                            # where the cord is tied
FEEDER = ['.....B......',
          '...ssss.....',
          '..ssssss....',
          '.ssssssss...',
          'ttBBBBBBtt..',
          '.bYcYYcYb...',
          '.bcYYnYYb...',
          '.bYYcYYcb...',
          '.bYnYYcYb...',
          '.bcYYcYYb...',
          'BbbbbbbbbbbbbbbbB']
CORD = 9


def near_bough(T, art):
    x, y = HANG[art]
    for q in range(-1, 16):
        r = y - 1 + round(-.16 * (q - x) - .02 * (q - x) ** 2 * (q > x))
        T.dot(q, r, 'ia_darkwood', 2.4)
        if q < 9:
            T.dot(q, r + 1, 'ia_darkwood', 1.4)
        if q % 7 != 5:
            T.dot(q, r - 1, 'ia_creamsnow', 8.4)
    for q, r in ((3, 3), (2, 4)):
        T.dot(q, y + r - 1, 'ia_darkwood', 2.0)


def feeder(T, art, swing):
    x, y = HANG[art]
    for j in range(1, CORD + 1):
        T.dot(x + swing * j / float(CORD), y + j, 'ia_corngold', 7.4)
    T.sprite(FEEDER, x + round(swing) - 5, y + CORD + len(FEEDER) - 1, INK)


# the birds in the other cedars: column, row (art), column, row (face), hen, right
LITTLES = [((3, 33), (58, 23), 1, 0), ((3, 45), (4, 53), 0, 1), ((9, 56), (2, 35), 0, 1), ((58, 14), (61, 9), 0, 0), ((61, 25), (4, 16), 0, 0), ((48, 29), (49, 36), 0, 1), (None, (57, 60), 0, 0)]


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        ground(T, art)
        for s in SIDES[:3]:
            cedar(T, art, *s)
        house(T, art)
        cedar(T, art, *SIDES[3])
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


# ---- the tale, by pose
SWING = {0: -2, 1: -1, 2: 0, 3: 1, 4: 1, 5: 0, 6: -1, 7: 0, 11: -1, 12: -2, 13: -2.6, 14: -2, 15: 0, 16: 2, 17: 2, 18: 1, 19: 0, 20: -1, 21: -1.4, 22: -1, 23: 0, 24: .6, 26: 0, 29: -1, 30: -2, 31: -2.6}
FALL = 19                                                                       # the pose in which the top lets go


def cover(n, art, p, buried=False):
    """How much snow lies on a bough: 0 bare, 1 a cushion, 2.5 buried."""
    if n == 'top':
        return np.interp(p, [0, 18, 19, 20, 25, 31], [1.1, 1.1, .6, 0, 0, .9])
    if buried:
        return 2.6
    if p < 24:
        for name, land in (('s4', 4), ('s5', 11)):
            if n == name and p >= land:
                return .5 if p == land else .15
    return 1.0 + .3 * _hash(at(n, True)[0], 1, 5)


def buried(art, p):
    """How far the snow from above has covered each pixel of the great cedar: it comes down from the top and slips off again bough by bough."""
    y0, y1 = at('top', art)[1], PLAN[art]['ground']
    late = (YY - y0) / float(y1 - y0) + .35 * (vn(XX / 3.0, YY / 3.0, 1.0, 77) - .5)
    come = np.clip((p + 1 - FALL - 1.0 * late) / 5.3, 0, 1)
    go = np.clip((p - 24.9 - 1.0 * vn(XX / 9.0, YY / 5.0, 1.0, 78)) / 4.6, 0, 1)
    return come * (1 - go)


DIPS = {('s4', 4), ('s4', 5), ('s5', 11), ('s5', 12), ('top', 16), ('top', 17), ('top', 18), ('top', 19)}


def great(T, art, p, full=False):
    """The great cedar, its boughs dipping and its snow coming and going."""
    top, foot = at('top', art)[1], PLAN[art]['ground'] + 1
    crown(T, 30, top, foot, 34, 21)
    for i, n in enumerate(BOUGHS):
        (x, y), (w, d, side) = at(n, art), BOUGHS[n][2:]
        bough(T, x, y + ((n, p) in DIPS), w, d if art else d - 1, cover(n, art, p, full), side, 200 + 5 * i)


# who is where: from a pose on, (bough or column and row in the art and on the face, look, to the right)
FED = (17, 25), (17, 46)                                                         # on the feeder's perch, before it swings
FIRST = {0: ('s1', 'sit', 0), 1: ((40, 43), (40, 52), 'high', 0), 2: ((38, 38), (36, 49), 'level', 0), 3: ((33, 35), (32, 47), 'low', 0), 4: ('s4', 'sit', 0), 6: ('s4', 'down', 0), 8: ('s4', 'sit', 0),
         12: ('s4', 'dusted', 0), 13: ('s4', 'snowed', 0), 15: ('s4', 'dusted', 0), 16: ('s4', 'sit', 0), 18: ('s4', 'up', 1), 20: ('s4', 'dusted', 0), 21: ((29, 38), (30, 49), 'snowed', 0), 22: ('s2', 'snowed', 1), 28: ('s2', 'dusted', 1), 29: ('s2', 'sit', 1)}
SECOND = {0: ('s2', 'sit', 1), 4: ('s2', 'up', 0), 5: ('s2', 'dusted', 1), 6: ('s2', 'snowed', 1), 8: ('s2', 'dusted', 1), 9: ((35, 41), (36, 50), 'high', 1), 10: ((38, 33), (39, 46), 'low', 1), 11: ('s5', 'sit', 1),
          13: ('s5', 'down', 0), 16: ('s5', 'sit', 0), 18: ('s5', 'up', 0), 21: ('s5', 'dusted', 1), 22: ((40, 32), (41, 48), 'snowed', 1), 23: ((42, 40), (43, 52), 'snowed', 1), 24: ('s1', 'snowed', 0), 29: ('s1', 'dusted', 0), 30: ('s1', 'sit', 0)}
HER = {0: (*FED, 'sit', 0), 2: (*FED, 'down', 0), 5: (*FED, 'sit', 0), 7: (*FED, 'down', 0), 9: (*FED, 'sit', 0), 12: ((19, 20), (20, 43), 'high', 1), 13: ((22, 16), (23, 40), 'low', 1), 14: ((25, 12), (26, 37), 'level', 1), 15: ((28, 11), (29, 35), 'high', 1),
       16: ('top', 'sit', 1), 18: ('top', 'sit', 0), 23: ('top', 'down', 0), 26: ((27, 15), (27, 38), 'high', 0), 27: ((23, 18), (23, 41), 'low', 0), 28: ((20, 23), (20, 45), 'level', 0), 29: (*FED, 'sit', 0)}
THIRD = {0: ('m3', 'sit', 0), 20: ('m3', 'dusted', 0), 21: ('m3', 'snowed', 0), 27: ('m3', 'dusted', 0), 28: ('m3', 'sit', 0)}
FOURTH = {0: ('m4', 'sit', 1), 23: ('m4', 'dusted', 1), 24: ('m4', 'snowed', 1), 27: ('m4', 'dusted', 1), 28: ('m4', 'sit', 1)}
BELOW = {0: ((9, 62), (9, 62), 'down', 0), 3: ((9, 62), (9, 62), 'sit', 0), 7: ((9, 62), (9, 62), 'down', 0), 11: ((9, 62), (9, 62), 'sit', 0), 20: ((9, 62), (9, 62), 'up', 0), 25: ((9, 62), (9, 62), 'sit', 0), 29: ((9, 62), (9, 62), 'down', 0)}     # the one that eats what falls from the feeder
FIFTH = {0: ('e', 'sit', 0), 24: ('e', 'dusted', 0), 25: ('e', 'snowed', 0), 30: ('e', 'dusted', 0), 31: ('e', 'sit', 0)}


def flock(T, art, p):
    for tale, hen in ((THIRD, 0), (BELOW if not art else FOURTH, 0), (FIFTH, 1), (FIRST, 0), (SECOND, 0), (HER, 1)):
        if not art and tale is FIFTH:
            continue
        step = at_pose(tale, p)
        look, right = step[-2:]
        if isinstance(step[0], str):
            x, y = at(step[0], art)
            y += (step[0], p) in DIPS
        else:
            x, y = step[0 if art else 1]
            if step[0] is FED[0]:
                x += round(at_pose(SWING, p))
        if not art and tale is THIRD:
            right = 1
        bird(T, x, y, look, hen, right)


def threads(im, x0, x1, y0, y1, seed, n, strong=.8):
    """Snow sifting down: short soft threads."""
    for i in range(n):
        x = int(round(x0 + (x1 - x0) * _hash(i, seed, 1)))
        y = y0 + (y1 - y0) * _hash(i, seed, 2)
        for j in range(2 + int(2 * _hash(i, seed, 4))):
            q = int(round(y)) + j
            if 0 <= x < N and 0 <= q < N:
                im[q, x] += (POWDER - im[q, x]) * strong * (.6 + .4 * (j > 0))


POWDER = np.array([246.0, 232.0, 212.0])
# single falls: pose, column and row in the art, on the face, half width, rows, seeds
SIFT = {4: ('s4', 1, 5, 6, 9), 5: ('s4', 4, 9, 5, 9), 6: ('s4', 9, 13, 4, 5), 11: ('s5', 1, 5, 6, 9), 12: ('s5', 4, 9, 6, 9), 13: ('s5', 8, 12, 5, 5),
        8: ('s2', -3, 5, 7, 7), 15: ('s4', -3, 5, 7, 7), 27: ('m3', -3, 5, 7, 6), 28: ('s2', -3, 5, 7, 6), 29: ('s1', -3, 5, 7, 6), 30: ('e', -3, 4, 7, 6)}


def cloud(im, art, p):
    """The powder in the air round the tree while its snow comes down."""
    if not FALL <= p <= 27:
        return
    y0, y1 = at('top', art)[1], PLAN[art]['ground']
    k = np.clip((p + 1 - FALL) / 4.5, 0, 1)
    y = y0 + (y1 - y0) * k - 3
    a = np.clip(1.1 - ((XX - 30.5) / (7 + 15 * k)) ** 2 - ((YY - y) / (4 + 5 * k)) ** 2, 0, 1) * (.3 + .8 * vn(XX / 3.2, (YY - 2 * p) / 3.2, 1.0, 31))
    a = (a * {19: .15, 20: .3, 21: .4, 22: .4, 23: .4, 24: .35, 25: .25, 26: .15, 27: .08}[p] * (1 - buried(art, p)))[..., None]
    im += (POWDER - 8 - im) * a


def flakes(T, art, p):
    """Few slow flakes: each lane is a curve they all follow, a row a beat, sixteen rows apart."""
    b = p // 2
    for i, (x0, r0, amp) in enumerate(LANES):
        for k in range(5):
            y = r0 + 16 * k + b - 16
            x = int(round(x0 + amp * np.sin(y / 7.0 + i * 2.1)))
            if y >= 0 and (art or y > 29 or x < 9 or x > 55):
                T.dot(x, y, 'ia_creamsnow', 8.8)
                if i % 3 == 0:
                    T.dot(x + 1, y, 'ia_creamsnow', 7.2)


LANES = [(2, 3, 1.6), (13, 11, 2.4), (21, 6, 2.0), (33, 14, 2.6), (44, 1, 2.2), (52, 9, 2.0), (60, 5, 1.8)]


def scene(p, art):
    p %= BEATS
    k = buried(art, p)
    ims = []
    for full in (False, True) if k.max() > 0 else (False,):
        T = still(art)
        great(T, art, p, full)
        flakes(T, art, p)
        for a, f, hen, right in LITTLES:
            if not art or a:
                bird(T, *(a if art else f), 'sit', hen, right, True)
        drift(T, art)
        near_bough(T, art)
        feeder(T, art, at_pose(SWING, p))
        im = np.zeros((N, N, 3))
        T.lay(im)
        ims.append(im)
    im = ims[0] + (ims[-1] - ims[0]) * k[..., None]
    cloud(im, art, p)
    T = Tones()
    flock(T, art, p)
    T.lay(im)
    if p in SIFT:
        n, lo, hi, half, count = SIFT[p]
        x, y = at(n, art)
        h = 1 if art else .7
        threads(im, x - half, x + half, y + lo * h, y + hi * h, p, count)
    return np.clip(im, 0, 255)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the snow and the birds')


if __name__ == '__main__':
    skies = {'snow sky': [(y, pk.shade('ia_snowsky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
