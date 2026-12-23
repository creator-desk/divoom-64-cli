"""desert-city-lights: a desert city's lights fill a dark valley at dusk, seen from a mountain road, with a coyote on the gravel shoulder and a thin crescent moon; Nevada, on a 64x64 LED panel.

The picture. We stand low on the outside of a bend. Beyond the broken rim of the shoulder the mountain falls away, and the road comes out again below and winds down to the first streets. The valley floor is flat and wide and full of small warm lights: avenues, lanes and three
curving roads laid out in kilometres and seen in perspective, thick in the middle, with dark gaps, thinning to single sparks at the desert's edge. Dark ranges stand all round under a violet and rose sky. The coyote is lean and grey tan with a rusty slender muzzle, large
ears, long thin legs and a low tail with a black tip; the city lights its face and chest. On a rock far off at the left sits a second one. No signs, no towers, no star.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A car goes down to the city. The coyote trots a few steps along the shoulder, stops, sits, lifts its muzzle and howls. When it is quiet the one on the rock puts its head up and answers. The first listens with its ears turned
back, gets up, turns with its back to us, trots home and turns again.

How the loop closes. The city does not fill up from the dark: it is lit all the time and lives as a city does. About one lamp in four dims once and comes back, and five outer streets light up lamp by lamp and later go dark again, each at its own time, so the count stays the same. The car comes round the bend at our feet
and ends among the street lamps. The coyote walks back to its own place, with a drawing for every stage of both turns.

The face. The same place with the far ranges eight rows lower and the valley flatter. The moon stands in the right-hand column; nothing changes behind the clock and date.

Facts. In the evening the waxing crescent stands in the west with its lit side toward the sun that has set, so we look west over the city from the hills on its eastern side; no real skyline is drawn. A coyote is about 0.6 m high at the shoulder, carries its tail low, and howls sitting or standing; pairs answer each other.

Scale. The coyote is 21 px a metre: 13 rows at the shoulder, 20 with its ears, 29 px long with its tail. The second is drawn at a third of that, several times larger than a real one so far off, so that its answer can be seen. The eye is 0.8 km above the valley in the art and 0.5 on the face; the city is about 12 km across.

Added here: the ramps nv_basin, nv_duskrange, nv_duskgravel, nv_duskcoat and nv_duskrust; `ground_at`, `seen`, `built`, `city`, `lights`, `turns`, `way`, `car`, `shoulder`, `coyote`, `mate`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'desert-city-lights'
FRAMES, SPEED = 48, 200
META = {"title": "Lights in the Desert", "category": "nature",
        "description": "A desert city's lights fill a dark Nevada valley at dusk, seen from the bend of a mountain road under a thin crescent moon. A coyote trots along the gravel shoulder, sits down and howls, and another answers from a far rock. "
                       "#nevada #coyote #pixelart"}
# the series' text pairs: light for the deep blue noon sky, dusk, night and lamplit rooms; dark for pale day, morning, late, dawn and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFE09A')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- skies
    # the hard deep blue of high desert air: ink blue (0-1), cobalt (2-5), clear blue (6-7), pale at the horizon (9-10)
    'nv_noon': pk.make_ramp(['#0E2458', '#173C82', '#2256A4', '#3D7CC0', '#7DB0D6', '#CFE2E4']),
    # hard blue to pale: a day sky that carries the dark pair from its middle up
    'nv_day': pk.make_ramp(['#2560A6', '#4C8CC6', '#82B4DA', '#B2D2E2', '#DCE6E0', '#FAF3E0']),
    # pale blue to peach
    'nv_morning': pk.make_ramp(['#46689E', '#7698C2', '#A6BED4', '#D4CECE', '#F4D6BA', '#FFF0D8']),
    # late afternoon: blue (0-3), dove (4-5), gold (7-9)
    'nv_late': pk.make_ramp(['#2E5590', '#5D82B0', '#9AA8B8', '#DAB994', '#F8D28C', '#FFF1CA']),
    # violet dusk: indigo (0-2), violet (3-5), rose (7-8), peach (10)
    'nv_dusk': pk.make_ramp(['#161A48', '#2C2C70', '#524690', '#8E5C9C', '#D08098', '#F8BC9E']),
    # ink to violet, the last light at 9-10; stars take 9-10
    'nv_night': pk.make_ramp(['#080C28', '#101844', '#1E2A60', '#383E7C', '#6C6A9C', '#BCB6C8']),
    # dawn: violet (0-3), coral (5-6), gold (8-9)
    'nv_dawn': pk.make_ramp(['#3A3872', '#6E5C96', '#AE7C9E', '#E89A8C', '#FCC488', '#FFEEC2']),
    # overcast breaking to pale sun
    'nv_overcast': pk.make_ramp(['#4C586E', '#717E92', '#98A4B0', '#BEC4C6', '#DED8CA', '#F8EED8']),
    # ---- water, ice
    'nv_turquoise': pk.make_ramp(['#0C3A58', '#12627E', '#1E92A2', '#5AC2BE', '#A8E2D2', '#EEF9EA']),
    'nv_lake': pk.make_ramp(['#0C1E4A', '#14397A', '#225EA6', '#4E8EC4', '#94C0DA', '#E2EEEA']),
    'nv_river': pk.make_ramp(['#0E2230', '#1A3E40', '#325E50', '#5E866A', '#9CB48E', '#DEE2C6']),
    'nv_ice': pk.make_ramp(['#2A4676', '#4E78A8', '#80AACA', '#B2D0DE', '#DEEAEA', '#FCFBF4']),
    'nv_foam': pk.make_ramp(['#46648A', '#7C9CB4', '#B0C8D0', '#D6E2E0', '#F0F0E6', '#FFFDF4']),
    # ---- rock
    # iron red sandstone: violet shade (0-2), deep red (3-5), warm red (6-7), rose orange in full sun (8-10)
    'nv_red': pk.make_ramp(['#2E1A48', '#5A2450', '#8E3244', '#BE4A3A', '#E27650', '#F8B286']),
    # coral sandstone (added): between the red and the pink
    'nv_coral': pk.make_ramp(['#3E2A5C', '#743F64', '#AE5558', '#DA7656', '#F4A078', '#FFD2A8']),
    'nv_pink': pk.make_ramp(['#46386E', '#7A5682', '#B07A8A', '#DC9C90', '#F6C0A6', '#FFE2C8']),
    # cream sandstone: blue violet in shade, straw cream in the sun
    'nv_cream': pk.make_ramp(['#4C4A7E', '#7C78A0', '#B0A2AE', '#DCC4AA', '#F8E0B4', '#FFF6D8']),
    # the thin violet beds (added)
    'nv_violet': pk.make_ramp(['#2C2254', '#4E3870', '#785488', '#A67A9C', '#D0A6B2', '#F0D2CC']),
    # what the sun does not reach, under a lip or in a slot: indigo to rose violet
    'nv_redshade': pk.make_ramp(['#1E1A44', '#38295E', '#583872', '#7E4C7C', '#AA6C86', '#D29A98']),
    # dark volcanic canyon walls
    'nv_canyon': pk.make_ramp(['#1A1830', '#322A42', '#544250', '#7E6460', '#AE907C', '#DCC4A4']),
    'nv_granite': pk.make_ramp(['#2A3048', '#4C5468', '#787E88', '#A6A6A2', '#D2CCBC', '#F6EEDA']),
    # buff clay spires
    'nv_clay': pk.make_ramp(['#3A2E50', '#665064', '#967A74', '#C2A486', '#E4CCA2', '#FAEECC']),
    # grey limestone
    'nv_grey': pk.make_ramp(['#262C48', '#465068', '#707A8C', '#9EA4A8', '#CCCABE', '#F2ECDA']),
    # the ovens' warm rough stone
    'nv_stone': pk.make_ramp(['#28223A', '#4A3E4E', '#746260', '#A48C78', '#D0B898', '#F2E2C2']),
    'nv_sand': pk.make_ramp(['#46345A', '#7A5868', '#B08470', '#D8AE84', '#F2D4A4', '#FFF2D0']),
    # a far range in clear air (added): blue, never grey
    'nv_range': pk.make_ramp(['#1E2C64', '#30468A', '#4C68A8', '#7690BE', '#A6B8CE', '#DCE0DC']),
    # ---- snow
    'nv_snow': pk.make_ramp(['#3C5490', '#6484B8', '#94AED2', '#C2D0E0', '#EAE6E0', '#FFFAEC']),
    'nv_snowshade': pk.make_ramp(['#26336C', '#3C5292', '#5C78B2', '#869CCA', '#B2BEDA', '#DCDDE6']),
    # ---- plants
    'nv_sage': pk.make_ramp(['#263448', '#445660', '#6C7E74', '#98A68C', '#C4CAA8', '#ECEAD0']),
    'nv_needle': pk.make_ramp(['#0E2432', '#1A4042', '#30604A', '#5A8650', '#98B26C', '#D6DCA6']),
    # weathered bristlecone wood: violet brown, amber, silver
    'nv_deadwood': pk.make_ramp(['#2A2038', '#5A3E42', '#94663E', '#C89A62', '#DCCAA8', '#F6F0DE']),
    'nv_bark': pk.make_ramp(['#1E182C', '#3C2C3A', '#64483E', '#92704E', '#C2A07A', '#EAD6B4']),
    'nv_aspen': pk.make_ramp(['#34385E', '#686C8C', '#A2A4AE', '#CECABE', '#EEE6D0', '#FFFAEA']),
    'nv_pine': pk.make_ramp(['#0C1E34', '#163644', '#28524C', '#4C7452', '#84A068', '#C8D09C']),
    'nv_drygrass': pk.make_ramp(['#3E2E3E', '#6E5444', '#A6834E', '#D2B066', '#EED494', '#FCF2CC']),
    'nv_yucca': pk.make_ramp(['#16303A', '#2C5246', '#54784A', '#88A05A', '#C0CA88', '#EEEEC4']),
    # ---- made things
    'nv_concrete': pk.make_ramp(['#3A4260', '#667086', '#98A0A8', '#C6C4BC', '#E8DEC8', '#FCF6E4']),
    'nv_steel': pk.make_ramp(['#1A2440', '#38465E', '#627488', '#94A2AC', '#C8CCC8', '#F2EEDE']),
    'nv_asphalt': pk.make_ramp(['#161A30', '#2C3248', '#4A5062', '#72767E', '#A4A29E', '#D8D0C0']),
    'nv_chrome': pk.make_ramp(['#1A2648', '#46608A', '#86A2BC', '#BCCED4', '#E6EAE2', '#FFFEF6']),
    'nv_timber': pk.make_ramp(['#1C1224', '#3A2430', '#643E36', '#946448', '#C49468', '#ECC89A']),
    'nv_plaster': pk.make_ramp(['#4A4468', '#7E7484', '#B2A296', '#DAC6A6', '#F4E4C4', '#FFF9E6']),
    'nv_linen': pk.make_ramp(['#46507E', '#7E88A8', '#B4B8C4', '#DCD8D0', '#F4EAD8', '#FFFBEE']),
    'nv_glass': pk.make_ramp(['#101C38', '#22385A', '#426486', '#749AB2', '#B0CCD2', '#EAF4EC']),
    'nv_lamp': pk.make_ramp(['#3A1C38', '#7A3838', '#C46E34', '#F4AA48', '#FFD884', '#FFF6D8']),
    'nv_neonrose': pk.make_ramp(['#381038', '#761A52', '#BE2C68', '#F4587E', '#FF9CA4', '#FFE4DA']),
    'nv_neonteal': pk.make_ramp(['#0A2A44', '#0E5464', '#148C8C', '#3CC8B4', '#92EACC', '#E8FCEC']),
    'nv_townlight': pk.make_ramp(['#2A1E44', '#5E3A4C', '#A86A48', '#E6A858', '#FFD892', '#FFF6DC']),
    'nv_copper': pk.make_ramp(['#341828', '#6A3030', '#A6543A', '#D4824E', '#F2B47C', '#FFE6BE']),
    'nv_paint_red': pk.make_ramp(['#361030', '#701A34', '#AE2C34', '#DE4C42', '#F68E70', '#FFD4B8']),
    'nv_paint_yellow': pk.make_ramp(['#4C2E3A', '#94602E', '#D89A2C', '#FAC848', '#FFE68E', '#FFF9D6']),
    'nv_paint_blue': pk.make_ramp(['#141C4A', '#223C7A', '#3866AA', '#6896C6', '#A6C6DC', '#EAF0E8']),
    'nv_paint_green': pk.make_ramp(['#0E2834', '#18503E', '#2E7A4C', '#60A45C', '#A6CC88', '#E8F2CC']),
    'nv_paint_cream': pk.make_ramp(['#4A4262', '#84788C', '#BEAC9C', '#E8D4AE', '#FCECC8', '#FFFBE8']),
    # ---- food
    'nv_soup': pk.make_ramp(['#361824', '#6E3428', '#AA602E', '#D89446', '#F2C67A', '#FFECC0']),
    'nv_beans': pk.make_ramp(['#240E1C', '#4C1E26', '#7C3A30', '#A86042', '#D0946A', '#F2C89E']),
    'nv_lamb': pk.make_ramp(['#2A141E', '#542A2A', '#864A36', '#B67850', '#DCAC7E', '#F8DEB8']),
    'nv_bread': pk.make_ramp(['#3E2230', '#784830', '#B47C3E', '#DCAC64', '#F4D69C', '#FFF4D4']),
    # ---- living things
    'nv_bighorn': pk.make_ramp(['#261C30', '#4C3A3E', '#7C6250', '#AC8E6C', '#D6BC94', '#F6EACC']),
    'nv_elk': pk.make_ramp(['#24182A', '#4C3032', '#7E523A', '#B08256', '#D8B486', '#F6E4C2']),
    'nv_goat': pk.make_ramp(['#48527E', '#808AA8', '#B4B8C2', '#DCD6CA', '#F6ECD6', '#FFFCF0']),
    'nv_coyote': pk.make_ramp(['#221C30', '#4A3C42', '#7C6656', '#AC9270', '#D6C096', '#F6EACA']),
    'nv_hawk': pk.make_ramp(['#24162A', '#4E2C30', '#844A36', '#B67A50', '#DEB486', '#F8E8CA']),
    'nv_raven': pk.make_ramp(['#0A0C22', '#161C3C', '#2A3660', '#4A5C8C', '#8494B4', '#CAD0D4']),
    'nv_nutcracker': pk.make_ramp(['#101426', '#2C3448', '#5C6676', '#929AA2', '#C6C8C4', '#F6F2E4']),
    'nv_merganser': pk.make_ramp(['#0E1C2C', '#5A2A2C', '#A0543A', '#A8A8A6', '#D6D4CA', '#FAF6E8']),
    'nv_roadrunner': pk.make_ramp(['#1A1A30', '#3C3640', '#6A5C54', '#9C8A70', '#CEBE9A', '#F4ECD0']),
    # a small desert lizard: violet brown spots (0-2), olive brown (3-5), sand (6-7), pale belly (8-10)
    'nv_lizard': pk.make_ramp(['#1C1832', '#3C3040', '#66524A', '#947C5C', '#CAB488', '#F4E8C4']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'nv_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    # hair: black (0-1), browns (2-5), fair (6-8), grey white (9-10)
    'nv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nv_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nv_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- added for this dusk
    # the valley floor: ink violet (0-2), plum (3-5), then the glow of many lamps on the ground (6-10)
    'nv_basin': pk.make_ramp(['#0E1030', '#1A1A44', '#33285A', '#643E60', '#A86650', '#EEB260']),
    # ranges against the last light: ink blue (0-2), violet (4-6), rose haze (8-10)
    'nv_duskrange': pk.make_ramp(['#10122E', '#1C1C46', '#342E66', '#5A4682', '#8C6494', '#C08A9E']),
    # gravel and stones in the city's glow: ink plum (0-2), mauve brown (4-6), warm straw (8-10)
    'nv_duskgravel': pk.make_ramp(['#141430', '#26223E', '#443A56', '#70596A', '#AA8674', '#E6C08E']),
    # a coyote's coat at dusk: black tips (0-1), grey brown saddle (3-4), grey tan (5-6), cream (8-10)
    'nv_duskcoat': pk.make_ramp(['#120F22', '#352C3E', '#62525A', '#9C7E68', '#D8B68A', '#FFEBC4']),
    # its legs, muzzle and ears, rustier
    'nv_duskrust': pk.make_ramp(['#1A1224', '#452C38', '#7E4E40', '#B87A50', '#E8AE78', '#FFE2B4']),
})
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade', 'nv_basin', 'nv_duskrange')   # quarter steps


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


# ---- the plan of each version: rows and columns on the panel

# hz: the row of the eye's own height, where a level valley would end; tall: the eye's height over the valley (km); near: the last row of the city; edge: the rim of the road's shoulder
PLAN = {
    True: dict(hz=22.0, tall=0.80, near=39, moon=(54, 8),
               sky=[(0, 1.0), (7, 2.3), (13, 4.4), (18, 6.9), (23, 8.8)],
               far=[(0, 21), (6, 19.6), (12, 20.4), (19, 17.6), (24, 16.2), (28, 17.4), (33, 16.6), (39, 18.8), (46, 18.0), (52, 19.8), (58, 19.0), (64, 20.4)],
               low=[(0, 22), (20, 23), (30, 22.4), (40, 23), (50, 21.6), (57, 20.2), (64, 18.8)],
               rock=[(0, 25.4), (3, 24.6), (8, 25), (10, 27), (12, 30.6), (14, 33.6), (17, 37), (21, 41), (25, 44.6), (31, 51), (32, 70)], mate=(2, 24),
               road=[(17, 38), (20, 40), (26, 41.6), (30.5, 43.4), (28, 45.4), (20, 45.6), (10, 46.2), (0, 48.4), (-4, 51)]),
    False: dict(hz=30.0, tall=0.50, near=40, moon=(57, 12),
                sky=[(0, 1.0), (10, 1.9), (20, 3.5), (25, 4.7), (28, 6.6), (32, 8.8)],
                far=[(0, 30), (6, 28.8), (12, 29.6), (19, 28.0), (24, 27.2), (28, 28.2), (33, 27.6), (39, 29.0), (46, 28.4), (52, 29.6), (58, 29.0), (64, 30)],
                low=[(0, 30), (20, 31), (30, 30.6), (40, 31), (50, 30), (57, 29), (64, 28)],
                rock=[(0, 34.4), (3, 33.6), (8, 34), (10, 35.6), (12, 38), (14, 39.6), (17, 41.4), (21, 43.4), (25, 45.6), (31, 51), (32, 70)], mate=(2, 33),
                road=[(17, 40), (20, 41.6), (26, 43), (30.5, 44.6), (28, 46.2), (20, 46.4), (10, 46.8), (0, 48.6), (-4, 51)]),
}
EDGE = [(0, 50), (6, 49.4), (13, 50.2), (22, 49), (30, 48.6), (38, 49.2), (46, 48), (55, 47.6), (64, 46.4)]


def ground_at(P, x, y):
    """The place on the valley floor (km to the right, km away) that a pixel sees."""
    z = 64.0 * P['tall'] / np.maximum(y + 0.5 - P['hz'], 0.4)
    return (x + 0.5 - 30) * z / 64.0, z


def seen(P, u, z):
    return 30 + 64.0 * u / z, P['hz'] + 64.0 * P['tall'] / z


def built(u, z):
    """How built up a place is: 1 in the middle, thinning to nothing at the desert's edge, with dark gaps for parks and washes."""
    r = np.hypot((u + 0.4) / 6.2, (z - 6.0) / 5.0)
    gap = vn(np.asarray(u) + 40.0, np.asarray(z) + 40.0, 1.5, 5)
    return np.clip(1.5 * (1.12 - r), 0, 1) * np.where(gap > 0.3, 1.0, 0.12)


