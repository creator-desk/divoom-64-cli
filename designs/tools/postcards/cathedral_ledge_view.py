"""cathedral-ledge-view: a raven hangs on the wind over a snowy valley, drops a pine cone on purpose, dives to catch it, and then lays it in front of a climber: your turn; New Hampshire, held for 25 December 2028, on a 64x64 LED panel.

The picture. We stand on the rounded top of a granite cliff, late on a clear winter morning. The pale edge of the rock runs along the bottom, with snow in its hollows and a stunted pine at the right; a climber in a magenta helmet and a yellow jacket has just come over it, on a green rope, elbows on the rock. The cliff goes on at the left as a wall of
pinkish granite that drops straight to the trees at its foot. Then there is only blue air, and far below a white valley: a river in long bends, a small town of coloured roofs along one lane with three threads of chimney smoke, wooded hills, and white peaks behind.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The raven hangs still with a pine cone in its bill (30-2). It opens the bill, bends its head and watches the cone get small (3-6), folds its wings and drops after it (7-10) and catches it far down over the fields (11). It comes back up in a wide turn, growing (12-18), lands beside the climber, lays the
cone down in front of them, steps back twice and waits with its head on one side (19-25). The climber looks up, puts out one finger and pushes the cone over the edge (26-27), and the raven is off after it.

How the loop closes. The raven goes over the rim head first where the cone fell (28-29), so for one pose only its tail is seen. It comes up again beyond the edge with the cone in its bill, rises on the wind (30-31) and hangs where the loop began. The cone is never out of the story, and the climber's look and hand end as they began. The smoke waves once a loop.

The face. The valley's far edge lies eight rows lower and the peaks are flatter, so that the raven hangs below row 28; raven, climber, pine and rock are the same. The clock and date stand on still blue sky with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (a New Hampshire climbing site, the New Hampshire State Parks blog, an encyclopedia, the Cornell Lab's and Audubon's pages on the common raven as quoted in a search, the Canadian Forest Service on white pine). The cliff is a granite wall about 500 feet, 150 m, high; it faces east over the Saco's valley and North Conway, and climbers come up over its
edge beside the lookout. Its Conway granite is pinkish. A raven is 54 to 71 cm long and 116 to 153 cm across the wings, with a wedge-shaped tail; young ones let go of sticks in the air and dive to catch them. A white pine's cone is 8 to 20 cm long.

Sizes. The raven is 22 px from bill to tail in the air and 25 px on the rock, about 38 px to the metre; the climber's head is 10 px from helmet to chin, 37 px to the metre. The cone is 4 px, 10 cm. The houses are 3 to 6 px wide.

Where it departs from them. At that scale a house in the town would be under half a pixel wide: the town is a toy, some fifteen times too large, and stands nearer to the cliff's foot than the real one. The highest white peaks lie more to the north than the town does; here they stand behind it. The fence at the lookout is left out, and the only person at the edge is on a rope.
Whether a raven would ask a person to play like this is a story, not a record.

Set here for the series: the ramps nh_wideblue, nh_farpeak, nh_valleysnow, nh_valleywood, nh_pinkgranite, nh_raven, nh_cone and nh_helmet; `cover`, `raven` and `perched` (a jointed raven at any size), `cone_at`, `peaks`, `river`, `floor`, `town`, `smoke`, `buttress`, `brow`, `pine`, and the climber's `HEADS`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cathedral-ledge-view'
FRAMES, SPEED = 48, 200
META = {"title": "Cathedral Ledge", "category": "nature",
        "description": "High above a small snowy town in New Hampshire, a raven rides the wind along Cathedral Ledge. It lets a pine cone fall, dives to catch it, and then brings it to a climber: your turn. "
                       "#newhampshire #raven #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nh_wideblue': pk.make_ramp(['#0C2A6A', '#164A92', '#2468AE', '#4E98C8', '#92C8DC', '#D4ECEC']),
    'nh_farpeak': pk.make_ramp(['#3C5C96', '#6286B8', '#94B2D4', '#C4D4E4', '#EEECE8', '#FFF8E8']),
    'nh_valleysnow': pk.make_ramp(['#38588C', '#5A7EAE', '#82A4C8', '#AAC4D8', '#D4DEDE', '#F6EED8']),
    'nh_valleywood': pk.make_ramp(['#142A50', '#1E3E62', '#305674', '#4E7690', '#7C9EB4', '#B8CEDA']),
    'nh_pinkgranite': pk.make_ramp(['#2C2A4C', '#54506E', '#82768A', '#B09C9E', '#D6C4B8', '#F6EADA']),
    'nh_raven': pk.make_ramp(['#080A1E', '#12183A', '#22305C', '#405C96', '#7E9CC8', '#C8D8EA']),
    'nh_cone': pk.make_ramp(['#2E1420', '#5E2C24', '#94501E', '#CC7E34', '#EEB66C', '#FFE6B4']),
    'nh_helmet': pk.make_ramp(['#3A0A3C', '#7A1458', '#B82470', '#E0508E', '#F696B4', '#FFDCE2']),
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
FINE = ('nh_wideblue', 'nh_farpeak', 'nh_valleysnow', 'nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke',
        'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk', 'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater',
        'nh_snow', 'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')   # quarter steps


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


# ---- the raven: outlines in pixels of its hanging size, from the middle of its body, x forward (right) and y up; drawn at any scale

def cover(pts, x0, y0, scale, flip=False, tilt=0.0, sub=5):
    """The share of each pixel inside an outline placed at (x0, y0); `tilt` in degrees lifts the head."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    P = [((-1 if flip else 1) * (x * c - y * s) * scale + x0, -(x * s + y * c) * scale + y0) for x, y in pts]
    o = (np.arange(sub) + 0.5) / sub
    X = (np.arange(N)[:, None] + o).ravel()
    gx, gy = np.meshgrid(X, X)
    on = np.zeros(gx.shape, bool)
    j = len(P) - 1
    for i, (xi, yi) in enumerate(P):
        xj, yj = P[j]
        if yi != yj:
            on ^= ((yi > gy) != (yj > gy)) & (gx < (xj - xi) * (gy - yi) / (yj - yi) + xi)
        j = i
    return on.reshape(N, sub, N, sub).mean((1, 3))


