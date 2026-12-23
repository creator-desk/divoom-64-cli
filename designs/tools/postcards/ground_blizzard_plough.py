"""ground-blizzard-plough: snow streams low over a dead straight prairie road at blue dusk, a snowplough comes and goes with its amber lamp, and a white jackrabbit crosses behind it, twice; North Dakota, the third design, for 12 January 2028, on a 64x64 LED panel.

The picture. A flat white plain under a clear dusk sky with the first stars, a last straw-yellow strip along one level horizon. The road runs to a point near the left edge, so we see it at a slant. Thin winding threads of snow flow over it from right to left, knee-high; the edge of the road, dry grass and fence posts show through and above them.
Far off stands one farm with one lit window and two bare trees. A white jackrabbit sits in the lee of the nearest post, and mostly its ears show.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The plough comes towards us and throws a plume to the lee side, right over the jackrabbit, which ducks and is snowed under. Two ear tips come out, then the rest. Behind the plough the road is black and the air is still for a moment. It hops to the edge, looks one way, looks the other, and crosses to a clump of dry grass.
The plough comes back on the other side of the road, and the jackrabbit sits tight. When the tail lamps are far away it looks round and hops home over the clean road. The stream fills its prints and whitens the road again, as if nobody had been there.

How the loop closes. The plough leaves at the right and comes back from there; it goes home to the farm, where the lit window goes dark and comes on again as it arrives, turns round far off and sets out once more. The jackrabbit crosses over after the first pass and back after the second, both times behind the plough and never in front of it. The streaming snow moves by whole repeats of its pattern.

The lamp makes six turns in a loop, 0.63 a second, as a soft glow on snow and cab. One of the two headlamps is caked with snow.

The face. The horizon lies on row 35 instead of 27; the clock and date stand on plain dusk sky with the light text pair, and nothing changes at x 10-54 above row 28. The art has more sky and more stars.

Facts, from written sources. The National Weather Service calls it a ground blizzard when wind lifts snow that lies on the ground, which needs no snowfall. North Dakota Game and Fish says the state's two hares, the white-tailed jackrabbit among them, turn white in winter. Such a jackrabbit is 56 to 65 cm long, its ears about 11 cm with black tips (Wikipedia); Minnesota's wildlife department gives about two feet. It feeds at dusk and by night.
Makers' lists and state tenders give reversible truck blades of 11 and 12 feet, 3.35 and 3.66 m.

Sizes. One camera in metres (`PLAN`, `ground`, `Truck`). Road 4.8 m wide, truck 9 m long, 2.4 wide, 3 high with its lamp, blade 3.5 wide: in frame 0 about 19 rows high with a blade 23 columns wide, 26 rows at the largest at which it is whole. The road is about 33 columns wide where the jackrabbit crosses. Posts 1.25 m.

Where it departs from them. The jackrabbit is 11 rows high with its ears, about twice its true size at the post and four times on the far side, or it would be three pixels. A real ground blizzard at 35 miles an hour is thicker, higher and far faster; this is its low, thin kind. No air falls still behind a plough for as long as this. The plough is an invented one, of no make and without marks.

New here: `Truck` with `face`, `side` and `wheel` (boxes in metres seen through the camera of the road, also when half of it has gone past us), `veil` (threads of snow that never close into rings), `stream` (snow in front of what stands in it), `swept`, `plume`, `lamps`, `HARE`, `FARM`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ground-blizzard-plough'
FRAMES, SPEED = 48, 200
META = {"title": "Ground Blizzard", "category": "nature",
        "description": "Blue dusk on the prairie, and the snow streams low over a dead straight road: a snowplough comes through with its amber lamp turning, and a white jackrabbit waits for it to pass. "
                       "#snowplow #jackrabbit #pixelart"}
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

# One camera in metres. at, hor: the point the road runs to; eye: the eye's height; off: how far to the right of the eye the road's middle lies.
# u below is the scale at a distance: pixels to the metre there. The ground at scale u lies on row hor + eye * u.
PLAN = {
    True: dict(at=7.0, hor=27, eye=3.3, off=5.5, sky=[(0, 1.0), (9, 2.2), (17, 3.8), (21, 5.4), (24, 8.0), (26, 10)], farm=(12, 27), post=(13, 60), wait=(9, 60), far=(55, 44),
               stars=[(5, 3, 8.0), (17, 7, 6.6), (30, 2, 7.0), (39, 10, 8.6), (52, 5, 6.8), (60, 12, 7.0), (24, 13, 6.2)]),
    False: dict(at=7.0, hor=35, eye=2.8, off=5.4, sky=[(0, .9), (12, 2.0), (24, 3.5), (28, 5.0), (31, 7.4), (34, 10)], farm=(12, 35), post=(13, 62), wait=(9, 62), far=(55, 49),
                stars=[(4, 6, 8.0), (60, 3, 7.0), (58, 14, 6.6)]),
}
FOC = 70.0
HALF = 2.4                                                                  # half the road's width, metres
SNOW = 'nd_snowshade'


def ground(art):
    """For every pixel: is it ground, its scale, its distance and how far right of the road's middle it lies."""
    P = PLAN[art]
    u = (YY + .5 - P['hor']) / P['eye']
    on = u > 0
    u = np.where(on, u, .01)
    return on, u, FOC / u, (XX + .5 - P['at']) / u - P['off']


