"""mount-charleston-snow: a family finishes a snowman in deep snow among tall pines on Mount Charleston, the hot desert valley far below in haze; Nevada, on a 64x64 LED panel.

The picture. Two worlds. We stand in a bright clearing on the mountain's shoulder, between the plated trunk of a ponderosa at the left and a snowy white fir at the right. Past the lip of the snow a dark spur and the tops of the forest
fall away, and far below lies the valley: straw at its far edge, rose nearer, with a pale dry lake and small bare violet ranges standing in it like islands. The snow keeps to blue and cream, the desert to straw, rose and violet.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The smallest child, up on the bank, stretches and sets a straw sun hat on the snowman while the grown-up steadies its head. The bough above lets go its load.
Whump: the hat hops off and lands on the child, the head tips, slides off the shoulder and plops down askew, still smiling. The carrot pops out, flies over
the snowman and sticks in the snow by the smallest, who tugs it free. The head rolls on down the clearing to the older child, who
stops it with both hands and rolls it back, growing, to the grown-up, who lifts it on again. New eyes, a new smile, the carrot, and off comes the hat for another try.

How the loop closes. The head that falls is the head that is rolled and lifted. The older child walks back to the same place. The hat goes from the snowman to the child's head and from there to the snowman. The boughs higher up shed a
little snow onto the bare bough, which fills from the trunk outwards until it is as heavy as before, and loose snow fills the ball's track.

The face. The clock and date stand on plain deep blue sky between the two trees with the light text pair; the valley lies in a band just below, and the family has the lower half. The horizon is the only thing that differs from the art,
where the valley is about twice as deep. The bough that lets go hangs below row 28.

Facts, from written sources. Charleston Peak stands 3,632 m high. Ponderosa pine and white fir grow on its middle slopes, with families out in the snow of the upper canyons at about 2,600 m in winter; from the mountain's desert overlook a wide
valley can be seen far below, often in haze, framed by the Sheep and Las Vegas ranges. The dry lake is of the kind that lies in these valleys, not a portrait of one.

Scale. 16 px a metre in the clearing: the grown-up 28 rows with a hat, the older child 19, the smallest 16, the snowman 26 with its feet a little nearer to us.

Helpers: `near_to` and `limb` (round sleeves, legs and coats lit from the left), `person` (a skeleton with a lettered head: lean, crouch, steps, hands placed on the panel), `ball` (a snowball that turns, squashes and wears a face), `fir`,
`needles`, `valley`, `groove`, `sun_hat`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-charleston-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Snow above the Desert", "category": "nature",
        "description": "A family builds a snowman among snowy pines on Mount Charleston, Nevada, high above a wide desert valley in warm haze. The smallest child tops it with a sun hat, a bough lets go its load of snow, and the head rolls off to be built again. "
                       "#nevada #snow #pixelart"}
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
    # ---- added for this picture: the hot valley far below, straw and rose under haze; its small bare ranges; coal; carrot
    'nv_valley': pk.make_ramp(['#5E4A7C', '#8E6A8A', '#BA8A8C', '#D8AC90', '#EACAA2', '#F8E8C8']),
    'nv_island': pk.make_ramp(['#3A3A78', '#5A5090', '#806A9C', '#A8869E', '#CCA8A0', '#EACCB2']),
    'nv_carrot': pk.make_ramp(['#5A2038', '#9A3A2E', '#DC6426', '#F88C34', '#FFB868', '#FFE2B0']),
    'nv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade', 'nv_valley', 'nv_island')   # quarter steps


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


# ---- the plan of each version. The clearing and the people are the same in both; the face has a lower horizon.

# far: the row where the desert ends; bough: rows the loaded bough is raised by; fir: the pine at the right (column, foot, rows high, widest reach);
# isles: the bare ranges in the valley (middle, foot row, half width, height, seed), far to near; lake: the dry lake (middle, row, half width, half height)
PLAN = {
    True: dict(sky=[(0, 1.4), (6, 2.6), (11, 4.8), (15, 7.6), (18, 9.0)], far=16, bough=5, fir=(60, 48, 45, 9.0),
               isles=[(8, 19.6, 13, 3.4, 3), (31, 19.0, 12, 2.8, 5), (52, 19.8, 14, 4.2, 9), (45, 25.2, 8, 3.6, 12), (17, 26.6, 7, 3.4, 14), (52, 34.0, 9, 5.0, 17), (12, 36, 8, 4.2, 21)],
               snow=4.8, lake=(33, 30.0, 8.5, 1.5)),
    False: dict(sky=[(0, 1.6), (12, 2.6), (25, 4.3), (28, 7.0), (31, 9.0)], far=29, bough=0, fir=(61, 48, 41, 7.4),
                isles=[(10, 32.2, 13, 2.8, 3), (30, 31.6, 11, 2.4, 5), (50, 32.4, 14, 3.4, 9), (50, 38.6, 7, 3.4, 12), (11, 38.4, 6, 2.6, 14)],
                snow=5.4, lake=(43, 35.4, 5.5, 1.0)),
}
LIP = [(0, 47), (5, 46), (12, 46), (22, 44.4), (32, 43.4), (42, 44), (52, 45.6), (64, 48)]                 # where our snow ends and the air begins
BANK = [(0, 50), (4, 50.6), (9, 52.4), (13, 55), (17, 58.4), (21, 63), (24, 66)]                          # the bank round the old pine, on which the smallest stands


def near_to(pts, r0, r1=None):
    """A rounded limb through (x, row) points: which pixels lie in it, and the direction (nx, ny) in which each leans away from its middle, -1 to 1."""
    r1 = r0 if r1 is None else r1
    best, nx, ny = np.full((N, N), 9.0), np.zeros((N, N)), np.zeros((N, N))
    n = len(pts) - 1
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        dx, dy = bx - ax, by - ay
        q = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        r = r0 + (r1 - r0) * (i + q) / n
        ex, ey = (XX - ax - q * dx) / r, (YY - ay - q * dy) / r
        d = np.hypot(ex, ey)
        new = d < best
        best, nx, ny = np.where(new, d, best), np.where(new, ex, nx), np.where(new, ey, ny)
    return best <= 1.0, nx, ny


def limb(T, pts, r0, r1, ramp, step, over=None, soft=1.3):
    """Cloth round a limb, lit from the upper left. Over the mask `over` it gets a darker edge, so that a sleeve shows on its own coat."""
    if over is not None:
        edge, _, _ = near_to(pts, r0 + 0.9, (r1 if r1 else r0) + 0.9)
        T.put(edge & over, ramp, step - 1.9)
    on, nx, ny = near_to(pts, r0, r1)
    lit = -(0.8 * nx + 0.6 * ny)
    T.put(on, ramp, step + soft * np.where(lit > 0.3, 1, np.where(lit < -0.35, -1, 0)))
    return on


# ---- what never moves

def valley(T, art):
    """The desert far below, in warm haze: pale at the far edge, rose and tan nearer, bare ranges standing in it like islands, a dry lake."""
    P = PLAN[art]
    top, deep = P['far'], 44.0 - P['far']
    v = np.clip((YY - top) / deep, 0, 1)
    fan = vn(XX / 11.0, YY / 2.2, 1.0, 31) - 0.5
    T.put(YY >= top, 'nv_valley', 7.6 - 3.4 * v ** 0.8 + 2.0 * fan)
    x, y, a, b = P['lake']
    r = np.hypot((XX - x + 0.8 * (YY - y)) / a, (YY - y) / b) + 0.35 * (vn(XX, YY * 2, 3.0, 8) - 0.5)
    T.put(r < 1.0, 'nv_valley', 9.0)
    T.put((r < 1.0) & (YY > y + b * 0.45), 'nv_valley', 8.0)
    for x, foot, half, high, seed in P['isles']:
        near = np.clip((foot - top) / deep, 0, 1)
        u = (XX - x) / half
        crest = foot - high * np.clip(1 - np.abs(u) ** 1.5, 0, 1) * (0.55 + 0.8 * vn(XX, 0 * XX, 2.6 + 1.6 * near, seed))
        on = (YY > crest - 0.5) & (YY <= foot) & (np.abs(u) < 1)
        slope = vn(XX + 0.7 * (YY - foot), 0 * XX, 1.7 + near, seed + 40) - vn(XX + 0.7 * (YY - foot) + 1.0, 0 * XX, 1.7 + near, seed + 40)
        lit = np.where(slope > 0.06, 1.0, np.where(slope < -0.06, -1.0, 0.0))
        T.put(on, 'nv_island', 5.4 - 2.0 * near + lit * (0.5 + 1.2 * near) + 1.3 * np.clip((YY - foot + 1.4) / 1.4, 0, 1))


def snow(T, on, seed_, base, light):
    """Snow in the sun: broad soft swells, cream where they face left, blue behind."""
    a = vn(XX / 17.0, YY / 5.5, 1.0, seed_) - vn((XX - 2.4) / 17.0, (YY - 0.8) / 5.5, 1.0, seed_)
    T.put(on, 'nv_snow', base + light * np.clip(a * 7.0, -1, 1))


def fir(T, x, foot, tall, reach_, seed_, snowy=0.9, dark=-0.6):
    """A mountain fir under snow: boughs left and right by turns, unlike in length, each a lumpy cushion of snow on a ragged dark underside."""
    top = foot - tall
    T.put((np.abs(XX - x) <= 0.6) & (YY >= top) & (YY <= foot), 'nv_bark', 1.8)
    T.put((np.abs(XX - x) < 0.55 * reach_ * np.clip((YY - top - 1) / tall, 0, 1) + 0.4) & (YY > top) & (YY < foot - 2), 'nv_pine', 1.5 - dark)
    y, side, i = top + 1.0, -1, 0
    while y < foot - 2.5:
        t = (y - top) / tall
        long = 1.0 + reach_ * t ** (0.75 if tall > 20 else 0.45) * (0.62 + 0.55 * float(_hash(i, 3, seed_)))
        drop = 0.32 + 0.3 * float(_hash(i, 5, seed_))
        for d in range(int(round(long)) + 1):
            r = y + drop * d + 0.03 * d * d
            q = x + side * d
            for z in (1, 2, 3):
                if z < 3 or (d + i) % 3:
                    T.dot(q, r + z, 'nv_pine', (3.0 if side < 0 else 2.0) - 0.5 * z + (0.9 if (d + z) % 3 == 0 else 0) - dark)
            if float(vn(np.array(d * 1.0), np.array(i * 7.0), 2.4, seed_)) < snowy and d < long:
                T.dot(q, r, 'nv_snow', 7.2 if side < 0 else 4.2)
                if t > 0.3 and 0 < d < long - 1:
                    T.dot(q, r + 1, 'nv_snow', 5.2 if side < 0 else 3.0)
        y += (1.6 + 2.1 * t) * (0.8 + 0.5 * float(_hash(i, 9, seed_)))
        side, i = -side, i + 1
    T.dot(x, top, 'nv_snow', 6.6)


def needles(T, pts, r, seed_, load=1.0, lit=3.4):
    """A bough of the old pine: long needles in tufts along a line, `load` rows of snow lying on top."""
    on, nx, ny = near_to(pts, r, r * 0.75)
    comb = vn(XX + 0.6 * YY, YY * 0.8, 1.7, seed_)
    ragged = on & ~((np.hypot(nx, ny) > 0.66) & (comb > 0.56))
    T.put(ragged, 'nv_pine', lit - 1.3 * ny + 1.5 * (comb - 0.5))
    if load > 0:
        a, b = min(q[0] for q in pts), max(q[0] for q in pts)
        lay = curve(pts, XX) - r * 0.55
        lump = load * (0.75 + 0.6 * vn(XX, 0 * XX, 3.6, seed_ + 2)) * np.clip(np.minimum(XX - a + 1.2, b - XX + 1.0) / 2.6, 0, 1)
        cap = (XX >= a - 0.5) & (XX <= b + 0.5) & (YY <= lay + 0.4) & (YY > lay - lump)
        T.put(cap, 'nv_snow', np.where(YY <= lay - lump + 1.0, 8.4, 5.4))
    return ragged


def old_pine(T, art):
    """The near ponderosa at the left: plated bark, orange in the sun, and the short upper boughs that stay clear of the clock."""
    x = 2.0 + 0.6 * np.sin(YY / 9.0)
    half = 2.1 + 0.035 * np.clip(YY - 20, 0, 40)
    on = (np.abs(XX - x) <= half) & (YY <= curve(BANK, XX) + 1)
    plate = vn(XX * 1.5 + 0.2 * YY, YY * 0.42, 1.5, 6)
    T.put(on, 'nv_copper', 2.6 + 2.4 * plate - 1.0 * (XX - x) / half)
    T.put(on & (vn(XX * 1.3, YY * 0.5, 1.4, 11) > 0.70), 'nv_bark', 1.6)
    if art:
        needles(T, [(3, 4), (8, 4.6), (13, 6.6)], 2.4, 2, 1.6)
        needles(T, [(3, 14), (7, 14.4), (12, 16.4), (15, 18)], 2.5, 4, 1.8)
    else:
        needles(T, [(2, 5), (6, 5.6), (8, 6.8)], 2.2, 2, 1.6)
        needles(T, [(2, 17), (6, 17.8), (8, 19)], 2.2, 4, 1.8)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'nv_noon', sky_steps(P['sky'], YY))
    valley(T, art)
    # below the lip the mountain falls away: a spur with junipers, then the tops of the forest on the slope under us
    spur = YY > curve([(24, 47), (31, 43.4), (36, 42.2), (41, 40.4), (45, 40.0), (50, 41.2), (57, 40.2), (64, 38)], XX) + 1.2 * (vn(XX, 0 * XX, 2.2, 3) - 0.5)
    spur &= YY < curve(LIP, XX) + 2
    T.put(spur, 'nv_island', 3.2 + 1.6 * (vn(XX + YY, YY, 2.6, 13) - 0.5))
    T.put(spur & (vn(XX, YY, 1.5, 17) > 0.62), 'nv_pine', 3.4)
    for x, foot, tall, seed_ in ((39, 51, 9, 3), (43, 52, 13, 7), (47, 51, 9, 8), (51, 53, 12, 5)):
        fir(T, x, foot, tall, 3.2, seed_, 0.6, -1.2)
    ground = YY > curve(LIP, XX) - 0.5
    snow(T, ground, 4, P['snow'], 1.3)
    T.put(ground & (YY < curve(LIP, XX) + 0.6), 'nv_snow', 7.6)
    low = T.copy()
    fir(T, *P['fir'], 23)
    under = YY >= 48
    T.step[under], T.name[under] = low.step[under], low.name[under]
    T.put((np.hypot((XX - P['fir'][0]) / 9.0, (YY - 48.6) / 1.9) < 1) & ground & (T.name == T.index('nv_snow')), 'nv_snow', 3.0)
    bank = YY > curve(BANK, XX)
    old_pine(T, art)
    snow(T, bank, 9, PLAN[art]['snow'] + 0.4, 1.0)
    T.put(bank & (YY < curve(BANK, XX) + 1.0), 'nv_snow', 7.8)
    _STILL[art] = T
    return T


# ---- the story, pose by pose (32 poses a loop)

def track(table, p, wrap=BEATS):
    """Values between hand-set poses: {pose: tuple}."""
    ks = sorted(table)
    return tuple(float(np.interp(p, ks, [table[k][i] for k in ks])) for i in range(len(table[ks[0]])))


MAN = 20.0                                                               # the snowman's column
# the snowman's head: column, row of its middle, size, turn in degrees (clockwise), squash
HEAD_AT = {0: (20, 40.4, 4.2, 0, 0), 6: (20, 40.6, 4.2, 0, 0.12), 7: (23.4, 41.2, 4.2, 16, 0), 8: (27.6, 45, 4.2, 30, 0), 9: (30, 51.4, 4.2, 44, 0), 10: (32, 57.4, 4.2, 38, 0.22), 11: (32.4, 57, 4.2, 26, 0.05),
           12: (36.4, 57.4, 3.9, 130, 0), 13: (41.4, 57.5, 3.7, 220, 0), 14: (45, 57.5, 3.7, 300, 0), 15: (46, 57.5, 3.7, 330, 0), 16: (46, 57.5, 3.7, 330, 0),
           17: (44, 57.4, 3.8, 295, 0), 18: (41.6, 57.3, 3.9, 250, 0), 19: (39.2, 57.2, 4.0, 205, 0), 20: (36.8, 57.1, 4.1, 160, 0), 21: (34.4, 57.0, 4.2, 115, 0), 22: (32, 56.8, 4.3, 70, 0),
           23: (32, 56.8, 4.3, 70, 0), 24: (31, 52, 4.3, 70, 0), 25: (28.4, 44, 4.3, 70, 0), 26: (23, 39.4, 4.3, 70, 0), 27: (20, 40.4, 4.2, 70, 0), 31: (20, 40.4, 4.2, 70, 0)}
LOAD = {0: 3.0, 4: 3.0, 5: 0.0, 16: 0.0, 31: 2.9}                       # rows of snow on the loaded bough
SAG = {0: 0.0, 3: 0.0, 4: 0.8, 5: -1.0, 6: 0.4, 7: -0.6, 8: 0.0}


def ball(T, x, y, r, turn=0.0, squash=0.0, face=(), clods=True):
    """A ball of packed snow lit from the upper left; dents turn with it. face: which of 'eyes', 'mouth', 'nose' it wears."""
    rx, ry = r * (1 + squash), r * (1 - squash)
    ex, ey = (XX - x) / rx, (YY - y) / ry
    on = np.hypot(ex, ey) <= 1.03
    d = np.hypot(ex + 0.34, ey + 0.38)                                   # how far from the brightest place
    T.put(on, 'nv_snow', np.where(d < 0.72, 9.2, np.where(d < 1.08, 8.0, np.where(d < 1.33, 5.4, 2.8))))
    a = np.deg2rad(turn)
    at = lambda u, w: (x + (u * np.cos(a) - w * np.sin(a)) * (1 + squash), y + (u * np.sin(a) + w * np.cos(a)) * (1 - squash))      # noqa: E731  a place on the ball, turned with it
    if clods:
        for u, w in ((-0.5, -0.45), (0.45, 0.35), (-0.2, 0.6), (0.5, -0.4)):
            q, z = at(u * r, w * r)
            if 0 <= round(q) < N and 0 <= round(z) < N and on[int(round(z)), int(round(q))]:
                T.lift((XX == round(q)) & (np.abs(YY - round(z)) < 1) & on, -1.8)
    if 'eyes' in face:
        for u, w in ((-1.6, -1.1), (1.5, -1.1)):
            T.dot(*at(u, w), 'nv_hair', 0.4)
    if 'mouth' in face:
        for u, w in ((-2.0, 1.4), (-0.9, 2.3), (0.4, 2.4), (1.6, 1.6)):
            T.dot(*at(u, w), 'nv_hair', 1.6)
    if 'nose' in face:
        for u, w, s in ((0.2, 0.4, 4.6), (-0.8, 0.4, 5.8), (-1.8, 0.6, 6.4), (-2.8, 1.0, 5.6)):
            T.dot(*at(u, w), 'nv_carrot', s)
    return on


HAT = ['...yyyyy...',
       '..yYYyyyo..',
       '..rrrrrrR..',
       'YYyyyyyyyoo',
       '.y.......o.']
STRAW = dict(y=('nv_paint_yellow', 5.2), Y=('nv_paint_yellow', 6.8), o=('nv_paint_yellow', 3.8), r=('nv_cloth_red', 5.4), R=('nv_cloth_red', 4.0))


def sun_hat(T, x, y, turn=0.0):
    """The snowman's straw sun hat, the middle of its brim at (x, y)."""
    a = np.deg2rad(turn)
    u = (XX - x) * np.cos(a) + (YY - y) * np.sin(a)
    w = -(XX - x) * np.sin(a) + (YY - y) * np.cos(a)
    i, j = np.round(u + 5).astype(int), np.round(w + 3).astype(int)
    for r, c in zip(*np.nonzero((i >= 0) & (i < 11) & (j >= 0) & (j < 5))):
        ch = HAT[j[r, c]][i[r, c]]
        if ch in STRAW and (turn == 0 or j[r, c] < 4):
            T.dot(c, r, *STRAW[ch])


