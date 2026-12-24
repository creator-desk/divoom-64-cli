"""portsmouth-market-square: a dog in a yellow coat, two shoppers who try to catch snowflakes, and a loaf nobody is watching, on the brick square of Portsmouth, New Hampshire, at early dusk; on a 64x64 LED panel.

The picture. An open square paved in brick, snow over most of it and trodden through where people walk. Behind it stand three-storey brick fronts with warm shop windows that light the snow before them, and one tall white steeple that ends in a gilded ball. The sky is a pale dusk, violet above and rose below, and snow falls through it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A flake lands on the dog's nose. It goes cross-eyed and snaps at it, and then at the next. Its owner, both arms full of bags, looks at the dog, looks up, and opens their own mouth. A passer-by turns round, looks from one to the other, puts a bag down and does the same. With two heads tipped back,
the dog looks round at the bag, puts its head in and sits down again with a long loaf across its jaws. They look down. The passer-by takes the loaf back, whole, and stands it in the bag again.

How the loop closes. Everything that moves goes back in view: the loaf to its bag, the bag to its arm, the passer-by to looking the other way. The dog, left with nothing, looks up, because snow at least is free, and the next flake is already on its way down to its nose. Near flakes sink 64 rows a loop and far ones 32, whole repeats, and sway once.

The face. The fronts are lower and stay under row 27 behind the text; one taller front stands at the left and the steeple at the right, beside the digits. The clock and date stand on still sky with the dark text pair, and no flake falls at x 10-54 above row 28.

Facts, from written sources (encyclopedia and planning association pages, a builder's record of the steeple's repair, a regional history society on the fires). Fires from 1802 on burned the wooden shops round the square and a law then asked for brick. The brick church on the square dates from 1854; its steeple rises 175 feet, about 53 m, and carries a gilded weathervane.
The square was rebuilt with wide brick pavements from 1978 on.

Sizes. The people are 29 rows with the hat's bobble, about 16 px to the metre, their heads drawn large. The dog sits 19 rows high, a large dog. The fronts are 23 to 28 rows in the art, 2.2 px to the metre if they are 12 m; the church and steeple are 40 rows, 0.75 px to the metre.

Where it departs from them. The church has clock faces and a weathervane: both are left out, and a ball stands at the top. Its height against the shops is cut to under half, as if it stood farther back. The fronts are invented, with three floors, and no portrait of any one of them; the shops carry no signs. The steeple's stages are simplified.

New here: nh_paving, and nh_crust from Illinois; `BACK` (heads tipped back, the mouth open), `person`, `dog` with `SIT`, `STAND` and `HEAD`, `loaf`, `bag`, `front`, `spire`, `church`, `ground`, `spill`, `shopper`, `story` (flakes that arrive where and when they are wanted).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'portsmouth-market-square'
FRAMES, SPEED = 48, 200
META = {"title": "Market Square", "category": "creative",
        "description": "Snow falls on the brick square in Portsmouth, New Hampshire, at dusk. A dog in a yellow coat snaps at the flakes, two shoppers look up to try it too, and nobody is watching the bread. "
                       "#newhampshire #winter #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'nh_paving': pk.make_ramp(['#24183A', '#46304E', '#74505E', '#9A6E6E', '#BE9A92', '#E6CEC6']),     # new here: a brick square in the snow light
    'nh_crust': pk.make_ramp(['#4A2418', '#8A4A20', '#C0782C', '#E2A24C', '#F4CA84', '#FEECC4']),     # Illinois's il_crust
    # ---- new in this series
    'nh_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'nh_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'nh_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'nh_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'nh_granite': pk.make_ramp(['#1C2034', '#393D50', '#5E606C', '#888788', '#B8B0A6', '#E6DCCA']),
    'nh_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'nh_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),
    'nh_millbrick': pk.make_ramp(['#26122A', '#4C2434', '#783A3C', '#A25C4C', '#CC9074', '#F0CCAC']),
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'nh_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'nh_owl': pk.make_ramp(['#2C2836', '#5C5864', '#9698AA', '#CACDD8', '#ECEAE6', '#FFFCF2']),
    'nh_moose': pk.make_ramp(['#120E16', '#2A1E22', '#48342C', '#705440', '#A28668', '#D8C2A2']),
    'nh_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'nh_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'nh_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'nh_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'nh_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'nh_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    # ==== from Illinois (il_*), unchanged but for the name
    'nh_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'nh_seasmoke': pk.make_ramp(['#33496E', '#566C90', '#8088A8', '#B79CAE', '#E8B8B2', '#FFE4CC']),
    'nh_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'nh_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'nh_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'nh_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'nh_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'nh_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'nh_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'nh_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'nh_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nh_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'nh_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'nh_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'nh_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'nh_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'nh_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nh_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'nh_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'nh_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'nh_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nh_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nh_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'nh_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'nh_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'nh_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nh_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'nh_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'nh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'nh_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nh_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nh_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'nh_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'nh_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'nh_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nh_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'nh_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nh_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'nh_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nh_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'nh_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nh_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'nh_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'nh_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nh_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nh_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nh_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'nh_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'nh_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nh_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nh_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nh_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'nh_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk',
        'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater', 'nh_snow', 'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')
        # quarter steps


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


# ---- the people: heads drawn looking right, five rows of skin and more; forehead, mouth and chin end on one column, the nose one ahead
# h hat, g its ribs, H its shaded side, b band, o bobble; r R hair; s l S skin, lit, shaded; k eye; x a shut lid; n nose; m mouth; M the open mouth; w u beard
HAT = ['...oo....', '...oO....', '.hghghH..', '.hghghH..', '.bbbbbB..']
FACES = {'owner': ['.rrssll..',
                   '.rrsskl..',
                   '..rsslln.',
                   '..rsslm..',
                   '...Ssll..',
                   '...SSs...'],
         'passer': ['.rrssll..',
                    '.rrsskl..',
                    '..rsslln.',
                    '..uwwwm..',
                    '..uwwww..',
                    '...uww...']}
# the head tipped back, the mouth open to the sky
BACK = {'owner': ['....hbs.....',
                  '.oohgbsl....',
                  '.oOghbskln..',
                  '..hghbrssl..',
                  '..HghrrssM..',
                  '...HBrrssM..',
                  '....rRssss..',
                  '.....RSSs...',
                  '.....SSS....'],
        'passer': ['....hbs.....',
                   '.oohgbsl....',
                   '.oOghbskln..',
                   '..hghbrssl..',
                   '..HghrrswM..',
                   '...HBrrwwMw.',
                   '....rrwwwww.',
                   '.....uuuww..',
                   '.....uuu....']}
WHO = {'owner': dict(skin=3.0, hair=('nh_hair', 1.4), hat=('nh_cloth_teal', 6.6), band=('nh_cloth_teal', 4.6), bob=('nh_wool', 8.6), coat=('nh_paint_blue', 2.2), scarf=('nh_cloth_yellow', 4.4), legs=('nh_timber', 2.4), boots=('nh_hair', 1.6)),
       'passer': dict(skin=7.2, hair=('nh_hair', 4.6), hat=('nh_alpen', 6.4), band=('nh_alpen', 4.6), bob=('nh_wool', 8.4), coat=('nh_cloth_plum', 2.4), scarf=('nh_wool', 7.4), legs=('nh_cloth_green', 1.8), boots=('nh_timber', 1.4))}


def ink(who):
    W = WHO[who]
    s, (a, v), (c, u), (q, z), (d, e) = W['skin'], W['hat'], W['band'], W['bob'], W['hair']
    return dict(s=('nh_skin', s), l=('nh_skin', s + 0.8), S=('nh_skin', s - 0.8), n=('nh_skin', s + 1.3), m=('nh_skin', s - 1.8), M=('nh_skin', 0.2), x=('nh_skin', s - 2.4), k=('nh_hair', 0.0),
                r=(d, e), h=(a, v), g=(a, v + 0.8), H=(a, v - 1.2), b=(c, u), B=(c, u - 1.0), o=(q, z), O=(q, z - 1.6), w=('nh_hair', 5.6), u=('nh_hair', 4.4))


def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def sleeve(T, who, a, b, c, r=1.5, by=0.5):
    """An arm from the shoulder a over the elbow b to the wrist c, lit on top."""
    on = limb(a, b, r + 0.2, r) | limb(b, c, r, r - 0.2)
    name, v = WHO[who]['coat']
    T.lift(shifted(on, 0, 1) & ~on & T.isa(name), -1.0)
    T.put(on, name, v + by)
    T.lift(on & ~shifted(on, 0, 1), 0.7)
    T.lift(on & ~shifted(on, 0, -1), -0.8)


def hand(T, who, x, y):
    """A mitten in the scarf's colour, two by two."""
    n, v = WHO[who]['scarf']
    x, y = int(round(x)), int(round(y))
    T.put(box(x, y, x + 1, y + 1), n, v)
    T.dot(x, y, n, v + 1.2)


