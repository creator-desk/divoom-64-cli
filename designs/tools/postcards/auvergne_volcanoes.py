"""auvergne-volcanoes: a paraglider pilot borrows a buzzard's rising air over a row of old volcanoes, and pilot and bird try out each other's way of flying; France, held for 1 February 2029, on a 64x64 LED panel.

The picture. We fly beside the pilot, some hundreds of metres above the Chain of the Puys, at noon after a fall of snow. Round craters stand one behind the other to a blue horizon: green turf where the sun reaches, new snow in the bowls and on the shaded sides, woods and one footpath on their slopes. One has a broken rim, one is a plain dome of stiff lava without
a crater. Cloud lies between them, lilac blue and round-headed, while the snow is cream white with hard edges. The pilot, with a silver plait, sits in a harness under a slim tangerine wing with plum ends, feet forward, hands at the brakes: a teal and yellow helmet, a fuchsia flying suit. A buzzard circles over the largest crater.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The pilot has found no lift and watches a buzzard that rises on still wings over the crater's sunny side (0-2). One hand pulls the brake, the wing tips over, and the pilot comes into the same air and climbs beside the bird (3-9). The buzzard bends its head to look (10-11), then lets its legs hang
forward as if it sat in a seat too (12-13). The pilot laughs, lets go of the brakes and spreads both arms like wings (14-15); the two bank one way and the other side by side (16-20).

How the loop closes. Whoever flies with both arms out is not steering: the wing straightens and leaves the rising air. The buzzard draws in its legs, half shuts its wings and slides down to the crater (20-24), and the pilot sinks (24-29), takes the brakes again and looks round for the next bird (26-28). Down at the crater the same buzzard has opened its wings, turns, and
circles up on the warm air, in view all the time (24-31); at pose 0 pilot and bird are where they began. The cloud breathes once round a small circle in a loop.

The face. The horizon lies fourteen rows lower than in the art, so that pilot, wing and buzzard stay below row 27; the clock and date stand on plain azure with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (encyclopedia articles on the Chain of the Puys and the Puy de Pariou, the site page of a flying school at the Puy de Dome, the bird society LPO Auvergne's winter reports, a study comparing how birds and paragliders use thermals, winter flying advice by competition pilots). The chain is about 40 km long, with 48 cinder cones, eight domes and
15 maars; some cones have broken rims, some two craters. The Puy de Dome, 1464 m, is a dome without a crater. The Pariou stands about 250 m above its foot; its crater is about 200 m across and 90 m deep, with short grass round it. Paragliders take off from the Puy de Dome on all sides, in winter too, on some days; from 16 October to 14 March they may go up to 2590 m.
In winter thermals are weak and start on sunny slopes, often where bare ground meets snow. Buzzards winter on the plateaus of the chain, and pilots and soaring birds use the same part of a thermal.

Sizes. The pilot is 22 rows from helmet to boots, seated, about 17 px to the metre; the wing is 33 px wide, 2 m at that scale where a real one spans 8 to 12 m and hangs 7 m up. The buzzard is 24 px across, 1.4 m at that scale, a little more than life. The largest crater is 18 px wide.

Where it departs from them. Wing and lines are brought down to about a fifth of their size, or the pilot would be a dot. The bowls are wider for their cones than in life, the volcanoes stand closer together, and their row is not a map of the real one. Pilot and buzzard are closer to each other than a pilot should ever go on purpose; the bird comes and leaves as
it likes, and nobody follows it. That it copies a seat is a story: buzzards do hang their legs, but to brake or to show off.

Set here for the series: the ramps fr_noon, fr_turf, fr_valleycloud, fr_volcanowood, fr_buzzard, fr_wing and fr_suit; `cone`, `relief`, `land` and `ground` (a small height field seen from the air, turf or snow by the sun), `valley` with `heads` (cloud lying low), `distance` with `FAR`, `buzzard`, `pilot`, `glider` and `lines`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'auvergne-volcanoes'
FRAMES, SPEED = 48, 200
META = {"title": "Chain of Volcanoes", "category": "nature",
        "description": "Bright noon over the old volcanoes of Auvergne, green in the sun and white with new snow: a paraglider pilot borrows a buzzard's warm air, and the two of them try out each other's way of flying. "
                       "#volcano #paragliding #pixelart"}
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
    'fr_noon': pk.make_ramp(['#123F80', '#184F94', '#2468AC', '#5698C6', '#98C8DE', '#D8EEF0']),
    'fr_turf': pk.make_ramp(['#1C3840', '#30573E', '#4F7A40', '#7C9C48', '#AEB664', '#E4DFA4']),
    'fr_valleycloud': pk.make_ramp(['#5670A4', '#728ABA', '#92A8D0', '#B4C6E0', '#D4E0EE', '#F2F6F6']),
    'fr_buzzard': pk.make_ramp(['#1E1420', '#4A2C28', '#7C4C34', '#AE7C50', '#DAB88A', '#FBEED2']),
    'fr_wing': pk.make_ramp(['#4A1848', '#90284C', '#D84A34', '#F6863A', '#FCBC68', '#FFE8B4']),
    'fr_suit': pk.make_ramp(['#3C1238', '#741C58', '#B02C78', '#D85498', '#F094BC', '#FCD4DC']),
    'fr_volcanowood': pk.make_ramp(['#12202C', '#1E3838', '#345242', '#5C6E4C', '#96966C', '#D8D0B0']),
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
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_noon', 'fr_valleycloud', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk',
        'fr_night', 'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')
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


# ---- the plan of each version

# hor: the row of the horizon; pilot: where the pilot's shoulders are at frame 0; bird: where the buzzard circles at frame 0
PLAN = {
    True: dict(hor=16, sky=[(0, 0.0), (5, 2.4), (11, 5.6), (16, 8.6)], pilot=(15, 27), rope=17, climb=1.0, bird=(50, 27)),
    False: dict(hor=30, sky=[(0, 2.0), (12, 3.0), (25, 3.6), (27, 5.4), (30, 8.4)], pilot=(13, 52), rope=17, climb=1.0, bird=(50, 45)),
}
EYE, LENS = 8.4, 52.0                # the eye's height over the plateau in hundreds of metres; pixels to a unit at a distance of one unit
SUN = np.array([-0.74, -0.42, 0.52]) / np.linalg.norm([-0.74, -0.42, 0.52])

# the near volcanoes: x, distance, foot radius, height, rim radius, depth of the bowl (0: a plain dome), seed, and the bearing in degrees at which the rim is broken (None: whole)
CONES = [
    (-3.7, 9.0, 3.2, 2.4, 1.45, 1.1, 3, None),
    (3.3, 12.0, 4.1, 2.75, 1.9, 1.5, 1, None),
    (0.1, 21.5, 4.5, 2.9, 2.2, 1.9, 2, -62),
    (11.4, 29.0, 4.9, 4.9, 0.9, 0.0, 4, None),
    (-11.4, 29.0, 5.2, 3.2, 2.7, 1.7, 5, None),
]


def cone(c, x, y):
    """The height of one volcano over the points (x, y), how deep they lie inside its bowl (0 to 1), and the share of its slope from foot to rim."""
    cx, cy, R, H, r, deep, seed, gap = c
    dx, dy = x - cx, y - cy
    a = np.arctan2(dy, dx)
    d = np.hypot(dx, dy * (1.0 + 0.10 * np.sin(seed * 2.1)))
    wob = 1 + 0.07 * np.sin(2 * a + seed) + 0.05 * np.sin(3 * a + 2.3 * seed) + 0.025 * np.sin(9 * a + 5 * seed) * np.clip(d / r - 1, 0, 1)
    d = d / wob
    if deep == 0:                                                           # a plug of stiff lava: steep, shouldered, no bowl
        t = np.clip(d / R, 0, 1)
        h = H * np.clip(1 - t ** 1.25, 0, 1) ** 1.25 * (1 + 0.05 * np.sin(5 * a + seed) * t)
        return h, 0 * d, 1 - t
    top = H * (1 + 0.07 * np.sin(a + 1.7 * seed) + 0.04 * np.sin(3 * a + seed))
    out = np.clip((R - d) / (R - r), 0, 1)
    ins = np.clip(d / r, 0, 1)
    h = np.where(d > r, top * out ** 1.22, top - deep * (1 - ins ** 2.2))
    if gap is not None:                                                     # the side the lava ran out of
        off = np.abs((np.degrees(a) - gap + 180) % 360 - 180)
        w = np.clip(1.5 - off / 26.0, 0, 1)
        w = w * w * (3 - 2 * w)
        floor = np.where(d < r, H - deep, (H - deep) * out ** 0.7)
        h = h * (1 - w) + np.minimum(h, floor) * w
    return h, np.where(d < r, 1 - ins ** 2.2, 0.0), out


def relief(x, y):
    """The land: height, depth inside a bowl, and which volcano (-1: the plateau) at each point."""
    h = 0.35 * (vn(x + 100, y + 100, 3.2, 41) - 0.3)
    bowl, who, share = np.zeros_like(h), np.full(h.shape, -1), np.zeros_like(h)
    for i, c in enumerate(CONES):
        near = np.hypot(x - c[0], y - c[1]) < c[2] * 1.25
        if near.any():
            a, b, s = cone(c, x[near], y[near])
            m = a > h[near]
            for full, part in ((h, a), (bowl, b), (who, i), (share, s)):
                full[near] = np.where(m, part, full[near])
    return h, bowl, who, share


SUB = 3
_LAND = {}


def rays(art):
    o = (np.arange(N * SUB) + 0.5) / SUB
    px, py = np.meshgrid(o, o)
    return (px - 32) / LENS, (py - PLAN[art]['hor']) / LENS


def land(art):
    """The land seen from the air, once per version: for each part of a pixel its distance, material and step."""
    if art in _LAND:
        return _LAND[art]
    u, v = rays(art)
    dist = np.full(u.shape, np.inf)
    todo = v > -0.055
    t, last = 4.0, 4.0
    while t < 110:
        i = np.nonzero(todo)
        if not len(i[0]):
            break
        z = EYE - v[i] * t
        hit = z <= relief(u[i] * t, np.full(z.shape, t))[0]
        lo, hi = np.full(hit.sum(), last), np.full(hit.sum(), t)
        ui, vi = u[i][hit], v[i][hit]
        for _ in range(7):
            mid = (lo + hi) / 2
            under = EYE - vi * mid <= relief(ui * mid, mid)[0]
            lo, hi = np.where(under, lo, mid), np.where(under, mid, hi)
        dist[i[0][hit], i[1][hit]] = hi
        todo[i[0][hit], i[1][hit]] = False
        last, t = t, t * 1.011
    got = np.isfinite(dist)
    d = np.where(got, dist, 1.0)
    x, y = u * d, d
    e = np.clip(d * 0.012, 0.05, 0.5)
    h, bowl, who, share = relief(x, y)
    nx = (relief(x - e, y)[0] - relief(x + e, y)[0]) / (2 * e)
    ny = (relief(x, y - e)[0] - relief(x, y + e)[0]) / (2 * e)
    lit = (nx * SUN[0] + ny * SUN[1] + SUN[2]) / np.sqrt(nx * nx + ny * ny + 1)
    shade = np.zeros(u.shape, bool)
    for k in range(1, 15):                                                  # does a rim or a neighbour stand in the sun's way?
        s = k * 0.16
        shade |= h + SUN[2] * s + 0.02 < relief(x + SUN[0] * s, y + SUN[1] * s)[0]
    _LAND[art] = dict(d=dist, x=x, y=y, h=h, bowl=bowl, who=who, share=share, lit=np.where(shade, np.minimum(lit, 0.1), lit), u=u, v=v)
    return _LAND[art]


def pixels(a):
    """The mean of the parts of each pixel."""
    return a.reshape(N, SUB, N, SUB).mean((1, 3))


def path(G):
    """The footpaths: one winds from the foot to the rim of each of the near volcanoes that has one."""
    on = np.zeros(G['d'].shape, bool)
    for i, start, turn, wide in PATHS:
        cx, cy, R, _, r = CONES[i][:5]
        a = np.degrees(np.arctan2(G['y'] - cy, G['x'] - cx))
        s = G['share']
        want = start + turn * s + 7 * np.sin(s * 9)
        off = np.abs((a - want + 180) % 360 - 180)
        on |= (G['who'] == i) & (G['bowl'] == 0) & (s > 0.05) & (s < 0.97) & (np.radians(off) * np.hypot(G['x'] - cx, G['y'] - cy) < wide)
    return on


PATHS = [(1, -128, 62, 0.13)]


def ground(T, art):
    """Turf where the sun reaches, new snow in the bowls and on the shaded sides, dark woods round the feet."""
    G = land(art)
    got = np.isfinite(G['d'])
    x, y, lit = G['x'], G['y'], G['lit']
    fine = vn(x * 2.6 + 60, y * 1.7 + 60, 1.0, 17)
    high = np.where(G['who'] >= 0, G['share'], 0)
    snow = (G['bowl'] > 0.02) | (high > 0.93) | ((lit + 0.16 * (fine - 0.5) < 0.40) & (high + 0.6 * (fine - 0.5) > 0.12)) | ((G['who'] < 0) & (fine > 0.66))
    clump = vn(x * 0.95 + 40, y * 0.62 + 40, 1.0, 23) + 0.22 * (vn(x * 3.4, y * 2.2, 1.0, 29) - 0.5)
    wood = (G['bowl'] == 0) & (clump > 0.36 + 0.75 * high)
    far = np.clip((np.where(got, G['d'], 0) - 12) / 75, 0, 1) ** 0.8
    cover_ = pixels(got.astype(float)) >= 0.5
    n = np.maximum(pixels(got.astype(float)), 1e-6)
    way = path(G) & ~wood
    s = pixels((snow & ~wood & got).astype(float)) / n
    w = pixels((wood & got).astype(float)) / n
    L = pixels(np.where(got, lit, 0)) / n
    deep = pixels(np.where(got, G['bowl'], 0)) / n
    sh = pixels(np.where(got, G['share'], 0)) / n
    F = pixels(np.where(got, far, 0)) / n
    turf = whole(np.clip(2.4 + 5.6 * L + 0.9 * (sh - 0.4), 1, 8), 2)
    white = whole(np.clip(np.where(L > 0.16, 3.4 + 6.0 * L, 1.9 + 3.4 * np.clip(L, -0.3, 0.2)) - 0.7 * deep * (L < 0.2), 0.8, 9.4), 2)
    dark = whole(np.clip(1.4 + 4.0 * np.clip(L, 0, 1), 1.0, 5.4), 2)
    flat = pixels((G['who'] < 0).astype(float)) >= 0.5
    T.put(cover_, 'fr_turf', np.where(flat, whole(turf - 1.5 + 1.6 * (pixels(vn(x * 0.8, y * 0.5, 1.0, 31)) - 0.5), 2), turf))
    white_on = tidy(cover_ & (s >= 0.5))
    T.put(white_on, 'fr_snow', white)
    rim = pixels(((G['bowl'] == 0) & (high > 0.88)).astype(float)) >= 0.4
    T.put(cover_ & rim & (s >= 0.4), 'fr_snow', np.maximum(white, 5.4))
    T.put(cover_ & (w >= 0.5), 'fr_volcanowood', np.clip(dark + np.where(_hash(XX, YY, 12) > 0.74, 1.0, 0) - np.where(_hash(XX, YY, 13) > 0.8, 0.5, 0), 0.5, 6))
    T.put(cover_ & (pixels(way.astype(float)) >= 0.34), 'fr_gravel', 7.0)
    return cover_, F


def heads(x, y):
    """Round heads of cloud crowded together: 1 on top of each, falling to the seams between them."""
    ix, iy = np.floor(x), np.floor(y)
    near = np.full(x.shape, 9.0)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cx, cy = ix + i, iy + j
            near = np.minimum(near, (cx + 0.15 + 0.7 * _hash(cx, cy, 71) - x) ** 2 + (cy + 0.15 + 0.7 * _hash(cx, cy, 72) - y) ** 2)
    return np.clip(1 - 1.3 * near, 0, 1)


def valley(art, p):
    """Cloud lying between the cones, for each pose: where it covers the land, and its light."""
    G = land(art)
    u, v, d = G['u'], G['v'], G['d']
    a = 2 * np.pi * p / BEATS

    def top(x, y):
        k = 2.6 + 0.035 * y
        b = 0.55 * vn(x / k + 50 + 0.16 * np.cos(a), y / (k * 1.25) + 50 + 0.08 * np.sin(a), 1.0, 61) + 0.13
        far = np.clip((y - 23) / 16, 0, 1)                                  # farther off the banks close up, and only the volcanoes stand out of them
        return -1.85 + 1.25 * far + (3.9 - 1.6 * far) * b + 0.85 * heads(x / (1.5 + 0.02 * y) + 0.10 * np.cos(a), y / (2.0 + 0.03 * y) + 0.06 * np.sin(a))
    lo = np.full(u.shape, np.inf)
    with np.errstate(divide='ignore', invalid='ignore'):
        t0 = np.where(v > 0, (EYE - 2.6) / v, 130.0)
        t1 = np.where(v > 0, (EYE + 0.2) / v, 130.0)
    t0, t1 = np.clip(t0, 0, 130), np.clip(t1, 0, 130)
    found = np.zeros(u.shape, bool)
    for k in range(24):
        t = t0 + (t1 - t0) * k / 23
        in_ = ~found & (EYE - v * t <= top(u * t, t)) & (v > 0)
        lo[in_] = t[in_]
        found |= in_
    on = found & (lo < d)
    t = np.where(found, lo, 1.0)
    x, y = u * t, t
    e = np.clip(0.03 * t, 0.2, 1.4)
    slope = (top(x - e, y) - top(x + e, y)) / (2 * e) * SUN[0] + (top(x, y - e) - top(x, y + e)) / (2 * e) * SUN[1]
    n = np.maximum(pixels(on.astype(float)), 1e-6)
    light = pixels(np.where(on, 2.3 * slope + 1.6 * (top(x, y) - 0.9), 0)) / n
    F = pixels(np.where(on, np.clip((t - 12) / 75, 0, 1) ** 0.8, 0)) / n
    return pixels(on.astype(float)), light, F


# ---- outlines at any size: x forward (right), y up, from the middle of what is drawn

def cover(pts, x0, y0, scale, flip=False, tilt=0.0, sub=5):
    """The share of each pixel inside an outline placed at (x0, y0); `tilt` in degrees lifts its right end (the head)."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    P = [((-1 if flip else 1) * (x * c - y * s) * scale + x0, -(x * s + y * c) * scale + y0) for x, y in pts]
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
    return on.reshape(N, sub, N, sub).mean((1, 3))


