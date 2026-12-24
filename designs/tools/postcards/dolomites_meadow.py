"""dolomites-meadow: a cloud hides the last sun, the dandelions shut, and a young marmot believes that it broke one; Italy, the opener, for 22 May 2028, on a 64x64 LED panel.

The picture. A high meadow in the Dolomites in the last sun of a May evening, seen from low down. Dandelions stand in clumps that shrink with distance, a last thin patch of snow melts at the left edge with pale violet crocuses round it, and an old hay hut of grey-brown boards, with a shingled roof held down by stones, throws its long shadow to the left. Behind a dark band of spruce rises the Sassolungo group as it is seen from the north-west: one high broad tower, a notch, a cluster of thinner towers of unlike height, and a long slab that falls away to the right. The rock is gold at the top and rose further down; what looks away from the sun is sea green. On a stone in front a marmot stands guard, and beside it a young one stretches up to the finest dandelion of all.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The young marmot opens its mouth to bite. Just then a bank of cloud, outside the picture, climbs before the low sun behind us: the shadow runs from our feet over the meadow and up the wall, and every dandelion it reaches shuts, the fine one first. The young one starts back, looks, and taps the flower: it stays shut. The guard turns its head. The young one stands in front of the flower with its back to it and looks up into the air. Only the highest summit still glows.

How the loop closes. The cloud sinks again. The light comes back down the wall and over the meadow toward us, the flowers open one after another, and the last to open is the fine one, behind the young marmot's back. The guard lifts its nose to the sun, the young one turns round, starts, and stretches up again. Nobody has eaten anything, nothing leaves the picture and nothing has to grow back.

Facts and sources, for shape and habit only. Sassolungo, 3,181 m, is the highest of its group, and the towers beside it are named for the fingers of a hand; old coral reef, now pale dolomite and limestone (Wikipedia: Langkofel, Langkofel Group, Dolomites). Crocuses flower on the Alpe di Siusi in the second half of May (South Tyrol tourist board, suedtirol.info; seiseralm.it). An Alpine marmot is 43 to 73 cm long without the tail, one of a family keeps a look-out standing up (Wikipedia: Alpine marmot). Dandelions are 5 to 40 cm tall and close at night and in dull weather (Wikipedia: Taraxacum officinale; The Weather Network). Departures: the flowers shut and open within seconds, not within an hour; the hut's size, 4.5 m by 4 m, and the stones on its roof are from general knowledge.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dolomites-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Meadows under the Dolomites", "category": "nature",
        "description": "Sassolungo turns rose in the last sun over a high meadow of dandelions, crocuses and an old hay hut. A marmot stands guard on a stone. A cloud hides the sun, the flowers shut, and a young marmot thinks it broke one. "
                       "#dolomites #marmot #pixelart"}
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
FINE = ('it_goldsky', 'it_evensky', 'it_rosepeak', 'it_peakshade', 'it_meadow', 'it_seagreen', 'it_cove', 'it_nightsea', 'it_lakeblue', 'it_wetstone', 'it_ricemirror', 'it_icemorning', 'it_blueice',
        'it_whiteice', 'it_floodnight', 'it_openwater', 'it_lampamber', 'it_clearmorning', 'it_lowsun', 'it_dusk', 'it_beforedawn', 'it_bluedusk', 'it_pinkdusk', 'it_paleday', 'it_rosedusk',
        'it_pearl', 'it_mist', 'it_sunrise', 'it_night', 'it_bluehour', 'it_morning', 'it_late', 'it_overcast', 'it_river', 'it_blackwater', 'it_ice', 'it_foam', 'it_citywater', 'it_snow',
        'it_snowshade', 'it_rime', 'it_alpen', 'it_cloudsea', 'it_slate', 'it_spray', 'it_apricotdawn', 'it_prairiesnow', 'it_drift', 'it_rinkice', 'it_greenhole', 'it_halo', 'it_floodlight',
        'it_slatecloud', 'it_nightsnow', 'it_lampsnow', 'it_rimesun', 'it_scud', 'it_hardblue', 'it_blackriver', 'it_frostsky', 'it_wintersea', 'it_shoreice', 'it_sunice', 'it_greenswell',
        'it_stormsea', 'it_mediterranean', 'it_greenwater', 'it_firstlight', 'it_eastsky', 'it_limesun', 'it_afternoon', 'it_lastlight')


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

# field: the row where the meadow begins; base, top: rows of the wall's foot and of its highest summit; near, flower: column and foot row; hut: columns and foot row, px to the metre
PLAN = {
    True: dict(field=36, base=36, top=3, hut=(23, 43, 1.0), guard=(49, 54), young=62, flower=(23, 62), snow=(-1, 55, 14, 2.7), sky=[(0, 2.2), (8, 3.4), (18, 5.2), (28, 6.8)]),
    False: dict(field=44, base=44, top=15, hut=(23, 49, .78), guard=(49, 55), young=62, flower=(23, 62), snow=(-1, 57, 13, 2.5), sky=[(0, 2.0), (12, 2.6), (25, 3.4), (31, 5.0), (38, 6.6)]),
}
# the skyline of the group from the north-west: the high broad tower, a notch, thin towers of unlike height, and the long slab that falls away to the right
CREST = {
    True: [(-4, 21), (0, 16.5), (2, 14.6), (4, 11.4), (6, 10.2), (8, 6.6), (10, 5.4), (12, 3.2), (14, 3), (16, 3.8), (18, 3.4), (20, 5.2), (22, 6.2), (24, 7.4), (26, 11), (27.5, 15.5), (29, 18.5), (31, 21.4), (32.4, 18), (33.6, 14), (35, 13.6), (36, 17), (37.2, 15.4),
           (38.6, 11.4), (40, 10.8), (41, 14), (42.4, 15.6), (44, 11.6), (46, 9.2), (48, 9), (49.6, 11.4), (51, 16.4), (53, 18.8), (55, 16.4), (57, 15.4), (59, 17.2), (62, 20.6), (68, 27)],
    False: [(-3, 20), (0, 16.6), (2, 15), (4, 15.4), (6, 16), (7.4, 18.6), (8.6, 23), (10, 28), (13, 28.6), (16, 28.2), (19, 29.6), (22, 31), (24, 34), (26, 35.6), (28, 33), (29.5, 30.4), (31, 30), (32, 33), (33.6, 31.4), (35, 29), (36.6, 28.4), (38, 31.6),
            (39.4, 32.6), (41, 29.4), (43, 28), (45, 28.2), (46.6, 30.6), (48, 33.4), (50, 34.4), (52, 32.8), (54, 32), (57, 33.6), (60, 36), (66, 40)],
}
# what looks away from the sun: flanks, couloirs and clefts, drawn by hand as polygons of (column, row), and thin ribs in them that still catch it
SHADE = {
    True: [[(9, 5), (10.6, 4.6), (10.2, 9), (8.4, 13), (8.8, 18), (6.6, 23), (7.4, 28), (3, 31), (-1, 31), (-1, 17), (3, 12)], [(15.4, 2), (17, 3), (16.8, 8), (18.2, 13), (17.2, 18), (19.4, 25), (15.8, 26), (14.8, 19), (15.8, 13), (14.6, 8)],
           [(22.6, 6), (24.6, 7.6), (23.8, 13), (25, 18), (23, 19), (22, 12)], [(27.8, 15), (30, 19), (31, 21), (32.6, 17.4), (33.4, 14), (33.6, 21), (35, 26), (32.4, 32), (28.6, 32), (30, 26), (28.4, 21)],
           [(35.6, 15), (37.2, 15), (38.8, 11), (39.2, 17), (38, 22), (39, 27), (36.4, 29), (36.8, 22)], [(41.2, 14), (42.4, 15), (44.4, 11), (45.8, 9), (45, 15), (46.8, 20), (45, 25), (45.8, 31), (42, 31), (43, 23)],
           [(50.4, 14), (53, 18.6), (55.2, 16), (55, 21), (56.4, 26), (54, 31), (51.4, 30), (52.6, 23)], [(48.4, 14), (49.4, 14), (49.8, 20), (48.8, 24)], [(11.8, 14), (12.8, 14), (12.6, 21), (11.6, 23)]],
    False: [[(3, 15), (5, 15), (4.4, 20), (5.6, 26), (4, 32), (5, 38), (-1, 39), (-1, 17)], [(7.4, 20), (8.4, 20), (9.6, 27), (11, 31), (10, 38), (8.6, 38), (9, 31)], [(15.4, 27), (17.2, 27.6), (16.4, 32), (17.8, 37), (15.6, 38), (15.8, 32)],
            [(23.4, 32.6), (26, 35.4), (28.6, 31), (29, 35), (27.6, 40), (23.6, 40), (24.6, 36)], [(32.4, 32), (34, 30.6), (36, 28), (35.4, 33), (36.6, 38), (33, 39), (33.8, 35)], [(38.6, 32), (39.6, 32), (41.6, 28), (41.6, 33), (42.8, 38), (39.4, 39), (40.2, 35)],
            [(47, 31), (50, 34), (52, 32.4), (51.6, 36), (52.6, 40), (48.6, 40), (49.2, 36)], [(20.4, 31), (21.4, 31), (21.2, 35)]],
}
RIBS = {
    True: [[(4, 12.4), (5.6, 11.4), (5, 17), (5.4, 21), (3.6, 26), (3.8, 19)], [(.4, 17), (1.6, 16), (1.2, 23), (0, 27)], [(30.6, 21.6), (31.4, 21), (31.6, 27), (30.6, 30)], [(43.6, 14), (44.2, 13), (44, 20), (43.4, 23)]],
    False: [[(1.4, 17), (2.6, 16), (2.2, 24), (2.8, 30), (1.2, 34)], [(25.6, 36), (26.4, 36), (26.2, 39)]],
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def cloud(p):
    """How high the cloud's shadow stands in the picture: 0 nothing, 0.4 the whole meadow, 1 the highest summit. It climbs, stays, and sinks again."""
    up = np.clip((p - 3) / 11.0, 0, 1)
    down = np.clip((p - 17) / 10.0, 0, 1)
    return -.12 + 1.03 * up * (1 - down)


