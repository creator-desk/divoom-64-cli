"""maligne-lake: a tour boat draws a long wake down green Maligne Lake, between walls of rock and snow, past a boathouse and two loons, for the Alberta series on a 64x64 LED panel.

The picture. Late afternoon, the sun low on the left. A long lake, deep green near us and pale jade far off, narrows away between two mountain walls: the left one in its own shade, the right one in warm light, with snow in the gullies. Both shores are
plain, unbroken forest from our feet to the far end; nothing stands in the water. On the near shore, at the left, is a boathouse: dark log walls under a broad low faded-red roof, on posts over the water, with a short level dock and a rowing boat.
A low cream tour boat with a row of windows and a red stripe is well out on the lake, and two loons rest in the near water. The mountains' outlines, the boat and its colours are invented; no name or lettering stands anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The boat comes out from behind the boathouse and goes down the lake, two thin lines of wake opening behind it. It leaves on the right, the wake spreads and fades, and the
water rocks the reflections as it passes. One loon dips its bill, dives, and comes up where it was. Only when the lake is calm does the boat come again.

Scale. The eye is about 5 m above the water, so one metre is (row - horizon) / 5 px: the boathouse is about 7.5 m long with walls of 2.8 m and the boat about 8 m. The loons are drawn half as large again as life, the smallest size at which the
thick bill and the checked back still show.

The face. The walls stand at the sides and the far end of the lake is low, so the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Colours and painting helpers are the opener's (moraine_lake_canoes.py); the ab_maligne_* ramps are this lake's own.
Helpers others may want: wall (a mountain wall from a skyline and hand-laid ribs), mirrored (the finished picture turned over on the lake's own ramp), wake, boathouse, BOATS, LOONS."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'maligne-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Maligne Lake", "category": "nature",
        "description": "A little tour boat draws a long wake down green Maligne Lake in Alberta, between walls of rock and snow, past an old boathouse and two loons. "
                       "#alberta #loon #pixelart"}
TEXT = ('#06264E', '#5A1030')         # the series' dark pair

# Ramps: shadow (0) to full light (10). The series' own, then this lake's.
pk.register_ramps({
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # faded red paint of an elevator or a barn: plum (0-1), maroon (2-3), faded red (4-6), chalky rose (7-8), pale (9-10)
    'ab_barn_red': pk.make_ramp(['#321240', '#6A2246', '#A64248', '#D0705E', '#F0AC8E', '#FFE4CC']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'ab_plank': pk.make_ramp(['#321842', '#6A3444', '#A86644', '#DC9C5C', '#FACC90', '#FFF0D0']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # scree and river gravel: violet grey (0-2), taupe (3-5), sand grey (6-7), cream (8-10)
    'ab_scree': pk.make_ramp(['#3C406E', '#646490', '#988CA0', '#C6B0A6', '#E8D2B4', '#FFF2D6']),
    # late-afternoon sky: soft blue (0-2), pale blue (3-5), pearl (6-7), peach cream (8-10)
    'ab_maligne_sky': pk.make_ramp(['#5A96E0', '#84B6EE', '#B2D4F4', '#DCE6EE', '#FBE4C6', '#FFF0CC']),
    # rock in low light: blue violet shade (0-2), mauve grey (3-5), apricot grey (6), warm cream (7-8), pale gold (9-10)
    'ab_maligne_rock': pk.make_ramp(['#28346C', '#4C5C9A', '#8486B2', '#C8A6A0', '#F2CC9C', '#FFEFC6']),
    # the far end of the valley, in haze: blue (0-2), lilac blue (3-5), rose cream (6-8), cream (9-10)
    'ab_maligne_haze': pk.make_ramp(['#5070B0', '#7896CC', '#A6B8DC', '#D4C8D4', '#F8DCC0', '#FFF2D8']),
    # the lake: ink green (0-1), deep green (2-3), green (4-5), jade (6-7), pale jade (8), shine (9-10)
    'ab_maligne_lake': pk.make_ramp(['#062C46', '#0A4C5C', '#127A70', '#3EA892', '#9CDAC6', '#FAF8DC']),
    # forest at the far end, in haze: slate teal to pale blue green
    'ab_maligne_far': pk.make_ramp(['#1C4866', '#34688A', '#5C92A4', '#94BCC0', '#D0E0D8']),
    # forest in sun: the spruce ramp warmed for the sunny shore
    'ab_maligne_wood': pk.make_ramp(['#0A2444', '#0E4650', '#1C6C50', '#4C9450', '#A0BC5C', '#ECE290']),
})
FINE = ('ab_maligne_sky',)             # ramps laid in quarter steps; the others in half steps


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='ab_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the mountains and the shores

def wall(T, crest, foot, folds, lit, dark, ramp='ab_maligne_rock', snow=(), seed=4, beds=1.0):
    """A mountain wall. crest: its skyline as (column, row) points. folds: from left to right, pairs of hand-laid lines of (column, row) points, first a gully, then the rib that follows it: from the gully to the rib lies a flank turned to the low
    sun (`lit`), from the rib to the next gully one turned away (`dark`). The lines bend, fan out and meet at the top. snow: hand-laid (polygon, step) pieces in the gullies and on the ledges, cut off at the skyline; pieces under step 5 lie in shade and take the haze ramp's lilac."""
    top = np.interp(XX, *zip(*crest)) + np.round(0.9 * (vn(XX, 0 * XX, 4.0, seed) - 0.5))
    on = (YY >= top) & (YY <= foot)
    s = np.full((N, N), float(dark))
    for i, (gully, rib) in enumerate(folds):
        a, b = (np.interp(YY, [q[1] for q in path], [q[0] for q in path]) + 1.2 * (vn(0 * XX + 9 * i + k, np.floor(YY / 2) * 2, 3.0, seed + i) - 0.5) for k, path in enumerate((gully, rib)))
        s = np.where((XX >= a) & (XX < b), lit + (0.0, -0.8, 0.5, -0.4)[i % 4], np.where(XX >= b, dark + (0.5, -0.3, 0.8, 0.1)[i % 4], s))
    bed = np.mod(YY - np.round(0.25 * XX) + seed, 5)                          # broken ledges, dipping a little
    run = vn(XX, np.floor((YY - np.round(0.25 * XX)) / 5) * 7, 3.2, seed + 7)
    s = s + beds * (0.9 * ((bed == 0) & (run > 0.5)) - 0.9 * ((bed == 1) & (run > 0.5)))
    T.put(on, ramp, whole(s, 1))
    for pts, step in snow:
        T.put(on & poly(pts, 0.8 * (vn(XX, YY, 1.5, seed + 3) - 0.5)), 'ab_snow' if step > 5 else 'ab_maligne_haze', step)


