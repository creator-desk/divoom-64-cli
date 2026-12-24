"""lakefront-sea-smoke: a gull keeps its patch of sun on the piled ice while steam drifts off Lake Michigan at a bitter cold sunrise; Illinois, the opener, on a 64x64 LED panel.

The picture. We stand at a lakefront point north of the city and look south along the water. The sun has just come up outside the picture at the left; the wind blows from the right. The lake is open and steel blue, and low torn columns of steam lean over it, blue at the foot and rose where they rise into the light.
Chicago is a row of low pink-grey blocks of no known outline. In front lies the shore, heaped with round glazed ice, with one flat place in the sun and a smooth polished slope beside it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A gull rests on one leg in the sun, eyes shut. A bank of steam comes ashore; the gull stretches its neck until only its head stands out. A second head comes along over the steam, like a periscope. When the bank has passed, two gulls stand bill to bill. The newcomer turns round as if nothing were
the matter and backs, step by step, into the sun; the first gives way a step at a time. There the newcomer shuts its eyes and lifts one leg, and that was the leg that held it: it slides down the polished ice, still on one leg, still dignified, and out of the picture. The first watches it go, sidles back and settles.

How the loop closes. The second gull leaves at the right, down the slope, and that is where its head comes from again in the next steam: it tries every time, and the slope is polished before it starts. The first ends in the very drawing and column it began in. The far steam moves one column a pose and repeats every 32, the near steam two and repeats every 64, the ripples
two and repeat every 32 and 64, so each is back in its place after 32 poses. The bank crosses the whole panel once and is out of sight at both ends of the loop.

The face. The horizon lies 15 rows lower than in the art, on row 38, and nothing changes at x 10-54 above row 28: the clock and date have clear steel blue sky and the light text pair. Both versions share the same gulls and the same tale.

Facts, from written sources (the weather service as quoted by NBC Chicago, the encyclopedia's and SKYbrary's pages on sea smoke and steam devils, the bird guides of National Geographic, Audubon and the RSPB, Stanford's essay on how birds keep warm, pages on Montrose Point). Sea smoke forms when bitterly cold air mixes with the thin mild damp layer on open
water; it is shallow, a few metres to some tens. A herring gull is 55 to 66 cm long, with a grey back, black wing tips, pink legs and a yellow bill with a red spot; on ice it may stand on one leg, which halves the bare skin that loses heat. The city stands south of Montrose Point across the water. By reckoning the sun rises there about 32 degrees south of east on 20 December.

Sizes. The gull is 19 px long, so 32 px to the metre where it stands and 1.4 px to the degree; the near steam columns come to 2 to 4 m, the far ones to 4 to 8 m, and both the near columns and the bank move at a little over 1 m a second, a light breeze.

Where it departs from them. A tower of 440 m some 9 km off would be 4 px high; the tallest here is 10, so that the city can be read. A winter gull's head is streaked with brown; here it stays white. The ice at the water's edge is no place for people, and nobody is on it.

Set here for the series: the il_* ramps and the text pairs; `plume` and `steam`, `bank`, `lump`, `shore`, `city`, `lake`, `gull`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lakefront-sea-smoke'
FRAMES, SPEED = 48, 200
META = {"title": "Sea Smoke", "category": "nature",
        "description": "At a bitter cold sunrise steam drifts off Lake Michigan past Chicago's far pink towers, and two gulls want the same patch of sun on the ice. "
                       "#chicago #winter #pixelart"}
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
FINE = ('il_sunrise', 'il_seasmoke', 'il_lake', 'il_shoreice', 'il_sunice', 'il_greenriver', 'il_brownriver', 'il_slate', 'il_dusk', 'il_night', 'il_bluehour', 'il_morning', 'il_late', 'il_overcast',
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


# ---- the plan of each version

# hor: the horizon's row; top: the row of the ice under the gull's feet on the flat; low: rows the shore's slope drops to the right edge; high: rows the steam on the lake may rise over the horizon
PLAN = {
    True: dict(hor=23, top=46, low=11.0, high=9, sky=[(0, 1.2), (6, 2.6), (12, 4.8), (17, 7.2), (22, 9.4)]),
    False: dict(hor=38, top=55, low=7.0, high=6, sky=[(0, 0.8), (14, 1.7), (24, 2.7), (27, 4.2), (31, 6.6), (37, 9.2)]),
}


def surf(art, x):
    """The row of the ice's surface: flat where the sun falls, then a smooth round slope down to the right edge."""
    P = PLAN[art]
    return P['top'] + P['low'] * np.clip((np.asarray(x, float) - 28) / 36.0, 0, 1.6) ** 1.5 + 5.0 * np.clip((5 - np.asarray(x, float)) / 9.0, 0, 1) ** 1.6


