"""pisew-falls: Pisew Falls twisting down between black spruces in northern Manitoba in long evening light, on a 64x64 LED panel.

The picture. A calm river in the sky's blue and lilac lies low behind a dark wooded shore and slips to a wide, uneven ledge, with a little tea-brown where it turns over. It falls in three strong sheets, gold and cream at the brow and lilac-blue below, which swing to the right one over the other, strike the rock
at the right, turn hard and run away to the lower left as broken foam on deep water. Dark wet rock stands between the sheets. Ragged black spruces crowd both banks, their tips in the last sun, and mist leans up the rock
at the turn. On the near bank two visitors stand at the rail of a boardwalk.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The water slides down its own threads 2 px a pose, four crests of 16 px, so it closes exactly; the mist swells and thins; the sun climbs a little
down the spruces and the brow of the fall and goes back; one visitor lifts a camera and lowers it; in the art version an osprey crosses the sky once.

The face. The same fall pressed into the rows below the text, under an evening sky from periwinkle to peach (the series' dark pair). Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pisew-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Pisew Falls", "category": "nature",
        "description": "Pisew Falls twists down between black spruces in northern Manitoba, gold on its brow and mist at its foot, as two visitors watch from a boardwalk in long evening light. "
                       "#manitoba #waterfall #pixelart"}
# the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT_PALE = ('#101E5A', '#5C0E34')

# The series' ramps that this picture uses, as canola_horizon.py sets them, and four of its own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), peach rose (6), gold (7-8), pale yellow (9-10)
    'mb_evening': pk.make_ramp(['#3C66C4', '#7C98DE', '#BCB8E0', '#F6C4B8', '#FFD884', '#FFEE9C']),
    # dark Shield lake: ink (0-2), blue black (3-4), deep teal blue (5-6), blue (7-8), silver (9-10)
    'mb_shield': pk.make_ramp(['#081434', '#0E2850', '#18466E', '#347496', '#78AAC4', '#D8EAEA']),
    # marsh reeds and cattails, dry grass: violet (0-1), plum brown (2-3), russet (4-5), straw gold (6-7), pale (8-10)
    'mb_reed': pk.make_ramp(['#2C2A5C', '#62446A', '#A46A56', '#DCA04C', '#F8D070', '#FFF2B6']),
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # falling water and foam: blue-green shade (0-2), blue (3-4), lilac white (5-6), cream (7-8), pale gold (9-10)
    'mb_pisew_fall': pk.make_ramp(['#1C4474', '#3C78AC', '#84AEDA', '#CCD2EE', '#FFEEDC', '#FFE692']),
    # the river above the lip, dark as tea: ink (0-1), plum brown (2-4), amber (5-6), gold (7-8), pale (9-10)
    'mb_pisew_tea': pk.make_ramp(['#161A40', '#302448', '#683C48', '#B87040', '#F4B85C', '#FFEBA8']),
    # wet rock: ink blue (0-1), slate (2-3), violet (4-5), rose brown (6-7), gold (8-10)
    'mb_pisew_rock': pk.make_ramp(['#10183C', '#262E58', '#4C4A74', '#8A6C80', '#D69C70', '#FFD890']),
})
FINE = ('mb_evening',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- black spruce

# narrow black spruces by hand, from the tip down: columns of bough to the left and to the right of the stem on each row
TREES = {'tall': '00 00 00 01 10 11 01 10 21 11 12 02 21 31 11 12 23 13 21 32 22 13 24 22 31 42 23 12 33 23 31 11',
         'lean': '00 00 10 00 11 10 02 11 21 10 12 22 11 20 31 12 13 22 11 32 21 12 23 11',
         'club': '00 01 11 10 01 00 10 11 01 12 20 11 02 21 12 10 22 12 31 11 22 10',
         'slim': '00 00 01 10 00 11 10 01 12 10 11 21 01 12 21 11 02 11',
         'mid': '00 00 10 01 11 01 20 11 12 21 10 22 12 11',
         'small': '00 00 10 01 11 10 12 21 11',
         'tiny': '00 00 01 10 11 12'}


def spruce(T, x, foot, kind, light=0.0, gold=0.0, lean=0.0, flip=False):
    """One black spruce, its lowest row on row foot. gold: how many rows of its tip stand in the evening sun, which comes from the left; lean: columns the tip leans over its whole height."""
    rows = TREES[kind].split()
    n = len(rows)
    for j, pair in enumerate(rows):
        a, b = (int(c) for c in (pair[::-1] if flip else pair))
        c = int(round(x + lean * (1 - j / n)))
        sun = np.clip((gold - j) / 5.0, 0, 1)
        for q in range(-a, b + 1):
            side = 1.3 if q < 0 or (q == 0 and a == 0) else -0.5 if q > 0 else 0.0
            up = 3.2 + (1.6 if q <= -a and a else 0.0) if q < 0 or a == 0 and q == 0 else 1.2
            T.dot(c + q, foot - n + 1 + j, 'mb_spruce', whole(2.3 + light + side * 0.8 + sun * up, 1))


def rank(T, trees, belt, foot, step, gold=2.0):
    """A far rank of spruces: hand-placed narrow trees (column, row of the foot, kind, flipped) over a closed dark belt from the row `belt` down to `foot`."""
    row = np.round(belt + 1.6 * (vn(XX, 0 * XX, 2.6, 5) - 0.5) * 2)
    T.put((YY >= row) & (YY <= foot), 'mb_spruce', whole(step - 1.0 + 0.9 * (vn(XX, YY * 0.5, 1.8, 3) - 0.5), 1))
    for i, (x, y, kind, flip) in enumerate(trees):
        spruce(T, x, y, kind, step - 2.3 + (0.6 if i % 3 == 0 else 0.0), gold + (i * 7 % 4) - 1.5, flip=flip)


def faces(T, planes, f, ramp='mb_pisew_rock', light=0.0, jog=0.9, seed=4):
    """Rock by hand: planes of (corners, step), one flat tone each, with slightly roughened edges."""
    for k, (pts, step) in enumerate(planes):
        T.put(poly([f(*q) for q in pts], jog * (vn(XX, YY, 2.1, seed + k) - 0.5)), ramp, step + light)


# ---- falling water

def mesh(stations, ds=0.35):
    """The places along and across one sheet of water. stations: hand-laid ((left column, row), (right column, row)) pairs down the flow. Returns for each pixel how far it lies along the flow in pixels
    (-1: not in the sheet) and across it, 0 at the left edge to 1 at the right."""
    st = np.array(stations, float)
    k = np.arange(len(st), dtype=float)
    fine = np.linspace(0, len(st) - 1, 40 * len(st))
    ed = np.stack([[curve(list(zip(k, st[:, e, c])), fine) for c in (0, 1)] for e in (0, 1)])     # edge, coordinate, place
    mid = ed.mean(0)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(mid, axis=1)))])
    t = np.linspace(0, 1, 140)
    X = ed[0, 0][:, None] * (1 - t) + ed[1, 0][:, None] * t
    Y = ed[0, 1][:, None] * (1 - t) + ed[1, 1][:, None] * t
    ix, iy = np.floor(X + 0.5).astype(int), np.floor(Y + 0.5).astype(int)
    ok = (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N)
    S, V, C = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    np.add.at(C, (iy[ok], ix[ok]), 1)
    np.add.at(S, (iy[ok], ix[ok]), np.broadcast_to(s[:, None], X.shape)[ok])
    np.add.at(V, (iy[ok], ix[ok]), np.broadcast_to(t, X.shape)[ok])
    on = C > 0.45 * np.median(C[C > 0])
    return np.where(on, S / np.maximum(C, 1), -1), V / np.maximum(C, 1)


RUN = 16                              # pixels from one crest of brightness to the next along a thread; it moves 2 px a pose, so four pass in a loop


def sheet(T, where, threads, tones, sides, p=0, wave=1.25, rough=2.2, seed=1, light=0.0):
    """One sheet of falling water in threads that run down the flow. tones: (distance along, step) stops; sides: (distance along, steps added at the left edge, at the right edge) stops, which turn one side
    of the sheet into shade where it passes behind the next; each thread has its own fixed tone (rough) and its own phase of the brightness that slides down it (wave)."""
    s, v = where
    on = s >= 0
    i = np.floor(v * threads)
    own = rough * (_hash(i, 0 * i, seed) - 0.5)
    move = wave * np.cos(2 * math.pi * ((s - 2 * p) / RUN + _hash(i, 0 * i + 1, seed)))
    at = [a for a, _, _ in sides]
    left, right = np.interp(s, at, [b for _, b, _ in sides]), np.interp(s, at, [c for _, _, c in sides])
    st = np.interp(s, [a for a, _ in tones], [b for _, b in tones]) + left * np.clip(1 - v / 0.45, 0, 1) + right * np.clip((v - 0.6) / 0.4, 0, 1)
    T.put(on, 'mb_pisew_fall', whole(np.clip(st + own + move * np.clip(s / 4, 0, 1) + light, 0.5, 9.5), 1))


def rapid(T, where, p, seed=2, light=0.0, stops=((0, 6.8), (8, 6.4), (18, 4.8), (36, 3.4), (70, 2.4))):
    """The run below the fall: broken foam on deep water, streaks along the flow that move 2 px a pose and close after 64 px. Its sides are ragged: the foam there breaks up and lets the pool show."""
    s, v = where
    at = s - 2 * p

    def lay(long, wide, k):
        a, b = at / long, v * wide
        a0, b0 = np.floor(a), np.floor(b)
        m = round(64 / long)
        h = lambda x, y: _hash(np.mod(x, m), y, seed + k)                       # noqa: E731
        u, w = a - a0, b - b0
        u, w = u * u * (3 - 2 * u), w * w * (3 - 2 * w)
        return (h(a0, b0) * (1 - u) + h(a0 + 1, b0) * u) * (1 - w) + (h(a0, b0 + 1) * (1 - u) + h(a0 + 1, b0 + 1) * u) * w
    n = 0.55 * lay(16, 7, 0) + 0.45 * lay(8, 13, 1)
    side = np.minimum(v, 1 - v)
    on = (s >= 0) & (side * 4.0 > 1.1 * (n - 0.25) * np.clip((s - 8) / 16, 0, 1))
    base = np.interp(s, *zip(*stops))
    T.put(on, 'mb_pisew_fall', whole(np.clip(base + np.interp(s, [0, 10, 40], [9, 11, 10]) * (n - 0.5) + light, 0.4, 8.6), 1))


def strays(T):
    """Take out single pixels of rock left standing alone in the water: each takes the tone of the water above it."""
    if 'mb_pisew_rock' not in T.names:
        return
    r = np.pad(T.name == T.index('mb_pisew_rock'), 1)
    near = r[:-2, 1:-1].astype(int) + r[2:, 1:-1] + r[1:-1, :-2] + r[1:-1, 2:]
    for y, x in zip(*np.where(r[1:-1, 1:-1] & (near == 0))):
        T.step[y, x], T.name[y, x] = T.step[y - 1, x], T.name[y - 1, x]


# ---- the picture

def P_(art):
    """Where things stand. The fall is laid by hand once for the art version; the face presses it into the rows below the text."""
    if art:
        return dict(x=lambda x, y: (x, y))
    return dict(x=lambda x, y: (x * 0.96 + 0.5, 32 + (y - 23) * 0.79))


# the fall, sheet by sheet, far ones first: pairs of (left edge), (right edge) down the flow
SHEETS = {
    'right': [((30, 24), (47, 26)), ((31.4, 28), (48.6, 29)), ((35, 33), (51, 33)), ((41, 39), (54, 38)), ((45, 45), (55, 43))],
    'middle': [((16, 23), (31, 24)), ((16, 28.6), (32, 28)), ((19, 35), (34, 31)), ((29, 40), (41, 35)), ((41, 45), (49, 39)), ((46, 48), (53, 43))],
    'left': [((3, 24.6), (17, 23)), ((3, 33), (16, 28)), ((6, 38), (18, 33)), ((17, 43), (27, 38)), ((32, 48), (39, 42)), ((45, 51), (47, 43))],
    'run': [((42, 43), (55, 41)), ((41, 48), (56, 48)), ((34, 50), (53, 56)), ((20, 52), (43, 62)), ((4, 53), (32, 67)), ((-10, 54), (20, 71))],
}
# dark wet rock standing between the sheets: (corners, step)
WEDGES = {
    'right': [],
    'lip': [([(36, 25.4), (39, 25.4), (40.4, 27), (40, 28.6), (36.6, 28.4)], 3.4), ([(36, 25.4), (39, 25.4), (39, 26.6), (36, 26.6)], 7.4)],
    'middle': [([(13.4, 25.4), (14.6, 22), (17.4, 21), (19.6, 23), (20, 26), (22.4, 29), (25, 31.4), (30, 34.6), (24, 33.6), (19, 31.6), (16, 28.8)], 1.8),
               ([(13.4, 25.4), (14.6, 22), (17, 22.6), (17.4, 26), (19.4, 30), (16, 28.4)], 4.6), ([(14.4, 22.6), (17.4, 21), (19.4, 23), (17, 24)], 6.6)],
    'left': [([(1, 27), (4.6, 28), (4.4, 31), (6.6, 33.6), (6, 36), (9.6, 39), (8, 40), (2, 37)], 2.0), ([(1, 27), (4, 28), (3.6, 31), (1, 32)], 5.0), ([(16, 43), (19, 41.4), (21, 43), (20, 46)], 2.4), ([(16, 43), (19, 41.4), (19, 43.4)], 5.0)],
}
# the rock at both sides, sunlit toward the left
BANK = [([(-2, 33), (3, 33), (7, 37), (10, 39.4), (14, 42.4), (19, 44.4), (24, 47.4), (34, 50.5), (30, 52), (20, 52.5), (8, 53), (-2, 54)], 1.8),
        ([(-2, 33), (3, 33), (6, 37), (5, 41), (-2, 42)], 5.6), ([(6, 37), (12, 41.4), (12, 46), (6, 44), (5, 41)], 3.8), ([(12, 41.4), (14, 42.4), (19, 44.4), (20, 48), (14, 48.5), (12, 46)], 5.0),
        ([(20, 45), (24, 47.4), (31, 50), (25, 50.6), (20, 48)], 3.2), ([(-2, 42), (5, 41), (6, 44), (5, 49), (-2, 50)], 3.0), ([(6, 45), (12, 46), (13, 50), (7, 50)], 2.4)]
CLIFF = [([(46, 21), (66, 20), (66, 50), (57, 50), (55, 42), (52, 33), (48, 26)], 2.4),
         ([(47, 22), (53, 21.5), (55, 28), (52, 32), (49, 27)], 6.0), ([(46.6, 22), (50, 21.4), (51.4, 26), (50, 28), (48, 25)], 7.4), ([(53, 21.5), (58, 21), (59, 29), (55, 28)], 4.4), ([(52, 32), (55, 28), (59, 29), (60, 36), (56, 41), (54, 38)], 5.2),
         ([(59, 29), (66, 27), (66, 37), (60, 36)], 3.4), ([(56, 41), (60, 36), (62, 44), (59, 49), (57, 48)], 4.2)]


# the river above the fall, seen a little from above: its bank as corners from the far end among the trees, round to the lip, its back edge low and nearly level and lost behind trees at both ends; the lip itself, left to right, dips to the right where the water gathers
RIVER = {True: dict(bank=[(2, 23.2), (9, 22.4), (12, 20.8), (28, 20.6), (36, 21.2), (42, 21.8), (48, 22.2), (48, 24), (48, 29), (2, 29)],
                    lip=[(2, 25.4), (5, 24.8), (9, 24.4), (14, 23.8), (19, 24), (23, 24.8), (27, 24.4), (31, 24.8), (35, 25.4), (40, 26.2), (45, 25.8), (49, 25)],
                    gleams=[(21, 22, 7, 3.5), (37, 24, 5, 3.0), (25, 23, 2, 3.0), (31, 23, 3, 5.0), (11, 23, 2, 3.0)], trees=[(26, 21, 3), (15, 21, 4), (38, 21, 5)]),
         False: dict(bank=[(27, 28.6), (36, 28.6), (34, 29.6), (38, 30.4), (45, 31.6), (47, 33), (47, 37), (6, 37), (5.6, 32.6), (7, 31.8), (14, 30.8), (21, 29.8)],
                     lip=[(2, 35.6), (4, 35), (5.6, 33), (9, 32.8), (14, 32.2), (19, 32.6), (23, 33.6), (27, 33.2), (31, 33.8), (35, 35), (40, 35.6), (45, 35.2), (49, 34)],
                     gleams=[(29, 29, 4, 7), (20, 31, 4, 7.5), (35, 32, 5, 6.5), (34, 33, 3, 8)], trees=[(31, 30, 3), (14, 31, 3), (41, 32, 3)])}
# low dark spruces against the river's back edge, and a small wooded point in front of the water at the left
SHORE = [(23, 21, 'tiny', 0), (34, 21, 'small', 1), (41, 20, 'tiny', 0), (37, 20, 'mid', 0), (46, 20, 'small', 0), (10, 23, 'mid', 0), (7, 24, 'small', 1), (13, 22, 'tiny', 1)]
# where the water bends over the lip brown as tea: (first column, columns, rows, step)
TEA = [(4, 4, 1, 5.4), (9, 4, 2, 5.8), (21, 3, 1, 5.0), (25, 5, 2, 5.6), (34, 4, 1, 5.2), (38, 2, 2, 5.8), (44, 3, 1, 5.0)]


def river(T, art):
    """The calm river coming out of the forest, in the sky's blue and lilac with a few broken gleams, down to an uneven lip with a little clear brown where it bends over."""
    R = RIVER[art]
    low = np.round(curve(R['lip'], XX))
    on = poly(R['bank'], 0.8 * (vn(XX, YY, 2.0, 6) - 0.5)) & (YY <= low)
    T.put((YY < low) & ~on & (T.name == T.index('mb_pisew_fall')), 'mb_spruce', 1.5)                    # no water stands above the lip
    top = min(y for _, y in R['bank'])
    far = np.clip((low - YY) / (9.0 if art else 5.0), 0, 1)
    tone = (0.5 + 0.5 * far + 1.3 * (vn((XX + 2.5 * YY) / 7.0, YY / 1.4, 1.0, 5) - 0.5)) if art else 1.2 + 2.4 * far + 2.4 * (vn((XX + 2.5 * YY) / 5.0, YY / 1.4, 1.0, 5) - 0.5)                  # slanting patches, never a band
    T.put(on, 'mb_evening', whole(np.clip(tone, 0.2, 5.0), 1))
    if art:                                                                                        # the far half a duller blue, under the trees
        T.put(on & (tone > 0.85), 'mb_shield', 6.5)
    shore = on & ~np.roll(on, 1, axis=0)                                                            # the trees' shade under the far bank, in pieces
    T.put(shore & (vn(XX, YY, 2.6, 8) > 0.42) & (YY > top + 1), 'mb_shield', 5.0)
    for x, y, long, step in R['gleams']:
        for q in range(long):
            if on[y, x + q]:
                T.dot(x + q, y, 'mb_evening', step)
    for x, y, long in R['trees']:                                                                    # dark pieces of the trees' mirror
        for q in range(long):
            if on[y, x + q]:
                T.dot(x + q, y, 'mb_shield', 5.5 - q % 2 * 0.5)
    for x, wide, rows, step in TEA:
        for q in range(wide):
            c = int(round(0.96 * (x + q) + 0.5)) if not art else x + q
            for r in range(rows if art else 1):
                if r == 0 or 0 < q < wide - 1:
                    T.dot(c, low[0, c] - r, 'mb_pisew_tea', step + 0.8 - 1.6 * r)


