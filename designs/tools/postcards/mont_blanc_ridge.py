"""mont-blanc-ridge: three roped skiers step down a snow ridge below Mont Blanc at sunrise, and a chough walks along their rope to the bread in a pocket; France, for a 64x64 LED panel.

The picture. A sharp snow crest falls steeply from the upper right to the lower left and drops away in blue on both sides. Three people go down it on foot, tied to one rope, skis upright on their packs, a pole planted before each: the nearest is the largest. Behind them stand needles of red-brown granite, their tops pink in the first sun, and farther off the broad white dome of
Mont Blanc, its left flank lit. A pale valley of ice lies far below. The sky is clear, steel blue above and duck egg green low down.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A chough has landed on the rope between the first two: the rope sags to a corner and the line stands still. The bird looks down the rope at the bread that shows in the first skier's pack, walks to it, step by step, and stands there. The skier looks round; the bird looks the other way, all innocence. The skier
looks at the boots again; the bird takes the bread, leans back and drops off the ridge with it, upside down, and another tumbles after it. All three people look down where they went. The line sets off again, one careful foot at a time, eyes on the boots. So nobody sees the thief come up with its bread, or another chough take hold of its tail; it opens its bill to complain, and the loaf falls back into the pocket it came from.

How the loop closes. Everything that leaves comes back in view: the loaf falls down the open air into the pocket, and the thief circles once, comes down and lands on the rope again, which stops the line for the next round. The ridge under the boots has bumps, a lip and runnels that come round again after 32 paces, which is just how far the line walks in a loop. The people keep their places on the panel.

The light. The sun stands low at the left, outside the picture. Light comes down the needles from their tips, a row at a time, and goes back up the same way while a bank of cloud on the horizon takes the sun from below; that is why the highest rock loses it last. It is lowest while the bird is on the rope.

The face. Clock and date stand on plain dawn sky in the dark text pair. The tall needle keeps to columns 0 to 9 beside them; the others, the dome and the birds stay below row 28. Only two birds fly there. The ridge is less steep, so that the sky stays free.

Facts, from written sources (the Pistehors page on skiing the Vallee Blanche, and the Wikipedia articles on the alpine chough and the Grand Capucin). The way into the White Valley starts down a narrow snow arete below the Aiguille du Midi; both its faces fall away at about 40 degrees, one of them some 2000 m towards Chamonix. Parties go down roped, skis on the pack; crampons are advised.
The Grand Capucin, a needle of reddish granite, is 3838 m high; Mont Blanc is about 4806 m. The alpine chough is 37 to 39 cm long, 75 to 85 cm across the wings, glossy black with a short yellow bill and red legs, an acrobat in the wind that comes to people for food.

Sizes. The first skier is 19 px from boots to helmet, the second 17, the third 14: about 10, 9 and 8 px to the metre. The skis are 16, 14 and 12 px, about 1.6 m. The bird on the rope is 10 px long, in flight 14; the two far ones are 9.

Where it departs from them. A chough at the first skier's scale would be 4 px: it is drawn 2.5 times too large on the rope, so that it can act, and more in flight. The needles stand closer to the ridge, and closer together, than any seen from it. No cable car station, no fixed ropes and no other parties are shown. The skiers wear no crampons that one could see. A bird that takes bread from a pack is a tale; nobody feeds it.

New here: the ramps fr_alpdawn, fr_needle, fr_needlesun, fr_domeblue, fr_domesun, fr_ridgeblue, fr_crestsun and fr_chough; the helpers `skier`, `chough`, `rope`, `needles`, `dome`, `ridge`, `along`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mont-blanc-ridge'
FRAMES, SPEED = 48, 200
META = {"title": "The White Valley", "category": "nature",
        "description": "Sunrise below Mont Blanc: three roped skiers step down a snow ridge, all eyes on their boots, until a chough lands on the rope and walks along it to somebody's breakfast. "
                       "#montblanc #chough #pixelart"}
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
    'fr_alpdawn': pk.make_ramp(['#2C4A80', '#4E78A8', '#7CA6C0', '#AACABF', '#E4DCB8', '#FFD9B0']),
    'fr_needle': pk.make_ramp(['#221C36', '#40324C', '#66505E', '#90686C', '#B8958E', '#E2CAB8']),
    'fr_needlesun': pk.make_ramp(['#7A3C50', '#B0525A', '#DE7468', '#F69884', '#FFBEA2', '#FFE2C6']),
    'fr_domeblue': pk.make_ramp(['#44609A', '#6482B4', '#8AA6CC', '#AEC4DC', '#D0DEEA', '#F2F4F2']),
    'fr_domesun': pk.make_ramp(['#9A8CB8', '#C8A2BC', '#EDB8B4', '#FBD0B8', '#FFE4CA', '#FFF6E4']),
    'fr_ridgeblue': pk.make_ramp(['#22407C', '#3E609E', '#6286BC', '#8CACD4', '#BCD0E8', '#EEF0F4']),
    'fr_crestsun': pk.make_ramp(['#7E86BC', '#B2A0C6', '#E2B6BE', '#F8CEB6', '#FFE4C4', '#FFF6E2']),
    'fr_chough': pk.make_ramp(['#0C0C1C', '#181A30', '#2A3050', '#485880', '#7C94B8', '#B8CCE0']),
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
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_alpdawn', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night',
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


# ---- the three skiers, drawn looking left, the way they go down. Column 4 of every row is the middle of the hips.
# Letters of the heads: H h d helmet, lit to shaded; g strap of the goggles; n hair; f lit front of the face, s skin, t nose, c shaded cheek, e eye, m mouth
HEADS = {
    'first': {'ahead': '''
..HHhh...
.HHHhhhd.
.HHhhhhd.
.ggggggd.
.fsssnn..
.fessnn..
tfsscnn..
.msscn...
..fcc....''', 'down': '''
..HHhh...
.HHHhhhd.
gggghhhd.
.fssgggd.
.fessnn..
tfsscnn..
.msscnn..
..fcc....'''},
    'second': {'ahead': '''
..HHhh...
.HHHhhhd.
.gggggggn
.fsssnnnn
.fessnn.n
tfsscn..n
..msc....''', 'down': '''
..HHhh...
.HHHhhhdn
gggghhhnn
.fssggn.n
.fessnn.n
tfsscn...
..msc....'''},
    'third': {'ahead': '''
..HHhd...
.HHhhhd..
.Hhhhhd..
.fsssnn..
.fessnn..
tfsscn...
..msc....''', 'down': '''
..HHhd...
.HHhhhd..
.Hhhhhd..
.fesshd..
tfsscnn..
..msc....'''},
}
# Letters of the bodies: J j d jacket, lit to shaded; a strap; l P p pack: lid, body, shade; z pocket
TRUNK = {
    'first': '''
..jjadllll...
.jjjadPPPPz..
.jjjadPPPPzz.
.jjjadPPPPzz.
..jjjdPPPpzz.
..jjjdpppp...''',
    'second': '''
..jjadlll..
.jjjadPPPp.
.jjjadPPPp.
..jjjdPPPp.
..jjjdppp..''',
    'third': '''
..Jjdll..
.JjjdPPp.
.JjjdPPp.
..Jjdpp..''',
}
LEG = {'first': 5, 'second': 5, 'third': 4}
# the two skis stand side by side on the pack: column, rows they rise above the shoulders, rows they reach down the pack
SKIS = {'first': (7, 11, 4), 'second': (7, 10, 3), 'third': (5, 9, 2)}
INK = {
    'first': dict(H=('fr_paint_cream', 8.0), h=('fr_paint_cream', 6.0), d=('fr_paint_cream', 3.6), g=('fr_shutter_black', 2.6), n=('fr_hair', 0.4), s=('fr_skin', 3.6), f=('fr_skin', 4.6), t=('fr_skin', 5.2), c=('fr_skin', 2.7), e=('fr_hair', 0.0), m=('fr_skin', 2.4),
                  J=('fr_paint_red', 6.8), j=('fr_paint_red', 4.6), a=('fr_paint_red', 2.6), l=('fr_denim', 4.6), P=('fr_denim', 3.0), p=('fr_denim', 1.8), z=('fr_denim', 4.0), K=('fr_cloth_plum', 4.0), k=('fr_cloth_plum', 2.4), b=('fr_shutter_black', 2.0), B=('fr_shutter_black', 3.4),
                  G=('fr_wool', 7.0), x=('fr_mimosa', 7.0), X=('fr_mimosa', 4.6)),
    'second': dict(H=('fr_cloth_teal', 7.4), h=('fr_cloth_teal', 5.6), d=('fr_cloth_teal', 3.6), g=('fr_shutter_black', 2.6), n=('fr_hair', 1.8), s=('fr_skin', 5.4), f=('fr_skin', 6.2), t=('fr_skin', 6.4), c=('fr_skin', 4.4), e=('fr_hair', 0.0), m=('fr_skin', 3.6),
                   J=('fr_mimosa', 6.0), j=('fr_mimosa', 3.8), a=('fr_mimosa', 2.0), l=('fr_paint_green', 5.6), P=('fr_paint_green', 4.0), p=('fr_paint_green', 2.6), K=('fr_brick', 4.4), k=('fr_brick', 2.8), b=('fr_shutter_black', 2.0), B=('fr_shutter_black', 3.4),
                   G=('fr_paint_blue', 3.0), x=('fr_cloth_plum', 6.6), X=('fr_cloth_plum', 4.4)),
    'third': dict(H=('fr_paint_red', 6.4), h=('fr_paint_red', 5.0), d=('fr_paint_red', 3.2), n=('fr_cloth_rust', 3.0), s=('fr_skin', 8.2), f=('fr_skin', 8.9), t=('fr_skin', 9.0), c=('fr_skin', 7.0), e=('fr_hair', 0.0), m=('fr_skin', 5.8),
                  J=('fr_cloth_green', 6.6), j=('fr_cloth_green', 4.4), l=('fr_wool', 6.6), P=('fr_wool', 5.0), p=('fr_wool', 3.4), K=('fr_denim', 4.0), k=('fr_denim', 2.6), b=('fr_shutter_black', 2.0), B=('fr_shutter_black', 3.4),
                  G=('fr_shutter_black', 3.4), x=('fr_cloth_teal', 7.4), X=('fr_cloth_teal', 5.2)),
}
for ink_ in INK.values():
    ink_.setdefault('d', ink_['j'])
ROPE = ('fr_paint_red', 3.0)


def thick(H, pts, ink, wide=2):
    """A sleeve or trouser leg along the points, `wide` pixels across."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for w in range(wide):
                if abs(x1 - x0) > abs(y1 - y0) + 0.5:
                    H.dot(np.floor(x + 0.5), np.floor(y + 0.5) + w, *ink)
                else:
                    H.dot(np.floor(x + 0.5) + w, np.floor(y + 0.5), *ink)


