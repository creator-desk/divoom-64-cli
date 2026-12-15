"""guadalupe-peak: Guadalupe Mountains, in the Texas series.

The picture. Sunrise over the Chihuahuan Desert in far west Texas, looking at the prow of El Capitan, the pale limestone
headland that ends the Guadalupe Mountains. (It is not the cliff of the same name in Yosemite.) Its sheer end stands on
long smooth slopes of broken rock. The sun has just come up behind us to the right: the broad east side glows rose and
pale gold, the narrow side round the corner is still in violet shade, and so are the hollows of the slopes. The ridge
runs back to the right, lower and broken, to Guadalupe Peak, the state's highest mountain, which looks lower from here
because it is further away. The sky in the west is still deep blue-violet, with a band of rose along the horizon. Ground
haze lies at the foot of the slopes, then pale gold grass and dark scrub in layers. Near us soaptree yuccas are in
bloom, spiky blue-green rosettes under heavy plumes of cream bells, and small mule deer graze between them.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): 32 poses. The nearest deer stands
and looks out. It walks a few steps, stops, lifts its head and listens, and grazes; the second follows a step or two
behind; then both turn and walk back to where they began. The third grazes further off and looks up once. Meanwhile the glow on the prow
deepens to gold and reaches a little down the slopes, and eases back, once, slowly. Frame 0: the deer standing, the
prow in clear rose-gold light.

The face. The same view from further back: the whole mountain stands below row 28 under the open sky, and nothing at
x 10-54 above row 28 changes. The art version comes closer, so that the prow fills the sky.

The shared ramps and helpers (Tones, vn, ease, curve, colours, whole, beat) are the opener's
(bluebonnets_hill_country.py). This design's own: tx_guadalupe_rock (limestone at sunrise: violet, rose, peach, pale
gold; the shared tx_limestone has no rose in it and looks chalky in this light), tx_guadalupe_slope (the slopes under it,
duller), tx_guadalupe_grass (pale straw), tx_guadalupe_scrub (grey-green bushes), tx_guadalupe_yucca (blue-green leaves), and
- prow: the headland, kept in one set of measures for both versions, its sides shaded from hand-placed faces;
- slopes: spurs that fan out from the foot of the cliff, each with a side toward the sun and a side in shade;
- desert: grass and scrub in tilted, ragged layers;
- yucca: a rosette of thin leaves, back to front, and a hand-drawn plume.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'guadalupe-peak'
FRAMES, SPEED = 48, 200
META = {"title": "Guadalupe Mountains", "category": "nature",
        "description": "The limestone prow of El Capitan glows at sunrise above the West Texas desert, with yuccas in "
                       "bloom and mule deer grazing below. #texas #desert #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the sky: 0-2 deep blue-violet, 3-4 violet, 5-6 rose, 7-8 peach to gold, 9-10 pale gold
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # gold grass and desert scrub
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # limestone and white flowers: violet in shade, cream in the sun
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    # distance and haze: blue hills, mauve, rose, peach
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # this design's own: limestone at sunrise; the slopes under it; dry grass; grey-green bushes; yucca leaves
    'tx_guadalupe_rock': pk.make_ramp(['#2E2864', '#544684', '#94608C', '#D48288', '#F2AC84', '#FFD398', '#FFF0CC']),
    'tx_guadalupe_slope': pk.make_ramp(['#2A2658', '#463C72', '#6E547E', '#A47878', '#D2A27C', '#F0CC98']),
    'tx_guadalupe_grass': pk.make_ramp(['#3A2C56', '#745868', '#B08C70', '#DCBC80', '#F4DEA0', '#FFF4CE']),
    'tx_guadalupe_scrub': pk.make_ramp(['#161A3C', '#2C3850', '#4A5A5A', '#74805C', '#AAA46A', '#DCCC8C']),
    'tx_guadalupe_yucca': pk.make_ramp(['#0E1C3C', '#17404E', '#2E6E6C', '#68A48C', '#BCDCA8']),
})


# ---- helpers the series shares

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along
    each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None):
        """Colour it over im. lift: steps added per pixel."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step if lift is None else self.step + lift
            im[on] = colours(name, whole(s, 2))[on]


def line(pts, x):
    """A broken line through (x, row) points."""
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the mountain, in measures of its own: across, and down from the top of the prow