def sun(p, c):
    """How much of the sun a place at height c (0 near our feet to 1 the summit) still has, in quarters."""
    return np.round(np.clip((c - cloud(p)) / .14 + .5, 0, 1) * 4) / 4


# ---- the wall

def wall(art):
    """The pale massif as maps: where it stands, height above its foot (0-1), brightness, and which rock sees the sun."""
    P = PLAN[art]
    top = np.interp(XX, [a for a, _ in CREST[art]], [b for _, b in CREST[art]])
    on = (YY + .5 >= top) & (YY < P['base'] + 1)
    z = np.clip((P['base'] - YY) / float(P['base'] - P['top']), 0, 1)
    d = YY + .5 - top
    dark = np.zeros((N, N), bool)
    for pts in SHADE[art]:
        dark |= poly(pts)
    for pts in RIBS[art]:
        dark &= ~poly(pts)
    slab = vn(XX / 2.6 + .12 * YY, YY / 6.0, 1.0, 47) - .5                     # broad faces of unlike tone
    band = vn(XX / 5.0, (YY - .18 * XX) / 1.3, 1.0, 53)                         # short broken ledges that dip to one side
    ledge = band > .72
    h = np.where(dark, 2.6 + 1.6 * slab, 5.0 + 2.8 * z + 2.4 * slab)
    h = h + np.where(ledge, .9, 0) - np.where(shifted(ledge, 0, 1) & ~ledge, .8, 0)
    h = np.where(~dark & shifted(dark, 1, 0), h - .9, h)                         # rock turns away toward each cleft
    h = np.where(~dark & shifted(dark, -1, 0), h + .8, h)                        # and its edge on the sun's side is the brightest
    h = np.where((d < 1.1) & ~dark, h + .8, h)
    foot = .17 + .09 * vn(XX / 6.0, 0 * XX, 1.0, 61)
    for x, up in FANS[art]:                                                      # fans of scree, highest under the mouths of the couloirs
        foot = np.maximum(foot, up - np.abs(XX + .5 - x) * .035)
    fan = z < foot
    h = np.where(fan, 5.6 + 1.1 * (vn((XX + 1.2 * YY) / 2.4, YY / 3.0, 1.0, 67) - .5) - 1.4 * z, h)
    old = np.zeros((N, N), bool)                                               # what is left of the winter in the couloirs
    for pts in SNOWS[art]:
        old |= poly(pts)
    return on, z, np.where(old, 7.8 + .8 * slab, np.where(fan, h - .4, h)), ~dark | fan | old, fan & ~old


