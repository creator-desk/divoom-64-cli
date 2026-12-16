"""torngat-mountains: a row of dark saw-toothed peaks over a Labrador fjord in low gold light, with drift ice and a tiny polar bear, for the Newfoundland and Labrador series.

The picture. Late on a June evening the sun is low in the west, out of sight to the left. Four unlike peaks of very old rock stand shoulder to shoulder, blue-black and plum in shade, their west faces copper and gold above
the mountains' own shadow, with old snow in the gullies and a violet rank behind. At their foot runs a low shore of moss and russet dwarf birch with a rise of bare rock at its end, and behind that the fjord goes on
round the corner. In front the water lies flat in level bands of teal and deep blue, with the peaks' gold in level pieces on it and nine pieces of drift ice, cream and rose on top and blue at the side.
A polar bear, nine pixels long, walks the shore against the shaded foot of the mountains, where its cream coat shows best.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat): the bear walks, stops, lifts its nose to the wind and walks on behind the rise; the shadow climbs the peaks by three rows and sinks back;
the ice drifts two pixels; a small piece rolls over and one ring spreads from it.

How the loop closes: the bear walks 2 px a pose for 22 of the 32 poses; the ground dips where it goes behind the rise, and while it is hidden there its place moves 44 px back, off the panel's left edge, so it comes in again at once and there is never a
second one. Shadow, ice and the gold on the water each take one whole turn.

The face. The two high peaks keep to the side columns above row 28 and the teeth between them stay below it, so that clock and date lie on plain evening sky and nothing beside them changes.

Helpers of this design: peak (a mountain from an outline and hand-laid faces that start on the skyline and widen downward, with its sunlight kept apart), evening (lays that sunlight above the line of the mountains'
shadow, along the rock's own ramp), tundra and knoll (the shore and its bare rise), fjord (flat water with gold pieces laid by hand), ICE and ROLL (drift ice), ring, BEAR with bear.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'torngat-mountains'
FRAMES, SPEED = 48, 200
META = {"title": "Torngat Mountains", "category": "nature",
        "description": "Dark saw-toothed peaks stand over a Labrador fjord in low gold light, ice drifts on the still water, and a tiny polar bear walks the "
                       "far shore. #labrador #mountains #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')         # the series' day pair: a clock in shaded house red, a date in iceberg cobalt
TEXT_MIN_LUMA = 0.30                  # the least relative luminance of any pixel behind it

# Ramps, shadow .. full light, 11 steps (0-10): the series' own, then this design's
pk.register_ramps({
    # evening sky: blue (0-2), periwinkle (3-4), rose (5-6), apricot (7-8), gold (9-10)
    'nl_evening': pk.make_ramp(['#6C94D4', '#9CACE0', '#CCB8DC', '#F4B4B4', '#FFC084', '#FFE49C']),
    # iceberg ice in shade: cobalt (0-2), blue (3), turquoise (4-5), pale aqua (6-7), cold white (8-10)
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    # iceberg ice in low sun: clear blue (0-1), pale blue (2-3), rose (4), apricot (5-6), cream (7-8), warm white (9-10)
    'nl_berg': pk.make_ramp(['#6CA8DC', '#A8C8EC', '#E4CCDC', '#FFD2B4', '#FFEAD0', '#FFFDF6']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # old dark rock, from evening shade into low sun: blue-black (0-1), plum (2-3), wine (4), copper (5-6), gold (7-8), pale gold (9-10)
    'nl_torngat_rock': pk.make_ramp(['#111A3C', '#2A2250', '#582C58', '#AC5048', '#F09C50', '#FFDE98']),
    # the rank behind, in haze: slate blue (0-2), violet (3-4), mauve (5-6), rose (7-8), apricot (9-10)
    'nl_torngat_far': pk.make_ramp(['#35427C', '#52549A', '#7C6CA8', '#B288AC', '#E8AC9C', '#FFD49C']),
    # old snow in the gullies: blue shade (0-2), pale blue (3-4), lilac (5-6), rose (7), cream (8-10)
    'nl_torngat_snow': pk.make_ramp(['#4A66A8', '#7C98CC', '#AFC0E4', '#E2CCDC', '#FFE2C4', '#FFF6DC']),
    # low tundra: ink teal (0-1), deep moss (2-3), moss green (4-5), gold moss (6-7), pale gold (8-10)
    'nl_torngat_moss': pk.make_ramp(['#12283C', '#1E4440', '#3E6A3C', '#84923C', '#D4B44C', '#FFE48C']),
    # dwarf birch and bearberry: plum (0-1), wine (2-3), russet (4-5), rust orange (6-7), gold (8-10)
    'nl_torngat_russet': pk.make_ramp(['#2A1C3C', '#5C2840', '#98443C', '#D0703C', '#F4AC54', '#FFDC94']),
    # still fjord with the evening in it: ink blue (0-1), deep blue (2-3), teal (4-5), lilac blue (6), rose (7-8), gold (9-10)
    'nl_torngat_water': pk.make_ramp(['#0A1A40', '#123864', '#1C6080', '#7088B0', '#EC9C84', '#FFD488']),
    # a polar bear's coat: violet (0-2), lilac (3-5), rose cream (6-7), cream (8-10)
    'nl_torngat_bear': pk.make_ramp(['#5C5484', '#8C80A8', '#C0AEC0', '#EED2BC', '#FFF0CC', '#FFFCEC']),
})
FINE = ('nl_evening',)                # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nl_evening'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- the mountains

def row_line(pts):
    """A hand-laid line of (column, row) points from the top down: its column at every row."""
    return np.interp(np.arange(N), [r for _, r in pts], [c for c, _ in pts])


def peak(T, sun, M):
    """One saw-toothed mountain. M['outline']: its corners. M['faces']: hand-laid lines from the skyline down, left to right, each (line, shade step, sun steps) for the face to the right of it and below its first point;
    a pair that starts at one point is a spur or a hollow that widens downward. Every edge jogs a pixel every few rows and each face breaks into leaning slabs. M['snow']: (line, width at the top, width at the foot, step)."""
    on = poly(M['outline'])
    rows, ramp, seed = YY.astype(int), M.get('ramp', 'nl_torngat_rock'), M.get('seed', 1)
    tone, light, part = np.full((N, N), float(M['base'][0])), np.full((N, N), float(M['base'][1])), np.zeros((N, N))
    for i, (line, shade, sunny) in enumerate(M['faces']):
        jog = np.round(1.5 * (_hash(np.floor((YY + 3 * i) / (3 + i % 2)), i, seed) - 0.5))
        right = (XX >= row_line(line)[rows] + jog - 0.01) & (YY >= line[0][1])
        tone, light, part = np.where(right, shade, tone), np.where(right, sunny, light), np.where(right, i + 1, part)
    long = 3 + np.floor(4 * _hash(part, 0, seed))
    lean = np.where(_hash(part, 1, seed) > 0.4, 0.9, -0.7)
    slab = np.floor((YY + lean * XX + 20 * _hash(part, 2, seed) + 64) / long)
    rough = M.get('rough', 0.8)
    T.put(on, ramp, whole(tone + rough * (_hash(part, slab, seed + 3) - 0.5), 2))
    sun[on] = (light * (1 - 0.3 * rough * (_hash(part, slab, seed + 5) > 0.62)))[on]
    for line, w0, w1, step in M.get('snow', ()):
        y0, y1 = line[0][1], line[-1][1]
        u = (YY - y0) / max(1, y1 - y0)
        mid = row_line(line)[rows] + np.round(1.2 * (_hash(np.floor(YY / 2), y0, seed + 8) - 0.5))
        wide = w0 + (w1 - w0) * u
        patch = on & (YY >= y0) & (YY <= y1) & (XX >= mid) & (XX < mid + np.maximum(1, np.round(wide)))
        T.put(patch, 'nl_torngat_snow', whole(step + 1.0 * (XX == mid) - 1.2 * u, 2))
        sun[patch] = np.minimum(sun, 3.5)[patch] * 0.8
    return on


def evening(T, sun, line):
    """The painting with the low sun on it: each sunlit face rises along its own ramp above the row `line` of the mountain's shadow, its edge ragged, three rows deep."""
    edge = line + 2.4 * (vn(XX, 0 * XX, 4.0, 5) - 0.5)
    out = Tones()
    over(out, T)
    out.step = np.where(out.step >= 0, np.clip(out.step + whole(sun * ease((edge - YY) / 5.0 + 0.5), 2), 0, 9.8), -1)
    return out


