"""la-jument-storm: a stone lighthouse alone in the Atlantic, a wave climbing its weather side, and a gannet that only wants to sit down; France, on a 64x64 LED panel.

The picture. We are low over the swell, as from a boat, north of the tower and looking south. There is no land. The tower stands right of the middle: grey granite in large courses, eight-sided, with a lit face toward the west, a wider top storey on corbels, a red balcony and a red lantern whose light turns. Dark storm cloud covers the sky but for one
torn bright band low in the west, at the right. The sea is grey green, with foam in streaks down the back of the nearest swell. Gannets ride the wind, white with black wing tips, straw heads, long bills and pointed tails.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A gannet wants to rest on the water. It lets down its feet and half folds its wings, and just then the swell rises under it: it lifts again, feet paddling, and lets the broken crest pass below. The same moment a wave climbs the west side of the tower to the gallery, and the wind tears its top off and carries it
over to the lee. The water sinks, the gannet follows it down, sits, folds its wings and shuts its eyes, pleased. Then the last thin splash of that wave comes down on its head. In the art another gannet, passing, bends its head to look. It shakes itself, looks about, and lifts off, because the next swell is on its way.

How the loop closes. The gannet is in the air over the swell with its feet down, as it was, and tries again. The near swell travels one whole length a loop, the smaller one on its back two whole beats, the lamp turns once. The wave starts from flat water and ends in it. The foam streaks belong to the water and only rise and fall with it.

The light. Two beams, back to back, turn once in 9.6 seconds: a pane grows bright at the left, crosses the lantern in half a turn and goes out at the right. When the beams point across our view they show as two faint wedges in the wet air. Nothing flashes.

The face. The tower is smaller, its lantern ends under the date, and everything that moves stays under row 28, but for two far gannets in the outer nine columns. Clock and date stand on plain cloud with the light text pair. The art is composed anew, with the tower half as tall again and one gannet close above.

The place, from written sources (the Brittany heritage office's file on the lighthouse, the French state's Merimee inventory entry IA29000453, the English and French encyclopedia pages): built 1904 to 1911 on a rock south-west of Ushant; 47 m high with base and lantern, the tower itself a little over 30 m and 8.5 m wide at its foot; eight-sided, dressed granite, a top
storey that widens on corbels; balcony and lantern red; a red light, three flashes every fifteen seconds; no keeper since 1991. A campaign in the winter of 2017 to 2018 measured single waves of up to 24 m near it, about half the tower. Gannets are 0.87 to 1 m long, 1.7 to 1.8 m across the wings.

Sizes. Art: the tower is 55 rows from the ball to the swell, 1.2 px to the metre; face 37 rows, 0.8 px to the metre. It is 11 to 15 columns wide in the art and 9 to 12 on the face, half as wide again as true in the one and nearly twice in the other, so that its three faces and its courses can be seen. The gannet
is about 23 columns from tail to bill and close to us, some 24 px to the metre; the others are farther off.

Where it departs from them. The wave stands as high as the gallery: spray is known to go that high, the solid water here is drawn taller than the measured waves. The light turns slowly and steadily instead of three quick flashes. The two small windows stand one over the other and the way in is not in view. Gannets rest on the sea between flights; that one should
hop over a crest with its feet down, enjoy a seat and be drenched by a lighthouse's spray is made up. Nobody is on or in the tower.

Set here for the series: the ramps fr_rift, fr_redlamp, fr_gannet and fr_straw; `tower`, `beam`, `near_swell`, `wave`, `torn`, `churn`, and the drawings `BIRD`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'la-jument-storm'
FRAMES, SPEED = 48, 200
META = {"title": "The Lighthouse at Sea", "category": "nature",
        "description": "A stone lighthouse stands alone in the Atlantic off Ushant while a wave climbs its side, and a gannet picks the wrong moment to sit down for a rest. "
                       "#lighthouse #brittany #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'fr_rift': pk.make_ramp(['#3E4C62', '#66748A', '#9A9C94', '#CDBE92', '#EEDCA4', '#FFF4D2']),     # a torn bright band under storm cloud: slate (0), grey olive (4), straw (6), pale lemon (8-10)
    'fr_redlamp': pk.make_ramp(['#3A1024', '#7C1C2C', '#C83A30', '#F4744C', '#FFB48A', '#FFEBD2']),  # a red light behind glass: wine (0-2), red (4), coral (6), pale peach (8-10)
    'fr_gannet': pk.make_ramp(['#3A4860', '#66768E', '#98A8B8', '#C6CED2', '#E8E8E2', '#FFFCF2']),   # a gannet's white: slate shade (0-3), grey white (5-6), warm white (8-10)
    'fr_straw': pk.make_ramp(['#5C4430', '#94703E', '#C49C5A', '#E2C284', '#F2DEB0', '#FFF4DC']),    # its straw-coloured head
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
FINE = ('fr_rift', 'fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night', 'fr_bluehour',
        'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')   # quarter steps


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


# ---- the gannets, drawn looking right, into the wind

# Letters: W w s the white in light, grey, in shade; K k the black wing tips and their lighter edge; Y y the straw head and nape; e the eye with its dark skin, c a closed eye; b B the blue-grey bill and its dark lower edge; f a foot, t the pointed tail; d water on the head
# each drawing: (the column over the middle of the body, the rows)
BIRD = {
    # on the water, wings folded, the tips crossed over the tail
    'sit': (8, '''
.............yYY....
............yYYYe...
............yYYYbbbb
............wYYBB...
............WWw.....
....wWWWWWWWWWw.....
K.KkkWWWWWWWWWW.....
.KKKkwwwWWWWWWw.....
tttwwwwwwwwwww......
....ssssssssss......'''),
    'glad': (8, '''
.............yYY....
............yYYYYbb.
............yYYcbb..
............wYYY....
............WWw.....
....wWWWWWWWWWw.....
K.KkkWWWWWWWWWW.....
.KKKkwwwWWWWWWw.....
tttwwwwwwwwwww......
....ssssssssss......'''),
    # the last of the splash comes down on it: head pulled in
    'soak': (8, '''
...........ddd......
..........dddYd.....
..........dYYYe.....
..........ddYYbbb...
....wWWWWWWWWWwBBb..
K.KkkWWWWWWWWWW.....
.KKKkwwwWWWWWWw.....
tttwwwwwwwwwww......
....ssssssssss......'''),
    'shakeA': (8, '''
..d...........d.....
.....d...yYY.....d..
........yYYYY.......
......bbeYYYY..d....
.......BBwYYw.......
..KkwwWWWWWWWw......
.KKkkWWWWWWWWWW.....
K.KKkwwwWWWWWWw.....
.ttwwwwwwwwwww......
....ssssssssss......'''),
    'shakeB': (8, '''
.....d............d.
..d........yYY......
..........yYYYe..d..
......d...yYYYbbb...
..........wYYBB.....
.Kkw..wWWWWWWWw.....
KKkkwWWWWWWWWWWw....
.KKKkkwwWWWWWWw.....
.ttwwwwwwwwwww......
....ssssssssss......'''),
    # wings up, feet down
    'up': (11, '''
KK......................
KKK..............KK.....
.KKk............KKk.....
.kWWw...........kss.....
..WWWw.........sss......
..wWWWw........sss......
...WWWWw......sss..yYY..
...wWWWWw.....sss.yYYYe.
....WWWWWw...sss..yYYYbbbb
.....WWWWWWWWWWWwwYYYBB.
......wWWWWWWWWWWWWw....
.....wwWWWWWWWWWWWW.....
..ttwwwwwwwWWWWWWw......
tttwwssswwwwwwww........
.......sf..sf...........
.......ff..ff...........'''),
    'up2': (11, '''
KK......................
KKK..............KK.....
.KKk............KKk.....
.kWWw...........kss.....
..WWWw.........sss......
..wWWWw........sss......
...WWWWw......sss..yYY..
...wWWWWw.....sss.yYYYe.
....WWWWWw...sss..yYYYbbbb
.....WWWWWWWWWWWwwYYYBB.
......wWWWWWWWWWWWWw....
.....wwWWWWWWWWWWWW.....
..ttwwwwwwwWWWWWWw......
tttwwssswwwwwwww........
........s...s...........
......fff.fff...........'''),
    # wings level, half a beat on, the feet the other way
    'mid': (11, '''
...................yYY..
..................yYYYe.
KKk...............yYYYbbbb
KKKkwWWWw........wYYYBB.
.KKkWWWWWWWWWWWWWWWw....
......wwwWWWWWWWWWW.....
..ttwwwwwwwWWWWWWw......
tttwwssswwwwwwww........
........f...f...........
.......ff..ff...........'''),
    # about to fold them: half shut, bent at the wrist
    'fold': (11, '''
...................yYY..
..................yYYYe.
......wWWw........yYYYbbbb
....kWWWWWWw.....wYYYBB.
..KKkWWWWWWWWWWWWWWw....
KKKk.wwwwWWWWWWWWWW.....
..ttwwwwwwwWWWWWWw......
tttwwssswwwwwwww........
.........f..f...........
........ff.ff...........'''),
    # riding the wind on stiff wings, the near one reaching down toward us
    'ride': (12, '''
......................KK..
....................kKKk..
..................sss.....
................sss.......
...............sss..yYY...
tt............wss..yYYYe..
.ttwwwWWWWWWWWWWWWwYYYYbbbb
...sswwWWWWWWWWWWWWwYYBB..
......swWWWWWWWWWWWw......
......wWWWWWwsss..........
....wWWWWw................
...WWWWw..................
.kKKkw....................
KKKk......................
KK........................'''),
    # the same, head bent to look down
    'peer': (12, '''
......................KK..
....................kKKk..
..................sss.....
................sss.......
...............sss........
tt............wss..yYY....
.ttwwwWWWWWWWWWWWWwYYYY...
...sswwWWWWWWWWWWWWYYYe...
......swWWWWWWWWWWWwYYb...
......wWWWWWwsss.....bb...
....wWWWWw............b...
...WWWWw..................
.kKKkw....................
KKKk......................
KK........................'''),
    # farther off
    'far': (7, '''
.............K
...........kK.
.........ss...
t.......ws.yY.
.twwWWWWWWWYYbb
...swWWWWWww..
...wWWw.......
.kWWw.........
KKk...........
K.............'''),
    # small ones, far off
    'soar': (4, '''
.......K.
......kK.
.....sk..
...wWWyYb
ttwWWWw..
..kWw....
.Kk......
KK.......'''),
}
INK = dict(W=('fr_gannet', 9.0), w=('fr_gannet', 6.6), s=('fr_gannet', 4.2), t=('fr_gannet', 5.6), K=('fr_gullback', 0.0), k=('fr_gullback', 1.5), Y=('fr_straw', 7.4), y=('fr_straw', 5.4), e=('fr_gullback', 0.0), c=('fr_straw', 2.0),
           b=('fr_gannet', 5.2), B=('fr_gannet', 3.0), f=('fr_gullback', 0.6), d=('fr_spray', 8.4))


def lay(T, name, x, foot, dim=0.0):
    """Lay a drawing with its body's column at x and its last row on row `foot`; dim: how much duller, for distance."""
    col, rows = BIRD[name]
    ink = {c: (r, max(0.0, s - dim) if s > 2 else s + 0.6 * dim) for c, (r, s) in INK.items()}
    return T.sprite(rows.strip('\n').split('\n'), x - col, foot, ink)