# ---- the people: heads as letters, facing right

HEADS = {
    # deep brown skin, short black hair under a plum knitted hat
    'big': {'on': ['...pP....',
                   '..pPPpP..',
                   '.qpPpPpP.',
                   '.qPqPqPq.',
                   '.hhSslll.',
                   '.hhsslel.',
                   '.hEsscllN',
                   '..Ssssmm.',
                   '..SSssll.',
                   '...SSs...'],
            'glad': ['...pP....',
                     '..pPPpP..',
                     '.qpPpPpP.',
                     '.qPqPqPq.',
                     '.hhSslll.',
                     '.hhsslel.',
                     '.hEsssllN',
                     '..SsswwM.',
                     '..SSsMll.',
                     '...SSs...']},
    # fair skin, a copper plait under a yellow hat
    'mid': {'on': ['...yY...',
                   '..yYYy..',
                   '.oyYyYy.',
                   '.oYoYoY.',
                   '.hhslls.',
                   '.hhslel.',
                   'hhEsssln',
                   'hh.ssms.',
                   '.h.SSs..'],
            'glad': ['...yY...',
                     '..yYYy..',
                     '.oyYyYy.',
                     '.oYoYoY.',
                     '.hhslls.',
                     '.hhslel.',
                     'hhEsssln',
                     'hh.sswM.',
                     '.h.SSs..']},
    # brown skin, black curls
    'wee': {'on': ['.hihhh..',
                   'hhhhihh.',
                   'hihhhhh.',
                   'hhhsssl.',
                   'hhEssel.',
                   '.hsscssn',
                   '..Sssmm.',
                   '...SS...'],
            'glad': ['.hihhh..',
                     'hhhhihh.',
                     'hihhhhh.',
                     'hhhsssl.',
                     'hhEssel.',
                     '.hsssssn',
                     '..SswMs.',
                     '...SS...']},
}
INK = {
    'big': dict(p=('nv_cloth_plum', 4.6), P=('nv_cloth_plum', 6.4), q=('nv_cloth_plum', 3.2), h=('nv_hair', 0.4), s=('nv_skin', 2.8), l=('nv_skin', 3.7), S=('nv_skin', 1.8), E=('nv_skin', 2.2), N=('nv_skin', 4.0), c=('nv_skin', 2.5),
                e=('nv_hair', 0.0), m=('nv_skin', 2.0), M=('nv_skin', 0.4), w=('nv_cloth_white', 7.4)),
    'mid': dict(y=('nv_cloth_yellow', 5.0), Y=('nv_cloth_yellow', 6.6), o=('nv_cloth_yellow', 3.8), h=('nv_copper', 3.4), s=('nv_skin', 7.8), l=('nv_skin', 8.4), S=('nv_skin', 6.4), E=('nv_skin', 6.6), n=('nv_skin', 8.0),
                e=('nv_hair', 0.6), m=('nv_pink', 3.6), M=('nv_cloth_red', 2.0), w=('nv_cloth_white', 9.0)),
    'wee': dict(h=('nv_hair', 0.6), i=('nv_hair', 2.6), s=('nv_skin', 4.6), l=('nv_skin', 5.4), S=('nv_skin', 3.4), E=('nv_skin', 3.6), n=('nv_skin', 5.6), c=('nv_skin', 4.0),
                e=('nv_hair', 0.0), m=('nv_skin', 3.0), M=('nv_skin', 0.8), w=('nv_cloth_white', 8.4)),
}
# legs, body and head of each in pixels: hip height, back length, half width of coat, arm, sprite's neck column
BUILD = {'big': dict(hip=9.5, back=8.6, wide=3.7, arm=10.5, leg=1.9, sleeve=1.5, neck=4, coat=('nv_cloth_teal', 4.6), trousers=('nv_denim', 3.0), boot=('nv_bark', 1.6), mitt=('nv_paint_yellow', 4.8)),
         'mid': dict(hip=5.6, back=5.2, wide=3.0, arm=7.4, leg=1.6, sleeve=1.25, neck=4, coat=('nv_cloth_green', 5.4), trousers=('nv_cloth_plum', 3.2), boot=('nv_bark', 2.0), mitt=('nv_cloth_red', 5.2)),
         'wee': dict(hip=4.4, back=4.4, wide=2.8, arm=6.6, leg=1.5, sleeve=1.2, neck=4, coat=('nv_cloth_red', 5.4), trousers=('nv_denim', 4.0), boot=('nv_bark', 2.0), mitt=('nv_cloth_teal', 5.4))}


