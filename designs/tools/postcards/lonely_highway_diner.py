"""lonely-highway-diner: a small lit diner beside an empty desert highway, a tin saucer on a pole, one old pickup and a sky full of stars; Nevada, on a 64x64 LED panel.

The picture. We stand at the shoulder of a straight two-lane road that runs to a point between two black ranges. On the gravel at the right stands a low diner with a flat roof and one long window, seen at an angle, the door in its end wall. Its light
falls on the gravel and fades with distance. Inside, one guest sits on a stool and a cook stands behind the counter with the pot. Outside are one old red pickup of no known make and the guest's dog in a red collar. The sign is a painted tin saucer, an invented
shape: a glass cabin, a deep belly with four lamps, a steady rose tube round its rim, tilted as if it were coming in. Above it all leans the Milky Way: a soft band of unequal grains with a dark rift, violet toward the horizon.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cook fills the cup. A point of light that might be a star comes up behind the left range, drifts over the sign, and stands still for two seconds above the diner. The saucer's
lamps answer with one slow glow. The guest drinks and sees nothing. Only the dog lifts its head and follows the light until it slides away behind the range at the right. Then the cook looks out of the window: nothing there. The dog lies down again.

How the loop closes. The light rises from behind one range and sets behind another, always in sight between them. The cup is filled at the start and drunk by the end. Cook, guest and dog come back to the places they had.

The face. The same place with the horizon four rows lower and the sign shorter. The light keeps to rows 28-37, under the date, and the stars behind the clock and date are left out. Nothing there changes.

Facts. The Milky Way is visible to the naked eye over the Great Basin's dark valleys; in winter it is thinner and fainter than in summer, so the band stays soft and has no bright core. Nevada's long valleys lie between parallel ranges and its highways cross them dead straight.

Scale. 5 px a metre at the diner's near corner in the art, 4.5 on the face, the eye 2.2 m up. The diner is about 7 m long and 3.7 m high, one of the short prefabricated kind with six to ten stools. The people inside are about a third larger than true, so that heads and hands can be read.
The pickup is 21 px (about 4 m, shortened by a fifth) at the diner's scale; the dog lies nearer to us, 12 px with its tail.

Added here: the ramps nv_lotgravel, nv_nightrange and nv_painttin; `back`, `ground`, `shell`, `inside`, `sign`, `truck`, `dog`, `visitor`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lonely-highway-diner'
FRAMES, SPEED = 48, 200
META = {"title": "The Lonely Highway", "category": "creative",
        "description": "A small diner glows beside an empty Nevada highway under a sky full of stars. The cook pours, the guest drinks, and only the dog outside sees one star drift over, slow down above the painted tin saucer and slip away behind the range. "
                       "#nevada #night #pixelart"}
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
    # ---- added for this night
    # gravel in lamplight: ink violet where the light does not reach (0-2), rust (4), gold (6-8)
    'nv_lotgravel': pk.make_ramp(['#15163A', '#2C274C', '#5E4250', '#A87048', '#E8B25C', '#FFE6A6']),
    # ranges at night: blacker than the sky, still blue
    'nv_nightrange': pk.make_ramp(['#070920', '#0C1030', '#161B44', '#252B5A', '#3A4074', '#5A5E90']),
    # painted tin of the sign by night: deep sea green to pale mint
    'nv_painttin': pk.make_ramp(['#0C1C38', '#123C54', '#1E6A72', '#46A096', '#94D2B8', '#E6F6DC']),
})
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade', 'nv_nightrange')   # quarter steps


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

# hz: the horizon's row; eye: the eye's height in metres; k: pixels a metre at the diner's near corner and at its far end; corner, end: those two columns; side: the far edge of the end wall
# sill, head: the window's lower and upper edge in metres; pole: the sign's column; tin: the row of the saucer's rim; truck: its left column and lowest row; dog: the same; way: the drifting light's path
PLAN = {
    True: dict(hz=42, eye=2.2, head=3.02, k=(5.0, 4.4), corner=29, end=61, side=24, pole=17, tin=23, truck=(41, 56), dog=(28, 61), vp=8, slope=0.80,
               sky=[(0, 1.2), (12, 1.9), (24, 3.2), (34, 5.2), (42, 7.0)],
               left=[(0, 31), (3, 30), (5, 31.4), (7, 35), (9, 39), (11, 42)], right=[(8, 42), (10, 40.6), (14, 39), (20, 37), (25, 35.4), (31, 32), (38, 30.6), (43, 27), (47, 25.7), (50, 25.9), (53, 27.6), (57, 29.6), (64, 28.6)],
               milky=((-8, 36), (50, -12), 7.5)),
    False: dict(hz=46, eye=2.2, head=3.24, k=(4.5, 4.0), corner=29, end=61, side=24, pole=17, tin=36, truck=(41, 58), dog=(28, 62), vp=8, slope=0.80,
                sky=[(0, 1.0), (14, 1.7), (25, 2.9), (37, 5.0), (46, 7.0)],
                left=[(0, 37), (3, 36), (5, 37.4), (7, 40), (9, 43.4), (11, 46)], right=[(8, 46), (10, 44.8), (14, 43.2), (20, 41.4), (25, 40), (31, 37.4), (38, 36.4), (44, 34), (48, 33), (52, 33.6), (57, 35.4), (64, 34.4)],
                milky=((-10, 34), (58, -8), 7.0)),
}
# the drifting light, pose by pose: up from behind the left range, over the sign, still for a while above the diner, away behind the range at the right
WAY = {True: {4: (4, 31), 5: (4, 28), 6: (5, 24), 7: (7, 20), 8: (10, 17), 9: (14, 14), 10: (18, 12), 11: (23, 12), 12: (27, 13), 13: (30, 14), 14: (32, 15), 23: (34, 14), 24: (38, 13), 25: (43, 14), 26: (47, 17), 27: (51, 21), 28: (53, 25), 29: (54, 28)},
       False: {4: (4, 37), 5: (4, 34), 6: (6, 32), 7: (8, 31), 8: (11, 30), 9: (15, 29), 10: (19, 29), 11: (23, 29), 12: (27, 29), 13: (30, 30), 14: (32, 30), 23: (34, 30), 24: (38, 29), 25: (43, 29), 26: (47, 30), 27: (51, 31), 28: (53, 33), 29: (54, 35)}}
for _w in WAY.values():
    _w.update({p: _w[14] for p in range(15, 23)})


BRIGHT = {True: [], False: []}


def back(art):
    """The empty night: sky, Milky Way, stars, ranges, valley, road."""
    P = PLAN[art]
    T = Tones()
    s = sky_steps(P['sky'], YY)
    # the Milky Way: a leaning band of unequal grains with a dark rift that wanders along it
    (x0, y0), (x1, y1), wide = P['milky']
    long = np.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    a, d = (XX - x0) * ux + (YY - y0) * uy, (XX - x0) * -uy + (YY - y0) * ux
    d = d + 5.0 * (vn(a, 0 * a, 17.0, 3) - 0.5)
    w = wide * (0.8 + 0.5 * vn(a, 0 * a, 13.0, 8))
    glow = np.exp(-(d / w) ** 2) * (0.55 + 0.9 * vn(XX, YY, 6.0, 5))
    rift = np.exp(-((d - 1.2 + 4.0 * (vn(a, 0 * a, 9.0, 21) - 0.5)) / (0.9 + 1.6 * vn(a, 0 * a, 7.0, 31))) ** 2) * (vn(a, 0 * a, 10.0, 41) > 0.3)
    glow = glow * (1 - 0.75 * rift) * np.clip((P['hz'] - 5 - YY) / 12, 0, 1)
    s = s + (3.3 if art else 2.9) * glow + 1.5 * glow * (_hash(XX, YY, 4) - 0.45)
    T.put(YY >= 0, 'nv_night', s)
    # stars: thicker along the band, most of them faint, a few bright; none touches another, and none lies in the drifting light's way
    taken = []
    for i in range(900):
        x, y, m = int(_hash(i, 1, 9) * 64), int(_hash(i, 2, 9) * (P['hz'] - 5)), float(_hash(i, 3, 9))
        near = 2 if m < 0.6 else 4
        if _hash(i, 4, 9) > 0.35 + 0.9 * glow[y, x] or any(abs(x - u) < near and abs(y - v) < near for u, v in taken) or len(taken) >= (105 if art else 60):
            continue
        if (not art and 11 <= x <= 53 and 3 <= y <= 25) or any(abs(x - u) < 4 and abs(y - v) < 5 for u, v in WAY[art].values()) or (abs(x - P['pole']) < 12 and abs(y - P['tin']) < 6):
            continue
        taken.append((x, y))
        if m < 0.6:
            T.dot(x, y, 'nv_night', 4.4 + 4.6 * m + 0.9 * (y > 22))
        elif m < 0.86:
            T.dot(x, y, 'nv_night', 8.2)
        else:
            T.dot(x, y, ('nv_ice', 'nv_ice', 'nv_lamp')[i % 3], 9.4)
            BRIGHT[art].append((x, y))
    # the ranges, blackest near us
    r = curve(P['right'], XX[0]) + 0.5 * (vn(XX[0], 0 * XX[0], 3.0, 6) - 0.5)
    on = YY >= r
    T.put(on, 'nv_nightrange', whole(1.4 + 1.6 * np.clip((YY - r) / 14, 0, 1) - 0.8 * (vn(XX + 0.8 * YY, YY * 0.5, 5.0, 12) > 0.55), 2))
    on = YY >= curve(P['left'], XX[0]) + 0.8 * (vn(XX[0], 0 * XX[0], 2.6, 2) - 0.5)
    T.put(on & (XX < 14), 'nv_nightrange', whole(0.8 + 1.4 * np.clip((YY - 36) / 12, 0, 1), 2))
    return T


def ground(T, art):
    """Sage flat, the road to its point, the gravel lot with the light that falls out of the windows."""
    P = PLAN[art]
    hz, dr = P['hz'], YY + 0.5 - P['hz']
    on = YY >= hz
    n = vn(XX, YY * 2.2, 3.0, 7)
    T.put(on, 'nv_nightrange', whole(4.6 - 0.24 * dr + 1.2 * (n - 0.5), 4))
    # the gravel, lit from the windows: how far in front of the wall, in metres
    far = P['eye'] / np.maximum(dr, 0.3)          # depth in units of the focal length
    wall = P['eye'] / (P['eye'] * np.interp(XX, [P['corner'], P['end']], P['k']))
    out = np.clip((wall - far) / wall, 0, 1)
    side = np.clip((XX - P['corner'] + 9 + 16 * out) / 9, 0, 1)
    lit = np.exp(-out * 1.5) * ease(side) * (dr > 7) * ease((P['end'] + 3 - XX + 4 * out) / 5)
    lot = (XX + 0.5 >= P['vp'] + P['slope'] * dr) & (dr > 6.4)
    T.put(lot, 'nv_lotgravel', whole(1.5 + 6.2 * lit + 0.5 * (_hash(XX, YY, 3) > 0.86) * (0.4 + lit) + 1.0 * (vn(XX, YY * 2.4, 5.0, 17) - 0.5), 2))
    # the road: 7.3 m, one point, a dashed yellow line and pale edges
    e1, e0 = P['vp'] + P['slope'] * dr, P['vp'] + (P['slope'] - 7.3 / P['eye']) * dr
    road = on & (XX + 0.5 < e1) & (XX + 0.5 > e0)
    T.put(road, 'nv_asphalt', whole(1.9 + 0.045 * dr + 0.7 * lit * 2 + 0.5 * (n - 0.5), 2))
    edge = P['vp'] + (P['slope'] - 0.07) * dr
    T.put(on & (np.abs(XX + 0.5 - edge) < 0.3 + 0.022 * dr) & (dr > 1), 'nv_asphalt', whole(5.0 + 1.2 * lit, 2))
    mid = P['vp'] + (P['slope'] - 3.65 / P['eye']) * dr
    z = P['eye'] / np.maximum(dr, 0.3) * 60
    T.put(on & (np.abs(XX + 0.5 - mid) < 0.35 + 0.02 * dr) & ((z % 12 < 7) | (dr < 4)) & (dr > 0.6), 'nv_paint_yellow', 3.6)
    # sage beyond the road's shoulder
    for x, y, w in ((12, hz + 2, 2), (15, hz + 6, 3), (20, hz + 3, 2), (22, hz + 6, 3)):
        T.put((XX >= x) & (XX < x + w) & (YY == y), 'nv_sage', 1.0)
        T.put((XX >= x) & (XX < x + w - 1) & (YY == y - 1), 'nv_sage', 1.8)


def at(P, x, h):
    """The row of a height h (metres) on the diner's front, at column x."""
    return P['hz'] + (P['eye'] - h) * np.interp(x, [P['corner'], P['end']], P['k'])