# ---- the shore

def tundra(T, crest, foot_, lit=0.0, lee=99, seed=2, rocks=True):
    """Low ground from a crest line down to a level foot: gold moss on the crest, moss green and russet in long broken patches falling with the slope, dark wet stones along the water."""
    top, low = np.round(np.interp(XX, *zip(*crest))), np.round(np.interp(XX, *zip(*foot_)))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= low)
    deep = (YY - top) / np.maximum(1, low - top)
    a = vn(XX + 2.0 * YY, 2.4 * YY, 6.0, seed)
    lit = lit - 1.6 * (XX + 2.0 * a > lee + 0.8 * (YY - top))
    T.put(on, 'nl_torngat_moss', whole(np.clip(5.0 - 2.6 * deep + 1.8 * (a - 0.5) + lit, 0.6, 8), 1))
    T.put(on & (vn(XX - 1.5 * YY, 2.2 * YY, 5.0, seed + 4) > 0.56) & (YY > top), 'nl_torngat_russet', whole(np.clip(5.0 - 2.4 * deep + 2.2 * (a - 0.5) + lit, 1, 8), 1))
    T.put(on & (YY == top), 'nl_torngat_moss', whole(6.6 + lit + 1.2 * (a - 0.5), 1))
    if rocks:
        T.put(on & (YY == low), 'nl_torngat_rock', whole(0.6 + 1.6 * (vn(XX, 0 * XX, 2.2, seed + 6) > 0.6), 1))
    return on


