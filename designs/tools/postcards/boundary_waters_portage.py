"""Portage: a paddler carries a green canoe overhead between two lakes in Minnesota's canoe country. Opener of the Minnesota series.

The picture: late morning at the end of August, the sun high on the left. An earth path with pine roots runs level through the woods; red pines stand on the left with soft shafts of sun in their shade and a glimpse of the lake just left behind, two paper birches on the right, and ahead the blue lake with a low pine shore. The paddler is 17 px tall with the hat and the canoe 48 px long, 2.8 times the person, as in life (about 1.75 m and 5 m). The canoe rides a little higher than it would on the shoulders, so that the face and hat show under the rail. The chipmunk on its log is close to us and drawn large: at the paddler's distance it would be under 2 px.

The story, one a loop: the paddler walks across, leaves, the path lies empty while light moves on the lake, and then comes in again from the left. The walk is 4 px a pose, which a planted boot gives back, so boots stay where they are set; 32 poses make a lap of 128 px. The chipmunk sits up, darts along its log, hides in the blueberries as the boots pass and comes out again. It moves on the frames when the walker holds still.

The face: plain sky for the clock and date between the pines and the birches; nothing moves at columns 10 to 54 above row 28.

For the series: the mn_ ramps; TEXT for pale skies and TEXT_LIGHT for dark ones; SAFE, the lowest step of each ramp that may lie behind TEXT at 4.5:1, and SAFE_LIGHT, the highest that may lie behind TEXT_LIGHT (None: no step may); Tones, sky, cloud, lake, far_shore, birch, trunk, tufts and the rest. Not used in this picture, tried only in still scenes: cloud, aurora, river, water, glow, gleams, line, milky_way, steam, boulder, person, mist, fall, cliff, crowns, grasses, coneflower, pad and block.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boundary-waters-portage'
FRAMES, SPEED = 48, 200
META = {"title": "Portage", "category": "nature",
        "description": "A paddler carries a green canoe overhead along a pine path between two lakes in Minnesota's canoe country, as a chipmunk darts along its log to hide. #minnesota #canoe #pixelart"}
# the series' dark pair, for pale skies: a clock in deep pine green and a date in red pine bark
TEXT = ('#083426', '#6A1E0C')
# the series' light pair, for dusk and night: a clock in birch white and a date in fair-light pink
TEXT_LIGHT = ('#FFFAEC', '#FFC2DC')
SAFE = {
    'mn_day': 1.2, 'mn_sunrise': 0.4, 'mn_gold': 0.8, 'mn_dusk': 5.9, 'mn_blue': 7.1, 'mn_night': 7.6, 'mn_aurora': 5.8, 'mn_cloud': 0.4, 'mn_grey': 4.5, 'mn_mist': 2.2, 'mn_lake': 5.8,
    'mn_superior': 7.1, 'mn_glass': 4.8, 'mn_river': 6.5, 'mn_night_water': 7.7, 'mn_aurora_water': 7.1, 'mn_fall': 3.9, 'mn_basalt': 8.4, 'mn_granite': 5.3, 'mn_limestone': 4.3,
    'mn_stones': 6.0, 'mn_earth': 6.5, 'mn_pine': 7.3, 'mn_glade': 6.2, 'mn_pine_bark': 7.0, 'mn_birch': 3.4, 'mn_birch_leaf': 4.6, 'mn_oak': 6.6, 'mn_moss': 6.1, 'mn_prairie': 4.8,
    'mn_bluestem': 5.8, 'mn_coneflower': 5.6, 'mn_rice': 4.9, 'mn_lily': 5.5, 'mn_corn': 3.0, 'mn_husk': 4.0, 'mn_berry': 6.3, 'mn_buff_brick': 4.3, 'mn_steel': 5.9, 'mn_ore': 7.6,
    'mn_deck': 6.7, 'mn_mill_brick': 6.8, 'mn_stone': 4.4, 'mn_wood': 6.1, 'mn_screen': 6.9, 'mn_canvas': 4.5, 'mn_white': 2.1, 'mn_iron': 7.2, 'mn_lamp': 5.5, 'mn_flame': 5.3,
    'mn_pink': 6.0, 'mn_teal': 4.7, 'mn_yellow': 4.1, 'mn_monarch': 5.3, 'mn_loon': 6.1, 'mn_chick': 6.2, 'mn_duck': 5.9, 'mn_eagle': 7.0, 'mn_chipmunk': 6.1, 'mn_skin': 5.9, 'mn_hair': 8.7,
    'mn_fair_hair': 4.0, 'mn_grey_hair': 4.3, 'mn_canoe': 5.8, 'mn_red_cloth': 6.7, 'mn_blue_cloth': 6.0, 'mn_yellow_cloth': 3.8, 'mn_orange_cloth': 5.0, 'mn_violet_cloth': 6.1}
SAFE_LIGHT = {
    'mn_day': None, 'mn_sunrise': None, 'mn_gold': None, 'mn_dusk': 2.1, 'mn_blue': 3.5, 'mn_night': 5.5, 'mn_aurora': 3.0, 'mn_cloud': None, 'mn_grey': 0.8, 'mn_mist': None, 'mn_lake': 2.3,
    'mn_superior': 4.1, 'mn_glass': 1.7, 'mn_river': 3.1, 'mn_night_water': 4.8, 'mn_aurora_water': 4.4, 'mn_fall': 1.1, 'mn_basalt': 5.4, 'mn_granite': 1.5, 'mn_limestone': 0.7,
    'mn_stones': 2.3, 'mn_earth': 3.0, 'mn_pine': 3.8, 'mn_glade': 3.2, 'mn_pine_bark': 3.5, 'mn_birch': 1.0, 'mn_birch_leaf': 1.2, 'mn_oak': 3.0, 'mn_moss': 2.4, 'mn_prairie': 1.3,
    'mn_bluestem': 2.7, 'mn_coneflower': 2.2, 'mn_rice': 1.3, 'mn_lily': 2.0, 'mn_corn': 0.6, 'mn_husk': 0.9, 'mn_berry': 3.5, 'mn_buff_brick': 1.2, 'mn_steel': 2.9, 'mn_ore': 4.0,
    'mn_deck': 3.4, 'mn_mill_brick': 3.4, 'mn_stone': 1.1, 'mn_wood': 2.9, 'mn_screen': 3.6, 'mn_canvas': 1.4, 'mn_white': None, 'mn_iron': 4.5, 'mn_lamp': 3.1, 'mn_flame': 2.0,
    'mn_pink': 2.7, 'mn_teal': 2.2, 'mn_yellow': 1.9, 'mn_monarch': 2.4, 'mn_loon': 4.0, 'mn_chick': 3.1, 'mn_duck': 3.2, 'mn_eagle': 4.3, 'mn_chipmunk': 3.2, 'mn_skin': 2.7, 'mn_hair': 5.7,
    'mn_fair_hair': 1.3, 'mn_grey_hair': 1.1, 'mn_canoe': 2.7, 'mn_red_cloth': 2.8, 'mn_blue_cloth': 2.9, 'mn_yellow_cloth': 1.3, 'mn_orange_cloth': 1.9, 'mn_violet_cloth': 3.1}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # clear late-summer day: strong blue (0-1), clear blue (2-3), pale blue (4-5), haze (6-7), warm cream over the trees (8-10)
    'mn_day': pk.make_ramp(['#4A94E2', '#74B4EE', '#A4D2F6', '#CFE8F4', '#F6F0DA', '#FFF8E4']),
    # misty sunrise: hazy blue (0-1), lilac blue (2-3), shell pink (4-5), peach (6-7), butter (8-10)
    'mn_sunrise': pk.make_ramp(['#7E9EDA', '#AEB4E2', '#E2BED0', '#FBCCB4', '#FFE0B2', '#FFF4D6']),
    # late gold sun: soft blue (0-1), grey lilac (2-3), apricot (4-5), gold (6-8), pale gold (9-10)
    'mn_gold': pk.make_ramp(['#6C9CD6', '#A8B2D2', '#F0C0A0', '#FFC672', '#FFDC88', '#FFF2C0']),
    # dusk over a great lake: slate violet (0-1), violet (2-3), mauve rose (4-5), coral (6-7), amber (8-9), pale amber (10)
    'mn_dusk': pk.make_ramp(['#2C2E6E', '#5A4C98', '#9C6CAC', '#E88C98', '#FFB27E', '#FFE0A4']),
    # blue hour: deep blue (0-1), cobalt (2-3), blue (4-5), steel lilac (6-7), rose ember (8-10)
    'mn_blue': pk.make_ramp(['#0A1C4E', '#143A86', '#2E62B4', '#7392CE', '#CBA8C4', '#FFC8A0']),
    # night sky: ink (0-1), deep blue (2-4), slate blue (5-6), pale blue (7-8), star white (9-10)
    'mn_night': pk.make_ramp(['#060B28', '#0C1C48', '#173A70', '#3B6698', '#9DB6D8', '#FFF8E6']),
    # faint aurora over that night: the night's blue (0-1), spruce teal (2-3), soft green (4-6), pale green (7-8), green white (9-10)
    'mn_aurora': pk.make_ramp(['#0C1C48', '#0F4660', '#1C8270', '#4CBE86', '#A6ECB0', '#F0FFE2']),
    # white summer cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mn_cloud': pk.make_ramp(['#7C9ED2', '#A8C2E4', '#D2DEEE', '#F2EEE6', '#FFF9EC', '#FFFFFC']),
    # grey cloud, rain, anvils: slate (0-2), blue grey (3-5), silver (6-7), pearl (8-10)
    'mn_grey': pk.make_ramp(['#3A4A70', '#5E7296', '#8A9CB8', '#B4C0D0', '#DADFE2', '#F6F2E8']),
    # mist and steam: lake blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'mn_mist': pk.make_ramp(['#4C78A8', '#7CA4C6', '#AEC8DC', '#DADFE4', '#FBEEDC', '#FFFDF4']),
    # ---- water
    # blue lake by day: navy (0-1), deep blue (2-3), lake blue (4-5), bright blue (6), pale sky (7-8), sun (9-10)
    'mn_lake': pk.make_ramp(['#0E2E66', '#18529C', '#2E82CC', '#62B0E6', '#B6DEF2', '#FFF8DC']),
    # Lake Superior, cold and deep: ink (0-1), cold navy (2-3), steel blue (4-5), slate blue (6-7), pale (8), shine (9-10)
    'mn_superior': pk.make_ramp(['#081A3C', '#113660', '#215C8C', '#4E8AB2', '#A2C4D4', '#FBEED8']),
    # a lake like glass at dawn: slate navy (0-1), blue (2-3), lilac (4-5), rose (6-7), peach (8), pale butter (9-10)
    'mn_glass': pk.make_ramp(['#1B2F5E', '#40609C', '#8494C8', '#D2ACC2', '#FBD0AC', '#FFF0CC']),
    # brown-green river: dark umber green (0-1), bottle (2-3), olive (4-5), grey olive (6-7), pale (8), shine (9-10)
    'mn_river': pk.make_ramp(['#16302E', '#2E4C3C', '#55714E', '#8A9C74', '#CBD0A6', '#FFF4D2']),
    # water at night with lamps and a city in it: ink (0-1), night blue (2-4), violet (5-6), rose amber (7-8), lamp gold (9-10)
    'mn_night_water': pk.make_ramp(['#070F2E', '#0F2A58', '#28488A', '#7E6CA4', '#E89C7C', '#FFDC90']),
    # water at night under an aurora: ink (0-1), teal navy (2-3), deep teal (4-5), soft green (6-7), pale green (8-10)
    'mn_aurora_water': pk.make_ramp(['#070F2E', '#0E2E50', '#16566A', '#2E9080', '#84D2A0', '#E4FCD6']),
    # falling water, foam: deep teal blue (0-1), blue (2-3), glass (4-5), pale blue (6-7), white (8-10)
    'mn_fall': pk.make_ramp(['#1E4468', '#3C749C', '#78AECA', '#B8D8E4', '#EEF4EE', '#FFFFF8']),
    # ---- rock and ground
    # North Shore rock, black and red-brown: ink (0-1), plum slate (2-3), brown slate (4-5), red brown (6-7), lit edge (8-10)
    'mn_basalt': pk.make_ramp(['#10142E', '#2A2A46', '#4C4256', '#7E5A58', '#BC8A70', '#F6CFA4']),
    # granite shelves, pink-grey: slate blue (0-1), mauve grey (2-3), grey (4-5), pink grey (6-7), warm pale (8-10)
    'mn_granite': pk.make_ramp(['#343C5E', '#5E6282', '#8E8A9C', '#BCACAC', '#E4CDBC', '#FFF2DE']),
    # limestone bluff: grey violet (0-1), dun (2-3), buff grey (4-5), cream (6-8), pale (9-10)
    'mn_limestone': pk.make_ramp(['#4A4868', '#7C7280', '#B09A8C', '#DCC4A0', '#F6E4BE', '#FFF8E2']),
    # wet river stones: slate green (0-1), grey (2-3), taupe (4-5), tan grey (6-7), pale (8-10)
    'mn_stones': pk.make_ramp(['#22344A', '#455668', '#78807E', '#AAA392', '#D8CBB0', '#FFF4DC']),
    # trodden earth and dry needles: plum brown (0-1), brown (2-3), earth (4-5), tan (6-7), sunlit (8-10)
    'mn_earth': pk.make_ramp(['#2E2440', '#5A3E48', '#8E6250', '#C08E62', '#E8C088', '#FFE8BC']),
    # ---- trees and plants
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # the shade of a pine wood with shafts of sun in it: blue ink (0-1), deep pine (2-3), green haze (4-5), gold green (6-7), pale gold (8-10)
    'mn_glade': pk.make_ramp(['#0D2A44', '#154A48', '#3C7450', '#8EA85C', '#E2D484', '#FFF4C4']),
    # red and jack pine bark: plum (0-1), brown (2-3), red brown (4-5), orange tan (6-7), lit (8-10)
    'mn_pine_bark': pk.make_ramp(['#2C1C3A', '#5A3444', '#8E5244', '#C47C50', '#ECB072', '#FFE0A8']),
    # birch bark: slate marks (0-1), blue grey shade (2-4), pale grey (5-6), birch white (7-8), white (9-10)
    'mn_birch': pk.make_ramp(['#2C3450', '#6A7A9E', '#A6B4CC', '#DCE0E2', '#FBF4E4', '#FFFFF6']),
    # birch and aspen leaf: deep green (0-1), green (2-3), fresh green (4-5), yellow green (6-7), first gold (8-10)
    'mn_birch_leaf': pk.make_ramp(['#164A44', '#2E7844', '#62A842', '#A8CC48', '#F0D858', '#FFF2A8']),
    # bur oak: blue green (0-1), dark green (2-3), olive green (4-5), moss gold (6-7), pale (8-10)
    'mn_oak': pk.make_ramp(['#142C40', '#24503E', '#4A7638', '#86A044', '#CCC866', '#FFF0B0']),
    # moss, blueberry bushes, undergrowth: blue green (0-1), deep green (2-3), moss (4-5), bright moss (6-7), pale (8-10)
    'mn_moss': pk.make_ramp(['#123A46', '#1E5C46', '#3E8446', '#78B04C', '#BCD46C', '#F4F4B4']),
    # green prairie grass and lawns: teal (0-1), green (2-3), grass (4-5), yellow green (6-7), straw (8-10)
    'mn_prairie': pk.make_ramp(['#1C4A4C', '#3A7246', '#74A048', '#B2C258', '#E6DC84', '#FFF6C4']),
    # big bluestem, grass turned rust and gold: plum (0-1), wine brown (2-3), rust (4-5), gold (6-7), straw (8-10)
    'mn_bluestem': pk.make_ramp(['#3C2248', '#74384C', '#B25E42', '#DE9A4C', '#F8CC7C', '#FFF0C4']),
    # purple coneflower petals: plum (0-1), magenta violet (2-3), orchid (4-6), pink (7-8), pale (9-10)
    'mn_coneflower': pk.make_ramp(['#4A1A5C', '#8A2E88', '#C858AC', '#EC8CC6', '#FFC2E0', '#FFECF4']),
    # wild rice: teal (0-1), reed green (2-3), green gold (4-5), straw gold (6-8), pale gold (9-10)
    'mn_rice': pk.make_ramp(['#1E4650', '#4A7044', '#8E9A40', '#CEB44C', '#F6D87C', '#FFF4C6']),
    # lily pads: deep teal (0-1), pad green (2-4), fresh green (5-6), sheen (7-8), pale (9-10)
    'mn_lily': pk.make_ramp(['#0E3C50', '#1C6450', '#3A9256', '#80BE70', '#C6E4AC', '#F8FCDC']),
    # corn on the cob: brown (0-1), amber (2-3), corn yellow (4-6), butter (7-8), shine (9-10)
    'mn_corn': pk.make_ramp(['#6A3640', '#C07A2C', '#F4B42C', '#FFD54E', '#FFEC96', '#FFFCE0']),
    # corn husk and silk: deep green (0-1), green (2-3), husk green (4-5), pale green (6-7), silk cream (8-10)
    'mn_husk': pk.make_ramp(['#1E4C44', '#48803E', '#86B04C', '#BED47A', '#E8EAB0', '#FFFCE0']),
    # blueberries: ink violet (0-1), indigo (2-3), blue (4-5), dusty blue (6-8), bloom (9-10)
    'mn_berry': pk.make_ramp(['#16184A', '#2A3284', '#4460B8', '#7E9ADC', '#BED0F0', '#F4F8FC']),
    # ---- what people build
    # yellow-grey lighthouse brick: violet brown (0-1), umber (2-3), dun (4-5), yellow buff (6-7), pale (8-10)
    'mn_buff_brick': pk.make_ramp(['#4A3C5C', '#7E6660', '#B4986C', '#DCC486', '#F8E6B0', '#FFFAE0']),
    # bridge steel, silver grey: ink blue (0-1), blue slate (2-3), steel (4-5), silver (6-7), pale (8-10)
    'mn_steel': pk.make_ramp(['#142040', '#304468', '#5C7494', '#94A8BC', '#CCD6DC', '#FAF6EA']),
    # an ore ship's hull, rust red: plum (0-1), maroon (2-3), rust red (4-5), brick orange (6-7), lit (8-10)
    'mn_ore': pk.make_ramp(['#2C1438', '#5E2340', '#983A3C', '#C65E48', '#EC9C74', '#FFDEB8']),
    # its deck and hatches: ink (0-1), slate brown (2-3), red grey (4-5), dusty rose (6-7), pale (8-10)
    'mn_deck': pk.make_ramp(['#241E3C', '#4C3A50', '#7C5C60', '#AC8A80', '#DCBEA6', '#FFF0D8']),
    # mill brick and barn red: plum (0-1), wine (2-3), brick (4-5), warm brick (6-7), lit (8-10)
    'mn_mill_brick': pk.make_ramp(['#30183E', '#642E42', '#A04E46', '#CC7C58', '#F0B484', '#FFE6C0']),
    # pale dressed stone, concrete: violet grey (0-1), mauve grey (2-3), stone (4-5), warm stone (6-8), pale (9-10)
    'mn_stone': pk.make_ramp(['#3C3E66', '#6C6A88', '#A09AA2', '#CEC0B2', '#F0E0C6', '#FFF8E8']),
    # porch boards, docks, logs: plum (0-1), brown (2-3), pine wood (4-5), honey (6-7), pale (8-10)
    'mn_wood': pk.make_ramp(['#2A1C3C', '#5C3C46', '#966648', '#CC9658', '#F2C884', '#FFEEC6']),
    # insect screen with a light behind it: night blue (0-1), slate (2-3), grey green (4-5), warm haze (6-7), amber (8-10)
    'mn_screen': pk.make_ramp(['#16203E', '#2E3E54', '#58645E', '#9C8C60', '#E4BC70', '#FFE8AC']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # ---- light at night
    # lamps, lit windows, what stands in lamplight: night violet (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'mn_lamp': pk.make_ramp(['#1C2058', '#55305E', '#B0584A', '#F8A040', '#FFD878', '#FFF9DC']),
    # flame and coals: dark red (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'mn_flame': pk.make_ramp(['#48143C', '#A42A34', '#F05A28', '#FF9A30', '#FFD65C', '#FFFACC']),
    # fair-light pink: plum violet (0-2), magenta (3-5), pink (6-7), pale pink (8), white pink (9-10)
    'mn_pink': pk.make_ramp(['#301450', '#7A1E78', '#DC3A98', '#FF74B4', '#FFB4D4', '#FFF0F6']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # fair-light yellow: plum (0-1), bronze (2-3), amber (4-5), lemon (6-7), pale (8-10)
    'mn_yellow': pk.make_ramp(['#3A1C50', '#8C4A48', '#DC9030', '#FFCC3C', '#FFE98A', '#FFFCDC']),
    # ---- animals
    # monarch orange: wine black (0-1), rust (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_monarch': pk.make_ramp(['#2C1030', '#8C2E28', '#E8641E', '#FF9430', '#FFC474', '#FFF0D0']),
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),
    # grey-brown chick, squirrel grey, moth: ink (0-1), brown slate (2-3), grey brown (4-5), dove (6-7), pale (8-10)
    'mn_chick': pk.make_ramp(['#1E1E38', '#443E50', '#746A72', '#A89C98', '#D8CCBC', '#FFF6E6']),
    # wood duck's crest, green and bronze sheen: ink violet (0-1), deep green (2-3), duck green (4-6), pale (7-10)
    'mn_duck': pk.make_ramp(['#1A1440', '#123F50', '#1E7C5C', '#62B878', '#C0E4AC', '#FFFBE0']),
    # eagle, duck's breast, brown feathers: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8), white head (9-10)
    'mn_eagle': pk.make_ramp(['#1A1230', '#3E2A3C', '#6C4A44', '#A47A5A', '#E2C49C', '#FFFCF0']),
    # chipmunk, wasp's tan, fox: ink brown (0-1), dark stripe (2), russet (4-5), tan (6-7), cream stripe (8-10)
    'mn_chipmunk': pk.make_ramp(['#24142E', '#5A3034', '#A85A34', '#DC9048', '#FBCC8C', '#FFF4D8']),
    # ---- people
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # fair hair, then grey: use 3 to 6 for fair; umber (0-1), honey brown (2-3), fair (4-6), pale (7-10)
    'mn_fair_hair': pk.make_ramp(['#4C3040', '#8E6040', '#CC9A50', '#F0CC7C', '#FFE8B0', '#FFF8DE']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'mn_grey_hair': pk.make_ramp(['#3C4058', '#686C82', '#989CAC', '#C4C8D0', '#E6E8E8', '#FFFEF8']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # yellow cloth and raincoats: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'mn_yellow_cloth': pk.make_ramp(['#4E2C4C', '#9C5E3C', '#DC9C38', '#FCCC50', '#FFE998', '#FFFBE0']),
    # orange life jackets and cloth: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_orange_cloth': pk.make_ramp(['#481840', '#A4382E', '#F06A28', '#FF9E48', '#FFCC90', '#FFF2DA']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
})
FINE = ('mn_day', 'mn_sunrise', 'mn_gold', 'mn_dusk', 'mn_blue', 'mn_night', 'mn_aurora')          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.62, -0.78)                  # toward the sun on the panel (right, down): a late-August morning, high on the left


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mn_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- lake, far shore and ground

def lake(T, rows, ramp='mn_lake', seed=4, on=None):
    """Calm water: rows of (first row, step), each a level band whose edge is broken into long pieces; far bands thin, near ones deep."""
    ys, ss = zip(*rows)
    at = YY + 1.5 * (vn(XX / 7.0, YY * 1.3, 1.0, seed) - 0.5) * np.clip((YY - ys[0]) / 8, 0, 1)
    s = np.interp(at, ys, ss)
    n = vn(XX / 8.0, YY * 1.1, 1.0, seed + 1)
    T.put((YY >= ys[0]) if on is None else on, ramp, whole(s + 0.5 * (n > 0.76) - 0.5 * (n < 0.2), 2))


def dashes(T, pieces, ramps=('mn_lake',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def landing(T, x0, x1, top, low, light=0.0):
    """Where the path comes down to the water: worn earth widening toward us from the water's edge on the row `top` to the path on the row `low`, a pale wet line of sand along the water."""
    u = np.clip((YY - top) / max(low - top, 1), 0, 1)
    on = (YY >= top) & (YY <= low) & (XX >= x0 - 5 * u + 0.8 * np.sin(YY * 2.1)) & (XX <= x1 + 2 * u)
    T.put(on, 'mn_earth', whole(6.4 + 1.6 * (YY == top) - 0.9 * (vn(XX / 2.6, YY * 1.2, 1.5, 4) < 0.3) + light, 1))


