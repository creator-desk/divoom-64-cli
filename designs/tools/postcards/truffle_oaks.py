"""truffle-oaks: a small curly dog digs up a black truffle in a frosty Provence oak grove and will not give it away for one biscuit; France, for 6 February 2028, on a 64x64 LED panel.

The picture. A clear, very cold morning. The sun has just risen at the left, outside the picture: it lays gold strips over the stony ground, and between them the long shadows of the oaks stay blue with frost. Rows of small bare oaks, a few brown leaves still on, run back to a long blue ridge under a straw-coloured band of sky.
In front an apricot dog with a cream muzzle works at a hole, and its owner kneels on the other side with a willow basket.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dog digs, earth flies out behind, it looks up with earth on its nose, digs on and comes up with a truffle. The owner holds out a hand. The dog looks at the empty hand, sits down, lays the truffle at its feet, puts a paw on it and looks the other way.
A biscuit comes out of a pocket and lies on the palm. The dog glances round, looks at the biscuit, then up into the owner's face, and the paw stays where it is. A second biscuit is laid on the first, and now they trade at the same moment: the muzzle goes to one hand while the other takes the truffle.
The truffle goes into the basket, the earth goes back into the hole, and the owner smells the fingers that held it, eyes shut.

How the loop closes. The hole is filled in again in view, as truffle hunters do. While the owner's eyes are still shut the dog sniffs at the loose earth and opens the same place again: truffles often lie near one another. The hole is as deep at the last pose as at the first, the biscuits come from the pocket, the truffles go to the bottom of a deep basket.
The crumbs of earth behind the dog lie there all the time.

The face. The eye is lower than in the art, 1.25 m instead of 1.95 m, so the horizon lies on row 37 and the ridge under row 28; nothing changes at x 10-54 above row 28, and the clock and date have plain cold blue sky and the light text pair. The near oaks stand in the side columns. Dog, owner and tale are the same in both versions.

Facts, from written sources (the tourist board of the Drôme Provençale and growers' and hunters' pages on truffle hunting; growers' pages on planting; kennel club standards of a curly water dog now used for truffles; the Calanques national park on the downy oak). A trained dog marks the place by scratching and gets a small reward at once, biscuit, ham or cheese;
the hole is filled again so that the threads of the fungus do not dry out. Trees stand 4 to 7 m apart in rows. The downy oak keeps dead leaves through the winter. The dogs are 41 to 48 cm at the shoulder, with ring-shaped curls. A black truffle is mostly 2 to 10 cm across, black, with flat-sided warts, and is dug from November to March.

Sizes. The kneeling owner is 29 px, about 1.25 m at 23 px to the metre, the head drawn large. The dog is 10 to 11 px at the shoulder, so 0.45 m on the same scale. The near oak in the art is 8.5 px to the metre and 39 rows, 4.6 m, its top outside the picture; the right-hand one 28 rows at 6.4, 4.4 m.

Where it departs from them. The truffle is 4 px, which would be 17 cm: at true size it would be a single pixel. In life the dog scratches and a person lifts the truffle out with a small tool; here the dog brings it up itself. The bargain is a tale. The nearest oaks are drawn a little smaller than full-grown ones so that their crowns can be seen.

New here: fr_frostsky, fr_coldridge, fr_frostearth, fr_frostshade, fr_curl, fr_oakleaf, fr_truffle and fr_wicker; `OAKS` with `grove`, `soil` (frost, earth and strips of low sun between the shadows of the trees), `far`, `dog` with `BODY` and `HEAD`, `truffle`, `owner` with `arm`, `basket`, `pit`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'truffle-oaks'
FRAMES, SPEED = 48, 200
META = {"title": "The Truffle Dog", "category": "nature",
        "description": "A frosty morning in a Provence oak grove: a curly dog digs up a black truffle, puts a paw on it and looks the other way until the price is right. "
                       "#dog #truffle #pixelart"}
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
    'fr_frostsky': pk.make_ramp(['#24406C', '#3A5E90', '#5E84AE', '#A2B4B8', '#E8CE98', '#FFEAB4']),
    'fr_coldridge': pk.make_ramp(['#22305A', '#35497A', '#4F6A9C', '#7793BC', '#ABC0D4', '#E4E6DC']),
    'fr_frostearth': pk.make_ramp(['#3E2C38', '#6A4C44', '#9A7858', '#C8AC80', '#E8D8B0', '#FFF6DC']),
    'fr_frostshade': pk.make_ramp(['#2E3452', '#4A5474', '#6E7EA0', '#9AAEC6', '#C6D4E0', '#EEF2EE']),
    'fr_curl': pk.make_ramp(['#34161E', '#74381F', '#B4682E', '#DE9A4C', '#F6CC88', '#FFF4DA']),
    'fr_oakleaf': pk.make_ramp(['#3A1E1E', '#6A3A24', '#98582C', '#C48044', '#E2B27C', '#F8E4C0']),
    'fr_wicker': pk.make_ramp(['#38201A', '#6A4024', '#9A6834', '#C6924C', '#E6C07A', '#FAE8B6']),
    'fr_truffle': pk.make_ramp(['#0C080E', '#1E161C', '#3A2C30', '#665450', '#A08C7E', '#DCCCB8']),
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
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_frostsky', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night',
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

# hor: the row of the eye's horizon; eye: its height in metres; the figures' ground is row `foot`; vx: the column the rows of trees run to
PLAN = {
    True: dict(hor=22, eye=1.95, foot=61, vx=24, sky=[(0, 1.4), (5, 2.8), (9, 5.0), (12, 7.2), (16, 9.0)], ridge=[(0, 14), (8, 12.6), (18, 11.4), (27, 11.8), (38, 13.4), (50, 14.8), (63, 15.6)]),
    False: dict(hor=37, eye=1.25, foot=62, vx=24, sky=[(0, 0.4), (12, 1.3), (24, 2.2), (26, 3.4), (28, 6.0), (30, 8.4)], ridge=[(0, 31), (8, 29.6), (18, 28.8), (27, 29.1), (38, 30.4), (50, 31.6), (63, 32.4)]),
}
FOCAL = 60.0
SUN = (0.86, -0.51)                                                         # the way the shadows run over the ground: right, and toward us


def ground(art):
    """Pixels a metre, metres to the right and metres away for every pixel of the ground."""
    P = PLAN[art]
    s = np.maximum((YY + 0.5 - P['hor']) / P['eye'], 1e-3)
    return s, (XX + 0.5 - P['vx']) / s, FOCAL / s


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def oval(cx, cy, a, b):
    return ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 <= 1


# ---- the grove: hand-drawn oaks. t the trunk's sunny side, T its shade, b bough, u twig, o and O leaves that stayed on

OAKS = {
    'big': ['u..b...b...u...b...u......',
            '...b...bb.u...bb..u...u...',
            '.u..b...b.b...b...b..u....',
            '..u.bb..bb..u.b..bb..bu...',
            '...b.b...b..bbb..b..b.....',
            'u...bb.u.b..b.b.bb.b...u..',
            '.b...b..bb.bb..bb.bb..bo..',
            '.bb.u.b..b.b..u.b.b..b.oO.',
            '..b.b.bb.bb..b..bb..bb..o.',
            'u..bb..b..b.bb.bb..b......',
            '.u.b.b.tb.bb.b.b..bb..u...',
            '..bb.b.tb..b.bbb.bb..b....',
            'o..b.bb.tb.b.b..bb..b..o..',
            'Oo..b.b.tb..tb.bb..b..u...',
            '.u.bbb.b.tb.tb.b..bb......',
            '..b..bbb.tb.tbb..b...o....',
            'uu.b...bb.tbtb..bb..Oo..o.',
            '..b.bb..bbttTb.b...u......',
            '.....bbb.btTTbbb..b.......',
            '.uubb..bb.ttTTb.bb........',
            '..b......bttTTbb...u......',
            'u.........ttTT...o........',
            '..o.......ttTT............',
            '..........ttTT............',
            '...........tTTT...........',
            '...........ttTT...........',
            '...........ttTT...........',
            '..........ttTTT...........',
            '..........ttTT............',
            '..........tTTT............',
            '..........tTTT............',
            '..........tTTT............',
            '..........ttTTT...........',
            '..........ttTTT...........',
            '..........ttTTT...........',
            '..........ttTTT...........',
            '.........tttTTT...........',
            '.........tttTTTT..........',
            '........tttTTTTTT.........'],
    'tall': ['.......u....u.....',
            '...u...b...u...u..',
            '....b..b..b...u...',
            '.u..b..bb.b.u.b...',
            '..b..b..b.b..b...u',
            '..bb.b.b..bb.b..u.',
            'u..b.bb.b..b.bb.b.',
            '.u..b.b.b.bb..b.b.',
            '..b.bb.b.b.b.b.bb.',
            '...bb.bb.tb.bb.b..',
            '.b..b..b.tb.b..b.u',
            '..bb.b..btb.b.bb..',
            'u...bbb.tb.bb.b...',
            '.o....bbtTbb.b..oo',
            'oO.b...btT..bb...O',
            '....bbb.tTbbb.....',
            '.uu...bttTb...u...',
            '...b...ttT.b......',
            '.......ttT.....o..',
            '........tT........',
            '........tT........',
            '........tTT.......',
            '........tTT.......',
            '.......ttT........',
            '.......ttT........',
            '.......ttT........',
            '.......ttTT.......',
            '......tttTT.......'],
    'mid': ['....u...u....',
            '.u..b..u...u.',
            '..b.b..b..u..',
            '..b..b.b.b.u.',
            'u..b.b.b.b...',
            '.b.bb.bb.b.u.',
            '..b.b.b.b.b..',
            'o.bb.tb.bb..u',
            'O...btb.b.oo.',
            '.ub..tbbb....',
            '...bbtTb..b..',
            '.u...tTbbb...',
            '.....tT......',
            '.....tT......',
            '....ttT......',
            '....tT.......',
            '....tT.......',
            '...ttTT......'],
    'low': ['...u...u..',
            '.u.b..b...',
            '..b.b.b.u.',
            'u.b.b.bb..',
            '.b.tb.b.o.',
            '..bb.tb.bO',
            'o..btb.b..',
            '.bb.tTbb..',
            '....tT..u.',
            '....tT....',
            '....tT....',
            '...ttT....'],
    'far': ['..u.u..', 'u..b..u', '.ub.bu.', 'o.tb..o', '..tt.u.', '...t...', '...t...'],
    'far2': ['.u..u.', '...b.u', 'u.bb..', '.bttb.', 'o..t.u', '...t..'],
    'left': ['..u.......',
            '...b..u...',
            'u..b..b...',
            '.b..b.b.u.',
            '.b..bb..b.',
            '..b..b.b..',
            '..bb.b.b.u',
            'u..b.bb.o.',
            '.b.bb.b.b.',
            '..b.tb.b..',
            '..bbtb.b.u',
            'b..btb.bb.',
            '.bb.tbb.b.',
            '...btb..bo',
            'bb.ttTb...',
            '..b.tT.b..',
            '..bbtTbb..',
            'b...ttT..u',
            '.bbbttT...',
            '.o..ttT...',
            '.....tT...',
            '.....tT...',
            '.....tTT..',
            '....ttTT..',
            '....ttTT..',
            '....ttTT..',
            '....tTT...',
            '....tTT...',
            '....tTT...',
            '....tTT...',
            '....tTTT..',
            '....tTTT..',
            '....ttTT..',
            '....ttTT..',
            '...ttTTT..',
            '...ttTTTT.',
            '..tttTTTT.'],
    'right': ['.....u...',
            '..u..b..u',
            '...b.b.b.',
            '...b..bb.',
            '.u..b.b..',
            '..b.b.b.o',
            '..bb.b.b.',
            'u..b.bbb.',
            '.b.bb.b..',
            '..b.b.b.b',
            '..bb.tb.b',
            '...bbtbb.',
            '.O..btb..',
            '.obb.tT.b',
            '...bbtTb.',
            '.u...tTb.',
            '..bbbtT..',
            '.....tT..',
            '.....tTT.',
            '.....tT..',
            '....ttT..',
            '....ttT..',
            '....tT...',
            '....tT...',
            '....tT...',
            '....tTT..',
            '....tTT..',
            '....tTT..',
            '...ttTT..',
            '...ttTTT.'],
}
# drawing, column of its left edge, row of its foot, mirrored; the far ones first
TREES = {
    True: [('far', 10, 24, 0), ('far2', 17, 24, 0), ('far', 24, 24, 1), ('far2', 32, 24, 1), ('far', 38, 24, 0), ('far2', 46, 24, 0), ('low', 26, 26, 0), ('low', 40, 27, 1), ('mid', 16, 30, 1), ('tall', 48, 34, 0), ('big', -7, 38, 0)],
    False: [('far', 11, 39, 0), ('far2', 19, 39, 0), ('far', 26, 39, 1), ('far2', 34, 39, 1), ('far', 41, 39, 0), ('far2', 49, 39, 0), ('right', 55, 45, 0), ('left', -1, 48, 0)],
}
WOOD = dict(t=('fr_oakbark', 7.0), T=('fr_oakbark', 2.6), b=('fr_oakbark', 5.6), u=('fr_oakbark', 7.2), o=('fr_oakleaf', 5.6), O=('fr_oakleaf', 3.4))
HAZE = dict(t=('fr_oakbark', 4.0), T=('fr_oakbark', 3.0), b=('fr_oakbark', 4.0), u=('fr_oakbark', 4.8), o=('fr_oakleaf', 4.4), O=('fr_oakleaf', 3.4))


def trunk(name, x, foot, flip):
    """Where the tree stands: the middle of its foot."""
    row = OAKS[name][-1]
    row = row[::-1] if flip else row
    c = [i for i, a in enumerate(row) if a in 'tT']
    return x + (c[0] + c[-1]) / 2, foot, len(c)


def grove(T, art):
    swap = str.maketrans('tT', 'Tt')
    for name, x, foot, flip in TREES[art]:
        ink, rows = HAZE if name.startswith('far') else WOOD, OAKS[name]
        if flip:
            rows = [r[::-1].translate(swap) if 'tT' in r or 'Tt' in r or r.count('T') else r[::-1] for r in rows]     # the sun stays at the left
        for j, r in enumerate(rows):
            y = foot - len(rows) + 1 + j
            up = 1 - j / len(rows)                                          # boughs are dark and thick below, paler with frost toward the tips
            for i, ch in enumerate(r):
                if ch in ink:
                    ramp, step = ink[ch]
                    T.dot(x + i, y, ramp, step + (2.2 * up - 1.4 if ch == 'b' and ink is WOOD else 0))


def far(T, art):
    P = PLAN[art]
    T.put(YY >= 0, 'fr_frostsky', whole(sky_steps(P['sky'], YY), 4))
    top = curve(P['ridge'], XX) + 1.0 * (vn(XX / 5.0, 0 * XX, 1.0, 5) - .5)
    d = YY - top
    rib = vn(XX / 3.4 + YY * .35, YY * .1, 1.0, 9) - .5
    T.put(d >= 0, 'fr_coldridge', whole(4.4 + 1.6 * rib + np.interp(d, [0, 1.5, 8], [1.6, .2, 1.8]), 2))
    e = P['hor'] - 1.0 - 1.4 * vn(XX / 2.6, 0 * XX, 1.0, 3)                 # the far edge of the grove: a low broken line of scrub
    T.put(YY >= e, 'fr_coldridge', whole(2.4 + .8 * vn(XX / 2.0, YY, 1.0, 4), 2))


def soil(T, art):
    """Stony ground: dark earth shows between small clods and tufts, each with frost along its upper side; gold where the low sun comes in, blue where the oaks' long shadows lie."""
    P = PLAN[art]
    s, X, Z = ground(art)
    on = YY >= P['hor']
    d = np.maximum(YY - P['hor'], 0)
    big = vn(XX / 9.0, d / 3.6, 1.0, 8) - .5
    fine = lambda up: .82 * vn(XX / np.interp(d, [0, 40], [1.7, 3.0]), np.maximum(d - up, 0) ** .8 * 1.15, 1.0, 22) + .18 * _hash(XX, d - up, 23)
    n = fine(0)
    edge = np.clip((n - fine(1)) * 6, -1.8, 2.6)
    bare = n < np.interp(XX, [0, 40], [.31, .35])
    q = X * -SUN[1] + Z * SUN[0]                                            # metres across the shadows
    wave = .5 * (vn(X * 1.4, Z * 1.4, 1.0, 31) - .5)
    sunny = np.zeros((N, N), bool)
    for a, b in LIGHT[art]:
        sunny |= (q > a + wave) & (q < b + wave)
    for name, x, foot, flip in TREES[art]:                                  # one long shadow from each trunk
        cx, y, wide = trunk(name, x, foot, flip)
        k = (y + .5 - P['hor']) / P['eye']
        Xt, Zt = (cx + .5 - P['vx']) / k, FOCAL / k
        t = (X - Xt) * SUN[0] + (Z - Zt) * SUN[1]
        off = (X - Xt) * -SUN[1] + (Z - Zt) * SUN[0]
        sunny &= ~((t > -.2) & (np.abs(off) < (wide + 1.0) / 2 / k + .05 * np.maximum(t, 0)))
    quiet = oval(34, P['foot'] - 21, 8, 7.5) | oval(20.5, P['foot'] - 3, 5.5, 6) | oval(25.5, P['foot'] - 13, 6, 4.5)                                 # plain blue frost in front of the face, under the find and behind the open hand
    ragged = oval(34 + 5 * (vn(YY / 2.0, XX * 0, 1.0, 33) - .5), P['foot'] - 21, 8, 7) | oval(20.5 + 6 * (vn(YY / 1.6, XX * 0, 1.0, 34) - .5), P['foot'] - 3, 5, 6) | oval(25.5, P['foot'] - 13, 6, 4.5)
    sunny = tidy(sunny & on & ~ragged) & on
    bare &= ~quiet
    edge = np.where(quiet, .7 * edge, edge)
    T.put(on, 'fr_frostshade', whole(np.clip(5.2 + 1.6 * big + edge, 3.4, 8.4), 2))
    T.put(on & bare, 'fr_frostearth', whole(np.clip(1.2 + 3.4 * n, 1.0, 2.6), 2))
    calm = np.interp(d, [2, 20], [1, 0])                                     # far off everything draws together
    T.put(sunny, 'fr_frostearth', whole(np.clip(7.0 + 1.4 * big + (.8 - .4 * calm) * edge, 5.4, 9.0), 2))
    T.put(sunny & bare, 'fr_frostearth', whole(np.clip(2.6 + 5 * n, 3.0, 4.2) + 1.6 * calm, 2))
    for x, y, w, tall in STONES[art]:
        if tall:
            T.put(box(x, y - 1, x + w - 2, y - 1), 'fr_frostshade', 9.4)
        T.put(box(x - (tall > 0), y, x + w - 1, y), 'fr_frostshade', whole(8.0 - 2.0 * (XX > x + w - 2), 2))
        T.put(box(x - (tall > 0), y + 1, x + w, y + 1), 'fr_frostearth', 1.0)


