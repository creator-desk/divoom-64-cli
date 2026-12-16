"""old-pinawa-dam: river water pours through the openings of a ruined concrete dam in the Manitoba woods, on a 64x64 LED panel.

The picture. A long wall of old concrete stands across a river in summer sun, nearer and taller on the left. Its roof is gone, its top is broken into unlike steps, and one bay has fallen open to the sky. Water
slides through the openings as green-blue glass and breaks into white in a clear pool. Young birches, a poplar and a pine grow on the wall, with grass and hanging green along its edges. On the warm
pink granite in front one person lies on a towel, one sits with their feet in the water, one stands watching, and one floats in the pool.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The swimmer pushes off from the rock, floats across the pool, turns and paddles back; a breath of wind turns the leaves; swallows sweep
through the open sky once and leave by the panel's edge. The water slides two rows a pose in a run of sixteen, so it closes exactly.

The face. The wall stands lower, its tall end in the left column, and the text has plain summer sky. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'old-pinawa-dam'
FRAMES, SPEED = 48, 200
META = {"title": "Old Pinawa Dam", "category": "nature",
        "description": "River water pours through the broken concrete openings of the old dam at Pinawa, Manitoba, with birches and a pine growing on top, swimmers on warm granite and swallows overhead. "
                       "#manitoba #river #pixelart"}
# the series' light pair: a clock in warm white and a date in canola yellow, on deep summer blue
TEXT = ('#FFF9E2', '#FFDC5E')

# Shadow .. full light, 11 steps (0-10). The first five are this picture's own, the rest the series'.
pk.register_ramps({
    # clear summer sky: deep blue (0-3, safe behind the light pair), blue (4-6), pale blue (7-10)
    'mb_pinawa_sky': pk.make_ramp(['#1C4A9E', '#2A5CB0', '#3C78CC', '#62A0E2', '#98C8F0', '#CCE6F4']),
    # sunlit old concrete: blue violet shade (0-2), lilac (3-4), rose (5), peach (6-7), cream (8-10)
    'mb_pinawa_concrete': pk.make_ramp(['#34367A', '#5E5C9E', '#9680AE', '#D8A096', '#F4CC9C', '#FFF0CA']),
    # rust and damp stains on it: plum (0-2), rust (3-5), tan (6-8)
    'mb_pinawa_rust': pk.make_ramp(['#40285A', '#743C56', '#A85A4C', '#CC8456', '#E8B07C', '#F8D6A4']),
    # river water: deep teal blue (0-2), green blue glass (3-5), pale jade (6-7), white water (8-10)
    'mb_pinawa_water': pk.make_ramp(['#123E72', '#1A6690', '#2C96A8', '#6CC6C2', '#C2EAE4', '#FCFEF6']),
    # the sunlit wall seen in the pool: teal (0-3), green grey (4-5), rose peach (6-10)
    'mb_pinawa_mirror': pk.make_ramp(['#1A6690', '#3C82A0', '#7C9CAE', '#C0A8A8', '#E4BCA0', '#F4D0A8']),
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # pink granite: violet shade (0-2), mauve (3-4), rose brown (5), pink granite (6-7), sunlit (8-10)
    'mb_granite': pk.make_ramp(['#34285C', '#64487C', '#A46C8C', '#DC989A', '#FAC6B0', '#FFEED8']),
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # storm sky, and night sky: ink blue (0-1), storm blue (2-4), blue (5-6), pale blue (7-8), silver (9-10)
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
})
FINE = ('mb_pinawa_sky',)          # ramps laid in quarter steps; the others in half steps
WATER, STONE, RUST = 'mb_pinawa_water', 'mb_pinawa_concrete', 'mb_pinawa_rust'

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


def at_column(steps, x):
    """The value of a hand-laid step line [(first column, value), ...] at each column."""
    xs, vs = [s[0] for s in steps], np.array([s[1] for s in steps], float)
    return vs[np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(vs) - 1)]


# ---- the dam

def wall(T, P):
    """The concrete: P['top'] its broken top, row by column; P['foot'] the waterline (row at column 0, row at column 63); P['piers'] the flat buttresses (first column, last, top row)."""
    top, foot = at_column(P['top'], XX), P['foot'][0] + (P['foot'][1] - P['foot'][0]) * XX / 63
    on = (YY >= top) & (YY <= np.round(foot)) & (XX <= P['end'])
    high = (foot - YY) / (foot - P['line'][0] - (P['line'][1] - P['line'][0]) * XX / 63)          # 0 at the water, 1 at the first height of the wall
    old = vn(XX * 0.8, YY, 5.0, 4)
    s = 7.6 + np.select([old > 0.68, old < 0.28], [0.8, -0.9], 0.0)
    pour = np.abs((high * 5.2 + 0.1) % 1 - 0.5) > 0.43          # the seams left by each pour of concrete, worn away in places
    s = np.where(pour & (vn(XX, YY / 4, 5.0, 9) > 0.25), s - 1.5, s)
    s = np.where(high < 0.30, s - 1.6, s)                                                            # damp below the sills
    run = vn(XX, 0 * XX, 1.5, 21) * 11 + 1.5 * (vn(XX, YY, 2.0, 22) - 0.5) - 2.5                     # dirt washed down from the broken top, longer in some columns
    s = np.where((YY - top < run) & (YY > top) & (XX < 57), s - 1.5, s)
    s = np.where((vn(XX, YY, 2.6, 23) > 0.84) & (high > 0.25) & (XX < 40), s - 1.6, s)                             # where the skin has come off
    T.put(on, STONE, whole(s, 1))
    for a, b, t in P['piers']:
        face = on & (XX >= a) & (XX <= b) & (YY >= t)
        T.put(face, STONE, whole(np.where(XX == a, 8.8, 7.8) - 1.8 * (high < 0.24) - 0.9 * (pour & (high > 0.2)) - 1.2 * ((YY - t < run) & (YY > t)), 1))
        T.put(on & (XX > b) & (XX <= b + P['shade']) & (YY >= t + 1), STONE, 3.2)
    for a, b in P['coping']:                                                                         # where the flat top course is still whole: a pale slab over its own shadow
        T.put(on & (XX >= a) & (XX <= b) & (YY == top + 1), STONE, 8.2)
        T.put(on & (XX >= a) & (XX <= b) & (YY == top + 2), STONE, 4.0)
    rim = on & (YY == top)
    T.put(rim, STONE, whole(8.6 + 0.8 * (vn(XX, 0 * XX, 2.0, 5) > 0.4), 1))
    cut = np.zeros((N, N), bool)                                                                     # a broken end turned away from the sun
    cut[:, :-1] = top[:, :-1] + 2 < top[:, 1:]
    T.put(on & cut & (YY < np.roll(top, -1, 1)), STONE, 3.6)
    for x, y, long, w in P['stains']:
        for j in range(long):
            for i in range(w if j < long * 0.6 else 1):
                if 0 <= x + i < N and on[y + j, x + i]:
                    T.dot(x + i, y + j, RUST, 4.0 + 2.6 * j / long + 0.8 * i)


def opening(T, o):
    """One opening: o['x'] its first and last column, o['top'] its top rows by column from the left, o['sill'] the row its water leaves by, o['jamb'] the width of its sunlit far side, o['view'] what shows through."""
    a, b = o['x']
    for i, x in enumerate(range(a, b + 1)):
        t = o['top'][min(i, len(o['top']) - 1)]
        for y in range(t, o['sill'] + 1):
            k = y - t
            if o['view'] == 'sky' and x <= b - o['jamb']:
                continue
            if x > b - o['jamb']:                                                                    # the far side, which faces the sun
                T.dot(x, y, STONE, 6.4 if k > 1 + (x - b + o['jamb']) else 2.6)
            elif o['view'] == 'wood' and k > 1:
                T.dot(x, y, 'mb_aspen', 2.2 + 2.6 * (float(vn(x, y, 2.4, 6)) > 0.5) - 0.8 * (x == a))
            else:
                lit = o['sun'] and k - o['sun'] > 1.5 * (b - x) - 4 and k > 3                         # sun on the back wall of the roofless room
                T.dot(x, y, STONE, 3.2 if lit else 1.0 if k < 2 or x == a else 2.0)


def chute(T, c, p):
    """Water through an opening: c['rows'] hand-laid (row, first column, last column) from inside the opening down to the pool; c['lip'] the row where it bends over the sill; c['white'] the share of the fall
    where it starts to break. Threads one column wide, each with its own tone, slide two rows a pose in a run of sixteen."""
    rs, ls, rr = zip(*c['rows'])
    end = rs[-1]
    for y in range(rs[0], end + 1):
        l, r = int(round(np.interp(y, rs, ls))), int(round(np.interp(y, rs, rr)))
        u = (y - c['lip']) / (end - c['lip'])
        for x in range(l, r + 1):
            own = float(_hash(float(x), 3.0, c['seed']))
            if y < c['lip']:
                T.dot(x, y, WATER, 3.0 + 1.0 * ((x + y) % 5 < 2))                                    # the smooth river inside
                continue
            if any(gx == x and g0 <= y <= g1 for gx, g0, g1 in c['gaps']):
                T.dot(x, y, WATER, 1.4)
                continue
            run = 0.5 + 0.5 * math.cos(2 * math.pi * ((y - 2 * p) / 16 + 5 * own))
            breaks = c['white'] + 0.62 * (float(vn(x, 0.0, 2.3, c['seed'] + 5)) - 0.5) + 0.16 * (own - 0.5)
            s = 4.2 + 1.5 * own + 0.9 * run if u < breaks else 6.7 + 2.2 * own + 0.9 * run
            if y == c['lip']:
                s = 6.6
            elif x == r and u < breaks:
                s -= 1.4
            T.dot(x, y, WATER, whole(s, 2))


def foam(T, pieces, p):
    """White water in the pool: hand-laid level pieces of (row, first column, length, step), each swelling a little once every sixteen poses."""
    for i, (y, x, long, step) in enumerate(pieces):
        for q in range(x, x + long):
            T.dot(q, y, WATER, step + 0.5 * math.sin(2 * math.pi * (p / 16 + 0.37 * i)))


def rubble(T, blocks):
    """Fallen blocks at the wall's foot: (column, row of the foot, width, height), lit on top and on the left."""
    for x, y, w, h in blocks:
        for j in range(h):
            for i in range(w):
                if not (j == h - 1 and i == w - 1):
                    T.dot(x + i, y - j, STONE, 8.4 if j == h - 1 else 6.0 if i < w * 0.5 else 3.4)


