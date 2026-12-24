"""Alexandra Falls: a wide tea-brown river drops over a limestone lip into a deep gorge, a rainbow in its mist, people at a lookout rail. Northwest Territories series.

The picture: a clear afternoon early in September, the sun behind us and to the left. The Hay River comes in level from the right, brown as tea where it is shallow and blue where it holds the sky, and goes over one long clean lip in a single unbroken curtain,
golden at the brink and white below, about 32 m down into a round gorge with sheer walls of level limestone. A rainbow stands in the mist. At our feet is the near rim: bare rock, a plain wooden rail and three visitors.

Scale, from one raised camera: at the rail a metre is 7 px, so the woman is 12 px, the man 13, the child 10 and the rail 8 px high (1.1 m) with a post every 9 px. The curtain is 32 m high: 22 px at its near end and 13 at its far end on the face, so 10 and 17 times
farther off than the rail; 32 and 19 px in the art, which stands nearer to it.

The story, one a loop: streaks slide to the lip and the water falls 2 px a pose in a 16-row repeat; the mist sinks a little and swells again, and the rainbow pales and clears with it; the woman in red lowers her pointing arm and later lifts it again; the man
lifts the child's hand in a wave; three gold leaves drop from the aspens.

The face: plain sky for the clock and date; the far trees start at row 25, the lip at row 31, and nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'alexandra-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Alexandra Falls", "category": "nature",
        "description": "The wide brown Hay River drops over a limestone lip into a deep gorge, a rainbow in its mist, gold aspens on the rim and visitors at the lookout rail. #waterfall #northwestterritories #pixelart"}
# the series' dark pair, for pale skies: a clock in deep indigo and a date in tundra crimson
TEXT = ('#101C54', '#680C34')

# The series' ramps used here, copied from its opener (virginia_falls_nahanni.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # spray of a great fall: gorge blue (0-1), blue lilac (2-4), silver (5-6), cream (7-8), white gold (9-10)
    'nt_spray': pk.make_ramp(['#4A6CA0', '#7E9CCA', '#B2C8E2', '#DCE6EC', '#FDF3DE', '#FFFDF0']),
    # cold clear river: ink blue (0-1), deep blue green (2-3), river blue (4-5), clear pale blue (6-7), shine (8-10)
    'nt_river': pk.make_ramp(['#0A2A50', '#105274', '#2484A0', '#5EB2C0', '#B2DCDC', '#FCF6DC']),
    # falling water: gorge blue (0-1), blue (2-3), glass blue (4-5), pale blue (6-7), white (8), sunlit white (9-10)
    'nt_fall': pk.make_ramp(['#1E4C84', '#4484BC', '#82B6DC', '#BEDCEE', '#EFF6F4', '#FFFDEE']),
    # layered limestone: blue violet (0-1), slate brown (2-3), grey brown (4-5), buff (6-7), sunlit cream (8-10)
    'nt_limestone': pk.make_ramp(['#262C52', '#4C4C6C', '#807276', '#B49A80', '#E2C698', '#FFEEC6']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # moss, willow, low bushes still green: ink teal (0-1), deep green (2-3), moss (4-5), yellow green (6-7), pale (8-10)
    'nt_moss': pk.make_ramp(['#12304A', '#20524A', '#48783E', '#8CA046', '#CEC868', '#F8F0B2']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # birch bark: slate marks (0-1), blue shade (2-4), pearl (5-6), birch white (7-8), sunlit (9-10)
    'nt_birch': pk.make_ramp(['#2A2E54', '#667AA4', '#A4B4D0', '#DCDEE0', '#FFF4DC', '#FFFFF2']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'nt_grey_hair': pk.make_ramp(['#3A405E', '#666E88', '#969EB0', '#C4C8D2', '#E6E8E8', '#FFFEF6']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nt_violet_cloth': pk.make_ramp(['#221856', '#4C3286', '#8058B4', '#B492D8', '#E2CAEE', '#FFF6FA']),
    # tea-brown water, thin over the lip: plum umber (0-1), dark tea (2-3), amber tea (4-5), honey (6-7), cream (8-10)
    'nt_alexandra_tea': pk.make_ramp(['#30243E', '#5E4038', '#9A663A', '#D49C50', '#F2D294', '#FFF8E6']),
    # the pool in the gorge: violet ink (0-1), deep slate (2-3), slate blue (4-5), pale (6-7), foam (8-10)
    'nt_alexandra_pool': pk.make_ramp(['#1E2248', '#33406C', '#56709C', '#8CA8C8', '#C8D8E6', '#FBF8EC']),
})
FINE = ('nt_day',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def veil(im, much, tone, ramp='nt_spray', levels=10):
    """Lay a soft veil over the painted picture: how much of it shows (0 to 1, in tenths) and its step at each pixel."""
    a = whole(np.clip(much, 0, 0.9), levels)[..., None]
    return im * (1 - a) + colours(ramp, whole(tone, 1)) * a


def leaves(T, clumps, light=0.0, ramp='nt_gold_leaf', seed=9, steps=(7.8, 6.2, 4.2, 2.4)):
    """Birch and aspen leaves in September: hand-laid ragged clumps (column, row, half width, half height), far ones first, each pale gold toward the sun on the left, amber and russet below, with notches in its edge. ramp: nt_gold_shade for trees in shade."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        n = vn(XX, YY, 1.5, seed + k)
        own = 0.75 * u + 0.6 * v + 1.0 * (n - 0.5)
        T.put(u * u + v * v + 0.9 * (n - 0.5) < 0.95, ramp, np.select([own < -0.45, own < 0.10, own < 0.6], steps[:3], steps[3]) + light)


