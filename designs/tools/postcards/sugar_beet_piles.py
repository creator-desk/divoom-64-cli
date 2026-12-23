"""sugar-beet-piles: a wheel loader fills a truck from a sugar beet pile like a mountain range, floodlit in falling snow, while a white jackrabbit in front hides away one great beet and finds it lying there again; North Dakota, the tenth design, held for 10 January 2029, on a 64x64 LED panel.

The picture. Night over a piling station. The pile comes into the picture at full height from the left and falls away to the right in one long slope, with more ridges behind it, each lower and further off. The lamps light it from the right and the light fades unevenly into blue shade towards the left. It is a speckle of beets, finer with distance, with single beets at all angles along the lit edge and near the foot; snow lies along the ridge and in the hollows. A floodlight on a mast throws a broad soft beam down to the left and the snow shows in it; smaller lamps stand further along. In front of the pile a teal wheel loader and an open red truck. In front of them, large, the jackrabbit, one beet, a drift at the left and two more large beets at the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The loader tips a scoop into the truck. The jackrabbit takes a bite out of the beet, which is as long as itself, then pushes it with its forepaws along the snow and out of sight behind the drift. It hops back to its seat and watches the full truck drive off. As the truck jolts away one beet drops from its tail, tumbles over the yard towards us, now slanting up, now down, its shadow under it, and comes to rest behind the jackrabbit's back, just where the first one lay. It looks round, leaps, sniffs: the beet is whole again. It stands up on its hind legs to look over it at the drift, and then up at the mountain it came from.

How the loop closes. The beet in frame 0 is the one that fell from the last truck, whole and without the bite, and the next pose takes the bite again. The full truck leaves at the right; the yard is empty for a moment; an empty one of the same line backs in from the right, tail first, as trucks do at a loader. The loader digs at the foot of the pile with its back to us, beets slide down after each push, and it turns to the truck with a full bucket. The groove in the snow fades as snow falls on it. Each flake falls 64 rows in a loop. The lamps do not change.

The face. The horizon lies five rows lower, the pile's near peak keeps to the left-hand columns, and the clock and date stand on plain dark sky with the light text pair; nothing changes at x 10-54 above row 28, so the beam and the snow show only beside and below that box. The loader digs six columns further to the right than in the art version, and the jackrabbit sits two columns further to the left at the drift, so that its ears stand clear of the wheels.

Facts, from written sources. Beets are stacked by pilers and lie outdoors through the winter: 30 feet high and 240 long (a study of piling sites in Infrastructures 4(2), 2019), up to 28 feet high and 200 to 300 feet wide (Agweek, on the Red River Valley), 880 by 225 feet and 32 high (ACHR News). A haulier's magazine names 17 wheel loaders with special buckets that split the piles and load the trucks for the valley's five factories, with about 100 trucks round the clock at the height of the season. A white-tailed jackrabbit is 56 to 65 cm long, turns almost white in winter and keeps its black ear tips (Wikipedia; Animalia); its ears measure 10 to 11 cm.

Sizes. The eye is low, 0.8 m over the snow. The jackrabbit is 18 rows high with its ears and 16 columns long, about 28 pixels to the metre; the beet is 15 columns, half a metre there, where a real one is 15 to 30 cm. Loader and truck are drawn at about 4 pixels to the metre: 13 rows for 3.2 m. The pile is 35 rows high, about 8.5 m, and on the face 34.

Where it departs from them. One scoop fills a truck here; it takes several. The beet is about twice its true size. The truck is short for its height. Small beets in the pile are drawn three times too large, so that they show as beets. No source tells of a jackrabbit that pushes one. The pile keeps its shape however much is taken from it. Loader and truck are invented ones, of no make and without marks.

New here: `pile` with `ground`, `scatter`, `SMALL`, `WHOLE` and `SHOWN` (a heap strewn at random, without courses, lit from one side, a few beets whole), `beam` and `flakes` (snow that shows only in light), `BIG` (the near beets, whole, bitten and falling), `slanted` (a drawing tilted column by column), `loose`, `LOADER` in three views with `BUCKET`, `TRUCK`, `HARE` in ten poses, `drift`, `trail`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sugar-beet-piles'
FRAMES, SPEED = 48, 200
META = {"title": "Mountains of Beets", "category": "creative",
        "description": "Floodlights on a snowy night in the Red River Valley: a loader fills truck after truck from a mountain range of sugar beets, and a white jackrabbit in front has one beet to itself, or so it thinks. "
                       "#sugarbeets #jackrabbit #pixelart"}
# the series' text pairs: light for apricot dawn, blue and pink dusk, night and lamplit walls; dark for pale winter days
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nd_apricotdawn': pk.make_ramp(['#26305E', '#4C4E86', '#8C6692', '#DA8C82', '#FBBA7C', '#FFEABA']),
    'nd_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'nd_pinkdusk': pk.make_ramp(['#2C3060', '#565088', '#93699C', '#D088A0', '#F2B0A8', '#FFE2C4']),
    'nd_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'nd_prairiesnow': pk.make_ramp(['#383E78', '#5C64A2', '#8A8CC2', '#BBB1CE', '#F0CCB8', '#FFECD0']),
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_stalk': pk.make_ramp(['#2A1C2E', '#553A3A', '#8A6246', '#B98E5C', '#E0BE86', '#FBE8BE']),
    'nd_seedhead': pk.make_ramp(['#1A1222', '#33202C', '#553636', '#80563F', '#B4875A', '#E6C694']),
    'nd_pheasant': pk.make_ramp(['#2A1222', '#642A24', '#A4481F', '#D6752C', '#F2AE56', '#FFE4AE']),
    'nd_pheasantgreen': pk.make_ramp(['#0A1E28', '#12403A', '#1F6A4C', '#3C9A66', '#86C896', '#DCF4D0']),
    'nd_hen': pk.make_ramp(['#2E2028', '#5E4238', '#8E6848', '#BC9464', '#DFC092', '#F8E8C8']),
    'nd_badland': pk.make_ramp(['#3C2A40', '#6E4A52', '#A47462', '#CE9E7C', '#ECCBA4', '#FCEED4']),
    'nd_badgrey': pk.make_ramp(['#343850', '#565A72', '#80828E', '#ACA8A4', '#D4CAB8', '#F4EAD8']),
    'nd_badrust': pk.make_ramp(['#3A1C30', '#6E3036', '#A44E3C', '#D07A54', '#EEB088', '#FEE4C8']),
    'nd_rinkice': pk.make_ramp(['#50688A', '#7A96B2', '#A8C0D0', '#CEDEE4', '#EAF2F0', '#FFFFFA']),
    'nd_rinkred': pk.make_ramp(['#4A1428', '#8C2036', '#C83A44', '#E87070', '#F6AEA6', '#FFE6DC']),
    'nd_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
    'nd_amberlamp': pk.make_ramp(['#2A2038', '#6A3A30', '#BC6A24', '#F4A030', '#FFD27A', '#FFF6D8']),
    'nd_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'nd_perch': pk.make_ramp(['#1E2418', '#46501E', '#7C8426', '#B8B040', '#E6D884', '#FCF6D0']),
    'nd_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'nd_stove': pk.make_ramp(['#1C1420', '#5A1E22', '#B23C20', '#EC7A2C', '#FCC058', '#FFF2C0']),
    'nd_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'nd_soup': pk.make_ramp(['#6A4830', '#9C7448', '#CCA468', '#E8CA90', '#F8E6BC', '#FFF8E4']),
    'nd_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'nd_halo': pk.make_ramp(['#54709A', '#8098BA', '#B4B8C4', '#E4CDA8', '#FBE4B0', '#FFFAE0']),
    'nd_beet': pk.make_ramp(['#2E2228', '#5C4440', '#8C7058', '#B89E7C', '#DCCAAA', '#F8EED8']),
    'nd_floodlight': pk.make_ramp(['#0C1430', '#20305A', '#4A5C88', '#8E9CB4', '#D6D8D2', '#FFFAE6']),
    'nd_limestone': pk.make_ramp(['#2E3458', '#50567C', '#7E80A0', '#AEAAB8', '#DACEC4', '#FAEEDA']),
    'nd_grouse': pk.make_ramp(['#2C2228', '#584638', '#8A7052', '#B89E78', '#DCCCA8', '#FAF2DC']),
    'nd_birch': pk.make_ramp(['#40384E', '#74687C', '#A89CA4', '#D2C6C0', '#F0E6D8', '#FFFAEE']),
    'nd_fox': pk.make_ramp(['#2A1420', '#6A2A1E', '#B4501E', '#E4823A', '#F8BE80', '#FFF0D8']),
    # ---- from Illinois and Pennsylvania through France (fr_*), unchanged
    'nd_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'nd_slatecloud': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'nd_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'nd_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'nd_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nd_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'nd_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'nd_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'nd_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'nd_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'nd_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nd_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'nd_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'nd_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nd_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nd_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'nd_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nd_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nd_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'nd_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'nd_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'nd_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nd_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'nd_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'nd_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'nd_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nd_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nd_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'nd_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'nd_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'nd_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nd_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'nd_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nd_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'nd_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nd_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'nd_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'nd_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'nd_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nd_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nd_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'nd_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'nd_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nd_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nd_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nd_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nd_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nd_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nd_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'nd_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    # ---- France's own (fr_*), unchanged
    'nd_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'nd_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'nd_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'nd_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'nd_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'nd_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'nd_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'nd_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'nd_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'nd_frostsky': pk.make_ramp(['#24406C', '#3A5E90', '#5E84AE', '#A2B4B8', '#E8CE98', '#FFEAB4']),
    'nd_frostearth': pk.make_ramp(['#3E2C38', '#6A4C44', '#9A7858', '#C8AC80', '#E8D8B0', '#FFF6DC']),
    'nd_frostshade': pk.make_ramp(['#2E3452', '#4A5474', '#6E7EA0', '#9AAEC6', '#C6D4E0', '#EEF2EE']),
    # ---- New Hampshire's own (nh_*), unchanged
    'nd_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'nd_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'nd_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'nd_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'nd_granite': pk.make_ramp(['#1C2034', '#393D50', '#5E606C', '#888788', '#B8B0A6', '#E6DCCA']),
    'nd_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nd_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'nd_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'nd_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'nd_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'nd_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'nd_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
})
# drawn in quarter steps
FINE = ('nd_apricotdawn', 'nd_bluedusk', 'nd_pinkdusk', 'nd_paleday', 'nd_prairiesnow', 'nd_drift', 'nd_rinkice', 'nd_greenhole', 'nd_halo', 'nd_floodlight', 'nd_rosedusk', 'nd_pearl', 'nd_mist',
        'nd_sunrise', 'nd_slatecloud', 'nd_dusk', 'nd_night', 'nd_bluehour', 'nd_morning', 'nd_late', 'nd_overcast', 'nd_river', 'nd_blackwater', 'nd_ice', 'nd_foam', 'nd_citywater', 'nd_snow',
        'nd_snowshade', 'nd_nightsnow', 'nd_lampsnow', 'nd_rime', 'nd_rimesun', 'nd_scud', 'nd_hardblue', 'nd_blackriver', 'nd_alpen', 'nd_cloudsea', 'nd_slate', 'nd_frostsky')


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

# peaks of the pile from far to near: summit column and row, how far it reaches to the left and to the right at the foot, size of a beet in pixels, how far off (0 near, 1 far)
PLAN = {
    True: dict(foot=40, sky=[(0, .7), (12, 1.3), (24, 2.2), (36, 3.2)],
               peaks=[([(48, 39), (54, 36), (58, 34.4), (61, 34.6), (64, 36)], 57, 0, 1.0), ([(40, 38), (46, 33.4), (50, 31.6), (53, 31.2), (56, 32.6), (61, 36), (66, 39)], 52, 0, .85),
                      ([(28, 39), (34, 31), (38, 28), (41, 26.4), (44, 26.8), (47, 29.6), (50, 31), (54, 34), (60, 39)], 41, 1, .6),
                      ([(8, 34), (15, 22), (20, 17.8), (24, 16), (27, 15.8), (30, 17.6), (33, 21), (36, 25), (40, 30.6), (47, 39)], 26, 2, .3),
                      ([(-4, 6.4), (1, 5.2), (6, 5), (11, 6.2), (15, 8.6), (19, 12.4), (23, 16), (27, 20.4), (31, 25.6), (35, 29.8), (40, 36), (45, 41)], 8, 3, 0.0)],
               masts=[(59, 4, 38, 1.0), (50, 17, 34, .45), (63, 26, 36, .25)], load=36, seat=(36, 61), place=(21, 61), heap=(64, 64), dusk=9, bare=.80, aside=0),
    False: dict(foot=45, sky=[(0, .6), (12, 1.1), (24, 1.7), (30, 2.3), (40, 3.2)],
                peaks=[([(48, 43), (54, 40), (58, 38.4), (61, 38.6), (64, 40)], 57, 0, 1.0), ([(40, 42), (46, 37.4), (50, 35.8), (53, 35.4), (56, 36.6), (61, 40), (66, 43)], 52, 0, .85),
                       ([(28, 43), (34, 35), (38, 32.4), (41, 31), (44, 31.4), (47, 33.8), (50, 35), (54, 38), (60, 43)], 41, 1, .6),
                       ([(8, 38), (14, 34), (18, 31.4), (22, 29.4), (25, 28.8), (28, 29.6), (31, 31.6), (34, 33.6), (38, 37), (46, 42)], 25, 2, .3),
                       ([(-4, 11), (0, 12), (3, 14.6), (6, 18.4), (9, 22.6), (12, 26.4), (16, 30), (20, 33.4), (25, 38), (32, 44)], 2, 3, 0.0)],
                masts=[(60, 7, 42, 1.0), (63, 31, 40, .25)], load=36, seat=(36, 62), place=(21, 62), heap=(64, 64), dusk=-13, bare=.90, aside=6),
}
NIGHT, SNOW, WARM, BEET = 'nd_floodlight', 'nd_snowshade', 'nd_lampsnow', 'nd_beet'


def mix(im, on, colour, a):
    a = (np.broadcast_to(a, (N, N)) * on)[..., None]
    a = np.round(a * 16) / 16
    im[:] = im * (1 - a) + np.broadcast_to(colour, (N, N, 3)) * a


def last(table, p):
    """The last entry of a table at or before a pose."""
    return table[max(k for k in table if k <= p)]


def hidden(art):
    """The box behind the clock and the date, where nothing on the face may move."""
    return np.zeros((N, N), bool) if art else box(9, 0, 55, 28)


# ---- the night, the floodlights and the falling snow

def beam(art, k=0):
    """How much light of a mast's lamp hangs in the air at each pixel, 0 to 1: a broad soft cone to the lower left."""
    x, y, foot, size = PLAN[art]['masts'][k]
    dx, dy = x - XX, YY - y + .01
    r = np.hypot(dx, dy)
    a = np.degrees(np.arctan2(dy, dx))                                      # 0 level to the left, 90 straight down
    side = np.clip(np.minimum(a - 8, 78 - a) / 22.0, 0, 1)
    return ease(side) * np.interp(r, [0, 3, 14, 44, 66], [1, .9, .62, .3, .12]) * size