def far_shore(T, crest, water, light=0.0, ramp='mn_pine', seed=3):
    """A low far shore of pines: crest as hand-laid (first column, row) steps of unlike width, never a row of single points, its foot on the one level row above `water`, with a thin pale line of rock there."""
    at = [c for c, _ in crest]
    top = np.array([r for _, r in crest], float)[np.clip(np.searchsorted(at, XX, side='right') - 1, 0, len(at) - 1)]
    on = (YY >= top) & (YY < water)
    T.put(on, ramp, whole(2.9 + 1.0 * (YY - top < 1) + 0.9 * (vn(XX, YY * 1.5, 2.6, seed + 1) > 0.62) - 0.7 * (water - YY < 2) + light, 1))
    T.put(on & (YY == water - 1) & (vn(XX, 0 * XX, 2.4, seed + 5) > 0.6), 'mn_granite', 5.0 + light)


def bank(T, edge, step=3.4, seed=6, light=0.0, ramp='mn_moss'):
    """Our own shore: everything below the hand-laid (column, row) line, low blueberry bushes and moss in soft round tufts, each lit from the left, dark between."""
    top = np.interp(XX, *zip(*edge))
    on = YY >= np.floor(top + 0.5)
    a, b = vn(XX, YY * 1.35, 2.7, seed), vn(XX + 0.9, YY * 1.35 + 1.1, 2.7, seed)
    T.put(on, ramp, whole(step + 4.2 * (b - a) * -1 + 1.2 * (YY - top < 1) + 0.8 * (a - 0.5) + light, 1))
    return on


