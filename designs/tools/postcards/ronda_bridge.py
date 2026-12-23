"""ronda-bridge: a small chough leads its flock towards the arch of the great bridge at Ronda, full of courage, and turns off just before it; Spain, for 19 February 2028, on a 64x64 LED panel.

The picture. The New Bridge at Ronda in the last hour of sun: a slab of pale stone that stands in a deep slot of rock, with one tall arch over a small one and a lesser arch high at each side, a white town on both lips, two people at the parapet, and the river that leaves the lowest arch as a thin fall. We are not at the foot of the path below, where the postcards are taken, but halfway down the north wall and close to it, on a ledge the choughs use: the near end of the parapet stands above us and the far end drops away to the right, and in each arch one shaded inner side shows. The north wall is gold and orange in the sun, the south wall and the foot of the gorge are violet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; frame 0 is pose 6 of the tale). The small one sits on the near ledge and watches the others go through the arch one after another. They come round over the parapet and wait on a shelf of the far wall. It looks at its feet, draws itself up, crouches, opens its wings, shuts them again. Then it goes: small, smaller, gone. Nobody moves. It comes back out of the arch upside down, hangs in front of us with its eyes wide and its bill open, quite astonished, and somebody at the parapet throws up an arm. At once it turns round to do it again, and the flock streams after it.

How the loop closes. It leads them all the way to the arch, and there its courage has run out again: it brakes, turns off and sits down on its ledge while the others go through. The happy ending is itself the first refusal, so nothing has to be undone.

The face. The deck lies on rows 29 to 33 instead of 9 to 17 and the gorge is squeezed to the rows below, so that the clock and the date stand on still sky with the dark text pair; nothing changes at x 10-54 above row 28. The birds fly the same way in both.

Facts, from written sources (Spanish Wikipedia on the Puente Nuevo, andalucia.com, Structurae and other pages as quoted in a search, a Ronda visitors' guide on the birds of the gorge). The bridge is about 98 m high and 66 or 70 m long, of stone cut in the gorge; its middle arch is 14 or 15 m wide and stands on a smaller one through which the river runs, with a lesser arch at each side. Work began in 1751 or 1759 and ended in 1793. Over the middle arch is a chamber with a window. Red-billed choughs nest in the gorge; they are about 40 cm long.
The sun: the river runs west here, so that somebody below the bridge looks east with the evening sun behind them; the north wall faces it, the south wall does not.

Where it departs from them. Birds are drawn far larger than they are beside the bridge, or they would be less than a pixel at the arch, and the people about four times too large. The middle arch is 17 m wide instead of 15. The fall is moved up to the foot of the bridge. The rock's colour is warmer than the stone, so that bridge and cliff part. The houses are invented ones. The chamber's window is one dark mark.

Sizes. In the art a metre is 0.50 px at the near end of the bridge and 0.36 at the far one, on the face 0.34 and 0.25; the gorge is wider for its height on the face. The small chough on the ledge is 13 px long and 11 high.

New here: sp_afternoon, sp_tajo, sp_tajoshade, sp_chough, sp_choughbill; `metres` and `pixel` (a flat face of a building at a slant, in metres), `arch`, `bridge`, `rock`, `walls`, `house`, `shrubs`, `fall`, `flyer` with WINGS, `tiny`, `perched` with YOUNG, WOW and WAIT.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ronda-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "The Bridge at Ronda", "category": "creative",
        "description": "Late sun on the deep gorge at Ronda: choughs stream through the arch of the tall stone bridge, one after another. The small one goes first, full of courage, and turns off just before it. "
                       "#ronda #chough #pixelart"}
# the series' text pairs: dark for clear mornings, low sun and whitewashed walls; light for dusk, the blue before dawn, lamplight and the evening sky away from the sun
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
    'sp_eastsky': pk.make_ramp(['#1E2A62', '#34498E', '#5A68A8', '#9A82B4', '#DC9EA2', '#FBD2A4']),
    'sp_stork': pk.make_ramp(['#54487E', '#8C80AE', '#C4B8CC', '#F0E2D2', '#FFF2D8', '#FFFBEE']),
    'sp_storkwing': pk.make_ramp(['#120E22', '#241E3C', '#40385E', '#6C6288', '#A298B4', '#DAD2DC']),
    'sp_storkbill': pk.make_ramp(['#4A1430', '#8E2030', '#D23A2A', '#F0643A', '#FA9A66', '#FFD8B0']),
    'sp_goldstone': pk.make_ramp(['#3C2C4A', '#74505A', '#AE7C52', '#DCAA62', '#F4D08C', '#FFF0C4']),
    'sp_nest': pk.make_ramp(['#1E1424', '#44302E', '#76553E', '#A98459', '#D9BA84', '#F9E8BC']),
    'sp_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
    'sp_limesun': pk.make_ramp(['#64588A', '#A08EA8', '#CEB9B2', '#EADAC2', '#FAF0DC', '#FFFBF0']),
    'sp_afternoon': pk.make_ramp(['#2C6690', '#5493B0', '#86BCC6', '#B6D6CE', '#E4E4CA', '#FFF0CE']),
    'sp_tajo': pk.make_ramp(['#34204C', '#6C3A56', '#A8604C', '#D8925A', '#F2C388', '#FEEBC2']),
    'sp_tajoshade': pk.make_ramp(['#1E1846', '#3A2E6C', '#5C4C90', '#8470AC', '#B09CC6', '#DECEDC']),
    'sp_chough': pk.make_ramp(['#0A0A1C', '#14162E', '#26305A', '#44608E', '#7C9EC0', '#C6DCE6']),
    'sp_choughbill': pk.make_ramp(['#4A0E28', '#94182A', '#DA2C28', '#F65A3A', '#FF9A72', '#FFD8BE']),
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
FINE = ('sp_clearmorning', 'sp_lowsun', 'sp_dusk', 'sp_beforedawn', 'sp_greenswell', 'sp_eastsky', 'sp_limesun', 'sp_afternoon', 'sp_bluedusk', 'sp_pinkdusk', 'sp_paleday', 'sp_rosedusk', 'sp_pearl',
        'sp_mist', 'sp_sunrise', 'sp_night', 'sp_bluehour', 'sp_morning', 'sp_late', 'sp_overcast', 'sp_river', 'sp_blackwater', 'sp_ice', 'sp_foam', 'sp_citywater', 'sp_snow', 'sp_snowshade',
        'sp_rime', 'sp_alpen', 'sp_cloudsea', 'sp_slate', 'sp_stormsea', 'sp_spray', 'sp_mediterranean', 'sp_greenwater')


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

# sky: steps by row; x0, x1: the columns where the bridge leaves one lip and reaches the other; eye: the row at the level of the eye; near, far: pixels to the metre at the two ends;
# left, right: the edges of the two walls of the gorge as (row, column); sun: the shade's edge as (column, row); ledge: the near ledge's edge as (column, row); perch: where the small chough stands (column, row of its feet)
PLAN = {
    True: dict(sky=[(0, 2.4), (10, 4.0), (20, 6.4), (30, 8.4)], x0=14, x1=51, eye=33, near=.50, far=.36, foot=53,
               left=[(8, 16), (20, 18), (28, 19), (30, 22.5), (38, 24), (46, 27), (54, 29), (64, 28)], right=[(14, 50), (27, 47), (29, 44), (38, 43.6), (46, 42.6), (54, 41), (64, 42)],
               sun=[(16, 58), (30, 50), (44, 33), (52, 20)], ledge=[(-1, 55), (9, 55.4), (15, 56), (18, 57.5), (20, 60), (19, 64)], perch=(10, 55)),
    False: dict(sky=[(0, 2.6), (12, 2.8), (25, 3.4), (30, 4.8), (36, 6.6)], x0=14, x1=51, eye=45, near=.335, far=.25, foot=57,
                left=[(26, 16), (34, 18), (40, 19), (42, 22.5), (48, 25), (54, 27), (60, 29), (64, 29)], right=[(30, 50), (39, 47), (41, 44), (48, 43.6), (54, 42.6), (60, 41), (64, 42)],
                sun=[(16, 62), (30, 57), (44, 45), (52, 35)], ledge=[(-1, 57), (9, 57.4), (15, 58), (18, 59.5), (20, 62), (19.5, 65)], perch=(10, 57)),
}
LONG, EYE = 66.0, 48.0                     # metres: the length of the bridge, and how far below its parapet the eye is
SIDE, MAIN, LOW = (8.0, 58.0), 33.0, 33.0  # the middles of the arches, in metres from the near lip


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def around(m):
    return shifted(m, 1, 0) | shifted(m, -1, 0) | shifted(m, 0, 1) | shifted(m, 0, -1)


def line(x0, y0, x1, y1):
    """The pixels of a thin line, from end to end."""
    n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
    return [(int(round(x0 + (x1 - x0) * k / n)), int(round(y0 + (y1 - y0) * k / n))) for k in range(n + 1)]


def metres(art, x, y):
    """The place on the bridge's face that a pixel shows: metres from the near lip, and down from the parapet; and pixels to the metre there."""
    P = PLAN[art]
    a, b = 1 / P['near'], (1 / P['far'] - 1 / P['near']) / LONG
    q = (x - P['x0']) / (P['x1'] - P['x0']) * LONG * P['far']
    u = a * q / (1 - b * q)
    s = 1 / (a + b * u)
    return u, (y - (P['eye'] - EYE * s)) / s, s


