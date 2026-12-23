"""menton-lemons: on a lemon terrace above Menton the last empty crate has a cat asleep in it, and a picker tries to pack round it; France, on a 64x64 LED panel.

The picture. A warm winter afternoon, the sun low at the left. Two pickers stand behind a low dry-stone wall. On its top stand two poplar crates: one is full of lemons, in the other a blue-grey cat lies asleep, a white paw and its tail over the rim. A lemon tree with dark glossy leaves hangs over the older picker at the left. Behind them the old town of Menton is stacked in ochre,
pink and apricot over a small bay, the hill steps down at the right in terraces with honey-coloured walls, and grey violet mountains close the sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The young picker has an arm full of lemons and nowhere to put them. He looks round; the woman beside him lifts her hands: that was the last crate. So he lays one lemon, very carefully, beside the cat, and a second one on its back. An eye opens. The cat raises its head, puts a paw to the first lemon and pushes it over the rim into his hand;
then it bows in a long stretch, and the second one slides over its neck into his hand as well. She has propped her chin on her hand. With his arm as full as before he waits while the cat turns round once and lies down again.

How the loop closes. Both lemons are put in and both are handed back, in view, so his arm holds the same seven in the same places. The cat goes round once and ends in the pose it began in. Nothing is hidden and nothing leaves; he can only try again.

The face. The sea's horizon is on row 29, the clock and date have plain sky and the dark text pair, and nothing changes at x 10-54 above row 28. The tree keeps to the first nine columns and the hill to the last seven. In the art the figures stand nine rows higher and the tree, the mountains and the wall take the room.

Facts, from written sources (the specification of the protected name Citron de Menton, the growers' association's pages on how the fruit is grown, a French regional news report on the harvest, pages on dry-stone terraces near Menton). The fruit is picked by hand in several passes, all year but chiefly from December on. The stalk is cut, not pulled, and by custom part of the crop is sold with one or two leaves on:
some of the lemons here have theirs. The terrace walls are dry stone, about a metre and a half high in one place next to the town, and give back at night the warmth they took in by day.

Arms. Each has two bones of one length, 9 px and 9 for the young picker, 8 and 8 for the older one, the same on the face and in the art, the elbow solved from shoulder and hand (`joint`). To lay the second lemon on the cat's back the picker leans four columns nearer, head and shoulders together. The far arm goes round the armful from the front, its hand under it.

Sizes. The near figures are drawn at about 45 px to the metre: a head of 13 rows with its neck, a crate 27 columns wide (0.6 m), a cat 21 columns long lying (0.45 m), a lemon 5 by 3 (0.11 by 0.07 m). The bell tower is 11 rows above the quay's roofs.

Where it departs from them. The near wall is a low breast wall at the edge of a path, not one of the tall retaining walls, so that the pickers can stand behind it. The town is one invented heap of houses, not a plan of the real streets, its bell tower has a small round cap and nothing on it, and town, bay and terraces stand closer together than from any one place. Pickers use bags and buckets; an armful is for the tale.

Set here for the series: fr_azursky, fr_softsea, fr_bluecat, fr_rosewall, fr_ochrewall, fr_cratewood, fr_mintwool, fr_petrol; `town`, `hillside`, `leaves`, `courses`, `crate`, `heap`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'menton-lemons'
FRAMES, SPEED = 48, 200
META = {"title": "Lemon Terraces", "category": "creative",
        "description": "A warm winter afternoon on the lemon terraces above Menton: the last empty crate has a cat asleep in it. A picker tries to pack round it, one careful lemon at a time, and the cat hands them back. "
                       "#menton #lemons #cat #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'fr_azursky': pk.make_ramp(['#4A80C0', '#68A0D0', '#8CBCDA', '#B4D0D4', '#DCD8C4', '#F8E4C0']),
    'fr_softsea': pk.make_ramp(['#2C5078', '#42709A', '#5E8FB2', '#84AEC2', '#B4CED0', '#F2ECD4']),
    'fr_bluecat': pk.make_ramp(['#22283C', '#3A4258', '#566078', '#76829A', '#A4AEBC', '#F8F4EC']),
    'fr_rosewall': pk.make_ramp(['#5C3448', '#90505C', '#C07478', '#DE9C94', '#F2C4B4', '#FCE8DA']),
    'fr_ochrewall': pk.make_ramp(['#54342C', '#8A5430', '#BE8038', '#DCA652', '#F0CC84', '#FCECC4']),
    'fr_cratewood': pk.make_ramp(['#2E1E26', '#5C3E32', '#8E6644', '#BE9464', '#E2C292', '#FAEACA']),
    'fr_mintwool': pk.make_ramp(['#1E3C44', '#38685E', '#5C9880', '#8CC4A4', '#BCE2C6', '#EAF8E6']),
    'fr_petrol': pk.make_ramp(['#0C1A2C', '#12384C', '#1C5A6C', '#3A8290', '#7CB2B4', '#CCE4DC']),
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
FINE = ('fr_azursky', 'fr_softsea', 'fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk',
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


# ---- the plan of each version. B: the row the first picker's head begins on; W: the row of the wall's top; hor: the row of the sea's horizon; t: rows from the art's town to this one's
PLAN = {True: dict(B=20, W=52, hor=13, sky=[(0, 1.4), (7, 3.6), (13, 7.0)]), False: dict(B=29, W=56, hor=29, sky=[(0, 1.6), (14, 2.8), (24, 4.3), (29, 7.0)])}

# ---- the story, pose by pose (32 poses)
A_AT = ['look'] * 2 + ['front', 'left', 'left', 'left', 'front', 'look'] + ['pick', 'reach1', 'lay1', 'lay1', 'reach1', 'pick', 'reach2', 'lay2', 'lay2', 'reach1', 'look', 'look'] + ['open', 'open', 'catch', 'home', 'open', 'catch', 'home'] + ['look'] * 5
B_AT = ['look'] * 4 + ['half', 'shrug', 'shrug', 'half'] + ['look'] * 12 + ['glad', 'glad', 'glad', 'glad', 'chin', 'chin', 'chin', 'chin', 'chin', 'chin', 'look', 'look']
CAT_AT = ['sleep'] * 18 + ['eye', 'eye', 'head', 'paw', 'push', 'rise', 'stretch', 'stretch', 'right', 'right', 'back', 'left', 'down', 'sleep']
assert len(A_AT) == len(B_AT) == len(CAT_AT) == BEATS, (len(A_AT), len(B_AT), len(CAT_AT))


# ---- far off: sky, ridges, the bay, the old town, the stepped hillside
def sky(T, art):
    T.put(YY >= 0, 'fr_azursky', whole(sky_steps(PLAN[art]['sky'], YY), 4))
    h = PLAN[art]['hor']
    far = curve([(0, 1), (12, 1.6), (18, 3), (24, 2.4), (30, 5), (36, 4.2), (43, 7.4), (48, 6), (54, 9), (63, 11)], XX)
    if not art:
        far = curve([(0, 2), (12, 1), (20, 1.6), (30, 2.4), (38, 2), (46, 3.4), (52, 4.4), (57, 8), (63, 12)], XX)
    lean = vn(XX - 0.8 * YY, YY * 0 + 1, 3.2, 5)
    T.put((YY < h) & (YY >= h - far), 'fr_hillside', whole(np.where(lean > 0.5, 6.8, 5.8) + 0.12 * (YY - h + far), 2))
    near = curve([(0, 0), (22, 0), (27, 1), (33, 1.6), (40, 3.2), (46, 3), (56, 6), (63, 7)], XX) * (1 if art else .8)
    lean = vn(XX - 0.8 * YY, YY * 0 + 1, 3.6, 9)
    T.put((YY < h) & (YY >= h - near), 'fr_hillside', whole(np.where(lean > 0.55, 5.6, 4.6), 2))


def bay(T, art, p):
    h = PLAN[art]['hor']
    d = YY - h
    n = pvn(XX / 8.0 + 8 * p / BEATS * (1 - 2 * (YY % 2)), YY * 1.0, 8, 3) - 0.5
    T.put(d >= 0, 'fr_softsea', whole(np.interp(d, [0, 2, 8, 24], [6.0, 5.0, 4.3, 3.9]) + 1.0 * n, 2))


# the old town: column, rows above the waterline of the foot, width, height, wall ramp, step, shutters (column, row in the wall)
TOWN = [(4, 11, 4, 4, 'fr_rosewall', 6.6, [(2, 1)]), (9, 10, 3, 5, 'fr_pastelwall', 7.0, [(1, 2)]), (12, 9, 4, 4, 'fr_ochrewall', 6.6, [(1, 1)]),
        (1, 8, 4, 5, 'fr_ochrewall', 6.8, [(1, 1), (2, 3)]), (5, 7, 5, 5, 'fr_pastelwall', 7.4, [(1, 1), (3, 1), (1, 3)]), (10, 6, 4, 6, 'fr_rosewall', 7.0, [(1, 1), (2, 3)]), (14, 5, 4, 5, 'fr_pastelwall', 6.0, [(1, 1)]),
        (-1, 4, 4, 6, 'fr_rosewall', 7.2, [(1, 1), (2, 3)]), (3, 3, 4, 6, 'fr_ochrewall', 7.4, [(1, 1), (1, 3)]), (7, 2, 5, 7, 'fr_rosewall', 6.2, [(1, 1), (3, 1), (3, 4)]), (12, 1, 4, 6, 'fr_ochrewall', 6.0, [(1, 1), (2, 3)]),
        (-3, 0, 3, 4, 'fr_ochrewall', 6.4, [(1, 1)]), (0, 0, 4, 4, 'fr_pastelwall', 7.6, [(1, 1)]), (4, 0, 4, 3, 'fr_rosewall', 7.6, [(2, 1)]), (8, 0, 4, 4, 'fr_pastelwall', 6.6, [(1, 1)])]


def town(T, art):
    x0, foot = (37, 29) if art else (37, 41)
    T.put(box(x0 + 7, foot - 20 if art else foot - 16, x0 + 8, foot - 9), 'fr_ochrewall', np.where(XX == x0 + 7, 7.4, 5.4))      # the tall bell tower with its little round cap
    top = foot - 20 if art else foot - 16
    T.put(box(x0 + 7, top + 2, x0 + 8, top + 2), 'fr_ochrewall', 4.0)
    T.dot(x0 + 7, top, 'fr_brick', 6.0)
    T.dot(x0 + 8, top, 'fr_brick', 4.6)
    T.put(box(x0 + 12, foot - 16 if art else foot - 14, x0 + 13, foot - 9), 'fr_rosewall', np.where(XX == x0 + 12, 7.0, 5.0))
    slope = poly([(x0 - 4, foot + 1), (x0 + 1, foot - 6), (x0 + 13, foot - 11), (x0 + 19, foot - 9), (x0 + 20, foot + 1)])
    T.put(slope, 'fr_volcanograss', whole(4.6 + 1.6 * (vn(XX, YY, 2, 3) - 0.5), 2))      # the green foot of the hill
    for x, up, w, h, name, s, shut in TOWN:
        x, y1 = x0 + x, foot - up
        y0 = y1 - h + 1
        T.put(box(x, y0, x + w - 1, y1), name, s)
        T.put(box(x + w - 1, y0, x + w - 1, y1), name, s - 1.4)
        T.put(box(x, y0 - 1, x + w - 1, y0 - 1), 'fr_brick', np.where(XX < x + w - 1, 6.0, 4.8))
        for a, b in shut:
            T.dot(x + a, y0 + b, 'fr_slate' if (x + b) % 3 else 'fr_stallgreen', 4.0)
    T.put(box(x0 - 5, foot + 1, x0 + 20, foot + 1), 'fr_honeystone', 5.6)       # the quay
    T.put(box(x0 - 9, foot + 1, x0 - 6, foot + 1), 'fr_honeystone', 5.0)


def hillside(T, art):
    """Stepped terraces on the flank that curves round at the right: walls of honey-coloured stone with a sunlit top, each with its strip of grass; every step reaches further out."""
    y0, x0 = (9, 61) if art else (20, 62)
    for k in range(6 if art else 5):
        top = np.round(y0 + 6.6 * k + 0.14 * (63 - XX) + 0.5 * np.sin(XX / 6.0 + 2.0 * k))
        left = x0 - (1, 5, 8, 8, 6, 5)[k]
        on = XX >= left + (YY - top > 3)
        T.put((XX >= left + 1) & (YY >= top - 2) & (YY < top), 'fr_volcanograss', whole(np.where(YY == top - 2, 6.8, 5.4) + 0.8 * (vn(XX, YY, 2.0, k) - 0.5), 2))
        joint = (_hash(np.floor((XX + 5 * k) / 2.0), YY - top, k + 2) > 0.80) & (YY > top)
        T.put(on & (YY >= top), 'fr_honeystone', whole(np.where(YY == top, 8.4, 6.2 - 0.25 * (YY - top)) - 1.4 * joint, 2))
        T.put((XX == left) & (YY > top) & (YY < top + 4), 'fr_honeystone', 7.4)
        T.put(on & (YY >= top + 5), 'fr_volcanograss', 3.0)


def shrub(T, x, y, r, seed, fruit):
    """A small lemon tree far off: a dark crown lit at the upper left, its fruit in one or two uneven groups."""
    on = np.hypot((XX - x) / r, (YY - y) / (r * 0.85)) + 0.6 * (vn(XX, YY, 1.6, seed) - 0.5) < 1
    T.put(on, 'fr_lemonleaf', whole(3.2 - 1.1 * (XX - x) / r - 1.1 * (YY - y) / r, 2))
    for dx, dy, s in fruit:
        T.dot(x + dx, y + dy, 'fr_lemon', s)


F1 = [(-1, 0, 7.4), (0, 0, 6.0), (0, 1, 4.6)]
F2 = [(1, -1, 6.4), (1, 0, 5.0), (-1, 1, 5.6), (-2, 1, 7.0)]
F3 = [(0, 0, 6.6), (1, 0, 5.2)]
F4 = [(-1, -1, 7.0), (0, 1, 5.6), (1, 1, 4.6)]
SHRUBS = {True: [(62, 8, 2.2, 1, F3), (60, 15, 2.2, 2, F1), (63, 22, 2.2, 3, F1), (57, 22, 2.0, 4, F3), (61, 29, 2.3, 5, F2), (63, 36, 2.2, 7, F3)],
          False: [(62, 19, 2.2, 1, F3), (59, 26, 2.2, 2, F1), (63, 33, 2.2, 3, F1), (58, 34, 2.0, 4, F3), (61, 41, 2.2, 5, F1)]}


# ---- the near tree
LEAF = [['ll....', '.lmm..', '..mmmd'], ['....ll', '..mml.', 'dmmm..'], ['.lllm.', 'mmmmmd'], ['.l', 'lm', 'lm', 'md', '.d'], ['l.', 'lm', 'mm', 'dm', 'd.'], ['lll...', '.mmmmd'], ['...lll', 'dmmmm.'], ['.l.', 'lmm', 'lmm', 'mmd', '.d.']]
HANG = [['.ss.', '.ly.', 'lhyd', 'lyyd', 'lyyd', '.yd.', '.t..'], ['..ss', '..ly.', '.lhyd', 'lyyyd', 'lyyd.', '.yd..', 't....'], ['.ss.', '.ly.', 'lyyd', 'lyyd', '.yd.', '..t.']]
LINK = dict(l=('fr_lemon', 7.6), h=('fr_lemon', 9.0), y=('fr_lemon', 6.2), d=('fr_lemon', 4.0), t=('fr_lemon', 4.6), s=('fr_lemonleaf', 6.0))


def leaves(T, on, n, seed, low=2.4, high=5.4):
    ys, xs = np.nonzero(on)
    for i in range(n):
        j = int(_hash(i, 1, seed) * len(xs))
        k = LEAF[int(_hash(i, 2, seed) * len(LEAF))]
        s = low + (high - low) * _hash(i, 3, seed) ** 1.6
        T.sprite(k, xs[j] - 2, ys[j] + 1, dict(l=('fr_lemonleaf', s + 1.6), m=('fr_lemonleaf', s), d=('fr_lemonleaf', s - 1.2)))


TREE = {True: dict(edge=[(0, 27), (3, 25), (7, 20), (12, 18), (17, 17), (26, 17), (32, 16), (42, 15), (51, 14)],
                   fruit=[(2, 3, 0), (8, 5, 1), (15, 4, 0), (21, 1, 2), (0, 13, 1), (5, 10, 0), (13, 14, 2), (0, 28, 2)], over=[(1, 1), (4, 2), (7, 5)]),
        False: dict(edge=[(0, 9), (8, 8), (16, 7.5), (24, 8), (28, 12), (33, 17), (40, 17), (56, 16)],
                    fruit=[(1, 3, 0), (4, 11, 1), (0, 9, 2), (2, 19, 0), (5, 25, 2), (0, 28, 1)], over=[(0, 1), (3, 5), (5, 2)])}


def tree(T, art):
    P = TREE[art]
    old = T.copy()
    e = np.interp(YY, [r for r, _ in P['edge']], [x for _, x in P['edge']])
    on = (XX <= e + 2.4 * (vn(XX, YY, 2.6, 2) - 0.5)) & (YY < PLAN[art]['W'])
    T.put(on, 'fr_lemonleaf', whole(1.4 + 1.2 * (vn(XX, YY, 3.0, 8) - 0.5), 2))
    leaves(T, on, int(on.sum() / 7), 11)
    for x, y, k in P['fruit']:
        foot = y + len(HANG[k]) - 1
        T.sprite(HANG[k], x + 1, foot + 1, dict.fromkeys('lhydt', ('fr_lemonleaf', 0.6)))      # the shade behind it
        T.sprite(HANG[k], x, foot, LINK)
    for i, k in P['over']:                                                  # a leaf lies over the stem end of some
        x, y, _ = P['fruit'][i]
        s = 4.4
        T.sprite(LEAF[k], x - 1, y + 1, dict(l=('fr_lemonleaf', s + 1.6), m=('fr_lemonleaf', s), d=('fr_lemonleaf', s - 1.2)))
    off = (XX >= 19) & (YY >= PLAN[art]['B'] - 2)                           # no twig touches the young picker's hair
    for name in old.names:
        m = off & (old.name == old.index(name))
        T.step[m], T.name[m] = old.step[m], T.index(name)


# ---- the wall in front
def courses(T, on, top, seed, step=5.0):
    """A dry-stone wall: unlike stones in unlike courses, dark joints, the upper left edges in the sun."""
    y, k = top, 0
    while y < N:
        h = 3 + int(_hash(k, 1, seed) * 3)
        x, i = -int(_hash(k, 2, seed) * 6), 0
        while x < N:
            w = 4 + int(_hash(i, k, seed + 3) * 7)
            s = step + 2.6 * (_hash(i, k, seed + 5) - 0.5)
            c = box(x, y, x + w - 2, y + h - 2)
            for a, b, m in ((x, y, 1), (x + w - 2, y + h - 2, 2), (x + w - 2, y, 3)):
                if _hash(i * 3 + m, k, seed) > 0.45:
                    c &= ~((XX == a) & (YY == b))
            if h > 3 and _hash(i, k, seed + 9) > 0.62:                      # two thin ones instead of one
                c &= YY != y + (h - 2 if h > 4 else 1)
            T.put(on & c, 'fr_honeystone', whole(s - 0.18 * (YY - y) + 1.2 * ((YY == y) | (XX == x)) - 1.0 * (XX == x + w - 2), 2))
            x, i = x + w, i + 1
        y, k = y + h, k + 1


def wall(T, art):
    w = PLAN[art]['W']
    T.put(YY >= w, 'fr_honeystone', 2.4)
    courses(T, YY >= w + 3, w + 3, 4)
    T.put(box(0, w, 63, w + 1), 'fr_honeystone', whole(8.4 + 0.8 * (vn(XX, YY, 4, 2) - 0.5), 2))
    for x in (9, 20, 34, 47, 58):
        T.dot(x, w + 1, 'fr_honeystone', 5.0)
    for x, y, r in ((17, w + 5, 1), (40, w + 3, 2), (56, w + 7, 3), (5, w + 10, 2)):      # weeds in the joints
        for dx, dy, s in ((0, 0, 4.0), (-1, 0, 5.0), (1, 1, 3.6), (0, 1, 3.0), (-2, 1, 5.6), (2, 2, 3.4), (-1, 2, 3.0))[:4 + r]:
            T.dot(x + dx, y + dy, 'fr_volcanograss', s)


def crate(T, x0, x1, foot, high, back=False):
    """A slatted crate seen a little from above: a post at each corner, slats between them, dark gaps."""
    top = foot - high + 1
    if back:                                                                # the far side and the dark inside
        T.put(box(x0 + 1, top - 2, x1 - 1, top - 1), 'fr_cratewood', np.where(YY == top - 2, 5.6, 2.0))
        return
    T.put(box(x0, top, x1, foot), 'fr_cratewood', 1.0)
    for k, y in enumerate(range(top, foot, 3)):
        T.put(box(x0, y, x1, y + 1), 'fr_cratewood', whole(np.where(YY == y, 7.4, 6.2) - 0.5 * (k == 1) - 0.8 * (vn(XX, YY * 0 + k, 6, 3) - 0.5), 2))
    for a, b in ((x0, x0 + 1), (x1 - 1, x1)):
        T.put(box(a, top - 1, b, foot), 'fr_cratewood', np.where(XX == a, 8.0, 5.8))


# ---- lemons in the hand
LEMON = [['.lyy.', 'lhyyt', '.yyd.'], ['.yll.', 'tyyyl', '.dyy.'], ['.ll.', 'lyyy', 'yyyd', '.td.'], ['..sss', '.lyys', 'lhyyt', '.yyd.']]


def lemon(T, x, y, k=0):
    """A lemon with its first row at y."""
    r = LEMON[k]
    T.sprite(r, x, y + len(r) - 1, LINK)


def heap(T, items, low=False):
    """Lemons over one another, each with a dark olive edge against the one behind it."""
    for x, y, k in items:
        r = LEMON[k]
        for dx, dy in ((1, 0), (0, 1)) if low else ((0, -1), (1, 0)):
            T.sprite(r, x + dx, y + len(r) - 1 + dy, dict.fromkeys('lhydt', ('fr_lemon', 2.4)))
        lemon(T, x, y, k)


# ---- the cat, 21 columns wide; its paws and tail hang over the rim. g fur, l lit, G shade, k stripes, w white, W its shade, i inside of an ear, p nose, a E eye, e pupil
FACE = {'shut': ['.l...g.', '.li.ig.', 'lggggggG', 'lgggggGG', 'gEEgEEGG', 'gwwpwwGG', '.wwwwWG.'],
        'one': ['.l...g.', '.li.ig.', 'lggggggG', 'lgggggGG', 'gaegEEGG', 'gwwpwwGG', '.wwwwWG.'],
        'on': ['.l...g.', '.li.ig.', 'lggggggG', 'lgggggGG', 'gaegaeGG', 'gwwpwwGG', '.wwwwWG.']}
CATINK = dict(g=('fr_bluecat', 5.4), l=('fr_bluecat', 7.2), G=('fr_bluecat', 3.8), k=('fr_bluecat', 2.6), w=('fr_bluecat', 9.8), W=('fr_bluecat', 8.4), i=('fr_rosewall', 6.0), p=('fr_rosewall', 5.6), a=('fr_lamp', 5.4), e=('fr_hair', 0.0), E=('fr_bluecat', 2.4))
CURL = ['...........lllll.....',
        '........lllggggggl...',
        '.......llgggkggkggg..',
        '......llggggkggkgggG.',
        '......lgggggggggggGG.',
        '......gggggggggggGGG.',
        '......ggggggggggGGGG.',
        '......gGGgggggGGGGGG.']
TAIL = ['.....gg', '....gkG', '....gG.', '....kG.', '...gG..', '...kG..']
RISE = ['................ll...',
        '..........llllgggggl.',
        '.......lllgggkggkgggg',
        '.....llggggggkggkgggG',
        '.....lggggggggggggggG',
        '.....gggggggggggggGGG',
        '.....ggggggggggggGGGG',
        '......ggggggggggGGGG.',
        '......gGGgggggGGGGGG.']
STRETCH = ['...............gk....',
           '...............kg....',
           '...............gg....',
           '...............ggll..',
           '.............llggggl.',
           '...........llggkgkggG',
           '.........llggkggkgggG',
           '.......llgggggggggggG',
           '.....llgggggggggggGGG',
           '.....ggggggggggGGgGGG',
           '......gggGGGGGG..gGGG',
           '......gGG........gGGG']
STAND = ['..................gk.',
         '..................kg.',
         '..................gg.',
         '..................kg.',
         '.................gg..',
         '.....llllllllllllgg..',
         '.....lggkgkgggkgkggG.',
         '.....gggkgkgggkgkggG.',
         '.....gggggggggggggGG.',
         '.....gggggggggggGGGG.',
         '.....ggggGGGGGGggGGG.',
         '.....gwG.......ggGG..',
         '.....gwG.......ggGG..']
BACK = ['......l......g.......',
        '......lg....gg.......',
        '......lgg..ggG.......',
        '......lgggggggG......',
        '......lgggggggG......',
        '......lggggggGG......',
        '.......GGGGGGG.......',
        '.....lllgggggggG.....',
        '....llgkgggggkggG....',
        '...llggkgggggkgggG...',
        '...lgggkgggggkggGG...',
        '...lggggggggggggGG...',
        '...ggggggggggggGGG...',
        '...gggggggggggGGGG...']


def cat(T, art, p, front):
    """The cat in the crate; front False: what is inside it, True: what hangs over the rim."""
    w, at = PLAN[art]['W'], CAT_AT[p]
    x, rim = 41, w - 10
    ink = CATINK if art else dict(CATINK, i=('fr_bluecat', 4.0))            # on the face the ears stand against pink houses
    def face(kind, dx, dy):
        T.sprite(FACE[kind], x + dx, rim + dy, ink)
    if not front:
        body = dict(sleep=CURL, eye=CURL, head=CURL, paw=CURL, push=CURL, down=RISE, rise=RISE, stretch=STRETCH, left=STAND, right=STAND, back=BACK)[at]
        T.sprite(body, x, rim + 1, CATINK, flip=at == 'right')
        if at in ('right',):
            T.sprite(['..g.g..', '.gg.lg.', 'Ggggggl', 'GGggggl', 'GGggggg', 'GGgggww', '.Gggwww'], x + 12, rim - 3, CATINK)
        if at == 'left':
            face('on', 1, -3)
        return
    if at in ('sleep', 'eye'):
        face('one' if at == 'eye' else 'shut', 0, 1)
        T.sprite(['www', 'www', 'wWw'], x + 9, rim + 3, CATINK)
        T.sprite(TAIL, x + 13, rim + 5, CATINK)
    if at in ('head', 'paw', 'push', 'down', 'rise'):
        face('shut' if at == 'down' else 'on', -1 if at == 'push' else 0, -2 if at != 'down' else 0)
        T.sprite(TAIL, x + 13, rim + 5, CATINK)
    if at == 'back':
        T.sprite(['ggg..', '.ggg.', '..kkG', '..ggG', '...kG', '..gG.'], x + 8, rim + 4, CATINK)
    if at == 'stretch':
        face('shut', -1, 0)
        T.sprite(['wwwggg', 'WwwGGG'], x - 4, rim + 2, CATINK)
    if at == 'paw':
        T.sprite(['..ggg', 'wwggg', 'wWwG.'], x - 1, rim + 1, CATINK)
    if at == 'push':
        T.sprite(['...ggg', 'wwwggg', 'wWwGG.'], x - 5, rim + 1, CATINK)


# ---- the pickers
def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


WHO = {'a': dict(skin=3.0, cloth=('fr_petrol', 4.6), cuff=('fr_petrol', 2.6)), 'b': dict(skin=6.2, cloth=('fr_mintwool', 6.4), cuff=('fr_mintwool', 8.0))}


def skin(v):
    return dict(s=('fr_skin', v), l=('fr_skin', v + 0.7), S=('fr_skin', v - 0.8), n=('fr_skin', v + 1.0), m=('fr_skin', v - 1.6), c=('fr_skin', v - 0.8), d=('fr_skin', v - 1.6), e=('fr_hair', 0.0))


INK = {'a': dict(skin(3.4), h=('fr_hair', 0.6), H=('fr_hair', 1.8)), 'b': dict(skin(6.4), h=('fr_steel', 7.0), H=('fr_steel', 5.4), r=('fr_cloth_red', 4.4))}
HEAD = {'a': {'side': ['...hhhhh...',
                       '..hhHhhhh..',
                       '.hhhhhhhhh.',
                       '.hhHhhhhhs.',
                       '.hhhhhssss.',
                       '..hhsssssl.',
                       '..hSSsssel.',
                       '...Sssssssn',
                       '...sssssss.',
                       '...sssssss.',
                       '...sssssss.',
                       '....sssss..',
                       '....ssss...'],
              'front': ['...hhhhh...',
                        '..hhHhhhh..',
                        '.hhhhhhHhh.',
                        '.hhhhhhhhh.',
                        '.hhssssshh.',
                        '.hsssssssh.',
                        '.Ssesssess.',
                        '.Sssslssss.',
                        '..sssssss..',
                        '..sssssss..',
                        '..sssssss..',
                        '...sssss...',
                        '....sss....']},
        'b': {'side': ['...hhhh....',
                       '..hhhhhhh..',
                       '.hhHHhhhhh.',
                       '.hhhhHHhss.',
                       '.hHHhhssss.',
                       '.hhhHssssl.',
                       '.hHhSsssel.',
                       '.hHhsssssSn',
                       '..HHssssss.',
                       '..hhssssss.',
                       '..hH.sssss.',
                       '.....ssss..'],
              'front': ['...hhhhh...',
                        '..hhhHhhh..',
                        '.hHhhHhhHh.',
                        '.hhhhshhhh.',
                        '.hhssssshh.',
                        '.Hsssssssh.',
                        '.hsesssesh.',
                        '.hssslsssh.',
                        '..sssssss..',
                        '..sssssss..',
                        '..sssssss..',
                        '...sssss...']}}


def head(T, who, x, y, kind, eye='on', mood='flat'):
    left = kind == 'left'
    rows = [list(r) for r in HEAD[who]['side' if left else kind]]
    n = len(rows)
    i, j = next((i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == 'e')
    if kind != 'front':
        if eye == 'down':
            rows[j][i], rows[j + 1][i] = 'd', 'e'
        if eye == 'shut':
            rows[j][i] = rows[j][i - 1] = 'd'
        rows[j + 3][9] = 'm'
        if mood == 'glad':
            rows[j + 3][8], rows[j + 2][7] = 'm', 'c'
    else:
        if eye == 'shut':
            for k, c in enumerate(rows[j]):
                rows[j][k] = 'd' if c == 'e' else c
        for k in (4, 5, 6):
            rows[j + 3][k] = 'm' if k == 5 else 'c'
    T.sprite([''.join(r) for r in rows], x, y + n - 1, INK[who], flip=left)


def limb(T, who, a, b, c, hand=True):
    """A sleeve from shoulder a over elbow b to wrist c, a cuff and a hand."""
    name, v = WHO[who]['cloth']
    a, b, c = (np.array(q, float) for q in (a, b, c))
    sl = thick(a, b, 2.1, 1.9) | thick(b, c, 1.9, 1.6)
    T.put(sl, name, v)
    T.lift(sl & ~shifted(sl, 0, 1), 0.9)
    T.lift(sl & ~shifted(sl, 0, -1), -1.0)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d, c, 1.6, 1.6), *WHO[who]['cuff'])
    if hand:
        q = c + d * 2.4
        on = thick(q - d * 0.6, q + d * 0.5, 1.4, 1.3)
        T.put(on, 'fr_skin', WHO[who]['skin'] + (0.6 if who == 'a' else 0))
        T.lift(on & ~shifted(on, 0, 1), 0.7)
        return q


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v + 0.8 * (on & ~shifted(on, 1, 0)) - 0.8 * (on & ~shifted(on, -1, 0)) + 0.6 * (on & ~shifted(on, 0, 1)), 2))
    return on


# the armful, from the bottom up: column, rows above the wall, drawing. The last two are the ones that travel
PILE = [(23, 11, 1), (29, 10, 0), (19, 8, 0), (26, 8, 0), (22, 6, 1), (30, 6, 0), (25, 13, 3)]


def held(p):
    """How many lemons lie on the arm."""
    n = 7
    for q, d in ((8, -1), (13, -1), (24, 1), (27, 1)):
        n += d * (p >= q)
    return n


ARM = dict(a=9.0, b=8.0)                     # the length of each of an arm's two bones, shoulder to elbow and elbow to the middle of the hand


def joint(who, a, c, side=1):
    """The elbow between the shoulder a and the middle of the hand c, both bones of one length; side 1 bends it below a reach to the right."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    far = max(np.hypot(dx, dy), 0.1)
    assert far <= 2 * ARM[who], f'{who}: a hand {far:.1f} away'
    out = side * np.sqrt(ARM[who] ** 2 - far ** 2 / 4) / far
    return (a[0] + c[0]) / 2 - dy * out, (a[1] + c[1]) / 2 + dx * out


