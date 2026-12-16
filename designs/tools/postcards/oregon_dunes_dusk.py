"""oregon-dunes-dusk: the Oregon Dunes at sunset, for the Oregon series.

The picture. One great dune stands above the coast. Its crest is a knife-sharp S from the summit to our feet: on the sun's side a broad gold back, on the other one
clean plane of violet-blue shade. Beyond the gold back lie the folds of lower dunes, a dark ragged belt of shore pines and the Pacific, a bright blue band under a
low sun with a short broken path of light. An island of pines stands half buried in the sand near us. Fine ripples show only at our feet.

Something alive. A lone walker with a small pack climbs the skyline, with a long shadow across the crest, and their footprints run back down the slope in a curved dotted
line. Two ravens hang in the wind far off over the sea.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the walker on the way up, a thin veil of lit sand over the summit. The walker
climbs nine slow steps, leaving prints, then stops and turns to look at the sea. A stronger gust lifts the sand off the crest in one long swell that spreads down the
wind and thins, and the newest prints soften. The walker turns back and goes down in their own steps, the sand closing each print behind them, to the place they began.

The face. Plain sunset sky lies behind the clock and the date. The summit stands in the left column, and the crest, the walker and the blowing sand stay below row 28
within x 10-54, where nothing above that row changes.

To copy: great_dune (a gold back and a shaded face either side of a hand-laid S crest), veil with blow (sand carried off a crest on one gust, as steps of the shade's own
ramp), prints (a trail that grows toward us), pines and island, folds, and the ramps or_dunes_sky, or_dunes_gold and or_dunes_lee.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'oregon-dunes-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Oregon Dunes", "category": "nature",
        "description": "A lone walker follows the crest of a high sand dune above shore pines and the Pacific at sunset, while the wind lifts "
                       "sand off the edge. #oregon #dunes #pixelart"}
# the series' day and sunset pair, dark on pale: a marionberry clock and a lake-blue date
TEXT = ('#4C0A2C', '#06325A')

# The series' ramps, as its opener (gorge_wildflowers.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # river and lake: deep blue (0-2), lake blue (3-4), clear blue (5-6), silver (7), gold shine (8-10)
    'or_river': pk.make_ramp(['#0E2858', '#18528E', '#3484BE', '#7CB6DA', '#E6D8C0', '#FFE294']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
})
# This design's own ramps.
pk.register_ramps({
    # a mild coast sunset, safe behind the day pair at every step: lake blue (0-1), lilac (2-4), rose (5), peach (6-7), clear gold (8), pale gold (9-10)
    'or_dunes_sky': pk.make_ramp(['#7CA4E8', '#9EACEA', '#C6B0E0', '#E8A8B8', '#FCB282', '#FFCC74', '#FFF8D8']),
    # sand in shade with light coming into it: deep violet-blue (0-2), violet (3-4), mauve-rose (5-6), peach (7-8), blown gold (9-10)
    'or_dunes_lee': pk.make_ramp(['#342E68', '#504686', '#76609E', '#A275A0', '#DA9490', '#FFC87E', '#FFF0BC']),
    # sand in the last sun: violet (0-1), mauve (2-3), rose-brown (4), apricot (5-6), gold (7-8), pale gold (9-10)
    'or_dunes_gold': pk.make_ramp(['#4C4484', '#805C92', '#B06E82', '#D48E64', '#EEB062', '#FFD27C', '#FFF2C2']),
})
FINE = ('or_dunes_sky', 'or_dunes_lee', 'or_dunes_gold')          # ramps laid in quarter steps; the others in half steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])

def smooth_path(pts, per=0.25):
    """A smooth line through (x, row) points that may turn back on itself, as a list of points about `per` pixels apart."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], per)
    return np.stack([curve(list(zip(at, P[:, i])), s) for i in (0, 1)], 1)


# ---- the shore

def sea(T, hor, foot, sun):
    """The Pacific far below: a bright band from silver at the horizon to lake blue, with long level swells."""
    d = (YY - hor) / max(1, foot - hor)
    s = 6.2 - 2.4 * np.clip(d, 0, 1) + 1.5 * (vn(XX * 0.22, YY, 1.0, 5) - 0.5) + 1.2 * np.exp(-((XX - sun) / 9) ** 2)
    T.put((YY >= hor) & (YY <= foot), 'or_river', whole(np.clip(s, 3, 7.4), 2))