# where a boot is through its four poses, in columns from the hip and rows above the snow: set down ahead, under, behind, lifted
GAIT = [(-3, 0), (-1, 0), (1, 0), (-3, 2)]


def skier(H, who, x, foot, step, head='down', lean=0, ground=None, hold=0):
    """One skier, the middle of the hips at column x, standing on row `foot`. step: the pose of the near boot's gait (the far one is two poses on); ground(dx): rows the snow lies lower than under the hips;
    lean: columns the shoulders come forward (left); hold: rows the front hand is raised."""
    ink = INK[who]
    x, foot = int(round(x)), int(round(foot))
    n = LEG[who]
    hip = foot - n
    small = who == 'third'
    for q, far in ((step + 2, True), (step, False)):
        dx, up = GAIT[q % 4]
        if small and dx == -3:
            dx = -2
        fy = foot + int(ground(dx) if ground else 0) - (1 if up and small else up)
        fx = x + dx
        thick(H, [(x, hip + 1), ((x + fx) / 2 - (1.0 if up else 0.4), (hip + fy) / 2), (fx, fy - 1)], ink['k' if far else 'K'], 2)
        for i in range(3):
            H.dot(fx - 1 + i, fy, *ink['b' if far else 'B'])
    trunk = TRUNK[who].strip('\n').split('\n')
    top = hip - len(trunk) + 1
    slant = [int(round(-lean * (len(trunk) - 1 - j) / (len(trunk) - 1))) for j in range(len(trunk))]
    col, rise, down = SKIS[who]
    for r in range(top - rise, top):                                      # what of the skis stands above the pack
        for i in (0, 1):
            H.dot(x - 4 + col + i + slant[0], r, *ink['xX'[i]])
    H.dot(x - 4 + col + slant[0], top - rise - 1, *ink['x'])
    for j, row in enumerate(trunk):
        for i, ch in enumerate(row):
            if ch in ink:
                H.dot(x - 4 + i + slant[j], top + j, *ink[ch])
    for j in range(down):
        for i in (0, 1):
            H.dot(x - 4 + col + i + slant[j], top + j, *ink['xX'[i]])
    skull = HEADS[who][{'back': 'ahead', 'low': 'down'}.get(head, head)].strip('\n').split('\n')
    if head in ('back', 'low'):                                             # turned round, over the pack
        skull = [row[7::-1] for row in skull]
    for j, row in enumerate(skull):
        for i, ch in enumerate(row):
            if ch in ink:
                H.dot(x - 4 + i + slant[0] - (head in ('back', 'low')), top - len(skull) + j, *ink[ch])
    # the near arm: down and forward to a pole that stands in the snow before the boots
    sx, sy = x - 2 + slant[1], top + 1
    swing = (0, 1, 1, 0)[step % 4]                                          # the pole stands still in the snow while they pass it, then goes ahead again
    hx, hy = x - (5 if small else 6) - lean + swing, top + (3 if small else 4) - hold
    low = foot + int(ground(hx - x - 1) if ground else 0)
    for r in range(hy, low + 1):
        H.dot(hx - (1 if r > hy + 2 else 0), r, 'fr_slate', 2.6)
    thick(H, [(sx + 1, sy), (sx + 1, sy + (1 if small else 2)), (hx + 2, hy)], (ink['J'][0], ink['J'][1] + 0.4), 1 if small else 2)
    H.dot(hx + 1, hy, *ink['G'])
    H.dot(hx, hy, *ink['G'])
    if not small:
        H.dot(hx + 1, hy - 1, *ink['G'])
        H.dot(hx, hy - 1, *ink['G'])
    return top, hip


