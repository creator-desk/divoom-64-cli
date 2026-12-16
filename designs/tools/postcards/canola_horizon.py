"""canola-horizon: a field of canola in full bloom under a deep blue storm sky, the opener of the Manitoba series on a 64x64 LED panel.

The picture. Low sun from behind us lights a huge field of canola, which runs to a dead-level horizon and meets a storm-blue sky in one hard line. Far off the field is thin bands of lemon, gold and a little green; nearer, the
bands open into drifts and tufts, and at our feet stand separate heads of four-petalled blossom over dark leaves. A pale gravel road with a grassy ditch runs straight from the lower right corner to the horizon, beside one
broad old bur oak, sunlit on its left and blue-green on its right. Slate-violet cloud stands over it all, with a far pale veil of rain on the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two bees leave their blossoms; a patch of brighter sunlight comes in at the left and crosses the field, then the road and the tree; a breath of
wind bends the near heads one after another; two other bees visit and leave the way they came; the rain veil drifts three columns and back; the first bees come home.

The face. The horizon is four rows lower and the cloud stands in the side columns and below the date, so the text has plain storm sky. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Storm, dusk and night: TEXT, a clock in warm white and a date in canola yellow, light on dark; every pixel behind it has relative luminance TEXT_MAX_LUMA or less. Pale skies: TEXT_PALE, a clock in storm blue and a
date in deep berry, dark on pale; TEXT_PALE_MIN_LUMA or more. SAFE and SAFE_PALE give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes low from the left and behind us (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky (stops and a glow), cloud (a large soft cloud from a few unlike lobes), veil (a far veil of rain);
- breath (a breath of wind), sunpatch (a moving patch of sunlight);
- field and tuft (canola to the horizon), head and leaves (near canola plants), broadleaf (a broad tree), road (a straight gravel road), bee;
- mist, far_trees, spruce, reeds; water, glints, mirror with slip; lamplight; animal (BISON, BELUGA), person;
- curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'canola-horizon'
FRAMES, SPEED = 48, 200
META = {"title": "Canola Horizon", "category": "nature",
        "description": "A field of canola in full yellow bloom runs to the horizon under a deep blue storm sky in Manitoba, with one old tree, a straight gravel road and bees at the nearest flowers. "
                       "#manitoba #prairie #pixelart"}
# the series' light pair, for storm, dusk and night: a clock in warm white and a date in canola yellow
TEXT = ('#FFF9E2', '#FFDC5E')
# the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT_PALE = ('#101E5A', '#5C0E34')
TEXT_MAX_LUMA, TEXT_PALE_MIN_LUMA = 0.115, 0.315
# the highest step of each ramp that is safe behind TEXT, and the lowest that is safe behind TEXT_PALE
SAFE = {'mb_canola': 0.0, 'mb_lemon': None, 'mb_storm': 5.0, 'mb_cloud': 4.4, 'mb_evening': None, 'mb_pink': 0.9, 'mb_dawn': None, 'mb_lake': 1.0, 'mb_shield': 5.3,
        'mb_bay': 2.0, 'mb_river': 2.4, 'mb_granite': 2.5, 'mb_limestone': 0.0, 'mb_sand': 0.3, 'mb_prairie': 2.9, 'mb_reed': 2.8, 'mb_aspen': 2.0, 'mb_spruce': 5.1,
        'mb_gravel': 1.4, 'mb_wood': 3.4, 'mb_white': None, 'mb_red': 3.4, 'mb_concrete': 2.0, 'mb_lamp': 3.2, 'mb_mist': None, 'mb_bison': 4.2, 'mb_whale': None,
        'mb_skin': 3.2, 'mb_warm': 2.6, 'mb_cool': 3.4}
SAFE_PALE = {'mb_canola': 2.3, 'mb_lemon': 0.5, 'mb_storm': 7.9, 'mb_cloud': 7.3, 'mb_evening': 2.0, 'mb_pink': 4.0, 'mb_dawn': 0.8, 'mb_lake': 4.1, 'mb_shield': 7.7,
             'mb_bay': 4.8, 'mb_river': 5.2, 'mb_granite': 5.3, 'mb_limestone': 2.8, 'mb_sand': 3.1, 'mb_prairie': 5.8, 'mb_reed': 5.3, 'mb_aspen': 4.5,
             'mb_spruce': 7.8, 'mb_gravel': 4.0, 'mb_wood': 5.8, 'mb_white': 2.2, 'mb_red': 6.7, 'mb_concrete': 4.7, 'mb_lamp': 5.3, 'mb_mist': 1.7, 'mb_bison': 6.6,
             'mb_whale': 1.3, 'mb_skin': 5.7, 'mb_warm': 5.2, 'mb_cool': 5.9}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # canola in bloom, gold: russet (0-1), amber (2-3), gold (4-5), canola yellow (6-7), lemon (8), pale (9-10)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # storm sky, and night sky: ink blue (0-1), storm blue (2-4), blue (5-6), pale blue (7-8), silver (9-10)
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    # storm cloud: blue-violet shade (0-2), slate violet (3-4), violet (5-6), lilac (7-8), rose white (9-10)
    'mb_cloud': pk.make_ramp(['#182054', '#2E3874', '#4C5292', '#7876B0', '#ACA2CC', '#E6D4E2']),
    # long evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), peach rose (6), gold (7-8), pale yellow (9-10)
    'mb_evening': pk.make_ramp(['#3C66C4', '#7C98DE', '#BCB8E0', '#F6C4B8', '#FFD884', '#FFEE9C']),
    # northern pink dusk: blue violet (0-1), violet (2-3), lilac (4-5), pink (6-7), rose peach (8), pale peach (9-10)
    'mb_pink': pk.make_ramp(['#3A489C', '#6E66BE', '#B288CE', '#F09CC0', '#FFB8B2', '#FFDEC4']),
    # dawn sky: clear blue (0-1), pale blue (2-3), silver blue (4-5), rose pearl (6-7), peach (8), pale yellow (9-10)
    'mb_dawn': pk.make_ramp(['#5A88DC', '#8EB6F0', '#C2D4F4', '#F2D2DE', '#FFDCB8', '#FFF2C2']),
    # big lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), rose (6-7), peach (8), gold (9-10)
    'mb_lake': pk.make_ramp(['#24468E', '#4672C0', '#8694D8', '#D8A2C6', '#FFC09A', '#FFE8A4']),
    # dark Shield lake: ink (0-2), blue black (3-4), deep teal blue (5-6), blue (7-8), silver (9-10)
    'mb_shield': pk.make_ramp(['#081434', '#0E2850', '#18466E', '#347496', '#78AAC4', '#D8EAEA']),
    # Hudson Bay water: deep blue (0-2), cold blue (3-4), blue (5-6), silver blue (7-8), rose silver (9-10)
    'mb_bay': pk.make_ramp(['#1A3878', '#305EA4', '#548CC6', '#88B6DE', '#C4D0EE', '#FCE0E2']),
    # river water: deep teal blue (0-2), teal (3-4), green blue (5-6), pale jade (7-8), cream shine (9-10)
    'mb_river': pk.make_ramp(['#103458', '#185C7C', '#328A9C', '#6CB8B8', '#B4DECC', '#FCF6D6']),
    # pink granite: violet shade (0-2), mauve (3-4), rose brown (5), pink granite (6-7), sunlit (8-10)
    'mb_granite': pk.make_ramp(['#34285C', '#64487C', '#A46C8C', '#DC989A', '#FAC6B0', '#FFEED8']),
    # limestone and old stone: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mb_limestone': pk.make_ramp(['#505A9A', '#7E86BC', '#B2ACD0', '#DECCCC', '#F8E6C8', '#FFFAE8']),
    # beach sand: violet shade (0-2), rose (3-4), tan rose (5), gold sand (6-7), pale (8-10)
    'mb_sand': pk.make_ramp(['#664C86', '#A67292', '#DE9E88', '#FACC92', '#FFE6B2', '#FFF8DE']),
    # prairie grass and canola leaf: night blue (0-1), blue green (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    # marsh reeds and cattails, dry grass: violet (0-1), plum brown (2-3), russet (4-5), straw gold (6-7), pale (8-10)
    'mb_reed': pk.make_ramp(['#2C2A5C', '#62446A', '#A46A56', '#DCA04C', '#F8D070', '#FFF2B6']),
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # gravel road: blue shade (0-2), violet grey (3-4), lilac stone (5-6), pale gravel (7-8), sunlit (9-10)
    'mb_gravel': pk.make_ramp(['#383A78', '#68669A', '#A094B6', '#D4C0C4', '#F4DEC4', '#FFF6DE']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # old concrete, steel: navy shade (0-2), blue slate (3-4), blue grey (5-6), silver lilac (7-8), cream (9-10)
    'mb_concrete': pk.make_ramp(['#26306A', '#4C5C94', '#7A8AB4', '#AAB2CE', '#DCD4D4', '#FAF0DA']),
    # lamps, lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), amber (7), yellow (8), cream (9-10)
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # white animals, beluga and polar bear: blue shade (0-2), pale blue (3-4), pearl lilac (5-6), cream (7-8), white (9-10)
    'mb_whale': pk.make_ramp(['#5E78C4', '#94AAE2', '#CACEF0', '#F4DCE4', '#FFF0DC', '#FFFFF6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
})
FINE = ('mb_storm', 'mb_evening', 'mb_pink', 'mb_dawn')          # ramps laid in quarter steps; the others in half steps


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


SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): low on the left, off the panel and behind us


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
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


# ---- sky, cloud and rain

def sky(T, stops, glow=None, ramp='mb_storm'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, lobes, base, light=0.0, ramp='mb_cloud', seed=3, turn=1.0):
    """One large soft cloud: lobes of (column, row, radius across, radius up, step), far ones first, few and unlike; each is shaded as its own ball, paler toward the sun, its edge a little ragged. Everything
    stops at the row `base`, which wanders by a row."""
    foot = base + np.round(1.6 * (vn(XX, 0 * XX, 9.0, seed) - 0.5))
    jog = 0.22 * (vn(XX, YY, 5.0, seed + 1) - 0.5)
    for x, y, a, b, step in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v)
        face = np.hypot(u - 0.45 * SUN[0], v - 0.85 * SUN[1])                              # round each lobe's own sunlit brow
        lit = np.select([face < 0.50, face < 0.85, face < 1.20], [1.5, 0.75, 0.0], -0.75) * turn
        T.put((d + jog < 1) & (YY <= foot), ramp, whole(step + light + lit, 2))


def veil(T, x, wide, top, foot, lift=1.4, slant=0.25, shift=0, seed=4, ramp='mb_storm'):
    """A far veil of rain from the row `top` to the horizon `foot`: soft upright streaks of one width all the way down, leaning by `slant` columns a row, which lift the sky behind them along its own ramp.
    shift: whole columns it has drifted."""
    at = XX + slant * (YY - top) - shift
    u = (at - x) / wide + 0.5 * (vn(at, YY / 6.0, 1.6, seed + 1) - 0.5)
    thick = (np.abs(u) < 1) * (0.55 + 0.45 * (vn(at, 0 * YY, 1.5, seed) > 0.45)) * (1 - 0.45 * (np.abs(u) > 0.75))
    on = (YY >= top) & (YY < foot) & (thick > 0.12)
    old = np.where(T.name == T.index(ramp), T.step, 3.4)
    T.put(on, ramp, whole(old + lift * thick, 2))


# ---- wind and moving light

def breath(p, x, start=9, cross=9.0, rise=2.5, fall=4.5):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right, up quickly and back slowly."""
    t = p - start - cross * np.asarray(x, float) / N
    return np.where(t < rise, ease(t / rise), 1 - ease((t - rise) / fall))


