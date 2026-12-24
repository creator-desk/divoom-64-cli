"""stromboli-sparks: Stromboli goes up over a calm night sea, and the one watcher who had turned away to pour misses it; Italy, for 27 May 2028, on a 64x64 LED panel.

The tale: four sit in a small open boat with one lamp and look at the dark cone. The one beside the lamp turns to it to pour a cup of tea, and exactly
then the craters throw up a fountain of sparks. The other three gape, the child points. The pourer hears it, turns round, and it is over: only the last
embers bounce down the bare slope and go out at the water. Now that one stares without blinking and goes on pouring; the tea runs over the cup, over the
rail and down the planks, and two of the others watch that instead. A wet hand: so back to the lamp, tip out the cup, pour again, and up it goes.
How the loop closes: the stare causes the spill, and the spill causes the next turn away. Sparks die in the air, embers go out on the slope or at the
water's edge, the spilt tea runs off the planks into the sea, the cup is emptied before it is filled again.

The place: the island from the north. The summit is 924 m high; the craters lie on a terrace at about 750 m, below the summit and to one side, and the
Sciara del Fuoco, a bare scree slope, falls from them to the sea. An ordinary outbreak throws glowing pieces up a few minutes apart, to 100-200 m and
at times a few hundred. Boats are kept off that shore, lately by two nautical miles, so the island stands far behind these watchers. Sources: the
Italian Civil Protection Department, the Global Volcanism Program, Natural Hazards and Earth System Sciences, Scientific Data (a survey of the
island from the air), the harbour office's notice as sailing sites report it. Departures: the cone is
drawn steeper than it is, the fountain stands about 400 m high at the cone's scale, the minutes between two outbreaks are a few seconds here, and the
boat is 5 to 6 m long. No lava stream, no village lights, no name on the boat.

Comfort: every spark draws a short trail along its curve, and no pixel of the fountain goes dark between two bright moments, so each swells and
fades once in 9.6 seconds. On the face everything that moves stays below row 28.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stromboli-sparks'
FRAMES, SPEED = 48, 200
META = {"title": "Stromboli at Night", "category": "nature",
        "description": "Stromboli throws up a fountain of red sparks over a calm night sea, and embers roll down its bare slope to the water. Four watchers in a small boat with one lamp see it all, except the one who had just turned away to pour. "
                       "#stromboli #volcano #pixelart"}
# the series' text pairs: light for evening, dusk, night and lamplight; dark for gold skies, pale mornings and lit walls
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'it_goldsky': pk.make_ramp(['#54467C', '#A07498', '#E2A48E', '#F6C882', '#FCE2A6', '#FFF6DC']),
    'it_evensky': pk.make_ramp(['#121C4C', '#243A7A', '#4860A2', '#8286BA', '#CCA6BA', '#F8D4BC']),
    'it_rosepeak': pk.make_ramp(['#44285C', '#8A4870', '#C87684', '#EE9E94', '#FCCAA4', '#FFF0D0']),
    'it_peakshade': pk.make_ramp(['#1A2844', '#2C4860', '#4A6E7E', '#7A9A9E', '#B0C0B8', '#E2E2D0']),
    'it_meadow': pk.make_ramp(['#10323C', '#1C5448', '#3A7A40', '#78A23C', '#BCC64A', '#F0E88C']),
    'it_dandelion': pk.make_ramp(['#44481E', '#8A6C18', '#D09414', '#F6C420', '#FFE250', '#FFF6B0']),
    'it_crocus': pk.make_ramp(['#38286A', '#684E9E', '#9A7CCA', '#C4AAE4', '#E4D6F4', '#FCF6FF']),
    'it_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'it_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'it_marmot': pk.make_ramp(['#1E1628', '#4A3034', '#80543E', '#B47E50', '#E0B480', '#FAE6BE']),
    'it_plasterochre': pk.make_ramp(['#503050', '#8E5650', '#C88844', '#E6B25C', '#F8D890', '#FFF2CC']),
    'it_plasterrose': pk.make_ramp(['#4C2E58', '#8C5070', '#C87E80', '#E8A894', '#F8CEB2', '#FFEEDC']),
    'it_plasterbrick': pk.make_ramp(['#3E1E40', '#74344A', '#AE4E44', '#D67A56', '#F2AE84', '#FEDFC0']),
    'it_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'it_tufa': pk.make_ramp(['#38284A', '#6E4E5E', '#A67E70', '#D2AA84', '#EED0A2', '#FFF0D0']),
    'it_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'it_seagreen': pk.make_ramp(['#0A2C40', '#14505C', '#2C7E7C', '#66AC98', '#ACD4B4', '#F0F6D6']),
    'it_cove': pk.make_ramp(['#0A3C62', '#0E6C8C', '#22A2AC', '#70CCBE', '#B8E4C8', '#F0F2D2']),
    'it_nightsea': pk.make_ramp(['#050A1C', '#0C1A38', '#1C3458', '#44567A', '#B07C6C', '#FCD29A']),
    'it_spark': pk.make_ramp(['#1A0818', '#5E1224', '#B82A22', '#F06428', '#FFB648', '#FFF2B8']),
    'it_firedome': pk.make_ramp(['#160C18', '#46201E', '#8C3E24', '#D47834', '#F8BC64', '#FFF0C0']),
    'it_dough': pk.make_ramp(['#645070', '#9E8488', '#CEB294', '#EAD4AE', '#F8EACE', '#FFFAEC']),
    'it_umbrellapine': pk.make_ramp(['#0E1E2C', '#1A3A3A', '#34583A', '#64803E', '#AAA650', '#F0D488']),
    'it_basalt': pk.make_ramp(['#10121E', '#262A3C', '#444A5E', '#70727E', '#B09C94', '#F2D4B0']),
    'it_lakeblue': pk.make_ramp(['#0A1E4A', '#143E74', '#2A689C', '#6496B4', '#B8BEA8', '#F8E0A4']),
    'it_wetstone': pk.make_ramp(['#141626', '#2C3048', '#50526A', '#966C5E', '#E09C58', '#FFE0A0']),
    'it_ricemirror': pk.make_ramp(['#1C2C50', '#465680', '#8C7C9C', '#D69C94', '#F6CA98', '#FFF0CC']),
    'it_beech': pk.make_ramp(['#142A34', '#2A5040', '#548044', '#8EAE4C', '#C8D06C', '#F4F0B0']),
    'it_bear': pk.make_ramp(['#1A1220', '#3C2428', '#684030', '#986444', '#CC9A68', '#F4D6A4']),
    'it_deepnight': pk.make_ramp(['#080E2C', '#122456', '#20407C', '#34609A', '#7C9CC0', '#F4F0E0']),
    'it_darkwater': pk.make_ramp(['#06122A', '#0C2C4C', '#16506E', '#2E7A92', '#7EB0B4', '#E0EAD8']),
    'it_scoria': pk.make_ramp(['#0A0814', '#1C1830', '#322A42', '#4E4252', '#74626A', '#AC9890']),
    'it_curls': pk.make_ramp(['#06060E', '#14101C', '#2A1C26', '#4A3030', '#7A5040', '#B88860']),
    'it_silverhair': pk.make_ramp(['#34364E', '#5A5E74', '#878B9A', '#B0B4BC', '#D2D6D8', '#F2F2EC']),
    'it_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'it_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'it_blueice': pk.make_ramp(['#0C1C34', '#183654', '#2A5878', '#5086A6', '#8EB8D2', '#DCECF0']),
    'it_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'it_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'it_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'it_redsand': pk.make_ramp(['#2A1430', '#5E2838', '#9A4238', '#C86E4E', '#EAA67E', '#FCDEBE']),
    'it_honeyice': pk.make_ramp(['#4A2E3E', '#8A5A40', '#C8904A', '#E8BC6C', '#F8E2A8', '#FFF8E4']),
    'it_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'it_pine': pk.make_ramp(['#34181C', '#703C24', '#AC6C34', '#D49A54', '#EEC68A', '#FCE8C2']),
    'it_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'it_floodnight': pk.make_ramp(['#060C22', '#101E46', '#203C74', '#4C74A8', '#9EC0DC', '#F2F6F2']),
    'it_glaze': pk.make_ramp(['#2E4274', '#5A7CAE', '#8EB4D4', '#BEDAE8', '#E6F4F6', '#FFFFFF']),
    'it_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'it_neonaqua': pk.make_ramp(['#06182E', '#0A4660', '#128C9C', '#3CCEC8', '#98F0DE', '#EEFFF6']),
    'it_curd': pk.make_ramp(['#5E5470', '#9C8C94', '#CEBCA8', '#EADCBE', '#F8F0DA', '#FFFCF0']),
    'it_vat': pk.make_ramp(['#141C2C', '#38485E', '#647A90', '#98AEBC', '#CAD8DC', '#F8FAF4']),
    'it_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'it_openwater': pk.make_ramp(['#060E1C', '#0E2034', '#1E3C54', '#4A6A7C', '#A89E88', '#F2DCA8']),
    'it_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'it_holstein': pk.make_ramp(['#100E1A', '#2C2834', '#6C5E62', '#B4A296', '#E8DAC4', '#FFF8E8']),
    'it_batter': pk.make_ramp(['#3C1A18', '#84461E', '#C8802C', '#EAB04E', '#F8D88C', '#FFF4D0']),
    'it_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'it_lowsun': pk.make_ramp(['#45447E', '#7A689E', '#BC8A9E', '#ECB28C', '#FCD68E', '#FFF2C8']),
    'it_dusk': pk.make_ramp(['#221E4C', '#463A78', '#7E5694', '#C07E92', '#EEB08C', '#FFE2B0']),
    'it_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'it_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'it_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'it_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'it_limerange': pk.make_ramp(['#2C3C6C', '#4A6298', '#7290BC', '#AAB4C6', '#DCCDB8', '#F8E6C4']),
    'it_whitewash': pk.make_ramp(['#5C5A90', '#8E88B6', '#BEB4D0', '#E4D6D8', '#F8ECDA', '#FFFAEE']),
    'it_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'it_ochrewall': pk.make_ramp(['#4C2C44', '#84504E', '#BC7C4A', '#E0A650', '#F4CC80', '#FFEEC2']),
    'it_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'it_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'it_lava': pk.make_ramp(['#120E1C', '#281E2C', '#46343C', '#6E5250', '#A07E6C', '#D8B494']),
    'it_blackash': pk.make_ramp(['#0E0E1A', '#20202E', '#383844', '#585860', '#868486', '#C4BCB0']),
    'it_granite': pk.make_ramp(['#2E2C48', '#565470', '#86828E', '#B4AAA6', '#DCCCB6', '#F8ECD0']),
    'it_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'it_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'it_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'it_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'it_pinkdusk': pk.make_ramp(['#2C3060', '#565088', '#93699C', '#D088A0', '#F2B0A8', '#FFE2C4']),
    'it_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'it_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'it_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'it_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'it_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'it_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'it_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'it_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'it_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'it_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'it_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'it_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'it_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'it_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'it_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'it_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'it_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'it_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'it_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'it_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'it_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'it_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'it_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'it_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'it_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'it_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'it_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'it_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'it_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'it_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'it_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'it_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'it_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'it_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'it_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'it_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'it_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'it_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'it_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'it_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    'it_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'it_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'it_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'it_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'it_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'it_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'it_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'it_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'it_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'it_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'it_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'it_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'it_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'it_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'it_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'it_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'it_prairiesnow': pk.make_ramp(['#383E78', '#5C64A2', '#8A8CC2', '#BBB1CE', '#F0CCB8', '#FFECD0']),
    'it_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'it_rinkice': pk.make_ramp(['#50688A', '#7A96B2', '#A8C0D0', '#CEDEE4', '#EAF2F0', '#FFFFFA']),
    'it_rinkred': pk.make_ramp(['#4A1428', '#8C2036', '#C83A44', '#E87070', '#F6AEA6', '#FFE6DC']),
    'it_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
    'it_amberlamp': pk.make_ramp(['#2A2038', '#6A3A30', '#BC6A24', '#F4A030', '#FFD27A', '#FFF6D8']),
    'it_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'it_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'it_stove': pk.make_ramp(['#1C1420', '#5A1E22', '#B23C20', '#EC7A2C', '#FCC058', '#FFF2C0']),
    'it_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'it_halo': pk.make_ramp(['#54709A', '#8098BA', '#B4B8C4', '#E4CDA8', '#FBE4B0', '#FFFAE0']),
    'it_floodlight': pk.make_ramp(['#0C1430', '#20305A', '#4A5C88', '#8E9CB4', '#D6D8D2', '#FFFAE6']),
    'it_birch': pk.make_ramp(['#40384E', '#74687C', '#A89CA4', '#D2C6C0', '#F0E6D8', '#FFFAEE']),
    'it_fox': pk.make_ramp(['#2A1420', '#6A2A1E', '#B4501E', '#E4823A', '#F8BE80', '#FFF0D8']),
    'it_slatecloud': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'it_frostsky': pk.make_ramp(['#24406C', '#3A5E90', '#5E84AE', '#A2B4B8', '#E8CE98', '#FFEAB4']),
    'it_frostearth': pk.make_ramp(['#3E2C38', '#6A4C44', '#9A7858', '#C8AC80', '#E8D8B0', '#FFF6DC']),
    'it_frostshade': pk.make_ramp(['#2E3452', '#4A5474', '#6E7EA0', '#9AAEC6', '#C6D4E0', '#EEF2EE']),
    'it_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'it_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'it_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'it_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'it_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'it_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'it_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'it_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'it_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'it_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'it_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'it_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'it_apricotdawn': pk.make_ramp(['#26305E', '#4C4E86', '#8C6692', '#DA8C82', '#FBBA7C', '#FFEABA']),
    'it_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'it_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'it_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'it_owl': pk.make_ramp(['#2C2836', '#5C5864', '#9698AA', '#CACDD8', '#ECEAE6', '#FFFCF2']),
    'it_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),
    'it_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'it_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    'it_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    # ---- from Spain (spain-a), unchanged
    'it_almond': pk.make_ramp(['#5E3E68', '#9A6A94', '#CE98B4', '#EEBCCC', '#FBDCDE', '#FFF5EE']),
    'it_redearth': pk.make_ramp(['#30204A', '#5C3254', '#944A42', '#C0704E', '#E0A276', '#F8D8AE']),
    'it_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'it_orangeleaf': pk.make_ramp(['#0C2426', '#164236', '#2A6640', '#4E8E4A', '#8CB866', '#DCE8A8']),
    'it_redfort': pk.make_ramp(['#3A1830', '#742E3A', '#AE4C3C', '#DA7A4C', '#F4AE72', '#FFE0B0']),
    'it_greenswell': pk.make_ramp(['#08222C', '#104044', '#1E6862', '#46967E', '#90C8AA', '#E6F6E6']),
    'it_lemonleaf': pk.make_ramp(['#0A2420', '#16402C', '#2A603A', '#4E8648', '#8CB06C', '#D2DCA8']),
    'it_mediterranean': pk.make_ramp(['#0A1E4C', '#123A78', '#1E5CA2', '#3E8CBE', '#86BED2', '#E6F0E2']),
    'it_stormsea': pk.make_ramp(['#0E1E2C', '#1E3844', '#365A62', '#5E8486', '#9AB4B0', '#DCE6DC']),
    'it_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'it_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'it_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'it_moon': pk.make_ramp(['#3A3458', '#7A6480', '#C08C7C', '#EEBC7E', '#FCE2A8', '#FFFAE4']),
    # ---- from Spain (spain-m), unchanged
    'it_firstlight': pk.make_ramp(['#38507E', '#6A8CAE', '#A2C2C6', '#D4DCC2', '#F8E2A8', '#FFF2D0']),
    'it_rosemary': pk.make_ramp(['#34307A', '#4C54AE', '#7280D2', '#9CB0EA', '#C8D6F8', '#EEF2FE']),
    'it_wildrabbit': pk.make_ramp(['#221A2A', '#4C3C42', '#806A60', '#B2967A', '#DCC6A2', '#FBF2DE']),
    # ---- from Spain (spain-f), unchanged
    'it_afternoon': pk.make_ramp(['#2C6690', '#5493B0', '#86BCC6', '#B6D6CE', '#E4E4CA', '#FFF0CE']),
    'it_tajo': pk.make_ramp(['#34204C', '#6C3A56', '#A8604C', '#D8925A', '#F2C388', '#FEEBC2']),
    'it_tajoshade': pk.make_ramp(['#1E1846', '#3A2E6C', '#5C4C90', '#8470AC', '#B09CC6', '#DECEDC']),
    # ---- from Wisconsin (wisconsin-f), unchanged
    'it_tabby': pk.make_ramp(['#1C1A28', '#3C3A48', '#66626C', '#96908E', '#C8C0B2', '#F4ECDC']),
    'it_apricotcat': pk.make_ramp(['#3E1E28', '#84482E', '#C67E40', '#EDAE68', '#FBD8A2', '#FFF4DC']),
    # ---- from Spain (spain-d), unchanged
    'it_limesun': pk.make_ramp(['#64588A', '#A08EA8', '#CEB9B2', '#EADAC2', '#FAF0DC', '#FFFBF0']),
    # ---- from Spain (spain-c), unchanged
    'it_eastsky': pk.make_ramp(['#1E2A62', '#34498E', '#5A68A8', '#9A82B4', '#DC9EA2', '#FBD2A4']),
    'it_goldstone': pk.make_ramp(['#3C2C4A', '#74505A', '#AE7C52', '#DCAA62', '#F4D08C', '#FFF0C4']),
    'it_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
    # ---- from Spain (spain-g), unchanged
    'it_lastlight': pk.make_ramp(['#274C82', '#4C7CAC', '#7FB2CA', '#B4D0D0', '#E0D6CC', '#F8D8C2']),
    'it_rosesnow': pk.make_ramp(['#3E4A80', '#6872A8', '#A287B0', '#E09A9E', '#F8C0AC', '#FFE4CC']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'it_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('it_goldsky', 'it_evensky', 'it_rosepeak', 'it_peakshade', 'it_meadow', 'it_seagreen', 'it_cove', 'it_nightsea', 'it_lakeblue', 'it_wetstone', 'it_ricemirror', 'it_deepnight', 'it_darkwater',
        'it_scoria', 'it_icemorning', 'it_blueice', 'it_whiteice', 'it_floodnight', 'it_openwater', 'it_lampamber', 'it_clearmorning', 'it_lowsun', 'it_dusk', 'it_beforedawn', 'it_bluedusk',
        'it_pinkdusk', 'it_paleday', 'it_rosedusk', 'it_pearl', 'it_mist', 'it_sunrise', 'it_night', 'it_bluehour', 'it_morning', 'it_late', 'it_overcast', 'it_river', 'it_blackwater', 'it_ice',
        'it_foam', 'it_citywater', 'it_snow', 'it_snowshade', 'it_rime', 'it_alpen', 'it_cloudsea', 'it_slate', 'it_spray', 'it_apricotdawn', 'it_prairiesnow', 'it_drift', 'it_rinkice',
        'it_greenhole', 'it_halo', 'it_floodlight', 'it_slatecloud', 'it_nightsnow', 'it_lampsnow', 'it_rimesun', 'it_scud', 'it_hardblue', 'it_blackriver', 'it_frostsky', 'it_wintersea',
        'it_shoreice', 'it_sunice', 'it_greenswell', 'it_stormsea', 'it_mediterranean', 'it_greenwater', 'it_firstlight', 'it_eastsky', 'it_limesun', 'it_afternoon', 'it_lastlight')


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

# sea: the row where the sea begins; vent: the crater on its terrace; rail: the row of the boat's gunwale amidships
PLAN = {
    True: dict(sea=42, vent=(40, 17), rail=54, high=(6, 15), wide=17, sky=[(0, 1.9), (14, 2.5), (30, 3.5), (42, 4.3)], glow=(19, 21), top=0),
    False: dict(sea=49, vent=(42, 38), rail=57, high=(4, 9.6), wide=15, sky=[(0, 1.2), (12, 1.7), (25, 2.5), (37, 3.4), (49, 4.2)], glow=(17, 11), top=28),
}
# the island from the north: a steep uneven cone with its summit left of the middle, the crater terrace below it on the right shoulder, and the bare slope down to the sea
CREST = {
    True: [(-2, 36), (0, 34.4), (3, 33), (5, 30), (8, 27.6), (10.4, 26.8), (12, 23), (14, 21), (16, 16.6), (18, 14.4), (20, 10), (21.4, 8), (24, 7.6), (25.4, 9.6), (27, 10.4), (28.6, 9.4), (30, 10.4), (31.4, 13), (32.6, 13.6), (34, 16.6), (35.4, 17.6), (46, 17.8), (47, 19.4), (48.6, 23), (51, 26.2),
           (54, 30.4), (57, 34), (60, 38), (62, 40.6), (64, 42)],
    False: [(-2, 47), (0, 46), (4, 44), (8, 41), (11, 38.6), (14, 35.6), (17, 32.4), (19.6, 30.4), (21, 30), (22.6, 30.8), (24.4, 30.6), (27, 32.6), (30, 34.4), (33, 36.4), (36, 38), (38, 38.6), (46, 38.8), (48.6, 40.4), (52, 43), (56, 45.6), (60, 48), (62, 49)],
}
# the scree under the craters, and the ridges that shut it in
SCREE = {
    True: [(36.6, 18), (46.4, 18), (48.6, 23), (54, 30.8), (60, 38.4), (62, 42), (46, 42), (44.4, 38.6), (42.6, 36.4), (42, 32), (40.4, 29.6), (40, 25.4), (38.4, 23)],
    False: [(38.6, 39), (47, 39), (52, 43.2), (56, 45.8), (60, 49), (43, 49), (42, 46.6), (40.4, 45), (40, 42)],
}
# clefts in shade and ribs that catch the light of the sky, by hand
CLEFT = {
    True: [[(23, 9), (24.4, 8.6), (24, 14), (21.4, 19), (21.8, 24), (18.6, 31), (19, 36), (15, 42), (11.6, 42), (15, 34), (15.6, 28), (19, 22), (19.6, 15)], [(27, 10), (28.6, 10), (30, 16), (29.4, 21), (32.6, 27), (32, 33), (35.4, 42), (29.4, 42), (29, 34), (27.4, 28), (27.8, 19)],
           [(33.4, 15), (35.4, 17.4), (36.4, 23), (39, 28), (39.4, 34), (43, 39), (43.6, 42), (39.4, 42), (37, 35), (35.4, 28), (33.6, 22)], [(9.4, 27), (11, 25), (9.6, 31), (7, 36), (6.4, 42), (1.6, 42), (4.6, 35)]],
    False: [[(20, 31), (21.6, 30.6), (21, 35), (18, 39), (17.6, 43), (14, 49), (9, 49), (13.4, 42), (16.6, 37)], [(25, 31.6), (26.8, 32.6), (28, 37), (31, 42), (32.4, 49), (27.6, 49), (26.4, 41)], [(34, 37), (36.6, 38.4), (39, 43), (40, 46), (42, 49), (36.6, 49), (35.4, 43)]],
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def late(p):
    """Poses counted from the first sparks: the eruption begins at 21, is at its height from 29 to 0, and runs over the loop's end."""
    return (p - 21) % BEATS


