"""lobster-shack-dusk: supper at a lobster shack on a wharf at blue dusk, for the Maine series on a 64x64 LED panel.

The picture. A weathered, silver-shingled shack stands on a plank wharf, lit from inside: its wide serving window pours butter-yellow light over the counter and the shingles, with someone cooking behind it. Painted buoys hang
on the wall and two steel pots steam outside. One string of warm bulbs runs from post to post, a gull standing on the farther one. At two picnic tables five people eat and talk: corn, and a red lobster on an enamel platter.
Behind lie a quiet harbour with a moored boat, low spruce islands and a last band of apricot and lilac; the lamps lie on the water in broken bars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Steam climbs from the pots and over the roof. The bulbs sway a pixel together and back, the boat's bow lifts once, someone at the far table drinks, the
gull looks round, the one in orange bites an ear of corn, and the one in green throws her head back and a hand up, laughing.

The face. The shack stands lower, its roof line falling away under the date, and the string of bulbs hangs over the tables beside it. Nothing at x 10-54 above row 28 changes.

How it is made: a painting kept as ramp and step (Tones, from the series' opener), with everything small drawn by hand. The deck, the tables and the counter stay on one row for their whole width."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lobster-shack-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Lobster Shack", "category": "creative",
        "description": "A shingled lobster shack glows on its wharf at dusk, pots steaming, buoys on the wall and bulbs strung over the picnic tables, with a gull on its post, in Maine. "
                       "#maine #lobster #pixelart"}
# the series' light pair, for dusk and night: a clock in warm white and a date in butter yellow
TEXT_LIGHT = ('#FFF8E6', '#FFDA78')

pk.register_ramps({
    # the series' ramps (lobster_boat_dawn.py)
    'me_dusk': pk.make_ramp(['#16245C', '#26408C', '#4566B4', '#7E88CC', '#C49CC8', '#FFC4A4']),
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    'me_weed': pk.make_ramp(['#2E2046', '#6A3A38', '#AC6424', '#DC9A22', '#F6CA4C', '#FFF2A4']),
    'me_lily': pk.make_ramp(['#0C2E48', '#145A5C', '#268A62', '#5EB674', '#A8DC98', '#ECF8CC']),
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # this design's own
    # harbour water at dusk: navy (0-1), blue (2-4), periwinkle (5-6), rose (7-8), apricot (9-10)
    'me_shack_sea': pk.make_ramp(['#0C2048', '#173C6E', '#2F6092', '#6E86B8', '#CFA0BC', '#FFC69C']),
    # lamplight lying on dark water: plum (0-2), brick (3-4), orange (5-6), butter (7-10)
    'me_shack_gleam': pk.make_ramp(['#2C3468', '#7C4468', '#C8644C', '#F89C40', '#FFCC68', '#FFF0B8']),
    # shingle where the lamps reach it: violet (0-2), mauve (3-4), rose silver (5-6), honey (7-8), cream (9-10)
    'me_shack_warm': pk.make_ramp(['#2E3060', '#5C5484', '#95789C', '#D09C94', '#F4C898', '#FFEEC8']),
    # cooked lobster: wine (0-2), deep red (3-4), red (5-6), coral (7-8), shine (9-10)
    'me_shack_shell': pk.make_ramp(['#560A30', '#981430', '#DC2428', '#FA5030', '#FF9460', '#FFE0BC']),
    # corn and melted butter: rust (0-1), deep gold (2-4), yellow (5-7), shine (8-10)
    'me_shack_corn': pk.make_ramp(['#8A3A30', '#CC7818', '#F6AC14', '#FFD02C', '#FFE970', '#FFFCD0']),
    # the steel pot: navy (0-1), slate (2-4), silver blue (5-7), shine (8-10)
    'me_shack_steel': pk.make_ramp(['#1A2248', '#3A4674', '#6A7AA6', '#A0AECE', '#D8DCE8', '#FFF6E4']),
})
FINE = ('me_dusk',)                   # laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


# ---- sky, harbour, islands

def far_shore(T, foot, outline, step):
    """A low spruce island in one flat dark tone: outline, hand-laid (column, height) points; pointed tops a pixel high here and there."""
    tall = np.interp(np.arange(N), [a for a, _ in outline], [b for _, b in outline], left=0, right=0)
    for x in range(N):
        top = int(round(tall[x] + (0.8 if (x * 5 + x // 3) % 7 in (0, 3) and tall[x] > 2.2 else 0)))
        for j in range(top):
            T.dot(x, foot - 1 - j, 'me_spruce', step + (0.6 if j == 0 else 0))


BOAT = ['......RRRRR....',
        '.......wggw....',
        '.......wggw..RR',
        'RRRRRRRwwwwRRRw',
        'bbbbbbbbbbbbbb.',
        'wwwwwwwwwwwww..',
        'kkkkkkkkkkkk...']


def boat(T, x, foot, rows, rise=0):
    """The moored lobster boat, 15 px, the opener's small: low flat stern at the left, high bow at the right, the wheelhouse forward of the middle with a lamp on, and a short reflection. rise: 1 lifts the bow a row, the middle stays."""
    ink = dict(R=('me_white', 7.6), w=('me_white', 4.8), b=('me_teal', 3.6), k=('me_red', 1.4), g=('me_lamp', 7.6))
    n, w = len(rows), len(rows[0])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x + i, foot - n + 1 + j - (rise if i >= 11 and j < n - 2 else 0), *ink[ch])
    for a, y, long, name, step in ((0, 1, w - 3, 'me_shack_sea', 1.6), (2, 2, w - 8, 'me_shack_sea', 6.4), (7, 2, 3, 'me_shack_gleam', 6.0)):
        for q in range(long):
            T.dot(x + a + q, foot + y, name, step)