# ---- the buzzard, drawn looking right

BODY = [(-5.4, 0.4), (-2, 1.6), (2.0, 2.2), (5.0, 2.4), (6.2, 0.4), (4.0, -2.2), (0.0, -2.8), (-5.4, -1.2)]
BREAST = [(2.0, -0.2), (5.6, 0.6), (5.4, -0.8), (3.6, -2.6), (0.0, -2.9), (-1.0, -1.4)]
HEAD = [(4.4, 1.6), (5.4, 3.6), (7.0, 4.2), (8.8, 3.8), (9.4, 2.2), (8.8, 0.6), (6.8, -0.4), (4.8, -0.4)]
BILL = [(9.0, 2.8), (10.6, 1.9), (10.9, 0.4), (10.0, 0.7), (8.8, 0.9)]
TAIL = [(-4.4, 0.8), (-8.6, 3.2), (-10.8, 3.0), (-12.0, 0.0), (-11.8, -2.6), (-10.0, -4.6), (-4.4, -1.4)]
TAILEND = [(-9.4, 3.4), (-10.8, 3.2), (-12.2, 0.0), (-12.0, -2.6), (-10.0, -4.8), (-9.6, -3.8), (-10.6, -2.2), (-10.8, 0.0)]
# wings, near and far: outline, dark hand, lit front edge, the paler band behind it
NEARW = [(2.6, 0.8), (2.2, 4.4), (0.4, 8.0), (-1.6, 11.0), (-3.0, 14.6), (-4.6, 12.0), (-6.4, 14.4), (-7.0, 11.4), (-9.6, 12.4), (-8.8, 9.6), (-11.4, 9.4), (-8.6, 7.4), (-7.0, 4.4), (-5.0, 0.6)]
NEARTIP = [(-1.4, 10.6), (-3.0, 14.6), (-4.6, 12.0), (-6.4, 14.4), (-7.0, 11.4), (-9.6, 12.4), (-8.8, 9.6), (-11.4, 9.4), (-8.4, 7.4), (-6.0, 8.6), (-4.0, 9.8)]
NEAREDGE = [(2.6, 0.8), (2.2, 4.4), (0.4, 8.0), (-1.6, 11.0), (-2.6, 10.0), (-1.0, 7.0), (0.6, 3.8), (1.0, 0.8)]
BAND = [(-1.8, 1.4), (-2.6, 4.6), (-4.6, 8.0), (-6.4, 7.2), (-5.0, 4.0), (-4.0, 1.4)]
FARW = [(1.0, 1.8), (3.0, 6.2), (5.4, 9.4), (8.4, 13.2), (9.0, 10.8), (11.8, 12.0), (10.8, 9.4), (13.4, 9.0), (10.4, 7.4), (8.0, 5.4), (5.4, 2.4)]
FARTIP = [(6.4, 10.4), (8.4, 13.2), (9.0, 10.8), (11.8, 12.0), (10.8, 9.4), (13.4, 9.0), (10.4, 7.4), (8.6, 8.6)]
HALFN = [(3.2, 0.8), (3.4, 4.0), (1.6, 6.0), (-2.4, 6.2), (-10.0, 6.8), (-8.4, 5.2), (-12.0, 4.6), (-9.0, 3.4), (-6.4, 2.2), (-5.0, 0.6)]
HALFTIP = [(-6.0, 6.6), (-10.0, 6.8), (-8.4, 5.2), (-12.0, 4.6), (-9.0, 3.4), (-6.6, 4.2)]
HALFEDGE = [(3.2, 0.8), (3.4, 4.0), (1.6, 6.0), (-2.4, 6.2), (-2.0, 5.2), (1.0, 4.4), (1.8, 0.8)]
HALFF = [(2.4, 1.6), (5.2, 5.2), (6.4, 7.2), (4.2, 7.8), (0.8, 6.2), (1.0, 2.0)]
SHUT = [(3.8, 1.0), (2.6, 3.0), (-1.6, 3.4), (-6.4, 2.6), (-11.6, 0.2), (-8.0, -0.6), (-3.0, -0.8), (2.0, -0.6)]
SHUTEDGE = [(3.8, 1.0), (2.6, 3.0), (-1.6, 3.4), (-5.6, 2.8), (-1.6, 2.2), (2.0, 1.4)]


