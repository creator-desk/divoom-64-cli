"""mendota-iceboats: a gust lifts a runner of an iceboat off the ice and takes a skater's red hat, and the runner catches the hat; Wisconsin, the opener, for 24 January 2028, on a 64x64 LED panel.

The picture. Lake Mendota at Madison on a clear January morning, seen from close above the ice. The ice is pale, matt and swept by the wind, and a few windows of dark clear ice show in it, crossed by white cracks. Blue shadows lie flat on it, behind the runners run thin straight tracks, behind the skates two curved ones. A slim iceboat, a closed blue hull with a varnished deck and plank, sails beside a skater, both the same way, so they keep their places while the ice slides past.
Two more iceboats sail a round behind them. Bare woods, a few roofs and the small pale stone dome of the Capitol stand on the far shore. The sun is low and outside the picture at the left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The windward runner is high off the ice, and a red woollen hat hangs on the end of its plank. The plank slopes down toward the pilot, so the hat slides to the pilot's mitten. The pilot holds it up, the skater waves, and while the runner comes down the hat is tossed across. It lands over the skater's eyes; the runner touches the ice with a little dust. The skater pushes the hat up, waves and looks ahead again.

How the loop closes. The next gust comes over the ice from the left as a low veil of blown snow. It takes the hat, which tumbles onto the end of the runner plank just as the same gust lifts that runner. The boat rises to its highest, and the hat is where it was. Nobody and nothing leaves the picture. The two boats behind each sail half a round in a loop and take each other's place.

The face. The shore lies on row 39 instead of 32 and the near boat carries a rig of 0.57 of the height, so its mast stays below row 28; clock and date stand on plain blue sky with the dark text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (the International DN class and its association on the boats; the University of Wisconsin and the Wisconsin Historical Society on iceboating in Madison; the state's page on the Capitol and the Society of Architectural Historians). People have sailed and raced iceboats at Madison for more than a hundred years. An iceboat has a narrow hull, a plank across it with a runner at each end and a third runner that steers. A DN is 3.7 m long and 2.4 m wide over the runners, with a mast of 4.9 m; other classes are larger. When the wind is strong the windward runner lifts. The Capitol stands on a hill between two lakes, and its dome is white granite.

Sizes. 10 px to the metre at the near boat in the art and 8.2 on the face. The hull is 5.5 m long and is seen mostly end on, the plank 4.1 m, the mast 5 m. The greatest heel is 12.6 degrees, which lifts the windward runner about 0.9 m; the other two stay on the ice.

Where it departs from them. The boat is of no real class. The dome is 7 px wide and would be about 3, and its granite is painted warmer than it is. The sun would throw longer shadows in January, and the ice mirrors the sail at a third of its height. Heads are larger than life, and the skater is a small grown-up beside the pilot. Boat and skater move far slower than an iceboat sails, and nobody would skate this close to one. The dome carries no figure. Sails carry no letters, numbers or class marks.

Set here for the series: the wi_* ramps and the text pairs; `ground_at`, `on_ice`, `scratch`, `ice`, `drifting`, `within`, `cast`, `shore`, `dome`, `View`, `gust`, `puff`, `thick`, `stroke`, `limb`, and the two heads with the hat.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mendota-iceboats'
FRAMES, SPEED = 48, 200
META = {"title": "Iceboats", "category": "creative",
        "description": "Slim wooden iceboats with tall white sails race over Lake Mendota on a bright January morning, Madison's white dome small on the shore. A gust takes a skater's red hat and lifts a runner off the ice, and the runner catches the hat. "
                       "#iceboat #wisconsin #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, floodlit nights, lamplight and the blue before dawn
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'wi_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'wi_blueice': pk.make_ramp(['#0C1C34', '#183654', '#2A5878', '#5086A6', '#8EB8D2', '#DCECF0']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'wi_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'wi_redsand': pk.make_ramp(['#2A1430', '#5E2838', '#9A4238', '#C86E4E', '#EAA67E', '#FCDEBE']),
    'wi_honeyice': pk.make_ramp(['#4A2E3E', '#8A5A40', '#C8904A', '#E8BC6C', '#F8E2A8', '#FFF8E4']),
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_pine': pk.make_ramp(['#34181C', '#703C24', '#AC6C34', '#D49A54', '#EEC68A', '#FCE8C2']),
    'wi_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'wi_floodnight': pk.make_ramp(['#060C22', '#101E46', '#203C74', '#4C74A8', '#9EC0DC', '#F2F6F2']),
    'wi_lakeblue': pk.make_ramp(['#0A1C4A', '#123A78', '#1E60A6', '#4A92CA', '#98C6E2', '#E4F2F4']),
    'wi_glaze': pk.make_ramp(['#2E4274', '#5A7CAE', '#8EB4D4', '#BEDAE8', '#E6F4F6', '#FFFFFF']),
    'wi_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'wi_neonaqua': pk.make_ramp(['#06182E', '#0A4660', '#128C9C', '#3CCEC8', '#98F0DE', '#EEFFF6']),
    'wi_curd': pk.make_ramp(['#5E5470', '#9C8C94', '#CEBCA8', '#EADCBE', '#F8F0DA', '#FFFCF0']),
    'wi_vat': pk.make_ramp(['#141C2C', '#38485E', '#647A90', '#98AEBC', '#CAD8DC', '#F8FAF4']),
    'wi_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'wi_openwater': pk.make_ramp(['#060E1C', '#0E2034', '#1E3C54', '#4A6A7C', '#A89E88', '#F2DCA8']),
    'wi_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'wi_holstein': pk.make_ramp(['#100E1A', '#2C2834', '#6C5E62', '#B4A296', '#E8DAC4', '#FFF8E8']),
    'wi_batter': pk.make_ramp(['#3C1A18', '#84461E', '#C8802C', '#EAB04E', '#F8D88C', '#FFF4D0']),
    # ---- from Spain (sp_*) and through it from earlier series, unchanged
    'wi_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'wi_lowsun': pk.make_ramp(['#45447E', '#7A689E', '#BC8A9E', '#ECB28C', '#FCD68E', '#FFF2C8']),
    'wi_dusk': pk.make_ramp(['#221E4C', '#463A78', '#7E5694', '#C07E92', '#EEB08C', '#FFE2B0']),
    'wi_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'wi_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'wi_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'wi_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'wi_limerange': pk.make_ramp(['#2C3C6C', '#4A6298', '#7290BC', '#AAB4C6', '#DCCDB8', '#F8E6C4']),
    'wi_whitewash': pk.make_ramp(['#5C5A90', '#8E88B6', '#BEB4D0', '#E4D6D8', '#F8ECDA', '#FFFAEE']),
    'wi_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'wi_ochrewall': pk.make_ramp(['#4C2C44', '#84504E', '#BC7C4A', '#E0A650', '#F4CC80', '#FFEEC2']),
    'wi_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'wi_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'wi_lava': pk.make_ramp(['#120E1C', '#281E2C', '#46343C', '#6E5250', '#A07E6C', '#D8B494']),
    'wi_blackash': pk.make_ramp(['#0E0E1A', '#20202E', '#383844', '#585860', '#868486', '#C4BCB0']),
    'wi_granite': pk.make_ramp(['#2E2C48', '#565470', '#86828E', '#B4AAA6', '#DCCCB6', '#F8ECD0']),
    'wi_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'wi_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'wi_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'wi_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'wi_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'wi_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'wi_pinkdusk': pk.make_ramp(['#2C3060', '#565088', '#93699C', '#D088A0', '#F2B0A8', '#FFE2C4']),
    'wi_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'wi_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'wi_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'wi_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'wi_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'wi_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'wi_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'wi_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'wi_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'wi_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'wi_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'wi_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'wi_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'wi_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'wi_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'wi_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'wi_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'wi_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'wi_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'wi_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'wi_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'wi_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'wi_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'wi_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'wi_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'wi_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'wi_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'wi_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'wi_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'wi_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'wi_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'wi_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'wi_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'wi_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'wi_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'wi_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'wi_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'wi_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'wi_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'wi_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'wi_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    'wi_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'wi_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'wi_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'wi_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'wi_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'wi_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'wi_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'wi_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'wi_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'wi_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'wi_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'wi_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'wi_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'wi_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'wi_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'wi_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'wi_wetstone': pk.make_ramp(['#1E2432', '#363E4C', '#535C68', '#7A828A', '#AAB0B0', '#E0E0D6']),
    # ---- from North Dakota (nd_*), unchanged
    'wi_prairiesnow': pk.make_ramp(['#383E78', '#5C64A2', '#8A8CC2', '#BBB1CE', '#F0CCB8', '#FFECD0']),
    'wi_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'wi_rinkice': pk.make_ramp(['#50688A', '#7A96B2', '#A8C0D0', '#CEDEE4', '#EAF2F0', '#FFFFFA']),
    'wi_rinkred': pk.make_ramp(['#4A1428', '#8C2036', '#C83A44', '#E87070', '#F6AEA6', '#FFE6DC']),
    'wi_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
    'wi_amberlamp': pk.make_ramp(['#2A2038', '#6A3A30', '#BC6A24', '#F4A030', '#FFD27A', '#FFF6D8']),
    'wi_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'wi_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'wi_stove': pk.make_ramp(['#1C1420', '#5A1E22', '#B23C20', '#EC7A2C', '#FCC058', '#FFF2C0']),
    'wi_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'wi_halo': pk.make_ramp(['#54709A', '#8098BA', '#B4B8C4', '#E4CDA8', '#FBE4B0', '#FFFAE0']),
    'wi_floodlight': pk.make_ramp(['#0C1430', '#20305A', '#4A5C88', '#8E9CB4', '#D6D8D2', '#FFFAE6']),
    'wi_birch': pk.make_ramp(['#40384E', '#74687C', '#A89CA4', '#D2C6C0', '#F0E6D8', '#FFFAEE']),
    'wi_fox': pk.make_ramp(['#2A1420', '#6A2A1E', '#B4501E', '#E4823A', '#F8BE80', '#FFF0D8']),
    'wi_slatecloud': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'wi_frostsky': pk.make_ramp(['#24406C', '#3A5E90', '#5E84AE', '#A2B4B8', '#E8CE98', '#FFEAB4']),
    'wi_frostearth': pk.make_ramp(['#3E2C38', '#6A4C44', '#9A7858', '#C8AC80', '#E8D8B0', '#FFF6DC']),
    'wi_frostshade': pk.make_ramp(['#2E3452', '#4A5474', '#6E7EA0', '#9AAEC6', '#C6D4E0', '#EEF2EE']),
    'wi_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'wi_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'wi_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'wi_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'wi_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'wi_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'wi_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'wi_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'wi_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'wi_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'wi_apricotdawn': pk.make_ramp(['#26305E', '#4C4E86', '#8C6692', '#DA8C82', '#FBBA7C', '#FFEABA']),
    # ---- from New Hampshire (nh_*), unchanged
    'wi_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'wi_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'wi_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'wi_owl': pk.make_ramp(['#2C2836', '#5C5864', '#9698AA', '#CACDD8', '#ECEAE6', '#FFFCF2']),
    'wi_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),
    'wi_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'wi_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    'wi_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
})
# drawn in quarter steps
FINE = ('wi_icemorning', 'wi_blueice', 'wi_whiteice', 'wi_floodnight', 'wi_lakeblue', 'wi_openwater', 'wi_lampamber', 'wi_clearmorning', 'wi_lowsun', 'wi_dusk', 'wi_beforedawn', 'wi_bluedusk',
        'wi_pinkdusk', 'wi_paleday', 'wi_rosedusk', 'wi_pearl', 'wi_mist', 'wi_sunrise', 'wi_night', 'wi_bluehour', 'wi_morning', 'wi_late', 'wi_overcast', 'wi_river', 'wi_blackwater', 'wi_ice',
        'wi_foam', 'wi_citywater', 'wi_snow', 'wi_snowshade', 'wi_rime', 'wi_alpen', 'wi_cloudsea', 'wi_slate', 'wi_spray', 'wi_apricotdawn', 'wi_prairiesnow', 'wi_drift', 'wi_rinkice',
        'wi_greenhole', 'wi_halo', 'wi_floodlight', 'wi_slatecloud', 'wi_nightsnow', 'wi_lampsnow', 'wi_rimesun', 'wi_scud', 'wi_hardblue', 'wi_blackriver', 'wi_frostsky', 'wi_wintersea',
        'wi_shoreice', 'wi_sunice')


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

# hor: the row where the lake ends; at: column and row of the ice under the middle of the near boat's plank; px: pixels to the metre; tilt: how much of a depth is seen as height; rig: the mast's height against the art's; sky: steps by row
PLAN = {
    True: dict(hor=32, at=(42.0, 54.0), px=10.0, tilt=.29, rig=.94, foot=1.0, skater=(8, 58), sky=[(0, 1.2), (12, 1.8), (22, 3.2), (28, 4.6), (31, 5.4)], dome=(21, 31), skates=3.0, round=(40.0, 38.4, 21.0, 2.4)),
    False: dict(hor=39, at=(43.5, 60.0), px=8.2, tilt=.27, rig=.57, foot=1.12, skater=(8, 61), sky=[(0, 2.6), (12, 2.8), (25, 3.0), (32, 3.2), (38, 3.8)], dome=(20, 38), skates=3.4, round=(41.0, 44.8, 19.0, 2.2)),
}
HEAD = np.radians(111)                                                        # where the near boat points: 0 right, 90 away from us, 180 left
PACE = .20                                                                    # metres of ice that pass at every pose


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


def stroke(T, a, b, name, step):
    """A line one pixel thick."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- sky and shore
