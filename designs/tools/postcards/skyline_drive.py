"""skyline-drive: Skyline Drive, in the Virginia series.

The picture. Sunrise in April from an overlook on Skyline Drive, high on the Blue Ridge. Wooded ridges lie one behind
another, deep blue-green near us and fading through blue to lilac and rose, with thin mist in the valleys between them.
The sun stands half hidden behind the farthest ridge. In front, redbuds bloom before their leaves: magenta-pink flowers
sitting tight along dark slanting branches, a large open tree on the right and a low one in the left corner. The road
comes round a curve along a low wall of rough stones, and a small yellow car waits there with its tail lights glowing.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The car waits, then rolls on along the wall and out of sight behind
the bank under the big redbud, while the sunlight eases back up the ridges. Mist slides through the valleys. Then the
light creeps down again, crest after crest, and the car rolls in round the curve and pulls in where it began. A few petals
drift from the branches. Frame 0: the car at the overlook, the sun on the ridges.

The face. The same view, lower: open sky behind the clock, the ridges begin under the date, and the redbud keeps to the
right-hand column beside the text. Nothing at x 10-54 above row 28 moves.

Text, sky, ridge haze, redbud, bark and green ramps and the helpers are the series' own, from virginia_bluebells.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skyline-drive'
FRAMES, SPEED = 48, 200
META = {"title": "Skyline Drive", "category": "nature",
        "description": "Redbuds bloom at an overlook on Skyline Drive at sunrise, the Blue Ridge fading away in misty "
                       "layers as a small car stops by the stone wall. #virginia #blueridge #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, on the pale sky
TEXT = ('#083624', '#600840')

pk.register_ramps({
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own. The ridges in shade, near (0) to far (10): blue-green, blue, lilac, rose
    'va_skyline_ridge': pk.make_ramp(['#10364A', '#1C5066', '#336E90', '#5A8EBC', '#8AA8D8', '#B4B6E2', '#D8C6E4',
                                      '#F0D0DA']),
    # the same ridges with the first sun on them, near to far: spring green, mauve, rose, peach
    'va_skyline_sun': pk.make_ramp(['#4C9648', '#78AC5C', '#9A86B0', '#C488B8', '#DE90B4', '#F09EB0', '#FAB0A6',
                                    '#FFC8A8']),
    # the road: violet shade to a rose sheen
    'va_skyline_road': pk.make_ramp(['#3A3660', '#5A5482', '#8078A2', '#AA9CBC', '#D8C0CC']),
    # the wall's rough stones: plum joints, violet-brown shade, warm lit tops
    'va_skyline_stone': pk.make_ramp(['#34264A', '#64506C', '#988088', '#C8AC9C', '#F4DCB8']),
    # the car's paint: rust shade, amber, sun yellow, cream
    'va_skyline_car': pk.make_ramp(['#7A3430', '#C86A2C', '#F6A82C', '#FFD050', '#FFF0B0']),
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


# ---- the sky, the ridges and the mist

def sky(stops, sun):
    """The sunrise sky (stops of (row, step of va_sky)) and the sun's disc, which the far ridge then half hides."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r = sun
    d = np.hypot(XX - x, YY - y)
    s = s + 1.8 * np.exp(-((XX - x) / 20.0) ** 2 - ((YY - y) / 6.0) ** 2)
    im = colours('va_sky', whole(np.minimum(s, 9.4), 3))
    im[d < r + 1.6] = arr('#FFEFC0')
    im[d < r] = arr('#FFFBE6')
    return im


def light_at(p):
    """How far the sunlight has come down the ridges at pose p, 0..1: full while the car waits, back up, down again."""
    return float(1 - 0.86 * (ease((p - 5) / 11.0) if p < 18 else ease((30 - p) / 12.0)))


