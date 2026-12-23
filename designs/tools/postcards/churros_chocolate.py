"""churros-chocolate: before dawn at a small Madrid counter a forgotten churro drips, and a friend's cup is there in time; Spain, for 18 February 2028, on a 64x64 LED panel.

The picture. A snug counter seen from the cook's side. In front stands a wide pan of hot oil with a coil of ridged dough in it, golden; beyond it two guests lean on dark wood, each with a thick cup of chocolate, and a plate of churros lies on the near side of it. Behind them a big window, blue with the last of the night, steamed over from below; two coats on brass hooks; one opal globe that warms the plaster.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The guest in red lifts a churro out of the cup. The cook slides two long sticks under the coil; the guest turns to look, and the coil is taken away. The churro is forgotten, off to one side, over bare wood. The cook presses the next dough into the oil, round and round. A slow thick drop gathers at the churro's end. The friend in plum sees it, slides a cup of their own along the counter, catches the drop, draws the cup back and drinks it with a straight face. The guest turns round, looks at a clean counter, looks at the friend, bites.

How the loop closes. The guest eats the churro in two bites, takes the top one from the plate and dips it: that is the churro of the first frame. The cook's hand lays another on the plate, cut from the coil that has just left. The new dough goes from pale to golden while all this happens, and is the coil of the first frame.

The face. Clock and date stand on the dark sky in the window. Nothing changes at x 10-54 above row 28; the heads begin on row 29. In the art the people stand sixteen rows higher, there is a second coat, and the whole pan is in view; on the face the panel's edge cuts its lower rim.

Facts, from written sources (Madrid's tourist office and Spanish food writers on churros and porras; a history of Madrid's chocolate houses). Dough pressed into the oil as one big spiral and cut with scissors gives porras, the thicker sort; churros proper are often tied as loops. The plan's line calls the coil churros, and so does this design. Drinking chocolate here is thick and comes in a china cup.

Sizes. About 50 px to the metre at the guests: heads 12 rows for 0.24 m. The cups are 8 px across, 0.16 m, twice their true size, and a churro is 12 px, 0.24 m, so that the drop can be followed. The pan is 35 px across, nearer to us.

Where it departs from them. No source was found for the two sticks, for the size of the coil or for a counter open before dawn; the first two are drawn from general knowledge and the hour is the plan's. The scissors are left out, since the cutting happens off the picture. The guests sit closer to the pan than a real counter would let them; a steel edge stands between. The street outside is not a certain street.

Set here: the ramps sp_fryoil and sp_honeywall; `coil` and `spiral` (a coil in perspective that can grow along its own length), `tip`, `pan`, `bubbles`, `cup`, `churro`, `stick`, `plate`, `coat`, `window`, `steam`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'churros-chocolate'
FRAMES, SPEED = 48, 200
META = {"title": "Churros and Chocolate", "category": "creative",
        "description": "Before dawn at a small Madrid counter a coil of dough turns golden in the oil. One guest watches the cook and forgets the churro in their hand; a slow drop of chocolate gathers, and a friend's cup slides in just in time. "
                       "#madrid #churros #pixelart"}
# the series' light text pair, for a dark window
TEXT = ('#FFF8EA', '#FFDD98')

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
    'sp_fryoil': pk.make_ramp(['#2A1620', '#5E3020', '#94561E', '#C4862C', '#ECC070', '#FFF0C0']),
    'sp_honeywall': pk.make_ramp(['#3A2034', '#64383A', '#945C3E', '#C08A4E', '#E6BE7E', '#FFEBBE']),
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
FINE = ('sp_clearmorning', 'sp_lowsun', 'sp_dusk', 'sp_beforedawn', 'sp_greenswell', 'sp_limesun', 'sp_honeywall', 'sp_bluedusk', 'sp_pinkdusk', 'sp_paleday', 'sp_rosedusk', 'sp_pearl', 'sp_mist',
        'sp_sunrise', 'sp_night', 'sp_bluehour', 'sp_morning', 'sp_late', 'sp_overcast', 'sp_river', 'sp_blackwater', 'sp_ice', 'sp_foam', 'sp_citywater', 'sp_snow', 'sp_snowshade', 'sp_rime',
        'sp_alpen', 'sp_cloudsea', 'sp_slate', 'sp_stormsea', 'sp_spray', 'sp_mediterranean', 'sp_greenwater')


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


# ---- the plan of each version. b: the row the heads begin on, c: the back edge of the counter, pan: middle and half axes of the pan, win: the window
PLAN = {True: dict(b=13, c=36, pan=(17, 53, 17.6, 10.4), win=(16, 0, 45, 32), lamp=(52, 5), plate=(52, 54)),
        False: dict(b=29, c=45, pan=(17, 57, 17.6, 9.4), win=(9, 0, 55, 41), lamp=(60, 8), plate=(52, 58))}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the room
def wall(T, art):
    """Honey plaster by the light of one opal globe, green tiles below."""
    P = PLAN[art]
    lx, ly = P['lamp']
    r = np.hypot((XX - lx) * .9, YY - ly)
    T.put(YY >= 0, 'sp_honeywall', whole(1.2 + 3.9 * np.clip(1.3 - r / 44.0, 0, 1) - 2.3 * (XX < 16) + .5 * (vn(XX / 7.0, YY / 5.0, 1.0, 4) - .5), 4))
    low = P['b'] + 13
    T.put((YY >= low) & (XX < 16), 'sp_shutter_green', whole(2.6 - .8 * ((XX % 5 == 1) | ((YY - low) % 4 == 3)), 2))
    T.put((YY == low) & (XX < 16), 'sp_shutter_green', 4.6)


def window(im, art):
    """The street before dawn behind steamed glass: roofs, one lit room, a lamp; mist from the sill upward with runs of water in it."""
    x0, y0, x1, y1 = PLAN[art]['win']
    T = Tones()
    stops = ((0, 1.2), (10, 2.0), (22, 3.6), (34, 5.4)) if art else ((0, .7), (12, 1.7), (25, 3.3), (30, 4.8), (38, 6.0))
    T.put(box(x0, y0, x1, y1), 'sp_beforedawn', sky_steps(stops, YY))
    h = 12 if art else 27                                                     # the roofs across the street
    for a, b, top, v in ROOFS[art]:
        T.put(box(a, h + top, b, y1), 'sp_slateroof', whole(v + .5 * (YY == h + top) * 2, 2))
    for x, y, w in LIT[art]:
        T.put(box(x, h + y, x + w - 1, h + y + 2), 'sp_window', 5.4)
    T.lay(im)
    fog = colours('sp_mist', np.full((N, N), 1.8))
    line = y1 - (15 if art else 12) + 3.0 * (vn(XX / 6.0, XX * 0, 1.0, 9) - .5) * 2
    a = np.clip((YY - line) / 9.0, 0, .62)
    for x, top, n in RUNS[art]:                                               # drops that ran down and left a clear line
        for j in range(n):
            a[top + j, x] *= .3 + .5 * (j / n)
    a = np.where(box(x0, y0, x1, y1), np.round(a * 10) / 10, 0)[..., None]
    im[:] = im * (1 - a) + fog * a


ROOFS = {True: [(16, 20, 2, 1.4), (21, 30, -1, 2.0), (31, 38, 3, 1.6), (39, 45, 0, 2.2)], False: [(9, 17, 3, 1.6), (18, 29, 1, 2.2), (30, 42, 4, 1.8), (43, 55, 2, 2.2)]}
LIT = {True: [(33, 3, 2)], False: [(11, 5, 2)]}
RUNS = {True: [(30, 22, 8), (38, 20, 7), (40, 25, 8), (44, 19, 12)], False: [(12, 35, 7), (28, 31, 8), (40, 32, 6), (47, 34, 8)]}


def frame(T, art):
    x0, y0, x1, y1 = PLAN[art]['win']
    for a in (x0 - 2, x1 + 1):
        T.put(box(a, 0, a + 1, y1 + 1), 'sp_darkwood', whole(3.8 - 1.2 * (XX == a + (a < x0)), 2))
    T.put(box(x0 - 3, y1 + 1, x1 + 3, y1 + 3), 'sp_darkwood', whole(6.6 - 2.2 * (YY == y1 + 2), 2))


def lamp(T, art):
    """An opal globe on a short brass rod."""
    x, y = PLAN[art]['lamp']
    T.put(box(x, 0, x, y - 3), 'sp_copper', 5.0)
    r = np.hypot(XX - x, YY - y)
    T.put(r < 3.4, 'sp_globelamp', whole(9.2 - .5 * r + .4 * (YY < y), 2))


COAT = {  # l lit, m, d folds; o the lining at the open front; b a button; s cuffs; k the hook
    'long': ['....kk....',
             '....cc....',
             '...lcCd...',
             '..lmcCmd..',
             '.lmmcCmmd.',
             '.lmmoommd.',
             'lmdmommdmd',
             'lmdmobmdmd',
             'lmdmommdmd',
             'lmdmommdmd',
             'lmdmobmdmd',
             'lmdmommdmd',
             'lmdmommdmd',
             'lmdmobmdmd',
             'sslmommdss',
             '..lmomdd..',
             '..lmomdm..',
             '..lmomdm..',
             '..mmomdm..',
             '..dddddd..'],
    'short': ['..kk...',
              '..cC...',
              '.lcCm..',
              'lmmomd.',
              'lmmommd',
              'ldmomdd',
              'ldmbmdd',
              'ldmomdd',
              'ldmomdd',
              'ldmbmdd',
              'ssmomss',
              '.ddddd.']}


def coat(T, kind, x, top, name, v, collar):
    k = {c: (name, v + d) for c, d in dict(l=1.2, m=0, d=-1.2, o=-2.4, s=-1.8, b=1.4).items()}
    k.update(k=('sp_copper', 7.0), c=collar, C=(collar[0], collar[1] - 1.4))
    T.sprite(COAT[kind], x, top + len(COAT[kind]) - 1, k)


def coats(T, art):
    """Two coats on brass hooks, one long and one short, sleeves empty and hanging flat."""
    top = 4 if art else 8
    T.put(box(0, top - 1, 13 if art else 6, top), 'sp_darkwood', whole(4.6 - 1.4 * (YY == top), 2))
    if art:
        coat(T, 'long', -2, top, 'sp_paint_blue', 3.6, ('sp_cloth_white', 5.0))
        coat(T, 'short', 8, top, 'sp_cloth_yellow', 3.4, ('sp_cloth_rust', 4.4))
    else:
        coat(T, 'long', -3, top, 'sp_paint_blue', 3.6, ('sp_cloth_white', 5.0))


def counter(T, art):
    """A dark wooden counter round a steel bay for the fryer."""
    P = PLAN[art]
    c = P['c']
    cx, cy, a, b = P['pan']
    T.put(YY >= c, 'sp_floorboard', whole((2.0 if art else 1.7) + 1.2 * np.clip(1 - np.hypot(XX - 48, (YY - c - 6) * 1.6) / 22.0, 0, 1) - .7 * (vn(XX / 9.0, YY * 1.0, 1.0, 6) > .66), 2))
    T.put(YY == c, 'sp_floorboard', 6.4)
    top = c + 7
    bay = (YY >= top) & (XX <= 36 + (YY - top) * .18)
    T.put(bay, 'sp_steel', whole(1.6 - .5 * (YY > cy + 3), 2))
    T.put(bay & ~shifted(bay, 0, 1), 'sp_steel', 5.4)
    T.put(bay & ~shifted(bay, -1, 0), 'sp_steel', 5.0)


# ---- the pan and the coil
TURNS = {True: 2.9, False: 2.6}


def ell(art, grow=0.0, dy=0.0, dx=0.0):
    cx, cy, a, b = PLAN[art]['pan']
    return (XX - cx - dx) / (a + grow), (YY - cy - dy) / (b + grow)


def pan(T, art, p):
    u, v = ell(art)
    r = np.hypot(u, v)
    u2, v2 = ell(art, dy=2)
    T.put(np.hypot(u2, v2) <= 1, 'sp_steel', whole(2.8 + 1.2 * u2, 2))
    T.put(r <= 1, 'sp_steel', whole(4.8 - 1.6 * v - 1.0 * u, 2))                             # the rim, lit at the back
    ui, vi = ell(art, -1.7)
    q = np.hypot(ui, vi)
    T.put(q <= 1, 'sp_fryoil', whole(2.2 + 1.0 * np.clip(vi + .3, -.5, 1) + .5 * (vn(XX / 4.0, YY / 2.0, 1.0, 3) - .5) - 1.4 * (vi < -.8), 2))
    return q


def spiral(art, dx=0.0, dy=0.0):
    """For every pixel its place in the coil: how far along (in turns from the middle) and where across the strand (0..1)."""
    cx, cy, a, b = PLAN[art]['pan']
    u, v = (XX - cx - dx) / (a - 2.2), (YY - cy - dy) / (b - 1.7)
    r = np.hypot(u, v) * TURNS[art]
    th = (np.arctan2(v, u) / (2 * np.pi) + .25) % 1.0
    k = np.floor(r - th + .5)
    along = k + th
    return along, r - along + .5


def coil(T, art, tone, grown=9.0, dx=0, dy=0):
    """The coil of ridged dough on ramp sp_churro: `tone` pale (8.6) to golden (6); `grown` turns of it are there."""
    along, q = spiral(art, dx, dy)
    on = (along >= .12) & (along <= min(grown, TURNS[art] - .5)) & (q >= .1) & (q <= .82)
    side = np.abs(XX - PLAN[art]['pan'][0] - dx) / PLAN[art]['pan'][2]
    s = tone + np.where((q > .38) & (q < .56) & (side > .25), -1.5, 0)            # the groove between two ridges
    s = s + 1.3 * (on & ~shifted(on, 0, 1)) - 1.7 * (on & ~shifted(on, 0, -1))
    T.put(on, 'sp_churro', whole(s, 2))
    return on


def tip(art, along):
    """Where the coil's end lies."""
    cx, cy, a, b = PLAN[art]['pan']
    an = (along - .25) * 2 * np.pi
    return cx + (a - 2.2) * along / TURNS[art] * np.cos(an), cy + (b - 1.7) * along / TURNS[art] * np.sin(an)