def shrubs(T, clumps, ramp='nt_crimson', light=0.0, seed=15):
    """Low bushes: hand-laid ragged domes (column, foot row, half width, height), lit on the upper left."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.4, seed + k)
        own = 0.7 * u - 0.7 * v + 0.9 * (n - 0.5)
        T.put((u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= y), ramp, np.select([own < -0.5, own < 0.1], [6.4, 4.6], 2.6) + light)
def cyc(p, shift=0.0):
    """One slow swing a loop, -1 to 1, highest at pose `shift`."""
    return math.cos(2 * math.pi * (p - shift) / BEATS)


# ---- the far rim and the river

def forest(T, line, trees, seed=4):
    """The woods on the far rim, standing on the hand-laid line (column, row): a dark belt with a ragged top, then hand-laid trees (column, height, kind), kind 's' a narrow spruce widening downward, 'a' a rounded gold aspen and 'o' a smaller one in shade."""
    foot = np.floor(curve(line, XX) + 0.5)
    tall = 2.4 + 1.8 * (vn(XX, 0 * XX, 2.2, seed) > 0.45)
    T.put((YY <= foot) & (YY > foot - tall), 'nt_spruce', whole(2.2 + 0.9 * (vn(XX, YY, 1.7, seed) > 0.6), 2))
    for x, high, kind in trees:
        y0 = int(foot[0, x]) - (1 if kind != 's' else 0)
        for j in range(high):
            y = y0 - high + 1 + j
            if kind == 's':
                half = min(2, (j + 1) // 2) - (j > 3 and (j + x) % 3 == 2)
                for c in range(-half, half + 1):
                    T.dot(x + c, y, 'nt_spruce', 4.0 if c < 0 else 2.6 if c == 0 else 1.6)
            else:
                half = 1 if j in (0, high - 1) else 2
                for c in range(-half + (j == 0), half + 1):
                    s = 7.0 - 1.4 * (c > 0) - 1.0 * (j > high // 2) - 0.7 * ((c + j) % 3 == 0)
                    T.dot(x + c, y, 'nt_gold_leaf', s - (1.6 if kind == 'o' else 0))


def ring(x, y):
    """Noise in long level pieces, 0 to 1, each row its own, repeating every 32 columns, so that it can slide one repeat a loop."""
    f = np.mod(x, 32) / 4.0
    i, t = np.floor(f), f - np.floor(f)
    a, b = _hash(i, y, 17), _hash(np.mod(i + 1, 8), y, 17)
    return a + (b - a) * t * t * (3 - 2 * t)


def river(T, P, p):
    """The river above the lip, a level sheet seen from above: it opens toward the right from nothing at the lip's far end. Brown as tea, and blue where long level pieces of sky lie on it, sliding toward the lip 1 px a pose; there is less of it toward the brink."""
    top, lip = np.floor(curve(P['bank'], XX) + 0.5), np.floor(curve(P['lip'], XX) + 0.5)
    on = (YY > top) & (YY < lip) & (XX >= P['lip'][0][0])
    q = lip - YY                                            # rows above the brink
    n = ring(XX + p + 13.0 * YY, YY) - 0.5
    T.put(on, 'nt_alexandra_tea', whole(np.interp(q, [1, 3, 6], [2.8, 3.0, 2.6]) + 1.3 * (n > 0.22) - 0.8 * (n < -0.28), 2))
    sky_ = np.interp(q, [1, 3, 5, 8], [-0.42, -0.06, 0.12, 0.26])       # how much of each row holds the sky: little at the brink, more of it far off
    T.put(on & (n < sky_), 'nt_day', whole(np.interp(q, [1, 5, 9], [0.0, 0.5, 1.2]) + 0.9 * (n < sky_ - 0.28), 4))
    T.put(on & (YY == top + 1), 'nt_spruce', whole(2.0 + 1.2 * (n > 0), 2))    # the far bank's dark image


