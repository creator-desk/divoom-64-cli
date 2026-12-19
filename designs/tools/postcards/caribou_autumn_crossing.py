"""Autumn Crossing: a line of barren-ground caribou swims a wide blue river in the Northwest Territories, antlers high, between crimson banks, while a wolf stands on a far ridge.

The picture: a clear morning in September, the low sun on the left. Dwarf birch and bearberry have turned crimson, rust and gold on both banks; there are no trees. Low rounded blue hills lie far behind. The line slants from the near bank at the lower right to the far bank at the upper left, large to small, so every head is turned to the sun.

What the animals are like, from public photographs of caribou in the Kobuk and Selawik rivers: the head lies low and level with the chin at the water, the pale neck and a strip of brown back show, the short tail stands up white, and a bull's antlers leave the back of the head, sweep back, then up and forward again.

Scale, measured on the drawing, for a bull of 2.0 m from muzzle to tail: 13 px in the near third of the river (6.5 px to the metre), 11 px in the middle, 8 px by the far shore; standing on the far bank 9 px (4.5 px to the metre). A cow is 11, 9 and 7 px. The wolf, 1.7 m with its tail, is 7 px on the ridge just behind (about 4 px to the metre).

The story, one a loop: the cow on the near bank wades in, the bull behind her comes down and follows; the line swims on; at the far bank the bull shakes the water off in four swings and walks up behind the bushes and out of view, and a cow climbs out after him. The wolf turns its head toward us and back.

How the loop closes: one bull and one cow set out every 48 frames on one timetable (WAY), so at the join each has come exactly to where the one of its own kind before it was. They enter and leave the panel whole. Bulls step on even frames and cows on odd ones, at most a pixel every second frame while they swim. The glints on the water live two loops each and drift with the current.

The face: the same animals on the same timetable; only the land is lower, so that plain sky lies behind the clock and date. The wolf stands at columns 56 to 62, and nothing moves at columns 10 to 54 above row 28.

Copied from the opener (virginia_falls_nahanni.py): the nt_ ramps listed, and the helpers vn, curve, sky and Tones. New here: nt_crossing_water, a bluer river than nt_river, and nt_crossing_hills.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'caribou-autumn-crossing'
FRAMES, SPEED = 48, 200
META = {"title": "Autumn Crossing", "category": "nature",
        "description": "A line of barren-ground caribou swims a wide blue river in the Northwest Territories, antlers high, between banks of crimson dwarf birch, while a wolf stands on a far ridge. #caribou #northwestterritories #pixelart"}
TEXT = ('#101C54', '#680C34')          # the series' dark pair: a clock in deep indigo, a date in tundra crimson

# The series' ramps used here, copied from the opener (virginia_falls_nahanni.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # gravel bar, stones of a clear bed: slate (0-1), blue grey (2-3), grey (4-5), warm grey (6-7), pale stone (8-10)
    'nt_gravel': pk.make_ramp(['#2C3C5A', '#586880', '#8A929C', '#B8B4AC', '#E0D4BE', '#FFF4DA']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # bearberry leaf: wine ink (0-1), deep red (2-3), pure red (4-5), red orange (6-7), pale (8-10)
    'nt_bearberry': pk.make_ramp(['#3A0F3C', '#86163C', '#D42A34', '#F86040', '#FFA67C', '#FFE4C8']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # moss, willow, low bushes still green: ink teal (0-1), deep green (2-3), moss (4-5), yellow green (6-7), pale (8-10)
    'nt_moss': pk.make_ramp(['#12304A', '#20524A', '#48783E', '#8CA046', '#CEC868', '#F8F0B2']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # caribou coat: ink brown (0-1), dark brown (2-3), grey brown (4-5), fawn (6-7), pale neck (8-10)
    'nt_caribou': pk.make_ramp(['#241A36', '#4A3644', '#7A6058', '#AE9278', '#E0CCAC', '#FFF6DE']),
    # antler: umber (0-1), brown (2-3), tan (4-5), horn (6-7), pale (8-10)
    'nt_antler': pk.make_ramp(['#382238', '#6C4440', '#A4744E', '#D2A872', '#F2D8A6', '#FFF4D4']),
    # wolf, goose's back: slate ink (0-1), slate (2-3), grey (4-5), silver fawn (6-7), pale (8-10)
    'nt_wolf': pk.make_ramp(['#1C203C', '#444A62', '#787C88', '#ACA8A2', '#DAD0BE', '#FFF8E6']),
    # this river, wide, cold and clear under a blue sky: ink blue (0-1), deep blue (2-3), clear blue (4-5), sky blue (6-7), shine (8-10)
    'nt_crossing_water': pk.make_ramp(['#0B2858', '#16508E', '#2F7FC0', '#74B4DE', '#BEDDE9', '#FFF6DE']),
    # low rounded hills far off: blue violet (0-1), denim (2-3), haze blue (4-6), pale (8-10)
    'nt_crossing_hills': pk.make_ramp(['#2E3C7C', '#4A66A4', '#6E90C4', '#9CB8DA', '#CCDAE6', '#F6EEDC']),
})

FINE = ('nt_day',)          # ramps laid in quarter steps; the others in half steps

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

def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the animals, all going left, into the sun

# a antler, A its lit side, V the far antler; m muzzle, h head, H the lit face; n the pale neck, N its shade; B the lit back, b the coat, d its shade; t the white tail and rump; l a near leg, L a far one; k hoof
COAT = dict(a=('nt_antler', 1.0), A=('nt_antler', 2.6), V=('nt_antler', 5.4), m=('nt_caribou', 0.6), h=('nt_caribou', 2.4), H=('nt_caribou', 4.6), n=('nt_caribou', 8.8), N=('nt_caribou', 7.2), B=('nt_caribou', 5.6), b=('nt_caribou', 3.6), d=('nt_caribou', 2.4),
            t=('nt_caribou', 9.8), l=('nt_caribou', 2.0), L=('nt_caribou', 4.2), k=('nt_caribou', 0.4))

# Swimming: the last row is the one that cuts the water. Muzzle at column 0.
SWIM = dict(
    bull=[
        ['..V...a......', '...V..a..a...', '.V.V...a.a...', '..VVV...aa...', '....V....a...', '.a..V...aa...', '..aaVaaaa....', '..hhaa.......', 'hHHhhnnBBBB.t', 'mhhhnnNbbbbbt', '..mnnNbbbbbb.'],
        ['..V...a....', '...V..aa...', 'V..V...a...', '.VVV..aa...', 'a..V..a....', '.aaVaaa....', '..hhaa.....', 'hHhnnBBB..t', 'mhhnnNbbbbt', '..mnNbbbbb.'],
        ['...a.a..', '..V.aa..', 'V.V..a..', '.VV..a..', '..Vaaa..', '.hhh....', 'Hhnn.B.t', 'mhnNbbbt', '.mnNbbb.']],
    cow=[
        ['...a.......', '....a.a....', 'V....aa....', '.V...a.....', '..Vaa......', '..hhh......', 'hHhhnBBB..t', 'mhhnnNbbbbt', '..mnNbbbbb.'],
        ['..a......', '...a.a...', 'V...aa...', '.V.aa....', '.hhh.....', 'HhhnBBB.t', 'mhhnNbbbt', '..nNbbbb.'],
        ['..a.a..', '...aa..', 'V.aa...', '.hh....', 'HhnBB.t', 'mhnNbbt', '.nNbbb.']])
# Standing and walking: a body with its head, and the legs under it, pose by pose.
NEAR = dict(
    bull=dict(top=['..V...a......', '...V..a..a...', '.V.V...a.a...', '..VVV...aa...', '....V....a...', '.a..V...aa...', '..aaVaaaa....', '..hhaa.......', 'hHHhhn.......', 'mhhhnnNBBBBt.', '..mnnnNbbbbbt', '...nnNbbbbbbt', '....nNbbbbbbb', '.....dddddbbb'],
              legs=dict(stand=['.....l.L..L.l', '.....l.L..L.l', '.....l.L..L.l', '.....k.k..k.k'], a=['.....l.L..l.L', '....l..L..l.L', '....l..L..l.L', '...k...k..k.k'], b=['.....lL...lL.', '.....lL...lL.', '.....Ll...Ll.', '.....kk...kk.'])),
    cow=dict(top=['...a.......', '....a.a....', 'V....aa....', '.V...a.....', '..Vaa......', '..hhh......', 'hHhhn......', 'mhhnnBBBBt.', '...nnNbbbbt', '...nNbbbbbb', '....dddddbb'],
             legs=dict(stand=['....l.L.L.l', '....l.L.L.l', '....l.L.L.l', '....k.k.k.k'], a=['....l.L.l.L', '...l..L.l.L', '...l..L.l.L', '..k...k.k.k'], b=['....lL..lL.', '....lL..lL.', '....Ll..Ll.', '....kk..kk.'])))
FAR = dict(
    bull=dict(top=['...a.a...', '..V.aa...', 'V.V..a...', '.VV..a...', '..Vaaa...', '.hhh.....', 'HhnnBBBt.', 'mhnNbbbbt', '..nNbbbbb'],
              legs=dict(stand=['...l.L.Ll', '...l.L.Ll', '...k.k.kk'], a=['..l..L.lL', '..l..L.lL', '..k..k.kk'], b=['...lL..lL', '...Ll..Ll', '...kk..kk'])),
    cow=dict(top=['..a.a...', '...aa...', 'V.aa....', '.hh.....', 'Hhnn.Bt.', 'mhnNbbbt', '..nbbbbb'],
             legs=dict(stand=['..l.L.Ll', '..l.L.Ll', '..k.k.kk'], a=['.l..L.lL', '.l..L.lL', '.k..k.kk'], b=['..lL..lL', '..Ll..Ll', '..kk..kk'])))
# Seven pixels from nose to tail: a long low head level with a dark saddle, one dark ear, a pale throat and foreleg, the tail hanging. Only the head moves: it turns to look at us.
WOLF = dict(
    ahead=['..n....', 'pqqooo.', '..qpppo', '..p.n.o', '..p.n..'],
    back=['.n.n...', '.qqqoo.', '..qpppo', '..p.n.o', '..p.n..'])
WOLF_INK = dict(q=('nt_wolf', 7.4), p=('nt_wolf', 5.0), o=('nt_wolf', 3.6), n=('nt_wolf', 2.0))
TURNS = (21, 39)                      # the frames between which the wolf turns its head toward us

_WATER = 'nt_crossing_water'
PLAN = {
    True: dict(
        calm=0,
        sky=[(0, 0.5), (6, 1.75), (11, 3.5), (15, 5.5)],
        hills=((((-1, 8), (7, 6.4), (14, 7), (22, 9.6), (30, 10), (38, 11.6), (46, 14), (65, 15)), 4.6), (((-1, 13), (8, 13.4), (17, 11.6), (26, 12.4), (36, 14.6), (46, 16), (65, 17)), 2.8)),
        snow=((7, 5, 3), (8, 5, 5), (9, 8, 3)),
        ridge=((-1, 17), (12, 17), (24, 17.4), (34, 16), (42, 13.6), (50, 12.4), (57, 12.6), (65, 14)), wolf=(48, 12),
        slope=((-1, 18), (10, 19), (22, 20), (36, 19), (50, 17), (65, 17.6)),
        shore=((-1, 28), (12, 29), (26, 29), (40, 28), (52, 27), (65, 26)),
        bank=((-1, 57), (8, 58.4), (18, 61), (28, 62.6), (34, 63), (39, 63), (46, 60.6), (52, 58.6), (58, 57), (65, 55.6)),
        knoll=((-3, 26, 5.6, 9),), stones=((33, 27, 3, 2), (45, 25, 2, 1), (58, 23, 3, 2)), near_stones=((5, 63, 4, 2),),
        path=((-14, 20), (-4, 22.6), (3, 25), (5, 27), (7, 30), (12, 32), (22, 34.6), (32, 40), (40, 48), (46, 55), (54, 59.4), (66, 60))),
    False: dict(
        calm=29,
        sky=[(0, 0.25), (4, 1.5), (24, 1.5), (29, 3.0), (32, 4.5)],
        hills=((((-1, 24), (4, 22.6), (10, 25), (18, 27.4), (30, 27), (40, 28.6), (50, 30), (65, 30)), 4.6), (((-1, 29), (10, 28.6), (22, 30), (34, 29.4), (46, 31), (65, 31)), 2.8)),
        snow=(),
        ridge=((-1, 31), (24, 32), (36, 31), (44, 28), (51, 24.6), (57, 23), (65, 24)), wolf=(56, 22),
        slope=((-1, 31), (10, 32), (22, 33), (36, 32.6), (50, 30), (65, 30)),
        shore=((-1, 38), (12, 39), (26, 39), (40, 38.4), (52, 38), (65, 37)),
        bank=((-1, 58.4), (8, 59.4), (18, 61.4), (28, 62.6), (34, 63), (39, 63), (46, 60.6), (52, 58.6), (58, 57), (65, 55.6)),
        knoll=((-3, 36, 5.6, 9),), stones=((33, 37, 3, 2), (46, 36, 2, 1), (58, 35, 3, 2)), near_stones=((5, 63, 4, 1),),
        path=((-14, 31), (-4, 34), (3, 37), (5, 39), (7, 40.4), (12, 41.6), (22, 44), (32, 48), (40, 53), (46, 57), (54, 59.8), (66, 60))),
}
# The crossing, the same in both versions: the muzzle's column by frames since the animal set out. One bull and one cow set out every loop, so each comes to where the one of its own kind before it was.
WAY = dict(bull=((8, 66), (20, 54), (26, 52), (48, 41), (96, 22), (136, 6), (142, 4), (147, 3), (162, 3), (184, -14)),
           cow=((-17, 66), (-6, 54), (-3, 53), (3, 53), (25, 42), (48, 31), (96, 14), (114, 8), (120, 4), (126, 1), (132, 1), (154, -14)))
LIVES = dict(bull=(8, 184), cow=(-17, 154))
SHAKE = 149                           # the bull shakes the water off here, four swings of three frames
SIZES = (35, 17)                      # right of the first column the largest drawings, right of the second the middle ones, then the smallest
WADE, OUT = ((49, 0), (42, 6)), ((10, 3), (5, 0))          # how deep the feet stand at a column, by the near bank and by the far one


def run(points, t):
    return float(np.interp(t, *zip(*points)))


def down(points, x):
    """The same for points in any order of their first number."""
    return float(np.interp(x, *zip(*sorted(points))))


# ---- the land

def drifts(T, on, seed):
    """Far tundra: level drifts of rust, crimson and red, two close tones of each."""
    k = vn(XX / 3.2, YY, 3.0, seed) + 0.25 * (vn(XX / 1.5, YY, 1.5, seed + 5) - 0.5)
    tone = 0.9 * (vn(XX / 2.2, YY, 1.4, seed + 8) > 0.62)
    for low, high, ramp, step in ((-1, 0.30, 'nt_rust', 4.6), (0.30, 0.72, 'nt_crimson', 4.4), (0.72, 9, 'nt_bearberry', 3.6)):
        T.put(on & (k > low) & (k <= high), ramp, whole(step + tone, 2))


def bushes(T, on, rows, seed, light=0.0, sizes=(1.6, 4.2), thick=1.0, calm=0):
    """Dwarf birch and bearberry near enough to show as clumps: ragged domes on a jittered lattice, each lit at the upper left, larger toward us, in drifts of crimson, rust, gold and a little green. on: where they may stand; rows: the first and the last row of their feet; calm: left of this column plain crimson, behind the antlers."""
    y, k = float(rows[0]), 0
    while y < rows[1] + 2:
        q = (y - rows[0]) / max(1, rows[1] - rows[0])
        a = sizes[0] + (sizes[1] - sizes[0]) * min(1, q)
        x = -2.0 + 3 * float(_hash(1.0 * k, 3.0, seed))
        while x < N + 2:
            h = [float(_hash(x, y, seed + i)) for i in range(4)]
            cx, cy, w = x + (h[0] - 0.5) * a, y + (h[1] - 0.5) * a * 0.5, a * (0.8 + 0.5 * h[2])
            kind = 0.75 * float(vn(cx / 11, cy / 5, 1.0, seed + 9)) + 0.25 * h[3]
            ramp, up = (('nt_crimson', 0.2) if 4 < cx < calm else ('nt_gold_leaf', -0.8) if kind < 0.27 else ('nt_rust', 0.0) if kind < 0.40 else ('nt_crimson', 0.2) if kind < 0.68 else ('nt_bearberry', -0.6) if kind < 0.80 else ('nt_moss', 0.0))
            u, v = (XX - cx) / w, (cy - YY) / (0.62 * w * thick)
            n = vn(XX, YY, 1.4, seed + k % 13)
            own = 0.7 * u - 0.7 * v + 0.9 * (n - 0.5)
            T.put(on & (u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= cy), ramp, np.select([own < -0.45, own < 0.15], [6.2, 4.6], 2.8) + up + light)
            x += 1.55 * w
            k += 1
        y += 0.50 * a + 0.4


def stones(T, spots):
    """Grey stones: (column, foot row, width, height), a pale sunny top on the left and a blue foot."""
    for x, y, w, h in spots:
        for j in range(h):
            cut = 1 if j == h - 1 and w > 2 else 0
            for i in range(w - cut):
                T.dot(x + i, y - j, 'nt_gravel', 7.4 if j == h - 1 and i < w * 0.6 else 5.6 if i < w * 0.5 else 3.4)


def still(P):
    """Everything that never moves: sky, hills, ridge, banks and the body of the river; and where the bushes stand that hide the animals at the end."""
    T = Tones()
    sky(T, P['sky'])
    for line_, step in P['hills']:
        top = np.round(curve(line_, XX))
        T.put(YY >= top, 'nt_crossing_hills', whole(step + 0.6 * (YY - top < 1) - 0.6 * (vn(XX / 2.4, YY, 4.0, 3) > 0.6), 2))
    for y, x, long in P['snow']:
        T.put((YY == y) & (XX >= x) & (XX < x + long), 'nt_white', 6.0)
    ridge = np.round(curve(P['ridge'], XX))
    k, m = vn(XX / 3.0, YY - 0.25 * XX, 2.6, 13), vn(XX / 2.4, YY - 0.25 * XX, 1.5, 14)
    for low, high, ramp, step in ((-1, 0.36, 'nt_crimson', 3.8), (0.36, 0.66, 'nt_rust', 4.0), (0.66, 9, 'nt_sedge', 4.2)):
        T.put((YY >= ridge) & (k > low) & (k <= high), ramp, whole(step + 0.8 * (m > 0.62) + 1.0 * (YY - ridge < 1), 2))
    slope = np.round(curve(P['slope'], XX) + 0.8 * (vn(XX, 0 * XX, 2.5, 4) - 0.5))
    land = YY >= slope
    drifts(T, land, 2)
    bushes(T, land & (YY > slope + 1), (P['slope'][2][1] + 3, P['shore'][2][1]), 4, sizes=(2.6, 3.8), thick=0.9, calm=33)
    shore = np.round(np.interp(XX, *zip(*P['shore'])))
    water = YY >= shore
    q = np.clip((YY - shore) / (N - shore), 0, 1)
    n = vn(XX / 7.0, YY, 1.0, 5)
    T.put(water, _WATER, whole(np.interp(q, [0, 0.12, 0.45, 1], [6.4, 5.8, 4.7, 3.4]) + 0.5 * (n > 0.72) - 0.5 * (n < 0.25), 2))
    T.put(YY == shore, 'nt_gravel', whole(4.4 + 2.0 * (vn(XX, 0 * XX, 2.0, 8) > 0.5), 1))
    T.put(YY == shore + 1, _WATER, 3.0)
    stones(T, P['stones'])
    bank = np.round(np.interp(XX, *zip(*P['bank'])) + 0.8 * (vn(XX, 0 * XX, 1.7, 4) - 0.5))
    near = YY >= bank
    T.put(near, 'nt_gravel', whole(4.6 + 1.6 * (vn(XX / 1.6, YY, 1.4, 6) > 0.6) - 1.4 * (vn(XX / 1.6, YY, 1.4, 7) > 0.7), 1))
    T.put(near & (YY - bank < 1), 'nt_gravel', 2.4)
    T.put((YY == bank - 1) & ~near, _WATER, 6.0)
    hide = np.zeros((N, N), bool)
    for cx, cy, a, b in P['knoll']:
        u, v = (XX - cx) / a, (cy - YY) / b
        hide |= (u * u + v * v + 0.4 * (vn(XX, YY, 1.6, 3) - 0.5) < 1) & (YY <= cy)
        T.put(hide, 'nt_crimson', 2.6)
        bushes(T, hide, (cy - b + 2, cy), 23, sizes=(3.0, 3.8))
    return T, hide


def front(T, P):
    """The near bank's bushes, in front of whoever stands there."""
    bank = np.interp(XX, *zip(*P['bank']))
    bushes(T, YY >= bank + np.interp(XX, [0, 20, 34, 46, 56, 64], [1.4, 1.0, 0.4, 1.4, 2.6, 2.8]), (60, 66), 11, sizes=(3.6, 4.6))
    stones(T, P['near_stones'])