STONES = {True: [(3, 47, 3, 1), (13, 41, 2, 1), (60, 41, 3, 1), (33, 63, 3, 0)], False: [(2, 52, 3, 1), (13, 47, 2, 1), (60, 50, 3, 1), (33, 63, 3, 0)]}
# the light between the shadows, in metres across them
LIGHT = {True: [(2.5, 3.2), (4.6, 6.2), (7.4, 11), (12.6, 40)], False: [(2.5, 3.2), (4.6, 6.2), (7.4, 11), (12.6, 60)]}


# ---- the dog, drawn looking right: a small curly dog, apricot, its muzzle and paws cream. h a curl in the sun, l light, m coat, d fold, e ear, E its edge, c cream, C cream in shade, k eye, n nose, s earth on the nose, r collar

COAT = dict(h=('fr_curl', 8.0), l=('fr_curl', 6.6), m=('fr_curl', 5.2), d=('fr_curl', 3.6), D=('fr_curl', 2.6), e=('fr_curl', 3.0), E=('fr_curl', 4.4), c=('fr_curl', 9.6), C=('fr_curl', 7.6), k=('fr_truffle', 0.0), n=('fr_truffle', 1.0), s=('fr_frostearth', 1.6),
            r=('fr_cloth_teal', 4.4), z=('fr_curl', 2.0))