def sunpatch(p, first=3, last=27, half=13.0, soft=17.0, steps=1.5, lean=0.35):
    """The steps a moving patch of sunlight adds at each pixel at pose p: it enters at the left after pose `first` and is gone at the right by pose `last`. The edge is `soft` columns deep and moves about a
    quarter of that a pose, so no pixel jumps. Use with Tones.lay(lift=..., only=...)."""
    reach = half + soft
    mid = -reach - 8 + (N + 2 * reach + 30) * np.clip((p - first) / (last - first), 0, 1)
    return whole(steps * ease(1 - (np.abs(XX - mid + lean * (YY - 44)) - half) / soft), 2)


# ---- the field

def field(T, top, vx=32.0, seed=5, sway=None, on=None, near=N, lit=0.0):
    """A field of canola in bloom from the row `top` (the horizon) to the panel's foot. Far off it is thin bands of lemon, gold and a little green; toward us the bands open into drifts and then into separate
    tufts of bloom with green between them. vx: the column the rows run to; sway: wind at each pixel, 0 to 1; on: where the field is; near: the row where plants laid by hand begin."""
    up = np.zeros((N, N)) if sway is None else sway
    on = (YY >= top) if on is None else on & (YY >= top)
    q = np.clip(YY - top, 0, None)
    deep = 9.0 * np.log(q + 2.2)                                       # the distance, drawn together toward the horizon
    side = (XX - vx) / (q + 5.0) * 9.0
    drift = vn(side * 0.26 + deep * 0.20, deep * 0.55, 1.0, seed) + 0.25 * (vn(side * 0.9, deep * 1.2, 1.0, seed + 2) - 0.5)
    T.put(on, 'mb_canola', whole(np.clip(6.3 + 3.6 * (drift - 0.5) + 0.8 * up + lit, 4.8, 8.0), 1))
    T.put(on & (q > 1) & (q < 13) & (vn(side * 0.34 + 7, deep * 0.95, 1.0, seed + 9) > 0.80), 'mb_prairie', whole(6.6 + 0.8 * up + lit, 1))
    gaps = on & (vn(side * 1.6, YY * 0.62, 1.0, seed + 5) < np.clip((q - 9) / 11.0, 0, 0.75))
    T.put(gaps, 'mb_prairie', whole(np.clip(7.0 - 0.24 * q, 2.0, 5.4) + 0.8 * up + lit, 1))
    y, row = top + 9.0, 0
    while y < near:
        d = (y - top) / 26.0
        gap = 2.6 + 4.4 * d
        for i in range(int(N / gap) + 3):
            a, b, c, e = (float(_hash(float(i), float(row), seed + k)) for k in (11, 12, 13, 14))
            x, r = int(round((i + 0.5 * (row % 2) + 0.7 * (a - 0.5)) * gap)), int(round(y + (b - 0.5) * (1 + 2.4 * d)))
            if e < 0.16 or not (0 <= x < N and top <= r < N) or not on[r, x]:
                continue
            wind = float(up[r, x])
            tuft(T, x + int(round(wind * (d > 0.4))), r, 0 if d < 0.48 else 1 if d < 0.68 else 2, round(1.8 * (float(drift[r, x]) - 0.5) + 0.8 * wind, 0) + lit, c > 0.5, on)
        y += 1.6 + 2.6 * d
        row += 1


