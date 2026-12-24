"""singing-sands: children jump off the footbridge at Basin Head beside a wide white beach, for the Prince Edward Island series on a 64x64 LED panel.

The picture. A plain low timber footbridge, seen from its side and whole, its deck level on one row and five even posts standing in the water, crosses a narrow turquoise channel that runs out between two sandbanks to a blue
sea. A child hangs in the air over it, another swims for the bank and a third walks back along the planks. Behind lies a wide beach of cream sand with a striped umbrella, a few small bathers and two thin lines of surf; a
grassy dune rises at the right. Three kites stand in the wind, a delta, a box and a lozenge with a long tail, each on a thin string to a small person. The near sand is in the rose and mauve shade of a dune.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Each of the three children makes one whole round (ROUND): leap, splash, up again, a swim to the bank, up the sand, back along the bridge behind the
others and off again. They are a third of a round apart (AHEAD), so one jumps after another and every child ends exactly where it began. Meanwhile someone scuffs a few steps along the near sand and back, and a little fan of
it flies up at each step: this is the sand that squeaks.

The face. The horizon lies eight rows lower and the bridge nine. The box kite is left out and the others stand in the side columns. Nothing at x 10-54 above row 28 changes.

Helpers to reuse: KIDS with LOOKS (three children of 12 px in fourteen poses), ROUND with AHEAD, SPLASH (six hand-drawn ages), bridge, channel, KITES with string, SHUFFLER, dune."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'singing-sands'
FRAMES, SPEED = 48, 200
META = {"title": "Singing Sands", "category": "nature",
        "description": "At Basin Head, Prince Edward Island, children jump one after another from a low wooden bridge into a clear channel, kites fly over the wide white beach and the sand squeaks underfoot. #pei #beach #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')

# The series' ramps, as the opener (red_cliffs_cavendish.py) sets them, and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # pale beach and dune sand: violet shade (0-2), mauve (3-4), rose (5-6), rose cream (7-8), sunlit (9-10)
    'pe_sand': pk.make_ramp(['#74508E', '#B27C96', '#E0A8A2', '#F6CCB6', '#FFE5CE', '#FFF8EA']),
    # marram grass: blue shade (0-1), sage green (2-4), silver green (5-6), straw (7-8), pale (9-10)
    'pe_marram': pk.make_ramp(['#184A60', '#34706C', '#669E74', '#A6C880', '#DEE4A4', '#FAF8D0']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the clear channel over pale sand: deep blue-green (0-1), teal (2-3), turquoise (4-6), aqua (7-8), shine (9-10)
    'pe_basin_channel': pk.make_ramp(['#0C4A78', '#12709A', '#1C9CB4', '#46C4C8', '#94E2D8', '#F0FCF0']),
    # the midsummer sky over the beach, deeper than pe_day: strong blue (0-2), summer blue (3-5), pale blue (6-8), pearl (9-10)
    'pe_basin_sky': pk.make_ramp(['#2462BC', '#3478CE', '#4C94DE', '#7CB6EC', '#B4D8F4', '#E6EEF2']),
    # bright pink swimwear: plum (0-2), magenta (3-6), pink (7-8), pale (9-10)
    'pe_basin_pink': pk.make_ramp(['#5A1056', '#A01470', '#E0207E', '#FF5C98', '#FF9CBC', '#FFE0E8']),
})
FINE = ('pe_day',)                    # ramps laid in quarter steps; the others in half steps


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


SUN = (0.86, -0.50)                   # toward the sun on the panel (right, down): late in the day on the right, off the panel and a little behind us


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the two versions

PLAN = {
    True: dict(H=17, deck=36, ramp='pe_basin_sky', sky=[(0, 0.5), (6, 2.0), (12, 4.5), (16, 7.0)], leap=7),
    False: dict(H=25, deck=45, ramp='pe_day', sky=[(0, 0.8), (14, 0.9), (20, 1.5), (25, 3.0)], leap=6),
}
DROP = 10                              # rows from the deck down to the water at the bridge's posts
POSTS = (19, 27, 35, 43, 51)           # first columns of the posts that stand in the water, 8 px apart
# the channel's two edges, (row from the deck's, column), from its mouth at the sea down past the bridge to our feet
LEFT = [(-12, 27), (-9, 26), (-6, 23), (-2, 19), (4, 16), (10, 16.5), (15, 18), (20, 16), (28, 10)]
RIGHT = [(-12, 38), (-9, 39), (-6, 42), (-2, 47), (4, 52), (10, 53), (15, 51), (20, 53), (28, 58)]


def sea(T, P, p):
    """The open sea, and two thin lines of surf that run in, each taking the next one's place in a loop."""
    H, shore = P['H'], P['deck'] - 12
    q = YY - H
    wander = vn(XX / 8.0, YY / 1.2, 1.0, 4)
    T.put((q >= 0) & (YY <= shore + 1), 'pe_sea', whole(np.interp(q - (P['deck'] - 12 - H - 7), [0, 2, 5, 8], [0.8, 1.4, 2.8, 5.0]) + 0.8 * (wander > 0.66) - 0.6 * (wander < 0.25), 2))
    for i in range(2):
        t = (p / BEATS + i / 2) % 1.0
        y = shore - 4.4 * (1 - t) ** 1.3
        if 0.12 < t < 0.93:
            for x in range(N):
                r = int(math.floor(y + 0.5))
                if float(vn(x, 0, 5.0, 11 + i)) < 0.42 + 0.3 * t:
                    T.dot(x, r, 'pe_white', 5.6 + 2.6 * t)


