"""bluegrass-foals: Bluegrass Morning, the opener of the Kentucky series.

The picture. Sunrise over a bluegrass farm early in May. Big soft hills of deep blue-green grass, one behind the other, each with
a thin gold rim toward the sun, which has just cleared the far ridge on the right. Dark four-plank fences are the design: one
run comes in large from the right, sweeps up the middle hill and goes small toward a great round tree on its crest, and a second
follows the crest of the far hill. White-gold mist lies in the hollows between the hills, and the fences run through it.

Something alive. In the near meadow a dark bay mare stands with her light chestnut foal against her side, and a chestnut
mare with a pale mane grazes, her dark foal in front of her.

The story, once a loop (48 frames at 200 ms). Frame 0: all is quiet. The dark foal puts its nose down to its own shadow, jumps back
with its forelegs braced, kicks, and bounds off behind its mother. It comes out beyond her, turns, kicks again and bounds
back in front of her. She has raised her head to watch; the two touch noses, and she goes back to the grass. Meanwhile the
mist thins as the sun warms it, and gathers again.

The face. The scene is drawn again with lower hills and smaller horses; the clock and the date sit on open sky, and
nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text, day: TEXT, an oak-brown clock and a deep blue date, dark on pale. Every pixel behind the text and within 2 px of it
has relative luminance TEXT_MIN_LUMA or more; SAFE gives the lowest step of each ramp that does.
Text, dark scenes: TEXT_DARK, a silver-mint clock and a gold date, light on dark. Every such pixel has relative luminance
TEXT_DARK_MAX_LUMA or less; SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the right (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay);
- sky (stops of ky_sky, a warm place, thin lit clouds), sun_disc, ridge (one hazy far ridge);
- hill (a big soft swell of bluegrass with a gold rim and broad folds), tree (a great round tree, sun on its right);
- fence (dark planks in level panels that step at the posts) and mist (a bank in a hollow that thins and gathers);
- MARE, FOAL (art size), SMALL, TINY (face size), COAT and horse: hand-drawn poses, standing, grazing, bounding, kicking;
- curve, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bluegrass-foals'
FRAMES, SPEED = 48, 200
META = {"title": "Bluegrass Morning", "category": "nature",
        "description": "Two mares and their new foals on a Kentucky bluegrass farm at sunrise, with dark plank fences over the "
                       "hills and mist in the hollows. #kentucky #horses #pixelart"}
# the series' day pair, dark on pale: an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')
# the series' pair for dusk, night and indoor scenes, light on dark: a silver-mint clock and a gold date
TEXT_DARK = ('#E2F6E2', '#FFD45E')
# the luminance allowed behind each pair for 4.5:1, set by its date
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.295, 0.114
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK (None: no step is)
SAFE = {'ky_sky': 1.3, 'ky_dusk': 6.4, 'ky_grass': 6.5, 'ky_leaf': 5.8, 'ky_hill': 4.4, 'ky_stone': 5.1, 'ky_water': 5.9,
        'ky_mist': 2.7, 'ky_oak': 7.2, 'ky_lamp': 5.0, 'ky_rose': 5.6, 'ky_ragwort': 3.9}
SAFE_DARK = {'ky_sky': None, 'ky_dusk': 3.5, 'ky_grass': 3.6, 'ky_leaf': 3.0, 'ky_hill': 1.3, 'ky_stone': 2.5, 'ky_water': 3.3,
             'ky_mist': 0.3, 'ky_oak': 4.9, 'ky_lamp': 2.8, 'ky_rose': 3.1, 'ky_ragwort': 1.6}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and soft day sky: clear blue (0-2), lilac-blue (3-4), rose and peach (5-7), gold (8), sun (9-10)
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    # evening and night sky: blue night (0-2), slate violet (3-4), plum-rose (5), copper (6-7), gold (8-10)
    'ky_dusk': pk.make_ramp(['#0C1C44', '#1C3C74', '#4A5A9C', '#96688E', '#DC8460', '#FDB850', '#FFE9A4']),
    # bluegrass: blue shade (0-2), blue-green (3-5), fresh green (6-7), low sun on it (8-10)
    'ky_grass': pk.make_ramp(['#082A3C', '#0E4A54', '#1C7264', '#3E9C6C', '#8CC676', '#EEF0A4']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # limestone and sandstone: violet shade (0-2), warm grey (3-5), buff (6-8), sunlit (9-10)
    'ky_stone': pk.make_ramp(['#2C2844', '#56506A', '#887C82', '#B8A48E', '#E2CCA0', '#FBEEC8']),
    # river, lake: deep (0-2), blue-green (3-5), pale (6-8), shine (9-10)
    'ky_water': pk.make_ramp(['#0A2440', '#164868', '#2C7488', '#5CA4A4', '#A4D0BC', '#F2F0D0']),
    # mist, silver, frost: blue shade (0-3), silver (4-6), white-gold (7-10)
    'ky_mist': pk.make_ramp(['#44587C', '#7488A8', '#A2B4C8', '#CCD4D6', '#F0E6D0', '#FFF8E2']),
    # barrels, dark timber, fences, horses: near black (0-1), dark oak (2-4), amber wood (5-7), honey (8-10)
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    # lamp and fire light: maroon (0-2), ember (3-5), amber (6-7), gold to cream (8-10)
    'ky_lamp': pk.make_ramp(['#3A1420', '#80301E', '#C8601C', '#F59A2A', '#FFCC60', '#FFF1BC']),
    # hats, roses, ribbons: plum (0-2), rose red (3-5), pink (6-7), blush (8-10)
    'ky_rose': pk.make_ramp(['#40103C', '#861C50', '#CC3A64', '#F07888', '#FCB8B4', '#FFEAE0']),
    # ragwort and other yellow flowers, gold: olive (0-2), old gold (3-5), yellow (6-8), pale (9-10)
    'ky_ragwort': pk.make_ramp(['#3C3A14', '#74661A', '#B8941C', '#F0C428', '#FFE260', '#FFF8B8']),
})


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
SUN = (0.90, -0.44)                   # toward the sun: low on the right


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
            im[on] = colours(name, whole(s, 4 if name == 'ky_sky' else 2))[on]


# ---- sky and far ridges

def sky(T, stops, warm, clouds=()):
    """The sunrise: stops of (row, step of ky_sky); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.0 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, 'ky_sky', whole(np.clip(s, 0, 9.4), 4))