def ridges(im, P, p):
    """The ridges, far to near: (line, step, seed). Each is darkest along its crest and dissolves into the mist that lies
    in front of the next one; the sunlight reaches down from every crest, the farthest first."""
    L = light_at(p)
    n = len(P['ridges'])
    lines = [np.round(curve(line, XX) - 1.1 * (i / (n - 1.0)) ** 1.5 * vn(XX, 0 * XX, 2.2, seed))
             for i, (line, _, seed) in enumerate(P['ridges'])]
    for i, (_, tone, seed) in enumerate(P['ridges']):
        top = lines[i]
        next_ = lines[i + 1] if i + 1 < n else top + P['last']
        on = YY >= top
        d, gap = YY - top, np.maximum(2.0, next_ - top)
        near = i / (n - 1.0)
        # slanting spurs and tree crowns, only near enough to see
        spur = vn(XX + 1.5 * d, 0.35 * d, 4.2, seed + 3) - 0.5
        wood = _hash(XX, YY, seed + 5) - 0.5
        s = tone + 0.8 * np.clip(d / gap, 0, 1) ** 1.6 * (1 - 0.4 * near) + 1.8 * near ** 2 * spur + 0.6 * near ** 2 * wood
        # sunlight
        go = np.clip(L * (1.0 + 0.55 * (n - 1 - i) / n) - 0.28 * near, 0, 1)
        reach = 0.4 + go * (0.5 + P['reach'] * near ** 3)
        w = go * ease(1.3 - d / reach + (0.1 + 3.0 * near ** 2) * spur) * (0.9 - 0.2 * near)
        w = (np.round(w * 5) / 5)[..., None]
        c = colours('va_skyline_ridge', whole(s, 2)) * (1 - w) + colours('va_skyline_sun', whole(s + 0.8 * near, 2)) * w
        # mist in the valley in front of the next ridge, sliding one length a loop
        if i + 1 < n:
            way = 1 if i % 2 else -1
            u = 2 * math.pi * (XX / 64.0 - way * p / BEATS) + 2.1 * i
            thick = 0.50 + 0.34 * np.sin(u) + 0.12 * np.sin(2 * u + i)
            h = next_ - YY
            m = (0.25 + 0.75 * thick) * ease(1.15 - h / (1.2 + 2.0 * thick)) * (0.7 + 0.25 * near)
            m = (np.round(np.clip(m, 0, 0.9) * 8) / 8)[..., None]
            c = c * (1 - m) + (arr('#E2E2F6') * (1 - 0.6 * L) + arr('#FFE6E0') * 0.6 * L) * m
        im[on] = c[on]


# ---- the overlook

def overlook(T, P):
    """The road round its curve, the low wall of rough stones beyond it, and the grass in front."""
    wall, road = curve(P['wall'], XX), curve(P['verge'], XX)
    hi = np.interp(XX, [0, 20, 63], P['high'])
    top = np.round(wall + 0.7 * (vn(XX, 0 * XX, 6.0, 31) - 0.5))
    foot = np.round(wall + hi)
    T.put(YY >= top, 'va_skyline_road', whole(4.6 + 1.4 * vn(XX * 0.35, YY, 2.0, 12) + 0.6 * ease((34 - XX) / 20)))
    T.put((YY >= foot) & (YY < foot + 1), 'va_skyline_road', 2.4)
    edge = (YY >= np.round(road) - 1) & (YY < np.round(road))
    T.put(edge, 'va_skyline_road', 8.6)
    on = (YY >= top) & (YY < foot)
    best, who = np.full((N, N), 99.0), np.zeros((N, N), int)
    for i, (x, h, w) in enumerate(P['stones']):
        cy = wall + h * hi
        d = np.hypot((XX - x) / w, (YY - cy) / 1.25)
        who, best = np.where(d < best, i, who), np.minimum(d, best)
    tone = np.array([(5.4, 7.0, 4.4, 6.2, 5.0, 7.6, 4.0, 6.6)[(i * 5) % 8] for i in range(len(P['stones']))])[who]
    joint = (who != np.roll(who, 1, 1)) & (_hash(XX, YY, 3) > 0.25)
    s = tone + 1.6 * (YY < top + 1) - 1.4 * (YY >= foot - 1)
    T.put(on, 'va_skyline_stone', whole(np.where(joint, s - 2.4, s)))
    grass = YY >= np.round(road)
    d = YY - road
    g = 4.7 + 1.8 * (vn(XX, 1.6 * YY, 3.2, 21) - 0.5) - 0.13 * d + 1.1 * (d < 1.5) + 0.9 * (_hash(XX, YY, 22) > 0.82)
    T.put(grass, 'va_green', whole(g))


