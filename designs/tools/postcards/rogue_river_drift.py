"""rogue-river-drift: a wooden drift boat on the Rogue River, for the Oregon series.

The picture. A clear evening in late May in the wild canyon of the Rogue. Steep forested walls fall to the river on both sides, dark fir with the bright
new leaf of oak and maple among them, smooth dark rock along the waterline. The low sun on the right lights the left wall gold; the right wall stands in cool
violet-green shade, and the canyon's next bend is soft blue haze. The water is clear jade. A varnished wooden drift boat, its flat bottom swept up at both
ends, slides down a glassy tongue toward a small white riffle, seen from the bank a little above. Its rower, in a cap and a bright life vest, holds both oars
clear of the water and drops fall from the blades. An osprey flies upriver with a silver fish held head first beneath it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the boat on the tongue, oars lifted, the osprey overhead. The boat
drifts a few pixels down to the riffle and rocks once; the rower dips the oars and pulls one slow stroke against the current, which carries the boat back
up to where it was, and lifts them again, dripping. The osprey flies on out of the picture, and another like it comes in and reaches the first one's place as
the loop ends. The water slides in whole pixels.

The face. Plain evening sky lies behind the clock and the date, the canyon's walls stand in the side columns, and the osprey flies below row 28. Nothing at
x 10-54 above row 28 changes.

How it is drawn. The boat (`boat`) is four hand-laid lines (near rail, far rail, chine, waterline) on which a pitch is a whole-pixel slope, so it is never cut in
parts. The walls (`slope`) are single trees on a jittered lattice between a skyline and a shore, growing toward us, each lit on the sun's side. Rower and
osprey are drawn by hand. `or_rogue_*` are this design's own ramps; the others are the series'.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rogue-river-drift'
FRAMES, SPEED = 48, 200
META = {"title": "Rogue River", "category": "nature",
        "description": "A wooden drift boat slides through a green canyon of the Rogue River with its oars lifted, while an osprey carries a fish "
                       "overhead. #oregon #rogueriver #pixelart"}
TEXT = ('#4C0A2C', '#06325A')         # the series' day pair: a marionberry clock and a lake-blue date

pk.register_ramps({
    # the series' ramps (gorge_wildflowers.py)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # the wall in shade: ink violet (0-2), violet-green (3-5), soft sage (6-7), sky light on leaves (8-10)
    'or_rogue_shade': pk.make_ramp(['#1A1A44', '#243458', '#28505C', '#44745E', '#86A072', '#D0D298']),
    # oak and maple in new leaf, in evening light: blue-green (0-2), leaf (3-5), gold-green (6-7), gold (8-10)
    'or_rogue_maple': pk.make_ramp(['#123C48', '#246444', '#5C9038', '#ACB43C', '#F0CE58', '#FFEEA4']),
    # the canyon's far bend: blue-green haze (0-4), silver-green (5-6), warm haze (7-10)
    'or_rogue_haze': pk.make_ramp(['#2C5A84', '#447C9C', '#6EA2AE', '#A6C6BC', '#E6DFC0', '#FFEFC4']),
    # this river: deep pool (0-2), jade (3-5), clear jade with light in it (6-7), shine (8-10)
    'or_rogue_jade': pk.make_ramp(['#06283E', '#0A4A54', '#12766A', '#3CA884', '#9CD6A4', '#FFF0B8']),
    # its white water: blue-green hollow (0-3), ice (4-6), cream (7-10)
    'or_rogue_foam': pk.make_ramp(['#147468', '#3C9C90', '#8CCCBC', '#C8E6DC', '#F4F4E2', '#FFFCEC']),
    # varnished wood: wine shade (0-2), red-brown (3-4), honey (5-7), the pale rail (8-10)
    'or_rogue_varnish': pk.make_ramp(['#32142E', '#6E2A34', '#B05430', '#E48A3C', '#FCC878', '#FFF4D2']),
})
FINE = ('or_sky', 'or_rogue_haze')     # laid in quarter steps; the others in half steps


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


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


# ---- the canyon

def tree(T, x, foot, tall, kind, ramp, step, light, seed):
    """One tree on a wall: a ragged fir or a round new-leafed crown, lit on its right by `light` steps."""
    x = round(x)
    top = round(foot - tall)
    for y in range(max(0, top), min(N - 1, round(foot)) + 1):
        d = y - top
        if kind == 'fir':
            wide = 0.2 + 0.27 * d * (1.15 if (d + seed) % 3 == 1 else 0.8)
            a, b = wide * (0.8 + 0.5 * _hash(seed, d, 1)), wide * (0.8 + 0.5 * _hash(seed, d, 2))
        else:
            u = (d + 0.5) / (tall + 1) * 2 - 1
            a = b = (0.62 * tall) * math.sqrt(max(0, 1 - u * u)) * (0.85 + 0.3 * _hash(seed, d, 3))
        for q in range(round(x - a), round(x + b) + 1):
            side = (q - x) / max(1.0, b)
            s = step + light * side - 1.5 * d / max(2, tall) + (1.0 if d < 2 else 0) + 0.9 * (_hash(q, y, seed) - 0.5)
            if 0 <= q < N:
                T.dot(q, y, ramp, round(2 * max(0.5, min(9, s))) / 2)


def slope(T, W):
    """One forested wall. W: side (-1 left, 1 right), sky (its skyline, column and row), shore (its waterline), the ramps and steps of its fir and its
    broadleaf trees, light (how far its sunny sides are lit), size (tree height far off and near), leafy (the share of oak and maple), seed."""
    top, low = curve(W['sky'], XX), curve(W['shore'], XX)
    on = (YY >= top) & (YY <= low) & (XX >= W['x'][0]) & (XX <= W['x'][1])
    T.put(on, W['fir'][0], whole(np.clip(W['fir'][1] - 1.6 + 1.2 * (vn(XX, YY, 2.6, W['seed']) - 0.5), 0.5, 8)))
    rnd = np.random.RandomState(W['seed'])
    trees = []
    x = W['x'][0] - 3.0
    while x < W['x'][1] + 3:
        t = np.clip((x - W['far']) / (W['near'] - W['far']), 0, 1)
        tall = W['size'][0] + (W['size'][1] - W['size'][0]) * t
        a, b = float(curve(W['sky'], x)), float(curve(W['shore'], x))
        y = a + tall * 0.35
        while y < b:
            px, py = x + rnd.uniform(-0.9, 0.9) * (0.6 + 0.12 * tall), y + rnd.uniform(-0.25, 0.25) * tall
            patch = float(vn(px, py * 1.2, 7.0, W['seed'] + 5)) + rnd.uniform(-0.16, 0.16)
            leafy = patch > 1 - W['leafy'] - 0.12 * (py - a) / max(1, b - a)
            h = tall * rnd.uniform(0.8, 1.25) * (0.62 if leafy else 1.0)
            trees.append((min(py, b - 0.4), px, h, leafy, rnd.randint(1, 900), W['high'] * (0.5 - (py - a) / max(1, b - a))))
            y += tall * 0.56
        x += 0.50 * tall
    for py, px, h, leafy, seed, up in sorted(trees):
        ramp, step = W['leaf'] if leafy else W['fir']
        gone = 1.1 * (float(vn(px, py, 9.0, W['seed'] + 9)) - 0.5)
        tree(T, px, py, h, 'leaf' if leafy else 'fir', ramp, step + gone + up, W['light'], seed)


def shore_rock(T, W):
    """Smooth dark rock along a wall's waterline: long low shelves of unlike length and height (column of the middle, half width, height, lean of the top), each
    with a lit top, a darker face and a wet foot, and brush coming down between them."""
    low = np.round(curve(W['shore'], XX))
    for i, (x, half, high, lean) in enumerate(W['rock']):
        u = (XX - x) / half
        top = low - high * np.clip(1.35 - np.abs(u) ** 3, 0, 1) - lean * u + 0.8 * (vn(XX, 0 * XX, 2.2, W['seed'] + i) - 0.5)
        on = (np.abs(u) < 1) & (YY >= np.round(top)) & (YY <= low)
        d = YY - np.round(top)
        s = W['stone'] + W['glow'] * np.clip(0.4 + 0.8 * u, -0.4, 1) - 0.7 * d + 1.4 * (d < 1) + 1.0 * (vn(XX - 0.8 * d, YY, 2.4, 60 + i) - 0.5)
        s = np.where(YY >= low, 0.8, s)
        T.put(on, 'or_basalt', whole(np.clip(s, 0.6, 8.0)))


def ridge(T, line, foot, step, seed):
    """The canyon's next bend in haze: a ragged skyline of far firs, paler toward its foot."""
    top = np.round(curve(line, XX) + 1.3 * (vn(XX, 0 * XX, 2.7, seed) - 0.5))
    d = YY - top
    fold = vn(XX - 0.8 * d, YY * 0.5, 3.4, seed + 1) - 0.5
    T.put((d >= 0) & (YY <= foot), 'or_rogue_haze', whole(np.clip(step + 0.10 * d + 1.0 * fold * (d > 0), 0, 9), 2))