# ---- the plan of each version

# cx: the tower's middle; tip, glass, deck, top: rows of the roof's tip, of the panes (first, last), of the gallery and of the foot of the top storey; foot: the row at which the sea meets it
# wide: half widths at (gallery deck, top storey, waist, foot); hor: the horizon; swell: the near swell's level at columns 0, 30 and 63; pane: half the lantern's width
PLAN = {
    True: dict(cx=41.0, tip=5, glass=(9, 12), deck=17, top=23, foot=59, wide=(8.5, 6.5, 5.5, 7.5), pane=3.5, hor=45, swell=(51, 55, 60), high=3.6, wave=43, course=4,
               sky=[(0, 1.2), (10, 2.2), (22, 2.6), (34, 3.4), (45, 4.0)], bird=14),
    False: dict(cx=42.0, tip=25, glass=(28, 30), deck=34, top=39, foot=61, wide=(6.5, 5.0, 4.5, 6.0), pane=2.5, hor=50, swell=(55, 58, 62), high=2.8, wave=28, course=3,
                sky=[(0, 0.9), (12, 1.6), (25, 2.1), (36, 2.8), (50, 3.6)], bird=13),
}


def climb(p):
    """How high the wave stands on the tower's side, 0 to 1: up from pose 21, full at 31 and 0, down by 14."""
    return float(np.interp(p % BEATS, [0, 2, 14, 20, 22, 24, 29, 31, 32], [1.0, 0.94, 0.0, 0.0, 0.14, 0.30, 0.86, 0.99, 1.0]))