def city(art):
    """Every lamp as {(x, y): (ramp, step)} and the glow under them. The streets are laid out in kilometres on the valley floor, a grid turned to our view, and seen in perspective: avenues, lanes between them, three roads that curve."""
    P = PLAN[art]
    turn = np.radians(20)
    c, s = np.cos(turn), np.sin(turn)
    avenue, lane = np.zeros((N, N)), np.zeros((N, N))

    def lay(to, u, z, e):
        x, y = seen(P, u, z)
        ok = (z > 1.0) & (x >= 0) & (x < N) & (y >= 0) & (y < P['near'] + 1)
        np.add.at(to, (y[ok].astype(int), x[ok].astype(int)), (e * np.ones_like(u))[ok])

    t = np.arange(-16, 16, 0.02)
    for a in np.arange(-15.2, 15.3, 0.4):
        k = int(round(a / 0.4))
        for flip in (0, 1):
            g, h = (a + 0 * t, t) if flip else (t, a + 0 * t)
            u, z = g * c - h * s, g * s + h * c + 6.0
            d = built(u, z)
            if k % 2 == 0:
                lay(avenue, u, z, d * (2.4 if k % 8 == 2 and flip else 1.0 if k % 4 == 0 else np.clip((7.0 - z) / 3, 0, 0.8)))
            else:
                lay(lane, u, z, d)
    for line in ([(-7.5, 11), (-3.4, 7.6), (-1.0, 5.6), (0.0, 4.0), (-0.9, 3.0)], [(-5.0, 4.2), (-1.4, 4.6), (1.6, 5.8), (5.0, 6.4), (9.5, 9.5)], [(1.0, 13), (2.2, 8.4), (1.6, 6.2), (2.4, 4.6), (4.4, 3.7)]):
        k = np.linspace(0, len(line) - 1, 900)
        us, zs = (np.interp(k, range(len(line)), [q[i] for q in line]) for i in (0, 1))
        us, zs = (np.convolve(np.pad(v, 90, 'edge'), np.ones(181) / 181, 'valid') for v in (us, zs))
        lay(avenue, us, zs, 3.0)
    lamps, glow, streets = {}, np.zeros((N, N)), np.zeros((N, N))
    for y in range(int(P['hz']) + 1, P['near'] + 1):
        A, B = avenue[y], lane[y]
        ua, ub = (max(1e-6, float(np.mean(v[v > 0]))) if (v > 0).any() else 1.0 for v in (A, B))
        near = np.clip((y - P['hz'] - 5) / 7, 0, 1)
        for x in range(N):
            a, b = A[x] / ua, B[x] / ub
            streets[y, x] = min(a, 1.4) * near * (a > 0.5)
            glow[y, x] = min(a, 1.6) + 0.6 * min(b, 1.6)
            i, j, k = (float(_hash(x, y, q)) for q in (71, 72, 73))
            if x < 11 and not art or y == P['near'] and k > 0.45:
                continue
            if a > 1.5 and near > 0.1 or a > 0.55 and j < (0.76 if art else 0.68) - 0.16 * near:
                v = 6.2 + 1.1 * min(a, 2.4) + 1.8 * (i - 0.5)
            elif b > 0.5 and j < 0.34 - 0.2 * near:
                v = 4.6 + 1.8 * i
            else:
                continue
            if near < 0.6 and (x, y - 1) in lamps and (_hash(x, y, 74) < 0.7 or (x, y - 2) in lamps):      # far off, upright rows of light would stand like towers
                continue
            if near > 0.35 and (x - 1, y) in lamps and (i < 0.6 or a > 1.5):      # close to us a street is a string of single lamps
                continue
            lamps[x, y] = ('nv_neonteal', min(v, 7.0)) if k > 0.97 else ('nv_neonrose', min(v, 5.4)) if k > 0.95 else ('nv_townlight', min(v, 9.2))
    # lone houses out in the desert
    for i in range(26):
        x, y = int(64 * float(_hash(i, 1, 81))), int(P['hz'] + 3 + (P['near'] - P['hz'] - 2) * float(_hash(i, 2, 81)))
        if glow[max(0, y - 1):y + 2, max(0, x - 2):x + 3].sum() < 0.2:
            lamps[x, y] = ('nv_townlight', 4.8 + 2.4 * float(_hash(i, 3, 81)))
    soft = glow.copy()
    for _ in range(2):
        soft = (2 * soft + np.roll(soft, 1, 0) + np.roll(soft, -1, 0) + 1.5 * np.roll(soft, 1, 1) + 1.5 * np.roll(soft, -1, 1)) / 7
    return lamps, soft + 0.55 * streets


