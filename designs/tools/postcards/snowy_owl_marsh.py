"""snowy-owl-marsh: a snowy owl on an old post in a winter salt marsh turns its head wherever a distant birdwatcher turns the scope, and is never seen; New Hampshire, held for 26 December 2028, on a 64x64 LED panel.

The picture. We look over the salt marsh at Hampton towards the sea in the first light. Straw-coloured salt hay lies in clumps with snow between them, a tidal creek with ice along its near bank winds away behind the owl's post, and thin smoke drifts off the open water. The posts are what is left of the staddles on which hay was once stacked; most wear a cap of snow. Across the creek, far off,
a birdwatcher in a violet coat and a blue green hat bends over a scope on three legs.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The scope points left along the shore, then out to sea, then right, and the owl's head follows it one pose later: left, away from us, right. The scope goes on round until it points straight at the owl. The owl's head has followed there too, three quarters of a turn in all, so its eyes are on us and the watcher gets the
blank white back of a head: one more post with a cap of snow. The owl shuts its eyes and sinks down a row. The watcher straightens up beside the scope, sees nothing, shrugs, and bends to the scope again; the owl opens one eye, then the other, and follows it back the way it came.

How the loop closes. The scope and the head go round three quarters of a turn and the same three quarters back, in view, and the last pose leads into the first. The smoke drifts one column a pose, 32 a loop, and its strip repeats every 32. The loop opens with the scope at the right and the owl's two eyes towards us.

The face. The horizon is at row 31, the owl's head begins there and its post is short. The clock and date stand on plain pale blue sky with the dark text pair, and nothing changes at x 10-54 above row 28. The art raises the horizon by seven rows, shows more of the post and the creek, and has two thin bars of cloud.

Facts, from written sources (pages of BBC Wildlife and an encyclopedia on the snowy owl, NH Audubon on the estuary, Hampton's Lane Library on salt hay). A snowy owl can turn its head up to 270 degrees; it is 0.53 to 0.71 m long, has yellow eyes, a short black bill and feathered feet, and in winter it perches on fence posts, among other things. In one winter study the owls sat for 98% of the
daylight. The Hampton-Seabrook estuary has the largest salt marsh in the state, about 5,000 acres, and the staddles may still be seen there. Birders are asked to keep their distance.

Sizes. The owl is 22 rows from the crown to the tip of its tail and 19 to its feet: about 32 px to the metre, 0.6 m as it sits. The post is 9 columns, 0.28 m. The watcher stands 16 rows tall with the hat, about 9 px to the metre, so between three and four times as far from us as the owl.

Where it departs from them. A real watcher at that size would be some twenty metres from the owl; the panel cannot show the hundreds of metres that would be right, so the creek is put between them. The posts are few and unlike where staddles stand in close groups. An owl that follows a scope is an invention. The clumps of hay are rounder than the flat swirls of a real marsh. That the sun
rises over the sea there, in the south-east, is general knowledge and not from a source.

Set here for the series: the ramps nh_marshdawn, nh_creek and nh_staddle; `tuft`, `marsh`, `banks` and `ice`, `smoke`, `post` and `cap`; the owl's `BODY` with `HEADS`, and the watcher's `WATCH`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snowy-owl-marsh'
FRAMES, SPEED = 48, 200
META = {"title": "Snowy Owl", "category": "nature",
        "description": "A snowy owl on an old post in the winter salt marsh at Hampton turns its head wherever a distant birdwatcher turns the scope, and is never seen. "
                       "#newhampshire #winter #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nh_marshdawn': pk.make_ramp(['#44668E', '#7A9CBC', '#A4C0D0', '#CCD6D0', '#F4D8A6', '#FFEDC4']),
    'nh_creek': pk.make_ramp(['#1C2E48', '#34506E', '#587C98', '#8CACBC', '#D8C8A8', '#FFE8B8']),
    'nh_staddle': pk.make_ramp(['#221C2C', '#453C48', '#6E6468', '#9C9088', '#CCBAA0', '#F6E2BE']),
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
FINE = ('nh_marshdawn', 'nh_creek', 'nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice',
        'nh_sunice', 'nh_slate', 'nh_dusk', 'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater', 'nh_snow',
        'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')   # quarter steps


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


# ---- the snowy owl, 16 columns wide; its body faces left and never turns, only the head goes round

# Letters: W white in the light, w white, s shade, d deep shade, b a dark bar, B a faint one, Y yellow eye, P pupil, k bill, c a shut eye, f a feathered foot
BODY = '''
...WWwsssdss....
..WWWwwwwwsss...
.WWWwwwwwsswss..
.WWwwwwwswwwssd.
WWWwBBwwswbbwsd.
WWWwwwwsswwwwsd.
WWWwwwwswwwwbbsd
WWwwwBBswbbwwwsd
.WWwwwwswwwwwwsd
.WWwwwwsswwbbwsd
..WWwBBwswwwwwsd
...WsssssssbbwSd
...WfffsWfffswsd
...ffffdfffdbbd
............dwsd
............dbbd
.............dd.'''
# the head by where the bill points: 0 left, then by steps of an eighth round by the far side: 2 away from us, 4 right, 6 at us
HEADS = {
    0: '''
..WWwws..
.WWwbbws.
WWwwwwwws
WPYwwbwws
wPYwwwwws
kWwwwwwsd
.WWwwwsd.''',
    1: '''
..WWwws..
.WWwwbbs.
WWwwwwwws
YWwbbwwws
WWwwwwwws
WWwwwwwsd
.WWwwwsd.''',
    2: '''
..WWwws..
.WWbbwws.
WWwwwwwws
WWwwwbbws
WWwwwwwws
WWwwwwwsd
.WWwwwsd.''',
    3: '''
..WWwws..
.WWbbwws.
WWwwwwwws
WWwwbbwwY
WWwwwwwws
WWwwwwwws
.WWwwwsd.''',
    4: '''
..WWwws..
.WWwbbws.
WWwwwwwws
WWwbwwYPw
WWwwwwYPw
WWwwwwwwk
.WWwwwss.''',
    5: '''
..WWwws..
.WWwwbbs.
WWwwwwwws
WWwYPwwPY
WWwYPwwPY
WWwwwwkws
.WWwwwss.''',
    6: '''
..WWwws..
.WWbbwws.
WWwwwwwws
WYPwwwPYs
WYPwwwPYs
WWwwkwwsd
.WWwwwsd.''',
    'one': '''
..WWwws..
.WWbbwws.
WWwwwwwws
WYPwwwwws
WYPwwwccs
WWwwkwwsd
.WWwwwsd.''',
    'shut': '''
..WWwws..
.WWwwwws.
WWwwwwwws
WWwwwwwws
WccwwwccS
WWwwwwwsd
.WWwwwsd.''',
}

# ---- the birdwatcher, 13 rows when standing. Letters: H hat, h its band, s skin, n nose, e eye, m mouth, V coat, v coat in shade, g mitten, K k trousers, b boots, T t scope, l tripod, o the lens, O light in it
# each drawing: the column of the tripod's middle, rows. The watcher walks round the tripod; the scope turns on it
WATCH = {
    0: (4, '''
.......HHH.....
......HHHHH....
OTTTt..shhh....
oTTTTTns.VVV...
...lt.gVVVVVV..
...ll...VvVVVv.
..l.l....vVVVv.
..l.l....KKKKk.
..l..l...KK.Kk.
.l...l...KK.kk.
.l....l..Kk..kk
.l....l.bbb.bbb'''),
    1: (4, '''
.......HHH.....
......HHHHH....
.OTt..hhhHH....
.oTTTt.sHH.....
...TTg.VVVVV...
...l.gVVVVVVv..
...ll..VVVVvv..
..l.l..vVVVvv..
..l..l.KKKkk...
.l...l.KK.kk...
.l....lKK.kk...
.l....lbb.bb...'''),
    2: (7, '''
......HHH......
.....HHHHH.....
.....HHHHH.....
.....hhhhh.....
....VVVVVVv....
...VVVVVVVvv...
...VvVVVVvvv...
...ggVVVVvgg...
..l..vvvvv..l..
..l..KK.kk..l..
.l...KK.kk...l.
.l...bb.bb...l.'''),
    3: (10, '''
.....HHH.......
....HHHHH......
....HHhhh..tO..
.....HHs.tTTo..
...VVVVV.gTT...
..VVVVVVVg.l...
..VVVVVv..ll...
..VVVVvv..l.l..
...KKKkk.l..l..
...KK.kk.l...l.
...KK.kkl....l.
...bb.bbl....l.'''),
    4: (10, '''
.....HHH.......
....HHHHH......
....hhhs..tTTTO
...VVV.snTTTTTo
..VVVVVVg.tl...
.VVVVVv...ll...
.VVVVv....l.l..
.KKKKk....l.l..
.KK.Kk...l..l..
.KK.kk...l...l.
KK..kk..l....l.
bbb.bbb.l....l.'''),
    5: (9, '''
....HHH........
...HHHHH.......
...hhhhh.......
...sssssTT.....
..VVVVVTOoT....
.VVVVVgTooT....
.VVVVVVgTT.....
.VVVVVv.lll....
..KKKkk.l.l....
..KK.kk.l.l....
..KK.kkl..l....
..bb.bbl..l....'''),
    6: (7, '''
......HHH......
.....HHHHH.....
.....hhhhh.....
.....sssss.....
...VVVTTTVvv...
..VVVTOooTVvv..
..VVVToooTvvv..
...VggTTTggv...
....vv.l.vv....
....KKlllkk....
....Kl.l.lk....
....Kl.l.lk....
...bl..l..lb...'''),
    'stand': (12, '''
.....HHH........
....HHHHH.......
....hhhhh.......
....sssss.......
....seses.......
....ssnss.......
.....smS........
..VVVVVVvv.TTT..
.VVVVVVVvvTOooT.
.VvVVVVVvvToooT.
.VvVVVVVv..TTT..
.gg.vvvvvgg.l...
....KKkkk..lll..
....KK.kk.l.l.l.
....KK.kk.l.l.l.
...bbb.bbbl.l..l'''),
    'shrug': (12, '''
.....HHH........
....HHHHH.......
....hhhhh.......
....sssss.......
....seses.......
gg..ssnss..gg...
.gg..smS..gg....
..VVVVVVVvvTTT..
...vVVVVvvTOooT.
....VVVVv.ToooT.
....VVVVv..TTT..
....vvvvv...l...
....KKkkk..lll..
....KK.kk.l.l.l.
....KK.kk.l.l.l.
...bbb.bbbl.l..l'''),
}


# ---- the plan of each version

# hor: the row of the horizon; owl: the row of the owl's feet, at: its left column; watch: the column of the tripod and the row of the watcher's boots; sky: (row, step) on nh_marshdawn
PLAN = {
    True: dict(hor=24, owl=42, at=41, watch=(18, 39), sky=[(0, 0.4), (8, 1.2), (15, 3.0), (20, 6.2), (24, 9.0)]),
    False: dict(hor=31, owl=49, at=41, watch=(18, 46), sky=[(0, 1.75), (14, 2.1), (24, 2.8), (28, 5.6), (31, 8.6)]),
}
GLOW = 10                                            # the column over which the sun comes up, out over the sea

# ---- the story, pose by pose: where the scope points and where the owl looks, in eighths of a turn from the left round by the sea
FIRST = 12                                           # the loop opens with the scope at the right and the owl's two eyes on us
#        s = 0                                         8                                       16                                      24
SCOPE = [0, 0, 0, 1, 1, 2, 2, 3,                       3, 4, 4, 4, 4, 5, 5, 6,                 6, 6, 'stand', 'stand', 'shrug', 'shrug', 'shrug', 6,  5, 4, 3, 2, 1, 0, 0, 0]
HEAD = [0, 0, 0, 0, 1, 1, 2, 2,                        3, 3, 4, 4, 5, 5, 5, 5,                 6, 6, 'shut', 'shut', 'shut', 'shut', 'shut', 'one', 6, 5, 4, 3, 2, 1, 0, 0]
for _t in (SCOPE, HEAD):
    assert len(_t) == BEATS, len(_t)


def sky(art):
    P = PLAN[art]
    s = sky_steps(P['sky'], YY)
    if art:                                                             # two long thin bars of cloud, lit from below
        for x0, x1, row, thick in ((-10, 33, 11.5, 1.7), (22, 60, 6.0, 1.4)):
            u = (XX - x0) / (x1 - x0)
            k = (YY - row - 0.6 * np.sin(XX / 7.0 + row)) / (thick * np.sqrt(np.clip(4 * u * (1 - u), 0.01, 1)) * (0.8 + 0.5 * vn(XX / 9.0, 0 * XX, 1.0, int(row))))
            s = np.where((u > 0) & (u < 1) & (np.abs(k) < 1), s + np.where(k > 0.1, 1.7, 0.6), s)
    return whole(s + (1.0 if art else 0.5) * np.exp(-((XX - GLOW) / 16.0) ** 2 - ((P['hor'] - YY) / 4.0) ** 2), 4)


# the creek from the far marsh to us: (rows under the horizon, left bank, right bank)
CREEK = [(2, 14, 20), (3, 14, 26), (4, 20, 35), (5, 31, 46), (6, 40, 56), (7, 47, 66), (9, 50, 68), (11, 44, 68), (13, 34, 64), (14.5, 21, 58), (16, 13, 50), (18, 9, 40), (21, 3, 31), (25, 0, 25), (29, -4, 25), (33, -8, 29), (40, -8, 36)]


def banks(d):
    r = [c[0] for c in CREEK]
    wob = 2.4 * (vn(d / 2.1, 0 * d, 1.0, 33) - 0.5) * np.clip((np.asarray(d) - 4) / 6, 0, 1)
    return np.interp(d, r, [c[1] for c in CREEK]) + wob, np.interp(d, r, [c[2] for c in CREEK]) - wob


def tuft(T, x, foot, wide, high, seed, tone):
    """One clump of salt hay: a few broad blades out of one root that bend over with the wind to the right, dark at the foot, lit along their backs."""
    rnd = np.random.RandomState(seed)
    n = max(3, int(wide * 0.95))
    for i in range(n):
        u = 2 * (i + 0.5 + rnd.uniform(-0.25, 0.25)) / n - 1
        long = high * (1 - 0.4 * u * u) * rnd.uniform(0.6, 1.2)
        m = int(long * 2) + 3
        lit = (0.5, -0.4, 0.1)[(i + seed) % 3] - 0.9 * u
        for k in range(m + 1):
            t = k / m
            px = x + u * wide * 0.30 + (u * 0.40 + 0.42) * wide * t ** 1.9
            py = foot - long * (t - 0.45 * t ** 3) / 0.68
            T.dot(int(np.floor(px)), int(np.floor(py)), 'nh_marshstraw', tone + min(3.0, 4.2 * t * t) - 1.9 + lit)


def marsh(T, art):
    """The flat marsh: straw laid over by the tides, with snow between; far off only level strokes of the two."""
    h = PLAN[art]['hor']
    d = YY - h
    on = d >= 1
    s = np.interp(d, [1, 10], [3.8, 2.6]) + 1.8 * (vn(XX / 11.0, d / 1.0, 1.0, 11) - 0.5)
    T.put(on, 'nh_marshstraw', whole(s, 2))
    size = np.interp(d, [0, 33], [5, 11])
    snow = on & (vn(XX / size, d / np.interp(d, [0, 10, 33], [1.0, 1.8, 3.4]), 1.0, 12) > np.interp(d, [0, 8, 12, 33], [0.66, 0.6, 0.38, 0.36]))
    T.put(snow, 'nh_snow', whole(np.interp(d, [0, 10, 33], [3.4, 3.4, 4.0]) + 1.0 * (vn(XX / 6.0, d / 2.0, 1.0, 13) - 0.5), 2))
    L, R = banks(d)
    water = (d >= 2) & (XX >= L) & (XX <= R)
    lip = np.interp(d, [2, 10, 33], [0, 1.0, 2.0])
    rim = (d >= 5) & (XX >= L - 1 - lip) & (XX <= R + 1 + lip) & ~water                   # snow lies along both banks
    T.put(rim, 'nh_snow', np.interp(d, [5, 33], [4.6, 4.8]))
    T.put(water, 'nh_creek', whole(np.interp(d, [2, 6, 12, 33], [6.8, 4.5, 3.0, 2.0]) + 1.1 * (vn(XX / 8.0, d, 1.0, 21) - 0.5) + 2.0 * np.exp(-((XX - GLOW) / 12.0) ** 2) * np.interp(d, [6, 33], [1, 0.7]), 2))
    return water


def ice(T, water, art):
    """Shelves of ice along both banks: a pale plate with a hard edge towards the water. The bank across the water shows its dark mud under the snow."""
    d = YY - PLAN[art]['hor']
    L, R = banks(d)
    v = vn(d / 3.3, 0 * XX, 1.0, 41)
    wide = np.interp(d, [6, 12, 33], [0.8, 3.0, 5.0]) * (0.35 + 1.2 * v)
    near = water & (d >= 7) & (XX > R - wide)
    under = water & (d >= 7) & (XX < (L + R) / 2)
    mud = under & (~shifted(water, 0, 1) | (~shifted(water, 1, 0) & (XX > 0)))
    shelf = under & ~mud & shifted(mud, 0, 1) & (vn(XX / 5.0, 0 * XX, 1.0, 43) > 0.42)
    plate = tidy(near) & water
    T.put(plate, 'nh_ice', whole(4.6 + 1.6 * (vn(XX / 6.0, d / 1.5, 1.0, 42) - 0.5), 2))
    T.put(plate & shifted(water & ~plate, 1, 0), 'nh_ice', 7.6)
    T.lift(water & ~plate & shifted(plate, 0, 1), -1.0)
    T.put(mud, 'nh_staddle', 1.6)
    T.put(shelf, 'nh_ice', 6.0)
    return plate | mud | shelf


def far(T, art):
    """The sea in the gap of the dunes, the dunes themselves and the woods on the upland at the right."""
    h = PLAN[art]['hor']
    T.put(box(0, h - 1, 63, h), 'nh_creek', whole(7.4 + 1.4 * np.exp(-((XX - GLOW) / 9.0) ** 2) - 1.2 * (YY == h), 2))
    top = curve([(24, h + 0.6), (28, h - 0.6), (33, h - 1.4), (38, h - 1.0), (42, h - 2.4), (47, h - 3.4), (53, h - 4.4), (58, h - 3.6), (63, h - 4.6)], XX) + 1.5 * (vn(XX / 2.3, 0 * XX, 1.0, 7) - 0.5)
    T.put((YY >= top) & (YY <= h) & (XX > 24), 'nh_hillside', whole(4.4 - 0.5 * (YY - top > 1.5) + 0.8 * (vn(XX / 1.7, YY, 1.0, 8) - 0.5) - 0.02 * (XX - 24), 2))
    T.put(box(0, h, 7, h), 'nh_hillside', 5.0)


def post(T, x0, x1, top, foot, seed):
    """An old hay staddle: grey grain that runs down it, one split, a worn head with snow on the side away from the wind."""
    on = box(x0, top, x1, foot)
    w = x1 - x0
    u = (XX - x0) / max(1, w)
    s = np.interp(u, [0, 0.15, 0.5, 1], [7.4, 6.0, 4.4, 2.4]) + 1.8 * (vn(XX * 1.0, YY / 7.0, 1.0, seed) - 0.5)
    T.put(on, 'nh_staddle', whole(s, 2))
    if w > 5:                                                           # two splits in the grain and a knot, on the big one only
        for x, a, b in ((x0 + 5, top + 1, top + 7), (x0 + 3, top + 9, top + 15)):
            if b > 60:
                continue
            T.put(box(x, a, x, b), 'nh_staddle', 1.6)
            T.put(box(x + 1, a + 1, x + 1, b - 1), 'nh_staddle', 6.0)


def cap(T, x0, x1, top, high):
    """A cushion of snow on a post's head, no wider than the post."""
    for x in range(x0, x1 + 1):
        u = (x - x0 + 0.5) / (x1 - x0 + 1)
        up = high - (1 if x1 - x0 > 1 and x == x1 else 0)
        for y in range(int(round(top - up)), top + 1):
            T.dot(x, y, 'nh_owl', 8.6 - 3.0 * u - 0.6 * (y == top))


