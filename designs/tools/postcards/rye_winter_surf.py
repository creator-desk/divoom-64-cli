"""rye-winter-surf: two surfers and a gull share one small wave at sunrise in Rye, with snow down to the tide line; New Hampshire, on a 64x64 LED panel.

The picture. We stand on the snowy beach and look out over the sea, with the sun about to come up at the right behind a low bar of haze. The sea is grey green with gold lying on it, a few low islands stand on the horizon, and thin steam leans off the water. At the left a dark ledge with a cap of snow stands at the tide line. Two surfers in black hooded wetsuits are out on the
water: the one on the right has a yellow board and yellow stripes on the sleeves, the other a coral red board and stripes to match.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The two sit on their boards and wait. The gull leaves its rock and lands on the nose of the red board; its rider leans back with both hands up, and the other turns to look. Then the wave comes in under all three. The right-hand surfer stands up and rides with arms out, the other holds on lying down, and the gull
rides standing on the nose with its wings half open. The standing rider looks round at the gull. The wave sinks into foam, and the gull flies back to its rock.

How the loop closes. The ride has carried both surfers 6 columns to the right. They turn their boards round, paddle back over those columns in view, turn again and sit where they began, and the gull is on the rock it left. The wave rises out of the sea's own colour at the left and sinks back into it. The steam drifts 32 columns a loop and repeats every 32. The loop opens near the
end of the ride, on the look round.

The face. The sea begins at row 28, the shore is a narrow strip, and the surfers are the same. The clock and date stand on still sunrise sky with the dark text pair, and nothing changes at x 10-54 above row 28. The art lowers the shore and opens up the sky.

Facts, from written sources (the New Hampshire State Parks blog on winter surfing at Jenness State Beach, a sea temperature site for Hampton, New England wetsuit guides, pages on the Isles of Shoals). The water is about 7 degrees C in late December and 0 to 4 in the depth of winter. Surfers wear hooded suits of 5 to 6 mm with boots and gloves. Autumn and winter bring the best
waves. The Isles of Shoals lie about 10 km out and are seen from Rye on a clear day.

Sizes. About 12 px to the metre. The rider is 17 rows tall with bent knees, the boards are 21 columns, about 1.8 m, and the wave is 19 rows, about 1.6 m, on the face and a tenth higher in the art. The gull is 12 rows with its wings half open.

Where it departs from them. A gull does not ride on a surfboard, as far as the sources say. The gull is a little larger than a herring gull, so that it can act. The surfers wait side-on to us instead of facing the horizon, two people share a wave that one would usually take alone, and the wave stands by itself without the set around it. The islands are one row of simple shapes.
The sun comes up over the sea in the south-east, to the right; that is general knowledge, not from a source.

Set here for the series: the ramps nh_golddawn (clear cold sunrise) and nh_lipglow (light through a wave); `wave` with its `BACK` and `HOLLOW` outline, `flat_foam`, `steam`, `stone`, and the drawings `SURFER` and `GULL`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rye-winter-surf'
FRAMES, SPEED = 48, 200
META = {"title": "Winter Surf", "category": "nature",
        "description": "Two surfers in hooded winter wetsuits share a small gold-lit wave at sunrise in Rye, with snow down to the tide line and a gull standing on the nose of one board. "
                       "#newhampshire #surfing #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'nh_golddawn': pk.make_ramp(['#3E6A8A', '#7FA6B4', '#BCCDBA', '#ECD59C', '#FBC878', '#FFECB4']),   # clear cold sunrise: blue green (0-2), pale straw (4-5), gold (7-8), pale gold (10)
    'nh_lipglow': pk.make_ramp(['#1D4650', '#2C6C6C', '#569E88', '#A2CBA0', '#EADB9C', '#FFF4D0']),   # the light that comes through a wave: deep sea green (0-2), glass green (4-5), green gold (6-7), pale gold (8-10)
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
FINE = ('nh_golddawn', 'nh_lipglow', 'nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk',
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


# ---- the two surfers and the gull, drawn looking right, the way they ride

# Letters: n N d the suit in shade, in light and in deep shade, H its wet sheen; c the stripe down the sleeve and the cuff, g a glove; s skin, t the nose, e eye, m mouth; b the board's deck, B its lit rail, v its underside, w the band round its nose
# each drawing: (the column of the hips, the rows); the last row is the water under the board
SURFER = {
    # sitting astride the board, legs in the water, looking out along it
    'sit': (9, '''
.......nHH..............
......nnnNH.............
......nnsss.............
......nnses.............
......nnssst............
......nnssm.............
.......nss..............
......nNNNn.............
.....nnNcnNn............
.....nnNcnnn............
.....nnnNcnn............
......nnnNccg...........
.....nnnnnnggn......BBB.
.bBBBBnnnnnnnnBBBBBBwb..
..vbbbbnnnnnnbbbbbvv....'''),
    # the same, the head turned back over the shoulder
    'back': (9, '''
......HHn...............
.....HNnnn..............
.....sssnn..............
.....sesnn..............
....tsssnn..............
.....mssnn..............
......ssn...............
......nNNNn.............
.....nnNcnNn............
.....nnNcnnn............
.....nnnNcnn............
......nnnNccg...........
.....nnnnnnggn......BBB.
.bBBBBnnnnnnnnBBBBBBwb..
..vbbbbnnnnnnbbbbbvv....'''),
    # leaning away from what has just landed in front of the face, both hands up
    'start': (9, '''
...nHH..................
..nnnNH.................
..nnsss.................
..nnses.......g.........
..nnssst.....gg.........
..nnssm.g...cc..........
...nss.gg.nNn...........
...nNNncc.Nn............
...nnNNNnNn.............
...nnnNNnn..............
....nnnNnn..............
.....nnnNn..............
.....nnnnnnnnn......BBB.
.bBBBBnnnnnnnnBBBBBBwb..
..vbbbbnnnnnnbbbbbvv....'''),
    # lying down, one arm forward and then the other: the paddle
    'pad1': (9, '''
............nHH.........
...........nnnNH........
...........nnsss........
...........nnses........
...........nnssst.......
...........nnssm........
.....nnn..nnnss.........
dd.nnNNNNNNNNNncn.......
.dnnnnnnnnnnnnNnccg.BBB.
.bBBBBBBBBBBBBBBBBggwb..
..vbbbbbbbbbbbbbbvvv....'''),
    'pad2': (9, '''
............nHH.........
...........nnnNH........
...........nnsss........
...........nnses........
...........nnssst.......
...........nnssm........
.....nnn..nnnss.........
dd.nnNNNNNcNNnn.........
.dnnnnnnncNnnnn.....BBB.
.bBBBBBBccBBBBBBBBBBwb..
..vbbbbggbbbbbbbbvvv....'''),
    # lying, chest up, both hands on the rails
    'grip': (9, '''
...........nHH..........
..........nnnNH.........
..........nnsss.........
..........nnses.........
..........nnssst........
..........nnssm.........
...........nss..........
.........nNNNnn.........
dd..nnnnnNNncNn.........
.dnnNNNNNNNnncn.........
..nnnnnnnnnnnccg....BBB.
.bBBBBBBBBBBBBggBBBBwb..
..vbbbbbbbbbbbbbbvvv....'''),
    # up on the feet, low
    'pop': (9, '''
...........nHH..........
..........nnnNH.........
..........nnsss.........
..........nnses.........
.g........nnssst........
.gg.......nnssm.........
..cc.......nss..........
...nNn..nNNNnn..........
....nNNNNNnnNNn.........
......nnnnnn.nNn........
......nnnnn...cc.g......
.....nnnnnnnnn.ggg......
.....nnn..nnnnn.........
......nnn...nnn.....BBB.
.bBBBdddBBBBdddBBBBBwb..
..vbbbbbbbbbbbbbbvvv....'''),
    # riding, arms out
    'ride': (9, '''
..........nHH...........
.........nnnNH..........
.........nnsss..........
.g.......nnses..........
.gg......nnssst.........
..cc.....nnssm..........
...nn.....nss...........
...nNNn.nNNNNn..........
.....nNNNNNNNNNn........
.......nnNNnn.nNNcgg....
.......nnnNnn....c.g....
.......nnnnnn...........
......nnnnnnnn..........
.....nnnn.nnnnn.........
.....nnn....nnnn........
......nnn....nnn....BBB.
.bBBBBdddBBBBdddBBBBwb..
..vbbbbbbbbbbbbbbvvv....'''),
    # riding, looking back
    'look': (9, '''
........HHn.............
.......HNnnn............
.......sssnn............
.g.....sesnn............
.gg...tsssnn............
..cc...mssnn............
...nn...ssnn............
...nNNn.nNNNNn..........
.....nNNNNNNNNNn........
.......nnNNnn.nNNcgg....
.......nnnNnn....c.g....
.......nnnnnn...........
......nnnnnnnn..........
.....nnnn.nnnnn.........
.....nnn....nnnn........
......nnn....nnn....BBB.
.bBBBBdddBBBBdddBBBBwb..
..vbbbbbbbbbbbbbbvvv....'''),
    # turning the board round: its nose towards us, the head already looking the new way
    'turn': (9, '''
........nHH.............
.......nnnNH............
.......nnsss............
.......nnses............
.......nnssst...........
.......nnssm............
........nss.............
......nNNnNNn...........
.....nNnNNNnNn..........
.....ncnNNNncn..........
.....nccnNnccn..........
......gg.B.gg...........
....nnn.BbB.nnn.........
.....nn.www.nn..........
........vbv.............'''),
}
YELLOW = dict(b=('nh_paint_yellow', 5.2), B=('nh_paint_yellow', 7.4), v=('nh_paint_yellow', 2.6), w=('nh_paint_cream', 8.4), c=('nh_paint_yellow', 6.0))
CORAL = dict(b=('nh_paint_red', 6.0), B=('nh_paint_red', 7.6), v=('nh_paint_red', 3.4), w=('nh_paint_cream', 8.4), c=('nh_paint_red', 6.6))
SUIT = dict(n=('nh_neoprene', 2.4), N=('nh_neoprene', 4.4), d=('nh_neoprene', 1.0), H=('nh_neoprene', 5.4), g=('nh_neoprene', 3.4), e=('nh_hair', 0.0))
WHO = {
    'A': {**SUIT, **YELLOW, **dict(s=('nh_skin', 4.6), t=('nh_skin', 5.6), m=('nh_skin', 3.0))},
    'B': {**SUIT, **CORAL, **dict(s=('nh_skin', 7.6), t=('nh_skin', 8.6), m=('nh_skin', 5.6))},
}

# The gull, looking right. w v white in light and in shade, g G grey back and wing, k black wing tip, y r bill, e eye, l leg; (the column of its feet, the rows)
GULL = {
    'stand': (4, '''
.....ww..
....wwew.
....wwwyy
.gggwwv..
ggggwwv..
kkGgvv...
...vv....
...l.l...
...l.l...'''),
    'half': (4, '''
.k......k.
.gk....vv.
.gg...vv..
.ggg.wwv..
..ggwwew..
..ggwwwyy.
...gGwwv..
...gGwwv..
.kkvvvv...
....vv....
....l.l...
....l.l...'''),
    'up': (6, '''
...k........
...gg.......
....gg......
....ggg.....
.....ggg.ww.
.vvwwwwwwwew
..vvvwwwwwyy
.....vvv....'''),
    'level': (6, '''
kgg.........
.kggggg..ww.
.vvwwggwwwew
..vvvwwwwwyy
.....vvv....'''),
    'down': (6, '''
.........ww.
.vvwwggwwwew
..vvvgggwwyy
....ggg.v...
...ggg......
...gg.......
...k........'''),
}
BIRD = dict(w=('nh_gull', 7.6), v=('nh_gull', 4.8), g=('nh_gullback', 5.2), G=('nh_gullback', 3.8), k=('nh_gullback', 0.4), y=('nh_paint_yellow', 5.8), e=('nh_hair', 0.0), l=('nh_gullleg', 5.0))


def lay(T, book, name, ink, at, foot, flip=False):
    """Lay a drawing with its anchor on column `at` and its last row on row `foot`; `flip` makes it look left."""
    anchor, text = book[name]
    rows = text.strip('\n').split('\n')
    wide = max(len(r) for r in rows)
    rows = [r.ljust(wide, '.') for r in rows]
    return T.sprite(rows, at - (wide - 1 - anchor if flip else anchor), foot, ink, flip)


# ---- the plan of each version

# hor: the sea's first row; dy: rows the surf stands higher than on the face; shore: the tide line, (column, row); sky: (row, step) on nh_golddawn
PLAN = {
    True: dict(hor=18, dy=-8, shore=[(0, 47), (12, 49), (26, 53), (42, 56), (63, 58)], sky=[(0, 0.2), (6, 1.2), (11, 3.2), (15, 6.0), (18, 8.2)]),
    False: dict(hor=28, dy=0, shore=[(0, 53), (12, 55), (26, 59), (42, 62), (63, 64)], sky=[(0, 1.4), (14, 2.0), (20, 2.9), (25, 4.6), (28, 7.8)]),
}
GLOW = 58                                            # the column over which the sun comes up, behind a low bar of haze

# ---- the story, pose by pose (s = 0: both sit and wait, the gull stands on its rock)
FIRST = 19                                           # the loop opens near the end of the ride
#        s = 0                                         8                                       16                                      24
AX = [46, 44, 44, 44, 44, 44, 44, 44,                 44, 44, 44, 44, 44, 44, 44, 44,         46, 46, 48, 48, 50, 50, 50, 50,         50, 50, 50, 50, 50, 48, 48, 46]
BX = [19, 19, 17, 17, 17, 17, 17, 17,                 17, 17, 17, 17, 17, 17, 17, 19,         19, 21, 21, 23, 23, 23, 23, 23,         23, 23, 23, 23, 23, 23, 21, 21]
AY = [0, 0, 0, 0, 0, 0, 0, 0,                         0, 0, 0, -1, -1, -2, -2, -2,            -2, -2, -2, -2, -2, -2, -2, -2,         -1, -1, -1, 0, 0, 0, 0, 0]
BY = [0, 0, 0, 0, 0, 0, 0, 0,                         0, 0, 0, 0, -3, -3, -3, -3,             -3, -3, -3, -3, -3, -3, -3, -3,         -3, -3, -3, -3, -1, -1, 0, 0]
WHAT_A = ['pad2', 'pad1', 'pad1', 'turn', 'turn', 'sit', 'sit', 'sit',    'sit', 'sit', 'back', 'pad1', 'pad1', 'pop', 'ride', 'ride',    'ride', 'ride', 'look', 'look', 'look', 'look', 'pop', 'pop',    'turn', 'turn', 'turn', 'pad1', 'pad1', 'pad1', 'pad1', 'pad2']
WHAT_B = ['pad2', 'pad2', 'pad1', 'pad1', 'turn', 'turn', 'sit', 'sit',   'sit', 'start', 'start', 'start', 'grip', 'grip', 'grip', 'grip',  'grip', 'grip', 'grip', 'grip', 'grip', 'grip', 'grip', 'grip',     'grip', 'grip', 'grip', 'grip', 'turn', 'turn', 'pad1', 'pad1']
A_LEFT, B_LEFT = (*range(24, 32), 0, 1, 2), (*range(28, 32), 0, 1, 2, 3)         # when each looks left: turning and paddling back
#        height of the wave, its foot (rows on the face), the column of its curl
HIGH = [0] * 8 + [1, 2, 4, 6.5, 9.5, 12.5, 12.5, 15,  15, 18, 18, 19, 19, 17.5, 17.5, 14.5,     14.5, 13, 9.5, 8.5, 7, 3.5, 1.5, 0]
FOOT = [0] * 8 + [36, 38, 40, 42, 44, 45, 45, 46,     46, 47, 47, 48, 48, 49, 49, 50,           50, 51, 51.5, 52, 52, 53, 53, 53]
CURL = [0] * 8 + [-60, -50, -40, -30, -18, -7, -7, 1, 1, 3, 3, 6, 6, 10, 10, 14,                14, 17, 22, 24, 28, 56, 80, 80]
for _t in (AX, BX, AY, BY, WHAT_A, WHAT_B, HIGH, FOOT, CURL):
    assert len(_t) == BEATS, len(_t)


def sky(art):
    """Clear cold air: the blue green of the night's end above, straw and gold over the sea, brightest where the sun is about to stand."""
    s = sky_steps(PLAN[art]['sky'], YY)
    near = np.exp(-((XX - GLOW) / 20.0) ** 2 - ((PLAN[art]['hor'] - YY) / 5.0) ** 2)
    return whole(s + (0 if not art else 0.8) * near, 4)


