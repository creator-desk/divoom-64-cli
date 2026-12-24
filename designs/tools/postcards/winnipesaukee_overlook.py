"""winnipesaukee-overlook: a hiker and a dog sit with their eyes shut in the wind above a frozen lake full of islands; the wind drops, the hiker trusts it and gets out the map; New Hampshire, held for 28 December 2028, on a 64x64 LED panel.

The picture. A bare granite top, late on a winter afternoon, the sun low at the left. A black and tan setter with a red neckerchief sits on the rock, looking left into the wind, its ears straight out behind it. Beside it sits a hiker in a violet hat with ear flaps, a rust jacket and blue trousers, back against a teal pack, and the flaps of the hat stream just as the dog's ears do. Far below lies the lake, white and level to a line of low hazy hills: fifteen dark wooded islands of unlike sizes (eight on the face), smaller and closer together with distance, each with a gold rim toward the sun and a long blue shadow, all to the right, and two long cracks in the ice.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Both sit in the wind with their eyes shut (28-4). The wind drops: ears, neckerchief and flaps sink one after another (5-7). Each opens an eye, and they look at each other (7-10). The hiker takes the chance, pulls out the map from under a leg (11), unfolds it and reads (12-16). The dog's ears lift first (16-17), then the map is blown hollow (17) and lands flat on the hiker's face (18-19). Pulled down again, it shows the hiker staring at the dog, which has not moved (20-25). The map is folded up and goes back under the leg (26-27), and the hiker shuts both eyes too (29).

How the loop closes. The last pose is the first: map under the leg, one corner showing, eyes shut, ears and flaps out. Nothing has been lost, and the next lull will tempt the hiker again. The loose snow runs 128 columns a loop, twice round.

The face. The hills stand sixteen rows lower than in the art, so the lake is seen at a flatter angle with fewer islands; the figures sit one row lower. The clock and date stand on still blue sky with the dark text pair, and nothing above row 28 moves.

Facts, from written sources (two encyclopedias, a kennel club's breed standard, hikers' pages on Mount Major). The lake is about 34 km long and up to 14 km wide, with some 260 islands, half of them under a tenth of a hectare; Mount Major, in the Belknap Range at its southern end, is about 545 m high with a bare granite top over the widest water. A Gordon setter stands 58 to 69 cm at the shoulder, black with tan on muzzle, chest and legs, with a long feathered coat.

Sizes. The dog is 21 rows from paws to crown, sitting, the hiker 29 from the rock to the bobble of the hat: about 25 and 29 px to the metre. The map is 16 px wide, 55 cm.

Where it departs from them. The top is an invented one, not a portrait of Mount Major: the sun is ahead at the left, so we look west to south-west. The islands are drawn many times too tall for their width, or they would be one row thick. The far hills are lower and plainer than the real ones. Its widest water has frozen over in January or February in recent years; the plan asks for it frozen in the last week of December. No fishing huts: the series leaves them out.

Set here for the series: the ramps nh_lowsun, nh_lakeice, nh_isle, nh_farhill, nh_ledgesun, nh_setter and nh_flaphat; `isles` with `FORMS` and `ISLES` (wooded islands with a sunny rim and a dragged shadow), `lake` with `CRACKS`, `summit`, `wisps` (loose snow that runs with the wind and stops with it), `sheet` with `PRINT` (a printed sheet bent to any shape, column by column), `dog` with `DOGHEAD` and `EARS`, `hiker` with `HEAD`, `FLAPS`, `ARM` and `MAP`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'winnipesaukee-overlook'
FRAMES, SPEED = 48, 200
META = {"title": "Winnipesaukee", "category": "nature",
        "description": "On a bare granite top in New Hampshire, a hiker and a dog sit with their eyes shut in the wind above frozen Lake Winnipesaukee and its snowy islands. Then the wind drops, and out comes the map. "
                       "#newhampshire #dog #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nh_lowsun': pk.make_ramp(['#3E6AA8', '#7CA2C8', '#A8C0CC', '#DCD4B4', '#F8DA94', '#FFECB4']),
    'nh_lakeice': pk.make_ramp(['#3E5A96', '#6888BC', '#A2B8D0', '#CED5D8', '#EADFC8', '#FFF0C8']),
    'nh_isle': pk.make_ramp(['#101C3A', '#1C3450', '#30505F', '#64806F', '#C8B684', '#FFE9B0']),
    'nh_farhill': pk.make_ramp(['#3C5488', '#5C74A2', '#8094B6', '#A6B0BE', '#D0C6B2', '#F2DEB0']),
    'nh_ledgesun': pk.make_ramp(['#242848', '#42486A', '#6C6C82', '#A09490', '#D8BE9C', '#FFE8B8']),
    'nh_setter': pk.make_ramp(['#080A1C', '#12162E', '#222B4C', '#42547E', '#8092B4', '#D4D8D8']),
    'nh_flaphat': pk.make_ramp(['#1E1240', '#3E2468', '#683C98', '#9A66BE', '#CE9EDA', '#F6E0EE']),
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
FINE = ('nh_lowsun', 'nh_lakeice', 'nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice',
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


def cover(pts, x0, y0, sub=4):
    """The pixels at least half inside an outline of (x right, y up) points placed at column x0 and row y0 (the row its y 0 stands on)."""
    P = [(x0 + a, y0 + 1 - b) for a, b in pts]
    o = (np.arange(sub) + 0.5) / sub
    X = (np.arange(N)[:, None] + o).ravel()
    gx, gy = np.meshgrid(X, X)
    on = np.zeros(gx.shape, bool)
    j = len(P) - 1
    for i, (xi, yi) in enumerate(P):
        xj, yj = P[j]
        if yi != yj:
            on ^= ((yi > gy) != (yj > gy)) & (gx < (xj - xi) * (gy - yi) / (yj - yi) + xi)
        j = i
    return on.reshape(N, sub, N, sub).mean((1, 3)) >= 0.5


def limb(a, b, ra, rb, x0, y0):
    """The pixels of a limb from a to b (x right, y up, as in `cover`), half widths ra and rb."""
    (ax, ay), (bx, by) = a, b
    ax, bx, ay, by = x0 + ax, x0 + bx, y0 + 1 - ay, y0 + 1 - by
    dx, dy = bx - ax, by - ay
    t = np.clip(((XX + 0.5 - ax) * dx + (YY + 0.5 - ay) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX + 0.5 - ax - t * dx, YY + 0.5 - ay - t * dy) <= ra + (rb - ra) * t


def rows(text):
    return text.strip('\n').split('\n')


# ---- the dog, a black and tan setter, sitting, looking left into the wind
# Letters: K k black coat and its sheen, l its sunlit edge; t T u tan in mid, light and shade; N nose, m the line of the mouth, c the closed lid, w o the open eye; O r R the neckerchief
DOGINK = dict(K=('nh_setter', 1.0), k=('nh_setter', 2.6), s=('nh_setter', 3.6), l=('nh_setter', 5.0), t=('nh_dog', 5.0), T=('nh_dog', 6.6), u=('nh_dog', 3.6), N=('nh_setter', 0.0), m=('nh_dog', 1.6), c=('nh_setter', 6.6),
              w=('nh_paint_cream', 8.0), o=('nh_setter', 0.0), O=('nh_parka', 6.0), r=('nh_parka', 4.6), R=('nh_parka', 3.0))
DOGBODY = rows('''
.....KKKKK..............
...lkKKKKKK.............
..lkkKKKKKKK............
..lkkKKKKKKKK...........
..ltkkKKKKKKKK..........
..lttkKKKKKKKKK.........
...ltkKKKKKKKKKK........
...lkkKKKKKkkkKK........
...lkKKKKKKKkkskK.......
...lkKKKKKKKKkksK.......
...lkKKKKKKKKkkkKK...KK.
...ltuKKKKKKkkkKKKKKKkkK
..lttuKKkkkkkkKKKKKKKK..
.TTttuTTttuKKKKKKKK.....''')
DOGHEAD = {
    'bliss': '''
......KKKK.
.....KttKKK
...tTKKKKKK
NTTTtKccKKK
NTTTTtKKKKK
.mmmttKKKK.
..uutkKKKK.
....kKKKK..''',
    'eye': '''
......KKKK.
.....KttKKK
...tTwoKKKK
NTTTtKKKKKK
NTTTTtKKKKK
.mmmttKKKK.
..uutkKKKK.
....kKKKK..''',
    'back': '''
.KKKK......
KKKttK.....
KKKowKTt...
KKKKKKtTTTN
KKKKKtTTTTN
.KKKKttmmm.
.KKKKkuu...
..KKKKk....''',
}
# the ears by state: where their first column stands against the head's, rows below the head's top, and the drawing
EARS = {
    'up1': (8, 0, '''
.sssss...
skkkkkkk.
KKKKKKKKkk
KKKKkkKKKK
.Kkk..kk.k'''),
    'up2': (8, 1, '''
sssk.....
KKkkkkkss.
KKKKKKKKKk
.KKKKKKKk.
...kkk.k..'''),
    'half': (7, 1, '''
.KKk....
kKKKKk..
.kKKKKKk
..kKKKKK
....kKKk
.....k.k'''),
    'limp': (6, 1, '''
.kKK.
kKKKK
kKKKK
kKKKK
kKKKk
.KKKk
.kKk.
..k..'''),
}


def dog(T, x, foot, head='bliss', ears='up1', scarf=0):
    """The dog, its front paws' first column at x."""
    T.sprite(DOGBODY, x, foot, DOGINK)
    y = foot - 20                                                                             # the head's top row
    T.sprite(rows(DOGHEAD[head]), x - 3 + (3 if head == 'back' else 0), y + 7, DOGINK)
    T.sprite(['.rOOOr.', '..RrrrR'], x + 2, foot - 12, DOGINK)
    if scarf is not None:
        T.sprite([['rOOOO..', 'RrOrrOO', '.R..R..'], ['rOO....', 'RrrOOO.', '..R.rrO'], ['rO.', 'rO.', 'Rr.', '.R.']][scarf], x + 9, foot - 11 + (scarf == 2), DOGINK)
    a, b, art = EARS[ears]
    if head == 'back':
        a, b, art = 2, 1, EARS['limp'][2]
    r = rows(art)
    T.sprite(r, x - 3 + a, y + b + len(r) - 1, DOGINK)


