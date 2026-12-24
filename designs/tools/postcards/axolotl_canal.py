"""axolotl-canal: everybody stops with one foot in the air while a boat's shadow passes, the heron too; under a canal of Xochimilco, Mexico, for 13 March 2029, on a 64x64 LED panel.

The picture. We look level under clear green water. The surface is a bright skin at the top and light falls in soft slanting shafts. At the left the edge of a garden island comes down, dark earth held by a tangle of willow roots. Ribbons of water weed sway at the back. At the right stand the two long thin legs of a heron, nothing more of the bird. Over the pale silt walk wild axolotls: a big one near us to the right, small ones behind it to the left. Broad flat heads, wide mouths, small eyes far apart, three feathered gills on each side, a finned tail, four short legs.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The big axolotl walks up to a reed and lays a forefoot on it. The long flat shadow of a boat comes in from the left, and under it everybody stops with a foot in the air. The reed as well: it is a heron's leg, and it folds up out of the water. The axolotl rolls its eyes up and keeps its foot where the reed was. When the light comes back the foot of the heron comes down in the same place, in a little cloud of silt, right under the axolotl's nose.

How the loop closes. The big axolotl backs away, the same six steps in reverse, to where it began, and will try the reed again. The heron's foot stands on its old spot. The small ones go round: each walks 48 columns to the left in a loop, so the one that passes behind the roots is followed by another of the same size that came in at the right 96 columns behind, and frame 0 finds one of them exactly where the other began. The boat goes on and is gone.

The feet. Each walker's diagonal pairs of legs step in turn. A foot stays on its place on the bed for three poses while the body passes over it by two columns a pose, then swings through one pose.

The face. Clock and date in the light text pair on calm deep green water that never changes. The boat is not drawn there; its shade enters the water only below row 28, growing over eight rows, and its outline, with the boatman and his pole, lies on the bed. So the text has the same contrast in every frame. In the art version the hull itself slides over the bright surface, and the pole reaches down behind the weeds.

Facts, each from a page that was read. Wikipedia on the axolotl: 15 to 45 cm long, about 23 cm most common; wild ones brown or tan with gold specks and an olive undertone; lidless eyes, three pairs of gill stalks, long thin digits. Animal Diversity Web: wild ones dark, mottled brownish green, adults 20 cm on average and up to more than 30; feathery gills and finned tails. The Spanish Wikipedia: shallow lakes and canals with many water plants, and the pale kinds are mutations found mostly in captivity, which is why none is drawn here. Wikipedia on the great blue heron: lower legs grey, tarsus 15.7 to 21 cm, feeds in water usually less than 50 cm deep, winters in Mexico. The Spanish Wikipedia on the trajinera: a flat bottom, 3 m wide, sides no higher than 30 cm. The series' opener gives 11 m for the length of a large one, from Chilango, and willows on the banks.

Sizes. About 135 px to the metre. The big axolotl is 31 px from tail to snout, 23 cm; the small ones 22 px with their gills, about 16 cm. The heron's shin is 29 px, 21 cm. The water is 59 rows deep where the heron stands, 44 cm.

Where it departs from them. The boat is 48 px long and at this scale would be some 1500: it is drawn as if far off, and its shadow with it. The gills are redder and larger than on most wild ones, and the water is far clearer than the canal's. No source was found for a boat's draught or for how these animals act under a shadow; that part is a story. Nobody touches the axolotls, and the heron does not strike.

New here: the ramps mx_underwater, mx_silt, mx_axolotl, mx_gill, mx_heronleg; `cord`, `smooth`, `shadow`, `shafts`, `weed`, `hull`, `heron`, `walker`, `small`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'axolotl-canal'
FRAMES, SPEED = 48, 200
META = {"title": "Under the Canal", "category": "nature",
        "description": "Under a garden island in Xochimilco small wild axolotls walk over the canal bed among willow roots and water plants. One of them leans on a reed that turns out to be a heron's leg. When a boat's shadow slides over, everybody stops with a foot in the air, the heron too. "
                       "#axolotl #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods, dim rooms and here green water
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_canal': pk.make_ramp(['#06202C', '#0C3A40', '#1C5E58', '#468A6C', '#98BC86', '#EEF0BC']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_underwater': pk.make_ramp(['#06263A', '#0C4A4C', '#1C745C', '#4CA468', '#A8D47C', '#F6F6BE']),
    'mx_silt': pk.make_ramp(['#1C2A34', '#40503E', '#747C50', '#A8A66A', '#D8CC90', '#F8F0C6']),
    'mx_axolotl': pk.make_ramp(['#10121A', '#2A2828', '#4C4632', '#786C44', '#C0A85E', '#F2E2A2']),
    'mx_gill': pk.make_ramp(['#2A1222', '#5C2036', '#94384A', '#C86464', '#EC9E8E', '#FFDCC8']),
    'mx_heronleg': pk.make_ramp(['#1C2A34', '#48584E', '#7C865C', '#B0AE6C', '#DED492', '#FAF2C8']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
})
# drawn in quarter steps
FINE = ('mx_canal', 'mx_underwater',)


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

# bed: the row where the bed begins at the back; calm: the row above which the water never changes; home: the walker's tail end at rest; near, far: the ground rows of the big walker and of the small ones; small: where the first small one starts; legs: the heron's two legs
PLAN = {
    True: dict(bed=40, calm=-9, home=6, near=60, far=47, small=30, legs=((46, 30, 50, 59), (56, 26, 59, 54)),
               water=[(0, 9.2), (2, 8.2), (4, 6.0), (9, 5.2), (20, 4.4), (32, 3.6), (42, 3.4)]),
    False: dict(bed=42, calm=28, home=14, near=60, far=48, small=36, legs=((55, 30, 57, 59), (61, 26, 62, 54)),
                water=[(0, 9.0), (1, 7.4), (2, 5.4), (4, 3.2), (12, 3.0), (25, 2.7), (34, 3.3), (42, 3.8)]),
}
SLANT = .32                                                                    # columns the light goes to the right for each row down


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def cord(T, pts, name, step, r0, r1, lit=0.0):
    """A root, a stem or a leg through the points, r0 thick at its first end and r1 at its last; lit: how much lighter its right edge is."""
    best, side, thick = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    size = [0.0]
    for a, b in zip(pts, pts[1:]):
        size.append(size[-1] + max(1e-6, np.hypot(b[0] - a[0], b[1] - a[1])))
    for (a, b), s0, s1 in zip(zip(pts, pts[1:]), size, size[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        d = np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy)
        near = d < best
        best = np.where(near, d, best)
        side = np.where(near, XX - a[0] - t * dx, side)
        thick = np.where(near, r0 + (r1 - r0) * (s0 + t * (s1 - s0)) / size[-1], thick)
    on = best <= thick
    T.put(on, name, step + np.where(side > thick * .35, lit, 0) - np.where(side < -thick * .35, .5 * lit, 0))
    return on


def smooth(pts, n=5):
    """More points along a soft curve through pts."""
    P = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = P[i - 1:i + 3]
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out + [tuple(P[-1])]


# ---- the boat overhead and its shadow: the one thing that changes the light
BOAT = 48                                                                      # the length of the hull in the picture


def boat_x(p):
    """The left end of the hull: it slides in at the left, passes over at an even pace and leaves at the right."""
    return -53 + 5 * (p - 4)


def shadow(art, p):
    """How much light the boat takes from each pixel, 0 to 1: a flat hull with cut ends, the boatman and his pole on the bed, and a soft slanting curtain of shade in the water."""
    if not 4 <= p <= 27:
        return np.zeros((N, N)), np.zeros((N, N))
    P = PLAN[art]
    x = boat_x(p)
    mid = x + BOAT / 2 + SLANT * (YY - 6)
    fade = np.clip((YY - P['calm'] - (1 if not art else 0)) / 8.0, 0, 1)
    veil = np.clip((BOAT / 2 + 3 - np.abs(XX - mid)) / 7.0, 0, 1) * fade
    b = x + SLANT * 46
    r0, r1 = P['bed'] + 5, P['bed'] + 15
    on = np.zeros((N, N))
    lean = (YY - r0) * .45
    cut = 3.0 * (np.abs(YY - (r0 + r1) / 2) > (r1 - r0) / 2 - 1.2) + 1.5 * (np.abs(YY - (r0 + r1) / 2) > (r1 - r0) / 2 - 2.6)
    # the boatman's shadow beyond the hull, and his pole's
    man = b + 34
    for y0, y1, x0, x1 in ((-3, 0, 0, 4), (-6, -4, 1, 3)):
        on[(YY >= r0 + y0) & (YY <= r0 + y1) & (XX >= man + x0 + (y0 + y1) * .22) & (XX <= man + x1 + (y0 + y1) * .22)] = 1
    pole = b + 31 + (YY - r0) * -.8
    on[(YY >= P['bed'] + 1) & (YY < r0) & (np.abs(XX - pole) <= .7)] = 1
    on[(YY >= r0) & (YY <= r1) & (XX >= b + cut + lean) & (XX <= b + BOAT - cut + lean)] = 1
    return veil, on


def shafts(art, p):
    """Soft slanting shafts of light, in steps; they stand still and only breathe a little below the calm water."""
    u = XX - SLANT * YY
    breath = 1 + .25 * np.sin(2 * np.pi * p / BEATS)
    k = np.zeros((N, N))
    for mid, half, high in ((13, 4.5, 1.0), (27, 3.2, .7), (41, 5.0, .9), (55, 3.0, .6)):
        k = np.maximum(k, high * np.clip(1.25 - np.abs(u - mid) / half, 0, 1))
    size = (1.0 if art else .35)
    grow = np.where(YY > PLAN[art]['calm'] + 1, breath, 1.0)
    return k * size * grow * np.clip((56 - YY) / 40.0, 0, 1)


# ---- water, bed, bank, roots and plants
def ground(T, art, p, veil, on):
    P = PLAN[art]
    st = sky_steps(P['water'], YY) + shafts(art, p) - 1.3 * veil
    if art:
        st = st + .5 * (vn(XX / 7.0, YY / 2.2, 1.0, 11) - .5) * (YY > 4)
    T.put(YY >= 0, 'mx_underwater', whole(np.clip(st, 0, 10), 4))
    # the surface from below: a bright skin with long level ripples, still
    lap = vn(XX / 5.5, YY * 1.4, 1.0, 12)
    T.lift((YY <= (3 if art else 1)) & (lap < .36), -1.5)
    # the far bank and its weeds, only a darker green
    far = P['bed'] - 3 - np.round(5 * vn(XX / 5.0, 0 * XX, 1.0, 14))
    haze = (YY >= np.maximum(far, P['calm'] + 1)) & (YY < P['bed'])
    T.put(haze, 'mx_underwater', whole(np.clip(2.9 - 1.0 * veil + .3 * (vn(XX / 1.6, YY / 4.0, 1.0, 15) - .5), 0, 10), 4))
    row = P['bed'] + np.round(1.6 * (vn(XX / 9.0, 0 * XX, 1.0, 16) - .5))
    depth = (YY - row) / (63.0 - P['bed'])
    bed = YY >= row
    u = XX - SLANT * YY
    sun = vn(u / 5.0, YY / 1.7, 1.0, 17)
    s = 4.4 + 1.3 * np.clip(depth * 2.2, 0, 1) + np.where(sun > .66, .5, 0) - np.where(sun < .26, .5, 0) - 1.0 * np.clip((depth - .8) * 5, 0, 1)
    s = s - np.where(on > 0, 2.3, .4 * veil)
    T.put(bed, 'mx_silt', whole(np.clip(s, 0, 10), 2))
    T.put(bed & (YY == row), 'mx_silt', whole(3.4 - .8 * veil, 2))


ROOTS = {
    True: [([(1, 0), (3, 14), (2, 30), (6, 44), (5, 55)], 1.9, .7, 2.6), ([(6, 0), (8, 12), (12, 26), (11, 40), (15, 50)], 1.5, .62, 3.4), ([(8, 12), (6, 24), (8, 36), (3, 48)], 1.0, .62, 2.8),
           ([(10, 0), (14, 10), (17, 22), (16, 33), (19, 42)], 1.2, .62, 3.8), ([(12, 26), (15, 34), (14, 43)], .7, .62, 4.2), ([(14, 10), (13, 18), (15, 27)], .7, .62, 4.4), ([(3, 14), (0, 26), (1, 40)], 1.0, .62, 3.0)],
    False: [([(1, 0), (3, 14), (2, 30), (5, 44), (4, 55)], 1.9, .7, 2.6), ([(5, 0), (6, 12), (8, 26), (12, 38), (10, 48)], 1.4, .62, 3.4), ([(6, 12), (4, 24), (6, 36), (1, 48)], .9, .62, 2.8),
            ([(8, 26), (8, 34), (6, 43)], .8, .62, 4.2), ([(3, 14), (0, 26), (1, 40)], 1.0, .62, 3.0)],
}


def bank(T, art, veil):
    """The garden island's edge: dark earth at the left, held by willow roots that hang into the water, thick above and thin below."""
    edge = (7.5 if art else 5.0) - .13 * YY + 1.6 * (vn(YY / 4.0, 0 * YY, 1.0, 21) - .5)
    T.put((XX < edge) & (YY < 44), 'mx_bark', whole(1.4 + 1.0 * (vn(XX / 2.0, YY / 2.0, 1.0, 22) - .5), 2))
    T.put((XX < edge) & (YY < 1), 'mx_willow', 5.0)
    for pts, a, b, s in ROOTS[art]:
        cord(T, smooth(pts), 'mx_bark', s + 1.0, a, b, 1.2)


