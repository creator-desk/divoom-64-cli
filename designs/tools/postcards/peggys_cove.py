"""peggys-cove: the lighthouse at Peggy's Cove on its smooth granite, a swell bursting on the dark rock below.

The picture. Soft late-afternoon light from high on the right. The plain white tower, eight-sided and tapering, with its red cap and gallery, stands on a hill of great pale granite slabs that step down to the
sea: cream where they face the sun, lilac and violet where they fall away, split by long dark joints, with a few perched boulders and a pool of sky in a hollow. Low on the left the rock is dark and wet, and there a
swell bursts white. Four visitors stand on the dry pale rock by the tower, well back; one points, one has a child by the hand. Far out, a silver edge of fog on a deep blue sea.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). At frame 0 the burst is at its height. It falls and runs back to the sea down the joints of the dark rock; the gull that hung on the wind
gives way to it and slides off the panel; the visitors turn toward the tower, whose glass gives one glint; a new swell comes in, swinging round to the line of the rock; one after another they turn back; the gull comes
home and the swell strikes.

The face. The tower is slimmer and stands in the right column, the horizon lies seven rows lower and the ground is pressed together (low). Clock and date lie on plain sky; nothing at x 10-54 above row 28 changes.

Helpers worth copying: slab (a whaleback of smooth rock toned along its ramp, with the crack behind it), joint, tower, incoming (a swell that turns to the shore's line), burst, streams. The ramps and the other helpers
come from lupin_road.py, the opener of the series."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'peggys-cove'
FRAMES, SPEED = 48, 200
META = {"title": "Peggy's Cove", "category": "nature",
        "description": "The red and white lighthouse stands on smooth granite at Peggy's Cove in Nova Scotia as a swell bursts on the dark rock below and visitors watch "
                       "from well back. #novascotia #lighthouse #pixelart"}
# the series' day pair, dark on pale: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')
STONE, WET, FOAM, WHITE, RED = 'ns_granite', 'ns_peggys_wet', 'ns_peggys_foam', 'ns_white', 'ns_red'

# Ramps: shadow .. full light, 11 steps (0-10). The series' own, from lupin_road.py, then two for this place.
pk.register_ramps({
    # soft June day sky: sea blue (0-2), pale blue (3-4), silver lilac (5-6), pearl rose (7-8), cream (9-10)
    'ns_day': pk.make_ramp(['#6CA2E2', '#92C0F0', '#BAD8F6', '#DEE4F6', '#F8E4E8', '#FFF2DA']),
    # sea by day: deep blue (0-2), sea blue (3-4), clear blue (5-6), blue silver (7-8), silver shine (9-10)
    'ns_sea': pk.make_ramp(['#123468', '#1C548E', '#347CB4', '#6AA8D0', '#AED0E8', '#F4F6F2']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # lupin purple: deep violet (0-2), violet (3-4), lupin purple (5-6), lavender (7-8), pale tip (9-10)
    'ns_lupin': pk.make_ramp(['#281450', '#482490', '#6E3CC4', '#986CE8', '#C8A8F8', '#F6E8FF']),
    # granite, and a country road: violet shade (0-2), lilac stone (3-5), rosy stone (6-7), sunlit (8-10)
    'ns_granite': pk.make_ramp(['#2C2C64', '#56528E', '#8880B4', '#BCA8CA', '#EACCC8', '#FFF0D8']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # plain warm cloth, brown hair: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    # plain cool cloth, denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # granite wet with the sea: ink violet (0-2), slate violet (3-5), wet shine (6-8), sky in it (9-10)
    'ns_peggys_wet': pk.make_ramp(['#14143E', '#2A2858', '#4A4278', '#746494', '#A898BC', '#E0DCEC']),
    # breaking water: deep blue (0-2), blue shade (3-4), pale blue (5-6), cold white (7-8), sunlit white (9-10)
    'ns_peggys_foam': pk.make_ramp(['#1E4E8C', '#4A80C0', '#8CB8E4', '#CCE2F6', '#FAF4F0', '#FFFEF6']),
})
FINE = ('ns_day',)          # laid in quarter steps; the others in half steps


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


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky and sea

def sky(T, stops, glow=None, ramp='ns_day'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud_bars(T, bars, ramp='ns_fog'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, lit on top."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.2 * (YY <= row - tall + 1) * (tall > 1), 2))


def fog_edge(T, row, spans, ramp='ns_fog', lit=8.5):
    """Fog as a thin silver edge lying on the water: spans of (from column, to column, depth in rows) above `row`, pearl on top and silver blue beneath, each tapering to one row at its ends."""
    for i, (a, b, deep) in enumerate(spans):
        u = np.clip((XX - a) / (b - a), 0, 1)
        tall = np.round(1 + (deep - 1) * np.sin(math.pi * u) * (0.5 + 0.9 * vn(XX, 0 * XX, 6.0, 11 + i)))
        on = (XX >= a) & (XX <= b) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(lit - 1.6 * (YY - (row - tall + 1)), 2))


def sea(T, top, bands, ramp='ns_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def low(y, art):
    """A row of the art version's ground, moved to where it lies on the face, whose horizon is seven rows lower."""
    return y if art else 63.5 - (63.5 - y) * 28.5 / 35.5


