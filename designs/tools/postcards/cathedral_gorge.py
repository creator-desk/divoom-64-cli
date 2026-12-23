"""cathedral-gorge: a child with a hand lamp in a narrow passage between tall pale walls of fluted clay, daylight falling from above; Nevada, on a 64x64 LED panel.

The picture. We stand on the mud floor of a slot and look along it to the bend. Walls of buff and cream clay, cut by rain into close ribs, rise on both sides and lean together, leaving a crooked strip of blue sky. Down here it is
cool and violet brown. One soft shaft of daylight comes down at the bend, wider at its foot, with slow dust in it, and lands on the pale floor. In the wall at the right a side slot goes in, always in shade, with a ledge in it.

The story, once a loop (48 frames at 200 ms, 32 poses on the shared three-frame beat). The child's lamp has found a great horned owl on the ledge (0-4); the owl opens its eyes and the child gasps. The child lowers the lamp out of
the owl's eyes (5), looks back (6) and beckons (7-10); the grown-up comes two steps nearer and leans in (9-11); both look up and smile (12-17) while the owl shuts its eyes again (15). The lamp goes down the ribs (18-22), searches along
the foot of the wall (22-27) and climbs (28-31) until it is back at the ledge.

How the loop closes. The round of light goes down the wall and up the same wall. The grown-up walks two steps out and the same two back. The owl never leaves its ledge: it wakes and dozes off. The shaft leans two pixels one way and back,
and every speck of dust goes round its own small ring, once a loop. Nothing enters or leaves the panel.

The face. The same place where the slot stands open at the top: the walls rise in the side columns and the clock and date have plain deep blue sky and the light text pair. The farther ribs run down to a notch above the child. The
shaft starts below row 30 and the lamp light below row 27.

Facts, from written sources. Cathedral Gorge is a valley in south-east Nevada where rain has cut soft bentonite clay, once the bed of a lake, into spires, buff cliffs and narrow slots, with walls sometimes over nine metres high; great horned
owls live there. The clay is soft and protected: nobody here touches, climbs or scratches it. In early December the noon sun stands about 29 degrees high; seen nearly end on, its light looks steep.

Scale. The child stands about 17 px a metre (21 rows with the hat, 1.2 m), the grown-up a few steps behind at about 15 px a metre (25 rows, 1.7 m). The owl's ledge is nearer to us than the child, about 20 px a metre: 13 rows for an owl of
0.6 m. The walls run off the top of the panel in the art; what shows of them is about 4 m.

New here: the ramps nv_slot, nv_lampclay and nv_owl; `ribs` and `wall` (fluted clay), `shaft`, `lamplight`, `shine`, `beam`, `dust`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cathedral-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Cathedral Gorge", "category": "nature",
        "description": "A child with a lamp explores a narrow passage between pale fluted clay walls at Cathedral Gorge, Nevada. Daylight falls from above, and the light finds an owl asleep on a ledge. "
                       "#nevada #canyon #pixelart"}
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
    # added here. Clay in the slot: violet brown shade (0-3), rose buff (4-5), buff and cream where daylight reaches (6-10)
    'nv_slot': pk.make_ramp(['#2C2248', '#4C3A60', '#7A5C6E', '#B08C7E', '#E2C69C', '#FFF4D2']),
    # the same clay in the hand lamp's light: it leaves the shade through rose and turns honey, then pale gold
    'nv_lampclay': pk.make_ramp(['#33254A', '#5C4562', '#96726C', '#D0A67C', '#FADC9C', '#FFF8DC']),
    # a great horned owl: umber (0-3), tawny grey (4-6), buff and white (8-10)
    'nv_owl': pk.make_ramp(['#1E1628', '#443440', '#765C50', '#A88C6C', '#D8C094', '#FAF0D4']),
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


# ---- the people and the owl, drawn facing right

# w bobble, y hat, Y its knitted ribs, z its rolled edge; h hair; s lit skin, S skin, d shaded skin; e eye; m mouth, M open mouth; j jacket, J, k its shade; t trousers, T far leg; b boot, B far boot
CHILD_HEAD = {
    'level': ['...ww...',
              '..www...',
              '..yYyY..',
              '.YyYyYy.',
              'yYyYyYy.',
              'zzzzzzz.',
              'hhhSsss.',
              'hhhSses.',
              'hhhSSssn',
              '.hhdSsm.',
              '...dSs..'],
    'up': ['ww......',
           'wwyYy...',
           '.YyyYyy.',
           '.yYyyYyz',
           'YyyYyzzS',
           'yYyzzSss',
           '.zzhSses',
           '.hhhSsssn',
           '.hhhSSsm.',
           '..hhdSs..',
           '....dS...'],
    'smile': ['ww......',
              'wwyYy...',
              '.YyyYyy.',
              '.yYyyYyz',
              'YyyYyzzS',
              'yYyzzSss',
              '.zzhSses',
              '.hhhSdssn',
              '.hhhSSms.',
              '..hhdSs..',
              '....dS...'],
    'gasp': ['ww......',
             'wwyYy...',
             '.YyyYyy.',
             '.yYyyYyz',
             'YyyYyzzS',
             'yYyzzSss',
             '.zzhSses',
             '.hhhSsssn',
             '.hhhSSMs.',
             '..hhdSMs.',
             '....dSs..']}
CHILD_BODY = ['..jjjjj.',
              '.Jjjjjjj',
              '.Jjjjjjj',
              '.JJjjjjj',
              '.JJjjjjj',
              '.kJJJJJk',
              '..tttt..',
              '..tttT..',
              '..tt.TT.',
              '..tt.TT.',
              '..bb.BB.',
              '..bbb.BBB']
CHILD_INK = dict(y=('nv_cloth_yellow', 6.2), Y=('nv_cloth_yellow', 4.8), z=('nv_cloth_yellow', 4.0), w=('nv_cloth_white', 7.0), h=('nv_hair', 1.0), s=('nv_skin', 4.0), S=('nv_skin', 3.0), d=('nv_skin', 2.0), n=('nv_skin', 4.6),
                 e=('nv_hair', 0.0), m=('nv_skin', 1.2), M=('nv_cloth_red', 0.8), j=('nv_cloth_red', 6.0), J=('nv_cloth_red', 4.6), k=('nv_cloth_red', 3.0), t=('nv_denim', 3.6), T=('nv_denim', 2.0), b=('nv_bark', 4.4), B=('nv_bark', 2.6))
ADULT_HEAD = {
    'level': ['..hhhh..',
              '.hhhhhh.',
              'hhhhhhH.',
              'hhhSsss.',
              'hhhSses.',
              'hhESSssn',
              '.hhdSsm.',
              '...dSss.',
              '...vvv..'],
    'up': ['..hhhh..',
           '.hhhhhH.',
           'hhhhhhSs',
           'hhhhSses',
           'hhhESdssn',
           '.hhdSSms.',
           '...dSSss.',
           '...vvv...']}
ADULT_BODY = ['..ggggg..',
              '.Gggggga.',
              '.GggGaag.',
              '.GggGaag.',
              '.GggGaag.',
              '.GggGaaa.',
              '.GGggGaS.',
              '.qGGGGqq.',
              '..ttttt..',
              '..tttTT..',
              '..ttt.TT.',
              '..tt..TT.',
              '..tt..TT.',
              '..tt..TT.',
              '..bb..BB.',
              '..bbb.BBB']
ADULT_INK = dict(h=('nv_hair', 8.6), H=('nv_hair', 7.4), s=('nv_skin', 5.0), S=('nv_skin', 4.0), d=('nv_skin', 2.8), n=('nv_skin', 5.6), E=('nv_skin', 3.2), e=('nv_hair', 0.0), m=('nv_skin', 1.8), v=('nv_cloth_plum', 5.4),
                 g=('nv_cloth_teal', 4.0), a=('nv_cloth_teal', 5.0), G=('nv_cloth_teal', 2.6), q=('nv_cloth_teal', 1.6), t=('nv_sage', 2.6), T=('nv_sage', 1.4), b=('nv_bark', 4.4), B=('nv_bark', 2.6))
# the great horned owl, turned a little towards us: t ear tufts, g brown grey, f face, c closed lid, y open eye, x pupil, k beak, w white bib, a breast, b its flecks, G wing in shade, p toes
OWL = {'asleep': ['.t....t.',
                  'tgt..tgt',
                  'gggggggg',
                  'gffggffg',
                  'gffffffg',
                  'gccffccg',
                  'gffffffg',
                  '.gfkffg.',
                  'ggawwagG',
                  'gabaabgG',
                  'gbaabagG',
                  '.gabagG.',
                  '..pp.G..']}
OWL['awake'] = OWL['asleep'][:4] + ['gyyffyyg', 'gxyffxyg'] + ['gffkfffg'] + OWL['asleep'][7:]
OWL_INK = dict(t=('nv_owl', 2.6), f=('nv_owl', 7.0), c=('nv_owl', 3.2), y=('nv_cloth_yellow', 6.2), x=('nv_owl', 0.4), k=('nv_owl', 2.6), w=('nv_owl', 8.0), a=('nv_owl', 6.6), b=('nv_owl', 4.8), g=('nv_owl', 4.4), G=('nv_owl', 3.2), p=('nv_owl', 6.0))
# ---- the walls

# each wall, from the farthest to the nearest: its outline (corners in panel columns and rows), the side its open edge is on, the columns its ribs hang between at the top and at the foot,
# its step of shade at the foot and at the top, and how strongly its ribs stand out
WALLS = {
    True: [
        dict(out=[(4, 66), (4, 8), (14, 12), (17, 10.6), (19, 16), (22, 14.6), (24, 20), (26, 19), (27.4, 24), (29, 23), (30.6, 27.4), (32, 26), (33, 27), (34, 22), (36, 23.4), (37, 17), (39, 18), (41, 11), (47, 10), (50, 6), (56, 8), (56, 66)],
             side=0, a=(4, 54), b=(8, 50), low=3.6, high=9.2, deep=1.2, seed=3, widths=(3, 2, 4, 2, 3, 5, 2, 3)),
        dict(out=[(-1, 66), (-1, -1), (22, -1), (23, 2), (25.4, 4), (26, 8), (24.6, 11), (25, 14), (22.6, 18), (23, 22), (20, 27), (20.6, 32), (17.6, 37), (18, 43), (15.4, 49), (14, 57), (14, 66)],
             side=1, a=(-3, 28), b=(-8, 16), low=3.2, high=8.0, deep=1.4, seed=11, widths=(4, 2, 3, 2, 5, 2, 3)),
        dict(out=[(65, 66), (65, -1), (34, -1), (33.6, 2), (36, 5), (38.4, 7), (38, 11), (35.6, 14), (36, 17), (39, 21), (39.4, 25), (42, 29), (41.6, 35), (44, 41), (43.6, 48), (45.4, 54), (45, 66)],
             side=-1, a=(31, 74), b=(46, 74), low=2.8, high=7.8, deep=1.5, seed=21, widths=(2, 4, 2, 3, 5, 2, 3)),
        dict(out=[(-1, 66), (-1, -1), (8, -1), (9, 6), (11, 12), (9, 19), (10, 27), (7, 34), (7.6, 42), (4.4, 50), (5, 66)],
             side=1, a=(-6, 11), b=(-6, 6), low=1.4, high=4.8, deep=1.1, seed=31, widths=(3, 2, 4, 3)),
    ],
    False: [
        dict(out=[(4, 66), (4, 30), (16, 30), (18, 32.4), (20, 31), (22, 35), (24, 34), (26, 38.4), (28, 37), (29.6, 40), (31, 38.8), (32, 39.4), (33, 35), (35, 36.2), (37, 32), (40, 33), (43, 30), (56, 30), (56, 66)],
             side=0, a=(4, 54), b=(8, 50), low=3.6, high=10.4, deep=1.2, seed=3, widths=(3, 2, 4, 2, 3, 5, 2, 3)),
        dict(out=[(-1, 66), (-1, -1), (4, -1), (5, 3), (7, 5), (7.6, 9), (7, 14), (9, 18), (8.6, 23), (10, 27.4), (13, 28.4), (14, 31), (17, 30), (19, 34), (18.4, 39), (19, 44), (16, 49), (14, 57), (14, 66)],
             side=1, a=(-14, 25), b=(-8, 17), low=3.2, high=8.0, deep=1.4, seed=11, widths=(4, 2, 3, 2, 5, 2, 3)),
        dict(out=[(65, 66), (65, -1), (61, -1), (60, 4), (58, 6), (57, 11), (57.6, 16), (55.4, 21), (55.6, 26), (53, 28), (50, 27.8), (48, 31), (45, 30), (42, 33.4), (41, 37), (43, 42), (42.6, 48), (45.4, 54), (45, 66)],
             side=-1, a=(38, 84), b=(45, 72), low=2.8, high=7.8, deep=1.5, seed=21, widths=(2, 4, 2, 3, 5, 2, 3)),
        dict(out=[(-1, 66), (-1, 14), (1, 15), (2, 20), (4, 24), (5, 30), (7, 36), (6, 44), (4.4, 52), (5, 66)],
             side=1, a=(-8, 5), b=(-6, 6), low=1.4, high=4.2, deep=1.1, seed=31, widths=(3, 2, 4, 3)),
    ]}
SKY = {True: [(0, 4.2), (12, 5.6), (27, 7.4)], False: [(0, 1.8), (12, 2.8), (25, 4.2), (34, 6.0)]}
FLOOR = {True: [(0, 57), (14, 54), (24, 53), (40, 53), (46, 55), (64, 59)], False: [(0, 57), (14, 54), (24, 53), (40, 53), (46, 55), (64, 59)]}


def ribs(W):
    """Rain has cut the clay into ribs. For each pixel of a wall: which rib it lies on, how far across it (0 to 1), and how wide the rib is there. The ribs lean with the wall, wander a little, start and end at
    unlike heights, and two narrow ones run together into a broad one lower down."""
    s, (a0, a1), (b0, b1) = W['seed'], W['a'], W['b']
    n, x, cuts = 0, 0.0, []
    while x < a1 - a0:
        cuts.append(x / (a1 - a0))
        x += W['widths'][n % len(W['widths'])]
        n += 1
    which, part, wide = np.zeros((N, N), int), np.zeros((N, N)), np.ones((N, N))
    for y in range(N):
        t = y / 63.0
        lo, hi = a0 + (b0 - a0) * t, a1 + (b1 - a1) * t
        at = []
        for i, c in enumerate(cuts):
            h = float(_hash(i, 1, s))
            if i % 3 == 2 and not (h * 26 < y):                          # this groove starts part way down
                continue
            if i % 4 == 3 and y > 22 + 34 * h:                              # this one dies out
                continue
            w = 1.5 * (float(vn(y / 9.0 + 7 * i, i * 3.1, 1.0, s)) - 0.5) + 1.2 * (float(vn(y / 17.0, i * 0.35, 1.0, s + 1)) - 0.5)
            at.append((lo + (hi - lo) * c + w, i))
        at.sort()
        for x in range(N):
            k = sum(1 for g, _ in at if g <= x + 0.5) - 1
            if 0 <= k < len(at) - 1:
                g0, g1 = at[k][0], at[k + 1][0]
                which[y, x], part[y, x], wide[y, x] = at[k][1], (x + 0.5 - g0) / max(g1 - g0, 0.5), g1 - g0
            else:
                which[y, x], part[y, x], wide[y, x] = 90 + k, 0.4, 6
    return which, part, wide


def wall(T, W):
    """One wall: pale where the sky sees it, violet brown towards the floor; each rib round, lit on the side of the opening, broken into mud drips of unlike length."""
    s = W['seed']
    on = poly(W['out'])
    i, t, w = ribs(W)
    u = 1 - t if W['side'] > 0 else t                                        # 0 on the flank that faces the light
    across = 0.75 - 2.6 * np.clip(u - 0.3, 0, 1) ** 1.3 - 0.5 * np.clip(0.3 - u, 0, 1)
    across = np.where(((1 - u) * w < 1.0) & (w > 1.6), -1.5, across)
    # drips: along each rib the clay swells and is undercut, at that rib's own spacing; the undercut hangs in the middle like a drop
    long = 9.0 + 12.0 * _hash(i, 2, s)
    q = (YY + 40 * _hash(i, 3, s) - 9.0 * np.minimum(w / 4.0, 1.4) * (0.5 - np.abs(t - 0.5))) / long
    q = q - np.floor(q)
    drip = 0.9 * np.clip(1 - q / 0.3, 0, 1) - 1.0 * np.clip((q - 0.72) / 0.28, 0, 1)
    tone = 1.1 * (_hash(i, 4, s) - 0.5)
    up = np.clip((56 - YY) / 56.0, 0, 1) ** 1.25
    edge = on & ~shifted(on, 0, 1)
    st = W['low'] + (W['high'] - W['low']) * up + W['deep'] * across + drip + tone + 0.9 * (vn(XX / 11.0, YY / 13.0, 1.0, s + 5) - 0.5) + 0.9 * edge
    T.put(on, 'nv_slot', whole(st, 2))
    return on


# the side slot in the right wall: a crooked cleft, always in shade, with a ledge where the owl sleeps
CLEFT = {True: [(47, 2), (48.6, 2), (49, 8), (51, 13), (52, 18), (55, 22), (57, 27), (58.4, 32), (57.8, 38), (59, 44), (58.4, 52), (60, 66), (48, 66), (49, 57), (47.6, 50), (48.6, 43), (47.4, 36), (47.8, 30), (49.6, 25), (49.4, 20), (47.6, 13), (47.4, 8)],
         False: [(60, 6), (61.4, 6), (61, 12), (62, 17), (60, 22), (60.4, 27), (59, 31), (58, 36), (58.4, 41), (59, 45), (58.4, 52), (60, 66), (48, 66), (49, 57), (47.6, 50), (48.6, 44), (47.4, 38), (48.6, 33), (52, 30), (55.6, 28), (58, 23), (60, 17), (59.4, 12)]}
LEDGE = {True: 37, False: 42}                                             # the ledge's top row
OWL_X = 48


def cleft(T, art):
    on = poly(CLEFT[art])
    wall(T, dict(out=CLEFT[art], side=-1, a=(44, 62), b=(46, 64), low=0.8, high=3.0, deep=0.7, seed=51, widths=(2, 3, 2, 4)))
    r = LEDGE[art]
    lip = np.floor(1.4 * vn(XX / 3.0, 0 * YY, 1.0, 55))
    T.put(on & (YY >= r + lip) & (YY < r + 1 + lip), 'nv_slot', 4.6)
    T.put(on & (YY >= r + 1 + lip) & (YY < r + 3 + lip), 'nv_slot', whole(2.6 + (vn(XX / 2.0, YY, 1.0, 56) - 0.5), 2))
    return on


def floor(T, art):
    on = YY + 0.5 >= curve(FLOOR[art], XX + 0.5)
    T.put(on, 'nv_slot', whole(4.0 + 0.8 * (vn(XX / 6.0, YY / 1.6, 1.0, 41) - 0.5) - 0.12 * (YY - 54), 2))
    return on


# ---- the light

def shaft(T, art, p, on):
    """Daylight in one soft shaft, wider at the foot, its edges fading over several columns; it leans a pixel or two one way and back once a loop. On the face it only begins below the clock's rows."""
    a = 2 * np.pi * p / BEATS
    mid = 30.0 + 0.24 * (YY - 24) + (0.9 + 0.02 * (YY - 24)) * np.sin(a)
    half = 2.6 + 0.15 * (YY - 24)
    near = np.clip((half + 2.2 - np.abs(XX + 0.5 - mid)) / 4.4, 0, 1)
    fade = np.clip((YY - (30 if not art else 14)) / 12.0, 0, 1)
    T.lift(on['back'], np.clip(9.2 - T.step, 0, 9) * 0.62 * ease(near) * fade)
    pool = np.clip(1.3 - np.hypot((XX - 38 - 0.4 * (YY - 57) - 1.2 * np.sin(a)) / 11.5, (YY - 57.4) / 3.8) + 0.5 * (vn(XX / 4.0, YY / 1.5, 1.0, 42) - 0.5), 0, 1)
    T.lift(on['floor'], 3.6 * ease(pool))


