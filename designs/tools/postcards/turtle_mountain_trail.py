"""turtle-mountain-trail: a fox hides its face behind a birch as thin as its own leg while three snowmobiles go round a frozen lake at sundown, and the last rider plays along; North Dakota, held for 2029, on a 64x64 LED panel.

The picture. We stand among white birches and aspens. The sun has just gone: a band of rose and apricot lies behind the low woods of the far shore, and the frozen lake is one level pale sheet that keeps a little of it. In front of the lake runs a packed trail. The snowmobiles come along it from left to right, warm lamplight sliding over the blue snow ahead of them,
then go round the lake, where they are small lamps on the far shore, and come again. At the right stands a thin birch, and behind it stands a fox: its head is behind the tree, and all the rest of it is not.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The fox thinks that whoever it cannot see cannot see it. Two riders with closed visors go by and notice nothing. In between it looks round, sees the next lamp coming and steps back. The third rider stops, for the lamp shines full on a tail. The rider does what the fox does: two mittens over the eyes.
Now nobody sees anybody. The fox looks round, comes out on the trail and sits down in front of the machine. The rider takes the mittens away, and there is no tree near: the fox puts its tail over its eyes. The rider laughs, the fox looks out over the tail, walks back to its tree and hides its face again. The rider waves and drives on after the others.

How the loop closes. The trail is a ring round the lake. Each machine leaves at the right, crosses the far shore from right to left with its lamp on the ice, and comes in again at the left. The fox walks back in view to the spot where it stood, and what brings it to hide there is the next lamp. The third machine has lost time and goes round faster than the others.

The face. The horizon lies on row 34 instead of 23, trunks stand only in the side columns, and nothing changes at x 10-54 above row 28, where the clock and date have plain dusk sky and the light text pair. The art opens up: trunks across the whole width and twice as much afterglow.

Facts, from written sources, read as search summaries unless a page is named. The North Dakota Forest Service's page on the Turtle Mountain State Forest (opened) names oak, aspen and birch and "quiet lakes and wetlands". A Bottineau newspaper article of 2013 speaks of more than 200 miles of snowmobile trails in these hills. The state asks for a headlamp and a tail
lamp in working order, and for helmets under eighteen; here everybody wears one. A maker's list gives a trail machine as 3.04 m long, 1.21 wide and 1.27 high. North Dakota Game and Fish gives a red fox 30 to 57 inches from nose to tail tip, the tail nearly as long as the body and mostly tipped with white. Minnesota's list of trees gives aspens up to 65 feet and trunks of 12 to 20 inches.

Sizes. The snowmobiles are 27 columns from tail lamp to headlamp and 31 with the skis, 10 px to the metre. The fox is 21 columns from tail to nose, about 1.1 m at 19 px to the metre, so it stands about half as far from us. The thin birch is 4 px, some 20 cm. The machines on the far shore are 6 px.

Where it departs from them. The riders' heads are about twice their true size. The far machines would be a pixel or two at that distance, and a lap round a lake takes longer than six seconds. No real lake and no real make is shown; the shapes and colours are invented. A wild fox would be gone at the first engine, and nobody should try to call one closer: this one comes and goes as it likes, and the rider stays in the saddle.

New here: the ramp `nd_fuchsia`; `trunk` with `TRUNKS` and `NEAR`, `thicket`, `beam` (lamplight as steps of the snow's own ramp plus a little amber), `sled` with `SLED`, `RIDER` and `upon`, `far` with `round_lake`, `fox` with `FOX` and `ACT`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'turtle-mountain-trail'
FRAMES, SPEED = 48, 200
META = {"title": "Turtle Mountains Trail", "category": "nature",
        "description": "Sundown over a frozen lake in the Turtle Mountains. Three snowmobiles wind through the white birches and aspens, and a fox hides its face behind a very thin tree. "
                       "#snowmobile #fox #pixelart"}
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
    'nd_fuchsia': pk.make_ramp(['#3A0E38', '#781C58', '#BC3078', '#E45E98', '#F6A4BE', '#FFE4E8']),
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

# hor: the row of the far shore; bank: the near shore; way: the row the snowmobiles run on; foot: the fox's row; sky: (row, step)
PLAN = {
    True: dict(hor=23, bank=36, way=49, foot=60, sky=[(0, .6), (6, 1.7), (11, 3.6), (15, 5.2), (18, 6.9), (21, 9.2)]),
    False: dict(hor=34, bank=43, way=53, foot=62, sky=[(0, .6), (12, 1.4), (24, 2.5), (27, 4.2), (29, 6.2), (31, 8.0), (33, 9.4)]),
}
SKY, SNOW, BARK = 'nd_rosedusk', 'nd_prairiesnow', 'nd_birch'


def mix(im, on, colour, a):
    """Lay a colour over im where `on`, by a share a in sixteenths."""
    a = (np.broadcast_to(a, (N, N)) * on)[..., None]
    a = np.round(a * 16) / 16
    im[:] = im * (1 - a) + np.broadcast_to(colour, (N, N, 3)) * a


# ---- sky, far shore, lake, snow

def back(im, art):
    P = PLAN[art]
    h, b, w = P['hor'], P['bank'], P['way']
    im[:] = colours(SKY, whole(sky_steps(P['sky'], YY + 0.0) - .9 * np.clip(np.abs(XX - 27) / 36.0, 0, 1) ** 2 * np.clip((YY - h + 9) / 5.0, 0, 1), 4))
    # the woods on the far shore: low, uneven, violet against the glow
    top = h - 1.6 - 1.4 * vn(XX / 7.0, 0 * XX, 1.0, 3) - 1.2 * vn(XX / 2.2, 0 * XX, 1.0, 8)
    T = Tones()
    T.put((YY >= np.round(top)) & (YY < h), 'nd_hillside', whole(2.6 + 1.0 * vn(XX / 5.0, YY / 2.0, 1.0, 5), 2))
    # the frozen lake: one level sheet that keeps the last light
    lake = (YY >= h) & (YY < b + 4)
    e = (YY - h) / float(b - h)
    st = np.interp(e, [0, .2, .6, 1], [5.1, 3.65, 2.85, 2.6]) - .7 * np.clip(np.abs(XX - 27) / 36.0, 0, 1) ** 1.5
    T.put(lake, SNOW, whole(st, 4))
    T.put(YY == h, SNOW, 3.0)
    # the near shore and the snow
    edge = b + 1.1 * (vn(XX / 9.0, 0 * XX, 1.0, 12) - .5) * 2
    land = YY >= np.round(edge)
    st = np.interp(YY, [b, b + 3, w - 5, w + 4, 63], [2.2, 2.0, 1.8, 1.65, 1.0]) + .8 * (vn(XX / 13.0 + YY / 19.0, YY / 5.5, 1.0, 21) - .5)
    T.put(land, SNOW, whole(st, 4))
    T.put(land & ~shifted(land, 0, 1), SNOW, 3.2)
    # the trail: packed smooth, a shade lighter, with a lip on its near side
    c = w - .5 + 1.2 * np.sin((XX - 6) / 17.0)
    way = np.abs(YY - c) < 3.2
    T.put(way, SNOW, whole(2.75 - .08 * (YY - w), 4))
    T.put(way & (np.round(c + 1) == YY), SNOW, 2.0)                         # the grooves the skis leave
    T.put(way & ~shifted(way, 0, -1), SNOW, 1.5)
    T.lay(im)
    return np.where(way | land, T.step, 0.0)


def shades(im, art):
    """Long blue shadows of the trunks, running towards us and away from the glow."""
    P = PLAN[art]
    for t in TRUNKS[art]:
        x1, f, w = t[1:4]
        if f < P['bank'] + 1:
            continue
        k = (x1 - 27) / 60.0
        q = YY - f
        on = (q >= 0) & (np.abs(XX + .5 - (x1 + w / 2.0 + k * q * 2.2)) < w / 2.0 + q * .03) & (q < 26)
        mix(im, on, colours(SNOW, np.array(.8)), .55 * np.clip(1 - q / 30.0, 0, 1))


# ---- the trees: column at the top, column at the foot, row of the foot, width, step, seed, bends
TRUNKS = {
    True: [(7, 8, 39, 2, 3.8, 1), (13, 11, 42, 3, 4.4, 2), (33, 32, 39, 2, 3.8, 3), (44, 45, 42, 3, 4.4, 4), (51, 49, 38, 2, 3.6, 5), (61, 62, 43, 3, 4.4, 6), (55, 55, 61, 4, 5.2, 8), (-1, 0, 63, 5, 4.7, 9)],
    False: [(8, 7, 45, 2, 3.8, 1), (4, 5, 48, 1, 3.4, 2), (62, 60, 46, 2, 4.0, 6), (55, 55, 62, 4, 5.4, 8), (-1, -1, 63, 4, 5.4, 9)],
}


def thicket(im, art):
    """The wood behind the trunks at both sides: a blue violet shade of fine twigs, ragged above, open over the lake."""
    P = PLAN[art]
    b, h = P['bank'] + 1, P['hor']
    side = np.maximum(np.clip((17 - XX) / 13.0, 0, 1), np.clip((XX - 45) / 14.0, 0, 1)) if art else np.maximum(np.clip((9 - XX) / 7.0, 0, 1), np.clip((XX - 55) / 6.0, 0, 1))
    top = h - 3 - 15 * side - 5 * (vn(XX / 2.6, 0 * XX, 1.0, 31) - .5) * (side > 0)
    on = (YY > top) & (YY <= b) & (side > 0)
    mix(im, on, colours('nd_hillside', whole(2.2 + 1.2 * vn(XX / 1.3, YY / 6.0, 1.0, 33), 2)), .72 * np.clip(side * 2.2, 0, 1) * np.clip((YY - top) / 7.0 + .2, 0, 1) * np.clip((b + 2 - YY) / 6.0, 0, 1))


# the marks on the two near trunks, placed by hand: row: (how long, from the right edge?)
NEAR = {8: {4: (1, 0), 9: (2, 1), 18: (1, 1), 24: (2, 0), 35: (1, 1), 42: (2, 1), 46: (1, 0)}, 9: {7: (2, 1), 12: (1, 0), 22: (1, 1), 33: (2, 1), 37: (1, 0), 49: (1, 1), 55: (2, 0)}}


def trunk(T, x0, x1, foot, w, st, seed):
    """One white trunk: a warm edge to the glow, blue on the other side, short dark marks of unlike length that start at either edge."""
    r = np.arange(N)
    t = np.clip(r / float(foot), 0, 1)
    c = np.floor(x0 + (x1 - x0) * t + .45 * np.sin(r / 13.0 + seed * 2.1) * (w > 2) + .5).astype(int)
    lit = -1 if x1 > 27 else 1
    rs = np.random.RandomState(seed)
    y = int(rs.randint(1, 5))
    marks = {}
    while y < foot - 2:
        marks[y] = (int(rs.randint(1, max(2, w))), int(rs.randint(0, 2)))
        y += int(rs.randint(6, 13)) if w > 1 else int(rs.randint(8, 15))
    marks = NEAR.get(seed, marks)
    for y in range(0, foot + 1):
        wide = w + (1 if (w > 3 and y > foot - 3) else 0) + (1 if (w > 3 and y > foot - 1) else 0)
        a = c[y] - (wide - w + 1) // 2
        for i in range(wide):
            s = st - .7 + .5 * (vn(np.array(i * .7), np.array(y / 6.0), 1.0, seed) - .5)
            side = i if lit < 0 else wide - 1 - i                           # 0 at the edge that looks to the glow
            name = BARK
            if w == 2:
                name, s = (BARK, s + .9) if side == 0 else (BARK, s - 1.3)
            elif w > 1 and side == 0:
                name, s = SNOW, s + 1.4                                     # the last rose light
            elif w > 1 and side == wide - 1:
                name, s = BARK, s - 2.1
            T.dot(a + i, y, name, whole(np.array(s), 2))
        if y in marks and w > 1:
            n, right = marks[y]
            for i in range(n):
                T.dot(a + (wide - 1 - i if right else i), y, BARK, .4 if i == 0 else 1.2)
        elif y in marks:
            T.dot(a, y, BARK, 1.6)


def trees(im, art, near):
    P = PLAN[art]
    T = Tones()
    for t in TRUNKS[art]:
        if (t[2] > P['way'] + 2) == near:
            trunk(T, *t)
            x, f, w = t[1], t[2], t[3]
            if w > 3:                                                       # snow heaped round the foot
                for j, (a, b, s) in enumerate(((1, 1, 3.0), (-1, 2, 2.75), (-3, 3, 2.25), (-4, 5, 1.75))):
                    T.put(box(x - 1 if j == 0 else x + a, f - 1 + j, x - 1 if j == 0 else x + w - 1 + b, f - 1 + j), SNOW, s)
    T.lay(im)


# ---- the snowmobiles, drawn looking right, 31 columns; nose: the column of the lamp's front, row 0 of the drawing is the rider's crown
SLED = ['...............................',
        '....................W..........',
        '...................WW..........',
        '..................WWc..........',
        '.................WWCCCC........',
        '..SSSSSSSSSSSSS..CCCCCCCCO.....',
        '.SSSSSSSSSSSSSSCCCCCCCCCCOO....',
        'tCCCCCCCCCCCCCCCccccccccccc....',
        '.TTTTTTTTTTTTTccccccccc.s......',
        'TTrTTTrTTTrTTrTT.....ss......K.',
        '.TTTTTTTTTTTTTT...KKKKKKKKKKK..']
BODY = ['........JJJJJ..................', '.......JJJJJJJ.................', '.......JJJJJJJ.................', '.......jJJJJJJ.................', '.......jJJJJJ..................', '.......jPPPPPP.................', '........PPPPPPP................', '...........PPPP................',
        '............PPP................', '............BBBB...............']
SHUT = ['..........HHHH.................', '.........HHHHHH................', '.........IIIgvvv...............', '.........HHHvvvv...............', '.........HHHvvvv...............', '..........HHHHH................']
OPEN = ['..........HHHH.................', '.........HHHHHH................', '.........IIIgggg...............', '.........HHFFFF................', '.........HHffeF................', '.........HHfffFn...............', '..........Hfffq................', '..........HHff.................']


def upon(a, b):
    """Two drawings with one foot, the second over the first; the shorter one is filled up above."""
    n = max(len(a), len(b))
    a, b = (['.' * 31] * (n - len(q)) + [r.ljust(31, '.') for r in q] for q in (a, b))
    return [''.join(q if q != '.' else p for p, q in zip(r, t)) for r, t in zip(a, b)]


def arms(*rows, foot=5):
    """Arms drawn over head and body, their last row `foot` rows above the boots' row."""
    return list(rows) + ['.' * 31] * foot


