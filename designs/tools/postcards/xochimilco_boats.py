"""xochimilco-boats: a flower goes across the water on a bowl of soup and comes home in the empty bowl, while the kitchen's wake sets a marimba sliding; Xochimilco, Mexico, the opener, for 15 March 2028, on a 64x64 LED panel.

The picture. A green canal under tall slim willows, in the soft sun of a mid-morning. Three broad flat boats, each under a flat roof with its own crest of flowers: near us on the right a family at a long table, under one round arch of marigold and pink; behind them on the left a boat with a marimba and two players, under three pink and lilac lobes; near us on the left a small low kitchen with a griddle and a steaming pot, under a violet gable. A boatwoman leans on a long slanting pole at the bow of the music boat. Everything stands doubled and broken in the water.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cook fills a bowl, takes the big yellow flower from the kitchen's arch, lays it on top, and the kitchen glides up to the family. The bowl goes over on the flat of a paddle to the child at the open bow, whose mother sits beside her. The wake of that short trip runs on to the music boat and tips it; the marimba slides off along the deck and the players hurry after it, still playing, then the same the other way. The child puts the flower in her hair, eats, and sees nothing of it.

How the loop closes. The empty bowl goes back on the same paddle with the same flower in it, the cook pins the flower on the arch again, the kitchen glides back to where it began, and the water comes to rest. Bowl and flower are in view all the time.

The face. Taller sky, lower water: the banks stand below row 36 and all three boats close together under the clock, with only a few rows of reflection. The kitchen's arch is low and covers the griddle alone, so that the boatwoman and her pole stand free above the pot. Clock and date stand on plain hazy blue with the dark text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, each from a page that was read. México Desconocido on the ahuejote: a willow of up to about 15 m with a straight trunk and a narrow crown that keeps close to it, green all year, planted along the canals to hold the banks of the garden islands. Chilango on a boatyard: a large trajinera is 2 m wide and 11 m long, with a roof, chairs and a table. OnCuba News: flat bottoms built of planks, roofs decorated with flowers, a long pole of pine, canals from 0.6 m to 3 and in places 6 m deep, and people who sell food from a boat. Wikipedia on the trajinera for the general shape. Not read, seen only as search summaries: travel guides that say marimba boats come alongside. No figure here rests on them.

Sizes. About 8 px to the metre at the music boat, by its standing boatwoman (14 rows). Its hull is 35 px, a little over 4 m; the family's is 36 px at a slightly larger scale. The roof stands about 1.8 m above the deck. The pole shows 22 rows, about 2.8 m, and its lower end is under water. No source was found for the length of a pole, the height of an arch or the width of a canal.

Where it departs from them. The boats are about a third of a large one's length, or their people would be dots. A real arch stands across the bow with the boat's name in flowers; here it runs along the roof, seen from the side, and carries no writing. Heads are larger than life. The three boats lie closer than they would. The reflections are squeezed to the rows there are. The kitchen's wake is stronger than such a boat would make.

Set here for the series: the ramps mx_softmorning, mx_canal, mx_willow, mx_marigold, mx_jacaranda, mx_wallpink, mx_wallblue, mx_clay, mx_talavera; the dark text pair on mx_softmorning; `at_pose`, `stack`, `stroke`, `willow`, `water`, `hull`, `crest`, `post`, `flower`, `bowl`, `tip`, `tilted`, `mirror`, `wake`, `steam`, and the heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'xochimilco-boats'
FRAMES, SPEED = 48, 200
META = {"title": "Flower Boats", "category": "creative",
        "description": "Flat boats under bright flower arches drift on a green canal in Xochimilco, below tall slim willows. The floating kitchen passes a bowl across on a paddle, and its wake rocks the marimba boat: the marimba slides along the deck, the players hurry after it and never miss a note. "
                       "#xochimilco #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_softmorning': pk.make_ramp(['#4A66A4', '#7CA2CA', '#AECCCC', '#DCDEBE', '#F6E9C2', '#FFF8E2']),
    'mx_canal': pk.make_ramp(['#06202C', '#0C3A40', '#1C5E58', '#468A6C', '#98BC86', '#EEF0BC']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'mx_talavera': pk.make_ramp(['#0E1A5C', '#1C3C9C', '#3E6CC4', '#8CA6D4', '#DCD8D4', '#FFF8E6']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'mx_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('mx_softmorning', 'mx_canal',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# bank: row of the waterline at the left edge, at the canal's far end and at the right edge; end: columns of the far end; far, near, kit: first water row under the marimba boat, the family's boat and the kitchen
PLAN = {
    True: dict(bank=(20, 15, 19), end=(44, 52), far=26, near=50, kit=52, sky=[(0, 3.6), (8, 5.0), (15, 6.6)]),
    False: dict(bank=(41, 37, 40), end=(42, 50), far=50, near=60, kit=61, sky=[(0, 1.9), (12, 2.3), (25, 3.4), (31, 5.0), (37, 6.4)]),
}
FAR_X, NEAR_X = 4, 27                                                         # left ends of the two larger hulls


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def stroke(T, a, b, name, step, r=.6):
    """A straight limb, pole or spoon from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    T.put(np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= r, name, step)