def close(T):
    """Fill lone specks of sky among the crowns with the tone beside them."""
    for _ in range(3):
        far = np.isin(T.name, [T.index('or_sky'), T.index('or_rogue_haze')])
        for y, x in zip(*np.where(far)):
            box = [(b, a) for b in range(max(0, y - 1), min(N, y + 2)) for a in range(max(0, x - 1), min(N, x + 2)) if not far[b, a]]
            if len(box) >= 5:
                T.step[y, x], T.name[y, x] = T.step[box[-1]], T.name[box[-1]]


# ---- the river

def loops(x, p, scale, row, seed, turn=32):
    """Smooth noise along x that has slid `p` pixels, and is the same again after `turn` of them."""
    x = (x - p) % turn
    t = x / turn
    return vn(x * scale, row, 1.2, seed) * (1 - t) + vn((x - turn) * scale, row, 1.2, seed) * t


def river(im, P, p):
    """The water at pose p: deep clear jade, gold-green where it holds the lit wall, dark under the shaded one. Long level bars slip down it a whole pixel at
    a time; on the glassy tongue the streaks run with the current instead and its two edges shine."""
    on = still(P['art'])[1]
    near = np.clip((YY - P['water']) / (63 - P['water']), 0, 1)
    off = (XX - curve2(P['tongue'], YY)) / np.interp(YY, [P['water'], 63], P['wide'])
    s = np.interp(YY, *zip(*P['depth']))
    low = curve(P['walls'][0]['shore'], XX)
    s = s + 2.6 * np.clip(1 - (YY - low) / (6 + 0.14 * (32 - XX)), 0, 1) * np.clip((33 - XX) / 9, 0, 1) - 1.6 * np.clip((XX - 38) / 22, 0, 1)
    row = np.floor(YY / np.where(near > 0.4, 2, 1))
    bar = loops(XX + np.floor(32 * _hash(row, 1, 4)), np.floor(p / 2) * 2, 0.36 - 0.16 * near, row, 21) - 0.5
    flow = loops(YY, p, 0.16, np.floor(off * 3.2 + 9), 25) - 0.5
    glass = np.clip(3 * (1 - np.abs(off)), 0, 1)
    s = s + 2.6 * bar * (1 - glass) + (1.9 * flow + 0.5) * glass
    s = s + 1.3 * np.clip(1 - 5 * np.abs(np.abs(off) - 1), 0, 1) * (flow > -0.05) * (near > 0.2)
    im[on] = colours('or_rogue_jade', whole(np.clip(s, 0.8, 7.6), 2))[on]