def wall(T, P):
    """The gorge's far wall, round the bowl: a sheer face between two hand-laid lines, in level beds of unlike thickness that follow its brink, grey and buff by turns, stepped a little at each joint, with a few dark seeps and the cool shade of the near rim creeping up from its foot."""
    top, foot = curve(P['brink'], XX), curve(P['foot'], XX)
    v = (YY - top) / (foot - top)
    on = (YY >= np.floor(top + 0.5)) & (YY < foot + 2) & (XX < P['lip'][0][0] + 3)
    T.put(on, 'nt_limestone', 5.0)
    for k, (a, b, step) in enumerate(P['beds']):
        T.put(on & (v >= a) & (v < b), 'nt_limestone', step)
        cut = vn(XX, 0 * XX + 9.0 * k, 3.4, 21 + k)
        T.step = np.where(on & (v >= a) & (v < b), T.step - 0.7 * (cut > 0.66) * (k % 2 == 0), T.step)
    for x, a, b in P['seeps']:
        T.step = np.where(on & (XX == x) & (v > a) & (v < b), T.step - 1.6, T.step)
    T.step = np.where(on, T.step - 1.6 * (v > 0.62 + 0.10 * (vn(XX, 0 * XX, 3.0, 8) - 0.5)), T.step)


def pool(T, P, p):
    """The water in the gorge, deep slate blue under the mist, with level streaks of foam that drift a pixel or two and back."""
    foot = curve(P['foot'], XX)
    on = YY >= np.floor(foot + 0.5)
    n = vn(XX / 7.0 + 0.25 * cyc(p), YY * 1.0, 1.0, 5)
    q = YY - foot
    T.put(on, 'nt_alexandra_pool', whole(np.clip(3.8 - 0.12 * q, 1.9, 3.8) + 2.0 * (n > 0.72) - 0.8 * (n < 0.26), 2))


# ---- the curtain

def strands(x0, x1):
    """The curtain's upright strands, one entry a column of the lip: 1 px wide and now and then 2 at the far end, up to 3 near us. Each is tea (0), cream (1), white (2) or a narrow blue hollow (3), with its own share of the way down and its own tone; no two neighbours are the same."""
    kind, far, own = np.zeros(N, int), np.zeros(N), np.zeros(N)
    x, k, last = x0, 0, -1
    while x <= x1:
        a, b, c, d = (float(_hash(float(k), float(q), 28)) for q in range(4))
        what = (0, 2, 1, 2, 0, 2, 1, 2, 2, 3, 0, 1)[int(a * 12)]
        if what == last:
            what = {0: 2, 1: 2, 2: 1, 3: 2}[what]
        wide = 1 if what == 3 else 1 + int(b * (1.3 + 1.3 * (x - x0) / (x1 - x0)))
        kind[x:x + wide], far[x:x + wide], own[x:x + wide] = what, 0.55 + 0.45 * c, d - 0.5
        x, k, last = x + wide, k + 1, what
    return kind, far, own


def curtain(T, P, p):
    """The fall: one unbroken sheet hung from the lip, thrown a little to the left as it drops. Along the whole lip the first two to four rows are tea-gold; below them the sheet parts into thin upright strands, tea, cream and white side by side, which keep their colour most of the
    way down, pale slowly and are lost in the mist. A paler length slides down every thread, 2 px a pose in a 16-row repeat, which closes in 32 poses."""
    x0, x1 = P['lip'][0][0], P['lip'][-1][0]
    lip, foot = curve(P['lip'], XX), curve(P['drop'], XX)
    t = np.clip((YY - lip) / (foot - lip), 0, 1)
    src = XX + P['throw'] * np.sqrt(t)                      # the column of the lip this water came from
    lip, foot = np.floor(curve(P['lip'], src) + 0.5), curve(P['drop'], src)
    t = (YY - lip) / (foot - lip)
    on = (src >= x0) & (src <= x1) & (YY >= lip) & (YY < foot + 3)
    i = np.clip(np.floor(src), x0, x1).astype(int)
    kind, far, own = (q[i] for q in strands(x0, x1))
    h = _hash(i, 0 * i + 2.0, 3)
    at = np.mod(YY - 2 * p + np.floor(16 * h), 16)
    run = 0.6 * (at < 6) - 1.0 * (at > 11)
    u = np.clip(t / far, 0, 1)
    white = np.select([kind == 3, kind == 2], [6.7, 9.2], 7.9) + 0.6 * own + 0.8 * (h - 0.5) + run + P['dim'] - 0.6 * np.clip(t - 0.5, 0, 1)
    T.put(on, 'nt_fall', whole(white, 2))
    T.put(on & (kind == 0) & (t < far), 'nt_alexandra_tea', whole(np.minimum(5.6 + 3.8 * u ** 0.8 + 0.7 * own + 0.5 * (h - 0.5) + 0.7 * run, 9), 2))
    T.put(on & (kind == 1) & (t < 0.62 * far), 'nt_alexandra_tea', whole(np.minimum(7.5 + 1.9 * u + 0.5 * own + 0.6 * run, 9), 2))
    deep = YY - lip
    T.put(on & (deep < 2 + np.floor(2.99 * h)), 'nt_alexandra_tea', whole(5.0 + 0.7 * deep + 0.8 * own + 0.5 * run, 2))     # the gold brink, unevenly deep
    T.put(on & (deep == 0), 'nt_alexandra_tea', whole(6.9 + 0.8 * (own > 0.0), 2))      # the brink: honey, with a paler glint where the water is thin
    T.put(on & (deep == 0) & (vn(src, 0 * src, 4.0, 4) > 0.50), 'nt_alexandra_tea', 7.5)