def path(T, upper, lower, seed=8, light=0.0):
    """A trodden path between two hand-laid (column, row) lines: sunlit earth with a soft shaded upper lip, a few level scuffs, needles and no bars."""
    a, b = np.interp(XX, *zip(*upper)), np.interp(XX, *zip(*lower))
    a = a + 0.9 * (vn(XX, 0 * XX, 2.8, seed) - 0.5)
    b = b + 1.2 * (vn(XX, 0 * XX, 2.4, seed + 1) - 0.5)
    on = (YY >= np.floor(a + 0.5)) & (YY <= np.floor(b + 0.5))
    n = vn(XX / 2.6, YY * 1.2, 1.5, seed + 2)
    T.put(on, 'mn_earth', whole(6.4 - 1.4 * (YY - a < 1) - 1.0 * (n < 0.26) + 1.0 * (n > 0.78) - 0.8 * (b - YY < 0.8) + light, 1))
    return on


def shelf(T, pts, cracks=(), light=0.0, seed=2, ramp='mn_granite'):
    """A low granite shelf: its outline as corners, a pale flat top in the sun, a blue-grey front below it with a stepped edge, slanting cracks, a fleck or two of lichen."""
    on = poly(pts)
    top = np.where(on, YY, 99).min(0)
    deep = 1.6 + 1.0 * (vn(XX, 0 * XX, 3.0, seed) > 0.5)
    s = np.where(YY - top < 1, 8.2, np.where(YY - top < deep, 6.8, 3.8))
    s = s - 1.0 * (vn(XX, YY * 1.5, 2.4, seed + 1) > 0.7)
    T.put(on, ramp, whole(s + light, 1))
    for p in cracks:
        for x, y in along(p, 8):
            x, y = math.floor(x + 0.5), math.floor(y + 0.5)
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                T.dot(x, y, ramp, 2.0 + light)