def sea(im, art, s):
    """Open water: grey green far out with gold lying on it under the light, blue from the upper sky nearer to us, in long level strokes; three lines of swell on their way in."""
    h = PLAN[art]['hor']
    d = YY - h
    on = d >= 0
    turn = 2 * np.pi * s / BEATS
    far = np.interp(d, [0, 30], [14, 15])
    base = np.interp(d, [0, 2, 9, 20, 36], [5.0, 4.8, 4.4, 4.0, 3.7])
    base = base + 1.0 * (vn(XX / far, YY / 1.0, 1.0, 21) - 0.5) + 0.25 * np.round(2 * np.sin(turn + 9 * vn(XX / 11.0, YY, 1.0, 25))) / 2
    for dy, deep in ((3, 0.6), (6, 1.0)):
        k = np.floor(d + 1.3 * vn(XX / 17.0, 0 * XX, 1.0, 40 + dy)) == dy
        base = base - deep * k
    im[on] = colours('nh_wintersea', whole(np.clip(base, 0.5, 9), 2))[on]
    blue = on & (vn(XX / 10.0, YY / 1.0, 1.0, 27) > np.interp(d, [6, 14, 34], [0.95, 0.66, 0.5]))                                  # the upper sky in it
    im[blue] = colours('nh_golddawn', whole(np.interp(d, [10, 36], [0.6, 0.2]) + 0 * XX, 4))[blue]
    wide = np.interp(d, [0, 4, 12, 34], [18, 9, 6, 5])
    g = 1.15 * np.exp(-((XX - GLOW) / wide) ** 2) + 2.2 * (vn(XX / 4.5, YY, 1.0, 31) - 0.5) - 0.024 * d
    gold = on & (g > 0.72) & (np.abs(XX - GLOW) < 1.5 * wide)
    gold = gold & (shifted(gold, 1, 0) | shifted(gold, -1, 0))
    im[gold] = colours('nh_golddawn', whole(np.clip(np.interp(d, [0, 6, 34], [8.0, 6.4, 5.0]) + 1.6 * (g - 0.8), 0, 10), 2))[gold]