BONE = 5.5                                                # the passer-by's upper arm and forearm


def reach(T, who, sh, x, y, back=False):
    """An arm of two equal bones from the shoulder sh to a mitten whose upper left corner is (x, y); the elbow hangs below, or goes behind when back."""
    hx, hy = x + 0.5, y + 0.5
    dx, dy = hx - sh[0], hy - sh[1]
    d = np.hypot(dx, dy)
    if d > 2 * BONE:
        raise ValueError(f'{who}: a mitten {d:.1f} px from the shoulder, but the arm is {2 * BONE} long')
    out = np.sqrt(BONE ** 2 - d * d / 4)
    side = -1 if back else (1 if dx > 0 else -1)
    e = ((sh[0] + hx) / 2 - side * dy / d * out, (sh[1] + hy) / 2 + side * dx / d * out)
    k = 1 - 1.2 / BONE                                       # the sleeve ends where the mitten begins
    sleeve(T, who, sh, e, (e[0] + (hx - e[0]) * k, e[1] + (hy - e[1]) * k))
    hand(T, who, x, y)


def person(T, who, x, foot, turn, look, bend=0):
    """Somebody standing on row `foot`, 29 rows with the bobble; look: 'on', 'down', 'up' or 'shut'. bend: columns the shoulders lean ahead."""
    W = WHO[who]
    t = foot - 28
    n, v = W['legs']
    for dx, d in ((-4, -0.6), (1, 0.4)):
        T.put(box(x + dx, foot - 6, x + dx + 2, foot - 1), n, v + d)
        T.put(box(x + dx - (turn < 0), foot - 1, x + dx + 2 + (turn > 0), foot), *W['boots'])
    n, v = W['coat']
    b = bend * turn
    coat = poly([(x - 2.4 + b, t + 11), (x + 3.4 + b, t + 11), (x + 5.6 + b, t + 14), (x + 6.0, t + 24), (x - 5.0, t + 24), (x - 4.6 + b, t + 14)])
    T.put(coat, n, whole(v + 0.8 * (XX < x - 1) - 0.7 * (XX > x + 3) - 0.05 * (YY - t - 12), 2))
    T.put(coat & (YY == t + 23), n, v - 1.0)
    n, v = W['scarf']
    T.put(box(x - 3 + b, t + 11, x + 3 + b, t + 12), n, whole(v - 1.2 * (YY == t + 12), 2))
    if 'up' in look:
        rows = [r.replace('k', 'x') if 'shut' in look else r for r in BACK[who]]
        x0, y0 = x - 6 + b if turn > 0 else x - 5 + b, t + 11
    else:
        rows = HAT + FACES[who]
        if look == 'shut':
            rows = [r.replace('k', 'x') for r in rows]
        x0, y0 = x - 4 + b + (1 if turn < 0 else 0) + turn * (look == 'down'), t + 10 + (look == 'down')
    T.sprite(rows, x0, y0, ink(who), flip=turn < 0)


