"""capitol-tower-snow: the tall pale Capitol tower in Bismarck at blue hour, its windows coming on floor by floor as somebody walks down, and a skier who waits on the snowy lawn with a spare pair of skis; North Dakota, a held design, for 12 January 2029, on a 64x64 LED panel.

The picture. One tower alone on the plain under a deep blue sky with the first stars, a peach strip of last light along a level horizon. Two faces of it are seen: the narrow west side in the last light, the south front in shade. At its foot the tall glazed hall and the low wing with its rounded end; bare elms, lamplight on the snow, and a ring of ski track round the whole building.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A skier waits and looks up. High in the tower one floor lights, then the one below it: somebody is on the way down. Two floors farther it turns round and climbs again, for something forgotten, and the skier's shoulders drop. Then it comes all the way down, the skier's head following, and the door opens, a small warm rectangle.
The friend walks out, takes the spare skis, and the two glide off to the right, smaller and smaller, round behind the tower. Nobody is on the lawn and the floors are dark, but for a few rooms where people work late.

How the loop closes. The ring of track brings the two back on the other side of the building. The friend plants the skis where they stood and goes in again, and the lamps climb floor by floor to the top, where the next loop begins: it was one round in a break, and there will be another. Everybody who leaves comes back in view. The lamps are the kind that come on for whoever passes and go out by themselves: each fades over four poses.

The face. The tower stands at the right with its west side at columns 48-53, where nothing changes; the windows that light lie from column 55 on. Clock and date stand on plain dusk sky with the light text pair. The art has the whole tower free and more stars.

Facts, from written sources. The tower was finished in 1934 and is 73.7 m high; sources count 18, 19 or 21 floors. Architects: Joseph Bell DeRemer (died 1944) and William F. Kurke (died 1965) with Holabird and Root of Chicago (John Holabird died 1945, John Root the younger 1963). Pale limestone, narrow windows in upright stripes, a legislative wing with rounded walls on the west, a mall of open grass with elm walks to the south.

Sizes. The eye is about 1.2 m above the snow and the horizon lies at row 42 in the art, 46 on the face: a person whose feet are d rows below it is 1.4 d rows high, so 26, 17, 11, 7 and 4 rows on the way out. The tower is 40 rows high and 19 wide with both faces.

Where it departs from them. Twelve rows of windows stand for the floors, so that each can be seen to light. The door is about 9 m high, the lamps are near and small, the elms large. The offices' lamps are drawn as ones that follow a person; whether the building has such lamps, and whether anybody skis on this lawn, no source says. The later wing on the east is hidden. No statue, seal, flag or lettering.

New here: `tower`, `lights` with `PASS` and `LIT` (which floors somebody passes in each pose, and which windows light on each), `wing`, `lawn` with `RING`, `big` (a near figure from its joints, looking level, up or high up), `FAR` (people of 17, 11, 7 and 4 rows, walking, gliding and seen from the back), `planted`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'capitol-tower-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Tower on the Prairie", "category": "creative",
        "description": "Blue hour in Bismarck, and lamplight on the long snowy lawn: high in the tall pale Capitol a floor lights up, then the one below it, and a skier waiting with a spare pair of skis knows who is on the way down. "
                       "#bismarck #northdakota #pixelart"}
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

# base: the row of the tower's foot, which is the horizon's; west: the first column of its narrow west side; sky: (row, step) stops; wait: the foot of the skier who waits; stand: the foot of the planted skis
PLAN = {
    True: dict(base=42, west=41, sky=[(0, .8), (12, 1.9), (24, 3.5), (33, 5.6), (38, 7.6), (42, 9.4)], wait=(13, 60), stand=(33, 54),
               stars=[(6, 5, 7.6), (19, 11, 6.4), (31, 4, 7.2), (62, 14, 6.6), (27, 17, 6.0), (11, 20, 6.0)], lamps=[(30, 46), (61, 46)], tree=(1, 44), small=(7, 43)),
    False: dict(base=46, west=48, sky=[(0, .8), (12, 1.8), (24, 3.3), (32, 5.0), (40, 7.4), (46, 9.4)], wait=(13, 62), stand=(38, 57),
                stars=[(4, 4, 7.4), (13, 26, 6.2), (3, 19, 6.4)], lamps=[(35, 50)], tree=(1, 48), small=(7, 47)),
}
SNOW, STONE = 'nd_snowshade', 'nd_limestone'
FLOORS = 12


def mix(im, on, colour, a):
    a = (np.broadcast_to(a, (N, N)) * on)[..., None]
    a = np.round(a * 16) / 16
    im[:] = im * (1 - a) + np.broadcast_to(colour, (N, N, 3)) * a


# ---- the way through the building

# the floors somebody passes in each pose: down, back up two for something forgotten, down again and out; at the end in and up
PASS = {29: [1, 2], 30: [3, 4, 5], 31: [6, 7, 8, 9], 0: [10, 11, 12], 1: [12], 2: [11], 3: [10, 9], 4: [8], 5: [9], 6: [10], 7: [9, 8], 8: [7, 6], 9: [5, 4], 10: [3, 2], 11: [1]}
# the windows that lamp lights on each floor (bays from the left): no two floors next to each other alike
LIT = {12: (0, 1, 3), 11: (1, 2), 10: (0, 2, 3), 9: (0, 1), 8: (1, 2, 3), 7: (0, 3), 6: (1, 3), 5: (0, 1), 4: (2, 3), 3: (0, 3), 2: (1,), 1: (2, 3)}
# rooms where somebody works late, all evening: floor, bay; no floor is ever lit from end to end
LATE = [(9, 3), (6, 3), (4, 2), (2, 1)]


def level(f, p):
    """How bright the lamps of a floor are: they come up as somebody nears, stay while they pass, and fade by themselves over four poses."""
    out = 0.0
    for q, fs in PASS.items():
        if f in fs:
            out = max(out, {0: 1.0, 1: .62, 2: .32, 3: .12, BEATS - 1: .3}.get((p - q) % BEATS, 0))
    return out


def door(p):
    return {10: .25, 11: .6, 12: 1.0, 13: .8, 14: .45, 15: .2, 26: .3, 27: .7, 28: 1.0, 29: .7, 30: .3}.get(p, 0.0)


# ---- the building

def tower(T, art, p):
    P = PLAN[art]
    b, w = P['base'], P['west']
    x0 = w + 6                                                              # the first column of the south front
    top = b - 3 * FLOORS
    T.put(box(w, top, w + 5, b), STONE, 6.0)
    T.put(box(x0, top, x0 + 12, b), STONE, 4.5)
    T.put(box(w + 1, top - 2, w + 5, top - 1), STONE, 5.6)                  # two steps back at the top
    T.put(box(x0, top - 2, x0 + 10, top - 1), STONE, 4.5)
    T.put(box(w + 3, top - 4, w + 5, top - 3), STONE, 5.2)
    T.put(box(x0, top - 4, x0 + 8, top - 3), STONE, 4.1)
    for x, y, n in ((w + 3, top - 4, 12), (w + 1, top - 2, 2), (x0 + 9, top - 2, 2), (w, top, 1), (x0 + 11, top, 2)):
        T.put(box(x, y, x + n - 1, y), SNOW, 7.0)
    T.put(box(w + 5, top - 2, w + 5, b), STONE, 4.8)                        # the notched corner
    for i, x in enumerate((w + 1, w + 3)):
        T.put(box(x, top + 1, x, b - 1), STONE, 2.0)                       # dark spandrels, so that each bay runs up as one stripe
    for i in range(4):
        x = x0 + 1 + 3 * i
        T.put(box(x, top + 1, x + 1, b - 1), STONE, 1.0)
    for f in range(1, FLOORS + 1):
        y = b - 3 * f + 1
        for x in (w + 1, w + 3):
            T.put(box(x, y, x, y + 1), STONE, 3.0)
        for i in range(4):
            x = x0 + 1 + 3 * i
            T.put(box(x, y, x + 1, y + 1), STONE, 1.9)
            if (f, i) in LATE:
                T.put(box(x, y, x + 1, y + 1), 'nd_window', 5.0)
                T.put(box(x, y, x + 1, y), 'nd_window', 4.2)


def lights(im, art, p):
    """The lamps that come on floor by floor."""
    P = PLAN[art]
    x0 = P['west'] + 6
    for f in range(1, FLOORS + 1):
        a = level(f, p)
        if a <= 0:
            continue
        y = P['base'] - 3 * f + 1
        for n, i in enumerate(LIT[f]):
            x = x0 + 1 + 3 * i
            hi = 7.6 - .7 * ((f + n) % 3)
            mix(im, box(x, y, x + 1, y + 1), colours('nd_window', np.where(YY == y, hi - .6, hi)), a)


WING = 14                                                                   # columns from the round end to the hall


def wing(T, art, p):
    """The low wing of the two chambers with its rounded end, and the tall glazed hall between it and the tower."""
    P = PLAN[art]
    b, w = P['base'], P['west']
    x0 = w - 8 - WING
    r = 7.0
    top = b - 6
    turn = np.clip((x0 + r - XX) / r, 0, 1)                                  # 1 at the outer edge of the round end
    crest = top + np.round(1.3 * turn ** 2)
    on = (XX >= x0) & (XX < w - 8) & (YY >= crest) & (YY <= b)
    T.put(on, STONE, whole(np.where(XX < x0 + r, 3.6 + 3.2 * np.clip((XX - x0) / r - 1, -1, 0) ** 2, 4.6), 2))
    T.put(on & (YY == crest), SNOW, 7.2)
    for x in (x0 + 1, x0 + 3, x0 + 6, x0 + 9, x0 + 12):
        T.put(box(x, top + 3, x, b - 1) & on, STONE, 1.8)
    # the hall
    T.put(box(w - 8, top - 2, w - 1, b), STONE, 4.4)
    T.put(box(w - 8, top - 2, w - 1, top - 2), SNOW, 7.0)
    T.put(box(w - 7, top, w - 2, b), STONE, 1.6)
    T.put(box(w - 5, top, w - 5, b), STONE, 3.6)
    T.put(box(w - 7, top, w - 7, b), STONE, 3.0)


def doorway(im, art, p):
    P = PLAN[art]
    b, w = P['base'], P['west']
    a = door(p)
    mix(im, box(w - 7, b - 6, w - 2, b - 5), colours('nd_window', np.array(4.6)), .30)
    mix(im, box(w - 4, b - 4, w - 2, b), colours('nd_window', np.array(4.4)), .40)
    mix(im, box(w - 4, b - 4, w - 2, b), colours('nd_window', np.array(8.0)), a)
    d = YY - b
    fan = np.clip(1.25 - np.abs(XX + .5 - (w - 2.5) + .1 * d) / np.maximum(1.6 + .7 * d, .1), 0, 1) * np.clip(1 - d / 8.0, 0, 1)
    mix(im, d > 0, colours('nd_lampsnow', np.array(6.6)), .75 * a * fan)


# ---- sky, lawn, trees, lamps

def sky(im, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY + 0.0) - .5 * np.clip((XX - 20) / 44.0, 0, 1) * np.clip((YY - P['base'] + 14) / 9.0, 0, 1)
    im[:] = colours('nd_bluedusk', whole(st, 4))
    mix(im, YY < P['base'], colours('nd_apricotdawn', np.array(7.6)), .6 * np.clip((YY - P['base'] + 6) / 5.0, 0, 1) * np.interp(XX, [0, 20, 63], [1, .9, .5]))
    for x, y, s in P['stars']:
        im[y, x] = colours('nd_bluedusk', np.array(s))


# the round the two ski: (column, rows below the horizon)
RING = [(17, 1.4), (12, 3.2), (6, 6.6), (3, 11), (6, 15.6), (14, 18), (24, 17.6), (34, 15), (44, 10.6), (52, 7), (59, 4), (66, 2.0)]


def ring_points(art):
    s = np.linspace(0, len(RING) - 1, 400)
    i = np.arange(len(RING))
    # a smooth line through the points
    pts = np.array(RING, float)
    out = []
    for t in s:
        k = min(int(t), len(RING) - 2)
        u = t - k
        a, b, c, d = pts[max(k - 1, 0)], pts[k], pts[k + 1], pts[min(k + 2, len(i) - 1)]
        out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out)


def lawn(im, art, p):
    P = PLAN[art]
    b = P['base']
    e = YY - b
    on = e > 0
    st = np.interp(e, [0, 3, 9, 20], [5.2, 4.7, 4.2, 3.7])
    crest = 8 + 2.2 * np.sin((XX + 6) / 13.0)                                # one long low swell with a lit side
    st = st + .8 * np.clip(1 - np.abs(e - crest) / 2.2, 0, 1) - .5 * np.clip(1 - np.abs(e - crest - 3.6) / 2.6, 0, 1)
    snow = colours(SNOW, whole(st, 4))
    im[on] = snow[on]
    for x, y in P['lamps']:                                                 # lamplight on the snow
        r = np.hypot((XX - x) / 2.5, YY - y - 1)
        mix(im, on, colours('nd_lampsnow', np.array(6.4)), .72 * np.clip(1.05 - r / 5.6, 0, 1) ** 1.2)
    # the tracks
    near = np.zeros((N, N))
    for x, d in ring_points(art):                                           # a pressed band, broader near us, its far edge cut into the snow
        near = np.maximum(near, 1.0 * (np.hypot((XX - x) / 1.4, YY - b - d) < .35 + .075 * d))
    band = tidy(near > 0)
    mix(im, band, colours(SNOW, np.array(3.2)), .75)
    mix(im, band & ~shifted(band, 0, 1), colours(SNOW, np.array(2.4)), .85)
    mix(im, ~band & shifted(band, 0, 1) & on, colours(SNOW, np.array(6.0)), .5)


# bare elms of the avenue, by hand
ELM = ['...t...t....',
       't..t.t.t..t.',
       '.t.tt..tt.t.',
       '.tt.t.tt.tt.',
       't.tt.tt.tt..',
       '.t.tttttt.t.',
       '..tt.tt..tt.',
       '...tttt.tt..',
       '....tttt....',
       '.....tt.....',
       '.....tt.....',
       '.....tt.....',
       '....ttt.....']
ELMLET = ['.t..t.', '.tt.t.', 't.ttt.', '.ttt.t', '..tt..', '..t...', '..t...']


def trees(T, art):
    P = PLAN[art]
    ink = dict(t=('nd_hillside', 2.2))
    T.sprite(ELM, P['tree'][0] - 4, P['tree'][1], ink)
    T.sprite(ELMLET, P['small'][0], P['small'][1], dict(t=('nd_hillside', 3.2)))


def lamp(im, art, x, foot):
    T = Tones()
    T.put(box(x, foot - 7, x, foot), 'nd_shutter_black', 2.4)
    T.put(box(x, foot - 9, x + 1, foot - 8), 'nd_window', 8.4)
    T.dot(x + 1, foot - 9, 'nd_window', 7.4)
    r = np.hypot(XX - x - .5, YY - foot + 8.5)
    mix(im, YY > 28, colours('nd_window', np.array(5.4)), .42 * np.clip(1 - r / 4.6, 0, 1))
    T.lay(im)


# ---- the two friends

LOOKS = {
    'A': dict(hat=('nd_paint_green', 6.6), band=('nd_cloth_plum', 5.0), bob=('nd_cloth_plum', 6.4), coat='nd_cloth_red', up=5.0, sleeve='nd_cloth_plum', sup=4.6, mit=('nd_paint_green', 7.0), legs=('nd_cloth_plum', 3.4),
              skin=3.2, hair=('nd_hair', 1.0), ski=('nd_paint_yellow', 5.2)),
    'B': dict(hat=('nd_pinkdusk', 6.6), band=('nd_cloth_teal', 4.0), bob=('nd_cloth_teal', 5.6), coat='nd_cloth_teal', up=4.6, sleeve='nd_cloth_yellow', sup=4.6, mit=('nd_pinkdusk', 6.6), legs=('nd_cloth_rust', 4.0),
              skin=7.0, hair=('nd_copper', 4.4), ski=('nd_paint_red', 5.6)),
}

HEADS = {
    'level': ['...PP...', '..HHHh..', '.HHHHHh.', '.HHHHHh.', '.BBBBBB.', '.rrsssl.', '.rrssel.', '.rssssln', '..Sssml.', '..Sss...'],
    'mid':   ['..PP....', '..HHHh..', '.HHHHHh.', '.HHHHHs.', '.BBBBsl.', '.rrssel.', '.rrsssln', '.rssssl.', '..Sssml.', '..Sss...'],
    'up':    ['.PP.....', '.HHHh...', 'HHHHHs..', 'HHHHssl.', 'BBBssel.', 'rrrsssln', '.rrsssl.', '.rssssm.', '..Ssss..', '..Sss...'],
}

BONE = 4.0                              # half an arm, shoulder to elbow and elbow to mitten, the same in every pose

# every pose as points from the foot: x to the right, up is negative; na, fa: the near and the far mitten; tw: how far the far shoulder is turned back
POSES = {
    'wait': dict(hip=(-1, -11), neck=(0, -18), head=(-3, -26), na=(3, -12), fa=(4, -12), nl=((0, -6), (-1, -2)), fl=((3, -6), (2, -2)), np=(7, -3), fp=None, ns=(-1, 0), fs=(1, 0)),
    'stamp': dict(hip=(-1, -11), neck=(0, -18), head=(-3, -26), na=(3, -13), fa=(5, -13), nl=((2, -8), (1, -4)), fl=((3, -6), (2, -2)), np=None, fp=None, ns=(0, -2), fs=(1, 0)),
    'slump': dict(hip=(-1, -11), neck=(1, -17), head=(-1, -25), na=(-1, -9), fa=(4, -9), nl=((0, -6), (-1, -2)), fl=((3, -6), (2, -2)), np=None, fp=None, ns=(-1, 0), fs=(1, 0)),
    'hail': dict(hip=(-1, -11), neck=(0, -18), head=(-3, -26), na=(-2, -9), fa=(7, -20), nl=((0, -6), (-1, -2)), fl=((3, -6), (2, -2)), np=None, fp=None, ns=(-1, 0), fs=(1, 0)),
    'push': dict(hip=(-1, -10), neck=(3, -16), head=(1, -24), na=(9, -13), fa=(-5, -11), tw=2, nl=((-3, -6), (-5, -2)), fl=((4, -6), (3, -2)), np=(5, -2), fp=(-13, -5), ns=(-5, 0), fs=(3, 0)),
}


def limb(on, pts, r):
    """Add a limb through its joints to the mask `on`: every pixel within r of the line."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        on |= np.hypot(XX - x0 - q * dx, YY - y0 - q * dy) <= r
    return on


