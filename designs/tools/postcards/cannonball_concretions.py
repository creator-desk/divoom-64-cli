"""cannonball-concretions: a black-billed magpie wants to put a red rose hip by for later, but nothing stays on a ball; North Dakota, for 8 January 2029 (held), on a 64x64 LED panel.

The picture. The foot of a badlands slope in the north unit of Theodore Roosevelt National Park, seen close to in low gold sun. Three great round stones lie in the snow, two more stick up at the lower edge, and one is still held by the clay above. They are concretions: sandstone cemented
into balls, harder than the clay round them, so that they come out of the slope and gather at its foot. Rust-brown skin, faint bedding, cracks, and a pale layer where a shell has come off. The slope behind is level beds of grey, ochre and rust with snow in the gullies. The sun is low at the left: left sides are gold, long blue shadows run to the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The magpie lays the hip on the first stone. It rolls off; the bird dives after it and has it again. It lays it on the second stone, where it rolls off too. On the third it stops and cocks its head. This stone wears a real crown of snow. It sweeps a dent with its bill, sets the hip in it, and the hip stays.
Bill in the air, very proud. Then it steps up onto the snow to admire its work, and under its weight the crown slides off the stone, hip, bird and all.

How the loop closes. The hip is flung over the bird's back and rolls on down to the foot of the first stone. The bird turns round in the heap, watches it go, walks after it, picks it up there and flies up on the first stone with it, where the loop begins. The crown comes back in view: loose snow comes over the rim, runs down the gully that ends right above the third stone, and
heaps up on its bare top. The fallen heap sinks into the snow it lies on. Nothing is changed while it is hidden.

The face. The slope is lower, its skyline from row 18 at the right edge to row 30 in the middle, so the clock and date stand on plain pale blue with the dark text pair; nothing changes at x 10-54 above row 28. The stones are a little smaller and five rows lower. The bird and the tale are the same.

Facts, from written sources. Concretions: the North Dakota Geological Survey's note on them (large spherical sandstone concretions, seldom more than two to three feet across, cemented by calcium carbonate, more resistant than the beds round them and so often found at the base of slopes; a park specimen weathering by concentric peeling) and the National Park Service's page on the
pullout (large round stones, more of them still inside the butte; carving is not allowed). A photographer's page gives up to five feet. The magpie: a 2020 paper in the journal Northwestern Naturalist, on black-billed magpies in Montana seen to cache crab apples and other food in snow: two or three sideways sweeps with the bill, the fruit poked into the pit, then snow swept over it.
Audubon's field guide: 18 to 24 inches long, more berries and seeds in winter, green and blue gloss on wings and tail, big white wing patches.

Sizes. The magpie is 23 columns from bill to tail tip, 0.55 m at about 42 px to the metre, half of it tail. The stones are then 0.55, 0.33 and 0.5 m across in the art (23, 14 and 21 columns), about the two feet of the survey's photograph, and slightly less on the face.

Where it departs from them. The hip is two pixels square, twice to three times life size. A magpie would sweep snow over its cache; this one looks at it instead. A real crown would hardly hold until the bird is on it and then go in one piece. No source found says that magpies take rose hips; they take crab apples and berries. The slope, its beds and the row of stones are made up from their parts, not copied from the pullout.

New here: `slope` with BEDS and GULLIES (beds close to, round spurs seen from the foot); `stone` with STONES, `outline`, `top_of`, `drift`, `cast` and `crown` with CROWNS; `magpie` with BIRD, BILL and INK; `hip`; `slab`, `heap` and `sluff`; the ramps nd_goldsky, nd_goldclay, nd_goldrust, nd_goldgrey, nd_cannonball, nd_innerstone, nd_magpie, nd_magpiegloss, nd_magpiewhite and nd_rosehip.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cannonball-concretions'
FRAMES, SPEED = 48, 200
META = {"title": "Cannonballs", "category": "nature",
        "description": "Great round stones at the foot of a banded badlands slope in North Dakota, in low gold winter sun. A magpie wants to put a red rose hip by for later, but nothing stays on a ball. "
                       "#magpie #badlands #pixelart"}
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
    'nd_goldclay': pk.make_ramp(['#35294E', '#6A4C5C', '#A87850', '#DCA65A', '#F8D48E', '#FFF0CA']),
    'nd_goldrust': pk.make_ramp(['#341C3C', '#643444', '#9C5444', '#CC8054', '#EEB47C', '#FFE4B8']),
    'nd_goldgrey': pk.make_ramp(['#2C2E54', '#54526E', '#868078', '#BCAA84', '#E6D2A0', '#FCF0CE']),
    'nd_cannonball': pk.make_ramp(['#1E1834', '#40304A', '#764640', '#A86C52', '#D6A480', '#FFE2BC']),
    'nd_innerstone': pk.make_ramp(['#302842', '#5E4E5E', '#94785E', '#C8A674', '#ECD4A0', '#FFF2D2']),
    'nd_magpie': pk.make_ramp(['#0A0A1C', '#161A36', '#2A3658', '#4A6086', '#8098B4', '#C8D4DC']),
    'nd_magpiegloss': pk.make_ramp(['#0C1430', '#123A6A', '#16708C', '#2EA498', '#86D8B0', '#E2F8DC']),
    'nd_magpiewhite': pk.make_ramp(['#5A649A', '#8490BC', '#B4BED8', '#DDDDE4', '#FBF2E2', '#FFFCF2']),
    'nd_rosehip': pk.make_ramp(['#3A0A20', '#7C1428', '#C8202A', '#EC4A34', '#FF946C', '#FFE2C8']),
    'nd_goldsky': pk.make_ramp(['#3C6CA8', '#6E9EC8', '#A6C6D0', '#DCDCBC', '#FAE0A4', '#FFF2CC']),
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
FINE = ('nd_apricotdawn', 'nd_bluedusk', 'nd_pinkdusk', 'nd_paleday', 'nd_prairiesnow', 'nd_drift', 'nd_rinkice', 'nd_greenhole', 'nd_halo', 'nd_floodlight', 'nd_goldsky', 'nd_rosedusk', 'nd_pearl',
        'nd_mist', 'nd_sunrise', 'nd_slatecloud', 'nd_dusk', 'nd_night', 'nd_bluehour', 'nd_morning', 'nd_late', 'nd_overcast', 'nd_river', 'nd_blackwater', 'nd_ice', 'nd_foam', 'nd_citywater',
        'nd_snow', 'nd_snowshade', 'nd_nightsnow', 'nd_lampsnow', 'nd_rime', 'nd_rimesun', 'nd_scud', 'nd_hardblue', 'nd_blackriver', 'nd_alpen', 'nd_cloudsea', 'nd_slate', 'nd_frostsky')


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

SNOW = 'nd_prairiesnow'
# sky: (row, step); top: the slope's skyline; foot: the row its beds are counted from; ground: the upper edge of the snow at its foot
# stones: middle, half width, half height; inslope: the one still held by the clay
PLAN = {
    True: dict(
        sky=[(0, 1.6), (6, 3.0), (12, 5.0), (18, 7.0)],
        top=[(0, 13.5), (5, 12), (10, 12.6), (15, 15), (20, 16.2), (25, 14.6), (31, 11), (36, 9.6), (42, 10.2), (46, 9), (49, 6), (54, 5.6), (57, 2.4), (61, 1.6), (64, -1)], foot=47, bed=44,
        ground=[(0, 47), (12, 46.4), (26, 45.6), (40, 44.4), (52, 43), (64, 41.4)],
        a=(17, 46.5, 11.4, 11.0), b=(35, 51.5, 7.0, 6.4), c=(52, 45.5, 10.4, 9.6), front=60, d=(4, 60, 3.8, 3.0), e=(38, 21.4, 4.8, 4.6), f=(57, 60, 4.4, 2.8)),
    False: dict(
        sky=[(0, 1.6), (10, 2.0), (20, 2.9), (25, 4.3), (29, 6.6)],
        top=[(0, 23.5), (5, 23), (9, 25), (13, 28.4), (19, 30.6), (25, 30.2), (30, 28.3), (36, 28.8), (41, 30.4), (46, 29.4), (51, 28.2), (54, 25.4), (57, 24.4), (60, 20.4), (64, 18)], foot=52, bed=49,
        ground=[(0, 51), (12, 50.4), (26, 49.6), (40, 48.4), (52, 47), (64, 45.4)],
        a=(17, 51.6, 10.6, 10.0), b=(35, 55.8, 6.6, 6.0), c=(52, 50.6, 9.8, 9.0), front=62, d=(4, 62, 3.4, 2.6), e=(39, 33.4, 3.6, 3.4), f=(57, 62, 4.0, 2.2)),
}


# ---- the slope: level beds of clay close up, in raking light
# from the foot up: rows of the bed, ramp, step; SNOW is a hard ledge with snow lying on it
BEDS = [(2, 'nd_goldgrey', 3.4), (2, 'nd_goldgrey', 4.6), (1, SNOW, 6.0), (3, 'nd_goldclay', 4.6), (2, 'nd_goldrust', 4.2), (3, 'nd_goldclay', 5.0), (1, SNOW, 7.0), (2, 'nd_goldgrey', 3.2), (5, 'nd_goldgrey', 5.0),
        (2, 'nd_goldrust', 4.2), (1, 'nd_goldrust', 3.4), (1, SNOW, 7.2), (6, 'nd_goldclay', 5.4), (2, 'nd_goldgrey', 3.8), (2, 'nd_goldrust', 4.4), (1, SNOW, 7.2), (12, 'nd_goldclay', 5.4)]
# gullies: column at the foot, lean to the right by 40 rows up, how far up they reach
GULLIES = [(-14, 9, 60), (3, 8, 60), (17, -4, 15), (26, 12, 60), (46, 13, 60), (66, 4, 60), (84, 0, 60)]


def slope(T, art):
    """Bare clay hills close to: beds run through every spur, one or two rows higher round its nose, as seen from the foot; spurs are broad at the foot and narrow above, lit on their left, shaded on their right."""
    P = PLAN[art]
    foot = P['foot']
    top = curve(P['top'], XX) + .9 * (vn(XX / 3.0, 0 * XX, 1.0, 12) - .5)
    on = (YY >= np.round(top)) & (YY <= foot)
    up = P['bed'] - YY
    lit, fold, white = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N), bool)
    near = np.full((N, N), 99.0)
    for c, lean, reach in GULLIES:                                               # each gully: a shaded wall on its left, a lit one on its right, both dying away with distance
        x = XX - (c + lean * up / 40.0 + 1.3 * np.sin(up / 3.7 + c) + .6 * np.sin(up / 1.7 + 2 * c))
        fade = np.clip((reach - up) / 8.0, 0, 1)
        wide = np.clip(9.0 - up * .10, 4.5, 9)
        lit += fade * np.where(x < 0, -2.6 * np.clip(1 + x / wide, 0, 1), 1.5 * np.clip(1 - x / (wide * 1.3), 0, 1))
        near = np.where(fade > .3, np.minimum(near, np.abs(x)), near)
        fold = np.maximum(fold, fade * np.clip(1 - np.abs(x) / (wide * .8), 0, 1))
        white |= (np.abs(x + .3) < np.clip(1.6 - up * .055, .35, 2)) & (up < reach * .72)
    k = np.clip(np.searchsorted(np.cumsum([q[0] for q in BEDS]), up + np.round(1.8 * fold), side='right'), 0, len(BEDS) - 1)
    rill = vn(XX * .62 + .9 * np.sin(up / 2.6) + up * .10, up / 6.0, 1.0, 21)
    lit += np.where(rill > .72, -.9, np.where(rill < .22, .6, 0))
    for n, (_, name, step) in enumerate(BEDS):
        m = on & (k == n)
        T.put(m, name, whole(step + lit * (.8 if name == SNOW else 1), 2))
        if name == SNOW:                                                         # the snow has gone from the sunny side of some ledges
            T.put(m & ((lit > .9) | (vn(XX / 2.7, 0 * XX, 1.0, 23 + n) < .46)), 'nd_goldgrey', whole(3.4 + lit, 2))
    T.put(on & white, SNOW, whole(3.8 + .5 * lit, 2))
    T.put(on & ~shifted(on, 0, 1) & (vn(XX / 3.0, 0 * XX, 1.0, 29) > .42), SNOW, whole(np.where(lit > -.4, 7.4, 5.0), 2))
    return on


def ground(T, art):
    """The snow at the foot: the low sun lies across it in gold; blue in the hollows."""
    P = PLAN[art]
    edge = curve(P['ground'], XX) + 1.6 * (vn(XX / 7.0, 0 * XX, 1.0, 41) - .5)
    d = YY - edge
    on = d >= 0
    roll = np.sin(XX / 8.5 + d / 3.2 + 1.4 * np.sin(XX / 15.0 + 1)) + .6 * np.sin(XX / 5.2 - d / 2.1 + 2)
    base = np.interp(d, [0, 2, 9, 20], [4.4, 6.0, 6.7, 6.3])
    T.put(on, SNOW, whole(base + .7 * roll, 4))
    return on


# ---- the stones
# cracks and bands as points from the middle, in columns and rows of a stone 20 high; peel: where a shell of the skin has come off, from one angle to another (0 right, 90 down) outside a share of the radius
STONES = {
    'a': dict(seed=3, tilt=.10, bands=[(-4.5, -.9), (.6, .7), (1.8, -1.0), (6.0, -.8)], cracks=[[(1, -8), (2, -5), (1, -3), (3, 0), (2, 3)], [(3, 0), (6, 1), (8, 3)]], peel=(118, 205, .66)),
    'b': dict(seed=8, tilt=-.35, bands=[(-2.5, .8), (-1.0, -1.0), (4.0, -.8)], cracks=[[(-7, -4), (-3, -2), (-1, 2), (3, 4), (4, 8)], [(-1, 2), (-4, 5)]], peel=(-150, -78, .62)),
    'c': dict(seed=14, tilt=.05, bands=[(-1.6, -1.0), (-.4, .6), (4.4, -1.1)], cracks=[[(7, -7), (3, -3), (-2, -1), (-4, 4), (-3, 8)], [(3, -3), (6, 0), (9, 0)]], peel=(150, 232, .74)),
    'd': dict(seed=21, tilt=.2, bands=[(0, -.9)], cracks=[], peel=None),
    'e': dict(seed=27, tilt=-.1, bands=[(-1, -1.0), (3, -.8)], cracks=[[(3, -9), (5, -2), (2, 3)]], peel=None),
    'f': dict(seed=33, tilt=.0, bands=[(-1, 1.0), (2, -1.0)], cracks=[[(-1, -9), (1, 0), (0, 8)]], peel=(-60, 90, .3)),
}
# snow on the crowns, from the column of its left end: rows deep. Blown to the right, thin at the left, torn
CROWNS = {'a': (-2, [1, 2, 3, 3, 2, 2, 1]), 'b': (-3, [1, 2, 2, 2, 2, 1]), 'c': (-3, [2, 3, 4, 5, 5, 5, 4, 4, 4, 3, 3, 2]), 'd': (-1, [1, 1, 1, 1]), 'e': (-2, [2, 2, 2, 1, 1]), 'f': (-3, [1, 1])}


def outline(art, key):
    """A stone's mask: round, but no ball: its edge wanders and has a flat or two."""
    cx, cy, a, b = PLAN[art][key]
    u, v = (XX - cx) / a, (YY - cy) / b
    w = np.arctan2(v, u)
    s = STONES[key]['seed']
    r = 1 + (.045 * np.sin(3 * w + s) + .035 * np.sin(5 * w + 2 * s)) * min(1, a / 9)
    return u, v, tidy(u * u + v * v <= r * r)