# ---- the hiker, seated on the rock, looking left
# Letters: H h d the hat in light, mid and shade, f F its fleece; s S skin and its shade, n nose, c closed lid, o eye, m mouth, b hair
HIKINK = dict(H=('nh_flaphat', 6.2), h=('nh_flaphat', 4.6), d=('nh_flaphat', 3.0), f=('nh_paint_cream', 7.0), F=('nh_paint_cream', 5.0), s=('nh_skin', 6.6), S=('nh_skin', 5.2), n=('nh_skin', 6.9), c=('nh_skin', 4.2),
              o=('nh_hair', 0.0), m=('nh_skin', 4.2), M=('nh_skin', 5.2), b=('nh_hair', 1.0), v=('nh_skin', 6.0))
HEAD = {
    'bliss': '''
....HH....
..HHHhhh..
.HHhhhhhd.
.HHhhhhhdd
.fffffffhd
.ssssssHhd
.sccssShhd
nssssvSHhd
.ssMsvSbbb
.Mmsssbbb.
.sssssbb..''',
    'eye': '''
....HH....
..HHHhhh..
.HHhhhhhd.
.HHhhhhhdd
.fffffffhd
.ssssssHhd
.sosssShhd
nssssvSHhd
.ssssvSbbb
.Mmsssbbb.
.sssssbb..''',
}
FLAPS = {
    'up1': (6, 4, '''
...ddhhd.
hhHHHHHHh
hhhhhhhhh
dFffhhhhd
..FffffF.'''),
    'up2': (6, 4, '''
.ddhd....
hhHHHhh..
hhhhhHHHh
dffhhhhhh
.FFfffhhd
....FFfF.'''),
    'half': (6, 4, '''
hhHh...
hhhHHh.
dhhhhHh
.fhhhhh
.FffhhF
...FfF.'''),
    'limp': (6, 4, '''
Hhd
Hhd
Hhd
Hhd
Hhd
fff'''),
}
COAT = 'nh_cloth_rust'

