"""general-store-stove: two people play checkers by the woodstove of a country store, and the cat on the counter makes a move while one of them fetches a log; New Hampshire, held for 2028, on a 64x64 LED panel.

The picture. A room of warm brown planks with blue dusk and falling snow at the window. A black potbelly stove stands in the middle, with a low fire behind two slits and a pipe going up. On the left a young woman in a sky blue jumper leans on the table, on the right an old man in a green jumper sits in striped socks: his boots stand steaming under the table, their toes to the stove. A ginger and white cat sits on the counter, right behind the
board. Shelves hold jars, tins and folded cloth, all without lettering.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She thinks, chin in hand: one of her pale pieces is under attack. He drums his fingers, turns away and bends for a log. The cat looks after him, puts out a paw and pushes another of her pieces one square. She sees it and gapes; the cat looks at the ceiling. He feeds the stove and looks at the board, down come his brows, and she raises both hands. Then he sees what the move gives him and jumps three.
She points at the cat, and the cat shuts its eyes.

How the loop closes. A cat's move does not count, so they take it all back in view: he returns his piece and the last captured one, she the others, and she slides the piece the cat pushed back to its square. The position is the one the loop began with, and she thinks again. The fire sinks through the loop, which is why he goes for a log. The stack of logs runs on beyond the panel's edge and he takes his from there, so what shows of it stays the same.

The game. The board is an impression: eight columns between the players, as on a real one, but only four rows of its depth, and seven pieces. By the rules of American checkers (men move diagonally forward on the dark squares, and may jump again and again) the cat's move is a legal one for her, and the three jumps for him: from column 8 to 6, 4 and 2, over a piece each time. `pieces` keeps the position pose by pose.

The face. The same room and people, eight rows lower, so that every head and paw stays under row 28; the pipe bends round the clock's space. Clock and date stand on plain planks with the light text pair, and nothing changes at x 10-54 above row 28.

Sizes. About 33 px to the metre where the players sit: heads 8 px, seated 43 px, the cat 15 px. The stove is 31 rows to its feet, a little under a metre. Such stoves are sold from about half a metre to over two metres high.

Where it departs from fact. The board is about 0.8 m long at this scale, nearly twice a real one, so that the pieces can be seen. Table, stove and counter stand closer together than anyone would put them.

New here: the ramps nh_castiron and nh_gingercat; `stove`, `pipe`, `window` (dusk, snow and bars that never cross), `shelf`, `firelight` (warm light in proportion to each pixel's own brightness), `steam`, `limb` (sleeve, cuff and hand, with its `elbow`), `head` (two people, side and front, five moods), `cat` with six heads, `pieces`, `log`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'general-store-stove'
FRAMES, SPEED = 48, 200
META = {"title": "The General Store", "category": "creative",
        "description": "Checkers by the woodstove in a New Hampshire country store: one player thinks, the other fetches a log, and the cat on the counter makes the move. "
                       "#newhampshire #cat #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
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
    'nh_castiron': pk.make_ramp(['#0B0A16', '#1A1826', '#2C2A36', '#4E464C', '#8C7468', '#D8BC98']),
    'nh_gingercat': pk.make_ramp(['#54283A', '#8E4634', '#CC7638', '#EEA45A', '#F8D4A4', '#FFF8EA']),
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


# ---- heads, 11 columns, all drawn looking right. s skin, S its shade, l lit; h, H hair; b brow; e eye; n nose; m mouth; c its corner; d a shut eye; x the inside of an open mouth
GIRL = {
    'side': ['..hhh......',
             '.hhHhh.....',
             '.hhhhhhhh..',
             '..hhhHhhhh.',
             '..hhhhssss.',
             '..hhsssssl.',
             '..HSssssel.',
             '...Sssssssn',
             '...sssssss.',
             '...sssssss.',
             '...sssssss.',
             '....sssss..'],
    'front': ['....hhh....',
              '...hhHhh...',
              '..hhhhhhh..',
              '.hhhhhhhhh.',
              '.hhsssssHh.',
              '.Hsssssssh.',
              '.ssesssess.',
              '.sssslssss.',
              '.sssssssss.',
              '.sssssssss.',
              '..sssssss..',
              '...sssss...'],
}
MAN = {
    'side': ['...ssss....',
             '..sllssss..',
             '.sllssssss.',
             '.hssssssss.',
             '.hhssssbbb.',
             '.hhsssssel.',
             '.hhSssssssn',
             '..hssssssss',
             '...sssssss.',
             '...sssssss.',
             '....sssss..'],
    'front': ['...sssss...',
              '..sllllss..',
              '.sllssssss.',
              '.sssssssss.',
              '.sbbsssbbs.',
              '.ssesssess.',
              '.hssslsssh.',
              '.hsssssssh.',
              '.sssssssss.',
              '..sssssss..',
              '...sssss...'],
}
# the cat's head, 9 columns: o ginger, O its shade, w white, W its shade, p nose, e eye, E a shut eye, i the inside of an ear
CATHEAD = {
    'look': ['.o.....o.', '.oo...oo.', '.oioooio.', 'ooooooooo', 'ooeowoeoo', 'oowwwwwoo', '.wwwpwww.', '..wwwww..'],
    'down': ['.........', '.o.....o.', '.oo...oo.', 'ooooooooo', 'ooEoooEoo', 'ooeowoeoo', 'oowwwwwoo', '.wwwpwww.'],
    'left': ['.o.....o.', '.oo...oo.', '.oioooio.', 'ooooooooo', 'oeowoeooo', 'owwwwwooo', 'wwpwwwoo.', '.wwwwww..'],
    'right': ['.o.....o.', '.oo...oo.', '.oioooio.', 'ooooooooo', 'oooeowoeo', 'ooowwwwwo', '.oowwwpww', '..wwwwww.'],
    'shut': ['.o.....o.', '.oo...oo.', '.oioooio.', 'ooooooooo', 'oEEowoEEo', 'oowwwwwoo', '.wwwpwww.', '..wwwww..'],
    'up': ['.....pww.', '.o..wwww.', '.oooeoww.', '..oooooww', '.oooooww.', 'oooooww..', '.oooowww.', '..ooowww.'],
}
CATBODY = ['...owwwww..',
           '..oowwwwwo.',
           '.ooowwwwwo.',
           '.oooowwwwoo',
           'ooooowwwwoo',
           'oooowwWwwoo',
           'oooowwWwwoo',
           'ooowwwWwwwo']
# a boot, its toe to the right: c the sock cuff, k K the leather, d its shade, t the lace, u the sole
BOOT = ['.cccc....',
        '.kkkK....',
        '.dkkt....',
        '.dkkK....',
        '.dkkkt...',
        '.dkkkkKK.',
        '.dkkkkkkK',
        '.uuuuuuuu']


# ---- the plan of each version. B: the row the thinker's head begins on; floor: the row the feet stand on; boots: the row the boots stand on
PLAN = {True: dict(B=20, floor=62, boots=59), False: dict(B=28, floor=70, boots=63)}

# ---- the story, pose by pose (32 poses)
MAN_AT = ['look'] * 5 + ['turn', 'away', 'half', 'bend', 'bend', 'bend', 'bend', 'half', 'away', 'turn', 'feed', 'feed', 'close'] + ['read', 'frown', 'ask', 'ask', 'jump1', 'jump2', 'jump3', 'glad', 'glad', 'glad', 'back1', 'back2', 'look', 'look']
GIRL_AT = ['think'] * 9 + ['see', 'see', 'gape', 'gape', 'calm', 'calm', 'calm', 'calm', 'calm', 'calm', 'calm', 'shrug', 'shrug', 'calm', 'see', 'gape', 'gape', 'point', 'point', 'calm', 'put1', 'put2', 'think']
CAT_AT = ['down'] * 5 + ['look', 'right', 'right', 'right', 'down', 'down', 'down', 'left'] + ['up'] * 10 + ['down', 'down', 'right', 'shut', 'up', 'up', 'left', 'down', 'down']
PAW = {8: 'up', 9: 'on', 10: 'mid', 11: 'to', 12: 'up'}
FEED = MAN_AT.index('feed')
LEAN = [0] * 17 + [1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1]             # columns his head and shoulders lean over the board, one a pose, up to the far end of the three jumps
assert len(MAN_AT) == len(GIRL_AT) == len(CAT_AT) == BEATS, (len(MAN_AT), len(GIRL_AT), len(CAT_AT))


# ---- the board: eight columns between the players, four rows of its depth; (column, row, colour) of each piece
def pieces(p):
    red, cream = [(7, 2), (6, 3), (7, 0)], [(6, 1), (3, 0), (2, 1), (0, 3)]
    if p == 10:
        cream[1] = (3.5, 0.5)
    if 11 <= p < 30:
        cream[1] = (4, 1)
    pile = 0
    if p >= 22 and p < 30:
        red[0] = {22: (5, 0), 23: (3, 2)}.get(p, (1, 0))
        n = min(p - 21, 3)
        for q in [(6, 1), (4, 1), (2, 1)][:n]:
            cream.remove(q)
        pile = n
    if p == 28:
        red[0], cream, pile = (7, 2), cream + [(6, 1)], 2
    if p == 29:
        red[0], cream, pile = (7, 2), cream + [(6, 1), (2, 1)], 1
    if p == 30:
        cream[1] = (3, 0)
    return red, cream, pile


def cell(c, r, art):
    return 20 + int(round(3 * c)), PLAN[art]['B'] + 17 + int(round(2 * r))


def room(T, art):
    b = PLAN[art]['B']
    # planks along the wall
    row = np.floor((YY + 2) / 7)
    s = 3.6 + 0.4 * (_hash(row, 0 * XX, 4) - 0.5)
    seam = (YY + 2) % 7 == 0
    T.put(YY >= 0, 'nh_timber', whole(s - 0.6 * seam, 2))
    # floor
    vx, vy = 32, b - 6
    u = (XX - vx) / (YY - vy + 1e-6) * 30
    f = (YY >= b + 26)
    line = np.abs(((u + 200) / 7.0) % 1 - 0.5) > 0.44
    T.put(f, 'nh_floorboard', whole(4.2 + 0.5 * (_hash(np.floor((u + 200) / 7.0), 0 * XX, 6) - 0.5) - 1.0 * line, 2))


def window(T, art, p):
    """Blue dusk outside: a hill of snow, two far spruces, falling flakes. The bars are unequal and snow lies on them, so that no two cross."""
    x0, y0, x1, y1 = (3, 3, 17, 16) if art else (-6, 4, 7, 23)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y1 + 1), 'nh_timber', 5.0)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 2), 'nh_timber', 5.8)
    T.put(box(x0 - 3, y1 + 2, x1 + 3, y1 + 2), 'nh_timber', 6.2)
    T.put(box(x0 - 2, y1 + 3, x1 + 2, y1 + 3), 'nh_timber', 2.6)
    on = box(x0, y0, x1, y1)
    T.put(on, 'nh_bluehour', whole(1.6 + 2.8 * (YY - y0) / (y1 - y0), 4))
    far = YY > y1 - 4.4 + 1.6 * np.sin((XX - x0) / 4.4 + 2.4)
    T.put(on & far, 'nh_nightsnow', whole(5.4 + 0.5 * (y1 - YY), 4))
    for x, h in (((13, 7), (6, 5)) if art else ((2, 9),)):                  # spruces, each bough a little to one side
        foot = y1 - 1
        for k in range(h):
            T.put(on & (YY == foot - h + 1 + k) & (np.abs(XX - x) <= (0, 0, 1, 1, 1, 2, 2, 2, 3)[k]), 'nh_spruce', 1.8)
        T.dot(x + 1, foot - h + 3, 'nh_spruce', 6.0)
        T.dot(x - 1, foot - h + 5, 'nh_spruce', 6.0)
    high = y1 - y0 + 1
    for x, y, laps, s in FLAKES[art]:                                     # each flake falls a whole number of times the window's height
        r = (y + p * laps * high / BEATS) % high
        c = x + np.round(0.8 * np.sin(2 * np.pi * (p / BEATS + y / 7.0)))
        if x0 <= c <= x1:
            T.dot(c, y0 + int(r), 'nh_snow', s)
    if art:
        T.put(box(9, y0, 9, y1), 'nh_timber', 4.6)
        T.put(box(10, 8, x1, 8), 'nh_timber', 4.6)
        T.put(box(10, 7, x1, 7) & (XX != 13) | box(15, 6, x1, 6), 'nh_nightsnow', 7.6)
    else:
        T.put(box(0, 12, x1, 12), 'nh_timber', 4.6)
        T.put(box(0, 11, x1, 11) | box(4, 10, x1, 10), 'nh_nightsnow', 7.6)
    drift = y1 - (0.4 + 2.2 * ease((x0 + 4.5 - XX) / 5.0) if art else 1.2 * ease((XX - 3) / 4.0))
    T.put(on & (YY >= drift), 'nh_nightsnow', 7.8)


FLAKES = {True: [(4, 1, 1, 6.0), (6, 8, 2, 7.0), (7, 4, 1, 5.0), (11, 0, 2, 7.0), (12, 11, 1, 5.0), (15, 6, 1, 6.0), (16, 2, 2, 7.0), (14, 9, 1, 5.0)],
          False: [(1, 2, 1, 6.0), (3, 13, 1, 7.0), (5, 7, 1, 6.0), (6, 17, 1, 7.0), (0, 10, 1, 5.0)]}


def shelf(T, x0, x1, y, things):
    T.put(box(x0, y, x1, y), 'nh_timber', 5.6)
    T.put(box(x0, y + 1, x1, y + 1), 'nh_timber', 2.2)
    x = x0 + 1
    for kind, w, h, name, s in things:
        on = box(x, y - h, x + w - 1, y - 1)
        T.put(on, name, s)
        if kind == 'jar':
            T.put(box(x, y - h, x + w - 1, y - h), 'nh_tin', 6.0)
            T.put(box(x, y - h + 1, x, y - 2), name, s + 1.6)
        if kind == 'tin':
            T.put(box(x, y - h, x + w - 1, y - h), name, s + 1.5)
            T.put(box(x + w - 1, y - h + 1, x + w - 1, y - 1), name, s - 1.0)
        if kind == 'cloth':
            for k in range(h):
                T.put(box(x, y - 1 - k, x + w - 1, y - 1 - k), *[(name, s), ('nh_wool', 6.0), ('nh_cloth_plum', 4.0), ('nh_paint_blue', 4.4)][k % 4])
        x += w + 1


def stove(T, art, open_=0, glow=0.0):
    b = PLAN[art]['B']
    cx = 39
    prof = {2: 4, 3: 5, 4: 4, 5: 5, 6: 6, 7: 6, 8: 6, 9: 6, 10: 6, 11: 6, 12: 6, 13: 5, 14: 5, 15: 4, 16: 4}
    for k in range(2, 29):
        w = prof.get(k, 5)
        on = (YY == b + k) & (np.abs(XX - cx) <= w)
        u = (XX - cx) / 6.0
        T.put(on, 'nh_castiron', whole(1.8 + 1.8 * np.exp(-((u + 0.55) / 0.3) ** 2) + (1.6 if k in (2, 5) else 0) - (1.0 if k in (4, 14) else 0), 2))
    T.put(box(35, b + 27, 43, b + 29), 'nh_castiron', whole(2.6 - 0.8 * (YY == b + 29), 2))       # the foot of the stove, seen under the table
    T.put(box(34, b + 30, 35, b + 32) | box(42, b + 30, 43, b + 31), 'nh_castiron', 1.4)
    T.put(box(38, b + 28, 41, b + 28), 'nh_stovelight', 3.0)
    T.put(box(43, b + 9, 43, b + 10), 'nh_castiron', 7.0)                                             # the door's handle
    d = box(38, b + 7, 42, b + 11)
    T.put(d, 'nh_castiron', 3.4)
    if open_:
        T.put(d, 'nh_stovelight', whole(5.5 + 0.7 * (YY - b - 7) + glow, 2))
        T.put(box(43, b + 6, 44, b + 12), 'nh_castiron', 2.6)
    else:
        T.put(box(39, b + 8, 41, b + 8), 'nh_stovelight', 4.6 + glow)
        T.put(box(38, b + 10, 41, b + 10), 'nh_stovelight', 5.4 + glow)


def pipe(T, art):
    b = PLAN[art]['B']
    if art:
        on = box(38, 0, 41, b + 1)
        T.put(on, 'nh_castiron', whole(np.select([XX == 38, XX == 39, XX == 40], [2.6, 4.4, 2.6], 1.4), 2))
        for y in (4, 13):
            T.put(box(38, y, 41, y), 'nh_castiron', 1.0)
        return
    pts = [(40, b + 2), (40, b + 1), (51, 19), (51, 0)]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, 60):
            x, y = xa + (xb - xa) * t, ya + (yb - ya) * t
            for i, s in enumerate((2.6, 4.4, 2.6, 1.4)):
                T.dot(x - 2 + i, y, 'nh_castiron', s)


def counter(T, art):
    b = PLAN[art]['B']
    T.put(box(0, b + 14, 32, b + 15), 'nh_timber', 6.0)
    T.put(box(0, b + 16, 32, b + 27), 'nh_brickshade', whole(3.4 - 0.8 * (XX % 8 == 3), 2))


FUR = dict(o=('nh_gingercat', 4.6), O=('nh_gingercat', 3.4), w=('nh_gingercat', 9.2), W=('nh_gingercat', 7.6), p=('nh_skin', 6.2), i=('nh_skin', 5.6), e=('nh_hair', 0.4), E=('nh_gingercat', 2.0))


def cat(T, art, p):
    b = PLAN[art]['B']
    at = CAT_AT[p]
    T.sprite(CATBODY, 21, b + 14, FUR)
    for x, y in ((20, 14), (19, 14), (18, 14), (18, 13), (18, 12), (19, 11)):
        T.dot(x, b + y, 'nh_gingercat', 4.4 if y % 3 else 3.0)
        T.dot(x + 1, b + y, 'nh_gingercat', 4.4 if y % 3 else 3.0)
    T.sprite(CATHEAD[at], 22 + (1 if at == 'up' else 0), b + 7, FUR)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


WHO = {'girl': dict(skin=3.0, cloth=('nh_paint_blue', 5.6), cuff=('nh_snow', 6.0)), 'man': dict(skin=7.6, cloth=('nh_cloth_green', 4.6), cuff=('nh_cloth_green', 2.8))}


def skin(v):
    return dict(s=('nh_skin', v), l=('nh_skin', v + 0.7), S=('nh_skin', v - 0.8), n=('nh_skin', v + 1.0), m=('nh_skin', v - (2.4 if v > 6 else 1.6)), c=('nh_skin', v - 0.8), d=('nh_skin', v - 1.6), e=('nh_hair', 0.0), x=('nh_skin', 0.4))


INK = {'girl': dict(skin(3.4), h=('nh_hair', 0.8), H=('nh_hair', 2.0)), 'man': dict(skin(7.6), h=('nh_steel', 5.4), b=('nh_steel', 5.0))}


BONE = 9.6                                                                      # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for both and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b, below and behind the line between them (side -1 for somebody who faces left, 1 for right); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, who, a, h, side):
    """A sleeve from shoulder a over the elbow, a cuff, and a hand with its thumb, whose middle is h."""
    name, v = WHO[who]['cloth']
    a, b, h = (np.array(q, float) for q in (a, elbow(a, h, side), h))
    d = (h - b) / np.hypot(*(h - b))
    c = h - d * 2.4
    sl = thick(a, b, 2.1, 1.9) | thick(b, c, 1.9, 1.6)
    T.put(sl, name, v)
    T.lift(sl & ~shifted(sl, 0, 1), 0.7)
    T.lift(sl & ~shifted(sl, 0, -1), -0.9)
    T.put(thick(c - d, c, 1.6, 1.6), *WHO[who]['cuff'])
    s = WHO[who]['skin'] + (0.6 if who == 'girl' else 0)
    up = np.array([d[1], -d[0]]) * side                                         # the thumb's side of the hand
    on = thick(h - d * 0.6, h + d * 0.5, 1.4, 1.3) | thick(h + up * 1.2, h + up * 1.9 + d * 0.4, 0.6, 0.6)
    T.put(on, 'nh_skin', s)
    T.lift(on & ~shifted(on, 0, 1), 0.7)


def head(T, who, x, y, kind, eye='on', mood='flat', left=False):
    """A head with its first row at y; the man's brows sit a row above the eye and come down when he is worried."""
    rows = [list(r) for r in (GIRL if who == 'girl' else MAN)[kind]]
    n = len(rows)
    i, j = next((i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == 'e')
    if who == 'man' and mood != 'worry':
        for k, c in enumerate(rows[j - 1]):
            if c == 'b':
                rows[j - 1][k], rows[j - 2][k] = 's', 'b'
    if kind == 'side':
        if eye == 'down':
            rows[j][i], rows[j + 1][i] = 'd', 'e'
        if eye == 'shut':
            rows[j][i] = rows[j][i - 1] = 'd'
        my = j + 3
        if mood == 'flat':
            rows[my][9] = 'm'
        if mood == 'glad':
            rows[my][9], rows[my][8], rows[my - 1][7] = 'm', 'm', 'c'
        if mood == 'worry':
            rows[my][9], rows[my + 1][8] = 'm', 'c'
        if mood == 'gape':
            rows[my][9] = rows[my][8] = rows[my + 1][9] = rows[my + 1][8] = 'x'
    else:
        my = j + 3
        for k in (4, 5, 6):
            rows[my][k] = 'm' if k == 5 else 'c'
        if mood == 'gape':
            rows[my][5] = rows[my + 1][5] = 'x'
    T.sprite([''.join(r) for r in rows], x, y + n - 1, INK[who], flip=left)


def body(T, who, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - 0.6 * (~shifted(on, -1, 0) | ~shifted(on, 1, 0)) + 0.6 * (on & ~shifted(on, 0, 1)), 2))
    return on


