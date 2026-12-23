"""sand-harbor-tahoe: smooth granite boulders in glass-clear water, snow on the peaks across the lake, a kayaker and a merganser; Nevada, on a 64x64 LED panel.

The picture. A still December morning on the east shore of Lake Tahoe, looking west from a rock at the water's edge with the low sun behind our left shoulder. Pale-gold boulders stand in the water with cracks, lichen, a little snow and a
dark band at the waterline; their lower halves show through it, turned teal and bent by the surface, among stones on pale sand under a soft net of light. Further out the water goes from turquoise to cold blue under the snowy
range. A pine leans in at the left. The merganser is a female: rust head with a ragged crest, white chin, grey back, slim red bill.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The kayaker rests the paddle and watches the merganser, which peers under the surface twice, leaps and dives. She passes below the kayak as a pale streaming
shape with bubbles behind her, comes up on the other side by the big boulder and shakes the water off. The kayaker turns to follow her, smiles, and backs the kayak half behind the boulder to give her room; she swims home across the
front, and the kayaker paddles out again.

How the loop closes. Both go out and come home over the same water, in full view or half behind a boulder that is there all the time. Nothing leaves by the panel's edge. The net of light and the bend of the sunken outlines
travel round a small closed circle once a loop.

The face. The far shore lies on row 36, the peaks stand low under the date and rise at the sides, and the dark text pair lies on a plain pale morning sky. Kayak, boulders and bird keep their size.

Facts, from written sources. Common mergansers winter on large lakes, dive with a small leap from the surface, swim under water with their feet alone and mostly stay down under 30 seconds. Sand Harbor is known for its large granite boulders
in clear shallows and for paddling among them.

Scale. The eye is about two metres above the lake. At the kayak a metre is 9 px: the big boulder shows about 2.8 m above the water, the kayaker's seat to bobble 12 rows, the kayak 34 px (3.8 m, seen a little from the front). The bird is
nearer, 13 px, about half as large again as life.

Added to the series' ramps: nv_clear (clear water over sand, far to near), nv_sunken (granite under water), nv_goldgranite (granite in low sun). Helpers: `boulder`, `sunken`, `net`, `waver`, `range_`, `pine_in`, `kayak`, `merganser`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sand-harbor-tahoe'
FRAMES, SPEED = 48, 200
META = {"title": "Sand Harbor", "category": "nature",
        "description": "A still December morning on the Nevada side of Lake Tahoe: smooth granite boulders in glass-clear water, snow on the peaks across, and a kayaker watching a merganser dive and swim right under the boat. "
                       "#nevada #laketahoe #pixelart"}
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
    # clear water over sand, from far to near (added): cold deep blue (0-1), blue teal (2-3), turquoise (4-5), aqua (6-7), sunlit sand under a hand of water (9-10)
    'nv_clear': pk.make_ramp(['#123068', '#17609A', '#2496B0', '#58BEBC', '#A2DAC6', '#EEF0D0']),
    # granite under clear water (added)
    'nv_sunken': pk.make_ramp(['#123A5C', '#1E5C74', '#3C8488', '#74AC9C', '#B2CEAE', '#E6EAC8']),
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
    # granite in low morning sun (added): blue violet in shade, warm grey, pale gold
    'nv_goldgranite': pk.make_ramp(['#343A62', '#5A5E80', '#8C8690', '#C0AC94', '#E6D0A6', '#FFF2D2']),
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
})
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_clear', 'nv_sunken', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade')   # quarter steps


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
# far: the row where the lake meets the far shore; peaks: the skyline, (column, row); home: the kayak at rest (its stern's column, its waterline's row); bird: the merganser's home column and water row, the row it
# swims home on and the row it seems to pass at under water; rocks: see `boulder`; sunk: stones on the bed (x, row, half width, half height, step)
PLAN = {
    True: dict(sky=[(0, 1.6), (7, 3.0), (13, 5.4), (20, 7.0)], far=25,
               peaks=[(0, 15), (4, 14), (9, 17), (14, 15.4), (19, 12.6), (22, 13.6), (26, 11.4), (29, 9.4), (31, 10.4), (34, 13.4), (37, 12.4), (41, 15.2), (45, 12.4), (48, 9.6), (51, 7.4), (53, 8.4), (56, 11.6), (59, 10.8), (64, 13.6)],
               home=(16, 43), bird=(48, 52, 54, 55), shade=9),
    False: dict(sky=[(0, 1.8), (12, 2.3), (25, 3.9), (34, 6.6)], far=36,
                peaks=[(0, 26), (4, 24.6), (8, 27), (13, 30), (18, 28.4), (21, 29.4), (26, 27.4), (29, 26.6), (33, 29), (37, 30.6), (42, 28.4), (45, 27.4), (49, 30), (54, 26.6), (57, 23.4), (59, 22), (61, 23.6), (64, 25.4)],
                home=(16, 50), bird=(48, 58, 60, 60), shade=7),
}
TURN = 2 * np.pi / BEATS
# the sides of the art's peaks that the sun does not reach, each hung from its summit along a crooked ridge
SHADE = [[(4, 13.6), (5, 16.6), (4, 19), (6, 23), (12.6, 23), (10.6, 19), (9, 16.6)], [(19, 12), (18.8, 15), (20, 17), (18, 19.6), (18.6, 23), (26.4, 23), (25.4, 18.4), (24, 15.6), (22.4, 13)],
         [(29.4, 8.8), (29, 12), (30.4, 14.4), (28.4, 17), (29.4, 19.6), (27.8, 23), (42, 23), (40, 19), (38, 16), (37, 11.6), (31, 9.4)], [(44.6, 12), (45.8, 14.6), (44.8, 16.6), (46.6, 19), (48.8, 18), (47.4, 15), (47, 12.6)],
         [(51.2, 6.8), (51, 10.4), (52.2, 13), (50.2, 16), (51.2, 18.8), (49.6, 23), (60, 23), (59, 18.6), (57.4, 14.6), (56.8, 11), (53, 7.4)], [(59.6, 10), (61.4, 13.6), (60.6, 16.6), (63, 20), (62.4, 23), (70, 23), (70, 12)]]


def range_(T, art):
    """The peaks across the lake: snow in low sun from behind our left shoulder, blue on the sides turned away, rock along the ribs, dark forest at the foot."""
    P = PLAN[art]
    top = curve(P['peaks'], XX + 0.5)
    down = YY + 0.5 - top
    lean = XX + 0.75 * down
    near = curve(P['peaks'], lean - 1.0) - curve(P['peaks'], lean + 1.0)                          # rising to the right: a face turned to the left
    face = np.where(near > 0.0, 1.0, -1.0)
    if art:
        face = np.where(np.any([poly(q) for q in SHADE], axis=0), -1.0, 1.0)
    on = (down >= 0) & (YY < P['far'])
    T.put(on, 'nv_snowshade', whole(np.where(face > 0, 7.8, 4.8 if art else 4.4) - 0.10 * down + (0.7 if art else 0.6) * (vn(XX / 2.2 + 0.4 * YY, YY / 1.6, 1.0, 21) - 0.5), 2))
    lit = on & (face > 0) & (down < 9)
    T.put(lit, 'nv_snow', whole(6.4 - 0.22 * down + 1.0 * (vn(XX / 2.0, YY / 1.6, 1.0, 22) - 0.5), 2))
    high = P['far'] - top
    rib = on & (down > 1.6) & (vn((XX + 0.6 * face * down) / 1.6, YY / 2.6, 1.0, 26) > (0.77 if art else 0.8)) & (down < 0.75 * high)
    T.put(rib, 'nv_range', whole(np.where(face > 0, 5.0, 3.4), 2))
    wood = P['far'] - (2.4 if art else 1.4) - 1.7 * vn(XX / 3.2, 0 * XX, 1.0, 27) - 1.0 * (high > 11)
    T.put(on & (YY + 0.5 >= wood), 'nv_range', whole(3.2 + 1.0 * (vn(XX / 1.7, YY / 1.3, 1.0, 28) - 0.5) - 0.3 * (YY - wood), 2))


def deep(art):
    """The water's step on `nv_clear` before any light plays on it: cold blue far out, turquoise nearer, pale over the sand at our feet."""
    f = PLAN[art]['far']
    s = [(f, 1.9), (f + 3, 1.3), (f + 7, 1.7), (f + 11, 2.7), (f + 15, 3.8), (f + 21, 4.7), (64, 5.4)] if art else [(f, 1.9), (f + 2, 1.4), (f + 5, 1.9), (f + 8, 2.9), (f + 11, 3.7), (f + 16, 4.5), (64, 5.0)]
    return np.interp(YY + 1.8 * (vn(XX / 9.0, YY / 1.5, 1.0, 33) - 0.5), [a for a, _ in s], [b for _, b in s])