# dry grass on the left bank's crest: (column, lowest row, rows, step)
GRASS = [(0, 34, 3, 6.4), (1, 35, 3, 7.2), (2, 34, 2, 6.2), (3, 35, 3, 7.0), (4, 36, 2, 5.6), (5, 37, 3, 6.6), (6, 38, 2, 5.4), (7, 39, 2, 6.2), (9, 40, 2, 5.2), (0, 37, 2, 5.4), (2, 38, 2, 5.8), (4, 40, 2, 5.0), (12, 43, 2, 5.6), (13, 44, 2, 4.8), (15, 44, 2, 5.4)]
# far spruces by hand: (column, row of the foot, kind, flipped)
RANK = [(9, 19, 'small', 0), (12, 20, 'slim', 0), (15, 19, 'tiny', 0), (18, 20, 'mid', 1), (21, 19, 'small', 0), (24, 20, 'small', 1), (27, 20, 'tiny', 0), (30, 20, 'mid', 0), (33, 19, 'tiny', 1), (36, 20, 'small', 0), (39, 20, 'tiny', 0), (42, 20, 'slim', 1), (45, 20, 'small', 0), (49, 20, 'mid', 1)]
RANK_FACE = [(9, 30, 'small', 0), (13, 30, 'tiny', 0), (16, 31, 'tiny', 1), (20, 31, 'tiny', 0), (24, 30, 'tiny', 1), (28, 31, 'tiny', 0), (33, 30, 'tiny', 1), (37, 31, 'tiny', 0), (41, 30, 'tiny', 0), (45, 31, 'tiny', 1), (49, 30, 'small', 0)]
# near spruces on both banks: (column, row of the foot, kind, flipped, rows of sunlit tip)
NEAR = {True: [(6, 25, 'slim', 0, 5), (2, 29, 'tall', 0, 9), (62, 27, 'club', 0, 4), (54, 22, 'slim', 1, 4), (58, 24, 'lean', 0, 8)],
        False: [(6, 34, 'mid', 0, 4), (2, 37, 'lean', 0, 7), (61, 35, 'tall', 1, 8), (57, 33, 'slim', 1, 4)]}


