"""hex-sign-barns: a red Pennsylvania barn with three round painted signs under its eaves, late on a snowy afternoon, a painter on a ladder and a bluebird that takes the painted bluebird for a real one; on a 64x64 LED panel.

The picture. We stand on the low side of a bank barn. Its long red forebay hangs over a stone stable wall in the shade; three signs are painted under the eaves: a rosette of six petals, blue and green by turns, a bluebird on a green twig, and a red rosette of six petals with green buds between.
The hill it is built into rises behind the roof with a small far barn and a stone farmhouse, whose chimney smoke drifts to the right. Low sun from the left turns the snow cream; what it misses stays blue.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A bluebird stands on the ladder's rail with a straw in its bill, a present for a nest, eye to eye with the painted bird. It bows, tilts its head, waits: no answer. So it opens its bill to sing, and the straw falls out, onto the painter's hat.
The painter turns round and holds quite still while the bird comes down on the hat, pulls the straw off it and goes back up to try again. The painter laughs with eyes shut, head bobbing, and goes back to the petal.

How the loop closes. There is one straw and it is never out of sight: bill, air, hat, bill. The petal is only gone over again in its own colour, so the painting is the same at the end as at the start, and the painted bird has still said nothing.

The face. The barn stands lower, with its corner and a clipped bush beside it, the farmhouse and its smoke right of column 54; nothing changes at x 10-54 above row 28. Clock and date stand on plain winter sky with the dark text pair.

Facts, from written sources (Wikipedia on the hex sign and on the Pennsylvania barn, the state's field guide to farm buildings, a farm paper on a barn star painter, Berks County's barn star tour): the stars are painted straight on the boards, mostly on the forebay, four or five to a barn, 1.2 to 1.8 m across; eight-pointed ones are the most common in Berks County;
the forebay is an upper floor that juts 2 m or so over the stable wall on the low side of a barn built into a bank; such barns run from 6 to over 30 m long. The state's game commission: most bluebirds leave for the winter and some stay; the nest is a loose cup of grass and weed stalks.

Where it departs from them. The signs are 13 px in the art, about 8 px a metre, and 11 in the face. The painter is 19 px tall, about 1.4 times too large for that, so that the face can be read, and the bird about five times too large. Outdoor painting mostly waits for warm weather; this is a touch-up on a dry afternoon. A barn in the books has four or five stars, this one three. Bluebirds build from March or April and it is mostly the hen who does it, so this present comes early. The rosettes have six petals, because at this size eight fall on the upright and level lines and make a cross. The patterns are invented and copy no painter's.

New here for the series: the ramps pa_goldbarn, pa_goldsnow, pa_bluebird and pa_straw; the helpers `sign` with `HALF`, `barn`, `far_barn`, `house`, `smoke`, `ladder`, `painter` and `bluebird`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hex-sign-barns'
FRAMES, SPEED = 48, 200
META = {"title": "Hex Signs", "category": "creative",
        "description": "Under the eaves of a red Pennsylvania barn a bluebird bows to a painted bluebird, offers it a straw and forgets what happens when you open your bill to sing. "
                       "#hexsigns #bluebird #pixelart"}
# the series' text pairs: light for dusk, blue hour, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'pa_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'pa_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    # ---- new here
    # barn boards in low gold light: wine in the shade of the eaves, brick red, orange where the sun rakes
    'pa_goldbarn': pk.make_ramp(['#2C1230', '#5E1C32', '#94292E', '#C24430', '#E67C4A', '#FFC890']),
    # snow with low sun on it: blue shade (0-3), straw and cream gold (5-8), never pink
    'pa_goldsnow': pk.make_ramp(['#48628E', '#7A96BA', '#BCC4C8', '#F4E4C8', '#FFF0D2', '#FFFAE8']),
    # a bluebird's back: ink to clear blue
    'pa_bluebird': pk.make_ramp(['#0E1644', '#1C3284', '#2C5EC2', '#5296EE', '#9CCCFC', '#E8F6FF']),
    # straw in the sun
    'pa_straw': pk.make_ramp(['#5A3A2C', '#A06C2C', '#DCA83C', '#FCDC74', '#FFF0B0', '#FFFCE4']),
})
FINE = ('pa_late', 'pa_snow', 'pa_smoke', 'pa_goldsnow')          # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the two compositions, in columns and rows
PLAN = {
    True: dict(cy=35, r=6, a=7, b=21, c=52, man=37, hat=39, ridge=17, eave=26, bay=49, ground=58, corner=61, leg=0, vent=24,
               sky=((0, 2.0), (3, 3.2), (7, 5.6), (11, 7.4)), hill=((0, 10), (10, 8), (24, 10), (40, 7), (54, 8), (63, 11)), house=(46, 15), far=(8, 14)),
    False: dict(cy=39, r=5, a=5, b=17, c=46, man=32, hat=43, ridge=27, eave=32, bay=53, ground=60, corner=53, leg=1, vent=47,
                sky=((0, 2.0), (11, 2.6), (19, 4.4), (25, 7.2)), hill=((0, 24), (8, 23), (16, 26), (45, 26), (54, 25), (63, 23)), house=(54, 32), far=(2, 27)),
}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the distance
def distance(T, art, p):
    """Gold sky, bare woods on the hill's edge, snowy fields, a small far barn, a stone farmhouse and its smoke."""
    P = PLAN[art]
    T.put(YY >= 0, 'pa_late', sky_steps(P['sky'], YY))
    xs = [h[0] for h in P['hill']]
    top = np.interp(XX, xs, [h[1] for h in P['hill']])
    wood = top - (1.4 if art else 1.0) - (1.8 if art else 1.2) * vn(XX, 0 * YY, 3.2, 5)
    T.put(YY >= np.round(wood), 'pa_hillside', 4.6 + 0.8 * (YY <= np.round(wood)))
    T.put(YY >= np.round(top), 'pa_goldsnow', 5.6)
    # the hill's near side lies in blue shade, its edge a long soft swell
    T.put(YY >= np.round(top + 2.6 + 3.0 * vn(XX, 0 * YY, 11, 2)), 'pa_snow', 2.9)
    far_barn(T, *P['far'])
    house(T, art, p, *P['house'])


