"""katahdin-evening: the long ridge of Katahdin turning violet over a still pond, for the Maine series on a 64x64 LED panel.

The picture. Evening. Katahdin, seen whole from a pond to the south, fills the width: a long slope, a shoulder, the high level tableland, one blunt summit right of the middle and a broken ridge running down on the
right (its outline from public photographs, for its shape only). Its ribs and scooped bowls are violet, with the last rose and apricot light on the upper faces that look west. Behind it the sky falls from deep blue through
violet and rose to a low band of apricot, with two first stars. Below lie a dark spruce shore and a still pond with the ridge turned over in it, paler and broken into level bands. Near us on the left stands an
open-fronted log lean-to with a lantern inside; a hiker sits on its sill in socks, with a mug, a pair of boots drying on a flat stone. A beaver swims across at the point of a long V.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The beaver crosses to the right, its V widening through the mirrored ridge and parting it into strips that mend behind it, and goes out of sight
behind the reeds; the pond lies still; the hiker sips; the last light climbs two rows up the ridge and comes back; the beaver swims out from behind the lean-to.

The face. The ridge and the pond lie lower, so that the clock and date stand on plain sky in the series' light pair. Nothing at x 10-54 above row 28 changes.

Ramps and the helpers Tones, poly, sky, curve, vn, ease and beat come from the series' opener (lobster_boat_dawn.py); the me_katahdin_* ramps are this design's own. New here: mountain (ribs and bowls from
hand-laid lines), pond (a mirror of the finished picture in level bands), wake, beaver, reeds, leanto, the hiker and the boots."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'katahdin-evening'
FRAMES, SPEED = 48, 200
META = {"title": "Katahdin", "category": "nature",
        "description": "The long ridge of Katahdin turns violet over a still pond in Maine, while a beaver draws its wake across the water and a hiker rests at a lean-to, boots drying. "
                       "#maine #mountain #pixelart"}
TEXT_LIGHT = ('#FFF8E6', '#FFDA78')   # the series' light pair, for dusk and night: a clock in warm white and a date in butter yellow

# the series' ramps, as the opener (lobster_boat_dawn.py) sets them, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # weathered shingle: violet shade (0-2), slate lilac (3-4), silver lilac (5-7), sunlit (8-10)
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # lamps and lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), butter (7-8), cream (9-10)
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # this evening's sky: deep blue (0-1), blue violet (2-3), violet (4), orchid (5-6), rose (7-8), apricot (9-10)
    'me_katahdin_sky': pk.make_ramp(['#182468', '#343E96', '#6450A6', '#B86CB4', '#F690A4', '#FFCA90']),
    # the mountain at dusk: indigo shade (0-1), violet (2-4), orchid (5-6), rose (7-8), apricot (9-10)
    'me_katahdin_rock': pk.make_ramp(['#2A2462', '#46388A', '#6A54AC', '#AC6CB6', '#FA8EA2', '#FFD0A0']),
    # the same evening in still water: ink blue (0-1), blue violet (2-3), violet (4-5), orchid lilac (6), rose (7-8), apricot (9-10)
    'me_katahdin_water': pk.make_ramp(['#121C50', '#28367E', '#5654A6', '#9A78C0', '#EA9AB2', '#FFCCA0']),
})
FINE = ('me_katahdin_sky',)          # the sky is laid in quarter steps, everything else in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- Katahdin

# the skyline as (column, share of its height): the long slope on the left, the shoulder, the nearly level tableland, the blunt summit, a second shoulder, and the ridge that runs down on the right
SKYLINE = [(-4, 0.10), (2, 0.24), (6, 0.40), (10, 0.58), (13, 0.71), (16, 0.80), (20, 0.82), (26, 0.83), (30, 0.87), (34, 0.92), (37, 1.0), (39, 1.0), (41, 0.92), (44, 0.86), (48, 0.84), (51, 0.80), (54, 0.68), (58, 0.54), (62, 0.43), (68, 0.28)]
# the ribs, each a line of (column, share) from where it starts, on the crest or part-way down, to where it sinks into the wooded apron; they fan out, unlike in length and gap. On its left a rib takes the last light
RIBS = [[(9, 0.49), (6, 0.30), (2, 0.0)], [(18, 0.79), (15, 0.55), (12, 0.30), (8, 0.0)], [(30, 0.87), (29, 0.64), (26, 0.36), (24, 0.0)], [(38, 1.0), (37, 0.74), (34, 0.45), (33, 0.0)],
        [(50, 0.81), (50, 0.60), (53, 0.35), (57, 0.0)], [(59, 0.49), (62, 0.30), (67, 0.0)]]
# the share of the way from one rib to the next at which the gully between them lies
GULLY = [0.5, 0.34, 0.62, 0.45, 0.40, 0.55, 0.5]
# the bowls scooped out under the crest: (column, share, half width, half depth)
BOWLS = [(24.0, 0.58, 4.6, 0.17), (44.0, 0.60, 4.4, 0.20)]


def crest(P):
    """The row of the skyline at every column."""
    ragged = np.array([0.0, 0.5, 0.0, 0.0, -0.4, 0.2, 0.0])[np.arange(N) % 7]
    return np.round(P['foot'] - curve(SKYLINE, np.arange(N)) * P['tall'] + ragged * (np.arange(N) > 38))


def mountain(T, P, p):
    """The whole massif in planes: ribs lit on the west side and violet on the other, gullies between, two bowls; the last light lies only above a ragged line that climbs two rows once a loop and comes back."""
    top, tall = crest(P)[None, :], P['tall']
    up = (P['foot'] - YY) / tall
    on = (YY >= top) & (YY < P['foot'])
    lines = [np.interp(up, [q for _, q in rib][::-1], [c for c, _ in rib][::-1], right=np.nan) for rib in RIBS]
    lit, near = np.zeros((N, N), bool), np.zeros((N, N))
    for y in range(N):
        here = [(-8.0, 0)] + [(ln[y, 0], i + 1) for i, ln in enumerate(lines) if not np.isnan(ln[y, 0])] + [(74.0, 0)]
        for x in range(N):
            for (a, i), (b, _) in zip(here, here[1:]):
                if a <= x < b:
                    t = (x - a) / (b - a)
                    g = GULLY[i] + 0.10 * math.sin(y * 1.3 + i)
                    lit[y, x], near[y, x] = t > g, min(x - a, 9) if t <= g else 9 - min(b - x, 9)
    s = np.where(lit, 3.7, np.where(near < 3, 1.2, 2.2))
    for x, q, a, b in BOWLS:                                         # a hollow: its west wall in shade, its floor deep, its far wall catching the light, under a thin bright lip
        u, v = (XX - x) / a, (up - q) / b
        d = np.hypot(u, v)
        wall = u - 0.35 * v > 0.35
        s = np.where(d < 1, np.where(wall, 4.2, 0.9), s)
        lit = np.where(d < 1, wall, lit)
    lit &= np.roll(lit, 1, 1) | np.roll(lit, -1, 1)                  # no lone specks of sun
    relief = np.clip((up - 0.10) / 0.42, 0.18, 1)                    # the wooded apron lies calm, the rock above it in hard planes
    s = 2.9 + (s - 2.9) * relief
    line_ = P['light'] - 2.0 * ease(1.25 * np.sin(math.pi * p / BEATS) ** 2) + 2.6 * (vn(XX, 0 * YY, 4.0, 3) - 0.5)
    sun = np.clip((line_ - YY) / 3.0, 0, 1)
    d = YY - top
    s = s + np.where(lit, 4.2 * sun, 0)
    s = np.where((d < 1) & (XX > 5) & (XX <= 38), np.maximum(s, 6.0 + 2.6 * (XX > 15)), np.where((d < 1) & (XX > 38) & (XX < 60), np.maximum(s, 4.4), s))
    T.put(on, 'me_katahdin_rock', whole(s, 2))


def shore(T, P):
    """The far shore: a low line of dark spruce, crowns of unlike height run together, with one lower wooded hill behind."""
    foot = P['water']
    hill = curve(P['hill'], np.arange(N))
    for x in range(N):
        for y in range(int(round(foot - hill[x])), foot):
            T.dot(x, y, 'me_katahdin_rock', 1.0)
        for j in range(WOOD[x]):
            T.dot(x, foot - 1 - j, 'me_spruce', 2.4 if j == WOOD[x] - 1 else 1.4)


# the height in rows of the far spruces at every column: single pointed tips at unlike distances over a joined dark mass
WOOD = [int(c) for c in '3343223' '4532233' '4322343' '2223453' '2232345' '6432233' '2322354' '3223432' '23453334'.replace(' ', '')]


# ---- the pond and the beaver's wake

SPEED_PX, OUT = 2, 22                                               # columns a pose; the pose at which the beaver's nose comes out from behind the lean-to


def beaver_at(P, p):
    """The columns of the beaver's nose that matter at pose p: on this crossing, and on the one before."""
    x = P['start'] + SPEED_PX * ((p - OUT) % BEATS)
    return x, x + SPEED_PX * BEATS


