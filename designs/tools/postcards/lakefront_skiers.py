"""lakefront-skiers: at a clear dawn after a snowstorm two friends take turns at breaking the trail along Lake Michigan; Illinois, on a 64x64 LED panel.

The picture. We ski beside them at their own pace, north of the city on the lakefront path, and look out over the water to the south-east. The storm is a last bank of cloud going out over the lake; the horizon is pale gold and the first light lies pink and cream on the snow, with lilac-blue shade in its hollows. The city is a row of small pale blocks of no known outline. Then dark grey-blue water with the dawn on it, one low broken edge of shelf ice, and deep snow in three long smooth drifts. One pair of tracks runs through it and ends in a cut trench where the first skier stands to the knees.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses in two halves of 16). The one ahead breaks the trail, in to the knees, puffing, a ski tip coming up out of the snow ahead. The one behind glides in the finished tracks with both hands behind the back and shut eyes. The one ahead looks round, sees that, steps out of the tracks to our side, holds out an arm along them and bows a little: after you. The other strides past, runs out of tracks and sinks in to the knees, arms up.
The first steps in behind, puts both hands behind the back and shuts both eyes. In the second half the two do the same with their parts changed over, so each gets what the other had.

How the loop closes. Two swaps bring both back to where they began; every step of both is in view and nobody is replaced. The camera moves with them at an even pace. The snow round the trail slides 96 columns in a loop, the drift by the shore and the ice 64, the waves 32, and each pattern repeats after a length that divides its own way. The trail's own curve repeats after 48, so both halves pass over the same ground. Sky, cloud, city and the light on the water stand still.
Whoever has stepped aside stands still on the ground, so that one drifts back at just the pace of the snow, and so does the end of the tracks, until the other comes to it.

The face. The horizon lies 12 rows lower than in the art, on row 32; the clock and date have plain steel blue sky and the light text pair, the cloud is left out, and nothing changes at x 10-54 above row 28. Both versions share the skiers and the tale.

How the skiers are built. Each pose is a list of joints; limbs are drawn as thick lines, the far ones a step darker, and only the heads are sprites. The skis follow the track's own curve, column by column. The snow heaped before the shins is a layer in front of them; behind them stands the cut far side of the trench.

Facts, from written sources (ski and pole size charts of Evo, Scheels and Swix; outdoor guides of REI and Backpacker on winter travel; the city's Streetsblog on skiing the whole lakefront path). Those who break trail in deep snow take turns: the one in front steps aside and drops to the back of the line. The lakefront path is skied after storms. The ice along the shore is dangerous and people keep off it; here both stay on the path, well inside it.

Sizes. 15.5 px to the metre: the skiers are 27 px tall on their skis, 1.75 m; a ski is 24 px, 1.55 m; the untouched snow stands five or six rows over the bed of the trench, about 0.35 m. They move at 3 px a pose, about 0.65 m a second.

Where it departs from life. Skis for this height would be 1.85 to 2 m. Heads are about a third of the figure, so that a face can be read. Someone in the tracks stands as high as the tracks' bed and the near bank is left out, or it would hide the skis. Whoever stands aside has the skis under the snow; in the face the boots are at the panel's foot. The path and its plain are seen without the trees, lamps and buildings that stand near them.

New here: the ramps il_cleardawn, il_stormlake, il_drift, il_marigold, il_raspberry, il_wine, il_skyhat, il_skipants; `cloud`, `shoreline`, `ridge`, `wander`, `tracks`, `deep`, `limb`, `skier` with `POSES`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lakefront-skiers'
FRAMES, SPEED = 48, 200
META = {"title": "After the Storm", "category": "nature",
        "description": "At dawn after a snowstorm two friends ski along Chicago's lakefront. One breaks the trail, puffing, while the other glides behind in the tracks, until it is time to swap. "
                       "#chicago #skiing #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'il_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'il_seasmoke': pk.make_ramp(['#33496E', '#566C90', '#8088A8', '#B79CAE', '#E8B8B2', '#FFE4CC']),
    'il_lake': pk.make_ramp(['#12243E', '#1F3C5E', '#35597C', '#5F7796', '#A88E9E', '#F0BCA8']),
    'il_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'il_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'il_farcity': pk.make_ramp(['#3E4568', '#5D5C7C', '#846F88', '#B58A92', '#E3AC9C', '#FFD9A8']),
    'il_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'il_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'il_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'il_limestone': pk.make_ramp(['#3A3A4C', '#625F66', '#908A84', '#BAB0A0', '#DED4BE', '#F8F0DC']),
    'il_marble': pk.make_ramp(['#5A6078', '#888C9C', '#B2B2B6', '#D4D0CA', '#ECE6DA', '#FCF8EC']),
    'il_glasshouse': pk.make_ramp(['#2C4450', '#4F6E74', '#7E9C98', '#AEC4B8', '#D8E2D0', '#F6F6E4']),
    'il_palm': pk.make_ramp(['#0E2A26', '#1C4A34', '#35703E', '#63984A', '#A2BE66', '#E2E49C']),
    'il_greenriver': pk.make_ramp(['#081A1C', '#12302E', '#214A42', '#3F6E5E', '#86A088', '#D8DCB8']),
    'il_crust': pk.make_ramp(['#4A2418', '#8A4A20', '#C0782C', '#E2A24C', '#F4CA84', '#FEECC4']),
    'il_tomato': pk.make_ramp(['#4A1018', '#8C2018', '#C83A1E', '#E8602C', '#F69660', '#FFD0A4']),
    'il_cottonwood': pk.make_ramp(['#4A4450', '#746A6C', '#9E9288', '#C4B8A4', '#E2D8C2', '#F8F2E0']),
    'il_brownriver': pk.make_ramp(['#2C2024', '#4E3A32', '#785C44', '#A2825E', '#CCB08A', '#F0E0C0']),
    'il_domeblue': pk.make_ramp(['#0A1A48', '#16387C', '#2460AC', '#4E92CC', '#94C4DC', '#E0F0EC']),
    'il_domegold': pk.make_ramp(['#4A2A10', '#8C5614', '#C88A20', '#EAB844', '#F8DC88', '#FFF6D4']),
    'il_relish': pk.make_ramp(['#0C4A1C', '#1A7A24', '#3CA82C', '#74CC3C', '#B2E46C', '#E8F8B8']),
    'il_wrap': pk.make_ramp(['#243A5C', '#3C5C84', '#6486AA', '#98B4CA', '#CCDAE0', '#F4F4EC']),
    'il_cleardawn': pk.make_ramp(['#213C62', '#3A5C84', '#6C8CA6', '#B4B8B4', '#F0CE9C', '#FFEBC2']),
    'il_stormlake': pk.make_ramp(['#20344C', '#355068', '#537086', '#7D94A2', '#B6B8B2', '#F0D4A8']),
    'il_drift': pk.make_ramp(['#6470A0', '#8C98C4', '#A6ACCE', '#C8BECA', '#E2CCBE', '#F6E4CC']),
    'il_marigold': pk.make_ramp(['#4A2440', '#8A4032', '#C8702A', '#EE9E34', '#FCCB6A', '#FFEEC0']),
    'il_raspberry': pk.make_ramp(['#300E34', '#681844', '#A82A58', '#D84E76', '#F290A4', '#FFD6D4']),
    'il_wine': pk.make_ramp(['#260E24', '#521A30', '#822A3E', '#B44A54', '#DC8C86', '#F8D4C4']),
    'il_skyhat': pk.make_ramp(['#16305A', '#2A5A8E', '#4A8CBE', '#7EB8DA', '#BCDCE8', '#F0F8F4']),
    'il_skipants': pk.make_ramp(['#181E38', '#303C58', '#4C5C7A', '#70809A', '#9CA8B8', '#D4D8D8']),
    # ==== from Pennsylvania (pa_*), unchanged but for the name
    # ---- skies
    'il_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'il_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'il_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'il_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'il_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'il_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'il_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    # ---- water
    'il_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'il_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'il_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'il_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'il_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    # ---- snow
    'il_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'il_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'il_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'il_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    # ---- land
    'il_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'il_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'il_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'il_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'il_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    # ---- made things
    'il_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'il_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'il_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'il_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'il_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'il_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'il_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'il_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'il_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'il_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'il_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- food
    'il_onion': pk.make_ramp(['#5A3A34', '#9C6C3C', '#D2A050', '#EEC878', '#FAE6AE', '#FFFAE2']),
    'il_roll': pk.make_ramp(['#4A2428', '#8A4C2C', '#C47E3C', '#E8AE60', '#FAD694', '#FFF2CC']),
    'il_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'il_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'il_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    # ---- living things
    'il_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'il_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'il_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'il_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'il_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'il_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'il_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'il_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'il_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'il_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('il_sunrise', 'il_seasmoke', 'il_lake', 'il_shoreice', 'il_sunice', 'il_greenriver', 'il_brownriver', 'il_cleardawn', 'il_stormlake', 'il_drift', 'il_slate', 'il_dusk', 'il_night',
        'il_bluehour', 'il_morning', 'il_late', 'il_overcast', 'il_river', 'il_blackwater', 'il_ice', 'il_foam', 'il_citywater', 'il_snow', 'il_snowshade', 'il_nightsnow', 'il_lampsnow')   # quarter steps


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

# hor: the horizon's row; shore: the row of the water's edge; trail: the row of the nearer ski of whoever is in the tracks; sky: (row, step) stops
PLAN = {
    True: dict(hor=20, shore=32, trail=51, sky=[(0, 0.3), (7, 1.7), (12, 3.6), (16, 6.2), (19, 8.2)]),
    False: dict(hor=32, shore=41, trail=56, sky=[(0, 0.6), (14, 1.5), (26, 2.5), (28, 4.8), (29, 6.2), (31, 8.0)]),
}
PACE = 3                                                                    # columns a pose the snow round the tracks slides by: 96 in a loop, 48 in each half


# ---- far away: sky, the storm that has gone out over the lake, the city, the water

def sky(T, art):
    T.put(YY >= 0, 'il_cleardawn', whole(sky_steps(PLAN[art]['sky'], YY) + 0.5 * np.clip((XX - 34) / 30.0, 0, 1) * np.clip((YY - PLAN[art]['hor'] + 7) / 7.0, 0, 1), 4))


def cloud(T, art):
    """What is left of the storm: a flat bank of slate cloud going out over the lake at the left, its under side already lit."""
    H = PLAN[art]['hor']
    mid = H - 8.0
    n = vn(XX / 6.0, YY / 2.5, 1.0, 12) - 0.5
    thick = 3.4 * np.clip((29 - XX) / 29.0, 0, 1)
    d = (YY - mid) / np.maximum(thick * (1 + 0.8 * n), 0.01)
    on = tidy((abs(d) < 1) & (XX < 29))
    T.put(on, 'il_slate', whole(3.4 + 0.9 * n - 0.6 * d, 4))
    T.put(on & ~shifted(on, 0, -1) & (vn(XX / 4.0, 0 * XX, 1.0, 13) > 0.35) & (XX < 24), 'il_cleardawn', 6.8)


BLOCKS = [(20, 4, 2), (25, 3, 3), (28, 4, 2), (33, 3, 4), (36, 4, 3), (40, 2, 5), (43, 4, 3), (47, 3, 2), (51, 4, 1)]


def city(T, art):
    """Far blocks of unlike width along the horizon, small and pale in the haze, the side to the dawn a little lighter; no outline of a known tower."""
    H = PLAN[art]['hor']
    for i, (x, w_, h) in enumerate(BLOCKS):
        tone = (4.2 if art else 3.0) + 0.7 * float(_hash(i, 2, 3))
        T.put(box(x, H - h, x + w_ - 1, H - 1), 'il_cleardawn', whole(tone, 2))
        T.put(box(x + w_ - 1, H - h, x + w_ - 1, H - 1), 'il_cleardawn', whole(tone + (1.2 if art else 0.5), 2))


def lake(T, art, p):
    """Dark water, darkest at the shore, with the dawn lying on it far out."""
    H, S = PLAN[art]['hor'], PLAN[art]['shore']
    d = YY - H
    far = np.clip(d / (S - H), 0, 1)
    n = pvn((XX + p) / 8.0, YY, 4, 21) - 0.5
    base = np.interp(far, [0, 0.15, 0.5, 1], [5.0, 3.7, 2.9, 2.0])
    glow = 1.4 * np.exp(-((XX - 60) / 18.0) ** 2) * (1 - 0.8 * far)
    path = (d >= 1) & (YY % 2 == H % 2) & (vn(XX / 3.0, YY * 3.1, 1.0, 23) > 0.34 + 0.05 * d + 0.05 * abs(XX - 58))      # the dawn on the water, still: level strokes that thin out toward us
    T.put(d >= 0, 'il_stormlake', whole(base + glow + 2.0 * path * (1 - 0.7 * far) + 1.2 * n, 4))


# blocks of ice along the shore: first column, width, height
ICE = [(0, 11, 1), (11, 5, 2), (16, 17, 1), (33, 8, 2), (41, 23, 1)]


def shoreline(T, art, p):
    """One clear shore: the dark water ends at a low broken edge of shelf ice, blocks of unlike width with blue cracks, and behind it the snow begins."""
    S = PLAN[art]['shore']
    X = (XX + 2 * p) % 64
    T.put(YY >= S, 'il_drift', 4.6)
    for i, (x, w_, h) in enumerate(ICE):
        on = (X >= x) & (X < x + w_)
        T.put(on & (YY >= S - h) & (YY <= S), 'il_shoreice', 4.6 + 0.4 * (i % 2))
        T.put(on & (YY == S - h), 'il_drift', 5.6)
        T.put(on & (X == x) & (YY > S - h) & (YY <= S), 'il_shoreice', 3.4)
    T.put(YY == S + 1, 'il_drift', 3.4)


# ---- the snow

def ridge(T, X, row, period, seed, high, deep, lit, foot):
    """One long smooth drift: a soft curve whose crest catches the dawn and which falls to a lilac-blue foot `deep` rows below. Nothing else lies on it."""
    a = 2 * np.pi * X / period
    y = row + high * (np.sin(a + seed) + 0.35 * np.sin(2 * a + 1.7 * seed))
    d, side = YY - y, np.cos(a + seed)                                        # side below 0: this flank looks to the dawn
    T.put(d >= -0.5, 'il_drift', whole(np.interp(d - 3 * np.clip(-side, 0, 1), [0, deep], [lit, foot]) - 0.5 * np.clip(side, 0, 1), 2))


def wander(X):
    """How far the trail swings up or down from its middle row, at a place along it: it repeats after 48 columns, the way of one half."""
    return 1.2 * np.sin(2 * np.pi * np.asarray(X, float) / 48.0 + 0.4)


def plain(T, art, p):
    """The snow: a drift by the shore, the open plain with the trail in it, and a drift nearer to us. Large curves, and calm between them."""
    S, R = PLAN[art]['shore'], PLAN[art]['trail']
    ridge(T, XX + 2 * p, S + (5 if art else 4), 64, 0.8, 1.4, 9.0, 7.5, 3.0)
    ridge(T, XX + PACE * p, R - 6, 96, 2.6, 1.0, 11.0, 7.5, 4.0)
    ridge(T, XX + PACE * p, R + 7, 96, 4.4, 1.2, 11.0 if art else 13.0, 7.5, 4.0)


def tracks(T, art, p, end):
    """The trench behind whoever breaks the trail, as far as column `end`: two clean dark grooves on a pressed bed, a lit lip toward us, and near its end the upright cut edge of the deep snow on the far side."""
    R = PLAN[art]['trail']
    X = XX + PACE * p
    mid = R + np.round(wander(X))
    d, u = YY - mid, XX - end
    on = u <= 0
    high = np.round(4 * np.clip((u + 15) / 3.0, 0, 1))
    T.put(on & (d >= -3) & (d <= 1), 'il_drift', 4.6)
    T.put(on & (d < -2) & (d >= -2 - high), 'il_drift', 2.2)
    T.put(on & (d == -3 - high), 'il_drift', 7.2)
    T.put(on & np.isin(d, (-2, 0)), 'il_drift', 1.0)
    T.put(on & (d == 2), 'il_drift', 6.4)


# ---- the skiers, built from their joints, looking right

# faces: H hat, B its band, P its bobble, r hair, s skin, l skin in the light, S skin in shade, e eye, x closed eye, m mouth
CAP = ['..PP....',
       '.dHhHH..',
       'dHHhHHH.',
       'BBBBBBB.']
HEADS = {
    'open': CAP + ['rrssssl.', 'rrsssel.', '.rSsssln', '.SSssms.', '..Sssss.'],
    'shut': CAP + ['rrssssl.', 'rrsssxl.', '.rSsssln', '.SSssms.', '..Sssss.'],
    'puff': CAP + ['rrssssl.', 'rrsssel.', '.rSsssln', '.SSsssM.', '..Sssss.'],
}
LOOKS = {
    'mari': dict(lift=0.0, coat='il_marigold', hat=('il_wine', 5.4), band=('il_wool', 6.0), skin=3.3, hair=('il_hair', 0.8)),
    'rasp': dict(lift=1.4, coat='il_raspberry', hat=('il_skyhat', 4.9), band=('il_skyhat', 3.2), skin=7.0, hair=('il_hair', 3.4)),
}

# every pose as points from the foot: x to the right, y up is negative. hip, neck, head (its left column, its top row), near and far hand, near and far leg (knee, ankle),
# near and far pole (its tip), skis: how far each is pushed ahead and how high its tail is lifted
POSES = {
    # gliding in the made track, hands behind the back, the poles held there
    'ease': dict(hip=(-2, -10), neck=(1, -17), head=(-2, -27), na=(-5, -9), fa=None, nl=((1, -6), (-1, -2)), fl=((3, -6), (2, -2)), np=(-16, -6), fp=None, ns=(-1, 0), fs=(2, 0)),
    'easeN': dict(hip=(-1, -10), neck=(3, -16), head=(0, -26), na=(-4, -9), fa=None, nl=((-3, -6), (-8, -3)), fl=((4, -6), (2, -2)), np=(-15, -8), fp=None, ns=(-8, 3), fs=(3, 0)),
    'easeF': dict(hip=(-1, -10), neck=(3, -16), head=(0, -26), na=(-4, -9), fa=None, nl=((4, -6), (2, -2)), fl=((-3, -6), (-8, -3)), np=(-15, -8), fp=None, ns=(3, 0), fs=(-8, 3)),
    # the full stride, opposite arm and leg
    'strideN': dict(hip=(-1, -10), neck=(4, -16), head=(1, -26), na=(10, -15), fa=(-4, -12), nl=((-3, -6), (-8, -3)), fl=((4, -6), (3, -2)), np=(4, -4), fp=(-13, -7), ns=(-8, 3), fs=(3, 0)),
    'strideF': dict(hip=(-1, -10), neck=(4, -16), head=(1, -26), na=(-5, -12), fa=(10, -15), nl=((4, -6), (3, -2)), fl=((-3, -6), (-8, -3)), np=(-14, -6), fp=(5, -5), ns=(3, 0), fs=(-8, 3)),
    # breaking the trail
    'digN': dict(hip=(-1, -10), neck=(4, -17), head=(1, -26), na=(-4, -11), fa=(11, -15), nl=((4, -9), (4, -4)), fl=((-3, -6), (-5, -2)), np=(-9, -10), fp=(6, -5), ns=None, fs=None),
    'digF': dict(hip=(-1, -10), neck=(4, -17), head=(1, -26), na=(11, -14), fa=(-4, -13), nl=((-3, -6), (-5, -2)), fl=((4, -9), (4, -4)), np=(5, -4), fp=(-9, -12), ns=None, fs=None),
    'dig': dict(hip=(-2, -11), neck=(3, -17), head=(1, -27), na=(7, -12), fa=(8, -13), nl=((1, -6), (-1, -2)), fl=((1, -6), (0, -2)), np=(4, -4), fp=None, ns=None, fs=None),
    # standing aside, seen whole; the gesture
    'stand': dict(hip=(-1, -11), neck=(0, -18), head=(-3, -27), na=(-4, -9), fa=(6, -11), nl=((1, -6), (-1, -2)), fl=((4, -6), (3, -2)), np=(-13, -7), fp=None, ns=None, fs=None),
    'offer': dict(hip=(-1, -11), neck=(0, -18), head=(-3, -27), na=(-4, -9), fa=(8, -14), nl=((1, -6), (-1, -2)), fl=((4, -6), (3, -2)), np=(-10, 0), fp=None, ns=None, fs=None),
    'sweep': dict(hip=(-2, -10), neck=(1, -15), head=(0, -23), na=(-3, -6), fa=(9, -11), nl=((1, -6), (-1, -2)), fl=((4, -6), (3, -2)), np=(-9, 0), fp=None, ns=None, fs=None),
    'bow': dict(hip=(-1, -10), neck=(2, -14), head=(2, -21), na=(-2, -5), fa=(10, -10), nl=((1, -6), (-1, -2)), fl=((4, -6), (3, -2)), np=(-8, 0), fp=None, ns=None, fs=None),
    # tall, both poles pushed back: the one who passes
    'pass': dict(hip=(-1, -12), neck=(2, -18), head=(0, -27), na=(-5, -11), fa=(-6, -15), nl=((0, -7), (-1, -2)), fl=((3, -7), (2, -2)), np=(-15, -5), fp=None, ns=(-1, 0), fs=(2, 0)),
    # the snow gives way
    'sink': dict(hip=(-2, -10), neck=(1, -17), head=(-1, -27), na=(8, -15), fa=(-7, -16), nl=((1, -6), (0, -2)), fl=((3, -6), (3, -2)), np=(14, -11), fp=None, ns=None, fs=None),
    # both poles ahead
    'both': dict(hip=(-1, -10), neck=(3, -17), head=(0, -27), na=(9, -14), fa=(10, -15), nl=((1, -6), (-1, -2)), fl=((4, -6), (2, -2)), np=(5, -4), fp=None, ns=(-1, 0), fs=(2, 0)),
}


BONE = 4.2                                                                   # half an arm, shoulder to elbow and elbow to mitten, the same in every pose


def elbow(a, b):
    """The elbow between shoulder a and hand b of somebody who looks right: below an arm held forward, behind one that hangs, above one swung back. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(on, pts, r):
    """Add a limb through its joints to the mask `on`: every pixel within r of the line."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        on |= np.hypot(XX - x0 - q * dx, YY - y0 - q * dy) <= r
    return on


def line(T, a, b, name, step):
    """A one-pixel line whose pixels touch."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(np.floor(a[0] + (b[0] - a[0]) * i / n + 0.5), np.floor(a[1] + (b[1] - a[1]) * i / n + 0.5), name, step)