def far_barn(T, x, foot):
    """The second barn, small on the hill: a snowy roof, red boards, three pale dots for its signs."""
    T.put(box(x + 1, foot - 6, x + 9, foot - 4), 'pa_goldsnow', 6.2)
    T.put(box(x, foot - 4, x + 10, foot - 4), 'pa_slateroof', 3.4)
    T.put(box(x, foot - 5, x, foot - 5) | box(x + 10, foot - 5, x + 10, foot - 5), 'pa_slateroof', 4.0)
    T.put(box(x + 1, foot - 3, x + 9, foot), 'pa_goldbarn', 5.4)
    T.put(box(x + 1, foot - 3, x + 9, foot - 3), 'pa_goldbarn', 3.6)
    T.put(box(x + 1, foot + 1, x + 12, foot + 1), 'pa_snow', 2.8)
    for i, name in ((2, 'pa_paint_cream'), (4, 'pa_paint_yellow'), (6, 'pa_paint_cream')):
        T.dot(x + i, foot - 2, name, 6.6)
    T.put(box(x + 7, foot - 1, x + 8, foot), 'pa_goldbarn', 2.6)


def house(T, art, p, x, foot):
    """A fieldstone farmhouse: snowy roof, one lit window and a dark one, a chimney whose smoke drifts to the right."""
    smoke(T, art, p, x + 1.8, foot - 10)
    T.put(box(x + 1, foot - 10, x + 2, foot - 7), 'pa_stone', 3.4)
    T.put(box(x + 1, foot - 10, x + 1, foot - 7), 'pa_stone', 4.8)
    T.put(box(x, foot - 5, x + 9, foot), 'pa_stone', 6.0)
    T.put(box(x + 8, foot - 5, x + 9, foot), 'pa_stone', 4.6)
    for i, j in ((1, 1), (5, 0), (6, 3), (3, 4)):
        T.dot(x + i, foot - j, 'pa_stone', 5.0)
    T.put(box(x, foot - 5, x + 9, foot - 5), 'pa_stone', 3.6)
    T.put(box(x + 1, foot - 8, x + 8, foot - 7), 'pa_goldsnow', 6.2)
    T.put(box(x, foot - 7, x + 9, foot - 7), 'pa_goldsnow', 5.6)
    T.put(box(x - 1, foot - 6, x + 10, foot - 6), 'pa_slateroof', 3.4)
    for i, j in ((0, 7), (0, 8), (9, 7), (9, 8), (4, 7), (5, 7)):      # slate where the snow has slid
        T.dot(x + i, foot - j, 'pa_slateroof', 4.0)
    T.put(box(x + 2, foot - 3, x + 3, foot - 2), 'pa_window', 6.4)
    T.put(box(x + 6, foot - 3, x + 6, foot), 'pa_shutter_black', 2.4)
    T.put(box(x, foot + 1, x + 12, foot + 1), 'pa_snow', 2.8)