# ---- the map: paper P, the lake on it B, its shore and islands G. It is drawn a column at a time, so that it can be bent like cloth and keep its picture
PRINT = rows('''
PPPPPPPPPPPPPPPP
PGGGGGPGGGGPGGGP
PGGGBBBGGGGGGGGP
PGGBBBBBBBGGGGGP
PPGBBGBBBBBBGGPP
PGGBBBBBGGBBBGGP
PGGGBBBBBBBBBGGP
PGGGGGBBGBBBBGGP
PPGGGGGBBBBGGGPP
PGGGGGGGBBGGGGGP
PPPPPPPPPPPPPPPP''')
PAPER = dict(P=('nh_paint_cream', 8.4), G=('nh_paint_green', 6.6), B=('nh_paint_blue', 5.6))


def sheet(T, x, foot, columns):
    """The open map bent to any shape: for each panel column (dx, top, bottom, u, dark): how far right of the boots, its two ends in rows above the foot, which of the sixteen columns of the print it shows, how many steps it is shaded."""
    for dx, top, low, u, dark in columns:
        for y in range(low, top + 1):
            v = (top - y) / max(1, top - low)
            ch = PRINT[int(round(v * 10))][min(15, max(0, u))]
            T.dot(x + dx, foot - y, PAPER[ch][0], PAPER[ch][1] - dark - (1.0 if abs(v - 0.5) < 0.5 / (top - low + 1) else 0))