def mix(im, on, colour, a):
    a = (np.broadcast_to(a, (N, N)) * on)[..., None]
    a = np.round(a * 16) / 16
    im[:] = im * (1 - a) + np.broadcast_to(colour, (N, N, 3)) * a


# ---- the plough's way: metres from the eye to its near end, pose by pose (below 0: that end has gone past us); it comes towards us, leaves at the right, comes back and goes home

COME = {26: 140, 27: 92, 28: 55, 29: 33, 30: 21, 31: 14.6, 0: 10.7, 1: 9.15, 2: 7.9, 3: 6.7, 4: 5.5, 5: 4.1, 6: 2.5, 7: .8, 8: -1.0, 9: -2.8}
GO = {16: -2.0, 17: -.4, 18: 1.5, 19: 3.8, 20: 7.2, 21: 11.7, 22: 19, 23: 30, 24: 50, 25: 85}
LONG = 9.0                                                                  # from its tail to its blade
LANE = {True: -.6, False: .4}                                               # it keeps to its own right


def swept(d, p):
    """How many poses ago the blade passed each distance, coming and going."""
    c = sorted((v, (q - 26) % BEATS + 26.0) for q, v in COME.items())
    g = sorted((v + LONG, float(q)) for q, v in GO.items())
    t, t2 = (np.interp(d, [v for v, _ in w], [q for _, q in w]) for w in (c, g))
    return (p - t) % BEATS, (p - t2) % BEATS


# ---- the snow that streams

def veil(art, p):
    """How thick the streaming snow is at each pixel of the ground, 0 to 1: long thin threads that wind a little, all running to the left, the near ones faster; they move by their own length once a loop."""
    P = PLAN[art]
    e = np.clip(YY + .5 - P['hor'], 0, 99)
    per = 4
    a = (XX - P['at']) / (13.0 + 1.0 * e) + per * p / BEATS
    b = np.log1p(.055 * e) / .055 / 2.9
    b = b + 1.7 * (pvn(a, b / 4.0, per, 41) - .5) + .5 * (pvn(a * 2, b / 2.0, per * 2, 45) - .5)
    i = np.floor(b)
    f = np.abs(b - i - .5)
    body = ease((pvn(a + .37 * i, i * 1.0, per, 43) - .26) / .42)              # each thread swells and thins out along its length
    thread = np.clip((.09 + .13 * body - f) / .11, 0, 1) * body ** .6
    haze = .22 * ease((pvn(a / 2, b / 3.0, per / 2, 47) - .4) / .4)
    return np.clip(thread + haze, 0, 1) * np.clip(e / 5.0, 0, 1)


def calm_at(art, p):
    """1 where the air is still behind the plough, 0 elsewhere."""
    on, u, d, X = ground(art)
    a, b = swept(d, p)
    c = np.maximum(np.interp(a, [0, .5, 4, 9], [0, 1, 1, 0]), np.interp(b, [0, .5, 4, 9], [0, 1, 1, 0]))
    return c * np.interp(np.abs(X), [HALF, HALF + 2.0], [1, 0])