def pines(T, line, trees, step, seed):
    """Shore pines along a ground line, far ones first: (column, rows tall, half width), by hand. Each is a dark crown of drooping tiers, its two sides out of step, its tip
    pushed away from the sea wind, lit on the sun's side; together they are one ragged mass."""
    ground = np.round(np.interp(XX, *zip(*line)))
    for i, (x, tall, half) in enumerate(trees):
        foot = float(np.interp(x, *zip(*line)))
        v = (YY - (foot - tall)) / tall                      # 0 at the tip .. 1 at the ground
        u = XX - x + 0.10 * tall * (1 - v)
        tier = np.mod(YY - foot + 1.7 * (u > 0) + i, 3.0) / 3.0
        edge = half * np.clip(0.22 + 1.15 * v, 0, 1) * (0.66 + 0.56 * tier + 0.2 * _hash(u > 0, YY, seed + i))
        on = (v > -0.02) & (YY <= ground) & (np.abs(u) <= np.maximum(edge, 0.5))
        s = step + 1.9 * (u > 0.2 * edge) * (tier < 0.6) - 0.9 * (tier > 0.6) - 0.6 * v
        T.put(on, 'or_fir', whole(np.clip(s, 0.8, 7), 1))


def folds(T, rows):
    """The lower dunes, far ones first, as long folds of the same sand: (the crest as (column, row) points, how many rows its shaded face is deep, its tone). The shade is
    crisp under the crest, deepest at its middle, and melts into gold at its foot."""
    for line, deep, tone in rows:
        x0, x1 = line[0][0], line[-1][0]
        d = YY - np.round(curve(line, XX))
        here = (XX >= x0) & (XX <= x1)
        T.put(here & (d >= -1) & (d < 0), 'or_dunes_gold', 8.6)
        u = np.clip((XX - x0) / (x1 - x0), 0, 1)
        h = deep * np.sin(math.pi * u ** 1.7) ** 0.8
        T.put(here & (d >= 0) & (d < h), 'or_dunes_gold', whole(tone + 2.6 * np.clip(d / np.maximum(h, 1), 0, 1) ** 1.5, 2))


def island(T, x, foot, trees, reach, seed):
    """An island of shore pines half buried in the sand: a drift covers the feet of its trees, and a long shadow runs over the sand to the left."""
    u = x - XX
    v = YY - foot - np.floor(0.10 * u)
    T.put((u >= 0) & (u < reach) & (v <= 0) & (v >= -1 * (u < 0.6 * reach)), 'or_dunes_gold', 1.6)
    pines(T, [(0, foot), (63, foot)], [(x + a, h, w) for a, h, w in trees], 2.6, seed)
    c = x + 2.5
    T.put(((XX - c) / 7.5) ** 2 + ((YY - foot - 0.6) / 1.9) ** 2 <= 1, 'or_dunes_gold', whole(8.2 - 0.6 * (YY > foot), 2))


# ---- the great dune

def great_dune(T, P):
    """The great dune: a wide gold back that falls from the summit toward the sun and the trees, and one clean violet-blue face on the other side of a knife-sharp crest, an S
    from the summit to our feet. Returns the mask of the shaded face."""
    top = np.round(curve(P['skyline'], XX))
    d = YY - top
    edge = smooth_path(P['crest'])
    lee = poly([tuple(q) for q in edge] + [(-9, 80), (-9, 0), (float(edge[0][0]), 0)]) & (d >= 0)
    near_crest = np.hypot(XX[..., None] - edge[:, 0], YY[..., None] - edge[:, 1]).min(2)
    gold = (d >= 0) & ~lee
    s = P['gold'] + 1.7 * np.exp(-near_crest / 5.0) + 0.9 * np.exp(-d / 3.0) - 1.0 * ease((YY - 48) / 20)
    for bx, by, rx, ry, deep in P['hollows']:
        s = s - deep * np.exp(-((XX - bx) / rx) ** 2 - ((YY - by) / ry) ** 2)
    near = ease((YY - P['ripples']) / 6)                     # wind ripples near us only, in low contrast
    v = (YY - 0.20 * XX + 2.2 * vn(XX, YY, 9.0, 21)) / 2.8
    s = s - 0.75 * near * (np.mod(v, 1) < 0.40) * (vn(XX * 0.35, YY, 2.6, 22) > 0.34)
    T.put(gold, 'or_dunes_gold', whole(np.clip(s, 4, 9.4), 2))
    T.put(gold & (near_crest < 0.8), 'or_dunes_gold', 9.4)
    s = P['lee'] + 2.3 * ease((YY - float(edge[0][1]) - 6) / 46) - 0.9 * (near_crest < 2.4) - 0.5 * np.exp(-near_crest / 6)
    T.put(lee, 'or_dunes_lee', whole(np.clip(s, 0.4, 5), 4))     # deepest right under the crest; lower down it picks up the light of the sky
    return lee


