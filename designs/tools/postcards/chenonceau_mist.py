"""chenonceau-mist: a white castle on five arches in gold morning mist, a flat boat that drifts at the end of its line, and a heron that takes it for the ferry; France, on a 64x64 LED panel.

The picture. We stand on the right bank of the Cher, downstream of the castle of Chenonceau, low over still green water. The main block stands near us at the left: steep slate roofs, tall chimneys, a slim round turret at each corner, the old mill's pier under it. From it the long gallery runs away over the river on its arches, floor over floor of windows and a row of dormers under a slate roof,
paler and paler, until its far end is lost in the light. Mist lies along the water in thin banks. In front a heron stands on a mooring post, and a flat tarred boat lies at the end of a slack line, its pole shipped, somebody in a red jacket sitting in it with their head back, looking up at the castle.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The boat drifts in by itself and its bow bumps the post. The heron considers it, puts one foot across, then the other, turns round and stands in the bow, very upright, as passengers do. The boat drifts off again. The one in the red jacket brings their eyes down from the roofs, and there is a heron. The heron looks back over its shoulder.
Nobody moves. Then the heron turns to the castle and lifts its bill, the other lifts their chin, and both look at the castle together. The boat comes back to the post, the heron steps off as if it had arrived somewhere, and a hand goes up to wave it goodbye. It turns round on its post and waits for the next one.

How the loop closes. The boat is tied: a line runs from its stern to a stake in the sedge at the right. A slow eddy below the piers carries the bow in until the line is taut, and the line's pull sends it back. Two such swings, seven columns out and back and six out and back, fill the loop; the heron rides the first, and the second is the empty boat that comes in again at frame 0. Heron, boat and rider
are in view the whole time and end in the column and the drawing they began in. Mist and ripples slide by whole repeats.

The face. The castle is drawn a second time by hand at about seven tenths of the size, its waterline eleven rows lower; its ridge stays under row 26 beside the clock and only the chimneys at the left edge rise to row 23. Clock and date stand on plain mist with the dark text pair, and nothing moves above row 28. Boat, rider and heron are the same drawings, four rows lower.

Facts, from written sources (the Wikipedia articles on the castle in English and French, on the Cher and on the grey heron, the Touraine tourist board's pages on boat trips, the festival de Loire's leaflet on boats, a boater's journal on herons). The main block was built from 1514 to 1522 on the piers of a mill, the bridge from 1556 to 1559, the gallery on it from 1570 to 1576: 60 m long, 6 m wide,
two floors, five arches, 18 windows. Boats take visitors under the arches. The Cher runs west here, to the Loire below Tours. The smallest of the flat-bottomed boats of the Loire, the futreau, served mainly to cross from one bank to the other. Grey herons stand 0.85 to 1 m tall, and where they are used to people they let boats pass close by and perch on moored ones.

Sizes. The gallery is about 1 px to the metre at its near end and 0.7 at the far one, the main block 1.1; on the face 0.75. The heron is 16 px hunched and 21 at full stretch, about 20 px to the metre; the rider, seated, is 17 px over the floor of the boat, about 14 to the metre. The boat is 35 px, 2.5 m at the rider's scale: half as long as a real one of its kind, so that it is whole.

Where it departs from them. The tame heron, the rider, the posts, the eddy and the line are invented. So is the ride: herons do perch on boats, but none is known to go out and come back. The terraces, the older round tower and the bank in front of the main block are left out, the roofs simplified, the windows fewer. Finials and spires are plain points. The morning sun would stand behind the castle from
here; the mist is shown lit through and lights the near walls too.

New here: the ramps fr_goldmist, fr_oldstone and fr_heron; `heron` with HERON, `rower` with HEAD, TORSO and WAVE, `boat`, `hull`, `rope`, `gallery` with GALLERY, `castle` with BLOCK, `veil`, `mist` with BANKS, `water`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chenonceau-mist'
FRAMES, SPEED = 48, 200
META = {"title": "Chenonceau", "category": "creative",
        "description": "A white castle crosses its river on five arches in pale gold morning mist, and a heron on a mooring post takes a drifting boat for the ferry. "
                       "#castle #heron #pixelart"}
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
    'fr_goldmist': pk.make_ramp(['#68708A', '#928C90', '#BEA684', '#DFC484', '#F2DEA6', '#FFF4D4']),
    'fr_oldstone': pk.make_ramp(['#454C68', '#70728A', '#9C98A4', '#C8BEB6', '#EADFC8', '#FFF6E2']),
    'fr_heron': pk.make_ramp(['#141824', '#3C485C', '#64748A', '#92A0AE', '#C8CED0', '#FAF6EC']),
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
FINE = ('fr_rosedusk', 'fr_lagoon', 'fr_pearl', 'fr_mist', 'fr_stormsea', 'fr_spray', 'fr_mediterranean', 'fr_greenwater', 'fr_goldmist', 'fr_oldstone', 'fr_sunrise', 'fr_slatecloud', 'fr_dusk',
        'fr_night', 'fr_bluehour', 'fr_morning', 'fr_late', 'fr_overcast', 'fr_river', 'fr_blackwater', 'fr_ice', 'fr_foam', 'fr_citywater', 'fr_snow', 'fr_snowshade', 'fr_nightsnow', 'fr_lampsnow')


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


# ---- the heron, drawn looking right; each drawing comes with the column of its (rear) standing foot

HERON_INK = {'w': ('fr_heron', 9.4), 's': ('fr_heron', 7.4), 'k': ('fr_heron', 0.0), 'e': ('fr_paint_yellow', 8.0), 'y': ('fr_paint_yellow', 5.0), 'Y': ('fr_paint_yellow', 3.4),
             'g': ('fr_heron', 6.4), 'G': ('fr_heron', 5.0), 'd': ('fr_heron', 3.2), 'D': ('fr_heron', 1.6), 'l': ('fr_timber', 5.5), 'L': ('fr_timber', 4.0)}

HERON = {
    # hunched on its post, the neck folded
    'wait': (4, ['.......www.....',
                 '...kkkkewyyyyy.',
                 '..k...wwwyyy...',
                 '......wws......',
                 '.....wws.......',
                 '....gwws.......',
                 '...ggGwws......',
                 '..ggGGGws......',
                 '..gGGGGdk......',
                 '.gGGGGdd.......',
                 '.GGGddd........',
                 'DDddl.L........',
                 'D...l.L........',
                 '....l.L........',
                 '....l.L........',
                 '....ll.LL......']),
    # one foot off the ground, leaning out
    'lift': (4, ['.........www.....',
                 '.....kkkkewyyyyy.',
                 '....k...wwwyyy...',
                 '.......wws.......',
                 '......wws........',
                 '.....gwws........',
                 '...gggGwws.......',
                 '..gGGGGww........',
                 '.gGGGGddk........',
                 '.GGGGddd.........',
                 'DDdddd.L.........',
                 'D...l..LLL.......',
                 '....l....L.......',
                 '....l....LL......',
                 '....l............',
                 '....ll...........']),
    # astride: one foot here, one there
    'step': (2, ['...........www.....',
                 '.......kkkkewyyyyy.',
                 '......k...wwwyyy...',
                 '.........wws.......',
                 '........wws........',
                 '.......gwws........',
                 '.....gggGwws.......',
                 '....gGGGGww........',
                 '...gGGGGddk........',
                 '...GGGGddd.........',
                 '..DDdddddL.........',
                 '..D..l...L.........',
                 '....l.....L........',
                 '...l......L........',
                 '...l.......L.......',
                 '..ll.......LL......']),
    # very upright
    'tall': (5, ['.......www.....',
                 '...kkkkewyyyyy.',
                 '..k...wwwyyy...',
                 '......wws......',
                 '......ws.......',
                 '......ws.......',
                 '......wws......',
                 '.......ws......',
                 '......wsk......',
                 '.....gws.......',
                 '....ggwsw......',
                 '...ggGGww......',
                 '..gGGGGwk......',
                 '..gGGGGd.......',
                 '..GGGGdd.......',
                 '..GGddd........',
                 '..Ddd.L........',
                 '..D..lL........',
                 '.....l.L.......',
                 '.....l.L.......',
                 '.....ll.LL.....']),
    # the same body, the head turned round
    'back': (5, ['.....www.......',
                 '.yyyyyewkkk....',
                 '...yyywww..k...',
                 '......sww......',
                 '......ws.......',
                 '......ws.......',
                 '......wws......',
                 '.......ws......',
                 '......wsk......',
                 '.....gws.......',
                 '....ggwsw......',
                 '...ggGGww......',
                 '..gGGGGwk......',
                 '..gGGGGd.......',
                 '..GGGGdd.......',
                 '..GGddd........',
                 '..Ddd.L........',
                 '..D..lL........',
                 '.....l.L.......',
                 '.....l.L.......',
                 '.....ll.LL.....']),
    # looking up
    'up': (5, ['............yy.',
               '.......wwwyyY..',
               '......wewyY....',
               '....kkkwww.....',
               '...k..wws......',
               '......ws.......',
               '......wws......',
               '.......ws......',
               '......wsk......',
               '.....gws.......',
               '....ggwsw......',
               '...ggGGww......',
               '..gGGGGwk......',
               '..gGGGGd.......',
               '..GGGGdd.......',
               '..GGddd........',
               '..Ddd.L........',
               '..D..lL........',
               '.....l.L.......',
               '.....l.L.......',
               '.....ll.LL.....']),
}


def heron(T, kind, foot_x, foot_y, look=1):
    """The bird with its (rear) foot at a column and row; look 1 to the right, -1 to the left."""
    at, rows = HERON[kind]
    w = max(map(len, rows))
    rows = [r.ljust(w, '.') for r in rows]
    return T.sprite(rows, foot_x - (at if look > 0 else w - 1 - at), foot_y, HERON_INK, flip=look < 0)


# ---- the one in the boat, drawn looking left (towards the bow)

INK = {'h': ('fr_hair', 1.0), 'H': ('fr_hair', 2.6), 'F': ('fr_skin', 5.6), 'S': ('fr_skin', 4.7), 'a': ('fr_skin', 3.7), 'n': ('fr_skin', 5.9), 'm': ('fr_skin', 3.0), 'e': ('fr_hair', 0.0),
       'c': ('fr_paint_blue', 7.4), 'C': ('fr_paint_blue', 6.0), 'j': ('fr_cloth_red', 5.6), 'J': ('fr_cloth_red', 3.9), 'i': ('fr_cloth_red', 6.8), 'u': ('fr_paint_blue', 7.4),
       't': ('fr_denim', 3.2), 'T': ('fr_denim', 2.2), 'b': ('fr_paint_blue', 6.0)}

HEAD = {
    'up': ['....hHhhh....',
           '...FFhhHhhh..',
           '..FeSShhhhh..',
           '.nFSSSahHhh..',
           '..FSSSShhh...',
           '..mSSSS.h....',
           '...SSSa......'],
    'level': ['...hhHhhh....',
              '..hhhhhHhh...',
              '..FFSShhhhh..',
              '..FeSSahhHh..',
              '.nFSSSShhhh..',
              '..mSSSShhh...'],
}
TORSO = ['...cccccccc..',
         '..ccCccccCc..',
         '..iijjjjjJj..',
         '.iijJjjjjjJ..',
         '.ijJjjjjjjJ..',
         '.ijJjjjjjjJ..',
         'uijJjjjjjjJ..',
         'SuJJJjjjjjJ..',
         'tttttjjjjjJ..',
         'TTTTTTJJJJJ..',
         'TTTTTTJJJJJ..']
WAVE = [('F', -4, -1), ('F', -3, -1), ('S', -4, 0), ('S', -3, 0), ('S', -4, 1), ('S', -3, 1), ('u', -3, 2), ('u', -2, 2), ('i', -2, 3), ('i', -1, 3), ('i', -1, 4), ('j', 0, 4), ('i', 0, 5), ('j', 1, 5), ('J', 0, 6), ('j', 1, 6), ('j', 2, 6)]


def rower(T, x, y, look, wave=0, lean=0):
    """Seated, the lowest row at y; `lean` moves head and shoulders by whole columns."""
    T.sprite(TORSO, x, y, INK)
    top = y - len(TORSO)
    if lean:
        T.sprite(TORSO[:4], x + lean, y - len(TORSO) + 4, INK)
    T.sprite(HEAD[look], x + lean, top, INK)                               # looking up, the head stands a row higher on the neck
    if wave:
        for c, i, j in WAVE:
            T.dot(x + i, top - 2 + j + (2 - wave if j < 5 else 0), *INK[c])


# ---- the flat boat, its bow to the left

LONG = 35


def boat(T, x, r):
    """What lies behind the one in the boat: the far side and the dark inside. x: the bow's tip, r: the row of the rail."""
    T.put(box(x + 9, r - 2, x + 32, r - 2), 'fr_timber', 4.6)
    T.put(box(x + 9, r - 1, x + 33, r), 'fr_timber', 1.4)