# two visitors, facing the fall at the left: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg, k camera
VISITORS = {'rest': ['..hh', '.shh', '..cd', '.ccd', '.ccd', '..cd', '..tq', '..tq', '..tq'], 'raise': ['..hh', '.shh', '..cd', '.kcd', '..cd', '..cd', '..tq', '..tq', '..tq'],
            'shoot': ['..hh', 'kshh', '.ccd', '..cd', '..cd', '..cd', '..tq', '..tq', '..tq'],
            'friend': ['.hh', 'shh', '.cd', 'ccd', 'ccd', '.cd', '.tq', '.tq']}
INK = [dict(h=('mb_bison', 0.4), s=('mb_skin', 6.0), c=('mb_warm', 4.8), d=('mb_warm', 3.0), t=('mb_cool', 2.4), q=('mb_cool', 1.4), k=('mb_cool', 0.4)),
       dict(h=('mb_bison', 3.4), s=('mb_skin', 8.0), c=('mb_aspen', 5.0), d=('mb_aspen', 2.8), t=('mb_bison', 2.4), q=('mb_bison', 1.4))]


def lookout(T, art, p):
    """The boardwalk on the near bank at the lower right: planks, a rail on the far side whose posts end at it, and two visitors in front of it."""
    y = 0 if art else 1
    bank = [(38, 66), (41, 62), (45, 60), (52, 59.5), (66, 58), (66, 66)]
    T.put(poly([(a, b + y) for a, b in bank], 1.6 * (vn(XX, YY, 1.7, 3) - 0.5)), 'mb_spruce', whole(2.0 + 2.0 * (vn(XX, YY, 1.8, 6) - 0.5), 1))
    step = lambda x: -int((x - 42) // 9)                                            # noqa: E731  the deck climbs a row every 9 px
    for x in (42, 48, 55, 61):                                                        # posts of the far rail
        for r in range(51, 57):
            T.dot(x, r + step(x) + y, 'mb_wood', 3.4)
    for x in range(42, 64):
        T.dot(x, 51 + step(x) + y, 'mb_wood', 7.4)
        for r, s in ((57, 7.0), (58, 6.0), (59, 2.0), (60, 0.8)):
            T.dot(x, r + step(x) + y, 'mb_wood', s + (0.8 * ((x // 2) % 2) if r < 59 else 0))
    pose = 'shoot' if 11 <= p < 20 else 'raise' if p in (9, 10, 20, 21) else 'rest'
    T.sprite(VISITORS[pose], 43, 57 + y, INK[0])
    T.sprite(VISITORS['friend'], 51, 57 + step(51) + y, INK[1])


def vapour(im, art, p):
    """Mist from the foot of the fall: a few leaning plumes, rose and gold where the light crosses them and lilac below, each mixed over what lies behind in four strengths. They swell and thin once a loop."""
    f = P_(art)['x']
    thick = np.zeros((N, N))
    for x, y, a, b, k, lean, turn in PLUMES:
        (x, y), b = f(x, y), b * (1 if art else 0.8)
        u = (XX - x - lean * (y - YY)) / a
        v = (y - YY) / b
        thick += k * (0.72 + 0.28 * math.cos(2 * math.pi * (p / BEATS - turn))) * np.exp(-1.5 * u ** 2) * np.where(v > 0, np.exp(-1.2 * v ** 2), np.exp(-9 * v ** 2))
    thick *= 0.55 + 0.9 * vn(XX + 0.3 * YY, YY * 0.8, 4.2, 12)
    a = np.select([thick > 0.78, thick > 0.56, thick > 0.36, thick > 0.2], [0.66, 0.5, 0.33, 0.16], 0.0)[..., None]
    if not art:
        a = a * (YY > 28)[..., None]
    line = f(0, 34)[1]
    warm = np.clip((line + 5 - YY) / 10, 0, 1)[..., None]
    tint = np.array(rgb('#BFC4EC')) * (1 - warm) + np.array(rgb('#FFD2B4')) * warm
    return im * (1 - a) + tint * a


# plumes: foot (column, row), half width, height, thickness, lean in columns a row, its turn in the loop
PLUMES = [(52, 47, 4.6, 30, 1.0, 0.16, 0.0), (57, 44, 3.6, 22, 0.8, 0.34, 0.35), (46, 48, 4.0, 10, 0.6, -0.1, 0.6), (33, 50, 5, 12, 0.7, -0.5, 0.8)]


# an osprey soaring to the right, seen from a little below: long wings bent at the wrist. k dark wing tips and bill, s eye stripe, d the wings' dark edge, b tail, w pale underside and head
OSPREY = [['..........ddd..', '...ddd...dwwdk.', '..dwwwd.dww..kk', '.kdw..wwww....k', 'kk....wwwwws...', 'k....bbww.wwk..', '....bb.........'],
          ['...ddd...dddd..', '.ddwwwd.dwwwdkk', 'kk..wwwwww.....', 'k....wwwwws....', '....bbww.wwk...', '...bb..........']]


def osprey(T, p):
    """It comes in at the left, crosses the sky once and leaves at the right."""
    t = p - 12
    if 2 <= t <= 17:                                                        # nothing while only a scrap of it would show
        x, rows = -12 + 4 * t, OSPREY[(t // 2) % 2]
        T.sprite(rows, x, 7, dict(k=('mb_bison', 0.4), s=('mb_bison', 0.4), d=('mb_bison', 2.2), b=('mb_bison', 4.6), w=('mb_pisew_fall', 7.6)))


def lay_sky(T, art):
    stops = [(0, 0.75), (6, 2.0), (11, 4.0), (15, 6.0), (19, 8.0), (22, 9.0)] if art else [(0, 2.0), (8, 2.75), (15, 4.0), (22, 5.5), (26, 7.0), (30, 8.5)]
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, 'mb_evening', whole(np.clip(s, 0, 10), 4))


_MESH = {}


def where(art, name):
    if (art, name) not in _MESH:
        f = P_(art)['x']
        _MESH[art, name] = mesh([(f(*a), f(*b)) for a, b in SHEETS[name]])
    return _MESH[art, name]


def scene(art, p=0):
    T = Tones()
    f = P_(art)['x']
    g = lambda pts: [f(*q) for q in pts]                                         # noqa: E731
    glow = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)                           # the evening light: once up and back
    lay_sky(T, art)
    # far bank and river
    if art:
        rank(T, RANK, 14, 20, 3.8, 2 + 2 * glow)
    else:
        rank(T, RANK_FACE, 28, 30, 3.8, 2)          # still: its tips stand beside the date
    # the dark shore under the trees
    T.put((YY > (19 if art else 30)) & (YY < f(0, 28)[1]), 'mb_spruce', whole(1.4 + 1.6 * (vn(XX, YY, 2.0, 11) - 0.5), 1))
    # rock under and round the fall
    T.put(poly(g([(-2, 26), (4, 25), (17, 24), (46, 22), (66, 21), (66, 66), (-2, 66)]), 0.8 * (vn(XX, YY, 2.5, 4) - 0.5)), 'mb_pisew_rock', 1.6)
    # pool
    T.put(YY > f(0, 50)[1], 'mb_shield', whole(2.8 + 1.4 * (vn(XX / 5.0, YY, 1.0, 9) > 0.62), 1))
    faces(T, CLIFF, f)
    sun = 0.6 * glow
    sheet(T, where(art, 'right'), 8, [(0, 8.6), (4, 7.6), (9, 5.6), (16, 4.4), (24, 6.0)], [(0, 0, 0), (8, -1.6, 0.4), (22, -1.0, 0.6)], p, seed=1, light=sun)
    faces(T, WEDGES['right'], f)
    sheet(T, where(art, 'middle'), 7, [(0, 9.2), (6, 8.4), (11, 6.4), (20, 4.8), (34, 6.4)], [(0, 0, -0.4), (9, -2.8, 1.4), (28, -2.6, 2.6), (36, -0.6, 1)], p, seed=2, light=sun)
    faces(T, WEDGES['middle'], f)
    sheet(T, where(art, 'left'), 7, [(0, 9.4), (7, 8.6), (13, 6.8), (24, 5.4), (44, 6.8)], [(0, 0, -0.4), (12, -1.4, 1.4), (30, -1.6, 2.6), (46, 0, 1)], p, seed=3, light=sun)
    faces(T, WEDGES['left'], f)
    strays(T)
    river(T, art)
    faces(T, WEDGES['lip'], f)
    if art:
        for x, y, kind, flip in SHORE:
            spruce(T, x, y, kind, -0.8, 1 + 2 * glow, flip=flip)
    faces(T, WEDGES['middle'][2:3], f)
    rapid(T, where(art, 'run'), p)
    faces(T, BANK, f)
    for x, y, n, step in GRASS:
        a, b = f(x, y)
        for q in range(n):
            T.dot(a, b - q, 'mb_reed', step - 1.2 * (n - 1 - q) + 0.8 * glow)
    for x, y, kind, flip, gold in NEAR[art]:
        spruce(T, x, y, kind, gold=gold + 3 * glow, flip=flip)
    uncross(T)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    im = vapour(im, art, p)
    T = Tones()
    lookout(T, art, p)
    if art:
        osprey(T, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fall')


if __name__ == '__main__':
    ground = [(y, pk.shade('mb_evening', s)) for y, s in ((0, 2.0), (8, 2.75), (15, 4.0), (22, 5.5))]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_PALE, skies={'evening': ground})
    pk.finish(problems, code)