def smoke(T, art, p, x, y):
    """Wood smoke: one unbroken column, dense at the chimney, leaning to the right and widening as it climbs, drifting two whole repeats a loop."""
    h = y + 0.5 - YY                                      # rows above the chimney's top
    t = np.clip(h / 14, 0, 1)
    wob = pvn(h / 4.0 - p * 8 / BEATS, 0 * YY, 4, 11) - 0.5
    mid = x + (0.5 if art else 0.25) * h + (0.04 if art else 0.0) * h * h + 2.0 * t * wob
    half = 0.8 + 2.4 * t + 1.0 * t * (pvn(h / 3.0 - p * 8 / BEATS, 0 * YY + 3, 4, 7) - 0.5)
    on = (h > 0) & (np.abs(XX - mid) <= half)
    if not art:
        on &= XX > 54
    T.put(on, 'pa_smoke', 6.0 + 1.6 * t + 0.8 * (XX < mid - 0.3 * half) - 0.8 * (XX > mid + 0.4 * half))


# ---- the big barn
def barn(T, art):
    P = PLAN[art]
    r, e, b, g, c = P['ridge'], P['eave'], P['bay'], P['ground'], P['corner']
    # the roof: bare slate under the ridge, where the snow has slid, and the snow that stopped above the eaves
    roof = poly([(0, r), (c, r), (c + 3, e + 1), (0, e + 1)])
    T.put(roof, 'pa_slateroof', 3.4 - 0.5 * ((XX + 2 * YY) % 5 == 0))
    T.put(roof & (YY == r), 'pa_slateroof', 5.6)
    T.put(roof & (YY >= np.round(r + (e - r) * (0.3 + 0.32 * vn(XX, 0 * YY, 9.5, 8)))), 'pa_goldsnow', 5.6)
    T.put(roof & (YY == e), 'pa_goldsnow', 6.6)
    v = P['vent']                                         # a louvred ventilator on the ridge
    w = 5 if art else 3
    T.put(box(v, r - 3, v + w, r), 'pa_goldbarn', 5.6)
    T.put(box(v + 1, r - 2, v + w - 1, r - 1), 'pa_goldbarn', 2.4)
    T.put(box(v + w - art, r - 3, v + w, r), 'pa_goldbarn', 3.6)
    T.put(box(v - 1, r - 4, v + w + 1, r - 4), 'pa_goldsnow', 5.8)
    T.put(box(v + 1, r - 5, v + w - 1, r - 5), 'pa_goldsnow', 6.4)
    T.put(box(0, e + 1, c + 2, e + 1), 'pa_goldbarn', 1.4)
    # upright boards of unlike width
    wall = box(0, e + 2, c, b)
    T.put(wall, 'pa_goldbarn', 5.3 - 0.010 * XX)
    x, k = 0, 0
    for w in (3, 4, 3, 5, 3, 4, 4, 3, 5, 3, 4, 3, 5, 4, 3, 4, 3, 5):
        if x > c:
            break
        T.lift(wall & (XX >= x) & (XX < x + w), (0.0, -0.5, 0.0, 0.5)[k % 4])
        T.lift(wall & (XX == x + w - 1), -0.9)
        x, k = x + w, k + 1
    T.lift(wall & (YY == e + 2), -2.2)
    T.lift(wall & (YY == e + 3), -1.0)
    T.put(wall & (XX == c), 'pa_paint_cream', 6.0)           # a cream corner board
    T.put(wall & (XX == c) & (YY <= e + 3), 'pa_paint_cream', 3.4)
    T.put(box(0, b, c, b), 'pa_goldbarn', 6.8)                # the sill of the forebay catches the sun
    # under it, set back in the shade: a stone stable wall
    under = box(0, b + 1, c - 2, g)
    T.put(under, 'pa_stone', 3.2)
    T.put(box(0, b + 1, c, b + 1), 'pa_goldbarn', 0.9)
    for y in range(b + 2, g + 1):
        T.lift(under & (YY == y) & ((XX + 3 * (y % 3)) % (7 + y % 2) == 0), -0.7)
    T.lift(under & (vn(XX, YY * 1.6, 3, 9) > 0.66), 0.6)
    for d in ((13, 18),) if art else ((11, 15),):             # a stable door of planks
        T.put(box(d[0], b + 2, d[1], g), 'pa_goldbarn', 2.6)
        T.lift(box(d[0], b + 2, d[1], g) & ((XX - d[0]) % 3 == 2), -0.8)
    w = 50 if art else 44                                 # and one warm window of two panes
    T.put(box(w, b + 3, w + 3, b + 4), 'pa_window', 5.6)
    T.put(box(w + 1, b + 3, w + 1, b + 4), 'pa_window', 2.6)
    # snow, blue in the barn's shade
    lie = YY > g + 0.8 * (vn(XX, 0 * YY, 8, 4) - 0.5)
    T.put(lie, 'pa_goldsnow', 5.4)
    T.put(lie & (YY <= g + 1 + (XX > 20) * (XX < 50)) & (XX <= c - 1), 'pa_snow', 2.4)
    T.put((XX > c) & (YY > np.interp(XX, (c, 63), (g - 5, g - 7))), 'pa_goldsnow', 5.4)
    if not art:                                           # a round box bush under snow by the corner, its long shadow off to the right
        T.put(poly([(57, 59), (64, 57), (64, 60), (58, 61)]), 'pa_snow', 2.4)
        T.put(poly([(55, 60), (55, 56), (57, 53), (60, 53), (62, 56), (62, 60)]), 'pa_hemlock', 4.0)
        T.lift((XX >= 60) & T.isa('pa_hemlock'), -1.4)
        T.put(poly([(55, 56), (57, 53), (60, 53), (62, 55), (60, 56), (58, 55), (56, 57)]), 'pa_goldsnow', 5.8)
    for i, (x, y) in enumerate(((43, 62), (46, 61), (49, 63), (52, 62), (55, 63)) if not art else ((44, 61), (47, 60), (50, 62), (53, 61), (57, 63), (60, 62))):
        T.dot(x, y, 'pa_snow', 1.8)                        # the painter's steps from the corner to the ladder
        T.dot(x + 1, y, 'pa_snow', 2.4)


