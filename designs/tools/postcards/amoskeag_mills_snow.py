"""amoskeag-mills-snow: two friends on either side of a roaring river talk with their hands, a mug and a fogged window, before the long brick mills of Manchester, New Hampshire, in the snow; on a 64x64 LED panel.

The picture. We stand on a footbridge over the Merrimack at dusk. A long brick mill runs away to the left, four floors of tall windows with unlike groups of them lit, a stair tower with a plain cap standing out of it. In front of it the black river bends over a wide uneven ledge and goes down white between dark rocks. At the right a wing of the mill
stands close to the bridge, with one big window.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Someone in a red hat drinks the last of a mug on the bridge and turns it over: empty. The friend in the window holds up another: more? With the falls between them the one in the red hat only cups an ear. So the friend breathes on the glass and draws a cup in the fog, with a handle and steam. Yes!
A deep nod, a run along the bridge, a door's light on the snow; a dark pot tips over the mug, and the red hat comes back along the bridge with steam rising from it.

How the loop closes. The empty mug that starts the story is the full one that ends it: the walk back ends in the place and pose of frame 0, and that mug is drunk next. The friend is back in place and holds a mug again; the breath on the glass has faded. The white of the falls runs down 32 rows a loop, a whole number of its repeats, and so do the
mist, the foam and the snow.

The face. The long front is lower, to stay under row 28, and only its stair tower rises past the clock, in the columns left of it. The clock and date stand on still dusk sky with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (the Library of Congress survey of the Amoskeag Millyard, encyclopedia articles on the falls and the company, a Boston newspaper on Mill No. 3). The mills were built from 1838 to 1915 and lined both banks for more than a mile. Mill No. 3 was enlarged to 440 feet, about 134 m, and five floors; Mill No. 11 was 900 feet long, about 274 m. The
river falls about 50 feet, 15 m, within a quarter mile. The buildings now hold offices, homes, a university's rooms and restaurants.

Sizes. The front stands 31 rows tall where it meets the wing; if that is 20 m, 1.5 px to the metre. The people are drawn at about 30 px to the metre, the friend a little smaller. The falls drop about 11 rows.

Where it departs from them. A dam crosses the river there today, and no footbridge passes this close to it. The wing and the bridge are invented; the front is no portrait of one mill, and a clock tower that one of them has is left out. Four floors are drawn, so that the windows stay tall. A run to the kitchen and back takes three seconds.

New here: nh_camel; `along`, `rows_of`, `bays` and `front` (a long front in slight perspective with lights set by hand), `tower`, `chutes` and `falls` (water that strikes a shelf), `boulders`, `wing`, `friend`, `red`, `mug`, the drawn `CUP`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'amoskeag-mills-snow'
FRAMES, SPEED = 48, 200
META = {"title": "The Millyard", "category": "creative",
        "description": "The falls roar past the long brick mills of Manchester, New Hampshire, in the snow, so a friend at a lit window draws a cup on the fogged glass: come in for a refill. "
                       "#newhampshire #winter #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nh_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'nh_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'nh_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'nh_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'nh_granite': pk.make_ramp(['#1C2034', '#393D50', '#5E606C', '#888788', '#B8B0A6', '#E6DCCA']),
    'nh_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'nh_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),
    'nh_millbrick': pk.make_ramp(['#26122A', '#4C2434', '#783A3C', '#A25C4C', '#CC9074', '#F0CCAC']),
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'nh_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'nh_owl': pk.make_ramp(['#2C2836', '#5C5864', '#9698AA', '#CACDD8', '#ECEAE6', '#FFFCF2']),
    'nh_moose': pk.make_ramp(['#120E16', '#2A1E22', '#48342C', '#705440', '#A28668', '#D8C2A2']),
    'nh_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'nh_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'nh_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'nh_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'nh_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'nh_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    'nh_camel': pk.make_ramp(['#2E1C30', '#5A3C3C', '#8E6648', '#BE9664', '#E2C694', '#FAECCC']),
    # ==== from Illinois (il_*), unchanged but for the name
    'nh_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'nh_seasmoke': pk.make_ramp(['#33496E', '#566C90', '#8088A8', '#B79CAE', '#E8B8B2', '#FFE4CC']),
    'nh_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'nh_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'nh_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'nh_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'nh_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'nh_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'nh_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'nh_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'nh_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nh_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'nh_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'nh_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'nh_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'nh_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'nh_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nh_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'nh_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'nh_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'nh_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nh_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nh_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'nh_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'nh_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'nh_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nh_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'nh_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'nh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'nh_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nh_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nh_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'nh_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'nh_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'nh_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nh_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'nh_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nh_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'nh_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nh_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'nh_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nh_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'nh_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'nh_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nh_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nh_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nh_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'nh_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'nh_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nh_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nh_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nh_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'nh_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk',
        'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater', 'nh_snow', 'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')
        # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the two people: heads drawn looking right, with five rows of skin (brow, eye, nose, mouth, chin); forehead, mouth and chin end on one column, the nose one ahead
# h hat, g its ribs, H its shaded side, b band, o bobble; r R hair; s l S skin, lit, shaded; k eye; x a shut lid; n nose; m mouth
SIDE = {True: ['.rrssll..',
               '.rrsskl..',
               '..rsslln.',
               '..rsslm..',
               '...Ssll..',
               '...SSs...'],
        False: ['.rsslll.',
                '.rrsskl.',
                '..rsllln',
                '..Rsslm.',
                '...Ssll.']}
HAT = {True: ['...oo....', '...oO....', '.hghghH..', '.hghghH..', '.bbbbbB..'], False: ['...oo...', '...oO...', '.hghghH.', '.hghghH.', '.bbbbbB.']}
BOB = ['..rrrr..', '.rrccrr.', '.rrsslr.']                       # the friend's own hair, cut to the jaw
JAW = ['.rrsskl.', '.rrsllln', '.rrRslm.', '..RRsll.']
WHO = {'red': dict(skin=3.6, hair=('nh_hair', 2.6), dark=('nh_hair', 1.8), hat=('nh_cloth_red', 4.6), band=('nh_cloth_red', 3.4), coat=('nh_camel', 5.2), scarf=('nh_paint_blue', 3.4)),
       'friend': dict(skin=6.6, hair=('nh_hair', 1.4), dark=('nh_hair', 0.8), hat=('nh_hair', 1.0), band=('nh_hair', 1.0), coat=('nh_paint_blue', 3.4), scarf=('nh_paint_blue', 2.4))}


def ink(who):
    W = WHO[who]
    s, (a, v), (c, u) = W['skin'], W['hat'], W['band']
    return dict(s=('nh_skin', s), l=('nh_skin', s + 0.7), S=('nh_skin', s - 0.8), n=('nh_skin', s + 1.2), m=('nh_skin', s - 1.6), x=('nh_skin', s - 2.4), k=('nh_hair', 0.0), r=W['hair'], R=W['dark'],
                c=(W['hair'][0], W['hair'][1] + 1.6), h=(a, v), g=(a, v + 0.8), H=(a, v - 1.2), b=(c, u), B=(c, u - 1.0), o=(W['scarf'][0], W['scarf'][1] + 3.4), O=(W['scarf'][0], W['scarf'][1] + 1.8))


def head(T, small, who, x, top, turn, glad=False, shut=False):
    """x: the head's middle column; top: its first row; turn: -1 looks left, 1 right."""
    if who == 'red':
        rows = HAT[not small] + SIDE[not small]
    else:
        rows = BOB + JAW
    rows = [r.replace('k', 'x') for r in rows] if shut else list(rows)
    if glad:                                               # a closed line in the skin's own shade
        rows = [r[:r.index('m') - 1] + 'm' + r[r.index('m'):] if 'm' in r else r for r in rows]
    T.sprite(rows, x - len(rows[0]) // 2 + (1 if turn < 0 else 0), top + len(rows) - 1, ink(who), flip=turn < 0)


def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def sleeve(T, who, a, b, c, r, by=0.4):
    """An arm from the shoulder a over the elbow b to the wrist c, lit on top."""
    on = limb(a, b, r + 0.2, r) | limb(b, c, r, r - 0.25)
    name, v = WHO[who]['coat']
    T.lift(shifted(on, 0, 1) & ~on & T.isa(name), -1.2)
    T.put(on, name, v + by)
    T.lift(on & ~shifted(on, 0, 1), 0.6)
    T.lift(on & ~shifted(on, 0, -1), -1.2)


BONE = {'red': 4.6, 'friend': 4.5}                       # upper arm and forearm of the walker and of anybody in the window: one length each in every pose


def arm(T, who, sh, hand, r, s, by=0.4, bone=BONE['red'], back=False):
    """An arm of two equal bones from the shoulder to the middle of a hand; s: the way the body faces. The elbow hangs under the line between them, or goes behind the body when back."""
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone:
        raise ValueError(f'{who}: a hand {d:.1f} px from the shoulder, but the arm is {2 * bone} long')
    out = np.sqrt(bone ** 2 - d * d / 4)
    side = -s * np.sign(-dy) if back else (1 if dx > 0 else -1)
    e = ((sh[0] + hand[0]) / 2 - side * dy / d * out, (sh[1] + hand[1]) / 2 + side * dx / d * out)
    k = 1 - 0.9 / bone                                       # the sleeve ends where the hand begins
    sleeve(T, who, sh, e, (e[0] + (hand[0] - e[0]) * k, e[1] + (hand[1] - e[1]) * k), r, by)


def mug(T, x, y, s, way='up'):
    """A teal mug whose middle is at (x, y): upright, tipped to a mouth, or upside down; s: the side its handle is not on."""
    x, y = int(round(x)), int(round(y))
    rows = {'up': ['aaaa.', 'bbbcd', 'bbbcd', 'bbbcd', 'bbcc.'], 'down': ['bbcc.', 'bbbcd', 'bbbcd', 'bbbcd', 'aaaa.'], 'tip': ['.abb.', 'abbbc', 'abbbcd', '.bbcd', '..cc.']}[way]
    n = 'nh_cloth_teal'
    T.sprite(rows, x - 2, y + 2, dict(a=(n, 8.0), b=(n, 5.6), c=(n, 4.4), d=(n, 3.6)), flip=s < 0)


# ---- the plan of each version

# sky: (row, step) on nh_dusk; wing: the first column of the near wing; eave, foot, level: the rows of the long front's eaves and foot where it meets the wing, and of our eye; pitch: columns to a window bay there; tower: first and last column and top row of the stair tower;
# roof: the wing's eaves; pane: the big window's columns and rows; lip, base: (column, row) lines of the falls; rail: the first row of the snow on the footbridge's parapet; red: the column and the hat's top row of the one with the red hat; mate: the friend's column and hair's top row
PLAN = {
    True: dict(sky=[(0, 2.0), (8, 3.6), (20, 6.6)], wing=44, eave=8.0, foot=39.0, level=30.0, pitch=4.0, tower=(15, 21, 4), roof=2, pane=(47, 61, 19, 36),
               lip=[(0, 43), (9, 42.4), (18, 43.4), (27, 42.6), (36, 43.6), (45, 44.4), (64, 45)], base=[(0, 54), (14, 53.4), (30, 54.4), (46, 55), (64, 56)], rail=58, red=(13, 35), mate=(57, 23)),
    False: dict(sky=[(0, 2.0), (16, 3.0), (25, 4.2), (31, 6.4)], wing=44, eave=28.0, foot=42.0, level=36.0, pitch=3.4, tower=(1, 7, 14), roof=27, pane=(47, 61, 33, 47),
                lip=[(0, 44), (9, 43.4), (18, 44.4), (27, 43.6), (36, 44.6), (45, 45.4), (64, 46)], base=[(0, 54), (14, 53.4), (30, 54.4), (46, 55), (64, 56)], rail=59, red=(13, 38), mate=(57, 35)),
}
FAR = 72.0                                                  # columns left of the panel at which the long front would vanish
STOREYS = 4
# the lights of the long front, floor by floor from the top, the nearest bay first: w a warm room, p a paler one, d a dim one, h a blind half down, . dark
LIGHTS = ['..wpw....d..pwww....d.....w.',
          'h....ww.w......wwpw....d..w.',
          '.pw......dww..p.....www..p..',
          'w..dp.pw.....w..dw......pw..']


def along(x, art):
    """The scale of the long front at a column, 1 where it meets the wing."""
    return (np.asarray(x, float) + 0.5 + FAR) / (PLAN[art]['wing'] + FAR)


def rows_of(x, art):
    """The rows of the eaves and of the foot of the long front at a column."""
    P, q = PLAN[art], along(x, art)
    return P['level'] - (P['level'] - P['eave']) * q, P['level'] + (P['foot'] - P['level']) * q


def bays(art):
    """The long front's bays from the wing outwards: (number, middle column, columns wide)."""
    P, out = PLAN[art], []
    K = (P['wing'] + FAR) / P['pitch']
    for i in range(30):
        x = (P['wing'] + FAR) / (1 + (i + 0.55) / K) - FAR
        if x < -1:
            break
        out.append((i, x - 0.5, P['pitch'] * float(along(x, art)) ** 2))
    return out


def glassy(kind):
    """The tone of a window of the long front: (ramp, step at the top, step below)."""
    return {'w': ('nh_window', 6.2, 5.4), 'p': ('nh_window', 7.6, 6.8), 'd': ('nh_window', 3.6, 3.2), 'h': ('nh_window', 2.6, 6.2), '.': ('nh_glass', 1.6, 1.0)}[kind]


def front(T, art):
    """The long mill: brick under a snowy eave, tall windows floor above floor, lit here and there, and it runs away to the left."""
    P = PLAN[art]
    top, foot = rows_of(XX, art)
    top, foot = np.round(top), np.round(foot)
    wall = (XX < P['wing']) & (YY >= top) & (YY <= foot)
    v = (YY - top) / np.maximum(foot - top, 1)
    T.put(wall, 'nh_millbrick', whole(3.7 + 0.9 * v + 0.9 * (vn(XX / 2.4, YY / 1.2, 1.0, 11) - 0.5) - 0.5 * (XX < 14), 2))
    T.put(wall & (YY == top + 1), 'nh_millbrick', 2.2)       # the shade under the eaves
    for i, x, w in bays(art):
        c = int(round(x))
        a, b = (float(r) for r in rows_of(c, art))
        for k in range(STOREYS):
            h = (b - a) / STOREYS
            y0, y1 = int(round(a + h * (k + 0.34))), int(round(a + h * (k + 0.92)))
            kind = LIGHTS[k][i % len(LIGHTS[k])]
            n, up, low = glassy(kind)
            if kind == '.' and (w < 2.4 or not art):         # far off, dark panes sink into the brick
                n, up, low = 'nh_brickshade', 1.8, 1.4
            wide = 2 if w > 2.9 and art else 1
            on = box(c, y0, c + wide - 1, y1 - 1) & wall
            T.put(on, n, up)
            T.put(on & (YY > y0 + (0 if y1 - y0 < 4 else 1)), n, low)
            if y1 - y0 > 3:
                T.put(box(c, y1, c + wide - 1, y1) & wall, 'nh_snowshade', 4.6 if (i * 3 + k) % 4 else 3.6)       # snow on the sill
    snow = (XX < P['wing']) & (YY <= top) & (YY >= top - 1)
    T.put(snow, 'nh_snowshade', whole(6.6 - 1.4 * (YY == top), 4))


def tower(T, art):
    """The stair tower: it stands out from the front, with a plain low cap under snow and a few narrow windows that climb with the stairs."""
    x0, x1, y0 = PLAN[art]['tower']
    foot = float(rows_of((x0 + x1) / 2, art)[1])
    on = box(x0, y0, x1, round(foot) + 1)
    T.put(on, 'nh_millbrick', whole(4.5 + 0.6 * (YY - y0) / 30 + 0.7 * (vn(XX / 2.4, YY / 1.2, 1.0, 12) - 0.5), 2))
    T.put(on & (XX <= x0 + 1), 'nh_millbrick', 2.6)
    T.put(on & (YY <= y0 + 1), 'nh_millbrick', 2.4)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1), 'nh_snowshade', 5.0)
    T.put(box(x0, y0 - 2, x1, y0 - 2), 'nh_snowshade', 6.4)
    T.put(box(x0 + 2, y0 - 3, x1 - 1, y0 - 3), 'nh_snowshade', 6.8)
    for i, y in enumerate(range(y0 + 4, int(foot) - 3, 7)):
        c = x0 + 3 + (i % 2)
        T.put(box(c, y, c, y + 2), 'nh_window', 6.0 if i % 3 != 1 else 3.2)