# small tufts of bloom: p pale petals, y yellow, o gold in shade, g green under them
TUFTS = [['pp', 'yo'], ['.pp.', 'pyyo', '.oo.'], ['..pp.', '.pyyy', 'pyyyo', '.yoo.', '..g..']]


def tuft(T, x, foot, size=0, light=0.0, flip=False, on=None):
    """A small head of canola seen from some way off, its lowest row on row foot: size 0 to 2."""
    rows = TUFTS[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            a, b = x + i - 1 + (flip and j == 0), foot - len(rows) + 1 + j
            if ch != '.' and 0 <= a < N and 0 <= b < N and (on is None or on[b, a]):
                T.dot(a, b, *dict(p=('mb_lemon', 6.4 + light), y=('mb_canola', 7.0 + light), o=('mb_canola', 5.2 + light), g=('mb_prairie', 4.4 + light))[ch])


# near heads of canola by hand: four-petalled blossoms, 4 to 5 px each, loosely heaped under green buds, with leaf showing between. p pale petal, y yellow, o gold in shade, h the green heart of a blossom, b bud, g stem
HEADS = {'broad': ['....bb.....', '...pb.yy...', '.pp.ppyy.y.', '.ppyhpooyyo', '..yyppoyhyo', 'pp.ophyyoo.', 'pphyoyyo.yy', '.yyooooyhyo', '..oyppo.yo.', '...pphy.o..', '....yyo....', '.....g.....'],
         'tall': ['...b......', '..bbb.....', '..pp.yy...', '.ppyhyy...', '..yyppoyy.', '.ppopphyyo', 'pphyyyo.oo', '.yyo.oyy..', '..ppoyhyo.', '..pyho.oo.', '...yo.g...', '.....g....'],
         'mid': ['..b....', '..bb...', '..ppy..', '.pphyy.', 'ppoyyo.', 'pypyhoo', '.yyhpyo', '..oy.o.', '...g...'],
         'small': ['..b..', '.py..', 'pphyo', 'yypyo', '.yoo.', '..g..']}
LEAVES = {'big': ['ll...dd', '.llgdd.', '..lgd..', '...g...'], 'low': ['.ll..', 'llgd.', '..gdd']}
OTHER = str.maketrans('pold', 'opdl')                             # turned the other way, a plant still has the sun on its left


def head(T, x, foot, kind='tall', stem=3, nod=0, light=0.0, flip=False):
    """One near canola plant over dark leaves, the lowest row of its stem on row foot: a loose head of blossoms, `stem` rows of stem below it. nod: columns the head leans in the wind (the stem stays)."""
    rows = [r[::-1].translate(OTHER) if flip else r for r in HEADS[kind]]
    ink = dict(p=('mb_lemon', 7.0), y=('mb_canola', 7.2), o=('mb_canola', 5.2), h=('mb_prairie', 6.6), b=('mb_prairie', 7.4), g=('mb_prairie', 5.6))
    at = rows[-1].index('g')
    for j in range(stem):
        T.dot(x + at, foot - j, *ink['g'])
    T.sprite(rows, x + nod, foot - stem, ink, light=light)


def leaves(T, x, foot, kind='big', light=0.0, flip=False):
    """A pair of canola leaves on a stem, paler toward the sun, over dark ground."""
    T.sprite([r[::-1].translate(OTHER) if flip else r for r in LEAVES[kind]], x, foot, dict(l=('mb_prairie', 5.0), d=('mb_prairie', 3.6), g=('mb_prairie', 5.4)), light=light)


# ---- the tree and the road

def broadleaf(T, clumps, trunk, light=0.0, ramp='mb_aspen', sun=1.0, seed=2):
    """A broad old tree. clumps: (column, row, radius across, radius up), far ones first, hand laid, flat and overlapping, each with a pale top toward the sun and a dark foot; the whole crown is then shaded as one
    form from its sunlit side to blue-green. trunk: hand-laid (column, row, width) from the foot up; sun: how strong the sunlight on it is."""
    x0, x1 = min(c[0] - c[2] for c in clumps), max(c[0] + c[2] for c in clumps)
    y0, y1 = min(c[1] - c[3] for c in clumps), max(c[1] + c[3] for c in clumps)
    for x, y, w in trunk:
        for i in range(w):
            T.dot(x + i, y, 'mb_wood', (5.6 if i == 0 else 2.4) + light)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.5 * (_hash(XX, YY, seed + k) - 0.5) * (np.hypot(u, v) > 0.55)
        form = np.interp((XX - x0) / (x1 - x0) + 0.22 * (vn(XX, YY, 3.0, seed + 40) - 0.5), [0.1, 0.46, 0.62, 1.0], [6.5, 5.6, 3.5, 2.2]) - 0.8 * (y - y0) / (y1 - y0)
        own = -0.45 * u - 0.90 * v
        on = d < 1
        pad = np.pad(on, 1)
        on &= (pad[:-2, 1:-1].astype(int) + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:]) > 1                   # no loose leaves
        T.put(on, ramp, whole(np.clip(light + form * sun + 1.4 * (1 - sun) + np.select([own > 0.42, own > -0.40], [1.2, 0.0], -1.5), 1.0, 8.4), 1))


