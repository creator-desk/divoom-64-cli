"""monarch-firs: a shaft of sun wakes one bough of sleeping monarchs, the wood fills with them, and one sits down on a walker's hat; the fir woods of Michoacán, Mexico, for 13 March 2028, on a 64x64 LED panel.

The picture. A high wood of oyamel firs in blue-green shade, its straight trunks going up out of the picture. Long uneven bunches of monarchs hang from the boughs like shingles, in the dusky orange of folded wings, more of them faint in the haze. One great bough bends from the right under four bunches. At the foot stand two small walkers of today, a young one with black curls in a pink jacket and an older one with grey hair, a plain straw hat and a light blue jacket, both with their heads back.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One shaft of sun comes in from the right and slides on to the great bough. The bunches light up, the wings turn bright orange, and from the foot of each bunch upward they let go. The bough springs up as the weight leaves it and the cloud drifts through the sunbeam and the wood. One settles on the brim of the hat. The young one lays a hand on the other's sleeve, and neither dares to breathe.

How the loop closes. The beam fades and the wood cools. Every butterfly flies home in view and hangs up again where it was, the uppermost first, and the bough sinks step by step under them. The one on the hat goes last. Then all is quiet, and the first picture stands again.

The face. The great bough hangs below row 28 and the beam comes in under the clock. Clock and date stand on plain blue-green air with the light text pair; clusters and trunks keep to the sides, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, each from a page that was read. The Gymnosperm Database on Abies religiosa: usually 40 m high, one straight round trunk up to 2 m thick, old bark dark grey-brown and deeply fissured, long slender branches that become level or hanging, needles set like a comb. Wikipedia on the same fir: 25 to 50 m, from 2,100 to 4,100 m above the sea, and the monarchs' preferred tree. Wikipedia on the Monarch Butterfly Biosphere Reserve: butterflies there from October to March, trees that look orange and branches that sag under the weight, paths with guides. Wikipedia on the monarch: 8.9 to 10.2 cm across the wings, tawny orange with black veins and margins and white spots, the underside yellow-brown at the wing tips, and the sun warms them enough to fly. México Desconocido, for visitors: no noise, do not touch them, look over your clothes before you leave so that none goes with you.

Sizes. About 11 px to the metre at the walkers: the older one 18 rows with the hat tipped back, the young one 16. The bunches on the great bough are 13 to 27 rows long in the art and 9 to 19 on the face. The near trunk is 8 px, about 0.7 m. A flying monarch would be 1 px across at the walkers' distance; the large ones are 9 px, the middle ones 5, the small ones 2 to 3.

Where it departs from them. The large butterflies are about eight times life size, or closer to us than the bough, and even the small ones two or three times. A real bunch holds thousands; here a few dozen. A real cloud does not go back within seconds to the bough it left. The clusters hang lower, and closer to the way, than a visitor should expect; that and the lengths of the bunches are choices of the picture, not measures.

New here: the ramps mx_firhaze, mx_firbark, mx_monarchwing, mx_farmonarch; the light text pair on mx_firhaze up to step 3.7; `trunk`, `needles`, `roost`, `hung`, `rim`, `bend`, `flock`, `glide`, `clear`, `launch`, `rider`, `fliers`, `beam`, `walkers`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'monarch-firs'
FRAMES, SPEED = 48, 200
META = {"title": "A Forest of Butterflies", "category": "nature",
        "description": "Monarch butterflies sleep in long orange bunches under the firs of Michoacán. A shaft of sun finds one bough, it bursts into the air, and two walkers look up: one butterfly has chosen a hat, and nobody dares to breathe until it goes home. "
                       "#monarchbutterfly #michoacan #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_fir': pk.make_ramp(['#081A28', '#123440', '#24544C', '#4E7C58', '#90A870', '#E6DCA0']),
    'mx_monarch': pk.make_ramp(['#1A0C16', '#6A2214', '#D0560E', '#F68C1E', '#FFC05A', '#FFEEC0']),
    'mx_firhaze': pk.make_ramp(['#0A222E', '#183F4C', '#356A6C', '#6C9C88', '#B8CA9C', '#F8EAB8']),
    'mx_firbark': pk.make_ramp(['#131A2A', '#2D343E', '#55524F', '#857567', '#B8A083', '#F0DAAE']),
    'mx_monarchwing': pk.make_ramp(['#1C1220', '#5A2C28', '#A85A2C', '#DC9048', '#F8C880', '#FFF2CC']),
    'mx_farmonarch': pk.make_ramp(['#2A3440', '#504A48', '#86654E', '#B08460', '#D8B684', '#F6E6B4']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('mx_firhaze',)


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

# floor: first row of the wood's floor far off; bough: the great bough, (column, row) from the trunk to its tip when it is bare; bunches: along it, (share of the way, half width, rows long)
PLAN = {
    True: dict(floor=52, haze=[(0, 4.0), (18, 4.2), (36, 4.8), (52, 6.0)], trunk=59, beam=(63, 2), feet=61,
               bough=[(58, 15), (50, 13), (42, 13), (34, 15), (25, 19)], sag=5,
               bunches=[(.12, 2.5, 15), (.37, 3.9, 27), (.65, 3.3, 20), (.92, 2.4, 13)]),
    False: dict(floor=54, haze=[(0, 3.2), (14, 3.4), (26, 3.7), (36, 5.0), (54, 6.2)], trunk=61, beam=(63, 21), feet=62,
                bough=[(60, 31), (52, 30), (44, 30), (37, 31), (30, 33)], sag=4,
                bunches=[(.13, 2.5, 11), (.40, 3.7, 19), (.68, 3.0, 14), (.93, 2.2, 9)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


# ---- the wood
# far trunks: column, half width, distance 1 (far) to 0
FAR = [(3, 1.0, .9), (9, .6, 1.0), (15, 1.2, .7), (21, .6, 1.0), (26, .9, .9), (32, .5, 1.0), (37, 1.2, .75), (43, .6, 1.0), (48, .9, .85), (54, .6, 1.0), (61, 1.0, .9)]
# nearer trunks: column, half width, lean over the whole height
MIDDLE = {True: [(2, 2.4, .8)], False: [(3, 2.2, .6)]}
# clusters far off: column, row, half width, rows
FARS = {True: [(28, 8, 1.4, 10), (18, 30, 1.2, 8), (35, 3, 1.1, 7)], False: []}
# boughs that only hang: root column, row, tip column, row, thickness, depth 0 near to 1; then their bunches as (share, half width, rows, seed)
SPRAYS = {True: [(15, 24, -1, 8), (15, 41, 1, 7), (37, 47, -1, 8), (48, 46, 1, 6), (26, 20, -1, 7)], False: [(48, 51, 1, 6)]}
BOUGHS = {
    True: [((2, 0), (21, 5), 2.8, .1, [(.30, 2.5, 21, 8), (.68, 2.4, 15, 9), (.95, 1.5, 7, 12)]),
           ((60, -2), (38, 0), 2.8, .1, [(.30, 2.4, 7, 10), (.66, 2.6, 6, 11)])],
    False: [((3, 2), (8, 6), 2.0, .2, [(.8, 1.7, 13, 6)]), ((3, 29), (18, 33), 2.0, .3, [(.45, 2.2, 11, 8), (.88, 1.7, 8, 9)]),
            ((66, 0), (55, 4), 2.4, .2, [(.84, 1.9, 15, 10)])],
}


def trunk(T, x, half, lean, dim, seed, foot):
    """A straight fir trunk that goes up out of the picture: fissured bark, its right side a little lighter."""
    c = x + lean * (YY - 32) / 64.0
    w = half + .9 * np.clip((YY - foot + 7) / 7.0, 0, 1) ** 2
    d = (XX - c) / w
    bark = vn(XX / 1.15 + seed, YY / 5.5, 1.0, seed) - .5
    T.put((np.abs(d) <= 1) & (YY <= foot), 'mx_firbark', whole(np.clip(3.1 + 1.0 * d + 2.4 * bark + dim, .6, 7), 2))


def needles(T, pts, thick, dim, seed):
    """A fir bough from the side: a thin limb with flat sprays that droop, the outermost ones longest. pts: (column, row) from the trunk outward."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    a, b = min(xs), max(xs)
    o = np.argsort(xs)
    mid = np.round(np.interp(XX, np.array(xs)[o], np.array(ys)[o]))
    t = np.clip(np.abs(XX - xs[0]) / max(1, b - a), 0, 1)
    saw = _hash(np.floor(XX / 2.0), 0 * XX, seed)
    low = np.round(thick * (.55 + .8 * saw) * (1 - .55 * t))
    high = np.round(1.2 * _hash(np.floor((XX + 1) / 2.0), 0 * XX, seed + 3) * (1 - .5 * t) + .3)
    on = (XX >= a) & (XX <= b) & (YY >= mid - high) & (YY <= mid + low)
    T.put(on, 'mx_fir', whole(np.clip(3.4 - .55 * (YY - mid) + 1.4 * (vn(XX / 1.5 + YY * .7, YY / 1.5, 1.0, seed) - .5) + dim, .8, 8), 2))


