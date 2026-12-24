"""mount-washington-rime: two hikers in red lean on the wind on Mount Washington's summit until it stops all at once, and the ice-covered building in front of them lights up; New Hampshire, the opener, on a 64x64 LED panel.

The picture. We stand on the summit and look north. The wind blows from the left, the west. A low rounded block with a stubby tower, a simplified shape of no particular building, lies under rime so thick that only a few dark windows and the bare walls on the lee side show. Every feather of ice points into the wind, and the feathers fan out a little as the air parts round
the building. Torn grey cloud races past under a hard blue sky. In front, on wind-packed snow, two hikers lean far forward: one with a red hood, one with a red shell, a knitted hat and a pole.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The two lean on the wind side by side, and it holds them up. Then it drops. With nothing left to lean on, the first goes down on hands and knees, and the second is saved by a long step and the pole. The cloud has almost stopped, the gap over the mountain widens and low sun comes across the ice from the left.
They stand up and look; the first lifts an arm towards the shining building. The next gust catches that arm, pushes them both back a step, and they lean in again.

How the loop closes. The gust that ends the calm is the wind the loop begins with, and both hikers end in the drawing and on the columns they began in. The near cloud runs 80 columns a loop and repeats every 80, the far one 40 and repeats every 40; the drift on the ground and the snow blown off the roof run 160 columns, a whole number of their repeats. The next cloud takes the sun away
from the left, the way it came.

The face. The building is lower, to stay under row 28, and the hikers are the same. The clock and date stand on still, hard blue sky with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (pages of the Mount Washington Observatory on rime, fog and wind, a CBS Boston report, the Press Herald on a rare calm winter day, a French guide to the White Mountains). The summit is 1,917 m high. It lies in cloud for about 60% of the time; in midwinter the wind reaches hurricane force on about every other day. Rime grows into the wind, from a few
inches to a few feet long, and the lee side stays almost bare. The building there today is a curved concrete one of 1979; a paper on the observatory's site gives a tower of 34 feet, about 10 m.

Sizes. The hikers are 18 rows tall with hood or hat, about 10 px to the metre where they stand. The building is 33 rows to the tower's top, 3.3 px to the metre if that is 10 m, so it lies about three times as far from us as they do.

Where it departs from them. Feathers of 5 to 9 px would be 1.5 to 2.7 m long there, longer than the real ones, so that they can be seen. The masts, the trail sign and the other buildings are left out, and the block is not a portrait of the real one. A wind that holds a person up seldom stops within a second.

Set here for the series: the nh_* ramps and the text pairs; `feather` and `coat` (rime on any wall or post), `Lit` (one drawing in shade and in sun), `light`, `torn` and `cloud`, `banner`, `drift`, `ground`, and the hikers `A` and `B`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-washington-rime'
FRAMES, SPEED = 48, 200
META = {"title": "Rime", "category": "nature",
        "description": "Rime ice buries the summit buildings of Mount Washington while torn cloud races past, and two hikers in red lean on the wind until it stops. "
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


# ---- the two hikers, drawn looking left, into the wind

# Letters: R r d red shell in light, mid and shade; s skin, t the nose, e eye, m mouth; K k trousers; b boots; P p pack; w cuff; g mitten; c C hat, v its band and bobble; o pole; q a loose strap
A = {
    'lean': (13, '''
..RRR...............
.RRrrd..............
.sssrd..............
.sesrd..............
tsssrd..............
.msrrdPPPp..........
..sdRRPPPPp.........
...RRrrPPPPp........
...RRrrrPPPp........
...Rr.rrrPPpqq......
...Rr..rrrdp..qq....
...ww...rrrd........
..ggg....KKkk.......
..gg.....KKkkk......
..........Kkkkk.....
...........Kk.kk....
...........Kk..kk...
..........bbb.bbb...'''),
    'dig': (13, '''
..RRR...............
.RRrrd..............
.sssrd..............
.sesrd..............
tsssrd..............
.msrrdPPPp..........
..sdRRPPPPp.........
...RRrrPPPPp........
...RRrrrPPPpq.......
....Rr.rrPPp.qq.....
....RRr.rrdp........
.....ww.rrrd........
.....ggg.KKkk.......
.....gg.KKKkk.......
.........KKkkk......
..........Kkk.kk....
...........Kk..kk...
..........bbb.bbb...'''),
    'tip': (17, '''
.....RRR............
....RRrrd...........
....sssrd...........
....sesrd...........
...tsssrdPPP........
....msrrdPPPPp......
.....sdRRrrPPPp.....
.....RRRrrrrPPp.....
...RRRr.RrrrrdKk....
..RRr....RrrdKkkk...
.wwr........Kkkkk...
ggg...........Kkk...
gg............Kkkk..
...............Kkkk.
...............Kk.kk
..............bbb.bb'''),
    'down': (18, '''
...RRR...............
..RRrrd..............
..sssrdPPPP..........
..sesrdPPPPPp........
.tsssrRRPPPPpp.......
..msrrRRrrPPpp.......
...sd.RRrrrrrrd......
......RrrrrrrrrKk....
......Rr...rrdKKkk...
.....Rr.......KKkk...
.....ww.......Kkk....
....ggg......KKkkkkbb'''),
    'rise': (14, '''
....RRR.............
...RRrrd............
...sssrd............
...sesrd............
..tsssrdPP..........
...msrrRPPPp........
....sdRRrPPPp.......
.....RRrrrPPp.......
.....RrrrrdPp.......
....RRr.Rrrdp.......
....Rr..Rrrdkk......
....ww.KKkkkkk......
....gggKKkk.kkk.....
.......Kk....kk.....
......Kk.....kk.....
......Kk....kk......
.....bbb...bbb......'''),
    'stand': (13, '''
.........RRR........
........RRrrd.......
........sssrd.......
........sesrd.......
.......tsssrd.......
........msrrd.......
.........sddPP......
........RRrrPPp.....
........RrrRPPPp....
........RrRrdPPp....
........RrRrdPPp....
........RrwrdPp.....
........Rgggd.......
.........Kkkk.......
.........KkKk.......
.........Kk.kk......
.........Kk.kk......
........bbb.bb......'''),
    'half': (13, '''
.........RRR........
........RRrrd.......
........sssrd.......
.g......sesrd.......
gg.....tsssrd.......
ggwRR...msrrd.......
.gwRRRRR.sddPP......
.....RRRRrrrPPp.....
.......rrRrrPPPp....
........RrrrdPPp....
........RrrrdPPp....
........RrrrdPp.....
........Rrrrd.......
.........Kkkk.......
.........KkKk.......
.........Kk.kk......
.........Kk.kk......
........bbb.bb......'''),
    'point': (13, '''
..g.................
.gg......RRR........
.ggg....RRrrd.......
..ww....sssrd.......
..RRR...sesrd.......
...RRR.tsssrd.......
....RRR.msrrd.......
.....RRR.sddPP......
......RRRRrrPPp.....
.......rrRrrPPPp....
........RrrrdPPp....
........RrrrdPPp....
........RrrrdPp.....
........Rrrrd.......
.........Kkkk.......
.........KkKk.......
.........Kk.kk......
.........Kk.kk......
........bbb.bb......'''),
    'rock': (13, '''
..........RRR.......
.g.......RRrrd......
.gg......sssrd......
.ggww....sesrd......
...RRR..tsssrd......
....RRR..msrrd......
.....RRRR.sddrPP....
.......rRRRrrPPPp...
.........RrrrPPPpqq.
.........RrrrdPPp.q.
.........RrrrdPp....
........RrrrdPp.....
........Rrrrd.......
.......KKkkk........
.......KkkKk........
......Kk..kk........
.....Kk....kk.......
....bbb...bbb.......'''),
    'brace': (13, '''
.....RRR............
....RRrrd...........
....sssrd...........
....sesrd...........
...tsssrd...........
....msrrPPP.........
.....sdRRPPPp.......
......RRrrPPPp......
......RrrrrPPpqq....
.......RrrrdPp......
.......Rrwggdp......
........RrrgG.......
........KKkkk.......
.........KkkKk......
.........Kkk.kk.....
..........Kk..kk....
..........Kk..kk....
.........bbb.bbb....'''),
}
B = {
    'lean': (15, '''
.......v............
......ccC...........
.....vvvvC..........
.....sssCC..........
.....sesCC..........
....tsssC...........
.....msddPP.........
......sRRPPPp.......
.......RRrPPPp......
......RRRrrPPp......
.....RRrRrrrdPp.....
....wR...Rrrrdp.....
...ggg....Rrrrd.....
...og.....KKkkk.....
...o.......KkKkk....
..o.........Kk.kk...
..o..........Kk.kk..
.o...........Kk.kk..
.o..........bbb.bbb.'''),
    'dig': (15, '''
.......v............
......ccC...........
.....vvvvC..........
.....sssCC..........
.....sesCC..........
....tsssC...........
.....msddPP.........
......sRRPPPp.......
.......RRrPPPp......
......RRRrrPPpqq....
.....RRrRrrrdPp.....
....wR...Rrrrdp.....
...ggg...RRrrrd.....
...og....KKkkk......
...o......KkkKk.....
..o........Kkk.kk...
..o..........Kk.kk..
.o...........Kk.kk..
.o..........bbb.bbb.'''),
    'tip': (15, '''
....v...............
...ccC..............
..vvvvC.............
..sssCC.............
..sesCC.............
.tsssC..PP..........
..msddRPPPPp........
...sdRRrPPPPp.......
...RRRrrrrPPp.......
..RRr.RrrrrdPp......
..wr...RrrrrdKk.....
.ggg.....RrrKkkk....
..og......KKkkkkk...
..o......KKkk..kk...
..o......Kk.....kk..
.o......Kk......kk..
.o......Kk.......kk.
.o.....bbb......bbb.'''),
    'stand': (14, '''
..........v.........
.........ccC........
........vvvvC.......
........sssCC.......
........sesCC.......
.......tsssC........
........msddPP......
.........sRRPPp.....
........RRRrPPPp....
.......RRrRrdPPp....
......RRrRrrdPPp....
.....wRr.RrrdPp.....
....ggg..Rrrrd......
....og...KKkkk......
...o.....KkKkk......
...o.....Kk.kk......
..o......Kk.kk......
..o.....bbb.bb......'''),
    'rock': (14, '''
............v.......
...........ccC......
..........vvvvC.....
..........sssCC.....
..........sesCC.....
.........tsssC......
..........msddPP....
...........sRRPPp...
.........RRRRrPPPp..
.......RRRrRrrdPPpq.
......RRrr.RrrdPp.q.
.....wRr..RrrrdPp...
....ggg...Rrrrd.....
....og....Kkkk......
...o.....KKkkk......
...o....KKk.kk......
..o.....Kk...kk.....
..o....bbb..bbb.....'''),
}


# ---- the plan of each version

# base: the row on which the summit building stands; feet: the row of the hikers' boots; dx: columns the building is moved; tall: the height of its block and of its tower against the art's, kept under the clock's space on the face; sky: (row, step) on nh_hardblue
PLAN = {
    True: dict(base=42, feet=60, tall=(1.0, 1.0), dx=-2, sky=[(0, 1.8), (18, 3.4), (32, 5.2), (46, 6.4)]),
    False: dict(base=49, feet=62, tall=(0.52, 0.85), dx=-5, sky=[(0, 2.0), (16, 3.0), (27, 3.9), (36, 4.8), (50, 6.4)]),
}

# ---- the wind, pose by pose: columns the near cloud runs in one pose; TURN in all, one repeat of its strip
TURN = 80
WIND = [4] * 11 + [3, 2, 1] + [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 2, 2] + [3, 3, 3, 3, 4, 4]
GONE = np.concatenate([[0], np.cumsum(WIND)])
assert len(WIND) == BEATS and GONE[-1] == TURN, (len(WIND), GONE[-1])


def lull(p):
    """0 while it blows, 1 in the calm."""
    return swell(p, 11, 16, 24, 31)


def light(p, art):
    """How much sun falls on each pixel, 0 to 1: the gap in the cloud brings it from the left, and the next cloud takes it away from the left. The tower's top always keeps a little of it."""
    soft, slant = 34.0, 0.35 * (YY - 30)
    comes = -36 + 15.0 * (p - 11)
    goes = -36 + 17.0 * (p - 22.5)
    u = XX + slant + 7.0 * (vn(XX / 9.0, YY / 7.0, 1.0, 71) - 0.5)
    sun = ease((comes - u) / soft) * (1 - ease((goes - u) / soft)) if p > 11 else 0 * XX
    last = 0.75 * ease(((22 if art else 40) - YY - 0.25 * XX) / 9.0)
    return np.round(np.maximum(sun, last) * 6) / 6