def land(im, art, p):
    on, u, d, X = ground(art)
    e = YY - PLAN[art]['hor']
    st = np.interp(e, [0, 2, 6, 14, 40], [5.2, 4.4, 3.7, 3.2, 2.7])
    st = st + 1.1 * (vn(XX / 22.0 + .3 * YY / 9, YY / 5.0, 1.0, 21) - .5)       # long drifts lying with the wind
    snow = colours(SNOW, whole(st, 4))
    im[on] = snow[on]
    # the road
    edge = .22 * (vn(X * 0 + np.log(d) * 9, 0 * d, 1.0, 5) - .5)
    road = on & (np.abs(X + edge) < HALF)
    a, b = swept(d, p)
    back = lambda t: np.interp(t, [0, 3, 13, 20], [0, .06, .62, .74])          # noqa: E731
    cover = np.full((N, N), .74)
    cover = np.where(np.abs(X - LANE[True]) < 1.8, np.minimum(cover, back(a)), cover)
    cover = np.where(np.abs(X - LANE[False]) < 1.8, np.minimum(cover, back(b)), cover)
    black = colours('nd_asphalt', whole(np.interp(e, [0, 5, 30], [3.4, 2.9, 2.5]), 2))
    mix(im, road, black, (1 - cover) * .95)
    # low banks the blade has left along both sides
    for s, k in ((-1, 1.0), (1, .7)):
        lump = vn(np.log(d) * 16 + s, X * 0, 1.0, 9)
        m = on & (np.abs(X - s * (HALF + .30 + .25 * (lump - .5))) < .12 + .30 * lump) & (u > 1.2)
        mix(im, m, colours(SNOW, whole(st + (.5 + 1.3 * lump) * k, 2)), .9)
    return on, u, d, X


def lay_veil(im, art, p):
    on, u, d, X = ground(art)
    v = veil(art, p) * (1 - .92 * calm_at(art, p))
    mix(im, on, colours(SNOW, 6.8), .60 * v)


# ---- the plough

def truck_at(p):
    if p in COME:
        return True, COME[p]
    if p in GO:
        return False, GO[p]
    return None


class Truck:
    """A plough put together from boxes in metres, seen through the same camera as the road. z runs from its near end away from us."""

    def __init__(self, art, come, d):
        self.P, self.come, self.d, self.u = PLAN[art], come, d, FOC / max(d, 1.6)
        self.lane = LANE[come]
        self.T = Tones()

    def at(self, x, y, z):
        k = FOC / max(self.d + z, .8)
        return self.P['at'] + (self.P['off'] + self.lane + x) * k, self.P['hor'] + (self.P['eye'] - y) * k

    def face(self, x0, x1, y0, y1, z, name, st):
        """A wall that looks at us."""
        if self.d + z < 1.2:
            return
        a, b = self.at(x0, y1, z), self.at(x1, y0, z)
        self.T.put(box(round(a[0]), round(a[1]), round(b[0]) - 1, round(b[1]) - 1), name, st)

    def side(self, x, z0, z1, y0, y1, name, st):
        """A wall along its length, on the side turned to us."""
        z0 = max(z0, 1.2 - self.d)
        if z1 <= z0:
            return
        self.T.put(poly([self.at(x, y1, z0), self.at(x, y1, z1), self.at(x, y0, z1), self.at(x, y0, z0)]), name, st)

    def wheel(self, x, z, r):
        if self.d + z < 1.2:
            return
        c, k = self.at(x, r, z), FOC / (self.d + z)
        self.T.put(((XX + .5 - c[0]) / (r * k * .62)) ** 2 + ((YY + .5 - c[1]) / (r * k)) ** 2 < 1, 'nd_asphalt', 1.8)


CAB, BOXES, BLADE = 'nd_paint_cream', 'nd_slateroof', 'nd_cloth_rust'