# ---- sky, banks and the slim willows
# trees: column, rows above the bank to the top, half width of the crown, seed, distance 0 near to 1 far
TREES = {True: [(47, 8, 1.3, 5, 1.0), (43, 12, 1.5, 2, .85), (52, 12, 1.6, 9, .85), (39, 19, 1.9, 3, .6), (56, 23, 2.1, 4, .5), (33, 30, 2.3, 6, .4), (26, 23, 2.2, 7, .35), (18, 34, 2.6, 8, .25), (10, 34, 2.6, 1, .1), (2, 34, 3.2, 12, 0), (62, 34, 3.0, 13, .1)],
         False: [(46, 8, 1.4, 5, 1.0), (41, 10, 1.6, 2, .85), (51, 11, 1.7, 9, .8), (36, 13, 1.9, 3, .7), (56, 17, 2.2, 4, .5), (30, 12, 1.9, 6, .6), (24, 14, 2.0, 7, .55), (17, 13, 2.0, 8, .45), (11, 18, 2.3, 1, .3), (3, 50, 4.4, 12, 0), (60, 50, 4.0, 13, .05)]}


def bank_row(art):
    a, m, b = PLAN[art]['bank']
    e0, e1 = PLAN[art]['end']
    return np.round(np.interp(np.arange(N), [0, e0, e1, 63], [a, m, m, b]))


def willow(T, x, foot, tall, half, seed, far):
    """An ahuejote: a straight grey trunk and a narrow crown that keeps close to it from foot to tip, its twigs all pointing up."""
    top = foot - tall
    u = np.clip((YY - top) / tall, 0, 1)
    lean = .8 * np.sin(YY / 11.0 + seed)
    w = half * np.clip(2.6 * u, .25, 1) ** .7 * np.where(u > .86, .75, 1)
    rag = 1.5 * (vn(XX / 1.3 + seed * 9, YY / 2.6, 1.0, seed) - .45)
    d = (XX - x - lean) / np.maximum(w, .5)
    crown = (np.abs(d) < 1 + rag / np.maximum(w, 1)) & (YY >= top) & (YY < foot - (1 if tall < 14 else 2))
    T.put((np.abs(XX - x - lean) <= (.4 if tall < 24 else .9)) & (YY >= foot - 4) & (YY < foot), 'mx_bark', 4.2 + 1.6 * far)
    tuft = vn(XX / 1.2 + seed * 5, YY / 3.4 + XX / 2.4, 1.0, seed + 40) - .5
    st = 3.3 + 2.0 * d + 2.6 * tuft
    T.put(crown, 'mx_willow', whole(np.clip(st * (1 - .45 * far) + 5.4 * .45 * far + .5 * far, 1.0, 8), 2))


def backdrop(T, art):
    """Everything behind the water."""
    P = PLAN[art]
    T.put(YY >= 0, 'mx_softmorning', whole(sky_steps(P['sky'], YY), 4))
    row = bank_row(art)[None, :]
    # a low far wood in the haze, closing the canal
    hedge = row - (5 if art else 6) - np.round(2.4 * vn(XX / 3.1, 0 * XX, 1.0, 21))
    T.put(YY >= hedge, 'mx_willow', whole(4.6 + 1.4 * (vn(XX / 1.7, YY / 1.7, 1.0, 22) - .5) - .25 * (YY - hedge), 2))
    for x, tall, half, seed, far in TREES[art]:
        willow(T, x, bank_row(art)[min(63, x)], tall, half, seed, far)
    # the garden island's edge: grass over dark earth
    T.put((YY >= row - 2) & (YY < row), 'mx_willow', whole(5.0 + 1.6 * (vn(XX / 2.2, YY, 1.0, 23) - .5), 2))
    T.put(YY == row - 1, 'mx_willow', 1.6)