# ---- the signs, the right half of each from the middle column outward, top row first; the left half mirrors it:
# o the ring, a and b petals, y a bud, h the heart, c its middle, a point the pale ground. Six petals each, one upright pair and none level, so that no four make a cross
HALF = {('turn', True): ['ooo    ',
                         'a..oo  ',
                         'aa..oo ',
                         'aa..bo ',
                         'a..bbbo',
                         'hhbbb.o',
                         'ch....o',
                         'hhaaa.o',
                         'b..aaao',
                         'bb..ao ',
                         'bb..oo ',
                         'b..oo  ',
                         'ooo    '],
        ('turn', False): ['ooo   ',
                          'aaoo  ',
                          'aa.bo ',
                          'a.bboo',
                          'hhbb.o',
                          'ch...o',
                          'hhaa.o',
                          'b.aaoo',
                          'bb.ao ',
                          'bboo  ',
                          'ooo   '],
        ('buds', True): ['ooo    ',
                         'a.yoo  ',
                         'aa.yoo ',
                         'aa..ao ',
                         'a..aaao',
                         'hhaaa.o',
                         'ch...yo',
                         'hhaaa.o',
                         'a..aaao',
                         'aa..ao ',
                         'aa.yoo ',
                         'a.yoo  ',
                         'ooo    '],
        ('buds', False): ['ooo   ',
                          'ayoo  ',
                          'aa.ao ',
                          'a.aaoo',
                          'hhaa.o',
                          'ch..yo',
                          'hhaa.o',
                          'a.aaoo',
                          'aa.ao ',
                          'ayoo  ',
                          'ooo   '],
        ('bird', True): ['ooo    ', '...oo  ', '....oo ', '.....o ', '......o', '......o', '......o', '......o', '......o', '.....o ', '....oo ', '...oo  ', 'ooo    '],
        ('bird', False): ['ooo   ', '..oo  ', '....o ', '....oo', '.....o', '.....o', '.....o', '....oo', '....o ', '..oo  ', 'ooo   ']}