def sun_disc(T, x, y, r):
    """The sun itself, cut off below by whatever ridge is painted next."""
    d = np.hypot(XX - x, YY - y)
    T.put(d <= r, 'ky_sky', 10)


def ridge(T, line, step, rag, seed, gold=None):
    """One hazy far ridge, paler toward its foot; rag: the depth of its rounded tree crowns; gold: the sun's column, where
    its crest is warmest."""
    top = np.round(curve(line, XX) - rag * np.abs(np.sin(XX / 2.7 + 2.6 * vn(XX, 0 * XX, 6, seed))))
    d = YY - top
    s = step + 0.35 * np.clip(d, 0, 8)
    if gold is not None:
        s = s + 1.6 * np.exp(-((XX - gold) / 15) ** 2)
    T.put(d >= 0, 'ky_hill', whole(s, 2))


# ---- hills, tree, fence, mist

def hill(T, H, seed):
    """One big soft swell of bluegrass. H: its skyline (line), the light along it (light: column, step), how far the light
    falls (fall) within how many rows (deep), the lean and width of its broad folds (lean, roll), the fine upright grass (grass)."""
    top = np.round(curve(H['line'], XX))
    on = YY >= top
    d = YY - top
    lean = XX + H['lean'] * d
    s = curve(H['light'], lean) - H['fall'] * ease(d / H['deep'])
    s = s + 0.8 * np.sin((lean + 8 * vn(XX, YY, 18, seed)) / H['roll']) * ease(d / 5)
    s = s + H['grass'] * (vn(XX + 0.3 * YY, YY * 0.36, 1.35, seed + 1) - 0.5) * ease(d / 8)
    s = s + H.get('rim', 1.6) * (d < 1)
    T.put(on, 'ky_grass', whole(np.clip(s, 1.0, 9.0), 1))
    return on


