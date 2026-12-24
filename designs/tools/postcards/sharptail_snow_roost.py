"""sharptail-snow-roost: a little snow slips off a blade of grass, sharp-tailed grouse burst out of the drift they slept in, and one of them sleeps on; North Dakota, for 13 January 2029 (held), on a 64x64 LED panel.

The picture. One broad drift on the open prairie just before the sun is up. The sky is violet, rose and gold; the wind has cut a single long lip in the snow, bright along its edge and deep blue below. A few dry stems stand in it, one bowed under a clump of snow. Four grouse lie under the snow in a slanting row, the nearest at the left, the farthest at the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; frame 0 is the fifth of them). It is still. The clump slips off the stem and drops on the roof of the nearest roost. That is all it takes: the first grouse bursts out and leaves at the left, the next, woken by the first, goes off to the right, and the third flies away over the crest until it is a speck. A row of round holes is left.
Then a head comes out of a small hole between them, with snow on its crown and its eyes shut. It opens an eye, looks left along the empty holes, looks right, looks up. Nobody.

How the loop closes. It was a false alarm, so they come back the way they went, one by one, and dive head first into the loose snow. Each roof falls in behind its bird and the powder fills the hollow. The powder also settles on the stem and bows it again, ready to fall. The sleeper has shut its eyes again by then, and sinks out of sight under the last of it. Nothing is changed while it is hidden, and the light need not move.

The face. The horizon lies on row 33 and the birds leave below row 28, so the clock and date stand on plain rose with the dark text pair; nothing changes at x 10-54 above row 28. In the art the horizon is on row 27 and the birds climb into the sky. The birds and the tale are the same.

Facts, from written sources. North Dakota Game and Fish: sharp-tailed grouse often burrow into the snow to roost in harsh weather; the bird is about 17 inches long. Alaska Department of Fish and Game: they burrow into snow at night for insulation and concealment; the field marks are the short pointed tail and the white spots on the wings. United States Geological Survey: a short crest, white outer tail feathers, legs feathered to the toes.
How grouse go in and come out is best described for the ruffed grouse (the journal Northeastern Naturalist, special issue 7): they dive into the snow in flight; dens lie together, up to five within 10 metres; longer tunnels have a small round peek-hole; the marks of one or two wing beats lie at the exit, and some birds walk out.

Sizes. The nearest bird is 24 columns from bill to tail, 0.43 m at about 55 px to the metre; its hole of 13 columns is then 0.24 m across. The others are drawn at 0.9 and 0.6 of it, farther up the slope.

Where it departs from them. No source found tells of a flock of sharp-tails set off by falling snow, or going back to bed at once: that is the tale. Each bird returns to its own hole, where a real one would take fresh snow. The roosts are closer together than life, and the clump of snow is large. The powder settles in a second or two.

New here: `grouse` with BODY, NECK, HEAD, TAIL, WING and FAR (a bird kept as outlines in its own units, so that it can climb, turn, dive and shrink), `sleeper` with THROAT, `drift` with its lip and swell, `hole`, `mound`, `dent`, `thrown`, `powder` with CRUMBS, `spill`, `blade` and `grass`; the ramps nd_rosedawn, nd_rosedrift, nd_sharptail and nd_roosthole.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sharptail-snow-roost'
FRAMES, SPEED = 48, 200
META = {"title": "Out of the Snow", "category": "nature",
        "description": "A smooth drift at sunrise on the North Dakota prairie. A little snow slips off a blade of grass, and one after another sharp-tailed grouse burst out of the drift where they slept. One of them sleeps on. "
                       "#grouse #snow #pixelart"}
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
    'nd_rosedawn': pk.make_ramp(['#302E62', '#62528E', '#A06A9C', '#DC8E9C', '#F8BC94', '#FFE6B4']),
    'nd_rosedrift': pk.make_ramp(['#2C2E6E', '#4E4E98', '#7C70B6', '#C08CB4', '#F4BCAE', '#FFE8CC']),
    'nd_sharptail': pk.make_ramp(['#2E1C30', '#5E3E3C', '#946848', '#C6986C', '#ECCEA8', '#FFF6E4']),
    'nd_roosthole': pk.make_ramp(['#1E2460', '#333C82', '#5058A2', '#7C78BE', '#B098CC', '#E4C0CC']),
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
FINE = ('nd_apricotdawn', 'nd_bluedusk', 'nd_pinkdusk', 'nd_paleday', 'nd_prairiesnow', 'nd_drift', 'nd_rinkice', 'nd_greenhole', 'nd_halo', 'nd_floodlight', 'nd_goldsky', 'nd_rosedawn',
        'nd_rosedrift', 'nd_rosedusk', 'nd_pearl', 'nd_mist', 'nd_sunrise', 'nd_slatecloud', 'nd_dusk', 'nd_night', 'nd_bluehour', 'nd_morning', 'nd_late', 'nd_overcast', 'nd_river', 'nd_blackwater',
        'nd_ice', 'nd_foam', 'nd_citywater', 'nd_snow', 'nd_snowshade', 'nd_nightsnow', 'nd_lampsnow', 'nd_rime', 'nd_rimesun', 'nd_scud', 'nd_hardblue', 'nd_blackriver', 'nd_alpen', 'nd_cloudsea',
        'nd_slate', 'nd_frostsky')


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


# ---- the grouse, drawn as outlines in its own units: 20 from chest to tail tip, looking right, rows down, the middle of the body at (0, 0)

def spline(pts, n=6):
    """A closed smooth outline through points."""
    P = np.array(pts, float)
    a, b, c, d = np.roll(P, 1, 0), P, np.roll(P, -1, 0), np.roll(P, -2, 0)
    t = np.linspace(0, 1, n, endpoint=False)[None, :, None]
    a, b, c, d = (q[:, None, :] for q in (a, b, c, d))
    return (.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3)).reshape(-1, 2)


def within(pts, x, y):
    """Which of the points (x, y) lie inside an outline."""
    on = np.zeros(x.shape, bool)
    q = np.roll(pts, 1, 0)
    for (xi, yi), (xj, yj) in zip(pts, q):
        if yi != yj:
            on ^= ((yi > y) != (yj > y)) & (x < (xj - xi) * (y - yi) / (yj - yi) + xi)
    return on


BODY = spline([(6.4, -3.4), (3, -4.2), (-1, -4.0), (-5, -2.6), (-6.6, -.4), (-4.8, 2.2), (-1, 4.0), (3, 4.0), (6.2, 2.0), (7.6, -.8)])
NECK = spline([(3.6, -3.4), (5.8, -5.4), (8.4, -5.6), (9.6, -3.4), (8.0, .4), (5, 1.0)])
HEAD = spline([(5.9, -5.0), (6.4, -6.8), (8.4, -7.3), (10.4, -6.2), (10.8, -4.6), (9.8, -3.0), (7.6, -2.8)])
CREST = np.array([(4.6, -7.6), (7.4, -7.4), (6.2, -5.4)])
BILL = np.array([(10.2, -5.8), (12.7, -4.3), (10.4, -3.7)])
TAIL = np.array([(-4.6, -2.6), (-9.0, -2.6), (-12.8, -.9), (-9.2, .9), (-4.6, 1.6)])                    # a wedge, short and pointed
FEET = np.array([(-2.4, 3.0), (.4, 3.6), (-2.4, 5.4), (-4.8, 5.6), (-4.4, 4.2)])
# the near wing, from the shoulder round its tip and back to the flank
WING = {
    'up': spline([(3.4, -2.4), (2.4, -6.6), (-.6, -11.6), (-3.8, -15.4), (-6.2, -16.6), (-6.6, -14.6), (-8.4, -14.6), (-7.8, -12.0), (-8.0, -10.6), (-6.2, -7.8), (-3.4, -2.2)]),
    'high': spline([(3.8, -2.2), (.6, -6.0), (-4.6, -9.4), (-10.2, -11.8), (-12.6, -11.4), (-11.2, -9.6), (-12.0, -8.4), (-9.6, -7.2), (-7.4, -4.6), (-3.4, -1.2)]),
    'level': spline([(3.8, -2.4), (2.0, .8), (-2.2, 3.6), (-7.6, 5.6), (-10.6, 5.2), (-9.6, 3.6), (-10.4, 2.2), (-7.0, .2), (-3.4, -2.6)]),
    'down': spline([(3.8, -2.4), (5.4, 2.2), (5.6, 7.0), (4.0, 11.2), (2.0, 12.4), (1.2, 10.6), (-.8, 10.6), (-1.0, 7.6), (-2.8, 3.0), (-3.4, -1.8)]),
    'cup': spline([(4.0, -2.8), (4.6, .4), (2.0, 3.8), (-2.6, 6.4), (-7.0, 7.2), (-8.0, 5.6), (-6.6, 3.0), (-4.6, 0), (-3.4, -2.4)]),
    'fold': spline([(4.2, -3.0), (2.0, -4.0), (-3, -3.8), (-7.6, -1.6), (-8.2, -.4), (-4.4, 1.2), (.6, 1.8), (3.8, .4)]),
}
# the far wing, seen past the body
FAR = {
    'up': spline([(4.6, -3.2), (7.0, -7.4), (7.8, -12.2), (6.8, -16.0), (4.6, -16.6), (3.6, -13.4), (2.6, -12.6), (2.4, -8.4), (1.2, -3.6)]),
    'high': spline([(4.4, -3.4), (4.4, -8.2), (2.4, -12.8), (-.8, -15.4), (-2.6, -14.4), (-2.4, -11.8), (-2.8, -9.8), (-.8, -4.0)]),
    'level': spline([(4.0, -3.2), (2.0, -6.6), (-2.0, -9.4), (-6.0, -10.4), (-7.0, -9.0), (-5.0, -6.8), (-2.0, -3.6)]),
    'down': spline([(5.4, -1.0), (8.2, 2.8), (9.4, 7.2), (8.2, 9.6), (6.6, 8.4), (5.6, 5.0), (4.0, 1.0)]),
    'cup': spline([(4.4, -3.2), (3.6, -5.8), (.2, -7.6), (-4.6, -7.8), (-5.8, -6.4), (-3.4, -4.6), (-1.0, -3.4)]),
    'fold': None,
}


# marks in the bird's units: dark arrows on back and flank, white spots across the wing (along it, across it, both 0-1)
ARROWS = [(4.6, -2.4), (1.4, -3.0), (-1.8, -2.8), (-4.6, -1.4), (5.6, .8), (3.0, 1.2), (.4, 1.6), (-2.4, 1.0), (4.4, 2.8), (1.6, 3.2)]


def grouse(T, x, y, size=1.0, climb=0.0, wing='up', left=False, feet=False, keep=None, dim=0.0):
    """A whole bird. climb: degrees its head is above its tail; keep: the pixels in which it shows (the rest is still under the snow). Returns its mask."""
    k = 4
    g = (np.arange(N * k) + .5) / k
    px, py = np.meshgrid(g - .5 - x, g - .5 - y)
    if left:
        px = -px
    c, s = np.cos(np.radians(climb)), np.sin(np.radians(climb))
    u, v = (px * c - py * s) / size, (px * s + py * c) / size
    layer = np.zeros(u.shape, int)
    W = WING[wing]
    shapes = []
    if FAR[wing] is not None:
        shapes.append((1, FAR[wing]))
    if feet:
        shapes.append((2, FEET))
    shapes += [(3, TAIL), (4, BODY), (4, NECK)] + ([(6, CREST)] if wing != 'fold' else []) + [(5, HEAD), (7, BILL), (8, W)]
    if wing in ('up', 'high'):                                               # a raised wing stands behind the head
        shapes = [q for q in shapes if q[0] != 8] + [(8, W)]
    for n, pts in shapes:
        layer[within(pts, u, v)] = n
    votes = np.stack([(layer == n).reshape(N, k, N, k).sum((1, 3)) for n in range(9)])
    on = votes[1:].sum(0) >= k * k * .5
    part = np.where(on, votes[1:].argmax(0) + 1, 0)
    U = u.reshape(N, k, N, k).mean((1, 3))
    V = v.reshape(N, k, N, k).mean((1, 3))
    if keep is not None:
        part = np.where(keep, part, 0)
    ink = 'nd_sharptail'
    T.put(part == 1, ink, np.interp(np.hypot(U - 2, V + 2), [0, 6, 10, 14], [6.2, 6.0, 5.2, 4.4]) - .7 * (np.floor(np.hypot(U - 3, V + 3) / 1.9) % 2) * (np.hypot(U - 3, V + 3) > 5) - dim)
    T.put(part == 2, ink, 8.4 - dim)
    T.put(part == 3, ink, np.where(np.abs(V + .8) < .9, 4.0, 9.4) - dim)
    T.put(part == 4, ink, np.interp(V, [-4, -2, 0, 1.6, 3.4], [4.6, 5.2, 6.4, 8.0, 9.0]) - dim)
    T.put((part == 5), ink, np.where(V < -5.6, 4.4, np.where(V > -4.0, 8.4, 6.6)) - dim)
    T.put(part == 6, ink, 3.2 - dim * .5)
    T.put(part == 7, ink, 1.0)

    def at(a, b):
        """The pixel at a place in the bird's units."""
        a, b = a * size, b * size
        q, r = a * c + b * s, -a * s + b * c
        return int(round(x + (-q if left else q))), int(round(y + r))
    marks = ARROWS if size > .8 else ARROWS[::2]
    for a, b in marks:
        i, j = at(a, b)
        if 0 <= i < N and 0 <= j < N and part[j, i] == 4:
            T.dot(i, j, ink, 2.6)
    # the near wing: buff in front, long brown feathers behind, rows of white spots
    m = part == 8
    root, tip = (np.array((0.2, -1.6)), W[np.argmax(np.hypot(W[:, 0] - .2, W[:, 1] + 1.6))])
    d = (tip - root) / np.hypot(*(tip - root))
    along = ((U - root[0]) * d[0] + (V - root[1]) * d[1]) / np.hypot(*(tip - root))
    T.put(m, ink, np.interp(along, [0, .35, .5, 1], [5.2, 4.9, 4.3, 3.7]) - dim * .5)
    T.put(m & (~shifted(m, -1 if left else 1, 0) & (along > .3)), ink, 2.9)
    span = np.hypot(*(tip - root))
    n = np.array((-d[1], d[0]))
    for f, offs in ((.30, (-1.2, 1.2)), (.52, (-1.6, 1.0)), (.72, (-1.0, 1.4)), (.90, (.2,))):
        for o in (offs if size > .8 else offs[:1]):
            i, j = at(*(root + d * span * f + n * o))
            if 0 <= i < N and 0 <= j < N and m[j, i]:
                T.dot(i, j, ink, 9.2 if f < .8 else 7.4)
    i, j = at(8.9, -5.4)
    if 0 <= i < N and 0 <= j < N and part[j, i]:
        T.dot(i, j, ink, 0)
    return part > 0


