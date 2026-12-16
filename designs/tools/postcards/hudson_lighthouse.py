"""hudson-lighthouse: a little brick lighthouse house alone in the Hudson River at sunset, for the New York series.

The picture. A cosy red brick keeper's house stands in the middle of a wide river on a round pier of grey stone: one tall brick storey, a second one under a slate mansard roof with white dormers,
a chimney, and at its near corner a short square tower with a small lantern room. The front is rosy in the last light, the side round the corner violet in shade. Behind, the Catskills lie in four
long rounded ridges, each a flat blue or violet, with half the sun in the dip of the farthest one. The water is in broad level bands of gold, rose and violet, with the house broken up in it.

Something alive. A freight barge heaped with gravel, pushed by a stout little tug with one lamp; a cormorant on a piling; a dinghy at the ladder.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the barge lies in full view left of the house. It goes on downriver and off the left edge while its double
comes in behind the house and at last stands in its place. A dormer window lights and later dims, the lantern glows up and down once, the cormorant opens its wings, shakes them and settles.

How the loop closes: the barge moves exactly one lap of 64 px, 2 px a pose; everything else starts and ends at rest.

The face. The house stands right of the middle and below the date, its tower in the right side column, plain sky behind the clock and date. Nothing at x 10-54 above row 28 changes.

Helpers to copy: ridges (long rounded hills, one flat tone each), house (walls, mansard, dormers, corner tower in sun and shade), pier (a round stone drum), broken (a compressed broken reflection
that keeps each material's own ramp), BARGE with barge (a lap behind a still subject).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hudson-lighthouse'
FRAMES, SPEED = 48, 200
META = {"title": "Hudson River Lighthouse", "category": "nature",
        "description": "A little brick lighthouse stands alone in the Hudson River at sunset, the Catskills blue behind it, as a tug pushes a gravel barge "
                       "past. #newyork #lighthouse #pixelart"}
# the series' day and sunset pair, dark on pale: a wine-brown clock and a harbour-teal date
TEXT = ('#43102A', '#062C3C')

# The series' ramps used here, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # river and harbour water: ink violet (0-2), slate violet (3-4), lilac (5-6), peach (7-8), gold (9-10)
    'ny_harbour': pk.make_ramp(['#262A5C', '#48508E', '#7C7EB8', '#B8A0C4', '#F2B8AC', '#FFE4AC']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # red barn boards: plum (0-2), barn shade (3-4), barn red (5-6), sunlit red (7-8), pale edge (9-10)
    'ny_barn': pk.make_ramp(['#361242', '#70203E', '#AC2E3A', '#D8503C', '#F4905C', '#FFD8A4']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # evening sky over the river: periwinkle (0-2), lilac (3-4), rose (5-6), apricot (7-8), pale gold (9-10); every step is safe behind the day pair
    'ny_hudson_sky': pk.make_ramp(['#8498DE', '#A4A6E4', '#CFB0DE', '#F4B4BE', '#FFC890', '#FFEBAA']),
    # the Catskills and the far shore: navy (0-1), deep blue (2-3), clear blue (4-5), blue-violet (6-7), lilac (8), rose (9-10)
    'ny_hudson_ridge': pk.make_ramp(['#222C62', '#344A94', '#5070BC', '#7C8ED2', '#AAA2DA', '#E6B4CA']),
    # brick in the last light: violet shade (0-3), wine (4), red brick (5-6), rosy (7-8), gold edge (9-10)
    'ny_hudson_brick': pk.make_ramp(['#33215C', '#5E3070', '#94385C', '#CC4E4A', '#F07C5C', '#FFCC98']),
    # the pier's grey stone: violet shade (0-2), slate (3-4), grey (5-6), pale grey (7-8), sunlit cream (9-10)
    'ny_hudson_stone': pk.make_ramp(['#38346C', '#5A5892', '#8482AE', '#B2AABE', '#E2CFC4', '#FFF0D0']),
})
FINE = ('ny_hudson_sky',)          # ramps laid in quarter steps; the others in half steps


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


# ---- the picture

# the lantern room by hand, the deck of its gallery last but one: k roof in shade, K its lit side, p posts, g glass, r the dark rail, R its lit side, w white deck, W the deck in the sun, s its shadow
LANTERN = {True: ['.....Kk.....',
                  '.....Kk.....',
                  '....KKkk....',
                  '...KKKkkk...',
                  '..KKKKkkkk..',
                  '...pggggp...',
                  '...pggggp...',
                  '...pggggp...',
                  '...pggggp...',
                  '.RRRRRrrrrr.',
                  '.RRRRRrrrrr.',
                  'WWWWWWWwwwww',
                  '.sssssssSSS.'],
           False: ['...Kk...',
                   '..KKkk..',
                   '.KKKkkk.',
                   '..pggp..',
                   '..pggp..',
                   '..pggp..',
                   '.RRRrrr.',
                   'WWWWWwww']}
LANTERN_INKS = dict(k=('ny_iron', 1.6), K=('ny_iron', 5.0), p=('ny_iron', 2.0), r=('ny_iron', 1.0), R=('ny_iron', 3.0), w=('ny_white', 3.6), W=('ny_white', 8.4), s=('ny_hudson_brick', 3.4),
                    S=('ny_hudson_brick', 0.6))

# a gravel barge heading left with the tug that pushes it: g gravel, G its sunny side, d its shaded side, r the hull, R its rail, b the waterline, c the cabin, C cabin in shade, w glass, l the lamp,
# f funnel, h the tug's hull, H its rail
BARGE = ['.................l....',
         '................cCCC..',
         '.................ww...',
         '...GGg....GGd...cCCCf.',
         '.GGggggdGGggggd.cCCCf.',
         'RRRRRRRRRRRRRRRHHHHHHH',
         'rrrrrrrrrrrrrrrhhhhhhh',
         '.bbbbbbbbbbbbb.bbbbbb.']
BARGE_INKS = dict(g=('ny_stone', 6.4), G=('ny_stone', 8.6), d=('ny_stone', 4.0), r=('ny_barn', 2.0), R=('ny_barn', 4.6), b=('ny_harbour', 0.4), c=('ny_white', 8.4), C=('ny_white', 5.4),
                  w=('ny_iron', 1.4), l=('ny_lamp', 9.0), f=('ny_tomato', 3.0), h=('ny_copper', 1.0), H=('ny_copper', 3.6))

# a cormorant on its piling, facing right: at rest, wings lifting, open, and shaking
CORMORANT = {'rest': ['.....kk..',
                      '.....koy.',
                      '.....k...',
                      '....kk...',
                      '...kKk...',
                      '..kKKk...',
                      '..kKk....',
                      '.kk......'],
             'lift': ['.....kk..',
                      '.....koy.',
                      '.kk..k...',
                      '.kKkkk...',
                      '..kKKk...',
                      '..kKKk...',
                      '..kKk....',
                      '.kk......'],
             'open': ['kk...kk..',
                      'kKk..koy.',
                      '.kKkkk...',
                      '.kKKKk...',
                      '..kKKk...',
                      '..kKKk...',
                      '..kKk....',
                      '.kk......']}
BIRD_INKS = dict(k=('ny_iron', 0.8), K=('ny_iron', 3.6), o=('ny_marigold', 4.0), y=('ny_marigold', 6.0))

# the dinghy at the ladder, seen from a little above, its bow to the left: W its pale rail, w the hull, v the hull's shade, t the thwart, b the waterline
DINGHY = ['..WWWWWW..',
          'WWttttWttW',
          '.wWWWWWWWv',
          '..wwwwwwv.',
          '...bbbbb..']
DINGHY_INKS = dict(W=('ny_white', 8.6), w=('ny_copper', 6.0), v=('ny_copper', 3.6), t=('ny_wood', 3.4), b=('ny_harbour', 0.6))

PLAN = {
    True: dict(
        sky=[(0, 0.5), (6, 1.5), (11, 3.0), (15, 5.0), (19, 7.0), (24, 9.0)], glow=(13, 21, 15, 1.6, 0.7), sun=(13.5, 20.5, 4.2), horizon=36,
        ridges=[([(-2, 17), (5, 18), (10, 21), (14, 22.4), (19, 21), (27, 17.4), (36, 17), (46, 20), (64, 24)], 8.0), ([(-2, 23), (6, 21.6), (13, 24.6), (21, 26), (29, 24), (50, 25), (58, 24), (64, 22.6)], 6.4),
                ([(-2, 25), (5, 26.6), (12, 29), (19, 28.4), (27, 29.6), (56, 29.4), (64, 28)], 4.4), ([(-2, 31), (7, 30), (15, 31.6), (24, 33), (57, 32), (64, 31)], 2.6)],
        shore=[(-2, 34), (6, 34.6), (14, 34), (22, 35), (56, 34.4), (64, 34)],
        house=dict(front=(26, 44), tower=(45, 50), turn=53, side=58, roof=22, eaves=29, base=41, top=17, windows=(29, 35, 41), pane=(33, 38), dormer=(25, 27), chimney=(32, 34, 17), slope=3,
                   tower_window=(47, 21, 26), door=(47, 49, 36), side_window=(55, 33, 37), lantern=(43, 4)),
        pier=(41.5, 42.5, 22.5, 3.0, 50, 4),
        bands=[(37, 8.6), (39, 7.6), (42, 6.4), (45, 5.0), (49, 3.8), (54, 2.8), (59, 1.8)],
        path=[(38, [(9, 10)], 9.8), (40, [(6, 6), (14, 5)], 9.4), (42, [(10, 7)], 9.0), (44, [(1, 4), (14, 3)], 8.6), (46, [(14, 4)], 8.0), (48, [(12, 5)], 7.4), (51, [(13, 4)], 6.6)],
        barge=(1, 38), bird=(3, 52), dinghy=(24, 58), ladder=(29, 46), bars=[(-6, 12, 5, 4.6), (4, 27, 9, 5.6), (58, 72, 13, 6.2)]),
    False: dict(
        sky=[(0, 0.0), (8, 0.75), (16, 1.75), (23, 3.25), (28, 5.25), (33, 8.0), (37, 9.0)], glow=(13, 32, 16, 1.4, 0.6), sun=(13.5, 31.4, 3.6), horizon=41,
        ridges=[([(-2, 28), (4, 28.6), (9, 31.6), (14, 33), (19, 31.8), (27, 28.6), (36, 28.4), (48, 31), (64, 33)], 8.0), ([(-2, 33.4), (6, 32.4), (13, 34.6), (22, 35.6), (31, 33.6), (64, 33)], 6.4),
                ([(-2, 35), (5, 36.2), (13, 37.6), (22, 37), (32, 38), (64, 36)], 4.4), ([(-2, 38.4), (8, 37.8), (17, 39), (28, 39.4), (64, 38)], 2.6)],
        shore=[(-2, 40), (8, 40.4), (20, 40), (32, 40.4), (64, 40)],
        house=dict(front=(37, 53), tower=(54, 57), turn=59, side=62, roof=32, eaves=37, base=46, top=27, windows=(39, 44, 49), pane=(40, 43), dormer=(34, 35), chimney=(42, 43, 28), slope=2,
                   tower_window=(55, 30, 33), door=(55, 56, 42), side_window=(61, 41, 43), lantern=(53, 19)),
        pier=(48, 47, 15.6, 2.4, 53, 3),
        bands=[(42, 8.4), (44, 7.2), (46, 6.0), (49, 4.6), (53, 3.4), (57, 2.4), (61, 1.6)],
        path=[(43, [(9, 10)], 9.8), (45, [(7, 5), (14, 5)], 9.4), (47, [(5, 4), (14, 5)], 8.8), (49, [(15, 6)], 8.2), (51, [(13, 4)], 7.4), (54, [(16, 5)], 6.2)],
        barge=(4, 43), bird=(2, 56), dinghy=(31, 60), ladder=(40, 50), bars=[(-5, 9, 25, 5.6)]),
}
_STILL = {}


def ridges(T, layers, shore, foot):
    """Long rounded mountains, far ones first: each a skyline of (column, row) and one flat tone, a little paler at its foot where the haze lies, with a soft lit rim toward the sun."""
    for pts, step in layers:
        top = np.round(curve(pts, XX))
        T.put((YY >= top) & (YY <= foot), 'ny_hudson_ridge', whole(step + 0.5 * (YY > top + 5) + 0.8 * (YY == top) * (step > 5), 2))
    top = np.round(curve(shore, XX) - 0.8 * (vn(XX, 0 * XX, 2.6, 5) > 0.5))
    T.put((YY >= top) & (YY <= foot), 'ny_hudson_ridge', 1.0)


def box(x0, x1, y0, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def bricks(x0, lit, seed):
    """One tone to a brick of 3 x 2 px, courses shifted, half a step up or down for a third of them."""
    row = np.floor(YY / 2)
    q = _hash(np.floor((XX - x0 + 2 * (row % 2)) / 3), row, seed)
    return lit + np.where(q < 0.2, -0.6, np.where(q > 0.82, 0.6, 0.0))


def window(T, x, y0, y1, glow, trim, wide=2):
    """A tall window of two panes, one above the other: a head and a sill, no bars. glow: the step of the lamp inside, or None."""
    T.put(box(x - 1, x + wide, y0 - 1, y0 - 1) | box(x - 1, x + wide, y1 + 1, y1 + 1), 'ny_white', trim)
    if glow is None:
        T.put(box(x, x + wide - 1, y0, y1), 'ny_iron', np.where(YY <= (y0 + y1) // 2, 3.6, 1.8))
    else:
        T.put(box(x, x + wide - 1, y0, y1), 'ny_lamp', np.where(YY <= (y0 + y1) // 2, glow, glow - 1.2))


def house(T, H, dormer=None, glow=8.0):
    """The keeper's house: its front in the last sun, the side round the near corner in violet shade, the square tower on that corner."""
    (a, b), (c, d), e, f = H['front'], H['tower'], H['turn'], H['side']
    roof, eaves, base = H['roof'], H['eaves'], H['base']
    # the side in shade, its eaves and foot a row nearer each other at the far end
    mid = (e + f) // 2 + 1
    T.put(box(d + 1, f, eaves, base - 1 * 1) | box(d + 1, mid, base, base), 'ny_hudson_brick', bricks(d, 1.6, 4))
    T.put(box(e + 1, f + 1, eaves, eaves), 'ny_white', 3.0)
    for j in range(roof, eaves):
        T.put(box(e + 1, f - round(H['slope'] * (eaves - 1 - j) / (eaves - 1 - roof)), j, j), 'ny_iron', 2.0)
    T.put(box(e + 1, f - H['slope'], roof - 1, roof - 1), 'ny_white', 3.0)
    # the front
    T.put(box(a, b, eaves, base), 'ny_hudson_brick', bricks(a, 6.8, 1) - 0.8 * (YY == eaves + 1))
    for j in range(roof, eaves):
        x0 = a + round(H['slope'] * (eaves - 1 - j) / (eaves - 1 - roof))
        T.put(box(x0, b, j, j), 'ny_iron', whole(4.4 + 0.6 * ((YY + np.floor(XX / 3)) % 3 == 0) + 1.6 * (XX == x0), 2))
    T.put(box(a + H['slope'] - 1, b, roof - 1, roof - 1), 'ny_white', 8.0)
    T.put(box(a - 1, b, eaves, eaves), 'ny_white', 8.8)
    x0, x1, y = H['chimney']
    T.put(box(x0, x1, y, roof - 2), 'ny_hudson_brick', np.where(XX == x1, 3.0, 6.0))
    T.put(box(x0, x1, y, y), 'ny_stone', np.where(XX == x1, 3.4, 7.0))
    # windows: three tall ones below, three dormers above them, the first below and the one round the corner lit
    for i, x in enumerate(H['windows']):
        window(T, x, *H['pane'], glow if i == 0 else None, 8.6)
        y0, y1 = H['dormer']
        T.put(box(x - 1, x + 2, y0 - 1, y1), 'ny_white', np.where(XX == x + 2, 5.6, 8.4))
        T.put(box(x, x + 1, y0 - 2, y0 - 2) & (YY > roof), 'ny_white', 8.4)
        window(T, x, y0, y1, dormer if i == 2 else None, 8.4)
        T.put(box(x - 1, x + 2, y1 + 1, y1 + 1) & (YY < eaves), 'ny_iron', 2.6)
    # the tower on the corner
    T.put(box(c, d, H['top'], base + 1), 'ny_hudson_brick', bricks(c, 7.6, 2))
    T.put(box(d + 1, e, H['top'], base), 'ny_hudson_brick', bricks(d, 1.0, 3))
    T.put(box(c, c, roof - 1, base + 1), 'ny_hudson_brick', 4.6)
    for x, lit in ((a, 8.0), (d, 8.6)):                    # pale corner stones
        T.put(box(x, x, H['top'] if x == d else eaves + 1, base) & (YY % 4 < 2), 'ny_stone', lit)
    x, y0, y1 = H['tower_window']
    window(T, x, y0, y1, None, 8.6)
    x0, x1, y = H['door']
    T.put(box(x0, x1, y, base + 1), 'ny_copper', np.where(XX == x1, 2.0, 3.4))
    T.put(box(x0 - 1 + (x1 - x0 < 2), x1 + (x1 - x0 > 1) * 0, y - 1, y - 1), 'ny_white', 8.0)
    x, y0, y1 = H['side_window']
    window(T, x, y0, y1, glow + 0.4, 3.6)