# the middle of the lamp's round of light, pose by pose: (column, rows below the owl's ledge)
SPOT = {}
for _p in range(32):
    SPOT[_p] = (52, -2)
SPOT.update({5: (52, 4), 6: (52, 5), 7: (52, 5), 8: (52, 5), 9: (52, 5), 10: (52, 5), 11: (52, 5), 12: (52, 5), 13: (52, 5), 14: (52, 5), 15: (52, 5), 16: (52, 5), 17: (52, 5), 18: (52, 7), 19: (52, 10), 20: (52, 14), 21: (51, 17),
             22: (50, 18), 23: (50, 18), 24: (52, 17), 25: (54, 16), 26: (55, 15), 27: (55, 13), 28: (54, 9), 29: (53, 5), 30: (53, 2), 31: (52, 0)})


def lamplight(art, p):
    """How strongly the hand lamp lights each pixel, 0 to 1: a soft round, broken where the ribs turn away."""
    x, d = SPOT[p]
    y = LEDGE[art] + d
    r = np.hypot((XX + 0.5 - x) / 9.4, (YY + 0.5 - y) / 10.6) + 0.22 * (vn(XX / 2.2, YY / 5.0, 1.0, 61) - 0.5)
    L = np.round(5 * np.clip((1.15 - r) / 0.75, 0, 1)) / 5
    return L if art else np.where(YY < 28, 0, L)                         # nothing changes beside the clock