def shore(T, art):
    P = PLAN[art]
    H = P['hor']
    st = sky_steps(P['sky'], YY) + .5 * np.clip(1 - XX / 40.0, 0, 1) * np.clip((YY - (6 if art else 25)) / 14.0, 0, 1)
    T.put(YY < H, 'wi_icemorning', whole(st, 4))
    # low wooded hills far round the bay, then the near shore with roofs between bare trees
    far = H - 2.6 - 1.7 * vn(XX / 13.0, 0 * XX, 1.0, 5)
    T.put((YY >= np.round(far)) & (YY < H), 'wi_snowshade', whole(3.4 + .5 * (vn(XX / 3.0, YY, 1.0, 6) - .5), 2))
    x0, y0 = P['dome']
    hill = H - 2.0 - 2.0 * np.exp(-((XX - x0) / 11.0) ** 2) - 1.2 * vn(XX / 4.0, 0 * XX, 1.0, 7)
    T.put((YY >= np.round(hill)) & (YY < H), 'wi_hillside', whole(2.4 + 1.3 * (vn(XX / 1.7, YY / 1.4, 1.0, 8) - .4), 2))
    for x, y, w, name, v in ROOFS:
        x, y = x + x0, H - y
        if not art and x < 14:                                                 # on the face the skater's head stands there
            continue
        T.put(box(x, y, x + w - 1, H - 1), name, v)
        T.put(box(x, y, x + w - 1, y), 'wi_rinkice', 4.4)
    dome(T, x0, H - 4)