def forest(T, tops, shore, ramp, light, seed=2, gap=0.5):
    """The plain forest along one shore, unbroken from end to end. tops: its upper edge, shore: the waterline, both as (column, row) points. Pointed crowns that widen downward stand in three ranks, the far one highest and palest; they grow toward
    us, each lit on its left side with a dark foot. gap: the space between two crowns as a share of their height."""
    xs = [q[0] for q in shore]
    inside = (XX >= min(xs)) & (XX <= max(xs))
    b = np.floor(np.interp(XX, *zip(*shore)) + 0.5)
    tall_at = lambda x: max(1.0, float(np.interp(x, *zip(*shore)) - np.interp(x, *zip(*tops))))     # noqa: E731
    mid = np.interp(XX, *zip(*tops)) + 0.45 * (b - np.interp(XX, *zip(*tops)))
    thin = b - np.interp(XX, *zip(*tops)) < 4.6
    T.put(inside & ~thin & (YY >= np.floor(mid)) & (YY <= b), ramp, max(0.4, light - 1.8))
    T.put(inside & thin & (YY >= np.floor(mid)) & (YY <= b), 'ab_maligne_far', 1.6)
    for k, (up, size) in enumerate(((1.0, 0.62), (0.72, 0.56), (0.46, 0.46))):
        x, i = min(xs) + 0.3 * k, 0
        while x <= max(xs) + 1:
            tall = tall_at(x)
            h = float(_hash(i * 1.0, k * 1.0, seed))
            high = max(1.6, tall * size * (0.82 + 0.4 * h))
            foot = float(np.interp(x, *zip(*shore)))
            tip = foot - tall * up + tall * 0.16 * (h - 0.5)
            j = np.floor(YY - tip + 0.5)
            half = np.minimum(0.30 * j, 0.30 * high) + 0.4 - 0.4 * (np.mod(j, 3) == 0) * (j > 1)         # a notch under every bough
            on = inside & (j >= 0) & (j <= high) & (np.abs(XX - round(x)) <= half) & (YY <= b)
            if tall < 4.6:                                                   # the far end of the lake stands in haze
                T.put(on, 'ab_maligne_far', whole(np.clip(3.4 - 1.1 * (tall - 1.4) + 0.8 * (h - 0.5), 0, 4), 2))
                x, i = x + 1.4, i + 1
                continue
            here = 'ab_spruce' if tall < 7.2 else ramp                       # then in cooler green, before the full sun
            T.put(on, here, whole(np.clip((4.0 if here != ramp else light) - 0.7 * k + 0.9 * (h - 0.5) + 1.4 * (XX < round(x)) + 0.9 * (j < 1) - 1.5 * (XX > round(x)) - 1.2 * (j > 0.75 * high), 0.3, 10), 1))
            x += max(1.2, gap * high * (0.75 + 0.5 * float(_hash(i + 0.5, k + 7.0, seed))))
            i += 1