def shell(T, art):
    """The diner: a low box with a flat roof, seen at an angle: its long glazed front, and the end with the door toward the road."""
    P = PLAN[art]
    c, e, s = P['corner'], P['end'], P['side']
    top, foot = at(P, XX, 3.7), at(P, XX, 0)
    front = (XX >= c) & (XX <= e) & (YY + 0.5 > top) & (YY + 0.5 < foot)
    T.put(front, 'nv_painttin', whole(3.0 - 0.5 * ((XX - c) % 3 == 0), 2))
    T.put(front & (YY + 0.5 > at(P, XX, 0.22)), 'nv_steel', 1.6)
    # the end wall runs back to the left
    q = (c - XX) / (c - s)
    t2, f2 = at(P, c, 3.7) + 1.4 * q, at(P, c, 0) - 2.0 * q
    end = (XX < c) & (XX >= s) & (YY + 0.5 > t2) & (YY + 0.5 < f2)
    T.put(end, 'nv_painttin', 1.6)
    # the roof's edge: a cream band above a shaded soffit
    lid = (XX >= s - 1) & (XX <= e) & (YY + 0.5 > np.where(XX < c, t2 - 1.4, top - 1.4)) & (YY + 0.5 < np.where(XX < c, t2 + 0.8, top + 0.8))
    T.put(lid, 'nv_paint_cream', whole(np.where(XX < c, 2.0, 4.0), 2))
    T.put(lid & ~shifted(lid, 0, 1), 'nv_paint_cream', whole(np.where(XX < c, 3.0, 5.6), 2))
    # the door in the end wall, its glass lit
    door = (XX >= s + 1) & (XX <= s + 3) & (YY + 0.5 > at(P, c, 2.3) + 1.0 * q) & end
    T.put(door, 'nv_lamp', whole(6.4 - 0.12 * (YY - at(P, c, 2.3)), 2))
    glass = (XX >= c + 2) & (XX <= e - 2) & (YY + 0.5 > at(P, XX, P['head'])) & (YY + 0.5 < at(P, XX, 0.65))
    return glass