def mirrored(T, pieces):
    """The sunlit wall in the pool: hand-laid level pieces of (row, first column, length)."""
    for y, x, long in pieces:
        for q in range(x, x + long):
            T.dot(q, y, 'mb_pinawa_mirror', 6.0 - 0.5 * (y % 3))


# ---- what grows on it

LEAFY = 'mb_aspen'


def clump(T, x, y, a, b, light, stir, seed, still):
    """One ragged clump of leaves, gold-green toward the sun and blue-green below; stir: steps the wind adds; still: where nothing may move."""
    u, v = (XX - x) / a, (YY - y) / b
    d = np.hypot(u, v) + 0.55 * (_hash(XX, YY, seed) - 0.5)
    own = -0.62 * u - 0.78 * v
    turned = stir * (_hash(XX, YY, seed + 9) > 0.55) * ~still
    pad = np.pad(d < 1, 1).astype(int)
    on = (d < 1) & (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:] > 1)               # no loose leaves
    T.put(on, LEAFY, whole(np.clip(light + np.select([own > 0.35, own > -0.25], [7.2, 5.4], 3.4) + turned, 1, 8.6), 1))


def tree(T, t, p, still):
    """A young birch or poplar: t['stem'] hand-laid (column, row) points from the foot up, t['leaf'] clumps (column, row, across, up, light), far ones first."""
    pts, pale = t['stem'], t['kind'] == 'birch'
    for i, (x, y, a, b, light) in enumerate(t['leaf']):
        if i == t['behind']:
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                for x2, y2 in pk.line(x0, y0, x1, y1):
                    T.dot(x2, y2, 'mb_white' if pale else 'mb_wood', (2.6 if (y2 * 5 + x2) % 4 == 0 else 7.6) if pale else 3.0)
        clump(T, x, y, a, b, light, 1.3 * float(breath(p, x)) if t.get('stir', True) else 0, 20 + i + int(pts[0][0]), still)


