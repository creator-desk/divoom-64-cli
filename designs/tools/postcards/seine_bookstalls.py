"""seine-bookstalls: a bookseller on a Paris quay cannot help reading along with somebody who does not buy; France, on a 64x64 LED panel.

The picture. The rain has just stopped. We stand on the pavement of a quay, by the low river wall of pale stone, its coping still wet and shining. A dark green bookseller's box stands open on the wall, its lid raised, two rows of unlike book backs in it and three small prints hanging from wooden clips: a sailing boat, a tree, a leaf. Below lies the Seine, pewter green; beyond it a stone bridge with low
arches of unlike width, bare plane trees, a row of pale houses with grey roofs, and a pearl sky that turns to cream over the roofs. A passer-by with copper hair and a periwinkle raincoat reads a red book from the stall. The bookseller, in a chestnut coat and a saffron scarf, stands behind them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bookseller leans over the reader's shoulder and reads too; a sparrow has settled on the bent back, so that three of them share the book. The reader lifts the page. The bookseller's hand comes down on it: not yet. The reader looks round at them. The bookseller reads to the foot of the page, nods and takes the hand away, and
the leaf goes over. Then they remember who they are and stand up straight, which costs the sparrow its perch. They look at the sky and hold out a palm, and the last drop of rain falls into it from the corner of the lid; they clear their throat. The reader takes no notice and turns another page. The bookseller looks, bends a little, bends further, and is reading again.

How the loop closes. Nothing is hidden or put back. The bookseller stands up and bends down again in view, the sparrow flies to the wall and back to the same shoulder, and the reader goes on through the book, one leaf at a time, always from the near side to the far one. The barge comes out of the bridge's first arch while the bookseller clears their throat, slides past and leaves at the left; the next
one is a loop later. The ripples slide by whole repeats of their pattern.

The face. The river, the bridge and the people lie lower than in the art, and nothing changes at x 10-54 above row 28: the clock and date have plain pearl sky and the dark text pair. Both versions share the same people, stall and tale; the art shows the whole bridge, the houses and the trees above the stall.

Facts, from written sources (the city's rules for the booksellers' boxes as quoted by Les Nautes de Paris and by the city's own recommendations; pages on barges of the Freycinet gauge; pages on the Pont Marie; pages on the house sparrow; a bird atlas of greater Paris). A box is 2 m long and 0.75 m deep, 0.60 m high toward the river and 0.35 m toward the pavement, painted one dark green, and
its raised lid may reach 2.10 m above the ground. A barge of that gauge is at most 38.5 m long and 5.05 m wide. The old bridge has five arches of unlike width, 14 to 18 m. The sparrow is 14 to 18 cm long, the male with a grey crown, chestnut sides to the head, pale cheeks and a black bib. Sparrows nest under these very boxes.

Arms. Each has two bones of one length, 9 px and 9 for the bookseller, 8.5 and 8.5 for the reader, the elbow solved from shoulder and hand (`joint`). The bookseller keeps the page with the far arm, which goes round behind the reader and comes out beside the book; the near hand rests in the coat's pocket.

Sizes. The people are drawn at about 35 px to the metre, their heads a little large, as is usual here: the bookseller shows 27 rows on the face and 34 in the art. The box's front board is 5 rows and its lid tops the reader's head by 10, about 0.3 m. The barge is laid out in metres, 38 long and 5 wide, and grows from 1.2 to about 3 px to the metre as it comes toward us. The sparrow is 8 px long.

Where it departs from them. The stall runs on past the panel's edge, and its far side is seen from a little above, so that the books show. The front arch is narrower against the barge than in life. The barge covers its 38 m in a few seconds. The bridge is nobody's portrait. A sparrow that perches on a person is a tale, though a known one in the gardens of Paris.

New for the series: `fr_rainsky`, `fr_seine`, `fr_quaystone`, `fr_zinc`, `fr_housefront`, `fr_saffron`, `fr_chestnut`, `fr_periwinkle`, `fr_copperhair`, `fr_paper`, `fr_leather`, `fr_moineau`; `stall`, `backs`, `prints`, `book`, `barge`, `bridge`, `houses`, `sparrow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'seine-bookstalls'
FRAMES, SPEED = 48, 200
META = {"title": "Bookstalls on the Seine", "category": "creative",
        "description": "After the rain on a Paris quay: a passer-by reads a book from the green stall page after page, and the bookseller, who only wanted to sell it, is soon reading along. "
                       "#paris #books #pixelart"}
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
    'fr_seine': pk.make_ramp(['#1C2B30', '#33474A', '#56696A', '#82928C', '#B4BDB0', '#E4E6D8']),
    'fr_quaystone': pk.make_ramp(['#34343E', '#5A5860', '#858078', '#ACA594', '#CFC9B8', '#F0EDE2']),
    'fr_zinc': pk.make_ramp(['#39435A', '#545F76', '#727E92', '#929DAB', '#B4BCC2', '#DDE0DE']),
    'fr_housefront': pk.make_ramp(['#5E5A6A', '#827C84', '#A79E98', '#C8BDAA', '#E2D8C2', '#F6F0E0']),
    'fr_saffron': pk.make_ramp(['#5C2C14', '#98551A', '#D08A20', '#EEB234', '#F8D468', '#FFF0B4']),
    'fr_chestnut': pk.make_ramp(['#24121A', '#48241F', '#703A2A', '#96563A', '#BE8258', '#E6BE92']),
    'fr_periwinkle': pk.make_ramp(['#20224A', '#363D74', '#525DA0', '#7480C0', '#A2AEDC', '#DCE2F4']),
    'fr_copperhair': pk.make_ramp(['#34141C', '#66281C', '#9C441E', '#C8682C', '#E89A54', '#FBD6A0']),
    'fr_paper': pk.make_ramp(['#5C5866', '#8C8784', '#BAB4A6', '#DED8C4', '#F2ECDA', '#FFFCF2']),
    'fr_moineau': pk.make_ramp(['#1E1620', '#553324', '#8A5A38', '#B4855A', '#DABF9A', '#F6EBD6']),
    'fr_leather': pk.make_ramp(['#20121A', '#48281E', '#744A2C', '#A47642', '#D2AC6C', '#F4E2B4']),
    'fr_rainsky': pk.make_ramp(['#76809A', '#8E98A8', '#A9AFB5', '#C8C4BC', '#E6D9C0', '#FCEBC6']),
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
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_seine', 'fr_quaystone', 'fr_rainsky', 'fr_sunrise', 'fr_slatecloud',
        'fr_dusk', 'fr_night', 'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow',
        'fr_lampsnow')   # quarter steps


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

# b: the row the reader's head begins on; hor: the row of the eye's horizon over the river, 8 rows above the waterline at the bridge
PLAN = {
    True: dict(b=32, hor=14, sky=[(0, 2.6), (5, 4.2), (12, 8.0)]),
    False: dict(b=39, hor=31, sky=[(0, 1.6), (14, 2.4), (24, 4.0), (29, 7.4)]),
}

# ---- the story, pose by pose (32 poses)
SELLER_AT = ['read'] * 6 + ['hold'] * 6 + ['nod', 'back', 'read', 'read', 'read', 'rise', 'front', 'sky', 'palm', 'palm', 'palm', 'side', 'cough', 'cough', 'side', 'side', 'peer', 'half', 'read', 'read']
READER_AT = ['read'] * 4 + ['lift', 'lift', 'lift', 'pressed', 'us', 'us', 'us', 'read', 'read', 'read', 'lift', 'up', 'over', 'read', 'read', 'read', 'read', 'read', 'read', 'read', 'read', 'read', 'lift', 'up', 'over', 'read', 'read', 'read']
assert len(SELLER_AT) == len(READER_AT) == BEATS, (len(SELLER_AT), len(READER_AT))
LEANING = ('read', 'hold', 'nod', 'back')


# ---- heads, drawn looking right. s skin, S its shade, l lit; h, H hair; g grey at the temple; e eye; d a lowered lid; m mouth
READER = {
    'side': ['...hhhhh...',
             '..hhHhhhh..',
             '.hhHhhhhhh.',
             '.hHhhhhhss.',
             'hhhhhhssss.',
             'hhHhhSssel.',
             'hhhhhSssssn',
             'hhHhhhssss.',
             'hhhhhhsssm.',
             'hHhhhhssss.',
             'hhhhh.sss..',
             '.hhHhsss...'],
    'read': ['...hhhhh...',
             '..hhHhhhh..',
             '.hhHhhhhhh.',
             '.hHhhhhhhs.',
             'hhhhhhhsss.',
             'hhHhhSssss.',
             'hhhhhSssdl.',
             'hhHhhhssssn',
             'hhhhhhssss.',
             'hHhhhhsssm.',
             'hhhhh.sss..',
             '.hhHhsss...'],
    'us': ['...hhhhh...',
           '..hhhHhhh..',
           '.hhHhhhhhh.',
           '.hhhhsshhh.',
           'hhhssssssh.',
           'hHssssssshh',
           'hhsessesshh',
           'hhsslsssshh',
           'hHssssssshh',
           'hhhsmmssshh',
           '.hhhssss.h.',
           '..hh.sss...'],
}
SELLER = {
    'side': ['...hhhhh...',
             '..hhhhhhh..',
             '.hhhHhhhhh.',
             '.hhhhhhhss.',
             '.hhhhhssss.',
             '.hHgSsssel.',
             '..ggSsssssn',
             '..hSssssss.',
             '...Ssssssm.',
             '...Sssssss.',
             '....sssss..',
             '....sss....'],
    'read': ['...hhhhh...',
             '..hhhhhhh..',
             '.hhhHhhhhh.',
             '.hhhhhhhhs.',
             '.hhhhhhsss.',
             '.hHgSsssss.',
             '..ggSsssdl.',
             '..hSssssssn',
             '...Sssssss.',
             '...Ssssssm.',
             '....sssss..',
             '....sss....'],
    'shut': ['...hhhhh...',
             '..hhhhhhh..',
             '.hhhHhhhhh.',
             '.hhhhhhhhs.',
             '.hhhhhhsss.',
             '.hHgSsssss.',
             '..ggSssDDs.',
             '..hSssssssn',
             '...Sssssss.',
             '...Ssssss..',
             '....sssss..',
             '....sss....'],
    'up': ['...........',
           '..hhhhh....',
           '.hhhhhhhh..',
           '.hhhHhhss..',
           '.hhhhhssel.',
           '.hHgSssssn.',
           '..ggSsssss.',
           '..hSsssssm.',
           '...Sssssss.',
           '....sssss..',
           '....ssss...',
           '....sss....'],
    'front': ['...hhhhh...',
              '..hhhHhhh..',
              '.hhhhhhhhh.',
              '.hhhhhhhhh.',
              '.hsssssssh.',
              '.gsssssssg.',
              '.ssesssess.',
              '..ssslsss..',
              '..sssssss..',
              '..sssmsss..',
              '...sssss...',
              '....sss....'],
}
READER_INK = dict(h=('fr_copperhair', 4.6), H=('fr_copperhair', 6.2), s=('fr_skin', 8.2), S=('fr_skin', 6.8), l=('fr_skin', 8.8), n=('fr_skin', 8.2), e=('fr_hair', 0.4), d=('fr_copperhair', 2.4), m=('fr_skin', 6.6))
SELLER_INK = dict(h=('fr_hair', 0.8), H=('fr_hair', 2.0), g=('fr_quaystone', 4.5), s=('fr_skin', 3.6), S=('fr_skin', 2.8), l=('fr_skin', 4.4), n=('fr_skin', 3.8), e=('fr_hair', 0.0), d=('fr_hair', 0.4), D=('fr_skin', 1.0), m=('fr_skin', 2.2))
# the sparrow, looking right: G and h the grey and chestnut crown, c cheek, e eye, b bib, K bill, w breast, B back, D wing and tail, l leg
BIRD = {
    'stand': ['...hGG..', '..hhGeK.', '..BBccb.', '.DBBwww.', 'DDDBww..', 'DD.l.l..'],
    'down': ['........', '...hhG..', '..BBhGeK', '.DBBccb.', 'DDDwww..', 'DD.l.l..'],
    'fly': ['...DD....', '..DBD....', '...BBhGG.', 'DDBBhhGeK', '..Bwwccb.', '...www...'],
    'glide': ['.........', '.....hGG.', 'DD.BBhGeK', '..DDBBcb.', '...DDDw..', '....DD...'],
}
FEATHERS = dict(h=('fr_moineau', 3.6), G=('fr_steel', 5.4), c=('fr_moineau', 8.6), e=('fr_moineau', 0.0), b=('fr_moineau', 1.4), K=('fr_steel', 3.6), w=('fr_moineau', 7.2), B=('fr_moineau', 5.0), D=('fr_moineau', 2.6), l=('fr_moineau', 5.6))


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- far off

def sky(T, art):
    T.put(YY >= 0, 'fr_rainsky', whole(sky_steps(PLAN[art]['sky'], YY), 4))


# far houses: first column, width, rows of wall, rows of roof, tone, columns of the windows; the walls are lower on the face, where the date stands above them
HOUSES = [(-2, 7, 6, 3, 6.2, (1, 4)), (5, 9, 5, 2, 5.4, (2, 5)), (14, 6, 6, 3, 6.6, (1, 3)), (20, 10, 4, 3, 5.8, (1, 4, 7)), (30, 7, 6, 2, 6.4, (2, 4)), (37, 8, 5, 3, 5.4, (1, 3, 6)), (45, 6, 6, 3, 6.2, (1, 3)), (51, 9, 5, 2, 5.8, (2, 5, 7)), (60, 8, 6, 3, 6.6, (1, 3))]
# bare plane trees on the far quay: t bough, u twig; then their columns
BARE = [['.u...u...', 'u..u..u.u', '.t.u.t.u.', '..tt.t.t.', 'u..ttt...', '.tt.t..tu', '...tt.t..', '....tt...', '....t....'],
        ['...u..u..', '.u..u...u', '..t.t.tu.', 'u..tt.t..', '.t..tt..u', '..tt..tt.', '...tt....', '...t.....'],
        ['..u..u.u.', 'u..t..t..', '.tt.tt..u', '...tt.t..', '....t....']]
TREES = {True: [(4, 0), (25, 1), (44, 0), (58, 1)], False: [(4, 0)]}


def houses(T, art):
    foot = PLAN[art]['hor'] + 1
    for x, w, wall, roof, s, wins in HOUSES:
        if not art and x >= 5:
            wall, roof = wall - 3, 7 - wall + (x in (14, 45, 51))
        top = foot - wall
        T.put(box(x, top, x + w - 1, foot), 'fr_housefront', s + 0.6)
        T.put(box(x + w - 1, top, x + w - 1, foot), 'fr_housefront', s - 0.6)
        for k in range(roof):
            slope = (k == roof - 1) and (art or x < 5)
            T.put(box(x + slope, top - 1 - k, x + w - 1 - slope, top - 1 - k), 'fr_zinc', 3.8 + 0.6 * k)
        for c in wins:
            T.put(box(x + c, top + 1, x + c, top + (2 if wall > 3 else 1)), 'fr_housefront', s - 1.8)
        if art or x < 5:
            T.put(box(x + w - 2, top - roof - 1, x + w - 2, top - roof - 1), 'fr_housefront', 4.0)
    for x, k in TREES[art]:
        T.sprite(BARE[k], x - 3, foot - 1, dict(t=('fr_bark', 4.4), u=('fr_bark', 5.6)))


# ---- the bridge, square to the view: arches as (middle, half width, rise)
ARCHES = [(-10.5, 6.5, 4.6), (7.5, 8.5, 5.4), (28, 8.5, 5.0), (46, 6.5, 4.8), (61.5, 5.5, 4.0)]


def through(art):
    """The openings of the bridge."""
    w = PLAN[art]['hor'] + 8
    on = np.zeros((N, N), bool)
    for c, h, r in ARCHES:
        u = np.clip(1 - ((XX - c) / h) ** 2, 0, 1)
        on |= (np.abs(XX - c) < h) & (YY < w) & (YY >= w - np.round(r * np.sqrt(u)))
    return on


def bridge(T, art):
    w = PLAN[art]['hor'] + 8
    top = w - 8
    body = box(0, top, 63, w - 1)
    T.put(body, 'fr_quaystone', whole(4.8 + 0.5 * (_hash(np.floor(XX / 5 + (YY % 2) * 0.5), YY // 2, 4) - 0.5), 2))
    T.put(box(0, top, 63, top), 'fr_quaystone', 7.0)
    T.put(box(0, top + 1, 63, top + 1), 'fr_quaystone', 3.4)
    o = through(art)
    ring = (shifted(o, 0, -1) | shifted(o, 1, 0) | shifted(o, -1, 0)) & ~o & body
    T.put(ring, 'fr_quaystone', 6.0)
    T.put(o, 'fr_seine', whole(np.where(YY < w - 2, 2.0, 5.4), 2))                       # the vault's shade, then the light beyond
    T.put(box(0, w - 1, 63, w - 1) & ~o, 'fr_quaystone', 3.4)


def water(T, art, p):
    H = PLAN[art]['hor']
    w = H + 8
    d = YY - w
    q = p / BEATS
    n = pvn(XX / 8.0 + 8 * q * (1 - 2 * (YY % 2)), YY * 1.0, 8, 3) - 0.5
    base = np.interp(d, [0, 3, 10, 20, 30], [4.2, 4.4, 4.2, 3.8, 3.4])
    T.put(d >= 0, 'fr_seine', whole(base + np.interp(d, [0, 6, 24], [0.6, 1.4, 2.0]) * n, 2))
    # the piers and dark vaults broken in the water, unlike lengths, still
    for c, h, r in ARCHES:
        for k, (dx, long, by) in enumerate([(-h + 1, 5, -1.0), (-1, 7, -1.4), (h - 6, 5, -0.9), (-3, 6, -0.8)]):
            y = w + k + (k > 1)
            T.lift(box(np.ceil(c + dx), y, np.ceil(c + dx) + long - 1, y), by)


# ---- the barge

def barge_at(p):
    """Metres from the eye to its bow; None while it is not there."""
    t = (p - 26) % BEATS
    return 67 - 3.3 * t if 1 <= t <= 24 else None


def barge(T, art, p):
    z0 = barge_at(p)
    if z0 is None:
        return
    H = PLAN[art]['hor']
    open_ = through(art)
    for z in np.arange(min(67.0, z0 + 38), max(z0, 12), -0.25):
        a = z - z0                                                              # metres behind the bow
        k = 67.0 / z
        c, y = 18.5 - 11 * k, H + 8 * k
        m = 1.2 * k                                                             # pixels a metre
        half = 2.5 * min(1.0, 0.5 + 0.5 * (a / 6.0) ** 0.8) * m
        high = (1.6 + 0.4 * max(0, 1 - a / 6.0)) * m
        on = (XX + 0.5 >= c - half) & (XX + 0.5 <= c + half) & ((YY >= H + 8) | open_ | (z < 59))
        rows = lambda lo, hi: on & (YY + 0.5 <= y - lo) & (YY + 0.5 > y - hi)
        side = XX + 0.5 > c
        T.put(rows(0, high), 'fr_paint_red', whole(2.4 - 0.8 * side, 2))
        T.put(on & (YY == np.floor(y - high)), 'fr_paint_cream', 6.4)
        if 6 < a < 28:                                                          # grey hatch covers down the middle
            inner = on & (np.abs(XX + 0.5 - c) <= half * 0.72)
            T.put(inner & (YY + 0.5 <= y - high) & (YY + 0.5 > y - high - 0.9 * m), 'fr_zinc', whole(5.4 - 0.8 * (int(a / 4) % 2), 2))
        if 30 < a < 35:                                                         # the wheelhouse near the stern
            inner = on & (np.abs(XX + 0.5 - c) <= half * 0.6)
            T.put(inner & (YY + 0.5 <= y - high) & (YY + 0.5 > y - high - 2.6 * m), 'fr_paint_cream', 6.0)
            T.put(inner & (YY + 0.5 <= y - high - 1.2 * m) & (YY + 0.5 > y - high - 2.2 * m), 'fr_slate', 2.4)
    k = 67.0 / max(z0, 12)
    c, y = 18.5 - 11 * k, H + 8 * k
    for j in range(3):                                                          # foam at its foot
        T.dot(np.floor(c) - 1 + j, np.floor(y - 0.5) + 1, 'fr_spray', 7.0 - (j == 1))


# ---- the quay

def wall(T, art):
    b = PLAN[art]['b']
    top = b + 18
    d = YY - top
    row = np.floor((d - 2) / 7)
    x = XX + 9 * (row % 2) + 3
    s = 4.2 + 0.7 * (_hash(np.floor(x / 18), row, 5) - 0.5)
    seam = ((d - 2) % 7 == 0) | (x % 18 == 0)
    T.put(d >= 2, 'fr_quaystone', whole(s - 1.3 * seam, 2))
    T.put((d >= 0) & (d < 2), 'fr_quaystone', whole(7.2 - 1.6 * (d == 1), 2))


def shine(T, art):
    """Rain still lies on the coping and runs down the stone: a few broken level strokes of sky."""
    top = PLAN[art]['b'] + 18
    for x, y, long, s in [(1, 0, 7, 9.0), (12, 0, 5, 8.8), (22, 0, 4, 9.0), (2, 4, 6, 6.6), (8, 5, 5, 6.0), (24, 4, 5, 6.4), (45, 4, 9, 6.6), (52, 5, 7, 6.0), (57, 11, 6, 5.8), (43, 12, 6, 5.6)]:
        T.put(box(x, top + y, x + long - 1, top + y), 'fr_quaystone', s)


# ---- the stall

# book backs: width, height, ramp, step, a paler band at this row from the top (0: none)
LOW = [(2, 8, 'fr_cloth_red', 3.4, 2), (3, 7, 'fr_paint_cream', 5.4, 0), (2, 8, 'fr_paint_blue', 3.4, 0), (1, 6, 'fr_mimosa', 4.6, 0), (3, 8, 'fr_leather', 4.0, 2), (2, 6, 'fr_cloth_teal', 4.0, 0), (2, 7, 'fr_cloth_plum', 4.0, 1),
       (3, 8, 'fr_saffron', 4.8, 0), (2, 7, 'fr_cloth_red', 2.8, 0), (3, 8, 'fr_paint_blue', 4.6, 2), (1, 7, 'fr_paint_cream', 6.0, 0), (2, 6, 'fr_leather', 3.0, 0), (3, 8, 'fr_cloth_green', 5.4, 0), (2, 7, 'fr_cloth_rust', 4.6, 2)]
HIGH = [(3, 5, 'fr_leather', 3.4, 0), (2, 6, 'fr_paint_blue', 4.0, 0), (2, 5, 'fr_cloth_red', 3.4, 0), (3, 6, 'fr_paint_cream', 5.0, 2), (1, 5, 'fr_cloth_plum', 4.0, 0), (2, 6, 'fr_cloth_rust', 4.4, 0), (3, 5, 'fr_cloth_teal', 3.4, 0),
        (2, 6, 'fr_mimosa', 4.0, 0), (2, 5, 'fr_leather', 4.6, 0), (3, 6, 'fr_cloth_red', 3.0, 2), (2, 5, 'fr_paint_blue', 3.0, 0), (2, 6, 'fr_paint_cream', 5.6, 0), (3, 5, 'fr_cloth_plum', 3.4, 0), (2, 6, 'fr_cloth_green', 5.0, 0)]
X0 = 30


def backs(T, books, x, foot):
    for w, h, name, s, band in books:
        for i in range(w):
            T.put(box(x + i, foot - h + 1, x + i, foot), name, s + (0.8 if i == 0 and w > 1 else -0.7 if i == w - 1 and w > 1 else 0))
        T.put(box(x, foot - h + 1, x + w - 1, foot - h + 1), name, s + 1.2)
        if band and w > 1:
            T.put(box(x, foot - h + 1 + band, x + w - 1, foot - h + 1 + band), name, s + 2.4)
        x += w


def prints(T, art):
    """Three small prints of our own on clips: a sailing boat, a tree, a leaf."""
    y = PLAN[art]['b'] - 7
    T.put(box(X0 + 1, y - 1, 63, y - 1), 'fr_stallgreen', 5.6)                             # the cord
    for x, w, h, tone in ((42, 6, 7, 6.6), (50, 5, 8, 7.4), (57, 7, 6, 6.2)):
        T.put(box(x, y, x + w - 1, y + h - 1), 'fr_paper', tone)
        T.put(box(x, y + h - 1, x + w - 1, y + h - 1), 'fr_paper', tone - 1.4)
        T.put(box(x + w // 2 - 1, y - 1, x + w // 2, y - 1), 'fr_timber', 8.0)              # a wooden clip, two columns wide
    for x, yy in ((44, 1), (44, 2), (45, 2), (44, 3), (45, 3), (46, 3)):
        T.dot(x, y + yy, 'fr_cloth_red', 4.6)
    T.put(box(43, y + 4, 46, y + 4), 'fr_timber', 3.0)
    T.put(box(42, y + 5, 47, y + 5), 'fr_paint_blue', 5.0)
    T.put(box(51, y + 2, 53, y + 3) | box(52, y + 1, 53, y + 4), 'fr_volcanograss', whole(4.0 + 1.0 * (YY < y + 3), 2))
    T.put(box(52, y + 5, 52, y + 6), 'fr_bark', 4.0)
    for j, row in enumerate(('...oo', '..oOo', '.oOoo', '.Ooo.', 's....')):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(58 + i, y + j, 'fr_copper', dict(o=6.0, O=3.6, s=3.0)[ch])


def stall(T, art):
    b = PLAN[art]['b']
    top, foot = b - 10, b + 18
    T.put(box(X0, top, 63, b + 3), 'fr_stallgreen', whole(2.8 + 0.5 * ((XX - X0) % 9 == 8) * -1 + 0.4 * (YY < top + 4), 2))   # the raised lid's inside, boards upright
    T.put(box(X0 - 4, top, 63, top), 'fr_stallgreen', 7.0)
    T.put(box(X0 - 1, top + 1, 63, top + 1), 'fr_stallgreen', 4.6)
    T.put(box(X0, top + 1, X0, b + 3), 'fr_stallgreen', 4.4)
    prints(T, art)
    T.put(box(X0, b + 3, 63, b + 14), 'fr_stallgreen', 0.6)                                 # the dark inside of the box
    backs(T, HIGH, 44, b + 7)
    T.put(box(X0 + 1, b + 8, 63, b + 8), 'fr_stallgreen', 1.4)
    backs(T, LOW, 44, b + 14)                                                    # where the reader stands there is a gap: the book came from it
    T.put(box(X0 - 4, b + 13, 63, foot - 1), 'fr_stallgreen', whole(3.6 - 1.2 * (XX < X0 - 2), 2))                            # the front board
    T.put(box(X0 - 4, b + 13, 63, b + 13), 'fr_stallgreen', 6.4)
    T.put(box(X0 - 4, foot - 1, 63, foot - 1), 'fr_stallgreen', 1.8)
    T.put(poly([(X0 - 3.4, b + 13), (X0 - 2.2, b + 13), (X0 + 1, b + 3), (X0 - 0.4, b + 3)]), 'fr_stallgreen', 2.4)      # the end board, higher toward the river


# ---- the book: rows and columns against the reader's head row; the fold runs away from the reader and up
F0, F1 = np.array([42.0, 14.5]), np.array([49.5, 10.0])
NEAR, FAR, UP = np.array([2.6, 4.2]), np.array([-1.4, -4.6]), np.array([0.2, -7.0])


def leaf(a, w, b):
    q = [a[0], a[1], a[1] + w, a[0] + w]
    return poly([(x, y + b) for x, y in q])


def book(T, art, p, state):
    b = PLAN[art]['b']
    F = (F0, F1)
    T.put(leaf(F, NEAR * 1.0 + np.array([0.6, 1.4]), b) | leaf(F, FAR + np.array([-0.4, -0.6]), b), 'fr_cloth_red', 4.4)     # the cover shows as a rim
    T.put(leaf(F, NEAR, b), 'fr_paper', 9.0)
    T.put(leaf(F, FAR, b), 'fr_paper', 8.0)
    for w, s, e in ((NEAR, 0.5, 0.8), (FAR, 0.55, 0.8)):
        for t in np.linspace(0.18, 0.18 + 0.75 * e, 12):
            x, y = F0 + (F1 - F0) * t + w * s
            T.dot(np.floor(x), np.floor(y + b), 'fr_paper', 6.8)
    for t in np.linspace(0, 1, 16):
        x, y = F0 + (F1 - F0) * t
        T.dot(np.floor(x - 0.2), np.floor(y + b), 'fr_paper', 3.4)
    hx, hy = TURNS.get(state, HOLDS)
    hx, hy = int(hx - 1), int(np.floor(hy + b))
    T.put(box(hx, hy, hx + 2, hy + 2), 'fr_skin', whole(8.0 - 1.0 * (XX == hx), 2))                     # the reader's far hand, its fingers behind the paper
    if state in ('lift', 'up', 'over', 'pressed'):                                          # one leaf on its way over the fold; the far hand has it by the edge
        w = {'lift': np.array([1.8, -4.4]), 'pressed': np.array([3.2, 2.6]), 'up': UP, 'over': FAR * 0.75 + UP * 0.5}[state]
        T.put(leaf(F, w, b), 'fr_paper', {'lift': 7.2, 'up': 6.6, 'over': 7.0, 'pressed': 9.8}[state])
        for t in np.linspace(0, 1, 16):
            x, y = F0 + (F1 - F0) * t + w
            T.dot(np.floor(x), np.floor(y + b), 'fr_paper', 5.0 if state == 'pressed' else 9.8)
    T.put(box(hx + 1, hy + 2, hx + 1, hy + 2 + (state in TURNS)), 'fr_skin', 7.6)                                      # and its thumb in front
    if SELLER_AT[p] == 'hold':                                                              # the bookseller's hand on the page, a finger at the line they have read to
        hx, hy = int(PAGE[0]) - 1, int(b + PAGE[1]) - 1
        T.put(box(hx - 2, hy, hx - 1, hy + 2), 'fr_paint_cream', whole(6.0 - 1.0 * (YY == hy + 2), 2))
        T.put(box(hx, hy, hx + 2, hy + 2) | box(hx + 3, hy, hx + 4, hy), 'fr_skin', whole(4.2 - 0.9 * (YY == hy + 2), 2))
        T.dot(hx + 1, hy - 1, 'fr_skin', 4.6)


ARM = dict(seller=9.0, reader=8.5)          # the length of each of an arm's two bones, shoulder to elbow and elbow to the middle of the hand


def joint(who, a, c, side=1):
    """The elbow between the shoulder a and the middle of the hand c, both bones of one length; side 1 bends it below a reach to the right."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    far = max(np.hypot(dx, dy), 0.1)
    assert far <= 2 * ARM[who], f'{who}: a hand {far:.1f} away'
    out = side * np.sqrt(ARM[who] ** 2 - far ** 2 / 4) / far
    return (a[0] + c[0]) / 2 - dy * out, (a[1] + c[1]) / 2 + dx * out