# the tree's tufts, low ones first: (right of the trunk, below the crown's middle, radius), all in crown radii
TUFTS = [(-0.60, 0.44, 0.36), (0.66, 0.42, 0.36), (0.04, 0.42, 0.40), (-0.86, 0.12, 0.32), (0.88, 0.04, 0.34), (-0.36, 0.14, 0.40),
         (0.42, 0.10, 0.42), (-0.66, -0.26, 0.34), (0.62, -0.34, 0.36), (0.02, -0.18, 0.42), (-0.28, -0.56, 0.34), (0.32, -0.62, 0.32),
         (0.00, -0.78, 0.28)]


def tree(T, cx, cy, size, foot, seed=40, low=0.8, high=8.0, pale=0.0):
    """One great round tree: a short trunk, then overlapping ragged tufts, shaded as one round form with the sun on its
    right. (cx, cy): the crown's middle; size: its radius; foot: the trunk's last row; pale: steps of haze."""
    half = max(0.6, 0.13 * size)
    for y in range(int(cy), foot + 1):
        for x in range(int(round(cx - half)), int(round(cx + half)) + 1):
            T.dot(x, y, 'ky_oak', (3.6 if x > cx + 0.3 else 1.4) + pale)
    for n, (u, v, r) in enumerate(TUFTS):
        x, y, q = cx + u * size, cy + v * size, r * size
        a = np.arctan2(YY - y, XX - x)
        d = np.hypot(XX - x, (YY - y) * 1.25) / (q * (1 + 0.55 * (vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, seed + n) - 0.5)))
        light = 0.62 * (XX - x) / q - 0.8 * (YY - y) / q
        s = 3.4 + 2.3 * u - 1.4 * v + 1.5 * light + 1.2 * (vn(XX, YY, 1.7, seed + 41 + n) - 0.5) + pale
        T.put(d <= 1, 'ky_leaf', whole(np.clip(s, low, high), 1))


def fence(T, F, ink=0.5, post=2.2):
    """A run of dark planks on posts over a hill. F: the ground line (line: column, row), the height in rows at each post
    (posts: (column, height), left to right) and the last column (end). The planks keep one height from post to post and step
    down with the ground one row at a time, all in the same column, so they stay whole. Four planks at a height of 7 or more,
    then three, two and one. The posts stand behind the planks, softer; where a plank runs straight past one, the gap above
    it stays open, so no plank and post make a cross."""
    foot = np.round(curve(F['line'], XX[0])).astype(int)
    posts = list(F['posts']) + [(F['end'], 0)]
    down = [x for x in range(1, N) if foot[x] > foot[x - 1]]
    for i in range(1, len(posts) - 1):                   # grow only where the ground steps down, so the top plank runs on level
        (x, high), past = posts[i], posts[i - 1]
        if high > past[1]:
            posts[i] = (min([q for q in down if q > past[0] + 1] or [x], key=lambda q: abs(q - x)), high)
    wood = T.index('ky_oak')
    mine = np.zeros((N, N), bool)
    for (x0, high), (x1, _) in zip(posts, posts[1:]):
        for x in range(max(0, x0), min(N, x1)):
            for i, r in enumerate(range(high, 0, -2)):
                if i < 4 and 0 <= foot[x] - r < N:
                    T.dot(x, foot[x] - r, 'ky_oak', ink + (0.8 if i == 0 and high >= 5 else 0))
                    mine[foot[x] - r, x] = True
    for x, high in posts[:-1]:
        if not 0 < x < N - 1:
            continue
        rows = [foot[x] - r for r in range(high) if 0 < foot[x] - r < N - 1 and not mine[foot[x] - r, x]]
        for y in rows:                                   # from the foot up; a plank never has the post on both sides of it
            if not (y + 2 in rows and mine[y + 1, x - 1] and mine[y + 1, x + 1]):
                T.step[y, x], T.name[y, x] = post, wood
            else:
                rows[rows.index(y)] = -9


