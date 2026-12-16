"""burntcoat-flowerpots: people on the ocean floor between two red flowerpot rocks at Burntcoat Head, at low tide on a June morning.

The picture. The sun stands high on the right, off the panel, in a silver-lilac sky. One big sandstone island with spruces on top stands on the bare sea floor, sheer above, undercut at its foot, with weed below the
tide line; a smaller, slimmer one stands further off. The sea is a thin bright line. Five tide pools lie in the wet red rock. A man looks up at the rock, a child in yellow crouches at the near pool, a woman in red
looks at a starfish in it, and a man in blue strolls across.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The stroller goes behind the big rock; the child pokes the pool with a stick and one ring spreads; the shadow of a cloud slides over the
floor; a gull glides from one rock to the other; the man on the left looks down and up again. The stroller then comes in from the right and is back in his place, so there is never a second one.

The face. The whole scene lies lower and the big rock is a little smaller; its tall spruces stand in the left side column, and clock and date lie on plain sky.

Helpers: pot (a flowerpot rock from one drawing in shares of its height: edges, beds, upright faces, cracks, with the beds leaning toward the horizon on both sides of the near corner), cap (its turf), brush and
close (undergrowth between the stems), spruce (five hand-drawn sizes), floor (rippled wet rock), pool, ring, cloud_shade. Sky, text colours and the ns_* ramps follow lupin_road.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'burntcoat-flowerpots'
FRAMES, SPEED = 48, 200
META = {"title": "Burntcoat Head", "category": "nature",
        "description": "Low tide at Burntcoat Head, Nova Scotia: people stroll over the ocean floor between red sandstone flowerpots with spruces on top, and the "
                       "tide pools shine. #novascotia #bayoffundy #pixelart"}
TEXT = ('#2C0E58', '#620A2C')         # the series' day pair, dark on pale (lupin_road.py)

# The series' ramps used here, from lupin_road.py, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sea by day: deep blue (0-2), sea blue (3-4), clear blue (5-6), blue silver (7-8), silver shine (9-10)
    'ns_sea': pk.make_ramp(['#123468', '#1C548E', '#347CB4', '#6AA8D0', '#AED0E8', '#F4F6F2']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # summer meadow: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    # spruce: ink violet (0-1), blue spruce (2-3), spruce (4-5), light green (6-7), sunlit tips (8-10)
    'ns_spruce': pk.make_ramp(['#121C4C', '#143C5C', '#1C605C', '#40885C', '#8CB86C', '#E8E29C']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # blue paint: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # plain warm cloth, brown hair: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    # plain cool cloth, denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # sandstone: ink violet (0-1), plum (2-3), brick (4-5), red (6), rose to coral (7-8), peach edge (9-10)
    'ns_burntcoat_rock': pk.make_ramp(['#34165A', '#6A2A66', '#A23E50', '#D6624E', '#F4946C', '#FFD6A6']),
    # rose beds: violet (0-1), mulberry (2-3), old rose (4-5), rose (6-7), pale rose (8-10)
    'ns_burntcoat_rose': pk.make_ramp(['#3C1C62', '#74367A', '#AE5470', '#DE8080', '#F8B09C', '#FFE0C4']),
    # weed below the tide line: violet (0-1), teal (2-3), deep green (4-5), green (6-7), wet shine (8-10)
    'ns_burntcoat_weed': pk.make_ramp(['#2A1A56', '#1E4260', '#1E6A54', '#3E9850', '#84C860', '#D6F0A0']),
    # tide pools: deep blue (0-2), sky blue (3-5), silver lilac (6), peach (7-8), cream shine (9-10)
    'ns_burntcoat_pool': pk.make_ramp(['#2A4A92', '#4480CC', '#7CB2EE', '#B8CCF4', '#FFCEB8', '#FFF0D2']),
    # the bare floor, wetter and cooler than the rock: wine violet (0-2), wine rose (3-4), old rose (5-6), pale rose (7-8), lilac far off (9-10)
    'ns_burntcoat_floor': pk.make_ramp(['#3E1C5C', '#6E3262', '#9A4A62', '#C07274', '#DCA09E', '#E4CCDC']),
    # silver-lilac late morning: periwinkle silver (0-2), lilac (3-5), pale lilac (6-7), pearl rose to cream (8-10); safe behind the day pair at every step
    'ns_burntcoat_sky': pk.make_ramp(['#8EA6E4', '#A6B0EA', '#C0BEEE', '#D8CEF0', '#F0DAE6', '#FFEEDC']),
})
FINE = ('ns_burntcoat_sky',)          # ramps laid in quarter steps; the others in half steps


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
SUN = (0.80, -0.60)                   # toward the sun: high on the right, off the panel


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


# ---- sky

def sky(T, stops, glow=None, ramp='ns_burntcoat_sky'):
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


# ---- spruces, drawn by hand: j .. s are steps 0 .. 9 of ns_spruce. The boughs droop, left and right on different rows
SPRUCE = {
    'tall': ['...o...',
             '...o...',
             '..lq...',
             '..lop..',
             '.klo...',
             '..kopq.',
             '.kloo..',
             'k.klopq',
             '.jkloo.',
             '.kl.lop',
             'jkklopo',
             'k.jkloq',
             '.jkkll.',
             '...l...',
             '...l...'],
    'middle': ['...o..',
               '..lo..',
               '..lqp.',
               '.klo..',
               '..kopq',
               '.kloo.',
               'k.klpq',
               '.jkloo',
               'jkkl.p',
               '.jkll.',
               '...l..',
               '...l..'],
    'young': ['..o..',
              '..lq.',
              '.klo.',
              '..kop',
              '.klo.',
              'k.kpq',
              '.jklo',
              '..l..'],
    'small': ['.o..', '.lq.', 'kl..', '.kop', 'jkl.', '.l..'],
    'tiny': ['.o.', '.lp', 'kl.', '.ko'],
}


def spruce(T, size, x, foot, lean=0.0, light=0.0, flip=False):
    """A spruce with its stem's foot at (x, foot); lean: columns its top stands to the right of its foot. The sunny side stays on the right when the drawing is flipped."""
    rows = SPRUCE[size]
    mid = {'tall': 3, 'middle': 3, 'young': 2, 'small': 1, 'tiny': 1}[size]
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        off = int(math.floor(lean * up / (len(rows) - 1) + 0.5))
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            q = (mid - i) if flip else (i - mid)
            s = 'jklmnopqrs'.index(ch)
            if flip:
                s = {0: 4, 1: 4.5, 2: 5, 5: 3, 6: 2, 7: 1.5}.get(s, s)
            if up < 2 and j > len(rows) - 3 and len(rows) > 8:
                T.dot(x + q + off, foot - up, 'ns_wharf', 2.4)
            else:
                T.dot(x + q + off, foot - up, 'ns_spruce', s + light)