# ---- the lake

def mirrored(T, P, p):
    """The lake: one ramp from pale jade at its far end to deep green near us, holding the finished picture above it turned over, as level pieces on the same ramp. Where the boat's swell passes, pairs of rows slip aside by a pixel or two."""
    ramp = 'ab_maligne_lake'
    im = np.zeros((N, N, 3))
    T.lay(im)
    lum = im @ np.array([0.299, 0.587, 0.114]) / 255
    shore = np.round(np.interp(XX, *zip(*P['water'])))
    here = YY > shore
    d = YY - shore
    q = (YY - P['far']) / (N - P['far'])
    base = np.interp(YY - P['far'], [1, 3, 6, 11, 20, 35], P['tones'])
    pair = np.floor(YY / 2)
    slip = np.round(1.6 * (_hash(pair, 0 * pair + 3, 5) - 0.5) + P['swell'] * rocking(P, p) * np.where(pair % 2 == 0, 1.5, -1.5))
    col = np.clip(XX + slip, 0, N - 1).astype(int)
    row = np.clip(shore - d * P['press'], 0, N - 1).astype(int)
    seen = sum(lum[row, np.clip(col + i, 0, N - 1)] for i in (-3, -2, -1, 0, 1, 2, 3)) / 7     # smeared along the row into level pieces
    s = base + np.round(np.clip(np.where(seen < 0.5, 8.0, 2.4) * (seen - 0.5), -3.0, 1.0), 0) * np.clip(1 - 0.8 * q, 0.2, 1)
    n = vn((XX + slip) / 7.0, YY, 1.0, 8)
    s = s + 0.9 * (n > 0.70) - 0.8 * (n < 0.26)
    T.put(here, ramp, whole(np.clip(s, 0.6, 9.0), 2))
    for c in range(N):                                                      # a thin gravel shore, sunlit on the right, so that wood and water part
        if float(vn(c * 1.0, 0.0, 2.6, 21)) > 0.24:
            T.dot(c, shore[0, c], 'ab_scree', 7.6 if c > P['sunny'] else 3.4)


def rocking(P, p):
    """How strongly the boat's swell rocks each row at the pose p: it leaves the boat's path as the boat goes by and runs toward us, about 2.2 rows a pose, growing weaker."""
    t = (p + START) % BEATS
    n = t - 5
    front = P['path'][0][1] + 2 + 1.7 * n
    return np.where(n > 0, np.exp(-((YY - front) / 4.0) ** 2) * np.clip(1.15 - n / 22, 0, 1), 0)


# ---- the tour boat and its wake

START = 17                            # the boat's pose on its lap in frame 0
STEP = 2                              # columns a pose
GONE = 26                             # the pose at which its stern leaves the panel

# an invented tour boat, going right: C cream, c cream in shade, W glass, v a post between panes, R the red stripe, d dark hull, l a lit deck
BOATS = {14: ['...CCCCCCCC...',
              '...vWWvWWvWW..',
              '...cWWcWWcWWc.',
              'CCCCCCCCCCCCCC',
              'RRRRRRRRRRRRR.',
              '.dddddddddd...'],
         11: ['..CCCCCCC..',
              '..vWWvWWv..',
              'CCCCCCCCCCC',
              'RRRRRRRRRR.',
              '.dddddddd..']}