def bend(a, b, long, way):
    """The elbow (or knee) between two ends of a limb `long` in all; way: 1 or -1, the side it bends to (elbows also hang)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = max(np.hypot(dx, dy), 0.01)
    out = 0.5 * np.sqrt(max(long * long - d * d, 0.0))
    m = (a[0] + dx / 2, a[1] + dy / 2)
    return max(((m[0] - dy / d * out, m[1] + dx / d * out), (m[0] + dy / d * out, m[1] - dx / d * out)), key=lambda q: way * (q[0] - m[0]) + 0.6 * (q[1] - m[1]) * (way < 9))


def person(T, who, x, foot, turn, lean=0.0, crouch=0.0, steps=(-2.0, 2.0), lifts=(0, 0), hands=((0, 0), (0, 0)), head='on', nod=0, hop=0, look=None, front=True, up=False):
    """Somebody in winter clothes. x: the middle of the feet; turn: 1 faces right, -1 left; lean: how many pixels the shoulders are ahead of the hip; hands: far and near, as places on the panel;
    look: which way the head turns if not the body's way. With front=False the near arm is left for `arm` to draw later."""
    B = BUILD[who]
    foot -= hop
    hip = (x - turn * 0.35 * lean, foot - B['hip'] + crouch)
    back = np.sqrt(max(B['back'] ** 2 - lean ** 2, 9))
    neck = (hip[0] + turn * lean, hip[1] - back)
    far, near = hands
    sh_far, sh_near = (neck[0] + turn * 1.6, neck[1] + 2.0), (neck[0] - turn * 1.0, neck[1] + 2.2)
    limb(T, [sh_far, bend(sh_far, far, B['arm'], -turn), far], B['sleeve'], B['sleeve'] * 0.9, B['coat'][0], B['coat'][1] - 1.2)
    mitt(T, far, B, -0.8)
    for s, z, dim in ((steps[1], lifts[1], -1.0), (steps[0], lifts[0], 0.0)):
        sole = (x + turn * s, foot - 1.2 - z)
        limb(T, [(hip[0] + 0.4 * turn * np.sign(s), hip[1]), bend(hip, sole, B['hip'] - 1.0, turn), sole], B['leg'], B['leg'] * 0.85, B['trousers'][0], B['trousers'][1] + dim, soft=0.8)
        T.put(box(round(sole[0] + 0.4 * turn) - 1, round(sole[1]), round(sole[0] + 0.4 * turn) + 1, round(sole[1]) + 1), B['boot'][0], B['boot'][1] + 0.6 * dim + 0.9 * (YY < sole[1] + 0.5))
    coat = limb(T, [(hip[0], hip[1] - 0.55 * B['wide']), ((hip[0] + neck[0]) / 2 - turn * 0.12 * lean, (hip[1] + neck[1]) / 2), (neck[0], neck[1] + B['wide'] * 0.72)], B['wide'], B['wide'] * 0.86, *B['coat'])
    tail = box(round(hip[0] - 0.8 * B['wide']), round(hip[1]) - 2, round(hip[0] + 0.8 * B['wide']), round(hip[1])) & ~coat
    T.put(tail, B['coat'][0], B['coat'][1] + np.where(XX < hip[0] - 0.4 * B['wide'], 1.0, np.where(XX > hip[0] + 0.4 * B['wide'], -1.3, 0)))
    coat |= tail
    if up:                                                                # arms held up pass behind the head
        arm(T, who, sh_near, near, turn, coat)
    rows = HEADS[who][head]
    way = look or turn
    w = len(rows[0])
    hx = neck[0] + turn * 0.25 * lean
    x0 = int(round(hx)) - (B['neck'] if way > 0 else w - 1 - B['neck'])
    T.sprite(rows, x0, int(round(neck[1])) + 1 + nod, INK[who], way < 0)
    if front and not up:
        arm(T, who, sh_near, near, turn, coat)
    return dict(near=sh_near, far=sh_far, coat=coat, head=(x0, int(round(neck[1])) + 1 + nod - len(rows) + 1, w, len(rows)))


