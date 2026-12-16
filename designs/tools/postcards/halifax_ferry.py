"""halifax-ferry: a small lit harbour ferry crosses toward Halifax at dusk, for the Nova Scotia series.

The picture. A stubby ferry of our own, turquoise and cream with a coral stripe, its cabin windows lit, on violet-blue water. Behind it a boardwalk with a string of lamps and low wharf buildings, the city in
stepped blocks of violet, and on the hill, clear against the sky, the old town clock: a white tower of three tiers with a copper dome, a plain gold ball and a pale lit dial.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The ferry crosses from left to right and goes out. The lamp reflections break up where it has passed and come back to their places, the
lamps go down one after another behind it, and come up again as it comes round from the left. A gull glides past the clock, and three windows on the hill light for a while.

How the loop closes: the ferry's lap is the panel, its own length and a short gap, so there is never a second one.

The face. Everything lies 3 rows lower, the clock tower stands in the right-hand column, the ferry is 4 px shorter, and clock and date lie on plain dusk sky. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'halifax-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Halifax Harbour", "category": "creative",
        "description": "A small turquoise ferry with lit windows crosses the harbour toward Halifax, Nova Scotia, at dusk: lamps along the boardwalk, the city climbing its "
                       "hill, and the old town clock on top. #novascotia #halifax #pixelart"}
# the series' dusk and night pair, light on dark: a clock in pale lupin white and a date in lupin pink
TEXT_DARK = ('#F6ECFF', '#FFB8D4')
TEXT_DARK_MAX_LUMA = 0.085

# the series' ramps used here, as the opener (lupin_road.py) sets them, and this design's own: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # weathered shingle: violet (0-2), silver violet (3-5), silver (6-7), sunlit (8-10)
    'ns_shingle': pk.make_ramp(['#2C2858', '#544C80', '#8678A8', '#B4A4C0', '#E4CCCC', '#FFF2DA']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    # ground, boards and walls near a lamp at night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'ns_lamplit': pk.make_ramp(['#14184C', '#3A2C68', '#78406E', '#C06A5A', '#F6AA58', '#FFE8A8']),
    # ground and grass by night, no lamp: ink (0-2), blue (3-5), sea green (6-7), moonlit silver (8-10)
    'ns_night_ground': pk.make_ramp(['#0A143C', '#142A5C', '#204872', '#3C7090', '#7CAAB0', '#D0E6DC']),
    # this dusk: ink blue (0-2), deep blue violet (3-4), violet (5-6), rose lilac (7-8), coral rose (9-10)
    'ns_halifax_sky': pk.make_ramp(['#10143E', '#1E2670', '#3C3C98', '#7C5EB2', '#CC82B2', '#FAAE9E']),
    # the ferry's hull, turquoise: ink teal (0-2), deep turquoise (3-4), turquoise (5-6), aqua (7-8), pale (9-10)
    'ns_halifax_teal': pk.make_ramp(['#0E2C5C', '#14648A', '#1CA0AC', '#54D0C4', '#A8ECD8', '#F0FCEC']),
    # cream paint at dusk, the ferry's cabin and the clock tower: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), lit (9-10)
    'ns_halifax_cream': pk.make_ramp(['#3E3478', '#7064A8', '#AC90BE', '#E6BEC2', '#FCE4C4', '#FFFAE6']),
    # city blocks on the hill: ink violet (0-2), deep violet (3-4), violet blue (5-6), lilac (7-8), rose edge (9-10)
    'ns_halifax_block': pk.make_ramp(['#141646', '#282866', '#423E8C', '#6A5CAC', '#A084C4', '#E8A8BC']),
    # the harbour at dusk: ink blue (0-2), deep blue (3-4), violet blue (5-6), lilac (7-8), rose (9-10)
    'ns_halifax_water': pk.make_ramp(['#0E1642', '#182660', '#2A3E88', '#5256A6', '#9480C2', '#E0A4C0']),
    # lamplight lying on that water: violet (0-2), plum rose (3-4), orange (5-6), amber (7-8), cream (9-10)
    'ns_halifax_gleam': pk.make_ramp(['#2A3E88', '#6A4496', '#C0587C', '#F48A4E', '#FFC25C', '#FFF0B4']),
})
FINE = ('ns_halifax_sky',)          # the ramp laid in quarter steps; the others in half steps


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


# ---- the picture

# the old town clock, light from the right. W w v u: cream paint from lit to shade; T t: the copper dome; y Y: the gold ball; k K: dark, a: lamplit openings; d D: the dial, r: its rim, h: two pixels of hand
CLOCK = ['........Yy........',
         '........yy........',
         '.......tTTT.......',
         '......ttTTTT......',
         '.....tttTTTTT.....',
         '.....uvvwwwWW.....',
         '.....ukvkkwkW.....',
         '.....ukvkkwkW.....',
         '.....uvrrrrwW.....',
         '.....urDddDrW.....',
         '.....urddhdrW.....',
         '.....urdhddrW.....',
         '.....urDddDrW.....',
         '.....uvrrrrwW.....',
         '..ttttttTTTTTTTT..',
         '..uuvvvvwwwwwWWW..',
         '...uKvKKwwKKwKW...',
         '...uKvKKwwKKwKW...',
         '...uKvKKwwKKwKW...',
         '...uKvKKwwKKwKW...',
         'wwwwwwwwWWWWWWWWWW',
         'uuvvvvvvwwwwwwwwwW',
         'uukvvvkvvwwawwwkwW',
         'uukvvvkvvwwawwwkwW',
         'uuvvvvvvwwwwwwwwwW']
CLOCK_INKS = dict(W=('ns_halifax_cream', 8.6), w=('ns_halifax_cream', 7.0), v=('ns_halifax_cream', 5.4), u=('ns_halifax_cream', 3.6), T=('ns_halifax_teal', 6.4), t=('ns_halifax_teal', 4.0),
                  Y=('ns_ochre', 9.0), y=('ns_ochre', 6.6), k=('ns_halifax_block', 2.4), a=('ns_lamp', 7.0), d=('ns_lamp', 9.8), D=('ns_lamp', 8.2), K=('ns_halifax_block', 4.2), r=('ns_halifax_cream', 2.6), h=('ns_halifax_block', 2.4))
# the ferry, going right, for the art version and a shorter one for the face. W w v u: cream paint; L: lamplit panes; p: a passenger; C c: coral; T t d: turquoise hull from lit to dark
FERRY = [['................wwwwwwwwwW..',
          '.....cc.........vLLLLpLLW...',
          '.....cC.........vLLLpppLW...',
          '.....cC.........vvwwwwwWW...',
          '...wwwwwwwwwwwwwwwwwwwwwwW..',
          '..vLLuLLLLuLLLuLLLLLuLLuLLW.',
          '..vLLuLpLLuLLLuLLLpLuLLupLW.',
          '..vLLupppLuLLLuLLppLuLLupLW.',
          '.vvvvwwwwwwwwwwwwwwwwwwwwwWW',
          'cccCCCCCCCCCCCCCCCCCCCCCCCCC',
          'tttTTTTTTTTTTTTTTTTTTTTTTTTU',
          '.ttttTTTTTTTTTTTTTTTTTTTTTU.',
          '..dddddddttttttttttttttttt..'],
         ['..............wwwwwwwwW.',
          '....cc........vLLLpLLW..',
          '....cC........vLLpppLW..',
          '..wwwwwwwwwwwwwwwwwwwwW.',
          '..vLLuLLLLuLLuLLLLLuLLW.',
          '..vLLuLpLLuLLuLLLpLuLLW.',
          '..vLLupppLuLLuLLppLuLLW.',
          '.vvvwwwwwwwwwwwwwwwwwwWW',
          'cccCCCCCCCCCCCCCCCCCCCCC',
          'tttTTTTTTTTTTTTTTTTTTTTU',
          '.tttTTTTTTTTTTTTTTTTTTU.',
          '..ddddddtttttttttttttt..']]
FERRY_INKS = dict(W=('ns_halifax_cream', 9.0), w=('ns_halifax_cream', 7.6), v=('ns_halifax_cream', 5.0), u=('ns_halifax_cream', 3.6), L=('ns_lamp', 8.0), p=('ns_halifax_block', 1.4), 
                  C=('ns_red', 7.0), c=('ns_red', 5.0), U=('ns_halifax_teal', 7.4), T=('ns_halifax_teal', 6.0), t=('ns_halifax_teal', 4.4), d=('ns_halifax_teal', 2.4))
LAP = 96                              # the ferry's lap: the panel, its own length and a short gap, at 3 px a pose
START = 17                            # its left column at pose 0
GULL = {'glide': ['k........', '.gg...ggk', '...gww...', '.....ww..'],
        'up': ['.k....k..', '.gg..g...', '..ggwg...', '....www..'],
        'bank': ['......ggk', 'kgg.gg...', '...gww...', '.....ww..']}
GULL_INKS = dict(w=('ns_halifax_cream', 9.4), g=('ns_halifax_cream', 7.0), k=('ns_halifax_cream', 3.4))

LAMPS = [8, 18, 27, 34, 43, 52, 61]
# city blocks: (first column, width, rows above the deck, rows its rim is stepped), by rank from the far one to the near one
BLOCKS = {'far': [(-1, 6, 8), (5, 5, 11), (10, 6, 9), (16, 5, 13), (21, 6, 11), (27, 5, 14), (32, 6, 13), (38, 6, 12), (59, 6, 12)],
          'mid': [(-2, 5, 6), (3, 6, 7), (9, 5, 6), (14, 7, 9), (22, 5, 7), (28, 7, 10), (36, 5, 8), (42, 7, 9), (50, 5, 7), (55, 7, 9)]}
WINDOWS = {'far': [(6, 9), (8, 7), (12, 7), (18, 8), (23, 9), (29, 12), (30, 9), (61, 10)],
           'mid': [(1, 4), (5, 5), (7, 3), (11, 4), (16, 7), (19, 5), (33, 6), (38, 6), (44, 7), (47, 5), (52, 5), (57, 7), (60, 5)]}
TREES = [(-3, 10, 2.3), (2, 10, 2.8), (8, 11, 2.2), (14, 10, 2.8), (19, 12, 2.4), (23, 11, 2.6)]        # on the hill: (column from the clock's, rows above the deck, radius)
# wharf buildings on the boardwalk: (first column, width, rows of wall, rows of roof, gable toward us, paint, step, lit panes)
SHEDS = [(-4, 13, 4, 3, False, 'ns_shingle', 4.0, [(9, 1)]), (9, 9, 3, 4, True, 'ns_red', 4.0, [(2, 1)]), (19, 15, 4, 3, False, 'ns_shingle', 3.4, [(5, 1), (12, 1)]), (35, 7, 4, 3, True, 'ns_ochre', 3.0, [(3, 1)]),
         (43, 9, 3, 3, False, 'ns_halifax_teal', 3.0, [(5, 1)]), (53, 11, 3, 5, True, 'ns_red', 3.4, [(3, 1)])]
PLAN = {True: dict(deck=40, clock=40, ferry=56, boat=0, sky=[(0, 1.5), (9, 3.25), (16, 5.25), (22, 7.25), (29, 9.5)], stars=[(6, 4), (24, 2), (33, 8), (61, 6)], bars=[(2, 18, 13, 6.5), (12, 31, 17, 8.0)]),
        False: dict(deck=43, clock=46, ferry=58, boat=1, sky=[(0, 1.0), (12, 2.5), (24, 4.25), (28, 6.0), (31, 7.75), (35, 9.5)], stars=[(4, 5), (10, 15)], bars=[(0, 13, 29, 7.25), (8, 25, 32, 9.0)])}


def lamp_light(p, i):
    """How brightly lamp i of the boardwalk burns at pose p, 0 to 1: they go down one after another behind the ferry, and come up again, left to right, as it comes round."""
    return 1 - ease((p - 8 - i) / 4) * (1 - ease((p - 18 - i) / 4))


# three windows on the hill that light for a while: (column, rows above the deck, pose it comes on, pose it goes out)
EVENING = [(24, 5, 3, 22), (19, 10, 9, 27), (35, 11, 13, 28)]


def stern(p, long):
    """The ferry's left column at pose p; long: its length."""
    return (START + long + 3 * p) % LAP - long