def isles(im, art):
    """The low islands ten kilometres out."""
    h = PLAN[art]['hor']
    for x0, x1, up in ((12, 21, 1), (14, 17, 2), (25, 27, 1)):  # one long island with a rise, one small one
        im[box(x0, h - up, x1, h - up)] = colours('nh_snowshade', np.array([4.4]))[0]


# the curl of the wave at its full height of 19 rows: (columns right of its middle, rows over the foot), round its outside from the back to the tip, and back along the hollow
BACK = [(-60, 9), (-30, 11), (-20, 12.5), (-13, 15), (-7, 18), (-2, 19.4), (3, 19), (7, 17.2), (10, 14.6), (12, 11)]
HOLLOW = [(10.6, 12), (8, 13.6), (4, 14), (1, 12.8), (-1.4, 10), (-2.6, 7), (-2.4, 4), (-1, 1.5), (2, 0)]


def wave(ground, art, s):
    """The wave seen from the beach with the low sun behind it: a wall, dark at the foot, that lets green and gold light through near the top; at the left it curls over, and beyond the curl it has broken into foam."""
    H, F, X = HIGH[s], FOOT[s] + PLAN[art]['dy'], CURL[s]
    if H <= 0:
        return
    im = ground.copy()
    show = min(1.0, np.ceil(H) / 11.0)                                                                       # it comes out of the sea's own colour and sinks back into it
    H *= 1.12 if art else 1.0
    k = H / 19.0
    u = XX + 0.5 - X
    crest = F - k * np.interp(u, [-60, -4, 10, 30, 64], [12, 14, 13.4, 12, 8.5]) + 0.8 * (vn(XX / 9.0, 0 * XX, 1.0, 3) - 0.5) * min(1, 2 * k)
    face = (YY >= np.round(crest)) & (YY < F)
    t = np.clip((F - YY - 0.5) / np.maximum(1, F - crest), 0, 1)                                       # 0 at the foot, 1 at the crest
    streak = vn((XX + 6.0 * t * t) / 2.4, YY / 14.0, 1.0, 9) - 0.5                                      # water drawn up the wall
    im[face] = colours('nh_wintersea', whole(np.clip(np.interp(t, [0, 0.3, 0.7, 1], [2.6, 2.8, 3.6, 4.4]) + 1.0 * streak, 0.5, 8), 2))[face]
    kx = (0.55 + 0.45 * k) * (0.85 if art else 0.95)
    thru = face & (F - YY > 2) & (t > 1.0 - 0.42 * min(1, 1.6 * k) + 0.22 * streak)
    glow = np.interp(t, [0.55, 0.8, 1], [2.8, 3.6, 3.2 + 1.4 * min(1, k)]) + 1.2 * streak + 0.5 * np.exp(-((XX - GLOW) / 16.0) ** 2)
    im[thru] = colours('nh_lipglow', whole(np.clip(glow, 0, 9), 2))[thru]
    crestline = face & ~shifted(face, 0, 1) & (k > 0.3) & (vn(XX / 3.0, 0 * XX, 1.0, 8) > 0.35)
    im[crestline] = colours('nh_lipglow', np.array([5.4]))[0]
    if X < -14:
        on = (im != ground).any(2)
        ground[on] = (ground * (1 - show) + im * show)[on]
        return
    ring = [(X + a * kx, F - b * k) for a, b in BACK + HOLLOW] + [(X - 60, F)]
    curl = poly(ring)
    # the hollow under the lip, where little light comes through: darkest close under it
    hole = poly([(X + a * kx, F - b * k) for a, b in HOLLOW] + [(X + 9 * kx, F)]) & face & ~curl
    gone = curl.copy()
    far = np.zeros((N, N))
    for _ in range(12):
        far = far + ~gone
        gone = gone | shifted(gone, 0, 1) | shifted(gone, 1, 0)
    draw = 0.8 * (far == 4) * (vn(XX / 3.5, YY / 3.5, 1.0, 15) > 0.5)
    im[hole] = colours('nh_wintersea', whole(np.clip(2.2 + 0.2 * far + draw, 1, 6), 2))[hole]
    # the lip itself: water that runs round it in streaks, lit through
    v = np.clip((F - YY - 0.5) / max(1.0, H), 0, 1.1)
    out = np.hypot((u / kx + 2) / 12.0, (v * 19 - 8) / 11.0)                                             # 1 along the outside of the lip
    along = np.arctan2(v * 19 - 8, u / kx + 1)
    c = np.interp(out, [0.5, 0.72, 0.9, 1.05], np.array([2.6, 3.3, 4.2, 5.2]) - 1.6 * np.clip(0.85 - k, 0, 0.6)) + 2.0 * (vn(out * 9.0, along * 1.6, 1.0, 12) - 0.5)
    im[curl] = colours('nh_lipglow', whole(np.clip(c, 1, 8), 2))[curl]
    rim = curl & ~shifted(curl, 0, 1) & (YY < F - 10 * k) & (u > -14)
    im[rim] = colours('nh_lipglow', whole(np.where(np.abs(u / kx - 3) < 6, 8.0, 5.0), 2))[rim]
    for a, b in ((11.4, 10.4), (10.2, 11.6), (11.8, 8.4)):                                                 # its tip breaks into drops
        x, y = int(X + a * kx), int(F - b * k)
        if k > 0.7 and 0 <= x < N:
            im[y, x] = colours('nh_lipglow', np.array([9.0]))[0]
    # foam: broken heaps, cool because the sun is behind them
    n = 0.55 * vn((XX - X) / 4.0, YY / 2.6, 1.0, 51) + 0.45 * vn((XX - X) / 1.8, YY / 1.5, 1.0, 52)
    foam = (curl & (u / kx < -8 + 6 * n + 7.0 * (0.5 - v))) | ((YY >= F - 3.4 * n * k * np.clip((9 - u / kx) / 6, 0, 1) - 0.4) & (YY < F + 1.6 * n) & (u < 9 * kx))
    im[foam] = colours('nh_foam', whole(np.clip(0.4 + 4.6 * n + 0.8 * v, 0.5, 4.5), 2))[foam]
    top = foam & ~shifted(curl | foam, 0, 1)
    im[top] = colours('nh_lipglow', np.array([5.0 + 2.5 * min(1, k)]))[0]
    on = (im != ground).any(2)
    ground[on] = (ground * (1 - show) + im * show)[on]