ROOFS = [(-15, 2, 3, 'wi_brick', 4.0), (-10, 3, 3, 'wi_drystone', 4.0), (9, 3, 4, 'wi_brick', 3.6), (15, 2, 3, 'wi_drystone', 4.4), (21, 3, 3, 'wi_barnred', 3.6), (29, 2, 4, 'wi_drystone', 4.0), (36, 3, 3, 'wi_brick', 3.8)]
DOME = ['...l...',
        '...w...',
        '..lww..',
        '.llwws.',
        'llwwwss',
        'llwwwss',
        '.lawas.',
        '.lawas.']


def dome(T, x, foot):
    """The Capitol, as small as a hill of roofs allows: a round dome of warm white stone on a drum with shaded gaps, low wings to both sides, and no figure on top."""
    T.put(box(x - 6, foot + 1, x + 6, foot + 3), 'wi_whitestone', 4.2)
    T.put(box(x + 1, foot + 1, x + 6, foot + 3), 'wi_whitestone', 2.8)
    T.put(box(x - 6, foot + 1, x, foot + 1), 'wi_whitestone', 5.2)
    T.sprite(DOME, x - 3, foot + 1, dict(l=('wi_whitestone', 7.0), w=('wi_whitestone', 5.2), s=('wi_whitestone', 3.4), a=('wi_whitestone', 1.2)))


# ---- the ice
PALE, CLEAR = 'wi_rinkice', 'wi_blueice'                                     # swept matt ice, and the windows of clear ice in it
SUN = (.62, -.80)                                                             # how far a shadow falls to the right and toward us (negative), for each metre of height
# the windows: share of a loop on the boat's way, metres to its left, corners (metres right, metres away)
WINDOWS = [(.90, -.4, [(-2.1, -.1), (-1.0, 1.3), (.5, .9), (1.0, 1.5), (1.9, .3), (1.2, -.4), (.9, -1.4), (-.7, -.9)]),
           (.42, 3.1, [(-1.4, .3), (-.3, 1.2), (.9, .8), (1.4, -.3), (.2, -.7), (-.5, -1.3)]),
           (.40, -2.1, [(-1.2, .1), (-.4, 1.1), (1.0, .8), (1.3, -.5), (.1, -1.0)]),
           (.68, 1.5, [(-.8, .1), (-.2, .75), (.7, .35), (.4, -.6)])]
# the cracks that go through each window and run on over the pale ice: lines of corners from the window's middle, metres along the way and to its left.
# They run mostly along the way: a line across it jumps at every pose.
CRACKS = [[[(-2.5, .30), (-1.0, .35), (.3, -.10), (1.2, .05), (2.4, -.15)], [(.3, -.10), (.9, -.85)]],
          [[(-2.2, -.4), (-.5, .1), (.8, -.2), (2.0, .3)], [(-.5, .1), (.3, .8)]],
          [[(-1.9, .2), (-.2, -.2), (1.6, .25)]],
          [[(-1.1, -.1), (.9, .05)]]]
