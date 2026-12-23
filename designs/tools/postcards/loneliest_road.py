"""loneliest-road: a two-lane road dead straight across a sagebrush basin between snowy ranges, one truck, and a raven on a fence post that watches it come; Nevada, on a 64x64 LED panel.

The picture. We stand on a low bank beside the road, our eyes well above its surface. It runs away from us, goes over the brow of a near swell and drops out of sight into a dip, comes back a third as wide, and climbs
the long slope in pieces, each fainter than the last, until the haze takes it short of the far range. A steep snowy range stands close at the left, a longer and gentler one further off at the right. Flat-bottomed clouds stand in a pale afternoon sky and their shadows cross the basin.
Near us, at the right, a grey split fence post leans, one slack wire going off it, with a raven on top: blue-black, a violet patch on the wing, a heavy bill, a shaggy throat.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A glint appears at the end of the road. It grows into a red and cream truck, sinks into the dip and is gone for two poses while the raven stretches up
to look for it; it comes up over the brow, grows pose by pose in its own lane, on our left, and goes past. The raven leans, fluffs its throat and croaks at it twice; the wash ruffles its back, bends the sage and pulls a tumbleweed
across the road after the truck. The raven looks down at the tumbleweed as it bounces by, the dust settles, and it looks back up the empty road.

How the loop closes. The truck leaves for good: cab, box and tail slide out past the left edge. The road stands empty for eight poses (about 2.4 s), and the next glint appears far away at the end of the road. The tumbleweed comes in at the
right edge and goes out at the left. The cloud shadows drift by one repeat of their pattern, 48 columns, in a loop.

How it is drawn. The road, the ground and the truck share one camera in metres (`PLAN`, `land`, `row_at`): `high` says how far the ground lies below the eye at each distance, so the dip hides what is in it. Near us the truck is a box in
metres that each pixel looks at along its own ray (`truck`); beyond 64 m it is drawn by hand (`TINY`). The raven is a jointed figure of outlines (`raven`, `BIRD`): body lean, head place and tilt, throat, bill and blown feathers.

The face. The eye level is six rows lower, the ranges stay under the date, the raven is drawn smaller with its head below row 28, and the clouds stand to the sides. The dark text pair stands on plain sky.

Facts, from written sources. Highway 50 crosses Nevada through a row of wide desert valleys, long straights with a mountain pass between each and the next (travel guides, a road atlas site). A raven is 56-69 cm long, larger and
heavier in the bill than a crow, with a wedge-shaped tail, shaggy throat feathers and a deep croak (two bird guides).

Scale. Paved road 7.4 m, lanes on the right-hand side of the road. Truck 9.4 m long, 2.5 m wide, 3.7 m high, a plain invented box lorry: 8 rows high at 37 m, 18 at 16 m. The raven sits about 2.5 m from the eye: 1 px is about 2.2 cm on the face.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'loneliest-road'
FRAMES, SPEED = 48, 200
META = {"title": "The Loneliest Road", "category": "nature",
        "description": "A two-lane road runs dead straight across a sagebrush basin in Nevada, dips out of sight and comes back smaller below a far range. A raven on an old fence post watches the only truck come, croaks at it as it passes, "
                       "and has the road to itself again. #nevada #raven #pixelart"}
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
    # weathered wood gone silver, violet blue in shade (from Bristlecones in Snow)
    'nv_silverwood': pk.make_ramp(['#26264E', '#4A4C74', '#7C7E98', '#AFAFB4', '#DAD4C8', '#F8F2E2']),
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


# ---- the camera: metres to pixels

# eye: the row of eye level; at: the column the road runs to; f: pixels a metre at one metre off; high: how far the ground lies below the eye at each distance (metres, metres)
PLAN = {
    True: dict(eye=34.0, at=25.0, f=80.0, high=[(0, 4.2), (14, 4.2), (26, 4.5), (40, 5.1), (50, 5.7), (54, 8.5), (61, 12.2), (69, 11.8), (80, 8.9), (112, 11.2), (170, 14), (300, 17), (600, 15), (1100, 2), (2200, -46)],
               sky=[(0, 2.2), (8, 3.0), (16, 4.2), (25, 6.2), (33, 7.6)], post=(50, 49), size=1.22),
    False: dict(eye=40.0, at=27.0, f=80.0, high=[(0, 4.2), (14, 4.2), (26, 4.4), (40, 4.8), (50, 5.3), (54, 8.0), (61, 11.6), (69, 11.2), (80, 8.2), (112, 10.2), (170, 12.6), (300, 15), (600, 13), (1100, 0), (2200, -50)],
                sky=[(0, 2.6), (15, 3.1), (24, 3.9), (31, 5.5), (38, 7.2)], post=(52, 48), size=1.0),
}
ROAD, HALF = -3.9, 3.7                              # the middle of the road, metres left of us, and half its paved width
LANE = -5.8                                         # the middle of the lane that comes towards us, on our left
CREST = 50.0                                        # beyond this the road goes down out of sight


def height(z, art):
    P = PLAN[art]['high']
    return np.interp(np.log(np.maximum(z, 1.0)), [np.log(max(a, 1.0)) for a, _ in P], [b for _, b in P])


def row_at(z, art):
    P = PLAN[art]
    return P['eye'] + P['f'] * height(z, art) / z


_LAND = {}


def land(art):
    """For each pixel the distance of the ground seen there (0: sky), with a little roll across the near swell so that its brow is not ruled."""
    if art not in _LAND:
        P = PLAN[art]
        z = np.exp(np.linspace(np.log(5.0), np.log(2200.0), 1600))
        out = np.zeros((N, N))
        for c in range(N):
            roll = (0.9 * np.sin(c / 7.0 + 1.0) + 0.7 * np.sin(c / 3.7)) * np.clip(abs(c - P['at'] + 5) / 14.0 - 0.3, 0, 1) - 1.6 * np.clip((c - 34) / 30.0, 0, 1)
            r = row_at(z, art) + roll * np.exp(-((np.log(z) - np.log(44)) / 0.5) ** 2)
            top = np.minimum.accumulate(r)
            for y in range(N):
                k = np.searchsorted(-top, -(y + 0.5))
                if k < len(z):
                    out[y, c] = z[k]
        _LAND[art] = out
    return _LAND[art]


# ---- what stands still

# skylines: (column, row); summits: (column, row, how the ridge below it leans, columns a row)
RANGES = {
    True: dict(far=[(0, 27), (8, 26), (14, 27.6), (18, 26), (22, 27), (26, 24.8), (30, 26), (34, 24.6), (39, 26.4), (45, 25), (52, 27), (64, 26)],
               left=[(-1, 14.4), (1.5, 12.4), (3.6, 15), (5, 14.6), (7.4, 17.6), (9, 16.8), (11, 20.4), (13, 21), (15, 24.4), (17, 26.6), (19, 29.4), (21, 32)],
               right=[(33, 32), (36, 29.4), (39, 27), (42, 25.6), (44, 24), (47, 23.4), (50, 21), (52, 21.6), (55, 19.4), (58, 20.4), (61, 18.6), (64, 19.8)]),
    False: dict(far=[(0, 33), (8, 32), (14, 33.4), (18, 32), (22, 33), (26, 31), (30, 32.2), (34, 30.8), (39, 32.4), (45, 31), (52, 33), (64, 32)],
                left=[(-1, 23), (1.5, 20.6), (3.6, 23.6), (5, 23), (7.4, 26), (9, 25.6), (11, 29), (13, 29.6), (15, 32), (17, 33.6), (19, 36), (21, 38)],
                right=[(35, 38), (38, 35.6), (41, 33.4), (44, 32), (47, 31), (50, 29.4), (52, 30), (55, 27.6), (58, 28.6), (61, 26.6), (64, 27.6)]),
}


def mountains(T, on, line, lean, snow, seed_, art, deep, haze=0.0):
    """A snowy range: from each summit of the skyline a ridge runs down, snow lit on its left and blue on its right; rock comes through lower down and at the steep places."""
    top = curve(line, XX + 0.5)
    pts = sorted(line)
    peaks = [pts[i] for i in range(1, len(pts) - 1) if pts[i][1] <= pts[i - 1][1] and pts[i][1] <= pts[i + 1][1]]
    d = YY + 0.5 - top
    side = np.full((N, N), 99.0)
    for i, (x, y) in enumerate(peaks):
        k = lean * (0.5 + 0.9 * _hash(i, 3, seed_))
        off = XX + 0.5 - x - k * (YY - y) - 1.6 * (vn(XX * 0 + i * 9, YY / 2.6, 1.0, seed_) - 0.5)
        side = np.where(np.abs(off) < np.abs(side), off, side)
    lit = side < 0
    u = XX + 0.5 + 0.55 * d * np.where(lit, 1, -1)
    fold = vn(u / 2.8, d / 14.0, 1.0, seed_ + 1)                         # gullies and spurs fan out from the skyline: snow lies down the one in tongues, rock stands out on the other
    T.put(on, 'nv_range', whole(np.where(lit, 5.0, 3.5) + haze + 0.08 * d + 0.9 * (fold - 0.5), 2))
    tongue = d < snow * (0.35 + 1.15 * fold)
    T.put(on & tongue, 'nv_snow', whole(np.where(lit, 6.4 - 0.10 * d, 2.8 + 0.7 * (fold > 0.5)) + 0.5 * haze, 4))


CLOUDS = {   # flat-bottomed clouds: the row of the base, then heads as (column, rows above the base, half width, height)
    True: [(9.5, [(36, 0, 4, 2.4), (41, 1.8, 3.6, 3.6), (47, 2.8, 4.6, 4.8), (53, 3.4, 3.2, 3), (57, 1.4, 3.8, 3.2), (62, 0, 3.4, 2)]), (6.5, [(3, 0, 4, 2.6), (8, 1, 4, 4), (13, 0, 3.6, 2.4)]), (18.5, [(24, 0, 4, 1.6), (29, 0.6, 3, 2.8), (33, 0, 3, 1.4)])],
    False: [(12.5, [(52, 0, 3, 2.4), (56, 2, 3.2, 3.4), (61, 3, 4, 4.8)]), (16.5, [(0, 0.6, 4, 4), (5, 0.4, 3.6, 3), (9.4, 0, 3, 2)]), (29.5, [(24, 0, 3, 1.6), (29, 0.4, 3.2, 2.6), (34, 0, 4, 1.4)])],
}


def clouds(T, art):
    for n, (base, heads) in enumerate(CLOUDS[art]):
        on, light = np.zeros((N, N), bool), np.full((N, N), -9.0)
        for x, up, w, h in heads:
            q = ((XX + 0.5 - x) / w) ** 2 + ((YY + 0.5 - base + up) / h) ** 2
            m = (q < 1) & (YY < base)
            on |= m
            light = np.where(m, np.maximum(light, (1 - q) * 0.4 - (XX + 0.5 - x) / w * 0.8 - (YY + 0.5 - base + up) / h * 1.0), light)
        low = base - YY
        T.put(on, 'nv_overcast', whole(6.4 + 1.6 * np.clip(light, -1.2, 1.1) - 1.2 * (low < 2.6) - 0.8 * (low < 1.4), 2))


def basin(T, art):
    """The ground: the far basin in long pale strokes of sage and straw, the near swell warmer and rougher, and the road across both."""
    P, z = PLAN[art], land(art)
    on = z > 0
    X = (XX + 0.5 - P['at']) * z / P['f']
    far = z > CREST * 1.25
    dist = np.log(np.maximum(z, 1))
    streak = vn(XX / 7.0, YY / 1.1, 1.0, 20)
    off = np.clip((dist - 4.5) / 2.9, 0, 1)                              # 0 just past the brow, 1 at the foot of the far range
    T.put(on & far, 'nv_sage', whole(3.5 + 2.6 * off + 1.1 * (streak - 0.5), 2))
    T.put(on & far & (vn(XX / 4.0, YY / 0.9, 1.0, 21) > 0.77) & (off > 0.10), 'nv_drygrass', whole(4.0 + 1.8 * off, 2))
    T.put(on & far & (off < 0.75) & (_hash(np.floor(XX / 2), YY, 25) > 0.90), 'nv_sage', whole(2.6 + 2.6 * off, 2))
    near = on & ~far
    calm = vn(XX / 7.0, YY / 2.4, 1.0, 22)
    T.put(near, 'nv_drygrass', whole(3.9 + 0.9 * (calm - 0.5) + 0.5 * (z > 34), 2))
    T.put(near & (calm > 0.62), 'nv_clay', whole(4.1 + 0.4 * (z > 34), 2))
    for i in range(44):                                                 # tufts of dry grass: two or three blades, a dark foot
        x, y = int(_hash(i, 1, 26) * N), int(P['eye'] + 8 + _hash(i, 2, 26) * (N - P['eye'] - 8))
        if y < N and near[y, x]:
            tall = 1 + int((y - P['eye']) / 12)
            T.dot(x, y, 'nv_drygrass', 2.8)
            for h in range(1, tall + 1):
                T.dot(x + (h > 1) * (1 if i % 2 else -1), y - h, 'nv_drygrass', 5.0 + 0.6 * h)
    return X, z


def road(T, art):
    P, z = PLAN[art], land(art)
    X = (XX + 0.5 - P['at']) * z / P['f']
    on = z > 0
    thin = 0.52 * z / P['f']                                             # never thinner than a pixel
    off = X - ROAD
    T.put(on & (z < 62) & (np.abs(off + 0.12 * np.sin(YY * 1.3)) < np.maximum(HALF + 1.0, thin)), 'nv_clay', whole(4.6 + 1.0 * (vn(XX / 2.0, YY / 1.0, 1.0, 30) - 0.5), 2))      # gravel shoulders
    pave = on & (np.abs(off) < HALF) & (z < 62)
    T.put(pave, 'nv_asphalt', whole(3.7 + 0.5 * (np.abs(np.abs(off) - 1.9) < 0.9) + 0.6 * (vn(XX / 5.0, YY / 1.3, 1.0, 31) - 0.5) + 1.0 * np.clip((z - 18) / 30.0, 0, 1), 2))
    wide = np.maximum(0.09, thin * 0.96)
    near = z < CREST * 1.25
    T.put(pave & near & (np.abs(np.abs(off) - 3.4) < wide) & (z < 40), 'nv_asphalt', 7.4)       # the worn white edge lines
    seam = np.abs(off - 1.6 - 1.1 * np.sin(z * 0.55) - 0.5 * np.sin(z * 1.7)) < 0.5 * z / P['f']         # a tar seam wandering down the lane
    T.put(pave & (z < 24) & seam, 'nv_asphalt', 2.4)
    dash = (z - 10.6) % 11.0 < 5.0
    T.put(pave & near & (np.abs(off) < wide) & dash, 'nv_paint_yellow', 5.0)


FAR = dict(wide=1.1, tone=5.6, fall=0.1, start=0.0, rise=0.12, gap=(205, 270), end=1400.0, edge=0.6)


def far_road(im, T, was, art, p):
    """The road beyond the dip, laid into the ground and not on it: each row starts from the sage and straw of its own place, cloud shadow and all, and takes a share of grey that shrinks row by row until nothing is left of it below the
    far range. A second, shallow dip hides one stretch, and a darker edge of sage follows it on the right. `was`: the tones before the truck and the bushes, which stay on top."""
    P, z = PLAN[art], land(art)
    thin = 0.55 * z / P['f']
    off = (XX + 0.5 - P['at']) * z / P['f'] - ROAD
    free = (z > 62) & (z < FAR['end']) & (T.step == was.step) & (T.name == was.name)
    brow = np.where((z > 62).any(0), np.where(z > 62, YY, 0).max(0), 0)[int(P['at']) - 2]          # the lowest row of the far basin beside the road
    share = np.clip(1 - FAR['start'] - FAR['rise'] * (brow - YY), 0.0, 1) * ~((z > FAR['gap'][0]) & (z < FAR['gap'][1]))
    half = np.maximum(HALF * FAR['wide'], thin)
    on = free & (np.abs(off) < half)
    grey = colours('nv_asphalt', FAR['tone'] - FAR['fall'] * (brow - YY))
    under = im @ [0.299, 0.587, 0.114]                                   # in its upper half the road is never lighter than the ground it lies on
    grey = np.where((z > 200)[..., None], grey * np.minimum(1, 0.94 * under / (grey @ [0.299, 0.587, 0.114]))[..., None], grey)
    im[on] = (im * (1 - share[..., None]) + grey * share[..., None])[on]
    side = free & (off >= half) & (off < half + z / P['f'])
    im[side] = (im * (1 - 0.22 * FAR['edge'] * share[..., None]))[side]


def bush(T, x, foot, wide, high, seed_, lean=0.0, dim=0.0):
    """A sagebrush: a dark heart, uneven tufts that lean apart, silver green where they face the low sun at the left."""
    if wide < 2.2:
        T.dot(x, foot, 'nv_sage', 3.0 - dim)
        T.dot(x - 1, foot, 'nv_sage', 4.8 - dim)
        if _hash(seed_, 9, 2) > 0.4:
            T.dot(x, foot - 1, 'nv_sage', 5.4 - dim)
        return
    tops = {}
    for c in range(int(np.floor(x - wide / 2)), int(np.ceil(x + wide / 2)) + 1):
        a = (c + 0.5 - x) / (wide / 2 + 0.3)
        if abs(a) < 1:
            tops[c] = high * (1 - a * a) ** 0.7 * (0.50 + 0.45 * vn((c - np.floor(x)) / 2.4, 0.0, 1.0, seed_) + 0.35 * _hash(c - np.floor(x), 1, seed_))
    for c, tall in tops.items():
        a = (c + 0.5 - x) / (wide / 2)
        n = max(1, int(round(tall)))
        for j in range(n):
            q = (j + 0.5) / max(high, 1)
            clump = vn((c - np.floor(x)) / 2.2, j / 1.5, 1.0, seed_ + 5) - 0.5
            tone = 2.3 + 2.4 * q - 1.3 * a + 4.2 * clump + 1.0 * (j == n - 1) - 1.2 * (j == 0)
            straw = j == n - 1 and _hash(c - np.floor(x), 7, seed_) > 0.93
            T.dot(c + lean * q * q, foot - j, 'nv_drygrass' if straw else 'nv_sage', (5.6 if straw else tone) - dim)


# the sagebrush close to us: column, row of its foot, width, height
NEAR = {True: [(36, 52, 6, 3.4, 201), (42, 61, 10, 6, 202), (30, 58, 4, 2.4, 203), (62, 62, 8, 6, 204), (33, 65, 6, 3, 205)],
        False: [(37, 55, 6, 3.4, 201), (43, 62, 10, 6, 202), (32, 60, 4, 2.4, 203), (62, 62, 8, 6, 204)]}


def sages(art):
    """Where the sagebrush stands: thrown over the ground by chance, thick here and thin there, far ones first."""
    P, out = PLAN[art], []
    for i in range(84):
        z = 20.0 * (2.6 ** float(_hash(i, 1, 86)))
        c = float(_hash(i, 2, 86)) * 70 - 3
        X = (c - P['at']) * z / P['f']
        if abs(X - ROAD) < HALF + 2.0 or _hash(np.floor(c / 9), np.floor(np.log(z) * 3), 41) < 0.40 or not 0 <= c < N:
            continue
        zc = land(art)[:, int(c)]
        rows = np.nonzero((zc > 0) & (zc <= z))[0]
        if len(rows):
            m = P['f'] / z * (0.7 + 0.9 * float(_hash(i, 3, 86)))
            out.append((z, c, int(rows[0]), 1.4 * m, 0.85 * m, i))
    for c, r, w, h, i in NEAR[art]:
        out.append((10.0 - r / 100.0, c, r, w, h, i))
    return sorted(out, reverse=True)


# ---- cloud shadows

def cloud_shade(T, art, p):
    """The clouds' shadows on the basin, ragged and flat, drifting one repeat (48 columns) a loop."""
    z = land(art)
    drift = p * 48.0 / BEATS
    u = (np.floor(XX - round(drift)) + 0.0) / 12.0
    y = (YY - PLAN[art]['eye']) / 3.4
    f = pvn(u, y, 4, 50) + 0.30 * (pvn((XX - round(drift)) / 3.0, YY / 1.0, 16, 51) - 0.5)
    on = (z > 40) & (z < 1500) & (f > 0.58)
    T.lift(on, -1.8)


