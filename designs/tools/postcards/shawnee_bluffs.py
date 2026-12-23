"""shawnee-bluffs: two chickadees climb a warm lump to meet the first sun among the sandstone pillars of southern Illinois, and the lump is a hawk; Illinois, held for 2028, on a 64x64 LED panel.

The picture. We stand on a ledge of a sandstone bluff in the Shawnee Hills just after a clear, frosty sunrise and look out over bare woods, ridge behind ridge, each dark along its crest and paler where cold air lies in the valley. The sun is outside the picture at the left. It has reached the pillars first:
rounded blocks with overhanging caps, cut by upright joints, rust-coloured bands running through all of them at the same levels, small cedars and a bare oak on top. Their right sides are still in blue shade with a rim of frost, and so are their feet, the woods and the ledge in front, where a red-tailed hawk sleeps, fluffed up.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The edge of the shade creeps down toward the ledge. Two chickadees come in behind the hawk, take it for a warm stone and climb it a step at a time, tail, back, shoulder and crown, because the highest seat is the first in the sun. The light reaches them and they puff up. Then it reaches
the lump, and the lump opens one eye. The bird on the crown leans over the brow and looks into it. Nobody moves for a moment; then both leave by the way they came, the hawk looks round after them, and shuts its eyes again.

How the loop closes. The shade's edge comes back up because the top of a low cloud bank drifts across the young sun: it sinks while the sun clears one hump and rises with the next. The frost does not melt in so short a time; it turns gold in the sun and blue again in the shade. The two small birds fly off to the right, and from the right they come in again.
Nothing else moves, so every pose is back in its place after 32.

The face. The far crest lies ten rows lower than in the art and the pillars stand in the lower half and in the left corner. Nothing changes at x 10-54 above row 28, and no rock or branch comes within two columns of the date; the bare oak is left out there.

Facts, from written sources (Scientific American's Rosetta Stones and an encyclopedia on the Garden of the Gods Wilderness and on iron banding, the Illinois Department of Natural Resources' bird pages, Audubon, the national vegetation classification). The rock is Pounds Sandstone of the early Pennsylvanian; iron moved by ground water stained it in curling bands
that resist the weather better than the pale rock between them. The bluffs stand about 100 feet over the woods, single pillars about 30. Blackjack oak and red cedar grow on the ledges. The red-tailed hawk is there all year and is 48 to 64 cm long. The chickadee of southern Illinois is the Carolina chickadee, 11 to 12 cm long.

Sizes. The hawk stands 17 px high with its tail, so about 32 px to the metre on the ledge; a chickadee comes to 4 px and is drawn 6 to 7 long, half as large again, so that its cap and cheek can be seen. The left pillar shows 45 rows in the art; at 10 to 12 m it stands some 14 m away.

Where it departs from them. These are invented rocks and no named one is shown. A grown hawk's eye is dark brown; here it is amber, so that one can see it open. The shade's edge moves in seconds what takes the sun some minutes. Chickadees climbing a hawk is a joke, not a habit.

New here: the ramps `il_frostdawn`, `il_sandsun`, `il_sandshade`, `il_frost`, `il_farhill`, `il_bareoak`, `il_hawk`, `il_hawkbreast`, `il_rusttail`; `rocks` with `ROCKS` and `BEDS`, `trees`, `hills`, `crowns`, `slab` and `near`, `birds`, `edge`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'shawnee-bluffs'
FRAMES, SPEED = 48, 200
META = {"title": "Shawnee Hills", "category": "nature",
        "description": "At a frosty sunrise in southern Illinois the first sun reaches sandstone pillars above a sea of bare hills, and two chickadees climb a warm lump to meet it. The lump is a hawk. "
                       "#illinois #sunrise #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new for this design
    'il_frostdawn': pk.make_ramp(['#163858', '#285A7C', '#6496A4', '#C2CEAC', '#F6D494', '#FFECC0']),
    'il_sandsun': pk.make_ramp(['#562238', '#92402E', '#CC6C32', '#F0A04C', '#FCCB80', '#FFEEC4']),
    'il_sandshade': pk.make_ramp(['#1E1C3E', '#3A3458', '#5E5474', '#8A7C92', '#B4A8B2', '#DCD4D4']),
    'il_frost': pk.make_ramp(['#4C6A9C', '#7896C0', '#A6C0DA', '#CCDEE8', '#F4E6D4', '#FFF2D0']),
    'il_farhill': pk.make_ramp(['#2A3560', '#454C78', '#6A6A90', '#9889A0', '#D0A8A0', '#F6CE9C']),
    'il_bareoak': pk.make_ramp(['#1E1830', '#382A40', '#5A4250', '#80605C', '#B08A70', '#E6BE8C']),
    'il_hawk': pk.make_ramp(['#1A1424', '#36263A', '#5E3E3C', '#8E5C3C', '#C48C50', '#F0CC8C']),
    'il_hawkbreast': pk.make_ramp(['#4C4C70', '#7C7C98', '#A8A4B0', '#D4CABC', '#F4E6C8', '#FFF6E0']),
    'il_rusttail': pk.make_ramp(['#3E1A2C', '#702C30', '#A84A30', '#D4743C', '#F0A264', '#FCD4A0']),
    # ==== from the series' opener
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
FINE = ('il_frostdawn', 'il_farhill', 'il_sunrise', 'il_seasmoke', 'il_lake', 'il_shoreice', 'il_sunice', 'il_greenriver', 'il_brownriver', 'il_slate', 'il_dusk', 'il_night', 'il_bluehour', 'il_morning', 'il_late', 'il_overcast',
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

# hor: the row of the farthest crest; sky: (row, step); rest, full: the row of the shade's edge on the pillars at rest and at its lowest; perch: the row of the stone under the hawk's feet, at: its column
PLAN = {
    True: dict(hor=27, sky=[(0, 0.6), (8, 2.0), (15, 4.4), (21, 7.0), (27, 9.0)], rest=44, full=51, perch=56, at=41),
    False: dict(hor=37, sky=[(0, 0.4), (14, 1.3), (25, 2.2), (30, 5.2), (37, 9.0)], rest=52, full=58, perch=59, at=42),
}

# ---- the pillars

# each rock: its left and right edge as (row, column) points from the top down, the columns of its upright joints, and how much paler it is with distance. The levels of the beds run through all of them
ROCKS = {
    True: [
        dict(left=[(24, 59), (25, 57), (26, 54), (29, 53), (30, 55), (37, 54), (38, 52), (41, 52), (42, 53), (60, 52)], right=[(24, 66), (60, 66)], joints=[(60, 26, 43)], far=0.7),
        dict(left=[(22, 24), (23, 22), (24, 21), (26, 21), (27, 23), (33, 23), (34, 22), (40, 21), (42, 22), (60, 20)], right=[(22, 32), (23, 35), (24, 37), (26, 37), (27, 36), (33, 36), (34, 37), (38, 37), (41, 34), (60, 34)], joints=[(28, 28, 36), (31, 36, 40)], far=0.0),
        dict(left=[(8, 5), (9, 2), (10, 1), (14, 1), (15, 3), (17, 4), (18, 2), (27, 2), (28, 1), (33, 1), (34, 2), (41, 2), (42, 1), (60, 0)],
             right=[(8, 12), (9, 15), (10, 16), (13, 16), (15, 13), (17, 13), (18, 20), (19, 22), (22, 22), (23, 21), (28, 20), (33, 21), (34, 19), (40, 19), (42, 20), (60, 21)], joints=[(8, 16, 33), (14, 18, 45)], far=0.0),
    ],
    False: [
        dict(left=[(32, 59), (33, 57), (34, 54), (37, 53), (39, 53), (40, 55), (44, 55), (45, 53), (48, 53), (49, 54), (63, 53)], right=[(32, 66), (63, 66)], joints=[(60, 34, 50)], far=0.7),
        dict(left=[(32, 21), (33, 19), (34, 18), (36, 18), (37, 20), (43, 20), (44, 19), (49, 18), (50, 19), (63, 18)], right=[(32, 29), (33, 32), (34, 34), (36, 34), (37, 33), (43, 33), (44, 34), (47, 34), (50, 32), (63, 32)], joints=[(26, 38, 45), (28, 47, 55)], far=0.0),
        dict(left=[(14, 1), (15, -1), (63, -1)], right=[(14, 9), (15, 12), (16, 13), (19, 13), (20, 12), (24, 12), (25, 14), (26, 15), (29, 15), (30, 14), (37, 13), (38, 15), (44, 15), (45, 14), (63, 16)], joints=[(4, 23, 43), (10, 28, 54)], far=0.0),
    ],
}
# the grooves between the beds: rows, and how dark each is
BEDS = {True: [(14, 1.0), (20, 0.4), (26, 1.0), (34, 0.9), (41, 0.8), (47, 0.5)], False: [(20, 1.0), (30, 0.5), (36, 1.0), (44, 0.9), (50, 0.8), (56, 0.5)]}


def rocks(art):
    """The pillars twice: (sun, shade), each a Tones of the rock only."""
    A, B = Tones(), Tones()
    dip = np.round(1.6 * (vn(XX, 0 * YY, 9.0, 41) - 0.5))
    for n, R in enumerate(ROCKS[art]):
        jag = lambda seed: np.round(1.7 * (vn(0 * XX + 9 * n, YY, 2.2, seed + n) - 0.5) * (YY > R['left'][0][0] + 4))
        xl = np.round(np.interp(YY, [r for r, _ in R['left']], [c for _, c in R['left']])) + jag(60)
        xr = np.round(np.interp(YY, [r for r, _ in R['right']], [c for _, c in R['right']])) + jag(70)
        on = (YY >= R['left'][0][0]) & (XX >= xl) & (XX <= xr)
        swirl = YY * 0.36 + 3.0 * vn(XX + 31 * n, YY, 8.0, 40 + n) + 0.05 * XX
        ring = swirl - np.floor(swirl)
        grain = vn(XX, YY * 1.4, 2.8, 50 + n) - 0.5
        groove = np.zeros((N, N))
        for r, k in BEDS[art]:
            groove = np.maximum(groove, k * (YY == r + dip))
            groove = np.maximum(groove, 0.45 * k * (YY == r + 1 + dip))
        # upright joints cut each rock into blocks, and each block has a lit left side and turns away at the right
        lo, hi = xl.copy(), xr.copy()
        for j, r0, r1 in R['joints']:
            c = j + np.round(3.0 * (vn(0 * XX, YY, 5.0, 80 + n + j) - 0.5))
            cut = (YY >= r0) & (YY <= r1)
            hi = np.where(cut & (XX < c) & (c < hi), c - 1, hi)
            lo = np.where(cut & (XX >= c) & (c > lo), c, lo)
        u = np.clip((XX - lo + 0.5) / np.maximum(hi - lo + 1, 1), 0, 1)
        last = hi >= xr
        cleft = on & (XX == lo) & (lo > xl)
        turn = np.where(last, 0.62, 0.86) + 0.2 * (vn(0 * XX, YY, 3.5, 85 + n) - 0.5)
        lit = on & (u < turn)
        roof = on & ~shifted(on, 0, 1)
        under = on & ~shifted(on, 0, -1) & (YY < N - 1)
        s = 7.9 - 2.4 * u + 2.2 * grain - 1.0 * (ring < 0.24) - 3.6 * groove + 1.2 * roof + 0.7 * (XX == xl) - 1.6 * under - 0.6 * (lo > xl) - (3.2 + 2.0 * grain) * cleft
        d = 3.4 - 1.4 * u + 1.7 * grain - 0.8 * (ring < 0.24) - 1.5 * groove + 0.8 * roof - 1.0 * under - 1.3 * cleft + R['far']
        A.put(on, 'il_sandshade', d - 0.2)
        A.put(lit, 'il_sandsun', np.clip(s, 1.8, 9.2))
        B.put(on, 'il_sandshade', d + 0.2)
        # frost: along the tops of the beds that the sun does not see, and broken along the right rim
        ledge = np.zeros((N, N), bool)
        for r, k in BEDS[art]:
            ledge |= on & (YY == r + 2 + dip) & (vn(XX, YY, 3.0, 95 + n) > 0.45) & (k > 0.6) & (n != 1 or r < 40)
        rim = on & (XX >= xr) & (vn(XX, YY, 2.6, 90 + n) > 0.42)
        for T in (A, B):
            T.put((rim | ledge | (roof & (vn(XX, YY, 2.6, 97) > 0.35))) & ~(lit if T is A else rim & ~on), 'il_frost', np.clip(3.2 + 2.2 * grain + 1.2 * roof, 1.5, 6))
    return A, B


# small trees on the ledges: red cedars and a bare blackjack oak, (rows, column of the first letter, row of the foot)
CEDAR = ['..gg...', '.gGGg..', 'gGGGGgf', '.GGgGGf', '..GGGg.', '.gGG.t.', '..t.t..', '...t...']
SMALL = ['..gg.', '.gGGf', 'gGGGg', '.GtG.', '..t..']
LOW = ['.gg..', 'gGGgf', 'GGGGg']
OAK = ['..t...t', 't..t.t.', '.tt.t..', '...tt.t', '.t.t.t.', '..tt...', '...t...', '..tt...', '..t....']
TREES = {True: [(CEDAR, 3, 8), (OAK, 16, 17), (SMALL, 57, 25), (LOW, 61, 24), (LOW, 29, 22)], False: [(SMALL, 1, 13), (SMALL, 57, 33), (LOW, 61, 32), (LOW, 26, 32)]}


def trees(T, art):
    for rows, x, foot in TREES[art]:
        T.sprite(rows, x, foot, {'g': ('il_hemlock', 4.6), 'G': ('il_hemlock', 2.6), 'f': ('il_hemlock', 6.4), 't': ('il_bark', 2.6)})


# ---- the hills

# rows below the farthest crest, height of the waves, their length, ramp, step
RIDGES = [(0, 2.2, 11.0, 'il_farhill', 6.8), (3, 2.8, 12.0, 'il_farhill', 5.2), (7, 3.4, 14.0, 'il_farhill', 3.8), (11, 3.6, 15.0, 'il_farhill', 2.4)]


def hills(T, art):
    """Ridge behind ridge: each dark along its crest and paler toward its foot, where frosty air lies in the valley."""
    H = PLAN[art]['hor']
    for i, (d, a, w_, ramp, step) in enumerate(RIDGES):
        r = H + d * (1.0 if art else 0.85) + a * (0.5 - vn(XX, 0 * XX, w_, 11 + i)) * 2 + (vn(XX, 0 * XX, 1.4, 20 + i) - 0.5) * 0.5 * i
        deep = YY - np.round(r)
        T.put(deep >= 0, ramp, whole(step + 0.5 * (deep == 0) * (i == 0) + 2.0 * np.clip((deep - 1) / 5.0, 0, 1) + 0.25 * i * (vn(XX, YY, 1.6, 30 + i) - 0.5), 4))


def crowns(T, rows, seed):
    """Bare woods seen from above, crown over crown from the far ones to the near: rows: (row of the crowns' middles, half width of a crown, step). Each crown is pale at the top, where the twigs are thin, and dark at its foot."""
    for k, (y0, r, step) in enumerate(rows):
        for i in range(-1, int(64 / (1.7 * r)) + 2):
            h = [float(_hash(i, k, seed + j)) for j in range(5)]
            x, y, w_ = (i + 0.5 * (k % 2)) * 1.7 * r + 1.2 * h[0], y0 + 1.1 * r * (h[1] - 0.5), r * (0.85 + 0.35 * h[2])
            dx, dy = (XX - x) / w_, (YY - y) / w_
            on = (np.hypot(dx, np.minimum(dy, 0)) <= 1) & (dy < 3)
            green = (h[4] < 0.13) & ((x < 34) | (x > 66))
            s = step + 0.7 * (h[3] - 0.5) + 1.8 * np.clip(-dy, -0.6, 1) - 0.9 * np.clip(dx, 0, 1) + 0.5 * (_hash(XX, YY, seed + 9) - 0.5)
            T.put(on, 'il_hemlock' if green else 'il_bareoak', whole(np.clip(s, 0.6, 7), 2))


def woods(T, art):
    """The woods at the pillars' feet."""
    f = 0 if art else 5
    crowns(T, [(51.5 + f, 2.3, 4.0), (54.5 + f, 2.9, 3.5), (58.5 + f, 3.5, 2.9), (63 + f, 4.2, 2.3)], 100)


# ---- the near stone

def slab(art, x):
    """The row of the near stone's top: a knob under the hawk, a step down behind it, and a drop at the left."""
    P = PLAN[art]
    q = np.asarray(x, float) - P['at']
    return np.round(P['perch'] + 1 + curve([(-40, 30), (-12, 14), (-9, 5), (-6, 1.4), (-3, 0.2), (0, 0), (7, 0), (10, 1.0), (16, 2.0), (30, 2.6)], q))


def near(art):
    A, B = Tones(), Tones()
    top = slab(art, XX)
    on = YY >= top
    deep = YY - top
    grain = vn(XX, YY * 1.7, 3.0, 55) - 0.5
    swirl = deep * 0.5 + 2.2 * vn(XX, YY, 8.0, 44)
    ring = swirl - np.floor(swirl)
    s = 6.8 + 2.0 * grain - 1.3 * (ring < 0.3) - 0.5 * deep
    A.put(on, 'il_sandsun', np.clip(s, 2, 8.6))
    B.put(on, 'il_sandshade', 3.6 + 1.6 * grain - 0.9 * (ring < 0.3) - 0.35 * deep)
    fr = on & ((deep == 0) | ((deep == 1) & (vn(XX, YY, 2.4, 56) > 0.55)))
    B.put(fr, 'il_frost', 4.8 - 1.4 * (deep == 1) + 1.4 * grain)
    A.put(fr & (deep == 0), 'il_frost', 8.8)
    return A, B


# ---- the birds

HAWK = {
    'asleep': ['....hhhhh.........', '...hhhhhhh........', '..pppphhhhH.......', '.yhhcchhhhH.......', 'byyhhhhhhHH.......', 'b.uuuHHhHHhhh.....'],
    'one eye': ['....hhhhh.........', '...hhhhhhh........', '..ppphhhhhH.......', '.yhkaohhhhH.......', 'byyhoohhhHH.......', 'b.uuuHHhHHhhh.....'],
    'back': ['....hhhhhh........', '...hhhhhhhh.......', '...Hhhhhhppp......', '...Hhhhhoakhy.....', '...HHhhhhoohyyb...', '..uuHHhhhuuuhb....'],
    'body': ['..wwwwwhHHhmhhh...', '..wwwswwHHHhmhhh..', '.wwswwswwHHHhmhhh.', '.wwswswwwwHHHhhhh.', '.wwwwswwswHHHHhhkk', '.wwswwwwswHHHHHkkk', '..wswwswwwwHHHkkk.',
             '...wwwswwwwwkkkrr.', '....wwww.ww..krrr.', '.....yy..yy...rrr.', '..............rrr.'],
}
CHICK = {
    'sit': ['.kkk...', 'kkwwg..', '.kwwgg.', '.wbbggt', '..bbb.t'],
    'puff': ['..kkk..', '.kkwwg.', '.kwwggg', 'wwbbggt', '.bbbb..'],
    'peer': ['....gt.', '..kkggt', '.kkwwbb', 'kkwwbb.', '.kk.b..'],
    'up': ['....gG.', '.kk.gGG', 'kkwwgg.', '..kbbgtt'],
    'down': ['.kk....', 'kkwwggtt', '..kbgg..', '....GG..', '.....G..'],
}
INK = {'h': ('il_hawk', 5.0), 'H': ('il_hawk', 3.8), 'm': ('il_hawk', 6.6), 'k': ('il_hawk', 1.0), 'o': ('il_hawk', 5.6), 'c': ('il_hawk', 1.8), 'p': ('il_hawk', 6.6), 'u': ('il_hawkbreast', 4.6), 'w': ('il_hawkbreast', 6.0), 's': ('il_hawk', 5.0), 'b': ('il_hawk', 0.4), 'y': ('il_paint_yellow', 4.4), 'a': ('il_paint_yellow', 6.4),
       'r': ('il_rusttail', 4.0)}
TIT = {'k': ('il_hair', 0.0), 'w': ('il_hawkbreast', 6.4), 'g': ('il_limestone', 3.4), 'G': ('il_limestone', 2.4), 't': ('il_limestone', 1.6), 'b': ('il_wool', 5.4)}

# the hawk's staircase, from its feet: tail, back, shoulder, crown (columns right of its first, rows above its feet)
STAIRS = {'stone': (18, -1), 'stone 2': (22, -1), 'tail': (13, 5), 'back': (11, 8), 'shoulder': (9, 11), 'crown': (4, 16)}

REST_HAWK = ['asleep'] * 17 + ['one eye'] * 5 + ['back'] * 5 + ['asleep'] * 5
ONE = {3: ('up', 'stone', 9, 8), 4: ('down', 'stone', 4, 4), 5: ('sit', 'stone'), 6: ('sit', 'stone'), 7: ('sit', 'tail'), 8: ('sit', 'tail'), 9: ('sit', 'back'), 10: ('sit', 'back'), 11: ('sit', 'shoulder'), 12: ('sit', 'crown'), 13: ('sit', 'crown'), 14: ('puff', 'crown'),
       15: ('puff', 'crown'), 16: ('puff', 'crown'), 17: ('sit', 'crown'), 18: ('peer', 'crown'), 19: ('peer', 'crown'), 20: ('peer', 'crown'), 21: ('sit', 'crown'), 22: ('>up', 'crown', 5, 3), 23: ('>down', 'crown', 11, 5), 24: ('>up', 'crown', 18, 8), 25: ('>down', 'crown', 25, 10)}
TWO = {6: ('up', 'stone 2', 6, 8), 7: ('down', 'stone 2', 2, 4), 8: ('sit', 'stone 2'), 9: ('sit', 'stone'), 10: ('sit', 'tail'), 11: ('sit', 'tail'), 12: ('sit', 'back'), 13: ('sit', 'back'), 14: ('sit', 'shoulder'), 15: ('puff', 'shoulder'), 16: ('puff', 'shoulder'), 17: ('puff', 'shoulder'),
       18: ('sit', 'shoulder'), 19: ('sit', 'shoulder'), 20: ('sit', 'shoulder'), 21: ('>up', 'shoulder', 5, 1), 22: ('>down', 'shoulder', 12, 2), 23: ('>up', 'shoulder', 20, 5)}


def edge(p):
    """How far the shade's edge has come down, 0 at rest and 1 at its lowest: the sun climbs, then the top of a low cloud drifts across it."""
    return swell(p, 9, 21, 23, 31)


def birds(T, art, p):
    P = PLAN[art]
    x0, foot = P['at'] - 7, P['perch']
    on = T.sprite(HAWK[REST_HAWK[p]] + HAWK['body'], x0, foot + 1, INK)
    for who in (TWO, ONE):
        if p in who:
            name, spot, *off = who[p]
            dx, up = STAIRS[spot]
            ox, oy = off or (0, 0)
            on |= T.sprite(CHICK[name.strip('>')], x0 + dx + ox, foot - up - oy, TIT, flip=name[0] == '>')
    return on


# ---- a whole picture

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        P = PLAN[art]
        T.put(YY >= 0, 'il_frostdawn', whole(sky_steps(P['sky'], YY), 4))
        hills(T, art)
        crowns(T, [(P['hor'] + d, r, q) for d, r, q in ((16, 1.4, 5.0), (19, 1.7, 4.6), (22, 2.0, 4.2))], 140)
        trees(T, art)
        _STILL[art] = T, rocks(art), near(art)
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T, (A, B), (C, D) = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    rag = np.round(2.4 * (vn(XX, 0 * YY, 3.0, 77) - 0.5))
    low = YY > P['rest'] + (P['full'] - P['rest']) * edge(p) + rag
    for sun, shade, dark in ((A, B, low),):
        a, b = im.copy(), im.copy()
        sun.lay(a)
        shade.lay(b)
        im = np.where(dark[..., None], b, a)
    W = Tones()
    woods(W, art)
    W.lay(im)
    line = P['perch'] - 24 + 30 * edge(p) + 0.5 * rag
    dark = YY > line
    a, b = im.copy(), im.copy()
    C.lay(a)
    D.lay(b)
    im = np.where(dark[..., None], b, a)
    F = Tones()
    birds(F, art, p)
    F.lift(dark, -0.8)
    F.lift(~dark, 1.6)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shawnee bluffs')


if __name__ == '__main__':
    skies = {'frostdawn': [(y, pk.shade('il_frostdawn', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