# four panels, folded this way and that
OPEN = [(-7 + i, 23 - (i + 1) // 3 + (i % 8 in (4, 5, 6, 7)) * 0, 13 - (i + 1) // 3, i, (0, 0, 0, 0.6, 2.2, 1.9, 1.9, 1.6, 0, 0, 0, 0.6, 2.2, 1.9, 1.9, 1.6)[i]) for i in range(16)]
# blown hollow toward the face
BELLY = [(-4 + i, (21, 20, 20, 20, 20, 21, 21, 22, 22, 22, 23, 23, 23)[i], (9, 10, 11, 12, 12, 13, 13, 13, 13, 13, 12, 12, 11)[i], (0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 15)[i], (0, 0.6, 1.6, 2.4, 2.2, 1.8, 1.4, 1.0, 0.6, 0.2, 0, 0, 0)[i]) for i in range(13)]
# flat round the face, its loose end flying behind
FACE = [[(3 + i, t, b, i * 16 // 20, d) for i, (t, b, d) in enumerate(zip(
    (21, 23, 24, 25, 25, 25, 25, 25, 25, 24, 24, 23, 23, 23, 24, 25, 25, 25, 24, 24), (18, 14, 13, 12, 11, 11, 11, 11, 12, 13, 13, 13, 13, 13, 14, 15, 15, 15, 14, 14), (1.6, 0.4, 0, 0, 0, 0.4, 0, 0.8, 1.6, 2.4, 2.2, 1.4, 0.4, 0, 0, 0.8, 2.0, 2.2, 1.2, 0.2)))],
        [(3 + i, t, b, i * 16 // 20, d) for i, (t, b, d) in enumerate(zip(
    (21, 23, 24, 25, 25, 25, 25, 25, 25, 25, 25, 25, 24, 23, 22, 22, 22, 23, 24, 24), (18, 14, 13, 12, 11, 11, 11, 11, 12, 13, 14, 15, 15, 14, 13, 12, 12, 13, 14, 14), (1.6, 0.4, 0, 0, 0.6, 0, 0, 0.8, 1.6, 2.2, 1.4, 0.2, 0, 0.8, 2.0, 2.4, 1.6, 0.4, 0, 0)))]]
# pulled down to the chest
HALF = [(1 + i, t, b, i * 16 // 18, d) for i, (t, b, d) in enumerate(zip(
    (15, 16, 16, 17, 17, 17, 17, 17, 17, 18, 18, 18, 17, 17, 17, 18, 19, 19), (11, 9, 8, 7, 7, 7, 7, 8, 8, 9, 9, 10, 9, 9, 9, 10, 11, 11), (1.6, 0.4, 0, 0, 0.8, 0, 0, 0.6, 1.6, 2.2, 1.2, 0, 0, 0.6, 1.8, 2.2, 1.0, 0)))]
SHEETS = {'open': OPEN, 'belly': BELLY, 'face': FACE[0], 'face2': FACE[1], 'half': HALF}
# crushed or folded: columns and rows from the boots to the lower left corner, and the drawing. P p q paper in light, shade and deep shade, B b the lake, G g the land
MAPINK = dict(P=('nh_paint_cream', 8.0), p=('nh_paint_cream', 5.6), q=('nh_paint_cream', 3.8), B=('nh_paint_blue', 5.6), b=('nh_paint_blue', 4.2), G=('nh_paint_green', 6.4), g=('nh_paint_green', 5.0))
MAP = {
    'bunch1': (0, 9, '''
....PPp.....
.PPPGpPPPp..
PPPGBqPBPPp.
.pPBBpqBGPPp
.pqpBPpGGpq.
..pqPpPGpq..
....q.Pp....'''),
    'bunch2': (0, 9, '''
...PPp......
.PPGGpPPPp..
PPGGBqPBBPp.
PpPBBpqGBPp.
.pqBBPpGGPpq
..pqPpqGPpq.
...q..Pp....'''),
    'folded': (3, 10, '''
PPPPPP
PGGBBp
PGBBBp
PGBGBp
PGGBBp
PPPPPp'''),
    'under': (6, 0, '''
.PPPP
PBBGP'''),
}
# where the far mitten holds it
FAR = {'open': (-7, 13), 'belly': (-4, 11), 'face': (3, 21), 'face2': (3, 19), 'half': (1, 14), 'bunch1': (0, 12), 'bunch2': (0, 13)}
# the near arm by pose: shoulder, elbow, wrist
ARM = {'rest': ((13.0, 15.6), (11.8, 9.6), (7.6, 9.8)), 'open': ((13.0, 15.6), (13.0, 9.4), (10.4, 9.4)), 'face': ((13.0, 15.0), (9.6, 9.4), (6.6, 12.6)), 'half': ((13.0, 15.6), (12.4, 9.0), (8.4, 9.6)),
       'folded': ((13.0, 15.6), (12.8, 9.8), (9.6, 11.4)), 'down': ((13.0, 15.6), (14.4, 9.0), (11.6, 4.2))}
ARM.update(belly=ARM['open'], face2=((13.0, 15.0), (9.8, 9.0), (6.8, 11.4)), bunch1=ARM['half'], bunch2=ARM['half'])