# an arm is 8 to 9 px from the shoulder over the elbow to the middle of the mitten in every drawing; FAR is the other arm, which stays on the bar while the near one is up
GRIP = arms('.........AAA...................', '.........AAAA..................', '..........AAA.AAMM.............', '...........AAAAAMM.............', '...........JJJ.................', foot=4)
FAR = arms('..............jjmm.............', '.............jjjmm.............', foot=5)
RIDER = {
    'shut': upon(SHUT + BODY, GRIP),
    'ride': upon(OPEN + BODY, GRIP),
    'open': upon(upon(OPEN + BODY, FAR), arms('.................MM............', '................MMM............', '.........AAA....MMM............', '.........AAAA..AA..............', '..........AAAAAA...............', '............AAA................', foot=5)),
    'both': upon(OPEN + BODY, arms('............MMMm...............', '...........MMMMmm..............', '............MMAAj..............', '..............AAj..............', '..............AAj..............', '..............AAj..............', '.........AAA.AAA...............', '..........AAAAA................', foot=7)),
    'laugh': upon(upon(OPEN[:3] + ['.........HHFFFF................', '.........HHffqF................', '.........HHfffFn...............', '..........Hffqq................', '..........HHff.................'] + BODY, FAR), arms('.........AA.MMM................', '.........AA.MM.................', '.........AA.AA.................', '.........AAAA..................', '.........AAA...................', foot=4)),
    'wave': upon(upon(OPEN + BODY, FAR), arms('..................MM...........', '.................MMM...........', '.................MMM...........', '................AA.............', '.........AAA..AAA..............', '..........AAAAAA...............', '............JJ.................', foot=6)),
}
LOOKS = {1: dict(H=('nd_trim', 3.6), I=('nd_cloth_green', 5.2), J=('nd_paint_yellow', 3.5), C=('nd_cloth_green', 4.6), P=('nd_denim', 3.4), M=('nd_cloth_green', 5.6)),
         2: dict(H=('nd_cloth_rust', 6.4), I=('nd_trim', 6.0), J=('nd_paint_blue', 5.1), C=('nd_cloth_plum', 5.0), P=('nd_asphalt', 3.6), M=('nd_cloth_rust', 6.0)),
         3: dict(H=('nd_cloth_teal', 6.0), I=('nd_paint_yellow', 6.2), J=('nd_fuchsia', 4.6), C=('nd_cloth_teal', 4.8), P=('nd_cloth_plum', 3.2), M=('nd_wool', 7.4))}