def water(T, art):
    """The canal: deep green, the bank and the trees standing in it upside down, sky in the gap, broken by level ripples."""
    row = bank_row(art)[None, :]
    depth = YY - row
    on = depth >= 0
    k = .62 if art else 1.0
    cols = np.clip(XX + np.round(1.6 * (vn(XX / 7.0, YY * 1.7, 1.0, 31) - .5) * np.clip(depth / 5.0, 0, 1.6)), 0, 63).astype(int)
    src = np.clip(np.round(row - 1 - depth * k), 0, 63).astype(int)
    st, sky = T.step[src, cols], (T.name == T.index('mx_softmorning'))[src, cols]
    tone = np.where(sky, 4.4 if art else 4.0, .8 + .5 * st)
    tone = tone + 1.3 * (vn(XX / 5.0, YY * 1.3, 1.0, 32) - .5) - .012 * depth
    dash = vn(XX / 4.2, YY * 2.3, 1.0, 33)
    tone = tone + np.where(dash > .78, 1.1, 0) - np.where(dash < .16, .7, 0)
    T.put(on, 'mx_canal', whole(np.clip(tone, .8, 7), 2))


# ---- the boats
def hull(T, a, b, w, tall, paint, band, bow=2):
    """A flat wooden boat: straight sides, both ends cut at a slant, a light edge, one painted band, a dark foot."""
    for i in range(tall):
        y = w - tall + i
        cut = round(bow * i / max(1, tall - 1))
        on = box(a + cut, y, b - cut, y)
        if i == 0:
            T.put(on, 'mx_haywood', 7.0)
        elif i == tall - 1:
            T.put(on, paint, 1.4)
        else:
            T.put(on, *(band if i == 1 and tall > 3 else (paint, 4.6 - .5 * i)))


def crest(T, a, b, base, high, shape, flowers, seed):
    """A flat roof with a low broad crest of flowers standing on its edge. shape(t): height share along the roof, t from 0 to 1; flowers: (ramp, step) choices, the first ones oftener."""
    t = np.clip((XX - a) / (b - a), 0, 1)
    top = base - np.round(np.maximum(1.6, high * shape(t)))
    on = (XX >= a) & (XX <= b) & (YY >= top) & (YY < base)
    hang = (XX >= a) & (XX <= b) & (YY == base + 1) & (vn(XX / 1.6, 0 * XX, 1.0, seed + 5) > .5)
    best, second = np.full((N, N), 99.0), np.full((N, N), 99.0)
    pick = np.zeros((N, N))
    gx, gy = np.floor(XX / 2.5), np.floor((YY - base) / 2.3)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cx, cy = gx + i, gy + j
            u, v = (cx + .25 + .5 * _hash(cx - round(a / 2.5), cy, seed)) * 2.5, (cy + .25 + .5 * _hash(cx, cy, seed + 1)) * 2.3 + base
            d = np.hypot(XX - u, YY - v)
            nearer = d < best
            second = np.where(nearer, best, np.minimum(second, d))
            pick = np.where(nearer, _hash(cx, cy, seed + 2), pick)
            best = np.where(nearer, d, best)
    n = len(flowers)
    which = np.clip((pick ** 1.25 * n).astype(int), 0, n - 1)
    sun = np.where(YY <= top, .8, 0) - .22 * (YY - top)
    for i, (r, s) in enumerate(flowers):
        T.put((on | hang) & (which == i), r, whole(s + sun - 1.3 * (best > 1.2) + .6 * (best < .7), 2))
    T.put((on | hang) & (best > 1.38) & (pick > .45), 'mx_willow', 3.6)               # a leaf between them
    T.put(on & (best < .55) & (pick < .5), 'mx_marigold', 3.4)                         # a dark heart
    T.put(box(a - 1, base, b + 1, base), 'mx_haywood', 3.4)
    T.put(box(a - 1, base, b + 1, base) & (vn(XX / 1.4, 0 * XX, 1.0, seed + 9) > .6), flowers[0][0], flowers[0][1] - 1.4)


def post(T, x, top, foot, flower):
    """A post, wound with flowers at its head."""
    T.put(box(x, top, x, foot), 'mx_haywood', 5.4)
    T.put(box(x, top, x, top + 2), *flower)