def bread(H, x, y, tilt=0):
    """A torn end of a loaf, three by three: golden crust, pale crumb. (x, y): its middle."""
    rows = ('.Cc', 'CcC', 'Cww') if tilt % 2 == 0 else ('cC.', 'CcC', 'wwC')
    H.sprite(rows, x - 1, y + 1, dict(C=('fr_crepe', 3.0), c=('fr_crepe', 5.0), w=('fr_crepe', 8.6)))


# ---- the choughs, drawn looking left. k black, K sheen, f far wing, y bill, r leg, e eye
CHOUGH = {
    'stand': '''
..kk.....
yykek....
.ykkkk...
..kkKKkk.
..kkkKKkk
...kkkkkkk
....r.r.kk
....r.r...''',
    'walk': '''
..kk.....
yykek....
.ykkkk...
..kkKKkk.
..kkkKKkk
...kkkkkkk
...r...rkk
..r....r..''',
    'peer': '''
..........
..........
..kkkkk...
.kkkKKkk..
yykekkKKkk
.y.kkkkkkk
....r.r.kk
....r.r...''',
    'away': '''
....kk....
....ekkyy.
...kkkky..
..kkKKkk..
..kkkKKkk.
...kkkkkkk
....r.r.kk
....r.r...''',
    'grab': '''
...kk.....
yykekk....
.ykkkkkk..
..kkKKKKk.
...kkkkkkk
....kkkkkk
....r.r.kk
....r.r...''',
    'pull': '''
........K.K.
..kk...KKK..
yykek.KKKK..
.ykkkkKKK...
...kkkkkk...
....kkkkkkk.
...rr.rr.kkk
..r..r......''',
    'land': '''
.........K.K.
.ff....KKKKK.
.fff..KKKKK..
..fffKKKK....
yykkkKKK.....
.ykkkkkkkk...
...kkkkk.kkk.
...rr.rr...k.''',
    'soar': '''
.........K.K.K
....f...KKKKK.
...fff.KKKKK..
...ffffKKKK...
.kk.ffkKKK....
yykekkkkk.....
.ykkkkkkkkk...
....kkkr.kkkk.
..........kkk.''',
    'squawk': '''
.........K.K.K
....f...KKKKK.
...fff.KKKKK..
.y.ffffKKKK...
..ykffkKKKK...
..kkekkkk.....
yykkkkkkkkkk..
.....r.r.kkkkk''',
    'beat': '''
.kk...........
yykekkk.......
.ykkkkkkkkk...
...ffKKKKkkkk.
..ff.KKKKK.kkk
..f...KKKKK...
.......KK.KK..
........K..K..''',
    'dive': '''
........kkk
.....KKkkk.
...KKKkkk..
..KKKkkk...
..KKkkk....
..kkkk.....
.kkkk......
.ykk.......
yy.........''',
    'tumble': '''
.......r.r....
kk....r.r.....
kkkk.kkkkkk...
..kkkkkkkkkkyy
...KKKKk.kk.y.
..KKKK..ff....
.KKKK...fff...
.K.K.....f....''',
    # the two farther off
    'far_soar': '''
......K.K
.f..KKKK.
..ffKKK..
ykkkkk...
..kkkkkk.
......kkk''',
    'far_beat': '''
ykkk.....
.kkkkkkk.
..fkKK.kk
..f.KKK..
.....K.K.''',
    'far_tumble': '''
...r.r...
kk.kkk...
.kkkkkkk.
...KK.kky
..KKK.f..
..K.K.f..''',
    'far_dive': '''
.....kk
..KKkk.
.KKkk..
.kkk...
kkk....
yk.....''',
}
BLACK = dict(k=('fr_chough', 1.6), K=('fr_chough', 4.2), f=('fr_chough', 5.8), y=('fr_paint_yellow', 6.4), r=('fr_paint_red', 5.6), e=('fr_chough', 8.6))
MOUTH = {'stand': (-1, 2), 'walk': (-1, 2), 'pull': (-1, 3), 'soar': (-1, 5), 'beat': (-1, 2), 'dive': (0, 9), 'tumble': (14, 4), 'land': (-1, 5), 'grab': (-1, 2)}