def skier(who, pose, x, foot, p, mood='open', back=False, art=True):
    """One skier on a layer of its own; x: the column of the foot, foot: the row of the nearer ski."""
    S, L, Q = Tones(), LOOKS[who], POSES[pose]
    at = lambda q: (x + q[0], foot + q[1])
    none = np.zeros((N, N), bool)
    sh = (Q['neck'][0], Q['neck'][1] + 2)
    up = L['lift']
    base = float(np.round(wander(x + PACE * p)))

    def ski(s, side):
        if s is None:
            return
        push, up = s
        for i in range(-10, 14):
            c = x + push + i
            lift = up * np.clip((3 - i) / 12.0, 0, 1.1) if up else 0
            y = foot + side + np.round(wander(c + PACE * p)) - base - np.round(lift) - (i >= 12) - (i >= 13)
            S.dot(c, y, 'il_timber', 6.2 if side == 0 else 6.6)

    def leg(joints, side):
        ramp = 'il_skipants'
        s = 7.4 if side == 0 else 6.8
        k, a = (at((q[0], q[1] + side)) for q in joints)
        S.put(limb(none.copy(), [at((Q['hip'][0] + (side < 0), Q['hip'][1])), k], 1.5), ramp, s)
        S.put(limb(none.copy(), [k, a], 1.1), ramp, s)
        S.put(box(a[0] - 1, a[1], a[0] + 2, a[1] + 1), 'il_shutter_black', 8.0 if side == 0 else 7.6)

    def arm(hand, tip, side):
        if hand is None:
            return
        start = at((sh[0] + (0 if side else -1), sh[1]))
        h = at(hand)
        e = elbow(start, h)
        if tip:
            line(S, h, at(tip), 'il_steel', 6.2 if side else 6.0)
        on = limb(none.copy(), [start, e], 1.2)
        limb(on, [e, (h[0] + (e[0] - h[0]) * 0.35, h[1] + (e[1] - h[1]) * 0.35)], 1.05)
        if not side:
            S.lift(limb(none.copy(), [start, e, h], 1.9) & S.isa(L['coat']), -1.0)
        S.put(on, L['coat'], up + (5.4 if not side else 4.0))
        S.put(box(h[0], h[1] - 1, h[0] + 1, h[1]) | box(h[0] + (h[0] < start[0]), h[1] - 2, h[0] + (h[0] < start[0]), h[1]), 'il_wool', 6.5 if not side else 6.0)       # a mitten and its thumb

    ski(Q['fs'], -2)
    arm(Q['fa'], Q['fp'], 1)
    leg(Q['fl'], -2)
    ski(Q['ns'], 0)
    leg(Q['nl'], 0)
    hip, neck = at(Q['hip']), at(Q['neck'])
    body = limb(none.copy(), [hip, (neck[0], neck[1] + 3)], 2.9)
    S.put(body, L['coat'], up + 4.8)
    S.put(body & ~shifted(body, 1, 0) | (body & ~shifted(body, 1, -1)), L['coat'], up + 4.1)
    S.put(body & ~shifted(body, -1, 1) & (XX > hip[0]), L['coat'], up + 6.0)
    arm(Q['na'], Q['np'], 0)
    k = L['skin']
    legend = dict(H=L['hat'], h=(L['hat'][0], L['hat'][1] - 0.6), d=(L['hat'][0], L['hat'][1] - 0.9), B=L['band'], P=L['band'], r=L['hair'], s=('il_skin', k + 0.6), l=('il_skin', k + 1.6), S=('il_skin', k), n=('il_skin', k + 1.6),
                  e=('il_hair', 0.0), x=('il_skin', k - 0.7), m=('il_skin', k - 0.7), M=('il_skin', max(k - 1.8, 0.4)))
    hx, hy = at(Q['head'])
    hy += 1
    S.put(box(hx + 2, hy + 8, hx + 5, hy + 10), L['coat'], up + 5.6)
    S.put(box(hx + 5, hy + 9, hx + 5, hy + 9), L['coat'], up + 6.4)
    S.sprite(HEADS[mood], hx, hy + 8, legend, flip=back)
    return S