def flat_foam(im, art, s):
    """What the wave leaves: a lace of foam that drifts in to the tide line and goes."""
    a = float(np.interp(s, [21, 25, 29, 31], [0, 1, 0.7, 0]))
    if a <= 0 or s < 20:
        return
    mid = PLAN[art]['dy'] + np.interp(s, [20, 31], [50, 55])
    n = 0.6 * vn(XX / 6.0, (YY - mid) / 1.3, 1.0, 61) + 0.4 * vn(XX / 2.6, (YY - mid) / 1.0, 1.0, 62)
    k = n * a - 0.10 * np.abs(YY - mid) + 0.05
    on = tidy(k > 0.36)
    q = np.where(on, np.clip(0.25 + np.round(8 * (k - 0.36)) / 8, 0.25, 0.5), 0.0)[..., None]
    im[:] = im * (1 - q) + colours('nh_foam', np.full((N, N), 4.0)) * q


# wisps of steam in a strip of 32 columns that comes round once a loop: foot (rows under the horizon), column, height, lean to the right a row
WISPS = [(6, 1, 6, 0.6), (5, 9, 4, 0.8), (7, 16, 7, 0.7), (5, 25, 5, 0.5), (13, 6, 6, 0.6), (12, 21, 5, 0.8)]


def steam(im, art, s):
    """Thin steam off water that is warmer than the air: soft leaning columns that widen as they rise and thin out, with clear water between them; they drift with the air, whole columns at a time."""
    h = PLAN[art]['hor']
    a = np.zeros((N, N))
    for i, (foot, x0, high, lean) in enumerate(WISPS):
        up = h + foot - YY
        x = (XX - s - x0 - lean * up - 0.7 * np.sin(up * 1.1 + i) + 16) % 32 - 16
        half = 0.8 + 0.42 * up
        on = (up >= 0) & (up < high) & (YY >= h)
        a = np.maximum(a, np.where(on, np.interp(np.abs(x) / half, [0.4, 1.1], [1, 0]) * np.interp(up, [0, 2, high], [0.25, 0.34, 0.16]), 0.0))
    a = np.round(a * 12)[..., None] / 12
    im[:] = im * (1 - a) + colours('nh_steam', np.where(np.abs(XX - GLOW) < 18, 9.0, 8.4)) * a