# ---- the city, far off: columns, width, height, and which way the roof steps
BLOCKS = [(0, 5, 2), (7, 4, 3), (11, 3, 2), (16, 5, 3), (21, 3, 5), (25, 4, 4), (29, 3, 7), (32, 4, 5), (36, 3, 10), (39, 4, 6), (44, 4, 8), (48, 5, 5), (54, 3, 6), (57, 4, 3), (62, 2, 2)]


def city(T, art):
    H = PLAN[art]['hor']
    T.put((YY >= H - 1) & (YY < H), 'il_farcity', 4.5)
    for i, (x, w_, h) in enumerate(BLOCKS):
        tone = 4.6 + 0.9 * float(_hash(i, 2, 3))
        T.put(box(x, H - h, x + w_ - 1, H - 1), 'il_farcity', whole(tone, 2))
        T.put(box(x, H - h, x, H - 1), 'il_farcity', whole(tone + 2.2, 2))
        if w_ > 2 and i % 3 == 0:
            T.put(box(x + 1, H - h - 1, x + 1, H - h - 1), 'il_farcity', whole(tone, 2))
    for x, up in ((22, 2), (30, 4), (37, 7), (46, 3), (55, 2)):
        T.dot(x, H - up, 'il_farcity', 9.6)


# ---- the lake

def lake(T, art, p):
    H = PLAN[art]['hor']
    d = YY - H
    wet = d >= 0
    q = p / BEATS
    far = np.clip(d / 14.0, 0.15, 1.0)
    n = pvn((XX + 64.0 * q) / (4.0 + 4.0 * (d > 5)), np.floor(YY / 1.0), 8, 21) - 0.5
    base = np.interp(d, [0, 2, 6, 14, 26], [6.6, 5.2, 4.2, 3.4, 2.8])
    glow = 1.7 * np.exp(-((XX - 6) / 20.0) ** 2) * np.exp(-d / 12.0)       # the bright sky low on the left, kept by the water
    T.put(wet, 'il_lake', whole(base + glow + 2.4 * n * far, 2))


# ---- steam: each layer is one drawing that repeats and slides to the left with the wind

# foot: rows from the horizon to where it leaves the water; wide: columns after which it repeats; step: columns a pose; cols: the columns of steam: (column of the foot, height, half width, rows its foot stands lower)
LAYERS = [dict(foot=(3, 3), wide=32, step=1, seed=4, lean=0.5, most=0.75, cols=[(4, 9, 1.7, 0), (15, 5, 1.4, 1), (24, 7, 1.9, 0)]),
          dict(foot=(13, 9), wide=64, step=2, seed=13, lean=0.65, most=0.86, cols=[(7, 15, 3.0, 0), (22, 10, 2.5, -3), (39, 18, 3.7, 1), (55, 12, 2.8, -2)])]


def plume(foot, L, high):
    """How thick a layer's steam stands at each pixel of its strip, and its tone: low torn columns of unlike height that widen, thin out and lean with the wind; blue where they leave the water, rose as they rise into the light, brightest on the side of the sun."""
    over = foot - YY
    W = L['wide']
    thick, side = np.zeros((N, N)), np.zeros((N, N))
    for i, (x, h, w_, sink) in enumerate(L['cols']):
        up = over + sink
        h = min(h, high)
        t = np.clip(up / h, 0, 1.5)
        mid = x - L['lean'] * np.maximum(up, 0) ** 1.12 + 1.3 * np.sin(up / 2.3 + 2.1 * i)
        d = (XX - mid + W / 2) % W - W / 2
        wide = w_ * (0.9 + 1.0 * t) + 1.8 * np.clip(1 - abs(up) / 2.0, 0, 1)
        rag = pvn(XX / 3.2, YY / 2.2, W / 3.2, L['seed'] + i) - 0.5
        m = np.clip(1.25 - abs(d) / wide + 1.7 * rag * (0.5 + t), 0, 1) * np.clip(1.35 - 1.05 * t, 0, 1) * np.clip(1.2 + up / 1.6, 0, 1)
        side = np.where(m > thick, d / wide, side)
        thick = np.maximum(thick, m)
    mist = pvn(XX / 4.0, YY / 1.5, W / 4.0, L['seed'] + 9)    # the thin torn sheet the columns grow out of
    low = np.clip(2.0 * mist - 0.8, 0, 1) * np.clip(1 - abs(over - 0.3) / 2.4, 0, 1)
    side = np.where(low > thick, 0.3, side)
    rise = np.clip(over / min(max(h for _, h, _, _ in L['cols']), high), 0, 1)
    return np.maximum(thick, low), 4.6 + 2.6 * rise + 1.7 * (side < -0.35) * (rise > 0.12) - 0.8 * (side > 0.45)


