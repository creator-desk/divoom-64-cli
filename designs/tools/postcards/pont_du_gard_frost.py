"""pont-du-gard-frost: a flat stone hops over the river below the Pont du Gard, a kingfisher dives in the same line, and the count goes on to seven; France, on a 64x64 LED panel.

The picture. A frosty sunrise at the end of January. The aqueduct stands square across the panel: a row of small arches on top, wide ones in the middle, wide ones on heavier piers below, each tier set back on a ledge, and in the two lower tiers one arch wider than its neighbours. The first sun comes from the left, nearly along the wall. It gilds
the two upper tiers and the right inner side of each arch; the shade of the hill still lies on the lowest tier, but for one ragged patch. The river is clear and green, the shingle pale, with rime on some stones. Two walkers stand on it, a man with white hair in a violet coat and a girl in a red hat and a cream coat. A kingfisher sits on a bare branch with frost on it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He draws back his arm and sends a flat stone out low over the water. It touches four times, and at each ring she puts up one more finger, thumb first, as people count in France. At the third touch the kingfisher has left its branch, turned over the water and come back low along the line of the stone. It dives just where a fifth
ring would be, comes up with a small fish, and two drops that fall from it make two rings more. She goes on counting: five, six, seven, on two hands. He looks at his hand, and then both his arms go up. The bird is back on its branch and knocks the fish from side to side.

How the loop closes. The bird swallows the fish and sits as before, the rings spread and fade, she puts her hand back in her pocket, and he bends for the next stone, of which there are plenty, and draws back his arm. Nothing leaves the picture and comes back unseen but the bird under water, for one pose. Water tones slide by whole repeats of their pattern.

The face. The aqueduct begins on row 26, under the clock and the date, which have plain sky and the dark text pair; nothing moves above row 30. The scale is smaller, so more arches are seen; walkers and bird are the same in both versions.

Facts, from written sources (Structurae, the site's own pages, the encyclopedia article; the map for the direction of the wall; bird pages for the kingfisher). 48.8 m high; 6 arches below over 142 m, 11 in the middle over 242 m, 35 small ones on top over 275 m (47 once); piers 6, 4 and 3 m thick; tiers about 22, 20 and 7 m high; the widest arch 24.4 m. The main piers stand
in line one above another, and blocks were left standing out of the wall for scaffolding. The wall runs from north-west to south-east. Seen from the downstream bank the late January sun rises at the left, about 17 degrees off the line of the wall, so it rakes that side. A kingfisher hunts from a perch, dives for small fish and beats them on the branch; in France the bird is seen all year where water stays open.

Sizes. Art: 0.6 px to the metre in width; tiers 13, 12 and 6 rows; side arches 15 columns from pier to pier, the wide one 20, with three and four small arches over them. Face: 0.5 px to the metre, tiers 10, 9 and 5 rows, 12 and 16 columns. The walkers are 21 rows high, 12 to 13 px to the metre.

Where it departs from them. The road bridge of 1743-47, which stands against the lowest tier on this side, is left out. The panel shows a part of the length only, and the wide arch is not in its true place in the row. The bird is about five times its size beside the walkers, as if its branch were close to us. It would not fish so near to two people who throw stones, and its turn over the water
is made up, as are the two drops that count. No source was found for a kingfisher at this very spot, nor a rule for or against skipping stones there.

New here: fr_frostdawn, fr_oldstone, fr_kingblue, fr_kingorange; `openings`, `aqueduct`, `beyond`, `mirrored` (stone in moving water), `shingle`, `rings`, `limb`, `HANDS`, `BIRD`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pont-du-gard-frost'
FRAMES, SPEED = 48, 200
META = {"title": "The Old Aqueduct", "category": "creative",
        "description": "A frosty sunrise at the Pont du Gard: a flat stone hops four times across the green river, a kingfisher dives in the same line, and the one who counts gets to seven. "
                       "#aqueduct #kingfisher #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'fr_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'fr_lagoon': pk.make_ramp(['#1E274A', '#33446C', '#536288', '#8A7698', '#CE8E9C', '#F8C6B2']),
    'fr_flamingo': pk.make_ramp(['#1C1426', '#8A2C4C', '#DA5868', '#F08E90', '#F9C2B6', '#FFEEE0']),
    'fr_whitehorse': pk.make_ramp(['#3A3654', '#6C6484', '#A094AA', '#CCBCC4', '#EADAD4', '#FFF4E8']),
    'fr_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'fr_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'fr_stormsea': pk.make_ramp(['#0E1E2C', '#1E3844', '#365A62', '#5E8486', '#9AB4B0', '#DCE6DC']),
    'fr_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'fr_mediterranean': pk.make_ramp(['#0A1E4C', '#123A78', '#1E5CA2', '#3E8CBE', '#86BED2', '#E6F0E2']),
    'fr_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'fr_granite': pk.make_ramp(['#26283A', '#444658', '#6A6A76', '#949090', '#C0B6A8', '#EEE0C8']),
    'fr_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'fr_wetstone': pk.make_ramp(['#1E2432', '#363E4C', '#535C68', '#7A828A', '#AAB0B0', '#E0E0D6']),
    'fr_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'fr_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'fr_pastelwall': pk.make_ramp(['#5A3444', '#925052', '#C67A62', '#E6A47E', '#F6CCA8', '#FEECD4']),
    'fr_stallgreen': pk.make_ramp(['#08201E', '#123A32', '#1E5846', '#3C7E62', '#7AAC8C', '#C8DEC4']),
    'fr_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'fr_crepe': pk.make_ramp(['#5A2C1C', '#96562A', '#CA8C44', '#E8BA6C', '#F8DCA0', '#FFF4D4']),
    'fr_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'fr_mimosa': pk.make_ramp(['#5A4A1C', '#967618', '#CEA41C', '#F2CC30', '#FCE468', '#FFF8BC']),
    'fr_mimosaleaf': pk.make_ramp(['#16302C', '#2C4E42', '#4C705A', '#76967A', '#A8BEA0', '#DCE4CC']),
    'fr_lemon': pk.make_ramp(['#4E5A14', '#8A8A16', '#C6B41C', '#F0D630', '#FCEC72', '#FFFAC8']),
    'fr_lemonleaf': pk.make_ramp(['#0A2420', '#16402C', '#2A603A', '#4E8648', '#8CB06C', '#D2DCA8']),
    'fr_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'fr_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'fr_volcanograss': pk.make_ramp(['#1E3030', '#36503A', '#587446', '#829858', '#B2BC80', '#E4E2B8']),
    'fr_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'fr_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
    'fr_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'fr_frostdawn': pk.make_ramp(['#6C80B0', '#8C96C0', '#B0A0C0', '#D0A6B4', '#EABA9C', '#FFDCAE']),
    'fr_oldstone': pk.make_ramp(['#3A3250', '#665068', '#A87654', '#DA9E4C', '#F4C672', '#FFEEC0']),
    'fr_kingblue': pk.make_ramp(['#081038', '#0C2C80', '#0E54BE', '#1C8CE0', '#5CCCF0', '#D0F6FA']),
    'fr_kingorange': pk.make_ramp(['#3C1410', '#8C3412', '#D05A10', '#F6861C', '#FCB458', '#FFE8C0']),
    # ==== from Illinois (il_*), unchanged but for the name (its il_slate, a snow cloud, is fr_slatecloud here)
    'fr_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'fr_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'fr_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'fr_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'fr_limestone': pk.make_ramp(['#3A3A4C', '#625F66', '#908A84', '#BAB0A0', '#DED4BE', '#F8F0DC']),
    'fr_marble': pk.make_ramp(['#5A6078', '#888C9C', '#B2B2B6', '#D4D0CA', '#ECE6DA', '#FCF8EC']),
    'fr_glasshouse': pk.make_ramp(['#2C4450', '#4F6E74', '#7E9C98', '#AEC4B8', '#D8E2D0', '#F6F6E4']),
    # ---- skies
    'fr_slatecloud': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'fr_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'fr_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'fr_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'fr_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'fr_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'fr_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    # ---- water
    'fr_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'fr_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'fr_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'fr_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'fr_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    # ---- snow
    'fr_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'fr_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'fr_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'fr_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    # ---- land
    'fr_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'fr_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'fr_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'fr_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'fr_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    # ---- made things
    'fr_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'fr_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'fr_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'fr_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'fr_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'fr_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'fr_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'fr_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'fr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'fr_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'fr_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'fr_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'fr_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'fr_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'fr_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'fr_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'fr_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'fr_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'fr_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'fr_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'fr_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'fr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'fr_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- food
    'fr_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'fr_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'fr_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    # ---- living things
    'fr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'fr_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'fr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'fr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'fr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'fr_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'fr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'fr_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'fr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'fr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'fr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'fr_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'fr_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'fr_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
# drawn in quarter steps
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_frostdawn', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night',
        'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')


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


# ---- the plan of each version

# top: the first row of the aqueduct; tiers: rows of the three tiers from the top; water: its foot, the first row of the river; piers: middle column of each pier, the wide arch between
# the two that are `main` apart; small: pitch of the small arches; shore: the near waterline as (column, row); foot: the walkers' soles; rings: where the water is touched, one to seven
PLAN = {
    True: dict(top=4, tiers=(6, 12, 13), water=35, piers=[-7, 8, 23, 43, 58, 73], half=(2, 1), small=5, sky=[(0, 2.4), (8, 4.6), (16, 6.6), (24, 7.8), (34, 8.4)],
               shore=[(0, 52), (12, 53.5), (30, 57), (46, 60.5), (63, 63.5)], foot=61, rings=[(34, 56), (41, 54), (47, 53), (52, 52), (56, 51), (60, 50), (62, 48)], perch=(55, 39), tree=[(4, 34)]),
    False: dict(top=26, tiers=(5, 9, 10), water=50, piers=[-7, 5, 17, 33, 45, 57, 69], half=(2, 1), small=4, sky=[(0, 1.2), (10, 2.0), (18, 3.4), (25, 5.0), (34, 6.2), (48, 7.4)],
                shore=[(0, 57), (12, 58), (30, 60.5), (46, 62.5), (63, 64.5)], foot=62, rings=[(34, 59), (41, 58), (47, 57), (52, 56), (56, 55), (60, 54), (62, 52)], perch=(55, 44), tree=[]),
}


def at_pose(table, p):
    """The entry of a {pose: value} table that holds at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the aqueduct, square to the view

