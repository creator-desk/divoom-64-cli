"""great-dismal-swamp: Lake Drummond, in the Virginia series.

The picture. Early on an April morning on Lake Drummond, the round, shallow lake in the middle of the Great Dismal
Swamp. A few old bald cypresses stand out in the open water, whole from ragged flat crown to wide fluted foot, each
with its own lean, height and thickness, and each turned over in the glass below it. Far off the lake holds the gold of
a sun still behind the low woods, nearer us the lilac and blue of the sky, and at our feet its own colour shows: the
red-brown of strong tea. Level mist lies along the far shore. A leafy bough reaches in from the left and a dead limb
leans out of the water on the right, and on each sits a small golden bird, a prothonotary warbler.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: both warblers on their perches. The left one flies low
across the dark water and lands beside the other; they sit together; the second flies back to the bough, and the first
hops up to the empty place, so all is as it was. The mist drifts one length, and here and there a level pair of rows in
the reflections slips one pixel and back.

How it is drawn. `trunk` widens each cypress into a buttressed foot with ribs and folds; `spray` is one cloud of new
needles; `mirrored` turns a tree over column by column at its own waterline, in the tea's colours. The trees, their
limbs and their crowns are placed by hand for each version (`PLAN`).

The face. One tree in each side column and two small ones far out below the date, with open sky behind the text; nothing
at x 10-54 above row 28 changes.

The va_* ramps, the text pair and the small helpers (ramp, beat, vn, colours, whole, curve, Tones) are the series' own,
from its opener, Bluebells by the River.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'great-dismal-swamp'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Drummond", "category": "nature",
        "description": "Old bald cypresses stand mirrored in the tea-coloured water of Lake Drummond, in the Great Dismal "
                       "Swamp, as mist drifts by and two yellow warblers trade places. #virginia #swamp #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, dark on the pale morning sky
TEXT = ('#083624', '#600840')

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own. The open lake: tea-brown near us (0-2), the sky's blue, lilac and rose in it (3-7), gold (8-10)
    'va_drummond_lake': pk.make_ramp(['#40222A', '#764834', '#8E6A66', '#9490B6', '#B4B4D8', '#E2C6D2', '#FCD8B8', '#FFEDCC']),
    # the tea itself, where a tree shades the sky from the water: plum-brown (0-2), red-brown (3-5), amber (6-10)
    'va_drummond_tea': pk.make_ramp(['#22162A', '#3E2630', '#644238', '#8A5E3E', '#B48A50', '#E6BC78']),
    # cypress bark: plum shade (0-2), grey-cinnamon (3-6), low sun (7-10)
    'va_drummond_bark': pk.make_ramp(['#2A2038', '#4E3E50', '#7C6260', '#AC8C78', '#E2C09C', '#FFEBC6']),
    # new cypress needles: blue-green shade (0-2), soft spring green (3-6), sunlit yellow-green (7-10)
    'va_drummond_leaf': pk.make_ramp(['#1C343E', '#2C5646', '#528244', '#8CB04E', '#C6D878', '#F2F0B4']),
    # needles upside down in tea-dark water
    'va_drummond_mirror': pk.make_ramp(['#241A2C', '#3A3030', '#585232', '#82803E', '#B4B060']),
})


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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
            im[on] = colours(name, whole(s, 2))[on]


# ---- air and water

def sky(P):
    """The early sky: blue high up, lilac, rose, then the gold of a sun still behind the far woods."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['glow']
    s = s + 1.7 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.40 * r)) ** 2)
    return colours('va_sky', whole(s, 3))


def far_woods(P):
    """The far shore: (mask, step of va_ridge): one low soft line of woods, paler toward its foot."""
    line = np.round(P['shore'] - curve(P['woods'], XX))
    on = (YY >= line) & (YY < P['shore'])
    return on, whole(4.0 + 0.6 * (YY - line), 2)