# ---- the tower, by hand

# the red lantern room: c cap, C its sunny side, g dark glass, G glass toward the sun, p a red post, r gallery, R its sunny side, w white under the gallery in shade, W in half light, V in sun
LANTERN = {True: ['....c....',
                  '...ccC...',
                  '..cccCC..',
                  '.ccccCCC.',
                  '..pggpG..',
                  '..pggpG..',
                  '..pggpG..',
                  'rrrrrrRRR',
                  '.rrrrrRR.',
                  '.wwWWWVV.'],
           False: ['...c....',
                   '..ccC...',
                   '.cccCC..',
                   'ccccCCC.',
                   '.pgpGp..',
                   '.pgpGp..',
                   '.pgpGp..',
                   'rrrrRRRR',
                   '.rrrRRR.']}
LANTERN_INKS = dict(c=(RED, 3.6), C=(RED, 6.2), g=('ns_roof', 1.4), G=('ns_roof', 4.6), p=(RED, 4.2), r=(RED, 3.8), R=(RED, 6.4), w=(WHITE, 2.6), W=(WHITE, 5.0), V=(WHITE, 7.8))


def tower(T, P, p):
    """The white eight-sided tower: three flat faces with hard edges, blue-lilac away from the sun, cool white in the middle, warm white toward it; each outline steps out on rows of its own. Two dark windows
    at unlike heights, and the red lantern room on top, whose glass gives one glint a loop."""
    Q = P['tower']
    y0, y1 = Q['rows']
    left, right = np.zeros((N, N)), np.zeros((N, N))
    for edge, at in ((left, Q['left']), (right, Q['right'])):
        for row, x in at:
            edge[YY >= row] = x
    wide = right - left + 1
    on = (YY >= y0) & (YY <= y1) & (XX >= left) & (XX <= right)
    q, r = np.round(left + 0.27 * wide), np.round(left + 0.70 * wide)
    side = np.where(XX < q, 0, np.where(XX < r, 1, 2))
    T.put(on, WHITE, np.choose(side, [2.4, 6.0, 8.8]) - 0.5 * (YY >= y1 - 1) * (side < 2))
    for x, y, tall in Q['windows']:
        for j in range(tall):
            T.dot(x, y + j, 'ns_roof', 1.2)
            T.dot(x + 1, y + j, 'ns_roof', 2.6)
    x, y = Q['lantern']
    rows = LANTERN[P['art']]
    T.sprite(rows, x, y + len(rows) - 1, LANTERN_INKS)
    g = glint(p)
    if g > 0:
        gx, gy = Q['glass']
        for dy, part in enumerate((1.0, 1.0, 0.55)):
            T.dot(gx, gy + dy, 'ns_lamp', 3.0 + 7.0 * g * part)