BROAD = lambda t: np.sin(np.pi * np.clip(t, 0, 1)) ** .62                      # one low round arch
WAVES = lambda t: .55 * np.sin(np.pi * t) ** .5 + .45 * np.abs(np.cos(np.pi * 1.5 * (2 * t - 1))) * np.sin(np.pi * t) ** .4        # three round lobes, the middle one highest
SLOPE = lambda t: 1 - .75 * np.abs(2 * t - 1)                                  # a low gable


# ---- the people. Letters: h hair, H lit hair, s skin, l a soft nose from the front, n nose in profile, m mouth, k corner of a smile, e eye, g ear stud, c cloth, C lit cloth, D shaded cloth
def ink(skin, hair, cloth, step=4.6):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), l=('mx_skin', skin + .5), n=('mx_skin', skin + .7), m=('mx_skin', skin - 1.0), k=('mx_skin', skin - .6), e=('mx_hair', 0),
                c=(cloth, step), C=(cloth, step + 1.2), D=(cloth, step - 1.2))


CHILD, COOK = ink(3.4, .6, 'mx_wallblue', 5.6), ink(4.6, 1.0, 'mx_wallpink', 5.0)
MOTHER, GRANNY, FATHER = dict(ink(3.4, .3, 'mx_jacaranda', 5.4), g=('mx_paint_yellow', 7.0)), ink(5.8, 7.6, 'mx_paint_yellow', 6.0), ink(4.4, 1.0, 'mx_cloth_teal', 4.6)
LEFTY, RIGHTY, POLER = ink(3.4, .4, 'mx_paint_yellow', 6.0), ink(5.2, 1.4, 'mx_wallblue', 5.4), ink(4.2, .8, 'mx_wallpink', 5.2)

# In profile the front edge stands upright from brow to chin, one nose pixel before it, skin before the mouth, a full chin under it that sits on the collar.
# near heads, looking right: 7 columns, 8 rows
SIDE = ['.hhhh..',
        'hhHHhh.',
        'hhhhss.',
        'hhhsss.',
        'hhsses.',
        'hhssssn',
        '.hsmms.',
        '..ssss.']
TIED = ['..hhhh..',
        '.hhHHhh.',
        '.hhhhss.',
        'hhhhsss.',
        'hhhsses.',
        'h.hssssn',
        'h..smms.',
        '...ssss.']
CURLS = ['.hhhhhh.',
         'hhhHHhhh',
         'hssssssh',
         'hsessesh',
         'hssslssh',
         'gskssksg',
         '.ssmmss.',
         '..ssss..']
GREY = ['..hhh..',
        '.hHHhh.',
        'hhhhss.',
        'hhhsss.',
        'hhsses.',
        '.hssssn',
        '..smms.',
        '..ssss.']
# far heads: 6 columns, 6 or 7 rows
FAR_SIDE = ['.hhh..',
            'hhhss.',
            'hhses.',
            'hssssn',
            '.smms.',
            '.ssss.']
FAR_BOB = ['.hhhh..',
           'hhhhss.',
           'hhsses.',
           'hhssssn',
           'hhsmms.',
           'h.ssss.']
FAR_FRONT = ['.hhhh.',
             'hhHHhh',
             'ssssss',
             'sesses',
             'ssslss',
             'ssmmss',
             '.ssss.']


def flower(T, x, y, s=0.0):
    """The one large yellow flower that goes out with the full bowl and comes back in the empty one; (x, y): its middle."""
    T.sprite(['.YY.', 'YooY', 'yohY', '.yy.'], x - 1, y + 1, dict(Y=('mx_paint_yellow', 7.6), y=('mx_paint_yellow', 6.4), o=('mx_marigold', 3.0), h=('mx_marigold', 4.4)))


def bowl(T, x, y, full):
    """A clay bowl six pixels wide, its rim on row y: red soup in it, or its dark inside."""
    T.put(box(x - 3, y, x + 2, y), 'mx_clay', 7.0)
    T.put(box(x - 2, y, x + 1, y), *(('mx_marigold', 3.4) if full else ('mx_clay', 1.0)))
    T.put(box(x - 3, y + 1, x + 2, y + 1), 'mx_clay', 5.4)
    T.put(box(x - 2, y + 2, x + 1, y + 2), 'mx_clay', 3.8)


