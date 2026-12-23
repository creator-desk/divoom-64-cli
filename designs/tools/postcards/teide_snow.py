"""teide-snow: the sea of cloud below Teide comes up like a tide, and a walker on the lava ridge scoops a mugful of it to taste; Spain, for 15 February 2028, on a 64x64 LED panel.

The picture. Sunrise on Tenerife, seen from the north. The volcano stands in a slow sea of cloud: a small steep cone on a broader stump, a lower flat-topped neighbour leaning on its right side, snow in ragged gullies and black tongues of old lava between them. The sun is low, outside the picture at the left and a little behind us. The mountain's long shadow lies flat on the cloud, away from the sun, and runs to a point just under the horizon.
In front of us is a ridge of black and burnt red clinker, and on it stand two walkers with small packs, who look at each other and at the mountain between them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cloud rises, spills over the low place in the ridge and laps round the walkers' boots. One of them, who has an empty red mug, bends down and dips it into the cloud. It comes out heaped, and the cloud hangs over the rim instead of rising, for it is cold. The walker blows on it as on tea, tastes it, nods and holds it out.
The friend looks into the mug, looks at the walker, and drinks politely. A puff of cloud is left on the tip of the nose, and the walker laughs.

How the loop closes. The cloud sinks back off the ridge as slowly as it came. The friend turns the mug over, the last wisp falls out and goes down with the tide, the puff on the nose melts and the empty mug is handed back. The walker stands as at the start, with an empty mug, until the next tide. Nobody leaves the picture and nothing is hidden.

The face. The horizon lies on row 37 instead of 28 and the summit on row 25, under the date, so clock and date have a plain violet sky and the light text pair. Nothing changes above row 28. The walkers and the tale are the same in both versions.

Facts, from written sources (the Teide volcano's own site and the encyclopedia's article on Teide). The summit is 3715 m above the sea; it is a small cone about 150 m high, called El Piton, on top of the older mountain. Pico Viejo, 3134 m, with a crater 800 m wide, rises on the western flank. The black lavas of the last summit eruption lie mostly on the northern side. The trade wind's cloud usually ends at about 1000 m, higher on some days.
At dawn the shadow reaches La Gomera, more than 40 km to the west, and looks triangular whatever the mountain's outline. Snow lies on the summit in winter.

Sizes. The walkers are 21 px high, about 12 px to the metre. In the art the mountain rises 34 px out of the cloud, which stands for about 2.2 km, 15 px to the kilometre.

Where it departs from them. The mountain is drawn about half as steep again as it is, and the summit cone about twice its true size. The shadow is turned some way toward us, so that its point lies inside the picture. The cloud rises in three seconds; a real one takes many minutes. A mug of cloud holds a few thousandths of a gram of water and tastes of nothing.

New here: `volcano` with LEFT, RIGHT and TONGUES; `bank`, `sea`, `tide` and `lap` for a cloud sea whose level changes; `shadow`; `rock` and `ridge` for clinker; `walker` with heads, bodies, arms and `mug`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'teide-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Above the Clouds", "category": "nature",
        "description": "Snowy Teide at sunrise over a slow sea of cloud, its long shadow lying across it. The cloud comes up like a tide, and a walker on the black lava ridge scoops a mugful to taste. "
                       "#teide #seaofclouds #pixelart"}
# the series' text pairs: dark for clear mornings, low sun and whitewashed walls; light for dusk, the blue before dawn, lamplight and shaded walls
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sp_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'sp_lowsun': pk.make_ramp(['#45447E', '#7A689E', '#BC8A9E', '#ECB28C', '#FCD68E', '#FFF2C8']),
    'sp_dusk': pk.make_ramp(['#221E4C', '#463A78', '#7E5694', '#C07E92', '#EEB08C', '#FFE2B0']),
    'sp_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'sp_almond': pk.make_ramp(['#5E3E68', '#9A6A94', '#CE98B4', '#EEBCCC', '#FBDCDE', '#FFF5EE']),
    'sp_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'sp_redearth': pk.make_ramp(['#30204A', '#5C3254', '#944A42', '#C0704E', '#E0A276', '#F8D8AE']),
    'sp_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'sp_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'sp_limerange': pk.make_ramp(['#2C3C6C', '#4A6298', '#7290BC', '#AAB4C6', '#DCCDB8', '#F8E6C4']),
    'sp_whitewash': pk.make_ramp(['#5C5A90', '#8E88B6', '#BEB4D0', '#E4D6D8', '#F8ECDA', '#FFFAEE']),
    'sp_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'sp_ochrewall': pk.make_ramp(['#4C2C44', '#84504E', '#BC7C4A', '#E0A650', '#F4CC80', '#FFEEC2']),
    'sp_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'sp_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'sp_lava': pk.make_ramp(['#120E1C', '#281E2C', '#46343C', '#6E5250', '#A07E6C', '#D8B494']),
    'sp_blackash': pk.make_ramp(['#0E0E1A', '#20202E', '#383844', '#585860', '#868486', '#C4BCB0']),
    'sp_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'sp_orangeleaf': pk.make_ramp(['#0C2426', '#164236', '#2A6640', '#4E8E4A', '#8CB866', '#DCE8A8']),
    'sp_redfort': pk.make_ramp(['#3A1830', '#742E3A', '#AE4C3C', '#DA7A4C', '#F4AE72', '#FFE0B0']),
    'sp_granite': pk.make_ramp(['#2E2C48', '#565470', '#86828E', '#B4AAA6', '#DCCCB6', '#F8ECD0']),
    'sp_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'sp_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'sp_lynx': pk.make_ramp(['#1E1620', '#563626', '#936232', '#C08E50', '#E0BE88', '#FAECD0']),
    'sp_greenswell': pk.make_ramp(['#08222C', '#104044', '#1E6862', '#46967E', '#90C8AA', '#E6F6E6']),
    'sp_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'sp_churro': pk.make_ramp(['#3E1C18', '#7A4020', '#B46E2C', '#DC9C4A', '#F4CC86', '#FEF0CC']),
    'sp_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'sp_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'sp_sheepface': pk.make_ramp(['#2A121C', '#5C2A26', '#94482E', '#C2713F', '#E4A272', '#FAD8B0']),
    'sp_lamb': pk.make_ramp(['#20101A', '#44201F', '#743826', '#A65A38', '#D08E60', '#F2CCA0']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'sp_moon': pk.make_ramp(['#3A3458', '#7A6480', '#C08C7C', '#EEBC7E', '#FCE2A8', '#FFFAE4']),
    # ---- from Illinois, Pennsylvania, New Hampshire and North Dakota through nd_*, unchanged
    'sp_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'sp_pinkdusk': pk.make_ramp(['#2C3060', '#565088', '#93699C', '#D088A0', '#F2B0A8', '#FFE2C4']),
    'sp_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'sp_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'sp_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'sp_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'sp_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'sp_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'sp_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'sp_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'sp_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'sp_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'sp_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'sp_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'sp_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'sp_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'sp_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'sp_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'sp_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'sp_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'sp_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'sp_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'sp_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'sp_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'sp_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'sp_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'sp_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'sp_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'sp_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'sp_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'sp_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'sp_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'sp_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'sp_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'sp_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'sp_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'sp_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'sp_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'sp_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'sp_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sp_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'sp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'sp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'sp_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'sp_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    'sp_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'sp_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'sp_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'sp_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sp_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'sp_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'sp_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'sp_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'sp_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'sp_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'sp_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'sp_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'sp_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    # ---- France's own (fr_*), unchanged
    'sp_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'sp_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'sp_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'sp_mediterranean': pk.make_ramp(['#0A1E4C', '#123A78', '#1E5CA2', '#3E8CBE', '#86BED2', '#E6F0E2']),
    'sp_stormsea': pk.make_ramp(['#0E1E2C', '#1E3844', '#365A62', '#5E8486', '#9AB4B0', '#DCE6DC']),
    'sp_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'sp_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'sp_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
    'sp_lemonleaf': pk.make_ramp(['#0A2420', '#16402C', '#2A603A', '#4E8648', '#8CB06C', '#D2DCA8']),
    'sp_wetstone': pk.make_ramp(['#1E2432', '#363E4C', '#535C68', '#7A828A', '#AAB0B0', '#E0E0D6']),
    # ---- this design's own
    'sp_firstsnow': pk.make_ramp(['#3C4684', '#6C7AB4', '#A6AED6', '#E6CCD0', '#FCE6CE', '#FFFAEE']),  # snow in the first sun: violet blue shade (0-3), rose (5-6), cream (8-10)
    'sp_conelava': pk.make_ramp(['#2C2650', '#423458', '#644658', '#96645A', '#C48E70', '#E8BE98']),  # the volcano's bare lava seen through miles of air: violet (0-2), plum brown (4), red brown in the sun (6-8)
    'sp_redlava': pk.make_ramp(['#1E0C18', '#421820', '#742E2A', '#A6503C', '#D28A62', '#F0C49C']),  # burnt clinker: black wine (0-2), rust brown (4-5), sunlit (7-8)
    'sp_leafcloth': pk.make_ramp(['#12301E', '#2A5A2A', '#4E8A32', '#84B43E', '#BCD86A', '#EEF4B4']),  # leaf green cloth: bottle green (0-2), leaf (4-6), yellow green in the sun (8-10)
})
# drawn in quarter steps
FINE = ('sp_firstsnow', 'sp_conelava', 'sp_redlava', 'sp_leafcloth',
        'sp_clearmorning', 'sp_lowsun', 'sp_dusk', 'sp_beforedawn', 'sp_greenswell', 'sp_bluedusk', 'sp_pinkdusk', 'sp_paleday', 'sp_rosedusk', 'sp_pearl', 'sp_mist', 'sp_sunrise', 'sp_night',
        'sp_bluehour', 'sp_morning', 'sp_late', 'sp_overcast', 'sp_river', 'sp_blackwater', 'sp_ice', 'sp_foam', 'sp_citywater', 'sp_snow', 'sp_snowshade', 'sp_rime', 'sp_alpen', 'sp_cloudsea',
        'sp_slate', 'sp_stormsea', 'sp_spray', 'sp_mediterranean', 'sp_greenwater')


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

# sky: (row, step) on sp_lowsun; hor: the row where the cloud meets the sky; top: the summit (column, row); size: against the art's cone; foot: the row the walkers' soles stand on; ax, bx: columns of the two walkers
PLAN = {
    True: dict(sky=[(0, 0.8), (9, 2.4), (18, 4.9), (28, 8.2)], hor=28, top=(21, 2), size=1.0, foot=58),
    False: dict(sky=[(0, 0.1), (12, 0.6), (24, 1.25), (27, 2.4), (31, 5.4), (37, 8.4)], hor=37, top=(19, 25), size=0.62, foot=60),
}
AX, BX = 14, 50                                                               # the middle of each walker's body


def at_pose(table, p):
    """The last entry of a table by pose at or before pose p."""
    return table[max(k for k in table if k <= p)]


def sky(T, art):
    P = PLAN[art]
    s = sky_steps(P['sky'], YY) + (0.0 if not art else 0.5 * np.clip(1 - np.hypot((XX + 6) / 26, (YY - 24) / 16), 0, 1))
    T.put(YY >= 0, 'sp_lowsun', s)


# ---- the volcano: outline points from the summit, right and down, on the art's scale. Left the long even flank; at the summit the small steep cone on its broader stump; right the stump's shoulder and the lower, flat-topped neighbour that leans on the mountain
LEFT = [(0, 0), (-1, 1), (-2.2, 3), (-3.4, 5.4), (-7.4, 6.0), (-8.8, 7.6), (-11, 11), (-14, 15.5), (-18, 20), (-23, 25), (-30, 31), (-36, 35)]
RIGHT = [(1, 0), (2, 1.2), (3, 3), (4.0, 5.2), (7.8, 6.2), (9.0, 7.8), (10.6, 10.4), (12, 13), (13.4, 14.6), (16, 14.2), (19.4, 14.8), (21, 16.4), (22.8, 21), (25, 25.4), (27.6, 30), (31, 35)]
# black tongues of old lava that ran down from the shoulder: (from u, row) points of the middle and half its width, on the art's scale, from the summit
TONGUES = [([(-5, 8), (-7.5, 13), (-9, 18), (-13, 25), (-15, 31)], .8, 2.3), ([(1, 10), (2, 15), (.5, 20), (2, 26), (1.4, 32)], .7, 2.7), ([(6.5, 11), (9, 17), (10, 22), (14, 28), (16, 32)], .5, 2.0)]


def volcano(T, art):
    P = PLAN[art]
    k, (cx, cy) = P['size'], P['top']
    x, y = (XX - cx) / k, (YY - cy) / k
    ys_l, xs_l = [b for _, b in LEFT], [a for a, _ in LEFT]
    lo = np.interp(y, ys_l, xs_l)
    top_r = np.interp(x, [a for a, _ in RIGHT], [b for _, b in RIGHT])
    on = (y >= -.2) & (x >= lo - .3) & np.where(x > 0, y >= top_r - .3, True)
    u = np.where(x < 0, x / np.maximum(-lo, 1), x / np.maximum(np.interp(y, [b for _, b in RIGHT[:8]] + [35], [a for a, _ in RIGHT[:8]] + [27]), 1))
    wig = .10 * (vn(x, y, 5.0, 3) - .5)
    ribs = vn(u * 6.4 + wig * 8 + 40, y / 15 + 5, 1.0, 11)                      # ribs and gullies run from the top down
    fine = vn(u * 13 + wig * 12 + 60, y / 7 + 9, 1.0, 17)
    lit = np.clip(.62 - .8 * (u + .10) + 1.5 * (ribs - .5), 0, 1)               # the sun stands at the left, a little behind us
    old = (x > 12.4) & (y > 13.4)                                               # the lower neighbour turns its own left side to the sun
    lit = np.where(old, np.clip(1.0 - (x - 13) / 7 + 1.2 * (ribs - .5), 0, 1), lit)
    piton = y < 5.8
    lit = np.where(piton, np.where(x < .8 + .3 * y, .95, .12), lit)
    T.put(on, 'sp_conelava', whole(1.2 + 4.6 * lit + 1.4 * (fine - .5), 2))
    low = 15.5 + 11 * (fine - .35) + 5 * (ribs - .5) - np.where(old, -4, 0)      # the snow's ragged lower end: far down in the gullies, short on the ribs
    snow = on & (y < low) & ~((fine < .30) & (y > 8)) & ~(piton & (fine < .36) & (y > 1.4) & (x > -1))
    T.put(snow, 'sp_firstsnow', whole(2.4 + 6.2 * lit + 1.2 * (ribs - .5), 2))
    T.put(on & (np.abs(y - 6.4) < .6) & (np.abs(x) < 5), 'sp_firstsnow', np.where(x < 1, 7.6, 3.4))   # the ledge of the stump under the small cone
    for pts, a, b in TONGUES:
        m = np.interp(y, [q[1] for q in pts], [q[0] for q in pts])
        m = m + 2.6 * (vn(x * 0 + b * 7, y, 4.4, 27) - .5)
        w = np.interp(y, [pts[0][1], pts[-1][1]], [a, b]) * (.35 + 1.25 * vn(x * .5 + b * 9, y, 2.6, 23))
        t = on & (np.abs(x - m) < w) & (y >= pts[0][1])
        T.put(t, 'sp_conelava', np.where(x < m - w * .3, 1.8, .7))
    bare = T.isa('sp_conelava') & on
    alone = bare & ~(shifted(bare, 0, 1) | shifted(bare, 0, -1) | shifted(bare, 1, 0) | shifted(bare, -1, 0)) & shifted(on, 0, 1)
    T.put(alone, 'sp_firstsnow', np.maximum(np.roll(T.step, 1, 1), 3.0))                     # a single dark pixel in the snow is an eye
    foot = (P['hor'] + 7 - cy) / k
    # its foot stands in the cloud on a round line, nearest to us in the middle
    on &= YY <= P['hor'] + 1 + (6.5 if art else 3.2) * np.sqrt(np.clip(1 - (x / 33) ** 2, 0, 1)) + 1.6 * (vn(XX, YY * 0, 3.0, 29) - .5)
    on &= shifted(on, 1, 0).astype(int) + shifted(on, -1, 0) + shifted(on, 0, 1) + shifted(on, 0, -1) >= 2
    haze = on & (y > foot - 7)
    T.lift(haze & T.isa('sp_conelava'), 1.6 * np.clip((y - foot + 7) / 6, 0, 1))
    last = on & ~shifted(on, 0, -1) & (YY > P['hor'] + 2)
    T.put(last & (vn(XX, YY * 0, 2.4, 31) > .42), 'sp_cloudsea', 3.6)                # the first mist creeps up the foot
    return on


# ---- the sea of cloud: banks one before the other. (row under the horizon on the art's scale, radius of its heads, seed, how many rows a full tide lifts it, how far it rolls)
BANKS = [(0.4, 2.2, 1, 0.0, .5), (1.9, 2.6, 2, 0.0, .6), (3.8, 3.2, 3, 0.0, .8), (6.2, 3.8, 4, 0.2, .9), (9.0, 4.6, 5, 0.8, 1.1), (12.2, 5.4, 6, 1.6, 1.2), (16.0, 6.4, 7, 2.8, 1.4), (20.4, 7.4, 8, 4.0, 1.6), (25.0, 8.4, 9, 5.2, 1.7)]
DEEP = {True: 0.95, False: 0.66}


def bank(row, radius, seed, roll):
    """One bank of cloud: how deep each pixel lies under its soft, lumpy upper edge, and how much that edge turns to the sun there (-1 to 1)."""
    xs = np.arange(-4, N + 4)
    acc = np.zeros(len(xs))
    step = radius * 1.15
    for i in range(-3, int(N / step) + 5):
        a, b, c = _hash(i, seed, 41), _hash(i, seed, 42), _hash(i, seed, 43)
        r = radius * (.6 + .8 * b)
        d = (xs - (i * step + (a - .5) * radius * 1.1 + roll)) / r
        up = r * (.95 if radius < 4 else .7) * np.sqrt(np.clip(1 - d * d, 0, 1)) + (c - .5) * radius * .3 * (np.abs(d) < 1)
        acc += np.exp(np.clip(up, 0, None) * 1.6)                             # heads run into one another without a seam
    top = row + radius * .6 - np.log(np.maximum(acc, 1)) / 1.6
    top = np.round(top)
    top = np.median(np.stack([np.roll(top, 1), top, np.roll(top, -1)]), axis=0)     # no head of a single column
    soft = np.convolve(np.pad(top, 2, 'edge'), np.ones(5) / 5, 'valid')
    turn = np.clip(-np.gradient(soft) * 1.5, -1, 1)[4:-4]
    d = YY - np.round(top)[4:-4][None, :]
    return d, np.interp(np.clip(XX + .7 * np.clip(d, 0, 12), 0, N - 1), np.arange(N), turn)     # the light slants down into the cloud


def shadow(art):
    """The volcano's shadow, flat on the cloud: from the foot that stands nearest to us away from the sun, narrowing to a point just under the far horizon. 0 to 1, with a soft edge."""
    P = PLAN[art]
    h, (cx, _), k = P['hor'], P['top'], P['size']
    x0, x1 = cx - 4 * k, 63.0
    t = np.clip((XX - x0) / (x1 - x0), 0, 1)
    near = h + 2.4 + (14.0 if art else 9.5) * (1 - t)
    return np.clip((near - YY) / 1.2 + .5, 0, 1) * np.clip((XX - x0 - 1.5 * np.clip(YY - h - 6 * k - 1, 0, 99)) / 2, 0, 1) * np.clip((YY - h - 2.0 + .5 * t) / 1.2 + .5, 0, 1)


