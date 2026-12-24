"""chicago-river-snow: snow falls on the green-black Chicago River at dusk, and one figure on the empty riverwalk has trouble with an umbrella; Illinois, on a 64x64 LED panel.

The picture. We stand on the riverwalk, on the outside of a bend. The river comes from between dark towers, under a small bridge, runs level behind a snowy quay on the right, turns through the gap under a second low bridge with lamps along it, and passes below our rail. It is green-black under the quays and takes a violet sheen from the sky on its far reach and down its middle, in level strokes that shorten with distance. Nobody else is on the quays. A lamp behind us lays a little gold on the snow at our feet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Snow settles on a red umbrella until it leans. A gust off the river turns the umbrella inside out, and all the snow that lay on top now lies in it, as in a bowl. The figure looks up at this for a while, holds the bowl out over the rail and tips it into the river.
The canopy now points into the same wind, and the next gust pushes it back into shape. The figure puts it up again, shuts both eyes, content, and the snow begins again.

How the loop closes. The umbrella is bare at pose 25 and the snow on it grows by half rows over the end of the loop to pose 8, so the last frame leads into the first. What the gust throws into the bowl is what lay on the dome; it leaves by the river, and its ring dies out. The two gusts carry the flakes 64 columns, once round the panel; far flakes sink 32 rows and near ones 64;
the ripples move 32 columns one way and the other and repeat every 32; they hold still for the one pose in which the gust takes the umbrella. The figure never leaves.

The face. The same scene with the horizon 11 rows lower and the middle towers cut down, so that the clock and date stand on plain dusk sky between two walls; nothing changes at x 10-54 above row 28. There the figure lowers the bowl to look into it.

How it is painted. Everything over the water has a depth, given as the row where the water lies there. Banks, towers, lamps and bridges are painted from far to near, and each pixel is also painted upside down about its own water row; the river shows that second picture through its ripples, so what the river shows stands under what it shows. The lights in it are drawn last, each as one column of level dashes with gaps that grow toward us; the snow that falls in puts out the ones it lands on until its ring is gone.

Facts, from written sources (the encyclopedia's pages on the city's movable bridges; the riverwalk's design team and the 2018 landscape architects' award text). The bridges over the main stem are low bascule bridges with 16 to 20 feet of clear height; the old dock stood about 7 feet over normal water; the promenade has a rail partly of wood.

Sizes. 16.5 px to the metre where the figure stands: 28 px in the art and 26 on the face, hair and boots included; the umbrella 21 px, 1.27 m. The near bridge crosses at about 1 px to the metre, its underside 5 m over the water.

Where it departs from them. The river's far reaches are drawn narrower than its 60 m, so that its bend can be seen. It is seen from 14 m up and the figure from its own height. The quays are 2.6 m, lower than the real ones. The towers are 10 to 45 px of no known outline. Two bridges on one bend stand for a whole row of them.

New here: il_canyon, il_blackriver, il_goldpane, il_oxblood, il_brolly, il_seafoam; `Stage`, `course`, `banks`, `tower`, `bridge`, `lights`, `river`, `brolly`, `figure`, `arm`, `lamplight`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chicago-river-snow'
FRAMES, SPEED = 48, 200
META = {"title": "River in the Snow", "category": "creative",
        "description": "Snow falls at dusk on the green-black Chicago River, winding away between gold-lit towers and under its low bridges. On the empty riverwalk one person's red umbrella catches more than it should. "
                       "#chicago #snow #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new here
    'il_canyon': pk.make_ramp(['#0B1126', '#151D38', '#263050', '#404768', '#645F84', '#8E7F9E']),
    'il_blackriver': pk.make_ramp(['#040E14', '#081C24', '#0F2E34', '#22484F', '#587A8A', '#A8BCCB']),
    'il_goldpane': pk.make_ramp(['#2C1E2C', '#5E3A30', '#A86A30', '#E6A23C', '#FFCF6E', '#FFEFC0']),
    'il_oxblood': pk.make_ramp(['#180C18', '#34161E', '#5A2828', '#88463A', '#BE7650', '#F2BC84']),
    'il_brolly': pk.make_ramp(['#360A20', '#66122C', '#9C2036', '#CC3A40', '#EE7468', '#FFC0AC']),
    'il_seafoam': pk.make_ramp(['#16323C', '#2A545A', '#4E807E', '#80AEA0', '#B4D4C0', '#E2F2E0']),
    # ---- from the opener of Illinois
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
FINE = ('il_blackriver', 'il_sunrise', 'il_seasmoke', 'il_lake', 'il_shoreice', 'il_sunice', 'il_greenriver', 'il_brownriver', 'il_slate', 'il_dusk', 'il_night', 'il_bluehour', 'il_morning', 'il_late', 'il_overcast',
        'il_river', 'il_blackwater', 'il_ice', 'il_foam', 'il_citywater', 'il_snow', 'il_snowshade', 'il_nightsnow', 'il_lampsnow')   # quarter steps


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


# ---- the canyon. Everything beyond the rail stands at a depth, given as the row where the water would lie there; one camera, EYE metres over the water

EYE, QUAY = 14.0, 2.6                                       # metres over the water: the eye, the top of the quays
# hz: the horizon's row; edge: the row where our own landing ends; foot: the row of the soles; ppm: pixels a metre where the figure stands
PLAN = {
    True: dict(hz=17, edge=60, foot=63, ppm=16.5, sky=[(0, 2.2), (8, 3.4), (16, 5.2), (22, 6.4)]),
    False: dict(hz=28, edge=60, foot=63, ppm=15.0, sky=[(0, 1.4), (14, 2.4), (25, 3.8), (29, 5.6), (33, 6.4)]),
}
# the river, from far to near: rows under the horizon, column of its left bank and of its right one. It comes from between the far towers, runs level to the right behind a spit of the near quay,
# turns back through the gap under the bridge and spreads out below our rail: level runs with short slants between them
COURSE = [(3.0, 17, 22), (4.2, 15, 24), (4.7, 14, 25), (4.8, 6, 60), (8.0, 5, 60), (9.0, 4, 60), (9.1, 4, 33), (12.0, 3, 28), (15.6, 2, 26), (15.9, 1, 26), (16.0, -6, 90), (46.0, -90, 120)]


def course(d):
    """The river's two banks at rows d under the horizon."""
    rows = [c[0] for c in COURSE]
    return [np.interp(d, rows, [c[i] for c in COURSE]) for i in (1, 2)]