# ---- the flowerpots
# One drawing in shares of its height serves both versions. v: 0 at the rim to 1 at the foot; the edges are columns of the art version.
BIG = dict(
    edge=[(0, 3.6, 36), (.06, 3, 36.6), (.16, 2.4, 37.4), (.26, 3.4, 36.8), (.38, 2.6, 37.6), (.46, 4.4, 36.2), (.54, 4, 36.8), (.60, 7, 34.6), (.66, 11, 32), (.74, 13, 30.4), (.82, 12.4, 30.8), (.90, 9.6, 33), (1.0, 7, 35.4)],
    corner=[(0, 14), (.24, 13), (.45, 15.4), (.62, 16), (.8, 17), (1, 15)],
    # beds from the rim down: (from, ramp, steps it is lighter or darker, columns it juts out)
    beds=[(0, 'ns_burntcoat_rock', 0.4, 0), (.12, 'ns_burntcoat_rose', 0.9, 1), (.19, 'ns_burntcoat_rock', -0.4, 0), (.33, 'ns_burntcoat_rock', 0.6, 1), (.42, 'ns_burntcoat_rose', -0.8, -1),
          (.48, 'ns_burntcoat_rock', 0.2, 0), (.60, 'ns_burntcoat_rock', -1.0, 0), (.74, 'ns_burntcoat_rose', -1.6, 0), (.86, 'ns_burntcoat_rock', -0.6, 0)],
    # upright faces on the sunny side: (its left edge at the rim, at the foot, steps)
    faces=[(14, 16, -1.5), (19, 19, 0.5), (25, 23, -0.6), (28, 26, 0.9), (33, 29, 1.6)],
    cracks=[[(24.6, .19), (24, .27), (25, .34), (24, .46)], [(9, .33), (8, .42), (9, .52)], [(31, .48), (30, .55), (31, .62)], [(19, .02), (18.4, .10), (19.4, .15)]],
    shade=[(6, 8, 1.0), (10, 11.5, -0.4), (12.5, 14, 0.5)], q=(0.011, 0.006), rise=0.09, seed=3)