BODY = {
    'dig0': ['...hh..............',
             '..hll..............',
             '...lm..............',
             '...lmhlh...........',
             '..hlllmllhl........',
             '..lmmllmmllhl......',
             '..mmmmmmmmmmlr.....',
             '..mmmdmmmmmmmr.....',
             '..mmmmdmmmmmd......',
             '..mmmdd.dmmmmm.....',
             '..dmm.....ddmmm....',
             '..mm.........dmC...',
             '.mm...........cc...',
             '.ccc...............'],
    'dig1': ['.hh................',
             '.llh...............',
             '..llm..............',
             '...lmhlh...........',
             '..hlllmllhl........',
             '..lmmllmmllhl......',
             '..mmmmmmmmmmlr.....',
             '..mmmdmmmmmmmr.....',
             '..mmmmdmmmmmmm.....',
             '..mmmdd.dmmmmmmm...',
             '..dmm.....dd..mmC..',
             '..mm...........cc..',
             '.mm................',
             '.ccc...............'],
    'stand': ['.hh................',
              'hll................',
              '.lm................',
              '.lmhlhl.hlhr.......',
              '.hllmllhllmr.......',
              '.lmmllmmllmr.......',
              '.mmmmmmmmmmm.......',
              '.mmmdmmmmmmm.......',
              '.mmmmddmmmmd.......',
              '.mmmd...dmmm.......',
              '.dmm....ddmm.......',
              '..mm.....dmm.......',
              '..dm.....dmm.......',
              '..ccc....Cccc......'],
    'sit': ['.....hlr...........',
            '....hllr...........',
            '...hllmmr..........',
            '...lmmlmm..........',
            '..hlmmmmmm.........',
            '..lmmdmmmm.........',
            '.hlmmmmmmmm........',
            '.lmmmmdmdmm........',
            '.mmmmmmddmm........',
            '.mdmmmmd.mm........',
            '.mmdmmmd.dm........',
            '.dmmmmmCC.Ccc......'],
    'paw': ['.....hlr...........',
            '....hllr...........',
            '...hllmmr..........',
            '...lmmlmm..........',
            '..hlmmmmmm.........',
            '..lmmdmmmm.........',
            '.hlmmmmmmmml.......',
            '.lmmmmdmdmmmmC.....',
            '.mmmmmmddmmd.ccc...',
            '.mdmmmmd.dm........',
            '.mmdmmmd.dm........',
            '.dmmmmmCC.Cc.......'],
    'pawup': ['.....hlr...........',
              '....hllr...........',
              '...hllmmr..........',
              '...lmmlmm..........',
              '..hlmmmmmm...cc....',
              '..lmmdmmmmmllcC....',
              '.hlmmmmmmmmmm......',
              '.lmmmmdmdmmd.......',
              '.mmmmmmddmm........',
              '.mdmmmmd.dm........',
              '.mmdmmmd.dm........',
              '.dmmmmmCC.Cc.......'],
}
HEAD = {
    'level': ['...hlh....',
              '..hlllh...',
              '.lhlmmll..',
              '.eElmkmc..',
              '.eEmmmccnn',
              '.eeEmcccc.',
              '.eee.CCC..',
              '..e.......'],
    'hold': ['...hlh....',
             '..hlllh...',
             '.lhlmmll..',
             '.eElmkmc..',
             '.eEmmmccnn',
             '.eeEmmcccc',
             '.eee.CC...',
             '..e.......'],
    'up': ['......cnn.',
           '..hlhkccn.',
           '.hllmmccc.',
           '.lmlmmcC..',
           'eElmmmC...',
           'eeEmmm....',
           '.eeem.....',
           '..e.......'],
    'low': ['..hlh.....',
            '.hlllhl...',
            '.eElmmml..',
            '.eeEmkmcc.',
            '.eeEmmcccc',
            '..ee.CCcnn',
            '..e....C..'],
    'us': ['..hlhlh..',
           '.hlllllh.',
           'eElmmmlEe',
           'eEkmcmkEe',
           'eEmcccmEe',
           'ee.cnncee',
           '.e.CCCCe.'],
}


