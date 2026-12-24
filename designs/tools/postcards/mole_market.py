"""mole-market: a customer tastes the red mole, tastes the black, and holds out a hand for the green, which the seller eats; Oaxaca, Mexico, for 16 March 2029, on a 64x64 LED panel.

The picture. A stall in a roofed market. Four tall heaps of mole paste, green, near black, brick red and ochre, stand in blue enamel basins along the counter, taller than anything else on it. Behind them a broad young seller in a mint shirt and a navy apron, a wooden spatula in one hand, the other out over the cones with a bit of tortilla. In front, at the right, a tall customer in a raspberry shirt and jeans, a shopping bag in the far hand. Tortillas lie in a cloth behind the cones, dried chillies in a flat basket and dark rounds of chocolate on the front of the counter, and a string of dried chillies hangs at the left. Three slanted bars of sun of unlike width fall from the roof through the dim air onto the cones.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The customer takes a taste of the red, eats it and nods slowly, twice, with closed eyes; points at the black; tastes that, draws the shoulders up and fans the mouth with a hand; points at the green, and leaves the open hand out for it. The seller lifts the green one halfway, looks at the hand, looks at the taste, and eats it, then nods slowly, twice, with closed eyes, exactly as the customer did.

How the loop closes. The customer points at the red again, the seller takes a fresh bit and a dab of red, and it all begins once more. Each dab leaves a hollow in its cone, which the spatula smooths over in view: the red one in poses 2 to 4, the black one in 13 to 15, the green one in 27 to 29. Each bit of tortilla comes out of the cloth behind the cones and is eaten in view.

The face. The upper part is the underside of a near roof in plain shade. Its beam ends on row 26, and the bars of sun come in below it, between the two heads, so no light touches a digit and nothing moves at x 10-54 above row 28. Clock and date use the light text pair. The heads begin on row 28, and the cones are lower than in the art version, the green one a fresher green.

Facts, each from a page that was read. Wikipedia on mole: mole negro is black, verde green and rojo a deep red, Oaxaca is called the land of the seven moles, sesame is among the ingredients of several, and markets sell the paste by the kilogram. Seattle Weekly: vendors in Oaxaca's markets set out huge bins mounded high with prepared mole pastes. The Mija Chronicles on the mole fair of San Pedro Atocpan near Mexico City: mounds of paste arranged in artistic shapes, and tastes held out on plastic spoons. Wikipedia on the mulato chilli: 10 cm long and 5 cm wide on average. Wikipedia on a brand of table chocolate: round tablets about 83 mm across and 13 mm thick. Wikipedia on the corn tortilla: from about 6 to over 30 cm.

Sizes. About 40 px to the metre at the seller, by a head of 10 rows for 0.25 m with the hair. The heaps are 12.5 to 15 rows tall in the art and 8.5 to 11.5 on the face, 0.31 to 0.38 m and 0.21 to 0.29 m, and 13 px wide. In the art they have full shoulders and a round top, and the green is a dull brown olive; the sesame is near the colour of the red paste, or the pair would look like Christmas trees. A tablet is 7 px across, a dried chilli 5 to 6 px long, a stack of tortillas 8 px wide, a bit of tortilla 4 px. An arm is 19 px from shoulder to hand in every pose of both figures.

Where it departs from them. No page read gives the height of a cone of paste; the height here is a guess. The taste on a bit of tortilla is the plan's; the page read has spoons. Chillies, chocolate and the bit of tortilla are drawn about twice their size, or they would be specks. The customer stands closer to the seller than a real counter would allow.

The colours are fixed in COLOURS and HEAP_COLOURS, so a change to the heaps of the art leaves the face as it is. Set here: the ramps mx_markethall, mx_molerojo, mx_molenegro, mx_moleverde, mx_moleolive, mx_molegold and mx_driedchilli; the light text pair on mx_markethall; `sunbeam`, `cone`, `heap`, `dent`, `basket`, `wares`, `tablet`, `bit`, `arm`, `hand`, `dust`, and the heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mole-market'
FRAMES, SPEED = 48, 200
META = {"title": "Mole Market", "category": "creative",
        "description": "Bars of sun fall through the roof of a covered market in Oaxaca onto tall cones of red, black, green and golden mole paste. A customer tastes the red and nods, tastes the black and fans, and holds out a hand for the green. The seller looks at that one for a while, then eats it. "
                       "#oaxaca #mole #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'mx_markethall': pk.make_ramp(['#14142E', '#2A2A52', '#4E4672', '#8E7484', '#D8B088', '#FFE9BC']),
    'mx_molerojo': pk.make_ramp(['#2A0C1C', '#701C22', '#B83C28', '#E27048', '#F8B080', '#FFE6C8']),
    'mx_moleverde': pk.make_ramp(['#1C281E', '#46562A', '#80923A', '#B0BC56', '#DCDE92', '#F8F6D0']),
    'mx_driedchilli': pk.make_ramp(['#180A18', '#441222', '#7A1E28', '#B04034', '#E08C6C', '#FCDCC0']),
    'mx_molenegro': pk.make_ramp(['#180E16', '#301C1E', '#4E302A', '#82573F', '#C09870', '#F8E2C0']),
    'mx_molegold': pk.make_ramp(['#46222A', '#8A4A24', '#CC8A2A', '#F0B84A', '#FBDC8E', '#FFF4D2']),
    'mx_moleolive': pk.make_ramp(['#221E18', '#4A4424', '#77703A', '#A09654', '#CCBE86', '#F4EED0']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('mx_markethall', 'mx_molenegro', 'mx_moleverde', 'mx_molerojo', 'mx_molegold', 'mx_moleolive',)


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
# roof: row of the beam the bars of sun come in under; head: top row of both heads; neck: row of the collars; tip, foot: rows of the cones' tips and of their basins' feet; hand: how far under the collars a bit changes hands
PLAN = {
    True: dict(roof=4, head=7, neck=17, foot=47, tall=17, basket=32, hand=5),
    False: dict(roof=26, head=28, neck=38, foot=58, tall=11, basket=49, hand=5),
}
SELL_X, BUY_X = 14, 49                                                        # left columns of the two heads
_CACHE, _STILL = {}, {}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def disc(x, y, a, b):
    return ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


# ---- the hall and its light
# the bars of sun: column of the middle at the row of the beam, half width, strength. Unlike widths and gaps, all at one slant
BARS = [(33.0, 1.3, .75), (40.5, 2.9, 1.0), (47.6, 1.0, .7)]
SLANT = -.46                                                                  # columns a row


def sunbeam(art):
    """How much sun (0-1) stands in the air at each pixel."""
    r = PLAN[art]['roof'] + 1
    k = np.zeros((N, N))
    for x, half, much in BARS:
        d = np.abs(XX - x - SLANT * (YY - r))
        k = np.maximum(k, much * np.clip((half + .9 - d) / 1.4, 0, 1))
    return np.where(YY >= r, k, 0)


def hall(T, art):
    P = PLAN[art]
    r = P['roof']
    # the roof's own shade above, the lighter air of the aisle behind the heads
    air = 3.9 + .9 * np.exp(-((YY - r - 9) / 9.0) ** 2) - .05 * np.clip(YY - r - 16, 0, 40)
    T.put(YY >= 0, 'mx_markethall', whole(np.where(YY < r, 3.0 if art else 2.7 + .012 * YY, air), 4))
    # far posts and the awnings of other stalls, soft
    for x0, x1, top, s in ((26, 28, 0, -.5), (59, 61, 0, -.5)):
        T.lift((XX >= x0) & (XX <= x1) & (YY > r + top), s)
    for x0, x1, y in ((-2, 9, 15), (31, 47, 14)):
        T.put(poly([(x0 + 1.5, r + y), (x1 - .5, r + y), (x1 + 1, r + y + 3), (x0, r + y + 3)]), 'mx_markethall', 5.0)
        T.put((XX >= x0 + 1) & (XX <= x1) & (YY >= r + y + 3) & (YY < r + y + 14), 'mx_markethall', 3.4)
    T.lift(YY > r, whole(3.6 * sunbeam(art), 4))
    T.put((YY >= r - 1) & (YY <= r), 'mx_markethall', 1.2)
    T.put(YY == r - 1, 'mx_markethall', 2.0)


CHILLI_STRING = ['...k...', '...k...', '..kwo..', '.owkoo.', 'oowkwo.', '.ookow.', '.owkoo.', 'owokwo.', '.oowoo.', '.wokoow', '..owoo.', '..wowo.', '...oo..', '...w...', '...o...']


def garland(T, art):
    """A string of dried chillies hanging from the beam at the left edge."""
    k = dict(o=('mx_driedchilli', 3.4), w=('mx_driedchilli', 5.8), k=('mx_driedchilli', 1.2))
    T.sprite(CHILLI_STRING, 1, PLAN[art]['roof'] + (15 if art else -11), k)


# ---- the cones of paste: column, half width, ramp, step, height beside the plan's
CONES = {'green': (5.4, 6.0, 'mx_moleverde', 4.0, -1.5), 'black': (19.0, 6.4, 'mx_molenegro', 2.6, .5), 'red': (32.9, 6.2, 'mx_molerojo', 3.9, 0), 'gold': (46.0, 5.6, 'mx_molegold', 4.4, -2.5)}


def cone_shape(art, k):
    P = PLAN[art]
    x, a, name, s, more = CONES[k]
    tall, foot = P['tall'] + more, P['foot'] - 3
    h = (foot - YY) / tall                                                     # 0 at the basin, 1 at the tip
    half = np.minimum(a * (1 - h) + 1.0, 2.9 * np.sqrt(np.clip(1.05 - h, 0, 1) * tall / 2.9)) * (h < 1.05)
    return x, a, name, s, tall, foot, h, half


def tip_of(art, k):
    x, a, name, s, tall, foot, h, half = cone_shape(art, k)
    return x, foot - tall


def cone(im, art, k, sun, gone):
    """A smooth cone of paste, turned with a spatula: soft marks that wind round it, a sheen on the side of the sun, a blunt tip, an enamel basin of its own at its foot. Its slanting edges are mixed with what stands behind them."""
    x, a, name, s, tall, foot, h, half = cone_shape(art, k)
    T = Tones()
    d = np.abs(XX - x)
    on = (d < half + .5) & (YY <= foot) & (h < 1.05)
    u = np.clip((XX - x) / np.maximum(half, 1.2), -1, 1)                       # -1 left edge, 1 right edge
    wind = np.mod((foot - YY) - 1.7 * u + 1.2 * u * u + 1.2, 5.0)              # rows up the cone, bent round it and climbing
    groove = (wind < 1.0) & (half > 1.8)
    tone = s + .9 * u - .9 * np.clip(-u - .3, 0, 1) - .6 * groove + .4 * ((wind >= 1.0) & (wind < 2.0))
    T.put(on, name, whole(tone, 4))
    T.lift(on & (np.abs(u - .36) < .22) & (h > .1) & (h < .9), 1.0 if k != 'black' else 1.7)
    T.lift(on, whole(2.4 * sun, 2))
    if k == 'red':                                                             # sesame on the red one
        for v, w in ((-.5, .30), (.1, .46), (.62, .34), (-.1, .16), (-.62, .08), (.5, .12)):
            T.dot(x + v * a * (1 - w), round(foot - w * tall), 'mx_paint_cream', 7.0)
    dent(T, art, k, gone, name, s)
    top = np.zeros_like(im)
    T.lay(top)
    cover = np.round(np.clip(half - d + .5, 0, 1) * 3)[..., None] / 3
    im[on] += ((top - im) * cover)[on]
    basin(im, x, a, foot)


def basin(im, x, a, foot):
    """The enamel basin under a cone."""
    B, d = Tones(), np.abs(XX - x)
    b, f = a + .5, foot + 1
    B.put((d <= b) & (YY == f), 'mx_wallblue', 8.0)
    B.put((d <= b - .5) & (YY == f + 1), 'mx_wallblue', whole(5.0 + .8 * (XX - x) / b, 2))
    B.put((d <= b - 1.5) & (YY == f + 2), 'mx_wallblue', 3.4)
    B.lay(im)


# the heaps of the art: how much lower than a cone of the plan, ramp, step, and two strokes of the spatula (row over the basin at the left edge, climb to the right, sag)
HEAPS = {'green': (-2.5, 'mx_moleolive', 4.3, ((3.0, 2.4, 1.2), (8.0, 1.6, .8))), 'black': (-2.5, 'mx_molenegro', 2.9, ((4.2, 2.6, 1.3),)),
         'red': (-2.5, 'mx_molerojo', 3.9, ((3.4, 2.4, 1.2), (8.2, 1.6, .8))), 'gold': (-2.0, 'mx_molegold', 4.4, ((4.0, 2.2, 1.1),))}
# sesame on the red heap, from its top: a sprinkle on the side of the sun
SESAME = ((2, 1), (3, 3), (1, 4), (4, 4), (3, 5), (5, 6), (2, 7), (4, 8))


def heap(im, k, sun, gone):
    """A heap of paste in the art: full shoulders, a round top, smooth from the lit side to the shaded one, with a soft stroke or two of the spatula round it. Its edge is mixed with what stands behind it."""
    x, a, _, _, more = CONES[k]
    low, name, s, strokes = HEAPS[k]
    tall, foot = PLAN[True]['tall'] + more + low, PLAN[True]['foot'] - 3
    h = (foot + .5 - YY) / (tall + .5)
    half = (1.0 + (a - .7) * np.clip(1 - h, 0, 1) ** .56) * (h < 1)
    d = np.abs(XX - x)
    on = (d < half + .5) & (YY <= foot) & (h < 1)
    u = np.clip((XX - x) / np.maximum(half, 1.6), -1, 1)                       # -1 left edge, 1 right edge
    tone = s + .15 - 1.5 * np.clip(-u - .05, 0, 1) + (.7 if k == 'black' else .9) * np.exp(-((u - .38) / .34) ** 2) - .7 * np.clip(u - .72, 0, 1) / .28 + .5 * (h - .5)
    for y, up, sag in strokes:
        v = (foot - YY) - (y + up * (u + 1) / 2 - sag * (1 - u * u))
        tone = tone - .45 * np.exp(-(v / .6) ** 2) + (.6 if k == 'black' else .3) * np.exp(-((v + 1.3) / .7) ** 2)
    T = Tones()
    T.put(on, name, whole(tone, 4))
    T.lift(on, whole((.7 if k == 'black' else 2.0) * sun, 4))                   # on the black one the slanted bars would look like stripes
    if k == 'red':
        for i, j in SESAME:
            T.dot(round(x) - 1 + i, round(foot - tall) + j, name, 7.0)
    dent(T, True, k, gone, name, s)
    top = np.zeros_like(im)
    T.lay(top)
    cover = np.round(np.clip(half - d + .5, 0, 1) * 4)[..., None] / 4
    im[on] += ((top - im) * cover)[on]
    basin(im, x, a, foot)


# poses at which a dab is missing from a cone: 2 whole, 1 half smoothed over
GONE = {'red': {0: 2, 2: 1, 4: 0, 30: 2}, 'black': {0: 0, 9: 2, 13: 1, 15: 0}, 'green': {0: 0, 21: 2, 27: 1, 29: 0}}
DAB = {'green': (1.2, 5), 'black': (-.6, 4), 'red': (-1.6, 4)}                  # where it is missing, from the tip


def dab_at(art, k):
    x, y = tip_of(art, k)
    return round(x + DAB[k][0]), round(y + DAB[k][1])


def dent(T, art, k, much, name, s):
    if not much:
        return
    x, y = dab_at(art, k)
    T.put(box(x - 1, y, x + 1, y + (much > 1)), name, max(s - 2.2, .6))
    T.put(box(x - 1, y + (much > 1) + 1, x + 1, y + (much > 1) + 1), name, s + 2.6)


# ---- basket, board, chillies, chocolate
def basket(T, art):
    """Tortillas in a cloth, behind the gap between two cones."""
    y = PLAN[art]['basket']
    T.put(box(35, y + 3, 44, max(y + 9, PLAN[art]['foot'] - 3)), 'mx_haywood', 5.0)
    T.put(poly([(34, y), (36.6, y + 2), (43.2, y + 2), (45.4, y), (45, y + 5), (42, y + 6), (39.6, y + 4.4), (37, y + 6), (34.6, y + 5)]), 'mx_wallblue', 6.6)
    for i, v in enumerate((6.8, 5.4, 6.4, 5.0)):                               # their edges, one above the other
        T.put(box(37 - (i > 0), y - 2 + i, 42 + (i > 0), y - 2 + i), 'mx_paint_yellow', v)


def board(T, art, sun):
    f = PLAN[art]['foot']
    T.put(YY >= f, 'mx_clay', whole(5.0 + 2.0 * sun, 2))
    T.put(YY == f, 'mx_clay', 2.4)
    T.put(YY == f + 2, 'mx_clay', 2.0)
    T.put(YY > f + 2, 'mx_clay', 4.0)


# one dried pod each: a stalk, wrinkled skin, a glint
POD = [['.....k', '.wwoo.', 'ooood.'], ['k.....', '.owwo.', '..oood'], ['..kk', '.wo.', 'owo.', 'ood.', 'od..'], ['kk..', '.ow.', '.owo', '..oo', '..do']]
PILE = [(0, 0, 4), (1, 5, 3), (3, 12, 1), (0, 14, 4), (2, 19, 3), (1, 0, 7), (3, 7, 5), (0, 9, 8), (2, 13, 6), (1, 16, 8), (0, 3, 9)]
# the face shows only the top of the pile
ROW = ['..kowww......kwww....oww.',
       '.oowwooo...oowwwoo.kowwoo',
       'ood..ddoo.kod..doo.od.doo',
       'd.oww..dd.wwoo..dowwo..dd',
       'oowwoooo.ooodoooowwooo.oo']


def wares(T, art):
    """In front of the cones: dried chillies in a flat basket, dark rounds of chocolate in piles."""
    f = PLAN[art]['foot'] + 2
    K = dict(o=('mx_driedchilli', 3.8), w=('mx_driedchilli', 5.4), d=('mx_driedchilli', 2.6), k=('mx_moleverde', 4.0) if art else ('mx_haywood', 6.0))
    if art:
        T.put(disc(11, f + 8, 14, 7.4) & (YY >= f + 7), 'mx_haywood', whole(6.6 - .5 * (YY - f - 7), 2))
        T.put(disc(11, f + 7, 13, 5.6) & (YY < f + 8), 'mx_driedchilli', 1.4)
    else:
        T.put(box(0, f - 1, 24, 63), 'mx_driedchilli', 1.4)
        T.put(box(25, f - 1, 25, 63), 'mx_haywood', 5.6)
    for i, x, y in PILE if art else ():
        T.sprite(POD[i], x, f + y + 2, K)
    if not art:
        T.sprite(ROW, 0, 63, K)
    for x, y, n in ((29, 13, 5), (37, 13, 3)) if art else ((36, 2, 2),):
        for i in range(n):
            tablet(T, x + (i % 2), f + y - 2 * i, i == n - 1)
    C = dict(l=('mx_chocolate', 7.0), o=('mx_chocolate', 5.2), d=('mx_chocolate', 3.4))
    if art:                                                                    # one leans against the pile, its face to us
        T.sprite(['..lll..', '.looll.', 'loooool', 'looodol', 'loodooo', '.odooo.', '..ooo..'], 42, f + 14, C)
    else:
        for x in (27, 42):
            T.sprite(['.llo.', 'loooo', 'loodo', 'odooo', '.ooo.'], x, f + 3, C)


def tablet(T, x, y, top):
    """A round of table chocolate lying flat: seven wide, its lit upper face, its dark edge."""
    T.put(box(x - 3, y, x + 3, y), 'mx_chocolate', 3.8)
    T.put(box(x - 2, y + 1, x + 2, y + 1), 'mx_chocolate', 2.2)
    if top:
        T.put(box(x - 3, y - 1, x + 3, y - 1), 'mx_chocolate', 6.4)
        T.put(box(x - 2, y - 2, x + 2, y - 2), 'mx_chocolate', 7.0)
    else:
        T.put(box(x - 3, y - 1, x + 3, y - 1), 'mx_chocolate', 5.6)


# ---- the people. Letters: h hair, H lit hair, s skin, S shaded skin, n nose, m mouth, e open eye, k shut eye
def ink(skin, hair):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.4), s=('mx_skin', skin), S=('mx_skin', skin - .6), n=('mx_skin', skin + .7), m=('mx_skin', skin - .9), o=('mx_skin', skin - 1.9), e=('mx_hair', 0), k=('mx_skin', skin - 1.3))


SKIN_S, SKIN_B = 3.7, 5.2
SELLER, BUYER = ink(SKIN_S, .6), ink(SKIN_B, 3.0)
SHIRT, APRON = ('mx_cloth_teal', 6.2), ('mx_denim', 2.6)
BLOUSE, JEANS, BAG = ('mx_wallpink', 3.6), ('mx_denim', 3.6), ('mx_jacaranda', 5.0)
# both look right as drawn; the customer's is mirrored
SELL_HEAD = ['..hhhhh..',
             '.hHhhHhh.',
             'hhhhhhhh.',
             'hhHhhsss.',
             'hhhhssss.',
             '.hhSsses.',
             '.hssssssn',
             '..ssssss.',
             '..sssmms.',
             '..ssssss.']
BUY_HEAD = ['...hhhh..',
            '..hHHhhh.',
            '.hhHhhhh.',
            '.hhhhhss.',
            'hhhhhsss.',
            'hhHhsses.',
            'hhHhssssn',
            'hhhhssss.',
            'hhhSsmms.',
            'hhhSssss.',
            'hhhSS....']


def face_of(rows, mood):
    """eyes: open, shut or cast down; mouth: closed, chewing, open."""
    r = [list(q) for q in rows]
    i = r[5].index('e')
    m = [j for j, c in enumerate(r[8]) if c == 'm']
    if mood in ('shut', 'chew', 'down'):
        r[5][i] = 'k'
    if mood in ('chew',):
        r[8][m[1]] = 's'
    if mood == 'hot':
        for j in m:
            r[8][j] = 'o'
    if mood == 'shut':                                                         # content: the corner of the mouth goes up
        r[8][m[0]], r[7][m[0]] = 's', 'm'
        r[8][m[0]] = 'm'
        r[7][m[0]] = 's'
        r[7][m[0] - 1] = 'm'
    return [''.join(q) for q in r]


BONE = {'seller': 9.5, 'buyer': 9.5}                                          # upper arm, and forearm to the middle of the hand: the same in every pose of both versions
ARMS = []                                                                     # reach and length of every arm drawn, for the report


def arm(T, who, a, c, cloth, skin, side=1, dim=0.0, over=False):
    """An arm of two equal bones from the shoulder a to the hand c, the elbow solved between them. The build stops when a hand is out of reach."""
    a, c = np.array(a, float), np.array(c, float)
    bone, d = BONE[who], float(np.hypot(*(c - a)))
    assert d <= 2 * bone, (who, 'out of reach', a, c, round(d, 1))
    out = side * np.sqrt(bone ** 2 - d * d / 4) / max(d, .1)
    e = np.array([(a[0] + c[0]) / 2 - (c[1] - a[1]) * out, (a[1] + c[1]) / 2 + (c[0] - a[0]) * out])
    ARMS.append((who, round(d, 1), [round(float(v), 1) for v in e], round(float(np.hypot(*(e - a)) + np.hypot(*(c - e))), 1)))
    up, low = thick(a, e, 1.9, 1.5), thick(e, c, 1.35, 1.0)
    if over:                                                                   # lies on the clothes: a line of shade parts them
        T.lift((thick(a, e, 2.8, 2.4) | thick(e, c, 2.2, 1.8)) & T.isa(cloth[0], APRON[0]), -.9)
    T.put(low, 'mx_skin', skin - dim)
    edge(T, low, .5, -.6)
    T.put(up, cloth[0], cloth[1] + .3 - dim)
    edge(T, up, .8, -1.0)
    v = (c - e) / max(np.hypot(*(c - e)), .1)
    T.put(thick(e + v * .6, e + v * 1.0, 1.6, 1.6), cloth[0], cloth[1] + 1.9 - dim)                 # the cuff at the elbow
    return tuple(c)


def hand(T, x, y, skin, way, kind='fist', dim=0.0):
    """A hand of its own shape round (x, y). way: 1 fingers to the right, -1 to the left."""
    v = skin + .4 - dim
    K = dict(s=('mx_skin', v), l=('mx_skin', v + .6), S=('mx_skin', v - .7))
    rows = {'fist': ['.ll.', 'ssss', 'ssss', '.SS.'], 'palm': ['.l....', 'ssllll', '.ssss.'], 'point': ['.ss...', 'ssssll', 'sss...', '.S....'], 'flat': ['..ll', '.sss', 'ssss', 'sss.']}[kind]
    w = len(rows[0])
    x0 = round(x) - 1 if way > 0 else round(x) - w + 2
    T.sprite(rows, x0, round(y) + len(rows) - 2, K, way < 0)


def bit(T, x, y, paste):
    """A bit of tortilla, three wide, its left end at (x, y), with a dab of paste on it."""
    T.put(box(x, y, x + 3, y), 'mx_paint_yellow', 7.6)
    T.put(box(x, y + 1, x + 3, y + 1), 'mx_paint_yellow', 5.4)
    if paste:
        T.put(box(x + 1, y - 1, x + 2, y - 1), CONES[paste][2], CONES[paste][3] + .4)


# ---- the tale, by pose
# the seller's free hand
GIVE = {0: 'give', 2: 'home', 9: 'basket', 10: 'meet', 11: 'give', 13: 'home', 21: 'basket', 22: 'meet', 23: 'hold', 25: 'mouth', 26: 'home', 30: 'basket', 31: 'meet'}
# the hand with the spatula: at rest, or at a cone (what it does there: take a dab, smooth)
SPATULA = {0: 'rest', 2: 'red', 3: 'red+', 4: 'rest', 9: 'black', 10: 'meet', 11: 'rest', 13: 'black', 14: 'black+', 15: 'rest', 21: 'green', 22: 'meet', 23: 'rest', 27: 'green', 28: 'green+', 29: 'rest', 30: 'red', 31: 'meet'}
# whose hand the bit is in, and what is on it
BIT = {0: ('s', 'red'), 1: ('b', 'red'), 4: None, 10: ('s', 'black'), 12: ('b', 'black'), 14: None, 22: ('s', 'green'), 26: None, 31: ('s', 'red')}
S_FACE = {0: 'open', 2: 'down', 5: 'open', 9: 'down', 11: 'open', 13: 'down', 15: 'open', 21: 'down', 23: 'open', 24: 'down', 25: 'open', 26: 'chew', 27: 'shut', 30: 'down'}
S_NOD = {0: 0, 27: 1, 28: 0, 29: 1, 30: 0}
B_ARM = {0: 'reach', 1: 'take', 2: 'mid', 3: 'mouth', 4: 'down', 8: 'point', 10: 'down', 11: 'reach', 12: 'take', 13: 'mouth', 14: 'mid', 15: 'fan1', 16: 'fan2', 17: 'fan1', 18: 'fan2', 19: 'down', 20: 'point', 22: 'palm', 29: 'point', 31: 'down'}
B_FACE = {0: 'open', 4: 'chew', 5: 'shut', 8: 'open', 14: 'chew', 15: 'hot', 19: 'open', 25: 'hot', 28: 'open'}
B_NOD = {0: 0, 5: 1, 6: 0, 7: 1, 8: 0}
B_UP = {0: 0, 15: 1, 19: 0}                                                   # shoulders up to the ears


def seller(T, art, p):
    """Body and head, behind the cones."""
    P = PLAN[art]
    n, x = P['neck'], SELL_X
    f = P['foot']
    on = poly([(x - 5, f), (x - 4.6, n + 6), (x - 3, n + 1.5), (x + 1, n), (x + 9, n), (x + 12, n + 1.5), (x + 13.4, n + 6), (x + 14, f)])
    T.put(on, SHIRT[0], whole(SHIRT[1] - .9 * (XX < x - 2) + .7 * (on & ~shifted(on, 0, 1)), 2))
    bib = poly([(x, n + 5), (x + 10, n + 5), (x + 10.5, n + 9), (x + 13.4, n + 13), (x + 14, f), (x - 5, f), (x - 4.4, n + 13), (x - 1, n + 9)])
    T.put(on & bib, *APRON)
    T.put(box(x + 1, n, x + 1, n + 5) | box(x + 8, n, x + 8, n + 5), *APRON)
    T.put(box(x, n + 5, x + 9, n + 5), APRON[0], APRON[1] + 1.6)
    T.sprite(face_of(SELL_HEAD, at_pose(S_FACE, p)), x, n - 1 + at_pose(S_NOD, p), SELLER)


def free_hand(T, art, p):
    """The seller's arm on the customer's side. Drawn before the cones: it passes behind and above their tips."""
    P = PLAN[art]
    n, x = P['neck'], SELL_X
    do = at_pose(GIVE, p)
    a = (x + 10, n + 3.5)
    c = {'give': (38 if p % 32 in (0, 11) else 36.4, n + P['hand'] + 1), 'home': (x + 11.6, n + 20), 'basket': (37.6, P['basket'] - 1), 'meet': (x + 11, n + 8.5), 'hold': (x + 19, n + (3 if art else 2)), 'mouth': (x + 12, n - 1.4 + at_pose(S_NOD, p))}[do]
    arm(T, 'seller', a, c, SHIRT, SKIN_S, -1 if do in ('home', 'basket', 'meet') or (do == 'give' and not art) else 1, 0, True)
    b = at_pose(BIT, p)
    mine = b and b[0] == 's'
    if mine:
        if do in ('mouth', 'meet'):
            bit(T, round(c[0]) - 4, round(c[1]) - 1, b[1])
        else:
            bit(T, round(c[0]) + 2, round(c[1]) - 1, b[1])
    hand(T, c[0], c[1], SKIN_S, -1 if do in ('mouth', 'meet') else 1, 'palm' if do == 'give' and not mine else 'fist')


def spatula_hand(T, art, p):
    """The near arm with the spatula, in front of the cones."""
    P = PLAN[art]
    n, x = P['neck'], SELL_X
    do = at_pose(SPATULA, p)
    a = (x - 1, n + 4)
    paste = None
    if do == 'rest':
        c, tip = (x + 9, n + (10 if art else 6.5)), (x + 4, n + (6.5 if art else 3))
    elif do == 'meet':
        c, tip = (x + 3, n + (8 if art else 5)), (x + 8, n + 6)
        paste = at_pose(BIT, p)[1]
    else:
        k = do.rstrip('+')
        q = dab_at(art, k)
        more = 1.0 if do.endswith('+') else 0.0
        tip = (q[0] + more, q[1] + more)
        c = (tip[0] + (5.0 if k == 'green' else -5.0), tip[1] - 3.0)
        paste = k if not more else None
    arm(T, 'seller', a, c, SHIRT, SKIN_S, 1, 0, True)
    T.put(thick(c, tip, .5, .5), 'mx_haywood', 7.0)
    d = np.sign(tip[0] - c[0]) or 1
    T.put(box(min(tip[0], tip[0] - d), tip[1] - 1, max(tip[0], tip[0] - d), tip[1]), 'mx_haywood', 8.0)
    if paste:
        T.dot(tip[0], tip[1], *(HEAPS[paste][1:3] if art and do != 'meet' else CONES[paste][2:4]))
    hand(T, c[0], c[1], SKIN_S, int(d))


def buyer(T, art, p):
    """The customer, in front of the counter, looking left."""
    P = PLAN[art]
    n, x = P['neck'], BUY_X
    up, nod = at_pose(B_UP, p), at_pose(B_NOD, p)
    hem = n + 18
    s = n + 3.5 - up
    # the far arm hangs behind the back, with a shopping bag
    c = (x + 11.6, s + 18.8)
    arm(T, 'buyer', (x + 10, s + .5), c, BLOUSE, SKIN_B, -1, 1.2)
    g = int(c[1])
    T.put(poly([(x + 9, g + 4), (x + 16, g + 4), (x + 17, g + 15), (x + 8, g + 15)]), BAG[0], whole(BAG[1] - .08 * (YY - g - 5), 2))
    T.put(box(x + 9, g + 4, x + 15, g + 4), BAG[0], BAG[1] + 2)
    hand(T, c[0], c[1], SKIN_B, 1, 'fist', 1.2)
    T.put(poly([(x + 2, hem - 1), (x + 10.6, hem - 1), (x + 11.4, hem + 6), (x + 10.6, 65), (x + 2.4, 65)]), JEANS[0], whole(JEANS[1] + .9 * (XX < x + 5) - .7 * (XX > x + 8), 2))
    on = poly([(x + 1.6, hem), (x + .8, n + 9), (x + 1.4, n + 2 - up), (x + 3, n - up), (x + 7, n - up), (x + 9.6, n + 1.5 - up), (x + 10.8, n + 6), (x + 10.4, n + 14), (x + 11, hem)])
    T.put(on, BLOUSE[0], whole(BLOUSE[1] - .9 * (XX > x + 8) + .8 * (on & ~shifted(on, 1, 0)), 2))
    T.sprite(face_of(BUY_HEAD, at_pose(B_FACE, p)), x - 1, n + nod, BUYER, True)
    do = at_pose(B_ARM, p)
    c = {'reach': (46.4, n + P['hand']), 'take': (45, n + P['hand']), 'mid': (44.5, n + 5), 'mouth': (45, n - .6 + nod), 'down': (x + 3.4, s + 18.4), 'point': (41.5, n + P['hand'] + (1 if p < 12 else -2 if p < 24 else 2)), 'palm': (42, n + P['hand'] - 1),
         'fan1': (45.5, n - 2.6), 'fan2': (44, n + .6)}[do]
    arm(T, 'buyer', (x + 6, s), c, BLOUSE, SKIN_B, 1 if do == 'down' else -1, 0, True)
    b = at_pose(BIT, p)
    if b and b[0] == 'b':
        if do == 'mouth':
            bit(T, round(c[0]) + 1, round(c[1]) - 1, b[1])
        else:
            bit(T, round(c[0]) - 5, round(c[1]) - 1, b[1])
    hand(T, c[0], c[1], SKIN_B, -1, {'point': 'point', 'palm': 'palm', 'fan1': 'flat', 'fan2': 'flat'}.get(do, 'fist'))


# ---- dust that drifts in the bars: place along the bar (rows under the beam), which bar, first pose
DUST = [(3, 1, 0), (9, 0, 5), (14, 1, 11), (6, 2, 17), (18, 1, 22), (11, 1, 27)]


def dust(im, art, p):
    r = PLAN[art]['roof'] + 1
    for v, i, q in DUST:
        t = (p + q) % BEATS
        x, _, much = BARS[i]
        y = r + v + t // 8
        y = max(y, 28) if not art else y
        k = .32 * np.sin(np.pi * (t + .5) / BEATS)
        u = int(round(x + SLANT * (y - r) + ((i + v) % 3 - 1)))
        if 0 <= u < N and y < N:
            im[y, u] += (np.array(rgb('#FFF4D0'), float) - im[y, u]) * round(k * 6) / 6


def still(art):
    if art not in _STILL:
        T = Tones()
        hall(T, art)
        garland(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    dust(im, art, p)
    sun = sunbeam(art)
    T = Tones()
    seller(T, art, p)
    basket(T, art)
    free_hand(T, art, p)
    behind = at_pose(SPATULA, p) in ('rest', 'meet')
    if behind:
        spatula_hand(T, art, p)
    board(T, art, sun)
    T.lay(im)
    for k in ('gold', 'green', 'black', 'red'):
        gone = at_pose(GONE[k], p) if k in GONE else 0
        if art:
            heap(im, k, sun, gone)
        else:
            cone(im, art, k, sun, gone)
    T = Tones()
    wares(T, art)
    if not behind:
        spatula_hand(T, art, p)
    buyer(T, art, p)
    T.lay(im)
    return im


# The colours of both versions. The build fits face and art to one set of 240, so a new colour in the art would shift the face: the first set is what the face and the rest
# of the art use, the second is only for the heaps.
COLOURS = (
    '120E201812241E92981F121822224425294125325527212F28171B2A2A522A9EA02C161A2C20302C27352E0E1D2E2E562E344E2F1B1E31436833315A341E2036504F37354837ABA738212138345E383B52384C723868BC3910203C38623D313C'
    '3F26243F557C402C2E403C6641502842353E42425644B8AE452A26453F6A465E864A426E4A4B574C28224C81CC4D56404E302A4E4672508F8650C4B651698E521524535C5753645D54352C54652E564C74598ED15B3A2F5C6C305E52765F4E53'
    '60352861403161625F634757637432665779669BD666CCBC671A2167504D6844346A585A6A7C346B3D2C6C1B266E36306E49376E5D7B6F544970A263728336753E3376625F76637D788151798A387A1E287B9F927BD4C27C40347C523C7C645E'
    '7E688080923A816C6784493684B3DE866E8286973E8726248A5F458C776E8C9C418E5B3F8E74848E98A190DCC892A244935439966F529672CE977C8497827598A7489A6C3F9A858F9B92A59D30269D5D269EAC4CA08385A17DD5A23831A25E3C'
    'A28A91A28C7CA4B24FA55237A57945A63426A68260A6E4CEA86040AA346DAA8A86AAB752AB814AAE726AAE9B9CAF3827AF6C46B04034B0B09AB27128B39286B4D4E4B83C28B89C92B8A28BBA3D74BA5538BA6C47BAA49EBBC465BC794FBC7A28'
    'BC9A86BD422CBE6552BEA05EBF806AC0A292C24930C48229C48A6DC6A187C6AE9EC7A993C85034C8ACEAC96E54C98658CA467BCC7459CC8A2ACCB39FCD5638CEB89ACFA888D0902ED25C3CD57338D59632D69462D69D6FD86340D8B088DA4E82'
    'DD6A44DDAA7CDDB78EDEA13AE05C88E08141E27048E2BE95E5784FE6AB42E7AF3AE7C79FE88056E8CBA4EA885DECB346ECD0A9EE7894EE9366F0BA41F0DEB9F2BC52F5A879F5B65AFACE59FCD56AFEDC7B')
HEAP_COLOURS = (
    '8F8649847B416F68365D5A4088B2A2635D319E5656673A4790A3B090685CB6AA6D5A542C8256678891B0BA6E5DA87439D3998279723B4A44249B4139978D4F')


def fitted(im, art):
    """The picture in the fixed colours."""
    P = np.array([list(bytes.fromhex(t[i:i + 6])) for t in (COLOURS, HEAP_COLOURS if art else '') for i in range(0, len(t), 6)], float)
    raw, at = np.unique(im.reshape(-1, 3), axis=0, return_inverse=True)
    return P[((raw[:, None] - P[None]) ** 2).sum(-1).argmin(1)][at.ravel()].reshape(im.shape)


def film(art):
    if art not in _CACHE:
        poses = {p: fitted(np.clip(scene(p, art), 0, 255).round(), art) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mole market')


if __name__ == '__main__':
    skies = {'roof in shade': [(y, pk.shade('mx_markethall', 2.7 + .012 * y)) for y in (0, 14, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