def tube_row(pts, n=160):
    k = np.linspace(0, len(pts) - 1, n)
    xs, ys = (np.interp(k, range(len(pts)), [q[i] for q in pts]) for i in (0, 1))
    return [np.convolve(np.pad(v, 8, 'edge'), np.ones(17) / 17, 'valid') for v in (xs, ys)]


def back(art, only=None):
    """All that stands still; `only`: these lamps instead of the city's own."""
    P = PLAN[art]
    T = Tones()
    s = sky_steps(P['sky'], YY) + 0.5 * np.exp(-((XX - 60) / 22) ** 2) * np.clip((YY - (12 if art else 28)) / 6, 0, 1)
    T.put(YY >= 0, 'nv_dusk', s)
    # level streaks of thin cloud in the last light, low and at the sides
    for x0, x1, y, by in (((2, 15, 14, 1.1), (6, 21, 15, 0.8), (36, 47, 13, 0.9), (31, 43, 14, 1.2), (52, 64, 16, 0.9)) if art else ()):
        T.lift(box(x0, y, x1, y), by)
    # the moon: a thin waxing crescent, lit toward the sun that has gone down at the lower right
    mx, my = P['moon']
    T.put(np.hypot(XX - mx, YY - my) < 3.4, 'nv_dusk', s + 0.3)
    for dx, dy, v in ((2, -3, 4.2), (3, -2, 6.4), (3, -1, 8.2), (3, 0, 9.0), (3, 1, 9.0), (2, 2, 9.0), (1, 3, 8.2), (0, 3, 6.4), (-1, 3, 4.2), (2, 1, 4.4), (1, 2, 4.0)):
        T.dot(mx + dx, my + dy, 'nv_paint_cream', v)
    # the ranges
    r = curve(P['far'], XX) + 0.9 * (vn(XX, 0 * XX, 2.3, 3) - 0.5) * (XX > 11)
    on = YY >= r
    T.put(on, 'nv_duskrange', whole(5.0 - 0.9 * (vn(XX + 1.4 * (YY - r), YY * 0.4, 2.6, 9) > 0.55) + 0.12 * (YY - r), 2))
    r = curve(P['low'], XX) + 0.8 * (vn(XX, 0 * XX, 3.1, 13) - 0.5)
    on = YY >= r
    T.put(on, 'nv_duskrange', 2.6)
    # the valley floor
    lamps, soft = city(art)
    lamps = lamps if only is None else only
    y0 = P['hz'] + 1
    dr = YY - y0
    on = YY >= y0
    T.put(on, 'nv_basin', whole(1.9 - 0.05 * dr + 1.0 * (vn(XX, YY * 2.6, 5.0, 23) - 0.5) + np.minimum(3.6 * soft, 4.8), 4))
    for (x, y), (name, v) in lamps.items():
        if y >= y0:
            T.dot(x, y, name, v)
    # our own mountain's foot, dark, and the road that winds down it
    foot = YY >= P['near'] + 0.6 + 1.6 * (vn(XX, 0 * XX, 6.0, 33) - 0.5) + 0.02 * np.abs(XX - 30)
    n = vn(XX, YY * 1.7, 3.0, 37) - 0.5
    T.put(foot, 'nv_basin', whole(1.2 + 1.2 * n, 2))
    # the rock on the left where the other coyote sits
    r = curve(P['rock'], XX)
    on = (YY >= r) & (XX < 32)
    T.put(on, 'nv_duskrange', whole(2.2 - 0.05 * (YY - r) + 1.3 * (vn(XX - 0.5 * YY, YY * 0.6, 3.4, 41) > 0.55) - 0.9 * (vn(XX + 0.7 * YY, YY * 0.5, 2.6, 43) > 0.66) + 2.6 * (((YY - r) < 1) & (YY < P['near'])), 2))
    xs, ys = tube_row(P['road'])
    for x, y in zip(xs, ys):
        T.dot(x, y, 'nv_duskgravel', 3.4)
    shoulder(T, art)
    return T, lamps