class Stage:
    """What stands over the water, and the same upside down in it: each thing is mirrored about the row where the water lies at its depth."""

    def __init__(self, art):
        self.T, self.R, self.art, self.hz = Tones(), Tones(), art, PLAN[art]['hz']

    def put(self, on, name, step, d):
        step = np.broadcast_to(step, (N, N))
        self.T.put(on, name, step)
        ys, xs = np.nonzero(on)
        r = np.round(2 * (self.hz + d) - ys - 1).astype(int)
        ok = (r >= 0) & (r < N)
        self.R.step[r[ok], xs[ok]] = np.clip(step[ys[ok], xs[ok]], 0, 10)
        self.R.name[r[ok], xs[ok]] = self.R.index(name)


# the towers: depth (rows under the horizon), columns from and to, top row in the art and on the face, tone, width of the side that looks at the river (left < 0 < right), kind of windows, how many are lit, seed
TOWERS = [
    (3.4, 8, 14, 5, 26, 4.8, 2, 'far', .30, 4),
    (3.0, 17, 23, -2, 25, 5.4, 0, 'far', .30, 1),
    (4.0, 25, 31, 3, 26, 4.6, -2, 'far', .32, 3),
    (4.4, 32, 41, -9, 25, 3.8, -3, 'strip', .5, 6),
    (10.0, -4, 2, -9, -9, 2.8, 1, 'strip', .5, 7),
    (12.0, 41, 49, -9, 28, 2.6, -3, 'strip', .55, 5),
    (12.6, 50, 57, 3, 28, 1.9, -2, 'stone', .34, 8),
    (13.4, 58, 70, -9, -9, 1.2, -2, 'strip', .5, 9),
]
# lamps along the quays: depth and column
LAMPS = [(4.6, 29), (4.6, 37), (15.0, 31), (15.0, 60)]