_PLUMES = {}


def steam(im, art, p):
    P = PLAN[art]
    for i, L in enumerate(LAYERS):
        if (art, i) not in _PLUMES:
            _PLUMES[art, i] = plume(P['hor'] + L['foot'][not art], L, P['high'] + L['foot'][not art])
        at = (np.arange(N) + L['step'] * p) % L['wide']
        t, s = (k[:, at] for k in _PLUMES[art, i])
        a = L['most'] * (np.floor(np.clip(t, 0, 0.8) * 6.25) / 5)[..., None]       # five levels
        im = im * (1 - a) + colours('il_seasmoke', whole(s, 2)) * a
    return im


# ---- the shore: round heaps of ice

# far lumps along the water's edge and near ones in front of the flat: middle column, rows above (-) or below the flat's row, half width, half height, tone
BEHIND = [(-1, -4, 6, 4, 4.2), (6, -2, 5, 3, 3.8), (62, 4, 6, 4, 3.8), (55, 4, 5, 3, 3.6)]
FRONT = [(3, 9, 8, 6, 4.2), (18, 12, 9, 6, 4.0), (46, 14, 9, 5, 3.6), (33, 13, 7, 6, 3.8), (61, 17, 8, 6, 3.4), (10, 18, 7, 5, 3.6), (26, 19, 8, 5, 3.4), (49, 21, 7, 5, 3.2), (2, 23, 7, 5, 3.4), (17, 25, 8, 5, 3.2), (37, 25, 8, 5, 3.0), (59, 26, 7, 5, 2.8)]


def lump(T, cx, cy, rx, ry, tone, seed):
    """One heap of ice, glazed: a squarish round body, blue and clear in its shade, lit from the upper left, with a dark gap round its foot and a hard glint."""
    dx, dy = (XX + 0.5 - cx) / rx, (YY + 0.5 - cy) / ry
    ang = np.arctan2(dy, dx)
    r = (abs(dx) ** 2.6 + abs(dy) ** 2.6) ** (1 / 2.6) * (1 + 0.08 * np.sin(3 * ang + seed) + 0.06 * np.sin(5 * ang + 2 * seed))
    T.lift((r >= 1) & (r < 1.0 + 1.6 / min(rx, ry)) & (dy > -0.5), -1.6)
    on = r < 1
    z = np.sqrt(np.clip(1 - r * r, 0, 1))
    lit = -0.62 * dx - 0.78 * dy + 0.22 * z
    T.put(on, 'il_shoreice', whole(tone + 3.4 * lit + 1.0 * (vn(XX / 2.2, YY / 1.8, 1.0, seed) - 0.5), 2))
    edge = on & ~shifted(on, 1, 1) & (dx < 0.15) & (dy < 0.1) & (vn(XX / 2.6, YY / 2.6, 1.0, seed + 4) > 0.36)
    T.put(edge, 'il_sunice', whole(6.6 - 2.0 * (dx + 0.5), 2))                # low sun along the upper left
    gx, gy = int(cx - 0.42 * rx), int(cy - 0.40 * ry)
    T.put(box(gx, gy, gx + 1, gy) & on, 'il_shoreice', 9.0)
    return on


SPOT = (12, 31)                                                             # the first patch of sunlight: columns


def sunlit(T, d):
    """The sun on the flat: a ragged slanting patch that spills over the edge onto the heaps below. d: rows under the surface."""
    a, b = SPOT
    m, half = (a + b + 1) / 2, (b - a + 1) / 2
    in_ = 1 - abs(XX + 0.5 - m + 0.4 * d) / half                                                # 0 at the ends of the patch, 1 in its middle
    deep = 2.2 + 3.0 * np.clip(in_ * 1.6, 0, 1) + 4.0 * (vn(XX / 3.4, YY / 3.0, 1.0, 44) - 0.5)
    on = (d >= 0) & (d < deep) & (in_ > 0)
    face = T.step.copy()
    T.put(on, 'il_sunice', whole(9.4 - 1.25 * d - 2.4 * np.clip(0.3 - in_, 0, 1) / 0.3, 2))
    T.put((d >= 3) & (d < 9) & (in_ > 0) & (face > 4.6), 'il_sunice', whole(np.clip(face + 0.6 - 0.25 * d, 3.0, 7.5), 2))    # below, only the faces that look at it


