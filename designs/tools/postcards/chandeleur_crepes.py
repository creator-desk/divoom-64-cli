"""chandeleur-crepes: on the second of February a child flips a crepe with a coin in the other hand, and it comes down on the grandmother's head; a farmhouse kitchen in Brittany for France, 2028, on a 64x64 LED panel.

The picture. A blue-green kitchen wall under an oak beam, warm round a copper lamp. On the left a grandmother with short white hair and a rose shirt sits at the table, very straight, a plate held ready; before her a stack of crepes and a crock of batter. In the middle a small cream gas cooker, a black pan over four still blue flames. On the right a child in coral dungarees and a lilac shirt stands on a low stool,
the pan's handle in the right hand and a gold coin in the left, held well out. A black and white cat sits on the sill, grey rain running down the pane behind it.

The custom. At la Chandeleur whoever tosses the first crepe with the right hand while holding a gold coin in the left has luck and money all year, if the crepe comes down flat in the pan.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Frame 0 is the held breath: the crepe is at the top of its flight and three heads look up. It turns over, bent and edge-on, tips, and lands on the grandmother's head. Nobody moves. She looks at us, then up at its edge, lifts it off with two fingers and lays it on her plate: so it did come down flat, more or less. She tears off a corner, chews with her eyes shut and nods:
it counts. The child holds the coin up. She goes on tasting until the plate is empty; the cat licks its lips.

How the loop closes. Nothing is carried off unseen: the crepe is eaten in view, the grandmother pours a ladle of new batter from the crock, it spreads and turns gold, the child looks at the coin, breathes in, dips the pan and flips. The stack on the table never changes, and the plate is empty and ready again.

The face. The same room seven rows lower; window, cat and lamp stand in the side columns. The crepe flies low, between the two heads and never above row 28; nothing changes at x 10-54 above that. Clock and date stand on the plain wall with the light text pair.

Sizes. About 34 px to the metre: the crepe 15 px, about 0.4 m, the pan 13 px. The child is 1.05 m, the stool a little over 0.2 m. The cat is 13 px high.

Where it departs from fact. Pans for crepes are mostly 24 to 30 cm across: this one is larger so that it can be seen, and the crepe is a little larger still. Batter takes about a minute to set, here one second. The coin is four times too large. Heads are large for the bodies.

New here: the ramps fr_kitchenwall, fr_raingrey, fr_enamel, fr_tomette, fr_coral, fr_lilac, fr_rosecloth, fr_inkcat, fr_silverhair; `crepe` with its fourteen drawings, `window` (rain that closes its loop, a bar and an upright that never cross), `cat` with six heads, `cooker`, `pan`, `shelf`, `lamp`, `child` and `gran` with side, raised and front heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chandeleur-crepes'
FRAMES, SPEED = 48, 200
META = {"title": "Crêpe Day", "category": "holiday",
        "description": "Crêpe Day in a farmhouse kitchen in Brittany: a child flips a crêpe with a coin in the other hand, for luck all year, and three heads follow it up and down. It misses the pan. "
                       "#crepes #chandeleur #pixelart"}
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
    'fr_kitchenwall': pk.make_ramp(['#14202E', '#1E3642', '#2C5058', '#4C7470', '#8CA088', '#E0D8AE']),
    'fr_raingrey': pk.make_ramp(['#3E4C5C', '#64748A', '#8E9CAC', '#B2BCC4', '#D2D8D8', '#F2F2EA']),
    'fr_enamel': pk.make_ramp(['#3E3C5C', '#74708C', '#ACA4A8', '#D8CCB8', '#F0E4C8', '#FFFAE8']),
    'fr_tomette': pk.make_ramp(['#26142A', '#4A2230', '#7C3A36', '#AC5C44', '#D49068', '#F8D0A4']),
    'fr_coral': pk.make_ramp(['#3A1230', '#7E2238', '#C23E42', '#EA6A54', '#FCA484', '#FFE0C6']),
    'fr_lilac': pk.make_ramp(['#2E2650', '#54487E', '#8272AE', '#AC9ED0', '#D2C8E8', '#F6F0FA']),
    'fr_rosecloth': pk.make_ramp(['#3A1838', '#74304E', '#B04E6C', '#D87C8C', '#F2B2B0', '#FFE4DA']),
    'fr_inkcat': pk.make_ramp(['#0C0C18', '#1A1A2A', '#2C2E42', '#4A5064', '#8890A0', '#E4E6E8']),
    'fr_silverhair': pk.make_ramp(['#3A4260', '#687288', '#98A0AE', '#C2C6CA', '#E2E2DC', '#FCFAF0']),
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
# the ramps drawn in quarter steps
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_kitchenwall', 'fr_raingrey', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk',
        'fr_night', 'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')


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


# ---- the plan of each version. B: the row the child's head begins on
PLAN = {True: dict(B=23), False: dict(B=30)}

# ---- the story, pose by pose (32 poses)
CHILD_AT = ['up'] * 5 + ['level'] + ['gape'] * 7 + ['level'] * 4 + ['level'] * 3 + ['laugh'] * 6 + ['level', 'coin', 'coin', 'breath', 'dip', 'flip']
GRAN_AT = ['up'] * 5 + ['level', 'hit', 'hit', 'hit', 'front', 'front', 'peek', 'peek', 'pinch', 'lift', 'lower', 'laid', 'taste', 'chew', 'nod', 'glad', 'eat1', 'eat2', 'eat3', 'chew', 'ladle', 'pour', 'back', 'level', 'level', 'level', 'up']
CAT_AT = ['up'] * 5 + ['left', 'down'] + ['stare'] * 9 + ['down'] * 3 + ['lick', 'stare', 'lick', 'stare', 'lick', 'stare', 'shut', 'shut', 'down', 'down', 'down', 'down', 'up']
assert len(CHILD_AT) == len(GRAN_AT) == len(CAT_AT) == BEATS, (len(CHILD_AT), len(GRAN_AT), len(CAT_AT))
# where the crepe is while it is in the air: pose: (drawing, column of its middle, rows below B of its middle), art then face
FLY = {True: {0: ('open', 27, -14), 1: ('wave', 26, -16), 2: ('bent', 24, -17), 3: ('edge', 22, -15), 4: ('bowl', 17, -11), 5: ('bowl', 11, -3), 31: ('rise', 29, 6)},
       False: {0: ('open', 27, 2), 1: ('wave', 26, 1), 2: ('bent', 24, 1), 3: ('edge', 21, 0), 4: ('bowl', 16, 0), 5: ('bowl', 11, 0), 31: ('rise', 29, 9)}}


# ---- heads, drawn looking right. s skin, S its shade, l lit; h, H hair; e eye; n nose; m mouth
CHILD = {
    'side': ['...hhhhh....',
             '.hhhHhhhh...',
             '.hhhhhhhHh..',
             'hhHhhhhhhhh.',
             'hhhhhhhhhss.',
             'hhhhHhhsssl.',
             'hHhhhhsssel.',
             'hhhhhSsssssn',
             '.hhhhssssss.',
             '..hhssssssm.',
             '....ssssss..',
             '....ssss....'],
    'up': ['............',
           '..hhhhh.....',
           '.hhhHhhhh...',
           'hhhhhhhhss..',
           'hHhhhhhssel.',
           'hhhhHhhssssn',
           'hhhhhhSssss.',
           '.hhhhsssssm.',
           '..hhsssssss.',
           '...hssssss..',
           '....ssss....',
           '....ssss....'],
    'front': ['...hhhhhh...',
              '..hhHhhhhh..',
              '.hhhhhhhHhh.',
              'hhHhhhhhhhhh',
              'hhhssssssHhh',
              'hhsssssssshh',
              'hhsesssseshh',
              '.hsssllsssh.',
              '..ssssssss..',
              '..ssssssss..',
              '...ssssss...',
              '....ssss....'],
}
GRAN = {
    'side': ['...hhhh....',
             '..hHhhHhh..',
             '.hHhhhhhhh.',
             '.hhHhhHhss.',
             '.hhhhhsssl.',
             '.hHhsSssel.',
             '.hhhsssssSn',
             '..hhssssss.',
             '..hSsssssm.',
             '...Sssssss.',
             '....sssss..',
             '....sss....'],
    'up': ['...........',
           '..hhhhh....',
           '.hHhhHhh...',
           '.hhhhhhss..',
           '.hHhhhssel.',
           '.hhhsSssssn',
           '.hhhsssssS.',
           '.hhhsssssm.',
           '..hSssssss.',
           '...Ssssss..',
           '....ssss...',
           '....sss....'],
    'front': ['...hhhhh...',
              '..hHhhHhh..',
              '.hHhhhhhhh.',
              '.hhhHhhshh.',
              '.hssssssHh.',
              '.hsesssesh.',
              '..ssslsss..',
              '..sssssss..',
              '..sscmcss..',
              '..sssssss..',
              '...sssss...',
              '....sss....'],
}
CATHEAD = {
    'left': ['..k...k..',
             '..kk.kkk.',
             '.kkkkkkk.',
             '.kakkakkk',
             '.kwpwkkkk',
             '..wwwkkk.'],
    'stare': ['.k...k...',
              '.kk.kkk..',
              'kkkkkkkk.',
              'kakkakkk.',
              'kwpwkkkk.',
              '.wwwkkk..'],
    'lick': ['.k...k...',
             '.kk.kkk..',
             'kkkkkkkk.',
             'kakkakkk.',
             'kwwwkkkk.',
             '.wtwkkk..'],
    'shut': ['.k...k...',
             '.kk.kkk..',
             'kkkkkkkk.',
             'kKkkKkkk.',
             'kwpwkkkk.',
             '.wwwkkk..'],
    'down': ['.........',
             '.k...k...',
             '.kk.kkk..',
             'kkkkkkkk.',
             'kkkkkkkk.',
             'kakkakkk.',
             'kwpwkkk..'],
    'up': ['.k....k..',
           'kkk..kkk.',
           'kakkakkk.',
           'kwpwkkkk.',
           '.wwwkkkk.',
           '..wwkkk..'],
}
CATBODY = ['...wwkk....',
           '..kwwkkk...',
           '..kwwwkkk..',
           '..kkwwkkkk.',
           '..kkwkkkkkk',
           '..kkkkKkkkk',
           '..wwkwwkkkk']
CREPE = {
    'open': ['.......bbbbbb..',
             '....bbbggggggb.',
             '..bbggdgggggdgb',
             '.bgggggggGggggb',
             'bggdggGgggggdgb',
             'bgggggggggdggb.',
             'bbggdggggggbb..',
             'lbbbggggbbb....',
             '.llbbbbb.......'],
    'wave': ['..bbbb........',
             '.bggdgbb......',
             'bggbbgggbb..bb',
             'bb...bbgdgbbgb',
             '.......bggggb.',
             '........bbbb..'],
    'bent': ['....bbbbbb...',
             '..bbllllglb..',
             '.blgllllllgb.',
             'bgGllllgllb..',
             'bgggGbbbbb...',
             '.bggb........',
             '..bb.........'],
    'edge': ['.bbbb.........',
             'bggggbbb......',
             '.bbdgggggbbb..',
             '...bbbggdgggb.',
             '......bbbgGggb',
             '.........bbbb.'],
    'bowl': ['.......bbbb.',
             'bb...bbgggGb',
             'bgbbbggdggb.',
             'bggdggggbb..',
             '.bbbbbbb....'],
    'rise': ['...bbbbbbb...',
             '.bbllgllllbb.',
             'bggbbbbbbbggb',
             'bb.........bb'],
    'hit': ['...........bb..',
            '.bbbbb...bbgGb.',
            'bggggdbbbggdgb.',
            '.bbbggggggbbb..'],
    'hat': ['....bbbbbbb....',
            '..bbggggdggbb..',
            'bbggdgggggggdbb',
            'bgdgbbbbbbbbggb',
            'bggb........bgb',
            'bgb..........b.',
            '.b.............'],
    'hang': ['..bb....',
             '.bggb...',
             '.bgGb...',
             '.bggGb..',
             'bggGgb..',
             'bgdGggb.',
             'bggGggb.',
             'bggbGggb',
             '.bb.bgdb',
             '.....bb.'],
    'flat': ['..bbbbbbbb..',
             'bggdggGggggb',
             'gbbbbbbbbbbg'],
    'torn': ['..bbbbbb....',
             'bggdggGggb..',
             'gbbbbbbbbbb.'],
    'fold': ['..bbbb.',
             '.bggGgb',
             'bggdggb',
             'bggggb.',
             '.bbbb..'],
    'fold2': ['bbb.',
              'gGgb',
              'gdgb',
              'bbb.'],
    'bit': ['bgb', 'ggb'],
}
CINK = dict(b=('fr_crepe', 3.0), g=('fr_crepe', 6.8), G=('fr_crepe', 5.8), d=('fr_crepe', 3.8), l=('fr_crepe', 8.0))


def crepe(T, kind, x, y):
    """A crepe with the middle of its drawing at (x, y)."""
    rows = CREPE[kind]
    return T.sprite(rows, x - len(rows[0]) // 2, y + (len(rows) - 1) // 2 + (len(rows) - 1) % 2, CINK)


# ---- the room

def room(T, art):
    b = PLAN[art]['B']
    lx, ly = (7, 8) if art else (3, 8)
    r = np.hypot((XX - lx) * 0.8, YY - ly)
    T.put(YY >= 0, 'fr_kitchenwall', whole(3.2 + 1.6 * np.clip(1.1 - r / 34.0, 0, 1) + 1.4 * np.clip(1 - r / 12.0, 0, 1) - 0.5 * np.clip((XX - 44) / 20.0, 0, 1), 4))
    T.put(YY <= 1, 'fr_timber', whole(4.4 - 1.6 * (YY == 1) + 0.6 * (vn(XX / 9.0, YY, 1.0, 2) > 0.6), 2))      # an oak beam
    low = b + 24
    T.put(YY >= low, 'fr_kitchenwall', 2.4)
    T.put(YY == low, 'fr_timber', 3.4)
    f = YY >= b + 36
    row = np.floor((YY - b - 36) / 3)
    seam = ((YY - b - 36) % 3 == 0) | ((XX + 5 * (row % 2)) % 10 == 0)
    T.put(f, 'fr_tomette', whole(4.6 - 1.2 * seam, 2))


def shelf(T):
    """Two bowls and a jug on a short shelf."""
    T.put(box(36, 13, 48, 13), 'fr_timber', 6.4)
    T.put(box(37, 14, 47, 14), 'fr_timber', 3.0)
    T.put(box(37, 10, 41, 11) | box(38, 12, 40, 12), 'fr_paint_blue', 4.4)
    T.put(box(37, 9, 41, 9), 'fr_enamel', 7.6)
    T.put(box(43, 8, 46, 12), 'fr_enamel', whole(6.4 - 1.0 * (XX > 45), 2))
    T.put(box(42, 7, 46, 7), 'fr_enamel', 7.4)
    T.put(box(43, 10, 46, 10), 'fr_paint_blue', 4.4)
    T.put(box(47, 8, 47, 8) | box(47, 11, 47, 11) | box(48, 9, 48, 10), 'fr_enamel', 5.6)


def lamp(T, art):
    """A brass pendant with a cream glass shade, lit, still."""
    x, y = (7, 5) if art else (3, 5)
    T.put(box(x, 2, x, y - 1), 'fr_shutter_black', 2.0)
    for k, w in enumerate((1, 3, 5, 6)):
        on = (YY == y + k) & (np.abs(XX - x) <= w)
        T.put(on, 'fr_copper', whole(5.0 - 0.35 * (XX - x + w) / (w + 0.1) - 0.4 * k + 1.0 * (XX < x), 2))
    T.put((YY == y + 4) & (np.abs(XX - x) <= 5), 'fr_globelamp', 9.0)
    T.put((YY == y + 5) & (np.abs(XX - x) <= 3), 'fr_globelamp', 7.6)


DROPS = [(1, 2, 1, 4), (4, 9, 1, 3), (6, 15, 2, 5), (8, 5, 1, 3), (5, 17, 1, 4), (9, 12, 1, 3)]


def window(T, art, p):
    """A grey wet day outside; drops run down the pane in their own time, each a whole number of times the height."""
    x0, x1, y0, y1 = (52, 63, 3, 20) if art else (56, 63, 3, 25)
    T.put(box(x0 - 2, y0 - 1, 63, y1), 'fr_paint_cream', 5.4)
    T.put(box(x0 - 2, y0 - 1, x0 - 2, y1), 'fr_paint_cream', 3.6)
    on = box(x0, y0, x1, y1)
    s = 6.0 - 1.4 * (YY - y0) / (y1 - y0) + 0.6 * (vn(XX / 3.0, YY / 2.0, 1.0, 4) - 0.5)
    T.put(on, 'fr_raingrey', whole(s, 4))
    T.put(on & (YY > y1 - 5 + 1.5 * vn(XX / 4.0, 0 * XX, 1.0, 3)), 'fr_volcanograss', 5.0)
    T.put(on & (YY > y1 - 2), 'fr_volcanograss', 4.0)
    high = y1 - y0 + 1
    for x, at, laps, long in DROPS:
        y = int((at + p * laps * high / BEATS) % high)
        for k in range(long):
            yy = y - k
            if 0 <= yy:
                m = box(x0 + x, y0 + yy, x0 + x, y0 + yy) & on
                T.lift(m, 1.6 if k == 0 else 0.8)
    bar = y0 + (3 if art else 8)
    T.put(box(x0, bar, x1, bar), 'fr_paint_cream', 5.0)                       # one level bar, and an upright that stops at it
    T.put(box(x0 + 7, y0, x0 + 7, bar - 1) if art else box(x0 + 3, y0, x0 + 3, bar - 1), 'fr_paint_cream', 5.0)
    T.put(box(x0 - 3, y1 + 1, 63, y1 + 1), 'fr_paint_cream', 6.4)
    T.put(box(x0 - 3, y1 + 2, 63, y1 + 2), 'fr_paint_cream', 3.4)


KINK = dict(k=('fr_inkcat', 1.8), K=('fr_inkcat', 4.2), w=('fr_inkcat', 9.8), a=('fr_mimosa', 6.4), p=('fr_rosecloth', 5.0), t=('fr_coral', 6.0))


def cat(T, art, p):
    y = 20 if art else 25
    x = 52 if art else 54
    T.sprite(CATBODY, x, y, KINK)
    at = CAT_AT[p]
    rows = CATHEAD[at]
    T.sprite(rows, x + 1, y - 7 + (2 if at == 'down' else 0) + (1 if at in ('stare', 'lick', 'shut') else 0), KINK)


def cooker(T, art):
    """A small old gas cooker in cream enamel: two knobs and a tap, a rail with a yellow cloth, a narrow glass in its door."""
    b = PLAN[art]['B']
    T.put(box(20, b + 24, 37, 63), 'fr_enamel', whole(4.6 - 0.8 * (XX > 35) + 0.8 * (XX < 23), 2))
    T.put(box(19, b + 23, 38, b + 23), 'fr_shutter_black', 3.0)
    T.put(box(19, b + 24, 38, b + 24), 'fr_enamel', 6.4)
    for x in (25, 29, 33):
        T.put(box(x, b + 26, x + 1, b + 27), 'fr_steel', 3.6)
        T.dot(x, b + 26, 'fr_steel', 7.0)
    T.put(box(23, b + 29, 35, b + 29), 'fr_steel', 6.6)
    T.put(box(23, b + 30, 35, b + 30), 'fr_enamel', 2.8)
    T.put(box(23, b + 33, 35, b + 37), 'fr_shutter_black', whole(2.4 + 0.8 * ((XX + YY) % 11 < 2), 2))
    T.put(box(30, b + 29, 34, b + 35), 'fr_paint_blue', whole(5.0 + 0.8 * (XX < 32) + 0.8 * (YY == b + 29), 2))
    T.put(box(30, b + 34, 34, b + 34), 'fr_enamel', 7.0)
    for x, v in ((26, 5.4), (28, 6.4), (30, 5.6), (32, 6.4)):                 # small still flames
        T.dot(x, b + 22, 'fr_mediterranean', v)


def pan(T, art, dx, dy, fill):
    """The pan with its middle at column 28; fill: what lies in it."""
    b = PLAN[art]['B']
    x, y = 29 + dx, b + 19 + dy
    T.put(box(x - 5, y - 1, x + 5, y - 1), 'fr_shutter_black', 5.0)
    T.put(box(x - 6, y, x + 6, y), 'fr_shutter_black', 5.0)
    T.put(box(x - 5, y, x + 5, y), 'fr_shutter_black', 1.6)
    if fill:
        n, s, w = fill
        T.put(box(x - w, y, x + w, y), n, s)
        T.put(box(x - w + 1, y - 1, x + w - 1, y - 1), n, s - 1.0)
    T.put(box(x - 5, y + 1, x + 5, y + 1), 'fr_shutter_black', 3.0)
    T.put(box(x - 4, y + 2, x + 4, y + 2), 'fr_shutter_black', 1.6)
    for i in range(7, 10):
        T.dot(x + i, y - (i > 8), 'fr_shutter_black', 4.4)


FILL = {26: ('fr_enamel', 8.6, 2), 27: ('fr_enamel', 8.6, 4), 28: ('fr_crepe', 8.6, 5), 29: ('fr_crepe', 7.4, 5), 30: ('fr_crepe', 6.4, 5)}


# ---- the people

def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


WHO = {'child': dict(skin=3.0, cloth=('fr_lilac', 6.4), cuff=('fr_lilac', 8.4)), 'gran': dict(skin=6.8, cloth=('fr_rosecloth', 5.0), cuff=('fr_rosecloth', 7.6))}


def skin(v):
    return dict(s=('fr_skin', v), l=('fr_skin', v + 0.7), q=('fr_skin', v + 0.4), S=('fr_skin', v - 0.8), n=('fr_skin', v + 1.0), m=('fr_skin', v - (2.4 if v > 6 else 1.6)), c=('fr_skin', v - 0.8), d=('fr_skin', v - 1.6), e=('fr_hair', 0.0), x=('fr_skin', 0.4), t=('fr_enamel', 8.6))


INK = {'child': dict(skin(3.6), h=('fr_hair', 0.9), H=('fr_hair', 2.4)), 'gran': dict(skin(6.8), h=('fr_silverhair', 7.0), H=('fr_silverhair', 8.6))}


def limb(T, who, a, b, c, hand=True, r=2.0):
    """A sleeve from shoulder a over elbow b to wrist c, a cuff and a hand."""
    name, v = WHO[who]['cloth']
    a, b, c = (np.array(q, float) for q in (a, b, c))
    sl = thick(a, b, r, r - 0.2) | thick(b, c, r - 0.2, r - 0.5)
    T.put(sl, name, v)
    T.lift(sl & ~shifted(sl, 0, 1), 0.7)
    T.lift(sl & ~shifted(sl, 0, -1), -0.9)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * 0.6, c, r - 0.5, r - 0.5), *WHO[who]['cuff'])
    if hand:
        q = c + d * 2.0
        on = thick(q - d * 0.6, q + d * 0.5, 1.3, 1.2)
        T.put(on, 'fr_skin', WHO[who]['skin'] + 0.6)
        T.lift(on & ~shifted(on, 0, 1), 0.7)


def child_head(T, x, y, at):
    kind = {'up': 'up', 'flip': 'up', 'laugh': 'front'}.get(at, 'side')
    rows = [list(r) for r in CHILD[kind]]
    if at == 'gape':
        rows[9][9] = rows[9][10] = 'x'
    if at in ('breath', 'dip'):
        rows[8][8] = rows[8][9] = rows[9][8] = rows[9][9] = 'q'
        rows[9][10] = 'm'
    if at == 'laugh':
        rows[5], rows[6] = list('hhddssssddhh'), list('hhssssnsssHh')
        rows[7] = list('.hssssssssh.')
        for k, c in ((4, 'c'), (5, 'm'), (6, 'm'), (7, 'c')):
            rows[8 if c == 'c' else 9][k] = c
    T.sprite([''.join(r) for r in rows], x, y + 11, INK['child'], flip=at not in ('coin', 'laugh'))


def child(T, art, p):
    b = PLAN[art]['B']
    at = CHILD_AT[p]
    up = -1 if at in ('breath',) else 1 if at == 'dip' else 0
    # stool and legs
    T.put(box(40, b + 36, 53, b + 37), 'fr_timber', 6.2)
    T.put(box(40, b + 38, 53, b + 38), 'fr_timber', 3.4)
    T.put(box(41, b + 39, 42, 63) | box(51, b + 39, 52, 63), 'fr_timber', 4.4)
    name = 'fr_coral'
    T.put(box(43, b + 26, 46, b + 33) | box(48, b + 26, 51, b + 33), name, 4.4)
    T.put(box(47, b + 26, 47, b + 28), name, 3.0)
    T.put(box(42, b + 34, 46, b + 35) | box(48, b + 34, 51, b + 35), 'fr_enamel', 7.0)
    T.put(box(42, b + 35, 46, b + 35) | box(48, b + 35, 51, b + 35), 'fr_slate', 4.0)
    y = b + up
    # the far arm, on the pan
    dx, dy = {'dip': (0, 1), 'flip': (0, -2)}.get(at, (0, 0))
    limb(T, 'child', (45, y + 15), (43.5, b + 20 + dy), (41.5, b + 19.5 + dy), r=1.9)
    # the body
    on = poly([(43, y + 13), (50, y + 13), (52, y + 15), (52, b + 27), (43, b + 27), (42, y + 15)])
    T.put(on, 'fr_lilac', 6.0)
    bib = box(44, y + 17, 50, b + 27) | box(45, y + 13, 45, y + 17) | box(49, y + 13, 49, y + 17)
    T.put(bib | box(43, y + 21, 51, b + 27), name, 4.8)
    T.put(box(43, y + 21, 43, b + 27), name, 5.8)
    # the hand with the coin, held out behind
    c = {'laugh': ((50, y + 15), (55, y + 15), (56, y + 10)), 'coin': ((50, y + 15), (54, y + 18), (57, y + 14))}.get(at, ((50, y + 15), (54, y + 18), (58, y + 15)))
    limb(T, 'child', *c, r=1.9)
    (ex, ey), (hx, hy) = c[1], c[2]
    d = np.hypot(hx - ex, hy - ey)
    gx, gy = hx + (hx - ex) / d * 2.4, hy + (hy - ey) / d * 2.4 - 2
    T.sprite(['.YY.', 'YYyy', 'Yyyy', '.yo.'], round(gx) - 1, round(gy) + 1, dict(o=('fr_mimosa', 3.4), y=('fr_mimosa', 5.6), Y=('fr_mimosa', 7.6)))
    child_head(T, 41 + (1 if at in ('up', 'flip') else 0), y + 1, at)


def gran(T, art, p):
    b = PLAN[art]['B'] + 3
    at = GRAN_AT[p]
    # chair
    T.put(box(0, b + 9, 1, b + 30), 'fr_timber', 5.0)
    on = poly([(3, b + 12), (10, b + 12), (13, b + 14), (13, b + 26), (1, b + 26), (1, b + 14)])
    T.put(on, 'fr_rosecloth', 4.8)
    T.lift(on & ~shifted(on, 0, 1), 0.7)
    # the far arm with the plate
    py = b + 14
    limb(T, 'gran', (10, b + 15), (12, b + 20), (14, b + 17), r=1.9)
    T.put(box(12, py, 22, py), 'fr_enamel', 8.4)
    T.put(box(14, py + 1, 20, py + 1), 'fr_enamel', 4.6)
    food = {'laid': 'flat', 'taste': 'torn', 'chew': 'torn' if p < 20 else None, 'nod': 'torn', 'glad': 'torn'}.get(at)
    if food:
        crepe(T, food, 17, py - 2)
    kind = {'up': 'up', 'front': 'front', 'peek': 'front'}.get(at, 'side')
    rows = [list(r) for r in GRAN[kind]]
    if at == 'peek':
        rows[5][3] = rows[5][7] = 's'
        rows[4][3] = rows[4][7] = 'e'
    if at in ('chew', 'nod'):
        rows[5][8] = rows[5][7] = 'd'
    if at in ('glad',):
        rows[8][8], rows[7][8] = 'm', 'S'
    dy = 1 if at == 'nod' else 0
    T.sprite([''.join(r) for r in rows], 2, b + 11 + dy, INK['gran'])
    # what is on the head
    if p == 6:
        crepe(T, 'hit', 7, b - 1)
    elif 7 <= p <= 13:
        crepe(T, 'hat', 7, b + 1)
    # the near arm
    s = (5, b + 15)
    if at == 'pinch':
        limb(T, 'gran', s, (13, b + 14), (14, b + 6.5))
    elif at == 'lift':
        limb(T, 'gran', s, (13, b + 13), (16, b + 3))
        crepe(T, 'hang', 19, b + 6)
    elif at == 'lower':
        limb(T, 'gran', s, (11, b + 16), (15, b + 7))
        crepe(T, 'hang', 18, b + 9)
    elif at == 'taste':
        limb(T, 'gran', s, (11, b + 18), (13, b + 12))
        crepe(T, 'bit', 14, b + 9)
    elif at in ('eat1', 'eat2', 'eat3'):
        limb(T, 'gran', s, (11, b + 18), ({'eat1': 15, 'eat2': 14, 'eat3': 13}[at], b + 13))
        crepe(T, {'eat1': 'fold', 'eat2': 'fold2', 'eat3': 'bit'}[at], {'eat1': 16, 'eat2': 15, 'eat3': 14}[at], b + 8)
    elif at in ('ladle', 'pour', 'back'):
        hx, hy = {'ladle': (16, b + 9), 'pour': (19, b + 8), 'back': (16, b + 11)}[at]
        limb(T, 'gran', s, (10, b + 17), (hx, hy))
        tx, ty = {'ladle': (22, b + 14), 'pour': (26, b + 11), 'back': (21, b + 16)}[at]
        for t in np.linspace(0, 1, 12):
            T.dot(hx + 3 + (tx - hx - 3) * t, hy + (ty - hy) * t, 'fr_steel', 7.0)
        T.put(box(tx - 1, ty, tx + 1, ty + 1), 'fr_steel', 6.0)
        T.put(box(tx - 1, ty, tx + 1, ty), 'fr_enamel', 9.0)
        if at == 'pour':
            T.put(box(tx + 1, ty + 1, tx + 1, b + 15), 'fr_enamel', 8.6)
    else:
        limb(T, 'gran', s, (5, b + 22), (9, b + 27))


def table(T, art):
    b = PLAN[art]['B']
    T.put(box(0, b + 28, 19, 63), 'fr_kitchenwall', 0.8)
    T.put(box(5, b + 30, 15, 63), 'fr_denim', whole(2.6 + 0.8 * (XX < 8), 2))
    T.put(box(0, b + 31, 20, b + 33), 'fr_timber', 4.6)
    T.put(box(17, b + 34, 19, 63), 'fr_timber', whole(4.6 - 0.8 * (XX > 18), 2))
    T.put(box(0, b + 28, 21, b + 29), 'fr_timber', 6.8)
    T.put(box(0, b + 30, 20, b + 30), 'fr_timber', 2.6)
    # the stack
    T.put(box(0, b + 27, 13, b + 27), 'fr_enamel', 8.0)
    for k, (x0, x1) in enumerate(((1, 12), (2, 12), (1, 11), (2, 12))):
        T.put(box(x0, b + 26 - k, x1, b + 26 - k), 'fr_crepe', whole((6.4 if k % 2 else 4.4) - 1.0 * (_hash(XX, 1.0 * k, 3) > 0.8), 2))
    # the crock of batter
    T.put(box(15, b + 23, 20, b + 27), 'fr_slate', whole(5.0 - 0.6 * (XX - 15) / 2.5, 2))
    T.put(box(14, b + 22, 21, b + 22), 'fr_enamel', 8.0)


def scene(p, art):
    p %= BEATS
    b = PLAN[art]['B']
    T = Tones()
    room(T, art)
    if art:
        shelf(T)
    lamp(T, art)
    window(T, art, p)
    cat(T, art, p)
    cooker(T, art)
    dy = {'dip': 1, 'flip': -2}.get(CHILD_AT[p], 0)
    pan(T, art, 0, dy, FILL.get(p))
    child(T, art, p)
    gran(T, art, p)
    table(T, art)
    if p in FLY[art]:
        k, x, y = FLY[art][p]
        crepe(T, k, x, b + y)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crepe day')


if __name__ == '__main__':
    skies = {'kitchen wall': [(y, pk.shade('fr_kitchenwall', s)) for y, s in ((4, 4.8), (25, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