# ---- the dog: russet and white, a yellow coat with a dark collar edge and a belt
# y coat, Y its lit back, c its collar, z its hem; e ears; r russet, R lit; w white, W shaded white; k eye, v the white of an eye; N nose; p the open mouth; t tail
DOG = dict(y=('nh_paint_yellow', 5.4), Y=('nh_paint_yellow', 7.0), z=('nh_paint_yellow', 3.4), c=('nh_cloth_teal', 2.6), e=('nh_dog', 2.0), r=('nh_dog', 4.2), R=('nh_dog', 5.2), w=('nh_dog', 9.6), W=('nh_dog', 7.6),
           k=('nh_hair', 0.0), v=('nh_dog', 10.0), N=('nh_hair', 0.4), p=('nh_cloth_red', 2.0), t=('nh_dog', 3.4))
SIT = ['....YYYccc....',
       '...YyyyyyccW..',
       '..YyyyyyyyYw..',
       '..yyyyyyyyyY..',
       '.yyyyyyyyyyy..',
       '.yyyyyyyyyyy..',
       '.rzzzzzzzzzz..',
       'trrrrrw.wW.wW.',
       'ttrrrrw.wW.wW.',
       '.ttwwww.ww.ww.']
STAND = ['w.................',
         't.YYYYYYYYYcc.....',
         'ttYyyyyyyyycrr....',
         '.tyyyyyyyyycrr....',
         '..yyyyyyyyycwW....',
         '..zzzzzzzzzcwW....',
         '..rrr.rr..wW.wW...',
         '..rr..rr..wW.wW...',
         '..rr..rr..wW.wW...',
         '..www.www.ww.ww...']