# the one that sleeps on, from the neck up: head at the same size as the others, on a neck that widens into the breast; the point (8, -5) of the head sits on the top of the neck
THROAT = spline([(-2.2, -9.8), (1.0, -10.2), (2.2, -8.0), (2.4, -5.8), (4.4, -3.6), (6.4, -.6), (7.0, 3.0), (7.0, 7.0), (-6.4, 7.0), (-6.8, 2.6), (-6.0, -1.6), (-4.2, -4.6), (-2.8, -7.2)])


def sleeper(T, x, y, size, nod, look, left=False, keep=None, cap=1.0):
    """Head and neck of a grouse standing in its hole, looking right. nod: degrees its bill is raised; look: 1 eye open, 0 shut; cap: how much of the snow on its crown is left."""
    k = 4
    g = (np.arange(N * k) + .5) / k
    px, py = np.meshgrid(g - .5 - x, g - .5 - y)
    if left:
        px = -px
    u, v = px / size, py / size
    c, s = np.cos(np.radians(nod)), np.sin(np.radians(nod))
    a, b = u * c - (v + 10.2) * s + 7.6, u * s + (v + 10.2) * c - 4.4              # the head turns about the top of the neck
    layer = np.zeros(u.shape, int)
    snow = np.array([(5.4, -6.4), (5.6, -7.4), (6.6, -8.0), (7.5, -7.6), (8.0, -6.4)])      # a crumb on the back of the crown, never a brim
    for n, pts, p, q in ((1, THROAT, u, v), (3, CREST, a, b), (2, HEAD, a, b)) + (((5, snow, a, b),) if cap else ()):
        layer[within(pts, p, q)] = n
    votes = np.stack([(layer == n).reshape(N, k, N, k).sum((1, 3)) for n in range(1, 6)])
    part = np.where(votes.sum(0) >= k * k * .5, votes.argmax(0) + 1, 0)
    if keep is not None:
        part = np.where(keep, part, 0)
    U, V, B = (q.reshape(N, k, N, k).mean((1, 3)) for q in (u, v, b))
    ink = 'nd_sharptail'
    T.put(part == 1, ink, np.clip(5.6 + .75 * U + .1 * (V + 6), 4.0, 8.8))      # buff nape, pale throat and breast
    lit = part == 1
    for p, q in ((-1.5, -7.4), (1.4, -6.4), (-.4, -5.4), (3.0, -4.6), (-3.0, -4.6), (1.0, -3.6), (4.8, -2.8), (-1.6, -2.8), (2.8, -1.8), (-4.6, -2.2), (.2, -.8)):      # its arrows
        i, j = int(round(x + (-p if left else p) * size)), int(round(y + q * size))
        if 0 <= i < N and 0 <= j < N and lit[j, i]:
            T.dot(i, j, ink, 3.2)
    T.put(part == 2, ink, np.where(B < -5.6, 4.0, np.where(B > -4.0, 8.4, 6.6)))
    T.put(part == 3, ink, 3.0)
    T.put(part == 5, SNOW, 9.6)
    T.put((part == 5) & ~shifted(part == 5, 0, -1), SNOW, 8.5)
    for n, (p, q) in enumerate(((11.0, -5.0), (12.0, -5.0), (8.9, -5.4), (7.9, -5.4))[:3 if look else 4]):      # a short bill, then the eye, or its closed lid
        p, q = p - 7.6, q + 4.4
        p, q = p * c + q * s, -p * s + q * c - 10.2
        i, j = int(round(x + (-p if left else p) * size)), int(round(y + q * size))
        if 0 <= i < N and 0 <= j < N and (part[j, i] or n < 2) and (keep is None or keep[j, i]):
            T.dot(i, j, ink, 1.2 if n < 2 else 0 if look else 2.2)