BODY = [(-6.0, 0.4), (-2, 1.8), (2.5, 2.2), (5.0, 1.8), (5.2, -1.6), (2, -3.0), (-2, -2.8), (-6.0, -1.6)]
BACK = [(-6.0, 0.8), (-2, 2.2), (2.5, 2.6), (4.5, 2.2), (4.5, 1.2), (-2, 0.9), (-6.0, -0.2)]
HEAD = [(3.6, 2.0), (5.4, 3.7), (7.8, 3.7), (9.0, 2.2), (8.4, -0.2), (6.6, -1.4), (6.0, -2.8), (3.6, -2.4)]
CROWN = [(4.6, 3.0), (5.6, 3.8), (7.8, 3.8), (8.6, 2.8), (6.0, 2.8)]
BILL = [(8.2, 2.9), (10.6, 2.6), (12.6, 1.2), (12.8, -0.6), (11.4, -0.2), (8.2, -0.5)]
TAIL = [(-5, 0.6), (-9.5, 0.4), (-13.4, -1.8), (-11.0, -4.0), (-5, -1.8)]
# wings, near and far, by pose: outline, then the lit strip along the front edge
WINGS = {
    'hang': ([(3.6, 0.6), (3.0, 4.6), (0.4, 8.0), (-3.6, 10.4), (-9.6, 13.0), (-8.4, 11.2), (-12.2, 11.4), (-10.2, 9.6), (-13.4, 8.8), (-10.6, 7.6), (-12.6, 6.0), (-8.4, 5.6), (-6.0, 3.6), (-5.0, 0.4)],
             [(3.6, 0.6), (3.0, 4.6), (0.4, 8.0), (-3.6, 10.4), (-7.4, 11.6), (-4.0, 8.8), (-1.0, 6.2), (1.0, 3.6), (1.6, 0.8)],
             [(2.4, 2.0), (4.4, 7.4), (7.6, 10.2), (11.6, 12.4), (11.0, 10.4), (13.2, 9.8), (11.0, 8.2), (11.8, 6.6), (8.4, 6.0), (5.6, 2.6)]),
    # half shut: the wrists come in, the hands trail back
    'trim': ([(4.0, 0.4), (4.6, 3.6), (2.0, 6.0), (-3.0, 7.4), (-10.0, 8.6), (-8.8, 7.0), (-12.6, 6.6), (-10.0, 5.2), (-12.0, 3.8), (-7.6, 3.4), (-5.0, 0.2)],
             [(4.0, 0.4), (4.6, 3.6), (2.0, 6.0), (-3.0, 7.4), (-7.6, 8.0), (-4.0, 6.0), (0.0, 4.4), (2.2, 2.6), (2.2, 0.6)],
             [(2.8, 2.0), (5.4, 6.0), (8.4, 8.2), (11.0, 8.4), (10.2, 6.6), (11.4, 5.4), (8.0, 4.4), (5.6, 2.4)]),
    # the downstroke
    'down': ([(3.8, 1.4), (4.6, -1.0), (2.4, -4.6), (-1.4, -7.6), (-6.6, -9.4), (-5.8, -7.6), (-9.0, -7.6), (-7.0, -5.8), (-9.4, -4.8), (-6.4, -3.4), (-4.8, 0.8)],
             [(3.8, 1.4), (4.6, -1.0), (2.4, -4.6), (0.0, -6.6), (-0.6, -4.6), (1.0, -2.0), (1.4, 1.2)],
             [(2.6, 1.6), (6.2, -0.4), (8.4, -3.4), (8.2, -6.6), (6.4, -5.4), (4.0, -2.0)]),
    # shut: a stone with a tail
    'shut': ([(4.4, 1.2), (3.0, 3.2), (-1.0, 3.2), (-6.4, 1.8), (-12.0, -0.6), (-9.0, -1.4), (-3.0, -1.6), (2.4, -1.4)],
             [(4.4, 1.2), (3.0, 3.2), (-1.0, 3.2), (-6.4, 1.8), (-7.0, 0.8), (-1.0, 1.8), (3.0, 1.0)],
             [(0, 0), (0.1, 0), (0, 0.1)]),
}


def cone_at(T, x, y, size=3, flip=False):
    """The cone, `size` 3 in the bill or on the rock, 2 on its way down, 1 far below."""
    x, y = int(round(x)), int(round(y))
    rows = {3: ('.oOl', 'uuo.'), 2: ('Ol', 'uo'), 1: ('O',)}[size]
    T.sprite(rows, x, y, dict(u=('nh_cone', 2.6), o=('nh_cone', 4.6), O=('nh_cone', 6.2), l=('nh_cone', 7.8)), flip)