SNOWS = {True: [[(16.6, 24), (18, 23), (19.4, 27), (17.6, 29.6)], [(23.4, 13), (24.6, 13), (25, 18), (24, 19)], [(30.4, 24), (31.6, 23), (32.4, 29), (30.8, 31)], [(44.2, 25), (45.2, 25), (45.4, 29), (43.8, 30)], [(6.4, 25), (7.4, 25), (6.4, 30), (4.8, 30)]],
         False: [[(9.4, 31), (10.4, 31), (10.4, 35), (9.4, 36)], [(16, 33), (16.8, 33), (17, 36), (16, 36)]]}
FANS = {True: [(17.6, .33), (31, .27), (44, .29), (5, .24), (57, .22)], False: [(10, .30), (26, .24), (41, .27), (51, .22), (17, .22)]}


_WALL = {}


def peaks(im, art, p):
    if art not in _WALL:
        _WALL[art] = wall(art)
    on, z, h, lit, fan = _WALL[art]
    c = .42 + .58 * z
    g = sun(p, c)[..., None]
    warm = np.clip((c - cloud(p)) / .5, 0, 1)                                  # just above the shadow the light is reddest
    s = np.where(lit, .92 * h - .9 + 1.0 * warm, .80 * h + .3)
    rose = colours('it_rosepeak', whole(s, 4))
    shade = colours('it_peakshade', whole(np.where(lit, 1.2 + .60 * h, .7 + .74 * h), 4))
    gully = colours('it_peakshade', whole(.9 + .80 * h, 4))                    # sea green stays in the gullies, a little warmed
    sunny = np.where(lit[..., None], rose, .86 * gully + .14 * rose)
    sunny = np.where(fan[..., None], .72 * sunny + .28 * shade, sunny)           # scree is duller than the wall
    out = shade * (1 - g) + sunny * g
    im[on] = out[on]