def openings(art):
    """The openings of the three tiers, top to bottom: masks."""
    P = PLAN[art]
    a, b, c = P['tiers']
    r1, r2, r3 = P['top'] + a, P['top'] + a + b, P['top'] + a + b + c
    small, mid, low = (np.zeros((N, N), bool) for _ in range(3))
    for x0, x1 in zip(P['piers'], P['piers'][1:]):
        k = P['small']
        for x in range(x0, x1, k):                                          # three small arches over each arch, four over the wide one
            w = k - 2
            on = box(x + 1, P['top'] + 2, x + w, r1 - 1)
            if w > 2:
                on &= ~((YY == P['top'] + 2) & (np.abs(XX - x - 1 - (w - 1) / 2) > (w - 1) / 2 - 0.5))
            small |= on
        for on, h, base, crown in ((mid, P['half'][1], r2, r1 + 2), (low, P['half'][0], r3, r2 + 2)):
            l, r = x0 + h + 1, x1 - h - 1                                   # first and last open column
            m, rad = (l + r) / 2, (r - l + 1) / 2
            rise = np.sqrt(np.clip(1 - ((XX - m) / rad) ** 2, 0, 1)) * min(rad, base - crown)
            on |= (XX >= l) & (XX <= r) & (YY < base) & (YY + 0.5 >= crown + min(rad, base - crown) - rise)
    return small, mid, low