def net(art, p, scale=1.0):
    """The net of light on the bed: the seams between soft cells, carried round a small circle once a loop, 0 to 1."""
    f = PLAN[art]['far'] + (15 if art else 13)
    z = 26.0 / np.maximum(YY - f + 16.0, 9.0)                                  # how far off, in the bed's own measure
    x, y = (XX - 30) * z * 0.62, z * 24.0
    a = TURN * p
    u = vn((x + 1.5 * np.cos(a)) / 3.9, (y + 1.1 * np.sin(a)) / 3.0, 1.0, 41)
    w = vn((x - 1.3 * np.cos(a) + 20) / 5.2, (y + 1.0 * np.sin(a) + 9) / 3.8, 1.0, 42)
    k = np.abs(u + 0.8 * w - 0.9)
    return np.clip(1.25 - k / 0.115, 0, 1) * np.clip((YY - f) / 7.0, 0, 1) * scale


def waver(p, y):
    """How far a thing under water is pushed aside at row y: the surface bends it a little, one slow turn a loop."""
    return 0.9 * np.sin(y * 0.95 + TURN * p) + 0.5 * np.sin(y * 0.47 + 1.7 - TURN * p)


# the boulders. top: the outline above the water from its left foot over the top to its right foot; under: the outline of what shows through the water, from the right foot down and back to the left; line: the water's
# row; ridge: the edge between the face that takes the sun and the one that does not, from the top down; planes: flat faces (corners, how much lighter); cracks; lichen: (x, row, half width, half height, ramp, step)
ROCKS = {
    True: [dict(line=33, top=[(42.6, 33), (43, 31), (44.8, 29.4), (47, 28.8), (49.4, 29.4), (52, 31), (52, 33)], under=[(52, 33), (51.6, 34.6), (48, 35.4), (43.6, 34.8), (42.6, 33)],
                ridge=[(47.4, 28), (47.8, 31), (47, 33)], planes=[], cracks=[], lichen=[], seed=5),
           dict(line=38, top=[(50, 38), (50.4, 34), (51.4, 29.6), (53.6, 26), (57, 23.6), (61, 22.8), (66, 23.4), (70, 38)], under=[(70, 38), (70, 44), (62, 44.6), (55, 43.6), (51.2, 41.4), (50, 38)],
                ridge=[(59, 22), (60.6, 26), (59.4, 30), (61, 34), (60, 39)], planes=[([(51, 40), (52, 31), (55.6, 30), (56, 40)], -1.0)], cracks=[[(55.4, 25.4), (55.8, 29), (54.8, 32), (55.4, 35)], [(60, 27.6), (63, 28.6), (66, 28.2)]],
                lichen=[(65, 30.6, 1.5, 1.4, 'nv_granite', 3.4), (62.6, 32.6, 1.6, 1.0, 'nv_granite', 2.0)], seed=6, snow=1.7, since=57, to=64),
           dict(line=46, top=[(-6, 46), (-6, 21), (0, 20.6), (4, 21.6), (7.4, 23.6), (9.6, 26.8), (11, 28.6), (13.4, 30), (15.2, 33), (16, 37), (15.8, 41), (14.6, 46)],
                under=[(14.6, 46), (15.6, 49), (15, 52.6), (12, 56), (7, 58), (-6, 59), (-6, 46)],
                ridge=[(7, 20), (8.6, 26), (7.2, 31), (9.4, 36), (8, 41), (9, 47)], planes=[([(-1, 42.5), (3, 41), (5, 37.6), (8, 35), (8, 47), (-6, 47)], -1.2), ([(-2, 24), (4, 22.6), (6, 25), (1, 27.6)], 0.9)],
                cracks=[[(10.6, 28.8), (8.6, 31), (7.6, 34.6), (4.6, 37), (3, 40.4), (-1, 42)], [(9, 38), (11.6, 40), (12, 43)]],
                lichen=[(0.4, 35.6, 1.4, 1.0, 'nv_drygrass', 4.6), (12.6, 36, 1.9, 2.4, 'nv_granite', 3.0)], seed=7, snow=2.0, to=8)],
    False: [dict(line=45, top=[(51, 45), (51.4, 41.4), (52.8, 37.6), (55.4, 34.6), (59, 33), (66, 33.4), (70, 45)], under=[(70, 45), (70, 49.6), (62, 50), (55, 49), (52, 47.4), (51, 45)],
                 ridge=[(59.4, 32), (60.8, 36), (59.8, 40), (60.8, 46)], planes=[([(51, 46), (52.6, 40), (55.6, 39.4), (56, 46)], -1.0)], cracks=[[(56, 35.4), (56.4, 38), (55.4, 40.4), (56, 43)], [(60.4, 38), (63, 38.8), (66, 38.4)]],
                 lichen=[(58.4, 41.6, 1.3, 1.0, 'nv_granite', 4.0)], seed=6, snow=1.7, since=57, to=64),
            dict(line=52, top=[(-6, 52), (-6, 30), (0, 29.8), (4, 30.6), (7.2, 32.4), (9.2, 35), (10.8, 36.6), (13, 38), (14.6, 41), (15.2, 44.6), (15, 48), (14, 52)],
                 under=[(14, 52), (14.8, 54.6), (14, 57.6), (11, 60.6), (6, 62.4), (-6, 63), (-6, 52)],
                 ridge=[(7, 29), (8.4, 35), (7, 39), (9, 44), (8, 48), (8.6, 53)], planes=[([(-1, 49), (3, 47.6), (5, 44.6), (8, 42.2), (8, 53), (-6, 53)], -1.2), ([(-2, 33), (4, 31.6), (6, 33.6), (1, 36)], 0.9)],
                 cracks=[[(10.4, 36.8), (8.4, 38.6), (7.4, 41.8), (4.6, 44), (3, 47), (-1, 48.6)], [(9, 45), (11.4, 46.6), (12, 49)]],
                 lichen=[(0.4, 42, 1.4, 1.0, 'nv_drygrass', 4.6), (12.2, 43.4, 1.9, 2.0, 'nv_granite', 3.0)], seed=7, snow=2.0, to=8)],
}
# stones lying on the bed: (column, row, half width, half height, step)
STONES = {True: [(26, 57.6, 4.6, 2.2, 4.0), (32.4, 60.6, 2.4, 1.3, 5.2), (20.6, 61.6, 2.6, 1.6, 4.6), (57, 60.6, 7.4, 3.6, 3.6), (47.4, 62.4, 2.4, 1.3, 5.0), (44, 57, 1.8, 0.9, 4.6), (62, 53, 2.6, 1.2, 3.6)],
          False: [(26, 60.6, 4.2, 1.9, 4.0), (33, 62.4, 2.2, 1.1, 5.0), (58.6, 62, 6.4, 2.8, 3.6), (46, 61, 1.8, 0.9, 4.6), (61.6, 56, 2.2, 1.0, 3.6)]}