def root(T, pts, light=0.0):
    """A pine root across the path: a lit 1 px line along hand-laid points with a dark row under it."""
    for x, y in along(pts, 12):
        x, y = math.floor(x + 0.5), math.floor(y + 0.5)
        T.dot(x, y + 1, 'mn_earth', 2.2)
    for x, y in along(pts, 12):
        T.dot(math.floor(x + 0.5), math.floor(y + 0.5), 'mn_pine_bark', 6.0 + light)


# ---- trees

def trunk(T, pts, wide, foot, ramp='mn_pine_bark', light=0.0, seed=5):
    """A pine trunk along (column, row) points from its top to its foot: wide = (px at the top, px at the foot); lit on the left, plum on the right, its bark in long broken plates."""
    ys = np.array([q[1] for q in pts], float)
    mid = np.interp(YY, ys, [q[0] for q in pts])
    w = np.interp(YY, [ys[0], ys[-1]], wide)
    l_, r_ = np.floor(mid - w / 2 + 0.5), np.floor(mid + w / 2 + 0.5)
    on = (XX >= l_) & (XX < np.maximum(r_, l_ + 1)) & (YY >= ys[0]) & (YY <= foot)
    u = (XX - l_ + 0.5) / np.maximum(r_ - l_, 1)
    s = np.select([u < 0.3, u < 0.62], [6.6, 4.8], 2.6)
    plate = vn(XX * 1.3, YY / 2.6, 1.3, seed)
    T.put(on, ramp, whole(s - 1.3 * (plate < 0.3) + 0.9 * (plate > 0.76) + light, 1))
    return on


def birch(T, pts, wide, foot, marks, light=0.0):
    """A paper birch: a white trunk along (column, row) points, a blue-grey shaded right side, and short dark marks by hand, each (row, length), all starting from the shaded side, no two alike."""
    ys = np.array([q[1] for q in pts], float)
    mid = np.interp(YY, ys, [q[0] for q in pts])
    l_ = np.floor(mid - wide / 2 + 0.5)
    for c in range(wide):
        T.put((XX == l_ + c) & (YY >= ys[0]) & (YY <= foot), 'mn_birch', (8.6 if c < max(wide - 1, 1) else 3.6) + light)
    for c, tall in ((-1, 1), (0, 2), (wide - 1, 1), (wide, 2)):              # moss round its foot
        for r in range(tall):
            T.dot(l_[foot, 0] + c, foot - r, 'mn_moss', 4.6 - r)
    for y, long in marks:
        for c in range(long):
            T.dot(l_[y, 0] + wide - 1 - c, y, 'mn_birch', 0.8)


def tufts(T, pads, light=0.0, ramp='mn_pine', seed=7, size=(2.4, 1.5), steps=(6.8, 4.6, 2.2)):
    """The crown of a white or jack pine: hand-laid flat pads of needles (column, row, half width, half height), far ones first, each with a ragged edge, a sunny top on its left and a dark underside; sky shows between them."""
    for k, (x, y, a, b) in enumerate(pads):
        u, v = (XX - x) / a, (YY - y) / b
        rag = 0.55 * (vn(XX, YY, 1.3, seed + k) - 0.5)
        on = u ** 2 + v ** 2 + rag < 1
        own = 0.55 * u + 0.95 * v + 0.35 * (vn(XX, YY, 1.5, seed + 31 + k) - 0.5)
        T.put(on, ramp, np.select([own < -0.32, own < 0.34], steps[:2], steps[2]) + light)


def leaves(T, clumps, light=0.0, ramp='mn_birch_leaf', seed=9):
    """Birch leaves: loose clumps (column, row, radius) of 1 to 2 px leaves with gaps, lit at the upper left, deep green below, a few already gold."""
    for k, (x, y, r) in enumerate(clumps):
        d = np.hypot(XX - x, (YY - y) * 1.15) / r
        n = vn(XX, YY, 1.25, seed + k)
        own = -(0.6 * (XX - x) + 0.8 * (YY - y)) / r
        T.put((d + 0.8 * (n - 0.5) < 0.95), ramp, whole(4.4 + 2.2 * own + 1.4 * (n - 0.5), 1) + light)


def shafts(rays, top, deep, lean=0.62, steps=1.6, fade=10.0):
    """The steps that slanting sunlight adds at each pixel: rays of (column at the row `top`, half width, strength), all leaning `lean` columns a row to the right, soft at the edges, fading in below `top` and out above the row `deep`."""
    s = np.zeros((N, N))
    for x, half, much in rays:
        d = np.abs(XX - (x + lean * (YY - top)))
        s = np.maximum(s, much * np.clip((half + 1.0 - d) / 1.5, 0, 1))
    return whole(steps * s * np.clip((YY - top) / 5.0, 0, 1) * np.clip((deep - YY) / fade, 0, 1), 2)