def shore(T, art):
    """Snow down to the tide line, cut off there by the last high water; a strip of wet stones in front of it, and in the art the tracks of two people who went in."""
    P = PLAN[art]
    edge = curve(P['shore'], XX) + 1.4 * (vn(XX / 6.0, 0 * XX, 1.0, 81) - 0.5)
    d = YY - edge
    T.put(d >= -2.0, 'nh_ledge', whole(2.2 + 2.0 * (vn(XX / 2.0, YY / 1.0, 1.0, 82) - 0.5), 2))
    snow = d >= 0
    # two long drifts, each with a lit back and a blue foot
    h = 5.8 - 0.05 * d + 0.8 * (vn(XX / 13.0, YY / 6.0, 1.0, 83) - 0.5)
    for lift, fall, deep in ((6.0, 0.10, 2.0), (12.5, -0.07, 1.6)):
        q = d - lift - fall * XX - 1.2 * np.sin(XX / 8.0 + lift)
        h = h + np.where((q >= 0) & (q < 4.5), -deep * (1 - q / 4.5), np.where((q < 0) & (q > -1.5), 1.0, 0.0))
    T.put(snow, 'nh_snow', whole(np.clip(h, 2.6, 7.6), 2))
    T.put(snow & (d >= 2) & (d < 3), 'nh_rimesun', 8.0)
    T.put(snow & (d < 2), 'nh_snow', 2.0)
    if art:
        for x, y in ((38, 63), (36, 61), (39, 60), (36, 58), (39, 57), (37, 55), (46, 63), (44, 62), (47, 60), (44, 59)):
            T.put(box(x, y, x + 1, y) & (d > 2), 'nh_snow', 1.6)
            T.put(box(x, y + 1, x + 1, y + 1) & (d > 3), 'nh_snow', 8.4)


