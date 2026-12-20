"""killarney-white-hills: white quartzite hills shine above a sapphire lake at Killarney, red maples on a point, a hiker's small red tent on a slab; Ontario, on a 64x64 LED panel.

The picture. An October morning in Killarney, seen from high on a bare quartzite slab above a lake. Across the deep sapphire water two long white ridges of the La Cloche hills lie one behind the other,
the nearer on the right: bare, rounded quartzite, each one large mass lit white over its shoulders and grey blue down its shaded flanks, its crest stepping a little along a smooth curve, a few
long broken ledges and cracks across it, a little low pine scrub hugging the rock in dips of the crest and small clumps of pine wood in the hollows and at the foot. Along their foot short runs of red and orange maples
alternate with dark spruce at the water. Just under the far shore the still lake holds the hills in level broken bands of pale and deep blue that fade out; below lies calm open sapphire with a
few long pale glints. From the left a low point comes out into the lake with two maples, one scarlet and one orange, on their trunks and a dark spruce among them. Near us, on our own broad
tilted slabs of smooth glaciated rock at the lower right, stands a small plain red dome tent, and a hiker in a yellow jacket
beside it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A cloud's shadow drifts slowly across the white hills from left to right, two columns a pose, and the rock dims under it
and shines again. The hiker walks from the tent down the slab toward its edge, stands looking out over the lake, and walks back to the tent. Quiet before and after.

The face. The sky holds the clock; the hills keep below row 28 between the side columns and rise only at the edges. The lake, the point and the slabs lie below.

Scale (a person is 1.7 m). The eye is 25 m above the lake on the slab; a point Y m away lies 25 f / Y rows under the horizon, f = 150 px (the opener's), horizon row 20 (art) or 30 (face). The far shore
is about 900 m off (4 rows under the horizon) and the nearer ridge stands about 95 m over the water there, 16 rows, so a maple crown at its foot is 1-2 px. The point is about 200 m off (19 rows under):
0.75 px a metre, its maples 9-12 m tall drawn 8-10 rows, crowns 4-5 px. The tent and hiker stand on our upper slab 8 m below the eye, about 40 m off: 3.75 px a metre, so the hiker is 7 rows
(1.7 m), the tent 3 m long and 1.5 m high, 12 x 6 px. Walking at about 0.9 m a second, the hiker covers 5 px in nine poses.

Light: the sun is high on the right, as in the opener. The ridges' shoulders and right-facing slopes are lit white, their left flanks and feet grey blue in soft
bands; ledge lips are lit, the rows under them and the cracks grey blue. The near slabs have a lit rounded lip and shade softly away from it, the nearer slab a step darker.
Frame-0 luma sits in the daylight band near the opener's: bright rock and sky held against a large dark sapphire lake.

Helpers from the opener (algonquin_canoe_maples.py on ontario-a): beat, _hash, vn, colours, whole, Tones, poly, curve, uncross, sky, far_hills, mirror (adapted to this lake's ramp), the series'
ramps. Its own: the quartzite ridges (rounded lit mass, stepped crest, broken ledges, cracks, pine clumps, crest scrub), the maples, the shore runs, the near slabs, the tent, the hiker and the cloud's shadow."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'killarney-white-hills'
FRAMES, SPEED = 48, 200
META = {"title": "White Hills", "category": "nature",
        "description": "White quartzite hills shine in the sun above a deep sapphire lake at Killarney, Ontario, red maples at the shore, while a hiker walks out from a small red tent on the rock to look at the view. "
                       "#ontario #autumn #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

# the series' ramps (from the opener, algonquin_canoe_maples.py), those this picture uses: shadow .. light, 11 steps (0-10)
pk.register_ramps({
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), haze (9-10)
    'on_day': pk.make_ramp(['#163A98', '#2858BA', '#4A84D4', '#88B4E6', '#C6DEF2', '#F4F2EA']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'on_haze': pk.make_ramp(['#2A3468', '#4A5486', '#76739C', '#A496AE', '#CCBCC6', '#EEE4E6']),
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    # gold maple, birch and aspen gold: olive shade (0-2), ochre (3-4), gold (5-6), lemon lit (7-10)
    'on_gold': pk.make_ramp(['#382A28', '#785424', '#BC8A1C', '#ECBC2A', '#FFE07A', '#FFF6D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'on_spruce': pk.make_ramp(['#08121E', '#0E2430', '#1A3C40', '#2C5A4E', '#5A8670', '#A8C8A8']),
    # cedar and white pine, greener: (0-2) shade, (3-5) green, (6-10) lit
    'on_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # white quartzite (Killarney): blue shade (0-3), pale grey (4-6), white (7-10); here for the cracks and undersides
    'on_quartzite': pk.make_ramp(['#383C5A', '#747A98', '#AEB4CA', '#DCE0EA', '#F4F4F6', '#FFFFFF']),
    # red cloth, red paint
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # yellow cloth
    'on_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair, bark
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # steel, black cloth
    'on_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
# this picture's own
pk.register_ramps({
    # Killarney's quartzite in sun, a little warmer than the opener's so that it reads as rock and not snow: lilac shade (0-2), warm grey (3-5), pale stone (6-8), sunlit white (9-10)
    'on_killarney_quartz': pk.make_ramp(['#3A3A54', '#6E6E86', '#A4A2B2', '#D2CCCC', '#EEE8E2', '#FFFCF6']),
    # the lake's deep sapphire: ink (0-2), sapphire (3-5), blue (6-7), shine (8-10)
    'on_killarney_sapphire': pk.make_ramp(['#08103A', '#0E2468', '#16409C', '#2A66C4', '#6E9EE0', '#CDE2F8']),
})
# the lowest step of each ramp behind the clock and date on which both text colours hold 4.55:1 (checked below)
SAFE = {'on_day': 4.8, 'on_killarney_quartz': 3.4, 'on_haze': 5.6}
FINE = ('on_day', 'on_haze', 'on_killarney_sapphire')      # laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light and mirrors follow each material's own ramp. A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky(T, stops, ramp='on_day'):
    """The sky from (row, step) stops, in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_hills(T, ridges, foot):
    """Far rounded hills in haze, each a skyline of (x, row) points and a step: the farthest palest; each ridge darkens a little toward its foot."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        T.put(on, 'on_haze', whole(step - 0.08 * (YY - top), 4))


# ---- the quartzite ridges

def stepped(line, seed, run=(3, 6), jog=0.4):
    """A skyline per column held level in short runs of columns, so that it climbs and falls in small steps along its smooth overall curve (a smooth white arc alone reads as snow or cloud)."""
    out = np.empty(N)
    x, k = 0, 0
    while x < N:
        n = run[0] + int((run[1] - run[0] + 1) * _hash(float(k), 2.0, seed))
        seg = slice(x, min(N, x + n))
        out[seg] = np.round(np.mean(line[seg]) + jog * (_hash(float(k), 3.0, seed) - 0.5))
        x += n
        k += 1
    return out


def ridge(T, crest, foot, seed, light=6.6, clumps=()):
    """A long rounded ridge of bare white quartzite from a crest of (x, row) points down to row `foot`, laid as one large lit mass: the skyline steps a little along a smooth curve; the rock is
    lit white where it faces the sun on the right and over its shoulders, and turns grey blue on the left flanks and toward the foot, in soft bands. A few long ledges show in broken lengths (a lit
    row over a grey-blue row) and a few upright cracks; pine wood stands only in small clumps in the hollows and along the foot, each (column, row, half width, rows). Returns the ridge's mask and
    its crest per column."""
    top = stepped(curve(crest, XX[0]), seed)
    on = (YY >= top[None, :]) & (YY <= foot)
    d = YY - top[None, :]
    smooth = curve(crest, XX[0])
    face = np.convolve(np.gradient(smooth), np.ones(9) / 9, mode='same')
    q = np.clip(d / np.maximum(foot - top[None, :], 1), 0, 1)             # 0 at the crest, 1 at the foot
    tone = light + 0.8 + np.clip(2.4 * face, -2.4, 1.0)[None, :] - 2.6 * q ** 1.4
    tone = np.where(d < 1, light + 2.0 + np.clip(face, -0.6, 0)[None, :], tone)
    # a few long ledges, each a lit row over a grey-blue row, only in broken lengths
    u = (YY - 0.10 * XX - top[None, :] * 0.3) / 5.5
    bed = u - np.floor(u)
    brk = vn(XX / 5.0, np.floor(u) * 7.0, 1.0, seed + 8)
    edge = (d >= 2) & (brk > 0.58)
    lip, under = edge & (bed < 0.18), edge & (bed >= 0.18) & (bed < 0.36)
    T.put(on, 'on_killarney_quartz', whole(np.clip(np.where(lip, tone + 1.0, tone), 1.0, 9.6), 2))
    T.put(on & under, 'on_quartzite', whole(np.clip(tone - 4.2, 0.8, 2.8), 2))
    crack = on & (d >= 3) & (_hash(XX, np.floor(u), seed + 7) < 0.05) & (bed > 0.4)
    T.put(crack, 'on_quartzite', 1.4)
    for x, y, a, b in clumps:                                                   # the clumps of pine wood: a low mound of crowns, its top broken in pairs of columns, standing in a hollow
        t = np.clip((XX[0] - x) / a, -1, 1)
        ht = b * np.sqrt(1 - t ** 2) * (1 - 0.25 * t) + (_hash(np.floor(XX[0] / 2.0), float(y), seed + 11) > 0.6) * (np.abs(t) < 0.7)   # low crowns in pairs, leaning east
        here = on & (np.abs(XX - x) <= a) & (YY >= np.round(y - ht)[None, :]) & (YY <= y + 1)
        n = vn(XX, YY, 1.6, seed + 3 + x)
        lit = (XX - x) > -0.2 * a
        T.put(here, 'on_pine', whole(np.where(lit, 3.6, 2.2) + 0.6 * (n - 0.5), 2))
    return on, top


# the dark spruce on the point, upright with its boughs on both sides
SPRUCE = {
    'tall': ['..k...',
             '.kkK..',
             'kkkKK.',
             '..kkKK',
             '.kkkK.',
             '...t..',
             '...t..'],
    'small': ['.k..',
              'kkK.',
              '.kKK',
              'kkK.',
              '..t.'],
}
SPRUCE_INK = dict(k=('on_spruce', 1.8), K=('on_spruce', 3.6), t=('on_fur', 1.6))


def scrub(T, spots, top, seed=31):
    """Low pine scrub hugging the rock in dips of the crest, each (column, half width, rows): an irregular rounded dark-green mass with a ragged top and no stem, its bottom sunk a row into the
    rock, lit on the west and darker on its lee side to the east."""
    for x, a, h in spots:
        cols = np.arange(max(0, int(x - a)), min(N, int(x + a) + 1))
        base = top[cols].max()                                                  # the dip's floor
        for c in cols:
            t = (c - x) / a
            ht = h * np.sqrt(max(0.0, 1 - t * t)) * (1 + 0.15 * t) + 1.2 * (_hash(float(c), 1.0, seed + x) - 0.5)
            y0 = int(round(base - ht)) + 1
            for y in range(y0, int(top[c]) + 2):
                lee = t > 0.15 or y > base
                T.dot(c, y, 'on_pine', whole((2.0 if lee else 3.4) + 0.6 * (_hash(float(c), float(y), seed) - 0.5), 2))


# ---- maples

CROWN = ('on_scarlet', 'on_ember', 'on_gold')


def crowns(T, spots, seed=11):
    """Maple crowns as domes a little wider than tall (column, row, radius, kind), each lit at its upper right and shaded at its lower left, with a knobbed edge; laid in order, the later over the
    earlier."""
    for i, (cx, cy, r, kind) in enumerate(spots):
        u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        here = d < 1
        lit = np.hypot(u - 0.45, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2) + 0.4 * (_hash(cx, cy, seed + i) - 0.5)
        T.put(here, CROWN[kind], whole(tone - (0.6 if kind == 2 else 0.0), 2))


def shore_band(T, top, foot, seed=13):
    """The maples along the far shore at the ridges' foot, 1-2 rows from row `top` (a per-column array) to `foot`: short runs of a few columns, scarlet or orange, with dark spruce between them
    about half the way."""
    x, k = 0, 0
    while x < N:
        n = 2 + int(4 * _hash(float(k), 1.0, seed))
        h = _hash(float(k), 2.0, seed)
        cols = (XX >= x) & (XX < x + n)
        on = cols & (YY >= top[None, :]) & (YY <= foot)
        lit = (XX + YY) % 3 == 0
        if h < 0.5:
            T.put(on, 'on_spruce', np.where(lit, 3.4, 2.0))
        else:
            T.put(on, CROWN[0] if h < 0.8 else CROWN[1], np.where(lit, 6.2, 4.6))
        x += n
        k += 1


def point(T, top, foot, maples, pine, seed=21):
    """A low point of quartzite coming out from the left into the lake, two or three maples of unlike size on their trunks and a dark spruce among them: a lit stepped top, a grey-blue face down to a dark wet waterline. maples: crowns as in
    `crowns`, with trunks from each crown down to the rock; pine: (column, size)."""
    line = stepped(curve(top, XX[0]), seed, run=(3, 5))
    tip = max(p[0] for p in top)
    on = (YY >= line[None, :]) & (YY <= foot) & (XX <= tip)
    d = YY - line[None, :]
    T.put(on, 'on_killarney_quartz', whole(np.where(d < 1, 7.6, np.where(d < 2, 5.0, 3.4 - 0.5 * (d - 2))), 2))
    T.put(on & (YY == foot), 'on_quartzite', 0.8)
    x, size = pine
    T.sprite(SPRUCE[size], x, int(line[x + 2]) - 1, SPRUCE_INK)
    for cx, cy, r, kind in maples:
        x = int(round(cx))
        base = int(line[min(N - 1, max(0, x))])
        for y in range(int(cy), base):
            T.dot(x, y, 'on_fur', 1.4)
    crowns(T, maples, seed)
    return on, line


# ---- the lake

def lake(T, top, stops):
    """The lake from the far shore down: deep sapphire, (row, step) stops, a little paler toward the far shore."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    on = YY >= top
    T.put(on, 'on_killarney_sapphire', whole(s, 4))
    return on


