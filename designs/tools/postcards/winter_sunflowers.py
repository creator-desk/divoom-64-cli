"""winter-sunflowers: a cock pheasant flies up to the seeds of a dry sunflower, and his weight bends it down to the hen; North Dakota, the opener, for 10 January 2028, on a 64x64 LED panel.

The picture. A field of sunflowers left standing in the snow, just after sunrise. The rows run back over flat ground to one level horizon and open toward the sun, which lies on it at the left; its light comes down the lane between the rows, and the snow everywhere else is blue. Every bowed head carries a cap of snow on its back.
A large head hangs at the upper right, another stands at the left, a third in the middle is the one the tale is about. A cock pheasant stands under it, a hen picks up seeds at the left, a third bird is busy far off in the light. A row of trees planted against the wind stands on the horizon.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cock looks up at the seeds, stretches, hops and falls short. He flies up and lands on the back of the head, in its snow, and stands there proudly, on the one side that has no seeds. Slowly the stalk bends under him, all the way down, and sets the seeds in front of the hen, who walks up and eats.
He looks round, then leans over the edge for a share, and that tips him off. The stalk springs up, flings a few seeds to where the hen stood before, and she walks back to them. He is under the head again and looks up.

How the loop closes. Nothing is lost for good. His landing knocks some snow off, but the head is pressed into a soft drift, and as it springs up it lifts a full cap out of it like a shovel. The seeds the hen eats at the start are those flung to her at the end of the loop before. The sun stands still: in ten seconds it would rise by less than a tenth of its own width.

The face. The horizon lies on row 33 instead of 22 and the head hangs lower, so the clock and date have plain blue and violet sky and the light text pair; nothing changes at x 10-54 above row 28. The large head at the right stays outside column 54. Birds and tale are the same in both versions.

Facts, from written sources (North Dakota State University's variety trials and its guide to the stages of sunflowers; the Washington wildlife department, Pheasants Forever and the University of Maryland's extension on pheasants; a USDA sheet for North Dakota on food plots). Oil sunflowers there grow 1.2 to 1.7 m tall. Corn or sunflowers left standing give birds food above the snow, and pheasants feed on them.
A cock is up to 90 cm long, more than half of it tail, and weighs 1.1 to 1.4 kg.

Sizes. The cock is 19 px long and 13 high at 24 px to the metre, about 0.8 m; the hen 16 px, 0.65 m. The middle head hangs 25 rows over the snow in the art and 22 on the face, about 1 m, bowed from a stalk that would be 1.4 m upright. The far bird is 7 px long, about 12 m away.

Where it departs from them. The heads are 12 to 17 px across, two to three times their true 15 to 25 cm, so that seeds and bracts can be seen. A dry stalk would more likely snap or barely give under a pheasant than bow to the ground and spring up. The hen shows no fear of him; in winter cocks and hens mostly flock apart, and feed together where there is plenty.

Set here for the series: the nd_* ramps and the text pairs; `head`, `plant`, `stalk`, `cap`, `leaf`, `FIELD` with `middle`, `field`, `shade`, `cock`, `hen`, and the tables of the tale.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'winter-sunflowers'
FRAMES, SPEED = 48, 200
META = {"title": "Winter Sunflowers", "category": "nature",
        "description": "Sunrise over a field of dry sunflowers, every bowed head wearing a cap of snow: a pheasant flies up to the seeds, and his weight brings them down to somebody else. "
                       "#sunflower #pheasant #pixelart"}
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

# hor: the row of the horizon; foot: the row the birds stand on; sun: its column and radius, and the point all rows run to; high: rows from the ground up to the middle of the bowed head the tale is about
PLAN = {
    True: dict(hor=22, foot=60, sun=(12, 3.7), high=25, sky=[(0, 1.2), (6, 2.6), (12, 4.6), (17, 6.6), (22, 8.6)], cloud=[(27, 4, 25, 1.0), (33, 5, 14, 1.6), (0, 8, 14, .9), (22, 12, 17, 1.0), (24, 13, 9, 1.5)]),
    False: dict(hor=33, foot=62, sun=(7, 3.7), high=22.5, sky=[(0, 0.8), (12, 1.7), (24, 2.9), (27, 4.7), (30, 7.0), (33, 8.8)], cloud=[(0, 9, 7, .9), (0, 10, 4, 1.4), (57, 24, 6, .9), (24, 28, 18, .9)]),
}
SNOW = 'nd_prairiesnow'


def oval(cx, cy, a, b):
    return ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 <= 1


def bezier(a, b, c, d, n=40):
    t = np.linspace(0, 1, n)[:, None]
    a, b, c, d = (np.array(q, float) for q in (a, b, c, d))
    return a * (1 - t) ** 3 + 3 * b * t * (1 - t) ** 2 + 3 * c * t * t * (1 - t) + d * t ** 3


# ---- the sunflowers

# dry leaves, hanging from their stalk at the upper left; l a lit edge, m the blade, d its fold
LEAF = {
    'long': ['mm.....', '.lmmm..', '..lmmm.', '...dmml', '...ddm.', '..ddm..', '...d...'],
    'hook': ['mlm...', '.dmml.', '..ddm.', '..dm..', '...d..'],
    'curl': ['mm....', '.lmm..', '.dmml.', '..ddmm', '..d.d.'],
    'bit': ['ml.', '.dm', '..d'],
}


def leaf(T, kind, x, y, flip=False, dim=0.0):
    T.sprite(LEAF[kind], x - (len(LEAF[kind][0]) - 1 if flip else 0), y + len(LEAF[kind]) - 1, dict(l=('nd_stalk', 6.2 - dim), m=('nd_stalk', 4.2 - .6 * dim), d=('nd_stalk', 2.4)), flip=flip)


def stalk(T, pts, thick, dim=0.0):
    """A stalk along points from the ground up: dark, with the low sun on its left edge."""
    near = np.full((N, N), 99.0)
    side = np.zeros((N, N))
    for i, (x, y) in enumerate(pts):
        d = np.hypot(XX - x, YY - y) - thick * (1 - .45 * i / len(pts))
        near = np.where(d < near, d, near)
        side = np.where(d <= near, XX - x, side)
    on = near < 0
    T.put(on, 'nd_stalk', whole(np.where(on & ~shifted(on, 1, 0), 5.4 - dim, 2.6 - .3 * dim), 2))
    return on


def cap(T, back, cx, a, tall, sun=8.6, dim=0.0):
    """Snow lying on what is under it: one smooth top, lit from the left, blue below."""
    if tall <= 0.2:
        return
    top = np.where(back.any(0), back.argmax(0), 99).astype(float)
    t = tall * np.clip(2.4 * (1 - ((np.arange(N) - cx) / (a * .97)) ** 2), 0, 1)
    line = np.where(t > .3, top - np.maximum(t, .6), 99)
    q = np.stack([np.roll(line, 1), line, np.roll(line, -1)])
    line = np.where(line < 98, np.sort(q, 0)[1], 99)
    line = np.round(line)
    d = YY - line
    on = (line < 98) & (d >= 0) & (YY <= top + 1)
    T.put(on, SNOW, whole(np.where(d < 1, sun, 5.6) - .8 * (XX > cx + a * .3) - 1.2 * (YY >= top) - dim, 2))


def head(T, cx, cy, a, b, turn, seed, snow=3.0, dim=0.0, eaten=0):
    """A bowed head: the pale back above, a ragged ring of dry bracts, the dark face turned down and toward us; snow on its back. turn: degrees, the right end down."""
    c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
    u, v = (XX - cx) * c + (YY - cy) * s, -(XX - cx) * s + (YY - cy) * c
    n = int(np.interp(a, [2, 5, 9], [7, 12, 16]))
    k = (np.arctan2(v / b, u / a) / (2 * np.pi) * n + .35 * np.hypot(u / a, v / b)) % n        # the bracts curl a little, all one way
    tip = _hash(np.floor(k), 0 * k, seed)
    spike = np.clip(1 - np.abs(k % 1 - .5) * 1.7, 0, 1) * (.35 + .65 * tip)
    r = np.hypot(u / a, v / b)
    back = r <= 1
    ring = r <= 1 + np.where(v > -.75 * b, .62, .1) * spike * np.interp(a, [2, 4], [.4, 1])
    T.put(ring, 'nd_stalk', whole(5.0 + 2.8 * (_hash(np.floor(k), 1 + 0 * k, seed) - .4) - .9 * u / a + .8 * (r > 1.12) - dim, 2))
    f = (np.abs(u / (a * .80)) ** 2.4 + np.abs((v - .08 * b) / (b * .80)) ** 2.4) ** (1 / 2.4)
    grain = vn(u / 1.4 + v / 3, v / 1.2, 1.0, seed) - .5
    T.put(f <= 1, 'nd_seedhead', whole(np.where(f > .76, 4.2, np.where(f > .4, 1.6, 2.8)) + 1.5 * grain - .7 * u / a, 2))
    if a > 4.5:                                                              # the seeds stand in curving rows
        T.lift((f < .74) & (np.sin(np.arctan2(v, u) * 5 + r * 5.5) > .35), .9)
    if eaten:
        gone = np.hypot((u + .22 * a) / (.40 * a), (v - .42 * b) / (.36 * b)) + 1.0 * (vn(XX / 1.7, YY / 1.7, 1.0, seed + 5) - .5) < 1
        T.put(gone & (f < .9), 'nd_seedhead', whole(6.2 + 1.6 * grain, 2))
    cap(T, back, cx + .06 * a, a * .9, snow, 8.6 - dim, dim * .4)
    return back


def plant(T, x, foot, cx, cy, a, b, turn, seed, thick, leaves=(), snow=3.0, dim=0.0, eaten=0, arch=None, rise=0):
    """A whole sunflower: its stalk rises from (x, foot), bends over and carries the head from behind."""
    tall = foot - cy
    p = (cx + (-.35 * a if x < cx else .35 * a), cy - .75 * b)
    up = arch if arch is not None else .3 * b + 3
    pts = bezier((x, foot + .4), (x - .04 * (cx - x), foot - max(.75 * tall, rise)), ((x + p[0]) / 2, p[1] - up * 1.5), p)
    stalk(T, pts, thick, dim)
    for kind, y, flip in leaves:
        i = np.argmin(np.abs(pts[:26, 1] - (foot - y)))
        leaf(T, kind, int(round(pts[i, 0])) + (-1 if flip else 1), int(foot - y), flip, dim)
    return head(T, cx, cy, a, b, turn, seed, snow, dim, eaten)


# ---- the field

# the plants of the middle distance, drawn by hand, each stalk k at the right with its head bent to the left; s snow, b bracts, B lit bracts, D the dark face, l leaves
FIELD = {
    'a': ['.ss.', 'BDbk', '.b.k', '...k', '...k'],
    'b': ['..ss.', '.BDsk', 'BDDbk', '.b..k', '...lk', '....k', '....k'],
    'c': ['...ss..', '..sssk.', '.BbDbk.', '.BDDbk.', '..bbk..', '.b..k..', '....kl.', '....k.l', '...lk..', '....k..', '....k..'],
    'd': ['..ss....', '.ssssk..', '.bDDbbk.', 'BDDDb.k.', 'BbDbb.k.', '.B.b..kl', '......k.', '....llk.', '...l..k.', '......k.', '.......k', '.......k'],
    'e': ['....sss..', '...ssssk.', '..BbDDbk.', '.BDDDDbbk', '.BDDDDb.k', '.BbDDb..k', '..B.bb..k', '.B...b.lk', '......llk', '.....l..k', '........k', '.......k.', '.......kl', '.......k.', '.......k.'],
}
# column of the stalk's foot, its row, drawing, mirrored
MIDDLE = {
    True: [(18, 28, 'a', 0), (23, 29, 'a', 1), (31, 29, 'a', 0), (36, 28, 'a', 1), (43, 29, 'a', 0), (48, 28, 'a', 1), (3, 29, 'a', 0), (27, 32, 'b', 1), (40, 32, 'b', 0), (50, 33, 'b', 1), (4, 34, 'b', 0), (45, 38, 'c', 1), (56, 41, 'd', 0), (5, 36, 'b', 1)],
    False: [(14, 39, 'a', 0), (19, 40, 'a', 1), (26, 39, 'a', 0), (43, 39, 'a', 1), (48, 40, 'a', 0), (54, 39, 'a', 1), (3, 40, 'a', 0), (22, 43, 'b', 1), (47, 44, 'b', 0), (57, 45, 'b', 0), (22, 45, 'b', 1), (52, 50, 'c', 1), (4, 43, 'b', 1)],
}


def sky(T, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY)
    cx, r = P['sun']
    glow = np.hypot((XX - cx) / 16.0, (YY - P['hor']) / (7.0 if art else 4.4))
    st = st + 1.2 * np.clip(1 - glow, 0, 1) - .6 * np.clip((XX - 30) / 34.0, 0, 1) * np.clip((YY - P['hor'] + 12) / 12.0, 0, 1)
    T.put(YY < P['hor'], 'nd_apricotdawn', whole(st, 4))
    for x, y, long, by in P['cloud']:
        T.lift(box(x, y, x + long, y), by)
    T.put((np.hypot(XX - cx, YY - P['hor'] + .5) < r) & (YY < P['hor']), 'nd_apricotdawn', 10)


def field(T, art):
    """Flat snow to one level horizon; the rows run to the sun, its light lies along the lanes, long blue shadows come toward us."""
    P = PLAN[art]
    H, cx = P['hor'], P['sun'][0]
    d = YY - H
    fan = (XX - cx) / (d + 2.5)                                             # the same all along one row of plants
    base = np.interp(d, [0, 2, 6, 14, 26, 42], [7.4, 5.7, 4.0, 2.8, 2.2, 1.9])
    rag = .30 * (vn(XX / 5.0, d / 1.7, 1.0, 12) - .5)
    lane = np.clip(1 - np.abs(fan + .05 + rag) / .40, 0, 1) ** .8 * np.interp(d, [0, 12, 40], [1.4, 2.2, 1.5])
    roll = 1.3 * (vn(fan * 2.6 + 9, d / 15.0, 1.0, 4) - .5) + 1.0 * (vn(XX / 9.0, d / 3.0, 1.0, 6) - .5)
    T.put(d >= 0, SNOW, whole(base + lane + roll, 2))
    far = d - 3.0 * vn(XX / 3.2, 0 * XX, 1.0, 3)                             # the far rows melt into one thin brown line with snow on it
    clear = np.abs(XX - cx) > 3.5
    T.put((d >= 0) & (far < 1.0) & clear & (_hash(XX, d, 5) > .22 * d), 'nd_stalk', whole(4.4 + 1.8 * (vn(XX / 1.7, d, 1.0, 8) - .5), 2))
    T.put((d == 0) & clear & (_hash(XX, 7, 5) > .74), SNOW, 6.6)
    wood = np.interp(XX, [35, 38, 43, 45, 47, 50, 56, 58], [.4, 1.4, 1.2, 0, 1.0, 1.6, 1.0, 0]) + .9 * vn(XX / 3.4, 0 * XX, 1.0, 14)
    T.put((d < 0) & (d >= -np.round(wood)) & (XX > 35) & (XX < 58), 'nd_hillside', whole(4.6 + .8 * vn(XX / 2.0, YY, 1.0, 15), 2))       # a row of trees planted against the wind, far off


def shade(T, art, x, foot, wide, long=60, by=1.3):
    """The long shadow of what stands at (x, foot): away from the sun, toward us, widening."""
    P = PLAN[art]
    H, cx = P['hor'], P['sun'][0]
    k = (x - cx) / (foot - H + 1.0)
    dy = YY - foot
    on = (dy >= 0) & (dy <= long) & (np.abs(XX - x - k * dy) <= wide * (1 + dy / 26.0)) & T.isa(SNOW)
    T.lift(on, -by)


def middle(T, art):
    for x, foot, kind, flip in sorted(MIDDLE[art], key=lambda q: q[1]):
        rows = FIELD[kind]
        d = foot - PLAN[art]['hor']
        up = np.interp(d, [5, 18], [1.4, 0])                                 # paler and closer in tone far off
        shade(T, art, x, foot, .5 if d < 12 else .8, 10, .8)
        ink = dict(s=(SNOW, 8.4), b=('nd_stalk', 4.4 + .5 * up), B=('nd_stalk', 6.4), D=('nd_seedhead', 2.0 + up), k=('nd_stalk', 3.0 + up), l=('nd_stalk', 3.8 + .6 * up))
        w = len(rows[0])
        k = rows[-1].index('k')
        T.sprite(rows, x - (w - 1 - k if flip else k), foot, ink, flip=bool(flip))


# ---- the birds, drawn looking right; column 14 stands over the middle of the cock's feet, column 9 over the hen's

COCK = ['tT.................',
        'ttTtt..............',
        '..tttTtt.oooCC.....',
        '....ttTtroCocokCm..',
        '......ttrkocCkcmmm.',
        '........rkcokcccmm.',
        '.........kkcckcmmm.',
        '...........mkmmkm..']
LEGS = {'stand': ['.............g.g...', '.............g.g...', '............gg.gg..'],
        'tip': ['.............g.g...', '.............g.g...', '.............g.g...', '.............g.g...'],
        'low': ['............gg.gg..'],
        'walk': ['.............g.g...', '............g..g...', '...........gg...gg.'],
        'hang': ['...........gg......', '..........gg.......'],
        'none': []}
HEADS = {'level': ['.GGG..', 'GGRKR.', 'GGRRRb', '.GGG..', '.WWW..', '.mmm..'],
         'up': ['...RRb', '..GRKR', '.GGRR.', '.GGG..', '.WWW..', 'mmm...'],
         'down': ['......', '......', 'mWGGG.', 'mWGRKR', '.WGGRR', '.....b']}
WINGS = {'up': ['.w.w.w....', '.wTwTw....', '..wwwwo...', '..Twwwoo..', '...wwwooo.', '....wwooo.', '.....wooo.'],
         'half': ['w.w.......', 'wTwwo.....', '.wTwwwoo..', '..wwwwooo.', '...wwwoo..'],
         'down': ['....ooooo.', '...wwwooo.', '..wwwwwo..', '.wwwwww...', '.wTwTw....', '.w.w.w....']}
WINGAT = {'up': (6, 5), 'half': (5, 2), 'down': (6, -2)}
CINK = dict(t=('nd_hen', 6.4), T=('nd_hen', 1.8), r=('nd_hen', 7.0), o=('nd_pheasant', 7.8), C=('nd_pheasant', 6.6), c=('nd_pheasant', 5.2), k=('nd_pheasant', 1.6), m=('nd_pheasant', 3.0), g=('nd_hen', 4.4),
            G=('nd_pheasantgreen', 2.6), R=('nd_paint_red', 5.2), K=('nd_pheasantgreen', 0), b=('nd_hen', 8.6), W=('nd_drift', 9.0), w=('nd_hen', 5.6))
WINK = dict(CINK, W=('nd_hen', 2.6))


def cock(T, x, foot, look='level', legs='stand', neck=0, wing=None, back=False, flip=True, lean=0):
    """The cock: x the middle of his feet, foot their row; look: level, up or down; neck: extra rows; back: his head turned round; flip: he faces left."""
    rows = COCK + LEGS[legs]
    m = (lambda c: x - (c - 14)) if flip else (lambda c: x + (c - 14))
    top = foot - len(rows) + 1
    T.sprite(rows, x - (4 if flip else 14), foot, CINK, flip=flip)
    h = HEADS[look]
    hx, hy = 14 + lean, top + 4 - neck                                       # its first column, its last row
    if look == 'down':
        hx, hy = 17 + lean, top + 6 - neck
    for j in range(neck):                                                    # more neck
        for c in (15, 16, 17):
            T.dot(m(c), top + 2 - j, *CINK['m'])
    w = len(h[0])
    a = m(hx + w - 1) if flip else m(hx)
    T.sprite(h, a, hy, CINK, flip=flip != back)
    if wing:
        wx, wy = WINGAT[wing]
        q = WINGS[wing]
        a = m(wx + len(q[0]) - 1) if flip else m(wx)
        T.sprite(q, a, top + 6 - wy, WINK, flip=flip)


HEN = ['tT...........',
       '.ttT..hhHh...',
       '..tthhHhhHhh.',
       '....HhhHhhhh.',
       '....hhHhhHhh.',
       '.....phhhhp..',
       '......pppp...']
HENLEGS = {'stand': ['........g.g..', '.......gg.gg.'], 'walk': ['.......g..g..', '......gg...gg']}
HENHEADS = {'level': ['.Hh..', 'hhkhb', '.ppp.', '.hh..', '.hh..'], 'up': ['..hhb', '.hkh.', '.Hp..', '.hh..', '.hh..'],
            'peck': ['hh....', 'hhh...', '.hhh..', '.Hhkh.', '..pphb', '.....b'], 'eat': ['......', 'hhh...', '.hHhh.', '..hkhb', '..ppp.']}
HINK = dict(h=('nd_hen', 5.6), H=('nd_hen', 3.8), p=('nd_hen', 7.8), t=('nd_hen', 5.2), T=('nd_hen', 2.0), g=('nd_hen', 3.6), k=('nd_hen', 0), b=('nd_hen', 3.4))


def hen(T, x, foot, look='level', legs='stand', flip=False):
    rows = HEN + HENLEGS[legs]
    top = foot - len(rows) + 1
    T.sprite(rows, x - (3 if flip else 9), foot, HINK, flip=flip)
    h = HENHEADS[look]
    hx, hy = {'level': (9, 2), 'up': (9, 2), 'peck': (10, 8), 'eat': (10, 4)}[look]
    w = len(h[0])
    T.sprite(h, x - (hx - 9) - (w - 1) if flip else x + hx - 9, top + hy, HINK, flip=flip)


# ---- the tale, pose by pose (32 poses)

STEM = 18                                                                   # the column where the sunflower of the tale stands
# how far it is bent down: 0 at rest, 1 on the ground; and how much snow lies on it
BENT = {0: 0, 13: .17, 14: .29, 16: .41, 17: .55, 18: .71, 19: .87, 20: 1, 25: .88, 26: .62, 27: .32, 28: .06, 29: -.05, 30: 0}
LOAD = {0: 3.2, 13: 2.2, 14: 1.4, 20: 2.0, 21: 2.6, 26: 4.0, 27: 3.7, 28: 3.2}
# the cock: ('ground', column, rows up, more) or ('on', more)
G, O = 'ground', 'on'
COCKS = {0: (G, 43, 0, dict(look='up')), 2: (G, 42, 0, dict(look='up', legs='tip', neck=1)), 4: (G, 43, 0, {}), 5: (G, 43, 0, dict(look='up', legs='low')), 6: (G, 42, 4, dict(look='up', legs='hang', wing='half')),
         7: (G, 43, 0, dict(look='level', legs='low')), 8: (G, 44, 0, dict(back=True)), 9: (G, 46, 0, dict(look='up', legs='low')), 10: (G, 47, 6, dict(look='up', legs='hang', wing='down')), 11: (G, 46, 12, dict(legs='hang', wing='up')),
         12: (G, 40, 20, dict(legs='hang', wing='down')), 13: (O, dict(legs='low', wing='half')), 14: (O, {}), 16: (O, {}), 18: (O, dict(back=True)), 19: (O, {}), 20: (O, dict(look='down', legs='low')),
         22: (O, dict(back=True)), 23: (O, dict(look='down', legs='low')), 24: (O, dict(look='down', legs='low', lean=1)), 25: (G, 52, 4, dict(legs='hang', wing='half')), 26: (G, 52, 0, dict(legs='low')), 27: (G, 50, 0, dict(look='up')),
         29: (G, 48, 0, dict(look='up', legs='walk')), 30: (G, 45, 0, dict(look='up')), 31: (G, 44, 0, dict(look='up', legs='walk'))}
HENS = {0: (9, 'peck'), 2: (9, 'level'), 4: (9, 'peck'), 6: (9, 'level'), 9: (9, 'peck'), 11: (9, 'level'), 14: (9, 'up'), 16: (11, 'level', 'walk'), 17: (14, 'level'), 18: (18, 'level', 'walk'), 19: (22, 'level'),
        20: (25, 'level', 'walk'), 21: (27, 'eat'), 22: (27, 'level'), 23: (27, 'eat'), 25: (27, 'level'), 26: (27, 'up'), 27: (24, 'level', 'stand', True), 28: (20, 'level', 'walk', True), 29: (16, 'level', 'stand', True),
        30: (12, 'level', 'walk', True), 31: (9, 'level')}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def tale(art, p):
    """Where the head of the tale is: middle, turn, and the arch of its stalk."""
    P = PLAN[art]
    h = at_pose(BENT, p)
    cy = P['foot'] - P['high'] + (P['high'] - 5.0) * h
    return 33 + 9.0 * np.sin(np.clip(h, 0, 1) * np.pi / 2), cy, -8 + 32 * h, h


# snow that flies when he lands (13), when the head meets the drift (20) and when it springs up (26): columns and rows from the middle of the head, step
PUFF = {13: [(-8, 0, 6.5), (-7, 2, 5.5), (8, 1, 6.5), (7, 3, 5.5), (-9, 3, 5.0)], 14: [(-9, 6, 5.0), (-8, 8, 4.5), (8, 7, 5.0), (9, 9, 4.5)],
        20: [(-8, 2, 6.0), (-10, 3, 5.0), (9, 0, 6.5), (11, 1, 5.5), (12, 3, 5.0), (10, 3, 5.5)], 21: [(-9, 4, 4.5), (11, 3, 5.0), (13, 4, 4.5)],
        26: [(-5, 9, 6.0), (-2, 11, 5.0), (3, 10, 6.0), (5, 13, 5.0), (0, 13, 5.5)], 27: [(-4, 13, 5.0), (3, 15, 5.0), (6, 17, 4.5), (0, 18, 4.5)]}
# seeds: flung to the left by the spring, lying on the snow until the hen has them; columns, rows over the ground
SEEDS = {27: [(27, 14), (30, 16), (28, 18)], 28: [(19, 10), (23, 12), (21, 14)], 29: [(15, 2), (18, 3), (16, 5)], 30: [(15, 0), (12, -1), (16, -1)], 32: []}


def seeds(p):
    if p <= 10:
        return SEEDS[30][:3 if p < 1 else 2 if p < 5 else 1 if p < 10 else 0]
    return at_pose(SEEDS, p) if p >= 27 else []


# far off in the light between the rows a third bird picks about
FAR = {'up': ['.....G.', 'tt.ccw.', '..tccc.', '...k.k.'], 'peck': ['.......', 'tttcc..', '...ccc.', '...k.kG']}


def story(T, art, p):
    P = PLAN[art]
    foot = P['foot']
    cx, cy, turn, h = tale(art, p)
    A, B = 6.0, 5.0
    hx = at_pose(HENS, p)
    q = at_pose(COCKS, p)
    shade(T, art, STEM, foot, 1.2)
    T.sprite(FAR['peck' if 3 <= p <= 8 or 17 <= p <= 23 else 'up'], P['sun'][0] + (0 if art else 3), P['hor'] + 13, dict(G=('nd_pheasantgreen', 1.6), t=('nd_hen', 4.4), c=('nd_pheasant', 4.4), w=('nd_drift', 8.0), k=('nd_hen', 3.0)))
    # footing: a little shade under each bird
    T.lift(box(hx[0] - 4, foot + 1, hx[0] + 4, foot + 1) & T.isa(SNOW), -1.0)
    if q[0] == G:
        T.lift(box(q[1] - 5, foot + 1, q[1] + 5, foot + 1) & T.isa(SNOW), -1.0)
    plant(T, STEM, foot, cx, cy, A, B, turn, 3, 1.25, [('hook', 6, False), ('bit', 15, True)] if h < .5 else [('hook', 6, False), ('bit', 11, True)], at_pose(LOAD, p), 0, 1, arch=5 + 2 * max(h, 0), rise=13 * max(h, 0))
    if h > .8:                                                               # its rim lies in the drift
        low = foot + .6 - 3.0 * np.exp(-((XX - cx - 3) / 5.0) ** 2) + 1.4 * (vn(XX / 2.2, 0 * XX, 1.0, 17) - .5)
        T.put((YY >= low) & (YY <= foot + 2) & (np.abs(XX - cx - 2) < 10), SNOW, whole(3.4 + .8 * (YY - low < 1), 2))
    if q[0] == O:
        kw = q[1]
        cock(T, int(round(cx)) + (3 if h > .8 else 2), int(round(cy - B * .95 - .4 * at_pose(LOAD, p))) + (1 if h > .5 else 0), **kw)
    for x, y, st in PUFF.get(p, ()):
        T.dot(cx + x, min(cy + y, foot + 1), SNOW, st)
    for x, up in seeds(p):
        T.dot(x, foot - up, 'nd_seedhead', 1.0)
    hen(T, hx[0], foot, *hx[1:])
    if q[0] == G:
        cock(T, q[1], foot - q[2], **q[3])


def near(T, art, p):
    if art:
        plant(T, 62, 70, 54.4, 14.0, 7.4, 6.4, 14, 7, 1.7, [('long', 47, True)], 2.8, 0, 0)
        plant(T, 1, 68, 5.0, 41.0, 5.0, 4.2, -10, 11, 1.3, [('curl', 14, False)], 2.2)
    else:
        plant(T, 63, 70, 60.4, 18.0, 5.8, 5.2, 14, 7, 1.7, [('long', 43, True)], 2.6, 0, 0)
        plant(T, 0, 68, 3.6, 46.0, 4.6, 4.0, -10, 11, 1.2, [('curl', 12, False)], 2.2)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    field(T, art)
    middle(T, art)
    story(T, art, p)
    near(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'winter sunflowers')


if __name__ == '__main__':
    skies = {'apricot dawn': [(y, pk.shade('nd_apricotdawn', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
