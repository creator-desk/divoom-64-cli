"""wind-canyon-horses: a foal paws for grass in quick little strokes, copies its mother's one slow stroke, and is startled by what it finds; North Dakota, for 14 January 2028, on a 64x64 LED panel.

The picture. A pink evening in the badlands of the Little Missouri, the south unit of Theodore Roosevelt National Park. Three wild horses stand on a snowy bench high above the river: a blue roan mare at the right, a bay at the left near the edge, a foal of the year between them, all with frost along their backs and manes. Far below, the frozen river makes one
bend round a flat with bare cottonwoods. Behind it stand bare clay hills in level beds of grey, tan and rust, with snow on every ledge. The light is the glow of a sky after sunset, so upper edges are warm and the open snow is violet blue.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The foal paws in quick little strokes and gets nothing but snow. The mare draws one slow stroke with a forefoot, dry grass lies bare, and she eats. The foal has watched. It looks at its own hoof, stretches the leg as she did and draws it back slowly: grass. It puts its nose to it,
and is so startled that it leaps off the ground with all four feet, comes down on the spot, and the snow it throws up lies over the grass again. The mare looks up, chewing. The foal looks for its grass, and starts over, in quick little strokes. The bay's head sinks a little toward the noise; now and then an ear turns.

How the loop closes. The foal covers its own find by landing on it. The mare's spot is grazed short, and a low veil of snow, which the wind drives over the bench once a loop, fills it from the windward side while we watch. She has raised her head again by then. Nobody leaves the picture, and nobody walks: only legs, necks and one leap move.

The face. The badlands lie lower, their skyline from row 24 at the edges and row 28 in the middle, so the clock and date have plain pink sky and the dark text pair; nothing changes at x 10-54 above row 28. The bay stands a little closer to the edge of the panel. The horses are the same drawings in both versions, and so is the tale, but for a leap one row lower.

Facts, from written sources (the National Park Service's pages on the park's horses, on Wind Canyon and on its rocks; the North Dakota Geological Survey on the badlands; breed pages of Oklahoma State University and Mad Barn on the Nokota horse, whose forebears ran here; a visitors' guide for the herd's coats). The horses live in bands of 5 to 15 and are often seen from Wind Canyon.
The guide names roans, pintos, bays and greys in the herd; blue roan is the colour the Nokota is known for. The rocks are yellow brown and grey brown beds, blue grey bentonite, dark seams of lignite, and rust red clay baked by burning lignite. Horses paw through snow for grass, and foals of a wild ass were seen to learn it beside their mothers.

Sizes. The mare is 16 rows high at the withers, 1.45 m at 11 px to the metre, and 28 columns from nose to tail with her head up. The foal is 11 rows at the withers, about two thirds of her, and 17 columns long. The bay is 12 rows at the withers and 22 columns long, farther off at about 8 px to the metre. The hills across the river are 12 to 16 rows high in the art.

Where it departs from them. Three horses stand for a band. A foal born in spring paws well enough by January, and would eat rather than leap. The dents they paw are drawn longer than one stroke would make them. The true view from the Wind Canyon trail is not copied: this bench, bend and row of hills are made up from their parts. The beds are fewer and thicker than real ones.

New here: `horse` with MARE, FOAL and BAY (body, three heads each, tail) and `limb` (a leg along its joints), STAND, MARE_LEG, FOAL_LEG, AIR and LAND; `buttes` with BEDS and GULLIES; `plain` with RIVER, CRACKS and TREE; `bench`; `bare` with GRASS; `veil`; `breath`; the ramps nd_blueroan, nd_bay and nd_foalcoat.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wind-canyon-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Wild Horses in the Snow", "category": "nature",
        "description": "Wild horses with frosted backs above a frozen bend of the Little Missouri in North Dakota: a foal paws for grass, copies its mother's slow stroke, and is startled by what it finds. "
                       "#wildhorses #badlands #pixelart"}
# the series' text pairs: light for apricot dawn, blue and pink dusk, night and lamplit walls; dark for pale winter days and for a pink evening sky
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
    'nd_blueroan': pk.make_ramp(['#12142A', '#2A3050', '#4E5A80', '#7E8CAC', '#B4BCD0', '#E8E6EC']),
    'nd_bay': pk.make_ramp(['#180E1C', '#45202A', '#7C3626', '#B25C34', '#E09A62', '#FBDDB4']),
    'nd_foalcoat': pk.make_ramp(['#2A1826', '#66402E', '#A06C3E', '#D09A5C', '#EEC892', '#FEEED0']),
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

SNOW = 'nd_prairiesnow'
# sky: (row, step); far, near: the badlands' skylines and feet; flat: the row where the river plain starts; edge: the lip of the bench; bay, mare, foal: column of the chest and row of the hooves
PLAN = {
    True: dict(
        sky=[(0, 5.4), (6, 6.2), (11, 7.2), (16, 8.6)], cloud=[(4, 3, 15, .8), (9, 4, 17, .5), (40, 6, 14, .7), (36, 7, 9, .5)],
        far=[(0, 15), (6, 14), (11, 15.4), (17, 13.4), (25, 13.6), (30, 15.6), (36, 15), (41, 13.2), (47, 13.4), (52, 15.4), (58, 14.6), (64, 15.6)], farfoot=21,
        near=[(0, 9.5), (5, 9.2), (9, 10.6), (12, 13), (15, 15.6), (19, 17), (23, 19.4), (27, 21.6), (30, 24), (36, 24), (41, 21.6), (45, 18), (49, 16.4), (52, 13.6), (56, 12.2), (61, 12), (64, 13)], nearfoot=26,
        flat=24, edge=[(0, 33), (10, 33.4), (20, 34.6), (30, 36.4), (42, 37.6), (54, 37), (64, 35.8)], bay=(16, 43), mare=(42, 57), foal=(22, 61), leap=5),
    False: dict(
        sky=[(0, 5.45), (10, 5.7), (20, 6.3), (24, 7.0), (29, 8.8)], cloud=[(0, 26, 8, .5), (57, 25, 7, .5)],
        far=[(0, 29), (6, 28.4), (11, 29.4), (17, 28), (25, 28.1), (30, 29.6), (36, 29), (41, 28), (47, 28.2), (52, 29.4), (58, 29), (64, 29.6)], farfoot=33,
        near=[(0, 24.5), (4, 24.4), (7, 25.8), (9, 28), (12, 30), (14, 32.6), (17, 34.6), (20, 36.4), (38, 36), (43, 34), (47, 31), (50, 29.4), (54, 28), (56, 26), (60, 25.4), (64, 26)], nearfoot=37,
        flat=36, edge=[(0, 41), (10, 41.2), (20, 42), (30, 43.6), (42, 44.6), (54, 44), (64, 43)], bay=(14, 46), mare=(42, 58), foal=(22, 62), leap=4),
}


def sky(T, art):
    P = PLAN[art]
    T.put(np.ones((N, N), bool), 'nd_pinkdusk', whole(sky_steps(P['sky'], YY), 4))
    for x, y, long, by in P['cloud']:
        T.lift(box(x, y, x + long, y), by)


# ---- the badlands: level beds that run through every butte, each hard bed a ledge with snow on it
# from the foot up: rows of the bed, ramp, step; SNOW is a ledge
BEDS = [(1, 'nd_badgrey', 3.6), (1, SNOW, 6.4), (2, 'nd_badland', 4.4), (1, 'nd_badrust', 3.6), (1, SNOW, 6.8), (2, 'nd_badgrey', 3.8), (1, 'nd_badgrey', 2.6), (1, SNOW, 7.0), (2, 'nd_badland', 4.8),
        (1, 'nd_badrust', 4.0), (1, SNOW, 7.2), (2, 'nd_badgrey', 4.4), (3, 'nd_badrust', 4.2)]
FARBEDS = [(2, 'nd_badgrey', 5.4), (1, SNOW, 6.2), (1, 'nd_badrust', 5.7), (2, 'nd_badland', 5.6), (1, SNOW, 6.6), (4, 'nd_badgrey', 5.2)]
# gullies: column at the foot, how far each leans to the right by the skyline, how deep
GULLIES = {'near': [(-6, 0, 1), (4, 3, 1), (13, 1, .8), (20, -2, 1), (27, -3, 1), (36, 3, 1), (44, 2, .7), (51, 4, 1), (60, 1, .8), (70, 0, 1)],
           'far': [(-5, 0, 1), (7, 2, 1), (15, -1, 1), (24, 1, 1), (31, -1, 1), (40, 2, 1), (50, 1, 1), (58, -2, 1), (70, 0, 1)]}


def buttes(T, sky_at, foot, cuts, beds, deep):
    """Bare clay hills: the same level beds through all of them, spurs lit on their left, shaded on their right, with a gully between each two."""
    top = curve(sky_at, XX)
    on = (YY >= np.round(top)) & (YY <= foot)
    up = foot - YY
    high = np.clip(up / np.maximum(foot - top, 1), 0, 1)
    at = np.array([c + lean * high + .7 * np.sin(up / 1.9 + c) for c, lean, _ in cuts])      # the gullies' columns on each row
    i = np.clip((XX >= at).sum(0) - 1, 0, len(cuts) - 2)
    a, b = np.take_along_axis(at, i[None], 0)[0], np.take_along_axis(at, i[None] + 1, 0)[0]
    t = (XX - a) / np.maximum(b - a, 1)                                         # 0 to 1 from one gully to the next
    rag = (_hash(XX // 2, i, 7) > .72).astype(float)                            # little rills
    crest = .34 + .16 * _hash(i, 3, 4)
    k = np.clip(np.searchsorted(np.cumsum([b[0] for b in beds]), up + (np.abs(t - crest) < .22), side='right'), 0, len(beds) - 1)
    lit = np.where(t < crest, 1.0 - .6 * rag, np.where(t < .8, -.9 - .5 * rag, -1.5)) * deep
    for n, (_, name, step) in enumerate(beds):
        m = on & (k == n)
        T.put(m, name, whole(step + lit * (.9 if name == SNOW else 1), 2))
    gone = on & (t > .8) & (_hash(XX, YY, 9) > .35) & T.isa(SNOW)               # the ledges break off where a gully comes down
    T.put(gone, 'nd_badgrey', whole(2.8 + lit, 2))
    crown = on & ~shifted(on, 0, 1)
    T.put(crown, SNOW, whole(np.where(t < crest, 8.4, 6.2), 2))
    fan = on & (up < .6 + 2.2 * np.clip(1 - np.abs(t - .95) * 5, 0, 1))         # snow heaped at the foot, higher in the gullies' mouths
    T.put(fan, SNOW, whole(np.where(t < crest, 5.6, 4.6), 2))
    return on


def badlands(T, art):
    P = PLAN[art]
    T.put(YY >= P['farfoot'] - 1, SNOW, 5.4)
    buttes(T, P['far'], P['farfoot'], GULLIES['far'], FARBEDS, .5)
    buttes(T, P['near'], P['nearfoot'], GULLIES['near'], BEDS, 1.0)


# ---- the frozen river in its one bend, and the bench above it
# rows from the plain's first: first and last column of the ice, which comes from the right, turns in one bend at the left and goes back to the right under the bench
RIVER = {
    True: [(48, 64), (41, 64), (35, 60), (31, 50), (29, 43), (28, 39), (27, 38), (28, 39), (29, 42), (31, 47), (34, 55), (39, 64), (43, 64), (52, 64)],
    False: [(46, 64), (37, 62), (30, 49), (26, 40), (25, 37), (25, 38), (27, 43), (31, 54), (38, 64), (50, 64)],
}
# bare cottonwoods on the inside of the bend: column, row under the plain's first
CRACKS = [(32, 3), (33, 4), (34, 4), (35, 5), (36, 6), (37, 6), (38, 7), (39, 8), (43, 2), (44, 2), (45, 1), (46, 1), (52, 11), (53, 11), (54, 12), (55, 12)]      # long slanting cracks in the ice
TREE = {'a': ['..bb....', '.bttb.b.', 'bttttbbb'], 'b': ['.bb..', 'bttbb'], 'c': ['.b..', 'btbb'], 'd': ['....bb..', 'bb.bttb.', 'ttbbtttb']}
TREES = {True: [(41, 7, 'b'), (47, 8, 'a'), (57, 7, 'd')], False: [(40, 5, 'c'), (47, 5, 'a'), (58, 5, 'b')]}


def plain(T, art):
    """The river's flat, far below: snow, the ice in one bend with a dark cut bank outside it, bare cottonwoods inside."""
    P = PLAN[art]
    y0 = P['flat']
    clear = (YY > P['nearfoot'] - 1) & (YY <= 46)
    T.put((YY >= y0) & clear, SNOW, whole(4.4 + 1.0 * (vn(XX / 9.0, YY / 2.0, 1.0, 31) - .5), 2))
    ice = np.zeros((N, N), bool)
    for j, (a, b) in enumerate(RIVER[art]):
        ice |= box(a, y0 + 1 + j, b - 1, y0 + 1 + j)
    ice &= clear
    T.put(shifted(ice, -1, 0) & ~ice & clear, 'nd_badgrey', 3.0)               # the cut bank outside the bend
    T.put(shifted(ice, 0, -1) & ~ice & clear, 'nd_badgrey', 3.6)
    T.put(ice, 'nd_ice', whole(4.4 + 1.8 * (vn(XX / 7.0, YY / 1.2, 1.0, 33) - .5), 4))
    for x, y in CRACKS:
        T.lift(box(x, y0 + y, x, y0 + y) & ice, -2.4)
    T.put(ice & (vn(XX / 6.5, YY / 1.5, 1.0, 35) > .68) & (XX > 44), SNOW, 5.8)              # snow blown over the ice in long tongues
    T.put(ice & ~shifted(ice, 0, 1), 'nd_ice', 2.8)
    for x, y, kind in TREES[art]:
        T.sprite(TREE[kind], x, y0 + y, dict(b=('nd_hillside', 5.0), t=('nd_hillside', 3.2), s=(SNOW, 6.2)))