def pier(T, P):
    """A round pier of grey stone: its flat top a thin ellipse, its wall in big blocks that narrow round the curve, honey toward the sun and violet away from it, a wet dark foot."""
    cx, cy, rx, ry, foot, tall = P
    u = (XX - cx) / rx
    round_ = np.sqrt(np.clip(1 - u * u, 0, 1))
    low, rim = np.round(foot + ry * round_), np.round(cy + ry * round_)
    on = (np.abs(u) <= 1) & (YY <= low) & (YY > rim)
    turn = np.arcsin(np.clip(u, -1, 1))
    row = np.floor((YY - rim - 1) / 3)
    q = _hash(np.floor(turn * 5.2 + 0.5 * (row % 2)), row, 7)
    s = np.interp(u, [-1, -0.6, -0.1, 0.35, 0.7, 1], [7.6, 6.6, 5.0, 3.6, 2.2, 1.4]) + np.where(q < 0.3, -0.6, np.where(q > 0.7, 0.6, 0))
    T.put(on, 'ny_hudson_stone', whole(s))
    T.put(on & (YY >= low - 1), 'ny_harbour', np.where(YY == low, 0.4, 1.6))
    top = (np.abs(u) <= 1) & (np.abs(YY - cy) <= np.round(ry * round_)) & (YY <= rim)
    T.put(top, 'ny_hudson_stone', np.where(u > 0.45, 3.4, 8.0))
    T.put(top & (YY == rim), 'ny_hudson_stone', np.where(u > 0.45, 5.0, 9.4))
    return low