def berries(T, spots):
    """Blueberry sprays by hand: (column, row, flip): small oval leaves in two greens with two or three dusty blue berries under them."""
    for x, y, flip in spots:
        T.sprite(['..nq..', '.nqpm.', 'mpmbnq', '.mbBm.', '..m.b.'], x, y, dict(inks('mn_moss'), b=('mn_berry', 4.6), B=('mn_berry', 7.4)), flip=flip)


# ---- the paddler and the canoe

LONG = 48                     # the canoe's length in px: 4.95 m at 9.7 px to the metre
HULL = dict(keel=[(0, 3.0), (1.5, 1.0), (4, -0.4), (9, -1.4), (17, -2), (24, -2.1), (31, -2), (38, -1.4), (43, -0.2), (46, 1.8), (48, 4.4)],
            rail=[(0, 4.8), (4, 3.8), (9, 2.8), (16, 2.2), (24, 2), (32, 2.2), (38, 2.8), (43, 4.0), (48, 6.0)],
            floor=[(0, 4.8), (4, 4.4), (9, 4.6), (16, 4.8), (24, 4.8), (32, 4.8), (38, 4.8), (43, 4.8), (48, 6.0)])
TILT = -0.075                  # rows a column: the bow (right) a little higher


def canoe(T, x, row, tilt=TILT, light=0.0):
    """The upturned canoe, its stern's left end at the column x and its middle's line on `row`: keel along the top, the ends curving down, a pale rail along the near edge and the dark inside below it."""
    for c in range(LONG):
        px = x + c
        if not 0 <= px < N:
            continue
        lean = tilt * (c - LONG / 2)
        k, r, f = (math.floor(row + lean + float(curve(HULL[n], c + 0.5)) + 0.5) for n in ('keel', 'rail', 'floor'))
        for y in range(k, r):
            u = (y - k) / max(r - k, 1)
            T.dot(px, y, 'mn_canoe', (7.6 if c < 2 or c > LONG - 3 else 3.0 if y == k else 5.8 if u < 0.5 else 4.6) + light)
        for y in range(r + 1, f + 1 if 3 < c < LONG - 4 else r):
            T.dot(px, y, 'mn_iron', 1.4)
        T.dot(px, r, 'mn_canvas', 7.4 + light)

BODY = ['......yYYY.......',
        '....yyyYYYYY.....',
        '.....hhSeS.......',
        '.....hhsSS.......',
        '......hsS........',
        '.ppp.CCCCcc......',
        'pPPPcCCCccc......',
        'pPPPcCCCC........',
        'pPPPcCCCC........',
        '.ppp.CCCC........',
        '.....bBBB........',
        '.....bBBB........']
LEGS = [['....bbBBB........',
         '...bb..BB........',
         '..bb....BB.......',
         '.oo......BO......',
         '.ooo.....OOO.....'],
        ['....bBBb.........',
         '....bBBb.........',
         '..obBB...........',
         '..o..BB..........',
         '.....OOO.........'],
        ['....BBbbb........',
         '...BB..bb........',
         '..BB....bb.......',
         '.OB......bo......',
         '.OOO.....ooo.....'],
        ['....bBBB.........',
         '....bBBB.........',
         '..OBBb...........',
         '..O..bb..........',
         '.....ooo.........']]
PADDLER = dict(y=('mn_canvas', 5.2), Y=('mn_canvas', 8.2), h=('mn_hair', 1.0), s=('mn_skin', 4.8), S=('mn_skin', 6.0), e=('mn_hair', 1.6), C=('mn_red_cloth', 5.2), c=('mn_red_cloth', 3.6), p=('mn_canvas', 2.6), P=('mn_canvas', 4.8),
               b=('mn_blue_cloth', 1.0), B=('mn_blue_cloth', 2.8), o=('mn_iron', 0.6), O=('mn_iron', 1.8))


def walker(T, x, foot, pose, light=0.0):
    """The paddler with the canoe, walking right: the canoe's stern at the column x, the boots on the row `foot`. pose 0 to 3: a step with the near foot, its passing, a step with the far foot, its passing; a planted boot goes back 4 px a pose while the body goes on 4."""
    at = x + 17
    canoe(T, x, foot - 20, TILT - 0.012 * (pose % 4 == 0) + 0.012 * (pose % 4 == 2), light)
    T.sprite(BODY + LEGS[pose % 4], at, foot, PADDLER, light=light)
    for c, r, step in ((13, 11, 3.6), (14, 12, 3.6), (15, 13, 3.8), (15, 14, 3.8), (16, 15, 4.2), (16, 16, 5.0), (17, 16, 5.0), (11, 11, 5.6), (12, 12, 5.8), (12, 13, 5.8), (13, 14, 6), (13, 15, 6), (13, 16, 6.6), (14, 16, 6.6)):     # the far forearm, then the near one, up to the rails
        T.dot(at + c, foot - r, 'mn_skin', step + light)


# ---- the chipmunk on its log, close to us

CHIPMUNK = {
    'sit': ['.RR.....', 'ReRR..T.', 'CCRR..tT', '.CDCR.tT', '.CRDCRtT', '.RCRDRt.', '.rRRRRr.'],
    'look': ['..RR....', '.ReRR.T.', '.CCRR.tT', '..CDCRtT', '.CRDCRtT', '..CRDRt.', '.rRRRRr.'],
    'run': ['........T', '.RR....tT', 'ReRR...tT', 'CCRDDDDt.', '.CRCCCCR.', '..CRRRRR.', '..r.r..r.'],
    'dash': ['.......T.', '.RR...tT.', 'ReRR..tT.', 'CCRDDDt..', '.CRCCCCR.', '..CRRRRR.', '.r..r...r'],
    'peek': ['.RR.', 'ReRR', 'CCRR', '.CDC'],
}


def chipmunk(T, kind, x, foot, flip=False):
    """The chipmunk, a few metres nearer to us than the paddler: russet, a cream stripe between two dark ones along its side, its tail straight up."""
    T.sprite(CHIPMUNK[kind], x, foot, dict(R=('mn_chipmunk', 5.0), r=('mn_chipmunk', 3.4), D=('mn_chipmunk', 1.6), C=('mn_chipmunk', 8.6), e=('mn_chipmunk', 0.4), t=('mn_chipmunk', 3.6), T=('mn_chipmunk', 6.2)), flip=flip)


def bush(T, x, y, a, b, light=0.0, seed=3):
    """A blueberry bush close to us: a dark heart under small oval leaves in two greens, a few dusty blue berries."""
    d = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 + 0.7 * (vn(XX, YY, 1.6, seed) - 0.5)
    on = (d < 1) & (YY <= y + b)
    n = vn(XX + 0.5 * YY, YY * 1.5, 1.5, seed + 1)
    T.put(on, 'mn_moss', whole(1.8 + 2.6 * (n > 0.46) + 1.6 * (n > 0.68) - 0.8 * (XX > x + 0.4 * a) + light, 1))
    for i in range(int(a * b * 0.22)):
        c, r = x + a * (1.5 * float(_hash(float(i), 1.0, seed)) - 0.8), y + b * (1.3 * float(_hash(float(i), 2.0, seed)) - 0.5)
        if 0 <= c < N - 1 and 0 <= r < N - 1 and on[int(r), int(c)]:
            T.dot(int(c), int(r), 'mn_berry', 7.0)
            T.dot(int(c) + 1, int(r), 'mn_berry', 4.2)


def log(T, x0, x1, top, light=0.0):
    """A fallen pine, close to us: its sunny upper side, plates of bark, a dark underside, a pad of moss."""
    edge = top + 0.9 * (vn(XX, 0 * XX, 5.0, 3) > 0.6)
    on = (XX >= x0) & (XX <= x1) & (YY >= edge)
    d = YY - edge
    s = np.select([d < 1, d < 2, d < 4], [7.6, 5.8, 4.2], 2.2) - 1.4 * (vn(XX / 3.0, YY, 1.4, 4) < 0.28)
    T.put(on, 'mn_pine_bark', whole(s + light, 1))
    T.put(on & (d < 1 + 1.4 * vn(XX, 0 * XX, 2.0, 6)) & (vn(XX, 0 * XX, 4.0, 8) > 0.62), 'mn_moss', 6.0)
    for j, row in enumerate(['.ww.', 'wmmw', 'wmbm', 'wbmw', '.mm.']):     # its broken end, pale wood round an off-centre heart
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x0 - 2 + i, top + j, 'mn_wood', {'w': 7.6, 'm': 6.0, 'b': 3.6}[ch] + light)