# ---- the tale, by pose
KITCHEN_X = {0: 0, 6: 1, 7: 2, 8: 3, 28: 2, 29: 1, 30: 0}
COOK_DOES = {0: 'stir', 2: 'fill', 4: 'pick', 5: 'hold', 6: 'reach', 9: 'rest', 23: 'back', 25: 'keep', 26: 'put', 27: 'stir'}
CHILD_DOES = {0: 'look', 7: 'open', 9: 'got', 11: 'worn', 12: 'eat', 14: 'worn', 16: 'eat', 19: 'done', 23: 'look'}
TILT = {0: 0, 10: 1, 14: 0, 15: -1, 20: 0}
SLIDE = {0: 0, 11: 2, 12: 4, 16: 0, 17: -4, 21: 0}
AFTER = {0: 0, 13: 4, 18: 0, 19: -4, 22: 0}
SWAY = {0: 0, 11: 1, 15: 0, 16: -1, 19: 0, 21: 1, 23: 0}


def tip(by, x):
    """Rows a column of the marimba boat goes down on a wave: its middle stays."""
    d = x - FAR_X - 18
    return 0 if abs(d) <= 8 else by * (1 if d > 0 else -1)


def tilted(B, by):
    """Hull, posts and roof on a wave: each column moves by whole rows."""
    if not by:
        return B
    out = Tones()
    out.names = list(B.names)
    for x in range(N):
        col = np.arange(N) - tip(by, x)
        ok = (col >= 0) & (col < N)
        out.step[ok, x], out.name[ok, x] = B.step[col[ok], x], B.name[col[ok], x]
    return out


def marimba_boat(art, p):
    """The boat with the marimba, painted level; the wake's tilt is laid on afterwards by moving columns up and down."""
    B = Tones()
    w, a = PLAN[art]['far'], FAR_X
    b = a + 34
    lo, hi = a + 9, b - 1
    roof = w - 18
    by = at_pose(TILT, p)
    x = a + 14 + at_pose(SLIDE, p)
    q = a + 14 + min(at_pose(AFTER, p), 4 if art else 3)                       # on the face the family's arch stands close: one step less keeps the player's face clear
    beat_ = p // 2 % 2
    for who, head, dx, wide in ((LEFTY, FAR_SIDE, 0, 6), (RIGHTY, FAR_FRONT, 8, 5)):
        y = tip(by, q + dx + 2)
        shirt = 3 if y > 0 else 4                                              # its hem never shows under the bars
        B.sprite((['.cccC.'] + ['DccccC'] * 3)[:shirt] + ['.oooo.'] + ['.oo.o.'] * (6 - shirt), q + dx, w - 4 + y, dict(who, o=('mx_denim', 3.0)))
        B.sprite(head, q + dx, w - 11 + y, who)
    # the marimba: a row of light wooden bars on a dark rail, the low ones longer; under each its own tube, shorter and shorter toward the high end, open water between and below; two thin legs
    T = B
    under = box(x - 1, w - 8, x + 14, w - 4)
    B.step[under & ((YY <= w - 7) | ~B.isa('mx_denim'))] = -1
    B.put(under & B.isa('mx_denim') & (B.step >= 0), 'mx_denim', 1.0)
    T.put(box(x - 1, w - 8, x + 14, w - 8), 'mx_varnish', 2.6)
    for i, tube in enumerate((4, 4, 4, 3, 3, 2, 1)):
        u = x + 2 * i
        T.put(box(u, w - 7, u, w - 8 + tube - (tube == 4)), 'mx_varnish', 4.6)
        T.put(box(u, w - 8, u, w - (7 if i < 4 else 8)), 'mx_varnish', 7.8)
    T.put(box(x - 1, w - 8, x - 1, w - 4) | box(x + 14, w - 8, x + 14, w - 4), 'mx_haywood', 4.2)
    # two mallets each, one up while the other strikes
    for who, dx in ((LEFTY, 1), (RIGHTY, 9)):
        for i, up in ((0, beat_), (4, 1 - beat_)):
            up = up - min(0, tip(by, q + dx + 2))
            T.dot(q + dx + i, w - 9 - up, 'mx_skin', who['s'][1] + .4)
            T.dot(q + dx + i + 1, w - 9 - up, 'mx_paint_cream', 7.0)
    H = Tones()                                                                # hull, posts and roof tilt column by column, people and marimba move whole
    hull(H, a, b, w, 3, 'mx_wallblue', None)
    post(H, lo, roof + 1, w - 4, ('mx_wallpink', 5.0))
    post(H, hi, roof + 1, w - 4, ('mx_wallpink', 5.0))
    crest(H, lo - 1, hi + 1, roof, 5.4 if art else 4.4, WAVES, [('mx_wallpink', 5.2), ('mx_wallpink', 6.4), ('mx_jacaranda', 6.6), ('mx_marigold', 6.8)], 3)
    # the boatwoman at the open bow, both hands on the pole
    y = tip(by, a + 3)
    B.sprite(['.ccC.', 'Dcccc', 'Dcccc', 'Dcccc', '.ooo.', '.oOo.', '.o.o.', '.o.o.'], a + 1, w - 4 + y, dict(POLER, o=('mx_denim', 3.4), O=('mx_denim', 4.2)))
    B.sprite(FAR_BOB, a + 1, w - 12 + y, POLER, True)
    stack(B, tilted(H, by))
    return B