def tide(p):
    """How high the cloud stands, 0 to 1: it comes up, laps over the ridge, and sinks back."""
    return swell(p, 0, 8, 18, 29)


def sea(T, art, p, first, last, clear=None):
    """Banks first to last - 1; clear: pixels they leave alone (the volcano, which stands nearer than they lie)."""
    P = PLAN[art]
    lift, a = tide(p), 2 * np.pi * p / BEATS
    sh = shadow(art)
    for i in range(first, last):
        row, radius, seed, up, roll = BANKS[i]
        d, turn = bank(P['hor'] + row * DEEP[art] - up * lift, radius * (1 if art else .86), seed, roll * np.sin(a + seed * 1.7))
        on = d >= 0
        if clear is not None:
            on &= ~clear
        fade = np.exp(-np.clip(d, 0, 99) / (.55 * radius))
        s = 4.7 - .34 * i + fade * (3.0 + .2 * i) + np.exp(-np.clip(d, 0, 99) / (.28 * radius)) * (1.0 + .12 * i) * turn + .7 * (vn(XX - roll * np.sin(a + seed), d * 1.2, 2.8, 50 + seed) - .5)
        s = np.clip(s, 2.0, 9.0)
        T.put(on, 'sp_cloudsea', s - sh * (.62 * s - .5))