def wood(T, crest, foot, seed=5, light=0.0, ramp='mn_glade'):
    """The shade of a pine wood: a dark mass under a hand-laid crest, soft uprights of trunks and paler gaps in it, where shafts of sun can show."""
    top = np.interp(XX, *zip(*crest)) + 1.6 * (vn(XX, 0 * XX, 1.6, seed) - 0.5)
    on = (YY >= top) & (YY <= foot) & (XX <= crest[-1][0])
    n = vn(XX, YY / 1.4, 3.0, seed + 1)
    T.put(on, ramp, whole(1.6 + 0.8 * (n > 0.62) - 0.6 * (n < 0.3) + 1.6 * (YY - top < 1.2) + light, 2))


# ---- for the other designs of the series (not in this picture, tested only in still scenes)

def aurora(T, veils, p=0, ramp='mn_aurora', sky_='mn_night', seed=6):
    """Northern lights over a night sky. veils: (hem as (column, row) points, rows it reaches up, strength in steps): each a soft curtain, brightest just above its ragged hem and fading upward in uneven rays; the brightness walks slowly along it,
    once a loop. Only sky pixels take it."""
    for k, (hem, tall, much) in enumerate(veils):
        x0, x1 = hem[0][0], hem[-1][0]
        low = curve(hem, np.clip(XX, x0, x1)) + 1.2 * (vn(XX, 0 * XX, 2.6, seed + k) - 0.5)
        up = (low - YY) / (tall * (0.65 + 0.7 * vn(XX, 0 * XX, 3.4, seed + 9 + k)))
        ray = 0.72 + 0.5 * (vn(XX, 0 * XX, 2.0, seed + 3 + k) - 0.5) + 0.22 * np.sin(2 * math.pi * (XX / 40.0 - p / BEATS) + k)
        ends = np.clip(np.minimum(XX - x0, x1 - XX) / 8.0, 0, 1)
        s = much * ray * ends * np.where(up < 0, np.clip(1 + (YY * 0 + low - YY) / 2.2, 0, 1), np.clip(1 - up, 0, 1) ** 1.3)
        here = np.isin(T.name, [T.index(sky_), T.index(ramp)]) & (s > 0.6)
        old = np.where(T.name == T.index(ramp), T.step, 0.0)
        T.put(here, ramp, np.clip(np.maximum(old, 0) * 0.5 + 0.8 + s, 0, 8.6))


def river(T, pts, wide, ramp='mn_river', step=6.0, only=None, seed=3):
    """A river or creek along hand-laid (column, row) points, far to near; wide: (far, near) half widths in px; a dark bank above it and a pale broken lip below."""
    P = along(pts, 20)
    for k in range(2):
        for i, (x, y) in enumerate(P):
            h = wide[0] + (wide[1] - wide[0]) * i / len(P)
            on = (np.abs(XX - x) <= h * 1.6 + (k == 0)) & (np.abs(YY - y + (k == 0) * 0.9) <= h * 0.62)
            if only is not None:
                on &= only
            if k == 0:
                T.put(on, 'mn_stones', 1.6)
            else:
                T.put(on, ramp, whole(step - 1.2 * (vn(XX / 3.0, YY * 1.2, 1.0, seed) > 0.62) + 1.2 * (vn(XX / 3.0, YY * 1.2 + 9, 1.0, seed) > 0.72), 1))


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='mn_superior', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: mn_superior, mn_lake, mn_river, mn_night_water, mn_aurora_water; mn_glass with a small lift for a lake that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in mn_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='mn_night_water', seed=3):
    """The light of one lamp on dark water: level pieces on every second row below `top`, bright and narrow first, then wider, dimmer and further out of line, swaying a pixel in pairs of rows once a loop. Keep two lamps 6 px or more apart."""
    for j in range(0, deep, 2):
        u = j / deep
        long = 1 + int(round((wide - 1) * (0.35 + 0.65 * float(_hash(float(j), float(x), seed))) * (0.5 + 0.5 * u)))
        at = int(round(x - long / 2 + 2.2 * u * (float(_hash(float(j), 7.0 + x, seed)) - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * p / BEATS + j)))
        for i in range(long):
            if 0 <= at + i < N and top + j < N and float(_hash(float(j), x + 3.0, seed)) > 0.12:
                T.dot(at + i, top + j, ramp, whole(warm - 2.6 * u - 0.7 * (i in (0, long - 1) and long > 2), 2))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def milky_way(T, pts, wide=7.0, ramp='mn_night', seed=12):
    """The Milky Way on a mn_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
    xs, _ = zip(*pts)
    d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / wide
    band = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    here = T.name == T.index(ramp)
    T.step = np.where(here, np.clip(T.step + whole(4.5 * np.clip(band, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if here[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


def steam(T, x, y, tall, p=0, lean=0.35, ramp='mn_mist', light=0.0, seed=3):
    """A narrow plume from (x, y), `tall` rows high, leaning right: overlapping puffs that widen, wear thin and pale toward blue as they climb, each moving into the next one's place once in eight poses."""
    n = 7
    for i in range(n - 1, -1, -1):
        u = (i + p % 8 / 8) / n
        cx, cy, r = x + lean * tall * u ** 1.3, y - tall * u, 1.3 + 0.16 * tall * u
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.8 * r)) + 1.1 * (vn(XX, YY, 2.0, seed + i) - 0.5) + 0.45 * u
        own = -0.6 * (XX - cx) / r - 0.8 * (YY - cy) / r
        T.put(d < 0.95, ramp, whole(np.select([own > 0.3, own > -0.3], [8.4, 7.0], 5.4) - 2.4 * u + light, 1))


def boulder(T, pts, light=0.0, seed=2, ramp='mn_basalt'):
    """A block of fallen rock: its outline as corners, a pale flat top, a lit left face, a shaded right one parted by a crooked edge."""
    on = poly(pts, 0.8 * (vn(XX, YY, 2.0, seed) - 0.5))
    top = np.where(on, YY, 99).min(0)
    xs = [q[0] for q in pts]
    u = (XX - min(xs)) / (max(xs) - min(xs))
    s = np.where(YY - top < 2, 7.4, np.where(u < 0.42 + 0.10 * (vn(YY, 0 * YY, 2.5, seed) - 0.5), 6.0, 3.0))
    s = s - 0.9 * (vn(XX, YY, 2.3, seed + 2) > 0.68)
    T.put(on, ramp, whole(s + light, 1))

PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}