# ---- the sky

def sky(art):
    """Slate storm cloud in torn banks, with one bright rift low in the west, at the right. Behind the clock it is plain."""
    P = PLAN[art]
    s = sky_steps(P['sky'], YY)
    banks = [(8, 5, 11, .8), (18, 7, 12, 1.0), (28, 6, 13, 1.0), (37, 6, 14, 1.1)] if art else [(34, 5, 13, .8), (42, 6, 14, 1.0)]
    for base, deep, seed, dark in banks:
        b = base + 5.0 * (vn(XX / 13.0, 0 * XX, 1.0, seed) - 0.5) + 2.0 * (vn(XX / 3.7, 0 * XX, 1.0, seed + 40) - 0.5) - 0.05 * (XX - 32)
        t = b - deep * (0.3 + 1.2 * vn(XX / 11.0, 0 * XX, 1.0, seed + 80))
        inside = (YY <= b) & (YY > t)
        s = np.where(inside, s - dark * (0.4 + 0.6 * np.clip((YY - t) / np.maximum(b - t, 1), 0, 1)), s)
        s = np.where(inside & (YY <= t + 1), s + 0.6 * dark, s)
    if not art:
        s = np.where(YY < 28, sky_steps(P['sky'], YY), s)
    return np.clip(s, 0.4, 4.2)