def mirror(T, shore, band=12, seed=41):
    """The still water's mirror, only in a band `band` rows deep under each shore: the hills, the maples and the sky turned over, laid on the lake's own sapphire by their brightness (so the
    white rock comes back as pale blue and the woods and maples as deep blue), in level bands broken in ragged lengths, each row slid a column or two on the swell, fading into the open lake
    below. shore: the shore row per column."""
    im = np.zeros((N, N, 3))
    T.lay(im)
    g = im @ np.array([0.299, 0.587, 0.114])
    lake_i = T.index('on_killarney_sapphire')
    base = T.step.copy()
    for x in range(N):
        s = int(shore[x])
        for y in range(s + 1, min(N, s + 1 + band)):
            ys = int(round(s - (y - s - 1) * 1.6))                          # seen from high up, the mirror is squashed
            if ys < 0 or T.name[y, x] != lake_i:
                continue
            far = (y - s) / float(band)
            xs = int(np.clip(x + np.round(2.6 * (_hash(float(y), 0.0, seed + 1) - 0.5)), 0, N - 1))
            if vn(x / 7.0 + 0.4 * y, y / 1.2, 1.0, seed) > 0.80 - 0.35 * far:
                continue
            m = 2.4 + 4.6 * g[ys, xs] / 255.0
            T.step[y, x] = whole(base[y, x] + (m - base[y, x]) * (1 - 0.8 * far), 4)


