"""caceres-storks: a sparrow on the rim of a stork nest tries the storks' own greeting and goes over backwards; Spain, for 16 February 2028, on a 64x64 LED panel.

The picture. Two white storks on a great untidy nest of sticks that hangs over the edge of an old square tower in Cáceres, in the last sun of an evening in the middle of February. We look away from the sun: the sky is deep blue above and rose over the plain, stone and tiles that face the light are gold, the others violet. Old roofs step down to the right. Beyond them stands a second tower with a second nest, and a plain stump of a third.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The pair greet: they lay their heads right back on their shoulders, clatter their bills and swing them forward again. A third stork glides past with a twig in its bill, and a house sparrow on the rim, a lodger, watches it, then watches the pair.
The third stork lands on the farther nest, where its mate greets it the same way. When all is quiet the sparrow draws itself up, throws its own head back as far as it goes and tips over the edge. The pair lean over and look after it. It flutters up, shakes itself, sets its feet wide apart, and now all three throw their heads back together, and nobody falls.

How the loop closes. The third stork has laid its twig in the nest and drops off the nest and flies away to the right for another; at the end of the loop it comes back in from the right with the next one. That draws the sparrow out to the very edge again, feet together, to see. Nothing that leaves stays away.

The face. The pair stand on row 49 and 52 at 0.84 of their own size instead of 1.08 on rows 39 and 42, so that the clock and the date have plain blue sky and the light text pair; nothing changes at x 10-54 above row 28. The third stork comes in low over the roofs and swings up to its nest; in the art it comes over the top of the farther tower. The tale is the same in both versions.

Facts, from written sources. The towers: the Torre de Bujaco and the Torre de las Cigüeñas, the Storks' Tower, are both given as about 25 m high (the city's pages, Spanish Wikipedia, eldiario.es); most others were cut down by royal order in the 15th century.
The storks: SEO/BirdLife says that by 3 February all should be on their nests, and many are back in December and January or never leave. A stork stands 1.0-1.25 m high, 1.55-2.15 m across the wings; a nest is 0.8-2 m across and up to 2-3 m deep. In the up-down display the head goes back until the crown rests on the back, the bill clattering, and swings forward again. House sparrows are regular lodgers in the sides of stork nests.

Where it departs from them. The walled town had 47 nests in the count of 2000 and none in 2017 (Real Academia de Extremadura); storks still nest in and around the city. The picture shows it as it was. The towers are drawn about a third as wide as they are beside a stork. The sparrow is twice its size. No tower is a portrait of one that stands; the battlements and the church towers of the town are left out.

Sizes. The near storks stand 24 px high in the art and 19 on the face: 24 and 19 px to the metre. The nest is 43 and 37 px across, 1.8-2 m. The storks on the farther tower are 8 px high.

New here: sp_eastsky, sp_stork, sp_storkwing, sp_storkbill, sp_goldstone, sp_nest, sp_sparrow; `stork` with HEADS, `flyer` with AIR, `small`, `sparrow`, `sticks`, `tower`, `far_tower`, `roof`, `town`, `tube`, `line`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'caceres-storks'
FRAMES, SPEED = 48, 200
META = {"title": "Storks of Cáceres", "category": "nature",
        "description": "White storks clatter their bills on a great nest of sticks, high on an old stone tower over the gold evening roofs of Cáceres. A sparrow on the rim throws its head back too, and goes over the edge. "
                       "#storks #caceres #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'sp_whitewash': pk.make_ramp(['#5C5A90', '#8E88B6', '#BEB4D0', '#E4D6D8', '#F8ECDA', '#FFFAEE']),
    'sp_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'sp_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'sp_eastsky': pk.make_ramp(['#1E2A62', '#34498E', '#5A68A8', '#9A82B4', '#DC9EA2', '#FBD2A4']),
    'sp_stork': pk.make_ramp(['#54487E', '#8C80AE', '#C4B8CC', '#F0E2D2', '#FFF2D8', '#FFFBEE']),
    'sp_storkwing': pk.make_ramp(['#120E22', '#241E3C', '#40385E', '#6C6288', '#A298B4', '#DAD2DC']),
    'sp_storkbill': pk.make_ramp(['#4A1430', '#8E2030', '#D23A2A', '#F0643A', '#FA9A66', '#FFD8B0']),
    'sp_goldstone': pk.make_ramp(['#3C2C4A', '#74505A', '#AE7C52', '#DCAA62', '#F4D08C', '#FFF0C4']),
    'sp_nest': pk.make_ramp(['#1E1424', '#44302E', '#76553E', '#A98459', '#D9BA84', '#F9E8BC']),
    'sp_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
    'sp_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
})
# drawn in quarter steps
FINE = ('sp_eastsky',)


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
# sky: steps by row; tower: left edge, corner, right edge, top row of the near tower; nest: middle, half width, top and bottom row; a, b: where the two storks stand (middle of the body, row of the feet); size: of the pair;
# bird: where the sparrow stands (middle, row); far: left edge, corner, right edge, top row of the tower with the second nest; hor: the row where the plain meets the sky; air: the path of the third stork
PLAN = {
    True: dict(sky=[(0, .9), (10, 2.4), (22, 4.4), (34, 6.4), (42, 8.0)], tower=(4, 27, 35, 44), nest=(19.5, 21.5, 38, 46), a=(10.5, 39), b=(25, 42), size=1.08, bird=(40, 38), far=(51, 58, 61, 35), hor=43,
               air={28: (74, 8), 29: (68, 9), 30: (62, 10), 31: (57, 11), 0: (52, 12), 1: (51, 12), 2: (48, 16), 3: (46, 21), 4: (48, 25)}),
    False: dict(sky=[(0, .9), (12, 1.9), (25, 3.35), (34, 5.4), (46, 7.8)], tower=(4, 23, 30, 54), nest=(17, 18.5, 48, 56), a=(9, 49), b=(20.8, 52), size=.84, bird=(33, 48), far=(53, 60, 63, 43), hor=50,
                air={28: (71, 52), 29: (64, 50), 30: (57, 46), 31: (51, 41), 0: (47, 37), 1: (46, 36), 2: (45, 36), 3: (45, 36), 4: (46, 36)}),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def line(x0, y0, x1, y1):
    """The pixels of a thin line, from end to end."""
    n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
    return [(int(round(x0 + (x1 - x0) * k / n)), int(round(y0 + (y1 - y0) * k / n))) for k in range(n + 1)]


# ---- sky, plain, town
def sky(T, art):
    P = PLAN[art]
    T.put(XX >= 0, 'sp_eastsky', whole(sky_steps(P['sky'], YY), 4))
    H = P['hor']
    top = H - 1.6 - 1.4 * np.sin(XX / 11.0 + 4.2) - 1.0 * (vn(XX / 6.0, 0 * XX, 1.0, 5) - .5)
    T.put(YY >= np.round(top), 'sp_hillside', whole(3.6 + .25 * (YY - top) + .8 * (vn(XX / 2.5, YY / 1.2, 1.0, 6) - .5), 2))


def roof(T, pts, slope, tone, seed):
    """A tiled slope: a polygon with the runs of tiles down it. slope: columns to the right for each row down; tone: its step in this light."""
    on = poly(pts)
    run = XX - slope * YY
    ribs = np.floor(run / 2.0) % 2
    old = vn(run / 2.4, YY / 2.2, 1.0, seed)
    T.put(on, 'sp_tile', whole(tone + .75 * (ribs - .5) + 1.7 * (old - .5), 2))
    if tone > 5:                                                                  # lichen, gold in this light
        T.put(on & (vn(run / 3.0, YY / 1.7, 1.0, seed + 1) > .60), 'sp_goldstone', whole(tone - .3 + .7 * (ribs - .5), 2))
    edge = on & ~shifted(on, 0, 1)
    T.lift(edge, 1.1)
    T.lift(on & ~shifted(on, 0, -1), -1.8)
    return on


def wall_(T, x0, y0, x1, y1, name, step, seed):
    T.put(box(x0, y0, x1, y1), name, whole(step + .7 * (vn(XX / 3.0, YY / 2.0, 1.0, seed) - .5), 2))


def town(T, art):
    """Old roofs that step down to the right: slopes that face the sun are gold, the others violet red."""
    if art:
        far_tower(T, art, 44, 47, 49, 39, 1.0, nest=False)
        wall_(T, 34, 47, 50, 56, 'sp_goldstone', 5.0, 61)
        roof(T, [(33, 48), (37, 42.6), (48, 43.4), (51, 48.6)], -.7, 6.4, 71)
        far_tower(T, art, *PLAN[art]['far'], 0)
        wall_(T, 50, 52, 63, 63, 'sp_whitewash', 3.0, 62)
        roof(T, [(47, 53), (52, 47.6), (64, 48.6), (64, 54)], -.8, 5.6, 72)
        wall_(T, 34, 56, 50, 63, 'sp_goldstone', 3.2, 63)
        roof(T, [(33, 59.6), (33, 52), (43, 51.4), (51, 59.6)], .8, 3.4, 73)
        T.put(box(39, 60, 40, 62), 'sp_violetshade', 1.0)
        T.put(box(57, 56, 58, 58), 'sp_violetshade', 1.6)
        roof(T, [(47, 64), (53, 58.6), (64, 59.8), (64, 64)], -.8, 6.8, 74)
        T.put(box(43, 49, 44, 52), 'sp_whitewash', 4.4)
        T.put(box(45, 49, 45, 52), 'sp_whitewash', 1.2)
        T.put(box(42, 48, 46, 48), 'sp_tile', 5.0)
        wall_(T, 0, 53, 3, 63, 'sp_goldstone', 4.0, 64)
        roof(T, [(-1, 53), (-1, 48.6), (4, 50), (4, 54.4)], .5, 5.6, 75)
    else:
        far_tower(T, art, 42, 45, 47, 46, 1.0, nest=False)
        roof(T, [(31, 55.4), (35, 50.6), (46, 51.4), (50, 55.6)], -.7, 6.2, 71)
        far_tower(T, art, *PLAN[art]['far'], 0)
        wall_(T, 30, 55, 49, 58, 'sp_goldstone', 4.6, 61)
        wall_(T, 50, 58, 63, 63, 'sp_whitewash', 3.0, 62)
        roof(T, [(47, 59), (52, 54.4), (64, 55.2), (64, 60)], -.8, 5.6, 72)
        wall_(T, 30, 61, 50, 63, 'sp_goldstone', 3.2, 63)
        roof(T, [(29, 63.6), (29, 57.6), (42, 57), (50, 63.6)], .8, 3.4, 73)
        T.put(box(58, 61, 59, 63), 'sp_violetshade', 1.6)
        wall_(T, 0, 60, 3, 63, 'sp_goldstone', 4.0, 64)
        roof(T, [(-1, 60), (-1, 56), (4, 57), (4, 61)], .5, 5.6, 75)


def far_tower(T, art, x0, corner, x1, top, dim, nest=True):
    """A tower further off: a gold side and a violet one, a plain broken top, one slit."""
    T.put(box(x0, top, corner, 63), 'sp_goldstone', whole(6.4 - dim + 1.0 * (vn(XX / 2.2, YY / 1.3, 1.0, 41 + x0) - .5) - .03 * (YY - top), 2))
    T.put(box(corner + 1, top, x1, 63), 'sp_violetshade', whole(4.8 + .4 * dim + .8 * (vn(XX / 2.0, YY / 1.5, 1.0, 42 + x0) - .5), 2))
    T.put(box(x0, top, corner, top), 'sp_goldstone', 8.4 - dim)
    if nest:
        T.put(box(x0 + 2, top + 5, x0 + 2, top + 7), 'sp_goldstone', 2.0)
        sticks(T, (x0 + x1) / 2.0, (x1 - x0) / 2.0 + 2.2, top - 3, top, 19, 26, 5)
    else:
        T.put(box(x0, top - 1, x0, top - 1), 'sp_goldstone', 7.4 - dim)


def tower(T, art):
    """The near tower, square, seen at its corner: rubble in uneven courses with larger stones up the edges, gold on the sunny side, violet on the other."""
    x0, c, x1, top = PLAN[art]['tower']
    row = YY - top
    course = np.floor((row + 1.1 * (vn(XX / 7.0, YY / 9.0, 1.0, 11) - .5)) / 3.0)
    along = XX + 3.7 * _hash(course, 0 * XX, 12) * 3 + 1.2 * vn(XX / 3.0, course, 1.0, 14)
    cell = np.floor(along / 4.3)
    stone = _hash(cell, course, 13)
    seam = ((row + 1.1 * (vn(XX / 7.0, YY / 9.0, 1.0, 11) - .5)) % 3.0 < .75) & (_hash(XX, course, 15) > .3) | ((along % 4.3 < .8) & (_hash(cell, course, 16) > .35))
    lit = box(x0, top, c, 63)
    T.put(lit, 'sp_goldstone', whole(5.7 + 1.5 * (stone - .5) - 1.0 * seam + .5 * (XX < x0 + 3) - .3 * (XX - x0) / (c - x0), 2))
    T.put(box(x0, top, x0, 63), 'sp_goldstone', 8.0)
    dark = box(c + 1, top, x1, 63)
    T.put(dark, 'sp_violetshade', whole(4.1 + 1.0 * (stone - .5) - .8 * seam, 2))
    nx, half, _, low = PLAN[art]['nest']
    under = 2.2 + 1.8 * vn(XX / 3.0, 0 * XX, 1.0, 17) - .05 * (XX - x0)          # shade of the nest on the wall
    T.lift(lit & (YY < low + under), -2.0)
    if art:                                                                       # one slit, off the middle
        T.put(box(11, 54, 11, 59), 'sp_goldstone', .6)
        T.put(box(10, 53, 12, 53), 'sp_goldstone', 7.4)
        T.put(box(12, 54, 12, 59), 'sp_goldstone', 7.8)
    else:
        T.put(box(10, 60, 10, 63), 'sp_goldstone', .6)
        T.put(box(11, 60, 11, 63), 'sp_goldstone', 7.6)


LOOSE = [(-.60, .10, -4, -3, 5.0), (-.12, .1, 5, -2, 6.4), (.86, .30, 5, 1, 4.0), (.80, .62, 5, 3, 3.0), (.60, .8, 4, 4, 2.4), (-.5, .85, -3, 4, 3.4), (.1, .85, 5, 3, 4.6), (-.86, .7, -3, 3, 6.0)]     # from (across, down), columns and rows, tone


def sticks(T, cx, half, y0, y1, seed, count, long, front=False):
    """An old nest: a dark ragged heap, wider above than below, with loose sticks laid over it at all angles, lit from the left."""
    u = (XX - cx) / half
    mid, deep = (y0 + y1) / 2.0, (y1 - y0) / 2.0 + .5
    rag = .28 * (vn(XX / 2.2, YY / 1.2, 1.0, seed) - .5)
    heap = (np.abs(u) + rag < 1 - .30 * np.clip((YY - mid) / deep, 0, 1) ** 1.4 - .12 * np.clip((mid - YY) / deep, 0, 1) ** 2) & (YY >= y0 + (1.2 * (vn(XX / 3.0, 0 * XX, 1.0, seed + 1) > .55)) + front * deep * .45) & (YY <= y1 - 1.4 * vn(XX / 2.6, 0 * XX, 1.0, seed + 2))
    T.put(heap, 'sp_nest', whole(2.3 + 1.6 * (vn(XX / 3.4, YY / 1.1, 1.0, seed + 3) - .5) - .8 * (YY - mid) / deep, 2))
    r = np.random.RandomState(seed)
    for _ in range(count):
        a, b, turn, n, tone = r.rand(5)
        x = cx + (2 * a - 1) * half * .88
        y = y0 + 1 + front * deep * .45 + b * (y1 - y0 - 1.5 - front * deep * .45)
        ang = np.radians((turn - .5) * 84)
        n = long * (.55 + .75 * n)
        dx, dy = np.cos(ang) * n / 2, np.sin(ang) * n / 2
        tone = min(8.0, 4.8 + 3.6 * tone - 1.2 * (x - cx) / half - .7 * (y - mid) / deep)
        run = [(i, j) for i, j in line(x - dx, y - dy, x + dx, y + dy) if y0 - 1 <= j <= y1 + 1]
        for i, j in run:                                                          # its shade on what lies below, then the stick
            if 0 <= i < N and j + 1 < N and heap[j + 1, i] and half > 10:
                T.dot(i, j + 1, 'sp_nest', max(2.6, T.step[j + 1, i] - 1.8))
        for i, j in run:
            T.dot(i, j, 'sp_nest', tone)
    if half > 10 and not front:                                                   # loose ends that stick out of it
        for a, b, dx, dy, tone in LOOSE:
            x, y = cx + a * half, y0 + b * (y1 - y0)
            for i, j in line(x, y, x + dx, y + dy):
                T.dot(i, j, 'sp_nest', tone)


# ---- the white stork, drawn as outlines in its own units: 22 high when it stands and looks ahead, looking right, rows down, the middle of the body at (0, 0), the ground at 10

def spline(pts, n=6):
    """A closed smooth outline through points."""
    P = np.array(pts, float)
    a, b, c, d = np.roll(P, 1, 0), P, np.roll(P, -1, 0), np.roll(P, -2, 0)
    t = np.linspace(0, 1, n, endpoint=False)[None, :, None]
    a, b, c, d = (q[:, None, :] for q in (a, b, c, d))
    return (.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3)).reshape(-1, 2)


def within(pts, x, y):
    """Which of the points (x, y) lie inside an outline."""
    on = np.zeros(x.shape, bool)
    q = np.roll(pts, 1, 0)
    for (xi, yi), (xj, yj) in zip(pts, q):
        if yi != yj:
            on ^= ((yi > y) != (yj > y)) & (x < (xj - xi) * (y - yi) / (yj - yi) + xi)
    return on


def tube(pts, wide, x, y):
    """Which points lie within a bent tube through `pts`, half as wide as `wide` says at each of them."""
    on = np.zeros(x.shape, bool)
    P = np.array(pts, float)
    t = np.linspace(0, len(P) - 1, 40)
    i = np.arange(len(P))
    # a smooth line through the points (Catmull-Rom), then discs along it
    E = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    k = np.minimum(t.astype(int), len(P) - 2)
    f = (t - k)[:, None]
    a, b, c, d = E[k], E[k + 1], E[k + 2], E[k + 3]
    L = .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - 3 * c + d - a) * f ** 3)
    for (px, py), w in zip(L, np.interp(t, i, wide)):
        on |= np.hypot(x - px, y - py) <= w
    return on


TRUNK = spline([(5.6, -2.6), (3.0, -4.4), (-1.0, -3.8), (-5.0, -1.4), (-7.4, 1.4), (-5.6, 2.6), (-1.6, 3.4), (2.6, 3.0), (5.6, .8), (6.4, -1.0)])
QUILLS = spline([(.4, -1.0), (-3.6, -.8), (-7.2, 1.2), (-10.4, 4.2), (-7.6, 4.2), (-4.0, 3.2), (-.4, 2.0)])      # the folded flight feathers, black, past the tail
BEARD = spline([(4.4, -2.0), (6.8, -2.4), (6.6, .4), (5.4, 2.6), (3.8, .6)])                                   # long feathers of the breast
# the neck from the breast to the head, the middle of the head, and the way the bill points (degrees, 0 ahead, 90 straight up)
HEADS = {
    'ahead': ([(4.0, -2.4), (6.0, -5.6), (4.8, -8.2), (6.0, -10.8)], (6.4, -11.0), -5),
    'up': ([(4.0, -2.4), (6.0, -5.6), (4.8, -8.2), (6.2, -10.8)], (6.6, -11.0), -14),
    'watch': ([(4.0, -2.4), (5.8, -5.4), (4.8, -8.0), (6.6, -10.2)], (7.0, -10.4), -34),
    'half': ([(4.0, -2.4), (6.4, -5.2), (4.6, -8.0), (2.8, -8.2)], (2.4, -8.1), 44),
    'back': ([(4.2, -2.4), (6.4, -6.0), (3.8, -8.6), (.6, -7.7), (-1.4, -5.4)], (-1.8, -4.9), 101),
    'low back': ([(4.2, -2.4), (6.3, -5.7), (3.8, -8.0), (.8, -7.1), (-1.2, -5.1)], (-1.6, -4.7), 101),                  # the same, the loop of the neck pressed flatter: for the larger drawing
    'crane': ([(4.0, -2.4), (6.6, -5.0), (6.8, -7.6), (9.0, -9.0)], (9.4, -9.0), -32),
    'bow': ([(4.0, -2.2), (7.0, -4.8), (8.8, -5.6), (10.2, -4.4)], (10.6, -4.0), -52),
    'deep': ([(4.0, -1.8), (7.6, -3.2), (10.0, -2.6), (11.4, -.6)], (11.6, -.2), -66),
}


def stork(T, x, foot, size, head='up', gape=0, leg='both', tilt=0.0, dim=0.0):
    """A white stork that stands and looks right. x: the middle of its body; foot: the row its feet stand on; gape: the bill open by so many units; leg: 'one' draws the far leg up. Returns its mask."""
    k = 4
    g = (np.arange(N * k) + .5) / k - .5
    px, py = np.meshgrid(g - x, g - (foot - 10 * size))
    u, v = px / size, py / size
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    bu, bv = u * c - v * s, u * s + v * c
    neck, (hx, hy), way = HEADS['low back' if head == 'back' and size > 1 else head]
    layer = np.zeros(u.shape, int)
    layer[within(TRUNK, bu, bv)] = 1
    layer[within(BEARD, bu, bv)] = 1
    layer[within(QUILLS, bu, bv)] = 2
    layer[tube(neck, np.linspace(1.9, 1.0, len(neck)), u, v)] = 3
    layer[np.hypot(u - hx, v - hy) <= 1.75] = 4
    votes = np.stack([(layer == n).reshape(N, k, N, k).sum((1, 3)) for n in range(5)])
    on = votes[1:].sum(0) >= k * k * .47
    on &= sum(shifted(on, i, j).astype(int) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) > 1      # no lone pixel on the outline
    part = np.where(on, votes[1:].argmax(0) + 1, 0)
    U, V = u.reshape(N, k, N, k).mean((1, 3)), v.reshape(N, k, N, k).mean((1, 3))

    def at(a, b):
        return x + a * size, foot - 10 * size + b * size
    # legs first: red, one of them drawn up when it rests
    lx, ly = at(.6, 3.0)
    for q, (i, j) in enumerate(line(lx, ly, lx + .2, foot)):
        T.dot(i, j, 'sp_storkbill', 4.6 - dim)
    fx, fy = at(-1.9, 3.0)
    if leg == 'both':
        for i, j in line(fx, fy, fx - .3, foot):
            T.dot(i, j, 'sp_storkbill', 3.0 - dim)
    else:
        for i, j in line(fx - .6, fy, fx, fy + 1.4 * size):
            T.dot(i, j, 'sp_storkbill', 3.0 - dim)
    white = (part == 1) | (part == 3) | (part == 4)
    tone = np.where(part == 1, np.interp(U + 1.2 * V, [-7, -3, 1, 6], [7.8, 7.0, 6.2, 4.6]), 7.4)
    tone = tone - 1.0 * ((part == 1) & (V > 1.2))
    T.put(white, 'sp_stork', whole(tone - dim, 2))
    edge = white & (~shifted(on, 1, 0) | ~shifted(on, 0, 1))
    T.put(edge, 'sp_stork', whole(np.where(part == 1, 8.8, 9.2) - dim, 2))
    shade = white & ~edge & ~shifted(on, -1, 0)
    T.put(shade, 'sp_stork', 5.0 - dim)
    T.put(part == 2, 'sp_storkwing', whole(1.2 + 1.3 * (V < 1.0) - dim * .3, 2))
    T.put((part == 2) & ~shifted(part == 2, 0, 1), 'sp_storkwing', 4.2)
    # the bill: a long red wedge, two when it clatters
    a = np.radians(way)
    ex, ey = np.cos(a), -np.sin(a)
    root = (hx + 1.3 * ex, hy + 1.3 * ey)
    for o, tone in ((gape / 2.0, 3.6), (-gape / 2.0, 5.6)):
        nx, ny = -ey * o, ex * o
        p, q = at(*root), at(hx + 9.2 * ex + nx, hy + 9.2 * ey + ny)
        for i, j in line(*p, *q):
            if not (0 <= i < N and 0 <= j < N and part[j, i] == 4):
                T.dot(i, j, 'sp_storkbill', tone - dim)
    if not gape:                                                                  # deeper at the root
        for q in (1.9, 2.9, 3.9):
            i, j = (int(round(w)) for w in at(hx + q * ex - .8 * ey * (1 if ex > 0 else -1), hy + q * ey + .8 * abs(ex)))
            if 0 <= i < N and 0 <= j < N and part[j, i] == 0:
                T.dot(i, j, 'sp_storkbill', 3.8 - dim)
    e = at(hx + .5 * ex + .5 * ey * (1 if abs(way) < 80 else 1), hy + .5 * ey - .5 * ex)
    T.dot(*e, 'sp_storkwing', 0)
    return on


# the third stork in the air, looking left, in the same units: what lies nearer comes later in the list
AIR = {
    'glide': dict(far=[(-2.0, -2.0), (-4.4, -6.4), (-8.8, -10.6), (-12.4, -12.4), (-10.8, -9.6), (-8.0, -5.8), (-4.0, -.6)],
                  near=[(-3.6, -1.6), (-1.6, -6.4), (2.4, -11.2), (7.6, -14.6), (12.6, -15.6), (10.6, -12.8), (12.0, -11.6), (8.8, -9.8), (9.6, -8.0), (6.0, -5.4), (3.4, -.4)], tilt=4),
    'low': dict(far=[(-2.0, -2.0), (-5.6, -5.0), (-10.8, -7.0), (-14.0, -7.0), (-11.0, -4.6), (-4.0, -.4)],
                near=[(-3.6, -1.6), (.4, -4.8), (6.0, -7.4), (12.0, -8.2), (15.4, -7.2), (12.4, -5.8), (13.4, -4.4), (9.6, -3.8), (9.0, -2.2), (3.4, .4)], tilt=8),
    'flare': dict(far=[(-1.6, -2.6), (-1.4, -8.0), (-3.0, -13.4), (-5.4, -16.4), (-6.8, -12.6), (-6.0, -7.4), (-4.2, -1.2)],
                  near=[(-2.6, -2.2), (.8, -7.4), (4.4, -12.6), (7.6, -16.0), (8.4, -12.6), (10.2, -11.6), (8.4, -8.6), (8.6, -6.2), (3.6, -.2)], tilt=22),
}


def flyer(T, x, y, size, kind, left=True, twig=True, dim=0.0):
    """A stork in the air, neck and legs stretched, both wings raised in a wide bent V, the black fingers of the near one spread."""
    k = 4
    g = (np.arange(N * k) + .5) / k - .5
    px, py = np.meshgrid(g - x, g - y)
    if not left:
        px = -px
    A = AIR[kind]
    c, s = np.cos(np.radians(A['tilt'])), np.sin(np.radians(A['tilt']))
    u, v = (px * c + py * s) / size, (-px * s + py * c) / size
    layer = np.zeros(u.shape, int)
    F, W = np.array(A['far']), np.array(A['near'])
    layer[within(F, u, v)] = 1
    layer[within(spline([(-5.6, -.6), (-2.0, -2.4), (3.0, -2.0), (8.0, -.4), (8.6, .8), (3.0, 1.8), (-2.0, 2.0), (-5.0, 1.0)]), u, v)] = 2
    layer[tube([(-4.6, .0), (-7.6, .7), (-10.4, .2)], [1.7, 1.25, 1.1], u, v)] = 2
    layer[np.hypot(u + 11.0, v - .1) <= 2.1] = 2
    layer[within(W, u, v)] = 3
    votes = np.stack([(layer == n).reshape(N, k, N, k).sum((1, 3)) for n in range(4)])
    on = votes[1:].sum(0) >= k * k * .47
    part = np.where(on, votes[1:].argmax(0) + 1, 0)
    U, V = u.reshape(N, k, N, k).mean((1, 3)), v.reshape(N, k, N, k).mean((1, 3))

    def at(a, b):
        a, b = a * size, b * size
        q, r = a * c - b * s, a * s + b * c
        return x + (q if left else -q), y + r
    for i, j in line(*at(7.6, .6), *at(15.0, 1.6)):
        T.dot(i, j, 'sp_storkbill', 4.0 - dim)
    lead = np.hypot(U + 2.0, V + 1.0)
    for n, less in ((1, 1.2), (2, 0), (3, 0)):
        T.put(part == n, 'sp_stork', whole(np.where(V > .6, 5.6, 7.8) - less - dim, 2))
    front = {}
    for n, Q in ((1, F), (3, W)):                                              # black behind the front half of the wing and all of its tip
        m = part == n
        tip = Q[3] if n == 1 else Q[4]
        root = Q[0]
        d = (tip - root) / np.hypot(*(tip - root))
        along = ((U - root[0]) * d[0] + (V - root[1]) * d[1]) / np.hypot(*(tip - root))
        front[n] = m & ((along > .62) | ((U - root[0]) * -d[1] + (V - root[1]) * d[0] > (2.6 if n == 3 else -9)) & (along > .12))
        T.put(front[n], 'sp_storkwing', whole(1.4 + (1.6 if n == 1 else 0) + .8 * (lead > 12), 2))
    T.dot(*at(-11.6, .1), 'sp_storkwing', 0)
    for i, j in line(*at(-13.4, .5), *at(-19.0, 2.0)):
        T.dot(i, j, 'sp_storkbill', 5.6 - dim)
    if twig:
        for i, j in line(*at(-19.0, 2.0), *at(-14.4, 8.6)):
            T.dot(i, j, 'sp_nest', 2.0)
    return on


# storks at the second nest, small and drawn by hand, looking left
SMALL = {
    'up': ['..w.....', 'bbw.....', '..ww....', '..www...', '..wwwwk.', '...wwkkk', '....r...', '....r...'],
    'half': ['.b......', '..b.....', '..ww....', '...ww...', '..wwwwk.', '...wwkkk', '....r...', '....r...'],
    'back': ['.....b..', '.www.b..', 'wwwwww..', '.wwwww..', '..wwwwk.', '...wwkkk', '....r...', '....r...'],
    'lay': ['...ww...', '..wwww..', '.wwwwwk.', '.w.wwkkk', 'b...r...', 'b...r...'],
    'sit': ['..w.....', 'bbw.....', '..wwww..', '...wwkkk'],
}


def small(T, x, foot, key, flip=False, dim=.5):
    ink = dict(w=('sp_stork', 8.2 - dim), b=('sp_storkbill', 5.0), k=('sp_storkwing', 1.4), r=('sp_storkbill', 4.0))
    on = T.sprite(SMALL[key], x, foot, ink, flip)
    T.lift(on & T.isa('sp_stork') & ~shifted(on, 0, -1), -2.0)


# the sparrow: k bib and eye, c chestnut, g grey crown, p pale cheek and belly, b bill, w wing bar; it looks left
SPARROW = {
    'left': ['..ggg...', '.gkgcc..', 'bbppcc..', '..kpccc.', '..kpcwcc', '..pppccc', '...f.f.c'],
    'plant': ['..ggg...', '.gkgcc..', 'bbppccc.', '..kpccwc', '..kppccc', '...pppcc', '...f.f..'],
    'half': ['.b......', '.bkgg...', '..pkgc..', '.kkpgc..', '..kpccwc', '..pppccc', '...f.f..'],
    'back': ['.....b..', '...kkb..', '..kppkg.', '..kppgg.', '..ppcccc', '..ppcwcc', '..f..f..'],
    'tip': ['..f.f...', '..ppp...', '.pppkkk.', '.pppppkb', '.cwcpkgb', '..cccgg.', '.cc.....'],
    'fall': ['...f.f..', 'c..ppp..', '.ccppp..', '..cwpkk.', '...cpkb.', '...ggkb.', '....g...'],
    'flap': ['...c..cc', '...cccc.', '.gg.ccw.', 'gkgccc..', 'bbppccc.', '..kpppcc', '...pp..c'],
    'puff': ['..gggc..', '.gkgccc.', 'bbppcccc', '.pkpcwcc', '.pkppccc', '.ppppppc', '...f.f..'],
}


def sparrow(T, x, foot, key, flip=False):
    ink = dict(k=('sp_sparrow', .4), c=('sp_sparrow', 3.8), g=('sp_greystone', 5.4), p=('sp_sparrow', 8.8), b=('sp_steel', 4.4), w=('sp_sparrow', 9.4), f=('sp_storkbill', 2.4))
    if key == 'right':
        key, flip = 'left', True
    rows = list(SPARROW[key.split()[0]])
    if key.endswith('wide'):
        rows[-1] = '.f.....f'
    T.sprite(rows, x - 3, foot, ink, flip)


# ---- the tale, by pose
A_ = {0: 'back', 5: 'half', 6: 'ahead', 7: 'half', 8: 'back', 10: 'half', 11: 'ahead', 16: 'crane', 20: 'ahead', 24: 'half', 25: 'back', 29: 'half', 30: 'ahead', 31: 'half'}
B_ = {0: 'up', 1: 'half', 2: 'back', 4: 'half', 5: 'up', 7: 'half', 8: 'back', 10: 'half', 11: 'up', 13: 'watch', 16: 'bow', 17: 'deep', 19: 'bow', 20: 'watch', 24: 'up', 25: 'half', 26: 'back', 28: 'half', 29: 'up'}
MATE = {0: 'up', 5: 'half', 6: 'back', 7: 'half', 8: 'sit', 12: 'up'}
CAME = {5: 'lay', 8: 'half', 9: 'back', 11: 'half', 12: 'lay', 20: None}
# the sparrow: drawing, columns and rows from its place on the rim
BIRD = {0: ('right', 1, 0), 4: ('left', 1, 0), 11: ('plant', 1, 0), 12: ('half', 1, 0), 13: ('back', 1, 0), 14: ('tip', 2, 0), 15: ('fall', 3, 6), 16: ('fall', 3, 13), 17: (None, 0, 0), 18: ('flap', 6, 11), 19: ('flap', 6, 5),
        20: ('flap', 1, -1), 21: ('puff', 0, 0), 22: ('left', 0, 0), 23: ('plant wide', 0, 0), 24: ('half wide', 0, 0), 25: ('back wide', 0, 0), 28: ('half wide', 0, 0), 29: ('left', 0, 0), 30: ('right', 0, 0), 31: ('right', 1, 0)}


def third(T, art, p):
    """The third stork: past the pair with a twig, round, and down on the farther nest; later off to the right for the next one."""
    P = PLAN[art]
    x0, c, x1, top = P['far']
    if p >= 26 and p in P['air'] or p <= 4:
        x, y = P['air'][p]
        kind = {1: 'low', 2: 'flare', 3: 'low', 4: 'flare'}.get(p, 'glide' if p % 4 in (0, 3) else 'low')
        flyer(T, x, y, .56 if art else .45, kind, left=p >= 26 or p <= 1)
    if 20 <= p <= 23:                                                          # it drops off the nest and is gone over the roofs
        n = p - 20
        flyer(T, x0 + (6 if art else 0) + 7 * n, top + (2, 6, 9, 10)[n], .5 if art else .45, 'low' if n % 2 == 0 else 'glide', left=False, twig=False)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    town(T, art)
    x0, c, x1, top = P['far']
    small(T, x1 - (5 if art else 7), top - 2, at_pose(MATE, p))
    k = at_pose(CAME, p) if p >= 5 else None
    if k:
        small(T, x0 - (3 if art else 4), top - 2, k, flip=True)
    third(T, art, p)
    tower(T, art)
    cx, half, y0, y1 = P['nest']
    sticks(T, cx, half, y0, y1, 33, 60 if art else 46, 11 if art else 10)
    gap = (1.7 if p % 2 else 0)
    a, b = at_pose(A_, p), at_pose(B_, p)
    stork(T, *P['a'], P['size'], a, gape=gap if a in ('back', 'half') else 0, dim=.3)
    stork(T, *P['b'], P['size'], b, gape=(1.7 - gap) if b in ('back', 'half') else 0, leg='one')
    sticks(T, cx, half, y0, y1, 34, 36 if art else 26, 10 if art else 9, front=True)
    key, dx, dy = at_pose(BIRD, p)
    if key:
        sparrow(T, P['bird'][0] + dx, P['bird'][1] + dy, key)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'storks of caceres')


if __name__ == '__main__':
    skies = {'evening sky': [(y, pk.shade('sp_eastsky', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