def spot(x, y, scale, flip, tilt, px, py):
    """The pixel in which a point of the outlines falls."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    return np.floor((-1 if flip else 1) * (px * c - py * s) * scale + x), np.floor(-(px * s + py * c) * scale + y)


def buzzard(T, x, y, scale=1.0, flip=False, tilt=0.0, wings='soar', nod=0.0, legs=False):
    """The buzzard on still wings, or with them shut. `nod` tips the head on its own, `legs` lets the feet hang forward like somebody in a seat."""
    def ink(pts, step, share=0.5):
        T.put(cover(pts, x, y, scale, flip, tilt) >= share, 'fr_buzzard', step)

    def head(pts):
        c, s = np.cos(np.radians(nod)), np.sin(np.radians(nod))
        return [(5.0 + (a - 5.0) * c - (b - 0.6) * s, 0.6 + (a - 5.0) * s + (b - 0.6) * c) for a, b in pts]
    if wings == 'soar':
        ink(FARW, 5.6)
        ink(FARTIP, 1.6)
    elif wings == 'half':
        ink(HALFF, 5.4)
    ink(TAIL, 6.4)
    ink(TAILEND, 2.2)
    if legs:
        for dx, dim in ((3.0, 1.6), (-1.0, 0.0)):                             # thigh forward, shin down, toes ahead: a seat without a seat
            ink([(dx - 2.6, -1.6), (dx + 1.4, -1.4), (dx + 2.4, -4.0), (dx + 0.6, -4.4), (dx - 1.4, -3.6)], 4.8 - dim)
            ax, ay = spot(x, y, scale, flip, tilt, dx + 1.6, -4.6)          # the bare shin and toes stay plumb, however the bird leans
            for i, j in ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2)):
                T.dot(ax + (-i if flip else i), ay + j, 'fr_paint_yellow', 7.0 - dim)
    ink(BODY, 3.0)
    ink(BREAST, 7.6 if scale > 0.6 else 6.0)
    ink(head(HEAD), 3.6)
    if wings == 'soar':
        ink(NEARW, 4.0)
        ink(BAND, 5.6)
        ink(NEARTIP, 0.8)
        ink(NEAREDGE, 6.4)
    elif wings == 'half':
        ink(HALFN, 4.0)
        ink(HALFTIP, 1.0)
        ink(HALFEDGE, 6.4)
    else:
        ink(SHUT, 2.4)
        ink(SHUTEDGE, 4.6)
    ink(head(BILL), 1.0)
    if scale > 0.75:
        T.dot(*spot(x, y, scale, flip, tilt, *head([(7.6, 2.6)])[0]), 'fr_buzzard', 0.0)
        for q in ((9.6, 2.0),):
            T.dot(*spot(x, y, scale, flip, tilt, *head([q])[0]), 'fr_paint_yellow', 6.4)


# ---- the pilot, looking right; the sprites hang from the shoulders, whose middle is column 5 of row 10

HEADS = {
    'look': ['...HHHHH...',
             '..HHHHHHH..',
             '.oHHHHHHH..',
             '.oooooooo..',
             '.oooctttt..',
             '.ooocttet..',
             '.ooocttttn.',
             '.pocctttt..',
             '.pqcttttm..',
             'pq.cttttt..',
             'pq..ccss...'],
    'laugh': ['...HHHHH...',
              '..HHHHHHH..',
              '.oHHHHHHH..',
              '.oooooooo..',
              '.oooctttt..',
              '.ooocttkk..',
              '.ooocttttn.',
              '.pocctrtt..',
              '.pqctttMM..',
              'pq.cttttt..',
              'pq..ccss...'],
}
SEATED = ['...jjjjj...........',
          '..jJJJJJj..........',
          'nnjJJJJJJ..........',
          'nNnJJJJJJ..........',
          'nNnjJJJJJ..........',
          'nNnjjJJJjLLLL......',
          'nNNwjjjLLLLLLL.....',
          '.nNNwwwjjjjLLLL....',
          '..nnNNNNNnn.jLLL...',
          '....nnnnnn...jLL...',
          '..............LLbb.',
          '..............bbbb.']
PINK = dict(o=('fr_cloth_teal', 3.0), H=('fr_paint_yellow', 7.4), h=('fr_paint_yellow', 5.4), d=('fr_paint_yellow', 2.6), c=('fr_iron', 1.6), t=('fr_skin', 3.6), s=('fr_skin', 2.8), n=('fr_skin', 4.2), e=('fr_hair', 0.0), k=('fr_skin', 1.6), m=('fr_skin', 1.6), r=('fr_skin', 2.4), M=('fr_skin', 1.2),
            p=('fr_hair', 9.2), q=('fr_hair', 7.6))
BINK = dict(L=('fr_suit', 4.2), J=('fr_suit', 5.0), j=('fr_suit', 3.4), n=('fr_denim', 1.0), N=('fr_denim', 2.6), w=('fr_wing', 6.0), b=('fr_drygrass', 6.0))


def limb(T, pts, name, step):
    """An arm through its points (shoulder, elbow, wrist), two pixels thick."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
                T.dot(x + a, y + b, name, step)