# ---- the shack

def shack(T, P):
    """The shack: a shingled front under a roof that falls short on the left and long on the right."""
    foot, peak, left, right, wall = P['foot'], P['peak'], P['left'], P['right'], P['corner']
    roof = np.interp(XX, [left[0], peak[0], right[0]], [left[1], peak[1], right[1]])
    top = np.floor(roof + 0.5)
    front = (YY > top) & (YY <= foot) & (XX <= wall)
    course = (YY - foot + 60) // 3                                                     # courses three rows deep, the last row of each in its own shade
    part = (YY - foot + 60) % 3
    at_ = XX + course * 5 % 7
    cell = at_ // 2
    own = _hash(cell, course, 3)
    low = np.where(_hash(cell, course, 9) > 0.8, 1, 2)                                # where each shingle's own lower edge falls, some a row short
    tone = 4.1 - 1.3 * np.clip((10 - XX) / 6.0, 0, 1) + 0.8 * (own - 0.5) + 0.4 * (part == 0) - np.where(part == low, 1.5, 0)
    T.put(front, 'me_shingle', whole(tone, 2))
    wx0, wy0, wx1, wy1 = P['window']
    d = np.hypot(np.maximum(0, np.where(XX < wx0, 1.6, 1) * np.maximum(wx0 - XX, XX - wx1)) / 7.0, np.where(YY < wy0, wy0 - YY, np.maximum(0, YY - wy1)) / np.where(YY < wy0, 5.0, 10.0))
    warm = front & (d < 1)
    T.put(warm, 'me_shack_warm', whole(tone + 2.6 * np.clip(1 - d, 0, 1) ** 0.9, 2))
    T.put(front & (XX == wall), 'me_shingle', 5.5)                                     # the corner board
    T.put((YY >= top - 2) & (YY <= top) & (XX <= right[0]), 'me_shingle', np.where(YY == top, 0.6, np.where(YY == top - 1, 2.6, 7.4)))
    T.put((YY == top + 1) & (XX <= wall), 'me_shingle', 1.6)
    # the window: a wide opening, the lit room, a shelf, a hood above and a counter below
    room = (XX >= wx0) & (XX <= wx1) & (YY >= wy0) & (YY <= wy1)
    T.put(room, 'me_lamp', whole(9.2 - 0.9 * np.abs(XX - (wx0 + wx1) / 2) / ((wx1 - wx0) / 2) ** 1 - 0.6 * (YY < wy0 + 2), 2))
    T.sprite(INSIDE, wx0, wy0 + 2, dict(k=('me_lamp', 4.4), q=('me_lamp', 7.0), r=('me_red', 5.0), t=('me_teal', 5.0)))
    T.sprite(COOK, wx0 + 8, wy1, dict(h=('me_moose', 2.0), s=('me_skin', 6.4), c=('me_teal', 4.0), w=('me_white', 8.6), d=('me_teal', 2.6)))
    T.put((YY == wy0 - 1) & (XX >= wx0 - 1) & (XX <= wx1 + 1), 'me_wood', 3.0)
    T.put((YY == wy0 - 2) & (XX >= wx0 - 2) & (XX <= wx1 + 2), 'me_shingle', 8.0)
    T.put((YY == wy1 + 1) & (XX >= wx0 - 2) & (XX <= wx1 + 2), 'me_wood', 8.4)
    T.put((YY == wy1 + 2) & (XX >= wx0 - 1) & (XX <= wx1 + 1), 'me_wood', 2.4)
    T.put(((XX == wx0 - 1) | (XX == wx1 + 1)) & (YY >= wy0) & (YY <= wy1), 'me_wood', 4.6)
    for x, y, a, b in P['buoys']:                                                      # painted buoys on their pegs
        T.dot(x + 1, y - 1, 'me_wood', 1.0)
        for j, n in enumerate((a, a, b, a, a)):
            for i in range(3):
                if j in (0, 4) and i == 2:
                    continue
                T.dot(x + i, y + j, n[0], n[1] - (1.6 if i == 2 else 0) + (0.8 if i == 0 else 0))


