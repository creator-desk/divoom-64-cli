"""decorah-eagle-nest: two bald eagles cannot agree where one long stick belongs in their enormous nest; near Decorah, Iowa, held for 5 February 2029, on a 64x64 LED panel.

The picture. A clear cold morning in the hills of northeast Iowa. A bare oak forks, and in the fork lies a nest as big as a car: a deep heap of hundreds of sticks, lit from the left, with snow along its rim. We look over it down a long white valley: a red barn and a white house, small as toys, a trout stream that runs dark through the snow, red cedars, bare woods and violet hills. On the rim two bald eagles, small beside their nest, have one very long stick between them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Each has an end of the stick in its bill. One pulls left, the other pulls right, and both slide along. At last they lower it onto the rim, and it lies just so. They look at it, look at each other and shut their eyes, content. Then the right one opens an eye. It takes its end up again, drags the stick a bit to the right, crumbs of snow rolling down the nest, lays it down and is content. The left one has watched the end go by; it steps after it, takes hold and pulls. And so both have an end of the stick again.

How the loop closes. The quarrel is the loop: whoever is content moves the stick, and whoever is not pulls it back, which is where it began. Stick and birds stay in view all the time and every step is walked. The snow on the rim is not used up: only crumbs fall, and they melt into the gaps between the sticks.

The face. The rim lies on row 43, so that both heads stay below row 28; clock and date stand on plain morning blue with the dark text pair, and the bare boughs keep to the edges. The tale is the same in both versions.

Facts. A raptor conservation group in Decorah, which has watched the nests for years, and a newspaper of eastern Iowa describe two of them. One, in a cottonwood by the trout hatchery, is about 6 feet across and 5 deep. The other, north of the town in a white oak above a trout stream, is up to 9 feet long, 7 wide and 5.5 deep, some 56 feet up, with an estimated weight of 2,100 pounds. That second one is the model for size, tree and valley. The group reports pairs hauling sticks in January, and eggs from the middle of February on; so there are none here yet.

Sizes. 16 px to the metre at the nest: 44 px across and 23 deep in the art (2.7 m and 1.4 m), 17 deep on the face, where the clock needs the room. The eagles are 13 px long, 0.8 m. The stick is 21 px, 1.3 m. The barn is 4 px wide and some hundreds of metres off.

Where it departs from them. Heads and bills are larger than life, or they would not be seen. The place is no real farm. Two birds that hold one stick by its two ends for this long are a joke of this picture and not an observation.

New here: the ramp ia_nest; the dark text pair on ia_clearmorning; `limb`, `wood`, `below`, `nest` with `width`, `LOOSE` and `SNOW`, `eagle` with `BODIES` and `HEADS`, `stick`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'decorah-eagle-nest'
FRAMES, SPEED = 48, 200
META = {"title": "The Big Nest", "category": "nature",
        "description": "Near Decorah, Iowa, two bald eagles work a long stick into a nest as big as a car, with snow on its rim and a red barn and a trout stream far below. A bit to the left, a bit to the right: at last it lies just so. Then one of them has another idea. "
                       "#baldeagle #iowa #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_creamsnow': pk.make_ramp(['#3E3A6C', '#6E6496', '#A494B4', '#D6C0BE', '#F4E2C6', '#FFF8E6']),
    'ia_loess': pk.make_ramp(['#382A48', '#6C5054', '#A47E56', '#D0A866', '#ECD098', '#FCF0D0']),
    'ia_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
    'ia_nest': pk.make_ramp(['#1E1630', '#44303A', '#745446', '#A88460', '#D8B888', '#F8E8C2']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_openwater': pk.make_ramp(['#060E1C', '#0E2034', '#1E3C54', '#4A6A7C', '#A89E88', '#F2DCA8']),
    'ia_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'ia_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'ia_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'ia_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ia_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'ia_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
})
# drawn in quarter steps
FINE = ('ia_creamsnow', 'ia_openwater', 'ia_clearmorning',)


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

# hor: the row where the valley's floor begins; nest: middle column, rim row, half its width at the rim, rows down to its foot
PLAN = {
    True: dict(hor=22, nest=(37, 32, 22.0, 23), sky=[(0, 1.0), (8, 2.0), (14, 3.6), (19, 5.6)]),
    False: dict(hor=35, nest=(37, 43, 22.0, 17), sky=[(0, 2.95), (12, 3.2), (24, 3.9), (28, 5.0), (33, 6.6)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def line(x0, y0, x1, y1):
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    return [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))) for i in range(n + 1)]


def limb(T, pts, wide, name, step, lit=1.8):
    """A crooked bough through points, tapering through the given widths, lit on its left side."""
    on = np.zeros((N, N), bool)
    for (a, b), (wa, wb) in zip(zip(pts, pts[1:]), zip(wide, wide[1:])):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        on |= np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= (wa + (wb - wa) * t) / 2
    T.put(on, name, whole(step + 1.2 * (vn(XX / 1.3, YY / 4.5, 1.0, 61) - .5), 2))
    T.lift(on & ~shifted(on, 1, 0), lit)
    T.lift(on & shifted(on, 1, 0) & ~shifted(on, 2, 0) & shifted(on, -2, 0), lit * .5)
    T.lift(on & ~shifted(on, -1, 0) & shifted(on, 1, 0), -1.1)
    return on


# ---- the sky, the hills and the valley far below
def sky(T, art):
    T.put(YY < 64, 'ia_clearmorning', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def valley(T, art):
    H = PLAN[art]['hor']
    # wooded hills, each range a little nearer: bare grey woods with snow showing between the trunks
    far = H - 6.2 - 1.3 * np.sin(XX / 8.0 + .6) - .7 * np.sin(XX / 3.7)
    T.put(YY >= np.round(far), 'ia_violetshade', 6.6)
    mid = H - 3.4 - 1.7 * np.sin(XX / 11.0 + 3.6) - .6 * np.sin(XX / 3.3 + 1)
    on = YY >= np.round(mid)
    T.put(on, 'ia_hillside', whole(4.6 + 1.3 * (vn(XX / 1.7, YY / 1.6, 1.0, 21) - .5), 2))
    T.lift(on & (YY < np.round(mid) + 1), .9)
    # the white floor of the valley, warm where the sun lies on it, mauve in the shade of the hills
    d = np.clip((YY - H) / (63.0 - H), 0, 1)
    floor = YY >= H + np.round(.9 * np.sin(XX / 6.0))
    soft = vn(XX / 10.0, YY / 2.6, 1.0, 5) - .5
    T.put(floor, 'ia_creamsnow', whole(5.9 - 1.7 * d + 2.6 * soft, 2))
    T.lift(floor & (YY < H + 2), -1.2)


def wood(T, x0, x1, foot, tall, name='ia_hillside', step=4.0, seed=1):
    """A strip of trees far below: a ragged top, a dark foot, the sunny side a little paler."""
    top = foot + 1 - np.round(tall * (.55 + .65 * vn(XX / 1.5, 0 * XX, 1.0, seed)) * np.clip(1.25 - np.abs((XX - (x0 + x1) / 2.0) / ((x1 - x0) / 2.0 + .6)) ** 3, 0, 1))
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    T.put(on, name, step)
    T.lift(on & ~shifted(on, 0, 1), 1.3)
    T.lift(shifted(on, 1, 1) & ~on & T.isa('ia_creamsnow'), -1.4)


def below(T, art):
    """The trout stream in its bends, the farm above its bank, and woods along both."""
    path = STREAM[art]
    ys = [y for y, x, w in path]
    cx, wd = np.interp(YY, ys, [x for y, x, w in path]), np.interp(YY, ys, [w for y, x, w in path])
    on = (np.abs(XX + .5 - cx) <= wd / 2) & (YY >= ys[0]) & (YY <= ys[-1])
    T.lift(shifted(on, 0, -1) & ~on & T.isa('ia_creamsnow'), 1.6)               # the sunny lip of the far bank, the shade of the near one
    T.put(on, 'ia_openwater', whole(4.8 - .5 * (YY - ys[0]) / (64.0 - ys[0]) + 1.0 * (vn(XX / 2.6, YY, 1.0, 9) > .62), 2))
    T.lift(on & ~shifted(on, 1, 0), -1.4)
    for w in WOODS[art]:
        wood(T, *w)
    for x, y, h in FIRS[art]:                                                   # red cedars, small with distance
        for j in range(h):
            w = e = int(j > 0) + int(h > 3 and j >= h - 1 - h // 5)              # one wide at the tip, then three, then five
            T.put(box(x - w, y - h + 1 + j, x + e, y - h + 1 + j), 'ia_cedar', 3.0)
            T.dot(x - w, y - h + 1 + j, 'ia_cedar', 4.8)
            T.dot(x + e, y - h + 1 + j, 'ia_cedar', 2.4)
        T.lift(box(x, y + 1, x + 3, y + 1) & T.isa('ia_creamsnow'), -1.6)
    x, y = FARM[art]                                                            # the foot of the barn's left corner
    T.put(box(x - 1, y + 1, x + 8, y + 1), 'ia_creamsnow', 2.6)
    T.put(box(x + 5, y - 2, x + 6, y), 'ia_cloth_white', 7.0)                   # the white house
    T.put(box(x + 5, y - 3, x + 7, y - 3), 'ia_slateroof', 3.4)
    T.put(box(x + 7, y - 2, x + 7, y), 'ia_cloth_white', 3.6)
    T.put(box(x, y - 2, x + 3, y), 'ia_barnred', 5.0)                           # the red barn under its white roof
    T.put(box(x + 3, y - 2, x + 3, y), 'ia_barnred', 3.0)
    T.put(box(x - 1, y - 3, x + 3, y - 3), 'ia_creamsnow', 7.6)
    T.put(box(x, y - 4, x + 2, y - 4), 'ia_creamsnow', 8.6)
    T.put(box(x + 1, y - 1, x + 1, y), 'ia_barnred', 1.6)


STREAM = {True: [(31, 11, 1.0), (35, 6, 1.4), (39, -2, 1.8), (43, -1, 2.4), (49, 10, 3.0), (56, 19, 3.6), (64, 16, 5.0)],
          False: [(42, 10, 1.0), (45, 7, 1.4), (49, -2, 1.8), (53, 0, 2.4), (59, 11, 3.2), (64, 17, 4.4)]}
FIRS = {True: [(9, 45, 3), (12, 46, 3), (2, 49, 4), (1, 60, 5), (6, 62, 5), (10, 58, 4), (28, 63, 5), (51, 60, 4), (56, 62, 5), (61, 59, 5)],
        False: [(9, 53, 3), (2, 55, 3), (1, 62, 4), (6, 63, 4), (23, 63, 4), (57, 62, 4), (62, 60, 4)]}
FARM = {True: (2, 31), False: (1, 43)}
WOODS = {True: [(0, 5, 25, 2.4, 'ia_hillside', 3.4, 1), (0, 6, 36, 1.6, 'ia_cedar', 3.6, 4), (11, 15, 40, 2, 'ia_hillside', 3.4, 5), (0, 9, 53, 3.4, 'ia_hillside', 3.2, 7), (24, 33, 60, 3.4, 'ia_hillside', 3.0, 9), (50, 63, 52, 3.4, 'ia_hillside', 3.2, 10)],
         False: [(0, 4, 38, 2, 'ia_hillside', 3.4, 1), (0, 5, 48, 1.6, 'ia_cedar', 3.6, 4), (0, 6, 61, 3.4, 'ia_hillside', 3.2, 7), (22, 32, 63, 3, 'ia_hillside', 3.0, 9)]}


# ---- the tree: a trunk that forks under the nest, one thick limb to each side of it
BOUGHS = {True: [([(41, 64), (39, 53)], [12, 14]), ([(40, 68), (42, 60), (54, 52), (60, 42), (61, 28), (61, 13), (64, -2)], [11, 10, 8, 6.4, 5, 3.8, 3]),
                 ([(40, 63), (33, 57), (21, 50), (14, 40), (11, 30), (9, 20), (5, 10), (3, -2)], [9, 8, 6.4, 4.6, 3.4, 2.8, 2.2, 1.4]),
                 ([(61, 24), (56, 12), (56, 3), (53, -2)], [2.6, 1.8, 1.3, 1]), ([(61, 16), (66, 9)], [2, 1.4]), ([(9, 20), (13, 10), (12, 2)], [1.7, 1.2, 1]), ([(6, 13), (0, 8)], [1.4, 1])],
          False: [([(41, 68), (39, 59)], [12, 14]), ([(40, 70), (41, 66), (46, 60), (56, 51), (61, 39), (60, 24), (63, 6), (64, -2)], [11, 10, 8, 6, 4.6, 3.4, 2.4, 2]),
                  ([(40, 68), (32, 60), (20, 54), (12, 44), (9, 34), (6, 24), (3, 8), (4, -2)], [8, 7.4, 5.4, 3.8, 2.6, 2, 1.4, 1]),
                  ([(60, 24), (57, 14), (58, 4), (57, -2)], [1.8, 1.4, 1, 1]), ([(7, 27), (0, 19)], [1.4, 1])]}


def tree(T, art):
    for pts, wide in BOUGHS[art][::-1]:
        limb(T, pts, wide, 'ia_oakbark', 4.0)


# ---- the nest
def width(v):
    """Half the nest's width as a share of the rim's, v from rim to foot: steep sides above, drawn in below."""
    return 1 + .06 * np.sin(np.pi * np.clip(v * 2.0, 0, 1)) - .56 * np.clip(v, 0, 1) ** 2.6


def nest(T, art):
    """A great deep basket of sticks: dark gaps first, then sticks laid flat or slanting from the bottom up, each lit above with its own shade below it. The light falls from the upper left and the heap rounds away from it."""
    cx, rim, half, deep = PLAN[art]['nest']
    v = np.clip((YY - rim) / deep, 0, 1)
    u = (XX - cx) / half
    rag = 2.2 * (vn(YY / 1.2, 0 * XX, 1.0, 71) - .5)
    heap = (np.abs(XX - cx) <= half * width(v) + rag - 1) & (YY >= rim) & (YY <= rim + deep - 3 * vn(XX / 2.2, 0 * XX, 1.0, 72))
    hollow = (np.hypot(u / .97, (YY - rim + .6) / 3.4) <= 1) & (YY >= rim - 3)                      # the open top, dry grass in it, seen a little from above
    T.put(hollow, 'ia_nest', 2.6)
    T.put(np.hypot(u / .84, (YY - rim + .6) / 2.4) <= 1, 'ia_loess', whole(2.0 - .7 * u + 1.8 * (vn(XX / 1.7, YY, 1.0, 3) - .5), 2))
    T.put(heap, 'ia_nest', whole(np.clip(1.5 - .5 * u - .5 * v, .5, 4), 2))
    r = np.random.RandomState(12 if art else 15)
    many = 92 if art else 64
    for i in range(many):
        a, b, turn, n, tone = r.rand(5)
        q = 1 - i / float(many)
        y = rim + 1 + (deep - 2) * q ** 1.1 + b
        wide = half * width((y - rim) / deep)
        x = cx + (2 * a - 1) * wide * .9
        way = 1 if vn(x / 7.0, y / 4.5, 1.0, 81) > .5 else -1                   # neighbours lie the same way, patches lie across each other
        ang = np.radians(way * (6 + 30 * turn) - 10 * (x - cx) / half)
        n = 7 + 9 * n
        dx, dy = np.cos(ang) * n / 2, np.sin(ang) * n / 2
        s = 4.9 + 3.4 * (tone - .4) - 1.7 * (x - cx) / half - 1.7 * max(0, (y - rim) / deep - .15)
        run = [(i_, j) for i_, j in line(x - dx, y - dy, x + dx, y + dy) if 0 <= i_ < N and rim <= j <= rim + deep]
        fat = tone > .55                                                        # the thicker ones are two rows deep
        for i_, j in run:
            for k in (1, 2)[:1 + fat]:
                if j + k < N and heap[j + k, i_]:
                    T.dot(i_, j + k, 'ia_nest', max(.5, .3 * s - .4) if k == 1 + fat else .66 * s)
        for i_, j in run:
            T.dot(i_, j, 'ia_nest', np.clip(s, 1.6, 8.4))
    for a, q, dx, dy, s in LOOSE:                                               # loose ends that stick out of it
        x, y = cx + a * half * width(q), rim + q * deep
        for i_, j in line(x, y, x + dx, y + dy):
            T.dot(i_, j, 'ia_nest', s)
    # snow along the rim: cushions of unlike length and height, sticks through the gaps
    top = np.interp(XX, [cx + half * a for a, h in SNOW], [h for a, h in SNOW])
    edge = rim + np.round(.45 + .6 * np.sin(XX / 9.0 + 2.4))
    on = (YY <= edge + 1) & (YY > edge + 1 - np.round(top)) & (top > .5)
    T.put(on, 'ia_creamsnow', whole(7.8 - 1.7 * u, 2))
    T.lift(on & ~shifted(on, 0, -1), -2.4)


LOOSE = [(-.9, .22, -5, 2, 6.0), (-.9, .5, -4, -2, 5.0), (.92, .16, 5, -2, 4.4), (.92, .42, 4, 2, 3.4), (.9, .66, 5, 0, 3.0), (-.85, .78, -4, 2, 3.6), (.5, .97, 4, 3, 2.6), (-.4, .97, -3, 3, 3.0)]     # from (across, down), columns and rows, tone
SNOW = [(-1.0, 0), (-.97, 2), (-.84, 3), (-.7, 3), (-.64, 2), (-.6, 0), (-.56, 0), (-.5, 2), (-.3, 3), (0, 3), (.3, 3), (.6, 3), (.8, 2), (.94, 2), (1.0, 0)]


# ---- the eagles, drawn by hand looking right: a body with its folded wing and white tail, and a head of its own on a white neck
# W white, w its shade, e eye, x shut eye, y bill and feet, Y the bill's shaded hook, B body, b breast in shade, m the wing's lit fore edge, N folded wing, n its long dark feathers, T tail, t its shade
BIRD = dict(W=('ia_eagle', 9.2), w=('ia_eagle', 7.4), e=('ia_hair', 0.0), x=('ia_eagle', 4.6), y=('ia_paint_yellow', 5.8), Y=('ia_paint_yellow', 3.8), B=('ia_iron', 2.6), b=('ia_iron', 1.8), m=('ia_iron', 3.8), N=('ia_iron', 1.6), n=('ia_iron', .4),
            T=('ia_eagle', 8.8), t=('ia_eagle', 7.0))
# body: rows, and the shoulder the neck grows from
BODIES = {'stand': (['......BBBB...',
                     '....mBBBBBb..',
                     '...mNNBBBBb..',
                     '..mNNNNBBBb..',
                     '..NNNNNBBb...',
                     '.nNNNNnBBb...',
                     '.nnNNnbbb....',
                     'TTnnn..y.y...',
                     'tTT....yy.yy.'], (8.0, .6)),
          'work': (['.......BBBB..',
                    '...mmBBBBBBb.',
                    '.mNNNNBBBBBb.',
                    'NNNNNNNBBBb..',
                    'TnNNNnnBbb...',
                    'TTnn...b.b...',
                    'TTt....y.y...',
                    '.......yy.yy.'], (9.4, .8)),
          'lean': (['....BBBB.....',
                    '..mBBBBBb....',
                    '.mNNBBBBBb...',
                    '.NNNNBBBBb...',
                    'nNNNNNBBBbb..',
                    'nNNNNnBBBbb..',
                    'nnNNnnBbbb...',
                    'TTnn...y.y...',
                    'TTt....yy.yy.'], (6.2, .6))}
# head: rows, and where the end of a stick lies against its upper left corner
HEADS = {'level': (['.WWW...', 'WWWWW..', 'WWWeWy.', 'wWWWWyy', '.wWW..Y'], (7, 3)),
         'shut': (['.WWW...', 'WWWWW..', 'WWxxWy.', 'wWWWWyy', '.wWW..Y'], (7, 3)),
         'grip': (['.WWW...', 'WWWWW..', 'WWWeWyy', 'wWWWWyY', '.wWW...'], (7, 2)),
         'down': (['.WWWW..', 'WWWWWW.', 'wWWWeWy', 'wwWWWyy', '..wWWY.'], (6, 5)),
         'bow': (['.WWWW..', 'WWWWWW.', 'wWWeWW.', '.wWWWy.', '..wyyy.', '....Y..'], (5, 6))}


def eagle(T, x, foot, way, body, head, tip=None):
    """One eagle: x its middle column, way 1 looks right, -1 left. The head sits over the breast, or, when the bill holds a stick, wherever the stick's end (tip) puts it."""
    s = way
    S = Tones()
    rows, (nx, ny) = BODIES[body]
    S.sprite(rows, x - 6, foot, BIRD, s < 0)
    top = foot - len(rows) + 1
    h, (ex, ey) = HEADS[head]
    if tip:
        hx, hy = (tip[0] - x) * s - ex, tip[1] - ey                              # the head's left column, counted from the bird's middle the way it looks
    else:
        hx, hy = {'stand': -1, 'work': 1, 'lean': -2}[body], top - 4 + (head == 'down') + 3 * (head == 'bow')
    a, b = (x + (nx - 6) * s, top + ny), (x + (hx + 2.0) * s, hy + 3.0)
    t = np.clip(((XX - a[0]) * (b[0] - a[0]) + (YY - a[1]) * (b[1] - a[1])) / max(1e-6, (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2), 0, 1)
    S.put(np.hypot(XX - a[0] - t * (b[0] - a[0]), YY - a[1] - t * (b[1] - a[1])) <= 1.7, 'ia_eagle', 7.6)
    S.sprite(h, x + hx if s > 0 else x - hx - 6, hy + len(h) - 1, BIRD, s < 0)
    on = S.step >= 0
    S.lift(on & S.isa('ia_iron') & ~shifted(on, 1, 0), 1.2)                     # the sun on whatever looks left
    for y, x_ in np.argwhere(on):
        T.dot(x_, y, S.names[S.name[y, x_]], S.step[y, x_])


def stick(T, a, b, sag=0.0):
    """The long stick from end to end: bare bleached wood with a dark underside, two rows thick, thinner at the left, crooked, with two short side twigs that lean back along it."""
    n = b[0] - a[0]
    row = lambda t: int(round(a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t)))
    for i in range(n + 1):
        t = i / float(n)
        T.dot(a[0] + i, row(t) + 1, 'ia_nest', 1.6 if abs(a[1] - b[1]) > 2 or sag else 3.2)
        T.dot(a[0] + i, row(t), 'ia_nest', 8.0 - 1.4 * (t < .25) + .5 * (t > .7))
    for t, k in ((.6, 3), (.3, 2)):
        for i in range(1, k + 1):
            T.dot(a[0] + int(n * t) - i, row(t) - (i + 2) // 2, 'ia_nest', 5.6)


# ---- the tale, by pose. x: middle column; body, head; True: the bill holds its end of the stick
LONG = 20
# the stick: the column of its left end, the rows of both ends above the birds' feet, and its sag
STICK = {0: (27, 7, 11, 1), 1: (25, 8, 10, 0), 2: (24, 10, 8, 0), 4: (27, 9, 10, 1), 5: (30, 7, 11, 0), 7: (27, 4, 5, 1), 8: (25, 1, -1, 0),
         20: (25, 1, 4, 0), 21: (27, 0, 7, 0), 22: (29, 0, 7, 0), 23: (30, 1, 3, 0), 24: (30, 1, -1, 0),
         29: (30, 6, -1, 0), 30: (30, 9, 5, 0), 31: (29, 9, 10, 0)}
A = {0: (17, 'work', 'grip', 1), 1: (16, 'lean', 'grip', 1), 2: (15, 'lean', 'grip', 1), 4: (17, 'work', 'grip', 1), 5: (19, 'work', 'grip', 1), 7: (17, 'work', 'down', 1), 8: (17, 'work', 'bow', 1), 10: (17, 'stand', 'down', 0), 12: (17, 'stand', 'level', 0), 14: (17, 'stand', 'shut', 0),
     22: (17, 'stand', 'level', 0), 23: (17, 'stand', 'down', 0), 27: (20, 'work', 'down', 0), 28: (21, 'work', 'bow', 1), 29: (21, 'work', 'grip', 1), 30: (20, 'work', 'grip', 1), 31: (19, 'work', 'grip', 1)}
B = {0: (55, 'lean', 'grip', 1), 1: (54, 'work', 'grip', 1), 2: (53, 'work', 'grip', 1), 4: (55, 'lean', 'grip', 1), 5: (57, 'lean', 'grip', 1), 7: (55, 'work', 'down', 1), 8: (54, 'work', 'bow', 1), 10: (54, 'stand', 'down', 0), 12: (54, 'stand', 'level', 0), 13: (54, 'stand', 'shut', 0),
     16: (54, 'stand', 'level', 0), 17: (54, 'stand', 'down', 0), 19: (54, 'work', 'bow', 1), 20: (54, 'work', 'grip', 1), 21: (56, 'work', 'grip', 1), 22: (57, 'work', 'grip', 1), 23: (58, 'work', 'grip', 1), 24: (58, 'work', 'bow', 1), 25: (57, 'stand', 'down', 0), 26: (57, 'stand', 'shut', 0),
     29: (57, 'stand', 'down', 0), 30: (57, 'work', 'grip', 1), 31: (57, 'work', 'grip', 1)}
# snow: grains by pose, (column, rows above the feet, tone): dust where the stick is put down, crumbs it knocks off the rim, which roll down the nest and melt into its gaps
DUST = {8: [(24, 1, 8.6), (47, 2, 8.6), (30, 2, 8.0), (41, 1, 8.0)], 9: [(23, 3, 7.4), (49, 4, 7.4)],
        20: [(38, -3, 7.8)], 21: [(39, -7, 7.2), (33, -4, 7.8)], 22: [(39, -11, 6.4), (32, -8, 7.2), (43, -4, 7.8)], 23: [(31, -12, 6.4), (44, -8, 7.2)], 24: [(45, -12, 6.4), (30, 1, 8.6), (53, 2, 8.6)], 25: [(28, 3, 7.4), (55, 4, 7.4)]}


def scene(p, art):
    p %= BEATS
    T = still(art)
    foot = PLAN[art]['nest'][1] - 1
    x, ya, yb, sag = at_pose(STICK, p)
    a, b = (x, foot - ya), (x + LONG, foot - yb)
    for table, way, end in ((A, 1, a), (B, -1, b)):
        q = at_pose(table, p)
        eagle(T, q[0], foot, way, q[1], q[2], end if q[3] else None)
    stick(T, a, b, sag)
    for u, v, tone in DUST.get(p, []):
        T.dot(u, foot - v, 'ia_creamsnow', tone)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        for part in (sky, valley, below, tree, nest):
            part(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'big nest')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('ia_clearmorning', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
