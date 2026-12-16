"""steam-train-hills: a little steam train climbs through the green Black Hills, for the South Dakota series on a 64x64 LED panel.

The picture. Late afternoon, the sun low on the left and off the panel. Round green hills with ponderosa pines of unlike height stand under a blue sky that goes to rose and gold, with one grey-violet granite outcrop. A railway
climbs from the lower left in a gentle curve, over a low wooden trestle and a creek. A dark round-boilered engine with a copper dome and a red cab, its tender and two plain red open-window coaches with cream roofs climb it; all are
of no real type and carry no name or number. In the flowering meadow below stands a mule deer.

The story, once a loop (48 frames at 200 ms). The train chugs up and goes behind the pines on the right; a strong puff of steam leaves the funnel on every beat, with a lighter one between, and each drifts back and thins away. The
deer, its head up, turns to watch the train go, then grazes. The engine comes in from the panel's left edge and the deer lifts its head again. There is one train: 32 poses of four columns make a lap of 128 columns.

How the motion keeps within the flash limits. The train moves on two frames of the three-frame beat and the steam on the third. Coach windows stand four columns apart, so they land on each other at every step. The rail climbs a row
only between blocks of four columns, so no window is cut in two. The ground right behind the track lies in shade.

The face. The line lies lower, pines and rock stand in the side columns and the steam stays at row 29 or below. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: domes (round hills), stand with HILL_PINES, train with ENGINE, TENDER and COACH, steam with PUFFS, deer with DEER.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'steam-train-hills'
FRAMES, SPEED = 48, 200
META = {"title": "Black Hills Steam", "category": "nature",
        "description": "A little steam train with red coaches climbs through the pine hills of the Black Hills in South Dakota, white steam drifting behind, as a mule deer lifts its head "
                       "in the meadow. #southdakota #steamtrain #pixelart"}
TEXT = ('#1C1250', '#520A30')          # the series' day pair, dark on pale

# The series' ramps used here, as the opener sets them, and this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # badlands rose beds: violet shade (0-2), plum rose (3-4), coral rose (5-6), coral pink (7-8), sunlit peach (9-10)
    'sd_rose': pk.make_ramp(['#3C2470', '#6C3A8C', '#AC4C88', '#E86C78', '#FF9C88', '#FFD4B0']),
    # badlands cream beds, sand and gravel: violet shade (0-2), mauve (3-4), rose (5-6), peach cream (7-8), cream (9-10)
    'sd_cream': pk.make_ramp(['#544A9C', '#8672BC', '#BE92C2', '#F0B4AE', '#FFDCAE', '#FFF8DA']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # Black Hills granite: deep violet (0-2), grey violet (3-4), lilac grey (5-6), rosy stone (7-8), sunlit (9-10)
    'sd_granite': pk.make_ramp(['#2A2860', '#50488C', '#8272B0', '#B89CC6', '#ECC4C4', '#FFEED0']),
    # lake and river by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'sd_water': pk.make_ramp(['#143070', '#1E5498', '#3280C0', '#66AEDC', '#AED8F0', '#FAF8EC']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # late afternoon sky: blue (0-2), pale periwinkle (3-5), rose pearl (6), peach (7-8), pale gold (9-10)
    'sd_hills_sky': pk.make_ramp(['#4C86D4', '#7EB0EA', '#B4CCF2', '#EED2DC', '#FFD8B0', '#FFEBB0']),
    # steam in low sun: blue grey-green shade (0-2), lilac (3-4), lilac white (5-6), cream (7-8), peach (9-10)
    'sd_hills_steam': pk.make_ramp(['#7C9CB4', '#A4B4D4', '#CCCCE8', '#F0E4EC', '#FFF6E4', '#FFE2B8']),
})
FINE = ('sd_hills_sky',)                    # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky

def sky(T, stops, glow=None, ramp='sd_hills_sky'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the hills

def domes(T, lumps, foot, seed=1, lift=0.0, ramp='sd_grass', lit=7.4, dark=3.4):
    """Round hills side by side, back ones first: each (middle column, top row, half width, height). Sunlit on the left flank, blue-green on the right one, in broad soft steps."""
    for i, (cx, top, a, h) in enumerate(lumps):
        u = (XX - cx) / a
        edge = np.round(top + h * np.clip(u * u, 0, 4) ** 0.9)
        v = (YY - edge) / h
        s = lit - (lit - dark) * ease((u + 0.75 + 0.35 * v) / 1.5) + 0.9 * (vn(XX + YY, YY, 5.0, seed + i) - 0.5)
        T.put((YY >= edge) & (YY <= foot), ramp, whole(s + lift, 1))


def crown(T, x, foot, tall, light=0.0, slim=0.36):
    """One pine of a far wood, ragged, broad in the upper half, with a point: sunlit on the left and blue-green on the right."""
    half = max(1.0, tall * slim)
    for j in range(tall):
        t = (j + 1) / tall
        w = half * min(1, 1.5 * t) ** 0.8 * (0.72 if (j + x) % 3 == 1 else 1.0)
        for c in range(-int(round(w)), int(round(w)) + 1):
            side = 6.8 if c < 0 else 5.2 if c == 0 else 3.4
            T.dot(x + c, foot - tall + 1 + j, 'sd_pine', side - 1.6 * t + light)


# the pines on the hills, by hand, by their height: n .. r steps 4 .. 8 of sd_pine, l m its shade, t trunk
HILL_PINES = {4: ['.p.', 'pom', 'onl', '.t.'],
              7: ['..p..', '.pom.', 'ponl.', '.onml', 'oonml', '.nml.', '..t..'],
              10: ['...p..', '..pn..', '..oml.', '.ponl.', '.onnml', 'pponl.', '.onnml', 'oonnml', '..nl..', '..t...', '..t...'][:10],
              14: ['...p...', '...on..', '..pnl..', '..onml.', '.ponl..', '..onml.', 'pponml.', '.onnmll', 'oonnml.', '.oonmml', '..nnl..', '...t...', '...t...', '...t...']}


def stand(T, trees):
    """Pines of unlike height on the hills: (height, column, foot row, steps lighter), far ones first."""
    for tall, x, foot, *light in sorted(trees, key=lambda t: t[2]):
        T.sprite(HILL_PINES[tall], x - len(HILL_PINES[tall][0]) // 2, foot, inks('sd_pine', (light or [0])[0], t=('sd_wood', 4.6) if tall > 10 else ('sd_pine', 1.4)))


# ponderosas: clumps of needles as (columns from the trunk, rows above its foot, half width, half height), back ones first, on alternate sides of a bare trunk
PINES = {'high': [(0, 26, 1, 2), (1, 24, 3, 1), (-2, 22, 3, 2), (2, 20, 4, 2), (-2, 17, 4, 2), (3, 15, 4, 1), (-3, 12, 4, 2), (2, 10, 3, 1)],
         'tall': [(0, 36, 1, 2), (-2, 34, 3, 1), (2, 32, 4, 2), (-3, 29, 4, 2), (3, 27, 4, 1), (1, 24, 4, 2), (-4, 21, 4, 2), (4, 19, 4, 2), (-2, 16, 4, 1), (4, 13, 3, 1)]}


def ponderosa(T, kind, x, foot, flip=False, light=0.0):
    """One near ponderosa: a warm bare trunk, orange toward the sun, and flat ragged clumps with gaps between them."""
    clumps, way = PINES[kind], -1 if flip else 1
    w = 2 if kind in ('tall', 'high') else 1
    for y in range(foot - clumps[0][1], foot + 1):
        for c in range(w):
            T.dot(x + c, y, 'sd_wood', ((6.6, 3.6) if w == 2 else (5.4,))[c] - (0.8 if (y * 5 + c) % 7 == 0 else 0) + 0.4 * light)
    for i, (dx, up, a, b) in enumerate(clumps):
        cx, cy = x + way * dx + (0.5 if w == 2 else 0), foot - up
        u, v = (XX - cx) / (a + 0.4), (YY - cy) / (b + 0.4)
        on = u * u + np.abs(v) ** 1.6 <= 1.02 + 0.8 * (vn(XX, YY, 1.6, 20 + i) - 0.5)
        s = 4.5 - 1.6 * u - 1.9 * v + 1.2 * (vn(XX, YY, 1.5, 40 + i) - 0.5)
        T.put(on, 'sd_pine', whole(np.clip(s, 1.6, 7.6) + light, 1))


def stone(T, lumps):
    """A low worn granite outcrop, wider than tall: lumps of (column, foot row, half width, height), back ones first, in flat tones, sunlit on the left."""
    for x, foot, a, h in lumps:
        u, v = (XX - x) / a, (foot + 0.5 - YY) / h
        on = (np.abs(u) ** 2.8 + np.clip(v, 0, 2) ** 2.8 <= 1) & (YY <= foot)
        s = np.where(u < -0.35, 7.4, np.where(u < 0.25, 5.4, np.where(u < 0.65, 3.8, 2.6))) + np.where(v > 0.78, 0.8, 0) - np.where(v < 0.3, 1.2, 0)
        T.put(on, 'sd_granite', whole(s + 1.2 * (vn(XX + 0.6 * YY, YY, 2.6, 5 + x) - 0.5), 1))
        if a >= 4:
            T.put(on & (XX == np.round(x + 0.15 * a + 0.25 * (foot - YY) * a / h)) & (v > 0.3), 'sd_granite', 2.6)


# ---- the line

def rail(art, x):
    """The rail's row at a column. It climbs a row only between one block of four columns and the next, where no coach window is ever cut in two."""
    return int(round(float(curve(PLAN[art]['line'], x // 4 * 4 + 1.5))))


def lay_line(T, art):
    """The track on its low bank: a rail, pale ballast and a shaded grass slope; over the creek a wooden trestle."""
    a, b = PLAN[art]['trestle']
    for x in range(N):
        y = rail(art, x)
        bridge = a <= x <= b
        T.dot(x, y, 'sd_steel', 2.0)
        T.dot(x, y + 1, 'sd_wood' if bridge else 'sd_cream', 6.6 if bridge else 6.6 if x % 3 else 5.0)
        for j in range(1, 8):                                     # the cutting behind the track lies in shade
            if j < 4 + 3 * float(vn(x, 0, 5.0, 8)):
                T.dot(x, y - j, 'sd_grass', 2.4 + 0.25 * j)
        if bridge:
            T.dot(x, y + 2, 'sd_wood', 2.6)
        else:
            for j, s in enumerate((3.6, 3.0, 3.8)):
                T.dot(x, y + 2 + j, 'sd_grass', s + (1.0 if float(vn(x, j, 3.0, 3)) > 0.6 else 0))


def creek(T, art):
    """A small creek that comes out from under the trestle and winds down through the meadow."""
    path = PLAN[art]['creek']
    rows = [p[0] for p in path]
    a, b = (np.round(np.interp(YY, rows, [p[i] for p in path])) for i in (1, 2))
    on = (YY >= rows[0]) & (XX >= a) & (XX <= b)
    T.put((YY >= rows[0]) & (XX >= a - 1) & (XX <= b + 1), 'sd_grass', 2.6)
    n = vn(XX * 0.35, YY * 1.0, 1.6, 12)
    T.put(on, 'sd_water', whole(4.2 + 2.2 * (n > 0.62) - 1.2 * (n < 0.3) + 0.02 * (64 - YY), 1))


def trestle(T, art):
    """The trestle's posts, each ending under the deck beam."""
    for i, (x, foot) in enumerate(PLAN[art]['posts']):
        for y in range(rail(art, x) + 3, foot + 1):
            T.dot(x, y, 'sd_wood', 6.0 if i % 2 == 0 else 4.0)


# ---- the train, our own: a round dark boiler with a copper dome and funnel band, a red cab, a tender, and two plain open-window coaches
# K boiler, H its sunlit top, h half light, D boiler in shade, S smokebox, F funnel, C copper, c copper in shade, R red, r and q red in shade, W cream, w cream in shade, O opening, B buffer beam,
# L lamp, k underframe, o wheel
ENGINE = ['...............FFF.',
          'WWWWWW.........CCC.',
          'wwwwww...CC.....F..',
          '.ROORr..CCCc....F..',
          '.ROORr..Cccc...SSS.',
          '.ROORHHHHHHHHHHHHS.',
          '.RRRRhhhhhhhhhhhSSL',
          '.RrrrKKKKKKKKKKKSSS',
          '.rrrrKKKKKKKKKKKSSS',
          '.rrrrDDDDDDDDDDDSS.',
          '.RRRRRRRRRRRRRRRRRB',
          '.kkkkkkkkkkkkkk.kBB',
          '..kkkkkkkkkkkk...RB',
          '..................R']
TENDER = ['.khkhk..',
          'RRRRRRR.',
          'RRRRRRr.',
          'rrrrrrrq',
          'rrrrrrrq',
          'kkkkkkkk',
          'kookookk',
          '.ookoo..']
COACH = ['.WWWWWWWWWWWW...',
         'wwwwwwwwwwwwww..',
         'RRRRRRRRRRRRRR..',
         'ROORROORROORRr..',
         'ROORROORROORRr..',
         'RRRRRRRRRRRRRrqq',
         'rrrrrrrrrrrrrrqq',
         'rrrrrrrrrrrrrrqq',
         'kkkkkkkkkkkkkkkk',
         'kookkookkookkkkk',
         '.oo..oo..oo.....']
INKS = dict(K=('sd_steel', 2.6), H=('sd_steel', 9.2), h=('sd_steel', 4.2), D=('sd_steel', 1.2), S=('sd_steel', 1.2), F=('sd_steel', 1.6), C=('sd_lamp', 5.4), c=('sd_lamp', 3.4), R=('sd_barn', 4.6), r=('sd_barn', 3.0),
            W=('sd_white', 8.4), w=('sd_cream', 5.6), O=('sd_steel', 1.0), B=('sd_barn', 5.0), L=('sd_lamp', 9.0), q=('sd_barn', 2.0), k=('sd_steel', 0.8), o=('sd_steel', 3.2))
FUNNEL = 2.0                          # the funnel's middle behind the front
STEP, LAP = 4, 128                    # columns a pose, columns a lap: 32 poses bring the one train back to its place


def front(art, p):
    """The column of the engine's front at pose p, between -8 and 120."""
    return (PLAN[art]['front'] + STEP * p + 8) % LAP - 8


def wheel(T, x, y, big):
    """One driving wheel, its lowest row on row y."""
    rows = ['.ttt.', 'tooot', 'tooot', 'tooot', '.ttt.'] if big else ['.t.', 'tot', '.t.']
    T.sprite(rows, x, y, dict(t=('sd_steel', 1.0), o=('sd_barn', 3.0)))


def train(T, art, p):
    """The train at pose p. Each column of it stands on the rail under it, wheels, funnel, dome and cab stay whole."""
    f = front(art, p)

    def piece(rows, x0, whole_=()):
        if x0 > PLAN[art]['cover'] - 3:                           # gone behind the pines but for a scrap
            return
        for i in range(len(rows[0])):
            x = x0 + i
            for lo, hi in whole_:
                if lo <= i <= hi:
                    x = x0 + (lo + hi) // 2
            y = rail(art, min(N + 8, max(-8, x))) - len(rows)
            for j, row in enumerate(rows):
                if row[i] in INKS and x0 + i < PLAN[art]['cover'] - 1:
                    T.dot(x0 + i, y + j, *INKS[row[i]])

    for n in (1, 0):
        piece(COACH, f - 18 - 9 - 16 * n - 15)
    piece(TENDER, f - 18 - 8, whole_=((0, 6),))
    x0 = f - 18
    piece(ENGINE, x0, whole_=((0, 5), (8, 11), (15, 17)))
    at = [x0 + 2, x0 + 8]
    if x0 > PLAN[art]['cover'] - 3:
        return
    for x in at:
        wheel(T, x, rail(art, x + 2) - 1, True)
    wheel(T, x0 + 14, rail(art, x0 + 15) - 1, False)
    turn = (p + 1) % 4                                            # a quarter turn a pose: four columns
    dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[turn]
    for x in range(at[0] + 2 + dx, at[1] + 2 + dx + 1):           # the side rod from one wheel's pin to the other's
        T.dot(x, rail(art, x) - 3 + dy, 'sd_steel', 7.4)


# ---- the steam

PUFFS = [(0.5, 1.0), (1.0, 0.0), (0.42, -1.0), (1.28, 1.2), (0.55, 0.8), (0.86, -0.6), (0.4, -0.5), (1.12, 0.5)]     # (size, rows higher): a strong puff on each beat and a lighter one between, all unlike


def steam(im, art, p, q):
    """The steam laid over the finished picture: each puff left the funnel as it passed, rises, drifts back and thins away. q: the pose up to which puffs have left; p: the train's pose, for the wisp at the funnel's mouth."""
    P = PLAN[art]
    thick, tone = np.zeros((N, N)), np.zeros((N, N))
    for age in range(10, -1, -1):
        e = q - age
        x0 = front(art, e) - FUNNEL
        if not -6 <= x0 <= P['cover'] + 2:
            continue
        big, up = PUFFS[e % 8]
        x = x0 - 1.0 * age - 0.4
        r = (1.5 + 2.3 * (1 - math.exp(-age / 3.0))) * big
        y = rail(art, x0) - 15.2 - (P['rise'] + up) * (1 - math.exp(-age / 3.0))
        if not art:                                               # low on the face, well under the date
            y = max(y, 29.6 + r)
        u, v = (XX - x) / (r * 1.2), (YY - y) / r
        d = 1 - u * u - v * v + 1.1 * (vn(XX + 3 * e, YY, 2.2, 7 * (e % 8)) - 0.5) * min(1, age / 3)
        mass = np.clip(d * 2.4, 0, 1) * (1 - age / 11) ** (0.7 if big > 0.7 else 1.3)
        lit = 7.4 - 3.0 * u - 2.4 * v
        take = mass > thick * 0.8
        tone = np.where(take & (mass > 0.05), lit, tone)
        thick = np.maximum(thick, mass)
    x0 = front(art, p) - FUNNEL
    if -2 <= x0 <= P['cover']:
        up = rail(art, x0) - 15 - YY                              # 2 px wide, and on every second pose a pixel more to the left
        wisp = (XX >= x0 - (1 if p % 2 else 0)) & (XX <= x0 + 1) & (up == 0) | (XX >= x0 - 1) & (XX <= x0) & (up == 1) & (p % 2 == 1)
        thick, tone = np.where(wisp, 1, thick), np.where(wisp, 8.0, tone)
    part = np.select([thick > 0.62, thick > 0.42, thick > 0.2], [1.0, 0.68, 0.36], 0.0)
    if not art:
        part[:29] = 0
    c = colours('sd_hills_steam', whole(np.clip(tone, 2.5, 10), 1))
    im[:] = im * (1 - part[..., None]) + c * part[..., None]


# ---- the deer, 10 px, a mule deer with big ears, facing left: j .. s steps 0 .. 9 of sd_hide, w white
DEER = {'up': ['m..m......', 'nm.mn.....', '.noon.....', 'qpjoo.....', 'jq.oo.....', '...oqqppo.', '...ooppoow', '...nonnoow', '...n.m..nn', '...n.m..n.', '...l.l..l.'],
        'back': ['.m..m.....', '.nm.mn....', '..noon....', '..oojonj..', '...ooo....', '...oqqppo.', '...ooppoow', '...nonnoow', '...n.m..nn', '...n.m..n.', '...l.l..l.'],
        'half': ['..........', '..........', '..........', 'm..m......', '.nmmn.....', '.noooqppo.', 'qpjooppoow', 'jq.nonnoow', '...n.m..nn', '...n.m..n.', '...l.l..l.'],
        'graze': ['..........', '..........', '..........', '..........', '..........', '...oqqppo.', '..oooppoow', 'mmoononnoow'[:10], 'noon.m..nn', 'pjon.m..n.', 'jq.l.l..l.']}
HEADS = [(0, 'up'), (5, 'back'), (16, 'half'), (17, 'graze'), (25, 'half'), (26, 'up')]


def deer(T, art, p):
    pose = [name for at, name in HEADS if at <= p][-1]
    x, foot = PLAN[art]['deer']
    for i, s in enumerate((4.6, 4.0, 3.6, 3.6, 3.6, 3.6, 4.0, 4.4, 4.8)):                 # its shadow, away from the sun
        T.dot(x + 4 + i, foot + 1 - (i > 5), 'sd_grass', s)
    T.sprite(DEER[pose], x, foot, inks('sd_hide', w=('sd_white', 8.6)))


# ---- flowers in the meadow

# small plants by hand: h a bloom, d its shaded side, g stem
BLOOMS = {'tall': ['.h.', 'hd.', '.gh', '.gd', 'g..'], 'pair': ['h..', 'dh.', 'gg.', '.g.'], 'low': ['hh', 'gd'], 'one': ['h', 'g']}


def flowers(T, art):
    """A few meadow flowers in unlike groups: yellow sweet clover, white yarrow and pink wild bergamot."""
    for kind, x, foot, ramp, step in PLAN[art]['flowers']:
        for j, row in enumerate(BLOOMS[kind]):
            T.sprite([row], x, foot - len(BLOOMS[kind]) + 1 + j, dict(h=(ramp, step), d=(ramp, step - 2.4), g=('sd_grass', 3.6)))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (7, 2.5), (12, 5.5), (17, 7.5), (22, 9.0)], glow=(-4, 14, 26, 1.2, 0.5),
        far=[(8, 15, 22, 12), (36, 13, 18, 10), (60, 16, 16, 10)],
        hills=[(50, 15, 22, 18), (20, 20, 20, 16), (-4, 22, 14, 18), (40, 26, 18, 16)],
        line=[(-12, 50.5), (0, 49), (14, 47), (28, 45), (42, 42), (54, 38.5), (64, 35), (76, 31)],
        trestle=(12, 27), posts=[(13, 53), (17, 56), (22, 57), (26, 52)],
        creek=[(50, 18, 22), (53, 17, 22), (57, 12, 19), (60, 6, 16), (63, 0, 13)],
        trees=[[(7, 56, 23, 0.4), (4, 40, 25, 0.5), (7, 54, 28, 0.2), (4, 47, 26, 0.4)],
               [(4, 11, 24, 0.5), (7, 15, 25, 0.4), (7, 21, 24, 0.4), (10, 18, 30), (10, 25, 29, 0.2), (10, 30, 33), (7, 28, 25, 0.4)],
               [(10, 1, 31, 0.3), (7, 5, 28, 0.5), (14, 8, 39), (14, 2, 45), (10, 13, 37, 0.3), (14, 18, 42), (10, 23, 40), (14, 27, 43), (10, 11, 46)],
               [(7, 35, 33, 0.3), (4, 39, 29, 0.5), (4, 46, 28, 0.5), (10, 32, 40), (4, 52, 30, 0.3), (10, 48, 35), (7, 53, 34, 0.2), (7, 43, 35, 0.2)]],
        front=53, hold=[], cover=57, rise=4.5, deer=(45, 59),
        stones=[(47, 22, 4, 9), (52, 23, 4, 7), (43, 21, 3, 3)],
        fore=[('tall', 63, 50, True)], young=(61, 44, 25),
        flowers=[('tall', 26, 61, 'sd_clover', 7.0), ('pair', 30, 63, 'sd_clover', 7.0), ('one', 23, 63, 'sd_clover', 7.0), ('low', 34, 60, 'sd_clover', 6.6), ('pair', 37, 64, 'sd_rose', 7.0), ('one', 31, 57, 'sd_rose', 7.0), ('low', 1, 56, 'sd_white', 8.0), ('one', 5, 54, 'sd_white', 8.0), ('low', 58, 62, 'sd_white', 8.0), ('tall', 61, 60, 'sd_rose', 7.0), ('one', 57, 56, 'sd_clover', 7.0)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 0.5), (12, 2.0), (21, 4.5), (26, 6.5), (32, 8.5)], glow=(-4, 26, 26, 1.0, 0.5),
    far=[(8, 29, 22, 10), (36, 29, 18, 10), (60, 28, 16, 10)],
    hills=[(64, 20, 14, 18), (-2, 22, 13, 16), (24, 31, 22, 14), (46, 32, 18, 14)],
    line=[(-12, 55.5), (0, 54), (14, 52.5), (28, 50.5), (42, 48), (54, 45), (64, 42), (76, 39)],
    posts=[(13, 58), (17, 60), (22, 61), (26, 57)],
    creek=[(56, 18, 22), (58, 16, 21), (61, 10, 18), (63, 6, 16)],
    hold=[(51, 35, 15, 14), (27, 37, 46, 47)], rise=2.0, deer=(45, 62), trees=[[(10, 62, 38, 0.4), (7, 57, 39), (10, 54, 40, 0.2)],
           [(10, 1, 31, 0.4), (7, 5, 30, 0.4), (14, 2, 41), (10, 7, 35)],
           [(7, 15, 43), (14, 20, 46), (10, 25, 43, 0.4), (14, 29, 47), (4, 17, 36, 0.4), (4, 24, 34, 0.4), (10, 10, 49), (7, 33, 44, 0.4)],
           [(7, 41, 39, 0.3), (4, 46, 35, 0.4), (4, 50, 37, 0.3), (7, 53, 40), (14, 33, 47), (10, 37, 43)]], flowers=[(k, x, min(64, y + 3), r, v) for k, x, y, r, v in [('tall', 26, 59, 'sd_clover', 7.0), ('pair', 30, 61, 'sd_clover', 7.0), ('low', 34, 59, 'sd_clover', 6.6), ('one', 37, 60, 'sd_rose', 7.0), ('low', 1, 57, 'sd_white', 8.0), ('low', 58, 60, 'sd_white', 8.0), ('one', 60, 57, 'sd_rose', 7.0)]], stones=[(60, 30, 3, 7), (57, 32, 3, 4)], fore=[('high', 63, 57, True)], young=(61, 51, 24))

_STILL = {}


def still(art):
    """Everything that never moves, painted once."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    sky(T, P['sky'], P['glow'], 'sd_hills_sky')
    domes(T, P['far'], 63, 4, ramp='sd_prairie', lit=4.4, dark=2.2)
    for i, d in enumerate(P['hills']):
        domes(T, [d], 63, 10 + i, lit=5.6 if i == 3 else 7.4)        # the one behind the engine keeps a calm green
        stand(T, P['trees'][i])
    stone(T, P['stones'])
    ground = YY >= np.round(curve(P['line'], XX)) + 1
    n = vn(XX * 0.28, YY * 1.1, 2.6, 3) + 0.3 * (vn(XX, YY, 1.4, 5) - 0.5)
    T.put(ground, 'sd_grass', whole(5.2 + 2.8 * np.clip(n, 0, 1), 1))
    lay_line(T, art)
    creek(T, art)
    trestle(T, art)
    flowers(T, art)
    uncross(T)
    _STILL[art] = T
    return T


def steam_pose(k):
    """The steam's pose at frame k: it moves on only while the train holds still, so that each beat's puff stands free before the next."""
    return (k + 1) // 3 * 2 - 1


def frame_at(k, art):
    p = beat(k)
    S, T = still(art), Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    train(T, art, p)
    deer(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, art, p, steam_pose(k))
    F = Tones()
    crown(F, *PLAN[art]['young'], 0.5, 0.3)
    for t in PLAN[art]['fore']:                                   # the pines behind which the train goes
        ponderosa(F, *t)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        fr = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
        for x, y, k, like in PLAN[art]['hold']:                   # a pixel that would blink for a single frame keeps its neighbour frame's colour
            fr[k, y, x] = fr[like, y, x]
        _CACHE[art] = fr
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'train')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('sd_hills_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