def hull(T, x, r):
    """The near side: a raised, slanting bow with a small foredeck, tarred strakes, a pale rail."""
    lx = XX - x
    top = np.where(lx <= 8, r - 2, np.where(lx <= 10, r - 1, np.where(lx >= 32, r - 1, r)))
    low = np.minimum(r + 5, np.floor(r - 1 + 0.8 * lx))
    low = np.where(lx >= 34, r + 4, low)
    on = (lx >= 0) & (lx < LONG) & (YY >= top) & (YY <= low)
    d = YY - top
    T.put(on, 'fr_timber', np.where(d == 0, 7.4, np.where(d == 1, 2.6, np.where(d == 3, 4.0, 3.2))) - 0.8 * (YY >= r + 4))
    return on
# ---- the plan of each version

# line: the row of the castle's waterline; rail: the row of the boat's rail; at: the boat's bow when it touches the post
PLAN = {
    True: dict(line=33, rail=52, at=13, sky=[(0, 2.4), (12, 3.8), (24, 5.0), (33, 5.8)], glow=(48, 15, 30, 1.6)),
    False: dict(line=44, rail=56, at=13, sky=[(0, 2.2), (24, 3.6), (34, 4.8), (44, 5.6)], glow=(50, 34, 24, 0.9)),
}