def shore(T, art):
    P = PLAN[art]
    t = P['top']
    for i, (x, y, a, b, s) in enumerate(BEHIND):
        lump(T, x, t + y, a, b, s, 3 + i)
    top = np.round(surf(art, np.arange(N) + 0.5))[None, :]
    d = YY - top
    on = d >= 0
    T.put(on, 'il_shoreice', whole(np.interp(d, [0, 1, 3, 7, 12], [7.0, 5.6, 4.4, 2.8, 2.0]) - 0.02 * XX + 1.3 * (vn(XX / 5.0, YY / 2.2, 1.0, 8) - 0.5), 2))
    # the slide: smooth ice, polished by the same feet every morning
    slope = on & (XX >= 33)
    T.put(slope & (d == 0), 'il_shoreice', 8.0)
    T.put(slope & (d >= 1) & (d <= 2), 'il_shoreice', whole(5.0 - 0.8 * (d - 1), 2))
    for i, (x, y, a, b, s) in enumerate(FRONT):
        lump(T, x, t + y * (0.82 if art else 0.72), a, b, s, 11 + i)
    sunlit(T, d)


# ---- the gulls, drawn looking right

GULL = {
    'rest': ['............www.....',
             '...........wwwww....',
             '......ggggwwwxxwyy..',
             '....ggggggwwwwwwyyr.',
             '...gggggggvwwwww....',
             '..ggggggggGvwwwww...',
             'kkGGggggggGwwwwwv...',
             '.kkkkGGGGGGvwwwwv...',
             '...wwvkkGGvvvwwvs...',
             '.....vvvvvvvvvss....',
             '.......sssssss......',
             '..........l.........',
             '..........l.........',
             '..........lf........'],
    'body': ['..........wwwwwv....',
             '......ggggwwwwww....',
             '....gggggggwwwww....',
             '..ggggggggggwwwwv...',
             'kkGGgggggggGwwwwv...',
             '.kkkkGGGGGGvvwwvs...',
             '...wwvkkGGvvvvvs....',
             '.....vvvvvvvvss.....',
             '.......ssssss.......'],
}
# turning round: for one pose it shows us its back, its head already round, the wing tips crossed over the tail
GULL['away'] = ['........www.........',
                '.......wwwww........',
                '.......wwwewyy......',
                '.......wwwwwyyr.....',
                '.......vwwwv........',
                '......vwwwwwv.......',
                '.....ggggggggg......',
                '....ggggggggggG.....',
                '....gggggGggggG.....',
                '....GgggGGGgggG.....',
                '.....GgGkGkGgG......',
                '......vvkkkvv.......',
                '.......svkvs........'] + ['.......l...l........'] * 2 + ['.......ll..ll.......']
HEAD = {
    'on': ['............www.....',
           '...........wwwww....',
           '...........wwwewyy..',
           '...........wwwwwyyr.',
           '...........vwwww....'],
    'shut': ['............www.....',
             '...........wwwww....',
             '...........wwxxwyy..',
             '...........wwwwwyyr.',
             '...........vwwww....'],
}
NECK = ['...........wwwww....']
LEGS = {
    'two': ['........l...l.......',
            '........l...l.......',
            '........lf..lf......'],
    'one': ['..........l.........',
            '..........l.........',
            '..........lf........'],
    'wide': ['.......l.....l......',
             '......l......l......',
             '......lf.....lf.....'],
}
INK = dict(w=('il_gull', 7.4), v=('il_gull', 4.8), s=('il_gull', 3.2), g=('il_gullback', 5.4), G=('il_gullback', 4.0), k=('il_gullback', 0.2), y=('il_paint_yellow', 5.6), r=('il_paint_red', 5.4), e=('il_hair', 0.0), x=('il_slate', 1.6), l=('il_gullleg', 5.0), f=('il_gullleg', 5.6))
FOOT = 10                                                                   # the column of the sprite over which it stands


def drawing(name):
    if name in GULL:
        return GULL[name]
    head, neck, legs = name.split()
    return HEAD[head] + NECK * int(neck) + GULL['body'] + LEGS[legs]