def chough(H, pose, x, y, flip=False, loaf=False):
    """A chough whose drawing has its middle column at x and its last row on row y; `loaf`: with the bread in its bill."""
    rows = CHOUGH[pose].strip('\n').split('\n')
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    x0 = int(round(x)) - w // 2
    y = int(round(y))
    H.sprite(rows, x0, y, BLACK, flip)
    if loaf:
        mx, my = MOUTH[pose]
        bread(H, x0 + (w - 1 - mx if flip else mx), y - len(rows) + 1 + my, 0)
# ---- the plan of each version

# sky: (row, step) on fr_alpdawn; crest: (column, row) of the ridge's edge; who: column of each skier; dome: top row, height against the art's; floor: row on which the glacier far below begins; sun: lowest row the light on the needles reaches, and the highest
PLAN = {
    True: dict(sky=[(0, 1.8), (10, 3.0), (18, 4.2), (28, 6.2), (44, 8.4)], crest=[(-6, 65), (0, 62.5), (11, 59), (20, 56.8), (28, 53.4), (35, 47.6), (39, 44.5), (46, 41.0), (52, 36.8), (57, 32.4), (64, 25.5), (70, 20)],
               dome=(12, 1.0), floor=44, sun=(33, 13)),
    False: dict(sky=[(0, 2.7), (4, 3.12), (18, 3.25), (26, 3.4), (33, 4.2), (48, 7.0)], crest=[(-6, 65), (0, 63), (11, 60), (20, 58.4), (28, 56), (35, 52.6), (39, 51), (46, 48.6), (52, 46.2), (57, 43.4), (64, 38.6), (70, 34)],
                dome=(29, 0.62), floor=48, sun=(36, 13)),
}
WHO = {'first': 11, 'second': 39, 'third': 57}
TURN = 32                        # after so many paces along the ridge its shapes come round again
# the light on the needles, by pose: 1 when it has come down farthest
LIGHT = [0.5 + 0.5 * np.cos(2 * np.pi * (p - 1) / BEATS) for p in range(BEATS)]