BUBBLES = [(-1.25, .15), (-.95, .35), (.75, .55), (-.1, -.55)]
# low lobes of swept snow: share of a loop, metres to the left, half its length and width
LOBES = [(.30, 1.0, 1.7, 1.0, 31), (.84, 5.0, 2.0, 1.2, 37), (.25, -3.6, 1.8, 1.1, 43)]


def ground_at(art):
    """Every ice pixel in metres: right of and away from the boat, and the pixels to the metre there."""
    P = PLAN[art]
    d = np.maximum(YY - P['hor'] + .5, .5)
    d0 = P['at'][1] - P['hor'] + .5
    sc = P['px'] * d / d0
    F = d0 / P['tilt']
    return (XX - P['at'][0]) / sc, F / P['px'] * (d0 / d - 1), sc, d / d0


def on_ice(art, a, b):
    """Column and row of a point of the ice, a metres along the boat's way and b metres to its left; None behind the eye."""
    P = PLAN[art]
    c, n = np.cos(HEAD), np.sin(HEAD)
    d0 = P['at'][1] - P['hor'] + .5
    F = d0 / P['tilt'] / P['px']
    X, Z = a * c - b * n, a * n + b * c
    q = 1 + Z / F
    if q < .2:
        return None
    return P['at'][0] + P['px'] * X / q, P['hor'] - .5 + d0 / q


def scratch(T, art, a0, b0, a1, b1, up, white=None, first=.30):
    """A thin line on the ice between two points: `up` steps on the pale ice, and a step of its own in a window of clear ice. Fainter toward the horizon."""
    on = np.zeros((N, N), bool)
    for t in np.linspace(0, 1, 160):
        q = on_ice(art, a0 + (a1 - a0) * t, b0 + (b1 - b0) * t)
        if q is not None:
            x, y = int(round(q[0])), int(round(q[1]))
            if 0 <= x < N and 0 <= y < N:
                on[y, x] = True
    on &= ~T.cut                                                              # where two lines cross, one of them is enough
    T.cut |= on
    far = np.clip((ground_at(art)[3] - first) / .3, 0, 1)
    T.lift(on & T.isa(PALE), up * far)
    if white is not None:
        T.put(on & T.isa(CLEAR) & (far > .1), CLEAR, white)