def weed(T, x, foot, tall, p, seed, step, top=0, leaves=5, spread=1.7, name='mx_willow'):
    """A clump of ribbon-leaved water weed: blades of unlike length from one root, bending together in the slow water; top: no pixel above this row."""
    for i in range(leaves):
        h = tall * (1 - .17 * (i * 3 % 5))
        lean = (i - (leaves - 1) / 2) * spread
        t = np.clip((foot - YY) / h, 0, 1)
        sway = 1.4 * np.sin(2 * np.pi * (p / BEATS) + seed - 1.6 * t) * t
        c = x + (i - (leaves - 1) / 2) * .9 + lean * t ** 1.5 + sway + .8 * np.sin(3.1 * t + seed + 2 * i)
        on = (np.abs(XX - c) <= np.where(t > .8, .5, .85)) & (YY <= foot) & (YY >= foot - h) & (YY >= top)
        T.put(on, name, whole(step + 1.4 * t + (i * 2 % 3) * .7, 2))


def hull(T, art, p):
    """The boat itself on the bright skin of the water: a flat bottom with both ends cut at a slant, seen from below against the light, and the pole that pushes it."""
    if not art or not 4 <= p <= 27:
        return
    x = boat_x(p)
    for y, cut, name, st in ((0, 0, 'mx_wallpink', 2.0), (1, 1, 'mx_wallpink', 1.4), (2, 2, 'mx_wallpink', .6), (3, 3, 'mx_canal', 1.2), (4, 5, 'mx_canal', .6)):
        T.put(box(x + cut, y, x + BOAT - cut, y), name, st)
    for y in range(5, 36):
        T.dot(x + 36 - .42 * (y - 6), y, 'mx_haywood', 2.6 - .02 * y)