# ---- the truck

FRONT = {0: 37.0, 1: 33.0, 2: 29.4, 3: 26.2, 4: 23.4, 5: 20.8, 6: 18.4, 7: 16.2, 8: 14.0, 9: 11.8, 10: 9.6, 11: 7.4, 12: 5.4,
         20: 1300.0, 21: 850.0, 22: 560.0, 23: 370.0, 24: 250.0, 25: 175.0, 26: 125.0, 27: 94.0, 28: 77.0, 29: 66.0, 30: 58.0, 31: 45.0}     # pose: metres from us to its bumper
WIDE, CAB, BOX = 1.25, 2.3, 9.4                     # half its width, where the cab ends, where the box ends (metres back from the bumper)


TINY = [(700, ['g']), (300, ['c', 'r']), (200, ['cC', 'rR']), (150, ['cC', 'cC', 'rR']), (110, ['ccC', 'bbR', 'rrR']), (85, ['ccC', 'ccC', 'bbR', 'lrR']), (0, ['cccC', 'cccC', 'bbbR', 'rrrR', 'lrlR'])]


def truck(T, art, p):
    """A plain box lorry seen through the same camera as the road: for each pixel the ray meets its front, or its side, at a place in metres."""
    if p not in FRONT:
        return
    P, z0 = PLAN[art], FRONT[p]
    dx, dy = (XX + 0.5 - P['at']) / P['f'], (YY + 0.5 - P['eye']) / P['f']
    if z0 > 64:                                                          # far off, by hand: a glint, then a few pixels of cream over red, the last ones sinking behind the brow
        rows = next(r for d, r in TINY if z0 > d)
        c, r = P['at'] + LANE * P['f'] / z0, int(np.floor(row_at(z0, art)))
        for j, line in enumerate(rows):
            for i, ch in enumerate(line):
                x, y = int(np.floor(c - len(line) / 2 + 0.5)) + i, r - len(rows) + 1 + j
                if land(art)[y, x] == 0 or land(art)[y, x] > 62:
                    T.dot(x, y, *{'g': ('nv_paint_cream', 7.0), 'c': ('nv_paint_cream', 5.0), 'C': ('nv_paint_cream', 3.4), 'r': ('nv_paint_red', 5.4), 'R': ('nv_paint_red', 3.6), 'b': ('nv_glass', 4.0), 'l': ('nv_lamp', 7.6)}[ch])
        return
    hidden = (land(art) > 0) & (land(art) < z0 - 0.5)
    right = LANE + WIDE

    def front(back):
        z = z0 + back
        return dx * z - LANE, height(z, art) - dy * z
    zs = np.where(dx < 0, right / np.minimum(dx, -1e-6), 1e9) - z0         # the side: metres back from the bumper
    up = height(np.clip(zs + z0, 1, 2000), art) - dy * (zs + z0)
    one = z0 / P['f']                                                     # metres in a pixel at the bumper
    free = ~hidden
    # the box: its front above the cab, then its side
    a, b = front(CAB + 0.2)
    m = free & (np.abs(a) < WIDE) & (b > 1.0) & (b < 3.75)
    T.put(m, 'nv_paint_cream', whole(4.2 + 0.8 * (b > 3.75 - 1.1 * one), 2))
    m = free & (zs > CAB + 0.2) & (zs < BOX) & (up > 0.95) & (up < 3.75)
    T.put(m, 'nv_paint_cream', whole(3.0 + 1.0 * (up > 3.75 - 1.1 * one) - 0.5 * (up < 1.2) - 0.4 * ((zs - CAB) % 2.4 < 0.3) * (z0 < 24), 2))
    m = free & (zs > CAB - 0.4) & (zs < BOX - 0.2) & (up > 0.45) & (up <= 0.95)
    T.put(m, 'nv_asphalt', 2.0)
    for w in (1.2, 6.9, 8.1):
        q = np.hypot(zs - w, up - 0.5)
        T.put(free & (q < 0.56), 'nv_asphalt', 1.0)
        if z0 < 24:
            T.put(free & (q < 0.2), 'nv_steel', 5.0)
    # the cab: side, then front
    m = free & (zs > -0.7) & (dx * z0 < right + 0.5) & (zs < CAB) & (up > 0.55) & (up < 2.75) & ~(np.hypot(zs - 1.2, up - 0.5) < 0.62)
    T.put(m, 'nv_paint_red', 3.6)
    T.put(m & (up > 1.65) & (up < 2.4) & (zs > 0.5) & (zs < 1.7), 'nv_glass', 3.0)
    a, b = front(0)
    m = free & (np.abs(a) < WIDE) & (b > 0.4) & (b < 2.75)
    T.put(m, 'nv_paint_red', whole(5.4 + 0.8 * (b > 2.75 - 1.1 * one), 2))
    T.put(m & (b > 1.6) & (b < min(2.45, 2.75 - 1.1 * one)) & (np.abs(a) < 1.05), 'nv_glass', whole(4.0 + 1.4 * (a - 0.7 * (b - 2.0) < -0.35), 2))
    T.put(m & (b < 0.4 + 1.05 * one), 'nv_steel', 5.0)
    if z0 < 24:
        T.put(m & (b > 0.8) & (b < 1.35) & (np.abs(a) < 0.55), 'nv_asphalt', 2.4)
    T.put(m & (np.abs(b - 0.95) < max(0.16, 0.55 * one)) & (np.abs(np.abs(a) - 0.95) < max(0.2, 0.55 * one)), 'nv_lamp', 8.0)
    T.put(free & (np.abs(a) < WIDE) & (np.abs(a) > 0.75) & (b > 0) & (b <= 0.4), 'nv_asphalt', 1.0)