def draw_truck(art, come, d):
    q = Truck(art, come, d)
    T, u = q.T, q.u
    dim = float(np.interp(d, [4, 11] if come else [7, 13], [1, 0]))                                # close to us it is one dark shape against the snow
    one = 1 / u                                                             # metres in a pixel
    if come:
        for z in (5.0, 6.6):
            q.wheel(-1.2, z, .52)
        q.side(-1.2, 4.0, 8.6, 1.0, 2.6, BOXES, 3.8)
        q.side(-1.2, 4.0, 8.6, 2.6, 2.75, SNOW, 5.4)
        q.side(-1.2, 4.0, 8.6, .72, 1.0, 'nd_asphalt', 1.0)
        q.face(-1.2, 1.2, 1.0, 2.7, 4.0, BOXES, 4.8)
        q.side(-1.15, 2.4, 3.9, .7, 2.85, CAB, 2.4 - .7 * dim)
        q.side(-1.15, 2.7, 3.5, 1.75, 2.45, 'nd_glass', 1.6 + 1.6 * dim)
        q.face(-1.15, 1.15, 1.7, 2.85, 2.4, CAB, 4.2 - 2.0 * dim)
        q.face(-1.0, 1.0, 1.9, 2.85 - max(one, .28), 2.4, 'nd_glass', 1.6 + 1.6 * dim)
        if u > 4:                                                           # the last light lies aslant on the glass
            a, b = q.at(.25, 2.6, 2.4), q.at(.0, 1.9, 2.4)
            T.lift(poly([(a[0], a[1]), (a[0] + .4 * u, a[1]), (b[0] + .2 * u, b[1]), (b[0] - .2 * u, b[1])]) & T.isa('nd_glass'), 1.4)
        q.side(-1.0, .9, 2.4, .7, 1.75, CAB, 2.2 - .5 * dim)
        T.put(poly([q.at(-1.0, 1.75, .9), q.at(-1.0, 1.8, 2.4), q.at(1.0, 1.8, 2.4), q.at(1.0, 1.75, .9)]), CAB, 5.4 - 2.8 * dim)      # the bonnet from above
        q.face(-1.0, 1.0, .8, 1.75, .9, CAB, 3.4 - 1.6 * dim)
        q.face(-1.0, 1.0, 1.75 - one, 1.75, .9, CAB, 5.2 - 3.0 * dim)                   # the lit edge of the bonnet
        q.wheel(-1.12, 1.7, .5)
        T.put(poly([q.at(-1.8, .04, .5), q.at(-1.8, 1.12, .4), q.at(1.7, .86, -.2), q.at(1.7, .04, 0)]), BLADE, 4.6)
        if u > 3:
            T.put(poly([q.at(-1.8, .80, .5), q.at(-1.8, 1.12, .4), q.at(1.7, .86, -.2), q.at(1.7, .60, 0)]), BLADE, 3.0)      # it curls over at the top
            m = poly([q.at(-1.8, .04, .5), q.at(-1.8, .26, .4), q.at(1.7, .24, -.2), q.at(1.7, .04, 0)])
            T.put(m & (T.name == T.index(BLADE)), 'nd_steel', 5.0)          # the worn edge
    else:
        T.put(poly([q.at(-1.9, .06, 8.6), q.at(-1.9, 1.1, 8.8), q.at(-1.0, 1.0, 9), q.at(-1.0, .06, 8.8)]), BLADE, 3.2)
        if u > 2:
            T.put(poly([q.at(-1.9, .06, 8.6), q.at(-1.9, 1.1, 8.8), q.at(-1.55, 1.1, 8.8), q.at(-1.6, .06, 8.6)]), BLADE, 4.4)
            T.put(poly([q.at(-1.9, .06, 8.6), q.at(-1.9, .24, 8.6), q.at(-1.0, .22, 8.8), q.at(-1.0, .06, 8.8)]), 'nd_steel', 4.4)
        q.side(-1.0, 6.6, 8.2, .7, 1.75, CAB, 2.2 - .5 * dim)
        q.side(-1.15, 4.8, 6.6, .7, 2.85, CAB, 2.6 - .8 * dim)
        q.side(-1.15, 5.3, 6.2, 1.75, 2.5, 'nd_glass', 1.6 + 1.6 * dim)
        q.face(-1.15, 1.15, 1.7, 2.85, 4.8, CAB, 3.4 - 1.2 * dim)
        q.wheel(-1.12, 7.4, .5)
        for z in (1.2, 2.8):
            q.wheel(-1.2, z, .52)
        q.side(-1.2, 0, 4.9, 1.0, 2.5, BOXES, 3.6)
        q.side(-1.2, 0, 4.9, 2.5, 2.65, SNOW, 5.2)
        q.face(-1.2, 1.2, 1.0, 2.65, 0, BOXES, 4.2)
        q.face(-1.2, 1.2, 2.65 - one, 2.65, 0, SNOW, 5.2)
        if u > 3:
            q.face(-.95, .95, 1.25, 2.25, 0, BOXES, 3.2)                    # the tailgate's panel
            q.face(-.4, .4, .5, 1.2, -.3, 'nd_asphalt', 2.2)                # the spreader
        q.face(-1.2, 1.2, .62, 1.0, 0, 'nd_asphalt', 1.2)
        q.face(-1.15, -.6, .05, .62, 0, 'nd_asphalt', .4)
        q.face(.6, 1.15, .05, .62, 0, 'nd_asphalt', .4)
        for x, w in ((-1.05, .34), (.85, .2)):
            a = q.at(x, .9, 0)
            T.put(box(round(a[0]), round(a[1]), round(a[0] + w * u) - (u > 3), round(a[1])), 'nd_paint_red', 5.6)
    return q