def boat_at(P, p):
    """The boat at the pose p: the column of its stern and the row of its waterline; its lap starts hidden behind the boathouse."""
    t = (p + START) % BEATS
    (x0, y0), (x1, y1) = P['path']
    x = x0 - P['long'] + STEP * t
    return t, x, int(math.floor(y0 + (y1 - y0) * (x + P['long'] - x0) / (x1 - x0) + 0.5))


def tour_boat(T, P, p):
    t, x, y = boat_at(P, p)
    if x >= N:
        return
    T.sprite(BOATS[P['long']], x, y, dict(C=('ab_white', 7.6), c=('ab_white', 5.6), W=('ab_steel', 5.0), v=('ab_white', 4.4), R=('ab_red', 5.4), d=('ab_maligne_lake', 0.8)))
    for i in range(2, P['long'] - 3):                                       # its own pale light in the water, broken
        if (i + x // 2) % 5 not in (0, 3):
            T.dot(x + i, y + 1, 'ab_maligne_lake', 7.2)


def wake(T, P, p):
    """The wake: from every place the stern has passed two ripples run apart, one toward us and, foreshortened, one away. Each is a thin pale line that widens, dims and breaks up with age; between them lie level ripples. All of it has faded before
    the boat comes again."""
    t, x, y = boat_at(P, p)
    calm = 1 - float(ease((t - GONE + 3) / 8.0))
    (x0, y0), (x1, y1) = P['path']
    for c in range(max(0, x0 - 2), min(N, x + 1)):
        back = (x - c) / STEP                                               # poses since the stern was here
        fade = max(0.0, 1 - back / 24.0) ** 0.55 * calm
        if fade <= 0.08:
            continue
        line = y0 + (y1 - y0) * (c - x0) / (x1 - x0)
        r, f = math.floor(line + P['open'][0] * back + 0.5), math.floor(line - P['open'][1] * back + 0.5)
        n = float(vn(c * 1.0, 5.0, 2.4, 6))
        x2, y2 = P['skiff']
        if c < x2 + 11 and r > y2 - 5:                                      # it dies before it reaches the rowing boat
            fade *= 0.35
        for at, to in ((r, 9.4), (f, 9.2)):                                 # raised toward one pale tone, so both lines show on dark and on pale water
            if back < 13 or n > 0.016 * back:
                lift(T, c, at, fade, to)
        lift(T, c, f - 1, 0.5 * fade, 3.4)                                  # a darker row beyond the far line sets it off
        if back > 8 and n > 0.3:
            lift(T, c, r + 1, 0.4 * fade, 8.4)
        elif back <= 8:
            lift(T, c, r + 1, 0.35 * fade, 1.0)
        for j in range(f + 1, r):                                           # between the arms the water is smoothed dark, with level ripples
            lift(T, c, j, 0.75 * fade, 7.4 if j % 2 == 0 and float(vn(c / 3.4 + 7 * j, j * 1.0, 1.0, 3)) > 0.66 else 2.8)


def lift(T, x, y, share, to):
    """Bring one pixel of the lake a share of the way to another step of the lake's own ramp; nothing else is touched."""
    if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] == 'ab_maligne_lake':
        T.step[y, x] += (to - T.step[y, x]) * share


# ---- the boathouse

def box(T, x0, y0, x1, y1, name, step):
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)