def strand(T, P):
    """The wide pale beach on both sides of the channel."""
    D = P['deck']
    shore = D - 12 + np.where(XX < 33, 0.03 * (27 - XX), 0)
    n, m = vn(XX, YY * 2.4, 11.0, 8), vn(XX, YY * 2.0, 5.0, 3)
    s = np.interp(YY - D, [-12, -10, -4, 4, 14, 27], [6.2, 7.6, 7.8, 7.6, 7.0, 6.4]) + 0.6 * (n > 0.66) - 0.9 * (n < 0.30) - 0.5 * (m < 0.22)
    T.put(YY >= shore, 'pe_sand', whole(s - (0 if P['H'] < 20 else 0.5), 2))
    # the long shade of a dune behind us lies over the near sand at the left, and the right bank is in its own
    lip = D + curve([(-4, 9.5), (4, 7.6), (9, 8.4), (14, 11), (19, 15.5), (24, 22)], XX) + 1.6 * (vn(XX, 0 * XX, 3.0, 12) - 0.5)
    d = YY - lip
    T.put((d >= 0) & (XX < 24), 'pe_sand', whole(np.select([d < 1, d < 2], [5.6, 4.6], 3.4 + 0.8 * (n > 0.6) - 0.6 * (m < 0.25)), 2))
    T.put((YY > D + 9 + 0.5 * (64 - XX) + 2 * (m - 0.5)) & (XX > 44), 'pe_sand', whole(3.6 + 0.8 * (n > 0.55) - 0.6 * (m < 0.3), 2))


# the dune at the right and the low one at the left: (column, rows above the deck's row)
DUNE = [(38, 12.4), (43, 13.6), (47, 16), (51, 19), (55, 21.6), (59, 22.6), (66, 21)]
DUNE_FOOT = [(38, 12), (44, 10.6), (50, 8), (56, 4.6), (64, 1)]