def wake(P, p):
    """What the beaver does to the still water: (the strength of the two bright arms of the V, the dark trough inside them, how far each pair of rows is pushed aside between them)."""
    arms, trough, slip = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for nose in beaver_at(P, p):
        back = nose - 3 - XX                                         # columns behind its shoulders
        age = np.clip(back / SPEED_PX, 0, None)
        dy = YY - P['swim']
        arm = np.where(dy < 0, 0.24, 0.36) * back + 0.7
        d = np.abs(dy) - arm
        fade = np.clip(1.25 - age / 15.0, 0, 1) * (back > 0)
        rise = np.clip(back / 3.0, 0, 1)
        arms = np.maximum(arms, fade * rise * (np.abs(d) <= 0.5))
        trough = np.maximum(trough, fade * rise * ((d < -0.5) & (d > -1.6)))
        slip = slip + np.where((d < 0) & (back > 0), np.clip(1.1 - age / 14.0, 0, 1), 0)
    seen = (XX >= 20) & (XX <= 53)                                   # only open water: none on the far side of the shelter, where the beaver has not been, or among the reeds
    return arms * seen, trough * seen, np.clip(slip, 0, 1) * seen


def pond(T, P, p):
    """Still water: the whole picture above it turned over about the far shore, on the water's own ramp, the mountain paler and softer than itself, in broad level bands with ragged ends. Where the wake has
    opened, the bands are parted into strips pushed aside by turns."""
    W = P['water']
    arms, trough, slip = wake(P, p)
    rock, tree = T.index('me_katahdin_rock'), T.index('me_spruce')
    src_s, src_n = T.step.copy(), T.name.copy()
    q = np.clip(YY - W, 0, None)
    pair = np.floor(q / 2)
    side = np.round(2.4 * (_hash(pair, 0 * pair, 4) - 0.5) * np.clip(q / 6, 0, 1) + slip * 3.2 * np.where(pair % 2 > 0, 1, -1))
    up = np.clip(W - 1 - np.floor(q * P['press']) - np.round(1.4 * (vn(XX / 7.0, YY, 1.0, 6) - 0.5) * np.clip(q / 5, 0, 1)), 0, W - 1).astype(int)
    col = np.clip(XX + side, 0, N - 1).astype(int)
    st, nm = src_s[up, col], src_n[up, col]
    s = np.where(nm == rock, 2.9 + 0.42 * st, np.where(nm == tree, 2.0, 0.93 * st))
    parted = (nm == rock) & (pair % 2 > 0) & (slip > 0.25)
    s = np.where(parted, s + 1.3 * slip, s)
    s = np.maximum(s, 1.8)
    s = s + 0.5 * (vn(XX / 9.0, YY / 1.2, 1.0, 23) > 0.66) * (q > 14) - 1.0 * trough
    s = s + arms * np.maximum(0, np.where(s < 6.2, 7.4, 8.8) - s)
    T.put(YY >= W, 'me_katahdin_water', whole(np.clip(s, 0, 10), 2))
    for x in range(N):                                               # a thin broken gleam where the water meets the far shore
        if float(vn(x, 0, 5.0, 17)) > 0.42:
            T.dot(x, W, 'me_katahdin_water', 6.0)