def boathouse(T, B):
    """The boathouse seen from the lake: the long log wall and the near slope of its roof toward us, the gable with the open boat door to the right. Everything is set from the deck's row `deck`, which is level for its whole length."""
    D, a, b, c, w, r = (B[k] for k in ('deck', 'left', 'corner', 'right', 'wall', 'rise'))
    mid = (b + c) / 2 + 0.5
    eave = D - w - 1
    ridge = eave - r
    # the gable end, turned from the sun
    T.put(poly([(b, D + 0.4), (b, eave), (mid, ridge), (c + 1, eave), (c + 1, D + 0.4)]), 'ab_timber', whole(2.2 - 0.9 * (YY % 2 == D % 2), 2))
    # the long wall, logs with paler upper sides
    box(T, a, eave, b - 1, D - 1, 'ab_plank', 2.4)
    for y in range(eave + 1, D):
        if (D - y) % 2 == 0:
            box(T, a, y, b - 1, y, 'ab_plank', 3.6)
    box(T, a, eave + 1, b - 1, eave + 1, 'ab_plank', 0.6)                    # the eaves' shade
    for x0, x1 in B['panes']:
        box(T, x0, eave + 3, x1, eave + 3 + B['pane'], 'ab_steel', 6.8)
        box(T, x0, eave + 3, x1, eave + 3, 'ab_steel', 5.2)
        box(T, x0, eave + 4 + B['pane'], x1, eave + 4 + B['pane'], 'ab_plank', 6.4)
    # the roof: a broad slope toward us, its ridge and eaves level
    near = poly([(a - 2, eave + 1.2), (a + B['lean'], ridge), (mid + 0.5, ridge), (b + 0.6, eave + 1.2)])
    T.put(near, 'ab_barn_red', whole(5.0 - 0.8 * (np.mod(YY - ridge, 2) == 1) * (vn(XX, YY * 3, 3.0, 4) > 0.35) + 0.6 * (vn(XX, YY, 3.4, 12) > 0.66), 2))
    box(T, a + B['lean'], math.floor(ridge) , math.floor(mid), math.floor(ridge), 'ab_barn_red', 7.0)
    for x, y in pk.line(math.floor(mid), math.floor(ridge), c + 2, eave + 1):     # the far slope is only its edge
        T.dot(x, y, 'ab_barn_red', 5.4)
        T.dot(x - 1, y + 1, 'ab_barn_red', 1.6)
    # the deck and dock, level, over the posts
    box(T, 0, D + 1, B['end'], B['deep'] - 1, 'ab_maligne_lake', 0.6)
    for x in B['posts']:
        box(T, x, D + 1, x, B['deep'], 'ab_timber', 3.4)
    box(T, 0, D, B['end'], D, 'ab_timber', 8.0)
    box(T, 0, D + 1, B['end'], D + 1, 'ab_timber', 3.4)
    # the boat door is open down to the water, dark inside
    x0, x1 = B['door']
    box(T, x0, D - w + 3, x1, B['deep'], 'ab_steel', 0.8)
    box(T, x0 - 1, D - w + 2, x1 + 1, D - w + 2, 'ab_plank', 6.0)
    for x in (x0 - 1, x1 + 1):
        box(T, x, D - w + 3, x, D - 1, 'ab_timber', 4.0)
    for x in range(x0 + 1, x1):                                             # a little light on the water inside
        T.dot(x, B['deep'] - (2 if x < x0 + 3 else 1), 'ab_maligne_lake', 3.4)


def rowing_boat(T, x, y):
    """A small empty rowing boat tied up at the end of the dock, side on: a raised bow to the right, a lower stern, its inside dark with two pale seats."""
    T.sprite(['........G', 'GkkgkkgGG', '.DDDDDDD.', '..ww.www.'], x, y, dict(G=('ab_white', 7.4), g=('ab_plank', 7.6), k=('ab_plank', 1.0), D=('ab_white', 5.0), w=('ab_maligne_lake', 1.0)))