def mitt(T, at, B, dim=0.0):
    x, y, w = int(np.floor(at[0])), int(np.floor(at[1])), 1 + (B['hip'] > 8)       # two pixels square, the grown-up's three wide: never a plus
    T.put(box(x, y, x + w, y + 1), B['mitt'][0], B['mitt'][1] + dim + np.where(YY == y, 0.9, 0.0))


def arm(T, who, a, b, turn, over=None):
    B = BUILD[who]
    limb(T, [a, bend(a, b, B['arm'], -turn), b], B['sleeve'], B['sleeve'] * 0.9, *B['coat'], over=over, soft=1.0)
    mitt(T, b, B)


# ---- pose tables

def grown_up(p, h):
    """The grown-up, behind the snowman and to its right, facing left. h: the head's (column, row, size)."""
    x, y, r = h[:3]
    home = 34.0
    if p in (0, 1) or p >= 27:
        d = dict(lean=2.4, hands=((x + 1.0, y - r + 0.4), (x + r + 0.6, y + 1.2)), head='glad' if p in (0, 1, 30, 31) else 'on')
        if p in (28, 29):
            d['hands'] = ((x + 1.8, y - 0.2), (x + r + 0.6, y + 1.4))
        return home, d
    if p in (2, 3, 4):
        return home, dict(lean=0.6, hands=((29.4, 47), (32, 50)), head='glad' if p > 2 else 'on')
    if p in (5, 6, 7):
        return home, dict(lean=0.0, hands=((28.4, 45), (31.6, 48.4)), head='on' if p < 7 else 'glad')
    if p in (8, 9, 10):
        return home, dict(lean=-1.0, hands=((28.6, 44), (43, 46)), head='glad')
    if p <= 19:
        k = p % 2
        return home, dict(lean=2.6 + 0.8 * k, crouch=0.6 * k, hands=((31.6, 48.4 + k), (33, 49.4 + k)), head='glad', nod=0)
    if p <= 20:
        return home, dict(lean=1.6, crouch=0.8, hands=((29.6, 50), (32.6, 51.4)), head='glad' if p < 20 else 'on')
    if p == 21:
        return home, dict(lean=3.4, crouch=1.8, steps=(-3, 3), hands=((27.6, 53), (32, 52)), head='on')
    if p in (22, 23):
        return home + 1.5, dict(lean=5.6, crouch=4.2, steps=(-3, 3), hands=((x - r + 0.4, y + 1.6), (x + r - 0.8, y + 2.0)), head='on')
    if p == 24:
        return home + 1.5, dict(lean=3.8, crouch=2.8, steps=(-3, 3), hands=((x - r + 0.4, y + 2), (x + r - 0.8, y + 2.6)), head='on')
    if p == 25:
        return home + 1, dict(lean=0.4, crouch=0.6, hands=((x - r + 1.2, y + 2.4), (x + r - 1.0, y + 2.8)), head='on')
    return home, dict(lean=2.2, hands=((x - 0.6, y + r - 0.4), (x + r - 0.6, y + 2.4)), head='on')