def stone(T, pts, foot, seed, snow=2.4):
    """A broken ledge: dark faces parted by cracks, a cap of snow that hangs over its edge."""
    x0, x1 = pts[0][0], pts[-1][0]
    top = curve(pts, XX)
    on = (YY >= np.round(top)) & (YY <= foot) & (XX >= x0) & (XX <= x1)
    slab = vn((XX + 0.6 * YY) / 3.6, (YY - 0.3 * XX) / 4.5, 1.0, seed)
    T.put(on, 'nh_ledge', whole(np.select([slab > 0.66, slab > 0.4], [4.0, 2.8], 1.6) - 0.12 * (YY - top) + 0.8, 2))
    cap = on & (YY < np.round(top) + np.round(snow * (0.6 + 0.8 * vn(XX / 2.6, 0 * XX, 1.0, seed + 1)))) & (XX < x1 - 1)
    T.put(cap, 'nh_snow', 3.6)
    T.put(cap & (YY < np.round(top) + 1), 'nh_snow', 8.2)


def rocks(T, art):
    """The gull's rock at the tide line, and smaller ones to the right."""
    dy = PLAN[art]['dy']
    stone(T, [(-1, 46 + dy), (1, 44 + dy), (6, 44 + dy), (7, 46 + dy), (9, 47 + dy), (10, 50 + dy), (12, 51 + dy), (14, 56 + dy)], 57 + dy, 91, 3.0)
    if art:
        stone(T, [(52, 57), (53, 54), (57, 53), (59, 55), (60, 58)], 59, 94, 2.2)
        stone(T, [(59, 60), (60, 57), (63, 56), (64, 56)], 62, 97, 2.2)
    else:
        stone(T, [(54, 63), (55, 61), (59, 60), (62, 62), (64, 62)], 63, 94, 1.8)