# a shelf of jars and pans in the lit room, and whoever is cooking tonight
INSIDE = ['k.kk.r.........', 'k.kk.r.t.......', 'qqqqqqqq.......']
COOK = ['.hhh.', 'hhss.', 'hsss.', '.ss..', 'cwwc.', 'cwwcs']

POT = ['.LLLLLLLL.',
       'LlllllllLm',
       '.smwwmmsd.',
       'hsmwwmmsdh',
       '.smwwmmsd.',
       '.smwmmmsd.',
       '.smwmmmsd.',
       '.ssmmmssd.',
       '.kffofffk.',
       '.k......k.',
       '.k......k.']


KETTLE = ['.LLLLLL.', 'hsmwmmdh', '.smwmmd.', '.smwmmd.', '.ssmmsd.', '.kfoffk.', '.k....k.', '.k....k.']


def pot(T, x, foot, rows=POT):
    """The tall steel pot on its burner stand, lid off, feet on row `foot`."""
    T.sprite(rows, x, foot, dict(L=('me_shack_steel', 8.5), l=('me_shack_steel', 2.0), s=('me_shack_steel', 3.6), m=('me_shack_steel', 5.4), w=('me_shack_steel', 8.4), d=('me_shack_steel', 1.8), h=('me_shack_steel', 6.6),
                                k=('me_shack_steel', 0.6), f=('me_berry', 5.0), o=('me_oilskin', 6.0)))


def steam(T, x, foot, top, p, lean=0.0, calm=False, wide=1.0):
    """Steam off the pot: soft puffs that climb one wandering line, swell and fade, laid as lighter steps of whatever lies behind. calm: on the face it fades out before the clock's columns."""
    thick = np.zeros((N, N))
    n, span = 4, foot - top
    for j in range(n):                                                                 # each puff climbs the whole way once a loop; a large and a small one by turns
        u = (j / n + (0.07 if j % 2 else 0) + p / BEATS) % 1.0
        big = (1.0, 0.72, 0.9, 0.62)[j]
        y = foot - u * span
        cx = x + 1.7 * math.sin(u * 6.5 + 0.8) + lean * u * span
        r = (1.3 + 2.1 * u) * wide * big
        ragged = 0.55 + 0.9 * vn(XX - cx + 7 * j + 40, YY - y + 40, 2.4, 21)
        thick = np.maximum(thick, ease(min(1, u * 7)) * ease(min(1, (1 - u) * 2.2)) * ragged * np.exp(-((XX - cx) / r) ** 2 - ((YY - y) / (r * 1.5)) ** 2))
    thick = np.maximum(thick, 0.55 * np.exp(-((XX - x) / (1.6 * wide)) ** 2 - ((YY - foot) / 2.5) ** 2))
    if calm:
        thick *= np.where(YY < 28, np.clip((9.6 - XX) / 3.0, 0, 1), 1)
    up = whole(np.clip(8.5 * thick - 0.4, 0, 5.5), 1) * (YY <= foot)
    for i, n_ in enumerate(T.names):
        cap = {'me_dusk': 8.0, 'me_shingle': 8.6, 'me_shack_warm': 9.0, 'me_shack_sea': 6.5}.get(n_)
        if cap:
            m = (T.name == i) & (up > 0)
            T.step[m] = np.minimum(np.maximum(T.step, cap), T.step + up)[m]