def roost(x, y, half, rows, seed):
    """Where the sleepers of one bunch hang: (column, row) from the bough down, in uneven rows like shingles, widest above the middle, ragged at the foot."""
    out = []
    n = max(1, int(round((rows - 2) / 2.0)))
    for j in range(n):
        t = j / max(1, n - 1)
        w = half * (np.interp(t, [0, .2, .55, .8, 1], [.8, 1.0, .84, .5, .16]) + .3 * (_hash(j, seed, 5) - .5))
        k = max(1, int(round(2 * w / 2.2)))
        for i in range(k):
            u = (i + .5) / k * 2 - 1
            out.append((float(x + u * w + (.5 if j % 2 else -.5) + .6 * (_hash(seed, j, 8) - .5)), float(y + j * 2.0 + .8 * (_hash(i, j, seed + 1) - .5) + .7 * u * u)))
    return out


# one sleeper: wings folded, head up, hanging point down; l the lighter middle of the wing, o its dusky side, t the tip
HANG = [['lo.', 'llo', 'olt', '.t.'], ['.ol', 'oll', 'tlo', '.t.'], ['ol.', 'olo', 'llt', 't..'], ['.lo', 'olo', 'tll', '..t']]


def hung(T, x, y, seed, dim=0.0, name='mx_monarchwing'):
    x, y = int(round(x)), int(round(y))
    v = dim + 1.0 * (float(_hash(seed, 3, 1)) - .5)
    T.sprite(HANG[int(_hash(seed, 1, 2) * 4)], x - 1, y + 3, {'l': (name, 4.9 + v), 'o': (name, 4.2 + v), 't': (name, 3.2 + v)})