SMALL = dict(
    edge=[(0, 48, 59), (.1, 47, 59.6), (.22, 47.6, 59), (.34, 47, 60), (.46, 48.4, 59), (.58, 48, 58.4), (.68, 50, 57.4), (.78, 51, 56.6), (.88, 50, 57.6), (1, 48, 59.6)],
    corner=[(0, 51), (.5, 51.6), (.8, 53), (1, 51)],
    beds=[(0, 'ns_burntcoat_rose', 0.4, 0), (.16, 'ns_burntcoat_rock', 0.4, 0), (.36, 'ns_burntcoat_rose', 0.8, 1), (.46, 'ns_burntcoat_rock', -0.2, 0), (.66, 'ns_burntcoat_rock', -1.0, 0), (.84, 'ns_burntcoat_rock', -0.5, 0)],
    faces=[(51, 53, -0.9), (54, 54.6, 0.6), (57, 56, 1.4)],
    cracks=[[(54.6, .16), (54, .30)]],
    shade=[(49, 50, 0.7)], q=(0.011, 0.008), rise=0.08, seed=8)


def pot(T, shape, top, foot, line, place=(0.0, 1.0), haze=0.0, tide=0.58, rough=1.0):
    """A flowerpot rock. top, foot: the rows of its rim and its foot at the near corner; line: the row of the horizon, toward which its level beds lean on both sides of that corner;
    place: (shift, scale) of its columns; haze: steps that distance adds to the shade; tide: the share of its height where the weed begins. Returns its mask."""
    X = (XX - place[0]) / place[1]
    vs = [e[0] for e in shape['edge']]
    c0 = shape['corner'][0][1]
    far = np.where(X < c0, shape['q'][0] * (c0 - X), shape['q'][1] * (X - c0))
    v = (line + (YY - line) * (1 + far) - top) / (foot - top)
    dip = 0.022 * (vn(X, 0 * X, 7.0, shape['seed']) - 0.5)               # beds wander a little
    b = np.zeros((N, N), int)
    for i, bed in enumerate(shape['beds']):
        b[v + dip >= bed[0]] = i
    jut = np.array([q[3] for q in shape['beds']])[b] * 0.55
    ends = [q[0] for q in shape['beds']] + [1.0]
    mid = np.array([(a + z) / 2 for a, z in zip(ends, ends[1:])])[b]
    ve = np.where(v < 0.6, 0.35 * v + 0.65 * mid, v)                      # each bed has one blunt end, not a ramp
    left, right = np.interp(ve, vs, [e[1] for e in shape['edge']]) - jut, np.interp(ve, vs, [e[2] for e in shape['edge']]) + jut
    rim = rough * shape['rise'] * (vn(X, 0 * X, 5.0, shape['seed'] + 60) - 0.5)
    on = (v >= rim) & (v <= 0.985) & (X >= left) & (X <= right)
    corner = np.interp(v, *zip(*shape['corner'])) + 1.6 * (vn(b * 3.1, 0 * X, 1.0, shape['seed'] + 2) - 0.5)
    sun = X >= corner
    s = np.where(sun, 5.9, 2.2 + haze - 0.8 * (X < left + 2))
    for a, z, up in shape['shade']:
        s = np.where(~sun & (X >= a + (z - a) * v), 2.2 + haze + up, s)
    shift = 1.4 * (vn(b * 2.3, 0 * X, 1.0, shape['seed'] + 5) - 0.5)      # every bed breaks at its own places
    for a, z, up in shape['faces']:
        s = np.where(sun & (X + shift >= a + (z - a) * v), 5.9 + up, s)
    tone = np.array([q[2] for q in shape['beds']])[b]
    s = s + tone * np.where(sun, 1.0, 0.6)
    over_, under = np.roll(b, 1, 0), np.roll(b, -1, 0)
    broken = vn(X, b * 5.0, 3.4, shape['seed'] + 9)
    s = np.where((over_ != b) & (broken > 0.42) & (v > 0.04), s + np.where(sun, 1.2, 0.8), s)        # a ledge's lit lip
    s = np.where((under != b) & (broken < 0.62) & (v < 0.9), s - np.where(sun, 2.4, 1.2), s)         # the gap under it
    # the hollow under the overhang: deep violet, deepest just under the rim of the wall, softening toward the foot
    hollow = (v > 0.60) & (v < 0.86)
    deep = np.interp(v, [.60, .66, .76, .86], [1.0, 1.0, .75, .15])
    s = np.where(hollow, s * (1 - deep) + (np.where(sun, 2.0, 0.9) + haze) * deep, s)
    s = np.where(v > 0.86, s - np.where(sun, 0.4, 0.0), s)
    for i, n in enumerate([q[1] for q in shape['beds']]):
        T.put(on & (b == i), n, whole(np.clip(s, 0.2, 9.4), 2))
    for line_ in shape['cracks']:
        for (xa, va), (xz, vz) in zip(line_, line_[1:]):
            d = np.abs(X - (xa + (xz - xa) * np.clip((v - va) / (vz - va), 0, 1)))
            at = on & (v >= va) & (v < vz) & (d <= 0.5 / place[1])
            T.step[at] = np.maximum(0.4, T.step[at] - 2.8)
    # weed: hanging from the tide line and lying on the foot in ragged tufts
    w = vn(X, v * 22, 2.6, shape['seed'] + 20) + 0.35 * vn(X, 0 * X, 1.3, shape['seed'] + 21)
    tuft = vn(X, 0 * X, 2.2, shape['seed'] + 23)
    hang = on & (v > tide + 0.03 - 0.05 * tuft) & (v < tide + 0.01 + 0.16 * tuft) & (tuft > 0.34)
    lie = on & (v > 0.84) & (w > 0.72)
    T.put(hang, 'ns_burntcoat_weed', whole(np.where(sun, 4.4, 2.2) + haze * 0.5 - 1.2 * (v > tide + 0.05), 1))
    T.put(lie, 'ns_burntcoat_weed', whole(np.where(sun, 5.6, 2.6) + 1.2 * (vn(X, YY, 1.6, 31) > 0.6) - 1.5 * (v > 0.96), 1))
    return on, v, sun