def aqueduct(T, art):
    P = PLAN[art]
    a, b, c = P['tiers']
    top, r1, r2, r3 = P['top'], P['top'] + a, P['top'] + a + b, P['top'] + a + b + c
    small, mid, low = openings(art)
    body = box(0, top, 63, r3 - 1)
    # the shade of the hill at the left still lies on the foot; the first sun has come down to a slanting ragged line
    line = r2 + 2.0 + 0.04 * (XX - 20) + 3.4 * (vn(XX / 7.0, 0 * XX, 1.0, 3) - 0.5) + (6.0 if art else 4.0) * np.exp(-((XX - (44 if art else 35)) / 6.0) ** 2)
    sun = YY < line
    grain = 0.9 * (_hash(np.floor((XX + 2 * (YY % 2)) / 4), YY, 6) - 0.5)
    sun[:, 1:] &= ~(sun[:, 1:] & ~sun[:, :-1] & ~np.roll(sun, -1, 1)[:, 1:])
    grain = np.where(YY < r1, 0.3 * grain, grain)                            # the small tier stays calm, or its arches are a comb
    tier = np.where(YY < r1, 5.8, np.where(YY < r2, 5.1, 5.0)) - (0 if art else 0.4)
    T.put(body, 'fr_oldstone', whole(np.where(sun, tier + grain, 3.0 + 0.6 * grain), 2))
    T.put(box(0, top, 63, top), 'fr_oldstone', 8.8 if art else 8.2)                         # the cover slabs of the channel
    T.put(box(0, top + 1, 63, top + 1), 'fr_oldstone', 6.4)
    for y in (r1, r2):                                                      # ledges: each tier stands back on the one below
        T.put(box(0, y, 63, y), 'fr_oldstone', whole(np.where(sun, 8.6, 5.0), 2))
        T.put(box(0, y + 1, 63, y + 1), 'fr_oldstone', whole(np.where(sun, 5.2, 2.8), 2))
    for o, deep in ((small, 0), (mid, 1), (low, 1)):
        edge = body & ~o
        if deep:
            crown = shifted(o, 0, -1) & edge
            T.put(crown, 'fr_oldstone', whole(np.where(sun, 7.8, 4.4), 2))
        right, left = o & shifted(~o, -1, 0), o & shifted(~o, 1, 0)         # the inner sides of the arch: the sun comes from the left, so the right one is lit
        T.put(o, 'fr_mist', 0)
        if deep:
            T.put(left, 'fr_oldstone', whole(np.where(sun, 3.2, 2.0), 2))
            T.put(right, 'fr_oldstone', whole(np.where(sun, 8.8, 3.8), 2))
            T.put(o & shifted(~o, 0, 1), 'fr_oldstone', whole(np.where(sun, 3.4, 2.0), 2))
    # blocks left standing out of the wall for the builders' scaffold: a lit stone with its shadow to the right
    for x in P['piers']:
        for y in (r1 + 4, r1 + 8, r2 + 5, r2 + 9) if art else (r1 + 4, r2 + 5):
            lit = y < line[0, min(63, max(0, x))]
            T.dot(x - 1, y, 'fr_oldstone', 7.8 if lit else 4.6)
            T.dot(x, y, 'fr_oldstone', 4.4 if lit else 2.4)
    return small | mid | low