def lamp_place(q):
    return q.at(-.5, 3.0, 2.7 if q.come else 5.2)


def lamps(im, art, q, p):
    """Its lamps and what they light: an amber one that turns, two white ones, one of them caked with snow."""
    on, u, d, X = ground(art)
    turn = 2 * np.pi * TURNS * p / BEATS
    lx, ly = lamp_place(q)
    # on the snow: an oval round it, stronger where the lamp looks
    zl = q.d + (2.7 if q.come else 5.2)
    dx, dz = X - q.lane, (d - zl) * .55
    r = np.hypot(dx, dz)
    way = .5 + .5 * np.cos(np.arctan2(dz, dx) - turn)
    amber = colours('nd_amberlamp', np.array(4.6))
    mix(im, on, amber, (.16 + .26 * way) * ease(1.15 - r / 6.5) * min(1, q.u / 2.0))
    if q.come:                                                              # white light on the road ahead
        a = ease(1.2 - np.abs(X - q.lane) / 2.3) * np.interp(q.d - d, [-.5, .3, 5, 11], [0, .40, .22, 0])
        mix(im, on, colours('nd_headlight', np.array(6.4)), a * min(1, q.u / 1.5))


def lamp_dots(im, art, q, p):
    if q.d + (2.7 if q.come else 5.2) < 1.6:
        return
    lx, ly = lamp_place(q)
    glow = .5 + .5 * np.cos(2 * np.pi * TURNS * p / BEATS + (np.pi / 2 if q.come else -np.pi / 2))
    x, y = int(np.floor(lx)), int(np.floor(ly))
    still = np.ones((N, N), bool) if art else ~(box(9, 0, 55, 28))
    r = np.hypot((XX - x - (.5 if q.u > 3 else 0)), YY - y) / (1.6 + .75 * min(q.u, 7))
    mix(im, still, colours('nd_amberlamp', np.array(5.6)), (.34 + .30 * glow) * np.clip(1.1 - r, 0, 1) ** 1.4)
    T = Tones()
    w = 2 if q.u > 3 else 1
    T.put(box(x, y - (q.u > 5), x + w - 1, y) & still, 'nd_amberlamp', 7.4 + 1.6 * glow)
    if q.come:
        k = q.u
        a, b = q.at(-.92, 1.45, .8), q.at(.74, 1.36, .8)
        if k > 3:
            T.put(box(round(a[0]), round(a[1]), round(a[0] + .36 * k) - 1, round(a[1] + .34 * k) - 1), 'nd_headlight', float(np.interp(q.d, [5, 10], [7.0, 9.4])))
            T.dot(b[0], b[1], 'nd_headlight', 5.0)
        elif k > 1:
            T.dot(a[0], a[1], 'nd_headlight', 9.0)
        else:
            T.dot(a[0], a[1], 'nd_headlight', 7.6)
    T.lay(im)


TURNS = 6                                                                   # turns of the amber lamp in a loop: 0.63 a second


