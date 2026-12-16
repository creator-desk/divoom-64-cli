"""Prairie Remnant: monarchs gather on a single bur oak above purple coneflowers and big bluestem, flat farm fields beyond. Part of the Minnesota series.

The picture: late afternoon at the end of August, the sun on the left. A bur oak with a thick forked trunk and wide crooked limbs stands on a low grassy rise and throws blue shade to the right. In front of it, about a metre from us, stand coneflowers with rust-orange cones and big bluestem with its three-parted seed heads; beyond the rise lie green and gold fields to a level horizon with one farm.

Scale: near monarchs are 9 px across, 10 cm at about 1 m. At that lens the oak, some 40 m off, is 45 px or 19 m wide, and one butterfly there would be a quarter of a pixel: each orange fleck on it is a bunch about a metre long, and the single ones are drawn larger than life so that they can be seen. Those that fly over shrink through 7, 5, 4, 3 and 2 px. The barn is 300 m away.

The story, one a loop: a monarch closes its wings, lifts off its coneflower, flies away and settles at the edge of the crown; others come in ones and twos and fold into the bunches; one slow breath of wind bends the grass; another monarch comes in from the left to the same flower and opens its wings, which is where the loop began. All change falls on the shared beat of three frames, so nothing turns on and off within half a second.

The face: plain sky for the clock and date, the oak standing low and to the right of them; nothing moves at columns 10 to 54 above row 28.

Ramps and helpers are copied from the series' opener, boundary_waters_portage.py; mn_remnant_bark and mn_remnant_seed are new.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'monarch-prairie'
FRAMES, SPEED = 48, 200
META = {"title": "Prairie Remnant", "category": "nature",
        "description": "Monarch butterflies gather on a single bur oak above purple coneflowers and big bluestem, in a last piece of Minnesota prairie with farm fields beyond. #minnesota #butterfly #pixelart"}
TEXT = ('#083426', '#6A1E0C')          # the series' dark pair: pine green clock, red pine bark date

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear late-summer day: strong blue (0-1), clear blue (2-3), pale blue (4-5), haze (6-7), warm cream over the trees (8-10)
    'mn_day': pk.make_ramp(['#4A94E2', '#74B4EE', '#A4D2F6', '#CFE8F4', '#F6F0DA', '#FFF8E4']),
    # white summer cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mn_cloud': pk.make_ramp(['#7C9ED2', '#A8C2E4', '#D2DEEE', '#F2EEE6', '#FFF9EC', '#FFFFFC']),
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # bur oak: blue green (0-1), dark green (2-3), olive green (4-5), moss gold (6-7), pale (8-10)
    'mn_oak': pk.make_ramp(['#142C40', '#24503E', '#4A7638', '#86A044', '#CCC866', '#FFF0B0']),
    # green prairie grass and lawns: teal (0-1), green (2-3), grass (4-5), yellow green (6-7), straw (8-10)
    'mn_prairie': pk.make_ramp(['#1C4A4C', '#3A7246', '#74A048', '#B2C258', '#E6DC84', '#FFF6C4']),
    # big bluestem, grass turned rust and gold: plum (0-1), wine brown (2-3), rust (4-5), gold (6-7), straw (8-10)
    'mn_bluestem': pk.make_ramp(['#3C2248', '#74384C', '#B25E42', '#DE9A4C', '#F8CC7C', '#FFF0C4']),
    # purple coneflower petals: plum (0-1), magenta violet (2-3), orchid (4-6), pink (7-8), pale (9-10)
    'mn_coneflower': pk.make_ramp(['#4A1A5C', '#8A2E88', '#C858AC', '#EC8CC6', '#FFC2E0', '#FFECF4']),
    # wild rice: teal (0-1), reed green (2-3), green gold (4-5), straw gold (6-8), pale gold (9-10)
    'mn_rice': pk.make_ramp(['#1E4650', '#4A7044', '#8E9A40', '#CEB44C', '#F6D87C', '#FFF4C6']),
    # corn on the cob: brown (0-1), amber (2-3), corn yellow (4-6), butter (7-8), shine (9-10)
    'mn_corn': pk.make_ramp(['#6A3640', '#C07A2C', '#F4B42C', '#FFD54E', '#FFEC96', '#FFFCE0']),
    # mill brick and barn red: plum (0-1), wine (2-3), brick (4-5), warm brick (6-7), lit (8-10)
    'mn_mill_brick': pk.make_ramp(['#30183E', '#642E42', '#A04E46', '#CC7C58', '#F0B484', '#FFE6C0']),
    # pale dressed stone, concrete: violet grey (0-1), mauve grey (2-3), stone (4-5), warm stone (6-8), pale (9-10)
    'mn_stone': pk.make_ramp(['#3C3E66', '#6C6A88', '#A09AA2', '#CEC0B2', '#F0E0C6', '#FFF8E8']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # monarch orange: wine black (0-1), rust (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_monarch': pk.make_ramp(['#2C1030', '#8C2E28', '#E8641E', '#FF9430', '#FFC474', '#FFF0D0']),
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),    # bur oak bark in low sun: ink plum (0-1), umber (2-3), grey brown (4-5), tan (6-7), lit (8-10)
    'mn_remnant_bark': pk.make_ramp(['#1C1634', '#3C2C40', '#6A4C48', '#A07A5C', '#D8B080', '#FFE6B8']),
    # seed heads of big bluestem: plum (0-1), wine (2-3), rust purple (4-5), rose rust (6-7), pale (8-10)
    'mn_remnant_seed': pk.make_ramp(['#34184A', '#5E2450', '#8E3C56', '#C0685C', '#EAA478', '#FFE0B4']),
})
FINE = ('mn_day',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mn_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])

# ---- wind: one slow breath a loop

def breath(x, p):
    """How far the one breath of wind has bent the grass at the column x, 0 to 1: it rises over about six poses, holds and lets go, later further right."""
    return float(ease((p - 11.0 - x / 16.0) / 5.0) * ease((24.0 + x / 16.0 - p) / 6.0))


# ---- fields, farm, rise

def fields(T, bands):
    """Flat farm fields under a level horizon: bands of (first row, ramp, step), each level for its whole width, thin far off and deeper toward us."""
    for y, name, step in bands:
        T.put(YY >= y, name, step)


def farm(T, x, foot):
    """One farm, some 300 m off: a barn 5 px long with a pale silo beside it and a round tree, no more."""
    T.sprite(['......S', '.ggg..S', 'rRRRr.S', 'rRRRr.s'], x, foot, dict(g=('mn_iron', 5.4), R=('mn_mill_brick', 5.0), r=('mn_mill_brick', 3.4), S=('mn_stone', 8.0), s=('mn_stone', 5.6)))
    T.sprite(['gG', 'gg'], x + 9, foot, dict(g=('mn_pine', 3.0), G=('mn_pine', 4.6)))


def rise(T, crest, shade, p=0, seed=4):
    """The low grassy rise the oak stands on: sunny late-summer grass under a hand-laid (column, row) crest, streaks that fall one row in three, rust-gold patches of bluestem, and the oak's blue shade (column, row, half width, half height) thrown to the right."""
    top = np.floor(np.interp(XX, *zip(*crest)) + 0.5)
    on = YY >= top
    d = YY - top
    n = vn((XX + 0.4 * YY) / 3.4, (YY - XX / 3.0) * 1.1, 1.5, seed)
    s = 6.2 - 0.10 * d + 0.9 * (d < 1) + 0.9 * (n > 0.64) - 0.9 * (n < 0.34) - 0.012 * XX
    T.put(on, 'mn_prairie', whole(s, 1))
    warm = on & (vn(XX / 3.4, YY * 1.5, 1.8, seed + 3) > 0.66) & (d > 1)
    T.put(warm, 'mn_rice', whole(6.0 + 0.9 * (n > 0.6), 1))
    x, y, a, b = shade
    u = ((XX - x) / a) ** 2 + ((YY - y - 0.05 * (XX - x)) / b) ** 2 + 0.5 * (vn(XX / 2.0, YY, 1.6, seed + 5) - 0.5)
    T.put(on & (u < 1), 'mn_prairie', whole(1.6 + 0.9 * (n > 0.6) + 0.8 * (u > 0.7), 1))
    return on