def branch(T, pts, light=0.0):
    """A dark redbud branch: pts (column, row, width)."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        steep = abs(y1 - y0) > abs(x1 - x0)
        for i in range(n + 1):
            f = i / n
            x, y, k = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, max(1, int(round(w0 + (w1 - w0) * f)))
            for j in range(k):
                d = j - (k - 1) // 2
                T.dot(x + d * steep, y + d * (not steep), 'va_bark', 0.8 + light + (2.2 if j == 0 and k > 1 else 0))


def bloom(T, pts, full, seed):
    """Flowers sitting tight along a branch: small clusters on either side of it, bark showing between them."""
    walk = 0.0
    for part, ((x0, y0, _), (x1, y1, _)) in enumerate(zip(pts, pts[1:])):
        tip = part == len(pts) - 2
        ln = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
        n = max(1, int(round(ln / 1.0)))
        for i in range(n):
            f = (i + 0.5) / n
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
            walk += 1
            h = [float(_hash(round(x), round(y), seed + j)) for j in range(6)]
            if float(vn(walk, 0.0, 2.6, seed)) > full and not tip:
                continue
            side = 1 if h[0] > 0.5 else -1
            for k, s in ((side, 0.6 if tip else 1.0), (-side, 0 if tip else 0.72), (0, 1.1 if tip else 0.55),
                         (2 * side, 0 if tip else 0.22)):
                if h[(k + 2) % 4 + 1] < s:
                    px, py = x + nx * k * 1.05, y + ny * k * 1.05
                    up = -ny * k * 0.9 - nx * k * 0.5
                    T.dot(px, py, 'va_redbud', whole(5.2 + 1.5 * up + 1.8 * (h[4] - 0.4)))


def redbuds(T, P):
    for pts in P['trunks']:
        branch(T, pts)
    for i, (full, pts) in enumerate(P['boughs']):
        branch(T, pts)
        bloom(T, pts + [(2 * pts[-1][0] - pts[-2][0] - (pts[-1][0] - pts[-2][0]) * 0.8,
                         2 * pts[-1][1] - pts[-2][1] - (pts[-1][1] - pts[-2][1]) * 0.8, 1)], full + 0.06, 60 + 7 * i)


# ---- the car

# one small car of our own, seen from its side and a little behind: a long cabin, a short sloping nose
CAR = ['.nNNNn....',
       'nggkgGn...',
       'abbbbbbNNa',
       'rbbbbbbbbh',
       'attcccttca',
       '.uu...uu..']
PAINT = {'n': ('va_skyline_car', 6.6), 'N': ('va_skyline_car', 8.6), 'k': ('va_skyline_ridge', 0.6),
         'g': ('va_skyline_ridge', 2.6), 'G': ('va_skyline_ridge', 5.4), 'a': ('va_skyline_car', 4.6),
         'b': ('va_skyline_car', 6.0), 'c': ('va_skyline_car', 4.6), 'h': ('va_lamp', 9.6),
         'u': ('va_bark', 0.4), 't': ('va_bark', 1.6)}


def car_at(p):
    """The car's columns from its place at the overlook at pose p, and how strongly its tail lights glow."""
    if p <= 4:
        return 0, 0.7
    if p <= 15:
        return (1, 3, 5, 8, 11, 14, 17, 20, 23, 26, 29)[p - 5], 0.35
    if p < 19:
        return None, 0
    return (-35, -32, -29, -26, -23, -20, -17, -14, -11, -8, -5, -3, -1)[p - 19], 0.35 if p < 28 else 1.0