# ---- woods, meadow, flowers

def swell_row(art):
    """The far edge of the meadow, a soft rise and fall."""
    f = PLAN[art]['field']
    return f + .9 * np.sin(XX / 9.0 + 1.0) + .7 * np.sin(XX / 4.7)


def woods(T, art, p):
    b = swell_row(art)
    g = sun(p, .40)
    for i, (tone, high) in enumerate(((3.0, 5.0 if art else 3.6), (1.8, 3.2 if art else 2.4))):
        tops = high * (.45 + .55 * vn(XX / 6.0, 0 * XX, 1.0, 60 + i)) + 2.0 * (vn(XX / 1.2, 0 * XX, 1.0, 70 + i) - .4)
        m = (YY >= np.round(b - tops)) & (YY <= b + 1)
        T.put(m, 'it_spruce', tone + (.9 * g if i == 0 else .4 * g))


def depth(art):
    """0 at the far edge of the meadow, 1 at the bottom of the panel."""
    b = swell_row(art)
    return np.clip((YY - b) / (63.0 - b), 0, 1)


def ground_light(art, p):
    return sun(p, .40 * (1 - depth(art)))


def meadow(T, art, dark, p):
    """Grass: yellow green far off, deeper near by, with tufts; `dark` is the mask of the long shadows."""
    d = depth(art)
    on = YY >= np.round(swell_row(art))
    tuft = vn(XX / (1.2 + 1.4 * d), YY / (.8 + 1.0 * d), 1.0, 5) - .5
    roll = vn(XX / 15.0, YY / (3.0 + 5 * d), 1.0, 9) - .5
    st = 6.3 - 1.5 * d + 1.5 * tuft * (.5 + d) + 1.6 * roll
    g = ground_light(art, p) * np.where(dark, 0, 1)
    T.put(on, 'it_meadow', whole(st - np.where(dark, 2.1, 1.8) * (1 - g) + .9 * gust(art, p), 4))