def top_of(art, key, dx=0):
    """The row just above a stone at a column from its middle."""
    m = outline(art, key)[2]
    return int(np.nonzero(m[:, int(round(PLAN[art][key][0] + dx))])[0].min()) - 1


def stone(T, art, key, shade=0.0):
    cx, cy, a, b = PLAN[art][key]
    u, v, on = outline(art, key)
    S = STONES[key]
    nz = np.sqrt(np.clip(1 - u * u - v * v, 0, 1))
    light = np.clip(-.80 * u - .34 * v + .42 * nz, -.3, 1)
    tone = 2.1 + 5.5 * np.clip(light, 0, 1) + 1.0 * (vn(XX, YY * 1.4, 1.7, S['seed']) - .5)
    q = 10 * v + S['tilt'] * 10 * u * a / b                                     # rows of a stone 20 high, along its bedding
    for at, by in S['bands']:
        m = np.abs(q - at + .9 * (vn(XX / 3.0, 0 * XX, 1.0, S['seed'] + 5) - .5)) < 5.4 / b
        tone = tone + np.where(m & (vn(XX / 2.6, YY, 1.0, S['seed'] + int(at)) > .22), by, 0)
    T.put(on, 'nd_cannonball', whole(tone, 2))
    if S['peel']:                                                               # the layer underneath, paler, below the broken edge of the shell
        lo, hi, share = S['peel']
        w = (np.degrees(np.arctan2(v, u)) - lo) % 360
        m = on & (u * u + v * v > (share + .05 * np.sin(w / 9.0)) ** 2) & (w < hi - lo)
        T.put(m, 'nd_innerstone', whole(tone + .2, 2))
        rim = m & (shifted(on & ~m, -1, 0) | shifted(on & ~m, 0, -1) | shifted(on & ~m, 0, 1))
        T.put(rim, 'nd_cannonball', whole(tone * .5, 2))
    for line in S['cracks']:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            n = int(max(abs(x1 - x0) * a, abs(y1 - y0) * b) / 10 * 2) + 1
            for z in np.linspace(0, 1, n):
                x, y = int(round(cx + (x0 + (x1 - x0) * z) * a / 10)), int(round(cy + (y0 + (y1 - y0) * z) * b / 10))
                if 0 <= x < N and 0 <= y < N and on[y, x]:
                    T.dot(x, y, 'nd_cannonball', max(.2, tone[y, x] * .35 - .4))
    T.lift(on & ~shifted(on, 1, 0) & (YY < cy + b * .5), 1.0)                    # the sun on the left edge
    if shade:
        T.lift(on & (v > shade), -1.6)
    return on