def lake(P):
    """The glassy water as steps of va_drummond_lake: the sky turned over, gold far off, then rose, lilac and blue, until
    the water's own tea-brown shows near us; with a few long level strokes."""
    d = np.clip((YY - P['shore']) / (63.0 - P['shore']), 0, 1)
    s = np.interp(d, [0, 0.10, 0.24, 0.42, 0.62, 0.80, 1], [8.6, 7.9, 6.5, 5.1, 3.7, 2.0, 0.8])
    warm = np.exp(-((XX - P['glow'][0]) / (9 + 7 * d)) ** 2)
    s = s + 1.1 * warm * (1 - d) - 0.4 * np.abs(XX - P['glow'][0]) / 40
    for x0, x1, y, lift in P['strokes']:
        s = s + lift * ((YY == y) & (XX >= x0) & (XX <= x1))
    return whole(s, 2)


def mist(p, row, deep, seed=0, way=1):
    """How thick the mist is at pose p, 0..1 per pixel: a band about `row` whose swells drift one length a loop."""
    u = 2 * math.pi * (XX / 64.0 - way * p / BEATS)
    r = row + 1.3 * np.sin(u + seed) + 0.6 * np.sin(2 * u + 1.7 * seed)
    d = deep * (1 + 0.34 * np.sin(u + 1.9 + seed))
    return ease(1 - np.abs(YY - r) / d)


# ---- the cypresses

def trunk(T, pts, foot, flare, seed=0, light=0.0):
    """A bald cypress's trunk: pts (x, row, width) from the top down to the last row above the water. Below it widens
    into a fluted foot: flare (first row, width at the water, columns the foot's middle moves). Ribs follow the bark
    up from the toes, the sun's side is lit, and the toes reach the water at unlike rows."""
    ys = [q[1] for q in pts]
    cx, w = np.interp(YY, ys, [q[0] for q in pts]), np.interp(YY, ys, [q[2] for q in pts])
    f = np.clip((YY - flare[0]) / (foot - flare[0]), 0, 1)
    w, cx = w + (flare[1] - w) * (f ** 1.7 if flare[1] < 8 else 0.36 * f ** 1.5 + 0.64 * f ** 5.0), cx + flare[2] * f ** 2
    u = (XX - cx) / (w / 2)
    toes = foot - np.round(flare[1] / 13 * u ** 2 + 0.7 * np.abs(np.sin(2.6 * u + seed))) * (flare[1] > 8)
    on = (np.abs(XX - cx) <= w / 2) & (YY >= ys[0]) & (YY <= toes)
    s = 4.3 + 1.9 * u + light
    ribs = vn(u * 3.6 + 20, YY * 0.07 + seed, 1.0, seed)
    s = s + (1.4 + 3.4 * f * (flare[1] > 17)) * (ribs - 0.5) * 1.5
    s = np.where((u < -0.62) & (u > -0.86), s - 0.9, s)
    s = np.where((np.abs(u + 0.76) < 0.08) & (f > 0.5) & (flare[1] > 17), s + 1.5, s)
    for g in (-0.50, 0.02, 0.46) if flare[1] > 17 else (-0.36, 0.30):                                     # the deep folds between the buttresses
        s = np.where((np.abs(u - g - 0.08 * np.sin(seed + 9 * g)) < 0.09) & (f > 0.30 + 0.25 * abs(g)) & (flare[1] > 8),
                     s - 2.3, s)
    s = np.where(YY > toes - 0.5, s - 1.3, s)
    T.put(on, 'va_drummond_bark', whole(np.clip(s, 0.9 if flare[1] > 8 else 3.6, 9.4)))