def rim(T, C):
    """Lay the sleepers of layer C over T, with the dark rims of the outermost wings along the lower left edge of each bunch."""
    on = C.step >= 0
    hole = ~on & shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1)
    C.put(hole, 'mx_monarchwing', 3.6)
    on |= hole
    foot = on & ~shifted(on, 0, -1)
    side = on & ~shifted(on, 1, 0)
    C.step[foot] = 1.7
    C.step[side & ~foot] = np.minimum(C.step, 3.0)[side & ~foot]
    stack(T, C)
    out = shifted(on, 1, 0) & ~on & shifted(on, 0, -1) & (_hash(XX, YY, 71) > .72)       # here and there a single wing stands out, its rim dark below
    T.put(out, 'mx_monarch', 4.6)
    T.put(shifted(out, 0, 1) & ~on, 'mx_monarch', 1.4)


def backdrop(T, art):
    P = PLAN[art]
    air = sky_steps(P['haze'], YY) + .5 * (vn(XX / 9.0, YY / 16.0, 1.0, 3) - .5)
    T.put(YY >= 0, 'mx_firhaze', whole(air, 4))
    for x, h, d in FAR:
        on = np.abs(XX - x - .5 * np.sin(x)) <= h
        T.lift(on & (YY < P['floor'] + 1), -(1.0 if art else np.where(YY < 28, .45, .9)) * (1.35 - d) * 1.6)
    for x, y0, way, long in SPRAYS[art]:                                       # bare boughs of the far firs: flat sprays that droop at the tip
        u = (XX - x) * way
        y1 = np.round(y0 + .035 * u * u)
        T.lift((u > .5) & (u <= long) & (YY >= y1) & (YY <= y1 + 1 + (np.floor(XX / 2) % 2) * (u < long * .7)), -.8)
    for i, (x, y, h, rows) in enumerate(FARS[art]):
        root = min((q[0] for q in FAR), key=lambda q: abs(q - x) if abs(q - x) > h + .5 else 99)
        way = 1 if x > root else -1
        u = (XX - root) * way
        end = abs(x - root) + h + 1
        T.lift((u >= 0) & (u <= end) & (np.abs(YY - np.round(y - 1.5 + .09 * u + 1.2 * (u / end) ** 2)) <= (u < end - 1) * .9), -1.7)
        t = np.clip((YY - y) / rows, 0, 1)
        w = h * np.interp(t, [0, .3, 1], [.9, 1.15, .3]) + .3 * (_hash(XX * 0, YY, 40 + i) - .5)
        T.put((YY >= y) & (YY <= y + rows) & (np.abs(XX - x) <= w), 'mx_farmonarch', whole(4.2 + 1.2 * (_hash(XX, YY, 41) - .5) - .8 * (np.abs(XX - x) > w - 1), 2))
    # the floor: moss and litter, a trodden way
    top = P['floor'] + np.round(1.6 * (vn(XX / 7.0, 0 * XX, 1.0, 31) - .5))
    g = YY - top
    T.put(g >= 0, 'mx_fir', whole(np.clip(4.8 - .22 * g + 2.2 * (vn(XX / 3.2, YY * 1.1, 1.0, 32) - .5), 1.4, 7), 2))
    way = (g >= 2) & (np.abs(XX - 27 - .9 * (YY - 56)) < 6 + 1.3 * g + 2 * (vn(0 * XX, YY, 1.0, 33) - .5))
    T.put(way, 'mx_firbark', whole(np.clip(5.2 - .1 * g + 1.6 * (vn(XX / 3.0, YY * 1.5, 1.0, 34) - .5), 2, 7), 2))
    for x, h, lean in MIDDLE[art]:
        trunk(T, x, h, lean, -.1, x, P['floor'] + 3)
    C = Tones()
    for k, (a, b, th, far, bun) in enumerate(BOUGHS[art]):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1.2)
        needles(T, [a, m, b], th, -.6 + 1.6 * far, 60 + k)
        for s, half, rows, seed in bun:
            x = a[0] + (b[0] - a[0]) * s
            y = np.interp(s, [0, .5, 1], [a[1], m[1], b[1]]) + 1
            R = roost(x, y, half, rows, seed)
            for i, (u, v) in sorted(enumerate(R), key=lambda q: -q[1][1]):
                hung(C, u, v, seed * 50 + i, -.4)
    rim(T, C)
    trunk(T, P['trunk'] + art, 3.4 + art, .8, -.4, 77, P['floor'] + 6)