def broken(T, low, p, H, P):
    """The house in the water, squeezed to a few rows and laid as whole level bars: the pier's grey, then brick with the tower reaching furthest, the side in violet, and a thread of light under each
    lit window. Pairs of rows slip sideways by a pixel and back."""
    cx, cy, rx, ry, foot, tall = P
    (a, b), (c, d), e, f = H['front'], H['tower'], H['turn'], H['side']
    front = int(np.round(foot + ry))
    for y in range(foot - 1, N):
        n = y - front
        slip = (0, 0, 0, 1, 1, 0, -1, -1, 0, 0, 1)[(n + 3 * (8 <= p % 16)) % 11]
        for x in range(N):
            if abs(x - cx) > rx - 1 or y <= low[y, x]:
                continue
            q = x - slip
            if n <= 2:
                if abs(q - cx) < rx - 2 * max(0, n):
                    T.dot(x, y, 'ny_harbour', (4.4 if q < cx - 2 else 2.6) - 0.6 * (n % 2))
                continue
            m, gap = n // 3, n % 3 == 2                    # two rows of light, then one mostly of plain water
            if gap and not (c <= q <= d or (n == 5 and a + 4 <= q <= a + 8) or d < q <= d + 3):
                continue
            if n % 3 < 2 and _hash(math.floor((q + 2 * n) / 4), n, 11) < 0.26 + 0.04 * (n - 3):      # water showing through
                continue
            lit = min((abs(q - x0 - 0.5) for x0 in (H['windows'][0], H['side_window'][0])))
            if lit < 1 and not gap and (n + (q > d)) % 2:
                T.dot(x, y, 'ny_lamp', 6.4 - 0.25 * n)
            elif c <= q <= d:
                T.dot(x, y, 'ny_hudson_brick', 5.2 - 0.8 * gap - 0.2 * n)
            elif d < q <= f - m:
                T.dot(x, y, 'ny_hudson_brick', 0.8)
            elif a + m <= q < c:
                T.dot(x, y, 'ny_hudson_brick', 4.4 - 0.2 * n - 0.6 * (q % 9 == 4))