def cast(T, art, key, long):
    """A long blue shadow on the snow, away from the sun, narrowing."""
    cx, cy, a, b = PLAN[art][key]
    t = (XX - cx) / (a + long)
    off = YY - (cy + b * .62) - .20 * (XX - cx)
    on = (t > 0) & (t < 1) & (np.abs(off) < b * .42 * np.sqrt(np.clip(1 - t, 0, 1)) + .3) & T.isa(SNOW)
    T.put(on, SNOW, whole(2.0 + 1.0 * t, 4))


def drift(T, art, key):
    """Snow against a stone's foot: it covers the lowest rows, a little higher at the right, with a blue line where it meets the rock and the sun on its left end."""
    cx, cy, a, b = PLAN[art][key]
    e = np.abs(XX - cx) / a
    lip = np.round(cy + b * (.88 - .40 * np.clip(e, 0, 1.2) ** 2) + 1.2 * (vn(XX / 3.0, 0 * XX, 1.0, STONES[key]['seed'] + 9) - .5))
    on = (YY >= lip) & (e <= 1.02) & (YY <= lip + 1 + 2 * (1 - e))
    T.put(on, SNOW, whole(np.where(XX < cx - a * .45, 7.0, 2.4 + .5 * (YY - lip)), 4))
    T.put((YY > lip) & T.isa('nd_cannonball', 'nd_innerstone') & (e <= 1.1) & (YY <= cy + b + 2) & (YY > cy), SNOW, 2.6)
    T.put(on & (YY == lip) & (XX > cx - a * .55), SNOW, 1.8)