# arms by pose, from the shoulders' middle: behind the head and in front of it (shoulder, elbow, wrist, hand's corner)
ARMS = {
    'up': (((-4, 1), (-8, 0), (-8, -4)), (-8, -6), ((3, 3), (7, 3), (9, -1)), (9, -3)),
    'steer': (((-4, 1), (-8, 0), (-8, -4)), (-8, -6), ((3, 3), (7, 5), (10, 4)), (12, 3)),
    'wide': (((-4, 1), (-8, 3), (-11, 6)), (-13, 7), ((3, 3), (8, 1), (11, -3)), (12, -5)),
    'wide2': (((-4, 1), (-8, 0), (-11, -3)), (-13, -5), ((3, 2), (8, 1), (11, 3)), (13, 4)),
}


def pilot(T, x, y, arms, head):
    back, bh, front, fh = ARMS[arms]
    limb(T, [(x + a, y + b) for a, b in back], 'fr_suit', 2.8)
    for i in range(2):
        for j in range(2):
            T.dot(x + bh[0] + i, y + bh[1] + j, 'fr_paint_yellow', 5.8 - j)
    T.sprite(SEATED, x - 5, y + len(SEATED) - 1, BINK)
    T.sprite(HEADS['look' if head == 'back' else head], x - (5 if head == 'back' else 4), y, PINK, flip=head == 'back')
    limb(T, [(x + a, y + b) for a, b in front], 'fr_suit', 6.0)
    for i in range(2):
        for j in range(2):
            T.dot(x + fh[0] + i, y + fh[1] + j, 'fr_paint_yellow', 7.0 - j)


