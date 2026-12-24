"""franconia-ridge-winter: four hikers cross the white crest of Franconia Ridge above a sea of cloud in the last sun; the smallest, who leads, finds the fallen top stone of a cairn, and it takes the tallest to put it back; New Hampshire, held for 29 December, on a 64x64 LED panel.

The picture. We look east across the crest. Its crest dips two rows and climbs again, and drifts and teeth of rock stand up behind the path. In front the steep west flank falls away at once: buttresses of rock, shaded on one side and lit on the other with a line of snow on top, and between them banks of cloud that lap at the snow at unlike heights. At the right the same ridge goes on south and climbs out of the cloud to its next top. Behind lies the cloud as a level floor, lilac and rose, with a few far peaks standing out of it, blue on the side away from the sun and pink on the other. The sun is low in the south-west, behind us at the right, so it lights the
hikers' faces, for they walk south, to the right. Rime clings to the left side of the cairns, where the wind comes from.

The hikers, from the front: the smallest, in a pumpkin snowsuit and a turquoise hat with a big cream bobble; the tallest, in a cobalt shell and a grey hat with a yellow band, with a red pack; a short broad one with a chestnut ponytail, a wine red shell, a navy and yellow hat and a yellow pack; a bearded one with a pole, an olive shell, an orange hat and a teal pack.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The two at the back look off at the pink peaks as they walk. The smallest, whose eyes are nearer the ground, sees a stone lying in the snow and stops to pick it up. The tallest only just stops behind; the second walks into the red pack, and the third into the yellow one, like railway cars. The smallest
notices none of it, holds the stone up to the cairn and does not reach the top. Two hands come round the snowsuit from behind and lift. The stone goes on, a mitten waves, everybody looks up, and the line walks on with the smallest in front.

How the loop closes. Nothing is undone. The mended cairn goes out at the left with its stone on, and the next one comes in at the right, whose stone the wind has taken off, too: the ridge runs under them by 66 columns a loop, three to five a pose, exactly the distance from one cairn to the next, and they climb and drop with it one at a time. As the mended cairn passes behind the line, its top stone passes behind each head. Each hiker is back at the same place in the line, for the gaps that closed in the pile-up open again, one
hiker at a time, while they walk.

The face. The peaks are lower, to stay under row 28, and less of the flank is seen; the hikers and the cairn are the same. The clock and date stand on still violet blue sky with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (Backpacker and New England on the ridge, an encyclopedia on Mount Lafayette and Mount Lincoln, SectionHiker and Backpacker on the cairns of the next range, Leave No Trace on cairns). The open crest runs about 1.7 miles from Mount Lafayette, 5,243 feet or 1,598 m, over Mount Lincoln to Little Haystack; it is narrow, bare of trees and marked with cairns.
Cairns on the Presidential Range are about 4 feet or 1.2 m high and often carry a large piece of white quartz on top. On 29 December the sun sets there about 33 degrees south of west (worked out from the latitude).

Sizes, at about 12 px to the metre: the tallest is 22 rows with the hat, the bearded one 21, the broad one 19, the smallest 16 with a bobble of 2. The cairn is 14 rows high, 1.2 m, and 16 columns wide at the foot, with a top stone of 4 by 2. A step is 8 columns, 0.7 m.

Where it departs from them. Leave No Trace asks hikers not to add stones to cairns or change them; here a fallen one is put back, no new one is taken from the ground. The quartz top is borrowed from the next range. Real cairns stand many metres apart, not five and a half. The peaks are not portraits of particular ones, and they stand steeper than the real ones look from there.
The path keeps to one side of the crest, and the crest's rise and fall is far gentler than the real one's 100 m and more between the tops. The far stretch of ridge is made up. The snow is thinner than in many winters, and the spikes on the boots are too small to draw.

Set here for the series: the ramps nh_lastsky, nh_ridgesnow, nh_rosecloud, nh_lastpeak, nh_ridgerock, nh_quartz and five for clothes; `sea` with `BANKS`, `peaks`, `ridge` with `RIBS`, `SHORE` and `DRIFTS`, `onward`, `cairn` and `cap`, `track` (a pose table by its changes) and the jointed hikers: `person`, `leg`, `arm` with `HEADS`, `TRUNK` and `ARMS`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'franconia-ridge-winter'
FRAMES, SPEED = 48, 200
META = {"title": "Franconia Ridge", "category": "nature",
        "description": "Four hikers cross the white crest of Franconia Ridge above a sea of cloud in the last sun. The smallest finds a cairn's fallen top stone, and it takes the tallest to put it back. "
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
    'nh_lastsky': pk.make_ramp(['#26346E', '#44508E', '#7A70A8', '#BC88AC', '#ECAEAC', '#FBD6BE']),
    'nh_ridgesnow': pk.make_ramp(['#4A5292', '#767AB4', '#ACA2CA', '#E2C0CC', '#FCE0D2', '#FFF6E8']),
    'nh_rosecloud': pk.make_ramp(['#444E88', '#666CA6', '#9088B8', '#BC9EC0', '#E6BCC4', '#FBE0D0']),
    'nh_lastpeak': pk.make_ramp(['#3E4A86', '#5E66A2', '#9078A8', '#D0829C', '#F6A698', '#FFD2B6']),
    'nh_ridgerock': pk.make_ramp(['#242440', '#403E5C', '#6A5E78', '#9C828C', '#CEAA9E', '#F2D6C0']),
    'nh_cobalt': pk.make_ramp(['#101844', '#1C3080', '#2A50B8', '#4878DC', '#8AACF0', '#D0E0FA']),
    'nh_pumpkin': pk.make_ramp(['#4A181E', '#8A3020', '#D25A1E', '#F48832', '#FCB868', '#FFE2B8']),
    'nh_turquoise': pk.make_ramp(['#0A3444', '#125868', '#1A8A98', '#3CBABC', '#8ADED6', '#D4F6EE']),
    'nh_olive': pk.make_ramp(['#1C2218', '#363F26', '#5A6634', '#848E4C', '#B2B87C', '#E2E2BE']),
    'nh_wine': pk.make_ramp(['#260A1E', '#4C1230', '#802046', '#B03E60', '#D88092', '#F2C4C4']),
    'nh_quartz': pk.make_ramp(['#3A2C40', '#6C5048', '#A67C48', '#DCB05C', '#FADC90', '#FFF4CC']),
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
FINE = ('nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_lastsky', 'nh_ridgesnow', 'nh_rosecloud', 'nh_lastpeak', 'nh_sunrise',
        'nh_seasmoke', 'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk', 'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam',
        'nh_citywater', 'nh_snow', 'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')   # quarter steps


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


# ---- the four hikers, drawn looking right, the way they walk and towards the low sun

# Letters of the heads: o bobble; h H hat, its lit front; v its band; n hair, y beard; s skin, t the nose, e eye, m mouth
HEADS = {
    'tall': {'ahead': '''
..hhH...
.hhhHH..
.vvvvv..
.nnsss..
.nnses..
.nnssst.
..nssm..
...ss...''', 'away': '''
..hhH...
.hhhHH..
.vvvvv..
.nnnns..
.nnnns..
.nnnns..
..nnss..
...ss...''', 'up': '''
.hhH....
hhhhH...
hhvvvss.
.nnnses.
.nnnssst
..nnssm.
..nnss..
...ss...'''},
    'stout': {'ahead': '''
...o....
..hhH...
.vvvvv..
.nnsss..
.nnses..
.nnssst.
nn.ssm..
n..ss...''', 'away': '''
...o....
..hhH...
.vvvvv..
.nnnns..
.nnnns..
.nnnns..
nn.ss...
n..ss...''', 'up': '''
.o......
hhH.....
hvvss...
nnnses..
nnnssst.
.nnssm..
n.nsss..
n..ss...'''},
    'last': {'ahead': '''
...o....
..hhH...
.hhhHH..
.vvvvv..
.nnsss..
.nnses..
.nyssyt.
..yyym..
...ys...''', 'away': '''
...o....
..hhH...
.hhhHH..
.vvvvv..
.nnnns..
.nnnns..
.nnnyy..
..nyyy..
...ss...''', 'up': '''
.o......
.hhH....
hhhhH...
hhvvvss.
.nnnses.
.nnyssyt
..nyyym.
...yyy..
...ss...'''},
    'small': {'ahead': '''
...oo...
...oo...
..hhH...
.vvvvv..
.nnsss..
.nnses..
.nnssst.
..nssm..''', 'down': '''
..oo....
..oo....
..hhHH..
.hvvvvv.
.nnnsss.
.nnnses.
..nnsst.
...nsm..''', 'up': '''
oo......
oo......
.hhH....
.hvvss..
.nnnses.
.nnnssst
..nnssm.
...nss..'''},
}
# Letters of the bodies: P pack, its lid l, the line under the lid x, a pocket z, its foot p; j shell, d its shade, J its lit front; a strap; u the hip
TRUNK = {
    'tall': '''
.lllljaJ..
.lllljjaJ.
.xxxxjjaJ.
PPPPPjjaJ.
PzzPPjajJ.
PPPPPajjJ.
.ppppdjj..''',
    'stout': '''
.llldajJ..
.lllldjaJ.
.xxxxdjaJ.
PPPPPdjajJ
PzzPPdajjJ
.ppppddjj.''',
    'last': '''
.lllljaJ..
.lllljjaJ.
.xxxxjjaJ.
.PPPPjjaJ.
.PzzPjajJ.
.ppppdjj..''',
    'small': '''
....djjJ..
...ddjjJJ.
...ddjjJJ.
....djjJ..''',
}
# rows of leg from the hip to the sole
LEG = {'tall': 7, 'stout': 5, 'last': 6, 'small': 4}
COMMON = dict(e=('nh_hair', 0.0))
INK = {
    'tall': dict(h=('nh_steel', 5.6), H=('nh_steel', 7.0), v=('nh_paint_yellow', 5.0), n=('nh_hair', 0.8), s=('nh_skin', 3.4), t=('nh_skin', 4.4), m=('nh_skin', 2.0),
                 P=('nh_parka', 5.2), l=('nh_parka', 6.0), p=('nh_parka', 3.4), x=('nh_parka', 3.0), z=('nh_parka', 4.2), a=('nh_cobalt', 1.2), d=('nh_cobalt', 2.0), j=('nh_cobalt', 3.8), J=('nh_cobalt', 6.0), g=('nh_drygrass', 5.4), w=('nh_drygrass', 3.4),
                 K=('nh_asphalt', 5.0), k=('nh_asphalt', 3.4), b=('nh_bark', 3.0), B=('nh_bark', 4.6)),
    'stout': dict(o=('nh_paint_yellow', 5.6), h=('nh_denim', 2.4), H=('nh_denim', 4.0), v=('nh_paint_yellow', 5.6), n=('nh_cloth_rust', 3.4), s=('nh_skin', 8.2), t=('nh_skin', 8.6), m=('nh_skin', 6.0),
                  P=('nh_paint_yellow', 4.6), l=('nh_paint_yellow', 5.8), p=('nh_paint_yellow', 3.0), x=('nh_paint_yellow', 2.8), z=('nh_paint_yellow', 3.7), a=('nh_wine', 1.4), d=('nh_wine', 2.0), j=('nh_wine', 4.0), J=('nh_wine', 5.8), g=('nh_denim', 4.6), w=('nh_denim', 6.6),
                  K=('nh_denim', 4.4), k=('nh_denim', 3.0), b=('nh_cloth_rust', 2.4), B=('nh_cloth_rust', 3.6)),
    'last': dict(o=('nh_cobalt', 4.6), h=('nh_pumpkin', 5.4), H=('nh_pumpkin', 6.8), v=('nh_cobalt', 3.0), n=('nh_hair', 3.0), y=('nh_hair', 2.2), s=('nh_skin', 6.4), t=('nh_skin', 7.2), m=('nh_skin', 4.4),
                 P=('nh_cloth_teal', 3.4), l=('nh_cloth_teal', 4.4), p=('nh_cloth_teal', 2.2), x=('nh_cloth_teal', 1.8), z=('nh_cloth_teal', 2.8), a=('nh_olive', 1.4), d=('nh_olive', 2.4), j=('nh_olive', 4.6), J=('nh_olive', 6.4), g=('nh_shutter_black', 3.0), w=('nh_olive', 7.4),
                 K=('nh_bark', 5.2), k=('nh_bark', 3.6), b=('nh_shutter_black', 3.0), B=('nh_shutter_black', 4.4), q=('nh_steel', 2.4)),
    'small': dict(o=('nh_paint_cream', 7.6), h=('nh_turquoise', 4.6), H=('nh_turquoise', 6.2), v=('nh_turquoise', 2.8), n=('nh_hair', 1.4), s=('nh_skin', 5.2), t=('nh_skin', 6.2), m=('nh_skin', 3.6),
                  d=('nh_pumpkin', 3.0), j=('nh_pumpkin', 4.8), J=('nh_pumpkin', 6.6), g=('nh_turquoise', 3.6), w=('nh_turquoise', 5.4),
                  K=('nh_pumpkin', 4.4), k=('nh_pumpkin', 2.6), b=('nh_cloth_plum', 2.6), B=('nh_cloth_plum', 4.0)),
}
for ink in INK.values():
    ink.update(COMMON)


def stroke(H, pts, ink, wide=2):
    """A sleeve or trouser leg along the points: `wide` pixels across, by columns where it runs upright and by rows where it runs level."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for w in range(wide):
                if abs(x1 - x0) > abs(y1 - y0) + 0.5:
                    H.dot(np.floor(x + 0.5), np.floor(y + 0.5) + w, *ink)
                else:
                    H.dot(np.floor(x + 0.5) + w, np.floor(y + 0.5), *ink)