# ---- the great bough
def load(art, p):
    """How far the bough hangs down under its sleepers at pose p, 0 bare to 1 full."""
    F = flock(art)
    return sum(1 for f in F if f['big'] and not f['leave'] <= p < f['back']) / max(1, sum(f['big'] for f in F))


def bend(art, x, full):
    P = PLAN[art]
    a, b = P['bough'][0][0], P['bough'][-1][0]
    t = np.clip((a - np.asarray(x, float)) / (a - b), 0, 1)
    return np.round(P['sag'] * full) * t ** 1.4


def bough_row(art, x):
    B = PLAN[art]['bough'][::-1]
    return np.interp(x, [q[0] for q in B], [q[1] for q in B])


def flock(art):
    """Every butterfly that flies: where it sleeps, when it opens, leaves and comes back."""
    if art not in _FLOCK:
        P = PLAN[art]
        a, b = P['bough'][0][0], P['bough'][-1][0]
        out = []
        for k, (s, half, rows) in enumerate(P['bunches']):
            x = a + (b - a) * s
            for u, v in roost(x, 1.5, half, rows, 20 + k):
                out.append(dict(x=u, at=x, y=v + bough_row(art, x), big=True, id=len(out)))
        for f in out:
            i = f['id']
            deep = sum(g['y'] < f['y'] for g in out if g['at'] == f['at']) / max(1, sum(g['at'] == f['at'] for g in out) - 1)     # 0 at the bough, 1 at the foot of its bunch
            wave = .5 * deep + .5 * np.clip((60 - f['x']) / 34.0, 0, 1)
            f['open'] = int(round(6 + 3.0 * wave + .8 * _hash(i, 1, 9)))
            f['leave'] = int(round(9 + 5.2 * (1 - deep) + .8 * (f['at'] < 40)))
            f['back'] = int(round(22.6 + 5.2 * deep))
        n = len(out)
        for k, (x, y) in enumerate(LOOSE[art] + HIDDEN[art]):
            out.append(dict(x=x, at=x, y=y, big=False, seen=k < len(LOOSE[art]), id=n + k, open=99, leave=11 + (k * 5) % 5, back=22 + (k * 7) % 7))
        _FLOCK[art] = out
        launch(art, out)
    return _FLOCK[art]