def rift(im, art):
    """The torn bright band: level shards of light between the cloud and the sea, broadest at the right, with ragged cloud across them."""
    h = PLAN[art]['hor']
    k = 1.0 if art else 0.85
    up = (h - YY) / k                                                       # rows over the horizon
    mid = np.interp(XX, [0, 30, 63], [2.5, 5.0, 7.5])
    half = np.interp(XX, [4, 16, 30, 46, 63], [0.4, 2.2, 4.6, 7.0, 8.4])
    n = 0.62 * vn(XX / 9.0 + 0.10 * YY, YY / 1.7, 1.0, 61) + 0.38 * vn(XX / 3.4, YY / 1.1, 1.0, 62)
    q = 1.30 - np.abs(up - mid) / half - 1.45 * n
    on = tidy((q > 0) & (up > 0))
    run = np.lib.stride_tricks.sliding_window_view(np.pad(on, ((0, 0), (4, 4))), 5, 1).all(2)     # no crumbs: shards at least five columns long
    on = np.lib.stride_tricks.sliding_window_view(run, 5, 1).any(2)
    s = np.interp(q, [0, 0.12, 0.35, 0.9], [2.6, 5.0, 7.4, 9.2]) + np.interp(XX, [10, 40, 63], [-1.4, 0, 0.6])
    im[on] = colours('fr_rift', whole(np.clip(s, 2, 9.4), 2))[on]


# ---- the tower

def half_width(art, y):
    """Half the width of the stone tower at a row."""
    P = PLAN[art]
    _, wt, ww, wf = P['wide']
    w = np.interp(y, [P['top'], P['foot'] - 9, P['foot'] - 2, P['foot'] + 3], [ww, ww + 0.55 * (wf - ww), wf, wf + 1.5])
    return np.where(y < P['top'], wt, w)


def tower(T, art, p):
    """An octagonal granite tower: three faces seen, the right one toward the rift; a wider top storey on corbels, a red balcony and a red lantern."""
    P = PLAN[art]
    cx, deck, top, foot = P['cx'], P['deck'], P['top'], P['foot']
    w = half_width(art, YY)
    u = (XX + 0.5 - cx) / w
    on = (np.abs(XX + 0.5 - cx) < w) & (YY > deck) & (YY < foot + 4)
    face = np.where(u < -0.42, 0, np.where(u < 0.42, 1, 2))
    c = P['course']
    row = np.floor((YY - top) / c)
    joint = (YY - top) % c == c - 1
    wide = np.array([5.0, 6.0, 5.0])[face] if art else 4.0
    off = (row % 2) * wide / 2
    stone = np.floor((XX - cx + 40 + off + 1.7 * face) / wide)
    s = np.array([2.6, 4.6, 6.6])[face] + 1.5 * (_hash(stone, row, 3) - 0.5)
    s = s - 1.1 * joint * (YY > top)
    end = (np.floor((XX + 1 - cx + 40 + off + 1.7 * face) / wide) != stone) & (_hash(stone, row, 7) > 0.25) & (YY > top)
    s = s - 0.9 * end
    wet = np.clip((YY - (foot - (12 if art else 7))) / 8.0, 0, 1)
    s = s - 1.3 * wet
    T.put(on, 'fr_granite', whole(np.clip(s, 0.6, 8), 2))
    for r in ([top + 5, top + 15] if art else [top + 4, top + 11]):   # small windows, one over the other
        T.put(box(cx - 1, r, cx, r + 1 + art), 'fr_slate', 0.8)
        T.dot(cx - 1, r + 2 + art, 'fr_granite', 6.2)
        T.dot(cx, r + 2 + art, 'fr_granite', 6.2)
    T.lift((YY == top) & on, -1.8)                                          # the shadow under the wider storey
    wd = P['wide'][0]
    for k in range(-4, 5):                                                  # its corbels, and the brackets of the gallery
        x = cx + k * (P['wide'][1] - 0.5) / 4.0 * 1.0
        if k % 2 == 0:
            if art:
                T.dot(np.floor(x), top - 1, 'fr_granite', 3.0)
            T.dot(np.floor(x), deck + 1, 'fr_granite', 1.4)
    T.put((np.abs(XX + 0.5 - cx) < wd) & (YY == deck), 'fr_granite', np.where(XX > cx, 7.4, 5.0))
    rail = deck - (3 if art else 2)
    a, b = P['glass']
    g = P['pane']
    red = np.where(XX + 0.5 > cx + g * 0.3, 5.6, np.where(XX + 0.5 < cx - g * 0.4, 2.6, 4.2))
    T.put((np.abs(XX + 0.5 - cx) < g) & (YY > b) & (YY < deck), 'fr_paint_red', red - 0.8)       # the drum under the glass
    v = (XX + 0.5 - cx) / g
    turn = 2 * np.pi * p / BEATS
    glow = np.full((N, N), 3.2)
    for t in (turn, turn + np.pi):                                          # two beams, back to back: the pane in front of one is brighter
        glow = glow + 5.2 * max(0.0, np.cos(t)) ** 0.7 * np.exp(-((v - np.sin(t)) / 0.42) ** 2)
    T.put((np.abs(v) < 1) & (YY >= a) & (YY <= b), 'fr_redlamp', whole(np.clip(glow, 0, 9), 2))
    for x in ((-1.5, 1.5) if art else (-0.5,)):                              # glazing bars
        T.lift(box(np.floor(cx + x - 0.01), a, np.floor(cx + x - 0.01), b), -1.6)
    # the balcony: a rail on posts
    T.put((np.abs(XX + 0.5 - cx) < wd) & (YY == rail), 'fr_paint_red', red + 0.8)
    for x in range(int(cx - wd), int(cx + wd) + 1, 2):
        if abs(x + 0.5 - cx) > g and abs(x + 0.5 - cx) < wd:
            for y in range(rail + 1, deck):
                T.dot(x, y, 'fr_paint_red', 2.4 if x < cx else 4.4)
    # the roof: a low dome with a ball
    tip = P['tip']
    for y in range(tip + 1, a):
        q = (y - tip) / (a - 1 - tip)
        T.put((np.abs(XX + 0.5 - cx) < 0.4 + (g + 0.2) * q ** 0.55) & (YY == y), 'fr_paint_red', red - 0.9 * (y == a - 1))
    T.put((np.abs(XX + 0.5 - cx) < 1.1) & (YY == tip), 'fr_paint_red', 3.0)