HEAD = {'front': ['.rr.....rr.',
                  'errrRwRrrre',
                  'eerrRwRrree',
                  'eerkRwRkree',
                  'eerrwwwrree',
                  'ee.wwwww.ee',
                  '.e.wNNNw.e.',
                  '...WwNwW...',
                  '....WWW....'],
        'cross': ['.rr.....rr.',
                  'errrRwRrrre',
                  'eerrRwRrree',
                  'eevkRwRkvee',
                  'eerrwwwrree',
                  'ee.wwwww.ee',
                  '.e.wNNNw.e.',
                  '...WwNwW...',
                  '....WWW....'],
        'up': ['........NN.',
               '.....wwwwN.',
               '...RRkwwww.',
               '..rrRRwwW..',
               '.eerrrwW...',
               '.eeerrw....',
               '..eerrw....',
               '..eerr.....'],
        'snap': ['......NN...',
                 '.....wwpp.w',
                 '...Rkwwppww',
                 '..rRRwwwpwW',
                 '.eerrRwwwW.',
                 'eeerrrwW...',
                 'eee.rrw....',
                 '....rr.....'],
        'sniff': ['..RRRr.....',
                  '.eeRRkw....',
                  '.eerrrwww..',
                  '.eee.wwwwN.',
                  '.ee..WWWNN.',
                  '..e........']}


def dog(T, x, foot, head, dx=0, dy=0):
    """The dog, its first column x; head: a drawing's name."""
    stand = head in ('sniff', 'inside', 'draw')
    if stand:
        T.sprite(STAND, x, foot, DOG)
    else:
        T.sprite(SIT, x, foot, DOG)
        T.put(box(x + 8, foot - 11, x + 10, foot - 9), 'nh_dog', 4.2)
        T.put(box(x + 10, foot - 11, x + 10, foot - 9), 'nh_dog', 8.6)
    if head == 'draw':
        T.put(limb((x + 12, foot - 6), (x + 12, foot - 9), 1.8, 1.8), 'nh_dog', 4.2)
    if head == 'inside':
        T.put(limb((x + 12.5, foot - 6.5), (x + 18.5, foot - 9.5), 2.0, 2.2), 'nh_dog', 4.2)
        T.sprite(['..rRr.', '.eeRRr', 'eeerrr', 'eee.rw', '.ee...'], x + 16, foot - 6, DOG)
        return
    rows = HEAD['sniff' if head in ('look', 'draw') else head]
    at = {'front': (4, 9), 'cross': (4, 9), 'up': (5, 9), 'snap': (5, 9), 'sniff': (11, 6), 'draw': (10, 8), 'look': (5, 9)}[head]
    T.sprite(rows, x + at[0] + dx, foot - at[1] + dy, DOG)


def loaf(T, x, y, long, flat=False):
    """A long loaf with slanting cuts, three wide, its upper left corner (x, y): upright, or level when flat."""
    rows = []
    for i in range(long):
        r = 'bab' if i % 4 == 1 else 'abc' if i % 4 == 2 else 'bbc'
        rows.append('.b.' if i in (0, long - 1) else r)
    if flat:
        rows = [''.join(r[j] for r in rows) for j in range(3)]
    n = 'nh_crust'
    T.sprite(rows, x, y + len(rows) - 1, dict(a=(n, 7.4), b=(n, 5.2), c=(n, 3.6)))


def bag(T, x, y, w=7, h=8, dark=0.0):
    """A plain paper bag, its lower left corner (x, y): folds, a lit side, an open top."""
    on = box(x, y - h + 1, x + w - 1, y)
    T.put(on, 'nh_dog', whole(6.0 + 0.7 * (XX < x + 2) - 1.0 * (XX > x + w - 3) - dark, 2))
    T.put(on & (YY == y - h + 1), 'nh_dog', 7.4 - dark)
    T.put(on & (YY == y), 'nh_dog', 4.6 - dark)


# ---- the plan of each version

# sky: (row, step) on nh_seasmoke; foot: the last row of the far fronts; steeple: its middle column, top row and the row it goes behind the roofs; fronts: see `front`
PLAN = {
    True: dict(sky=[(0, 4.4), (10, 5.4), (24, 7.4), (34, 8.6)], foot=40, spire=(33, 1, 28)),
    False: dict(sky=[(0, 4.6), (12, 5.4), (28, 7.3), (40, 8.4)], foot=40, spire=(54, 3, 29)),
}
OWNER, DOGX, PASSER, FEET = 10, 19, 53, 62