def curve2(pts, y):
    return np.interp(y, [q[1] for q in pts], [q[0] for q in pts])


def riffle(im, P, p):
    """A small patch of broken white water. Under it the jade turns pale and ragged; over it run a few wandering crests that lean across the current, each
    a 1 px line of cream broken by ice, with a deep hollow below. The breaks slide along each crest by whole pixels."""
    on = still(P['art'])[1]
    cx, cy, rx, ry = P['rapid']
    lean = YY - cy - 0.16 * (XX - cx)
    r = np.hypot((XX - cx) / rx, lean / ry) + 0.7 * (vn(XX * 0.6, YY * 1.4, 2.2, 31) - 0.5)
    pale = on & (r < 0.86)
    bar = loops(XX + 9 * np.floor(YY / 2), np.floor(p / 2) * 2, 0.4, np.floor(YY), 33) - 0.5
    im[pale] = colours('or_rogue_foam', whole(np.clip(1.2 + 1.6 * (1 - r) + 2.0 * bar, 0, 3.4), 2))[pale]
    for i, (line, seed) in enumerate(P['crests']):
        a, b = line[0][0], line[-1][0]
        for x in range(max(0, a), min(N - 1, b) + 1):
            y = int(round(float(curve(line, float(x)))))
            end = min(x - a, b - x)
            v = (x - p * 0.5 * (1 if i % 2 else 2) // 1 + seed) % 16            # two unlike pieces and two unlike breaks in 16 px
            ink = 8.8 if v in (1, 2, 3, 4, 5, 10, 11, 12) else 5.4 if v in (0, 6, 9, 13) else None
            if end < 1 and ink:
                ink = 5.4
            for j, tone in ((0, ink), (1, 6.4 if v in (2, 3, 4, 11) and end > 2 else 1.0 if ink else None)):
                if tone and 0 <= y + j < N and on[y + j, x]:
                    im[y + j, x] = colours('or_rogue_foam', np.array(tone))


# ---- the boat

# the drift boat by four lines over its length (0 the stern .. 25 the bow, downstream): rows above (-) and below (+) the waterline
NEAR = [(0, -6.6), (3, -5.2), (8, -3.9), (13, -3.6), (18, -4.6), (22, -6.8), (25, -9.4)]
FAR = [(0, -7.2), (3, -7.0), (8, -6.7), (13, -6.5), (18, -7.0), (22, -8.2), (25, -9.6)]
CHINE = [(0, -5.0), (2, -2.6), (4, -0.9), (7, 0.3), (12, 0.7), (17, 0.3), (20, -1.4), (23, -5.2), (25, -8.6)]
LONG = 26


def boat(im, x0, foot, pitch, part):
    """The boat with its stern at column x0 and its waterline on row `foot`. pitch: rows its bow goes down and its stern up. part: 'back', all that lies
    behind the rower, or 'side', its near side."""
    def dot(x, y, step):
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = colours('or_rogue_varnish', np.array(float(step)))
    for i in range(LONG):
        tip = pitch * (i - 12.5) / 12.5
        rail, far, low = (int(round(foot + tip + float(curve(line, i)))) for line in (NEAR, FAR, CHINE))
        x = x0 + i
        if part == 'back':
            for y in range(far, rail):                      # the far side's inner face in the sun, the floor in shade
                dot(x, y, 8.2 if y == far else 5.0 if y == far + 1 else 2.2)
        else:
            low = max(low, rail)
            for y in range(rail, low + 1):
                d = y - rail
                s = 9.4 if d == 0 else 5.0 if d == 1 else 6.6 if d < low - rail else 3.6
                if d and i > 17:
                    s += 0.8
                if d and i < 4:
                    s -= 1.0
                dot(x, y, s)


# the rower by hand, facing downstream (right): c cap, C its lit top, b its brim, h hair, s skin, v vest, w its lit edge, d its shade, a sleeve, t legs, in the hull's shade
ROWER = {
    'sit': ['.ccC..',
            '.cccbb',
            '.hss..',
            '.hss..',
            'dvvw..',
            'dvvaas',
            'dvvvas',
            '.dvv..',
            '.ttttt'],
    'reach': ['..ccC..',
              '..cccbb',
              '..hss..',
              '..hss..',
              '.dvvw..',
              'dvvaaas',
              'dvvv..s',
              '.dvv...',
              '.ttttt.'],
    'pull': ['.ccC..',
             '.cccbb',
             '.hss..',
             '.hss..',
             'dvvw..',
             'dvvas.',
             '.dvvs.',
             '.dvvw.',
             '.ttttt'],
}
ROWER_INK = dict(c='#28407E', C='#5C80C0', b='#1C2A5C', h='#3A2030', s='#E8A878', v='#F0442C', w='#FF8A54', d='#A81E3C', a='#F4E0C0', t='#5A2432')
OAR, BLADE = '#F4DCA4', '#FFF6DC'

# both oars at each stage of the stroke, from the boat's stern and waterline: (lock, blade's tip), near one then far one
OARS = {
    'up': ((11, -5), (-4, -12), (15, -7), (27, -16)),
    'half': ((11, -5), (-6, -7), (15, -7), (28, -14)),
    'catch': ((11, -5), (-3, 1), (15, -7), (25, -13)),
    'mid': ((11, -5), (-1, 3), (15, -7), (24, -13)),
    'end': ((11, -5), (2, 4), (15, -7), (23, -13)),
}


def oar(im, x0, foot, lock, tip):
    """One oar from its lock to its blade's tip: a thin pale shaft and a blade two pixels wide."""
    (a, b), (c, d) = lock, tip
    n = max(abs(c - a), abs(d - b))
    for i in range(n + 1):
        t = i / n
        x, y = int(round(a + (c - a) * t)), int(round(b + (d - b) * t))
        far = n - i < 5
        for j in (0, 1) if far and 0 < n - i < 5 else (0,):
            q = (x0 + x, foot + y + j) if abs(c - a) >= abs(d - b) else (x0 + x + j, foot + y)
            if 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(BLADE if far else OAR)


def water_under(im, P, x0, foot, p):
    """What the boat does to the water: a dark line under its bottom and its warm reflection in short dashes on every second row."""
    for i in range(2, 23):
        for r, a, b, ramp, s in ((1, 3, 20, 'or_rogue_jade', 0.8), (2, 5, 21, 'or_rogue_jade', 1.6)):
            if a <= i <= b and 0 <= x0 + i < N and foot + r < N:
                im[foot + r, x0 + i] = colours(ramp, np.array(s))
    for r, dashes in ((3, ((6, 11), (14, 18))), (5, ((8, 10), (12, 16))), (7, ((9, 12),))):
        slip = int(round(0.8 * math.sin(2 * math.pi * (p / BEATS + 0.2 * r))))
        for a, b in dashes:
            for i in range(a + slip, b + slip + 1):
                if 0 <= x0 + i < N and foot + r < N:
                    im[foot + r, x0 + i] = colours('or_rogue_varnish', np.array(5.2 - 0.35 * r))


# ---- the osprey

# by hand, flying left (upriver), seen from the side and a little above: a slim body two pixels deep, the long wings bent at the wrist, and the fish one clear row
# below on two dark talons, head first. w white, g its shade, k eye stripe, hooked bill and talons, d dark near wing, b its brown edge, f far wing,
# t tail bar, o the fish's steel-blue back, s its silver belly
_BODY = ['wkkkwwwwwwtw....',
         'k.gwwwww..ttw...',
         '....k..k........',
         '....oooo........',
         '...osssso.......']
OSPREY = {
    'up': ['............dddd',
           '.fff......ddddd.',
           'ffff....dddddd..',
           '..fff..dddd.....',
           '....ffdddb......',
           '.www.fddb.......'] + _BODY,
    'glide': ['................',
              '...........ddd..',
              '.fff.....ddddddd',
              'ffffff.dddd...dd',
              'f...ffdddb......',
              '.www.fddb.......'] + _BODY,
}
OSPREY_INK = dict(w='#FFF8E8', g='#B8C0D8', k='#1C1834', d='#2C2038', b='#6A4840', f='#4A3850', t='#6A4840', s='#DCEAF4', o='#34507E')


def flight(p):
    """Where the osprey of the story is at pose p, (pixels right of its place in frame 0, rows up), or None: slow over the open haze, quick and a little
    higher past the trees. The first one leaves on the left; its look-alike comes in on the right and has reached the first one's place as the loop ends."""
    return {0: (0, 0), 1: (-2, 0), 2: (-4, 0), 3: (-6, 0), 4: (-9, 1), 5: (-16, 2), 6: (-24, 3), 7: (-32, 4),
            24: (26, 3), 25: (20, 2), 26: (15, 1), 27: (12, 1), 28: (9, 0), 29: (6, 0), 30: (4, 0), 31: (2, 0)}.get(p)


def figure(im, rows, x, foot, ink):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


PLAN = {
    True: dict(
        art=True, sky=[(0, 2.2), (5, 4.6), (10, 7.0), (16, 8.8)],
        ridges=[dict(line=[(14, 8), (22, 10), (30, 9), (38, 12), (48, 10), (56, 8)], foot=30, step=5.0, seed=3),
                dict(line=[(14, 12), (24, 15), (33, 19), (41, 16), (50, 12), (58, 10)], foot=30, step=3.0, seed=6)],
        walls=[dict(side=-1, sky=[(-4, -6), (6, -1), (14, 7), (22, 16), (30, 25), (34, 27)], shore=[(-4, 39), (8, 35), (18, 31.5), (28, 28.4), (34, 27)], x=(0, 33), far=32, near=0,
                    fir=('or_fir', 5.0), leaf=('or_rogue_maple', 5.0), high=2.2, light=2.0, size=(3.2, 10), leafy=0.44, seed=4, fall=-0.30, stone=4.6, glow=2.6,
                    rock=[(27, 3.4, 1.2, .2), (20, 4.4, 2.6, -.5), (11.5, 3.6, 1.4, .3), (3, 6.6, 4.0, -.8)]),
               dict(side=1, sky=[(33, 27), (40, 23), (48, 13), (55, 3), (68, -8)], shore=[(32, 27), (40, 28.6), (50, 32), (58, 35), (68, 39)], x=(33, 63), far=34, near=63,
                    fir=('or_rogue_shade', 3.2), leaf=('or_rogue_shade', 5.6), high=1.4, light=1.4, size=(3.2, 10), leafy=0.30, seed=8, fall=0.30, stone=2.6, glow=0.8,
                    rock=[(38.5, 2.8, 1.0, 0), (45.5, 3.8, 2.6, .5), (53, 3, 1.2, -.2), (61, 6, 4.2, .8)])],
        water=27, depth=[(27, 6.4), (34, 5.2), (42, 4.4), (52, 3.6), (63, 2.6)], tongue=[(33, 27), (28, 36), (34, 48), (46, 63)], wide=(2, 13),
        rapid=(51, 53.5, 13.5, 6.6), crests=[([(45, 47), (50, 46.4), (56, 48), (61, 48)], 3), ([(40, 50), (46, 50.6), (52, 49.6), (57, 51)], 9), ([(47, 53), (53, 53.8), (58, 53), (64, 54.6)], 0), ([(38, 54), (43, 55.2), (49, 55.6)], 6), ([(45, 58), (51, 57), (56, 58.2), (62, 58)], 12)],
        boat=(16, 47), bird=(26, 16), climb=1),
    False: dict(
        art=False, sky=[(0, 1.2), (10, 2.0), (18, 3.3), (24, 5.0), (30, 8.2)],
        ridges=[dict(line=[(8, 25), (20, 27), (30, 26), (40, 27.4), (48, 26), (60, 24)], foot=43, step=5.0, seed=3),
                dict(line=[(8, 27), (22, 29), (32, 31), (42, 29.4), (50, 27), (60, 26)], foot=43, step=3.2, seed=6)],
        walls=[dict(side=-1, sky=[(-4, 4), (4, 10), (9, 18), (13, 25), (19, 33), (24, 38), (28, 41)], shore=[(-4, 47.4), (8, 45), (18, 43), (24, 41.6), (28, 41)], x=(0, 28), far=28, near=0,
                    fir=('or_fir', 5.0), leaf=('or_rogue_maple', 5.0), high=2.2, light=2.0, size=(3, 8.5), leafy=0.34, seed=23, fall=-0.22, stone=4.6, glow=2.6,
                    rock=[(25, 2.6, .8, .1), (19, 3.8, 2.2, -.4), (11.5, 3, 1.2, .3), (3.4, 5.6, 3.4, -.7)]),
               dict(side=1, sky=[(38, 41), (45, 36), (51, 27), (55, 18), (59, 10), (68, 4)], shore=[(38, 41), (44, 41.8), (50, 43), (58, 45.2), (68, 48)], x=(38, 63), far=38, near=63,
                    fir=('or_rogue_shade', 3.2), leaf=('or_rogue_shade', 5.6), high=1.4, light=1.4, size=(3, 8.5), leafy=0.30, seed=23, fall=0.22, stone=2.6, glow=0.8,
                    rock=[(41.5, 2.8, .8, 0), (47.5, 3.6, 2.2, .5), (53.5, 2.8, 1.2, -.2), (61, 5.4, 3.6, .7)])],
        water=41, depth=[(41, 6.4), (45, 5.2), (50, 4.2), (63, 2.8)], tongue=[(33, 41), (28, 47), (34, 54), (44, 63)], wide=(2, 12),
        rapid=(52, 58.5, 13, 5.4), crests=[([(47, 54), (52, 53.4), (57, 54.6), (62, 54.4)], 3), ([(42, 56.6), (48, 57.2), (53, 56.4), (57, 57.4)], 9), ([(48, 60), (54, 60.6), (59, 59.8), (64, 61)], 0), ([(41, 61), (45, 62), (49, 62)], 6)],
        boat=(14, 57), bird=(25, 38), climb=0),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        for r in P['ridges']:
            ridge(T, **r)
        wet = YY >= P['water']
        for W in P['walls']:
            wet &= ~((YY <= np.round(curve(W['shore'], XX)) + 0) & (XX >= W['x'][0]) & (XX <= W['x'][1]))
            slope(T, W)
            shore_rock(T, W)
        wet &= T.name != T.index('or_basalt')
        close(T)
        uncross(T, 10)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = im, wet
    return _STILL[art]


# ---- the story

def act(p):
    """The boat at pose p: (pixels right, rows down, pitch, the oars, the rower). It drifts to the riffle, rocks, and one stroke brings it back."""
    at = lambda steps: [v for q, v in steps if q <= p][-1]               # what the last change up to this pose set
    x = at([(0, 0), (7, 1), (9, 2), (10, 3), (11, 4), (25, 3), (26, 2), (27, 1), (29, 0)])
    y = at([(0, 0), (13, 1), (23, 0)])
    pitch = at([(0, 0), (15, 1), (17, 0), (18, -1), (20, 0)])
    oars, rower = at([(0, ('up', 'sit')), (21, ('half', 'reach')), (22, ('catch', 'reach')), (24, ('mid', 'sit')), (26, ('end', 'pull')), (28, ('half', 'pull')),
                      (30, ('up', 'sit'))])
    return x, y, pitch, oars, rower


DROPS = [(30, -4, -9), (31, 27, -12), (0, -2, -9), (1, 25, -13), (3, -4, -9), (4, 27, -12), (6, -3, -9)]   # (pose it lets go, its column, its first row)


def frame_at(p, art):
    P = PLAN[art]
    im = still(art)[0].copy()
    river(im, P, p)
    riffle(im, P, p)
    where = flight(p)
    if where:
        figure(im, OSPREY['up' if p // 2 % 2 == 0 else 'glide'], P['bird'][0] + where[0], P['bird'][1] - where[1] * P['climb'], OSPREY_INK)
    dx, dy, pitch, oars, rower = act(p)
    x0, foot = P['boat'][0] + dx, P['boat'][1] + dy
    a, b, c, d = OARS[oars]
    water_under(im, P, x0, foot, p)
    boat(im, x0, foot, pitch, 'back')
    oar(im, x0, foot, c, (d[0], d[1] + pitch))
    figure(im, ROWER[rower], x0 + 10, foot - 4, ROWER_INK)
    boat(im, x0, foot, pitch, 'side')
    oar(im, x0, foot, a, (b[0], b[1] - pitch))
    for when, x, y in DROPS:
        n = (p - when) % BEATS
        if n < 4:
            q = x0 + x, foot + y + (0, 2, 5, 9)[n]
            if 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb('#E8FAF0')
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
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(OSPREY_INK.values()) | set(ROWER_INK.values()) | {OAR, BLADE}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