def ripples(T, rows, seed=47):
    """A few long thin pale lines on the open water, each (row, x0, x1), level and still."""
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if _hash(float(x), float(y), seed) > 0.2 and T.name[y, x] == T.index('on_killarney_sapphire'):
                T.dot(x, y, 'on_killarney_sapphire', 6.6)


# ---- our ledge, the tent and the hiker

def ledge(T, slabs, cracks, seed=61):
    """Our own ledge at the lower right: two or three broad glaciated slabs of quartzite, smooth and tilted, each from its upper edge (x, row) points down to the next one's; a rounded lit lip along
    each upper edge, then the slab's face shading softly away from it, the nearer slabs a step darker; a grey-blue shadow under each lip of the slab above; one or two long fractures, each a line of
    (x, row) points. Returns the mask of the first slab's surface."""
    lines = [curve(pts, XX[0]) for pts, _ in slabs] + [np.full(N, 99.0)]
    left = [min(p[0] for p in pts) for pts, _ in slabs]
    first = None
    for i, (pts, light) in enumerate(slabs):
        top, nxt = lines[i], lines[i + 1]
        on = (YY >= np.round(top)[None, :]) & (YY < np.round(nxt)[None, :]) & (XX >= left[i])
        d = YY - top[None, :]
        tone = np.where(d < 1, light + 1.8, np.where(d < 2, light + 0.8, light - 0.10 * d + 0.4 * (vn(XX / 4.0, YY / 2.0, 1.0, seed + i) - 0.5)))
        T.put(on, 'on_killarney_quartz', whole(tone, 2))
        if i > 0:
            T.put(on & (d >= 0) & (YY == np.round(top)[None, :]) & (XX < left[i - 1]), 'on_killarney_quartz', light + 1.6)
        if i + 1 < len(slabs):
            T.put(on & (YY == np.round(nxt)[None, :] - 1), 'on_quartzite', 2.0)
        if first is None:
            first = on
    for pts in cracks:
        line = curve(pts, XX[0])
        a, b = min(p[0] for p in pts), max(p[0] for p in pts)
        T.put((XX >= a) & (XX <= b) & (YY == np.round(line)[None, :]) & (T.name == T.index('on_killarney_quartz')), 'on_quartzite', 1.8)
    return first