_STILL = {}


def still(art):
    """Everything that never moves: the sky, the city on its hill, the clock, the boardwalk and the plain water."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    deck = P['deck']
    T.put(YY < N, 'ns_halifax_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    for a, b, row, step in P['bars']:
        for x in range(a, b):
            T.dot(x, row, 'ns_halifax_sky', step)
            if a + 3 < x < b - 5:
                T.dot(x, row - 1, 'ns_halifax_sky', step + 1)
    for x, y in P['stars']:
        T.dot(x, y, 'ns_halifax_sky', 7.5)
    cx = P['clock']
    crest = curve([(-2, deck - 5), (cx - 18, deck - 10), (cx - 6, deck - 13), (cx, deck - 14), (cx + 18, deck - 14), (cx + 24, deck - 12)], XX)
    T.put((YY >= np.round(crest)) & (YY <= deck), 'ns_night_ground', whole(4.4 - 0.5 * (YY - np.round(crest)), 2))
    for x, up, r in TREES:                                    # round trees on the hill below the clock
        d = (XX - cx - x) ** 2 + ((YY - deck + up) * 1.15) ** 2
        T.put((d < r * r) & (YY <= deck), 'ns_night_ground', whole(2.0 + 1.6 * ((XX - cx - x) * 0.6 - (YY - deck + up) > 0.8), 2))
    for rank, base in (('far', 5.0), ('mid', 3.0)):
        for i, (x, wide, up) in enumerate(BLOCKS[rank]):
            on = (XX >= x) & (XX < x + wide) & (YY >= deck - up) & (YY <= deck)
            if rank == 'far' and x < cx + 18 and x + wide > cx - 1:
                continue
            tone = base + 0.5 * (i % 2)
            T.put(on, 'ns_halifax_block', tone)
            T.put(on & (XX < x + 2), 'ns_halifax_block', tone - 1.5)
            T.put(on & (YY == deck - up), 'ns_halifax_block', tone + 2.5)
        for x, up in WINDOWS[rank]:
            if T.name[deck - up, min(63, x)] == T.index('ns_halifax_block'):
                T.dot(x, deck - up, 'ns_lamp', 6.6 if rank == 'far' else 7.4)
    T.sprite(CLOCK, cx, deck - 15, CLOCK_INKS)
    for x, wide, tall, pitch, gable, paint, step, panes in SHEDS:
        for k in range(tall + pitch):
            cut = 0 if k < tall else k - tall + 1 if gable else (k - tall + 1) // 2
            for q in range(cut, wide - cut):
                edge = q in (cut, wide - cut - 1) and gable
                if k < tall or gable and not edge:
                    T.dot(x + q, deck - 1 - k, paint, step - 0.8 * (q < 2) + 0.6 * (q >= wide - 2) + (0.5 if k % 2 and paint == 'ns_shingle' else 0))
                else:
                    T.dot(x + q, deck - 1 - k, 'ns_roof', (6.6 if q > wide / 2 else 4.4) if gable else 5.2 if k == tall + pitch - 1 else 3.6)
        for q, up in panes:
            for j in (0, 1):
                T.dot(x + q, deck - 1 - up - j, 'ns_lamp', 7.4)
    for x in range(N):
        T.dot(x, deck, 'ns_wharf', 5.0 - (x % 5 == 2))
        T.dot(x, deck + 1, 'ns_wharf', 1.6)
        T.dot(x, deck + 2, 'ns_wharf' if x % 6 in (1, 2) else 'ns_halifax_water', 1.4 if x % 6 in (1, 2) else 0.8)
    s = np.interp(YY, [deck + 3, deck + 7, deck + 13, 63], [2.4, 4.6, 3.6, 2.2])
    T.put(YY >= deck + 3, 'ns_halifax_water', whole(s + 1.1 * (vn(XX / 5.0, YY, 1.0, 6) - 0.5), 1))
    _STILL[art] = T
    return T


def gleams(T, p, art):
    """The lamps in the water: long broken level pieces under each, which the ferry's passing pushes aside, shortens and dims; they come back to their places behind it."""
    P = PLAN[art]
    deck, base, at = P['deck'], P['ferry'], stern(p, len(FERRY[P['boat']][0]))
    for i, x in enumerate(LAMPS):
        lit = lamp_light(p, i)
        since = ((at - x) % LAP) / 3.0                           # poses since the stern went by
        rough = math.exp(-since / 3.5) if since < 24 else 0.0
        for y in range(deck + 3 + i % 2, N, 2):
            r, k = _hash(float(i), float(y), 3), _hash(float(y), float(i), 8)
            if r < 0.12:
                continue
            u = (y - deck) / 22.0
            push = rough if abs(y - base) < 7 else 0.3 * rough
            long = max(1, 3 + int(round(2.6 * u + 3.0 * (k - 0.5))) - int(round(2.4 * push)))
            x0 = x - long // 2 + int(round(2.8 * (r - 0.5))) + int(round(2.4 * push * (1 if y % 4 < 2 else -1)))
            for q in range(x0, x0 + long):
                T.dot(q, y, 'ns_halifax_gleam', (8.0 - 2.6 * u - (1.4 if q in (x0, x0 + long - 1) and long > 2 else 0) - 2.5 * push) * (0.35 + 0.65 * lit))


