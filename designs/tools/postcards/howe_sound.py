"""howe-sound: Howe Sound, in the British Columbia series.

The picture. A clear evening in May, looking north up Howe Sound from high on its shore. Steep mountains drop straight into the
fjord from both sides by turns, seven layers of them, each one flat clear blue a step paler and a little warmer than the one in
front of it: near-black blue-green beside us, lilac and rose at the far end. The water runs back between them like a ribbon.
Behind the last mountain lies a long narrow glow, apricot to lilac, and its light comes down the water in one soft path.
Broken level bands of mist lie at the feet of the middle mountains.

Something alive. One sailboat with cream sails heels a little in the evening wind. The coast road is cut into the slopes on the
right and shows only by the headlights on it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the boat lies beside the path of light,
with cars on the road. The boat glides a short way out, turns gently, comes back and turns into its old place. The cars come
toward us one after another, small and far along the second mountain, then behind the near one, out again, behind a wooded spur
and away at the right. The mist swells once and thins again. The dashes of light on the water slip by whole pixels.

The face. The same fjord drawn lower: the clock and the date sit on plain evening sky, the mountains reach above row 28 only
in the side columns, and nothing at x 10-54 above that row changes.

The ramps bc_sky, bc_lamp and the helpers Tones, light_path, vn, whole, colours and beat are the series' own, from
its opener (stanley_park_seawall.py). bc_howe_blue, bc_howe_mist and bc_howe_sea belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'howe-sound'
FRAMES, SPEED = 48, 200
META = {"title": "Howe Sound", "category": "nature",
        "description": "Mountains drop straight into Howe Sound in layers of blue at evening, as headlights wind along the coast road and "
                       "one sailboat turns below. #fjord #mountains #pixelart"}
# the series' day and sunset pair: a deep spruce clock and an arbutus-red date, dark on pale
TEXT = ('#06332C', '#5E1020')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # evening sky: slate blue (0-1), periwinkle (2-3), lilac (4), pink (5-6), apricot (7-8), pale gold (9-10)
    'bc_sky': pk.make_ramp(['#5878B4', '#8EA4D2', '#C6B2DA', '#F2B6C6', '#FFC8A2', '#FFEABC']),
    # headlights: plum (0-1), rust (2-4), amber (5-6), gold (7-8), cream (9-10)
    'bc_lamp': pk.make_ramp(['#3C1838', '#7C2C3A', '#C45432', '#F4923C', '#FFCA6A', '#FFF2C4']),
    # the mountains, near to far: near-black blue-green (0-1), deep blue (2-3), clear blue (4-6), lilac (7-8), rose (9-10)
    'bc_howe_blue': pk.make_ramp(['#0A2430', '#14486A', '#2E74AC', '#6C9EDA', '#ACAEE2', '#EAB8CC']),
    # evening mist: blue (0-2), periwinkle (3-5), pale lilac (6-8), rose-white (9-10)
    'bc_howe_mist': pk.make_ramp(['#3E76B0', '#6E9CD4', '#9EB6E6', '#C4C6EE', '#E2D2EC', '#F8E2E6']),
    # the fjord: the mountains' blue in it (0-3), open blue (4-5), lilac (6), rose (7-8), apricot and gold light (9-10)
    'bc_howe_sea': pk.make_ramp(['#103A5C', '#26629A', '#5A8ECC', '#A4A6DE', '#F2B4BE', '#FFE0A8']),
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
            im[on] = colours(name, whole(s, 4 if name in ('bc_sky', 'bc_dusk') else 2))[on]


def light_path(P, p):
    """The light's broken dashes on the water at pose p: {(x, row): strength 0..1}. P: the light's column (x), its rows
    (top, foot), its half width at both (half), a seed. Dashes lie on every second row, far ones touching; each slips a whole
    pixel out and back once a loop and brightens once, at a time of its own."""
    out = {}
    top, foot = P['rows']
    for r in range(top, foot + 1):
        t = (r - top) / max(1, foot - top)
        if r > top + 2 and (r - top) % 2:
            continue
        half = P['half'][0] + (P['half'][1] - P['half'][0]) * t
        h = float(_hash(r, 1, P['seed']))
        slip = int(round(1.3 * math.sin(2 * math.pi * (p / BEATS + h))))
        bright = 0.5 + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.37 * r))
        for n in range(3 if t > 0.3 else 1):
            q = (n - 1) * 0.9 * half if t > 0.3 else 0.0
            w = half * (0.95 if t <= 0.3 else 0.30 + 0.34 * float(_hash(r, n, P['seed'] + 1)))
            if t > 0.3 and float(_hash(r, n, P['seed'] + 2)) < 0.24:
                continue
            c = P['x'] + P.get('lean', 0) * t + q + 1.4 * (h - 0.5) + slip
            for x in range(int(round(c - w)), int(round(c + w)) + 1):
                if 0 <= x < N and 0 <= r < N:
                    out[x, r] = (0.72 + 0.28 * round(2 * bright) / 2) * (1 - 0.35 * t)
    return out


# ---- the plan, for the art version and the face, laid by hand

# Each mountain, far to near: side (-1 left, 1 right, 0 both), its tone (step of bc_howe_blue), its skyline from the panel's edge
# to the tip where it meets the water, and its shore from the tip back to the edge. wood: rows of ragged forest on the crest.
PLAN = {
    True: dict(
        hor=27, sky=[(0, 2.2), (6, 3.8), (12, 5.6), (17, 7.2), (22, 8.6), (27, 9.4)], warm=(31, 22, 15, 1.2),
        hills=[
            dict(side=0, step=9.3, line=[(14, 21), (20, 18.4), (25, 16.2), (28, 17.2), (32, 19.6), (36, 19), (40, 21), (46, 23)], shore=[(14, 27), (46, 27)]),
            dict(side=1, step=7.7, line=[(33, 28.4), (36, 25), (39, 20.6), (42, 17), (45, 14.8), (48, 10.6), (52, 6.4), (55, 5), (59, 7), (64, 6)], shore=[(33, 28.4), (64, 29)]),
            dict(side=-1, step=6.2, line=[(0, 5), (4, 3), (8, 2), (11, 4.4), (14, 9), (17, 12), (20, 17.6), (23, 21), (26, 27), (29, 31)], shore=[(0, 32), (29, 31)]),
            dict(side=1, step=4.6, line=[(38, 35.6), (41, 32.6), (44, 27), (47, 24), (50, 18.6), (54, 14.6), (57, 11.6), (60, 12.6), (64, 10)], shore=[(38, 35.6), (64, 38)]),
            dict(side=-1, step=3.2, line=[(0, 13.4), (3, 14.6), (6, 18.8), (9, 21.6), (12, 27.4), (15, 31), (18, 37), (21, 41)], shore=[(0, 43), (21, 41)]),
            dict(side=1, step=1.7, wood=4.6, line=[(38, 55), (41, 51), (44, 45), (48, 40.4), (51, 34), (55, 30), (58, 24.6), (64, 20)], shore=[(38, 55), (46, 58), (56, 64), (64, 70)]),
            dict(side=-1, step=0.5, wood=5.0, line=[(0, 33), (3, 38), (6, 42), (8, 48), (11, 52), (13, 58), (16, 64)], shore=[(0, 70), (16, 64)]),
        ],
        light=dict(x=32.5, rows=(28, 63), half=(1.0, 4.6), lean=-1.0, seed=4), glow=(32.5, 2.0, 7.5),
        mist=[dict(on=(3, 4), strength=0.80, drift=1, seed=3, puffs=[(45, 35.6, 8, 2.0), (55, 34.6, 9, 3.0), (64, 36, 7, 2.2)]),
              dict(on=(2, 3, 4), strength=0.92, drift=-1, seed=8, puffs=[(2, 39.4, 8, 3.0), (11, 40.6, 7, 1.9), (19, 41.2, 5, 1.3)]),
              dict(on=(1, 2), strength=0.7, drift=1, seed=5, puffs=[(12, 30.4, 8, 1.8), (23, 30.6, 6, 1.3)])],
        road=[(3, [(40, 33.6), (46, 32), (52, 33.4), (60, 34)]), (5, [(43, 50), (48, 49), (53, 46.6), (58, 47.4), (66, 45)])],
        spur=[(58.4, 22), (56.6, 33), (54, 41), (52, 46), (50, 51), (46, 59), (60, 67), (58, 58), (57.4, 50), (58.6, 41), (60, 32), (60.4, 22)], boat=(23, 54)),
    False: dict(
        hor=40, sky=[(0, 1.6), (10, 2.3), (20, 3.6), (28, 5.7), (36, 8.5), (40, 9.4)], warm=(32, 36, 14, 1.0),
        hills=[
            dict(side=0, step=9.3, line=[(14, 36), (20, 34), (25, 31.6), (28, 32.4), (32, 34.8), (36, 34), (40, 35.6), (46, 37)], shore=[(14, 40), (46, 40)]),
            dict(side=1, step=7.7, line=[(34, 41), (37, 38.6), (40, 35.4), (43, 33.4), (46, 30.6), (50, 29), (54, 28.6), (56, 23), (58, 18), (61, 14), (64, 13)], shore=[(34, 41), (64, 42)]),
            dict(side=-1, step=6.2, line=[(0, 10), (3, 12), (6, 20), (9, 25), (11, 28.6), (15, 30.4), (18, 33), (22, 35), (25, 39.4), (28, 42.6)], shore=[(0, 44), (28, 42.6)]),
            dict(side=1, step=4.6, line=[(40, 45.6), (43, 43), (46, 38.8), (50, 36.2), (54, 31.6), (57, 27), (60, 22), (64, 20)], shore=[(40, 45.6), (64, 47)]),
            dict(side=-1, step=3.2, line=[(0, 20), (3, 24), (6, 30), (9, 33.6), (12, 38), (15, 41), (18, 45), (20, 48.4)], shore=[(0, 50), (20, 48.4)]),
            dict(side=1, step=1.7, wood=4.2, line=[(40, 58), (43, 54.6), (46, 50), (50, 46.6), (53, 41.6), (57, 37), (60, 31.4), (64, 28)], shore=[(40, 58), (48, 61), (54, 64), (64, 70)]),
            dict(side=-1, step=0.5, wood=4.6, line=[(0, 36), (3, 41), (5, 47), (8, 53), (10, 58), (13, 64)], shore=[(0, 70), (13, 64)]),
        ],
        light=dict(x=33, rows=(41, 63), half=(1.0, 4.2), lean=-1.0, seed=4), glow=(33, 2.0, 6.5),
        mist=[dict(on=(3, 4), strength=0.80, drift=1, seed=3, puffs=[(46, 45.4, 7, 1.6), (55, 44.6, 9, 2.5), (64, 45.6, 7, 1.8)]),
              dict(on=(2, 3, 4), strength=0.92, drift=-1, seed=8, puffs=[(2, 47.4, 8, 2.5), (11, 48, 7, 1.6), (18, 48.4, 4, 1.1)]),
              dict(on=(1, 2), strength=0.7, drift=1, seed=5, puffs=[(13, 42, 8, 1.5), (23, 42.2, 6, 1.1)])],
        road=[(3, [(42, 43.6), (48, 42), (54, 43), (61, 43.6)]), (5, [(44, 55), (49, 54), (54, 52), (59, 52.6), (66, 50.6)])],
        spur=[(60.4, 29), (58.6, 39), (56, 45), (54, 50), (52, 55), (48, 62), (60, 67), (58, 61), (58, 55), (59.4, 46), (61, 38), (62, 29)], boat=(24, 60)),
}
SEA = [(0, 7.2), (3, 6.4), (9, 4.9), (18, 3.7), (36, 2.6)]       # open water: rows below the horizon, step of bc_howe_sea


def inside(pts):
    """The pixels inside a closed shape of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def firs(line, tall, seed):
    """A ragged forest edge on a steep slope: narrow unlike firs standing up from the line, one every three or four columns.
    Returns their pixels."""
    rnd = np.random.RandomState(seed)
    on = np.zeros((N, N), bool)
    x = line[0][0] + 1.0
    while x < line[-1][0]:
        h, c = tall * rnd.uniform(0.65, 1.25), int(round(x))
        foot = np.interp(c, *zip(*line)) + 1.5
        d = YY - np.round(foot - h)
        half = np.where(d < 2, 0, np.where(d < 4, 1, 1 + (d >= 5)))
        side = (d == 3) & (XX == c - half)                               # one short bough, so that no tree is a plain cone
        on |= (d >= 0) & (YY <= foot + 2) & (np.abs(XX - c) <= half) & ~side
        x += rnd.choice((2, 3, 3, 4))
    return on