# ---- the wharf

def wharf(T, P):
    """The deck, level on its rows from side to side, its front edge and evenly spaced posts standing in the water."""
    back, edge = P['deck']
    on = (YY >= back) & (YY < edge)
    d = np.hypot((XX - 13) / 26.0, (YY - back - 2) / 9.0)
    d2 = np.hypot((XX - 44) / 26.0, (YY - back - 5) / 8.0)
    s = 2.2 + 3.0 * np.clip(1 - d, 0, 1) + 1.6 * np.clip(1 - d2, 0, 1)
    seam = ((YY - back).astype(int) % 2 == 1)
    T.put(on, 'me_wood', whole(s - 0.8 * seam, 2))
    for x in range(N):                                                                 # board ends, out of step
        for y in range(back, edge, 2):
            if (x * 1 + (y - back) * 7) % 23 == 5:
                T.dot(x, y, 'me_wood', 1.4)
    T.put(YY == edge, 'me_wood', whole(5.2 + 1.6 * np.clip(1 - np.abs(XX - 14) / 22.0, 0, 1), 2))
    T.put(YY == edge + 1, 'me_wood', 1.4)


def piles(T, P, p):
    """Posts under the deck, every 12 columns, each with its own waterline."""
    _, edge = P['deck']
    for x in range(5, N, 12):
        for y in range(edge + 2, N):
            T.dot(x, y, 'me_wood', 2.6)
            T.dot(x + 1, y, 'me_wood', 0.8)
        for y in P['wet']:
            T.dot(x - 1, y, 'me_shack_sea', 4.6)
            T.dot(x + 2, y, 'me_shack_sea', 4.0)


def gleams(T, marks, p):
    """Warm light in broken level bars on the water: (column, row, length, step); each swells and dims by half a step once a loop."""
    for i, (x, y, long, step) in enumerate(marks):
        up = 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.29 * i))
        for q in range(x, x + long):
            if 0 <= q < N and y < N and T.names[T.name[y, q]] == 'me_shack_sea':
                T.dot(q, y, 'me_shack_gleam', whole(step + up, 2))


# ---- the picnic tables and the people at them

# the near table, seen a little from above, so its far edge is shorter: w its boards, W the far edge, v the seams, e the lit front edge, k the dark under it, l leg
TABLE = ['...WWWWWWWWWWWWWWWWWWWWWW...',
         '...wwwwwwwwwwwwwwwwwwwwww...',
         '..vvvvvvvvvvvvvvvvvvvvvvvv..',
         '..wwwwwwwwwwwwwwwwwwwwwwww..',
         '..wwwwwwwwwwwwwwwwwwwwwwww..',
         '.vvvvvvvvvvvvvvvvvvvvvvvvvv.',
         '.wwwwwwwwwwwwwwwwwwwwwwwwww.',
         '.wwwwwwwwwwwwwwwwwwwwwwwwww.',
         'vvvvvvvvvvvvvvvvvvvvvvvvvvvv',
         'wwwwwwwwwwwwwwwwwwwwwwwwwwww',
         'wwwwwwwwwwwwwwwwwwwwwwwwwwww',
         'eeeeeeeeeeeeeeeeeeeeeeeeeeee',
         '.llkkkkkkkkkkkkkkkkkkkkkkll.',
         '.ll......................ll.']
# the enamel platter, 19 by 10: t its floor, T the rim, s the rim in shade
TRAY = ['...TTTTTTTTTTTTT...',
        '.TttttttttttttttTT.',
        'TtttttttttttttttttT',
        'ttttttttttttttttttt',
        'ttttttttttttttttttt',
        'ttttttttttttttttttt',
        'ttttttttttttttttttt',
        'sttttttttttttttttts',
        '.sttttttttttttttts.',
        '...sssssssssssss...']
