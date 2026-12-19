"""mussel-kitchen, "Mussels for Supper": a big pot of steamed blue mussels on a farmhouse table, for the Prince Edward Island series on a 64x64 LED panel.

The picture. A wide red enamelled pot stands near us on a scrubbed pine table, heaped above its rim with mussels: blue-black shells at many angles, some shut, some gaping on pearl and plump orange meat, flecked with parsley.
Round it lie a torn loaf, half a lemon, a dish of melted butter and a blue bowl for the empty shells. Behind the table a tabby with a white chest looks on. The window is one whole pane: late sky, a blue bay, a headland and a
strip of red shore under a green field. The steam leans, breaks up and thins as it climbs, and passes behind the food.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A hand comes in from the right, takes the mussel on top of the pile, dips it in the butter and carries it off. The cat sits up, follows it with its
eyes, and lays a paw on the table's edge. The shut mussel that lay underneath opens into the very place and shape of the one that went. The hand comes back with the empty shell and drops it in the bowl, where it settles over the
one on top, into the same place. The cat sits down again and blinks.

The face. The window is wider and higher and its sky is the ground of the clock and the date. Nothing at x 10-54 above row 28 changes: the steam fades out at the window sill.

Helpers: lay_fine (shapes on a grid six times finer, each pixel given whole to one material), valve, back, cup, mussel (a shell at any angle, length and opening), pot, window, dish, hand, cat, steam."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mussel-kitchen'
FRAMES, SPEED = 48, 200
META = {"title": "Mussels for Supper", "category": "creative",
        "description": "A red pot of blue mussels steams on a farmhouse table on Prince Edward Island. A hand dips one in butter, a hopeful cat watches, and the red shore and the bay lie outside the window. "
                       "#pei #seafood #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay (pe_day is safe behind it from step 0.8)
TEXT = ('#08342C', '#5C120E')

# The opener's ramps used here (red_cliffs_cavendish.py), shadow .. full light, 11 steps (0-10), and this kitchen's own.
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red sandstone: violet plum (0-1), plum (2-3), brick (4-5), red rose (6), rose (7-8), lit edge (9-10)
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # shorn gold field, hay and biscuit: plum (0-1), russet (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hay': pk.make_ramp(['#5A3058', '#A05A50', '#DC984C', '#FAC65A', '#FFE28A', '#FFF6CC']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the inside of a mussel shell: violet blue (0-3), lilac blue (4-6), pearl (7-8), white (9-10)
    'pe_supper_pearl': pk.make_ramp(['#22285E', '#4A5494', '#8690CC', '#BCC6E8', '#E8E8F4', '#FFFFFA']),
    # steamed mussel meat: wine (0-1), rust (2-3), orange (4-6), apricot (7-8), cream (9-10)
    'pe_supper_meat': pk.make_ramp(['#5A1A34', '#A8402C', '#E8742C', '#FF9E44', '#FFC87E', '#FFEBC0']),
    # painted board walls, sage mint: blue shade (0-2), sage (3-5), mint (6-8), cream mint (9-10)
    'pe_supper_wall': pk.make_ramp(['#1E5060', '#3C7C7C', '#68A494', '#98C8AC', '#C6E2C2', '#F0F6DC']),
    # a scrubbed pine table: plum (0-1), rose brown (2-4), honey rose (5-7), pale (8-10)
    'pe_supper_table': pk.make_ramp(['#4C2444', '#8A4A54', '#BC7A62', '#E0A882', '#F6D4AC', '#FFF2D8']),
    # a grey-brown tabby: ink plum (0-2), brown (3-4), taupe (5-6), fawn (7-8), cream (9-10)
    'pe_supper_cat': pk.make_ramp(['#2A1838', '#4E3448', '#7E5C60', '#B08C80', '#DCC0A8', '#FFF0DC']),
})
FINE = ('pe_day', 'pe_supper_wall')          # ramps laid in quarter steps; the others in half steps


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


SUN = (0.86, -0.50)                   # toward the sun on the panel (right, down): late in the day on the right, off the panel and a little behind us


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='pe_cloud', sun=1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- solids on a finer grid

S = 6                                 # samples to a pixel, across and down
FY, FX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S


def lay_fine(T, masks, full=0.5):
    """Lay shapes given on the fine grid, [(mask, ramp, step), ...], later ones on top. Each pixel goes whole to the material that covers most of it, or stays as it was if together they cover less than `full`."""
    lab = np.zeros((N * S, N * S), int)
    for i, (on, _, _) in enumerate(masks):
        lab[on] = i + 1
    ys, xs = np.where(lab > 0)
    if not len(ys):
        return
    cells = lab.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    share = np.stack([(cells == i + 1).sum(-1) for i in range(len(masks))])
    best, on = share.argmax(0), share.sum(0) >= full * S * S
    for i, (_, ramp, step) in enumerate(masks):
        T.put(on & (best == i), ramp, step)


# ---- mussels

def valve(x, y, turn, long, wide, side=1):
    """One valve of a mussel shell on the fine grid: hinged at (x, y), pointing `turn` degrees (0 right, 90 down), `long` px long and `wide` px across; a pointed hinge, a blunt far end, one edge (`side`) fuller than the other.
    Returns (inside, share of the way along, share of the way across: -1 to 1, half its width there in px)."""
    a = math.radians(turn)
    c, s = math.cos(a), math.sin(a)
    u = ((FX - x) * c + (FY - y) * s) / long
    v = (-(FX - x) * s + (FY - y) * c) * side
    q = np.clip(u, 0, 1)
    w = wide / 2 * 1.24 * q ** 0.62 * np.sqrt(np.clip(1 - q ** 7, 0, 1))
    half = np.where(v > 0, w * 1.12, w * 0.88)
    return (u > 0) & (u < 1) & (np.abs(v) < half), u, v / np.maximum(half, 1e-6), half


def back(x, y, turn, long, wide, side=1, light=0.0):
    """A valve seen from outside: blue-black, a 1 px sheen along the flank toward the sun, ink at the edge."""
    on, u, n, half = valve(x, y, turn, long, wide, side)
    a = math.radians(turn)
    across = (-math.sin(a) * SUN[0] + math.cos(a) * SUN[1]) * side          # which flank the light falls on
    m = n * (1 if across > 0 else -1)
    out = [(on, 'pe_mussel', 1.0 + light), (on & (m > -0.45), 'pe_mussel', 3.4 + light), (on & (m > 0.12) & (u > 0.16) & (u < 0.94), 'pe_mussel', 5.2 + light),
           (on & (m > 0.30) & (m < 0.80) & (u > 0.34) & (u < 0.80), 'pe_mussel', 7.0 + light)]
    return out


def cup(x, y, turn, long, wide, side=1, meat=True, light=0.0):
    """A valve seen from inside: an ink rim, pearl, and the plump orange meat lying along it, nearer one edge."""
    on, u, n, half = valve(x, y, turn, long, wide, side)
    edge = on & ((1 - np.abs(n)) * half > 0.78) & ((1 - u) * long > 1.0)
    out = [(on, 'pe_mussel', 1.4 + light), (edge, 'pe_supper_pearl', 5.4 + light), (edge & (n > -0.34), 'pe_supper_pearl', 8.2 + light)]
    if meat:
        e = ((u - 0.56) / 0.30) ** 2 + ((n + 0.10) / 0.56) ** 2
        e = np.where(edge, e, 9)
        out += [(e < 1, 'pe_supper_meat', 4.2 + light), ((e < 1) & (n < 0.12), 'pe_supper_meat', 6.4 + light), ((e < 0.62) & (n < -0.18) & (u < 0.62), 'pe_supper_meat', 8.2 + light)]
    return out


def mussel(T, x, y, turn, long=9.0, gap=44.0, kind='cup', side=1, light=0.0, wide=None):
    """One mussel, hinged at (x, y). kind: 'cup' one valve open to us with its meat and the other behind it, seen from outside; 'shut' closed; 'empty' no meat."""
    wide = wide or long * 0.56
    if kind == 'shut':
        lay_fine(T, back(x, y, turn, long, wide, side, light))
    else:
        lay_fine(T, back(x, y, turn - gap * side, long * 0.97, wide * 0.86, -side, light))
        lay_fine(T, cup(x, y, turn, long, wide, side, kind == 'cup', light))


def centred(T, x, y, turn, long, gap=40.0, kind='cup', side=1, light=0.0, wide=None):
    """A mussel given by the middle of its main valve instead of its hinge."""
    a = math.radians(turn)
    mussel(T, x - long / 2 * math.cos(a), y - long / 2 * math.sin(a), turn, long, gap, kind, side, light, wide)


def herb(T, x, y, long=2):
    """A fleck of chopped parsley."""
    T.dot(x, y, 'pe_grass', 6.4)
    if long > 1:
        T.dot(x + 1, y, 'pe_grass', 4.4)
    if long > 2:
        T.dot(x, y + 1, 'pe_grass', 3.4)


# the pile, far ones first: middle of the shell from the middle of the rim (columns, rows), turn, length, opening, kind, fuller side, light
PILE = [
    (-13.5, -3.0, 225, 9, 40, 'shut', 1, -0.4),
    (13.5, -4.0, -55, 9, 40, 'shut', -1, 0.0),
    (-8.0, -10.5, -130, 9.5, 40, 'shut', 1, 0.0),
    (-2.0, -13.5, -105, 9, 40, 'shut', 1, 0.2),
    (10.0, -9.0, -48, 9.5, 40, 'shut', -1, 0.3),
    (-10.8, -5.8, 150, 10.5, 42, 'cup', -1, 0.0),
    (4.0, -6.5, 15, 9.5, 40, 'shut', 1, 0.3),
    (-3.0, -8.0, 72, 10.5, 42, 'cup', -1, 0.0),
    (10.5, -4.5, 32, 10.5, 40, 'cup', 1, 0.0),
    (-4.5, -2.5, -24, 9.5, 34, 'shut', 1, 0.4),
]
NEAR_PILE = [
    (-13.0, 0.2, 62, 8.5, 40, 'shut', 1, 0.0),
    (12.5, 1.0, 130, 9, 40, 'shut', -1, 0.0),
    (-7.5, 1.4, 16, 9.5, 40, 'shut', 1, 0.2),
    (3.0, 0.4, 170, 11, 40, 'cup', -1, 0.0),
]
# the one that is taken, on top of the pile, its hinge to the right; when it is gone the shut one under it opens in its place
PICK = (4.0, -11.5, 198, 10.5, 40, 'cup', -1, 0.2)
FLECKS = [(-7, -3, 3), (6, -7, 2), (-12, -2, 2), (7, -1, 2), (0, -4, 2), (-3, 1, 2)]


def pot(T, x, rim, foot, a, b, heap):
    """A wide enamelled pot: its far rim, the pile (`heap()` lays it), then the belly, the near lip and two loop handles."""
    d = np.hypot((XX - x) / (a + 0.4), (YY - rim) / (b + 0.4))
    for side in (-1, 1):                                                        # the handles, loops at each side
        hx = x + side * (a + 1.4)
        ring = np.hypot((XX - hx) / 3.4, (YY - rim - 4.5) / 2.7)
        T.put((ring < 1.05) & (ring > 0.42) & ((XX - x) * side > a - 1.5), 'pe_berry', 3.0 if side < 0 else 4.6)
        T.put((ring < 1.05) & (ring > 0.42) & ((XX - x) * side > a - 1.5) & (YY < rim + 3.5), 'pe_berry', 4.2 if side < 0 else 6.8)
    T.put(d < 1.06, 'pe_berry', 6.2)
    T.put((np.hypot((XX - x) / (a - 0.8), (YY - rim) / (b - 0.6)) < 1), 'pe_mussel', 0.6)
    heap()
    u = (XX - x) / a
    lip = rim + b * np.sqrt(np.clip(1 - u ** 2, 0, 1))                          # the near half of the rim
    low = foot - 0.5 - 3.2 * (1 - np.sqrt(np.clip(1 - (np.abs(u) / 1.0) ** 6, 0, 1))) - 0.4 * np.abs(u)
    body = (np.abs(u) <= 1.0) & (YY > lip - 0.5) & (YY <= low)
    t = np.arcsin(np.clip(u, -1, 1)) / (math.pi / 2)
    s = np.select([t < -0.78, t < -0.42, t < 0.10, t < 0.40, t < 0.56, t < 0.82], [2.0, 2.8, 3.6, 4.4, 5.2, 4.4], 3.2)
    T.put(body, 'pe_berry', s)
    T.put(body & (t > 0.42) & (t < 0.52) & (YY > lip + 4) & (YY < foot - 6), 'pe_berry', 7.6)
    T.put(body & (YY < lip + 1.5), 'pe_berry', np.where(t > 0.1, 7.4, 5.8))
    T.put(body & (YY >= lip + 1.5) & (YY < lip + 2.5), 'pe_berry', s - 1.6)
    T.put(body & (YY > low - 1.2), 'pe_berry', 1.2)


def window(T, x0, y0, x1, y1, stops, P):
    """One whole pane in a white casing: late sky, the blue bay, a red shore under a green field."""
    inside = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put((XX >= x0 - 2) & (XX <= x1 + 2) & (YY >= y0 - 2) & (YY <= y1 + 2), 'pe_white', 7.6)
    T.put((XX == x0 - 1) & (YY >= y0 - 1) & (YY <= y1 + 1) | (YY == y0 - 1) & (XX >= x0 - 1) & (XX <= x1 + 1), 'pe_white', 4.2)
    V = Tones()
    sky(V, stops)
    h = P['sea']
    if P['cloud']:
        cloud(V, P['cloud'], h - 1)
    V.put(YY >= h, 'pe_sea', whole(np.interp(YY - h, [0, 3, 9], [6.4, 5.0, 3.6]) + 0.9 * (vn(XX / 5, YY * 1.4, 1.0, 3) > 0.62), 1))
    far = np.interp(XX, *zip(*P['head']))                                       # a headland: grass on top, red rock to the water
    sea = h + 1
    V.put((YY >= far) & (YY <= sea), 'pe_cliff', whole(5.6 + 1.2 * (vn(XX, YY * 2, 2.5, 5) - 0.5) - 1.6 * (vn(XX, 0 * XX, 3.0, 9) < 0.32), 1))
    V.put((YY >= far) & (YY < far + 1.5) & (YY <= sea), 'pe_grass', 6.0)
    near = np.interp(XX, *zip(*P['land']))                                      # our side: a strip of red shore, then the field
    V.put(YY >= near, 'pe_cliff', whole(6.6 - 1.6 * (YY - near > 1.4), 1))
    V.put(YY >= near + 2.5, 'pe_grass', whole(5.4 + 1.0 * (vn(XX + YY, YY * 2, 4.0, 6) > 0.55), 1))
    over(T, V, inside)
    T.put((YY >= y1 + 1) & (YY <= y1 + 2) & (XX >= x0 - 3) & (XX <= x1 + 3), 'pe_white', np.where(YY == y1 + 1, 9.0, 4.4))


# crockery on a shelf: a blue jar with a white lid and two stacked cream bowls
JAR = ['.www.', 'bBBBs', 'bbBBs', 'bbBBs', '.bBs.']
CROCK = ['wwwwww', '.wwwv.', 'WWWWWW', '.WWWv.']
JAR_INK = dict(b=('pe_blue', 4.0), B=('pe_blue', 6.6), s=('pe_blue', 5.0), w=('pe_white', 7.4), W=('pe_butter', 8.4), v=('pe_white', 4.6))


# the cat: k coat, b its stripes, w white, p the ear's pink, g eyes, e pupils, n nose, d the coat in shade
CAT = [
    '.k......k...',
    '.kk....kk...',
    '.kpkkkkpkk..',
    '.kkbkkbkkk..',
    'bkgekkgekkk.',
    'kkgekwgekkb.',
    'bkkwwnwwkk..',
    '.kkwwwwwk...',
    '..dkwwwk....',
    '.dkkwwwkk...',
    '.dkbkwwwkk..',
    '.dkkkwwwkk..',
    'ddkbkwwwkkk.',
    'ddkkkwwwkkk.',
    'ddkbkwwwkkk.',
]
CAT_INK = dict(k=('pe_supper_cat', 5.6), b=('pe_supper_cat', 3.4), d=('pe_supper_cat', 3.6), w=('pe_white', 8.6), p=('pe_cliff', 8.0), g=('pe_grass', 8.4), e=('pe_mussel', 0.4), n=('pe_cliff', 6.6))


def cat(T, x, edge, p):
    """A tabby with a white chest behind the table's edge (row `edge`), hoping. At rest it looks at the pot; when the hand comes it sits up and its eyes follow, and while the mussel is dipped a paw comes to the
    table's edge and goes down again; then it blinks once."""
    keen = 4 <= p <= 20
    rows = list(CAT)
    if keen:                                                                    # it sits up by a row
        rows = rows + [CAT[-2]]
    ey = 4
    if p in (26, 27):
        rows[ey], rows[ey + 1] = 'bkkkkkkkkkk.', 'kkbbkwbbkkb.'
    elif 5 <= p <= 8:
        rows[ey], rows[ey + 1] = 'bkgekkgekkk.', 'kkggkwggkkb.'                # up, at the hand over the pile
    T.sprite(rows, x, edge - 1, CAT_INK)
    high = {9: 1, 10: 2, 11: 3, 12: 3, 13: 3, 14: 3, 15: 2, 16: 1}.get(p, 0)
    if high:
        T.sprite(['kkk.', 'kkkk', 'wwww'][:high], x + 6, edge - 2 + high, CAT_INK)