def within(a, b, pts):
    """The points (arrays a, b) inside a polygon of corners, both in metres on the ice."""
    on = np.zeros(np.shape(a), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((y0 > b) != (y1 > b)) & (a < (x1 - x0) * (b - y0) / (y1 - y0) + x0)
    return on


def drifting(art, p, at, off):
    """Where a thing on the ice lies at this pose, metres right of and away from the boat, once for every lap in sight."""
    c, n, way = np.cos(HEAD), np.sin(HEAD), PACE * BEATS
    for lap in (-1, 0, 1, 2):
        a = (at + lap) * way - PACE * p
        yield a * c - off * n, a * n + off * c


def ice(T, art, p):
    """Pale swept ice, matt and nearly plain, with a few windows of dark clear ice in it; white cracks run through both."""
    P = PLAN[art]
    on = YY >= P['hor']
    X, Z, sc, near = ground_at(art)
    c, n = np.cos(HEAD), np.sin(HEAD)
    T.put(on, PALE, whole(np.interp(near, [0, .3, .8, 1.4], [3.4, 3.3, 3.0, 2.7]), 4))
    for at, off, long, wide, seed in LOBES:
        for x, z in drifting(art, p, at, off):
            r = np.hypot((X - x) / long, (Z - z) / wide) + .5 * (vn((X - x) * 1.4 + 9, (Z - z) * 1.2 + 9, 1.0, seed) - .5)
            T.lift(on & (r < 1) & (near > .72), .5)
    seen = []
    for (at, off, pts), lines in zip(WINDOWS, CRACKS):
        for x, z in drifting(art, p, at, off):
            clear = float(np.interp(z, [.7, 1.9], [1, 0]))                         # far off a window melts into the pale ice, all of it at once
            m = on & within(X - x, Z - z, pts)
            if clear < .05 or not m.any():
                continue
            seen.append((x, z, lines, clear))
            inner = shifted(m, 1, 0) & shifted(m, -1, 0) & shifted(m, 0, 1) & shifted(m, 0, -1)
            T.put(m, CLEAR, whole(np.where(inner, 7.5 - 4.2 * clear, 7.5 - 1.9 * clear), 4))
            for u, v in BUBBLES:
                i = np.unravel_index(np.argmin(np.hypot(X - x - u, Z - z - v)), X.shape)
                if inner[i] and near[i] > .8:
                    T.lift((YY == i[0]) & (XX == i[1]), 2.0 * clear)
    for x, z, lines, clear in seen:
        a, b = x * c + z * n, -x * n + z * c
        for line in lines:
            for (u0, v0), (u1, v1) in zip(line, line[1:]):
                scratch(T, art, a + u0, b + v0, a + u1, b + v1, .6 * clear, 5.2 + 3.6 * clear, .5)


def cast(T, m, by=1.0):
    """A clear blue shadow lying flat: its own blue on the pale ice, a little darker in a window."""
    T.put(m & T.isa(PALE), 'wi_whiteice', whole(1.6 + 0 * XX, 4))
    T.lift(m & T.isa(CLEAR), -.5 * by)


def tracks(T, V, art):
    """What the runners cut: thin straight grooves behind the boat; the windward one stops while its runner is up."""
    for v, a in ((-HALFP, UP - .5), (0, BOW - .4)) + (((HALFP, UP - .5),) if V.a < .01 else ()):
        scratch(T, art, a, v, -9, v, -1.1, 5.0)


def skates(T, art, p):
    """The skater's own two: long curves, stroke after stroke, that slide past with the ice."""
    b0, way = PLAN[art]['skates'], PACE * BEATS
    for side in (0, 1):
        q = [(a, b0 + .28 * np.sin(2 * np.pi * (2 * (a + PACE * p) / way + .5 * side)) + .3 * side) for a in np.arange(.7, -4, -.25)]
        for u, v in zip(q, q[1:]):
            scratch(T, art, *u, *v, -.9, 5.6)


# ---- the near boat, kept in metres: u forward to the bow, v to its windward side (toward us and to the left), z up
UP, HALFP = -1.05, 2.05                                                        # where the plank lies, and half its length
BOW = 3.2
SHAPE = [(-2.3, .20), (-1.8, .28), (-.6, .32), (.7, .27), (2.0, .18), (3.25, .05)]      # half the hull's width along it
KEEL, DECK = .30, .62


class View:
    """The near boat's frame: heel lifts the windward runner, turning everything about the line from the lee runner to the one at the bow."""

    def __init__(self, art, heel):
        P = PLAN[art]
        self.s, self.k, self.rig, self.foot = P['px'], P['tilt'], P['rig'], P['foot']
        self.x, self.y = P['at']
        self.eye = P['at'][1] - P['hor'] + .5                                 # rows from the horizon to the boat's plank on the ice
        self.c, self.n = np.cos(HEAD), np.sin(HEAD)
        self.a = np.radians(heel)
        self.o = np.array([UP, -HALFP, 0.0])
        d = np.array([BOW, 0, 0.0]) - self.o
        self.d = d / np.hypot(d[0], d[1])

    def lifted(self, u, v, z):
        q = np.array([u, v, z], float) - self.o
        ca, sa = np.cos(self.a), np.sin(self.a)
        return self.o + q * ca + np.cross(self.d, q) * sa + self.d * (self.d @ q) * (1 - ca)

    def flat(self, u, v, z):
        X, Y = u * self.c - v * self.n, u * self.n + v * self.c
        q = 1 + Y * self.k * self.s / self.eye                                # further off is smaller, as on the ice
        return self.x + self.s * X / q, self.y - self.eye + (self.eye - self.s * z) / q

    def __call__(self, u, v, z=0.0):
        return self.flat(*self.lifted(u, v, z))

    def up(self, z):
        """A height on the rig: the face carries a shorter one, to keep out of the clock's space."""
        return 1.3 + (z - 1.3) * self.rig if z > 1.3 else z


SHEET = np.radians(17)                                                       # how far the boom is let out to lee


def on_sail(e, z):
    """A point of the sail e metres aft of the mast's line at height z."""
    lean = .115 * (z - DECK)
    return (.66 - lean - e * np.cos(SHEET), -e * np.sin(SHEET), z)


SAIL = [(.03, 1.5), (.03, 2.6), (.03, 3.6), (.03, 4.5), (.03, 5.05), (.22, 5.0), (.62, 4.3), (1.08, 3.4), (1.58, 2.5), (1.92, 1.85), (1.95, 1.6)]


def sail_points(V, turn=1.0):
    pts = [on_sail(e * V.foot, V.up(z)) for e, z in SAIL]
    return [V(*q) if turn > 0 else V.flat(*(V.lifted(*q) * (1, 1, -1))) for q in pts]


def fall(V, q):
    """Where the shadow of a point of the boat lies on the ice."""
    u, v, z = q
    x, y = SUN[0] * z, SUN[1] * z
    return V.flat(u + x * V.c + y * V.n, v - x * V.n + y * V.c, 0)


def under_boat(T, V, art):
    """What the ice shows of the boat: blue shadows of sail, hull, plank and runners, and in the clear windows a soft upright mirror."""
    ribs = [V.lifted(u, s * w, DECK) for s, L in ((1, SHAPE), (-1, SHAPE[::-1])) for u, w in L]
    cast(T, poly([fall(V, V.lifted(*on_sail(e * V.foot, V.up(z)))) for e, z in SAIL]))
    cast(T, poly([fall(V, q) for q in ribs]) | poly([V.flat(q[0], q[1], 0) for q in ribs]))
    a, b = fall(V, V.lifted(UP, HALFP, KEEL)), fall(V, V.lifted(UP, -HALFP, KEEL))
    cast(T, thick(a, b, .9, .9))
    x, y = fall(V, V.lifted(UP, HALFP, .1))
    cast(T, box(round(x) - 3, round(y), round(x) + 3, round(y)))
    clear = T.isa(CLEAR)
    m = poly([V.flat(*(V.lifted(*on_sail(e * V.foot, z)) * (1, 1, -.30))) for e, z in SAIL])
    T.lift(m & clear, 1.0)


def runner(T, V, u, v, long=.40, tall=.26):
    """A steel blade under its chock, its front end curved up."""
    a, b, tip = V(u - long, v, .05), V(u + long * .7, v, .05), V(u + long, v, tall * .6)
    T.put(poly([V(u - long * .8, v, tall), V(u + long * .5, v, tall), (b[0], b[1] + .5), (a[0], a[1] + .5)]), 'wi_steel', 3.0)
    stroke(T, a, b, 'wi_steel', 1.0)
    stroke(T, b, tip, 'wi_steel', 1.6)


def plank(T, V, side):
    a, b = V(UP, 0, KEEL + .02), V(UP, side * HALFP, KEEL - .04)
    T.put(thick(a, b, 1.1, .75), 'wi_varnish', 4.6)
    stroke(T, (a[0], a[1] - .8), (b[0], b[1] - .6), 'wi_varnish', 7.0)


def rig(T, V, art):
    m = poly(sail_points(V))
    at = lambda e, z: V(*on_sail(e * V.foot, V.up(z)))
    head, clew = at(0, 5.05), at(2.1, 1.55)
    down = np.clip((YY - head[1]) / max(1, clew[1] - head[1]), 0, 1)
    T.put(m, 'wi_sailcloth', whole(6.8 - 1.2 * down, 2))
    edge = m & ~(shifted(m, -1, 0) & shifted(m, -1, 1))                           # the leech curls away from the sun
    T.lift(edge, -1.6)
    for z, e, long in ((2.35, 1.66, 1.0), (3.25, 1.16, .8), (4.15, .7, .6)):       # three battens reach in from the leech
        a, b = at(e, z), at(e - long, z + .1)
        on = np.zeros((N, N), bool)
        for i in range(12):
            x, y = int(round(a[0] + (b[0] - a[0]) * i / 11)), int(round(a[1] + (b[1] - a[1]) * i / 11))
            if 0 <= y < N and 0 <= x < N:
                on[y, x] = True
        T.lift(on & m, -1.3)
    stroke(T, V(.66, 0, DECK), at(0, 5.15), 'wi_varnish', 5.6)
    stroke(T, at(0, 1.55), at(1.75, 1.6), 'wi_varnish', 3.6)


def hull(T, V):
    """A closed, narrow, painted hull with a pale deck: only the cockpit is open."""
    rail = [V(u, w, DECK) for u, w in SHAPE] + [V(u, -w, DECK) for u, w in SHAPE[::-1]]
    low = [V(u, w * .8, KEEL) for u, w in SHAPE] + [V(u, -w * .8, KEEL) for u, w in SHAPE[::-1]]
    n = len(SHAPE)
    T.put(poly(low), 'wi_paint_blue', .8)
    T.put(poly(rail[:n] + low[:n][::-1]), 'wi_paint_blue', 3.0)
    T.put(poly([rail[0], rail[-1], low[-1], low[0]]), 'wi_paint_blue', 1.2)
    T.put(poly(rail), 'wi_varnish', 6.4)
    for i in range(n - 1):
        stroke(T, rail[i], rail[i + 1], 'wi_varnish', 7.6)


# ---- people
PINK = dict(g=('wi_newgrass', 5.4), G=('wi_newgrass', 7.0), k=('wi_newgrass', 3.6), b=('wi_iron', 1.0), L=('wi_copper', 3.0), l=('wi_copper', 8.0), s=('wi_skin', 6.6), S=('wi_skin', 7.4), d=('wi_skin', 5.6), m=('wi_skin', 4.4), n=('wi_skin', 7.6))
SINK = dict(h=('wi_hair', .8), H=('wi_hair', 1.8), s=('wi_skin', 4.0), l=('wi_skin', 4.8), d=('wi_skin', 3.0), n=('wi_skin', 5.0), m=('wi_skin', 2.2), e=('wi_hair', 0),
            r=('wi_barnred', 5.2), R=('wi_barnred', 6.4), q=('wi_barnred', 3.8), c=('wi_cloth_white', 7.0), C=('wi_cloth_white', 5.6))
PILOT = {'ahead': ['..gGGgg..',
                   '.gGGgggg.',
                   'gGgggggkk',
                   'bbbbbbbkk',
                   'LlLbbbbkk',
                   '.LLbsskk.',
                   'nSsssskk.',
                   '.Sssssd..',
                   '.msssd...',
                   '..ssd....']}
BARE = ['..hhhhh..',
        '.hhHHhhh.',
        '.hHhhhhhh',
        '.sshhhhhh',
        '.lssshhhh',
        '.lesshhh.',
        'nssssdhh.',
        '.lsssd...',
        '.mssd....',
        '..dd.....']
HAT = ['...cc....',
       '...cC....',
       '..Rrrrq..',
       '.RRrrrqq.',
       '.Rrrrrqqq',
       '.CccccCCC']
# the hat by itself: upright, on its side with the bobble to the right, upside down, bobble to the left
LOOSE = {0: ['..cc..', '.RRrq.', 'RRrrrq', 'Rrrrqq', 'CccccC'], 1: ['CRRr..', 'cRrrr.', 'crrrrc', 'crrqqc', 'Cqqq..'], 2: ['CccccC', 'Rrrrrq', 'Rrrrqq', '.rrqq.', '..cc..'], 3: ['..RRrC', '.RRrrc', 'cRrrrc', 'cRrrqc', '..qqqC']}


def limb(T, a, b, name, step, ra=1.5, rb=1.2, bend=(0, 0)):
    e = ((a[0] + b[0]) / 2 + bend[0], (a[1] + b[1]) / 2 + bend[1])
    on = thick(a, e, ra, (ra + rb) / 2) | thick(e, b, (ra + rb) / 2, rb)
    T.put(on, name, step)
    T.lift(on & ~shifted(on, 1, 0), .8)
    T.lift(on & ~shifted(on, -1, 0), -.7)
    return on


def pilot(T, V, art, p):
    """Lies back in the hull with the feet toward the mast; leans out to windward when the boat hikes."""
    out = at_pose(LEAN, p)
    hip, knee, foot = V(-1.05, .10, .72), V(-.5, .12, .84), V(.1, .05, .74)
    sh = V(-1.7 + .45 * out, .10 + .45 * out, 1.18 - .08 * out)
    limb(T, knee, foot, 'wi_denim', 3.0, 1.5, 1.3)
    limb(T, hip, knee, 'wi_denim', 3.6, 1.9, 1.6)
    T.put(thick(hip, sh, 2.6, 2.7), 'wi_paint_yellow', 5.0)
    body = thick(hip, sh, 2.6, 2.7)
    T.lift(body & ~shifted(body, 1, 0), 1.0)
    T.lift(body & ~shifted(body, -1, 0), -1.2)
    hx, hy = int(round(sh[0] - .5)), int(round(sh[1] - 2))
    want = at_pose(HAND, p)
    hand = V(-.35, .2, 1.05)
    if want == 'reach':
        hand = V(UP, .95, KEEL + .3)
    elif want == 'half':
        hand = V(-.5, .95, .7)
    elif want == 'high':
        hand = (hx - 8, hy - 4)
    elif want == 'back':
        hand = (hx - 5, hy + 1)
    elif want == 'throw':
        hand = (hx - 8, hy - 1)
    T.sprite(PILOT['ahead'], hx - 4, hy, PINK)
    a = (sh[0] - .8, sh[1] + 1.2)
    limb(T, a, hand, 'wi_paint_yellow', 5.6, 1.5, 1.2, (0, .8 if want in ('rest', 'reach', 'half') else 1.2))
    d = np.array(hand) - a
    d = d / max(1e-6, np.hypot(*d))
    T.put(box(round(hand[0] + d[0]) - 1, round(hand[1] + d[1]) - 1, round(hand[0] + d[0]) + 1, round(hand[1] + d[1])), 'wi_cloth_plum', 4.6)
    return hand[0] + d[0], hand[1] + d[1]


def skater_shadow(T, art):
    """The skater's shadow, flat on the ice, and in clear ice a soft mirror below the feet."""
    x, foot = PLAN[art]['skater']
    s = PLAN[art]['px'] / 10.0
    lay = lambda h: (x + 1 + .62 * h, foot + .24 * h * s)
    cast(T, thick(lay(0), lay(9), 1.2, 1.3) | thick(lay(8), lay(14), 1.6, 1.8) | thick(lay(18), lay(19), 2.2, 2.2))
    T.lift(box(x - 2, foot + 1, x + 2, N - 1) & T.isa(CLEAR), .9)


def skater(T, art, p):
    x, foot = PLAN[art]['skater']
    kind = at_pose(SKATER, p)
    glide = 8 <= p < 16 or p >= 20
    look = kind in ('gasp', 'watch', 'wave', 'ready', 'under', 'blind', 'push', 'glad')      # turned to the boat
    hip, sh = (x, foot - 8.6), (x + (0 if look else -.8), foot - 13.4)
    back = (x + 3.6, foot - 1.6) if glide else (x + 1.4, foot - 1)
    fore = (x - 1.6, foot - 1)
    for q, v in ((back, 3.4), (fore, 4.4)):
        limb(T, hip, q, 'wi_drystone', v, 1.5, 1.0)
        T.put(box(round(q[0]) - 1, round(q[1]), round(q[0]) + 1, round(q[1])), 'wi_iron', 2.0)
        T.put(box(round(q[0]) - 2, round(q[1]) + 1, round(q[0]) + 1, round(q[1]) + 1), 'wi_steel', 7.0)
    body = thick(hip, sh, 2.4, 2.3)
    T.put(body, 'wi_cloth_teal', 4.6)
    T.lift(body & ~shifted(body, 1, 0), 1.0)
    T.lift(body & ~shifted(body, -1, 0), -1.0)
    hx, hy = int(round(sh[0])), int(round(sh[1] - 2))
    T.sprite(BARE, hx - 4, hy, SINK, look)
    if kind in ('calm', 'glad', 'under', 'blind', 'push'):
        low = {'under': 2, 'blind': 2, 'push': 1}.get(kind, 0)                             # pulled over the eyes, it is that much longer
        T.sprite(HAT[:5] + HAT[4:5] * low + HAT[5:], hx - 4, hy - 6 + low, SINK, look)
    T.put(box(hx - 2, hy + 1, hx + 2, hy + 1), 'wi_paint_yellow', 6.0)
    s = 1 if look else -1
    arms = {'calm': [(x - 3.5, foot - 8), (x + 4, foot - 8.5)], 'gasp': [(hx - 4, hy - 7), (x + 9, foot - 11)], 'watch': [(hx - 4, hy - 7), (x + 4, foot - 9)], 'wave': [(x - 3, foot - 8), (hx + 7, hy - 7 - p % 2 * 2)],
            'ready': [(x + 5, foot - 13), (x + 5, foot - 11)], 'under': [(x + 5, foot - 13), (x + 5, foot - 11)], 'blind': [(x - 5, foot - 11), (x + 5, foot - 11)], 'push': [(x - 3, foot - 8), (hx + 4, hy - 5)], 'glad': [(x - 3, foot - 8), (hx + 7, hy - 6)]}[kind]
    for i, h in enumerate(arms):
        a = (sh[0] + (-1.6, 1.6)[i], sh[1] + 1.2)
        k = max(0, 1 - 1.8 / max(1e-6, np.hypot(h[0] - a[0], h[1] - a[1])))
        limb(T, a, (a[0] + (h[0] - a[0]) * k, a[1] + (h[1] - a[1]) * k), 'wi_cloth_teal', 5.2, 1.3, 1.05)
        T.put(box(round(h[0]) - 1, round(h[1]) - 1, round(h[0]), round(h[1]) + 1), 'wi_wool', 7.0)
    return hx, hy, s


# ---- the tale, by pose: frame 0 is the boat at its highest, the hat on its runner's end
HEEL = {0: 12.6, 2: 12.0, 3: 11.2, 4: 10.4, 5: 9.5, 6: 8.5, 7: 7.5, 8: 6.5, 9: 5.4, 10: 4.6, 11: 3.4, 12: 2.3, 13: 1.1, 14: 0, 20: .3, 21: 1.1, 22: 2.0, 23: 2.8, 24: 3.6, 25: 4.8, 26: 6.0, 27: 7.2, 28: 8.4, 29: 9.6, 30: 10.8, 31: 11.8}
SLIDE = {0: .1, 1: .5, 2: .95, 3: 1.1, 22: 0}
LEAN = {0: 1.0, 4: .8, 5: .6, 6: .4, 7: .2, 8: 0, 25: .2, 26: .4, 28: .6, 29: .8, 30: .9, 31: 1.0}
HAND = {0: 'half', 2: 'reach', 3: 'half', 4: 'back', 5: 'high', 7: 'back', 8: 'throw', 11: 'rest', 25: 'half'}
SKATER = {0: 'watch', 3: 'wave', 7: 'ready', 11: 'under', 12: 'blind', 15: 'push', 17: 'glad', 18: 'calm', 20: 'gasp', 23: 'watch'}


def hat(T, art, p, hand):
    P = PLAN[art]
    x, foot = P['skater']
    V = View(art, at_pose(HEEL, p))
    slide = at_pose(SLIDE, p)
    end = V(UP, HALFP - slide, KEEL)
    if 3 <= p <= 7:
        q, turn = ((hand[0] - 2.5, hand[1] - .5), 3) if p in (3, 4, 7) else ((hand[0], hand[1] - 2.5), 0)
    elif 8 <= p <= 10:
        t = (p - 7) / 4.0
        a, b = (hand[0] - 3, hand[1]), (x + 1, foot - 23)
        q, turn = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 14 * t * (1 - t)), (3, 2, 1)[p - 8]
    elif 20 <= p <= 23:
        t = (p - 19) / 5.0
        q, turn = (x + (end[0] - x) * t, foot - 20 + (end[1] - foot + 20) * t ** 1.6 - (4, 5, 3, 3)[p - 20]), (3, 2, 1, 0)[p - 20]
    elif p >= 24 or p < 3:
        q, turn = (end[0] - .5, end[1] - .5), 1
    else:
        return
    rows = LOOSE[turn]
    T.sprite(rows, int(round(q[0])) - 3, int(round(q[1])) + 2, SINK)