WEEDS = {True: [(33, 21, 2.2, 4.2, 5, 'mx_underwater'), (62, 16, .4, 4.2, 4, 'mx_underwater'), (24, 26, 1.0, 2.6, 5, 'mx_willow'), (39, 15, 3.4, 3.2, 4, 'mx_willow')],
         False: [(33, 11, 2.2, 4.4, 4, 'mx_underwater'), (20, 13, 1.0, 2.8, 5, 'mx_willow'), (46, 12, 3.4, 3.2, 4, 'mx_willow')]}


# ---- the heron's legs: long thin shins, a joint that bends backward, long toes
LIFT = {0: 0, 13: .5, 14: 1, 21: .5, 22: 0}


def heron(T, leg, up, step):
    """One leg, the bird walking to the right. leg: column and row of the joint, column and row of the foot. up 0 to 1: the foot is lifted, the joint rises forward and the toes close and hang."""
    jx, jy, fx, fy = leg
    jx, jy, fx, fy = jx + 5 * up, jy - 23 * up, fx - 2 * up, fy - 25 * up
    for dx, st in ((1, 1.4), (0, step)):                                       # a shaded and a lit side, so that the leg shows on water and on silt
        for y in range(0, int(round(fy)) + 0):
            if y <= jy:
                c = jx + (3.4 - 5 * up) * (1 - y / max(1.0, jy))
            else:
                c = jx + (fx - jx) * (y - jy) / max(1.0, fy - jy)
            T.dot(int(np.floor(c + .5)) + dx, y, 'mx_heronleg', st)
            if abs(y - jy) <= 1.6 and dx == 0:                                 # the joint, thicker and a little darker, bent backward
                T.dot(int(np.floor(c + .5)) - 1, y, 'mx_heronleg', step - .6)
                T.dot(int(np.floor(c + .5)), y, 'mx_heronleg', step - 1.6)
    x, y = int(round(fx)), int(round(fy))
    if up == 0:
        toes = [(i, 0) for i in range(-3, 9)] + [(1, 1), (2, 1), (3, 2), (4, 2), (5, 2), (6, 2)]
    else:
        toes = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (2, 2), (-1, 3), (2, 3), (-1, 4), (3, 4), (1, 2), (1, 3), (1, 4), (1, 5)]
    for i, j in toes:
        T.dot(x + i, y + j, 'mx_heronleg', step - 1 if up else 1.4 if (i + j) % 4 else 3.0)