def staddles(T, art):
    h = PLAN[art]['hor']
    for x0, x1, top, foot, high in ((3, 4, h + 5, h + 11, 2), (33, 34, h + 6, h + 13, 2), (59, 61, h + 8, h + 18, 3)):
        post(T, x0, x1, top, foot, x0)
        cap(T, x0, x1, top, high)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        h = P['hor']
        T = Tones()
        T.put(YY >= 0, 'nh_marshdawn', sky(art))
        far(T, art)
        water = marsh(T, art)
        near = ice(T, water, art)
        rnd = np.random.RandomState(5)
        spots = []
        for d in (9, 11, 13.4, 16.5, 20, 24.5, 30, 37):
            step = np.interp(d, [8, 40], [7, 19])
            x = rnd.uniform(-6, 4)
            while x < 68:
                spots.append((h + d + rnd.uniform(-0.7, 0.7), x))
                x += step * rnd.uniform(0.7, 1.5)
        F = Tones()
        for i, (y, x) in enumerate(sorted(spots)):
            d = y - h
            L, R = banks(np.array([[d]]))
            size = np.interp(d, [8, 40], [5.5, 13])
            if L[0, 0] - size * 0.9 < x < R[0, 0] + size * 0.45:
                continue
            tuft(T, x, y, size, np.interp(d, [8, 40], [2.4, 9.0]), 100 + i, np.interp(d, [8, 40], [3.7, 3.2]) + rnd.uniform(-0.4, 0.4))
        staddles(T, art)
        # the owl's own post, near us, with the tips of the nearest straw before its foot
        a = P['at']
        post(F, a + 2, a + 10, P['owl'] + 1, 63, 3)
        F.put(box(a + 2, P['owl'] + 1, a + 10, P['owl'] + 1), 'nh_staddle', 3.0)
        for i, (x, y, w, t) in enumerate(((33, 68, 11, 8), (44, 69, 12, 10), (51, 68, 12, 8), (59, 68, 12, 11))):
            tuft(F, x, y, w, t, 300 + i, 4.0)
        _STILL[art] = T, F, water & ~near
    return _STILL[art]