def tone(im, name, step, on, a=1.0):
    k = (np.broadcast_to(a, (N, N)) * on)[..., None]
    return im * (1 - k) + colours(name, whole(np.broadcast_to(step, (N, N)), 4 if name in FINE else 2)) * k


# ---- Mont Blanc: broad, round, white, with a shoulder of rock at its left and a second, lower round top at its right
DOME = [(20, 25), (25, 19), (28, 14.6), (30, 13.4), (33, 11.6), (37, 7.4), (41, 3.0), (45, 0.7), (49, 0), (52, 0.9), (55, 3.6), (58, 6.4), (61, 7.4), (64, 10.5), (70, 15)]


def dome(im, art):
    top0, k = PLAN[art]['dome']
    top = top0 + k * (curve(DOME, XX + 0.5) + 0.8 * (vn(XX / 2.6, 0 * XX, 1.0, 12) - 0.5))
    d = (YY + 0.5 - top) / k
    on = d >= 0
    # the sun stands at the left: ribs of snow run down and to the left from the top, each with its lit flank and a blue hollow behind it
    fold = vn((XX + 0.55 * d) / 5.6, d / 11.0, 1.0, 25) + 0.35 * vn((XX + 0.55 * d) / 2.3, d / 6.0, 1.0, 22)
    lit = (fold + 0.024 * (45 - XX) - 0.022 * d) > 0.66
    im = tone(im, 'fr_domeblue', 3.0 - 0.015 * d + 2.0 * (fold - 0.6), on)
    dent = vn((XX + 0.55 * d) / 1.9, d / 4.5, 1.0, 28) < 0.30
    im = tone(im, 'fr_domesun', 6.4 - 0.20 * d + 1.6 * (fold - 0.6) - 1.7 * dent, on & lit & (d < 15))
    im = tone(im, 'fr_domesun', 8.2, on & (d < 1.0 / k) & (XX < 53))
    for x0, d0, long in ((40, 12, 6), (50, 8, 4), (45, 17, 7)):                               # broken ice: short blue steps across the slope
        r = d - d0 - 0.35 * (XX - x0)
        im = tone(im, 'fr_domeblue', 2.6, on & (np.abs(r) < 0.55) & (XX >= x0) & (XX < x0 + long))
    for x0, d0, n in ((30.0, 0.6, 9), (25.5, 1.5, 7)):                           # ribs of rock below the shoulder, slanting with the snow
        r = np.abs(XX + 0.5 - x0 + 0.45 * (d - d0))
        im = tone(im, 'fr_needle', np.where(XX + 0.5 < x0 - 0.45 * (d - d0), 6.0, 4.2), on & (d > d0) & (d < d0 + n) & (r < 1.5 - 0.9 * np.abs((d - d0) / n - 0.4)))
    haze = np.clip((d - 9) / 14.0, 0, 1)
    return tone(im, 'fr_domeblue', 3.2, on, 0.75 * haze)


# ---- the needles: tip, last row, then (rows under the tip, columns to the left edge, columns to the right edge) in the art's rows; split: where the lit side ends; snow: ledges (rows under the tip, first column, columns)
NEEDLES = [
    dict(name='third', edge=[(0, 0.5, 0.4), (3, 0.9, 1.2), (6, 1.8, 1.5), (7, 1.8, 2.4), (12, 3.0, 3.2), (22, 5.5, 6)], split=[(0, 0.6), (5, 0.3), (12, 1.0), (22, 1.5)], snow=[(7, 1, 2), (11, -2, 2), (15, 1, 3)]),
    dict(name='second', edge=[(0, 0.5, 0.4), (2, 1.3, 1.0), (5, 1.8, 1.8), (6, 1.8, 3.1), (8, 2.8, 3.3), (12, 3.6, 4.6), (20, 5.0, 6.2), (32, 8, 10)], split=[(0, 0.6), (4, 0.6), (8, 0.0), (14, 1.6), (22, 0.6), (32, 2)], snow=[(6, 2, 2), (11, -3, 2), (16, 3, 2), (22, 2, 2)]),
    dict(name='first', edge=[(0, 0.4, 0.5), (3, 0.9, 1.1), (7, 1.4, 1.9), (10, 2.6, 2.1), (16, 3.2, 2.9), (18, 3.4, 4.0), (26, 4.8, 5.0), (28, 6.0, 5.2), (42, 9, 9)], split=[(0, 0.6), (6, 0.7), (12, -0.4), (18, 0.8), (26, 0.0), (32, 1.4), (42, 1)], snow=[(9, -2, 2), (14, 1, 2), (18, 2, 2), (22, -4, 3), (26, -5, 3)]),
]
# a gully full of snow comes down between the first and the second: (column, row) from its top to its fan, in the art and on the face
GULLY = {True: [(12.0, 27), (11.0, 33), (12.5, 38), (10.0, 44)], False: [(9.6, 35), (9.2, 40), (10.2, 44), (8.0, 49)]}
TIPS = {True: dict(first=(6.4, 2.0, 1.0), second=(16.4, 14.0, 1.0), third=(23.6, 27.0, 0.9)),
        False: dict(first=(4.4, 6.0, 0.94), second=(13.4, 28.0, 0.74), third=(19.4, 36.4, 0.6))}