def grain(seed_):
    return vn(XX / 2.0, YY / 2.0, 1.0, seed_) - 0.5


def dry(R):
    """The dry part of a boulder as a mask."""
    return poly(R['top']) & (YY < R['line'])


def boulder(T, R, art):
    """A boulder above the water: a sunlit side and a shaded one with a worn edge between them, flat faces, cracks, lichen, and the dark band the water leaves."""
    on = dry(R)
    xs = np.interp(YY + 0.5, [r for _, r in R['ridge']], [x for x, _ in R['ridge']])
    out = np.interp(XX + 0.5, *zip(*[(x + 1e-6 * i, r) for i, (x, r) in enumerate(R['top'])]))
    lid = np.clip(1 - (YY + 0.5 - out) / 5.0, 0, 1)                           # the top faces the sky
    lit = XX + 0.5 < xs
    st = np.where(lit, 6.7 + 1.0 * lid - 0.05 * (YY - out), 3.7 + 1.9 * lid - 0.10 * np.clip(XX - xs, 0, 9))
    st = st - 1.2 * np.exp(-((XX + 0.5 - xs) / 1.3) ** 2) * lit
    for pts, by in R['planes']:
        st = st + by * poly(pts)
    T.put(on, 'nv_goldgranite', whole(st + 0.9 * grain(R['seed']) + 0.5 * (vn(XX / 6.0, YY / 4.0, 1.0, R['seed'] + 9) - 0.5), 2))
    for x, r, a, b, ramp, s in R['lichen']:
        T.put(on & (np.hypot((XX - x) / a, (YY - r) / b) < 0.7 + 0.7 * vn(XX, YY, 1.6, 77)) & (_hash(XX, YY, 83) > 0.38), ramp, s)
    for c in R['cracks']:
        for i in range(len(c) - 1):
            (x0, y0), (x1, y1) = c[i], c[i + 1]
            n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
            for j in range(n + 1):
                x, y = int(x0 + (x1 - x0) * j / n), int(y0 + (y1 - y0) * j / n)
                if 0 <= x < N and on[y, x]:
                    T.dot(x, y, 'nv_goldgranite', 2.4 if XX[y, x] < xs[y, x] else 1.4)
    cap = on & (YY + 0.5 - out < R.get('snow', 0) * (0.5 + vn(XX / 2.6, 0 * XX, 1.0, R['seed'] + 30))) & (XX < R.get('to', 0)) & (XX >= R.get('since', 0))
    T.put(cap, 'nv_snow', whole(6.6 - 1.8 * (YY - out) + 1.0 * lit, 2))
    wet = on & (YY >= R['line'] - (2 if R['line'] > 40 else 1))
    T.lift(wet, -2.6)