# the skyline: the prow's corner, its nearly flat top, the steps down to the ridge
TOP = [(0, 26), (.6, 19), (1.6, 10), (2.4, 4), (3.6, 2.2), (5, 1.6), (9, 1), (10.4, .4), (17, .4), (18, 1), (21, 1.6), (23, 2.8),
       (24.4, 5.6), (26, 6.6), (30, 6.8), (34, 8.0), (36, 10.4), (39, 11), (43, 12.6), (46, 15.4), (50, 17)]
# the foot of the cliff: lowest at the corner that comes toward us
FOOT = [(0, 17.4), (3, 19), (7, 21.4), (9, 21), (14, 19.6), (20, 18.6), (27, 17.6), (34, 16.8), (42, 17), (50, 18)]
CORNER = [(0, 7.4), (5, 6.2), (11, 7.2), (22, 6.6)]          # (down, across): the edge between shade and sun
# the faces of the rock, far ones first: (tone, corners as (across, down))
FACES = [
    (3.4, [(0, 20), (1.6, 5), (4.2, 1), (4.8, 9), (3.4, 20)]), (2.2, [(4.2, 1), (9, 0), (9, 23), (3.4, 20), (4.8, 9)]),
    (7.6, [(6, 0), (11.6, 0), (12.4, 8), (10.6, 22), (6, 22)]),
    (5.4, [(11.6, 3.2), (13.2, 1.6), (14.4, 9), (12.8, 15), (12.2, 21), (10.6, 21), (12.4, 8)]),
    (7.0, [(12.8, 0), (19, 0), (19.8, 8.6), (17.4, 20), (12.2, 21), (12.8, 15), (14.4, 9)]),
    (8.4, [(16.8, 0), (19, 0), (19.8, 8.6), (17.6, 19.6), (16.4, 19.8), (17.8, 9)]),
    (4.4, [(19, 3.4), (20.2, 2.4), (21.4, 10), (19.6, 14), (19, 19.4), (17.4, 19.6), (19.8, 8.6)]),
    (7.2, [(20, 0), (24, 2), (24.8, 11), (22.6, 19), (19, 19.4), (19.6, 14), (21.4, 10)]),
    (3.4, [(24, 4), (26, 5), (26.4, 12), (24.4, 18.8), (22.6, 19), (24.8, 11)]),
    (6.4, [(26, 5), (31.4, 6), (31.8, 11), (29.4, 18), (24.4, 18.8), (26.4, 12)]),
    (7.4, [(29.4, 6), (31.4, 6), (31.8, 11), (30.4, 15), (29.8, 11)]),
    (4.4, [(31.4, 8), (32.8, 7), (33.4, 12), (31.2, 18), (29.4, 18), (31.8, 11)]),
    (6.6, [(32.8, 7), (36.2, 9), (38.4, 10), (37.6, 18), (31.2, 18), (33.4, 12)]),
    (4.4, [(38.4, 11.4), (39.8, 10), (39.4, 18), (37.6, 18)]), (6.4, [(39.8, 9), (52, 14), (52, 19), (39.4, 18)])]
# broken ledges: (across, down, to across, down, steps darker)
LEDGES = [(8, 7.4, 11.8, 6.6, 1.6), (14.4, 5.2, 17.4, 4.6, 1.4), (20.8, 7.8, 23.8, 7.0, 1.5), (8.8, 14.6, 10.8, 14.2, 1.4),
          (13.4, 13.8, 17.2, 12.8, 1.7), (20.4, 14.8, 22.8, 14.2, 1.4), (27, 10.8, 30.2, 10.4, 1.3),
          (34, 13.4, 36.8, 13.4, 1.2), (41, 14.6, 45, 15.2, 1)]


def model(P):
    """Where each pixel lies on the mountain: across and down, in its own measures."""
    x, y, zx, zy = P['prow']
    return (XX - x) / zx, (YY - y) / zy


def inside(corners, x, y):
    """The points of x, y inside a shape given by its corners."""
    hit = np.zeros(np.shape(x), bool)
    for (x0, y0), (x1, y1) in zip(corners, corners[1:] + corners[:1]):
        if y0 != y1:
            hit ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return hit


