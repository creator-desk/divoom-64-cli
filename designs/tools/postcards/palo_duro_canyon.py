"""palo-duro-canyon: Palo Duro Canyon, in the Texas series.

The picture. Late gold light from the low left on the canyon in the Texas Panhandle. The tall rock called the
Lighthouse stands on its red ridge: a lower tier of brick-red mudstone with thin white veins, a narrower tier set back on
it, a slim neck of thin pale and red beds, and a broken cap of pale, harder sandstone. Its left side drops nearly sheer; on
the right it steps down to a shoulder, and a second, lower stack stands beside it. Behind lie the canyon's
walls: pale rimrock, red cliffs with a white bed, slopes with dark juniper, each rank hazier than the one before, under
a deep blue-violet sky. Below, cottonwoods line a creek, and longhorns graze in gold grass with a few mesquite.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): 32 poses. The red-brown longhorn
stands, takes a few steps, grazes, lifts its head and walks back; the pale one looks up from grazing to watch;
a third grazes further off. Meanwhile the soft shadow of one cloud slides over the canyon walls from the left and off
again, while the Lighthouse stays in the sun. Frame 0: all clear, the walls lit.

The face. The same view from further back: the Lighthouse stands in the right-hand column, clear of every digit, and the
walls lie below row 28. Nothing at x 10-54 above row 28 changes.

How it is made. The shared ramps and helpers are the opener's (bluebonnets_hill_country.py). land() is a small height
field: mesas with fluted edges that share one stair of slopes and cliffs, so that their beds lie level; look() marches
one ray per part of a pixel, and each pixel takes the one bed it shows most of and the mean of its light. tower() draws the
Lighthouse from a hand-placed outline, row by row, with one lit and one shaded side. A cloud's shadow moves
the rock down its own ramps. This design's own ramps: tx_paloduro_vein (white gypsum beds), tx_paloduro_cap (pale
sandstone) and tx_paloduro_cottonwood.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'palo-duro-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Palo Duro Canyon", "category": "nature",
        "description": "The tall banded rock called the Lighthouse stands over the red walls of Palo Duro Canyon in "
                       "Texas, while longhorns graze on the canyon floor. #texas #canyon #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # this design's own: white gypsum beds, pale sandstone, spring cottonwoods
    'tx_paloduro_vein': pk.make_ramp(['#45264F', '#85506C', '#C48680', '#F0B894', '#FFDDB4', '#FFF0D6']),
    'tx_paloduro_cap': pk.make_ramp(['#35224A', '#6C465C', '#A87C68', '#DCAC78', '#FBD898', '#FFF0C8']),
    'tx_paloduro_cottonwood': pk.make_ramp(['#15283C', '#2A4A3C', '#577038', '#93983C', '#D2C254', '#F8E890']),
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
    """A painting kept as ramp and step for each pixel instead of colour, so that a cloud's shadow can be laid on
    afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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
            s = self.step if lift is None else np.maximum(self.step + lift, np.minimum(self.step, .6))
            im[on] = colours(name, whole(s, 2))[on]


def line(pts, x):
    """A broken line through (x, row) points."""
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the canyon walls as a small height field: x to the right, z away from us, height up

# one stair for every mesa: (how far in from its edge, height)
STAIR = [(-9, 0), (0, 5.4), (.7, 9.6), (3.4, 11.4), (4.0, 15.2), (6.6, 17.0), (7.1, 19.8), (9, 21.4), (60, 22.4)]
# the beds by height: (up to, ramp, brighter by)
BEDS = [(6.0, 'slope', -.2), (9.9, 'tx_canyon', .3), (11.2, 'tx_paloduro_vein', -.4), (15.3, 'tx_canyon', 0),
        (17.0, 'slope', .2), (18.8, 'tx_canyon', .4), (99, 'tx_paloduro_cap', .2)]
TO_SUN = np.array([-0.58, 0.40, -0.71])
TO_SUN = TO_SUN / np.sqrt((TO_SUN ** 2).sum())