# ---- the sky: hard blue, and torn cloud that races over it

def torn(x, y, seed, period):
    """The body of a sheet of cloud, 0 to 1, drawn out along the wind and torn at every scale; it repeats after `period` columns."""
    x, k = (x + 0.9 * y) / period, period // 16
    return 0.50 * pvn(x * k, y / 7.0, k, seed) + 0.30 * pvn(x * 2 * k, y / 3.4, 2 * k, seed + 1) + 0.20 * pvn(x * 4 * k, y / 1.9, 4 * k, seed + 2)


def cloud(im, art, p):
    q = GONE[p]
    calm = lull(p)
    for seed, pace, tone, cover in ((21, 0.5, 3.5, 0.02), (31, 1.0, 4.4, 0.0)):
        x = XX - int(q * pace)
        period = int(TURN * pace)
        body = torn(x, YY, seed, period)
        if art:
            open_ = 0.50 - cover + 0.10 * calm + 0.0045 * (22 - YY)
        else:
            open_ = 0.475 - cover + 0.08 * calm + 0.03 * np.clip(36 - YY, -1, 9)
        t = body - open_
        a = np.select([t > 0.09, t > 0.045, t > 0.01], [0.92, 0.66, 0.34], 0.0)
        if not art:
            a = np.where(YY < 28, 0.0, a)
        over = torn(x, YY - 2, seed, period) - open_                         # is there cloud above?
        s = tone - 0.9 * np.clip((24 - YY) / 20.0, 0, 1) + 1.9 * np.clip(0.10 - over, -0.05, 0.10) / 0.10 - 5.0 * np.clip(t - 0.10, 0, 0.25)
        im = im * (1 - a[..., None]) + colours('nh_scud', whole(s, 2)) * a[..., None]
    return im