SPAN = 16.5


def glider(T, x, y, bank):
    """The wing: a slim bow of cells seen from a little in front and below, its middle at (x, y), tipped by `bank` degrees (positive: the right end down)."""
    c, s = np.cos(np.radians(bank)), np.sin(np.radians(bank))
    X, Y = XX + 0.5 - x, YY + 0.5 - y
    u, v = X * c + Y * s, -X * s + Y * c                                    # along the span, and down from the middle
    q = np.clip(np.abs(u) / SPAN, 0, 1)
    arch = v - 6.0 * q ** 2.3
    thick = 2.6 * np.sqrt(np.clip(1 - q ** 2.6, 0, 1)) + 0.3
    on = (np.abs(u) <= SPAN) & (np.abs(arch) <= thick)
    under = arch > 0.5
    cell = np.floor((u + 40) / 3.4)
    tone = np.where(under, 4.6, 7.0) - 0.8 * (cell % 2 == 0) - 0.6 * (u > SPAN * 0.5)
    tone = np.where(np.abs(u) > SPAN * 0.70, np.where(under, 0.8, 2.0), tone)
    T.put(on, 'fr_wing', whole(tone, 2))
    return lambda a, b: (x + a * c - b * s, y + a * s + b * c)


def lines(T, x, y, at):
    """The lines, drawn before the pilot: from each shoulder one strap that parts into two threads to its half of the wing."""
    def thread(x0, y0, x1, y1):
        n = max(1, int(np.ceil(max(y0 - y1, abs(x1 - x0)))))
        for i in range(n):
            T.dot(np.floor(x1 + (x0 - x1) * (i + 0.5) / n), np.floor(y1 + (y0 - y1) * (i + 0.5) / n), 'fr_night', 1.6)
    for sx, kx, ends in ((-4.5, -6.5, (-13.0, -7.5)), (6.5, 7.5, (9.0, 13.5))):
        bx, by = at(0, 0)
        kx = x + kx + 0.25 * (bx - x - 1.5)
        thread(x + sx, y + 4, kx, y - 6)
        for a in ends:
            thread(kx, y - 6, *at(a, 6.0 * (abs(a) / SPAN) ** 2.3 + 2.6))