def place(x, y, scale, flip, tilt, px, py):
    """Where a point of the raven's outlines falls on the panel."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    return (-1 if flip else 1) * (px * c - py * s) * scale + x, -(px * s + py * c) * scale + y


def raven(T, x, y, wings='hang', scale=1.0, flip=False, tilt=0.0, nod=0.0, cone=0):
    """The raven in the air. `nod` turns the head down on its own, in degrees."""
    def ink(pts, step, share=0.5):
        T.put(cover(pts, x, y, scale, flip, tilt) >= share, 'nh_raven', step)

    def head(pts):
        c, s = np.cos(np.radians(nod)), -np.sin(np.radians(nod))
        return [(4.0 + (a - 4.0) * c - (b - 0.4) * s, 0.4 + (a - 4.0) * s + (b - 0.4) * c) for a, b in pts]
    near, edge, far = WINGS[wings]
    ink(far, 4.6)
    ink(TAIL, 1.6)
    ink(BODY, 1.6)
    ink(head(HEAD), 1.6)
    ink(head(CROWN), 4.0)
    ink(head(BILL), 0.8)
    ink(near, 2.4)
    ink(edge, 4.4)
    if scale > 0.8:
        ex, ey = place(x, y, scale, flip, tilt, *head([(7.2, 2.0)])[0])
        T.dot(np.floor(ex), np.floor(ey), 'nh_raven', 8.6)
    if cone:
        bx, by = place(x, y, scale, flip, tilt, *head([(10.8, -0.6)])[0])
        cone_at(T, np.floor(bx) - (cone > 1) * (1 if flip else 0), np.floor(by) + (cone > 1), cone, flip)


# on the rock: from the middle of its feet
STAND = [(-6.8, 2.4), (-4.6, 6.6), (-1.4, 9.0), (2.4, 9.8), (4.4, 8.0), (4.0, 5.2), (2.0, 3.2), (-2.0, 2.4)]
FOLDED = [(-12.0, 1.0), (-8.6, 4.2), (-4.8, 7.6), (-0.6, 8.8), (0.8, 7.0), (-1.6, 4.6), (-6.0, 2.6), (-10.0, 0.4)]
SHEEN = [(-6.4, 6.0), (-3.4, 8.6), (0.0, 8.8), (0.6, 7.8), (-3.0, 7.0), (-6.0, 5.0)]


def perched(T, x, y, tilt=0.0, neck=(3.4, 9.4), lean=0.0, cone=0, wings=None, step=0):
    """The raven on the rock, looking right: `neck` is where the head's root sits, `tilt` turns the head, `lean` the body, `wings` opens them."""
    def ink(pts, step, share=0.5, by=None, at=(0, 0)):
        T.put(cover([(a + at[0], b + at[1]) for a, b in pts], x, y, 1.0, False, 0) >= share, 'nh_raven', step)

    def turn(pts, deg, px, py):
        c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
        return [((a - px) * c - (b - py) * s + px, (a - px) * s + (b - py) * c + py) for a, b in pts]

    def head(pts):
        return [(a - 4.0 + neck[0], b + neck[1]) for a, b in turn(pts, tilt, 4.0, 0)]
    if wings:
        ink([(a * 0.8, b * 0.8 + 5.0) for a, b in WINGS[wings][2]], 4.6)
    for a, h in ((-1.4 - step, 3.4), (1.6 + step, 3.6)):
        ink([(a, 0), (a + 1.0, 0), (a + 1.0, h), (a, h)], 0.6, 0.4)
    ink(turn(STAND, lean, 0, 3), 1.6)
    ink(turn([(1.0, 9.6), (neck[0] + 1.0, neck[1] + 2.0), (neck[0] + 2.0, neck[1] - 2.0), (4.0, 5.4)], 0, 0, 0), 1.6)
    ink(head(HEAD), 1.6)
    ink(head(CROWN), 4.0)
    ink(head(BILL), 0.8)
    if wings:
        ink([(a * 0.8 - 1, b * 0.8 + 5.0) for a, b in WINGS[wings][0]], 2.4)
        ink([(a * 0.8 - 1, b * 0.8 + 5.0) for a, b in WINGS[wings][1]], 4.4)
        ink([(-3.0, 3.6), (-7.0, 3.4), (-10.6, 0.8), (-8.4, -0.6), (-3.0, 1.6)], 1.6)
    else:
        ink(turn(FOLDED, lean, 0, 3), 2.4)
        ink(turn(SHEEN, lean, 0, 3), 4.4)
    ex, ey = head([(7.2, 2.0)])[0]
    T.dot(np.floor(x + ex), np.floor(y - ey), 'nh_raven', 8.6)
    if cone:
        bx, by = head([(10.8, -0.6)])[0]
        cone_at(T, np.floor(x + bx), np.floor(y - by) + 1, cone)


# ---- the climber, who has just come over the rim, drawn looking left, along the edge
# Letters: H h d helmet in light, mid and shade; v its vents; s skin, t the nose, e eye, m mouth, c cheek's shade; k strap; b hair; J j n jacket in light, mid and shade; G g glove
HEADS = {
    'side': '''
..HHHHHH..
.HHvHvHhh.
HHhvhvhhhd
hhhhhhhhhd
.sssssdbb.
.sesssdcb.
tsssssdcb.
.sssssdc..
.mmsssd...
..ssdd....''',
    'smile': '''
..HHHHHH..
.HHvHvHhh.
HHhvhvhhhd
hhhhhhhhhd
.sssssdbb.
.sesssdcb.
tsssssdcb.
.ssssMdc..
.mmmssd...
..ssdd....''',
    'down': '''
..........
..HHHHHH..
.HHvHvHhh.
HHhvhvhhhd
hhhhhhhhhd
.sssssdbb.
.sesssdcb.
tsssssdc..
.mmsssd...
..ssdd....''',
    'front': '''
..HHHHHH..
.HhvhhvhH.
HHhvhhvhhd
hhhhhhhhhd
.dssssssd.
.dsessesd.
.dsstsssd.
.dssssssd.
..dMmmMd..
...ssss...''',
}


# ---- the plan of each version

# sky: (row, step) stops; far: the row on which the valley's floor meets the hills; rise: how high the peaks stand against the art's; brow: the cliff's edge near us, (column, row); town: the middle of the town, on the panel
PLAN = {
    True: dict(sky=[(0, 1.6), (12, 4.0), (22, 6.8), (30, 8.0)], far=30, rise=1.0, near=57),
    False: dict(sky=[(0, 1.4), (12, 2.3), (23, 3.1), (26, 4.4), (32, 6.6)], far=38, rise=0.72, near=57),
}
FLOOR = 60.0                     # the row to which the valley's drawing is reckoned, behind the near rock


def valley_v(art):
    """How near a row of the valley's floor lies: 0 at its far edge, 1 at the foot of the cliff."""
    far = PLAN[art]['far']
    return (YY + 0.5 - far) / (FLOOR - far)


def row_of(v, art):
    far = PLAN[art]['far']
    return far + v * (FLOOR - far)


# the white peaks, far to near: top column and height above the valley's edge, the fall of the left and right flank (rows a column), step
PEAKS = [(50.5, 14.0, 0.62, 0.36, 0.0), (17.0, 11.5, 0.42, 0.50, 0.0), (62.0, 10.0, 0.5, 0.40, -0.3), (34.0, 8.6, 0.46, 0.34, -0.2), (4.0, 9.5, 0.5, 0.40, -0.2)]