# ---- the plan of each version

SNOW, SKY, DEEP = 'nd_rosedrift', 'nd_rosedawn', 'nd_roosthole'
# sky: (row, step); hor: the far plain; crest: the drift's upper edge; roosts: column and row of each hole, half width, half height
PLAN = {
    True: dict(
        sky=[(0, 2.4), (8, 3.7), (15, 5.4), (22, 7.5), (27, 9.2)], hor=27,
        crest=[(0, 34), (10, 33), (22, 30.4), (33, 26.6), (42, 24), (50, 23.6), (57, 24.6), (64, 27)],
        lip=[(0, 43), (14, 41.6), (28, 38.4), (40, 33.6), (52, 30.4), (64, 29.6)], swell=[(14, 66), (30, 60), (46, 55), (66, 52)],
        A=(12, 55, 6.8, 2.7), S=(33, 51, 5.0, 1.9), B=(46, 45, 5.0, 2.0), C=(57, 38, 3.4, 1.3), stem=(22, 58)),
    False: dict(
        sky=[(0, 5.05), (12, 5.2), (24, 5.6), (28, 7.0), (32, 9.0)], hor=33,
        crest=[(0, 38.6), (10, 38), (22, 36), (33, 33), (42, 30.6), (50, 30.2), (57, 30.9), (64, 33)],
        lip=[(0, 46.6), (14, 45.4), (28, 42.6), (40, 38.6), (52, 36), (64, 35.4)], swell=[(14, 68), (30, 63), (46, 58.6), (66, 56)],
        A=(12, 58, 6.6, 2.5), S=(33, 54.4, 5.0, 1.9), B=(46, 49, 4.8, 1.9), C=(57, 43, 3.4, 1.3), stem=(22, 61)),
}