def bubbles(T, art, p, on, q):
    """Froth along the dough: each bubble stays four poses and comes twice a loop."""
    near = (q <= 1) & ~on & (shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1))
    phase = np.floor(_hash(XX, YY, 3) * 8)
    T.lift(near & (((p // 2 + phase) % 8) < 3), 2.2)
    T.lift(near & (((p // 2 + phase) % 8) >= 3), .8)


# ---- people. s skin, S its shade, l lit; h, H hair; e eye; n nose; m mouth; c its corner; d a shut eye
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .7), S=('sp_skin', v - .8), n=('sp_skin', v + 1.0), m=('sp_skin', v - (2.2 if v > 6 else 1.7)), c=('sp_skin', v - .8), d=('sp_skin', v - 1.6), e=('sp_hair', 0))


AINK = dict(skin(7.4), h=('sp_cloth_rust', 2.2), H=('sp_cloth_rust', 3.0))
BINK = dict(skin(3.7), h=('sp_hair', 1.0), H=('sp_hair', 2.4), g=('sp_hair', 1.8), l=('sp_skin', 4.7), n=('sp_skin', 4.9))
AHEAD = ['...hhhhh...',
         '..hhHHhhh..',
         '.hhHhhhhhh.',
         '.hHhhhhsss.',
         '.hhhhhsssl.',
         '.hhhhsssel.',
         '.hhhSsssssn',
         '.hhhsssssS.',
         '.hhhssssss.',
         '..hhssssss.',
         '....sssss..',
         '....sss....']
BHEAD = ['....hhhhh..',
         '..hhhHhhhh.',
         '.hhhhhhhhh.',
         '.hHhhhssss.',
         '.hggsssssl.',
         '.gggSsssel.',
         '..gSssssssn',
         '...Sssssss.',
         '...sssssss.',
         '...sssssll.',
         '....sssss..',
         '....SSss...']


def head(T, rows, ink, x, y, eye='on', mood='flat', left=False):
    """A head in profile with its first row at y. Eye: on, down, up, shut; mood: flat, glad, gape, chew."""
    r = [list(q) for q in rows]
    if eye == 'down':
        r[5][8], r[6][8] = 'd', 'e'
    elif eye == 'up':
        r[5][8], r[4][8] = 's', 'e'
    elif eye == 'shut':
        r[5][8] = 'd'
    if mood == 'glad':
        r[8][9], r[8][8], r[7][7] = 'm', 'm', 'c'
    elif mood == 'gape':
        r[8][9], r[9][9], r[8][8] = 'd', 'd', 'c'
    elif mood == 'chew':
        r[8][9], r[8][7] = 'c', 'l'
    else:
        r[8][9] = 'm'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)


def limb(T, a, b, c, sleeve, cuff, hand, wide=1.9):
    """An arm from shoulder a over elbow b to wrist c: sleeve, cuff and hand, each (ramp, step). Returns the middle of the hand."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .7)
    T.lift(on & ~shifted(on, 0, -1), -.9)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .8, c, wide * .8, wide * .8), *cuff)
    q = c + d * 2.2
    if hand:
        on = thick(q - d * .5, q + d * .5, 1.4, 1.3)
        T.put(on, *hand)
        T.lift(on & ~shifted(on, 0, 1), .7)
    return q


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .7 * (on & (~shifted(on, -1, 0) | ~shifted(on, 1, 0))) + .7 * (on & ~shifted(on, 0, 1)), 2))
    return on


LEAN = .2


def churro(T, x, y, n, choc=4, lean=LEAN, cut=99):
    """A ridged churro, four columns wide, that hangs from (x, y), n rows long; the last `choc` rows are in chocolate; nothing below row `cut`."""
    for j in range(n):
        k = int(round(x + lean * j))
        if y + j > cut:
            break
        for i, v in ((-1, 7.6), (0, 4.4), (1, 6.8), (2, 3.6)):
            if j in (0, n - 1) and i in (-1, 2):
                continue
            if choc and j >= n - choc + (i == 0) - (i == 2):
                T.dot(k + i, y + j, 'sp_chocolate', {-1: 5.6, 0: 2.6, 1: 4.0, 2: 1.8}[i])
            else:
                T.dot(k + i, y + j, 'sp_churro', 9.6 if (i, j % 6) in ((-1, 4), (1, 2)) else v)


CUP = ['.wwwwww.',
       'wccccccW',
       'wwwwwwWW',
       'wwwwwwWv',
       '.wwwwWv.',
       '..vvvv..']
SIP = ['....www.',
       '..wwwwww',
       '.wwwwwww',
       'wwwwwwW.',
       'WwwwwW..',
       '.vWWv...']


def cup(T, x, foot, name, v, ear, rows=CUP, full=True):
    """A thick cup, eight columns, its ear on the left (-1) or right (1)."""
    k = dict(w=(name, v), W=(name, v - 1.4), v=(name, v - 2.6), c=('sp_chocolate', 4.0 if full else 1.6))
    e = x - 2 if ear < 0 else x + 8
    for i, j in ((e, -4), (e + (0 if ear < 0 else 1), -3), (e, -2)) if ear > 0 else ((e + 1, -4), (e, -3), (e + 1, -2)):
        T.dot(i, foot + j, name, v - .8)
    T.sprite(rows, x, foot, k)
    if rows is CUP and full:
        T.dot(x + 2, foot - 4, 'sp_chocolate', 6.4)


# ---- the tale by pose
# A, who dips. What the hand does; view, eye, mood; rows of churro and rows in chocolate
A_AT = {0: ('hold', 'r', 'down', 'glad', 12, 4), 2: ('hold', 'l', 'down', 'flat', 12, 4), 4: ('hold', 'l', 'down', 'gape', 12, 4), 6: ('out1', 'l', 'down', 'gape', 12, 4), 7: ('out2', 'l', 'down', 'gape', 12, 4), 8: ('out3', 'l', 'down', 'gape', 12, 4),
        12: ('out3', 'l', 'down', 'glad', 12, 4), 16: ('back', 'l', 'down', 'glad', 12, 4), 20: ('back', 'r', 'on', 'flat', 12, 4), 21: ('back', 'r', 'down', 'flat', 12, 4), 22: ('back', 'r', 'on', 'glad', 12, 4),
        23: ('bite', 'r', 'shut', 'flat', 9, 0), 24: ('low', 'r', 'on', 'chew', 7, 0), 25: ('bite', 'r', 'shut', 'flat', 6, 0), 26: ('reach', 'r', 'down', 'chew', 0, 0), 27: ('take', 'r', 'down', 'glad', 0, 0),
        28: ('lift', 'r', 'down', 'flat', 12, 0), 29: ('dip', 'r', 'down', 'flat', 12, 0), 31: ('rise', 'r', 'down', 'glad', 12, 4)}
BEND = {('reach', True): (6, 4), ('take', True): (8, 5), ('reach', False): (5, 0), ('take', False): (7, 1)}
AHAND = dict(hold=(0, 0), out1=(3, 0), out2=(5, -1), out3=(7, -2), low=(1, 3), lift=(2, -1), dip=(0, 5), rise=(0, 2), back=(4, -1))
# B, who saves: the cup's column against its place, how it stands (table, mid, sip), eye, mood
B_AT = {0: (0, 'table', 'on', 'flat'), 8: (0, 'table', 'down', 'flat'), 9: (0, 'table', 'down', 'gape'), 10: (-3, 'table', 'down', 'flat'), 11: (-6, 'table', 'down', 'flat'), 12: (-9, 'table', 'down', 'flat'), 15: (-4, 'table', 'down', 'flat'),
        17: (0, 'table', 'on', 'flat'), 18: (0, 'mid', 'on', 'flat'), 19: (0, 'sip', 'shut', 'flat'), 22: (0, 'mid', 'up', 'flat'), 23: (0, 'table', 'up', 'flat'), 26: (0, 'table', 'on', 'flat'), 29: (0, 'table', 'on', 'glad')}
DROP = {9: 1, 10: 2, 12: 3}                                                # rows of the drop that hangs from the end; it lets go at 14
RED, REDCUFF = ('sp_cloth_red', 4.0), ('sp_cloth_red', 8.0)


def fist(T, x, y, name, v):
    q = thick((x - .8, y + .6), (x + .4, y), 1.5, 1.4)
    T.put(q, name, v)
    T.lift(q & ~shifted(q, 0, 1), .7)
    T.lift(q & ~shifted(q, 0, -1), -.9)


def guest_a(T, art, p, part):
    P = PLAN[art]
    b, c = P['b'], P['c']
    at, view, eye, mood, n, choc = at_pose(A_AT, p)
    u, w = BEND.get((at, art), (0, 0))                                               # leaning over the table, so that the arm keeps its length
    if part == 'body':
        body(T, [(14 + u * .7, b + 13 + w * .6), (17 + u, b + 11.5 + w), (24 + u, b + 11.5 + w), (28 + u, b + 13.5 + w), (31.6 + u * .6, c + .5), (12, c + .5), (12.6 + u * .4, b + 16 + w * .5)], 'sp_cloth_red', 4.2)
        T.put(box(19 + u, b + 12 + w, 23 + u, b + 12 + w), 'sp_cloth_red', 7.6)
        head(T, AHEAD, AINK, 17 + u if view == 'r' else 15, b + w, eye, mood, left=view == 'l')
        return
    sh = (26 + u, b + 15 + w)
    if at in ('reach', 'take'):
        x, y = P['plate'][0] - (6 if at == 'take' else 9), P['plate'][1] - (6 if at == 'take' else 9)
        limb(T, sh, (36.4 + u * .2, c + .6 if art else c - .6), (x - 2.4, y - 1.4), RED, REDCUFF, ('sp_skin', 7.0))
        return
    if at == 'bite':                                                          # the end is at the lips, the fist before the chin, the rest slants down past it
        for k, v in ((2, 3.8), (1, 6.6), (0, 4.8)):
            T.put(thick((28.4 + .7 * k, b + 9.2 - .6 * k), (28.4 + .7 * k + .7 * n, b + 9.2 - .6 * k + .8 * n), .6, .6), 'sp_churro', v)
        limb(T, sh, (31, c - 3), (31, b + 14), RED, REDCUFF, None)
        fist(T, 31, b + 11, 'sp_skin', 7.0)
        return
    dx, dy = AHAND[at]
    hx, hy = 33 + dx, c - 14 + dy
    churro(T, hx, hy - 1, n, choc, cut=c + 1 if at == 'dip' else 99)
    limb(T, sh, (30 + dx * .3, c - 3.0), (hx - 3.0, hy + 4.4), RED, REDCUFF, None)
    fist(T, hx - 1.6, hy + 1.6, 'sp_skin', 7.0)
    if n:
        T.dot(hx, hy + 1, 'sp_skin', 7.6)                                     # the thumb in front
        T.dot(hx, hy + 2, 'sp_skin', 6.4)
    ex, ey = int(round(hx + LEAN * (n - 1))), hy - 1 + n
    k = at_pose(DROP, p) if 9 <= p < 14 else 0
    for i in range(k):
        T.dot(ex, ey + i, 'sp_chocolate', 3.0)
        if i == k - 1 and k > 1:
            T.dot(ex + 1, ey + i, 'sp_chocolate', 4.6)
    if p == 14:
        T.put(box(ex, c - 1, ex + 1, c), 'sp_chocolate', 3.0)


def guest_b(T, art, p, part):
    P = PLAN[art]
    b, c = P['b'], P['c']
    dx, at, eye, mood = at_pose(B_AT, p)
    sleeve, cuff, hand = ('sp_cloth_plum', 3.6), ('sp_cloth_yellow', 5.6), ('sp_skin', 4.0)
    teal = ('sp_cloth_teal', 6.0, 1)
    if part == 'body':
        body(T, [(48, b + 14.5), (51, b + 12), (59, b + 11.5), (63, b + 13), (65, b + 16), (65, c + .5), (47, c + .5)], 'sp_cloth_plum', 4.0)
        T.put(box(53, b + 12, 58, b + 12), 'sp_cloth_plum', 6.4)
        head(T, BHEAD, BINK, 50, b, eye, mood, left=True)
        return
    x = 47 + dx
    if at == 'table':
        cup(T, x, c + 5, *teal)
        limb(T, (57, b + 16), (60.5 + dx * .4, c + 1), (x + 12.0, c + 2.0), sleeve, cuff, hand)
    elif at == 'mid':
        cup(T, 44, b + 18, *teal)
        limb(T, (58, b + 17), (62, c + 1), (56.6, b + 17.4), sleeve, cuff, hand)
    else:
        cup(T, 43, b + 12, *teal, rows=SIP)
        limb(T, (58, b + 17), (59 if art else 58, c + 1), (53.0, b + 13.4) if art else (53.6, b + 12.4), sleeve, cuff, hand)


# ---- the plate, the cook
def stick(T, x, y, k):
    """One of the churros on the plate, twelve columns long, seen from the side."""
    for i in range(12):
        yy = y + (1, 0, 0)[k] * (i > 5) - (0, 0, 1)[k] * (i > 6)
        for j, v in ((0, 7.6), (1, 5.0), (2, 3.2)):
            if not (i in (0, 11) and j == 2):
                T.dot(x + i, yy + j, 'sp_churro', 9.6 if (i * 5 + j * 3 + k) % 13 == 0 and j < 2 else v - .3 * (k == 0))


PILE = [(-6, 0), (-5, -2), (-6, -4)]


def plate(T, art, p):
    x, y = PLAN[art]['plate']
    T.put(np.hypot((XX - x) / 9.8, (YY - y - 1) / 4.1) <= 1, 'sp_floorboard', 2.0)
    r = np.hypot((XX - x) / 9.6, (YY - y) / 3.9)
    T.put(r <= 1, 'sp_cloth_white', whole(5.0 - 1.2 * (r < .7) + .8 * (YY < y - 2), 2))
    for k in range(3 if p < 28 or p > 29 else 2):
        stick(T, x + PILE[k][0], y + PILE[k][1], k)
    # the cook's hand with the next one, cut from the coil that has just left
    if 29 <= p <= 31:
        gx, gy = {29: (3, 7), 30: (0, 0), 31: (5, 9)}[p]
        hx, hy = x + 5 + gx, y - 3 + gy
        if p == 29:
            stick(T, x - 6 + gx, y - 4 + gy, 2)
        limb(T, (72, hy + 16), (69, hy + 12), (hx + 2.4, hy + 4), ('sp_cloth_white', 4.4), ('sp_paint_blue', 5.0), None, 2.2)
        fist(T, hx + .6, hy + .4, 'sp_skin', 5.6)


# the coil's way out: shift by pose; how much of the next one is there; its colour from pale to golden
OUT = {True: {3: (1, 3), 4: (-3, 6), 5: (-9, 9), 6: (-15, 13), 7: (-21, 16), 8: (-27, 21)}, False: {3: (0, 1), 4: (2, 4), 5: (-4, 6), 6: (-10, 9), 7: (-16, 12), 8: (-22, 17)}}


def cooking(T, art, p):
    q = pan(T, art, p)
    cx, cy, a, b = PLAN[art]['pan']
    none = np.zeros((N, N), bool)
    if p < 9:
        dx, dy = OUT[art].get(p, (0, 0))
        if p >= 2:                                                            # two long wooden sticks under it
            for u, w in ((10, -9), (18, -5)) if p > 2 else ((-8, 5), (-3, 7)):
                T.put(thick((cx + u + dx, cy + w + dy), (cx + u + dx - 34, cy + w + dy + 26), .7, .7), 'sp_darkwood', 7.0)
        on = coil(T, art, 5.9, dx=dx, dy=dy)
        bubbles(T, art, p, on if p < 3 else none, q)
    else:
        full = TURNS[art] - .5
        grown = .3 + (full - .3) * min(1, (p - 9) / 8)
        on = coil(T, art, 8.6 - 2.7 * np.clip((p - 17) / 12, 0, 1), grown)
        bubbles(T, art, p, on, q)
        if p < 18:                                                            # the press: a steel spout, the cook's hand round it
            x, y = tip(art, grown)
            T.put(thick((x - 1, y + 2), (x - 5, y + 8), 2.3, 2.7), 'sp_steel', 5.0)
            T.put(thick((x - 2, y + 1.4), (x - 6, y + 7.4), .7, .7), 'sp_steel', 7.4)
            T.put(thick((x - .2, y + .4), (x - 1, y + 1.6), 1.2, 1.5), 'sp_steel', 2.6)
            limb(T, (x - 14, y + 30), (x - 12, y + 24), (x - 8, y + 14), ('sp_cloth_white', 4.4), ('sp_paint_blue', 5.0), None, 2.4)
            fist(T, x - 5.6, y + 9.6, 'sp_skin', 5.6)


def steam(im, art, p):
    """Two thin columns over the pan that climb slowly and fade."""
    P = PLAN[art]
    foot, top = P['pan'][1] - 6, max(P['b'] + 1, 0)
    rise = np.clip((foot - YY) / (foot - top), 0, 1)
    a = np.zeros((N, N))
    for x, w, seed in ((5, 2.2, 3), (11, 1.7, 8)):
        way = x + 2.4 * (pvn((YY + p) / 8.0, YY * 0 + seed, 4, seed) - .5) * (.4 + rise)
        a = np.maximum(a, np.clip(1.25 - np.abs(XX - way) / (w + 1.6 * rise), 0, 1))
    a = a * np.where(YY < foot, (1 - rise) ** .7, np.clip(1 - (YY - foot) / 5.0, 0, 1)) * .26
    a = (np.round(a * 14) / 14)[..., None]
    im[:] = im * (1 - a) + colours('sp_steam', np.full((N, N), 7.0)) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        T = Tones()
        wall(T, art)
        T.lay(im)
        window(im, art)
        S = Tones()
        frame(S, art)
        coats(S, art)
        lamp(S, art)
        S.lay(im)
        _STILL[art] = im
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = still(art)
    T = Tones()
    guest_b(T, art, p, 'body')
    guest_a(T, art, p, 'body')
    counter(T, art)
    c = PLAN[art]['c']
    cup(T, 29, c + 5, 'sp_cloth_white', 8.4, -1)
    guest_b(T, art, p, 'arm')
    guest_a(T, art, p, 'arm')
    plate(T, art, p)
    cooking(T, art, p)
    T.lay(im)
    steam(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'churros')


if __name__ == '__main__':
    skies = {'window': [(y, pk.shade('sp_beforedawn', s)) for y, s in ((4, 1.1), (24, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