def shoulder(T, art):
    """The gravel at the bend, its broken rim against the valley, and the edge of the asphalt with its worn white line."""
    r = np.round(curve(EDGE, XX) + 1.1 * (vn(XX, 0 * XX, 2.2, 51) - 0.5))
    on = YY >= r
    d = YY - r
    n = vn(XX, YY * 1.8, 2.6, 53) - 0.5
    T.put(on, 'nv_duskgravel', whole(3.0 + 1.2 * n + 1.4 * (d < 1) - 0.4 * (d > 6) + 1.5 * (_hash(XX, YY, 55) > 0.94) - 1.2 * (_hash(XX, YY, 57) > 0.95), 2))
    line = 57.4 + 0.0042 * (XX + 2) ** 2
    T.put(YY >= line, 'nv_asphalt', whole(2.1 + 0.6 * n, 2))
    T.put((np.abs(YY - line - 1.6) < 0.5) & ~((XX > 8) & (XX < 11)) & (XX != 22), 'nv_asphalt', 6.0)
    ink = dict(a=('nv_sage', 4.2), b=('nv_sage', 2.8), c=('nv_sage', 1.6), o=('nv_duskgravel', 6.6), p=('nv_duskgravel', 4.4), u=('nv_duskgravel', 1.4))
    for rows, x, foot in CLUMPS:
        T.sprite(rows, x, foot, ink)