def leg(H, hip, foot, far, ink):
    """One leg from the hip to a boot whose ankle is at `foot`; the knee bends forward when the foot is lifted or near."""
    (hx, hy), (fx, fy) = hip, foot
    tone = ink['k'] if far else ink['K']
    bend = 0.0 if abs(fx - hx) > 2 else 0.6 + 0.9 * max(0, H.sole - fy)
    knee = ((hx + fx) / 2 + bend, (hy + fy) / 2)
    stroke(H, [(hx, hy), knee, (fx, fy - 1)], tone)
    boot = ink['b'] if far else ink['B']
    for i in range(3):
        H.dot(np.floor(fx + 0.5) + i, fy, *boot)


def arm(H, at, hand, bone, ink, far=False):
    """An arm of two bones, `bone` px each, from the shoulder `at`; the hand is measured from it. A cuff, then a mitten two by two.
    The elbow of somebody who looks right: below an arm held forward, behind one that hangs. The build stops when the hand is out of reach."""
    x, y = at
    reach = np.hypot(*hand)
    assert reach <= 2 * bone, ('out of reach', hand, bone)
    out = np.sqrt(bone ** 2 - reach ** 2 / 4) / reach
    elbow = hand[0] / 2 - hand[1] * out, hand[1] / 2 + hand[0] * out
    pts = [(x, y), (x + elbow[0], y + elbow[1]), (x + hand[0], y + hand[1])]
    n, s = ink['j' if far else 'J']
    stroke(H, pts, (n, s - (1.6 if far else 0.4)))
    dx, dy = hand[0] - elbow[0], hand[1] - elbow[1]
    k = max(abs(dx), abs(dy), 1)
    ux, uy = dx / k, dy / k
    hx, hy = np.floor(pts[2][0] + 0.5), np.floor(pts[2][1] + 0.5)
    level = abs(dx) > abs(dy) + 0.5
    for w in range(2):
        H.dot(hx + (0 if level else w), hy + (w if level else 0), *ink['w'])
    gx, gy = hx + np.round(ux), hy + np.round(uy)
    if ux < 0:
        gx -= 1 if level else 0
    if uy < 0:
        gy -= 1
    for i in range(2):
        for j in range(2):
            H.dot(gx + i, gy + j, *ink['g'])
    return gx, gy