LONG = 26                                                                   # columns from the tail to the lamp


def inks(who):
    L = LOOKS[who]
    lo = lambda q, d: (q[0], q[1] + d)                                      # noqa: E731
    k = 2.9
    return dict(H=L['H'], I=L['I'], h=lo(L['H'], -1.4), J=L['J'], j=lo(L['J'], -1.2), A=lo(L['J'], .9), M=L['M'], m=lo(L['M'], -.9), P=L['P'], B=('nd_shutter_black', 3.0), v=('nd_slateroof', 2.6), g=('nd_glass', 6.0),
                C=L['C'], c=lo(L['C'], -1.3), S=('nd_slateroof', 3.2), T=('nd_slateroof', 2.8), r=('nd_asphalt', 5.0), K=('nd_steel', 5.4), s=('nd_steel', 3.4), W=('nd_ice', 5.0), t=('nd_paint_red', 5.6), O=('nd_headlight', 9.0),
                f=('nd_skin', k + 1.0), F=('nd_skin', k + 2.0), n=('nd_skin', k + 2.6), e=('nd_hair', 0.0), q=('nd_skin', k - .6))


def powder(im, art, x, p):
    """The little snow a moving track throws up behind it."""
    f = PLAN[art]['way']
    for i, (dx, up, a) in enumerate(((-1, 0, .6), (-2, 1, .5), (-3, 0, .45), (-4, 1 + p % 2, .35), (-6, 0, .3))):
        mix(im, box(x + dx, f - up, x + dx, f - up + (i == 0)), colours(SNOW, np.array(4.6)), a)