def bench(T, art):
    P = PLAN[art]
    lip = curve(P['edge'], XX) + .8 * (vn(XX / 4.0, 0 * XX, 1.0, 41) - .5)
    d = YY - lip
    on = d >= 0
    roll = 1.6 * (vn(XX / 17.0 + d / 30.0, d / 6.5, 1.0, 43) - .5) + .5 * (vn(XX / 6.0, d / 3.0, 1.0, 44) - .5)
    base = np.interp(d, [0, 2, 8, 18, 28], [4.8, 4.0, 3.2, 2.9, 2.6])
    T.put(on, SNOW, whole(base + roll, 2))
    T.put(on & (d < 1), SNOW, 7.4)
    for x, y in PRINTS:                                                         # hoof prints, coming in from the left
        y += P['bay'][1]
        T.lift(box(x, y, x + 1, y), -1.2)
        T.lift(box(x, y + 1, x + 1, y + 1), .9)


PRINTS = [(0, 5), (3, 4), (7, 5), (22, 4), (26, 3)]


# ---- the horses, drawn looking left on a sheet of letters whose (0, 0) is the chest's column and the hooves' row
# b coat, d its shade underneath, h head, H its lit front, j jaw in shade, z muzzle, n nostril, k eye, e ear, m mane, t tail, L near legs, l far legs, o hoof, s frost
MARE = dict(
    body=(0, -16, ['...bbb............', '..bbbbb.....bbbb..', '.bbbbbbbbbbbbbbbb.', '.bbbbbbbbbbbbbbbbb', 'bbbbbbbbbbbbbbbbbb', 'bbbbbbbbbbbbbbbbbb', 'bbbbbbbbbbbbbbbbbb', '.bbbbbbbbbbbbbbbbb', '..bddddddddddddbb.', '...dd.d.ddd...bb..']),
    heads=dict(
        up=(-9, -24, ['.....e.e.......', '....eemem......', '....Hhhmmm.....', '...Hhkhhmmm....', '..Hhhhhhbmmm...', '..Hhhhhjbbmmm..', '.Hhhh.jjbbbmmm.', 'zhhh...bbbbbmmm', 'nzh....bbbbbbmm', '.z.....bbbbbbbm', '.......bbbbbbbb', '........bbbbbb.']),
        level=(-11, -18, ['.....e.e.........', '.....eeemmm......', '....Hhhmmmmmmm...', '...Hhkhhbmmmmmm..', '..Hhhhhhbbbbmmmmm', '..Hhhhhjbbbbbbbbb', '.Hhhh.j..bbbbbbbb', '.Hhh......bbbbbb.', 'nzz........bbbb..', 'zz...............']),
        low=(-8, -15, ['.........mmm..', '.......mmmbbb.', '......mmmbbbbb', '...e.mmmbbbbbb', '...eemmbbbbbb.', '..eemmbbbbbb..', '..Hhhmbbbbb...', '.Hhkhhbbbb....', '.Hhhhhjbb.....', '.Hhhhjj.......', '.Hhhhj........', '.Hhhh.........', '.Hhh..........', '.zzz..........', '.nzz..........', '.zz...........'])),
    tail=(17, -15, ['t..', 'tt.', 'ttt', '.tt', '.tt', '.tt', '.tt', '..t', '..t']))