def road(T, top, vx, left, right, verge=0.30, light=0.0, seed=6):
    """A straight gravel road on flat ground, running to the column vx on the horizon `top`. left and right: columns each edge moves out for every row toward us; verge: the same for the grassy ditch on both sides.
    Two pale wheel tracks and a little loose stone between them."""
    q = np.maximum(YY - top, 0) + 0.6
    at = (XX - vx) / q
    ragged = 0.5 * (vn(XX, YY, 1.6, seed) - 0.5) / np.sqrt(q)
    ditch = (YY >= top + 1) & (at + ragged > left - verge) & (at + ragged < right + verge)
    T.put(ditch, 'mb_prairie', whole(4.4 + 1.8 * (vn(XX * 1.4, YY * 0.8, 1.6, seed + 2) - 0.5) + 1.2 * (at > right) - 1.3 * (np.abs(at - left + 0.07) < 0.07) + light, 1))
    u = (at - left) / (right - left)
    way = (YY >= top) & (u + 0.12 * ragged >= 0) & (u + 0.12 * ragged <= 1)
    track = (np.abs(u - 0.27) < 0.10) | (np.abs(u - 0.70) < 0.11)
    T.put(way, 'mb_gravel', whole(5.6 + 1.5 * track - 1.0 * (u > 0.93) + 0.9 * (vn(XX * 0.45, YY * 1.5, 1.8, seed + 4) - 0.5) + light, 1))