PEOPLE_INK = [dict(h=('mn_hair', 0.6), s=('mn_skin', 6.2), z=('mn_skin', 4.8), c=('mn_teal', 5.0), d=('mn_teal', 3.2), t=('mn_blue_cloth', 3.0), q=('mn_blue_cloth', 2.0), u=('mn_iron', 1.6)),
              dict(h=('mn_violet_cloth', 5.0), s=('mn_skin', 5.6), z=('mn_skin', 4.4), c=('mn_orange_cloth', 5.4), d=('mn_orange_cloth', 3.4), t=('mn_iron', 3.4), q=('mn_iron', 2.4), u=('mn_canoe', 3.4)),
              dict(h=('mn_hair', 3.4), s=('mn_skin', 7.2), z=('mn_skin', 6.0), c=('mn_red_cloth', 4.8), d=('mn_red_cloth', 3.0), t=('mn_blue_cloth', 4.2), q=('mn_blue_cloth', 3.0), u=('mn_iron', 2.2)),
              dict(h=('mn_hair', 1.4), s=('mn_skin', 6.6), z=('mn_skin', 5.2), c=('mn_violet_cloth', 6.4), d=('mn_violet_cloth', 4.2), t=('mn_wood', 3.0), q=('mn_wood', 2.0), u=('mn_yellow_cloth', 5.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('mn_hair', 1.6 if skin[1] > 5 else 0.0), v=('mn_orange_cloth', 4.6), **wear), flip=flip, light=light)


def mist(T, banks, p=0, ramp='mn_mist', seed=5):
    """Mist lying on water: hand-laid wisps (column, row, half width, half height, step), far ones first, unlike sizes, each a flat soft lens with a ragged pale crest and a bluer underside; they drift a pixel or two to the right and back once a loop."""
    for k, (x, y, a, b, step) in enumerate(banks):
        x = x + 1.4 * math.sin(2 * math.pi * p / BEATS + 1.7 * k)
        u, v = (XX - x) / a, (YY - y) / b
        d = u ** 2 + v ** 2 + 0.9 * (vn((XX - x) / 2.4, YY, 1.6, seed + k) - 0.5)
        T.put(d < 0.9, ramp, whole(step - 1.4 * (v > 0.25) + 0.8 * (v < -0.35), 2))


def fall(T, lip, foot, p=0, ramp='mn_fall', seed=4):
    """One step of a waterfall: lip as (column, row) points from its left to its right edge, the water dropping to the row `foot` in 1 px threads of unlike tones that slide 2 px a pose (a 16-row repeat closes in 32 poses), a bright broken lip, foam heaped at the foot."""
    x0, x1 = lip[0][0], lip[-1][0]
    top = np.floor(np.interp(XX, *zip(*lip)) + 0.5)
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    at = np.mod(YY - 2 * p + np.floor(16 * _hash(XX, 0 * XX, seed)), 16)
    T.put(on, ramp, whole(4.6 + 2.2 * _hash(XX, 0 * XX + 5, seed) + 1.2 * (at < 5) - 1.4 * (at > 12) + 1.6 * (YY - top < 1) - 1.0 * ((XX == x0) | (XX == x1)), 1))
    T.put((YY >= foot - 1.6 * vn(XX, 0 * XX, 2.0, seed + 1)) & (YY <= foot + 1) & (XX >= x0 - 2) & (XX <= x1 + 2), ramp, 8.0)


def cliff(T, crest, foot, faces, ramp='mn_basalt', dark=2.2, seed=5, light=0.0, beds=0.0):
    """A rock face between a hand-laid crest, (column, row) points, and the level row `foot`: faces are hand-laid (polygon, step) planes, warm toward the sun and dark away from it; beds: how strongly level beds show (0 for North Shore rock, 1 for limestone bluffs)."""
    on = poly(list(crest) + [(crest[-1][0], foot + 1), (crest[0][0], foot + 1)], np.round(1.2 * (vn(0 * XX, YY, 1.5, seed) - 0.5))) & (YY <= foot)
    T.put(on, ramp, dark + light)
    for pts, step in faces:
        T.put(on & poly(pts), ramp, step + light)
    at, run = np.mod(np.floor(YY + 0.06 * XX), 4), vn(XX, YY * 3.0, 3.4, seed)
    T.step = np.where(on, np.clip(T.step - beds * ((at == 1) & (run > 0.4)) + 0.6 * beds * ((at == 2) & (run > 0.6)) - 0.8 * (vn(XX, YY, 2.4, seed + 1) > 0.74), 0.4, 10), T.step)
    return on


def crowns(T, balls, ramp='mn_oak', light=0.0, seed=3):
    """Round broadleaf crowns, one oak or a whole wood: hand-laid balls (column, row, radius), far ones first, unlike sizes, each ragged, sunny at the upper left, dark below right."""
    for k, (x, y, r) in enumerate(balls):
        d = np.hypot(XX - x, 1.1 * (YY - y)) / r + 0.45 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = (0.62 * (XX - x) + 0.78 * (YY - y)) / r + 0.6 * (vn(XX, YY, 1.7, seed + 20 + k) - 0.5)
        T.put(d < 1, ramp, np.select([own < -0.36, own < 0.2], [6.4, 4.6], 2.4) + light)


def grasses(T, on, ramp='mn_rice', step=4.6, tall=6, seed=3, light=0.0, heads=None):
    """Tall grass standing in front of us, wild rice or bluestem: each column one blade with its own height and tone, dark at the foot; `on`: where its feet stand; heads: (ramp, step) of the seed heads that lean to the right on one blade in four."""
    cols = np.nonzero(on.any(0))[0]
    for row in range(N):
        for x in cols:
            if not on[row, x] or (row - int(3 * _hash(float(x), 1.0, seed))) % 3 or float(_hash(float(x), float(row), seed)) < 0.35:
                continue
            h = int(tall * (0.6 + 0.6 * float(_hash(float(x), float(row), seed + 1))))
            tone = step + 2.4 * (float(_hash(float(x), float(row), seed + 2)) - 0.5) + light
            for j in range(h):
                T.dot(x + (j > h * 0.7), row - j, ramp, whole(tone - 1.8 * (1 - j / h), 1))
            if heads and (x * 7 + row) % 4 == 0:
                for j in range(2):
                    T.dot(x + 1 + j, row - h - j + 1, heads[0], heads[1] + light)

CONE = {7: ['..cCc..', '.pCccP.', 'pPPqPPp', 'P.PpP.P', '..P.q..'], 5: ['.cCc.', 'pCccP', 'PqPPp', 'P.P.q'], 3: ['cCc', 'PqP']}


def coneflower(T, x, foot, tall, big=5, lean=0):
    """A purple coneflower: a copper cone over drooping petals of unlike length on a thin stem, one leaf to a side."""
    for j in range(tall):
        T.dot(x + (lean if j < tall * 0.4 else 0), foot - tall + 1 + j, 'mn_prairie', 2.6)
    T.dot(x + 1, foot - tall // 2, 'mn_prairie', 4.6)
    T.sprite(CONE[big], x + lean - big // 2, foot - tall, dict(c=('mn_bluestem', 4.0), C=('mn_monarch', 5.6), p=('mn_coneflower', 7.4), P=('mn_coneflower', 5.6), q=('mn_coneflower', 3.4)))


def pad(T, x, y, half, light=0.0, bloom=False):
    """A lily pad on still water: a flat disc `half` px to each side with a notch toward us, a pale far edge and a dark row below; bloom: a small white flower on its far edge."""
    d = np.hypot((XX - x) / half, (YY - y) / (0.42 * half))
    T.put((np.hypot((XX - x) / half, (YY - y - 1) / (0.42 * half)) < 1), 'mn_lily', 0.8)
    T.put(d < 1, 'mn_lily', whole(4.6 + 1.6 * (YY < y - 0.2 * half) - 1.0 * (XX > x + 0.4 * half) + light, 1))
    T.put((np.abs(XX - x - 1) < 0.6) & (YY > y) & (d < 1), 'mn_lily', 1.4)
    if bloom:
        T.sprite(['.W.w.', 'WWyWw', '.wWw.'], int(x) - 2, int(y) - int(0.4 * half), dict(W=('mn_white', 8.6), w=('mn_white', 4.4), y=('mn_corn', 5.0)))


def block(T, x, foot, wide, tall, side=3, ramp='mn_mill_brick', roof='mn_iron', panes=(), lit=False, light=0.0):
    """A plain building, mill, cabin, stall or far tower: a sunny front, a shaded side on its right, a roof line one row deep that juts 1 px; panes: hand-laid (column, row, width, height) windows counted from its top left corner, in no even grid; lit: light in them. light=-3 or so at dusk."""
    top = foot - tall + 1
    for a, b, step in ((x, x + wide, 6.0), (x + wide, x + wide + side, 3.0)):
        T.put((XX >= a) & (XX < b) & (YY >= top) & (YY <= foot), ramp, whole(step - 0.9 * (vn(XX, YY * 1.6, 1.6, 4) > 0.72) + light, 2))
    if roof:
        T.put((XX >= x - 1) & (XX <= x + wide + side) & (YY == top - 1), roof, np.where(XX < x + wide, 5.6, 3.4) + light / 2)
    for c, r, w, h in panes:
        T.put((XX >= x + c) & (XX < x + c + w) & (YY >= top + r) & (YY < top + r + h), 'mn_lamp' if lit else 'mn_iron', 8.0 if lit else 2.6)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (6, 2.0), (12, 4.0), (17, 6.5), (21, 8.0)], water=21, foot=53,
        crest=((0, 15), (24, 17), (26, 16), (29, 15), (31, 16), (36, 17), (41, 18), (44, 17), (46, 16), (51, 17), (56, 16), (61, 15)),
        rows=[(21, 7.0), (23, 6.2), (26, 5.4), (32, 4.6), (40, 4.0), (48, 3.4)],
        glints=((22, 30, 36, 8.4), (23, 42, 50, 7.6), (24, 27, 31, 7.6), (25, 36, 43, 8.4), (27, 30, 34, 7.6), (28, 46, 53, 7.6), (30, 38, 42, 8.4), (33, 50, 55, 7.6), (36, 30, 35, 7.6), (39, 42, 48, 8.4), (42, 50, 54, 7.6)),
        edge=((0, 35), (12, 37), (24, 40), (38, 43), (50, 45.6), (63, 47)),
        wood=((0, 5), (6, 6), (11, 11), (17, 12), (20, 14), (24, 16), (24.6, 22), (25, 30), (27, 31), (27.6, 36), (29, 41)),
        other=((29, 6, 11, 7.0), (30, 4, 12, 6.0), (31, 7, 11, 5.0)),
        back=((((13, 4), (14.4, 24), (14, 44)), (2, 3), 44), (((22, 12), (22.4, 30), (23, 44)), (1, 2), 43)),
        back_pads=((11, 14, 4, 1.6), (18, 11, 4.6, 1.7), (10, 7.6, 4, 1.6), (15.4, 5, 4, 1.8), (26, 18, 3.6, 1.3), (20, 14.6, 3, 1.2), (22.6, 11.6, 2.6, 1.2), (26, 24, 3.2, 1.3), (27.6, 30.6, 3.4, 1.4), (30, 36.6, 3.2, 1.3)),
        near=(((2, -1), (2.6, 30), (2, 62)), (4, 6), 62), near_pads=((7, 8, 5, 1.8), (4, 3, 8, 2.4), (12, 1, 5, 1.8)),
        birches=((((60.4, 0), (59, 20), (58, 48)), 3, 47, ((9, 2), (16, 1), (19, 2), (27, 2), (33, 1), (36, 2), (43, 2))), (((62.6, 6), (63.4, 48)), 2, 47, ((14, 1), (24, 1), (39, 1)))),
        leaves=((60, 2, 5.5), (54, 5, 3.6), (62, 9, 3.6), (49, 2, 3.0), (55, 11, 2.2)),
        rays=((-2, 1.4, 1.0), (7.5, 0.9, 0.8), (14.5, 1.8, 1.0)), shaft=(8, 48),
        shelves=((((30, 45), (33, 43.4), (40, 43), (45, 44.6), (47, 47), (40, 48.4), (31, 48)), (((38, 43), (37, 48)),)),),
        log=(37, 63, 59), chip=42, berries=((27, 60, False), (20, 63, True), (12, 62, False), (31, 63, False)),
    ),
    False: dict(
        sky=[(0, 1.0), (8, 1.75), (18, 3.25), (24, 5.5), (29, 8.0)], water=29, foot=54,
        crest=((0, 25), (18, 26), (21, 26), (24, 25), (27, 25), (30, 26), (37, 27), (41, 26), (46, 25), (51, 26), (56, 25), (61, 24)),
        rows=[(29, 7.0), (31, 6.2), (34, 5.4), (39, 4.6), (45, 4.0), (51, 3.4)],
        glints=((30, 30, 36, 8.4), (31, 42, 50, 7.6), (32, 27, 31, 7.6), (33, 36, 43, 8.4), (35, 30, 34, 7.6), (36, 46, 53, 7.6), (38, 38, 42, 8.4), (41, 50, 55, 7.6), (44, 30, 35, 7.6), (47, 42, 48, 8.4), (48, 52, 55, 7.6)),
        edge=((0, 38), (12, 40), (24, 42), (38, 44.6), (50, 46.6), (63, 48)),
        wood=((0, 10), (5, 12), (8, 18), (12, 25.6), (19, 26.4), (21, 27.6), (21.6, 34), (23, 35), (24, 40), (26, 43)),
        other=((34, 5, 7, 7.0), (35, 4, 8, 6.0), (36, 5, 8, 5.0)),
        back=((((9, 7), (10, 24), (10, 45)), (2, 3), 45), (((17, 27), (17.4, 44)), (1, 2), 44)),
        back_pads=((7, 18, 3.6, 1.5), (11.6, 14.6, 3, 1.4), (7.6, 11, 3.4, 1.5), (10, 8, 3, 1.5), (16, 28, 3.6, 1.4), (22, 29.6, 3, 1.3), (24, 35, 3.4, 1.3), (26, 40, 2.8, 1.2)),
        near=(((1, -1), (1.6, 30), (1, 62)), (4, 5), 62), near_pads=((4, 6, 5, 1.8), (3, 1.6, 8, 2.2), (11, 1, 4, 1.4)),
        birches=((((60.4, 0), (59, 20), (58, 48)), 3, 48, ((9, 2), (16, 1), (19, 2), (27, 2), (33, 1), (36, 2), (43, 2))), (((62.6, 6), (63.4, 48)), 2, 48, ((14, 1), (24, 1), (39, 1)))),
        leaves=((60, 2, 5.5), (55, 5, 3.0), (62, 9, 3.6), (55, 11, 2.2)),
        rays=((-6, 1.2, 1.0), (2.5, 1.4, 1.0), (10, 0.8, 0.8)), shaft=(17, 50),
        shelves=((((30, 46), (33, 44.4), (40, 44), (45, 45.6), (47, 48), (40, 49.4), (31, 49)), (((38, 44), (37, 49)),)),),
        log=(37, 63, 60), chip=42, berries=((27, 61, False), (20, 63, True), (12, 62, False), (31, 63, False)),
    ),
}