def mesa(x, z, pts, seed, deep=7.0, every=15.0):
    """How far in from the fluted edge [(x, z)] of one mesa a point lies: buttresses stand out, gullies cut in."""
    a = 1 - np.abs(2 * vn(x, 0 * x + seed, every, seed) - 1)
    b = 1 - np.abs(2 * vn(x, 0 * x + seed, every * .36, seed + 5) - 1)
    return z - line(pts, x) + deep * (a - .5) + .34 * deep * (b - .5)



def land(x, z, tall):
    """The canyon: a mesa from the left that ends in a headland, one behind it, and the far rim."""
    inside = np.maximum(mesa(x, z, [(-80, 82), (-32, 79), (-10, 74), (-6, 82), (-2, 112), (6, 170), (90, 300)], 34, 12, 9),
                        mesa(x, z, [(-90, 170), (-18, 150), (-4, 120), (12, 122), (26, 130), (60, 128)], 8, 9, 22))
    inside = np.maximum(inside, mesa(x, z, [(-200, 236), (200, 220)], 12, 12, 34))
    inside = inside + (inside > 7) * (3.2 * vn(x, z, 5, 17) - 2.4)                 # a worn, uneven rim
    return tall * np.interp(inside, [s[0] for s in STAIR], [s[1] for s in STAIR])


def look(P, fine=3):
    """Ray-march the walls: each panel pixel takes the one bed it shows most of and the mean of its light.
    Returns (bed, light 0..10, distance)."""
    tall, f = P['tall'], P['f']

    def ground(x, z):
        return land(x, z, tall)
    n = N * fine
    X, Y = np.meshgrid((np.arange(n) + .5) / fine, (np.arange(n) + .5) / fine)
    dx, dy = (X - P['cx']) / f, (P['horizon'] - Y) / f
    far = np.full((n, n), np.inf)
    z = 30.0
    while z < 300:
        hit = np.isinf(far) & (P['eye'] + dy * z <= ground(dx * z, np.full((n, n), z)))
        far[hit] = z
        z += .05 + .0035 * z
    seen = np.isfinite(far)
    z = np.where(seen, far, 300)
    x, y = dx * z, P['eye'] + dy * z
    e = .3
    gx, gz = (ground(x + e, z) - ground(x - e, z)) / (2 * e), (ground(x, z + e) - ground(x, z - e)) / (2 * e)
    face = (-gx * TO_SUN[0] + TO_SUN[1] - gz * TO_SUN[2]) / np.sqrt(gx ** 2 + gz ** 2 + 1)
    top = np.minimum(y, ground(x, z))
    sun = np.ones((n, n))
    for t in np.geomspace(.6, 16, 18):
        over = ground(x + TO_SUN[0] * t, z + TO_SUN[2] * t) - (top + .4 + TO_SUN[1] * t)
        sun = np.minimum(sun, np.clip(1 - over / (.14 * t + .3), 0, 1))
    light = 2.5 + 5.4 * (np.clip(face, 0, 1) * (.15 + .85 * sun)) ** .8
    bed = np.searchsorted([b[0] for b in BEDS], y / tall + .5 * (vn(x, z, 9, 61) - .5))

    def cells(a):
        return a.reshape(N, fine, N, fine).swapaxes(1, 2).reshape(N, N, fine * fine)
    seen, bed, light, z = cells(seen), cells(np.clip(bed, 0, len(BEDS) - 1)), cells(light), cells(z)
    out = np.full((N, N), -1), np.zeros((N, N)), np.full((N, N), 1e9)
    for j, i in np.ndindex(N, N):
        on = seen[j, i]
        if on.mean() >= .5:
            out[0][j, i] = int(np.bincount(bed[j, i][on]).argmax())
            out[1][j, i] = light[j, i][on].mean()
            out[2][j, i] = np.median(z[j, i][on])
    return out