def gull(T, p, art):
    """One gull a loop, gliding from right to left: past the clock behind its tower in the art version, and below it, over the dark hill and in behind the houses, on the face."""
    t = p if p < 14 else p - BEATS
    x = (24 if art else 47) - 4 * t
    if not -9 < x < N + 12:
        return
    y = int(round(8 + 2.2 * math.sin(t * 0.32))) if art else 33
    G = Tones()
    G.sprite(GULL[('glide', 'glide', 'bank', 'glide', 'up', 'glide')[t % 6]], x, y, GULL_INKS, flip=True)
    S = still(art)                                            # it goes behind the tower, or on the face behind the houses
    front = ('ns_halifax_cream', 'ns_halifax_teal', 'ns_ochre', 'ns_lamp') if art else ('ns_halifax_block', 'ns_roof', 'ns_lamp', 'ns_halifax_sky')
    hid = np.isin(S.name, [S.names.index(n) for n in front])
    if art:                                                  # a gull touching the tower would be a flag on it
        hid = hid & (YY < 24)
        if ((G.step >= 0) & (hid | np.roll(hid, 1, 1) | np.roll(hid, -1, 1))).any():
            return
    G.step[hid] = -1
    if (G.step >= 0).sum() < 10:
        return
    over(T, G)


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    gull(T, p, art)
    deck, base, boat = P['deck'], P['ferry'], FERRY[P['boat']]
    long_ = len(boat[0])
    at = stern(p, long_)
    for i, x in enumerate(LAMPS):
        lit = lamp_light(p, i)
        for j in (1, 2, 3, 4):
            T.dot(x, deck - j, 'ns_roof', 1.4)
        T.dot(x, deck - 5, 'ns_lamp', 2.5 + 4.5 * lit)
        T.dot(x, deck - 6, 'ns_lamp', 3.5 + 6.5 * lit)
        for q in (-2, -1, 0, 1, 2):
            T.dot(x + q, deck, 'ns_lamplit', 4.2 + (3.6 - abs(q)) * lit)
    for x, up, on, off in EVENING:
        lit = ease((p - on) / 4) * (1 - ease((p - off) / 4)) if p >= on else 0
        for j in (0, 1):
            if lit > 0.02 and T.name[deck - up - j, x] == T.names.index('ns_halifax_block'):
                T.dot(x, deck - up - j, 'ns_lamp', 0.8 + 6.6 * lit)
    gleams(T, p, art)
    for x in range(N):                                        # the wake, laid where the stern has been
        since = ((at - x) % LAP) / 3.0
        if since < 6 and at - x < 40:
            for y, thin in ((base, 0.25), (base + 1, 0.5), (base - 2, 0.6)):
                if _hash(float(x // 3), float(y), 5) > thin:
                    T.dot(x, y, 'ns_halifax_water', 8.6 - 0.7 * since)
    T.sprite(boat, at, base, FERRY_INKS)
    for q in range(1, long_ - 1):                              # the dark line where it sits, and its own shade on the water
        for j in range(1, 5):
            if (1, 3, 1, 4)[j - 1] <= q < long_ - (1, 2, 4, 1)[j - 1]:
                T.dot(at + q, base + j, 'ns_halifax_water', 0.4 if j == 1 else 1.8)
    for y, pieces in ((2, ((6, 17, 4.8),)), (3, ((2, 10, 6.4), (15, 22, 6.6))), (4, ((12, 24, 4.4),)), (5, ((5, 13, 5.6),))):
        for a, b, step in pieces:
            for q in range(a, min(b, long_ - 2)):
                T.dot(at + q, base + y, 'ns_halifax_teal' if y % 2 == 0 else 'ns_halifax_gleam', step - (1.4 if y % 2 == 0 else 0))
    T.dot(at + long_ - 1, base + 1, 'ns_halifax_water', 9.6)
    T.dot(at + long_, base + 1, 'ns_halifax_water', 8.6)
    T.dot(at + long_, base, 'ns_halifax_water', 9.0)
    return T


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for p in range(BEATS):
            im = np.zeros((N, N, 3))
            frame_at(p, art).lay(im)
            poses[p] = np.clip(im, 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ferry')


if __name__ == '__main__':
    ground = {'dusk over the harbour': [(y, pk.shade('ns_halifax_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=ground)
    pk.finish(problems, code)