def beam(T, art, p, on):
    """What the dust shows of the lamp's own light on its way up: very faint."""
    hx, hy = lamp_at(p)
    x, y = SPOT[p][0], LEDGE[art] + SPOT[p][1]
    dx, dy = x - hx, y - hy
    n = max(np.hypot(dx, dy), 1.0)
    along, off = ((XX - hx) * dx + (YY - hy) * dy) / n, np.abs((XX - hx) * dy - (YY - hy) * dx) / n
    T.lift(on & (along > 0) & (along < n) & (off < 0.8 + 0.42 * along), 0.8)


def lamp_at(p):
    """Where the lamp's glass is."""
    return 29 + 14, 62 - {'high': 15, 'mid': 13, 'low': 9}[CHILD[p][1]]


def shine(T, L, on):
    m = on & (L > 0)
    st = T.step + np.clip(9.0 - T.step, 0, 9) * 0.62 * L
    T.step[m] = np.clip(st, 0, 9.6)[m]
    T.name[m & (L >= 0.2)] = T.index('nv_lampclay')


DUST = [(27, 34, 2.0, 3, 0.1), (31, 40, 2.6, 4, 0.5), (34, 31, 1.8, 3, 0.8), (29, 48, 2.2, 4, 0.3), (37, 46, 2.4, 3, 0.65), (33, 52, 2.0, 2, 0.95)]