def crown(T, art, key, dent=0, dx=0, dy=0):
    """The snow on a stone: it follows the top, and its lower edge is torn. dent: rows scraped out of it; dx, dy: how far it has slid."""
    x0, deep = CROWNS[key]
    cx = PLAN[art][key][0]
    if dent > 1:                                                                # what it scraped out lies as a rim beyond the dent
        y = top_of(art, key, x0 + DENT[1] + 1) + 1
        for i, j, s in ((1, -1, 7.4), (1, -2, 8.6), (2, -1, 7.0), (3, 0, 6.0)):
            T.dot(cx + x0 + DENT[1] + i + dx, y + j + dy, SNOW, s)
    for i, n in enumerate(deep):
        y = top_of(art, key, x0 + i) + 1 - (len(deep) > 6 and 1 < i < len(deep) - 2) - (key == 'c' and 2 < i < 8)
        cut = dent if i in DENT else 0
        for j in range(cut, n):
            T.dot(int(round(cx + x0 + i)) + dx, y + j + dy, SNOW, 9.2 - 1.3 * j - (2.2 if i > len(deep) * .65 else 0) - (1.6 if cut else 0))


DENT = (6, 7)                                                                  # the columns of the crown in which it scrapes


# ---- the magpie, drawn looking right; (13, last row) stands on its perch
# k black, K its sheen, g G gloss of wing and tail, w W white, s white in shade, b bill, e eye, l leg
INK = dict(k=('nd_magpie', 1.0), K=('nd_magpie', 4.0), g=('nd_magpiegloss', 3.4), G=('nd_magpiegloss', 6.0), t=('nd_magpiegloss', 2.2), w=('nd_magpiewhite', 8.6), W=('nd_magpiewhite', 10), s=('nd_magpiewhite', 4.6),
           b=('nd_magpie', .4), B=('nd_magpie', 4.6), e=('nd_magpie', 8.0), l=('nd_magpie', 1.4))