# the main block, drawn by hand for each version: D, R, r slate from shade to light; L, S, s stone from light to shade; w, W panes; C, c chimneys; B, b the old mill piers; v their vault
BLOCK = {True: ['.......cC..............',
                '.......cC.....cC.......',
                '.......cC.....cC.......',
                '.D.....cCRRRRRcC....D..',
                '.D....RcCRRRRRcCR...D..',
                '.Dr...RcCRRLRRcCRR..Dr.',
                '.Dr..RRRRRLLLRRRRR..Dr.',
                'DDr..RRRRRLwLRRRRRR.DDr',
                'DDr.RRRRRRLwLRRRRRR.DDr',
                'DDrrRRRRRRLwLRRRLRRDDrr',
                'DDrrRRRRRRLLLRRRwRRDDrr',
                'sSSLssssssssssssssssSSL',
                'sSSLSSSSSSSSSSSSSSSsSSL',
                'sSSLSSwwSSSwwSSSSwSsSSL',
                'sSwLSSwwSSSwwSSSSwSsSwL',
                'sSwLSSwwSSSwwSSSSwSsSwL',
                'sSSLSSSSSSSSSSSSSSSsSSL',
                'sssssssssssssssssssssss',
                'sSSLSSSSSSSSSSSSSSSsSSL',
                'sSSLSSwwSSSwwSSSSwSsSwL',
                'sSSLSSwwSSSwwSSSSwSsSwL',
                '.sSLSSwwSSSwwSSSSwSsSL.',
                '..sSSSSSSSSSSSSSSSSss..',
                'bbbbbbbbbbbbbbbbbbbbbbb',
                'bBBBBvvBBBBBBBBBBBBBBBB',
                'bBBBvvvvBBBBBBBBBBBBBBB',
                'bBBBvvvvBBBBBBBBBBBBBBB',
                'bBBBvvvvBBBBBBBBBBBBBBB',
                'bBBBvvvvBBBBBBBBBBBBBBB',
                'bbBBvvvvBBBBBBBBBBBBBBB',
                'bbBBvvvvBBBBBBBBBBBBBBB'],
         False: ['...cC.........',
                 '...cC...cC....',
                 '...cC...cC....',
                 '...cCRRRcC..cC',
                 'D..cCRRRcCR.cC',
                 'D.DDRRLRRRRRcC',
                 'DRDDRLwLRRRRDR',
                 'DRDRRLwLRRLRDR',
                 'DRDRRLLLRRwRDR',
                 'sssSSSSSSSSSss',
                 'sLsSwSSSwSSwSL',
                 'sLsSwSSSwSSwSL',
                 'ssssssssssssss',
                 'sLsSwSSSwSSwSL',
                 '.LsSwSSSwSSwS.',
                 '..sSSSSSSSSS..',
                 'bbbbbbbbbbbbbb',
                 'bBBvvBBBBBBBBB',
                 'bBvvvBBBBBBBBB',
                 'bBvvvBBBBBBBBB',
                 'bBvvvBBBBBBBBB']}