def glint(p):
    """The low sun caught once a loop in the lantern's glass, 0 to 1."""
    return float(ease((p - 17) / 3) - ease((p - 21) / 4)) if 17 < p < 25 else 0.0


# ---- the granite

def slab(T, crest, foot, seed=0, light=0.0, tall=1.0, ramp=STONE, faces=()):
    """One whaleback of smooth granite: crest (column, row) points. It is toned as a rounded solid, cream along the back where it faces the sun, rosy on the brow, lilac down the front and on every slope that
    falls away to the left; whole tones, so that the faces stay flat. faces: (corners, steps): broad flat planes of it, lighter or darker. Along its back lies the dark crack between it and the slab behind."""
    top = np.round(curve(crest, XX))
    d = (YY - top) / tall
    fall = np.clip((curve(crest, XX + 1.5) - curve(crest, XX - 1.5)) / 3, -0.9, 0.5)
    inside = (XX >= crest[0][0]) & (XX <= crest[-1][0])
    crack = inside & (YY == top - 1) & (T.step >= 0)
    T.step[crack] = np.maximum(0.6, np.minimum(2.2, T.step[crack] - 3.0))
    on = inside & (YY >= top) & (YY <= foot)
    s = np.interp(d, [0, 1.5, 3.5, 6, 9, 13, 19], [8.6, 7.6, 6.2, 5.0, 4.0, 3.2, 2.6])
    s = s + 3.6 * fall + 0.9 * (vn(XX * 0.34 + 0.5 * YY, YY * 0.8, 3.4, seed) - 0.5) + light
    for pts, up in faces:
        s = s + up * poly(pts)
    T.put(on, ramp, whole(np.clip(s, 0.6, 9.4), 1))
    T.put(on & (YY == top), ramp, whole(np.clip(9.0 + 3.4 * fall + light, 1.5, 9.6), 1))
    return on


def joint(T, pts, deep=3.0, lip=1.6):
    """A long dark joint, one pixel wide, with a lit lip on its lower side."""
    line = trace(pts)
    for x, y in line:
        if 0 <= x < N and 0 <= y < N - 1 and T.step[y, x] >= 0:
            name, s = T.names[T.name[y, x]], T.step[y, x]
            if (x, y + 1) not in line and T.step[y + 1, x] >= 0:
                T.step[y + 1, x] = min(9.4, T.step[y + 1, x] + lip)
            T.dot(x, y, name, max(0.6, min(3.0, s - deep)))


def boulder(T, x, foot, rows, light=0.0):
    """A perched boulder drawn by hand in the granite's steps, with its shadow on the rock to the left."""
    T.sprite(rows, x, foot, inks(STONE, light=light))


# boulders left on the slabs by the ice: j .. s the steps of the granite, lit from the right
BLOCK = {'big': ['..prrss.', '.nprrrss', 'lnoqrrrq', 'lmnpqqqo', 'klmnppon', 'jjkkllm.'],
         'mid': ['.prrs.', 'nprrrs', 'lnpqqp', 'klmnoo', 'jjkkl.'],
         'small': ['.qrs', 'npqq', 'jklm']}

# visitors, 7 px tall, looking out to sea on the left: h hair, s skin, c coat, d its shade, t and q the legs; for the child u coat, v its shade, k hair, n leg
PEOPLE = {'point': ['...hh', '...sh', 's..cd', '.sscd', '...cd', '...tq', '...tq'],
          'point away': ['...hh', '...hs', '...cd', '...cds', '...cd', '...tq', '...tq'],
          'look': ['.hh', '.sh', '.cd', 'scd', '.cd', '.tq', '.tq'],
          'turn': ['.hh', '.hs', '.cd', '.cds', '.cd', '.tq', '.tq'],
          'pair': ['....hh', '....sh', '.kk.cd', '.sk.cd', '.uvscd', '.uv.tq', '.nn.tq'],
          'pair away': ['....hh', '....hs', '.kk.cd', '.ks.cd', '.uvscd', '.uv.tq', '.nn.tq']}