# ---- bees

BEE = {'fly': ['.ww.', 'kaka'], 'down': ['..ww', 'kaka'], 'rest': ['.ww', 'kak']}


def bee(T, x, y, pose='fly', flip=False):
    """A bee of 3 to 4 px, amber and dark with a pale wing, its lowest row on row y."""
    T.sprite(BEE[pose], x, y, dict(a=('mb_canola', 2.6), k=('mb_bison', 0.6), w=('mb_mist', 8.0)), flip=flip)


# ---- for the other designs of the series: water, mist, spruce, reeds, lamplight, animals and people (not in this picture)

def mist(T, puffs, ramp='mb_mist', light=0.0, seed=3):
    """Mist, spray or foam: puffs of (column, row, radius across, radius up, thickness 0 to 1), added into one thickness, from which each pixel takes its tone, so that it thins at the edge and never
    greys. Keep the puffs unlike and leaning one way; a still bank has a level foot."""
    thick = np.zeros((N, N))
    for x, y, a, b, k in puffs:
        thick += k * np.exp(-((XX - x) / a) ** 2 * 1.4 - ((YY - y) / b) ** 2 * 1.4)
    thick += 0.30 * (vn(XX, YY * 1.3, 3.4, seed) - 0.5) * (thick > 0.1)
    for least, step in ((0.30, 2.6), (0.46, 4.4), (0.64, 6.2), (0.86, 7.8)):
        T.put(thick > least, ramp, step + light)