def mist(M, p):
    """A bank of mist at pose p: how thick it is, 0..1 in fifths, and its tone as a step of ky_mist. M: its puffs, far to near
    (column, row of the middle, half width, half height), its strength, which way its thicker part drifts (drift) and a
    seed. Each puff is brightest along its crest and silver below. One long swell of thicker mist travels along the hollow
    once a loop, and the whole bank thins to the middle of the loop and gathers again."""
    u = 2 * math.pi * p / BEATS
    amount, tone = np.zeros((N, N)), np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(M['puffs']):
        wob = 1 + 0.5 * (vn(XX, 0 * XX, 4.0, M['seed'] + i) - 0.5)
        x, y = (XX - cx) / rx, (YY - cy) / (ry * wob)
        d = np.sqrt(x ** 2 + y ** 2)
        a = np.clip(1.9 * (1 - d), 0, 1) * np.where(y > 0, 1 - 0.35 * np.clip(y, 0, 1), 1)
        near = a > amount * 0.8
        tone = np.where(near, 9.2 - 1.7 * ease((y + 0.75) / 1.1), tone)
        amount = np.maximum(amount, a)
    thick = M['strength'] * (0.90 + 0.18 * math.cos(u) + 0.12 * np.cos(2 * math.pi * XX / 64 - M['drift'] * u + M['seed']))
    return whole(np.clip(amount * thick, 0, 0.92), 5), whole(tone)


def lay_mist(im, bank, warm):
    """Lay mist over a picture: silver in the shade, white-gold toward the sun. warm: (column, reach)."""
    amount, tone = bank
    c = colours('ky_mist', whole(np.clip(tone + 1.2 * np.exp(-((XX - warm[0]) / warm[1]) ** 2), 0, 9.6), 2))
    im[:] = im * (1 - amount[..., None]) + c * amount[..., None]


# ---- the horses