def sleeve(T, who, a, c, name, s, side=1, stop=2.0, slim=0.0):
    """A sleeve from the shoulder a by the elbow toward the middle of the hand c, `stop` short of it. Returns the elbow."""
    e = joint(who, a, c, side)
    d = np.array(c, float) - e
    w = np.array(c, float) - d / np.hypot(*d) * stop
    T.put(thick(a, e, 2.6 - slim, 2.3 - slim) | thick(e, tuple(w), 2.3 - slim, 1.7 - slim), name, s)
    return e


# where the reader's far hand has the book by its far edge, or the leaf by its free one: the middle of the hand, against the head's row
TURNS = {'lift': (49.5, 5.5), 'up': (45.5, 3.5), 'over': (44.0, 4.5)}
HOLDS = (47.0, 5.5)
PAGE = (44.0, 14.0)                          # the bookseller's far hand on the page


def far_arms(T, art, p):
    """The arms on the river side, behind the reader: the reader's own to the far edge of the book, and the bookseller's round behind the reader to the page."""
    b = PLAN[art]['b']
    x, y = TURNS.get(READER_AT[p], HOLDS)
    sleeve(T, 'reader', (37, b + 15), (x, b + y), 'fr_periwinkle', 3.8, slim=0.4)
    if SELLER_AT[p] == 'hold':
        sleeve(T, 'seller', (27, b + 14), (PAGE[0], b + PAGE[1]), 'fr_chestnut', 4.4, stop=3.0, slim=0.4)


