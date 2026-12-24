"""North Shore Falls: children wade below a stair of waterfalls on Minnesota's North Shore, as a merganser leads her ducklings round a boulder.

The picture: late morning at the end of August, the sun high on the left. A small river the colour of root beer comes down over ledges of dark lava in three unlike drops, each on level ledges and parted by rock: two strands above, a wide
broken one in the middle, a low step near us. Two paper birches and a glimpse of Lake Superior on the left, its horizon level and without a far shore. In life the lake lies downstream, behind someone who looks up at the falls; here it is
moved into the picture.

Scale: we look from about 3 m above the lowest pool, so the px to the metre follow from how far a thing stands below the horizon. A wading child is about 9.4 px to the metre: 1.3 m tall, 11 px above the water. The great drop is 14 px at
about 3 px to the metre, 4.5 m, the one behind it about 4 m, the low step 0.8 m; on the face the great drop is 11 px, about 3 m. The hen is 9 px with her bill, 0.8 m, a quarter larger than life, and a duckling 3 px, also larger than life,
so that they read.

The story, one a loop: the hen leads four ducklings along the near side of the pool, turns, takes them behind the boulder and off at the left edge; the pool is quiet, then she brings them in again. Meanwhile the boy bends, splashes the
water softly and straightens, and the girl who points at the ducks lets her arm down and points again. The water falls 2 px a pose in a 16-row repeat.

The face: plain sky for the clock and date; the upper drop moves to the right-hand side, and nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gooseberry-cascade'
FRAMES, SPEED = 48, 200
META = {"title": "North Shore Falls", "category": "nature",
        "description": "Children wade below a stair of waterfalls over black rock on Minnesota's North Shore, as a merganser leads her ducklings round a boulder. #minnesota #waterfall #pixelart"}
# the series' dark pair, for pale skies: a clock in deep pine green and a date in red pine bark
TEXT = ('#083426', '#6A1E0C')

# The series' ramps, from its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear late-summer day: strong blue (0-1), clear blue (2-3), pale blue (4-5), haze (6-7), warm cream over the trees (8-10)
    'mn_day': pk.make_ramp(['#4A94E2', '#74B4EE', '#A4D2F6', '#CFE8F4', '#F6F0DA', '#FFF8E4']),
    # grey cloud, rain, anvils: slate (0-2), blue grey (3-5), silver (6-7), pearl (8-10)
    'mn_grey': pk.make_ramp(['#3A4A70', '#5E7296', '#8A9CB8', '#B4C0D0', '#DADFE2', '#F6F2E8']),
    # Lake Superior, cold and deep: ink (0-1), cold navy (2-3), steel blue (4-5), slate blue (6-7), pale (8), shine (9-10)
    'mn_superior': pk.make_ramp(['#081A3C', '#113660', '#215C8C', '#4E8AB2', '#A2C4D4', '#FBEED8']),
    # falling water, foam: deep teal blue (0-1), blue (2-3), glass (4-5), pale blue (6-7), white (8-10)
    'mn_fall': pk.make_ramp(['#1E4468', '#3C749C', '#78AECA', '#B8D8E4', '#EEF4EE', '#FFFFF8']),
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # birch bark: slate marks (0-1), blue grey shade (2-4), pale grey (5-6), birch white (7-8), white (9-10)
    'mn_birch': pk.make_ramp(['#2C3450', '#6A7A9E', '#A6B4CC', '#DCE0E2', '#FBF4E4', '#FFFFF6']),
    # birch and aspen leaf: deep green (0-1), green (2-3), fresh green (4-5), yellow green (6-7), first gold (8-10)
    'mn_birch_leaf': pk.make_ramp(['#164A44', '#2E7844', '#62A842', '#A8CC48', '#F0D858', '#FFF2A8']),
    # moss, blueberry bushes, undergrowth: blue green (0-1), deep green (2-3), moss (4-5), bright moss (6-7), pale (8-10)
    'mn_moss': pk.make_ramp(['#123A46', '#1E5C46', '#3E8446', '#78B04C', '#BCD46C', '#F4F4B4']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # flame and coals: dark red (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'mn_flame': pk.make_ramp(['#48143C', '#A42A34', '#F05A28', '#FF9A30', '#FFD65C', '#FFFACC']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # chipmunk, wasp's tan, fox: ink brown (0-1), dark stripe (2), russet (4-5), tan (6-7), cream stripe (8-10)
    'mn_chipmunk': pk.make_ramp(['#24142E', '#5A3034', '#A85A34', '#DC9048', '#FBCC8C', '#FFF4D8']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # yellow cloth and raincoats: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'mn_yellow_cloth': pk.make_ramp(['#4E2C4C', '#9C5E3C', '#DC9C38', '#FCCC50', '#FFE998', '#FFFBE0']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
})
# This design's own ramps.
pk.register_ramps({
    # river water stained by the spruce bogs, thin over a lip: plum ink (0-1), root beer (2-3), amber (4-6), honey (7-8), cream (9-10)
    'mn_goose_tea': pk.make_ramp(['#1E2238', '#4A3440', '#8E5A3A', '#C6965A', '#EDCE9A', '#FFF4DA']),
    # the pools under a clear sky: ink teal (0-1), brown teal (2-3), slate blue (4-5), sky in it (6-7), pale (8), foam (9-10)
    'mn_goose_pool': pk.make_ramp(['#12263C', '#224552', '#3F7080', '#78A8B8', '#BCD8DC', '#FBF8EA']),
    # worn stones of its bed, seen through the brown water: ink teal (0-2), brown teal (3-5), umber (6-8), tan (9-10)
    'mn_goose_bed': pk.make_ramp(['#1C3644', '#334548', '#4E5450', '#6C665A', '#8C7C68', '#AC967C']),
    # black lava of the North Shore: blue ink (0-1), violet slate (2-3), brown slate (4-5), red brown (6-7), dry top in the sun (8-10)
    'mn_goose_lava': pk.make_ramp(['#141A34', '#2A2E4C', '#4E4658', '#7C5E5C', '#B48C78', '#EBCBA8']),
})
FINE = ('mn_day',)          # ramps laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def birch(T, pts, wide, foot, marks, light=0.0):
    """A paper birch: a white trunk along (column, row) points, a blue-grey shaded right side, and short dark marks by hand, each (row, length), all starting from the shaded side, no two alike."""
    ys = np.array([q[1] for q in pts], float)
    mid = np.interp(YY, ys, [q[0] for q in pts])
    l_ = np.floor(mid - wide / 2 + 0.5)
    for c in range(wide):
        T.put((XX == l_ + c) & (YY >= ys[0]) & (YY <= foot), 'mn_birch', (8.6 if c < max(wide - 1, 1) else 3.6) + light)
    for c, tall in ((-1, 1), (0, 2), (wide - 1, 1), (wide, 2)):              # moss round its foot
        for r in range(tall):
            T.dot(l_[foot, 0] + c, foot - r, 'mn_moss', 4.6 - r)
    for y, long in marks:
        for c in range(long):
            T.dot(l_[y, 0] + wide - 1 - c, y, 'mn_birch', 0.8)


# ---- rock and falling water

def ledges(T, stones, ramp='mn_goose_lava'):
    """Broken lava: hand-laid ledges (left, right, top row, foot row, step), far ones first. Each has a dry broken top in the sun, sides that step in and out, a front in broad flat patches, and one or two lower beds that catch the light for part of its width over a dark joint."""
    for a, b, top, foot, step in stones:
        seed = a * 1.7 + top
        beds = [top + 3 + int(2.4 * float(_hash(float(a), 3.0, 5)))]
        beds.append(beds[0] + 4 + int(2.4 * float(_hash(float(b), 4.0, 5))))
        for y in range(top, foot + 1):
            l_ = a + (float(_hash(float(y // 2), 1.0, seed)) > 0.6)
            r_ = b - (float(_hash(float(y // 2), 2.0, seed)) > 0.6)
            for x in range(l_ + (y == top), r_ + 1 - (y == top)):
                n, m = float(vn(x / 1.2, y * 0.8, 3.0, seed)), float(vn(x, 0.0, 3.6, seed + y // 4))
                s = step + 0.9 * (n > 0.64) - 1.0 * (n < 0.34) + 0.8 * (x == l_)
                if y == top:
                    s = step + 3.4 + 1.0 * (n > 0.55)
                elif y == top + 1 and m > 0.56:
                    s = step + 1.8
                elif y in beds and m > 0.42:
                    s = step + 2.2
                elif y - 1 in beds and m > 0.42:
                    s = step - 1.6
                elif x == r_:
                    s = step - 1.4
                T.dot(x, y, ramp, max(0.4, round(s)))


def strand(T, rows, p, seed=3, tongues=(), light=0.0):
    """One strand of a fall: rows of (row, left, right), so it widens over each broken ledge. Threads of 1 px with tones of their own slide 2 px a pose in a 16-row repeat, which closes in 32 poses. tongues: (first column, last column, rows) where the sheet stays thin enough to show the brown of the river, paling as it breaks."""
    ys = [r for r, _, _ in rows]
    thin = {x: deep * (0.55 + 0.75 * float(_hash(float(x), 3.0, seed))) for a, b, deep in tongues for x in range(a, b + 1)}
    for y in range(ys[0], ys[-1] + 1):
        l_, r_ = (int(math.floor(np.interp(y, ys, [q[i] for q in rows]) + 0.5)) for i in (1, 2))
        for x in range(l_, r_ + 1):
            h, g = float(_hash(float(x), 1.0, seed)), float(_hash(float(x), 2.0, seed))
            at = (y - 2 * p + math.floor(16 * h)) % 16
            own = 1.0 * (at < 5) - 1.1 * (at > 11)
            deep = thin.get(x, 0)
            if y - ys[0] < deep:
                T.dot(x, y, 'mn_goose_tea', round(2 * (5.8 + 3.0 * (y - ys[0]) / deep + 0.4 * own)) / 2)
            else:
                T.dot(x, y, 'mn_fall', round(2 * (6.5 + 1.8 * g + own - 1.5 * (x == r_ and r_ - l_ > 2) + 1.2 * (y == ys[0]) + light)) / 2)


def foam(T, a, b, row, p, seed=5):
    """Broken water at a fall's foot: a low ragged heap on the row `row`, a loose second row below it, each piece swelling and sinking once a loop."""
    for x in range(a, b + 1):
        n = float(vn(x, 0.0, 2.2, seed))
        lift = 0.5 * math.sin(2 * math.pi * (p / BEATS + n))
        if n > 0.45:
            T.dot(x, row - 1, 'mn_fall', 8.2 + lift)
        T.dot(x, row, 'mn_fall', 8.6 + lift - 1.0 * (n < 0.3))
        if n > 0.38:
            T.dot(x, row + 1, 'mn_fall', 6.6 + lift)