def walls(T, view):
    """The walls in whole tones, with dark juniper on the slopes and ledges."""
    bed, light, far = view
    near = far < 110
    for m, (_, name, more) in enumerate(BEDS):
        on = bed == m
        if name != 'slope':
            T.put(on, name, whole(light + more))
            continue
        T.put(on, 'tx_canyon', whole(light + more))
        green = vn(XX, 1.5 * YY, 1.5, 71 + m) > (.46 if m == 0 else .62)
        T.put(on & green, 'tx_oak', whole(3.2 + .42 * light))


def hazed(im, view):
    """Distance lays violet haze over the walls, more of it on each rank further off and at each foot."""
    far = view[2]
    a = np.where(far < 110, .10, np.where(far < 200, .58, .70))
    tone = np.where(far < 110, 4.6, np.where(far < 200, 4.4, 4.0))
    on = far < 1e8
    out = im + (colours('tx_haze', tone) - im) * a[..., None]
    im[on] = out[on]


# ---- the Lighthouse and its ridge

def tower(T, P):
    """The Lighthouse, then the lower stack beside it, from hand-placed outlines. Each row: its bed, its left edge, the
    corner where its sunlit side turns into the shaded one, and its right edge. Beds: c pale cap, p pale bed, r red, v red
    with a broken white vein, l a hard ledge, u the shade under a ledge. The beds dip a little to the right and wander by a
    row, and worn gullies run down through them, so that nothing looks built."""
    for top, outline in P['stacks']:
        spans = [[int(n) for n in word[1:].split('-')] for word in outline]
        cap = sum(word[0] == 'c' for word in outline)
        for j, (a, k, b) in enumerate(spans):
            y = top + j
            for x in range(a, b + 1):
                sunny = x <= k
                u = (x - a) / max(1, k - a) if sunny else (x - k) / max(1, b - k)
                s = 7.6 - 1.8 * u if sunny else 3.5 - 1.4 * u
                bend = 1.1 * (float(vn(x, 0, 8.0, 44)) - .5) + .07 * (x - spans[-1][0] - 4)
                row = min(len(outline) - 1, max(cap, int(round(j - bend))))
                kind = outline[row][0] if j >= cap else 'c'
                worn = float(vn(x + .16 * y, .13 * y, 1.5, 33))
                if kind == 'l' and float(vn(x, 0, 2.6, 50 + row)) < .24:
                    kind = 'r'                                                  # the ledge is broken here and there
                if kind == 'c':
                    s += 1.6 * (float(vn(x, .5 * y, 1.6, 9)) - .5) + .5 * (j == 0) - .8 * (j == cap - 1)
                    T.dot(x, y, 'tx_paloduro_cap', s)
                elif kind == 'l':
                    T.dot(x, y, 'tx_paloduro_cap', s)
                elif kind == 'p' and float(vn(x, 0, 3.4, 60 + row)) > .2:
                    T.dot(x, y, 'tx_paloduro_vein', s - 1.2)
                elif kind == 'v' and float(vn(x, 0, 3.2, 40 + row)) > .42:
                    T.dot(x, y, 'tx_paloduro_vein', s - .8)
                else:
                    s += (2.2 if sunny else 1.0) * (worn - .55) - (1.5 if sunny else .8) * (kind == 'u')
                    T.dot(x, y, 'tx_canyon', s - 1.1 * (sunny and worn < .22))