def peaks(T, art):
    """A range of broad white mountains: each has its own ridge, the sun on its right, blue on its left with ribs of rock, and wooded hills before them."""
    P = PLAN[art]
    base, k = P['far'], P['rise']
    for i, (px, high, left, right, lift) in enumerate(PEAKS):
        dx = XX + 0.5 - px
        rough = 2.4 * (vn(XX / 2.3, 0 * XX, 1.0, 20 + i) - 0.5) * np.clip(np.abs(dx) / 4.0, 0, 1)
        run = np.where(dx < 0, -dx * left, dx * right)
        top = base - k * (high - run * (1.0 - 0.012 * np.abs(dx)) + rough) - 1.5
        on = (YY + 0.5 >= top) & (YY < base + 1)
        d = (YY + 0.5 - top) / k
        spine = px - 0.5 + 0.75 * d + 3.0 * (vn(d / 2.2, 0 * XX, 1.0, 40 + i) - 0.5) * np.clip(d / 2, 0, 1)      # the ridge wanders down from its own summit
        rib = vn((XX - 0.9 * d) / 1.9, d / 5.0, 1.0, 60 + i)
        lit = XX + 0.5 > spine
        s = np.where(lit, 9.0 - 3.6 * (rib > 0.62), 3.6 - 1.7 * (rib > 0.58) + 0.9 * (rib < 0.25)) + lift - 0.04 * d
        T.put(on, 'nh_farpeak', whole(s, 2))
    # wooded hills in front, the nearer the darker, each with its own round tops
    for high, tone, tops in ((5.4, 6.2, ((13, 1.0, 17), (36, 0.8, 13), (57, 1.0, 15))), (3.2, 5.0, ((2, 1.0, 15), (27, 0.9, 12), (46, 0.7, 11), (66, 1.1, 14)))):
        t = np.full((N, N), 0.4)
        for x, h, w in tops:
            t = np.maximum(t, h * np.clip(1 - ((XX + 0.5 - x) / w) ** 2, 0, 1))
        top = base - k * high * t - 0.4 + 0.8 * (vn(XX / 1.8, 0 * XX, 1.0, int(high * 9)) - 0.5)
        on = (YY + 0.5 >= top) & (YY < base + 1)
        side = np.gradient(t, axis=1)                                                         # their right flanks see the sun
        T.put(on, 'nh_valleywood', whole(tone - 12.0 * side + 0.8 * (vn((XX - YY) / 1.9, YY / 1.9, 1.0, 90) - 0.5), 2))

# the river's bends: how near, column, half its width in columns
RIVER = [(0.02, 44, 0.8), (0.05, 50, 0.9), (0.08, 55, 1.0), (0.115, 57, 1.1), (0.15, 54, 1.2), (0.19, 48, 1.6), (0.225, 43.5, 2.0), (0.265, 42, 2.3), (0.31, 43.5, 2.1), (0.36, 47.5, 1.9), (0.42, 52, 2.0), (0.50, 54, 2.2),
         (0.58, 52, 2.3), (0.65, 46, 2.5), (0.70, 39, 2.6), (0.725, 33, 2.8), (0.76, 27, 3.0), (0.82, 22, 3.2), (0.90, 21, 3.5), (1.0, 25, 4.0)]


def river(T, art):
    """A dark river in long bends over the white floor, thin far off and broad near the cliff."""
    P = np.array(RIVER)
    t = np.linspace(0, 1, 900)
    k = np.linspace(0, 1, len(P))
    # a smooth line through the points
    def through(c):
        i = np.clip((t * (len(P) - 1)).astype(int), 0, len(P) - 2)
        u = t * (len(P) - 1) - i
        g = np.gradient(c)
        h00, h10, h01, h11 = 2 * u**3 - 3 * u**2 + 1, u**3 - 2 * u**2 + u, -2 * u**3 + 3 * u**2, u**3 - u**2
        return h00 * c[i] + h10 * g[i] + h01 * c[i + 1] + h11 * g[i + 1]
    v, x, w = through(P[:, 0]), through(P[:, 1]), np.interp(t, k, P[:, 2])
    y = row_of(v, art)
    flat = 0.42 if art else 0.34
    on, bank = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for a, b, c in zip(x, y, w):
        d = np.hypot((XX + 0.5 - a) / c, (YY + 0.5 - b) / np.maximum(0.5, c * flat))
        on |= d < 1
        bank |= np.hypot((XX + 0.5 - a) / (c + 0.9), (YY + 0.8 - b) / np.maximum(0.9, c * flat + 0.7)) < 1
    floor = T.isa('nh_valleysnow')
    T.put(bank & floor & (valley_v(art) > 0.17), 'nh_valleysnow', 7.0)
    T.put(on & floor, 'nh_river', whole(4.0 + 1.6 * (vn(XX / 5.0, YY / 0.9, 1.0, 9) - 0.5), 2))


# the woods: how near, column, half width, half height in rows of the art
WOODS = [(0.03, 12, 6, 0.9), (0.08, 20, 5, 0.9), (0.03, 33, 5, 0.8), (0.12, 38, 4, 1.0), (0.06, 63, 6, 1.0), (0.21, 15, 5, 1.0), (0.31, 61, 6, 1.6),
         (0.70, 14, 9, 2.6), (0.62, 26, 4, 1.0), (0.94, 36, 12, 3.4), (0.80, 60, 12, 3.0)]


def floor(T, art):
    """The valley's floor: snowy fields with thin hedges between them, dark woods, all through blue air."""
    v = valley_v(art)
    on = v >= 0
    s = 5.0 - 0.8 * v + 0.9 * (vn(XX / 15.0, v * 5.0, 1.0, 3) - 0.5)
    sun = np.exp(-((XX - 34) / 19.0) ** 2 - ((v - 0.36) / 0.20) ** 2)                      # one broad patch of sun, on the town
    T.put(on, 'nh_valleysnow', whole(s + 2.4 * sun, 2))
    river(T, art)
    k = 1.0 if art else 0.78
    for i, (at, x, a, b) in enumerate(WOODS):
        y = row_of(at, art)
        edge = 1 + 0.9 * (vn(XX / 2.3, YY / 1.7, 1.0, 100 + i) - 0.5) + 0.7 * (vn(XX / 6.0, YY / 4.0, 1.0, 130 + i) - 0.5)
        m = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / (b * k)) < edge
        m &= on
        T.put(shifted(m, -1, 1) & T.isa('nh_valleysnow'), 'nh_valleysnow', 2.8 + 0.6 * (1 - at))         # their shade falls to the left
        tone = 4.2 - 2.0 * at
        T.put(m, 'nh_valleywood', whole(tone + 1.6 * (vn(XX / 1.7, YY / 1.3, 1.0, 160 + i) - 0.5), 2))
        T.put(m & ~shifted(m, 0, 1), 'nh_valleywood', whole(tone + 2.0, 2))