# what grows and lies along the rim: two low sages, dry grass bent by the wind, a few stones
CLUMPS = [(['..a.a..', '.abaab.', 'abbcbb.', '.cbccb.'], 1, 51), (['.oo.', 'oopp', '.uu.'], 17, 51), (['..aa.a', '.abbab', 'abcbbc', '.ccbc.'], 58, 48), (['.op', 'opu'], 6, 55), (['oo.', 'ppu'], 31, 62)]


# ---- the coyote, hand-drawn facing left; its lowest row stands on the gravel
# E dark edge of an ear, r rust, i inner ear, b grey tan, G grizzled saddle, g its lower edge, w cream, k eye, n nose, l near leg, d far leg, t tail, T its black tip
HEAD = ['.....E..E...',
        '....rE.rE...',
        '....ri.rib..',
        '....bbbbbb..',
        '...bkbbbbbG.',
        '..qqbbbbbGG.',
        'nqqqbbbbbGGG']
BODY = ['..wwwwbbbbGGGGGGGGGGGG.......',
        '.....wwwbbbGGGGGGGGGGGGG.....',
        '.....wwwbbbbbggggggGGGGGt....',
        '.....wwwbbbbbbbbbbbbbbbbtt...',
        '......wwbbbbbbbbbbbbbbbbttt..',
        '......wwbbbbbbbccccbbbbb.ttt.']