# x0, x1, eaves, wall (ramp, step), rows a floor, upper windows [(column, wide, kinds from the top)], shop [(first, last column, kind)], fascia (ramp, step)
FRONTS = {
    True: [(0, 13, 13, ('nh_brick', 2.6), [(2, 2, 'd.'), (6, 2, '.w'), (10, 2, '..')], [(0, 5, 'a')], ('nh_shutter_green', 3.4)),
           (14, 25, 16, ('nh_millbrick', 4.2), [(16, 2, 'w.'), (20, 2, '.d'), (23, 2, '..')], [(15, 20, 'b'), (22, 24, 'door2')], ('nh_paint_cream', 5.0)),
           (42, 51, 17, ('nh_brick', 3.2), [(44, 2, '.w'), (48, 2, 'd.')], [(43, 47, 'c')], ('nh_paint_blue', 2.0)),
           (52, 63, 12, ('nh_millbrick', 3.4), [(54, 2, '..'), (58, 2, 'w.'), (61, 2, '.d')], [(59, 63, 'a')], ('nh_shutter_black', 3.4))],
    False: [(0, 9, 21, ('nh_brick', 2.6), [(2, 2, 'd.'), (6, 2, '.w')], [(0, 4, 'a')], ('nh_shutter_green', 3.4)),
            (10, 22, 27, ('nh_millbrick', 4.2), [(12, 1, '.w'), (15, 1, 'w.'), (18, 1, '..'), (21, 1, '.d')], [(17, 21, 'b')], ('nh_paint_cream', 5.0)),
            (23, 35, 28, ('nh_brick', 3.2), [(25, 1, '..'), (28, 1, 'w.'), (31, 1, '.w'), (34, 1, '..')], [(24, 29, 'c'), (32, 33, 'door2')], ('nh_paint_blue', 2.0)),
            (36, 47, 27, ('nh_millbrick', 3.4), [(38, 1, 'w.'), (41, 1, '..'), (45, 1, '.d')], [(37, 42, 'a')], ('nh_shutter_black', 3.4)),
            (48, 63, 29, ('nh_brick', 2.8), [(50, 1, '..'), (54, 1, '..'), (58, 1, 'w.'), (61, 1, '.w')], [(58, 63, 'b')], ('nh_shutter_green', 3.0))],
}


def front(T, foot, x0, x1, eave, wall, ups, shops, fascia, art):
    """One brick front of three floors under a snowy cornice, a shop below."""
    n, v = wall
    on = box(x0, eave, x1, foot)
    T.put(on, n, whole(v + 0.5 * (vn(XX / 2.6, YY / 1.2, 1.0, x0) - 0.5) - 0.5 * (XX == x1), 2))
    T.put(box(x0, eave, x1, eave), n, v - 1.2)
    T.put(box(x0, eave - 1, x1, eave - 1), 'nh_snowshade', 8.0)
    if art:
        T.put(box(x0, eave - 2, x1 - 1, eave - 2), 'nh_snowshade', 9.0)
    tall = 9 if art else 5                                   # the shop's rows
    top = foot - tall
    rows = (top - eave) / 2.0
    for c, w, kinds in ups:
        for k, kind in enumerate(kinds):
            y0 = int(round(eave + rows * k + (2 if art else 1)))
            y1 = y0 + (4 if art else 2)
            nm, st = {'w': ('nh_window', 5.6), 'd': ('nh_window', 3.0), '.': ('nh_glass', 2.0)}[kind]
            y1 = min(y1, top - 2)
            T.put(box(c, y0, c + w - 1, y1), nm, st)
            T.put(box(c, y0, c + w - 1, y0), nm, st - 0.8)
            if art:
                T.put(box(c, y1 + 1, c + w - 1, y1 + 1), 'nh_snowshade', 7.0)
    T.put(box(x0, top, x1, top), *fascia)
    if art:
        T.put(box(x0, top - 1, x1, top - 1), 'nh_snowshade', 7.6)
    for a, b, kind in shops:
        if kind.startswith('door'):
            T.put(box(a, top + 2, b, foot), *(('nh_shutter_green', 2.6) if kind == 'door' else ('nh_cloth_red', 2.4)))
            T.put(box(a + (b > a + 1), top + 3, b - (b > a + 1), top + 4 + art), 'nh_window', 5.0)
            continue
        base = foot - (1 if art else 0)
        gl = box(a, top + 1, b, base)
        T.put(gl, 'nh_window', whole(6.8 - 0.25 * (YY - top) * (1 if art else 2), 2))
        T.put(box(a, foot, b, foot), 'nh_timber', 2.4)
        # what stands in the window: unlike shapes, no print
        g = {'a': [(0, 2, 3.0, 'nh_cloth_teal'), (2, 1, 3.4, 'nh_cloth_plum'), (4, 3, 2.6, 'nh_cloth_rust')], 'b': [(1, 1, 3.4, 'nh_timber'), (2, 2, 3.6, 'nh_dog'), (4, 1, 3.0, 'nh_timber')],
             'c': [(0, 3, 4.0, 'nh_greens'), (3, 1, 4.0, 'nh_cloth_red')]}[kind]
        for dx, h, s, nm in g:
            if a + dx <= b:
                h = h if art else 1
                T.put(box(a + dx, base - h + 1, min(b, a + dx + (1 if dx % 2 == 0 else 0)), base) & gl, nm, s)