def girl(T, art, p, front):
    """The thinker at the left; front False: what lies behind the table, True: the arms and the head in front of it."""
    b = PLAN[art]['B']
    at = GIRL_AT[p]
    if not front:
        T.put(box(0, b + 31, 9, b + 42), 'nh_timber', whole(4.0 - 0.8 * (XX > 7), 2))
        name, v = 'nh_hillside', 4.4
        on = thick((4, b + 29), (17, b + 28), 2.8, 2.4) | thick((17, b + 28), (16, b + 39), 2.4, 1.8)
        T.put(on, name, v)
        T.put(box(14, b + 40, 20, b + 42), 'nh_cloth_white', 6.0)
        return
    name, v = WHO['girl']['cloth']
    n = 1 if at == 'put2' else 0                                                # she leans over the table for the far piece
    on = body(T, 'girl', [(3 + n, b + 12), (10 + n, b + 12), (13 + n, b + 14.5), (14, b + 20), (13, b + 30), (0, b + 31), (0, b + 14)], name, v)
    T.put(on & (YY >= b + 14) & (YY <= b + 15) & ((XX + YY) % 3 == 0), 'nh_snow', 6.0)
    eye, mood, k = dict(think=('down', 'flat', 'side'), see=('on', 'flat', 'side'), gape=('on', 'gape', 'side'), calm=('on', 'flat', 'side'), shrug=('on', 'flat', 'front'), point=('on', 'gape', 'side'), put1=('down', 'flat', 'side'), put2=('down', 'flat', 'side'))[at]
    head(T, 'girl', 2 + n, b, k, eye, mood)
    s = (8 + n, b + 15)
    if at == 'think':
        limb(T, 'girl', s, (11.3, b + 12), 1)
    elif at == 'shrug':
        limb(T, 'girl', (11, b + 15), (18, b + 12), 1)
        limb(T, 'girl', (3, b + 15), (1.5, b + 14.8), -1)
    elif at == 'point':
        limb(T, 'girl', s, (15.5, b + 9.5), 1)
        T.put(box(17, b + 9, 19, b + 9), 'nh_skin', 4.4)
    elif at == 'put1':
        limb(T, 'girl', s, (24.5, b + 18), 1)
    elif at == 'put2':
        limb(T, 'girl', s, (27.5, b + 16), 1)
    else:
        limb(T, 'girl', s, (18.4, b + 21), 1)