def pole(T, art, p):
    """The boatwoman's pole: slanting past the bow, its wet end in the water, never near post or roof."""
    w, a = PLAN[art]['far'], FAR_X
    stroke(T, (a + .4, w - 20), (a - 4, w + 2), 'mx_haywood', 6.6, .55)
    y = tip(at_pose(TILT, p), a + 3)
    for v in (w - 10 + y, w - 8 + y):
        u = int(round(a + .5 - 4.5 * (v - w + 20) / 22.0))
        T.dot(u, v, 'mx_skin', 5.0)
        T.put(box(u + 1, v, a + 1, v), 'mx_wallpink', 5.8)


def family_boat(art, p):
    B = Tones()
    w, a = PLAN[art]['near'], NEAR_X
    b = a + 35
    lo, hi = a + 9, b - 1
    roof = w - 21
    s = at_pose(SWAY, p)
    body = ['.ccccC.', 'DcccccC', 'DcccccC', 'DcccccC', 'DcccccC']
    for who, head, x, flip in ((FATHER, SIDE, lo + 18, True), (GRANNY, GREY, lo + 10, True), (MOTHER, CURLS, lo + 1, False)):
        B.sprite(body, x, w - 7, who)
        B.sprite(head, x + s, w - 12, who, flip)
    post(B, lo, roof + 1, w - 7, ('mx_marigold', 5.4))
    post(B, hi, roof + 1, w - 7, ('mx_marigold', 5.4))
    # the child at the open bow, beside her mother
    act = at_pose(CHILD_DOES, p)
    x = a + 3
    B.sprite(['.cccC.', 'DccccC', 'DccccC', 'DccccC'], x, w - 7, CHILD)
    B.sprite(SIDE, x - 1 + s, w - 11, CHILD, True)
    # the long table with its cloth
    B.put(box(a + 4, w - 7, hi, w - 7), 'mx_plastercream', 7.0)
    B.put(box(a + 4, w - 6, hi, w - 5), 'mx_plastercream', 5.0 - .8 * (np.mod(XX, 5) == 2))
    for u, r, t in ((lo + 6, 'mx_talavera', 8.4), (lo + 14, 'mx_marigold', 6.0), (lo + 21, 'mx_talavera', 8.4)):
        B.put(box(u, w - 9, u + 3, w - 9), r, t)
        B.put(box(u, w - 8, u + 3, w - 8), r, t - 2.6)
    hull(B, a, b, w, 4, 'mx_wallpink', ('mx_paint_yellow', 6.0))
    crest(B, lo - 1, hi + 1, roof, 6.6, BROAD, [('mx_marigold', 5.2), ('mx_marigold', 6.8), ('mx_wallpink', 6.0), ('mx_paint_yellow', 7.0)], 8)
    # her hands, the bowl and the flower
    hand = lambda u, v: B.dot(u, v, 'mx_skin', 3.8)
    if act == 'open':
        hand(x - 2, w - 8), hand(x - 1, w - 8)
    elif act == 'got':
        bowl(B, x - 1, w - 9, True), flower(B, x - 2, w - 11), hand(x, w - 7), hand(x + 1, w - 8)
    elif act == 'worn':
        bowl(B, x - 1, w - 9, True), hand(x, w - 7), hand(x + 1, w - 8)
    elif act == 'eat':
        bowl(B, x - 1, w - 12, True), hand(x, w - 10), hand(x - 1, w - 10)
    elif act == 'done':
        bowl(B, x - 1, w - 9, False), hand(x, w - 7), hand(x + 1, w - 8)
    if act in ('worn', 'eat', 'done'):
        flower(B, x + 3 + s, w - 17)
    return B