def sign(T, art, kind, x, y, inks):
    """One painted sign about (x, y)."""
    rows = HALF[kind, art]
    r = len(rows) // 2
    for j, row in enumerate(rows):
        for i in range(-r, r + 1):
            if row[abs(i)] in inks:
                T.dot(x + i, y + j - r, *inks[row[abs(i)]])


PAINTED = ['...bbb.',
           '...bebk',
           '..byoo.',
           '.bybo..',
           'bbbbo..',
           'b..g...',
           '.gggg.g']


def signs(T, art):
    P = PLAN[art]
    y = P['cy']
    red, blue, green, yellow, cream = (('pa_paint_' + n, v) for n, v in (('red', 4.4), ('blue', 3.4), ('green', 3.8), ('yellow', 5.0), ('cream', 7.4)))
    sign(T, art, 'turn', P['a'], y, {'o': yellow, '.': cream, 'a': ('pa_paint_blue', 4.0), 'b': green, 'h': red, 'c': yellow})
    sign(T, art, 'bird', P['b'], y, {'o': green, '.': cream})
    T.sprite(PAINTED, P['b'] - 3, y + 3, dict(b=blue, e=('pa_paint_cream', 8.0), k=yellow, y=yellow, o=('pa_paint_red', 5.2), g=green))
    sign(T, art, 'buds', P['c'], y, {'o': blue, '.': cream, 'a': red, 'y': green, 'h': yellow, 'c': blue})


# ---- the ladder and the painter
def ladder(art):
    P = PLAN[art]
    x, top, foot = P['man'] - 4, P['cy'] + 1, P['ground'] + 2
    rails = ((XX == x) | (XX == x + 7)) & (YY >= top) & (YY <= foot)
    rungs = (XX > x) & (XX < x + 7) & ((YY - top) % 3 == 1) & (YY < foot) & (YY > top)
    return rails, rungs


SIDE = ['..hhhhh..',
        '.hhhhhhh.',
        '.bbbbbbb.',
        '.kkssssl.',
        'kkSssesl.',
        'kkssssslN',
        'k.sssssl.',
        '...Ssss..']
FACE = ['..hhhhh..',
        '.hhhhhhh.',
        '.bbbbbbb.',
        '.ksssssk.',
        '.ksslssk.',
        '.ksssssk.',
        '.ksssssk.',
        '..sssss..']
BACK = ['.jjjjjjj.',
        'jjjjjjjjj',
        'jjjjjjjJj',
        'jJjjjjjJj',
        '.jjjjjjJ.',
        '.JJJJJJJ.',
        '.ttttttT.',
        '.ttt.ttT.',
        '.ttt.ttT.',
        '.tt...oo.',
        '.oo......']
MOUTH = {'flat': [(4, 6)], 'grin': [(3, 6), (4, 6), (5, 6)]}
INK = dict(h=('pa_denim', 2.6), b=('pa_denim', 6.0), k=('pa_hair', 5.4), s=('pa_skin', 7.4), l=('pa_skin', 8.0), S=('pa_skin', 6.6), N=('pa_skin', 8.4), e=('pa_hair', 0.0), d=('pa_skin', 2.4), m=('pa_skin', 5.6), c=('pa_skin', 6.5),
           j=('pa_cloth_teal', 4.2), J=('pa_cloth_teal', 3.0), t=('pa_paint_cream', 6.0), T=('pa_paint_cream', 4.4), o=('pa_timber', 2.0))