PRINT = 2.6


def prints(T, trail, start=0.0):
    """Footprints along a trail (smooth points from the walker down to us): single dark pixels far off, left and right by turns, 2 px dabs with a lit lip near us."""
    at, n, i = 0.0, 0, 0
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(trail, axis=0).T))])
    at = start
    while at < run[-1]:
        i = int(np.searchsorted(run, at).clip(1, len(trail) - 2))
        x, y = trail[i]
        dx, dy = trail[i + 1] - trail[i - 1]
        L = max(1e-6, math.hypot(dx, dy))
        near = float(ease((y - 34) / 26))
        off = (0.2 + 0.7 * near) * (1 if n % 2 else -1)
        x, y = x - dy / L * off, y + dx / L * off
        T.dot(x, y, 'or_dunes_gold', PRINT - 0.8 * near)
        if near > 0.45:
            T.dot(round(x) + 1, y, 'or_dunes_gold', PRINT + 0.4 - 0.8 * near)
        at += 2.0 + 1.9 * near
        n += 1


# ---- the walker

# one walker, by hand, facing left: h dark hair, s skin, j jacket, l its sunlit back, p small pack, b trousers, c far leg
WALK = [['.hh.',
         '.sh.',
         '.jl.',
         'jjpp',
         '.jpp',
         '.bb.',
         '.b.c',
         'b..c'],
        ['.hh.',
         '.sh.',
         '.jl.',
         '.jpp',
         '.jpp',
         '.bb.',
         '.bc.',
         '.bc.']]
STAND = ['.hh.',
         '.hs.',
         '.jl.',
         'pjl.',
         'pjj.',
         '.bb.',
         '.cb.',
         '.cb.']
WALKER_INK = dict(h='#2A1638', s='#E8A27C', j='#B02C48', l='#F0705A', p='#1C4C6C', b='#1E2450', c='#34386C')


# a pair of ravens far off over the sea, hanging in the wind; one long wing and a shorter one
RAVEN = [['k....', '.kk.k', '..kk.'], ['....k', 'kk.k.', '.kk..']]
RAVEN_INK = dict(k='#3E3A72')


def steps():
    """The walker's loop: (pixels along the crest, drawing, turned right) at each pose: up the crest, a long look at the sea while the gust passes, and back down."""
    out, at = [], 0
    for p in range(BEATS):
        if p < 2 or p == BEATS - 1:
            out.append((0, 0, False))
        elif p < 11:
            at += 1
            out.append((at, p % 2, False))
        elif p < 21:
            out.append((at, 2, False))
        else:
            at = max(0, at - 1)
            out.append((at, p % 2, True))
    return out


STEPS = steps()


SHADE = 0.25                          # rows the walker's shadow falls for each pixel it runs to the left


# ---- the blowing sand

WIND = 0.30                           # rows the sand falls for each pixel it flies, to the left


def veil(art):
    """Where the sand flies: (how thick it is at full gust, how many pixels downwind of the crest) for the shaded plane and for the sky over the skyline."""
    P, lee = PLAN[art], still(art)[3]
    top = np.round(curve(P['skyline'], XX))
    off = np.full((N, N), 99.0)
    for k in range(26, 0, -1):                               # back up the wind to the brink
        x, y = np.clip(XX + k, 0, N - 1).astype(int), np.clip(np.round(YY - WIND * k), 0, N - 1).astype(int)
        off = np.where(lee & ~lee[y, x] & (YY - WIND * k >= 0), k, off)
    run, across = XX, YY + WIND * XX
    strand = 0.35 + 1.1 * vn(run * 0.16, across, 1.5, 31) * (0.5 + vn(run, across, 8, 32))
    high = ease((P['veil']['low'] - (YY - WIND * off)) / 10)     # strongest along the upper crest
    body = np.where(lee, np.exp(-off / P['veil']['reach']) * strand * high, 0)
    h = top - YY
    lift = np.where((h > 0) & (h < 7), np.exp(-(h - 1) / 2.3) * (0.1 + 1.5 * vn(run * 0.22, YY - 0.25 * XX, 1.5, 33)), 0)
    lift = lift * ease((P['veil']['sky'] - XX) / 5)
    if not art:
        lift = lift * np.where(XX < 10, ease((10 - XX) / 4), ease((YY - 28) / 3))
    return np.where(body > 0.07, body, 0), lift, np.where(lee, off, 3 + (P['veil']['sky'] - XX) * 0.4)