# the old rock of the rise, worn by ice: flat leaning planes laid by hand from the left end of its foot, (step, corners), in the sun on the left and in shade on the right
PLANES = [(6.0, [(-1, 2), (-1, -12), (6, -12), (8, -8), (6, -4), (8, 2)]),
          (5.0, [(8, 2), (6, -4), (8, -8), (6, -12), (13, -12), (12, -7), (14, -3), (13, 2)]),
          (4.2, [(13, 2), (14, -3), (12, -7), (13, -12), (17, -12), (18, -6), (17, 2)]),
          (3.4, [(17, 2), (18, -6), (17, -12), (34, -12), (34, 2)])]


def knoll(T, on, crest, x0, foot):
    """Bare rock breaking out of the rise (the mask `on`, already painted as tundra): its planes between a ragged cap of moss and an apron of tundra along the foot."""
    top = np.round(np.interp(XX, *zip(*crest)))
    bare = on & (YY > top + 1 + (vn(XX, 0 * XX, 2.0, 3) > 0.6)) & (YY < foot - 1 - np.round(1.6 * vn(XX, 0 * XX, 4.0, 8)))
    for step, pts in PLANES:
        T.put(bare & poly([(x0 + x, foot + y) for x, y in pts]), 'nl_torngat_rock', step)


# grey boulders left by the old glacier: h lit corner, g face, f shade, e foot
STONES = {'tall': ['.hg.', 'hggf', 'hgff', 'gffe']}
STONE_INKS = dict(h=('nl_torngat_rock', 7.0), g=('nl_torngat_rock', 5.0), f=('nl_torngat_rock', 3.4), e=('nl_torngat_rock', 1.0))


# ---- the fjord and its ice