def beam(im, art, p):
    """The light in the wet air: two wide faint wedges, back to back, long when they point across our view and gone when they point at us."""
    P = PLAN[art]
    y0 = sum(P['glass']) / 2.0
    s = np.sin(2 * np.pi * p / BEATS)
    long = 34.0 * abs(s)
    d = np.abs(XX + 0.5 - P['cx']) - P['pane']
    a = np.clip(1 - np.abs(YY - y0 - 0.05 * d) / (1.6 + 0.17 * d), 0, 1) * np.clip(1 - d / max(long, 1), 0, 1) * (d > 0) * abs(s)
    a = np.round(a * 8) / 8 * 0.20
    if not art:
        a = a * (YY >= 28)
    im[:] = im * (1 - a[..., None]) + np.array(rgb('#FFC0A0'), float) * a[..., None]


# ---- the sea

def far_sea(im, art, p):
    """Open water out to the horizon: level strokes, and one long swell on its way in from the right."""
    P = PLAN[art]
    h = P['hor']
    d = YY - h
    on = d >= 0
    s = np.interp(d, [0, 3, 14], [4.6, 3.8, 3.0]) + 1.5 * (vn(XX / 7.0, YY * 1.0, 1.0, 31) - 0.5)
    ph = 2 * np.pi * ((XX + 2.5 * d) / 64.0 + p / BEATS)
    s = s + 0.7 * np.round(2 * np.sin(ph + 0.6 * d)) / 2
    s = s + 1.0 * (XX > 40) * (d < 2)
    im[on] = colours('fr_stormsea', whole(np.clip(s, 1, 7), 2))[on]


def near_y(art, x, p):
    """The surface of the swell nearest to us: it travels to the left, one length a loop, with a smaller one on its back."""
    P = PLAN[art]
    a = 2 * np.pi * ((x - 14) / 74.0 + (p - 27) / BEATS)
    b = 2 * np.pi * ((x - 14) / 31.0 + 2 * p / BEATS)
    return np.interp(x, [0, 30, 63], P['swell']) - P['high'] * (np.cos(a) + 0.22 * np.cos(2 * a)) - 0.7 * np.cos(b)


# where foam streaks leave the crest: (column at the top, rows it runs down, columns it drifts to the right for each row, first row)
STREAKS = [(-6, 9, 1.7, 0), (3, 7, 2.1, 1), (9, 10, 1.6, 3), (19, 8, 2.3, 0), (27, 9, 1.8, 2), (38, 6, 2.2, 1), (45, 8, 1.7, 0), (56, 6, 2.0, 1), (62, 5, 1.8, 0)]