BIRD = {
    'up': ['................Kkkk....',
           '...............KkkkkB...',
           '...............kkkekbbb.',
           '...............kkkkkk...',
           '..............kkkkkk....',
           '............wWWkkkkk....',
           '...........gWWWkkkkk....',
           '.........gGGwwkkkkk.....',
           '.......tgGGgkkkkkk......',
           '.....ttGgkkkkkwwww......',
           '...ttGgt...kwwws........',
           '.ttGgt......l.l.........',
           'tGgt........l.l.........'],
    'proud': ['.....................bbb',
              '.................KkkBbb.',
              '................Kkkekk..',
              '................kkkkkk..',
              '...............kkkkkk...',
              '............wWWkkkkkkk..',
              '..........ggWWWkkkkkkk..',
              '........tgGGwwkkkkkkkk..',
              '......ttGGggkkkkkkkkk...',
              '....ttGgt.kkkkwwwwww....',
              '..ttGgt.....swwwws......',
              '.tGgt.......l.l.........',
              '............l.l.........'],
    'cock': ['................Kkkk....',
             '...............Kkkekk...',
             '...............kkkkkkb..',
             '...............kkkkkbbb.',
             '..............kkkkkk....',
             '............wWWkkkkk....',
             '...........gWWWkkkkk....',
             '.........gGGwwkkkkk.....',
             '.......tgGGgkkkkkk......',
             '.....ttGgkkkkkwwww......',
             '...ttGgt...kwwws........',
             '.ttGgt......l.l.........',
             'tGgt........l.l.........'],
    'low': ['................Kkkk....',
            '...............Kkkkkk...',
            '............wWWkkkkek...',
            '..........gWWWWkkkkkkb..',
            '........gGGWWwkkkkk.bb..',
            '......tgGGggkkkkkk...bb.',
            '....ttGGkkkkkkkkk.......',
            '..ttGgt.kkkkwwww........',
            '.tGgt......swws.........',
            'tGt.........l.l.........',
            '............l.l.........'],
    'down': ['.tt.....................',
             'tGGgt...................',
             '.tgGGgt.................',
             '...tgGGgg...............',
             '.....tgGGgwW............',
             '.......ggGGWWWk.........',
             '........kkgwWWkkk.......',
             '.........kkkkkkkkkkk....',
             '..........swwwkkkkkkK...',
             '...........swwwkkkekk...',
             '............l.l.kkkkkb..',
             '............l.l....bbb..',
             '............l.l.....bb..'],
    'fly': ['.....sWWs...............',
            '.....kWWWWk.............',
            '......kWWWgk....Kkk.....',
            '.......kWWGgk..KkkkkB...',
            '........gGGgWWkkkkekbbb.',
            '....tttggGgWWWkkkkkk....',
            '.tGGGGGgkkkkkkkkkkk.....',
            'tggttt..kkkwwwwwkk......',
            '...........swwws........',
            '............l..l........'],
    'sit': ['................Kkkk....',
            '...............KkkkkB...',
            '...............kkkekbbb.',
            '.tt............kkkkkk...',
            '.tGGt.........kkkkkk....',
            '...tGGg.....wWWkkkkk....',
            '.....tGGg..wWWWkkkkk....',
            '.......gGGGGwwkkkkk.....',
            '........gGgkkkkkkww.....',
            '.........kkkkwwwwww.....'],
    'slip': ['...WWs..................',
             '..sWWWk.........KKkk....',
             '...kWWWk.......KkkkkB...',
             '....gWWGk......kkkekbbb.',
             '.....gGGgkWWk.kkkkkk....',
             '......gGGkWWWkkkkkk.bb..',
             '.......gkkkkkkkkkkk.....',
             '.....tGkkkkkkkwwwwk.l...',
             '...tGGgt.kkkwwwwwsll....',
             '.tGGgt.....swwww........'],
}
# where each pose holds what it carries, from the foot
BILL = {'up': (10, -10), 'proud': (10, -13), 'cock': (9, -8), 'low': (9, -6), 'down': (8, 0), 'fly': (10, -5), 'slip': (11, -6), 'sit': (10, -8)}