def dog(T, x, foot, body, head, hx, hy, more={}):
    """The dog: its first column, the row of its paws, a body, a head and where the head's first column and last row lie against them. more: extra dots by (column, row up): letter."""
    rows = [''.join('l' if ch == 'm' and _hash(i, j, 5) > .76 and j < 8 else 'd' if ch == 'm' and _hash(i, j, 5) < .14 else ch for i, ch in enumerate(r)) for j, r in enumerate(BODY[body])]      # curls
    T.sprite(rows, x, foot, COAT)
    flip = head.startswith('-')
    h = HEAD[head.lstrip('-')]
    T.sprite(h, x + hx, foot - hy, COAT, flip=flip)
    for (a, b), c in more.items():
        T.dot(x + a, foot - b, *COAT[c])


def truffle(T, x, y):
    """A black truffle, warty, four wide and three high; (x, y) its lower left corner."""
    for j, row in enumerate(('.Ww.', 'Wkkw', 'kwkk')):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, y - 2 + j, 'fr_truffle', dict(W=6.0, w=4.0, k=1.6)[ch])


# ---- the owner, kneeling, drawn looking left: heads are drawn looking right and mirrored

FACE = {
    'side': ['...hhh.hhh...',
             '..hhhhhhhHhh.',
             '.hhHhhhHhhhh.',
             '.bbbbBBBBbb..',
             '.bbbBBBBBBs..',
             'hHhbbSsssss..',
             'hhhhSSsssel..',
             'hhHhhSsssssn.',
             'HhhhhSsssss..',
             'hhhHhSssssm..',
             '.hhhhSsssss..',
             '..hhSssss....'],
    'down': ['.............',
             '...hhh.hhh...',
             '..hhhhhhhHhh.',
             '.hhHhhhHhhhh.',
             '.bbbbBBBBbb..',
             '.bbbBBBBBBs..',
             'hHhbbSsssss..',
             'hhhhSSsssel..',
             'hhHhhSsssssn.',
             'hhhhhSssssm..',
             'hhhhhSsssss..',
             '.hhhSssss....'],
    'shut': ['...hhh.hhh...',
             '..hhhhhhhHhh.',
             '.hhHhhhHhhhh.',
             '.bbbbBBBBbb..',
             '.bbbBBBBBBs..',
             'hHhbbSsssss..',
             'hhhhSSssdds..',
             'hhHhhSsssssn.',
             'HhhhhSsssss..',
             'hhhHhSssssm..',
             '.hhhhSsssss..',
             '..hhSssss....'],
}
FACE_INK = dict(b=('fr_cloth_plum', 5.0), B=('fr_cloth_plum', 6.4), h=('fr_hair', 1.6), H=('fr_hair', 4.0), s=('fr_skin', 5.6), S=('fr_skin', 4.6), l=('fr_skin', 6.4), n=('fr_skin', 6.0), e=('fr_hair', 0.0), d=('fr_skin', 2.4), m=('fr_skin', 4.0))
SLEEVE, VEST, CORD = 'fr_cloth_red', 'fr_denim', 'fr_timber'