_FLOWERS = {}


def flowers(art):
    """Every dandelion of the meadow: column, row, size (-1 a far fleck to 3 a near one), brightness. In clumps, closer together and smaller with distance."""
    if art in _FLOWERS:
        return _FLOWERS[art]
    P = PLAN[art]
    r = np.random.RandomState(12)
    d, b = depth(art), swell_row(art)
    out = []
    x0, foot, k = P['hut']
    gx, gy = P['guard']
    keep = box(x0 - 3, foot - 14 * k, x0 + 21 * k + 1, foot) | box(gx - 3, gy - 14, gx + 9, gy) | box(gx - 6, gy, gx + 12, 63) | box(P['flower'][0] - 5, P['young'] - 11, P['flower'][0] + 14, 63)
    sx, sy, a, c = P['snow']
    keep |= poly([(x0, foot - 5 * k), (x0, foot + 1), (x0 - 20 * k, foot - 1), (x0 - 15 * k, foot - 4 * k)])           # the hut's shadow
    keep |= np.hypot((XX - sx) / (a + 2.0), (YY - sy) / (c + 3.0)) < 1
    for cx, cy, big in CROCUS[art]:
        keep |= box(cx - 4, cy - 4, cx + 4, cy + 3)
    clump = vn(XX / (3.0 + 6.0 * d), YY / (1.6 + 4.5 * d), 1.0, 25)            # where they stand together
    for _ in range(9000):
        xi, t = r.randint(0, 64), r.uniform(0, 1) ** 1.3
        yi = int(round(b[0, xi] + 1 + t * (62.5 - b[0, xi])))
        if keep[yi, xi] or clump[yi, xi] < (.34 if art else .28) + .08 * t:
            continue
        size = -r.randint(0, 2) if t < .24 else 1 if t < .46 else 2 if t < .68 else 3
        w, v = (3, 3, 4, 5)[max(size, 0)], (2, 3, 4, 5)[max(size, 0)]
        if any(abs(xi - q[0]) < w and abs(yi - q[1]) < v for q in out):
            continue
        out.append((xi, yi, size, r.randint(0, 3)))
    out.sort(key=lambda q: (q[1], q[0]))
    _FLOWERS[art] = out
    return out


SHAPES = {                                                                     # open, half shut, shut; y lit petals, o deep gold, g green
    -1: (['y'], ['o'], ['g']),
    0: (['yo'], ['og'], ['gg']),
    1: (['yY', 'oy'], ['oy', 'gG'], ['.o', 'gG']),
    11: (['.y', 'oY'], ['.o', 'gy'], ['.g', 'gG']),
    21: (['Yy', 'go'], ['yo', 'gg'], ['o.', 'Gg']),
    2: (['yYy', 'oyo', '.g.'], ['.y.', 'oyo', '.g.'], ['.o.', '.G.', '.g.']),
    3: (['yYYy', 'oyyo', '.oo.', '.g..', '.g..'], ['.yy.', 'oyyo', '.GG.', '.g..', '.g..'], ['.oo.', '.GG.', '.Gg.', '.g..', '.g..']),
}


def gust(art, p):
    """The breath of wind that comes with the cloud: one soft hump that crosses the meadow from the left."""
    d = depth(art)
    q = np.abs(XX - (-14 + 8.0 * (p - 12) + 9 * d)) / 11.0
    return np.where((q < 1) & (p >= 12), np.cos(np.pi / 2 * np.minimum(q, 1)) ** 2, 0)