def still(art, dormer):
    """What never moves: (sky, mountains and river; the house on its pier)."""
    key = art, dormer
    if key not in _STILL:
        P, A, B = PLAN[art], Tones(), Tones()
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        x, y, r, up, flat = P['glow']
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
        A.put(YY < N, 'ny_hudson_sky', whole(np.clip(s, 0, 9.6), 4))
        for x0, x1, row, step in P['bars']:                # thin level clouds, lit from below
            u = (XX - x0) / (x1 - x0)
            A.put((u >= 0) & (u <= 1) & ((YY == row) | ((YY == row - 1) & (u > 0.2) & (u < 0.62))), 'ny_hudson_sky', step + 0.75 * (YY == row))
        x, y, r = P['sun']
        A.put(np.hypot(XX - x, YY - y) <= r, 'ny_hudson_sky', 10)
        ridges(A, P['ridges'], P['shore'], P['horizon'])
        river(A, P['horizon'] + 1, P['bands'])
        low = pier(B, P['pier'])
        house(B, P['house'], dormer)
        x, y = P['ladder']
        for j in range(y, int(low[0, x]) + 1):
            for i in (0, 2) if (j - y) % 2 else (0, 1, 2):
                B.dot(x + i, j, 'ny_iron', 4.6 if i == 1 else 2.4)
        _STILL[key] = A, B, low
    return _STILL[key]