def prow(T, P):
    """The headland: a narrow side in violet shade, a sharp corner, and a broad side in the sun, built of hand-placed
    faces, each with its shaded hollow to the left."""
    m, n = model(P)
    on = (n >= line(TOP, m)) & (n <= line(FOOT, m) + .5) & (m >= 0)
    s = np.full((N, N), 6.4)
    for tone, corners in FACES:
        s[inside(corners, m, n)] = tone
    sunny = m >= np.interp(n, [c[0] for c in CORNER], [c[1] for c in CORNER])
    s = np.where(sunny & (m < 9), np.maximum(s, 7.6), np.where(sunny, s, np.minimum(s, 3.4)))
    worn = .5 - .75 * ease((n - 9) / 9) + 1.7 * (vn(m, n, 3.1, 8) - .5) + .9 * (vn(m, 2.5 * n, 5, 9) - .5)
    s = s + np.where(sunny, worn, .4 * worn)
    for x0, y0, x1, y1, deep in LEDGES:
        row = y0 + (y1 - y0) * (m - x0) / (x1 - x0)
        s -= deep * (m >= x0) * (m <= x1) * (np.abs(n - row) < .5 / P['prow'][3])
    T.put(on, 'tx_guadalupe_rock', whole(s))
    return on


# spurs of the slopes: (angle from straight down, half width, how far out, where down the slope it starts)
SPURS = [(-1.12, .34, 1, 0), (-.50, .26, 1.1, 0), (-.12, .20, .8, .35), (.30, .30, 1, .1), (.86, .30, 1, 0),
         (1.28, .2, .9, .3)]


def slopes(T, P):
    """Long smooth slopes of fallen rock: a few unlike spurs fan out from the cliff's foot, the sun on their right-hand
    sides, with one broken ledge across them."""
    m, n = model(P)
    top = line(P['shoulder'], XX)
    on = YY >= np.round(top)
    down = np.clip((YY - top) / P['deep'], 0, 1)
    ang = np.arctan2(m - 14, np.maximum(.1, n - 2)) + .16 * (vn(m, n, 8, 4) - .5)
    best, light = np.full((N, N), -9.0), np.zeros((N, N))
    for a, w, out, start in SPURS:
        u = (ang - a) / (w * 1.25)
        h = out * ease((down - start) / .25 + .4) - 1.1 * np.abs(u)
        near = h > best
        best, light = np.where(near, h, best), np.where(near, np.clip(u * 1.7, -1, 1), light)
    s = 5.9 + 1.5 * light * ease(down / .3 + .25) - 1.5 * down + .7 * (vn(m, 1.5 * n, 5, 9) - .5)
    s -= 1.7 * ease((7 - m) / 9)                                              # the left falls into the prow's shade
    ledge = n - (26.4 + .10 * (m - 14) + 1.4 * (vn(m, 0 * m, 6, 12) - .5))
    band = (vn(m, 0 * m, 4.2, 14) > .42) & (m > 7)
    s += 1.1 * (band & (np.abs(ledge) < .6)) - 1.2 * (band & (ledge >= .6) & (ledge < 1.7))
    T.put(on, 'tx_guadalupe_slope', whole(s))


def peak(im, P):
    """The far desert on the left, and Guadalupe Peak and its ridge behind on the right, hazed: one broad summit, the
    sun on its right-hand slope and a bent spur coming down."""
    flat = YY >= np.round(P['far'] - 1.2 * vn(XX, 0 * XX, 6, 51))
    im[flat] = colours('tx_haze', whole(2.6 + .16 * (YY - P['far'])))[flat]
    top = line(P['peak'], XX)
    on = (YY >= np.round(top)) & (XX >= P['peak'][0][0])
    x, zx = P['fold']
    d = YY - top
    edge = x - zx * (d + 1.3 * np.sin(d * .9))
    s = np.where(XX > edge, 6.4, 4.0) + .9 * (vn(XX + .6 * YY, YY, 3, 52) - .5) - .07 * d
    s = np.where((XX > edge + 5 + .5 * d) & (XX < edge + 7 + .9 * d), 5.0, s)
    im[on] = colours('tx_haze', whole(s))[on]


# ---- the desert floor

BUSHES = {
    'a': ['..baa.',
          '.cbbba',
          'ccbbab',
          'dccbbc',
          '.dd.dc'],
    'b': ['.ba...',
          'cbbab.',
          'dccbba',
          '.ddcc.'],
    'c': ['..a.',
          'cbba',
          'dcbb',
          '.dc.'],
}
LEAF = {'a': ('tx_guadalupe_scrub', 7.0), 'b': ('tx_guadalupe_scrub', 4.8), 'c': ('tx_guadalupe_scrub', 3.2),
        'd': ('tx_guadalupe_scrub', 1.8)}