# the lobster, 15 by 6, tail fan at the left: R shell, o its lit back, r the joints, d the dark line under it, f feelers; two open claws, the farther one larger
LOBSTER = ['...fffff...RRRR',
           '........f.RRR..',
           'R.orororoR.RRRR',
           'RRRrRrRRRR.fff.',
           'R.RrRrRRRRRR.RR',
           '..dddddd...RRR.']
# an ear of corn: Y lit, y, g husk
EAR = ['yYyY', 'gyYy']
# the far table, end on, between two people: one leg in the middle
TABLE_2 = ['eeeee', 'uuuuu', '.ll..', '.ll..', '.ll..']

# h hair, s skin, e eye, m smile, c clothes, C lit, d in shade, t leg, T leg lit, b bench, l its leg; y Y corn, w a cup
CORN_EATER = {
    'bite': ['.hhhh..', 'hhhhss.', 'hhsses.', '.hssssY', '..sssyY', '.cCcss.', 'cCcccs.', 'cdcccc.', 'cdcccc.'],
    'chew': ['.hhhh..', 'hhhhss.', 'hhsses.', '.hsssss', '..sss..', '.cCc.yY', 'cCccsyY', 'cdccss.', 'cdcccc.'],
}
LAUGHER = {
    'sit': ['.hhhh...', 'hhhhhh..', 'hssssh..', 'sesses..', 'hssssh..', 'hsmssh..', 'cCCccc..', 'cCcccd..', 'csccsd..'],
    'laugh': ['.hhhh..ss', 'hssssh.ss', 'sesses.c', 'hssssh.c', 'hsmssh.c', '.ssss.cc', 'cCCcccc.', 'cCcccd..', 'cscccd..'],
}
LISTENER = {'sit': ['..hhh.', '.shhhh', 'sssshh', 'sesshh', 'ssssh.', '.sss..', '.cCcc.', 'scCccd', 'ssccdd']}
LEFT = {'sit': ['.hhh..', 'hhhs..', 'hhses.', 'hssss.', '.ss...', 'cCc...', 'cCcss.', 'ccc...', 'cctTT.', 'bbbbT.', '.l..T.', '.l..T.']}
RIGHT = {
    'sit': ['..hhh.', '..shhh', '.seshh', '.ssssh', '..sshh', '...cCc', '.sscCc', '...ccc', '.TTtcc', '.Tbbbb', '.T..l.', '.T..l.'],
    'sip': ['..hhh.', '..shhh', '.seshh', 'wssssh', 'wsssh.', '.sscCc', '...cCc', '...ccc', '.TTtcc', '.Tbbbb', '.T..l.', '.T..l.'],
}


def look(hair, skin, cloth, eye, legs=('me_berry', 5.0)):
    (hn, hs), (cn, cs) = hair, cloth
    return dict(h=(hn, hs), s=('me_skin', skin), e=('me_moose', eye), m=('me_shack_warm', 5.2), c=(cn, cs), C=(cn, cs + 1.5), d=(cn, cs - 1.8), t=legs, T=(legs[0], legs[1] + 1.2), b=('me_wood', 6.4), l=('me_wood', 1.6),
                y=('me_shack_corn', 4.6), Y=('me_shack_corn', 7.4), w=('me_white', 8.0))


