"""bottle-tree: a wren looks for a blue spot of light on the grass and sets it moving itself; a front yard in Mississippi, for 25 February 2028, on a 64x64 LED panel.

The picture. A small bare crape myrtle, leaning a little, stands in a winter lawn. On the end of every branch sits a bottle, neck down over the twig: cobalt above all, with green and amber among them. The low sun is behind the tree on the right, so each bottle has a dark rim, a coloured body and one bright place, and throws its colour on the grass to the left and toward us. Daffodils stand round the foot, the corner of a clapboard house with its porch step is at the left edge, far woods lie in haze.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A wren sings on the cobalt bottle, looks down and sees a blue spot on the grass. It flies down and pecks at it, its breast blue in the light: there is nothing there. It goes up to see, to an amber bottle, a green one and the cobalt one, and each rocks under it. As the cobalt bottle rocks, the blue spot slides on the grass. The wren bends and looks. Meanwhile a wisp of cloud passes the sun, and the light goes out of the bottles one after another, from right to left, and comes back in the same order.

How the loop closes. The bottle comes to rest, the spot is back where it was, the wren lifts its head and sings on the bottle it started from. Nothing is used up.

The face. The same yard with a lower and wider tree, so that clock and date stand on plain sky. The wren sings on a branch that reaches up beside the date's column, comes down at the right edge and goes back by the middle bottle. The art version has the taller tree.

Facts, each from a page that was read. The Mississippi Encyclopedia: a custom of the Deep South with roots in Kongo, brought over with the slave trade; the trees have long stood in the yards of African Americans; people believed that sunlight in coloured glass draws harmful spirits into the bottles and so protects the home; blue is prized most; today they are kept because people enjoy them. The University of Arkansas extension service: traditionally a dead crape myrtle, bottles on the cut ends of the branches in no order; cobalt was the standard, brown would do; a suburban one is an eight-foot pole. A wine rack maker's table: a 750 ml bottle is 11.5 to 13 inches high and about 3 across. The Missouri Department of Conservation: a Carolina wren is about 5.5 inches long, reddish brown above, buff below, with a white eyebrow, its tail often cocked, there all year. Mississippi State University extension: daffodils flower in February in the South. North Carolina extension: 8 to 30 inches high, flowers 1 to 3 inches across.

Sizes. At eight feet from the ground to the top bottle the art's tree is 49 px, 20 px to the metre; the face's, 30 px, 12 px to the metre. A bottle would be 6 px (face 4) and is 12 (face 10); the wren would be 3 px (face 2) and is 9; a daffodil would be 4 to 15 px (face 2 to 9) and is 5 to 7 (face 4 to 6), its flower 3 instead of 1 or 2.

Where it departs from them. Bottles and wren are not to one scale with the tree: the bottles are twice their size (face nearly three times), the wren three times (face five). The spots lie closer to the foot than so low a sun would throw them, and only the trunk has a shadow. The bottles are of one plain shape of our own, without labels.

New here: the ramps ms_farwood, ms_wintergrass, ms_clapboard, ms_tinroof, ms_myrtle, ms_bulbleaf, ms_daffodil, ms_wren, ms_bluespot, ms_greenspot, ms_amberspot; `nudge`, `lengthwise`, `bottle`, `pool`, `line_of`, `daffodils`, `wren`, `tale`, `tilts`, `light_on`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bottle-tree'
FRAMES, SPEED = 48, 200
META = {"title": "Bottle Tree", "category": "nature",
        "description": "A bare little tree in a Mississippi front yard wears blue, green and amber bottles, and the low sun throws their colours on the grass. A wren pecks at a blue spot and finds nothing there. It hops up from bottle to bottle to see, the top one rocks, and down on the grass the spot moves. "
                       "#mississippi #wren #pixelart"}
# the series' dark text pair, for grey-gold afternoons
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_greygold': pk.make_ramp(['#5E6C86', '#8A96A2', '#B4B6AE', '#D8CAA4', '#F0DEAC', '#FFF4D4']),
    'ms_cobaltglass': pk.make_ramp(['#0C1050', '#1A2C9A', '#2E58D2', '#5E92EC', '#A8CCF8', '#F0F8F8']),
    'ms_greenglass': pk.make_ramp(['#08302A', '#0E5C3C', '#2C9450', '#70C470', '#B8E69A', '#F6FAD6']),
    'ms_amberglass': pk.make_ramp(['#34140E', '#783012', '#C46414', '#F0A02E', '#FFD272', '#FFF6CC']),
    'ms_farwood': pk.make_ramp(['#4A4C68', '#6E6C80', '#928A90', '#B4A692', '#D6C49C', '#F2E2B8']),
    'ms_wintergrass': pk.make_ramp(['#26263A', '#484438', '#6E6844', '#968C58', '#C6B67C', '#F0E2AE']),
    'ms_clapboard': pk.make_ramp(['#3E4660', '#626C84', '#8C96A4', '#B8BCB8', '#E0DAC4', '#FCF4DC']),
    'ms_tinroof': pk.make_ramp(['#262A40', '#464A5C', '#746C70', '#A08E84', '#C8B8A0', '#F0E4C4']),
    'ms_myrtle': pk.make_ramp(['#281C2C', '#4A3438', '#745448', '#A47E5E', '#D8B484', '#FCE8BC']),
    'ms_bulbleaf': pk.make_ramp(['#123430', '#22543A', '#3E7C40', '#70A44C', '#B2CC74', '#EEF2B8']),
    'ms_daffodil': pk.make_ramp(['#6A3018', '#CC6A10', '#F0A414', '#FCCC24', '#FFE86C', '#FFFAD0']),
    'ms_wren': pk.make_ramp(['#1C1220', '#50281E', '#8A4A28', '#C07E48', '#ECC28A', '#FFF8E4']),
    'ms_bluespot': pk.make_ramp(['#181C48', '#2C3C78', '#4660A6', '#7096D0', '#AECCEC', '#F0F6F2']),
    'ms_greenspot': pk.make_ramp(['#143230', '#285A40', '#468C4E', '#78BC6A', '#BCE29A', '#F4F8D8']),
    'ms_amberspot': pk.make_ramp(['#3C1E22', '#7A4426', '#B8762E', '#ECA840', '#FCD684', '#FFF6D2']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
})
# drawn in quarter steps
FINE = ('ms_greygold',)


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

# foot: where the trunk stands; trunk: its middle line as (column, row, half width); limbs: each a line of the same points, thick end first; bottles: the mouth on the twig's end, the lean in degrees from upright, the glass, and the place of its light on the grass;
# hops: the bottles the wren visits, in order, the first being its singing place; down, up: where it is in the air; field: row where the lawn begins
PLAN = {
    True: dict(rock=1.0, spot=6.0, size=(12, 2.4), field=45, foot=(36, 57), trunk=[(36, 58, 2.8), (35.6, 53, 2.0), (33, 46, 1.6), (31.4, 39, 1.5), (33, 31, 1.2), (36.6, 24.5, .9), (37, 21, .6)],
               limbs=[[(32.6, 32, 1.0), (26, 31, .8), (21, 26.6, .6)], [(27.4, 31.4, .7), (22, 34.6, .6), (17, 35.4, .55)], [(34, 29.6, .9), (41, 26, .7), (48, 21, .6)],
                      [(31.6, 41, 1.1), (39, 37.6, .8), (46.6, 37.4, .6)], [(39.6, 37.6, .7), (41, 34, .55)], [(33.4, 47, 1.0), (27, 45.4, .8), (22, 46.4, .6)], [(35.4, 52, .9), (40, 48.6, .7), (43.6, 49, .6)],
                      [(29, 31.4, .6), (28.4, 28, .5)], [(33, 41, .6), (35.4, 43.4, .5)], [(24.6, 45.6, .6), (22.6, 42.6, .5)]],
               bottles=[((37, 21), 0, 'ms_cobaltglass', (18, 61.4)), ((21, 26.6), -32, 'ms_cobaltglass', (29, 59)), ((48, 21), 36, 'ms_cobaltglass', (33, 62.6)), ((41, 34), 0, 'ms_greenglass', (18, 55.6)),
                        ((17, 35.4), -64, 'ms_amberglass', (4, 54)), ((46.6, 37.4), 50, 'ms_cobaltglass', (44, 61)), ((22, 46.4), -50, 'ms_cobaltglass', (5, 58.2)), ((43.6, 49), 62, 'ms_amberglass', (48, 56))],
               hops=(0, 7, 3), down=[(24, 12), (9, 15), (4, 27), (5, 43)], up=[[(28, 52), (42, 45)], [(51, 28)], [(43, 13)]], land=(11, 62), peck=(14, 62)),
    False: dict(rock=.6, spot=4.8, size=(10, 2.3), field=47, foot=(37, 58), trunk=[(37, 59, 2.6), (36.6, 55, 1.9), (35, 51, 1.4), (36, 47, .7)],
                limbs=[[(35, 52, 1.2), (28, 48, .9), (24, 45, .7), (21.4, 40, .6)], [(29, 48.4, .7), (28, 41, .55)], [(36.6, 54, 1.2), (43, 47, .9), (50.6, 43.4, .7), (55, 38, .6)],
                       [(25, 46, .7), (19, 45.4, .6), (15, 43.4, .55)], [(36, 55.6, 1.0), (28, 53, .8), (21, 53.4, .6)], [(38, 56, .9), (44, 53, .7), (48, 53, .6)], [(46.4, 45.2, .6), (46, 41.6, .5)]],
                bottles=[((55, 38), 28, 'ms_cobaltglass', (45, 62)), ((21.4, 40), -24, 'ms_cobaltglass', (31, 62.6)), ((28, 41), 0, 'ms_cobaltglass', (21, 62)), ((36, 47.4), 0, 'ms_greenglass', (17, 57.4)),
                         ((15, 43.4), -58, 'ms_amberglass', (4, 56.4)), ((21, 53.4), -56, 'ms_cobaltglass', (8, 62.2)), ((48, 53), 54, 'ms_amberglass', (50, 58))],
                hops=(0, 6, 3), down=[(59, 37), (59, 45), (57, 55)], up=[[(58, 56)], [(48, 41)], [(43, 36), (49, 33)]], land=(52, 62), peck=(49, 62)),
}
SKY = {True: [(0, 1.3), (12, 1.9), (24, 3.5), (34, 5.4), (46, 7.2)], False: [(0, 1.9), (12, 2.2), (25, 3.5), (33, 5.0), (47, 6.9)]}


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


# ---- the yard
def yard(T, art):
    P = PLAN[art]
    H = P['field']
    s = sky_steps(SKY[art], YY)
    warm = 2.4 * np.clip(1 - np.hypot((XX - 62) / 34, (YY - H) / 17), 0, 1)    # the low sun stands behind the trees on the right
    T.put(YY < H, 'ms_greygold', whole(s + warm, 4))
    # far woods in haze, then the lawn, dry and winter brown
    edge = H - 3.4 - 2.2 * vn(XX / 5, 0 * XX, 1.0, 3) - 1.2 * vn(XX / 2, 0 * XX, 1.0, 5)
    T.put((YY >= edge) & (YY < H), 'ms_farwood', whole(5.0 + .02 * XX - .35 * (YY - H + 4), 2))
    depth = (YY - H) / (63 - H)
    blade = vn(XX / 1.2, YY / 2.4, 1.0, 9) - .5
    T.put(YY >= H, 'ms_wintergrass', whole(4.4 - 1.8 * depth + 1.1 * blade * (.4 + depth), 2))
    T.put(YY == H, 'ms_wintergrass', 5.5)
    x, y = P['foot']
    T.lift(along((x, y), (x - 26, y + 5), 1.8, 1.0) & (YY >= H), -1.0)         # the trunk's long shadow, toward us and away from the sun


def porch(T, art):
    """The corner of the house at the left edge: clapboard in shade, a corner board, the porch floor with a step."""
    top, foot = (29, 50) if art else (32, 51)
    x = 8 if art else 6
    T.put(box(0, top, x - 2, foot - 3), 'ms_clapboard', whole(4.2 - .8 * ((YY - top) % 3 == 2), 2))
    T.put(box(x - 1, top, x - 1, foot - 3), 'ms_clapboard', 6.4)
    T.put(poly([(0, top - 6), (x + 1.5, top - 2), (x + 1.5, top), (0, top)]), 'ms_tinroof', whole(4.4 + .1 * XX, 2))
    T.put(box(0, top, x, top), 'ms_tinroof', 2.0)
    T.put(box(0, foot - 2, x + 1, foot - 2), 'ms_haywood', 6.0)
    T.put(box(0, foot - 1, x + 1, foot), 'ms_haywood', 2.6)


# ---- the tree
def line_of(T, pts, tone):
    on = np.zeros((N, N), bool)
    for a, b in zip(pts, pts[1:]):
        on |= along(a[:2], b[:2], a[2], b[2])
    T.put(on, 'ms_myrtle', tone)
    T.put(on & ~shifted(on, -1, 0), 'ms_myrtle', tone + 2.6)                   # the sun behind it lights the right edge
    return on


def tree(T, art):
    P = PLAN[art]
    for b in P['limbs']:
        line_of(T, b, 2.6)
    line_of(T, P['trunk'], 2.4)
    fx, fy = P['trunk'][0][:2]
    for dx in (-4.5, 4.2):                                                    # roots
        line_of(T, [(fx, fy - 2.5, 1.2), (fx + dx, fy + .3, .6)], 2.2)


def base_of(P, i, tilt=0.0):
    (x, y), a = P['bottles'][i][:2]
    a = np.radians(a + tilt)
    n = P['size'][0]
    if abs(a) < .3:
        return x + nudge(a, .7 * n), y - n
    return x + n * np.sin(a), y - n * np.cos(a)


def nudge(a, along_it):
    """How many whole pixels sideways a small lean moves what lies that far up the bottle."""
    return np.round(along_it * np.tan(a))


def lengthwise(x, y, a, sx, sy, neck):
    """For every pixel, how far it lies along a line from (x, y) leaning by the angle a, and how far to the right of it."""
    dx, dy = XX + sx - x, YY + sy - y
    if abs(a) < .3:                                                           # nearly upright: the body moves as one block, so that it keeps its shape, and its five pixels stand on a neck of two
        return -dy, dx - np.where(-dy > neck, nudge(a, 2 * neck) + .5, np.where(-dy > neck / 2, nudge(a, neck), 0))
    return dx * np.sin(a) - dy * np.cos(a), dx * np.cos(a) + dy * np.sin(a)


def bottle(T, P, i, tilt, light):
    """A bottle, neck down over its twig: dark rim, coloured body, one bright place where the sun comes through. light: 0 under a wisp of cloud to 1."""
    (x, y), a, glass = P['bottles'][i][:3]
    n, half = P['size']
    a = np.radians(a + tilt)
    sub = (np.arange(4) + .5) / 4
    on = np.zeros((N, N))
    for sx in sub:                                                            # a pixel belongs to it when half of it is covered
        for sy in sub:
            u, v = lengthwise(x, y, a, sx, sy, .35 * n)
            wide = np.interp(u, [0, .3 * n, .4 * n, n - .9, n], [1.05, 1.05, half, half, half - .6 * (abs(a) >= .3)])
            on += (u >= -.3) & (u <= n) & (np.abs(v) <= wide)
    on = on >= 8
    on &= sum(shifted(on, *d).astype(int) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))) > 1      # no lone corner sticks out
    u, v = lengthwise(x, y, a, .5, .5, .35 * n)
    T.put(on, glass, whole(3.0 + .9 * light + 1.8 * np.clip(u / n, 0, 1) + .5 * (v > .4), 2))
    inner = on & shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1)
    body = u > .36 * n
    T.put(on & ~inner & body, glass, 1.4)
    T.put(on & ~body, glass, whole(2.2 + 1.2 * (v > 0), 2))
    T.put(inner & body & (np.hypot((u - .68 * n) / 2.3, (v - .4) / .95) < 1), glass, 7.2 + 2.0 * light)


SPOT = {'ms_cobaltglass': 'ms_bluespot', 'ms_greenglass': 'ms_greenspot', 'ms_amberglass': 'ms_amberspot'}


def pool(T, P, i, slide, light):
    """The bottle's light on the grass, drawn out long by the low sun; it follows the grass."""
    x, y = P['bottles'][i][3]
    dx, dy = XX + .5 - x - slide, YY + .5 - y
    lift = T.step - 3.5
    d = np.hypot((dx + 1.2 * dy) / P['spot'], dy / 2.0) - .10 * lift
    grass = (YY >= P['field']) & T.isa('ms_wintergrass')
    g = SPOT[P['bottles'][i][2]]
    T.put((d <= 1) & grass, g, whole(3.2 + .8 * light + .6 * lift, 2))
    T.put((d <= .62) & grass, g, whole(4.8 + 1.8 * light + .5 * lift, 2))