BEAVER = ['.......e....',
          '......HHHHH.',
          '.aaa..hhhkhm',
          'bbbbb.hhhmm.']


def beaver(T, P, p):
    """The beaver, 12 px from the hump of its back to its nose, low in the water, facing right."""
    for nose in beaver_at(P, p):
        if nose < P['start'] + 3 or nose > 60:                        # unseen behind the shelter, and behind the reeds once only its tail would show
            continue
        T.sprite(BEAVER, nose - 11, P['swim'], dict(e=('me_moose', 2.0), H=('me_moose', 4.4), h=('me_moose', 2.4), k=('me_moose', 0.0), m=('me_moose', 4.8), a=('me_moose', 3.0), b=('me_moose', 1.0)))


# the blades that stand clear of the bed: (column at the foot, column at the tip, rows from the beaver's line up to the tip, step)
BLADES = [(55, 51, 2, 2.6), (56, 53, 6, 2.0), (58, 55, 9, 3.2), (59, 58, 6, 2.2), (61, 60, 12, 2.8), (62, 64, 9, 3.4), (57, 59, 9, 1.8), (64, 62, 8, 2.4), (60, 56, 3, 3.6), (63, 66, 5, 3.0)]
CATTAILS = [(59, 57, 10), (63, 63, 12)]                            # two cattails on their stems: (column at the foot, column at the head, rows up to its top)


