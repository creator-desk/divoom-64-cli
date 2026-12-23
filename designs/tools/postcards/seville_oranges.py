"""seville-oranges: an orange slips past the picker's bag, a small dog races after it, bites, and its whole face crumples; Spain, for 17 February 2028, on a 64x64 LED panel.

The picture. A street in Seville late on a bright winter morning: whitewashed walls with ochre bands and dark green shutters, orange trees along the kerb, worn cobbles. The sun stands high behind our right shoulder. It lights the walls; the houses behind us lay violet shade over the near cobbles, and the crown of the tree lays its own on the wall. One picker stands on a ladder among the leaves, a younger one kneels by a crate and sorts the fruit.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dog looks up at the ladder, all hope. The picker brings an orange over to the bag and misses it. It drops, bounces and rolls over the cobbles; the dog crouches, races after it, catches it and stands there, tail up. Then it bites. The oranges of Seville's streets are bitter: ears flat, eyes shut, nose creased, tongue out. The fruit falls out of its mouth, it wipes its nose with a paw and goes backward, a few steps at a time, with its eyes on the thing. The picker by the crate laughs.

How the loop closes. The young picker reaches down for the orange, lays it on the heap and presses it in among the others. The dog has backed all the way to the place where it stood at the start. Up on the ladder the next orange comes out of the leaves, and the dog lifts its head to it. Everybody is in view all the time.

The face. Clock and date stand on the sunny wall itself, seen nearly square, with the eaves above and the shaded side of the next house at the left; the round crown of the tree fills the right edge and leaves the wall free as far as column 45 in the rows of the clock. Nothing changes at x 10-54 above row 28. In the art the street runs away from us, with a door, a second house and more trees. The tale is the same in both.

Facts, from written sources (Seville's newspapers and city notices on the campaign; an article of March 2025 by a poet who watched the pickers; the Spanish trade office on the bitter orange; the American poison centre for animals on citrus). The bitter orange is picked in the streets from late November or December to late February, by hand, with ladders leant into the crowns and long-handled grabbers, into bags and large baskets; beating the branches is forbidden. The pickers wear gloves and yellow bibs. There are close to 50,000 trees.
The fruit is too bitter to eat as it is. Citrus peel and leaves are not good for dogs: this one bites once and spits it out, and nobody feeds it. The dog is a ratonero of Andalusia, 35 to 43 cm at the shoulder, white with a black and tan head.

Sizes. The eye is at a height of 1.1 m in the art, of 0.8 m on the face. The dog is 27 px to the metre: 10 rows at the back, 17 px long. The kneeling picker 18 px to the metre, 21 rows. The picker on the ladder 13 px to the metre, 22 rows. The near tree would be about 4 m high; its crown runs off the top.

Where it departs from them. The orange is 4 px, about twice its true 7 to 8 cm, so that it can be followed; those in the crates are 3 px. On the face the picker on the ladder is as large as in the art, though the tree stands farther off. The gloves are left out, and the crates are of wood where the crews carry large plastic baskets. The colours of the houses and the height of the tree are a likeness, not taken from a source.

Set here: the ramp sp_limesun; the dog and its drawings, `wall_at` (a wall as metres along the street and up), `street`, `stones`, `tree`, `fruit`, `small_tree`, `ladder`, `crate`, `load`, `orange`, `picker_a`, `picker_b`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'seville-oranges'
FRAMES, SPEED = 48, 200
META = {"title": "Orange Harvest", "category": "creative",
        "description": "Pickers bring in the bitter oranges from the street trees of Seville, between whitewashed walls with ochre bands. One slips out of the bag, a small dog races after it over the cobbles, and bites. "
                       "#seville #orangeharvest #pixelart"}
# the series' text pair for whitewashed walls
TEXT = ('#0A1844', '#4A0C28')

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
    'sp_limesun': pk.make_ramp(['#64588A', '#A08EA8', '#CEB9B2', '#EADAC2', '#FAF0DC', '#FFFBF0']),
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
})
# drawn in quarter steps
FINE = ('sp_clearmorning', 'sp_lowsun', 'sp_dusk', 'sp_beforedawn', 'sp_greenswell', 'sp_limesun', 'sp_bluedusk', 'sp_pinkdusk', 'sp_paleday', 'sp_rosedusk', 'sp_pearl', 'sp_mist', 'sp_sunrise',
        'sp_night', 'sp_bluehour', 'sp_morning', 'sp_late', 'sp_overcast', 'sp_river', 'sp_blackwater', 'sp_ice', 'sp_foam', 'sp_citywater', 'sp_snow', 'sp_snowshade', 'sp_rime', 'sp_alpen',
        'sp_cloudsea', 'sp_slate', 'sp_stormsea', 'sp_spray', 'sp_mediterranean', 'sp_greenwater')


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


# ---- the dog, a little white ratonero with a black and tan head, drawn looking left. w white, W white in shade, f the far legs, b black, e the ear's edge, t tan, k eye, n nose, c collar, p tongue, x a dark mouth, o O q an orange, l its leaf, S an eye squeezed shut
DOG = {
    'up': ['...bbb...........',
           'nwktbbe..........',
           'wwwtbbe.......w..',
           '.WwwbbW........w.',
           '...wwcc........w.',
           '....wwwwwwwwwwww.',
           '....wwwwwwwwbbww.',
           '....wwwwwwwbbww..',
           '....wwwwwwwwwww..',
           '....WWWWWWW.www..',
           '....wf.....wwf...',
           '....wf.....w.f...',
           '....wf.....w.f...',
           '...ww.....ww.....'],
    'wag': ['...bbb...........',
            'nwktbbe..........',
            'wwwtbbe.........w',
            '.WwwbbW........w.',
            '...wwcc.......ww.',
            '....wwwwwwwwwwww.',
            '....wwwwwwwwbbww.',
            '....wwwwwwwbbww..',
            '....wwwwwwwwwww..',
            '....WWWWWWW.www..',
            '....wf.....wwf...',
            '....wf.....w.f...',
            '....wf.....w.f...',
            '...ww.....ww.....'],
    'level': ['.....be..........',
              '...bbbbb.........',
              '..wktbbbb.....w..',
              'nwwwtbbe......w..',
              'wwwwwbbe.......w.',
              '...wwccwwwwwwwww.',
              '....wwwwwwwwbbww.',
              '....wwwwwwwbbww..',
              '....wwwwwwwwwww..',
              '....WWWWWWW.www..',
              '....wf.....wwf...',
              '....wf.....w.f...',
              '....wf.....w.f...',
              '...ww.....ww.....'],
    'crouch': ['..............w..',
               '...............w.',
               '...............w.',
               '...........wwwww.',
               '....be...wwwbbww.',
               '..bbbbb.wwwbbwww.',
               '.wktbbbbwwwwwwww.',
               'nwwtbbewwwwwwwww.',
               'wwwwbbecwwwwW.ww.',
               '...wwccwwwWW..wf.',
               '..wwwwwwww....w.f',
               'wwwwWWWW.....ww..'],
    'run1': ['......b...........',
             '...bbbbbe.......w.',
             '..wktbbbbe....ww..',
             'nwwwtbbe.....w....',
             'wwwwwbbwwwwwww....',
             '....bcwwwwwbbww...',
             '.....wwwwwwbbwww..',
             '.....wwwwwwwwwwww.',
             '....wwWWWWWW.wwwww',
             '..www.ff.......fww',
             'www....ff.....ff.w',
             'w.......f....ff...'],
    'run2': ['......b..........',
             '...bbbbbe......w.',
             '..wktbbbbe....ww.',
             'nwwwtbbe.....ww..',
             'wwwwwbbwwwwwww...',
             '....bcwwwwwbbww..',
             '.....wwwwwwbbwww.',
             '.....wwwwwwwwwww.',
             '......wwWWWWwwww.',
             '......wwff.wwwf..',
             '.......wwfwwwf...',
             '........wwwff....',
             '.......ww.wf.....'],
    'catch': ['..............w..',
              '...............w.',
              '...............w.',
              '......wwwwwwwwww.',
              '.....wwwwwwwbbww.',
              '...bbcwwwwwbbww..',
              '..bbbbcwwwwwwww..',
              '.wktbbbWWWWWwww..',
              'wwwtbbe....wwf...',
              'nwwwbbf....w.f...',
              '.ww.wf.....w.f...',
              '...ww.....ww.....'],
    'proud': ['.....be.......w..',
              '...bbbbb.......w.',
              '..wktbbbb......w.',
              'nwwwtbbe......ww.',
              'oowwwbbe......w..',
              'qoowwccwwwwwwww..',
              'ooo.wwwwwwwwbbww.',
              '.o..wwwwwwwbbww..',
              '....wwwwwwwwwww..',
              '....WWWWWWW.www..',
              '....wf.....wwf...',
              '....wf.....w.f...',
              '....wf.....w.f...',
              '...ww.....ww.....'],
    'bite': ['.bbbwwttt........',
             'bbbwwwwttt.......',
             'b.WSwwSW.t.......',
             'b.wwWWww.twwwww..',
             '...wnnwwwwwwwwww.',
             '...oqoowwwwwbbww.',
             '...oooowwwwbbww..',
             '....OOwwwwwwwww..',
             '....WWWWWWW.www..',
             '....wf.....wwf.w.',
             '....wf.....w.fww.',
             '....wf.....w.f...',
             '...ww.....ww.....'],
    'sour': ['..bbwwtt.........',
             '.bbWwwWtt........',
             'bb.SwwS.tt.......',
             'b.wWnnWw.twwwww..',
             '..wwwwww.twwwwww.',
             '..wxxxxwwwwwbbww.',
             '..xwppwxwwwbbww..',
             '...wppwwwwwwwww..',
             '....ppWWWWW.www..',
             '....wf.....wwf.w.',
             '....wf.....w.fww.',
             '....wf.....w.f...',
             '...ww.....ww.....'],
    'sour2': ['...bbwwtt........',
              '..bbWwwWtt.......',
              '.bb.SwwS.tt......',
              '.b.wWnnWw.twww...',
              '...wwwwww.twwwww.',
              '...wxxxxwwwwbbww.',
              '...xwwppxwwbbww..',
              '....wwppwwwwwww..',
              '....WWWWWWW.www..',
              '....wf.....wwf.w.',
              '....wf.....w.fww.',
              '....wf.....w.f...',
              '...ww.....ww.....'],
    'wipe': ['......be.........',
             '....bbbbb........',
             '...Stbbbbe.......',
             '..wwwtbbe........',
             '.nwwwwbbcww......',
             '.ww....ccwwww....',
             '.www...wwwwwww...',
             '..wwwwwwwwwwwww..',
             '....wwwwwwwwbbww.',
             '......wwwwwbbwww.',
             '......wf.wwwwwww.',
             '......wf.wwwwwwWw',
             '.....ww..wwwwwww.'],
    'wipe2': ['......be.........',
              '....bbbbb........',
              '...Stbbbbe.......',
              '.wwwwtbbe........',
              '.wwWwwbbcww......',
              '..ww...ccwwww....',
              '..www..wwwwwww...',
              '...wwwwwwwwwwww..',
              '....wwwwwwwwbbww.',
              '......wwwwwbbwww.',
              '......wf.wwwwwww.',
              '......wf.wwwwwwWw',
              '.....ww..wwwwwww.'],
    'stare': ['......eb.........',
              '....bbbbe........',
              '...kttbbewww.....',
              '..wwwtbbcwwwwww..',
              '.nwwwwbccwwwwwww.',
              '..wW.wwwwwwwbbww.',
              '.....wwwwwwbbww..',
              '.....wwwwwwwwww..',
              '.....WWWWWWwwww..',
              '.....wf.....wfw..',
              '.....wf.....wfw..',
              '.....wf....w.f...',
              '....ww....ww.....'],
    'back': ['......eb.........',
             '....bbbbe........',
             '...kttbbewww.....',
             '..wwwtbbcwwwwww..',
             '.nwwwwbccwwwwwww.',
             '..wW.wwwwwwwbbww.',
             '.....wwwwwwbbww..',
             '.....wwwwwwwwww..',
             '.....WWWWWWwwww..',
             '....w..f....wfw..',
             '....w...f..w.fw..',
             '...w....f..w..f..',
             '..ww...ff.ww..ff.'],
}


# ---- the plan of each version

# hor: the row of the horizon; eye: the eye's height in metres; van: the column where the street runs to; side: how many metres to our left the wall stands; dog: the row the dog stands on; b: the seated picker, column and row; a: the picker on the ladder, column and row of the feet;
# trunk: the near tree, column and foot row; crown: its ellipses as (column, row, half width, half height)
PLAN = {
    True: dict(hor=31, eye=1.1, van=52.0, side=3.35, dog=61, b=(2, 51), a=(33, 33), trunk=(51, 49), crown=[(52, 9, 16, 12), (61, 14, 10, 12), (45, 16, 7, 6)], kerb=2.6),
    False: dict(hor=40, eye=.8, van=110.0, side=8.0, dog=62, b=(2, 54), a=(53, 43), trunk=(62, 52), crown=[(63, 10, 15, 16), (53, 14, 7, 8), (60, 24, 9.5, 9)], kerb=2.6),
}
FOCAL = 50.0


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def around(m):
    return shifted(m, 1, 0) | shifted(m, -1, 0) | shifted(m, 0, 1) | shifted(m, 0, -1)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the street: every point of the wall at the left is found by its distance z along the street and its height h, in metres
def wall_at(art):
    P = PLAN[art]
    s = np.maximum(P['van'] - XX - .5, .05) / P['side']                       # pixels to the metre there
    return s, FOCAL / s, P['eye'] - (YY + .5 - P['hor']) / s


# the houses along the wall, each from its nearest z: (z, wall ramp, step, height of the ochre band at its foot, height of the wall)
HOUSES = {
    True: [(0, 'sp_limesun', 5.6, .72, 7.6), (7.0, 'sp_ochrewall', 5.4, .72, 6.6), (11.5, 'sp_limesun', 6.4, .8, 7.4), (17.0, 'sp_limesun', 5.0, .8, 6.0)],
    False: [(0, 'sp_limesun', 4.9, .62, 20.0)],
}
# doors and windows: (z0, z1, h0, h1, kind)
HOLES = {
    True: [(3.35, 3.95, 2.35, 4.6, 'shut'), (5.2, 6.1, 0, 2.5, 'door'), (5.25, 6.0, 3.5, 5.3, 'shut'), (8.4, 9.6, 3.9, 5.5, 'shut'), (13, 15, 0, 2.5, 'door'), (13, 15, 3.8, 5.6, 'shut')],
    False: [(3.6, 3.98, 2.25, 3.5, 'shut')],
}


def street(T, art):
    P = PLAN[art]
    T.put(YY >= 0, 'sp_clearmorning', whole(np.interp(YY, [0, 14, 32], [2.4, 4.0, 7.4]), 4))
    s, z, h = wall_at(art)
    front = XX + .5 < P['van']
    if art:                                                                   # the far end of the street, where it turns
        T.put(box(44, 21, 63, 34), 'sp_limesun', whole(np.where(XX < 53, 3.0, 5.0), 2))
        T.put(box(44, 20, 63, 20), 'sp_tile', 5.0)
        T.put(box(44, 31, 63, 34), 'sp_ochrewall', whole(np.where(XX < 53, 3.6, 4.8), 2))
    for z0, name, step, band, high in HOUSES[art]:
        on = front & (z >= z0) & (h >= 0)
        T.put(on, 'sp_clearmorning', whole(np.interp(YY, [0, 14, 32], [2.4, 4.0, 7.4]), 4))
        on &= h < high
        lime = 1.0 * (vn(XX / 6.0, YY / 4.0, 1.0, 5) - .5)                    # uneven coats of lime
        T.put(on, name, whole(step + .5 * lime, 4))
        T.put(on & (h > high - .32), 'sp_tile', 5.4)
        T.put(on & (h <= high - .32) & (h > high - .75), 'sp_ochrewall', 4.8)
        T.put(on & (h < band), 'sp_ochrewall' if name == 'sp_limesun' else 'sp_limesun', whole((4.8 if name == 'sp_limesun' else 4.0) + .8 * lime, 2))
        T.put(on & (h < band) & (h + 1.0 / s >= band), 'sp_ochrewall', 5.8)
        T.put(on & (z < z0 + .35) & (z0 > 0), 'sp_ochrewall', 5.4)
    for z0, z1, h0, h1, kind in HOLES[art]:
        rim = 1.0 / s
        T.put(front & (z >= z0 - rim * z / 6) & (z <= z1 + rim * z / 6) & (h >= h0 - rim * (h0 > 0)) & (h <= h1 + rim), 'sp_ochrewall', 5.0)
        on = front & (z >= z0) & (z <= z1) & (h >= h0) & (h <= h1)
        far = z > (z0 + z1) / 2
        T.put(on, 'sp_shutter_green' if kind != 'dark' else 'sp_slate', whole(np.where(far, 3.8, 3.0) - .8 * (YY % 2) * (kind == 'shut'), 2))
        T.put(on & (h > h1 - 1.2 / s), 'sp_shutter_green', 1.4)


def stones(T, art):
    """The ground: a pavement of slabs along the wall, a kerb, then worn cobbles in uneven rows that grow toward us, with dark joints between them."""
    P = PLAN[art]
    s = np.maximum(YY + .5 - P['hor'], .4) / P['eye']
    z = FOCAL / s
    side = (XX + .5 - P['van']) / s                                           # metres to the right of us
    ground = (YY + .5 > P['hor']) & (side > -P['side'])
    T.put(ground, 'sp_drystone', 3.0)
    y = int(P['hor']) + 2
    k = 0
    while y < N:
        deep = max(1, min(4, int(round((y - P['hor']) / 7.5))))
        x, i = -int(_hash(k, 1, 31) * 6), 0
        while x < N:
            w = int(round((2.2 + 2.2 * _hash(i, k, 32)) * (.7 + (y - P['hor']) / 22.0)))
            w = max(2, w)
            v = 3.2 + .9 * (_hash(i, k, 33) - .5)
            c = ground & box(x, y, x + w - 1, y + deep - 1)
            T.put(c, 'sp_drystone', whole(v + .5 * (YY == y) * (deep > 1), 2))
            if deep > 1:                                                      # the joint at its right and the row below it
                T.put(c & (XX == x + w - 1), 'sp_drystone', v - .9)
                T.put(c & (YY == y + deep - 1) & (_hash(XX, k, 34) > .35), 'sp_drystone', v - .8)
            x, i = x + w, i + 1
        y, k = y + deep, k + 1
    walk = ground & (side < -P['kerb'] + (0 if art else -4.2)) & (YY > P['hor'] + 3)
    slab = np.floor(np.log(np.maximum(z, .1)) * 7)
    T.put(walk, 'sp_palestone', whole(4.3 + .5 * (_hash(slab, 1, 36) - .5), 2))
    T.put(walk & ~shifted(walk, -1, 0) & ~shifted(walk, 0, -1), 'sp_palestone', 5.6)


GROUND = ('sp_drystone', 'sp_palestone')


def shade(T, on, by=1.5):
    T.lift(on & T.isa(*GROUND), -by)


def wallshade(T, art):
    """The crown's shade on the wall at its left, and on the ground round the trunk: broken patches with light between them."""
    if art:
        d = np.hypot((XX - 33) / 9.0, (YY - 27) / 7.0)
        g = np.hypot((XX - 46) / 20.0, (YY - 53) / 4.6)
    else:
        d = np.hypot((XX - 45) / 17.0, (YY - 39 - .16 * (45 - XX)) / 10.0)
        g = np.hypot((XX - 56) / 18.0, (YY - 57) / 4.4)
    n = vn(XX / 3.4, YY / 2.6, 1.0, 47)
    edge = 53.5 - .05 * XX - 1.0 * ((XX > 22) & (XX < 40)) if art else 55.5 - .04 * XX - 1.0 * ((XX > 22) & (XX < 40))
    shade(T, YY > edge, 1.5)                                                  # the houses across the street, behind us
    if not art:
        T.lift((XX < 10) & T.isa('sp_limesun', 'sp_ochrewall', 'sp_shutter_green'), -3.0)      # the next house juts out: its side is in the shade
        T.put((XX == 10) & T.isa('sp_limesun'), 'sp_limesun', 6.6)
        eave = 0                                      # the eaves: tile ends, an ochre moulding and their shade on the wall
        T.put((XX > 9) & (YY <= eave), 'sp_tile', whole(4.2 + 1.6 * (XX % 3 == 0), 2))
        T.put((XX > 9) & (YY == eave + 1), 'sp_ochrewall', 4.6)
        T.put((XX > 9) & ((YY == eave + 2) | (YY == eave + 3)), 'sp_limesun', 2.8)
    on = tidy((d + .8 * (n - .5) < .9) & ((XX > 40) | (YY > 35) | art))
    if not art:
        on |= box(47, 28, 63, 41)                                             # whole behind the picker
    T.lift(on & T.isa('sp_limesun', 'sp_ochrewall'), -2.6)
    shade(T, (g + .8 * (vn(XX / 3.2, YY / 1.5, 1.0, 42) - .5) < .92) & (YY <= edge), 1.4)