OWL = dict(W=('nh_owl', 9.6), w=('nh_owl', 7.2), s=('nh_owl', 5.8), S=('nh_owl', 5.2), d=('nh_owl', 4.4), b=('nh_owl', 3.0), B=('nh_owl', 4.2), Y=('nh_paint_yellow', 6.0), P=('nh_owl', 0.0), k=('nh_owl', 0.4), c=('nh_owl', 2.0), f=('nh_owl', 7.4))
MAN = dict(H=('nh_cloth_teal', 5.4), h=('nh_cloth_teal', 3.2), s=('nh_skin', 6.6), S=('nh_skin', 5.6), n=('nh_skin', 7.6), e=('nh_hair', 2.4), m=('nh_skin', 5.0), V=('nh_cloth_plum', 4.0), v=('nh_cloth_plum', 2.6), g=('nh_cloth_teal', 4.4),
           K=('nh_denim', 4.0), k=('nh_denim', 2.8), b=('nh_timber', 1.6), T=('nh_shutter_black', 2.0), t=('nh_shutter_black', 4.4), l=('nh_steel', 2.4), o=('nh_glass', 5.0), O=('nh_glass', 9.6))


def lines(text):
    return text.strip('\n').split('\n')


def owl(T, art, look):
    P = PLAN[art]
    down = 1 if look == 'shut' else 0
    body = lines(BODY)
    if down:
        body = body[:3] + body[4:]
    foot = P['owl'] + 3
    T.sprite(body, P['at'], foot, OWL)
    T.sprite(lines(HEADS[look]), P['at'] + 2, foot - 15 + down, OWL)