# Drawn by hand, facing right, hooves on the last row. B coat, L back in the light, H head, h muzzle, e ear, m mane and tail,
# D belly in shade, K near leg, F far leg, C cheek, d eye, t a foal's tuft of tail.
MARE = {
    'stand': ['..............e..',
              '............mmHH.',
              '...........mmBHHH',
              '..........mmBBHHHh',
              '..........mBBBB.hh',
              '..LLLLLLLmBBBB...',
              '.mBBBBBBBBBBBL...',
              'mmBBBBBBBBBBBL...',
              'mmBBBBBBBBBBB....',
              'mmBBDDDDDBBBB....',
              'm.BBF....BBF.....',
              'm.KKF.....KF.....',
              '..K.F.....KF.....',
              '..K.F.....KF.....',
              '..K.F.....KF.....',
              '..K.F.....KF.....'],
    'graze': ['..LLLLLLL.........',
              '.mBBBBBBBLL.......',
              'mmBBBBBBBBBmm.....',
              'mmBBBBBBBBBBmm....',
              'mmBBDDDDBBBBBmme..',
              'm.BBF...BBFBBBBCC.',
              'm.K.F...K.F.DBBCCC',
              '..K.F...K.F...CCCC',
              '..K.F...K..F..CCC.',
              '..K.F...K..F..CCh.',
              '..K.F...K..F..hh..'],
    'half': ['...............e..',
             '.............mmHH.',
             '..LLLLLLL..mmBHHHH',
             '.mBBBBBBBmmBBBB.Hh',
             'mmBBBBBBBBBBBB..hh',
             'mmBBBBBBBBBBB.....',
             'mmBBDDDDBBBB......',
             'm.BBF...BB........',
             'm.K.F...KF........',
             '..K.F...KF........',
             '..K.F...KF........',
             '..K.F...KF........',
             '..K.F...KF........'],
}
FOAL = {
    'stand': ['......e....',
              '.....mHH...',
              '....mBHHh..',
              '....mBB.h..',
              'mLLLLBB....',
              'mBBBBBB....',
              '.BDDDBB....',
              '.K.F.KF....',
              '.K.F.KF....',
              '.K.F.KF....',
              '.K.F.KF....',
              '.K.F.KF....'],
    'half': ['...........',
             '...........',
             '.......e...',
             '.....mHHH..',
             'mLLLLmBBHh.',
             'mBBBBBB..h.',
             '.BDDDBB....',
             '.K.F.KF....',
             '.K.F.KF....',
             '.K.F.KF....',
             '.K.F.KF....',
             '.K.F.KF....'],
    'low': ['...........',
            '...........',
            '...........',
            '...........',
            'mLLLLm.....',
            'mBBBBBm....',
            '.BDDDBBme..',
            '.K.F.K.BH..',
            '.K.F.K.FHH.',
            '.K.F.K..Hh.',
            '.K.F.K..hh.',
            '.K.F.K.....'],
    'startle': ['......e....',
                '.....mHH...',
                '.....mBHh..',
                'm...mBB.h..',
                '.mLLLBB....',
                '.BBBBBB....',
                '.BDDBBB....',
                '.KF..KKF...',
                '.KF...KKF..',
                '.KF....KF..',
                '.KF....KF..'],
    'gather': ['.......e...',
               '......mHH..',
               'mm...mBHHh.',
               '.mLLLmBB.h.',
               '..BBBBBB...',
               '..BDDDBB...',
               '..KF..KF...',
               '...KF..KF..',
               '...K...K...'],
    'reach': ['........e..',
              '.......mHH.',
              'mm....mBHHh',
              '.mLLLLBB..h',
              '..BBBBBB...',
              '..BDDDBBF..',
              '.KF....KKF.',
              'KF.......KF',
              'F..........'],
    'kick': ['K..........',
             '.KF........',
             '.mKBL......',
             'm..BBLL..e.',
             'm..BBBBmHH.',
             '....DBBBHHh',
             '.....BBB..h',
             '.....KF....',
             '.....K.F...',
             '.....K.F...',
             '.....K.F...'],
    'side': ['......e....',
             '.....mHH...',
             '....mBdHh..',
             '....mBB.h..',
             '.LLLLBB....',
             'tBBBBBB....',
             'tBDDDBB....',
             '.KF..FK....',
             '.KF..FK....',
             '.KF..F.K...',
             '.KF..F.K...',
             '.KF..F.K...',
             '.K.....K...'],
}
SMALL = {
    'stand': ['...........e..',
              '.........mmHH.',
              '........mmBHHh',
              '........mBB.hh',
              '.LLLLLLmBBB...',
              'mBBBBBBBBBL...',
              'mBBBBBBBBB....',
              'mBBDDDDBBB....',
              'm.K.F...KF....',
              '..K.F...KF....',
              '..K.F...KF....',
              '..K.F...KF....'],
    'graze': ['..LLLLLL........',
              '.mBBBBBBBm......',
              'mmBBBBBBBBmm....',
              'mmBBDDDBBBBBm.e.',
              'm.K.F..KFBBBBmCC',
              '..K.F..KF..BBCCC',
              '..K.F..KF....CCC',
              '..K.F..KF....CCh',
              '..K.F..KF....hh.'],
    'half': ['...........e...',
             '.........mmHH..',
             '..LLLLL.mmBHHh.',
             '.mBBBBBmBBB.hh.',
             'mmBBBBBBBBB....',
             'mmBBDDDBBB.....',
             'm.K.F..KF......',
             '..K.F..KF......',
             '..K.F..KF......',
             '..K.F..KF......',
             '..K.F..KF......'],
}
TINY = {
    'stand': ['.....e...',
              '....mHH..',
              '....mBHh.',
              'mLLLBB...',
              'mBBBBB...',
              '.BDDBB...',
              '.K.FK....',
              '.K.FK....',
              '.K.FK....',
              '.K.FK....'],
    'half': ['.........',
             '......e..',
             '....mHH..',
             'mLLLmBHh.',
             'mBBBBB...',
             '.BDDBB...',
             '.K.FK....',
             '.K.FK....',
             '.K.FK....',
             '.K.FK....'],
    'low': ['.........',
            '.........',
            '.........',
            'mLLLm....',
            'mBBBBme..',
            '.BDDBBH..',
            '.K.FK.HH.',
            '.K.FK..h.',
            '.K.FK..h.',
            '.K.FK....'],
    'startle': ['.....e...',
                '....mHH..',
                'm...mBHh.',
                '.mLLBB...',
                '.BBBBB...',
                '.BDDBB...',
                '.KF.KKF..',
                '.KF..KF..',
                '.KF..KF..'],
    'gather': ['......e..',
               'm....mHH.',
               '.m..mBHHh',
               '..LLLBB..',
               '..BBBBB..',
               '..BDDBB..',
               '..KF.KF..',
               '...K..K..'],
    'reach': ['......e..',
              'm....mHH.',
              '.m..mBHHh',
              '..LLLBB..',
              '..BBBBB..',
              '.KFDDBKF.',
              'KF......K'],
    'kick': ['K........',
             '.KBL.....',
             'm.BBLL.e.',
             'm..BBBmHH',
             '....DBB.h',
             '....KF...',
             '....K.F..',
             '....K.F..',
             '....K.F..'],
    'side': ['.....e...',
             '....mHH..',
             '....mdHh.',
             '.LLLBB...',
             'tBBBBB...',
             '.BDDBB...',
             '.KF.FK...',
             '.KF.F.K..',
             '.KF.F.K..',
             '.K....K..'],
}