_STILL = {}


def still(art):
    """The parts that never change, and which mountain owns each pixel (-1 sky, 9 water)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    x, y, r, up = P['warm']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.5 * r)) ** 2)
    T.put(YY < N, 'bc_sky', whole(np.clip(s, 0, 9.8), 4))
    own = np.where(YY > P['hor'], 9, -1)

    s = np.interp(YY - P['hor'], *zip(*SEA))
    foot, tone, deep = np.full(N, float(P['hor'])), np.full(N, 6.5), np.full(N, 3.0)      # what stands over each column of water
    for i, h in enumerate(P['hills']):
        cols = np.arange(N)
        top = np.interp(cols, *zip(*h['line']))
        shore = np.interp(cols, *zip(*h['shore']))
        here = (cols >= h['line'][0][0]) & (cols <= h['line'][-1][0])
        on = here[None] & (YY >= np.round(top)[None]) & (YY <= np.round(shore)[None])
        if h.get('wood'):
            on |= firs(h['line'], h['wood'], 40 + i) & (YY <= np.round(shore)[None])
        own[on] = i
        foot = np.where(here, np.round(shore), foot)
        deep = np.where(here, 2.5 + 0.42 * (shore - top), deep)
        tone = np.where(here, [6.2, 5.4, 4.2, 2.9, 2.0, 0.9, 0.3][i], tone)
    d = YY - foot[None]
    ragged = deep[None] * (0.65 + 0.7 * vn(XX * 0.22, YY, 1.1, 5))
    under = (d > 0) & (d < ragged)
    s = np.where(under, np.minimum(s, tone[None] + (s - tone[None]) * 0.75 * np.clip(d / ragged, 0, 1)), s)
    x, a, b = P['glow']                                                  # the soft light under the dashes
    near = np.clip((YY - P['hor']) / (63 - P['hor']), 0, 1)
    s = s + (2.2 - 1.0 * near) * np.exp(-((XX - x + near) / (a + (b - a) * near)) ** 2)
    s = s + 0.9 * (vn(XX * 0.16, YY, 1.15, 21) - 0.5)
    T.put(own == 9, 'bc_howe_sea', whole(np.clip(s, 0, 9), 2))

    hole = own == 9                                                      # no lone specks of water between the firs
    beside = sum((np.roll(own, q, a) == 6).astype(int) for q, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
    own[hole & (beside >= 3) & (XX < 20)] = 6
    for i, h in enumerate(P['hills']):
        on = own == i
        tone = np.full((N, N), h['step'])
        if h.get('wood'):                                                # a few broad leaning swells of darker and lighter wood
            lean = XX + h['side'] * 0.5 * YY
            tone = tone + 0.9 * np.round(vn(lean, YY * 0.6, 4.2, 60 + i) - 0.5)
        T.put(on, 'bc_howe_blue', whole(tone, 2))
    bent = np.clip(np.round(XX + 1.8 * (vn(0 * XX, YY, 2.1, 31) - 0.5)).astype(int), 0, N - 1)                  # ragged on its far side too
    ridge = (np.take_along_axis(inside(P['spur']), bent, axis=1) | firs(P['spur'][5:0:-1], 3.4, 77)) & (own == 5)     # a wooded rib that hides the road for a moment
    beside = sum(np.roll(ridge, q, a).astype(int) for q, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
    ridge |= (own == 5) & (beside >= 3)
    T.put(ridge, 'bc_howe_blue', 0.5)
    own[ridge] = 7
    _STILL[art] = T, own
    return _STILL[art]


# ---- what moves

def mist(M, p):
    """A level, uneven bank at pose p: how thick it is in fifths and its tone as a step of bc_howe_mist. One slow swell a loop."""
    u, x = 2 * math.pi * p / BEATS, XX // 2 * 2 + 0.5                     # in level pairs of pixels, so that no small plus shapes form
    amount = np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(M['puffs']):
        wob = 0.7 + 0.7 * vn(x, 0 * XX, 3.4, M['seed'] + i)
        a = np.clip(1.8 * (1 - np.hypot((x - cx) / rx, (YY - cy) / (ry * wob))), 0, 1)
        amount = np.maximum(amount, a)
    thick = M['strength'] * (0.86 + 0.14 * np.cos(2 * math.pi * x / 64 - M['drift'] * u + M['seed']))
    return whole(np.clip(amount * thick, 0, 0.9), 5), np.full((N, N), 6.5)


def lane(pts):
    """Places a quarter of a pixel apart along a stretch of road."""
    p = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    s = np.arange(0, at[-1], 0.25)
    return np.stack([np.interp(s, at, p[:, 0]), np.interp(s, at, p[:, 1])], axis=1)


CARS = (0, 9, 20)                     # the pose at which each car sets out at the road's far end
SET_OUT = 34                          # shifts all of them, so that three are in sight at frame 0
HIDDEN = 23                           # poses from there until it can come out on the near mountain


def cars(P, own, p):
    """The headlights on the road at pose p: (which mountain they are on, their columns, row). Far off a car is one light. Near us it
    is two with their glow between, moving three columns every second pose, so that no pixel is ever lit twice by one car."""
    out = []
    (hill, pts), (near, close) = P['road']
    way, start = lane(pts), close[0][0]
    for begin in CARS:
        t = (p + SET_OUT - begin) % BEATS
        for t in (t, t + BEATS):
            if 4 * t < len(way):
                x, y = way[4 * t]
                out.append((hill, [int(round(x))], int(round(y))))
            x = start + 3 * ((t - HIDDEN) // 2)
            if t >= HIDDEN and x + 2 < N:
                out.append((near, [x, x + 2], int(round(np.interp(x + 1, *zip(*close))))))
    return [c for c in out if all(own[c[2], x] == c[0] for x in c[1])]


# The sailboat. W sail in the last light, L its warmest edge, S the foresail in shade, h the hull, k the dark waterline
BOAT = {
    'out': ['......L..',
            '.....SW..',
            '.....SWL.',
            '....SSWL.',
            '....SWWL.',
            '...SSWWL.',
            '..SSSWWWL',
            '..SSSWWWL',
            '.hhhhhhh.',
            '..kkkkk..'],
    'turn': ['....L....',
             '....WL...',
             '...SWL...',
             '...SWWL..',
             '...SWWL..',
             '..SSWWL..',
             '..SSWWWL.',
             '..SSWWWL.',
             '..hhhhhh.',
             '...kkkk..'],
}
BOAT['back'] = [r[::-1] for r in BOAT['out']]
BOAT_INK = dict(W='#FFF2DC', L='#FFD8A0', S='#E6BCC4', h='#F4DCD0', k='#12304C')
# (from this pose on, its sails, pixels from its place, rows)
SAILING = [(0, 'out', 0, 0), (3, 'out', -1, 0), (5, 'out', -2, 0), (8, 'out', -3, -1), (10, 'out', -4, -1), (12, 'out', -5, -1),
           (14, 'turn', -5, -1), (16, 'back', -5, -1), (18, 'back', -4, -1), (20, 'back', -3, -1), (22, 'back', -2, 0), (24, 'back', -1, 0),
           (26, 'back', 0, 0), (28, 'turn', 0, 0), (30, 'out', 0, 0)]


def frame_at(p, art):
    P = PLAN[art]
    T, own = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    water = own == 9
    for (x, y), a in light_path(P['light'], p).items():
        if water[y, x]:
            im[y, x] = colours('bc_howe_sea', np.array(min(9.6, 10.6 * a + 0.4 - 0.5 * abs(x - P['light']['x']))))
    for M in P['mist']:
        amount, tone = mist(M, p)
        amount = amount * (np.isin(own, M['on']) | water)
        im[:] = im * (1 - amount[..., None]) + colours('bc_howe_mist', tone) * amount[..., None]
    for hill, xs, y in cars(P, own, p):                                  # each car, with a faint glow on the rock in front of it
        wide = len(xs)
        r = np.hypot((XX - xs[-1] - 0.9 * wide) / (0.9 + 1.3 * wide), (YY - y - 0.5) / (0.6 + 0.5 * wide))
        a = np.round(6 * 0.5 * np.clip(1.6 - r, 0, 1)) / 6 * (own == hill)
        im[:] = im * (1 - a[..., None]) + np.array(rgb('#A8504A')) * a[..., None]
        for x in xs:
            im[y, x] = colours('bc_lamp', np.array(7.6 + wide))
        if wide > 1:
            im[y, xs[0] + 1] = colours('bc_lamp', np.array(4.6))
    _, pose, dx, dy = [q for q in SAILING if q[0] <= p][-1]
    bx, by = P['boat'][0] + dx - 4, P['boat'][1] + dy
    rows = BOAT[pose]
    for j in range(5):                                                   # its broken reflection, squeezed to half
        for i in range(9):
            ch = rows[7 - min(7, 2 * j)][i]
            y, x = by + 1 + j, bx + i + (j % 2)
            if ch != '.' and y < N and water[y, x] and j != 1:
                a = (0.62, 0, 0.5, 0.4, 0.3)[j]
                im[y, x] += (np.array(rgb('#E8D4E4'), float) - im[y, x]) * a
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                im[by - len(rows) + 1 + j, bx + i] = rgb(BOAT_INK[ch])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'fjord')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('bc_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep=set(BOAT_INK.values()))
    pk.finish(problems, code)