def reach(T, who, a, c, side=1, hand=True, thumb=None, part='all'):
    """An arm of the person's one length from the shoulder a to the middle of the hand c, the thumb a pixel at `thumb` from it. part: 'upper' or 'fore' alone, so that something can lie between them."""
    a, c = np.array(a, float), np.array(c, float)
    e = np.array(joint(who, a, c, side))
    d = (c - e) / np.hypot(*(c - e))
    if part == 'upper':
        name, v = WHO[who]['cloth']
        T.put(thick(a, e, 2.1, 1.9), name, v)
        return
    limb(T, who, e if part == 'fore' else a, e, c - d * 2.4, hand)
    if thumb:
        T.dot(np.floor(c[0] + thumb[0] + 0.5), np.floor(c[1] + thumb[1] + 0.5), 'fr_skin', WHO[who]['skin'] + (1.2 if who == 'a' else 0.8))


LEAN = dict(lay1=1, reach2=2, lay2=4)
# the middle of the picker's near hand in each pose: column, row against the wall; it touches the lemon of loose()
GRIP = dict(pick=(29.5, -11.5), home=(29.5, -11.5), reach1=(32.5, -15.5), lay1=(34.5, -11.5), reach2=(37, -20), lay2=(44, -16), open=(34, -7), catch=(34, -7))