# ---- orange trees
LEAF = [['ll....', '.lmm..', '..mmmd'], ['....ll', '..mml.', 'dmmm..'], ['.lllm.', 'mmmmmd'], ['.l', 'lm', 'lm', 'md', '.d'], ['l.', 'lm', 'mm', 'dm', 'd.'], ['lll...', '.mmmmd'], ['...lll', 'dmmmm.'], ['.l.', 'lmm', 'lmm', 'mmd', '.d.']]
FRUIT = [['.oq.', 'ooqo', 'Oooo', '.Oo.'], ['oqo', 'ooo', 'OoO'], ['oq', 'oo', 'O.'], ['.oq', 'Ooo', '.Oo']]
OINK = dict(o=('sp_orange', 5.0), q=('sp_orange', 7.4), O=('sp_orange', 3.0), l=('sp_orangeleaf', 6.0), s=('sp_orangeleaf', 3.0))
# where the fruit hangs: column, row, drawing; uneven, in twos and threes and alone, the most of it low at the sunny side
HANG = {
    True: [(39, 2, 1), (47, 5, 1), (52, 3, 2), (60, 1, 0), (57, 10, 1), (61, 12, 0), (59, 15, 3), (52, 16, 0), (47, 19, 2), (62, 22, 1), (54, 22, 3), (42, 7, 2)],
    False: [(59, 7, 1), (52, 4, 2), (49, 12, 1), (61, 14, 0), (55, 16, 3), (62, 25, 3), (61, 33, 0)],
}