def far(T, art):
    """The next peaks of the range, blue with distance, right of the building."""
    b = PLAN[art]['base']
    top = np.interp(XX, [40, 47, 51, 55, 58, 63], [b + 2, b - 3, b - 7, b - 5.5, b - 6.5, b - 2]) + 1.4 * (vn(XX / 2.6, 0 * XX, 1.0, 5) - 0.5)
    on = (YY >= top) & (XX > 40)
    T.put(on, 'nh_snowshade', whole(4.6 + 1.6 * (vn((XX + YY) / 3.0, YY / 4.0, 1.0, 9) - 0.5) - 0.9 * ((XX - 51) * 0.5 > (YY - top)), 4))


# ---- what the light falls on: one drawing, two sets of colour

class Lit:
    """Snow and rime kept as brightness only (0 deep shade to 10 a lit edge), so that the same drawing can stand in the cloud's shade or in the sun."""
    SHADE = {'rime': ('nh_rime', 0.6, 0.70), 'snow': ('nh_snow', 0.3, 0.52), 'rock': ('nh_granite', 0.0, 0.62)}
    SUN = {'rime': ('nh_rimesun', 0.5, 0.94), 'snow': ('nh_rimesun', 0.8, 0.82), 'rock': ('nh_granite', 0.6, 0.72)}

    def __init__(self):
        self.h = np.zeros((N, N))
        self.what = np.full((N, N), '', dtype='<U5')

    def put(self, on, what, h):
        self.h[on] = np.broadcast_to(h, (N, N))[on]
        self.what[on] = what

    def dot(self, x, y, what, h):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.h[y, x], self.what[y, x] = h, what

    def lay(self, im, sun):
        h = np.clip(self.h, 0, 10)
        for what in self.SHADE:
            on = self.what == what
            a, b = [colours(n, whole(o + k * h, 2)) for n, o, k in (self.SHADE[what], self.SUN[what])]
            s = sun[..., None]
            im[on] = (a * (1 - s) + b * s)[on]