def car(im, P, p):
    dx, glow = car_at(p)
    if dx is None:
        return
    T, x0 = Tones(), P['car'] + dx
    foot = int(round(float(curve(P['lane'], min(63, max(0, x0 + 5))))))
    for j in range(2):
        for i in range(-1, 11):
            x, y = x0 + i, foot + j
            if 0 <= x < N and y < N and (j == 0 or 0 < i < 10):
                im[y, x] = colours('va_skyline_road', 1.6 + 0 * XX)[0, 0]
    soft = np.exp(-((XX - (x0 - 1)) / 2.6) ** 2 - ((YY - (foot - 1.8)) / 1.7) ** 2) * (XX < x0) * glow * 0.75
    soft = (np.round(soft * 6) / 6)[..., None]
    im[:] = im * (1 - soft) + arr('#FF6A80') * soft
    T.sprite(CAR, x0, foot, PAINT)
    T.lay(im)
    if 0 <= x0 < N:
        im[foot - 2, x0] = arr('#C8283C') * (1 - glow) + arr('#FF4A48') * glow


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 3.0), (5, 4.4), (10, 6.2), (15, 7.8), (20, 8.4)], sun=(22, 14.6, 4.3), last=6, reach=3.8,
        ridges=[([(0, 16.5), (9, 14.8), (19, 16.4), (30, 15.2), (43, 13.4), (54, 14.6), (64, 16)], 7.3, 2),
                ([(0, 18.4), (8, 19.8), (19, 19.2), (31, 20.6), (42, 18.4), (53, 17), (64, 18.6)], 6.2, 5),
                ([(0, 23.8), (7, 22), (15, 21.6), (26, 24), (38, 24.6), (50, 22.4), (64, 20.6)], 5.0, 8),
                ([(0, 25), (12, 26.8), (22, 28), (33, 26.6), (44, 25.2), (54, 26), (64, 28)], 3.9, 11),
                ([(0, 31), (9, 28.8), (18, 29.4), (30, 32.2), (44, 31.6), (64, 28.6)], 2.7, 14),
                ([(0, 32.4), (14, 35), (27, 35.6), (40, 33.2), (52, 34), (64, 36)], 1.6, 17),
                ([(0, 40), (12, 37.6), (22, 38), (36, 41), (50, 42), (64, 40)], 0.5, 20)],
        wall=[(0, 50), (7, 47.6), (16, 45.6), (28, 44.6), (44, 44.6), (64, 45.4)], high=(4.6, 4, 3.4),
        verge=[(0, 66), (10, 62.4), (20, 58.4), (32, 56), (42, 54.4), (50, 49), (57, 43.6), (64, 41)],
        lane=[(0, 57), (8, 54.4), (18, 52), (30, 51), (64, 51)], car=25,
        stones=[(0, .3, 2.2), (2, .9, 1.4), (4.5, .4, 1.6), (7, .8, 2.4), (9.4, .2, 1.3), (12, .6, 1.9), (15.6, .3, 2.6),
                (15, 1, 1.5), (19.5, .7, 1.5), (22, .2, 1.4), (24.6, .7, 2.5), (28.4, .3, 1.5), (31.5, .6, 2.1),
                (34.6, .2, 1.3), (36, .9, 1.7), (39.4, .4, 2.4), (43, .7, 1.4), (46, .3, 2), (50, .6, 2), (55, .4, 2.6)],
        trunks=[[(56, 64, 4), (54.6, 56, 3), (51, 46, 2.4), (47, 37, 2)], [(55, 57, 3), (59, 45, 2.2), (59.6, 33, 2)],
                [(59, 46, 2), (64, 37, 1.6)], [(-1, 66, 3), (2, 57, 2)]],
        boughs=[(.62, [(47, 37, 2), (42, 29, 1), (39, 22, 1), (35, 16, 1)]),
                (.66, [(50, 43, 1), (43, 39, 1), (37, 38, 1), (32, 35, 1)]),
                (.62, [(48, 39, 1), (49, 29, 1), (46, 20, 1), (45, 11, 1)]),
                (.60, [(59.6, 33, 2), (57, 22, 1), (53, 11, 1), (52, 2, 1)]),
                (.64, [(59, 36, 1), (54, 28, 1), (52, 20, 1)]),
                (.62, [(58, 26, 1), (62, 17, 1), (63, 7, 1)]),
                (.62, [(55, 16, 1), (48, 8, 1), (41, 5, 1)]),
                (.70, [(64, 37, 1), (62, 30, 1), (64, 22, 1)]),
                (.60, [(57, 22, 1), (59, 12, 1), (57, 3, 1)]),
                (.60, [(45, 34, 1), (39, 32, 1), (33, 27, 1)]), (.62, [(47, 22, 1), (42, 16, 1), (40, 11, 1)]),
                (.60, [(53, 12, 1), (48, 3, 1)]), (.60, [(58, 41, 1), (54, 36, 1), (53, 31, 1)]),
                (.66, [(2, 57, 2), (6, 49, 1), (11, 43, 1), (13, 37, 1)]), (.60, [(1, 59, 1), (0, 51, 1), (2, 45, 1)]),
                (.74, [(0, 64, 1), (5, 60, 1), (10, 58, 1), (14, 55, 1)])],
        petals=[(36, 30, 2, -1), (44, 34, 11, -1), (40, 24, 20, -1)], free=0),
    False: dict(
        sky=[(0, 2.6), (8, 3.6), (16, 5.2), (24, 7.2), (30, 8.4)], sun=(24, 30, 3.6), last=5, reach=1.5,
        ridges=[([(0, 30), (9, 28.6), (20, 30.4), (31, 29.4), (43, 28.2), (54, 29), (64, 30.4)], 7.0, 2),
                ([(0, 31.4), (8, 33), (19, 32.6), (31, 33.6), (42, 32), (53, 30.8), (64, 32)], 5.8, 5),
                ([(0, 36), (8, 34.6), (17, 34.8), (28, 36.8), (40, 37), (50, 35.4), (64, 34)], 4.4, 8),
                ([(0, 37.4), (12, 39.2), (23, 40), (34, 38.8), (46, 37.8), (64, 40)], 3.0, 11),
                ([(0, 42.4), (9, 40.8), (18, 41.4), (30, 43.6), (44, 43), (64, 41)], 1.7, 14),
                ([(0, 44), (13, 45.8), (24, 46.6), (38, 45), (52, 45.6), (64, 47)], 0.5, 17)],
        wall=[(0, 54), (7, 51.6), (16, 49.8), (28, 49), (44, 49), (64, 49.6)], high=(4.4, 3.8, 3.2),
        verge=[(0, 69), (10, 65.6), (20, 62), (32, 60), (42, 58.6), (49, 54), (56, 48), (64, 45)],
        lane=[(0, 60.4), (8, 58), (18, 56), (30, 55), (64, 55)], car=24, stones=None,
        trunks=[[(57, 66, 4), (55.6, 59, 3), (52, 50, 2.2), (49, 42, 2)], [(56, 59, 3), (59.6, 48, 2.2), (60, 37, 2)],
                [(-1, 66, 2.4), (2, 60, 2)]],
        boughs=[(.66, [(49, 42, 1), (45, 36, 1), (40, 32, 1)]),
                (.66, [(51, 47, 1), (46, 44, 1), (40, 43, 1), (36, 41, 1)]),
                (.62, [(50, 43, 1), (51, 34, 1), (49, 28, 1)]),
                (.62, [(60, 37, 2), (58, 25, 1), (55, 14, 1), (55, 5, 1)]),
                (.64, [(60, 39, 1), (55, 33, 1), (54, 26, 1)]),
                (.62, [(58, 26, 1), (61, 16, 1), (63, 5, 1)]),
                (.70, [(60, 42, 1), (63, 34, 1), (62, 26, 1)]),
                (.60, [(48, 40, 1), (43, 38, 1), (37, 35, 1)]), (.62, [(56, 18, 1), (51, 11, 1), (49, 4, 1)]),
                (.60, [(58, 46, 1), (55, 41, 1), (54, 36, 1)]),
                (.66, [(2, 60, 2), (5, 53, 1), (9, 48, 1), (12, 43, 1)]), (.60, [(1, 61, 1), (0, 54, 1), (1, 48, 1)]),
                (.74, [(1, 65, 1), (5, 62, 1), (9, 61, 1), (12, 58, 1)])],
        petals=[(40, 37, 2, -1), (46, 39, 11, -1), (36, 35, 20, -1)], free=29),
}
PLAN[False]['stones'] = PLAN[True]['stones']
_STILL = {}