def hiker(T, x, foot, head='bliss', flaps='up1', do='rest', nod=0):
    """Seated with the knees up: x is the first column of the boots. `do` is what the hands and the map are at; `nod` bends the head forward by a pixel."""
    def put(m, name, s):
        T.put(m, name, s)
    put(cover([(17, 0), (23.6, 0), (24.4, 9), (22.4, 14), (17, 14)], x, foot), 'nh_cloth_teal', 2.4)                 # the pack behind the back
    put(cover([(17, 11), (24.4, 8.6), (24.2, 10.4), (22.4, 14), (17, 14)], x, foot), 'nh_cloth_teal', 3.4)
    put(cover([(17, 10.2), (24.4, 7.8), (24.4, 8.8), (17, 11.2)], x, foot), 'nh_cloth_teal', 0.8)
    put(cover([(7, 18.0), (13, 19), (17, 16), (18.4, 8), (18, 1), (9.4, 1), (9, 8)], x, foot), COAT, 4.6)
    put(cover([(14, 18), (17, 16), (18.4, 8), (18, 1), (14.4, 1), (15, 9)], x, foot), COAT, 3.2)
    put(cover([(5, 0), (15, 0), (12, 5), (7, 9), (5, 3)], x, foot), 'nh_denim', 1.0)
    if do in ('rest', 'down'):
        a, b, art = MAP['under']
        T.sprite(rows(art), x + a, foot - b, MAPINK)
    put(limb((13.6, 2.8), (6.4, 9.2), 2.7, 2.1, x, foot), 'nh_denim', 3.8)
    put(limb((6.0, 9.2), (3.4, 2.0), 1.9, 1.5, x, foot), 'nh_denim', 4.6)
    put(cover([(0, 0), (6, 0), (6, 2.6), (2.6, 3)], x, foot), 'nh_timber', 3.0)
    put(cover([(7, 17.0), (13.2, 17.4), (13.6, 19), (7, 18.2)], x, foot), COAT, 2.6)
    h = rows(HEAD[head])
    T.sprite(h, x + 5 - nod, foot - 18 + nod, HIKINK)
    a, b, art = FLAPS[flaps]
    r = rows(art)
    T.sprite(r, x + 5 + a - nod, foot - 27 + b + nod + len(r) - 1, HIKINK)
    if do in SHEETS:
        sheet(T, x, foot, SHEETS[do])
    elif do in MAP:
        a, b, art = MAP[do]
        T.sprite(rows(art), x + a, foot - b, MAPINK)
    if do in FAR:
        a, b = FAR[do]
        T.put(box(x + a - 1, foot - b - 1, x + a, foot - b), 'nh_flaphat', 5.4)
        T.dot(x + a + 1, foot - b, 'nh_flaphat', 4.0)
    a, b, c = ARM[do]
    put(limb(a, b, 1.9, 1.7, x, foot), COAT, 5.8)
    put(limb(b, c, 1.6, 1.4, x, foot), COAT, 5.8)
    far = np.hypot(c[0] - b[0], c[1] - b[1])
    ux, uy = (c[0] - b[0]) / far, (c[1] - b[1]) / far
    put(limb((c[0] + 0.7 * ux, c[1] + 0.7 * uy), (c[0] + 0.9 * ux, c[1] + 0.9 * uy), 1.3, 1.3, x, foot), 'nh_paint_cream', 7.0)
    put(limb((c[0] + 1.9 * ux, c[1] + 1.9 * uy), (c[0] + 2.4 * ux, c[1] + 2.4 * uy), 1.3, 1.2, x, foot), 'nh_flaphat', 5.2)




# ---- the plan of each version

# sky: (row, step) stops on nh_lowsun; hor: the row where the lake ends at the hills; near: the row of the lake's near shore; foot: the row on which the two sit; sun: its left column and top row
PLAN = {
    True: dict(sky=[(0, 0.0), (6, 1.1), (11, 3.2), (16, 6.6)], hor=17, near=47, foot=60, sun=(5, 8)),
    False: dict(sky=[(0, 1.4), (14, 1.55), (22, 2.3), (27, 4.6), (31, 6.8)], hor=33, near=52, foot=61, sun=(2, 25)),
}


def row_of(v, art):
    """The row of a place on the lake: v 0 at the far hills, 1 at the near shore."""
    P = PLAN[art]
    return P['hor'] + v * (P['near'] - P['hor'])


# hills at the lake's end, far to near: height, step, (top column, height, half width)
HILLS = [(4.6, 6.2, ((30, 1.0, 15), (47, 0.6, 10), (-4, 0.7, 14))), (3.0, 5.0, ((14, 0.8, 13), (40, 0.45, 14), (62, 1.0, 13))), (1.3, 3.6, ((4, 1.0, 12), (27, 0.8, 12), (52, 0.9, 16)))]