def tower(S, d, x0, x1, top, tone, side, kind, full, seed):
    """A block with a lighter side toward the river, a narrower top storey, snow on its ledge, and lit windows with uneven gaps."""
    foot = int(round(S.hz + d * (1 - QUAY / EYE)))
    body = box(x0, top, x1, foot)
    S.put(body, 'il_canyon', tone, d)
    if side:
        edge = box(x1 - side + 1, top, x1, foot) if side > 0 else box(x0, top, x0 - side - 1, foot)
        S.put(edge, 'il_canyon', tone + 1.0, d)
    if top > 0:
        S.put(box(x0 + 2, top - 2, x1 - 1 - (seed % 3), top - 1), 'il_canyon', tone + 0.3, d)
    wide = {'far': (2, 2, 1, 1), 'stone': (3, 4, 1, 2), 'strip': (2, 3, 1, 1)}[kind]
    px, py, w_, h_ = wide
    if kind == 'strip':                                     # offices: single windows and pairs, never two floors running from one column
        last = []
        for j, y in enumerate(range(top + 2, foot - 2, py)):
            if float(_hash(j, seed, 5)) > full + 0.2 or not S.art and 9 <= x0 + 3 <= 55 and y < 28 or 32 <= x0 <= 49 and y > (S.hz + 6 if S.art else S.hz - 2):
                last = last[-2:] + [None]
                continue
            lo, hi = x0 + 1 + max(-side, 0), x1 - 1 - max(side, 0)
            free = [x for x in range(lo, hi + 1) if x not in last[-3:] and x + 1 not in last[-1:] and x - 1 not in last[-1:]]
            if not free:
                last = last[-2:] + [None]
                continue
            x = free[int(float(_hash(j, seed, 6)) * len(free))]
            two = int(float(_hash(j, seed, 7)) > 0.6 and x < hi)
            S.put(box(x, y, x + two, y), 'il_goldpane', 6.4 + 1.6 * float(_hash(j, seed, 9)), d)
            last = last[-2:] + [x]
        return
    a, b = x0 + 1 + (seed % 2) - (0 if side >= 0 else side), x1 - 1 - max(side, 0)
    for j, y in enumerate(range(top + 2, foot - 2, py)):
        for i, x in enumerate(range(a, b + 1, px if kind != 'strip' else 1)):
            run = i // 3 if kind == 'strip' else i
            lit = float(_hash(run + 0.37 * j, seed + 11 * j, 5)) < full
            if kind == 'strip' and float(_hash(i, j + seed, 8)) < 0.2:
                lit = False
            quiet = not S.art and 9 <= x <= 55 and y < 28 or (34 if S.art else 26) <= x <= 50 and S.hz + 3 * S.art <= y       # none behind the clock, none against the umbrella's snow
            m = box(x, y, x + w_ - 1, min(y + h_ - 1, foot - 2)) & (XX <= b)
            if lit and not quiet:
                S.put(m, 'il_goldpane', (6.6 if kind != 'far' else 5.4) + 1.6 * float(_hash(i, j + seed, 9)), d)
            elif kind == 'stone' and not quiet:
                S.put(m, 'il_canyon', tone - 0.9, d)


# the bridges: depth, columns of its two ends
BRIDGES = [(4.1, 13, 26), (14.2, 1, 28)]


def bridge(S, d, x0, x1, big):
    """A low lift bridge: a level deck, its underside a flat bow that deepens toward the quays, a row of lamps, and a small stone house for its keeper at one end."""
    k = d / EYE                                              # pixels a metre
    deck = int(round(S.hz + d - 6.2 * k))
    mid = (x0 + x1) / 2
    u = abs(XX - mid) / ((x1 - x0) / 2)
    deep = np.round((1.2 + 2.6 * np.clip(u, 0, 1) ** 2.2) * k)
    on = (XX >= x0) & (XX <= x1) & (YY >= deck) & (YY <= deck + np.maximum(deep, 1))
    S.put(on, 'il_oxblood', whole(3.4 + 1.4 * (YY == deck + 1) - 0.8 * (YY > deck + 2), 2), d)
    S.put(box(x0, deck, x1, deck), 'il_nightsnow', 5.6, d)
    if big:                                                 # the lamps' light on its side
        for x in (x0 + 3, x0 + 9, x0 + 16, x1 - 2):
            S.put(box(x - 1, deck + 1, x + 1, deck + 1), 'il_oxblood', 6.0, d)
    if big:
        for x in (x0 + 3, x0 + 9, x0 + 16, x1 - 2):
            S.put(box(x, deck - 2, x, deck - 1), 'il_canyon', 0.6, d)
            S.put(box(x, deck - 3, x, deck - 3), 'il_goldpane', 9.0, d)


def banks(S):
    """The quays, painted from far to near: snow on top, one bright line along the edge, a dark wall under it that meets the water on a level line."""
    todo = sorted([(t[0], 0, t) for t in TOWERS] + [(b[0], 1, b) for b in BRIDGES] + [(q[0], 2, q) for q in LAMPS], key=lambda q: (q[0], q[1]))
    for d in np.arange(3.0, 46.0, 0.1):
        (a, b), (a2, b2) = course(d), course(d + 0.1)
        y, up = S.hz + d, S.hz + d * (1 - QUAY / EYE)
        for on, gone in ((XX + 0.5 <= a, XX + 0.5 > a2), (XX + 0.5 >= b, XX + 0.5 < b2)):
            S.put(on & (abs(YY + 0.5 - up) <= 0.6), 'il_nightsnow', 3.6 if d < 8 else 3.2, d)
            face_ = on & gone                               # here the land ends: its wall
            S.put(face_ & (YY + 0.5 > up) & (YY + 0.5 <= y), 'il_canyon', 1.4 if d > 8 else 2.6, d)
            S.put(face_ & (abs(YY + 0.5 - up) <= 0.6), 'il_nightsnow', 5.2 if d > 8 else 5.0, d)
            S.put(face_ & (d > 8) & (abs(YY + 0.5 - y) <= 0.55), 'il_nightsnow', 3.4, d)   # a rim of ice on the waterline
        while todo and todo[0][0] <= d + 1e-6:
            _, kind, t = todo.pop(0)
            if kind == 2:                                   # a lamp on its post
                x, foot = t[1], int(round(up))
                r = foot - max(2, int(round(3.6 * d / EYE)))
                S.put(box(x, r + 1, x, foot), 'il_canyon', 0.6, d)
                S.put(box(x, r, x, r), 'il_goldpane', 8.0, d)
            elif kind == 1:
                bridge(S, *t, t[0] > 9)
            else:
                dd, x0, x1, ta, tf, tone, side, what, full, seed = t
                tower(S, dd, x0, x1, ta if S.art else tf, tone, side, what, full, seed)