def skirt(T, P):
    """The red ridge the stacks stand on: soft clay worn into unlike spurs that fan out toward the floor, some starting
    part-way down, with broken pale beds and juniper at the foot."""
    top, foot = line(P['ridge'], XX), line(P['foot'], XX)
    on = (YY >= np.round(top)) & (YY <= np.round(foot))
    hx, hy = P['heart']
    down = np.clip((YY - top) / P['deep'], 0, 1)
    ang = np.arctan2(XX - hx, YY - hy) + .22 * (vn(XX, YY, 4.5, 91) - .5)
    best, side = np.full((N, N), -9.0), np.zeros((N, N))
    for a, w, start in P['spurs']:
        u = (ang - a) / w
        h = ease((down - start) / .3 + .3) - np.abs(u)
        near = h > best
        best, side = np.where(near, h, best), np.where(near, np.clip(u * 1.9, -1, 1), side)
    s = 5.2 - 1.7 * side * ease(down / .35 + .35) - .9 * down + .7 * (vn(XX, YY, 2.4, 92) - .5)
    s = s - 1.6 * (np.abs(YY - np.round(top)) < .5) * (np.abs(XX - hx) < P['shade'])
    T.put(on, 'tx_canyon', whole(s))
    for row, seed in P['beds']:
        level = np.round(row + .07 * (XX - hx) + 1.2 * (vn(XX, 0 * XX, 6, seed) - .5))
        bed = on & (YY == level) & (vn(XX, 0 * XX, 2.8, seed + 3) > .45) & (YY > top + 1)
        T.put(bed, 'tx_paloduro_vein', whole(s - .9))
    green = on & (YY > foot - 5.4 * vn(XX, 0 * XX, 2.6, 97) + .8)
    T.put(green, 'tx_oak', whole(3.0 + 2.6 * vn(XX, YY, 1.9, 98) + .3 * (s - 5)))


# ---- the canyon floor

TREE = {'a': ('tx_paloduro_cottonwood', 8.2), 'b': ('tx_paloduro_cottonwood', 6.2), 'c': ('tx_paloduro_cottonwood', 4.0),
        'd': ('tx_paloduro_cottonwood', 2.0), 't': ('tx_grass', 1.4)}
COTTONWOODS = {
    'tall': ['..ab..',
             '.aabb.',
             'aabbcc',
             '.abbcc',
             'abbccd',
             '.bccd.',
             '..td..'],
    'wide': ['..aab..',
             'aabbbc.',
             'abbbccc',
             '.bbccdd',
             '..cdtd.'],
    'small': ['.ab.',
              'abbc',
              'bbcd',
              '.cd.'],
}
MESQUITE = {'a': ('tx_oak', 7.8), 'b': ('tx_oak', 5.8), 'c': ('tx_oak', 4.0), 'd': ('tx_oak', 2.0)}
BUSHES = {
    'a': ['...bab..',
          '.babbbc.',
          'abbcbbcc',
          '.cbccdc.',
          '..dd.dd.'],
    'b': ['..ab..',
          'abbbc.',
          'bccbcd',
          '.ddcd.'],
}


def meadow(T, P):
    """Gold grass in ragged, tilted swathes that open toward us, and a thin dark creek bed under the cottonwoods."""
    edge = line(P['floor'], XX)
    on = YY >= np.round(edge)
    t = np.clip((YY - edge) / (63 - edge), 0, 1)
    roll = YY - .10 * (XX - 32) + 2.4 * (vn(XX, YY, 15, 22) - .5)
    s = 6.1 + 2.3 * (vn(XX / (8 + 8 * t), roll / (1.2 + 1.5 * t), 1.6, 23) - .5) - 1.5 * ease((t - .55) / .45)
    for x, y, rx, ry, lift in P['calm']:                        # an even patch behind each animal
        d = np.hypot((XX - x) / rx, (YY - y + .1 * (XX - x)) / ry) + .35 * (vn(XX, YY, 4, 29) - .5)
        w = ease((1.25 - d) / .6)
        s = s * (1 - w) + lift * w
    T.put(on, 'tx_grass', whole(s))
    creek = np.round(line(P['creek'], XX))
    wet = on & (YY == creek) & (vn(XX, 0 * XX, 3.6, 32) > .3)
    T.put(wet, 'tx_water', whole(3.6 + 4.6 * (vn(XX, 0 * XX, 2.4, 31) > .78) * (XX < 52)))
    T.put(on & (YY == creek + 1), 'tx_grass', 3.2)
    rnd = np.random.RandomState(9)
    for _ in range(P['blades']):                                # standing grass: short blades, close by only
        x, y = rnd.randint(0, N), int(64 - (62 - float(edge.max())) * .7 * rnd.rand() ** 1.5)
        if any(abs(x - cx) < rx and abs(y - cy) < ry + 2 for cx, cy, rx, ry, _ in P['calm']):
            continue
        tone = 7.4 if rnd.rand() < .6 else 3.6
        for j in range(1 + (y > 56) + (y > 60)):
            T.dot(x + (j == 2), y - j, 'tx_grass', tone)
    for kind, x, foot in P['trees']:
        T.sprite(COTTONWOODS[kind], x, foot, TREE)
    for kind, x, foot in P['mesquite']:
        for i in range(1, 10):
            T.dot(x + i, foot, 'tx_grass', 2.8)
        T.sprite(BUSHES[kind], x, foot, MESQUITE)