FOAL = dict(
    body=(0, -11, ['..bb....bb.', '.bbbbbbbbbb', 'bbbbbbbbbbb', 'bbbbbbbbbbb', 'bbbbbbbbbbb', 'bbddddddbbb', '.dd.dd.d.b.']),
    heads=dict(
        up=(-6, -16, ['...e.e....', '..Hhemm...', '.Hhkhhmm..', '.Hhhhhbmm.', 'zhhhjbbbmm', 'nz..bbbbbb', '....bbbbbb', '....bbbbb.']),
        level=(-6, -15, ['....e.e...', '...Heemm..', '..Hhkhmmm.', '..Hhhhbmmm', '.Hhhhjbbbbb', '.Hhhj.bbbbb', 'zhh....bbbb', 'nz......bb.']),
        low=(-7, -10, ['.......mm.', '..e..mmmbb', '..eemmbbbb', '..Hhhbbbb.', '.Hkhhbbb..', '.Hhhhjb...', '.Hhhj.....', '.zhh......', '.nz.......'])),
    tail=(10, -10, ['tt.', 'ttt', 'ttt', '.tt', '.t.']))
BAY = dict(
    body=(0, -12, ['..bb.........', '.bbbb...bbbb.', '.bbbbbbbbbbbb', 'bbbbbbbbbbbbb', 'bbbbbbbbbbbbb', 'bbbbbbbbbbbbb', '.bdddddddddb.', '...dd.dd..bb.']),
    heads=dict(
        up=(-7, -18, ['...e.e.....', '...eemm....', '..Hhhmmm...', '.Hhkhhmmm..', '.Hhhhhbbmm.', 'Hhhhjbbbmmm', 'nzh..bbbbmm', '.z...bbbbbm', '......bbbb.']),
        turn=(-7, -18, ['....e..e...', '....emme...', '...HhhhHmm.', '...hkhhkmm.', '...hhhhhmm.', '....hhhhbmm', '....zhhzbbm', '.....zz.bbb', '......bbbb.'])),
    tail=(12, -11, ['t.', 'tt', 'tt', '.t', '.t', '.t', '.t']))
