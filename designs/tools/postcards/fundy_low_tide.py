"""fundy-low-tide: two fishing boats stranded on the red floor of a Bay of Fundy harbour while the tide is out, for the Nova Scotia series.

The picture. A soft June morning, silver lilac to pearl, the sun high on the right and off the panel. The water has gone: a blue and white boat and a yellow one stand on their keels on wet red mud, each leaning a
little, hull, keel and rudder in full view, a dark shadow beneath them. On the left a very tall timber wharf stands on long posts, weedy green up to where the tide will come back and pale above, with one long
ladder down to the mud and a slack mooring line from each boat to its edge far overhead. A thin thread of water winds away to the sea, a pale line.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Four sandpipers run along the edge of a pool, stop, peck and run back; a gull takes a few steps over the mud, lifts off and comes round
again to the place it left; the person in rubber boots by the ladder waves; one soft band of light passes over the wet mud. Everything ends where it began.

The face. The same harbour with its horizon lower; the wharf keeps to the left side column and clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

Ramps and the helpers from beat to inks are the series' own (lupin_road.py); ns_fundy_sky is this design's."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fundy-low-tide'
FRAMES, SPEED = 48, 200
META = {"title": "Low Tide", "category": "nature",
        "description": "Fishing boats sit high and dry on the red harbour floor at low tide in the Bay of Fundy: a long ladder down the wharf, sandpipers on the mud. "
                       "#novascotia #boats #pixelart"}
TEXT = ('#2C0E58', '#620A2C')         # the series' day pair: a clock in deep lupin violet and a date in mailbox wine

# The series' ramps used here, and this design's sky: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sea by day: deep blue (0-2), sea blue (3-4), clear blue (5-6), blue silver (7-8), silver shine (9-10)
    'ns_sea': pk.make_ramp(['#123468', '#1C548E', '#347CB4', '#6AA8D0', '#AED0E8', '#F4F6F2']),
    # spruce: ink violet (0-1), blue spruce (2-3), spruce (4-5), light green (6-7), sunlit tips (8-10)
    'ns_spruce': pk.make_ramp(['#121C4C', '#143C5C', '#1C605C', '#40885C', '#8CB86C', '#E8E29C']),
    # red mud, dry, and red rock: plum (0-2), brick (3-4), red earth (5-6), rose clay (7-8), sunlit (9-10)
    'ns_mud': pk.make_ramp(['#4A1C48', '#883A4C', '#BE5E4A', '#E48C62', '#FABC8C', '#FFEACC']),
    # red mud, wet: wine (0-2), red brown (3-4), rose (5-6), sky in it (7-8), shine (9-10)
    'ns_mud_wet': pk.make_ramp(['#38144A', '#6C2850', '#A84A54', '#D4808C', '#E8B8CC', '#F2E8F8']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # blue paint: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # plain cool cloth, denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # a soft morning over the mud: silver lilac (0-5), pearl rose (6-8), cream (9-10); safe behind the day pair at every step
    'ns_fundy_sky': pk.make_ramp(['#98A2D6', '#AEB2DE', '#C8C2E4', '#E0D0E4', '#F6DEDE', '#FFEED6']),
})
FINE = ('ns_fundy_sky',)          # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the picture

# every place in the picture, art first and face second: the wharf is laid from one vanishing point (eye: the camera's height, tall: the wharf's, near: pixels to a metre at the panel's left edge)
PLAN = {
    True: dict(
        sky=[(0, 1.0), (10, 2.75), (18, 4.75), (26, 7.5)], horizon=27, coast=[(44, 27), (50, 25.4), (56, 24.4), (64, 23.6)],
        wharf=dict(vx=44.0, eye=5.3, tall=12.0, near=3.75, end=26, posts=[(0, 2), (10, 3), (17, 2), (22, 2), (25, 2)], ladder=(3, 7), stubs=[(14, 2, 3), (20, 1, 2)]),
        blue=(23, 48), yellow=(44, 38), ropes=[[(23, 37), (20.5, 30), (19, 20), (18.4, 11)], [(45, 28), (39, 26), (33, 23.6), (29, 20.8), (26.4, 17)]],
        thread=[(29, 36, 2), (30, 38.5, 2), (32, 41, 1.4), (35, 42.5, 1.6), (39, 46, 2), (41, 51, 3), (43, 57, 3), (45, 57.5, 3.4), (47, 54, 4), (50, 50, 6)],
        pools=[(49, 44, 57), (50, 38, 61), (51, 31, 64), (52, 27, 64), (53, 30, 64), (54, 40, 58), (58, 2, 9), (59, 0, 15), (60, 1, 18), (61, 6, 14), (42, 12, 18), (43, 10, 20), (41, 60, 64), (36, 30, 36)],
        person=(16, 51), birds=[(27, 56), (34, 55), (46, 55), (54, 54)], gull=(12, 60)),
    False: dict(
        sky=[(0, 1.0), (14, 2.5), (24, 4.5), (33, 6.75)], horizon=34, coast=[(44, 34), (50, 32.4), (56, 31.4), (64, 30.6)],
        wharf=dict(vx=40.0, eye=4.56, tall=12.0, near=4.17, end=14, posts=[(0, 2), (9, 2), (13, 2)], ladder=(3, 7), stubs=[(11, 1, 2)]),
        blue=(19, 54), yellow=(44, 45), ropes=[[(19, 43), (15.5, 35), (13, 25), (11.6, 13)], [(45, 35.4), (38, 33.6), (30, 31.4), (21, 28.6), (15.6, 24), (14.4, 15)]],
        thread=[(36, 34, 2), (37, 36.5, 2), (39, 39, 1.4), (41, 40, 1.6), (45, 43, 2), (47, 49, 3), (48, 55, 3), (50, 56, 3.4), (52, 52, 4), (54, 48, 6)],
        pools=[(53, 45, 58), (54, 40, 62), (55, 33, 64), (56, 24, 64), (57, 30, 62), (58, 26, 59), (59, 31, 52), (60, 0, 8), (61, 0, 14), (62, 2, 11), (48, 46, 50), (42, 24, 32)],
        person=(11, 54), birds=[(27, 61), (34, 61), (46, 59), (54, 60)], gull=(12, 62)),
}

# the two boats, drawn upright and then leaned (lean()). w white paint, W its shade, p hull paint, P and q its lighter and darker ends, s the stripe, n bottom paint, m its shade, k keel, r rudder, g glass, o roof, c cabin, E its lit edge
BLUE = ['.............oooooooo....',
        '............WggcgggcE....',
        '............WggcgggcE....',
        '............WccccccccE..w',
        'w...........Wccccccccwwwp',
        'wwwwwwwwwwwwwwwwwwwwwwppP',
        'pppppppppppppppppppppppP.',
        'qppppppppppppppppppppppP.',
        'qqpppppppppppppppppppP...',
        '.sssssssssssssssssssss...',
        '.mnnnnnnnnnnnnnnnnnnn....',
        '..mmnnnnnnnnnnnnnnn......',
        '..r.mmmmmmmmmmmmm........',
        '..rr..kkkkkkkkkk.........',
        '..rr..kkkkkkkkk..........',
        '..rr..kkkkkkkk...........']
YELLOW = ['.....oooooo.......',
          '....EggcgcW.......',
          '....EggcgcW.......',
          'w...EcccccW......w',
          'pwwwEcccccW......w',
          'Ppwwwwwwwwwwwwwwww',
          '.Ppppppppppppppppp',
          '..Pppppppppppppppq',
          '...sssssssssssssq.',
          '....nnnnnnnnnnnm..',
          '......nnnnnnnm.r..',
          '.......kkkkkk.rr..',
          '........kkkkk.rr..',
          '.........kkkk.rr..']
HULLS = {'blue': dict(w=('ns_white', 9.0), W=('ns_white', 4.0), c=('ns_white', 7.8), E=('ns_white', 9.4), g=('ns_roof', 2.2), o=('ns_blue', 4.4), p=('ns_blue', 4.6), P=('ns_blue', 6.4), q=('ns_blue', 3.0),
                      s=('ns_white', 8.0), n=('ns_roof', 5.0), m=('ns_roof', 3.2), k=('ns_roof', 1.4), r=('ns_roof', 1.8)),
         'yellow': dict(w=('ns_white', 9.0), W=('ns_white', 4.0), c=('ns_white', 7.6), E=('ns_white', 8.6), g=('ns_roof', 2.2), o=('ns_red', 4.6), p=('ns_ochre', 6.4), P=('ns_ochre', 5.4), q=('ns_ochre', 7.4),
                        s=('ns_white', 8.6), n=('ns_spruce', 4.4), m=('ns_spruce', 5.6), k=('ns_spruce', 1.6), r=('ns_spruce', 2.4))}

# a sandpiper, 5 px and its bill, heading right, head up, running with its head low, and pecking with its tail up: h its brown head, b back and tail, w white below, k bill, l legs
BIRD = {'stand': ['...hh.', '...hhk', 'bbbww.', '.www..', '.l.l..'],
        'run': ['...hhk', 'bbbbw.', '.www..', 'l...l.'],
        'peck': ['bb....', '.bbb..', '.wwbh.', '.l.lhk']}
BIRD_INKS = dict(h=('ns_skin', 3.6), b=('ns_wharf', 2.7), w=('ns_white', 9.6), k=('ns_roof', 0.2), l=('ns_wharf', 1.0))
# a gull: standing, then wings up, level and down
GULL = {'stand': ['.ww...', 'yww...', '.wggk.', '..wwgk', '..l...'],
        'walk': ['.ww...', 'yww...', '.wggk.', '..wwgk', '.l.l..'],
        'up': ['...k...', '...gg..', 'ww..gg.', '.wwwwww', '...ww..'],
        'mid': ['......kk', 'ww.gggg.', '.wwwwww.', '..ww....'],
        'down': ['ww......', '.wwwwww.', '..wgg...', '...gg...', '....k...']}
GULL_INKS = dict(w=('ns_white', 9.2), g=('ns_white', 4.2), k=('ns_roof', 1.6), y=('ns_ochre', 5.4), l=('ns_ochre', 4.4))
# one person in a pale blue knit cap, a yellow coat and rubber boots: arm down, half up, up
PERSON = {'stand': ['.hh.', '.ss.', 'cccd', 'cccd', '.cc.', '.tt.', '.uu.', '.uu.'],
          'raise': ['.hh.', '.ss.', 'cccs', 'ccc.', '.cc.', '.tt.', '.uu.', '.uu.'],
          'wave': ['.hhs', '.ssc', 'ccc.', 'ccc.', '.cc.', '.tt.', '.uu.', '.uu.']}
PERSON_INKS = dict(h=('ns_blue', 6.6), s=('ns_skin', 8.6), c=('ns_ochre', 6.8), d=('ns_ochre', 4.6), t=('ns_denim', 3.2), u=('ns_spruce', 2.0))


def lean(rows, rise, tip):
    """A sprite leaned by whole pixels: `rise`, rows climbed from its left end to its right end; `tip`, columns its top stands to the right of its foot. Every pixel is looked up in the upright drawing, so no hole opens."""
    h, w = len(rows), len(rows[0])
    out = {}
    for y in range(-4, h + 4):
        for x in range(-4, w + 4):
            i = x - int(math.floor(tip * (h - 1 - y) / (h - 1) + 0.5))
            j = y + int(math.floor(rise * (i / (w - 1) - 0.5) + 0.5))
            if 0 <= i < w and 0 <= j < h and rows[j][i] != '.':
                out[(x, y)] = rows[j][i]
    return out


def stranded(T, rows, inks_, x, y, rise, tip):
    """A boat on its keel: x its left column, y the row of its keel; under it the shadow it throws to the left, away from the sun."""
    w, h = len(rows[0]), len(rows)
    for yy in range(y, y + 3):
        a, b = {0: (1, w - 5), 1: (-2, w - 4), 2: (0, w - 8)}[yy - y]
        for q in range(x + a, x + b):
            T.dot(q, yy, 'ns_mud_wet', 2.0 if yy < y + 2 else 2.8)
    for (i, j), ch in lean(rows, rise, tip).items():
        T.dot(x + i, y - h + 1 + j, *inks_[ch])


def wharf(T, h, vx, eye, tall, near, end, posts, ladder, stubs):
    """The timber wharf, running from the panel's left edge toward its vanishing point: a dark space under a deck, long posts weedy green below the tide line and pale above, one slanting brace in each bay, and the
    ladder, whose rungs end on its rails."""
    s = near * (vx - XX) / vx
    top, foot, tide = np.round(h - (tall - eye) * s), np.round(h + eye * s), h - (8.6 - eye) * s
    inside = XX < end + 1
    T.put(inside & (YY >= top) & (YY <= foot), 'ns_wharf', whole(0.4 + 1.2 * (YY > foot - 3), 2))
    edge = tide + 2.2 * (vn(XX, 0 * XX, 1.3, 4) - 0.5)
    for (xa, wa), (xb, _) in zip(posts, posts[1:]):              # one brace to a bay, all slanting the same way, each ending on its posts
        a, b = xa + wa, xb - 1
        ra, rb = tide[0, a] + (foot[0, a] - tide[0, a]) * 0.55, tide[0, b] + 1
        if xa <= ladder[0] <= xb:
            continue
        for y in range(int(rb), int(ra) + 1):
            T.dot(a + min(b - a, int((ra - y) / (ra - rb + 1) * (b - a + 1))), y, 'ns_spruce', 2.4)
    for x, w in posts:
        for i in range(w):
            on = (XX == x + i) & (YY >= top) & (YY <= foot + 1)
            side = i / max(1, w - 1)
            T.put(on & (YY < edge), 'ns_wharf', whole(5.0 + 2.8 * side - 0.8 * (vn(XX, YY, 3.0, 6) > 0.62), 2))
            T.put(on & (YY >= edge), 'ns_spruce', whole(2.4 + 2.4 * side + 1.4 * (vn(XX * 2, YY, 2.2, 7) > 0.6) - 0.06 * (YY - edge), 2))
    T.put(inside & (YY >= top) & (YY <= top + 1), 'ns_wharf', whole(8.8 - 2.4 * (YY - top), 2))
    T.put(inside & (YY == top + 2), 'ns_wharf', 2.6)
    for x, w, up in stubs:
        for i in range(w):
            for j in range(up):
                T.dot(x + i, top[0, x] - 1 - j, 'ns_wharf', 4.4 + 3 * (i == w - 1))
    a, b = ladder
    for y in range(int(top[0, a]) - 2, int(foot[0, a]) + 2):
        wet = y > edge[0, a]
        for q in (a, b):
            T.dot(q, y, 'ns_spruce' if wet else 'ns_wharf', 7.2 if wet else 9.2)
    for y in range(int(top[0, a]) + 3, int(foot[0, a]), 3):
        for q in range(a + 1, b):
            T.dot(q, y, 'ns_spruce' if y > edge[0, a] else 'ns_wharf', 6.2 if y > edge[0, a] else 7.8)


def rope(T, pts, light=8.4, dark=2.6):
    """A slack line through (x, row) points given from its lower end: one pixel wide, pale where it hangs before wharf or mud and dark against the sky."""
    d = np.concatenate([[0], np.cumsum([math.dist(p, q) for p, q in zip(pts, pts[1:])])])
    run = []
    for t in np.linspace(0, d[-1], int(d[-1] * 6)):
        q = tuple(int(math.floor(float(curve(list(zip(d, [p[i] for p in pts])), t)) + 0.5)) for i in (0, 1))
        if not run or run[-1] != q:
            run.append(q)
    k = 1
    while k < len(run) - 1:                                      # no corners: the line steps on the slant
        (a, b), (c, e) = run[k - 1], run[k + 1]
        if abs(a - c) == 1 and abs(b - e) == 1:
            del run[k]
        k += 1
    for x, y in run:
        pale = colours(T.names[T.name[y, x]], T.step[y, x:x + 1])[0] @ np.array([0.299, 0.587, 0.114]) > 112
        T.dot(x, y, 'ns_wharf' if pale else 'ns_white', dark if pale else light)


def mud(T, h, thread, pools):
    """The harbour floor: wet red mud in level swells, rose and shining far off and brick near us, with ripples of light, pools that hold the sky and a thin thread of water winding out to sea."""
    d = np.maximum(YY - h, 0.5)
    u = d / (N - 1.0 - h)
    soft = vn(XX / 3.2, YY / 1.1, 4.0, 3)                        # broad swells, level and soft
    T.put(YY >= h + 1, 'ns_mud_wet', whole(6.2 - 2.0 * np.clip(u, 0, 1) ** 0.8 + 1.6 * (soft - 0.5), 1))
    T.put((soft > 0.67) & (YY >= h + 6), 'ns_mud', whole(4.8 - 0.8 * u, 2))
    comb = 4.6 * np.log(d + 3.0) + 1.5 * vn(XX / 5.0, YY / 3.0, 2.0, 8)        # ripples: thin wandering lines, closer together far off
    lit = (comb % 1.0 < 0.30) & (vn(XX / 3.0, YY, 2.2, 5) > 0.52) & (YY >= h + 4)
    T.step[lit] = np.minimum(T.step[lit] + 1.5, 7.5)
    T.put((YY >= h) & (YY <= h), 'ns_white', 8.6)                # the far sea, a pale line
    T.put(YY == h + 1, 'ns_sea', 6.6)
    water = np.zeros((N, N), bool)
    rows = [q[0] for q in thread]
    for y in range(rows[0], rows[-1] + 1):
        x, w = (np.interp(y, rows, [q[i] for q in thread]) for i in (1, 2))
        water |= (YY == y) & (np.abs(XX - x) < w / 2 + 0.3)
    for y, a, b in pools:
        water |= (YY == y) & (XX >= a) & (XX < b)
    T.put(np.roll(water, -1, 0) & ~water & (YY > h + 18), 'ns_mud_wet', 2.6)          # its far bank, dark
    T.put(np.roll(water, 1, 0) & ~water & (YY > h + 4), 'ns_mud_wet', 7.0)           # its near lip, wet and pale
    T.put(water, 'ns_fundy_sky', whole(5.6 - 3.4 * u + 1.2 * (vn(XX / 3, YY, 2.0, 9) > 0.55), 2))
    return water


_STILL = {}


def still(art):
    """What never moves."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    h = P['horizon']
    T.put(YY < N, 'ns_fundy_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    c = P['coast']
    T.put((XX >= c[0][0]) & (YY >= np.round(curve(c, XX))) & (YY < h), 'ns_fundy_sky', 0.5)
    mud(T, h, P['thread'], P['pools'])
    wharf(T, h, **P['wharf'])
    x, y = P['yellow']
    stranded(T, YELLOW, HULLS['yellow'], x, y, -1.6, 1)
    x, y = P['blue']
    stranded(T, BLUE, HULLS['blue'], x, y, 2.4, -2)
    for pts in P['ropes']:
        rope(T, pts)
    _STILL[art] = T
    return T


# each sandpiper's story: (from pose, drawing, columns from its first place, 1 when it faces left); strides of three columns, one every second pose, no two birds alike
STORIES = [[(0, 'run', 0, 0), (5, 'stand', 3, 0), (7, 'run', 6, 0), (9, 'stand', 6, 0), (13, 'peck', 6, 0), (15, 'stand', 6, 0), (18, 'peck', 6, 0), (20, 'stand', 6, 1), (22, 'run', 3, 1), (24, 'stand', 0, 1),
            (28, 'run', 0, 0)],
           [(0, 'stand', 0, 0), (3, 'run', 3, 0), (6, 'stand', 6, 0), (10, 'peck', 6, 0), (12, 'stand', 6, 0), (22, 'stand', 6, 1), (24, 'run', 3, 1), (26, 'stand', 0, 1), (29, 'stand', 0, 0)],
           [(0, 'peck', 0, 0), (2, 'stand', 0, 0), (6, 'run', 3, 0), (8, 'stand', 3, 0), (14, 'peck', 3, 0), (17, 'stand', 3, 0), (24, 'stand', 3, 1), (26, 'run', 3, 1), (28, 'stand', 0, 1), (30, 'peck', 0, 0)],
           [(0, 'stand', 0, 1), (3, 'stand', 0, 0), (5, 'run', 3, 0), (7, 'stand', 3, 0), (11, 'peck', 3, 0), (16, 'stand', 3, 0), (19, 'peck', 3, 0), (21, 'stand', 3, 0), (27, 'run', 3, 1), (29, 'stand', 0, 1)]]
# the gull by pose: drawing, columns and rows from where it stands; it walks, lifts off to the left, and comes round again to the same place
FLIGHT = {3: ('walk', -1, 0), 4: ('stand', -2, 0), 5: ('walk', -3, 0), 6: ('stand', -4, 0), 7: ('stand', -4, 0), 8: ('up', -8, -2), 9: ('down', -13, -3), 10: ('up', -18, -5), 11: ('mid', -24, -7), 12: None, 13: None,
          14: None, 15: None, 16: None, 17: None, 18: None, 19: None, 20: None, 21: None, 22: ('mid', -22, -9, 1), 23: ('mid', -16, -7, 1), 24: ('down', -11, -4, 1), 25: ('up', -5, -2, 1), 26: ('stand', 0, 0, 1),
          27: ('stand', 0, 0, 1)}
WAVE = {9: 'raise', 10: 'wave', 11: 'wave', 12: 'raise', 13: 'raise', 14: 'wave', 15: 'wave', 16: 'raise'}


def sandpiper(T, x, y, i, p):
    """Sandpiper i at pose p of its story: out along the pool, a stop, a few pecks, and home."""
    _, drawing, along, left = [q for q in STORIES[i] if q[0] <= p][-1]
    T.sprite(BIRD[drawing], x + along, y, BIRD_INKS, flip=bool(left))


def sheen(p):
    """The band of light over the wet mud: how many steps it adds, one soft crest going from right to left once a loop."""
    at = 100 - 136 * p / BEATS
    d = np.clip((XX + 0.4 * (YY - 40) + 14 * (vn(XX / 3.0, YY, 3.0, 21) - 0.5) - at) / 26.0, -1, 1)
    return 1.3 * (0.5 + 0.5 * np.cos(math.pi * d))


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    im = np.zeros((N, N, 3))
    T.lay(im, np.where(YY > P['horizon'] + 1, sheen(p), 0), only=('ns_mud', 'ns_mud_wet'))
    T = Tones()
    T.sprite(PERSON[WAVE.get(p, 'stand')], *P['person'], PERSON_INKS)
    for i, (x, y) in enumerate(P['birds']):
        sandpiper(T, x, y, i, p)
    g = FLIGHT.get(p, ('stand', 0, 0))
    if g:
        T.sprite(GULL[g[0]], P['gull'][0] + g[1], P['gull'][1] + g[2], GULL_INKS, flip=len(g) > 3)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'low tide')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ns_fundy_sky', i / 10))) for t in TEXT for i in range(101)) >= 4.6
    skies = {'low tide morning': [(y, pk.shade('ns_fundy_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