def feather(L, x, y, long, thick, h, rise=0.0):
    """One feather of rime: its root at (x, y), its tip `long` pixels to the left, into the wind, and `rise` rows higher; lit along its upper edge and at the tip, violet beneath."""
    n = max(1, int(round(long)))
    for i in range(n + 1):
        t = i / n
        half = 0.5 * thick * (1 - t) ** 0.6
        mid = y - rise * t ** 1.3
        a, b = int(round(mid - half)), int(round(mid + half))
        for r in range(a, b + 1):
            f = (r - a) / max(1, b - a)
            L.dot(int(round(x)) - i, r, 'rime', h + (1.4 - 3.6 * f if b > a else 1.0) + 1.8 * t)


def coat(L, on, seed, base, mid, tall, dx=5.2, dy=3.2, size=1.0):
    """A wall under rime: feathers of unlike length, each overlapping the root of the next one to windward; they fan out as the wind parts round the building (`mid`: the row on which it blows level, `tall`: half its height)."""
    rnd = np.random.RandomState(seed)
    ys, xs = np.nonzero(on)
    spots = []
    y = ys.min() + 0.5
    while y <= ys.max() + 1:
        x = xs.min() + rnd.uniform(1, 5)
        while x <= xs.max() + 1:
            spots.append((x, y + rnd.uniform(-1.4, 1.4)))
            x += rnd.uniform(0.7, 1.4) * dx
        y += dy
    for x, y in sorted(spots):
        cx, cy = min(N - 1, max(0, int(x) - 1)), min(N - 1, max(0, int(y)))
        big = rnd.uniform(0.7, 1.5) * size
        h, up = base[cy, cx] + rnd.uniform(-0.8, 0.8), 3.0 * (mid - y) / tall + rnd.uniform(-0.8, 1.2)
        if on[cy, cx]:
            feather(L, x, y, 5.4 * big, 2.6 * big, h, up * big)