def dust(T, art, p):
    for n, (x, y, rx, ry, ph) in enumerate(DUST):
        a = 2 * np.pi * (p / BEATS + ph) * (1 if n % 2 else -1)
        xx, yy = int(round(x + rx * np.cos(a))), int(round(y + ry * np.sin(a)))
        if T.name[yy, xx] == T.index('nv_slot'):
            T.step[yy, xx] = min(10, T.step[yy, xx] + 1.8)


# ---- who does what, pose by pose

HAND = {'high': 12, 'mid': 11, 'low': 9}                                  # rows above the feet
CHILD = {p: ('up', 'high', None) for p in range(32)}                         # head, the lamp hand, the other arm
for _p in (0, 1, 2, 3, 4):
    CHILD[_p] = ('gasp', 'high', None)
CHILD.update({5: ('up', 'mid', None), 6: ('back', 'mid', None), 7: ('back', 'mid', 'wave'), 8: ('back', 'mid', 'call'), 9: ('back', 'mid', 'wave'), 10: ('back', 'mid', 'call'), 11: ('back', 'mid', None)})
for _p in range(12, 18):
    CHILD[_p] = ('smile', 'mid', None)
for _p in range(18, 28):
    CHILD[_p] = ('level', 'low', None)
CHILD[28] = CHILD[29] = ('level', 'mid', None)
ADULT = {p: (0, 0, 'level') for p in range(32)}                                # steps forward, how far they lean, head
ADULT.update({9: (1, 0, 'level'), 10: (2, 0, 'level'), 11: (2, 1, 'level')})
for _p in range(12, 18):
    ADULT[_p] = (2, 1, 'up')