# arms: half their length without the mitten, the same in every pose, and where the hand is, measured from the shoulder
BONE = {'tall': 2.95, 'stout': 2.95, 'last': 2.95, 'small': 2.1}
ARMS = {'down': (-0.5, 5), 'fore': (3, 4), 'aft': (-2, 5), 'strap': (2, 2), 'pole': (3, 2), 'rest': (1, 3), 'waist': (5, 3), 'raise': (5, 0), 'jolt': (5, -1)}
SHORT = {'down': (0.4, 2), 'fore': (2, 1.4), 'aft': (-2.4, 1.4), 'hold': (2, 0), 'reach': (4, -0.8), 'give': (4.1, 0), 'pick': (2, 3), 'cheer': (3.7, -1.9)}


def person(H, who, x, foot, legs=('stand',), near=None, far=None, head='ahead', lean=0, sink=0, up=0, ground=None, squash=False):
    """Draw one hiker with the middle of the hips at column x and the soles on row `foot`.
    legs: ('stand',), ('step', phase 0-3) or ('crouch',) or ('toes',); ground: rows the snow lies lower than under the hips, at so many columns from them; squash: somebody has walked into the pack; lean: columns the head stands before the hips; sink: rows the hips are lower; up: rows the whole body is lifted."""
    ink, n, arms = INK[who], LEG[who], SHORT if who == 'small' else ARMS
    x, foot = int(round(x)), int(round(foot)) - up
    H.sole = foot
    hip = foot - n + sink
    trunk = TRUNK[who].strip('\n').split('\n')
    skull = HEADS[who][head].strip('\n').split('\n')
    m = len(trunk)
    top = hip - m + 1
    slant = [int(round(lean * (m - 1 - j) / max(1, m - 1))) for j in range(m)]
    at = (x + slant[1] + 0, top + 1)
    if far:
        arm(H, (at[0] + 1, at[1]), arms[far], BONE[who], ink, True)
    what = legs[0]
    if what == 'step':
        a = 3 if who != 'small' else 2
        near_, far_ = {0: ((a, 0), (-a, 0)), 1: ((0, 0), (0, -2)), 2: ((-a, 0), (a, 0)), 3: ((0, -2), (0, 0))}[legs[1] % 4]
        if legs[1] % 4 == 1:
            far_ = (-1, -2) if who != 'small' else (0, -1)
        if legs[1] % 4 == 3:
            near_ = (-1, -2) if who != 'small' else (0, -1)
    elif what == 'crouch':
        near_, far_ = (0, 0), (-2, 0)
    elif what == 'hang':
        near_, far_ = (-1, 0), (0, 1)
    else:
        near_, far_ = (0, 0), (-1, 0) if who == 'small' else (-2, 0)
    for (dx, dy), back in ((far_, True), (near_, False)):
        low = ground(dx + 1) if ground and not up else 0                # each boot stands on the snow under it
        leg(H, (x, hip + 1), (x + dx, foot + dy + low), back, ink)
    for j, row in enumerate(trunk):
        for i, ch in enumerate(row):
            if ch in ink and not (squash and (i == 0 or i == 1 and j > 1) and ch in 'lxPzp'):
                H.dot(x - 6 + i + slant[j], top + j, *ink[ch])
    if squash:                                                             # what is pressed in at the side comes out at the top
        for i in (2, 3):
            H.dot(x - 6 + i + slant[0], top - 1, *ink['l'])
    hx = x - 3 + slant[0]
    for j, row in enumerate(skull):
        for i, ch in enumerate(row):
            if ch in ink:
                H.dot(hx + i, top - len(skull) + j, *ink[ch])
    if near:
        hand = arm(H, at, arms[near], BONE[who], ink)
        return hand
    return None