def leaves(T, on, n, seed, low=2.2, high=4.8, sun=None):
    ys, xs = np.nonzero(on)
    for i in range(n):
        j = int(_hash(i, 1, seed) * len(xs))
        k = LEAF[int(_hash(i, 2, seed) * len(LEAF))]
        s = low + (high - low) * _hash(i, 3, seed) ** 1.5 + (0 if sun is None else sun(xs[j], ys[j]))
        T.sprite(k, xs[j] - 2, ys[j] + 1, dict(l=('sp_orangeleaf', s + 1.7), m=('sp_orangeleaf', s), d=('sp_orangeleaf', s - 1.2)))


def small_tree(T, x, foot, tall, seed):
    """An orange tree farther down the street: a thin stem, a round dark crown lit at the upper right, two or three dots of fruit."""
    r = tall * .30
    T.put(box(x, foot - tall * .5, x, foot), 'sp_bark', 2.6)
    cy = foot - tall * .68
    on = np.hypot((XX - x) / r, (YY - cy) / (r * 1.05)) + .5 * (vn(XX / 1.5, YY / 1.5, 1.0, seed) - .5) < 1
    T.put(on, 'sp_orangeleaf', whole(3.4 + 1.2 * (XX - x) / r - 1.4 * (YY - cy) / r, 2))
    for a, b, v in ((-.4, .2, 4.4), (.45, .5, 5.0), (.2, -.4, 5.6)):
        T.dot(x + a * r, cy + b * r, 'sp_orange', v)