def limb(T, pts, step=4.0):
    """A crooked limb: pts (x, row, width), shaded underneath."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        steep = abs(y1 - y0) > abs(x1 - x0)
        for i in range(n + 1):
            f = i / n
            x, y, k = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, max(1, int(round(w0 + (w1 - w0) * f)))
            for j in range(k):
                d = j - (k - 1) // 2
                T.dot(x + d * steep, y + d * (not steep), 'va_drummond_bark', step + (1.4 * d if steep else -1.6 * d))


def spray(T, x, y, rx, ry, seed=0, light=0.0):
    """One cloud of new cypress needles: a dark ragged body, then small flat tufts over it, lit above and on the sun's
    side, with notches of sky along its edge."""
    u, v = (XX - x) / rx, (YY - y) / ry
    on = np.hypot(u, v) < 0.62 + 0.55 * vn(XX * 1.2, YY * 1.1, 1.7, seed)
    T.put(on, 'va_drummond_leaf', whole(2.4 + light + 0.8 * u - 0.8 * v))
    n = max(4, int(rx * ry * 1.05))
    spots = sorted(((float(_hash(i, 1, seed)), float(_hash(i, 2, seed)), i) for i in range(n)), key=lambda q: -q[1])
    for a, r, i in spots:
        ang, rad = 2 * math.pi * (a + i * 0.618), 0.95 * math.sqrt((i + 0.4) / n)
        px, py = x + rx * rad * math.cos(ang), y + ry * rad * math.sin(ang)
        tone = 5.0 + light + 1.5 * (px - x) / rx - 1.9 * (py - y) / ry + 0.9 * (r - 0.5)
        w = 1 + (a > 0.45)
        for dx in range(-(w // 2), w - w // 2 + 1):
            T.dot(px + dx, py, 'va_drummond_leaf', float(whole(min(8.4, tone + 0.5 * dx))))
        T.dot(px, py + 1, 'va_drummond_leaf', float(whole(tone - 1.8)))


def cypress(t):
    T = Tones()
    for x, y, rx, ry in t.get('behind', ()):
        spray(T, x, y, rx, ry, int(x * 3 + y), -1.2)
    for pts in t['limbs']:
        limb(T, pts)
    trunk(T, t['trunk'], t['foot'], t['flare'], t.get('seed', 0), t.get('light', 0))
    for x, y, rx, ry in t['tufts']:
        spray(T, x, y, rx, ry, int(x * 5 + y))
    for _ in range(2):                                                # no lone specks of leaf
        there = np.pad(T.step >= 0, 1).astype(int)
        near = sum(np.roll(there, q, (0, 1)) for q in ((0, 1), (0, -1), (1, 0), (-1, 0)))[1:-1, 1:-1]
        T.step[(T.name == T.index('va_drummond_leaf')) & (near < 2)] = -1
        T.name[T.step < 0] = -1
    return T


def mirrored(T, foot, squash, slip):
    """The tree upside down in the water: (mask, ramp index, step). Each column turns over at its own lowest bark, and
    each pair of rows is slipped sideways by slip."""
    col = np.clip((XX + slip).astype(int), 0, N - 1)
    bark = (T.name == T.index('va_drummond_bark')) & (T.step >= 0)
    low = np.where(bark.any(0), N - 1 - np.argmax(bark[::-1], 0), 0)
    turn = np.where(low > foot - 6, low, foot)[col]
    j = YY - turn - 1
    src = np.round(turn - j / squash).astype(int)
    ok = (j >= 0) & (src >= 0)
    src = np.clip(src, 0, N - 1)
    return ok & (T.step[src, col] >= 0), T.name[src, col], T.step[src, col]


def lay_mirror(im, P, t, T, slip):
    on, name, step = mirrored(T, t['foot'], P['squash'], slip)
    deep = np.clip((YY - P['shore']) / (63.0 - P['shore']), 0, 1)
    green = on & (name == T.index('va_drummond_leaf'))
    a = np.clip(0.50 + 0.022 * (YY - t['foot']) + 0.16 * deep, 0, 0.88)
    first = on & ~np.roll(on, 1, 0) & (np.floor(XX / 3) % 3 != 1)     # a soft, broken seam where bark meets water
    a = np.where(first, 0.42, a)[..., None]
    wood = colours('va_drummond_tea', whole(0.6 + 0.62 * step + 0.8 * (1 - deep), 2))
    leaf = colours('va_drummond_mirror', whole(0.8 + 0.85 * step + 1.0 * (1 - deep), 2))
    for m, c in ((on & ~green, wood), (green, leaf)):
        im[m] = (im * (1 - a) + c * a)[m]


def shoreline(im, P, t):
    """A short broken ripple just off each side of a big foot, hardly lighter than the water there."""
    x0 = np.interp(t['foot'], [q[1] for q in t['trunk']], [q[0] for q in t['trunk']]) + t['flare'][2]
    half = t['flare'][1] / 2
    if half < 6:
        return
    pale = colours('va_drummond_lake', whole(lake(P) + 0.6, 2))
    for x in (x0 - half - 3, x0 - half - 2, x0 + half + 1, x0 + half + 2, x0 + half + 4):
        x, y = int(round(x)), t['foot'] + (x > x0)
        if 0 <= x < N:
            im[y, x] = pale[y, x]


# ---- near us: two perches and the warblers

def perches(P):
    """A leafy bough reaching in over the water from the left edge, and a dead limb leaning out of it on the right."""
    T = Tones()
    bx, by = P['bough']
    limb(T, [(bx - 15, by - 2, 2), (bx - 5, by - 1, 2), (bx + 1, by, 1), (bx + 5, by + 2, 1)], 3.2)
    for dx, dy, rx, ry in P['sprays']:
        spray(T, bx + dx, by + dy, rx, ry, int(40 + dx), 0.9)
    for pts in P['snag']:
        limb(T, pts, 4.6)
    return T


# a prothonotary warbler: golden head and breast, olive nape, slate wing and tail, fine dark bill
BIRD = {'Y': '#FFE45A', 'y': '#FFC91C', 'a': '#E09A20', 'o': '#8C9434', 'G': '#7F96B8', 'g': '#5E7498', 'd': '#34406A',
        'k': '#1A1228', 'b': '#2C2238', 'B': '#43344A', 'l': '#33263A'}
# standing, the toes in the last row but one and LEG columns in, with the tail hanging past the perch
LEG = 5
PERCH = ['....oyy...',
         '...oykybB.',
         '...oyyy...',
         '..ggyYyy..',
         '..gGgyyy..',
         '.dgGgya...',
         '.dg..l....',
         'dd...l....',
         'd.........']
FLY = {'up': ['.gg........',
              '.dgg..d....',
              '..dGgdoyy..',
              '...gGyykybB',
              '.ooyyyyyy..',
              'ddoyYyya...',
              'd...ya.....'],
       'down': ['......oyy..',
                '.....oykybB',
                '..oooyyyy..',
                'ddogGgyYy..',
                'd..dGggya..',
                '...dgg.dg..',
                '..dgg......']}


def stand(T, x):
    """Where a bird's toes touch at column x of the perches: (x, row just above the bark)."""
    bark = (T.name[:, x] == T.index('va_drummond_bark')) & (T.step[:, x] >= 0)
    return x, int(np.argmax(bark)) - 1