def picker(T, art, p):
    B, w, at = PLAN[art]['B'], PLAN[art]['W'], A_AT[p]
    name, v = WHO['a']['cloth']
    dx = LEAN.get(at, 0) if p != 17 else 1
    body(T, [(22 + dx, B + 13), (29 + dx, B + 13), (32 + dx, B + 16), (33, w - 1), (18, w - 1), (19, B + 16)], name, v)
    T.put(poly([(25 + dx, B + 12), (30 + dx, B + 12), (31 + dx, B + 17), (31, B + 21), (28 + dx, B + 17)]), 'fr_cloth_white', 7.0)       # the pale shirt under it
    kind, eye = dict(front=('front', 'on'), left=('left', 'on')).get(at, ('side', 'down' if at in ('pick', 'home', 'lay1', 'catch', 'look') else 'on'))
    head(T, 'a', 21 + dx, B + (1 if at in ('lay1', 'lay2') else 0), kind, eye, 'glad' if p >= 27 else 'flat')
    s = (24 + dx, B + 17)
    was = T.copy()
    far, under = (31, B + 17), (24, w - 2.5)                                 # the far arm goes round the armful from the front and under it, the hand on this side
    rest = at in ('look', 'front', 'left')
    if rest:                                                                # both arms under the armful, the far one behind the near one
        reach(T, 'a', far, (24, w - 5), -1)
        reach(T, 'a', s, (32, w - 2.5), 1, part='upper')
    else:
        reach(T, 'a', far, under, -1, part='upper')
    pile = ~T.isa('fr_lemon', 'fr_lemonleaf')
    heap(T, [(x, w - up, k) for x, up, k in PILE[:held(p)]])
    pile &= T.isa('fr_lemon', 'fr_lemonleaf')
    if rest:
        reach(T, 'a', s, (32, w - 2.5), 1, part='fore', thumb=(1, -2))
    else:
        x, y = GRIP[at]
        reach(T, 'a', far, under, -1, part='fore')
        reach(T, 'a', s, (x, w + y), 1)
    specks(T, pile, name, v - 0.8)
    keep(T, was, YY >= w)                                                   # they stand behind the wall