def far_trees(T, line, tall=2.4, step=2.4, seed=1, light=0.0):
    """A far belt of spruce: line, its foot as (column, row) points; a closed dark band with a soft uneven top, never single tips."""
    foot = np.round(np.interp(XX, *zip(*line)))
    top = foot - np.round(tall * (0.65 + 0.75 * vn(XX, 0 * XX, 3.4, seed)))
    row = top[0].copy()
    row[1:-1] = np.maximum(row[1:-1], np.minimum(top[0, :-2], top[0, 2:]))                # no tip one column wide
    top = np.broadcast_to(row, (N, N))
    T.put((YY >= top) & (YY <= foot), 'mb_spruce', whole(step + light + 0.9 * (YY == top) + 0.8 * (vn(XX, YY, 2.2, seed + 3) - 0.5), 2))


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14):
    """A narrow black spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'mb_wood', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'mb_spruce', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))


def water(T, top, bands, ramp='mb_shield', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def glints(T, rows, p=0, ramp='mb_shield', swell=0.9):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by `swell` steps once a loop, one row after the other: the water glints."""
    for i, (y, marks, step) in enumerate(rows):
        for j, (x, long) in enumerate(marks):
            lift = swell * math.sin(2 * math.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


def slip(p, seed=0, reach=1.0):
    """How far each row of a reflection is shifted at pose p: whole pixels, in pairs of rows, each pair swaying once a loop."""
    pair = np.floor(np.arange(N) / 2)
    return np.round(reach * (0.9 * np.sin(pair * 2.4 + seed) + 0.7 * np.sin(2 * math.pi * p / BEATS + pair * 1.7))).astype(int)


def mirror(T, src, line, p=0, deep=20, ramp='mb_shield', keep=(), low=1.0, span=6.5, squash=1.0, seed=3, gaps=0.5):
    """What stands above a waterline turned over in calm water. src: a painting (Tones) of that thing alone; line: its waterline, a row or (column, row) points; deep: the rows after which it is gone.
    Every colour is laid along the water's own ramp by its brightness (from step `low`, `span` steps up), so that it never turns khaki; ramps named in `keep` (house paint, a tent) stay themselves, two steps
    darker. Rows slip in pairs, and level pieces of plain water open toward us."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    sl = slip(p, seed)
    edge = np.round(np.interp(XX[0], *zip(*line))) if isinstance(line, (list, tuple)) else np.full(N, float(line))
    for y in range(N):
        for x in range(N):
            d = y - int(edge[x])
            if not 0 <= d < deep:
                continue
            c = min(N - 1, max(0, x + (int(sl[y]) if d > 1 else 0)))
            up = int(edge[c]) - 1 - int(d * squash)
            if up < 0 or src.step[up, c] < 0:
                continue
            u = d / deep
            if _hash(float((x + 3 * (y // 2 % 5)) // 5), float(y), seed) < gaps * (u * 1.5 - 0.1):
                continue
            name = src.names[src.name[up, c]]
            if name in keep:
                T.dot(x, y, name, src.step[up, c] - 2.0 - 1.0 * u)
            else:
                at = T.step[y, x] if T.step[y, x] >= 0 else 3
                T.dot(x, y, ramp, whole(at + (low + span * g[up, c] - at) * (1 - u ** 1.6), 2))


def reeds(T, x, foot, tall=14, n=5, seed=1, lean=0.0, light=0.0, tails=True):
    """A stand of marsh reeds and cattails: n thin leaves fanning out from one foot, green low down and straw above, with one or two brown heads on straight stems. lean: columns their tips bend in the wind."""
    for i in range(n):
        a, b = float(_hash(float(i), 1.0, seed)), float(_hash(float(i), 2.0, seed))
        h = int(round(tall * (0.62 + 0.38 * a)))
        tip = (i - (n - 1) / 2) * 1.5 + 3 * (b - 0.5) + lean
        for j in range(h):
            u = j / h
            T.dot(x + (i - (n - 1) / 2) * 0.8 + tip * u ** 2, foot - j, *(('mb_aspen', 2.6 + 2.6 * u + light) if u < 0.6 else ('mb_reed', 5.0 + 2.4 * u + light)))
    for i in range(2 if tails else 0):
        c, h = x - 1 + 4 * i, tall - 3 * i
        for j in range(h):
            T.dot(c + round(lean * j / h * 0.6), foot - j, 'mb_aspen', 4.4 + light)
        for j in range(h - 5, h - 1):
            T.dot(c + round(lean * 0.6), foot - j, 'mb_wood', 2.6 + light)
            T.dot(c + 1 + round(lean * 0.6), foot - j, 'mb_wood', 4.4 + light)


def lamplight(x, y, reach=14.0, steps=3.4, flat=0.45):
    """The steps a warm lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=('mb_lamp',)): paint whatever stands near it in `mb_lamp` at 0.6 to 1.8. A soft pool, flatter than wide on the ground."""
    return whole(steps * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (flat * reach)) ** 2), 2)


# small animals for a wide scene, facing left; letters j to s are steps 0 to 9 of their ramp
BISON = ['...mmm......', '..mnnnmm....', '.lnnnnnmlkk.', 'klmnnnmllkkk', 'kklmnmllllkk', 'jklllmkkkkk.', '.jk.lk..k.k.', '.....k..k.k.']
BELUGA = ['...rrr......', '.rssrrrq....', 'rrsrrqqqpp.p', '.qqqpppoo.pp']


def animal(T, rows, x, foot, ramp='mb_bison', flip=False, light=0.0):
    """A small animal drawn in one ramp, its lowest row on row foot: BISON, 12 px, or BELUGA at the surface with ramp='mb_whale'."""
    T.sprite(rows, x, foot, inks(ramp), flip=flip, light=light)


# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
PEOPLE = {'stand': ['hh.', 'hs.', 'dc.', 'dc.', 'sc.', 'qt.', 'qt.', 'qt.'], 'walk': ['.hh.', '.hs.', '.dc.', '.dcs', '.dc.', '.qt.', 'q.t.', 'q..t'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'qt', 'qt', 'qt'], 'far': ['.h', '.s', 'dc', 'dc', 'qt', 'qt'], 'sit': ['hh..', 'hs..', 'dc..', 'dcs.', 'dqtt', '...t']}
PEOPLE_INK = [dict(h=('mb_bison', 0.8), s=('mb_skin', 8.0), c=('mb_warm', 4.6), d=('mb_warm', 2.8), t=('mb_cool', 3.8), q=('mb_cool', 2.6)),
              dict(h=('mb_bison', 4.4), s=('mb_skin', 8.6), c=('mb_cool', 6.4), d=('mb_cool', 4.6), t=('mb_bison', 3.2), q=('mb_bison', 2.0)),
              dict(h=('mb_bison', 0.2), s=('mb_skin', 4.4), c=('mb_river', 6.0), d=('mb_river', 3.6), t=('mb_cool', 3.2), q=('mb_cool', 2.0))]


def person(T, x, y, pose='stand', look=0, flip=False, light=0.0):
    """A small plain person of 6 to 8 px, feet on row y: pose of PEOPLE, look of PEOPLE_INK; light=-2 or so at dusk."""
    T.sprite(PEOPLE[pose], x, y, PEOPLE_INK[look % len(PEOPLE_INK)], flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 2.0), (10, 3.0), (20, 4.0), (25, 5.0), (30, 6.0), (34, 7.0)], top=34, vx=35.0, road=(0.46, 1.10),
        clouds=[([(60, 5, 12, 9, 5.2), (44, 8, 10, 7.4, 5.0), (30, 13, 9, 7, 4.6), (53, 13, 12, 7, 4.0), (41, 17, 11, 6, 3.6), (19, 18, 9, 5, 3.8), (62, 19, 11, 6, 2.8), (29, 21, 11, 4, 2.6), (50, 21, 12, 4, 2.2), (40, 24, 17, 2.4, 1.4)], 24),
                ([(0, 12, 9, 5, 4.2), (8, 17, 10, 5, 3.2), (-2, 18, 10, 6, 2.6), (6, 21, 13, 3, 1.8)], 22)],
        veil=dict(x=13, wide=8, top=23), tree=(52, 39, 1.0),
    ),
    False: dict(
        sky=[(0, 2.0), (14, 3.25), (24, 4.25), (30, 5.25), (35, 6.25), (38, 7.0)], top=38, vx=35.0, road=(0.50, 1.16),
        clouds=[([(64, 20, 10, 7, 4.6), (56, 26, 9, 4, 3.8), (63, 28, 12, 4, 2.6), (45, 30, 11, 2.6, 2.0)], 31), ([(-1, 22, 9, 6, 4.2), (5, 27, 9, 4, 3.2), (14, 30, 12, 2.6, 2.0)], 30)],
        veil=dict(x=14, wide=7, top=30), tree=(54, 43, 0.84),
    ),
}
# the tree, as (columns, rows) from its foot: clumps of leaf and the trunk
CROWN = [(4, -14, 4.2, 3.2), (-2, -15.4, 4.6, 3.0), (8, -10, 3.6, 3.2), (-6, -11, 4.6, 3.6), (1, -10, 5, 3.6), (6, -7, 4.8, 2.6), (-6, -7, 4.2, 2.6), (0, -7, 3.6, 2.2)]
TRUNK = [(-2, 0, 4), (-1, -1, 3), (-1, -2, 2), (-1, -3, 2), (-1, -4, 3), (-2, -5, 2), (1, -5, 2)]
# the nearest plants by hand, far to near: (column of the left edge, lowest row, drawing, flipped)
NEAR = [(11, 55, 'small', 2, False), (22, 55, 'small', 2, True), (31, 56, 'small', 2, False), (-4, 60, 'mid', 3, False), (15, 62, 'mid', 4, True), (36, 65, 'mid', 3, False), (25, 65, 'tall', 4, False), (2, 66, 'broad', 4, False)]
LEAF = [(9, 61, 'low', False), (21, 62, 'big', True), (33, 62, 'low', True), (12, 64, 'big', False), (2, 64, 'low', True), (29, 64, 'low', False), (37, 63, 'low', False), (22, 65, 'low', False)]
# the bees by pose, home to a blossom and away the way they came: {pose: (column, row, drawing, flipped)}; the rest holds between the two poses of `stay`
BEES = [dict(path=[(5, 49), (0, 46), (-4, 43)], out=4, back=27),
        dict(path=[(31, 52), (36, 49), (42, 47), (48, 46), (55, 44), (62, 41)], out=2, back=31),
        dict(path=[(17, 50), (13, 47), (8, 45), (3, 44), (-3, 42)], out=20, back=11),
        dict(path=[(38, 56), (42, 52), (47, 49), (52, 46), (58, 44), (63, 41)], out=21, back=13)]
LIT = ('mb_canola', 'mb_lemon', 'mb_prairie', 'mb_gravel', 'mb_aspen', 'mb_wood')


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    top, vx = P['top'], P['vx']
    sky(T, P['sky'])
    for lobes, base in P['clouds']:
        cloud(T, lobes, base)
    veil(T, foot=top, shift=int(round(3 * math.sin(math.pi * p / BEATS) ** 2)), **P['veil'])
    up = breath(p, XX)
    field(T, top, vx, sway=np.round(up), near=51)
    road(T, top, vx, *P['road'])
    x, y, s = P['tree']
    broadleaf(T, [(x + a * s, y + b * s, c * s, d * s) for a, b, c, d in CROWN], [(x + a, y + b, w) for a, b, w in TRUNK])
    ground = (YY > 51.4 + 1.6 * np.sin(XX / 4.1) + 1.2 * np.sin(XX / 2.3 + 1)) & ((XX - vx) / (YY - top + 0.6) < P['road'][0] - 0.30)
    T.put(ground, 'mb_prairie', whole(np.clip(3.4 - 0.10 * (YY - 52), 2, 4) + 1.4 * (vn(XX, YY, 2.2, 7) - 0.5), 1))
    for a, b, kind, flip in LEAF:
        leaves(T, a, b, kind, flip=flip)
    for a, b, kind, stem, flip in NEAR:
        head(T, a, b, kind, stem, int(round(float(breath(p, a + 4)))), flip=flip)
    uncross(T)
    for b in BEES:
        away = (p - b['out']) % BEATS                              # poses since it left its blossom; it is home again at `back`
        home = (b['back'] - b['out']) % BEATS
        i = 0 if away >= home else min(away + 1, home - away)
        if i < len(b['path']):
            x, y = b['path'][i]
            right = (b['path'][1][0] > b['path'][0][0]) != (i == 0 or away + 1 > home - away)
            bee(T, x + (int(round(float(breath(p, x)))) if i == 0 else 0), y + (0 if art else 1), 'rest' if i == 0 else 'fly' if i % 2 else 'down', right)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im, sunpatch(p) * ((YY >= PLAN[art]['top'] - 24) if art else (YY > 28)), LIT)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'field')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10) + 1) for n, v in SAFE.items() if v is not None}), (TEXT_PALE, {n: range(round(v * 10), 101) for n, v in SAFE_PALE.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_PALE) == {n for n in pk.paint_kit.RAMPS if n.startswith('mb_')}
    skies = {'storm': [(y, pk.shade('mb_storm', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