def rolling(p, h):
    """The older child at the right, who catches the ball and rolls it back."""
    x, y, r = h[:3]
    home = 55.0
    if p in (0, 1, 2):
        return home, -1, dict(hands=((48.6, 45.6 - (p == 1)), (52.6, 53)), head='glad')
    if p in (3, 4, 5):
        return home, -1, dict(hands=((50.4, 50), (51.6, 51.4)), head='glad' if p < 5 else 'on')
    if p <= 9:
        return home, -1, dict(lean=-0.6, hands=((49.4, 48.6), (60.4, 50.6)), head='glad')
    if p <= 11:
        return home, -1, dict(lean=0.0, crouch=0.0, hands=((48.4, 51.6), (50, 53.4)), head='glad')
    if p <= 13:
        return home, -1, dict(lean=2.4, crouch=1.4, steps=(-2.4, 2.4), hands=((46.4, 54.6), (48, 56.6)), head='glad')
    if p <= 16:
        k = p % 2
        return home - 0.6, -1, dict(lean=3.0, crouch=1.6 + 0.6 * k, steps=(-2.6, 2.2), hands=((x + 1.4, y - r + 0.2), (x + r + 0.2, y - 0.4)), head='glad')
    if p <= 21:
        k = p % 2
        return x + 9.4, -1, dict(lean=3.6, crouch=1.6, steps=((-3.2, 2.2), (2.0, -2.8))[k], lifts=((0, 0), (1, 0))[k], hands=((x + 1.6, y - r + 0.2), (x + r + 0.2, y - 0.6)), head='on')
    if p == 22:
        return 45, -1, dict(lean=1.0, hands=((40.4, 53), (42, 55)), head='on')
    if p <= 26:
        return 46, -1, dict(hands=((42, 52), (43.8, 53)), head='glad')
    if p <= 30:
        k = p % 2
        q = {27: 48.4, 28: 51, 29: 53.4, 30: 55}[p]
        return q, 1, dict(lean=0.8, steps=((-2.6, 2.4), (1.4, -1.4))[k], lifts=((1, 0), (0, 0))[k], hands=((q + 3.4 - 2 * k, 53), (q - 3.2 + 3.4 * k, 53.4)), head='on')
    return home, -1, dict(hands=((49.4, 48.6), (52.6, 53)), head='glad')