def pool(T, on, rows, seed=4):
    """Still water: rows of (row, step), the sky held far off and the brown of the river near us, its bands broken into long pieces."""
    ys, ss = zip(*rows)
    s = np.interp(YY + 1.4 * (vn(XX / 6.0, YY * 1.3, 1.0, seed) - 0.5), ys, ss)
    n = vn(XX / 6.0, YY * 1.1, 1.0, seed + 1)
    T.put(on, 'mn_goose_pool', whole(s + 0.6 * (n > 0.74) - 0.6 * (n < 0.22), 2))


def bed(T, stones):
    """Stones of the river bed in the shallows near us, brown through the water: (column, row, half width, step), each a flat worn shape with a paler upper edge."""
    for x, y, a, step in stones:
        u, v = (XX - x) / a, (YY - y) / (0.38 * a)
        n = vn(XX, YY, 1.8, int(x) + 2)
        on = (u * u + v * v + 0.6 * (n - 0.5) < 1) & (T.name == T.index('mn_goose_pool'))
        T.put(on, 'mn_goose_bed', whole(step + 1.6 * (v < -0.3), 2))


def glints(T, pieces, p):
    """Light on the pool, laid by hand: (row, first column, last column, step), each brightening and fading once a loop; only where the pool lies."""
    for y, a, b, step in pieces:
        s = step + 0.9 * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(a), float(y), 5))))
        for x in range(a, b + 1):
            if 0 <= x < N and T.names[T.name[y, x]] == 'mn_goose_pool':
                T.dot(x, y, 'mn_goose_pool', round(s * 2) / 2)