def near_swell(im, art, p):
    """Its back, toward us: dark green, paler where it faces the rift, foam lying on it in streaks that run down from the crest. The streaks belong to the water and only rise and fall with it."""
    x = XX[0]
    top = near_y(art, x, p)
    slope = np.gradient(top)
    d = YY - np.round(top)[None, :]
    on = d >= 0
    s = np.interp(d, [0, 1, 4, 12], [4.8, 4.0, 3.2, 2.2]) + 2.6 * np.clip(slope, -0.35, 0.35)[None, :] + 1.1 * (vn((XX - d) / 6.0, d / 1.8, 1.0, 41) - 0.5)
    im[on] = colours('fr_stormsea', whole(np.clip(s, 0.8, 7), 2))[on]
    for i, (x0, long, lean, y0) in enumerate(STREAKS):
        for r in range(y0, y0 + long):
            c = x0 + lean * r + 1.6 * np.sin(1.1 * r + i)
            q = (r - y0) / long
            run = (XX >= np.floor(c)) & (XX < np.floor(c + lean + 1.4 * (1 - q))) & (d == r) & (_hash(XX, r, 45) > 0.25 * q)
            im[run & on] = colours('fr_spray', np.full((N, N), np.round(2 * (1.2 - 0.8 * q)) / 2))[run & on]
    crest = on & (d == 0) & (vn(XX / 4.0, 0 * XX, 1.0, 46) > 0.45)
    im[crest] = colours('fr_stormsea', np.full((N, N), 5.8))[crest]


# ---- the wave on the tower