def needles(im, art, light):
    """Three towers of granite, no two alike; the light comes down them by its height above the valley."""
    low, high = PLAN[art]['sun']
    line = high + (low - high) * light
    for i, q in enumerate(NEEDLES):
        x0, y0, k = TIPS[art][q['name']]
        d = (YY + 0.5 - y0) / k
        w = [a for a, _, _ in q['edge']]
        wide = 1.0 if k > 0.9 else 0.88
        left = x0 - wide * np.interp(d, w, [a for _, a, _ in q['edge']]) - 0.7 * (vn(d / 1.6, 0 * XX, 1.0, 30 + i) - 0.5)
        right = x0 + wide * np.interp(d, w, [a for _, _, a in q['edge']]) + 0.7 * (vn(d / 1.7, 0 * XX, 1.0, 40 + i) - 0.5)
        if not art and q['name'] == 'first':
            right = np.where(YY < 28, np.minimum(right, 9.4), right)       # the needle keeps to the panel's edge beside the date
        on = (d >= 0) & (XX + 0.5 >= left) & (XX + 0.5 <= right)
        u = XX + 0.5 - x0
        side = np.interp(d, [a for a, _ in q['split']], [b for _, b in q['split']]) * wide
        lit = u < side
        crack = vn((u + 0.16 * d) / 1.25, d / 8.0, 1.0, 50 + i)
        seam = crack < 0.26
        s = np.where(lit, 5.0 - 1.5 * seam + 0.8 * (crack > 0.75), 2.8 + 1.1 * (crack > 0.62) - 1.0 * seam)
        im = tone(im, 'fr_needle', s, on)
        sun = np.clip((line - YY + 1.6 * (vn(XX / 2.0, 0 * XX, 1.0, 60 + i) - 0.5)) / 3.0, 0, 1)
        sun = np.round(sun * 3) / 3                                        # its lower edge fades out over three rows
        im = tone(im, 'fr_needlesun', 5.6 + 1.3 * (crack - 0.5) - 1.9 * seam + 0.9 * (u < left - x0 + 1.0), on & lit, sun)
        air = np.round(np.clip((YY - PLAN[art]['floor'] + 8) / 9.0, 0, 1) * 5) / 5 * 0.85             # blue air about its foot
        im = tone(im, 'fr_domeblue', 3.3, on, air)
        for j, (dd, a, n) in enumerate(q['snow']):                          # ledges with snow on them, tilted, each its own length
            for t in range(n):
                c, r = int(np.floor(x0 + a * wide + t)), int(np.floor(y0 + k * dd + 0.34 * t * (1 if j % 2 else -1)))
                if 0 <= c < N and 0 <= r < N and on[r, c]:
                    im[r, c] = colours('fr_domesun', np.array(8.0)) if lit[r, c] and sun[r, c] > 0.6 else colours('fr_domeblue', np.array(6.6))
    g = GULLY[art]
    mid = np.interp(YY, [r for _, r in g], [c for c, _ in g])
    half = np.interp(YY, [r for _, r in g], [0.6, 1.3, 1.6, 4.4])
    im = tone(im, 'fr_domeblue', np.where(XX + 0.5 < mid, 6.2, 5.0), (np.abs(XX + 0.5 - mid) < half) & (YY >= g[0][1]) & (YY <= g[-1][1]))
    # the wide white valley far below, in blue air: it flows away to the left between the needles' feet and the ridge
    f = PLAN[art]['floor']
    top = f - (3.0 if art else 2.0) * np.exp(-((XX - 9) / 5.0) ** 2) + 0.03 * XX + 1.0 * (vn(XX / 2.6, 0 * XX, 1.0, 71) - 0.5)
    v = YY + 0.5 - top
    s = 3.2 - 0.05 * v + 1.0 * (vn((XX + 1.2 * v) / 16.0, (v + 0.14 * XX) / 2.6, 1.0, 72) - 0.5)
    im = tone(im, 'fr_domeblue', s, v >= 0)
    for x0, y0, n in ((1, 7, 5), (22, 5, 6), (24, 8.4, 4)):                      # crevasses
        c = np.abs(YY - (f + y0 * (1 if art else 0.8) + 0.16 * (XX - x0))) < 0.5
        im = tone(im, 'fr_domeblue', 2.9, c & (XX >= x0) & (XX < x0 + n) & (v > 1))
    return im


# ---- the ridge under their boots

def scale(x):
    """How large things on the ridge are at a column of the panel: it comes towards us as it falls."""
    return np.interp(x, [0, 11, 39, 57, 64], [1.18, 1.12, 1.0, 0.86, 0.82])


_W = np.concatenate([[0], np.cumsum(1 / scale(np.arange(N) + 0.5))])


def along(x):
    """Paces along the ridge at a column of the panel."""
    return np.interp(x, np.arange(N + 1), _W)


# bumps and hollows of the edge: paces along the ridge, rows
BUMPS = [(0, -0.2), (4, -0.8), (9, -0.8), (13, 0.3), (17, 0.7), (25, 0.7), (29, 0.0), (TURN, -0.2)]