def elbow(a, b):
    """The elbow of somebody who faces right: below an arm held forward, above one swung back. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def line(T, a, b, name, step):
    """A one-pixel line whose pixels touch."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(np.floor(a[0] + (b[0] - a[0]) * i / n + 0.5), np.floor(a[1] + (b[1] - a[1]) * i / n + 0.5), name, step)


def ink(who):
    L = LOOKS[who]
    k = L['skin']
    return dict(H=L['hat'], h=(L['hat'][0], L['hat'][1] - .9), B=L['band'], P=L['bob'], r=L['hair'], s=('nd_skin', k + .6), l=('nd_skin', k + 1.5), S=('nd_skin', k + .2), n=('nd_skin', k + 1.8), e=('nd_hair', 0.0), m=('nd_skin', k - .8),
                C=(L['coat'], L['up']), c=(L['coat'], L['up'] - 1.0), V=(L['sleeve'], L['sup']), v=(L['sleeve'], L['sup'] - 1.0), M=L['mit'], T=L['legs'], t=(L['legs'][0], L['legs'][1] - .8), K=('nd_shutter_black', 2.6))


def big(who, pose, look, x, foot):
    """A near figure on a layer of its own, looking right, put together from its joints; x: the column of the foot, foot: the row of the nearer ski."""
    S, L, Q = Tones(), LOOKS[who], POSES[pose]
    I = ink(who)
    at = lambda q: (x + q[0], foot + q[1])                                  # noqa: E731
    none = np.zeros((N, N), bool)
    sh = (Q['neck'][0], Q['neck'][1] + 2)

    def ski(s, side):
        push, up = s
        for i in range(-9, 13):
            lift = up * np.clip((3 - i) / 12.0, 0, 1) if up > 0 else -up
            S.dot(x + push + i, foot + side - np.round(lift) - (i >= 11) - (i >= 12), L['ski'][0], L['ski'][1] - (.8 if side else 0))

    def leg(joints, side):
        s = L['legs'][1] + (.6 if side == 0 else -.2)
        k, a = (at((q[0], q[1] + side)) for q in joints)
        S.put(limb(none.copy(), [at((Q['hip'][0] + (side < 0), Q['hip'][1])), k], 1.5), L['legs'][0], s)
        S.put(limb(none.copy(), [k, a], 1.1), L['legs'][0], s)
        S.put(box(a[0] - 1, a[1], a[0] + 2, a[1] + 1), 'nd_shutter_black', 3.0 if side == 0 else 2.4)

    def arm(hand, tip, side):
        s = (sh[0] + (1 - Q.get('tw', 0) if side else -1), sh[1])
        e, s, h = at(elbow(s, hand)), at(s), at(hand)
        way = np.hypot(h[0] - e[0], h[1] - e[1])
        wrist = (h[0] - (h[0] - e[0]) / way, h[1] - (h[1] - e[1]) / way)
        if tip:
            line(S, h, at(tip), 'nd_steel', 5.6)
        S.put(limb(none.copy(), [s, e, wrist], 1.2), L['sleeve'], L['sup'] + (.7 if not side else -.7))
        S.put(box(h[0], h[1] - 1, h[0] + 1, h[1]), L['mit'][0], L['mit'][1] - (.8 if side else 0))
        thumb = (h[0] + 2, h[1] - 1) if h[1] > e[1] + 2 else (h[0], h[1] - 2)
        S.dot(*thumb, L['mit'][0], L['mit'][1] - (.8 if side else 0))

    ski(Q['fs'], -2)
    arm(Q['fa'], Q['fp'], 1)
    leg(Q['fl'], -2)
    ski(Q['ns'], 0)
    leg(Q['nl'], 0)
    hip, neck = at(Q['hip']), at(Q['neck'])
    body = limb(none.copy(), [hip, (neck[0], neck[1] + 3)], 2.9)
    S.put(body, L['coat'], L['up'])
    S.put(body & ~shifted(body, 1, 0), L['coat'], L['up'] - .9)
    S.put(body & ~shifted(body, -1, 1) & (XX > hip[0]), L['coat'], L['up'] + .9)
    hx, hy = at(Q['head'])
    S.put(box(hx + 2, hy + 9, hx + 5, hy + 10), L['coat'], L['up'] + .7)    # the collar
    arm(Q['na'], Q['np'], 0)
    S.sprite(HEADS[look], hx, hy + 8, I)
    return S