# ---- the plan of each version

# hor: the row on which the far cloud meets the sky; foot: the row of the crest on which they walk; sky: (row, step) on nh_lastsky; far: rows the peaks stand above the cloud, against the art's
PLAN = {
    True: dict(hor=27, foot=47, far=1.0, sky=[(0, 0.6), (10, 1.6), (17, 3.5), (22, 5.4), (27, 7.0)]),
    False: dict(hor=36, foot=51, far=0.62, sky=[(0, 0.8), (16, 1.7), (26, 2.7), (31, 5.0), (36, 7.0)]),
}

# ---- who is where, pose by pose, in columns along the ridge; the cairn stands at 0 and the next one at TURN
TURN = 66
CAIRN = 0


def track(at, moves):
    """Values over the loop from the one at pose 2, where the smallest stops, and {pose: change on reaching it}."""
    out, v = {}, at
    for p in range(2, BEATS + 2):
        v += moves.get(p, 0) if p > 2 else 0
        out[p % BEATS] = v
    return [out[p] for p in range(BEATS)]


# the ridge column at the panel's left edge: still while they act, then three to five columns a pose, fewer where much else moves, and one cairn further on by the next loop's pose 2
PACE = [3, 4, 3, 5, 4, 5, 5, 4, 4, 4, 5, 3, 3, 4, 4, 3, 3]           # columns walked into each pose from 18 on; the last three lead into poses 0, 1 and 2 of the next round
EYE = track(-55, {18 + i: n for i, n in enumerate(PACE[:14])})
EYE[0], EYE[1] = -55 - PACE[15] - PACE[16], -55 - PACE[16]
assert sum(PACE) == TURN and EYE[31] + PACE[14] == EYE[0] + TURN, EYE
# where each stands on the panel. Walking, they keep their places while the ridge runs under them; a gap closes in one short step, and never for two of them at once
AT = {
    'small': track(42, {7: 5, 27: -3, 29: -2}),
    'tall': track(32, {3: 1, 8: 3, 9: 2, 22: -3, 30: -3}),
    'stout': track(21, {3: 2, 4: 1, 18: -3}),
    'last': track(8, {5: 3, 6: 3, 21: -3, 26: -3}),
}
for who_, at_ in AT.items():
    assert at_[31] == at_[2], (who_, at_)

# the ridge's own profile: columns along it, rows below the path's highest row. It dips two rows and climbs again, one row at a time, and the steps reach the four in different poses
CREST = [(0, 0), (8.5, 0), (9.5, 1), (19.5, 1), (20.5, 2), (31.5, 2), (32.5, 1), (51.5, 1), (52.5, 0), (TURN, 0)]


def level(w):
    """Rows the crest lies below the path's row, at a column along the ridge."""
    return np.round(np.interp(np.mod(w, TURN), [a for a, _ in CREST], [b for _, b in CREST]))


def tone(im, name, step, on, a=1.0):
    k = (np.broadcast_to(a, (N, N)) * on)[..., None]
    return im * (1 - k) + colours(name, whole(np.broadcast_to(step, (N, N)), 4)) * k


# ---- the far peaks: foot in columns, outline, the ridge line that parts light from shade, all in rows above the cloud
PEAKS = [
    dict(line=[(33, 0), (36, 3), (39, 4), (41, 7), (43, 8), (45, 6), (48, 5), (51, 2), (54, 0)], split=[(0, 40), (3, 41), (5, 43), (8, 43)], lit=5.6, shade=2.6),
    dict(line=[(-3, 2), (2, 6), (6, 8), (9, 13), (12, 15), (14, 14), (17, 10), (20, 9), (24, 5), (28, 3), (32, 0)], split=[(0, 17), (4, 13), (7, 14), (10, 11), (13, 12), (16, 12)], lit=6.6, shade=2.0),
    dict(line=[(46, 0), (50, 3), (53, 5), (56, 9), (58, 10), (60, 8), (63, 7), (67, 4)], split=[(0, 58), (3, 55), (6, 57), (10, 58)], lit=6.4, shade=2.2),
]