# ---- mist and rainbow

def mist_at(P, p):
    """How thick the mist stands at each pixel, 0 to 1, and its tone: hand-laid banks (column, row, half width, half height, thickness, swing, pose at its fullest), wider than tall, with ragged edges that breathe once a loop."""
    a = np.zeros((N, N))
    for k, (x, y, w, h, much, swing, when) in enumerate(P['mist']):
        b = cyc(p, when)
        n = vn(XX + 1.5 * cyc(p, when + 8), YY * 1.25 - 1.2 * b, 4.6, 40 + k) - 0.5
        d = np.hypot((XX - x) / w, (YY - y) / (h * (1 + 0.5 * swing * b))) + 0.55 * n
        a = 1 - (1 - a) * (1 - much * (1 + swing * b) * np.clip(1.25 - d, 0, 1) ** 1.1)
    return a, 0.6 + 3.9 * a + 0.8 * (vn(XX + 1.5 * cyc(p), YY * 1.4, 5.0, 47) > 0.56) + 0.5 * P['dim']

BANDS = ('#A596E4', '#8CC0E6', '#A6DCB4', '#FAE8A0', '#FAB4A0')


def bow(im, thick, B, p):
    """The rainbow: five soft bands from violet inside to rose outside, standing in the mist and broken where it thins: (column and row of its centre, radius, first and last angle, strength)."""
    x, y, r, a0, a1, strong = B
    d = np.hypot(XX - x, YY - y) - r
    ang = np.degrees(np.arctan2(y - YY, XX - x))
    ends = np.clip(np.minimum(ang - a0, a1 - ang) / 34.0, 0, 1)
    hold = np.clip(0.45 + 1.1 * thick, 0, 1) * (1 - 0.40 * (vn(XX, YY, 5.0, 77) < 0.30))
    much = strong * (0.90 + 0.10 * cyc(p, 1)) * ends * hold
    for i, c in enumerate(BANDS):
        a = whole(much * (np.abs(d - i) < 0.5), 16)[..., None]
        im = im * (1 - a) + np.array(rgb(c), float) * a
    return im


# ---- the near rim