def sled(im, art, who, nose, act='shut'):
    if nose < -4 or nose - LONG > 68:
        return
    f = PLAN[art]['way']
    x = nose - LONG
    I = inks(who)
    mix(im, box(x + 1, f + 1, x + 22, f + 1), colours(SNOW, np.array(1.2)), .7)
    T = Tones()
    T.sprite(SLED, x, f, I)
    T.sprite(RIDER[act], x, f - 1, I)
    T.lay(im)


# where each lamp is, pose by pose (columns); None: out of sight
def nose(who, p):
    if who == 3:
        return {13: 34, 14: 37, 15: 45, 16: 55, 17: 65, 18: 75, 19: 85, 20: 95, 28: 0, 29: 11, 30: 21, 31: 30}.get(p, 34 if p < 13 else None)
    q = p - (17 if who == 1 else 22)
    return 4 + 10 * q if 0 <= q <= 9 else None


def beam(im, art, n, st, much=1.0):
    """Lamplight on the snow in front of a snowmobile: a soft tongue that widens."""
    f = PLAN[art]['way']
    d = XX - n - 0.0
    c = f - 2.5 + .24 * d
    a = ease((d + 1) / 4.0) * (1 - ease((d - 10) / 18.0)) * np.clip(1.15 - np.abs(YY - c) / (3.0 + .22 * np.clip(d, 0, 40)), 0, 1)
    a = np.minimum(a, .86) * much
    on = (YY > f - 4) & (a > .03)
    im[on] = colours(SNOW, whole(st + .8 * a, 4))[on]                      # blue snow goes through lilac to rose
    mix(im, on, colours('nd_lampsnow', np.array(6.6)), .62 * a)