# ---- the people inside, the light, the dog
G_HEAD = ['.hhhh..',
          'hhhhs..',
          'hhses..',
          'hhssss.',
          '.hsss..']
GUEST = {'rest': G_HEAD + ['.jjs...', 'jjjj...', 'jJjjjjs', 'jJJJ...', '.ddddd.'],
         'sip': ['.hhhh..',
                 'hhhhs..',
                 'hhsesC.',
                 'hhsssCC',
                 '.hsssCs',
                 '.jjsjj.',
                 'jjjjj..',
                 'jJJJ...',
                 'jJJJ...',
                 '.ddddd.']}
C_BODY = ['.wkkw.', 'wwaaww', 'kwaawk']
COOK = {'side': ['.cccc.', 'cckkkh', '.kekhh', 'kkkkh.'] + C_BODY,
        'front': ['.ccccc', '.kkkkk', '.kekek', '..kkk.'] + C_BODY}
INK = dict(h=('nv_hair', 1.0), s=('nv_skin', 4.4), e=('nv_hair', 0.0), j=('nv_denim', 4.0), J=('nv_denim', 2.6), d=('nv_denim', 1.4), C=('nv_cloth_white', 9.0),
           c=('nv_cloth_teal', 4.4), k=('nv_skin', 6.0), w=('nv_paint_blue', 4.0), a=('nv_cloth_white', 8.0))