def dune(T, P):
    D = P['deck']
    top, foot = D - np.round(curve(DUNE, XX)), D - curve(DUNE_FOOT, XX)
    on = (XX >= 38) & (YY >= top) & (YY <= foot)
    d = (YY - top) + 2.4 * (vn(XX, YY, 4.0, 5) - 0.5)
    T.put(on, 'pe_sand', whole(np.select([d < 5, d < 8], [2.4, 3.0], 4.0) + 0.9 * (vn(XX, YY * 1.6, 5.0, 9) > 0.62), 2))
    grass = on & (d < 4.4 + 3.4 * (vn(XX, 0 * XX, 3.0, 2) > 0.5) + 1.2 * vn(XX, 0 * XX, 1.4, 6))
    T.put(grass, 'pe_marram', whole(np.select([d < 1.2, d < 3.4], [5.6, 4.0], 2.6) + 0.9 * (_hash(XX, YY // 2, 3) > 0.66), 1))
    for x, lean in ((46, 1), (49, -1), (53, 1), (56, 0), (60, 1), (62, -1)):
        y = int(top[0, x]) - 1
        T.dot(x, y, 'pe_marram', 4.6)
        if lean:
            T.dot(x + lean, y - 1, 'pe_marram', 5.6)


def edges(P):
    r = YY - P['deck']
    jog = 0.9 * (vn(XX, YY, 3.0, 21) - 0.5)
    a, b = [np.array(q, float) for q in zip(*LEFT)], [np.array(q, float) for q in zip(*RIGHT)]
    return np.interp(r, *a) + jog, np.interp(r, *b) + jog


def channel(T, P, p):
    """Clear water over pale sand, running under the bridge to the sea; its banks, lit on the left and in shade on the right."""
    D = P['deck']
    a, b = edges(P)
    r = YY - D
    on = (r >= -12) & (XX >= a) & (XX <= b)
    side = np.minimum(XX - a, b - XX) * np.interp(r, [-12, 0, 28], [1.6, 1.0, 0.8])
    w = vn(XX / 9.0, r * 0.9, 1.0, 33)
    drift = np.sin(2 * math.pi * (p / BEATS + 1.5 * vn(XX, r, 9.0, 5)))
    s = np.interp(side, [0, 1.4, 4, 10], [7.6, 6.0, 4.6, 3.4]) + np.interp(r, [-12, 0, 12, 28], [0.2, 0.4, 0.0, -0.6]) + np.where(w > 0.64 - 0.05 * drift, 1.1, np.where(w < 0.27, -0.8, 0))
    T.put(on, 'pe_basin_channel', whole(s, 2))
    bank = (r > 1) & (XX > b) & (XX < b + np.interp(r, [1, 8, 16, 28], [3, 5, 5, 4]))                    # the shaded bank, turned away from the sun
    T.put(bank, 'pe_sand', whole(np.interp(XX - b, [0, 2, 5], [2.4, 3.4, 5.0]), 1))
    wet = (r > -8) & (XX < a) & (XX > a - np.interp(r, [-8, 0, 28], [1, 1.6, 3]))
    T.put(wet, 'pe_sand', 5.0)
    return on


def shade_under(T, P, on):
    """The bridge's shadow on the water under it."""
    r = YY - P['deck']
    low = np.round(7 + 1.6 * (vn(XX, 0 * XX, 4.0, 14) - 0.5) * 2)
    a, b = edges(P)
    q = on & (r >= 3) & (r <= low) & (XX > a + 1.4) & (XX < b - 0.6)
    T.step[q] = np.where(r <= 4, 0.6, 1.6)[q]


def bridge(T, P):
    """The plain low footbridge seen from its side: a level deck on one row, a rail on its far side, whose posts end at the rail, and five even pairs of posts that stand in the water."""
    D = P['deck']
    for x in (11,) + POSTS + (59,):
        for y in range(D - 5, D):
            T.dot(x, y, 'pe_wood', 3.6)
    for x in range(11, 60):
        T.dot(x, D - 6, 'pe_wood', 5.4)
    for x in POSTS:
        for y in range(D + 3, D + DROP + 1):
            T.dot(x, y, 'pe_wood', 2.4)
            T.dot(x + 1, y, 'pe_wood', 5.6)
        T.dot(x - 1, D + DROP, 'pe_basin_channel', 7.0)
        for j, q in ((1, 0), (1, 1), (2, 1), (3, 0)):                                # its broken image
            T.dot(x + q, D + DROP + j, 'pe_basin_channel', 2.0)
    for x in range(9, 62):
        seam = x % 4 == 3
        T.dot(x, D, 'pe_wood', 9.0 - 0.9 * seam)
        T.dot(x, D + 1, 'pe_wood', 6.4 - 1.5 * seam)
        T.dot(x, D + 2, 'pe_wood', 1.2)
    for x, up in ((9, 1), (10, 1), (11, 2), (12, 2), (13, 2), (57, 2), (58, 2), (59, 1), (60, 1), (61, 0), (62, 0)):      # the sand drifted over its two ends
        for y in range(D + up, D + 3):
            T.dot(x, y, 'pe_sand', 7.6 if x < 30 else 5.0)


# ---- kites

KITES = {
    'delta': ['.....pv.....', '....ppvv....', '...pppvvv...', '..pppPVvvv..', '.ppp.PVvvvv.', 'pp....V..vvv'],
    'wing': ['....pv...', '...ppvv..', '..pppvvv.', '.pp.PV.vv', 'p....V...'],
    'lozenge': ['...y...', '..yyo..', '.yyyoo.', 'yyyyooo', '.yyyoo.', '.yyyoo.', '..yyo..', '..yo...', '...o...'],
    'box': ['..rrrR.', '.rrrRR.', '.rrrR..', '..w..w.', '.w..w..', '.tttT..', 'tttTT..', 'tttT...'],
}
KITE_INK = dict(p=('pe_blossom', 1.6), P=('pe_blossom', 0.4), v=('pe_berry', 6.0), V=('pe_berry', 3.8), y=('pe_butter', 6.6), o=('pe_berry', 4.8), r=('pe_bay', 7.4), R=('pe_bay', 5.8), t=('pe_butter', 6.6), T=('pe_butter', 3.8), w=('pe_wood', 8.0))


def string(T, x0, y0, x1, y1, sag=2.0):
    """A kite's thin string: a soft line one step from the sky behind it."""
    n = 2 * int(max(abs(x1 - x0), abs(y1 - y0)))
    seen = []
    for i in range(1, n):
        t = i / n
        x, y = int(math.floor(x0 + (x1 - x0) * t + 0.5)), int(math.floor(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) + 0.5))
        if 0 <= x < N and 0 <= y < N and y not in seen:
            seen.append(y)
            under = T.names[T.name[y, x]]
            T.dot(x, y, under, T.step[y, x] + (2.0 if under in ('pe_day', 'pe_basin_sky', 'pe_sea') else -1.6))


def kites(T, art, p):
    D = PLAN[art]['deck']
    a = 2 * math.pi * p / BEATS
    s1, s2 = math.sin(a), math.sin(2 * a + 1)
    if art:
        spots = (('delta', 3, 2, (3, D - 11)), ('lozenge', 52, 1, (45, D - 11)), ('box', 23, 1, (24, D - 12)))
    else:
        spots = (('wing', 1, 4, (3, D - 11)), ('lozenge', 56, 2, (61, D - 19)))
    for k, (kind, x, y, hand) in enumerate(spots):
        x += int(round((s1, -s1, s2)[k] * (1.2 if art else 0)))
        y += int(round((s2, s1, s1)[k] * 0.7))
        rows = KITES[kind]
        w, h = len(rows[0]), len(rows)
        string(T, x + w // 2, y + h - 1, hand[0], hand[1])
        if kind == 'lozenge':                                                        # the long tail, rippling
            for j in range(13):
                q = math.sin(0.8 * j - 2 * a) * min(1.5, 0.4 * j) + (0.3 * j if art else 0)
                for c in range(1 + (j % 4 == 2)):
                    T.dot(min(63, x + 3 + q + c), y + h + j, 'pe_berry' if j % 4 == 2 else 'pe_butter', 5.4 if j % 4 == 2 else 6.8)
        T.sprite(rows, x, y + h - 1, KITE_INK)


# ---- the beach beyond

UMBRELLA = ['...a....', '.aattaa.', 'aattaatt', 'a.t.w.t.', '....w...', '....w...']
UMBRELLA_INK = dict(o=('pe_berry', 5.0), a=('pe_butter', 6.2), t=('pe_bay', 5.6), w=('pe_wood', 3.0))
FAR = {
    'stand': ['h.', 's.', 'c.', 'c.', 's.'],
    'hold': ['h.s', 'ss.', 'c..', 'c..', 's..'],
    'wade': ['.h', 'ss', '.c'],
    'lie': ['..hss', 'tcctt'],
}


def far_people(T, art, p):
    D = PLAN[art]['deck']
    look = [dict(h=('pe_fox', 1.0), s=('pe_skin', 5.0), c=('pe_berry', 5.0), t=('pe_bay', 6.0)), dict(h=('pe_mussel', 0.8), s=('pe_skin', 3.6), c=('pe_blue', 3.0), t=('pe_butter', 6.0)),
            dict(h=('pe_fox', 2.0), s=('pe_skin', 6.0), c=('pe_blossom', 2.0), t=('pe_berry', 5.0))]
    T.sprite(UMBRELLA, 10, D - 7, UMBRELLA_INK)
    T.sprite(FAR['lie'], 2, D - 4, look[0])
    for x, y, pose, k in ((1, -8, 'hold', 1), (22, -9, 'hold', 2), (5, -13, 'wade', 0), (14, -14, 'wade', 1), (43, -8, 'hold', 0)) if art else ((1, -8, 'hold', 1), (22, -9, 'stand', 2), (5, -13, 'wade', 0)):
        T.sprite(FAR[pose], x, D + y, look[k])


# ---- the children, facing left. h hair, g and f fringe (or forehead, under short hair), H ponytail, e eyes, s skin, z skin in shade, t and T shirt (or bare chest), c and d shorts, k and l the knee (shorts on the one in long ones)

KIDS = {
    # the leaps: a running leap, a straight jump with the feet trailing, a side-on cannonball
    'runner': ['..ss.hhhh...', '..s..gffhHH.', '..s..eses.HH', '...s.ssss...', '...tttttt...', '....tttttts.', '....tttT..s.', '..ccccdd.ss.', '.kcc..dddl..', '.s......lzz.', 'ss........zz'],
    'pencil': ['....hhhh..', '.ss.gffh..', '.s..eses..', '.s..ssss..', '..s..zz...', '..ttttttT.', '...ttttTs.', '....cccd.s', '....cccds.', '....kklss.', '.....ssz..', '......szz.'],
    'ball': ['...hhhh..', '..hhhhhh.', '..eshhhh.', '..ssshtt.', '.cc.ztttT', 'zccssstTT', 'zsssccTTT', '.zzcccdT.', '.zz.ddd..'],
    # and the falls that follow from them
    'runner_fall': ['..sshhhhH..', '..s.gffhHH.', '..s.eses.H.', '...sssss...', '...tttttts.', '....tttT..s', '....tttT..s', '....cccdss.', '....cccd...', '....kkl....', '.....sz....', '.....sz....'],
    'pencil_fall': ['....hhhh..', '.ss.gffh..', '.s..eses..', '.s..ssss..', '..s..zz...', '..ttttttT.', '...ttttTs.', '....cccd.s', '....cccds.', '....kklss.', '....sszz..', '....ss....'],
    'ball_fall': ['..hhhh...', '.hhhhhh..', '.eshhhhh.', '.ssshttt.', 'cc.ztttTT', 'ccssstTTT', 'zsssccTTT', 'zz.cccdT.', '.zz.dd...'],
    'stand': ['...hhhh...', '...gffhH..', '...esesH..', '...ssss...', '....zz....', '...ttttT..', '..stttTz..', '..sttTT.z.', '.s.cccd.z.', '.sscccdzz.', '...k..l...', '...s..z...'],
    'walk1': ['...hhhh...', '...gffhH..', '...esesH..', '...ssss...', '....zz....', '...ttttT..', '..stttTz..', 's.sttTT.z.', 'ss.cccd.z.', '...ccdd.zz', '...k..l...', '..s....z..'],
    'walk2': ['...hhhh...', '...gffhH..', '...esesH..', '...ssss...', '....zz....', '...ttttT..', '..stttTz..', '..sttTT.z.', '.s.cccd.z.', '.sscccdzz.', '....kl....', '....sz....'],
    'crouch': ['...hhhh.....', '...gffhH....', '...esesH....', '...ssss.....', '....zttt....', '...stttTzz..', '...sttTT..zz', '..sccccd...z', '.ss.cccd....', '....kk.l....', '...ss.zz....'],
    'climb': ['...hhhh...', '...gffhH..', '...esesH..', '...ssss...', '....zz....', 's..ttttT..', 's.stttTz..', '.ssttTT.z.', '...cccd.z.', '..ccc.ddzz', '..k...l...', '.ss...zz..'],
    'pop': ['...hhhh...', '...gffhH..', 'ss.esesHss', '.s.ssss.s.', '.sstttTss.'],
    'swim1': ['..hhhhH..', '..seshh..', 'ssssttttT'],
    'swim2': ['s.hhhhH..', 'ssseshh..', '..sstttt.'],
}
LOOKS = [dict(h=('pe_fox', 1.8), f=('pe_fox', 2.4), g=('pe_fox', 1.8), H=('pe_fox', 1.6), e=('pe_fox', 2.0), s=('pe_skin', 7.6), z=('pe_skin', 6.2), t=('pe_basin_pink', 6.2), T=('pe_basin_pink', 5.0),
              c=('pe_blue', 1.2), d=('pe_blue', 0.4), k=('pe_skin', 7.6), l=('pe_skin', 6.2)),
         dict(h=('pe_fox', 1.0), f=('pe_skin', 5.8), g=('pe_skin', 5.8), e=('pe_skin', 2.4), s=('pe_skin', 5.8), z=('pe_skin', 4.8), t=('pe_skin', 6.4), T=('pe_skin', 5.2),
              c=('pe_butter', 6.8), d=('pe_butter', 5.4), k=('pe_butter', 6.8), l=('pe_butter', 5.4)),
         dict(h=('pe_butter', 5.4), f=('pe_butter', 5.4), g=('pe_butter', 5.4), H=('pe_butter', 4.4), e=('pe_fox', 2.6), s=('pe_skin', 8.2), z=('pe_skin', 6.8), t=('pe_blossom', 2.6), T=('pe_blossom', 1.6),
              c=('pe_bay', 4.8), d=('pe_bay', 4.2), k=('pe_skin', 8.2), l=('pe_skin', 6.8))]
LEAPS = ('runner', 'pencil', 'ball')   # each child's own leap, and the fall that follows from it

LAND = 31                              # the column where they go in
# one child's whole round in 32 poses: (pose, column of its middle, rows its feet stand above the deck, faces right)
ROUND = [('TOP', 32, 9, 0), ('TOP', 32, 9, 0), ('fall', 31, -1, 0), ('fall', 31, -8, 0), ('fall', 31, -14, 0), None, None, None,
         ('pop', 31, 0, 0), ('pop', 32, 0, 1), ('swim1', 35, 0, 1), ('swim2', 38, 0, 1), ('swim1', 41, 0, 1), ('swim2', 44, 0, 1), ('swim1', 47, 0, 1),
         ('climb', 52, -12, 1), ('climb', 54, -9, 1), ('walk2', 56, -6, 1), ('climb', 58, -3, 1), ('stand', 58, 0, 0),
         ('walk1', 55, 0, 0), ('walk2', 52, 0, 0), ('walk1', 49, 0, 0), ('walk2', 46, 0, 0), ('walk1', 43, 0, 0), ('walk2', 41, 0, 0), ('stand', 40, 0, 0), ('stand', 40, 0, 0), ('walk1', 38, 0, 0), ('crouch', 36, 0, 0), ('crouch', 36, 0, 0), ('TOP', 34, 3, 0)]
AHEAD = (0, 11, 21)                    # how far round each child is in frame 0: one in the air, one swimming, one on the way back along the bridge

COLLAR = ['w........f.', '.f.w...w...', 'ewwffwffwwe', '..fwwfwf...']
# the splash of a child going in, six poses: first low and wide, then unlike tongues that lean outward, then falling drops and flat foam
SPLASH = [
    ['..w.......w..', '.ww..w...ww..', '..wf.ww.wf..w', 'wfwwfwwfwwff.', '.effwfffwfe..'],
    ['..w..........', '..ww.....w...', '...wf...ww...', 'w..wwf..wf..w', '.w..wf.wwf.ww', '.wwfwwfwf.wf.', '..effwffwffe.'],
    ['.w...........', '.ww.......w..', '..wf.....ww..', '...wf.w..wf..', 'w..wwfw.wwf.w', '.ww.wff.wf.wf', '..wffweffwff.', '.eeffwffeffee'],
    ['w............', '..w........w.', '...f.....w...', '......f..ff..', 'w..wf....f..w', '..wffw.fwf.f.', 'eeffeffweffee'],
    ['..f..........', '.........f...', '.f..f.......f', '..ff.e.fe.f..', 'e.eeffeefe.ee'],
    ['.............', '.e...f...e...', 'ee.eefe.ee.e.'],
]
FOAM = dict(w=('pe_white', 8.6), f=('pe_white', 6.6), e=('pe_basin_channel', 8.6))


def splash(T, x, y, age):
    """The ragged splash where a child went in, over six poses."""
    if 0 <= age < len(SPLASH):
        T.sprite(SPLASH[age], x - 6, y + 1, FOAM)


def rings(T, x, y, age):
    """Rings round the place, open at the sides, that widen and fade."""
    for lag in (0, 3):
        t = age - lag
        if not 0 <= t <= 7:
            continue
        a, b = 5.0 + 1.3 * t, 1.5 + 0.45 * t
        for q in range(-int(a), int(a) + 1):
            if abs(q) > 0.84 * a or _hash(float(q + 30), float(lag), 5) < 0.12 * t:
                continue
            for side in (-1, 1):
                r, c = int(math.floor(y + side * b * math.sqrt(1 - (q / a) ** 2) + 0.5)), x + q
                if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'pe_basin_channel':
                    T.dot(c, r, 'pe_basin_channel', min(9.4, whole(T.step[r, c] + 3.4 * (1 - t / 9.0), 2)))


def kid(T, x, foot, pose, look, flip=False, below=None):
    """A child, the sprite's middle column at x, feet on row foot; below: the first row hidden by the water."""
    rows = KIDS[{'TOP': LEAPS[look], 'fall': LEAPS[look] + '_fall'}.get(pose, pose)]
    if below is not None:
        cut = max(0, foot - below + 1)
        rows, foot = rows[:len(rows) - cut], foot - cut
    if rows:
        T.sprite(rows, x - len(rows[0]) // 2, foot, LOOKS[look], flip=flip)


def children(T, art, p):
    P = PLAN[art]
    D, pool = P['deck'], P['deck'] + DROP + 4
    at = [(p + a) % BEATS for a in AHEAD]
    for a in at:
        rings(T, LAND, pool, a - 5)
    for look, a in sorted(enumerate(at), key=lambda i: i[1] < 15):                   # those in the air and in the water go in front
        splash(T, LAND, pool, a - 5)
        now = ROUND[a]
        if not now:
            continue
        pose, x, up, flip = now
        if pose in ('pop', 'swim1', 'swim2'):
            foot = pool + (a % 2)
            kid(T, x, foot, pose, look, flip)
            for q in range(-4, 5):                                                    # broken light water under it
                if (q * 3 + a) % 5 > 1:
                    T.dot(x + q, foot + 1, 'pe_basin_channel', 8.4)
        else:
            up = P['leap'] + (look == 2) - (look == 1) if up == 9 else up
            kid(T, x, D - 1 - up, pose, look, flip, below=pool if a < 8 else None)
        if a == 4:
            T.sprite(COLLAR, LAND - 5, pool + 1, FOAM)


# ---- the one who makes the sand sing

SHUFFLER = {
    0: ['...hhh...', '...hss...', '...hss...', '...kkk...', '..skkks..', '.s.kkks..', '.s.bbb.s.', '.ssbbbss.', '...s.s...', '...s.ss..'],
    1: ['...hhh...', '...hss...', '...hss...', '...kkk...', '..skkks..', '..skkks.s', '..sbbb.ss', '..ssbb...', '...ss....', '...sss...'],
}
SHUFFLER_INK = dict(h=('pe_fox', 1.0), s=('pe_skin', 5.6), k=('pe_bay', 5.6), b=('pe_mussel', 3.4))


def shuffler(T, art, p):
    """Someone scuffs along the dry sand and back, a little fan of sand flying up at each step."""
    D = PLAN[art]['deck']
    t = p % BEATS
    out = t < 16
    k = t if out else 31 - t
    x = 1 + k * 2 // 5
    foot = D + 15
    for q in range(2, 12, 3):
        T.dot(q, foot + 1, 'pe_sand', 4.0)
        T.dot(q + 1, foot + 1, 'pe_sand', 4.4)
    T.sprite(SHUFFLER[(t // 2) % 2], x - 1, foot, SHUFFLER_INK, flip=not out)
    s = 1 if out else -1
    fx = x + 3 + 3 * s
    fan = ((1, 0), (2, 1), (3, 1)) if t % 2 == 0 else ((1, 1), (2, 2), (3, 3), (4, 2), (3, 0))
    for a, b in fan:
        T.dot(fx + s * a, foot - b, 'pe_sand', 10)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp=P['ramp'])
    sea(T, P, p)
    strand(T, P)
    dune(T, P)
    on = channel(T, P, p)
    kites(T, art, p)
    far_people(T, art, p)
    shade_under(T, P, on)
    bridge(T, P)
    shuffler(T, art, p)
    children(T, art, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'beach')


if __name__ == '__main__':
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