def heat(p):
    """How strongly the fire lights slope, haze and sea: 0 between two eruptions, 1 at the height; it swells and sinks over many poses."""
    q = late(p)
    return float(ease(q / 8.0) * (1 - ease((q - 11) / 11.0)))


# ---- the island

def island(T, art, p):
    P = PLAN[art]
    top = np.interp(XX + .5, [a for a, _ in CREST[art]], [b for _, b in CREST[art]])
    on = (YY + .5 >= top) & (YY < P['sea'])
    d = YY + .5 - top
    u = P['sea'] - P['vent'][1]
    dark = np.zeros((N, N), bool)
    for pts in CLEFT[art]:
        dark |= poly(pts)
    crag = vn((XX + .3 * YY) / 2.6, YY / 2.0, 1.0, 41) - .5
    broad = vn(XX / 6.0, YY / 7.0, 1.0, 43) - .5
    h = 3.1 + 1.0 * broad + 1.7 * crag
    h = np.where(~dark & shifted(dark, 1, 0), h + 1.0, h)                       # the rib beside each cleft
    h = np.where(dark, 1.5 + .9 * crag, h)
    h = np.where(d < 1.1, h + .9, h)
    T.put(on, 'it_scoria', whole(h, 4))
    s = poly(SCREE[art]) & on
    streak = vn((XX - .62 * (YY - P['vent'][1])) / 1.5, YY / 9.0, 1.0, 47) - .5
    T.put(s, 'it_scoria', whole(4.7 + 1.7 * streak - .8 * (YY - P['vent'][1]) / u, 4))
    lip = box(P['vent'][0] - 3, P['vent'][1], P['vent'][0] + 4, P['vent'][1] + 1) & on
    T.put(lip, 'it_scoria', 2.0)
    foot = on & (YY == P['sea'] - 1)                                           # black boulders along the water
    T.put(foot & (vn(XX / 1.7, 0 * XX, 1.0, 59) > .45), 'it_scoria', 1.0)
    return on, s