def lerp(a, b, f):
    return a + (b - a) * f


def warblers(P, T, p):
    """The two birds at pose p: (sprite, left column, lowest row, facing right), far to near. The left one crosses to the
    dead limb; a while later the other crosses back; the first hops along to its place, and all is as it was."""
    left, inner, outer = (stand(T, x) for x in P['toes'])

    def perched(at, right):
        return PERCH, at[0] - (LEG if right else len(PERCH[0]) - 1 - LEG), at[1] + 1, right

    def flight(a, b, f, right, q, arc):
        x, y = lerp(a[0], b[0], f) - 5, lerp(a[1], b[1], f) - 1 + arc * math.sin(math.pi * f)
        return FLY['up' if q % 2 else 'down'], int(round(x)), int(round(y)), right

    if p < 6:
        one = perched(left, True)
    elif p < 13:
        one = flight(left, inner, (p - 5) / 8, True, p, 3.0)
    elif p < 29:
        one = perched(inner, p < 15)
    elif p == 29:
        one = flight(inner, outer, 0.5, True, 1, -2.0)
    else:
        one = perched(outer, p < 31)
    if p < 19:
        two = perched(outer, 12 < p < 17)
    elif p < 27:
        two = flight(outer, left, (p - 18) / 9, False, p, -8.0)
    else:
        two = perched(left, p > 28)
    return [one, two]