# a torn country loaf: h crust, l its light, c the floury cuts, m shaded crust, d its foot, w crumb, v holes in it
LOAF = [
    '...llll.......',
    '.hlclllchhm...',
    'hhhchhhcmwwm..',
    'hhhhchhmwwvwm.',
    'mhhhchhmwwwwm.',
    'mmhhhmhmwvwwm.',
    '.mmmmmmmwwwm..',
    '..ddddddddd...',
]
LOAF_INK = dict(h=('pe_hay', 4.2), l=('pe_hay', 5.4), c=('pe_hay', 8.4), m=('pe_hay', 2.8), d=('pe_hay', 1.2), w=('pe_cloud', 7.6), v=('pe_cloud', 5.6))
# half a lemon, its cut side up: y peel, w pith, v the walls between the segments, f flesh, o peel in shade
LEMON = [
    '...yyyyy...',
    '.yywwwwwyy.',
    'yywffvffwyy',
    'ywffvffffwy',
    'ywvffvffvwy',
    'ywfvvwvvffy',
    'ywffvffffwy',
    'oywfvffvwyo',
    '.ooyyyyyoo.',
    '...ooooo...',
]
LEMON_INK = dict(y=('pe_butter', 5.4), w=('pe_butter', 10), f=('pe_butter', 6.6), v=('pe_butter', 8.4), o=('pe_butter', 3.4))