def tree(T, art):
    P = PLAN[art]
    x, foot = P['trunk']
    T.put(poly([(x - 1, foot + 1), (x - .4, foot - 12), (x - 1, 14), (x + 2, 14), (x + 2, foot - 10), (x + 3, foot + 1)]), 'sp_bark', whole(3.0 + 1.0 * (XX - x) - 1.2 * (vn(XX, YY / 3.0, 1.0, 8) > .6), 2))
    on = np.zeros((N, N), bool)
    for cx, cy, a, b in P['crown']:
        on |= np.hypot((XX - cx) / a, (YY - cy) / b) + .34 * (vn(XX / 2.4, YY / 2.4, 1.0, 12) - .5) < 1
    if not art:
        on |= box(51, 22, 54, 26)                                             # no gap beside the picker's head
    T.put(on, 'sp_orangeleaf', whole(1.3 + 1.0 * (vn(XX, YY, 3.0, 8) - .5), 2))
    cx, cy, a, b = P['crown'][0]
    leaves(T, on, int(on.sum() / 6.5), 21, sun=lambda i, j: 1.0 * (i - cx) / a - 1.3 * (j - cy) / b)


def fruit(T, art):
    for i, (x, y, k) in enumerate(HANG[art]):
        r = FRUIT[k]
        T.sprite(r, x - 1, y + len(r), dict.fromkeys('oqO', ('sp_orangeleaf', .6)))        # the shade behind it
        T.sprite(r, x, y + len(r) - 1, OINK)
        q = LEAF[(i * 5 + 1) % len(LEAF)]                                     # a leaf hangs over a corner of it
        v = 2.8 + (i * 7 % 5) * .5
        T.sprite(q, x + (-3 if i % 2 else 1), y + (1 if i % 3 else 2), dict(l=('sp_orangeleaf', v + 1.6), m=('sp_orangeleaf', v), d=('sp_orangeleaf', v - 1)))