# ---- far lamps going round the lake
def far(who, p):
    a, n = {1: (28, 20), 2: (0, 21), 3: (21, 7)}[who]
    q = (p - a) % BEATS
    return 62 - 60.0 * q / (n - 1) if q < n else None


def round_lake(im, art, p):
    h = PLAN[art]['hor']
    for who in (1, 2, 3):
        x = far(who, p)
        if x is None:
            continue
        x = int(round(x))
        g = np.clip(1 - np.hypot((XX - x) / 4.0, (YY - h + 1) / 2.4), 0, 1)
        mix(im, YY >= h - 3, colours('nd_headlight', np.array(6.0)), .5 * g)
        T = Tones()
        T.put(box(x + 1, h - 1, x + 4, h - 1), *LOOKS[who]['C'])
        T.put(box(x + 2, h - 2, x + 3, h - 2), *LOOKS[who]['J'])
        T.put(box(x - 1, h - 1, x, h - 1), 'nd_headlight', 9.4)
        T.lay(im)
        for i, (w, a) in enumerate(((2, .5), (1, .4), (1, .22))):
            mix(im, box(x - w, h + 1 + 2 * i, x + w - 1, h + 1 + 2 * i), colours('nd_headlight', np.array(8.0)), a)


# ---- the fox, drawn looking right
FOX = {
    'stand': ['..............k..k....',
              '..............kk.kk...',
              '..............ooooo...',
              '.............oooooeo..',
              '.............oowwwooon',
              '....ooooooooooowwww...',
              '.oo.oooooooooooww.....',
              'oooooooooooooooww.....',
              'woooooddwwwddooow.....',
              'wwoo..od...ok.ok......',
              '.ww...ok...k...k......',
              '......kk...kk..kk.....'],
    'peek': ['............k..k......',
             '...........kk.kk......',
             '...........ooooo......',
             '..........oeooooo.....',
             '........nooowwwoo.....',
             '..........wwwwwoo.....',
             '....ooooooo.wwwoo.....',
             '.oo.oooooooooooww.....',
             'oooooooooooooooww.....',
             'woooooddwwwddooow.....',
             'wwoo..od...ok.ok......',
             '.ww...ok...k...k......',
             '......kk...kk..kk.....'],
    'walk0': ['...............k..k...',
              '...............kk.kk..',
              '...............ooooo..',
              '..............oooooeo.',
              '.oo...........oowwwooon',
              'oooo.oooooooooowwww...',
              'wooooooooooooooww.....',
              '.wwoooooooooooww......',
              '......ddwwwddooo......',
              '.....oo.d..ok..kk.....',
              '....ok..k.ok....k.....',
              '....kk..kkkk....kk....'],
    'walk1': ['...............k..k...',
              '...............kk.kk..',
              '...............ooooo..',
              '..............oooooeo.',
              '.oo...........oowwwooon',
              'oooo.oooooooooowwww...',
              'wooooooooooooooww.....',
              '.wwoooooooooooww......',
              '......ddwwwddooo......',
              '......ood...kok.......',
              '......k.k...k.k.......',
              '......kkkk..kkkk......'],
    'sit': ['.......k..k.....',
            '.......kk.kk....',
            '.......ooooo....',
            '......oooooeo...',
            '......oowwwooon.',
            '......oowwww....',
            '.....ooowww.....',
            '....ooooowww....',
            '...oooooowww....',
            '...ooooooow.....',
            '..oooooddoo.....',
            'oooooodoo.k.....',
            'woooooooo.kk....',
            'www..kkkk.kkk...'],
    'veil': ['.......k..k.......',
             '.......kk.kk......',
             '.......ooooo......',
             '......ooodwwww....',
             '......oodwwwwww...',
             '......oodwwwwyy...',
             '.....ooowdyyyyy...',
             '....ooooowdyyyy...',
             '...oooooowdyyyy...',
             '...ooooooowdyyy...',
             '..ooooooooodyyy...',
             '..ooooooooodyyy...',
             '..oooooooodyyy....',
             '...kkkk.kkyyy.....'],
    'peep': ['.......k..k.......',
             '.......kk.kk......',
             '.......ooooo......',
             '......oooooeo.....',
             '......ooodwwwww...',
             '......oodwwwwww...',
             '.....ooowdwwwyy...',
             '....ooooowdyyyy...',
             '...oooooowdyyyy...',
             '...ooooooowdyyy...',
             '..ooooooooodyyy...',
             '..ooooooooodyyy...',
             '..oooooooodyyy....',
             '...kkkk.kkyyy.....'],
}
FINK = dict(o=('nd_fox', 5.4), l=('nd_fox', 6.6), y=('nd_fox', 6.2), d=('nd_fox', 3.4), w=('nd_fox', 9.0), k=('nd_fox', 0.0), n=('nd_hair', 0.2), e=('nd_hair', 0.0))
# pose: (drawing, column of its left edge from the tree, rows above the fox's place, looks left)
ACT = {0: ('stand', -15, 0, 0), 4: ('peek', -15, 0, 0), 5: ('walk0', -20, 0, 1), 6: ('walk1', -22, 1, 1), 7: ('sit', -17, 1, 1), 9: ('veil', -19, 1, 1), 10: ('peep', -19, 1, 1), 11: ('walk0', -20, 1, 0), 12: ('walk1', -19, 0, 0), 13: ('stand', -15, 0, 0),
       19: ('peek', -15, 0, 0), 21: ('stand', -15, 0, 0), 23: ('peek', -15, 0, 0), 26: ('stand', -15, 0, 0)}