def sky(T, art):
    """The sun is just under the plain at the left: gold there, rose above, a few thin clouds."""
    P = PLAN[art]
    st = sky_steps(P['sky'], YY)
    glow = np.hypot((XX - 5) / 26.0, (YY - P['hor']) / 7.0)
    T.put(np.ones((N, N), bool), SKY, whole(st + 1.0 * np.clip(1 - glow, 0, 1) - .5 * np.clip((XX - 34) / 30.0, 0, 1) * np.clip((YY - P['hor'] + 10) / 10.0, 0, 1), 4))
    for x, y, n, by in ((38, 5, 17, .7), (44, 6, 15, .9), (2, 11, 12, .8), (8, 12, 13, 1.0), (22, 19, 20, .8)) if art else ((0, 27, 8, .7), (24, 28, 15, .6)):
        T.lift(box(x, y, x + n, y), by)
    far = YY >= P['hor']                                                      # the plain, dead level, rose in the low light, with a little far brush
    T.put(far, SNOW, whole(np.interp(YY - P['hor'], [0, 1, 3, 8], [6.4, 5.8, 5.2, 4.8]), 4))
    for x, n, m in ((9, 5, 2), (16, 2, 0), (19, 3, 1)):
        T.put(box(x, P['hor'] - 1, x + n - 1, P['hor'] - 1), SNOW, 4.2)
        if m:
            T.put(box(x + 1, P['hor'] - 2, x + m, P['hor'] - 2), SNOW, 4.8)