def truck_shade(T, art, p):
    """Its shadow on the road, thrown to the right."""
    if p in FRONT and FRONT[p] < 60:
        z = land(art)
        X = (XX + 0.5 - PLAN[art]['at']) * z / PLAN[art]['f']
        T.lift((z > FRONT[p]) & (z < FRONT[p] + BOX) & (X > LANE - WIDE) & (X < LANE + WIDE + 1.6), -1.6)


# ---- the raven, in units of a face pixel from the middle of the post's top, x to the right and y up

def cover(pts, art, at):
    """The share of each pixel inside a polygon of the raven's own units."""
    s = PLAN[art]['size']
    q = np.array(pts, float)
    x, y = at[0] + q[:, 0] * s, at[1] - q[:, 1] * s
    k, on = 5, np.zeros((N * 5, N * 5), bool)
    gy, gx = (np.mgrid[0:N * k, 0:N * k] + 0.5) / k
    j = len(x) - 1
    for i in range(len(x)):
        if y[i] != y[j]:
            on ^= ((y[i] > gy) != (y[j] > gy)) & (gx < (x[j] - x[i]) * (gy - y[i]) / (y[j] - y[i]) + x[i])
        j = i
    return on.reshape(N, k, N, k).mean((1, 3))


def turned(pts, deg, o=(0, 0)):
    a = np.deg2rad(deg)
    q = np.array(pts, float) - o
    return np.stack([q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a), q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a)], 1) + o