def hand(T, x, y, name, s, right=True):
    """A small hand, thumb apart."""
    T.put(box(x, y, x + 2, y + 1), name, s)
    T.dot(x + (0 if right else 2), y - 1, name, s + 0.4)


def reader(T, art, p):
    b = PLAN[art]['b']
    at = READER_AT[p]
    x = 29
    coat = 'fr_periwinkle'
    far_arms(T, art, p)
    body = poly([(x + 1, b + 11), (x + 7, b + 11), (x + 10, b + 13), (x + 12, b + 20), (x + 12, 66), (x - 1, 66), (x - 1, b + 15)])
    T.put(body, coat, whole(4.8 - 0.9 * (XX < x + 2) + 0.5 * (XX > x + 8), 2))
    book(T, art, p, at)
    T.sprite(READER['us' if at == 'us' else 'read'], x, b + 11, READER_INK)
    T.put(box(x + 3, b + 11, x + 8, b + 12) & (XX - x - 3 >= (YY - b - 11)), coat, 7.0)          # a turned-up collar
    T.put(box(x, b + 13, x + 2, b + 15), coat, whole(6.4 - 2.4 * (YY == b + 15), 2))                 # the hood on its back
    T.put(box(x + 4, b + 25, x + 7, b + 25), coat, 3.4)                                         # a pocket
    # the near arm: shoulder, elbow, the hand under the book
    tip = (45, b + 18)
    elbow = sleeve(T, 'reader', (x + 5, b + 15), (tip[0] + 1, tip[1] - 0.5), coat, 5.8, stop=3.0)
    T.put(thick((x + 4, b + 16), (elbow[0] - 2, elbow[1]), 0.6, 0.6), coat, 3.6)
    T.put(thick((tip[0] - 1.5, tip[1]), (tip[0] - 1, tip[1]), 1.6, 1.6), coat, 7.6)
    hand(T, tip[0], tip[1] - 1, 'fr_skin', 8.0)


