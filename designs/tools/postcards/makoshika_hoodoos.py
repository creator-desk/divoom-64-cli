"""makoshika-hoodoos: a triceratops skull half out of a striped clay bank at sunset, with capped hoodoos behind it, for the Montana series on a 64x64 LED panel.

The picture. Makoshika State Park at the end of a hot day. At the right stand three hoodoos of buff clay, fluted and cracked, each under a broad, broken slab of dark sandstone that tilts its own way. Striped badlands in buff, rust and grey-violet
run off to the left under a lilac and apricot sky. In front a dark bank of clay has been cut back, and a triceratops skull lies in it: hooked beak, short nose horn, two long brow horns, a scalloped frill whose back is still in the hill. A digger in
a straw hat kneels beside it with a brush. A plain aqua tarp on leaning poles shades a second digger, a bucket and a few tools.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A nighthawk, long bent wings with a white bar near each tip, swoops across the open sky and is gone. The digger gives the skull three strokes of the brush, a little dust
drifts off along the bank, and they lean back to look. The breeze that carried the dust lifts the tarp's edge and lets it fall. Then the nighthawk comes in again.

The face. The hoodoos keep to the right of the clock, the badlands lie lower, and the nighthawk flies in the gold strip of sky below the date. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'makoshika-hoodoos'
FRAMES, SPEED = 48, 200
META = {"title": "Makoshika", "category": "nature",
        "description": "A digger brushes the clay from a triceratops skull at sunset in Montana's striped badlands, below capped hoodoos, as a nighthawk swoops past. #montana #dinosaur #pixelart"}
# the series' dark pair, from its opener: every pixel behind it has a relative luminance of 0.299 or more
TEXT = ('#08244A', '#561804')

# The series' ramps used here, from its opener (going_to_the_sun.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # apricot evening: blue violet (0-1), lilac (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'mt_evening': pk.make_ramp(['#4C6CCC', '#9088DC', '#E298C4', '#FFA688', '#FFC474', '#FFEAAA']),
    # its rust-red beds, and badlands rust: wine (0-1), maroon (2-3), rust (4-5), red clay (6-7), apricot (8-10)
    'mt_rust': pk.make_ramp(['#32143E', '#682648', '#A84246', '#DC744C', '#FAB078', '#FFE6BE']),
    # badlands clay, buff: violet (0-1), mauve rose (2-3), terracotta buff (4), buff (5-7), cream (8-10)
    'mt_buff': pk.make_ramp(['#583E78', '#9A6288', '#DA967C', '#F6C286', '#FFE0A8', '#FFF6D8']),
    # badlands clay, grey-violet: indigo (0-1), violet (2-4), lilac (5-7), pale lilac (8-10)
    'mt_shale': pk.make_ramp(['#221E52', '#463C80', '#7062AC', '#A292CC', '#D4C4E2', '#FAECEC']),
    # alpine meadow: blue-green shade (0-1), green (2-4), fresh green (5-6), sunlit lime (7-8), pale gold green (9-10)
    'mt_meadow': pk.make_ramp(['#0C4858', '#14744E', '#3CA44A', '#84CC50', '#CCE86E', '#FAFABA']),
    # broadleaf and mixed forest: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'mt_forest': pk.make_ramp(['#08284C', '#0C4E54', '#1C784E', '#50A64C', '#A2D05E', '#EEF6A4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # flowers in lilac and pink (lupine, aster, fireweed): violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mt_bloom': pk.make_ramp(['#44308C', '#8048BC', '#C86CD0', '#F49EDA', '#FFD4EA', '#FFFCF8']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # weathered wood: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mt_wood': pk.make_ramp(['#281F54', '#52447A', '#8C6A98', '#C898A0', '#ECCAAC', '#FFF0D2']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # fossil bone: violet shade (0-1), mauve brown (2-3), rose tan (4-5), bone (6-7), cream (8-10)
    'mt_bone': pk.make_ramp(['#4C3664', '#885E78', '#C6927E', '#EEC496', '#FFE6BE', '#FFFAE6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # bright aqua cloth: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mt_aqua': pk.make_ramp(['#10305E', '#126A8A', '#22A4AC', '#5CD4C8', '#AEF0DE', '#F2FEF2']),
    # the hoodoos' caps, iron-brown sandstone: ink plum (0-1), umber (2-3), rust brown (4-5), copper (6-7), gold light (8-10)
    'mt_makoshika_cap': pk.make_ramp(['#24123C', '#4E2642', '#8A4440', '#C87848', '#F8BC78', '#FFEABC']),
})
FINE = ('mt_evening',)                # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='mt_evening'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the land

# the striped badlands behind, laid by hand. their skyline; the spurs and gullies as faces from left to right, (column at row 21, column at row 39, step), in sun and shade by turns; and the beds, level right through: (first row, ramp, steps on the light)
SKYLINE = [(-9, 28), (1, 26), (4, 25), (5, 27), (9, 28), (11, 31), (14, 31), (16, 29), (17, 27), (18, 23.4), (19, 22), (22, 22), (23, 23.4), (26, 24), (27, 25.4), (31, 26), (32, 28), (37, 30), (44, 34), (70, 35)]
SPURS = ((-9, -9, 6.0), (3, 1, 3.2), (5, 5, 5.8), (8, 10, 3.4), (13, 12, 6.0), (18, 14, 4.6), (20, 18, 6.4), (25, 23, 3.0), (27, 28, 5.8), (30, 33, 3.0), (33, 38, 5.6), (37, 43, 3.4))
STRATA = ((0, 'mt_rust', -0.2), (24, 'mt_buff', 0.4), (26, 'mt_shale', 0.0), (28, 'mt_buff', 0.4), (30, 'mt_rust', -0.2), (33, 'mt_buff', 0.2), (34, 'mt_shale', 0.0), (36, 'mt_buff', 0.0))


def badlands(T, dx=0, dy=0, light=0.0):
    """Striped clay hills in the distance: every bed lies level, dips a row in the gullies and is cut off by the skyline; sunlit on the left of each spur."""
    x, y = XX - dx, YY - dy
    top = np.interp(x, [q[0] for q in SKYLINE], [q[1] for q in SKYLINE])
    on = y >= np.round(top)
    s = np.zeros((N, N))
    jog = np.round(1.2 * (_hash(np.floor(y / 2.0), 0 * y, 3) - 0.5))
    for a, b, step in SPURS:
        s = np.where(x >= np.round(a + (b - a) * (y - 21) / 18.0 + jog), step, s)
    v = y - 1.0 * (s < 4) * (vn(XX, 0 * YY, 3.0, 4) > 0.3)
    for i, (row, ramp, up) in enumerate(STRATA):
        end = STRATA[i + 1][0] if i + 1 < len(STRATA) else 99
        T.put(on & (v >= row) & (v < end), ramp, whole(s + up + light, 1))


# a juniper: g its sunny side, d its shaded side; three sizes
JUNIPER = {'S': ['.g.', 'ggd', 'gdd'], 'M': ['..g..', '.gmd.', 'ggmdd', 'gmddd', '.mdd.'], 'L': ['...gg..', '..ggmd.', '.ggmmdd', 'ggmgmdd', 'gmmmddd', '.mdmddd', '..ddd..']}


def juniper(T, x, foot, kind, light=0.0):
    T.sprite(JUNIPER[kind], x, foot, dict(g=('mt_meadow', 3.6), m=('mt_spruce', 4.6), d=('mt_spruce', 2.2)), light=light)


# ---- the hoodoos

# a pillar: its left and right edges and the line between sun and shade as (column, row) points, and its flutes as (column at the top, column at the foot, first row, last row, step); a cap: its outline, the lower edge of its sunlit top, and its cracks
def hoodoo(T, x0, y0, left, right, turn, flutes, beds, cap, lid, cracks, light=0.0, seed=1):
    """One hoodoo, its own points placed from (x0, y0): a clay pillar whose broken edges widen into the hill, upright flutes, thin level beds, and a broad tilted slab of dark sandstone with a broken end."""
    x, y = XX - x0, YY - y0
    foot = left[-1][1]
    jog = np.round(1.3 * (_hash(np.floor(y / 3.0), 0 * y, seed) - 0.5))
    a, b, c = (np.interp(y, [q[1] for q in e], [q[0] for q in e]) for e in (left, right, turn))
    on = (y >= left[0][1]) & (y <= foot) & (x >= np.round(a + jog)) & (x <= np.round(b + np.roll(jog, 2, axis=0)))
    sunny = x < np.round(c + jog)
    s = np.where(sunny, 7.4, 3.0) + np.where(x < np.round(a + jog) + 2, 1.0, 0) + np.where(x > b - 1.5, 0.8, 0) + light
    T.put(on & sunny, 'mt_buff', whole(s, 2))
    T.put(on & ~sunny, 'mt_shale', whole(s + 0.4, 2))
    for at, deep, ramp, d in beds:                                                  # a bed: (row, rows deep, ramp, its steps against the clay)
        row = np.round(y + 0.12 * x + 0.8 * vn(XX, 0 * YY, 4.0, seed))
        T.put(on & (row >= at) & (row < at + deep), ramp, whole(s + d * np.where(sunny, 1, 0.4), 2))
    for q0, q1, r0, r1, step in flutes:
        line_ = np.round(q0 + (q1 - q0) * (y - r0) / max(1, r1 - r0) + 0.8 * (vn(XX * 0, YY, 3.0, seed + int(abs(q0) * 3)) - 0.5))
        T.put(on & (x == line_) & (y >= r0) & (y <= r1), 'mt_shale' if step < 3 else 'mt_buff', step + light)
    off = [(p + x0, q + y0) for p, q in cap]
    slab = poly(off)
    low = np.roll(slab, 1, axis=0) & ~slab & on
    T.put(low, 'mt_shale', 1.6 + light)                                              # the slab's shadow on the clay
    T.put(np.roll(low, 1, axis=0) & on & (_hash(XX, 0 * YY, seed) > 0.45), 'mt_shale', 2.6 + light)
    T.put(slab, 'mt_makoshika_cap', 3.6 + light)
    T.put(slab & (x > 0.62 * max(p for p, _ in cap) + 0.38 * min(p for p, _ in cap)), 'mt_makoshika_cap', 2.2 + light)
    T.put(slab & poly([(p + x0, q + y0) for p, q in lid]), 'mt_makoshika_cap', 6.6 + light)
    T.put(slab & ~np.roll(slab, 1, axis=0), 'mt_makoshika_cap', 7.6 + light)
    T.put(slab & ~np.roll(slab, -1, axis=0), 'mt_makoshika_cap', 1.6 + light)
    T.put(slab & ~np.roll(slab, 1, axis=1), 'mt_makoshika_cap', 7.4 + light)
    for p, q, step in cracks:
        T.dot(p + x0, q + y0, 'mt_makoshika_cap', step + light)


TALL = dict(left=[(-3.5, 4), (-4, 12), (-5, 18), (-7, 24), (-11, 30), (-16, 35)], right=[(4.5, 4), (4, 10), (5, 17), (7, 24), (10, 30), (15, 35)], turn=[(1, 4), (0, 10), (1, 18), (1, 24), (0, 30), (-2, 35)],
            flutes=((-2, -4, 9, 22, 5.4), (-1, -7, 20, 34, 5.0), (1, 2, 6, 19, 4.4), (3, 6, 12, 30, 1.8), (-4, -11, 26, 35, 5.0), (2, 4, 22, 35, 2.0)), beds=((10, 2, 'mt_rust', -1.2), (16, 2, 'mt_shale', 0.0), (21, 1, 'mt_rust', -1.0), (27, 3, 'mt_shale', 0.2)),
            cap=[(-8.6, 0.6), (-6, -1.4), (-1, -2.6), (5, -3.6), (8.5, -3.4), (8.5, -1.4), (10.4, -1.2), (10.4, 1.6), (6, 2.4), (0, 3.6), (-5, 4.4), (-8.6, 3.4)], lid=[(-8.6, 1.6), (-6, 0.4), (-1, -0.8), (3, -1.8), (3, -4), (-9, -4)], cracks=((-3, 1, 1.4), (-3, 2, 1.4), (-2, 3, 1.4), (4, -1, 1.2), (4, 0, 1.2), (5, 1, 1.2)))
SHORT = dict(left=[(-3, 3), (-3, 9), (-5, 15), (-8, 20), (-12, 24)], right=[(3, 3), (4, 9), (5, 15), (8, 20), (12, 24)], turn=[(0, 3), (0, 9), (0, 15), (-1, 24)],
             flutes=((-2, -3, 6, 15, 5.2), (2, 4, 7, 22, 1.8), (-2, -6, 13, 23, 5.0)), beds=((7, 1, 'mt_rust', -1.0), (12, 2, 'mt_shale', 0.0), (18, 2, 'mt_rust', -1.4)),
             cap=[(-5.4, -0.6), (-2, -1.6), (3, -0.8), (5.8, 0.6), (5.8, 2.8), (3, 3.4), (3, 2.4), (-5.4, 2.4)], lid=[(-5.4, 0.4), (-1, -0.2), (3, 0.4), (3, -2), (-6, -2)], cracks=((1, 1, 1.4), (1, 2, 1.4)))


# ---- the dig

# the skull in side view, its beak to the left, two sizes; j to s are steps 0 to 9 of the bone
SKULL = {
    'L': ['....................qq.qq....', '.................qq.rrrrrrq..', '.......q.......qrrrrpppppprq.', 'r......qq.....qrqqppopppopprq', 'rrr.....qq....rrqpppoppoppprr', '.rrrr...qqp..qrqpppoppopppoqr', '...rrrrr.qqp.rrqppoppooponoq.', 
          '.....rrrrrqqpqrqpoppooponnoqr', '.......rrrrrrqqppoponnonnnor.', '..r.....qrrrrrqppoponnnnnoqq.', '.rr....qqrrrrrrqmoonnnnnnoq..', '.rrqqqrrrrrrrrrqmoonnnnnoq...', '.rrrrrrrrrrqllrqmoonnnnno....', 
          'rrrrrrrrrqqqllqqpmnnnnno.....', 'rrrqnqqqqqqqqqqqppmmnnm......', 'rrqqnqqqpppppqqpppomm........', 'rrqqpppppppppppppoo..........', 'rr..oooo..noooooo............', 'r..........nooon.............', 
          '............non..............'],
    'S': ['................qq.qq...', '......q......qq.rrrrrq..', 'r.....qq....qrrrqppppprq', 'rrr....qq...rrqppoppoprr', '.rrrr..qqp.qrqppoppopoqr', '...rrrr.qqqqrqpopponnoq.', '.....rrrrrqqrqpoponnnoqr', '.r.....qrrrrqppoonnnnoq.', 
          '.rr.qqrrrrrrrqmonnnnoq..', '.rrrrrrrrqllrqmonnnno...', 'rrrrrrrrqqllqqpmnnno....', 'rrqnqqqqqqqqqqppmnm.....', 'rrqqqppppppppppoo.......', 'rr..ooo..oooooo.........', 'r.........noon..........', 
          '...........n............'],
}



# the kneeling digger, facing left. y straw hat, b its band, h hair, s skin, z skin in shade, e the soft eye, c shirt, d shirt in shade, t trousers, q trousers in shade, u boots, w the brush's handle, k its bristles
DIGGER = {
    'up':   ['......yyy...', '......bbb...', '....yyyyyyy.', '.....seshh..', '.....sssh...', 'k....cccc...', '.k..ccccdd..', '..wwsscccd..', '......cccd..', '....ttttqq..', '....tt.qqquu'],
    'down': ['............', '.....yyy....', '.....bbb....', '...yyyyyyy..', '....sesh....', '....ssscc...', '.....ccccd..', 'kkwsscccdd..', '.....scccd..', '....ttttqq..', '....tt.qqquu'],
    'back': ['.......yyy..', '.......bbb..', '.....yyyyyyy', '......seshh.', '......sssh..', '.......ccc..', '......ccccd.', '......ccccd.', '.....sscccd.', '....wtttttqq', '...k.tt.qquu'],
}
DIGGER_INK = dict(y=('mt_butter', 7.6), b=('mt_brush', 3.6), h=('mt_bison', 1.6), s=('mt_skin', 6.8), e=('mt_bison', 1.4), z=('mt_skin', 5.0), c=('mt_denim', 6.2), d=('mt_denim', 4.0), t=('mt_forest', 5.6), q=('mt_forest', 3.6), u=('mt_bison', 1.6),
                  w=('mt_plank', 7.0), k=('mt_bone', 8.6))
# the second digger, under the tarp: standing to look on, or sitting on a box to sort what was found
HELPER = {'stand': ['..yyy..', '.yyyyy.', '..hsz..', '..hzz..', '..ccc..', '.cccdd.', '.zccdz.', '..ttq..', '..t.q..', '..u.u..'],
          'sit': ['.yyy...', 'yyyyy..', '.hsz...', '.hzz...', '.ccc...', '.cccdz.', '.ccttt.', '.xxx.t.', '.xxx.uu']}
HELPER_INK = dict(y=('mt_white', 7.4), h=('mt_bison', 0.8), s=('mt_skin', 4.8), z=('mt_skin', 3.8), c=('mt_bloom', 5.6), d=('mt_bloom', 3.6), t=('mt_denim', 3.0), q=('mt_denim', 1.8), u=('mt_bison', 1.0), x=('mt_plank', 3.0))
BUCKET = ['.kk.', 'k..k', 'rrrd', 'rrdd', '.rd.']
BUCKET_INK = dict(k=('mt_wood', 6.0), r=('mt_denim', 6.8), d=('mt_denim', 4.0))
# a trowel and a small hammer, lying on the ground
TOOLS = ['wwkkk.', '..kk..'], ['.kk...', 'kkkwww']
TOOLS_INK = dict(w=('mt_plank', 3.6), k=('mt_steel', 5.6))

# the nighthawk, flying right. a wing's dark tone, b body, w the white bar, l the paler trailing feathers
HAWK = {
    'glide': ['...a............', '...aa...........', '....ww..........', '.....aa.........', '.....aaa........', 'b.....aaaa......', 'bbb....aabbbb...', '.bbbbbbbbbbbbb..', '...b..aaabbb....', '.....aaaa.......', '...aaaa.........', '..ww............', '.aa.............', 'a...............'],
    'up': ['.a..........a...', '.aa........wa...', '..wa.......a....', '...aa.....aa....', '....aaa..aaa....', 'b.....aaaaa.....', 'bbbb..abbbbb....', '..bbbbbbbbbbbb..', '.......bbbb.....'],
    'down': ['b...............', 'bbbb...bbbbbb...', '..bbbbbbbbbbbb..', '......aaabb.....', '.....aaa........', '....aaa.........', '....aa..........', '...wa...........', '...a............', '..a.............'],
    'small glide': ['...a........', '...wa.......', '....aa......', 'b....aabb...', 'bbbbbbbbbbb.', '....aabbb...', '..aaa.......', '.wa.........', 'a...........'],
    'small up': ['.a.......a..', '.wa.....wa..', '..aa...aa...', 'b..aaaaab...', 'bbbbbbbbbbb.', '.....bbbb...'],
    'small down': ['b....bbbb...', 'bbbbbbbbbbb.', '....aabbb...', '...aaa......', '..aa........', '..wa........', '.a..........'],
}
HAWK_INK = dict(a=('mt_bison', 1.0), b=('mt_bison', 1.8), w=('mt_white', 9.0), l=('mt_bison', 3.4))


def tarp(T, x, y, deep=12, lift=0.0):
    """A plain tarp stretched aslant between leaning poles, low at the left and high at the right, its sunlit top toward us. (x, y): its low near corner; deep: rows from there to the ground; lift: how far, in rows, the breeze holds up its loose low edge."""
    for px, py, qx, qy, s in ((x + 13, y - 4, x + 12, y + deep - 2, 2.6), (x + 1, y, x, y + deep, 5.4), (x + 15, y - 3, x + 17, y + deep, 5.4)):
        for i in range(31):
            T.dot(math.floor(px + (qx - px) * i / 30 + 0.5), math.floor(py + (qy - py) * i / 30 + 0.5), 'mt_plank', s)
    for i in range(17):
        up = lift * max(0.0, 1 - i / 12.0)
        top = math.floor(y - 3.6 - 0.25 * i + 3.4 * max(0, 3 - i) / 3 - up + 0.5)         # the far edge, its low corner cut back
        low = math.floor(y + 0.6 - 0.25 * i - 1.5 * up + 0.5)
        for q in range(top, low + 1):
            T.dot(x + i, q, 'mt_aqua', 2.4 if q == low else 7.4 if q == top else 6.0 if i < 8 + 2 * (q - top) else 5.0)


def bank(T, pts, seed=4):
    """The dark clay bank the dig has been cut into: beds that follow its slope, broken and ragged, in shade beside the sunny ground. pts: its crest as (column, row) points."""
    crest = np.interp(XX, [q[0] for q in pts], [q[1] for q in pts])
    d = YY - np.round(crest + 1.2 * (vn(XX, 0 * YY, 3.0, seed) - 0.5))
    on = d >= 0
    v = d + 1.5 * (vn(XX, YY * 0.3, 6.0, seed + 1) - 0.5)
    ramp = np.searchsorted([1, 3, 5.5, 8, 9.5, 13, 15, 18, 20], v, side='right')
    tones = (('mt_buff', 7.2), ('mt_buff', 4.6), ('mt_rust', 3.6), ('mt_shale', 2.6), ('mt_rust', 2.8), ('mt_shale', 1.8), ('mt_rust', 2.4), ('mt_shale', 2.2), ('mt_rust', 2.6), ('mt_shale', 2.0))
    grain = vn(XX, YY, 2.4, seed + 2)
    for i, (n, s) in enumerate(tones):
        T.put(on & (ramp == i), n, whole(s + 0.8 * (grain > 0.76) - 0.6 * (grain < 0.2), 2))
    return on


def floor(T, pts, light=0.0, seed=6):
    """The trodden ground of the dig in the last sun: buff, in broad level patches, its near edge in shade."""
    edge = np.round(np.interp(XX, [q[0] for q in pts], [q[1] for q in pts]))
    on = YY >= edge
    n = vn(XX / 3.4, YY, 2.6, seed)
    T.put(on, 'mt_buff', whole(4.6 + 0.8 * (n > 0.62) - 0.8 * (n < 0.3) + 1.2 * (YY == edge) - 0.3 * (YY - edge) + light, 2))
    return on


PLAN = {
    True: dict(sky=[(0, 0.0), (8, 1.25), (16, 3.5), (23, 6.0), (29, 8.0)],
               far=(0, 0),
               hoodoos=((SHORT, 61, 17, -0.4, 3), (SHORT, 39, 20, 0.0, 5), (TALL, 50, 8, 0.0, 1)),
               bank=[(-1, 37), (9, 36.6), (17, 34), (30, 34), (39, 38), (48, 41), (56, 42), (64, 45)], floor=[(-1, 56), (8, 58), (28, 60), (33, 57), (52, 56), (64, 54)],
               cover=[(29, 54), (27, 51.4), (30, 49.4), (29, 47.4), (32, 45.4), (31, 43.4), (33.6, 41.4), (32.4, 39.4), (34, 36), (40, 36), (40, 54)],
               skull=('L', 5, 58), digger=(27, 57), tarp=(1, 27, 10), helper=('stand', 4, 37), bucket=(47, 56), tools=((0, 12, 61), (1, 52, 58)), junipers=((57, 47, 'M'), (20, 35, 'S')),
               flight={27: (-8, 1, 'glide'), 28: (-2, 4, 'down'), 29: (4, 7, 'glide'), 30: (10, 8, 'glide'), 31: (15, 7, 'up'), 0: (20, 5, 'glide'), 1: (25, 2, 'down'), 2: (29, -2, 'up'), 3: (33, -6, 'glide'), 4: (37, -10, 'glide')}),
    False: dict(sky=[(0, 1.0), (4, 2.25), (15, 2.25), (22, 2.75), (27, 4.0), (31, 5.75), (37, 7.75)],
                far=(6, 14),
                hoodoos=((SHORT, 62, 24, -0.4, 3), (SHORT, 45, 29, 0.0, 5), (TALL, 55, 14, 0.0, 1)),
                bank=[(-1, 44.6), (9, 44.4), (17, 43), (29, 43), (36, 46), (46, 48), (56, 49), (64, 51)], floor=[(-1, 60), (8, 61), (22, 63), (27, 60), (52, 59), (64, 58)],
                cover=[(24, 58), (22, 55.4), (25, 53.4), (24.4, 51.4), (27, 49.4), (26, 47.4), (28, 44), (34, 44), (34, 58)],
                skull=('S', 5, 61), digger=(22, 60), tarp=(0, 37, 8), helper=('sit', 6, 45), bucket=(41, 59), tools=((0, 46, 62),), junipers=((57, 54, 'M'),),
                flight={27: (-7, 28, 'small glide'), 28: (-2, 29, 'small down'), 29: (4, 29, 'small glide'), 30: (9, 29, 'small up'), 31: (14, 29, 'small glide'), 0: (19, 29, 'small glide'), 1: (25, 29, 'small down'), 2: (31, 29, 'small glide'), 3: (36, 29, 'small glide'), 4: (39, 29, 'small glide')}),
}


def still(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    badlands(T, *P['far'])
    R = Tones()
    for H, x, y, light, seed in P['hoodoos']:
        hoodoo(R, x, y, light=light, seed=seed, **H)
    _ROCK[art] = np.logical_or.accumulate(R.step >= 0, axis=1)                        # the rocks and all that lies past them, where the bird is out of sight
    over(T, R)
    dug = bank(T, P['bank']) & (YY < P['skull'][2])
    floor(T, P['floor'], 0.0 if art else -0.5)
    for q in P['junipers']:
        juniper(T, *q)
    x, foot = P['digger']
    for a, b, long in ((x + 5, foot, 13), (P['bucket'][0] + 1, P['bucket'][1], 8)):       # long shadows on the ground, away from the sun
        for i in range(long):
            for j in (0, 1):
                if j < 1 or 2 < i < long - 3:
                    T.dot(a + i, b + 1 + j, 'mt_buff', 2.6)
    uncross(T)
    T.sprite(BUCKET, *P['bucket'], BUCKET_INK)
    for i, a, b in P['tools']:
        T.sprite(TOOLS[i], a, b, TOOLS_INK)
    kind, x, foot = P['skull']
    bone = Tones()
    bone.sprite(SKULL[kind], x, foot, inks('mt_bone'))
    near = bone.step >= 0
    kept = T.step.copy(), T.name.copy()
    for axis, by in ((1, 1), (1, -1), (1, 2), (0, 1), (0, -1)):
        near = near | np.roll(near, by, axis=axis)
    T.put(near & dug, 'mt_shale', 2.0)                                      # plain shade round the bone, where the clay has been cut back
    over(T, bone)
    hill = poly(P['cover'])                                                        # the clay that still holds the back of the frill
    T.step, T.name = np.where(hill, kept[0], T.step), np.where(hill, kept[1], T.name)
    return T


_STILL, _ROCK = {}, {}


# ---- what moves

STROKES = {6: 'up', 8: 'down', 10: 'up', 11: 'down', 13: 'up', 14: 'down', 17: 'back', 25: 'up'}              # the digger's drawing from each pose on
LIFT = {18: 1.0, 19: 2.0, 20: 2.6, 21: 2.6, 22: 2.0, 23: 1.4, 24: 0.7}                                       # the tarp's loose edge in the breeze
# a puff of dust at each age: its ramp and step, and its pixels
PUFF = ((('mt_buff', 7.0), ('##', '##')), (('mt_buff', 6.6), ('.##', '###')), (('mt_buff', 6.2), ('.###.', '#####', '.##..')), (('mt_buff', 5.4), ('..##.#', '#####.', '.##.#.')), (('mt_shale', 6.0), ('.##.##', '###...', '..#..#')), (('mt_shale', 4.6), ('.#...#', '..##..')))
DRIFT = ((0, 1), (1, -5), (5, -9), (12, -8), (18, -7), (23, -6))


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    over(T, _STILL[art])
    T.sprite(HELPER[P['helper'][0]], *P['helper'][1:], HELPER_INK)
    tarp(T, *P['tarp'], lift=LIFT.get(p, 0.0))
    if p in P['flight']:
        x, y, pose = P['flight'][p]
        B = Tones()
        B.sprite(HAWK[pose], x, y + len(HAWK[pose]) - 1, HAWK_INK)
        over(T, B, ~_ROCK[art])
    x, foot = P['digger']
    for born in (9, 12, 15):
        if 0 <= p - born < len(PUFF):
            (ramp, step), spots = PUFF[p - born]
            dx, dy = DRIFT[p - born]
            for i, j in [(i, j) for j, row in enumerate(spots) for i, ch in enumerate(row) if ch == '#']:
                a, b = x + 1 + dx + i, foot - 6 + dy + j
                if T.names[T.name[b, a]] in ('mt_shale', 'mt_rust', 'mt_buff'):
                    T.dot(a, b, ramp, step)
    T.sprite(DIGGER[[v for q, v in [(0, 'up')] + sorted(STROKES.items()) if p >= q][-1]], x, foot, DIGGER_INK)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dig')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('mt_evening', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