# pose: lean of the body (degrees, forward positive), head (dx, dy, degrees up), throat 0-1, bill open 0-1, feathers blown 0-1
BIRD = {p: (0, 0, 0, 0, 0, 0, 0) for p in range(BEATS)}
BIRD.update({3: (3, 0, 0, 0, 0, 0, 0), 4: (6, -0.5, 0, 0, 0, 0, 0), 5: (10, -1, 0, 0, 0.2, 0, 0), 6: (10, -1, 0, -4, 0.7, 0, 0), 7: (8, 0, 0.6, 4, 1, 0, 0.2), 8: (14, -1.4, 0, 8, 1, 1, 0.4), 9: (12, -1, 0, 4, 1, 0.4, 0.7),
             10: (14, -1.4, 0, 8, 1, 1, 1), 11: (4, 0, 0, 0, 0.7, 0, 1), 12: (-2, 0.4, 0, -6, 0.5, 0, 1), 13: (-2, 0.4, 0, -6, 0.4, 0, 0.7), 14: (0, 0, 0, 0, 0.6, 0, 0.5), 15: (0, 0, 0, 0, 0.3, 0, 0.2), 16: (0, 0, 0, -6, 0, 0, 0),
             17: (3, 0, -0.6, -18, 0, 0, 0), 18: (4, -0.4, -1, -24, 0, 0, 0), 19: (3, -0.4, -0.6, -18, 0, 0, 0), 20: (0, 0, 0, -6, 0, 0, 0), 21: (-2, 0.4, 0.8, 4, 0, 0, 0), 22: (-2, 0.4, 0.8, 4, 0, 0, 0), 23: (-2, 0.4, 0.8, 4, 0, 0, 0), 24: (0, 0, 0.4, 0, 0, 0, 0),
             28: (2, 0, 0.6, 0, 0, 0, 0), 29: (3, -0.4, 1.4, 6, 0, 0, 0), 30: (3, -0.4, 1.4, 6, 0, 0, 0), 31: (1, 0, 0.4, 0, 0, 0, 0)})