# ---- daffodils: s stem, y petals, Y lit petals, o trumpet
DAFF = {True: [(29, 58, 5, 0), (33, 60, 7, 1), (26, 61, 6, 0), (42, 60, 5, 1), (38, 61, 6, 0), (30, 63, 5, 1), (35, 63, 4, 0), (41, 63, 5, 1)],
        False: [(30, 59, 5, 0), (33, 61, 6, 1), (27, 61, 5, 0), (43, 60, 5, 1), (40, 62, 6, 0), (31, 63, 4, 1), (36, 63, 5, 0)]}


def daffodils(T, art):
    for x, foot, tall, right in DAFF[art]:
        for dx, h in ((-2, tall - 3), (2, tall - 2)):
            T.put(along((x + .5, foot + .5), (x + .5 + dx, foot - h), .55), 'ms_bulbleaf', 4.0)
        T.put(box(x, foot - tall, x, foot), 'ms_bulbleaf', 5.4)
        T.sprite(['yY.', 'yYo', 'yy.'] if right else ['.Yy', 'oYy', '.yy'], x - 1, foot - tall + 1, dict(y=('ms_daffodil', 5.6), Y=('ms_daffodil', 7.6), o=('ms_daffodil', 3.0)))


# ---- the wren, facing left. b back, B lit back, d dark bars, w eyebrow, e eye, k bill, c cheek, u buff breast, l leg
WREN = {
    'sit': ['..bbb..dB',
            '.bbbbb.Bd',
            '.bwwwb.dB',
            'kbebbbbB.',
            '.ccbBBbbb',
            '.uubBdBdb',
            '.uuubbbb.',
            '..uuuub..',
            '...l.l...'],
    'sing': ['..bbb..dB',
             'k.bbbb.Bd',
             '.kwwwb.dB',
             'kkebbbbB.',
             '..cbBBbbb',
             '.uubBdBdb',
             '.uuubbbb.',
             '..uuuub..',
             '...l.l...'],
    'peer': ['.......dB',
             '.......Bd',
             '..bbbb.dB',
             '.bwwbbbB.',
             '.ebbbBBbb',
             'kccbBdBdb',
             'k.uubbbb.',
             '..uuuub..',
             '...l.l...'],
    'crouch': ['.........d',
               '........dB',
               '..bbb...B.',
               '.bwwwb.dB.',
               'kbebbbbbb.',
               '.ccbBdBdb.',
               '.uuubbbb..',
               '..lluub...'],
    'peck': ['......dB..',
             '......Bd..',
             '.....bbB..',
             '...bbBBb..',
             '..bbBdBb..',
             '.wwbbbb...',
             '.ebuuuu...',
             'kccu.l....',
             'k...l.....'],
    'up': ['....dB....',
           '....BdB...',
           '..bbbBdB..',
           '.bwwwbbb..',
           'kbebbbbbbd',
           '.cuubbbbBd',
           '..uuuub...'],
    'flap': ['..bbbb....',
             '.bwwwbbb.d',
             'kbebbbbbBd',
             '.cuuBdBb..',
             '..uuBdB...',
             '....dB....'],
}