def arm(T, a, e, h, s, hand='flat', skin=5.6):
    """An arm: shoulder, elbow, wrist; a dark blue cuff and a hand. hand: flat (palm up, reaching left), hold (fingers down), rest."""
    T.put(thick(a, e, 2.3, 2.0), SLEEVE, s - .6)
    T.put(thick(e, h, 2.0, 1.5), SLEEVE, s + .2)
    T.put(thick((a[0] + 1, a[1] + 1.6), (e[0] + .6, e[1] + 1.4), .5, .5), SLEEVE, s - 1.4)
    x, y = int(round(h[0])), int(round(h[1]))
    if hand == 'flat':
        T.put(box(x - 1, y - 1, x, y + 1), VEST, 3.0)
        T.put(box(x - 5, y, x - 2, y), 'fr_skin', skin)
        T.put(box(x - 4, y + 1, x - 2, y + 1), 'fr_skin', skin - 1.2)
        T.dot(x - 3, y - 1, 'fr_skin', skin + .4)
    elif hand == 'knee':                                                    # laid over the knee
        T.put(box(x - 1, y - 1, x, y + 1), VEST, 3.0)
        T.put(box(x - 4, y - 1, x - 2, y), 'fr_skin', skin)
        T.put(box(x - 4, y + 1, x - 3, y + 1), 'fr_skin', skin - 1.0)
    elif hand == 'reach':                                                   # fingers closed over something in front
        T.put(box(x - 1, y - 1, x + 1, y + 1), VEST, 3.0)
        T.put(box(x - 4, y - 1, x - 2, y + 1) & ~box(x - 4, y - 1, x - 4, y - 1), 'fr_skin', whole(skin - .8 * (YY > y), 2))
        T.dot(x - 5, y, 'fr_skin', skin)
    elif hand == 'hold':
        T.put(box(x - 1, y - 1, x + 1, y), VEST, 3.0)
        T.put(box(x - 2, y + 1, x + 1, y + 2), 'fr_skin', skin)
        T.dot(x - 3, y + 1, 'fr_skin', skin + .4)
        T.put(box(x - 2, y + 3, x - 1, y + 3), 'fr_skin', skin - 1.0)
    elif hand == 'up':
        T.put(box(x - 1, y - 1, x + 1, y), VEST, 3.0)
        T.put(box(x - 1, y - 4, x + 1, y - 2), 'fr_skin', whole(skin - .8 * (XX > x), 2))
        T.dot(x - 2, y - 3, 'fr_skin', skin + .4)