def peaks(im, art):
    P = PLAN[art]
    k = P['far']
    for i, q in enumerate(PEAKS):
        up = (P['hor'] + 1 - YY) / k                                       # rows above the cloud, in the art's measure
        top = curve(q['line'], XX) + 1.2 * (vn(XX / 2.1, 0 * XX, 1.0, 90 + i) - 0.5)
        on = (up <= top) & (up > -1)
        side = curve(q['split'], up) + 1.6 * (vn(0 * XX, up / 1.7, 1.0, 95 + i) - 0.5)
        lit = XX >= side
        rib = vn((XX * 1.0 + up * 0.9) / 2.6, up / 5.0, 1.0, 100 + i) - 0.5          # gullies that run down to the right on the lit side
        rib2 = vn((XX * 1.0 - up * 0.9) / 2.4, up / 5.0, 1.0, 110 + i) - 0.5
        s = np.where(lit, q['lit'] + 2.6 * rib + 0.08 * up, q['shade'] + 1.6 * rib2 + 0.06 * up)
        s = s + (4.4 - s) * np.clip(1 - up / 5.0, 0, 1) * 0.55                       # haze at the foot
        im = tone(im, 'nh_lastpeak', s, on)
    return im


# ---- the sea of cloud: long level banks, soft, larger towards us; it only breathes
# each bank: middle column, rows under the horizon of its top, half its width, its height, tone
BANKS = [(12, 1.2, 15, 1.4, 6.6), (46, 1.0, 20, 1.2, 6.8), (30, 2.6, 17, 1.7, 6.2), (64, 3.0, 14, 1.8, 6.4), (2, 4.0, 14, 2.0, 6.0), (44, 5.0, 19, 2.4, 6.0), (18, 6.6, 17, 2.8, 5.8), (68, 7.6, 17, 3.0, 6.0), (38, 9.6, 20, 3.4, 5.6),
         (0, 11.0, 19, 3.6, 5.7), (60, 13.2, 20, 4.0, 5.5), (24, 15.6, 22, 4.4, 5.4), (-2, 19.4, 20, 4.8, 5.2), (52, 20.0, 26, 5.0, 5.2)]


def sea(im, art, p):
    P = PLAN[art]
    a = 2 * np.pi * p / BEATS
    u = YY - P['hor']
    im = tone(im, 'nh_rosecloud', np.interp(u, [0, 1, 4, 12, 30], [6.7, 5.7, 4.6, 3.4, 2.7]), u >= 0)
    for i, (x0, y0, half, high, s0) in enumerate(BANKS):
        x = (XX - x0 - (0.3 + 0.045 * y0) * np.cos(a + 0.7 * i)) / half
        dome = np.clip(1 - x * x, 0, 1) ** 0.7                                        # flat in the middle, thin at the ends
        lobes = 0.55 + 0.75 * vn((x * half) / (2.2 + 0.28 * y0), 0 * XX, 1.0, 130 + i)
        top = y0 + high - high * dome * lobes
        d = u - top
        body = (abs(x) < 1) & (d >= -0.5)
        fade = np.clip(1 - (d - high * 0.9) / (1.0 + 0.9 * high), 0, 1) * np.clip((1 - abs(x)) * 5, 0, 1)
        s = s0 - 0.95 + 1.1 * np.exp(-np.maximum(d, 0) / 1.1) - 0.30 * np.maximum(d, 0) + 0.5 * x
        im = tone(im, 'nh_rosecloud', s, body, np.round(fade * 5) / 5 * 0.95)
    return im


# ---- the ridge itself: a white crest one could straddle, and a steep flank that falls to the cloud at once
# ribs of rock: column where each leaves the crest, columns it runs per row downwards, first row (below 0: it breaks through the crest behind the path) and last row, width of its shaded side, width of its lit side
RIBS = [(4, -0.45, 3, 24, 5, 4), (17, -0.6, -4, 24, 6, 4), (28, -0.3, 6, 24, 4, 5), (41, -0.55, 2, 24, 6, 6), (52, -0.4, -3, 9, 4, 4), (62, -0.3, 7, 24, 4, 3)]
# the banks of cloud that lie against the flank: middle column along the ridge, half their width, rows under the path's row of their tops; between them the spurs stand out
SHORE = [(10, 11, 10.0), (33, 9, 9.5), (50, 10, 8.5), (22, 8, 14.0), (62, 8, 13.0)]


# snow blown up behind the path: column along the ridge, rows above the path; the skyline of the ridge rises and dips with it
DRIFTS = [(0, 0), (7, 0), (12, 2.4), (17, 4.4), (20, 4), (25, 1.4), (30, 0), (37, 0), (42, 2), (48, 3.4), (53, 2.6), (58, 0.6), (61, 0), (TURN, 0)]


def around(d):
    """A distance along the ridge, brought between half a turn left and half a turn right."""
    return np.mod(d + TURN / 2, TURN) - TURN / 2


