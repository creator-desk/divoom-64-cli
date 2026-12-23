"""petanque-planes: three friends play pétanque on a Provence village square in low winter sun, and an old dog lies exactly in the way; France, on a 64x64 LED panel.

The picture. The view is across the sandy square of a small town, from a little above head height. Ochre, rose and apricot houses with folded shutters stand behind; two bare plane trees with flaking bark spread their twigs against a pale sky. The sun is low at the right, near the viewer: walls and faces glow, and every tree, player, ball and dog throws a long blue violet
shadow up and to the left, all on one slope. In front lie the small orange jack and a steel ball beside it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A black dog with a grey muzzle lies on the line between the thrower and the jack. An old man in a cap shoos; it puts its chin on its paws. He gives up, hands on hips, and it looks at the thrower. So she throws over it: a high lob, six poses long, the man ducking with both hands on his cap, the dog's nose following
the ball up and down. Click: one still beat, the thrown ball stays where the other lay, and the other springs off against a shoe. One after another they bend down, hands on knees, to see whose is closest. The dog gets up, takes the jack in its mouth, carries it back to its place and lies down with it between its paws.

How the loop closes. Everything goes back in view. The thrown ball already lies in the struck ball's place (players call that a carreau). The man at the right rolls the struck ball back past the dog to the thrower, who picks it up. The dog pushes the jack with its nose and it rolls to where it lay before, beside the ball. So the next round is played to where the dog says, with the dog in
the same place, on the line.

Light. A shadow is cast from the drawn shape itself: each pixel slides left and up by its height above the feet (`shadow_of`), so it always touches what throws it. Sunny sand and shadow lie about 19 L* apart and differ by hue, so that moving shadows stay calm. The three players bend and rise in different poses, for the same reason.

The face. The houses are lower and farther off, the trees stand at the panel's edges, and the lob stays below row 28: nothing changes at x 10-54 above that row. The dark text pair stands on clear sky. The players, the dog and the tale are the same in both versions.

Facts, from written sources (the international federation's rules as printed by the Welsh association, the maker Obut's glossary, the Woodland Trust and university pages on the London plane). A ball is of metal, 70.5 to 80 mm across; the jack is 30 mm, may be of wood and may be painted; it lies 6 to 10 m from the thrower. A jack that an animal stops as it is thrown is thrown again. A
plane tree grows to 20-35 m, sheds olive grey bark in plates and shows cream below; its round seed heads hang on into winter.

Sizes. The two players in front are 29 px tall with hair or hat, about 17 px to the metre, the one behind 26. The dog is 8 px at the back when it stands, 11 px with its head up. A ball is 4 px, the jack 2 px.

Where it departs from them. The balls are about three times and the jack about four times their size against the people, so that the game can be followed. The throw is some two metres instead of six or more. The plane trees are drawn far too low, so that their crowns fit. The
thrower's feet leave no circle on the ground. A ball that rolls back past the dog, and a dog that puts the jack back, belong to the tale.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'petanque-planes'
FRAMES, SPEED = 48, 200
META = {"title": "Pétanque", "category": "creative",
        "description": "Low winter sun on a Provence village square: friends play pétanque under bare plane trees, and an old dog lies exactly in the way. "
                       "#petanque #provence #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    # drawn for this design
    'fr_olddog': pk.make_ramp(['#12101C', '#262434', '#444254', '#74727E', '#B0ACAE', '#F0EADE']),
    'fr_rooftile': pk.make_ramp(['#42202C', '#7A3A34', '#AE5E44', '#D28A64', '#E8B892', '#F8E2C6']),
    'fr_lavender': pk.make_ramp(['#262C4C', '#3E4C78', '#6078A2', '#8AA2C0', '#B8C8D8', '#E8EEF0']),
    'fr_square': pk.make_ramp(['#403E68', '#645E8C', '#A48A7E', '#CEAA7C', '#EACE9C', '#FCEED0']),
    'fr_raspberry': pk.make_ramp(['#340C26', '#68183C', '#A02A58', '#CE5078', '#EC90A8', '#FCD6DA']),
    'fr_flamejack': pk.make_ramp(['#5A1C1C', '#A8381C', '#E4641C', '#FA9038', '#FFC47C', '#FFEED0']),
    # from Lemon Terraces
    'fr_rosewall': pk.make_ramp(['#5C3448', '#90505C', '#C07478', '#DE9C94', '#F2C4B4', '#FCE8DA']),
    'fr_ochrewall': pk.make_ramp(['#54342C', '#8A5430', '#BE8038', '#DCA652', '#F0CC84', '#FCECC4']),
    # from the opener, unchanged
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
# drawn in quarter steps, the others in half steps
FINE = ('fr_square', 'fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night',
        'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')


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


# ---- the plan of each version. base: the row where the houses meet the square; dx: how far each actor moves sideways against the art; up: rows the front row of actors stands higher
PLAN = {True: dict(base=36, sky=[(0, 0.6), (8, 1.9), (14, 4.0), (19, 7.2)], a=0, b=2, c=1, d=0),
        False: dict(base=42, sky=[(0, 0.9), (12, 1.6), (24, 2.6), (30, 5.0), (36, 7.6)], a=1, b=0, c=-4, d=1)}
FOOT = dict(a=59, b=53, c=58, d=60, j=59)                                  # the rows they all stand on, the same in both versions
CAST = (1.55, 0.27)                                                        # a shadow's length for one row of height: columns to the left, rows up


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def over(T, L):
    """Lay one painting over another; returns the mask of what was laid."""
    on = L.step >= 0
    for i, name in enumerate(L.names):
        m = on & (L.name == i)
        T.step[m], T.name[m] = L.step[m], T.index(name)
    return on


def shadow_of(on, foot):
    """The shadow a mask throws over level ground: every pixel slides left and up by its height over the row `foot`."""
    ys, xs = np.nonzero(on)
    out = np.zeros((N, N), bool)
    for q in (0.0, 0.5):
        h = foot - ys + q
        x, y = np.round(xs - CAST[0] * h).astype(int), np.round(foot - CAST[1] * h).astype(int)
        ok = (x >= 0) & (x < N) & (y >= 0) & (y < N)
        out[y[ok], x[ok]] = True
    fill = out | (shifted(out, 1, 0) & shifted(out, -1, 0)) | (shifted(out, 0, 1) & shifted(out, 0, -1))
    return fill


# ---- the village behind: walls, tiled roofs, shutters
# left, right, rows of wall above the square, wall ramp, its step, shutters' ramp, windows (column of the left shutter, row under the eave, height, open), door (column, width, height) or None
HOUSES = {
    True: [(-2, 15, 19, 'fr_ochrewall', 5.8, 'fr_lavender', [(2, 3, 4, 1), (10, 3, 4, 1), (11, 11, 4, 0)], None),
           (16, 37, 16, 'fr_rosewall', 6.0, 'fr_mimosaleaf', [(11, 2, 4, 1), (17, 2, 4, 0)], None),
           (38, 48, 13, 'fr_pastelwall', 7.0, 'fr_slate', [(2, 3, 3, 1)], (1, 3, 5)),
           (49, 65, 18, 'fr_ochrewall', 6.4, 'fr_cloth_rust', [(2, 3, 4, 1), (9, 3, 4, 1)], None)],
    False: [(-2, 14, 11, 'fr_ochrewall', 6.0, 'fr_lavender', [], None),
            (15, 36, 10, 'fr_rosewall', 6.4, 'fr_mimosaleaf', [(7, 3, 4, 0)], None),
            (37, 47, 8, 'fr_pastelwall', 7.0, 'fr_slate', [(2, 2, 3, 1)], (7, 3, 5)),
            (48, 65, 11, 'fr_ochrewall', 6.8, 'fr_cloth_rust', [], None)]}


def village(T, art):
    base = PLAN[art]['base']
    T.put(YY >= 0, 'fr_morning', whole(sky_steps(PLAN[art]['sky'], YY), 4))
    hill = curve([(0, 6), (12, 9), (24, 12), (34, 14.5), (42, 15.4), (50, 13), (63, 10)] if art else [(0, 7), (20, 9), (32, 11), (42, 12.4), (52, 11), (63, 9)], XX)
    T.put((YY >= base - hill), 'fr_hillside', whole(6.4 + .8 * (vn(XX + YY, YY * 0, 4, 3) - .5), 2))
    for x0, x1, high, wall, s, shut, windows, door in HOUSES[art]:
        top = base - high
        on = box(x0, top, x1, base - 1)
        grain = vn(XX, YY, 3.4, x0 + 9) - .5
        T.put(on, wall, whole(s + .9 * grain - .5 * (YY >= base - 3), 2))
        T.put(on & (XX == x1), wall, s - 2.4)
        T.put(box(x0, top, x1, top), wall, s - 2.6)                         # the eave's shade
        T.put(box(x0 - 1, top - 2, x1, top - 1), 'fr_rooftile', whole(np.where(YY == top - 2, 6.4, 4.4) + .8 * ((XX % 3) == 1) - .6 * (XX == x1), 2))
        for a, r, h, is_open in windows:
            y0, y1 = top + r, top + r + h - 1
            if is_open:                                                     # two shutters folded back, a dark pane between them
                T.put(box(x0 + a, y0, x0 + a, y1) | box(x0 + a + 3, y0, x0 + a + 3, y1), shut, np.where(XX > x0 + a, 6.4, 5.4))
                T.put(box(x0 + a + 1, y0, x0 + a + 2, y1), 'fr_slate', whole(np.where(YY == y0, 1.6, 2.6) + 1.4 * (XX == x0 + a + 2) * (YY > y0), 2))
            else:                                                           # shut
                T.put(box(x0 + a, y0, x0 + a + 2, y1), shut, np.where(XX == x0 + a + 1, 4.6, 6.0))
            T.put(box(x0 + a + (1 if is_open else 0), y1 + 1, x0 + a + 2, y1 + 1), wall, min(10, s + 2))
        if door:
            a, w, h = door
            T.put(box(x0 + a, base - h, x0 + a + w - 1, base - 1), shut, whole(np.where(YY == base - h, 2.0, 4.0) + .8 * (XX == x0 + a + w - 1), 2))


# ---- the ground: fine sandy gravel
def gravel(T, art):
    base = PLAN[art]['base']
    d = YY - base
    n = vn(XX, YY * 1.7, 1.5, 21) - .5
    big = vn(XX, YY * 2.4, 11, 4) - .5
    T.put(d >= 0, 'fr_square', whole(np.interp(d, [0, 3, 12, 27], [4.7, 5.1, 5.1, 4.8]) + 1.0 * big + .9 * n * np.interp(d, [0, 27], [.5, 1]), 2))
    T.put(d == 0, 'fr_square', 3.6)                                         # the gutter at the walls' feet


# ---- the plane trees: limbs as lines with their half width at both ends, then hand-placed twigs
# a limb: points as (columns from the trunk's middle, rows above the foot), half width at both ends. Then twigs, one pixel wide, from the first point to the last
LIMBS = {
    'left': [([(0, 0), (0, 8), (-.4, 17), (-.2, 20)], 2.1, 1.7), ([(-.4, 18), (-4, 23), (-6, 28)], 1.3, .8), ([(-.2, 19), (.8, 26), (0, 31)], 1.2, .7), ([(0, 18), (4, 22), (6, 27)], 1.2, .7)],
    'right': [([(0, 0), (.4, 8), (0, 15), (.4, 18)], 2.0, 1.6), ([(.2, 16), (-3.2, 20), (-5.4, 24.6)], 1.2, .7), ([(.4, 17), (-.4, 24), (1, 29)], 1.2, .7), ([(.4, 16), (4.6, 20.6), (6.4, 26)], 1.2, .8)],
}
TWIGS = {
    'left': [[(-6, 28), (-7.4, 31), (-7, 35)], [(-6, 28), (-10, 31), (-11, 35)], [(-5, 26), (-10, 27.6), (-14, 31)], [(-5.6, 29), (-4, 32), (-4.4, 36)], [(-10, 31), (-14, 33.4)], [(-7.4, 31), (-9, 36)],
             [(0, 31), (-1.6, 34), (-1, 37)], [(0, 31), (2, 34), (1.6, 37)], [(.6, 27), (3.2, 30), (4.6, 35)],
             [(6, 27), (6.4, 31), (7.4, 34)], [(6, 27), (9, 30), (9.6, 33)], [(5, 24.4), (9, 26), (11.6, 29.4)], [(-3, 21.6), (-8, 22.6), (-12, 26)]],
    'right': [[(-5.4, 24.6), (-7.4, 28), (-7, 32.6)], [(-6, 26), (-9.6, 27.4), (-10.6, 30)], [(-4.4, 23.4), (-3.4, 26.4), (-4.2, 29)], [(-7.4, 29.6), (-5, 33.6)],
              [(1, 29), (-1.4, 32), (-2.4, 34.6)], [(1, 29), (2, 33), (1.2, 37)], [(2, 32), (4.6, 35)], [(6.4, 26), (6.4, 30), (8, 34)], [(6.4, 26), (10, 29), (11.6, 33)], [(5.4, 23), (10, 25), (14, 29)], [(10, 29), (13.6, 31.6)],
              [(3.4, 19.4), (8.4, 20.4), (13, 24)], [(-2.6, 18.8), (-6, 19.6), (-9, 22.4)]],
}
BALLS = {'left': [(-13, 25, 3)], 'right': [(-9, 23, 3), (12.6, 23, 3)]}


def tree(L, x, foot, kind, wide, seed):
    """A bare plane tree: a pale trunk that sheds its bark in olive and grey flakes, three limbs, and thin twigs that fan out from them; a few round seed heads hang on threads."""
    q = lambda a, b: (x + a, foot - b)
    twig, wood = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for pts in TWIGS[kind]:
        for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
            n = int(np.ceil(max(abs(a1 - a0), abs(b1 - b0))))
            for i in range(n + 1):
                X, Y = q(a0 + (a1 - a0) * i / n, b0 + (b1 - b0) * i / n)
                X, Y = int(round(X)), int(round(Y))
                if 0 <= X < N and 0 <= Y < N:
                    twig[Y, X] = True
    for pts, r0, r1 in LIMBS[kind]:
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            m = len(pts) - 1
            wood |= thick(q(*a), q(*b), (r0 + (r1 - r0) * i / m) * wide, (r0 + (r1 - r0) * (i + 1) / m) * wide)
    wood &= YY <= foot
    wood |= box(round(x - 2), foot - 1, round(x + 2), foot)
    up = foot - YY
    if x > 60:                                                              # nothing hangs in the air where a limb has left the panel
        twig &= ~((XX >= 60) & (up > 27))
    L.put(twig & ~wood, 'fr_oakbark', whole(np.interp(up, [18, 38], [4.4, 6.0]) + 1.0 * (_hash(XX, YY, seed) - .5), 2))
    f, g = vn(XX, YY * .5, 2.0, seed + 2), vn(XX, YY * .55, 1.8, seed + 8)
    tone = np.where(f > .56, 8.4, np.where(g > .58, 3.6, 6.0))              # bone, olive grey, and between
    shade_, lit = wood & ~shifted(wood, 1, 0), wood & ~shifted(wood, -1, 0)
    L.put(wood, 'fr_planebark', whole(tone - 1.6 * shade_ + .8 * lit, 2))
    for a, b, n in BALLS[kind]:
        X, Y = q(a, b)
        X, Y = int(round(X)), int(round(Y))
        for i in range(n):
            L.dot(X, Y + i - n, 'fr_oakbark', 5.4)
        for i, j, s in ((0, 0, 4.2), (1, 0, 5.4), (0, 1, 3.2), (1, 1, 4.0)):
            L.dot(X + i, Y + j, 'fr_oakbark', s)


TREES = {True: [(22, 37, 'left', 1.0, 5), (46, 37, 'right', 1.0, 7)], False: [(-3, 45, 'left', 1.0, 5), (63, 45, 'right', .8, 7)]}

# ---- steel balls and the wooden jack; the sun is at the right
BALL = ['.bb.', 'cbHb', 'dcbb', '.dc.']
STEEL = dict(H=('fr_steel', 10.0), b=('fr_steel', 5.4), c=('fr_steel', 3.0), d=('fr_steel', 1.2))


def ball(T, x, y):
    """A steel ball, four pixels across; (x, y) its lower left corner."""
    T.sprite(BALL, x, y, STEEL)


def jack(T, x, y):
    T.put(box(x, y - 1, x + 1, y), 'fr_flamejack', whole(np.where(YY < y, 6.6, 4.6) + .8 * (XX > x) * (YY < y), 2))


# ---- the dog, drawn looking right. b black, B sheen, l light edge, g grey muzzle, G its shade, w pale, k nose, e eye, d shut eye, r collar
DOG = dict(b=('fr_olddog', 1.6), B=('fr_olddog', 3.0), l=('fr_olddog', 4.6), g=('fr_olddog', 8.0), G=('fr_olddog', 6.2), w=('fr_olddog', 9.0), k=('fr_olddog', 0.0), e=('fr_globelamp', 7.0), d=('fr_olddog', 5.6), r=('fr_cloth_teal', 5.4))
BODY = {
    'lie': ['....llllll......',
            '..lbbbbbbbbll...',
            '.lbbbbbbbbbbrr..',
            '.bbbbbbbbbbbbr..',
            '.bbBBbbbbbbbbb..',
            'bbbbbBBbbbbbgg..',
            'bbbbbbwwbbbbbbww'],
    'stand': ['l..............',
              '.b.............',
              '.bllllllllll...',
              '..bbbbbbbbbbr..',
              '..bbbbbbbbbbr..',
              '..bbbbbbbbbbg..',
              '..bbbBBBbbbb...',
              '..bb......bb...',
              '..bb......bb...',
              '..bw......bw...'],
    'walk': ['.l.............',
             '.b.............',
             '.bllllllllll...',
             '..bbbbbbbbbbr..',
             '..bbbbbbbbbbr..',
             '..bbbbbbbbbbg..',
             '..bbbBBBbbbb...',
             '.bbBb....bbbb..',
             '.bb..B..bb.Bb..',
             '.w...w..w...w..'],
}
HEAD = {
    'level': ['..lll...',
              '.bbbll..',
              'Bbbbegg.',
              'BbbbggGk',
              'Bb.GggG.',
              '.b......'],
    'up': ['.....gk.',
           '..lbegg.',
           '.lbbbgG.',
           '.BbbbgG.',
           'BBbbb...',
           'Bb......'],
    'sky': ['...kk...',
            '...gg...',
            '..egGl..',
            '.lbgbb..',
            '.BbbbB..',
            '.Bbbb...',
            '.B......'],
    'rest': ['..lll...',
             '.bbbll..',
             'Bbbbdgg.',
             'BbbbggGk',
             'Bb.GggG.'],
    'low': ['..ll....',
            '.bbbl...',
            'BBbbeg..',
            'Bbbbggg.',
            'Bb..Gggk',
            '.....GG.'],
}


def dog(L, x, foot, body, head, hx, hy, load=False):
    """The dog: its first column, the row of its paws, a body, a head ('-': looking back) and where the head lies against the body. load: the jack in its mouth."""
    turn = body.startswith('-')
    rows = BODY[body.lstrip('-')]
    w = max(map(len, rows))
    L.sprite([r.ljust(w, '.') for r in rows], x, foot, DOG, flip=turn)
    back = head.startswith('-')
    h = HEAD[head.lstrip('-')]
    x0 = x + w - hx - 8 if turn else x + hx
    L.sprite(h, x0, foot - hy, DOG, flip=turn != back)
    if load:
        jack(L, x0 - 1 if turn else x0 + 7, foot - hy)


# ---- the players. Heads are drawn looking right. h hair, H its light, s skin, S its shade, l lit, n nose, m mouth, c corner of the mouth, e eye, d shut eye, a cap, A its light, D its shade, k beard
FACE = {
    'a': {'side': ['.hHh......',
                   'hhhhH.....',
                   'hhhhhhhh..',
                   '.hhhhhhhh.',
                   '..hhhhsss.',
                   '..hhsssel.',
                   '..hSsssssn',
                   '...sssssc.',
                   '...ssssss.',
                   '....ssss..'],
          'up': ['......hhh...',
                 '....hhhhhs..',
                 'hHh.hhhhsss.',
                 'hhhhhhhhsel.',
                 'hhhhhhhssssn',
                 '.hh.hhSssss.',
                 '.....Ssssc..',
                 '.....sssss..',
                 '.....Ssss...'],
          'down': ['.hHh......',
                   'hhhhH.....',
                   'hhhhhhhh..',
                   '.hhhhhhhh.',
                   '..hhhhhss.',
                   '..hhssssl.',
                   '..hSsssel.',
                   '...ssssssn',
                   '...sssssc.',
                   '....ssss..']},
    'b': {'front': ['..aAAAa..',
                    '.aaAAAAa.',
                    '.DDDDDDD.',
                    '.hsssssh.',
                    '.hsesesh.',
                    '.ssslsss.',
                    '.Sssssss.',
                    '..scmcs..',
                    '...sss...'],
          'left': ['..aAAAa..',
                   '.aaAAAAa.',
                   '.DDDDDDa.',
                   '.ssssshh.',
                   '.sesseshh',
                   '.slsssss.',
                   '.Sssssss.',
                   '.scmcss..',
                   '...sss...'],
          'right': ['..aAAAa..',
                    '.aaAAAAa.',
                    '.aDDDDDD.',
                    '.hhsssss.',
                    'hhsesses.',
                    '.Sssssls.',
                    '.Sssssss.',
                    '..Sscmcs.',
                    '...sss...']},
    'c': {'side': ['..aAAAa..',
                   '.aaAAAAa.',
                   '.aaaaaAA.',
                   '.DDDDDDD.',
                   '.hhsssss.',
                   '.hhsssel.',
                   '.hkssssSn',
                   '..kkssss.',
                   '..kkkkcs.',
                   '...kkkk..'],
          'up': ['..aAAA....',
                 '.aaAAAA...',
                 'aaaAAADs..',
                 'aaaDDDsss.',
                 'DDDhsssel.',
                 '.hhhssssSn',
                 '.hkkssss..',
                 '..kkkssc..',
                 '..kkkkks..',
                 '...kkkk...']},
}
FACE['c']['down'] = FACE['c']['side']


def skin(v):
    return dict(s=('fr_skin', v), l=('fr_skin', v + .7), S=('fr_skin', v - .8), n=('fr_skin', v + 1.0), m=('fr_skin', v - 1.8), c=('fr_skin', v - 1.0), d=('fr_skin', v - 2.6), e=('fr_hair', 0.0))


INK = dict(a=dict(skin(3.2), h=('fr_hair', .6), H=('fr_hair', 1.8)),
           b=dict(skin(8.0), h=('fr_hair', 9.4), a=('fr_wool', 3.0), A=('fr_wool', 4.2), D=('fr_wool', 1.6)),
           c=dict(skin(5.4), h=('fr_hair', 1.0), k=('fr_hair', 1.2), a=('fr_cloth_teal', 5.0), A=('fr_cloth_teal', 6.6), D=('fr_cloth_teal', 3.4)))
# coat, its step, cuff, trousers, their step, shoes
WEAR = dict(a=dict(coat=('fr_raspberry', 4.6), cuff=('fr_raspberry', 2.4), legs=('fr_slate', 3.4), shoe=('fr_cloth_white', 7.0), skin=3.4),
            b=dict(coat=('fr_stallgreen', 5.4), cuff=('fr_cloth_yellow', 5.0), legs=('fr_timber', 5.0), shoe=('fr_oakbark', 2.0), skin=8.0),
            c=dict(coat=('fr_paint_blue', 3.6), cuff=('fr_paint_blue', 1.6), legs=('fr_drygrass', 5.4), shoe=('fr_oakbark', 2.4), skin=5.6))


class Body:
    """One player, painted in a frame of their own: columns run forward from x, rows up from the foot. to: 1 looks right, -1 left."""

    def __init__(self, who, x, foot, to=1):
        self.L, self.who, self.x, self.foot, self.to, self.w = Tones(), who, x, foot, to, WEAR[who]

    def at(self, q):
        return self.x + self.to * q[0], self.foot - q[1]

    def limb(self, a, b, ra, rb, name, step):
        on = thick(self.at(a), self.at(b), ra, rb)
        self.L.put(on, name, step)
        lit = on & ~shifted(on, -1, 0)                                      # the sun comes from the right
        self.L.lift(lit, .9)
        self.L.lift(on & ~shifted(on, 1, 0) & ~lit, -.9)

    def leg(self, hip, knee, foot, far=False, toe=1):
        n, s = self.w['legs']
        s -= 1.4 * far
        self.limb(hip, knee, 1.9, 1.6, n, s)
        self.limb(knee, (foot[0], foot[1] + 1.4), 1.6, 1.2, n, s)
        x, y = self.at(foot)
        a, b = sorted((x - .9 * self.to * abs(toe), x + 2.2 * self.to * toe)) if toe else (x - 1, x + 1)
        self.L.put(box(round(a), round(y) - 1, round(b), round(y)), self.w['shoe'][0], self.w['shoe'][1] - 1.2 * far)
        self.L.lift(box(round(a), round(y), round(b), round(y)), -1.6)

    def arm(self, s, e, h, far=False, hand=True):
        n, v = self.w['coat']
        v -= 1.2 * far
        self.limb(s, e, 1.7, 1.5, n, v)
        self.limb(e, h, 1.5, 1.2, n, v + (.5 if not far else 0))
        ex, hy = np.array(e, float), np.array(h, float)
        d = (hy - ex) / max(1e-6, np.hypot(*(hy - ex)))
        self.L.put(thick(self.at(hy - .2 * d), self.at(hy + .3 * d), 1.1, 1.1), *self.w['cuff'])
        if hand:
            q = hy + 2.0 * d
            x, y = self.at(q)
            x, y = int(np.floor(x)), int(np.floor(y))
            self.L.put(box(x, y, x + 1, y + 1), 'fr_skin', whole(self.w['skin'] + .6 * (YY == y) - .3 * far, 2))
            return x, y

    def torso(self, pts, dark=0.0):
        on = poly([self.at(q) for q in pts])
        n, v = self.w['coat']
        self.L.put(on, n, v - dark)
        self.L.lift(on & ~shifted(on, -1, 0), 1.0)
        self.L.lift(on & ~shifted(on, 1, 0), -1.0)

    def head(self, kind, q, mood=None):
        """q: the forward column and the row of the chin's lower edge."""
        rows = FACE[self.who][kind]
        w = max(map(len, rows))
        x, y = self.at(q)
        x0 = round(x) - (w // 2 if self.to > 0 else w - 1 - w // 2)
        self.L.sprite(rows, x0, round(y), INK[self.who], flip=self.to < 0)


# ---- where things lie: the dog's first column, the jack's, the ball's beside it
DOGX, JACKX, BALLX = 17, 40, 44


def player_a(p, x, foot):
    """The thrower, at the left, looking right. Returns the painting and where the ball in the hand is."""
    A = Body('a', x, foot, 1)
    at = A_AT[p]
    held = None
    if at in ('stand', 'gape'):
        A.leg((-1, 11), (-1, 6), (-2, 0), True)
        A.leg((1, 11), (1.4, 6), (1.4, 0))
        A.arm((1.5, 17.5), (4.0, 14), (6.5, 16), True) if at == 'stand' else A.arm((1.5, 17.5), (5, 14.6), (7.6, 16.8), True)
        A.torso([(-3, 18.5), (2.6, 18.5), (4, 16), (4, 9.6), (-4, 9.6), (-4, 16)])
        A.head('side', (1, 18.6))
        if at == 'stand':
            h = A.arm((-.6, 16.6), (.6, 12.6), (4.6, 12.6))
            held = (h[0] + 1, h[1] + 1)
        else:
            A.arm((-.6, 16.6), (2.6, 13), (6.6, 14.6))
    elif at in ('wind', 'swing', 'free'):
        k = dict(wind=0, swing=1, free=2)[at]
        up = (0, 0, 1.0)[k]
        A.leg((-1.6, 9.4 + up), (-3.0, 5), (-4.6, 0), True)
        A.leg((0, 9.4 + up), (3.4, 6.4), (2.4, 0))
        if k < 2:
            A.arm((2.6, 15.4 + up), (6, 13), (8.6, 16), True)
        else:
            A.arm((1.6, 15.4 + up), (-2, 13), (-4.6, 11), True)
        A.torso([(-2.0, 17.5 + up), (4, 17.5 + up), (5, 15 + up), (2.6, 8.2 + up), (-4.4, 8.2 + up), (-3.6, 13 + up)])
        A.head(('side', 'side', 'up')[k], (3.4, 17.6 + up))
        if k == 0:
            h = A.arm((0, 15.4), (-3.6, 13), (-6.4, 10.6))
            held = (h[0] - 1, h[1] + 3)
        elif k == 1:
            h = A.arm((.6, 15.4), (3.0, 11.6), (6.4, 10.4))
            held = (h[0] + 1, h[1] + 1)
        else:
            A.arm((1.0, 15.8 + up), (5, 16.4), (8.6, 17.8))
            held = None
    else:                                                                   # bent over, hands on knees; 'pick': one hand down to the ball
        A.leg((-3, 10), (-1.0, 5.6), (-2.4, 0), True)
        A.leg((-2, 10), (.6, 5.6), (0, 0))
        A.arm((4.4, 13.4), (3.4, 10), (2.0, 7.6), True)
        A.torso([(-5, 11.4), (-3.4, 13.2), (3, 16.6), (6, 15.6), (6.2, 12.4), (.6, 9.4), (-2, 7.6), (-5, 8)])
        A.head('side' if at != 'pick' else 'down', (7.2, 11.8))
        if at == 'pick':
            h = A.arm((3.4, 13.4), (5.0, 9), (6.4, 4.6))
            held = (h[0] - 1, foot)
        else:
            A.arm((3.4, 13.4), (3.6, 9.6), (1.4, 7.4))
    return A.L, held


def player_b(p, x, foot):
    """The one who shoos, behind the dog, seen from the front."""
    B = Body('b', x, foot, 1)
    at = B_AT[p]
    legs = lambda w: (B.leg((-1.8, 9), (-w, 5.0), (-w, 0), toe=0), B.leg((1.8, 9), (w, 5.0), (w, 0), toe=0))
    if at in ('shoo0', 'shoo1', 'stand', 'hips', 'shrug'):
        legs(2.4)
        B.torso([(-3.4, 16.4), (3.6, 16.4), (4.8, 14.6), (4.6, 7.6), (-4.4, 7.6), (-4.6, 14.6)])
        B.L.put(box(x, foot - 15, x, foot - 8), 'fr_stallgreen', 3.0)
        B.L.put(thick((x - 2.6, foot - 15.6), (x + 2.6, foot - 15.6), 1.0, 1.0), 'fr_cloth_yellow', whole(np.where(XX > x, 6.4, 5.0), 2))
        if at.startswith('shoo'):
            B.arm((4.2, 14.2), (6.0, 10.6), (3.8, 8))
            B.arm((-4.0, 14.2), (-6.2, 11.2), (-8.6, 9) if at == 'shoo0' else (-9.0, 11.6))
        elif at == 'hips':
            B.arm((4.2, 14.2), (7.0, 11), (4.4, 8.6))
            B.arm((-4.0, 14.2), (-6.8, 11), (-4.2, 8.6))
        elif at == 'shrug':
            B.arm((4.2, 14.2), (5.6, 10.6), (7.8, 11.0))
            B.arm((-4.0, 14.2), (-5.6, 10.6), (-7.8, 11.0))
        else:
            B.arm((4.2, 14.2), (5.4, 10.6), (5.0, 7.6))
            B.arm((-4.0, 14.2), (-5.4, 10.6), (-5.0, 7.6))
        B.head('left' if at.startswith('shoo') else 'front' if at != 'stand' else 'right', (0, 16.6))
    elif at == 'duck':                                                      # knees bent, both hands on the cap
        legs(3.4)
        B.torso([(-3.6, 13), (3.6, 13), (4.8, 11), (4.4, 6.6), (-4.2, 6.6), (-4.6, 11)])
        B.L.put(thick((x - 2.6, foot - 12.4), (x + 2.6, foot - 12.4), 1.0, 1.0), 'fr_cloth_yellow', whole(np.where(XX > x, 6.4, 5.0), 2))
        B.head('left' if p < 11 else 'front' if p < 13 else 'right', (0, 13))
        B.arm((4.2, 11.4), (6.4, 15), (5.0, 18.6))
        B.arm((-4.0, 11.4), (-6.2, 15), (-4.8, 18.6))
    else:                                                                   # bent over, hands on knees
        legs(3.0)
        B.torso([(-3.6, 15), (3.6, 15), (5.0, 13), (4.0, 7.6), (-3.8, 7.6), (-4.8, 13)], .6)
        B.arm((4.8, 13), (6.2, 9.6), (4.4, 6.8))
        B.arm((-4.6, 13), (-6.0, 9.6), (-4.2, 6.8))
        B.L.put(thick((x - 2.4, foot - 10), (x + 2.4, foot - 10), 1.0, 1.0), 'fr_cloth_yellow', whole(np.where(XX > x, 6.4, 5.0), 2))
        B.head('right', (1, 10))
    return B.L


def player_c(p, x, foot):
    """The one at the right, looking left."""
    C = Body('c', x, foot, -1)
    at = C_AT[p]
    if at in ('stand', 'up', 'laugh'):
        C.leg((-1, 11), (-1, 6), (-1.6, 0), True)
        C.leg((1, 11), (1.4, 6), (1.8, 0))
        C.arm((1.6, 17), (3.4, 13), (5.4, 11), True) if at != 'laugh' else C.arm((1.6, 17), (4.6, 14), (7, 16), True)
        C.torso([(-3, 18.4), (2.6, 18.4), (4, 16.4), (4.2, 7.6), (-4, 7.6), (-4, 16)])
        C.L.put(thick(C.at((-1.6, 17.6)), C.at((2.2, 17.4)), 1.1, 1.1), 'fr_cloth_white', whole(np.where(XX > x, 7.0, 5.6), 2))
        C.head('up' if at == 'up' else 'side', (.6, 18.6))
        C.arm((-.8, 16), (.2, 12), (3.4, 10.4))
    else:
        C.leg((-3, 10), (-1.0, 5.6), (-2.2, 0), True)
        C.leg((-2, 10), (.6, 5.6), (.4, 0))
        C.arm((4.0, 13.6), (3.0, 10.4), (2.4, 8.6), True)
        C.torso([(-5, 11.4), (-3.4, 13.2), (3, 16.8), (6, 15.8), (6.2, 12.4), (2.0, 9.0), (-2, 7.0), (-5, 7.4)])
        C.L.put(thick(C.at((4.8, 14.6)), C.at((5.8, 12.6)), 1.2, 1.2), 'fr_cloth_white', whole(np.where(XX > x - 5, 7.0, 5.6), 2))
        C.head('side', (6.0, 10.4))
        if at == 'push':
            C.arm((3.4, 13.4), (4.8, 9), (6.0, 4.6))
        else:
            C.arm((3.4, 13.4), (3.6, 9.6), (1.4, 7.6))
    return C.L


# ---- the story, pose by pose (32 poses; odd ones last two frames)
A_AT = ['stand'] * 6 + ['wind', 'wind', 'swing'] + ['free'] * 9 + ['bent'] * 4 + ['gape'] * 5 + ['bent', 'bent', 'pick', 'stand', 'stand']
B_AT = ['shoo0', 'shoo1', 'shoo0', 'shoo1', 'hips', 'hips', 'hips', 'hips'] + ['duck'] * 11 + ['bent'] * 7 + ['shrug'] * 3 + ['stand'] * 3
C_AT = ['stand'] * 9 + ['up'] * 6 + ['stand', 'stand'] + ['bent'] * 7 + ['push'] * 4 + ['laugh', 'laugh', 'stand', 'stand']
assert len(A_AT) == len(B_AT) == len(C_AT) == BEATS, (len(A_AT), len(B_AT), len(C_AT))
# the dog: columns moved, body, head, the head's column and the rows of its lower edge above the paws, the jack in its mouth
REST = (0, 'lie', 'rest', 8, 1, 0)
DOG_AT = {0: (0, 'lie', 'level', 8, 4, 0), 1: REST, 4: (0, 'lie', '-level', 7, 5, 0), 8: (0, 'lie', '-level', 7, 5, 0), 10: (0, 'lie', '-up', 7, 5, 0), 11: (0, 'lie', 'sky', 7, 5, 0), 13: (0, 'lie', 'up', 8, 5, 0), 14: (0, 'lie', 'level', 8, 4, 0),
          20: (2, 'stand', 'level', 8, 5, 0), 21: (7, 'stand', 'low', 9, 0, 0), 22: (7, 'stand', 'level', 9, 5, 1), 23: (5, '-stand', 'level', 9, 5, 1), 24: (1, '-walk', 'level', 9, 5, 1),
          25: (0, 'lie', 'level', 8, 4, 1), 26: (0, 'lie', 'level', 8, 4, 2), 28: (0, 'lie', 'low', 8, 1, 2), 29: (0, 'lie', 'low', 9, 1, 0), 30: (0, 'lie', 'level', 8, 4, 0)}
# the thrown ball: its lower left corner while it flies (art, face)
FLY = {9: (17, 34), 10: (27, 19), 11: (30, 9), 12: (33, 4), 13: (36, 21), 14: (42, 42)}
FLYF = {9: (20, 34), 10: (25, 32), 11: (29, 31), 12: (34, 32), 13: (42, 34), 14: (43, 46)}
SPRING = {16: (48, 57), 17: (50, 61), 18: (49, 62), 24: (46, 62), 25: (38, 63), 26: (28, 63), 27: (18, 63), 28: (14, 62)}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def scene(p, art):
    p %= BEATS
    P, F = PLAN[art], FOOT
    T = Tones()
    village(T, art)
    gravel(T, art)
    ground = T.isa('fr_square') & (YY > P['base'])
    layers, shade = [], np.zeros((N, N), bool)

    def add(L, foot):
        nonlocal shade
        shade = shade | shadow_of(L.step >= 0, foot)
        layers.append(L)

    for x, foot, kind, wide, seed in TREES[art]:
        L = Tones()
        tree(L, x, foot, kind, wide, seed)
        add(L, foot)
    add(player_b(p, 32 + P['b'], F['b']), F['b'])
    L, held = player_a(p, 8 + P['a'], F['a'])
    if held:
        ball(L, *held)
    add(L, F['a'])
    add(player_c(p, 58 + P['c'], F['c']), F['c'])
    things = Tones()
    jx, bx = JACKX, BALLX
    dx, body, head, hx, hy, load = at_pose(DOG_AT, p)
    if p < 22 or p == 31:
        jack(things, jx, F['j'])
    elif p in (29, 30):
        jack(things, (jx - 4, jx - 1)[p - 29], F['j'])
    ball(things, bx, F['j'])                                                # the ball beside the jack: from the click on it is the thrown one
    if 16 <= p <= 28:
        ball(things, *at_pose(SPRING, p))
    add(things, F['j'])
    D = Tones()
    if load == 2:
        jack(D, DOGX + P['d'] + 15, F['d'])
    dog(D, DOGX + P['d'] + dx, F['d'], body, head, hx, hy, load == 1)
    add(D, F['d'])
    T.put(tidy(shade) & ground, 'fr_square', whole(2.5 + .5 * (vn(XX, YY * 1.7, 1.5, 21) - .5), 2))
    for L in layers:
        over(T, L)
    if 9 <= p <= 14:
        ball(T, *(FLY if art else FLYF)[p])
    if p == 15:                                                             # the click: the two balls touch
        ball(T, bx - 1, F['j'] - 4)
        for x, y in ((bx + 4, F['j'] - 5), (bx + 5, F['j'] - 7), (bx - 3, F['j'] - 6)):
            T.dot(x, y, 'fr_steel', 10)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the petanque players')


if __name__ == '__main__':
    skies = {'winter morning': [(y, pk.shade('fr_morning', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