def biscuit(T, x, y):
    T.put(box(x, y - 1, x + 1, y), 'fr_wicker', whole(8.0 - 1.6 * (YY == y), 2))


def basket(T, x, foot, hoop=True):
    """A willow basket: slanting sides, a woven wall, a rim, a hoop."""
    for j in range(8):
        a, b = x + (j > 4), x + 9 - (j > 4)
        y = foot - 7 + j
        T.put(box(a, y, b, y), 'fr_wicker', whole(np.where(((XX - x + 2 * (j % 2)) % 4) < 1, 3.8, 6.0 - .8 * (j % 2)) - .8 * (XX > x + 6), 2))
    T.put(box(x, foot - 7, x + 9, foot - 7), 'fr_wicker', 8.0)
    T.put(box(x + 1, foot, x + 8, foot), 'fr_wicker', 2.4)
    if not hoop:
        return
    T.put(box(x + 1, foot - 8, x + 8, foot - 8), 'fr_wicker', 1.4)
    for dx, up in ((1, 9), (1, 10), (1, 11), (2, 12), (3, 13), (4, 13), (5, 13), (6, 13), (7, 12), (8, 11), (8, 10), (8, 9)):
        T.dot(x + dx, foot - up, 'fr_wicker', 6.6 - .2 * dx)