# ---- who does what: sixteen poses in one part, then the same with the two changed over

# the one ahead: pose, column, rows nearer to us than the trail, rows sunk in, eyes, looks back
AHEAD = [('digN', 46, 0, 1, 'puff', 0), ('dig', 46, 0, 1, 'open', 0), ('digF', 47, 0, 1, 'puff', 0), ('dig', 47, 0, 1, 'open', 0), ('digN', 48, 0, 1, 'puff', 0), ('dig', 48, 0, 1, 'open', 0),
         ('stand', 48, 0, 1, 'open', 1), ('stand', 46, 3, 1, 'open', 1), ('stand', 44, 7, 0, 'open', 1), ('stand', 41, 9, 0, 'open', 1), ('offer', 38, 11, 0, 'open', 1), ('sweep', 35, 11, 0, 'open', 1), ('bow', 32, 11, 0, 'shut', 0),
         ('sweep', 27, 11, 0, 'open', 0), ('stand', 22, 6, 0, 'open', 0), ('stand', 18, 3, 0, 'open', 0)]
# the one behind
BEHIND = [('ease', 15, 0, 0, 'shut', 0), ('ease', 15, 0, 0, 'shut', 0), ('easeF', 15, 0, 0, 'shut', 0), ('ease', 15, 0, 0, 'shut', 0), ('ease', 16, 0, 0, 'shut', 0), ('easeN', 16, 0, 0, 'shut', 0), ('ease', 17, 0, 0, 'open', 0), ('ease', 18, 0, 0, 'open', 0),
          ('easeN', 20, 0, 0, 'open', 0), ('strideN', 22, 0, 0, 'open', 0), ('pass', 27, 0, 0, 'open', 0), ('pass', 31, 0, 0, 'open', 0), ('pass', 35, 0, 0, 'open', 0), ('sink', 39, 0, 1, 'puff', 0), ('sink', 41, 0, 1, 'puff', 0), ('dig', 43, 0, 1, 'open', 0)]