def wave(im, art, p):
    """The swell that strikes the weather side, at the right: green water heaped at the foot, white water running up the stones in ropes, a torn top. Thin where it crosses the tower's face, so that the courses show through."""
    H = climb(p)
    P = PLAN[art]
    if H <= 0:
        return
    foot = P['foot'] + 2
    edge = P['cx'] + half_width(art, YY)
    k = 1.0 if art else 0.95
    u = (XX + 0.5 - edge) / k
    v = (foot - YY - 0.5) / P['wave']
    p0 = p if p < 16 else p - BEATS
    lift = float(np.interp(p0, [-11, -2, 2, 11], [0, 24, 26, 17]))            # how far the water's own streaks have run up
    tall = np.interp(u, [-7, -5, -2, 0, 3, 6, 8, 10, 13, 17, 26], [0.0, 0.5, 0.90, 1.0, 1.02, 0.96, 0.82, 0.62, 0.46, 0.37, 0.33])
    slump = np.interp(u, [-7, -5, -2, 0, 2, 5, 8, 11, 15, 20, 26], [0.0, 0.25, 0.55, 0.82, 1.04, 0.80, 0.88, 0.58, 0.60, 0.40, 0.33])
    fall = float(np.interp(p0, [1, 7], [0, 1]))                             # as it falls it loses its shape, spreads and goes thin and green
    full = tall * (1 - fall) + slump * fall
    clump = 0.6 * vn((XX + 0.4 * YY) / (4.2 * k), (YY + 0.7 * lift) / (4.6 * k), 1.0, 51) + 0.4 * vn(XX / (2.0 * k), (YY + 0.7 * lift) / (2.6 * k), 1.0, 52)
    torn_edge = (0.17 + 0.30 * fall + 0.45 * (1 - H) * (p0 < 0)) * (vn(XX / (3.2 * k) + 0.15 * p0, 0 * XX + 0.45 * p0, 1.0, 55) - 0.5) + (0.12 + 0.35 * (1 - H) * (p0 < 0)) * (_hash(XX, p0 // 2, 56) - 0.5)
    r = v / np.maximum(H * full * (1 + torn_edge), 0.02)                    # 0 at the foot, 1 at the water's top
    rope = vn((XX + 0.25 * YY * (u > 0) + 1.2 * np.sin(YY / 5.0)) / 2.1, (YY + lift) / 7.0, 1.0, 53)
    body = 1.0 - r                                                          # over 0 inside
    on = (v >= 0) & (body > 0) & (H * full > 0.03)
    on = on & ((u >= 0.5) | (YY > P['deck']))                               # the balcony stays clear
    gap = on & (rope < np.interp(r, [0.45 - 0.3 * fall, 1.0], [0.0, 0.24 - 0.10 * fall]))
    on = tidy(on & ~gap)
    s = np.interp(r, [0, 0.25, 0.6, 1.0], [1.0, 2.4, 4.2, 6.0]) + 3.0 * (rope - 0.5) + 2.4 * (clump - 0.5)
    s = np.where(on & (body < 0.10), np.maximum(s, 6.6 - 1.6 * fall), s)
    green = on & (r < np.interp(u, [0, 5, 10, 18], [0.14, 0.34, 0.66, 0.86]) + 0.18 * (rope - 0.5)) & (u >= 0)
    c = colours('fr_spray', whole(np.clip(s, 0, 9), 2))
    fly = (body < -0.02) & (body > -0.15) & (H > 0.25) & (u > -3) & (u < 13) & (_hash(XX, YY + 7 * p0, 58) < 0.15 + 0.6 * body) & ((YY >= 28) | art) & ((u >= 0.5) | (YY > P['deck'] + 1))      # drops thrown off the top
    im[fly] = colours('fr_spray', np.full((N, N), 4.6))[fly]
    a = (np.where(u < 0, np.interp(u, [-6, 0], [0.40, 0.75]), 0.96) * (1 - 0.35 * fall))[..., None]
    im[on] = (im * (1 - a) + c * a)[on]
    im[green] = colours('fr_stormsea', whole(np.clip(3.0 + 3.6 * r + 1.8 * (vn((XX + 1.2 * YY) / 7.0, (YY - 0.6 * XX) / 2.6, 1.0, 54) - 0.5), 1, 7), 2))[green]


# puffs torn off the top: (pose at which it leaves, columns right of the tower's middle, rows under the gallery, columns a pose to the left, rows a pose upward, size)
PUFFS = [(27, 7, 9, 2.6, 0.9, 0.8), (28, 7, 6, 2.9, 0.8, 1.0), (29, 7, 5, 2.6, 0.9, 1.0), (30, 8, 4, 3.0, 0.7, 1.1), (31, 7, 4, 2.6, 0.6, 1.1), (32, 7, 6, 2.8, 0.5, 1.0), (34, 6, 10, 2.5, 0.4, 0.9)]


def torn(im, art, p):
    """What the wind tears off the wave's top: streaky spray that flies off downwind, past the tower, spreads, thins and falls. The last of it is a few drops."""
    P = PLAN[art]
    k = 1.0 if art else 0.8
    p0 = p if p < 16 else p - BEATS
    D = np.zeros((N, N))
    for e, x0, y0, vx, vy, size in PUFFS:
        t = (p - e) % BEATS
        if t > 9:
            continue
        x, y = P['cx'] + k * (x0 - vx * t), P['deck'] + k * (y0 - vy * t + 0.21 * t * t)
        rx, ry = k * size * (4.0 + 1.2 * t), k * size * (1.6 + 0.42 * t)
        dx, dy = XX + 0.5 - x, YY + 0.5 - y
        dy = dy + (0.10 + 0.05 * t) * dx                                     # drawn out along its way
        D = D + 0.8 * np.exp(-(dx / rx) ** 2 - (dy / ry) ** 2) * (1 - t / 10.0) ** 0.6
    along, across = (0.95 * XX - 0.32 * YY + 2.6 * p0) / k, (0.32 * XX + 0.95 * YY + 0.4 * p0) / k
    n = 0.75 * vn(along / 8.0, across / 1.9, 1.0, 71) + 0.25 * vn(along / 3.0, across / 1.5, 1.0, 72)
    q = 1 - np.exp(-1.5 * D) - 0.16 - 0.90 * np.clip((n - 0.22) / 0.52, 0, 1)
    on = tidy(q > 0) & ((YY >= 28) | art)
    a = np.where(q > 0.20, 0.60, 0.34)
    im[on] = (im * (1 - a[..., None]) + colours('fr_spray', np.full((N, N), 4.6)) * a[..., None])[on]
    for i, (e, x0, y0, vx) in enumerate(DROPS):                             # heavier water: short ropes that fall
        t = p0 - e
        x, y = P['cx'] + k * (x0 - vx * t), P['deck'] + k * (y0 + 0.2 * t + 0.30 * t * t)
        if 3 <= t and y < near_y(art, x, p) and not (x < P['bird'] + 14 and y > P['hor'] - 12) and abs(x - P['cx']) > P['wide'][0]:
            for j in range(2 + i % 2):
                xx, yy = int(np.floor(x + j * 0.6)), int(np.floor(y - j))
                if 0 <= xx < N and 0 <= yy < N and (yy >= 28 or art):
                    im[yy, xx] = im[yy, xx] * 0.35 + colours('fr_spray', np.array([6.4]))[0] * 0.65


    if 4 <= p <= 10:                                                         # and the last thin splash, which comes down on the gannet's head
        t = (p - 3) / 7.5
        x0, y0, x1, y1 = P['cx'] - 2, P['deck'] + 5 * k, P['bird'] + 5, near_y(art, float(P['bird']), 11) - 9
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * (0.25 * t + 0.75 * t * t)
        for dx, dy, st in ((0, 0, 8), (1, 0, 7), (1, -1, 7), (2, -1, 6), (2, -2, 6), (3, -2, 5), (3, -3, 5), (4, -4, 4)):
            xx, yy = int(np.floor(x + dx)), int(np.floor(y + dy))
            if yy >= 28 or art:
                im[yy, xx] = im[yy, xx] * 0.3 + colours('fr_spray', np.array([float(st)]))[0] * 0.7


# ropes of water that fall out of the plume: (pose at which it leaves the top, columns right of the tower's middle, rows under the gallery, columns a pose to the left)
DROPS = [(-3, -1, 2, 2.0), (-2, 5, 3, 2.6), (-1, 3, 5, 1.5), (0, -3, 5, 2.4), (0, 3, 4, 1.3), (1, 1, 5, 1.8), (1, -5, 7, 1.5), (2, 3, 6, 1.9)]


def churn(im, art, p):
    """White water left round the foot at the weather side: level shreds that thin out until the next wave."""
    P = PLAN[art]
    a = float(np.interp(p, [0, 6, 10, 22, 26, 32], [1, 1, 0.9, 0.35, 0.8, 1]))
    x = XX + 0.5 - P['cx']
    y = YY - (P['foot'] - 2)
    n = 0.6 * vn(XX / 5.0, YY / 1.1, 1.0, 81) + 0.4 * vn(XX / 2.0, YY * 1.0, 1.0, 82)
    q = a * (1.25 - np.abs(x - 13) / 15.0 - np.abs(y) / 5.0) - 0.95 * n
    on = (q > 0) & (YY > P['hor'])
    im[on] = colours('fr_spray', whole(np.clip(1.4 + 4.0 * q, 0, 4), 2))[on]


def lip(im, art, p):
    """The near swell's crest breaks for a moment as it passes under the bird, and the wind takes the white off it."""
    p0 = p if p < 16 else p - BEATS
    a = float(np.interp(p0, [-7, -4, -1, 3], [0, 1, 1, 0]))
    if a <= 0:
        return
    top = near_y(art, XX, p)
    n = 0.6 * vn((XX + 1.5 * p0) / 4.5, YY / 1.4, 1.0, 91) + 0.4 * vn((XX + 1.5 * p0) / 1.9, YY / 1.1, 1.0, 92)
    q = a * (1.1 - np.abs(XX - 11) / 15.0) - np.abs(YY - top + 0.5) / 3.6 - 0.75 * n
    on = q > 0
    im[on] = colours('fr_spray', whole(np.clip(2.4 + 5.0 * q, 0, 4.8), 2))[on]


# ---- the story

# the gannet that wants to sit down, pose by pose: (drawing, rows over the swell's middle level), or a drawing alone when it floats
ACTS = [('up', 9), ('up2', 8), ('up', 7), ('mid', 6), ('mid', 4), ('mid', 2), ('fold', 0), 'sit', 'glad', 'glad', 'glad', 'soak', 'soak', 'shakeA', 'shakeB', 'shakeA', 'shakeB', 'sit',
        ('up', 0), ('up2', 2), ('up', 3), ('mid', 4), ('mid', 4), ('fold', 5), ('fold', 5), ('mid', 5), ('up', 5), ('up2', 6), ('up', 7), ('up2', 8), ('up', 8), ('up2', 9)]
# the others only drift a row or a column, and in poses in which little else moves
DRIFT = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]


def birds(T, art, p):
    a, b = DRIFT[p], DRIFT[(p + 24) % BEATS]
    if art:
        crew = [('far', 56, 10 - b, 0.8), ('peer' if 11 <= p <= 17 else 'ride', 14 + (a > 1), 20 + a, 0.3)]
    else:
        crew = [('soar', 4, 22 + a, 0.8), ('soar', 59, 15 - b, 0.8)]
    for name, x, y, dim in crew:
        lay(T, name, x, y, dim)
    x = PLAN[art]['bird']
    act = ACTS[p]
    if isinstance(act, str):
        lay(T, act, x, int(np.round(near_y(art, float(x), p))))
    else:
        lay(T, act[0], x, int(np.round(np.interp(x, [0, 30, 63], PLAN[art]['swell']))) + 1 - act[1])


def scene(p, art):
    p %= BEATS
    im = colours('fr_slatecloud', whole(sky(art), 4))
    rift(im, art)
    beam(im, art, p)
    far_sea(im, art, p)
    T = Tones()
    tower(T, art, p)
    T.lay(im)
    churn(im, art, p)
    wave(im, art, p)
    torn(im, art, p)
    near_swell(im, art, p)
    lip(im, art, p)
    B = Tones()
    birds(B, art, p)
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lighthouse')


if __name__ == '__main__':
    skies = {'storm cloud': [(y, pk.shade('fr_slatecloud', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