STONE = {'D': ('fr_slate', 3.2), 'R': ('fr_slate', 4.4), 'r': ('fr_slate', 5.4), 'L': ('fr_oldstone', 7.2), 'S': ('fr_oldstone', 5.6), 's': ('fr_oldstone', 4.0),
         'w': ('fr_slate', 2.6), 'W': ('fr_slate', 4.0), 'C': ('fr_oldstone', 6.6), 'c': ('fr_oldstone', 3.6), 'B': ('fr_oldstone', 4.6), 'b': ('fr_oldstone', 3.4), 'v': ('fr_slate', 3.2)}

# the gallery: first column; rows above the waterline at that column and at column 63 for ridge, eaves, the band between the floors and the floor over the arches; the arches (first and last column, crown)
GALLERY = {
    True: dict(x=23, ridge=(24, 17), eaves=(19, 13.4), band=(14, 10), floor=(10, 7.4),
               arch=[(25, 29, 8), (33, 38, 8), (42, 46, 7), (50, 54, 7), (58, 61, 6)]),
    False: dict(x=14, ridge=(16, 11.4), eaves=(12.4, 9), band=(9, 6.6), floor=(6.6, 5),
                arch=[(16, 19, 5), (23, 27, 5), (31, 35, 5), (39, 42, 4), (46, 48, 4)]),
}