def small(p):
    """The smallest, on the bank at the left; the hat's place (column, row of its brim, turn) and the carrot's come with it."""
    if p in (0, 1):
        return dict(lean=1.2, up=True, hop=1 + p, hands=((15.4, 38 - p), (14.6, 39.2 - p)), head='glad'), (19.4, 36.0 - p, 0), None
    if p == 2:
        return dict(lean=1.2, up=True, hop=1, hands=((15.2, 38.4), (14.4, 40)), head='glad'), (20, 37, 0), None
    if p in (3, 4, 5):
        return dict(hands=((12.6, 47.4), (11.6, 48.4)), head='glad'), (20, 37, 0), None
    if p == 6:
        return dict(lean=-0.8, hands=((13.6, 44.6), (1.6, 46.4)), head='on'), (13.6, 34.8, -38), None
    if p == 7:
        return dict(lean=-1.0, crouch=0.6, hands=((13.6, 45), (1.4, 47.4)), head='glad'), 'on', None
    if p <= 15:
        k = p % 2
        return dict(lean=0.6, crouch=0.7 * k, hands=((11.6, 48.6 + k), (10.4, 49.4 + k)), head='glad'), 'on', {12: (27, 47, 20), 13: (20.5, 40, 50), 14: (14.4, 49, 120), 15: (14, 54.6, 100)}.get(p)
    if p <= 22:                                                           # the carrot sits fast in the snow: a tug or two
        k = p in (18, 20)
        return dict(lean=3.4, crouch=2.0, steps=(-2.2, 2), hands=((13.6, 53.2 - k), (11.4, 52.2 - k)), head='on' if p < 20 else 'glad'), 'on', (14, 54.6 - k, 100)
    if p <= 26:
        return dict(lean=0.2, hands=((11.8, 47.2), (9.6, 49)), head='glad'), 'on', 'hand'
    if p == 27:
        return dict(lean=0.6, hop=0, hands=((12.4, 45), (10.6, 48)), head='on'), 'on', 'hand'
    if p in (28, 29):
        return dict(lean=2.4, hop=1, hands=((14.8, 41), (11.4, 46.6)), head='on'), 'on', 'hand' if p == 28 else None
    if p == 30:
        return dict(lean=0.4, up=True, hands=((13.0, 40.8), (3.6, 41.4)), head='glad'), 'on', None
    return dict(lean=0.8, up=True, hands=((14.4, 40), (13.2, 41.4)), head='on'), (15.6, 37.6, 0), None


