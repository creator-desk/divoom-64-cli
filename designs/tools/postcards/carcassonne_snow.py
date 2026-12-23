"""carcassonne-snow: a fox that has never met snow follows some very interesting tracks round a bare vine below the old city of Carcassonne: its own; France, held for 2029, on a 64x64 LED panel.

The picture. We stand in a vineyard at dusk and look up a low hill to the old city: two rings of pale walls one behind the other, round towers with slate cones of unlike width, some low, some flat, a tall square watchtower, snow on every ledge and on the lit side of the roofs, a few warm windows. A snow cloud covers the sky but for one lilac and
apricot gap behind the towers. Rows of old bush vines run up to the walls. In front stands one near vine, a crooked stem with unlike arms, and round it goes a fox, orange on blue snow.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The fox holds up one paw and shakes it: cold! Then it sees tracks that lead away over the snow. Somebody has walked here. Nose down it follows them, round behind the vine and back to the front, and there they stop; a little farther on there is a deep dent. So that is where they are
hiding. It crouches, wiggles, leaps and lands in the dent with both forepaws. Nobody. It looks round at us, and one paw is cold again. Meanwhile, high up in a tower, green shutters open on lamplight, and somebody in a teal jumper holds a hand out until a flake lies in it.

How the loop closes. The trail is a ring that the fox treads itself, once a loop. Each print is newest just behind it and oldest just before its nose, half filled by the falling snow, and it is trodden again on the way. The prints stop where it jumped last time, and the dent is the one it made then; the paw it shakes is the one that landed there.
The shutters close again in view. Each flake is there for one whole loop, or half its way, appears and is gone before it begins again.

The face. The city lies lower, with one tall tower in each side column, and nothing changes at x 10-54 above row 28, where the clock and date have plain dusk sky and the light text pair; flakes stay out of that box. The fox, the trail and the tale are the same.

Facts, from written sources (the town's and the region's pages on the old city, encyclopedia articles, regional television and weather pages on snowfalls, Animal Diversity Web on the red fox, a study of wild foxes' jumps, a Cornell report on how they dive, pages on tracking). The city has 52 towers and two walls about 3 km long together, 1672 m outside
and 1287 m inside. Its slate cones date from the restoration of the 19th century; some of the oldest towers have flat or low roofs. Snow is rare: about 3 cm in January 2023, more than half a metre in January 1981 and 1992. A red fox has a body of 45 to 90 cm, a tail of 30 to 55 cm and a shoulder at 35 to 50 cm. It sets its hind feet into the prints of
its forefeet, so that its trail is a single line, and where it leaps the trail stops and goes on after a trampled patch.

Sizes. The fox is 18 px from nose to rump and 9 more to the tail's tip, 10 px at the shoulder, so about 26 px to the metre. The leap covers 34 px, about 1.3 m. The near vine is 13 px, half a metre. The big tower is 9 px wide.

Where it departs from them. The view is no real one, and the towers are not portraits of single ones; the basilica is left out. The window and the person in it are about four times too large for their tower. A real fox would know its own scent; that it does not is the joke. Half a minute's walk takes three seconds. Fewer rows and vines are drawn than a field has.

New here: the ramps `fr_snowdusk`, `fr_citystone`, `fr_fox`, `fr_vine`; `fox` with `POSE`, `wall`, `tower`, `city`, `field`, `trail` with `prints`, `window`, `flakes`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'carcassonne-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Carcassonne", "category": "creative",
        "description": "Snow is rare on the old walls of Carcassonne. At dusk a fox shakes a cold paw among the bare vines and follows some very interesting tracks: its own. "
                       "#carcassonne #fox #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, storm cloud and lamplit walls; dark for pearl, morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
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
    'fr_snowdusk': pk.make_ramp(['#222E56', '#3C4872', '#666A94', '#A48EA8', '#EEB898', '#FFE6B8']),
    'fr_citystone': pk.make_ramp(['#2C2A4A', '#524A66', '#86778A', '#B9A59E', '#E4CDB0', '#FBEBCC']),
    'fr_fox': pk.make_ramp(['#3E1828', '#8C3420', '#CC5C22', '#F08C36', '#FAC27C', '#FFECC8']),
    'fr_vine': pk.make_ramp(['#1A1226', '#3C2832', '#644840', '#94786A', '#C4AC98', '#ECDCC4']),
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
# ramps drawn in quarter steps
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_snowdusk', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk', 'fr_night',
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


# ---- the fox, drawn looking right, 30 columns wide; column FM stands over the middle of its feet

FM = 14
STILL = ['.........oo......ood..........', '.........dk......dk...........', '.........dk......dk...........', '.........dk......dk...........', '.........dkk.....dkk..........']
STEPS = [['.........ooo.....oo...........', '........ddkk.....dkk..........', '.......dd..k....dd.k..........', '.......d...k....d...k.........', '.......dd..kk...dd..kk........'],
         ['.........oo......ood..........', '.........dk......kd...........', '..........kd.....k.d..........', '..........k......k..d.........', '..........kk.....kk...........']]
AHEAD = ['....................k...k.....',
         '....................kk.kk.....',
         '....................ooooo.....',
         '...................oooooeo....',
         '...................owwwwooonn.',
         '..........ooooooooooowwwww....',
         '.oooo...oooooooooooooww.......',
         'wooooooooooooooooooooww.......',
         'wwooooooooooooooooooow........',
         '.wwoodd..ddddwwwdddoow........']
SNIFF = ['..........oooooooooo..........',
         '.oooo...ooooooooooooo.........',
         'woooooooooooooooooooookk......',
         'wwoooooooooooooooooooookkk....',
         '.wwoodd..ddddwwwddoooooooo....',
         '.........oo......ooowoooeooo..',
         '......................wwwwooo.',
         '.......................wwwwwnn']
LOOK = ['...................k...k......',
        '...................kk.kk......',
        '...................ooooo......',
        '..................oooooeo.....',
        '..........oooooooooowwwooo....',
        '.oooo...ooooooooooooowwwwoonn.',
        'woooooooooooooooooooow.www....',
        'wwooooooooooooooooooow........']
TOUS = ['.................k....k.......',
        '.................kk..kk.......',
        '.................oooooo.......',
        '................oeooooeo......',
        '................wwooooww......',
        '..........ooooooowwooww.......',
        '.oooo...ooooooooooonno........',
        'wooooooooooooooooowwwwo.......',
        'wwooooooooooooooooowwoo.......',
        '.wwoodd..ddddwwwddowwo........']
PAWS = [['.wwoodd..ddddwwwdddoooooookk..', '.........oo......od......kk...', '.........dk......dk...........', '.........dk......dk...........', '.........dkk.....dkk..........'],
        ['.wwoodd..ddddwwwdddoooo.......', '.........oo......od..okk......', '.........dk......dk....kk.....', '.........dk......dk...........', '.........dkk.....dkk..........']]


def over(a, b):
    """Two drawings of one height, the second over the first."""
    return [''.join(q if q != '.' else p for p, q in zip(r, s)) for r, s in zip(a, b)]


def sniff(legs):
    rows = SNIFF + ['.' * 30] * 2
    return over(['.' * 30] * 5 + legs, rows)


POSE = {
    'paw': LOOK + PAWS[0],
    'shake': LOOK + PAWS[1],
    'ahead': AHEAD + STILL,
    'tous': TOUS + STILL,
    'sniff0': sniff(STEPS[0]),
    'sniff1': sniff(STEPS[1]),
    'crouch': ['...................k...k......',
               '...................kk.kk......',
               '...ooo.............ooooo......',
               '.ooooooo..ooooooooooooooeo....',
               'woooooooooooooooooowwwwwooonn.',
               'wwooooooooooooooooooowwwww....',
               '.wwddd.ooodddddwwwddooww......',
               '.......dkkk......dkkk.........',
               '........kkkk......kkkk........'],
    'wiggle': ['ww............................',
               'wwoo..........................',
               '.ooooo..ooooo......k...k......',
               '..oooooooooooooo...kk.kk......',
               '....dddooooooooooooooooo......',
               '.......ooooooooooooooooeo.....',
               '........ooo.ddoooowwwwwooonn..',
               '........ok....ddooowwwww......',
               '........dk......dooww.........',
               '........dk.....dkkk...........',
               '........dkk.....kkkkk.........'],
    'rise': ['......................k...k...',
             '......................kk.kk...',
             '......................ooooo...',
             '....................ooooooeo..',
             '...................ooowwwwooon',
             '.................ooooowwwww...',
             '..............ooooooooww......',
             '...........oooooooooooo..kk...',
             '.........oooooooooooodokk.....',
             '...ooo..oooooooooodd.dkk......',
             '.oooooooooooooddww............',
             'woooooooooood.................',
             'wwood..dooo...................',
             '.ww...dok.....................',
             '.....kk.......................',
             '...kk.........................'],
    'arch': ['...........oooooooo...........',
             '........ooooooooooooo.........',
             '......oooooooooooooooookk.....',
             '.ooooooooooddwwwddoooooookk...',
             'woooooo.ddo......doooooooo....',
             'wwoood...dok.....dkowoooooeo..',
             '.ww.......dkk....dk..wwwwoooo.',
             '............k.....kk..wwwwwonn',
             '...................kk.........'],
    'dive': ['.ww...........................',
             'wwoo..........................',
             '.ooooo..oooo..................',
             '..ooooooooooooo...............',
             '....oooooooooooooo............',
             '......dooooooooooooo..........',
             '.....kkdd.ddooooooooookk......',
             '...kk..kk..dwwoooooooookk.....',
             '..k...k......ddoooooooooo.....',
             '...............ddoowooooeo....',
             '.................okkwwwwooo...',
             '..................dkkwwwwoon..',
             '...................dk..ww.....',
             '....................kk........'],
    'land': ['ww............................',
             'wwoo....ooo...................',
             '..ooooooooooo.................',
             '...oooooooooooo...............',
             '.....ddooooooooooo............',
             '.......oooooooooooo.kk.kk.....',
             '.......ooo.ddoooooooookk......',
             '.......ok....ddooooooooeo.....',
             '.......dk......ddoowwwwooo....',
             '.......dk........okkwwwwonn...',
             '.......dk.........dkk.........',
             '.......dkk..........kkk.......'],
    'away': ['............k...k.............',
             '............kk.kk.............',
             '............ooooo.............',
             '...........ooooooo............',
             '...........ooooooo............',
             '..........ooooooooo...........',
             '..........ooooooooo...........',
             '.........oooooooooo...........',
             '........ooooooooood...........',
             '......oooooooddoood...........',
             '....ooooood..o..oo............',
             '..wwoooo.....k..dk............',
             '..www........k..dk............',
             '.............k...k............',
             '.............kk..kk...........'],
    'toward': ['...........k....k.............',
               '...........kk..kk.............',
               '...........oooooo.............',
               '..........oeooooeo............',
               '..........wwooooww............',
               '...........wwoowwooooo........',
               '............wnnwoooooooooooo..',
               '............owwooooooo.ooooow.',
               '.............oooddoooo...ooww.',
               '.............kk.k..dk.........',
               '.............kk.k..dk.........',
               '.............kk.k..dk.........',
               '.............kkkkk.dkk........'],
}
FINK = dict(o=('fr_fox', 5.0), l=('fr_fox', 6.4), d=('fr_fox', 3.0), w=('fr_whitehorse', 8.0), k=('fr_fox', 0.0), n=('fr_hair', 0.2), e=('fr_hair', 0.0))


def fox(T, pose, x, foot, left=False):
    rows = POSE[pose]
    rows = [''.join('l' if c == 'o' and (j == 0 or rows[j - 1][i] == '.') else c for i, c in enumerate(r)) for j, r in enumerate(rows)]      # the last light along the back
    return T.sprite(rows, x - (29 - FM if left else FM), foot, FINK, flip=left)
# ---- the plan of each version

# back, front: the rows on which the fox's feet stand behind and before the near vine; sky: (row, step); wall lists as (column, row of the top) points
PLAN = {
    True: dict(back=51, front=61, field=39, van=(31, 28), sky=[(0, 0.2), (8, 1.6), (15, 4.0), (21, 6.6), (27, 8.4)],
               inner=[(0, 27), (12, 24), (32, 20), (50, 21), (63, 25)], outer=[(0, 35), (14, 32), (34, 29), (52, 30), (63, 34)], foot=[(0, 42), (20, 37), (40, 35), (63, 40)],
               # middle column, width, row of the top, height of the roof, kind
               castle=[(30, 5, 8, 0, 'square'), (38, 6, 13, 8, 'cone'), (22, 5, 15, 5, 'cone')],
               high=[(3, 7, 19, 8, 'cone'), (13, 5, 20, 0, 'flat'), (53, 9, 15, 10, 'cone'), (45, 4, 18, 4, 'cone'), (28, 6, 18, 3, 'tile')],
               low=[(8, 6, 32, 0, 'flat'), (20, 5, 29, 5, 'cone'), (36, 8, 27, 0, 'flat'), (62, 6, 31, 5, 'tile')],
               window=(51, 19)),
    False: dict(back=53, front=62, field=46, van=(31, 38), sky=[(0, 0.4), (14, 1.6), (25, 3.0), (29, 5.4), (33, 7.6)],
                inner=[(0, 34), (12, 35), (32, 34), (50, 35), (63, 33)], outer=[(0, 41), (14, 40), (34, 39), (52, 39), (63, 41)], foot=[(0, 47), (20, 44), (40, 43), (63, 46)],
                castle=[(25, 4, 30, 0, 'square'), (33, 5, 33, 4, 'cone')],
                high=[(3, 7, 25, 9, 'cone'), (14, 5, 32, 0, 'flat'), (59, 9, 22, 11, 'cone'), (46, 5, 33, 4, 'tile')],
                low=[(9, 6, 38, 0, 'flat'), (22, 5, 37, 4, 'cone'), (38, 7, 36, 0, 'flat'), (52, 5, 38, 3, 'tile')],
                window=(57, 26)),
}


# ---- the old city: two rings of walls, towers with unlike roofs, snow on every ledge

def stone(T, on, base, seed, by=0.7):
    """Dressed stone in courses: a slow change of tone and a few darker joints."""
    s = base + by * (vn(XX / 2.2 + 3 * (YY % 2), YY / 1.4, 1.0, seed) - 0.5) * 2
    T.put(on, 'fr_citystone', whole(s, 2))


def wall(T, top, foot, base, seed):
    """A curtain wall between towers: its walk under snow, a broken row of merlons above, no two the same distance apart."""
    t = np.round(curve(top, XX))
    f = curve(foot, XX) if isinstance(foot, list) else foot
    stone(T, (YY >= t) & (YY <= f), base - 0.07 * (YY - t), seed)
    x = 1 + seed % 3
    i = 0
    while x < N:
        wide = 2 + int(_hash(i, seed, 3) * 2.2)
        if _hash(i, seed, 5) > 0.22:                                        # one in five has gone under the snow
            row = int(np.round(curve(top, x + wide / 2)))
            m = (XX >= x) & (XX < x + wide)
            T.put(m & (YY == row - 1), 'fr_citystone', whole(base - 0.4 + _hash(i, 1, seed), 2))
            T.put(m & (YY == row - 2), 'fr_snowshade', whole(6.4 + 1.2 * _hash(i, 2, seed), 2))
        x += wide + 1 + int(_hash(i, seed, 4) * 2.4)
        i += 1
    drift = vn(XX / 5.0, 0 * XX, 1.0, seed + 9)
    T.put((YY == t) & (drift > 0.42), 'fr_snowshade', whole(5.6 + 1.2 * drift, 2))


def tower(T, x, wide, top, foot, high, kind, base, seed):
    """One tower, round unless 'square': its lit side to the left. kind: a slate 'cone', a low 'tile' roof, 'flat' or 'square' under open sky."""
    x0 = x - wide // 2
    u = (XX - x0 + 0.5) / wide                                              # 0 at the left edge, 1 at the right
    body = (XX >= x0) & (XX < x0 + wide) & (YY >= top) & (YY <= foot)
    turn = np.where(u < 0.62, 0.9, -0.9) if kind == 'square' else 1.5 - 3.6 * np.clip(u, 0, 1) ** 1.3
    stone(T, body, base + turn, seed, 0.45)
    if kind in ('cone', 'tile'):
        T.lift(body & (YY == top), -1.4)                                    # the roof's shade
        mid = x0 + (wide - 1) / 2.0
        lean = 0.5 if wide % 2 == 0 else 0.0
        t = (YY - (top - high) + 0.6) / high                                # 0 at the tip, 1 at the eaves
        half = (wide / 2.0 + 0.6) * np.clip(t, 0, 1) ** 0.92
        roof = (YY < top) & (YY >= top - high) & (np.abs(XX - mid - lean * (t < 0.3)) <= np.maximum(half, 0.5))
        v = (XX - mid) / np.maximum(half, 0.6)                              # -1 left, 1 right
        if kind == 'cone':
            T.put(roof, 'fr_slate', whole(3.6 - 1.0 * v + 0.8 * (vn(XX * 1.0, YY / 1.5, 1.0, seed) - 0.5), 2))
        else:
            T.put(roof, 'fr_timber', whole(3.6 - 0.6 * v, 2))
        line = 0.10 + 0.9 * (vn(0 * XX, YY / 1.6, 1.0, seed + 2) - 0.5) + (0.5 if kind == 'tile' else 0)      # snow lies on the lit side, its edge ragged
        T.put(roof & (v < line), 'fr_snowshade', whole(7.6 - 1.2 * (v + 1), 2))
        T.put(roof & (YY == top - 1) & (v < 0.55), 'fr_snowshade', 7.5)
    else:
        i = 0
        cx = x0 - (kind != 'square')
        T.put((YY == top - 1) & (XX >= cx) & (XX < x0 + wide + (kind != 'square')), 'fr_citystone', whole(base + turn - 0.6, 2))
        while cx < x0 + wide + (kind != 'square'):
            w = [2, 1, 2, 3][(i + seed) % 4]
            on = (XX >= cx) & (XX < min(cx + w, x0 + wide + (kind != 'square')))
            T.put(on & (YY == top - 2), 'fr_citystone', whole(base + turn - 0.2, 2))
            T.put(on & (YY == top - 3), 'fr_snowshade', whole(7.4 - 1.6 * u, 2))
            cx += w + 1
            i += 1
        T.put((YY == top - 1) & (vn(XX / 2.0, 0 * XX, 1.0, seed) > 0.62) & (XX >= x0) & (XX < x0 + wide), 'fr_snowshade', 6.5)


LIT = {True: [(37, 17, 6.4, 2), (3, 22, 6.0, 2), (17, 21, 6.6, 1), (26, 19, 5.8, 1), (42, 23, 6.4, 1), (12, 25, 5.4, 1), (59, 22, 6.2, 1)],
       False: [(2, 29, 6.4, 2), (14, 34, 6.4, 1), (24, 31, 5.8, 1), (46, 34, 6.2, 1), (36, 41, 5.4, 1), (21, 40, 6.0, 1)]}
ROOFS = {True: [(15, 21, 6), (23, 20, 5), (40, 20, 7), (57, 21, 6)], False: [(18, 33, 6), (38, 33, 6), (29, 33, 4)]}


def city(T, art):
    P = PLAN[art]
    inner, outer, foot = P['inner'], P['outer'], P['foot']
    for i, (x, w, top, high, kind) in enumerate(P['castle']):
        tower(T, x, w, top, 40, high, kind, 3.9, 11 + i)
    for i, (x, y, w) in enumerate(ROOFS[art]):                              # house roofs behind the inner wall, under snow
        d = YY - y + 2
        T.put((d >= 0) & (YY <= y + 3) & (XX >= x - w / 2 - d) & (XX <= x + w / 2 + d), 'fr_snowshade', whole(6.2 - 0.5 * d - 0.05 * (XX - x), 2))
        T.put(box(x - w // 2 - 1, y + 1, x + w // 2 + 1, y + 6), 'fr_citystone', 2.5)
    wall(T, inner, 40 if art else 45, 4.4, 4)
    for i, (x, w, top, high, kind) in enumerate(P['high']):
        tower(T, x, w, top, 34 if art else 42, high, kind, 4.6, 21 + i)
    t = curve(outer, XX)
    T.put((YY >= t - 4) & (YY < t), 'fr_snowshade', whole(np.clip(4.2 + 0.5 * (YY - t + 4), 0, 10), 2))      # snow in the lists, the walk between the two rings
    wall(T, outer, [(x, y + 2) for x, y in foot], 5.2, 8)
    for i, (x, w, top, high, kind) in enumerate(P['low']):
        tower(T, x, w, top, int(curve(foot, x)) + 2, high, kind, 5.4, 31 + i)
    for x, y, s, tall in LIT[art]:
        for j in range(tall):
            T.dot(x, y + j, 'fr_window', s - 0.8 * j)


def hill(T, art):
    """The slope below the walls: one smooth sheet of blue snow, paler where it faces the gap in the cloud, with a few dark bushes."""
    P = PLAN[art]
    f = curve(P['foot'], XX) + 0.8 * np.sin(XX / 5.0)
    T.put(YY > f, 'fr_snowshade', whole(np.interp(YY, [30, 38, 46, 54, 63], [5.0, 4.75, 4.25, 4.0, 3.6]) + 1.0 * (vn(XX / 14.0, YY / 7.0, 1.0, 6) - 0.5), 4))


# ---- the vines: old bushes without wires, a short twisted stem and two or three arms of unlike length; s snow

VINES = [['.a..a', '.ab.b', '..bab', '..bb.', '..b..'], ['a..a.', 'ba.b.', '.bb..', '.bb..', '.b...'], ['...a.', 'aa.b.', '.bbb.', '..b..', '..bb.']]
SMALL = [['a.a', '.bb', '.b.'], ['a..', 'bba', '.b.'], ['..a', 'ab.', '.b.']]
TINY = [['a.', '.b'], ['.a', 'b.'], ['a..', 'bba']]
NEARVINE = ['..........a..',
            '.a.......ab..',
            '.ab......b...',
            '..b...a.bb...',
            '..bb..b.b..a.',
            '...bb.bbb.bb.',
            '.a..bbbbsbb..',
            '.bb.sbbbbb...',
            '..bbbbb......',
            '...cbb.......',
            '...cbbb......',
            '....cbb......',
            '...ccbbb.....']
VINK = dict(a=('fr_vine', 4.0), b=('fr_vine', 2.4), c=('fr_vine', 4.6), s=('fr_snowshade', 7.4))


def field(T, art):
    """Rows of old vines that run up to the walls: each row a shallow furrow in the snow with bushes along it, smaller and closer the farther they stand."""
    P = PLAN[art]
    vx, vy = P['van']
    top = P['field']
    for n, slope in enumerate((-6.6, -4.7, -3.3, -2.1, -1.0, 0.8, 1.9, 3.1, 4.4, 6.0) if art else (-7.0, -5.6, -4.5, -3.6, -2.8, -2.0, -1.2, 0.6, 1.3, 2.0, 2.8, 3.7, 4.8, 6.2)):
        x = vx + slope * (YY - vy)
        d = YY - top
        T.lift((np.abs(XX - x - 0.6) < 0.5) & (d >= 0) & (YY < P['back'] - 1) & (YY > curve(P['foot'], XX) + 1), -0.8)
        for i, y in enumerate((-4, -2, 0, 2, 5, 8, 11)):
            y = top + y + (n % 2 if i > 3 else 0)
            q = vx + slope * (y - vy)
            if (VINE - 7 < q < VINE + 8 and y > P['back'] - 9) or ((6 if art else -9) < q < 18 and y > P['back'] - (8 if art else 7)):      # none right behind the near vine, nor behind the fox's face where it turns
                continue
            if y <= curve(P['foot'], q) + 1 or not -2 < q < N + 2 or (y > P['back'] - (7 if q > 48 else 4) and 4 < q < 64):      # none where the fox goes round
                continue
            rows = (TINY, TINY, TINY, SMALL, SMALL, SMALL, VINES)[i][(n * 2 + i) % 3]
            ink = {k: (r, v + (1.6, 1.3, 1.0, 0.7, 0.4, 0.2, 0)[i]) for k, (r, v) in VINK.items() if k != 's'}
            T.sprite(rows, q - len(rows[0]) / 2, y, ink, flip=(n + i) % 2 == 1)
            if i > 2:
                j = next(c for c, ch in enumerate(rows[0]) if ch == 'a')
                T.dot(round(q - len(rows[0]) / 2) + (len(rows[0]) - 1 - j if (n + i) % 2 == 1 else j), y - len(rows), 'fr_snowshade', 7.0)      # a cap of snow on one arm


VINE = 32                                                                   # column of the near vine


def nearvine(T, art):
    P = PLAN[art]
    y = (P['back'] + P['front']) // 2
    T.put((((XX - VINE) / 6.0) ** 2 + ((YY - y - 0.4) / 1.6) ** 2 < 1), 'fr_snowshade', 3.2)       # its foot in a hollow
    T.sprite(NEARVINE, VINE - 6, y, VINK)


# ---- what the fox leaves behind it: single prints in one line, evenly spaced, and the dent in which it landed

def trail(art):
    """(column, row, pose in which it is trodden, near), in the order in which they are trodden; between the last one and the dent it has jumped, and there are none."""
    b, f = PLAN[art]['back'], PLAN[art]['front']
    out = [(58, f - 1, 6, 1), (60, f - 4, 7, 1), (58, f - 7, 7, 0)]
    out += [(x, b, 8 + (50 - x) // 4 if x < 50 else 8, 0) for x in range(53, 12, -5)]
    return out + [(9, b + 2, 16, 0), (7, b + 5, 16, 1), (10, f - 1, 17, 1), (14, f, 17, 1), (19, f, 18, 1)]


def prints(T, art, p):
    for x, y, laid, near in trail(art):
        age = (p - laid) % BEATS
        s = 1.0 - 0.5 * age / (BEATS - 1)                                   # snow falls into them, and the fox treads them again
        T.lift(box(x, y, x + 1, y), -2.7 * s)
        if near:
            T.lift(box(x, y + 1, x + 1, y + 1), -1.0 * s)
        T.lift(box(x, y - 1, x + 1, y - 1), 0.5 * s)
    f = PLAN[art]['front']
    s = 1.0 - 0.45 * ((p - 27) % BEATS) / (BEATS - 1)
    d = ((XX - 51.5) / 5.4) ** 2 + ((YY - f - 0.2) / 2.0) ** 2
    T.lift((d < 1.0) & (vn(XX, YY, 1.7, 4) > 0.2), -2.0 * s)
    T.lift((d >= 1.0) & (d < 1.75) & (_hash(XX, YY, 7) > 0.45), 1.0 * s)


def bits(T, art, p):
    """Snow that flies: off a shaken paw, from under the hind feet at the leap, and up from the dent at the landing."""
    f = PLAN[art]['front']
    for x, up, s in {1: ((63, 5, 7.4), (61, 3, 6.6)), 3: ((62, 6, 7.4), (63, 4, 6.6)), 31: ((63, 4, 7.4), (61, 2, 6.6)), 24: ((9, 1, 6.6), (7, 2, 7.0), (12, 2, 6.2)), 25: ((6, 1, 6.2),),
                     27: ((55, 5, 7.2), (58, 7, 7.6), (62, 5, 7.2), (63, 2, 6.6), (46, 2, 6.4), (60, 4, 6.8)), 28: ((57, 3, 6.4), (63, 1, 6.2), (61, 1, 6.6))}.get(p, ()):
        T.dot(x, f - up, 'fr_snowshade', s)


# ---- high up: shutters open, a lamp's light, somebody holds a hand out to the flakes

def window(T, art, p):
    x, y = PLAN[art]['window']
    wood = ('fr_shutter_green', 4.0)
    T.lift(box(x, y - 1, x + 3, y - 1), -1.2)
    T.put(box(x, y + 5, x + 3, y + 5), 'fr_snowshade', 7.0)                 # snow on the sill
    if p < 6 or p > 28:
        T.put(box(x, y, x + 3, y + 4), *wood)
        T.put(box(x + 2, y, x + 2, y + 4), wood[0], 2.6)
        return
    half = p in (6, 28)
    T.put(box(x, y, x + 3, y + 4), 'fr_window', whole(np.interp(YY, [y, y + 4], [6.4, 5.0]), 2))
    if half:
        T.put(box(x, y, x, y + 4) | box(x + 3, y, x + 3, y + 4), *wood)
        return
    T.put(box(x - 1, y, x - 1, y + 4) | box(x + 4, y, x + 4, y + 4), *wood)
    if 8 <= p <= 26:                                                        # dark hair, a brown face turned to the flakes, a teal sleeve
        T.put(box(x + 1, y, x + 2, y + 1), 'fr_hair', 1.0)
        T.put(box(x + 1, y + 1, x + 1, y + 2) | box(x + 2, y + 2, x + 2, y + 2), 'fr_skin', 3.2)
        T.put(box(x + 1, y + 3, x + 3, y + 4) | box(x, y + 4, x, y + 4), 'fr_cloth_teal', 3.6)
    if 9 <= p <= 25:
        T.put(box(x - 1, y + 3, x, y + 3), 'fr_cloth_teal', 4.4)
        far = 2 if 10 <= p <= 24 else 1
        T.dot(x - far, y + 3, 'fr_skin', 5.0)
        if 14 <= p <= 23:
            T.dot(x - 2, y + 2, 'fr_snow', 7.0)                             # a flake lies in the hand


# ---- the snowfall

def flakes(im, art, p, front, keep):
    """Slow single flakes that appear out of the dusk, sink and are gone again; none in the clock's box on the face, none on the fox or at the window."""
    n = 13 if front else 15
    for i in range(n):
        a, b, c = _hash(i, 1, 41 + front), _hash(i, 2, 41 + front), _hash(i, 3, 41 + front)
        age = (p + int(c * BEATS)) % BEATS
        x = (i + 0.2 + 0.6 * a) * N / n
        y = int(b * 60) - 10 + (age if front else age // 2)
        x = int(round(x + (1.6 if front else 0.9) * np.sin(2 * np.pi * (age / BEATS + a))))
        s = (0.85 if front else 0.55) * min(1.0, 1.35 * np.sin(np.pi * (age + 0.5) / BEATS))
        if 0 <= x < N and 0 <= y < N and not keep[y, x] and (art or not (9 <= x <= 55 and y < 29)):
            im[y, x] = im[y, x] * (1 - s) + colours('fr_snow', np.full(1, 6.5 if front else 5.0))[0] * s
# ---- the story, pose by pose: (drawing, column, how far back 0 front to 1 back, looks left, rows off the ground)

ACT = {0: ('paw', 48, 0, 0, 0), 1: ('shake', 48, 0, 0, 0), 2: ('paw', 48, 0, 0, 0), 3: ('shake', 48, 0, 0, 0), 4: ('ahead', 48, 0, 0, 0), 5: ('ahead', 48, 0, 0, 0), 6: ('sniff1', 49, 0, 0, 0),
       7: ('away', 51, .45, 1, 0), 8: ('sniff0', 47, 1, 1, 0), 9: ('sniff1', 43, 1, 1, 0), 10: ('sniff0', 39, 1, 1, 0), 11: ('sniff1', 35, 1, 1, 0), 12: ('sniff0', 31, 1, 1, 0), 13: ('sniff1', 27, 1, 1, 0),
       14: ('sniff0', 23, 1, 1, 0), 15: ('sniff1', 19, 1, 1, 0), 16: ('toward', 12, .5, 0, 0), 17: ('sniff0', 9, 0, 0, 0), 18: ('sniff1', 10, 0, 0, 0), 19: ('ahead', 10, 0, 0, 0), 20: ('ahead', 10, 0, 0, 0), 21: ('crouch', 10, 0, 0, 0),
       22: ('wiggle', 10, 0, 0, 0), 23: ('crouch', 10, 0, 0, 0), 24: ('rise', 22, 0, 0, 5), 25: ('arch', 31, 0, 0, 11), 26: ('dive', 41, 0, 0, 5), 27: ('land', 46, 0, 0, 0), 28: ('land', 46, 0, 0, 0), 29: ('sniff1', 47, 0, 0, 0), 30: ('tous', 48, 0, 0, 0), 31: ('shake', 48, 0, 0, 0)}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'fr_snowdusk', whole(sky_steps(P['sky'], YY), 4))
    city(T, art)
    hill(T, art)
    field(T, art)
    pose, x, back, left, up = ACT[p]
    foot = int(round(P['front'] + (P['back'] - P['front']) * back)) - up
    window(T, art, p)
    prints(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    a, b = P['window']
    B = Tones()
    if back > 0.45:
        on = fox(B, pose, x, foot, left)
    nearvine(B, art)
    if back <= 0.45:
        on = fox(B, pose, x, foot, left)
    bits(B, art, p)
    keep = on | shifted(on, 1, 0) | shifted(on, -1, 0) | box(a - 4, b - 1, a + 5, b + 6)
    flakes(im, art, p, False, keep)
    B.lay(im)
    flakes(im, art, p, True, keep)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'snowfall')


if __name__ == '__main__':
    skies = {'snow cloud at dusk': [(y, pk.shade('fr_snowdusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