def hills(T, art):
    """Three low ridges in haze, almost one tone each, gold on the sides that see the sun."""
    hor = PLAN[art]['hor']
    for i, (high, tone, tops) in enumerate(HILLS):
        t = np.full((N, N), 0.25)
        for x, h, w in tops:
            t = np.maximum(t, 0.25 + h * np.clip(1 - ((XX + 0.5 - x) / w) ** 2, 0, 1))
        top = hor - high * t
        on = (YY + 0.5 >= top) & (YY < hor)
        side = np.gradient(t, axis=1)
        T.put(on, 'nh_farhill', whole(tone + 9.0 * np.clip(side, -0.05, 0.12) + 0.5 * (YY - top) / high, 2))


# the outlines of their woods, as (place from the sunny end -1 to the other 1, height) points
FORMS = {
    'long': [(-1, 0.3), (-0.6, 0.7), (-0.2, 0.75), (0.2, 1.0), (0.6, 0.7), (1, 0.2)],
    'high': [(-1, 0.2), (-0.7, 0.5), (-0.3, 1.1), (0.1, 0.9), (0.5, 0.5), (1, 0.25)],
    'tail': [(-1, 0.4), (-0.6, 1.0), (-0.2, 0.9), (0.2, 0.45), (0.7, 0.4), (1, 0.15)],
    'flat': [(-1, 0.4), (-0.5, 0.7), (0.5, 0.65), (1, 0.3)],
    'back': [(-1, 0.2), (-0.4, 0.45), (0.1, 0.6), (0.5, 1.1), (0.8, 0.8), (1, 0.3)],
}
# the islands, far to near: column, v, half width, half depth in rows, height of the woods in rows, outline, where: 0 the art only, 1 both, 2 the face only (nothing dark behind the dog's ears there)
ISLES = [(17, 0.035, 5, 0.3, 0.9, 'flat', 1), (50, 0.03, 6, 0.3, 0.8, 'flat', 0), (32, 0.075, 4, 0.4, 1.0, 'flat', 1), (42, 0.10, 3, 0.4, 1.0, 'high', 0), (60, 0.115, 7, 0.4, 1.3, 'long', 1), (6, 0.13, 3, 0.4, 1.0, 'flat', 0),
         (49, 0.185, 3, 0.4, 1.0, 'flat', 0), (25, 0.24, 11, 0.8, 2.3, 'tail', 1), (57, 0.27, 5, 0.6, 1.9, 'back', 1), (10, 0.32, 3, 0.5, 1.1, 'flat', 0),
         (43, 0.35, 3, 0.6, 1.8, 'back', 0), (5, 0.50, 4, 0.8, 2.3, 'high', 1), (33, 0.55, 9, 1.0, 3.1, 'back', 0), (37.5, 0.35, 3.5, 0.6, 1.8, 'high', 2), (18, 0.66, 3, 0.6, 1.3, 'flat', 0), (2, 0.84, 9, 1.4, 4.2, 'long', 1)]


def lake(T, art):
    """The frozen lake: one wide level floor of snow, blue in the cold end and cream under the sun, with a few long scoured lines and one crack."""
    P = PLAN[art]
    v = (YY + 0.5 - P['hor']) / (P['near'] - P['hor'])
    on = v >= 0
    sun = np.exp(-((XX - P['sun'][0] - 2) / (13.0 + 16 * np.clip(v, 0, 1))) ** 2) * np.clip(1.15 - v, 0, 1)
    s = (4.7 if art else 4.8) - 0.5 * v + (2.3 if art else 2.4) * sun
    T.put(on, 'nh_lakeice', whole(s, 4))
    ice = np.zeros((N, N), bool)
    for line in CRACKS:                                                                       # dark lines right across it
        for (x0, v0), (x1, v1) in zip(line, line[1:]):
            for t in np.linspace(0, 1, 90):
                x, y = int(x0 + (x1 - x0) * t), int(row_of(v0 + (v1 - v0) * t, art))
                if x < N and y < N:
                    ice[y, x] = True
    T.put(on & ice, 'nh_lakeice', whole(s - 1.7, 4))


# long cracks right across the ice, (column, v) corners
CRACKS = [[(0, 0.40), (9, 0.43), (15, 0.51), (21, 0.60)], [(28, 0.36), (41, 0.45), (52, 0.43), (64, 0.50)]]


