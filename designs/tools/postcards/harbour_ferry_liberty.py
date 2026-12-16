"""harbour-ferry-liberty: New York Harbour at sunset, the Statue of Liberty and a ferry crossing, for the New York series.

The picture. The Statue of Liberty stands left of the middle on her stone pedestal, above the old star-shaped fort on a low wooded island. The sun is low beyond the harbour on the right, so her right-hand
edge, the crown's rays and the tablet catch pale gold and the rest of her is deep teal. The sky runs from violet through coral to gold, the water from gold at the horizon to violet near us, with a low invented
city in the haze.

Something alive. A broad double-ended ferry in deep blue and cream with one coral stripe, its windows lit and its passengers at the rail, gulls wheeling behind it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the ferry beside the island with the whole statue in view. It crosses to the left in front of the island, leaves, and
its wake fades; the gulls follow; another one just like it comes in on the right to the same place. The torch's flame glows slowly and the sun's path on the water breathes.

How the loop closes: the ferry moves 3 px a pose, 96 px in 32 poses, which is the panel and its own length, so one is leaving as the next arrives. Its windows stand 3 px apart.

The face. She stands in the left side column, smaller, her torch beside the clock and everything else below the date; the text is on plain sky. Nothing at x 10-54 above row 28 changes.

Helpers to copy: LIBERTY and LIBERTY_SMALL with PEDESTAL (drawn by hand), FERRY with ferry (crossing, with its wake and lit windows in the water), gulls (a flock that follows a boat round its lap).
The ramps and the painting helpers are the series' own, from brooklyn_bridge_dawn.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'harbour-ferry-liberty'
FRAMES, SPEED = 48, 200
META = {"title": "New York Harbour", "category": "creative",
        "description": "Sunset over New York Harbour: a lit ferry crosses past the Statue of Liberty with gulls wheeling behind it, and her torch glows. "
                       "#newyork #statueofliberty #pixelart"}
TEXT = ('#43102A', '#062C3C')         # the series' day and sunset pair, dark on pale

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunset sky: violet (0-1), orchid (2-3), rose (4-5), coral (6-7), gold (8), pale gold (9-10)
    'ny_sunset': pk.make_ramp(['#8A78C4', '#B890CC', '#E29CBC', '#FBA890', '#FFC67C', '#FFEAA8']),
    # river and harbour water: ink violet (0-2), slate violet (3-4), lilac (5-6), peach (7-8), gold (9-10)
    'ny_harbour': pk.make_ramp(['#262A5C', '#48508E', '#7C7EB8', '#B8A0C4', '#F2B8AC', '#FFE4AC']),
    # pale city haze, far blocks: violet-blue (0-2), lilac (3-5), rose lilac (6-7), peach (8), pale gold (9-10)
    'ny_haze': pk.make_ramp(['#5C64A0', '#8484BC', '#AE9CCC', '#D6AEC8', '#F8C4B4', '#FFE6B8']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
})
FINE = ('ny_sunset',)          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def sky(T, stops, glow=None, ramp='ny_sunset'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def cloud_bars(T, bars, ramp='ny_haze'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, the underside lit."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.8 * (YY == row), 2))


def skyline(T, blocks, foot, ramp='ny_haze', step=5.0, sun_x=None, edge=1.4):
    """A far city in haze, invented: (from column, width, rows tall, tone added), far ones first. One flat tone a block and a paler edge on the side toward the sun; no windows, no spires, no two
    neighbours alike. sun_x: blocks near that column melt into the glow."""
    for x, w, tall, tone in blocks:
        on = (XX >= x) & (XX < x + w) & (YY > foot - tall) & (YY <= foot)
        near = 0 if sun_x is None else 2.2 * np.exp(-((XX - sun_x) / 9.0) ** 2)
        T.put(on, ramp, whole(step + tone + near + edge * (XX < x + 1), 2))


def river(T, top, bands, ramp='ny_harbour', seed=2):
    """Still water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='ny_harbour'):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by under a step once a loop, one row after the other."""
    for i, (y, marks, step) in enumerate(rows):
        lift = 0.9 * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
        for x, long in marks:
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


# ---- drawn by hand. In the statue the letters j .. s are steps 0 .. 9 of ny_copper, A .. J steps 0 .. 9 of ny_stone; x y z the flame, u v its cup.

LIBERTY = ['...y...............',
           '..yzx..............',
           '..yzx.....n........',
           '..uvv..n..n..o.....',
           '...oq...n.n.o......',
           '...oq..norrsp.p....',
           '...oq...lnpqr......',
           '...npq..lnpqr......',
           '...npq..lnpq.......',
           '...mpq...npq.......',
           '...mopq...mo.......',
           '....mpqq..lm.......',
           '....lmpqqnlpqr.....',
           '.....lnpqqnlpqm.rs.',
           '......lnpqqnlplrrss',
           '......klnpqqnlkrrss',
           '......klmopqqnkrrs.',
           '......klmnopqmkrrs.',
           '......kllmnopqnkrs.',
           '......jklmmnopqqon.',
           '......jkllmmnopqo..',
           '.....jjkmlllmnpqr..',
           '.....jkmnnlkklpqs..',
           '.....jkmnpnlknqrs..',
           '.....jklnpolknqrs..',
           '.....jklnpomlnqrs..',
           '.....jklnpomlnqrs..',
           '.....jkmnpomlnqrs..',
           '.....jkmnqomlnqrs..',
           '....jjkmnqomlnqrss.']
PEDESTAL = ['...CGGGGGGGGGGHIJJ.',
            '...ABBBBBBBBBBCDFH.',
            '....BDEEEEEEEFGHI..',
            '....BDAAEAAEAAFHI..',
            '....BDAAEAAEAAFHI..',
            '....BDEEEEEEEFGHI..',
            '...BCDEEEEEEEFGHIJ.',
            '...BCDEEEEEEEFGHIJ.',
            '..BCCDEEEEEEEFGHIIJ',
            '..BCDDEEEEEEEFGHIIJ']
LIBERTY_SMALL = ['...y..............',
                 '..yzx.............',
                 '..yzx.....n.......',
                 '..uvv..n..n..o....',
                 '...oq...n.n.o.....',
                 '...oq..norrsp.p...',
                 '...oq...lnpqr.....',
                 '...npq..lnpqr.....',
                 '...npq..lnpq......',
                 '...mpq...npq......',
                 '...mopq...mo......',
                 '....mpqq..lm......',
                 '....lmpqqnlpqr....',
                 '.....lnpqqnlpm.rs.',
                 '......lnpqqnlkrrss',
                 '......klnpqqnkrrs.',
                 '......klmopqmkrrs.',
                 '......kllmnopqkrs.',
                 '......jklmnopqqo..',
                 '.....jjkmllmnpqr..',
                 '.....jkmnnlklpqs..',
                 '.....jkmnpnlkqrs..',
                 '.....jklnpolkqrs..',
                 '.....jklnpomlqrs..',
                 '.....jkmnqomlqrs..',
                 '....jjkmnqomlqrss.']
PEDESTAL_SMALL = ['...CGGGGGGGGGHIJJ.',
                  '...ABBBBBBBBBCDFH.',
                  '....BDEEEEEEFGHI..',
                  '....BDAAEAAEAAHI..',
                  '....BDAAEAAEAAHI..',
                  '....BDEEEEEEFGHI..',
                  '...BCDEEEEEEFGHIJ.',
                  '...BCDEEEEEEFGHIJ.',
                  '..BCDDEEEEEEFGHIIJ']
INKS = dict({ch: ('ny_copper', i) for i, ch in enumerate('jklmnopqrs')}, **{ch: ('ny_stone', i) for i, ch in enumerate('ABCDEFGHIJ')}, u=('ny_lamp', 2.6), v=('ny_lamp', 4.6))

# the ferry, heading left: c cream, C cream in shade, w lit window, W a dimmer one, S stripe, x t a passengers, b B n hull from its lit rail to the waterline, f F funnel, g wheelhouse glass
FERRY = ['.............ff.................',
         '...cccc.x....fF..x..x.cccc.....',
         '...gggC.t.xx.fF..a.xt.gggC.....',
         '..ccccccccccccccccccccccccccc..',
         '..CwwCwwCwwCWWCwwCwwCwwCwwCww..',
         '.ccccccccccccccccccccccccccccc.',
         '.SSSSSSSSSSSSSSSSSSSSSSSSSSSSS.',
         'nn.wwCwwCwwCwwCwwCwwCWWCwwCww.nn',
         'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
         '.BBBBBBBBBBBBBBBBBBBBBBBBBBBBBB.',
         '..nnnnnnnnnnnnnnnnnnnnnnnnnnnn..']
FERRY_INKS = dict(c=('ny_white', 7.6), C=('ny_white', 4.0), w=('ny_lamp', 8.0), W=('ny_lamp', 6.0), S=('ny_tomato', 6.0), x=('ny_lamp', 4.6), t=('ny_tomato', 7.4), a=('ny_lamp', 7.0),
                  b=('ny_steel', 4.8), B=('ny_steel', 3.0), n=('ny_steel', 0.8), f=('ny_steel', 2.0), F=('ny_steel', 3.6), g=('ny_lamp', 6.6))

# the island's trees, two unlike clumps: d dark leaf, t leaf, T leaf toward the sun
TREES = [['.ttT......',
          'dtttT.tT..',
          'ddtttttTT.',
          'ddttdttttT',
          'ddddddtttT'],
         ['.....ttT.....',
          '.tT.ttttT....',
          'dtttdtttTtT..',
          'ddttddtttttT.',
          'ddddddddtttTT',
          '.dddddddddt..']]

GULL = [['k......k', '.gw...g.', '..gwwg..', '...ww...'],
        ['.gw..wg.', 'k..gww.k', '....w...'],
        ['..gw.wg.', '.k.gww.k', 'k...w...'],
        ['.gw..wg.', 'k..gww.k', '....w...']]
GULL_INKS = dict(w=('ny_white', 9.0), g=('ny_white', 5.0), k=('ny_iron', 2.8))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (10, 2.25), (20, 4.0), (30, 5.5), (37, 6.5), (42, 7.0)], glow=(47, 41, 16, 1.6, 0.55), sun=(47.5, 38.5, 4.2), horizon=42,
        bars=[(30, 58, 11, 2, 3.75), (-14, 9, 22, 2, 5.25), (45, 76, 17, 2, 4.75)],
        blocks=[(32, 4, 3, .5), (35, 3, 5, 0), (38, 4, 2, .5), (52, 3, 3, .5), (55, 4, 6, 0), (58, 3, 4, .5), (61, 3, 3, 0)],
        statue=(9, 1), steps=((8, 30, 1), (3, 35, 3)), shore=46, isle=44, right=42,
        bands=[(43, 8.0), (44, 6.5), (46, 5.0), (49, 3.5), (54, 2.5), (59, 1.5)],
        path=[(43, [(43, 9)], 9.6), (45, [(45, 6), (53, 3)], 9.4), (47, [(42, 8)], 9.2), (49, [(46, 6)], 9.0), (51, [(43, 5), (50, 3)], 8.8), (58, [(44, 7)], 8.4), (60, [(47, 4)], 8), (62, [(43, 4)], 7.6)],
        ferry=(31, 57), gulls=[(33, 28, 2, 1.4, 4), (53, 24, 1.4, 1.4, 14), (72, 28, 2, 1.4, 24)]),
}
PLAN[False] = dict(
    sky=[(0, 1.5), (13, 1.75), (20, 2.5), (27, 3.75), (35, 5.25), (42, 6.5), (46, 7.0)], glow=(41, 45, 16, 1.6, 0.55), sun=(41.5, 42.5, 4.2), horizon=46,
    bars=[(46, 74, 9, 2, 3.25), (21, 43, 26, 2, 4.5), (49, 76, 28, 2, 4.75)],
    blocks=[(28, 4, 3, .5), (31, 3, 5, 0), (47, 3, 3, .5), (50, 4, 6, 0), (53, 3, 4, .5), (57, 3, 3, 0), (60, 4, 5, .5)],
    statue=(0, 12), steps=((-2, 21, 1), (-6, 25, 3)), shore=51, isle=49, right=31,
    bands=[(47, 8.0), (48, 6.5), (50, 5.0), (52, 3.5), (56, 2.5), (61, 1.5)],
    path=[(47, [(37, 9)], 9.6), (49, [(39, 6), (47, 3)], 9.4), (51, [(36, 8)], 9.2), (53, [(40, 6)], 9.0), (55, [(37, 5), (44, 3)], 8.8), (62, [(38, 6)], 8)],
    ferry=(31, 61), gulls=[(32, 34, 1.6, 0.6, 4), (53, 33, 1.4, 1.2, 14), (72, 33, 1.6, 1.2, 24)])
_STILL = {}


def still(art):
    """What never moves: (what lies behind the gulls, the island with the statue)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], P['glow'])
    cloud_bars(A, P['bars'], 'ny_sunset')
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'ny_sunset', 10)
    skyline(A, P['blocks'], P['horizon'], step=4.2, sun_x=x)
    river(A, P['horizon'] + 1, P['bands'])
    shade(A, P)
    island(B, P, art)
    _STILL[art] = A, B
    return _STILL[art]