def lay_bird(im, rows, x0, foot, right):
    for j, row in enumerate(rows):
        row = row if right else row[::-1]
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch in BIRD and 0 <= x < N and 0 <= y < N:
                im[y, x] = arr(BIRD[ch])


PLAN = {
    True: dict(bough=(9, 55), toes=(5, 43, 53),
                snag=[[(64, 50, 3), (57, 54, 3), (51, 57, 2), (38, 62, 2)]], sprays=[(-8, 3, 4.6, 2.2), (0, 4, 4.4, 2.0)],
        sky=[(0, 1.8), (9, 2.8), (18, 4.2), (26, 5.8), (34, 7.3)], glow=(40, 33, 20), shore=34, squash=0.8,
        woods=[(0, 4.4), (12, 3.6), (26, 3.0), (38, 2.4), (50, 3.2), (64, 5.0)],
        strokes=[(30, 46, 45, 0.8), (40, 63, 50, 1.0), (0, 9, 52, 1.0), (26, 41, 56, 1.0), (44, 55, 59, 0.8)],
        trees=[
            dict(foot=36, trunk=[(4, 28, 1), (4.4, 36, 1.2)], flare=(34, 2, 0), light=0.8, haze=0.35, limbs=[],
                 tufts=[(2.4, 29, 2.2, 1.3), (5.6, 27.4, 2.4, 1.4)]),
            dict(foot=37, trunk=[(38, 17, 1), (38.8, 27, 1.6), (39.2, 37, 2)], flare=(27, 4.4, 0.2), light=0.8,
                 limbs=[[(38, 25, 1), (35, 23, 1)], [(39, 28, 1), (43, 24, 1)]],
                 behind=[(39, 20, 3.2, 2.4)],
                 tufts=[(35.2, 22.4, 3.2, 1.8), (43.2, 23.4, 3.0, 1.7), (41.4, 19, 3.4, 2.0), (38, 17.2, 3.2, 1.8)]),
            dict(foot=41, trunk=[(51.4, 6, 1.6), (52, 18, 2.6), (55, 30, 3.8), (55.4, 41, 4.4)], flare=(26, 15, 0.4), seed=2,
                 limbs=[[(52, 18, 2), (48, 14, 1), (46, 12, 1)], [(54, 24, 2), (58, 18, 1), (60, 16, 1)],
                        [(52, 13, 1), (55, 8, 1), (57, 7, 1)], [(54, 27, 1), (50, 24, 1)]],
                 behind=[(51, 10, 3.6, 3)],
                 tufts=[(46, 12, 3.6, 2.6), (60, 14.6, 3.8, 2.8), (57.4, 6.6, 3.8, 2.4), (51, 4.4, 4.2, 2.8),
                        (48.6, 23, 2.6, 1.6)]),
            dict(foot=47, trunk=[(25, 3, 3), (24, 12, 4.6), (21.4, 28, 6), (20.4, 47, 7)], flare=(24, 25, -0.4), seed=5,
                 limbs=[[(23, 19, 3), (17, 13, 2), (13, 11, 2), (8, 7, 1)], [(24, 15, 3), (29, 9, 2), (33, 7, 1)],
                        [(22, 24, 2), (27, 20, 1), (30, 18, 1)], [(21, 26, 1), (16, 22, 1), (14, 22, 1)]],
                 behind=[(19, 6, 6, 4), (27, 5, 5, 3.6)],
                 tufts=[(7, 7, 5, 3.2), (13.6, 10, 3.8, 2.4), (33, 7.6, 4.6, 3), (30.4, 17, 3.2, 2), (14, 3.4, 5, 2.8),
                        (23, 2.4, 6, 3), (30.6, 3, 4, 2.4), (12.4, 21.6, 2.8, 1.6)])]),
    False: dict(bough=(13, 59), toes=(11, 36, 47),
                snag=[[(64, 54, 3), (56, 57, 3), (47, 60, 2), (32, 63, 2)]], sprays=[(-11, 2, 4.6, 2.2), (-3, 3.6, 4.2, 1.8)],
        sky=[(0, 2.1), (4, 2.5), (14, 3.3), (24, 4.7), (32, 6.1), (39, 7.3)], glow=(38, 38, 20), shore=39, squash=0.8,
        woods=[(0, 4.0), (12, 3.6), (26, 3.0), (38, 2.4), (50, 3.2), (64, 4.6)],
        strokes=[(30, 46, 47, 0.8), (40, 63, 52, 1.0), (0, 9, 54, 1.0), (26, 41, 57, 1.0)],
        trees=[
            dict(foot=41, trunk=[(37, 33, 1), (36.6, 41, 1.2)], flare=(39, 2, 0), light=0.8, haze=0.35, limbs=[],
                 tufts=[(39.2, 35.2, 1.8, 1.2), (34.8, 34.2, 1.8, 1.2), (37, 32.2, 2.6, 1.5)]),
            dict(foot=43, trunk=[(21.8, 28, 1), (22.2, 35, 1.8), (22.6, 43, 2)], flare=(33, 4.0, 0.5), light=0.6,
                 limbs=[[(22, 36, 1), (18, 32, 1), (17, 32, 1)], [(22, 37, 1), (27, 33, 1)]],
                 behind=[(21.6, 30.4, 3.4, 2.2)],
                 tufts=[(17, 31.6, 3.2, 1.8), (27.2, 32.6, 3.2, 1.7), (24, 29.2, 3.4, 1.8), (20, 28.0, 3.2, 1.6)]),
            dict(foot=46, trunk=[(8.6, 16, 1.8), (8, 26, 3), (7.4, 46, 4.2)], flare=(27, 15, 0), seed=2,
                 limbs=[[(7, 28, 2), (11, 23, 1)], [(7, 24, 1), (3, 19, 1)]],
                 tufts=[(11, 22, 3, 2), (3, 18, 4, 2.6), (8, 14, 4.4, 2.8)]),
            dict(foot=49, trunk=[(54, 4, 2), (55, 14, 3.4), (53, 30, 4.6), (52, 49, 5.6)], flare=(29, 19, -0.4), seed=5,
                 limbs=[[(55, 19, 2), (60, 13, 1)], [(54, 15, 2), (50, 11, 1)]],
                 tufts=[(60, 11.4, 4.6, 3), (51.2, 10, 3.2, 2.2), (59, 5, 4.6, 2.8), (53.6, 3.6, 4.4, 2.6)])]),
}
_STILL = {}