def drift(T, art):
    """One broad drift. The wind has cut a single long lip in it, bright along its edge and blue below; under that the snow lies smooth, rose toward the sun and violet away from it."""
    P = PLAN[art]
    top = curve(P['crest'], XX)
    d = YY - top
    on = d >= 0
    st = np.interp(d, [0, 1.2, 4, 10, 40], [7.6, 6.6, 5.7, 5.0, 4.4])
    lip = spline_row(P['lip'])
    e = YY - lip
    st = np.where(e < 0, np.maximum(st, 4.8) + 1.7 * np.exp(e / 2.2), 0)
    lee = np.interp(XX, [0, 12, 30, 64], [3.7, 3.0, 1.9, 1.5])                  # the hollow under the lip: shallow at its left end, deep at the right
    rest = np.interp(XX + .5 * (YY - lip), [0, 16, 40, 64, 90], [5.0, 4.5, 3.6, 3.0, 2.5])
    st = np.where(e >= 0, lee + (rest - lee) * ease(e / np.interp(XX, [0, 64], [7.0, 15.0])), st)
    st = np.where(d < 1, np.maximum(st, 6.6), st)
    f = YY - spline_row(P['swell'])
    st = st + np.where(e >= 4, np.where(f >= 0, -.5 * np.exp(-f / 6.0), .5 * np.exp(f / 7.0)), 0) * np.clip((XX - 14) / 20.0, 0, 1)
    st = st + .25 * (vn(XX / 16.0 + YY / 7.0, YY / 5.0 - XX / 30.0, 1.0, 5) - .5)
    T.put(on, SNOW, whole(np.clip(st, 1.3, 8.4), 4))


def spline_row(line):
    """The row of a hand-placed line at every column, smooth between its points."""
    xs, ys = zip(*line)
    c = np.polyfit(xs, ys, min(3, len(xs) - 1))
    return np.polyval(c, XX)


def blob(cx, cy, a, b, seed, rough=.16):
    """A round patch lying on the snow with a broken edge: how far each pixel is inside it, 0 middle, 1 edge."""
    u, v = (XX - cx) / a, (YY - cy) / b
    w = np.arctan2(v, u)
    return np.hypot(u, v) / (1 + rough * np.sin(3 * w + seed) + rough * .7 * np.sin(5 * w + 2.3 * seed))


def hole(T, art, key, size=1.0):
    """An open roost: blue inside, its right wall in the first light, a broken rim; snow thrown out beside it, away from the sun, and the marks of a wing."""
    cx, cy, a, b = PLAN[art][key]
    a, b = a * size, b * size
    seed = {'A': 1.0, 'S': 2.2, 'B': 3.1, 'C': 4.4}[key]
    r = blob(cx, cy, a, b, seed)
    q = blob(cx + (.5 if key != 'A' else -.4), cy + .4, a + 1.3, b + 1.03, seed + 1)
    T.lift((q <= 1) & (r > 1) & (YY < cy) & (vn(XX / 2.0, YY, 1.0, 6) > .3), 1.9)
    T.lift((q <= 1) & (r > 1) & (YY >= cy), 1.1 if a > 4 else .4)
    side = np.clip((XX - cx) / a, -1, 1)
    T.put(r <= 1, DEEP, whole(2.4 + 2.2 * side + 1.8 * np.clip((YY - cy) / b, -1, 1), 2))