def magpie(T, pose, x, foot, flip=False):
    rows = BIRD[pose]
    T.sprite(rows, x - (len(rows[0]) - 1 - 13 if flip else 13), foot, INK, flip)


def hip(T, x, y, turn=0):
    """The rose hip: two pixels square, with the dry tip of its flower at one side, which turns as it rolls."""
    for i, (a, b) in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        T.dot(x + a, y + b, 'nd_rosehip', (6.6, 4.8, 3.0, 4.4)[i])
    if turn:
        a, b = {1: (2, 0), 2: (1, 2), 3: (-1, 1), 4: (0, -1)}[turn]
        T.dot(x + a, y + b, 'nd_earth', 1.4)


# ---- the tale, pose by pose. Each bird: drawing, where it stands (a stone and the column from its middle, or a column and the row from the front snow), turned to the left, hip in its bill
TALE = {
    0: ('up', 'a', -3, 0, 1), 1: ('up', 'a', -3, 0, 1), 2: ('down', 'a', -3, 0, 1), 3: ('cock', 'a', -3, 0, 0), 4: ('cock', 'a', -3, 0, 0), 5: ('low', 'a', -3, 0, 0),
    6: ('fly', 25, -11, 0, 1), 7: ('up', 'b', -4, 0, 1), 8: ('down', 'b', -4, 0, 1), 9: ('cock', 'b', -4, 0, 0), 10: ('low', 'b', -4, 0, 0), 11: ('fly', 37, -13, 0, 1), 12: ('up', 'c', -5, 0, 1), 13: ('cock', 'c', -5, 0, 1),
    14: ('down', 'c', -6, 0, 1), 15: ('down', 'c', -4, 0, 1), 16: ('cock', 'c', -5, 0, 0), 17: ('proud', 'c', -5, 0, 0), 18: ('proud', 'c', -5, 0, 0), 19: ('low', 'c', -3, 0, 0), 20: ('low', 'c', -3, 0, 0),
    21: ('slip', 48, 'slide', 0, 0), 22: ('slip', 47, 'slide', 0, 0), 23: ('slip', 45, 'slide', 0, 0), 24: ('slip', 44, 'slide', 0, 0), 25: ('slip', 44, -5, 0, 0), 26: ('sit', 42, -2, 1, 0), 27: ('sit', 42, -2, 1, 0),
    28: ('up', 41, -2, 1, 0), 29: ('low', 37, 0, 1, 0), 30: ('down', 33, 0, 1, 1), 31: ('fly', 26, -8, 1, 1)}