def tables(T, P, poses):
    """The far table with two people across it, then the near one with three behind it, a lobster on a tray and three ears of corn."""
    x, y = P['far_table']
    T.sprite(TABLE_2, x + 4, y, dict(e=('me_wood', 8.0), u=('me_wood', 3.0), l=('me_wood', 1.4)))
    T.sprite(LEFT['sit'], x, y, look(('me_weed', 2.6), 7.6, ('me_teal', 5.0), 4.6))
    T.sprite(RIGHT[poses[2]], x + 6, y, look(('me_moose', 1.0), 5.0, ('me_oilskin', 7.0), 2.4, ('me_canvas', 3.4)))
    x, y = P['table']
    back = y - len(TABLE)
    T.sprite(CORN_EATER[poses[0]], x + 4, back, look(('me_moose', 0.8), 7.4, ('me_berry', 5.0), 3.6))
    T.sprite(LAUGHER[poses[1]], x + 12, back, look(('me_moose', 3.6), 8.2, ('me_lily', 6.0), 4.6))
    T.sprite(LISTENER['sit'], x + 21, back, look(('me_moose', 0.4), 4.6, ('me_canvas', 6.6), 2.2))
    T.sprite(TABLE, x, y, dict(W=('me_wood', 7.4), w=('me_wood', 6.2), v=('me_wood', 5.4), e=('me_wood', 8.0), k=('me_wood', 0.8), l=('me_wood', 3.4)))
    T.sprite(TRAY, x + 7, back + 10, dict(T=('me_white', 8.0), t=('me_white', 6.2), s=('me_white', 3.4)))
    T.sprite(LOBSTER, x + 9, back + 8, dict(R=('me_shack_shell', 5.6), o=('me_shack_shell', 7.4), r=('me_shack_shell', 3.4), d=('me_shack_shell', 1.6), f=('me_shack_shell', 8.4)))
    for i, foot in enumerate((3, 6, 9)):
        T.sprite(EAR, x + 3 - i, back + foot, dict(y=('me_shack_corn', 4.6), Y=('me_shack_corn', 7.6), g=('me_lily', 4.6)))


# ---- bulbs and the post

def string(T, P, sway=0):
    """One string of warm bulbs in an unbroken curve from post to post. sway: the columns the bulbs hang to one side."""
    (x0, y0), (x1, y1), sag = P['string']
    row = lambda x: y0 + (y1 - y0) * (x - x0) / (x1 - x0) + sag * 4 * ((x - x0) / (x1 - x0)) * (1 - (x - x0) / (x1 - x0))     # noqa: E731
    sky = T.name == T.index('me_dusk')
    for x in P['bulbs']:
        y = int(math.floor(row(x) + 0.5)) + 2
        d = np.hypot(XX - x - 0.5, YY - y) / 4.0
        near = sky & (d < 1) & ((YY >= 25) | T.art)
        T.step[near] += whole(1.4 * np.clip(1 - d, 0, 1), 2)[near]
    last = None
    for x in range(x0, x1 + 1):
        y = int(math.floor(row(x) + 0.5))
        for q in range(min(y, last if last is not None else y), max(y, last if last is not None else y) + 1):
            T.dot(x, y, 'me_moose', 0.6)
        last = y
    for x in P['bulbs']:
        y = int(math.floor(row(x) + 0.5)) + 1
        T.dot(x, y, 'me_moose', 0.6)
        for a, b, s in ((0, 1, 9.6), (1, 1, 8.4), (0, 2, 8.4), (1, 2, 7.0)):
            T.dot(x + a * 1 + sway, y + b, 'me_lamp', s)


def posts(T, P):
    for (x, y), foot in zip(P['string'][:2], P['post_feet']):
        for r in range(y, foot + 1):
            T.dot(x, r, 'me_wood', 4.0)
            T.dot(x + 1, r, 'me_wood', 1.6)


GULL = {'rest': ['.WW.....', 'yWe.....', '.WWgg...', '..WgggdK', '..wwwww.', '.....ll.'], 'look': ['..WW....', '..eWy...', '.WWgg...', '..WgggdK', '..wwwww.', '.....ll.']}
GULL_INK = dict(W=('me_gull', 8.4), w=('me_gull', 6.6), g=('me_gull', 5.4), d=('me_gull', 4.2), K=('me_gull', 0.6), y=('me_oilskin', 6.0), e=('me_gull', 0.6), l=('me_skin', 6.0))


# ---- the story, as (first pose, what) pairs; each lasts until the next

STORY = (
    [(0, 'bite'), (8, 'chew'), (13, 'bite'), (27, 'chew'), (30, 'bite')],
    [(0, 'sit'), (15, 'laugh'), (23, 'sit')],
    [(0, 'sit'), (5, 'sip'), (10, 'sit')])
SWAY = [(0, 0), (6, 1), (14, 0), (21, -1), (28, 0)]
LOOK = [(0, 'rest'), (11, 'look'), (19, 'rest'), (24, 'look'), (26, 'rest')]


def at(table, p):
    return [v for q, v in table if q <= p][-1]


# ---- the picture