# ---- the axolotls. o dark edge, m olive brown, h lit back, y gold speck, u paler belly and throat, e eye, l the line of the mouth, r gill stalk, R its feathers
SKIN = dict(o=('mx_axolotl', 2.8), m=('mx_axolotl', 4.0), h=('mx_axolotl', 5.4), y=('mx_axolotl', 6.6), u=('mx_axolotl', 5.6), e=('mx_axolotl', 0), l=('mx_axolotl', 1.4),
            r=('mx_gill', 2.4), R=('mx_gill', 4.6), d=('mx_axolotl', 3.0), D=('mx_axolotl', 2.0))
BODY = ['......hhhh..............',
        '...hhhmmmmhh............',
        '.hhmmmmmmmmmhhhhhhhhhhhh',
        'hmmmoooommmmmmmmmmmmmmmm',
        '.oommmmooommmymmmmymmmmm',
        '...oommmmmmmymmmmymmmmmm',
        '.....ooooommmmmmmmmmmmmm',
        '..........oouuuuuuuuuooo']
HEAD = ['...hhhhhh...',
        '.hhmmymmmhh.',
        'hmemmmmmmemh',
        'mymmmmmmmmmm',
        'mlmmmmmmmmlm',
        '.mllllllllm.',
        '..uuuuuuuu..']