# ---- trees and the lake

def lake(T, left, right, top, foot):
    """A glimpse of Lake Superior: one level horizon with no far shore, deep blue."""
    on = (XX >= left) & (XX <= right) & (YY >= top) & (YY <= foot)
    T.put(on, 'mn_superior', whole(5.2 - 0.34 * (YY - top) + 1.2 * (YY == top) + 0.8 * (vn(XX / 3.0, YY, 1.0, 6) > 0.72), 2))


def spruce(T, x, top, foot, wide, light=0.0, seed=3):
    """A narrow dark spruce: boughs droop from one column, the two sides out of step, each tier lit on its left end."""
    for y in range(top, foot + 1):
        u = (y - top) / max(foot - top, 1)
        for side in (-1, 1):
            tier = (y + (1 if side > 0 else 0) + seed) % 3
            reach = wide * (0.12 + 0.88 * u) * (0.55 + 0.25 * tier) * (0.85 + 0.35 * float(_hash(float(y // 3), float(side), seed)))
            for c in range(int(reach + 0.6) + 1):
                T.dot(x + side * c, y, 'mn_pine', 1.6 + light + 1.4 * (side < 0 and c >= reach - 1.2) + 0.9 * (tier == 0) - 0.8 * (side > 0))


def crown(T, clumps, light=0.0, seed=9):
    """Birch crowns: hand-laid clumps (column, row, half width, half height), far ones first, each ragged, yellow-green toward the sun and deep green below."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        n = vn(XX, YY, 1.5, seed + k)
        own = 0.6 * u + 0.8 * v + 0.9 * (n - 0.5)
        T.put(u * u + v * v + 0.9 * (n - 0.5) < 0.95, 'mn_birch_leaf', np.select([own < -0.42, own < 0.12, own < 0.6], [7.0, 5.4, 3.6], 2.0) + light)


# ---- people and ducks

# Arms are bare, S near and s far, and as long in every pose: 3.5 to 4 px from the shoulder to the middle of the hand, the elbow on the side of the back.
WADERS = {
    # a girl of about nine facing left, pointing at the ducks; then her arm down
    'point': ['....hhh..', '...hhhhh.', '...SeShh.', '...SSShh.', '....Ss.h.', 'SSScCCc..', '....CCCc.', '....CCcs.', '....CCss.', '....TTt..', '....S.s..'],
    'watch': ['....hhh..', '...hhhhh.', '...SeShh.', '...SSShh.', '....Ss.h.', '...cCCc..', '...SCCCc.', '...SCCcs.', '..SSCCss.', '....TTt..', '....S.s..'],
    # a boy of about eight with his trousers rolled, facing left: upright, half way, hands in the water
    'stand': ['...hhh..', '..hhhhh.', '..SeShh.', '..SSSh..', '...Ss...', '..CCCc..', '.SCCCcs.', '.SCCCcs.', 'SS.TTss.', '...TTt..', '...S.s..'],
    'stoop': ['........', '........', '.hhhh...', 'hhhhhCc.', 'hSehCCCc', '.SSsCCCc', '...SCCCt', '..S.sTTt', '.SS.sTTt', '....sTTt', '.....S.s'],
    'splash': ['........', '........', '........', '........', '..hhCCc.', '.hhhCCCc', '.hSeCCCt', '..SSCTTt', '...SsTTt', '..S.sTTt', '.SS.sS.s'],
    # a small one of about five in a swimsuit with sleeves, facing left
    'small': ['..hhh.', '.hhhhh', '.SeShh', '.SSSh.', '..CCc.', '.SCCcs', '.SCCcs', 'S.Tts.', '..S.s.'],
}
ADULT = ['..yyyy...', '.yYYYYy..', 'yyYYYyyy.', '..SeSh...', '..SSSh...', '...Ss....', '...CCCc..', '...CCCCc.', '...SCCCc.', '.TTSSCCc.', '.TTTTTTt.', '.Stttttt.', '.S.......', 'SS.......']
HEN = {'side': ['.....RR..', '..rrRRRbb', '.r.rRRr..', '.....WW..', 'gGGGGGWw.', '.gGGGGGw.'],
       'turn': ['..RR..', 'rRRRbb', '.rRr..', '..WW..', 'gGGGW.', '.GGGw.']}
CHICK = {'side': ['.or', 'bRy', 'BBw'], 'turn': ['or', 'bB']}


def wade(T, kind, x, foot, wear, flip=False):
    """A child standing in the pool, the waterline on the row under `foot`: one small ring, open at its ends, and a broken dark reflection."""
    T.sprite(WADERS[kind], x, foot, wear, flip=flip)
    row = WADERS[kind][-1][::-1] if flip else WADERS[kind][-1]
    legs = [x + i for i, ch in enumerate(row) if ch != '.']
    a, b = min(legs), max(legs)
    for c in range(a - 2, b + 3):
        T.dot(c, foot + 1, 'mn_goose_pool', 7.0 if c not in legs else 2.0)
    for c in range(a, b + 1):
        T.dot(c, foot + 2, 'mn_goose_pool', 1.6)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (8, 2.5), (16, 4.5), (22, 6.5), (27, 8.0)],
        lake=(0, 24, 26, 37),
        spruces=((34, 4, 12, 3), (40, 1, 11, 4), (62, -6, 16, 6), (55, -3, 12, 5), (48, 2, 11, 4), (29, 9, 20, 3)),
        back=((58, 12, 5, 4), (33, 13, 4, 3)),
        # rock behind the upper fall, the great ledge, the bank on the right, the low shelf near us
        stones=((24, 34, 14, 22, 4), (33, 63, 9, 20, 2), (42, 46, 8, 18, 3), (56, 63, 8, 22, 4), (17, 27, 22, 34, 4), (22, 50, 20, 35, 2), (43, 63, 20, 37, 3), (54, 63, 25, 41, 4)),
        falls=((((11, 35, 41), (14, 34, 41), (15, 33, 42), (18, 32, 43)), 3, ((35, 38, 5),)), (((9, 47, 55), (12, 47, 55), (13, 46, 56), (18, 45, 56)), 5, ((48, 49, 6), (53, 55, 4))),
               (((20, 26, 31), (24, 26, 32), (25, 25, 33), (29, 24, 34), (30, 23, 34), (34, 22, 35)), 8, ((27, 29, 8),)), (((21, 35, 41), (25, 34, 41), (26, 33, 42), (34, 33, 44)), 9, ((36, 37, 7), (40, 41, 4))),
               (((20, 47, 49), (26, 47, 49), (27, 48, 51), (34, 48, 52)), 11, ((47, 47, 5),))),
        mid=(17, 60, 35, 40), top=(33, 57, 19, 19),
        foams=((32, 44, 18), (46, 56, 18), (21, 45, 34), (47, 52, 34)),
        shelf=((7, 17, 35, 43, 4), (16, 25, 39, 44, 3), (36, 43, 39, 43, 2), (51, 64, 38, 47, 4)),
        spills=((((39, 26, 35), (41, 26, 35), (43, 25, 36)), 13, ((27, 29, 2), (33, 34, 3))), (((40, 44, 50), (43, 43, 51)), 17, ((46, 47, 2),))),
        spillfoam=((24, 36, 43), (43, 51, 43)),
        pool=44, left=36, rows=((36, 6.0), (44, 5.0), (50, 3.8), (63, 2.6)),
        glints=((46, 27, 33, 7.0), (47, 19, 24, 6.4), (48, 29, 32, 6.4), (50, 11, 17, 6.0), (53, 23, 28, 5.6), (60, 44, 51, 4.6), (62, 55, 60, 4.4), (58, 54, 58, 5)),
        bed=((37, 62, 4.5, 3.4), (47, 63, 5, 4.4), (61, 61, 4, 4.0), (32, 59, 2.4, 2.8), (27, 64, 4, 3.6)),
        shine=((24, 45, 5), (27, 46, 5), (25, 47, 4), (28, 49, 4), (44, 45, 5), (46, 46, 4), (45, 48, 4)),
        bar=((0, 12, 33, 37, 5),),
        birches=((((3.6, 0), (3.6, 34)), 3, 34, ((7, 2), (12, 1), (17, 2), (22, 1), (26, 2), (30, 1))), (((11, 2), (11, 33)), 2, 33, ((9, 1), (18, 1), (24, 1), (29, 1)))),
        leaves=((3, 3, 7, 4), (13, 5, 6, 4), (1, 11, 4, 3), (19, 2, 5, 3), (15, 11, 3.6, 2.4)),
        rock=((5, 12, 48, 57, 4), (10, 18, 51, 57, 3)),
        kids=((35, 56), (43, 54), (49, 58)), adult=(55, 48), seat=((58, 64, 46, 49, 3), (54, 64, 49, 51, 4)),
        ducks=(61, 55, 25),
    ),
    False: dict(
        sky=[(0, 1.0), (8, 1.75), (18, 3.25), (24, 5.5), (29, 8.0)],
        lake=(0, 24, 31, 41),
        spruces=((53, 6, 15, 2), (57, 1, 15, 3), (62, -5, 16, 4)),
        back=((19, 31, 3, 2),),
        stones=((51, 63, 14, 29, 2), (51, 54, 13, 24, 4), (62, 64, 12, 27, 4), (13, 23, 31, 41, 4), (20, 48, 28, 41, 2), (42, 63, 28, 43, 3), (54, 63, 32, 45, 4)),
        falls=((((14, 55, 60), (19, 55, 60), (20, 55, 61), (27, 55, 62)), 5, ((56, 57, 6), (60, 60, 4))),
               (((28, 24, 29), (31, 24, 30), (32, 23, 31), (35, 22, 32), (39, 21, 33)), 8, ((25, 27, 6),)), (((28, 33, 39), (31, 32, 39), (32, 31, 40), (39, 31, 42)), 9, ((34, 35, 5), (38, 39, 3))),
               (((28, 45, 47), (33, 45, 47), (34, 46, 49), (39, 46, 50)), 11, ((45, 45, 5),))),
        mid=(15, 60, 40, 43), top=(55, 63, 28, 28),
        foams=((55, 62, 27), (20, 43, 39), (45, 50, 39)),
        shelf=((6, 15, 39, 46, 4), (14, 23, 42, 47, 3), (34, 41, 42, 45, 2), (50, 64, 41, 50, 4)),
        spills=((((42, 24, 33), (44, 24, 33), (46, 23, 34)), 13, ((25, 27, 2), (31, 32, 3))), (((43, 42, 48), (46, 41, 49)), 17, ((44, 45, 2),))),
        spillfoam=((22, 34, 46), (41, 49, 46)),
        pool=47, left=40, rows=((39, 6.0), (47, 5.0), (52, 3.8), (63, 2.6)),
        glints=((49, 25, 31, 7.0), (50, 18, 22, 6.4), (51, 27, 30, 6.4), (53, 12, 16, 6.0), (55, 22, 27, 5.6), (59, 30, 34, 5.0), (62, 41, 47, 4.6), (58, 58, 62, 5)),
        bed=((37, 63, 4.5, 3.6), (47, 64, 5, 4.4), (61, 63, 4, 4.0), (32, 60, 2.4, 2.8)),
        bar=((0, 14, 38, 41, 5),),
        birches=((((3.6, 0), (3.6, 39)), 3, 39, ((15, 2), (18, 1), (22, 2), (26, 1), (30, 2), (35, 1))), (((11, 4), (11, 38)), 2, 38, ((16, 1), (21, 1), (28, 1), (34, 1)))),
        leaves=((2, 3, 6, 4), (10, 5, 3.6, 3), (1, 11, 4, 3), (12, 11, 2, 2), (8, 1, 4, 2)),
        rock=((5, 12, 49, 57, 4), (10, 18, 52, 57, 3)),
        kids=((35, 58), (43, 56), (49, 60)), adult=(55, 50), seat=((58, 64, 48, 50, 3), (54, 64, 51, 53, 4)),
        ducks=(61, 56, 25),
    ),
}
KID = (dict(h=('mn_hair', 1.0), S=('mn_skin', 4.2), s=('mn_skin', 3.0), e=('mn_hair', 0.0), C=('mn_yellow_cloth', 6.4), c=('mn_yellow_cloth', 4.6), T=('mn_violet_cloth', 4.6), t=('mn_violet_cloth', 3.0)),
       dict(h=('mn_hair', 4.6), S=('mn_skin', 8.0), s=('mn_skin', 6.4), e=('mn_hair', 2.0), C=('mn_red_cloth', 5.0), c=('mn_red_cloth', 3.4), T=('mn_blue_cloth', 4.0), t=('mn_blue_cloth', 2.6)),
       dict(h=('mn_hair', 2.0), S=('mn_skin', 6.6), s=('mn_skin', 5.0), e=('mn_hair', 0.6), C=('mn_teal', 5.4), c=('mn_teal', 3.6), T=('mn_teal', 4.0), t=('mn_teal', 3.0)))
GROWN = dict(y=('mn_canoe', 4.4), Y=('mn_canoe', 6.8), h=('mn_hair', 2.6), S=('mn_skin', 6.0), s=('mn_skin', 4.6), e=('mn_hair', 1.0), C=('mn_white', 7.0), c=('mn_white', 4.6), T=('mn_blue_cloth', 5.0), t=('mn_blue_cloth', 3.4))
DUCK = dict(R=('mn_chipmunk', 4.4), r=('mn_chipmunk', 3.2), b=('mn_flame', 3.5), G=('mn_grey', 5.0), g=('mn_grey', 3.4), d=('mn_grey', 1.6), W=('mn_white', 8.0), w=('mn_white', 5.0))
DOWN = dict(o=('mn_chipmunk', 2.6), r=('mn_chipmunk', 4.6), R=('mn_chipmunk', 4.4), y=('mn_canvas', 7.6), b=('mn_canvas', 2.6), B=('mn_canvas', 3.8), w=('mn_canvas', 7.6))
LAP, STEP = 96, 3
BROOD = ((8, 0), (13, 1), (17, 0), (22, 0))      # how far behind the hen each duckling swims, and how many rows lower


def course(d, plan):
    """Where a bird is after d px of the round: out from the left edge along the near row, round to the right, and back to the left along the far row, behind the boulder; the rest of the lap lies off the panel."""
    near, far, turn = plan
    d = d % LAP
    run, arc = turn + 18, 12
    if d < run:
        return d - 18, near, 'side', False
    if d < run + arc:
        a = math.pi * (d - run) / arc
        return turn + 2.0 * math.sin(a), (near + far) / 2 + (near - far) / 2 * math.cos(a), 'turn', a > math.pi / 2
    return turn - (d - run - arc), far, 'side', True


def family(T, p, plan, back):
    """The hen and her ducklings, those on the far row (back) or on the near one."""
    for k, (late, low) in list(enumerate(((0, 0),) + BROOD))[::-1]:
        x, y, kind, flip = course(plan[2] + 16 + STEP * p - late, plan)
        if (y < (plan[0] + plan[1]) / 2) != back:
            continue
        rows, wear = (HEN, DUCK) if k == 0 else (CHICK, DOWN)
        x, y, w = math.floor(x + 0.5), math.floor(y + 0.5) + low, len(rows[kind][0])
        if x - w // 2 + w < (5 if k == 0 else 2):          # no scrap of a bird at the panel's edge
            continue
        T.sprite(rows[kind], x - w // 2, y, wear, flip=flip)
        for c in range(w - 1 if k else w):
            T.dot(x - w // 2 + c, y + 1, 'mn_goose_pool', 1.4 if c % 4 != 3 else 4.8)


# the boy's part over the 32 poses, as (first pose, pose, age of the splash): he bends, splashes the water softly with both hands and straightens
BOY = ((0, 'stand', 0), (9, 'stoop', 0), (11, 'splash', 0), (13, 'splash', 1), (14, 'splash', 2), (15, 'splash', 3), (16, 'splash', 4), (18, 'stoop', 0), (20, 'stand', 0))
# the girl's, on the frames when the water holds still: (first step of 16, pose): she points at the ducks, lets her arm down while they are away and points again
GIRL = ((0, 'point'), (5, 'watch'), (13, 'point'))
# drops thrown up by his hands, by age: (columns ahead of his hands, rows up, step)
DROPS = {1: ((1, 1, 8.0), (2, 1, 7.0)), 2: ((1, 2, 8.4), (3, 3, 8.4), (3, 1, 7.0), (5, 2, 7.6)), 3: ((2, 3, 7.6), (4, 3, 8.0), (6, 1, 7.6)), 4: ((5, 1, 7.0),)}


def children(T, p, q, places):
    """The small one, the girl and the boy, far ones first, each with a waterline."""
    (gx, gy), (sx, sy), (bx, by) = places
    wade(T, 'small', sx, sy, KID[2])
    wade(T, [v[1] for v in GIRL if v[0] <= q][-1], gx - 1, gy, KID[0])
    _, kind, age = [v for v in BOY if v[0] <= p][-1]
    wade(T, kind, bx, by, KID[1], flip=True)
    for dx, up, step in DROPS.get(age, ()):
        T.dot(bx + 6 + dx, by - up, 'mn_fall', step)
    if age:
        for c in (-1, 0, 1, 2):
            T.dot(bx + 6 + c + age // 2, by + 1, 'mn_goose_pool', 8.0 - 0.8 * (age > 3))


def scene(art, p=0, q=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    lake(T, *P['lake'])
    for s in P['spruces']:
        spruce(T, *s)
    crown(T, P['back'], light=-0.6, seed=31)
    ledges(T, P['stones'])
    a, b, r0, r1 = P['mid']
    pool(T, (YY >= P['pool']) | ((XX < 20) & (YY >= P['left'])), P['rows'])
    pool(T, (XX >= a) & (XX <= b) & (YY >= r0) & (YY <= r1), ((r0, 6.4), (r1, 4.4)), seed=8)
    a, b, r0, r1 = P['top']
    pool(T, (XX >= a) & (XX <= b) & (YY >= r0) & (YY <= r1), ((r0, 6.0), (r1 + 1, 6.0)), seed=9)
    for rows, seed, tea in P['falls']:
        strand(T, rows, p, seed, tea)
    for a, b, row in P['foams']:
        foam(T, a, b, row, p, seed=a)
    ledges(T, P['shelf'])
    for rows, seed, tea in P['spills']:
        strand(T, rows, p, seed, tea)
    for a, b, row in P['spillfoam']:
        foam(T, a, b, row, p, seed=a)
    ledges(T, P['bar'])
    for pts, wide, low, marks in P['birches']:
        birch(T, pts, wide, low, marks)
    crown(T, P['leaves'])
    bed(T, P['bed'])
    glints(T, P['glints'], p)
    family(T, p, P['ducks'], True)
    ledges(T, P['rock'])
    ledges(T, P['seat'])
    T.sprite(ADULT, *P['adult'], GROWN)
    children(T, p, q, P['kids'])
    family(T, p, P['ducks'], False)
    return T


def frame_at(p, art, q=0):
    im = np.zeros((N, N, 3))
    scene(art, p, q).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, (k + 1) // 3 % 16), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('mn_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