def plume(im, art, q, p):
    """The snow the blade throws to the side away from the wind: up, over and down in torn folds, blue below, paler above."""
    z = .4 if q.come else 8.8
    if q.d + z < 1.6:
        return
    low = np.interp(q.d, [4.4, 9.0], [.3, 1]) if q.come else 1.0
    k = FOC / (q.d + z)
    x0, y0 = q.at(-1.5, 0, z)
    if k < .9:
        return
    t = (x0 - XX) / (6.4 * k)                                               # 0 at the blade, 1 where it is all down
    top = np.interp(t, [-.06, 0, .08, .20, .40, .65, 1], [.7, 1.25, 1.65, 1.7, 1.15, .6, .15]) * k
    top = top * (.70 + .34 * pvn(t * 6 - 1.3 * p, 0 * t, 64, 61) + .3 * pvn(t * 17 - 3.3 * p, 0 * t, 128, 63)) * low
    h = (y0 - YY) / np.maximum(top, 1)
    fold = pvn(t * 4 - 1.3 * p, h * 4.0 + t * 2.0, 64, 67)                   # folds that run along the throw
    on = (t > -.06) & (t < 1) & (h > -.12) & (h < 1)
    if not art:
        on &= YY > 28
    a = np.interp(t, [-.1, .4, 1], [1, .85, .2]) * np.interp(h, [-.1, .15, .5, 1], [.35, .5, .9, .85]) * np.interp(fold, [.15, .5], [.45, 1]) * (.4 + .6 * low)
    st = 3.4 + low + 2.0 * np.clip(h, 0, 1) + 1.8 * (fold - .5)
    mix(im, on, colours(SNOW, whole(st, 2)), a)
    mix(im, on, colours('nd_amberlamp', np.array(6.2)), .24 * ease(1.1 - t * 2.4))


def plough(im, art, p):
    now = truck_at(p)
    if not now:
        return
    q = draw_truck(art, *now)
    lamps(im, art, q, p)
    if not q.come:
        plume(im, art, q, p)
    q.T.lay(im)
    if q.come:
        plume(im, art, q, p)
    lamp_dots(im, art, q, p)


# ---- posts, dry grass, and the jackrabbit

def post(im, art, u, x, tall=1.25):
    P = PLAN[art]
    foot = int(P['hor'] + P['eye'] * u)
    h = max(2, int(round(tall * u)))
    T = Tones()
    w = 2 if u > 6 else 1
    T.put(box(x, foot - h + 1, x + w - 1, foot), 'nd_bark', whole(np.where(XX > x, 5.0, 2.6) if w > 1 else 3.6, 2))
    if u > 4:
        T.put(box(x, foot - h, x + w - 1, foot - h), SNOW, 7.4)
        if w > 1:
            T.dot(x, foot - h + 4, 'nd_bark', 1.4)
            T.dot(x + 1, foot - h + 7, 'nd_bark', 3.4)
    T.lay(im)


GRASS = {'tall': ['..g........', '...g...g...', '.g..g...g..', '..g.gg..gg.', 'g.gg.G.g.g.', '.gg.gG.gG.g', '...gGgGgG.g', '....gGgGGg.', '.....GgGg..'], 'tip': ['g..', 'g.g', '.gg', '.g.']}
# dry tips that stick out of the snow over the plain: scale, column
TIPS = {True: [(1.5, 47), (2.2, 29), (3.2, 60)], False: [(1.6, 46), (2.3, 30), (3.2, 60)]}