def shade(T, P):
    """The island's shade in the water under it: broken level dashes, thinning toward us, with a few green ones under the statue."""
    x, y0 = P['statue'][0] + 5, P['shore']
    for j, marks in enumerate((((-9, 43),), ((-9, 12), (6, 22), (31, 7)), ((-4, 9), (8, 15), (26, 5)), ((2, 12), (17, 8)), ((6, 11),), ((1, 6), (10, 5)))):
        for a, long in marks:
            for q in range(a + x - 9, min(P['right'] - j, a + x - 9 + long)):
                T.dot(q, y0 + 1 + j, 'ny_harbour', 1.0 + 0.4 * j)
    for j, a, long in ((2, 1, 6), (4, 3, 5), (6, 0, 4)):
        for q in range(x + a, x + a + long):
            T.dot(q, y0 + 1 + j, 'ny_copper', 2.6 - 0.2 * j)


def island(T, P, art):
    """The low island: trees, the star fort's walls, the pedestal, and the statue."""
    x, top = P['statue']
    fig, base = (LIBERTY, PEDESTAL) if art else (LIBERTY_SMALL, PEDESTAL_SMALL)
    foot = top + len(fig) + len(base) - 1
    y = foot
    for a, b, tall in P['steps']:
        u = (XX - a) / (b - a)
        T.put((XX >= a) & (XX <= b) & (YY > y) & (YY <= y + tall), 'ny_stone', np.where(YY == y + 1, 6.6, 3.0) + whole(2.2 * np.clip(u - 0.45, 0, 1) * 1.6))
        y += tall
    T.put((XX <= P['right']) & (YY > y) & (YY <= P['shore']), 'ny_stone', np.where(YY == P['shore'], 0.6, 2.4))
    for a, rows in ((P['right'] - 45, TREES[0]), (P['right'] - 13, TREES[1])):
        T.sprite(rows, a, P['isle'], {ch: ('ny_forest', v) for ch, v in dict(d=1.6, t=2.8, T=4.4).items()})
    T.sprite(base, x, foot, INKS)
    T.sprite(fig, x, foot - len(base), INKS)