# ---- the race further off: a round of marks, sailed once a loop
SMALL = {'m': ('wi_varnish', 5.0), 'w': ('wi_sailcloth', 6.0), 's': ('wi_sailcloth', 5.0), 'h': ('wi_denim', 4.0), 'H': ('wi_denim', 2.4), 'p': ('wi_cloth_rust', 5.0), 'P': ('wi_cloth_plum', 5.4), 'r': ('wi_steel', 2.4)}
NEARB = {'side': ['....m...', '...mw...', '...mws..', '...mww..', '..mwws..', '..mwww..', '..mwwws.', '..mwwww.', '..mwwwws', '..m..p..', 'hhhhhHHH', '.r....r.'],
         'end': ['....m..', '....mw.', '....mw.', '...mww.', '...mws.', '...mws.', '...mww.', '...mwws', '...mwws', '...m.p.', '.hhHhh.', '.r..r..']}
FARB = {'side': ['..m...', '..mw..', '..mw..', '.mww..', '.mwws.', '.mwww.', 'hhhHHH'], 'end': ['..m..', '..mw.', '..mw.', '..mw.', '..mws', '..mws', '.hHh.']}


ROUND = .10                                                                  # where on it the first boat is at frame 0, as a share


def race(T, art, p):
    cx, cy, rx, ry = PLAN[art]['round']
    L = []
    for start in (ROUND, ROUND + .5):
        t = 2 * np.pi * (.5 * p / BEATS + start)
        L.append((cy + ry * np.sin(t), cx + rx * np.cos(t), t))                 # near leg to the left, far leg to the right
    for y, x, t in sorted(L):
        near = y > cy
        S = NEARB if near else FARB
        kind = 'end' if abs(np.cos(t)) > .92 else 'side'
        rows = S[kind]
        w = len(rows[0])
        x0, foot = int(round(x)) - w // 2, int(round(y))
        for k in range(1, 9):                                                  # its track, and its shadow to the right
            u = t - .05 * k
            T.lift((YY == round(cy + ry * np.sin(u)) + 1) & (XX == round(cx + rx * np.cos(u))) & T.isa(PALE), -.7)
        cast(T, box(x0 + w // 2, foot + 1, x0 + w + (3 if near else 1), foot + 1) | (box(x0 + w // 2 + 3, foot + 2, x0 + w + 4, foot + 2) if near else box(0, 0, -1, -1)))
        T.sprite(rows, x0, foot, SMALL, np.sin(t) < 0)


# ---- the gust and the puff
def gust(T, art, p):
    """A veil of pale snow dust blows from the left, close over the ice."""
    d = YY - PLAN[art]['hor']
    q = (p - 15) % BEATS
    if q < 14:
        front = -10 + 8.0 * q + .7 * d
        veil = np.clip((vn((XX - 5 * q) / 9.0, d / 2.2, 1.0, 71) - .34) * 3 * np.clip(1 - np.abs(XX - front) / 16.0, 0, 1), 0, 1) * np.clip((d - 3) / 6.0, 0, 1)
        T.lift(T.isa(PALE), .9 * veil)
        T.lift(T.isa('wi_whiteice', CLEAR), 1.4 * veil)


DUST = {4: 0, 5: 1, 6: 2, 26: 0, 27: 1, 28: 2}


def puff(T, V, p):
    """Ice dust where the runner comes down, and now and then at the runners that carry the boat."""
    if 14 <= p <= 17:
        k = p - 14
        x, y = V(UP, HALFP, 0)
        r = np.hypot((XX - x - 2 * k) / (3.5 + 1.6 * k), (YY - y + .5 * k) / (1.6 + .5 * k)) + .7 * (vn(XX / 1.7, YY / 1.3, 1.0, 81 + k) - .5)
        T.put((r < .9 - .12 * k) & T.isa(PALE, CLEAR, 'wi_whiteice', 'wi_steel'), PALE, whole((4.6, 4.6, 4.2, 3.8)[k] - .6 * r, 2))
    if p in DUST:
        k = DUST[p]
        for u, v in ((BOW - .5, 0), (UP - .3, -HALFP)):
            x, y = V(u, v, 0)
            for i, j in ((0, 0), (-1, 0), (-2, -1), (-3, 0), (-4, -1), (-5, -2), (-6, 0))[k:k + 4]:
                T.dot(x + i - 1, y + j, PALE, 4.7 - .3 * k)


def scene(p, art):
    p %= BEATS
    T = Tones()
    T.cut = np.zeros((N, N), bool)
    shore(T, art)
    ice(T, art, p)
    V = View(art, at_pose(HEEL, p))
    tracks(T, V, art)
    skates(T, art, p)
    under_boat(T, V, art)
    skater_shadow(T, art)
    gust(T, art, p)
    race(T, art, p)
    runner(T, V, UP, -HALFP)
    plank(T, V, -1)
    runner(T, V, BOW - .3, 0, .4, .34)
    rig(T, V, art)
    hull(T, V)
    skater(T, art, p)
    plank(T, V, 1)
    runner(T, V, UP, HALFP)
    hand = pilot(T, V, art, p)
    puff(T, V, p)
    hat(T, art, p, hand)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'iceboats on the lake')


if __name__ == '__main__':
    skies = {'ice morning': [(y, pk.shade('wi_icemorning', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