def isles(T, art):
    """Low wooded islands: dark spruce, a gold rim toward the sun at the left, and a long blue shadow toward us and to the right."""
    k = 1.0 if art else 0.8
    for i, (x, v, a, b, h, form, too) in enumerate(ISLES):
        if too == (2 if art else 0):
            continue
        y = row_of(v, art)
        h, b = h * k, b * k
        u = (XX + 0.5 - x) / (a * (1 + 0.0 * XX))
        half = b * np.sqrt(np.clip(1 - u ** 2, 0, 1))
        wood = np.interp(u, [q for q, _ in FORMS[form]], [q for _, q in FORMS[form]]) * (0.86 + 0.28 * vn(XX / 1.3, 0 * XX, 1.0, 300 + i))
        top = np.round(y - half - h * wood)
        top = np.median([top, np.roll(top, 1, 1), np.roll(top, -1, 1)], 0)                    # no bump one column wide
        on = (np.abs(u) < 1) & (YY + 0.5 >= top) & (YY + 0.5 <= y + half + 0.35)
        far = 1 - v
        # the shadow: the island's own outline, dragged away from the sun
        long = int(round(1 + 1.7 * h))
        sh = np.zeros((N, N), bool)
        foot = (np.abs(u) < 1) & (np.abs(YY + 0.5 - y) <= half + 0.35)
        for q in range(1, long + 1):
            sh |= shifted(foot, q, int(round(q * 0.34)))
        T.put(sh & T.isa('nh_lakeice'), 'nh_lakeice', 1.9 + 1.3 * far)
        T.put(on, 'nh_isle', whole(1.6 + 2.4 * far + 1.4 * (vn(XX / 1.7, YY / 1.2, 1.0, 330 + i) - 0.5) * (h > 1.4), 2))
        edge = on & ~shifted(on, 0, 1)
        T.put(edge & (u < 0.25), 'nh_isle', whole(8.6 + 0.0 * XX, 2))
        T.put(edge & (u >= 0.25) & (h > 1.2), 'nh_isle', whole(5.0 + 0.8 * far + 0.0 * XX, 2))
        T.put(on & ~shifted(on, 1, 0), 'nh_isle', 9.2)


def shore(T, art):
    """The near shore far under us: dark woods with bays of the lake in them."""
    P = PLAN[art]
    top = P['near'] - 1.5 + 3.4 * (vn(XX / 9.0, 0 * XX, 1.0, 71) - 0.5) + 1.5 * (vn(XX / 1.6, 0 * XX, 1.0, 72) - 0.5) + 0.07 * (XX - 20)
    if not art:
        top = top + 4.0 * (XX > 24)                                                           # open ice down to the rock beside the dog
    on = YY + 0.5 >= top
    d = YY + 0.5 - top
    T.put(on, 'nh_isle', whole(3.0 - 0.10 * d + 2.0 * (vn(XX / 1.6, YY / 1.3, 1.0, 73) - 0.5), 2))
    T.put(on & (d < 1), 'nh_isle', whole(4.8 + 2.0 * (vn(XX / 2.2, 0 * XX, 1.0, 74) - 0.3), 2))


RIM = [(0, 7.0), (6, 5.0), (14, 3.4), (24, 3.0), (34, 4.0), (46, 5.6), (56, 6.4), (64, 6.0)]


def summit(T, art):
    """The bare top of the mountain: rounded granite in the low sun, snow blown into its hollows."""
    foot = PLAN[art]['foot']
    top = foot - np.interp(XX + 0.5, [0, 7, 15, 26, 40, 52, 64], [5.0, 7.4, 9.0, 8.6, 9.0, 10.2, 11.0])
    on = YY + 0.5 >= top
    d = YY + 0.5 - top
    T.put(on, 'nh_ledgesun', whole(4.9 - 0.30 * d + 1.2 * (vn((XX + 1.5 * YY) / 7.0, YY / 3.0, 1.0, 51) - 0.5), 2))
    T.put(on & (d < 1), 'nh_ledgesun', 8.8)
    for line in (((8, 6.0), (15, 4.4), (19, 1.0)), ((36, 6.6), (41, 4.6), (40, 2.0)), ((58, 9.0), (64, 6.4))):                         # joints in the granite
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            for t in np.linspace(0, 1, 30):
                T.dot(int(x0 + (x1 - x0) * t), int(foot - y0 - (y1 - y0) * t), 'nh_ledgesun', 2.6)
    for x, y, a, b, shade in ((3, foot + 2.6, 16, 5.0, 0), (36, foot + 3.6, 30, 3.6, 0), (60, foot + 3.0, 17, 3.4, 1.8)):       # snow blown into the hollows
        r = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / b) + 0.12 * (vn(XX / 6.0, 0 * XX, 1.0, int(x)) - 0.5)
        m = on & (r < 1)
        T.put(m, 'nh_snow', whole(4.0 - shade - 1.6 * np.clip((YY - y + b) / b, 0, 1), 2))
        T.put(m & ~shifted(r < 1, 0, 1), 'nh_snow', (6.6 if x == 3 else 5.0) - 1.6 * shade)