LEGS = {'stand': ['.......wllbdd.......dbblbttt.',
                  '........ll.dd.......dd.ll.ttt',
                  '........ll..d......dd..ll.ttT',
                  '........l...d......d...l..tTT',
                  '........l...d......d...l...T.',
                  '........l...d......d...l.....',
                  '.......ll..dd.....dd..ll.....'],
        'reach': ['.......llbbdd......ddbbllttt.',
                  '......ll...dd.....dd...ll.ttt',
                  '.....ll.....d....dd.....l.ttT',
                  '....ll......dd...d......ll.TT',
                  '....l........d..d........l.T.',
                  '...l.........d..d........l...',
                  '..ll..........d.dd.......ll..'],
        'pass': ['.......wllbdd......dbbblbttt.',
                 '.......ll.dd........d..ll.ttt',
                 '.......l..d........dd..l..ttT',
                 '.......l..dd.......d..ll...TT',
                 '.......l...d.......d..l....T.',
                 '.......l..........d....l.....',
                 '......ll.........dd..........']}
ROUND = ['.......wllbddbblbttt.',
         '........ll.dd.ll..ttt',
         '........ll..d.ll..ttT',
         '........l...d..l..TT.',
         '........l..dd..l..T..',
         '........l..d...l.....',
         '.......ll.dd..ll.....']
# seen from behind, half way through a turn: the backs of its ears, grey back, tail between the hind legs
BEHIND = ['..E....E...',
          '..rE..Er...',
          '..rrE.rrr..',
          '...bgggb...',
          '..bbgggbb..',
          '..bbgggbb..',
          '...bgggb...',
          '...bGGgb...',
          '..bgGGggb..',
          '.bbgGGGgbb.',
          '.bbbgGgbbb.',
          '.bbbtttbbb.',
          '.bbbtttbbb.',
          '.lbbtttbbl.',
          '.ll.ttt.ll.',
          '.ll.ttT.ll.',
          '..l..TT.l..',
          '..l..T..l..',
          '..l.....l..',
          '.ll.....ll.']
