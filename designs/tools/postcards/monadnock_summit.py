"""monadnock-summit: before sunrise on the bare, snowy top of Monadnock a cold hiker finds the first sun with one raised mitten, climbs the highest rock to meet it, and lets it run down to their boots; New Hampshire, for 1 January, on a 64x64 LED panel.

The picture. We stand on the summit and look east-south-east, where the sun comes up at New Year. Bare slabs of schist with blown snow between them; a hiker in a teal coat and a rust hat, with a yellow pack put down on the rock; behind them rows of low wooded hills, dark violet near and pale far, down to a level horizon, with frozen ponds in the folds. The sun is small and stands at the right, beside a
long level bank of cloud.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The hiker waits in the shade with folded arms and stamps a foot. The bank sinks, and the sun touches only what stands highest: the bobble of the hat. They look up and reach, and the mitten turns gold. So they step up on the highest rock, three rows nearer the light, and it is on their face; they stand on their toes, tip their head back and
shut their eyes. The light runs down coat, legs, rock and snow by itself, and the ponds light up one after another. The hiker looks at a golden mitten. Then the bank rises, and the light leaves the way it came, from the ground up: they reach again and keep the last of it on the mitten until that goes out too, step down, fold their arms and wait.

How the loop closes. The sun never moves. The bank's top sinks row by row to uncover it and rises row by row to cover it, and the line between shade and sun runs down and up again over the same still drawing. The loop opens in the middle, with the light on its way down, and the hiker ends in the drawing and on the columns they began in.

The face. The horizon is lower and the hills are flatter, with four ponds instead of six; the hiker, the pack and the rock are the same. The clock and date stand on still lilac sky with the dark text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (the New Hampshire State Parks blog on the mountain's geology, the Harris Center on its fires, an encyclopedia). The summit is 965 m high, schist and quartzite some 400 million years old, bare because fires in the early 1800s burned the forest and its soil away. On 1 January the sun rises there at about 7:19, 32 degrees south of east (worked out from the latitude).

Sizes. The hiker is 25 rows tall with hat and bobble, about 13 px to the metre; the highest rock stands 3 rows, a good 0.2 m, above the snow; the pack is 10 rows, 0.75 m. From 965 m the horizon lies about 110 km away.

Where it departs from them. The first light does not sink through a person's height row by row that a viewer could follow: two metres make well under a second. The bank rises and sinks in seconds instead of minutes. The hills' relief is drawn larger than it looks from up there, and the ponds are not a map of real ones. The survey marks and painted signs on the rock are left out.

Set here for the series: the ramps nh_firstsun, nh_seahills, nh_schist and nh_sunschist; `hills` with `RIDGES` and `PONDS`, `summit` with `SLABS` and `DRIFTS`, `sunlit` (a line of light that runs down a scene), `shadow`, and the hiker's `HEAD`, `BODY` and `ARM`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'monadnock-summit'
FRAMES, SPEED = 48, 200
META = {"title": "Monadnock", "category": "nature",
        "description": "Before sunrise on the bare, snowy summit of Monadnock, a cold hiker sees the first sun touch one raised mitten, climbs the highest rock to meet it, and lets it run down to their boots while frozen ponds light up among the hills. "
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
    'nh_golddawn': pk.make_ramp(['#3E6A8A', '#7FA6B4', '#BCCDBA', '#ECD59C', '#FBC878', '#FFECB4']),
    'nh_firstsun': pk.make_ramp(['#7E7AB4', '#AC9AC6', '#D8B2C0', '#F4C4A4', '#FFD694', '#FFF0C0']),
    'nh_seahills': pk.make_ramp(['#2A2450', '#463A72', '#6C558C', '#A0769A', '#DCA898', '#FFDCA8']),
    'nh_schist': pk.make_ramp(['#1C1C3C', '#34355C', '#52547A', '#7A7A9A', '#A6A4B6', '#D4CED0']),
    'nh_sunschist': pk.make_ramp(['#33244A', '#6A4460', '#AE6C5C', '#E2A060', '#F8CC84', '#FFEDBE']),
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
FINE = ('nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_firstsun', 'nh_seahills', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice',
        'nh_sunice', 'nh_slate', 'nh_dusk', 'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater', 'nh_snow',
        'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')   # quarter steps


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


# ---- the hiker, drawn looking right, towards the sun

# Letters: o bobble; h H hat; v its band; n hair; s skin, l its lit front, t the nose, e an open eye, c a closed one, m mouth, u cheek under a hat's shade; k K collar; j J jacket, d its folds, a A sleeve; w cuff; g G mitten; p P trousers; q the far leg; b B boots; i the strap of their spikes
HEAD = {
    'level': (0, '''
....oo......
....oo......
...hhHH.....
..hhhHHH....
..vvvvvv....
..nnusss....
..nnsses....
..nnnsslt...
...nnssm....
....nssl....'''),
    'shut': (0, '''
....oo......
....oo......
...hhHH.....
..hhhHHH....
..vvvvvv....
..nnusss....
..nnscss....
..nnnsslt...
...nnssm....
....nssl....'''),
    'up': (0, '''
.oo.........
.oo.........
.hhHH.......
hhhHHHv.....
hhhHvvss....
nvvvusel....
nnnsssslt...
nnnnssssm...
.nnnnsssl...
...nnnss....'''),
    'bask': (0, '''
.oo.........
.oo.........
.hhHH.......
hhhHHHv.....
hhhHvvss....
nvvvuscl....
nnnsssslt...
nnnnssssm...
.nnnnsssl...
...nnnss....'''),
    'down': (1, '''
....oo......
....oo......
...hhHH.....
..hhhHHH....
..vvvvvv....
..nnnuss....
..nnnsses...
...nnsssst..
....nssm....'''),
}
BODY = {
    'hug': '''
...nkkkkk...
..nnjjjjJ...
..njajjjJJ..
..jaaajjJJ..
..jdaaaaaw..
..jjddaaaagg
..jjjjdddggg
..jjjjjjJ...
...jjjjjJ...
...pppPPP...
...ppqPPP...
...ppqqPP...
...ppqqPP...
...pp.qPP...
...bib.BiB..
...bbbbBBBB.''',
    'stamp': '''
...nkkkkk...
..nnjjjjJ...
..njajjjJJ..
..jaaajjJJ..
..jdaaaaaw..
..jjddaaaagg
..jjjjdddggg
..jjjjjjJ...
...jjjjjJPP.
...pppPPPPP.
...ppqqqqPP.
...ppq..PPP.
...pp...BB..
...pp...BiB.
...bib..B...
...bbbb.....''',
    'stand': '''
...nkkkkk...
..nnjjjjJ...
..naajjjJJ..
..aaajjjJJ..
.aaadjjjJJ..
.aaadjjjJJ..
.aaadjjjJJ..
..aaajjjJJ..
..aaadjjJ...
...wwdjjJ...
..gggpPPP...
..gggqPPP...
...gpqPPP...
...ppqqPP...
...pp.qPP...
...bib.BiB..
...bbbbBBBB.''',
    'warm': '''
...nkkkkk...
..nnjjjjJ...
..njjjjjJJ..
..jaajjjJJ..
..jaaajjJJ..
..jdaaaaAwgg.
..jjdaaaawggg
..jjjddddwggg
..jjjjjjJJgg.
...jjjjjJ...
...pppPPP...
...ppqPPP...
...ppqqPP...
...ppqqPP...
...pp.qPP...
...bib.BiB..
...bbbbBBBB.''',
    'step': '''
...nkkkkk...
..nnjjjjJ...
..njaajjJJ..
..njaaajJJ..
..jjaaajJJ..
..jjdaaaajgg
..jjjdaaawggg
...jjjdddwggg
...jjjjjPPP.
...pppPPPPPP
...ppqqqqPPP
...ppq...PPP
..ppp....BBB
..pp.....BiB
..bib.......
..bbbb......''',
    'tip': '''
...nkkkkk...
..nnjjjjJ...
.njaaajJJ...
.naaajjjJJ..
.aaadjjjJJ..
.aaadjjjJJ..
aaadjjjjJJ..
aaadjjjjJ...
.wwjjjjjJ...
ggg.ppPPP...
ggg.pqPPP...
.gg.pqqPP...
...ppqqPP...
...ppqqPP...
...bb.BBB...
...bib.BiB..
....bbb.BBB.''',
}
# the arm that reaches up in front of the face, laid over a standing body; its shoulder lies on the body's third row
ARM = '''
..........gg.
.........gggg
.........gggg
.........gggg
.........www.
.........aaA.
.........aaA.
.........aaA.
........aaaA.
.......aaaA..
......aaaA...
......aaa....'''


# ---- the plan of each version

# hor: the horizon's row; foot: the row of the boots on the snow; sky: (row, step) on nh_firstsun; lift: rows the highest rock stands above the snow
PLAN = {
    True: dict(hor=29, foot=54, sky=[(0, 0.2), (10, 1.6), (20, 4.8), (29, 8.4)]),
    False: dict(hor=42, foot=58, sky=[(0, 0.8), (17, 1.0), (28, 1.6), (36, 4.2), (42, 7.8)]),
}
ROCK = 3
STRATA = (24, 20, 31, 35, 30, 41, 46, 43)              # where each row of the bank begins, from the horizon up
SUN = 57

# ---- the story, pose by pose
#        waits, cold               the bobble   the mitten     up on the rock        basks while the light runs down             looks at it      the bank comes up, the light leaves from the ground up      steps down
WHAT = ['hug', 'stamp', 'hug', 'hug', 'look', 'reach', 'reach', 'step', 'on', 'tip', 'tip', 'tip', 'tip', 'tip', 'tip', 'tip', 'tip', 'on', 'see', 'see', 'see', 'see', 'see', 'on', 'tall', 'tall', 'tall', 'tall', 'after', 'back', 'hug', 'hug']
# the lowest row that has sun, counted from the boots on the snow (below 0: higher); 99: none has any
LINE = [-99, -99, -99, -25, -22, -21, -21, -21, -20, -20, -17, -13, -9, -5, -1, 3, 7, 12, 12, 12, 12, 7, 2, -3, -8, -14, -20, -24, -99, -99, -99, -99]
# rows the cloud bank stands above the horizon at its high end
BANK = [8, 8, 7, 6, 5, 4, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 8, 8]
FIRST = 15                                            # the pose the loop opens with
assert len(WHAT) == len(LINE) == len(BANK) == BEATS


def lay(im, name, step, on, per=4):
    im[on] = colours(name, whole(np.broadcast_to(step, (N, N)), per))[on]


# ---- the sky, the bank and the sun

def sky(im, art, s):
    P = PLAN[art]
    h = P['hor']
    # behind the raised mitten the bright line of the horizon is hazier, in every frame, so that the mitten keeps its shape
    haze = 3.6 * np.clip(np.minimum(XX - 18, 52 - XX) / 7.0, 0, 1) * (YY >= h - 1) * art
    lay(im, 'nh_firstsun', sky_steps(P['sky'], YY) - haze, YY >= 0)
    r = np.hypot(XX - SUN, YY - (h - 5))
    lay(im, 'nh_firstsun', 10.0, (r < 2.6) & (YY < h))
    im[(r < 2.3) & (YY < h)] = rgb('#FFFBE6')
    # a long level bank in three strata: each keeps its row, and the bank rises and sinks by adding and taking whole rows
    for j in range(BANK[s]):
        x0 = STRATA[j]
        lay(im, 'nh_seahills', 7.9 - 0.5 * (j % 3 == 0) + 0.25 * (XX > x0 + 14), (YY == h - 1 - j) & (XX >= x0))
        lay(im, 'nh_firstsun', 9.0, (YY == h - 1 - j) & (XX >= x0) & (j == BANK[s] - 1) & (XX > 48))
    for x0, x1, y in ((3, 17, h - 5), (8, 24, h - 4), (0, 9, h - 9)):
        lay(im, 'nh_seahills', 7.8, box(x0, y, x1, y))


# ---- the hills

# each ridge, far to near: rows under the horizon (art, face), tone at its crest, and its humps: middle, half width, height
RIDGES = [
    (1.4, 1.2, 6.2, ((12, 13, 1.4), (47, 11, 1.2))),
    (4.0, 2.8, 5.0, ((-3, 12, 2.6), (28, 10, 2.4), (59, 11, 2.6))),
    (8.0, 5.4, 4.0, ((15, 12, 4.2), (46, 12, 4.0))),
    (12.6, 8.4, 3.1, ((-3, 13, 4.4), (31, 12, 4.4), (64, 12, 5.4))),
    (18.0, 11.8, 2.2, ((13, 14, 5.6), (47, 12, 5.0))),
    (23.6, 15.4, 1.4, ((-4, 14, 3.4), (30, 15, 4.0), (68, 15, 6.4))),
]
# frozen ponds, the first four on the face too: the ridge at whose foot it lies, its middle and half width, rows deep, the pose in which the sun reaches it and the one in which it leaves
PONDS = [(1, 60, 3, 1, 12, 24), (2, 16, 4, 1, 13, 23), (2, 49, 5, 2, 14, 23), (4, 51, 6, 2, 15, 22), (0, 14, 4, 1, 11, 24), (0, 43, 3, 1, 10, 25)]


def crest(i, art):
    a, f, _, humps = RIDGES[i]
    k = 1.0 if art else 0.95
    y = PLAN[art]['hor'] + (a if art else f) - k * sum(t * np.exp(-((XX - x) / w * 1.25) ** 2) for x, w, t in humps)
    return np.round(y + (0.7 * (vn(XX / 1.7, 0 * XX, 1.0, 40 + i) - 0.5) if i > 1 else 0))


def hills(im, art, s):
    """Low hills, each ridge dark along its wooded crest and paler with haze towards its foot; ponds lie in the haze between them."""
    P = PLAN[art]
    for i, (_, _, tone, humps) in enumerate(RIDGES):
        top = crest(i, art)
        d = YY - top
        woods = -0.6 * (vn(XX / 1.5, YY / 1.2, 1.0, 90 + i) > 0.55 + 0.05 * d) * (i > 1) * (d > 0)
        lay(im, 'nh_seahills', tone - (0 if art else 0.6) - 0.5 * (d < 1) + np.clip(d - 1, 0, 6) * (0.36 if art else 0.52) + woods, (d >= 0) & (YY >= P['hor']))
        below = crest(i + 1, art) if i + 1 < len(RIDGES) else None
        for r, x, half, deep, on, off in PONDS[:None if art else 4]:
            if r != i:
                continue
            foot = int(np.min(below[0, max(0, x - half):x + half + 1])) - (deep < 2) - (not art)
            k = np.clip((s - on + 1) / 2, 0, 1) * (1 - np.clip((s - off + 1) / 2, 0, 1))
            deep -= deep > 1 and not art
            for j in range(deep + 1):
                if art:
                    w = half - (1 if j == 0 else 0) - (2 if j == deep and deep > 1 else 0)
                else:  # wide at the far shore, narrow at the near one: the other way up it is a cloud
                    w = half - (2 if j == deep else 0)
                if j == 0:  # the dark woods of the far shore
                    im[box(x - w + 1, foot - deep - 1, x + w - 1, foot - deep - 1) & (YY >= P['hor'])] = colours('nh_seahills', np.array([0.6 + 0.4 * (5 - r)]))[0]
                m = box(x - w + (j == deep), foot - deep + j, x + w, foot - deep + j) & (YY >= P['hor'])
                im[m] = (colours('nh_snowshade', np.full((N, N), 6.6)) * (1 - k) + colours('nh_golddawn', np.full((N, N), 9.6)) * k)[m]


# ---- the summit: one drawing kept as brightness, laid in shade and in sun

SHADE = {'rock': ('nh_schist', 0.0, 0.66), 'snow': ('nh_snowshade', 1.6, 0.52)}
SUNNY = {'rock': ('nh_sunschist', 0.4, 0.88), 'snow': ('nh_rimesun', 1.6, 0.76)}
# slabs, back to front: corners (column, row from the boots), brightness of the upper face, and how much it falls towards the foot
SLABS = [
    (((0, -4), (6, -5), (14, -3), (19, -2), (19, 3), (0, 5)), 5.0, 0.5),
    (((25, 1), (27, -2), (31, -3), (39, -3), (43, -1), (45, 3), (25, 4)), 6.6, 0.9),
    (((43, 2), (47, 1), (55, 3), (64, 6), (64, 10), (44, 9)), 5.4, 0.6),
    (((0, 2), (9, 3), (24, 5), (30, 9), (30, 22), (0, 22)), 5.6, 0.35),
    (((26, 6), (34, 4), (48, 6), (58, 9), (64, 12), (64, 22), (32, 22)), 6.0, 0.4),
]
DRIFTS = [((12, -1), (20, 0), (26, 0), (27, 2), (22, 3), (13, 2)), ((44, 3), (52, 5), (64, 8), (64, 10), (50, 7), (44, 5)), ((24, 5), (32, 3), (36, 3), (30, 7), (33, 12), (31, 12), (27, 8))]


def summit(art):
    g = PLAN[art]['foot']
    top = g + np.interp(XX, [0, 6, 14, 20, 26, 44, 50, 57, 63], [-4, -5, -3, -1, 0, 0, 2, 4, 6]) + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, 31) - 0.5)
    b, what = np.zeros((N, N)), np.full((N, N), '', dtype='<U4')
    on = YY >= np.round(top)
    b[on], what[on] = 5.2, 'snow'
    for i, (pts, h, fall) in enumerate(SLABS):
        m = poly([(x, g + y + 1) for x, y in pts])
        t = np.where(m, np.cumsum(m, 0), 0)
        grain = 1.5 * (vn((XX + 1.6 * YY) / 7.0, (YY - 0.35 * XX) / 1.5, 1.0, 50 + i) - 0.5)
        b[m] = (h + 1.4 * (t <= 1) - fall * np.minimum(t, 9) + grain)[m]
        what[m] = 'rock'
    for pts in DRIFTS:
        m = poly([(x, g + y + 1) for x, y in pts])
        t = np.where(m, np.cumsum(m, 0), 0)
        b[m], what[m] = (6.8 - 0.7 * t)[m], 'snow'
    return b, what


def two(b, what, table):
    out = np.zeros((N, N, 3))
    for k, (name, o, m) in table.items():
        out[what == k] = colours(name, whole(np.clip(o + m * b, 0, 10), 2))[what == k]
    return out


def sunlit(art, s):
    """How much sun each pixel of the summit has, 0 to 1: all that stands higher than the line, which has a soft and slightly uneven edge."""
    y = YY - PLAN[art]['foot'] - LINE[s] + 1.6 * (vn(XX / 6.0, YY / 4.0, 1.0, 77) - 0.5)
    return np.round(np.clip(0.5 - y / 3.0, 0, 1) * 3) / 3


# ---- the hiker

PACK = '''
..yYYy..
.yYYYYY.
.yyYYYYy
.dyyyydd
yyYYdYYY
yyYYdYYY
yYyYYYyY
yYyYYYyY
yyyyyyyy
.yyyyyy.'''
INK = {  # letter: in shade, in the sun
    'o': (('nh_wool', 4.4), ('nh_lamp', 9.0)), 'h': (('nh_cloth_rust', 2.6), ('nh_cloth_rust', 4.6)), 'H': (('nh_cloth_rust', 3.6), ('nh_cloth_rust', 6.4)), 'v': (('nh_wool', 3.6), ('nh_lamp', 7.6)),
    'n': (('nh_hair', 0.4), ('nh_hair', 1.6)), 's': (('nh_skin', 4.4), ('nh_skin', 6.0)), 'u': (('nh_skin', 3.8), ('nh_skin', 5.4)), 'l': (('nh_skin', 5.0), ('nh_skin', 7.0)), 't': (('nh_skin', 5.2), ('nh_skin', 7.4)),
    'e': (('nh_hair', 0.0), ('nh_hair', 0.0)), 'c': (('nh_skin', 2.6), ('nh_skin', 3.4)), 'm': (('nh_skin', 3.0), ('nh_skin', 4.2)),
    'k': (('nh_cloth_teal', 2.2), ('nh_cloth_teal', 4.4)), 'j': (('nh_cloth_teal', 1.4), ('nh_cloth_teal', 3.2)), 'J': (('nh_cloth_teal', 2.4), ('nh_cloth_teal', 5.6)), 'd': (('nh_cloth_teal', 0.4), ('nh_cloth_teal', 1.2)),
    'a': (('nh_cloth_teal', 2.4), ('nh_cloth_teal', 4.4)), 'A': (('nh_cloth_teal', 2.8), ('nh_cloth_teal', 6.4)), 'w': (('nh_cloth_rust', 3.4), ('nh_cloth_rust', 6.0)), 'g': (('nh_wool', 4.2), ('nh_lamp', 8.6)),
    'p': (('nh_timber', 1.8), ('nh_timber', 3.4)), 'P': (('nh_timber', 2.8), ('nh_timber', 5.4)), 'q': (('nh_timber', 0.8), ('nh_timber', 1.8)),
    'y': (('nh_paint_yellow', 1.4), ('nh_paint_yellow', 3.2)), 'Y': (('nh_paint_yellow', 2.2), ('nh_paint_yellow', 5.0)),
    'i': (('nh_steel', 3.4), ('nh_steel', 6.0)),
    'b': (('nh_shutter_black', 1.0), ('nh_shutter_black', 2.0)), 'B': (('nh_shutter_black', 1.8), ('nh_shutter_black', 3.4)),
}
# what each pose is made of: head, body, reaching arm, column, rows above the snow
POSE = {
    'hug': ('level', 'hug', 0, 18, 0), 'stamp': ('level', 'stamp', 0, 18, 0), 'look': ('up', 'hug', 0, 18, 0), 'reach': ('up', 'stand', 1, 18, 0), 'step': ('level', 'step', 0, 21, 0),
    'on': ('level', 'stand', 0, 28, ROCK), 'tip': ('bask', 'tip', 0, 28, ROCK), 'see': ('down', 'warm', 0, 28, ROCK), 'tall': ('up', 'stand', 1, 28, ROCK), 'after': ('level', 'stand', 0, 28, ROCK), 'back': ('down', 'step', 0, 22, 0),
}


def drawn(parts):
    """Sprites (text, column, last row) as a mask and two pictures: in shade and in sun."""
    out = []
    for k in (0, 1):
        T, on = Tones(), np.zeros((N, N), bool)
        for text, x, foot in parts:
            on |= T.sprite(text.strip('\n').split('\n'), x, foot, {c: v[k] for c, v in INK.items()})
        im = np.zeros((N, N, 3))
        T.lay(im)
        out.append(im)
    return on, out[0], out[1]


def hiker(name, art):
    head, body, arm, x, up = POSE[name]
    foot = PLAN[art]['foot'] - up
    dx, h = HEAD[head]
    top = foot - len(BODY[body].strip('\n').split('\n')) + 1
    return drawn([(BODY[body], x, foot), (h, x + dx, top - 1)] + [(ARM, x + 1, top + 2)] * arm)


def shadow(s, art):
    """The hiker's long shadow on the summit, away from the sun: to the left and a little towards us, narrowing."""
    _, _, _, x, up = POSE[WHAT[s]]
    d = x + 4 - XX
    mid = PLAN[art]['foot'] + 1.4 - up * np.clip(1 - d / 6, 0, 1) + 0.16 * d
    return (d >= -3) & (d < 26) & (abs(YY - mid) < 1.6 - 0.03 * d)


def scene(p, art):
    s = (p + FIRST) % BEATS
    im = np.zeros((N, N, 3))
    sky(im, art, s)
    hills(im, art, s)
    b, what = summit(art)
    k = sunlit(art, s)
    on, a, c = hiker(WHAT[s], art)
    k = np.where((what != '') & shadow(s, art), 0.0, k)[..., None]
    land = two(b, what, SHADE) * (1 - k) + two(b, what, SUNNY) * k
    im[what != ''] = land[what != '']
    bag, a2, c2 = drawn([(PACK, 3, PLAN[art]['foot'] - 5)])
    im[bag] = (a2 * (1 - k) + c2 * k)[bag]
    im[on] = (a * (1 - k) + c * k)[on]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunrise')


if __name__ == '__main__':
    skies = {'first sun': [(y, pk.shade('nh_firstsun', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