# ---- the lava ridge

# rows the crest stands above the walkers' soles, by column
CREST = [(0, 11), (2, 10), (4, 7), (6, 6), (8, 2.4), (11, .6), (18, 0), (23, 0), (26, -1), (29, -2.0), (34, -2.2), (38, -1.2), (41, 0), (46, 0), (54, 0), (56, 1.4), (57, 4), (59, 6), (60, 11), (62, 13), (63, 16)]

def rock(T, on, seed, base=3.4):
    """Clinker: broken faces, red where it is burnt, lit on its upper left edges."""
    a = vn(XX + YY * .5, YY * 1.3, 3.4, seed)
    b = vn(XX * 1.2, YY * 1.7, 1.7, seed + 1)
    face = whole(base - 1.6 + 2.6 * a + 1.8 * (b - .5), 1)
    T.put(on, 'sp_lava', face)
    T.put(on & (vn(XX, YY * 1.4, 4.2, seed + 2) > .62), 'sp_redlava', face + .4)
    up, left = on & ~shifted(on, 0, 1), on & ~shifted(on, 1, 0)
    T.lift(up, 2.6)
    T.lift(left & ~up, 2.0)


def ridge(T, art):
    f = PLAN[art]['foot']
    top = f + 1 - curve(CREST, XX[0])
    top = np.round(top + .9 * (_hash(XX[0], 0, 61) - .5) * ((XX[0] < 9) | (XX[0] > 55) | ((XX[0] > 25) & (XX[0] < 40))))
    on = YY >= top
    rock(T, on, 71)
    return on