SWAP = str.maketrans('ld', 'dl')
SIT = ['..wwwwbbbGGG...........',
       '.....wwbbbGGG..........',
       '.....wwbbbbGGG.........',
       '.....wwbbbbbGGG........',
       '.....wwbbbbbbGGG.......',
       '.....wwbbbbbbbGGG......',
       '......wbbbbbbbbGGG.....',
       '......lbbdbbbbbbGG.....',
       '......ll.d.bbbbbbGG....',
       '......ll.d.bbbbbbbG....',
       '......ll.d..bbbbbbb.tt.',
       '......ll.d..lbbbblltttT',
       '.....lll.dd.lllll.tttTT']
CROUCH = ['..wwwwbbbGGG...............',
          '.....wwbbbGGGG.............',
          '.....wwbbbbGGGGGG..........',
          '.....wwbbbbbggGGGGGG.......',
          '.....wwbbbbbbbbgGGGGGG.....',
          '......wbbbbbbbbbbbbbGGG....',
          '......wbbbbccbbbbbbbbbGt...',
          '......llbdd..ccbbbbbbbbtt..',
          '......ll.dd.....dbbbbbbttt.',
          '......ll..d....dd.bbbb..ttt',
          '......ll..d...dd..lbb...tTT',
          '......ll..d...d...ll....TT.',
          '.....lll..dd..dd.lll....T..']
AHEAD = HEAD
BACKWARD = ['......EE.EE.',            # the ears swung back
            '.....rE.rE..',
            '....rrbrrb..'] + HEAD[3:]
RAISED = ['.......E..E.',
          '.n....rErE..',
          '..qq..ribr..',
          '..wqqkbbbbb.',
          '...wwbbbbbG.',
          '....wwbbbbGG',
          '.....wbbbbGG']
HOWL = ['....n.......',
        '...w.qq.....',
        '...wmqqq....',
        '....wwqqb...',
        '....wwbebb..',
        '....wwbbbbrE',
        '.....wwbbbbr',
        '.....wwbbbGG',
        '.....wwbbbGG']


def stack(*parts):
    rows = [r for q in parts for r in q]
    return [r + '.' * (max(map(len, rows)) - len(r)) for r in rows]


def short(rows):
    """The same animal turning: its body foreshortened."""
    return [r[:12] + r[20:] for r in rows]


_stand = stack(HEAD, BODY, LEGS['stand'])
POSES = {'stand': _stand, 'behind': BEHIND, 'turn': short(stack(HEAD, BODY)) + ROUND,
         'trot0': stack(HEAD, BODY, LEGS['reach']), 'trot1': stack(HEAD, BODY, LEGS['pass']),
         'trot2': stack(HEAD, BODY, [r.translate(SWAP) for r in LEGS['reach']]), 'trot3': stack(HEAD, BODY, [r.translate(SWAP) for r in LEGS['pass']]),
         'crouch': stack(HEAD, CROUCH), 'sit': stack(HEAD, SIT), 'hark': stack(BACKWARD, SIT), 'raised': stack(RAISED, ['.....wwbbGGG'], SIT[1:]), 'howl': stack(HOWL, SIT[:1], SIT[1:])}
POSES['howl'] = stack(HOWL, ['.....wwwbbGGG'], SIT[2:])
INK = dict(E=('nv_duskcoat', 2.6), r=('nv_duskrust', 5.0), q=('nv_duskrust', 4.2), i=('nv_duskrust', 7.4), b=('nv_duskcoat', 5.6), G=('nv_duskcoat', 4.0), g=('nv_duskcoat', 5.0), w=('nv_duskcoat', 8.0), c=('nv_duskcoat', 6.8), k=('nv_duskcoat', 0.0),
           e=('nv_duskcoat', 1.6), m=('nv_duskrust', 1.0), n=('nv_duskcoat', 0.8), l=('nv_duskrust', 5.4), d=('nv_duskrust', 3.0), t=('nv_duskcoat', 4.4), T=('nv_duskcoat', 0.4))
FOOT = 60
HOME, SEAT = 34, 22
# pose by pose: which drawing, its left column, whether it faces right
DEEDS = [('stand', HOME, 0)] * 3 + [(f'trot{i}', HOME - 3 * (i + 1), 0) for i in range(4)] + [('stand', SEAT, 0)] + [(k, SEAT + 2, 0) for k in ('crouch', 'sit', 'raised', 'howl', 'howl', 'howl', 'howl', 'howl', 'raised', 'sit', 'hark', 'hark', 'sit', 'crouch')] \
    + [('turn', SEAT + 3, 0), ('behind', SEAT + 10, 0), ('turn', SEAT + 7, 1)] + [(f'trot{i}', SEAT + 3 * (i + 1), 1) for i in range(4)] + [('turn', HOME + 7, 1), ('behind', HOME + 9, 0), ('turn', HOME + 2, 0)]


def paint(T, S, on):
    for i, name in enumerate(S.names):
        T.put(on & (S.name == i), name, S.step)


def coyote(T, art, p):
    kind, x, flip = DEEDS[p]
    S = Tones()
    rows = POSES[kind]
    on = S.sprite(rows, x, FOOT, INK, flip)
    w = len(rows[0])
    T.lift(np.hypot((XX - x - w / 2) / (w / 2 - 1), (YY - FOOT - 0.4) / 1.5) < 1, -1.4)
    # the city's glow on what faces the valley, the last of the sky along the back
    j = np.arange(N) - x
    fur = _hash(np.where(flip, w - 1 - j, j)[None, :], YY - FOOT, 91)
    S.lift(S.isa('nv_duskcoat') & (S.step > 3) & (S.step < 5) & (fur > 0.8), -0.9)            # black-tipped hairs in the grey of the back
    lit = on & ~shifted(on, 1, 0) & (S.step > 1) & ~(S.isa('nv_duskrust') & (S.step < 4.5) & (S.step > 4))
    S.lift(lit, 1.2)
    S.lift(on & ~shifted(on, 0, 1) & ~lit & (S.step > 1), 1.5)
    paint(T, S, on)