def ridge(im, art, eye):
    P = PLAN[art]
    w = XX + eye
    g = np.mod(w, TURN)
    path = P['foot'] + level(w)                                          # the row of the path at each column
    u = YY - path
    squeeze = 1.0 if art else 0.8                                        # fewer rows of flank on the face
    shore = np.full((N, N), 15.5)
    for x0, half, top in SHORE:                                          # each bank a wide low dome
        d = around(w - x0) / half
        shore = np.minimum(shore, np.where(abs(d) < 1, top + 5.0 * (1 - np.sqrt(np.clip(1 - d * d, 0, 1))), 99.0))
    low = P['foot'] + squeeze * shore + 0.8 * (pvn(g / 2.2, 0 * XX, 30, 48) - 0.5) - YY     # rows down to the cloud
    rough = pvn(g / 1.65, YY / 1.6, 40, 41) - 0.5
    fall = np.maximum(u, 0) / squeeze
    s = np.full((N, N), 4.4)                                             # snow on the flank: lit right after each rib, dimmer towards the next
    rock = np.full((N, N), -1.0)
    near = np.full((N, N), 99.0)
    for x0, run, first, last, dark, lit in RIBS:
        d = around(w - x0 - run * fall + 1.4 * rough)                    # columns to the right of the rib's edge, where its two sides meet
        right = (d >= 0) & (d < near)
        near = np.where(right, d, near)
    s = 4.35 - 0.10 * np.clip(near, 0, 14) - 0.04 * fall
    for x0, run, first, last, dark, lit in RIBS:
        d = around(w - x0 - run * fall + 1.4 * rough)
        q = np.clip((u / squeeze - first + 1.5) / 11.0, 0.0, 1)            # a buttress: narrow at its top, wider all the way down into the cloud
        if last < 20:                                                      # or a tooth of rock that ends in the snow
            q = np.minimum(np.clip(q * 2.2, 0, 1), np.clip((last + 2 - u / squeeze) / 5.0, 0, 1))
        side = np.where(d < 0, dark, lit) * (0.25 + 0.75 * q)
        on = (u / squeeze >= first) & (u / squeeze <= last) & (abs(d) < side)
        t = np.where(d < 0, 4.9 + 0.3 * (rough > 0.16), 6.3 + 0.4 * (rough > 0.12) - 0.04 * fall)
        rock = np.where(on, t, rock)
    bare = tidy(rock > 0)
    rock = np.where(bare, np.where(rock > 0, rock, 5.2), -1.0)
    cap = bare & ~shifted(bare, 0, 1)                                    # snow lies on the top of every rock
    lit = u < 2                                                          # the trodden edge in the sun
    up = np.round(squeeze * np.interp(g, [a for a, _ in DRIFTS], [b for _, b in DRIFTS]) + 0.7 * (pvn(g / 2.4, 0 * XX, 27, 50) - 0.5))
    im = tone(im, 'nh_ridgesnow', np.where(-u >= up, 4.7, 3.9), (u < 0) & (-u <= up))
    im = tone(im, 'nh_ridgesnow', np.maximum(s, 3.0), u >= 0)
    im = tone(im, 'nh_ridgerock', rock, bare & ((u < 0) | (u >= 2)))
    im = tone(im, 'nh_ridgesnow', np.where(u < 0, 4.8, 5.1), cap & ((u < 0) | (u > 2)))
    im = tone(im, 'nh_ridgesnow', np.where(u < 1, 7.4, 5.9), lit & (u >= 0))
    # the cloud against the flank: thin at its edge, brightest along its top, dimmer below
    d = -low
    s = 6.2 - 0.30 * np.maximum(d, 0) + 0.8 * (pvn(g / 5.5, YY / 2.5, 12, 49) - 0.5)
    return tone(im, 'nh_rosecloud', np.maximum(s, 4.0), (d > -1) & (u >= 2), np.select([d > 2, d > 1, d > 0], [1.0, 0.85, 0.65], 0.3))


def onward(im, art):
    """The same ridge farther on, standing still: it climbs out of the cloud at the right, behind the people, to its next top."""
    P = PLAN[art]
    k = 1.0 if art else 0.75
    v = (YY - P['hor']) / k
    top = np.interp(XX, [31, 36, 40, 43, 46, 50, 53, 57, 60, 64], [12, 9.5, 9, 6.0, 6.2, 3, 2.6, -2.6, -1.4, 2.0]) + 0.8 * (vn(XX / 1.7, 0 * XX, 1.0, 141) - 0.5)
    foot = np.interp(XX, [31, 36, 39, 43, 47, 51, 55, 59, 64], [12, 11, 13, 11, 14, 11.5, 15.5, 12.5, 15])
    on = (v >= top) & (v <= foot)
    deep = v - top
    s = np.full((N, N), 4.4)
    near = np.full((N, N), 99.0)
    for x0, run in ((40, -0.5), (47, -0.35), (54, -0.6), (59, -0.3), (66, -0.5)):
        d = XX - x0 - run * deep + 1.0 * (vn(XX / 1.5, YY / 1.5, 1.0, 142) - 0.5)
        near = np.where((d >= 0) & (d < near), d, near)
    s = np.where(near < 4, 5.4, 4.2) - 0.05 * deep
    im = tone(im, 'nh_ridgesnow', s, on)
    for x0, a, b, run in ((56.5, 1, 6, -0.5), (62, 3, 9, -0.45), (51.5, 3, 7, -0.6), (58.5, 8, 12, -0.4)):      # ribs of rock, small with the distance
        im = tone(im, 'nh_ridgerock', np.where(XX < x0 + run * (deep - a), 5.4, 6.1), on & (deep >= a) & (deep <= b) & (abs(XX - x0 - run * (deep - a)) < 1.1))
    im = tone(im, 'nh_ridgesnow', 6.6, on & (deep < 1))
    return tone(im, 'nh_rosecloud', 5.0, on & (foot - v < 1.4), 0.6)


# ---- the cairn: l lit stone, a stone, b its shaded part, c joint, r rime
HEAP = '''
.....raall.....
....rrabbl.....
...rrraaall....
..rrrccccl.....
...rraabcall...
.rrrabbbcaaal..
..rrrcccbcccc..
...raaaallcab..
.rrraaaabbcaall
rrrrcccccccccc.
..rrraabcaaalll
.rrraaabbcaaball
..rrcccccccbcccc
.rrraaaallcaabll'''
STONE = {'a': ('nh_ridgerock', 5.8), 'l': ('nh_ridgerock', 7.4), 'b': ('nh_ridgerock', 5.0), 'c': ('nh_ridgerock', 3.4), 'r': ('nh_ridgesnow', 6.8)}


def cap(T, x, y):
    """The top stone: a flat wedge, four by two, its lower left corner at (x, y)."""
    for i, j, s in ((0, 0, 3.2), (1, 0, 4.4), (2, 0, 5.4), (3, 0, 6.6), (1, -1, 6.4), (2, -1, 8.0)):
        T.dot(x + i, y + j, 'nh_quartz', s)