BLINK = (15, 26)


def raven(T, art, p):
    lean, hx, hy, tip, throat, gape, blown = BIRD[p]
    at = PLAN[art]['post']
    at = (at[0] + 0.0, at[1] + 0.0)
    ink = lambda pts, name, st, need=0.5: T.put(cover(pts, art, at) > need, name, st)      # noqa: E731
    B = lambda pts: turned(pts, lean, (0, 1))                                              # noqa: E731
    # legs and toes
    ink([(-2.4, 0), (-1.2, 0), (-0.2, 3), (-1.6, 3)], 'nv_raven', 1.0)
    ink([(0.8, 0), (2.0, 0), (2.4, 3), (1.2, 3)], 'nv_raven', 0.6)
    ink([(-3.6, -0.2), (-3.6, 0.8), (-0.6, 0.8), (-0.6, -0.2)], 'nv_raven', 1.6)
    # tail behind, long and wedge-shaped
    ink(B([(5.0, 5), (7.4, 5.4), (10.4, -3.6), (9.4, -5.2), (7.6, -4.2), (4.2, 2)]), 'nv_raven', 1.2)
    # body
    body = B([(-5.4, 7.4), (-5.2, 10), (-3.8, 13), (-0.6, 14.4), (2.2, 13), (4.8, 10), (6.8, 6.4), (7.2, 3.4), (4.6, 1.8), (1, 1.6), (-2.6, 2.6), (-4.6, 4.6)])
    ink(body, 'nv_raven', 1.6)
    ink(B([(-5.6, 7.4), (-5.2, 10), (-3.8, 13), (-2.6, 13), (-4.0, 9.6), (-4.2, 7), (-3.4, 4), (-4.6, 4.6)]), 'nv_raven', 3.6)
    # the folded wing, a step bluer, with its long feathers
    ink(B([(-1.4, 10.6), (1.2, 12.4), (3.6, 11), (6.4, 6.6), (8.6, 0), (8.0, -1.6), (5.4, 2.4), (1.0, 4.6), (-1.2, 7.4)]), 'nv_raven', 2.8)
    ink(B([(-0.6, 10.6), (1.4, 12.0), (3.4, 10.4), (4.6, 8.0), (2.8, 8.4), (0.4, 9.2)]), 'nv_raven', 5.0)
    ink(B([(-0.6, 9.0), (0.6, 9.2), (2.8, 8.2), (4.6, 7.6), (4.4, 6.4), (2.2, 6.8), (0, 7.8)]), 'nv_cloth_plum', 2.4)
    ink(B([(3.2, 5.4), (4.8, 6.0), (7.6, -0.4), (6.6, 0.4)]), 'nv_raven', 4.2)
    ink(B([(0.6, 6.0), (2.0, 5.6), (5.6, 2.0), (4.6, 2.0), (2.4, 3.8)]), 'nv_raven', 0.6)
    if blown:
        for x, y, w in ((0.8, 12.6, 2.6), (3.4, 10.8, 3.2), (5.6, 7.8, 3.0)):
            ink(B([(x - 1.6, y - 0.4), (x + 0.4, y + 0.8), (x + 1.4 + w * blown, y + 0.6 + 1.6 * blown), (x + 1.6, y - 2.0)]), 'nv_raven', 3.0, 0.4)
    # head on its neck
    n = turned([(-3.0, 12.6)], lean, (0, 1))[0]
    H = lambda pts: turned(np.array(pts, float), -tip, (-3.4, 14.8)) + (n - (-3.0, 12.6)) + (hx, hy)    # noqa: E731
    neck = np.vstack([H([(-6.2, 13.2), (-0.4, 15.4)]), B([(1.0, 12.4), (-5.0, 8.6)])])
    ink(neck, 'nv_raven', 1.8)
    up, low = (lambda q: H(turned(q, -9.0 * gape, (-5.6, 14.6)))), (lambda q: H(turned(q, 26.0 * gape, (-5.6, 13.8))))      # the two halves of the bill, each turning at the hinge
    if gape == 0:
        ink(H([(-10.8, 14.4), (-5.0, 15.6), (-4.6, 12.8), (-10.2, 13.2)]), 'nv_raven', 1.4)
    if gape > 0.3:
        ink(H([(-4.8, 14.6), (-8.0, 14.6 + 0.8 * gape), (-8.0, 13.6 - 1.6 * gape), (-4.8, 13.2)]), 'nv_coral', 3.6)
    ink(low([(-5.0, 14.4), (-10.2, 14.1), (-9.8, 13.0), (-5.0, 12.4)]), 'nv_raven', 1.6)
    ink(H([(-6.8, 12.6), (-7.2 - 0.8 * throat, 11), (-6.8 - 1.6 * throat, 9.6 - 0.6 * throat), (-5.6 - 1.0 * throat, 9.0 - 0.8 * throat), (-4.6, 7.6 - throat), (-3.0, 9.4), (-2.4, 13)]), 'nv_raven', 2.6)      # shaggy throat
    ink(H([(-6.8, 14.2), (-6.4, 16.4), (-4.6, 17.8), (-2.4, 17.6), (-0.6, 16), (-0.2, 13.6), (-2.4, 12), (-5.6, 12.2)]), 'nv_raven', 1.8)
    ink(H([(-6.6, 16.0), (-4.8, 17.9), (-2.2, 17.7), (-1.0, 16.6), (-2.6, 16.8), (-4.8, 16.8)]), 'nv_raven', 4.6)
    ink(up([(-5.6, 14.5), (-5.6, 16.6), (-8.6, 16.4), (-10.8, 15.2), (-11.5, 13.5), (-10.0, 13.6)]), 'nv_raven', 2.6)
    ink(up([(-5.8, 15.9), (-5.8, 16.8), (-8.8, 16.6), (-10.6, 15.4), (-8.8, 15.8)]), 'nv_raven', 5.0)
    s = PLAN[art]['size']
    for i, (hx_, hy_) in enumerate(((-6.0, 11.0), (-5.2, 9.4), (-4.4, 11.4), (-3.4, 10.0))):      # the shaggy throat: pointed feathers, each with its own light
        e = H([(hx_ - 0.8 * throat, hy_ - 0.4 * throat)])[0]
        x, y = int(np.floor(at[0] + e[0] * s)), int(np.floor(at[1] - e[1] * s))
        if T.step[y, x] >= 0:
            T.dot(x, y, 'nv_raven', (4.8, 4.2, 3.8, 3.4)[i])
    e = H([(-4.4, 15.3)])[0]
    ex, ey = int(np.floor(at[0] + e[0] * s)), int(np.floor(at[1] - e[1] * s))
    T.dot(ex, ey, 'nv_hair', 0.0)
    T.dot(ex - 1, ey, 'nv_raven', 3.6 if p in BLINK else 9.4)
    if art:
        T.dot(ex, ey - 1, 'nv_raven', 6.0)