# pose by pose: the pilot's place (columns right, rows up), the bank of the wing, arms, head
FLY = {0: (0, 0, 0, 'up', 'look'), 3: (0, 0, 5, 'steer', 'look'), 4: (0, 0, 9, 'steer', 'look'), 5: (0, 1, 9, 'steer', 'look'), 6: (1, 1, 9, 'steer', 'look'), 7: (1, 2, 9, 'steer', 'look'), 8: (1, 3, 5, 'steer', 'look'),
       9: (1, 3, 0, 'up', 'look'), 13: (1, 3, 0, 'up', 'laugh'), 14: (1, 3, 0, 'wide', 'laugh'), 16: (1, 3, -6, 'wide', 'laugh'), 18: (1, 3, 6, 'wide2', 'laugh'), 20: (1, 3, 0, 'wide', 'laugh'),
       23: (1, 3, 0, 'wide', 'look'), 25: (1, 2, 0, 'wide', 'look'), 26: (1, 2, 0, 'up', 'back'), 27: (1, 1, 0, 'up', 'back'), 29: (1, 0, 0, 'up', 'look'), 31: (0, 0, 0, 'up', 'look')}
# the buzzard: place from where it circles at frame 0, size, looks left, tilt, wings, nod, legs
BIRD = {0: (0, 0, 1.0, 1, 0, 'soar', 0, 0), 1: (0, -1, 1.0, 1, 5, 'soar', 0, 0), 2: (1, -2, 1.0, 1, 0, 'soar', 0, 0), 10: (1, -2, 1.0, 1, 0, 'soar', -24, 0), 12: (1, -2, 1.0, 1, 0, 'soar', -24, 1), 14: (1, -2, 1.0, 1, 0, 'soar', 0, 1),
        17: (1, -2, 1.0, 1, 9, 'soar', 0, 1), 19: (1, -2, 1.0, 1, -5, 'soar', 0, 1), 20: (1, -2, 1.0, 1, 0, 'soar', 0, 0), 21: (1, -1, 1.0, 1, -8, 'half', 0, 0), 22: (0, 4, 0.8, 1, -24, 'half', 0, 0), 23: (-2, 10, 0.65, 1, -30, 'half', 0, 0),
        24: (-2, 13, 0.6, 1, 8, 'soar', 0, 0), 26: (0, 13, 0.6, 0, 8, 'soar', 0, 0), 28: (0, 6, 0.7, 1, 0, 'soar', 0, 0), 30: (0, 2, 0.9, 1, 0, 'soar', 0, 0)}