def bush(T, kind, x, y):
    """One low creosote or mesquite bush, its foot on row y, with a long shadow away from the sun."""
    rows = BUSHES[kind]
    w = len(rows[0])
    for i in range(int(w * 1.6)):
        T.dot(x + 1 - i, y, 'tx_guadalupe_grass', 3.4)
        if i > 1 and i < w:
            T.dot(x + 1 - i, y - 1, 'tx_guadalupe_grass', 4.2)
    T.sprite(rows, x, y, LEAF)


def desert(T, P):
    """A far belt of scrub in the haze, then pale gold grass in tilted, ragged layers that open toward us."""
    edge = line(P['plain'], XX) + .8 * (vn(XX, 0 * XX, 5, 21) - .5)
    on = YY >= np.round(edge)
    t = np.clip((YY - edge) / (63 - edge), 0, 1)
    roll = YY + .09 * (XX - 32) + 2.2 * (vn(XX, YY, 14, 22) - .5)
    s = 6.4 + 2.4 * (vn(XX / (7 + 7 * t), roll / (1.1 + 1.2 * t), 1.6, 23) - .5) - 1.6 * ease((t - .6) / .4)
    T.put(on, 'tx_guadalupe_grass', whole(s))
    belt = on & (YY < np.round(edge) + 1 + (vn(XX, 0 * XX, 2.4, 26) > .55)) & (vn(XX, 0 * XX, 6, 27) > .22)
    T.put(belt, 'tx_guadalupe_scrub', whole(3.0 + 2.4 * vn(XX, YY, 2, 25)))
    rnd = np.random.RandomState(9)
    for _ in range(P['blades']):                                              # standing grass: short pale blades
        x, y = rnd.randint(0, N), int(64 - (60 - float(edge.max())) * rnd.rand() ** 1.3)
        tone = 7.6 if rnd.rand() < .6 else 4.4
        for j in range(1 + (y > 54) + (y > 59)):
            T.dot(x + (j == 2), y - j, 'tx_guadalupe_grass', tone)
    for b in P['bushes']:
        bush(T, *b)


# ---- yuccas in bloom

BLOOM = {'w': ('tx_limestone', 9.6), 'c': ('tx_limestone', 8.0), 'm': ('tx_limestone', 5.6), 'd': ('tx_limestone', 3.6),
         'g': ('tx_guadalupe_yucca', 6.2), 's': ('tx_guadalupe_yucca', 3.4)}
PLUMES = {
    'tall': ['....w....',
             '....c....',
             '...cw....',
             '...cww...',
             '..mwcw...',
             '...cwwc..',
             '..cwwcww.',
             '.mcwcwww.',
             '..mwwwcww',
             '.cwcwwwcw',
             'mcwwcwwww',
             '.mcwwcwwc',
             '.mmwcwww.',
             '..mcwwcw.',
             '..dmcwc..',
             '...dmcw..',
             '...dm....',
             '....sg...',
             '....sg...',
             '....sg...',
             '....sg...'],
    'mid': ['...w..',
            '...c..',
            '..cw..',
            '..mww.',
            '.ccwc.',
            '.mwwwc',
            'cwcwww',
            'mcwwcw',
            '.mcwww',
            '.dmwcw',
            '..dcw.',
            '..dm..',
            '..sg..',
            '..sg..',
            '..sg..',
            '..sg..'],
}