def ladder(T, art):
    """A light ladder that leans into the crown, seen aslant: two rails that draw together upward, the rungs a little slanting."""
    if art:
        a0, a1, b0, b1 = (31.0, 51.0), (41.0, 12.0), (37.0, 53.0), (45.0, 12.0)
    else:
        a0, a1, b0, b1 = (52.0, 54.0), (58.0, 20.0), (59.0, 55.0), (64.0, 20.0)
    long = a0[1] - a1[1]
    n = 9
    for k in range(1, n):
        t = k / n
        q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in ((a0, a1), (b0, b1))]
        if q[1][1] > PLAN[art]['a'][1] - 9:
            T.put(thick(q[0], q[1], .5, .5), 'sp_darkwood', 5.4)
    end = PLAN[art]['a'][1] - 13                                              # above the picker's waist the leaves hide it
    for (p0, p1), v in (((a0, a1), 6.4), ((b0, b1), 8.0)):
        for i in range(int(long) + 1):
            t = i / long
            if p0[1] + (p1[1] - p0[1]) * t < end:
                break
            T.dot(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t, 'sp_darkwood', v)


# ---- the pickers
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .7), S=('sp_skin', v - .8), n=('sp_skin', v + 1.0), m=('sp_skin', v - 1.8), c=('sp_skin', v - .8), d=('sp_skin', v - 1.6), e=('sp_hair', 0))