LOOKS = [dict(h=('ns_roof', 0.6), s=('ns_skin', 7.6), c=(RED, 5.6), d=(RED, 4.4), t=('ns_denim', 2.6), q=('ns_denim', 3.6)),
         dict(h=('ns_wool', 1.6), s=('ns_skin', 8.2), c=('ns_denim', 3.4), d=('ns_denim', 5.0), t=('ns_roof', 1.4), q=('ns_roof', 2.4), u=('ns_ochre', 6.4), v=('ns_ochre', 7.4), k=('ns_wool', 2.4), n=('ns_denim', 3.0)),
         dict(h=('ns_roof', 0.2), s=('ns_skin', 4.6), c=('ns_lupin', 4.0), d=('ns_lupin', 5.4), t=('ns_denim', 2.0), q=('ns_denim', 3.0))]


def visitors(T, P, p):
    """Four people well back from the edge: at the burst they look out to sea and one points; then they turn toward the tower, and one after another they turn back as the next swell comes."""
    for x, foot, look, (pose, away), (a, b) in P['people']:
        T.sprite(PEOPLE[away if a <= p < b else pose], x, foot, LOOKS[look])


# the gull: hanging on the wind, then banking; w body, g wing, k dark tip
GULL = {'hang': ['k.......', '.gg...k.', '..gwwg..', '...wwy..'],
        'tilt': ['.....k..', '....g...', '.ggwg...', 'k.wwy...'],
        'down': ['...ww...', '.ggwwgg.', 'k....y.k']}
GULL_INKS = dict(w=(WHITE, 9.4), g=(WHITE, 7.4), k=('ns_roof', 2.0), y=('ns_ochre', 3.4))