# pose by pose: the owner of the spot (drawing, column of its feet), then the other gull (drawing, column, looks left)
A = [('rest', 21)] * 3 + [('on 0 one', 21), ('on 1 one', 21)] + [('on 2 one', 21)] * 7 + [('on 1 two', 21), ('on 1 two', 21), ('on 0 two', 21), ('on 0 wide', 18), ('on 0 wide', 18), ('on 0 wide', 14), ('on 0 wide', 14), ('on 0 two', 11), ('on 0 two', 11)] + \
    [('on 1 two', 11)] * 7 + [('on 1 wide', 14), ('on 0 wide', 18), ('on 0 two', 21), ('on 0 one', 21)]
B = {6: ('on 2 two', 64, 1), 7: ('on 2 two', 58, 1), 8: ('on 2 two', 52, 1), 9: ('on 2 two', 47, 1), 10: ('on 2 two', 43, 1), 11: ('on 2 two', 41, 1), 12: ('on 1 two', 41, 1), 13: ('away', 41, 0), 14: ('on 0 wide', 38, 0), 15: ('on 0 wide', 38, 0), 16: ('on 0 wide', 34, 0),
     17: ('on 0 wide', 34, 0), 18: ('on 0 two', 31, 0), 19: ('shut 0 one', 31, 0), 20: ('shut 0 one', 33, 0), 21: ('on 0 one', 36, 0), 22: ('on 0 one', 40, 0), 23: ('on 0 one', 45, 0), 24: ('on 0 one', 50, 0), 25: ('on 0 one', 55, 0), 26: ('on 0 one', 60, 0),
     27: ('on 0 one', 65, 0), 28: ('on 0 one', 70, 0)}
assert len(A) == BEATS


def gull(T, art, name, x, left=0):
    rows = drawing(name)
    foot = int(round(float(surf(art, x + 0.5)))) - 1
    on = T.sprite(rows, x - (19 - FOOT if left else FOOT), foot, INK, flip=bool(left))
    T.lift(on & (XX >= SPOT[0]) & (XX <= SPOT[1]) & T.isa('il_gull'), 1.4)          # white feathers in the sun
    T.lift(on & (XX >= SPOT[0]) & (XX <= SPOT[1]) & T.isa('il_gullback') & (T.step > 1), 0.8)


# ---- the bank: one body of steam that comes ashore from the right, rolls over the flat and goes on over the water

LONG, PACE, COMES = 84, 12, 2                                               # columns from its front to its end, columns a pose, the pose at which its front stands on the right edge


def bank(im, art, p):
    P = PLAN[art]
    front = N - PACE * (p - COMES)
    u = XX - front                                                          # columns behind the front
    q = PACE * p
    top = P['top'] - 10.0 + 12.0 * (1 - np.sqrt(np.clip(u / 20.0, 0, 1))) + 10.0 * (1 - np.sqrt(np.clip((LONG - u) / 28.0, 0, 1))) - 4.6 * (vn((XX + q) / 7.0, 0 * XX, 1.0, 31) - 0.5) - 3.0 * (vn((XX + q) / 3.0, YY / 2.0, 1.0, 32) - 0.5)
    low = np.maximum(surf(art, XX), P['top']) + (7.0 if art else 5.5) - 6.0 * (1 - ease(u / 22.0)) - 6.0 * (1 - ease((LONG - u) / 26.0)) + 3.0 * (vn((XX + q) / 6.0, 0 * XX, 1.0, 33) - 0.5)
    inside = np.minimum(np.minimum(YY - top, low - YY), np.minimum(u, LONG - u - 5.0 + 0.9 * (YY - P['top'])) * 0.45 + 2.6 * (vn(YY / 2.7, XX / 9.0, 1.0, 35) - 0.5))
    a = np.select([inside > 1.5, inside > 0.5, inside > -0.6], [0.94, 0.66, 0.33], 0.0)[..., None]
    roll = vn((XX + q) / 9.0 + YY / 14.0, YY / 4.0, 1.0, 34) - 0.5
    tone = 6.4 - 0.13 * (YY - P['top'] + 10) + 2.6 * roll + 1.0 * (YY - top < 1.6)
    return im * (1 - a) + colours('il_seasmoke', whole(tone, 2)) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        P = PLAN[art]
        T.put(YY >= 0, 'il_sunrise', whole(sky_steps(P['sky'], YY), 4))
        city(T, art)
        S = Tones()
        shore(S, art)
        _STILL[art] = T, S
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T, S = (t.copy() for t in still(art))
    lake(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = steam(im, art, p)
    if p in B:
        gull(S, art, *B[p])
    gull(S, art, *A[p])
    S.lay(im)
    return bank(im, art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sea smoke')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('il_sunrise', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