def barge(T, art, p):
    """The barge and its tug go left, 2 px a pose on a lap of 64 px, so the loop ends with the double in the first one's place. A pale bow wave, a short wake that fades astern, a dark broken reflection."""
    x0, foot = PLAN[art]['barge']
    rows = BARGE
    wide = len(rows[0])
    for x in (x0 - 2 * p, x0 - 2 * p + 64):
        for i in range(wide):
            if 0 < i < wide - 1:
                T.dot(x + i, foot + 2, *(('ny_barn' if i < 15 else 'ny_copper', 1.8) if (i + x) % 7 > 1 else ('ny_harbour', 3.4)))
        for i in range(12):
            if i % 4 < 3:
                T.dot(x + wide + i, foot + 1 - (i > 5), 'ny_harbour', 9.4 - 0.2 * i)
        T.sprite(rows, x, foot + 1, BARGE_INKS)
        T.dot(x - 1, foot + 1, 'ny_foam', 8.0)
        T.dot(x, foot + 1, 'ny_foam', 7.0)


def rise(p, up, down):
    """0 to 1 between the poses of `up`, back to 0 between those of `down`."""
    return float(ease((p - up[0]) / (up[1] - up[0])) - ease((p - down[0]) / (down[1] - down[0])))


def frame_at(p, art):
    P = PLAN[art]
    warm = rise(p, (5, 10), (23, 29))
    A, B, low = still(art, None if warm <= 0 else round(2 * (2.0 + 6.0 * warm)) / 2)
    T = Tones()
    over(T, A)
    dashes(T, P['path'], p)
    barge(T, art, p)
    broken(T, low, p, P['house'], P['pier'])
    over(T, B)
    # the lantern: a soft steady light that swells and sinks once a loop
    glow = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    x, y = P['house']['lantern']
    T.sprite(LANTERN[art], x, y + len(LANTERN[art]) - 1, dict(LANTERN_INKS, g=('ny_lamp', 7.6 + 1.8 * glow)))
    # the dinghy on its line, the bird on its piling
    x, y = P['dinghy']
    T.sprite(DINGHY, x, y, DINGHY_INKS)
    x, y = P['bird']
    pose = 'open' if 12 <= p < 20 and p not in (15, 16) else 'lift' if 10 <= p < 22 else 'rest'
    for j in range(y + 1, min(N, y + 10)):
        for i, s in ((2, 5.0), (3, 3.0), (4, 1.4)):
            T.dot(x + i, j, 'ny_wood', s if j < y + 7 else 1.0)
    T.sprite(CORMORANT[pose], x, y, BIRD_INKS)
    # the light round the lantern, as steps on the sky's own ramp; on the face it holds still
    a, b = P['house']['lantern'][0] + (6 if art else 4), P['house']['lantern'][1] + (6.5 if art else 4)
    r = np.hypot(XX + 0.5 - a, YY - b)
    halo = (1.5 + (1.5 * glow if art else 0.6)) * np.exp(-(r / (5.5 if art else 4.0)) ** 2)
    im = np.zeros((N, N, 3))
    T.lay(im, lift=halo, only=('ny_hudson_sky',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ny_hudson_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