def grass(im, art, kind, x, foot, sway=0, dim=0.0):
    rows = GRASS[kind]
    if sway:
        rows = [(r[1:] + '.') if j < len(rows) // 2 else r for j, r in enumerate(rows)]
    T = Tones()
    T.sprite(rows, x, foot, dict(g=('nd_drygrass', 2.4 - dim), G=('nd_drygrass', 4.2 - dim)))
    T.lay(im)


# the jackrabbit, looking right; k black ear tips and eye, g the ear's grey, w white, s its shade, n nose
HARE = {
    'sit': ['...k..k..', '...e..w..', '...e.ew..', '....eew..', '....www..', '...wwkwn.', '...wwwww.', '..swwws..', '.wwwwws..', 'wwwsswww.', 'twwww.ww.'],
    'back': ['..k..k...', '..w..e...', '..we.e...', '..wee....', '..www....', '.nwkww...', '.wwwww...', '..swwws..', '.wwwwws..', 'wwwsswww.', 'twwww.ww.'],
    'duck': ['...kee.....', '..wwweewww.', '.wwwwwwwkwn', 'wwwsssswww.'],
    'under': ['....k..k...', '....e..w...', '..ooooooo..', '.ooooooooo.', 'ooooooooooo'],
    'peek': ['...k..k..', '...e..w..', '...e.ew..', '....eew..', '...owwoo.', '..owwkwn.', '.ooowwoo.', 'ooooooooo', 'ooooooooo'],
    'eat': ['...k.k....', '...e.w....', '...e.w....', '...eeww...', '.wwwwwkwn.', 'wwwwwwww..', 'wwsswww...', 'twwww.ww..'],
    'push': ['.....k.k..', '.....e.w..', '.....e.w..', '..www.ewww', '.wwwwwwwkw', 'wwwwwwwwwn', 'wwwssww...', '.w.wwww...'],
    'fly': ['....k.k......', '....e.ww.....', '.....e.ww....', '......wwwww..', 't.wwwwwwwkwn.', '.wwwwwwwww...', 'wwwwsssww.ww.', 'ww..........w'],
    'land': ['......k.k...', '......e.w...', '......e.w...', '.wwwww.wwww.', 'twwwwwwwwkwn', 'wwwwwwwwww..', '.www.ssww...', 'ww......ww..'],
}


# pose: (the way: 0 at the near post, 1 on the far side; drawing; looks left; rows up)
TRIP = {0: (0, 'sit', 0, 0), 1: (0, 'sit', 0, 0), 2: (0, 'duck', 0, 0), 3: (0, 'under', 0, 0), 6: (0, 'peek', 0, 0), 7: (0, 'sit', 0, 0), 8: (.19, 'fly', 0, 1), 9: (.40, 'sit', 0, 0), 10: (.40, 'back', 0, 0),
        11: (.57, 'fly', 0, 2), 12: (.75, 'push', 0, 0), 13: (.93, 'fly', 0, 1), 14: (1, 'land', 0, 0), 15: (1, 'sit', 0, 0), 16: (1, 'duck', 0, 0), 19: (1, 'eat', 0, 0), 21: (1, 'sit', 0, 0), 22: (1, 'back', 0, 0), 23: (.80, 'fly', 1, 2), 24: (.63, 'push', 1, 0),
        25: (.46, 'fly', 1, 2), 26: (.28, 'push', 1, 0), 27: (.11, 'fly', 1, 1), 28: (0, 'land', 1, 0), 29: (0, 'sit', 1, 0), 30: (0, 'sit', 0, 0)}


def hare_at(art, p):
    w, kind, left, up = TRIP[max(k for k in TRIP if k <= p)]
    (x0, y0), (x1, y1) = PLAN[art]['wait'], PLAN[art]['far']
    return x0 + (x1 - x0) * w, y0 + (y1 - y0) * w, kind, bool(left), up


# its prints in the snow beside the road: the place on its way, the pose in which they are made; the stream fills them within eight poses
PRINTS = [(.10, 8), (.27, 9), (.96, 14), (.90, 23), (.27, 27), (.10, 28)]


def prints(im, art, p):
    (x0, y0), (x1, y1) = PLAN[art]['wait'], PLAN[art]['far']
    for w, born in PRINTS:
        age = (p - born) % BEATS
        if age < 8:
            x, y = round(x0 + (x1 - x0) * w), round(y0 + (y1 - y0) * w)
            for a, b in ((-3, 0), (-1, 1), (2, 0)):
                mix(im, box(x + a, y + b, x + a + (a > 0), y + b), colours(SNOW, np.array(1.4)), .6 * (1 - age / 8.0))


def hare(im, art, p):
    x, y, kind, left, up = hare_at(art, p)
    rows = HARE[kind]
    T = Tones()
    x, y = int(round(x)), int(round(y))
    w = len(rows[0])
    if up:                                                                  # its shade on the ground
        mix(im, box(x - 3, y + 1, x + 3, y + 1), colours(SNOW, np.array(1.0)), .5)
    T.sprite(rows, x - w // 2, y - up, dict(k=('nd_seedhead', .6), e=('nd_drift', 4.2), w=('nd_drift', 7.8), s=('nd_drift', 4.4), n=('nd_hen', 5.0), t=('nd_drift', 9.4), o=(SNOW, 6.2)), flip=left)
    T.lay(im)


def stream(im, art, p, foot, x0, x1, tall, thick=1.0):
    """The streaming snow in front of what stands on row foot: knee-high, thin at its top, so that only what is taller shows clear."""
    v = veil(art, p)
    near = np.roll(v, -1, 0)
    k = np.clip((YY - (foot - tall)) / tall, 0, 1)
    side = np.clip(np.minimum(XX - x0, x1 - XX) / 3.0 + .3, 0, 1)
    a = (YY > foot - tall) & (YY <= foot + 1) & (XX >= x0) & (XX <= x1)
    calm = 1 - .95 * calm_at(art, p)[min(foot, 63), int(np.clip((x0 + x1) / 2, 0, 63))]
    mix(im, a, colours(SNOW, whole(4.8 + 1.0 * near, 4)), thick * calm * side * (.42 + .5 * k) * (.6 + .4 * near))


# ---- the farm

FARM = ['............t.t........',
        '..........t.ttt........',
        '...r......tttt.t....t..',
        '..rrr....t.ttttt..tt.t.',
        '.rrrrrrr..ttt.t...tttt.',
        '.bbbbbbbr...tt...t.tt.t',
        '.bbbwbbbb...t......tt..',
        '.bbbbbbbb...t.......t..']


def farm(im, art, p):
    x, r = PLAN[art]['farm']
    T = Tones()
    T.sprite(FARM, x, r, dict(r=(SNOW, 3.4), b=('nd_hillside', 1.6), t=('nd_hillside', 2.4), k=('nd_hillside', 1.6), w=('nd_window', 7.6) if p not in (25, 26, 27) else ('nd_hillside', 1.0)))
    T.lay(im)


def sky(im, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY + 0.0) - .5 * np.clip((XX - 20) / 44.0, 0, 1) * np.clip((YY - P['hor'] + 9) / 6.0, 0, 1)
    c = colours('nd_bluedusk', whole(st, 4))
    on = YY < P['hor']
    im[on] = c[on]
    mix(im, on, colours('nd_apricotdawn', np.array(8.8)), .6 * np.clip((YY - P['hor'] + 5) / 4.0, 0, 1) * np.interp(XX, [0, 20, 63], [1, .9, .45]))
    for x, y, s in P['stars']:
        im[y, x] = colours('nd_bluedusk', np.array(s))


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    land(im, art, p)
    farm(im, art, p)
    prints(im, art, p)
    lay_veil(im, art, p)
    # from far to near: the plough stands between the posts and the hare according to its distance
    now = truck_at(p)
    x, y, kind, left, up = hare_at(art, p)
    things = [((y + .5 - P['hor']) / P['eye'], 'hare'), ((P['far'][1] - 2.5 - P['hor']) / P['eye'], 'grass')]
    x0 = P['post'][0]
    un = (P['post'][1] + .5 - P['hor']) / P['eye']
    things += [(k, ('tip', c)) for k, c in TIPS[art]]
    things += [(un / n, 'post') for n in (1, 2.4, 4.6)]
    if now:
        things.append((FOC / max(now[1], 1), 'plough'))
    for u, what in sorted(things, key=lambda t: t[0]):
        if what == 'plough':
            plough(im, art, p)
        elif what == 'hare':
            hare(im, art, p)
            if TRIP[max(k for k in TRIP if k <= p)][0] in (0, 1):
                stream(im, art, p, int(y), int(x) - 7, int(x) + 8, 6)
        elif what[0] == 'tip':
            r = int(P['hor'] + P['eye'] * u)
            grass(im, art, 'tip', what[1], r, 0, 0 if u > 3 else .6)
            stream(im, art, p, r, what[1] - 3, what[1] + 6, 2, .8)
        elif what == 'grass':
            grass(im, art, 'tall', P['far'][0] + 3, P['far'][1] - 2, p in (10, 11, 12, 26, 27, 28))
        else:
            c = P['at'] + (x0 - P['at']) * u / un
            post(im, art, u, int(round(c)))
            stream(im, art, p, int(P['hor'] + P['eye'] * u), int(c) - 4, int(c) + 5, max(1.5, .5 * u))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ground blizzard')


if __name__ == '__main__':
    skies = {'blue dusk': [(y, pk.shade('nd_bluedusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