# the legs at rest: near fore, far fore, near hind, far hind, each from where it leaves the body through knee or hock and fetlock to the hoof's tip
STAND = dict(
    mare=dict(F=[(3, -8), (3, -4), (3, -1), (2.6, 0)], f=[(1.4, -8), (1, -4), (.6, -1), (0, 0)], B=[(14.5, -8), (15.6, -5), (15, -1), (14.6, 0)], b=[(12.5, -8), (13, -5), (12, -1), (11.6, 0)]),
    foal=dict(F=[(2, -6), (2, -3), (2, -1), (1.6, 0)], f=[(.8, -6), (.4, -3), (0, -1), (-.4, 0)], B=[(8.6, -6), (9.6, -4), (9, -1), (8.6, 0)], b=[(7.4, -6), (7.4, -4), (6.6, -1), (6, 0)]),
    bay=dict(F=[(2.4, -6), (2.4, -3), (2.4, -1), (2, 0)], f=[(1, -6), (.6, -3), (0, -1), (0, 0)], B=[(10.6, -6), (11.4, -4), (11, -1), (10.6, 0)], b=[(9, -6), (9.2, -4), (8.2, -1), (8, 0)]))


def limb(S, pts, near, thick):
    """A leg along its joints: `thick` columns above the knee, less below."""
    for n, (a, b) in enumerate(zip(pts, pts[1:])):
        for u in np.linspace(0, 1, 14):
            x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            for e in range(thick if n == 0 or near and thick > 1 and n == 1 and u < .3 else 1 + (near and thick > 1)):
                S[int(round(x)) + e, int(round(y))] = 'L' if near else 'l'
    x, y = int(round(pts[-1][0])), int(round(pts[-1][1]))
    for e in range(1 + (near and thick > 1)):
        S[x + e, y] = 'o'