# ---- where they are: the dog's first column when it digs and when it sits, the hole's middle column, the first column of the owner's head
DIGS, SITS, PIT, OWNER = 7, 7, 30, 39

# ---- the story, pose by pose (32 poses). The dog: body, head, the head's column and row against the body's
DIG = [('dig0', 'low', 13, 1), ('dig1', 'low', 13, 2)]
STORY = {0: DIG[0], 1: DIG[1], 2: DIG[0], 3: DIG[1], 4: ('stand', 'level', 10, 6), 5: DIG[0], 6: DIG[1], 7: ('stand', 'hold', 10, 6), 8: ('stand', 'hold', 10, 7), 10: ('sit', 'hold', 5, 7), 11: ('sit', 'low', 7, 3),
         12: ('paw', 'level', 5, 7), 13: ('paw', '-level', 1, 7), 16: ('paw', 'us', 3, 8), 17: ('paw', 'level', 5, 7), 18: ('paw', 'up', 5, 8), 20: ('paw', 'up', 5, 8), 21: ('paw', 'level', 6, 7), 22: ('pawup', 'level', 8, 7),
         23: ('sit', 'level', 7, 7), 24: ('sit', 'up', 5, 8), 25: ('sit', 'low', 7, 5), 26: ('stand', 'low', 11, 3), 28: DIG[0], 29: DIG[1], 30: DIG[0], 31: DIG[1]}
HOLE = {0: 2, 25: 3, 26: 0, 28: 1, 30: 2}
FAR_ARM = {0: 'rest', 9: 'palm', 24: 'rest'}
NEAR_ARM = {0: 'rest', 14: 'pocket', 16: 'give', 17: 'rest', 19: 'pocket', 20: 'give', 21: 'low', 22: 'take', 23: 'lift', 24: 'basket', 25: 'sweep', 26: 'swept', 27: 'nose', 31: 'rest'}
LOOK = {0: 'down', 7: 'side', 10: 'down', 14: 'down', 17: 'side', 20: 'down', 27: 'shut', 31: 'down'}
LEAN = {0: 0, 9: 1, 21: 2, 22: 4, 23: 3, 24: 1, 25: 2, 26: 3, 27: 1, 28: 0}
BISCUITS = {0: 0, 16: 0, 17: 1, 21: 2, 23: 0}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def pit(T, foot, state):
    """The hole and the earth beside it. 0 filled in again, 1 begun, 2 deep, 3 half filled."""
    x, y = PIT, foot
    loam = whole(1.4 + 1.8 * _hash(XX, YY, 3), 2)
    if state == 0:
        T.put(box(x - 3, y, x + 3, y) | box(x - 4, y + 1, x + 3, y + 1) | box(x - 2, y + 2, x + 2, y + 2), 'fr_frostearth', loam + .6)
        return
    T.put(box(x - 3, y - 1, x + 2, y - 1) | box(x - 4, y, x + 4, y) | box(x - 5, y + 1, x + 4, y + 1) | box(x - 4, y + 2, x + 4, y + 2), 'fr_frostearth', loam)
    deep = [box(x - 1, y, x + 1, y) | box(x - 2, y + 1, x + 2, y + 1), box(x - 2, y - 1, x + 1, y - 1) | box(x - 3, y, x + 2, y) | box(x - 3, y + 1, x + 3, y + 1), box(x - 2, y, x + 1, y) | box(x - 2, y + 1, x + 2, y + 1)][state - 1]
    T.put(deep, 'fr_earth', {1: 1.0, 2: .2, 3: 1.0}[state])


CLODS = [[(5, 3, 1, 0), (3, 8, 1, 1), (0, 5, 1, 0), (0, 12, 1, 0), (4, 14, 0, 0), (6, 6, 0, 0)], [(4, 5, 1, 1), (1, 9, 1, 1), (4, 11, 1, 0), (0, 2, 1, 0), (6, 2, 0, 0), (1, 14, 0, 0)]]


def crumbs(T, foot, p):
    """Earth flung out behind; some crumbs lie there all the time."""
    for x, up, w in ((0, 0, 1), (3, 1, 0), (4, -1, 1), (1, -2, 2)):
        T.put(box(x, foot - up, x + w, foot - up), 'fr_earth', whole(1.6 + 1.4 * (XX == x), 2))
    if at_pose(STORY, p)[0].startswith('dig'):
        for x, up, w, h in CLODS[p % 2]:
            T.put(box(x, foot - up - h, x + w, foot - up), 'fr_earth', whole(1.0 + 1.6 * (YY == foot - up - h), 2))