def fjord(T, reach, bands, gleams, p):
    """Flat water, its far edge at the rows `reach` (it goes on behind the low shore at one side): level bands from pale far off to ink near us, each edge broken into long dashes, and the gold of the peaks lying on it in level pieces laid by hand, (row, column, length, step), swaying a pixel in pairs of rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    T.put(YY >= np.round(np.interp(XX, *zip(*reach))), 'nl_torngat_water', s)
    for y, x, long, step in gleams:
        sway = int(round(0.9 * math.sin(2 * math.pi * (p / BEATS + 0.31 * (y // 2)))))
        for q in range(long):
            T.dot(x + q + sway, y, 'nl_torngat_water', step)


# drift ice, each piece drawn by hand: s r cream and rose tops in the sun, q p pale blue tops, m l k its blue side, w the glow under water
ICE = {
    'raft': ['.....ssr........',
             '..sssssrrrqq....',
             'ssssrrrrqqqqqqp.',
             'mmnmmmlmmmlllll.',
             '.kk.wwwwkwww.k..'],
    'slab': ['...ssrr...',
             'ssssrrqqp.',
             'nmmmllmll.',
             '.kwww.kk..'],
    'wedge': ['.sr....',
              'ssrqq..',
              'ssrqqqp',
              'mmllkll',
              '.kww.k.'],
    'plate': ['..sssrrq.',
              'mmmllmll.',
              '..kww.k..'],
    'cake': ['.ssrq',
             'nmmll',
             '.kw..'],
    'chip': ['ssq',
             'mll'],
    'far': ['ssrqq',
            '.lll.'],
    'bit': ['sq'],
}
ICE_INKS = dict(s=('nl_berg', 8.6), r=('nl_berg', 5.0), q=('nl_ice', 7.6), p=('nl_ice', 6.6), n=('nl_ice', 6.0), m=('nl_ice', 4.6), l=('nl_ice', 3.4), k=('nl_ice', 1.4), w=('nl_torngat_water', 5.2))
# the small piece that rolls: upright, leaning, over, flat, and settling back
ROLL = [['.sr.', 'ssrq', 'mmll'],
        ['..sr', '.srq', 'mmll'],
        ['...s', 'mssr', '.mll'],
        ['.mss', 'mssr', '.ml.'],
        ['.ss.', 'mssr', 'mmll']]


def ring(T, x, y, r, strength, flat=0.34):
    """One ripple round (x, y): two open arcs, the near one longer, the water's own ramp lifted."""
    i = T.index('nl_torngat_water')
    seen = set()
    for t in np.linspace(0, 2 * math.pi, int(16 * r) + 8, endpoint=False):
        a = (t / math.pi) % 2
        if not (0.14 < a < 0.80 or 1.25 < a < 1.62):
            continue
        q, w = int(math.floor(x + r * math.cos(t) + 0.5)), int(math.floor(y + r * flat * math.sin(t) + 0.5))
        if 0 <= q < N and 0 <= w < N and (q, w) not in seen and T.name[w, q] == i and T.step[w, q] < 6:
            seen.add((q, w))
            T.step[w, q] = min(6.5, T.step[w, q] + strength)


# ---- the bear, 9 px long, drawn by hand, walking right: w cream, v rose cream, u its far legs, k nose. Feet that stand keep their own ground pixels: each pose is 2 px further on
_BACK = ['..www.....',
         '.wwwwwww..',
         '.wwwwwwwww',
         '.vwwwvvwwk']
BEAR = {'a': _BACK + ['.uwwvwwu..', '..ww...u..'],
        'b': _BACK + ['.ww.uvww..', 'ww...u....'],
        'c': _BACK + ['.wwu.uww..', '...u..ww..'],
        'd': _BACK + ['.uvwwwu...', '.u..ww....'],
        'stand': _BACK + ['.ww.vwwu..', '.ww.uwwu..'],
        'up': ['.......wwk',
               '..wwwwwww.',
               '.wwwwwwwv.',
               '.wwwwwwv..',
               '.vwwwwv...',
               '.ww.vwwu..',
               '.ww.uwwu..']}
BEAR_INKS = dict(w=('nl_torngat_bear', 8.2), v=('nl_torngat_bear', 5.6), u=('nl_torngat_bear', 3.0), k=('nl_torngat_bear', 0.4))
STEPS = 'abcd'


STANDING, LIFT = range(6, 16), range(8, 14)       # the poses in which it stands, and in which its nose is up in the wind