def yucca(T, x, y, r, plume, dx, seed=0, n=15):
    """A soaptree yucca: thin leaves from one heart at (x, y), the far ones dark, the near ones bright on the sun's
    side, and one plume standing in it, its foot dx from the heart."""
    if plume:
        rows = PLUMES[plume]
        T.sprite(rows, x + dx - len(rows[0]) // 2, int(y - .35 * r), BLOOM)
    leaves = []
    for i in range(n):
        a = math.pi * (i + .5 * float(_hash(i, 1, seed))) / (n - .5)
        long = r * (.82 + .3 * float(_hash(i, 2, seed))) * (1 - .12 * abs(math.cos(a)))
        leaves.append((i % 3, a, long))
    for rank, a, long in sorted(leaves):
        c, s = math.cos(a), math.sin(a)
        for j in range(int(long * 2) + 1):
            d = j / 2
            px, py = x + c * d, y - s * d + .035 * d * d * abs(c)
            tone = (2.0, 4.6, 7.0)[rank] + 1.2 * c * (1 if c > 0 else .8) - 1.3 * (d < .25 * r)
            T.dot(px, py, 'tx_guadalupe_yucca', whole(tone))


# ---- mule deer: small, whole, seen from the side; drawn heading left

DEER = {'b': '#7C6258', 'B': '#94786A', 'd': '#58444C', 'l': '#5C4850', 'L': '#74605C', 'e': '#4A3844', 'E': '#A88C7C',
        'm': '#CDB49C', 'k': '#241A2C', 'w': '#FFF4E0'}
NEARBY = {
    'listen': ['.e..e.....',
               '.eeEe.....',
               '..bbb.....',
               '.mkbb.....',
               '.km.b.....',
               '...bbBBBB.',
               '...bbbbbbw',
               '...bbbbbbw',
               '...mbbbbd.',
               '...l.L.lL.',
               '...l.L.l.L',
               '...l.L.l.L'],
    'stand': ['.e..e.....',
              '.eEee.....',
              '.bbbb.....',
              'mbkbb.....',
              'km.bbBBBB.',
              '...bbbbbbw',
              '...bbbbbbw',
              '...mbbbbd.',
              '...l.L.lL.',
              '...l.L.l.L',
              '...l.L.l.L'],
    'walk1': ['.e..e.....',
              '.eEee.....',
              '.bbbb.....',
              'mbkbb.....',
              'km.bbBBBB.',
              '...bbbbbbw',
              '...bbbbbbw',
              '...mbbbbd.',
              '...lL..Ll.',
              '..l..L.L.l',
              '..l..LL..l'],
    'walk2': ['.e..e.....',
              '.eEee.....',
              '.bbbb.....',
              'mbkbb.....',
              'km.bbBBBB.',
              '...bbbbbbw',
              '...bbbbbbw',
              '...mbbbbd.',
              '...lL..lL.',
              '...Ll..lL.',
              '...L.l..lL'],
    'lower': ['..e..e....',
              '..eEe.....',
              '.bbbbBBBB.',
              'mbkbbbbbbw',
              'kmbbbbbbbw',
              '....bbbbd.',
              '....l.LlL.',
              '....l.Ll.L',
              '....l.Ll.L'],
    'graze': ['.....BBBB.',
              '...bbbbbbw',
              'e.bbbbbbbw',
              '.ebbmbbbd.',
              '.bkbl.LlL.',
              '.bb.l.Ll.L',
              'km..l.Ll.L'],
    'turn': ['.e..e...',
             '.eEee...',
             '.bbbb...',
             'mbkbb...',
             'km.bbBB.',
             '...bbbww',
             '...bbbww',
             '...mbbd.',
             '...lLlL.',
             '...lLlL.',
             '...l.lL.'],
}
FAR = {
    'graze': ['...BBB.',
              '.bbbbbw',
              'ebbbbd.',
              'bb.l.l.',
              'm..l.l.'],
    'stand': ['e.e....',
              '.be....',
              'mbbb...',
              '.bbBBB.',
              '..bbbbw',
              '..bbbd.',
              '..l..l.',
              '..l..l.'],
}


def deer(im, rows, x, foot, right=False):
    """Lay a hand-drawn pose with its last row on `foot`; x is the column of its breast end. Mirrored, never turned."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in DEER:
                px, py = x + (w - 1 - i if right else i), foot - len(rows) + 1 + j
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(DEER[ch])


# pose by pose: (drawing, columns from where it begins, heading right)
def walk(start, steps, way, right):
    return [('walk1' if i % 2 == 0 else 'walk2', start + way * (i + 1), right) for i in range(steps)]


FIRST = ([('stand', 0, False)] * 4 + walk(0, 6, -1, False) + [('stand', -6, False)] + [('listen', -6, False)] * 6
         + [('lower', -6, False)] + [('graze', -6, False)] * 3 + [('lower', -6, False), ('turn', -5, True)]
         + walk(-6, 6, 1, True) + [('turn', 1, False)] + [('stand', 0, False)] * 2)
SECOND = ([('graze', 0, False)] * 7 + [('lower', 0, False)] + walk(0, 4, -1, False) + [('stand', -4, False)]
          + [('lower', -4, False)] + [('graze', -4, False)] * 7 + [('lower', -4, False), ('turn', -3, True)]
          + walk(-4, 4, 1, True) + [('turn', 1, False), ('lower', 0, False)] + [('graze', 0, False)] * 3)
THIRD = ['graze'] * 13 + ['stand'] * 7 + ['graze'] * 12
assert len(FIRST) == len(SECOND) == len(THIRD) == BEATS


def herd(im, P, p):
    (ax, ay), (bx, by), (cx, cy, cr) = P['deer']
    deer(im, FAR[THIRD[p]], cx, cy, cr)
    for (x, y), (pose, dx, right) in (((bx, by), SECOND[p]), ((ax, ay), FIRST[p])):
        for i in range(1, 11):                                 # a long soft shadow away from the sun
            sx = x + dx + 5 - i
            if 0 <= sx < N and y + 1 < N:
                im[y + 1, sx] = im[y + 1, sx] * .55 + arr(ramp('tx_grass', 2.4)) * .45
        deer(im, NEARBY[pose], x + dx, y, right)


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, .4), (8, 1.4), (16, 2.8), (23, 4.2), (30, 5.4), (36, 6)],
        prow=(13, 7, 1.0, 1.0), far=33,
        shoulder=[(0, 34), (6, 31), (12, 26), (16, 24), (30, 25), (44, 23), (54, 23.4), (63, 24.4)], deep=20,
        peak=[(38, 24), (43, 20), (47, 18.4), (50, 15.6), (53, 13.4), (55, 13), (57, 14.6), (60, 16.6), (63, 19)], fold=(54, -.5),
        plain=[(0, 43), (18, 42.4), (40, 43), (63, 42)], blades=40,
        bushes=[('c', 27, 46), ('b', 18, 63), ('a', 43, 63)],
        yuccas=[(57, 56, 7, 'mid', 0, 5), (8, 62, 9, 'tall', 1, 2)],
        deer=[(30, 59), (42, 56), (14, 52, True)],
    ),
    False: dict(
        sky=[(0, .5), (12, 1.8), (24, 3.4), (30, 4.8), (36, 5.7), (42, 6.2)],
        prow=(14, 28, .86, .62), far=44,
        shoulder=[(0, 46), (6, 44), (12, 40.6), (16, 39), (30, 39.6), (42, 38.2), (54, 38.6), (63, 39.4)], deep=12,
        peak=[(38, 37), (43, 35), (47, 33), (50, 31), (52, 30.6), (55, 32), (59, 34), (63, 36)], fold=(51, -.5),
        plain=[(0, 49.4), (18, 49), (40, 49.6), (63, 48.6)], blades=24,
        bushes=[('b', 15, 64), ('c', 53, 64)],
        yuccas=[(58, 60, 6, 'mid', 0, 5), (6, 64, 7, 'mid', 0, 2)],
        deer=[(29, 62), (42, 60), (13, 58, True)],
    ),
}
_STILL = {}


def sky(stops):
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    im[:] = colours('tx_sky', whole(s, 4))
    return im


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P['sky'])
        peak(im, P)
        T = Tones()
        slopes(T, P)
        prow(T, P)
        ground = Tones()
        desert(ground, P)
        plants = Tones()
        for x, y, r, plume, dx, seed in P['yuccas']:
            yucca(plants, x, y, r, plume, dx, seed)
        _STILL[art] = im, T, ground, plants
    return _STILL[art]


def glow(p):
    """How far the sunrise has deepened at pose p, 0..1: up once and back once a loop."""
    return .5 - .5 * math.cos(2 * math.pi * p / BEATS)


def frame_at(p, art):
    P = PLAN[art]
    back, T, ground, plants = still(art)
    im = back.copy()
    n = np.clip(model(P)[1] / 36, 0, 1)                                       # it reaches the lower slopes last
    lift = np.clip(1.9 * glow(p) - .9 * n - .45 * vn(XX, YY, 5, 61), 0, 1.25)
    T.lay(im, lift * (T.step > 4.2))
    edge = line(P['plain'], XX)
    haze = .62 * np.exp(-((YY - edge + 1.5) / (2.6 if art else 1.8)) ** 2) * (T.step >= 0)
    haze *= .75 + .5 * vn(XX + .5 * YY, 3 * YY, 9, 41)
    haze = whole(np.clip(haze, 0, .8), 6)[..., None]
    im = im * (1 - haze) + colours('tx_haze', 6.0 + 0 * XX) * haze
    ground.lay(im)
    herd(im, P, p)
    plants.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'sunrise')


if __name__ == '__main__':
    skies = {'sunrise': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'])[0:28, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