RIDES = {0: 'ride', 2: 'open', 3: 'both', 8: 'open', 10: 'laugh', 12: 'wave', 14: 'ride'}


def at_pose(table, p):
    return table[max(k for k in table if k <= p)]


def fox(im, art, p):
    kind, dx, up, left = at_pose(ACT, p)
    rows = FOX[kind]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    rows = [''.join('l' if c == 'o' and (j == 0 or rows[j - 1][i] == '.') else c for i, c in enumerate(r)) for j, r in enumerate(rows)]
    x, f = 55 + dx, PLAN[art]['foot'] - up
    mix(im, box(x + 4, f + 1, x + w - 5, f + 1), colours(SNOW, np.array(1.2)), .6)
    T = Tones()
    T.sprite(rows, x, f, FINK, flip=bool(left))
    T.lay(im)


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    st = back(im, art)
    thicket(im, art)
    shades(im, art)
    round_lake(im, art, p)
    trees(im, art, False)
    on = [(who, nose(who, p)) for who in (1, 2, 3) if nose(who, p) is not None]
    for who, n in on:
        beam(im, art, n, st, 1.0 if who == 3 and p < 14 else .80)
    for who, n in on:
        if who != 3 or p > 14:
            powder(im, art, n - LONG, p)
        sled(im, art, who, n, at_pose(RIDES, p) if who == 3 else 'shut')
    fox(im, art, p)
    trees(im, art, True)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1C80 8480 9080 2580 2880 3780 2A80 1480 2080 2E80 6980 4680 3080 3480 5F80 3480 3780 6280 3480 3E80 5880 3780 AB80 A780 3980 3A80 6680 3A80 6C80 AE80 3B80 4680 5F80 3C80 4480 5880 3CF5 3CF5 60F5 3E80 3D80 6A80 3F5D 3F5D 625D 3F80 5580 7C80 4080 7D80 4C80 428B 4086 6D7D 4380 427F 6580 4580 4480 6696 461C 4804 7204 4680 4C80 8880 4690 4283 7067 481C 4588 6288 4826 45C3 6907 4A60 5160 8D5E 4A82 486B 6A81 4B11 4C6D 75AB 4B80 8880 5080 4B93 4575 7458 4BEF 4E62 7B2B 4C80 502B 8083 4D75 5480 9089 4D80 4480 5A80 4D80 5C80 7080 4EA2 5656 92A2 4EC8 4AD0 668B 4F8D 505D 78CC 4FCD 52CD 840C 5080 5580 8980 5080 C480 B680 50BB 57BA 94A7 50FC 523C 7DBD 5265 5A3E 965D 527C 4679 755D 5282 55E8 864A 52E8 52BC 7A4E 5380 8480 BB80 5382 5A8A 9882 5480 5780 8B80 550E 5B0E 920E 5565 5065 6C65 55A5 45F6 6A98 55A8 553D 7D18 5680 9380 5480 575F 5E7A 9A7E 5780 5980 8680 5880 5F80 9D80 5882 5B81 9019 596B 5180 66FC 5980 5780 7880 5980 6080 6E80 5A78 4878 766C 5A80 5980 8080 5C6B 60A0 95C0 5C80 6480 A280 5CA4 62BF 9E40 5EA4 5743 6667 5F4C 584C 6D59 5F8B 6080 8FCD 5FD1 65F8 A0F8 6049 64C1 9AD1 60DD 4B33 6BD5 625E 4965 7735 6263 6466 9633 6280 697C A674 6387 5B83 6983 641C 687E 9FD9 651E 6782 994A 6580 3980 7D80 658B 658B 9368 6680 6C00 A4FF 6785 5C8A 7079 67F0 54C3 6C97 6841 6B02 9DC7 6880 6280 7680 6880 6E80 AA80 697F 6980 9780 6995 4A80 7870 6A25 5F6F 6863 6A80 6E3B A2E4 6A8F 58F4 6E35 6C80 9C80 C880 6D80 7380 AE7F 6DA8 6DA8 9C2F 6DF6 66F6 7A6C 6E80 6A80 9080 6EB6 6366 6BB2 6F23 71CD A5CF 7080 4080 8680 7097 4CCD 7897 7184 75BF AC38 727B 7190 9F97 7280 6D80 9580 7280 9880 AC80 736C 6829 6EB7 7380 6980 7680 7384 7882 B27D 747D 6880 7C80 757E 7680 AA7D 7580 3E80 3380 7580 7180 9980 77A5 6FCB 8E6D 7847 6B3E 6C3E 7876 6E63 7A80 7878 4D8B 7A5A 7880 8780 9380 78A3 6000 7385 78F6 735A 85BE 7983 7D81 B67E 7A3E 795F A680 7A80 7280 9280 7A80 7580 9C80 7A85 7C29 AF05 7E14 6F65 702F 7E80 7688 967A 7E92 8288 BA71 7FD0 73D0 78A8 8050 4EC0 7B40 8180 7580 8680 8180 7E80 AA80 8250 8280 B2FD 8286 7A9A 9993 837D 7788 8F74 8380 7E80 A380 8419 6080 7600 8559 87A0 BD72 8680 7A89 937E 8680 8380 AD80 869C 85CB B463 8771 5118 7C31 8881 8285 A67E 8A68 7E97 9597 8A80 8C80 C280 8B80 8180 9F80 8BC0 8A70 B870 8C73 86D9 A926 8EB0 81B7 98B3 8F1D 8088 9070 8F51 8BC5 ACDD 8F77 8596 A27C 9080 5480 7E80 9080 9080 C480 90BC 8821 8ED7 9180 9080 B080 9180 9080 BF80 9276 8C7C A483 9280 8280 9280 9380 60FF 79C0 9380 8880 A580 9480 6380 A380 9671 9462 B245 9673 8590 9588 9680 8880 9E80 9680 9580 C580 9780 8380 8C80 984F 59CC 7F33 999B 90A4 A16D 9A80 8680 8F80 9A80 8B80 A080 9A80 9780 B680 9B80 8F80 9A80 9D80 8B80 9A80 9E2A 6B2A 7BD5 9E80 8980 9180 9E80 8F80 A380 A041 5E9F 8041 A17D 897D 8A7D A180 8E80 9C80 A280 4680 1E80 A280 5E80 3C80 A280 9E80 C880 A380 6E80 2E80 A380 A680 B680 A480 8E80 9580 A480 9180 9F80 A780 9180 9880 A87C 9C7F A482 A880 8F80 8F80 A880 C080 CB80 A980 6280 8280 AA6D A3AA B4E1 AA80 9480 9A80 AB80 2B80 7080 ACB9 9FC8 97B9 AE80 9480 9380 AE80 A880 B880 AE80 A880 CB80 AF80 9280 8C80 B180 9680 9580 B280 6680 8480 B280 A680 AB80 B480 9980 9780 B780 9980 9180 BA80 9B80 9380 BA80 AD80 A680 BB80 B180 CE80 BC80 7980 4F80 BE5E B224 B1FD C280 7080 8680 C580 8A80 2C80 C600 82FF 8880 C680 3C80 8080 C6A4 BACD BA38 C880 B880 C880 C980 8680 5880 CB4F 74A4 8873 CB9B BE5B BAAE D080 7B80 8A80 D280 4980 3C80 D680 7C80 4880 D880 7680 3380 D880 D480 CC80 D94C 8842 8C75 DA80 5280 9080 DA80 CC80 B280 DE80 8980 5580 DE80 8F80 8E80 DE80 A480 3380 E480 8280 3A80 E880 9C80 9180 E980 9180 4C80 ED80 A39A 9272 F280 AAA5 945A F580 B880 9D5A F880 C680 4880 FC80 D780 AC80 FE80 F080 CF80 FE80 F580 DC80'.split()]).reshape(-1, 3)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'turtle mountains trail')


if __name__ == '__main__':
    skies = {'rose dusk': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