# the same people farther off, by hand: 17, 11, 7 and 4 rows high, looking right
FAR = {
    'glide17': ['...PP......', '..HHHH.....', '..HHHHH....', '..BBBBB....', '..rssel....', '..rssssn...', '..Ssssm....', '..cCCC.....', '.cVVCCC....', '.cVVVVVM...', '.cCCCC.....', '..CCCC.....', '..TTTT.....', '..TTTTT....', '.TT..tt....', 'TT...tt....', 'KK...KK....'],
    'stand17': ['...PP......', '..HHHH.....', '..HHHHH....', '..BBBBB....', '..rssel....', '..rssssn...', '..Ssssm....', '..cCCC.....', '.cVCCCV....', '.cVCCCV....', '.cVCCCV....', '.cMCCCM....', '..TTTT.....', '..TTtt.....', '..TTtt.....', '..TTtt.....', '..KKKK.....'],
    'hail17': ['...PP......', '..HHHH.....', '..HHHHH...M', '..BBBBB..VV', '..rssel..V.', '..rssssnVV.', '..SsssmVV..', '..cCCCVV...', '.cVCCCV....', '.cVCCC.....', '.cVCCC.....', '.cMCCC.....', '..TTTT.....', '..TTTtt....', '..TT.tt....', '.TT..tt....', '.KK..KK....'],
    'reach17': ['...PP......', '..HHHH.....', '..HHHHH....', '..BBBBB....', '..rssel....', '..rssssn...', '..Ssssm....', '..cCCC.....', '.cCVCCC....', '.cCVVVVM...', '.cCCCC.....', '..CCCC.....', '..TTTT.....', '..TTtt.....', '..TTtt.....', '..TTtt.....', '..KKKK.....'],
    'glide11': ['..HH...', '..HHH..', '..BBB..', '..rsn..', '..CCC..', '.cVVVM.', '.cCCC..', '..TTT..', '..Ttt..', '.T..t..', '.K..K..'],
    'walk11': ['..HH...', '..HHH..', '..BBB..', '..rsn..', '..VCV..', '.cVCV..', '.cVCV..', '..MTM..', '..Ttt..', '..T.t..', '.K..K..'],
    'back11': ['..HH...', '..HHH..', '..BBB..', '..rrr..', '..CCC..', '.VCCCV.', '.VCCCV.', '.MTTTM.', '..T.t..', '..T.t..', '..K.K..'],
    'glide7': ['.HH..', '.rs..', '.CC..', 'cVVM.', '.TT..', '.T.t.', 'K..K.'],
    'walk7': ['.HH..', '.rs..', '.CC..', '.VVM.', '.TT..', '.Tt..', '.K.K.'],
    'back7': ['.HH..', '.rr..', 'VCCV.', 'MCCM.', '.TT..', '.Tt..', '.KK..'],
    'far4': ['H.', 'CC', 'CC', 'Tt'],
}