# the tumbleweed: poses from the first, columns and bounce; two drawings, a quarter turn apart
WEED = {13: (65, 0), 14: (58, 2), 15: (51, 0), 16: (44, 2), 17: (37, 0), 18: (30, 1), 19: (23, 0), 20: (16, 2), 21: (9, 0), 22: (2, 1), 23: (-5, 0)}
ROLL = [['...s.S...', '.S.sSs.s.', '..SsdsS..', 'sSs.Ss.sm', '.dsSs.dm.', 's.sd.sms.', '.sm.dm.m.', '...m.m...'],
        ['..S..s...', '...SsS.s.', '.SsS.ssS.', '.s.SsdS.m', 'SsdS.ssm.', '.ss.sdm..', 's.dsm.ms.', '..m..m...']]


def weed(T, art, p):
    if p in WEED:
        x, up = WEED[p]
        foot = {True: 54, False: 58}[art]
        T.lift(np.hypot((XX - x - 3 - up) / 3.8, (YY - foot) / 0.9) < 1, -1.6)
        T.sprite(ROLL[p % 2], x, foot - up, dict(s=('nv_drygrass', 5.0), S=('nv_drygrass', 7.0), d=('nv_bark', 2.6), m=('nv_bark', 4.4)))


def dust(im, art, p):
    """What the wheels throw up: a low ragged haze on the road that trails after the truck, thins and settles."""
    s = swell(p, 8, 12, 13, 19)
    if s <= 0:
        return
    y0 = PLAN[art]['eye'] + 15
    x = XX + 2.0 * (p - 10)
    f = 1.15 - (XX + 1) / (13 + 1.2 * (p - 5)) - np.abs((YY - y0 + 0.25 * (19 - XX) * 0.4) / (3.2 + 0.25 * (p - 5))) ** 1.5 + 0.9 * (vn(x, YY + 0.4 * p, 5.0, 77) - 0.5)
    a = 0.55 * s * np.clip(whole(f * 2.0, 3), 0, 1)[..., None] * (land(art) > 0)[..., None]
    im[:] = im * (1 - a) + colours('nv_clay', np.full((N, N), 6.4)) * a