def upriver(T, art):
    """The black river between the mills' foot and the lip of the falls, a white bank, and the windows' light on the water in broken level dashes."""
    P = PLAN[art]
    foot = np.round(rows_of(XX, art)[1])
    lip = np.round(curve(P['lip'], XX))
    on = (YY > foot) & (YY <= lip) & (XX < P['wing'])
    T.put(on, 'nh_blackriver', whole(4.6 + 0.8 * (vn(XX / 9.0, YY, 1.0, 21) - 0.5), 4))
    T.put(on & (YY == foot + 1), 'nh_snowshade', whole(4.6 + 1.2 * (vn(XX / 4.0, YY, 1.0, 22) - 0.5), 4))
    gold = (vn(XX / 2.6, YY * 3.1, 1.0, 26) > 0.74) & on & (YY > foot + 2) & (YY % 2 == 0) & (np.abs(XX - 17) > 6)    # none before the face
    gold = gold & (shifted(gold, 1, 0) | shifted(gold, -1, 0))
    T.put(gold, 'nh_citywater', 7.0)


# where the water comes over: (first column, last column, rows its lip lies under the line, share of the drop at which it strikes a shelf, rows its foot lies nearer to us, columns it leans to the right by its foot)
CHUTES = [(-3.0, 3.6, 1.0, 0.55, 0.6, 2.0), (3.6, 11.0, 0.0, 0.34, 0.0, -1.0), (11.0, 14.6, 1.6, 0.50, 0.4, 0.4), (14.6, 24.4, 0.4, 0.62, 1.0, 1.6), (24.4, 31.0, 2.2, 0.40, 0.0, 0.0), (31.0, 38.0, 0.0, 0.40, 1.2, -1.6), (38.0, 47.0, 0.8, 0.62, 0.6, -1.0)]