def thumb(T, art, p):
    """The thumb of the picker's near hand, over the edge of the lemon it holds."""
    if A_AT[p] in GRIP:
        x, y = GRIP[A_AT[p]]
        dx, dy = (0, -2) if A_AT[p] in ('pick', 'home', 'open', 'catch') else (1, -1)
        T.dot(np.floor(x + dx + 0.5), np.floor(PLAN[art]['W'] + y + dy + 0.5), 'fr_skin', 4.4)


def keep(T, was, on):
    """Put back what was there before, where `on`."""
    for i, n in enumerate(was.names):
        T.put(on & (was.name == i), n, was.step)


def specks(T, pile, name, v):
    """Scraps of the armful of fewer than seven pixels, seen in the crook of an arm, become sleeve."""
    left = pile & T.isa('fr_lemon', 'fr_lemonleaf')
    while left.any():
        one = np.zeros_like(left)
        one[tuple(np.argwhere(left)[0])] = True
        for _ in range(60):
            one |= (shifted(one, 1, 0) | shifted(one, -1, 0) | shifted(one, 0, 1) | shifted(one, 0, -1)) & left
        if one.sum() < 7:
            T.put(one, name, v)
        left &= ~one


def rests(art, at):
    """The second picker's arms: shoulder, middle of the hand, side of the elbow, thumb, and whether the hand lies on the crate's rim."""
    B, w = PLAN[art]['B'] + 2, PLAN[art]['W']
    if at in ('shrug', 'half'):
        up, r = (-1, 2) if at == 'half' else (-2, 0)
        return [((13, B + 16 + up), (17.5, B + 13 + r), 1, (-2, 0), False), ((3, B + 16 + up), (0.5, B + 13 + r), -1, (2, 0), False)]
    right = ((13, B + 16), (7.5, w - 7), -1, (0, -2), True)
    if at == 'chin':                                                        # one hand under the chin, that elbow on the other arm
        return [right, ((3, B + 17), (11, B + 13.5), 1, (1, -2), False)]
    return [((3, B + 16), (9.5, w - 7), 1, (0, -2), True), right]