def held(table, p):
    return table[max(k for k in table if k <= p)]


def cast(p, art):
    P = PLAN[art]
    B, L, W, M = Tones(), Tones(), Tones(), Tones()
    dx, dy, size, left, tilt, wings, nod, legs = held(BIRD, p)
    buzzard(B, P['bird'][0] + dx, P['bird'][1] + dy, size, bool(left), tilt, wings, nod, bool(legs))
    dx, up, bank, arms, head = held(FLY, p)
    x, y = P['pilot'][0] + dx, P['pilot'][1] - up * P['climb']
    x, y = int(x), int(round(y))
    at = glider(W, x + 1.5 + 0.12 * bank, y - P['rope'], bank)
    lines(L, x, y, at)
    pilot(M, x, y, arms, head)
    return B, L, W, M


# the rest of the chain, drawn by hand: small craters that stand out of the cloud one behind the other, down to the horizon
FAR = [['....wwwwww.....',
        '...bwwwwwwwb...',
        '..GbbbwwwwwSb..',
        '..GGbbwwwwsSS..',
        '.GGGggggggsssS.',
        'GGGGgggdggsssSS',
        '.GGggddddggssS.'],
       ['...wwwww...',
        '..bbwwwws..',
        '.GgbbwwwsS.',
        'GGGggggssSS',
        '.GggggssS..'],
       ['..www...',
        '.bbwws..',
        '.GgggsS.',
        'GGgggssS'],
       ['..ww..',
        '.gwws.',
        'GggssS']]