_FLOCK = {}
# single ones at the edges of the other bunches, which join in: column and row of the wing that stands out
LOOSE = {True: [(4, 8), (18, 13), (10, 16), (21, 8), (11, 13), (5, 11), (6, 19), (43, 3), (55, 3), (47, 3), (16, 16)],
         False: [(5, 10), (8, 14), (6, 18), (8, 35), (12, 37), (18, 38), (57, 10), (58, 15)]}
# and some from the far clusters, too small to be seen before they fly
HIDDEN = {True: [(28, 12), (28, 16), (18, 33), (17, 36), (36, 7)], False: [(39, 41), (45, 40)]}




def great_bough(T, art, p):
    P, full = PLAN[art], load(art, p)
    pts = [(x, y + float(bend(art, x, full))) for x, y in P['bough']]
    needles(T, pts, 2.6, 0.0, 90)
    C = Tones()
    for f in sorted((f for f in flock(art) if f['big']), key=lambda f: -f['y']):
        if f['leave'] <= p < f['back']:
            continue
        x, y = f['x'], f['y'] + float(np.round(bend(art, f['at'], full)))
        hung(C, x, y, f['id'], .5 if f['open'] <= p < f['leave'] else 0.0, 'mx_monarch' if f['open'] <= p < f['leave'] else 'mx_monarchwing')
    rim(T, C)