BINK = dict(skin(3.4), h=('sp_hair', .6), H=('sp_hair', 1.8))
AINK = dict(skin(6.8), h=('sp_steel', 6.6), H=('sp_steel', 5.0), r=('sp_cloth_plum', 5.0))
# the young picker by the crates, looking right
BHEAD = ['...hhhhh..',
         '..hhHhhhh.',
         '.hhhhHhhh.',
         '.hhHhhsss.',
         '..hhsssll.',
         '..hSsssel.',
         '..SSsssssn',
         '...ssssss.',
         '...sssssm.',
         '....ssss..',
         '....sss...']
# the older one on the ladder, grey hair tied at the back, looking right
AHEAD = ['..hhhh..',
         '.hhHhhh.',
         'hhhhsss.',
         'hHhsses.',
         'H.hssssn',
         'h..sssm.',
         '...sss..']


def limb(T, a, b, c, sleeve, cuff, hand, wide=1.6):
    """An arm from shoulder a over elbow b to wrist c: sleeve (ramp, step), cuff, hand; `hand` None hides it among leaves."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .7)
    T.put(on, name, v)
    up, low = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(up & (shifted(up, 1, 0) | shifted(up, -1, 0)), .5)
    T.lift(low & (shifted(low, 1, 0) | shifted(low, -1, 0)), -1.0)            # no lone dots down a slanting sleeve
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .3, c, wide * .75, wide * .75), *cuff)
    q = c + d * 1.9
    if hand:
        on = thick(q - d * .5, q + d * .4, wide * .7, wide * .65)
        T.put(on, *hand)
        T.lift(on & ~shifted(on, 0, 1), .6)
    return q


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v + .8 * (on & ~shifted(on, -1, 0)) - .8 * (on & ~shifted(on, 1, 0)) + .6 * (on & ~shifted(on, 0, 1)), 2))
    return on


def orange(T, x, y, turn=0, small=False):
    """An orange with a stalk end or a leaf that goes round as it rolls; (x, y) its left column and top row."""
    x, y = int(round(x)), int(round(y))
    r = ['oq', 'oo'] if small else ['.oq.', 'oooq', 'Oooo', '.OO.']
    if small == 3:
        r = ['.oq', 'ooo', 'OO.']
    T.sprite(r, x, y + len(r) - 1, OINK)
    if not small:
        for a, b, c in ([(2, -1, 'l'), (3, -1, 'l')], [(4, 1, 'l'), (4, 0, 'l')], [(1, 3, 's'), (2, 2, 's')], [(-1, 2, 'l'), (-1, 1, 'l')])[turn % 4]:
            T.dot(x + a, y + b, *OINK[c])


# the tale by pose. The picker on the ladder: reach (hand among the leaves), pull (an orange in the hand), over (above the bag), slip, gape (looks down), sorry (hand at the mouth)
A_AT = {0: 'pull', 2: 'over', 3: 'slip', 4: 'gape', 13: 'reach', 15: 'gape', 23: 'reach', 29: 'pull'}
# the picker by the crate: sort, look (up at the dog), laugh, lean (toward the fruit), take, lift, lay, press
B_AT = {0: 'sort', 1: 'sort2', 2: 'sort', 5: 'look', 16: 'grin', 17: 'laugh', 18: 'grin', 19: 'laugh', 20: 'grin', 22: 'lean', 24: 'take', 26: 'lift', 28: 'lay', 30: 'press', 31: 'sort'}


def picker_a(T, art, p):
    x, foot = PLAN[art]['a']
    at = at_pose(A_AT, p)
    down = at in ('gape', 'slip', 'over')
    vest, sleeve, cuff, hand = ('sp_cloth_yellow', 5.6), ('sp_cloth_plum', 3.4), ('sp_cloth_plum', 5.6), ('sp_skin', 6.8)
    # legs, one a rung higher than the other
    T.put(thick((x + 6.5, foot - 9), (x + 8.0, foot - 5), 1.7, 1.4) | thick((x + 8.0, foot - 5), (x + 7.4, foot - 2), 1.3, 1.1), 'sp_denim', 2.8)
    T.put(thick((x + 4.6, foot - 9), (x + 4.4, foot - 4), 1.8, 1.4) | thick((x + 4.4, foot - 4), (x + 3.8, foot - 1), 1.3, 1.1), 'sp_denim', 4.0)
    T.put(box(x + 6, foot - 1, x + 9, foot - 1), 'sp_darkwood', 1.6)
    T.put(box(x + 2, foot, x + 5, foot), 'sp_darkwood', 2.0)
    if at in ('reach', 'pull'):                                               # the far arm holds the rail or goes up
        limb(T, (x + 7, foot - 14.5), (x + 11, foot - 15), (x + 14, foot - 19), (sleeve[0], 2.8), cuff, None if at == 'reach' else hand, 1.3)
    else:
        limb(T, (x + 7, foot - 15), (x + 9, foot - 13), (x + 10, foot - 14), (sleeve[0], 2.4), cuff, hand, 1.3)
    if at == 'pull':
        orange(T, x + 14, foot - 23, small=3)
    body(T, [(x + 3, foot - 8), (x + 2.6, foot - 13), (x + 3.6, foot - 16), (x + 7.4, foot - 16), (x + 8.4, foot - 13), (x + 8.2, foot - 8)], *vest)
    # the bag at the hip, its strap over the shoulder
    T.put(thick((x + 6.4, foot - 15.5), (x + 2.0, foot - 10), .5, .5), 'sp_darkwood', 4.4)
    T.put(box(x - 1, foot - 10, x + 3, foot - 6), 'sp_shutter_green', whole(np.where(YY == foot - 10, 5.6, 4.0) - .8 * (XX < x), 2))
    T.dot(x, foot - 11, 'sp_orange', 5.6)
    T.dot(x + 1, foot - 11, 'sp_orange', 4.4)
    # the near arm
    if at in ('over', 'slip'):
        limb(T, (x + 4, foot - 14), (x + 1.5, foot - 14), (x - 1, foot - 14.5), sleeve, cuff, hand, 1.4)
        if at == 'over':
            orange(T, x - 5, foot - 15, small=3)
    elif at == 'gape':
        limb(T, (x + 4, foot - 14), (x + 2, foot - 12), (x - .5, foot - 13), sleeve, cuff, hand, 1.4)
    else:
        limb(T, (x + 4, foot - 14), (x + 2.6, foot - 11), (x + 3, foot - 9), sleeve, cuff, hand, 1.4)
    rows = [list(r) for r in AHEAD]
    if down:
        rows[3][5], rows[4][5] = 's', 'e'
        rows[4][5], rows[3][5] = 'e', 's'
    T.sprite([''.join(r) for r in rows], x + 2, foot - 16 + (1 if down else 0), AINK, flip=down)


def crate(T, x0, foot, wide, high, seed=0):
    """A slatted crate: dark gaps, a post at each end, the upper slat in the sun."""
    x1, top = x0 + wide - 1, foot - high + 1
    T.put(box(x0, top, x1, foot), 'sp_darkwood', 3.2)
    for k, y in enumerate(range(top, foot, 3)):
        T.put(box(x0, y, x1, y + 1), 'sp_darkwood', whole(np.where(YY == y, 7.0, 5.6) - .5 * k + .6 * (vn(XX / 4.0, YY * 0 + k, 1.0, seed) - .5), 2))
    for a in (x0, x1):
        T.put(box(a, top - 1, a, foot), 'sp_darkwood', 7.4 if a == x1 else 4.6)


# the oranges in the crate: column and row of each, from the back to the front, in three tones
LOAD = [(3, -3, 5.4), (6, -4, 5.8), (9, -3, 5.2), (0, -1, 5.0), (3, -1, 5.4), (6, -2, 5.0), (9, -1, 5.6)]


def load(T, x0, top):
    T.put(box(x0 + 1, top - 2, x0 + 11, top) | box(x0, top - 1, x0 + 11, top), 'sp_orange', 2.0)
    for dx, dy, v in LOAD:
        for b, row in enumerate(['.oq', 'ooo', 'Oo.']):
            for a, ch in enumerate(row):
                if ch != '.':
                    T.dot(x0 + dx + a, min(top, top + dy + b - 1), 'sp_orange', v + {'o': 0, 'q': 2.2, 'O': -1.6}[ch])
    T.dot(x0 + 5, top - 4, 'sp_orangeleaf', 5.4)
    T.dot(x0 + 4, top - 4, 'sp_orangeleaf', 4.0)
    T.dot(x0 + 11, top - 2, 'sp_orangeleaf', 5.0)


def picker_b(T, art, p):
    x, foot = PLAN[art]['b']
    at = at_pose(B_AT, p)
    shirt, dark, cuff, hand = ('sp_paint_blue', 5.6), ('sp_paint_blue', 4.0), ('sp_paint_blue', 7.6), ('sp_skin', 3.8)
    cx, top = x + 16, foot - 6                                                # the crate beside
    lean = {'lean': 2, 'take': 3, 'lift': 1, 'lay': 1, 'press': 1, 'laugh': -1}.get(at, 0)
    dip = 3 if at == 'take' else 0                                            # bends down so that the arm keeps its length
    T.put(thick((x + 4, foot - 5), (x + 11, foot - 5.5), 2.4, 2.0), 'sp_cloth_plum', 2.6)      # thigh, shin and shoe: on the knees, sitting on the heels
    T.put(box(x + 1, foot - 3, x + 12, foot - 1) | box(x + 9, foot - 5, x + 13, foot), 'sp_cloth_plum', whole(2.4 + .9 * (YY < foot - 5) - .8 * (YY > foot - 2), 2))
    T.put(box(x - 1, foot - 2, x + 3, foot), 'sp_darkwood', whole(3.4 - 1.4 * (YY == foot), 2))
    # far arm: rests on the crate's rim
    limb(T, (x + 9 + lean, foot - 13 + dip), (x + 11 + lean, foot - 9), (x + 15, foot - 9), dark, cuff, hand, 1.5)
    crate(T, cx, foot + 1, 13, 7, 3)
    load(T, cx, top + 1)
    body(T, [(x + 2, foot - 5), (x + 1.6, foot - 9), (x + 3 + lean, foot - 13 + dip), (x + 5 + lean, foot - 15 + dip), (x + 9 + lean, foot - 15 + dip), (x + 10.4 + lean, foot - 12 + dip), (x + 9.4 + lean * .5, foot - 5)], *shirt)
    # near arm
    sh = (x + 6 + lean, foot - 12.5 + dip)
    if at in ('sort', 'sort2', 'look', 'grin', 'laugh'):
        k = {'sort2': 1}.get(at, 0)
        if at == 'laugh':
            limb(T, sh, (x + 7, foot - 8), (x + 10, foot - 7), shirt, cuff, hand)
        else:
            limb(T, sh, (x + 9, foot - 8), (x + 15 + k, foot - 8.6 - k), shirt, cuff, hand)
    elif at == 'lean':
        limb(T, sh, (x + 9, foot - 7), (x + 11.5, foot - 1), shirt, cuff, hand)
    elif at == 'take':
        limb(T, sh, (x + 10, foot - 3.8), (x + 11.5, foot + 2.2), shirt, cuff, hand)
    elif at == 'lift':
        q = limb(T, sh, (x + 11, foot - 8), (x + 14, foot - 11), shirt, cuff, None)
        orange(T, q[0] - .4, q[1] - 2)
        T.put(thick(q - np.array((.8, -.6)), q - np.array((.2, -.8)), 1.1, 1.0), *hand)
    elif at == 'lay':
        q = limb(T, sh, (x + 12, foot - 11), (x + 17, foot - 12), shirt, cuff, None)
        orange(T, q[0] - .4, q[1] - .6)
        T.put(thick(q - np.array((.8, .4)), q - np.array((.2, .4)), 1.1, 1.0), *hand)
    elif at == 'press':
        limb(T, sh, (x + 12, foot - 10), (x + 17, foot - 9.6), shirt, cuff, hand)
    rows = [list(r) for r in BHEAD]
    if at in ('sort', 'sort2', 'lean', 'take', 'press', 'lay'):               # looks down
        rows[5][7], rows[6][7] = 's', 'e'
    if at == 'laugh':
        rows[5][7], rows[5][6] = 'd', 'd'
        rows[8][8], rows[8][7], rows[7][8] = 'm', 'm', 'c'
    if at == 'grin':
        rows[8][7], rows[7][8] = 'm', 'c'
    T.sprite([''.join(r) for r in rows], x + 3 + lean, foot - 15 + dip + (1 if at in ('take', 'lean') else 0) - (1 if at == 'laugh' else 0), BINK)


DINK = dict(w=('sp_cloth_white', 8.4), W=('sp_cloth_white', 5.4), f=('sp_cloth_white', 4.0), b=('sp_hair', .8), e=('sp_hair', 2.4), t=('sp_dog', 4.8), k=('sp_hair', 0), n=('sp_hair', 0), c=('sp_paint_blue', 4.0), p=('sp_flesh', 5.6), x=('sp_flesh', 1.8), S=('sp_dog', 1.8), **OINK)
# the dog: left column, rows over the ground, drawing
HOME = 44
DOG_AT = {0: (44, 0, 'up'), 1: (44, 0, 'wag'), 2: (44, 0, 'up'), 3: (44, 0, 'level'), 5: (43, 0, 'crouch'), 7: (38, 1, 'run1'), 8: (32, 0, 'run2'), 9: (26, 1, 'run1'), 10: (20, 0, 'run2'), 11: (15, 0, 'catch'),
          12: (15, 0, 'proud'), 14: (15, 0, 'bite'), 16: (15, 0, 'sour'), 17: (15, 0, 'sour2'), 18: (15, 0, 'sour'), 19: (17, 0, 'wipe'), 20: (17, 0, 'wipe2'), 21: (20, 0, 'back'), 22: (20, 0, 'stare'),
          23: (25, 0, 'back'), 24: (25, 0, 'stare'), 25: (30, 0, 'back'), 26: (30, 0, 'stare'), 27: (35, 0, 'back'), 28: (35, 0, 'stare'), 29: (40, 0, 'back'), 30: (40, 0, 'stare'), 31: (44, 0, 'level')}
# the fruit on its way from the ladder: column and row of its upper left pixel, how it is turned; rows count from the dog's ground
FALL = {True: {3: (27, -45, 3), 4: (26, -24, 3), 5: (24, -8, 3), 6: (21, -10, 0), 7: (18, -4, 1), 8: (16, -6, 2), 9: (14, -3, 3), 10: (13, -3, 0)},
        False: {3: (47, -32, 3), 4: (44, -18, 3), 5: (37, -5, 3), 6: (31, -10, 0), 7: (26, -4, 1), 8: (21, -6, 2), 9: (16, -3, 3), 10: (13, -3, 0)}}


def dog(T, art, p):
    foot = PLAN[art]['dog']
    x, up, kind = at_pose(DOG_AT, p)
    shade(T, box(x + 1, foot, x + 15, foot + 1) & ~((YY == foot + 1) & ((XX < x + 3) | (XX > x + 13))), 1.6)
    A = Tones()
    A.sprite(DOG[kind], x, foot - up, DINK)
    w = A.isa('sp_cloth_white') & (A.step > 8)
    A.lift(w & ~shifted(A.step >= 0, 0, 1), .8)                               # light from above and the right
    A.lift(w & (YY > foot - 5), -.8)
    on = A.step >= 0
    for i, name in enumerate(A.names):
        m = on & (A.name == i)
        T.put(m, name, A.step)


def rolling(T, art, p):
    foot = PLAN[art]['dog']
    if p in FALL[art]:
        x, y, turn = FALL[art][p]
        orange(T, x, foot + y, turn, small=3 if p < 5 else False)
        if p >= 7:
            shade(T, box(x, foot + 1, x + 3, foot + 1), 1.4)
    elif p == 16:
        orange(T, 13, foot - 5, 3)
    elif 17 <= p < 26:
        orange(T, 13, foot - 3, 0)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        street(T, art)
        stones(T, art)
        if art:
            small_tree(T, 46, 39, 14, 3)
            small_tree(T, 58, 36, 8, 5)
            crate(T, 56, 48, 11, 6, 9)                                        # one that is full already, by the trunk
            load(T, 56, 43)
        wallshade(T, art)
        tree(T, art)
        fruit(T, art)
        ladder(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    T = still(art)
    picker_a(T, art, p)
    picker_b(T, art, p)
    if p in FALL[art] and p < 5:
        rolling(T, art, p)
        dog(T, art, p)
    else:
        dog(T, art, p)
        rolling(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'orange harvest')


if __name__ == '__main__':
    skies = {'whitewash': [(y, pk.shade('sp_whitewash', s)) for y, s in ((4, 3.8), (24, 4.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