HALF = 16
TURNS = ('mari', 'rasp')


def cut(q):
    """The column where the tracks end and the deep snow begins: at the shins of the one who breaks the trail; once that one has stepped out it stays where it is on the ground until the other comes to it."""
    lead = AHEAD[q][1] if q <= 6 else BEHIND[q][1] if q >= 12 else 0
    return max(lead + 2, 0 if q <= 6 else AHEAD[6][1] + 2 - PACE * (q - 6))


def rowed(art, x, p):
    return PLAN[art]['trail'] + int(np.round(wander(x + PACE * p)))


def deep(T, art, p, end, busy):
    """The end of the trench: snow heaped up before the shins, its near side in shade, and out of it the tip of a ski when somebody is at work there (busy)."""
    X = XX + PACE * p
    u = XX - end
    foot = PLAN[art]['trail'] + np.round(wander(X))
    big = 6.0 + (p % 2 if busy else 0)
    high = np.round(big * np.exp(-((u - 3.5) / 4.6) ** 2)) * (u >= 0)
    d = YY - (foot + 2 - high)
    on = (u >= 0) & (high > 0) & (d >= 0) & (YY <= foot + 2)
    if busy:
        x = end + 11
        y = PLAN[art]['trail'] + round(float(wander(x + PACE * p)))
        for i, j in ((-2, 1), (-1, 0), (0, -1), (1, -2), (1, -3)):
            T.dot(x + i, y + j, 'il_timber', 6.0)
    T.put(on, 'il_drift', whole(np.interp(d, [0, 1, 6], [7.6, 6.6, 4.0]), 4))
    T.put(on & (u < 2), 'il_drift', 3.0)