# the town: how near, column, width, rows of roof and of wall, roof ramp and step, wall ramp and step, chimney
HOUSES = [
    (0.215, 31, 3, 1, 1, ('nh_slateroof', 4.6), ('nh_paint_cream', 5.4), False),
    (0.255, 25, 4, 1, 1, ('nh_paint_red', 4.6), ('nh_paint_cream', 5.4), True),
    (0.290, 18, 3, 1, 1, ('nh_cloth_rust', 4.8), ('nh_paint_cream', 5.0), False),
    (0.315, 32, 4, 2, 1, ('nh_cloth_rust', 4.8), ('nh_paint_cream', 5.6), True),
    (0.355, 15, 4, 2, 1, ('nh_slateroof', 4.4), ('nh_paint_yellow', 5.6), True),
    (0.405, 25, 5, 2, 2, ('nh_slateroof', 4.4), ('nh_brick', 5.0), False),
    (0.500, 33, 5, 2, 2, ('nh_cloth_rust', 4.6), ('nh_paint_cream', 6.0), False),
    (0.535, 20, 6, 2, 2, ('nh_paint_red', 4.4), ('nh_paint_cream', 6.0), False),
    (0.640, 28, 5, 2, 2, ('nh_slateroof', 4.4), ('nh_paint_blue', 5.4), False),
]


def town(T, art):
    """Toy roofs along one ploughed road."""
    road = [(0.17, 35.5), (0.24, 30.0), (0.32, 24.0), (0.40, 20.5), (0.50, 17.5), (0.60, 15.0), (0.66, 11.0)]
    for t in np.linspace(0, 1, 300):
        i = t * (len(road) - 1)
        v = np.interp(i, range(len(road)), [a for a, _ in road])
        x = np.interp(i, range(len(road)), [b for _, b in road])
        y = row_of(v, art)
        for q in range(1 + (v > 0.45)):
            T.dot(np.floor(x + q), np.floor(y), 'nh_asphalt', 5.8)
    for v, x, w, r, h, roof, wall, _ in HOUSES:
        y = int(round(row_of(v, art)))
        T.put(box(x - 1, y - h + 1, x - 1, y), 'nh_valleysnow', 3.0)
        T.put(box(x, y - h + 1, x + w - 1, y), wall[0], wall[1])
        T.put(box(x, y - h + 1, x, y), wall[0], wall[1] - 2.0)
        if h > 1:
            T.dot(x + w - 2, y, 'nh_slateroof', 2.0)
        for q in range(r):
            T.put(box(x + (q == r - 1 and r > 1), y - h - q, x + w - 1 - (0 if q < r - 1 or r == 1 else 1), y - h - q), roof[0], roof[1] + 0.8 * q)
        T.put(box(x + (r > 1), y - h - r + 1, x + w // 2, y - h - r + 1), 'nh_snow', 5.6)                 # snow left on the roof's top


def smoke(im, art, p):
    """Threads of chimney smoke: thin at the foot, wider and paler above, leaning with the wind; they wave by whole repeats."""
    for i, (v, x, w, r, h, _, _, lit) in enumerate(HOUSES):
        if not lit:
            continue
        x0, y0 = x + w - 1, int(round(row_of(v, art))) - h - r
        n = (11, 9, 10)[i % 3] if art else (8, 6, 8)[i % 3]
        for j in range(n):
            u = j / n
            x1 = x0 + (0.35, 0.6, 0.45)[i % 3] * j + (0.4 + (1.1, 0.3, 0.7)[i % 3] * u) * (np.sin(2 * np.pi * (j / (8.0 + 2 * (i % 4)) - p / 32.0 + i * 0.37)) - np.sin(2 * np.pi * (i * 0.37 - p / 32.0)))
            wide = 1.0 + 1.6 * u
            c = np.clip(np.minimum(XX + 1, x1 + wide) - np.maximum(XX, x1), 0, 1) * (np.round(YY) == y0 - j)
            a = (0.72 - 0.45 * u) * c
            im = im * (1 - a[..., None]) + colours('nh_steam', np.full((N, N), 7.4)) * a[..., None]
    return im


def buttress(T, art):
    """The cliff goes on at the left: a wall of pinkish granite that drops straight to the trees at its foot."""
    top, foot = (24, 51) if art else (32, 52)
    right = np.interp(YY, [top, top + 2, top + 9, top + 10, foot - 6, foot], [4.5, 8.0, 9.5, 11.0, 11.5, 13.0]) + 0.9 * (vn(YY / 2.2, 0 * XX, 1.0, 6) - 0.5)
    crown = np.interp(XX, [0, 3, 6, 9], [top - 2, top - 1, top, top + 2.0])
    on = (XX + 0.5 < right) & (YY >= crown) & (YY <= foot)
    crack = vn((XX + 0.12 * YY) / 1.5, YY / 11.0, 1.0, 31) - 0.5
    s = 4.6 + 2.6 * crack + 0.16 * (XX - 5) - 0.9 * ease((YY - top) / (foot - top))
    T.put(on, 'nh_pinkgranite', whole(s, 2))
    T.put(on & ((XX + 1.5 >= right)), 'nh_pinkgranite', 7.2)                              # the edge that sees the sun
    T.put(on & (YY < crown + 1.6), 'nh_farpeak', 8.0)
    for x0, x1, y in ((2, 5, top + 8), (6, 9, top + 13), (0, 2, top + 17), (4, 6, top + 21 if art else top + 18)):
        T.put(on & (box(x0, y, x1 - 1, y) | box(x1, y + 1, x1 + 1, y + 1)), 'nh_farpeak', 7.0)
    # trees at the foot, a few pixels each
    trees = (XX < 17) & (YY >= foot - 1.5 - 2.4 * vn(XX / 1.3, 0 * XX, 1.0, 33) + 0.35 * np.clip(XX - 11, 0, 9)) & (YY <= foot + 11 - 0.45 * XX)
    T.put(trees, 'nh_valleywood', whole(2.2 + 1.8 * (vn(XX / 1.4, YY / 1.4, 1.0, 34) - 0.5), 2))


BROW = [(0, 62.5), (6, 60.0), (13, 57.6), (22, 56.0), (32, 55.3), (44, 55.4), (54, 54.2), (64, 52.8)]


def brow(T, art):
    """The rounded edge of our own cliff: pale granite, snow in its hollows, nothing beyond it but air."""
    top = np.interp(XX + 0.5, [a for a, _ in BROW], [b for _, b in BROW])
    on = YY + 0.5 >= top
    d = YY + 0.5 - top
    s = 7.6 - 0.34 * d + 1.0 * (vn((XX + YY) / 6.0, YY / 3.0, 1.0, 51) - 0.5)
    T.put(on, 'nh_pinkgranite', whole(s, 2))
    T.put(on & (d < 1), 'nh_pinkgranite', 9.4)
    T.put(on & (np.abs(YY - 61.5 + 0.10 * XX - 1.2 * np.sin(XX / 6.0)) < 0.5) & (XX > 12) & (XX < 40), 'nh_pinkgranite', 4.0)       # a crack
    for x, y, a, b in ((8, 64.5, 9, 3.0), (30, 65.0, 13, 3.2), (60, 63.0, 12, 5.0)):                            # snow
        r = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / b) + 0.24 * (vn(XX / 4.0, 0 * XX, 1.0, int(x)) - 0.5)
        T.put(on & (r < 1), 'nh_snow', whole(5.2 - 1.5 * np.clip((YY - y + b) / b, 0, 1), 2))
        T.put(on & (r < 1) & ~shifted(r < 1, 0, 1), 'nh_snow', 7.4)


# the stunted pine at the right: trunk points, then its flat pads of needles: middle, half width, half height
def pine(T, art):
    for (x0, y0), (x1, y1), w in (((59.6, 56), (60.4, 51), 1.1), ((60.4, 51), (62.4, 47), 1.0), ((62.4, 47), (61.0, 42), 0.8), ((61.0, 42), (59.4, 38), 0.6), ((62.0, 47), (57.6, 44.6), 0.5)):
        for t in np.linspace(0, 1, 30):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            T.put((np.abs(XX + 0.5 - x) < w) & (np.abs(YY + 0.5 - y) < 0.6), 'nh_bark', np.where(XX + 0.5 > x, 5.0, 3.0))
    for i, (x, y, a, b) in enumerate(((57.6, 43.4, 3.4, 1.7), (63.0, 43.0, 3.0, 2.0), (58.8, 39.0, 4.0, 1.9), (62.8, 37.4, 2.6, 1.8), (59.6, 35.2, 2.4, 1.5))):
        r = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / b) + 0.5 * (vn(XX / 1.4, YY / 1.2, 1.0, 200 + i) - 0.5)
        m = r < 1
        T.put(m, 'nh_hemlock', whole(3.4 - 0.7 * (YY - y), 2))
        T.put(m & ~shifted(m, 0, 1) & (np.abs(XX + 0.5 - x) < a * 0.75), 'nh_snow', 5.6)