def gull(T, P, p):
    """The gull hangs over the sea, gives way to the wind and slides off the panel's left edge, and later comes gliding back to its place."""
    x, y = P['gull']
    gone = P['gull'][0] + 3                              # columns it may slide before only a scrap of it would show
    if p < 7:
        T.sprite(GULL['hang'], x, y + (p in (3, 4)), GULL_INKS)
    elif p < 13:
        k = p - 6
        if 0.55 * k * k <= gone:
            T.sprite(GULL['tilt'], x - int(round(0.55 * k * k)), y - k // 2, GULL_INKS)
    elif p >= 25:
        k = 31 - p
        if 0.5 * k * k <= gone:
            T.sprite(GULL['hang'], x - int(round(0.5 * k * k)), y + (k + 1) // 2, GULL_INKS)


# ---- the sea and the wave

TONGUES = [(-5, -1.0, 3.5, 1.7, 0.8), (5, 0.5, 4.1, 1.7, 0.9), (1.4, 0.12, 5.0, 1.9, 0.0), (-3.4, -0.62, 4.5, 1.9, 0.4), (3.6, 0.3, 4.5, 1.9, 0.6), (-1.6, -0.3, 4.8, 2.0, 0.2), (0.4, -0.05, 4.1, 2.5, 0.3),
           (-6, -1.5, 2.3, 1.5, 1.4), (6, 0.95, 2.5, 1.5, 1.3), (-3.2, -0.5, 3.3, 2.5, 0.6), (3.2, 0.35, 3.5, 2.5, 0.4), (0, -0.1, 2.4, 3.2, 0.4),
           (-7, -0.9, 1.5, 2.6, 0.9), (7, 0.7, 1.5, 2.8, 0.8)]
FALL = 0.82                                              # what gravity takes from the upward speed in a pose
DROPS = [(-1.2, 4.0, 0.4), (-0.5, 5.4, 0.2), (0.7, 5.0, 0.3), (-2.0, 3.0, 0.6)]
STRUCK = 5                                               # the swell struck this many poses before frame 0


def burst(T, P, p):
    """The swell breaking on the dark rock, thrown up in twelve tongues of unlike height: each is a string of drops that left the rock one after another, so it climbs, leans to seaward, comes apart and falls by itself.
    Warm white toward the sun on the right, blue on the other side and low down."""
    q = (p + STRUCK) % BEATS + 0.7
    if q > 14:
        return
    (cx, cy), k = P['rock'], P['size']
    for x0, vx, vy, wide, late in TONGUES:
        for e in np.arange(3.6, -0.01, -0.3):            # the last to leave first, the tip last
            t = q - late - e
            if t <= 0:
                continue
            up = vy * (1 - 0.13 * e) * t - FALL / 2 * t * t - 0.12 * max(0, t - 6.5) ** 2
            if up < -1:
                continue
            x, y = cx + k * (x0 + vx * t * (1 - 0.1 * e)), cy - k * up
            r = k * wide * (0.66 + 0.17 * e) * (1 if t < 7 else max(0.5, 1 - 0.08 * (t - 7)))
            on = np.hypot(XX - x, YY - y) < r + 0.5 * (vn(XX, YY, 1.5, 3) - 0.5)
            tone = 8.0 + 1.0 * (XX - cx) / 9.0 + 1.6 * ((XX - x) * 0.8 - (YY - y) * 0.6) / max(r, 1) - 0.6 * e - 0.2 * max(0, t - 6) - (1.4 if vy < 3 else 0)
            T.put(on, FOAM, whole(np.clip(tone, 3.4, 9.6), 1))
    foot = k * (9.5 * float(ease(q / 2.5) * (1 - ease((q - 8) / 5))))           # the broad white foot of it, on the rock
    d = np.abs(XX - cx + 1) / max(foot, 0.1)
    T.put((d < 1) & (YY > cy - 4.6 * k * np.sqrt(np.clip(1 - d * d, 0, 1)) - 1.4 * (vn(XX, 0 * XX, 2.2, 8) - 0.5)) & (YY <= cy + 2), FOAM,
          whole(6.6 + 1.2 * (XX - cx) / 9.0 + 1.6 * (vn(XX, YY, 2.6, 9) - 0.5) + 0.5 * (cy - 2 - YY), 1))
    for vx, vy, late in DROPS:                           # drops thrown clear of it
        t = q - late
        up = vy * t - FALL / 2 * t * t
        if 2 < t < 13 and up > 2:
            x, y = cx + k * (vx * t * 0.9 + 3 * np.sign(vx)), cy - k * up
            T.dot(x, y, FOAM, 9.0)
            T.dot(x, y + 1, FOAM, 6.6)


def swell(P, p):
    """Long low swells coming in toward the rock, two a loop: steps of light and shade to add to the sea, closer together toward the horizon and gone there."""
    d = np.clip(YY - P['horizon'], 0, 64)
    w = np.cos(2 * math.pi * (2.6 * np.log(d + 5.0) - 0.022 * XX + 0.4 * vn(XX, YY * 2.0, 11.0, 5) - 2 * (p + 2) / BEATS))
    return 1.0 * w * np.clip((d - 2) / 6, 0, 1)


def incoming(T, P, p):
    """The swell that breaks: a ridge nearly level far out, which swings round to the line of the rock as it comes in, dark in front and lit through its crest, whitening in pieces as it nears."""
    if not 15 <= p <= 27:
        return
    u = (p - 15) / 12
    turn = u ** 1.8
    line = (1 - turn) * (P['horizon'] + 5 + 15 * u - 0.10 * (XX - 8)) + turn * (P['edge'] - 1.5)
    d = np.round(line + 0.7 * np.sin(XX / 4.5 + 1.0)) - YY          # rows above the crest line
    on = P['wet'] & (d > -2.6) & (d < 3.2) & (XX < 27 - 6 * u - 2.2 * np.abs(d - 0.3)) & (YY < P['edge'])
    up = float(ease(u / 0.35))
    T.step[on] = np.clip(T.step + up * np.interp(d, [-3, -2, -1, 0, 1, 2, 3.2], [-0.4, -1.0, -1.4, 2.4 + 1.2 * u, 1.8, 0.8, 0]), 0.6, 8.0)[on]
    white = on & (d >= -0.3) & (d < 0.6 + 1.4 * u * (vn(XX, 0 * XX, 3.0, 8) > 0.45)) & (vn(XX, 0 * XX, 2.6, 31) < 1.1 * u - 0.2)
    T.put(white, FOAM, whole(5.4 + 2.8 * u - 1.4 * (d > 0.5), 1))


def surf(T, P, p):
    """White water along the foot of the rock: it spreads from the burst and thins through its own lace; at rest a broken line is left."""
    q = (p + STRUCK - 1) % BEATS
    much = float(ease(q / 5) * (1 - ease((q - 7) / 14)))
    n = vn(XX * 0.34 + 0.12 * q, YY, 1.3, 21)
    d = P['edge'] - YY                                   # rows above the shoreline
    sea_ = P['wet']
    T.put(sea_ & (d >= 0) & (d < 1.2 + 4.6 * much) & (n < 0.42 + 0.44 * much), FOAM, whole(5.6 + 2.6 * much - 0.4 * d + 1.2 * (n < 0.25), 1))


def streams(T, P, p):
    """The water running back to the sea down the joints of the dark rock, in threads that fade from the top."""
    for i, (pts, a, b) in enumerate(P['streams']):
        for j, (x, y) in enumerate(trace(pts)):
            t = (p - a - 0.5 * j) / (b - a)
            if 0 <= t <= 1:
                T.dot(x, y, FOAM, whole(8.2 - 4.4 * t, 1))


GROUND = dict(
    back=[(21, 48), (23, 43), (26, 38), (29, 34.4), (33, 32.2), (40, 31.4), (50, 31.4), (58, 32), (66, 33.4)],
    wet=[(5, 57), (8, 53.4), (12, 49.6), (16, 46.8), (21, 44.4), (26, 42.8), (32, 43.4), (40, 47)],
    middle=[(24, 55), (27, 50), (31, 45.4), (37, 41.4), (44, 39), (52, 38.2), (60, 39), (66, 40.6)],
    right=[(27, 65), (32, 59), (37, 54), (43, 50.6), (49, 49.6), (56, 51), (66, 55)],
    left=[(-3, 59.6), (4, 57.6), (12, 56.8), (21, 57), (30, 58.4), (38, 61), (46, 65)],
    back_faces=[([(40, 33), (52, 33), (48, 38), (38, 41), (34, 41)], -1.0), ([(54, 33), (64, 34), (64, 38), (52, 38)], 0.6)],
    middle_faces=[([(36, 44), (46, 41), (42, 48), (33, 54), (29, 53)], -1.2), ([(50, 40), (64, 41), (64, 47), (48, 47)], 0.5)],
    right_faces=[([(50, 50), (66, 55), (66, 64), (48, 64), (46, 57)], -0.8)],
    joints=[[(64, 36.4), (58, 35.6), (53, 36.4)], [(51, 38.6), (48, 41), (46.4, 44.4), (47, 49)], [(66, 44.6), (60, 43.4), (54, 44)], [(54, 50.6), (51, 54), (46.6, 57), (42, 59)], [(40, 32.4), (36, 35), (32, 39), (30, 43)]],
    cleft=[(13, 57), (16, 60), (17, 64)],
    streams=[([(20, 45), (17, 48), (13, 50.6), (10.6, 56)], 4, 12), ([(27, 44), (24, 48), (20, 51), (17, 56)], 6, 14)],
    pool=[(50, 49.6), (55, 48), (66, 47.6), (66, 56), (52, 53)])
PLAN = {
    True: dict(
        art=True, sky=[(0, 0.0), (13, 0.25), (19, 1.5), (23, 3.25), (28, 6.0)], horizon=28, bars=[(13, 34, 18, 2, 6.0)],
        bands=[(28, 8.0), (30, 5.0), (31, 4.0), (34, 3.0), (39, 2.2), (46, 1.5)], fog=[(-4, 44, 2)],
        tower=dict(rows=(12, 32), left=[(12, 42), (19, 41), (25, 40), (30, 39)], right=[(12, 48), (16, 49), (22, 50), (28, 51)], windows=[(44, 18, 3), (45, 26, 3)], lantern=(41, 2), glass=(46, 6)),
        blocks=[('big', 59, 33), ('mid', 55, 39), ('small', 33, 44)],
        people=[(27, 33, 0, ('point', 'point away'), (10, 26)), (32, 32, 1, ('pair', 'pair away'), (12, 28)), (54, 32, 2, ('look', 'turn'), (9, 27))],
        gull=(6, 13), rock=(12, 57), size=1.18),
    False: dict(
        art=False, sky=[(0, 0.0), (19, 0.25), (26, 1.5), (30, 3.25), (35, 6.0)], horizon=35, bars=[(8, 28, 30, 2, 6.0)],
        bands=[(35, 8.0), (37, 5.0), (38, 4.0), (40, 3.0), (44, 2.2), (50, 1.5)], fog=[(-4, 44, 2)],
        tower=dict(rows=(14, 38), left=[(14, 53), (21, 52), (30, 51)], right=[(14, 58), (18, 59), (26, 60), (33, 61)], windows=[(55, 19, 3), (56, 29, 3)], lantern=(52, 5), glass=(56, 9)),
        blocks=[('mid', 43, 43)],
        people=[(34, 39, 0, ('point', 'point away'), (10, 26)), (41, 38, 1, ('pair', 'pair away'), (12, 28))],
        gull=(1, 20), rock=(12, 58), size=1.12),
}
_STILL = {}


def still(art):
    """What never moves, in three layers: sky and sea; the hill of slabs and the dark rock; the near slab in front of the wave."""
    if art in _STILL:
        return _STILL[art]
    P, A, B, C_ = PLAN[art], Tones(), Tones(), Tones()
    put = {k: [(x, low(y, art)) for x, y in v] for k, v in GROUND.items() if k in ('back', 'wet', 'middle', 'right', 'left', 'pool')}
    put.update({k: [([(x, low(y, art)) for x, y in pts], up) for pts, up in v] for k, v in GROUND.items() if k.endswith('_faces')})
    sky(A, P['sky'])
    cloud_bars(A, P['bars'])
    h = P['horizon']
    sea(A, h, P['bands'])
    fog_edge(A, h + 1, P['fog'])
    P['edge'] = np.round(np.where(XX < 5, curve(put['left'], XX), curve(put['wet'], XX)))
    P['wet'] = (YY >= h + 2) & (XX < 26)
    P['streams'] = [([(x, low(y, art)) for x, y in pts], a, b) for pts, a, b in GROUND['streams']]
    k = 1.0 if art else 0.8
    slab(B, put['back'], low(48, art), 3, tall=k, faces=put['back_faces'])
    slab(B, put['wet'], 63, 7, tall=k, ramp=WET, light=-3.6)
    slab(B, put['middle'], 63, 11, tall=k, faces=put['middle_faces'])
    on = poly(put['pool'])                               # the pool lies in the hollow behind the near slab and holds the sky
    B.put(on, 'ns_day', whole(0.5 + 1.1 * np.clip(YY - low(48, art), 0, 4), 2))
    B.put(on & ~np.roll(on, 1, 0), STONE, 2.0)
    slab(B, put['right'], 63, 19, tall=k, faces=put['right_faces'])
    for pts in GROUND['joints'][0 if art else 1:]:
        joint(B, [(x, low(y, art)) for x, y in pts])
    over(C_, B)                                          # so that its crack darkens what lies behind
    on = slab(C_, put['left'], 63, 23, tall=k, light=-1.7)
    joint(C_, [(x, low(y, art)) for x, y in GROUND['cleft']])
    C_.step[~on] = -1
    for kind, x, foot in P['blocks']:
        boulder(B, x, foot, BLOCK[kind])
    _STILL[art] = A, B, C_
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, C_ = still(art)
    S, T = Tones(), Tones()
    over(S, A)
    S.step[(S.name == S.index('ns_sea'))] += swell(P, p)[(S.name == S.index('ns_sea'))]
    over(T, S)
    incoming(T, P, p)
    surf(T, P, p)
    gull(T, P, p)
    over(T, B)
    streams(T, P, p)
    burst(T, P, p)
    over(T, C_)
    tower(T, P, p)
    visitors(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wave')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ns_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