def shown(T, B, p, P):
    """The boathouse in the water: hand-laid level pieces under it, on the lake's ramp and in the roof's own dull red; they slip aside as the swell passes."""
    k = rocking(P, p)[:, 0] * P['swell']
    for y, x0, x1, name, s in B['image']:
        dx = int(round(2.0 * k[y] * (1 if (y // 2) % 2 else -1)))
        for x in range(x0 + dx, x1 + dx + 1):
            T.dot(x, y, name, s)


# ---- the loons

# k black, n black with a little light, b the bill, w white, d the dark back, c its white checks, e the eye
LOONS = {
    9: {'rest': ['..kk.....',
                 'bbkek....',
                 '..kk.....',
                 '..kw.ddd.',
                 '..wkdcdcn',
                 '..wwcdcn.'],
        'dip': ['.........',
                '.........',
                '..kkk....',
                '.bkekddd.',
                'b.kwdcdcn',
                '..wwcdcn.'],
        'down': ['.........',
                 '.........',
                 '.....dd..',
                 '...dcdcd.',
                 '.kkkdcdcn',
                 '.knncdcn.'],
        'tail': ['.........',
                 '.........',
                 '.........',
                 '.........',
                 '.....nn..',
                 '...ndcdn.']},
    8: {'rest': ['..kk....',
                 'bbkek...',
                 '..kw.dd.',
                 '..wkcdcn',
                 '..wwdcn.'],
        'dip': ['........',
                '..kkk...',
                '.bkekdd.',
                'b.kwcdcn',
                '..wwdcn.']},
}
DIVES = {2: 'dip', 3: 'dip', 6: 'dip', 7: 'down', 8: 'tail', 17: 'tail', 18: 'dip'}                # the near loon's poses; from 9 to 16 it is under water
UNDER = (9, 17)


def loon(T, x, y, pose, long=9, flip=False):
    T.sprite(LOONS[long][pose], x, y, dict(k=('ab_steel', 0.8), n=('ab_steel', 2.6), b=('ab_steel', 1.6), w=('ab_white', 8.0), d=('ab_steel', 1.2), c=('ab_white', 6.0), e=('ab_red', 4.4)), flip=flip)


def ring(T, x, y, age, big=1.0):
    """A ring where a bird went under or came up: a near arc and a far one, open at the sides, fading over seven poses."""
    if not 0 <= age < 7:
        return
    a, b = (2.0 + 1.3 * age) * big, (0.7 + 0.42 * age) * big
    for c in range(int(-a), int(a) + 1):
        if abs(c) < 0.8 * a:
            h = b * math.sqrt(1 - (c / a) ** 2)
            lift(T, x + c, math.floor(y + h + 0.5), 0.8 * (1 - age / 7), 7.6)
            if c % 3:
                lift(T, x + c, math.floor(y - h + 0.5), 0.6 * (1 - age / 7), 7.0)


def loons(T, P, p):
    (x, y), (x2, y2) = P['loons']
    under = UNDER[0] <= p < UNDER[1]
    for c in range(1, 8):                                                   # dark water and one thread of light under each
        for q, r, here in ((x, y, not under), (x2, y2, True)):
            if here:
                lift(T, q + c, r + 1, 0.6, 1.0)
                if c % 4:
                    lift(T, q + c + 1, r + 3, 0.5, 5.6)
    ring(T, x + 4, y, p - 8)
    ring(T, x + 4, y, p - UNDER[1])
    if not under:
        loon(T, x, y, DIVES.get(p, 'rest'))
    loon(T, x2, y2, 'dip' if p in (21, 22, 25, 26) else 'rest', 8)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.25), (5, 2.5), (10, 4.5), (16, 6.75), (22, 8.5)],
        sunny=40, far=28, water=((0, 38), (35, 28), (43, 28), (63, 32.6)),
        tones=(8.6, 7.2, 4.6, 3.9, 3.1, 2.0), press=2.1, swell=1.0,
        end=dict(crest=((24, 24), (30, 19), (35, 14), (37, 12), (39, 12.4), (42, 15.4), (45, 14), (48, 16), (53, 21), (60, 25)), foot=28, lit=7.8, dark=3.4, ramp='ab_maligne_haze', seed=6, beds=0.6,
                 folds=((((28, 16), (24, 28)), ((37, 12), (36, 19), (38, 28))), (((42, 15), (41, 28)), ((45, 14), (47, 20), (47, 28))), (((51, 18), (52, 28)), ((54, 18), (57, 28)))),
                 snow=((((30, 19), (35, 13), (38, 11), (37, 15), (35, 17), (34, 21), (32, 20)), 9.0), (((38, 12), (42, 16), (41, 19), (39, 17), (38, 21)), 4.4), (((43, 15), (46, 13), (46, 18), (44, 20)), 9.0), (((47, 15), (51, 19), (49, 20)), 4.4))),
        left=dict(crest=((0, 7), (3, 4.4), (6, 2), (7.4, 1), (8.6, 1), (10, 2), (13, 5.4), (16, 7), (18, 7.4), (21, 10), (25, 15), (29, 19), (33, 24), (37, 28)), foot=38, lit=5.6, dark=2.0, seed=4,
                  folds=((((2, 5), (-4, 22)), ((8, 1), (6, 9), (3, 16), (2, 38))), (((13, 5), (12, 14), (9, 26), (8, 38)), ((17.4, 7), (17, 13), (15, 22), (15, 38))), (((22, 11), (22, 18), (19, 28), (19, 38)), ((26, 16), (27, 22), (29, 38)))),
                  snow=((((1, 6), (6, 1), (8, 0), (7, 5), (5, 8), (4, 12), (3, 9)), 8.4), (((9, 1), (12, 5), (12, 9), (10, 13), (10, 8), (9, 6)), 2.4), (((12, 7), (14, 10), (12, 17), (10, 21), (11, 14)), 7.6), (((18, 8), (21, 11), (21, 15), (20, 13), (19, 12)), 2.4),
                        (((22, 13), (24, 16), (22, 21), (21, 24), (22, 18)), 7.2))),
        right=dict(crest=((41, 28), (44, 25), (47, 20), (50, 14), (52, 9), (54, 6), (56, 5), (58, 7.6), (60, 7), (62, 3), (64, 1)), foot=32, lit=7.4, dark=3.0, seed=7,
                   folds=((((40, 20), (40, 32)), ((55.4, 5), (54, 12), (49, 22), (46, 32))), (((54, 14), (52, 22), (50, 32)), ((56.4, 5), (57, 12), (55, 22), (54, 32))), (((59, 8), (59, 16), (58, 24), (58, 32)), ((64, 2), (65, 14), (63, 24), (62, 32)))),
                   snow=((((50, 15), (54, 6), (56, 4), (55, 9), (53, 13), (51, 20), (50, 19)), 8.8), (((57, 6), (59, 9), (59, 13), (58, 17), (57, 11)), 3.0), (((59, 9), (62, 3), (64, 0), (64, 6), (62, 9), (61, 14), (60, 19), (60, 13)), 8.8))),
        woods=(dict(tops=((0, 11), (8, 16), (16, 19.4), (24, 23), (30, 25.4), (35, 26.4), (39, 26.6)), shore=((0, 38), (35, 28), (39, 28)), ramp='ab_spruce', light=2.6, seed=2),
               dict(tops=((39, 26.6), (44, 26.4), (50, 25), (56, 23), (63, 19.6)), shore=((39, 28), (43, 28), (63, 32.6)), ramp='ab_maligne_wood', light=5.2, seed=5)),
        house=dict(deck=40, left=1, corner=14, right=24, wall=9, rise=7, lean=5, panes=((3, 7), (11, 12)), pane=2, door=(17, 22), end=30, deep=44, posts=(1, 5, 11, 15, 24, 29),
                   image=((45, 0, 24, 'ab_maligne_lake', 0.8), (46, 2, 13, 'ab_plank', 1.6), (46, 18, 24, 'ab_maligne_lake', 0.6), (47, 0, 5, 'ab_plank', 1.6), (47, 8, 22, 'ab_maligne_lake', 0.8), (48, 1, 9, 'ab_plank', 1.4), (48, 13, 23, 'ab_maligne_lake', 1.0),
                          (50, 2, 8, 'ab_barn_red', 3.0), (50, 11, 19, 'ab_barn_red', 2.6), (51, 0, 4, 'ab_barn_red', 2.2), (52, 5, 14, 'ab_barn_red', 2.8), (54, 1, 5, 'ab_barn_red', 2.4), (54, 9, 13, 'ab_barn_red', 2.2))),
        skiff=(26, 46),
        long=14, path=((26, 37), (64, 37)), open=(0.56, 0.24),
        loons=((35, 60), (50, 54)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 2.0), (4, 2.25), (14, 2.75), (22, 4.25), (28, 6.25), (34, 8.25)],
    sunny=34, far=38, water=((0, 47), (30, 38), (38, 38), (63, 41.6)),
    tones=(8.6, 7.2, 4.8, 4.0, 3.4, 2.4), press=2.1, swell=1.0,
    end=dict(crest=((16, 36), (22, 33), (27, 29), (30, 27.4), (32, 28), (35, 30), (38, 29), (41, 31), (46, 33.4), (52, 36)), foot=38, lit=7.8, dark=3.4, ramp='ab_maligne_haze', seed=6, beds=0.4,
             folds=((((21, 30), (18, 38)), ((30.4, 27), (30, 32), (32, 38))), (((34, 29), (34, 38)), ((38, 29), (39, 33), (40, 38))), (((44, 32), (44, 38)), ((47, 32), (49, 38)))),
             snow=((((24, 32), (29, 27), (31, 27), (30, 30), (28, 31), (27, 34)), 9.0), (((31, 28), (35, 30), (33, 32), (32, 34)), 4.4), (((36, 30), (39, 28), (38, 32)), 9.0))),
    left=dict(crest=((0, 8), (2, 5.4), (4, 5), (6, 9), (7, 13), (9, 18), (10, 24), (12, 27.6), (16, 30), (20, 33), (26, 38)), foot=45, lit=5.6, dark=2.0, seed=4,
              folds=((((-1, 6), (-3, 45)), ((3.4, 5), (2, 13), (-1, 24), (-2, 45))), (((6, 10), (5, 18), (3, 28), (2, 45)), ((8.6, 17), (9, 24), (7, 32), (6, 45))), (((12, 28), (12, 45)), ((16, 30), (17, 36), (18, 45)))),
              snow=((((0, 8), (3, 4), (3, 9), (1, 12), (0, 15)), 8.4), (((4, 5), (7, 12), (6, 16), (5, 12)), 2.4), (((6, 14), (8, 17), (6, 24), (4, 29), (5, 22)), 7.6))),
    right=dict(crest=((38, 38), (44, 34.6), (48, 31), (51, 28.6), (54, 23), (56, 16), (58, 9), (60, 5), (61, 4.4), (64, 9)), foot=41, lit=7.4, dark=3.0, seed=7,
               folds=((((38, 30), (38, 41)), ((53, 25), (52, 31), (49, 41))), (((56, 20), (55, 30), (54, 41)), ((60.6, 4.4), (60, 12), (58, 24), (57, 41))), (((64, 10), (62, 22), (61, 41)), ((67, 10), (66, 41)))),
               snow=((((57, 12), (60, 4), (61, 4), (60, 9), (58, 15), (57, 22), (56, 19)), 8.8), (((61, 5), (64, 9), (63, 17), (62, 12)), 3.0))),
    woods=(dict(tops=((0, 26), (6, 28.4), (14, 31), (20, 33.6), (26, 35.4), (30, 36.4), (34, 36.6)), shore=((0, 47), (30, 38), (34, 38)), ramp='ab_spruce', light=2.6, seed=2),
           dict(tops=((34, 36.6), (39, 36.4), (45, 35.2), (54, 32.8), (63, 29.6)), shore=((34, 38), (38, 38), (63, 41.6)), ramp='ab_maligne_wood', light=5.2, seed=5)),
    house=dict(deck=47, left=1, corner=11, right=20, wall=8, rise=6, lean=4, panes=((4, 7),), pane=1, door=(14, 18), end=25, deep=51, posts=(1, 5, 9, 12, 20, 24),
               image=((52, 0, 20, 'ab_maligne_lake', 0.8), (53, 1, 10, 'ab_plank', 1.6), (53, 14, 20, 'ab_maligne_lake', 0.6), (54, 0, 4, 'ab_plank', 1.4), (54, 7, 18, 'ab_maligne_lake', 1.0),
                      (56, 1, 6, 'ab_barn_red', 2.8), (56, 9, 15, 'ab_barn_red', 2.6), (57, 0, 2, 'ab_barn_red', 2.2), (58, 4, 11, 'ab_barn_red', 2.4))),
    skiff=(21, 53),
    long=11, path=((22, 45), (64, 45)), open=(0.52, 0.22),
    loons=((32, 61), (47, 56)),
)


_STILL = {}


def still(art):
    """Everything that stands still above the water, as a painting that each pose starts from."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P['sky'], ramp='ab_maligne_sky')
        wall(T, **P['end'])
        wall(T, **P['left'])
        wall(T, **P['right'])
        for q in P['woods']:
            forest(T, **q)
        for _ in range(2):                                                  # a single pixel of snow or rock left between the trees takes its left neighbour's tone
            for y in range(1, N - 1):
                for x in range(1, N - 1):
                    if T.name[y, x] not in (T.name[y, x - 1], T.name[y, x + 1], T.name[y - 1, x], T.name[y + 1, x]):
                        T.step[y, x], T.name[y, x] = T.step[y, x - 1], T.name[y, x - 1]
        uncross(T)
        _STILL[art] = T
    T, S = Tones(), _STILL[art]
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    return T


def scene(art, p=0):
    P = PLAN[art]
    T = still(art)
    mirrored(T, P, p)
    wake(T, P, p)
    tour_boat(T, P, p)
    shown(T, P['house'], p, P)
    boathouse(T, P['house'])
    rowing_boat(T, *P['skiff'])
    loons(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tour boat and lake')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ab_maligne_sky', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