def feather(blue):
    u = ('ms_bluespot', 8.5) if blue else ('ms_wren', 7.6)
    return dict(b=('ms_wren', 3.6), B=('ms_wren', 5.0), d=('ms_wren', 1.6), w=('ms_wren', 9.6), e=('ms_wren', 0), k=('ms_wren', .8), c=('ms_wren', 6.6), u=u, l=('ms_wren', 1.2))


def wren(T, how, x, foot, right=False, blue=False):
    rows = WREN[how]
    T.sprite(rows, int(round(x)) - (5 if right else 4), int(round(foot)), feather(blue), right)


# ---- the tale, by pose
def tale(art):
    """For each pose: how the wren stands or flies, where, which way it looks, and the bottle it is on."""
    P = PLAN[art]
    out = []

    def on(i, hows, right=False, off=None):                                    # off: the way it turns before it takes off
        for k, h in enumerate(hows):
            out.append((h, i, None, right if off is None or k < len(hows) - 1 else off))

    def fly(way, right):
        for k, q in enumerate(way):
            out.append(('flap' if k % 2 else 'up', None, q, right))
    a, b, c = P['hops']
    on(a, ['sing', 'sit', 'sing', 'sit', 'peer', 'crouch'])
    fly(P['down'], False)
    out.append(('crouch', None, P['land'], art))
    for h in ['sit', 'peck', 'peck', 'sit'] + ([] if art else ['sit']):
        out.append((h, None, P['peck'], art))
    out.append(('crouch', None, P['peck'], True))
    fly(P['up'][0], True)
    on(b, ['crouch', 'peer', 'sit', 'crouch'], not art, False)
    fly(P['up'][1], False)
    on(c, ['crouch', 'peer', 'crouch'], not art)
    fly(P['up'][2], not art)
    on(a, ['crouch', 'peer', 'peer'] + ['sit'] * 9)
    return out[:BEATS]