def reeds(T, P):
    """A low bed of reeds at the right edge: a dark close heart just high enough to hide the beaver, stiff leaning blades of unlike height over it, and two cattails on their stems."""
    y = P['swim']
    for x in range(53, N):
        top = y - (2, 4, 4, 5, 4, 6, 5, 5, 6, 5, 7)[x - 53]
        low = y + (4, 6, 9, 8, 11, 10, 13, 12, 15, 14, 18)[x - 53]
        for r in range(top, min(N, low)):
            T.dot(x, r, 'me_meadow', (1.0, 1.8, 0.6, 1.4, 0.8, 2.2, 1.2)[(x * 3 + (r > y + 3)) % 7])
    for a, b, h, tone in BLADES:
        deep = 5 + (a - 53)
        n = h + deep
        for j in range(n + 1):
            T.dot(a + (b - a) * (j / n) ** 1.6, y + deep - j, 'me_meadow', tone + 0.8 * (j > n - 4) - 0.8 * (j < 6))
    for a, b, h in CATTAILS:
        deep = 5 + (a - 53)
        n = h + deep
        for j in range(n + 1):
            head = n - 4 <= j <= n - 1
            T.dot(a + (b - a) * min(1, j / (n - 4)) ** 1.3, y + deep - j, 'me_wood' if head else 'me_meadow', 3.2 if head else 3.0)


# ---- the lean-to, the hiker and the boots