# three stalks behind the cheek, each with a fringe of its own and water between them
LOOK = [HEAD[0], '.hemmmmmmeh.', 'hmmmmmmmmmmh'] + HEAD[3:]                       # the eyes rolled up
GILL_BACK = ['..RR....',
             '...rRR..',
             '....rrR.',
             'RRR...rr',
             'rrrRRRrr',
             '...rrrrr',
             '.......r',
             '..RRRrr.',
             '.Rrrr...']
GILL_FRONT = ['...RR.',
              '.RRr..',
              'Rrr...',
              'r..RRR',
              'rRRrrr',
              'rrr...',
              'r.....',
              '.rRRR.',
              '..rrrR']


def leg_at(T, x, y, g, state, near):
    """One short leg of the big walker from the hip (x, y) to the ground row g: always two parts and a foot with toes."""
    c = 'mx_axolotl', 3.2 if near else 2.2
    f = {'fore': [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)], 'mid': [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)], 'back': [(0, 0), (1, 0), (-1, 1), (0, 1), (-2, 2)], 'up': [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1)]}[state]
    t = {'fore': [(2, 3), (3, 3), (4, 3)], 'mid': [(0, 3), (1, 3), (2, 3)], 'back': [(-2, 3), (-1, 3), (0, 3)], 'up': [(3, 2), (4, 1), (4, 2)]}[state]
    for i, j in f + t:
        T.dot(x + i, g - 3 + j, *c)


GAIT = ('fore', 'mid', 'back', 'up')