# ---- the walkers, drawn looking right

HEAD_A = {'level': '''
..nnNn..
.nnnNNn.
.vvvvvv.
oonnsls.
oonnses.
.nnnsslt
..nnslm.
...nsss.''', 'down': '''
........
..nnNn..
.nnnNNn.
.nvvvvvv
oonnnsls
oo.nnses
...nnsst
....nsm.''', 'blow': '''
..nnNn..
.nnnNNn.
.vvvvvv.
oonnsls.
oonnscs.
.nnnssst
..nnllsm
...nsss.''', 'shut': '''
..nnNn..
.nnnNNn.
.vvvvvv.
oonnsls.
oonnscs.
.nnnsslt
..nnslm.
...nsss.''', 'laugh': '''
..nnNn..
.nnnNNn.
.vvvvvv.
oonnsls.
oonnscs.
.nnnsslt
..nnlmm.
...nsss.'''}
HEAD_B = {'level': '''
..oo....
..hhHH..
.hhhHHH.
.vvvvvv.
.nnsls..
.nnses..
.nmsslt.
..sslm..
..csss..''', 'down': '''
........
...oo...
...hhHH.
..hhhHHH
..vvvvvv
..nnssl.
..nnses.
..nmsslt
...cslm.''', 'shut': '''
..oo....
..hhHH..
.hhhHHH.
.vvvvvv.
.nnsls..
.nnscs..
.nmsslt.
..sslm..
..csss..''', 'foam': '''
..oo....
..hhHH..
.hhhHHH.
.vvvvvv.
.nnsls..
.nnsesWW
.nmssltW
..sslm..
..csss..'''}
BODY = {'stand': '''
.PPkkk..
PPPjjJJ.
PxPajjJ.
PPPjajJ.
PzzjjjJ.
.ppjjjJ.
...djjj.
...qPPP.
...qqPP.
...qqPP.
...qqPP.
..bb.BB.
..bbbBBB'''.replace('qPPP.', 'qqTT.').replace('qqPP.', 'qqTT.'), 'half': '''
..PPkkk..
.PPPjjJJ.
.PxPajjJ.
.PPPjjjJ.
.PzzjjjJ.
..ppdjj..
..qqqTTT.
..qqqTTT.
...qq.TT.
..qq..TT.
..bb..BB.
..bbb.BBB''', 'squat': '''
...PPkkk..
..PPPjjJJ.
..PxPajjJ.
..PPPjjjJ.
.PzzPjjjj.
..ppdjTTT.
...qqqTTTT
...qqqq.TT
...qq...TT
...bb...BB
...bbb..BBB'''}
INK_A = dict(N=('sp_copper', 5.6), n=('sp_copper', 4.2), o=('sp_copper', 3.0), v=('sp_paint_cream', 7.4), s=('sp_skin', 6.6), l=('sp_skin', 7.4), t=('sp_skin', 7.6), e=('sp_hair', 0), c=('sp_skin', 4.4), m=('sp_skin', 4.6),
             k=('sp_cloth_teal', 1.6), j=('sp_cloth_teal', 3.4), J=('sp_cloth_teal', 5.0), d=('sp_cloth_teal', 2.0), a=('sp_cloth_teal', 1.6), q=('sp_cloth_plum', 1.6), T=('sp_cloth_plum', 3.0), b=('sp_hair', 1.0), B=('sp_hair', 2.6),
             P=('sp_paint_blue', 3.2), x=('sp_paint_blue', 1.8), z=('sp_paint_blue', 4.6), p=('sp_paint_blue', 1.4))