def chutes(art):
    """For every pixel: the row of the lip, whether water comes over there, where it strikes a shelf, the row of its foot and the column its water came from."""
    lip, base = curve(PLAN[art]['lip'], XX), curve(PLAN[art]['base'], XX)
    line = lip.copy()
    wet, step, foot, src = np.zeros((N, N), bool), np.full((N, N), 0.5), base.copy(), XX.copy()
    down = np.clip((YY - line) / (base - line), 0, 1.2)
    for a, b, o, st, near, lean in CHUTES:
        x = XX + 0.5 - lean * down ** 1.5
        spread = 0.9 * down + 1.5 * (vn(XX, YY, 2.2, 35) - 0.5)       # it widens as it falls, with ragged sides
        on = (x >= a - spread) & (x < b + spread)
        lip = np.where(on, line + o, lip)
        wet, step, foot, src = wet | on, np.where(on, st, step), np.where(on, base + near, foot), np.where(on, x, src)
    return np.round(lip), wet, step, np.round(foot), src


def falls(T, art, p):
    """The falls over a wide uneven ledge: black water bends over the lip, tears, strikes a shelf and bursts into white, with bare wet rock between the chutes; the white moves down a row a pose."""
    lip, wet, step, foot, src = chutes(art)
    line = np.round(curve(PLAN[art]['lip'], XX))
    T.put((YY >= line) & (YY <= foot), 'nh_granite', whole(1.2 + 2.6 * (vn(XX / 3.4, (YY - 0.3 * XX) / 1.8, 1.0, 31) - 0.5), 2))
    T.put((YY == line) & ~wet, 'nh_snowshade', 6.0)
    on = wet & (YY >= lip) & (YY <= foot)
    v = (YY - lip) / np.maximum(foot - lip, 1)
    shelf = step + 0.28 * (vn(src, 0 * YY, 2.6, 45) - 0.5)
    strand = 0.6 * vn(src, 0.12 * YY, 1.7, 42) + 0.4 * _hash(np.floor(src + 0.5), 0, 43)
    streak = pvn((YY - p) / 4.0, src / 1.3, 8, 41)          # runs down 32 rows a loop: one round of its eight cells
    above = 0.3 + 3.6 * strand + 1.6 * v / shelf            # thin and grey over the lip
    below = 2.9 + 3.4 * (strand - 0.3) - 1.2 * np.clip((v - shelf) / (1 - shelf + 0.01), 0, 1) * (strand < 0.45)
    st = np.where(v < shelf - 0.06, above - 0.8, below + 1.1 * (np.abs(v - shelf) < 0.09)) + 1.4 * (streak - 0.5)
    T.put(on, 'nh_foam', whole(np.clip(st, 0.0, 6.0), 4))
    T.put(on & (YY <= lip), 'nh_blackriver', whole(6.6 + 0.8 * (strand - 0.5), 4))


