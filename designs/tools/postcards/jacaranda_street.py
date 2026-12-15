"""jacaranda-street: Jacaranda Street, the eleventh design of the California series.

The picture. Late afternoon in May on a quiet Los Angeles street. Two big jacarandas in full bloom, one on each side, and a smaller one
further off spread broad violet umbrellas over the road on dark, leaning, forking trunks. Lilac light comes through their thin upper
edges, and the same violet lies on the road, along the kerbs and on two parked cars of no make. The street runs away to a low vanishing
point at the left. On the right, behind hedges, stands a low cream stucco bungalow with a clay tile roof and an arched door, and the
roof of another. Four tall thin palms stand behind, at unlike heights. The low sun on the left lays long bars of gold between the shadows.

Something alive. Someone in a yellow top walks a small white dog across the road.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A warm breeze passes through the crowns from left to right,
lightens the bloom and tips it a pixel. It lifts a few petals off the car and the road, and others come loose, drift down and settle in
the same places. The walker leaves at the left as the next one steps out from behind the near car and crosses to the same spot, where
the dog stops, jumps once at a petal and is led on, into frame 0.

The face. The same street lower down, its crowns below row 28 under the clock and rising in the side columns, with the palms there.
The clock and the date sit on plain sky, and nothing above row 28 changes at x 10-54.

Helpers worth copying: crown with tufts (a large mass of bloom), Street (a street in metres), bungalow, palm, CAR and CAR_SMALLER.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jacaranda-street'
FRAMES, SPEED = 48, 200
META = {"title": "Jacaranda Street", "category": "creative",
        "description": "Jacarandas in full violet bloom arch over a quiet Los Angeles street in golden evening light, petals on the "
                       "parked cars, tall palms behind, as someone walks a small dog across. #losangeles #jacaranda #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair

pk.register_ramps({
    # the series' sky, leaf, bark and blossom (from yosemite_falls_spring.py)
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    'ca_meadow': pk.make_ramp(['#143A4C', '#1E6450', '#3E9444', '#8CC040', '#D2DC58', '#FFF4A4']),
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    'ca_jacaranda': pk.make_ramp(['#241450', '#45288A', '#6E4CBE', '#9E80DC', '#CDB4F0', '#F8E4F4']),
    # trim, road and glass (from san_francisco_rowhouses.py)
    'ca_row_trim': pk.make_ramp(['#5A4C84', '#8C7CA8', '#C0A8BC', '#E8D0C0', '#FCEACA', '#FFF8DC']),
    'ca_row_road': pk.make_ramp(['#3A3466', '#544C82', '#75689A', '#A488A4', '#DCAE9C', '#FFDCA8']),
    'ca_row_glass': pk.make_ramp(['#26356C', '#3C5A90', '#8A6A9C', '#E0806C', '#FFC05C', '#FFF6C8']),
    # roof tiles in low sun: wine shade (0-2), clay (3-5), lit clay (6-8), gold (9-10)
    'ca_street_tile': pk.make_ramp(['#4A1E48', '#8A3848', '#C25C48', '#E88A58', '#FFC080', '#FFE2AC']),
    # jacaranda bark: violet-brown, dark against the blossom, warm toward the sun
    'ca_street_bark': pk.make_ramp(['#1C1038', '#33204C', '#54345C', '#8A5A60', '#D09470', '#FFD8A0']),
    # the near car's paint: deep teal shade (0-2), sea green (3-6), pale mint in the sun (7-10)
    'ca_street_mint': pk.make_ramp(['#143A5C', '#1E6880', '#3EA09C', '#84CCB0', '#D0ECC4', '#FFF8DC']),
    # the far car's paint: plum shade, coral, gold in the sun
    'ca_street_coral': pk.make_ramp(['#4A1E4C', '#963450', '#DC5C50', '#F8906C', '#FFC898', '#FFF0CC']),
})
FINE = ('ca_sky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.80, -0.60)                  # toward the sun: low on the left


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


class Tones:
    """A painting kept as ramp and step for each pixel, so that light can be laid on along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            q = 4 if name in FINE else 2
            im[on] = colours(name, np.round(self.step * q) / q)[on]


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