INK_B = dict(o=('sp_paint_cream', 7.0), h=('sp_cloth_plum', 5.0), H=('sp_cloth_plum', 6.4), v=('sp_paint_cream', 7.0), n=('sp_hair', .6), s=('sp_skin', 3.0), l=('sp_skin', 4.0), t=('sp_skin', 4.8), e=('sp_hair', 0), c=('sp_skin', 1.6), m=('sp_skin', 1.7),
             k=('sp_leafcloth', 2.4), j=('sp_leafcloth', 5.0), J=('sp_leafcloth', 6.4), d=('sp_leafcloth', 3.4), a=('sp_leafcloth', 2.8), q=('sp_denim', 1.4), T=('sp_denim', 2.8), b=('sp_bark', 3.0), B=('sp_bark', 4.6),
             P=('sp_orange', 4.4), x=('sp_orange', 2.0), z=('sp_orange', 5.6), p=('sp_orange', 2.6), W=('sp_foam', 9.6))
SLEEVE = {'a': (('sp_cloth_teal', 4.4), ('sp_cloth_teal', 2.4), ('sp_paint_cream', 6.0), ('sp_skin', 6.8)), 'b': (('sp_leafcloth', 6.0), ('sp_leafcloth', 3.8), ('sp_paint_cream', 6.6), ('sp_skin', 3.6))}