def cairn(T, x, foot, whole_):
    rows = HEAP.strip('\n').split('\n')
    T.sprite(rows, x - 8, foot, STONE)
    if whole_:
        cap(T, x - 1, foot - len(rows))


# ---- the story: what each does, pose by pose
def walk(who, p, first, turn=0):
    """The drawing of somebody who walks: legs by the count of poses since they set out, arms against the legs."""
    k = ((p - first) % BEATS + turn) % 4
    out = dict(legs=('step', k))
    if who == 'tall':
        out.update(near='strap')
    elif who == 'last':
        out.update(near='pole')
    else:
        out.update(near={0: 'aft', 1: 'down', 2: 'fore', 3: 'down'}[k], far={0: 'fore', 2: 'aft'}.get(k))
    return out


def acts(p):
    """What the four do in pose p."""
    small = tall = stout = last = None
    if p >= 18 or p < 2:
        small = walk('small', p, 18)
        if p == 1:
            small['head'] = 'down'                       # the smallest is the one whose eyes are near the ground
    else:
        small = {2: dict(head='down', near='down'), 3: dict(head='down', legs=('crouch',), sink=1, lean=1, near='pick'), 4: dict(head='down', legs=('crouch',), sink=1, lean=1, near='pick'), 5: dict(near='hold'),
                 6: dict(near='hold'), 7: dict(near='reach', head='up'), 8: dict(near='reach', head='up'), 9: dict(near='reach', head='up', up=1, legs=('hang',)), 10: dict(near='reach', head='up'),
                 11: dict(near='reach', up=4, legs=('hang',)), 12: dict(near='give', up=8, legs=('hang',), lean=1), 13: dict(near='give', up=8, legs=('hang',), lean=1), 14: dict(near='cheer', up=8, legs=('hang',)),
                 15: dict(near='down', up=4, legs=('hang',)), 16: dict(near='down', head='up'), 17: dict(near='down')}[p]
    if p >= 18 or p < 3:
        tall = walk('tall', p, 18, 1)
    else:
        tall = {3: dict(near='strap', lean=-1), 4: dict(near='jolt', lean=2, squash=True), 5: dict(near='jolt', lean=2, squash=True), 6: dict(near='strap', squash=True), 7: dict(near='strap'), 8: dict(near='strap', legs=('step', 1)), 9: dict(near='waist', lean=1),
                10: dict(near='waist', lean=2, sink=1), 11: dict(near='waist', lean=1), 12: dict(near='raise'), 13: dict(near='raise', head='up'), 14: dict(near='raise', head='up'), 15: dict(near='waist', lean=1),
                16: dict(near='down'), 17: dict(near='strap')}[p]
    if p >= 18 or p < 4:
        stout = walk('stout', p, 18, 2)
        if p in (29, 30, 31, 0, 1, 2, 3):
            stout['head'] = 'away'
    else:
        stout = {4: dict(near='jolt', lean=2, head='away'), 5: dict(near='jolt', lean=1), 6: dict(near='jolt', lean=2, squash=True)}.get(p, dict(near='down', head='up' if 11 <= p <= 15 else 'ahead'))
    if p >= 18 or p < 4:
        last = walk('last', p, 18, 3)
        if p in (31, 0, 1, 2, 3):
            last['head'] = 'away'
    else:
        last = {4: dict(near='pole', head='away'), 5: dict(near='pole', head='away', legs=('step', 0)), 6: dict(near='pole', lean=2), 7: dict(near='rest', lean=1)}.get(p, dict(near='rest', head='up' if 12 <= p <= 15 else 'ahead'))
    return dict(small=small, tall=tall, stout=stout, last=last)


_STILL = {}