def edge(art, x, gone):
    """The row of the ridge's edge at a column, `gone` paces down the ridge."""
    w = np.mod(along(np.asarray(x, float) + 0.5) - gone, TURN)
    return np.round(curve(PLAN[art]['crest'], np.asarray(x, float) + 0.5) + np.interp(w, [a for a, _ in BUMPS], [b for _, b in BUMPS]))


def ridge(im, art, gone):
    """A sharp edge in the first sun, a lip that the wind has built, and a steep blue flank with runnels."""
    e = edge(art, XX, gone)
    w = along(XX + 0.5) - gone
    k = scale(XX)
    d = (YY - e) / k
    on = d >= 0
    run = pvn((w - 0.30 * d) / 2.0, d / 22.0, 16, 81)                          # runnels: 16 cells of 2 paces a turn, straight down the flank
    broad = pvn((w - 0.30 * d) / 8.0, d / 30.0, 4, 82)
    s = 2.9 - 0.045 * d + 1.2 * (broad - 0.5) + 0.6 * (run > 0.58) + 0.6 * (run > 0.74) - 0.6 * (run < 0.32)
    im = tone(im, 'fr_ridgeblue', np.maximum(np.where(d < 3, np.maximum(s, 2.8), s), 1.3), on)
    lip = 1.0 + np.round(2.6 * pvn(w / 4.0, 0 * XX, 8, 83) - 0.25)
    low = YY[:, :] * 0 + e + lip
    low = np.median([np.roll(low, 1, 1), low, np.roll(low, -1, 1)], 0)            # no single drips along its foot
    lip = np.maximum(1.0, low - e)                      # how thick the lit lip is
    im = tone(im, 'fr_ridgeblue', 2.0, on & (YY - e >= lip) & (YY - e < lip + 1))        # its shadow
    im = tone(im, 'fr_crestsun', 7.6, on & (YY - e < lip))
    im = tone(im, 'fr_crestsun', 9.4, on & (YY - e < 1))
    return im


# ---- the play, pose by pose

GO = 14                          # the line has set off again by the pose after this one, and stops when the bird lands, sixteen poses on
START = {'first': 0, 'second': 2, 'third': 1}
# what the bird on the rope does: pose of the loop: (drawing, share of the way from the first skier's pack to the second's belt, looking right)
ON_ROPE = {30: ('land', 0.52, False), 31: ('stand', 0.52, False), 0: ('stand', 0.52, False), 1: ('peer', 0.52, False), 2: ('walk', 0.45, False), 3: ('stand', 0.38, False), 4: ('walk', 0.31, False), 5: ('stand', 0.24, False), 6: ('stand', 0.24, False),
           7: ('away', 0.24, False), 8: ('away', 0.24, False), 9: ('grab', 0.24, False), 10: ('grab', 0.24, False), 11: ('pull', 0.32, False)}
# the birds in the air: from this pose on: (drawing, column, row in the art, row on the face, looking right); None: out of sight behind the ridge
AIR = {
    True: {
        'thief': {12: ('tumble', 28, 51, False), 13: ('dive', 29, 59, False), 14: None, 17: ('soar', 27, 47, False), 18: ('beat', 27, 36, False), 20: ('soar', 27, 27, False), 22: ('squawk', 27, 27, False), 24: ('soar', 27, 27, False), 26: ('beat', 28, 24, False),
                  28: ('soar', 25, 37, False), 29: ('soar', 26, 42, False), 30: None},
        'near': {3: ('far_soar', 33, 12, True), 6: ('far_beat', 34, 12, True), 9: ('far_soar', 33, 11, False), 13: ('far_dive', 31, 30, False), 14: ('far_dive', 29, 45, False), 15: None, 19: ('far_soar', 31, 45, False), 21: ('far_beat', 38, 28, False),
                 23: ('far_tumble', 38, 26, False), 25: ('far_soar', 39, 18, True), 27: ('far_beat', 35, 12, False), 31: ('far_soar', 32, 12, True)},
        'far': {4: ('far_soar', 45, 7, False), 8: ('far_beat', 44, 8, False), 11: ('far_soar', 43, 9, False), 14: ('far_dive', 38, 20, False), 16: ('far_soar', 40, 18, True), 19: ('far_beat', 45, 9, True), 24: ('far_soar', 48, 8, True), 31: ('far_soar', 47, 8, False)},
    },
    False: {                     # the clock's ground stays empty; two birds only
        'thief': {12: ('tumble', 28, 55, False), 13: ('dive', 29, 63, False), 14: None, 17: ('soar', 26, 53, False), 18: ('beat', 26, 45, False), 20: ('soar', 26, 37, False), 22: ('squawk', 26, 37, False), 24: ('soar', 26, 37, False), 26: ('beat', 26, 39, False),
                  28: ('soar', 26, 43, False), 29: ('soar', 27, 49, False), 30: None},
        'near': {3: ('far_soar', 28, 34, True), 6: ('far_beat', 28, 34, True), 9: ('far_soar', 28, 34, False), 13: ('far_dive', 27, 43, False), 14: ('far_dive', 27, 54, False), 15: None, 19: ('far_soar', 30, 52, False), 21: ('far_beat', 37, 34, False),
                 23: ('far_tumble', 38, 33, False), 25: ('far_soar', 37, 33, True), 31: ('far_beat', 32, 34, False), 0: ('far_soar', 27, 34, True)},
        'far': {0: None},
    },
}
BREAD = {22: (19, 28, 38, 1), 23: (18, 36, 43, 0)}          # the loaf on its way down