def owner(T, foot, p):
    x, y = OWNER, foot - 28
    lean = at_pose(LEAN, p)
    far_, near = at_pose(FAR_ARM, p), at_pose(NEAR_ARM, p)
    # the far leg: its knee up in front; then the near one, its knee on the ground and the shin behind
    T.put(thick((x + 7, foot - 7), (x - 1, foot - 8), 2.2, 2.2) | thick((x - 1, foot - 8), (x - 1, foot - 2), 2.0, 1.5), CORD, 3.4)
    T.put(box(x - 4, foot - 1, x, foot) & ~box(x - 4, foot - 1, x - 4, foot - 1), 'fr_oakbark', 2.0)
    T.put(box(x + 9, foot - 5, x + 12, foot - 3), 'fr_frostshade', 2.4)       # the gap behind the knee, in shade
    T.put(thick((x + 8, foot - 7), (x + 4, foot - 2), 2.8, 2.3), CORD, whole(5.2 - .8 * (XX > x + 8), 2))
    T.put(thick((x + 4, foot - 1.5), (x + 13, foot - 1.2), 1.7, 1.4), CORD, whole(3.8 - 1.0 * (YY >= foot), 2))
    T.put(box(x + 12, foot - 3, x + 14, foot), 'fr_oakbark', 2.0)
    basket(T, 53, foot + 1)
    hip = x
    x, y = x - lean, y + (lean + 1) // 2
    sx, sy = x + 3, y + 15
    if far_ == 'palm':
        arm(T, (sx, sy), (sx - 4, sy + 4), (30, foot - 10), 3.4, 'flat', 5.2)
        for i in range(at_pose(BISCUITS, p)):
            biscuit(T, 26 + 0 * i, foot - 11 - 2 * i)
    else:
        arm(T, (sx, sy), (sx - 2, sy + 4), (hip + 1, foot - 10), 3.4, 'knee', 5.2)
    T.put(poly([(x + 2, y + 12), (x + 9, y + 12), (x + 12, y + 14), (hip + 12.5, foot - 6), (hip + 1, foot - 6), (x + .5, y + 15)]), VEST, whole(2.8 + .8 * (XX < x + 2) - .5 * (XX > x + 9), 2))
    for r in (15, 18, 21):
        T.lift(box(x - 1, y + r, hip + 13, y + r) & T.isa(VEST), -.8)
    T.sprite(FACE[at_pose(LOOK, p)], x - 1, y + 11, FACE_INK, flip=True)
    T.put(box(x + 2, y + 12, x + 8, y + 12), SLEEVE, 5.0)
    s = (x + 7.5, y + 15.5)
    if near == 'rest':
        arm(T, s, (x + 8.5, y + 19.4), (hip + 2, foot - 8), 4.6, 'knee')
    elif near == 'pocket':
        arm(T, s, (x + 12, y + 20), (hip + 8, foot - 7), 4.6, None)
    elif near == 'give':
        arm(T, s, (x + 3, y + 20), (31, foot - 14), 4.6, 'reach')
        biscuit(T, 26, foot - 13)
    elif near == 'low':
        arm(T, s, (x + 3, y + 21), (32, foot - 6), 4.6, 'reach')
    elif near == 'take':
        arm(T, s, (x + 1, y + 21), (27, foot - 2), 4.6, 'reach')
    elif near == 'lift':
        arm(T, s, (x + 3, y + 21), (35, foot - 9), 4.6, 'reach')
        truffle(T, 29, foot - 9)
    elif near == 'basket':
        arm(T, s, (x + 13, y + 17), (57, foot - 14), 4.6, 'hold')
        truffle(T, 55, foot - 7)
        basket(T, 53, foot + 1, False)
    elif near == 'sweep':
        arm(T, s, (x + 1, y + 21), (31, foot - 4), 4.6, 'reach')
    elif near == 'swept':
        arm(T, s, (x + 3, y + 21), (34, foot - 3), 4.6, 'reach')
    elif near == 'nose':
        arm(T, s, (x - .5, y + 20), (x - 1, y + 13), 4.6, 'up')


def animal(T, foot, p):
    body, head, hx, hy = at_pose(STORY, p)
    x = DIGS if body in ('dig0', 'dig1', 'stand') else SITS
    if 11 <= p <= 22:
        truffle(T, SITS + 12, foot)
    dog(T, x, foot, body, head, hx, hy)
    if x == SITS and body not in ('dig0', 'dig1', 'stand'):                  # its tail lies on the ground, or beats
        up = 17 <= p <= 24 and p % 2
        for i, (a, b, c) in enumerate([(0, 2, 'm'), (-1, 3, 'l'), (-2, 4, 'h'), (-2, 5, 'h')] if up else [(0, 1, 'm'), (-1, 1, 'l'), (-2, 1, 'l'), (-3, 2, 'h')]):
            T.dot(x + a, foot - b, *COAT[c])
            T.dot(x + a, foot - b + 1, *COAT['m'])
    if p in (4, 7, 8, 9):                                                   # earth on its nose
        T.dot(x + hx + 8, foot - hy - 4, *COAT['s'])
        T.dot(x + hx + 6, foot - hy - 5, *COAT['s'])
    if 7 <= p <= 10:
        truffle(T, x + hx + 7, foot - hy + 1)


def scene(p, art):
    p %= BEATS
    T = Tones()
    far(T, art)
    soil(T, art)
    grove(T, art)
    f = PLAN[art]['foot']
    pit(T, f, at_pose(HOLE, p))
    crumbs(T, f, p)
    animal(T, f, p)
    owner(T, f, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the truffle dog')


if __name__ == '__main__':
    skies = {'cold sunrise': [(y, pk.shade('fr_frostsky', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