def logs(T, art):
    """The stack of split logs at the right edge: some lie end on, some along, no two alike."""
    b = PLAN[art]['B']
    T.put(box(57, b + 27, 63, b + 42), 'nh_timber', 0.8)
    for x, y, s in ((59, 27, 5.8), (57, 31, 6.6), (60, 35, 5.6), (57, 39, 6.2)):
        T.put(box(x, b + y, 63, b + y + 2), 'nh_iron', whole(3.4 + 0.9 * (YY == b + y) - 1.0 * (YY == b + y + 2), 2))
        T.put(box(x, b + y, x + 1, b + y + 2), 'nh_drygrass', s)
        T.dot(x + 1, b + y + 1, 'nh_drygrass', s - 1.4)


def log(T, x, y, long):
    """A split log held level: bark below, pale wood above and at its left end."""
    T.put(box(x, y, x + long - 1, y + 1), 'nh_drygrass', 5.6)
    T.put(box(x, y + 2, x + long - 1, y + 2), 'nh_iron', 4.0)
    T.put(box(x, y, x, y + 1), 'nh_drygrass', 7.4)


def man(T, art, p, front):
    b = PLAN[art]['B']
    at = MAN_AT[p]
    if not front:
        logs(T, art)
        T.put(box(50, b + 31, 55, b + 42), 'nh_brickshade', whole(3.6 - 0.8 * (XX < 52), 2))
        on = thick((58, b + 29), (46, b + 28), 2.8, 2.4) | thick((46, b + 28), (47, b + 38), 2.4, 1.8)
        T.put(on, 'nh_drygrass', 3.0)
        T.put(box(45, b + 38, 49, b + 42) | box(43, b + 40, 49, b + 42), 'nh_cloth_rust', whole(5.0 + 2 * (YY % 2), 2))
        return
    name, v = WHO['man']['cloth']
    if at == 'bend':
        on = body(T, 'man', [(52, b + 14), (58, b + 15), (62, b + 20), (63, b + 31), (49, b + 31), (48, b + 20)], name, v)
        head(T, 'man', 53, b + 7, 'side', 'down')
        limb(T, 'man', (55, b + 19), (62, b + 32), 1)
        return
    if at == 'half':
        body(T, 'man', [(52, b + 13), (58, b + 13), (63, b + 17), (63, b + 31), (49, b + 31), (48, b + 20), (49, b + 15)], name, v)
        head(T, 'man', 52, b + 4, 'side', 'down')
        if p > 10:
            log(T, 58, b + 24, 6)
        limb(T, 'man', (55, b + 17), (62.2, b + 25.8), 1)
        return
    n = LEAN[p]
    on = body(T, 'man', [(x - n * (b + 31 - y) / 17, y) for x, y in ((52, b + 12), (59, b + 12), (63, b + 14), (63, b + 31), (49, b + 30), (48, b + 20), (49, b + 14.5))], name, v)
    T.put(on & (YY >= b + 16) & (YY <= b + 17), 'nh_wool', np.where(YY == b + 16, 6.6, 5.0))
    s = (54 - n, b + 15)
    if at == 'away':
        head(T, 'man', 51, b + 1, 'side')
        if p > 10:
            log(T, 57, b + 22, 7)
        limb(T, 'man', s, (61.4, b + 21), 1)
        return
    if at == 'turn':
        head(T, 'man', 50, b + 1, 'front')
        if p > 10:
            log(T, 44, b + 19, 9)
        limb(T, 'man', s, (47.6, b + 19.8), -1)
        return
    eye, mood = dict(look=('on', 'flat'), feed=('on', 'flat'), close=('on', 'flat'), read=('down', 'flat'), frown=('down', 'worry'), ask=('on', 'worry'), glad=('on', 'glad')).get(at, ('down', 'glad'))
    head(T, 'man', 50 - n, b + 1, 'side', eye, mood, left=True)
    if at in ('feed', 'close'):
        limb(T, 'man', s, (45, b + 8.5), -1)
        if at == 'feed':
            log(T, 41 if p == FEED else 39, b + 8, 6)
    elif at.startswith('jump') or at.startswith('back'):
        c = {'jump1': (5, 0), 'jump2': (3, 2), 'jump3': (1, 0), 'back1': (7, 2), 'back2': (6, 1)}[at]
        x, y = cell(*c, art)
        limb(T, 'man', s, (x + 4, y - 0.5), -1)
    else:
        limb(T, 'man', s, (45.6 - n, b + (20 if p in (1, 3) else 21)), -1)


