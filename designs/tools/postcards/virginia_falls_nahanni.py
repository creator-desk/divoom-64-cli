"""Nahanni: an immense waterfall splits round a tower of rock, above a tiny canoe camp. Opener of the Northwest Territories series.

The picture: a clear afternoon early in September, the low northern sun on the left, gold on the leaves and cold blue shade in the gorge. The South Nahanni drops about 90 m on both sides of one tall sharp tower of layered limestone. The broad arm on the left is a leaning rush over broken ledges, the narrow one on the right a short steep drop from a lower lip; the tower stands higher than both. Spray rises from the foot and drifts to the right over gold birches. On a gravel bar near us lie two small tents, an upturned canoe and a fire.

Two scales, both measured on the drawing. The fall: 30 px from lip to foot in the art, 0.33 px to the metre, so a person there would be under 0.6 px tall (23 px and 0.26 px to the metre on the face). The camp is about nine times nearer (eleven on the face): 2.9 px to the metre, a person 5 px, a tent 9 x 5 px, the canoe 16 px or 5.5 m.

The story, one a loop: the water slides 2 px a pose in a 16-row repeat; the spray swells, three great puffs cross the tower, drift over the birches and wear away; someone walks from the blue tent to the fire and back while a friend sits there; the smoke leans and straightens; three gold leaves blow past; in the art two far birds cross the sky.

The face: plain sky for the clock and date; the lip lies at row 28, the tower stands to the right of the digits, and nothing moves at columns 10 to 54 above row 28.

For the series: the nt_ ramps; TEXT for pale skies and TEXT_LIGHT for dark ones; SAFE, the lowest step of each ramp that may lie behind TEXT at 4.5:1, and SAFE_LIGHT, the highest that may lie behind TEXT_LIGHT (None: no step may); Tones, rock, rim, arm, spray_at, veil, birch, leaves, spruce, shrubs, bar, tent, canoe, smoke and the rest. What follows "for the other designs of the series" is not in this picture and was tried only in still scenes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'virginia-falls-nahanni'
FRAMES, SPEED = 48, 200
META = {"title": "Nahanni", "category": "nature",
        "description": "An immense waterfall splits round a tower of rock on the South Nahanni River, its spray drifting over gold birches and a tiny canoe camp. #nahanni #northwestterritories #pixelart"}
# the series' dark pair, for pale skies: a clock in deep indigo and a date in tundra crimson
TEXT = ('#101C54', '#680C34')
# the series' light pair, for dusk and night: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')
SAFE = {
    'nt_day': 1.4, 'nt_low_sun': 0.9, 'nt_dusk': 6.2, 'nt_night': 7.6, 'nt_aurora': 4.9, 'nt_aurora_edge': 7.2, 'nt_arctic_sky': 2.6, 'nt_cloud': 0.8, 'nt_mist': 2.1, 'nt_spray': 2.2,
    'nt_smoke': 3.5, 'nt_sulphur': 4.3, 'nt_river': 5.6, 'nt_glacier': 5.2, 'nt_clear': 4.9, 'nt_inland': 6.4, 'nt_arctic_sea': 5.9, 'nt_channel': 5.1, 'nt_night_water': 7.3,
    'nt_aurora_water': 6.5, 'nt_fall': 3.3, 'nt_granite': 5.1, 'nt_wall': 5.0, 'nt_limestone': 6.0, 'nt_red_shale': 6.8, 'nt_yellow_shale': 4.3, 'nt_peat': 7.5, 'nt_gravel': 4.7,
    'nt_crimson': 7.3, 'nt_rust': 5.7, 'nt_bearberry': 6.6, 'nt_sedge': 4.9, 'nt_cotton': 2.0, 'nt_gold_leaf': 4.2, 'nt_gold_shade': 6.7, 'nt_spruce': 7.7, 'nt_moss': 6.3, 'nt_birch': 3.3,
    'nt_bark': 6.7, 'nt_red_paint': 6.6, 'nt_yellow_paint': 3.7, 'nt_teal_paint': 5.1, 'nt_blue_paint': 5.6, 'nt_violet_paint': 6.0, 'nt_white': 2.1, 'nt_log': 6.2, 'nt_board': 5.4,
    'nt_pipe': 4.6, 'nt_canvas': 3.8, 'nt_tent_lit': 4.9, 'nt_iron': 7.1, 'nt_lamp': 5.2, 'nt_flame': 4.8, 'nt_headlamp': 4.0, 'nt_caribou': 6.3, 'nt_antler': 5.3, 'nt_moose': 7.9,
    'nt_wolf': 5.5, 'nt_fleece': 2.0, 'nt_goose': 6.4, 'nt_trout': 5.8, 'nt_skin': 5.6, 'nt_hair': 8.4, 'nt_fair_hair': 3.8, 'nt_grey_hair': 4.0, 'nt_red_cloth': 6.3, 'nt_blue_cloth': 5.7,
    'nt_yellow_cloth': 3.6, 'nt_green_cloth': 5.8, 'nt_violet_cloth': 5.9}
SAFE_LIGHT = {
    'nt_day': None, 'nt_low_sun': None, 'nt_dusk': 3.2, 'nt_night': 6.1, 'nt_aurora': 2.8, 'nt_aurora_edge': 4.3, 'nt_arctic_sky': None, 'nt_cloud': None, 'nt_mist': None, 'nt_spray': None,
    'nt_smoke': 0.4, 'nt_sulphur': 1.3, 'nt_river': 2.9, 'nt_glacier': 2.4, 'nt_clear': 2.3, 'nt_inland': 3.7, 'nt_arctic_sea': 3.0, 'nt_channel': 2.6, 'nt_night_water': 5.2,
    'nt_aurora_water': 4.3, 'nt_fall': 0.8, 'nt_granite': 2.0, 'nt_wall': 2.4, 'nt_limestone': 2.9, 'nt_red_shale': 3.8, 'nt_yellow_shale': 1.9, 'nt_peat': 4.8, 'nt_gravel': 1.7,
    'nt_crimson': 4.2, 'nt_rust': 3.0, 'nt_bearberry': 3.3, 'nt_sedge': 2.3, 'nt_cotton': None, 'nt_gold_leaf': 2.1, 'nt_gold_shade': 3.7, 'nt_spruce': 5.0, 'nt_moss': 3.3, 'nt_birch': 1.3,
    'nt_bark': 4.0, 'nt_red_paint': 3.4, 'nt_yellow_paint': 1.6, 'nt_teal_paint': 2.6, 'nt_blue_paint': 3.0, 'nt_violet_paint': 3.4, 'nt_white': None, 'nt_log': 3.7, 'nt_board': 2.7,
    'nt_pipe': 2.4, 'nt_canvas': 1.4, 'nt_tent_lit': 2.8, 'nt_iron': 4.9, 'nt_lamp': 3.2, 'nt_flame': 2.2, 'nt_headlamp': 2.4, 'nt_caribou': 3.7, 'nt_antler': 2.8, 'nt_moose': 5.5,
    'nt_wolf': 2.9, 'nt_fleece': None, 'nt_goose': 4.5, 'nt_trout': 3.1, 'nt_skin': 3.0, 'nt_hair': 6.0, 'nt_fair_hair': 1.6, 'nt_grey_hair': 1.4, 'nt_red_cloth': 3.0, 'nt_blue_cloth': 3.1,
    'nt_yellow_cloth': 1.5, 'nt_green_cloth': 3.1, 'nt_violet_cloth': 3.5}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # low gold sun: cold blue (0-1), lilac grey (2-3), apricot rose (4-5), gold (6-8), pale gold (9-10)
    'nt_low_sun': pk.make_ramp(['#6494D2', '#A0AED6', '#E8BCA8', '#FFC878', '#FFDE8C', '#FFF3C4']),
    # long violet dusk: deep indigo (0-1), violet (2-3), mauve (4-5), rose (6-7), apricot (8-9), pale gold (10)
    'nt_dusk': pk.make_ramp(['#1C2260', '#473F92', '#8260B2', '#CC84B0', '#FFAE92', '#FFE2AC']),
    # deep indigo night: ink (0-1), indigo (2-3), blue violet (4-5), slate blue (6-7), star white (9-10)
    'nt_night': pk.make_ramp(['#070826', '#10144A', '#1F2C72', '#42589C', '#9CB0DC', '#FBFCEC']),
    # strong aurora, its green body: indigo (0-1), deep teal (2-3), green (4-6), bright green (7-8), green white (9-10)
    'nt_aurora': pk.make_ramp(['#10144A', '#0E4C66', '#15966E', '#42D888', '#A6F8A8', '#F2FFDC']),
    # its upper edge: indigo (0-1), violet (2-4), orchid (5-6), rose (7-8), pale rose (9-10)
    'nt_aurora_edge': pk.make_ramp(['#10144A', '#372A80', '#7240AE', '#BC5CB8', '#F296C0', '#FFE0E6']),
    # grey sky over the Arctic sea: slate blue (0-1), blue grey (2-4), silver (5-7), pale pearl (8-10)
    'nt_arctic_sky': pk.make_ramp(['#5A6C8E', '#8494AE', '#A8B4C6', '#C8CED6', '#E2E0DA', '#F8F0E0']),
    # cloud in low sun: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white gold (9-10)
    'nt_cloud': pk.make_ramp(['#7090C6', '#A0B2DA', '#D0D0E2', '#F2E6DC', '#FFF4DC', '#FFFDF2']),
    # mist on water: river blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nt_mist': pk.make_ramp(['#43709C', '#74A0C0', '#A8C6D8', '#D6DEE2', '#FAECD4', '#FFFDF0']),
    # spray of a great fall: gorge blue (0-1), blue lilac (2-4), silver (5-6), cream (7-8), white gold (9-10)
    'nt_spray': pk.make_ramp(['#4A6CA0', '#7E9CCA', '#B2C8E2', '#DCE6EC', '#FDF3DE', '#FFFDF0']),
    # woodsmoke: slate blue (0-2), dove blue (3-5), lilac grey (6-7), warm white (8-10)
    'nt_smoke': pk.make_ramp(['#465878', '#6E82A2', '#9AA8C0', '#C2C8D2', '#E6DFD8', '#FFF6E4']),
    # sulphur smoke of a burning cliff: plum (0-1), brown mauve (2-3), dun rose (4-5), sulphur buff (6-7), pale yellow (8-10)
    'nt_sulphur': pk.make_ramp(['#4C405E', '#7C6874', '#AC9484', '#D4BE92', '#F2E2AC', '#FFF9DA']),
    # ---- water
    # cold clear river: ink blue (0-1), deep blue green (2-3), river blue (4-5), clear pale blue (6-7), shine (8-10)
    'nt_river': pk.make_ramp(['#0A2A50', '#105274', '#2484A0', '#5EB2C0', '#B2DCDC', '#FCF6DC']),
    # glacier green: deep pine teal (0-1), green (2-3), jade (4-5), milky jade (6-7), pale (8-10)
    'nt_glacier': pk.make_ramp(['#0C3848', '#14625E', '#30937C', '#70BEA0', '#BCE2C8', '#FAFAE0']),
    # vast clear lake: deep blue (0-1), blue (2-3), clear turquoise (4-5), thin water over pale stones (6-8), sun (9-10)
    'nt_clear': pk.make_ramp(['#0C2E68', '#175C98', '#2E94BC', '#78C2C6', '#C4DECC', '#FFF6DA']),
    # inland sea: navy (0-1), cobalt (2-3), sea blue (4-5), blue grey (6-7), whitecap (8-10)
    'nt_inland': pk.make_ramp(['#0A1E4C', '#143E7C', '#2868AC', '#6496C4', '#B8D2E2', '#FFFAEC']),
    # grey Arctic sea: ink slate (0-1), slate (2-3), grey green (4-5), pale grey (6-7), foam (8-10)
    'nt_arctic_sea': pk.make_ramp(['#1C2C46', '#36506A', '#587888', '#8AA4A8', '#C4D0CC', '#F8F4E6']),
    # channels at sunset from above: violet blue (0-1), plum (2-3), rose copper (4-5), gold (6-8), white gold (9-10)
    'nt_channel': pk.make_ramp(['#26285E', '#6C4278', '#C4686C', '#F8A24C', '#FFD670', '#FFF6CA']),
    # still water at dusk and night with lamps: ink (0-1), indigo (2-3), violet (4-5), rose amber (6-7), lamp gold (8-10)
    'nt_night_water': pk.make_ramp(['#060A2A', '#131C56', '#3A3A86', '#946698', '#F0A070', '#FFE49C']),
    # still water under an aurora: ink (0-1), indigo teal (2-3), teal (4-5), green (6-7), pale green (8-10)
    'nt_aurora_water': pk.make_ramp(['#060A2A', '#0E2A54', '#12606E', '#26A07A', '#7EDE9C', '#E6FED2']),
    # falling water: gorge blue (0-1), blue (2-3), glass blue (4-5), pale blue (6-7), white (8), sunlit white (9-10)
    'nt_fall': pk.make_ramp(['#1E4C84', '#4484BC', '#82B6DC', '#BEDCEE', '#EFF6F4', '#FFFDEE']),
    # ---- rock and ground
    # granite of the lakes: indigo (0-1), mauve grey (2-3), rose grey (4-5), pink grey (6-7), warm pale (8-10)
    'nt_granite': pk.make_ramp(['#302E58', '#625C80', '#988694', '#C8A69E', '#ECCCB4', '#FFF0D8']),
    # sheer mountain granite: blue ink (0-1), slate (2-3), grey (4-5), pale grey (6-7), sunlit buff (8-10)
    'nt_wall': pk.make_ramp(['#20284C', '#465478', '#7C889E', '#B0B4B8', '#DED4C0', '#FFF2D4']),
    # layered limestone: blue violet (0-1), slate brown (2-3), grey brown (4-5), buff (6-7), sunlit cream (8-10)
    'nt_limestone': pk.make_ramp(['#262C52', '#4C4C6C', '#807276', '#B49A80', '#E2C698', '#FFEEC6']),
    # burnt shale, red: plum (0-1), maroon (2-3), brick red (4-5), coral brick (6-7), peach (8-10)
    'nt_red_shale': pk.make_ramp(['#2E1A40', '#682C42', '#AA443C', '#D87050', '#F4AA7A', '#FFE0B8']),
    # burnt shale, yellow: umber plum (0-1), ochre brown (2-3), ochre (4-5), sulphur gold (6-7), pale (8-10)
    'nt_yellow_shale': pk.make_ramp(['#44304C', '#82583E', '#C08C3E', '#E8BE56', '#FAE08E', '#FFF6CA']),
    # peat, turf cut open, mud: ink brown (0-1), peat (2-3), brown (4-5), dun (6-7), pale (8-10)
    'nt_peat': pk.make_ramp(['#1C1834', '#3E2C3A', '#664A40', '#947254', '#C6A47A', '#F2DEB4']),
    # gravel bar, stones of a clear bed: slate (0-1), blue grey (2-3), grey (4-5), warm grey (6-7), pale stone (8-10)
    'nt_gravel': pk.make_ramp(['#2C3C5A', '#586880', '#8A929C', '#B8B4AC', '#E0D4BE', '#FFF4DA']),
    # ---- plants
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # bearberry leaf: wine ink (0-1), deep red (2-3), pure red (4-5), red orange (6-7), pale (8-10)
    'nt_bearberry': pk.make_ramp(['#3A0F3C', '#86163C', '#D42A34', '#F86040', '#FFA67C', '#FFE4C8']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # cotton grass silk: violet blue (0-1), lilac (2-4), pearl (5-6), cream (7-8), white (9-10)
    'nt_cotton': pk.make_ramp(['#5C6498', '#949CC6', '#C8CADC', '#EEE6DC', '#FFF8E4', '#FFFFF6']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # the same leaf in shade: indigo (0-1), mauve brown (2-3), bronze (4-5), dull gold (6-7), pale (8-10)
    'nt_gold_shade': pk.make_ramp(['#26244C', '#4C3C54', '#7C604C', '#AC8A46', '#D2B45C', '#F0DC94']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # moss, willow, low bushes still green: ink teal (0-1), deep green (2-3), moss (4-5), yellow green (6-7), pale (8-10)
    'nt_moss': pk.make_ramp(['#12304A', '#20524A', '#48783E', '#8CA046', '#CEC868', '#F8F0B2']),
    # birch bark: slate marks (0-1), blue shade (2-4), pearl (5-6), birch white (7-8), sunlit (9-10)
    'nt_birch': pk.make_ramp(['#2A2E54', '#667AA4', '#A4B4D0', '#DCDEE0', '#FFF4DC', '#FFFFF2']),
    # spruce and pine bark: plum (0-1), brown (2-3), grey brown (4-5), tan (6-7), lit (8-10)
    'nt_bark': pk.make_ramp(['#221A3C', '#4A3448', '#7A584E', '#AE8460', '#DEB888', '#FFE8BC']),
    # ---- what people build
    # red paint: violet shade (0-1), wine (2-3), red (4-5), warm red (6-7), in lamplight (8-10)
    'nt_red_paint': pk.make_ramp(['#30184C', '#782448', '#C83A3E', '#EE6A48', '#FFAC6C', '#FFE6AE']),
    # yellow paint: violet shade (0-1), ochre plum (2-3), mustard (4-5), yellow (6-7), in lamplight (8-10)
    'nt_yellow_paint': pk.make_ramp(['#3E2E5C', '#8C6048', '#D89C38', '#F8CA4A', '#FFE488', '#FFF8CC']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # blue paint: indigo shade (0-1), deep blue (2-3), blue (4-5), sky blue (6-7), in lamplight (8-10)
    'nt_blue_paint': pk.make_ramp(['#161C54', '#26468C', '#3C78C8', '#78AAE2', '#C4D8E4', '#FFF6DA']),
    # violet paint: indigo shade (0-1), plum (2-3), violet (4-5), lilac (6-7), in lamplight (8-10)
    'nt_violet_paint': pk.make_ramp(['#221A54', '#4C3688', '#805ABA', '#B090DA', '#E6C8DC', '#FFF2DC']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # log walls, weathered: plum (0-1), brown (2-3), log brown (4-5), honey (6-7), in lamplight (8-10)
    'nt_log': pk.make_ramp(['#281A3E', '#543444', '#8C5C44', '#C48E54', '#F0C27C', '#FFECBC']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # raised steel pipes: indigo (0-1), slate (2-3), steel (4-5), silver (6-7), shine (8-10)
    'nt_pipe': pk.make_ramp(['#1E2654', '#465480', '#8090AE', '#B6C0CC', '#E4E2DC', '#FFF8E4']),
    # canvas, tents by day: violet brown (0-1), dun (2-3), canvas (4-5), pale canvas (6-7), sunlit (8-10)
    'nt_canvas': pk.make_ramp(['#423862', '#7E6C76', '#BC9E84', '#E6CC9C', '#FFECC0', '#FFFCE4']),
    # a tent lit from inside: night plum (0-1), wine brown (2-3), orange (4-5), amber (6-7), gold (8), cream (9-10)
    'nt_tent_lit': pk.make_ramp(['#221E56', '#6C3654', '#CC6C3C', '#FAA844', '#FFD880', '#FFF8D4']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # ---- light at night
    # lamp and lit window: indigo (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'nt_lamp': pk.make_ramp(['#1A1C58', '#583060', '#B85A48', '#FAA63E', '#FFDA78', '#FFFADC']),
    # flame and coals: wine (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'nt_flame': pk.make_ramp(['#46143E', '#A82A32', '#F45E26', '#FF9E30', '#FFD85E', '#FFFBD0']),
    # headlamp, cold white: indigo (0-1), blue (2-4), ice blue (5-6), white (7-10)
    'nt_headlamp': pk.make_ramp(['#141C50', '#345090', '#7EA2D8', '#C8E0F8', '#F4FCFF', '#FFFFFF']),
    # ---- animals
    # caribou coat: ink brown (0-1), dark brown (2-3), grey brown (4-5), fawn (6-7), pale neck (8-10)
    'nt_caribou': pk.make_ramp(['#241A36', '#4A3644', '#7A6058', '#AE9278', '#E0CCAC', '#FFF6DE']),
    # antler: umber (0-1), brown (2-3), tan (4-5), horn (6-7), pale (8-10)
    'nt_antler': pk.make_ramp(['#382238', '#6C4440', '#A4744E', '#D2A872', '#F2D8A6', '#FFF4D4']),
    # moose, brown feathers: ink (0-1), near black brown (2-3), brown (4-5), russet tan (6-7), buff (8-10)
    'nt_moose': pk.make_ramp(['#120F2A', '#302032', '#583A38', '#8C6248', '#C69A6C', '#F4D8A8']),
    # wolf, goose's back: slate ink (0-1), slate (2-3), grey (4-5), silver fawn (6-7), pale (8-10)
    'nt_wolf': pk.make_ramp(['#1C203C', '#444A62', '#787C88', '#ACA8A2', '#DAD0BE', '#FFF8E6']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # goose's head, raven, loon: blue black (0-2), slate (3-5), silver (6-7), white (9-10)
    'nt_goose': pk.make_ramp(['#06081E', '#1A203E', '#464E6C', '#8C92A4', '#D4D4D4', '#FFFCF0']),
    # lake trout: deep green (0-1), olive slate (2-3), grey green (4-5), spotted gold (6-7), silver belly (8-10)
    'nt_trout': pk.make_ramp(['#12303E', '#345048', '#667A5C', '#A2A878', '#DAD6B0', '#FFF8E4']),
    # ---- people
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # fair hair: umber (0-1), honey brown (2-3), fair (4-6), pale (7-10)
    'nt_fair_hair': pk.make_ramp(['#4A3042', '#8E6242', '#CC9C52', '#F0CE80', '#FFE8B2', '#FFF8DE']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'nt_grey_hair': pk.make_ramp(['#3A405E', '#666E88', '#969EB0', '#C4C8D2', '#E6E8E8', '#FFFEF6']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # green cloth, green canoe: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'nt_green_cloth': pk.make_ramp(['#0C2840', '#145046', '#288450', '#64B45C', '#B6DC80', '#F6FAC8']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nt_violet_cloth': pk.make_ramp(['#221856', '#4C3286', '#8058B4', '#B492D8', '#E2CAEE', '#FFF6FA']),
})
FINE = ('nt_day', 'nt_low_sun', 'nt_dusk', 'nt_night', 'nt_aurora', 'nt_aurora_edge', 'nt_arctic_sky')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.85, -0.42)                  # toward the sun on the panel (right, down): a clear September afternoon, the northern sun low on the left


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


# ---- sky, water and trees

def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def dashes(T, pieces, ramps=('nt_river',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the gorge

def rock(T, pts, faces, beds=(), dip=0.0, dark=2.4, ramp='nt_limestone', seed=5, jog=1.2, light=0.0):
    """A mass of layered limestone: its outline as corners, roughened by up to a pixel every second row; faces: hand-laid (polygon, step) planes, bright toward the sun; beds: rows, at the column 0, of the ledges that run across it with `dip` rows a
    column: each a broken lit line over a broken dark one, with gaps of unlike length."""
    on = poly(pts, np.round(jog * (_hash(0 * XX, YY // 2, seed) - 0.5)))
    T.put(on, ramp, dark + light)
    for f, step in faces:
        T.put(on & poly(f, np.round(jog * (_hash(0 * XX, YY // 2, seed + 3) - 0.5))), ramp, step + light)
    at = np.floor(YY - dip * XX + 0.5)
    s = T.step - 0.8 * (vn(XX, YY * 1.6, 2.4, seed + 1) > 0.72)
    for b in beds:
        run = vn(XX, 0 * XX + b, 3.2, seed + b)
        s = s + (1.5 * ((at == b) & (run > 0.36)) - 1.3 * ((at == b + 1) & (run > 0.30)))
    T.step = np.where(on, np.clip(s, 0.4, 9.4), T.step)
    return on


def rim(T, firs, light=0.0):
    """The spruces along a rim, far off: hand-laid (column, top row, foot row) points, each a thin ragged spire that widens downward, lit on its left side."""
    for x, top, foot in firs:
        for y in range(top, foot + 1):
            half = min(2, (y - top + 1) // 2)
            for c in range(-half, half + 1):
                T.dot(x + c, y, 'nt_spruce', (3.4 if c < 0 else 2.2 if c == 0 else 1.4) + 0.7 * ((y + c) % 3 == 0) + light)


def arm(T, rows, p, seed=3, shade=None, across=None, ledge=(), light=0.0):
    """One arm of the great fall: rows of (row, left, right), from the lip to the foot. The water is drawn as threads that keep their share of the width, so they lean and spread with it; every thread has its own tone and a paler length that slides down
    2 px a pose in a 16-row repeat, which closes in 32 poses. shade: steps taken away at each pixel (an array); across: how many threads (default: one a pixel at the widest); ledge: (row, first column, last column, step) pieces where the water breaks over a step of rock."""
    ys = [r for r, _, _ in rows]
    n = across or max(r - l_ for _, l_, r in rows)
    for y in range(ys[0], ys[-1] + 1):
        l_, r_ = (int(math.floor(np.interp(y, ys, [q[i] for q in rows]) + 0.5)) for i in (1, 2))
        for x in range(l_, r_ + 1):
            i = math.floor((x - l_ + 0.5) / (r_ - l_ + 1) * n)
            g, h = float(_hash(float(i // 2), 2.0, seed)), float(_hash(float(i), 1.0, seed))
            fold = float(vn(i / 3.2, y / 22.0, 1.0, seed + 6))
            at = (y - 2 * p + math.floor(16 * h)) % 16
            s = 4.9 + 2.5 * g + 0.7 * (at < 6) - 0.9 * (at > 11) + 1.0 * (y - ys[0] < 2) - 2.6 * (fold < 0.36) - 1.3 * (0.36 <= fold < 0.48) - (shade[y, x] if shade is not None else 0) + light
            T.dot(x, y, 'nt_fall', 4.0 if x == l_ else round(2 * min(s, 6.0 if x == r_ else 10)) / 2)
    for y, a, b, up in ledge:
        for x in range(a, b + 1):
            if 0 <= x < N and T.names[T.name[y, x]] == 'nt_fall':
                T.dot(x, y, 'nt_fall', T.step[y, x] + up)


# ---- spray

def spray_at(P, p):
    """How thick the spray stands at each pixel, 0 to 1, and its tone. The banks at the foot of the fall swell and sink once a loop; three great puffs rise from them one after another, drift to the right over the birches and wear away, and the loop
    ends with the spray as it began. Returns (banks, puffs, step)."""
    phase = 2 * math.pi * p / BEATS
    still = np.zeros((N, N))
    for k, (x, y, a, b, much) in enumerate(P['banks']):
        n = vn(XX - 0.8 * math.sin(phase), YY * 1.2, 3.6, 40 + k) - 0.5
        d = np.hypot((XX - x) / a, (YY - y) / b) + 0.5 * n
        still = 1 - (1 - still) * (1 - much * (1 + 0.10 * math.sin(phase - 0.6 * k)) * np.clip(1.25 - d, 0, 1) ** 1.2)
    go = np.zeros((N, N))
    for k, (start, long, x0, y0, x1, y1, r0, r1, much) in enumerate(P['puffs']):
        u = (p - start) / long
        if not 0 < u < 1:
            continue
        x, y, r = x0 + (x1 - x0) * u ** 1.2, y0 + (y1 - y0) * u ** 0.8, r0 + (r1 - r0) * u
        n = vn(XX - x, (YY - y) * 1.2, 3.8, 60 + k) - 0.5
        d = np.hypot((XX - x) / (1.3 * r), (YY - y - 0.12 * (XX - x)) / (0.66 * r)) + 1.1 * n + 0.35 * (vn(XX - x, YY - y, 2.0, 80 + k) - 0.5)
        go = 1 - (1 - go) * (1 - much * math.sin(math.pi * u) ** 1.1 * np.clip(1.2 - d, 0, 1))
    both = 1 - (1 - still) * (1 - go)
    tone = 3.8 + 0.6 * P['dim'] + 4.2 * both + 0.9 * (vn(XX, YY * 1.3, 4.2, 47) > 0.55)
    return still, go, tone


def veil(im, much, tone, ramp='nt_spray', levels=10):
    """Lay a soft veil over the painted picture: how much of it shows (0 to 1, in tenths) and its step at each pixel."""
    a = whole(np.clip(much, 0, 0.9), levels)[..., None]
    return im * (1 - a) + colours(ramp, whole(tone, 1)) * a


def bow(im, much, B):
    """A faint broken piece of rainbow in the spray: B = (column and row of its centre, radius, first and last angle in degrees, strength). Four pale bands a pixel deep, strongest where the spray is thick, fading at both ends."""
    x, y, r, a0, a1, strong = B
    d = np.hypot(XX - x, YY - y) - r
    ang = np.degrees(np.arctan2(y - YY, XX - x))
    ends = np.clip(np.minimum(ang - a0, a1 - ang) / 14.0, 0, 1) * (0.55 + 0.45 * (vn(XX, YY, 4.0, 77) > 0.4))
    for i, c in enumerate(('#9A8CE0', '#86D0C8', '#FBE690', '#FFAE9C')):
        a = whole(strong * ends * np.clip(much * 1.5, 0, 1) * (np.abs(d - i) < 0.5), 12)[..., None]
        im = im * (1 - a) + np.array(rgb(c), float) * a
    return im


# ---- the near bank

def birch(T, pts, wide, foot, marks, light=0.0):
    """A paper birch: a white trunk along (column, row) points, lit on the left, its last column in blue shade, short dark marks by hand, (row, length) each, all starting from the shaded side."""
    ys = np.array([q[1] for q in pts], float)
    l_ = np.floor(np.interp(YY, ys, [q[0] for q in pts]) - wide / 2 + 0.5)
    for c in range(wide):
        T.put((XX == l_ + c) & (YY >= ys[0]) & (YY <= foot), 'nt_birch', (8.6 if c < max(wide - 1, 1) else 3.6) + light)
    for y, long in marks:
        for c in range(long):
            T.dot(l_[y, 0] + wide - 1 - c, y, 'nt_birch', 0.8)


def leaves(T, clumps, light=0.0, ramp='nt_gold_leaf', seed=9, steps=(7.8, 6.2, 4.2, 2.4)):
    """Birch and aspen leaves in September: hand-laid ragged clumps (column, row, half width, half height), far ones first, each pale gold toward the sun on the left, amber and russet below, with notches in its edge. ramp: nt_gold_shade for trees in shade."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        n = vn(XX, YY, 1.5, seed + k)
        own = 0.75 * u + 0.6 * v + 1.0 * (n - 0.5)
        T.put(u * u + v * v + 0.9 * (n - 0.5) < 0.95, ramp, np.select([own < -0.45, own < 0.10, own < 0.6], steps[:3], steps[3]) + light)