def dish(T, x, y, a, b, deep, ramp, step, fill=None):
    """A round dish seen a little from above: outside, pale lip, and what is in it as (ramp, step)."""
    u = (XX - x) / a
    lip = y + b * np.sqrt(np.clip(1 - u ** 2, 0, 1))
    T.put((np.abs(u) <= 1) & (YY > y) & (YY <= lip + deep * np.sqrt(np.clip(1 - u ** 4, 0, 1))), ramp, np.where(u > 0.3, step, step - 1.8))
    T.put(np.hypot(u, (YY - y) / b) < 1.05, ramp, step + 2.0)
    if fill:
        T.put(np.hypot((XX - x) / (a - 1.2), (YY - y) / (b - 0.8)) < 1, *fill)


# the hand, from the right, its fingertips at the lower left: l lit, s skin, z shaded, d the dark between the fingers
HAND = [
    '...lllll...',
    '.llssssssl.',
    'lssssssssss',
    'sssdssdssss',
    'ss.dss.dssz',
    'sz..sz.zzz.',
    'sz..z......',
]
SKIN = 5.6
HAND_INK = dict(l=('pe_skin', SKIN + 1.4), s=('pe_skin', SKIN), z=('pe_skin', SKIN - 1.6), d=('pe_skin', SKIN - 2.6))