def table(T, art, p):
    b = PLAN[art]['B']
    T.put(box(19, b + 28, 20, b + 41) | box(43, b + 28, 44, b + 41), 'nh_timber', 2.6)
    T.put(box(17, b + 16, 46, b + 26), 'nh_timber', 5.0)
    T.put(box(17, b + 27, 46, b + 27), 'nh_timber', 2.8)
    c, r = np.floor((XX - 20) / 3), np.floor((YY - b - 17) / 2)
    T.put(box(19, b + 16, 44, b + 25), 'nh_timber', 3.0)
    on = box(20, b + 17, 43, b + 24)
    T.put(on, 'nh_timber', np.where((c + r) % 2 == 1, 2.0, 5.6))
    red, cream, pile = pieces(p)
    for L, name, s in ((red, 'nh_paint_red', 5.0), (cream, 'nh_drygrass', 7.0)):
        for q in L:
            x, y = cell(*q, art)
            T.put(box(x, y, x + 2, y), name, s + 1)
            T.put(box(x, y + 1, x + 2, y + 1), name, s - 1.4)
    for k in range(pile):
        T.put(box(45, b + 24 - 2 * k, 46, b + 24 - 2 * k), 'nh_drygrass', 8.0)
        T.put(box(45, b + 25 - 2 * k, 46, b + 25 - 2 * k), 'nh_drygrass', 5.5)