def wet(art):
    d = YY + 0.5 - PLAN[art]['hz']
    a, b = course(np.clip(d, 3.0, 44.0))
    return (d >= 3.0) & (XX + 0.5 > a) & (XX + 0.5 < b), d


_STAGE = {}


def stage(art):
    if art not in _STAGE:
        S = Stage(art)
        S.T.put(YY >= 0, 'il_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        W = wet(art)[0]
        S.T.put(W, 'il_blackriver', 0)
        S.over = S.T.step.copy()
        banks(S)
        S.water = W & S.T.isa('il_blackriver')
        _STAGE[art] = S
    return _STAGE[art]


def lights(art):
    """The lamps and windows in the water: each one broken column of level dashes, centred under its light, with gaps that grow toward us; no dash touches another."""
    S = stage(art)
    gold = S.R.name == S.R.index('il_goldpane')
    cols = []
    for x in np.nonzero(gold.any(0))[0]:
        rows = np.nonzero(gold[:, x])[0]
        cols.append((-float(S.R.step[rows, x].max()), int(x), rows))
    out, used = [], []
    for v, x, rows in sorted(cols, key=lambda c: c[:2]):
        if any(abs(x - u) < 6 for u in used) or len(used) > 5 or 36 <= x <= 55:   # none behind the coat
            continue
        used.append(x)
        r, k, last = int(rows[0]) + (0, 5, 2, 7, 3, 6)[len(used) - 1], 0, int(rows[-1])
        while r < N and k < 5 and r < last + 18:
            out.append((x, r, k, max(1.5, -v - 1.0 - 0.55 * k)))
            r += 2 + k
            k += 1
    return out


_LIGHTS = {}


def river(T, art, p):
    """Green black water that takes the sky: a violet sheen on the far reach and down the middle of the near one, in level strokes that are long near us and short far off; near black under the quays and in what the towers throw on it."""
    S = stage(art)
    d = wet(art)[1]
    q = (p - (p > 8)) / (BEATS - 1)                         # the water holds still for the one pose in which the gust takes the umbrella
    rows = 7.31 * YY                                        # each row its own strokes
    short, mid, long_ = pvn((XX + 32 * q) / 4.0, rows, 8, 21), pvn((XX + 32 * q) / 8.0, rows, 4, 22), pvn((XX - 32 * q) / 16.0, rows, 2, 24)
    m = np.where(d < 9, short, np.where(d < 22, mid, long_))
    name, step = S.R.name, S.R.step
    sky, snow, red = name < 0, name == S.R.index('il_nightsnow'), name == S.R.index('il_oxblood')
    T.put(S.water, 'il_blackriver', np.where(sky, 1.8, np.where(snow, 2.4, whole(0.6 + 0.24 * step))))
    share = np.where(d < 9.5, 1.0, np.clip(0.95 - (d - 9.5) / 70.0, 0.2, 1.0)) * np.where(sky, 1.0, 0.8)
    middle = np.where(d < 9.5, 1.0, np.clip(1.3 - abs(XX - 22) / 24.0, 0.0, 1.0))
    lay = 1.0 - share * middle
    T.put(S.water & (m > lay), 'il_dusk', whole(4.7 - 0.075 * d - 0.7 * ~sky, 4))
    T.put(S.water & (m > lay + 0.30), 'il_dusk', whole(5.6 - 0.08 * d - 0.7 * ~sky, 4))
    T.put(S.water & red & (d < 20) & (XX < 25) & (mid > 0.5), 'il_oxblood', 1.6)
    if art not in _LIGHTS:
        _LIGHTS[art] = lights(art)
    broken = tale(art, p)['lump'] is not None
    for x, r, k, v in _LIGHTS[art]:
        if broken and x < 18 and r > PLAN[art]['edge'] - 14:    # the snow that falls in breaks up the lights there
            continue
        wide = k > 2 and float(np.sin(2 * np.pi * (q + float(_hash(x, r, 63))))) > -0.5
        T.put(S.water & box(x - wide, r, x + wide, r), 'il_goldpane', v)


# ---- our landing: snow, and a rail along its edge

RAIL = 13                                                   # rows from the landing's edge up to the top of the rail


def landing(T, art):
    P = PLAN[art]
    e = P['edge']
    n = vn(XX / 9.0, YY / 2.0, 1.0, 51) - 0.5
    on = YY >= e
    T.put(on, 'il_nightsnow', whole(5.4 + 1.2 * n, 2))
    for i, x in enumerate((57, 61)):                        # the way the figure came
        T.put(box(x, e + 2 + i % 2, x + 1, e + 2 + i % 2), 'il_nightsnow', 4.0)
    T.put(YY == e, 'il_nightsnow', 6.4)
    T.put(YY == e - 1, 'il_canyon', 0.6)                    # the stone edge under the snow
    top = e - RAIL
    for x in range(12, N, 19):
        T.put(box(x, top + 2, x + 1, e - 1), 'il_steel', 1.8)
        T.put(box(x, top + 2, x, e - 1), 'il_steel', 3.4)
    T.put(YY == top + 1, 'il_timber', 3.6)                  # a wooden rail with snow on it
    T.put(YY == top, 'il_nightsnow', whole(7.0 + 1.6 * (vn(XX / 6.0, 0 * YY, 1.0, 52) - 0.5), 2))
    T.put((YY == top - 1) & (vn(XX / 5.0, 0 * YY, 1.0, 53) > 0.52), 'il_nightsnow', 7.6)


# ---- the umbrella: one shape from a dome over a taut sheet to a bowl

WIDE, LONG = 10.6, 17.0                                     # half its width; from the hand to the hub
RIBS = (-1.0, -0.56, 0.06, 0.62, 1.0)


def brolly(T, hand, turn, h, snow, art, crisp=5):
    """hand: where the shaft is held; turn: degrees the shaft leans to the left; h: rows from the hub down to the rim, less than 0 when it is inside out; snow: rows of snow on it or in it."""
    th = np.radians(turn)
    ax, ay = -np.sin(th), -np.cos(th)                       # along the shaft, away from the hand
    hx, hy = hand[0] + ax * LONG, hand[1] + ay * LONG
    o = (np.arange(crisp) + 0.5) / crisp - 0.5
    votes = np.zeros((8, N, N))
    half = WIDE - 0.35 * max(0.0, -h) * 0.45
    for oy in o:
        for ox in o:
            px, py = XX + ox - hx, YY + oy - hy
            v = px * ax + py * ay
            u = -px * ay + py * ax                          # to the right when it is upright
            r = np.clip(abs(u) / half, 0, 1.2)
            bend = r ** (2.3 if h > 0 else 1.7)
            hang = np.zeros((N, N))                         # the cloth between two ribs' ends
            q = u / half
            for a, b in zip(RIBS, RIBS[1:]):
                m = (q >= a) & (q < b)
                hang[m] = np.sin(np.pi * (q[m] - a) / (b - a)) * min(1.0, abs(h) / 5.5)
            c = np.zeros((N, N), int)
            inside = r <= 1.0
            if h > 0:
                s = -h * bend
                low = -h - 0.9 + 1.7 * hang
                cloth = inside & (v <= s) & (v >= np.minimum(low, s - 1.3))
                span = np.clip(-v / h, 0.02, 1.3) ** (1 / 2.3)
            else:
                s = -h * bend
                top = -h + 0.9 - 1.6 * hang
                cloth = inside & (v >= s - 0.7) & (v <= np.maximum(top, s + 0.9))
                span = np.clip((v + 0.7) / max(-h, 0.8), 0.02, 1.3) ** (1 / 1.7)
            g = q / np.maximum(span, 0.05)
            c = np.where(cloth, np.where(g < RIBS[1], 1, np.where(g < RIBS[2], 2, np.where(g < RIBS[3], 3, 4))), c)
            if snow > 0:
                e = q - 0.07
                if h > 0:
                    reach = 0.24 + 0.135 * snow
                    lay = np.clip(1 - (abs(e) / reach) ** 2.4, 0, 1)
                    cap = (v > s - (0.5 + 0.28 * snow) * lay - 0.2) & (v <= s + (0.2 + 0.70 * snow) * lay ** 0.7) & (lay > 0) & inside
                else:
                    top = -h + 0.9 - 1.6 * hang
                    lay = np.clip(1 - (abs(e) / 0.84) ** 2.2, 0, 1)
                    cap = (v > top - 0.2) & (v <= -h - 0.4 + (0.5 + 0.72 * snow) * lay ** 0.8) & (lay > 0) & (v > s)
                c = np.where(cap, np.where(e > 0.42, 6, 5), c)
            for k in range(8):
                votes[k] += c == k
    k = np.argmax(np.concatenate([votes[:1] * 0.96, votes[1:]]), 0)
    # the shaft, its hook, and the pin that comes through the top
    a, b = (hx, hy), (hand[0] - ax * 3.0, hand[1] - ay * 3.0)
    n = 40
    for i in range(n + 1):
        t = i / n
        T.dot(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 'il_steel', 6.2)
    if h <= 0:                                              # the stays show below the cloth when it is inside out
        for sgn in (-1, 1):
            for i in range(9 if art or sgn < 0 else 5):     # on the face the near one ends short of the brow
                t = i / 8
                w, l = sgn * half * 0.52 * t, -3.2 + (3.2 - h * 0.34 - 0.6) * t
                T.dot(hx + ax * l - ay * w, hy + ay * l + ax * w, 'il_steel', 4.4)
    lit = {1: 5.6, 2: 5.0, 3: 4.2, 4: 3.4} if h > 0 else {1: 4.2, 2: 3.4, 3: 3.8, 4: 2.8}
    for c, v in lit.items():
        T.put(k == c, 'il_brolly', v)
    T.put(k == 5, 'il_nightsnow', 9.4)
    T.put(k == 6, 'il_nightsnow', 7.6)
    if h > 0 and snow < 3:
        T.dot(hx + ax * 1.0, hy + ay * 1.0, 'il_steel', 6.6)
    return k > 0


# ---- the figure, looking left; drawn looking right and turned. r R hair; e c earmuff and its band; s l S skin, lit, shaded; k eye; x a shut eye; n nose; m mouth
HEADS = {
    'fore': ['..crrr..',
             '.rcrrrr.',
             '.rcslll.',
             'rreeskl.',
             'rreellln',
             '.RSsslm.',
             '..RSsll.'],
    'up': ['..crrr..',
           '.rcsskl.',
           'rrceslln',
           'rreesll.',
           '.reeslm.',
           '.RSssll.',
           '..SSss..'],
}
SKIN = 4.9
INK = dict(r=('il_hair', 2.4), R=('il_hair', 1.6), c=('il_hair', 4.6), e=('il_wool', 7.6), s=('il_skin', SKIN), l=('il_skin', SKIN + 0.8), S=('il_skin', SKIN - 0.8), n=('il_skin', SKIN + 1.2), m=('il_skin', SKIN - 1.6),
           x=('il_skin', SKIN - 2.6), k=('il_hair', 0.0))
AT = {True: 47, False: 46}                                  # the column of the figure's middle
TALL = {True: 28, False: 26}


def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def figure(T, art, a):
    x, f = AT[art] + a.get('back', 0), PLAN[art]['foot']
    top = f - TALL[art] + 1
    n = top + 7                                             # the neck's row
    hem = f - 6
    for dx, v in ((1, 1.0), (-3, 1.8)):                     # legs and boots
        T.put(box(x + dx, hem, x + dx + 1, f - 3), 'il_denim', v)
        T.put(box(x + dx, f - 2, x + dx + 2, f), 'il_iron', 3.2 + 0.8 * v)
        T.put(box(x + dx - 1, f - 1, x + dx + 2, f), 'il_iron', 2.4 + 0.8 * v)
    coat = poly([(x - 2.4, n), (x + 3.4, n), (x + 5.0, n + 3), (x + 5.8, hem), (x - 4.8, hem), (x - 4.0, n + 3)])
    T.put(coat, 'il_seafoam', whole(6.2 - 1.6 * (XX > x + 2) + 0.7 * (XX < x - 2), 2))
    T.lift(coat & (np.mod(YY - n, 4) == 3), -1.2)           # its quilting
    T.lift(coat & (YY >= hem - 1), -0.8)
    sc = box(x - 3, n - 1, x + 3, n)
    T.put(sc, 'il_cloth_yellow', 4.0)
    T.lift(sc & (YY == n), -1.0)
    w = a.get('wind', 0)                                    # the scarf's end hangs behind, or streams out with the wind
    tail = {0: [(3, 1), (3, 2), (3, 3), (3, 4), (4, 5), (4, 6)], 1: [(4, 0), (5, 1), (6, 2), (7, 3), (8, 3)], 2: [(4, 0), (5, 0), (6, 0), (7, 1), (8, 1), (9, 0), (10, 0)], 3: [(4, 0), (5, 0), (6, 1), (7, 1), (8, 0), (9, 0), (10, 1)]}[w]
    for i, (dx, dy) in enumerate(tail):
        T.dot(x + dx, n + dy, 'il_cloth_yellow', 4.2 - 0.9 * (i % 3 == 2))
        T.dot(x + dx + (w == 0), n + dy + (w > 0), 'il_cloth_yellow', 3.0)
    rows = list(HEADS[a.get('head', 'fore')])
    if a.get('shut'):
        rows = [r.replace('k', 'x') for r in rows]
    if a.get('glad'):
        rows = [r.replace('slm', 'smm') for r in rows]
    if a.get('oh'):
        rows = [r.replace('m', 'x') for r in rows]
    T.sprite(rows, x - 4, n - 2, INK, flip=True)


def arm(T, art, a, hand):
    x, f = AT[art] + a.get('back', 0), PLAN[art]['foot']
    n = f - TALL[art] + 8
    sh = (x - 0.5, n + 3.4)
    hx, hy = hand
    gap = np.hypot(hx - sh[0], hy - sh[1])
    drop = max(0.0, 11.0 - gap) * 0.5
    el = ((sh[0] + hx) / 2 + 0.3 * drop, (sh[1] + hy) / 2 + drop)
    on = limb(sh, el, 1.8, 1.6) | limb(el, (hx + 1.2, hy + 0.4), 1.6, 1.3)
    T.lift(shifted(on, 0, 1) & ~on & T.isa('il_seafoam'), -1.6)
    T.put(on, 'il_seafoam', 6.6)
    T.lift(on & ~shifted(on, 0, 1), 0.8)
    T.lift(on & ~shifted(on, 0, -1), -1.2)
    x0, y0 = int(round(hx)), int(round(hy))
    T.sprite(['ab.', 'bbc', '.cc'], x0 - 1, y0 + 1, dict(a=('il_cloth_yellow', 5.4), b=('il_cloth_yellow', 4.4), c=('il_cloth_yellow', 3.0)))


# ---- the story

GUST = {9: 8, 10: 8, 11: 8, 12: 8, 20: 8, 21: 8, 22: 8, 23: 8}      # columns the wind carries the flakes: 64 in a loop


def load(p):
    """Rows of snow on the umbrella: it starts bare at pose 25 and grows until the gust, over the end of the loop."""
    k = (p - 25) % BEATS
    return min(4.0, round(0.55 * k) / 2 + (0.5 if k else 0)) if k <= 15 else 4.0


def tale(art, p):
    x, f = AT[art], PLAN[art]['foot']
    hand = [x - 8.0, f - TALL[art] + 1 + (11.0 if art else 11.5)]
    a = dict(turn=0.0, h=6.6 if art else 6.0, snow=load(p))
    if p in (7, 8):                                         # it grows heavy: it leans, and both the face and the hand notice
        a.update(turn=4.0, oh=1)
    if p == 9:
        a.update(turn=-8.0, wind=1, back=1, oh=1)
        hand[1] -= 1.6
    if p == 10:
        hand[1] -= 1.0 if art else 0.0
        a.update(turn=-15.0, h=2.6, wind=2, back=1, head='up', oh=1)
    if p == 11:
        a.update(turn=-8.0, h=-4.6, wind=3, back=1, head='up', oh=1)
    if p == 12:
        a.update(h=-5.6, wind=1, head='up', oh=1)
    if 13 <= p <= 16:
        a.update(h=-5.6, head='up' if p < 16 else 'fore')
    if p == 17:
        a.update(h=-5.6, turn=30.0)
    if p == 18:
        a.update(h=-5.6, turn=66.0)
    if p == 19:
        a.update(h=-5.6, turn=96.0, snow=2.0)
    if p in (20, 21):
        a.update(h=-5.6, turn=100.0 - 6 * (p - 20), snow=0, wind=p - 19)
    if p == 22:
        a.update(h=4.0, turn=84.0, snow=0, wind=2, back=1)
    if p == 23:
        a.update(turn=70.0, snow=0, wind=1, back=1, glad=1)
    if p == 24:
        a.update(turn=32.0, snow=0, glad=1)
    if 25 <= p <= 29:
        a.update(glad=1, shut=int(p in (27, 28)))
    if a['h'] < 0:                                          # it is lowered, to look into it
        hand[1] += (1.0 if art else 4.5) * {11: 0.8, 17: 0.8, 18: 0.3}.get(p, 1.0 if p < 18 else 0.0)
        a['h'] *= 1.0 if art else 0.88
    if 17 <= p <= 23:
        t = {17: 1, 18: 2, 19: 3, 20: 3, 21: 3, 22: 2, 23: 1}[p]
        hand[0] -= t
        hand[1] -= t * 1.5
    hand[0] += a.get('back', 0)
    a['hand'] = tuple(hand)
    a['lump'] = {19: (0, 'slide'), 20: (1, 'fall'), 21: (2, 'splash'), 22: (3, 'ring'), 23: (4, 'ring'), 24: (5, 'ring'), 25: (6, 'ring')}.get(p)
    return a


def drop(T, art, p, a):
    """The heap that slides out of the bowl, falls past the rail and goes into the river."""
    if not a['lump']:
        return
    k, kind = a['lump']
    e = PLAN[art]['edge']
    x, wy = 8, e - 5
    if kind == 'slide':
        on = limb((x + 7, e - 15), (x + 3, e - 9), 3.0, 2.0) | box(x, e - 6, x + 1, e - 5)
        T.put(on, 'il_nightsnow', 9.0)
        T.put(on & ~shifted(on, 0, -1), 'il_nightsnow', 7.0)
    if kind == 'fall':
        on = limb((x + 1, e - 9), (x, e - 6), 1.6, 2.5) & (vn(XX / 1.7, YY / 1.7, 1.0, 72) > 0.18)
        T.put(on, 'il_nightsnow', 8.6)
        T.put(on & ~shifted(on, -1, 0), 'il_nightsnow', 6.6)
        for dx, dy in ((4, -12), (-2, -11), (3, -8)):
            T.dot(x + dx, e + dy, 'il_nightsnow', 7.6)
    if kind == 'splash':
        for dx, dy in ((-5, 0), (-4, 0), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-3, -1), (-2, -1), (-1, -1), (0, -1), (-3, -2), (-2, -2), (-5, -3), (-1, -4), (3, -2), (5, -1)):
            T.dot(x + dx, wy + dy, 'il_nightsnow', 8.4 if dy else 6.6)
    if kind == 'ring':
        rx, ry = 2.0 + 2.2 * (k - 2), 1.0 + 0.6 * (k - 2)
        r = np.hypot((XX - x) / rx, (YY - wy) / ry)
        on = (abs(r - 1) < 0.9 / rx + 0.12) & (vn(XX / 2.6, YY, 1.0, 74) > 0.26) & (YY < e - 1)
        T.put(on & T.isa('il_blackriver', 'il_dusk', 'il_goldpane'), 'il_nightsnow', 6.2 - 0.7 * (k - 2))