def building(L, art):
    """A low rounded block with a stubby tower, drawn in the art's rows; `at` moves a row to where it falls in this version."""
    (low, high), base, X = PLAN[art]['tall'], PLAN[art]['base'] + 3, PLAN[art]['dx']
    col, roof = XX - X, base - 21 * low

    def at(y):
        return base - (45 - y) * low if y >= 24 else roof - (24 - y) * high
    row = np.where(YY >= roof, 45 - (base - YY) / low, 24 - (roof - YY) / high)      # and back: the art's row of a pixel
    k, size = (low + high) / 2, 1.0 if art else 0.8
    main = (row >= 24 + np.clip(col - 38, 0, 11) ** 2 * 0.07) & (YY <= base) & (col >= 9) & (col <= 48)
    tower = (col >= 13) & (col <= 26) & (row >= 12) & (row <= 25)
    ragged = 41.5 + 2.5 * (vn(YY / 2.4, 0 * XX, 1.0, 40) - 0.5) + 0.10 * (row - 30)          # where the ice ends and the lee corner's bare wall begins
    L.put(main, 'rock', whole(3.9 - 1.0 * (row < 30) - 0.8 * (np.floor(row) % 5 == 0) + 0.7 * (col == 48), 2))
    wash = 6.6 - 0.06 * (col - 9) - 0.10 * (row - 24) + 2.0 * (vn(col / 7.0, YY / 5.0, 1.0, 12) - 0.5)
    wash = wash + (0 if art else 0.7)
    L.put(main & (col < ragged), 'rime', np.clip(wash - (3.6 if art else 2.2), 0.6, 6))
    L.put(tower, 'rime', np.clip(3.2 - 0.24 * (col - 19), 1, 6))
    coat(L, main & (col < ragged), 5 if art else 9, wash, at(38), 14 * low, size=size)
    coat(L, tower & (col < 24), 8, np.clip(6.8 - 0.26 * (col - 17), 2.2, 8), at(24), 13 * high, size=size)
    L.put(tower & (col >= 24) & (row >= 14.5), 'rock', whole(3.6 - 0.8 * (row < 17), 2))     # the tower's own strip of bare wall, out of the wind
    for x, y, long, h in ((24, 41.4, 5, 4.6), (27, 38.5, 6, 5.4), (32, 40, 6, 4.8), (29, 42.5, 6, 4.0), (35, 37.5, 5, 5.2)):          # low on the wall, where the rows leave a hole
        feather(L, x + X, at(y), long * size, 2.8 * size, h, 0.6 * low)
    # windows, unlike: what the ice has left of them
    for x0, y0, x1, y1 in PANES[art]:
        a, b = int(round(at(y0))), int(round(at(y1)))
        L.put(box(x0 + X, a, x1 + X, b), 'rock', 0.8)
        L.put(box(x0 + X, a, x1 + X, a), 'rock', 2.4)
        if y0 < 24:
            continue
        feather(L, x1 + X + 1, b, 3, 2.0 * size, 6.0, -0.6)
        feather(L, x1 + X + 2, a - 1, x1 - x0 + 3, 2.0 * size, 6.8, 0.4)
    # roof edges: a thick lip of longer feathers, longest at the corners
    rnd = np.random.RandomState(3)
    for x in range(11, 50, 3):
        feather(L, x + X + 1, at(24.6 + max(0, x - 40) ** 2 * 0.07) + rnd.uniform(-0.4, 0.9) * k, rnd.uniform(4.5, 7.5) * size, 3.0 * size, 7.0, rnd.uniform(1.2, 3.0) * k)
    for x in range(14, 30, 3):
        feather(L, min(x + 1, 27) + X, at(12.4) + rnd.uniform(-0.4, 0.5) * k, rnd.uniform(4.5, 7) * size, 3.0 * size, 7.2, rnd.uniform(1.0, 2.0) * k)
    # the wind side: corners and rails, out in the air
    for x, y, long, thick, rise in WINDWARD:
        if art or thick > 2.5:
            feather(L, x + X + 2, at(y), long * size, thick * size, 6.6, rise * k)