def flame(T, art, p):
    """The torch's flame, glowing up and down once a loop."""
    up = 0.9 * math.sin(2 * math.pi * p / BEATS)
    x, top = PLAN[art]['statue']
    T.sprite((LIBERTY if art else LIBERTY_SMALL)[:3], x, top + 2, dict(x=('ny_lamp', 5.6 + up), y=('ny_lamp', 7.0 + up), z=('ny_lamp', 9.0 + up / 2)))


def ferry(T, art, p):
    """The ferry crosses to the left, 3 px a pose on a 96 px lap, its wake fading behind it and its windows lying in the water as broken dashes."""
    x0, foot = PLAN[art]['ferry']
    wide = len(FERRY[-3])
    x = (x0 + wide - 3 * p) % 96 - wide
    for q in range(N):
        for lap in (q - x - wide + 3, q - x - wide + 99):
            if 0 <= lap < 40:
                for row, sink in ((0, 0.0), (2, 0.5)):
                    if _hash(q // 2, row, 4) < 0.85 - 0.016 * lap:
                        T.dot(q, foot - 1 + row, 'ny_harbour', 8.6 - 0.5 * (lap // 6) - sink)
    for i in range(wide):
        for row, step in ((1, 1.0), (3, 0)):
            if row == 1:
                T.dot(x + i, foot + row, 'ny_harbour', step)
            elif i in (3, 4, 5, 6, 9, 10, 15, 16, 17, 18, 19, 22, 23, 27, 28):
                T.dot(x + i, foot + row, 'ny_lamp', 5.4)
    T.sprite(FERRY, x, foot, FERRY_INKS)


def gulls(T, art, p):
    """Gulls wheeling behind the ferry, on its lap."""
    for x, y, rx, ry, at in PLAN[art]['gulls']:
        a = 2 * math.pi * (p + at) / BEATS * 2
        q = (x - 3 * p + rx * math.cos(a) + 12) % 96 - 12
        if PLAN[art]['statue'][0] + 16 <= round(q) <= 59:                  # gone once it is behind her, so that no scraps show
            T.sprite(GULL[(p + at) // 2 % 4], int(round(q)), int(round(y + ry * math.sin(a))), GULL_INKS)


def frame_at(p, art):
    A, B = still(art)
    T = Tones()
    over(T, A)
    dashes(T, PLAN[art]['path'], p)
    gulls(T, art, p)
    over(T, B)
    flame(T, art, p)
    ferry(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('ny_sunset', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