def beyond(im, art, on):
    """What is seen through the arches: pale sky above, a wooded slope in frost haze, the bright river at its foot."""
    P = PLAN[art]
    B = Tones()
    B.put(YY >= 0, 'fr_frostdawn', whole(sky_steps(P['sky'], YY), 4))
    w = P['water']
    crest = w - 12 - 3.0 * np.sin((XX - 6) / 13.0) + 1.4 * (vn(XX / 3.0, 0 * XX, 1.0, 9) - 0.5) + (0 if art else 2)
    B.put(YY >= crest, 'fr_mimosaleaf', whole(3.4 + 1.6 * (vn(XX / 2.0, YY / 1.6, 1.0, 4) - 0.5) + 0.10 * (YY - crest), 2))
    B.put(YY >= w - 2, 'fr_greenwater', 7.4)
    back = np.zeros((N, N, 3))
    B.lay(back)
    haze = colours('fr_frostdawn', np.full((N, N), 3.6))                     # frost haze: far things pale and blue
    back = np.where((YY >= np.minimum(crest - 4, w))[..., None], back * 0.62 + haze * 0.38, back)
    im[on] = back[on]
    soft = on & (YY < P['top'] + P['tiers'][0])                             # the small openings: softened toward the stone
    im[soft] = im[soft] * (0.8 if art else 0.68) + np.array(rgb(pk.shade('fr_oldstone', 5.6))) * (0.2 if art else 0.32)


TREE = ['...u....u..',
        '.u..u..u..u',
        '..u.t.u..u.',
        'u..tt.t.u..',
        '.u..t.tu..u',
        '..t.tt..u.u',
        'u..ttt.tu..',
        '.uu.tt.t..u',
        '...tttt..u.',
        'u...tt..tu.',
        '.ut.ttt.t..',
        '...tttttu..',
        '....tt.....',
        '....tt.....',
        '....tt.....',
        '...ttt.....',
        '...tttt....']


def trees(T, art):
    for x, foot in PLAN[art]['tree']:
        T.sprite(TREE, x - 5, foot, dict(t=('fr_oakbark', 3.0), u=('fr_oakbark', 5.0)))


def mirrored(im, art):
    """The piers' broken image in the river: whole at the foot, then level dashes of unlike length, fading; still."""
    P = PLAN[art]
    for i, x in enumerate(P['piers']):
        for k in range(10 if art else 5):
            l, long = [(-2, 5), (-2, 5), (-1, 5), (-3, 4), (-1, 3), (-2, 6), (0, 3)][(k + 2 * i * (k > 1)) % 7]
            if k > 1 and (k + i) % 3 == 0:
                continue
            on = box(x + l, P['water'] + 1 + k, x + l + long - 1, P['water'] + 1 + k)
            a = 0.5 * (1 - k / (13.0 if art else 7.0))
            im[on] = im[on] * (1 - a) + np.array(rgb(pk.shade('fr_oldstone', 5.0))) * a


# ---- river and shingle

def shoreline(art):
    return np.round(curve(PLAN[art]['shore'], XX) + 0.9 * (vn(XX / 4.0, 0 * XX, 1.0, 12) - 0.5))


def river(T, art, p):
    P = PLAN[art]
    w = P['water']
    d = YY - w
    q = p / BEATS
    n = pvn(XX / 8.0 + 8 * q * (1 - 2 * (YY % 2)), YY * 1.0, 8, 3) - 0.5
    deep = np.interp(d, [0, 1, 4, 10, 18, 28], [2.4, 2.4, 3.2, 3.6, 4.0, 4.6])
    T.put(d >= 0, 'fr_greenwater', whole(deep - (0 if art else 0.5) + np.interp(d, [0, 4, 20], [0.6, 1.4, 1.9]) * n, 2))
    T.put((d == 0) & (_hash(np.floor(XX / 3), 0 * XX, 5) > 0.35), 'fr_oldstone', 3.0)       # the rock the piers stand on
    # clear shallows over pale stones
    s = shoreline(art)
    T.lift((YY >= s - 3) & (d > 2), whole(0.4 * np.clip(YY - s + 4, 0, 3), 2))