def bloom(T, art, p):
    g, near, wind = ground_light(art, p), depth(art), gust(art, p)
    for x, y, size, tone in flowers(art):
        v = g[y, x]
        state = 0 if v > .7 else 1 if v > .3 else 2
        up = .5 * v + .25 * tone - 1.2 * (1 - near[y, x]) * (size < 1)
        ink = dict(y=('it_dandelion', 6.6 + up), Y=('it_dandelion', 7.6 + up), o=('it_dandelion', 4.4 + up), g=('it_meadow', 2.4 + 1.4 * v), G=('it_meadow', 4.0 + 1.6 * v))
        if size < 1:
            ink['g'] = ('it_meadow', 5.2 + v)
            ink['o'] = ('it_dandelion', 4.8 + v)
        rows = SHAPES[size + 10 * tone if size == 1 else size][state]
        nod = int(size > 1 and wind[y, x] > .55)                               # the head bends, the stalk stays
        T.sprite(rows[:2], x - len(rows[0]) // 2 + nod, y - len(rows) + min(2, len(rows)), ink)
        T.sprite(rows[2:], x - len(rows[0]) // 2, y, ink)


def snow(T, art, p):
    """The last patch of old snow, thin at its edge, with crocuses round it."""
    x, y, a, b = PLAN[art]['snow']
    g = ground_light(art, p)
    m = np.zeros((64, 64), bool)
    for row, end in zip(range(y - 2, y + 3), (.22, .56, .93, .8, .4)):             # each row ends somewhere else: a melting edge, not a slab
        m |= (YY == row) & (XX <= round(x + end * a))
    T.put(shifted(m, 0, 1) & ~m, 'it_meadow', 1.6 + g)
    T.put(m, 'it_whiteice', whole(np.where(shifted(m, 0, -1), 4.2, 2.6) + 1.5 * g + .9 * ~shifted(m, 0, 1) + .5 * (vn(XX / 3.0, YY / 1.6, 1.0, 89) - .5), 4))
    for cx, cy, big in CROCUS[art]:
        v = g[min(63, cy), max(0, min(63, cx))]
        ink = dict(c=('it_crocus', 5.0 + v), C=('it_crocus', 6.8 + v), k=('it_crocus', 3.0 + v), g=('it_meadow', 2.6 + v), o=('it_dandelion', 6.0))
        T.sprite(['C.c', 'cCk', '.k.', '.g.'] if big else ['Cc', 'ck', 'g.'], cx - 1, cy, ink)


CROCUS = {True: [(4, 50, 0), (9, 51, 0), (15, 57, 1), (12, 60, 1), (7, 62, 1), (17, 61, 1), (2, 61, 1)], False: [(4, 53, 0), (9, 54, 0), (14, 59, 1), (11, 62, 1), (6, 63, 1), (16, 63, 1)]}


# ---- the hut, the stone, the shadows

def hut(T, art, p):
    """An old hay hut: boards gone grey, wide eaves, a roof of long shingles held down by a few stones, a plain plank door."""
    x, f, k = PLAN[art]['hut']
    g = float(sun(p, .40 * (1 - depth(art)[int(f), int(x)])))
    w, high, rise, deep = 14 * k, 6 * k, 6 * k, 5 * k
    end = poly([(x + w, f + 1), (x + w + deep, f), (x + w + deep, f - high), (x + w + deep / 2, f - high - rise), (x + w, f - high + 1)])
    front = box(x, f - round(high), x + round(w) - 1, f)
    T.put(front, 'it_haywood', whole(3.4 + 1.5 * g - .9 * ((YY - f) % 2 == 0) + .8 * (vn(XX / 3.0, YY, 1.0, 14) - .5), 2))
    T.put(end, 'it_haywood', whole(3.8 + 2.7 * g - .8 * (XX % 2 == 0) + .6 * (vn(XX, YY / 3.0, 1.0, 15) - .5), 2))
    T.put(front & (YY <= f - round(high) + 1), 'it_haywood', 1.4 + .6 * g)         # under the eaves
    dx = x + round(2 * k)
    T.put(box(dx, f - round(4 * k), dx + round(3 * k), f), 'it_haywood', whole(1.4 + .5 * (XX % 2 == 0) + .5 * g, 2))
    roof = poly([(x - 2, f - high + 1), (x + w + .6, f - high + 1), (x + w + deep / 2 + 1, f - high - rise - 1), (x + 2, f - high - rise - 1)])
    T.put(roof, 'it_shingle', whole(3.4 + 1.8 * g - .8 * ((YY - f) % 2 == 0) + 1.1 * (vn(XX / 1.3, YY, 1.0, 16) - .5), 2))
    T.lift(roof & ~shifted(roof, 0, 1), 1.2)
    n = 6
    for i in range(2 * n - (1 if art else 3)):                                                  # the lit edge of the gable
        t = i / (2 * n)
        T.dot(x + w + deep / 2 + t * (deep / 2 + .4), f - high - rise - 1 + t * (rise + 1), 'it_shingle', 4.6 + 1.6 * g)
    if art:
        for sx, sy in ((x + 3, f - 10), (x + 9, f - 9), (x + 13, f - 11)):
            T.put(box(sx, sy, sx + 1, sy), 'it_drystone', 4.6 + 1.2 * g)


def shadows(art, sprites):
    """The mask of the long shadows: the sun is low behind us at the right, so they run to the left and a little away."""
    x, f, k = PLAN[art]['hut']
    m = poly([(x + 5 * k, f - 2), (x + 15 * k, f + 1), (x - 1, f + 1), (x - 24 * k, f - 1.5), (x - 18 * k, f - 4.4 * k), (x, f - 4)])
    for on, foot in sprites:
        ys, xs = np.nonzero(on)
        for y, q in zip(ys, xs):
            h = foot - y
            u, v = int(round(q - 1.5 * h)), int(round(foot - .20 * h))
            if 0 <= u < N and 0 <= v < N:
                m[v, max(0, u - 1):u + 1] = True
    return m


STONE = ['...ttttttttt...',
         '.tTTTTTTlTTTtt.',
         'tsTTsTTTTTlTTTT',
         'ssssTTsTTTTTTTT',
         'ddsssssTTsTTlTT',
         'ddsdsssssTTTsTT',
         '.dddsddsssssTT.',
         '..dddddddsss...']


def stone(T, art, p):
    x, f = PLAN[art]['guard']
    g = float(sun(p, .06))
    ink = dict(t=('it_drystone', 5.0 + 1.8 * g), T=('it_drystone', 4.2 + 1.5 * g), s=('it_drystone', 3.0 + .8 * g), d=('it_drystone', 1.8 + .4 * g), l=('it_dandelion', 3.6 + g))
    return T.sprite(STONE, x - 4, f + 8, ink)


# ---- the marmots: E ear, D dark crown, b back, B lit fur, c chest, C lit chest, w muzzle, n nose, e eye, a paw, f foot, t tail
HEADS = {'ahead': ['.EDD..',
                   'DDDDD.',
                   'bDDeDn',
                   'bbDwww',
                   '.bbww.'],
         'up': ['.EDDn.',
                'DDeDww',
                'bDDww.',
                'bbbw..',
                '.bbb..']}
BODY = ['.bbbBc.',
        'bbbbBcC',
        'bbbBcaa',
        'bbbBcca',
        'bbbbBcC',
        'bbbbBcC',
        'bbbbBcC',
        '.bbbBff',
        'tt.fff.']
YOUNG = {
    'reach': ['...ED..', '.nDeDb.', 'wwwDbb.', '.wwDbb.', '..acbb.', 'aaacbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'bite': ['...ED..', 'nwDeDb.', 'wwwDbb.', 'mm.Dbb.', '.wacbb.', 'aaacbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'start': ['...DE..', '..DDDb.', '.DeDDb.', 'nwwDbb.', '.wwbbbb', 'aaccbbb', '..ccbbb', '..ccbbb', '..ff.tt'],
    'stare': ['..DE...', '.DDDb..', 'DeDDbb.', 'nwwDbb.', '.wwbbbb', '.accbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'away': ['.n.DE..', 'wweDDb.', '.wwDDb.', '..wDbb.', '..cbbbb', '.accbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'tap': ['..DE...', '.DDDb..', 'DeDDbb.', 'nwwDbb.', 'aaabbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
}


def fur(g, dim=0.0):
    d = 1.0 * g - dim
    return dict(E=('it_marmot', 6.0 + d), D=('it_marmot', 2.3 + d), b=('it_marmot', 3.6 + d), B=('it_marmot', 5.0 + 1.2 * d), c=('it_marmot', 6.2 + d), C=('it_marmot', 7.4 + d), w=('it_marmot', 7.4 + d), n=('it_marmot', .2), e=('it_marmot', 0),
                m=('it_flesh', 4.0), a=('it_marmot', 2.0 + .6 * d), f=('it_marmot', 2.4 + .6 * d), t=('it_marmot', 2.4 + d))


def guard(T, art, p):
    x, f = PLAN[art]['guard']
    ink = fur(float(sun(p, .10)))
    kind = at_pose(GUARD, p)
    body = T.sprite(BODY, x, f, ink)
    if kind == 'young':                                                        # looks down to the left
        return body | T.sprite(HEADS['ahead'], x - 1, f - 8, ink, True)
    return body | T.sprite(HEADS['up' if kind == 'sun' else 'ahead'], x + 1, f - 9 + (kind == 'nod'), ink)


def young(T, art, p):
    x, f = PLAN[art]['flower'][0], PLAN[art]['young']
    ink = fur(float(sun(p, .02)), -.5)
    kind, dx = at_pose(CHILD, p)
    if kind in ('hide', 'whistle'):                                            # its back to the flower
        return T.sprite(YOUNG['stare' if kind == 'hide' else 'away'], x + dx, f, ink, True)
    return T.sprite(YOUNG[kind], x + dx, f - (kind == 'start' and p > 20), ink)


BIG = {'open': ['.yYYYy.', 'yYYYYYy', 'oyYoYyo', '.oyyoo.', '..GG...'],
       'half': ['.y.Y.y.', '.yYYYy.', '..oyo..', '..GGg..', '...G...'],
       'shut': ['...y...', '..oyG..', '..GGg..', '..GGg..', '...G...']}


def big_flower(T, art, p):
    """The finest dandelion of them all, as tall as the young marmot, with its toothed leaves."""
    x, f = PLAN[art]['flower']
    g = float(sun(p, .02))
    ink = dict(y=('it_dandelion', 7.0 + .6 * g), Y=('it_dandelion', 8.2 + .6 * g), o=('it_dandelion', 4.8 + .6 * g), G=('it_meadow', 5.0 + g), g=('it_meadow', 3.0 + g))
    lean = at_pose(LEAN, p)
    for i in range(1, 7):
        T.dot(x + round(lean * i / 7.0), f - i + 1, 'it_meadow', 5.4 + g if i > 1 else 3.0)
    for pts in ([(-1, 0), (-2, -1), (-3, -1), (-4, -2), (-5, -1)], [(1, 0), (2, -1), (3, -1), (4, 0)], [(-1, -1), (-2, -2), (-3, -3)]):
        for i, j in pts:
            T.dot(x + i, f + j, 'it_meadow', 3.0 + .8 * g)
    T.sprite(BIG[at_pose(FLOWER, p)], x - 3 + lean, f - 6, ink)


# ---- the tale, by pose: frame 0 is the last full sun, the young one about to bite
FLOWER = {0: 'open', 4: 'half', 5: 'shut', 27: 'half', 28: 'open'}
LEAN = {0: 0, 11: -1, 12: 0}
CHILD = {0: ('reach', 3), 3: ('bite', 3), 6: ('start', 6), 9: ('stare', 5), 11: ('tap', 4), 12: ('stare', 5), 14: ('hide', 1), 18: ('whistle', 1), 23: ('hide', 1), 29: ('start', 6), 30: ('stare', 5), 31: ('reach', 3)}
GUARD = {0: 'ahead', 13: 'young', 24: 'sun', 28: 'ahead'}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    P = PLAN[art]
    im[:] = colours('it_evensky', whole(sky_steps(P['sky'], YY), 4))
    peaks(im, art, p)
    T = Tones()
    S = Tones()
    casts = [(guard(S, art, p), P['guard'][1] + 7), (stone(S, art, p), P['guard'][1] + 7), (young(S, art, p), P['young'])]
    woods(T, art, p)
    meadow(T, art, shadows(art, casts), p)
    snow(T, art, p)
    bloom(T, art, p)
    hut(T, art, p)
    stone(T, art, p)
    guard(T, art, p)
    big_flower(T, art, p)
    young(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meadow under the peaks')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('it_evensky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
