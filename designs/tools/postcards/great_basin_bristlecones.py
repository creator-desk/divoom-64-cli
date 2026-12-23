"""great-basin-bristlecones: an old bristlecone pine, twisted like wrung cloth, in fresh snow below Wheeler Peak, and a Clark's nutcracker that remembers where it hid a seed; Nevada, on a 64x64 LED panel.

The picture. A bright, still, cold morning with the sun low at the left. In front one great old tree: silver and honey bare wood wound in a spiral, one strip of living bark that climbs round it and feeds the green boughs at the right.
Its needles stand in dense bottle brushes. Two more trees, one half dead and upright, one small and leaning. Behind them the bowl of cliffs below the summit: the sun reaches only the top of the wall, the rest is blue shade.
The trees' shadows lie across the snow to the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The nutcracker sits on the silver branch and looks down, drops to the snow beside the trunk, digs with its strong bill, comes up with a seed it hid in
autumn, looks round, and flies back to the same branch. Its landing shakes the tree: the end of the snow on the low green bough breaks off, falls sparkling through the blue shadow and fills the hole. The bird turns and eats the seed.

How the loop closes. The bird goes and returns by one short path and ends on the spot it left. The hole is filled by the slide, and the fallen heap settles until it is level. The snow on the bough is deep: what is left creeps down
the needles during the last two seconds and hangs over the tip again, as a snow load does in the sun. The seed is eaten; the bird has thousands more.

Facts, from written sources. A bristlecone's root feeds only the wood above it, so an old tree lives on through a narrow strip of bark; the needles stay on for decades and stand round the twig like a bottle brush (National Park Service).
Clark's nutcrackers store pine seeds in late summer and autumn, many of them at the foot of trees, and dig them up in winter and spring (US Forest Service). So in December the bird digs a seed out instead of burying one.
The grove lies on the moraine north-east of the 3982 m summit, so the morning sun comes from the left and the headwall stays in shade.

Scale. About 13 px a metre at the old tree: a trunk of about 0.9 m and 4 to 4.5 m of tree, small for its kind, as they are near the tree line. The nutcracker, 0.3 m, is 12 px with its bill: it is drawn at about two and a half
times the tree's scale, on a branch that reaches towards us, because a bird of 4 px would have no bill.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'great-basin-bristlecones'
FRAMES, SPEED = 48, 200
META = {"title": "Bristlecones in Snow", "category": "nature",
        "description": "Bristlecone pines thousands of years old stand twisted in fresh snow below Wheeler Peak, Nevada. A Clark's nutcracker leaves its silver branch to dig up a seed it hid in autumn. "
                       "#nevada #greatbasin #pixelart"}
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
    # added here: weathered wood gone silver, violet blue in shade
    'nv_silverwood': pk.make_ramp(['#26264E', '#4A4C74', '#7C7E98', '#AFAFB4', '#DAD4C8', '#F8F2E2']),
    'nv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade')   # quarter steps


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

PLAN = {
    True: dict(sky=[(0, 1.6), (10, 3.3), (22, 5.5), (34, 7.9), (40, 8.8)],
               skyline=[(-1, 24), (3, 22.4), (7, 24.6), (12, 26.4), (17, 25), (24, 26), (30, 23), (36, 21.4), (41, 18), (45, 16.8), (49, 12.6), (51.6, 10.6), (53, 10), (55, 11.4), (57.4, 14.8), (60, 15.8), (65, 20)],
               # rock ribs from the back to the front: the top (column, row), the foot (left, middle, right, row)
               spurs=[[(-4, 24), (-6, 42)], [(3, 22), (5, 31), (2, 42)], [(9, 30), (8, 42)], [(17, 25), (15, 34), (16, 42)], [(24, 26), (24, 42)], [(36, 21), (33, 30), (31, 42)], [(45, 16.8), (43, 25), (40, 33), (39, 43)], [(47.4, 26), (45, 34), (45.6, 43)],
                      [(53, 10), (51, 17), (53, 24), (50, 33), (50.6, 43)], [(56, 23), (57.4, 31), (55, 43)], [(60, 15.8), (60, 25), (63, 34), (61, 43)], [(67, 20), (69, 42)]],
               sunline=[(0, 35), (12, 35), (24, 34), (36, 29), (44, 27), (52, 25), (58, 25), (64, 28)],
               foot=[(0, 40.4), (10, 42), (21, 38.4), (30, 41), (40, 43), (52, 41), (58, 42.6), (64, 40)],
               woods=[(2, 5, 3.4), (7, 3, 2.4), (13, 5, 3.6)], woodrow=47.6,
               ground=[(0, 50.4), (12, 49.4), (24, 50), (40, 49.4), (52, 47.6), (64, 48.4)],
               trunk=[(26.6, 62, 9.4), (25.8, 55, 7.0), (28, 47, 6.4), (26.6, 39, 6.0), (22, 31, 5.2), (19, 25, 4.0)],
               roots=[[(22, 55, 3.6), (15, 59, 2.4), (8, 60.6, 1.0)], [(30, 56, 3.6), (37, 59.6, 2.6), (43, 60.4, 1.0)]],
               limbs=[[(20.6, 28, 4.2), (17.4, 20, 3.4), (18.6, 12, 2.5), (16.4, 6, 1.9), (16.6, 2.4, 1.2)],
                      [(26, 37, 4.0), (30.4, 31, 2.8), (31, 24, 1.9), (34, 18, 1.2)], [(29.6, 33, 2.0), (33, 30.6, 1.5), (38, 28.6, 0.9)]],
               perch=[(29, 41, 2.8), (37, 38.4, 2.2), (46, 40, 1.7), (55, 38.4, 1.3), (60, 35, 0.7)],
               snag=[(18.6, 26, 2.0), (14.6, 21.6, 1.4), (13.4, 18.6, 0.9)],
               low=[(31, 50, 1.9), (37, 47.4, 1.4), (42, 48.4, 0.9)],
               heart=[(37, 28.6, 5.6, 2.4), (34, 16.6, 3.6, 2.4)],
               crown=[(34, 31, 9, -10, 1.9, 0), (33, 28.4, 5, 152, 1.7, 1), (34, 29, 12, 5, 2.1, 1), (36, 27, 10, 17, 2.1, 1), (37, 26, 6, 58, 1.8, 0),
                      (33, 18.6, 8, -4, 1.8, 0), (33, 17.4, 5, 176, 1.7, 1), (34, 16.4, 8, 20, 2.0, 1), (33, 15.4, 5, 128, 1.7, 0), (35, 14.6, 5, 62, 1.7, 0)],
               lowheart=[(38, 47.4, 3.6, 1.8)],
               lowgreen=[(34, 49, 6, -30, 1.6, 0), (37, 48.4, 7.4, -12, 1.7, 0), (35, 47.4, 9, 8, 1.9, 0)],
               load=[(35, 46), (36.4, 45), (39, 44.6), (41, 45.6), (43.6, 45.4), (46, 47), (47, 48)],
               far=[dict(trunk=[(8.4, 53, 3.0), (7, 47, 2.3), (8.6, 41, 1.9), (6.6, 34.6, 1.2), (7.4, 30, 0.7)], heart=[(3.6, 42.6, 2.6, 1.8), (12, 39.4, 2.2, 1.5)],
                         green=[(6, 44.4, 6, 184, 1.5, 0), (6, 42.4, 7, 170, 1.6, 1), (5, 41, 4, 130, 1.4, 0), (10, 40.4, 5, -4, 1.5, 0), (10, 39, 5, 26, 1.5, 1)]),
                    dict(trunk=[(57.6, 50, 2.0), (58.8, 46.4, 1.7), (61, 43, 1.3), (60.6, 39.6, 0.6)], heart=[(63, 43.4, 2, 1.4)], green=[(61, 44.4, 5, -6, 1.4, 0), (61, 43.2, 5, 16, 1.4, 1)])],
               drift=[(0, 70), (6, 62), (12, 60.4), (17, 61.6), (22, 60), (29, 61), (34, 59.8), (41, 61.4), (45, 66), (64, 70)],
               shades=[[(30, 57), (40, 53.4), (50, 51.6), (64, 50.8), (64, 55), (57, 58), (51, 61.4), (44, 61.9), (36, 61.9)], [(8, 51.4), (16, 50.6), (24, 50.4), (24, 53), (15, 53)], [(-1, 57), (5, 56), (10, 57), (4, 58.6), (-1, 59)], [(59, 48.4), (64, 48), (64, 49.6)]],
               sunny=[[(58.6, 53.6), (64, 52.4), (64, 55), (60, 56)], [(35, 55), (41, 53.4), (40.4, 55.6), (37, 56.4)]],
               stones=[(1, 1, 57), (0, 54, 62), (1, 49, 63)],
               bird=(47, 37), snow=(45, 59), pit=(44, 59)),
    False: dict(sky=[(0, 2.5), (12, 3.5), (25, 4.4), (27, 4.8), (32, 7.6), (38, 9.2), (47, 9.8)],
                skyline=[(-1, 37), (4, 35), (8, 36.4), (13, 37.6), (18, 36.6), (25, 37), (31, 34.4), (37, 33), (42, 30), (46, 28.6), (51, 24.6), (54, 21.8), (55.6, 21), (57.4, 22.4), (60, 25.4), (62, 26), (65, 29)],
                spurs=[[(-4, 36), (-6, 48)], [(4, 35), (5, 41), (3, 48)], [(13, 37), (12, 48)], [(25, 37), (24, 48)], [(31, 34), (32, 41), (30, 48)], [(42, 30), (40, 38), (37, 48)], [(47, 33), (44, 41), (45, 49)],
                       [(55.6, 21), (53.6, 28), (55, 35), (52, 41), (52.6, 49)], [(58, 32), (59, 39), (57.4, 49)], [(62, 26), (62, 34), (65, 42), (64, 49)], [(68, 28), (70, 48)]],
                sunline=[(0, 44), (12, 44), (24, 42), (32, 35), (38, 33), (44, 32.6), (52, 34), (58, 36), (64, 38)],
                foot=[(0, 46.4), (10, 47.4), (21, 45.6), (30, 47), (40, 48.4), (54, 46.6), (59, 48), (64, 46.4)],
                woods=[(2, 4, 2.8), (17, 3, 2.4)], woodrow=51.6,
                ground=[(0, 54.4), (12, 53.4), (24, 54), (40, 53.4), (52, 52), (64, 52.6)],
                trunk=[(18.6, 66, 9.0), (18, 59, 6.8), (20.4, 52, 6.2), (19, 45, 5.8), (14.6, 38, 4.8), (11.6, 33, 3.8)],
                roots=[[(14, 59, 3.4), (8, 62, 2.2), (2, 63, 1.0)], [(22, 60, 3.4), (28, 62.8, 2.4), (34, 63.4, 1.0)]],
                limbs=[[(13, 36, 4.0), (8.4, 30, 3.2), (5, 22, 2.3), (5.8, 14, 1.8), (4, 8.4, 1.2)],
                       [(19, 43, 3.8), (22.6, 37.6, 2.4), (24, 32, 1.4)], [(22, 41, 2.0), (26, 39.6, 1.4), (30, 38, 0.8)]],
                perch=[(21.6, 46.4, 2.8), (30, 43.8, 2.2), (39, 45.2, 1.7), (48, 43.6, 1.3), (53, 40.4, 0.7)],
                snag=[(8.4, 32.6, 1.9), (4, 29.4, 1.4), (2, 26.6, 0.9)],
                low=[(23, 55, 1.9), (29, 52.4, 1.4), (34, 53.4, 0.9)],
                heart=[(29.4, 37.8, 5, 2.2), (25, 31.4, 2.6, 1.6)],
                crown=[(26, 40, 9, -10, 1.8, 0), (25.4, 37.6, 4, 156, 1.6, 0), (26, 38, 12, 4, 2.0, 1), (28, 36, 9, 16, 2.0, 1), (29, 35, 5, 60, 1.7, 0),
                       (24, 32.4, 7, 2, 1.7, 1), (24.6, 32, 4, 164, 1.5, 0), (25, 31, 5, 40, 1.6, 0)],
                lowheart=[(30, 52.4, 3.4, 1.7)],
                lowgreen=[(26, 54, 6, -30, 1.5, 0), (29, 53.4, 7.4, -12, 1.6, 0), (27, 52.4, 9, 8, 1.8, 0)],
                load=[(27, 51), (28.4, 50), (31, 49.6), (33, 50.6), (35.6, 50.4), (38, 52), (39, 53)],
                far=[dict(trunk=[(58, 56, 2.5), (59.4, 50.6, 2.0), (57.8, 45.4, 1.5), (59.4, 40, 0.8)], heart=[(62.4, 47, 2.2, 1.5), (55, 49.4, 1.8, 1.2)],
                          green=[(60, 48.4, 5, -4, 1.5, 0), (60, 46.6, 5, 14, 1.5, 1), (58, 50, 5, 176, 1.4, 1)]),
                     dict(trunk=[(5.4, 55.4, 1.7), (4.2, 51.6, 1.4), (2, 48.6, 1.1), (2.4, 45.4, 0.5)], heart=[(0.6, 49, 1.6, 1.2)], green=[(3, 49.6, 4, 186, 1.4, 0), (2.4, 48.4, 4, 164, 1.3, 1)])],
                drift=[(0, 70), (3, 65), (8, 63), (13, 63.6), (19, 62.4), (25, 63), (31, 62), (36, 64), (40, 70)],
                shades=[[(22, 60), (32, 57), (42, 55), (64, 54.6), (64, 57.6), (52, 60), (46, 63), (40, 65), (28, 65)], [(60, 55.2), (64, 54.6), (64, 56)]],
                sunny=[[(56, 54), (65, 53), (65, 63), (60, 61), (57, 58)], [(28, 58.4), (34, 56.6), (33, 58.8), (30, 59.6)]],
                stones=[(0, 53, 62), (1, 48, 63)],
                bird=(40, 42), snow=(37, 61), pit=(36, 61)),
}


def tube(pts, per=8):
    """A thick line through (x, row, radius) points: for each pixel how far along it lies (pixels), how far off its middle (1 on the upper or left edge, -1 on the other) and whether it is inside (below 1)."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line[:, :2], axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0, r0), (x1, y1, r1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX + 0.5 - x0) * dx + (YY + 0.5 - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX + 0.5 - x0 - q * dx, YY + 0.5 - y0 - q * dy
        d_ = np.hypot(ex, ey) / np.maximum(r0 + (r1 - r0) * q, 0.3)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, run[k] + q * (run[k + 1] - run[k]), along)
        side = 1 if 0.8 * dy - 0.6 * dx <= 0 else -1                      # which of the two normals looks up and to the left
        off = np.where(new, side * np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


def wrung(T, pts, seed, pitch=34.0, strands=5.0, bark=None, start=0.0, gold=0.4):
    """Bare old wood that has grown in a spiral, like wrung cloth: strands that climb round the trunk, silver and honey, a dark groove between, each lit on the side towards the sun at the left. bark: the strand that still lives."""
    s, u, d = tube(pts)
    on = d < 1
    on |= sum(shifted(on, x, y).astype(int) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3      # no pinhole or notch along its edge
    a = np.arcsin(np.clip(u, -1, 1)) / np.pi
    f = (a + (s + start) / pitch) * strands
    f = f + 0.34 * np.sin(2.3 * f + seed) + 0.25 * (vn(s / 7.0, f, 1.0, seed) - 0.5)
    i = np.floor(f)
    part = f - i
    groove = (shifted(i, -1, 0) != i) & shifted(on, -1, 0) & (np.abs(u) < 0.86) & (strands > 1)
    honey = _hash(i, 0 * i, seed + 9) < gold
    tone = 5.9 + 2.4 * u - 0.9 * u * u + 1.7 * (part - 0.5) + 0.8 * (_hash(i, 0 * i, seed) - 0.5) + 1.2 * (vn(s / 6.0, f * 2.6, 1.0, seed + 2) - 0.5)
    tone = np.where(groove, tone - 3.4, tone)
    T.put(on, 'nv_silverwood', whole(tone, 2))
    T.put(on & (honey | (groove & (u > -0.3) & (strands > 2))), 'nv_deadwood', whole(tone - 0.4 + 0.6 * groove, 2))
    if bark is not None:
        T.put(on & (i == bark), 'nv_bark', whole(np.where(groove, 1.2, 3.5 + 1.2 * u + 1.5 * (_hash(np.floor((s + 2 * part) / 2.3), np.floor(part * 2), seed) - 0.5)), 2))
    return on


def brush(T, x, y, long, angle, r=2.1, snow=0, st=4.0, bend=0.6, seed=0):
    """One bottle brush of needles: a dense ragged roll round a twig, lit above, dark beneath, its tip lighter. angle: degrees up from level, to the right; bend: how the tip lifts."""
    a = np.radians(angle)
    pts = [(x, y, r * 0.8), (x + long * 0.5 * np.cos(a), y - long * 0.5 * np.sin(a), r), (x + long * np.cos(a), y - long * np.sin(a) - bend, r * 0.75)]
    s, u, d = tube(pts)
    rag = 1.0 - 0.34 * _hash(np.floor(s / 1.2), np.sign(u), seed)
    on = d < rag + 0.12
    up = u if abs(angle) < 90 else -u
    comb = ((s * 1.0 + np.abs(u) * 1.6) % 2.4) < 1.0
    T.put(shifted(on, 0, 1) & ~on & T.isa('nv_needle'), 'nv_needle', 0.8)                          # a dark line under it, where it lies over another
    T.put(on, 'nv_needle', whole(st + 1.9 * up + 0.9 * comb - 0.9 * (np.abs(u) < 0.2) + 1.0 * s / long - 0.8, 2))
    if snow:
        lies = ((on & (up > 0.25)) | ((d < 1.45) & (up > 0.8))) & (s > 0.12 * long) & (s < long * (0.72 + 0.2 * _hash(seed, 1, 3)))
        T.put(lies, 'nv_snow', whole(6.6 + 2.0 * (up > 0.7) - 1.0 * (np.cos(a) > 0) * s / long, 4))
    return on


def foliage(T, heart, brushes, seed, st=3.8):
    """A mass of brushes round a dark heart, those listed last in front."""
    for x, y, rx, ry in heart:
        T.put(np.hypot((XX + 0.5 - x) / rx, (YY + 0.5 - y) / ry) < 0.8 + 0.4 * vn(XX / 1.5, YY / 1.5, 1.0, seed), 'nv_needle', whole(1.2 + 1.4 * vn(XX / 1.3, YY / 1.3, 1.0, seed + 1), 2))
    for k, (x, y, long, angle, r, snow) in enumerate(brushes):
        brush(T, x, y, long, angle, r, snow, st + 0.5 * (_hash(k, seed, 4) - 0.5), 0.6, seed + k)


def mountain(T, art):
    """The bowl of cliffs below the summit: spurs of steep grey quartzite, sunlit on the left and blue on the right, snow in the gullies between them, on a few tilted ledges and in fans at the foot."""
    P = PLAN[art]
    y = YY + 0.5
    top = curve(P['skyline'], XX + 0.5)
    on = y >= top
    wob = 2.0 * (_hash(np.floor(YY / 2.0), 0 * YY, 5) - 0.5)
    left, right = np.full((N, N), -99.0), np.full((N, N), 99.0)
    for k, q in enumerate(P['spurs']):
        rows = [r for _, r in q]
        x = np.interp(y, rows, [c for c, _ in q]) + 0.6 * wob * np.sin(k * 2.0 + 1) + 0.7 * (_hash(np.floor(YY / 3.0), k + 0 * YY, 6) - 0.5)
        here = y >= rows[0] - 0.6
        d = XX + 0.5 - x
        left = np.where(here & (d >= 0), np.maximum(left, -d), left)
        right = np.where(here & (d < 0), np.minimum(right, -d), right)
    left = -left
    wide = left + right
    turn = 0.56 * wide
    cut = left - turn                                                     # pixels right of the gully between two spurs
    f = curve(P['foot'], XX + 0.5)
    fall = np.clip((y - top) / np.maximum(f - top, 1), 0, 1)
    lit = cut > 0
    slant = YY + 0.55 * XX + 2.0 * (vn(XX / 5.0, YY / 5.0, 1.0, 7) - 0.5)
    high = curve(P['sunline'], XX + 0.5) + 1.5 * (vn(XX / 3.0, 0 * XX, 1.0, 8) - 0.5) > y                        # the low sun reaches the upper wall only
    block = _hash(np.floor(slant / 3.1), np.floor((XX + 0.5) / 7.0), 75) - 0.5
    grain = vn(XX / 1.3, YY / 2.2, 1.0, 76) - 0.5
    T.put(on, 'nv_grey', whole(np.where(lit, np.where(high, 5.6, 3.0), np.where(high, 2.6, 1.9)) + 1.1 * block + 0.6 * grain, 2))
    T.put(on & lit & high, 'nv_granite', whole(7.4 + 1.3 * block + 0.6 * grain, 2))
    ledge = (slant % 6.2 < 1.0) & (vn(XX / 3.2, YY / 3.0, 1.0, 78) > 0.44)
    gully = np.abs(cut) < 0.35 + 1.5 * fall ** 1.6 + 0.5 * grain
    fan = y > f - 3.2 + 1.6 * np.abs(cut) - 1.2 * grain
    snow = on & (gully | ledge | fan)
    T.put(snow, 'nv_snowshade', whole(np.where(lit, 3.5, 2.9) + (0.0 if art else 0.4) + 0.6 * grain + 0.9 * fall, 4))
    T.put(snow & high & lit, 'nv_snow', whole(7.0 + 0.8 * grain, 4))
    T.put(on & (y - top < 1.0) & (vn(XX / 2.6, 0 * XX, 1.0, 41) > 0.30), 'nv_snow', 8.2)
    drift = vn(XX / 9.0, YY / 2.2, 1.0, 51) - 0.5
    T.put(y >= f + 1.5, 'nv_snowshade', whole((5.4 if art else 7.0) + 1.6 * drift, 4))
    T.put((y >= f + 1.5) & (XX < P['trunk'][2][0]), 'nv_snow', whole((5.0 if art else 7.4) + 1.6 * drift, 4))                             # left of the old tree the sun is on it
    for k, (x, wide_, high) in enumerate(P['woods']):
        for i in range(wide_):
            h = high * (0.55 + 0.75 * _hash(i, k, 81))
            c = np.floor(x + (i - wide_ / 2) * 1.9) + 0.5
            g = P['woodrow'] - 1.2 * _hash(i, k, 83)
            tree = (np.abs(XX + 0.5 - c) < 0.55 + 0.30 * (y - g + h)) & (y > g - h) & (y < P['woodrow'] + 0.6)
            T.put(tree, 'nv_pine', whole(2.0 + 1.2 * (_hash(i, k, 82) - 0.5) + 1.4 * (XX + 0.5 < c), 2))


STONES = [['...SSs...', '.SSSGgdd.', '.GGGGgddd', 'GGGGggddd', 'GGGgggddd'], ['.SSd.', 'GGgdd', 'GGgdd']]


def ground(T, art):
    """Fresh snow in broad swells, cream where they turn to the sun, with a few stones and the long blue shadows of the trees."""
    P = PLAN[art]
    g = curve(P['ground'], XX + 0.5)
    on = YY + 0.5 >= g
    a, b = vn(XX / 15.0, YY / 5.0, 1.0, 3), vn((XX - 2.0) / 15.0, (YY - 0.6) / 5.0, 1.0, 3)
    face = np.clip((a - b) * 9.0, -1, 1)
    T.put(on, 'nv_snow', whole(7.2 + 1.5 * face, 4))
    dark = np.zeros((N, N), bool)
    for q in P['shades']:
        dark |= poly([(x, y + 0.8 * (_hash(k, 1, 91) - 0.5)) for k, (x, y) in enumerate(q)])
    for q in P['sunny']:
        dark &= ~poly(q)
    T.put(on & tidy(dark), 'nv_snow', whole((1.8 if art else 2.2) + 0.5 * face, 4))
    for k, x, foot in P['stones']:
        T.put(((XX - x - 6) / 6.0) ** 2 + ((YY - foot) / 1.3) ** 2 < 1, 'nv_snow', 1.5)
        T.sprite(STONES[k], x, foot, dict(S=('nv_snow', 8.8), s=('nv_snow', 5.0), G=('nv_grey', 5.4), g=('nv_grey', 3.8), d=('nv_grey', 2.0)))
    return on


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'nv_noon', whole(sky_steps(P['sky'], YY), 4))
        mountain(T, art)
        ground(T, art)
        G = T.copy()
        for k, F in enumerate(P['far']):
            wrung(T, F['trunk'], 31 + k, 34, 1.9, gold=0.3)
            low = (np.abs(XX + 0.5 - F['trunk'][0][0]) < 5) & (YY + 0.5 > F['trunk'][0][1] - 1.6 + 0.5 * vn(XX, 0 * XX, 2.0, 95 + k)) & (YY + 0.5 < F['trunk'][0][1] + 3)
            T.put(low, 'nv_snow', G.step)
            foliage(T, F['heart'], F['green'], 41 + 10 * k, 3.0)
        for i, L in enumerate(P['limbs']):
            wrung(T, L, 5 + i, 26, (3.6, 3.6, 2.0)[i], bark=(None, 2, 1)[i], gold=(0.15, 0.4, 0.6)[i])
        for k, L in enumerate(P['roots']):
            wrung(T, L, 21 + k, 44, 1.8, gold=0.35)
        wrung(T, P['snag'], 12, 30, 1.6, gold=0.2)
        wrung(T, P['perch'], 9, 60, 0.9, gold=0.0)
        wrung(T, P['trunk'], 3, 44, 5.4, bark=0)
        wrung(T, P['low'], 14, 30, 1.6, gold=1.0)
        foliage(T, P['heart'], P['crown'], 61)
        foliage(T, P['lowheart'], P['lowgreen'], 81)
        d = curve(P['drift'], XX + 0.5)                                    # fresh snow has blown in over the roots
        lies = (YY + 0.5 >= d) & ~T.isa('nv_grey')
        T.put(lies, 'nv_snow', G.step)
        T.put(lies & (YY + 0.5 < d + 1), 'nv_snow', whole(np.where(XX < P['trunk'][0][0] + 2, 8.6, 2.6), 4))
        _STILL[art] = T
    return _STILL[art]


# ---- the nutcracker: 30-33 cm of pale grey bird, black wings with a white patch, black tail with white edges, a long black bill

# drawn facing left; g grey, G lit grey, W nearly white, s grey in shade, d black, D black in the light, w the wing's white patch and the tail's edge, b bill (two rows deep at its root), k eye, l leg, c the seed at the bill's tip
BIRD = {
    'rest': ['....GGgg....',
             '...GGkGgg...',
             'bbbWGGggg...',
             'c.bWGGgdD...',
             '....GGgddD..',
             '.....GggddD.',
             '......gswwdd',
             '......l.l.ww'],
    'look': ['............',
             '....GGgg....',
             '...GkGggg...',
             '..bWGGgdD...',
             '.bbWGGgddD..',
             'b....GggddD.',
             'c.....gswwdd',
             '......l.l.ww'],
    'round': ['....GGgg....',
              '....GGkGg...',
              '....gGGWbbb.',
              '....GGgWb.c.',
              '....GGgddD..',
              '.....GggddD.',
              '......gswwdd',
              '......l.l.ww'],
    'crouch': ['.............',
               '.............',
               '....GGgg.....',
               '...GGkgggd...',
               'bbbWGGgggddD.',
               'c.bWGGgsddDd.',
               '......gswwddw',
               '......l.l...w'],
    'up': ['..........dD..',
           '........dddD..',
           '.......ddddd..',
           '...GGg.dddd...',
           '..GGkggddww...',
           'bbbWGGgggwwdd.',
           'c.bWGGgggs.dww',
           '.....ggs......'],
    'glide': ['...GGg........',
              '..GGkgggg.....',
              'bbbWGGgggdddDD',
              'c.bWGggddddddd',
              '......ggwwwd..',
              '.......ss.ddd.',
              '...........ww.'],
    'flare': ['.......ddD..',
              '...GGg.dddD.',
              '..GGkggdddd.',
              'bbbWGGggdww.',
              'c.bWGGgggw..',
              '.....GGgsd..',
              '.....l.lsdd.',
              '....l.l..ww.'],
    'dig': ['........dd..',
            '......DddWw.',
            '....gDddw...',
            '..GGgdddw...',
            '.GGGgggs....',
            '.GkGg.l.l...',
            '.bWG..l.l...',
            'bb..........'],
    'dug': ['........dd..',
            '......DddWw.',
            '....gDddw...',
            '...GgdddW...',
            '..GGgggs....',
            '.GGGg.l.l...',
            '.GkG..l.l...',
            '.bWG........'],
}
BIRD_INK = dict(g=('nv_nutcracker', 6.6), G=('nv_nutcracker', 8.0), W=('nv_nutcracker', 9.4), s=('nv_nutcracker', 4.8), d=('nv_nutcracker', 0.7), D=('nv_nutcracker', 2.4), w=('nv_nutcracker', 9.6), b=('nv_nutcracker', 0.2), k=('nv_nutcracker', 0.0), l=('nv_nutcracker', 1.6))
# pose by pose: the drawing, pixels from the perch (right, down) or from the snow, where it is, which way it faces (1: left, as drawn; -1: right), a seed in the bill
B, S = 'bird', 'snow'
FLY = {p: ('rest', B, 0, 0, 1, 0) for p in range(BEATS)}
FLY.update({3: ('look', B, 0, 0, 1, 0), 4: ('look', B, 0, 0, 1, 0), 5: ('crouch', B, -1, 0, 1, 0), 6: ('up', B, -1, 3, 1, 0), 7: ('glide', B, -2, 10, 1, 0), 8: ('flare', S, 0, -4, 1, 0), 9: ('rest', S, 0, 0, 1, 0), 10: ('look', S, 0, 0, 1, 0),
            11: ('dig', S, 0, 0, 1, 0), 12: ('dug', S, 0, 0, 1, 0), 13: ('dig', S, 0, 0, 1, 0), 14: ('dug', S, 0, 0, 1, 0), 15: ('rest', S, 0, 0, 1, 1), 16: ('round', S, 0, 0, 1, 1), 17: ('round', S, 0, 0, 1, 1), 18: ('crouch', S, 1, 0, -1, 1),
            19: ('up', S, 3, -7, -1, 1), 20: ('up', B, 1, 6, -1, 1), 21: ('flare', B, 1, 0, -1, 1), 22: ('rest', B, 0, 0, -1, 1), 23: ('look', B, 0, 0, -1, 1), 24: ('round', B, 0, 0, -1, 1), 25: ('rest', B, 0, 0, 1, 1), 26: ('look', B, 0, 0, 1, 2), 27: ('rest', B, 0, 0, 1, 0),
            28: ('look', B, 0, 0, 1, 0)})


def bird(T, art, p):
    P = PLAN[art]
    kind, where, dx, dy, face, seed_ = FLY[p]
    rows = BIRD[kind]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    x, foot = P[where][0] + dx, P[where][1] + dy
    T.sprite(rows, x, foot, dict(BIRD_INK, c=('nv_deadwood', 5.6)) if seed_ == 1 else BIRD_INK, face < 0)


def load(T, art, p):
    """The deep snow on the low green branch. As the bird lands its outer end breaks off; the rest creeps down the needles and hangs over the tip again."""
    P = PLAN[art]
    q = np.array(P['load'], float)
    end = {22: 0.55, 23: 0.52, 24: 0.52, 25: 0.56, 26: 0.62, 27: 0.70, 28: 0.78, 29: 0.86, 30: 0.92, 31: 0.96}.get(p, 1.0)
    x0, x1 = q[0, 0], q[-1, 0]
    u = (XX + 0.5 - x0) / (x1 - x0)
    y = YY + 0.5 - np.interp(XX + 0.5, q[:, 0], q[:, 1]) - 0.9 * np.clip((u - end + 0.14) / 0.14, 0, 1) * (end < 1)
    on = (u >= 0) & (u <= end) & (y >= 0) & (y < np.where(u > 0.86, 1, 2.0) + 1.3 * _hash(np.floor(XX / 2.0), 0 * XX, 66))
    T.put(on, 'nv_snow', whole(np.where(y < 1, 8.8, np.where(y < 2, 6.4, 3.0)) - 1.0 * u, 4))


# what falls: poses since the slide began -> clumps (right of the tip, rows below it) with their size
FALL = {22: [(-2, 2, 2), (-4, 1.4, 2), (-1, 4, 1)], 23: [(-2, 7, 2), (-4, 5, 1), (0, 4, 0), (-3, 9, 1), (-5, 8, 0)], 24: [(-1, 11, 1), (-4, 9, 0), (0, 7, 0), (-3, 12, 1), (1, 10, 0), (-2, 4, 0)], 25: [(1, 9, 0), (-4, 11, 0), (-1, 7, 0), (2, 12, 0)],
        26: [(2, 10, 0), (-3, 9, 0), (0, 12, 0)], 27: [(3, 12, 0), (-4, 12, 0)]}


def fall(T, art, p):
    P = PLAN[art]
    x, y = P['load'][-1]
    for i, (dx, dy, size) in enumerate(FALL.get(p, [])):
        for ax, ay, st in (((0, 0, 9.4),), ((0, 0, 9), (1, 0, 7), (0, 1, 6)), ((0, 0, 8.6), (1, 0, 9.4), (0, 1, 6.4), (1, 1, 5), (-1, 1, 6), (2, 1, 5)))[size]:
            T.dot(x + dx + ax, y + dy + ay, 'nv_snow', st)


def pit(T, art, p):
    """The hole the bird digs, with its little heap of thrown snow; the slide fills it."""
    x, y = PLAN[art]['pit']
    deep = {11: 1, 12: 2, 13: 2, 24: 2, 25: 1}.get(p, 3 if 14 <= p <= 23 else 0)
    if deep:
        for i in range(-deep, deep - 1):
            T.dot(x - 1 + i, y + 1, 'nv_snowshade', 0.6)
            T.dot(x - 1 + i, y + 2, 'nv_snow', 3.2)
        if deep > 1:
            T.dot(x - 2, y + 2, 'nv_snowshade', 1.0)
            for dx, dy, st in ((-5, 0, 4.4), (-6, 1, 4.0), (-5, 1, 3.4), (-7, 1, 3.4)):
                T.dot(x + dx, y + dy, 'nv_snow', st)
    if p in (12, 14):                                                     # snow flicked aside
        for dx, dy, st in ((-3, -2, 6.5), (-5, -1, 5.5), (-4, -3, 5)) if p == 12 else ((-4, -2, 6.5), (-2, -3, 5.5), (-6, 0, 5)):
            T.dot(x + dx, y + dy, 'nv_snow', st)
    if 24 <= p <= 31 or p < 2:                                           # what fell lies soft and bright, and settles into the shade
        t = {24: 5.0, 25: 5.6, 26: 5.0, 27: 4.4, 28: 3.8, 29: 3.2, 30: 2.7, 31: 2.3, 0: 2.0, 1: 1.8}[p]
        heap = np.hypot((XX + 0.5 - x) / 4.4, (YY + 0.5 - y - 1.4) / 1.4) < 1
        T.put(heap & T.isa('nv_snow'), 'nv_snow', np.maximum(T.step, whole(t, 4)))


def scene(p, art):
    T = still(art).copy()
    pit(T, art, p)
    load(T, art, p)
    fall(T, art, p)
    bird(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_noon', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'noon': [(y, pk.shade('nv_noon', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