ROCK = (4, 43)                                       # where the gull stands on its rock


def gull(s):
    """(drawing, column, row on the face, looks left) of the gull."""
    if s < 6 or s > 30:
        return 'stand', *ROCK, s > 30 or s < 1
    if s < 10:
        return (('half', *ROCK), ('up', 5, 34), ('level', 15, 32), ('up', 23, 38))[s - 6] + (False,)
    if s < 25:
        return ('stand' if s < 12 else 'half'), BX[s] + 11, 45 + BY[s], False
    return (('up', 36, 36), ('level', 27, 32), ('down', 17, 34), ('level', 10, 34), ('half', *ROCK), ('half', *ROCK))[s - 25] + (True,)


def scene(p, art):
    s = (p + FIRST) % BEATS
    P = PLAN[art]
    im = colours('nh_golddawn', sky(art))
    sea(im, art, s)
    isles(im, art)
    steam(im, art, s)
    wave(im, art, s)
    flat_foam(im, art, s)
    T = Tones()
    shore(T, art)
    row = 47 + P['dy']
    lay(T, SURFER, WHAT_A[s], WHO['A'], AX[s], row + AY[s], s in A_LEFT)
    lay(T, SURFER, WHAT_B[s], WHO['B'], BX[s], row + 1 + BY[s], s in B_LEFT)
    rocks(T, art)
    name, x, y, back = gull(s)
    lay(T, GULL, name, BIRD, x, y + P['dy'], back)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'surf')


if __name__ == '__main__':
    skies = {'gold dawn': [(y, pk.shade('nh_golddawn', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