def place(front, art, p, who, how):
    """One skier. Whoever stands beside the tracks stands to the ankles in the snow there, a little of it, on the layer `front`, before the boots."""
    pose, x, lane, sunk, mood, back = how
    g = rowed(art, x, p) + lane
    S = skier(who, pose, x, g + sunk, p, mood, bool(back))
    if lane > 5 and g < N - 1:                                                              # the tip of a ski comes out of the snow ahead
        for i, j in ((-1, 1), (0, 0), (1, -1), (1, -2)):
            front.dot(x + 11 + i, g + j, 'il_timber', 6.0)
    if lane:
        top = np.where(XX >= x + 2, g - 3, g - 1)                                # the far boot stands two rows higher
        front.put((YY >= top) & (YY <= g + 1) & (abs(XX - x - 1.5) <= 4.5 + np.minimum(YY - top, 2)), 'il_drift', whole(7.0 - 0.6 * (YY - top), 2))
    return S


def shadow(T, art, p, how):
    """The long low shadow of somebody on the tracks, toward us and to the left, soft at its end."""
    pose, x, lane, sunk, mood, back = how
    g = rowed(art, x, p) + lane
    for d in range(1, 6):
        T.lift((YY == g + d) & (XX <= x + 3 - 2 * d) & (XX >= x - 8 - 4 * d) & T.isa('il_drift'), -1.0 + 0.1 * d)