# ---- the oak

def stroke(T, pts, ramp, light=0.0):
    """A limb along (column, row, width) points with crooked elbows: lit on its upper left side, plum below and to the right."""
    P = along(pts, 14)
    for x, y, w in P:
        r = max(w, 1.0) / 2
        on = (np.hypot(XX - x, YY - y) <= r + 0.12)
        own = (0.80 * (XX - x) + 0.45 * (YY - y)) / max(r, 0.8)
        new = np.select([own < -0.45, own < 0.35], [4.6, 2.8], 1.2) + light
        T.put(on, ramp, whole(new, 1))


def oak(T, O, seed=11):
    """The bur oak: a short thick trunk forking low into wide crooked limbs, and a broad lumpy crown in three layers of ragged leaf masses with sky between them. Sun from the left: gold-green on the left of every mass, blue-green below and to the right."""
    x0, x1 = O['span']
    kept = T.step.copy(), T.name.copy()

    def mass(k, x, y, a, b, light):
        u, v = (XX - x) / a, (YY - y) / b
        rag = 0.75 * (vn(XX, YY, 1.7, seed + k) - 0.5) + 0.30 * (vn(XX, YY, 1.0, seed + 40 + k) - 0.5)
        on = np.hypot(u, v) + rag < 0.98
        own = 0.62 * u + 0.80 * v + 0.75 * (vn(XX, YY, 1.5, seed + 80 + k) - 0.5)
        whole_ = -1.9 * ((x - x0) / (x1 - x0) - 0.35)
        T.put(on, 'mn_oak', whole(np.select([own < -0.52, own < -0.05, own < 0.45], [7.0, 5.2, 3.4], 1.8) + light + whole_, 1))

    k = 0
    for q in O['back']:
        mass(k, *q, -1.9)
        k += 1
    for pts in O['limbs']:
        stroke(T, pts, 'mn_remnant_bark')
    for q in O['front']:
        mass(k, *q, 0.0)
        k += 1
    for q in O['last']:
        mass(k, *q, 0.2)
        k += 1
    leaf = T.name == T.index('mn_oak')          # no loose single leaves
    near = sum(np.roll(np.roll(leaf, a, 0), b, 1).astype(int) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))
    for y, x in zip(*np.nonzero(leaf & (near < 2))):
        T.step[y, x], T.name[y, x] = kept[0][y, x], kept[1][y, x]
    for x, y, long in O['bark']:          # furrows in the bark
        for j in range(long):
            T.dot(x, y + j, 'mn_remnant_bark', 1.0)