def hand(T, x, y, tilt=-22):
    """The hand and forearm, fingertips at (x, y): a bare wrist, a rolled cuff and a blue sleeve running off the panel to the right, a little uphill."""
    ax, ay = x + 8, y - 4.0
    a = math.radians(tilt)
    u, v = (XX - ax) * math.cos(a) + (YY - ay) * math.sin(a), -(XX - ax) * math.sin(a) + (YY - ay) * math.cos(a)
    for lo, hi, half, ramp, step in ((0, 7, 2.2, 'pe_skin', SKIN), (6, 9, 3.2, 'pe_blue', 7.4), (9, 60, 3.0, 'pe_blue', 4.6)):
        on = (u >= lo) & (u < hi) & (np.abs(v) <= half)
        T.put(on, ramp, np.where(v < -half + 1.2, step + 1.2, np.where(v > half - 1.3, step - 1.6, step)))
    T.sprite(HAND, int(round(x)), int(round(y)), HAND_INK)


def held(T, x, y, turn, long, kind):
    """The mussel in the fingers, its hinge at the fingertips."""
    mussel(T, x + 0.6, y - 0.4, turn, long, 28, kind, PICK[6], PICK[7])


PLAN = {
    True: dict(pot=(29, 38, 58, 16.6, 4.4), edge=39, k=1.0, win=(5, 3, 43, 17), sky=[(2, 0.5), (8, 2.5), (11, 5.0)], sea=10, cloud=[(6, 8, 3), (11, 7, 4), (16, 8, 2.6)], head=[(0, 99), (28, 99), (29, 10), (32, 9), (40, 7), (45, 7)],
               land=[(0, 12), (8, 13), (18, 15), (30, 16), (45, 16)], cat=(0, 39), loaf=(-2, 52), lemon=(2, 62), butter=(56.5, 42, 5.8, 2.2, 3.2), bowl=(54.8, 55, 9.4, 3.2, 5.6),
               steam=[(-4, 0.10, 2.8, 3), (3, 0.34, 3.8, 40), (10, 0.40, 2.8, 77)], rise=34, start=-13, tilt=-22, lift=1.0, shelf=(50, 12)),
    False: dict(pot=(31, 51, 70, 15.6, 4.0), edge=46, k=0.92, win=(12, 2, 51, 29), sky=[(0, 0.5), (4, 1.0), (14, 1.5), (23, 2.75), (26, 5.5)], sea=25, cloud=[], head=[(0, 99), (36, 99), (37, 25), (42, 24), (52, 23)],
                land=[(0, 26), (16, 26), (26, 27), (40, 28), (52, 28)], cat=(0, 46), loaf=(-3, 55), lemon=(0, 64), butter=(56, 49, 5.8, 2.2, 3.2), bowl=(55, 59.4, 9.4, 3.2, 5.6),
                steam=[(-6, 0.06, 3.0, 3), (3, 0.30, 3.6, 40), (10, 0.22, 2.2, 77)], rise=16, start=-10, tilt=-10, lift=0.4, ceiling=28, shelf=(56, 14)),
}