def spruce(T, x, top, foot, wide, light=0.0, seed=3):
    """A narrow northern spruce: short boughs droop from one column, the two sides out of step, each lit at its left end."""
    for y in range(top, foot + 1):
        u = (y - top) / max(foot - top, 1)
        for side in (-1, 1):
            tier = (y + (side > 0) + seed) % 3
            reach = int(wide * (0.10 + 0.90 * u ** 0.7) * (0.50 + 0.28 * tier) * (0.85 + 0.35 * float(_hash(float(y // 3), float(side), seed))) + 0.5)
            for c in range(reach + 1):
                T.dot(x + side * c, y, 'nt_spruce', (2.0 + 2.4 * (c >= reach - 0.5) + 0.8 * (tier == 0) if side < 0 else 1.2 + 0.5 * (tier == 2)) + light)


def shrubs(T, clumps, ramp='nt_crimson', light=0.0, seed=15):
    """Low bushes: hand-laid ragged domes (column, foot row, half width, height), lit on the upper left."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.4, seed + k)
        own = 0.7 * u - 0.7 * v + 0.9 * (n - 0.5)
        T.put((u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= y), ramp, np.select([own < -0.5, own < 0.1], [6.4, 4.6], 2.6) + light)


def bar(T, edge, seed=6, light=0.0):
    """A gravel bar: everything below the hand-laid (column, row) line, pale stones in the sun with a wet dark edge at the water, flat scattered patches and no rows."""
    top = np.interp(XX, *zip(*edge))
    on = YY >= np.floor(top + 0.5)
    n, m = vn(XX / 1.7, YY * 1.2, 1.5, seed), vn(XX / 3.0, YY, 3.0, seed + 1)
    T.put(on, 'nt_gravel', whole(5.2 + 1.0 * (n > 0.72) - 1.2 * (n < 0.24) - 0.8 * (m < 0.36) - 2.6 * (YY - top < 0.6) + light, 1))
    return on


# ---- the camp

TENT = ['..LMMMM..', '.LLLMMMM.', '.LdLMMMMm', 'LLdLLMMMm', 'LddLLmmmm']


def tent(T, x, foot, ramp='nt_canvas', light=0.0):
    """A small ridge tent seen at a slant, 9 x 5 px: a sunlit front on the left with its dark opening, a level ridge, the long side in half shade."""
    T.sprite(TENT, x, foot, dict(L=(ramp, 8.0), M=(ramp, 5.2), m=(ramp, 3.4), d=(ramp, 1.0)), light=light)
    for c in range(x + 4, x + 11):
        T.dot(c, foot + 1, 'nt_gravel', 2.6)


def canoe(T, x, foot, long=16, ramp='nt_red_cloth', light=0.0):
    """A canoe lying upside down on the stones, side on: a long low hull with a lit keel line, ends that curve down, a dark gap beneath."""
    for c in range(long):
        end = min(c, long - 1 - c)
        top = foot - (0 if end < 1 else 1 if end < 4 else 2)
        for y in range(top, foot + 1):
            T.dot(x + c, y, ramp, (6.2 if y == top and end > 1 else 4.6 if y < foot else 3.0) + light)
        if 1 < end:
            T.dot(x + c, foot + 1, 'nt_gravel', 1.4)

CAMPERS = {
    # five rows tall: hat or hair, face, jacket, jacket, legs
    'stand': ['.h.', '.s.', 'ccd', 'ccd', 't.t'],
    'step': ['.h.', '.s.', 'ccd', 'ccd', '.t.'],
    'sit': ['.hh..', '.hs..', 'ccd..', 'ccdtt', 'ctttt'],
}
# who they are: a brown-skinned woman in red with black hair, a fair man in blue, an older dark-skinned man in violet with grey hair
WHO = (dict(h=('nt_hair', 0.6), s=('nt_skin', 5.2), c=('nt_red_cloth', 5.0), d=('nt_red_cloth', 3.2), t=('nt_blue_cloth', 1.6)),
       dict(h=('nt_fair_hair', 5.0), s=('nt_skin', 8.0), c=('nt_blue_cloth', 4.6), d=('nt_blue_cloth', 3.0), t=('nt_iron', 1.6)),
       dict(h=('nt_grey_hair', 6.0), s=('nt_skin', 3.2), c=('nt_violet_cloth', 5.4), d=('nt_violet_cloth', 3.4), t=('nt_iron', 2.0)))


def smoke(im, x, y, p, tall=14, lean=0.5, ramp='nt_smoke', much=0.85, keep=None):
    """A thread of woodsmoke from a small fire at (x, y): one unbroken line a pixel or two wide that leans with the wind, more in the middle of the loop, and wears away as it climbs."""
    a, tone = np.zeros((N, N)), np.zeros((N, N))
    lean = lean + 0.28 * math.sin(math.pi * p / BEATS) ** 2
    for j in range(tall):
        u = j / tall
        at = x + lean * j + 0.8 * u * math.sin(0.75 * j - 2 * math.pi * p / BEATS)
        for c in range(math.floor(at - 1), math.floor(at + 3)):
            cover = np.clip((0.95 + 0.9 * u) - abs(c - at), 0, 1)
            if 0 <= c < N and 0 <= y - j < N:
                a[y - j, c], tone[y - j, c] = max(a[y - j, c], much * cover * (1 - u) ** 0.5), 8.2 - 2.0 * u
    if keep is not None:
        a = a * keep
    return veil(im, a, tone, ramp)


def flying_leaves(T, flights, p):
    """A few gold leaves on the wind: (first pose, first column, first row, columns a pose, rows a pose, poses), each one pixel, dipping as it goes."""
    for k, (start, x, y, dx, dy, long) in enumerate(flights):
        i = p - start
        if 0 <= i < long:
            T.dot(x + dx * i, y + dy * i + 1.4 * math.sin(1.1 * i + k), 'nt_gold_leaf', 8.4 if (i + k) % 2 else 6.6)

BIRDS = (['v...', '.VVv'], ['.VV.', 'v..v'])


def birds(T, pair, p):
    """Two small far birds, one a little ahead and higher: (first pose, column, row, columns a pose, poses)."""
    for k, (start, x, y, dx, long) in enumerate(pair):
        i = p - start
        if 0 <= i < long:
            T.sprite(BIRDS[(i // 2 + k) % 2], x + dx * i, y - i // 4, dict(v=('nt_goose', 3.2), V=('nt_goose', 1.6)))


# ---- for the other designs of the series (not in this picture, tested only in still scenes)

def cloud(T, heads, base, light=0.0, ramp='nt_cloud', sun=-1, seed=3):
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


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='nt_inland', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: nt_inland, nt_river, nt_river, nt_night_water, nt_aurora_water; nt_night_water with a small lift for a lake that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in nt_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='nt_night_water', seed=3):
    """The light of one lamp on dark water: level pieces on every second row below `top`, bright and narrow first, then wider, dimmer and further out of line, swaying a pixel in pairs of rows once a loop. Keep two lamps 6 px or more apart."""
    for j in range(0, deep, 2):
        u = j / deep
        long = 1 + int(round((wide - 1) * (0.35 + 0.65 * float(_hash(float(j), float(x), seed))) * (0.5 + 0.5 * u)))
        at = int(round(x - long / 2 + 2.2 * u * (float(_hash(float(j), 7.0 + x, seed)) - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * p / BEATS + j)))
        for i in range(long):
            if 0 <= at + i < N and top + j < N and float(_hash(float(j), x + 3.0, seed)) > 0.12:
                T.dot(at + i, top + j, ramp, whole(warm - 2.6 * u - 0.7 * (i in (0, long - 1) and long > 2), 2))


def boulder(T, pts, light=0.0, seed=2, ramp='nt_granite'):
    """A block of fallen rock: its outline as corners, a pale flat top, a lit left face, a shaded right one parted by a crooked edge."""
    on = poly(pts, 0.8 * (vn(XX, YY, 2.0, seed) - 0.5))
    top = np.where(on, YY, 99).min(0)
    xs = [q[0] for q in pts]
    u = (XX - min(xs)) / (max(xs) - min(xs))
    s = np.where(YY - top < 2, 7.4, np.where(u < 0.42 + 0.10 * (vn(YY, 0 * YY, 2.5, seed) - 0.5), 6.0, 3.0))
    s = s - 0.9 * (vn(XX, YY, 2.3, seed + 2) > 0.68)
    T.put(on, ramp, whole(s + light, 1))


def mist(T, banks, p=0, ramp='nt_mist', seed=5):
    """Mist lying on water: hand-laid wisps (column, row, half width, half height, step), far ones first, unlike sizes, each a flat soft lens with a ragged pale crest and a bluer underside; they drift a pixel or two to the right and back once a loop."""
    for k, (x, y, a, b, step) in enumerate(banks):
        x = x + 1.4 * math.sin(2 * math.pi * p / BEATS + 1.7 * k)
        u, v = (XX - x) / a, (YY - y) / b
        d = u ** 2 + v ** 2 + 0.9 * (vn((XX - x) / 2.4, YY, 1.6, seed + k) - 0.5)
        T.put(d < 0.9, ramp, whole(step - 1.4 * (v > 0.25) + 0.8 * (v < -0.35), 2))


def cliff(T, crest, foot, faces, ramp='nt_limestone', dark=2.2, seed=5, light=0.0, beds=0.0):
    """A rock face between a hand-laid crest, (column, row) points, and the level row `foot`: faces are hand-laid (polygon, step) planes, warm toward the sun and dark away from it; beds: how strongly level beds show (0 for North Shore rock, 1 for limestone bluffs)."""
    on = poly(list(crest) + [(crest[-1][0], foot + 1), (crest[0][0], foot + 1)], np.round(1.2 * (vn(0 * XX, YY, 1.5, seed) - 0.5))) & (YY <= foot)
    T.put(on, ramp, dark + light)
    for pts, step in faces:
        T.put(on & poly(pts), ramp, step + light)
    at, run = np.mod(np.floor(YY + 0.06 * XX), 4), vn(XX, YY * 3.0, 3.4, seed)
    T.step = np.where(on, np.clip(T.step - beds * ((at == 1) & (run > 0.4)) + 0.6 * beds * ((at == 2) & (run > 0.6)) - 0.8 * (vn(XX, YY, 2.4, seed + 1) > 0.74), 0.4, 10), T.step)
    return on


def crowns(T, balls, ramp='nt_gold_leaf', light=0.0, seed=3):
    """Round broadleaf crowns, one oak or a whole wood: hand-laid balls (column, row, radius), far ones first, unlike sizes, each ragged, sunny at the upper left, dark below right."""
    for k, (x, y, r) in enumerate(balls):
        d = np.hypot(XX - x, 1.1 * (YY - y)) / r + 0.45 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = (0.62 * (XX - x) + 0.78 * (YY - y)) / r + 0.6 * (vn(XX, YY, 1.7, seed + 20 + k) - 0.5)
        T.put(d < 1, ramp, np.select([own < -0.36, own < 0.2], [6.4, 4.6], 2.4) + light)


def grasses(T, on, ramp='nt_sedge', step=4.6, tall=6, seed=3, light=0.0, heads=None):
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


def block(T, x, foot, wide, tall, side=3, ramp='nt_red_paint', roof='nt_iron', panes=(), lit=False, light=0.0):
    """A plain building, mill, cabin, stall or far tower: a sunny front, a shaded side on its right, a roof line one row deep that juts 1 px; panes: hand-laid (column, row, width, height) windows counted from its top left corner, in no even grid; lit: light in them. light=-3 or so at dusk."""
    top = foot - tall + 1
    for a, b, step in ((x, x + wide, 6.0), (x + wide, x + wide + side, 3.0)):
        T.put((XX >= a) & (XX < b) & (YY >= top) & (YY <= foot), ramp, whole(step - 0.9 * (vn(XX, YY * 1.6, 1.6, 4) > 0.72) + light, 2))
    if roof:
        T.put((XX >= x - 1) & (XX <= x + wide + side) & (YY == top - 1), roof, np.where(XX < x + wide, 5.6, 3.4) + light / 2)
    for c, r, w, h in panes:
        T.put((XX >= x + c) & (XX < x + c + w) & (YY >= top + r) & (YY < top + r + h), 'nt_lamp' if lit else 'nt_iron', 8.0 if lit else 2.6)

PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}

PEOPLE_INK = [dict(h=('nt_hair', 0.6), s=('nt_skin', 6.2), z=('nt_skin', 4.8), c=('nt_green_cloth', 5.0), d=('nt_green_cloth', 3.2), t=('nt_blue_cloth', 3.0), q=('nt_blue_cloth', 2.0), u=('nt_iron', 1.6)),
              dict(h=('nt_violet_cloth', 5.0), s=('nt_skin', 5.6), z=('nt_skin', 4.4), c=('nt_yellow_cloth', 5.4), d=('nt_yellow_cloth', 3.4), t=('nt_iron', 3.4), q=('nt_iron', 2.4), u=('nt_green_cloth', 3.4)),
              dict(h=('nt_hair', 3.4), s=('nt_skin', 7.2), z=('nt_skin', 6.0), c=('nt_red_cloth', 4.8), d=('nt_red_cloth', 3.0), t=('nt_blue_cloth', 4.2), q=('nt_blue_cloth', 3.0), u=('nt_iron', 2.2)),
              dict(h=('nt_hair', 1.4), s=('nt_skin', 6.6), z=('nt_skin', 5.2), c=('nt_violet_cloth', 6.4), d=('nt_violet_cloth', 4.2), t=('nt_moose', 3.0), q=('nt_moose', 2.0), u=('nt_yellow_cloth', 5.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('nt_hair', 1.6 if skin[1] > 5 else 0.0), v=('nt_yellow_cloth', 4.6), **wear), flip=flip, light=light)


def stars(T, spots, ramp='nt_night'):
    """Single stars by hand: (column, row, step), only where the night sky lies; never one above or beside another."""
    for x, y, step in spots:
        if T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, step)


def aurora(sky_steps, folds, p=0, seed=6, ramp='nt_night'):
    """A strong aurora as a picture (N x N x 3). sky_steps: the night sky's step at each pixel. folds: far ones first, (hem as (column, row) points, rows the rays reach up, strength 0 to 1, lean in columns a row): the hem may double back on itself, which
    makes a real fold. Each curtain is brightest just above a thin hem, green in its body, violet and then rose where it fades; a slow wave of light walks along it once a loop. Green and rose are laid over the sky's own blue in twelfths, so that nothing greys."""
    im = colours(ramp, whole(sky_steps, 4))
    green, edge = np.zeros((N, N)), np.zeros((N, N))
    for k, (hem, tall, much, lean) in enumerate(folds):
        P = along(hem, 40)
        run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        g, e, hits = np.zeros((N, N)), np.zeros((N, N)), np.full((N, N), 1e-6)
        for (x, y), d in zip(P, run):
            ray = 0.45 + 0.75 * float(vn(d / 1.7, 0.0, 1.0, seed + k)) + 0.18 * math.sin(2 * math.pi * (d / 46.0 - p / BEATS) + k)
            high = tall * (0.65 + 0.6 * float(vn(d / 4.0, 3.0, 1.0, seed + 9 + k)))
            ends = min(1.0, d / 7.0, (run[-1] - d) / 7.0)
            for j in range(-2, int(high) + 1):
                px, py = math.floor(x + lean * j + 0.5), math.floor(y - j + 0.5)
                if 0 <= px < N and 0 <= py < N:
                    u = j / high
                    g[py, px] += much * ray * ends * (0.35 if j < -1 else 0.8 if j < 0 else max(0.0, 1 - 1.15 * u) ** 0.9)
                    e[py, px] += much * ray * ends * math.exp(-((u - 0.72) / 0.24) ** 2)
                    hits[py, px] += 1
        green, edge = np.maximum(green, g / np.maximum(hits, 1)), np.maximum(edge, e / np.maximum(hits, 1))
    for level, name, reach in ((edge, 'nt_aurora_edge', 6.0), (green, 'nt_aurora', 7.6)):
        a = whole(np.clip(level, 0, 1), 12)[..., None]
        im = im * (1 - a) + colours(name, 3.0 + reach * a[..., 0]) * a
    return im


def in_water(im, shore, ramp='nt_aurora_water', dark=0.8, squash=1.0):
    """The sky `im` turned over in still water below the row `shore`, on one water ramp by its brightness, darker toward us, every second row two steps darker so that it lies in level bands, pairs of rows slipped a pixel: returns the water's step at each pixel, for put()."""
    lum = im @ np.array([0.299, 0.587, 0.114])
    out = np.zeros((N, N))
    for y in range(shore, N):
        up = int(np.clip(shore - 1 - (y - shore) / squash, 0, N - 1))
        out[y] = np.roll(lum[up], (y // 2) % 2)
    return whole(np.clip(dark + out / 24.0 * np.where(YY % 2 == 0, 1.0, 0.55) - 0.03 * (YY - shore), 0, 8), 2)


def clear_bed(T, top, stones, far=3.0, near=5.0):
    """Very clear water from the row `top` to our feet: deep blue far off, thinner toward us, and pale stones on the bed seen through it: hand-laid (column, row, half width, step), unlike sizes, each with a lit upper left and a blue foot."""
    s = np.interp(YY, [top, top + 8, N], [far + 2.5, far, near])
    T.put(YY >= top, 'nt_clear', whole(s + 0.5 * (vn(XX / 5.0, YY, 1.0, 3) > 0.7), 2))
    for k, (x, y, a, step) in enumerate(stones):
        u, v = (XX - x) / a, (YY - y) / (0.5 * a)
        d = u * u + v * v + 0.5 * (vn(XX, YY, 1.8, k) - 0.5)
        T.put((d < 1.3) & (YY > y), 'nt_clear', 3.0)
        T.put(d < 1, 'nt_clear', np.where(u + v < -0.3, step + 0.9, np.where(u + v < 0.7, step, step - 1.2)))


def whitecaps(T, spots, ramp='nt_inland'):
    """Whitecaps by hand: (column, row, length): a short broken crest with a blue shadow under it."""
    for x, y, long in spots:
        for c in range(long):
            T.dot(x + c, y - (0 < c < long - 1 and long > 3), ramp, 9.0 if c < long - 1 else 7.4)
            T.dot(x + c + 1, y + 1, ramp, 3.0)


def shale(T, on, beds, dip=0.12, light=0.0):
    """Striped burnt shale on the mask `on`: beds as (first row at the column 0, ramp, step) counted down the cliff, all dipping one way, their edges a little ragged, deep gullies left in shade."""
    at = YY - dip * XX + 1.4 * (vn(XX, YY, 3.0, 5) - 0.5)
    gully = vn(XX + 0.25 * YY, YY / 7.0, 3.2, 8)
    for row, ramp, step in beds:
        T.put(on & (at >= row), ramp, whole(step + 1.2 * (gully > 0.62) - 1.9 * (gully < 0.32) + light, 2))


def pingo(T, x, foot, half, tall, light=0.0, crack=True):
    """A pingo: a smooth steep-sided hill of turf alone on flat tundra, one side in the sun; its top has cracked and sunk a little, so it ends in two unlike low lips with a shaded dip between them."""
    u = (XX - x) / half
    top = foot - tall * np.clip(1 - np.abs(u) ** 1.7, 0, 1) ** 0.9
    if crack:
        top = top + 0.10 * tall * np.exp(-((u - 0.06) / 0.16) ** 2)
    on = (np.abs(u) < 1) & (YY >= np.floor(top + 0.5)) & (YY <= foot)
    n = vn(XX + 0.6 * YY * np.sign(u), YY, 2.6, 4)
    T.put(on, 'nt_rust', whole(np.where(u + 0.25 * (n - 0.5) < 0.05, 5.6, 2.8) + 0.8 * (n > 0.66) - 0.8 * (n < 0.28) + light, 1))
    T.put(on & (n > 0.6) & (YY > foot - 0.45 * tall), 'nt_crimson', np.where(u < 0, 4.6, 2.8) + light)
    if crack:
        T.put(on & (np.abs(u - 0.06) < 0.14) & (YY - top < 2), 'nt_rust', 3.2 + light)
    return on


def house(T, x, foot, wide, tall, side=4, ramp='nt_red_paint', lit=(), light=0.0, stilts=2):
    """A painted northern house on short piles: a long front, a shaded end wall on the right, a low dark roof that juts a pixel, one window and a door to one side. light=-3 at dusk; lit: the windows that glow, 'window' or 'door'."""
    base = foot - stilts
    top = base - tall + 1
    for a, b, step in ((x, x + wide, 5.6), (x + wide, x + wide + side, 3.2)):
        T.put((XX >= a) & (XX < b) & (YY >= top) & (YY <= base), ramp, whole(step - 0.6 * (YY % 2 == 0) + light, 2))
    T.put((XX >= x - 1) & (XX <= x + wide + side) & (YY == top - 1), 'nt_iron', 4.4 + 0.5 * light)
    T.put((XX >= x) & (XX < x + wide + side) & (YY == top - 2), 'nt_iron', 5.6 + 0.6 * light)
    T.put((XX >= x) & (XX < x + wide + side) & (YY > base) & (YY <= foot) & ((XX - x) % 4 == 0), 'nt_board', 4.0 + 0.6 * light)
    for name, c, r, w, h in (('window', 2, 2, 3, 2), ('door', wide - 3, tall - 5, 2, 5)):
        T.put((XX >= x + c) & (XX < x + c + w) & (YY >= top + r) & (YY < top + r + h), 'nt_lamp' if name in lit else 'nt_iron', 8.2 if name in lit else 3.0)


def pipes(T, x0, x1, row, light=0.0):
    """The raised, boxed pipes between the houses: a level steel box two rows deep, lit on top, on short legs of unlike spacing that end under it."""
    T.put((XX >= x0) & (XX <= x1) & (YY == row), 'nt_pipe', 6.8 + light)
    T.put((XX >= x0) & (XX <= x1) & (YY == row + 1), 'nt_pipe', 4.4 + light)
    at = x0 + 2
    while at < x1:
        for r in range(2, 5):
            T.dot(at, row + r, 'nt_board', 2.6 + 0.6 * light)
        at += 7 + (at * 3) % 4


def cotton(T, heads, light=0.0):
    """Cotton grass far enough off to be small: (column, foot row, height, size 2 or 3): a thin bent stem and a ragged silk tuft that droops to the right, cream on its sunny side."""
    for x, y, tall, size in heads:
        for j in range(tall):
            T.dot(x + (j > tall * 0.6), y - j, 'nt_sedge', 3.4 + light)
        T.sprite(['.WW.', 'WWww', '..w.'] if size == 3 else ['Ww', '.w'], x, y - tall + 1, dict(W=('nt_cotton', 8.4), w=('nt_cotton', 4.6)), light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0), (7, 0.75), (11, 2.75), (16, 5.5)],
        hills=(((0, 9), (8, 6), (16, 4.4), (24, 6), (31, 10), (44, 13), (63, 14), (63, 20), (0, 20)), ((0, 13), (12, 11), (24, 12), (32, 14), (44, 14.4), (52, 10), (63, 8), (63, 20), (0, 20))),
        # the cliff behind the lip, the wall on the left, the wall on the right
        back=((6, 17), (16, 15), (27, 15.4), (36, 17), (44, 16), (54, 14), (64, 11), (64, 30), (6, 30)),
        rim=((10, 12, 17), (14, 11, 15), (17, 13, 15), (20, 11, 15), (24, 12, 15), (27, 13, 15), (30, 14, 16), (47, 12, 16), (50, 11, 15), (53, 8, 14), (57, 7, 13), (60, 9, 12), (63, 4, 11)),
        left=((-2, 8), (3, 9), (5, 13), (6, 20), (8, 26), (10, 31), (12, 36), (15, 42), (18, 49), (-2, 49)),
        right=((50, 15), (55, 13), (64, 11), (64, 48), (47, 48), (49, 40), (50, 30), (49, 22)),
        right_faces=((((50, 15), (55, 13), (59, 24), (57, 36), (58, 48), (47, 48), (49, 40), (50, 30), (49, 22)), 5.8), (((59, 11), (64, 11), (64, 48), (61, 48), (62, 30)), 4.6)),
        broad=((17, 7, 29), (19, 7, 30), (23, 9, 31), (25, 9, 31), (27, 11, 32), (33, 13, 32), (35, 14, 33), (42, 17, 34), (48, 19, 35)), breaks=((22, 13, 18, -1.0), (23, 12, 17, 1.0), (28, 20, 27, -1.4), (29, 19, 26, 1.2), (35, 15, 20, -1.2), (36, 15, 21, 1.0), (40, 25, 31, -1.2), (41, 24, 30, 1.0)),
        narrow=((22, 43, 48), (24, 43, 49), (30, 44, 50), (38, 46, 51), (47, 46, 53)), narrow_breaks=((29, 44, 47, -1.6), (30, 44, 48, 0.8)),
        tower=((36, 3), (36.6, 4), (37.6, 8), (39.6, 12), (41.4, 16), (42.6, 21), (43.6, 27), (45, 33), (46.4, 40), (48, 48), (28, 48), (29, 38), (30, 31), (30.6, 25), (31.6, 19), (32.8, 14), (34, 10), (35.2, 7)),
        tower_lit=((((36, 3), (36.6, 4), (36.6, 8), (36.4, 11), (38.2, 17), (36.8, 26), (38.4, 34), (37, 48), (28, 48), (29, 38), (30, 31), (30.6, 25), (31.6, 19), (32.8, 14), (34, 10), (35.2, 7)), 5.4), (((36, 3), (36.6, 4), (36.6, 8), (36.4, 11), (37.4, 15), (35.4, 24), (33.6, 20), (34, 12), (35.4, 6)), 6.4), (((34, 23), (35, 25), (35, 30), (34, 39), (32, 42), (33, 31)), 4.0), (((39.6, 13), (41.4, 16), (42, 20), (40.4, 25)), 3.2)),
        tower_beds=(8, 17, 21, 25, 30, 34, 39, 43), tower_trees=((43, 18, 21), (44, 25, 28), (32, 17, 20), (41, 10, 13)),
        shade=((4, 16), (13, 16), (17, 30), (24, 49), (4, 49)),
        banks=((23, 45, 13, 7, 0.85), (36, 46, 12, 6, 0.8), (49, 45, 9, 7, 0.8), (30, 39, 10, 6, 0.5), (43, 41, 8, 5, 0.35)),
        puffs=((1, 19, 28, 42, 52, 24, 8, 16, 0.8), (6, 19, 36, 43, 60, 20, 8, 16, 0.8), (12, 19, 32, 42, 57, 17, 8, 16, 0.7)),
        bow=(53, 60, 21, 102, 152, 0.42),
        river=46, dim=0.0, rows=((46, 6.0), (48, 4.6), (52, 3.8), (57, 3.0), (63, 2.2)),
        glints=((48, 14, 20, 7.4), (49, 25, 33, 7.0), (50, 17, 21, 6.6), (51, 29, 36, 7.0), (52, 12, 17, 6.4), (53, 22, 28, 6.6), (55, 15, 22, 6.4), (57, 10, 14, 5.8), (58, 19, 25, 6.2), (60, 13, 17, 5.6), (62, 20, 26, 5.8)),
        bar=((14, 66), (20, 61), (27, 56.4), (36, 54), (47, 53.4), (64, 53)),
        right_birches=((((57, 26), (57, 54)), 1, 54, ()), (((62, 22), (62, 55)), 2, 55, ((30, 1), (45, 1)))),
        right_moss=((57, 54, 8, 8),), right_spruces=((52, 34, 54, 3), (60, 18, 54, 4)),
        right_leaves=((58, 27, 4, 4), (55, 32, 3.6, 3), (61, 33, 4, 4), (63, 24, 3.6, 5), (57, 38, 3.4, 2.6), (62, 41, 3, 3)),
        right_shrubs=((60, 54, 4, 4),),
        left_birches=((((3, 14), (3, 60)), 3, 61, ((24, 2), (30, 1), (36, 2), (42, 1), (47, 2), (53, 1))), (((9, 26), (9, 60)), 2, 61, ((33, 1), (40, 2), (48, 1), (55, 1)))),
        left_spruces=((-1, 4, 60, 5), (12, 22, 60, 3)),
        left_leaves=((2, 10, 5, 3.4), (6, 15, 4.4, 3), (0, 17, 4, 3), (4, 21, 4, 2.6), (9, 25, 3, 2.2), (1, 27, 3.4, 2.4), (7, 31, 3, 2), (10, 36, 2.6, 1.8), (2, 36, 3, 1.8)),
        bank=((0, 55), (6, 56), (11, 58), (16, 61), (20, 65)), left_shrubs=((2, 60, 4, 4), (9, 62, 4, 3), (15, 64, 4, 2.6)),
        tents=((42, 56, 'nt_canvas'), (53, 57, 'nt_blue_cloth')), canoe=(45, 63), fire=(37, 60), smoke=13,
        sitter=(32, 60), walk=(42, 51, 58),
        leaves=((3, 10, 22, 3, 0.5, 15), (9, 8, 30, 3, 0.3, 16), (15, 12, 14, 3, 0.9, 13)),
        birds=((15, -2, 9, 2, 17), (15, -11, 12, 2, 17)),
    ),
    False: dict(
        sky=[(0, 0.25), (4, 1.5), (24, 1.5), (29, 2.25)],
        hills=(((0, 14), (5, 12), (10, 13), (14, 17), (17, 25), (46, 25.6), (54, 23), (58, 18), (63, 15), (63, 32), (0, 32)), ((0, 18), (8, 20), (14, 23), (18, 25), (46, 25), (54, 22), (58, 17), (63, 14), (63, 32), (0, 32))),
        back=((6, 29), (16, 27), (27, 27), (46, 27.4), (54, 26), (64, 22), (64, 40), (6, 40)),
        rim=((19, 25, 26), (24, 25, 26), (31, 25, 26), (37, 25, 26), (57, 13, 20), (54, 19, 23)),
        left=((-2, 20), (3, 21), (5, 26), (8, 32), (10, 36), (12, 40), (15, 45), (20, 53), (-2, 53)),
        right=((58, 25), (64, 21), (64, 52), (58, 52)), right_faces=((((58, 25), (64, 21), (64, 52), (58, 52)), 5.4),),
        broad=((28, 8, 41), (30, 8, 41), (33, 10, 42), (36, 11, 42), (41, 14, 42), (46, 17, 43), (52, 21, 44)), breaks=((32, 14, 20, -1.0), (33, 13, 19, 1.0), (36, 26, 35, -1.4), (37, 25, 34, 1.2), (41, 17, 23, -1.2), (42, 17, 24, 1.0), (45, 32, 39, -1.2), (46, 31, 38, 1.0)),
        narrow=((31, 55, 60), (35, 55, 60), (41, 57, 61), (51, 57, 63)), narrow_breaks=((36, 56, 58, -1.6), (37, 56, 59, 0.8)),
        tower=((50.4, 15), (51.4, 15.6), (52.6, 19), (54, 23), (55, 28), (56, 33), (57, 39), (58, 45), (59, 52), (38.6, 52), (39.6, 46), (41, 40), (42.6, 34), (44.2, 30), (46, 26), (47.4, 23), (48.8, 19.6), (50, 16.4)),
        tower_lit=((((50.4, 15), (51.2, 15.6), (50.8, 22), (52.4, 28), (50.6, 36), (52, 43), (50, 52), (38.6, 52), (39.6, 46), (41, 40), (42.6, 34), (44.2, 30), (46, 26), (47.4, 23), (48.8, 19.6), (50, 16.4)), 5.4), (((50.4, 15), (51.2, 15.6), (50.8, 22), (51.4, 25), (48.6, 34), (47, 31), (48.6, 24), (50, 16.4)), 6.4), (((46, 34), (47.4, 36), (47, 41), (46, 47), (43.6, 49), (45, 40)), 4.0), (((54, 24), (55, 28), (56, 33), (54, 36)), 3.2)),
        tower_beds=(20, 25, 30, 34, 38, 42, 46), tower_trees=((55, 27, 30), (53, 20, 23), (44, 26, 29)),
        shade=((4, 27), (14, 27), (18, 38), (26, 53), (4, 53)),
        banks=((26, 49, 14, 7, 0.85), (44, 50, 13, 5.6, 0.8), (58, 49, 8, 6, 0.75), (36, 44, 10, 5, 0.45)),
        puffs=((1, 19, 34, 47, 54, 37, 7, 12, 0.8), (6, 19, 44, 48, 61, 32, 7, 13, 0.8), (12, 19, 38, 47, 60, 30, 7, 13, 0.7)),
        bow=(64, 64, 21, 104, 152, 0.42),
        river=50, dim=-2.2, rows=((50, 5.4), (52, 4.2), (55, 3.4), (59, 2.6), (63, 2.0)),
        glints=((52, 18, 24, 7.4), (53, 29, 37, 7.0), (54, 21, 25, 6.6), (55, 31, 37, 7.0), (56, 15, 20, 6.4), (57, 24, 29, 6.6), (59, 16, 22, 6.0), (61, 19, 23, 5.8)),
        bar=((14, 68), (20, 62.4), (27, 58), (36, 56), (47, 55.2), (64, 55)),
        right_birches=((((63, 8), (63, 56)), 2, 56, ((14, 1), (21, 2), (27, 1), (35, 2), (42, 1), (49, 1))),),
        right_spruces=((65, 4, 55, 5),), right_moss=((64, 56, 6, 6),),
        right_leaves=((62, 5, 4, 4), (58, 10, 3, 2.4), (63, 14, 4, 3.4), (60, 20, 2.6, 2), (64, 26, 3, 3), (62, 34, 2.4, 2)),
        right_shrubs=((61, 56, 4, 4),),
        left_birches=((((3, 6), (3, 62)), 3, 63, ((15, 2), (21, 1), (28, 2), (34, 1), (40, 2), (46, 1), (53, 2))), (((9, 18), (9, 62)), 2, 63, ((25, 1), (33, 2), (41, 1), (50, 1)))),
        left_spruces=((-1, 0, 62, 5), (12, 13, 62, 4)),
        left_leaves=((2, 4, 5, 3.4), (7, 9, 4, 3), (0, 11, 4, 3), (4, 16, 4, 2.6), (10, 18, 3, 2.2), (1, 23, 3.4, 2.4), (7, 25, 3, 2), (11, 30, 2.6, 1.8), (2, 33, 3, 1.8), (7, 37, 2.4, 1.6)),
        bank=((0, 57), (6, 58), (11, 60), (16, 63), (19, 66)), left_shrubs=((2, 62, 4, 4), (9, 64, 4, 3)),
        tents=((41, 58, 'nt_canvas'), (52, 59, 'nt_blue_cloth')), canoe=(44, 63), fire=(36, 61), smoke=12,
        sitter=(31, 61), walk=(41, 50, 59),
        leaves=((3, 8, 32, 3, 0.4, 16), (9, 8, 38, 3, 0.2, 16), (15, 12, 31, 3, 0.7, 13)),
        birds=(),
    ),
}


def shade_of(P):
    """The steps that the left wall's shadow takes from the broad arm, with a soft edge, and the blue shade beside the tower's foot."""
    s = np.zeros((N, N))
    for k, out in enumerate((0, 1.5)):
        s = s + 1.4 * poly([(x + (out if i in (1, 2, 3) else 0), y) for i, (x, y) in enumerate(P['shade'])])
    return s


def land(T, P, p):
    """Everything behind the spray."""
    sky(T, P['sky'])
    T.put(poly(P['hills'][0]), 'nt_mist', whole(1.0 + 0.6 * (vn(XX, YY, 4.0, 2) > 0.6), 2))
    T.put(poly(P['hills'][1]), 'nt_spruce', whole(2.6 + 0.9 * (vn(XX, YY * 1.4, 2.2, 3) > 0.62), 2))
    rock(T, P['back'], (), beds=(17, 20, 24), dark=5.0, seed=8)
    rim(T, P['rim'])
    rock(T, P['right'], P['right_faces'], beds=(13, 18, 22, 28, 33, 39, 44), dip=-0.10, dark=3.0, seed=12)
    lake(T, P)
    arm(T, P['narrow'], p, seed=9, shade=1.0 * (XX < P['narrow'][0][1] + 2), ledge=P['narrow_breaks'], light=P['dim'])
    arm(T, P['broad'], p, seed=4, shade=shade_of(P), ledge=P['breaks'], light=P['dim'])
    rock(T, P['left'], (), beds=(12, 17, 23, 28, 35, 41), dip=0.12, dark=2.4, seed=5)
    rock(T, P['tower'], P['tower_lit'], beds=P['tower_beds'], dip=0.06, dark=2.0, seed=7)
    rim(T, P['tower_trees'], light=0.8)


def lake(T, P):
    """The river below the fall: cold blue-green, paler far off, its bands broken into long pieces."""
    rows = P['rows']
    s = np.interp(YY + 1.4 * (vn(XX / 6.0, YY * 1.3, 1.0, 4) - 0.5), *zip(*rows))
    n = vn(XX / 6.0, YY * 1.1, 1.0, 5)
    T.put(YY >= P['river'], 'nt_river', whole(s + 0.6 * (n > 0.74) - 0.6 * (n < 0.22), 2))

# the walker's part, pose by pose: (first pose, share of the way from the tent to the fire)
def walk_at(p):
    return float(np.interp(p, [0, 5, 12, 19, 26, 32], [0, 0, 1, 1, 0, 0]))


def near(T, P, p):
    """The near bank, the river's light and the camp, in front of the spray."""
    dashes(T, [(y, a, b, s + 1.0 * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(a), float(y), 5))))) for y, a, b, s in P['glints']], ('nt_river',))
    for s in P['right_spruces']:
        spruce(T, *s)
    shrubs(T, P['right_moss'], 'nt_moss', -2.0)
    for b in P['right_birches']:
        birch(T, *b)
    leaves(T, P['right_leaves'], light=-0.6)
    bar(T, P['bar'])
    shrubs(T, P['right_shrubs'])
    for tent_ in P['tents']:
        tent(T, *tent_)
    canoe(T, *P['canoe'])
    x, y = P['fire']
    T.dot(x, y, 'nt_flame', 5.0 + 1.2 * (p // 2 % 4 == 1))
    T.dot(x + 1, y, 'nt_flame', 7.6 - 1.0 * (p // 2 % 4 == 2))
    T.dot(x - 1, y, 'nt_gravel', 2.0)
    T.dot(x + 2, y, 'nt_gravel', 2.0)
    T.sprite(CAMPERS['sit'], *P['sitter'], WHO[2])
    a, b, foot = P['walk']
    u = walk_at(p)
    T.sprite(CAMPERS['stand' if u in (0, 1) or int(round((b - a) * u)) % 2 else 'step'], round(b + (a - b) * u), foot, WHO[0], flip=p > 15)
    for s in P['left_spruces']:
        spruce(T, *s, light=-0.6, seed=4)
    for b in P['left_birches']:
        birch(T, *b)
    leaves(T, P['left_leaves'], seed=30, light=-0.4)
    top = np.interp(XX, *zip(*P['bank']))
    T.put((YY >= top + 0.8 * (vn(XX, 0 * XX, 1.6, 4) - 0.5)) & (XX <= P['bank'][-1][0]), 'nt_moss', whole(2.6 + 2.0 * (vn(XX, YY * 1.4, 2.0, 9) > 0.58) + 1.6 * (YY - top < 1), 1))
    shrubs(T, P['left_shrubs'])

_STILL = {}


def scene(art, p=0):
    """One pose as a picture."""
    P = PLAN[art]
    T = Tones()
    land(T, P, p)
    birds(T, P['birds'], p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    still, go, tone = spray_at(P, p)
    if not art:
        still, go = (a * ((YY >= 29) | (XX >= 56) | (XX <= 8)) for a in (still, go))
    both = 1 - (1 - still) * (1 - go)
    im = bow(veil(im, both, tone), both, P['bow'])
    F = Tones()
    F.put(YY < 0, 'nt_river', 0)
    W = Tones()          # the near bank is painted over a copy of the far one, so that the light on the river falls on water only
    W.step, W.name, W.names = T.step.copy(), T.name.copy(), list(T.names)
    near(W, P, p)
    new = (W.step != T.step) | (W.name != np.array(T.name))
    over = np.zeros((N, N, 3))
    W.lay(over)
    im[new] = over[new]
    tree = new & (YY < P['river'] + 8) & (XX > 48)
    im = veil(im, 0.55 * go * tree, tone)
    im = smoke(im, P['fire'][0], P['fire'][1] - 1, p, P['smoke'])
    G = Tones()
    flying_leaves(G, P['leaves'], p)
    G.lay(im)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'nahanni')

if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('nt_')}
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