def shade_on(T, x, y, wide):
    """A short blue shadow on the snow, to the right of what stands there."""
    on = (np.hypot((XX - x - wide * 0.45) / wide, (YY - y) / 1.5) < 1) & T.isa('nv_snow')
    T.step[on] = np.minimum(T.step[on], 2.8)


def groove(T, p):
    """The track of the ball: pressed as the ball passes, filled again by the loose snow that sifts down."""
    for x in range(31, 51):
        made = next((q for q in range(10, 17) if HEAD_AT_X[q] >= x - 2.0), None)
        if made is None or p < made:
            continue
        gone = float(np.clip((p - 24.0 + 2.0 * float(vn(np.array(x * 1.0), np.array(0.0), 4.0, 5))) / 6.8, 0, 1))
        for y, step in ((58, 7.4), (59, 1.9), (60, 1.4), (61, 2.2), (62, 7.6)):
            own = T.step[y, x]
            T.dot(x, y, 'nv_snow', own + (step - own) * (1 - gone) * (0.6 if x in (31, 50) else 1))


HEAD_AT_X = {q: track(HEAD_AT, q)[0] for q in range(BEATS)}


def bough(T, art, p):
    up = PLAN[art]['bough']
    s = track({k: (v,) for k, v in SAG.items()}, min(p, 8))[0]
    load = track({k: (v,) for k, v in LOAD.items()}, p)[0]
    pts = [(3, 28.5 - up), (9, 29.6 - up + 0.2 * s), (17, 31.2 - up + 0.7 * s), (25, 32.0 - up + s)]
    needles(T, pts, 2.0, 8, 0, 3.6)
    if load > 0.2:
        needles_cap(T, pts, load)


def needles_cap(T, pts, load):
    """The load on the bough, thickest over the snowman."""
    a, b = 10.5, 12.0 + 13.5 * min(1.0, load / 2.2)
    lay = curve(pts, XX) - 0.6
    lump = load * (0.8 + 0.45 * vn(XX, 0 * XX, 3.2, 12)) * np.clip(np.minimum(XX - a + 0.6, b - XX + 0.6) / 3.0, 0, 1)
    cap = (XX >= a) & (XX <= b) & (YY <= lay + 0.5) & (YY > lay + 0.5 - lump) & (YY >= 28 - PLAN[True]['bough'] * (pts[0][1] < 28))
    T.put(cap, 'nv_snow', np.where(YY <= lay + 1.5 - lump, 8.6, 5.6))