# windows: left, top, right, bottom
PANES = {True: ((27, 31, 34, 33), (38, 31, 39, 33), (18, 17, 21, 18)), False: ((14, 30, 19, 34), (18, 17, 21, 18))}
# feathers on the building's wind side: root, length, thickness, rows the tip rises
WINDWARD = ((12, 13, 9, 3.6, 3.4), (13, 16, 6, 2.4, 1.6), (13, 19, 9, 3.2, 1.6), (13, 22, 5, 2.4, 0.4),
            (9, 26, 8, 3.6, 3.4), (10, 29, 5, 2.4, 1.4), (9, 32, 9, 3.4, 1.6), (10, 35, 6, 2.6, 0.2), (9, 38, 8, 3.0, -0.6), (9, 41, 5, 2.4, -1.4))


def ground(L, art):
    """The summit's dome of hard snow: a broad lit back, one long hollow of shade, and stones with their own small feathers."""
    P = PLAN[art]
    b, f = P['base'], P['feet']
    top = np.interp(XX, [0, 8, 26, 44, 63], [b + 4, b + 1, b, b + 1, b + 7]) + 0.8 * (vn(XX / 5.0, 0 * XX, 1.0, 14) - 0.5)
    on = YY >= top
    d = YY - top
    u = d / (N - top)
    h = 6.4 - 1.2 * u + 1.7 * (vn(XX / 15.0 - YY / 16.0, YY / 9.0 + XX / 30.0, 1.0, 17) - 0.5)
    # three long drifts that run down the slope to the right: each crest catches the light, each lee is blue
    for x0, y0, x1, fall, deep, wide in ((-4, 5.0, 40, 0.24, 2.2, 5.0), (22, 5.5, 66, 0.30, 1.8, 4.5), (-6, 13.0, 34, 0.16, 1.8, 4.0)):
        k = (YY - b - y0 - fall * (XX - x0) - 1.2 * np.sin(XX / 7.0 + y0)) / (wide * (1.0 if art else 0.8))
        ends = ease((XX - x0) / 10.0) * ease((x1 - XX) / 14.0)
        h = h + ends * np.where((k >= 0) & (k < 1), -deep * (1 - k), np.where((k < 0) & (k > -0.4), 0.9, 0.0))
    L.put(on, 'snow', np.clip(whole(h, 2), 0, 10))
    L.put(on & (d < 1), 'snow', 7.8)
    lee = 5.0 * np.exp(-((XX - 47 - P['dx']) / 7.0) ** 2) * P['tall'][0]                # the drift behind the lee corner
    on = (YY >= top - lee) & (YY < top) & (XX > 36 + P['dx'])
    L.put(on, 'snow', whole(5.4 - 0.16 * (XX - 44 - P['dx']) + 0.5 * (YY - top + lee < 1), 2))
    for x, y, a, c in ((5, b + 12, 4, 2), (13, f + 2, 6, 2.2)) + (((60, b + 11, 4, 2),) if art else ()):
        r = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / c)
        L.put((r < 1) & (YY <= y + 1), 'rock', whole(2.6 - 0.3 * (XX - x), 2))
        L.put((r >= 1) & (r < 1.5) & (YY > y) & (XX > x - a), 'snow', 3.4)
        for i in range(3):
            feather(L, x + a * 0.6 - i * a * 0.55, y - c + 0.6 + i * 0.5, 3.2 + (i % 2), 1.6, 6.8, 0.2)