SLIDE = {True: {21: (-1, 1), 22: (-3, 5), 23: (-5, 9), 24: (-6, 14)}, False: {21: (-1, 1), 22: (-3, 4), 23: (-5, 8), 24: (-6, 12)}}      # how far the crown has slid, and the bird with it


def hips(p, art):
    """Where the hip lies when no bill holds it: column, row of its upper left corner, how it is turned."""
    P = PLAN[art]
    on = lambda key, dx: (int(P[key][0] + dx), top_of(art, key, dx) - 1)
    g = P['front']
    if p == 3:
        return (*on('a', 5), 1)
    if p == 4:
        return (*on('a', 7), 2)
    if p == 5:
        x, y = on('a', 10)
        return x, y, 3
    if p == 9:
        return (*on('b', 4), 1)
    if p == 10:
        return (*on('b', 6), 2)
    if 16 <= p <= 20:
        x, y = on('c', 3)
        return x, y + 1, 4
    if p in SLIDE[art]:
        x, y = on('c', 3)
        a, b = SLIDE[art][p]
        return x + a + (p > 21), y + 1 + b - (p > 21), 4
    return {25: (39, g - 13, 1), 26: (31, g - 4, 2), 27: (25, g, 3), 28: (24, g, 4), 29: (24, g, 4)}.get(p)


def slab(T, x, y, half, torn):
    """The crown on its way down: one lump of snow, tilted, with crumbs above it."""
    d = YY - y - .16 * (x - XX)
    on = ((XX - x) / half) ** 2 + (d / 2.5) ** 2 < 1 - .3 * vn(XX / 1.8, YY / 1.8, 1.0, torn)
    T.put(on, SNOW, whole(8.6 - 1.4 * d, 2))


def heap(T, art, p):
    """The fallen snow: a torn heap that settles into the snow it lies on."""
    if not 25 <= p <= 30:
        return
    high, half = {25: (5, 8), 26: (3.6, 10), 27: (3.4, 10), 28: (2.6, 9.6), 29: (2, 9), 30: (1.4, 7)}[p]
    g = PLAN[art]['front'] + 1
    x = XX - 44
    lip = g - high * np.sqrt(np.clip(1 - (x / half) ** 2, 0, 1)) + 1.6 * (vn(XX / 2.2, 0 * XX, 1.0, 61) - .5)
    on = (np.abs(x) < half) & (YY >= np.round(lip)) & (YY <= g)
    T.put(on, SNOW, whole(8.8 - .35 * np.clip(x + 3, 0, 9) - 1.2 * (YY - np.round(lip)), 2))