def bear(T, p, walk, hide):
    """The bear at pose p. walk: (its column at pose 0, (column, row) points of the ground under it). It walks 2 px a pose, stands a while, walks on behind the rise (the mask `hide`), and while hidden there its next round
    begins off the panel's left edge, 44 px back, so there is never a second one."""
    x0, ground = walk
    m = sum(1 for q in range(1, p + 1) if q not in STANDING)
    x = x0 + 2 * m
    if x > 32:
        x -= 44
    B = Tones()
    B.sprite(BEAR['up' if p in LIFT else 'stand' if p in STANDING else 'abcd'[m % 4]], x, int(round(float(np.interp(x + 4, *zip(*ground))))), BEAR_INKS)
    over(T, B, ~hide)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 1.0), (15, 2.5), (21, 4.5), (27, 6.75), (33, 8.5)], glow=(0, 32, 22, 1.6, 0.6),
        far=[dict(outline=[(-1, 40), (-1, 22), (4, 19), (7, 23), (10, 22), (14, 27), (27, 24), (30, 19), (32, 21), (34, 17), (37, 23), (40, 21), (46, 25), (51, 20), (53, 22), (56, 17), (60, 22), (65, 19), (65, 40)],
                  ramp='nl_torngat_far', base=(3.4, 2.6), rough=0.8, seed=3, faces=[])],
        peaks=[
            # right: a leaning horn that runs off the panel
            dict(outline=[(44, 40), (49, 31), (53, 25), (56, 20), (57.4, 16), (59, 13.4), (60.4, 13), (61.6, 15.6), (63, 17), (65, 21), (65, 40)], base=(1.5, 6.0), seed=14,
                 faces=[([(60.4, 13), (60, 18), (61.4, 23), (60, 30), (62, 40)], 0.5, 0)],
                 snow=[([(61.4, 17), (62, 22), (64, 28)], 1, 3, 3.8)]),
            # left: cut by the panel's edge, its steep side to the right
            dict(outline=[(-1, 40), (-1, 15), (1, 12.4), (2, 9.4), (3.6, 8.6), (5, 11), (6, 15), (9, 18), (11, 23), (15, 27), (18, 32), (24, 40)], base=(1.6, 6.2), seed=11,
                 faces=[([(3.4, 8.6), (4, 14), (3, 19), (5, 26), (5, 40)], 0.6, 0), ([(8.6, 18), (7, 24), (8, 30), (8, 40)], 1.8, 3.0), ([(9, 18), (10, 24), (13, 31), (15, 40)], 0.4, 0)],
                 snow=[([(5.4, 14), (5, 19), (7, 25)], 1, 2, 3.8)]),
            # the highest: a long broken west face, a sheer east one, its tip leaning to the right
            dict(outline=[(0, 40), (4, 34), (7, 29), (10, 25), (12, 20.6), (14, 19), (16, 14), (18, 11), (19, 7), (21.4, 4), (23, 1.8), (24.4, 2.4), (25, 6), (27, 9), (27.6, 14), (30, 18), (33, 22), (35, 27), (40, 33), (46, 40)], base=(1.9, 6.6), seed=21,
                 faces=[([(13.4, 19), (11, 25), (7, 32), (4, 40)], 0.9, 1.4), ([(14, 19), (13.4, 25), (11, 32), (10, 40)], 2.0, 6.0),
                        ([(19, 8), (18, 14), (16, 20), (15, 27), (12, 40)], 1.0, 1.6), ([(19.4, 8), (20.4, 14), (20, 21), (19, 28), (19, 40)], 2.0, 6.8),
                        ([(23.4, 2), (23, 8), (24.4, 14), (23.6, 20), (26, 27), (26, 40)], 0.5, 0), ([(26.6, 10), (26, 16), (28, 23), (30, 30), (31, 40)], 1.7, 0), ([(27, 10), (28.4, 18), (32, 26), (36, 40)], 0.6, 0)],
                 snow=[([(18.6, 12), (17.4, 18), (17, 24), (15, 30)], 1, 3, 4.6), ([(24.6, 10), (25.4, 16), (25, 22), (28, 30)], 1, 3, 3.6), ([(12.4, 22), (10, 28)], 1, 2, 4.0), ([(30, 21), (32, 26), (34, 30)], 1, 2, 3.0)]),
            # the second: a steep west wall in the sun, a long broken back
            dict(outline=[(28, 40), (33, 34), (36, 29), (38, 25), (41, 21), (42, 16), (44.4, 13), (45, 9.6), (46.2, 7), (47, 5.2), (48.2, 8), (49, 10.6), (51, 11.4), (52, 15), (55, 18), (57, 23), (61, 27), (65, 34), (65, 40)], base=(1.9, 6.6), seed=40,
                 faces=[([(44, 14), (42, 20), (39, 27), (36, 40)], 0.9, 1.4), ([(44.4, 14), (44.6, 20), (43, 27), (42, 40)], 2.0, 6.4), ([(47.2, 6), (47, 13), (48.6, 19), (47.6, 25), (50, 32), (50, 40)], 0.5, 0),
                        ([(51, 12), (51, 18), (53, 26), (54, 40)], 1.8, 0), ([(51.6, 12), (53.6, 20), (57, 28), (60, 40)], 0.5, 0)],
                 snow=[([(49, 13), (50, 19), (50, 24), (52, 32)], 1, 3, 3.6), ([(43, 18), (42, 23), (40, 29)], 1, 3, 4.4), ([(55, 21), (57, 26), (60, 31)], 1, 2, 3.0)]),
            # the split tooth between them, low and in front
            dict(outline=[(18, 40), (24, 34), (28, 30), (30, 26), (32.4, 23.6), (33.4, 20), (35, 19), (36, 21.6), (38, 22), (40, 26), (43, 30), (47, 34), (52, 40)], base=(1.8, 5.4), seed=33,
                 faces=[([(34.4, 19), (34, 24), (35.6, 29), (34, 40)], 0.6, 0), ([(37, 22), (37, 27), (39, 40)], 1.7, 0.0), ([(37.6, 22), (40, 28), (43, 40)], 0.5, 0)],
                 snow=[([(35, 24), (36, 28), (36, 32)], 1, 2, 3.4)])],
        line=28.0,
        shore=dict(crest=[(0, 39), (7, 39), (16, 39), (26, 39), (34, 38), (44, 38), (50, 39.4), (57, 40.6)], foot_=[(0, 43), (30, 43), (46, 42), (57, 41)]),
        rise=dict(seed=2, crest=[(24, 40), (27, 38.6), (30, 37.4), (33, 35.4), (36, 34.2), (40, 33.8), (43, 34.4), (46, 36), (50, 36.6), (54, 38.4), (61, 41)], foot_=[(24, 41), (33, 43), (46, 43), (61, 41)]),
        reach=[(0, 41), (45, 41), (46, 38), (63, 38)], bands=[(38, 7.4), (40, 5.8), (42, 4.4), (44, 3.6), (48, 2.8), (53, 2.0), (58, 1.2)],
        gleams=[(44, 12, 7, 8.0), (45, 15, 9, 8.6), (45, 40, 5, 8.0), (47, 13, 5, 7.6), (47, 20, 4, 8.4), (47, 39, 7, 8.4), (49, 16, 8, 8.0), (49, 41, 4, 7.6), (51, 14, 4, 7.4), (51, 21, 3, 7.6), (51, 37, 6, 7.6), (53, 17, 6, 7.2),
                (56, 15, 5, 6.8), (56, 39, 4, 6.8), (59, 19, 5, 6.4), (61, 38, 4, 6.2)],
        ice=[('far', 3, 45, 0), ('plate', 48, 46, 1), ('cake', 27, 49, 0), ('chip', 9, 49, 1), ('slab', 1, 54, 0), ('wedge', 54, 54, 0), ('raft', 24, 59, 1), ('cake', 8, 62, 1)],
        stones=[('tall', 47, 36)],
        roll=(45, 53), walk=(8, [(0, 38), (25, 38), (37, 41), (60, 41)])),
    False: dict(
        sky=[(0, 0.25), (12, 1.5), (22, 3.0), (27, 4.75), (32, 6.75), (38, 8.75)], glow=(0, 38, 20, 1.6, 0.6),
        far=[dict(outline=[(10, 49), (12, 37), (14, 33), (15, 36), (18, 39), (26, 39), (28, 36), (29.4, 35), (30.4, 31), (31.6, 34), (33, 35), (34, 38), (44, 39), (46, 36), (47.6, 35.4), (49, 31), (50, 34), (53, 38), (56, 38), (56, 49)],
                  ramp='nl_torngat_far', base=(3.4, 2.6), rough=0.8, seed=3, faces=[])],
        peaks=[
            # right: a tall leaning horn that runs off the panel, its sunlit west face toward the middle
            dict(outline=[(40, 49), (46, 41), (49, 37), (51, 33), (54, 28.6), (56, 26), (56.4, 22), (58, 19), (58.6, 15), (60.4, 12.6), (62, 12), (63, 15), (65, 17), (65, 49)], base=(1.9, 6.4), seed=14,
                 faces=[([(56.6, 22), (55, 28), (51, 36), (47, 49)], 0.9, 1.2), ([(57.4, 20), (57, 27), (55, 35), (54, 49)], 2.0, 6.2), ([(62, 12), (61, 18), (62, 24), (60, 31), (61, 49)], 0.5, 0)],
                 snow=[([(62, 18), (63, 24), (61, 31), (62, 39)], 1, 3, 3.6), ([(56.4, 25), (54, 31), (52, 38)], 1, 2, 4.4)]),
            # left: the highest, cut by the panel's edge, a sheer broken east side above a wide foot
            dict(outline=[(-1, 49), (-1, 11), (1, 9.4), (2, 5), (4, 3.4), (5, 6.4), (5.6, 10), (7.4, 13), (8, 18), (9.6, 22), (9.8, 27), (13, 30), (15, 34), (19, 37), (22, 41), (30, 49)], base=(1.9, 6.6), seed=8, rough=0.5,
                 faces=[([(4, 3.4), (4, 9), (3, 15), (5, 22), (4, 30), (7, 39), (7, 49)], 0.5, 0), ([(7.4, 14), (7, 21), (9, 29), (11, 38), (12, 49)], 1.7, 0), ([(8, 18), (9, 26), (13, 35), (18, 49)], 0.5, 0)],
                 snow=[([(5, 13), (5, 19), (7, 25), (7, 31), (9, 38)], 1, 3, 3.6), ([(1.4, 14), (1, 19), (0, 24)], 1, 1, 4.6), ([(12, 32), (14, 36), (17, 41)], 1, 2, 3.0)]),
            # the middle teeth, all below the clock: a broad one leaning right
            dict(outline=[(6, 49), (12, 42), (15, 38), (17, 36), (19, 32.6), (21, 31), (22.4, 28.2), (24, 28), (25, 31), (27, 33), (28, 36), (31, 38), (34, 42), (41, 49)], base=(1.9, 6.6), seed=21,
                 faces=[([(18, 35), (15, 41), (12, 49)], 0.9, 1.4), ([(19, 33.4), (18.6, 40), (18, 49)], 2.0, 6.4), ([(23.6, 28), (23, 33), (24.6, 38), (24, 43), (26, 49)], 0.5, 0), ([(26.4, 33), (26.4, 39), (29, 49)], 1.7, 0), ([(27.4, 35), (30, 41), (33, 49)], 0.6, 0)],
                 snow=[([(24.6, 32), (25.4, 37), (26, 39)], 1, 3, 3.6), ([(18.2, 35), (17, 38)], 1, 1, 4.6)]),
            # and a steep one leaning left, its back broken by a lower tooth
            dict(outline=[(24, 49), (30, 42), (32, 38), (34, 36), (35, 32), (36.6, 29.4), (38, 28.2), (39.6, 29.6), (41, 33), (42.6, 34), (43.8, 32.6), (45, 35), (48, 39), (52, 43), (56, 49)], base=(1.9, 6.6), seed=40,
                 faces=[([(34, 36), (32, 42), (29, 49)], 0.9, 1.4), ([(35, 33), (34.6, 40), (34, 49)], 2.0, 6.4), ([(38.4, 28), (38, 33), (39.6, 38), (39, 49)], 0.5, 0), ([(42.6, 34), (42, 39), (43, 49)], 1.8, 1.0), ([(44, 32), (44.6, 38), (48, 49)], 0.5, 0)],
                 snow=[([(40, 33), (40.6, 38), (42, 43)], 1, 3, 3.6), ([(34, 38), (32.6, 42)], 1, 2, 4.6)])],
        line=38.5,
        shore=dict(crest=[(0, 47), (7, 47), (16, 47), (26, 47), (34, 46), (44, 46), (50, 47.4), (57, 48.6)], foot_=[(0, 50), (30, 51), (46, 50), (57, 49)]),
        rise=dict(seed=4, crest=[(24, 48), (27, 46.6), (30, 45.4), (33, 43.4), (36, 42.2), (40, 41.8), (43, 42.4), (46, 44), (50, 44.6), (54, 46.4), (61, 49)], foot_=[(24, 49), (33, 51), (46, 51), (61, 49)]),
        reach=[(0, 49), (45, 49), (46, 46), (63, 46)], bands=[(46, 7.4), (48, 5.8), (50, 4.4), (52, 3.6), (54, 2.8), (57, 2.0), (61, 1.2)],
        gleams=[(52, 14, 7, 8.0), (53, 17, 8, 8.6), (53, 36, 5, 8.0), (55, 15, 4, 7.6), (55, 21, 4, 8.2), (55, 36, 6, 8.0), (57, 17, 6, 7.4), (57, 37, 3, 7.2), (60, 15, 4, 6.8), (62, 39, 4, 6.2)],
        ice=[('far', 3, 53, 0), ('bit', 33, 53, 1), ('plate', 48, 54, 1), ('cake', 27, 56, 0), ('chip', 10, 56, 1), ('slab', 1, 61, 0), ('wedge', 54, 61, 0), ('raft', 22, 63, 1)],
        stones=[('tall', 47, 44)],
        roll=(44, 58), walk=(8, [(0, 46), (25, 46), (37, 49), (60, 49)])),
}
_STILL = {}