# boulders in the falls and at their foot: middle column, rows below the base line, half width, height
ROCKS = [(11.6, 0.4, 3.0, 3.4), (43.6, 2.6, 4.6, 4.0), (37.0, 3.0, 3.0, 1.8), (22.6, 3.0, 3.4, 1.6)]


# the rocks that part the falls, as corners (column, share of the drop)
ISLES = [[(26.0, -0.04), (30.8, -0.08), (31.6, 0.18), (30.0, 0.30), (27.0, 0.22)],
         [(21.8, 1.12), (22.6, 0.78), (24.6, 0.74), (25.0, 0.52), (29.4, 0.44), (29.8, 0.62), (32.0, 0.68), (32.4, 0.54), (35.6, 0.58), (36.0, 0.84), (38.2, 0.90), (38.6, 1.12)]]


def boulders(T, art):
    lip, base = PLAN[art]['lip'], PLAN[art]['base']
    for i, pts in enumerate(ISLES):
        on = poly([(x, float(curve(lip, x)) + v * float(curve(base, x) - curve(lip, x))) for x, v in pts])
        T.put(on, 'nh_granite', whole(1.6 - 0.10 * (XX - 29) + 2.2 * (vn((XX - 0.2 * YY) / 1.7, (YY + 0.2 * XX) / 3.4, 1.0, 34 + i) - 0.5), 2))
        cap = on & ~shifted(on, 0, 1)
        cap = cap & (shifted(cap, 1, 0) | shifted(cap, -1, 0))
        T.put(cap, 'nh_snowshade', whole(6.4 - 0.1 * (XX - 28), 4))
        under = shifted(cap, 0, 1) & on & shifted(cap, 1, 1) & shifted(cap, -1, 1)
        T.put(under, 'nh_snowshade', 4.6)
    for i, (x, dy, w, h) in enumerate(ROCKS):
        foot = float(curve(PLAN[art]['base'], x)) + dy
        side = np.where(XX < x + 0.3 * w, 0.8, 1.7)              # a long back and one steep flank
        r = np.abs((XX - x - 0.3 * w) / w * side) ** 2.6 + (np.maximum(foot - YY, 0) / h) ** 2.2 + 0.5 * (vn(XX, YY, 2.0, 60 + i) - 0.5)
        on = (r < 1) & (YY <= foot)
        T.put(on, 'nh_granite', whole(0.9 - 0.9 * (XX - x) / w + 0.8 * (vn(XX, YY, 2.0, 70 + i) - 0.5), 2))
        T.put(on & ~shifted(on, 0, 1 if h < 5 else 2) & (XX < x + 0.6 * w), 'nh_snowshade', whole(6.2 - 1.0 * (XX - x) / w, 4))