def post(T, art):
    """The old fence post: grey split wood that leans, a slanting top, one slack wire going off to the right."""
    x, top = PLAN[art]['post']
    s = PLAN[art]['size']
    mid = x + 0.4 + 0.10 * (YY - top)
    w = 3.3 * s
    u = (XX + 0.5 - mid) / w
    on = (np.abs(u) < 1) & (YY >= top + 0.9 * (u > 0.45))
    grain = vn(XX * 1.1, YY / 7.0, 1.0, 71)
    T.put(on, 'nv_silverwood', whole(4.9 - 1.7 * u + 2.4 * (grain - 0.5), 2))
    warm = on & (vn(XX * 0.9 + 0.1 * YY, YY / 9.0, 1.0, 74) > 0.60)
    T.put(warm, 'nv_bark', whole(6.0 - 1.4 * u, 2))                  # browner wood where the grey skin has split off
    for off, r0, r1 in ((-0.42, 2, 8), (0.30, 6, 17), (-0.15, 11, 22)):   # long cracks
        T.put(on & (np.abs(XX + 0.5 - mid - off * w - 0.4 * np.sin(YY / 2.0)) < 0.5) & (YY >= top + r0) & (YY < top + r1), 'nv_silverwood', 1.4)
    T.put(on & (YY < top + 1), 'nv_silverwood', 7.0)
    r0 = top + int(6 * s)
    for c in range(int(mid[r0, 0]) + 1, N):                              # it runs from a staple in the middle of the post, never across it: a level bar on both sides would make a cross
        q = c - mid[r0, 0]
        T.dot(c, r0 + 0.34 * q, 'nv_steel', 2.6)
    T.dot(int(mid[r0, 0]) + 1, r0 - 1, 'nv_steel', 6.0)