# butterflies in the air, drawn by hand, all heading right: k black rim and veins, o orange, l lit orange, w a pale spot on the rim, b the body. Never level: body aslant, the near wing larger than the far one
# the one that sits: near wing and far wing apart, or nearly shut; its body lies along the brim
RIDER = {'half': ['kk....k.', 'kolk.kow', 'kookkok.', '.kolook.', '..kook.b', '...kbbb.'], 'narrow': ['.kk..kk.', '.kokkow.', '.koookk.', '..kolok.', '..kook.b', '...kbbb.']}
BIG = {
    # wings shut above the back, seen from the side: the paler underside
    'shut': ['kkkw...', 'kqppk..', 'kpqkpk.', '.kqpkqk', '.kpkqkb', '.kqpkbb', '..kkk..'],
    # half open: the near wing broad, the far one a narrow strip behind it
    'half': ['kk...kk.', 'kok.kolk', 'kookkook', '.kolkolk', '.wkook.b', '..kolkb.', '...kbb..', '..bb....'],
    # open, seen from above, banking
    'open': ['......kkw', '.kkk.klok', 'wolokkook', 'kooobook.', '.kkobkk..', '..kbolk..', '.kokkok..', '..kk.kk..'],
    # wings pressed down, seen from the side
    'down': ['.....b..', '...bbb..', '..kobkk.', '.koobook', 'kollkkok', 'kook..kk', 'wkk.....'],
}
MID = {'shut': ['kk..', 'kqpk', '.kqb', '.kk.'], 'half': ['ko.ok', 'kookk', '.kob.', '..b..'], 'open': ['...ok', 'ok.oo', 'oobo.', '.kok.', '.ok..'], 'down': ['..b..', '.kbk.', 'kookk', 'ok.ok']}
SMALL = {'half': ['o.', 'lo'], 'open': ['.lo', 'o..']}


def wings(v, size='BIG'):
    return dict(k=('mx_monarch', .9 if size == 'BIG' else 3.0), o=('mx_monarch', 4.6 + v), l=('mx_monarch', 5.8 + v), w=('mx_monarch', 9.0), b=('mx_monarch', .9), p=('mx_monarchwing', 5.8 + v), q=('mx_monarchwing', 4.4 + v))


# where the large ones drift to in the middle of the flight, and which way they head; the first is the one that likes the hat
SPOTS = {True: [None, (34, 8), (14, 28), (48, 41), (50, 8)],
         False: [None, (41, 36), (63, 22), (47, 49)]}
ODD = {True: {12: 1, 57: 1}, False: {1: 1, 25: 1}}                           # large ones that move on the odd poses, found by trying every share: the lowest largest step
RIDE = (16, 27)                                                                # poses of landing on the hat and of leaving it


def glide(f, p):
    """Where a flying butterfly is at pose p: quickly out, a slow drift, and home."""
    q = p - (p + f['par']) % 2
    q = max(q, f['leave'])
    u = (q - f['leave']) / (f['back'] - f['leave'])
    e = min(1.0, min(u, 1 - u) / .36)
    e = e * e * (3 - 2 * e)
    r = f['id'] * 2.4
    x = f['x'] + f['dx'] * e + 2.2 * e * np.sin(4.4 * u + r)
    y = f['y'] + f['dy'] * e + 1.4 * e * np.cos(5.6 * u + r) - 2.0 * np.sin(np.pi * u) * e
    return int(np.round(x)), int(np.round(y))


def clear(art, f):
    """Does the whole way keep off the clock and off the walkers?"""
    h = {'BIG': 5, 'MID': 3, 'SMALL': 1}[f['size']]
    for p in range(f['leave'], f['back']):
        x, y = glide(f, p)
        if not art and x + h >= 10 and x - h <= 54 and y - h < 28:
            return False
        if f['size'] != 'BIG' and 14 < p < 28 and 20 < x < 35 and PLAN[art]['feet'] - 30 < y:                  # room round the one on the hat
            return False
        if 3 - h < x < 28 + h and y + h > PLAN[art]['feet'] - 20:
            return False
        if x < -1 or x > 64 or y < 0:
            return False
    return True