def pool(T, art, p):
    """White water heaped under the falls, torn open by black as it comes to us."""
    base = np.round(curve(PLAN[art]['base'], XX))
    d = YY - base
    n = pvn((XX + p) / 4.0, YY / 1.3, 8, 83)
    T.put(d > -1, 'nh_blackriver', whole(5.4 + 1.6 * (n - 0.5), 4))
    T.put((d > -3 + 4 * vn(XX, 0 * YY, 3.0, 85)) & (n > 0.24 + 0.07 * d), 'nh_foam', whole(np.clip(4.4 + 2.4 * (n - 0.5) - 0.5 * d, 1.4, 6), 4))


def wing(T, art):
    """The near wing, close to the bridge: one brick wall with a snowy eave, a stone foot, and the big window."""
    P = PLAN[art]
    w, y0, base = P['wing'], P['roof'], P['rail']
    x0, x1, a, b = P['pane']
    wall = box(w, y0, 63, base)
    T.put(wall, 'nh_millbrick', whole(3.5 + 0.8 * (YY - y0) / 40 + 0.5 * (vn(XX / 3.0, YY / 1.1, 1.0, 13) - 0.5), 2))
    T.lift(wall & (np.mod(YY, 3) == 0) & (vn(XX / 2.2, YY * 5.3, 1.0, 15) > 0.55), -0.6)
    T.put(wall & (XX == w), 'nh_millbrick', 5.0)
    T.put(wall & (YY <= y0 + 1), 'nh_millbrick', 2.2)
    T.put(box(w - 1, y0 - 1, 63, y0 - 1), 'nh_snowshade', 5.0)
    T.put(box(w - 1, y0 - 2, 63, y0 - 2), 'nh_snowshade', 6.8)
    stone = box(w, b + 6, 63, base)
    T.put(stone, 'nh_granite', whole(2.7 + 1.8 * (_hash(np.floor((XX + 3.0 * np.floor(YY / 3)) / 6), np.floor(YY / 3), 14) - 0.5), 2))
    T.lift(stone & (np.mod(YY, 3) == 0), -0.6)
    T.put(box(w, b + 6, 63, b + 6), 'nh_snowshade', whole(4.8 + 1.0 * (vn(XX, YY, 4.0, 16) - 0.5), 4))
    if art:                                                  # the floor above: a dark window with its blind half down
        T.put(box(x0 + 1, y0 + 4, x1 - 1, a - 6), 'nh_glass', 1.4)
        T.put(box(x0 + 1, y0 + 4, x1 - 1, y0 + 6), 'nh_wool', 2.6)
        T.put(box(x0, a - 5, x1, a - 5), 'nh_snowshade', 5.8)
    T.put(box(x0 - 1, a - 1, x1 + 1, b), 'nh_millbrick', 2.4)
    T.put(box(x0, a - 2, x1, a - 2), 'nh_millbrick', 5.6)   # the arch over it
    room = box(x0, a, x1, b)
    T.put(room, 'nh_window', whole(6.6 - 0.10 * np.hypot(XX - x1 + 3, (YY - a - 2) * 1.3), 2))
    T.put(box(x0 - 1, b + 1, x1 + 1, b + 1), 'nh_snowshade', 7.4)
    T.put(box(x0 - 1, b + 2, x1 + 1, b + 2), 'nh_snowshade', 5.0)


