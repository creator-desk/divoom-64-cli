"""paris-arcade: a grandfather and a child outside a toy-shop window in a glass-roofed Paris arcade on a wet evening, a little train running round inside; France, on a 64x64 LED panel.

The picture. The eye is inside the shop window, low behind the toys, and looks out past the train and through the pane down the length of the passage. A child in a fuchsia raincoat stands with both hands on the glass, a silver-haired man in a moss-green coat beside. Behind them the shops of the right side run off in dark wood with their lamps on, globes on brackets, a floor
of dark and pale squares, one passer-by with a dripping yellow umbrella, the shut blue shops of the left side, and a door into the evening at the far end. Over it all the pitched glass roof, blue, rain running down its panes. On the board: a straw-coloured bear seen from behind, a castle of blocks, and rails that go round behind both. The man's turquoise umbrella leans
wet against the pane.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; the train goes round twice). Both heads turn with the train: to the right, behind the castle, wait, and back along the far rails. The child looks up and tugs at the sleeve: shouldn't we go? The man never takes his eyes off the engine and puts one finger up: once more. But the raised finger has bared the watch on
his wrist. He sees it, straightens, taps the glass of it: we must go, now. The child puts one finger up: once more. He looks down, the engine comes by, and he is bent at the pane again.

How the loop closes. Each asks the other for once more, so each lap begins the next one. The train makes exactly two rounds, the drops on the roof run down once, those of the umbrella fall twice, and both people end in the pose they began in, in view the whole time.

Time. The train moves about 7 columns a pose, vanishes behind the castle and behind the bear for one or two poses, and the heads are at the other side before it. The man straightens and bends in three steps, so that no more than a twentieth of the panel jumps in brightness in one step.

The face. The vanishing point lies twelve rows lower than in the art and the roof is wider and flatter, so that rows 0-27 at columns 9-55 hold nothing but still blue glass in tones a fraction of a step apart: ribs and drops keep to the edges. The light text pair stands on it. Both versions share the people, the toys and the tale.

Facts, from written sources (Wikipedia on the covered passages of Paris and on the Passage Jouffroy, the city guide Sortir a Paris on the Grand Cerf). About twenty-five covered passages are left; most were built in the first half of the 19th century, with glass roofs, small shops on the ground floor, dwellings above and lamps early on. The Grand Cerf is about 117 m long,
3 m wide and 12 m high. The Jouffroy is 140 m by 4 m, has a floor of white, grey and black squares and turns at a right angle, so that a shop at the turn looks down its length.

Sizes. The man's head is 13 rows, the child's 12, the man upright 35 rows from the crown to the board in the art; he stands about 1 m behind the pane. The passer-by is 14 rows, in the art only: on the face the bear would hide all but the head. In the art the passage is 5.3 m wide with eaves 3.8 m and a ridge 5.7 m above the floor at the eye's scale of 46 px at 1 m; on the face 7.4, 2.9 and 4.9 m.

Where it departs from them. A real passage is narrower and higher, with one or two floors above the shops; here the roof sits right over the shops, so that the glass can be seen at all. Seeing down the length of a passage from a window needs a shop at a bend or an end. Nothing written was found about a toy shop there, and no passage in particular is meant. The engine, the wagons, the bear and the blocks are plain
toys of no maker, in the colours of no railway.

Set here: `rays` and `passage` (a glass-roofed passage by ray for each pixel), `train` with `look_at` and `follow` (heads that go with a thing that moves), `head`, `walker`, `rain`, `castle`; ramps fr_fuchsia, fr_moss, fr_silver, fr_showboard.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'paris-arcade'
FRAMES, SPEED = 48, 200
META = {"title": "The Arcade", "category": "creative",
        "description": "Rain on the glass roof of a Paris arcade, seen from inside a toy-shop window: a little train runs round, and two people who really must go stay for once more. "
                       "#paris #toytrain #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'fr_fuchsia': pk.make_ramp(['#2E1038', '#6C1C5C', '#B02C7C', '#DC5C9C', '#F4A0C0', '#FFE2EA']),
    'fr_moss': pk.make_ramp(['#14202A', '#2C4032', '#4C643C', '#7A8C50', '#B0B87C', '#E6E4BC']),
    'fr_silver': pk.make_ramp(['#3A4258', '#6A748A', '#98A2B2', '#C2C8CE', '#E2E4E2', '#FCFAF4']),
    'fr_showboard': pk.make_ramp(['#301A30', '#6A3A3A', '#A4683E', '#D09852', '#EEC888', '#FFF0CC']),
    'fr_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'fr_lagoon': pk.make_ramp(['#1E274A', '#33446C', '#536288', '#8A7698', '#CE8E9C', '#F8C6B2']),
    'fr_flamingo': pk.make_ramp(['#1C1426', '#8A2C4C', '#DA5868', '#F08E90', '#F9C2B6', '#FFEEE0']),
    'fr_whitehorse': pk.make_ramp(['#3A3654', '#6C6484', '#A094AA', '#CCBCC4', '#EADAD4', '#FFF4E8']),
    'fr_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'fr_mist': pk.make_ramp(['#7688A0', '#98A8B6', '#BCC4C4', '#DCD8C6', '#F2E6C6', '#FFF6DE']),
    'fr_stormsea': pk.make_ramp(['#0E1E2C', '#1E3844', '#365A62', '#5E8486', '#9AB4B0', '#DCE6DC']),
    'fr_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'fr_mediterranean': pk.make_ramp(['#0A1E4C', '#123A78', '#1E5CA2', '#3E8CBE', '#86BED2', '#E6F0E2']),
    'fr_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'fr_granite': pk.make_ramp(['#26283A', '#444658', '#6A6A76', '#949090', '#C0B6A8', '#EEE0C8']),
    'fr_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'fr_wetstone': pk.make_ramp(['#1E2432', '#363E4C', '#535C68', '#7A828A', '#AAB0B0', '#E0E0D6']),
    'fr_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'fr_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'fr_pastelwall': pk.make_ramp(['#5A3444', '#925052', '#C67A62', '#E6A47E', '#F6CCA8', '#FEECD4']),
    'fr_stallgreen': pk.make_ramp(['#08201E', '#123A32', '#1E5846', '#3C7E62', '#7AAC8C', '#C8DEC4']),
    'fr_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'fr_crepe': pk.make_ramp(['#5A2C1C', '#96562A', '#CA8C44', '#E8BA6C', '#F8DCA0', '#FFF4D4']),
    'fr_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'fr_mimosa': pk.make_ramp(['#5A4A1C', '#967618', '#CEA41C', '#F2CC30', '#FCE468', '#FFF8BC']),
    'fr_mimosaleaf': pk.make_ramp(['#16302C', '#2C4E42', '#4C705A', '#76967A', '#A8BEA0', '#DCE4CC']),
    'fr_lemon': pk.make_ramp(['#4E5A14', '#8A8A16', '#C6B41C', '#F0D630', '#FCEC72', '#FFFAC8']),
    'fr_lemonleaf': pk.make_ramp(['#0A2420', '#16402C', '#2A603A', '#4E8648', '#8CB06C', '#D2DCA8']),
    'fr_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'fr_frostgrass': pk.make_ramp(['#2E4450', '#4E6A6C', '#7A9288', '#A8B8A8', '#D2D8C4', '#F8F2DA']),
    'fr_volcanograss': pk.make_ramp(['#1E3030', '#36503A', '#587446', '#829858', '#B2BC80', '#E4E2B8']),
    'fr_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'fr_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
    'fr_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    # ==== from Illinois (il_*), unchanged but for the name (its il_slate, a snow cloud, is fr_slatecloud here)
    'fr_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'fr_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'fr_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'fr_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'fr_limestone': pk.make_ramp(['#3A3A4C', '#625F66', '#908A84', '#BAB0A0', '#DED4BE', '#F8F0DC']),
    'fr_marble': pk.make_ramp(['#5A6078', '#888C9C', '#B2B2B6', '#D4D0CA', '#ECE6DA', '#FCF8EC']),
    'fr_glasshouse': pk.make_ramp(['#2C4450', '#4F6E74', '#7E9C98', '#AEC4B8', '#D8E2D0', '#F6F6E4']),
    # ---- skies
    'fr_slatecloud': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'fr_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'fr_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'fr_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'fr_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'fr_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'fr_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    # ---- water
    'fr_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'fr_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'fr_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'fr_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'fr_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    # ---- snow
    'fr_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'fr_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'fr_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'fr_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    # ---- land
    'fr_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'fr_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'fr_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'fr_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'fr_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    # ---- made things
    'fr_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'fr_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'fr_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'fr_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'fr_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'fr_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'fr_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'fr_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'fr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'fr_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'fr_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'fr_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'fr_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'fr_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'fr_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'fr_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'fr_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'fr_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'fr_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'fr_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'fr_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'fr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'fr_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- food
    'fr_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'fr_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'fr_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    # ---- living things
    'fr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'fr_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'fr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'fr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'fr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'fr_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'fr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'fr_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'fr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'fr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'fr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'fr_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'fr_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'fr_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night', 'fr_bluehour',
        'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')   # quarter steps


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

# vx, vy: the vanishing point; f: pixels at 1 m; shift, wide, post, dim: where the row of shops begins, metres from shop to shop, the share of it that is pilaster, which shops burn low; a, b: metres to the left and the right wall; e: the eye above the floor; E: the eaves above the eye; R: the ridge above the eye;
# lamp: height above the eye and metres off the right wall; sill: the row where the board of the window begins; far, near: the rows of the rails;
# cy: the row the child's head begins on; up, h2, h1, low: the same for the grandfather, from standing to bent
PLAN = {
    True: dict(vx=10.5, vy=31.0, f=46.0, a=1.9, b=3.4, e=1.3, E=2.5, R=4.4, lamp=(1.42, 0.55, 2.9), shift=2.75, dim=0, post=0.2, wide=3.0, sill=50, far=53, near=62, cy=33, up=15, h2=21, h1=26, low=30),
    False: dict(vx=10.5, vy=43.0, f=46.0, a=2.6, b=4.8, e=1.3, E=1.55, R=3.6, lamp=(1.55, 0.35, 4.55), shift=1.3, dim=1, post=0.23, wide=6.0, sill=53, far=55, near=62, cy=38, up=28, h2=30, h1=33, low=35),
}
CX = 18                                                    # the column the child's head begins on
END = 26.0                                                 # metres to the far end


# ---- the passage

def rays(art):
    """For every pixel: what it sees (0 nothing, 1 left wall, 2 right wall, 3 floor, 4 roof, left slope, 5 roof, right slope, 6 far end), how far off, and where across and up."""
    P = PLAN[art]
    dx, dy = (XX + 0.5 - P['vx']) / P['f'], (P['vy'] - YY - 0.5) / P['f']
    c = (P['b'] - P['a']) / 2
    ml, mr = (P['R'] - P['E']) / (c + P['a']), (P['R'] - P['E']) / (P['b'] - c)
    best, what = np.full((N, N), END), np.full((N, N), 6)
    with np.errstate(divide='ignore', invalid='ignore'):
        for k, z in ((1, np.where(dx < 0, -P['a'] / dx, 1e9)), (2, np.where(dx > 0, P['b'] / dx, 1e9)), (3, np.where(dy < 0, -P['e'] / dy, 1e9)),
                     (4, (P['R'] - ml * c) / (dy - ml * dx)), (5, (P['R'] + mr * c) / (dy + mr * dx))):
            z = np.where((z > 0) & np.isfinite(z), z, 1e9)
            if k == 4:
                z = np.where(dx * z <= c, z, 1e9)
            if k == 5:
                z = np.where(dx * z > c, z, 1e9)
            near = z < best
            best, what = np.where(near, z, best), np.where(near, k, what)
    return what, best, dx * best, dy * best


def at(art, X, Y, z):
    P = PLAN[art]
    return P['vx'] + P['f'] * X / z, P['vy'] - P['f'] * Y / z


FLOOR = {True: (4, 6, 8, 11, 15), False: (4, 6, 9)}          # rows below the vanishing point where a new row of squares begins
TILE = 0.42                                                # the width of a square for each row below it
LAMPS = (1.0, 2.05, 3.4, 5.2)                              # how many times as far off as the first


def passage(T, art):
    P = PLAN[art]
    what, z, X, Y = rays(art)
    # the glass: the evening's blue, a step lighter toward the eaves and the far end
    for k in (4, 5):
        on = what == k
        v = 1.7 + 0.5 * (k == 4) + np.clip((z - 4) / 14, 0, 1) * 1.6 + 0.4 * (P['R'] - Y) / (P['R'] - P['E'])
        if not art:
            v = 1.8 + 0.4 * (k == 4) + np.clip((YY - 6) / 30, 0, 1) * 1.7
        T.put(on, 'fr_bluehour', whole(v, 4))
    # the ribs: lit from the lamps at their feet, lost in the wet glass farther up
    bay = 2.4 if art else 3.0
    for k in (4, 5):
        on = what == k
        low = 1 - (Y - P['E']) / (P['R'] - P['E'])         # 1 at the eaves, 0 at the ridge
        n = np.floor(z / bay)
        rib = on & edge(n) & (n < (6 if art else 4))
        calm = (XX >= 9) & (XX <= 55) & (YY < 28) if not art else np.zeros((N, N), bool)
        T.put(rib & ~calm, 'fr_steel', whole(1.4 + 2.6 * low * np.clip(1.4 - z / 22, 0.4, 1), 2))
    eave = (np.abs(Y - P['E']) < 0.16) & ((what == 1) | (what == 2))
    # the left side is shut and cool, the right side has its lamps on
    T.put(what == 1, 'fr_slate', whole(1.4 + 0.8 * ((z / 1.9) % 1 > 0.3) + np.clip(z / 26, 0, 1) * 1.6, 2))
    shop, part = np.floor((z + P['shift']) / P['wide']), ((z + P['shift']) / P['wide']) % 1
    top, foot = P['E'] * 0.56, -P['e'] * 0.5
    T.put(what == 2, 'fr_timber', whole(2.0 + np.clip(z / 22, 0, 1) * 1.0, 2))
    T.put((what == 2) & (part < P['post']), 'fr_timber', 3.2)                       # the pilasters between the shops
    T.put((what == 2) & (part >= P['post']) & (Y < foot), 'fr_timber', 2.6)         # the panels under the panes
    T.put((what == 2) & (part >= P['post']) & (Y >= top) & (Y < top + 0.32), 'fr_shutter_green', 3.2)          # a blank board over each shop
    lit = (what == 2) & (Y < top) & (Y > foot) & (part > P['post'] + 0.05) & (part < 0.92)
    T.put(lit, 'fr_window', whole(np.where(shop % 2 == P['dim'], 3.5, 4.8) + 0.8 * np.clip((Y - foot) / (top - foot), 0, 1) - 0.4 * (part < 0.3), 2))
    goods = lit & (Y < foot + (top - foot) * (0.20 + 0.42 * _hash(np.floor(part * 9), shop, 4))) & (part > P['post'] + 0.1) & (part < 0.88)
    T.put(goods, 'fr_window', whole(2.6 + 1.2 * _hash(np.floor(part * 9), shop, 6), 2))                   # what stands in the panes, without detail
    T.put(eave, 'fr_timber', 4.6)
    # the floor: large squares of pale and dark marble, not far apart in tone, wet from the day's shoes; the lamps lie in it as broken streaks
    fl = what == 3
    row = np.searchsorted(FLOOR[art], YY - P['vy'], side='right')               # rows of squares, chosen by hand so that every one keeps its full height
    mid = np.array([(p + q) / 2 for p, q in zip((0,) + FLOOR[art], FLOOR[art] + (60,))])[row]
    tile = (np.floor((XX + 0.5 - P['vx']) / (TILE * np.maximum(mid, 1)) + 0.25) + row) % 2
    on = fl & (row > 0)
    T.put(fl, 'fr_wetstone', 4.4)
    T.put(on, 'fr_wetstone', whole(3.8 - 0.25 * row, 2))
    T.put(on & (tile > 0), 'fr_marble', whole(1.4 - 0.1 * row, 2))
    for x0, y, x1 in ((12, 38, 14), (11, 42, 13), (12, 45, 14)) if art else ((13, 48, 14), (12, 51, 13)):          # the evening in the far door, broken in the wet stone
        T.put(fl & box(x0, y, x1, y), 'fr_wetstone', 6.0)
    # the far end: a pale wall with a round-headed door out into the evening
    T.put(what == 6, 'fr_honeystone', 5.4)
    T.put((what == 6) & (Y > P['E']), 'fr_bluehour', 5.0)
    top, foot = (28, 32) if art else (40, 44)
    T.put(box(10, top + 1, 13, foot) | box(11, top, 12, top), 'fr_bluehour', 3.4)
    for k, m in reversed(list(enumerate(LAMPS))):          # globes on brackets, the far ones first
        h, off, z0 = P['lamp']
        for side in (0, 1):
            if side == 0 and k == 0:
                continue
            x, y = at(art, (P['b'] - off) if side else (off - P['a']), h, z0 * m)
            r = (4.1, 2.3, 0.8, 0.8)[k]
            if r < 1:
                x, y = np.floor(x) + 0.5, np.floor(y) + 0.5
            elif r < 3:
                x, y = round(x), round(y)
            d = np.hypot(XX - x, YY - y)
            T.lift((d < r * 2.6) & ~((YY < 28) & (XX > 9) & (XX < 55) & (not art)), 1.0 * np.clip(1.6 - d / r / 1.7, 0, 1))
            if r > 3 and side:                             # the near one's brass cup and the arm that holds it
                T.put((np.abs(XX - x) <= 1.6) & (YY > y + r - 0.6) & (YY < y + r + 1.4), 'fr_copper', 4.6)
                T.put((np.abs(XX - x) <= 0.5) & (YY > y + r) & (YY < y + r + 4), 'fr_copper', 3.0)
                T.put((XX > x) & (XX < x + 7) & (YY > y + r + 2.6) & (YY < y + r + 3.7), 'fr_copper', 3.0)
            T.put(d <= r, 'fr_globelamp', whole(9.0 - 2.4 * np.clip((d / r) ** 2 * (0.5 + 0.5 * (YY - y) / r), 0, 1), 2))


def edge(n):
    """Where the bay changes from one pixel to the next one down."""
    out = np.zeros((N, N), bool)
    out[:-1] = n[:-1] != n[1:]
    return out


# ---- the train: its drawings look right; near and far ones
LOCO = ['.kk...rrrr',
        '.yy...wwww',
        '.bb.y.wkkw',
        'BBBByywkkw',
        'bbbbbbbbbb',
        'cbbbbbbbbb',
        'rkkrkkrkkr',
        '.kk.kk.kk.']
LOCO = [r[::-1] for r in LOCO]
CAR1 = ['.gg.yy.', '.ggyyyy', 'OOOOOOO', 'ooooooo', 'ooooooo', '.kk.kk.', '.kk.kk.']
CAR2 = ['..rrr..', '.rrrrr.', 'VVVVVVV', 'vvvvvvv', 'vvvvvvv', '.kk.kk.', '.kk.kk.']
SLOCO = ['.....y.', 'rrr..b.', 'wwb.yb.', 'BBBBBBB', 'bbbbbbc', '.kk.kk.']
SCAR1 = ['.gyy.', 'OOOOO', 'ooooo', '.k.k.']
SCAR2 = ['.rrr.', 'VVVVV', 'vvvvv', '.k.k.']
TINK = dict(k=('fr_shutter_black', 2.4), r=('fr_paint_red', 5.0), w=('fr_paint_cream', 6.6), y=('fr_mimosa', 4.8), b=('fr_paint_blue', 4.2), B=('fr_paint_blue', 5.4), c=('fr_copper', 5.0),
            g=('fr_paint_green', 5.0), O=('fr_cloth_rust', 6.6), o=('fr_cloth_rust', 5.4), V=('fr_cloth_plum', 6.0), v=('fr_cloth_plum', 4.8))
WEST, EAST, BEND, LAP = 4, 57, 7, 16                       # where the straights begin and end, the length of a bend, poses a lap
ROUND = 2 * (EAST - WEST) + 2 * BEND
START = 32                                                 # how far along the near straight the engine's front is at pose 0


def train(T, art, p, near):
    P = PLAN[art]
    s0 = START + p * ROUND / LAP
    for big, back in ((LOCO, 0), (CAR1, 11), (CAR2, 19)):
        s = (s0 - back) % ROUND
        if 4 < s < EAST - WEST + 6 + 10 and near:
            T.sprite(big, round(WEST + s) - len(big[0]) + 1, P['near'], TINK)
    t = s0 % ROUND - (EAST - WEST) - BEND
    for small, back in ((SLOCO, 0), (SCAR1, 8), (SCAR2, 14)):
        x = round(EAST - t + back)
        if not near and t > -8 and 7 < x + 6 < 62:
            T.sprite(small, x, P['far'], TINK, flip=True)


def look_at(p):
    """Where the engine is, as a watcher sees it: -2 far left to 2 far right."""
    s = (START + p * ROUND / LAP) % ROUND
    L = EAST - WEST
    x = WEST + s if s < L else EAST if s < L + BEND else EAST - (s - L - BEND) if s < 2 * L + BEND else WEST
    return x


BEAR = ['.ww...ww..',
        'wDww.wwDw.',
        '.wwwwwww..',
        'wwwwwwwwW.',
        'wwwwwwwwW.',
        'dwwwwwwwd.',
        '.dwwwwwd..',
        '..rrrrr...',
        '.wrrwwrw..',
        'wwwwwwwww.',
        'wdwwwwwdwW',
        'wdwwwwwdwW',
        'wdwwwwwdwW',
        '.dwwWwwdw.',
        '.wwwwwwww.',
        '.ddd..ddd.']


def board(T, art):
    P = PLAN[art]
    s = P['sill']
    T.put(YY >= s, 'fr_showboard', whole(np.interp(YY, [s, 63], [4.2, 5.6]) - 0.5 * ((YY - s) % 5 == 4), 2))
    T.put(YY == s, 'fr_copper', 5.6)                       # the brass foot of the pane
    for y in (P['far'], P['near']):
        T.put(YY == y + 1, 'fr_showboard', 1.6)
        T.put((YY == y + 1) & (XX % 3 == 0), 'fr_showboard', 3.0)


def castle(T, art):
    """A castle of building blocks: two towers of unlike height, a wall between them, a gate."""
    b = 63
    def block(x0, y0, x1, y1, name, v):
        on = box(x0, y0, x1, y1)
        T.put(on, name, v)
        T.put(on & (XX == x0), name, v + 1.0)
        T.put(on & (YY == y0), name, v + 0.8)
        T.put(on & (YY == y1), name, v - 1.0)
    block(51, b - 5, 55, b, 'fr_dough', 5.0)
    block(51, b - 11, 55, b - 6, 'fr_paint_red', 4.6)
    block(51, b - 16, 55, b - 12, 'fr_dough', 5.0)
    for k in range(4):
        T.put(box(50 + k, b - 17 - k, 56 - k, b - 17 - k), 'fr_paint_blue', 4.6 - 0.2 * k)
    block(56, b - 9, 59, b - 5, 'fr_paint_yellow', 4.6)
    block(56, b - 4, 57, b, 'fr_paint_green', 4.6)
    block(60, b - 6, 63, b, 'fr_dough', 5.0)
    block(60, b - 13, 63, b - 7, 'fr_paint_green', 4.6)
    block(60, b - 15, 60, b - 14, 'fr_dough', 5.6)
    block(63, b - 15, 63, b - 14, 'fr_dough', 5.6)
    T.put(box(58, b - 4, 59, b), 'fr_showboard', 0.8)


FURLED = ['..kk..',
          '.k..k.',
          '....k.',
          '....k.',
          '...tt.',
          '..tTt.',
          '..tTtd',
          '..tTtd',
          '.ttTtd',
          '.tTttd',
          '.tTttd',
          '.tTtd.',
          '.tTtd.',
          '.ttt..',
          '.ttd..',
          '..td..',
          '..tk..',
          '..k...',
          '..k...']
FALL = [(3, 0, 9), (1, 12, 7)]                             # its drops: column, the pose at which each lets go, rows to fall


WALKER = ['..hhh..',
          '..hhh..',
          '..sss..',
          '.ooooo.',
          'oooooOo',
          'oooooOo',
          'oooooOs',
          'oooooOu',
          'oooooOu',
          'oooooUu',
          '.tt.tUu',
          '.tt.tU.',
          '.tt.tt.',
          '.kk.kk.']


def walker(T):
    """Somebody farther down the passage, seen from behind, a shut umbrella in the hand and a puddle under its tip."""
    ink = dict(h=('fr_hair', 5.0), s=('fr_skin', 5.6), o=('fr_cloth_rust', 4.6), O=('fr_cloth_rust', 3.4), t=('fr_denim', 2.6), k=('fr_shutter_black', 1.4), u=('fr_mimosa', 5.6), U=('fr_mimosa', 4.0))
    T.put(box(3, 43, 10, 43) | box(5, 42, 9, 42), 'fr_wetstone', 7.6)
    T.sprite(WALKER, 1, 42, ink)



DROPS = [(3, 4, 3), (8, 19, 2), (14, 9, 4), (19, 27, 2), (23, 15, 3), (26, 1, 4), (35, 22, 2), (37, 11, 3), (42, 29, 2), (46, 6, 3), (57, 18, 3), (61, 3, 2)]


def rain(T, art, p):
    """Drops running down the panes of the roof, each its own length, once down the glass a loop; none behind the clock."""
    what = rays(art)[0]
    glass = ((what == 4) | (what == 5)) & T.isa('fr_bluehour')
    if not art:
        glass &= (XX < 9) | (XX > 55)
    for x, start, long in DROPS:
        y = (start + p) % BEATS
        lean = -1 if x < 16 else 1
        for k in range(long):
            yy = y - k
            if yy >= 0:
                T.lift(glass & box(x + lean * (yy // 3), yy, x + lean * (yy // 3), yy), 2.0 if k == 0 else 1.2)


def umbrella(T, art, p):
    """Shut, wet, leant on the pane from outside; its drops run down the glass."""
    y = PLAN[art]['sill'] + 3
    T.sprite(FURLED, 56, y, dict(k=('fr_copper', 3.0), t=('fr_cloth_teal', 4.4), T=('fr_cloth_teal', 6.0), d=('fr_cloth_teal', 2.8)))
    for dx, start, long in FALL:
        k = (p - start) % 16
        if k < long:
            T.dot(56 + dx + 2, y - 8 + k, 'fr_glass', 9.0)


def toys(T, art):
    castle(T, art)
    T.sprite(BEAR, 0, 63, dict(w=('fr_crepe', 5.8), W=('fr_crepe', 7.0), D=('fr_crepe', 3.6), d=('fr_crepe', 4.4), r=('fr_paint_red', 4.6)))


# ---- the two at the window. s skin, S its shade, l lit, n nose, m mouth, c cheek, e eye, h, H hair
CHILD = {
    0: ['...hhhhhh...',
        '..hhHHhhhh..',
        '.hhHhhhhhhh.',
        '.hhhhhhhhhh.',
        'hhhhhhhhhhhh',
        'hhsssssssshh',
        'hhsesssseshh',
        'hhsssnnssshh',
        'hhcssssssChh',
        'hh.ssmmss.hh',
        '.h..ssss..h.',
        '.....ss.....'],
    1: ['...hhhhhh...',
        '..hhHHhhhh..',
        '.hhHhhhhhhh.',
        '.hhhhhhhhhh.',
        'hhhhhhhhhhhh',
        'hhhssssssssh',
        'hhhssessseSh',
        'hhhssssnnssh',
        'hhhcssssssch',
        'hhh.sssmms.h',
        '.hh..ssss...',
        '.....ss.....'],
    2: ['...hhhhhh...',
        '..hHHhhhhh..',
        '.hHhhhhhhhh.',
        '.hhhhhhhhhh.',
        'hhhhhhhhhhh.',
        'hhhhhhsssss.',
        'hhhhhhsssel.',
        'hhhhhhsssssn',
        'hhhhhhcssss.',
        'hhhhhhSsssm.',
        '.hhhhhSsss..',
        '.....ss.....'],
    'up': ['............',
           '..hhhhh.....',
           '.hHHhhhhh...',
           'hHhhhhhhss..',
           'hhhhhhhssel.',
           'hhhhhhsssssn',
           'hhhhhhsssss.',
           'hhhhhhcsssm.',
           'hhhhhhsssss.',
           'hhhhhSSssss.',
           '.hhhhSSsss..',
           '.....sss....'],
}
MAN = {
    0: ['...hhhhhh...',
        '..hHHhhHhh..',
        '.hHhhhhhhhh.',
        '.hhsssssshh.',
        '.hssssssssh.',
        '.hssssssssh.',
        '.hsesssseSh.',
        'Ssssslnssss S'.replace(' ', ''),
        '.ssssnnssss.',
        '..sSssssSs..',
        '..ssSmmSss..',
        '...ssssss...',
        '....ssss....'],
    1: ['...hhhhhh...',
        '..hHHhhHhh..',
        '.hHhhhhhhhh.',
        '.hhhssssshh.',
        '.hhsssssssh.',
        '.hhsssssssh.',
        '.hhssesssel.',
        '.Ssssssnlss.',
        '.sssssssnns.',
        '..ssssssss..',
        '..ssssmmss..',
        '...ssssss...',
        '....ssss....'],
    2: ['...hhhhhh...',
        '..hHHhhHhh..',
        '.hHhhhhhhhh.',
        '.hhhhhhssss.',
        '.hhhhhsssss.',
        '.hhhhssssss.',
        '.hhhsSsssel.',
        '.hhhsSssssnn',
        '..hhssssssnn',
        '...sssssss..',
        '...ssssssm..',
        '....ssssss..',
        '....ssss....'],
}


def skin(v):
    return dict(s=('fr_skin', v), l=('fr_skin', v + 0.7), S=('fr_skin', v - 0.9), n=('fr_skin', v + 1.0), m=('fr_skin', v - 2.0), c=('fr_gullleg', 6.0), C=('fr_gullleg', 6.0), d=('fr_skin', v - 1.6), e=('fr_hair', 0.0))


INK = {'child': dict(skin(7.6), h=('fr_hair', 0.9), H=('fr_hair', 2.6)), 'man': dict(skin(6.0), h=('fr_silver', 6.4), H=('fr_silver', 8.4))}
CLOTH = {'child': 'fr_fuchsia', 'man': 'fr_moss'}


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def head(T, who, x, y, look, shut=False):
    rows = {'child': CHILD, 'man': MAN}[who][look if isinstance(look, str) else abs(look)]
    if shut:
        rows = [r.replace('e', 'd') for r in rows]
    T.sprite(rows, x, y + len(rows) - 1, INK[who], flip=not isinstance(look, str) and look < 0)


def cloth(T, who, on, v):
    T.put(on, CLOTH[who], v)
    T.lift(on & ~shifted(on, 0, 1), 0.8)
    T.lift(on & ~shifted(on, 0, -1) & ~shifted(on, 1, 0), -0.6)


PALM = ['.fff', '.fff', 'tfff', 'ttff', '.ss.']
FIST = ['.f..', '.f..', '.fff', 'ffff', '.fff']


def palm(T, who, x, y, flip=False):
    v = INK[who]['s'][1]
    T.sprite(PALM, x, y + 4, dict(f=('fr_skin', v + 0.9), t=('fr_skin', v + 0.2), s=('fr_skin', v - 0.2)), flip=flip)


def fist(T, who, x, y, flip=False):
    """A hand with one finger up; (x, y) its upper left."""
    v = INK[who]['s'][1]
    T.sprite(FIST, x, y + 4, dict(f=('fr_skin', v + 0.7)), flip=flip)


def child(T, art, p):
    P = PLAN[art]
    do, look = CHILD_AT[p]
    x, y = CX, P['cy']
    on = poly([(x + 3, y + 11), (x + 9, y + 11), (x + 13, y + 14), (x + 14, 64), (x - 2, 64), (x - 1, y + 14)])
    cloth(T, 'child', on, 4.8)
    T.put(box(x + 2, y + 11, x + 9, y + 11) & on, 'fr_fuchsia', 6.6)
    head(T, 'child', x, y, look)
    for k in (15, 19):
        T.dot(x + 6, y + k, 'fr_fuchsia', 8.4)
    left, right = True, do == 'pane'
    if left:
        cloth(T, 'child', thick((x, y + 16), (x - 3.5, y + 15), 1.6, 1.4), 5.4)
        palm(T, 'child', x - 6, y + 10, True)
    if right:
        cloth(T, 'child', thick((x + 12, y + 16), (x + 15, y + 15), 1.6, 1.4), 5.4)
        palm(T, 'child', x + 14, y + 10)
    elif do == 'one':
        cloth(T, 'child', thick((x + 12, y + 16), (x + 15, y + 11), 1.7, 1.5), 5.4)
        fist(T, 'child', x + 14, y + 4)
    elif do == 'tug':
        cloth(T, 'child', thick((x + 12, y + 15), (x + 17, y + 12), 1.7, 1.5), 5.4)
        T.put(box(x + 18, y + 10, x + 20, y + 12), 'fr_skin', INK['child']['s'][1] + 0.6)


WATCH = ['.......KKK....',
         '.......www....',
         'gggggcwwwkwhh.',
         'GGGGGcwkkwwhhh',
         'gggggcwwwwwhhh',
         'gggggcwwwwwoh.',
         '.......www....',
         '.......KKK....']


def man(T, art, p):
    P = PLAN[art]
    how, do, look = MAN_AT[p]
    y = P[how]
    x = {'up': 38, 'h2': 37, 'h1': 37, 'low': 36}[how]
    bend = {'up': 0, 'h2': 2, 'h1': 4, 'low': 5}[how]
    on = poly([(x + 3 - bend / 3, y + 12 - bend), (x + 9 + bend / 3, y + 12 - bend), (x + 15, y + 15 - bend * 0.8), (x + 16, 64), (x - 4, 64), (x - 3, y + 15 - bend * 0.8)])
    cloth(T, 'man', on, 4.4)
    for c, d in ((x - 1, 0), (x + 12, 0)):                 # the sleeves' inner edges, and the coat's opening
        T.put(box(c, y + 18, c, 63) & on, 'fr_moss', 3.4)
    T.put(box(x + 5, y + 14, x + 5, 63) & on, 'fr_moss', 3.0)
    for k in range(18, 40, 4):
        T.dot(x + 7, min(y + k, 63), 'fr_copper', 6.0)
    T.put(box(x + 2, y + 12, x + 9, y + 13), 'fr_wool', 7.0)
    T.put(box(x + 2, y + 13, x + 9, y + 13), 'fr_wool', 5.4)
    head(T, 'man', x, y, look, shut=do == 'watch')
    if do == 'finger':
        cloth(T, 'man', thick((x + 14, y + 17), (x + 16, y + 10), 2.0, 1.7), 5.0)
        T.put(box(x + 14, y + 7, x + 17, y + 8), 'fr_skin', 5.4)
        T.put(box(x + 14, y + 7, x + 17, y + 7), 'fr_shutter_black', 2.0)
        T.put(box(x + 15, y + 6, x + 16, y + 8), 'fr_paint_cream', 9.0)
        fist(T, 'man', x + 14, y + 1)
    elif do in ('watch', 'tap'):
        T.sprite(WATCH, x - 2, y + 23, dict(g=('fr_moss', 5.4), G=('fr_moss', 6.4), c=('fr_moss', 2.6), s=('fr_skin', 6.4), o=('fr_skin', 5.2), h=('fr_skin', 6.6), K=('fr_shutter_black', 2.0), w=('fr_paint_cream', 9.0), k=('fr_shutter_black', 1.0)))
        if do == 'tap':                                    # the other hand comes up from below, one finger on the glass of it
            cloth(T, 'man', thick((x + 14, y + 19), (x + 12, y + 26), 2.0, 1.8), 5.2)
            T.put(box(x + 9, y + 24, x + 11, y + 26), 'fr_skin', 7.0)
            T.put(box(x + 7, y + 22, x + 8, y + 23), 'fr_skin', 7.6)


# ---- the story, pose by pose: the hands and the look of each. A look of -2 to 2: left to right after the train; 'up': at the other's face
F = 'follow'
CHILD_AT = [('pane', F)] * 7 + [('tug', 'up')] * 3 + [('pane', 'up')] + [('pane', F)] * 9 + [('one', 'up')] * 4 + [('pane', 'up')] + [('pane', F)] * 7
MAN_AT = [('low', '', F)] * 9 + [('low', 'finger', F)] * 5 + [('low', 'finger', 2)] * 2 + [('h1', '', 0), ('h2', '', 0), ('up', 'watch', -1)] + [('up', 'tap', -2)] * 4 + [('up', '', -2), ('up', '', F),
          ('h2', '', F), ('h1', '', F)] + [('low', '', F)] * 5
assert len(CHILD_AT) == len(MAN_AT) == BEATS, (len(CHILD_AT), len(MAN_AT))


def follow(p, x):
    d = look_at(p) - x
    return int(np.sign(d) * (0 if abs(d) < 7 else 1 if abs(d) < 17 else 2))


CHILD_AT = [(a, follow(p, CX + 6) if b == F else b) for p, (a, b) in enumerate(CHILD_AT)]
MAN_AT = [(a, d, follow(p, 42) if b == F else b) for p, (a, d, b) in enumerate(MAN_AT)]


def scene(p, art):
    p %= BEATS
    T = Tones()
    passage(T, art)
    rain(T, art, p)
    if art:                                                                 # on the face the bear would hide all but the head
        walker(T)
    man(T, art, p)
    child(T, art, p)
    umbrella(T, art, p)
    board(T, art)
    train(T, art, p, False)
    train(T, art, p, True)
    toys(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'arcade')


if __name__ == '__main__':
    skies = {'evening glass': [(y, pk.shade('fr_bluehour', s)) for y, s in ((4, 1.8), (25, 3.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