def seller(T, art, p):
    b = PLAN[art]['b']
    at = SELLER_AT[p]
    coat = 'fr_chestnut'
    lean = at in LEANING
    x, y = (17, b - 1) if lean else (14, b - 2) if at in ('half', 'rise') else (11, b - 3)
    nod = at == 'nod'
    back = {True: [(9, b + 25), (8, b + 17), (9, b + 13), (11, b + 11)], False: [(8, b + 25), (max(x - 2, 8), y + 17), (x - 1, y + 14)]}[lean]
    T.put(poly([(8, 66)] + back + [(x + 1, y + 11), (x + 7, y + 11), (x + 10, y + 14), (x + 10, y + 19), (22, b + 25), (22, 66)]), coat, whole(4.4 - 0.8 * (XX < 10) - 0.6 * (XX > 19), 2))
    T.put(box(20, b + 24, 20, 63), coat, 2.8)
    T.put(box(12, b + 27, 15, b + 27), coat, 2.8)                                               # where the coat buttons
    face = {'peer': 'side', 'front': 'front', 'sky': 'up', 'palm': 'up', 'side': 'side', 'cough': 'shut'}.get(at, 'read')
    T.sprite(SELLER[face], x, y + 11 + nod, SELLER_INK)
    # the scarf: two turns round the neck, and one end that hangs plumb
    s = 'fr_saffron'
    T.put(box(x + 2, y + 11, x + 8, y + 11) | box(x + 1, y + 12, x + 9, y + 12), s, 6.0)
    T.put(box(x + 1, y + 13, x + 8, y + 13), s, 4.4)
    end = y + (16 if at in ('sky', 'palm', 'cough') else 20)
    T.put(box(x + 6, y + 14, x + 8, end), s, whole(5.4 - 0.8 * (XX == x + 6) - 2.0 * (YY == end - 1), 2))
    # the near arm: the hand rests in the coat's pocket, is held out flat for the rain, or goes to the mouth
    a = (x + 2, y + 16)
    if at in ('sky', 'palm'):
        hx, hy = x + 11, y + 17 + (at == 'sky') * 3
        c, stop, side = (hx + 2, hy), 3.0, 1
    elif at == 'cough':
        hx, hy = x + 10, y + 9
        c, stop, side = (hx + 1.5, hy + 1), 3.0, 1
    elif at == 'front':
        a, c, stop, side = (x + 1, y + 16), (12, b + 30.6), 3.0, 1
    else:
        c, stop, side = (16, b + 28), 2.5, 1
    e = sleeve(T, 'seller', a, c, coat, 5.4, side, stop)
    T.put(thick((a[0] - 1.5, a[1] + 2), (e[0] - 1, e[1] + 2), 0.6, 0.6), coat, 3.2)
    if at == 'cough':
        T.put(box(hx + 1, hy + 3, hx + 4, hy + 4), 'fr_paint_cream', whole(6.0 - 1.0 * (YY == hy + 4), 2))
        T.put(box(hx, hy, hx + 3, hy + 2) & ~((XX == hx + 3) & (YY == hy)) & ~((XX == hx) & (YY == hy + 2)), 'fr_skin', whole(5.0 - 0.8 * (YY == hy + 2), 2))
    elif at in ('sky', 'palm'):                                                             # the hand flat, its palm up
        T.put(box(hx - 1, hy - 1, hx, hy + 1), 'fr_paint_cream', 6.0)
        T.put(box(hx + 1, hy - 1, hx + 4, hy - 1), 'fr_skin', 5.2)
        T.put(box(hx + 1, hy, hx + 3, hy), 'fr_skin', 3.8)
        T.dot(hx + 2, hy - 2, 'fr_skin', 4.6)
    elif at == 'front':                                                                     # both arms hang, the hands in the two pockets
        sleeve(T, 'seller', (x + 9, y + 16), (20, b + 30.6), coat, 4.6, -1, 3.0, 0.4)
        T.put(box(20, b + 18, 20, b + 26), coat, 3.0)
        T.put(box(x + 6, y + 14, x + 8, end), 'fr_saffron', whole(5.4 - 0.8 * (XX == x + 6) - 2.0 * (YY == end - 1), 2))
        for k in (11, 19):
            T.put(box(k, b + 28, k + 2, b + 28), 'fr_paint_cream', 5.6)
            T.put(box(k, b + 29, k + 2, b + 29), 'fr_skin', 3.8)
            T.put(box(k - 1, b + 30, k + 3, b + 30), coat, 2.4)
    else:                                                                                   # a cuff, a little of the wrist, and the pocket's slanting edge
        T.put(box(14, b + 26, 16, b + 26), 'fr_paint_cream', 5.6)
        T.put(box(14, b + 27, 17, b + 27), 'fr_skin', 3.8)
        T.put(box(13, b + 28, 18, b + 28), coat, 2.4)