def hinge(P):
    """Where the hinge of the mussel that is taken lies on the panel."""
    x, rim = P['pot'][:2]
    dx, dy, turn, long = PICK[:4]
    a, k = math.radians(turn), P['k']
    return x + dx * k - long * k / 2 * math.cos(a), rim + dy * k - long * k / 2 * math.sin(a)


def story(P, p):
    """The pose p of the story: (fingertips or None, what they hold or None, its turn, how far the new mussel has opened (None: the first one is there), the falling shell's place or None)."""
    hx, hy = hinge(P)
    bx, by = P['butter'][:2]
    wx, wy = P['bowl'][:2]
    turn, r = PICK[2], P['lift']
    go = {3: (66, hy - 7), 4: (58, hy - 6 * r), 5: (51, hy - 5 * r), 6: (hx + 3, hy - 3 * r), 7: (hx, hy), 8: (hx + 2, hy - 4 * r), 9: (hx + 8, hy - 3 * r), 10: (bx - 1, by - 13), 11: (bx + 1, by - 8), 12: (bx + 1, by - 8), 13: (bx + 1, by - 12), 14: (bx + 2, by - 16),
          15: (bx + 5, by - 19), 18: (wx + 4, wy - 16), 19: (wx + 4, wy - 12), 20: (wx + 5, wy - 13), 21: (wx + 9, wy - 18)}
    turns = {8: 185, 9: 170, 10: 130, 11: 112, 12: 112, 13: 105, 14: 80, 15: 62, 18: 122}
    tip = go.get(p)
    what = 'cup' if 8 <= p <= 15 else 'empty' if p in (18, 19) else None
    opened = None if p < 8 or p >= 17 else {8: 0, 9: 0, 10: 0, 11: 0.0, 12: 0.3, 13: 0.3, 14: 0.65, 15: 0.65, 16: 1.0}[p]
    fall = {20: (wx - 2.5, wy - 6.5), 21: (wx - 2.5, wy - 2.6)}.get(p)
    return tip, what, turns.get(p, 150), opened, fall