def boots(T, art):
    f = PLAN[art]['boots']
    ink = dict(c=('nh_wool', 7.0), k=('nh_cloth_yellow', 3.4), K=('nh_cloth_yellow', 5.0), d=('nh_cloth_yellow', 2.0), t=('nh_wool', 8.0), u=('nh_hair', 1.0))
    for x, y in ((30, f), (21, f + 1)):
        T.put(box(x + 1, y, x + 8, y), 'nh_floorboard', 2.0)
    T.sprite(BOOT, 30, f - 1, {**ink, 'k': ink['d'], 'K': ink['k']})
    T.sprite(BOOT, 21, f, ink)


def fire(p):
    """How high the fire burns, 0 to 1: it sinks while they think, a new log lifts it, and it sinks again; a slow breath on top."""
    up = ease((p - FEED) / 5.0) * (1 - ease((p - 20) / 12.0)) if p >= FEED else 0.0
    return float(np.clip(0.12 + 0.8 * up + 0.08 * np.sin(2 * np.pi * p / 16.0), 0, 1))


def firelight(im, art, p):
    """The stove's light on whatever stands round it, in soft steps: each pixel is raised in proportion to its own brightness, so blue stays blue and wood turns gold. On the face the part that breathes fades out below row 28."""
    b = PLAN[art]['B']
    r = np.hypot((XX - 39) * 0.85, YY - b - 10)
    near = np.round(np.clip(1.15 - r / 26.0, 0, 1) * 8) / 8
    move = 1.0 if art else np.clip((YY - 28) / 8.0, 0, 1)
    k = near * (0.34 + 0.22 * np.round(fire(p) * 6) / 6 * move)
    k = k * (1 - 0.75 * im.max(2) / 255.0)
    return im * (1 + k[..., None] * np.array([1.25, 0.75, 0.25]))