# ---- what is thrown up

ARCS = {                                                                       # every spark: launch (poses after the outbreak), sideways reach at the vent's own height, height; small ones first, then wide and high ones round them
    True: [(0, 5, 3), (.7, -5, 4.6), (1.3, 9, 5.5), (2, -2, 8), (2.6, 13, 8), (3.2, -13, 8.5), (4, 6, 10.5), (4.6, -8, 11.5), (5.4, 19, 11), (6, -20, 11.5), (6.6, 1.5, 14.6), (7.3, 12, 14), (7.8, -15, 14.4), (8.4, 25, 12.6), (8.8, -4.5, 16), (9.3, 7, 15.6), (9.9, 18, 14.6), (10.8, -10, 9), (11.6, 9, 8), (12.2, -3, 5)],
    False: [(0, 5, 2.4), (.8, -6, 3.4), (1.5, 9, 4), (2.4, -1.5, 6), (3, 14, 5.6), (3.8, -14, 6), (4.6, 6, 7.4), (5.4, -8, 7.8), (6.2, 20, 7.6), (6.8, -21, 7.6), (7.4, 1.5, 9.8), (8, 12, 9), (8.6, -14, 9.2), (9.2, 25, 8.4), (10, 7, 6.4), (11, -5, 5.4), (12, 2, 3.4)],
}


