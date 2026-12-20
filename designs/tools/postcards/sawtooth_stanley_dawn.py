"""sawtooth-stanley-dawn: jagged Sawtooth peaks turn pink above a frosty meadow at Stanley, a log cabin's chimney smoking, horses by a rail fence; the opener of the Idaho series on a 64x64 LED panel.

The picture. A September dawn in the Stanley basin. The Sawtooths stand in a long row across the west: many narrow granite summits, notched like a saw, with snow lying in their gullies and dark lodgepole forest at
their feet. The sun is not yet over the hills behind us: the summits have caught pink first light while the broad flat valley is still in blue shadow. The meadow is white with frost, pale blue in the shade, and a
creek winds through it, holding a few rose glints of the peaks. On the left a small log cabin with a frosted roof and one lit window sends up a thread of smoke from its stone chimney. In front a level two-rail fence runs across the
meadow, and three horses stand by it at unlike depths: a dark grey near us, a chestnut close beside it with its head high, and a bay apart, just behind the fence.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0 has the peaks at their pinkest, lit down to the forest; the light draws back up toward the summits and slides slowly down again, the light that has lain longest warming toward peach. The smoke
climbs and drifts. The grey horse lowers its head to graze and lifts it again; the bay flicks its tail; the chestnut's breath shows twice in the cold.

The face. The highest spires stand in the side columns and the range dips under the date between them; the chimney is in the left column, so its smoke climbs there. Nothing at x 10-54 above row 28 changes: the rock
there keeps its first light.

Scale (a person is 1.7 m). The eye is 4 m above the valley floor (on the bench by the road); a point lies 4 x (its px a metre) rows below the horizon. Art, horizon row 35: the cabin at 2 px a metre, its foot 8 rows
down, 9 m long and 5 m to the ridge (18 x 10 px, chimney 11 px); the fence at 3.5 px a metre, foot 14 rows down, 1.3 m (rails 2 and 4 rows above its foot, posts 2 px wide and 8 px, 2.3 m, apart); three horses at
three depths, 1.55 m at the withers and 2.4 m long: the grey nearest at 5.2 px a metre, feet 21 rows down (8 px at the withers, 13 px of body); the chestnut close beside it at 4.5, feet 18 rows down, side on, head
high (7 px at the withers, 11 px of body); the bay apart, just behind the fence at 3.3, feet 13 rows down (5 px at the withers), two posts in front of it. A person by the chestnut would be 8 px. The face keeps the same sizes with the horizon at row 40.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep lake blue and a date in huckleberry, dark on pale. Dusk and night: TEXT_LIGHT, a clock in frost cream and a date in aspen gold, light on dark. SAFE gives the lowest step of each
ramp that may lie behind the dark pair, SAFE_LIGHT the highest behind the light pair, None where no step may; both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from behind us and a little to the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); uncross (breaks small plus shapes, for still parts only); inks (a sprite's legend);
- sky, along, curve, vn, ease, whole, colours, beat;
- Range (a row of saw-toothed granite spires with gullies and snow, kept as shade and the sun's steps, so first light slides down along one ramp: spires, ledges, at), woods (a lodgepole forest foot);
- frost (a frosted meadow), creek (a winding creek), cabin (a log cabin with a stone chimney and one lit window), smoke (a chimney's column, laid with veil), fence (a level two-rail fence, no crosses), horse (bay, grey,
  chestnut: near side on, grazing with the neck down to the frost, tail flick; head high and alert; far, behind the fence), breath;
- tested in still scenes only: cumulus, stars, moon, aspens, willows (reads as small boats over water: draw them anew), person."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sawtooth-stanley-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Sawtooth Morning", "category": "nature",
        "description": "First light turns the jagged Sawtooth peaks pink above a frosty meadow at Stanley, Idaho, while a log cabin's chimney smokes and three horses stand by a rail fence. "
                       "#idaho #mountains #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in huckleberry
TEXT = ('#0A1E4C', '#4E1248')
# the series' light pair, for dusk and night: a clock in frost cream and a date in aspen gold
TEXT_LIGHT = ('#FFF8EC', '#FFD266')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'id_dawn': 4.8, 'id_day': 4.9, 'id_golden': 2.7, 'id_dusk': 7.4, 'id_night': 8.0, 'id_alpenglow': 5.8, 'id_granite': 5.4, 'id_snow': 3.8, 'id_lodgepole': 8.2, 'id_frost': 4.3, 'id_grass': 4.4,
    'id_aspen': 3.9, 'id_sage': 4.8, 'id_rabbitbrush': 3.6, 'id_basalt': 8.5, 'id_loam': 8.5, 'id_willow': 6.9, 'id_river': 6.4, 'id_turquoise': 5.2, 'id_log': 7.2, 'id_stone': 6.3, 'id_steel': 7.3,
    'id_red': 7.0, 'id_white': 1.6, 'id_lamp': 5.1, 'id_smoke': 4.3, 'id_fur': 7.3, 'id_wool': 4.6, 'id_denim': 5.5, 'id_teal': 4.0, 'id_yellow': 2.9, 'id_orange': 4.6, 'id_plum': 5.7, 'id_skin': 5.4}
SAFE_LIGHT = {
    'id_dawn': 2.1, 'id_day': 1.8, 'id_golden': None, 'id_dusk': 4.8, 'id_night': 6.2, 'id_alpenglow': 2.7, 'id_granite': 2.9, 'id_snow': 1.5, 'id_lodgepole': 6.0, 'id_frost': 1.8, 'id_grass': 2.0,
    'id_aspen': 1.8, 'id_sage': 2.2, 'id_rabbitbrush': 1.4, 'id_basalt': 6.4, 'id_loam': 6.1, 'id_willow': 4.3, 'id_river': 3.9, 'id_turquoise': 2.7, 'id_log': 4.6, 'id_stone': 3.5, 'id_steel': 5.3,
    'id_red': 3.7, 'id_white': None, 'id_lamp': 3.3, 'id_smoke': 2.0, 'id_fur': 5.0, 'id_wool': 2.3, 'id_denim': 3.1, 'id_teal': 1.7, 'id_yellow': 0.9, 'id_orange': 2.2, 'id_plum': 3.4, 'id_skin': 3.1}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies
    # mountain dawn: night blue (0-1), clear blue (2-3), blue (4-5), lilac (6-7), rose (8-9), peach (10)
    'id_dawn': pk.make_ramp(['#1A2C74', '#2C56AA', '#5A86CC', '#A0AADA', '#E8B0C8', '#FFDCC2']),
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # golden hour: blue (0-1), periwinkle (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'id_golden': pk.make_ramp(['#3E5CB0', '#7C88C8', '#C89AB8', '#FFB884', '#FFD27A', '#FFF0C0']),
    # dusk to blue hour: night blue (0-1), indigo (2-3), violet (4-5), mauve (6-7), coral rose (8-9), peach (10)
    'id_dusk': pk.make_ramp(['#0E1446', '#2A2A78', '#5C3C92', '#A0589A', '#E88A92', '#FFC8A8']),
    # starry night: ink (0-1), deep blue (2-3), night blue (4-5), blue (6-7), silver (8-9), star cream (10)
    'id_night': pk.make_ramp(['#04081E', '#0A1640', '#16306A', '#2E5494', '#7894C8', '#F2F2E0']),
    # ---- mountains
    # granite in first light, one ramp from blue shade through mauve and rose to peach: shade (1-3.5), mauve (4-5), rose (6-7), pink (7.5-8.5), peach (9-10)
    'id_alpenglow': pk.make_ramp(['#1A1E4E', '#424A84', '#86709E', '#D87C98', '#FFAEA4', '#FFEAD6']),
    # granite by day: ink (0-1), slate (2-3), grey (4-5), pale grey (6-7), warm pale (8-9), sunlit (10)
    'id_granite': pk.make_ramp(['#22243A', '#45485E', '#727488', '#A2A2B0', '#D0CCCA', '#F6F2EA']),
    # snow: blue shade (0-3), lilac (4-6), rose white (7-8), white (9-10)
    'id_snow': pk.make_ramp(['#28326C', '#5664A4', '#8C98CA', '#C6C6E4', '#F6D6DC', '#FFF6EE']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # ---- the land
    # frost on a meadow: blue shade (0-1), blue grey (2-3), steel blue (4-5), frost blue (6-7), white frost (8-9), sunlit (10)
    'id_frost': pk.make_ramp(['#22325E', '#46608E', '#7890B8', '#A8BAD8', '#D8E0EE', '#FCFAF6']),
    # dry meadow grass and straw: teal shade (0-1), olive (2-3), khaki (4-5), straw (6-7), pale straw (8-9), pale (10)
    'id_grass': pk.make_ramp(['#283A34', '#4E6440', '#8A9050', '#C4B464', '#E8D898', '#FFF6D4']),
    # aspen gold and green: shade (0-1), green (2-3), lime (4-5), gold (6-7), lemon (8-9), pale (10)
    'id_aspen': pk.make_ramp(['#2E3A28', '#4E6A30', '#8CA034', '#D8B830', '#FFDC5A', '#FFF4BC']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # rabbitbrush in flower: umber (0-1), olive gold (2-3), ochre (4-5), gold (6-7), butter (8-9), pale (10)
    'id_rabbitbrush': pk.make_ramp(['#3E3A2A', '#7A6A2A', '#BE9A26', '#EEC232', '#FFE070', '#FFF6C8']),
    # black basalt and cinder: ink (0-1), coal (2-3), charcoal (4-5), ash (6-7), pale ash (8-9), sheen (10)
    'id_basalt': pk.make_ramp(['#0C0C16', '#1E1E2C', '#363444', '#56525E', '#8A8288', '#CEC4BE']),
    # dark loam, turned soil: ink (0-1), dark brown (2-3), umber (4-5), brown (6-7), tan (8-9), dust (10)
    'id_loam': pk.make_ramp(['#140E14', '#2E2024', '#4C3632', '#725444', '#A08068', '#D8C0A4']),
    # willows in autumn, red stems: plum (0-1), wine (2-3), rust (4-5), orange (6-7), apricot (8-9), pale (10)
    'id_willow': pk.make_ramp(['#2A1428', '#5A2230', '#94382E', '#C8603A', '#ECA066', '#FFE0B8']),
    # ---- water
    # river and lake blue: deep (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'id_river': pk.make_ramp(['#0A1C48', '#183A76', '#2A60A0', '#5A8EC6', '#A2C4E2', '#EAF2F8']),
    # turquoise water: deep teal (0-1), teal (2-3), jade (4-5), turquoise (6-7), pale aqua (8-9), shine (10)
    'id_turquoise': pk.make_ramp(['#0A2E48', '#0E5466', '#16888A', '#3CB8AA', '#94E0CC', '#E6FAF0']),
    # ---- what people build
    # logs, weathered wood, posts and rails: ink (0-1), dark brown (2-3), brown (4-5), honey (6-7), pale wood (8-9), sunlit (10)
    'id_log': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    # fieldstone, chimneys, walls: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # red paint, a truck, a boat: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # warm lamplight, lit windows, torches: night violet (0-1), plum (2-3), brick rose (4-5), orange (6-7), honey (8-9), cream (10)
    'id_lamp': pk.make_ramp(['#1A1E58', '#5A2A66', '#B84E50', '#FF963E', '#FFD06C', '#FFF8D8']),
    # smoke, steam, breath and mist: blue violet (0-1), slate lilac (2-3), lilac grey (4-5), pearl (6-7), pale (8-9), white (10)
    'id_smoke': pk.make_ramp(['#2A2E5A', '#545A86', '#8A8CAE', '#B8B6CC', '#E0DAE2', '#FFF8F2']),
    # ---- cloth, people and animals
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # wool, grey and white coats: slate (0-1), grey violet (2-3), grey (4-5), silver (6-7), pale (8-9), cream (10)
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # yellow cloth, helmets: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # orange cloth, life jackets: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'id_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
FINE = ('id_dawn', 'id_day', 'id_golden', 'id_dusk', 'id_night', 'id_alpenglow', 'id_snow')      # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.45, 0.0)                    # toward the sun on the panel (right, down): behind us and a little to the left, so faces turned left take more light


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

    def over(self, other):
        """Lay another painting over this one where it has paint."""
        on = other.step >= 0
        for i, name in enumerate(other.names):
            here = on & (other.name == i)
            self.step[here] = other.step[here]
            self.name[here] = self.index(name)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- sky

def sky(T, stops, glow=None, ramp='id_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the Sawtooths

class Range:
    """A row of saw-toothed granite spires, kept as a painting in their blue shade (T) and the steps the sun adds at each pixel (sun), so that first light slides down them along one ramp and never greys.

    spires(): each spire is (column of its summit, its row, rows it falls a column to the left, to the right). The skyline is the lowest of their cones, roughened a pixel; each pixel belongs to the spire whose cone
    is lowest a little up the slope from it, so the gullies between spires run down and fan out; each spire has a lit face left of its ridge and a shaded one right of it, broken into leaning slabs. Snow lies in the
    gullies below each notch, in broken pieces, and on a few tilted ledges."""

    def __init__(self):
        self.T, self.sun = Tones(), np.zeros((N, N))
        self.top = np.full(N, float(N))

    def spires(self, peaks, foot, lit=(3.4, 4.2), shade=(1.6, 2.0), slant=0.35, snow=(3, 9), seed=1, ramp='id_alpenglow', white='id_snow'):
        P = sorted(peaks)
        cols = np.arange(N, dtype=float)

        def cone(i, x):
            cx, ty, sl, sr = P[i]
            return ty + np.where(x < cx, (cx - x) * sl, (x - cx) * sr)
        line = np.min([cone(i, cols) for i in range(len(P))], axis=0)
        line = line + np.round(1.2 * (_hash(cols, 3.0, seed) - 0.5) * (_hash(cols, 4.0, seed) > 0.5))
        self.top = np.minimum(self.top, line)
        on = (YY >= line[None, :]) & (YY <= foot)
        # the notch between each pair of neighbours, and the gully that falls from it, leaning down to the right
        notches = []
        for i in range(len(P) - 1):
            (c0, t0, _, r0), (c1, t1, l1, _) = P[i], P[i + 1]
            xn = (t1 - t0 + c1 * l1 + c0 * r0) / (r0 + l1)
            notches.append((xn, t0 + (xn - c0) * r0))
        own = np.zeros((N, N), int)
        for k, (xn, yn) in enumerate(notches):
            wob = 0.8 * (vn(0 * XX + k * 7, YY, 3.0, seed + 5) - 0.5)
            own += XX > xn + slant * np.clip(YY - yn, 0, None) + wob
        cx = np.array([q[0] for q in P])[own]
        ty = np.array([q[1] for q in P])[own]
        ridge = cx + 0.16 * (YY - ty) + 0.6 * (vn(0 * XX + own, YY, 3.0, seed) - 0.5)
        left = XX <= ridge
        lean = np.where(_hash(own, 1, seed) > 0.4, 0.8, -0.6)
        slab = np.floor((YY + lean * XX + 20 * _hash(own, 2, seed) + 64) / (3 + np.floor(3 * _hash(own, 0, seed))))
        grain = _hash(own * 7 + left, slab, seed + 3) - 0.5
        tone = np.where(left, lit[0], shade[0]) + 0.9 * grain + 0.5 * np.clip((YY - foot + 8) / 8, 0, 1)
        sun = np.where(left, lit[1], shade[1]) * (1 + 0.25 * grain)
        self.T.put(on, ramp, whole(tone, 2))
        self.sun[on] = sun[on]
        # each gully: a dark crease from its notch, snow beside it on the lit side in a broken couloir
        for k, (xn, yn) in enumerate(notches):
            deep = 6 + int(8 * _hash(float(k), 9.0, seed))
            long = snow[0] + int((snow[1] - snow[0]) * _hash(float(k), 10.0, seed))
            for j in range(1, deep + 1):
                y = int(round(yn)) + j
                x = int(round(xn + slant * j + 0.8 * (vn(float(k * 7), float(y), 3.0, seed + 5) - 0.5)))
                if not (0 <= y <= foot - 3):
                    continue
                if 0 <= x < N and on[y, x]:
                    self.T.dot(x, y, ramp, 0.8)
                    self.sun[y, x] = 0.6
                gap_row = _hash(float(k), float(j), seed + 11) < 0.22
                if 2 <= j <= long + 1 and not gap_row:
                    for dx in range(1, 2 + (j < long - 1 and _hash(float(k), float(j), seed + 12) > 0.5)):
                        if 0 <= x + dx < N and on[y, x + dx]:
                            self.T.dot(x + dx, y, white, 5.0 - 0.12 * j)
                            self.sun[y, x + dx] = 3.2

    def ledges(self, lines, white='id_snow'):
        """Snow on tilted ledges: (column, row, length, rows it falls across), on the rock only."""
        for x, y, long, fall in lines:
            for q in range(long):
                X, Y = int(x + q), int(round(y + fall * q / max(1, long - 1)))
                if 0 <= X < N and 0 <= Y < N and self.T.step[Y, X] >= 0 and Y > self.top[X] + 1:
                    self.T.dot(X, Y, white, 5.2 - 0.6 * (q == long - 1))
                    self.sun[Y, X] = 3.4

    def at(self, edge, soft=4.0, warm=0.5, keep=None, keep_edge=None):
        """The painting with first light down to the row `edge` (wandering a little), its lower edge `soft` rows deep; light that has lain longer warms by up to `warm` steps more (pink toward peach); below the
        edge the blue shade. keep: a mask that shows the light as at the row `keep_edge` (the face's calm space)."""
        wander = 2.2 * (vn(XX, 0 * XX, 5.0, 5) - 0.5)

        def lift(e):
            e = e + wander
            return ease((e - YY) / soft + 0.5) * (1 + warm / 4.4 * np.clip((e - YY - soft) / 12, 0, 1))
        k = lift(edge)
        if keep is not None:
            k = np.where(keep, lift(keep_edge), k)
        out = Tones()
        out.over(self.T)
        out.step = np.where(out.step >= 0, np.clip(out.step + self.sun * k, 0, 9.6), -1)
        return out


def woods(T, foot, top, tips=(), dark=1.0, light=2.6, ramp='id_lodgepole', seed=2):
    """A lodgepole forest at the mountains' feet: a closed band from row `foot` up to a ragged rounded top along `top` (column, row) points, with a few narrow pointed tops (column, height above the band); lit a
    little along its upper edge, darkest at its foot. Never an even top: that is a black bar."""
    line = curve(top, XX) - 1.6 * vn(XX * 1.3, 0 * XX, 2.0, seed) + 0.8 * (_hash(XX, 1.0, seed) > 0.75)
    for x, h in tips:
        line = np.minimum(line, np.where(np.abs(XX - x) <= 0.5, curve(top, XX) - h, 99))
        line = np.minimum(line, np.where(np.abs(XX - x) <= 1.5, curve(top, XX) - h + 2, 99))
    on = (YY >= np.round(line)) & (YY <= foot)
    q = np.clip((YY - line) / 4.0, 0, 1)
    T.put(on, ramp, whole(light - (light - dark) * q + 0.6 * (vn(XX, YY, 1.4, seed + 3) - 0.5), 2))


# ---- the valley

def frost(T, top, far=6.4, near=4.6, seed=4):
    """A frosted meadow in shadow from the row `top` to the panel's foot: pale frost blue far off, darker toward us, with frosted grass in soft drifts that grow toward us; near tufts show darker blades with
    white tips. No even lumps: drifts of unlike size."""
    q = np.clip((YY - top) / (N - top), 0, 1)
    size = 1.0 + 3.0 * q
    n = vn(XX / size, (YY - top) / (0.5 * size), 1.0, seed)
    fine = vn(XX * 1.0, YY * 2.2, 1.0, seed + 1)
    s = far + (near - far) * q ** 0.8 + (0.5 * (n > 0.68) - 0.5 * (n < 0.22)) * np.clip(q * 3, 0.25, 1) + 0.5 * (fine > 0.7) * q
    T.put(YY >= top, 'id_frost', whole(s, 2))


def creek(T, pts, top, wide=0.30, step=2.8, glints=(), seed=6):
    """A winding creek through (column, row) points, its width growing with distance below the horizon `top`: deep blue with a darker near bank, a pale far lip, and a few still rose glints of the lit peaks."""
    P = along(pts, 40)
    w = 0.35 + wide * np.clip(P[:, 1] - top, 0, None) * 0.5
    on = np.zeros((N, N), bool)
    for (x, y), r in zip(P, w):
        on |= (np.abs(XX - x) <= r + 0.6) & (np.abs(YY - y) <= 0.5 + 0.3 * r * (y > top + 2))
    lip = ~on & np.roll(on, -1, axis=0)
    T.put(on, 'id_river', whole(step + 0.8 * (vn(XX, YY, 2.0, seed) - 0.5), 2))
    T.put(lip, 'id_frost', 7.6)
    for x, y, long in glints:
        for q in range(long):
            if on[y, x + q]:
                T.dot(x + q, y, 'id_dawn', 7.4)
    return on


def willows(T, clumps, light=0.0, seed=3):
    """Willow thickets in autumn: (column, foot row, width, height), each two or three overlapping round heads of unlike size with a ragged top, rust above and wine at the foot, a frosted rim on top."""
    for i, (x, foot, w, h) in enumerate(clumps):
        on = np.zeros((N, N), bool)
        for j, (dx, r) in enumerate(((-0.3, 0.55), (0.15, 0.7), (0.45, 0.45))):
            cx, rx, ry = x + dx * w, r * w / 2 + 0.4, r * h + 0.4
            on |= (((XX - cx) / rx) ** 2 + ((YY - foot) / ry) ** 2 < 1 + 0.5 * (vn(XX, YY, 1.0, seed + i + j) - 0.5)) & (YY <= foot)
        v = np.clip((foot - YY) / h, 0, 1)
        n = vn(XX, YY, 1.3, seed + i)
        s = 1.6 + 2.4 * v + 0.8 * (n > 0.6)
        T.put(on, 'id_willow', whole(s + light, 2))
        rim = on & ~np.roll(on, 1, axis=0)
        T.put(rim & (n > 0.4), 'id_frost', 7.0)


# the log cabin from three quarters, its chimney on the left: c chimney stone, C stone shade, b cap, f frost on the roof, F the frost's lit edge, e the eave's shadow, g, G wall logs, a log ends at the corner,
# p, P the gable's barge boards, L, l gable logs, w, W the lit window, d the door. 18 x 11 px.
CABIN = ['.cb...............',
         '.cC...............',
         '.cCFFFFFFFFFFP....',
         '.cfffffffffffpP...',
         'cCffffffffffpLLP..',
         'cCfffffffffplllllP',
         'cCeeeeeeeeeaLLLLLp',
         'cCgggwwggggallllll',
         'cCGGGWWGGGGaLLdLLL',
         'cCgggggggggalldlll',
         'cCGGGGGGGGGaLLdLLL']
CABIN_INKS = dict(c=('id_stone', 4.6), C=('id_stone', 2.8), b=('id_stone', 1.6), f=('id_snow', 5.6), F=('id_snow', 6.6), e=('id_log', 0.8), g=('id_log', 3.6), G=('id_log', 2.6), a=('id_log', 5.0),
                  p=('id_log', 1.6), P=('id_log', 3.0), L=('id_log', 4.2), l=('id_log', 3.0), w=('id_lamp', 8.6), W=('id_lamp', 7.0), d=('id_log', 1.0))


def cabin(T, x, foot, light=0.0):
    """The log cabin, its foot on row `foot`; the chimney's top is (x + 1, foot - 10)."""
    T.sprite(CABIN, x, foot, CABIN_INKS, light=light)


def smoke(path, p, wide=(0.8, 3.0), rise=0.5, wave=8.0, fade=0.95):
    """A chimney's smoke at pose p, as thickness 0..1 per pixel: one unbroken column along a hand-laid path of (column, row) points from the chimney's top, dense there, widening and thinning as it climbs; in
    the cold still air of a valley at dawn it rises a little and then lies level. A slow ripple of denser puffs travels up it, `rise` px a pose, a whole number of ripples a loop, so the loop has no seam."""
    P = along(path, 30)
    seg = np.hypot(*np.diff(P, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    u = s / s[-1]
    d = np.full((N, N), 99.0)
    at = np.zeros((N, N))
    for (x, y), q in zip(P, u):
        e = np.hypot(XX - x, YY - y)
        near = e < d
        d, at = np.where(near, e, d), np.where(near, q, at)
    w = wide[0] + (wide[1] - wide[0]) * at
    body = np.exp(-(d / w) ** 2) * (1 - fade * at ** 1.3)
    ripple = 0.88 + 0.12 * np.sin(2 * np.pi * (at * s[-1] - rise * p) / wave)
    return np.where(at < 0.999, body * ripple, 0)


def veil(im, thick, ramp='id_smoke', step=8.0, most=0.9, levels=5):
    """Lay smoke or mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers. Over dark forest it shows pearl, over
    pale sky it nearly vanishes, as smoke does."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


def fence(T, foot, posts, rails=(4, 2), x0=0, x1=N):
    """A level two-rail fence, its posts' feet on row `foot`: rails one row deep and level for their whole length, `rails` rows above the foot; posts 2 px wide (a lit left column, a shaded right one) from the top
    rail down, never above it, so no post and rail make a plus."""
    hi, lo = foot - rails[0], foot - rails[1]
    cols = (XX >= x0) & (XX < x1)
    T.put(cols & (YY == hi), 'id_log', 3.6)
    T.put(cols & (YY == lo), 'id_log', 2.8)
    for x in posts:
        T.put((XX == x) & (YY >= hi) & (YY <= foot), 'id_log', 4.4)
        T.put((XX == x + 1) & (YY >= hi) & (YY <= foot), 'id_log', 2.2)


# horses, each drawn for its own distance (px a metre) so that all stand at one true scale with the fence: l the back in sky light, m coat, d coat shade, k mane, tail and lower legs, n muzzle, t tail.
# Legs are near and far pairs side by side, 2 px wide, so a rail across them never makes a plus.
HORSE = {
    # near, 5.2 px a metre, side on facing right: 18 x 15, withers 8 rows above the feet, 13 px of body. Ears short (1 px), the face a long wedge from the poll down to the muzzle, a deep barrel,
    # a round rump with the tail hanging to the hocks, straight legs with dark lower legs and hooves.
    'near': ['..........m.......',
             '.........kmmm.....',
             '........kmmmmm....',
             '.......kmmmmmmm...',
             '......kmmmmmmmmm..',
             '.....kmmmmmddmmm..',
             '..lllkmmmm...mmn..',
             '.lmmmmmmmmm.......',
             'lmmmmmmmmmmm......',
             'lmmmmmmmmmmm......',
             'tmmmmmmmmmmm......',
             'tmdddmmmmmdd......',
             't.dm.....dm.......',
             '..kk.....kk.......',
             '..kk.....kk.......'],
    # grazing: the barrel and the rump stay high and level; only the neck goes down, 3 px thick with the mane along its top, the head at grass level
    'near graze': ['..................',
                   '..................',
                   '..................',
                   '..................',
                   '..................',
                   '..................',
                   '..lllllk..........',
                   '.lmmmmmmkk........',
                   'lmmmmmmmmmmk......',
                   'lmmmmmmmmmmmk.....',
                   'tmmmmmmmmmmmmk....',
                   'tmdddmmmmmdmmmmk..',
                   't.dm.....dm.mmmmk.',
                   '..kk.....kk..mmmmk',
                   '..kk.....kk...mmmn'],
    # 4.5 px a metre, side on facing right, head high and alert: 16 x 13, a full dark mane down the neck and a full tail
    'alert': ['...........m.m..',
              '..........kmmm..',
              '.........kkmmmm.',
              '........kkmm.mmn',
              '.......kkmmm..nn',
              '......kkmmmm....',
              '..lllkkmmmm.....',
              '.lmmmmmmmmmm....',
              'tmmmmmmmmmmm....',
              'ttmmmmmmmmmd....',
              'tmddmmmmmmdd....',
              't.dm....dm......',
              '..kk....kk......'],
    # far, 3.3 px a metre, just behind the fence: 12 x 9, withers 5 rows above the feet
    'far': ['.........kk.',
            '........kmmn',
            '.......kmm..',
            '.llllllkm...',
            'lmmmmmmmm...',
            'tmmmmmmmm...',
            't.dmmmmd....',
            '..dm..dm....',
            '..kk..kk....'],
    'far swish': ['.........kk.',
                  '........kmmn',
                  '.......kmm..',
                  't.lllllkm...',
                  'tlmmmmmmm...',
                  '.tmmmmmmm...',
                  '..dmmmmd....',
                  '..dm..dm....',
                  '..kk..kk....'],
}
# where each drawing's muzzle is: columns from its left edge, rows above its feet (facing right)
MUZZLE = {'near': (16, 8), 'near graze': (16, 0), 'alert': (15, 9), 'far': (11, 7)}
COATS = {'bay': dict(l=('id_fur', 5.0), m=('id_fur', 4.0), d=('id_fur', 2.6), k=('id_fur', 0.8), n=('id_fur', 1.6), t=('id_fur', 0.8)),
         'grey': dict(l=('id_wool', 5.4), m=('id_wool', 3.8), d=('id_wool', 2.4), k=('id_wool', 0.8), n=('id_wool', 1.4), t=('id_wool', 1.6)),
         'chestnut': dict(l=('id_fur', 6.6), m=('id_fur', 5.6), d=('id_fur', 4.0), k=('id_fur', 3.0), n=('id_fur', 2.6), t=('id_fur', 3.4))}


def horse(T, x, foot, coat, pose='near', flip=False, light=0.0):
    """A horse, feet on row `foot`, facing right (left if flip), in one of the drawings above."""
    T.sprite(HORSE[pose], x, foot, COATS[coat], flip=flip, light=light)


def breath(T, x, y, strength):
    """A horse's breath in the cold: a small soft puff at (x, y), 0 to 1, laid as smoke steps over what is behind it."""
    if strength <= 0:
        return
    thick = strength * np.exp(-((XX - x - strength) / 2.2) ** 2 - ((YY - y - 0.3 * (XX - x)) / 0.8) ** 2)
    for least, s in ((0.30, 5.6), (0.60, 6.8)):
        T.put(thick > least, 'id_smoke', s)


# ---- tested in still scenes only (p=0, no motion checked), for the series' other designs

def cumulus(T, lobes, base, light=0.0, ramp='id_snow', on=None, seed=3):
    """A cumulus of hand-laid lobes (column, row, radius across, radius up, step), each shaded round its own brow at the upper left with a knobbed edge, cut level on `base` with a flat shaded underside."""
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed) - 0.05 * np.sin(9 * turn + 2.9 * i)
        face = np.hypot(u + 0.42, v + 0.60)
        tone = np.select([face < 0.48, face < 0.82, face < 1.12, face < 1.42], [2.0, 1.0, -0.5, -2.0], -2.5)
        here = (d < 1) & (YY <= base)
        if on is not None:
            here &= on
        T.put(here, ramp, whole(np.clip(step + tone + light, 0.5, 9.6), 2))
        cloud |= here
    first = base - 2 - np.round(1.6 * vn(XX, 0 * XX, 6.0, seed + 12))
    shade_ = cloud & (YY >= first)
    T.put(shade_, ramp, np.where(YY == first, 4.0, 3.0) + light)


def stars(T, ramp='id_night', count=40, below=None, seed=9):
    """Single stars on a night sky, at least 2 px apart, two strengths; none below the row `below` or off the sky's own ramp."""
    here, put = T.name == T.index(ramp), []
    for i in range(count * 3):
        x, y = int(64 * _hash(float(i), 1.0, seed)), int(64 * _hash(float(i), 2.0, seed))
        if here[y, x] and (below is None or y < below) and all(abs(x - a) > 2 or abs(y - b) > 2 for a, b in put):
            put.append((x, y))
            T.dot(x, y, ramp, 8.0 + 1.4 * (i % 3 == 0))
        if len(put) >= count:
            break


def moon(T, x, y, r=4.4, ramp='id_night', halo=2.0, seed=5):
    """A full moon at (x, y): a cream disc on the night's own ramp, flat grey-blue seas to its upper left, and a halo lifting the sky round it. Give the radius a fraction, or the disc keeps a stray pixel."""
    d = np.hypot(XX - x, YY - y)
    sky_ = (T.name == T.index(ramp)) & (d >= r)
    T.step = np.where(sky_, np.clip(T.step + whole(halo * np.exp(-((d - r) / (1.4 * r)) ** 2), 4), 0, 9), T.step)
    sea = vn(XX - x + 9, YY - y + 9, 1.6, seed) > 0.60
    T.put(d < r, ramp, np.where(sea & (XX - x < 0.6 * r) & (YY - y < 0.4 * r), 8.4, 9.8))


def aspens(T, trunks, crown, light=0.0, seed=4):
    """A stand of aspens in autumn: white trunks (column, foot, height) with dark knots, then ragged gold leaf clumps over the band of rows `crown` (top, bottom), white stem showing between clumps."""
    for i, (x, foot, tall) in enumerate(trunks):
        for y in range(foot - tall, foot + 1):
            T.dot(x, y, 'id_white', 6.8 + light)
            if (y + 3 * i) % 5 == 0:
                T.dot(x + (1 if (y // 5 + i) % 2 else 0), y, 'id_fur', 1.6 + light)
    top, bottom = crown
    n = vn(XX, YY * 1.3, 2.2, seed)
    lit = vn(XX + 2, YY - 2, 2.2, seed)
    on = (YY >= top + 3 * vn(XX, 0 * XX, 4.0, seed + 1)) & (YY <= bottom - 2 * vn(XX, 0 * XX, 3.0, seed + 2)) & (n > 0.36)
    T.put(on, 'id_aspen', whole(np.where(lit > n, 7.2, 4.8) + 1.2 * (n > 0.7) + light, 1))


PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu']},
}
PEOPLE_INK = [dict(h=('id_fur', 1.0), s=('id_skin', 7.0), z=('id_skin', 5.6), c=('id_yellow', 6.6), d=('id_yellow', 4.6), t=('id_denim', 2.6), q=('id_denim', 1.8), u=('id_white', 7.0)),
              dict(h=('id_fur', 4.6), s=('id_skin', 8.2), z=('id_skin', 6.8), c=('id_teal', 6.2), d=('id_teal', 5.2), t=('id_orange', 3.0), q=('id_orange', 2.0), u=('id_log', 7.0)),
              dict(h=('id_steel', 0.6), s=('id_skin', 4.6), z=('id_skin', 3.4), c=('id_plum', 7.6), d=('id_plum', 5.0), t=('id_steel', 4.2), q=('id_steel', 3.0), u=('id_red', 5.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0):
    """A small plain modern person, the feet on row y: 6 or 9 px, standing or walking, in one of three looks; at 9 px one soft eye. light=-2 or so at dusk."""
    ink = PEOPLE_INK[look % len(PEOPLE_INK)]
    T.sprite(PEOPLE[tall][pose], x, y, dict(ink, e=('id_fur', 0.8 if ink['s'][1] > 5 else 0.0)), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 2.6), (5, 4.2), (10, 6.6), (14, 7.4), (19, 6.6), (25, 5.6), (34, 5.2)],
        peaks=[(-4, 16, 1.6, 2.2), (3, 12, 2.4, 1.4), (7, 15, 1.8, 2.8), (13, 9, 2.0, 2.6), (19, 16, 2.6, 1.6), (25, 13, 1.8, 3.0), (32, 8, 2.2, 1.6),
               (36, 5, 3.0, 2.2), (40, 10, 2.0, 2.8), (47, 14, 2.4, 1.6), (52, 10, 1.6, 2.6), (58, 16, 2.4, 1.8), (64, 12, 2.0, 2.0)],
        ledges=[(9, 21, 3, 1), (34, 15, 3, 1), (44, 20, 4, 1), (55, 21, 3, 1), (22, 23, 3, 1), (28, 19, 2, 1)],
        foot=33, horizon=35, light=(21.0, 33.0), meadow=(6.0, 4.0),
        woods=dict(foot=36, top=[(0, 31), (14, 30), (26, 32), (40, 29.5), (54, 31), (63, 30)], tips=((5, 3), (31, 3), (47, 4), (60, 3))),
        creek=[(27, 35.2), (33, 36.4), (26, 38.0), (31, 39.6), (45, 40.6), (52, 42.2), (67, 43.6)], glints=((33, 37, 2), (41, 41, 3), (62, 43, 2)),
        smoke=[(1.5, 32.5), (1.8, 28), (4.8, 24), (7.5, 20.5), (12, 18.2), (18, 17.0)],
        cabin=(0, 43), fence=49, posts=range(3, 64, 8), horses=((50, 48, 'bay', False), (4, 56, 'grey', True), (23, 53, 'chestnut', False)),
        tufts=[(3, 60, 6, 3), (33, 61, 7, 3), (56, 59, 6, 2.6), (20, 63, 8, 3), (48, 64, 8, 3.4)],
    ),
}
PLAN[False] = dict(
    sky=[(0, 4.0), (4, 4.9), (14, 5.1), (22, 5.6), (27, 6.2), (40, 5.4)],
    peaks=[(-3, 12, 1.4, 2.2), (3, 8, 2.2, 2.4), (8, 15, 1.8, 2.6), (15, 28, 2.0, 1.6), (22, 27, 1.6, 2.2), (30, 29, 2.2, 1.4), (36, 27, 1.8, 2.4),
           (45, 28, 1.6, 2.0), (53, 24, 2.6, 1.8), (58, 7, 3.0, 1.6), (64, 12, 1.8, 1.6)],
    ledges=[(2, 17, 3, 1), (57, 15, 3, 1), (22, 32, 3, 1), (41, 32, 3, 1)],
    foot=38, horizon=40, light=(26.0, 37.0), meadow=(5.4, 3.8),
    woods=dict(foot=41, top=[(0, 36), (14, 35), (28, 37), (42, 35), (54, 36), (63, 35)], tips=((12, 3), (35, 3), (50, 3))),
    creek=[(28, 40.6), (38, 41.6), (31, 43.4), (42, 45.4), (56, 47.4), (67, 48.6)], glints=((37, 42, 2), (44, 46, 3)),
    smoke=[(1.5, 37.5), (1.8, 33), (3.2, 28), (4.2, 22), (3.6, 15), (2.2, 8)],
    cabin=(0, 48), fence=54, posts=range(3, 64, 8), horses=((50, 53, 'bay', False), (4, 61, 'grey', True), (23, 58, 'chestnut', False)),
    tufts=[(36, 62, 7, 2.6), (58, 63, 6, 3), (18, 64, 8, 3)],
)
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)


_RANGE = {}


def mountains(art):
    if art not in _RANGE:
        P = PLAN[art]
        R = Range()
        R.spires(P['peaks'], P['foot'])
        R.ledges(P['ledges'])
        _RANGE[art] = R
    return _RANGE[art]


def edge_at(art, p):
    """The row first light reaches at pose p: down to the forest at frame 0, when the peaks are at their pinkest; it draws back up to the summits half a loop later and slides slowly down again."""
    a, b = PLAN[art]['light']
    return b + (a - b) * (1 - np.cos(2 * np.pi * p / BEATS)) / 2


# the grey grazes: its drawing from each pose on; the bay flicks its tail; the chestnut breathes out twice
GREY = [(0, 'near'), (6, 'near graze'), (22, 'near')]
SWISH = (24, 25, 27, 28)
BREATH = {3: 0.55, 4: 1.0, 5: 0.7, 6: 0.35, 17: 0.55, 18: 1.0, 19: 0.7, 20: 0.35}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    R = mountains(art)
    T.over(R.at(edge_at(art, p), keep=None if art else CALM, keep_edge=edge_at(art, 0)))
    H = P['horizon']
    woods(T, **P['woods'])
    frost(T, H + 1, *P['meadow'])
    creek(T, P['creek'], H, glints=P['glints'])
    cabin(T, *P['cabin'])
    fence(T, P['fence'], P['posts'])
    uncross(T)                                                          # the land stands still, so this is safe here
    x, foot = P['cabin']
    thick = smoke(P['smoke'], p)
    if not art:
        thick = thick * np.clip((9.5 - XX) / 2.0, 0, 1) ** np.where(YY < 30, 1, 0)
        thick[CALM | ((YY < 28) & (XX >= 9))] = 0
    T.smoke = thick
    for hx, hf, coat, flip in P['horses']:
        if coat == 'bay':                                               # the far horse stands just behind the fence: the fence is laid again over it
            horse(T, hx, hf, coat, 'far swish' if p in SWISH else 'far', flip)
            fence(T, P['fence'], P['posts'])
            continue
        pose = [d for q, d in GREY if p >= q][-1] if coat == 'grey' else 'alert'
        horse(T, hx, hf, coat, pose, flip)
        if coat == 'chestnut':
            mx, my = MUZZLE[pose]
            breath(T, hx + mx + 2, hf - my, BREATH.get(p, 0.0))
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    return veil(im, T.smoke)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'first light')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('id_')}
    skies = {'stanley dawn': [(y, pk.shade('id_dawn', s)) for y, s in PLAN[False]['sky'][:6]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