def steam(im, art, p):
    """Damp boots: two thin wisps that climb half a row a pose, sixteen rows a loop, twice their own length."""
    f = PLAN[art]['boots']
    for x, y, seed in ((24, f - 8, 0.0), (33, f - 9, 3.0)):
        up = y - YY
        mid = x + 0.05 * up + 1.1 * np.sin(2 * np.pi * (up / 11.0 - p / BEATS) + seed)
        body = 0.5 + 0.5 * np.sin(2 * np.pi * ((up - 0.5 * p) / 8.0) + seed)
        a = np.where((YY >= PLAN[art]['B'] + 25) & (up >= 0) & (up < 7) & (np.abs(XX - mid) < 1.0), (0.18 + 0.38 * body) * np.clip(1.1 - up / 8.0, 0, 1), 0.0)
        a = (np.round(a * 5) / 5)[..., None]
        im = im * (1 - a) + colours('nh_steam', np.full((N, N), 6.5)) * a
    return im


def scene(p, art):
    p %= BEATS
    b = PLAN[art]['B']
    T = Tones()
    room(T, art)
    if art:
        window(T, art, p)
        shelf(T, 22, 34, 7, [('jar', 3, 4, 'nh_cloth_teal', 4.0), ('tin', 3, 5, 'nh_paint_yellow', 3.4), ('jar', 3, 3, 'nh_cloth_plum', 4.0)])
        shelf(T, 46, 63, 6, [('tin', 4, 4, 'nh_paint_red', 3.6), ('jar', 3, 4, 'nh_paint_yellow', 4.0), ('cloth', 7, 4, 'nh_cloth_teal', 4.0)])
        shelf(T, 46, 63, 15, [('jar', 3, 5, 'nh_greens', 4.0), ('jar', 3, 4, 'nh_cloth_rust', 4.6), ('tin', 5, 4, 'nh_paint_blue', 4.2), ('jar', 3, 5, 'nh_wool', 6.0)])
    else:
        window(T, art, p)
        shelf(T, 55, 63, 8, [('tin', 4, 4, 'nh_paint_red', 3.6), ('jar', 3, 4, 'nh_paint_yellow', 4.0)])
        shelf(T, 55, 63, 17, [('jar', 3, 5, 'nh_greens', 4.0), ('tin', 5, 4, 'nh_paint_blue', 4.2)])
    counter(T, art)
    pipe(T, art)
    stove(T, art, MAN_AT[p] == 'feed', 1.6 * fire(p))
    cat(T, art, p)
    girl(T, art, p, False)
    man(T, art, p, False)
    table(T, art, p)
    if p in PAW:
        x, y = {'up': (31, b + 13), 'on': cell(3, 0, art), 'mid': cell(3.5, 0.5, art), 'to': cell(4, 1, art)}[PAW[p]]
        leg = thick((28, b + 12), (x + 1, y), 1.5, 1.3)
        T.put(leg, 'nh_gingercat', 9.0)
        T.put(leg & ~shifted(leg, 1, 0) & (YY > b + 12), 'nh_gingercat', 7.4)
    boots(T, art)
    girl(T, art, p, True)
    man(T, art, p, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return steam(firelight(im, art, p), art, p)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '10CE 26DC 2E9C 153A 121D 2002 1880 3080 6E80 1A4E 1669 2268 1A80 3380 7380 1C80 3680 7880 1F76 95A1 9976 1F80 3B80 7D80 2068 18C4 284F 2280 4080 8280 2480 4580 8680 248C 1E4A 29DC 27AB 4ABD 8BA1 27E0 20A0 2B6C 2A80 4F80 9080 2ABE 23B7 2DA2 2C80 5480 9480 2C93 6482 44C8 2D3A 20D5 3099 30CE 5A02 97BE 313B 28D2 318B 3378 6E7C 46E0 36EF 2EA7 363D 37C4 7609 491D 3ACE 347B 3CFA 3C07 7C45 4AA6 3D0E 3224 383F 3E6B 7120 B0F5 3E80 6280 6480 3F15 8970 41E6 4006 2CB5 3349 423F 8101 4D1A 4270 8E49 42BE 440F 39EF 3F5C 4480 B880 AE80 4498 8373 4D79 449C 1FF1 2E80 46CD 2FEA 348E 470B 428B 4B0B 4737 8584 4E6E 4835 29C1 2CD3 4893 7A86 B59E 4905 3323 3580 496D 888B 4E98 4B92 8B51 4F80 4B96 329E 3583 4C8A 307D 4A97 4CB3 7E9B B7B9 4E6D 8E6D 4FA4 4F22 34DC 3636 508D 429B 44F0 512C 91D6 5080 5254 3852 3727 5431 8532 BBD8 54D1 34C5 4D84 567E 3C02 3841 5680 95A2 528B 57C4 88A3 BD69 57F9 4736 4712 5946 36B1 4EA0 5B21 3E26 3890 5B80 4080 3A80 5C80 7680 A080 5D0E 9B1B 5475 5EDD 3F75 3953 5F12 38DB 4F92 606E 58BF 76CB 6084 4256 3A3B 60AF 386F 314E 6262 926A C2D9 62EF 7B33 A2C1 6359 445A 3AA1 63F1 602A 661C 6606 A307 5774 662B 4292 3A76 671D 971D C4A2 6760 45EE 3B67 69DA 65AD 6AAD 6B09 476D 3BB5 6B23 394C 3206 6C6E 8405 A972 6C80 4280 3480 6E00 AAC3 58F7 6F75 9EC1 C978 6FAD 4989 3C76 7081 AF56 4E18 7117 445B 34BE 7280 5280 4180 738F 4B1E 3CC4 74E4 5BB9 5606 7558 3E30 3365 756D 4594 358A 76FC 4C9C 3D71 78FE 8F88 B1EC 7906 4714 357E 7A4F 8527 8DCF 7D27 4EFE 3DDB 7E1B 490C 365D 7F0B AAB4 CE84 8017 5D4B 4680 827A 8ACE 8FFC 82D9 520A 3F01 8396 4AF3 9232 83BE 68CE 43D8 83DF 2075 3375 848A AF45 D073 8636 9B74 BAA3 8663 6003 4780 8780 8480 8680 878E 6B53 4480 89B6 619D 5310 89CE 9293 9739 8BDC 626C 4820 8C0B 6D20 4489 8C0E 4F47 3C63 8C0E 7840 729E 8E49 95D6 98A2 8F6D A2AC BF65 8FD1 68CD 4C59 9078 6F78 6061 915D 648A 4880 91CA 6FC8 4591 9420 A73F C22A 9486 6AA2 4C80 964B 66F6 495D 9829 6CC0 4D62 988A 55A9 39A0 9BA7 7CB5 707C 9BCE 66BC 3494 9C5C 6958 49D2 9D05 6FB3 4DDC 9D7D 5782 3A80 9D97 7909 622B 9E3E A831 A9AB 9FBE 3494 1D80 A086 6894 3580 A257 717F 4E6B A2CA 5917 3A96 A322 9476 8F7B A4C6 7711 521E A4DD 6A17 3580 A50E 2A79 3480 A5BE 72D8 AE5B A73C AE07 ABBD A780 362A 1D80 A7CA 7377 4E65 A8EE 70BA 2E80 A9AA 4E8C 368F AA1A 8E80 7B95 AA84 7982 5280 AAA2 6C91 35C4 AC6E 6036 3CED AD8D 75F0 4F70 ADB6 97C1 8DA7 AF80 6C80 4680 B076 7C03 5380 B4EE 7AB9 512E B575 9D75 8694 B780 A374 9580 B89E 2D61 3580 B8EA 95E7 56D7 BA84 6FD3 46BE BAAA 7FAB 53D5 BBDB A0FD 87DE C157 6567 381E C163 9F2A 5D80 C1DD 72E3 4780 C2C3 2EB5 3680 C322 5EAB 38B8 C3D4 A53E 892F C42C D201 DCAB C45D AFC3 9594 C694 844E 5494 C780 4080 3980 C980 63BB 3909 C9F6 7609 47CE CACA 8CBA 2D7E CCE6 9251 337C CE03 A638 5EBB CE6C AACD 8AEF D0C5 30DD 373A D139 9442 3380 D6D1 966D 338A D6FE BEEA A0BD D6FF AA9B 5F80 D902 E0D0 E29F D9D3 B6BE 70D8 DAF3 8504 51C2 DAF9 C6D2 AA25 DBF7 9AA6 2D31 DCCB C257 A1B3 DD52 AD78 6080 E002 CECE B380 E175 906A 5B15 E2E1 E68C E449 E438 CC15 AB80 E4D1 C679 A339 E52A 8963 52C7 E563 59B8 2380 E5E3 81D3 4980 E719 888E 4280 E77A B28B 6153 E880 D280 C880 E8F5 9B91 63F5 E996 D920 BD80 EA3D EBA2 E5F1 EAE6 D019 ACC4 EC3C 8A67 4280 EDEC B69A 4069 EF77 DC89 BE1A EFA4 B912 8C80 F080 CD80 8980 F103 8C35 4280 F209 CD09 A5A7 F37D B9F2 4104 F50A A11E 657D F5BD 8E34 42C3 F5DD 69AE 2680 F607 E052 BF61 F705 57ED 3FE3 F9D1 D798 9654 FA28 BDDF 8D80 FBE0 B6D1 80E7 FE57 59F2 408E FE68 91BD 4380 FF26 C162 8E9E FF4D 78AE 2A80 FF64 D520 AA89 FF76 D509 9454 FF78 DD96 979E FF80 8A24 2E2D FF80 9BDA 3B46 FF80 AEA1 4846 FF80 BB80 5480 FF80 C5DE 8FD0 FF80 CC80 6080 FF80 D980 7880 FF80 DB1A AC19 FF80 F2FF CB27 FF80 F871 CC9E'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'checkers')


if __name__ == '__main__':
    skies = {'plank wall': [(y, pk.shade('nh_timber', s)) for y, s in ((4, 3.0), (25, 4.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