_STILL = {}


def still(art):
    if art not in _STILL:
        T, P, R = Tones(), PLAN[art], RANGES[art]
        T.put(YY >= 0, 'nv_day', whole(sky_steps(P['sky'], YY), 4))
        clouds(T, art)
        sky = land(art) == 0
        T.put(sky & (YY + 0.5 >= curve(R['far'], XX + 0.5)), 'nv_range', whole(6.8 + 0.8 * (vn(XX / 3.0 - YY * 0.3, YY / 3.0, 1.0, 9) - 0.5), 2))
        T.put(sky & (YY + 0.5 >= curve(R['far'], XX + 0.5)) & (YY - curve(R['far'], XX + 0.5) < 0.9), 'nv_snow', 5.4)
        for k, lean, snow, sd, hz in (('right', 0.7, 5.5, 12, 0.7), ('left', 0.8, 9.0, 5, -0.2)):
            mountains(T, sky & (YY + 0.5 >= curve(R[k], XX + 0.5)), R[k], lean, snow, sd, art, 0, hz)
        basin(T, art)
        road(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    cloud_shade(T, art, p)
    truck_shade(T, art, p)
    was = T.copy()
    far = p in FRONT and FRONT[p] > 45
    if far:
        truck(T, art, p)
    wash = -1.8 * swell(p, 6, 10, 12, 16)
    for z, c, r, w, h, i in sages(art):
        bush(T, c, r, w, h, i, wash * (1 if p % 2 else 0.5) if z < 30 else 0.0)
    if not far:
        truck(T, art, p)
    weed(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    far_road(im, T, was, art, p)
    dust(im, art, p)
    F = Tones()                                                          # nearest of all, over the dust
    post(F, art)
    raven(F, art, p)
    bush(F, PLAN[art]['post'][0] + 1, 66, 13, 5, 303)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'afternoon')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_day', i / 10))) for t in TEXT for i in range(23, 101)) >= 4.55
    skies = {'afternoon': [(y, pk.shade('nv_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