def shingle(T, art):
    """Rounded pale stones, unlike sizes, wet at the edge; rime lies along the tops of some."""
    s = shoreline(art)
    d = YY - s
    on = d >= 0
    cell = np.floor((XX + 1.7 * YY + 2.0 * vn(XX / 3.0, YY / 2.0, 1.0, 21)) / 3.0)
    tone = _hash(cell, np.floor(YY / 2), 22)
    T.put(on, 'fr_gravel', whole(3.0 + 2.6 * tone - 0.9 * (YY % 2) * (tone > 0.3), 2))
    rime = on & (d > 1) & (YY % 2 == 0) & (cell % 2 == 0) & (_hash(cell, np.floor(YY / 2), 23) > 0.4)
    T.put(rime, 'fr_frostgrass', whole(7.6 + 1.6 * tone, 2))
    T.put(d == 0, 'fr_gravel', whole(1.4 + 1.4 * tone, 2))
    T.put((d == -1) & (_hash(np.floor(XX / 4), 0 * XX, 24) > 0.3), 'fr_greenwater', 7.0)


# ---- the walkers. Sun from the left: their left edges are lit. s skin, S its shade, l lit; w W hair; e eye; m mouth
GRANDAD = {
    'side': ['..www....',
             '.wwwww...',
             '.wwwsss..',
             '.wWsses..',
             '.wSssssn.',
             '..Sssss..',
             '..ssssm..',
             '...sss...'],
    'down': ['.........',
             '..wwww...',
             '.wwwwss..',
             '.wwWsss..',
             '.wWsses..',
             '..Sssssn.',
             '..Ssssm..',
             '...sss...'],
    'laugh': ['..www....',
              '.wwwwss..',
              '.wwwses..',
              '.wWssssn.',
              '.wSssss..',
              '..Sssmm..',
              '..Sssss..',
              '...sss...'],
}
TORSO = ['..pppPP..',
         '.lpccccC.',
         '.lcccccC.',
         '.lccccCC.',
         '.lccccC..',
         '.lccccC..',
         '.lcccccC.',
         '.lcccccC.']
LEGS1 = {
    'stand': ['..tttTT..',
              '..tt.TT..',
              '..tt.TT..',
              '..tt.TT..',
              '..bbb.BBB'],
    'wide': ['..ttttTT..',
             '.ttt..TT..',
             '.tt....TT.',
             'ttt....TT.',
             'bbb....BBB'],
    'half': ['..tttttt..',
             '..tt..TTT.',
             '..ttt..TT.',
             '...tt..TT.',
             '..bbb..BBB'],
}
LOW = ['..pppPP....',
       '.lpccccC...',
       '.lcccccCC..',
       '.lccccccC..',
       '.lcccttttT.',
       '..ttttttTT.',
       '..tttt..TT.',
       '.bbbb..BBB.']
GINK = dict(w=('fr_hair', 9.4), W=('fr_hair', 7.6), s=('fr_skin', 2.8), S=('fr_skin', 1.8), n=('fr_skin', 3.6), e=('fr_hair', 0.0), m=('fr_skin', 1.0), L=('fr_paint_cream', 7.4),
            p=('fr_paint_yellow', 6.4), P=('fr_paint_yellow', 4.8), c=('fr_cloth_plum', 3.6), C=('fr_cloth_plum', 2.2), l=('fr_cloth_plum', 5.6), t=('fr_wool', 3.0), T=('fr_wool', 2.0), b=('fr_timber', 2.4), B=('fr_timber', 1.6))

GIRL = {
    'look': ['..hhhh...',
             '.hhhhhh..',
             '.HHHHHH..',
             '.kkssss..',
             '.kksses..',
             '.kkssssn.',
             '.kkSssm..',
             '.kkSsss..'],
    'glad': ['..hhhh...',
             '.hhhhhh..',
             '.HHHHHH..',
             '.kkssss..',
             '.kksses..',
             '.kksSssn.',
             '.kkSsmm..',
             '.kkSsss..'],
}
COAT = ['..qqqqq..',
        '.laaaaaA.',
        '.laaaaaA.',
        '.laaaaaA.',
        '.laaaaaA.',
        '.laaaaaA.',
        '.laaaaaA.',
        '.laaaaAA.']
LEGS2 = ['..tt.TT..',
         '..tt.TT..',
         '..tt.TT..',
         '..bb.BB..',
         '..bbb.BBB']