def art_rows(text):
    return text.strip('\n').split('\n')


def arm(T, who, pts, flip, far=False):
    """A sleeve two pixels thick through the points, then a cuff and a hand two by two at the last one."""
    near, back, cuff, hand = SLEEVE[who]
    name, step = back if far else near
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for a, b in ((0, 0), (0, 1)) if abs(x1 - x0) >= abs(y1 - y0) else ((0, 0), (1, 0)):
                T.dot(x + a, y + b, name, step)
    (x0, y0), (x1, y1) = pts[-2:]
    level = abs(x1 - x0) >= abs(y1 - y0)
    sx, sy = int(np.sign(x1 - x0)), int(np.sign(y1 - y0))
    for b in (0, 1):
        T.dot(x1 + (0 if level else b), y1 + (b if level else 0), *cuff)
    for a in (1, 2):
        for b in (0, 1):
            T.dot(x1 + (sx * a if level else b), y1 + (b if level else sy * a), hand[0], hand[1] - .5 * b)


# 'tip': tilted to the lips, its rim at the left end of the second row
MUG = {'up': '''
rddr..
RMMMhh
RMMM.h
RMMMhh
.mmm..''', 'tip': '''
..RMhh
WrMM.h
.rMMhh
..mm..''', 'over': '''
.mmm..
RMMMhh
RMMM.h
RMMMhh
rrrr..'''}
MUGINK = dict(W=('sp_foam', 9.6), d=('sp_paint_red', 1.4), r=('sp_paint_cream', 8.4), R=('sp_paint_red', 6.2), M=('sp_paint_red', 4.8), m=('sp_paint_red', 3.0), h=('sp_paint_red', 3.6))
# the cloud in the mug: a soft heap, and the thread of it that falls over the rim (column and row from the mug's upper left corner, step), by turns
FULL = [(0, -1, 8.6), (1, -1, 9.6), (2, -1, 9.6), (3, -1, 8.8), (1, -2, 9.8), (2, -2, 9.2)]
FALL = [[(2, 1, 9.4), (2, 2, 8.6)], [(1, 1, 9.4), (2, 1, 9.0), (1, 2, 9.0), (1, 3, 8.2)]]