MATE = {'rest': ['....E.E.', '....bbbn', '...bbww.', '..bbbw..', '.bbbbl..', '.bbb.l..', 'tbbb.l..'],
        'howl': ['......n.', '.....rw.', '...Ebbw.', '...bbw..', '..bbbw..', '.bbbbl..', '.bbb.l..', 'tbbb.l..']}
ANSWER = range(16, 22)


def mate(T, art, p):
    x, foot = PLAN[art]['mate']
    S = Tones()
    on = S.sprite(MATE['howl' if p in ANSWER else 'rest'], x, foot, INK)
    paint(T, S, on)


_STILL = {}


def uncross(T, art, lamps):
    """Take out single lamps wherever, in any pose, five of them (or the dark between them) stand as a small cross."""
    top, low = int(PLAN[art]['hz']) + 1, PLAN[art]['near'] + 2
    clean = back(art, {})[0]
    for _ in range(6):
        gone = set()
        for p in range(BEATS):
            S = T.copy()
            lights(S, art, lamps, p)
            im = np.zeros((N, N, 3))
            S.lay(im)
            g = im @ [0.299, 0.587, 0.114]
            for y in range(top, low):
                for x in range(1, N - 1):
                    five = [g[y, x], g[y - 1, x], g[y + 1, x], g[y, x - 1], g[y, x + 1]]
                    four = [g[y - 1, x - 1], g[y - 1, x + 1], g[y + 1, x - 1], g[y + 1, x + 1]]
                    if min(five) > max(four) + 8:
                        gone.add(next(q for q in ((x - 1, y), (x + 1, y), (x, y + 1), (x, y - 1), (x, y)) if q in lamps))
                    elif max(five) < min(four) - 8:
                        gone.update([q for q in ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1)) if q in lamps][:1])
        if not gone:
            break
        for x, y in sorted(gone):
            del lamps[x, y]
            T.put(box(x, y, x, y), clean.names[clean.name[y, x]], clean.step)


def still(art):
    if art not in _STILL:
        T, lamps = back(art)
        uncross(T, art, lamps)
        _STILL[art] = T, lamps
    return _STILL[art]


def turns(p, a, stay, rise=3):
    """0 to 1 and back once a loop: on from pose `a`, on for `stay` poses, slow at both ends."""
    q = (p - a) % BEATS
    return float(ease(q / rise) * (1 - ease((q - stay) / rise)))


# windows and yard lamps that go on and off in the outer streets, a street at a time: (first pose, places in the art; the face takes them from its own rows)
EVENING = [(1, [(27, 37), (29, 36), (31, 36), (33, 35), (35, 35)]), (8, [(48, 37), (50, 38), (52, 38), (54, 39)]), (14, [(22, 34), (24, 34), (26, 33)]), (20, [(38, 38), (40, 37), (42, 37), (44, 36)]), (26, [(57, 36), (59, 37), (61, 36), (63, 37)])]


def lights(T, art, lamps, p):
    """The city shimmers: about one lamp in five dims once a loop and comes back, each at its own time; five streets light up lamp by lamp and go dark again later."""
    for (x, y), (name, v) in lamps.items():
        h = float(_hash(x, y, 77))
        if h < 0.24 and T.step[y, x] >= v - 0.01:
            T.step[y, x] = v - 2.4 * turns(p, int(32 * float(_hash(x, y, 78))), 6, 4)
    for a, places in EVENING:
        for i, (x, y) in enumerate(places):
            y = y if art else int(round(40 - (39 - y) * 0.7))
            f = turns(p, a + i, 13)
            if f > 0.1 and (x, y) not in lamps:
                T.dot(x, y, 'nv_townlight', 3.0 + 4.6 * f)


def way(art):
    """The road below, pixel by pixel from the bend at our feet down to the first streets."""
    out = []
    for x, y in zip(*tube_row(PLAN[art]['road'][::-1], 400)):
        q = (int(round(x)), int(round(y)))
        if q not in out:
            out.append(q)
    return out


DRIVE = 25          # the pose in which the car comes round the bend


def car(T, art, p):
    """One car going down to the city: a red tail lamp and the pool of its headlamps on the road in front of it."""
    q = (p - DRIVE) % BEATS
    if q > 13:
        return
    road = way(art)
    k = int(round(q / 13.0 * (len(road) - 1)))
    rim = PLAN[art]['hz'] + 5
    for i, (name, v) in enumerate((('nv_paint_red', 5.6), ('nv_asphalt', 0.6), ('nv_townlight', 8.4), ('nv_townlight', 6.6), ('nv_townlight', 5.0), ('nv_townlight', 4.0))):
        if 0 <= k + i < len(road):
            x, y = road[k + i]
            if 6 < x < N and y > rim and T.isa('nv_duskgravel', 'nv_townlight', 'nv_paint_red', 'nv_asphalt')[y, x] and y < curve(EDGE, x) - 1:
                T.dot(x, y, name, v)


def scene(p, art):
    T, lamps = still(art)
    T = T.copy()
    lights(T, art, lamps, p)
    car(T, art, p)
    mate(T, art, p)
    coyote(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 50)) >= 4.55
    skies = {'dusk': [(y, pk.shade('nv_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