def limb(a, b, r):
    """The pixels of a limb from a to b, half as wide as 2 r."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= r


def elbow(a, b, bone):
    """The elbow of an arm of two equal bones between shoulder a and hand b, always on its right; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone, ('out of reach', a, b)
    out = np.sqrt(bone ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 + abs(dy) * out, (a[1] + b[1]) / 2 + dx * out * (1 if dy < 0 else -1)


def painter(T, art, look, stroke, dy=0):
    """The painter on the ladder. look: (side or front, mouth, eyes); stroke: where the brush is, or None when it rests at the side."""
    P = PLAN[art]
    x, h = P['man'], P['hat'] + dy
    kind, mouth, eyes = look
    body = [r for i, r in enumerate(BACK) if not (P['leg'] and i == 8)]
    T.sprite(body, x - 4, P['hat'] + 7 + len(body), INK)
    s = P['hat'] + 8
    T.dot(x - 2, s + 7, 'pa_paint_blue', 4.0)                 # paint on the trousers
    T.dot(x + 1, s + 6, 'pa_paint_yellow', 4.6)
    if kind == 'front':
        T.put(box(x, s, x, s + 4), 'pa_cloth_teal', 2.2)      # turned to us: the zip shows
    T.put(limb((x - 4, s + 1.5), (x - 6.3, s + 4), 0.9) | limb((x - 6.3, s + 4), (x - 4.5, s + 6), 0.8), 'pa_cloth_teal', 3.4)
    T.put(box(x - 5, s + 6, x - 4, s + 7), 'pa_skin', 7.2)    # a hand on the rail
    rows = [list(r) for r in (SIDE if kind == 'side' else FACE)]
    if kind == 'side':
        rows[6][6] = 'm'
    else:
        for i, j in MOUTH[mouth]:
            rows[j][i] = 'm'
        if mouth == 'grin':                                # its corners, a lighter shade, a row up
            rows[5][2] = rows[5][6] = 'c'
        rows[3][3] = rows[3][5] = 'd' if eyes == 'shut' else 'e'
    T.sprite([''.join(r) for r in rows], x - 4, h + 7, INK)
    # the brush arm, 7.2 px from shoulder to hand in every pose, and a brush of five pixels
    if stroke is not None:
        u, v = stroke
        hx, hy = x + 8, s - 3 + v
        tip = (P['c'] - P['r'] + 2 + u, P['cy'] + P['r'] - 2 + v + (not art))
    else:
        hx, hy = x + 8, s + 6
        tip = (hx + 5, hy - 5)
    a, b = (x + 4, s + 1.5), (hx - 0.5, hy + 0.5)
    c = elbow(a, b, 3.6)
    T.put(limb(a, c, 1.1) | limb(c, b, 1.0), 'pa_cloth_teal', 4.6 if stroke else 4.4)
    T.put(box(hx - 1, hy, hx, hy + 1), 'pa_skin', 7.4)
    T.dot(hx + 1, hy, 'pa_skin', 6.6)                         # the thumb on the brush
    for i in range(5):
        T.dot(hx + 1 + (tip[0] - hx - 1) * i / 4, hy - 1 + (tip[1] - hy + 1) * i / 4, *(('pa_timber', 8.0) if i < 4 else ('pa_paint_red', 3.4 if stroke else 5.0)))


# ---- the bird, facing left; its foot stands in column 4
BIRD = {'up': ['..bbb...', 'kbebbb..', '..oobbB.', '..oobBBB', '..wwoBBB', '...ww..B', '....f...'],
        'tilt': ['........', '.bbbb...', 'kbeobbB.', '..oobBBB', '..wwoBBB', '...ww..B', '....f...'],
        'sing': ['k.bbb...', '.bebbb..', 'k.oobbB.', '..oobBBB', '..wwoBBB', '...ww..B', '....f...'],
        'bow': ['........', '......BB', '....bBB.', '..bbbBB.', '.beoowB.', 'kbooww..', '....f...'],
        'flap': ['.....BB.', '....BBB.', '..bbBBb.', 'kbebbbb.', '..oobbBB', '..wwo.BB', '........']}
FEATHER = dict(b=('pa_bluebird', 6.0), B=('pa_bluebird', 4.6), o=('pa_paint_red', 6.4), w=('pa_paint_cream', 7.6), e=('pa_hair', 0.0), k=('pa_hair', 2.4), f=('pa_hair', 1.0))
BILL = {'up': (0, 1), 'tilt': (0, 2), 'sing': (0, 1), 'bow': (0, 5), 'flap': (0, 3)}


def bluebird(T, pose, x, foot, right):
    """The bird with its foot at (x, foot); returns where its bill is."""
    rows = BIRD[pose]
    x0 = x - (3 if right else 4)
    T.sprite(rows, x0, foot, FEATHER, flip=right)
    i, j = BILL[pose]
    return x0 + (7 - i if right else i), foot - 6 + j


# ---- the story: 32 poses
def bird_at(p):
    """(pose, columns and rows from the ladder's left rail, facing right?) at pose p."""
    if p <= 2:
        return 'up', 0, 0, False
    if p in (3, 4):
        return 'bow', 0, 0, False
    if p in (5, 6):
        return 'tilt', 0, 0, False
    if p == 7:
        return 'up', 0, 0, False
    if p in (8, 9, 10):
        return 'sing', 0, 0, False
    if p == 11:
        return 'up', 0, 0, False
    if p in (12, 13, 14):
        return 'bow', 0, 0, True
    if p == 15:
        return 'flap', 2, -2, True
    if p in (16, 17):
        return 'up', 3, 2, True
    if p in (18, 19):
        return 'bow', 3, 2, True
    if p in (20, 21):
        return 'up', 3, 2, True
    if p == 22:
        return 'flap', 1, -1, False
    return ('bow' if p in (27, 28) else 'up'), 0, 0, False


def straw_at(p, bill, hat, man):
    """The straw's pixels at pose p: across the bill, falling, or on the hat."""
    if p <= 7 or p >= 20:
        x, y = bill
        d = 1 if p in (20, 21) else -1
        return [(x - d, y - 2), (x, y - 1), (x + d, y), (x + 2 * d, y + 1)]
    if p == 8:
        x, y = bill
        return [(x - 1, y + 1), (x - 1, y + 2), (x, y + 3), (x, y + 4)]
    lie = [(man - 1, hat - 1), (man, hat - 1), (man + 1, hat - 1), (man + 2, hat - 2)]
    if p == 9:
        return [(man - 3, hat - 3), (man - 2, hat - 3), (man - 1, hat - 2), (man, hat - 2)]
    return lie


def look_at(p):
    """The painter's look and brush at pose p."""
    dab = {0: (0, -1), 1: (1, -2), 2: (1, -2), 3: (0, -1), 4: (0, -1), 5: (1, -2), 6: (1, -2), 7: (0, -1), 8: (0, -1), 9: (0, -1), 10: (0, -1), 29: (0, -1), 30: (0, -1), 31: (0, -1)}
    if p in dab:
        return ('side', 'flat', 'open'), dab[p]
    if p <= 13:
        return ('front', 'flat', 'up'), None
    if p <= 15:
        return ('front', 'grin', 'up'), None
    if p <= 21:
        return ('front', 'flat' if p < 18 else 'grin', 'up'), None
    if p <= 26:
        return ('front', 'grin', 'shut'), None
    return ('front', 'grin', 'open'), None


def scene(p, art):
    P = PLAN[art]
    T = Tones()
    distance(T, art, p)
    barn(T, art)
    signs(T, art)
    rails, rungs = ladder(art)
    back = T.copy()
    # who is where
    look, stroke = look_at(p)
    dy = 1 if p in (23, 25) else 0
    pose, dx, up, right = bird_at(p)
    painter(T, art, look, stroke, dy)
    figure = (T.step != back.step) | (T.name != back.name)
    T = back
    # low sun from the left: the shadows fall to the right on the boards
    dark = shifted(rails | rungs, 2, 1) | shifted(figure, 3, 1)
    T.lift(dark & (YY > P['eave'] + 2) & (YY < P['bay']), -1.3)
    T.put(rungs, 'pa_steel', 5.4)
    T.put(rails, 'pa_steel', 7.0)
    painter(T, art, look, stroke, dy)
    bill = bluebird(T, pose, P['man'] - 4 + dx, P['cy'] + up, right)
    for x, y in straw_at(p, bill, P['hat'] + dy, P['man']):
        T.dot(x, y, 'pa_straw', 6.4)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bluebird')


if __name__ == '__main__':
    skies = {'late gold': [(y, pk.shade('pa_late', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