# a small plain red dome tent, side on, its door to the left: R red, L lit at the upper right, r shade, d the door, s its shadow on the rock
TENT = ['....rRRL....',
        '..rRRRRRLL..',
        '.rRdRRRRRLL.',
        'rRddRRRRRRLr',
        'rdddRRRRRRRr',
        'rdddrrrrrrrr']
TENT_INK = dict(R=('on_red', 5.4), L=('on_red', 7.2), r=('on_red', 3.4), d=('on_red', 1.4))
# the hiker, 7 rows, facing left: h hair, e the soft eye, s skin, c the lit cheek, n neck, j jacket (yellow), J its shade, a sleeve two rows thick, p trousers; two steps
HIKER = [['.hh.',
          'esch',
          '.nn.',
          'ajjJ',
          'ajjJ',
          '.pp.',
          '.p.p'],
         ['.hh.',
          'esch',
          '.nn.',
          'ajjJ',
          'ajjJ',
          '.pp.',
          '.pp.']]
HIKER_INK = dict(h=('on_fur', 1.4), e=('on_fur', 2.0), s=('on_skin', 5.6), c=('on_skin', 7.0), n=('on_skin', 4.6), j=('on_yellow', 6.0), J=('on_yellow', 4.0), a=('on_yellow', 4.8),
                 p=('on_steel', 2.4))


