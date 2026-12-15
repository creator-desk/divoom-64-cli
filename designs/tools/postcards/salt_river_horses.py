"""salt-river-horses: Salt River Horses, in the Arizona series.

The picture. Golden hour on the Salt River below the Goldfield cliffs. The river is broad and shallow and lies across
the whole foreground, glowing gold where the low sun strikes it and blue-violet toward the sides. Tall red cliffs
stand behind it, orange where their buttresses face the sun and violet-brown where they turn away. Along the far bank
grow cottonwoods in bright spring green, and a few small saguaros of unlike shapes stand on the stony slope. The sun is
low behind the left edge of the picture, so every back, crest and crown has a gold rim.

Something alive. A small band of wild horses wades across in two files: a dark brown and a grey farther off, a bay, a
chestnut mare and her foal nearer to us. They wade to the left in clean steps of whole pixels, their legs under water
from the knee. The chestnut stops in the gold light with her head lowered toward the water and then follows; the foal
stands and looks while the band goes on, then hurries after its mother. Small gold splashes jump at their feet and
leave a flat ring. A thin ripple crosses each leg at the waterline, with a faint broken mirror under it. The river's
light lies in short broken bars, on every second row only, that slide slowly with the current. The cottonwood leaves
shimmer.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the whole band in the river, heads up. Each horse
travels LAP columns a loop, out at the left edge and in again at the right, so all are back in their places as the
loop ends. The horses are fixed hand-drawn sprites, never turned or scaled.

The face. The clock and the date sit on still deep-blue sky (the series' az_sky and TEXT). Above row 28 the cottonwood
keeps to x 0-9 and the cliff to x 55-63, and nothing changes at x 10-54. The art version raises the cliffs to fill
the sky's place and gives the river half the panel.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'salt-river-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Salt River Horses", "category": "nature",
        "description": "Wild horses wade the Salt River at golden hour, past cottonwoods, saguaros and tall red "
                       "cliffs, the water splashing gold. #arizona #horses #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' own ramps, as in superbloom_saguaro.py
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    'az_rock': pk.make_ramp(['#321634', '#5C2440', '#8E3640', '#BE5040', '#E07448', '#F69E62', '#FFCE92']),
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    'az_cactus': pk.make_ramp(['#0C2230', '#143840', '#1E5048', '#34704E', '#629450', '#A8B85C', '#F2DE8C']),
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    # the river at golden hour: the sky's blue-violet in the troughs, mauve, copper, gold, the sun's own glare
    'az_salt_river': pk.make_ramp(['#1C3A7C', '#3E5098', '#80608E', '#C87858', '#F0A242', '#FCCB68', '#FFEDB0']),
    # cottonwood leaves in spring with the sun coming through them
    'az_salt_leaf': pk.make_ramp(['#10303A', '#1C4C3E', '#2E7040', '#54983E', '#8CC044', '#C4DC5C', '#F6F0A0']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    if art:
        return [(0, ramp('az_sky', 0.9)), (5, ramp('az_sky', 1.8)), (10, ramp('az_sky', 3.6)),
                (14, ramp('az_sky', 6.2)), (18, ramp('az_sky', 8.0)), (63, ramp('az_sky', 9.0))]
    return [(0, ramp('az_sky', 1.0)), (10, ramp('az_sky', 1.5)), (19, ramp('az_sky', 2.1)), (25, ramp('az_sky', 2.8)),
            (27, ramp('az_sky', 5.0)), (29, ramp('az_sky', 7.6)), (31, ramp('az_sky', 8.6)),
            (63, ramp('az_sky', 9.0))]


# ---- noise and arrays

def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)
MATS = ['az_rock', 'az_sand', 'az_cactus', 'az_scrub', 'az_salt_leaf']
ROCK, SAND, CACTUS, SCRUB, LEAF = range(5)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)
HAZE = '#D88C7C'


class Picture:
    """The land as materials: each pixel a ramp, a step on it, how much the breeze moves its light, and how much haze
    lies over it. `on` marks the pixels painted at all (the rest is sky)."""

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step = np.zeros((N, N))
        self.leaf = np.zeros((N, N))
        self.haze = np.zeros((N, N))
        self.on = np.zeros((N, N), bool)

    def put(self, x, y, mat, step, leaf=0.0, haze=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.mat[y, x], self.step[y, x], self.leaf[y, x] = mat, step, leaf
            self.haze[y, x], self.on[y, x] = haze, True

    def render(self, sky, shimmer):
        s = np.clip(self.step + self.leaf * shimmer, 0, 9.9999)
        i = np.floor(s).astype(int)
        t = (s - i)[..., None]
        c = _TABLE[self.mat, i] * (1 - t) + _TABLE[self.mat, i + 1] * t
        c = c + (arr(HAZE) - c) * self.haze[..., None]
        return np.where(self.on[..., None], c, sky)


# ---- the cliffs

# skyline: (x, row) corners; edges: where each buttress begins; foot of the cliffs, where the stony slope starts
CLIFFS = {
    True: dict(sky=[(-4, 17), (3, 16), (6, 12), (10, 11), (13, 8.4), (18, 7.6), (22, 9), (25, 15), (29, 18), (33, 18),
                    (36, 13), (39, 11), (42, 6), (47, 4), (55, 3), (59, 5), (62, 9), (68, 10)],
               edges=[-9, 4, 12, 21, 27, 35, 41, 49, 57, 70], foot=26),
    False: dict(sky=[(-4, 28), (4, 28), (12, 30.4), (18, 29), (24, 30), (30, 32), (36, 31.4), (41, 29), (48, 28.4),
                     (54, 28), (55, 24), (56, 18), (58, 15), (61, 13), (68, 13)],
                edges=[-9, 3, 13, 22, 31, 40, 48, 55, 61, 72], foot=35),
}


def cliffs(P, art):
    """Red buttresses side by side, each with a face turned to the sun, a middle and a side in shade, crossed by a
    few broken ledges."""
    c = CLIFFS[art]
    sx, sy = [p[0] for p in c['sky']], [p[1] for p in c['sky']]
    for x in range(N):
        top = float(np.interp(x, sx, sy)) + 1.4 * (float(vn(x, 2, 2.3, 4)) - 0.5)
        for y in range(int(round(top)), 46):
            d = y - top
            xw = x + 3.0 * (float(vn(x, y, 5.0, 7)) - 0.5) - 0.10 * d
            i = max(j for j, e in enumerate(c['edges']) if e <= max(xw, -9))
            a, b = c['edges'][i], c['edges'][min(i + 1, len(c['edges']) - 1)]
            u = (xw - a) / max(1, b - a)
            s = 7.0 if u < 0.30 else 5.0 if u < 0.62 else 2.8
            s += 1.6 * (float(vn(x * 0.45, y, 1.7, 9)) - 0.5) + 1.2 * (float(vn(x, y * 0.4, 1.8, 10)) - 0.5)
            if float(vn(x * 0.35 + 9 * i, y, 2.6, 12)) > 0.76:
                s -= 1.5                                       # a ledge's shade
            if d < 1:
                s = 8.8 if u < 0.62 else 5.6                   # the sun along the crest
            P.put(x, y, ROCK, max(2.2, s), haze=0.10 + 0.18 * smoothstep((y - c['foot'] + 8) / 10.0))


# ---- the far bank

BANK = {True: 33.0, False: 40.0}


def water_row(art, x):
    """The first row of water at column x: the far bank wanders a little and falls toward the right."""
    return BANK[art] + 0.9 * math.sin(x / 9.0 + 0.6) + 0.02 * (x - 32) + 0.5 * math.sin(x / 3.1)


def bank(P, art):
    """The stony slope under the cliffs, patched with sage, and a thin sandy shore."""
    foot = CLIFFS[art]['foot']
    for x in range(N):
        w = int(round(water_row(art, x)))
        t = foot + 1.6 * math.sin(x / 7.0 + 2) + 1.6 * (float(vn(x, 5, 3.5, 21)) - 0.5) - (1.5 if x > 40 else 0)
        for y in range(int(round(t)), w):
            g = float(vn(x, y * 1.6, 2.6, 23))
            if y == w - 1:
                P.put(x, y, SAND, 6.6 if float(vn(x, 1, 4, 3)) > 0.4 else 4.4)
            elif g > 0.46:
                P.put(x, y, SCRUB, 3.0 + 5.0 * (g - 0.46) + (1.6 if y - t < 1 else 0))
            else:
                P.put(x, y, SAND, 3.6 + 2.6 * g, haze=0.1)


# cottonwoods: (trunk column, trunk foot above the water, [(x, row, radius) of each billow, back to front])
TREES = {
    True: [(58, 1, [(54, 25, 3.0), (62, 22, 4.0), (58, 21, 3.6), (56, 26, 3.0), (61, 27, 3.6), (65, 26, 3)]),
           (22, 1, [(26, 25, 3.0), (19, 25, 3.0), (22, 23, 3.4), (24, 27, 2.8), (20, 28, 2.6)]),
           (7, 1, [(13, 22, 3.6), (0, 18, 4.6), (7, 14, 4.6), (2, 23, 4.4), (11, 18, 4.4), (6, 20, 4.6), (13, 26, 3.0),
                   (4, 27, 3.8), (9, 26, 3.6)])],
    False: [(59, 1, [(56, 34, 2.6), (62, 31, 3.4), (59, 33, 3.0), (64, 35, 3.0)]),
            (19, 1, [(22, 33.4, 2.8), (15, 34, 2.6), (18, 32, 3.0), (20, 35, 2.4), (16, 36, 2.2)]),
            (4, 1, [(0, 21, 6.0), (5, 21, 3.8), (7, 26, 3.2), (2, 27, 5.0), (8, 31, 3.0), (0, 32, 5.0), (6, 33, 4.0),
                    (10, 35, 2.8), (3, 36, 3.6)])],
}


def fill_gaps(P):
    """Close single holes in the crowns, where a speck of cliff or sky would show through."""
    for y in range(1, N - 1):
        for x in range(N):
            near = [(x, y - 1), (x, y + 1), (max(0, x - 1), y), (min(N - 1, x + 1), y)]
            if P.mat[y, x] != LEAF and sum(P.mat[b, a] == LEAF for a, b in near) >= 3:
                P.put(x, y, LEAF, 2.4, 1.0)


def cottonwoods(P, art):
    """Round billows of leaves over a dark crown, each lit from the upper left, on short pale forked trunks."""
    for n, (tx, up, blobs) in enumerate(TREES[art]):
        foot = int(round(water_row(art, min(63, tx)))) - up
        top = int(max(b[1] for b in blobs))
        for y in range(top, foot + 1):
            lean = int(round((foot - y) * 0.25))
            P.put(tx - lean, y, SAND, 5.6)
            P.put(tx + 1 - lean, y, SAND, 1.6)
            if foot - y > 2:
                P.put(tx + 1 + (foot - y) // 2, y, SAND, 3.0)
        for m, (cx, cy, r) in enumerate(blobs):
            for y in range(int(cy - r - 1), int(cy + r + 2)):
                for x in range(int(cx - r - 1), int(cx + r + 2)):
                    dx, dy = (x + 0.5 - cx) / r, (y + 0.5 - cy) / (r * 0.9)
                    d = math.hypot(dx, dy) + 0.5 * (float(vn(x, y, 1.6, 31 + m + 9 * n)) - 0.5)
                    if d > 1 or not (art or y >= 28 or x <= 9 or x >= 55) or y >= foot:
                        continue
                    s = 4.4 - 2.1 * dx - 2.5 * dy + 1.8 * (float(vn(x, y, 1.5, 40 + m)) - 0.5)
                    P.put(x, y, LEAF, min(9.4, max(1.2, s)), 1.0)


# small saguaros, drawn by hand: g gold edge, l lit green, m middle, d shade
SAGUARO = {
    'two': ['..lm..', '..gd..', '..gd.l', 'l.gd.d', 'g.gdmd', 'gmgdd.', '.mgd..', '..gd..', '..gd..', '..gd..'],
    'one': ['.lm..', '.gd..', '.gd.l', '.gdmd', '.gdd.', '.gd..', '.gd..'],
    'club': ['lm', 'gd', 'gd', 'gd', 'gd'],
    'low': ['..l', 'l.g', 'gmg', '..g', '..d'],
}
LEG = {'g': 8.8, 'l': 7.4, 'm': 4.6, 'd': 2.2}
CACTI = {True: [('two', 44, 30), ('club', 38, 30), ('one', 31, 31)],
         False: [('two', 46, 38), ('club', 39, 37), ('one', 28, 38)]}


def saguaros(P, art):
    for name, x, foot in CACTI[art]:
        rows = SAGUARO[name]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in LEG:
                    P.put(x + i, foot - len(rows) + 1 + j, CACTUS, LEG[ch])


# ---- the river

SUN_X = 24.0
MIRROR = np.array([0.88, 0.66, 0.80])          # what the river takes from a colour it mirrors
LEAVES = np.array([0.90, 0.72, 1.45])


def river_still(im, art):
    """The water without its moving bars: the sun's gold widening toward us from the left of the middle, bronze and
    plum at the sides, and under the bank a soft mirror of the cliffs and trees."""
    out = im.copy()
    for x in range(N):
        w = int(round(water_row(art, x)))
        for y in range(w, N):
            v = (y - w) / (N - w)
            half = 15 + 13 * v
            glow = math.exp(-((x - SUN_X - 6 * v) / half) ** 2)
            s = 1.5 + 4.8 * glow - 1.0 * smoothstep((v - 0.7) / 0.3)
            s += 1.1 * (float(vn(x * 0.35, y, 1.5, 51)) - 0.5)
            c = arr(ramp('az_salt_river', s))
            # the mirror: shortened, softened, drawn toward the water's own colour
            j = y - w
            sy = w - 2 - 1.5 * j
            m = np.mean([im[max(0, int(sy) + a), min(63, max(0, x + b))] for a in (0, 1) for b in (-1, 0, 1)],
                        axis=0)
            m = m * MIRROR
            if m[1] > m[0] * 0.8:                                    # leaves: a cool shade on the water, never khaki
                m = m * LEAVES
                c = arr(ramp('az_salt_river', s - 1.8 * (1 - smoothstep(j / (17.0 if art else 11.0)))))
            k = 0.72 * (1 - smoothstep(j / (17.0 if art else 11.0)))
            if j % 2:
                k *= 0.72                                      # the ripples break it
            out[y, x] = c + (m - c) * k
        out[w, x] = out[w, x] + (arr(ramp('az_salt_river', 1.2)) - out[w, x]) * 0.45    # the bank's own shade
    return out


def make_bars(art):
    """The river's light in broken bars: on every second row only, so that no bar touches another above or below.
    Each slides a few pixels with the current while it comes up and goes, once a loop, at its own time."""
    rnd = np.random.RandomState(5)
    out = []
    for y in range(int(BANK[art]) + 4, N, 2):
        v = (y - BANK[art]) / (N - BANK[art])
        x = rnd.uniform(-6, 0)
        while x < N:
            ln = int(round(rnd.uniform(2.5, 4.5) + 4 * v))
            near = math.exp(-((x + ln / 2 - SUN_X - 6 * v) / (16 + 13 * v)) ** 2)
            if rnd.rand() < 0.60 + 0.3 * near:
                # bright where the sun lies, dark troughs among them and at the sides
                lift = 2.1 if rnd.rand() < 0.30 + 0.35 * near else -1.7
                out.append((y, x, ln, rnd.rand(), lift))
            x += ln + rnd.uniform(2.5, 7)
    return out


SLIDE = 5


def bars(im, art, p):
    step = np.zeros((N, N))
    for y, x0, ln, ph, lift in BARS[art]:
        u = (p / BEATS + ph) % 1.0
        a = smoothstep(min(u, 1 - u) * 4)
        x = int(round(x0 + SLIDE * u))
        for i in range(ln):
            e = 0.5 if i in (0, ln - 1) else 1.0
            if 0 <= x + i < N:
                step[y, x + i] += lift * a * e
    up, dn = arr(ramp('az_salt_river', 9.0)), arr(ramp('az_salt_river', 1.6))
    s = np.clip(step, -2, 2.4)[..., None]
    return np.where(s > 0, im + (up - im) * s * 0.34, im + (dn - im) * -s * 0.30)


BARS = {a: make_bars(a) for a in (True, False)}


# ---- the horses

# Hand-drawn, facing left, the last row at the waterline. B coat, H head, h muzzle, e ear, m mane, t tail, D belly in
# shade, K lower leg.
BIG = {
    'walk1': ['...e............', '..HHm...........', '.HHBmm..........', 'HHHBBmm.........', 'hH..BBmm........',
              '....BBBBm.......', '....BBBBBBBBBB..', '.....BBBBBBBBBBt', '.....BBBBBBBBBBt', '.....BBDDDDBBBBt',
              '.....BK....BBB.t', '....K..K...K..Kt', '....K..K..K...K.'],
    'walk2': ['...e............', '..HHm...........', '.HHBmm..........', 'HHHBBmm.........', 'hH..BBmm........',
              '....BBBBm.......', '....BBBBBBBBBB..', '.....BBBBBBBBBBt', '.....BBBBBBBBBBt', '.....BBDDDDBBBBt',
              '.....BK....BBB.t', '.....KK.....KK.t', '......K.....K...'],
}
# the same standing body with only the neck and head brought down to the chest's height; four columns wider in front
BIG['low'] = ['....................'] * 3 + [
    '....e...............', '...HHmm.............', '..HHBBBmm...........', '.HHHBBBBBBBBBBBBBB..', '.hH...BBBBBBBBBBBBBt',
    '........BBBBBBBBBBBt', '.........BBDDDDBBBBt', '.........BK....BB.Kt', '.........K.K...K..Kt', '....................']
BIG['stand'] = BIG['walk1'][:10] + ['.....BK....BB.Kt', '.....K.K...K..Kt', '.....K.K...K..K.']
MID = {
    'walk1': ['..e..........', '.HHm.........', 'HHBBm........', 'hHBBBmm......', '...BBBmm.....', '...BBBBBBBB..',
              '....BBBBBBBBt', '....BBBBBBBBt', '....BDDDDBBBt', '....BK...BB.t', '...K..K.K..K.'],
    'walk2': ['..e..........', '.HHm.........', 'HHBBm........', 'hHBBBmm......', '...BBBmm.....', '...BBBBBBBB..',
              '....BBBBBBBBt', '....BBBBBBBBt', '....BDDDDBBBt', '....BK...BB.t', '.....K....K..'],
}
MID['stand'] = MID['walk1'][:10] + ['....K.K..K.K.']
FOAL = {
    'run1': ['..e......', '.HHm.....', 'hHBm.....', '..BBBBBt.', '..BBBBBBt', '..BDDBB..', '.K.K.K.K.', 'K..K.K..K'],
    'run2': ['..e......', '.HHm.....', 'hHBm.....', '..BBBBBt.', '..BBBBBBt', '..BDDBB..', '..KK.KK..', '...K.K...'],
    'stand': ['..e......', '.HHm.....', 'hHBm.....', '..BBBBB..', '..BBBBBBt', '..BDDBB.t', '..K.K.K..', '..K.K.K..'],
}
COAT = {
    'bay': dict(B='#7E3A22', H='#6C2E20', h='#2A1626', m='#24142A', t='#24142A', e='#3A1C28', D='#4A2028', K='#2A1628'),
    'chestnut': dict(B='#A8502A', H='#984424', h='#4A2026', m='#5E2828', t='#5E2828', e='#7A3424', D='#6C2E2A',
                     K='#6A2E2A'),
    'grey': dict(B='#74728E', H='#6A6684', h='#241E38', m='#221C36', t='#221C36', e='#221C36', D='#423C5E',
                 K='#3A3454'),
    'dark': dict(B='#4C2A2E', H='#42242C', h='#1E1224', m='#1E1226', t='#1E1226', e='#2A1628', D='#2E1A28',
                 K='#1E1226'),
    'foal': dict(B='#9A4E2C', H='#8A4226', h='#4A2428', m='#4A2428', t='#4A2428', e='#5A2A26', D='#5E2A2A',
                 K='#4A2428'),
}
LEGS = {20: 9, 16: 5, 13: 4, 9: 2}          # the column of the front legs, by the sprite's width
RIM = '#FFD080'
LAP = 81                  # how far each horse wades in a loop: out at the left edge and in again at the right


def paces(first, last, rest, pause=()):
    """Pixels moved on arriving at each pose: steps on two of every three poses from `first` to `last`, none during
    `pause`, LAP in all, spread evenly. `rest` (0-2) is which pose of the three is skipped: the horses do not all share
    one, so only part of the band moves at once."""
    steps = [p for p in range(first, last + 1) if p % 3 != rest and p not in pause]
    out = [0] * BEATS
    for i, p in enumerate(steps):
        out[p] = LAP * (i + 1) // len(steps) - LAP * i // len(steps)
    return out


LOW = range(5, 9)         # the poses the chestnut stands with her head lowered toward the water
# the bay, the dark brown and the grey wade on; the chestnut stops with her head low; the foal looks on, then hurries
BAY, DARK, GREY = paces(1, 29, 2), paces(2, 31, 0), paces(1, 29, 0)
LINGER, HURRY = paces(1, 30, 1, LOW), paces(7, 30, 1)
# far file first: (sprites, coat, left column at frame 0, waterline below the bank, paces)
BAND = {
    True: [(BIG, 'grey', 14, 13, GREY), (MID, 'dark', 41, 11, DARK),
           (BIG, 'bay', 3, 24, BAY), (BIG, 'chestnut', 28, 25, LINGER), (FOAL, 'foal', 50, 24, HURRY)],
    False: [(BIG, 'grey', 14, 11, GREY), (MID, 'dark', 41, 9, DARK),
            (BIG, 'bay', 3, 20, BAY), (BIG, 'chestnut', 28, 21, LINGER), (FOAL, 'foal', 50, 20, HURRY)],
}


def place(x0, pace, p):
    return (x0 - sum(pace[:p + 1]) + 17) % LAP - 17


def gait(pace, p):
    """(steps taken so far, wading): a horse is wading from its first step to its last, standing otherwise."""
    on = [q for q in range(BEATS) if pace[q]]
    return sum(q <= p for q in on), on[0] <= p <= on[-1]


def horse_pose(kind, pace, n, p):
    taken, wading = gait(pace, p)
    if pace is LINGER and p in LOW:
        return 'low'
    if not wading:
        return 'stand'
    two = ('run1', 'run2') if kind is FOAL else ('walk1', 'walk2')
    return two[(taken + n) % 2]


def toward(im, x, y, c, k):
    """Mix the pixel at (x, y), if it is on the panel, k of the way to colour c."""
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * k


def horses(im, art, p):
    for n, (kind, coat, x0, dy, pace) in enumerate(BAND[art]):
        foot = int(BANK[art]) + dy                     # the row where the legs meet the water
        pose = horse_pose(kind, pace, n, p)
        rows, pal = kind[pose][:-1], COAT[coat]        # the last row is under water
        w, h = len(rows[0]), len(rows)
        x = place(x0, pace, p) - (4 if w == 20 else 0)
        leg = LEGS[w]
        # its mirror, broken: short bars under the legs, then the body's, on every second row and fainter
        legs = [i for i in range(leg - 1, w) if rows[-1][i] != '.']
        for i in legs:
            toward(im, x + i, foot + 1, pal['K'], 0.34)
        for i in range(leg, w - 2):
            toward(im, x + i, foot + 3, pal['B'], 0.34)
        for i in range(leg + 1, w - 2):                # the shade under the belly
            for j in (0, 1, 2):
                toward(im, x + i, foot - j, ramp('az_salt_river', 4.2), 0.7)
        for i in range(leg - 2, w + 1):                # the waterline: a thin light ripple across each leg
            near = min(abs(i - q) for q in legs)
            if near < 2:
                toward(im, x + i, foot, '#FFD88C', 0.5 if near == 0 else 0.35)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == '.' or not (0 <= x + i < N and 0 <= foot - h + j < N):
                    continue
                c = arr(pal[ch])
                above = j == 0 or rows[j - 1][i] == '.'
                front = i == 0 or row[i - 1] == '.'
                if above and ch in 'BHmt' and j < h - 3:     # the low sun along the back, crest and brow
                    c = c + (arr(RIM) - c) * (0.72 if ch == 'B' else 0.45 if ch == 'H' else 0.16)
                elif front and ch in 'BH' and j < h - 2:
                    c = c + (arr(RIM) - c) * 0.07
                im[foot - h + j, x + i] = c
        if pose != 'low':
            splash(im, pace, p, x, leg, foot)


def splash(im, pace, p, x, leg, foot):
    """Gold drops at the leading foot on every second step, and a flat ring there while the horse pauses."""
    taken, wading = gait(pace, p)
    if not wading or taken % 2:
        return
    if pace[p]:
        for dx, dy, k in ((-2, 0, 0.9), (-3, -1, 0.8), (-1, -2, 0.6)):
            toward(im, x + leg + dx, foot + dy, '#FFF4C4', k)
    else:
        for dx in range(-3, 2):
            toward(im, x + leg + dx, foot + 1, '#FFF4C4', 0.55 if abs(dx + 1) < 2 else 0.3)


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        P = Picture()
        cliffs(P, art)
        bank(P, art)
        saguaros(P, art)
        cottonwoods(P, art)
        fill_gaps(P)
        _STILL[art] = (sky, P, river_still(P.render(sky, np.zeros((N, N))), art),
                       np.array([[y >= int(round(water_row(art, x))) for x in range(N)] for y in range(N)]))
    return _STILL[art]


def shimmer(p):
    """Cottonwood leaves turning in a light air: each small clump brightens and dims once a loop, in its own time."""
    ph = vn(XX, YY, 2.4, 71) * 1.3 + XX / 40.0
    return 0.7 * (np.sin(2 * math.pi * (p / BEATS + ph)) - np.sin(2 * math.pi * ph))


def frame_at(p, art):
    sky, P, river, wet = still(art)
    land = P.render(sky, shimmer(p))
    water = bars(river, art, p)
    im = np.where(wet[..., None], water, land)
    horses(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'golden hour': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