def top_of_pile(T, P, opened):
    """The mussel on top: None: the first one, whole; else the one beneath it, 0 shut to 1 open and lying just where the first one lay."""
    x, rim = P['pot'][:2]
    k = P['k']
    dx, dy, turn, long, gap, kind, side, light = PICK
    if opened == 0:
        centred(T, x + dx * k, rim + (dy + 2) * k, turn, long * k, gap, 'shut', side, light)
    else:
        o = 1.0 if opened is None else opened
        centred(T, x + dx * k, rim + (dy + 2 * (1 - o)) * k, turn, long * k, 12 + (gap - 12) * o, kind, side, light, wide=long * k * 0.56 * (0.5 + 0.5 * o))


def pile(T, P, opened):
    x, rim, _, _, _ = P['pot']
    k = P['k']
    T.put((np.hypot((XX - x) / (15.5 * k), (YY - rim) / (11 * k)) < 1) & (YY <= rim), 'pe_mussel', 1.0)
    for dx, dy, turn, long, gap, kind, side, light in PILE:
        centred(T, x + dx * k, rim + dy * k, turn, long * k, gap, kind, side, light)
    top_of_pile(T, P, opened)
    for dx, dy, turn, long, gap, kind, side, light in NEAR_PILE:
        centred(T, x + dx * k, rim + dy * k, turn, long * k, gap, kind, side, light)
    for dx, dy, long in FLECKS:
        herb(T, int(round(x + dx * k)), int(round(rim + dy * k)), long)