# ---- the hikers

INK = {
    'both': dict(R=('nh_parka', 5.8), r=('nh_parka', 4.4), d=('nh_parka', 2.8), e=('nh_hair', 0.0), b=('nh_shutter_black', 1.6), o=('nh_steel', 2.6), g=('nh_shutter_black', 2.4)),
    'A': dict(s=('nh_skin', 7.6), t=('nh_skin', 8.6), m=('nh_skin', 5.8), K=('nh_asphalt', 4.0), k=('nh_asphalt', 2.6), P=('nh_drygrass', 4.4), p=('nh_drygrass', 2.4), w=('nh_drygrass', 6.0), q=('nh_drygrass', 3.0), G=('nh_shutter_black', 2.4)),
    'B': dict(s=('nh_skin', 4.4), t=('nh_skin', 5.4), m=('nh_skin', 3.0), K=('nh_denim', 3.4), k=('nh_denim', 2.0), P=('nh_cloth_teal', 4.0), p=('nh_cloth_teal', 2.4), w=('nh_cloth_teal', 5.6), q=('nh_cloth_teal', 3.2), c=('nh_shutter_black', 4.4), C=('nh_shutter_black', 2.8), v=('nh_cloth_plum', 6.4)),
}
A_AT, B_AT = 32, 56
WHAT_A = ['lean', 'lean', 'dig', 'dig', 'lean', 'lean', 'lean', 'dig', 'dig', 'lean', 'lean', 'lean', 'lean', 'tip', 'down', 'down', 'down', 'down', 'rise', 'stand', 'stand', 'stand', 'half', 'point', 'point', 'point', 'point', 'rock', 'rock', 'brace', 'lean', 'lean']
WHAT_B = ['lean', 'lean', 'lean', 'dig', 'dig', 'lean', 'lean', 'lean', 'dig', 'dig', 'lean', 'lean', 'lean', 'lean', 'tip', 'tip', 'tip', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'stand', 'rock', 'rock', 'rock', 'lean']
assert len(WHAT_A) == len(WHAT_B) == BEATS