def cap(T, shape, on, v, sun, place, light=0.0, deep=2.4):
    """The turf on the rim: broken, one row deep, spilling over the edge here and there in an uneven tongue."""
    X = (XX - place[0]) / place[1]
    down = YY - np.argmax(on, 0)[None, :]
    n = vn(X, 0 * X, 2.0, shape['seed'] + 40)
    spill = np.where(n > 0.72, deep, np.where(n > 0.46, 1.0, 0.0))
    has = on.any(0)[None, :] & (v < 0.14)
    T.put(has & (down >= -1) & (down < spill), 'ns_meadow', whole(np.where(sun, 5.9, 3.2) + light + 1.2 * (vn(X, 0 * X, 1.7, 77) > 0.6) - 1.4 * (down >= 1), 1))


def close(T, under):
    """Fill the pinholes between boughs (sky with spruce on three or four sides above row `under`), so that the wood does not sparkle."""
    for _ in range(2):
        on = T.step >= 0
        near = sum(np.roll(on, d, a).astype(int) for d, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
        T.put(~on & (near >= 3) & (YY < under) & (YY > 0) & (XX > 0) & (XX < N - 1), 'ns_spruce', 2.0)


def brush(T, shape, on, place, seed, light=0.0):
    """The dark undergrowth between the stems of the spruces, so that they stand in one wood."""
    X = (XX - place[0]) / place[1]
    top = np.argmax(on, 0)[None, :]
    tall = np.round(2.2 + 2.4 * vn(X, 0 * X, 2.4, seed))
    T.put((on.any(0)[None, :]) & (top <= top[on.any(0)[None, :]].min() + 5) & (YY < top) & (YY >= top - tall), 'ns_spruce', whole(2.2 + light + 1.6 * (YY == top - tall) * (vn(X, 0 * X, 1.5, seed + 1) > 0.45), 1))


# ---- the sea floor and its pools

def pool(T, rows, y, far, near, lift=0.0):
    """A tide pool: rows of [(first column, length), ...] from row y down, the sky in it going from step `far` at its far bank to `near`; a dark bank behind it, a wet pale lip in front."""
    last = len(rows) - 1
    water = {}
    for j, spans in enumerate(rows):
        for a, n in spans:
            for x in range(a, a + n):
                water[x, y + j] = far + (near - far) * j / max(1, last)
    for (x, r), s in sorted(water.items()):
        bank = (x, r - 1) not in water
        T.dot(x, r, 'ns_burntcoat_pool', s + lift - (1.8 if bank and j > 1 else 0))
        if bank:
            T.dot(x, r - 1, 'ns_burntcoat_floor', max(2.0, round(T.step[r - 1, x]) - 3.0) if r > 0 else 2.0)
        if (x, r + 1) not in water and vn(x, r, 3.0, 5) > 0.42:
            T.dot(x, r + 1, 'ns_burntcoat_floor', 7.4)


def floor(T, top, seed=6):
    """The bare sea floor from row `top` down: lilac far off, wet red rock near, in long level ripples that grow toward us; the sky shines in some of the hollows."""
    d = np.maximum(0, YY - top)
    s = np.interp(d, [0, 3, 7, 13, 22, 31], [9.2, 8.0, 7.0, 6.1, 5.2, 4.4])
    broad = vn(XX / 9 + 0.05 * YY, d ** 0.7 * 1.6, 1.0, seed)
    s = s + 1.0 * (broad > 0.64) - 1.0 * (broad < 0.30)
    wave = np.sin(2 * math.pi * (2.35 * np.maximum(d, 0.5) ** 0.62 + 0.55 * vn(XX, YY * 0.5, 9.0, seed + 1) + 0.010 * XX))
    here = vn(XX * 0.5, YY, 3.2, seed + 2)
    s = s - 1.2 * (wave > 0.75) * (here > 0.48) * (d > 3)
    s = s + 0.9 * (wave < -0.8) * (here > 0.55) * (d > 3)
    T.put(YY >= top, 'ns_burntcoat_floor', whole(s, 2))


# ---- people: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
WALK = [['.hh.', '.sh.', '.cd.', '.cd.', '.cd.', '.tq.', 't..q'],
        ['.hh.', '.sh.', '.cd.', 'scd.', '.cd.', '.tq.', '.tq.']]
LOOK = [['.hs', '.hh', '.dc', '.dc', '.ds', '.qt', '.qt', '.qt'],          # looking up at the rock; looking down again
        ['.hh', '.hs', '.dc', '.dc', '.ds', '.qt', '.qt', '.qt']]
CHILD = [['.hh..', '.hs..', 'dccs.', 'dccc.', '.tqt.'],                # crouching; reaching down into the pool
         ['.hh..', '.hs..', 'dcc..', 'dcccs', '.tqt.']]
BY = ['hh.', 'sh.', 'cd.', 'cd.', 'cd.', 'cs.', 'tq.', 'tq.']


def clothes(hair, skin, coat, legs):
    return dict(h=hair, s=('ns_skin', skin), c=coat, d=(coat[0], coat[1] - 2.0), t=legs, q=(legs[0], legs[1] - 1.4))


BLUE = clothes(('ns_wool', 1.6), 8.4, ('ns_blue', 6.4), ('ns_roof', 2.4))
CREAM = clothes(('ns_roof', 0.4), 5.4, ('ns_white', 8.6), ('ns_denim', 4.4))
YELLOW = clothes(('ns_wool', 2.6), 8.4, ('ns_ochre', 7.2), ('ns_denim', 4.0))
RED = clothes(('ns_wool', 2.0), 7.6, ('ns_red', 5.6), ('ns_denim', 3.0))

# ---- the two versions

PLAN = {
    True: dict(
        sky=[(0, 0.75), (12, 2.75), (22, 5.0), (33, 8.25)], bars=[(39, 58, 7, 2, 5.5), (49, 72, 11, 1, 6.0)], line=33,
        big=dict(top=15, foot=51, place=(0, 1)), small=dict(top=24, foot=44, place=(0, 1)),
        woods=[('middle', 31, 16, 1.5, -0.6, True), ('young', 13, 16, 0, -0.8, False), ('tall', 9, 17, -0.5, 0, False), ('middle', 17, 15, 0, -0.4, True), ('tall', 23, 15, 0.6, 0.2, True), ('young', 5, 17, -1.6, -0.3, True),
               ('young', 28, 16, 0.4, 0.2, False), ('young', 35, 17, 2.2, 0.5, False), ('small', 20, 16, 0, 0.6, False)],
        woods2=[('young', 51, 25, -0.4, 0, True), ('middle', 55, 25, 0.8, 0.2, False), ('small', 58, 26, 0.8, 0.4, False), ('tiny', 48, 26, -0.6, 0, False)],
        pools=dict(
            far=([[(38, 8)], [(42, 6)]], 38, 7.6, 6.8),
            mid=([[(0, 9)], [(0, 5)]], 46, 7.4, 6.0),
            right=([[(55, 9)], [(50, 12)], [(52, 6), (62, 2)]], 51, 7.0, 4.4),
            near=([[(38, 12)], [(34, 22)], [(32, 23)], [(32, 10), (45, 11)], [(34, 6), (46, 11)], [(48, 7)]], 56, 7.8, 2.8),
            left=([[(3, 13)], [(0, 18)], [(0, 7), (10, 5)]], 59, 6.8, 4.0)),
        lane=47, walk=46, look=(3, 55), child=(27, 59), by=(59, 61), gull=29, star=(46, 59), snails=((42, 61), (45, 63))),
    False: dict(
        sky=[(0, 0), (12, 1.5), (25, 4.25), (37, 8.0)], bars=[], line=37,
        big=dict(top=29, foot=56, place=(1, 0.84)), small=dict(top=31, foot=47, place=(6, 0.9)),
        woods=[('tall', 9, 30, -0.5, 0, False), ('middle', 14, 30, 0, -0.5, False), ('young', 4, 31, -1.6, -0.3, True),
               ('small', 19, 30, 0, 0.2, False), ('tiny', 23, 28, 0.4, 0.4, False), ('small', 27, 30, 0.5, 0.2, True), ('small', 31, 31, 1.2, 0.6, False)],
        woods2=[('young', 51, 32, -0.4, 0, True), ('middle', 55, 32, 0.8, 0.2, False), ('small', 58, 33, 0.8, 0.4, False)],
        pools=dict(
            far=([[(37, 7)], [(40, 6)]], 42, 7.6, 6.8),
            mid=([[(0, 5)], [(0, 3)]], 48, 7.2, 6.0),
            right=([[(55, 9)], [(51, 11)], [(53, 5), (62, 2)]], 53, 7.0, 4.6),
            near=([[(39, 12)], [(34, 21)], [(32, 22)], [(32, 9), (45, 10)], [(47, 7)]], 58, 7.8, 3.0),
            left=([[(6, 10)], [(0, 18)]], 61, 6.6, 4.4)),
        lane=51, walk=45, look=(1, 58), child=(27, 61), by=(59, 62), gull=33, star=(46, 61), snails=((39, 62),)),
}

_STILL = {}


def still(art):
    """What never moves: (sky, floor and pools), (the big rock), and the mask of the small one."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'])
    if P['bars']:
        cloud_bars(A, P['bars'])
    h = P['line']
    floor(A, h + 2)
    A.put(YY == h, 'ns_sea', 9.6)                            # the sea, far out
    A.put(YY == h + 1, 'ns_sea', whole(7.4 + 1.4 * (vn(XX, YY, 4.0, 2) > 0.55), 2))
    small = None
    for key, rock, woods in (('small', SMALL, 'woods2'), ('big', BIG, 'woods')):
        T = A if key == 'small' else B
        Q = P[key]
        W = Tones()
        on, v, sun = pot(W, rock, Q['top'], Q['foot'], h, Q['place'], haze=0.8 if key == 'small' else 0.0, rough=1.0 if art else 0.45)
        brush(T, rock, on, Q['place'], 5, 0.6 if key == 'small' else 0.0)
        for size, x, foot, lean, light, flip in P[woods]:
            spruce(T, size, x, foot, lean, light + (0.6 if key == 'small' else 0), flip)
        if key == 'big':
            close(T, Q['top'])
        over(T, W)
        if key == 'small':
            small = on
        cap(T, rock, on, v, sun, Q['place'], light=0.4 if key == 'small' else 0.0, deep=1.6 if key == 'small' else 2.8 if art else 2.0)
    for name, (rows, y, far, near) in P['pools'].items():
        pool(A, rows, y, far, near)
    _STILL[art] = A, B, small
    return _STILL[art]


# a gull seen from a little behind: two unlike wings, the body hanging below them
GULL = [['g......', '.gg..gk', '..ggg..', '...wwv.'], ['.......', 'kgg..g.', '..gggg.', '...wwv.']]
GULL_INKS = dict(w=('ns_white', 9.4), v=('ns_white', 7.6), g=('ns_denim', 5.0), k=('ns_denim', 3.4))
STAR = ['.a..', 'aabb', '.ab.', 'a..b']
STAR_INKS = dict(a=('ns_red', 6.8), b=('ns_red', 5.0))
CLOUD = dict(start=8, speed=5.5, reach=24.0, deep=2.2)
POKE, RING = (3, 9), (4, 12)          # poses in which the child pokes the pool with a stick, and in which its ring spreads


def walker(T, p, P):
    """He strolls from the right edge to the big rock and behind its foot; once he is hidden he comes in from the right again, so there is never a second one."""
    x = P['walk'] - 2 * p if p < 10 else P['walk'] + 2 * (BEATS - p)
    if x < N - 2:
        T.dot(x + 3, P['lane'] + 1, 'ns_burntcoat_floor', 3.0)
        T.sprite(WALK[p % 2], x, P['lane'], BLUE)


def cloud_shade(p):
    """Steps that the shadow of a cloud takes away at pose p: one soft, uneven patch that slides over the floor from left to right, once a loop."""
    x = -CLOUD['reach'] + CLOUD['speed'] * (p - CLOUD['start'])
    edge = XX + 0.5 * (YY - 48) + 7 * (vn(XX * 0.3, YY, 5.0, 71) - 0.5)
    return -CLOUD['deep'] * ease(1.5 - 1.5 * np.abs(edge - x) / CLOUD['reach'])


# the ring pose by pose: (half the width of its level part, rows from its middle)
RINGS = [(0, 1), (1, 1), (2, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)]


def ring(T, p, at, water):
    """The ring where the child's stick touches the pool: a pale near arc and a deeper blue far one, each bending up or down a row at its ends, only on water, fading as it spreads."""
    t = p - RING[0]
    if not 0 <= t < len(RINGS):
        return
    half, rise = RINGS[t]
    for side, tone in ((-1, 2.6), (1, 9.4)):
        marks = [(q, side * rise) for q in range(-half, half + 1)]
        if rise > 1:
            marks += [(side_ * (half + k), side * (rise - 1)) for side_ in (-1, 1) for k in (1, 2)]
        for q, down in marks:
            x, y = at[0] + q, at[1] + down
            if 0 <= x < N and 0 <= y < N and water[y, x]:
                T.step[y, x] += (tone - T.step[y, x]) * min(1.0, 1.25 - 0.14 * t)


def frame_at(p, art):
    P = PLAN[art]
    A, B, rock2 = still(art)
    T = Tones()
    over(T, A)
    pools = T.name == T.index('ns_burntcoat_pool')
    gleam = 0.7 * (np.sin(2 * math.pi * p / BEATS + 0.11 * XX - 0.5 * YY) - np.sin(0.11 * XX - 0.5 * YY))
    T.step[pools] = np.clip(T.step + gleam, 0, 9.6)[pools]
    cx, cy = P['child']
    ring(T, p, (cx + 9, cy - 1), pools)
    shade = cloud_shade(p)
    ground = (YY > P['line'] + 2) & ((T.name == T.index('ns_burntcoat_floor')) | pools)
    T.step[ground] = np.clip(T.step + shade, 0.3, 10)[ground]
    u = p - 14
    if 0 <= u < 9:                                           # the gull: out from behind the big rock, across the gap, behind the small one
        G = Tones()
        G.sprite(GULL[0 if u % 4 < 2 else 1], 33 + 2 * u, P['gull'] + (0 if u < 5 else -1) * (1 if art else 0), GULL_INKS)
        if np.sum((G.step >= 0) & ~rock2 & (B.step < 0)) >= 4:
            over(T, G, ~rock2)
    walker(T, p, P)
    over(T, B)
    foot = (B.step >= 0) & (YY >= P['big']['foot'] - 5)
    T.step[foot] = np.clip(T.step + 0.6 * shade, 0.3, 10)[foot]
    T.sprite(STAR, *P['star'], STAR_INKS)
    for x, y in P['snails']:
        T.dot(x, y, 'ns_wharf', 1.6)
        T.dot(x + 1, y, 'ns_wharf', 4.6)
    for x, y, long in ((P['by'][0], P['by'][1], 3), (P['look'][0] + 1, P['look'][1], 2), (cx, cy, 2)):
        for q in range(1, long + 1):
            T.dot(x - q, y, 'ns_burntcoat_floor', 1.6)
    T.sprite(BY, *P['by'], RED)
    T.sprite(LOOK[1 if 18 <= p < 25 else 0], *P['look'], CREAM)
    T.sprite(CHILD[1 if POKE[0] <= p < POKE[1] else 0], cx, cy, YELLOW)
    if POKE[0] <= p < POKE[1]:                               # a stick in the child's hand
        for q, down in ((5, -1), (6, -1), (7, -1), (8, 0)):
            T.dot(cx + q, cy + down, 'ns_wharf', 2.0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'seafloor')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ns_burntcoat_sky', i / 10))) for t in TEXT for i in range(101)) >= 4.6
    skies = {'June morning': [(y, pk.shade('ns_burntcoat_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