SIPS = (12, 13, 14, 15, 24, 25, 26)


def inside(T, art, p, glass):
    """What the window shows: the guest on a stool, the cook behind the counter, the cup and the pot, a shelf. Drawn apart and laid in through the glass."""
    P = PLAN[art]
    c = P['corner']
    S = int(np.floor(at(P, c + 8, 0.65) - 0.5))       # the lowest row of glass
    G = T.copy()
    G.put(glass, 'nv_lamp', whole(6.8 + 0.12 * (S - YY) - 0.03 * np.abs(XX - c - 12), 2))
    # a shelf with cups, far back
    G.put(glass & box(c + 23, S - 7, c + 29, S - 7), 'nv_timber', 5.0)
    for x, n, v in ((25, 'nv_cloth_red', 5.4), (26, 'nv_cloth_red', 4.6), (28, 'nv_cloth_white', 9.6)):
        G.dot(c + x, S - 8, n, v)
    # the counter: a cream top on a dark wooden front
    G.sprite(COOK['front' if p >= 29 else 'side'], c + 15, S - 4, INK)
    G.put(glass & box(c + 11, S - 2, c + 22, S), 'nv_timber', whole(4.2 - 0.8 * ((XX - c) % 4 == 0), 2))
    G.put(glass & box(c + 10, S - 3, c + 22, S - 3), 'nv_paint_cream', 8.4)
    # the pot, and the cup when it stands on the counter
    pours = 2 <= p <= 6
    x, y = c + 12 + (not pours), S - 5 - 2 * pours
    G.put(box(x, y, x + 1, y + 1), 'nv_beans', 1.6)
    G.dot(x + 1, y, 'nv_steel', 5.0)
    G.dot(x + 2, y + 1, 'nv_skin', 5.4)
    if pours:
        G.dot(c + 15, S - 6, 'nv_paint_blue', 4.0)
        G.dot(c + 11, S - 6, 'nv_beans', 2.6)
    G.dot(c + 6, S, 'nv_steel', 4)
    G.dot(c + 5, S, 'nv_steel', 2.6)
    G.sprite(GUEST['sip' if p in SIPS else 'rest'], c + 3, S - 1, INK)
    if p not in SIPS:
        G.put(box(c + 10, S - 5, c + 11, S - 4), 'nv_cloth_white', whole(9.6 - 2.0 * (XX > c + 10) - 0.8 * (YY > S - 5), 2))
    for i, name in enumerate(G.names):
        T.put(glass & (G.name == i), name, G.step)
    T.put(glass & (XX == c + 23), 'nv_steel', 2.4)