def walker(T, x, g, went, act, gill, stare):
    """The big axolotl, walking to the right; x: its tail end; went: poses of walking done. The diagonal pairs of legs step in turn: a foot stays on its place for three poses while the body passes over it, then swings."""
    a, b = GAIT[went % 4], GAIT[(went + 2) % 4]
    y = g - 3
    up = 1 if act != 'walk' else 0
    leg_at(T, x + 14, y, g - 1, a, False)
    if not up:
        leg_at(T, x + 25, y, g - 1, b, False)
    T.sprite(BODY, x, g - 3, SKIN)
    leg_at(T, x + 9, y, g, b, True)
    leg_at(T, x + 18, y, g, a, True)
    T.sprite(GILL_BACK, x + 11, g - 4 - up - gill, SKIN)
    T.sprite(LOOK if stare else HEAD, x + 19, g - 4 - up, SKIN)
    T.sprite(GILL_FRONT, x + 31, g - 4 - up - gill, SKIN)
    if up:                                                                     # the far front leg, bent at the elbow, its foot laid against the reed or left hanging where it was
        for i, j in ((26, 4), (27, 4), (27, 3), (28, 3), (28, 2), (29, 2), (29, 3), (30, 3), (30, 4), (31, 4), (31, 5)):
            T.dot(x + i, g - j, 'mx_axolotl', 3.0)


SMALL = ['.R.R.....R.R...........',
         '..rR.hhh.Rr.R..........',
         'Rr.hmmmmmh.rRR......hh.',
         '.rhemmmmmehrr..hhhhhmmh',
         'rr.mmmmmmmmrhhhmymmmmmm',
         '...mllllllmrmymmmmymoo.',
         '....uuuuu..mmmmmmmoo...']


def small(T, x, g, went):
    """A small one, walking to the left; x: its foremost gill."""
    a, b = GAIT[went % 4], GAIT[(went + 2) % 4]
    hip = {'fore': [(0, 0), (-1, 1), (-1, 2), (-2, 2)], 'mid': [(0, 0), (0, 1), (0, 2), (-1, 2)], 'back': [(0, 0), (1, 1), (1, 2), (0, 2)], 'up': [(0, 0), (-1, 0), (-2, 1), (-3, 1)]}
    for u, state, near in ((8, a, 0), (15, b, 0), (11, b, 1), (17, a, 1)):
        for i, j in hip[state]:
            T.dot(x + u + i, g - 2 + j - (not near), 'mx_axolotl', 3.0 if near else 2.0)
    T.sprite(SMALL, x, g - 3, SKIN)


# ---- the tale, by pose
WENT = {0: 0, 3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 24: 5, 25: 4, 26: 3, 27: 2, 28: 1, 29: 0}
ACT = {0: 'walk', 9: 'lean', 24: 'walk'}
FLARE = {0: 0, 13: 1, 15: 0, 22: 1, 26: 0}                                     # the gills spread when something surprises it


def smalls(p):
    """Poses of walking the small ones have done: they stand like statues while the boat is overhead."""
    return min(p, 14) + max(0, p - 22)


LEAVES = ((3, 60, 3), (39, 62, 4), (20, 62, 3))          # narrow yellow willow leaves on the bed


def puff(T, art, p):
    """A little silt where the heron's foot comes down."""
    r = {22: 1.0, 23: 1.8, 24: 2.4}.get(p)
    if r:
        _, _, fx, fy = PLAN[art]['legs'][0]
        d = np.hypot((XX - fx + 1) / 2.0, YY - fy + 1)
        T.lift((np.abs(d - r) < .7) & T.isa('mx_silt'), 1.0)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    veil, on = shadow(art, p)
    ground(T, art, p, veil, on)
    calm = P['calm'] + 1
    hull(T, art, p)
    for x, tall, seed, step, n, name in WEEDS[art]:
        weed(T, x, P['bed'] + 1, tall, p, seed, step, calm, n, name=name)
    n = smalls(p)
    for k in range(2):
        x = (P['small'] - 2 * n + 48 * k + 24) % 96 - 24
        small(T, x, P['far'], n)
    bank(T, art, veil)
    for x, y, n in LEAVES:
        for i in range(n):
            T.dot(x + i, y + (i > 1), 'mx_willow', 7.0 - .8 * i - 2 * on[y, min(63, x + i)])
    heron(T, P['legs'][1], 0, 4.4)
    heron(T, P['legs'][0], at_pose(LIFT, p), 5.6)
    puff(T, art, p)
    w = at_pose(WENT, p)
    walker(T, P['home'] + 2 * w, P['near'], w, at_pose(ACT, p), at_pose(FLARE, p), 14 <= p <= 21)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'under the canal')


if __name__ == '__main__':
    skies = {'green water': [(y, pk.shade('mx_underwater', s)) for y, s in PLAN[False]['water'] if 4 <= y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