# ---- the actors

INK = dict(H=('nh_helmet', 7.0), h=('nh_helmet', 5.2), d=('nh_helmet', 3.0), v=('nh_helmet', 1.8), s=('nh_skin', 4.8), t=('nh_skin', 5.6), e=('nh_hair', 0.0), m=('nh_skin', 3.0), M=('nh_skin', 4.0), c=('nh_skin', 3.8), k=('nh_shutter_black', 2.4),
           b=('nh_hair', 1.0), J=('nh_paint_yellow', 6.2), j=('nh_paint_yellow', 4.8), n=('nh_paint_yellow', 3.2), G=('nh_cloth_teal', 5.0), g=('nh_cloth_teal', 3.4), r=('nh_paint_green', 6.2), a=('nh_paint_green', 4.0))
CLIMBER = (46, 54)               # the head's left column, the row of the shoulders


# the middle of the near hand, pose by pose, from CLIMBER: at rest on the rock, and out to the cone
HAND = {26: (-2.6, 3), 27: (-4.6, 3), 28: (-4.6, 3), 29: (-1.6, 3.5)}
REST = (0.4, 3.5)
LEAN = {27: 1, 28: 1}            # columns the head and chest lean after it
BONE = 6.0                       # half the near arm, shoulder to elbow and elbow to the middle of the hand, the same in every pose


def climber(T, look, lean):
    """Behind the rim up to the chest, leaning out over the rock by `lean` columns."""
    x, y = CLIMBER[0] - lean, CLIMBER[1]
    T.put(poly([(x + 0.5, y + 3), (x + 1.5, y - 1), (x + 4, y - 2), (x + 8, y - 2), (x + 11, y), (x + 12, y + 4)]), 'nh_paint_yellow', 4.8)
    T.put(poly([(x + 9, y - 1.6), (x + 11, y), (x + 12, y + 4), (x + 9, y + 4)]), 'nh_paint_yellow', 3.2)
    T.sprite(HEADS[look].strip('\n').split('\n'), x - 1, y - 2, INK)