_VEIL = {}


def blow(p, art):
    """How much sand flies at each pixel at pose p: a thin steady stream, and one long swell that runs out from the crest and thins."""
    if art not in _VEIL:
        _VEIL[art] = veil(art)
    body, lift, off = _VEIL[art]
    t = p - 8 - off * 0.28
    g = np.where(t < 0, 0, np.where(t < 5, ease(t / 5), 1 - ease((t - 5) / 9)))
    return body * (0.28 + 0.92 * g), lift * (0.72 + 0.5 * g)


PLAN = {
    True: dict(
        sky=[(0, 0.4), (8, 2.0), (15, 4.0), (21, 6.4), (26, 8.0)], sun=(50, 20, 2.3),
        hor=26, sea=33, glints=[(27, 47, 6), (28, 50, 3), (29, 48, 2), (29, 52, 2), (30, 49, 4), (31, 46, 2), (31, 51, 2), (32, 49, 3)],
        pines=[(20, 35.4), (44, 35.4), (54, 36.4), (64, 37)],
        crowns=[(38, 3.6, 2.4), (41, 5, 2.6), (44, 3.6, 2.4), (46.6, 4.4, 2.2), (49.4, 3.0, 2.4), (52, 4.4, 2.4), (55, 6, 2.6), (58.4, 5, 2.6), (61.6, 7.6, 3)],
        folds=[([(35, 40), (43, 38), (50, 36.6), (56, 38), (62, 40)], 3.4, 3.6), ([(42, 44.4), (49, 42.8), (56, 40.6), (61, 41.4), (67, 43.4)], 4.0, 3.0)],
        islands=[(58, 54, [(0.6, 13, 3.0), (-5.2, 7, 2.4), (5.2, 9.6, 2.8)], 14, 60)], birds=[(51, 13, 0), (57, 7, 1)],
        skyline=[(-2, 23), (6, 17.4), (14, 12.6), (18, 13.4), (26, 20.2), (35, 28), (45, 35.4), (55, 41), (66, 45)],
        crest=[(16, 12), (19.4, 18), (23.6, 24), (26.4, 30), (25.6, 35.6), (21, 41), (15.4, 45.6), (12.6, 50.4), (14.6, 55.6), (21, 60.4), (29, 67)],
        gold=5.4, lee=0.8, hollows=[(52, 50, 11, 8, 0.6), (36, 50, 8, 12, 0.4)], ripples=50, veil=dict(reach=6.0, low=42, sky=24),
        trail=[(32.4, 27), (38, 32.4), (43.4, 39), (43.6, 44.6), (38, 49.4), (32.4, 53.4), (32.6, 58), (40, 66)], walk=(31, -1)),
    False: dict(
        sky=[(0, 0.2), (10, 1.0), (18, 2.2), (25, 3.6), (31, 6.0), (36, 7.8)], sun=(50, 31, 2.3),
        hor=36, sea=41, glints=[(37, 47, 6), (38, 50, 3), (39, 48, 2), (39, 52, 2), (40, 49, 4)],
        pines=[(26, 43.4), (44, 43.4), (54, 44), (64, 44.5)],
        crowns=[(38, 3.4, 2.4), (41, 4.6, 2.5), (44, 3.4, 2.4), (46.6, 4, 2.2), (49.4, 2.8, 2.4), (52, 4, 2.4), (55, 5.6, 2.6), (58.4, 4.6, 2.6), (61.6, 7, 3)],
        folds=[([(37, 47.6), (44, 46), (50, 44.6), (56, 45.8), (62, 47.4)], 3.2, 3.6), ([(42, 51.4), (49, 50), (55, 48), (60, 48.8), (67, 50.4)], 3.4, 3.0)],
        islands=[(58, 60, [(0.6, 13, 3.0), (-5.2, 7, 2.4), (5.2, 9.6, 2.8)], 13, 60)], birds=[(56, 21, 0), (57, 13, 1)],
        skyline=[(-2, 24.6), (3, 21), (7, 23.2), (11, 28.4), (20, 34.4), (30, 40), (40, 44.8), (50, 48.4), (66, 52)],
        crest=[(4, 20), (7, 25.6), (13, 31.6), (18.6, 37), (21.6, 41.4), (20, 45.6), (14.6, 49.4), (11, 53), (12.6, 57), (19, 60.6), (27, 67)],
        gold=5.4, lee=0.8, hollows=[(50, 55, 10, 6, 0.6), (33, 55, 8, 9, 0.4)], ripples=53, veil=dict(reach=5.0, low=47, sky=20),
        trail=[(30.6, 41.4), (39, 46), (44, 50), (43.4, 53.6), (37, 56.6), (31.6, 59.4), (32.6, 62.6), (38, 67)], walk=(29, -1)),
}
_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B, D = Tones(), Tones(), Tones()
    s = np.interp(YY, *zip(*P['sky']))
    x, y, r = P['sun']
    glow = 1.5 * np.exp(-(np.hypot(XX - x, 1.5 * (YY - y)) / 9) ** 2)
    A.put(YY < N, 'or_dunes_sky', whole(np.clip(s + (glow if art else glow * ease((YY - 25) / 5)), 0, 9.0), 4))
    A.put(np.hypot(XX - x, YY - y) <= r, 'or_dunes_sky', 10)
    sea(A, P['hor'], P['sea'] + 4, x)
    B.put(YY > np.round(np.interp(XX, *zip(*P['pines']))), 'or_dunes_gold', 7.5)
    pines(B, P['pines'], P['crowns'], 2.4, 3)
    folds(B, P['folds'])
    lee = great_dune(D, P)
    prints(D, smooth_path(P['trail']))
    for q in P['islands']:
        island(D, *q)
    _STILL[art] = A, B, D, lee
    return _STILL[art]