def kitchen_boat(art, p):
    B = Tones()
    w, a = PLAN[art]['kit'], at_pose(KITCHEN_X, p)
    b = a + 22
    roof = w - (15 if art else 13)
    lo = a + (1 if art else 7)                                                 # on the face the arch covers the griddle only, so that the boatwoman stands free above the pot
    act = at_pose(COOK_DOES, p)
    # the stove: a griddle and a pot side by side
    B.put(box(a + 2, w - 6, a + 11, w - 4), 'mx_clay', 2.4)
    B.put(box(a + 7, w - 6, a + 9, w - 5), 'mx_marigold', 4.4)
    B.put(box(a + 3, w - 9, a + 6, w - 7), 'mx_wallblue', 3.4)
    B.put(box(a + 2, w - 10, a + 7, w - 10), 'mx_wallblue', 6.0)
    B.put(box(a + 8, w - 7, a + 12, w - 7), 'mx_shingle', 2.0)
    B.put(box(a + 9, w - 8, a + 11, w - 8), 'mx_paint_cream', 5.6)
    post(B, lo, roof + 1, w - 4, ('mx_jacaranda', 5.0))
    post(B, a + 12, roof + 1, w - 4, ('mx_jacaranda', 5.0))
    crest(B, lo - 1, a + 13, roof, 6.0 if art else 3.4, SLOPE, [('mx_jacaranda', 4.4), ('mx_jacaranda', 5.8), ('mx_jacaranda', 7.0), ('mx_wallpink', 5.4)], 5)
    # the cook on a stool in the open bow
    x = a + 14
    left = act in ('stir', 'fill', 'pick', 'put')
    B.sprite(['.cccC.', 'DcwwcC', 'DwwwwC', 'DwwwwC', 'DwwwwC'], x, w - 4, dict(COOK, w=('mx_paint_cream', 6.4)), left)
    B.sprite(TIED, x - 1, w - 9, COOK, left)
    hull(B, a, b, w, 3, 'mx_cloth_teal', None)
    on_arch = (a + 12, roof - 2)
    skin = ('mx_skin', 4.8)
    if act in ('stir', 'fill'):
        stroke(B, (x + 1, w - 7), (x - 2, w - 9), 'mx_wallpink', 5.8)
        stroke(B, (x - 3, w - 9), (x - 4, w - 9), *skin)
        if act == 'fill':
            bowl(B, x - 6, w - 10, True)
    if act in ('pick', 'put'):
        stroke(B, (x, w - 8), (x - 3, w - 10), 'mx_wallpink', 5.8)
        stroke(B, (x - 3, w - 10), (x - 3, roof + 2), 'mx_wallpink', 5.8, .5)
        B.dot(x - 3, roof + 1, *skin)
    if act in ('hold', 'keep'):
        bowl(B, x + 9, w - 9, act == 'hold'), flower(B, x + 9, w - 11)
        B.put(box(x + 2, w - 6, x + 4, w - 6), 'mx_wallpink', 6.2)
        B.dot(x + 5, w - 6, 'mx_paint_cream', 7.4)
        B.put(box(x + 6, w - 6, x + 8, w - 6), *skin)
    if act in ('reach', 'back'):
        v = PLAN[art]['near'] - 9                                              # the bowl travels at the height of the child's hands
        B.put(box(x + 6, v + 3, x + 9, v + 3), 'mx_varnish', 2.8)              # the paddle: shaft at the cook's side, flat blade under the bowl
        B.put(box(x + 9, v + 3, x + 14, v + 3), 'mx_varnish', 3.8)
        B.put(box(x + 3, v + 4, x + 5, v + 4), 'mx_wallpink', 6.4)             # sleeve from the shoulder, cuff, fist
        B.put(box(x + 3, v + 5, x + 5, v + 5), 'mx_wallpink', 4.0)
        B.dot(x + 6, v + 4, 'mx_paint_cream', 7.4)
        B.put(box(x + 7, v + 3, x + 7, v + 4), *skin)
        bowl(B, x + 11, v, act == 'reach'), flower(B, x + 11, v - 2)
    if act in ('stir', 'fill', 'pick', 'put'):
        flower(B, *on_arch)
    return B