def elbow(a, b):
    """The elbow of somebody who looks left, below the line from shoulder a to hand b; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 + dy * out, (a[1] + b[1]) / 2 - dx * out


def bar(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    q = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - a[0] - q * dx, YY - a[1] - q * dy) <= r


def arms(T, hand, lean):
    """The rope, and the near arm on the rock: from the shoulder down to the elbow and along the edge to the glove; `hand`: its middle, from CLIMBER."""
    x, y = CLIMBER
    rope = [(x + 8, y + 3), (x + 9, y + 5), (x + 12, y + 7), (x + 13, y + 9), (x + 12, y + 11)]
    for (a, b), (c, e) in zip(rope, rope[1:]):
        for t in np.linspace(0, 1, 12):
            T.dot(np.floor(a + (c - a) * t), np.floor(b + (e - b) * t), 'nh_paint_green', 6.0)
    T.put(box(x + 2 - lean, y, x + 9 - lean, y + 1), 'nh_paint_yellow', 4.8)                  # the chest leans on the rock
    sh, h = (x + 8 - lean, y), (x + hand[0], y + hand[1])
    el = elbow(sh, h)
    for a, b, r in ((sh, el, 1.6), (el, (h[0] + (el[0] - h[0]) * 0.3, h[1] + (el[1] - h[1]) * 0.3), 1.3)):
        on = bar(a, b, r)
        T.put(on, 'nh_paint_yellow', 5.8)
        T.put(on & ~shifted(on, 0, -1), 'nh_paint_yellow', 4.0)
    c, r = int(np.floor(h[0])), int(np.floor(h[1]))
    T.put(box(c - 1, r - 1, c + 1, r + 1), 'nh_cloth_teal', 4.6)                               # the glove, its thumb and a finger ahead
    T.put(box(c - 1, r + 1, c + 1, r + 1), 'nh_cloth_teal', 3.0)
    T.dot(c - 2, r, 'nh_cloth_teal', 4.6)
    T.dot(c + 1, r - 2, 'nh_cloth_teal', 5.2)


# ---- the play, pose by pose

FOOT = 57                        # the row of the raven's feet on the rock
LAID = (39, 56)                  # where the cone lies on the rock
# the cone on its way down: columns, share of the way from the bill to the catch, size
FALL = {3: (36, 0.14, 3), 4: (37, 0.36, 2), 5: (38, 0.58, 2), 6: (39, 0.76, 1), 7: (39, 0.86, 1), 8: (40, 0.93, 1), 9: (40, 0.97, 1), 10: (40, 1.0, 1)}


def cast(p, art):
    """Who does what in a pose: (the raven's part, loose cone or None, the climber's look)."""
    hy = 22 if art else 40                                                                    # the row on which the raven hangs
    cy = row_of(0.44, art)                                                                    # the row of the catch, far down over the fields
    look = (['side'] * 7 + ['down'] * 6 + ['side'] * 7 + ['smile'] * 3 + ['front'] * 3 + ['smile'] * 2 + ['down'] * 2 + ['smile'] * 2)[p]
    loose = None
    if p in FALL:
        x, t, n = FALL[p]
        loose = (x, hy + 2 + t * (cy - hy - 2), n)
    if 22 <= p <= 26:
        loose = LAID + (3,)
    if p == 27:
        loose = (LAID[0] - 1, LAID[1] - 2, 3)
    g = 0.86                                                                                  # its size when it hangs before us
    air = {0: dict(x=24, y=hy, cone=3), 1: dict(x=24, y=hy - 1, cone=3), 2: dict(x=24, y=hy, cone=3),
           3: dict(x=24, y=hy), 4: dict(x=24, y=hy, nod=30), 5: dict(x=24, y=hy, nod=42), 6: dict(x=24, y=hy, nod=42),
           7: dict(x=26, y=hy + 1, wings='trim', tilt=-22, nod=20),
           8: dict(x=30, y=hy + 0.30 * (cy - hy), wings='shut', tilt=-52, scale=0.8), 9: dict(x=34, y=hy + 0.62 * (cy - hy), wings='shut', tilt=-60, scale=0.58),
           10: dict(x=38, y=cy - 3, wings='shut', tilt=-60, scale=0.42),
           11: dict(x=38, y=cy + 1, scale=0.34, cone=1), 12: dict(x=41 if art else 38, y=cy - (3 if art else 2), wings='down', scale=0.38, tilt=20, cone=1),
           14: dict(x=39, y=cy - (11 if art else 6), scale=0.46, flip=True, tilt=12, cone=1), 15: dict(x=33, y=cy - (14 if art else 7.5), wings='down', scale=0.52, flip=True, tilt=8, cone=1),
           16: dict(x=26, y=cy - (16 if art else 8), scale=0.6, flip=True, cone=2), 18: dict(x=25, y=cy + (3 if art else 1.5), wings='trim', scale=0.76, tilt=-8, cone=3),
           28: dict(x=30, y=51, wings='hang', tilt=-22), 29: dict(x=38, y=60, wings='shut', tilt=-68),
           30: dict(x=34, y=42 if art else 47, tilt=18, scale=0.5, cone=2), 31: dict(x=26, y=hy + (4 if art else 2), tilt=6, scale=0.74, cone=3)}
    rock = {19: dict(x=26, wings='trim', cone=3), 20: dict(x=27, cone=3), 21: dict(x=29, neck=(5.4, 7.0), tilt=-44, cone=3), 22: dict(x=29, neck=(3.8, 8.6)), 23: dict(x=26, step=1),
            24: dict(x=24), 25: dict(x=24, neck=(2.6, 9.8), tilt=16), 26: dict(x=24, neck=(3.6, 8.8), tilt=-8), 27: dict(x=26, neck=(4.4, 7.4), tilt=-14, step=1)}
    if p in (13, 17):                                                                         # leaning into its turn: seen along the body, one wing high
        part = ('turn', dict(x=43 if art else 40, y=cy - (7 if art else 4), big=False) if p == 13 else dict(x=18, y=cy - (13 if art else 7), big=True))
    elif p in rock:
        part = ('rock', dict(y=FOOT, **rock[p]))
    else:
        part = ('air', {'scale': g, **air[p]})
    return part, loose, look


BANK = {False: '''
.....ff
...ff..
.nbbO..
nn.t...''', True: '''
...........ff
........ffff.
......fffff..
...nnbbbbO...
.nnnnbbbb....
nnnnnbbb.....
nnnnttt......
nn...........'''}


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nh_wideblue', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        peaks(T, art)
        floor(T, art)
        buttress(T, art)
        V = Tones()
        town(V, art)
        F = Tones()
        brow(F, art)
        _STILL[art] = T, V, F
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T, V, F = still(art)
    (kind, bird), loose, look = cast(p, art)
    lean = LEAN.get(p, 0)
    im = np.zeros((N, N, 3))
    T.lay(im)
    veil = np.zeros((N, N, 3))
    V.lay(veil)
    a = np.where(V.step >= 0, 0.74 + 0.10 * valley_v(art), 0)[..., None]                        # the town through half a mile of air
    im = im * (1 - np.where(V.step >= 0, 1.0, 0.0)[..., None]) + veil * a + (V.step >= 0)[..., None] * (1 - a) * colours('nh_valleysnow', np.full((N, N), 3.0))
    im = smoke(im, art, p)
    B = Tones()
    if loose and p < 20:
        cone_at(B, *loose)
    if kind == 'air':
        raven(B, **bird)
    if kind == 'turn':
        B.sprite(BANK[bird['big']].strip('\n').split('\n'), bird['x'] - (6 if bird['big'] else 3), int(round(bird['y'])) + (4 if bird['big'] else 2), dict(f=('nh_raven', 4.4), n=('nh_raven', 2.0), b=('nh_raven', 1.4), t=('nh_raven', 1.6), O=('nh_cone', 6.4)))
    climber(B, look, lean)
    B.lay(im)
    F.lay(im)
    H = Tones()
    pine(H, art)
    arms(H, HAND.get(p, REST), lean)
    if kind == 'rock':
        perched(H, **bird)
    if loose and p >= 20:
        cone_at(H, *loose)
    H.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0A80 0E80 2580 0D80 1180 2C80 1080 1480 3380 1280 0E80 2080 1280 1880 3A80 1480 4280 8880 1580 4680 8D80 1680 1E80 4280 1680 4A80 9280 1880 3880 3280 1880 4E80 9680 1980 7780 8880 1A80 5280 9980 1B80 5580 9C80 1C80 3980 5E80 1D80 4080 3680 1D80 5980 A080 1E80 3E80 6280 1F80 1780 2880 1F80 5D80 A480 2080 6080 A780 2280 3080 5C80 2280 4480 6680 2280 4880 3A80 2280 6480 AA80 2480 6880 AE80 2680 5080 3E80 2780 4A80 6B80 2980 4080 5F80 2980 6E80 B180 2A80 3B80 6A80 2A80 9E80 A080 2C88 5085 7082 2E80 4880 6680 2E80 7480 B480 2F80 5A80 4480 3085 5681 7480 3480 5080 6E80 3480 7A80 B880 383A 5BAE 77F4 3881 5E7F 7B7F 3980 8080 BB80 3A28 496A 6683 3E16 6307 7E8F 3E80 8680 BE80 3EE6 6019 7AE6 3F80 5A80 7680 3F80 6680 8280 3F80 6AFE A6FE 4180 3980 4580 42B3 64B3 7ECC 4480 8C80 C280 4580 678E 8155 4680 6E80 8980 4980 9280 C580 4C36 725B 8BC9 4CA2 6C19 83E6 4E80 9880 C880 4E81 7680 9080 50BC 6FBC 86AD 5259 7928 9202 532A 7680 8E1C 5617 7B7A 9394 5680 9E80 CA80 5719 74D9 8AA6 5880 7C80 B080 5980 6A02 8480 599E 6B80 869E 5A81 8081 9981 5A8A 7E7C 9555 5C75 7923 8D75 5EA0 816A 9749 5F71 8428 9BB3 5F80 A480 CD80 6080 5A80 7580 6142 7209 8C09 6280 8680 B880 6280 9080 C080 62D5 8426 9903 639E 7E38 90D1 6480 9E80 6280 654E 8828 9E03 6581 8A80 A280 6701 8726 9AFE 6780 5B80 5E80 6A2A 825D 93AA 6AAA 89E2 9D34 6B47 8E2A A480 6B80 6380 7C80 6C80 3580 2280 6E25 8C51 9E89 6E80 7A80 8B90 6E80 7B80 8CC2 6E80 9180 BB80 7036 9180 A6A4 7080 9480 AB80 70C5 8717 96C5 71A4 8EB1 A037 7386 9683 BE82 7449 9161 A318 75BB 8C13 9A93 7680 6C80 8380 7721 923D A22B 7793 9644 A931 7889 9A7D C26A 7A45 94C5 A449 7A80 1480 5880 7B80 9C80 C680 7B93 8F6F 9C52 7C80 4C04 5145 7CC5 9868 A8DD 7D4E 9D2A C140 7D6E 9678 A4A8 7F77 9419 A0A2 803D 9180 9CAC 80B4 98C2 A67D 8192 9B09 AA1B 81E7 A01F C248 8280 7680 8A80 8280 A480 C880 82D5 946D 9FCB 8476 98B8 A4C2 8480 4980 3680 84A2 9B6D A7A8 84AA 9D34 AB46 872F A357 C30D 8880 A780 CD80 8919 9DB3 A8DF 8B11 A072 ABA6 8C43 A630 C34F 8C80 AC80 CC80 8CE8 A431 B11C 8E29 A2B1 ADF1 8E80 8080 8F80 8F12 9680 A05B 9072 A902 C452 9080 AB80 D080 91AA AEFF CC80 932A 9A00 A2D5 933E A562 AE45 9480 9080 9B80 9480 A880 B380 9480 B280 D480 9563 ABB4 C471 9668 A763 AF8E 9681 B481 D080 9980 1C80 6480 9980 8980 9480 9983 B62A D080 9A00 AEC2 C5A8 9A99 A000 A6FF 9B36 AAFF B1C9 9CF6 B7CE D080 9F7E 9A80 9E80 9FC9 B250 C661 A03A A53A AA68 A080 AE80 B436 A080 BA80 D880 A083 BC81 D480 A10E B7B8 CFB8 A135 BA03 D080 A280 5C80 2480 A280 5E80 3C80 A380 6780 5C50 A480 9280 9980 A49D BB9D D080 A4F1 660E 5480 A55B B176 B664 A588 BECD D459 A598 B5D8 C6E0 A6E6 AA33 AE33 A790 BD24 D080 A812 B412 B72A A976 B7BE C793 A980 4C80 5680 AA0B C0FB D380 AA81 C480 D880 AAFF BEF9 D080 AB80 4A80 5380 ABA6 BA0D C82E AC42 A580 A180 AC80 6F80 5AA3 AC80 C380 DC80 ACAA AF2A B180 AE85 C2E2 D46C AE94 BB99 C95A AEEC C105 D080 AFD5 C69C D79C B080 9C80 9E80 B0D5 B2AA B40E B1A1 C26E D080 B1B8 BD88 C940 B280 8C80 4C80 B337 C51D D34B B480 51FE 5580 B480 7C80 2D80 B480 CA80 DA80 B59A C4EE D114 B680 7880 5D80 B783 C857 D74C B816 C134 C970 B880 CA80 D980 B880 CC80 E080 B8F7 C68E D0F0 B9A3 C9C4 D7B3 BA80 A680 A480 BA80 B480 A8FD BC62 C883 D13F BC6E C36E CA6E BC80 7980 4F80 BF58 CCCE D50E BF80 D180 DB80 BFFE CA10 D146 C2A2 BBBE AC80 C380 B080 AB80 C380 D180 DC80 C42E CD55 D1D9 C869 CED2 D1D2 C980 8680 5880 CC80 3A80 7F80 CC80 7E80 3480 CC80 BA80 B280 CD69 D261 D29E CD9A C4BE AF80 CE80 D880 DF80 D180 D480 D280 D380 B180 5C80 D480 8C80 4280 D480 D580 D22A D680 9880 2C80 D980 E080 E680 E780 AF80 3A80 EB80 7380 A180 EC80 EA80 E280 EE80 B680 6C80 EE80 E080 D280 EE80 EC80 E880 F27D EF7D E87D F680 F280 E880 F880 C680 4880'.split()]).reshape(-1, 3)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cathedral')


if __name__ == '__main__':
    skies = {'wide blue': [(y, pk.shade('nh_wideblue', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