def mug(T, x, y, kind='up', flip=False, full=0, p=0):
    """The enamel mug with its upper left corner at (x, y); flip puts the handle at the left."""
    rows = art_rows(MUG[kind])
    T.sprite(rows, x, y + len(rows) - 1, MUGINK, flip)
    if full:
        for a in (1, 2):
            T.dot(x + a + (2 if flip else 0), y, 'sp_foam', 8.6)
        side = 1 if flip else -1
        for a, b, s in FULL[:4] if full == 1 else FULL:
            T.dot(x + a + (2 if flip else 0), y + b, 'sp_foam', s)
        for a, b, s in FALL[p % 2]:
            T.dot(x + (a if side < 0 else 5 - a), y + b, 'sp_foam', s)


# ---- the tale, by pose. A: body, head, near arm (points from the shoulder), then the mug: (column, row) from the soles' middle, drawing, how full
A_BODY = {0: 'stand', 8: 'half', 9: 'squat', 12: 'half', 13: 'stand'}
A_HEAD = {0: 'level', 6: 'down', 13: 'level', 14: 'blow', 16: 'shut', 18: 'down', 19: 'level', 27: 'laugh', 29: 'level'}
A_ARM = {0: ((1, 4), (4, 4)), 8: ((2, 4), (5, 6)), 9: ((3, 3), (6, 6)), 10: ((3, 4), (6, 8)), 11: ((3, 3), (6, 5)), 12: ((2, 3), (5, 3)), 13: ((2, 3), (5, 2)), 16: ((2, 2), (5, -1)), 18: ((2, 3), (5, 2)), 20: ((3, 2), (8, 2)), 22: ((1, 4), (3, 5)), 29: ((3, 2), (8, 2)), 31: ((1, 4), (4, 4))}
B_HEAD = {0: 'level', 7: 'down', 13: 'level', 22: 'down', 23: 'level', 24: 'shut', 26: 'foam', 29: 'shut', 30: 'level'}
B_ARM = {0: ((0, 3), (0, 4)), 21: ((3, 2), (7, 2)), 22: ((2, 3), (5, 2)), 24: ((2, 2), (5, -1)), 26: ((2, 3), (5, 3)), 28: ((3, 2), (6, 2)), 30: ((3, 2), (7, 2)), 31: ((0, 3), (0, 4))}
MUG_A = {0: ('up', 0), 10: ('up', 1), 11: ('up', 2), 16: ('tip', 0), 18: ('up', 1), 22: None, 30: ('up', 0)}
MUG_B = {0: None, 22: ('up', 1), 24: ('tip', 0), 26: ('up', 0), 28: ('over', 0), 29: ('up', 0), 30: None}