def ground(art, x):
    return float(np.interp(x, [a for a, _ in CREST[art]], [b for _, b in CREST[art]]))


ROLL = {                                                                       # embers on the scree: start (x, row), end column at the sea, first pose after the outbreak, poses it takes
    True: [(42, 20, 49, 4.5, 12), (46, 21, 58, 7, 11), (40, 21, 46, 9, 13), (44, 20, 54, 11, 13), (47, 22, 61, 13.5, 11), (42, 21, 50, 15, 13), (45, 22, 56, 17.5, 12)],
    False: [(47, 40, 52, 5, 8), (50, 41, 59, 9, 8), (46, 40, 51, 13, 9), (49, 41, 56, 18, 9)],
}


def rolls(art):
    """The way of each ember down the scree, as a function of time: it bounces in ever smaller hops and gathers speed."""
    P = PLAN[art]
    for x0, y0, x1, t0, n in ROLL[art]:
        def at(t, x0=x0, y0=y0, x1=x1, t0=t0, n=n):
            q = (t - t0) / n
            if not 0 <= q <= 1:
                return None
            s = .75 * q + .25 * q * q
            hop = abs(np.sin(np.pi * (.4 + 4.6 * q))) * (2.8 - 1.8 * q) * (1 if art else .7)
            return x0 + (x1 - x0) * s + .3 * hop, y0 + (P['sea'] - .6 - y0) * s - hop
        yield at