# ---- longhorns: small, whole, seen from the side; drawn heading left

HERD = {
    'red': {'b': '#8E3A22', 'B': '#B4542E', 'd': '#5E2420', 'l': '#6E2C20', 'L': '#50201E', 'h': '#7A2E1E', 'm': '#D8A080',
            'w': '#FFF2D2', 'W': '#E0BE98', 'k': '#2A1420', 't': '#5E2420', 'p': '#B4542E'},
    'pale': {'b': '#F0DCC0', 'B': '#FFF4DC', 'd': '#B08C86', 'l': '#CBA898', 'L': '#94706E', 'h': '#A04A2C', 'm': '#F6E2C8',
             'w': '#FFF8E4', 'W': '#D8C0A0', 'k': '#2A1420', 't': '#B08C86', 'p': '#A04A2C'},
}
COW = {
    'stand': ['w.....w.....',
              'Ww...wW.....',
              '.WwhwW......',
              '..hhhBBBBBB.',
              '..hkbbppbbbt',
              '..mmbbppbbbt',
              '....bbbbbpbt',
              '....dbbbbbd.',
              '....lL..lL..',
              '....lL..l.L.',
              '....lL..l.L.'],
    'walk1': ['w.....w.....',
              'Ww...wW.....',
              '.WwhwW......',
              '..hhhBBBBBB.',
              '..hkbbppbbbt',
              '..mmbbppbbbt',
              '....bbbbbpbt',
              '....dbbbbbd.',
              '....l.L.lL..',
              '...l..L.l.L.',
              '...l..L.l.L.'],
    'walk2': ['w.....w.....',
              'Ww...wW.....',
              '.WwhwW......',
              '..hhhBBBBBB.',
              '..hkbbppbbbt',
              '..mmbbppbbbt',
              '....bbbbbpbt',
              '....dbbbbbd.',
              '....Ll..Ll..',
              '....Ll..L.l.',
              '....L.l.L..l'],
    'lower': ['.....BBBBBB.',
              'w...bbppbbbt',
              'Ww.hbbppbbbt',
              '.whhwbbbbpbt',
              '.hkhWwbbbbd.',
              '.mm.lL..lL..',
              '....lL..l.L.',
              '....lL..l.L.'],
    'graze': ['.....BBBBBB.',
              '...bbbppbbbt',
              '..hbbbppbbbt',
              'w.hhbbbbbpbt',
              'WwhhwWbbbbd.',
              '.hkh.wL.lL..',
              '.hh.lL..l.L.',
              '.mm.lL..l.L.'],
    'turn': ['w.....w...',
             'Ww...wW...',
             '.WwhwW....',
             '..hhhBBBB.',
             '..hkbbpbbt',
             '..mmbbbbbt',
             '....bbbbbt',
             '....dbbbd.',
             '....lL.lL.',
             '....lL.lL.',
             '....l..l..'],
}
CALF = {
    'graze': ['....BBBB.',
              'w..bbbbbt',
              '.Whbbbbbt',
              '..hW.l.l.',
              '.hh..l.l.'],
    'stand': ['w...w....',
              '.WhW.....',
              '..hhBBBB.',
              '..mbbbbbt',
              '...bbbbbt',
              '...l..l..',
              '...l..l..'],
}