# ---- monarchs

INK = dict(k=('mn_monarch', 0.2), d=('mn_monarch', 2.8), o=('mn_monarch', 4.6), O=('mn_monarch', 6.2), P=('mn_monarch', 7.8), w=('mn_loon', 9.4), b=('mn_loon', 0.8))
NEAR = {  # 9 px across, about a metre from us; then 7, 5, 4, 3 and 2 px as they fly off toward the oak
    'open': ['......kkk', 'kkk..kOwk', 'kwOkkOOOk', 'kOOObOOk.', '.kOObkOk.', '.kkOkOOk.', '..kOOkk..', '...kk....'],
    'bank': ['kkk......', 'kwOkk.kkk', '.kOOokOwk', '.kkOobOOk', '.kOkkbkk.', '.kwOOkOk.', '..kkk.kk.'],
    'half': ['.kk......', 'kwdk..kk.', 'kddkkkwk.', '.kdokOOk.', '.kdkOOOk.', '..kbOokk.', '...bkOwk.', '..b..kk..'],
    'shut': ['....kkk..', '...kwOk..', '..kwOOk..', '..kOkOkk.', '.kwPOkOk.', '.kPkPPkb.', '.kwPkPkbb', '..kkkk.b.'],
    '7a': ['kkk....', 'kwOkkkk', '.kOOkwk', '..kbOOk', '.kOkOk.', '..kk.k.'],
    '7b': ['....kk.', 'kkkkOwk', 'kwOOOOk', '.kOkOk.', '..kOOk.', '...kk..'],
    '5a': ['kk.kk', 'kOkOk', '.OOk.', '.kO..'],
    '5b': ['...kk', 'kkkOk', 'kOOO.', '.kO..'],
    '4a': ['O.kk', 'kOOk', '.kO.'],
    '4b': ['kk.O', 'kOOk', '.Ok.'],
    '3a': ['k.O', 'OkO'],
    '3b': ['OO.', '.kO'],
    '3c': ['.OO', 'Ok.'],
    '2a': ['Ok', '.O'],
    '2b': ['kO', 'O.'],
    '2s': ['d.', 'kd'],
}