def watcher(T, art, pose):
    at, foot = PLAN[art]['watch']
    mid, text = WATCH[pose]
    T.sprite(lines(text), at - mid, foot, MAN)


# the rows under the horizon from which smoke rises, how high it goes, how wide its columns are (a divisor of 32), how far it leans a row, its strength
SMOKE = [(5, 4, 4, 0.5, 1), (8, 6, 4, 0.6, 1), (11, 7, 4, 0.7, 1), (15, 10, 4, 0.7, 1), (20, 12, 4, 0.7, 0.8), (27, 15, 8, 0.7, 0.55)]


def smoke(im, art, s, water):
    """Sea smoke: thin torn columns that grow only out of open water, widen and thin as they rise and drift one way; the strip repeats every 32 columns and moves one a pose."""
    h = PLAN[art]['hor']
    a = np.zeros((N, N))
    wet = water.astype(float)
    for k in (1, 2, 3, 4):
        wet = wet + shifted(water, k, 0) + shifted(water, -k, 0)
    wet = np.clip(wet / 9 * 1.6 - 0.6, 0, 1)
    for i, (foot, high, wide, lean, most) in enumerate(SMOKE):
        up = h + foot - YY
        x = XX - lean * up
        body = 0.6 * pvn((x - s) / wide, up / 9.0, 32 // wide, 50 + i) + 0.4 * pvn((x - s) / 2.0, up / 5.0, 16, 60 + i)
        root = np.clip(np.round(x), 0, N - 1).astype(int)
        on = (up >= 0) & (up < high)
        k = np.clip((body - 0.50 + 0.012 * up) / 0.16, 0, 1) * np.interp(up, [0, 2, high * 0.5, high], [0.25, 0.55, 0.42, 0.0])
        a = 1 - (1 - a) * (1 - np.where(on, most * k * wet[min(N - 1, h + foot)][root], 0.0))
    a = np.round(np.minimum(a, 0.62) * 10)[..., None] / 10
    im[:] = im * (1 - a) + colours('nh_steam', whole(np.interp(np.abs(XX - GLOW), [6, 26], [8.6, 5.6]), 2)) * a


def scene(p, art):
    s = (p + FIRST) % BEATS
    T, F, water = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    smoke(im, art, s, water)
    M = Tones()
    watcher(M, art, SCOPE[s])
    M.lay(im)
    F.lay(im)
    B = Tones()
    owl(B, art, HEAD[s])
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'owl')


if __name__ == '__main__':
    skies = {'marsh dawn': [(y, pk.shade('nh_marshdawn', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