# ---- snow in the air

def lightness(im):
    c = im / 255.0
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(np.maximum(v, 0.0089)) - 16


def flakes(p, art):
    """Snow in the air: (column, row, near). Near flakes sink two rows a pose, far ones one; the gusts carry all of them 64 columns in a loop, so that each comes back to its place."""
    blown = sum(v for k, v in GUST.items() if k <= p)
    out = []
    for i in range(30):
        close = i % 5 == 0
        x, y = 64 * float(_hash(i, 1, 95)), 64 * float(_hash(i, 2, 95))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + blown + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def snowfall(im, art, p, clear):
    """A far flake lies at most 19 L* over what is behind it; none in front of the figure or the umbrella."""
    L = lightness(im)
    steps = np.arange(3.0, 9.1, 0.5)
    lit = lightness(np.array([rgb(pk.shade('il_nightsnow', s)) for s in steps], float))
    for x, y, close in flakes(p, art):
        if clear[y, x] or L[y, x] > 62:
            continue
        k = np.nonzero(lit <= L[y, x] + (34 if close else 19))[0]
        im[y, x] = rgb(pk.shade('il_nightsnow', float(steps[k.max() if len(k) else 0])))


def lamplight(im, art):
    """A lamp behind us, out of the picture: a soft pool of gold on the landing's snow, mixed in by each pixel's own brightness."""
    P = PLAN[art]
    r = np.hypot((XX - 49) / 30.0, (YY - P['foot'] - 1) / 9.0)
    a = np.round(0.62 * np.clip(1.15 - r, 0, 1) * (YY >= P['edge']) * 16) / 16
    lum = im @ [0.299, 0.587, 0.114]
    im += (np.array([255.0, 186.0, 112.0]) * np.clip(0.22 + 0.62 * lum[..., None] / 110.0, 0, 1) - im) * a[..., None]


_STILL = {}


def scene(p, art):
    p %= BEATS
    a = tale(art, p)
    T = stage(art).T.copy()
    river(T, art, p)
    drop(T, art, p, a)
    if art not in _STILL:
        _STILL[art] = Tones()
        landing(_STILL[art], art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    _STILL[art].lay(im)
    lamplight(im, art)
    F = Tones()
    figure(F, art, a)
    brolly(F, a['hand'], a['turn'], a['h'], a['snow'], art)
    arm(F, art, a, a['hand'])
    snowfall(im, art, p, F.step >= 0)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('il_dusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