PINE = ['....q.....', '....qm....', '...qpm....', '..qqnl....', '....pnml..', '..qpnml...', 'qqqpnl....', '..qponnml.', '....pnmmlk', '.qqpnml...', 'qqpponl...', '...ppnnml.', '..qponmmlk', '.qqpnnl...', '.....u....', '.....u....']


def grass(T, tufts, p):
    """Blades along the broken edges: (column, row of the foot, height, lean); a negative height hangs down."""
    for i, (x, y, h, lean) in enumerate(tufts):
        for j in range(abs(h)):
            T.dot(x + round(lean * j / max(1, abs(h) - 1)), y - j if h > 0 else y + j, LEAFY, 6.6 - 1.0 * (i % 3) - (0.9 * j if h < 0 else 0))


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right."""
    t = p - 8 - 9.0 * np.asarray(x, float) / N
    return np.where(t < 2.5, ease(t / 2.5), 1 - ease((t - 2.5) / 5.0))


# ---- granite and people

def granite(T, slabs):
    """Ice-smoothed granite in flat faces with straight broken edges: each (corners, step), far ones first; then its cracks."""
    for pts, step in slabs['faces']:
        on = poly(pts, 0.8 * (vn(XX, YY, 3.0, 3) - 0.5))
        grain = vn(XX + 0.6 * YY, YY * 1.6, 3.0, 12)
        T.put(on, 'mb_granite', whole(step + np.select([grain > 0.80, grain < 0.20], [0.8, -0.8], 0.0), 1))
    for pts in slabs['cracks']:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for x, y in pk.line(x0, y0, x1, y1):
                T.dot(x, y, 'mb_granite', 2.0)


# people of today: h hair, s skin, d skin in shade, c cloth, e cloth in shade, t towel, u towel in shade, l shorts
BODY = {
    'sit': ['.hhh....', '.hss....', '..s.....', '.ccs....', '.ccss...', '.cc.s...', '.dssssss', '......sd', '......sd', '.....wsw'],
    'lie': ['.hh.......', '.hs....s..', '.hcs..sds.', '.scccssdds', 'ttttttttttt', 'uuuuuuuuuuu'],
    'stand': ['.hh.', '.sh.', '.cce', '.cce', 'dces', 'dces', '.lls', '.ll.', '.dd.', '.sd.', '.sd.'],
    'float': ['.ss......s', 'hhsccccsss', 'w.wwsswwsw'],
    'tread': ['..hh..', '..sh..', '.sccs.', 'wsccsw'],
    'stroke1': ['......hh..', '....s.hs..', 'w.ssccsss.'],
    'stroke2': ['......hh.s', '......hss.', '.wsccssww.'],
}
LOOK = {
    'sit': dict(h=('mb_bison', 0.4), s=('mb_skin', 4.6), d=('mb_skin', 3.0), c=('mb_white', 8.0), w=(WATER, 6.4)),
    'lie': dict(h=('mb_bison', 0.8), s=('mb_skin', 6.0), d=('mb_skin', 4.2), c=('mb_warm', 4.6), t=('mb_cool', 4.6), u=('mb_cool', 2.6)),
    'stand': dict(h=('mb_bison', 1.0), s=('mb_skin', 7.0), d=('mb_skin', 5.0), c=('mb_lemon', 4.8), e=('mb_lemon', 2.4), l=('mb_cool', 2.6)),
    'swim': dict(h=('mb_bison', 0.6), s=('mb_skin', 7.8), c=('mb_red', 5.4), w=(WATER, 7.4)),
}

# the swimmer by pose: (first pose, drawing, share of the way across at that pose, at the next entry)
SWIM = [(0, 'float', 0, 0), (3, 'float', 0, 1), (14, 'float', 1, 1), (16, 'tread', 0.97, 0.97), (18, 'stroke', 0.95, 0.06), (28, 'tread', 0, 0), (30, 'float', 0, 0)]


def swimmer(T, way, p):
    """The swimmer at pose p; way: the crossing as (column, row of the waterline) points from the rock to the far side."""
    i = max(j for j, s in enumerate(SWIM) if s[0] <= p)
    first, pose, a, b = SWIM[i]
    end = SWIM[i + 1][0] if i + 1 < len(SWIM) else BEATS
    xs, ys = zip(*way[::-1])
    at = int(round(way[0][0] + (way[-1][0] - way[0][0]) * (a + (b - a) * (p - first) / (end - first))))
    y = int(round(float(np.interp(at, xs, ys))))
    if pose == 'stroke':
        pose = 'stroke1' if (p // 2) % 2 else 'stroke2'
    if pose == 'float' and 3 < p < 14 or pose.startswith('stroke'):                                  # a short wake behind
        back = 11 if pose == 'float' else -4
        T.dot(at + back, y, WATER, 6.0), T.dot(at + back + 1, y, WATER, 6.0)
    T.sprite(BODY[pose], at, y, LOOK['swim'])


# a swallow seen from behind and a little below: two thin bowed wings of unlike length with a notch between them, a small body and a forked tail
SWALLOW = {'glide': ['k........', '.kk...kkk', '...kkk...', '....k....', '...k.k...'], 'beat': ['.kk...kk.', 'k..kkk..k', '....k....', '...k.k...']}


def swallows(T, flights, p):
    """Each flight: the pose it starts at and its path of (first column, lowest row, drawing, or the drawing's name in capitals when it flies right)."""
    for first, path in flights:
        if 0 <= p - first < len(path):
            x, y, pose = path[p - first]
            T.sprite(SWALLOW[pose.lower()], x, y, dict(k=('mb_storm', 0.2)), flip=pose.isupper())


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 3.0), (12, 4.5), (22, 6.5), (32, 8.5)],
        top=[(0, 12), (8, 13), (16, 14), (17, 16), (18, 17), (26, 18), (27, 22), (28, 28), (33, 29), (38, 27), (39, 24), (40, 20), (47, 21), (53, 22), (54, 27), (57, 28), (58, 33), (60, 35)], coping=[(0, 15), (18, 26), (40, 53)],
        end=62, foot=(46, 42), line=(12, 20), shade=2,
        piers=[(0, 1, 15), (14, 17, 18), (25, 27, 23), (41, 43, 25), (51, 52, 26)],
        stains=[(11, 16, 4, 1), (21, 20, 3, 1), (46, 24, 3, 1), (26, 27, 6, 1), (55, 29, 3, 1), (15, 33, 5, 1), (42, 34, 4, 1), (16, 18, 6, 1)],
        openings=[dict(x=(3, 12), top=[23, 21, 20, 19, 19, 19, 20, 21, 23, 25], sill=34, jamb=2, view='room', sun=3), dict(x=(20, 23), top=[25], sill=36, jamb=1, view='wood', sun=None),
                  dict(x=(30, 39), top=[0], sill=34, jamb=0, view='sky', sun=None), dict(x=(45, 49), top=[29, 27, 26, 27, 29], sill=35, jamb=1, view='room', sun=None),
                  dict(x=(55, 57), top=[33], sill=38, jamb=1, view='wood', sun=None)],
        chutes=[dict(rows=[(31, 3, 10), (34, 3, 12), (40, 2, 12), (46, 1, 14)], lip=34, white=0.62, gaps=[(6, 37, 43), (9, 40, 43)], seed=1),
                dict(rows=[(35, 20, 22), (36, 20, 23), (41, 20, 22), (45, 19, 23)], lip=36, white=0.5, gaps=[], seed=2),
                dict(rows=[(32, 31, 38), (34, 30, 39), (39, 30, 40), (44, 28, 41)], lip=34, white=0.58, gaps=[(33, 38, 44), (37, 36, 40)], seed=3),
                dict(rows=[(34, 45, 48), (35, 45, 48), (39, 46, 49), (43, 45, 50)], lip=35, white=0.5, gaps=[(47, 38, 41)], seed=4)],
        trees=[dict(kind='birch', behind=2, stem=[(8, 12), (8, 9), (9, 6), (9, 1)], leaf=[(12, 3, 3.6, 2.4, -0.8), (6, 1, 4.2, 2.2, 0.2), (4, 5, 3.4, 2.2, 0.4), (12, 7, 3.4, 2.0, -0.6)]),
               dict(kind='birch', behind=2, stem=[(21, 17), (22, 13), (21, 8)], leaf=[(22, 8, 3.2, 2.2, 0.2), (24, 11, 2.8, 2.0, -1), (18, 11, 2.8, 2.0, 0.4), (25, 14, 2.0, 1.3, -1)]),
               dict(kind='poplar', behind=1, stem=[(52, 22), (52, 17)], leaf=[(52, 14, 2.4, 3.0, 0.2), (54, 18, 2.4, 2.2, -1), (51, 17, 2.4, 2.2, 0.4), (54, 20, 2.6, 1.6, -0.6)])],
        pine=(39, 20), far=[(0, 30, 28), (28, 64, 27)],
        grass=[(1, 11, 2, -1), (4, 11, 3, 1), (13, 12, 2, 1), (16, 13, 2, 1), (25, 16, 2, 1), (29, 27, 2, 1), (34, 28, 2, -1), (37, 28, 3, 1), (48, 20, 2, -1), (56, 26, 3, 1), (59, 32, 2, 1), (61, 34, 3, 1),
               (5, 12, -5, 0), (6, 12, -3, 0), (18, 18, -6, 0), (19, 18, -3, 0), (38, 28, -3, 0), (44, 21, -5, 0), (45, 21, -2, 0), (53, 24, -7, 0), (54, 28, -3, 0)],
        pool=[(42, 4.4), (47, 3.8), (51, 3.2), (56, 2.6), (60, 2.0)], rubble=[(16, 47, 3, 2), (24, 46, 4, 3), (42, 44, 2, 1), (53, 43, 4, 2), (58, 44, 5, 4)],
        mirror=[(48, 15, 4), (49, 22, 6), (50, 15, 3), (51, 24, 4), (47, 42, 2), (48, 40, 4), (50, 42, 3), (53, 25, 3)],
        foam=[(47, 1, 14, 8.2), (48, 3, 8, 7.0), (46, 18, 6, 7.8), (45, 28, 14, 8.2), (46, 30, 9, 7.2), (47, 34, 6, 6.2), (44, 45, 6, 7.8), (49, 8, 5, 5.8), (45, 47, 4, 6.4)],
        slabs=dict(faces=[([(0, 54), (27, 56), (31, 60), (32, 64), (0, 64)], 2.8), ([(0, 51), (6, 51), (7, 52), (16, 52), (17, 54), (24, 55), (25, 57), (14, 58), (0, 57)], 7.2), ([(0, 57), (14, 58), (13, 61), (0, 60)], 4.4),
                          ([(14, 58), (25, 57), (28, 59), (28, 61), (13, 61)], 5.8), ([(0, 60), (13, 61), (28, 61), (29, 64), (0, 64)], 6.8), ([(20, 61), (28, 61), (30, 64), (20, 64)], 4.4),
                          ([(39, 64), (41, 58), (46, 54), (55, 50), (64, 46), (64, 64)], 2.8), ([(43, 56), (47, 53), (48, 51), (55, 50), (56, 48), (64, 46), (64, 53), (55, 55), (46, 58)], 7.2), ([(46, 58), (55, 55), (64, 53), (64, 56), (56, 58), (45, 61)], 4.4),
                          ([(45, 61), (56, 58), (64, 56), (64, 64), (43, 64)], 6.4), ([(43, 64), (45, 61), (50, 60), (49, 64)], 4.4)],
                   cracks=[[(7, 52), (9, 57)], [(18, 61), (21, 64)], [(52, 51), (50, 56)], [(54, 59), (57, 64)]]),
        people=[('lie', 4, 57, False), ('sit', 38, 60, True), ('stand', 58, 55, False)], swim=[(27, 54), (24, 53), (21, 52), (18, 51), (8, 50)],
        swallows=[(11, [(60, 11, 'beat'), (54, 9, 'glide'), (48, 5, 'beat'), (41, 3, 'glide'), (34, 6, 'GLIDE'), (28, 11, 'GLIDE'), (27, 6, 'BEAT'), (22, 3, 'beat')]),
                  (17, [(60, 7, 'beat'), (54, 6, 'glide'), (48, 4, 'beat'), (41, 3, 'GLIDE'), (34, 3, 'beat'), (28, 2, 'beat')])],
    ),
    False: dict(
        sky=[(0, 0.75), (14, 1.25), (25, 1.75), (30, 4.5), (36, 8.0)],
        top=[(0, 18), (7, 19), (8, 21), (9, 24), (10, 28), (16, 29), (18, 30), (25, 31), (27, 34), (28, 37), (33, 38), (38, 36), (39, 34), (40, 31), (46, 32), (53, 33), (54, 37), (57, 38), (58, 42)], coping=[(0, 7), (10, 16), (18, 26), (40, 53)],
        end=62, foot=(50, 47), line=(20, 27), shade=2,
        piers=[(0, 1, 21), (14, 17, 30), (25, 26, 33), (41, 43, 34), (51, 52, 34)],
        stains=[(8, 23, 4, 1), (21, 33, 2, 1), (47, 35, 2, 1), (26, 36, 4, 1), (55, 39, 2, 1), (15, 37, 4, 1), (42, 41, 4, 1)],
        openings=[dict(x=(3, 12), top=[32, 30, 29, 28, 28, 28, 29, 31, 32, 33], sill=40, jamb=2, view='room', sun=2), dict(x=(20, 23), top=[35], sill=42, jamb=1, view='wood', sun=None),
                  dict(x=(30, 39), top=[0], sill=41, jamb=0, view='sky', sun=None), dict(x=(45, 49), top=[37, 35, 34, 35, 37], sill=41, jamb=1, view='room', sun=None),
                  dict(x=(55, 57), top=[40], sill=43, jamb=1, view='wood', sun=None)],
        chutes=[dict(rows=[(38, 3, 10), (40, 3, 12), (45, 2, 12), (50, 1, 14)], lip=40, white=0.6, gaps=[(6, 42, 47), (9, 45, 47)], seed=1),
                dict(rows=[(41, 20, 22), (42, 20, 23), (46, 20, 22), (49, 19, 23)], lip=42, white=0.5, gaps=[], seed=2),
                dict(rows=[(40, 31, 38), (41, 30, 39), (45, 30, 40), (49, 28, 41)], lip=41, white=0.56, gaps=[(33, 44, 48), (37, 42, 46)], seed=3),
                dict(rows=[(40, 45, 48), (41, 45, 48), (45, 46, 49), (48, 45, 50)], lip=41, white=0.5, gaps=[(47, 43, 46)], seed=4)],
        trees=[dict(kind='birch', behind=2, stem=[(5, 18), (5, 14), (6, 10), (6, 4)], leaf=[(8, 6, 2.4, 2.2, -0.8), (3, 4, 4.0, 2.6, 0.2), (2, 8, 4.0, 2.8, 0.2), (8, 11, 2.0, 1.8, -0.6)]),
               dict(kind='poplar', behind=1, stir=False, stem=[(15, 29), (15, 28)], leaf=[(15, 27, 2.0, 2.0, 0.0), (17, 28, 2.4, 1.6, -0.8)]),
               dict(kind='poplar', behind=1, stem=[(60, 42), (60, 34)], leaf=[(60, 31, 2.6, 3.4, 0.2), (62, 36, 2.6, 2.6, -1), (58, 36, 2.6, 2.4, 0.4), (61, 39, 3.4, 2.0, -0.6)])],
        pine=(45, 31), far=[(0, 30, 36), (28, 64, 35)],
        grass=[(1, 17, 2, -1), (12, 27, 2, 1), (19, 29, 2, 1), (25, 30, 2, 1), (29, 36, 2, 1), (34, 37, 2, -1), (37, 37, 2, 1), (43, 30, 2, -1), (57, 37, 2, 1),
               (4, 18, -5, 0), (5, 18, -3, 0), (18, 30, -5, 0), (19, 31, -3, 0), (38, 37, -3, 0), (44, 31, -4, 0), (53, 35, -5, 0), (54, 38, -2, 0)],
        pool=[(46, 4.4), (51, 3.8), (54, 3.2), (58, 2.6), (61, 2.0)], rubble=[(16, 51, 3, 2), (24, 50, 4, 2), (42, 49, 2, 1), (53, 48, 4, 2), (58, 49, 5, 3)],
        mirror=[(52, 16, 4), (53, 23, 6), (55, 24, 4), (52, 42, 2), (53, 40, 4), (55, 42, 2)],
        foam=[(51, 1, 14, 8.2), (52, 3, 8, 7.0), (50, 18, 6, 7.8), (50, 28, 14, 8.2), (51, 30, 9, 7.2), (49, 45, 6, 7.8), (53, 8, 5, 5.8), (50, 47, 4, 6.4)],
        slabs=dict(faces=[([(0, 57), (24, 59), (29, 62), (30, 64), (0, 64)], 2.8), ([(0, 55), (6, 55), (7, 56), (16, 56), (17, 57), (23, 58), (25, 60), (14, 61), (0, 60)], 7.2), ([(0, 60), (14, 61), (13, 64), (0, 63)], 4.4),
                          ([(14, 61), (25, 60), (28, 62), (28, 64), (13, 64)], 5.8),
                          ([(39, 64), (42, 59), (47, 56), (55, 53), (64, 50), (64, 64)], 2.8), ([(43, 60), (47, 56), (48, 55), (55, 54), (56, 52), (64, 50), (64, 57), (55, 59), (46, 62)], 7.2), ([(46, 62), (55, 59), (64, 57), (64, 60), (56, 62), (45, 64)], 4.4),
                          ([(45, 65), (56, 62), (64, 60), (64, 64)], 6.4)],
                   cracks=[[(7, 56), (9, 60)], [(52, 55), (50, 60)]]),
        people=[('lie', 4, 60, False), ('sit', 38, 62, True), ('stand', 58, 59, False)], swim=[(27, 58), (25, 57), (23, 56), (20, 55), (8, 54)],
        swallows=[(11, [(60, 6, 'beat'), (55, 8, 'glide'), (55, 14, 'GLIDE'), (57, 19, 'BEAT')]), (18, [(61, 17, 'beat'), (55, 13, 'glide'), (55, 8, 'beat'), (57, 3, 'GLIDE'), (62, 0, 'BEAT')])],
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'mb_pinawa_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    swallows(T, P['swallows'], p)
    for a, b, row in P['far']:
        top = row + np.round(3.0 * (vn(XX, 0 * XX, 5.0, 3) - 0.5) + 1.2 * (vn(XX, 0 * XX, 2.0, 4) - 0.5))
        on = (XX >= a) & (XX < b) & (YY >= top)
        T.put(on, 'mb_aspen', whole(3.6 + 1.6 * (YY - top < 2) - 1.2 * (YY - top > 5) + 1.4 * (vn(XX, YY, 2.4, 6) - 0.5), 1))
    water = np.full((N, N), P['pool'][0][1])
    for row, step in P['pool'][1:]:
        water = np.where(YY >= row + 2 * (vn(XX / 6.0, YY, 1.0, 2) > 0.55), step, water)
    T.put(YY >= P['pool'][0][0], WATER, water)
    still = np.zeros((N, N), bool) if art else (XX >= 10) & (XX <= 54) & (YY < 29)                   # beside the clock
    for t in P['trees']:
        tree(T, t, p, still)
    leaf = np.pad(T.name == T.index(LEAFY), 1).astype(int)
    T.put((T.name == T.index('mb_pinawa_sky')) & (leaf[:-2, 1:-1] + leaf[2:, 1:-1] + leaf[1:-1, :-2] + leaf[1:-1, 2:] > 3), LEAFY, 4.0)         # no pinholes in a crown
    x, y = P['pine']
    T.sprite(PINE, x, y, inks('mb_spruce', u=('mb_wood', 2.6)))
    wall(T, P)
    for o in P['openings']:
        if o['view'] != 'sky':
            opening(T, o)
    for c in P['chutes']:
        chute(T, c, p)
    grass(T, P['grass'], p)
    mirrored(T, P['mirror'])
    foam(T, P['foam'], p)
    rubble(T, P['rubble'])
    granite(T, P['slabs'])
    uncross(T)
    swimmer(T, P['swim'], p)
    for pose, a, b, flip in P['people']:
        T.sprite(BODY[pose], a, b, LOOK[pose], flip=flip)
    return T


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for p in range(BEATS):
            im = np.zeros((N, N, 3))
            scene(art, p).lay(im)
            poses[p] = np.clip(im, 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'summer': [(y, pk.shade('mb_pinawa_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