def clump(T, x, y, rx, ry, seed_):
    r = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.5 * (vn(XX, YY, 2.2, seed_) - 0.5)
    T.put(r < 1, 'nv_snow', np.where((YY - y) / ry + 0.4 * (XX - x) / rx < -0.1, 8.8, 6.0))


def flurry(T, art, p):
    """Snow in the air: the load as it falls, the puffs where things land, and the fine snow that sifts down afterwards."""
    up = PLAN[art]['bough']
    if 14 <= p <= 30:                                                     # the boughs above shed a little, and it lands on the bare one
        for i in range(4):
            y = (p * 2.0 + i * 3.3) % 11.0
            x = (8 if not art else 10) - (i * 5 % 4)
            T.dot(x, (19 if not art else 13) + y, 'nv_snow', 8.0)
    if p == 4:
        for x, y in ((23, 35), (17, 34)):
            T.dot(x, y - up * 0.6, 'nv_snow', 8)
    if p == 5:
        clump(T, 19.5, 33.4 - up * 0.4, 6.4, 1.9, 5)
        for x, y in ((12, 34), (26, 36), (15, 31), (24, 31)):
            T.dot(x, y - up * 0.4, 'nv_snow', 8)
    if p == 6:
        for x, y in ((11, 40), (13, 45), (28, 39), (27, 44), (26, 35), (12, 49), (29, 48)):
            T.put((np.abs(XX - x) < 1) & (YY == y), 'nv_snow', 8.4)
            T.dot(x + (1 if x < 20 else -1), y, 'nv_snow', 6.4)
    if p == 7:
        for x, y in ((10, 52), (13, 48), (28, 53), (15, 57)):
            T.dot(x, y, 'nv_snow', 8.2)
    if p in (10, 11):
        for x, y in (((25, 57), (26, 55), (39, 57), (38, 55), (24, 60), (40, 60)) if p == 10 else ((24, 59), (41, 60), (25, 58))):
            T.dot(x, y, 'nv_snow', 8.8)
            T.dot(x + 1, y, 'nv_snow', 7.6)


def snowman(T, p, h):
    shade_on(T, MAN, 60.6, 10)
    ball(T, MAN, 54.8, 6.4)
    ball(T, MAN, 47.0, 5.1)
    for y, dx in ((46.8, -1.4), (50.2, -1.0), (54.2, -1.6)):
        T.dot(MAN + dx, y, 'nv_hair', 1.0)
    if 6 <= p <= 13:                                                      # what fell from the bough lies on the shoulders until it slides off
        k = (p - 6) / 8.0
        clump(T, MAN - 0.5, 42.8 + 0.4 * k, 5.4 - 1.6 * k, 1.7 - 0.5 * k, 21)


def scene(p, art):
    T = still(art).copy()
    h = track(HEAD_AT, p)
    x, y, r, turn, squash = h
    groove(T, p)
    d, hat, carrot = small(p)
    ax, a = grown_up(p, h)
    kx, kt, k = rolling(p, h)
    shade_on(T, ax, 58.6, 7)
    shade_on(T, kx, 60.6, 6)
    G = person(T, 'big', ax, 59, -1, front=False, **a)
    on_top = p <= 7 or p >= 26
    worn = ('eyes', 'mouth', 'nose') if p <= 11 or p >= 29 else ('eyes', 'mouth') if p == 28 else ('eyes',) if p == 27 else ()
    snowman(T, p, h)
    if not on_top:
        shade_on(T, x, 61, r + 1.0) if y > 55 else None
    if p >= 27:
        turn = 0
    ball(T, x, y, r, turn, squash, worn)
    if p in (0, 1, 27, 28, 29, 30, 31):                                   # the hand that lies behind the head's far side shows over its top
        mitt(T, a['hands'][0], BUILD['big'], -0.4)
    if p in (22, 23, 24, 25, 26):
        mitt(T, a['hands'][0], BUILD['big'], -0.4)
    arm(T, 'big', G['near'], a['hands'][1], -1, G['coat'])
    if p == 6:
        clump(T, 20, 36.4, 5.6, 2.2, 3)
    if p in (7, 8):
        clump(T, x + 1.2 * (p - 6), y - r + 0.8, 3.6, 1.5, 3)
    person(T, 'mid', kx, 61, kt, **k)
    if carrot and carrot != 'hand':
        carrot_at(T, *carrot)
    W = person(T, 'wee', 7.4, 54, 1, **d)
    if carrot == 'hand':
        q = d['hands'][0]
        carrot_at(T, *((q[0] + 1.6, q[1] - 0.6, 180) if p >= 28 else (q[0] + 0.3, q[1] - 1.8, 100)))
        mitt(T, q, BUILD['wee'])
    if hat == 'on':
        hx, hy, _, _ = W['head']
        sun_hat(T, hx + 3, hy + 2, 0)
    elif hat:
        sun_hat(T, *hat)
        for q in d['hands'] if p in (0, 1, 2, 31) else ():
            mitt(T, q, BUILD['wee'])
    bough(T, art, p)
    flurry(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def carrot_at(T, x, y, turn):
    a = np.deg2rad(turn)
    for i, s in enumerate((5.0, 6.2, 6.0, 5.2)):
        T.dot(x - (i - 1.5) * np.cos(a), y - (i - 1.5) * np.sin(a), 'nv_carrot', s)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'clearing')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_noon', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'noon': [(y, pk.shade('nv_noon', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