def sun(T, art):
    x, y = PLAN[art]['sun']
    T.put(box(x, y + 1, x + 4, y + 3) | box(x + 1, y, x + 3, y + 4), 'nh_lowsun', 10.0)


# ---- the wind: loose snow that runs level over the lake and the rock, by whole columns a pose, and lies down when the wind does

GUST = [6] * 5 + [4] + [0] * 10 + [4] + [6] * 15                                      # columns the snow runs from each pose to the next: 128, twice round
RUN = np.concatenate([[0], np.cumsum(GUST)])
# row (v on the lake, or rows above the foot when negative), first column, length, strength
WISPS = [(0.16, 10, 13, 0.30), (0.42, 40, 18, 0.38), (0.47, 2, 9, 0.30), (0.72, 24, 16, 0.42), (0.80, 54, 12, 0.36), (-4, 30, 15, 0.42), (-2, 58, 13, 0.46), (-6, 5, 10, 0.34)]


def wisps(im, art, p):
    up = [1, 1, 1, 1, 1, 0.6, 0.2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.5, 0.9][p] if p < 18 else 1
    for v, x0, long, a in WISPS:
        y = int(row_of(v, art)) if v >= 0 else PLAN[art]['foot'] + int(v)
        q = (np.arange(N) - x0 - RUN[p]) % 64
        c = np.where(q < long, np.clip(np.minimum(q + 1, long - q) / 4.0, 0, 1), 0) * a * up
        c = c * still(art).isa('nh_lakeice', 'nh_ledgesun', 'nh_snow')[y]
        im[y] = im[y] * (1 - c[:, None]) + np.array(rgb('#FFF8E6'), float) * c[:, None]
    return im


# ---- the play, pose by pose: the dog's ears, its head and neckerchief, the hat's flaps, the hiker's look, the hands and the map
PLAY = (
    [('up1', 'bliss', 0, 'up1', 'bliss', 'rest'), ('up2', 'bliss', 1, 'up1', 'bliss', 'rest'), ('up2', 'bliss', 1, 'up2', 'bliss', 'rest'), ('up1', 'bliss', 0, 'up2', 'bliss', 'rest'), ('up1', 'bliss', 0, 'up1', 'bliss', 'rest'),
     ('half', 'bliss', 1, 'up2', 'bliss', 'rest'), ('limp', 'bliss', 2, 'half', 'bliss', 'rest'), ('limp', 'eye', 2, 'limp', 'bliss', 'rest'), ('limp', 'eye', 2, 'limp', 'eye', 'rest'),       # 5: the wind drops
     ('limp', 'back', 2, 'limp', 'eye', 'rest'), ('limp', 'back', 2, 'limp', 'eye', 'rest'), ('limp', 'back', 2, 'limp', 'eye', 'down'), ('limp', 'back', 2, 'limp', 'eye', 'folded'),          # 9: a look; 11: the map
     ('limp', 'back', 2, 'limp', 'eye', 'open'), ('limp', 'eye', 2, 'limp', 'eye', 'open'), ('limp', 'eye', 2, 'limp', 'eye', 'open'),
     ('half', 'bliss', 2, 'limp', 'eye', 'open'), ('up1', 'bliss', 1, 'half', 'eye', 'belly'), ('up1', 'bliss', 0, 'up1', 'eye', 'face'), ('up2', 'bliss', 0, 'up1', 'eye', 'face2'),             # 16: the wind is back
     ('up2', 'bliss', 1, 'up2', 'eye', 'half'), ('up1', 'bliss', 1, 'up2', 'eye', 'half'), ('up1', 'bliss', 0, 'up1', 'eye', 'bunch1'), ('up2', 'bliss', 0, 'up1', 'eye', 'bunch2'),
     ('up2', 'bliss', 1, 'up2', 'eye', 'bunch2'), ('up1', 'bliss', 1, 'up2', 'eye', 'bunch1'), ('up1', 'bliss', 0, 'up1', 'eye', 'folded'), ('up2', 'bliss', 0, 'up1', 'eye', 'down'),
     ('up2', 'bliss', 1, 'up2', 'eye', 'rest'), ('up1', 'bliss', 1, 'up2', 'bliss', 'rest'), ('up1', 'bliss', 0, 'up1', 'bliss', 'rest'), ('up1', 'bliss', 0, 'up1', 'bliss', 'rest')])


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nh_lowsun', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        sun(T, art)
        hills(T, art)
        lake(T, art)
        isles(T, art)
        shore(T, art)
        summit(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    im = wisps(im, art, p)
    f = PLAN[art]['foot']
    T = Tones()
    ears, eyes, scarf, flaps, look, do = PLAY[p]
    hiker(T, 39, f, look, flaps, do, int(p in (9, 10, 11) or 22 <= p <= 27))
    dog(T, 17, f, eyes, ears, scarf)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'winnipesaukee')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nh_lowsun', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
