"""tidal-cove-kayaks: sea kayaks in a narrow granite cove at low tide, for the Maine series on a 64x64 LED panel.

The picture. A July morning at low water, our eye level with the high-tide line. An orange sea kayak glides toward the near left corner, her paddler in a yellow life jacket and a white cap; a smaller yellow one follows
from the mouth of the cove. Two unlike walls of pink granite stand either side, the left one near, tall and in the sun, the right one low, set back and in violet shade. The tide is out: on both walls a white band of
barnacles lies on one level row, and under it gold rockweed hangs down to the water. The water goes from deep teal to clear jade over pale stones, where three starfish and some urchins lie under a net of light. A harbour
seal is hauled out on a ledge. Beyond the mouth: a strip of bright sea, a wooded point and open sky.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The first kayak comes in with three easy strokes; her paddler lays the paddle across the deck and looks down at the starfish, and the swell
carries her back to where she began. The second does the same more slowly. The weed at the waterline lifts and falls twice, and the seal turns its head to us, then rests it.

The face. The horizon lies nine rows lower, the walls are narrower and the water shallower, so only plain sky lies behind the clock. Nothing at x 10-54 above row 28 changes.

Colours. The series' ramps, and me_cove_* for what lies under water (bluer and softer than its like above) and for the seal. Pieces to copy: `row`, `tide_band` with `MOPS` (rockweed), `net` (light on the bottom), `bottom`
(starfish and urchins), `kayak` with `PADDLE` (four stroke poses and the rest), `seal`."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tidal-cove-kayaks'
FRAMES, SPEED = 48, 200
META = {"title": "Tidal Cove", "category": "nature",
        "description": "Low tide in Maine: two sea kayaks nose into a narrow granite cove hung with gold rockweed, over starfish and urchins in the clear water, while a seal looks on. "
                       "#maine #kayak #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')         # the series' dark pair: a clock in deep sea blue and a date in lobster red

# The series' ramps, as its opener sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # deep Atlantic water and the sun's path on it: deep blue-green (0-2), blue-green (3-5), pale aqua (6-7), rose (8), butter gold (9-10)
    'me_sea': pk.make_ramp(['#07283F', '#0D4A68', '#20748C', '#62AABA', '#F2C8B2', '#FFE492']),
    # clear tidal water over stone: deep (0-1), teal (2-3), jade (4-5), pale jade (6), stone seen through it (7-8), shine (9-10)
    'me_tidal': pk.make_ramp(['#1C4862', '#2F7C84', '#5CB2A4', '#A2D4B8', '#E4DABA', '#FFF2D6']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # dark wet ledge rock: ink (0-1), slate blue (2-4), blue grey (5-6), wet shine (7-10)
    'me_ledge': pk.make_ramp(['#101A38', '#232F54', '#3E4A74', '#6670A0', '#9CA2C8', '#E4DCE6']),
    # rockweed gold: plum (0-1), russet (2-3), amber brown (4-5), gold (6-7), pale gold (8-10)
    'me_weed': pk.make_ramp(['#2E2046', '#6A3A38', '#AC6424', '#DC9A22', '#F6CA4C', '#FFF2A4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # this cove's own: things seen through the water, each bluer and softer than its like above it
    'me_cove_plum': pk.make_ramp(['#23506E', '#51508C', '#83589C', '#B377AE', '#D3A6C4']),
    'me_cove_orange': pk.make_ramp(['#2A5A68', '#94624E', '#D07C48', '#EDA468', '#F6CE9C']),
    'me_cove_brick': pk.make_ramp(['#24506A', '#744C64', '#AE5660', '#CF7E76', '#E6B09C']),
    'me_cove_urchin': pk.make_ramp(['#12324E', '#17475A', '#1F5F62', '#35807A', '#68AC9C']),
    'me_cove_seal': pk.make_ramp(['#1E2038', '#524C62', '#8A808C', '#C4B6B0', '#F2E8DA']),
    'me_cove_stone': pk.make_ramp(['#2F7C84', '#4E9C98', '#78B8A8', '#A2CDB8', '#C8DEC4']),
})
FINE = ('me_morning',)                # the ramp laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sky(T, stops, glow=None, ramp='me_morning'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the cove

def row(P, y):
    """The panel's row for a row of the art version's water."""
    return int(math.floor(P['H'] + (y - 23) * P['deep'] + 0.5))


# H: the horizon, level with our eye and so with the high-tide line on both walls; deep: how much the rows of water below it are pressed together; squeeze: how much narrower the walls are beside the clock
PLAN = {True: dict(sky=[(0, 1.5), (9, 3.5), (17, 5.5), (23, 7.5)], H=23, deep=1.0, squeeze=1.0),
        False: dict(sky=[(0, 2.5), (23, 3.25), (27, 5.0), (32, 7.5)], H=32, deep=0.80, squeeze=0.86)}

# the left wall, near and tall, facing the morning sun on its right side: (corners as column, rows above the tide line), step; painted in this order
LEFT = [
    ([(13, -1), (13, 9), (15, 10), (18, 9.4), (19, 6), (21, 5), (22, 2), (23, -1)], 6.6),
    ([(13, -1), (13, 9), (15, 10), (16, 4), (17, -1)], 4.0),
    ([(19, 6), (21, 5), (22, 2), (20, 2.6)], 7.8),
    ([(7, -1), (7, 16), (9, 17), (13, 16), (14, 11), (16, 9), (15, 3), (16, -1)], 6.2),
    ([(7, -1), (7, 16), (9, 17), (10, 10), (11, 6), (11, -1)], 3.4),
    ([(11, 6), (10, 10), (14, 11), (16, 9), (15, 5)], 7.4),
    ([(-1, -1), (-1, 22), (3, 22.4), (7, 21), (8, 16), (10, 14), (9, 7), (10, -1)], 6.0),
    ([(-1, -1), (-1, 22), (3, 22.4), (4, 14), (5, 8), (4, -1)], 2.6),
    ([(4, 14), (8, 16), (10, 14), (9, 9), (5, 8)], 7.0),
    ([(-1, 12), (4, 13), (5, 8), (-1, 6)], 3.6),
]
LEFT_CRACKS = [((3, 22), (4, 14), (5, 8), (4, 0)), ((9, 16), (10, 10), (11, 5), (11, 0)), ((15, 9), (16, 4), (17, 0)), ((6, 8), (8, 9)), ((12, 4), (14, 3)), ((0, 6), (2, 7)), ((7, 4), (8, 0)), ((19, 4), (20, 1))]
# the right wall, lower and set back, its near face in violet shade and only its tops and ends in the sun
RIGHT = [
    ([(44, -1), (44, 3), (45, 5), (48, 6), (50, -1)], 5.6),
    ([(44, 3), (45, 5), (48, 6), (48, 4), (45, 3)], 8.0),
    ([(47, -1), (47, 6), (49, 9), (54, 10), (56, -1)], 4.6),
    ([(47, 6), (49, 9), (54, 10), (54, 8), (50, 7)], 7.6),
    ([(53, -1), (53, 8), (55, 12), (60, 13), (65, 13), (65, -1)], 3.6),
    ([(53, 8), (55, 12), (60, 13), (65, 13), (65, 11), (57, 10)], 7.2),
    ([(58, 10), (65, 11), (65, 4), (60, 3)], 4.6),
]
RIGHT_CRACKS = [((48, 5), (48, 0)), ((54, 8), (55, 3), (54, 0)), ((60, 8), (61, 3)), ((50, 4), (52, 3)), ((57, 5), (58, 6))]
# where each wall meets the water: (column, rows below the tide line)
LEFT_FOOT = [(-1, 23), (6, 21.5), (13, 19), (19, 16), (23, 12), (24, 9)]
RIGHT_FOOT = [(43, 5), (45, 8), (48, 9.5), (55, 11), (65, 13)]
# the wooded point beyond the mouth: rows above the sea at each column from its first, the tips far apart at unlike heights over one joined mass
POINT, POINT_AT = [int(c) for c in '3455654' '4566544' '34333221'], 21
# the rockweed, clump by clump, the lowest first: (column of its middle, rows its root lies below the tide line, half width, length)
MOPS = {-1: [(2, 14, 4.2, 10), (9, 13, 4.4, 9), (15, 10, 3.6, 10), (20, 8, 3.0, 8), (5, 8, 4.4, 9), (12, 7, 3.8, 8), (18, 4, 3.4, 8), (0, 3, 3.4, 9), (22, 2, 2.6, 8), (8, 2, 4.4, 8), (14, 1.5, 3.2, 6), (3.5, 1.5, 2.4, 5)],
        1: [(62, 7, 3.6, 7), (56, 6, 3.4, 6), (50, 5, 3.0, 6), (45, 3.5, 2.6, 6), (59, 2, 3.4, 6), (53, 1.5, 3.2, 5), (47, 1.5, 2.8, 5), (45, 1, 2.0, 5), (64, 1.5, 2.6, 6)]}
# two spruces on the right wall, boughs drooping out of step on their two sides, lit on the right: a sprite, its left column and its foot's rows above the tide line
SPRUCE = ['....b....', '....c....', '...bcc...', '..abbcd..', '...abc...', '..aabccd.', '.aabbbcc.', '...abbccd', '.aaabbcc.', 'aaabbbccd', '..aabbcc.', '....t....']
SPRUCE_2 = ['..b..', '..c..', '.bcd.', 'abbc.', '.abcd', 'aabcc', '..t..']
TREES = [(SPRUCE, 56, 12), (SPRUCE_2, 51, 9)]


def shape(P, pts, side):
    """A wall's corners on the panel."""
    k = P['squeeze']
    return [((x * k if side < 0 else 63 - (63 - x) * k), P['H'] - h + 0.01) for x, h in pts]