def puff(T, spots):
    for x, y, s in spots:
        if 0 <= x < N and 0 <= y < N:
            T.dot(x, y, SNOW, s)


def sluff(T, art, p):
    """Loose snow comes over the rim and runs down the gully onto the bare stone."""
    if not 26 <= p <= 28:
        return
    P = PLAN[art]
    end = top_of(art, 'c', 0)
    rim = float(curve(P['top'], 58)) + 1
    tip, tail = {26: (.55, 0), 27: (1.05, .3), 28: (1.05, .8)}[p]
    a, b = rim + (end - rim) * tail, rim + (end - rim) * tip
    up = P['bed'] - YY
    x = XX - (46 + 13 * up / 40.0 + 1.3 * np.sin(up / 3.7 + 46) + .6 * np.sin(up / 1.7 + 92))
    t = np.clip((YY - a) / max(b - a, 1), 0, 1)
    on = (YY >= a) & (YY <= b) & (np.abs(x) < .6 + 1.9 * t + .9 * (vn(XX / 2.0, YY / 2.0 + p, 1.0, 71) - .5)) & ((YY > 27) | (XX > 54))              # clear of the clock's box on the face
    T.put(on, SNOW, whole(5.4 + 2.6 * t + 1.4 * (vn(XX / 1.8, YY / 1.8 + 3 * p, 1.0, 73) - .5) - .6 * (x > .5), 2))


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    T.put(np.ones((N, N), bool), 'nd_goldsky', whole(sky_steps(P['sky'], YY), 4))
    slope(T, art)
    cx, cy, a, b = P['e']
    T.lift(T.isa('nd_goldclay', 'nd_goldrust', 'nd_goldgrey', SNOW) & (((XX - cx - 3.4) / (a + 1)) ** 2 + ((YY - cy - 1.4) / b) ** 2 < 1), -1.8)
    stone(T, art, 'e')
    crown(T, art, 'e')
    sluff(T, art, p)
    ground(T, art)
    for key, long in (('c', 16), ('a', 22), ('b', 12), ('d', 12), ('f', 6)):
        cast(T, art, key, long)
    for key in 'cabdf':
        stone(T, art, key)
        drift(T, art, key)
        if key != 'c':
            crown(T, art, key)
        elif p < 21 or p > 27:
            crown(T, art, key, dent=1 if p == 15 else 2 if 15 < p < 21 else 0)
        elif p == 27:                                                           # the first of the new snow
            puff(T, [(int(P['c'][0]) + i, top_of(art, 'c', i) + j, 7.6 - j) for i in range(-1, 6) for j in (0, 1)])
    g = P['front']
    look, at, off, left, held = TALE[p]
    if isinstance(at, str):
        x, y = int(P[at][0] + off), top_of(art, at, off)
    elif off == 'slide':
        x, y = at, top_of(art, 'c', -2) + SLIDE[art][p][1]
    else:
        x, y = at, g + off
    if p == 21:
        crown(T, art, 'c', 2, *SLIDE[art][p])
    elif p in SLIDE[art]:
        slab(T, x + 1, y + 1, 7.4, p)
        puff(T, [(x + i, y + j, 7.0) for i, j in ((9, -4), (11, -2), (8, -7), (-9, 1), (-8, 3))[:p - 20]])
    magpie(T, look, x, y, bool(left))
    if held:
        a, b = BILL[look]
        hip(T, x - a - 1 if left else x + a, y + b, 0)
    elif hips(p, art):
        hip(T, *hips(p, art))
    if p == 14:
        puff(T, [(x + i, y + j, s) for i, j, s in ((11, -1, 8.0), (12, -2, 7.6), (13, -2, 8.0), (12, -4, 7.0), (14, -5, 7.0), (15, -3, 7.0))])
    if p == 15:
        puff(T, [(x + i, y + j, s) for i, j, s in ((5, -1, 8.6), (4, -1, 8.0), (3, -2, 7.4), (10, -1, 8.0), (11, 0, 8.0), (13, -1, 7.0))])
    heap(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cannonball concretions')


if __name__ == '__main__':
    skies = {'pale winter sky': [(y, pk.shade('nd_goldsky', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