def shelf(T, art):
    """A shelf of books at the back of the friend's room."""
    x0, x1, a, b = PLAN[art]['pane']
    T.put(box(x0, a + 4, x0 + 5, a + 4), 'nh_timber', 4.6)
    for x, h, v in ((x0 + 1, 3, 3.6), (x0 + 3, 2, 4.6), (x0 + 4, 3, 2.8)):
        T.put(box(x, a + 4 - h, x, a + 3), ('nh_cloth_rust', 'nh_greens', 'nh_cloth_plum')[x % 3], v)


def parapet(T, art):
    """The footbridge's low wall in front of us, with snow on it."""
    y = PLAN[art]['rail']
    lay = np.round(0.6 * vn(XX / 6.0, 0 * YY, 1.0, 51))
    T.put(YY >= y, 'nh_timber', whole(2.6 + 0.8 * (vn(XX / 7.0, YY * 2.0, 1.0, 52) - 0.5), 2))
    T.put((YY >= y - lay) & (YY <= y + 1), 'nh_snowshade', whole(6.6 - 1.3 * (YY == y + 1), 4))


STILL = {}


def still(art):
    if art not in STILL:
        T = Tones()
        T.put(YY >= 0, 'nh_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        front(T, art)
        tower(T, art)
        upriver(T, art)
        STILL[art] = T
    return STILL[art]


# ---- the story

OUT = {17: 17, 18: 29, 19: 35, 20: 44, 21: 55, 22: 70}      # the columns of the red hat as it runs in, and on the way back
BACK = {26: 70, 27: 61, 28: 44, 29: 35, 30: 23}


def tale(art, p):
    """Who does what at pose p."""
    P = PLAN[art]
    x, top = P['red']
    n = top + (11 if art else 10)                            # the neck's row
    r = dict(x=x, n=n, turn=1, nod=0, glad=False, shut=False, hand=(x + 8, n + 4), mug='up', full=True, ear=False, drop=None)
    mx, mt = P['mate']
    f = dict(x=mx, turn=-1, hand=(mx - 5, mt + 11), glad=False, shut=False, mug=True, lift=0)
    fog, drawn, door, inside = 0.0, 0, 0.0, None
    if p in (0, 1, 31):
        r['glad'] = f['glad'] = True
    elif p in (2, 3):                                        # the last of the cup
        r.update(hand=(x + 5, n - 1), mug='tip', shut=True)
    elif p <= 6:                                             # empty
        r.update(hand=(x + 9, n + 1), mug='down', full=False, drop={4: 4, 5: 7}.get(p))
    elif p <= 9:                                             # the friend holds up a mug: more?
        r.update(full=False)
        f.update(hand=(mx - 6, mt + 4))
        if p >= 8:
            r.update(ear=True, nod=1)
    elif p <= 13:                                            # what? a breath on the glass, and a finger draws a cup
        r.update(full=False, ear=p <= 12, nod=int(p <= 12))
        fog, drawn = min(1.0, 0.5 * (p - 9)), max(0, p - 10)
        f.update(x=mx + 2, hand=(mx - (2, 6 if art else 4, 5 if art else 4, 0)[p - 10], mt + (12, 10, 7, 12)[p - 10]), mug=False)
    elif p <= 16:                                            # oh! yes
        r.update(full=False, glad=True, nod=(0, 2, 0)[p - 14], shut=p == 15, hand=(x + 7, n - 2) if p != 15 else (x + 8, n))
        fog, drawn = 1.0, 3
        f.update(x=mx + 2, glad=True, mug=False, hand=(mx, mt + 12))
    elif p in OUT:
        c = OUT[p]
        r.update(x=c, full=False, glad=True, hand=(c + 8, n + 2), nod=p % 2)
        fog, drawn = max(0.0, 1.0 - 0.25 * (p - 17)), 3 if p < 19 else 0
        f.update(mug=False, hand=(mx - 3, mt + 12), glad=True)
        door = {20: 0.5, 21: 1.0, 22: 1.0}.get(p, 0.0)
    if p in BACK:
        c = BACK[p]
        r.update(x=c, turn=-1, glad=True, hand=(c - 7, n + 5) if p % 2 or not art else (c - 8, n + 4), nod=p % 2)
        door = {26: 1.0, 27: 1.0, 28: 0.5}.get(p, 0.0)
    if 22 <= p <= 25:
        r['x'] = 90
        door = {22: 1.0, 23: 0.5, 25: 0.5}.get(p, 0.0)
        inside = p
        f.update(x=mx - 8, turn=1, hand=(mx - 5, mt + 9), glad=True, mug=False)
    return r, f, dict(fog=fog, drawn=drawn, door=door, inside=inside)


def breath(im, T, x, y, art, p, big=1.0):
    """Steam over a full mug: one thin leaning wisp."""
    for j in range(int(5 * big)):
        c = int(round(x + 0.9 * np.sin((j + p) * np.pi / 2) + 0.3 * j))
        r = int(round(y - 3 - j))
        if 0 <= c < N and 0 <= r < N:
            a = 0.62 * (1 - j / (5.0 * big + 1))
            im[r, c] = im[r, c] * (1 - a) + a * np.array(rgb(pk.shade('nh_steam', 8.6)), float)


# the cup a finger wipes clear in the fogged glass, stroke by stroke: its bowl, its rim and handle, its steam
CUP = [['#####', '#####'], ['#####', '#####', '#####', '#####', '#####'], ['..#....', '.#.....', '..#....', '.......', '#####..', '#######', '#####.#', '#######', '#####..']]


def friend(T, art, f, who='friend'):
    """Somebody in the big window, cut off by the sill."""
    P = PLAN[art]
    x0, x1, a, b = P['pane']
    x, top, s = f['x'], P['mate'][1], f['turn']
    M = Tones()
    n = top + (7 if who == 'friend' else 9)
    name, v = WHO[who]['coat']
    body = poly([(x - 2, n), (x + 3, n), (x + 4.6, n + 2), (x + 5, n + 12), (x - 4, n + 12), (x - 3.6, n + 2)])
    M.put(body, name, whole(v + 0.5 * (XX * -s > x * -s), 2))
    M.put(box(x - 2, n, x + 2, n), WHO[who]['scarf'][0], WHO[who]['scarf'][1])
    head(M, True, who, x, top, s, f['glad'], f['shut'])
    if f['mug']:
        mug(M, f['hand'][0] + s, f['hand'][1] - 1, s)
    hx, hy = (int(round(c)) for c in f['hand'])
    arm(M, who, (x + 0.6, n + 3.0), (hx + 0.5, hy + 0.5), 1.25, s, bone=BONE['friend'])
    M.put(box(hx, hy, hx + 1, hy + 1), 'nh_skin', WHO[who]['skin'] + 0.4)
    on = (M.step >= 0) & box(x0, a, x1, b)
    for i, nm in enumerate(M.names):
        T.put(on & (M.name == i), nm, M.step)


def red(T, art, r):
    """The one with the red hat on the footbridge, behind its parapet."""
    x, s = r['x'], r['turn']
    n = r['n'] + (r['nod'] if abs(x - PLAN[art]['red'][0]) > 2 else 0)
    k = 1.0 if art else 0.9
    name, v = WHO['red']['coat']
    w = 5.6 * k
    if r['ear']:
        arm(T, 'red', (x - 2.5, n + 4), (x - 2.6, n - 4), 1.5 * k, 1, -0.6, back=True)
    coat = poly([(x - 2.4, n), (x + 3.4, n), (x + w - 0.4, n + 3), (x + w + 0.6, 64), (x - w + 0.4, 64), (x - w + 1.4, n + 3)])
    T.put(coat, name, whole(v + 0.6 * (XX > x + 2) - 0.7 * (XX < x - 2) - 0.03 * (YY - n), 2))
    nm, u = WHO['red']['scarf']
    sc = box(x - 3, n - 1, x + 3, n + 1)
    T.put(sc, nm, u + 1.2)
    T.lift(sc & (YY == n + 1), -1.4)
    T.put(box(x - 3 * s - (s < 0), n + 2, x - 3 * s + (s > 0), n + 5), nm, u)
    head(T, not art, 'red', x + s * (r['nod'] > 0 and not r['shut']) * (abs(x - PLAN[art]['red'][0]) <= 2), r['n'] - (11 if art else 10) + r['nod'], s, r['glad'], r['shut'])
    if r['ear']:
        hx, hy = x - 3, n - 4
        T.sprite(['ab.', 'bbb', '.bc'], hx, hy + 1, {q: ('nh_paint_blue', u + d) for q, d in (('a', 1.8), ('b', 0.6), ('c', -0.6))})
    hx, hy = r['hand']
    mug(T, hx + s * (3.4 if r['mug'] == 'down' else 1.0), hy - 2 + (3 if r['mug'] == 'down' else 0), s, r['mug'])
    arm(T, 'red', (x + 0.6 * s, n + 4.4 * k), r['hand'], 1.7 * k, s)
    T.sprite(['ab.', 'bbc', '.cc'], int(round(hx)) - 1, int(round(hy)) + 1, {q: (nm, u + d) for q, d in (('a', 1.8), ('b', 0.6), ('c', -0.6))}, flip=s < 0)


def lightness(im):
    c = im / 255.0
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(np.maximum(v, 0.0089)) - 16


def flakes(p, art):
    """Snow in the air: (column, row, near). Near flakes sink two rows a pose, far ones one, so after 32 poses each is back; on the face none in the clock's space."""
    out = []
    for i in range(20):
        close = i % 5 == 0
        x, y = 64 * float(_hash(i, 1, 97)), 64 * float(_hash(i, 2, 97))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def snowfall(im, art, p, clear):
    """A far flake lies at most 19 L* over what is behind it; none in front of the people or the big window."""
    L = lightness(im)
    steps = np.arange(3.0, 9.1, 0.5)
    lit = lightness(np.array([rgb(pk.shade('nh_nightsnow', s)) for s in steps], float))
    for x, y, close in flakes(p, art):
        if clear[y, x] or L[y, x] > 62:
            continue
        k = np.nonzero(lit <= L[y, x] + (30 if close else 18.5))[0]
        im[y, x] = rgb(pk.shade('nh_nightsnow', float(steps[k.max() if len(k) else 0])))


def mist(im, art, p):
    """Spray hanging over the foot of the falls, warm where the windows light it."""
    base = curve(PLAN[art]['base'], XX)
    n = pvn((XX - p) / 8.0, YY / 5.0, 4, 88)
    a = 0.42 * np.clip(1 - np.abs(YY - base + 3) / 6.0, 0, 1) * np.clip(2.2 * (n - 0.28), 0, 1) * (XX < PLAN[art]['wing'] + 4)
    a = np.round(a * 8) / 8
    warm = np.clip((XX - 26) / 34.0, 0, 1)[..., None]
    warm = 0.6 * warm
    tint = np.array(rgb(pk.shade('nh_steam', 5.0)), float) * (1 - warm) + np.array(rgb(pk.shade('nh_lampsnow', 6.2)), float) * warm
    im[:] = im * (1 - a[..., None]) + tint * a[..., None]


def scene(p, art):
    P = PLAN[art]
    T = still(art).copy()
    falls(T, art, p)
    pool(T, art, p)
    boulders(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, art, p)
    r, f, w = tale(art, p)
    T = Tones()
    wing(T, art)
    shelf(T, art)
    friend(T, art, f)
    if w['inside']:
        mx, mt = P['mate']
        friend(T, art, dict(x=mx + 2, turn=-1, hand=(mx, mt + 13), glad=True, shut=False, mug=True), 'red')
        low = w['inside'] in (23, 24)                        # a dark pot tips over the mug
        T.sprite(['.aaa..', '.bbbb.', '.bbbb.'] if not low else ['.aaa..', '.bbbbc', '..bbbc'], mx - 7, mt + 10, {q: ('nh_timber', v) for q, v in (('a', 4.0), ('b', 2.2), ('c', 1.0))})
    for i, name in enumerate(T.names):
        on = T.name == i
        im[on] = colours(name, whole(T.step, 4 if name in FINE else 2))[on]
    x0, x1, a, b = P['pane']
    if w['fog'] > 0:                                         # a breath on the glass, and a cup drawn in it
        d = np.hypot((XX - x0 - 3.4) / 6.6, (YY - a - 9) / 6.6) + 0.25 * (vn(XX, YY, 2.0, 91) - 0.5)
        on = (d < 1) & box(x0, a, x1, b) & ~np.isin(T.name, [T.index(q) for q in ('nh_skin', 'nh_hair', 'nh_paint_blue')])
        al = 0.8 * w['fog']
        im[on] = im[on] * (1 - al) + al * np.array(rgb(pk.shade('nh_steam', 7.6)), float)
        rows = CUP[w['drawn'] - 1] if w['drawn'] else []
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == '#':
                    im[a + 14 - len(rows) + j, x0 + 1 + i] = rgb(pk.shade('nh_window', 3.2))
    T = Tones()
    parapet(T, art)
    if w['door']:                                            # the open door at the bridge's end lights the snow
        spill = np.clip((XX - 49 - 1.5 * np.maximum(YY - P['rail'], 0)) / 11.0, 0, 1) * w['door']
        wall = (0.36 * spill * np.clip((YY - b - 2) / 5.0, 0, 1))[..., None]
        im[:] = im * (1 - wall) + wall * np.array(rgb(pk.shade('nh_lamp', 4.6)), float)
        T.lift(T.name == T.index('nh_timber'), 1.6 * spill)
        T.put((T.name == T.index('nh_snowshade')) & (spill > 0.12), 'nh_lampsnow', whole(4.2 + 4.0 * spill, 4))
    if r['x'] < 80:
        F = Tones()
        red(F, art, r)
        F.lay(im)
        solid = F.step >= 0
    else:
        solid = np.zeros((N, N), bool)
    T.lay(im)
    if r['full'] and r['x'] < 80 and r['mug'] == 'up':
        breath(im, T, r['hand'][0] + r['turn'], r['hand'][1] - 2, art, p)
    if r['drop'] is not None:
        im[int(r['hand'][1] + r['drop']), int(r['hand'][0] + 3)] = rgb(pk.shade('nh_dog', 2.6))
    snowfall(im, art, p, solid | box(x0 - 1, a - 1, x1 + 1, b + 2) | (YY >= P['rail'] - 1))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mills')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nh_dusk', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