def pixel(art, u, v):
    """Where a place on the bridge's face falls on the panel."""
    P = PLAN[art]
    s = 1 / (1 / P['near'] + (1 / P['far'] - 1 / P['near']) * u / LONG)
    return P['x0'] + (P['x1'] - P['x0']) * u * s / (LONG * P['far']), P['eye'] - (EYE - v) * s


def arch(u, v, middle, wide, crown, floor):
    """The inside of a round arch: its middle, width, the depth of its crown and of its floor below the parapet, in metres."""
    r = wide / 2
    d = np.abs(u - middle)
    return (d < r) & (v > crown + r - np.sqrt(np.maximum(r * r - d * d, 0))) & (v < floor)


# ---- sky, rock, bridge, town
def sky(T, art):
    T.put(XX >= 0, 'sp_afternoon', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def sunny(art):
    """Where the last sun still falls: a slanting, ragged line leaves the right wall and the foot of the bridge in shade."""
    cut = curve(PLAN[art]['sun'], XX[0])[None, :] + 2.4 * (vn(XX / 3.0, YY / 2.0, 1.0, 31) - .5)
    return YY < cut


def rock(T, on, sun, seed, tone=5.6, dim=3.6, grain=1.0):
    """Bedded rock: thick and thin beds that wander and break off, each with a lit lip and a dark foot, cut by upright joints. In the sun and out of it."""
    y = YY + 5.0 * vn(XX / 13.0, YY / 16.0, 1.0, seed) + 2.6 * vn(XX / 3.6, YY / 6.0, 1.0, seed + 5)
    warp = (y + 2.2 * vn(0 * XX, y / 5.0, 1.0, seed + 8)) / (4.6 * grain)                 # beds of unlike thickness
    k = np.floor(warp)
    f = warp - k
    big = vn(XX / 7.0, YY / 8.0, 1.0, seed + 3) - .5
    face = vn(XX / (2.6 * grain), YY / (4.4 * grain), 1.0, seed + 4) - .5                  # broken faces, taller than wide
    here = vn(XX / 4.5, YY / 4.0, 1.0, seed + 7)
    step = 1.1 * (_hash(k, 0 * k, seed + 2) - .5) + 2.8 * big + 2.4 * face + 1.3 * ((f < .24) & (here > .42)) - 1.7 * ((f > .76) & (here < .56))
    T.put(on & sun, 'sp_tajo', whole(tone + step, 2))
    T.put(on & ~sun, 'sp_tajoshade', whole(dim + .5 * step, 2))


def walls(art):
    """Masks of the two walls of the gorge."""
    P = PLAN[art]
    jag = 1.5 * (vn(YY / 2.2, 0 * XX, 1.0, 11) - .5)
    left = XX < np.interp(YY, *zip(*P['left'])) + jag
    right = XX > np.interp(YY, *zip(*P['right'])) - jag[::-1]
    top = np.array([pixel(art, u, 0)[1] for u in (0, LONG)])
    return left & (YY >= top[0] - 1), right & (YY >= top[1])


def bridge(T, art, sun):
    """The bridge at a slant from below its near end: the stone face, and in each arch the shaded inner side and vault that the eye can see."""
    P = PLAN[art]
    u, v, s = metres(art, XX + .5, YY + .5)
    on = (u >= 0) & (u <= LONG) & (v >= 0) & (YY < P['foot'])
    course = vn(XX / 2.6, YY / 1.1, 1.0, 21) - .5
    T.put(on & sun, 'sp_palestone', whole(5.7 + 1.3 * course, 2))
    T.put(on & ~sun, 'sp_tajoshade', whole(5.4 + 1.1 * course, 2))
    # the two great piers stand a little proud: a lit edge on the side of the sun, a shaded one beyond
    holes = np.zeros((N, N), bool)
    for middle, wide, crown, floor, back in ((SIDE[0], 10.5, 8, 60, 2.6), (SIDE[1], 10.5, 8, 60, 2.6), (MAIN, 17, 19, 62, 3.6), (LOW, 11.5, 73, 120, 3.0)):
        hole = arch(u, v, middle, wide, crown, floor) & on
        through = arch(u + back, v - back * 1.1, middle, wide, crown, floor) & hole
        T.put(hole, 'sp_tajoshade', whole(2.4 + .8 * course, 2))
        rim = around(hole) & ~hole & on & (v < floor - 1)
        T.lift(rim & sun, 1.4)
        T.lift(rim & ~sun, .9)
        holes |= hole
        if crown == 73:
            T.put(through, 'sp_tajoshade', 1.0)
            continue
        beyond(T, art, through, v)
    row = np.array([pixel(art, a, 0)[1] for a in metres(art, XX[0] + .5, 0 * XX[0])[0]])
    top = np.round(row)[None, :]
    deck = (XX >= P['x0'] - 1) & (XX <= P['x1'])
    T.put(deck & (YY == top + 2), 'sp_palestone', 3.6)
    T.put(deck & (YY == top + 1), 'sp_palestone', 7.4)
    T.put(deck & (YY == top), 'sp_palestone', 8.8)
    x, y = pixel(art, MAIN, 12 if art else 14.6)
    T.put(box(int(x), int(y), int(x), int(y) + art), 'sp_tajoshade', 2.4)
    return holes


def beyond(T, art, on, v):
    """What one sees through an arch: pale evening sky over the far slopes of the valley in blue air."""
    T.put(on, 'sp_afternoon', 8.6)
    u = metres(art, XX + .5, YY + .5)[0] - MAIN
    near, far = v > 43 + 1.5 * u, v > 47 - .9 * u - 1.6 * vn(XX / 3.0, 0 * YY, 1.0, 3)
    T.put(on & far, 'sp_limerange', whole(6.4 - .05 * (v - 40), 2))
    T.put(on & near, 'sp_limerange', whole(7.6 - .08 * (v - 40), 2))
    T.put(on & near & far & (v > 53), 'sp_hillside', 6.4)


def house(T, x0, x1, wall, foot, tone, side=0, eave=1, tile=5.4, windows=()):
    """A white house: a wall in the sun, a violet end wall `side` columns wide at its right, a low tiled roof with an eave."""
    T.put(box(x0, wall, x1, foot), 'sp_limesun', tone)
    if side:
        T.put(box(x1 - side + 1, wall, x1, foot), 'sp_whitewash', 2.4)
    for k in range(eave):
        run = box(x0 - (1 if k == 0 else -k + 1), wall - 1 - k, x1 + (1 if k == 0 else 1 - k), wall - 1 - k)
        T.put(run, 'sp_tile', whole(tile + .6 * k + 1.6 * (vn(XX / 1.6, YY, 1.0, 5) - .5), 2))
    for x, y, h in windows:
        T.put(box(x, y, x, y + h - 1), 'sp_tajoshade', 2.0)


def town(T, art):
    if art:
        house(T, 0, 7, 2, 12, 6.4, side=0, eave=2, windows=((2, 5, 2), (5, 8, 2)))
        house(T, 8, 13, 6, 12, 5.4, side=2, eave=1, windows=((9, 8, 2),))
        house(T, 51, 54, 13, 17, 5.0, side=0, eave=1, windows=((52, 15, 1),))
        house(T, 55, 60, 9, 17, 6.0, side=0, eave=2, windows=((58, 11, 2), (56, 14, 1)))
        house(T, 61, 64, 12, 17, 4.6, side=0, eave=1, windows=((62, 14, 2),))
    else:
        house(T, 0, 5, 21, 29, 6.4, side=0, eave=2, windows=((1, 24, 2), (4, 26, 1)))
        house(T, 6, 12, 25, 29, 5.4, side=2, eave=1, windows=((8, 26, 2),))
        house(T, 51, 54, 30, 33, 5.0, side=0, eave=1, windows=((52, 31, 1),))
        house(T, 55, 60, 26, 33, 6.0, side=0, eave=2, windows=((58, 28, 2), (56, 31, 1)))
        house(T, 61, 64, 29, 33, 4.6, side=0, eave=1, windows=((62, 31, 1),))


TUFTS = (['.lm..', 'lmmd.', '.dmdd', '...d.'], ['..l', '.lm', 'mmd', '.d.'], ['.l.m.', 'lmmmd', 'd.dd.'], ['lm', 'md', '.d'])


def shrubs(T, art):
    """Bushes that hang in the cracks: (column, row of the foot, shape, out of the sun)."""
    spots = [(8, 23, 0, 0), (3, 31, 3, 0), (16, 31, 1, 0), (1, 42, 2, 0), (54, 25, 3, 1), (59, 34, 0, 1), (47, 37, 3, 1), (49, 56, 2, 1), (61, 55, 1, 1)] if art else \
        [(10, 38, 0, 0), (3, 42, 3, 0), (14, 46, 1, 0), (55, 41, 3, 1), (60, 47, 0, 1)]
    for x, y, n, dark in spots:
        ink = {c: ('sp_corkoak', v - 1.7 * dark) for c, v in (('l', 6.6), ('m', 4.8), ('d', 3.0))}
        T.sprite(TUFTS[n], x, y, ink)


def seats(T, art):
    """The two shelves on the far wall where the others wait."""
    for (x, y), up in zip(SEAT[art], (0, 1)):
        T.put(box(x - 1, y + 1, x + 8, y + 1), 'sp_tajoshade', whole(6.2 + .8 * (XX % 5 < 3), 2))
        T.put(box(x + 1, y + 2, x + 9, y + 2), 'sp_tajoshade', 4.6)
        T.put(box(x + 2, y + 3, x + 7, y + 3), 'sp_tajoshade', 2.0)


def fall(T, art, p):
    """The river leaves the lower arch over a step of rock: a thin, uneven thread in two strands, its light sliding down slowly, spray at its foot."""
    f = PLAN[art]['foot']
    x0 = int(round(pixel(art, LOW, 90)[0]))
    way = [0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1]
    for y in range(f - 1, N):
        k = y - f + 1
        x = x0 + way[k % 12]
        lit = (k - p // 2) % 8 < 4
        T.dot(x, y, 'sp_foam', 8.0 if lit else 6.0)
        if k not in (1, 2, 6):
            T.dot(x + 1, y, 'sp_foam', 4.4 if lit else 5.6)
        if k > 7:
            T.dot(x - 1, y, 'sp_foam', 3.2 + .4 * (k % 2))
    for x, y in ((x0, f - 3), (x0 + 1, f - 3), (x0, f - 2), (x0 + 1, f - 2), (x0 + 1, f - 1)):                    # the stream inside the arch, still in shade
        T.dot(x, y, 'sp_foam', 1.4)


def ledge(T, art):
    """The near ledge in the sun."""
    P = PLAN[art]
    on = poly(P['ledge'] + [(-1, 65)])
    rock(T, on, on, 61, 5.4, grain=1.4)
    T.lift(on & ~shifted(on, 0, 1), 2.4)
    T.lift(on & ~shifted(on, -1, 0), -1.6)
    T.lift(on & shifted(on, 0, 1) & ~shifted(on, 0, 2), .8)


# ---- the choughs
# outlines from the middle of the body, x forward and y up, for a bird 24 px long: slim bent bill, small head, square tail, broad square wings that end in fingers
def cover(pts, x0, y0, scale, flip=False, tilt=0.0, sub=5):
    """The share of each pixel inside an outline placed at (x0, y0); `tilt` in degrees lifts the head."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    P = [((-1 if flip else 1) * (x * c - y * s) * scale + x0, -(x * s + y * c) * scale + y0) for x, y in pts]
    o = (np.arange(sub) + 0.5) / sub
    X = (np.arange(N)[:, None] + o).ravel()
    gx, gy = np.meshgrid(X, X)
    on = np.zeros(gx.shape, bool)
    j = len(P) - 1
    for i, (xi, yi) in enumerate(P):
        xj, yj = P[j]
        if yi != yj:
            on ^= ((yi > gy) != (yj > gy)) & (gx < (xj - xi) * (gy - yi) / (yj - yi) + xi)
        j = i
    return on.reshape(N, sub, N, sub).mean((1, 3))


BODY = [(-6, .8), (-2, 2.2), (3, 2.6), (6.4, 3.6), (8.6, 3.0), (9.0, 1.0), (7.0, -.6), (3, -2.4), (-2, -2.6), (-6, -1.2)]
TAIL = [(-5, .8), (-12.4, 1.2), (-12.8, -2.8), (-5, -1.4)]
WINGS = {      # the near wing, the lit strip along its front edge, the far wing
    'up': ([(4, 1), (4, 5), (1.6, 9), (1, 15), (-1.6, 10.6), (-3, 15.6), (-4.8, 10), (-7.8, 14), (-7.4, 8.8), (-11, 11), (-8.6, 6.6), (-6.6, 3.4), (-5, .6)],
           [(4, 1), (4, 5), (1.6, 9), (0, 14.6), (-1.2, 12), (-.4, 8), (1.6, 4), (1.6, 1)],
           [(3, 2), (6, 7), (8.4, 11.6), (10, 10), (11.6, 10.4), (11.4, 8), (13, 7.4), (11, 5.6), (7.4, 3), (5, 1.6)]),
    'glide': ([(4, 1), (3.4, 4.4), (-1, 8), (-7, 12.6), (-6.6, 10.4), (-10, 11.6), (-9, 9), (-11.8, 8.6), (-9.4, 6.8), (-11, 5.4), (-6.6, 3.6), (-3.6, 1)],
              [(4, 1), (3.4, 4.4), (-1, 8), (-6, 11.6), (-3, 7), (.6, 4), (1.4, 1)],
              [(3, 2), (7, 6), (12, 9), (12.6, 7.4), (14.4, 6.6), (12.6, 5.2), (12.8, 3.6), (8, 2.6)]),
}


def flyer(T, x, y, wings, scale, right=True, tilt=0.0, gape=False, legs=False):
    """A chough in the air at (x, y), 24 px long times `scale`."""
    flip = not right
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))

    def at(px, py):
        return (-1 if flip else 1) * (px * c - py * s) * scale + x, -(px * s + py * c) * scale + y

    def ink(pts, step, share=.46):
        T.put(cover(pts, x, y, scale, flip, tilt) >= share, 'sp_chough', step)
    near, edge, far = WINGS[wings]
    ink(far, 5.0)
    ink(TAIL, 1.0)
    ink(BODY, 1.2)
    ink(near, 2.4)
    ink(edge, 4.4)
    lines = [((9.2, 2.2), (12.6 if scale > .55 else 11.2, 3.4 if gape else 1.2))] + ([((9.0, .6), (11.8, -1.4))] if gape else [])
    for a, b in lines:
        for i, j in line(*[np.floor(q) for q in at(*a)], *[np.floor(q) for q in at(*b)]):
            T.dot(i, j, 'sp_choughbill', 6.0)
    if legs:
        for px in (-2.4, 2.4):
            i, j = (int(np.floor(q)) for q in at(px, -2.6))
            for a, b in ((0, 0), (0, 1), (0, 2), (1 if right else -1, 2))[:4 if scale > .55 else 2]:
                T.dot(i + a, j + b, 'sp_choughbill', 4.6)
    if scale > .55:
        i, j = at(7.0, 2.2)
        T.dot(np.floor(i), np.floor(j), 'sp_chough', 9.4)


# far off, drawn by hand, flying right; k black, K sheen, r bill
TINY = {
    'up': ['.K...K', '.kK.K.', 'k.kkkr', '.kkk..'],
    'glide': ['KK....', '.kKKKK', 'kkkkkr', '..k...'],
    'brake': ['K....K', 'kK..Kk', '.kkkk.', '..kkr.', '..k...'],
    'tumble': ['..rk..', '.kkkK.', 'K.kkKK', '..k..K'],
    'dart': ['k...', '.kkr'],
    'speck': ['K..K', '.kkr'],
    'roll': ['K.r', 'kk.', '.kK'],
}
BLACK = dict(k=('sp_chough', 1.2), K=('sp_chough', 3.6), r=('sp_choughbill', 5.4), e=('sp_chough', 9.6), f=('sp_choughbill', 4.4), l=('sp_chough', 5.4))


def tiny(T, x, y, key, right=True):
    rows = TINY[key]
    T.sprite(rows, int(round(x)) - len(rows[0]) // 2, int(round(y)) + len(rows) // 2, BLACK, not right)


# the small one on the near ledge, looking right: k black, K sheen, l the lit edge of its wing, e eye, r bill, f legs
YOUNG = {
    'look': """
......kkkk...
.....kkkkkk..
.....kkkekrr.
.....kkkkk..r
....kkkkkk...
..KKKkkkkk...
.KKlKKkkkk...
KKKKlKkkkk...
KKKKKkkkk....
kkk.kkkk.....
k....f.f.....
.....ff.ff...""",
    'tall': """
.......kkkk..
......kkkkkk.
......kkkekrr
......kkkkk.r
......kkkk...
.....kkkkk...
...KKkkkkk...
..KKlKkkkk...
.KKKKlkkkk...
.KKKKKkkk....
kkk.kkkk.....
k....f.f.....
.....ff.ff...""",
    'feet': """
.....kkk.....
....kkkkkk...
..KKkkkkkkk..
.KKKKkkkkek..
KKKlKKkkkkk..
KKKKlKkkkkr..
KKKKKkkkkrr..
kkk.kkkk.....
k....f.f.....
.....ff.ff...""",
    'back': """
....kkkk.....
...kkkkkk....
.rrkekkkk....
r..kkkkkk....
...kkkkkkk...
..kkkkkkKKK..
..kkkkKKlKKK.
..kkkkKlKKKKK
...kkkkKKKKK.
....kkkk.kkk.
.....f.f...k.
...ff.ff.....""",
    'small': """
.....kkkk....
....kkkkkk...
....kkkekrr..
..KKkkkkk..r.
.KKKKkkkkk...
KKKlKKkkkk...
KKKKlKkkkk...
kKKKkkkkk....
kkk..f.f.....
.....ff.ff...""",
    'crouch': """
..........kkkk..
.........kkkekrr
...KKKkkkkkkkk.r
.KKKKlKkkkkkk...
KKKKKKlkkkkk....
kkk.kkkkkk......
.....f..f.......
.....ff.ff......""",
    'wings': """
..K.K.K.........
.KKKKKK...KK.K..
.lKKKKKK.KKKKK..
..lKKKKKKKKK....
...lKKKkkkkk....
....lKKkkkkkk...
.....kkkkkekrr..
...kkkkkkkkk..r.
.kkkkkkkkkk.....
kkk..kkkk.......
.....f..f.......
.....ff.ff......""",
}
# out of the arch again, head over heels and astonished: in the air, drawn by hand, looking right
WOW = {
    'over': """
......f.f....
.....f.f.....
...kkkkkkk...
kkkkkkkkkkk..
k...KKkkkkkk.
...KKKKkkkek.
..KKKKK.kkkrr
.KKlKK......r
KK.KK........
K..K.........""",
    'up': """
..K..K...........
.KK.KK.......K.K.
.KKKKK......KKKK.
..KKKKK....lKKK..
..lKKKKK...lKK...
...lKKKK..kkkk...
....lKKKkkkkkkk..
.....lKkkkkeekrr.
......kkkkkekkk..
.....kkkkkkkkkrr.
....kkkkkkkkk....
...kkkkkkkk......
..kkk.ff..f......
.kkk..f...f......
.k...f.f..ff.....""",
    'out': """
..........kkkk...
.........kkkkkk..
KK.......kkeekrr.
.KKKK....kkekkk..
KKKKKKK.kkkkkkrr.
.KKlKKKKkkkkk....
KKKKllKKkkkkKKKK.
..KKKKkkkkkkKlKKK
.KK..kkkkkk..KK..
...kkkkkkk...K.K.
.kkkkkkkk........
kkk..f...f.......
kk...f...f.......
....f.f.ff.......""",
}
# the two who wait on the ledge of the far wall, looking left
WAIT = {
    'sit': ['..kk....', 'rrkkk...', '..kkkKK.', '..kkKKKK', '...kkkKk', '...f.f.k'],
    'peer': ['.kk.....', 'rkkk....', 'r.kkkKK.', '...kkKKK', '...kkkkk', '...f.f.k'],
    'round': ['....kk..', '...kkkrr', '..kkkKK.', '..kkKKKK', '...kkkKk', '...f.f.k'],
}


def perched(T, table, key, x, foot, ink=BLACK):
    rows = table[key]
    rows = rows.strip('\n').split('\n') if isinstance(rows, str) else rows
    T.sprite(rows, x, foot, ink)


# ---- the tale, by pose
# the small one on its ledge
ON = {5: 'back', 6: 'look', 9: 'feet', 11: 'look', 12: 'tall', 13: 'crouch', 14: 'wings', 15: 'small', 16: 'crouch'}
# in the air: (column, row, drawing, scale or None for the small drawings, flies right, tilt, more)
AIR = {
    True: {
        'young': {0: (29, 36, 'glide', None, 1, 0, ''), 1: (33, 33, 'brake', None, 1, 0, ''), 2: (27, 37, 'up', .42, 0, -8, ''), 3: (17, 45, 'glide', .5, 0, -4, ''), 4: (11, 48, 'up', .6, 0, 18, 'legs'),
                  17: (19, 46, 'glide', .7, 1, 14, ''), 18: (25, 39, 'up', .48, 1, 10, ''), 19: (30, 34, 'glide', None, 1, 0, ''), 20: (35, 31, 'dart', None, 1, 0, ''),
                  24: (36, 30, 'roll', None, 1, 0, ''), 25: (32, 32, 'tumble', None, 0, 0, ''), 
                  29: (17, 43, 'up', .72, 1, 6, 'gape'), 30: (20, 43, 'glide', .62, 1, 10, ''), 31: (25, 39, 'up', .46, 1, 10, '')},
        'one': {9: (30, 11, 'speck', None, 1, 0, ''), 10: (38, 18, 'glide', None, 1, 0, ''), 11: (47, 28, 'up', .4, 1, -14, ''), 12: (52, 39, 'up', .44, 0, 16, 'legs'),
                1: (50, 41, 'up', .44, 0, 6, ''), 2: (45, 38, 'glide', .42, 0, 6, ''), 3: (41, 35, 'glide', None, 0, 0, ''), 4: (37, 32, 'speck', None, 0, 0, '')},
        'two': {11: (27, 10, 'speck', None, 1, 0, ''), 12: (36, 17, 'glide', None, 1, 0, ''), 13: (47, 26, 'glide', .4, 1, -14, ''), 14: (60, 37, 'up', .44, 0, 16, 'legs'),
                3: (58, 41, 'up', .5, 0, 6, ''), 4: (52, 42, 'glide', .5, 0, 8, ''), 5: (45, 36, 'up', .4, 0, 8, ''), 6: (40, 33, 'glide', None, 0, 0, ''), 7: (36, 31, 'speck', None, 0, 0, '')},
        'three': {13: (31, 10, 'speck', None, 1, 0, ''), 14: (41, 16, 'glide', None, 1, 0, ''), 15: (53, 25, 'up', .42, 1, -10, ''), 16: (66, 29, 'glide', .56, 1, -10, ''),
                  5: (66, 53, 'glide', .66, 0, 8, ''), 6: (56, 52, 'up', .62, 0, 8, ''), 7: (47, 42, 'glide', .46, 0, 10, ''), 8: (41, 36, 'glide', None, 0, 0, ''), 9: (36, 32, 'speck', None, 0, 0, '')},
    },
}
SEAT = {True: ((46, 46), (56, 42)), False: ((46, 56), (56, 53))}


def height(art, y):
    """The face keeps the art's flight, but squeezed below the clock."""
    return y if art else min(60.7, 29.5 + (y - 10) * .77)


def birds(T, art, p):
    for who in ('one', 'two', 'three', 'young'):
        if p in AIR[True][who]:
            x, y, key, size, right, tilt, more = AIR[True][who][p]
            y = height(art, y)
            if size is None:
                tiny(T, x, y, key, right)
            else:
                flyer(T, x, y, key, size, right, tilt, 'gape' in more, 'legs' in more)
    for i, (a, b) in enumerate(((13, 32), (15, 34))):
        q = p if p > 8 else p + BEATS
        if a <= q <= b:
            key = 'round' if q in (13, 22) and i == 0 else 'peer' if q in (15, 16, 17) or 21 + i <= q <= 26 else 'sit'
            perched(T, WAIT, key, *SEAT[art][i])
    if p in (26, 27, 28):
        key, x, y = {26: ('over', 21, 42), 27: ('up', 12, 47), 28: ('out', 10, 48)}[p]
        perched(T, WOW, key, x, int(height(art, y)))
    if 5 <= p <= 16:
        x, y = PLAN[art]['perch']
        perched(T, YOUNG, at_pose(ON, p), x - 6, y)


def people(T, art, p):
    """Two at the parapet, well behind it: only heads and shoulders show."""
    for k, (u, hair, skin, coat) in enumerate(((44.0, ('sp_hair', 1.0), ('sp_skin', 3.4), ('sp_cloth_yellow', 6.4)), (49.5, ('sp_hair', 8.6), ('sp_skin', 7.6), ('sp_cloth_red', 5.0)))):
        x, y = (int(round(a)) for a in pixel(art, u, 0))
        T.put(box(x, y - 1, x + 1, y - 1), *coat)
        T.put(box(x, y - 2, x + 1, y - 2), *skin)
        T.put(box(x, y - 3, x + 1, y - 3), *hair)
        if 25 <= p <= 30 and k == 0:
            T.dot(x - 1, y - 2, *coat)
            T.dot(x - 1, y - 3, *skin)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        P = PLAN[art]
        sky(T, art)
        sun = sunny(art)
        rock(T, YY >= P['foot'], np.zeros((N, N), bool), 51, dim=2.4)
        bridge(T, art, sun)
        left, right = walls(art)
        rock(T, left, sun | (XX < 12), 41, 5.0)
        rock(T, right, sun & False, 45, dim=4.2)
        for m, by in ((left & ~shifted(left, -1, 0), .9), (right & ~shifted(right, 1, 0), .9)):
            T.lift(m, by)
        town(T, art)
        shrubs(T, art)
        seats(T, art)
        ledge(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


FIRST = 6          # the pose of the tale that frame 0 shows


def scene(p, art):
    p = (p + FIRST) % BEATS
    T = still(art)
    fall(T, art, p)
    people(T, art, p)
    birds(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bridge at ronda')


if __name__ == '__main__':
    skies = {'afternoon sky': [(y, pk.shade('sp_afternoon', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