R_, W_, Y_, T_ = ('me_red', 4.6), ('me_white', 7.0), ('me_oilskin', 7.0), ('me_teal', 5.0)
PLAN = {
    True: dict(
        sky=[(0, 1.0), (6, 2.0), (12, 4.0), (17, 6.6), (20, 9.4)], sea=21, boat=(41, 25, BOAT),
        shores=[(20, [(30, 4), (34, 3.2), (37, 3.6), (41, 2), (43, 1.2), (46, 0)], 2.2), (21, [(48, 0), (51, 2), (56, 4), (60, 3), (64, 4)], 1.2)],
        foot=48, peak=(13, 14), left=(-4, 25), right=(36, 27), corner=32, window=(9, 31, 23, 38), buoys=[(10, 21, T_, W_), (16, 22, R_, W_), (22, 23, Y_, T_), (28, 26, T_, Y_)],
        pots=[(1, 51, POT), (12, 50, KETTLE)], steam=[(5, 40, 8, 0.1), (16, 43, 24, 0.1)], deck=(47, 55), wet=(60,),
        table=(20, 54), far_table=(48, 51), string=((0, 2), (61, 9), 5), post_feet=(49, 48), bulbs=(5, 12, 19, 26, 33, 40, 47, 54), gull=(56, 8),
        gleams=[(9, 57, 8, 7.5), (8, 59, 7, 6.5), (9, 61, 6, 6.0), (12, 63, 5, 5.0), (33, 58, 5, 5.0), (44, 59, 6, 5.5), (46, 62, 4, 4.5), (57, 58, 4, 4.5), (31, 61, 4, 4.0)],
        lane=[(44, 29, 4, 5.0), (47, 31, 3, 4.5), (45, 33, 3, 4.0)]),
    False: dict(
        sky=[(0, 1.25), (12, 2.5), (22, 3.25), (24, 3.5), (25, 5.0), (27, 7.5), (29, 9.4)], sea=30, boat=(45, 38, BOAT),
        shores=[(29, [(22, 2), (28, 3), (32, 2.4), (36, 2), (41, 1.2), (44, 0)], 2.2), (30, [(48, 0), (51, 2), (55, 4), (60, 3), (64, 4)], 1.2)],
        foot=53, peak=(6, 23), left=(-4, 28), right=(36, 35), corner=32, window=(9, 38, 23, 44), buoys=[(10, 29, T_, W_), (16, 30, R_, W_), (21, 30, Y_, T_), (29, 33, T_, Y_)],
        pots=[(1, 56, POT), (12, 55, KETTLE)], steam=[(5, 45, 14, 0.0), (16, 48, 29, 0.05)], deck=(52, 59), wet=(62,),
        table=(20, 58), far_table=(48, 55), string=((25, 26), (61, 22), 5), post_feet=(29, 53), bulbs=(32, 38, 44, 50, 56), gull=(56, 21),
        gleams=[(9, 61, 8, 7.5), (8, 63, 6, 6.5), (33, 62, 5, 5.0), (44, 63, 6, 5.5), (57, 62, 4, 4.5)],
        lane=[]),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    T.art = art
    T.put(YY < N, 'me_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
    for foot, outline, step in P['shores']:
        far_shore(T, foot, outline, step)
    top = P['sea']
    q = YY - top
    wave = vn(XX / 8.0, YY / 1.4, 1.0, 5)
    s = np.interp(q, [0, 1, 3, 8, 20, 42], [8.0, 6.6, 5.2, 4.0, 3.0, 1.4]) + np.where(wave > 0.66, 0.7, np.where(wave < 0.3, -0.6, 0))
    T.put(YY >= top, 'me_shack_sea', whole(s, 2))
    boat(T, *P['boat'], 1 if 5 <= p <= 8 else 0)
    shack(T, P)
    gleams(T, P['gleams'] + P['lane'], p)
    wharf(T, P)
    piles(T, P, p)
    posts(T, P)
    string(T, P, at(SWAY, p))
    T.sprite(GULL[at(LOOK, p)], P['gull'][0], P['gull'][1], GULL_INK)
    for i, q in enumerate(P['steam']):
        steam(T, *q[:3], p + 6 + 5 * i, q[3], not art, 1 - 0.3 * i)
    for q in P['pots']:
        pot(T, *q)
    tables(T, P, [at(q, p) for q in STORY])
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    uncross(T)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('me_dusk', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