def leanto(T, P):
    """An open-fronted log shelter seen from its side, opening toward the pond on the right: one long roof of split shakes falls away to the left, the wall toward us is of whole logs, and a lantern hangs inside."""
    x, y = P['camp']                                                 # the foot of the near corner post

    def at(*pts):
        return poly([(x + a, y + b + 0.01) for a, b in pts])
    reach = np.hypot((XX - x - 12) / 11.0, (YY - y + 15.5) / 13.0)
    T.put(at((0, -18), (15, -22), (15, -4), (0, 0)), 'me_lamp', whole(1.6 + 4.2 * np.clip(1.15 - reach, 0, 1), 1))     # inside, warm round the lantern
    T.put(at((0, -2.5), (15, -6.5), (15, -4), (0, 0.5)), 'me_wood', 4.0)                                              # the sill log
    T.put(at((0, -2.5), (15, -6.5), (15, -5.5), (0, -1.5)), 'me_wood', 6.4)
    T.put(at((-30, 1), (1, 1), (1, -18), (-30, -2.2)), 'me_wood', np.where((YY - y) % 3 == 0, 0.8, np.where((YY - y) % 3 == 1, 3.6, 2.6)))
    for j in range(-17, 1):                                          # the corner: the ends of the logs, pale rounds over dark joints
        T.dot(x, y + j, 'me_wood', 1.6 if j % 3 == 0 else 5.6)
        T.dot(x + 1, y + j, 'me_wood', 1.0 if j % 3 == 0 else 6.6)
    for j in range(-21, -3):
        T.dot(x + 15, y + j, 'me_wood', 4.6)
    for a in range(-30, 18):                                         # the roof, three rows thick: its lit upper edge, the ends of the shakes, the shade under it
        r = y - 16 + (math.floor((3 - a) * 0.45 + 0.5) if a < 3 else -math.floor((a - 3) / 3.0 + 0.5))
        T.dot(x + a, r - 3, 'me_katahdin_rock', 7.4 if a > -6 else 6.4)
        T.dot(x + a, r - 2, 'me_shingle', 4.0 if (a // 2) % 2 else 2.8)
        T.dot(x + a, r - 1, 'me_shingle', 2.4 if (a // 2) % 2 else 3.4)
        T.dot(x + a, r, 'me_wood', 0.4)
    for a, b, v in ((12, -18, 1.4), (11, -17, 1.4), (12, -17, 1.4), (13, -17, 1.4), (11, -16, 8.4), (12, -16, 10), (13, -16, 9.0), (11, -15, 8.4), (12, -15, 10), (13, -15, 9.0), (11, -14, 1.4), (12, -14, 1.4), (13, -14, 1.4)):
        T.dot(x + a, y + b, 'me_lamp', v)


# the hiker, facing right, sitting on the sill: h hair, s skin, c jacket, d its shade, t shorts, u their shade, k socks, m mug
HIKER = {
    'rest': ['.hhh.....', 'hhhhh....', 'hhsss....', '.hsss....', '.ccs.....', 'dcccc....', 'dccccc...', 'dccdcc...', 'dcccdssmm', 'dcccc..mm', 'dcccc....', 'uttttttt.', '.uuttttt.', '.....uss.', '......ss.', '......kk.', '......kkkk'],
    'sip': ['.hhh.....', 'hhhhs....', 'hhsssmm..', '.hsssmm..', '.ccsss...', 'dcccdc...', 'dcccdc...', 'dccccd...', 'dcccc....', 'dcccc....', 'dcccc....', 'uttttttt.', '.uuttttt.', '.....uss.', '......ss.', '......kk.', '......kkkk'],
}
HIKER_INK = dict(h=('me_moose', 1.6), s=('me_skin', 7.4), c=('me_teal', 5.2), d=('me_teal', 3.0), t=('me_berry', 4.4), u=('me_berry', 2.6), k=('me_canvas', 8.0), m=('me_white', 5.4))

# the pair of boots, standing side by side and drying: c padded cuff, b leather, l its lit side, o laces, s sole
BOOTS = ['ccc...ccc..', 'bbo...bbo..', 'bbo...bbo..', 'bbbbl.bbbbl', 'sssss.sssss']
BOOTS_INK = dict(c=('me_canvas', 6.4), b=('me_wood', 3.6), l=('me_wood', 6.0), o=('me_wood', 7.4), s=('me_moose', 0.4))


def bank(T, P):
    """The ground the shelter stands on: a dark grassy bank that runs down to the pond, its edge uneven, with a flat pale stone for the boots."""
    edge = np.interp(XX, *zip(*P['bank']), right=99) + 0.9 * (vn(XX, 0 * YY, 2.6, 41) - 0.5)
    on = YY >= np.round(edge)
    d = YY - np.round(edge)
    T.put(on, 'me_meadow', whole(np.where(d < 1, 3.6, 2.0) + 1.4 * (vn(XX, YY * 1.5, 3.0, 43) - 0.5), 1))


def stone(T, P):
    x, y = P['stone']
    for j, row in enumerate(['..jjjjjjjjj..', '.jkkkkkkkkll.', 'jkkkklkkkllll', '.lllllllllm..']):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, y + j, 'me_granite', dict(j=7.0, k=4.6, l=3.2, m=2.0)[ch])


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 0.4), (5, 2.0), (9, 4.4), (12, 6.2), (16, 8.0), (22, 10)], foot=28, tall=16, light=18.5, water=30, press=1.25, swim=42, hill=[(0, 3.6), (8, 4.4), (16, 3.4), (26, 2), (40, 1.6), (50, 3), (58, 4.6), (63, 5)],
               stars=[(52, 4), (9, 8)], camp=(9, 57), hiker=(12, 59), stone=(26, 57), boots=(27, 57), bank=[(0, 57), (12, 57.5), (22, 58), (30, 59), (38, 61), (43, 64)], start=27),
    False: dict(sky=[(0, 0.4), (8, 1.4), (16, 2.6), (22, 4.0), (24, 4.0), (25, 5.0), (29, 8.0), (33, 10)], foot=39, tall=13, light=32, water=40, press=1.1, swim=49, hill=[(0, 2.6), (8, 3.4), (16, 2.4), (26, 1), (40, 1), (50, 2), (58, 3.4), (63, 4)],
                stars=[(58, 6)], camp=(7, 61), hiker=(11, 62), stone=(25, 60), boots=(26, 60), bank=[(0, 60), (12, 60.5), (22, 61), (30, 62), (38, 64)], start=26),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='me_katahdin_sky')
    mountain(T, P, p)
    shore(T, P)
    pond(T, P, p)
    for x, y in P['stars']:
        T.dot(x, y, 'me_canvas', 8.0)
    beaver(T, P, p)
    reeds(T, P)
    bank(T, P)
    leanto(T, P)
    T.sprite(HIKER['sip' if 13 <= p <= 18 else 'rest'], P['hiker'][0], P['hiker'][1], HIKER_INK)
    stone(T, P)
    T.sprite(BOOTS, P['boots'][0], P['boots'][1], BOOTS_INK)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pond')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('me_katahdin_sky', float(np.interp(y, *zip(*PLAN[False]['sky']))))) for y in (0, 8, 16, 24)]}
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT_LIGHT for _, c in skies['evening']) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
