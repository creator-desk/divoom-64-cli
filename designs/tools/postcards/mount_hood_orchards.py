"""mount-hood-orchards: Mount Hood over the pear orchards of the Hood River valley, in the Oregon series.

The picture. Sunset late in May, looking south from the valley. Mount Hood stands alone: one sharp, slightly lopsided snowy pyramid with a short crooked
summit, long slopes of snow that sweep out to its foot, a dark crag just under the top and a few broken outcrops low down. The sun is low on the right.
One ridge falls from the summit: right of it the snow is rose-cream, left of it blue-lilac. Dark forested foothills lie at its foot, then the orchard: rows of round-headed pear trees in full
green leaf that run away to one vanishing point, warm on their sunny sides, with violet shade in the grassy lanes.

Something alive. Barn swallows dip over the rows, and a small red tractor of no make, with a plainly dressed driver, comes along the cross lane.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the tractor in the open lane, the swallows over the rows. The
tractor drives slowly on and out of the picture; another like it comes in and reaches its place as the loop ends. A swallow
sweeps over the far rows, turns back, climbs into the sky and dives again; in the art version a second one hunts in the sky beside the mountain. A small
cloud beside the summit drifts two pixels down the wind and comes back.

The face. Plain sunset sky lies behind the clock and the date, and the mountain stands whole to one side. Nothing at x 10-54 above row 28 changes.

TEXT, the ramps in the first list and the first helpers come from the series' opener, gorge_wildflowers.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-hood-orchards'
FRAMES, SPEED = 48, 200
META = {"title": "Mount Hood", "category": "nature",
        "description": "Snowy Mount Hood glows at sunset above rows of pear trees in full leaf. A red tractor rolls along the lane, and swallows "
                       "dip over the orchard. #mounthood #orchard #pixelart"}
TEXT = ('#4C0A2C', '#06325A')           # the series' day and sunset pair: a marionberry clock and a lake-blue date

# The series' ramps from its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # this design's own. Sunset sky: soft blue (0-2), periwinkle (3-4), lilac-rose (5-6), peach (7-8), pale gold (9-10)
    'or_hood_sky': pk.make_ramp(['#6C9EDA', '#98AEE4', '#CDBBE2', '#F2BFC4', '#FFCFA0', '#FFE6AC']),
    # snow at sunset: blue-violet shade (0-3), lilac (4-5), rose (6), rose-gold (7-8), cream (9-10)
    'or_hood_snow': pk.make_ramp(['#38408C', '#5F6DB8', '#929CD8', '#DBA6C4', '#FFBC94', '#FFEFC8']),
    # the mountain's snow: blue shade (0-2), lilac-blue (3-4), lilac-rose (5-6), rose-cream (7-8), near white (9-10)
    'or_hood_firn': pk.make_ramp(['#4450A0', '#7080CA', '#A0B0E6', '#DABCDA', '#FFDAC6', '#FFF9EA']),
    # its rock at sunset: ink violet (0-2), plum (3-4), rust-rose (5-6), copper (7-8), gold (9-10)
    'or_hood_rock': pk.make_ramp(['#231E50', '#3E3570', '#6C4A78', '#A86068', '#E08E64', '#FFCB90']),
    # pear leaf: blue-green shade (0-2), leaf (3-5), sunny leaf (6-7), gold light on it (8-10)
    'or_hood_leaf': pk.make_ramp(['#122A4A', '#17504E', '#2C7A42', '#69A43A', '#C6CA48', '#FFE88C']),
    # grass of the lanes: violet shade (0-3), mauve-green (4-5), grass in sun (6-7), gold (8-10)
    'or_hood_lane': pk.make_ramp(['#2A2858', '#444382', '#616494', '#869080', '#CDBE5C', '#FFE68E']),
})
FINE = ('or_hood_sky',)                # laid in quarter steps; the others in half steps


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


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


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


# ---- the mountain

def between(pts, y):
    """The column of a hand-laid line of (x, row) points at each row."""
    return np.interp(y, [p[1] for p in pts], [p[0] for p in pts])


def mountain(T, M):
    """One steep snowy pyramid. M: line, its skyline (column, row); foot, its last row; ridge, the one crest that falls from the summit and parts the snow in
    the sun (right) from the snow in shade (left); folds, broad soft planes of snow laid over both, (corners, step); rocks, the few bare pieces (corners)."""
    top = np.round(np.interp(XX, *zip(*M['line'])))
    on = (YY >= top) & (YY <= M['foot'])
    off = XX - between(M['ridge'], YY) - 1.2 * (vn(YY, 0 * YY, 2.2, 31) - 0.5)
    sunny = off >= 0
    s = np.where(sunny, 9.4 - 0.06 * off, 1.7 + 0.9 * np.clip(-off / 8, 0, 1))
    for pts, step in M['folds']:
        s = np.where(poly(pts), step, s)
    T.put(on, 'or_hood_firn', whole(np.clip(s, 1, 10), 2))
    for pts in M['rocks']:                                   # dark on the side away from the sun, copper where it strikes
        rock = poly(pts)
        edge = rock & ~np.roll(rock, -1, 1)
        T.put(on & rock, 'or_hood_rock', whole(1.4 + 1.6 * (vn(XX, YY, 1.6, 12) > 0.6) + 2.4 * edge))


def forest(T, line, foot, step, seed, tall=2.2, warm=1.4, ramp='or_fir'):
    """A dark wooded foothill under a hand-laid line: a ragged top of unlike firs, warm toward the sun on the slopes that face it."""
    x = np.arange(N)
    base = np.interp(x, *zip(*line))
    tips = tall * (_hash(x, 0, seed) * (0.35 + 0.65 * (_hash(x // 2, 1, seed) > 0.45)))
    top = np.round(base - tips)
    slope = np.gradient(np.interp(x, *zip(*line)))
    d = YY - top[None, :]
    s = step + warm * np.clip(3 * slope, -0.6, 1)[None, :] + 1.6 * (vn(XX, YY * 0.6, 1.7, seed + 4) - 0.5) + 0.7 * (d < 1) - 0.10 * d
    T.put((d >= 0) & (YY <= foot), ramp, whole(np.clip(s, 0.6, 8)))


# ---- the orchard, laid out in metres: rows ROW apart run away from us to one vanishing point, in ranks by hand

ROW = 7.4
# one far pear tree for each rank, by hand, from the front of the block to its back: a round head lit from the right. 1 .. 9 the step of or_hood_leaf, k trunk
PEAR = [['..566..', '.456787', '3445678', '2344567', '1234456', '.12233.', '...k...'],
        ['.567.', '45678', '34567', '23446', '.123.', '..k..'],
        ['.67.', '5678', '4567', '3456', '.23.'],
        ['.67.', '4578', '3467', '.23.'],
        ['567', '346', '.2.'],
        ['67', '34'],
        ['66', '45'],
        ['66']]


def crown(T, x, foot, s, seed, light=0.0):
    """One near pear tree: a round head of ragged tufts. x, foot: where it stands; s: pixels to a metre there."""
    r, tall = 1.95 * s, 3.9 * s
    cy = foot - tall + 0.92 * r
    ux, uy = (XX - x) / r, (YY - cy) / (0.92 * r)
    rough = 0.34 * (vn(XX - x + 50, YY - cy + 50, 2.2, seed) - 0.5)
    on = np.hypot(ux, uy) + rough <= 1.0
    form = ux * 0.80 - uy * 0.70
    step = 4.4 + light + 3.6 * form
    a, c = XX - x + 80, YY - cy + 80                         # tufts of leaves, each lit at its upper right over a dark gap
    step = step + 5.0 * (vn(a, c, 2.3, seed + 7) - vn(a + 1.1, c - 1.1, 2.3, seed + 7)) + 1.2 * (vn(a, c, 1.3, seed + 9) - 0.5)
    T.put(on, 'or_hood_leaf', whole(np.clip(step, 0.8, 9)))


def orchard(T, O):
    """Ground and trees. O: at, the vanishing point (column, row); high: the eye's height in metres; ranks: the scale (pixels to a metre) of each rank of
    trees, front to back; shift: where the rows lie; lane: the cross lane's first row; ruts: the rows of its wheel tracks; bars: the low sun between the
    trees, (column at the lane's first row, width)."""
    (vx, vy), high = O['at'], O['high']
    s = np.maximum(0.02, (YY - vy) / high)
    u = ((XX - vx) / s / ROW - O['shift']) % 1               # 0 under a row of trees, 0.5 in the middle of a lane
    lane = 2.6 - 1.2 * (np.minimum(u, 1 - u) < 0.22) + 0.9 * (vn(XX * 0.5, YY, 1.3, 3) - 0.5)
    T.put(YY >= vy, 'or_hood_lane', whole(np.clip(lane, 0.5, 4)))
    T.put((YY >= vy) & (np.abs(u - 0.54) < 0.085) & (s < O['ranks'][1]), 'or_hood_leaf', 5.0)    # a strip of sun on the grass
    back = s < O['ranks'][-1] * 1.02                         # the farthest rows close up into one calm sunny band
    T.put((YY >= vy) & back, 'or_hood_leaf', whole(5.4 + 1.4 * (vn(XX * 0.35, YY, 1.0, 5) - 0.5)))
    down = YY - O['lane']
    T.put(down >= 0, 'or_hood_lane', whole(np.clip(2.6 + 1.3 * (vn(XX * 0.3, YY, 1.2, 17) - 0.5) - 1.0 * np.isin(YY, O['ruts']), 1, 4)))
    T.put((down >= 1) & ~np.isin(YY, O['ruts']) & (vn(XX * 0.45 + 0.5 * YY, YY * 0.9, 1.4, 23) > 0.66), 'or_hood_leaf', 2.4)
    for i, (x, wide) in enumerate(O['bars']):
        edge = XX - x + 1.5 * down + 1.6 * (_hash(0 * XX, YY, i) - 0.5)
        T.put((down >= 0) & (edge >= 0) & (edge < wide + 0.25 * down), 'or_hood_leaf', whole(np.clip(O['glow'] - 1.4 * np.isin(YY, O['ruts']) - 1.2 * (edge < 1) + 1.2 * (edge > wide + 0.25 * down - 1.2), 3, 8)))
    for k, (m, tree) in reversed(list(enumerate(zip(O['ranks'], PEAR)))):
        foot = int(round(vy + high * m))
        for j in range(-30, 30):
            x = vx + (j + O['shift']) * ROW * m
            if -5 < x < N + 5:
                left = int(round(x - len(tree[0]) / 2 + 0.01))
                legend = {str(n): ('or_hood_leaf', n + 0.5 * round(2.4 * (_hash(j, k, 3) - 0.5)) + 0.4) for n in range(1, 10)}
                legend['k'] = ('or_hood_rock', 1)
                T.sprite(tree, left, foot, legend)


# ---- what moves

# the tractor, by hand, seen from the side: no real make. R red, L lit red, D red in shade, k tyre, g its lit edge, y hub, e exhaust, u underside;
# the driver: h hair, s skin, c shirt, d shirt in shade, j trousers, w wheel
TRACTOR = ['...hh......',
           '...hs......',
           '..dcc..e...',
           '..dccs.e...',
           '..DjjwRRRL.',
           '.kkkDRRRRRL',
           'kkkkkDRRRRL',
           'kkyykuuDkkg',
           'kkyykuuukyk',
           '.kkk...ukkk']
TRACTOR_INK = dict(R='#D8303C', L='#FF8A5C', D='#8C1C40', k='#1E1A3C', g='#4C4470', y='#F0B45C', e='#3A3460', u='#2A2450', h='#3A2030', s='#F2B48C', c='#A8D0E8', d='#5C86B8',
                   j='#34406E', w='#3A3460')
# barn swallows by hand, heading right: a solid body, a forked tail, one long wing swept back and a shorter one. b steel-blue back, w wing and tail,
# r rust throat, c cream belly
SWALLOW = {
    'glide': ['w.....', '.ww...', '..wbb.', 'w.bbbb', '.wbcr.', 'w.....'],
    'rise': ['w....b', '.w.bbb', '.wwbbr', '..bbc.', 'wwb...', '..w...'],
    'dip': ['w..w..', 'ww.ww.', '.bbbw.', '..cbb.', '...crb'],
    'turn': ['.w....', '.ww...', '..wbb.', '.wbbr.', 'w..c..', '...w..'],
    'far': ['w...', '.wbb', 'w.r.'],
}
SWALLOW_INK = dict(b='#2C3C88', w='#1A2460', r='#D8603C', c='#FFE2C4')
# the small cloud in the lee of the summit, p .. s its tones
CAP_INK = dict(p=5, q=6, r=7, s=8)     # steps of or_hood_snow
CAP = ['....rrr.....', '..qqrrsssr..', '.qqrrrssssrr', '..pppqqqqrr.']


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def way(path, p):
    """Where a bird is at pose p on a closed curve through hand-laid points (column, row), evenly spaced in time."""
    n = len(path)
    q = p / BEATS * n
    i, t = int(q // 1) % n, q % 1
    a, b, c, d = (np.array(path[(i + k) % n], float) for k in (-1, 0, 1, 2))
    return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)


def swallow(path, p, small=False):
    """One swallow at pose p: (its drawing, left column, foot row, flipped). It leans into the way it heads."""
    (x, y), (dx, dy) = way(path, p), way(path, p + 0.5) - way(path, p - 0.5)
    pose = 'far' if small else 'turn' if abs(dx) < 1.1 else 'dip' if dy > 0.8 * abs(dx) else 'rise' if dy < -0.8 * abs(dx) else 'glide'
    rows = SWALLOW[pose]
    left = dx < 0
    return rows, int(round(x - len(rows[0]) / 2)), int(round(y + len(rows) / 2)) - 1, left


# ---- the two pictures

TRACK = N + 12                        # how far apart the two tractors are: one is out of the picture before the other comes in

PLAN = {
    True: dict(
        sky=[(0, 0.6), (8, 2.4), (16, 4.4), (24, 6.6), (30, 8.4)],
        hood=dict(line=[(-1, 28), (6, 25.4), (11, 23), (15, 20.6), (18, 20), (22, 16.4), (26, 11.6), (29, 8.4), (31, 5.6), (33, 3.4), (34.5, 3), (36, 3.6), (38, 4.6), (39.4, 4.4), (41, 7), (43.5, 9.4),
                        (46, 13), (49, 15), (52, 18.6), (56, 21.4), (60, 24.4), (64, 26)], foot=32,
                  ridge=[(35.6, 3), (38, 7), (36, 10.6), (37.4, 13.6), (33.6, 18.4), (34.4, 21.4), (29.6, 26), (28.4, 32)],
                  folds=[([(47.4, 12), (52, 18), (58, 25), (62, 32), (50, 32), (49, 25), (46.4, 19)], 8.0),
                         ([(40.4, 9), (41.8, 14), (40.8, 18), (43.4, 24), (44, 28), (40.6, 25), (38.4, 18.6), (39.6, 13.4)], 5.4),
                         ([(44, 28), (40.6, 25), (36, 29), (34, 32), (46, 32)], 7.4),
                         ([(31, 8), (29.6, 13), (26, 18), (22.4, 25), (20, 32), (26, 32), (27.4, 25), (31, 17.4)], 3.4),
                         ([(19, 20), (16, 23), (8, 29), (13, 32), (18, 26)], 3.6)],
                  rocks=[[(32.6, 3.6), (34.4, 3.4), (36, 4.6), (36.6, 7), (35.4, 10), (34.8, 13), (33.2, 12.6), (32.6, 9.6), (31, 10), (31.4, 7.4)],
                         [(46.6, 15), (48.4, 16.6), (50, 19.4), (52.8, 22.6), (50, 22.6), (48, 20.6), (47, 18)],
                         [(24, 18.6), (25, 20.6), (24.4, 23), (23.6, 24.6), (24.4, 26.4), (21, 26.6), (18.6, 26), (20.6, 24), (21.4, 22.6), (22.8, 21.4)],
                         [(36.6, 25.4), (38.6, 26.6), (41, 31), (34.4, 31), (35.4, 28)]]),
        hills=[dict(line=[(0, 27.6), (5, 26.6), (9, 28.6), (15, 30), (20, 28.8), (24, 30), (32, 30.4), (37, 29.2), (42, 30.4), (49, 29.6), (53, 27.8), (58, 28.6), (64, 26.4)], foot=34, step=2.4, seed=8, tall=2.8)],
        orchard=dict(at=(44, 30), high=11.2, ranks=[1.62, 1.25, 0.98, 0.78, 0.62, 0.48, 0.38, 0.30], shift=0.5, lane=48, ruts=(52, 55), glow=6.0, bars=[(10, 9), (43, 7), (65, 11)]),
        near=[(0, 73, 4.4), (30, 75, 4.6), (60, 73.4, 4.3)], cap=(43, 4), birds=[[(26, 32), (33, 32), (39, 32), (41, 32), (36, 31.6), (28, 32), (20, 32), (13, 31), (8, 20), (5, 15), (4, 11), (8, 10), (12, 13), (13, 17), (12, 21), (18, 32)],
               [(54, 14), (57, 16), (63, 17), (69, 15), (69, 12), (64, 10), (58, 11), (54, 13), (54, 14), (57, 16), (62, 18), (68, 16), (69, 13), (65, 11), (59, 11), (55, 13)]],
        far=[[(14, 4), (18, 5), (23, 3), (25, 4), (22, 6), (17, 6), (12, 5), (11, 3)]],
        tractor=(22, 55)),
    False: dict(
        sky=[(0, 0), (4, 0.8), (8, 1.0), (18, 2.9), (28, 5.6), (38, 8.0)],
        hood=dict(line=[(-1, 39.6), (8, 38.4), (14, 36.6), (19, 34.4), (24, 33.6), (29, 33), (33, 30.4), (38, 28.4), (42, 26.6), (45, 25.2), (46, 22.6), (47.4, 20), (48.6, 17.4), (50, 17), (51.4, 17.6),
                        (53, 18.6), (54.4, 18.4), (56, 21), (58, 23), (60, 26.4), (62, 28.4), (64, 31.6)], foot=43,
                  ridge=[(50.7, 17.0), (52.3, 20.5), (51.0, 23.7), (51.9, 26.3), (49.3, 30.6), (49.9, 33.2), (46.1, 37.2), (45.1, 42.5)],
                  folds=[([(58.5, 24.9), (61.5, 30.2), (65.5, 36.4), (68.2, 42.5), (60.2, 42.5), (59.6, 36.4), (57.9, 31.1)], 8.0),
                         ([(53.9, 22.3), (54.8, 26.7), (54.2, 30.2), (55.9, 35.5), (56.3, 39.0), (54.0, 36.4), (52.6, 30.7), (53.4, 26.2)], 5.4),
                         ([(56.3, 39.0), (54.0, 36.4), (51.0, 39.9), (49.6, 42.5), (57.6, 42.5)], 7.4),
                         ([(47.2, 21.4), (46.1, 25.8), (43.2, 30.2), (40.3, 36.4), (38.4, 42.5), (43.2, 42.5), (44.3, 36.4), (47.2, 29.7)], 3.4),
                         ([(37.6, 32.0), (35.2, 34.6), (28.8, 39.9), (32.8, 42.5), (36.8, 37.2)], 3.6)],
                  rocks=[[(48.5, 17.5), (49.9, 17.4), (51.0, 18.4), (51.4, 20.5), (50.6, 23.2), (50.2, 24.6), (49.0, 24.6), (48.5, 22.8), (47.2, 23.2), (47.5, 20.9)],
                         [(57, 26.4), (58.8, 28), (60.2, 31), (62, 33.8), (59.4, 33.8), (58, 31.4)],
                         [(40.4, 32), (41.6, 33.6), (41.4, 35.4), (43, 37.4), (39.4, 37.8), (35.4, 37.4), (36.8, 35.8), (38.6, 35), (39.2, 33.4)],
                         [(51.6, 36.6), (53, 37.6), (55, 42), (49.6, 42), (50.4, 39.2)]]),
        hills=[dict(line=[(0, 35.6), (8, 34.6), (16, 37), (22, 40), (64, 41)], foot=44, step=0.8, seed=3, tall=1.2, warm=1.0, ramp='or_hood_snow'),
               dict(line=[(0, 37.6), (10, 39), (18, 39.6), (25, 38.4), (30, 39.8), (38, 40), (43, 38.8), (48, 40), (55, 39.2), (60, 37.8), (64, 38.4)], foot=44, step=2.4, seed=8, tall=2.6)],
        orchard=dict(at=(20, 40), high=9.2, ranks=[1.56, 1.20, 0.94, 0.74, 0.58, 0.46, 0.36, 0.28], shift=0.5, lane=54, ruts=(57, 60), glow=5.4, bars=[(3, 8), (36, 6), (59, 9)]),
        near=[(6, 74.6, 4.0), (33, 76.4, 4.2), (61, 74.8, 4.0)], cap=(56, 15), birds=[[(28, 41.4), (36, 41.4), (43, 41.4), (47, 41.4), (43, 41.2), (35, 41.4), (26, 41.4), (17, 41), (10, 32), (5, 28), (3, 24), (5, 22), (6, 26), (11, 31), (15, 33), (20, 41.4)]],
        far=[[(4, 10), (6, 10), (7, 12), (6, 14), (4, 14), (3, 13), (2, 11), (3, 9)]],
        tractor=(14, 60)),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S, A = Tones(), Tones()
        sky(S, P['sky'], ramp='or_hood_sky')
        mountain(A, P['hood'])
        for h in P['hills']:
            forest(A, **h)
        orchard(A, P['orchard'])
        F = Tones()                                             # the near trees, in front of the tractor
        for i, (x, foot, s) in enumerate(P['near']):
            crown(F, x, foot, s, 300 + i)
        for T in (A, F):
            uncross(T)
        _STILL[art] = S, A, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    S, A, F = still(art)
    S.lay(im)
    cx, cy = P['cap']
    cx += round(1.0 - 1.0 * math.cos(2 * math.pi * p / BEATS))
    for j, row in enumerate(CAP):
        for i, ch in enumerate(row):
            if ch != '.' and (art or cx + i >= 55) and cx + i < N:
                im[cy + j, cx + i] = colours('or_hood_snow', np.array(float(CAP_INK[ch])))
    A.lay(im)
    for path in P['far']:
        rows, x, foot, left = swallow(path, p, small=True)
        figure(im, rows, x, foot, SWALLOW_INK, flip=left)
    x, foot = P['tractor']
    for at in (x + TRACK * p / BEATS, x + TRACK * (p / BEATS - 1)):
        figure(im, TRACTOR, int(round(at)), foot, TRACTOR_INK)
    for path in P['birds']:
        rows, x, foot, left = swallow(path, p)
        figure(im, rows, x, foot, SWALLOW_INK, flip=left)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'orchard_view')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('or_hood_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(TRACTOR_INK.values()) | set(SWALLOW_INK.values()))
    pk.finish(problems, code)