def monarch(T, kind, x, foot, flip=False):
    T.sprite(NEAR[kind], x, foot, INK, flip=flip)


# what hangs on the oak: bunches of resting monarchs, wings shut or ajar, each hanging from a limb or a leaf edge and thinning downward
BUNCH = {          # x: one that opens its wings for a while; z: the wing that shows behind it
    'long': ['O.k.', 'OOkx', '.kOz', 'xOk.', 'zdOO', '..kO', '..O.'],
    'wide': ['OO.k.x', '.kOOkz', 'dOkxOd', '.O.zk.', '...OO.'],
    'small': ['Ok.', '.Ox', 'Odk', '.Ok'],
    'low': ['x.kO', 'OkOz', '.Od.', '.k..'],
    'edge': ['..OO', 'xOk.', 'kzO.', '.Ok.', 'Od..'],
}


def bunch(T, kind, x, top, p=0):
    """A bunch of resting monarchs, some metre long, hanging from the row `top`; now and then one or two in it open their wings, slowly."""
    rows = BUNCH[kind]
    wide = 2.0 < (p + 5 * x + 3 * top) % BEATS % 16 < 9
    T.sprite(rows, x, top + len(rows) - 1, dict(INK, x=('mn_monarch', 7.4 if wide else 2.8), z=('mn_monarch', 5.6 if wide else 1.2)))


# ---- flowers and tall grass near us

CONE = {
    'a': ['....rYr....', '...rRrRr...', '...RrRrR...', '.QPrrrrrPP.', 'QPPvQPPvPqP', 'QPqQPPvPPqP', '.PqQPPqPP.P', '....QP..q..'],
    'b': ['...rYRr....', '..rRrRrR...', '..rrRrrr...', 'QPPrrrrPPP.', 'QPqPvQPvPPq', 'P.qQPqPPqPP', '..QPPqPP.Pq', '...Pq.P....'],
    'c': ['..rYr..', '.rRrRr.', 'QPrrrPq', 'QPvQPPq', 'PqPPqPq', '..P..q.'],
}
BLOOM = dict(r=('mn_bluestem', 2.6), R=('mn_monarch', 4.4), Y=('mn_monarch', 6.8), Q=('mn_coneflower', 7.4), P=('mn_coneflower', 5.8), q=('mn_coneflower', 4.0), v=('mn_coneflower', 2.6))