def second(T, art, p, front):
    B, w, at = PLAN[art]['B'] + 2, PLAN[art]['W'], B_AT[p]
    name, v = WHO['b']['cloth']
    up = dict(half=-1, shrug=-2).get(at, 0)
    if not front:
        body(T, [(5, B + 12 + up), (11, B + 12 + up), (15, B + 15 + up), (16, w - 1), (0, w - 1), (1, B + 15 + up)], name, v)
        T.put(box(3, B + 20, 14, w - 1), 'fr_cloth_plum', whole(2.6 - 0.8 * (XX > 12), 2))      # the apron
        kind, eye, mood = dict(half=('front', 'on', 'flat'), shrug=('front', 'shut', 'flat'), glad=('side', 'on', 'glad'), chin=('side', 'on', 'glad')).get(at, ('side', 'on', 'flat'))
        was = T.copy()
        for a, c, side, _, _ in rests(art, at):
            reach(T, 'b', a, c, side, part='upper')
        keep(T, was, YY >= w)
        head(T, 'b', 3, B + (1 if at in ('shrug', 'chin') else 0), kind, eye, mood)
        return
    was, crate_ = T.copy(), box(1, w - 6, 17, w - 1)                          # what is behind the crate or the wall is not seen
    for a, c, side, tip, _ in rests(art, at):
        reach(T, 'b', a, c, side, thumb=tip, part='fore')
    for _, c, _, _, rim in rests(art, at):
        if rim:
            crate_ &= ~((np.hypot(XX - c[0], YY - c[1]) <= 1.7) & T.isa('fr_skin'))
    keep(T, was, crate_ | (YY >= w))
    for k in range(9):                                                      # the plait, forward over her shoulder
        x = 4 + (k % 4 in (1, 2))
        T.put(box(x, B + 11 + k, x + 1, B + 11 + k), 'fr_steel', 7.4 if k % 2 else 5.4)
    T.put(box(4, B + 20, 5, B + 20), 'fr_cloth_red', 4.6)