COAT = {
    # the standing mare: dark bay, black points
    'bay': dict(B='#5A2C26', L='#B4703E', H='#5A2C26', h='#2A1620', m='#22141E', e='#3A1E22', D='#3C1E22', K='#2E1820', F='#4C3436'),
    # her foal: light golden chestnut
    'gold': dict(B='#C87834', L='#FFCE80', H='#D88C42', h='#84442A', m='#8A4A26', t='#E8A858', e='#8A4A26', d='#22141E', D='#8E4E2A', K='#E09C54', F='#7A4430'),
    # the grazing mare: red chestnut with a pale mane and tail
    'chestnut': dict(B='#9C4420', L='#F0A050', H='#9C4420', h='#5E2820', m='#E8BC78', e='#6E2E1E', C='#AE5026', D='#6A2C20', K='#7A3420', F='#5A302C'),
    # her foal: nearly black, with a brown edge where the sun catches it
    'colt': dict(B='#552824', L='#C88450', H='#552824', h='#22141E', m='#1E121C', e='#22141E', D='#38191E', K='#22141E', F='#46303A'),
}


def horse(rows, coat, x, foot, flip=False):
    """One horse as {(column, row): colour}; x: its left column; foot: the row of its hooves."""
    w = max(len(r) for r in rows)
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[x + (w - 1 - i if flip else i), foot - len(rows) + 1 + j] = COAT[coat][ch]
    return out


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.8), (8, 4.4), (15, 6.2), (22, 7.9)], warm=(54, 20, 22, 1.4), sun=(53.5, 17.5, 4.2),
        clouds=[(30, 6, 15, 2.6), (44, 11, 13, 2.0)],
        ridges=[([(0, 19), (14, 20), (30, 18.4), (46, 19.6), (64, 18)], 6.2, 0.8, 30), ([(0, 24), (16, 22.6), (32, 23.4), (48, 21.4), (64, 22.6)], 3.6, 1.6, 31)],
        far=dict(line=[(0, 33), (14, 31), (26, 27), (38, 23.6), (48, 23), (64, 26)],
                 light=[(-10, 4.2), (14, 4.6), (30, 5.6), (44, 7.0), (64, 7.6), (90, 7)], fall=2.6, deep=12, lean=-0.8, roll=6.0, grass=0.4),
        mid=dict(line=[(0, 28.6), (10, 28), (20, 29.4), (34, 32.8), (48, 36), (64, 38.6)],
                 light=[(-10, 3.6), (6, 4.2), (18, 5.8), (34, 6.8), (52, 6.2), (90, 5)], fall=2.8, deep=15, lean=-0.6, roll=7.0, grass=0.7),
        near=dict(line=[(0, 45), (12, 46), (26, 45.6), (42, 43.6), (64, 41.6)],
                  light=[(-20, 4.0), (6, 5.0), (24, 6.2), (42, 7.0), (64, 7.8), (100, 7)], fall=2.2, deep=26, lean=-0.8, roll=8.5, grass=1.6),
        fence_far=dict(line=[(18, 30.4), (26, 28), (38, 24.6), (48, 24), (64, 27)],
                       posts=[(31, 3), (37, 3), (43, 3), (49, 3), (55, 3), (61, 3)], end=64),
        fence_mid=dict(line=[(12, 30), (20, 31.6), (34, 35.6), (48, 39.2), (64, 42)],
                       posts=[(16, 3), (20, 3), (24, 4), (29, 5), (35, 6), (42, 7), (50, 8), (59, 8)], end=64),
        tree=(10, 16.5, 10.5, 28), small=None,
        mists=[dict(puffs=[(29, 28.6, 8, 3.4), (40, 31, 12, 3.8), (52, 31.4, 13, 4), (64, 32.4, 10, 4.4), (46, 33, 12, 2.8)], strength=0.95, drift=1, seed=5),
               dict(puffs=[(2, 41.5, 12, 4.4), (17, 42.6, 13, 5), (33, 43, 13, 4.6), (48, 42.6, 10, 3), (8, 45, 14, 3.4), (26, 45.6, 12, 2.6)],
                    strength=1.0, drift=-1, seed=9)],
        mare=(7, 57), side=(0, 59), dam=(39, 58),
        ring=[('stand', 25, 59, 0), ('stand', 25, 59, 0), ('half', 25, 59, 0), ('low', 25, 59, 0), ('low', 25, 59, 0), ('startle', 23, 58, 0),
              ('startle', 23, 59, 0), ('kick', 27, 57, 0), ('gather', 29, 55, 0), ('reach', 31, 53, 0), ('gather', 35, 53, 0), ('reach', 39, 52, 0),
              ('gather', 43, 53, 0), ('reach', 47, 52, 0), ('gather', 51, 54, 0), ('stand', 53, 56, 0), ('stand', 53, 59, 1), ('kick', 52, 60, 1),
              ('kick', 52, 60, 1), ('gather', 48, 61, 1), ('reach', 44, 60, 1), ('gather', 40, 62, 1), ('reach', 36, 61, 1), ('gather', 32, 62, 1),
              ('reach', 28, 61, 1), ('stand', 25, 61, 1), ('stand', 25, 60, 0), ('stand', 27, 59, 0), ('stand', 29, 59, 0), ('stand', 29, 59, 0),
              ('stand', 27, 59, 0), ('stand', 25, 59, 0)]),
    False: dict(
        sky=[(0, 2.2), (10, 3.8), (20, 5.6), (30, 7.8)], warm=(54, 30, 20, 1.0), sun=(56.5, 28.5, 3.4), clouds=[],
        ridges=[([(0, 30), (14, 30.8), (30, 29.6), (46, 30.6), (64, 29)], 6.2, 0.6, 30), ([(0, 34), (16, 32.8), (32, 33.4), (48, 31.8), (64, 32.6)], 3.6, 1.2, 31)],
        far=dict(line=[(0, 41), (14, 39.6), (26, 36.6), (38, 34), (48, 33.4), (64, 35.6)],
                 light=[(-10, 4.2), (14, 4.6), (30, 5.6), (44, 7.0), (64, 7.6), (90, 7)], fall=2.6, deep=10, lean=-0.8, roll=6.0, grass=0.4),
        mid=dict(line=[(0, 37.6), (10, 37), (20, 38.4), (34, 41.2), (48, 43.8), (64, 45.6)],
                 light=[(-10, 3.6), (6, 4.2), (18, 5.8), (34, 6.8), (52, 6.2), (90, 5)], fall=2.8, deep=13, lean=-0.6, roll=7.0, grass=0.7),
        near=dict(line=[(0, 50), (12, 50.8), (26, 50.4), (42, 49), (64, 47.4)],
                  light=[(-20, 4.0), (6, 5.0), (24, 6.2), (42, 7.0), (64, 7.8), (100, 7)], fall=2.1, deep=20, lean=-0.8, roll=8.5, grass=1.5),
        fence_far=dict(line=[(18, 39.6), (26, 37.6), (38, 35), (48, 34.4), (64, 36.6)],
                       posts=[(30, 3), (36, 3), (42, 3), (48, 3), (54, 3), (60, 3)], end=64),
        fence_mid=dict(line=[(10, 38), (20, 39.8), (34, 43.2), (48, 46.2), (64, 48.4)],
                       posts=[(13, 2), (17, 3), (21, 3), (26, 4), (32, 5), (39, 6), (47, 7), (56, 7)], end=64),
        tree=(6, 28.5, 8.2, 37), small=None,
        mists=[dict(puffs=[(28, 37.4, 7, 2.6), (39, 39.2, 11, 3), (51, 39.6, 12, 3.2), (64, 40.4, 10, 3.6)], strength=0.95, drift=1, seed=5),
               dict(puffs=[(2, 47, 12, 3.6), (17, 47.6, 12, 4), (33, 48.2, 12, 3.6), (46, 48, 9, 2.6), (8, 50, 13, 2.6)],
                    strength=1.0, drift=-1, seed=9)],
        mare=(7, 59), side=(0, 60), dam=(39, 60),
        ring=[('stand', 29, 61, 0), ('stand', 29, 61, 0), ('half', 29, 61, 0), ('low', 29, 61, 0), ('low', 29, 61, 0), ('startle', 27, 60, 0),
              ('startle', 27, 61, 0), ('kick', 28, 59, 0), ('gather', 31, 57, 0), ('reach', 34, 56, 0), ('gather', 37, 56, 0), ('reach', 40, 55, 0),
              ('gather', 43, 56, 0), ('reach', 46, 55, 0), ('gather', 50, 57, 0), ('stand', 53, 59, 0), ('stand', 54, 61, 1), ('kick', 52, 61, 1),
              ('kick', 52, 61, 1), ('gather', 48, 62, 1), ('reach', 44, 61, 1), ('gather', 41, 62, 1), ('reach', 38, 61, 1), ('gather', 35, 62, 1),
              ('reach', 32, 61, 1), ('stand', 29, 62, 1), ('stand', 29, 61, 0), ('stand', 31, 61, 0), ('stand', 32, 60, 0), ('stand', 32, 60, 0),
              ('stand', 30, 61, 0), ('stand', 29, 61, 0)]),
}
# the grazing mare's head, by pose of the loop: she looks up when the foal has gone, and goes back to the grass
DAM = ['graze'] * 9 + ['half'] * 2 + ['stand'] * 13 + ['half'] * 6 + ['graze'] * 2