def small(who, kind, x, foot, flip=False, skis=0):
    """A figure farther off; x: the column of its middle; skis: how long they are, 0 for none."""
    S = Tones()
    rows = FAR[kind]
    if skis:
        d = -1 if flip else 1
        for i in range(-skis // 2, skis // 2 + 1):
            S.dot(x + d * (i + 1), foot + (skis > 5) - (i == skis // 2), LOOKS[who]['ski'][0], LOOKS[who]['ski'][1])
    S.sprite(rows, x - len(rows[0]) // 2 + (0 if len(rows[0]) > 5 else 0), foot, ink(who), flip=flip)
    return S


def planted(T, art):
    """The spare skis, stuck in the snow: side by side, two columns of snow between them, one a little deeper than the other."""
    x, f = PLAN[art]['stand']
    for dx, high in ((0, 11), (3, 9)):
        for j in range(high):
            T.dot(x + dx, f - (dx > 0) - j, 'nd_paint_red', 5.6 if j < high - 2 else 6.6)
        T.dot(x + dx + 1, f - (dx > 0) - high, 'nd_paint_red', 6.6)
        T.put(box(x + dx - 1, f - (dx > 0) + 1, x + dx, f - (dx > 0) + 1), SNOW, 5.4)
        T.dot(x + dx + 1, f - (dx > 0) - 5, 'nd_shutter_black', 3.0)        # the binding


# ---- who is where: pose -> what to draw. ('big', pose, look) or a far sprite with (column, rows below the horizon, flip, skis)
A_AT = {0: ('wait', 'up'), 1: ('stamp', 'up'), 2: ('wait', 'up'), 3: ('wait', 'mid'), 4: ('wait', 'mid'), 5: ('wait', 'mid'), 6: ('slump', 'up'), 7: ('slump', 'mid'), 8: ('wait', 'mid'), 9: ('stamp', 'level'), 10: ('wait', 'level'),
        11: ('wait', 'level'), 12: ('hail', 'level'), 13: ('hail', 'level'), 14: ('wait', 'level'), 15: ('push', 'level'), 25: ('wait', 'level'), 26: ('wait', 'level'), 27: ('hail', 'level'), 28: ('hail', 'level'), 29: ('wait', 'level'), 30: ('wait', 'mid'), 31: ('wait', 'up')}
A_FAR = {16: ('glide17', 37, 13, 0, 13), 17: ('glide11', 45, 9, 0, 9), 18: ('glide7', 54, 5.4, 0, 6), 19: ('far4', 61, 3, 0, 4), 22: ('far4', 17, 2, 0, 4), 23: ('glide7', 9, 5.4, 0, 6), 24: ('glide17', 7, 13.4, 0, 13)}
B_FAR = {11: ('far4', -2, 1, 1, 0), 12: ('walk7', -1, 4, 1, 0), 13: ('walk11', 1, 8, 1, 0), 14: ('reach17', 7, 12, 1, 0), 15: ('glide17', 10, 11.4, 0, 13), 16: ('glide11', 51, 8.4, 0, 9), 17: ('glide7', 56, 4.6, 0, 6), 18: ('far4', 62, 2.6, 0, 4),
         21: ('far4', 17, 2, 0, 4), 22: ('glide7', 9, 5.4, 0, 6), 23: ('glide11', 20, 9.4, 0, 9), 24: ('glide17', 38, 12.4, 0, 13), 25: ('reach17', 7, 12, 1, 0), 26: ('back11', 9, 7.6, 0, 0), 27: ('back7', 0, 3.4, 0, 0), 28: ('far4', -2, 1, 0, 0)}


def place_b(art, p):
    if p not in B_FAR:
        return None
    kind, x, d, flip, skis = B_FAR[p]
    P = PLAN[art]
    if p in (11, 12, 13, 27, 28):
        x = P['west'] + x
    elif p in (14, 15, 25, 26):
        x = P['stand'][0] + x
    return small('B', kind, x, int(round(P['base'] + d)), bool(flip), skis)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    lawn(im, art, p)
    T = Tones()
    trees(T, art)
    wing(T, art, p)
    tower(T, art, p)
    T.lay(im)
    lights(im, art, p)
    doorway(im, art, p)
    B = place_b(art, p)
    if B and p in (11, 12, 27, 28):
        B.lay(im)
    for x, y in P['lamps']:
        lamp(im, art, x, y)
    if p in A_FAR and p in (22, 23, 24):
        k, x, d, fl, s = A_FAR[p]
        small('A', k, x, int(round(P['base'] + d)), bool(fl), s).lay(im)
    if not 15 <= p <= 24:
        S = Tones()
        planted(S, art)
        S.lay(im)
    if B and p not in (11, 12, 27, 28):
        B.lay(im)
    if p in A_FAR and p < 22:
        k, x, d, fl, s = A_FAR[p]
        small('A', k, x, int(round(P['base'] + d)), bool(fl), s).lay(im)
    if p in A_AT:
        pose, look = A_AT[p]
        big('A', pose, look, P['wait'][0] + (pose == 'push'), P['wait'][1]).lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1480 2480 5080 1680 2780 5580 1880 2A80 5A80 1A80 2E80 5E80 1C80 3180 6380 1C80 8480 9080 1E80 3480 6880 1E80 9280 9880 1F80 1780 2880 2080 2280 3280 2280 3980 6D80 2580 2880 3780 2680 3E80 7280 2980 4280 7880 2A80 9E80 A080 2D80 4780 7D80 3180 4C80 8280 3480 3580 5A80 3480 5080 8880 3880 5580 8D80 3C80 5A80 9280 3F80 4580 6A80 4280 6080 9680 4380 4280 6580 4480 B880 AE80 4880 4E80 7380 4880 6580 9A80 4980 4A80 6880 4C80 5F80 8780 4D80 5FAB 8880 4EAB 6080 8780 4F80 6A80 9F80 5080 5680 7C80 5580 7080 A380 5680 6480 8680 5880 9480 5D80 5980 5A80 7880 5A80 3280 7480 5B80 7680 A780 5D63 6E63 9663 5E80 7080 9780 6096 7255 9955 6270 717A 9685 6280 7380 9A80 6280 7B80 AC80 62DB 5EDB 7580 6480 6180 76FB 6480 9E80 6280 64FD 74FD 9BFD 6580 3980 7D80 6580 6380 7980 6580 6580 7B80 6580 7680 9E80 6780 6B80 8E80 678A 748A 9775 6880 8080 B080 6A80 7B80 A280 6B80 6280 7180 6D80 7980 9A80 6E80 7780 94FF 6E80 8680 B480 6F80 6E80 8980 707F 8080 A681 7080 4080 8680 7105 7802 91FA 7180 5C80 6280 7180 7E80 9F80 7280 7680 9780 7480 6680 6E80 7480 7C80 9780 7580 3E80 3380 7580 8480 A980 767C 8C7E B77E 7680 7080 8580 7680 A980 6C80 7780 8282 A280 7880 5D80 5D80 7880 8780 9380 7980 8080 9B80 7A80 8880 AC80 7C80 4880 9080 7C80 7F80 9480 7C80 8683 A581 7E7E 927F BA7F 7E80 6B80 6B80 7E80 8080 A080 7E80 8B80 AE80 7E85 847D 9E70 8080 7980 8C80 8080 8D80 B080 8181 8A8B A97F 8280 70FF 6E00 8280 8C80 AC80 8281 8881 A27C 8380 8F80 B280 8484 7606 740E 8580 8780 9B80 8680 7A80 7980 8680 8F80 AC80 8680 9280 B480 8680 9980 BD80 8780 B480 7780 8782 8C82 A580 8880 5680 9A80 8880 8680 9580 897C 8A81 9E81 8980 3D80 3280 8980 9480 B580 8A80 8A80 A680 8BB2 9380 AF80 8C80 9086 A881 8C80 9683 B77C 8C9E 8975 974D 8E72 8E82 A184 8E80 9880 B980 8E80 9F80 C080 8F80 7480 7000 8F80 7880 7A80 8F80 8B80 A080 9068 8C8D 9A8F 9180 7480 6480 9180 9490 AB8C 9270 9282 A39D 9380 5480 3980 946D 9080 9D94 9480 6380 A380 9580 8C80 9A80 9650 8F61 969B 965B A55B C35B 9681 9581 AC7F 9734 95A5 A6CB 985E 938A 9FAB 9880 9E80 B080 9980 7B80 6680 9A3F 9282 99C4 9A80 8C91 9365 9AF0 90A5 9535 9B80 9780 A380 9D2A 9C2A A8D5 9DC1 919C 9363 9E36 9583 9BCD 9E80 AC7F C680 9E9E 93B6 97BD 9F83 8D84 8D80 A080 7080 AC80 A1AF 94A1 9570 A203 96BB 9980 A24A 989A 9E65 A280 5E80 3C80 A280 8280 6880 A280 A080 B280 A280 A780 BA80 A486 9398 8F9E A4C2 96B7 9709 A580 9D80 A780 A779 959B 919E A880 4E80 3280 AA2B 98B8 93EC AA60 9583 8BE1 ACA3 9F85 A04D AD33 9826 8E94 AD80 8180 5980 AE80 AE80 C680 AE87 AA8F B880 AF22 9709 89D8 AF80 6C80 4680 B019 9BB3 9219 B080 5880 2E80 B080 B280 C080 B19B 979B 879B B380 9180 6C80 B447 99B2 8979 B480 3080 3680 B480 8BFE 607D B480 AD80 B480 B480 B280 C880 B780 B080 C080 B811 9611 6C11 B880 8C80 BE80 B891 9986 8476 B953 9DA3 8C4B B980 AE80 B780 BB80 9F80 7680 BB80 A780 9B80 BC80 7980 4F80 BC80 B780 BD80 BCC9 9E6D 87B6 BE80 6C80 3680 BF80 AB80 A780 BF87 9B87 8085 C080 B680 B880 C407 738F 3907 C480 B280 AA80 C480 BC80 BE80 C580 9E80 7C80 C5A4 B68B B370 C680 B080 A280 CA80 4380 3C80 CA80 7A80 3A80 CC80 A780 7280 CE80 8080 3E80 D080 BC80 B280 D080 CB80 C780 D280 4980 3C80 D280 BAFF AC80 D580 4C80 3F80 D580 AF80 7480 D680 8980 3F80 D680 9480 6280 D77B BA7D A87C D880 9280 A280 D880 D080 C680 DA07 8E8F 428F DB7F BD7E A77E DE80 94F4 4568 DE80 A480 3380 E080 5680 4280 E080 9980 4980 E080 A980 3980 E180 D480 C480 E1B3 BE19 A2B3 E480 6380 4A80 E480 9A80 4480 E483 BC7E 9D7B E680 9E80 4880 E680 AC80 7E80 E680 BE80 7880 E780 AF80 3A80 EA80 A880 5480 EE80 B880 8C80 F080 AB80 4D80 F080 AD80 5080 F580 BB80 6080 F680 BD80 6380 F880 CD80 A880 FA80 D680 B680 FB79 CB6D 736D FF80 D480 7E80 FF80 DC80 9380'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tower on the prairie')


if __name__ == '__main__':
    skies = {'blue dusk': [(y, pk.shade('nd_bluedusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