# ---- the river's light

# (row below the far shore as a share of the river, column, length, steps, loop's share at which it is brightest)
GLINTS = ((0.10, 30, 7, 1.4, 0.0), (0.16, 50, 6, 1.6, 0.4), (0.22, 8, 5, 1.2, 0.7), (0.27, 40, 8, 1.6, 0.15), (0.34, 54, 6, 1.4, 0.8), (0.42, 4, 8, 1.8, 0.3), (0.47, 46, 7, 1.6, 0.55), (0.53, 14, 7, 1.8, 0.9), (0.60, 2, 5, 1.4, 0.45),
          (0.64, 24, 6, 1.8, 0.2), (0.71, 9, 9, 1.8, 0.65), (0.78, 27, 7, 1.6, 0.0), (0.84, 3, 6, 1.6, 0.35), (0.90, 18, 8, 1.6, 0.75))


def glints(T, P, k, wet):
    """The current: short level lengths of sky light that drift down the river to the right, a pixel every four frames. Each lives two loops, rising and fading once, and the next starts in its place, so the loop closes."""
    for share, x, long, up, at in GLINTS:
        for n in (0, 1):
            age = (k + FRAMES * (n + at)) % (2 * FRAMES)
            y = round(P['shore'][2][1] + 2 + share * (N - 3 - P['shore'][2][1]))
            lift = round(2 * up * math.sin(math.pi * age / (2 * FRAMES)) ** 2) / 2
            for i in range(long):
                cx = x + i + int(age // 4) - 12
                if 0 <= cx < N and wet[y, cx]:
                    T.step[y, cx] = min(9, T.step[y, cx] + lift * (0.5 if i in (0, long - 1) else 1))


# ---- the herd

def paste(T, rows, x, foot, surface=None, wet=None, legend=COAT):
    """A sprite with its last row on `foot`; below the row `surface` a column is hidden from the first water down."""
    under = [False] * len(rows[0])
    for j, row in enumerate(rows):
        y = foot - len(rows) + 1 + j
        for i, ch in enumerate(row):
            if not (0 <= x + i < N and 0 <= y < N):
                continue
            under[i] |= surface is not None and y > surface and bool(wet[y, x + i])
            if ch in legend and not under[i]:
                T.dot(x + i, y, *legend[ch])


def lap(T, cells, wet):
    """Marks on the water: (column, row, step), only where water lies."""
    for x, y, step in cells:
        if 0 <= x < N and 0 <= y < N and wet[y, x]:
            T.dot(x, y, _WATER, step)


def ripple(T, x, y, size, wide, wet):
    """The V a swimmer trails: a pale bow at the muzzle, then two broken arms that part behind it, the near one longer, over a darker row; and the dark foot of its mirror under it."""
    s = (1.0, 0.8, 0.62)[size]
    pale = (6.8, 7.4, 7.8)[size]
    for a, long, dy, fade in ((3, 5, 2, 0.4), (9, 5, 3, 0.8), (14, 3, 4, 1.2)):
        for i in range(round(a * s), round((a + long) * s)):
            lap(T, ((x + i, y + dy, pale - fade), (x + i, y + dy + 1, 3.0 + 0.6 * size)), wet)
    for a, long, dy, fade in ((12, 4, -1, 0.6), (17, 3, -2, 1.0)):
        lap(T, [(x + i, y + dy, pale - fade) for i in range(round(a * s), round((a + long) * s))], wet)
    lap(T, [(x + i, y + 1, 2.0 + 0.6 * size) for i in range(1, wide - 1)], wet)
    lap(T, ((x - 1, y, 8.4), (x, y, 8.8), (x, y + 1, pale), (x + 1, y + 1, pale)), wet)


def place(P, kind, t):
    """Where one animal is t frames into its crossing: (muzzle's column, row of the ground or of the water's surface, what it does, depth of its feet below that row, pose)."""
    t0 = t - (t % 2 if kind == 'bull' else (t + 1) % 2)              # bulls step on even frames, cows on odd ones
    x = math.floor(run(WAY[kind], t0) + 0.5)
    y = math.floor(down(P['path'], x) + 0.5)
    moving = math.floor(run(WAY[kind], t0 + 4) + 0.5) != x
    pose = ('a', 'b')[x % 2] if moving else 'stand'
    if x > WADE[1][0]:
        return x, y, 'near', round(down(WADE, x)), pose
    if x > OUT[0][0]:
        return x, y, 'swim', 0, 0 if x > SIZES[0] else 1 if x > SIZES[1] else 2
    return x, y, 'far', round(down(OUT, x)), pose


# drops flung off in a shake, swing by swing: (columns right of the muzzle, rows above its feet, step)
DROPS = (((7, 8, 8.6), (9, 6, 7.6), (-1, 4, 8.0)), ((9, 9, 8.6), (6, 10, 7.6), (11, 5, 8.0), (-2, 6, 7.6)), ((8, 9, 8.6), (11, 7, 7.4), (-2, 3, 8.0)), ((10, 7, 8.0), (12, 4, 7.4), (-1, 2, 7.4)))


def animal(T, P, kind, t, wet):
    x, y, act, deep, pose = place(P, kind, t)
    if act == 'swim':
        rows = SWIM[kind][pose]
        ripple(T, x, y, pose, len(rows[0]), wet)
        paste(T, rows, x, y)
        return
    A = (NEAR if act == 'near' else FAR)[kind]
    top, swing = A['top'], (t - SHAKE) // 3
    if kind == 'bull' and 0 <= swing < 4:
        side = 1 if swing % 2 else -1                                  # the antlers and the back roll to one side and to the other
        top = [(' ' + r if side > 0 else r[1:] + ' ') if j < 5 else r for j, r in enumerate(top)]
    paste(T, top + A['legs'][pose], x, y + deep, y if deep else None, wet)
    if deep:
        wide = len(top[0])
        lap(T, [(x + i, y + 1, 2.4) for i in range(2, wide)] + [(x + 1, y, 7.4), (x + wide, y, 6.4)], wet)
    if act == 'far' and kind == 'bull' and 0 <= swing < 4:
        for dx, dy, step in DROPS[swing]:
            if x + dx < 10 or y - dy >= P['calm']:
                T.dot(x + dx, y - dy, _WATER, step)


_STILL = {}


def scene(art, k=0):
    """One frame as a picture."""
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(P)
    S, hide = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    wet = T.name == T.index(_WATER)
    glints(T, P, k, wet)
    T.sprite(WOLF['back' if TURNS[0] <= k < TURNS[1] else 'ahead'], *P['wolf'], WOLF_INK)
    herd = [(kind, k + FRAMES * n) for kind in ('cow', 'bull') for n in range(-1, 5) if LIVES[kind][0] <= k + FRAMES * n < LIVES[kind][1]]
    for kind, t in sorted(herd, key=lambda h: place(P, *h)[1]):
        animal(T, P, kind, t, wet)
        if place(P, kind, t)[2] == 'far':
            T.step[hide], T.name[hide] = S.step[hide], S.name[hide]
    front(T, P)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = [np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)]
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'caribou')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