_FIRE = {}


def fire(art):
    """Brightness (0-1) of every pixel of the fire at each pose. Each spark draws a short trail along its curve that cools behind it.
    No pixel of the fountain may lie dark between two bright moments of one eruption: it swells once and fades once a loop."""
    if art in _FIRE:
        return _FIRE[art]
    P = PLAN[art]
    vx, vy = P['vent']
    V, R = np.zeros((BEATS, N, N)), np.zeros((BEATS, N, N))

    def mark(V, q, x, y, v):
        i, j = int(np.floor(x)), int(np.floor(y))
        if 0 <= i < N and 0 <= j < N and 0 <= q < BEATS:
            V[q, j, i] = max(V[q, j, i], v)
    trail = 3.6
    for t0, way, h in ARCS[art]:
        up = 1.5 + .62 * np.sqrt(h) * (1 if art else 1.15)                     # poses to the top of its curve
        for q in range(BEATS):
            for a in np.arange(0, trail, .06):
                t = q - t0 - a
                if t < 0:
                    continue
                s = t / up
                x, y = vx + .5 + way * s / 2, vy + .4 - h * (1 - (s - 1) ** 2)
                if s > 1.78 or s > 1 and y > ground(art, x) + 1.2:
                    continue
                if y < P['top'] and 10 <= x < 55:
                    continue
                cool = (.94 - .14 * min(s, 1) - .72 * max(0, s - 1)) * min(1, .55 + .08 * t0)
                mark(V, q, x, y, cool * (1 - a / trail) ** 1.1)
    for at in rolls(art):
        for q in range(BEATS):
            for a in np.arange(0, 1.1, .05):
                w = at(q - a)
                if w is not None:
                    mark(R, q, w[0], w[1], (.62 - .16 * (w[1] - vy) / (P['sea'] - vy)) * (1 - a / 1.25))
    V = np.minimum(np.maximum.accumulate(V, 0), np.maximum.accumulate(V[::-1], 0)[::-1])
    back = np.stack([R[max(0, q - 2):q + 1].max(0) for q in range(BEATS)])       # an ember only needs the short gaps closed, so that it stays a dot and draws no stream
    ahead = np.stack([R[q:q + 3].max(0) for q in range(BEATS)])
    V = np.maximum(V, np.minimum(back, ahead))
    _FIRE[art] = V
    return V