def launch(art, out):
    """Give each flier its size and its way."""
    big = [i for i, f in enumerate(out) if f['big']]
    chosen = []
    for q in SPOTS[art]:                                                       # each from the place nearest to its spot, no two from one place
        qx, qy = q or hat_tip(art)
        chosen.append(min(big, key=lambda i: np.hypot(out[i]['x'] - qx, out[i]['y'] - qy) + (0 if all(np.hypot(out[i]['x'] - out[j]['x'], out[i]['y'] - out[j]['y']) > 9 for j in chosen) else 99)))
    for f in out:
        k = chosen.index(f['id']) if f['id'] in chosen else None
        f['size'] = 'BIG' if k is not None else 'MID' if f['big'] and f['id'] % 6 == 0 else 'SMALL'
        f['ride'], f['par'] = k == 0, ODD[art].get(f['id'], 0) if k is not None else 1 - f['id'] // 6 % 2 if f['size'] == 'MID' else f['id'] % 2
        if f['ride']:
            f['leave'], f['back'] = 11, 31
            f['dx'] = f['dy'] = 0
            continue
        if k is not None:
            f['dx'], f['dy'] = SPOTS[art][k][0] - f['x'], SPOTS[art][k][1] - f['y']
            continue
        far = 22 if f['big'] else 11
        for n in range(60):
            j = f['id'] * 7 + n
            tx, ty = 64 * ((.5 + j * .7548777) % 1), (4 if art else 6) + 46 * ((.5 + j * .5698403) % 1)
            dx, dy = tx - f['x'], ty - f['y']
            c = min(1.0, far / max(1.0, float(np.hypot(dx, dy))))
            f['dx'], f['dy'] = dx * c, dy * c
            if clear(art, f):
                break
        else:
            f['dx'], f['dy'] = 0, 5


def rider(art, p):
    """The one on the hat: (column, row) of its feet, or None when it is asleep."""
    f = next(f for f in flock(art) if f.get('ride'))
    hx, hy = hat_tip(art)
    if not f['leave'] <= p < f['back']:
        return None
    if RIDE[0] <= p < RIDE[1]:
        return hx, hy
    p = p if p >= RIDE[1] else max(f['leave'], p - p % 2)                      # one move every other pose, against the beat of its neighbours
    a, b, u = ((f['x'], f['y'] + 4), (hx, hy), (p - f['leave'] + .6) / (RIDE[0] - f['leave'])) if p < RIDE[0] else ((hx, hy), (f['x'], f['y'] + 4), (p - RIDE[1] + 1) / (f['back'] - RIDE[1]))
    return int(round(a[0] + (b[0] - a[0]) * u)), int(round(a[1] + (b[1] - a[1]) * u - (4 if art else 2) * np.sin(np.pi * u)))