def rim_rock(T, P):
    """The rock of the lookout, its upper edge one gently sloping line, lit on top, with two or three broken beds; and the buttress on the right that the curtain's near end falls behind."""
    on = poly(P['buttress'], np.round(1.2 * (_hash(0 * XX, YY // 2, 6) - 0.5)))
    T.put(on, 'nt_limestone', 3.0)
    for f, step in P['buttress_faces']:
        T.put(on & poly(f), 'nt_limestone', step)
    for y, a, b in P['buttress_beds']:
        for x in range(a, b + 1):
            if on[y, x]:
                T.dot(x, y, 'nt_limestone', 7.4)
                T.dot(x, y + 1, 'nt_limestone', 2.0)
    edge = np.floor(np.interp(XX, *zip(*P['ledge'])) + 0.5)
    n = vn(XX, YY * 2.0, 3.4, 12)
    T.put(YY >= edge, 'nt_limestone', whole(4.4 - 0.9 * (n < 0.35) + 0.8 * (n > 0.7), 2))
    T.put(YY == edge, 'nt_limestone', whole(6.8 - 0.9 * (vn(XX, 0 * XX, 3.0, 3) > 0.6), 2))


def rail(T, P):
    """The lookout's wooden rail: posts 2 px wide, plumb, one every 9 px, standing on the rock; a level top board on one row with its shaded underside, and one thinner board half way down on the far side of the posts."""
    top, x0, x1, first = P['rail']
    foot = np.floor(np.interp(np.arange(N), *zip(*P['ledge'])) + 0.5).astype(int)
    for x in range(x0, x1 + 1):
        T.dot(x, top + 4, 'nt_board', 2.8)
    for x in range(first, x1 + 1, 9):
        for y in range(top, foot[x] + 1):
            T.dot(x, y, 'nt_board', 7.0)
            T.dot(x + 1, y, 'nt_board', 3.4)
    for x in range(x0, x1 + 1):
        T.dot(x, top, 'nt_board', 7.4)
        T.dot(x, top + 1, 'nt_board', 4.0)


def aspens(T, P):
    """The near aspens: pale trunks, 1 or 2 px wide and plumb, with short dark marks on their shaded side, then hand-laid ragged clumps of gold with trunk showing between them."""
    for x, top, foot, wide, marks in P['trunks']:
        for y in range(top, foot + 1):
            for c in range(wide):
                T.dot(x + c, y, 'nt_birch', 7.6 if c < max(1, wide - 1) else 4.0)
        for y in marks:
            T.dot(x + wide - 1, y, 'nt_birch', 0.8)
    leaves(T, P['leaves'], seed=30, light=P['leaf_light'])


def near_spruce(T, x, top, foot, wide, seed=3):
    """A northern spruce beside the aspens, dark against the gold: drooping boughs, each longer toward its lower edge and then cut back, the two sides out of step and of unlike depth, with a lit tip on the sunny side."""
    for side, deep, start in ((-1, 5, seed), (1, 6, seed + 3)):
        for y in range(top, foot + 1):
            u = (y - top) / max(foot - top, 1)
            in_bough = (y - top + start) % deep
            long = 0.72 + 0.40 * float(_hash(float((y - top + start) // deep), float(side), seed))
            reach = int(wide * min(1.0, 0.06 + 2.2 * u) * long * (0.42 + 0.58 * in_bough / (deep - 1)) + 0.5)
            for c in range(reach + 1):
                tip = c >= reach - 1 and in_bough >= deep - 2
                T.dot(x + side * c, y, 'nt_spruce', (2.0 + 2.2 * tip if side < 0 else 1.2 + 1.2 * tip) - 0.8 * (in_bough == 0))


# ---- the visitors, 12 px to an adult (1.7 m), 13 to the tall man, 10 px to the child (1.3 m)

# An arm keeps its length in every pose, from the shoulder over the elbow to the middle of the hand: 5.2 to 6.2 px on the two grown-ups, 3.3 on the child.
WOMAN = {       # seen from her left side and a little behind
    'point': ['......hhh.', '.ss...shhh', '..scC.sshh', '....CC.zhh', '.....CCChd', '......CCCd', '......CCCd', '......CCCd', '......ttq.', '......ttq.', '......ttq.', '......u.u.'],
    'half': ['......hhh.', '......shhh', '......sshh', '.......zhh', '..s...CChd', '..sc.CCCCd', '....CCcCCd', '......CCCd', '......ttq.', '......ttq.', '......ttq.', '......u.u.'],
    'rest': ['......hhh.', '......shhh', '......sshh', '.......zhh', '......CChd', '.....CCCCd', '.....CcCCd', '.....CcCCd', '.....Cttq.', '....ssttq.', '......ttq.', '......u.u.'],
}
MAN = {         # from behind, his head turned toward the child; his hand holds hers, in the wave with the elbow down
    'rest': ['..hhh.', '.hhhh.', '.hhss.', '..hs..', '.CCcd.', 'CCCcdd', 'C.Ccdd', 'C.Ccdd', 'c.Ccdd', 'sstq.s', '..tq.s', '..tq..', '..uu..'],
    'wave': ['..hhh.', '.hhhh.', '.hhss.', '..hs..', '.CCcds', 'CCCcdc', 'C.Ccdc', 'C.Ccdd', 'c.Ccd.', 'sstq..', '..tq..', '..tq..', '..uu..'],
}
CHILD = {       # in a knitted hat, looking up to the left at the fall
    'rest': ['.kkl.', '.kkl.', '.ssh.', '.ssh.', '.CCd.', 'CCCdd', 'CdCdd', 'sttqs', '.t.q.', '.u.u.'],
    'wave': ['.kkl.', 'skkl.', 'Cssh.', 'Cssh.', '.CCd.', '.CCdd', '.CCdd', '.ttqs', '.t.q.', '.u.u.'],
}
INK = dict(
    woman=dict(h=('nt_hair', 1.4), s=('nt_skin', 6.6), z=('nt_skin', 5.0), C=('nt_red_cloth', 5.4), c=('nt_red_cloth', 4.0), d=('nt_red_cloth', 2.8), t=('nt_blue_cloth', 2.4), q=('nt_blue_cloth', 1.4), u=('nt_iron', 1.6)),
    man=dict(h=('nt_hair', 0.6), s=('nt_skin', 4.0), z=('nt_skin', 2.8), C=('nt_blue_cloth', 5.6), c=('nt_blue_cloth', 4.4), d=('nt_blue_cloth', 3.2), t=('nt_iron', 3.6), q=('nt_iron', 2.4), u=('nt_iron', 1.2)),
    child=dict(h=('nt_hair', 1.6), k=('nt_violet_cloth', 5.4), l=('nt_violet_cloth', 3.6), s=('nt_skin', 5.6), z=('nt_skin', 4.2), C=('nt_yellow_cloth', 6.6), d=('nt_yellow_cloth', 4.4), t=('nt_blue_cloth', 2.8), q=('nt_blue_cloth', 1.8), u=('nt_iron', 1.4)),
)


def visitors(T, P, p):
    """Who does what, pose by pose: she points as the loop begins and ends; in the middle of the loop the man lifts the child's hand in a wave."""
    her = 'point' if p < 7 or p >= 27 else 'half' if p in (7, 8, 25, 26) else 'rest'
    up = 'wave' if 14 <= p < 17 or 19 <= p < 22 else 'rest'
    foot = P['stand']
    T.sprite(WOMAN[her], P['woman'], foot, INK['woman'])
    T.sprite(MAN[up], P['man'], foot, INK['man'])
    T.sprite(CHILD[up], P['man'] + 6, foot, INK['child'])

def falling_leaves(T, P, p):
    """Three gold leaves from the aspens, each swaying as it drops into the gorge."""
    for k, (start, x, y, dy, long) in enumerate(P['falling']):
        i = p - start
        if 0 <= i < long:
            T.dot(x - 0.9 * i + 1.3 * math.sin(0.9 * i + k), y + dy * i, 'nt_gold_leaf', 6.4 if (i + k) % 2 else 5.0)


PLAN = {
    False: dict(
        sky=[(0, 0.25), (4, 1.5), (24, 1.5), (29, 2.25)],
        bank=((0, 30), (64, 30)),
        trees=((2, 6, 's'), (6, 4, 'a'), (10, 6, 's'), (13, 4, 'a'), (17, 4, 'o'), (20, 5, 's'), (24, 4, 's'), (28, 4, 'a'), (33, 5, 's'), (36, 5, 's'), (40, 4, 'a'), (45, 4, 'o'), (48, 6, 's'), (52, 5, 'a'), (56, 7, 's')),
        lip=((17, 31), (26, 32), (36, 34), (46, 37.4), (58, 42.5)),
        drop=((17, 44), (26, 47), (36, 51.5), (46, 57), (58, 65)), throw=2.6, dim=-2.9,
        brink=((-1, 31), (20, 31)), foot=((-1, 49), (8, 45.6), (18, 44), (30, 45), (64, 47)),
        beds=((-0.1, 0.10, 7.8), (0.10, 0.20, 5.0), (0.20, 0.42, 6.4), (0.42, 0.50, 4.4), (0.50, 0.72, 5.8), (0.72, 0.80, 4.4), (0.80, 1.3, 5.4)), seeps=((11, 0.25, 0.9),),
        mist=((20, 45, 11, 4, 0.7, 0.18, 0), (29, 49, 12, 5, 0.75, 0.16, 3), (41, 54, 13, 6, 0.8, 0.14, 6), (53, 60, 10, 7, 0.75, 0.12, 8), (14, 46, 14, 8, 0.45, 0.25, 0)),
        bow=(27, 61, 19, 64, 180, 0.95),
        buttress=((58, 40), (60, 38), (64, 37), (64, 64), (58, 64), (57, 54), (58.5, 47)), buttress_faces=((((58, 40), (60, 38), (61.5, 45), (60, 54), (61, 64), (57, 64), (57, 54), (58.5, 47)), 5.4),), buttress_beds=((44, 58, 62), (49, 59, 63), (55, 57, 61)),
        ledge=((0, 61), (40, 61), (64, 60)), rail=(54, 0, 56, 3), stand=62, man=25, woman=40,
        spruces=((59, 3, 61, 5, 4), (0, 11, 61, 7, 5)), trunks=((57, 14, 61, 2, (20, 25, 30, 38, 42, 47, 53)), (62, 4, 61, 2, (12, 20, 29, 37, 46, 54))),
        leaves=((61, 4, 5, 3.4), (57, 9, 4, 2.8), (63, 12, 4, 3), (58, 17, 5, 3), (63, 22, 3.4, 2.4), (57, 26, 4, 2.6), (62, 31, 3, 2.2), (57, 35, 3, 2), (60, 43, 3, 2), (56, 49, 2.6, 1.8)), leaf_light=-1.0,
        shrubs=((62, 62, 5, 5), (54, 63, 4, 3), (1, 63, 4, 3)),
        falling=((3, 56, 38, 1.6, 12), (12, 53, 37, 1.5, 13), (20, 57, 36, 1.7, 11)),
    ),
    True: dict(
        sky=[(0, 0.0), (6, 0.5), (12, 1.25), (18, 2.5)],
        bank=((0, 17), (64, 17)),
        trees=((1, 8, 's'), (5, 5, 'a'), (9, 8, 's'), (13, 6, 'a'), (17, 5, 'o'), (21, 8, 's'), (24, 7, 's'), (28, 6, 'a'), (33, 5, 'a'), (37, 9, 's'), (41, 5, 'o'), (45, 6, 'a'), (49, 8, 's'), (53, 6, 'a'), (57, 9, 's')),
        lip=((11, 18), (22, 20), (34, 23.2), (46, 27), (57, 31.5)),
        drop=((11, 37), (22, 41), (34, 47.5), (46, 55), (57, 64)), throw=3.4, dim=-2.9,
        brink=((-1, 18), (14, 18)), foot=((-1, 42), (6, 39), (12, 37), (30, 38), (64, 42)),
        beds=((-0.1, 0.08, 7.8), (0.08, 0.16, 5.0), (0.16, 0.36, 6.4), (0.36, 0.42, 4.2), (0.42, 0.62, 5.8), (0.62, 0.68, 4.4), (0.68, 0.84, 5.6), (0.84, 1.3, 4.6)), seeps=((7, 0.25, 0.9),),
        mist=((14, 38, 11, 5, 0.7, 0.18, 0), (25, 43, 13, 6, 0.75, 0.16, 3), (39, 50, 14, 7, 0.8, 0.14, 6), (52, 58, 10, 8, 0.75, 0.12, 8), (12, 41, 15, 10, 0.45, 0.25, 0)),
        bow=(29, 59, 23, 64, 180, 0.95),
        buttress=((57, 31), (59, 29), (64, 28), (64, 64), (57, 64), (56, 52), (57.5, 42)), buttress_faces=((((57, 31), (59, 29), (61, 38), (59, 50), (60, 64), (56, 64), (56, 52), (57.5, 42)), 5.4),), buttress_beds=((35, 57, 62), (41, 58, 63), (48, 56, 61), (55, 57, 60)),
        ledge=((0, 61), (40, 61), (64, 60)), rail=(54, 0, 56, 3), stand=62, man=25, woman=40,
        spruces=((59, -6, 61, 5, 4), (0, 12, 61, 7, 5)), trunks=((56, 8, 61, 2, (12, 17, 25, 31, 37, 42, 48, 54)), (61, 0, 61, 2, (9, 18, 25, 33, 43, 52))),
        leaves=((60, 1, 6, 3.6), (55, 5, 4, 2.8), (62, 9, 4, 3), (57, 13, 5, 3), (62, 18, 3.4, 2.4), (56, 21, 4, 2.6), (62, 27, 3, 2.2), (57, 30, 3, 2), (60, 39, 3, 2), (55, 46, 2.6, 1.8)), leaf_light=-1.0,
        shrubs=((62, 62, 5, 5), (54, 63, 4, 3), (1, 63, 4, 3)),
        falling=((3, 55, 33, 1.8, 13), (12, 52, 31, 1.7, 14), (20, 56, 32, 1.9, 11)),
    ),
}


def scene(art, p=0, without=()):
    """One pose as a picture. without: parts to leave out, for looking at one alone."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    wall(T, P)
    uncross(T)
    forest(T, P['bank'], P['trees'])
    river(T, P, p)
    pool(T, P, p)
    curtain(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    thick, tone = mist_at(P, p)
    thick = thick * (YY > curve(P['lip'], XX) + 3)
    im = veil(im, thick, tone)
    im = bow(im, thick, P['bow'], p)
    F = Tones()
    falling_leaves(F, P, p)
    rim_rock(F, P)
    for s in P['spruces']:
        near_spruce(F, *s)
    aspens(F, P)
    rail(F, P)
    shrubs(F, P['shrubs'])
    visitors(F, P, p)
    F.lay(im)
    return im


# The 240 colours the picture was first fitted to, twelve digits each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([[int(c[i:i + 4], 16) for i in (0, 4, 8)] for c in re.findall('.{12}', '0E812B86428210800E80268011803A80488015D51C2A3C2A1680428046801A80498043801E8016802C8022193E8078B3238058803E80287931785A6F2C8050808D802DD5385962FC330E40336C0B34805D809A80354244627145387F491875A53B9541F966F03C9A4E047B2E3EFA52A97FE4426C5673844042804AD3701B45808880DA804688560F759146E04FAC7D16470C5CBD8A4A4A808C80DC804D1B5EDA7DAE4D3D635890F050809180DE80518869EF97BB524A8472BCA852E759B68EBC55809680DF80558A8FDCC37655D86FF89CDE56C970F4852A574759C172AC5A4565F58AFA5A809A80E1805C5363FB9A945CC4760FA2AF5D3D614C80C25E804080388060809E80E38061527FB0928C61BA7C3FA7FB63F970FF936C64AC601775956580A380E480661768E2819566AE8284AE5767EC6ED2A7EA698C9623C34E6A80A880E6806C1E8DEF9A226D3C89B8B4006D804A8038806EC8A036CC4F6EE899B2C7256FBD80F0A3E6704B703D83D87080AC80E88071FC68E076037299AA8AD48973804E80A88073CE9100BAE474806380698074D77966B632752072D07EE0757F9D1CC83675CA7920906B771A9BCFA530798043803A807989A4BDCE9D799576F9863E7B4D9674BEDF7BC9A0F6CAE37C4E71D27A137C801E8044807C80538039807D9A85FC8EFC7F80838098807F808857A22F7FBDAE18D564808AA98AA3B5813083E4C2EA81806E806E8081ECA93BAECB826AA578CECE82C9B62DDC7284E67E37857787ADAC23D2B98970B7BFDCAD8A107C2C8FF98A33BD39D4238AEDA9AFCF308AFB8FEE8F888BB5B747AF748CE17B7677908D48AD5AD4998E47BECAE31290EA857D82E19125B2F9D64393AB8FDCD53C94F4A926C5B19606C60FB3B8961A9A9C94549671B2B6D5D098D7BE7DDCDF991A835891E59A7BB78AD91C9A8066803A809A8086807B809B5ACBEBC3029D70A7D9ABF19EB7926A87279F24D131B81A9F8DAB86B88DA050C92BE577A0F598D0AA95A155BCA3DAE7A22499EBE1E5A231A27B932DA376B190C4ECA3D6AB21E05BA42D96608BB3A42DCF70D143A480B480D080A4B9D899B6BDA4C7C0B2DE5BA4D0D4A8BE49A5E7C88BE138A6806A804880A7808480CF80A88074804080A98195698364AAE5ABF0A3C9AB1FC3A1DCB4AB80BC10D0A1AC75B0FDB046AE05D2A4DDC5AE96B4D2BA57AF41ACCF9458AF806B802B80AF8D8F5696D2AF9CB987C56EAFDCD23CE9D1B1B7CA8AE110B2F4D989D0DEB2F89E52A880B3AC9F718A49B3ECA8D5C960B4809A808080B5CBC100CD77B78081804580B8E8B47BA10AB936D02CE2CEB9C8D338B678BADDB8A3AE65BB6631E63F80BC33C163C50ABD0CBEA4BA4ABDBDDA73DB12BDC9D75CE7FBBE81DC63EE71BE91B3E8C985BECBCD9AD22CBFC5B5299820C00AAEE8B806C063A59C8695C0807A802680C237BCB8A5DAC3EDA7B0AB79C4F1C1C8B3D6C6808E804A80C764DDF6E814C7E5CA41BECEC8699E209CCBC91BCECDAD76C969D4C2C780CA488E486356CA72E271F072CBF1B2488BEECD82BF1EC3EBCF99E2CAE73FD161CC55D18BD1B1BDBF9A6AD2808A802280D2B1B659B556D35FD89ADE58D3A0C8D9A716D4809C805080D483CFA7B6DCD580CC609280D676E96CF166D6803A803C80D69BE125D23DD891A810A168DA80DD63B9F0DAD5BC6686C4DB44E7D5DFDADC3EDD4BC677DC70D444A17DDC7EAA81618DDC8097802480DC80C680A480DD82C470C090DD9EDEF5E198DDF7A6167872DEADDB93AE3BDF76D384D368E1F1C8079595E280F080F280E385B78A729EE415B591AD77E4AEE980D297E517D0ECA903E680A4802780E786D9A6BA6AE7CEAE71A20DE880AC803A80E9E7DD83A990EA17D1A799A8EAA0C47D83CBECE6E230BE90EDACC40CAA17EFDE60944B43F080B1802A80F1FBB3A5A396F2A2D25C94B5F2AFE3FCA407F57CDC90A876F680EE80DD80F6ACD415A715F868E58DBCDBF8C5D9DDB6BEF980BE802C80FA80C6803A80FC80CF804880FE80D6806080')])


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: hold(np.clip(scene(art, p), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]
def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'alexandra')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