def lay_fire(im, art, p):
    v = fire(art)[late(p)]
    c = colours('it_spark', whole(1.8 + 8.0 * v, 4))
    a = np.clip(v * 2.6, 0, 1)[..., None]
    im[:] = im * (1 - a) + c * a
    x, y = PLAN[art]['vent']                                                   # the craters always glow a little
    for dx, s in ((-2, 2.6), (-1, 3.6), (0, 4.4), (1, 4.0), (2, 3.0), (3, 2.2)):
        k = colours('it_spark', np.array(s + 3.0 * heat(p)))
        im[y, x + dx] = k if v[y, x + dx] < .4 else im[y, x + dx]


def glow(im, art, p, on):
    """Red light in the thin haze over the craters, on the slope and on the water."""
    P = PLAN[art]
    x, y = P['vent']
    rx, ry = P['glow']
    r = np.hypot((XX - x) / rx, (YY - y + 5) / ry)
    a = np.clip(1 - r, 0, 1) ** 1.3 * (.14 + .50 * heat(p))
    if not art:
        a = a * np.clip((YY - 27) / 5.0, 0, 1)
    a = np.where(on, a * .8, a)
    a[YY >= P['sea']] = 0
    a = np.round(a * 24)[..., None] / 24
    im[:] = im * (1 - a) + np.array([176, 44, 52.0]) * a


# ---- the sea

def sea(im, art, p):
    P = PLAN[art]
    d = np.clip((YY - P['sea']) / (63.0 - P['sea']), 0, 1)
    long = vn(XX / (5 + 7 * d), YY / 1.0, 1.0, 19)
    s = 3.5 - 1.3 * d + 1.0 * (long - .5) + .25 * np.sin(2 * np.pi * (p / BEATS + 2 * vn(XX / 9.0, YY, 1.0, 23)))
    on = YY >= P['sea']
    im[on] = colours('it_darkwater', whole(s, 4))[on]
    x = P['vent'][0] + 9                                                       # the fire's broken path on the water
    w = np.hypot((XX - x) / (13 - 4 * d), 0)
    dash = vn(XX / 3.2, YY * 1.0, 1.0, 29) + .25 * np.sin(2 * np.pi * (p / BEATS * 2 + YY * .37))
    a = np.clip(1 - w, 0, 1) * (1 - d) * (.10 + .75 * heat(p)) * np.clip((dash - .42) * 5, 0, 1)
    a = np.round(np.where(on, a, 0) * 16)[..., None] / 16
    im[:] = im * (1 - a) + np.array([206, 62, 50.0]) * a
    b = np.clip(1 - np.abs(XX - 30) / 11.0, 0, 1) * (YY >= P['rail'] + 6) * np.clip((vn(XX / 3.0, YY * 1.0, 1.0, 31) - .4) * 4, 0, 1) * .5
    im[:] = im * (1 - b[..., None]) + np.array([226, 160, 84.0]) * b[..., None]


STARS = {True: [(4, 4, 7), (9, 13, 5), (13, 3, 6), (2, 20, 5), (31, 4, 5), (60, 5, 7), (62, 17, 5), (57, 13, 5), (17, 8, 4.6)], False: [(3, 6, 7), (7, 17, 5), (2, 29, 6), (58, 9, 6), (62, 20, 7), (60, 31, 5), (5, 38, 4.6)]}


# ---- the boat and its four