def empties(T, P, fall):
    """The bowl of empty shells; the one that falls settles over the top one, into the same place."""
    x, y, a, b, deep = P['bowl']
    dish(T, x, y, a, b, deep, 'pe_blue', 5.4, ('pe_blue', 2.6))
    was = T.step.copy(), T.name.copy()
    centred(T, x + 4.0, y - 1.4, -40, 8, 40, 'shut', -1)
    centred(T, x + 4.5, y + 0.6, 20, 7, 40, 'shut', 1)
    centred(T, x - 2.5, y - 0.6, 200, 9, 26, 'empty', 1, -1.0)
    if fall:
        centred(T, *fall, 200, 9, 26, 'empty', 1, -1.0)
    lip = y + b * np.sqrt(np.clip(1 - ((XX - x) / a) ** 2, 0, 1))
    back_ = (YY > lip - 1) & (YY >= y)
    T.step[back_], T.name[back_] = was[0][back_], was[1][back_]


PUFFS = 6


def steam(im, P, p, clear):
    """Steam off the pile: puffs that leave it one after another along two wavering, leaning lines, swelling, breaking up and thinning as they climb. Each pixel is mixed toward a pale tint of what lies under it, at most 0.70. clear: where it lies behind (the pile and whatever is nearer)."""
    x, rim = P['pot'][:2]
    k = P['k']
    thick = np.zeros((N, N))
    for i in range(PUFFS):
        for j, (dx, lean, size, seed) in enumerate(P['steam']):
            age = (p / BEATS + (i + 0.37 * j) / PUFFS) % 1.0
            h = P['rise'] * age
            y = rim + P['start'] - h
            cx = x + dx + lean * h + (0.8 + 2.2 * age) * math.sin(h / 4.6 + 1.9 * j + 2 * math.pi * p / BEATS)
            r = size * (0.55 + 0.95 * age)
            d = np.hypot((XX - cx) / r, (YY - y) / (1.5 * r)) + 0.8 * (vn(XX + 9 * i, YY + h + 5 * i, 3.2, seed + i) - 0.5)
            thick += np.clip(1.25 - d, 0, 1) * math.sin(math.pi * min(1, age * 1.02) ** 0.6) ** 1.2
    s = np.round(np.clip(thick, 0, 1) * 5) / 5 * 0.70
    if 'ceiling' in P:
        s = s * np.clip((YY - P['ceiling']) / 2, 0, 1)
    s = np.where(clear, 0, s)
    tint = im * 0.25 + np.array([246, 240, 244]) * 0.75
    return im * (1 - s[..., None]) + tint * s[..., None]


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    E = P['edge']
    T.put(YY < N, 'pe_supper_wall', whole(4.3 - 0.8 * (XX % 8 == 5) + 0.02 * (XX - 32), 2))
    window(T, *P['win'], P['sky'], P)
    T.put(YY >= E, 'pe_supper_table', whole(5.8 + 0.8 * (vn(XX / 9.0, YY, 1.0, 4) - 0.5) - 1.4 * np.isin(YY, (E + 5, E + 12, E + 20)), 2))
    T.put(YY == E, 'pe_supper_table', 8.0)
    sx, sy = P['shelf']
    T.put((XX >= sx) & (YY == sy), 'pe_supper_table', 8.0)
    T.put((XX >= sx) & (YY == sy + 1), 'pe_supper_table', 3.4)
    T.sprite(JAR, sx + 1, sy - 1, JAR_INK)
    if art:
        T.sprite(CROCK, sx + 8, sy - 1, JAR_INK)
    cat(T, *P['cat'], p)
    tip, what, turn, opened, fall = story(P, p)
    T.sprite(LOAF, *P['loaf'], LOAF_INK)
    x, rim, foot, a, b = P['pot']
    T.put((np.hypot((XX - x + 3) / (a + 2), (YY - foot + 0.5) / 2.6) < 1) & (YY > E), 'pe_supper_table', 3.0)
    pot(T, x, rim, foot, a, b, lambda: pile(T, P, opened))
    T.sprite(LEMON, *P['lemon'], LEMON_INK)
    dish(T, *P['butter'], 'pe_white', 6.4, ('pe_butter', 6.6))
    empties(T, P, fall)
    T2 = Tones()
    if tip:
        if what:
            held(T2, *tip, turn, PICK[3] * P['k'], what)
        hand(T2, *tip, P['tilt'])
        if p in (11, 12):                                                       # its tip is under the butter
            T2.step[YY > P['butter'][1] + 0.5] = -1
    return T, T2


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T, near = scene(art, p)
    T.lay(im)
    food = np.isin(T.name, [T.names.index(n) for n in ('pe_mussel', 'pe_supper_pearl', 'pe_supper_meat', 'pe_berry')]) & (YY > PLAN[art]['win'][3] + 1)
    im = steam(im, PLAN[art], p, food)
    near.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('pe_day', i / 10))) for t in TEXT for i in range(8, 101)) >= 4.55
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