def thrown(T, art, key, age=9):
    """What came out with the bird lies as a fan of crumbs on the side it left by."""
    cx, cy, a, b = PLAN[art][key]
    way = {'A': -1, 'B': 1, 'C': -1}[key]
    k = a / 6.8
    for i, (x, y, s) in enumerate(((8.4, .2, 2), (10.6, 1.6, 1), (7.6, 2.8, 2), (10.2, -1.6, 1), (5.0, 4.6, 1), (12.4, -.2, 1), (9.4, 4.0, 1))[:7 if k > .6 else 3]):
        px, py = int(round(cx + way * x * k)), int(round(cy + y * k))
        for j in range(s if k > .6 else 1):
            if 0 <= px + j < N and py < N:
                T.dot(px + j, py, SNOW, 7.4 - 1.2 * j)
                T.dot(px + j + 1, py + 1, SNOW, 3.2)


def mound(T, art, key, high, crack=False):
    """The roof of a roost lifts: lit on the left, blue on the right."""
    cx, cy, a, b = PLAN[art][key]
    a = a + 1.4
    e = np.clip(1 - ((XX - cx) / a) ** 2, 0, 1)
    top = cy - high * e ** .8 + .6
    on = (np.abs(XX - cx) < a) & (YY >= np.round(top)) & (YY <= cy + b * e)
    T.put(on, SNOW, whole(6.4 - 2.6 * (XX - cx) / a - .35 * (YY - top), 4))
    if crack:
        for i, j in ((-3, -1), (-2, 0), (-1, 0), (0, -1), (1, 0), (2, 0), (3, 1)):
            T.dot(cx + i * a / 7, cy - high * .45 + j, DEEP, 4.0)


def dent(T, art, key, much):
    """A roost that has fallen in: a shallow hollow the powder is filling."""
    cx, cy, a, b = PLAN[art][key]
    r = blob(cx, cy, a, b, 2.0, .08)
    T.lift(r <= 1, whole(much * np.where(YY - cy < .3 * (XX - cx) / a * b, -1.7, .7) * np.clip(1.5 - r, 0, 1), 4))


CRUMBS = [(18, 1.0), (34, .8), (52, 1.12), (66, .9), (80, 1.2), (94, .95), (108, 1.1), (124, .8), (140, 1.0), (158, .7), (45, 1.3), (100, 1.35), (72, 1.42), (28, 1.25)]      # angle and reach of the lumps that fly ahead


def powder(T, x, y, way, age, size, seed, low=0):
    """Snow thrown up: torn plumes that leave the hole like a fan, grow, thin out and sink, with lumps flying ahead. age 0 to 4; low: nothing above this row in the clock's columns."""
    long, inner, thin = [(11, 0, .10), (17, .10, .20), (20, .40, .42), (21, .66, .58), (21, .82, .74)][age]
    drop = (0, 0, 2.0, 5.0, 9.0)[age] * size
    u, v = (XX - x) / size, (y - YY + drop) / size
    ang = np.degrees(np.arctan2(v, u * way))                                     # 0 along the snow on the side the bird leaves by, 90 up
    r = np.hypot(u, v * 1.1)
    f = ang / 13.0 + .08 * r * np.sin(seed)
    reach = long * (.34 + .85 * vn(f, 0 * f, 1.0, seed)) * np.clip(1.2 - np.abs(ang - 76) / 112, 0, 1) ** .6
    q = r / np.maximum(reach, .1)
    grain = vn(XX / 1.7, YY / 1.7 + 2 * age, 1.0, seed + 3)
    on = (v > -.6) & (q < 1) & (q > inner * (.6 + .7 * grain)) & (grain > thin * (.5 + .65 * q)) & (YY <= y + 1)
    for n, (a, far) in enumerate(CRUMBS):
        d = long * far * (.72, .86, .9, .92, .94)[age] * size
        px, py = x + way * d * np.cos(np.radians(a)), y - d * np.sin(np.radians(a)) + drop
        if py < y and (age < 3 or n % 2 == age % 2):
            on |= (np.abs(XX - round(px)) < 1) & (np.abs(YY - round(py)) < 1) | ((XX == round(px) + 1) & (YY == round(py)) & (n % 3 == 0))
    if low:
        on &= (YY >= low) | (XX < 10) | (XX > 54)
    if age >= 3:
        on &= ~T.isa(DEEP)                                                       # a light grain in a dark hole is an eye
    here = np.where(T.isa(SKY), 9.0, np.where(T.isa(SNOW), np.clip(T.step + 2.5, 5.0, 8.6), 7.6))
    T.put(on, SNOW, whole(here - 1.4 * (1 - np.clip(q, 0, 1)) * (age < 2) + .5 * (q > .75), 4))


def spill(T, x, y, a, b, size):
    """Loose snow at the near rim, torn, in front of a bird that is half out."""
    u = np.abs(XX - x) / a
    top = y - size * (-1.0 + 6.5 * vn(XX / 1.6, 0 * XX, 1.0, 8 + x) ** 1.5 * np.clip(1.25 - u, 0, 1))
    on = (u <= 1.15) & (YY >= np.round(top)) & (YY <= y + b * np.sqrt(np.clip(1.3 - u * u, 0, 1)))
    T.put(on, SNOW, whole(7.6 - .6 * (YY - y) - 1.0 * (XX - x) / a, 4))


# ---- the grass