def gallery(T, art):
    P, G = PLAN[art], GALLERY[art]
    W, x0 = P['line'], G['x']
    h = W - YY                                                              # 1 on the row just above the water
    ln = {k: np.round(np.interp(XX, [x0, 63], G[k])) for k in ('ridge', 'eaves', 'band', 'floor')}
    on = (XX >= x0) & (h >= 1)
    T.put(on & (h <= ln['ridge']) & (h > ln['eaves']), 'fr_slate', 5.0 - 0.8 * (h == ln['eaves'] + 1))
    T.put(on & (h <= ln['eaves']), 'fr_oldstone', 5.8)
    T.put(on & (h == ln['eaves']), 'fr_oldstone', 7.4)
    T.put(on & (h == ln['band']), 'fr_oldstone', 4.4)
    T.put(on & (h <= ln['floor']), 'fr_oldstone', 5.6)
    T.put(on & (h == ln['floor']), 'fr_oldstone', 4.4)
    cols = []
    for a, b, crown in G['arch']:                                           # through each arch the misty far water shows; the vault's far side stands in it at the right
        half = (b - a + 1) / 2
        cut = np.where(crown - h == 0, 2 if b - a > 4 else 1, np.where((crown - h == 1) & (b - a > 4), 1, 0))      # a round head: its top rows are narrower
        o = (h >= 1) & (h <= crown) & (XX >= a + cut) & (XX <= b - cut)
        T.put(o, 'fr_goldmist', np.where(h <= 1, 2.0, 0.0))
        T.put(o & (XX > b - max(1, round(half * 0.55))), 'fr_slate', 3.2)
        T.put(o & ~shifted(o, 0, 1), 'fr_slate', 2.4)
        cols.append((a, b))
    piers = [(b + 1, a2 - 1) for (_, b), (a2, _) in zip(cols, cols[1:])]
    for a, b in piers:                                                      # the cutwaters: a lit and a shaded face, up to the floor
        m = (a + b) // 2
        T.lift((XX >= a) & (XX <= m) & (h >= 1) & (h < ln['floor']), -1.4)
        T.lift((XX > m) & (XX <= b) & (h >= 1) & (h < ln['floor']), 1.4)
    for i, x in enumerate([(a + b) // 2 for a, b in sorted(cols + piers)]):
        for lo, hi, most in (('floor', 'band', 3), ('band', 'eaves', 3)):
            base = ln[lo][0, x] + 2
            tall = max(1, min(most - (0 if art else 1) - (hi == 'eaves') * (i % 2), ln[hi][0, x] - base))
            T.put((XX == x) & (h >= base) & (h < base + tall), 'fr_slate', 2.8)
        if i % 2 == 0:                                                      # a dormer over every arch
            e = ln['eaves'][0, x]
            T.put((XX >= x - 1) & (XX <= x + (1 if art else 0)) & (h > e) & (h <= e + 2), 'fr_oldstone', 7.0)
            T.put((XX == x) & (h == e + 1), 'fr_slate', 2.8)


def castle(T, art):
    W = PLAN[art]['line']
    gallery(T, art)
    T.sprite(BLOCK[art], 0, W - 1, STONE)


def veil(im, a, step):
    """Mist over what is painted: a is how much of it covers each pixel, step its tone."""
    a = whole(np.clip(a, 0, 1), 12)[..., None]
    im[:] = im * (1 - a) + colours('fr_goldmist', whole(np.broadcast_to(step, (N, N)), 4)) * a


def sky(art):
    P = PLAN[art]
    s = sky_steps(P['sky'], YY)
    x, y, reach, by = P['glow']
    s = s + by * np.clip(1 - np.hypot(XX - x, 1.3 * (YY - y)) / reach, 0, 1)
    return whole(s, 4)


def still(art):
    """Sky, far bank, castle and its image: nothing here moves."""
    P = PLAN[art]
    W = P['line']
    im = colours('fr_goldmist', sky(art))
    k = 1.0 if art else 0.7
    tree = W - k * (8 + 5 * vn(XX, 0 * XX, 7, 3) + 3 * vn(XX, 0 * XX, 2.6, 5))
    on = (YY >= tree) & (YY < W)                                            # the wooded left bank, far behind the arches
    a = np.where(on, 0.5, 0)[..., None]
    im = im * (1 - a) + colours('fr_goldmist', np.full((N, N), 0.6)) * a
    T = Tones()
    castle(T, art)
    T.lay(im)
    veil(im, np.where(YY < W, np.interp(XX, [0, 20, 40, 63], [0.06, 0.10, 0.26, 0.68]), 0), 5.0)
    veil(im, np.where(YY < W, np.interp(W - YY, [0, 2 * k, 7 * k, 13 * k], [0.22, 0.12, 0.04, 0]), 0), 4.6)
    return im


def water(im, art, p):
    P = PLAN[art]
    W = P['line']
    q = p / BEATS
    d = YY - W
    end = N - W
    n = pvn(XX / 8.0 + 8 * q * (1 - 2 * (YY % 2)), YY * 1.0, 8, 3) - 0.5
    base = np.interp(d / end, [0, 0.15, 0.4, 1], [5.6, 4.8, 3.6, 2.3]) + 1.3 * n
    sea = colours('fr_greenwater', whole(base, 2))
    gold = np.interp(d / end, [0, 0.3, 0.7, 1], [0.5, 0.34, 0.16, 0.08])[..., None]
    sea = sea * (1 - gold) + colours('fr_goldmist', whole(3.6 + 1.6 * n, 2)) * gold
    src = np.mean([np.roll(im, k, 1) for k in (-1, 0, 1)], 0)
    src = np.clip(src + 0.5 * (src - src[:W].mean((0, 1))), 0, 255)
    drift = pvn(XX / 5.33 + 12 * q * (1 - 2 * (YY % 2)), YY * 1.0, 12, 11)
    for y in range(W, N):                                                   # the castle's image: level pieces, wavering, fainter with depth
        dd = y - W
        s = W - 1 - dd
        if s < 0:
            break
        a = np.interp(dd / end, [0, 0.22, 0.42, 1], [0.86, 0.72, 0.24, 0.08]) * np.where(drift[y] > 0.62, 0.35, 1.0)[:, None]
        sea[y] = sea[y] * (1 - a) + src[s] * a * np.array([0.84, 0.92, 0.9])
    im[W:] = sea[W:]


# banks of mist on the water: row (from the waterline), half height, how much, columns it moves a loop, seed
BANKS = [(1, 2.2, 0.75, 64, 2), (7, 1.5, 0.45, -64, 7), (-5, 3.2, 0.5, 64, 12)]


def mist(im, art, p):
    W = PLAN[art]['line']
    q = p / BEATS
    for y, high, most, go, seed in BANKS:
        n = pvn((XX - go * q) / 16.0, 0 * XX, 4, seed)
        m = pvn((XX - go * q) / 8.0, YY / 2.0, 8, seed + 1)
        up = high * np.clip(2.2 * n - 0.35, 0.1, 1.5) * (1 if art else 0.8)
        a = most * np.clip(1.25 - abs(YY - W - y) / up, 0, 1) * (0.55 + 0.6 * m)
        veil(im, whole(a, 6), 6.2)


# ---- the ferry: columns between the bow and the post, pose by pose

GAP = [6, 5, 3, 1, 0, 0, 0, 0, 1, 2, 4, 5, 6, 7, 7, 7, 7, 7, 6, 5, 4, 3, 2, 1, 0, 0, 0, 0, 1, 3, 5, 6]


def rider(p):
    """The heron at pose p: drawing, which way it looks, where it stands (the post, the bow, or between)."""
    if p <= 4:
        return 'wait', 1, 'post'
    if p == 5:
        return 'lift', 1, 'post'
    if p == 6:
        return 'step', 1, 'post'
    if p == 7:
        return 'tall', 1, 'bow'
    if p <= 12:
        return 'tall', -1, 'bow'
    if p <= 16:
        return 'back', -1, 'bow'
    if p <= 17:
        return 'tall', -1, 'bow'
    if p <= 22:
        return 'up', -1, 'bow'
    if p <= 24:
        return 'tall', -1, 'bow'
    if p == 25:
        return 'lift', -1, 'bow'
    if p == 26:
        return 'step', -1, 'bow'
    if p <= 29:
        return 'wait', -1, 'post'
    return 'wait', 1, 'post'


def person(p):
    """Where the one in the boat looks, a raised hand, and a lean when the boat bumps."""
    look = 'level' if 11 <= p <= 18 or 25 <= p <= 30 else 'up'
    return look, {28: 1, 29: 2, 30: 1}.get(p, 0), {4: -1, 24: -1}.get(p, 0)


def rope(T, x0, y0, x1, y1, long, water):
    """The mooring line: hangs in a bow between stern and stake, deeper the more slack it has; under water it is not seen."""
    d = x1 - x0
    sag = min(3.0, np.sqrt(max(0.0, 3 / 8 * d * (long - d))))
    last = None
    for x in range(int(x0), int(x1) + 1):
        t = (x - x0) / d
        y = int(round(min(y0 + (y1 - y0) * t + 4 * sag * t * (1 - t), water + 1)))
        for v in range(min(y, y if last is None else last + (y > last)), max(y, y if last is None else last - (y < last)) + 1):
            if v < water:
                T.dot(x, v, 'fr_drygrass', 8.4)
        last = y


SEDGE = [(58, 5, -1), (62, 9, 0), (63, 13, 1), (59, 4, -1)]


def bank(T, r):
    """A tussock of winter sedge at the right edge, with the stake the boat is tied to."""
    T.put(box(60, r - 5, 61, 63), 'fr_timber', np.where(XX == 60, 3.0, 5.0))
    T.put(box(60, r - 5, 61, r - 5), 'fr_timber', 7.0)
    top = 61 - np.round(np.interp(XX, [56, 59, 63], [-2, 1, 4]) + 1.2 * vn(XX, 0 * XX, 2.0, 4))
    T.put((YY >= top) & (XX >= 56), 'fr_drygrass', whole(np.clip(1.4 + 2.4 * vn(XX, YY, 1.6, 8) + 1.2 * (YY <= top), 0, 6), 2))
    for x, high, lean in SEDGE:
        for k in range(high):
            T.dot(x + lean * (k * k) / 40, 60 - k, 'fr_drygrass', 3.0 + 3.4 * k / high)


def near(im, art, p):
    P = PLAN[art]
    r, x = P['rail'], P['at'] + GAP[p]
    foot = r + 5                                                            # the last row above the water of what stands or floats here
    T = Tones()
    T.put(box(8, r - 2, 12, foot), 'fr_timber', np.where(XX == 8, 2.4, np.where(XX == 12, 5.0, 3.6)))
    T.put(box(8, r - 2, 12, r - 2), 'fr_timber', 6.6)
    boat(T, x, r)
    for k in range(12):                                                     # the pole, shipped, its end out over the stern
        T.dot(x + 25 + k, r - 2 - k // 5, 'fr_timber', 6.6)
    look, wave, lean = person(p)
    rower(T, x + 17, r, look, wave, lean)
    hull(T, x, r)
    U = np.zeros((N, N, 3))
    T.lay(U)
    on = T.step >= 0
    for y in range(foot + 1, N):                                            # their image in the water, broken after two rows
        s = 2 * foot + 1 - y
        sway = [0, 0, 1, -1, 0, 1, -1][(y - foot) % 7]
        m, c = np.roll(on[s], sway), np.roll(U[s], sway, 0)
        a = max(0.0, 0.7 - 0.08 * (y - foot))
        im[y, m] = im[y, m] * (1 - a) + c[m] * a * 0.8
    for at in (4, 24):                                                      # the bump sends out a ripple
        age = (p - at) % BEATS
        if age < 5:
            for side in (-1, 1):
                for k in range(3):
                    X = 10 + side * (3 + 2 * age) + k
                    if 0 <= X < N and foot + 1 + age // 2 < N:
                        im[foot + 1 + age // 2, X] = im[foot + 1 + age // 2, X] * 0.5 + colours('fr_greenwater', np.array([8.0]))[0] * 0.5
    bank(T, r)
    rope(T, x + 33, r - 1, 60, r - 2, 60 - (P['at'] + 33) + 0.3, foot)
    kind, way, where = rider(p)
    heron(T, kind, {'post': 10 - way, 'bow': x + 5}[where], r - 3, way)
    T.lay(im)


def scene(p, art):
    p %= BEATS
    if art not in _STILL:
        _STILL[art] = still(art)
    im = _STILL[art].copy()
    water(im, art, p)
    mist(im, art, p)
    low = PLAN[art]['line'] - 12                                            # fewer near-equal tones where things move, so that the file keeps its colours for the castle
    im[low:] = np.round(im[low:] / 8) * 8
    near(im, art, p)
    return im


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'chenonceau')


if __name__ == '__main__':
    skies = {'gold mist': [(y, pk.shade('fr_goldmist', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