def sky(im, art):
    P = PLAN[art]
    im[:] = colours(NIGHT, whole(sky_steps(P['sky'], YY), 4))
    for k in range(len(P['masts'])):
        a = beam(art, k)
        if not art:
            a = a * np.clip(np.maximum((XX - 55) / 4.0, (YY - 28) / 6.0), 0, 1)
        mix(im, YY < P['foot'], colours(WARM, 5.0), .34 * a)


def flakes(im, art, p):
    """Slow snow: each flake falls one row a pose, drifts a little and comes round after a whole loop; it shows only where there is light."""
    n = 27
    light = beam(art)
    ok = ~hidden(art)
    for i in range(n):
        x0, y0 = _hash(i, 1, 3) * 64, _hash(i, 2, 5) * 64
        y = (y0 + 2 * p) % 64
        x = (x0 - .5 * 64 * ((y0 + 2 * p) // 64) + .9 * np.sin(2 * np.pi * (2 * p / BEATS + _hash(i, 4, 1)))) % 64
        x, y = int(x), int(y)
        if ok[y, x]:
            a = min(.8, .22 + 1.1 * light[y, x])
            im[y, x] = im[y, x] * (1 - a) + colours(WARM if light[y, x] > .15 else SNOW, np.array(8.6)) * a


def masts(im, art):
    for x, y, foot, size in PLAN[art]['masts']:
        T = Tones()
        big = size > .9
        T.put(box(x + (1 if big else 0), y + 1, x + (2 if big else 0), foot), 'nd_steel', whole(np.where(XX > x + 1, 1.6, 3.0), 2))
        if big:
            T.sprite(['.hhh.', 'LLhhh', 'LLLh.', '.LL..'], x - 3, y + 2, dict(h=('nd_steel', 2.0), L=('nd_lamp', 9.6)))
        else:
            T.dot(x - 1, y, 'nd_lamp', 9.0)
            T.dot(x, y, 'nd_steel', 2.6)
        r = np.hypot(XX - x + 1.5, YY - y - .5)
        far = 1.0 if art else np.clip(np.maximum((XX - 54) / 4.0, (YY - 28) / 5.0), 0, 1)
        mix(im, True, colours('nd_lamp', np.array(6.0)), .5 * size * far * np.clip(1.1 - r / (3 + 6 * size), 0, 1) ** 1.6)
        T.lay(im)


# ---- the pile

def crest(art, k):
    """The row of a peak's edge at each column."""
    return curve(PLAN[art]['peaks'][k][0], XX)


# small beets at all angles, each with its pale cut top (C) and its thin root (t); by distance: 3 at the near foot, 2 in the near heap, 1 behind it
SMALL = {3: [['..CC', '.LLC', '.lm.', 't...'], ['CL...', 'CLl..', '.mlm.', '...mt'], ['...LC', '..LLC', '.mlm.', 'tm...'], ['CC..', 'CLl.', '.lm.', '..mt'], ['.CC.', '.LLm', '.lm.', '..t.'], ['.t..', '.ml.', '.lLC', '..CC'], ['..t.', '.lm.', 'CLl.', 'CC..']],
         2: [['CLl.', '.lmt'], ['.LC', 'llL', 't..'], ['CL.', 'Llm', '..t'], ['tlLC', '..m.'], ['CC', 'll', '.t']],
         1: [['CLm'], ['.C', 'l.'], ['C.', '.l'], ['mLC']]}


# the few that show whole, along the lit edge of the nearest ridge and at its foot: their drawing, column, lowest row
WHOLE = [['CC....', 'CLLl..', '.LLllm', '..mmmt'], ['...CC', '..LLC', '..lL.', '.lm..', '.t...'], ['.CC..', 'CLLl.', '.Lll.', '..lm.', '...mt'], ['....CC', '..LLLC', '.llll.', 'tmm...']]
SHOWN = {True: [(0, 11, 13), (2, 16, 19), (0, 22, 24), (1, 26, 30), (0, 31, 33), (3, 17, 27), (2, 28, 38), (1, 35, 39), (3, 8, 24), (1, 6, 37), (0, 2, 30)],
         False: [(0, 3, 21), (0, 7, 27), (2, 10, 33), (1, 2, 31), (0, 13, 37), (1, 8, 43), (2, 1, 40)]}


def ground(art, k):
    """A ridge of the pile: where it is, and how much lamplight falls on each place, 1 to 0. The nearest ridge goes on out of the picture; the ones behind it turn away along a slanting, broken line."""
    P = PLAN[art]
    line, x, near, far = P['peaks'][k]
    top = crest(art, k)
    on = (YY >= np.round(top)) & (YY <= P['foot'] - int(3 * far))
    down = YY - float(top.min())
    soft = vn(XX - .8 * YY, YY * .7, 7.0, 31 + k) - .5                       # low spurs that run down the slope
    if near == 3:
        light = .60 + (XX - P['dusk'] - .25 * down) / 44.0 + .75 * soft
    else:
        light = .55 + (XX - x - .55 * down + 6 * (vn(YY, XX * .5, 2.6, 37 + k) - .5)) / 7.0 + .5 * soft
    return on, top, np.clip(light, 0, 1)


def scatter(seed, gap, y0, y1):
    """Places strewn at random but never closer than `gap`, from the top down."""
    out = []
    for i in range(2600):
        x, y = _hash(i, 1, seed) * 68 - 2, y0 + _hash(i, 2, seed) * (y1 - y0 + 1)
        if all((x - a) ** 2 + 1.6 * (y - b) ** 2 >= gap ** 2 for a, b in out):
            out.append((x, y))
    return sorted(out, key=lambda q: q[1])


def pile(art):
    """The pile in lamplight, kept as tones: an uneven speckle of beets, finer with distance and darker towards the shade, single beets at all angles along the lit edge and near the foot, snow along the ridge and in the hollows."""
    P = PLAN[art]
    T = Tones()
    T.shade = np.zeros((N, N))
    for k, (_, _, near, far) in enumerate(P['peaks']):
        on, top, light = ground(art, k)
        foot = P['foot'] - int(3 * far)
        deep = np.clip((YY - top) / max(8.0, foot - float(top.min())), 0, 1)
        tone = 3.0 + (3.5 - 1.5 * far) * light - .7 * deep - .5 * far
        grain = 1.0 - .45 * far
        T.put(on, BEET, tone - .5 + 1.5 * grain * (vn(XX + .6 * YY, YY - .5 * XX, 1.5, 41 + k) - .5))
        for x, y in scatter(51 + k, (1.6, 1.8, 2.3, 2.7)[near], float(top.min()), foot):       # the speckle: one or two pixels of a back, a dark gap under it
            x, y = int(x), int(y)
            if not (0 <= x < 63 and 0 <= y < 63 and on[y, x]):
                continue
            t = float(tone[y, x])
            v = _hash(x, y, 57 + k)
            ax, ay = [(1, 0), (1, 1), (1, -1), (0, 1)][int(_hash(x, y, 59 + k) * 4)]
            T.dot(x, y, BEET, t + grain * (.2 + 1.0 * v))
            if near and on[max(y + ay, 0), x + ax]:
                T.dot(x + ax, y + ay, BEET, t + grain * (.1 + .5 * v))
            if v > .45 and on[y + 1, x]:
                T.dot(x - (ax and ay), y + 1, BEET, t - grain * (1.0 + 1.0 * v))
        # snow: thick and thin along the ridge, and in a few hollows
        n = vn(XX, XX * 0 + 3, 4.2, 71 + k)
        d = YY - np.round(top)
        cap = on & (top < foot - 1.5) & (d < -.6 + 5.2 * (n - .30) + 1.5 * (vn(XX, YY, 2.0, 73 + k) - .5))
        hollow = on & (d > 4) & (YY < foot - 3) & (vn(XX - .5 * YY, YY * 1.2, 4.6, 61 + k) + .22 * (vn(XX, YY, 1.7, 63 + k) - .5) > P['bare'])
        T.put(cap | hollow, 'nd_drift', whole(4.2 + (3.9 - 2.4 * far) * light - .5 * hollow, 2))
        # single beets, at all angles
        if near:
            for x, y in scatter(81 + k, (0, 3.6, 4.0, 4.7)[near], float(top.min()), foot):
                x, y = int(x), int(y)
                if not (0 <= x < 64 and 0 <= y < 64) or not on[y, x] or T.isa('nd_drift')[y, x] and (near < 3 or _hash(x, y, 91) > .6):
                    continue
                low, edge = foot - y, float(y - top[y, x])
                big = near == 3 and (low < 20 or _hash(x, y, 89) > .5)
                if not (edge < 6 and light[y, x] > .4 or low < 18 and near == 3 or _hash(x, y, 83) > .3):
                    continue
                rows = SMALL[3 if big else max(1, near - 1)]
                rows = rows[int(_hash(x, y, 85 + k) * len(rows))]
                t = float(tone[y, x]) - .3 + 1.1 * (_hash(x, y, 93) - .5)
                was = T.copy()
                T.sprite(rows, x - 2, min(y + 1, foot), dict(C=(BEET, t + 4.0 * grain), L=(BEET, t + 2.0 * grain), l=(BEET, t + 1.5 * grain), m=(BEET, t + .6), t=(BEET, t + 1.0)))
                new = (T.step != was.step) & on
                under = shifted(new, 0, 1) & ~new & on
                T.put(under & (_hash(XX, YY, 87) > .5), BEET, t - 2.2 * grain)
                off = ~on & (T.step != was.step) & (YY < np.round(top))
                T.step[off], T.name[off] = was.step[off], was.name[off]
        for kind, x, y in SHOWN[art] * (near == 3):
            t = float(tone[y - 1, x + 2]) + .2
            was = T.copy()
            new = T.sprite(WHOLE[kind], x, y, dict(C=(BEET, 9.6 if t > 4.5 else t + 3.4), L=(BEET, t + 2.2), l=(BEET, t + 1.4), m=(BEET, t + .3), t=(BEET, t + .8)))
            T.put((shifted(new, 0, 1) | shifted(new, -1, 0)) & ~new & on & (_hash(XX, YY, 95) > .3), BEET, t - 2.4)
            T.step[~on], T.name[~on] = was.step[~on], was.name[~on]
        T.shade = np.where(on, 1 - light, T.shade)
    return T


# ---- the yard

def yard(im, art, p):
    P = PLAN[art]
    f = P['foot']
    on = YY >= f - 2
    e = np.clip((YY - f) / (63.0 - f), 0, 1)
    st = 2.9 - 1.1 * e + .9 * (vn(XX / 3.2 + YY / 4, YY, 4.0, 21) - .5)
    im[on] = colours(SNOW, whole(st, 4))[on]
    pool = np.exp(-((XX - 36) / 25.0) ** 2 - ((YY - f - 7) / 10.0) ** 2)     # the lamps' warm pool
    pool = pool + .12 * (vn(XX / 3.0, YY, 3.0, 25) - .5)
    mix(im, on, colours('nd_prairiesnow', whole(5.4 + 1.5 * pool, 2)), .8 * np.clip(pool * 1.2 - .1, 0, 1))
    for a in (2, 4):                                                        # wheel tracks that run past the pile
        m = on & (YY == f + a) & (vn(XX, YY * 0, 5.0, 5 + a) > .42)
        mix(im, m, colours(SNOW, np.array(1.6)), .4)


# ---- the near beets

# the near beet, drawn by hand: its tail to the left, the cut crown to the right. L lit, l and m its body, d and D its shade, r a ring of soil, C the crown's rim, c where the leaves were cut off, g a green stub
BIG = {
    'lie': ['.........llL....',
            '.......lLLLLlc..',
            '.....lLLLLLllcg.',
            '...llLLLlrllmCcg',
            '..lllllllllmmCc.',
            '.mmmrrmmmllmmCcg',
            'tmmmmmmmmrrmmCc.',
            't..dddmmmmmddC..',
            '.......ddddd....'],
    'bitten': ['...........b....',
               '.......lbbbmLc..',
               '.....lLLyyylmcg.',
               '...llLLLlyylmCcg',
               '..lllllllllmmCc.',
               '.mmmrrmmmllmmCcg',
               'tmmmmmmmmrrmmCc.',
               't..dddmmmmmddC..',
               '.......ddddd....'],
    'more': ['.........llL....',
             '.......lLLLLlc..',
             '.....lLLLmLllcc.',
             '...llLmLLlmllmCc',
             '..lllllmlllmmCcc',
             '.mmmmmmmdmmmmCcc',
             'tmmmmmmmmdmmmCc.',
             't..dddmmmmmddC..',
             '.......ddddd....'],
    'fall5': ['tm............',
              'mmll..........',
              '.mlLLl........',
              '..mlLLLLl.....',
              '..mmlLLLLLlc..',
              '...mmllLLllCcg',
              '....mmrllllCcc',
              '.....dmmmrmCcg',
              '......ddmmmCc.',
              '........ddd...'],
    'fall1': ['.lc', 'tm.'],
    'fall2': ['..lLc', 'tlmmc', '..d..'],
    'fall3': ['t.......', 'mlLLl...', '.mllLLc.', '..dmmlCc', '....ddC.'],
    'fall4': ['.......lLL..', '.....lLLLlc.', '...llLLllmCc', '.mmmllmmmmCc', 'tmmmmmmmmdC.', 't...ddddd...'],
}


def slanted(rows, by):
    """A drawing with each column moved up or down by its distance from the middle: the same beet, tilted. by > 0: its right end lower."""
    w, h = len(rows[0]), len(rows)
    move = [int(round(by * (i - w / 2))) for i in range(w)]
    lo, hi = min(move), max(move)
    return [''.join(rows[r - move[i]][i] if 0 <= r - move[i] < h else '.' for i in range(w)) for r in range(lo, h + hi)]


def tones(l=0.0):
    return dict(L=(BEET, 8.3 + l), l=(BEET, 7.4 + l), m=(BEET, 6.3 + l), d=(BEET, 4.6 + l), D=(BEET, 3.0 + l), r=(BEET, 5.0 + l), t=(BEET, 5.4 + l), C=(BEET, 6.2 + l), c=(BEET, 9.6 + l), g=('nd_drygrass', 5.2 + .8 * l), y=('nd_dough', 9.4 + l))


def heap(im, art):
    """The near end of another heap, at the right-hand edge: two beets drawn like the great one, a soft shadow under each."""
    x, y = PLAN[art]['heap']
    for a, b, by, flip, l in [(-15, -8, .16, True, -1.5), (-18, 1, 0, False, -.7)]:
        T = Tones()
        on = T.sprite(slanted(BIG['more'], by), x + a, y + b, tones(l), flip=flip)
        mix(im, (shifted(on, 0, 1) | shifted(on, 0, 2) | shifted(on, -1, 1)) & ~on, colours(SNOW, np.array(.8)), .55)
        top = on & ~shifted(on, 0, 1)
        T.put(top & (vn(XX + a, YY, 3.0, 7) > .62), SNOW, 6.4)
        T.lay(im)


# ---- loader and truck: our own shapes and colours

INK = dict(t=('nd_cloth_teal', 3.6), T=('nd_cloth_teal', 5.4), d=('nd_cloth_teal', 2.0), g=('nd_glass', 2.4), G=('nd_glass', 5.6), c=('nd_paint_cream', 6.4), b=('nd_asphalt', 1.4), B=('nd_asphalt', 3.0), h=('nd_steel', 5.6),
           l=('nd_paint_red', 5.6), r=('nd_paint_red', 3.0), R=('nd_paint_red', 4.4), q=('nd_paint_red', 1.8), L=('nd_paint_cream', 6.4), k=('nd_asphalt', .8), s=('nd_steel', 8.6), S=('nd_steel', 5.4), D=('nd_steel', 3.4), w=('nd_headlight', 9.0),
           o=(BEET, 5.4), O=(BEET, 7.4), u=(BEET, 3.4), f=('nd_seedhead', 1.6))
LOADER = {
    'side': ['......TTTTTTT......',
             '......dggfggd......',
             '......dggfggd......',
             '......dgGfggd......',
             '.TTTTTdggfggd......',
             'tttttttdddddtTTT...',
             'tdtdtdtttttttttttt.',
             'tdtbbbbbtttttbbbbb.',
             'ltbbbbbbbttdbbbbbbb',
             'kkbbhhhbbkkkbbhhhbb',
             '..bbhhhbb.kkbbhhhbb',
             '..bbbbbbb...bbbbbbb',
             '...bbbbb.....bbbbb.'],
    'half': ['...TTTTTTTT...',
             '...dgggdggd...',
             '...dgggdggd...',
             '...dgGgdgGd...',
             '..TTTTTTddd...',
             '..tttttttttT..',
             '..ddddddttttT.',
             '..ttttttttttt.',
             'bbdddddtbbbbt.',
             'bbttttttbbbbbb',
             'bbdddddtbbhhbb',
             'bbtlttttbbhhbb',
             'bbb.....bbbbbb',
             '.b.......bbbb.'],
    'away': ['...TTTTTT...',
             '...dggfgd...',
             '...dggfgd...',
             '...dgGfgd...',
             '..TTTTTTTT..',
             '.dttttttttd.',
             'bbbddddddbbb',
             'bBbttttttbBb',
             'bBbddddddbBb',
             'bBbttttttbBb',
             'bBbddddddbBb',
             'bBblttttlbBb',
             'bBb.kkkk.bBb',
             'bbb......bbb'],
}
BUCKET = {
    'level': ['SS........', 'SSS......s', 'SSSS....ss', 'SSSSSSSSs.', '.DDDDDDD..'],
    'full': ['....oO.o..', '.oOoOooOo.', 'SooOoOooOo', 'SSoouooOos', 'SSSSuoooss', 'SSSSSSSSs.', '.DDDDDDD..'],
    'tip': ['..SSSS....', '.SSSSSSs..', '.DSSSSSSs.', '..DDSSSSSs', '....DDSSSs', '......DDs.'],
    'pour': ['..SSSS....', '.SSSSSSoO.', '.DSSSSoOoo', '..DDSOooOo', '....DooOo.', '.....OoooO', '....oO.ou.', '.....ooO..'],
}
TRUCK = ['...................cccccc...',
         'LLLLLLLLLLLLLLLLLL.rfgggr...',
         'rRrrrRrrrRrrrRrrrr.rfgggGr..',
         'rRrrrRrrrRrrrRrrrr.rfggGgr..',
         'rRrrrRrrrRrrrRrrrr.RRRRRRRR.',
         'rRrrrRrrrRrrrRrrrr.rrrrrrrrr',
         'rRrrrRrrrRrrrRrrrr.rrrrrrrrw',
         'qqqqqqqqqqqqqqqqqqkrrrrrrrrr',
         'lkkkkkkkkkkkkkkkkkkkbbbbkkkS',
         '..bbb..bbb.........bbbbbb...',
         '.bbhbbbbhbb........bbhhbb...',
         '.bbbbbbbbbb........bbbbbb...',
         '..bbb..bbb..........bbbb....']
HEAP = ['......OO..........', '....oOooO..Oo.....', '..oOoouoOoOOouO...', '.OoouOooouoOooOou.']

# the loader, pose by pose: view, column of its left edge against the truck's tail, rows its foot lies above the yard's far edge, arm (0 low, 1 high), bucket
LOADS = {0: ('side', -20, 0, 1.0, 'pour'), 1: ('side', -20, 0, 1.0, 'tip'), 4: ('side', -24, 0, .85, 'level'), 5: ('half', -26, 0, 0, None), 6: ('away', -26, 0, 0, None), 9: ('away', -26, 1, 0, None), 18: ('away', -26, 0, 0, None),
         22: ('half', -26, 0, 0, None), 23: ('side', -24, 0, .3, 'full'), 24: ('side', -24, 0, .5, 'full'), 25: ('side', -24, 0, .6, 'full'), 28: ('side', -20, 0, .6, 'full'), 29: ('side', -20, 0, .95, 'full'), 30: ('side', -20, 0, 1.0, 'full')}
# the truck: columns it stands to the right of its place, and whether it is full
TRUCKS = {0: (0, 0), 1: (0, 1), 14: (3, 1), 15: (8, 1), 17: (9, 1), 20: (15, 1), 21: (22, 1), 22: (30, 1), 23: (36, 0), 24: (26, 0), 25: (22, 0), 26: (17, 0), 27: (12, 0), 29: (9, 0), 30: (5, 0), 31: (0, 0)}


def loader(im, art, p):
    P = PLAN[art]
    view, x, up, arm, bucket = last(LOADS, p)
    x, foot = P['load'] + x + P['aside'] * (view != 'side'), P['foot'] + 1 - up       # on the face it digs further to the right, clear of the ears
    T = Tones()
    if view == 'side':
        px, py = x + 13, foot - 7                                           # the arm's pivot
        hx, hy = px + 6 + .8 * np.sin(np.pi * arm), py + 2.5 - (11.5 if art else 10) * arm
        rows = LOADER['side']
        T.sprite(rows, x, foot, INK)
        n = 14
        for i in range(n + 1):
            t = i / n
            a, b = px + (hx - px) * t, py + (hy - py) * t
            T.dot(a, b, 'nd_cloth_teal', 5.8)
            T.dot(a, b + 1, 'nd_cloth_teal', 4.2)
            T.dot(a, b + 2, 'nd_cloth_teal', 2.4)
        b = BUCKET[bucket][0 if art or bucket != 'full' else 1:]
        if not art and bucket == 'pour':
            b = b[:6]
        down = dict(level=2, full=2, tip=3, pour=5 if art else 3)[bucket]
        T.sprite(b, int(round(hx)), int(round(hy)) + down, INK)
    else:
        T.sprite(LOADER[view], x + (2 if view == 'half' else 3), foot, INK)
    mix(im, box(x, foot, x + 20, foot + 1), colours(SNOW, np.array(1.0)), .45)
    T.lay(im)


def truck(im, art, p):
    P = PLAN[art]
    dx, full = last(TRUCKS, p)
    x, foot = P['load'] + dx, P['foot'] + 1
    T = Tones()
    if full:
        T.sprite(HEAP, x, foot - 12, INK)
    T.sprite(TRUCK, x, foot, INK)
    mix(im, box(x, foot, x + 27, foot + 1), colours(SNOW, np.array(1.0)), .45)
    T.lay(im)


# ---- the jackrabbit and its beet

# looking right; k black ear tips and eye, e the ear's grey, w white, l lit by the lamps, s shade, n nose, t tail
HARE = {
    'sit': ['......kk..kk....',
            '......ek..wk....',
            '......ew..ew....',
            '......eww.ew....',
            '.......ew.eww...',
            '.......eww.ew...',
            '........ewwew...',
            '........wwwwww..',
            '.......wwwwkwwl.',
            '.......wwwwwwwwn',
            '.......swwwwwww.',
            '......wwwsswl...',
            '....wwwwwwwwl...',
            '...wwwwwwwwwl...',
            '..wwwwwwwwwwl...',
            '..wwwwsswwwww...',
            '.wwwwwwwsswww...',
            'twwwwwwwwswwl...',
            'twwwwwwwwwswwl..',
            '...wwwwwww.wwww.'],
    'up': ['...kk...........',
           '...ek.kk........',
           '...ewwek......n.',
           '....ewwew..wwww.',
           '....eewew.wwwwl.',
           '.....eewewwkwl..',
           '......eewwwwww..',
           '.......wwwwwl...',
           '......swwwwl....',
           '......wwsswl....',
           '....wwwwwwwwl...',
           '...wwwwwwwwwl...',
           '..wwwwwwwwwwl...',
           '..wwwwsswwwww...',
           '.wwwwwwwsswww...',
           'twwwwwwwwswwl...',
           'twwwwwwwwwswwl..',
           '...wwwwwww.wwww.'],
    'sniff': ['.....kk.kk........',
              '.....ek.wk........',
              '.....ew.ew........',
              '.....eww.ew.......',
              '......eww.ew......',
              '.......ewwew......',
              '........wwwwwww...',
              '.....wwwwwwwkwwl..',
              '...wwwwwwwwwwwwwn.',
              '..wwwwwwwsswwwww..',
              '.wwwwwwwwwwsww....',
              '.wwwwssswwwwl.....',
              'wwwwwwwwsswwl.....',
              'twwwwwwwwswwl.....',
              'twwwwwwwwwswwl....',
              '...wwwwwww.wwww...'],
    'push': ['.......kk.kk.......',
             '.......ek.wk.......',
             '.......ew.ew.......',
             '.......eww.ew......',
             '........ewwew......',
             '.........wwwwww....',
             '........wwwwkwwl...',
             '....wwwwwwwwwwwwn..',
             '..wwwwwwwwsswwww...',
             '.wwwwwwwwwwwwwwwwww',
             'twwwwwsswwwwwl.wwww',
             '.wwwwwwwsswww......',
             '.wwwwwwwwsw........',
             '..swwwwwww.........',
             '.ww..wwww..........',
             'www...www..........'],
    'push2': ['.......kk.kk.......',
              '.......ek.wk.......',
              '.......ew.ew.......',
              '.......eww.ew......',
              '........ewwew......',
              '.........wwwwww....',
              '........wwwwkwwl...',
              '....wwwwwwwwwwwwn..',
              '..wwwwwwwwsswwww...',
              '.wwwwwwwwwwwwwwwwww',
              'twwwwwsswwwwwl.wwww',
              '.wwwwwwwsswww......',
              '.wwwwwwwwsw........',
              '..wwwwwsww.........',
              '...wwwwsw..........',
              '....www.www........'],
    'tall': ['......kk.kk.....',
             '......ek.wk.....',
             '......ew.ew.....',
             '......ew.ew.....',
             '......ew.ew.....',
             '......ewwew.....',
             '.......wwwwww...',
             '......wwwwkwwl..',
             '......wwwwwwwwn.',
             '......swwwwww...',
             '.....wwwssww....',
             '....wwwwwwwwwww.',
             '....wwwwwwwswww.',
             '...wwwwwwwwl....',
             '...wwwwwwwwl....',
             '..wwwwwwwwwl....',
             '..wwwsswwwwl....',
             '.twwwwwsswww....',
             '.twwwwwwswww....',
             '...wwwww.www....',
             '...wwwww.wwww...'],
    'leap': ['.....kk...kk....',
             '.....ek...wk....',
             '.....ew..ew.....',
             '......ew.ew.....',
             '......ew.ew.....',
             '......ewwew.....',
             '.......wwwwww...',
             '......wwwwkwwl..',
             '......wwwwwwwwn.',
             '......swwwwww...',
             '.....wwwssww.ww.',
             '....wwwwwwwwwww.',
             '...wwwwwwwwl....',
             '..wwwwwwwwwl....',
             '.twwwsswwww.....',
             '.twwwwwsww......',
             '...www..www.....',
             '...ww....ww.....',
             '..ww....ww......'],
    'hop': ['.......kkk............',
            '.......kewwkk.........',
            '.........eewwww.......',
            '...........wwwwwwww...',
            '.....wwwwwwwwwwwkwwl..',
            '..twwwwwwwwwsswwwwwwn.',
            '..wwwwwsswwwwwwww.....',
            '.wwwwwwwwsswwwwwww....',
            'wwww..wwwwww...swww...',
            'www..............www..'],
    'land': ['......kk.kk.......',
             '......ek.wk.......',
             '......ew.ew.......',
             '.......ewwew......',
             '........ewwwww....',
             '...wwwwwwwwkwwl...',
             '..wwwwwwwwwwwwwn..',
             '.twwwsswwwwwww....',
             '.twwwwwsswwww.....',
             '..wwwwwwwsww......',
             '....wwww.www......',
             '...www....www.....'],
}
HARE['round'] = [('...' + r[::-1])[:16] for r in HARE['sit'][:11]] + HARE['sit'][11:]      # its head turned back over its body

# pose: drawing, the column of its middle, rows off the ground, looks left
WAY = {0: ('up', 36, 0, 1), 2: ('sit', 36, 0, 1), 3: ('sniff', 37, 0, 1), 7: ('push', 37, 0, 1), 8: ('push2', 33, 0, 1), 9: ('push', 29, 0, 1), 10: ('push2', 25, 0, 1),
       11: ('push', 21, 0, 1), 12: ('push2', 18, 0, 1), 13: ('sit', 17, 0, 1), 15: ('round', 17, 0, 1), 16: ('hop', 22, 1, 0), 17: ('land', 27, 0, 0), 18: ('hop', 32, 1, 0), 19: ('sit', 36, 0, 0), 23: ('round', 36, 0, 0), 24: ('leap', 37, 4, 1),
       25: ('leap', 37, 1, 1), 26: ('sit', 37, 0, 1), 27: ('sniff', 37, 0, 1), 29: ('tall', 37, 0, 1), 30: ('sit', 36, 0, 1), 31: ('up', 36, 0, 1)}


def hare(im, art, p):
    P = PLAN[art]
    kind, x, up, left = last(WAY, p)
    rows = HARE[kind]
    x -= {12: 1, 13: 2, 14: 2, 15: 2}.get(p, 0) * (not art)                 # clear of the loader's wheels
    foot = P['seat'][1] - up
    w = len(rows[0])
    x0 = int(round(x - w / 2))
    mix(im, box(x0 + 1 + up, P['seat'][1], x0 + w - 2 - up, P['seat'][1] + 1), colours(SNOW, np.array(1.0)), .5)
    T = Tones()
    T.sprite(rows, x0, foot, dict(k=('nd_seedhead', .4), e=('nd_drift', 3.4), w=('nd_drift', 7.2), l=('nd_drift', 9.4), s=('nd_drift', 4.2), n=('nd_drift', 4.8), t=('nd_drift', 9.0)), flip=bool(left))
    T.lay(im)


# the beet it pushes: columns to the left of its place, rows it has sunk behind the drift; and the next one, which falls off the truck: column, row and length
PUSH = {0: (0, 0), 7: (1, 0), 8: (5, 0), 9: (9, 0), 10: (13, 0), 11: (17, 0), 12: (20, 0), 13: (23, 3)}
# pose: drawing, tilt, column of its left end, rows of its lowest edge and of its shadow below the yard's far edge (the last on the ground where it will lie)
FALL = {15: ('fall1', 0, 44, -6, 2), 16: ('fall2', 0, 41, 2, 3), 17: ('fall3', 0, 35, 3, 6), 18: ('fall4', -.12, 26, 4, 7), 19: ('fall5', 0, 14, 13, 16)}


def near_beet(im, art, p):
    x, y = PLAN[art]['place']
    T = Tones()
    if p in FALL:
        kind, tilt, a, b, c = FALL[p]
        f = PLAN[art]['foot'] if p < 19 else y - 17
        rows = slanted(BIG[kind], tilt)
        w = len(rows[0])
        oval = ((XX - a - w / 2 + .5) / (w * .42)) ** 2 + ((YY - f - c) / max(.6, w * .11)) ** 2
        mix(im, True, colours(SNOW, np.array(.8)), .6 * np.clip(1.6 - oval, 0, 1))          # its shadow on the snow
        T.sprite(rows, a, f + b, tones(.3))
    elif p < 14 or p > 19:
        dx, dy = last(PUSH, p) if p < 14 else (0, 0)
        up = 2 if p == 20 else p in (8, 10, 12)
        rows = slanted(BIG['lie'], -.14) if p == 20 else BIG['bitten' if 5 <= p < 14 else 'lie']
        on = T.sprite(rows, x - 9 - dx, y + dy - up, tones(.3))
        mix(im, shifted(on, 0, 1) & (YY > y - 3), colours(SNOW, np.array(1.0)), .5)
    T.lay(im)


def trail(im, art, p):
    """The groove the beet leaves in the snow; new snow fills it."""
    x, y = PLAN[art]['place']
    for q in range(8, 14):
        age = p - q
        if 0 <= age < 9:
            x1 = x + 6 - PUSH[q][0]
            mix(im, box(x1, y - 2, x1 + 3, y), colours(SNOW, np.array(1.3)), .5 * (1 - age / 9.0))


LOOSE = [(['clL..', 'Cllmt', '.dd..'], 3, 3), (['....lLc', '.mllllC', 'tmmmmdC', '..ddd..'], 1, 9)]


def loose(im, art):
    """Two beets that have rolled out into the yard, the nearer one larger."""
    for rows, x, down in LOOSE:
        T = Tones()
        on = T.sprite(rows, x, PLAN[art]['foot'] + down, tones(-.3))
        mix(im, shifted(on, 0, 1) & ~on, colours(SNOW, np.array(1.0)), .6)
        T.lay(im)


def drift(im, art):
    """The drift at the left-hand edge, with the hollow behind it."""
    y = PLAN[art]['place'][1]
    top = curve([(-1, y - 9.4), (3, y - 7.6), (6, y - 5.8), (9, y - 3), (12, y - .8), (16, y + .8), (19, y + 2.4), (21, 70)], XX) + .8 * (vn(XX, XX * 0, 4.0, 9) - .5)
    on = YY >= np.round(top)
    d = YY - np.round(top)
    st = np.where(d < 1, 6.4, np.where(d < 2, 5.2, 4.3 - .12 * d)) + .5 * (vn(XX, YY, 5.0, 19) - .5)
    im[on] = colours(SNOW, whole(st, 2))[on]


# beets that slide down the heap when the loader has dug into its foot: pose, column, rows above the foot
SLIDE = [(9, 20, 20), (9, 16, 16), (10, 21, 16), (10, 16, 13), (11, 24, 17), (11, 14, 14), (12, 24, 13), (12, 19, 18), (13, 12, 9), (13, 25, 9), (14, 19, 15), (14, 26, 4), (15, 11, 3)]


def slide(im, art, p):
    T = Tones()
    for q, x, y in SLIDE:
        if q == p:
            T.sprite(['.LL', 'Llm', '.d.'], x + PLAN[art]['aside'], PLAN[art]['foot'] - (y if art else min(14, y * .8)), dict(L=(BEET, 9.2), l=(BEET, 8.0), m=(BEET, 6.4), d=(BEET, 2.4)))
    T.lay(im)


_STILL = {}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    sky(im, art)
    if art not in _STILL:
        _STILL[art] = pile(art)
    masts(im, art)
    _STILL[art].lay(im)
    mix(im, True, colours(NIGHT, np.array(3.0)), .42 * _STILL[art].shade)                      # the shade is blue
    slide(im, art, p)
    yard(im, art, p)
    loose(im, art)
    trail(im, art, p)
    truck(im, art, p)
    loader(im, art, p)
    flakes(im, art, p)
    near_beet(im, art, p)
    hare(im, art, p)
    drift(im, art)
    heap(im, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'beet piles at night')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade(NIGHT, s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