def hiker_at(p, home, edge):
    """Where the hiker is at pose p and which way they face: by the tent at first, walking down to the ledge's edge (two thirds of a column a pose), looking out, then back."""
    out_, look, back = range(4, 13), range(13, 19), range(19, 28)
    span = home - edge
    if p in out_:
        x = home - span * (p - 4 + 1) / len(out_)
        return int(round(x)), False, (p % 2)
    if p in look:
        return edge, False, 1
    if p in back:
        x = edge + span * (p - 19 + 1) / len(back)
        return int(round(x)), True, (p % 2)
    return home, (p >= 28), 1


# ---- the cloud's shadow

def shadow(p, seed=71):
    """A cloud's shadow at pose p, 0..1: a soft ragged patch about 20 columns wide drifting right two columns a pose, 64 a loop (so it leaves the right edge as it comes in at the left)."""
    x = (XX - 2 * p + 12) % 64.0 - 32.0
    edge = 10.0 + 3.0 * (vn(YY / 2.0, 0 * YY, 1.0, seed) - 0.5)
    return np.clip((edge - np.abs(x)) / 4.0, 0, 1)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (20, 7.6)],
        far=[([(0, 17), (12, 15), (26, 16), (40, 14), (52, 15), (64, 13)], 7.0)],
        ridge_a=dict(crest=[(-2, 13), (6, 11), (14, 11.5), (22, 14), (30, 17)], foot=25, seed=5, light=5.6, clumps=((3, 23, 4, 2.5), (16, 22, 3, 2))),
        ridge_b=dict(crest=[(12, 25), (20, 17), (28, 10.5), (36, 7), (44, 5.5), (52, 6), (60, 8), (66, 10)], foot=25, seed=9, light=6.6,
                     clumps=((22, 22, 3, 2.5), (33, 23, 4, 2), (58, 22, 4, 2.5))),
        scrub=((38, 2.5, 3.5), (54, 2.5, 3.0)),
        shore=(24, 25), lake=[(26, 5.6), (34, 4.8), (48, 4.4), (64, 4.0)],
        point=dict(top=[(0, 34), (8, 35), (16, 36), (22, 37.5)], foot=39,
                   maples=((5, 28.5, 3.4, 0), (10.5, 30, 2.4, 1)), pine=(13, 'tall')),
        ripples=((42, 30, 54), (46, 4, 20), (50, 20, 40)),
        slabs=(([(16, 64), (20, 57), (26, 53), (36, 51), (50, 49.5), (64, 47)], 6.2), ([(12, 70), (24, 62), (40, 59), (64, 56)], 4.6)),
        cracks=([(44, 54), (52, 55.5), (64, 55)], [(28, 63), (40, 61.5), (54, 62)]),
        tent=(38, 54), home=31, edge=26,
    ),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        far=[([(0, 27), (8, 26), (20, 30), (40, 29), (56, 28), (64, 24)], 6.8)],
        ridge_a=dict(crest=[(-2, 17), (5, 19), (9, 28), (16, 29), (26, 31), (36, 33.5)], foot=35, seed=5, light=5.6, clumps=((2, 32, 3, 2.5), (14, 33, 3, 1.5))),
        ridge_b=dict(crest=[(20, 35), (26, 30), (34, 28.5), (46, 28), (53, 28), (58, 21), (66, 16)], foot=35, seed=9, light=6.6, clumps=((30, 33, 3, 1.5), (60, 31, 3, 3))),
        scrub=((40, 2.5, 3.0), (56, 2.0, 3.0)),
        shore=(34, 35), lake=[(36, 5.4), (44, 4.6), (56, 4.2), (64, 4.0)],
        point=dict(top=[(0, 44), (8, 44.5), (16, 45.5), (20, 46.5)], foot=47,
                   maples=((5, 39, 2.8, 0), (9.5, 40.5, 2.0, 1)), pine=(12, 'small')),
        ripples=((50, 24, 44), (54, 2, 16)),
        slabs=(([(18, 64), (22, 59), (28, 56), (38, 54.5), (52, 53.5), (64, 51.5)], 6.2), ([(14, 70), (26, 64), (42, 62), (64, 59.5)], 4.6)),
        cracks=([(46, 57), (54, 58), (64, 57.5)],),
        tent=(40, 57), home=33, edge=28,
    ),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