def cow(im, rows, coat, x, foot, right=False):
    """Lay a hand-drawn pose with its last row on `foot`, x its first column. Mirrored to turn, never rotated."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HERD[coat]:
                px, py = x + (w - 1 - i if right else i), foot - len(rows) + 1 + j
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(HERD[coat][ch])


def walk(start, steps, way, right):
    return [('walk1' if i % 2 == 0 else 'walk2', start + way * (i + 1), right) for i in range(steps)]


# pose by pose: (drawing, columns from where it begins, heading right)
FIRST = ([('stand', 0, False)] * 4 + walk(0, 6, -1, False) + [('stand', -6, False)] * 2 + [('lower', -6, False)]
         + [('graze', -6, False)] * 5 + [('lower', -6, False), ('stand', -6, False), ('turn', -4, True)]
         + walk(-6, 6, 1, True) + [('turn', 1, False)] + [('stand', 0, False)] * 4)
SECOND = ([('graze', 0, False)] * 9 + [('lower', 0, False)] + [('stand', 0, False)] * 8 + [('lower', 0, False)]
          + [('graze', 0, False)] * 13)
THIRD = ['graze'] * 20 + ['stand'] * 7 + ['graze'] * 5
assert len(FIRST) == len(SECOND) == len(THIRD) == BEATS


def herd(im, P, p):
    (ax, ay), (bx, by, br), (cx, cy, cr) = P['cows']
    for x, y, long in ((cx, cy, 9), (bx, by, 14), (ax + FIRST[p][1], ay, 14)):    # long soft shadows away from the sun
        for i in range(3, 3 + long):
            if 0 <= x + i < N and y + 1 < N:
                im[y + 1, x + i] = im[y + 1, x + i] * .4 + arr(ramp('tx_grass', 2.2)) * .6
    cow(im, CALF[THIRD[p]], 'red', cx, cy, cr)
    cow(im, COW[SECOND[p][0]], 'pale', bx, by, br)
    pose, dx, right = FIRST[p]
    cow(im, COW[pose], 'red', ax + dx, ay, right)


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, .5), (10, 1.8), (19, 3.4), (26, 5.2), (32, 7.0), (40, 8.6)],
        tall=.95, f=64, cx=24, horizon=37, eye=12.5,
        stacks=[(3, ['c33-36-39', 'c32-37-42', 'c33-37-42', 'c33-38-41', 'u33-38-41', 'p34-38-41', 'r34-38-41', 'r34-38-40',
                     'p33-38-41', 'r33-38-41', 'r33-39-41', 'p33-39-42', 'r33-39-42', 'l31-39-44', 'u32-39-43', 'r32-39-43',
                     'r32-39-43', 'p32-39-44', 'r32-40-45', 'r32-40-46', 'r32-40-46', 'l31-40-48', 'l31-41-50', 'u32-41-49',
                     'r32-41-49', 'r32-41-49', 'r32-41-50', 'r32-41-50', 'r31-41-50', 'v31-42-50', 'r31-42-50', 'r31-42-51',
                     'v31-42-51', 'r30-42-51', 'r30-43-51', 'r30-43-52', 'r29-43-52']),
                (28, ['c56-57-58', 'c56-58-61', 'u56-58-60', 'r56-59-61', 'p56-59-61', 'r56-59-61', 'r56-59-61', 'v55-59-61',
                      'r55-59-61', 'r55-59-62', 'v55-59-62', 'r55-59-62'])],
        ridge=[(0, 60), (10, 52), (20, 45.4), (26, 41), (29, 39), (52, 39), (62, 39.6)], deep=11, heart=(42, 22), shade=14,
        foot=[(0, 46), (10, 49), (22, 49), (36, 48), (50, 49), (63, 48)],
        spurs=[(-1.1, .24, 0), (-.78, .17, .2), (-.5, .2, 0), (-.2, .13, .35), (.04, .17, 0), (.34, .16, .1), (.62, .2, 0),
               (.9, .2, .3)],
        beds=[(43, 11)],
        floor=[(0, 45.6), (18, 46.6), (40, 48), (63, 48)], creek=[(0, 47), (20, 48), (30, 49), (63, 50)], blades=30,
        trees=[('small', 23, 49), ('tall', 1, 48), ('wide', 7, 48), ('small', 14, 48), ('tall', 17, 49)],
        mesquite=[('a', 55, 62), ('b', -2, 62)],
        calm=[(10, 57, 20, 5, 6.6), (50, 59, 27, 4.6, 4.2)],
        cows=[(14, 61), (33, 61, False), (50, 55, True)],
    ),
    False: dict(
        sky=[(0, .5), (12, 1.8), (24, 3.4), (28, 4.6), (33, 6.6), (40, 8.4)],
        tall=.86, f=64, cx=26, horizon=41.5, eye=11.5,
        stacks=[(9, ['c49-51-53', 'c49-52-56', 'c50-53-56', 'u50-53-55', 'p50-53-55', 'r50-53-54', 'r50-53-54', 'p50-53-55',
                     'r50-53-55', 'l49-53-56', 'u50-53-56', 'r49-53-56', 'p49-53-57', 'r49-54-57', 'r49-54-57', 'l48-54-59',
                     'u49-54-59', 'r48-54-59', 'r48-54-59', 'r48-54-59', 'v48-55-59', 'r48-55-59', 'r47-55-60', 'r47-55-60']),
                (25, ['c62-63-63', 'r62-63-64', 'r62-63-64', 'p61-63-64', 'r61-63-64', 'r61-63-64', 'v61-63-64',
                      'r61-63-64'])],
        ridge=[(0, 66), (22, 52), (32, 44), (40, 38), (46, 34), (49, 33), (63, 33)], deep=13, heart=(54, 18), shade=7,
        foot=[(0, 50), (20, 51), (40, 51.6), (63, 51)],
        spurs=[(-1.0, .22, 0), (-.7, .16, .2), (-.42, .18, 0), (-.16, .12, .35), (.06, .16, 0), (.34, .16, .1)],
        beds=[(39, 11)],
        floor=[(0, 49), (18, 49.6), (40, 50), (63, 50)], creek=[(0, 50), (20, 51), (34, 51), (63, 52)], blades=22,
        trees=[('small', 23, 52), ('tall', 1, 51), ('wide', 7, 51), ('small', 14, 51), ('small', 18, 52)],
        mesquite=[('b', 57, 63)],
        calm=[(10, 58, 20, 4.4, 6.6), (50, 60, 27, 4, 4.2)],
        cows=[(14, 62), (33, 62, False), (50, 57, True)],
    ),
}
_STILL = {}


def sky(stops):
    im = np.zeros((N, N, 3))
    im[:] = colours('tx_sky', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))
    return im


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        view = look(P)
        back, rock, ground = Tones(), Tones(), Tones()
        walls(back, view)
        skirt(rock, P)
        tower(rock, P)
        meadow(ground, P)
        _STILL[art] = sky(P['sky']), view, back, rock, ground
    return _STILL[art]


def cloud(p):
    """How deep the cloud's shadow lies at pose p, 0..1: one soft uneven patch sliding to the right, once a loop."""
    mid = -30 + 5.0 * (p - 5)
    d = np.hypot((XX + .5 * (YY - 38) - mid) / 19, (YY - 38) / 30) + .30 * (vn(XX - mid, YY, 11, 81) - .5)
    return ease((1.15 - d) / .7) * (5 <= p <= 29)


def frame_at(p, art):
    P = PLAN[art]
    base, view, back, rock, ground = still(art)
    im = base.copy()
    dark = -2.4 * whole(cloud(p), 5)
    if not art:
        dark = dark * (YY >= 28)
    back.lay(im, dark)
    hazed(im, view)
    rock.lay(im)
    ground.lay(im)
    herd(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    skies = {'evening': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'])[0:28, 30]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