def still(art):
    """What never moves: (the sky, the mountains with the sun apart, the shore, the rise)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, M, sun = Tones(), Tones(), np.zeros((N, N))
    sky(A, P['sky'], P['glow'])
    for m in P['far'] + P['peaks']:
        peak(M, sun, m)
    S, R = Tones(), Tones()
    tundra(S, **P['shore'])
    hide = tundra(R, lit=0.6, lee=43, **P['rise'])
    knoll(R, hide, P['rise']['crest'], P['rise']['crest'][0][0], P['rise']['foot_'][0][1])
    for kind, x, y in P['stones']:
        (R if hide[min(y, 63), min(x + 1, 63)] else S).sprite(STONES[kind], x, y, STONE_INKS)
    _STILL[art] = A, M, sun, S, R, hide
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, M, sun, S, R, hide = still(art)
    T = Tones()
    over(T, A)
    line = P['line'] - 3.0 * math.sin(math.pi * p / BEATS) ** 2
    over(T, evening(M, sun, line))
    fjord(T, P['reach'], P['bands'], P['gleams'], p)
    over(T, S)
    x, y = P['roll']
    k = p - 18
    if k >= 1:
        ring(T, x + 2, y - 1, 2.5 + 1.6 * k, max(0.0, 3.0 * (1 - k / 13)))
    for i, (kind, a, b, way) in enumerate(P['ice']):
        drift = int(round(math.sin(2 * math.pi * p / BEATS + i) - math.sin(i))) * (1 if way else -1)
        T.sprite(ICE[kind], a + drift, b, ICE_INKS)
    T.sprite(ROLL[{18: 1, 19: 2, 20: 3, 21: 3, 22: 4, 23: 4}.get(p, 0)], x, y, ICE_INKS)
    bear(T, p, P['walk'], hide)
    over(T, R)
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'torngat')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('nl_evening', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