_STILL = {}


def still(art):
    """The still picture and the mask of the hills, which the cloud's shadow dims."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], P['shore'][1])
        a_on, a_top = ridge(T, **P['ridge_a'])
        b_on, b_top = ridge(T, **P['ridge_b'])
        scrub(T, P['scrub'], b_top)
        top = np.minimum(np.where(a_on.any(0), a_top, 99), np.where(b_on.any(0), b_top, 99))
        band_top = np.maximum(P['shore'][0] + np.round(1.2 * vn(XX[0], 0 * XX[0], 4.0, 15)), top + 2)
        shore_band(T, band_top, P['shore'][1])
        lake(T, P['shore'][1] + 1, P['lake'])
        shore = np.full(N, float(P['shore'][1]))
        pt_on, pt_line = point(T, **P['point'])
        tip = max(q[0] for q in P['point']['top'])
        shore[:tip + 1] = P['point']['foot']
        mirror(T, shore)
        ripples(T, P['ripples'])
        ledge(T, P['slabs'], P['cracks'])
        tx, tf = P['tent']
        T.sprite(TENT, tx, tf, TENT_INK)
        for i in range(len(TENT[0]) + 1):
            T.dot(tx + i, tf + 1, 'on_killarney_quartz', 3.0)              # the tent's shadow on the rock
        uncross(T)
        hills = (a_on | b_on) & (YY <= P['shore'][1]) & ~(T.name == T.index('on_day'))
        _STILL[art] = (T, hills)
    return _STILL[art]


def scene(art, p):
    P = PLAN[art]
    T0, hills = still(art)
    T = T0.copy()
    sh = np.round(shadow(p) * 2) / 2                                          # three levels: none, half, whole
    T.step = np.where(hills & (T.step >= 0), np.clip(T.step - 2.2 * sh, 0.4, 10), T.step)
    x, flip, step = hiker_at(p, P['home'], P['edge'])
    foot = P['tent'][1] + int(round(0.15 * (P['tent'][0] - x)))          # on the slab's surface, a little lower toward its edge
    T.sprite(HIKER[step], x, foot, HIKER_INK, flip=flip)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:                                                       # the clock's space holds frame 0's pixels in every pose
            for p in poses:
                poses[p][CALM] = poses[0][CALM]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'white hills')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE.items() for i in range(round(v * 10), 101)) >= 4.55
    skies = {'killarney morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