def slips(p):
    """Sideways slip of the mirror at pose p: each pair of rows leans one pixel and back, once a loop, at its own time."""
    pair = np.floor(YY / 2)
    ph = _hash(0 * XX, pair, 21)
    v = np.sin(2 * math.pi * (p / BEATS + ph))
    return np.where(_hash(0 * XX, pair, 33) < 0.45, np.where(v > 0.5, 1, 0), 0)


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        on, s = far_woods(P)
        im[on] = colours('va_ridge', s)[on]
        w = YY >= P['shore']
        im[w] = colours('va_drummond_lake', lake(P))[w]
        _STILL[art] = im, [(t, cypress(t)) for t in P['trees']], perches(P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, trees, near = still(art)
    im = back.copy()
    slip = slips(p)
    for i in (0, 1):                                                  # mist on the far shore, then a thinner, nearer band
        m = whole((0.75, 0.55)[i] * mist(p, P['shore'] + 5 * i, 4.0 - 1.6 * i, 1 + i, 1 - 2 * i), 8)[..., None]
        im = im * (1 - m) + colours('va_sky', 8.6 + 0 * XX) * m
    before = im.copy()
    for t, T in trees:
        lay_mirror(im, P, t, T, slip)
        shoreline(im, P, t)
        if 'haze' in t:
            im = im * (1 - t['haze']) + before * t['haze']
    for t, T in trees:
        before = im.copy()
        T.lay(im)
        im = im * (1 - t.get('haze', 0)) + before * t.get('haze', 0)
    near.lay(im)
    for bird in warblers(P, near, p):
        lay_bird(im, *bird)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lake')


if __name__ == '__main__':
    skies = {'morning': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