def loose(p, art):
    """Where the two travelling lemons are when they are not on the arm: column, row, drawing."""
    w = PLAN[art]['W']
    out = []
    one = {8: (30, -15, 3), 9: (34, -18, 3), 10: (36, -14, 3), 20: (36, -14, 3), 21: (34, -14, 3), 22: (33, -11, 3), 23: (30, -15, 3)}
    for q in range(11, 20):
        one[q] = one[10]
    two = {13: (30, -15, 0), 14: (38, -22, 0), 15: (46, -18, 0), 23: (47, -18, 0), 24: (41, -19, 1), 25: (34, -12, 2), 26: (30, -15, 0)}
    for q in range(16, 23):
        two[q] = two[15]
    for d in (one, two):
        if p in d:
            x, y, k = d[p]
            out.append((x, w + y, k))
    return out


def full(T, art):
    """The second picker's crate, heaped."""
    w = PLAN[art]['W']
    crate(T, 1, 17, w - 1, 6, back=True)
    rows = ['....lyy........',
              '...lhyyt..lyy..',
              '.lyydyydslhyyt.',
              'lhyyylyysdyyyd.',
              'lyyydhyyytdlyyl',
              '.yydlyyydlhyyyy']
    T.sprite(rows if art else rows[1:], 2, w - 7, dict(LINK, d=('fr_lemon', 3.0)))
    crate(T, 1, 17, w - 1, 6)


def scene(p, art):
    p %= BEATS
    T = Tones()
    w = PLAN[art]['W']
    sky(T, art)
    bay(T, art, p)
    town(T, art)
    hillside(T, art)
    for s in SHRUBS[art]:
        shrub(T, *s)
    tree(T, art)
    wall(T, art)
    second(T, art, p, False)
    crate(T, 36, 62, w, 9, back=True)
    cat(T, art, p, False)
    picker(T, art, p)
    for x, y, k in loose(p, art):
        lemon(T, x, y, k)
    thumb(T, art, p)
    full(T, art)
    crate(T, 36, 62, w, 9)
    cat(T, art, p, True)
    second(T, art, p, True)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lemon terraces')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('fr_azursky', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