def hiker(T, who, name, at, foot):
    anchor, text = (A if who == 'A' else B)[name]
    return T.sprite(text.strip('\n').split('\n'), at - anchor, foot, {**INK['both'], **INK[who]})


_STILL = {}


def still(art):
    if art not in _STILL:
        T, L = Tones(), Lit()
        T.put(YY >= 0, 'nh_hardblue', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        F = Tones()
        far(F, art)
        building(L, art)
        ground(L, art)
        _STILL[art] = T, F, L
    return _STILL[art]


def drift(im, art, p):
    """Loose snow that the wind lifts off the crest and carries along the ground; it settles when the wind drops."""
    P = PLAN[art]
    a = 1 - lull(p)
    x = XX - 2 * GONE[p]
    for foot, high, most, seed in ((P['base'] + 6, 5.0, 0.55, 51), (P['feet'] + 1, 4.0, 0.5, 54)):
        crest = foot - high * (0.3 + 0.9 * pvn(x / 10.0, 0 * XX, 16, seed))
        t = pvn((x + 2.6 * YY) / 5.0, YY / 4.0, 32, seed + 1) - 0.45
        on = (YY >= crest) & (YY <= foot) & (t > 0)
        k = most * a * np.where(on, np.where(t > 0.16, 1.0, 0.5), 0.0)[..., None]
        im = im * (1 - k) + colours('nh_snow', np.full((N, N), 7.0)) * k
    return im


def banner(im, art, p):
    """Snow torn off the roof's lee end: it widens and thins as it goes down the wind, and is not there in the calm."""
    P = PLAN[art]
    root, row = 47 + P['dx'], P['base'] + 3 - 19 * P['tall'][0]
    u = XX - root
    x = XX - 2 * GONE[p]
    mid = row - 0.10 * u + 1.6 * (pvn(x / 8.0, 0 * XX, 20, 61) - 0.5)
    t = 1 - abs(YY - mid) / (1.2 + 0.20 * u) + 1.1 * (pvn((x + YY) / 4.0, YY / 1.8, 40, 62) - 0.5)
    k = (1 - lull(p)) * np.clip(1.1 - u / 22.0, 0, 1) * np.where(u >= 0, np.select([t > 0.7, t > 0.3], [0.7, 0.35], 0.0), 0.0)
    if not art:
        k = np.where(YY < 28, 0.0, k)
    k = (np.round(k * 5) / 5)[..., None]
    return im * (1 - k) + colours('nh_snow', np.full((N, N), 6.0)) * k


def scene(p, art):
    p %= BEATS
    T, F, L = still(art)
    sun = light(p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    F.lay(im)
    im = banner(cloud(im, art, p), art, p)
    L.lay(im, sun)
    im = drift(im, art, p)
    foot = PLAN[art]['feet']
    H = Tones()
    for x, who, name in ((A_AT, 'A', WHAT_A[p]), (B_AT, 'B', WHAT_B[p])):
        im[box(x - 4, foot + 1, x + 4, foot + 1)] *= 0.86
        hiker(H, who, name, x, foot)
    H.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rime')


if __name__ == '__main__':
    skies = {'hard blue': [(y, pk.shade('nh_hardblue', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