def mirror(T, B, w, art, heights, clear=None):
    """A boat upside down in the canal: the same ramp and a lower step per pixel, in broken level strokes that thin out with depth. heights: (rows under the waterline, rows above it) stops. We look down on the water a little, so the people are squeezed and the flowers come soon; clear: pixels to keep free round other people's faces; heads are left out, only cloth, wood and flowers colour the water."""
    d = YY - w
    reach = heights[-1][0]
    up = np.round(np.interp(d, [a for a, _ in heights], [b for _, b in heights]))
    src = (w - 1 - up).astype(int)
    cols = np.clip(XX + np.round(3.0 * (vn(0 * XX + 3, YY * 1.9, 1.0, 51) - .5) * np.clip(d / 4.0, 0, 1)), 0, 63).astype(int)
    ok = (d >= 0) & (src >= 0) & (d <= reach)
    st, nm = B.step[np.where(ok, src, 0), cols], B.name[np.where(ok, src, 0), cols]
    keep = vn(XX / 4.6, YY * 2.1, 1.0, 52) > .16 + .30 * d / reach
    on = ok & (st >= 0) & keep & T.isa('mx_canal')
    if clear is not None:
        on &= ~clear
    on &= shifted(on, 1, 0) | shifted(on, -1, 0)                                # no single specks
    for i, n in enumerate(B.names):
        k = on & (nm == i)
        if k.any():
            if n in ('mx_hair', 'mx_skin', 'mx_haywood', 'mx_denim'):
                T.put(k, 'mx_canal', 1.4)
            else:
                T.put(k, n, whole(np.maximum(.8, st * .8 - .4), 2))


def wake(T, art, p):
    """The wave the kitchen's bow sends out: one lit crest, dark behind, that runs away over the open water to the marimba boat."""
    r = {7: 4, 8: 8, 9: 12, 10: 17, 11: 22, 12: 27}.get(p)
    if not r:
        return
    d = np.hypot((XX - 23) / 1.5, (YY - PLAN[art]['kit']) * 1.1) - r
    on = T.isa('mx_canal') & (YY < PLAN[art]['kit'])
    fade = 1 - .5 * r / 27.0
    T.lift(on & (np.abs(d) < .9) & (vn(XX / 3.0, YY * 1.7, 1.0, 81) > .25), 2.6 * fade)
    T.lift(on & (np.abs(d + 1.8) < .8), -.8)


def steam(im, art, p):
    """Steam from the pot: one soft column that leans away from the cook and thins as it rises; it ends below the boatwoman and her pole."""
    w, a = PLAN[art]['kit'], at_pose(KITCHEN_X, p)
    foot = w - 11
    u = (foot - YY) / (12.0 if art else 5.0)
    t = 2 * np.pi * p / BEATS
    mid = a + 4.5 - (2.5 if art else 0) * u - (1.2 if art else .6) * np.sin(3.2 * u - 2 * t)
    half = 1.2 + 2.0 * u
    k = np.clip(1.25 - np.abs(XX - mid) / half, 0, 1) * np.clip(1.1 - u, 0, 1) * (u >= 0)
    k = np.round(k * 5) / 5 * .68
    c = np.array(rgb('#E8E6DA'), float)
    im += (c - im) * k[..., None]


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        water(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    M, F, K = marimba_boat(art, p), family_boat(art, p), kitchen_boat(art, p)
    near = np.zeros((N, N), bool)
    for B in (F, K):
        for dx in range(-3, 4):
            near |= shifted((B.step >= 0) & (B.isa('mx_skin', 'mx_hair') | (YY > P['near'] - 8)), dx, 0)
    near |= YY >= P['near']
    mirror(T, M, P['far'], art, [(0, 0), (2, 2), (4, 8), (6, 12), (7, 17), (12, 23)], near)
    wake(T, art, p)
    stack(T, M)
    pole(T, art, p)
    mirror(T, F, P['near'], art, [(0, 0), (3, 3), (5, 6), (7, 11), (8, 20), (14, 27)] if art else [(0, 0), (1, 3), (2, 9), (2.1, 20), (5, 26)])
    mirror(T, K, P['kit'], art, [(0, 0), (2, 2), (4, 6), (5, 13), (10, 18)] if art else [(0, 0), (1, 1), (2, 14), (4, 18)])
    stack(T, F)
    stack(T, K)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flower boats')


if __name__ == '__main__':
    skies = {'hazy morning': [(y, pk.shade('mx_softmorning', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