def blade(T, x0, y0, bx, by, tx, ty, tone, seed=0):
    """One dry stem, a single pixel wide, from its foot past (bx, by) to its tip; seed: how many grains hang near its tip."""
    n = 80
    a = np.linspace(0, 1, n)
    px = x0 * (1 - a) ** 2 + 2 * bx * a * (1 - a) + tx * a * a
    py = y0 * (1 - a) ** 2 + 2 * by * a * (1 - a) + ty * a * a
    last = None
    for i in range(n):
        q = (int(round(px[i])), int(round(py[i])))
        if last is None or max(abs(q[0] - last[0]), abs(q[1] - last[1])) >= 1:
            if last is None or i == n - 1 or not (abs(q[0] - last[0]) + abs(q[1] - last[1]) == 1 and i + 3 < n and int(round(px[i + 3])) != q[0] and int(round(py[i + 3])) != q[1]):
                T.dot(*q, 'nd_drygrass', tone - 1.6 * (1 - a[i]))
                last = q
    for i in range(seed):
        q = n - 1 - 9 * i
        T.dot(px[q] + (1 if tx < x0 else -1), py[q] + 1, 'nd_drygrass', 7.4 - .5 * i)


def grass(T, art, load, swing=0.0):
    """A few dry stems by the first roost, apart from each other. load 0 to 1: how much snow bows the longest one; swing: how far it is thrown back."""
    x0, y0 = PLAN[art]['stem']
    k = 1.0 if art else .84
    blade(T, x0 + 2, y0 + 1, x0 + 2, y0 - 7 * k, x0 + 6 + .3 * swing, y0 - 12 * k, 5.4, 2)
    blade(T, x0 - 2, y0 + 2, x0 - 2.4, y0 - 2 * k, x0 - 4, y0 - 4 * k, 4.6)
    blade(T, x0 + 4, y0 + 2, x0 + 4.4, y0 - 1 * k, x0 + 7, y0 - 3 * k, 4.4)
    tipx, tipy = x0 - (3.0 + 6.0 * load) * k + swing, y0 - (20 - 4.0 * load) * k
    blade(T, x0, y0, x0 + 2.0 + .3 * swing, y0 - (12 + 9 * load) * k, tipx, tipy, 5.6, 0 if load > .2 else 3)
    if load > .2:                                                               # the snow it carries, near its tip
        for i in range(1 + int(round(3 * load))):
            T.dot(tipx + i, tipy - 1, SNOW, 9.0 - .6 * i)
            if load > .6 and 0 < i < 3:
                T.dot(tipx + i, tipy - 2, SNOW, 9.6)
    return tipx, tipy


def tufts(T, art):
    """A few tips of grass where the drift is thin."""
    top = lambda x: float(curve(PLAN[art]['crest'], x))
    for x, tall, lean in ((62, 6, 1.6), (63, 3, 0), (60, 4, -1.6), (1, 4, -1.4)):
        y = top(x) + (4 if x > 30 else 3)
        for j in range(tall + 1):
            T.dot(x + lean * (j / tall) ** 2, y - j, 'nd_drygrass', 2.8 + .35 * j)


# ---- the one that sleeps on

def late(T, art, look, up, right=False, nod=0):
    """It stands in its hole up to the breast. up: rows it has come up; the near lip of the hole lies in front of it."""
    cx, cy, a, b = PLAN[art]['S']
    rim = cy + b * np.sqrt(np.clip(1 - ((XX - cx) / a) ** 2, 0, 1)) - .6
    sleeper(T, cx, cy + 14 - up, 1.0, nod, look, not right, (YY <= rim) & ((np.abs(XX - cx) <= a) | (YY < cy - 1)))