ROCK = [9, -7, 5, -3, 0]                                                      # degrees after a landing, pose by pose


def tilts(art):
    """How far each bottle leans from its rest at each pose: it rocks when the wren lands on it and a little when it leaves."""
    out = np.zeros((BEATS, len(PLAN[art]['bottles'])))
    t = TALE[art]
    for p in range(BEATS):
        i, before = t[p][1], t[p - 1][1]
        if i is not None and before != i:
            for k, r in enumerate(ROCK):
                out[(p + k) % BEATS, i] += r
        if before is not None and i != before:
            for k, r in enumerate((-5, 3, 0)):
                out[(p + k) % BEATS, before] += r
    return out * PLAN[art]['rock']


TALE = {v: tale(v) for v in (True, False)}
TILT = {v: tilts(v) for v in (True, False)}


def light_on(P, i, p):
    """A wisp of cloud passes the low sun once a loop, so the light leaves the bottles one after another, from right to left, and comes back in the same order."""
    x = P['bottles'][i][0][0]
    return 1 - pk.swell(p, BEATS, .34 + .3 * (1 - x / 64), .4)


def still(art):
    if art not in _STILL:
        T = Tones()
        yard(T, art)
        porch(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    for i in range(len(P['bottles'])):
        pool(T, P, i, round(-.36 * TILT[art][p, i] / P['rock']), light_on(P, i, p))
    tree(T, art)
    for i in range(len(P['bottles'])):
        bottle(T, P, i, TILT[art][p, i], light_on(P, i, p))
    daffodils(T, art)
    how, i, at, right = TALE[art][p]
    if i is not None:
        x, y = base_of(P, i, TILT[art][p, i])
        at = (x if art else 59 if i == P['hops'][0] else x, np.floor(y + .2))       # on the face it stays clear of the date's column and of the edge
    wren(T, how, *at, right, how == 'peck')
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bottle tree')


if __name__ == '__main__':
    skies = {'grey-gold sky': [(r, pk.shade('ms_greygold', s)) for r, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