RINK = dict(h=('fr_cloth_red', 4.4), H=('fr_cloth_red', 6.4), k=('fr_hair', 0.6), s=('fr_skin', 7.6), S=('fr_skin', 6.4), n=('fr_skin', 8.0), e=('fr_hair', 0.0), m=('fr_skin', 5.0), L=('fr_paint_cream', 9.0),
            q=('fr_cloth_red', 4.8), a=('fr_paint_cream', 6.6), A=('fr_paint_cream', 4.4), l=('fr_paint_cream', 9.0), t=('fr_cloth_teal', 2.6), T=('fr_cloth_teal', 1.8), b=('fr_timber', 3.4), B=('fr_timber', 2.4))


def limb(T, pts, name, s, wide=2):
    """A sleeve through the corners given, `wide` pixels thick."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        k = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(k + 1):
            x, y = round(x0 + (x1 - x0) * i / k), round(y0 + (y1 - y0) * i / k)
            for a in range(wide):
                for b in range(wide):
                    T.dot(x + a, y + b, name, s - 0.8 * (b == wide - 1))


# the thrower's arm for each pose of the body: corners from the shoulder (columns from his own, rows from his soles), then the hand's corner and the cuff
THROWS = {
    'back': dict(head='side', legs='wide', drop=1, near=[(2, -10), (-1, -9), (-2, -10)], hand=(-5, -12), cuff=(-3, -11), far=[(6, -10), (8, -9)], palm=(10, -9)),
    'fling': dict(head='side', legs='wide', drop=1, near=[(3, -10), (4, -6), (7, -5)], hand=(9, -5), cuff=(8, -5), far=[(1, -10), (-2, -9)], palm=(-4, -9)),
    'after': dict(head='side', legs='wide', drop=1, near=[(4, -11), (7, -11), (9, -12)], hand=(11, -13), cuff=(10, -12), far=[(1, -10), (-1, -8)], palm=(-2, -6)),
    'stand': dict(head='side', legs='stand', drop=0, near=[(2, -10), (2, -7)], hand=(2, -5), cuff=(2, -6), far=None, palm=None),
    'hand': dict(head='down', legs='stand', drop=0, near=[(3, -9), (6, -7), (8, -8)], hand=(10, -11), cuff=(9, -9), far=None, palm=None),
    'cheer': dict(head='laugh', legs='stand', drop=0, near=[(5, -11), (8, -13), (9, -16)], hand=(10, -20), cuff=(9, -18), far=[(1, -11), (-1, -13), (-1, -17)], palm=(-1, -19)),
    'half': dict(head='down', legs='half', drop=2, near=[(4, -8), (6, -5)], hand=(7, -3), cuff=(7, -4), far=None, palm=None),
    'low': dict(head='down', legs='low', drop=5, near=[(4, -11), (8, -9), (10, -8)], hand=(12, -6), cuff=(11, -7), far=None, palm=None),
}
# pose by pose
GRAND = {0: 'back', 3: 'fling', 4: 'after', 14: 'stand', 17: 'hand', 21: 'cheer', 25: 'stand', 27: 'half', 28: 'low', 30: 'half', 31: 'back'}
COUNT = {0: 0, 5: 1, 7: 2, 9: 3, 11: 4, 13: 5, 15: 6, 17: 7, 25: 0}


def grandad(T, art, p):
    F, X = PLAN[art]['foot'], 21
    q = THROWS[at_pose(GRAND, p)]
    y = F + q['drop']
    sl, sk = 'fr_cloth_plum', 'fr_skin'

    def end(h, c, s):
        T.put(box(X + c[0], y + c[1], X + c[0] + 1, y + c[1] + 1), 'fr_paint_yellow', 5.6)
        T.put(box(X + h[0], y + h[1], X + h[0] + 1, y + h[1] + 1), sk, s)

    if q['far']:
        far = [(X + a, y + b) for a, b in q['far']]
        limb(T, far, sl, 2.6)
        end(q['palm'], q['far'][-1], 2.4)
    if q['legs'] == 'low':
        T.sprite(LOW, X, F, GINK)
    else:
        T.sprite(LEGS1[q['legs']], X, F, GINK)
        T.sprite(TORSO, X, y - 5, GINK)
    T.sprite(GRANDAD[q['head']], X, y - 13, GINK)
    limb(T, [(X + a, y + b) for a, b in q['near']], sl, 4.4)
    end(q['hand'], q['cuff'], 3.0)
    if at_pose(GRAND, p) == 'back' or p == 30:
        a, b = q['hand']
        T.put(box(X + a - 1, y + b, X + a, y + b), 'fr_gravel', 8.6)


# hands that count as one counts in France: the thumb first, then finger after finger; drawn for the hand at the right, mirrored for the other
HANDS = [None,
         ['......', '......', 's.....', 'ssss..', '.sss..'],
         ['..s...', '..s...', 's.s...', 'ssss..', '.sss..'],
         ['..s.s.', '..s.s.', 's.s.s.', 'sssss.', '.ssss.'],
         ['...s..', '..sSs.', 's.sSs.', 'sssss.', '.ssss.'],
         ['..sSs.', '..sSsS', 's.sSsS', 'ssssss', '.ssss.']]


def counter(T, art, p):
    F, X = PLAN[art]['foot'] - 1, 4
    n = at_pose(COUNT, p)
    ink = dict(s=('fr_skin', 7.8), S=('fr_skin', 6.0))
    T.sprite(LEGS2, X, F, RINK)
    T.sprite(COAT, X, F - 5, RINK)
    T.sprite(GIRL['glad' if 13 <= p < 25 else 'look'], X, F - 12, RINK)
    a, b = min(n, 5), max(0, n - 5)
    if a:
        limb(T, [(X + 5, F - 10), (X + 7, F - 8), (X + 9, F - 9), (X + 10, F - 13)], 'fr_paint_cream', 7.6)
        T.put(box(X + 10, F - 14, X + 11, F - 14), 'fr_cloth_red', 4.6)
        T.sprite(HANDS[a], X + 9, F - 15, ink)
    else:
        T.put(box(X + 4, F - 11, X + 4, F - 7), 'fr_paint_cream', 4.4)       # the arm hangs, its hand in the pocket
        T.put(box(X + 5, F - 7, X + 6, F - 7), 'fr_cloth_red', 4.6)
    if b:
        limb(T, [(X + 0, F - 10), (X - 2, F - 9), (X - 3, F - 13)], 'fr_paint_cream', 7.6)
        T.put(box(X - 3, F - 14, X - 2, F - 14), 'fr_cloth_red', 4.6)
        T.sprite(HANDS[b], X - 4, F - 15, ink)


# ---- the kingfisher, drawn looking left. b back, B the bright strip and crown, d dark wing, o breast, O its lit part, w throat and ear patch, K bill, e eye, r feet
BIRD = {
    'sit': ['.....BBb..',
            '....BbBbb.',
            'KKKKeoowb.',
            '....wwobB.',
            '....oOobBb',
            '....oOodBb',
            '.....oodBb',
            '......odb.',
            '.....r..b.'],
    'crouch': ['..........',
               '....BBb...',
               '...BbBbbb.',
               '..KeoowbBb',
               '.K.wwoobBb',
               'K..oOoodBb',
               '....ooodBb',
               '......odb.',
               '.....r..b.'],
    'stoop': ['.....bbb..',
              '....bdBbb.',
              '...obBbb..',
              '..ewoobb..',
              '.Kbwoo....',
              'K.........'],
    'up': ['...dd......',
           '..bbdd.....',
           '..bbbdBBb..',
           'bbBBBbbeKKK',
           '..ooooowo..',
           '....oo.....'],
    'glide': ['.......BB..',
              'bbBBBbbbeKK',
              '..obbbowo..',
              '...bbdoo...',
              '...bdd.....',
              '....d......'],
}
KINK = dict(b=('fr_kingblue', 4.4), B=('fr_kingblue', 7.6), d=('fr_kingblue', 2.2), o=('fr_kingorange', 5.6), O=('fr_kingorange', 7.0), w=('fr_paint_cream', 9.0), K=('fr_kingblue', 0.0), e=('fr_kingblue', 0.0), r=('fr_kingorange', 6.0))
PLUNGE = 12                                                                 # the pose of its splash


def branch(T, art):
    """A bare branch that leans in from the near bank, frost along its upper side."""
    x, y = PLAN[art]['perch']
    for i, (a, b) in enumerate([(-5, 1), (-4, 1), (-3, 1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, -1), (4, -1), (5, -1), (6, -1), (7, -2), (8, -2)]):
        T.dot(x + a, y + 1 + b, 'fr_oakbark', 2.4)
        if a > -3:
            T.dot(x + a, y + 2 + b, 'fr_oakbark', 1.4)
        if i % 4 != 1:
            T.dot(x + a, y + b + 1, 'fr_frostgrass', 7.4)
    for a, b in ((-6, 2), (-7, 2), (-7, 1)):
        T.dot(x + a, y + b, 'fr_oakbark', 2.4)


def kingfisher(T, art, p):
    x, y = PLAN[art]['perch']
    rx, ry = PLAN[art]['rings'][4]
    fish = dict(f=('fr_spray', 9.4), g=('fr_spray', 4.4), e=('fr_kingblue', 0.0))
    FISH = ['.ggg.g', 'geffg.', '.fff.g']                                      # held by the tail, its head outward
    gap = y - ry                                                            # rows from the perch down to the line of the stone, negative
    if p < 6 or p >= 18:
        kind, bx, by, flip = 'sit', x - 6, y + 1, False
        if 19 <= p < 25 and (p // 2) % 2:                                   # it swings the fish from side to side against the branch
            bx, flip = x - 6, True
    elif p == 6:
        kind, bx, by, flip = 'crouch', x - 6, y + 1, False
    elif p < 13:                                                            # off the branch, round over the water, then low along the line of the stone
        if p == PLUNGE:
            return
        kind, bx, down, flip = {7: ('up', 42, 0.05, True), 8: ('glide', 34, 0.2, True), 9: ('up', 33, 0.45, False), 10: ('glide', 40, 0.7, False), 11: ('stoop', 48, 0.9, True)}[p]
        by = ry - 1 + round(gap * (1 - down))
    else:                                                                   # up with the fish, a turn over the water, back to the branch
        kind, bx, up, flip = [('up', 46, 3, False), ('glide', 47, 4, False), ('glide', 48, 5, False), ('up', 52, 7, True), ('up', 50, 9, True)][p - 13]
        by = ry - up
    rows = BIRD[kind]
    T.sprite(rows, bx, by, KINK, flip=flip)
    if 13 <= p < 25:                                                        # the fish across its bill
        if kind == 'sit':
            tip, row, left = (bx + 9 if flip else bx), by - 6, not flip
            T.sprite(FISH, tip - 3 if left else tip - 2, row + 1, fish, flip=not left)
        else:
            tip, row, left = (bx if flip else bx + 10), by - (2 if kind == 'up' else 4), flip
            T.sprite(FISH, tip - 3 if left else tip - 2, row + 1, fish, flip=not left)
            if p in (14, 16):                                               # it drips
                T.dot(rx + 4 + (p == 16) * 2, ry - 3, 'fr_spray', 9.0)


# ---- stone and rings

STONE = {3: None, 4: (28, -4), 6: (0, 1), 8: (1, 2), 10: (2, 3)}
BORN = [5, 7, 9, 11, 12, 15, 17]                                            # the pose at which each ring begins
WIDE = [7, 6, 5, 5, 5, 3, 3]                                                # their widths: the farther out, the smaller


def rings(T, art, p):
    R = PLAN[art]['rings']
    for (x, y), b, w in zip(R, BORN, WIDE):
        t = p - b
        if t < 0 or t > 10:
            continue
        s = np.interp(t, [0, 3, 7, 10], [9.0, 8.8, 7.4, 5.6])
        if t == 0:
            T.put(box(x - 1, y, x + 1, y), 'fr_greenwater', 9.0)
            T.dot(x, y - 1, 'fr_spray', 8.0)
            continue
        w = w if t > 2 else max(3, w - 2)
        a, c = x - w // 2, x - w // 2 + w - 1
        if w <= 3:
            T.put(box(a, y, c, y), 'fr_greenwater', s)
            T.put(box(a, y + 1, c, y + 1), 'fr_greenwater', 2.4)
            continue
        T.put(box(a + 1, y, c - 1, y), 'fr_greenwater', 3.2)
        T.put(box(a, y, a, y) | box(c, y, c, y), 'fr_greenwater', s - 1.2)
        T.put(box(a + 1, y - 1, c - 1, y - 1), 'fr_greenwater', s - 1.6)
        T.put(box(a + 1, y + 1, c - 1, y + 1), 'fr_greenwater', s)
    if p == PLUNGE:                                                         # the bird goes in
        x, y = R[4]
        for a, b, s in ((-3, -2, 7.0), (-2, -4, 8.0), (-1, -1, 9.0), (0, -3, 9.0), (0, -1, 9.4), (1, -5, 8.0), (1, -1, 9.0), (2, -3, 8.0), (3, -2, 7.0), (-1, -3, 8.4), (1, -2, 9.0), (0, -2, 9.0)):
            T.dot(x + a, y + b, 'fr_spray', s)
    if p in (4, 6, 8, 10):                                                  # the stone between two hops
        i = p // 2 - 2
        x0, y0 = (R[0][0] - 4, R[0][1] - 3) if i == 0 else R[i - 1]
        x, y = (x0 + R[i][0]) // 2, (y0 + R[i][1]) // 2 - (2 if i == 0 else 5 - i)
        T.put(box(x, y, x + 1, y), 'fr_gravel', 9.4)


# ---- the scene

def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'fr_frostdawn', whole(sky_steps(P['sky'], YY), 4))
    on = aqueduct(T, art)
    river(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    seen = on & (T.name == T.index('fr_mist'))
    beyond(im, art, seen)
    mirrored(im, art)
    A = Tones()
    trees(A, art)
    rings(A, art, p)
    shingle(A, art)
    branch(A, art)
    counter(A, art, p)
    grandad(A, art, p)
    kingfisher(A, art, p)
    A.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'old aqueduct')


if __name__ == '__main__':
    skies = {'frosty sunrise': [(y, pk.shade('fr_frostdawn', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