def thick(a, b, ra, rb):
    """The pixels along a line from a to b, ra wide at a and rb at b (half widths)."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    t = np.clip(((XX - a[0]) * d[0] + (YY - a[1]) * d[1]) / max(1e-6, float(d @ d)), 0, 1)
    return np.hypot(XX - a[0] - t * d[0], YY - a[1] - t * d[1]) <= ra + (rb - ra) * t


def hull(T, art, p):
    """A small open wooden boat, side on: the bow at the right, a pale strake under the rail, no name."""
    y = PLAN[art]['rail']
    sheer = y - np.round(np.clip((XX - 44) / 18.0, 0, 1) ** 1.6 * 4 + np.clip((8 - XX) / 8.0, 0, 1) ** 1.5 * 1.2)
    low = np.where(XX < 5, y + 2 + 2 * (XX - 1), y + 7 - np.clip((XX - 50) / 12.0, 0, 1) ** 1.4 * 9)
    lit = np.exp(-((XX - 32) / 12.0) ** 2)
    on = (XX >= 1) & (XX <= 62) & (YY >= sheer) & (YY <= low) & (YY < y + 7)
    T.put(on, 'it_seagreen', whole(3.0 - .32 * (YY - y), 2))
    T.put(on & (YY == sheer + 1), 'it_cloth_white', whole(1.3 + 2.0 * lit, 2))
    T.put(on & (YY == sheer), 'it_honeywood', whole(1.8 + 4.4 * lit, 2))
    T.put((YY == y + 7) & (XX > 3) & (XX < 53), 'it_darkwater', .4)
    foot = (YY == y + 6) & on
    T.put(foot, 'it_seagreen', .8)


LAMP = ['.kk.', 'k..k', 'kkkk', 'YYYy', 'YWYy', 'YYYy', 'kkkk']


def lamp(T, art, p):
    T.sprite(LAMP, 28, PLAN[art]['rail'] - 1, dict(k=('it_steel', 1.6), Y=('it_lamp', 8.0), y=('it_lamp', 6.4), W=('it_lamp', 9.8)))


# heads: h hair, H hair in the lamp's light, S skin, L skin in the light, s neck, E ear, e eye, m mouth; in profile they look to the right
HEAD = {'level': ['..hhhh..', '.hhhhhH.', 'hhhhhhH.', 'hhhhhLL.', 'hhhSLeL.', 'hhESSLLL', '.hSSSLm.', '..SSSL..', '..sSs...'],
        'up': ['..hhh...', '.hhhhhH.', 'hhhhhLL.', 'hhhhSeL.', 'hhESSLLL', 'hhSSSLm.', '.hSSSL..', '..sSs...', '..sSs...'],
        'gasp': ['..hhh...', '.hhhhhH.', 'hhhhhLL.', 'hhhhSeL.', 'hhESSLLL', 'hhSSSmm.', '.hSSSL..', '..sSs...', '..sSs...'],
        'down': ['........', '..hhhh..', '.hhhhhH.', 'hhhhhhH.', 'hhhhhLL.', 'hhESLeL.', 'hhSSSLLL', '.SSSSLm.', '..SSSL..'],
        'back': ['..hhhh..', '.hhhhhH.', 'hhhhhhHH', 'hhhhhhHH', 'hhhhhhHH', '.EhhhhE.', '..hhhH..', '..ssSs..', '..ssSs..'],
        'far': ['..hhhh..', '.hhhhhH.', 'hhhhhhHH', 'hhhhhhHL', 'hhhhhHLL', 'hhhhhELL', '.hhhhSL.', '..ssSs..', '..ssSs..']}


def cast(name):
    """The inks of one of the four: hair, skin, clothes (shade and light)."""
    hair, dark, light, skin, cloth, c0, c1 = PEOPLE[name]
    return dict(h=(hair, dark), H=(hair, light), L=('it_skin', skin + 1.0), S=('it_skin', skin), s=('it_skin', skin - 1.2), E=('it_skin', skin + .4), e=('it_curls', 0), m=('it_skin', max(1.4, skin - 2.4)),
                c=(cloth, c0), C=(cloth, c1), d=(cloth, max(0, c0 - 1.4)))


PEOPLE = {'elder': ('it_silverhair', 5.0, 7.6, 7.0, 'it_paint_blue', 2.2, 4.0),
          'plait': ('it_hair', 4.4, 6.4, 6.4, 'it_cloth_plum', 4.0, 6.0),
          'child': ('it_curls', 2.0, 5.4, 4.6, 'it_cloth_yellow', 3.2, 5.4),
          'pourer': ('it_curls', 1.4, 5.0, 4.2, 'it_seagreen', 5.6, 7.4)}
TORSO = {'wide': ['.ccccCC.', 'cccccCCC', 'cccccCCCC', 'dccccCCCC', 'dcccccCCC', 'dcccccCCC'],
         'small': ['.ccCC.', 'cccCCC', 'cccCCC', 'dccCCC', 'dccCCC']}


def sleeve(T, a, b, c, cloth, step, skin, wide=1.15):
    """An arm from shoulder a over elbow b to the wrist c, with a cuff and a hand."""
    on = thick(a, b, wide, wide) | thick(b, c, wide, wide * .85)
    T.put(on, cloth, step)
    T.put(on & ~shifted(on, 0, -1), cloth, step - 1.6)
    d = (np.array(c, float) - b) / max(1e-6, np.hypot(*(np.array(c, float) - b)))
    q = np.array(c, float) + 1.3 * d
    T.put(thick(q - .2 * d, q + .5 * d, .95, .9), 'it_skin', skin + .8)


def crew(T, art, p):
    """The three on the left of the lamp. Between two eruptions they look away from us; at the height one points, one gapes and the child gets to its feet."""
    y = PLAN[art]['rail'] - 1
    e, a, c = cast('elder'), cast('plait'), cast('child')
    k = at_pose(ELDER, p)
    T.sprite(TORSO['wide'], 3, y, e)
    T.put(box(5, y - 6, 9, y - 6), 'it_cloth_white', 4.6)
    on = T.sprite(HEAD[k], 3, y - 6, e)
    T.lift(on & T.isa('it_silverhair') & (vn(XX * 1.0, YY / 3.0, 1.0, 71) > .56), -1.2)
    k = at_pose(PLAIT, p)
    T.sprite(TORSO['wide'], 12, y, a)
    on = T.sprite(HEAD[k], 12, y - 6, a)
    T.lift(on & T.isa('it_hair') & (vn(XX * 1.0, YY / 3.0, 1.0, 73) > .6), -.9)
    x = 15 if k == 'back' else 13
    for j in range(7):                                                         # the plait down her back
        T.dot(x + (j % 2), y - 7 + j, 'it_hair', 5.6)
        T.dot(x + 1 - (j % 2), y - 7 + j, 'it_hair', 3.4)
    k, up = at_pose(CHILD, p)
    T.sprite(TORSO['small'], 21, y - up, c)
    T.put(box(21, y - up, 26, y) & (T.step < 0), 'it_denim', 3.0)
    T.put(box(23, y - 4 - up, 23, y - 1 - up), 'it_paint_blue', 4.6)
    T.sprite(KID[k], 20, y - 5 - up, c)
    if at_pose(POINT, p):
        sleeve(T, (26.8, y - 3 - up), (28.7, y - 7 - up), (28.9, y - 12 - up), 'it_cloth_yellow', 5.4, 4.2, .8)


KID = {'back': ['..hhh..', '.hhhhH.', 'hhhhhHH', 'hhhhhHH', '.EhhhE.', '..hhH..', '..sSs..'],
       'gasp': ['..hhh..', '.hhhhH.', 'hhhhLL.', 'hhhSeL.', 'hESSLLL', '.hSSmm.', '..sSs..'],
       'far': ['..hhh..', '.hhhhH.', 'hhhhhHL', 'hhhhHLL', 'hhhhELL', '.hhhSL.', '..sSs..']}
KETTLE = ['...kk..', '..Rff..', '.rRff..', '.rRRfr.', 'hrrRrrr', 'hrrrr.r', '.hrr...']     # it pours: spout down over the cup, the handle at the back; drawn as it is held to the right
STOOD = ['...kk...', '.hrRfr..', 'h.rRff.r', 'hrrRffrr', '.hrRffr.', '..rrrr..']              # set down by the bow
TIPPED = ['.cc.', 'ccCu', 'cCCu', '..Cu']
MUG = ['uuuu', 'cccC', 'cccC', '.cC.']

ENAMEL = dict(r=('it_raspberry', 4.0), R=('it_raspberry', 5.0), f=('it_raspberry', 6.4), k=('it_raspberry', 2.6), h=('it_cloth_white', 5.4))


def pourer(T, art, p):
    """The one at the right of the lamp, who pours, misses it, and then stares."""
    y = PLAN[art]['rail'] - 1
    k = at_pose(POUR, p)
    left = k in ('pour', 'start', 'tip', 'shake')
    x = 40
    i = cast('pourer')
    T.sprite(TORSO['wide'], x, y, i, True)
    head = {'half': 'back', 'stare': 'up', 'spill': 'up', 'start': 'gasp', 'pour': 'level', 'tip': 'down', 'shake': 'down', 'wet': 'down'}[k]
    if not left:                                                               # the lamp is behind this head
        i = dict(i, H=i['h'], L=('it_skin', 4.8), S=('it_skin', 4.6), E=('it_skin', 5.6))
    T.sprite(HEAD[head], x, y - 6, i, left)
    if not left:
        hair = T.isa('it_curls') & (YY < y - 5) & (XX >= x) & (XX < x + 8)
        T.lift(hair & ~shifted(hair, 1, 0) & (XX < x + 3), 3.4)
    if 18 <= p < 25:                                                           # between two cups the kettle stands by the bow
        T.sprite(STOOD, x + 14, y - 2, ENAMEL)
    if k == 'half':
        return
    at = (lambda c, w: x + 7 - c - w + 1 if left else x + c)                    # the column of a thing w wide that starts c columns from his back
    full = k not in ('tip', 'shake')
    ink = dict(c=('it_cloth_white', 8.0), C=('it_cloth_white', 6.0), u=('it_lampamber', 4.6) if full else ('it_hair', 2.0))
    s0 = x + (1.5 if left else 6)
    pours = k in ('pour', 'start', 'stare', 'spill')
    if pours:
        T.sprite(KETTLE, at(8, 7), y - 6, ENAMEL, left)
        for r in range(4, 7):                                                  # the tea, from the spout into the cup
            T.dot(at(14, 1), y - r, 'it_lampamber', 7.2)
        sleeve(T, (s0, y - 4), (at(7, 1), y - 4.4), (at(8, 1), y - 5.6), 'it_seagreen', 4.6, 4.0, 1.0)
        for r in (7, 8):                                                       # the hand on the handle
            T.dot(at(8, 1), y - r, 'it_skin', 4.0 + (r - 7))
    c = 11 if pours else 9
    T.sprite(TIPPED if k == 'tip' else MUG, at(c, 4), y, ink, left)
    sleeve(T, (s0, y - 3), (at(c - 2, 1), y - .4), (at(c - 1, 1), y - .6), 'it_seagreen', 6.4, 4.2)
    if k == 'tip':                                                             # the rest goes over the side
        for r in range(3):
            T.dot(at(13, 1), y - 1 + r, 'it_lampamber', 6.6 - .5 * r)


def spill(T, art, p):
    """Tea over the rim of the cup, down its side, over the rail and down the planks; it runs off again while he turns away."""
    y = PLAN[art]['rail'] - 1
    n = p - 11
    for t, x, r in ((1, 51, 3), (1, 54, 3), (2, 54, 2), (2, 51, 2), (3, 54, 1), (3, 51, 1), (4, 51, 0), (4, 52, 0), (5, 52, -1), (6, 52, -2), (7, 52, -3), (8, 52, -4), (9, 52, -5)):
        if t <= n and p < 18 or r < 1 and t <= n and p < 20 + max(0, -r):
            T.dot(x, y - r, 'it_lampamber', 6.8 if r > 0 else 5.6 + .4 * min(0, r))


ELDER = {0: 'gasp', 5: 'up', 8: 'back', 26: 'gasp'}
PLAIT = {0: 'gasp', 4: 'back', 15: 'level', 20: 'back', 25: 'gasp'}
POINT = {0: True, 3: False, 28: True}
CHILD = {0: ('gasp', 1), 4: ('gasp', 0), 7: ('back', 0), 16: ('far', 0), 20: ('back', 0), 24: ('gasp', 0), 29: ('gasp', 1)}
POUR = {0: 'pour', 3: 'start', 5: 'half', 6: 'stare', 18: 'wet', 20: 'half', 21: 'tip', 23: 'shake', 25: 'pour'}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    im[:] = colours('it_deepnight', whole(sky_steps(P['sky'], YY), 4))
    for x, y, s in STARS[art]:
        im[y, x] = colours('it_deepnight', np.array(s))
    T = Tones()
    on, scree = island(T, art, p)
    T.lay(im)
    glow(im, art, p, on)
    sea(im, art, p)
    bare = im.copy()
    lay_fire(im, art, p)
    if at_pose(POUR, p) == 'stare':                                            # no ember right over the lid: it would look like a flame on it
        y = P['rail'] - 1
        near = box(50, y - 15, 53, y - 13)
        im[near] = bare[near]
    B = Tones()
    crew(B, art, p)
    pourer(B, art, p)
    hull(B, art, p)
    spill(B, art, p)
    lamp(B, art, p)
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sparks over the sea')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('it_deepnight', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