def breath(im, art, p, how):
    """A small cloud from the mouth of whoever works, and what is left of it a pose later."""
    pose, x, lane, sunk, mood, back = how
    if back or lane or pose not in ('dig', 'digN', 'digF'):
        return
    g = rowed(art, x, p) + sunk
    new = pose != 'dig'
    cx, cy, k = (x + 11, g - 22, 0.4) if new else (x + 11, g - 26, 0.25)
    m = np.zeros((N, N), bool)
    for j_, row in enumerate(['.oo.', 'oooo', 'oo..'] if new else ['..ooo', '.oooo', 'ooo..']):
        for i_, ch in enumerate(row):
            m |= (ch == 'o') & (XX == cx + i_) & (YY == cy + j_)
    im[m] = im[m] * (1 - k) + np.array(rgb(pk.shade('il_steam', 8.0)), float) * k


def scene(p, art):
    p %= BEATS
    q, turn = p % HALF, p // HALF
    first, second = TURNS[turn], TURNS[1 - turn]
    T = Tones()
    sky(T, art)
    if art:
        cloud(T, art)
    city(T, art)
    lake(T, art, p)
    shoreline(T, art, p)
    plain(T, art, p)
    tracks(T, art, p, cut(q))
    if q < 12:
        shadow(T, art, p, BEHIND[q])
    if q > 13:
        shadow(T, art, p, AHEAD[q])
    layers = []
    for who, how in ((second, BEHIND[q]), (first, AHEAD[q])):
        snow = Tones()
        layers.append((place(snow, art, p, who, how), snow))
    tip = layers[0][0].isa('il_timber') & (XX > cut(q) + 1)                 # the tips of the skis run in under the deep snow
    layers[0][0].step[tip], layers[0][0].name[tip] = -1, -1
    im = np.zeros((N, N, 3))
    T.lay(im)
    bank = Tones()
    deep(bank, art, p, cut(q), q < 6 or q > 12)
    nothing = Tones()
    if 7 <= q <= 14:                                                        # whoever stands aside is nearer to us, in front of the snow at the tracks' end
        layers = [layers[0], (bank, nothing), layers[1]]
    else:
        layers = [layers[1], layers[0], (bank, nothing)]
    for S, snow in layers:
        S.lay(im)
        snow.lay(im)
    breath(im, art, p, AHEAD[q])
    breath(im, art, p, BEHIND[q])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'after the storm')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('il_cleardawn', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