def spire(T, art):
    """The white steeple: a square stage with louvres, an open belfry, a narrower lantern, a tall spire and a gilded ball. It is an even number of columns wide."""
    c, y0, y1 = PLAN[art]['spire']
    m = c + 0.5

    def stage(a, b, w, st=0.0):
        on = (np.abs(XX - m) < w) & (YY >= a) & (YY <= b)
        T.put(on, 'nh_trim', whole(7.6 + st - 2.6 * (XX > m + w * 0.3) - 0.9 * (XX > m + w - 1), 2))

    h = y1 - y0
    a = [y0 + 2, y0 + 2 + round(h * 0.40), y0 + 2 + round(h * 0.54), y0 + 2 + round(h * 0.75), y1]
    T.put(box(c, y0, c + 1, y0 + 1), 'nh_lamp', 5.4)
    T.dot(c, y0, 'nh_lamp', 8.6)
    w = np.where(YY < a[0] + (a[1] - a[0]) * 0.62, 1, 2)
    T.put((np.abs(XX - m) < w) & (YY >= a[0]) & (YY < a[1]), 'nh_trim', whole(7.8 - 2.6 * (XX > c) - 0.8 * (XX > c + 1), 2))
    stage(a[1], a[2], 3)
    stage(a[1], a[1], 3, 0.8)
    T.put(box(c, a[1] + 2, c + 1, a[2]), 'nh_glass', 2.6)
    stage(a[2], a[3], 4)
    stage(a[2], a[2], 5, 0.8)
    T.put(box(c - 1, a[2] + 3, c + 1, a[3] - 1), 'nh_glass', 2.0)
    T.put(box(c, a[2] + 2, c, a[2] + 2), 'nh_glass', 1.6)
    stage(a[3], a[4], 5)
    stage(a[3], a[3], 6, 0.8)
    for y in range(a[3] + 2, a[4], 2):
        T.put(box(c - 3, y, c + 1, y), 'nh_trim', 5.0)


def church(T, art):
    """The church below the steeple, brick under a snowy roof, set back behind the square; only in the art."""
    if not art:
        return
    c = PLAN[art]['spire'][0]
    foot = PLAN[art]['foot']
    roof = np.round(27 + 0.42 * np.abs(XX - c - 0.5))
    on = (XX >= 25) & (XX <= 42) & (YY >= roof) & (YY <= foot)
    T.put(on, 'nh_millbrick', whole(4.6 - 0.8 * (XX > c + 3), 2))
    T.put(on & (YY <= roof + 1), 'nh_snowshade', whole(8.0 - 1.0 * (XX > c + 1), 2))
    T.put(box(c - 1, 34, c + 2, foot), 'nh_timber', 3.0)     # one wide door under a round head, and one tall window beside it
    T.put(box(c, 33, c + 1, 33), 'nh_window', 5.0)
    T.put(box(c, 35, c, foot), 'nh_timber', 1.6)
    T.put(box(c + 5, 32, c + 6, 37), 'nh_window', 3.6)