def herd(art, p):
    """Every horse at pose p, far to near: (its pixels, the row of its hooves)."""
    P = PLAN[art]
    big, small = (MARE, FOAL) if art else (SMALL, TINY)
    pose, x, foot, flip = P['ring'][p]
    run = (horse(small[pose], 'colt', x, foot, bool(flip)), foot if pose not in ('reach',) else foot + 1)
    rows, (x, foot) = big[DAM[p]], P['dam']                # placed by her tail, so her body stays put as her head moves
    dam = (horse(rows, 'chestnut', x + len(big['half'][0]) - len(rows[0]), foot, flip=True), foot)
    out = [(horse(big['stand'], 'bay', *P['mare']), P['mare'][1]), (horse(small['side'], 'gold', *P['side'], flip=True), P['side'][1])]
    return out + sorted([run, dam], key=lambda q: q[1])


_STILL = {}


def still(art):
    """The parts that never change, in layers, far to near."""
    if art not in _STILL:
        P = PLAN[art]
        layers = [Tones() for _ in range(4)]
        S, A, B, C = layers
        sky(S, P['sky'], P['warm'], P['clouds'])
        sun_disc(S, *P['sun'])
        for line, step, rag, seed in P['ridges']:
            ridge(S, line, step, rag, seed, P['sun'][0])
        if P['small']:
            tree(A, *P['small'], seed=60, low=2, high=7, pale=1.0)
        hill(A, P['far'], 11)
        fence(A, P['fence_far'], 1.4, 3.4)
        tree(B, *P['tree'])
        hill(B, P['mid'], 17)
        fence(B, P['fence_mid'])
        hill(C, P['near'], 23)
        _STILL[art] = layers
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, A, B, C = still(art)
    im = np.zeros((N, N, 3))
    warm = (P['sun'][0], 30)
    S.lay(im)
    A.lay(im)
    lay_mist(im, mist(P['mists'][0], p), warm)
    B.lay(im)
    lay_mist(im, mist(P['mists'][1], p), warm)
    horses = herd(art, p)
    dark = np.zeros((N, N))
    for px, foot in horses:                              # long soft shadows, away from the sun
        for x, y in px:
            h = foot - y
            if h >= 3:
                xx, yy = int(round(x - 0.8 * h)), int(round(foot + 0.12 * h - 0.5))
                if 0 <= xx < N and 0 <= yy < N:
                    dark[yy, xx] = -1.5
    C.lay(im, dark)
    for px, _ in horses:
        for (x, y), c in px.items():
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = rgb(c)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'meadow')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items()}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.5
    skies = {'sunrise': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for pal in COAT.values() for c in pal.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