def blade(T, x, foot, tall, bend, ramp, low, high, lean=0.0):
    """One stem or blade, a pixel to a row, from its foot up, bent to the right at its top by `bend` px and leaning by `lean`; returns its tip."""
    at = x
    for j in range(tall):
        u = j / max(tall - 1, 1)
        was, at = at, math.floor(x + lean * u + bend * u ** 1.6 + 0.5)
        T.dot(at, foot - j, ramp, low + (high - low) * u)
        if tall > 12 and was != at:          # a long stem keeps its line where it steps over
            T.dot(at, foot - j + 1, ramp, low + (high - low) * u)
    return at, foot - tall + 1


def coneflower(T, kind, x, head, foot, p, up=0):
    """A purple coneflower: the middle of its head at the column x, the top of its cone on the row `head` (up: rows it springs up), on a stem to the row `foot`."""
    rows = CONE[kind]
    go = math.floor(1.2 * breath(x, p) + 0.5)
    blade(T, x, foot, foot - head - len(rows) + 4 + up, go, 'mn_prairie', 1.6, 3.2)
    for j, c, r in ((0.35, 1, -1), (0.6, -1, 1)):
        y = math.floor(foot - j * (foot - head - len(rows)) + 0.5)
        for i in range(1, 4):
            T.dot(x + c * i, y - (i > 1), 'mn_prairie', 5.2 - i * 0.5)
    T.sprite(rows, x + go - len(rows[0]) // 2, head - up + len(rows) - 1, BLOOM)


FOOT = {'a': ['...t...', '...T..t', 't..T..T', 'T..t.T.', 'T.T..t.', '.tT.T..', '.T.tT..', '..TTt..', '..tT...', '...T...'],
        'b': ['..t..', 't.T.t', 'T.t.T', '.TTt.', '.tT..', '..T..']}


def bluestem(T, x, foot, tall, p, kind='a', lean=0.0, amp=3.0):
    """Big bluestem: a thin rust-gold stem with its three-parted seed head, the turkey's foot."""
    tip, top = blade(T, x, foot, tall, amp * breath(x, p), 'mn_rice', 2.6, 4.8, lean)
    for j, c, long in ((0.22, 1, 4), (0.42, -1, 4)):          # its long narrow leaves
        for i in range(1, long + 1):
            T.dot(x + math.floor(lean * j + 0.5) + c * i, foot - int(j * tall) - min(i, 3) + (i == long) * 2, 'mn_prairie', 5.0)
    rows = FOOT[kind]
    T.sprite(rows, tip - (3 if kind == 'a' else 2), top, dict(t=('mn_remnant_seed', 5.8), T=('mn_remnant_seed', 3.8)))


def meadow(T, edge, p, seed=21):
    """The near slope under the flowers: deep green, with upright blades in three greens that thin toward the top edge."""
    top = np.interp(np.arange(N), *zip(*edge))
    T.put(YY >= np.floor(np.interp(XX, *zip(*edge)) + 1.5), 'mn_prairie', whole(2.8 + 0.6 * (vn(XX * 1.6, YY / 2.4, 1.6, seed) > 0.6) - 0.05 * (YY - 50), 1))
    for row in range(int(min(top)), N + 4, 3):
        for x in range(N):
            h = float(_hash(float(x), float(row), seed))
            if row < top[x] + 1 or h < 0.66:
                continue
            tall = 3 + int(4 * float(_hash(float(x), float(row), seed + 1)))
            hue = float(_hash(float(x), float(row), seed + 2))
            name = 'mn_rice' if hue > 0.86 else 'mn_prairie'
            blade(T, x, row, tall, 1.3 * breath(x, p) * tall / 6, name, 2.4, 4.0 + 1.6 * hue, lean=1.6 * (h - 0.77))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.8), (12, 1.75), (24, 3.5), (32, 6.0), (38, 8.5)],
        clouds=(((3.4, 6, 3.2), (8, 4.6, 4.0), (13, 6.4, 2.8)), 8),
        bands=((38, 'mn_pine', 3.6), (39, 'mn_corn', 6.6), (41, 'mn_prairie', 5.4), (43, 'mn_rice', 6.4), (45, 'mn_prairie', 4.6)),
        farm=(18, 38), crest=((0, 47), (12, 46), (24, 44.4), (36, 43), (46, 43), (63, 45)), shade=(51, 46, 15, 2.4),
        oak=dict(span=(18, 63),
                 back=((40, 10, 12, 5), (29, 15, 8, 4.4), (52, 14, 9, 5.6), (40, 18, 10, 4), (23, 23, 5.6, 4), (57, 22, 6, 5), (32, 25, 4, 2.4), (49, 24, 4, 2.4)),
                 limbs=(((39, 45, 8), (39.4, 42, 5.6), (39.6, 38, 4.8), (40.4, 32, 4.8)),
                        ((39.6, 34, 4), (36, 31, 3), (31, 29.4, 2.4), (27, 30.4, 1.8), (22, 27, 1.2)),
                        ((40, 33, 3.4), (37.6, 26, 2.6), (39.6, 20, 2), (37, 13, 1.2)),
                        ((41, 34, 3.8), (45, 28.6, 2.8), (50, 28, 2.2), (54, 25.4, 1.8), (59, 26, 1.2)),
                        ((45, 28.6, 2.2), (46.6, 21, 1.8), (45, 14, 1)),
                        ((33, 29.4, 1.8), (31, 23, 1.6), (27, 19, 1))),
                 front=((40, 6.6, 8, 3.8), (30.6, 9.4, 6.4, 3.6), (50, 8.2, 7, 3.8), (36, 13, 5.4, 2.8), (46, 14, 6, 3), (57, 13.4, 5.6, 3.8), (23.6, 15.4, 6, 3.6), (33, 18.4, 4.6, 2.4), (52.6, 19, 6, 3), (42, 20.6, 3.6, 2)),
                 last=((20.6, 22.4, 4.6, 3.2), (27, 24.6, 4.6, 2.4), (20, 27.4, 3.4, 2), (59, 21.6, 5, 3.4), (53.6, 25, 4.4, 2.2), (60, 28, 3.6, 2.2), (45, 24.2, 2.6, 1.5)),
                 bark=((39, 35, 4), (41, 38, 3), (38, 40, 3), (40, 42, 2))),
        bunches=(('edge', 16, 18), ('long', 26, 31), ('small', 32, 31), ('wide', 48, 30), ('small', 59, 31), ('low', 22, 11), ('small', 57, 7)),
        resting=(('3b', 28, 6, 8, 13), ('3c', 34, 23, 20, 26), ('2b', 60, 18, 3, 9), ('3a', 44, 30, 14, 19), ('3a', 20, 28, 17, 23)),
        edge=((0, 50), (14, 49), (30, 51), (46, 51), (63, 49)),
        flowers=(('c', 37, 53, 64), ('b', 24, 50, 64), ('a', 12, 37, 64), ('a', 52, 51, 66)),
        stems=((4, 64, 42, 'a', 0.0), (60, 64, 19, 'a', 1.0), (44, 66, 15, 'b', -1.0)),
        seat=(8, 38), seat2=(48, 52),
        flights=(
            # the hero: off the flower, up, away over the sky, small, onto the crown's left edge
            {5: ('bank', 9, 34), 6: ('half', 9, 31), 7: ('bank', 7, 28), 8: ('7b', 8, 25), 9: ('7a', 8, 22), 10: ('5a', 9, 18), 11: ('5b', 11, 20), 12: ('4a', 12, 18), 13: ('3a', 15, 18), 14: ('3b', 15, 19), 15: ('3b', 15, 19), 16: ('2a', 16, 20)},
            # the next one to the same flower
            {20: ('half', -6, 33), 21: ('bank', -4, 31), 22: ('open', -1, 33), 23: ('bank', 1, 31), 24: ('half', 3, 33), 25: ('bank', 5, 32), 26: ('half', 7, 36), 27: ('half', 8, 38), 28: ('open', 8, 38), 29: ('open', 8, 38), 30: ('open', 8, 38), 31: ('open', 8, 38), 0: ('open', 8, 38), 1: ('open', 8, 38), 2: ('half', 8, 38), 3: ('shut', 8, 38), 4: ('half', 8, 38)},
            # those that come over the fields, in ones and twos
            {26: ('5b', -3, 28), 27: ('5a', -1, 30), 28: ('5b', 2, 28), 29: ('5a', 4, 29), 30: ('5b', 6, 28), 31: ('5a', 8, 27), 0: ('5a', 9, 25), 1: ('4a', 12, 22), 2: ('3a', 15, 18), 3: ('3b', 15, 19), 4: ('3b', 15, 19), 5: ('2a', 16, 20)},
            {13: ('4b', 61, 2), 14: ('4a', 59, 4), 15: ('3a', 59, 5), 16: ('3b', 58, 6), 17: ('3c', 57, 8), 18: ('3c', 57, 8), 19: ('2b', 58, 9)},
            {16: ('4a', 19, 1), 17: ('4b', 21, 4), 18: ('4a', 19, 6), 19: ('3a', 20, 8), 20: ('3b', 21, 10), 21: ('3b', 22, 11), 22: ('2a', 23, 12)},
        ),
    ),
    False: dict(
        sky=[(0, 1.0), (6, 1.25), (20, 1.75), (30, 2.25), (40, 4.25), (46, 6.75)],
        clouds=(((53, 7, 2.8), (57, 5.6, 3.6), (61.6, 7.2, 2.8)), 9),
        bands=((46, 'mn_pine', 3.6), (47, 'mn_corn', 6.0), (49, 'mn_prairie', 5.0), (51, 'mn_rice', 5.6), (53, 'mn_prairie', 4.4)),
        farm=(19, 46), crest=((0, 54), (12, 53.4), (24, 52.4), (36, 51), (54, 51), (63, 52)), shade=(56, 53.6, 13, 2.0),
        oak=dict(span=(19, 63),
                 back=((58.6, 24, 7, 5.4), (45, 32, 10, 5.4), (31, 33.4, 9, 4.6), (57, 32, 8, 6), (52.6, 25.6, 5, 3.6)),
                 limbs=(((45.6, 54, 7), (46, 51, 5), (46.4, 47, 4.2), (47, 43, 4.2)),
                        ((46.4, 44, 3.4), (42, 41.5, 2.6), (37, 40.6, 2), (32, 41.6, 1.6), (27, 39.5, 1)),
                        ((46.6, 43, 3), (44, 37, 2.2), (46, 31, 1.4)),
                        ((47.6, 44, 3.4), (51.6, 40, 2.6), (56, 39.6, 2), (61, 37, 1.4)),
                        ((51.6, 40, 2), (53.4, 33, 1.8), (55, 25, 1.2)),
                        ((39, 41, 1.6), (37, 36, 1.2))),
                 front=((58.6, 20.6, 5.8, 3.2), (61, 22, 5, 4), (53.6, 23, 4.8, 3), (49.6, 26.6, 4.6, 2.6), (42, 28.6, 6, 2.9), (33.4, 29, 5.8, 3), (26, 32.4, 5.8, 3.8), (49, 30.4, 5, 2.6), (58, 28.4, 6, 3), (38, 34.4, 4.6, 2), (61, 33, 4, 2.4)),
                 last=((24, 31.6, 4.6, 3), (23, 36, 4.6, 3), (31, 37.6, 4, 1.8), (60, 36.4, 4, 2.2), (50.4, 35.6, 3, 1.6)),
                 bark=((45, 46, 3), (47, 48, 3), (44, 50, 2))),
        bunches=(('edge', 18, 36), ('long', 30, 42), ('small', 37, 42), ('wide', 54, 41), ('low', 25, 28), ('small', 59, 17)),
        resting=(('3b', 35, 29, 8, 13), ('3c', 41, 38, 20, 26), ('2b', 62, 30, 3, 9), ('3a', 48, 31, 17, 23)),
        edge=((0, 56), (14, 55), (30, 57), (46, 57), (63, 56)),
        flowers=(('c', 37, 58, 66), ('b', 24, 55, 66), ('a', 9, 40, 64), ('a', 56, 56, 68)),
        stems=((3, 64, 46, 'a', 0.0), (17, 64, 6, 'a', -1.0)),
        seat=(5, 41), seat2=(52, 57),
        flights=(
            {5: ('bank', 5, 37), 6: ('half', 3, 34), 7: ('bank', 1, 31), 8: ('7b', 1, 27), 9: ('7a', 3, 29), 10: ('5a', 8, 32), 11: ('5b', 11, 34), 12: ('4a', 13, 36), 13: ('3a', 15, 37), 14: ('3b', 17, 38), 15: ('3b', 17, 38), 16: ('2a', 18, 39)},
            {20: ('half', -6, 36), 21: ('bank', -5, 32), 22: ('open', -3, 34), 23: ('bank', -1, 31), 24: ('half', 1, 34), 25: ('bank', 2, 35), 26: ('half', 4, 39), 27: ('half', 5, 41), 28: ('open', 5, 41), 29: ('open', 5, 41), 30: ('open', 5, 41), 31: ('open', 5, 41), 0: ('open', 5, 41), 1: ('open', 5, 41), 2: ('half', 5, 41), 3: ('shut', 5, 41), 4: ('half', 5, 41)},
            {26: ('5b', -3, 26), 27: ('5a', 0, 24), 28: ('5b', 3, 26), 29: ('5a', 5, 28), 30: ('5b', 9, 31), 31: ('5a', 12, 32), 0: ('5a', 15, 32), 1: ('4a', 15, 34), 2: ('3a', 15, 36), 3: ('3b', 17, 38), 4: ('3b', 17, 38), 5: ('2a', 18, 39)},
            {13: ('4b', 61, 13), 14: ('4a', 60, 15), 15: ('3a', 60, 17), 16: ('3b', 59, 17), 17: ('3c', 59, 18), 18: ('3c', 59, 18), 19: ('2b', 60, 20)},
            {16: ('4a', 61, 48), 17: ('4b', 60, 45), 18: ('4a', 58, 46), 19: ('3a', 57, 44), 20: ('3b', 56, 43), 21: ('3b', 56, 43), 22: ('2a', 56, 43)},
        ),
    ),
}
# the one on the right-hand flower, in both versions: shut, then slowly open, then shut again
BASKS = {7: 'half', 8: 'open', 9: 'open', 10: 'open', 11: 'open', 12: 'half'}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    cloud(T, *P['clouds'])
    fields(T, P['bands'])
    farm(T, *P['farm'])
    rise(T, P['crest'], P['shade'])
    oak(T, P['oak'])
    uncross(T)
    meadow(T, P['edge'], p)
    for x, foot, tall, kind, lean in P['stems']:
        bluestem(T, x, foot, tall, p, kind, lean)
    hero, guest, *others = P['flights']
    for f in others + [hero]:
        if p in f and len(f[p][0]) == 2:
            monarch(T, *f[p])
    for b in P['bunches']:
        bunch(T, *b, p)
    for kind, x, y, a, b in P['resting']:
        monarch(T, '2s' if a <= p <= b else kind, x, y)
    for i, (kind, x, head, foot) in enumerate(P['flowers']):
        coneflower(T, kind, x, head, foot, p, up=int(i == 2 and 5 < p < 27))          # it springs up a row while nobody sits on it
    for f in (hero, guest):
        if p in f and len(f[p][0]) > 2:
            monarch(T, *f[p])
    x, y = P['seat2']
    monarch(T, BASKS.get(p, 'shut'), x + math.floor(1.2 * breath(x + 4, p) + 0.5), y)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'monarchs')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('mn_day', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