# drawing, left column, rows of its foot below the horizon, share of haze
ROW = [(3, 40, 0, .66), (2, 32, 2, .52), (2, 57, 3, .52), (1, 26, 6, .36), (1, 43, 6, .36), (0, 32, 11, .20)]
FINK = dict(w=('fr_snow', 7.6), b=('fr_snow', 2.0), G=('fr_turf', 6.6), g=('fr_turf', 5.0), d=('fr_volcanowood', 3.0), s=('fr_snow', 3.2), S=('fr_snow', 2.0))


def distance(im, art):
    """The far volcanoes over sky and cloud, bluer the farther they stand."""
    for k, x, low, blue in ROW:
        T = Tones()
        on = T.sprite(FAR[k], x, PLAN[art]['hor'] + low, FINK)
        one = im.copy()
        T.lay(one)
        im[on] = one[on] * (1 - blue) + colours('fr_noon', np.full((N, N), 6.2))[on] * blue


_STILL = {}


def still(art):
    """Sky and land, the same in every pose."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'fr_noon', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        im = np.zeros((N, N, 3))
        T.lay(im)
        G = Tones()
        on, F = ground(G, art)
        ga = np.zeros((N, N, 3))
        G.lay(ga)
        k = (whole(F * 0.62, 12))[..., None]
        ga = ga * (1 - k) + colours('fr_noon', np.full((N, N), 5.0)) * k
        im[on] = ga[on]
        _STILL[art] = im
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = still(art)
    c, light, F = valley(art, p)
    cl = colours('fr_valleycloud', whole(np.clip(5.6 + 1.7 * light, 3.0, 8.5), 2))
    k = whole(F * 0.45, 12)[..., None]
    cl = cl * (1 - k) + colours('fr_noon', np.full((N, N), 7.4)) * k
    lies = tidy(c >= 0.5)
    im[lies] = cl[lies]
    cones = (pixels((land(art)['who'] >= 0).astype(float)) >= 0.5) & ~lies  # the near volcanoes hide the far ones
    back = im.copy()
    distance(back, art)
    im[~cones] = back[~cones]
    for T in cast(p, art):
        T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'chain of volcanoes')


if __name__ == '__main__':
    skies = {'noon': [(y, pk.shade('fr_noon', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