def walker(T, who, foot, body, head, points, held, p):
    """One walker with arm and mug; b is drawn looking left. Everything is placed looking right and mirrored about the body's middle."""
    flip = who == 'b'
    mid = BX if flip else AX
    ink, heads = (INK_B, HEAD_B) if flip else (INK_A, HEAD_A)
    rows, skull = art_rows(BODY[body]), art_rows(heads[head])
    dx = {'stand': 0, 'half': 1, 'squat': 3}[body]
    top = foot - len(rows) + 1
    H = Tones()

    def put(text, left, last):
        w = max(len(r) for r in text)
        text = [r.ljust(w, '.') for r in text]
        H.sprite(text, 2 * mid + 1 - (left + w - 1) if flip else left, last, ink, flip)
    put(rows, mid - 4, foot)
    put(skull, mid - 3 + dx, top - 1 + (1 if body == 'squat' else 0))
    if points:
        s = -1 if flip else 1
        sh = (mid + s * dx + (1 if flip else 0), top + 1)
        pts = [sh] + [(sh[0] + s * a, sh[1] + b) for a, b in points]
        if held:
            kind, full = held
            (x0, y0), (x1, y1) = pts[-2:]
            gx = x1 + s * 2 if abs(x1 - x0) >= abs(y1 - y0) else x1 + s
            gy = y1 if abs(x1 - x0) >= abs(y1 - y0) else y1 + 1
            if kind == 'tip':                                                     # the rim at the lips, not in front of the face
                gx, gy = mid + dx + (3 if flip else 4), top - 1
                gx = 2 * mid + 1 - gx if flip else gx
            mug(H, gx - 5 if flip else gx, gy - 2, kind, flip, full, p)
        arm(H, who, pts, flip)
    on = H.step >= 0
    for i, name in enumerate(H.names):
        T.put(on & (H.name == i), name, H.step)
    return on


# ---- the tongue of cloud that comes over the low place in the ridge and round the boots: heads (column, radius, rows it stands above the soles at full tide)
LAP = [(8, 3.4, -.6), (12, 4.6, 1.6), (17, 3.6, .4), (22, 4.2, 1.6), (27, 4.4, 3.2), (32.5, 5.2, 4.4), (37, 4.4, 2.6), (42, 4.0, .8), (48, 4.4, 1.8), (52, 4.0, 1.6), (56, 3.2, -.8)]


def lap(T, art, p):
    """Cloud in front of the boots: round heads, ragged below, where the black rock shows again."""
    full = float(np.clip((tide(p) - .38) / .62, 0, 1))
    if full <= 0:
        return
    f, a = PLAN[art]['foot'], 2 * np.pi * p / BEATS
    on, light, w = np.zeros((N, N), bool), np.zeros((N, N)), np.full((N, N), 1e-9)
    for i, (c, r, h) in enumerate(LAP):
        late = abs(c - 32) / 24 * .62                                          # it wells up in the low place first and spreads to both sides
        t = float(np.clip((full - late) / (1 - late), 0, 1))
        if t < .2:
            continue
        r = r * (.55 + .5 * t)
        dx, dy = (XX - c - .8 * np.sin(a * 2 + i)) / r, (YY - (f + 3.2 - (h + 1.0) * t)) / (r * .66)
        q = 1 - dx * dx - dy * dy
        on |= q > 0
        k = np.exp(3.0 * np.clip(q, -1.5, 1))                                  # neighbours share their light, so that no seam shows between heads
        light, w = light + k * (-.35 * dx - .95 * dy), w + k
    puff = vn(XX / 2.4, YY / 1.8, 1.0, 95) - .5
    T.put(on, 'sp_cloudsea', np.clip(5.4 + 3.2 * light / w + 1.2 * puff, 2.6, 8.8))


# loose wisps, by pose: (column from A's middle or B's, row from the soles, step)
WISPS = {12: [(23, -1)], 14: [(29, -13), (31, -12)], 15: [(31, -12), (33, -11), (34, -10)], 28: [(39, -7), (38, -5)], 29: [(38, -4), (36, -2)], 30: [(35, -2)]}


def wisps(T, art, p):
    f = PLAN[art]['foot']
    for x, y in WISPS.get(p, ()):
        T.dot(x, f + y, 'sp_foam', 9.4)
        T.dot(x + 1, f + y, 'sp_foam', 8.0)


def scene(p, art):
    p %= BEATS
    f = PLAN[art]['foot']
    T = Tones()
    sky(T, art)
    sea(T, art, p, 0, 2)
    hill = volcano(T, art)
    sea(T, art, p, 2, 5, hill)
    sea(T, art, p, 5, len(BANKS))
    ridge(T, art)
    walker(T, 'b', f, 'stand', at_pose(B_HEAD, p), at_pose(B_ARM, p), at_pose(MUG_B, p), p)
    walker(T, 'a', f, at_pose(A_BODY, p), at_pose(A_HEAD, p), at_pose(A_ARM, p), at_pose(MUG_A, p), p)
    lap(T, art, p)
    wisps(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'above the clouds')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('sp_lowsun', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