def behind(p, x):
    """Whether somebody's head stands before the top stone of a cairn at column x, all but its last column or two; the head then hides those as well, or they would sit on a nose."""
    return any(1 <= x - AT[who][p] <= 2 for who in ('tall', 'stout', 'last'))


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    if art not in _STILL:
        im = colours('nh_lastsky', whole(sky_steps(P['sky'], YY), 4))
        _STILL[art] = peaks(im, art)
    im = ridge(onward(sea(_STILL[art].copy(), art, p), art), art, EYE[p])
    H = Tones()
    H.sole = 0
    foot = P['foot'] + 1
    for k in (-1, 0, 1):
        x = CAIRN + k * TURN - EYE[p]
        cairn(H, x, foot - 1, (k < 0 or (k == 0 and p >= 13)) and not behind(p, x))
    A = acts(p)
    order = ['last', 'stout', 'tall', 'small']
    for who in order:
        x = AT[who][p] + EYE[p]
        hand = person(H, who, AT[who][p], foot + level(x), ground=lambda dx, x=x: level(x + dx) - level(x), **A[who])
        if who == 'last':
            for r in range(int(hand[1]) - 1, int(foot + level(x)) + 1):
                H.dot(hand[0] + 1 + (r - hand[1]) * 0.12, r, *INK['last']['q'])
        if who == 'small':
            if p == 3 or p == 4 or 5 <= p <= 12:
                cap(H, hand[0], hand[1] + (1 if p < 7 else -1))
            if 9 <= p <= 15:
                x = AT['tall'][p] + EYE[p]
                a = A['tall']
                arm(H, (x - EYE[p] + a.get('lean', 0), foot + level(x) - LEG['tall'] + a.get('sink', 0) - 5), ARMS[a['near']], BONE['tall'], INK['tall'])
    if p >= 20 or p < 3:
        cap(H, CAIRN - 11 + (TURN if p >= 20 else 0) - EYE[p], foot - 1 + level(CAIRN - 10))
    H.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1480 5C80 7880 1680 2480 6280 1680 7180 8080 1880 7E80 8C80 1980 7780 8880 1C80 3080 8080 1C80 8480 9080 1F80 1780 2880 2280 9680 A180 2380 4080 9C80 2580 2880 3780 2680 1C80 2C80 2A80 5080 B880 2A80 9E80 A080 2C80 2080 3080 2E80 3B80 7680 3080 3880 2280 3180 3E80 7A80 3180 4380 6880 3280 5A80 C180 3480 AE80 B380 3580 4280 7E80 3880 4C80 7280 3980 3E80 4B80 3980 4680 8280 3B80 4880 5E80 3C80 4480 5880 3C80 4980 8680 3C80 BA80 BC80 3F80 4880 2A80 4080 2C80 2E80 4080 4C80 8A80 4080 6E80 D380 4180 3980 4580 4280 1080 2C80 4480 5080 8E80 4680 5E80 8680 4880 7880 DC80 4A80 4080 4A80 4B80 5480 9180 4C80 1280 3080 5180 6980 8E80 5280 5880 9480 5880 5C80 9880 5980 1680 3680 5980 6080 6E80 5A80 3280 7480 5C80 5280 5780 5F80 6080 9B80 6080 5680 7180 6463 6876 A37B 6480 7080 3A80 6680 3480 3080 6680 6480 9E80 6780 5B80 5E80 6A80 6A80 A480 6C80 6880 A280 7180 6D80 A480 7754 77D0 AD76 7780 6F80 A580 7880 8780 9380 7A80 3480 3280 7A80 7080 A880 7BC0 7AFD AFEF 7C80 4880 9080 7D80 7180 A680 7E2F 7C80 B080 7F80 9580 AC80 807E 7E5F B183 8080 2080 4680 8280 7380 A880 8367 7F80 B366 8380 7080 8280 8480 7480 A680 8480 8E80 4C80 858F 8140 B3BF 88AE 83A0 B56C 8980 6680 4880 8980 7480 8480 8A80 7680 A980 8B08 848C B65E 8C80 7180 4680 8ED0 86EF B742 902B 882F B875 9080 7980 8780 9080 9880 5880 9180 8E80 BF80 9380 5480 3980 9380 7980 AA80 9480 7E80 9580 94B5 8A56 B949 967B 8B7B B975 9680 7E80 8A80 96D5 7FD5 9580 9880 4680 3280 9880 8180 9680 9880 9380 C280 995A 8C79 B9F8 9A80 8280 9680 9A80 8D80 BA77 9B80 7C80 AA80 9B9E 8E50 BA7C 9C80 3A80 2080 9C80 8280 8C80 9C80 8380 9780 9D80 1C80 2C80 9E80 9880 C480 9F19 8F80 BB58 9F80 A980 AD80 A06E 9083 BB7E A080 7A80 A580 A1B6 8782 9A80 A1F4 9579 C03E A280 8780 8E80 A465 9714 C157 A469 9280 BBC4 A480 3680 5A80 A480 8C80 AA80 A580 9D80 C780 A637 9366 BC80 A680 AE80 7080 A763 99F1 C2F1 A780 8C80 9C80 A864 8E80 AA9B A880 7C80 A480 A880 8C80 9080 A91F 94E8 BC98 A980 8D80 9C80 A9ED 9BD9 C379 AA9E 9580 BD7E AAFE 92FE B580 AB21 9044 ABA2 AC6E 9688 BD87 AC80 8280 AB80 AC80 A280 CA80 AD00 9000 9D80 AD35 9880 BFF7 AD80 9480 B680 AE36 9E5B C580 AE80 2080 2C80 AE80 4580 1F80 AE80 9180 9F80 AEFB 97C3 BE24 AF18 9318 ACF7 AF80 6C80 4680 AF80 9180 9380 AF84 9B14 C151 AFD7 9580 B680 B080 3E80 6080 B080 7D80 A280 B080 9380 9F80 B080 9E56 C280 B12C 9887 BE83 B168 9499 AE66 B2F4 9CF4 C20B B353 97CA B7B9 B37D 9B94 C050 B380 9F80 C280 B380 A680 CA80 B440 9750 AEAF B480 7C80 2D80 B480 8580 AC80 B480 8980 4D80 B49A 9A80 BED7 B555 9E80 C2AA B64C 9880 AF80 B661 9BA0 BF98 B6E5 A066 C281 B6FF 99FF B880 B880 7E80 A080 B880 9980 AE80 B880 9B34 B8E8 B93D 9EDB C180 B951 9D0B BF70 BB75 9E5C C07A BC80 7980 4F80 BC80 8880 AC80 BC80 A380 C380 BE80 A180 C280 C028 A18A C07D C080 2480 2C80 C080 8080 9F80 C080 9E80 5D80 C080 A580 C480 C080 AD80 CB80 C180 A880 C380 C280 8D80 AC80 C280 A080 9A80 C280 AA80 C780 C380 A780 C480 C48F A4A2 C15D C580 8A80 2C80 C584 AC84 C880 C5F6 A580 C180 C780 B180 CB80 C880 8180 9E80 C880 9280 AC80 CA31 A858 C180 CC30 A980 C22F CE80 9680 AC80 CE80 A380 5780 CE80 B580 CB80 D050 AC80 C280 D080 8280 9C80 D480 3480 3380 D580 8680 9C80 D580 B080 C280 D680 9480 6280 DA80 6680 2380 DA80 8B80 9B80 DE80 9080 9A80 DE80 A080 7080 DE80 A480 3380 E280 C080 CC80 E380 7180 2880 E380 9480 9A80 E480 BB80 6980 E680 AC80 7E80 E780 AF80 3A80 E880 4480 3A80 E880 9880 9A80 E880 C880 CE80 EC80 7C80 2D80 EC80 9D80 9980 EC80 CC80 CE80 F080 BA80 4180 F180 A280 9880 F480 8880 3280 F580 E480 C080 F680 9480 4080 F680 A680 9880 F680 C480 9A80 F680 D880 D080 F780 AC80 9C80 F880 A080 4D80 F880 B180 A080 F880 C680 4880 F880 CD80 A880 FA80 DC80 9080'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ridge')


if __name__ == '__main__':
    skies = {'last sky': [(y, pk.shade('nh_lastsky', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