def new_prints(p, at):
    """The prints the walker has just made above the starting place: {pixels along the crest: tone}. The gust softens them, and they fill in behind the walker on the way down."""
    high = max(q[0] for q in STEPS[:p + 1]) if p else 0
    return {i: PRINT if p < 13 else PRINT + 1.0 if p < 17 else PRINT + 1.8 for i in range(1, high + 1, 2) if i <= at + (p >= 20)}


def frame_at(p, art):
    P = PLAN[art]
    A, B, D, lee = still(art)
    top = np.round(curve(P['skyline'], XX))
    body, lift = blow(p, art)
    im = np.zeros((N, N, 3))
    skyonly = A.name == A.index('or_dunes_sky')
    A.lay(im, whole(np.where(skyonly, np.clip(8.8 - A.step, 0, 9) * np.clip(lift, 0, 0.9), 0), 4))
    for x, y, i in P['birds']:
        u = 2 * math.pi * (p / BEATS + 0.3 * i)
        figure(im, RAVEN[i], x + int(round(0.7 * math.sin(u))), y + int(round(0.9 * math.cos(u))), RAVEN_INK)
    for r, x, long in P['glints']:
        im[r, x:x + long] = colours('or_river', np.array(8.9 + 0.7 * round(2 * math.sin(2 * math.pi * p / BEATS + 1.9 * r + x)) / 2))
    B.lay(im)
    D.lay(im, whole(np.where(lee, 7.5 * np.clip(body, 0, 0.95), 0), 4))
    at, pose, turned = STEPS[p]
    for i, tone in new_prints(p, at).items():
        x = P['walk'][0] - i + 1
        im[int(top[0, x]) + 1, x] = colours('or_dunes_gold', np.array(tone))
    fx = P['walk'][0] - at
    foot = int(top[0, fx]) + 1
    u = fx - 1 - XX                                          # the long shadow, across the gold back to the crest, and on as a darker streak in the shade
    v = YY - foot - np.floor(SHADE * u)
    on = (u >= 0) & (u < 15) & (v >= 0) & (v <= 1 - (u > 11)) & ~lee
    im[on] = colours('or_dunes_gold', np.full((N, N), 1.6))[on]
    on = (u >= 0) & (u < 13) & (v >= 0) & (v <= 1 - (u > 9)) & lee
    im[on] = colours('or_dunes_lee', np.clip(D.step - 0.6, 0.2, 2))[on]
    figure(im, (WALK + [STAND])[pose], fx - 2, foot, WALKER_INK, turned)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dunes')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('or_dunes_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(WALKER_INK.values()))
    pk.finish(problems, code)
