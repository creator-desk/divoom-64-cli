"""lunenburg-waterfront: an old wooden schooner at the wharf in front of red waterfront buildings at sunrise.

The picture. The sun has just come up on the left, off the panel. A long low dark green schooner with one pale line lies at a timber wharf, her bow and long bowsprit to the light, two raked masts, her sails furled
along booms that meet the masts low and only from behind. She is a plain ship of our own, and copies none. Behind her stand big plain wooden buildings, deep red and one in ochre, their steep gables to the water at
unlike heights. A strip of wharf shows between hull and walls, so that the ship does not seem to carry the houses. The still harbour holds it all upside down in level pieces, peach and rose to the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A gull stands on a mooring post. Someone rows across the harbour; the ripple breaks the reflections, which mend behind it, and the
schooner pitches by a pixel. The gull goes up, circles and comes back; a light comes on in a loft and goes out again.

How the loop closes: the rowing boat comes in from the left and is gone on the right, so there is never a second one; everything else returns to its place.

The face. The ship lies to the right of the text, smaller, with her masts beside it on plain sky and the rest of the waterfront below it. Nothing at x 10-54 above row 28 changes.

Helpers to copy: building (a gable front with its long sunlit wall and roof going back), wharf, schooner with furled and stroke, pieces and harbour (a broken mirror in level pieces), wake, gull, ROW (the rowing boat).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lunenburg-waterfront'
FRAMES, SPEED = 48, 200
META = {"title": "Lunenburg", "category": "creative",
        "description": "Sunrise at Lunenburg, Nova Scotia: an old wooden schooner lies at the wharf before tall red and ochre waterfront buildings, a gull circles, and a "
                       "rowing boat crosses their reflections. #novascotia #lunenburg #pixelart"}
TEXT = ('#2C0E58', '#620A2C')         # the series' day pair: a clock in deep lupin violet, a date in mailbox wine
TEXT_MIN_LUMA = 0.32                  # every pixel behind the text has at least this relative luminance

# The ramps: shadow .. full light, 11 steps (0-10). The first two are this design's own, the others are the series'.
pk.register_ramps({
    # sunrise sky: soft blue (0-2), pale lilac (3-4), rose (5-6), peach (7-8), pale gold (9-10); every step is safe behind TEXT
    'ns_lunenburg_sky': pk.make_ramp(['#74A4E2', '#9CBCF0', '#CCC4EE', '#F8BECC', '#FFC49C', '#FFE6B0']),
    # still harbour water under that sky: ink blue (0-2), blue (3-4), periwinkle (5-6), rose lilac (7-8), peach shine (9-10)
    'ns_lunenburg_water': pk.make_ramp(['#142858', '#24488A', '#4670B8', '#8C94D4', '#E0A8C8', '#FFD0A8']),
    # soft June day sky: sea blue (0-2), pale blue (3-4), silver lilac (5-6), pearl rose (7-8), cream (9-10)
    'ns_day': pk.make_ramp(['#6CA2E2', '#92C0F0', '#BAD8F6', '#DEE4F6', '#F8E4E8', '#FFF2DA']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # spruce: ink violet (0-1), blue spruce (2-3), spruce (4-5), light green (6-7), sunlit tips (8-10)
    'ns_spruce': pk.make_ramp(['#121C4C', '#143C5C', '#1C605C', '#40885C', '#8CB86C', '#E8E29C']),
    # weathered shingle: violet (0-2), silver violet (3-5), silver (6-7), sunlit (8-10)
    'ns_shingle': pk.make_ramp(['#2C2858', '#544C80', '#8678A8', '#B4A4C0', '#E4CCCC', '#FFF2DA']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
})
FINE = ('ns_lunenburg_sky',)          # laid in quarter steps; the others in half steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


def sky(T, stops, glow=None, ramp='ns_day'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the waterfront

def building(T, x0, x1, foot, eave, peak, ramp, side=0, light=0.0, panes=(), doors=()):
    """A big plain wooden building, its steep gable end to the water: front columns x0..x1, its foot, eave and peak rows. side: columns of its long wall seen on the left, in the sun, with the roof going back above it.
    panes: small windows, doors: dark loft doors, each (column from x0, row, width, height)."""
    mid = (x0 + x1) / 2
    rise = np.abs(XX - mid) / ((x1 - x0) / 2 + 0.5) * (eave - peak)
    front = (XX >= x0) & (XX <= x1) & (YY <= foot) & (YY >= np.round(peak + rise))
    if side:
        back = (YY >= peak) & (YY <= eave) & (XX >= x0 - side + (eave - YY) / (eave - peak) * (mid - x0)) & (XX <= mid)
        T.put(back & ~front, 'ns_roof', whole(6.2 - 1.0 * ((YY - peak) % 3 == 2), 2))
        wall = (XX >= x0 - side) & (XX < x0) & (YY > eave) & (YY <= foot)
        T.put(wall, ramp, 6.4 + light - 0.5 * ((YY - eave) % 3 == 0))
    s = 4.2 + light - 0.5 * ((YY - eave) % 3 == 0) - 0.6 * (XX > mid + (x1 - x0) * 0.22) - 0.8 * (YY >= foot - 1)
    T.put(front, ramp, whole(s, 2))
    edge = front & (YY <= np.round(peak + rise) + 1) & (YY <= eave + 1)
    T.put(edge & (XX < mid), 'ns_roof', 7.6)
    T.put(edge & (XX >= mid), 'ns_roof', 2.6)
    for q, y, w, h in doors:
        T.put((XX >= x0 + q) & (XX < x0 + q + w) & (YY >= y) & (YY < y + h), 'ns_roof', 1.6)
        T.put((XX == x0 + q) & (YY >= y) & (YY < y + h), ramp, 2.6 + light)
    for q, y, w, h in panes:
        T.put((XX >= x0 + q) & (XX < x0 + q + w) & (YY >= y) & (YY < y + h), 'ns_roof', 2.0)
        T.put((XX >= x0 + q) & (XX < x0 + q + w) & (YY == y + h), 'ns_white', 6.5)


def wharf(T, x0, x1, deck, water, posts, foot):
    """The timber wharf: a sunlit edge of planks, a beam in shade, and posts of unlike width standing in dark water."""
    T.put((XX >= x0) & (XX <= x1) & (YY > deck) & (YY <= water), 'ns_roof', 0.6)
    for x, w in posts:
        T.put((XX >= x) & (XX < x + w) & (YY > deck) & (YY <= water), 'ns_wharf', np.where(XX == x, 5.5, 3.0))
    T.put((XX >= x0 + (deck - YY)) & (XX <= x1) & (YY > foot) & (YY < deck), 'ns_wharf', whole(5.6 - 1.0 * (YY == foot + 1) + 0.6 * (vn(XX, 3 * YY, 3.0, 7) > 0.55), 2))
    T.put((XX >= x0) & (XX <= x1) & (YY == deck), 'ns_wharf', whole(7.5 - 1.0 * (vn(XX, 0 * XX, 1.4, 5) > 0.6), 2))
    T.put((XX >= x0) & (XX <= x1) & (YY == deck + 1), 'ns_wharf', 3.5)


BARREL = ['.qpo.', 'spnlk', 'mlkjj', 'spnlk', 'qonlj']
COIL = ['.rqp..', 'spqonm', 'mlmlk.']


def stroke(T, a, b, ramp, step, wide=1, taper=None, shade=1.6):
    """A straight spar or rope from a to b (column, row), steep ones a pixel to a row and flat ones a pixel to a column. wide: its pixels across, taper: from how far along it is one pixel; its far side is darker."""
    (xa, ya), (xb, yb) = a, b
    steep = abs(yb - ya) >= abs(xb - xa)
    n = int(round(max(abs(yb - ya), abs(xb - xa))))
    for i in range(n + 1):
        u = i / max(1, n)
        x, y = math.floor(xa + (xb - xa) * u + 0.5), math.floor(ya + (yb - ya) * u + 0.5)
        for w in range(1 if taper is not None and u > taper else wide):
            T.dot(x + (w if steep else 0), y + (0 if steep else w), ramp, step - shade * w)


def furled(T, a, b, deep):
    """A sail furled along its boom from the mast a to the boom's end b (column, row of the boom): a soft cream roll, lumpy on top, tied every few columns, thinning to its end, with the lowered gaff's end lying in it."""
    (xa, ya), (xb, yb) = a, b
    for x in range(xa, xb + 1):
        u = (x - xa) / (xb - xa)
        y = math.floor(ya + (yb - ya) * u + 0.5)
        tie = (x - xa) % 5 == 4
        h = max(1, y - math.floor(ya - deep + (yb - 1 - ya + deep) * u + 0.5))
        if u < 0.9:
            for j in range(h):
                ramp, step = ('ns_shingle', 9.6) if j == h - 1 else ('ns_shingle', 8.4) if j else ('ns_shingle', 6.0)
                T.dot(x, y - 1 - j, ramp, step - (3.0 if tie else 0))
        T.dot(x, y, 'ns_wharf', 4.0 if u < 0.94 else 7.0)


def schooner(T, S, tilt=0.0):
    """The schooner, a plain one of our own, her bow to the left: a long low dark green hull with one pale line, a long bowsprit, two raked masts and her sails furled along the booms. tilt: rows her bow rides
    higher and her stern lower, spread evenly along her, so that she pitches as one; the masts stand. Nothing crosses a mast: the booms meet it low and only from behind."""
    x0, x1 = S['sheer'][0][0], S['sheer'][-1][0]

    def ride(x, y):
        return y - tilt * ((x0 + x1) / 2 - x) / ((x1 - x0) / 2)

    m = [(x, ride(x, y)) for x, y in S['sheer']]
    top = np.round(curve(m, XX))
    line = S['line']
    xa, xb = m[0][0], m[-1][0]
    keel = poly([(x, ride(x, y) if y < line else y) for x, y in S['body']])
    for a, b in S['stays']:
        stroke(T, a, b, 'ns_roof', 4.5)
    for a, b, w in S['masts']:
        stroke(T, a, b, 'ns_wharf', 8.0, 2, w, shade=4.0)
    for a, b, deep in S['sails']:
        furled(T, (a[0], ride(*a)), (b[0], ride(*b)), deep)
    for x, y, w, h in S['cabins']:
        T.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'ns_wharf', np.where(XX == x, 9.0, 7.0))
        T.put((XX >= x) & (XX < x + w) & (YY == y), 'ns_white', 8.5)
    hull = keel & (XX >= xa) & (XX <= xb) & (YY >= top) & (YY <= line)
    u = (XX - xa) / (xb - xa)
    T.put(hull, 'ns_spruce', whole(np.clip(3.6 - 1.8 * u - 0.22 * (YY - top), 0.8, 5), 2))
    T.put(hull & (YY == top), 'ns_spruce', 5.0)
    T.put(hull & (YY == top + 1), 'ns_white', np.where(u < 0.55, 8.5, 7.0))
    T.put(hull & (YY == line), 'ns_red', 2.5)
    stroke(T, *(tuple((x, ride(x, y))) for x, y in S['sprit']), 'ns_wharf', 7.5, 2, 0.45, shade=3.5)
    for x, y, h in S['jib']:
        for j in range(h):
            T.dot(x, math.floor(ride(x, y) + 0.5) - j, 'ns_white', 9.2 if j == h - 1 else 6.0)


# ---- the gull, the rowing boat

GULL = {'stand': ['.ww...', 'yww...', '.wwgg.', '..wggk', '...o..'],
        'up': ['..k....', '..gg...', '...gw.k', 'ywwwwg.', '...ww..'],
        'glide': ['.......', 'k......', '.ggw..k', 'ywwwwg.', '...ww..'],
        'down': ['.......', '.......', 'ywwww..', '..gwwgg', '.gg...k', 'k......']}
GULL_INKS = dict(w=('ns_white', 9.4), g=('ns_white', 4.0), k=('ns_roof', 1.4), y=('ns_ochre', 5.0), o=('ns_ochre', 3.5))

# the rowing boat, heading right, her rower facing the stern: w rail, r planks, d planks in shade, h hair, s skin, c coat, e coat in shade, o oar, b blade
ROW = {0: ['..hh..........', '.ssh..........', '..cc..........', '..cce.........', 'ssccce.......w', 'wwwwwwwwwwwwwr', '.rrrorrrrrrrr.', '..dodddddddd..', '..o...........', 'bb............'],
       1: ['....hh........', '...ssh........', '...cce........', '...cce........', '..sscce......w', 'wwwwwwwwwwwwwr', '.rrrrrorrrrrr.', '..dddddodddd..', '........o.....', '.........bb...']}
ROW_INKS = dict(w=('ns_white', 9.2), r=('ns_white', 6.5), d=('ns_white', 2.5), h=('ns_roof', 0.4), s=('ns_skin', 7.0), c=('ns_ochre', 7.0), e=('ns_ochre', 4.0), o=('ns_wharf', 4.0), b=('ns_wharf', 8.5))
LONG = 14
OUT = (4, 30)                                                       # the poses in which the rowing boat crosses: 3 px a pose


def row_x(p):
    return -LONG + 1 + 3 * (p - OUT[0])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 1.0), (16, 3.0), (24, 5.5), (30, 7.75), (35, 9.0)], glow=(-4, 33, 22, 2.0, 0.5),
        far=35, coast=[(0, 31), (3, 30), (6, 30.6), (9, 32), (13, 32.6), (20, 33)], foot=33, back=44, press=1.35, deep=1.8, skip=5,
        mist=[(0, 34, 6, 9.0), (6, 34, 5, 7.5), (2, 35, 7, 7.5)],
        builds=[dict(x0=17, x1=26, eave=23, peak=16, ramp='ns_red', side=4, panes=[(6, 25, 2, 3)]),
                dict(x0=57, x1=69, eave=20, peak=13, ramp='ns_red', light=-0.5, panes=[(2, 23, 2, 3)]),
                dict(x0=27, x1=37, eave=24, peak=17, ramp='ns_ochre', light=0.5, panes=[(6, 24, 2, 3)]),
                dict(x0=42, x1=56, eave=18, peak=8, ramp='ns_red', side=4, panes=[(5, 24, 2, 3), (10, 22, 2, 3)], doors=[(6, 14, 4, 4)])],
        loft=(48, 14, 4, 4),
        wharf=dict(x0=7, x1=63, deck=37, water=44, posts=[(7, 2), (12, 1), (62, 2)]),
        barrels=[(59, 36)], coils=[(19, 35)], pile=(58, 45, 54), perch=(59, 44),
        ring=[(59, 43), (56, 37), (57, 28), (60, 19), (61, 11), (58, 6), (53, 5), (58, 9), (60, 20), (59, 32), (59, 43)],
        ship=dict(sheer=[(12, 35), (20, 37.4), (30, 39), (42, 39), (51, 37.6), (56, 36.6)], line=45,
                  body=[(11.5, 34), (13.6, 38), (17.0, 42), (22, 45.9), (47, 45.9), (52, 41.6), (55.6, 39.4), (56.6, 34)],
                  sprit=((13, 35), (0, 29)), jib=[(4, 29, 1), (5, 29, 2), (6, 30, 2), (7, 30, 2), (8, 31, 2), (9, 31, 2), (10, 32, 1)],
                  masts=[((25, 38), (29, 5), 0.6), ((40, 38), (45, 2), 0.6)], stays=[((29, 8), (1, 29))],
                  sails=[((28, 32), (38, 31), 4), ((43, 32), (58, 30), 5)], cabins=[(31, 37, 6, 3)]),
        row=58),
    False: dict(
        sky=[(0, 0.0), (14, 1.0), (24, 3.0), (32, 6.0), (40, 9.0)], glow=(-4, 38, 20, 1.6, 0.5),
        far=40, coast=[(0, 36.8), (4, 35.6), (8, 36.2), (13, 37.4), (20, 38.4)], foot=42, back=47, press=1.6, deep=1.8, skip=2,
        mist=[(0, 39, 6, 9.0), (6, 39, 5, 7.5), (2, 40, 7, 7.5)],
        builds=[dict(x0=18, x1=26, eave=35, peak=29, ramp='ns_red', side=4, panes=[(4, 35, 2, 2)]),
                dict(x0=27, x1=34, eave=34, peak=28, ramp='ns_ochre', light=0.5, panes=[(2, 35, 2, 2)]),
                dict(x0=35, x1=47, eave=33, peak=26, ramp='ns_red', light=-0.5, side=0, panes=[(4, 34, 2, 3)]),
                dict(x0=51, x1=65, eave=27, peak=17, ramp='ns_red', side=4, panes=[(2, 30, 2, 3), (8, 32, 2, 3)], doors=[(6, 23, 3, 4)])],
        loft=(57, 23, 3, 4),
        wharf=dict(x0=12, x1=63, deck=43, water=47, posts=[(12, 2), (17, 1), (22, 1), (26, 1)]),
        barrels=[(14, 42)], coils=[(21, 42)], pile=(4, 50, 58), perch=(5, 49),
        ring=[(5, 48), (10, 44), (16, 39), (13, 35), (6, 31), (5, 23), (4, 14), (3, 20), (3, 30), (4, 40), (5, 48)],
        ship=dict(sheer=[(28, 40), (34, 42.2), (42, 43.4), (51, 43.4), (58, 42), (62, 41)], line=48,
                  body=[(27.5, 39), (29.4, 43), (32, 46), (36, 48.9), (55, 48.9), (59, 45), (61.6, 43), (62.6, 39)],
                  sprit=((29, 40), (15, 34)), jib=[(19, 34, 1), (20, 34, 2), (21, 35, 2), (22, 35, 2), (23, 36, 2), (24, 36, 1)],
                  masts=[((41, 42), (47, 10), 0.33), ((52, 42), (58, 6), 0.5)], stays=[],
                  sails=[((43, 39), (50, 38), 3), ((54, 39), (63, 37), 3)], cabins=[(45, 41, 4, 2)]),
        row=58),
}


_STILL = {}


def still(art):
    """What never moves: (sky and far shore; buildings and wharf; the same without windows and doors, for the water, where two dark panes would be a pair of eyes)."""
    if art not in _STILL:
        P, A, B, R = PLAN[art], Tones(), Tones(), Tones()
        sky(A, P['sky'], P['glow'], 'ns_lunenburg_sky')
        crest = np.round(curve(P['coast'], XX))
        A.put((XX <= P['coast'][-1][0]) & (YY >= crest) & (YY < P['far']), 'ns_fog', np.where(YY == P['far'] - 1, 5.0, 1.0))
        for b in P['builds']:
            building(B, foot=P['foot'], **b)
            building(R, foot=P['foot'], **dict(b, panes=(), doors=()))
        for W in (B, R):
            wharf(W, foot=P['foot'], **P['wharf'])
        for x, y in P['barrels']:
            B.sprite(BARREL, x, y, {c: ('ns_wharf', i) for i, c in enumerate('jklmnopqrs')})
        for x, y in P['coils']:
            B.sprite(COIL, x, y, {c: ('ns_wharf', i) for i, c in enumerate('jklmnopqrs')})
        _STILL[art] = A, B, R
    return _STILL[art]


def wake(P, p):
    """What the rowing boat does to the water at pose p: (how far each pixel's reflection is thrown sideways, the lift of the two thin arms of its wake)."""
    back = row_x(p) + 3 - XX                                         # how far behind the boat's stern
    age = back / 3.0
    side = YY - P['row'] + 1
    arm = 1.0 + 0.28 * back
    inside = (back > -8) & (np.abs(side) <= arm + 1.5) & (age < 20)
    throw = np.where(inside, np.round(3.2 * np.exp(-np.maximum(age, 0) / 8.0) * np.sin(YY * 2.6 + 0.4)), 0)
    edge = (np.abs(np.abs(side) - arm) < 0.5) & (back > 0) & (back < 30)
    return throw.astype(int), np.where(edge, 3.0 * (1 - back / 30), 0)


def pieces(seed):
    """Every row of still water cut into level pieces of 5 to 12 px: (how far each is shifted, a number 0..1 by which it is kept), the same at every pose."""
    off, keep = np.zeros((N, N)), np.zeros((N, N))
    for y in range(N):
        x, i = -int(9 * _hash(float(y), 1.0, seed)), 0
        while x < N:
            long = 5 + int(8 * _hash(float(y), float(i), seed + 1))
            a = slice(max(0, x), max(0, x + long))
            off[y, a], keep[y, a] = _hash(float(y), float(i), seed + 2) - 0.5, _hash(float(y), float(i), seed + 3)
            x, i = x + long, i + 1
    return off, keep


OFF, KEEP = pieces(6)


def seen(W, row, c, ramps=('ns_red', 'ns_ochre', 'ns_spruce')):
    """The colour a pixel of a painting has in the water: paint stays its own colour, a little darker; everything else goes along the water's ramp by its brightness. None where the painting has nothing."""
    if row < 0 or W.step[row, c] < 0:
        return None
    name, step = W.names[W.name[row, c]], W.step[row, c]
    if name in ramps:
        return name, step - 1.0
    im = colours(name, np.array(step)) @ np.array([0.299, 0.587, 0.114]) / 255
    return 'ns_lunenburg_water', 0.6 + 7.5 * im


def harbour(T, B, S, P, p, throw, lift):
    """The still harbour: the sunrise turned over, peach on the left and blue near us, and in it the ship, then the buildings, each about its own waterline, in level pieces with plain water between them."""
    far, back, line = P['far'], P['back'], P['ship']['line']
    for y in range(far, N):
        sway = int(round(0.9 * math.sin(2 * math.pi * p / BEATS + (y // 2) * 1.7))) if y > line + 3 else 0
        for x in range(N):
            if B.step[y, x] >= 0 and y <= back or S.step[y, x] >= 0 and y <= line:
                continue
            u = (y - far) / (N - far)
            s = 9.4 - 6.2 * u ** 0.75 - 2.4 * x / N * (1 - u * 0.5)
            s += 0.9 * (vn(np.array((x + sway) / 7.0), np.array(float(y)), 1.0, 4) > 0.6)
            hit, v = None, 0.0
            if y > back:
                v = (y - back) / (N - back)
                q = min(N - 1, max(0, x + sway + int(throw[y, x])))
                c = min(N - 1, max(0, q + int(round(OFF[y, q] * 5.0 * v))))
                if KEEP[y, q] > 0.46 * v:
                    if y > line:
                        hit = seen(S, line - 1 - int((y - line - 1) * P['deep']), c)
                    hit = hit or seen(B, back - P['skip'] - int((y - back - 1) * P['press']), c)
            name, step = hit or ('ns_lunenburg_water', s)
            if lift[y, x] > 0.4:
                name, step = 'ns_lunenburg_water', 5.5 + lift[y, x]
            T.dot(x, y, name, whole(step, 2))
        if y > back:                                                 # no lone pixels: each takes the colour on its left
            for x in range(1, N - 1):
                a, b, c = ((T.name[y, q], T.step[y, q]) for q in (x - 1, x, x + 1))
                if a != b != c:
                    T.name[y, x], T.step[y, x] = a


# the story by pose: how far her bow rides up when the rowing boat's ripple reaches it, the light in the loft
ROCK = {13: 0.4, 14: 0.8, 15: 1.0, 16: 1.0, 17: 0.6, 18: 0.1, 19: -0.4, 20: -0.8, 21: -0.8, 22: -0.5, 23: -0.1, 24: 0.3, 25: 0.5, 26: 0.5, 27: 0.3}
LOFT = [(7, 0.0), (8, 2.0), (9, 3.5), (10, 5.0), (11, 6.5), (12, 7.8), (25, 7.8), (26, 6.5), (27, 5.0), (28, 3.5), (29, 2.0), (30, 0.0)]
FLIGHT = (9, 26)


def gull(T, P, p):
    """The gull: on its post, then up and round on a hand-laid ring and back to the post."""
    (px, py), ring = P['perch'], P['ring']
    a, b = FLIGHT
    if not a <= p < b:
        T.sprite(GULL['stand'], px - 2, py, GULL_INKS)
        return
    t = (p - a + 1) / (b - a + 1) * (len(ring) - 1)
    at = list(range(len(ring)))
    x, y = (int(math.floor(float(curve(list(zip(at, [q[i] for q in ring])), t)) + 0.5)) for i in (0, 1))
    ahead = float(curve(list(zip(at, [q[0] for q in ring])), min(t + 0.3, len(ring) - 1)))
    pose = ('up', 'glide', 'down', 'glide')[(p - a) % 4]
    T.sprite(GULL[pose], x - 3, y, GULL_INKS, flip=ahead > x)


def frame_at(p, art):
    P = PLAN[art]
    A, B0, R0 = still(art)
    T, S, B, R = Tones(), Tones(), Tones(), Tones()
    over(B, B0)
    over(R, R0)
    warm = float(np.interp(p, [q for q, _ in LOFT], [v for _, v in LOFT]))
    if warm > 0.5:
        x, y, w, h = P['loft']
        for W in (B, R):
            W.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'ns_lamp', whole(warm - 1.5 * (YY < y + 1) * (warm > 6), 2))
    schooner(S, P['ship'], ROCK.get(p, 0.0))
    over(T, A)
    harbour(T, R, S, P, p, *wake(P, p))
    for a, b, long, step in P['mist']:
        for q in range(a, a + long):
            T.dot(q, b, 'ns_fog', step)
    over(T, B)
    over(T, S)
    x, y, foot = P['pile']
    for r in range(y, foot + 1):
        for q, s in enumerate((7.5, 4.5, 2.5)):
            T.dot(x + q, r, 'ns_wharf', 8.5 if r == y else s - 2.0 * (r > foot - 3))
    gull(T, P, p)
    if OUT[0] <= p < OUT[1]:
        q = row_x(p)
        for i in range(1, LONG - 2):
            T.dot(q + i, P['row'] + 1, 'ns_lunenburg_water', 0.5)
        for i in (2, 3, 4, 6, 7, 8, 9):
            T.dot(q + i, P['row'] + 2 + (i > 5), 'ns_white', 4.5)
        T.sprite(ROW[(p // 2) % 2], q, P['row'] + 2, ROW_INKS)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'waterfront')


if __name__ == '__main__':
    lit = film(False)[:, 4:25, 17:46] / 255                          # the ground behind the text and 2 px round it
    lit = np.where(lit <= 0.04045, lit / 12.92, ((lit + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    assert lit.min() >= TEXT_MIN_LUMA, lit.min()
    skies = {'sunrise': [(y, pk.shade('ns_lunenburg_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