def figure(im, rows, x, foot, ink, keep=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`. keep: a mask of where it may show."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N and (keep is None or keep[q[1], q[0]]):
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the street: laid out in metres

class Street:
    """A straight street seen from one end. vanish: the column its lines run to; eye: the row of our eyes; high: metres from the
    road to our eyes; deep: pixels to a metre at one metre away. Places are (metres right of us, metres up, metres away)."""

    def __init__(self, vanish, eye, high, deep=60.0):
        self.vanish, self.eye, self.high, self.deep = vanish, eye, high, deep
        s = np.maximum(YY + 0.5 - eye, 0.01) / high
        self.x, self.z = (XX + 0.5 - vanish) / s, deep / s           # what each pixel of the ground shows

    def at(self, x, h, z):
        s = self.deep / z
        return self.vanish + x * s, self.eye + (self.high - h) * s

    def sheet(self, x, z0, z1, h0, h1):
        """The pixels of an upright wall that runs along the street."""
        return poly([self.at(x, h0, z0), self.at(x, h1, z0), self.at(x, h1, z1), self.at(x, h0, z1)])


def ground(T, S, P):
    """Road, kerbs, pavements and verges, with long shadows lying across them and petals fallen under the trees."""
    X, Z = S.x, S.z
    below = YY >= S.eye
    l, r = P['kerbs']
    w = Z + P['slant'] * X + 1.1 * (vn(X, Z, 1.6, 4) - 0.5)          # the shadows' edges are ragged with leaves
    lit = np.zeros((N, N), bool)
    for a, b in P['sun']:
        lit |= (w > a) & (w < b)
    road = below & (X > l) & (X < r)
    T.put(below, 'ca_pine', np.where(lit, 6.6, 3.0))
    walk = below & (((X > r + 1.5) & (X < r + 3.4)) | ((X < l - 1.2) & (X > l - 3.0)))
    T.put(walk, 'ca_row_trim', np.where(lit, 7.4, 2.4))
    T.put(road, 'ca_row_road', np.where(lit, 7.8, 2.6) + 0.5 * (vn(X * 0.6, Z * 0.7, 1.5, 9) > 0.6))
    s = S.deep / Z
    T.put(below & (X >= r) & (X < r + np.maximum(0.28, 1.0 / s)), 'ca_row_trim', np.where(lit, 8.6, 4.2))
    T.put(below & (X <= l) & (X > l - np.maximum(0.28, 1.0 / s)), 'ca_row_trim', np.where(lit, 7.0, 3.4))
    # petals: drifts of broken level dabs, thick under each crown and along the kerbs
    thick = np.zeros((N, N))
    for x, z, rx, rz, much in P['carpet']:
        thick = np.maximum(thick, much * np.clip(1.25 - np.hypot((X - x) / rx, (Z - z) / rz), 0, 1))
    dab = vn(XX * 0.42 + 0.5 * YY, YY * 1.0, 1.15, 21)
    on = below & (dab < thick)
    T.put(on, 'ca_jacaranda', np.where(lit, 7.2, 5.2) + 0.8 * (vn(XX * 0.5, YY, 1.2, 33) > 0.55))
    return lit


# ---- the bungalows

def bungalow(T, S, q):
    """One low stucco house along the street: a long wall with an arched door and a window, the end wall turned to us, and a
    tiled roof that slopes up away from the street. q: x (metres right), z=(near, far), deep (metres back), wall (height), rise."""
    x, (a, b), back, h, up = q['x'], q['z'], q['back'], q['wall'], q['rise']
    end = [S.at(x, 0, a), S.at(x, h, a), S.at(x + back / 2, h + up, a), S.at(x + back, h, a), S.at(x + back, 0, a)]
    T.put(poly(end), 'ca_row_trim', 3.6)
    roof = [S.at(x - 0.5, h - 0.2, a - 0.4), S.at(x + back / 2, h + up, a), S.at(x + back / 2, h + up, b), S.at(x - 0.5, h - 0.2, b + 0.4)]
    T.put(S.sheet(x, a, b, 0, h), 'ca_row_trim', 7.8)
    on = poly(roof)
    T.put(on, 'ca_street_tile', 5.8)
    T.put(on & ~np.roll(on, 1, 0), 'ca_street_tile', 8.0)
    T.put(on & ~np.roll(on, -1, 0), 'ca_street_tile', 2.6)
    for col, top, rows, legend in q['holes']:                        # the door and windows, by hand
        T.sprite(rows, col, top + len(rows) - 1, legend)


# an arched plank door in its shaded reveal, and a small deep window with its sill
DOOR = ['.oo.', 'oddo', 'oddo', 'oddo', 'oddo', 'oddo']
WINDOW = ['ggg', 'ggg', 'ggg', 'sss']
HOLES = {'o': ('ca_street_tile', 3.4), 'd': ('ca_bark', 1.8), 'g': ('ca_row_glass', 1.2), 's': ('ca_row_trim', 5.0)}


# ---- trees

def stroke(T, pts, name='ca_street_bark', tone=1.4, edge=5.4):
    """A limb along hand-laid points (x, row, width), one lit column on the sun's side."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(4 * max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            t = i / n
            x, y, w = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w0 + (w1 - w0) * t
            k = max(1, int(round(w)))
            left = int(round(x - (k - 1) / 2))
            for j in range(k):
                if k == 1 or abs(x1 - x0) <= 1.6 * abs(y1 - y0):
                    T.dot(left + j, y, name, edge if j == 0 and k > 2 else tone + 0.9 * (j == 0 and k == 2))
                else:
                    T.dot(x, y - (k - 1) / 2 + j, name, tone + 1.4 * (j == 0))


def tufts(seed, wide=3.3, deep=2.3):
    """Small sprays of bloom: every pixel belongs to the nearest point of a loose, jittered lattice. Returns each spray's own tone,
    0..1, and how far a pixel lies toward the sunny upper left of its spray, about -1..1."""
    best, tone, lean = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    col, row = np.floor(XX / wide), np.floor(YY / deep)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            a, b = col + i, row + j
            cx = (a + 0.5 * np.mod(b, 2) + 0.2 + 0.6 * _hash(a, b, seed)) * wide
            cy = (b + 0.2 + 0.6 * _hash(a, b, seed + 1)) * deep
            u, v = (XX - cx) / wide, (YY - cy) / deep
            d = u ** 2 + v ** 2
            on = d < best
            best, tone, lean = np.where(on, d, best), np.where(on, _hash(a, b, seed + 2), tone), np.where(on, -(u + 1.3 * v), lean)
    return tone, np.clip(lean, -1, 1)


def crown(T, q, part, wind=None):
    """One jacaranda's bloom as a broad airy umbrella. q['back'] is laid behind the limbs, q['pads'] in front of them: flat
    overlapping clouds placed by hand, far ones first, (x, row, half width, half height, steps lighter). Every cloud is made of small
    sprays, and the whole crown is shaded as one form: lilac where the low sun comes through its upper left, deep violet beneath.
    q['gaps']: (x, row, half width, half height) of sky left open. wind: 0..1 per pixel; it lightens the bloom and tips it 1 px."""
    every = q['pads']
    x0, x1 = min(c[0] - c[2] for c in every), max(c[0] + c[2] for c in every)
    y0, y1 = min(c[1] - c[3] for c in every), max(c[1] + c[3] for c in every)
    tone, lean = tufts(q['seed'])
    g = np.zeros((N, N)) if wind is None else wind
    X = XX - (g > 0.5)
    col = X.astype(int) % N
    tone, lean = tone[YY.astype(int), col], lean[YY.astype(int), col]
    shut = np.ones((N, N), bool)
    for cx, cy, rx, ry in q.get('gaps', ()):
        shut &= np.hypot((X - cx) / rx, (YY - cy) / ry) + 1.1 * (tone - 0.5) > 1
    form = -1.3 * ((X - x0) / (x1 - x0) - 0.5) - 2.2 * ((YY - y0) / (y1 - y0) - 0.5)
    step, on = np.zeros((N, N)), np.zeros((N, N), bool)
    for cx, cy, rx, ry, up in q[part]:
        u, v = (X - cx) / rx, (YY - cy) / ry
        here = (np.hypot(u, v) + 0.62 * (tone - 0.5) < 1) & shut
        s = 4.7 + q['light'] + up + form + 2.2 * (u * SUN[0] + v * SUN[1]) + 1.5 * (tone - 0.5) + 1.0 * lean
        step, on = np.where(here, s, step), on | here
    if part == 'back':
        step = 1.4 + 0.45 * step
    else:                                                # thin edges toward the light let it through
        edge = on & (~np.roll(on, 1, 0) | ~np.roll(on, 1, 1)) & (YY < y0 + 0.75 * (y1 - y0))
        step = np.where(edge, np.maximum(step + 1.2, 6.4 + q['light']), step)
    T.put(on, 'ca_jacaranda', np.round(np.clip(step, 1.2, 9.2)) + np.round(2 * 1.2 * g) / 2)


def palm(T, x, foot, top, bend, fronds, tone=2.6):
    """One very tall thin palm: a 1 px stem that leans and straightens, and a small drooping tuft drawn by hand."""
    for y in range(top, foot + 1):
        t = (foot - y) / (foot - top)
        T.dot(x + bend * t ** 1.6, y, 'ca_bark', 2.6 + 1.4 * (t < 0.6))
    cx = int(round(x + bend))
    rows = PALMS[fronds]
    T.sprite(rows, cx - rows[0].index('|') if '|' in rows[0] else cx - 4, top + len(rows) - 2, TUFT)


# palm heads: d dark frond, g green, l lit by the sun; the stem comes up under the middle (column 4 of 9)
PALMS = {
    'a': ['..ll.g...',
          '.lgglgg..',
          'lg.ggggg.',
          'g.lgdg.dg',
          '..g.d.d.d',
          '..g...d..'],
    'b': ['...l.gg..',
          '.llggggg.',
          'l.lggg.dg',
          '.lg.dd..d',
          '.g..d.d..',
          '......d..'],
    'c': ['..l.g..',
          '.lgggg.',
          'l.ggd.d',
          '.g.d.d.',
          '.g...d.'],
}
TUFT = {'l': ('ca_pine', 7.6), 'g': ('ca_pine', 4.4), 'd': ('ca_pine', 2.6)}


# ---- cars, the walker and the dog, drawn by hand

# a rounded parked car of no make, seen from behind on its left: l roof and edges in the sun, b body, m its lit flank, d shade, g glass, p pale
# glass, k tyre and shadow, h hub, r lamp, c chrome, v fallen petals
CAR = ['.......lvvlll........',
       '.....llllllvvll......',
       '....lgpggblllllb.....',
       '...lgpggggbbbbbbb....',
       '..lgpgggggbggggggd...',
       'lllmmmmmmmbgppgggd...',
       'lmmmmmmmmmvllgggbd...',
       'cmmmmmmmmmllvvllllb..',
       '.kkmmmmmmmblllvvlllb.',
       '.khkmmmmmmrbbbbbbbbr.',
       '..kkmmkkkmrbbbbbbbbr.',
       '....ddkhkkcccccccccc.',
       '......khkkddddddddd..',
       '.......kk.kk....kkk..']
CAR_INK = {'l': ('ca_street_mint', 8.4), 'm': ('ca_street_mint', 6.4), 'b': ('ca_street_mint', 4.2), 'd': ('ca_street_mint', 1.8),
           'g': ('ca_row_glass', 1.0), 'p': ('ca_row_glass', 3.4), 'k': ('ca_street_bark', 0.6), 'h': ('ca_row_trim', 6.4),
           'r': ('ca_street_coral', 4.4), 'c': ('ca_row_trim', 7.4), 'v': ('ca_jacaranda', 6.4)}
CAR_SMALLER = ['......lvvlll......',
               '....lllllvvlll....',
               '...lgpglbbbbbbb...',
               '..lgpgglbggggggd..',
               'llmmmmmmlggggggd..',
               'mmmmmmmvllllvvlll.',
               'mmmmmmmmlvvllllll.',
               'kkmmmmmmrbbbbbbbbr',
               'khmmkkmmrbbbbbbbbr',
               '.kkdkhkcccccccccc.',
               '.....kk.ddddddkk..']
SMALL = ['...llll..',
         '..gglvll.',
         '.ggmbgggb',
         'mmmmbgggb',
         'lmmmmbbbb',
         'kmmkrbbbr',
         '.k.k.k..k']
SMALL_INK = dict(CAR_INK, l=('ca_street_coral', 8.2), m=('ca_street_coral', 5.6), b=('ca_street_coral', 3.6), d=('ca_street_coral', 1.2), r=('ca_row_trim', 7.0))

# someone walking to the left: h hair, s skin, y top, o its shade, t near leg, q far leg
WALK = [['.hh.', '.sh.', '.yyo', 'syyo', '.yyo', '.tq.', '.tq.', 't..q'], ['.hh.', '.sh.', '.yyo', 'syyo', '.yyo', '.tq.', '.tq.', '.tq.']]
WALK_INK = dict(h='#4A2436', s='#F0B088', y='#FFD44C', o='#E8923C', t='#2E2460', q='#4A3C80')
# the small dog, facing left: w cream coat, e ear and shade, n nose
DOG = dict(a=['.we....', 'nwe....', '.wwwwww', '..wwwe.', '.w...w.'], b=['.we....', 'nwe....', '.wwwwww', '..wwwe.', '..w.w..'],
           look=['.ne....', '.wwe...', '.wwwwww', '..wwwe.', '..w..w.'],
           up=['nwe....', '.www...', 'w.www..', '...www.', '...w.ww'])
DOG_INK = dict(w='#FFF4E0', e='#B88C7C', n='#3C2444')
LEAD = '#8C3E78'
# its moment: (from this pose on, the drawing, rows off the ground); None: walking
DOG_TALE = [(0, None, 0), (25, 'b', 0), (26, 'look', 0), (27, 'up', 2), (28, 'up', 1), (29, 'look', 0), (31, 'b', 0)]
PETAL_INK = dict(a='#E6D4FA', b='#B496E6')


def steps_walked(p):
    """Pixels the walker has gone at pose p: 2 a pose, with a stop of six poses while the dog jumps. 52 a loop, which is how far
    behind the next walker comes, so that each ends in the place of the one ahead."""
    return 2 * min(p, 25)


GAP = 52


def breeze(p, hush=None):
    """The breeze at pose p, 0..1 per pixel: one soft swell that crosses from left to right."""
    at = -22 + 6.4 * p
    g = np.exp(-((XX - at - 0.5 * (YY - 24)) / 9.0) ** 2) * (2 <= p + 2 <= 20)
    g = np.where(g < 0.08, 0, g)
    return g if hush is None else g * hush


def petals(im, P, p):
    """The few petals that move. Each lies still at (x, y), rides off on the breeze from pose `off` by (dx, dy) a pose, and another
    comes loose from the bloom at (sx, sy), drifts down between the poses `start` and `land`, and settles in its place."""
    for (x, y), off, (dx, dy), (sx, sy), start, land in P['petals']:
        if p < off or p >= land:
            q, flat = (x, y), True
        elif p < off + 5:
            t = (p - off + 1)
            q, flat = (x + dx * t, y + dy * t), False
        elif start <= p < land:
            t = (p - start) / (land - start)
            q, flat = (sx + (x - sx) * t + 1.6 * math.sin(7 * t) * (1 - t), sy + (y - sy) * t), False
        else:
            continue
        a, b = int(round(q[0])), int(round(q[1]))
        for i, j, c in ((0, 0, 'a'), (1, 0, 'b')) if flat or p % 4 < 2 else ((0, 0, 'a'), (0, 1, 'b')):
            if 0 <= a + i < N and 0 <= b + j < N and (not P['calm'] or b + j > 28 or a + i > 55):
                im[b + j, a + i] = rgb(PETAL_INK[c])


PLAN = {
    True: dict(
        sky=[(0, 1.6), (8, 3.2), (16, 5.4), (24, 7.0), (36, 9.0)], street=(14, 37, 3.2), kerbs=(-2.0, 7.4), slant=0.35,
        sun=[(8.6, 10.2), (21, 25.5), (35, 47)],
        carpet=[(7.0, 13, 3.4, 5, 0.85), (6.6, 24, 3.4, 7, 0.75), (-1.6, 18, 2.0, 8, 0.85), (5.0, 9.6, 3.6, 1.7, 0.62), (-1.6, 9.8, 1.6, 2, 0.5), (2.0, 13.5, 3.0, 2.6, 0.36), (3.4, 8.0, 4.5, 0.8, 0.5)],
        houses=[dict(x=14, z=(30, 43), back=6, wall=3.2, rise=2.0, holes=[]),
                dict(x=13.4, z=(14, 26), back=9, wall=3.4, rise=2.6,
                     holes=[(54, 39, DOOR, HOLES), (60, 40, WINDOW, HOLES)])],
        shrubs=[(41, 41, 3.4, 4.6, 61), (36, 42, 3, 3, 62)],
        palms=[(9, 36, 4, -1, 'a'), (16, 36, 12, 1, 'c'), (21, 36, 1, 2, 'b'), (60, 30, 3, 1.2, 'a')],
        trees=[
            dict(seed=300, light=0.8, limbs=[[(29, 43, 1), (28.6, 38, 1), (26, 33, 1)], [(29, 38, 1), (32, 33, 1)]],
                 back=[], pads=[(30, 30, 7, 2.8, -0.4), (25, 31, 4, 2.2, 0), (35, 31, 4, 2.4, -0.4), (28, 28, 5, 2.4, 0.4)]),
            dict(seed=100, light=0.2, limbs=[[(4, 47, 2.6), (5, 41, 2), (3, 36, 2), (0, 30, 1)], [(5, 41, 2), (9, 35, 1.4), (14, 30, 1), (18, 27, 1)], [(8, 36, 1), (8, 28, 1)]],
                 back=[(8, 28, 9, 4, 0), (17, 28, 4, 2, 0)],
                 pads=[(2, 30, 5, 3, -0.4), (12, 29.6, 4, 2.4, -0.4), (17.6, 27, 5, 2.8, -0.2), (9, 26, 6, 3.2, 0), (2, 24, 6, 4, 0), (14, 22.4, 6, 3.2, 0.3), (6, 19.6, 6, 3, 0.4)],
                 gaps=[(7, 30.6, 2, 1.4), (14.6, 26, 1.2, 1)]),
            dict(seed=200, light=0.0,
                 limbs=[[(52, 51, 4), (50, 44, 3.4), (47, 38, 3), (42, 31, 2.2), (35, 25, 1.4), (28, 20, 1)], [(47.6, 39, 2.6), (51, 32, 2), (56, 26, 1.6), (61, 20, 1)],
                        [(43, 32, 1.6), (44, 24, 1.2), (43, 16, 1)], [(52, 31, 1.4), (51, 22, 1), (53, 15, 1)], [(37, 27, 1), (32, 27, 1), (28, 25, 1)]],
                 back=[(48, 23, 13, 4.4, 0), (35, 22, 7, 3.6, 0), (60, 22, 5, 5, 0)],
                 pads=[(26, 24.6, 5, 2.4, -0.2), (33, 22, 6, 3, -0.3), (40, 25.4, 4, 2.2, -0.4), (50, 26.4, 5, 2.4, -0.4), (61.4, 24, 4.4, 4, -0.5), (46, 20.6, 6, 3, -0.3), (56, 19, 6.4, 3.6, -0.2),
                       (28, 17.6, 5, 2.6, 0.3), (37, 15.6, 7, 3.6, 0.1), (62, 14.6, 5, 4, 0), (49.6, 13.8, 7, 3.8, 0.1), (40.6, 9.8, 6, 2.8, 0.4), (56, 9.4, 6, 3, 0.3), (48.6, 7, 5, 2.4, 0.5)],
                 gaps=[(45, 26, 2.2, 1.5), (55.6, 25.4, 2, 1.8), (36, 27.6, 2.4, 1.3), (40.6, 20.4, 1.3, 1), (52.6, 18, 1.5, 1.2), (32, 18.6, 1.5, 1), (57.6, 13.4, 1.0, 0.7)]),
        ],
        hedge=dict(x=11.4, z=(12, 60), h=1.1), fence=dict(x=-5.2, z=(9, 60), h=1.8),
        car=(38, 58), small=(29, 48), walk=(22, 51, 52), calm=False,
        # (where it lies), the pose it rides off, its way a pose, (where its successor comes loose), poses it starts and lands
        petals=[((47, 45), 6, (2.4, -0.6), (39, 27), 9, 22), ((50, 51), 7, (2.4, -0.2), (46, 29), 12, 26), ((32, 55), 5, (2, 0.2), (24, 29), 10, 27),
                ((20, 57), 3, (2, 0.2), (13, 32), 6, 24), ((25, 49), 99, (0, 0), (20, 28), 10, 25), ((14, 53), 2, (-2, 0.2), (17, 29), 13, 30)],
),
}
PLAN[False] = dict(
    sky=[(0, 1.5), (14, 1.75), (22, 3.0), (29, 5.2), (36, 7.4), (46, 9.2)], street=(14, 45, 2.7, 50.0), kerbs=(-2.0, 7.4), slant=0.35,
    sun=[(7.6, 8.9), (17, 21), (29, 39)],
    carpet=[(7.0, 11, 3.4, 4, 0.85), (6.6, 20, 3.4, 6, 0.75), (-1.6, 15, 2.0, 7, 0.85), (5.0, 8.6, 3.6, 1.5, 0.62), (-1.6, 8.8, 1.6, 2, 0.5), (2.0, 12, 3.0, 2.4, 0.36)],
    houses=[dict(x=14, z=(25, 36), back=6, wall=3.2, rise=2.0, holes=[]),
            dict(x=13.4, z=(12, 22), back=9, wall=3.4, rise=1.5, holes=[(54, 47, DOOR, HOLES), (60, 48, WINDOW, HOLES)])],
    shrubs=[(41, 48, 3.2, 3.8, 61), (36, 49, 3, 2.6, 62)],
    palms=[(5, 44, 5, -1.4, 'a'), (12, 44, 17, -1, 'c'), (60, 38, 3, 0, 'a'), (23, 44, 30, 0.6, 'c')],
    trees=[
        dict(seed=300, light=0.8, limbs=[[(29, 50, 1), (28.6, 46, 1), (26, 42, 1)], [(29, 46, 1), (32, 41, 1)]],
             back=[], pads=[(29, 40, 6, 2.4, -0.2), (25, 41, 3.4, 1.8, 0), (33, 40.6, 3.6, 2, -0.4)]),
        dict(seed=100, light=0.2, limbs=[[(4, 53, 2.6), (5, 48, 2), (3, 44, 2), (0, 39, 1)], [(5, 48, 2), (9, 43, 1.4), (14, 38.6, 1), (17, 36, 1)], [(8, 44, 1), (8, 37, 1)]],
             back=[(8, 37, 8, 3.4, 0), (16, 36.6, 4, 1.8, 0)],
             pads=[(2, 39, 5, 2.4, -0.4), (11, 38.4, 4.4, 2, -0.4), (14.6, 36.4, 4.4, 2.2, -0.2), (8, 35.4, 7, 3, 0), (2, 32, 6, 4, 0), (11, 33.4, 5, 2.6, 0.3), (4, 28.8, 4.6, 3, 0.4)],
             gaps=[(7, 39.4, 1.8, 1.1), (13, 36.4, 1.1, 0.9)]),
        dict(seed=200, light=0.1,
             limbs=[[(52, 58, 4), (50, 51, 3.2), (48, 46, 2.6), (43, 41, 2), (38, 38, 1.2), (34, 37.4, 1)], [(48.6, 47, 2.4), (52, 41, 1.8), (57, 35, 1.4), (61, 28, 1)],
                    [(44, 42, 1.4), (45, 36, 1.1), (44, 32, 1)], [(52.6, 40, 1.2), (52, 34, 1)]],
             back=[(54, 40.4, 11, 2.2, 0), (47, 37, 12, 3.6, 0), (37, 36.6, 6, 2.6, 0), (60, 33, 5, 5, 0)],
             pads=[(31, 37.6, 4.4, 1.9, -0.1), (38, 36.4, 6, 2.6, -0.2), (43.6, 39, 4.4, 1.8, -0.5), (52, 39.6, 5, 2, -0.5), (58, 39, 4.6, 2.4, -0.6), (61.4, 37, 4.2, 4, -0.6), (48, 36, 7, 3, -0.2), (57, 33.4, 6, 4.4, -0.2),
                   (37, 34.2, 5.6, 2.0, 0.3), (44.6, 33.2, 6.6, 2.5, 0.2), (51.6, 32.6, 5.6, 2.4, 0.3), (62, 27, 5, 5, 0), (60.6, 21.6, 4.2, 3.4, 0.4)],
             gaps=[(38, 39.4, 2.2, 1), (42, 35.8, 1.4, 0.9), (53.4, 35.6, 1.4, 0.9), (59.4, 29.8, 1.1, 1.1)]),
    ],
    hedge=dict(x=11.4, z=(9, 50), h=1.1), fence=dict(x=-5.2, z=(7, 50), h=1.8),
    car=(42, 62), small=(29, 55), walk=(22, 58, 53), calm=True,
    petals=[((49, 54), 6, (2.4, -0.4), (41, 38), 9, 22), ((51, 58), 7, (2.4, -0.2), (47, 40), 12, 26), ((33, 61), 5, (2, 0.2), (26, 41), 10, 27),
            ((21, 62), 3, (2, 0.2), (14, 40), 6, 24), ((26, 56), 99, (0, 0), (20, 38), 10, 25), ((14, 60), 2, (-2, 0.2), (17, 37), 13, 30)],
)


def hedge(T, S, q, seed):
    """A clipped hedge along the street, its top ragged, its face dappled in soft leaf tones."""
    on = S.sheet(q['x'], q['z'][0], q['z'][1], 0, q['h'])
    up = np.roll(on, -1, 0) & ~on & (_hash(XX, 0, seed) > 0.45)
    T.put(on | up, 'ca_pine', np.round(3.4 + 2.6 * (vn(XX, YY, 1.8, seed) - 0.4)))
    T.put(up | (on & ~np.roll(on, 1, 0)), 'ca_pine', 6.6)


def shrub(T, x, y, rx, ry, seed):
    """A round garden shrub in small leaf tufts, lit from the left."""
    tone, lean = tufts(seed, 2.6, 2.0)
    u, v = (XX - x) / rx, (YY - y) / ry
    T.put(np.hypot(u, v) + 0.5 * (tone - 0.5) < 1, 'ca_pine', np.round(np.clip(4.2 + 2.4 * (u * SUN[0] + v * SUN[1]) + 1.6 * (tone - 0.5) + lean, 1.4, 8)))


_STILL = {}


def still(art):
    """Everything behind the blossom: sky, palms, houses, the ground."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S = Street(*P['street'])
    T = Tones()
    T.put(YY < N, 'ca_sky', np.interp(YY, *zip(*P['sky'])))
    for q in P['palms']:
        palm(T, *q)
    top = np.round(S.eye - 3 - 2.5 * vn(XX, 0 * XX, 3.0, 8))
    T.put((YY >= top) & (YY < S.eye + 1), 'ca_pine', np.round(5.6 - 1.5 * (YY > top) + 1.0 * (vn(XX, YY, 2, 5) > 0.6)))
    ground(T, S, P)
    for q in P['houses']:
        bungalow(T, S, q)
    for q in P['shrubs']:
        shrub(T, *q)
    hedge(T, S, P['hedge'], 3)
    hedge(T, S, P['fence'], 5)
    _STILL[art] = T
    return T


def walker(im, P, p, x):
    """The walker and the dog with the person's left column at x."""
    row = P['walk'][1]
    keep = XX < P['walk'][2]
    _, pose, up = [q for q in DOG_TALE if q[0] <= p][-1]
    going = pose is None
    n = (steps_walked(p) // 2) % 2
    for r, a, b in ((row, 3, 9), (row, -4, 3)):
        a, b = max(0, x + a), max(0, x + b)
        im[r, a:b] = np.where(keep[r, a:b, None], im[r, a:b] * (0.8, 0.78, 0.86), im[r, a:b])
    dog = DOG[pose or 'ab'[n]]
    figure(im, WALK[n if going else 1], x, row, WALK_INK, keep)
    for i, j in ((-1, 4), (-2, 4), (-3, 4), (-4, 3), (-5, 3)):          # the lead
        if 0 <= x + i < N and keep[row - j, x + i]:
            im[row - j, x + i] = rgb(LEAD)
    figure(im, dog, x - 9, row - up, DOG_INK, keep)


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    g = breeze(p, None if art else ease((YY - 28) / 4))
    T = Tones()
    for q in P['trees']:
        crown(T, q, 'back', g)
        for limb in q['limbs']:
            stroke(T, limb)
        crown(T, q, 'pads', g)
    T.lay(im)
    C = Tones()
    C.sprite(SMALL, *P['small'], SMALL_INK)
    C.lay(im)
    for x in (P['walk'][0] - steps_walked(p), P['walk'][0] - steps_walked(p) + GAP):
        if -12 < x < N + 12:
            walker(im, P, p, x)
    C = Tones()
    C.sprite(CAR if art else CAR_SMALLER, *P['car'], CAR_INK)
    C.lay(im)
    petals(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'street')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (WALK_INK, DOG_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
