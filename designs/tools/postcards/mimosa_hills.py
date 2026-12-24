"""mimosa-hills: on a path high above the sea the best branch of mimosa slips out of a picker's hand and snows on a dozing donkey, which sneezes; France, on a 64x64 LED panel.

The picture. A stone path runs along a steep hillside near Bormes on a clear, mild morning in early February. Mimosa trees in full bloom frame it: hanging plumes of yellow with grey-green feathery leaf and dark branches between them, lit from the upper left and olive below. Between the trees the slope falls away to a deep blue sea with one small white sail, a second hillside with a few roofs across
the bay, and low islands on the horizon. A grey donkey in a halter, a willow pannier of cut branches on its near flank, dozes on the path; beside it stands a basket, nearly full, and a picker in a violet waistcoat reaches for a bough overhead.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). On tiptoe the picker has got hold of the best branch and pulls it down with both hands, knees bent. It slips. The bough springs up and lets go a shower of blossom; the picker ducks, too late. Then both stand there dusted yellow, the donkey still asleep. One ear, both ears: it wakes, looks at the picker, lifts its nose higher
and higher, and sneezes into the basket. The blossom flies off its neck and off the picker's hair, and the topmost sprig hops out of the basket, turns over in the air and is caught. The picker lays it back where it was, looks up, and stretches for the best branch once more. The donkey's head sinks and its eyes close.

How the loop closes. The branch is never picked, so the want is still there and the picker reaches again. The only thing that leaves its place, the sprig, is caught and put back in full view. The bough swings back to the place it hangs in. The yellow that fell is blown off by the sneeze and leaves on the air. The boat goes about once and sails back over the same water. The few puffs rolling
along the path cross the panel exactly once.

Time. Only one large thing moves in a pose: the bough before the picker lets go, the donkey's head before the picker leans back, the donkey's head before the hands close on the sprig. So less than a twentieth of the panel jumps in brightness in one step.

The face. The horizon lies on row 4, so the clock and date stand on plain deep blue sea with the light text pair, and nothing changes at x 10-54 above row 28. The tree keeps to the right edge above that row, the sail to the left below it. The art lowers the horizon to row 9 and opens the bay and the hillside on the left. Both versions share the figures and the tale.

Facts, from written sources (the tourist offices of Bormes-les-Mimosas and the Cote d'Azur, a flora and a veterinary page on silver wattle). Mimosa flowers on this coast from January to March, the silver wattle from December to March with its peak in February. A Western Australian flora calls the plant possibly toxic to stock, and a veterinary page warns of it for horses, since it can hold cyanogenic compounds. So the donkey never eats it,
and its mouth never touches a branch.

Sizes. The picker is 22 to 24 px, about 14 px to the metre. The donkey is 17 px at the withers, 1.2 m, and as long in the body; awake, its poll is 7 px above the back and its ears add 7. The basket is 8 px wide, 0.55 m. The sail and its hull are 6 px high, a boat of some 10 m seen from about 150 m, nearer than far below would put it, so that it reads.

Where it departs from them. A plume of blossom is drawn about three times its size, and a single puff, less than a centimetre in life, is one pixel. A sneeze would not lift a branch. The donkey stands loose, with no lead rope on its halter.

New here: `billow`, `crown`, `sprays` with `PLUME` and `BLOOM` (mimosa), `limb`, `path`, `sail`, `donkey` (one body, five drawings of neck and head), `modelled` (light on a coat), `dusted` (blossom that lies on whatever is uppermost), `basket`, `arm`; ramps fr_donkey, fr_wicker, fr_winterblue.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mimosa-hills'
FRAMES, SPEED = 48, 200
META = {"title": "Mimosa Hills", "category": "nature",
        "description": "A mild February morning above the sea near Bormes: the best branch of mimosa slips out of the picker's hand, and the donkey dozing below wakes up yellow, with a tickle in its nose. "
                       "#mimosa #donkey #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'fr_mediterranean': pk.make_ramp(['#0A1E4C', '#123A78', '#1E5CA2', '#3E8CBE', '#86BED2', '#E6F0E2']),
    'fr_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'fr_pastelwall': pk.make_ramp(['#5A3444', '#925052', '#C67A62', '#E6A47E', '#F6CCA8', '#FEECD4']),
    'fr_mimosa': pk.make_ramp(['#5A4A1C', '#967618', '#CEA41C', '#F2CC30', '#FCE468', '#FFF8BC']),
    'fr_mimosaleaf': pk.make_ramp(['#16302C', '#2C4E42', '#4C705A', '#76967A', '#A8BEA0', '#DCE4CC']),
    'fr_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'fr_donkey': pk.make_ramp(['#241C28', '#4A3E48', '#766A6C', '#A0948E', '#CEC4B6', '#F4ECDC']),
    'fr_wicker': pk.make_ramp(['#38201A', '#6A4024', '#9A6834', '#C6924C', '#E6C07A', '#FAE8B6']),
    'fr_winterblue': pk.make_ramp(['#1C4A8C', '#3470AE', '#5C98C8', '#8CBCD8', '#BEDCE2', '#F2F0DC']),
    'fr_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'fr_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'fr_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'fr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'fr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'fr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'fr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'fr_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('fr_mediterranean', 'fr_winterblue')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version
# hor: the row of the sea's horizon; cape: how far the headland across the bay is moved down; sail: the row of its waterline
PLAN = {
    True: dict(hor=9, cape=0, sail=28),
    False: dict(hor=4, cape=None, sail=34),
}


# ---- blossom

def billow(T, x, y, rx, ry, step, seed, lean=0.0):
    """One hanging spray of blossom: an ellipse with a frayed edge, light on its upper left and olive below."""
    u, v = (XX + 0.5 - x) / rx, (YY + 0.5 - y) / ry
    u = u - lean * v
    d = np.hypot(u, v)
    fray = _hash(XX, YY, seed)
    on = d < 0.80 + 0.34 * fray
    s = step - 1.9 * v - 0.9 * u + 1.3 * (_hash(XX, YY, seed + 5) - 0.5)
    T.put(on, 'fr_mimosa', np.clip(s, 0.4, 8.8))


def crown(T, x, y, rx, ry, n, seed, low=1.6, high=5.6, size=1.0, clip=None, gap=0.30, root=None):
    """A mimosa tree's head: dark feathery leaf first, then separate sprays from the back to the front, so that leaf and branch show between them."""
    C = Tones()
    u, v = (XX + 0.5 - x) / rx, (YY + 0.5 - y) / ry
    rag = vn(XX + 40, YY + 9, 3.2, seed + 1)
    leaf = np.hypot(u, v) < 0.72 + 0.34 * rag
    C.put(leaf, 'fr_mimosaleaf', whole(1.5 + 2.4 * _hash(XX, YY // 2, seed) - 1.2 * v))
    R = []
    for i in range(n):
        a, r = i * 2.39996 + seed, ((i + 0.5) / n) ** 0.5
        bx, by = r * np.cos(a), r * np.sin(a)
        j = [float(_hash(i, k, seed)) for k in range(4)]
        R.append((by + 0.25 * j[0], bx, by, j))
    for _, bx, by, j in sorted(R):
        if j[3] < gap:                                                     # a gap: leaf and branch show
            continue
        lit = low + (high - low) * np.clip(0.5 - 0.50 * by - 0.24 * bx, 0, 1) + 0.9 * (j[1] - 0.5)
        if j[1] > 0.45:                                                     # feathery leaf hanging out from under the spray
            lx, ly = int(x + bx * rx * 0.92 - 1 + 3 * j[2]), int(y + by * ry * 0.92 + 2 + size * j[2])
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (1, 1), (2, 1), (-1, 0), (0, 1))[:3 + int(4 * j[0])]):
                C.dot(lx + dx, ly + dy, 'fr_mimosaleaf', 4.6 - 0.5 * k - 1.2 * max(0, by))
        billow(C, x + bx * rx * 0.92, y + by * ry * 0.92, size * (1.9 + 1.4 * j[1]), size * (1.3 + 0.9 * j[2]), lit, seed * 31 + int(j[0] * 1000), lean=0.35 * (j[2] - 0.5))
    if root is not None:                                                    # dark branches, seen only where no blossom hangs before them
        B = Tones()
        for i in range(6):
            a = 0.4 + i * 1.05 + 0.5 * float(_hash(i, 1, seed))
            mid = (x + 0.35 * rx * np.cos(a), y + 0.45 * ry * np.sin(a))
            limb(B, [root, mid, (x + 0.95 * rx * np.cos(a), y + 0.9 * ry * np.sin(a))], 1, step=2.4)
        seen = (B.step >= 0) & C.isa('fr_mimosaleaf') & (C.step >= 0)
        near = np.zeros_like(seen)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            near |= shifted(seen, dx, dy)
        C.put(seen & near, 'fr_oakbark', 2.8)
    full = C.step >= 0
    rim = (shifted(full, 1, 0) | shifted(full, -1, 0) | shifted(full, 0, 1) | shifted(full, 0, -1)) & ~full
    C.put(full & (shifted(rim, 1, 0) | shifted(rim, -1, 0)) & C.isa('fr_mimosa') & (_hash(XX, YY, seed + 3) > 0.72), 'fr_mimosaleaf', 4.2)
    beyond = (shifted(rim, 1, 0) | shifted(rim, -1, 0) | shifted(rim, 0, 1)) & ~full & ~rim
    C.put(beyond & (_hash(XX, YY, seed + 4) > 0.80), 'fr_mimosa', high - 1.0)
    on = C.step >= 0
    if clip is not None:
        on &= clip
    for i, name in enumerate(C.names):
        m = on & (C.name == i)
        T.put(m, name, C.step)


def limb(T, pts, wide, name='fr_oakbark', step=3.0):
    """A branch through (x, row) points, `wide` px thick, lit on its upper left."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for k in range(wide):
                horizontal = abs(x1 - x0) > abs(y1 - y0)
                T.dot(int(x) + (0 if horizontal else k), int(y) + (k if horizontal else 0), name, step + (1.6 if k == 0 else -0.6))


# a hanging plume of blossom with its feathery leaf: Y lit, y yellow, o gold, d olive, g leaf, G dark leaf
PLUME = [
    ['..gGo...', '.gyYyo..', '.yYyoyd.', 'gyyoYyd.', '.oydyo..', '..yo.dg.', '..o.....'],
    ['..Gg.g..', '.oYyyG..', 'yYyoYy..', '.yydyyo.', '.d.yYod.', 'g..oy...', '....o...'],
    ['.gG..', 'yYyo.', 'YyYyd', '.yody', '.oy..', '..o..'],
    ['..gg...', '.yYoG..', 'yYyyyo.', 'oyod.d.', '.dy....', '..o....'],
]
BLOOM = dict(Y=('fr_mimosa', 7.4), y=('fr_mimosa', 5.8), o=('fr_mimosa', 3.8), d=('fr_mimosa', 1.8), g=('fr_mimosaleaf', 5.0), G=('fr_mimosaleaf', 2.6))


def sprays(T, places):
    """Single plumes hung on branches: (column, first row, drawing, how much lighter or darker)."""
    for x, y, k, by in places:
        T.sprite(PLUME[k], x - 3, y + len(PLUME[k]) - 1, {c: (n, max(0.4, v + by)) for c, (n, v) in BLOOM.items()})


# ---- the hillside, the bay and the sail

def water(T, art, p):
    P = PLAN[art]
    h = P['hor']
    far = np.clip(1 - (YY - h) / (26.0 if art else 34.0), 0, 1)
    s = np.maximum((2.8 if art else 3.85) + (2.4 if art else 0.4) * far ** 1.4, 0 if art else 4.0)
    T.put(YY >= 0, 'fr_winterblue', np.interp(YY, [0, h], [5.0, 8.6] if art else [4.4, 6.4]))
    swell_ = pvn(XX / 8.0, YY / 1.0 + 7, 8, 3)
    long_ = (0.0 if not art else 0.5) * (swell_ > 0.72)
    s = s + long_ * (YY > h + 1)
    T.put(YY >= h, 'fr_mediterranean', whole(s, 4))
    if not art:
        T.put(box(6, 3, 15, 3) | box(9, 2, 13, 2), 'fr_hillside', 5.8)
    else:                                                                   # the islands off the coast, low and long
        top = curve([(30, h), (34, h - 1.2), (39, h - 2.2), (44, h - 1.6), (50, h - 1.0), (58, h)], XX)
        T.put((YY >= top) & (YY < h) & (XX > 30) & (XX < 58), 'fr_hillside', 5.6)
        T.put((YY >= h - 1) & (YY < h) & (XX > 23) & (XX < 28), 'fr_hillside', 6.0)


def cape(T, art):
    """The next hillside across the bay: dark woods with mimosa in drifts and a few roofs, falling to a low rocky foot."""
    if PLAN[art]['cape'] is None:
        return
    dy = PLAN[art]['cape']
    top = curve([(-1, 12), (5, 13.4), (9, 15.6), (13, 16.4), (17, 19.4), (20, 21.4), (24, 23.6)], XX) + dy
    foot = 24.6 + dy - 0.05 * XX
    on = (YY >= np.round(top)) & (YY < foot) & (XX < 25)
    slope = vn(XX, YY * 1.6, 3.0, 12)
    T.put(on, 'fr_mimosaleaf', whole(2.4 + 1.6 * slope + 0.7 * (YY < top + 1.5), 2))
    drift = on & (vn(XX + 3, YY * 1.7, 3.4, 21) > 0.56) & (YY < foot - 1.5)
    T.put(drift, 'fr_mimosa', whole(2.2 + 1.8 * vn(XX, YY, 1.4, 4), 2))
    T.put(on & (YY >= foot - 1), 'fr_honeystone', 3.4)
    T.put(shifted(on, 0, 1) & ~on & (XX < 23), 'fr_mediterranean', 1.4)
    for x, y in ((9, 20), (13, 22), (16, 21)):                              # roofs among the trees
        T.put(box(x, y + dy, x + 1, y + dy), 'fr_cloth_rust', 5.6)
        T.put(box(x, y + 1 + dy, x + 1, y + 1 + dy), 'fr_pastelwall', 7.6)


SAILX = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0]


def sail(T, art, p):
    x, y = (27 if art else 4) + SAILX[p], PLAN[art]['sail']
    east = p < 16
    rows = ['...a...', '...ab..', '..aab..', '..aabb.', '.aaabb.', '.hhhhh.']
    on = dict(a=('fr_cloth_white', 9.6), b=('fr_cloth_white', 4.2), h=('fr_mediterranean', 0.6))
    T.sprite(rows, x, y, on, flip=not east)
    for i in (range(-2, 1) if east else range(6, 9)):
        T.dot(x + i, y, 'fr_mediterranean', 6.2)


def hill(T, art):
    """The near slope falling to the sea: heads of mimosa one below another, darker leaf between."""
    if art:
        crown(T, 1, 26, 8, 9, 30, 3, 1.4, 6.6, 0.85, gap=0.34, root=(-3, 34))
        sprays(T, [(7, 19, 0, 0.2), (8, 25, 1, -0.8), (3, 29, 2, -1.2)])
    scrub = (YY >= curve([(12, 48.6), (20, 50.0), (28, 51.4), (36, 51.0), (44, 50.2), (54, 48.0), (63, 46)], XX) + 1.6 * vn(XX, YY * 0, 2.6, 8)) & (XX > 10)
    T.put(scrub, 'fr_mimosaleaf', whole(2.5 + 3.0 * vn(XX, YY * 1.7, 2.2, 15) ** 1.4 + 0.9 * (_hash(XX, YY, 2) > 0.8)))
    for pts in ([(51, 58), (52, 52), (55, 46)], [(53, 53), (49, 48)], [(17, 58), (18, 55)], [(12, 58), (13, 51)]):
        limb(T, pts, 1, step=2.6)
    sprays(T, [(54, 43, 2, 0.2), (50, 47, 3, -0.4), (55, 48, 0, -0.8), (51, 52, 1, -1.4), (55, 54, 2, -1.6), (20, 53, 1, 0.2), (12, 50, 3, -1.0), (16, 53, 2, -1.6)])
    crown(T, 3, 47, 12, 12, 50, 7, 1.4, 6.8, 0.9, gap=0.34, root=(2, 60), clip=YY >= 46)


def path(T, art):
    """Flat stones of unlike shape laid along the slope, grass in the joints, with fallen blossom."""
    top = curve([(0, 57), (14, 57.6), (30, 58.4), (46, 58.0), (63, 57.2)], XX)
    on = YY >= np.round(top)
    d = np.stack([np.hypot((XX - x) / 1.7, YY - y) for x, y, _ in STONES])
    o = np.sort(d, 0)
    which = np.argmin(d, 0)
    tone = np.array([t for _, _, t in STONES])[which]
    row = np.array([y for _, y, _ in STONES])[which]
    joint = (o[1] - o[0] < 0.72)
    T.put(on, 'fr_honeystone', whole(tone + 1.2 + np.clip(row - YY, -1, 1) * 0.8, 2))
    T.put(on & joint, 'fr_honeystone', 1.6)
    T.put(on & joint & (_hash(XX, YY, 6) > 0.6), 'fr_mimosaleaf', 3.2)
    T.put((YY == np.round(top)) & (_hash(XX, YY * 0, 9) > 0.45), 'fr_mimosaleaf', 3.8)
    for x, y, s in LITTER:
        T.dot(x, y, 'fr_mimosa', s)


STONES = [(1, 59, 4.6), (9, 58.6, 5.2), (17, 59.4, 4.4), (25, 59.6, 5.2), (33, 60, 4.6), (41, 59.4, 5.0), (49, 59.8, 4.4), (57, 59, 4.6), (64, 60, 4.0),
          (4, 63.4, 4.4), (13, 63, 5.0), (22, 63.8, 4.2), (30, 64, 4.8), (38, 63.6, 4.4), (46, 63.8, 5.0), (54, 63.2, 4.2), (62, 64, 4.4)]
LITTER = [(2, 59, 6), (3, 59, 4), (12, 62, 6), (13, 63, 4.6), (18, 60, 5), (25, 62, 6.4), (24, 63, 4), (33, 63, 5.4), (41, 61, 6), (42, 61, 4.4), (47, 62, 6.4), (53, 60, 5), (56, 58, 6), (57, 59, 4.6), (58, 62, 6.4), (59, 62, 4.8), (61, 60, 5.4)]


# ---- the tree at the right and the bough that will not be picked

BEND = [6, 6, 6, 7, 8, 9, 9, 5, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 5]     # rows by which the hand holds the bough's tip down
HANG = [(36, 32, 2), (38, 31, 0), (42, 30, 3), (46, 31, 1), (51, 30, 0)]                 # where each plume hangs: column, row at rest, drawing


def bent(x, b):
    t = np.clip((57 - x) / 22.0, 0, 1)
    return b * t ** 1.5


def tree(T, art):
    limb(T, [(59, 63), (58, 52), (59, 44), (57, 36), (60, 26), (61, 12), (62, -2)], 4, step=2.8)
    bark = T.isa('fr_oakbark')
    T.lift(bark, 1.3 * (vn(XX * 2.2, YY, 2.4, 31) - 0.5) + 1.3 * (bark & ~shifted(bark, 1, 0)))
    if art:
        limb(T, [(59, 28), (50, 18), (40, 12)], 1, step=2.4)
        crown(T, 58, 9, 15, 11, 74, 17, 1.4, 7.6, 0.85, gap=0.34, root=(61, 26))
        crown(T, 62, 24, 8, 7, 26, 19, 1.2, 6.2, 0.85, gap=0.34, root=(59, 34))
        sprays(T, [(43, 3, 2, 0.6), (44, 10, 1, 0.2), (48, 17, 3, -0.4), (53, 20, 0, 0.0), (57, 27, 2, -0.8)])
    else:
        side = XX >= 55
        crown(T, 64, 6, 7, 10, 30, 17, 1.6, 7.2, clip=side)
        crown(T, 65, 22, 8, 7, 24, 19, 1.4, 6.4, clip=side)
        sprays(T, [(58, 1, 2, 0.6), (60, 13, 1, 0.4), (59, 19, 0, 0.0)])
    sprays(T, [(62, 31, 1, -0.4), (59, 34, 2, 0.0), (62, 37, 0, -1.0), (60, 41, 3, -1.4)])


def bough(T, art, p):
    b = BEND[p]
    pts = [(x, 29.4 + 0.012 * (x - 48) ** 2 * (x > 48) + bent(x, b)) for x in (58, 54, 50, 46, 42, 38, 36)]
    limb(T, pts, 1, step=2.2)
    for x, y, k in HANG:
        T.sprite(PLUME[k], x - 3, int(round(y + bent(x, b))) + len(PLUME[k]) - 2, BLOOM)


# ---- the donkey (its nose to the right)

# The body is a level barrel, as long as it is high; each of the five drawings below it holds neck and head, from the withers on.
BODY = ['....lllllllllllll...',
        '..tlmmmmmmmmmmmmmm..',
        '.tmmmmmmmmmmmmmmmmm.',
        '.tmmmmmmmmmmmmmmmmmm',
        '.tmmmmmmmmmmmmmmmmmm',
        '.tmmmmmmmmmmmmmmmmmm',
        '.tmmmmmmmmmmmmmmmmm.',
        '.T.mmmmmmmmmmmmmmm..',
        '.T.mmmmbbbbbbmmmmm..',
        '.T.smmmbbbbbmmmms...',
        '.T.s.mm.bbb..mm.s...',
        '...s.mm......mm.s...',
        '...s.mm......mm.s...',
        '...s.mm......mm.s...',
        '...s.mm......mm.s...',
        '...S.mm......mm.S...',
        '...K.kk......kk.K...']
WAKE = ['......ee...ee.......',
        '......eie..eie......',
        '......eie..eie......',
        '.......eie.eie......',
        '.......eie.ee.......',
        '.......eie.ee.......',
        '........emmem.......',
        '.......rhmmmmm......',
        '......rmhmmmmmm.....',
        '.....rmmhmoxmmmm....',
        '....rmmmhmxmmmhm....',
        '...rmmmmmhmmmhwwww..',
        '..rmmmmmmhmmmhwwNww.',
        '.rmmmmmmm.hhhhwwwww.',
        'rmmmmmmmm...smwwww..',
        'mmmmmmmmm.....uuw...',
        'mmmmmmmm............']
DOZE = ['...ee...............',
        '....eie......ee.....',
        '.....eie....eie.....',
        '......eie..eie......',
        '....rrmeemmeem......',
        '..rrmmmmhmmmmmm.....',
        'rrmmmmmmhmmmmmmm....',
        'mmmmmmmmhmmccmmm....',
        'mmmmmmmmshmmmmmmm...',
        'mmmmmmmm..hmmmmhm...',
        'mmmmmmm....hmmhmm...',
        '............hhmmmm..',
        '............smmwww..',
        '.............wwwwww.',
        '.............wwwNww.',
        '..............uuww..']
BACK = ['................www.',
        '..............hmwNww',
        '.............mmhwwww',
        '...........mmmmhu...',
        '..........mmmmmhuww.',
        '.........mccmmmhww..',
        '.eeiee..mmmmmmmhm...',
        '...eiieehmmmmmhm....',
        '.....eeemhhhhh......',
        '....ermmmmmmm.......',
        '....rmmmmmmmm.......',
        '...rmmmmmmmm........',
        '..rmmmmmmmmm........',
        '.rmmmmmmmmm.........',
        'rmmmmmmmmm..........',
        'mmmmmmmm............']
SNEEZE = ['.........ee.....ee..',
          '.........eie...eie..',
          '.........eie..eie...',
          '..........eie.eie...',
          '..........eieeie....',
          '...........eeee.....',
          '..rrrrrmmhmmmmm.....',
          'rrmmmmmmmhmmmmmm....',
          'mmmmmmmmmhmccmmhm...',
          'mmmmmmmmmmhmmmhmmm..',
          'mmmmmmmmsmmhmhmmwww.',
          'mmmmmmm...smhmmwwNww',
          'mmmmmm......smmwwwww',
          '.............smwuuw.',
          '...............www..']
FLAP = ['...ee.........ee....',
        '...eiee......eie....',
        '....eiiee...eie.....',
        '......eieeeeee......',
        '..rrrrrmmhmmmmm.....',
        'rrmmmmmmmhmmmmmm....',
        'mmmmmmmmmhmccmmhm...',
        'mmmmmmmmmmhmmmhmmm..',
        'mmmmmmmmsmmhmhmmwww.',
        'mmmmmmm...smhmmwwNww',
        'mmmmmm......smmwwwww',
        '.............smwuuw.',
        '...............www..']
COAT = dict(l=('fr_donkey', 6.0), m=('fr_donkey', 5.3), s=('fr_donkey', 3.0), S=('fr_donkey', 2.4), b=('fr_donkey', 4.0), t=('fr_donkey', 3.4), T=('fr_donkey', 1.2), K=('fr_donkey', 0.4), k=('fr_donkey', 0.8), r=('fr_donkey', 2.0),
            e=('fr_donkey', 3.6), i=('fr_donkey', 6.6), w=('fr_donkey', 8.6), n=('fr_donkey', 4.4), c=('fr_donkey', 0.8), o=('fr_donkey', 0.0), u=('fr_donkey', 2.0),
            N=('fr_donkey', 3.4), x=('fr_donkey', 8.6), h=('fr_cloth_rust', 3.0))
DX, DFOOT = -1, 59                                                           # the donkey's place: column of its tail, row of its hooves
#        0       3       6       9       12      15   16    17    18   19   20 21  22                       28
HEADS = ['doze'] * 15 + ['wake', 'wake', 'back', 'back', 'sneeze', 'flap', 'sneeze'] + ['wake'] * 6 + ['doze'] * 4
HEAD = dict(doze=(DOZE, 7), wake=(WAKE, 14), back=(BACK, 14), sneeze=(SNEEZE, 9), flap=(FLAP, 9))      # drawing with the neck, rows from its last row up to the hooves' row

DUST = [0] * 10 + [.25, .5, .8, 1, 1, 1, 1, 1, 1, .5, .15] + [0] * 11      # share of the back and shoulders that carries blossom


def dusted(T, on, share, seed, x0, deep=0.3):
    """Blossom lying on whatever is uppermost under it: the top pixel of a column, here and there the next one down."""
    if share <= 0:
        return
    for x in range(N):
        rows = np.nonzero(on[:, x])[0]
        if len(rows) and _hash(x - x0, 3, seed) < share:
            T.dot(x, rows[0], 'fr_mimosa', 6.4 + 1.6 * float(_hash(x - x0, 5, seed)))
            if _hash(x - x0, 9, seed) < deep:
                T.dot(x, rows[0] + 1, 'fr_mimosa', 5.0)


def modelled(T, on):
    """Light from the upper left on a coat: brighter where nothing lies above or to the left, darker at the right and lower edges."""
    coat = on & (T.step >= 4.4) & (T.step < 6.4)
    up, left = coat & ~shifted(on, 0, 1), coat & ~shifted(on, 1, 0)
    right, low = coat & ~shifted(on, -1, 0), coat & ~shifted(on, 0, -1)
    T.lift(up, 1.4)
    T.lift(coat & shifted(up, 0, 1), 0.6)
    T.lift(left & ~up, 0.8)
    T.lift((right | low) & ~up, -1.0)
    pale = on & (T.step >= 8)
    T.lift(pale & ~shifted(on, 0, -1), -2.0)
    T.lift(pale & ~shifted(on, 0, 1), 0.8)


def donkey(T, art, p):
    body = T.sprite(BODY, DX, DFOOT, COAT)
    rows, up = HEAD[HEADS[p]]
    hx = DX + 12
    head = T.sprite(rows, hx, DFOOT - up, COAT)
    modelled(T, body | head)
    ears = np.zeros_like(head)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            xx, yy = hx + i, DFOOT - up - len(rows) + 1 + j
            if ch in 'eiwNxh' and 0 <= xx < N and 0 <= yy < N:
                ears[yy, xx] = True
    # the pack: a cloth over the back, a girth, and a willow pannier hanging on the near flank with cut branches in it
    x, y = DX + 5, DFOOT - 17
    T.put(box(x, y, x + 8, y + 4), 'fr_cloth_rust', 4.4)
    T.put(box(x, y, x + 8, y), 'fr_cloth_rust', 6.4)
    T.put(box(x + 7, y + 1, x + 7, y + 10), 'fr_timber', 2.4)
    basket(T, x, y + 8, 7, 5)
    T.sprite(['..Yy...', '.yYoyYg', 'yYoyYoy', 'gYyYyoy', 'oyoyodo'], x, y + 3, BLOOM)
    dusted(T, (body | head) & ~ears & ~box(x, 0, x + 8, 63), DUST[p], 41, DX)


def basket(T, x, y, w, h):
    """A willow basket, its foot on row y: rods over and under, a light rim."""
    for j in range(h):
        for i in range(w):
            if j == h - 1 and i in (0, w - 1):
                continue
            t = 5.2 + (1.2 if (i // 2 + j) % 2 else -0.8) - 0.22 * i
            T.dot(x + i, y - h + 1 + j, 'fr_wicker', 7.6 if j == 0 else t)


# ---- the basket on the ground, and its topmost sprig

BASKET = (32, 60)
SPRIG = ['....Yy.', '..YYyoy', '.YyYoyd', 'YyoYyd.', 'yoyd.G.', '.oG....', '..G....']
HOP = {19: (39, 51), 20: (40, 44), 21: (39, 41), 22: (38, 42)}               # where the sprig is while it flies: column and row of its middle


def harvest(T, art, p):
    x, y = BASKET
    T.sprite(['..oyY.yYg', '.yYoyYyo.', 'oyodyoydo'], x - 1, y - 5, BLOOM)
    basket(T, x, y, 8, 6)
    if not 19 <= p <= 26:
        T.sprite(SPRIG, x + 1, y - 5, BLOOM)


# ---- the picker, looking left

SKIN = 6.4
FACE = {'level': ['...hhhhh....',
                  '..hhhhhhhbb.',
                  '..fshhhhhbb.',
                  '..feshhhhb..',
                  '.nfsschh....',
                  '..uffs......',
                  '...ff.......'],
        'up': ['...hhhh.....',
               '..fshhhhh...',
               '.feshhhhbb..',
               'nfsschhhbb..',
               '.uffsh.bb...',
               '..fff.......',
               '....f.......'],
        'shut': ['...hhhhh....',
                 '..hhhhhhhbb.',
                 '..fshhhhhbb.',
                 '..fzshhhhb..',
                 '.nfssshh....',
                 '..uffs......',
                 '...ff.......']}
WEAR = dict(h=('fr_hair', 2.6), b=('fr_hair', 3.4), f=('fr_skin', 7.4), s=('fr_skin', 6.4), c=('fr_skin', 5.6), e=('fr_hair', 0.2), z=('fr_skin', 3.6), n=('fr_skin', 7.6), u=('fr_skin', 4.6),
            v=('fr_cloth_plum', 4.0), V=('fr_cloth_plum', 5.4), q=('fr_cloth_plum', 2.6), w=('fr_cloth_white', 7.6), W=('fr_cloth_white', 5.0), p=('fr_denim', 4.0), P=('fr_denim', 5.4), d=('fr_denim', 2.4), k=('fr_cloth_rust', 3.0), K=('fr_cloth_rust', 1.8))
TORSO = ['.VvvvW',
         'VvvvvW',
         'VvvvqW',
         'VvvvqW',
         'VvvvqW',
         '.vvvq.',
         '.vvvq.']
LEGS = {'stand': ['.PpppD', '.PpdpD', '.PpdpD', '.Pp.pp', '.Pp.pp', '.Pp.pp', '.kk.KK', 'kkk.KK'],
        'toes': ['.PpppD', '.Pppdp', '.PpdpD', '.Ppdpp', '.Pp.pp', '..pp.pp', '..pp.pp', '..kk.KK', '.kk.KK.'],
        'crouch': ['.PppppD', 'PpppdpD', 'Pppddpp', '.Pp..pp', '.kk..KK', 'kkk..KK'],
        'step': ['.PpppD', '.PppdpD', '.Pp.dpp', 'Pp...pp', 'Pp...pp', 'pp....pp', 'kk....KK', 'kkk...KK']}
WEAR['D'] = ('fr_denim', 3.0)


def arm(T, a, b, c, far=False, hand=2):
    """An arm from shoulder a by elbow b to wrist c: a pale sleeve two px wide, a cuff and a hand."""
    for (x0, y0), (x1, y1) in ((a, b), (b, c)):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            flat = abs(x1 - x0) > abs(y1 - y0)
            for k in range(2):
                T.dot(int(round(x)) + (0 if flat else k), int(round(y)) + (k if flat else 0), 'fr_cloth_white', (6.0 if far else 8.0) - 2.4 * k)
    x, y = c
    ux, uy = np.sign(c[0] - b[0]) * (abs(c[0] - b[0]) * 2 >= abs(c[1] - b[1])), np.sign(c[1] - b[1]) * (abs(c[1] - b[1]) * 2 >= abs(c[0] - b[0]))
    for i in range(2):
        for k in range(2):
            T.dot(x + ux * (1 + i) + (k if ux == 0 or uy != 0 else 0), y + uy * (1 + i) + (k if ux != 0 and uy == 0 else 0), 'fr_skin', SKIN + 0.8 - 1.0 * k - (1.2 if far else 0))


# pose: legs, column of the body, lean of trunk and head in columns, head, near arm (elbow, wrist), far arm; arms from the shoulder in px
POSE = {
    'reach': ('toes', 43, 0, 'up', ((-5, -3), (-6, -8)), ((-6, -1), (-8, -6))),
    'pull': ('stand', 43, 0, 'up', ((-5, -2), (-6, -6)), ((-6, 0), (-8, -4))),
    'tug': ('crouch', 44, 1, 'up', ((-5, -1), (-6, -5)), ((-6, 0), (-8, -4))),
    'lost': ('step', 45, 1, 'up', ((-5, -2), (-7, -6)), ((-5, 1), (-9, -2))),
    'duck': ('crouch', 45, 0, 'shut', ((-2, 3), (-4, 2)), None),
    'look': ('stand', 45, 0, 'level', ((-1, 3), (-3, 6)), None),
    'blown': ('step', 46, 2, 'shut', ((-3, 3), (-5, 0)), None),
    'catch': ('stand', 45, 0, 'level', ((-3, 1), (-5, -2)), ((-4, 2), (-6, -1))),
    'lay': ('crouch', 43, -2, 'level', ((-3, 3), (-5, 6)), None),
}
ACT = ['reach'] * 3 + ['pull', 'pull', 'tug', 'tug', 'lost', 'lost', 'duck', 'duck', 'duck', 'duck', 'look', 'look', 'look', 'look', 'look', 'look', 'look', 'blown', 'blown', 'blown', 'catch', 'catch', 'lay', 'lay',
       'look', 'look', 'pull', 'reach', 'reach']
PDUST = [0] * 9 + [.2, .5, .8, .95, .95, .95, .95, .95, .95, .95, .95, .5, .2] + [0] * 10
PFOOT = 61


def picker(T, art, p):
    legs, x, lean, head, near, far = POSE[ACT[p]]
    L = LEGS[legs]
    hip = PFOOT - len(L)
    sh = (x + lean, hip - len(TORSO) + 2)                                    # the shoulder
    if far:
        arm(T, sh, (sh[0] + far[0][0], sh[1] + far[0][1]), (sh[0] + far[1][0], sh[1] + far[1][1]), far=True)
    on = T.sprite(L, x - 1, PFOOT, WEAR)
    for j, row in enumerate(TORSO):
        k = int(round(lean * (1 - j / (len(TORSO) - 1))))
        on |= T.sprite([row], x - 1 + k, hip - len(TORSO) + 1 + j, WEAR)
    top = hip - len(TORSO)
    h = T.sprite(FACE[head], x - 3 + lean + (1 if head == 'up' else 0), top, WEAR)
    hx = x - 3 + lean
    dusted(T, h & (XX > hx + 2), PDUST[p], 57, hx, 0.5)
    dusted(T, on & (XX >= x + lean) & ~h, PDUST[p] * 0.8, 58, x, 0.2)
    if near:
        arm(T, (sh[0] + 1, sh[1]), (sh[0] + 1 + near[0][0], sh[1] + near[0][1]), (sh[0] + 1 + near[1][0], sh[1] + near[1][1]))
    return h | shifted(h, -1, 0) | shifted(h, 1, 0)


# ---- blossom in the air

def flakes(T, art, p):
    # the shower from the bough: each puff has its own moment, place and pace, all on one light breeze from the right
    for i in range(26):
        j = [float(_hash(i, k, 77)) for k in range(4)]
        t = p - 7 - 3.0 * j[0]
        if t < 0:
            continue
        x, y = 30 + 24 * j[1] - (0.7 + 0.5 * j[2]) * t, 34 + 5 * j[3] + (2.2 + 0.8 * j[2]) * t
        if y < 60:
            T.dot(x, y, 'fr_mimosa', 6.0 + 1.6 * j[2])


def drift(T, art, p):
    """A few puffs that the breeze rolls down the path: once across the panel in a loop."""
    for x, y, s in ((8, 58, 6.6), (27, 61, 7.0), (45, 59, 6.2), (60, 62, 6.8)):
        T.dot((x - 2 * p) % 64, y - (1 if (p + x) % 8 in (3, 4) else 0), 'fr_mimosa', s)


def puff(T, art, p, keep):
    """The sneeze: what lay on the donkey flies off before its nose and is gone on the air."""
    if not 19 <= p <= 25:
        return
    t = p - 18
    for i in range(30):
        j = [float(_hash(i, k, 98)) for k in range(4)]
        if j[3] < (t - 3) / 5.0:
            continue
        d = (5 + 6 * j[0]) * t ** 0.75
        a = -0.75 + 1.0 * j[1]
        x, y = int(round(37 + d * np.cos(a))), int(round(47 + d * np.sin(a) + 0.12 * t * t))
        if 0 <= x < N and 0 <= y < N and not keep[y, x]:                    # none before the picker's face
            T.dot(x, y, 'fr_mimosa', 5.4 + 2 * j[2])


def scene(p, art):
    p %= BEATS
    T = Tones()
    water(T, art, p)
    cape(T, art)
    sail(T, art, p)
    hill(T, art)
    path(T, art)
    drift(T, art, p)
    tree(T, art)
    flakes(T, art, p)
    donkey(T, art, p)
    harvest(T, art, p)
    bough(T, art, p)
    keep = picker(T, art, p)
    if p in HOP:
        T.sprite(SPRIG, HOP[p][0] - 3, HOP[p][1] + 3, BLOOM)
    elif 23 <= p <= 26:
        T.sprite(SPRIG, *{23: (34, 46), 24: (34, 46), 25: (33, 54), 26: (33, 55)}[p], BLOOM)
    puff(T, art, p, keep)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mimosa hills')


if __name__ == '__main__':
    skies = {'deep sea': [(4, pk.shade('fr_mediterranean', 4.0)), (25, pk.shade('fr_mediterranean', 2.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