def stamp(S, part, dx=0, dy=0):
    x0, y0, rows = part
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                S[x0 + i + dx, y0 + j + dy] = ch


def horse(T, who, x, foot, ink, look='up', legs=None, flip=False, up=0, frost=(), seed=1, dip=0, thick=2, swish=0, roan=0.0, ear=False):
    """One horse: legs, tail, body, neck and head, in that order. dip: rows the forehand sinks; up: rows off the ground."""
    kind, S = globals()[who], {}
    pose = dict(STAND[who.lower()], **(legs or {}))
    limb(S, pose['f'], False, 1)
    limb(S, pose['b'], False, 1)
    x0, y0, rows = kind['tail'] if not pose.get('high') else (10, -10, ['ttt.', 'tttt', '..tt'])
    for j, row in enumerate(rows):                                              # the wind takes the tail's lower half a column out
        stamp(S, (x0 + (swish if j > len(rows) // 2 - 1 else 0), y0 + j, [row]))
    limb(S, pose['B'], True, thick)
    stamp(S, kind['body'])
    limb(S, pose['F'], True, thick)
    stamp(S, kind['heads'][look], 0, dip)
    if ear:                                                                     # one ear turned to listen behind
        del S[max(q for q in S if q[1] == min(b for _, b in S))]
    tall = -kind['body'][1]
    for (a, b), ch in S.items():
        name, step = ink[ch]
        if ch in 'bd':
            top = (a, b - 1) not in S
            step = step + (1.0 if b < -tall * .72 else 0 if b < -tall * .56 else -.7) + roan * (_hash(a, b, seed) - .5)
            if top and 1 < a and _hash(a, 5, seed) < .93:
                name, step = SNOW, 7.4 + 1.6 * _hash(a, 6, seed)
            elif (a, b - 2) not in S and 1 < a and _hash(a, 7, seed) < .5:
                name, step = SNOW, 5.8
        elif ch == 'm' and (a, b - 1) not in S and _hash(a, b, seed + 1) < .7:
            name, step = SNOW, 7.6
        T.dot(x + (-a if flip else a), foot - up + b, name, step)


def coat(r, base, points, mane, face):
    p = lambda s: (r, s)
    return dict(b=p(base), d=p(base - 1.0), h=p(face), H=p(face + 1.6), j=p(face - 1.0), z=p(face - 1.6), n=p(0), k=p(0), e=p(face - .4), m=p(mane), t=p(mane + .4), L=p(points), l=p(max(0, points - 1.0)), o=p(0.2))


ROAN = coat('nd_blueroan', 4.0, 1.4, 0.8, 2.3)
RED = coat('nd_bay', 4.2, 1.2, 0.3, 4.0)
FAWN = dict(coat('nd_foalcoat', 4.5, 3.6, .8, 4.6), z=('nd_foalcoat', 8.0), n=('nd_foalcoat', 1.0), l=('nd_foalcoat', 2.0), d=('nd_foalcoat', 5.2), e=('nd_foalcoat', 2.4))


# ---- the tale, pose by pose; a table's value holds until the next entry
def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


# near forelegs at work
MARE_LEG = {'lift': [(3, -8), (.6, -6.4), (1.6, -3), (1, -2)], 'reach': [(3, -8), (0, -5), (-4, -1.4), (-5, 0)], 'drag': [(3, -8), (1.6, -4), (-1.6, -1), (-2.4, 0)], 'back': [(3, -8), (3.4, -4), (4, -1), (4, 0)]}
FOAL_LEG = {'up': [(2, -6), (-1.6, -5), (-1.4, -3), (-.6, -2)], 'down': [(2, -6), (.6, -3), (-1.4, -1), (-2, 0)], 'reach': [(2, -6), (-1, -4), (-4, -1.4), (-5, 0)], 'drag': [(2, -6), (.4, -3), (-2, -1), (-2.6, 0)], 'back': [(2, -6), (2.4, -3), (3, -1), (3, 0)]}
PAW = {'up': dict(F=FOAL_LEG['up']), 'down': dict(F=FOAL_LEG['down'])}
SPRING = dict(F=[(2, -6), (1.4, -3), (.6, -1), (0, 0)], f=[(.8, -6), (-1, -3), (-2, -1), (-2.4, 0)], B=[(8.6, -6), (10, -4), (10.6, -1), (11, 0)], b=[(7.4, -6), (8, -3), (8, -1), (8, 0)], high=True)
AIR = dict(F=[(2, -6), (-.6, -5), (-.4, -3), (.4, -2)], f=[(.8, -6), (-2, -5), (-2.4, -3), (-2, -2)], B=[(8.6, -6), (10, -4.4), (9.4, -3), (8.6, -2)], b=[(7.4, -6), (7.6, -4.4), (6.6, -3), (6, -2)], high=True)
LAND = dict(F=[(2, -5), (0, -2), (-1, -1), (-1.6, 0)], f=[(.8, -5), (-2, -3), (-3.6, -1), (-4, 0)], B=[(8.6, -5), (10.6, -3), (11.6, -1), (12, 0)], b=[(7.4, -5), (8, -3), (7.4, -1), (7, 0)], high=True)
# the mare: head, near foreleg
MARES = {0: ('up', None), 6: ('level', 'lift'), 7: ('level', 'reach'), 8: ('level', 'drag'), 9: ('level', 'back'), 10: ('level', None), 11: ('low', None), 26: ('level', None), 29: ('up', None)}
# the foal: head, legs, rows off the snow
FOALS = {0: ('level', PAW['up'], 0), 1: ('level', PAW['down'], 0), 2: ('level', PAW['up'], 0), 3: ('level', PAW['down'], 0), 4: ('level', PAW['up'], 0), 5: ('level', PAW['down'], 0), 6: ('up', None, 0), 13: ('level', None, 0),
         14: ('level', PAW['up'], 0), 15: ('level', dict(F=FOAL_LEG['reach']), 0), 16: ('level', dict(F=FOAL_LEG['drag']), 0), 17: ('level', dict(F=FOAL_LEG['back']), 0), 18: ('low', None, 0), 20: ('up', None, 0),
         22: ('up', SPRING, 2), 23: ('up', AIR, 5), 24: ('up', SPRING, 2), 25: ('up', LAND, 0), 26: ('up', None, 0), 28: ('low', None, 0), 30: ('level', PAW['up'], 0), 31: ('level', PAW['down'], 0)}
# the bay: rows the head sinks, tail; BREATHS: the pose each breath begins and how old it is
BAYS = {0: (0, 0), 7: (0, 1), 10: (0, 0), 23: (1, 0), 24: (2, 0), 29: (1, 0), 30: (0, 0)}
BREATHS = dict(mare={1: 0, 2: 1, 3: 2, 4: 3}, bay={14: 0, 15: 1, 17: 2, 19: 3})
# bare spots: first and last column, how high the grass stands (0 none)
MINE = {0: None, 16: (24, 27, 0), 17: (23, 27, 3), 25: None}
HERS = {0: None, 8: (34, 37, 0), 9: (34, 41, 3), 14: (34, 41, 2), 20: (34, 41, 1), 27: (36, 41, 1), 28: (38, 41, 1), 29: (40, 41, 0), 30: None}
# the grass in them, highest row first
GRASS = {5: ['..y..', 'g.y.d', 'gdgyd'], 8: ['....y...', '.y..g.d.', 'gd.yg.yd']}


def bare(T, spot, row, turn=False):
    """A spot pawed free: dark earth in a dent with a blue rim of snow beyond and pushed snow at one end, dry grass standing in it."""
    if not spot:
        return
    a, b, tall = spot
    T.put(box(a - 1, row - 1, b + 1, row - 1), SNOW, 1.6)
    T.put(box(a, row, b, row) | box(a + 1, row + 1, b, row + 1), 'nd_earth', 2.0)
    T.put(box(b + 1, row, b + 1, row) | box(b + 1, row + 1, b + 2, row + 1), SNOW, 6.0)
    for j in range(tall):
        for x in range(a, b + 1):
            ch = GRASS[5 if b < 30 else 8][2 - j][x - b - 1]
            if ch != '.':
                T.dot(x, row - j, 'nd_drygrass', dict(d=2.6, g=3.8, y=5.4)[ch] + .5 * j)


# snow on the move: columns and rows up from the foal's chest and hooves, step
FLY = {0: [(-3, 1, 6.6), (-5, 2, 6.0)], 1: [(-6, 0, 5.8)], 6: [], 7: [], 8: [(-1, 1, 6.6), (17, 1, 5.6)], 9: [], 16: [(-2, 1, 6.2)], 17: [],
       25: [(-7, 1, 6.6), (-9, 2, 6.0), (-13, 1, 6.4), (-15, 2, 5.6), (7, 0, 6.8), (8, 1, 6.6), (9, 1, 5.8), (5, 1, 6.6), (6, 1, 6.2), (3, 0, 6.6), (2, 0, 6.6), (1, 0, 6.2), (6, 0, 6.6), (4, 0, 6.8)],
       26: [(-10, 0, 5.6), (-15, 1, 5.2), (1, 0, 5.6), (2, 0, 6.0), (3, 0, 6.0), (4, 0, 6.0), (5, 0, 5.6), (9, 1, 5.6)], 28: [(2, 0, 5.4), (3, 0, 5.4), (4, 0, 5.2)], 29: [], 30: [(-3, 1, 6.6), (-5, 2, 6.0)], 31: [(-6, 0, 5.8)]}
FLY.update({2: FLY[0], 3: FLY[1], 4: FLY[0], 5: FLY[1]})


def veil(T, p, row):
    """A low veil of snow that the wind drives over the bench from the left, once a loop."""
    if not 25 <= p <= 31:
        return
    front = 6 + 9.0 * (p - 24)
    for y, late, long in ((row - 1, 0, 15), (row, 3, 20), (row + 1, 7, 13)):
        T.lift(box(front - late - long, y, front - late, y) & T.isa(SNOW) & (_hash(XX // 2, y, 51) > .16), 1.4)


def breath(T, x, y, age, way):
    """Breath in the cold: a small cloud before the nostrils that drifts away and thins."""
    shape = {0: [(0, 0), (1, 0), (1, -1)], 1: [(1, 0), (2, 0), (3, 0), (2, -1), (3, -1), (4, -1)], 2: [(2, -1), (3, -1), (4, -1), (5, -1), (3, -2), (4, -2)], 3: [(4, -2), (5, -2), (6, -2), (5, -3)]}[age]
    for a, b in shape:
        u, v = int(x + way * a), int(y + b)
        if 0 <= u < N and 0 <= v < N:                                           # over snow, clay or ice alike
            T.dot(u, v, 'nd_steam', (6.0, 5.8, 5.0, 4.2)[age])


def shadow(T, x0, x1, row, by=1.0):
    on = (((XX - (x0 + x1) / 2 - 2) / ((x1 - x0) / 2 + 3)) ** 2 + ((YY - row - .5) / 1.6) ** 2 <= 1) & T.isa(SNOW)
    T.lift(on, -by)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    badlands(T, art)
    plain(T, art)
    bench(T, art)
    (bx, bf), (mx, mf), (fx, ff) = P['bay'], P['mare'], P['foal']
    shadow(T, bx - 13, bx, bf, .8)
    shadow(T, mx, mx + 17, mf)
    shadow(T, fx - 10, fx, ff)
    k = at_pose(BAYS, p)
    horse(T, 'BAY', bx, bf, RED, dip=k[0], swish=k[1], ear=p in (3, 4, 5, 12, 13, 20), flip=True, seed=5, thick=1)
    if p in BREATHS['bay']:
        breath(T, bx + 8, bf - 11 + k[0], BREATHS['bay'][p], 1)
    bare(T, at_pose(HERS, p), mf)
    look, leg = at_pose(MARES, p)
    horse(T, 'MARE', mx, mf, ROAN, look=look, legs=dict(F=MARE_LEG[leg]) if leg else None, roan=1.2, swish=int(p in (3, 4, 14, 15, 27, 28, 29)), ear=p in (2, 3, 4, 30))
    if p in BREATHS['mare']:
        breath(T, mx - 10, mf - 15, BREATHS['mare'][p], -1)
    look, legs, up = at_pose(FOALS, p)
    up = min(up, P['leap'])
    bare(T, at_pose(MINE, p), ff)
    horse(T, 'FOAL', fx, ff, FAWN, look=look, legs=legs, up=up, flip=True, seed=3, thick=1)
    for a, b, st in at_pose(FLY, p):
        T.dot(fx + a, ff - b, SNOW, st)
    veil(T, p, mf)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wind canyon horses')


if __name__ == '__main__':
    skies = {'pink evening': [(y, pk.shade('nd_pinkdusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