TRUCK = ['........mmmmmm.......',
         '.......mGgmggGm......',
         '.......mGgmggGm......',
         '.MMMMMMMGgmggGmTTTTTT',
         'mbbbbbbbbbbbbbmbbbbbb',
         'lbbkkkbbbbhbbbmbkkkbb',
         'mdkkkkkdddddddmkkkkkd',
         'sskkokksssssssskkokks',
         '..kkkkk........kkkkk.',
         '...kkk..........kkk..']


def truck(T, art):
    x, foot = PLAN[art]['truck']
    T.lift(np.hypot((XX - x - 10) / 12.0, (YY - foot) / 1.6) < 1, -2.4)
    T.sprite(TRUCK, x, foot, dict(m=('nv_paint_red', 4.4), M=('nv_paint_red', 6.0), b=('nv_paint_red', 3.4), d=('nv_paint_red', 2.0), g=('nv_lamp', 5.6), G=('nv_lamp', 4.6), T=('nv_paint_red', 5.6), h=('nv_chrome', 5),
                                  k=('nv_asphalt', 0.6), o=('nv_chrome', 4.0), s=('nv_steel', 1.0), l=('nv_chrome', 6.0)))


def sign(T, art, glow=0.0):
    """The tin saucer on its pole: a lens with a deep belly and a low glass cabin, tilted as if it were coming in, a rose tube round its rim. `glow`: its lamps' slow answer, 0 to 1."""
    P = PLAN[art]
    x, y = P['pole'], P['tin']
    foot = P['hz'] + 10
    T.put(box(x, y + 2, x + 1, foot), 'nv_steel', whole(3.4 - 1.4 * (XX > x) + (1.6 + 2.0 * glow) * np.clip(1 - (YY - y) / 7, 0, 1), 2))
    T.dot(x - 1, y + 3, 'nv_steel', 3.4)
    T.dot(x + 2, y + 3, 'nv_steel', 2.6)
    u = XX - x - 0.5
    v = YY - y + np.round(u * 0.16)
    T.put((v >= -3) & (v < 0) & ((u / 3.8) ** 2 + ((v + 0.6) / 2.7) ** 2 < 1), 'nv_neonteal', whole(4.4 - 0.5 * u + 0.6 * (v < -2), 2))
    T.dot(x - 1, y - 3, 'nv_ice', 9)
    T.put((v == -1) & (np.abs(u) < 6.6), 'nv_painttin', whole(6.4 - 0.2 * u, 2))
    T.put((v == 1) & (np.abs(u) < 6.6), 'nv_painttin', whole(4.0 - 0.2 * u, 2))
    T.put((v == 2) & (np.abs(u) < 4.6), 'nv_painttin', 3.0 + 1.6 * glow)
    T.put((v == 0) & (np.abs(u) < 8.6), 'nv_neonrose', 6.4 + 1.2 * glow)
    for i in (-4.5, -1.5, 1.5, 4.5):
        T.put((v == 1) & (u == i), 'nv_lamp', 5.0 + 4.6 * glow)