def ground(T, art):
    """The square: snow, trodden through to courses of brick where people walk."""
    foot = PLAN[art]['foot']
    H = 35.0
    z = 27.0 / np.maximum(YY + 0.5 - H, 1)
    x = (XX - 32) * z
    on = YY > foot
    T.put(on, 'nh_snowshade', whole(5.9 + 0.7 * (vn(x / 6.0, z * 1.4, 1.0, 3) - 0.5) + 0.7 * np.clip((50 - YY) / 10.0, 0, 1), 4))
    way = 1 - np.abs(YY - 56.5 + 1.6 * np.sin(XX / 9.0 + 0.6)) / 6.4
    m = way + 0.9 * (vn(XX / 8.0, YY / 1.8, 1.0, 21) - 0.5)
    brick = tidy(tidy(on & (m > 0.30) & (YY > foot + 1)) & (YY > foot + 9))
    pitch = np.where(YY < 46, 3, np.where(YY < 54, 4, 5))
    u = XX + (pitch // 2) * (YY % 2) + 1
    T.put(brick, 'nh_paving', whole(5.0 + 1.4 * (_hash(np.floor(u / pitch), YY, 8) - 0.5), 2))
    T.put(brick & (u % pitch == 0), 'nh_paving', 4.0)
    rim = brick & ~shifted(brick, 0, 1)
    rim = rim & (shifted(rim, 1, 0) | shifted(rim, -1, 0))
    T.put(rim, 'nh_snowshade', 4.6)                          # the snow's cut edge, in shade
    far = box(0, foot + 1, 63, foot + 1)
    T.put(far, 'nh_snowshade', whole(5.4 + 1.2 * (vn(XX / 4.0, YY, 1.0, 9) - 0.5), 4))


def spill(art):
    """How strongly the shops light the snow before them, 0 to 1 at each pixel."""
    foot, out = PLAN[art]['foot'], np.zeros((N, N))
    for x0, x1, *_, shops, _ in FRONTS[art]:
        for a, b, kind in shops:
            if not kind.startswith('door'):
                side = np.maximum(np.maximum(a - XX, XX - b), 0)
                out = np.maximum(out, np.clip(1 - side / 4.0, 0, 1) * np.clip(1 - (YY - foot - 1) / 7.0, 0, 1) * (YY > foot))
    return np.round(out * 8) / 8


STILL = {}


def still(art):
    if art not in STILL:
        T = Tones()
        T.put(YY >= 0, 'nh_seasmoke', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        spire(T, art)
        church(T, art)
        for x0, x1, eave, wall, ups, shops, fascia in FRONTS[art]:
            front(T, PLAN[art]['foot'], x0, x1, eave, wall, ups, shops, fascia, art)
        ground(T, art)
        STILL[art] = T
    return STILL[art]


# ---- the story: the dog's head, the owner's look, the passer-by's (turn, look), the bag, the loaf, by pose
NOSE = (28, 49)


DOES = ['cross', 'cross', 'snap', 'up', 'up', 'cross', 'cross', 'snap', 'front', 'up', 'up', 'up', 'up', 'front', 'look', 'look', 'look', 'sniff', 'sniff', 'inside', 'draw', 'front', 'front', 'front', 'front', 'front', 'front',
        'look', 'look', 'look', 'front', 'up']


def tale(p):
    o = 'down' if p < 8 or p >= 25 else 'on' if p == 8 else 'shut up' if p in (13, 14, 20, 21) else 'up'
    s = (1, 'on') if p < 7 or p >= 30 else (-1, 'down') if p < 13 else (-1, 'shut up') if p in (17, 18) else (-1, 'up') if p < 24 else (-1, 'down')
    b = 'arm' if p < 11 or p >= 29 else 'low' if p in (11, 28) else 'ground'
    lf = 'bag' if p < 20 or p >= 28 else 'out' if p == 20 else 'mouth' if p < 27 else 'hand'
    return DOES[p], o, s, b, lf


def cast(T, p, art):
    d, o, (turn, look), b, lf = tale(p)
    f = FEET
    # the owner: one bag hugged, one hanging, the lead round the wrist
    bag(T, OWNER - 10, f - 2, 6, 8, 0.6)
    person(T, 'owner', OWNER, f, 1, o)
    sleeve(T, 'owner', (OWNER - 4, f - 14), (OWNER - 6, f - 11), (OWNER - 7, f - 9.5), 1.4, -0.3)
    T.sprite(['g.g.g', 'GgGgg'], OWNER + 2, f - 14, dict(g=('nh_greens', 5.4), G=('nh_greens', 3.6)))
    bag(T, OWNER + 1, f - 7, 7, 7)
    sleeve(T, 'owner', (OWNER + 1, f - 13), (OWNER - 0.5, f - 8), (OWNER + 4.5, f - 7.2), 1.5)
    hand(T, 'owner', OWNER + 6, f - 8)
    # the passer-by
    px, lean = PASSER, {11: 1, 12: 1, 24: 1, 25: 3, 26: 3, 27: 2, 28: 1}.get(p, 0)
    person(T, 'passer', px, f, turn, look, lean)
    y = {'arm': f - 6, 'low': f - 3, 'ground': f}[b]
    if lf == 'bag':
        loaf(T, 40, y - 12, 7)
    if d == 'inside':
        dog(T, DOGX, f, d)
    bag(T, 38, y, 7, 8)
    if d != 'inside':
        dog(T, DOGX, f, d)
    c = (DOGX + (14 if d in ('sniff', 'inside', 'draw') else 10), f - 9)
    for t in np.linspace(0, 1, 24):                          # the lead sags between wrist and collar
        x0, y0 = OWNER + 8, f - 7
        T.dot(x0 + (c[0] - x0) * t, y0 + (c[1] - y0) * t + 2.4 * np.sin(np.pi * t), 'nh_cloth_red', 3.4)
    if lf == 'mouth':
        loaf(T, DOGX + 1, f - 10, 17, True)
        T.put(box(DOGX + 8, f - 11, DOGX + 10, f - 11), 'nh_hair', 0.4)
    elif lf == 'out':
        loaf(T, DOGX + 20, f - 17, 10)
    sh = (px - 3 - lean, f - 13.5)
    if p in (25, 26):                                        # leaning to the loaf in the dog's mouth
        reach(T, 'passer', sh, PASSER - 17, f - 11)
    elif lf == 'hand':
        loaf(T, 40, f - 19, 12)
        reach(T, 'passer', sh, PASSER - 12, f - 14)
    elif b != 'ground':
        reach(T, 'passer', sh, PASSER - 11, y - 3)
    else:
        reach(T, 'passer', sh, PASSER - 5, f - 4, back=True)


def shopper(T, x, foot, coat, bagged):
    """Somebody small on the far side of the square, two columns wide, with a paper bag."""
    T.put(box(x, foot, x + 1, foot), 'nh_hair', 1.0)
    T.put(box(x, foot - 3, x + 1, foot - 1), *coat)
    T.put(box(x, foot - 4, x + 1, foot - 4), 'nh_skin', 5.0)
    T.put(box(x, foot - 5, x + 1, foot - 5), coat[0], coat[1] - 1.6)
    if bagged:
        T.put(box(x + 2, foot - 2, x + 2, foot - 1), 'nh_dog', 6.4)


def strolls(T, p):
    """Two far shoppers: one goes a few steps along the windows and back, one waits."""
    shopper(T, 36 + int(np.interp(p, [2, 7, 21, 24], [0, 3, 3, 0])), 43, ('nh_cloth_red', 3.4), True)
    shopper(T, 21 - int(np.interp(p, [9, 11, 27, 29], [0, 1, 1, 0])), 42, ('nh_cloth_green', 3.0), False)


# the flakes of the story: the pose in which each arrives, where, and the columns it drifts a row on its way
STORY = [(32, 32, 45, 0.12), (5, 33, 45, -0.15), (13, 14, 41, 0.42), (17, 49, 41, -0.42)]


def flakes(p, art):
    """Snow in the air: (column, row, near). Near flakes sink two rows a pose, far ones one, so after 32 poses each is back; on the face none in the clock's space."""
    out = []
    for i in range(40 if art else 38):
        close = i % 4 == 0
        x, y = 64 * float(_hash(i, 1, 97)), 64 * float(_hash(i, 2, 97))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.4 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 28 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def snowfall(im, art, p, solid):
    """Flakes one pixel each, none in front of the people, the dog or the bread, and never two side by side."""
    near = solid | shifted(solid, 1, 0) | shifted(solid, -1, 0)
    c, y0, y1 = PLAN[art]['spire']
    near = near | ((np.abs(XX - c - 0.5) <= 7) & (YY >= y1 - 16) & (YY <= y1 + 1)) | ((np.abs(XX - c - 0.5) <= 3) & (YY <= y1))      # none beside the white steeple: it would seem to sprout an arm
    white, grey = rgb(pk.shade('nh_snow', 9.0)), rgb(pk.shade('nh_snowshade', 9.4))
    used = np.zeros((N, N), bool)
    todo = [(x, y, True, True) for x, y in story(p, art)] + [(x, y, c, False) for x, y, c in flakes(p, art)]
    for x, y, close, told in todo:
        if used[max(0, y - 2):y + 3, max(0, x - 2):x + 3].any() or (near[y, x] and not told):
            continue
        im[y, x] = white if close else grey
        used[y, x] = True


def story(p, art):
    """Where the story's flakes are: they sink two rows a pose to a nose or a mouth."""
    out = []
    for at, x, y, lean in STORY:
        k = (at - 1 - p) % 32
        r = y - 2 * k
        if k < 14 and r >= (0 if art else 28):
            out.append((int(round(x + lean * 2 * k)), r))
    if p in (0, 1, 5, 6):                                    # one lies on the dog's nose
        out.append((DOGX + 9, FEET - 11))
    return out


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    k = 0.42 * spill(art)[..., None]
    im = im * (1 - k) + k * np.array(rgb(pk.shade('nh_lampsnow', 7.0)), float)
    T = Tones()
    strolls(T, p)
    cast(T, p, art)
    solid = T.step >= 0
    im[box(OWNER - 6, FEET, PASSER + 7, FEET + 1) & ~solid] *= 0.9
    T.lay(im)
    snowfall(im, art, p, solid)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'square')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nh_seasmoke', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