def fliers(T, art, p):
    """The cloud: small ones first, large ones last."""
    for size in ('SMALL', 'MID', 'BIG'):
        for f in flock(art):
            if f['size'] != size or f.get('ride') or not f['leave'] <= p < f['back']:
                continue
            x, y = glide(f, p)
            ahead = glide(f, min(p + 2, f['back'] - 1))[0] - glide(f, max(p - 2, f['leave']))[0]
            pose = ('half', 'open')[((p + f['par']) // 2 + f['id']) % 2]
            rows = globals()[size][pose]
            T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, wings(0.0, size), ahead < 0)
    r = rider(art, p)
    if r:
        sits = RIDE[0] <= p < RIDE[1]
        if sits:
            rows = RIDER[at_pose({16: 'half', 19: 'narrow', 21: 'half', 25: 'narrow'}, p)]
            T.sprite(rows, r[0] - 5, r[1], wings(.6))
        else:
            rows = (MID if p > 29 else BIG)[('half', 'open')[p // 2 % 2 if p < 27 else (p + 1) // 2 % 2]]
            T.sprite(rows, r[0] - 4, r[1] + 1, wings(.3, 'MID' if p > 29 else 'BIG'), p < RIDE[0])


# ---- the two walkers, facing right with their heads back
OLD = ['..AAA...b..',
       '.AAAAABbb..',
       '.AAABBbs...',
       '.ABBbssss..',
       '.bbgssess..',
       'bb.ggssssn.',
       '...ggsmms..',
       '....gssss..',
       '....jsss...',
       '...jjjjc...',
       '..jjjjjjj..',
       '..jJjjjjj..',
       '..jJjjjjj..',
       '..jJjjjj...',
       '..sSttttt..',
       '...ttttt...',
       '...tt.tt...',
       '...tt.tt...',
       '...oo.ooo..']
YOUNG = {'up': ['..hhhss..',
                '.hhhsses.',
                'hhhhssssn',
                'hhhhssss.',
                'hhhssmms.',
                '.hh.ssss.',
                '....ss...'],
         'hat': ['..hhhh...',
                 '.hhhhhh..',
                 'hhhhssss.',
                 'hhhhsses.',
                 'hhhsssssn',
                 '.hsssmms.',
                 '...ssss..']}
YBODY = ['....sc...',
         '...jjjj..',
         '..jjjjjj.',
         '..jJjjjj.',
         '..jJjjjj.',
         '..sSdddd.',
         '...dd.dd.',
         '...dd.dd.',
         '...oo.oo.']
OLD_X, YOUNG_X = 19, 8
OLD_INK = dict(A=('mx_paint_cream', 6.0), B=('mx_jacaranda', 2.6), b=('mx_paint_cream', 7.4), g=('mx_hair', 8.2), s=('mx_skin', 5.0), S=('mx_skin', 4.0), n=('mx_skin', 5.6), e=('mx_hair', 0), m=('mx_skin', 4.0), c=('mx_wallblue', 8.0),
               j=('mx_wallblue', 6.0), J=('mx_wallblue', 4.4), t=('mx_haywood', 4.6), o=('mx_hair', 1.6))
YOUNG_INK = dict(h=('mx_hair', .9), s=('mx_skin', 3.6), S=('mx_skin', 2.8), n=('mx_skin', 4.2), e=('mx_hair', 0), m=('mx_skin', 2.6), c=('mx_wallpink', 7.0), j=('mx_wallpink', 5.0), J=('mx_wallpink', 3.4), d=('mx_denim', 3.4), o=('mx_paint_cream', 6.0))


def hat_tip(art):
    return OLD_X + 8, PLAN[art]['feet'] - len(OLD)


def walkers(T, art, p):
    foot = PLAN[art]['feet']
    on = T.sprite(OLD, OLD_X, foot, OLD_INK)
    look = 'hat' if 18 <= p < 28 else 'up'
    on |= T.sprite(YOUNG[look], YOUNG_X, foot - len(YBODY), YOUNG_INK)
    on |= T.sprite(YBODY, YOUNG_X, foot, YOUNG_INK)
    if look == 'hat':
        T.put(box(YOUNG_X + 6, foot - 6, YOUNG_X + 10, foot - 6) | box(YOUNG_X + 6, foot - 5, YOUNG_X + 8, foot - 5), 'mx_wallpink', 5.8)
        T.put(box(YOUNG_X + 11, foot - 6, YOUNG_X + 12, foot - 6), 'mx_skin', 3.6)


def beam(art, p):
    """The shaft of sun: a soft slanting band from the upper right, in steps to add to whatever it meets."""
    s = np.interp(p, [2, 7, 18, 23], [0, 1, 1, 0])
    if s <= 0:
        return np.zeros((N, N))
    x0, y0 = PLAN[art]['beam']
    d = ((XX - x0) + .9 * (YY - y0)) / 1.345 - 3.5 + 7 * (1 - min(1, p / 7.0))
    k = np.clip((8.5 - np.abs(d - 6)) / 4.0, 0, 1)
    return whole(3.0 * s * k, 4)


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    great_bough(T, art, p)
    for f in flock(art):
        if not f['big'] and f['seen'] and not f['leave'] <= p < f['back']:
            T.sprite(['o', 'k'], round(f['x']), round(f['y']) + 1, {'o': ('mx_monarch', 4.4), 'k': ('mx_monarch', 1.2)})
    fliers(T, art, p)
    b = beam(art, p)
    T.lift(b > 0, b)
    walkers(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'forest of butterflies')


if __name__ == '__main__':
    skies = {'air between the firs': [(y, pk.shade('mx_firhaze', s)) for y, s in PLAN[False]['haze'] if y < 27]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