def petals(im, P, p):
    """A few petals let go and drift down on the air, one pixel each."""
    for i, (x, y, at, way) in enumerate(P['petals']):
        k = (p - at) % BEATS
        if k < 13:
            px, py = x + way * round(1.5 * k + 1.2 * math.sin(0.9 * k + i)), y + round(1.35 * k)
            if 0 <= px < N and P['free'] <= py < N - 3:
                im[py, px] = arr(ramp('va_redbud', 7.4))


def still(art):
    if art not in _STILL:
        P, G, F = PLAN[art], Tones(), Tones()
        overlook(G, P)
        road = curve(P['verge'], XX)
        for i, name in enumerate(G.names):       # the bank in front hides the car
            F.put((G.name == i) & (YY >= np.round(road)), name, G.step)
        redbuds(F, P)
        _STILL[art] = sky(P['sky'], P['sun']), G, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, G, F = still(art)
    im = back.copy()
    ridges(im, P, p)
    lift = 0.9 * (round(light_at(p) * 6) / 6) - 0.6
    G.lay(im, lift + 0 * XX)
    car(im, P, p)
    petals(im, P, p)
    F.lay(im, lift + 0 * XX, ('va_green',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'morning')


if __name__ == '__main__':
    skies = {'sunrise': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['sun'])[0:26, 24]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