def flying(art, bird, p):
    """What a bird does in a pose: the last entry of its list, which runs round the loop."""
    own = AIR[art][bird]
    keys = sorted(own)
    past = [k for k in keys if k <= p]
    return own[past[-1] if past else keys[-1]]


HEAD = {
    'first': {6: 'back', 7: 'back', 13: 'back', 14: 'low', 15: 'low'},
    'second': {3: 'ahead', 4: 'ahead', 5: 'ahead', 6: 'ahead', 7: 'ahead', 8: 'ahead', 9: 'ahead', 10: 'ahead', 11: 'ahead', 12: 'ahead'},
    'third': {10: 'ahead', 11: 'ahead', 12: 'ahead', 13: 'ahead', 14: 'ahead'},
}


def paces(p):
    """Paces gone down the ridge since pose GO."""
    return 2 * min((p - GO) % BEATS, 16)


def rope(H, a, b, sag, at=None):
    """One thin rope from a to b, hanging `sag` rows; `at`: (share of the way, rows) where a bird's weight pulls it down to a corner. Returns the row of the rope under the bird."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 3)
    where = None
    cells = set()
    for i in range(n + 1):
        t = i / n
        y = a[1] + (b[1] - a[1]) * t
        if at:
            y += at[1] * (t / at[0] if t < at[0] else (1 - t) / (1 - at[0]))
        else:
            y += sag * 4 * t * (1 - t)
        cells.add((int(np.floor(a[0] + (b[0] - a[0]) * t + 0.5)), int(np.floor(y + 0.5))))
    pole = H.index('fr_slate')
    for x, y in cells:                                                      # a pole behind the rope stops a pixel short of it: no cross
        for r in (y - 1, y + 1):
            if 0 <= x < N and 0 <= r < N and H.name[r, x] == pole:
                H.step[r, x], H.name[r, x] = -1, -1
    for x, y in cells:
        H.dot(x, y, *ROPE)
    if at:
        where = a[1] + (b[1] - a[1]) * at[0] + at[1]
    return where


_STILL = {}


def still(art):
    if art not in _STILL:
        im = colours('fr_alpdawn', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        _STILL[art] = dome(im, art)
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    v = 0 if art else 1
    gone = paces(p)
    im = needles(still(art).copy(), art, LIGHT[p])
    B, H = Tones(), Tones()                                                   # what is behind the ridge's edge, and what is before it
    place = {}
    for who in ('third', 'second', 'first'):
        x = WHO[who]
        foot = float(np.round(curve(PLAN[art]['crest'], x + 0.5)))             # they keep their places on the panel; the ridge runs under them
        step = (START[who] + (gone // 2)) % 4
        head = HEAD[who].get(p, 'down')
        lean = 1 if p == 31 and who == 'second' else 0         # the jerk on the rope
        top, hip = skier(H, who, x, foot, step, head, lean, ground=lambda dx, x=x, foot=foot: float(edge(art, min(63, max(0, x + dx)), gone)) - foot)
        place[who] = (x, top, hip)
    x1, t1, h1 = place['first']
    x2, t2, h2 = place['second']
    x3, t3, h3 = place['third']
    a, b = (x1 + 6, h1), (x2 - 2, h2)
    rope(H, (x2 + 5, h2), (x3 - 2, h3), 1.6)
    if p in ON_ROPE:
        pose, t, flip = ON_ROPE[p]
        y = rope(H, a, b, 0, (t, {30: 2.0, 31: 4.0}.get(p, 3.0 + 1.6 * min(t, 0.5) * 2 - 1.0)))
        bx = a[0] + (b[0] - a[0]) * t
        chough(H, pose, bx + 0.5, y - 1, flip, loaf=pose == 'pull')
    else:
        rope(H, a, b, {12: 0.5, 13: 2.6}.get(p, 1.8))
    if p <= 10 or p >= 24:
        bread(H, x1 + 7, t1 + (0 if p != 10 else -1))
        for j in (1, 2):
            H.dot(x1 + 6, t1 + j, *INK['first']['z'])
            H.dot(x1 + 7, t1 + j, *INK['first']['z'])
    for bird in ('far', 'near', 'thief'):
        at = flying(art, bird, p)
        if at:
            pose, x, y, right = at
            chough(B if bird != 'thief' or p in (13, 17) else H, pose, x, y, right, loaf=bird == 'thief' and p < 22)
    if p in BREAD:
        x, *rows, tilt = BREAD[p]
        bread(H, x, rows[v], tilt)
    B.lay(im)
    im = ridge(im, art, gone)
    H.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ridge')


if __name__ == '__main__':
    skies = {'alpine dawn': [(y, pk.shade('fr_alpdawn', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