def drip(T, art, p):
    """The last of the rain: one drop swells on the corner of the lid and falls into the open hand."""
    b = PLAN[art]['b']
    y = {17: -9, 18: -9, 19: -8, 20: -3, 21: 5}.get(p)
    if y is not None:
        T.put(box(26, b + y, 26, b + y + (p == 20)), 'fr_spray', 8.4)


# the sparrow, pose by pose: (drawing, column, rows below the reader's head row of its feet, looks right)
SPARROW = {0: ('stand', 8, 10, 1), 3: ('down', 8, 10, 1), 5: ('stand', 8, 10, 1), 17: ('fly', 5, 7, 0), 18: ('glide', 1, 12, 0), 19: ('stand', -1, 17, 0), 22: ('stand', 0, 17, 1), 24: ('down', 0, 17, 1), 26: ('stand', 0, 17, 1), 30: ('fly', 3, 11, 1), 31: ('fly', 7, 9, 1)}


def at_pose(table, p):
    k = [q for q in table if q <= p]
    return table[max(k) if k else max(table)]


def sparrow(T, art, p):
    kind, x, y, right = at_pose(SPARROW, p)
    T.sprite(BIRD[kind], x, PLAN[art]['b'] + y, FEATHERS, flip=not right)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    houses(T, art)
    bridge(T, art)
    water(T, art, p)
    barge(T, art, p)
    wall(T, art)
    shine(T, art)
    stall(T, art)
    reader(T, art, p)
    seller(T, art, p)
    drip(T, art, p)
    sparrow(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bookstalls on the seine')


if __name__ == '__main__':
    skies = {'pearl after rain': [(y, pk.shade('fr_rainsky', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