def stroke(T, pts, name, step, only=None):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x, y in pk.line(int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))):
            if 0 <= x < N and 0 <= y < N and (only is None or T.names[T.name[y, x]] == only):
                T.dot(x, y, name, step)


def wall(T, P, planes, cracks, side):
    """A granite wall of flat leaning planes laid by hand, one tone each, a few slabs a tone off, and cracks in violet."""
    H = P['H']
    jog = 0.9 * (_hash(0 * XX, np.floor((YY - H) / 3.0), 5 + side) - 0.5)
    for i, (pts, step) in enumerate(planes):
        on = poly(shape(P, pts, side), jog) & (YY <= H)
        slab = _hash(np.floor((XX + 0.3 * YY) / 4.0), np.floor((YY - H - 0.35 * XX) / 5.0), 20 + i)
        T.put(on, 'me_granite', whole(step + np.where(slab > 0.8, 0.7, np.where(slab < 0.22, -0.8, 0)), 2))
    for c in cracks:
        stroke(T, shape(P, c, side), 'me_granite', 1.6, 'me_granite')


def tide_band(T, P, foot, x0, x1, side, p):
    """Everything the high tide covers: a dark line, a band of barnacles, then rockweed hanging in overlapping clumps to the water. Its top is one level row on both walls; its foot lifts and falls with the swell."""
    H, k = P['H'], P['squeeze']
    at = (lambda x: x * k) if side < 0 else (lambda x: 63 - (63 - x) * k)
    fx, fy = [at(x) for x, _ in foot], [H + d * P['deep'] for _, d in foot]
    low = np.interp(np.arange(N), fx, fy)
    a, b = at(x0), at(x1)
    cols = [x for x in range(N) if a <= x <= b]
    for x in cols:                                                   # wet rock behind everything
        for y in range(H, int(low[x]) + 1):
            T.dot(x, y, 'me_ledge', 1.6 if (x + y // 3) % 4 else 2.4)
    heave = math.sin(2 * math.pi * 2 * p / BEATS)
    for i, (cx, top, half, long) in enumerate(MOPS[side]):           # the lowest first: each clump hangs over the one below
        cx, half, top, long = at(cx), half * k, H + top * P['deep'], long
        sway = 0.5 * math.sin(2 * math.pi * 2 * p / BEATS + i)
        for x in range(int(math.floor(cx - half)), int(math.ceil(cx + half)) + 1):
            u = (x - cx) / half
            if abs(u) > 1.02 or x not in cols:
                continue
            start = top + 1.5 * u * u
            end = top + long * (1 - 0.30 * abs(u) ** 1.5) + 2.4 * (float(_hash(float(x), float(i), 41 if P['deep'] == 1 else 48)) - 0.5)
            wet_ = low[x] + 1.5 * float(_hash(float(x), 3.0, 43)) + 0.9 * heave
            floats = end > wet_ - 1
            end = min(end, wet_)
            strand = (-0.9, 0.5, 0.0, 1.0, -0.5)[int(5 * _hash(float(x), float(i), 44 if P['deep'] == 1 else 49)) % 5]
            for r in range(int(round(start)), int(round(end)) + 1):
                t = (r - start) / max(1.0, long)
                tip = r >= int(round(end)) - 1
                s = 3.0 + 2.2 * t + 0.75 * strand + 1.0 * u * (-side) + (1.0 if tip else 0) - 0.8 * (side > 0)
                c = x + (int(round(sway)) if t > 0.7 and not floats else 0)
                if a <= c <= b:
                    T.dot(c, r, 'me_weed', whole(min(7.6, max(1.6, s)), 1))
            for r in (1, 2):                                         # its shade on what hangs below it
                y = int(round(end)) + r
                if a <= x <= b and y < wet_ - 1 and r < 3 - (abs(u) > 0.6):
                    T.dot(x, y, 'me_weed', 2.0)
    for x in cols:
        deep = 2 + (float(_hash(float(x // 2), 7.0, 45)) > 0.55)
        for r in range(deep):
            if r < 2 or side < 0:
                T.dot(x, H + r, 'me_white', (6.6, 7.2, 5.2, 3.6)[int(4 * _hash(float(x), float(r), 47))] - 0.8 * (side > 0))


def point(T, P):
    """The sea beyond the mouth and the wooded point in it."""
    H = P['H']
    for i, tall in enumerate(POINT):
        x = POINT_AT + i
        for j in range(tall + 1):
            T.dot(x, H - 1 - j, 'me_spruce' if j else 'me_granite', (4.6 if j == tall else 3.4 if j > tall - 3 and i % 2 else 2.2) if j else 5.6)


def tree(T, rows, x, foot):
    T.sprite(rows, x, foot, dict(a=('me_spruce', 1.2), b=('me_spruce', 2.6), c=('me_spruce', 4.0), d=('me_spruce', 6.2), t=('me_moose', 2.6)))


# pale stones on the bottom: (column, row, half width, half depth, step of me_cove_stone)
STONES = [(3, 50, 3.6, 1.5, 6.0), (20, 53, 3.6, 1.5, 6.5), (27, 56, 3.0, 1.4, 6.5), (43, 51, 3.8, 1.5, 6.0), (45, 57, 3.6, 1.6, 7.0), (59, 54.5, 4.2, 1.8, 7.0), (2, 62, 4, 2.0, 7.5), (17, 62, 3.6, 1.7, 7.0), (41, 62, 4.0, 1.8, 7.5), (34, 51, 2.6, 1.1, 5.5), (62, 61, 3.4, 1.8, 7.0), (28, 63, 3.0, 1.2, 6.5)]


_NET = {}


def net(P, p):
    """The net of light on the bottom, 0 to 1: the bright borders between cells whose middles each go once round a small ring in a loop, as 16 samples of each pixel see them."""
    if (P['H'], p) not in _NET:
        o = (np.arange(N * 4) + 0.5) / 4 - 0.5
        yy, xx = np.meshgrid(o, o, indexing='ij')
        q = np.clip((yy - P['H']) / P['deep'], 1, None)
        v, u = -560.0 / (q + 14.0), (xx - 31.5) * 4.4 / (q + 12.0)
        iu, iv = np.floor(u), np.floor(v)
        one, two = np.full(u.shape, 9.0), np.full(u.shape, 9.0)
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                t = 2 * math.pi * (p / BEATS + _hash(iu + a, iv + b, 51))
                d = np.hypot(iu + a + 0.5 + 0.3 * np.cos(t) - u, iv + b + 0.5 + 0.3 * np.sin(t) - v)
                two = np.where(d < one, one, np.minimum(two, d))
                one = np.minimum(one, d)
        _NET[P['H'], p] = ((two - one) < 0.13).reshape(N, 4, N, 4).mean((1, 3))
    return _NET[P['H'], p]


def water(T, P, p):
    """Clear water over a shelving bottom: bright sea beyond the mouth, deep teal inside it, jade over pale stones near us, and the light on the bottom."""
    H = P['H']
    q = (YY - H) / P['deep']
    T.put(q >= 0, 'me_sea', np.where(YY - H < 1, 6.5, 5.5))
    s = np.interp(q, [3, 9, 16, 21, 27, 41], [2.0, 2.4, 2.9, 3.4, 4.2, 4.8])
    s = s + 1.1 * (vn(XX / 11.0, YY / 1.6, 1.0, 61) - 0.5) * (q < 22) + 0.6 * (vn(XX / 13.0, YY / 4.0, 1.0, 62) - 0.5) * (q >= 22)
    T.put(q >= 3, 'me_tidal', whole(s, 2))
    for x, y, a, b, step in STONES:
        y, b = row(P, y), b * P['deep']
        d = np.hypot((XX - x) / a, (YY - y) / b) + 0.3 * (vn(XX, YY, 2.0, 63) - 0.5)
        T.put((np.hypot((XX - x + 1) / a, (YY - y - 1) / b) < 1) & (q > 15), 'me_tidal', 3.0)
        T.put((d < 1) & (q > 15), 'me_cove_stone', whole(step - 1.6 * (YY > y + 0.2), 2))
    for x in range(N):                                               # the walls in the water: deep broken rows at their feet
        for foot, side in ((LEFT_FOOT, -1), (RIGHT_FOOT, 1)):
            at = x / P['squeeze'] if side < 0 else 63 - (63 - x) / P['squeeze']
            if (at < 24) if side < 0 else (at > 43):
                low = H + np.interp(at, *zip(*foot)) * P['deep']
                for r in range(0, 5):
                    y = int(low) + r
                    if y < N and float(vn(x / 3.4, y * 1.9, 1.0, 64)) > 0.16 * r:
                        T.dot(x, y, 'me_tidal', 1.2 + 0.4 * r)
    T.step = np.where(q >= 18, np.minimum(T.step + whole(1.6 * net(P, p) * np.clip((q - 17) / 5, 0, 1), 2), 7.8), T.step)


# under the water: starfish with five blunt unlike arms, each turned its own way, and round urchins
STARS = {
    'plum': ['....lm....', '....lmm...', 'kl..lmm...', 'klmmmnm.ll', '.klmonmmmm', '...lmnnml.', '..lmmkmm..', '.lmm..kmm.', '.kl....lm.'],
    'orange': ['......l.', '.l...lm.', 'kmm.lmm.', '.kmmnml.', '..kmonmm', '.lmmkmml', '.lm..k..', '.ll.....'],
    'brick': ['..l...', '..mm.l', 'lmmnm.', '.kmnm.', '.lm.mm', '.l...l']}
STARS_AT = [('plum', 'me_cove_plum', 6, 61), ('orange', 'me_cove_orange', 32, 60), ('brick', 'me_cove_brick', 50, 57)]
URCHIN = {5: ['..i.i..', '.ikkji.', 'iklmkji', '.kmlkj.', 'ikkkjji', '.i.j.i.'], 4: ['.i.i.', 'ikkji', '.kmkj', 'ikjji', '..i..']}
URCHINS_AT = [(18, 60, 5), (27, 63, 4), (43, 63, 5), (58, 61, 4)]
# on the face, where the water is shallower: the same, at the panel's own rows
STARS_FACE = [('plum', 'me_cove_plum', 2, 63), ('orange', 'me_cove_orange', 32, 63), ('brick', 'me_cove_brick', 50, 60)]
URCHINS_FACE = [(19, 62, 5), (43, 63, 4), (57, 63, 5)]


def bottom(T, P):
    """The starfish and urchins, each with a soft shadow on the bottom at its lower left."""
    ink = {ch: i for i, ch in enumerate('jklmno')}
    stars, urchins = (STARS_AT, URCHINS_AT) if P['deep'] == 1 else (STARS_FACE, URCHINS_FACE)
    for rows, ramp, x, y, gain in [(STARS[k], r, x, y, 1.9) for k, r, x, y in stars] + [(URCHIN[n], 'me_cove_urchin', x, y, 1.7) for x, y, n in urchins]:
        shade = [(x + i - 1, y - len(rows) + 2 + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch not in '.i']
        for a, b in shade:
            if 0 <= a < N and 0 <= b < N:
                T.dot(a, b, 'me_tidal', 2.6)
        T.sprite(rows, x, y, dict({ch: (ramp, i * gain + 0.6) for ch, i in ink.items()}, i=('me_cove_urchin', 4.6)))


# ---- the seal

# a harbour seal hauled out, 12 px: S lit, s coat, d spots and shade, f flipper, e eye, n nose, m muzzle
SEAL = {
    'watch': ['..sSSS......', '.sesSSS.....', 'nmsssSS....f', '.mssdSSSS.ff', '..sssssdSSf.', '.ffsdssssdd.'],
    'turn': ['..sSSSs.....', '..esSeS.....', '..smnmS....f', '..ssmsSSS.ff', '..sssssdSSf.', '.ffsdssssdd.'],
    'down': ['............', '..sSSS......', '.sesSSS....f', 'nmssdSSSS.ff', '.msssssdSSf.', '.ffsdssssdd.'],
}
SEAL_INK = dict(S=('me_cove_seal', 8.2), s=('me_cove_seal', 6.2), d=('me_cove_seal', 4.0), f=('me_cove_seal', 3.0), e=('me_cove_seal', 0.0), n=('me_cove_seal', 0.4), m=('me_cove_seal', 8.8))
SEAL_AT = (48, 40)
# its ledge, off the foot of the right wall: rows of rock above and below the seal's own level, from column 47
LEDGE = [(-1, 1), (0, 2), (0, 3), (0, 3), (0, 4), (0, 4), (0, 4), (0, 5), (0, 5), (0, 5), (0, 5), (0, 6), (0, 6), (1, 6), (3, 6), (3, 7), (4, 7)]


def seal(T, P, pose='watch'):
    """The wet ledge at the foot of the right wall, weed hanging from its edge, and the seal at ease on it."""
    x, y = SEAL_AT[0], row(P, SEAL_AT[1])
    for i, (up, down) in enumerate(LEDGE):
        for r in range(-up, down + 1):
            q = 47 + i
            if r <= -up + 0:
                T.dot(q, y + 1 + r, 'me_ledge', 7.0 if i % 4 else 5.5)
            elif r < down - 2 + (i % 3 == 0):
                T.dot(q, y + 1 + r, 'me_ledge', 3.6 if (i + r) // 3 % 2 else 2.4)
            else:
                T.dot(q, y + 1 + r, 'me_weed', (3.0, 5.0, 4.0, 6.0, 2.6)[i % 5] + (r == down))
    T.sprite(SEAL[pose], x, y, SEAL_INK)


# ---- the kayaks

# the first kayak, 25 px, its bow to the left and a little toward us: y deck, o side, O side in shade, Y the raised ends, K the cockpit, k the dark line of water under it
HULL = ['......................yY.',
        '................yyyyyyo..',
        '..........yyyyyyyyyyoO...',
        '.....yyyyyyyKKKKyyoOO....',
        '..yyyyyyyyyyKKKooooO.....',
        '.Yyyyyyyyoooooooookk.....',
        'Yooooooooookkkkk.........',
        '.kkkkkkk.................']
HULL_INK = dict(y=('me_oilskin', 5.2), Y=('me_oilskin', 7.6), o=('me_oilskin', 3.8), O=('me_oilskin', 2.8), k=('me_tidal', 0.4), K=('me_berry', 0.4))
# its paddler, the last row in the cockpit: c cap, s skin, h hair, v life jacket, a sleeve
PADDLER = {
    'up': ['.ccC..', 'cccC..', '.sSh..', '.sSh..', '.vvvV.', 'avvvVa', 'avvvVa', '.vvVV.'],
    'down': ['......', '.ccC..', 'cccCh.', '.sSh..', 'SSvvV.', 'avvvVa', 'avvvVa', '.vvVV.'],
}
PADDLER_INK = dict(c=('me_white', 8.8), C=('me_white', 5.0), s=('me_skin', 8.0), S=('me_skin', 6.4), h=('me_moose', 2.0), v=('me_oilskin', 8.0), V=('me_oilskin', 6.6), a=('me_berry', 4.4))
# the paddle, always at a slant: the ends of its shaft from the hull's upper left corner, the left one first; which end is behind the body; which blade is in the water
PADDLE = {
    'catch': ((5, 7), (23, -5), 1, 0),       # the near blade goes in by the bow
    'pull': ((4, -6), (21, 6), 0, 1),        # and comes back past the hip
    'far': ((4, 2), (23, -4), None, 0),      # the far blade goes in beyond the deck
    'back': ((5, -5), (23, 1), None, 1),     # and comes back
    'rest': ((6, 6), (22, -3), 1, None),     # laid across the cockpit
}
PADDLE['look'] = PADDLE['rest']
BLADE = [(0, 0), (1, 0), (0, 1), (1, 1), (0, -1), (1, -1)]


def paddle(T, x, y, pose, half):
    """Half of the first kayak's paddle: half 'behind' is laid before the paddler, 'front' after."""
    a, b, hidden, wet = PADDLE[pose]
    pts = list(pk.line(x + a[0], y + a[1], x + b[0], y + b[1]))
    mid = len(pts) // 2 + 2
    for i, (c, r) in enumerate(pts):
        end = 0 if i < mid else 1
        if (hidden is not None and end == hidden) == (half == 'behind'):
            T.dot(c, r, 'me_berry', 0.8 if (i + 1) % 5 else 1.8)
    for end, (c, r) in enumerate((a, b)):
        if (hidden is not None and end == hidden) != (half == 'behind'):
            continue
        for dx, dy in ((0, -1), (1, -1), (0, 0), (1, 0), (-1, 0), (0, 1), (-1, 1)):      # a broad oval blade, leaning with the shaft
            dx = dx if (a[1] > b[1]) else -dx
            if end == wet and dy == 1:
                T.dot(x + c + dx, y + r + dy, 'me_tidal', 7.4)
            else:
                T.dot(x + c + dx, y + r + dy, 'me_white', 8.8 if dy < 1 else 6.4)


def kayak(T, x, y, pose):
    """The first kayak with the upper left corner of its hull at (x, y)."""
    paddle(T, x, y, pose, 'behind')
    T.sprite(HULL, x, y + len(HULL) - 1, HULL_INK)
    T.sprite(PADDLER['down' if pose == 'look' else 'up'], x + 11, y + 3, PADDLER_INK)
    paddle(T, x, y, pose, 'front')
    if pose == 'back':                                               # the shaft passes beyond the head
        T.sprite(PADDLER['up'][:4], x + 11, y - 1, PADDLER_INK)


# the second kayak, 14 px, farther off
HULL_2 = ['............yY',
          '.......yyyyyo.',
          '..yyyyyKKyoO..',
          'Yyyyyyooookk..',
          '.oooookkk.....']
HULL_2_INK = dict(HULL_INK, y=('me_oilskin', 7.8), Y=('me_oilskin', 9.0), o=('me_oilskin', 6.2), O=('me_oilskin', 5.0))
PADDLER_2 = ['.cc.', 'ccs.', '.sh.', 'vvV.', 'vvV.']
PADDLER_2_INK = dict(PADDLER_INK, c=('me_white', 8.0), s=('me_skin', 5.6), h=('me_moose', 1.0), v=('me_red', 5.0), V=('me_red', 3.4))
PADDLE_2 = {'catch': ((3, 4), (12, -3)), 'pull': ((2, -3), (12, 4)), 'far': ((2, 1), (13, -2)), 'back': ((3, -3), (13, 0)), 'rest': ((3, 3), (12, -2))}


def kayak_2(T, x, y, pose):
    T.sprite(HULL_2, x, y + len(HULL_2) - 1, HULL_2_INK)
    T.sprite(PADDLER_2, x + 6, y + 2, PADDLER_2_INK)
    a, b = PADDLE_2[pose]
    for c, r in pk.line(x + a[0], y + a[1], x + b[0], y + b[1]):
        T.dot(c, r, 'me_berry', 1.0)
    for c, r in (a, b):
        T.dot(x + c, y + r, 'me_white', 8.8)
        T.dot(x + c + (1 if c < 8 else -1), y + r, 'me_white', 7.6)
    if pose == 'back':
        T.sprite(PADDLER_2[:3], x + 6, y, PADDLER_2_INK)


def shadow(T, P, x, y):
    """The first kayak's shadow on the bottom, to its lower left, and a few broken pieces of its colour on the surface."""
    for c in range(-3, 22):
        u = (c - 9.5) / 12.5
        mid = 13.0 - 0.17 * c
        half = 1.7 * (1 - abs(u) ** 2.2)
        for r in range(6, 18):
            if abs(r - mid) < half and 0 <= x + c < N and 0 <= y + r < N:
                T.dot(x + c, y + r, 'me_tidal', 2.2)


# ---- the story

#          rest   four strokes, near and far by turns                                                           the paddle rests, eyes on the starfish                      the swell carries it back
POSE_1 = ['rest'] * 2 + ['catch'] * 2 + ['pull'] * 2 + ['far'] * 2 + ['back'] * 2 + ['catch'] * 2 + ['pull'] * 2 + ['rest'] * 2 + ['look'] * 12 + ['rest'] * 4
DX_1 = [0, 0, 0, -1, -2, -3, -3, -4, -5, -5, -6, -7, -8, -8, -9, -9, -9, -9, -9, -9, -9, -9, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0]
POSE_2 = ['rest'] * 4 + ['catch'] * 3 + ['pull'] * 3 + ['far'] * 3 + ['back'] * 3 + ['rest'] * 16
DX_2 = [0, 0, 0, 0, 0, 0, -1, -1, -1, -2, -2, -2, -3, -3, -3, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -3, -3, -2, -2, -1, -1, 0]
SEAL_POSES = ['watch'] * 11 + ['turn'] * 8 + ['watch'] * 4 + ['down'] * 6 + ['watch'] * 3


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    if art:                                                          # two thin fair-weather clouds
        for y, x0, long, up in ((9, 24, 13, 1.5), (10, 20, 22, 2.25), (14, 35, 9, 1.0)):
            for x in range(x0, x0 + long):
                T.dot(x, y, 'me_morning', T.step[y, x] + up * (0.5 if x in (x0, x0 + long - 1) else 1))
    point(T, P)
    water(T, P, p)
    dx = DX_1[p] if art else max(-7, DX_1[p])
    x1, y1 = 17 + dx, (row(P, 42) if art else 46) + (DX_1[p] <= -3) + (DX_1[p] <= -8)
    shadow(T, P, x1, y1)
    if art:
        for rows, x, h in TREES:
            tree(T, rows, x, P['H'] - h)
    wall(T, P, RIGHT, RIGHT_CRACKS, 1)
    wall(T, P, LEFT, LEFT_CRACKS, -1)
    bottom(T, P)
    tide_band(T, P, RIGHT_FOOT, 44, 65, 1, p)
    tide_band(T, P, LEFT_FOOT, -1, 23.4, -1, p)
    seal(T, P, SEAL_POSES[p])
    uncross(T)
    kayak_2(T, 28 + DX_2[p], (row(P, 28) if art else 35) + (DX_2[p] <= -3), POSE_2[p])
    kayak(T, x1, y1, POSE_1[p])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cove')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
