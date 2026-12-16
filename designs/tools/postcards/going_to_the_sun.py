"""going-to-the-sun: an open red bus full of sun hats on a cliff road high above a glacier valley, the opener of the Montana series on a 64x64 LED panel.

The picture. A clear morning. Going-to-the-Sun Road is a narrow shelf cut in a tall wall of grey-violet rock with thin rust beds. A long, rounded, cherry-red touring bus with its roof folded back stands on it, six heads showing over its side
in bright clothes and sun hats; its shape is invented and it carries no name, badge or grille. A thin fall comes down the wall behind it into a little spray. A low stone guard wall runs along the outer edge, and below that the cliff drops
away. Across the gulf are sharp, ice-carved peaks with snow in their gullies, and far below them a deep green valley with dark woods, a teal lake and a thread of river.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The bus rests just past the fall while the passenger at the back holds a hand out to the spray. It rolls on to the bend, turns away from us and goes round the corner
of the cliff. The road is empty for a while, and a cloud's shadow crosses the valley. Then the bus comes along the road from the right, passes the fall, whose spray drifts over the seats, and stops where it began.

The face. The road lies seven rows lower, the cliff climbs only the right column and the fall comes down there. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep mountain blue and a date in dark rust, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_LIGHT, a clock in warm cream and a date in apricot,
light on dark; TEXT_LIGHT_MAX_LUMA or less. SAFE and SAFE_LIGHT give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the left, over the valley (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over; poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky, cloud, along, outline;
- crag (a cliff of leaning faces and broken ledges), turf, peak (an ice-carved peak with snow), woods (far forest), valley, fir (three sizes);
- threads (a thin fall on wet rock), spray, road (a shelf with its guard wall), bus, cloud_shade;
- badlands (striped clay hills), stones (coloured stones under clear water), flowers (an alpine meadow), leaves (cottonwoods);
- water, mirror, glow, gleams, spruce, house, milky_way, person, line;
- curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'going-to-the-sun'
FRAMES, SPEED = 48, 200
META = {"title": "Going-to-the-Sun Road", "category": "nature",
        "description": "An open red bus full of sun hats rounds a cliff road high in Glacier, past a thin waterfall, with sharp peaks and a deep green valley far below. "
                       "#montana #glacier #pixelart"}
# the series' dark pair, for pale skies: a clock in deep mountain blue and a date in dark rust
TEXT = ('#08244A', '#561804')
# the series' light pair, for dusk and night: a clock in warm cream and a date in apricot
TEXT_LIGHT = ('#FFF2D4', '#FFD0A0')
TEXT_MIN_LUMA, TEXT_LIGHT_MAX_LUMA = 0.299, 0.112
SAFE = {'mt_day': 1.7, 'mt_evening': 2.2, 'mt_dusk': 7.3, 'mt_night': 8.1, 'mt_cloud': 0.0, 'mt_thunder': 5.8, 'mt_snow': 1.8, 'mt_ice': 3.2, 'mt_teal': 4.1, 'mt_clear': 5.5, 'mt_river': 5.5,
        'mt_rock': 6.1, 'mt_rust': 6.2, 'mt_range': 4.4, 'mt_sandstone': 2.7, 'mt_buff': 3.4, 'mt_shale': 5.8, 'mt_stone_red': 6.3, 'mt_stone_green': 5.4, 'mt_stone_blue': 5.8, 'mt_meadow': 4.3,
        'mt_forest': 6.1, 'mt_spruce': 7.2, 'mt_valley': 4.8, 'mt_cottonwood': 4.7, 'mt_wheat': 3.4, 'mt_mown': 3.8, 'mt_bloom': 4.3, 'mt_brush': 5.2, 'mt_butter': 2.9, 'mt_wood': 5.4, 'mt_plank':
        5.4, 'mt_brick': 6.6, 'mt_steel': 7.5, 'mt_red': 7.0, 'mt_white': 1.7, 'mt_lamp': 5.1, 'mt_glow': 6.9, 'mt_cherry': 7.5, 'mt_goat': 1.5, 'mt_bison': 6.8, 'mt_bone': 3.7, 'mt_skin': 5.6,
        'mt_denim': 5.6, 'mt_aqua': 4.0}
SAFE_LIGHT = {'mt_day': None, 'mt_evening': None, 'mt_dusk': 4.0, 'mt_night': 6.3, 'mt_cloud': None, 'mt_thunder': 2.9, 'mt_snow': None, 'mt_ice': 0.7, 'mt_teal': 1.2, 'mt_clear': 2.8, 'mt_river':
              2.3, 'mt_rock': 3.6, 'mt_rust': 3.7, 'mt_range': 0.6, 'mt_sandstone': 0.6, 'mt_buff': 0.9, 'mt_shale': 3.2, 'mt_stone_red': 3.6, 'mt_stone_green': 2.8, 'mt_stone_blue': 3.3, 'mt_meadow':
              1.5, 'mt_forest': 3.3, 'mt_spruce': 4.5, 'mt_valley': 1.3, 'mt_cottonwood': 2.3, 'mt_wheat': 1.2, 'mt_mown': 1.1, 'mt_bloom': 1.6, 'mt_brush': 2.4, 'mt_butter': 0.9, 'mt_wood': 2.8,
              'mt_plank': 3.1, 'mt_brick': 4.0, 'mt_steel': 5.6, 'mt_red': 3.7, 'mt_white': None, 'mt_lamp': 3.1, 'mt_glow': 3.9, 'mt_cherry': 5.4, 'mt_goat': None, 'mt_bison': 4.4, 'mt_bone': 1.4,
              'mt_skin': 3.3, 'mt_denim': 3.1, 'mt_aqua': 1.8}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # apricot evening: blue violet (0-1), lilac (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'mt_evening': pk.make_ramp(['#4C6CCC', '#9088DC', '#E298C4', '#FFA688', '#FFC474', '#FFEAAA']),
    # blue dusk: night blue (0-1), dusk blue (2-4), violet blue (5-6), mauve (7-8), rose apricot (9-10)
    'mt_dusk': pk.make_ramp(['#0C1A54', '#1C3688', '#3C56B4', '#7C74CC', '#CC8EC0', '#FFB69C']),
    # deep starry night and the Milky Way: ink blue (0-1), deep blue (2-4), blue violet (5-6), lilac (7-8), star cream (9-10)
    'mt_night': pk.make_ramp(['#050A2A', '#0A184C', '#183274', '#3C4CA0', '#9088CC', '#FFF2DC']),
    # fair-weather cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'mt_cloud': pk.make_ramp(['#7494D8', '#A2B6EA', '#D0CEEE', '#F4DEDC', '#FFF0D6', '#FFFDF2']),
    # thunderhead: slate blue (0-2), violet (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'mt_thunder': pk.make_ramp(['#1E2A66', '#404890', '#7468B0', '#BE88B4', '#FCBC9C', '#FFF2D4']),
    # ---- snow, ice, water
    # snow, spray and falling water: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'mt_snow': pk.make_ramp(['#3C68B8', '#6C9CDC', '#A6CCF0', '#DAEAF6', '#FFF6E2', '#FFFFFA']),
    # glacier ice and floes: deep blue (0-1), glacier blue (2-4), aqua ice (5-6), pale ice (7-8), white (9-10)
    'mt_ice': pk.make_ramp(['#104C90', '#2482BC', '#50B4D6', '#98DAE6', '#D8F2F0', '#FFFFF8']),
    # opaque glacier teal lake: deep teal (0-2), glacier teal (3-5), milky turquoise (6-7), pale (8-10)
    'mt_teal': pk.make_ramp(['#0A4878', '#0C7698', '#18A4AC', '#5CCCBE', '#AEEAD4', '#F6FDE6']),
    # perfectly clear lake water, its bed showing: navy (0-1), clear blue (2-4), blue-green (5-6), glass (7-8), shine (9-10)
    'mt_clear': pk.make_ramp(['#0C2460', '#164C8C', '#2A7CA8', '#62AEB4', '#B4DACA', '#FFF4DC']),
    # green river with gold evening light: deep green-blue (0-2), river green (3-4), lilac blue (5), rose lilac (6), apricot (7-8), pale gold (9-10)
    'mt_river': pk.make_ramp(['#0A3450', '#0E6068', '#26907E', '#B492D0', '#FFBE8A', '#FFF0BC']),
    # ---- rock and clay
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # its rust-red beds, and badlands rust: wine (0-1), maroon (2-3), rust (4-5), red clay (6-7), apricot (8-10)
    'mt_rust': pk.make_ramp(['#32143E', '#682648', '#A84246', '#DC744C', '#FAB078', '#FFE6BE']),
    # the far range in haze: blue (0-1), slate lilac (2-4), mauve (5), rose apricot (6-7), apricot light (8-10)
    'mt_range': pk.make_ramp(['#34509C', '#5870B8', '#8C8AC8', '#CCA0B8', '#FCC6A0', '#FFEAC4']),
    # white sandstone: violet (0-1), lilac (2-3), rose cream (4-5), cream (6-8), white (9-10)
    'mt_sandstone': pk.make_ramp(['#4A4488', '#887CB8', '#CCACC0', '#F2D2B8', '#FFECCC', '#FFFDF0']),
    # badlands clay, buff: violet (0-1), mauve rose (2-3), terracotta buff (4), buff (5-7), cream (8-10)
    'mt_buff': pk.make_ramp(['#583E78', '#9A6288', '#DA967C', '#F6C286', '#FFE0A8', '#FFF6D8']),
    # badlands clay, grey-violet: indigo (0-1), violet (2-4), lilac (5-7), pale lilac (8-10)
    'mt_shale': pk.make_ramp(['#221E52', '#463C80', '#7062AC', '#A292CC', '#D4C4E2', '#FAECEC']),
    # coloured lake stones: red, green and blue, each from deep water shade to a wet shine
    'mt_stone_red': pk.make_ramp(['#2C1848', '#642A58', '#A84258', '#DC6E66', '#F8AE94', '#FFE8D0']),
    'mt_stone_green': pk.make_ramp(['#0C2C50', '#14565E', '#288466', '#62B47C', '#B0DC9E', '#F2FAD4']),
    'mt_stone_blue': pk.make_ramp(['#141E5C', '#283E90', '#4668BC', '#7C9CDC', '#B8CEF0', '#F4F8F4']),
    # ---- what grows
    # alpine meadow: blue-green shade (0-1), green (2-4), fresh green (5-6), sunlit lime (7-8), pale gold green (9-10)
    'mt_meadow': pk.make_ramp(['#0C4858', '#14744E', '#3CA44A', '#84CC50', '#CCE86E', '#FAFABA']),
    # broadleaf and mixed forest: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'mt_forest': pk.make_ramp(['#08284C', '#0C4E54', '#1C784E', '#50A64C', '#A2D05E', '#EEF6A4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # the deep valley in haze, far below: blue (0-1), blue-green (2-4), soft green (5-6), pale green (7-8), gold haze (9-10)
    'mt_valley': pk.make_ramp(['#1C4C84', '#286E90', '#409488', '#78BC80', '#BEDC90', '#FAF2BC']),
    # cottonwood leaf: deep teal (0-1), green (2-4), yellow green (5-6), gold green (7-8), pale gold (9-10)
    'mt_cottonwood': pk.make_ramp(['#0C3850', '#18624E', '#4C9444', '#9CC248', '#E6E068', '#FFF8BA']),
    # wheat, hay and dry grass: plum (0-1), copper (2-3), amber gold (4-5), gold (6-7), straw (8-10)
    'mt_wheat': pk.make_ramp(['#5E3058', '#A85A4C', '#E49440', '#FCC354', '#FFE28C', '#FFF8D2']),
    # mown field: teal shade (0-1), green (2-4), hay green (5-6), yellow green (7-8), pale (9-10)
    'mt_mown': pk.make_ramp(['#10505A', '#2A7E50', '#66AA4C', '#B0CE5C', '#E8E688', '#FFFACA']),
    # flowers in lilac and pink (lupine, aster, fireweed): violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mt_bloom': pk.make_ramp(['#44308C', '#8048BC', '#C86CD0', '#F49EDA', '#FFD4EA', '#FFFCF8']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # ---- what people build
    # weathered wood: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mt_wood': pk.make_ramp(['#281F54', '#52447A', '#8C6A98', '#C898A0', '#ECCAAC', '#FFF0D2']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # old brick: ink plum (0-1), plum red (2-3), brick (4-5), rosy brick (6-7), peach (8-10)
    'mt_brick': pk.make_ramp(['#2A1448', '#5C2454', '#98404E', '#CC6C5A', '#F4A888', '#FFE2C8']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # cherry-red paint of the bus, a tractor, a barn: plum (0-1), deep cherry (2-3), cherry (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'mt_red': pk.make_ramp(['#3C0A3C', '#7E0E40', '#C2163C', '#F03E3C', '#FF8E72', '#FFDCC4']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mt_lamp': pk.make_ramp(['#1C1E5C', '#602A6C', '#C0504E', '#FF983C', '#FFD26C', '#FFF8D6']),
    # red outline lights: plum dark (0-2), crimson (3-4), red light (5-7), rose light (8-9), pink-white heart (10)
    'mt_glow': pk.make_ramp(['#200E48', '#5C1254', '#B81648', '#FF3848', '#FF8C84', '#FFE4DA']),
    # ---- food, animals, people
    # dark cherries: ink wine (0-1), black cherry (2-3), dark cherry (4-5), cherry red (6-7), shine (8-10)
    'mt_cherry': pk.make_ramp(['#240632', '#4E0A3C', '#860E40', '#C8284C', '#FA8490', '#FFE2DE']),
    # white goat wool: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'mt_goat': pk.make_ramp(['#586EB4', '#94A2D8', '#CCC8E6', '#F2DED8', '#FFF2D8', '#FFFFF4']),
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
})
FINE = ('mt_day', 'mt_evening', 'mt_dusk', 'mt_night')                    # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left, over the valley, off the panel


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


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mt_cloud', sun=-1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def outline(pts):
    """For every column the row of a line through (column, row) points."""
    e = sorted(pts)
    return np.interp(XX, [q[0] for q in e], [q[1] for q in e])


# ---- the mountain wall, the peaks and the valley

# the ledges of the mountain wall, unlike distances apart: (row, how much of its length shows 0 to 1, 1 where the bed under it is rust red)
LEDGES = ((-6, 0.6, 0), (-1, 0.8, 1), (3, 0.5, 0), (10, 0.9, 0), (13, 0.5, 1), (20, 0.8, 0), (23, 0.45, 0), (28, 0.9, 1), (31, 0.5, 0), (38, 0.7, 0), (41, 0.4, 0), (48, 0.5, 0), (52, 0.9, 0), (55, 0.5, 1), (61, 0.8, 0))


def crag(T, on, faces, ledges=LEDGES, dip=0.07, light=0.0, rust=1.0, seed=3):
    """A sheer wall of layered rock on the mask `on`. faces: hand-laid upright faces from left to right, (column where it starts at row 32, columns it leans to the right for each row down, its step), sunlit and shaded by turns, unlike in width;
    they step a pixel or two sideways at every ledge, so nothing is a curtain or a plank. ledges: see LEDGES; each is a broken lit line over a broken shadow, rising to the left by `dip` rows a column. rust: how much of the rust-red beds shows, 0 to 1, a number or an array."""
    v = YY - dip * (32 - XX) + 1.6 * (vn(XX, 0 * XX, 11.0, seed + 9) - 0.5)
    rows = np.array([q[0] for q in ledges], float)
    bed = np.clip(np.searchsorted(rows, np.floor(v + 0.5), side='right') - 1, 0, len(ledges) - 1)
    jog = np.round(3.6 * (_hash(bed.astype(float), 1.0 + 0 * v, seed) - 0.5))
    s, i = np.zeros((N, N)), np.zeros((N, N))
    for k, (x, lean, step) in enumerate(faces):
        here = XX >= np.floor(x + lean * (YY - 32) + jog * (0.6 + 0.5 * (k % 2)) + 0.5)
        s, i = np.where(here, step, s), np.where(here, k, i)
    grain = vn(XX + 2 * i, YY, 3.6, seed + 4)
    s = s + light + np.select([grain > 0.74, grain < 0.24], [0.7, -0.7], 0.0)
    at = np.floor(v + 0.5) - rows[bed]
    much = np.array([q[1] for q in ledges])[bed]
    run = vn(XX, bed * 7.0, 5.0, seed + 6)
    s = s + 1.3 * ((at == 0) & (run < much)) - 1.5 * ((at == 1) & (vn(XX + 3, bed * 7.0, 5.0, seed + 6) < much * 0.9))
    red = np.array([q[2] for q in ledges])[bed] > 0
    T.put(on, 'mt_rock', whole(np.clip(s, 0, 10), 2))
    T.put(on & red & (s > 2.6) & (at > 0) & (at < 3 + 1.4 * vn(XX, 0 * XX, 6.0, seed + 8)) & (vn(XX + 2 * at, bed * 3.0, 5.0, seed + 7) < 0.66 * rust), 'mt_rust', whole(np.clip(s - 0.2 - 0.6 * (at > 2), 0, 10), 2))


def peak(T, sky_line, foot, ridge, spurs=(), snow=(), lit=6.6, dark=3.0, ramp='mt_range', ice='mt_snow', seed=5):
    """One sharp, ice-carved peak in the distance. sky_line: its outline as (column, row) points from left to right; foot: the row it stands on; ridge: the crooked line from the summit down that parts the sunny left face from the shaded one;
    spurs: (polygon, step) pieces laid over it, smaller ridges that start part-way down; snow: (polygon, step) patches in the gullies. Level beds run through both faces."""
    top = np.interp(XX, *zip(*sky_line), left=99, right=99)
    on = (YY >= np.round(top)) & (YY <= foot)
    mid = np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge])
    sunny = XX < mid
    s = np.where(sunny, lit, dark) - 0.05 * (YY - min(r[1] for r in ridge)) * np.where(sunny, 1, -0.6)
    T.put(on, ramp, whole(s, 2))
    for pts, step in spurs:
        T.put(on & poly(pts), ramp, step)
    beds = np.mod(YY * 1.0 + np.round(XX * 0.12), 5)
    T.step = np.where(on & (beds == 2) & (vn(XX, YY, 3.0, seed) > 0.42), np.clip(T.step - 0.8, 0, 10), T.step)
    for pts, step in snow:
        T.put(on & poly(pts), ice, step)


def woods(T, on, dark=1.4, light=3.4, ramp='mt_valley', size=1.5, seed=2):
    """Far forest on the mask `on`, seen from high above: crowns of a pixel or two, pale toward the sun, dark between."""
    n = vn(XX, YY * 1.4, size, seed)
    broad = vn(XX, YY, 7.0, seed + 4)
    T.put(on, ramp, whole(dark + (light - dark) * (0.75 * broad + 0.42 * (n > 0.74) - 0.22 * (n < 0.22)), 2))


# a young fir by hand, three sizes: g its sunny side, d its shaded side, k its foot
FIRS = {
    'S': ['.g.', '.g.', 'gd.', '.gd', 'ggd'],
    'M': ['..g..', '..g..', '.gd..', '..gd.', '.ggd.', 'gg.d.', '.ggdd', 'gggdd', '..k..'],
    'L': ['...g...', '...g...', '...gd..', '..gd...', '..ggd..', '.gg.dd.', '...gd..', '..ggdd.', '.ggg.d.', 'gg.gdd.', '..ggddd', '.gggdd.', 'ggg.gddd'[:7], '...k...'],
}


def fir(T, x, foot, kind='M', light=0.0, ramp='mt_spruce', flip=False):
    """A fir by hand, 5, 9 or 14 rows tall, its stem's foot at (x, foot)."""
    rows = FIRS[kind]
    T.sprite(rows, x - len(rows[0]) // 2, foot, dict(g=(ramp, 5.0), d=(ramp, 2.4), k=('mt_bison', 2.0)), flip=flip, light=light)


def threads(T, course, p=0, tones=(4.6, 8.4, 6.2, 9.0, 5.0), ramp='mt_snow', wet=('mt_rock', 'mt_rust'), seed=2):
    """A thin fall. course: (column of its middle, row, how wide) points from lip to foot; each ledge throws it a little sideways. Threads 1 px wide, each with a tone and a phase of its own, slide down 2 px a pose on a 16 px run;
    the rock beside it is dark and wet."""
    xs, ys, ws = zip(*course)
    for y in range(int(ys[0]), int(ys[-1]) + 1):
        w = max(1, int(round(float(np.interp(y, ys, ws)))))
        left = math.floor(float(np.interp(y, ys, xs)) - w / 2 + 0.5)
        for x in range(left - 1, left + w + 2):
            if 0 <= x < N and 0 <= y < N and T.name[y, x] >= 0 and T.names[T.name[y, x]] in wet:
                T.dot(x, y, 'mt_rock', min(T.step[y, x], 1.6 if x < left + w + 1 else 2.2))
        for i in range(w):
            run = (y - 2 * p + 16 * float(_hash(float(i), 5.0, seed))) % 16 / 16
            T.dot(left + i, y, ramp, whole((tones[i % len(tones)] if w > 1 else 7.0) + (0.8 if run < 0.3 else -1.6 if 0.5 < run < 0.75 else 0), 2))


def spray(T, puffs, rock=('mt_rock', 'mt_rust'), lift=('mt_red', 'mt_sandstone'), ramp='mt_snow', seed=6):
    """Fine spray. puffs: (column, row, reach across, reach up, strength 0 to 1). On the ramps `rock` it lies in three strengths: the rock a step paler, then haze blue, then pale water; what is named in `lift` only grows paler along its own ramp; everything else is left alone."""
    k = np.zeros((N, N))
    for x, y, a, b, much in puffs:
        k = np.maximum(k, much * np.clip(1.35 - np.hypot((XX - x) / a, (YY - y) / b) - 0.7 * (vn(XX, YY, 2.2, seed) - 0.3), 0, 1))
    k = np.round(np.clip(k, 0, 1) * 3).astype(int)
    for n in lift:
        if n in T.names:
            T.step = np.where((T.name == T.index(n)) & (k > 0), np.clip(T.step + 0.5 * k, 0, 8.4), T.step)
    here = np.isin(T.name, [T.index(n) for n in rock if n in T.names])
    T.step = np.where(here & (k == 1), np.clip(T.step + 1.0, 0, 7), T.step)
    T.put(here & (k == 2), 'mt_range', 3.0)
    T.put(here & (k == 3), ramp, 5.0)


# ---- the bus

# the open bus from the side, 24 px, going left: R its sunlit upper edge, r the red side, d a door's seam or the side's lower part, D the dark sill and the wheel arches, g the windscreen, c the folded canvas roof, l and t the lamps, K tyre, h hub
BUS = {
    'side': ['..g.....................',
             '..g.....................',
             '.ggRRRRRRRRRRRRRRRRRRRcc',
             'RRRRRRRRRRRRRRRRRRRRRRRc',
             'Rrrrrrrrrrrrrrrrrrrrrrrr',
             'lrrrdrrrdrrrdrrrdrrrdrrr',
             'rrrrdrrrdrrrdrrrdrrrdrrd',
             'rDDDDrrrdrrrdrrrrDDDDrrd',
             'dDKKDdddddddddddddDKKDdd',
             'DKhhKDDDDDDDDDDDDKhhKDDD',
             '.KhhK............KhhK...',
             '..KK..............KK....'],
    # turning away round the cliff: the side shortens and the rounded tail comes into view
    'turn': ['.g...............',
             '.gRRRRRRRRRRRRccc',
             'RRRRRRRRRRRRccccc',
             'rrrrrrrrrrrrddddd',
             'rrrdrrrdrrrrddddd',
             'rrrdrrrdrrrrddddd',
             'rrrdrrrdDDDrddddd',
             'DDDDDDDDKKKDDDDtD',
             'KhK....KKhK.DDDDD',
             '.KK.....KKK......'],
    'tail': ['RRRRRRRRRRR',
             'rrrrddddddd',
             'rrrrddddddd',
             'rrdrddddddd',
             'rrdrddddddd',
             'rrdrddddddd',
             'DDDDDDDDDDD',
             'KKhKDDDDDDD',
             '.KKK....KKK',
             '.KK.....KKK'],
}
# who rides in it, by hand: (column, how many of the body's upper rows stand behind them, rows). h dark hair, b brown hair, y straw hat, w white hat, s skin, z dark skin, the capitals their clothes
RIDERS = {
    'side': ((3, ['hh.', 'sh.', 'ss.', 'AAA', 'AAA']),
             (6, ['.yy.', 'yyyy', '.sb.', '.BBB', '.BBB']),
             (10, ['.hh', '.zh', '.zz', 'CCC', 'CCC']),
             (13, ['.bb', '.sb', 'FFF', 'FFF']),
             (15, ['..ww.', '.wwww', '..sh.', '.EEE.', '.EEE.']),
             (19, ['hhh', 'zzh', 'GGG', 'GGG'])),
    'turn': ((1, ['hh', 'sh', 'AA', 'AA']), (3, ['.yy.', 'yyyy', '.sb.', '.BB.', '.BB.']), (7, ['hh', 'zh', 'CC', 'CC']), (9, ['.ww.', 'wwww', '.hh.', '.EEE', '.EEE']), (13, ['hh', 'hh', 'GG'])),
    'tail': ((0, ['yyy.', 'yyyy', '.bb.', '.BB.', '.BB.']), (4, ['.hh', '.hh', 'CCC', 'CCC']), (7, ['ww.', 'www', 'hh.', 'EE.', 'EE.'])),
}
WEAR = dict(h=('mt_bison', 0.8), b=('mt_bison', 4.0), y=('mt_butter', 7.6), w=('mt_white', 8.0), s=('mt_skin', 7.4), z=('mt_skin', 4.2), A=('mt_aqua', 5.6), B=('mt_bloom', 5.0), C=('mt_butter', 6.0), E=('mt_meadow', 6.0), F=('mt_denim', 5.2), G=('mt_bloom', 3.4))
PAINT = dict(R=('mt_red', 7.2), r=('mt_red', 5.4), d=('mt_red', 3.8), D=('mt_red', 1.4), g=('mt_denim', 8.0), c=('mt_white', 7.0), l=('mt_butter', 8.4), t=('mt_red', 7.6), K=('mt_steel', 1.0), h=('mt_steel', 7.4))


def bus(T, x, foot, pose='side', wave=0, light=0.0):
    """The open bus and its riders, its left column x, its wheels on row `foot`. wave: 1 or 2, the rider at the back puts up a hand."""
    rows = BUS[pose]
    edge = foot - len(rows) + (3 if pose == 'side' else 2 if pose == 'turn' else 1)                 # the side's upper edge
    for at, who in RIDERS[pose]:
        T.sprite(who, x + at, edge - 1, WEAR, light=light)
    if wave and pose == 'side':
        for a, b, s in (((22, 2, 0), (23, 3, 1)) if wave == 1 else ((22, 2, 0), (22, 3, 1), (23, 4, 1))):
            T.dot(x + a, edge - b, *(('mt_skin', 5.0 + light) if s else ('mt_bloom', 3.8 + light)))
    T.sprite(rows, x, foot, PAINT, light=light)


# ---- for the other designs of the series (not in this picture)

def badlands(T, on, hills, light=0.0, beds=((3, 'mt_buff', 0.0), (2, 'mt_rust', 0.4), (4, 'mt_shale', 0.2), (1, 'mt_rust', -0.4), (5, 'mt_buff', 0.5), (2, 'mt_shale', -0.3), (2, 'mt_rust', 0.8)), seed=3):
    """Striped clay hills on the mask `on`. hills: far ones first, (column of the top, its row, columns the foot spreads to the left, to the right, sunny step); one set of beds, (rows deep, ramp, steps), counted by panel row, runs level through all of them.
    Each hill is worn into folds that start part-way down and fan out, sunlit on the left and shaded on the right."""
    total, edges = sum(b[0] for b in beds), np.cumsum([0] + [b[0] for b in beds])
    for k, (x, y, left, right, sunny) in enumerate(hills):
        fall_ = np.clip((YY - y) / (N - y), 0, 1)
        half = np.where(XX < x, left, right) * fall_ ** 0.72 + 1.5 + 2.0 * (vn(XX * 0, YY, 2.0, seed + k) - 0.5)
        u = (XX - x) / half
        here = on & (np.abs(u) < 1) & (YY >= y)
        fold = vn(u * 4.2 + 9 * k, 0 * u, 1.0, seed + 5 + k) - vn(u * 4.2 + 9 * k - 0.5, 0 * u, 1.0, seed + 5 + k)
        s = sunny - 2.6 * (u > 0.10 + 0.16 * (vn(YY, 0 * YY, 5.0, seed + k) - 0.5)) + np.where(fold > 0.12, 1.1, np.where(fold < -0.14, -1.3, 0)) * np.clip(fall_ * 4, 0, 1) + light
        at = np.mod(YY + np.round(0.9 * (vn(XX, 0 * XX, 9.0, seed) - 0.5)), total)
        bed = np.clip(np.searchsorted(edges, at, side='right') - 1, 0, len(beds) - 1)
        for name in sorted({b[1] for b in beds}):
            T.put(here & np.array([b[1] == name for b in beds])[bed], name, whole(np.clip(s + np.array([b[2] for b in beds])[bed], 0, 10), 1))


def stones(T, on, top, near=7.0, light=0.0, seed=4):
    """Coloured lake stones on the mask `on` under clear water from the row `top`, small and deep far off, large and clear at our feet: flat rounded stones of unlike size in red, green and blue on their own ramps, a lit upper left edge, a dark gap between; `near`: the radius of the nearest."""
    T.put(on, 'mt_clear', whole(np.interp(YY, [top, N], [4.0, 1.4]), 2))
    y, k = top + 2.0, 0
    while y < N + near:
        u = (y - top) / (N - top)
        r = 1.2 + (near - 1.2) * u
        x = -r * 2 * float(_hash(float(k), 1.0, seed))
        while x < N + r:
            own = float(_hash(x, y, seed))
            a, b = r * (0.75 + 0.6 * own), r * (0.42 + 0.22 * float(_hash(y, x, seed)))
            d = np.hypot((XX - x - a) / a, (YY - y - 1.2 * (own - 0.5) * b) / b) + 0.12 * (vn(XX, YY, 2.5, seed + 1) - 0.5)
            lit = -0.5 * (XX - x - a) / a - 0.8 * (YY - y) / b
            name = ('mt_stone_red', 'mt_stone_green', 'mt_stone_blue', 'mt_stone_red', 'mt_stone_blue')[int(5 * float(_hash(y + 1, x, seed)))]
            T.put(on & (d < 0.96), name, whole(2.4 + 2.6 * u + np.select([lit > 0.5, lit > -0.3], [1.6, 0.6], -0.8) + light, 1))
            x += 2.1 * a + 0.4
            k += 1
        y += 1.35 * r * 0.62 + 0.6


def flowers(T, on, drifts, seed=5):
    """An alpine meadow in flower on the mask `on`: short grass in soft swells, then drifts: (column, row, half width, half height, ramp, step, how close 0 to 1) of single heads, 1 px far off and 2 px near us."""
    T.put(on, 'mt_meadow', whole(4.6 + 1.8 * (vn(XX / 2.6, YY, 3.2, seed) - 0.5) + 0.8 * (vn(XX, YY, 1.4, seed + 1) > 0.72), 2))
    for i, (x, y, w, h, ramp, step, close) in enumerate(drifts):
        for q in range(int(w * h * close)):
            a, b = float(_hash(float(q), 1.0 + i, seed)), float(_hash(float(q), 20.0 + i, seed))
            r, t = math.sqrt(a), 2 * math.pi * b
            px, py = math.floor(x + w * r * math.cos(t)), math.floor(y + h * r * math.sin(t))
            if 0 <= px < N and 0 <= py < N and on[py, px]:
                T.dot(px, py, ramp, step)
                if py > 48 and px + 1 < N:
                    T.dot(px + 1, py, ramp, step - 1.4)
                    T.dot(px, py + 1, 'mt_meadow', 1.8)


def leaves(T, clumps, ramp='mt_cottonwood', light=0.0, seed=2):
    """A broadleaf crown, a cottonwood or a far grove: clumps of leaf (column, row, radius across, radius up) laid by hand, few, unlike, far ones first; each has a pale ragged top toward the sun and a dark foot."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.40 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = -0.6 * u - 0.8 * v + 0.6 * (vn(XX, YY, 1.9, seed + 20 + k) - 0.5)
        T.put(d < 1, ramp, whole(3.6 + light + np.select([own > 0.55, own > 0.05, own > -0.5], [3.4, 1.6, -0.2], -2.0), 1))


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='mt_clear', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: mt_clear, mt_river, mt_teal, mt_night; a sky ramp for still water that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def mirror(T, src, line_, p=0, deep=12, squash=1.6, ramp='mt_clear', low=1.6, span=5.0, gaps=0.45, seed=3):
    """What stands at the water, turned over in it. src: its own painting (Tones); line_: the waterline row; every colour goes on the water's own ramp by its brightness, rows sway in pairs, and plain water opens between
    level pieces toward us."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    for d in range(1, deep):
        y, u, up = line_ + d, d / deep, line_ - 1 - int(d * squash)
        if not (0 <= y < N and up >= 0):
            continue
        sway = int(round(1.2 * math.sin((d // 2) * 2.1) + 0.8 * math.sin(2 * math.pi * 2 * p / BEATS - 1.2 * (d // 2))))
        for x in range(N):
            c = min(N - 1, max(0, x + sway))
            if src.step[up, c] >= 0 and float(vn(x / 4.0, d * 1.7, 1.0, seed)) >= gaps * (u + 0.8):
                T.dot(x, y, ramp, whole(T.step[y, x] + (low + span * g[up, c] - T.step[y, x]) * (1 - 0.8 * u ** 1.5), 2))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in mt_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='mt_river', seed=3):
    """The light of one lamp on dark water: level pieces on every second row below `top`, bright and narrow first, then wider, dimmer and further out of line, swaying a pixel in pairs of rows once a loop. Keep two lamps 6 px or more apart."""
    for j in range(0, deep, 2):
        u = j / deep
        long = 1 + int(round((wide - 1) * (0.35 + 0.65 * float(_hash(float(j), float(x), seed))) * (0.5 + 0.5 * u)))
        at = int(round(x - long / 2 + 2.2 * u * (float(_hash(float(j), 7.0 + x, seed)) - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * p / BEATS + j)))
        for i in range(long):
            if 0 <= at + i < N and top + j < N and float(_hash(float(j), x + 3.0, seed)) > 0.12:
                T.dot(at + i, top + j, ramp, whole(warm - 2.6 * u - 0.7 * (i in (0, long - 1) and long > 2), 2))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=1, bare=0.14, ramp='mt_spruce'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'mt_wood', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def house(T, x, foot, front=11, side=12, wall=8, rise=None, paint=('mt_white', 8.4), roof=('mt_steel', 5.0), door=('mt_red', 4.4), lit=False, light=0.0):
    """A plain gable house: its gable end, `front` px wide (odd), from column x, faces us in the sun; its long side runs `side` px to the left in shade under a plain roof. wall: the eaves' height; rise: the gable's height
    over them. Trim is the wall's own paint, never green, and windows are whole panes without bars. lit: lamplight in them."""
    rise = rise or front // 2 + 1
    eave, apex, mid = foot - wall + 1, foot - wall + 1 - rise, x + (front - 1) / 2
    half = (YY - apex) * (front / 2 + 0.5) / rise
    T.put((XX >= x - side) & (XX < x) & (YY >= eave) & (YY <= foot), paint[0], whole(paint[1] - 3.2 + light - 1.0 * (YY == eave), 1))
    T.put((XX >= x) & (XX < x + front) & (YY <= foot) & ((YY >= eave) | ((YY >= apex) & (np.abs(XX - mid) < half))), paint[0], paint[1] + light)
    T.put((YY >= apex) & (YY < eave) & (XX <= mid - half + 0.5) & (XX >= mid - half - side), roof[0], whole(roof[1] + light + 0.8 * (YY == apex) - 0.9 * ((YY - apex) % 3 == 2), 1))
    T.put((YY >= apex) & (YY < eave + 1) & (np.abs(np.abs(XX - mid) - half) < 0.75), roof[0], roof[1] - 2.6 + light)
    pane = ('mt_lamp', 7.6) if lit else ('mt_steel', 3.6)
    def window(a, b, w, h):
        for i in range(w):
            for j in range(h):
                T.dot(a + i, b + j, pane[0], pane[1] + (0.9 if i == w - 1 else 0))
    for i in range(2):
        for j in range(min(5, wall - 2)):
            T.dot(x + front - 4 + i, foot - j, door[0], door[1] + light + (i == 1))
    window(x + 2, eave + 1, 2, 3)
    if rise >= 5:
        window(int(mid), eave - 3, 1 + front % 2, 2)
    for a in range(x - side + 2, x - 2, 5):
        window(a, eave + 2, 2, 3)


def milky_way(T, pts, wide=7.0, ramp='mt_night', seed=12):
    """The Milky Way on a mt_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
    xs, _ = zip(*pts)
    d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / wide
    band = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    here = T.name == T.index(ramp)
    T.step = np.where(here, np.clip(T.step + whole(4.5 * np.clip(band, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if here[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}


PEOPLE_INK = [dict(h=('mt_bison', 1.0), s=('mt_skin', 7.0), z=('mt_skin', 5.6), c=('mt_butter', 6.6), d=('mt_butter', 4.6), t=('mt_denim', 2.6), q=('mt_denim', 1.8), u=('mt_white', 7.0)),
              dict(h=('mt_bison', 4.6), s=('mt_skin', 8.2), z=('mt_skin', 6.8), c=('mt_aqua', 6.2), d=('mt_aqua', 5.2), t=('mt_brush', 3.0), q=('mt_brush', 2.0), u=('mt_wood', 7.0)),
              dict(h=('mt_steel', 0.6), s=('mt_skin', 4.6), z=('mt_skin', 3.4), c=('mt_bloom', 7.6), d=('mt_bloom', 5.0), t=('mt_steel', 4.2), q=('mt_steel', 3.0), u=('mt_red', 5.0)),
              dict(h=('mt_wood', 4.4), s=('mt_skin', 7.6), z=('mt_skin', 6.2), c=('mt_red', 5.0), d=('mt_red', 3.4), t=('mt_wood', 4.0), q=('mt_wood', 3.0), u=('mt_steel', 2.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('mt_bison', 0.8 if skin[1] > 5 else 0.0), v=('mt_butter', 4.6), **wear), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 0.75), (14, 2.75), (19, 5.75), (24, 8.5)],
        peaks=(dict(sky_line=[(-4, 26), (0, 17), (2, 15), (4, 18), (8, 24)], foot=28, ridge=[(2, 15), (2, 19), (4, 23), (3, 28)], dark=3.4),
               dict(sky_line=[(17, 25), (20, 19), (23, 14), (25, 11), (27, 12), (29, 11), (32, 16), (36, 20), (42, 25)], foot=28, ridge=[(28, 11), (27, 14), (29, 18), (28, 23), (30, 28)],
                    spurs=(([(23, 16), (25, 20), (24, 28), (21, 28), (22, 21)], 4.0),), snow=(([(25, 13), (27, 15), (25, 19), (24, 17)], 8.2), ([(30, 16), (32, 19), (33, 24), (31, 22)], 4.6)), dark=3.0),
               dict(sky_line=[(-1, 26), (3, 20), (6, 14), (8, 10), (10, 5), (11, 4), (12, 7), (14, 11), (16, 15), (20, 21), (24, 26)], foot=29, ridge=[(11, 4), (11, 9), (9, 14), (12, 19), (10, 24), (12, 29)],
                    spurs=(([(7, 14), (8, 19), (6, 29), (3, 29), (5, 21)], 4.2), ([(15, 16), (18, 22), (19, 29), (16, 29), (15, 21)], 4.2)),
                    snow=(([(9, 11), (10, 14), (8, 18), (7, 17)], 8.6), ([(12, 13), (14, 17), (14, 22), (12, 19)], 4.6)), lit=7.0, dark=2.6)),
        valley=dict(foot=27, river=[(18, 31), (16, 34), (13, 36), (12, 39), (14, 42), (13, 45), (8, 48), (6, 51), (9, 54), (13, 57), (12, 60), (8, 62), (5, 66)], lake=[(13, 29.6), (16, 29.0), (24, 29.2), (25, 30.6), (19, 31.6), (14, 31)],
                    slopes=(([(-2, 24), (2, 24), (7, 26), (12, 28.5), (15, 29.5), (11, 31), (-2, 34)], 3.4, 4.8), ([(40, 23), (33, 24), (27, 26.5), (23, 29), (26, 31), (40, 31)], 3.0, 4.4),
                            ([(-2, 31), (2, 32), (6, 35), (8, 38), (5, 42), (4, 47), (1, 52), (0, 58), (-2, 60)], 0.8, 3.0), ([(26, 30), (22, 33), (20, 37), (19, 44), (30, 44)], 1.4, 3.2))),
        wall=[(20, 43), (19, 37), (21, 33), (21, 31), (27, 30), (27, 24), (29, 20), (36, 19), (36, 13), (39, 8), (44, 7), (46, 1), (49, -2), (67, -2), (67, 43)],
        shelves=([(20, 32), (23, 31), (28, 30)], [(28, 21), (31, 20), (37, 19)], [(38, 9), (41, 8), (45, 6)], [(55, 21), (59, 20), (64, 21)]), firs=((31, 19, 'M'), (34, 18, 'S'), (42, 7, 'M'), (23, 30, 'S'), (15, 54, 'S')),
        lower=[(13, 47), (14, 52), (17, 55), (18, 60), (22, 66), (67, 66), (67, 46)], road=(42, 49, 12, 24),
        faces=((-9, 0, 5.8), (23, 0.10, 2.8), (29, -0.12, 5.2), (34, 0.05, 3.4), (39, -0.10, 5.6), (43, 0.04, 3.6), (48, 0.0, 1.6), (54, 0.08, 3.4), (58, -0.06, 4.8), (61, 0.0, 2.4)),
        low=((-9, 0, 4.8), (12, 0.2, 2.4), (23, 0.14, 3.8), (28, -0.1, 2.0), (36, 0.12, 3.4), (43, 0, 1.6), (50, -0.12, 3.0), (55, 0.1, 1.8)),
        fall=[(52, -1, 1), (52, 7, 1), (50, 10, 2), (50.5, 18, 2), (52.5, 21, 2), (52, 30, 3), (51, 33, 3), (51, 42, 4)], spray=(51, 41), bus=(23, 45)),
    False: dict(
        sky=[(0, 1.25), (4, 1.75), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0), (33, 9.25)],
        peaks=(dict(sky_line=[(-9, 34), (-4, 27), (-1, 19), (2, 14), (3, 13), (4, 17), (7, 22), (9, 27), (13, 31), (17, 36)], foot=37, ridge=[(3, 13), (3, 18), (1, 22), (4, 28), (3, 37)],
                    spurs=(([(6, 23), (10, 30), (11, 37), (8, 37), (6, 30)], 4.2),), snow=(([(1, 18), (2, 22), (-1, 27), (-2, 25)], 8.4), ([(4, 20), (6, 24), (6, 30), (4, 27)], 4.6)), lit=7.0, dark=2.6),
               dict(sky_line=[(12, 35), (15, 31), (18, 28), (20, 27), (22, 28), (24, 27.5), (27, 31), (31, 34), (36, 37)], foot=37, ridge=[(23.5, 27), (22, 29), (24, 32), (23, 37)],
                    spurs=(([(18, 30), (20, 33), (19, 37), (16, 37), (17, 32)], 4.2),), snow=(([(20, 28), (21, 30), (19, 33), (18, 31)], 8.2), ([(25, 30), (27, 33), (27, 36), (25, 33)], 4.6)), dark=3.0)),
        valley=dict(foot=35, river=[(17, 39), (15, 42), (12, 44), (11, 47), (13, 50), (11, 53), (7, 55), (6, 58), (9, 61), (8, 66)], lake=[(12, 37.4), (15, 36.8), (22, 37.0), (23, 38.4), (17, 39.4), (13, 38.8)],
                    slopes=(([(-2, 33), (2, 33), (7, 34), (12, 36.5), (14, 37.5), (10, 39), (-2, 42)], 3.4, 4.8), ([(40, 32), (30, 33), (25, 35), (22, 37), (25, 39), (40, 39)], 3.0, 4.4),
                            ([(-2, 39), (2, 40), (6, 43), (7, 46), (4, 50), (3, 55), (0, 60), (-2, 64)], 0.8, 3.0), ([(26, 38), (22, 41), (20, 45), (19, 50), (30, 50)], 1.4, 3.2))),
        wall=[(20, 50), (19, 45), (21, 41), (21, 38), (27, 37), (27, 33), (30, 31), (38, 30), (39, 28.5), (50, 28), (51, 25), (53, 23), (54, 17), (54, 13), (57, 11), (57, 5), (59, 2), (59, -2), (67, -2), (67, 50)],
        shelves=([(20, 39), (23, 38), (28, 37)], [(29, 32), (33, 31), (39, 30)], [(54, 14), (56, 12.6), (58, 12)]), firs=((23, 37, 'S'), (15, 60, 'S')),
        lower=[(13, 54), (14, 59), (17, 62), (19, 67), (67, 67), (67, 53)], road=(49, 56, 12, 24),
        faces=((-9, 0, 5.8), (23, 0.10, 2.8), (29, -0.12, 5.2), (34, 0.05, 3.4), (39, -0.10, 5.4), (43, 0.04, 3.6), (48, 0.0, 1.8), (55, 0.08, 4.4), (60, 0.0, 2.6)),
        low=((-9, 0, 4.8), (12, 0.2, 2.4), (23, 0.14, 3.8), (28, -0.1, 2.0), (36, 0.12, 3.4), (43, 0, 1.6), (50, -0.12, 3.0), (55, 0.1, 1.8)),
        fall=[(62, 1, 1), (61.5, 12, 1), (59, 15, 2), (59, 25, 2), (57, 28, 2), (56, 33, 2), (53, 36, 3), (52, 40, 3), (52, 49, 4)], spray=(52, 48), bus=(23, 52)),
}


def valley(T, foot, slopes, lake, river, light=0.0):
    """The deep glacier valley far below: pale meadow on its flat floor, forest on both of its steep sides (slopes: (polygon, darkest step, lightest step), the far ones first), a lake at its head and a thread of river."""
    floor = YY > foot
    T.put(floor, 'mt_valley', whole(np.interp(YY, [foot, foot + 10, 64], [7.4, 6.6, 5.8]) + 0.8 * (vn(XX, YY * 1.6, 5.0, 3) - 0.5), 2))
    woods(T, floor & (vn(XX / 1.7, YY, 4.2, 8) > 0.62) & (YY > foot + 5), 3.4, 4.6)
    for x, y in along(river):
        T.dot(x, y, 'mt_teal', 7.2 + light)
    rough = 1.6 * (vn(XX, YY, 2.0, 4) - 0.5)
    for pts, a, b in slopes:
        on = poly(pts, rough)
        woods(T, on, a, b)
        T.step = np.where(on & ~np.roll(on, 1, axis=0), np.clip(T.step + 1.2, 0, 10), T.step)             # the sun on the crest
    T.put(poly(lake), 'mt_teal', 6.6)


def road(T, top, low, nose, bend):
    """The narrow shelf of the road, level along the wall, then round the nose of the cliff at the column `nose` and out of sight. top: the row where the wall above ends; low: the last row of the low stone guard wall on the outer edge; bend: the column where the curve begins."""
    u = np.clip((bend - XX) / (bend - nose), 0, 1)
    outer = np.round(low - 6.0 * (1 - np.sqrt(1 - u ** 2)))
    shelf = (XX >= nose) & (YY <= outer) & (YY >= top - 2)
    T.put(shelf, 'mt_rock', 6.2)
    T.put(shelf & (YY <= top), 'mt_rock', 4.4)
    up = outer - YY                                                      # rows above the guard wall's foot
    at = XX + 2.4 * vn(XX, 0 * XX, 4.0, 5)
    stone = np.floor(at / 4.6)
    joint = stone != np.roll(stone, 1, axis=1)
    T.put(shelf & (up < 4), 'mt_sandstone', whole(4.2 + 2.2 * _hash(stone, 0 * up, 4) - 0.8 * (up == 1), 1))
    T.put(shelf & (up < 3) & joint, 'mt_sandstone', 1.6)
    T.put(shelf & (up == 3), 'mt_sandstone', whole(7.6 - 1.2 * (_hash(stone, 9.0 + 0 * up, 4) > 0.6), 1))
    T.put(shelf & (up == 0), 'mt_rock', 1.6)
    return shelf & (up < 4)


def turf(T, pts, deep=2, seed=3):
    """A green ledge on the wall: ragged grass along hand-laid (column, row) points, hanging over in uneven tongues."""
    for x, y in along(pts, 12):
        hang = int(round(deep * float(vn(math.floor(x), 2.0, 1.7, seed)) ** 1.3))
        for j in range(-1, hang + 1):
            if j >= 0 or float(_hash(float(math.floor(x)), 4.0, seed)) > 0.45:
                T.dot(math.floor(x), y + j, 'mt_meadow', 6.0 if j < 0 else 4.6 - 1.3 * j)


AWAY = 12                                                               # the pose by which the bus is out of sight round the cliff
BACK = 20                                                               # the pose at which it comes in again at the right, on the same lap
IN = (36, 32, 28, 24, 20, 16, 12, 9, 6, 4, 2, 1)                          # how far it still has to go, pose by pose, easing to a walk beside the fall


def bus_at(P, p):
    """The bus at pose p: (left column, foot row, drawing), or None while it is round the far side."""
    x, foot = P['bus']
    if p < 5:
        return x, foot, 'side'
    if p < 8:
        return x - (2, 4, 7)[p - 5], foot, 'side'
    if p < AWAY:
        dx, dy, pose = ((-7, 1, 'turn'), (-9, 2, 'turn'), (-10, 3, 'tail'), (-9, 4, 'tail'))[p - 8]
        return x + dx, foot - dy, pose
    if p >= BACK:
        return x + IN[p - BACK], foot, 'side'
    return None


def cloud_shade(p, first=10, last=29):
    """The steps a small cloud's shadow takes from the valley and the far range as it slides over them, softly, between the poses `first` and `last`."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return 0 * XX
    return -1.7 * np.exp(-(np.abs((XX + 0.7 * (YY - 40) - (-26 + 92 * u)) / 13.0)) ** 2.6) * (0.8 + 0.4 * vn(XX, YY, 8.0, 2))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for q in P['peaks']:
        peak(T, **q)
    valley(T, **P['valley'])
    dim = cloud_shade(p) * (1 if art else np.clip((YY - 28) / 4, 0, 1))
    for n, much in (('mt_valley', 1.0), ('mt_teal', 0.6)):
        on = T.name == T.index(n)
        T.step = np.where(on, np.maximum(T.step + much * dim, np.minimum(T.step, 0.6)), T.step)
    top, low = P['road'][:2]
    wall = poly(P['wall'])
    crag(T, poly(P['lower']), P['low'], rust=1.0 * (XX > 21), seed=8)
    under = poly(P['lower']) & (YY > low) & (YY < low + 3)
    T.step = np.where(under, np.clip(T.step - 0.9, 0, 10), T.step)        # shade under the edge
    curb = road(T, *P['road'])
    kept = T.name.copy(), T.step.copy()
    R = Tones()                                                         # the wall above goes over the road and, later, over the bus
    crag(R, wall, P['faces'], light=-1.2 * ease((YY - top + 15) / 8.0))
    over(T, R)
    for pts in P['shelves']:
        turf(T, pts)
    for x, y, kind in P['firs']:
        fir(T, x, y, kind)
    uncross(T)                                                           # the still picture only: over moving figures it would eat pixels out of them
    threads(T, P['fall'], p)
    at = bus_at(P, p)
    if at:
        x, foot, pose = at
        B = Tones()
        wide = len(BUS[pose][0])
        for i in range(-1, wide):
            B.dot(x + i, foot, 'mt_rock', 2.4)
            B.dot(x + i + 2, foot - 1, 'mt_rock', 2.4)
        bus(B, x, foot, pose, wave=0 if 4 < p < 26 else 2 if p in (1, 2, 29, 30) else 1)
        over(T, B, ~wall if pose == 'tail' else None)
        near = curb & (XX < P['road'][3])                                # round the bend the guard wall stands in front of the wheels
        T.name[near], T.step[near] = kept[0][near], kept[1][near]
    x, y = P['spray']
    sway = math.sin(2 * math.pi * p / BEATS)
    puffs = [(x, y, 5.0, 3.0, 1.0), (x - 1.5 + sway, y - 3, 6.0, 4.6, 0.75)]
    q = (p + 8) % BEATS                                                 # a breath of it drifts over the bus and wears away
    if q < 16:
        puffs.append((x - 4 - 1.5 * q, y - 5 - 0.5 * q, 7 + 0.4 * q, 3.8, 0.62 * math.sin(math.pi * (q + 1) / 17)))
    spray(T, puffs)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mountain')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('mt_')}
    skies = {'morning': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