def sunken(T, R, p, art):
    """The part under the surface: the same stone, turned teal, its outline bent by the water, the light net faint on it."""
    q = waver(p, YY)
    X = XX + q
    pts, on = R['under'], np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY + 0.5) != (yj > YY + 0.5)) & (X + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    on &= YY >= R['line']
    low = max(r for _, r in pts)
    xs = R['ridge'][-1][0] + 0.2 * (YY - R['line'])
    d = (YY - R['line']) / (low - R['line'])
    # its soft shade on the sand
    T.lift(shifted(on, 2, 1) & ~on & (YY >= R['line']), -1.1)
    T.put(on, 'nv_sunken', whole(np.where(X < xs, 5.6, 3.4) - 1.3 * d + 0.9 * grain(R['seed'] + 1), 2))


def stones(T, art, p):
    for i, (x, r, a, b, s) in enumerate(STONES[art]):
        X = XX + 0.7 * waver(p, YY)
        e = np.hypot((X - x) / a, (YY - r) / b) + 0.22 * (vn(XX, YY, 2.0, 50 + i) - 0.5)
        T.lift((np.hypot((X - x - 1.4) / a, (YY - r - 0.9) / b) < 1) & (e >= 1), -1.2)
        on = e < 1
        T.put(on, 'nv_sunken', whole(s + 1.5 * np.clip(-(X - x) / a - 0.8 * (YY - r) / b, -1, 1) + 0.6 * grain(51 + i), 2))


def surface(T, art, p):
    """The surface itself: a thin bright line where each boulder meets it, a soft reflection far out, two or three long slow glints."""
    P = PLAN[art]
    f = P['far']
    # the peaks' light on the still water far out, in long level pieces
    a = vn(XX / 7.0, YY * 3.1, 1.0, 61)
    T.put((YY >= f) & (YY < f + 7) & (a > 0.60 + 0.03 * (YY - f)), 'nv_range', whole(5.6 - 0.45 * (YY - f), 2))
    T.put((YY == f), 'nv_snowshade', whole(4.6 + 1.6 * (vn(XX / 5.0, 0 * YY, 1.0, 63) - 0.5), 2))


def waterlines(T, art):
    for R in ROCKS[art]:
        on = dry(R)
        r = R['line']
        cols = np.nonzero(on[r - 1])[0]
        for x in range(cols.min() - 1, cols.max() + 2):
            T.dot(x, r, 'nv_foam', (3.4, 6.6, 7.4, 5.0)[int(4 * _hash((x + 1) // 2, 3, R['seed']))])


# ---- the pine that leans in at the left, with a little snow
BOUGHS = {True: [(1.2, 0, 11, 1), (3, 5, 12, 2), (0.5, 9, 9, 3), (-1, 14, 7.6, 4)],
          False: [(0, 2, 8.4, 1), (0, 8, 9.4, 2), (0, 14, 8.4, 3), (0, 20, 6.4, 4)]}


def pine_in(T, art):
    lean = [(-2, 30), (0.4, 18), (2.4, 8), (4.4, -2)] if art else [(-2, 38), (-0.4, 24), (1.0, 10), (2.2, -2)]
    for y in range(0, 30 if art else 38):
        x = np.interp(-y, [-r for _, r in lean], [q for q, _ in lean])
        for d in range(3):
            T.dot(np.floor(x) + d, y, 'nv_bark', (5.6, 4.0, 2.4)[d] + 1.2 * (_hash(d, y // 2, 81) - 0.5))
    for x0, r0, long_, s in BOUGHS[art]:
        for i in range(int(long_ * 2.2)):
            q = i / (long_ * 2.2)
            x, y = x0 + long_ * q, r0 + 2.6 * q * q + 1.0 * np.sin(4.2 * q + s)
            deepn = 1.2 + 2.3 * np.sin(np.pi * min(1, 0.25 + 0.75 * q)) * (0.7 + 0.6 * _hash(i, 0, 82 + s))
            for d in range(int(round(deepn)) + 1):
                T.dot(x + 0.5 * d, y + d, 'nv_pine', (5.4, 3.8, 2.4, 1.6)[min(d, 3)] + 1.0 * (_hash(i, d, 83 + s) - 0.5))
            if vn(i / 4.0, 3.0 * s, 1.0, 84) > 0.5 and 0.1 < q < 0.93:
                T.dot(x, y - 1, 'nv_snow', 6.6)
                T.dot(x + 0.5, y, 'nv_snow', 4.0)


# ---- the kayak and its paddler

KAYAK = ['................................RR',
         'RR............cccccc.....RRRRRRRr',
         'rRRRRRRRRRRRRckkkkkkcRRRRRRRrrrr.',
         '.rrrrrrrrrrrrrccccccrrwwwwrrrrr..',
         '...ddddddddddddddddddddddddd.....']
HULL = dict(R=('nv_paint_red', 6.6), r=('nv_paint_red', 5.0), d=('nv_paint_red', 2.8), c=('nv_paint_red', 3.2), k=('nv_steel', 1.0), w=('nv_paint_cream', 7.6))
# heads: m hat, M its band, p bobble, k hair, s skin, S shade, e eye, n nose, l lip
HEADS = {
    'right': ['..pp..', '.mmmm.', 'mmmmmm', 'MMMMMM', 'kksss.', 'kkses.', 'kksssn', '.kssS.'],
    'down': ['.pp...', '.mmmm.', 'mmmmmm', 'MMMMMM', 'kksss.', 'kksss.', 'kksesn', '.kssS.'],
    'smile': ['..pp..', '.mmmm.', 'mmmmmm', 'MMMMMM', 'kksss.', 'kkses.', 'kkcssn', '.kslS.'],
}
FACE = dict(p=('nv_cloth_white', 8.0), m=('nv_cloth_teal', 7.4), M=('nv_cloth_teal', 5.6), k=('nv_hair', 1.2), s=('nv_skin', 6.0), S=('nv_skin', 4.8), e=('nv_hair', 0.0), n=('nv_skin', 6.8), c=('nv_coral', 6.6), l=('nv_skin', 3.4))
BODY = ['..vsSvV..',
        '.jvvvvVj.',
        'jjvvvvVjj',
        'jjbbbbbjj',
        '..vvvvV..']
VEST = dict(s=('nv_skin', 5.0), S=('nv_skin', 4.4), v=('nv_paint_yellow', 6.4), V=('nv_paint_yellow', 4.6), b=('nv_steel', 2.4), j=('nv_cloth_plum', 3.6))

# pose by pose: how far the kayak has backed towards the boulder, the head (drawing, 1 looking right or -1 left), the paddle
SIT = {p: (0, 'right', 1, 'rest') for p in range(BEATS)}
SIT.update({8: (0, 'down', 1, 'rest'), 9: (0, 'down', 1, 'rest'), 10: (0, 'down', 1, 'rest'), 11: (0, 'down', -1, 'rest'), 12: (0, 'down', -1, 'rest'), 13: (0, 'right', -1, 'rest'), 14: (0, 'right', -1, 'rest'), 15: (0, 'smile', -1, 'rest'),
            16: (0, 'smile', -1, 'rest'), 17: (0, 'smile', -1, 'rest'), 18: (0, 'smile', -1, 'lift'), 19: (1, 'smile', -1, 'back'), 20: (4, 'smile', -1, 'back'), 21: (7, 'down', -1, 'fore'), 22: (9, 'down', 1, 'lift'), 23: (10, 'smile', 1, 'rest'), 24: (10, 'smile', 1, 'rest'),
            25: (10, 'smile', 1, 'lift'), 26: (9, 'smile', 1, 'fore'), 27: (7, 'smile', 1, 'back'), 28: (4, 'right', 1, 'lift'), 29: (2, 'right', 1, 'rest'), 30: (1, 'right', 1, 'rest')})
# the paddle: from its low blade to its high end, columns and rows from the middle of the lap
PADDLE = {'rest': ((-7, 2.0), (12, -1.8)), 'lift': ((-9, 0.6), (12, -5.4)), 'back': ((-9, 4.4), (9, -8.0)), 'fore': ((12, 4.0), (-8, -7.4))}


def line(T, a, b, ramp, step):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) + 0.5)
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, ramp, step)


def kayak(T, art, p):
    back, head, way, blade = SIT[p]
    x, row = PLAN[art]['home'][0] - back, PLAN[art]['home'][1]
    T.sprite(KAYAK, x, row - 1, HULL)
    for i in range(3, 29):                                                    # the bright line at the hull
        T.dot(x + i, row, 'nv_foam', 6.0 if _hash((i + x) // 4, 1, 91) > 0.35 else 4.0)
    mx, my = x + 16, row - 4                                                  # the middle of the lap
    low, high = PADDLE[blade]
    low, high = (mx + low[0], my + low[1]), (mx + high[0], my + high[1])
    T.sprite(BODY, mx - 5, my, VEST)
    T.sprite(HEADS[head], mx - 3 + (way < 0), my - 5, FACE, way < 0)
    at = lambda q: (low[0] + (high[0] - low[0]) * q, low[1] + (high[1] - low[1]) * q)      # noqa: E731
    line(T, low, high, 'nv_steel', 6.4)
    for (u, v), out in ((low, -1 if low[0] < high[0] else 1), (high, 1 if low[0] < high[0] else -1)):
        for d in range(4):
            for w in range(2):
                T.dot(u + out * d, v + w, 'nv_paint_yellow', 7.4 - 2.0 * w)
    for q, side in ((0.28, -4), (0.6, 3)):
        line(T, (mx + side, my - 2), at(q), 'nv_cloth_plum', 4.6)
        T.dot(*at(q), 'nv_cloth_plum', 6.6)


def kayak_shade(T, art, p):
    """The kayak's shadow sliding over the bed below it."""
    x, row = PLAN[art]['home'][0] - SIT[p][0], PLAN[art]['home'][1] + PLAN[art]['shade']
    X = XX + 1.2 * waver(p, YY)
    on = (np.hypot((X - x - 21) / 15.5, (YY - row) / 2.1) < 1) | (np.hypot((X - x - 21) / 4.0, (YY - row + 1.6) / 2.2) < 1)
    T.lift(on & T.isa('nv_clear', 'nv_sunken'), -1.7)


# ---- the merganser: a female, rust head with a ragged crest, white chin and breast, slate back, slim red bill
SWIM = ['.........aaa...',
        '.......aaaaea..',
        '........aaaarBB',
        '.......a.aww...',
        'gg...gggGwwl...',
        '.gGGGGGGGGwl...',
        '..GgggwwGGll...']
PEER = ['...............',
        '...............',
        '.........aaaa..',
        '.......aaaaea..',
        'gg...gggGwaarr.',
        '.gGGGGGGGGwwarB',
        '..GgggwwGGll...']
LEAP = ['....gGGg.......',
        '...gGGGGGg.....',
        '..gGGGwGGwwa...',
        'gggGGw...waaa..',
        '.g........aaar.',
        '...........aarB',
        '...............']
TAIL = ['...............',
        '...............',
        '......gg.......',
        '......gGg......',
        '.....fgGGg.....',
        '.....fgGGGg....',
        '.....GGGwwG....']
TURNS = ['....aaa........',
         '...aeaaa.......',
         '.Brraaaaa......',
         '...wwaa..a.....',
         '..lwwwGGGGg....',
         '..lwwGGGGGGg...',
         '...llGGwwGg....']
SHAKE = [['........aaa....',
          '......aaaaea...',
          '....gg.aaaarBB.',
          '...gGGgaaww....',
          'gg.gGGGGwwwl...',
          'gGGGGGGGGwwl...',
          '..GgggwwGGll...'],
         ['.......aaaa....',
          '..g..aaaaea....',
          '.gGg..aaaarBB..',
          '.gGGGgaaww.....',
          'gggGGGGGwwwl...',
          '.gGGGGGGGwwl...',
          '..GgggwwGGll...']]
DIVE = [['..............aaa...',
         'f....ggggg...aaaea..',
         '.f.gGGGGGGgwwwaaarrB',
         '..gGGGGGGGGGwwww....',
         '.f.glllllllww.......',
         'f...................'],
        ['....................',
         '.....gggg.....aaa...',
         '.f.gGGGGGGgwwaaaea..',
         'fffGGGGGGGGGwwaaarrB',
         '..f.glllllllwww.....',
         '....................']]
COAT = dict(a=('nv_merganser', 4.0), e=('nv_hair', 0.0), r=('nv_paint_red', 5.4), B=('nv_paint_red', 4.6), w=('nv_cloth_white', 8.4), l=('nv_foam', 5.0), g=('nv_steel', 5.6), G=('nv_steel', 4.2), f=('nv_paint_red', 5.6))
WETCOAT = dict(a=('nv_copper', 5.2), e=('nv_hair', 1.0), r=('nv_copper', 6.0), B=('nv_paint_red', 5.6), w=('nv_foam', 8.0), l=('nv_foam', 5.4), g=('nv_foam', 4.6), G=('nv_foam', 3.0), f=('nv_copper', 6.4))
# pose by pose: columns from home, which way it faces, the drawing, how far from the home row (0) to the row it swims back on (1)
GO = {p: (0, -1, 'swim', 0) for p in range(BEATS)}
GO.update({4: (0, -1, 'peer', 0), 5: (0, -1, 'swim', 0), 6: (-1, -1, 'peer', 0), 7: (-3, -1, 'leap', 0), 8: (-5, -1, 'tail', 0),
           9: (-12, -1, 'dive0', 0), 10: (-19, -1, 'dive1', 0), 11: (-26, -1, 'dive0', 0), 12: (-33, -1, 'dive1', 0), 13: (-39, -1, 'dive0', 0), 14: (-44, -1, 'dive1', 0.6),
           15: (-46, -1, 'swim', 1), 16: (-46, -1, 'shake0', 1), 17: (-46, -1, 'shake1', 1), 18: (-46, -1, 'shake0', 1), 19: (-46, -1, 'swim', 1), 20: (-45, 1, 'turn', 1)})
for _i, _p in enumerate(range(21, 30)):
    GO[_p] = (-42 + round(41 * _i / 8), 1, 'swim', 1 - max(0, _i - 5) / 3)
GO[30] = (0, -1, 'turn', 0)
DRAWN = dict(swim=SWIM, peer=PEER, leap=LEAP, tail=TAIL, turn=TURNS, shake0=SHAKE[0], shake1=SHAKE[1], dive0=DIVE[0], dive1=DIVE[1])


def merganser(T, art, p):
    away, way, kind, low = GO[p]
    x0, r0, r1, bed = PLAN[art]['bird']
    x, row = x0 + away, int(round(r0 + (r1 - r0) * low))
    rows = DRAWN[kind]
    if kind.startswith('dive'):
        sh = np.hypot((XX - x - 11) / 7.5, (YY - bed - 4) / 1.2) < 1                # its small shadow on the sand
        T.lift(sh & T.isa('nv_clear', 'nv_sunken'), -1.3)
        T.sprite(rows, x, bed + (0, 0, 1, 0, 0, -1)[p - 9], WETCOAT, way < 0)
        for i in range(5):                                                    # silver bubbles streaming back
            T.dot(x + 20 + 2.6 * i, bed - 3 - i * 0.7 - (i + p) % 2, 'nv_foam', 8.4 - 0.8 * i)
        return
    flip = way < 0 if kind != 'turn' else way > 0 and False
    T.sprite(rows, x, row - 1, COAT, flip)
    for i in range(-1, 16):                                                   # the water it sits in
        if kind in ('swim', 'peer', 'turn') or kind.startswith('shake'):
            if 1 <= i <= 12:
                T.dot(x + i, row, 'nv_foam', 5.6 if (i + p) % 5 else 7.6)


def rings(T, art, p):
    """Rings that open where the bird goes down and where it comes up, and the small wake of its swim home."""
    x0, r0, r1, _ = PLAN[art]['bird']
    for p0, cx, cy in ((7, x0 + 2, r0), (15, x0 - 39, r1)):
        a = p - p0
        if 0 < a < 6:
            e = np.hypot((XX - cx) / (4.0 + 2.6 * a), (YY - cy) / (1.0 + 0.62 * a))
            T.lift((np.abs(e - 1) < 0.45 / (1.0 + 0.62 * a)) & T.isa('nv_clear', 'nv_sunken'), 2.6 - 0.4 * a)
    if p == 8:
        for dx, dy, s in ((-3, 3, 8.6), (6, 4, 7.4), (4, 6, 8.4), (8, 2, 7.0), (-4, 1, 7.0)):
            T.dot(x0 + 2 + dx, r0 - dy, 'nv_foam', s)
    if p in (15, 16, 17, 18):
        for dx, dy, s in {15: ((-2, 4, 8.6), (3, 2, 7.6), (12, 3, 8.4), (15, 6, 7.0)), 16: ((-3, 5, 8.6), (13, 7, 7.6), (15, 4, 8.0)), 17: ((-4, 3, 7.6), (12, 8, 8.6), (16, 3, 7.0)), 18: ((-2, 2, 7.4), (14, 2, 7.4))}[p]:
            T.dot(x0 - 46 + dx, r1 - dy, 'nv_foam', s)


_STILL = {}


def still(art):
    """What never moves: sky, peaks, pine, and the boulders' dry halves (as a painting and the mask that lies over the rest)."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nv_morning', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        range_(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    T = still(art).copy()
    wet = YY >= P['far']
    T.put(wet, 'nv_clear', whole(deep(art), 4))
    stones(T, art, p)
    for R in ROCKS[art]:
        sunken(T, R, p, art)
    T.lift(wet & T.isa('nv_clear'), whole(1.5 * net(art, p), 4))
    T.lift(wet & T.isa('nv_sunken'), whole(1.2 * net(art, p), 4))
    kayak_shade(T, art, p)
    surface(T, art, p)
    rings(T, art, p)
    pine_in(T, art)
    for R in ROCKS[art][:-1]:
        boulder(T, R, art)
    under = GO[p][2].startswith('dive')
    if under:
        merganser(T, art, p)
    kayak(T, art, p)
    boulder(T, ROCKS[art][-1], art)
    waterlines(T, art)
    if not under:
        merganser(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_morning', i / 10))) for t in TEXT for i in range(17, 101)) >= 4.55
    skies = {'morning': [(y, pk.shade('nv_morning', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