# ---- the tale, told in 32 poses from the still drift on; frame 0 is pose SHOW of it
SHOW = 4
# each bird, pose by pose: column and row from its hole, size, climb, wing, left, feet; the row differs on the face, where the clock is
FLY = {
    'A': {3: (0, -5, -5, 1.03, 66, 'up', 1, 0), 4: (1, -15, -12, 1.03, 42, 'up', 1, 1), 5: (-1.5, -18.5, -14.9, 1.03, 30, 'level', 1, 1), 6: (-12, -28, -20, 1.03, 16, 'down', 1, 0),
          23: (-11, -22, -15, 1.03, -14, 'cup', 0, 0), 24: (-5, -13, -9.5, 1.03, -26, 'cup', 0, 1), 25: (-5, -5, -5, 1.03, -62, 'fold', 0, 0)},
    'B': {7: (0, -4, -4, .92, 62, 'high', 0, 0), 8: (3, -13, -6, .92, 38, 'up', 0, 1), 9: (7.5, -18.4, -8.6, .92, 26, 'level', 0, 1), 10: (16, -27, -14, .92, 14, 'down', 0, 0),
          26: (14, -17, -12, .92, -12, 'cup', 1, 0), 27: (7, -9.6, -6.1, .92, -24, 'cup', 1, 1), 28: (4.2, -4.2, -4.2, .92, -62, 'fold', 1, 0)},
    'C': {10: (0, -3, -3, .66, 58, 'up', 1, 0), 11: (-5, -10, -5.4, .62, 34, 'up', 1, 0), 12: (-14, -18, -9, .50, 20, 'down', 1, 0), 13: (-24, -24, -11.6, .36, 14, 'level', 1, 0), 14: (-32, -27, -12.4, .22, 10, 'level', 1, 0),
          19: (-27, -22, -12.2, .26, -4, 'level', 0, 0), 20: (-17, -16, -10.6, .42, -8, 'level', 0, 0), 21: (-7, -9, -5.6, .56, -20, 'cup', 0, 0), 22: (-2.8, -3, -3, .64, -60, 'fold', 0, 0)},
}
PUFF = {'A': 4, 'B': 0, 'C': 0}                                             # which torn shape each burst has
SETTLE = {'A': (13, .55), 'B': (5, .7), 'C': (8, .7)}                                           # and each fall back into bed
HALF = {('A', 3), ('A', 25), ('B', 7), ('B', 28), ('C', 10), ('C', 22)}      # still partly in the snow
LIFT = {'A': {2: 3.2}, 'B': {6: 2.6}, 'C': {9: 1.8}}                         # the roof bulges
OPEN = {'A': (3, 25), 'B': (7, 28), 'C': (10, 22)}                           # from pose, to pose: a hole
BURST = {'A': 3, 'B': 7, 'C': 10}
DIVE = {'A': 25, 'B': 28, 'C': 22}
DENT = {'A': {26: 1, 27: .8, 28: .6, 29: .4, 30: .2}, 'B': {29: 1, 30: .7, 31: .3}, 'C': {23: 1, 24: .7, 25: .4, 26: .2}, 'S': {29: .8, 30: .5, 31: .2}}
SLEEP = {15: (0, 3, 0, 0), 16: (0, 7, 0, 0), 17: (1, 10, 0, 0), 18: (1, 10, 1, 0), 19: (1, 10, 1, 0), 20: (1, 10, 1, 30), 21: (1, 10, 1, 0), 22: (1, 10, 1, 0), 23: (1, 10, 0, 0), 24: (1, 10, 0, 0),
         25: (0, 9, 0, -8), 26: (0, 9, 0, -8), 27: (0, 7, 0, -8), 28: (0, 4, 0, 0)}      # eye open, rows it has come up, looks right, bill raised
LOAD = {0: (1, 0), 1: (.2, 1), 2: (0, 3), 3: (0, 2), 4: (0, -1.5), 5: (0, 1), 25: (0, -1), 26: (.25, 0), 27: (.45, 0), 28: (.65, 0), 29: (.85, 0), 30: (1, 0), 31: (1, 0)}


def bird(T, art, key, q):
    f = FLY[key].get(q)
    if not f:
        return
    dx, up, low, size, climb, wing, left, feet = f
    cx, cy, a, b = PLAN[art][key]
    y = cy + (up if art else low)
    keep = None
    if (key, q) in HALF:
        keep = YY <= cy + b * np.sqrt(np.clip(1 - ((XX - cx) / a) ** 2, 0, 1)) - .4
        keep &= (np.abs(XX - cx) <= a) | (YY < cy - 4 * size)
    grouse(T, cx + dx, y, size, climb, wing, bool(left), bool(feet), keep)


def scene(p, art):
    q = (p + SHOW) % BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    drift(T, art)
    tufts(T, art)
    low = 0 if art else 28
    for key in 'CBSA':
        if key == 'S':
            if q in DENT['S']:
                dent(T, art, 'S', DENT['S'][q])
            if q in SLEEP:
                look, up, right, nod = SLEEP[q]
                hole(T, art, 'S', .6 if q == 15 else 1)
                late(T, art, look, up, bool(right), nod)
            continue
        cx, cy, a, b = P[key]
        size = {'A': 1.0, 'B': .82, 'C': .56}[key]
        if q in LIFT[key]:
            mound(T, art, key, LIFT[key][q], True)
        if OPEN[key][0] <= q <= OPEN[key][1]:
            hole(T, art, key)
            if q > OPEN[key][0] + 2:
                thrown(T, art, key)
        if q in DENT[key]:
            dent(T, art, key, DENT[key][q])
        if key == 'A':
            tx, ty = grass(T, art, *LOAD.get(q, (0, 0)))
            if q in (1, 2):                                                     # the clump in the air, then broken on the roof
                for i, j in ((0, 0), (1, 0), (2, 0), (1, -1), (2, -1)) if q == 1 else ((-3, 0), (-1, -1), (0, 0), (1, 0), (3, -2), (5, 0)):
                    T.dot(cx + i, cy - (9 if q == 1 else 4) + j, SNOW, 9.2)
        way = {'A': -1, 'B': 1, 'C': -1}[key]
        old, new = q - BURST[key], q - DIVE[key]
        if 1 <= old <= 4:
            powder(T, cx, cy, way, old, size, cx + PUFF[key], low)
        if old == 0:
            powder(T, cx, cy, way, 0, size, cx + PUFF[key], low)
        bird(T, art, key, q)
        if old == 0 or new == 0:
            spill(T, cx, cy, a, b, size)
        if 1 <= new <= 3:
            powder(T, cx, cy, -way, new, size * SETTLE[key][1], cx + SETTLE[key][0], low)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sharptail snow roost')


if __name__ == '__main__':
    skies = {'rose sunrise': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