ADULT.update({18: (2, 0, 'level'), 19: (1, 0, 'level')})
AWAKE = {31, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13, 14}


def thick(T, a, b, ink, under):
    """A sleeve two pixels deep from a to b."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        T.dot(x, y + 1, *under)
        T.dot(x, y, *ink)


def child(T, p):
    head, hand, other = CHILD[p]
    x, foot = 29, 62
    T.lift(np.hypot((XX - x - 4) / 6.5, (YY - foot) / 1.6) < 1, -2.0)
    if other:                                                             # the free arm: elbow out, the hand flicks towards the child, "come and see"
        for dx, up, st in ((0, 11, 5.4), (-1, 11, 5.4), (0, 10, 3.6), (-1, 10, 5.0), (-2, 10, 5.0), (-1, 9, 3.6), (-2, 9, 3.6), (-3, 10, 3.6), (-3, 11, 5.0), (-4, 11, 5.4), (-3, 12, 5.0), (-4, 12, 5.4)):
            T.dot(x + dx, foot - up, 'nv_cloth_red', st)
        out = -5 if other == 'wave' else -2
        for dx, up in ((-3, 13), (-4, 13), (-3, 14) if out == -2 else (-4, 14), (out, 14)):
            T.dot(x + dx, foot - up, 'nv_skin', 4.2)
    T.sprite(CHILD_BODY, x, foot, CHILD_INK)
    rows = CHILD_HEAD['level' if head == 'back' else head]
    T.sprite(rows, x + (0 if head != 'back' else 1), foot - 12, CHILD_INK, head == 'back')
    hx, hy = x + 10, foot - HAND[hand]
    thick(T, (x + 5, foot - 9), (hx - 1, hy), ('nv_cloth_red', 7.4), ('nv_cloth_red', 4.0))
    T.dot(hx, hy, 'nv_skin', 4.6)
    s = {'high': -1, 'mid': -0.5, 'low': 0}[hand]                             # the lamp: a short steel tube with a bright glass
    for i in (1, 2, 3):
        T.dot(hx + i, hy + round(s * i), 'nv_steel', 1.0 if i < 3 else 2.0)
        T.dot(hx + i, hy + round(s * i) - 1, 'nv_steel', 3.0 if i < 3 else 4.6)
    for r in (-2, -1, 0):
        T.dot(hx + 4, hy + round(s * 3) + r, 'nv_lamp', 7.6 if r != -1 else 9.4)


def adult(T, p):
    ahead, lean, head = ADULT[p]
    x, foot = 13 + ahead, 58
    T.lift(np.hypot((XX - x - 4) / 6.5, (YY - foot) / 1.6) < 1, -1.8)
    T.sprite(ADULT_BODY[8:], x, foot, ADULT_INK)
    T.sprite(ADULT_BODY[:8], x + lean, foot - 8, ADULT_INK)
    rows = ADULT_HEAD[head]
    T.sprite(rows, x + 1 + 2 * lean, foot - 16, ADULT_INK)


def owl(T, art, p, L):
    rows = OWL['awake' if p in AWAKE else 'asleep']
    on = T.sprite(rows, OWL_X, LEDGE[art], OWL_INK)
    T.step[on] = np.clip(T.step * (0.62 + 0.38 * np.clip(L * 1.6, 0, 1)), 0, 10)[on]


_STILL = {}


def still(art):
    if art not in _STILL:
        T, on = Tones(), {}
        T.put(YY >= 0, 'nv_noon', whole(sky_steps(SKY[art], YY), 4))
        W = WALLS[art]
        on['back'] = wall(T, W[0])
        on['floor'] = floor(T, art)
        near = np.zeros((N, N), bool)
        for k in (1, 2, 3):
            m = wall(T, W[k])
            near |= m
            if k == 2:
                on['right'] = m | cleft(T, art)
        on['floor'] = on['floor'] & ~near
        on['back'] = on['back'] & ~near & ~on['floor']
        _STILL[art] = T, on
    return _STILL[art]


def scene(p, art):
    T, on = still(art)
    T = T.copy()
    shaft(T, art, p, on)
    dust(T, art, p)
    L = lamplight(art, p)
    beam(T, art, p, on['right'] | on['back'])
    shine(T, L, on['right'] | on['floor'])
    owl(T, art, p, L)
    adult(T, p)
    child(T, p)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_noon', i / 10))) for t in TEXT_LIGHT for i in range(0, 46)) >= 4.55
    skies = {'noon': [(y, pk.shade('nv_noon', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