# the chipmunk's part, step by step, 16 a loop, on the frame when the walker holds still: (first step, kind, columns from its place on the log, facing right)
PART = ((0, 'look', 1, 0), (1, 'run', 3, 1), (2, 'dash', 8, 1), (3, None, 0, 0), (8, 'peek', 11, 0), (10, 'run', 6, 0), (11, 'sit', 0, 0), (13, 'look', 1, 0), (14, 'sit', 0, 0), (15, 'look', 1, 0))


def scene(art, p=0, q=0):
    P = PLAN[art]
    T = Tones()
    foot = P['foot']
    sky(T, P['sky'])
    far_shore(T, P['crest'], P['water'])
    lake(T, P['rows'])
    dashes(T, [(y, a, b, s + 1.4 * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(a), float(y), 5))))) for y, a, b, s in P['glints']])
    wood(T, P['wood'], foot - 8)
    for y, a, b, step in P['other']:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'mn_lake', step)
    for pts, wide, low in P['back']:
        trunk(T, pts, wide, low, light=-0.8)
    tufts(T, P['back_pads'], light=-0.6)
    bank(T, P['edge'])
    for pts, cracks in P['shelves']:
        shelf(T, pts, cracks)
    for pts, wide, low, marks in P['birches']:
        birch(T, pts, wide, low, marks)
    leaves(T, P['leaves'])
    path(T, ((0, foot - 5), (30, foot - 4.4), (63, foot - 5)), ((0, foot + 2), (30, foot + 2), (40, foot + 1), (63, foot + 1)))
    landing(T, 49, 55, foot - 7, foot - 4)
    root(T, ((16, foot + 1), (20, foot), (25, foot + 1.4)))
    root(T, ((6, foot - 2), (10, foot - 2.6), (14, foot - 1.4)))
    uncross(T)
    sun = shafts(P['rays'], *P['shaft'], steps=3.0) * np.isin(T.name, [T.index(n) for n in ('mn_lake', 'mn_day')], invert=True)
    T.step = np.clip(T.step + sun, 0, 10)
    before = T.name.copy(), T.step.copy()
    walker(T, (8 + 4 * p + 48) % 128 - 48, foot, p)
    T.step = np.where((T.name != before[0]) | (T.step != before[1]), np.clip(T.step + whole(0.35 * sun, 2), 0, 10), T.step)      # a soft light slides along the canoe as it passes
    log(T, *P['log'])
    berries(T, P['berries'])
    kind, dx, flip = [v[1:] for v in PART if v[0] <= q][-1]
    if kind:
        chipmunk(T, kind, P['chip'] + dx, P['log'][2] - 1, flip)
    bush(T, 60, P['log'][2] - 1, 5, 6)
    trunk(T, *P['near'])
    tufts(T, P['near_pads'])
    return T


def frame_at(p, art, q=None):
    im = np.zeros((N, N, 3))
    scene(art, p, p // 2 if q is None else q).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, (k + 1) // 3 % 16), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'portage')

if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('mn_')}
    skies = {'day': [(y, pk.shade('mn_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