BODY = ['..mmmmmmmr..',
        '..mmmmmdmmr.',
        '.ppmppmpppTT']
DOG = {'lie': ['..E..rrr....',
               '.mmERmmmmr..',
               'memmRmmdmmr.',
               'nwwppp.pppTT'],
       'left': ['..EE........',
                '.memE.......',
                'nwwmE.......',
                '..wmR.rrr...'] + BODY,
       'up': ['n.EE........',
              'wwemE.......',
              '.wmmE.......',
              '..mmR.rrr...'] + BODY,
       'right': ['..EE........',
                 '..Emem......',
                 '..Emmwwn....',
                 '..Rmw.rrr...'] + BODY}


def dog(T, art, p):
    x, foot = PLAN[art]['dog']
    kind = 'left' if 7 <= p <= 10 or p == 30 else 'up' if 11 <= p <= 23 else 'right' if 24 <= p <= 29 else 'lie'
    T.lift(np.hypot((XX - x - 6) / 6.5, (YY - foot) / 1.3) < 1, -1.6)
    T.sprite(DOG[kind], x, foot, dict(R=('nv_cloth_red', 5.0), m=('nv_coyote', 6.0), r=('nv_drygrass', 7.4), d=('nv_coyote', 4.0), E=('nv_coyote', 2.0), w=('nv_cloth_white', 7.6), n=('nv_hair', 0), e=('nv_hair', 0), p=('nv_coyote', 6.6), T=('nv_coyote', 4.4)))


def visitor(im, art, p):
    """The far point of light: a small round glow, steady, in front of the sky and behind the ranges."""
    if p not in WAY[art]:
        return
    x, y = WAY[art][p]
    clear = _sky(art)
    for dx in range(-1, 3):
        for dy in range(-1, 3):
            a = {(0, 0): 1.0, (1, 0): 0.8, (0, 1): 0.8, (1, 1): 0.6}.get((dx, dy), 0.0 if dx in (-1, 2) and dy in (-1, 2) else 0.14)
            u, v = x + dx, y + dy
            if 0 <= u < N and 0 <= v < N and clear[v, u]:
                im[v, u] = im[v, u] * (1 - a) + a * np.array(rgb('#FFF2CE'), float)


def _sky(art):
    return still(art)[2]


_STILL = {}


def still(art):
    if art not in _STILL:
        T = back(art)
        open_sky = ~T.isa('nv_nightrange')
        ground(T, art)
        _STILL[art] = (T, shell(T, art), open_sky)
    return _STILL[art]


def scene(p, art):
    T, glass, _ = still(art)
    T = T.copy()
    # a few bright stars dim and come back, once a loop each, slowly
    for i, (x, y) in enumerate([q for q in BRIGHT[art] if art or not (9 <= q[0] <= 55 and q[1] < 29)][:5]):
        a = 2 + 5 * i % 21
        T.step[y, x] -= (1.4 if T.isa('nv_lamp')[y, x] else 3.0) * swell(p, a, a + 4, a + 5, a + 9)
    inside(T, art, p, glass)
    truck(T, art)
    dog(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    visitor(im, art, p)
    S = Tones()
    sign(S, art, swell(p, 15, 18, 20, 25))
    S.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 66)) >= 4.55
    skies = {'night': [(y, pk.shade('nv_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
