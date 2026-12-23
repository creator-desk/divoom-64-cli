"""red-rock-bighorn: desert bighorn on a striped sandstone ledge at Red Rock Canyon late in the afternoon, two climbers on the sunny wall and a city far off in the haze; Nevada, on a 64x64 LED panel.

The picture. We look east out of one of the canyons that cut the escarpment, the low sun behind us. The wall on the left faces south and is all gold light: red sandstone below, cream above, in beds of unlike width that
run towards the horizon at the canyon's mouth, broken by upright joints, ledges and streaks of varnish. The wall on the right faces north and has gone to violet shade, and the shade already covers the canyon floor. Old grey
limestone lies in low steps on top of both. Through the mouth: a low blue range, a rose haze with a few faint blocks, and now and then a window that sends back the sun.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The lead ewe looks at the crack in the ledge, hops it and goes to a clump of dry grass. The lamb of the year walks up, looks down, draws back, looks
again and jumps after her. The ram, who has been watching the climbers, lowers his head to graze; when he lifts it again his hoof sends a few pebbles down the rock. A second ewe grazes on a shelf of the shaded wall. Across
the gap the climber steps back down to the last good holds, rests, then gains the move again while the partner takes in the rope hand over hand.

How the loop closes. Nobody leaves the picture. The lamb and then the ewe come back over the same crack, each turning through a drawn pose, and stand again where they stood. The climber goes down and up the same two rows.

The face. The walls are drawn again, lower and steeper, so that clock and date have plain late sky and the dark text pair; the climbers are in the first eleven columns, the sheep and the ledge sit below row 42.

Facts, from written sources. The cliffs are Aztec Sandstone, coloured by iron oxide, with grey limestone some 500 million years old pushed over them along the Keystone Thrust; the escarpment rises up to about 900 m. A desert
ram stands about a metre at the shoulder and carries a three-quarter to full curl; a ewe's horns never pass half a curl; muzzle and rump are white. Rams keep company with the ewes in late autumn and early winter, and lambs
are born from late winter on, so a lamb in December is most of the way grown.

Scale. The ram is 15 px long and 8 rows at the shoulder, 8 px a metre, some 12 to 15 m away. The ewe is 12 px and the lamb 9. The ewe on the far shelf is 8 px. The climbers are 9 rows, about 5 px a metre: larger than the size of
the walls would allow, because their poses need it.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-rock-bighorn'
FRAMES, SPEED = 48, 200
META = {"title": "Red Rock Canyon", "category": "nature",
        "description": "Desert bighorn sheep pick their way along a striped sandstone ledge at Red Rock Canyon, Nevada, in the last gold light. Two climbers share a rope on the sunny wall, and a city lies far off in the haze. "
                       "#nevada #wildlife #pixelart"}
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


# ---- the sheep, all drawn facing left (towards the far wall) and mirrored where they face right
# d back in the sun, m side, b belly in shade, w white muzzle, rump and backs of the legs, f face, e eye, E ear, n nostril, h horn, H the horn's dark ridges, l leg, L far leg, k hoof, t tail

RAM = {'up': ['....hhh........',
              '...hHhhh.......',
              '..ffhHHhh......',
              '.ffefEfHh......',
              'wwfffhfHhdd....',
              'nwf.mhhhdddddd.',
              '....mmdddddddtw',
              '....mmmmmmmmmww',
              '.....mmmmmmmmww',
              '.....mbbbbbbmw.',
              '.....lL....mwL.',
              '.....l.L...l.L.',
              '.....k.k...k.k.'],
       'mid': ['...............',
               '....hhh........',
               '...hHhhh.......',
               '..ffhHHhh......',
               '.ffefEfHhddd...',
               'wwfffhfHhddddd.',
               'nwf.mhhhdddddtw',
               '....mmmmmmmmmww',
               '.....mmmmmmmmww',
               '.....mbbbbbbmw.',
               '.....lL....mwL.',
               '....l..L...l.L.',
               '....k..k...k.k.'],
       'graze': ['...............',
                 '...............',
                 '...............',
                 '...............',
                 '.......mdddd...',
                 '....hhhmdddddd.',
                 '...hHhhhddddddw',
                 '..ffhHHhhmmmmww',
                 '..fefEfHhmmmmww',
                 '.ffffhfHhbbbmw.',
                 '.wff.hhhL..mwL.',
                 'nww..l.L...l.L.',
                 '.....k.k...k.k.']}
EWE = {'stand': ['....hh......',
                 '..fhh.......',
                 '.fefEE......',
                 'wfffm.......',
                 'nw.mmdddddd.',
                 '...mmddddddw',
                 '...mmmmmmmtw',
                 '....mbbbbmww',
                 '....lL..mwL.',
                 '....l.L.l.L.',
                 '....k.k.k.k.'],
       'walk0': ['....hh......',
                 '..fhh.......',
                 '.fefEE......',
                 'wfffm.......',
                 'nw.mmdddddd.',
                 '...mmddddddw',
                 '...mmmmmmmtw',
                 '....mbbbbmww',
                 '...llL..mwLL',
                 '..l...L.l..L',
                 '..k...kk...k'],
       'walk1': ['............',
                 '....hh......',
                 '..fhh.......',
                 '.fefEEddddd.',
                 'wfffmmdddddd',
                 'nw.mmmmmmmmw',
                 '...mmmmmmmtw',
                 '....mbbbbmww',
                 '....lL..mwL.',
                 '....Ll...lL.',
                 '.....k...k..'],
       'peer': ['............',
                '............',
                '............',
                '......ddddd.',
                '...hhmdddddd',
                '..hhmmmmmmmw',
                '.ffEEmmmmmtw',
                'feffmbbbbmww',
                'wff.lL..mwL.',
                'nw..l.L.l.L.',
                '....k.k.k.k.'],
       'graze': ['............',
                 '............',
                 '............',
                 '......dddd..',
                 '....mdddddd.',
                 '...mmddddddw',
                 '..hhmmmmmmtw',
                 '.hhEmbbbbmww',
                 '.fffEL..mwL.',
                 '.fef..L.l.L.',
                 'nww.k.k.k.k.'],
       'leap': ['...hh.......',
                '.fhh........',
                'fefEE.......',
                'wffmddd.....',
                'nwmmddddddd.',
                '..mmmmdddddw',
                '.lLmbbmmmmtw',
                'll.L..bbmmww',
                'k..k.....wwL',
                '..........wL',
                '...........k'],
       'turn': ['............',
                '...hh..hh...',
                '...hffffh...',
                '..EEfefeEE..',
                '....ffff....',
                '....mwwmdd..',
                '....mnwmddd.',
                '....mmmmmdw.',
                '.....mbbmww.',
                '.....lL.lwL.',
                '.....l.L.l..',
                '.....k.k.k..'][1:]}
LAMB = {'stand': ['...h.....',
                  '..ffE....',
                  '.fefm....',
                  'nwfmm....',
                  '..mmdddd.',
                  '...mmmmmw',
                  '...mbbmww',
                  '...lL.wL.',
                  '...l.L.l.'],
        'walk0': ['...h.....',
                  '..ffE....',
                  '.fefm....',
                  'nwfmm....',
                  '..mmdddd.',
                  '...mmmmmw',
                  '...mbbmww',
                  '..lL..wLL',
                  '..l..Ll.L'],
        'peer': ['.........',
                 '.........',
                 '.........',
                 '....dddd.',
                 '..hEmmmmw',
                 '.ffmmmmmw',
                 '.fefbbmww',
                 'nwflL.wL.',
                 '...l.L.l.'],
        'leap': ['...h.....',
                 '..ffE....',
                 '.fefm....',
                 'nwfmddd..',
                 '..mmmmdd.',
                 '.llmmmmmw',
                 'l.L.bbmww',
                 '.......wL',
                 '........l'],
        'turn': ['.........',
                 '..h.h....',
                 '.EffeE...',
                 '..efm....',
                 '..wwdd...',
                 '..mmmmw..',
                 '..mbmmw..',
                 '..lL.wL..',
                 '..l.L.l..']}
FLEECE = dict(d=('nv_bighorn', 6.2), m=('nv_bighorn', 5.0), b=('nv_bighorn', 3.4), w=('nv_cream', 8.6), f=('nv_bighorn', 5.4), e=('nv_hair', 0.0), E=('nv_bighorn', 7.4), n=('nv_bighorn', 2.2),
              h=('nv_cream', 6.8), H=('nv_deadwood', 4.6), l=('nv_bighorn', 3.4), L=('nv_bighorn', 2.0), k=('nv_hair', 0.6), t=('nv_bighorn', 2.4))
# ---- the plan of each version: rows and columns on the panel

EYE = {True: 40.0, False: 42.0}                                          # the row of the horizon at the canyon's mouth: every bed runs towards it

# the walls, far to near. top: the skyline as (x, row) points; side: 1 in the sun, 0 in shade; scale: rows of rock for one step of BEDS; vp: how steeply the beds fall towards the mouth; foot: its lower end
PLAN = {
    True: dict(sky=[(0, 2.9), (12, 4.0), (24, 5.6), (34, 7.0), (40, 8.0)],
               caps=[dict(top=[(0, -1), (2.8, 0), (3, 1.6), (6.8, 2), (7, 4.4), (10.8, 5), (11, 7), (13.8, 7.6), (14, 10), (16, 13)], sun=1, x1=15, seed=31),
                     dict(top=[(55, 16), (56, 12), (57.8, 11.4), (58, 8), (60.8, 7.4), (61, 4.6), (64, 4)], sun=0, x0=55, seed=32)],
               walls=[dict(top=[(22, 26), (25.8, 26.6), (26, 30.4), (27.8, 31), (28, 34.6), (29.8, 35), (30, 38), (32, 40)], sun=1, scale=0.34, tilt=0.10, x0=20, x1=32, seed=5),
                      dict(top=[(40, 39), (41.8, 38), (42, 34), (44.8, 33), (45, 28), (48, 27), (50, 26)], sun=0, scale=0.42, tilt=-0.10, x0=39, x1=50, seed=6),
                      dict(top=[(12, 14), (18.8, 15), (19, 19), (21.8, 19.6), (22, 25), (24.8, 26), (25, 33), (27, 34), (27.2, 41)], sun=1, scale=0.62, tilt=0.12, x0=10, x1=27, seed=7),
                      dict(top=[(44, 41), (46.8, 40), (47, 33), (49.8, 32), (50, 23), (53.8, 22), (54, 17.6), (58.8, 16), (59, 10.6), (64, 9)], sun=0, scale=0.85, tilt=-0.16, x0=44, x1=64, seed=8),
                      dict(top=[(0, 7), (6.8, 7.4), (7, 8.6), (12.8, 9.4), (13, 13), (15.8, 13.6), (16, 22), (18.8, 23), (19, 32), (20.8, 33), (21, 44)], sun=1, scale=1.0, tilt=0.16, x0=0, x1=21, seed=9)],
               ledge=51, shelf=(52, 34), seat=(3, 23), climb=(9, 38)),
    False: dict(sky=[(0, 2.9), (12, 3.4), (25, 4.6), (34, 6.6), (42, 8.0)],
                caps=[dict(top=[(0, 2), (1.8, 2.4), (2, 4.2), (4.8, 4.6), (5, 6.6), (7.8, 7), (8, 9.4), (9, 10)], sun=1, x1=9, seed=31),
                      dict(top=[(57, 20), (57.8, 16), (58, 12), (60.8, 11.4), (61, 8), (64, 7.4)], sun=0, x0=57, seed=32)],
                walls=[dict(top=[(18, 34), (22.8, 34.4), (23, 36.4), (25.8, 37), (26, 39), (28.8, 39.6), (29, 42)], sun=1, scale=0.28, tilt=0.08, x0=17, x1=29, seed=5),
                       dict(top=[(41, 41), (42.8, 40), (43, 37), (45.8, 36.4), (46, 33.4), (50, 32.4)], sun=0, scale=0.34, tilt=-0.08, x0=40, x1=52, seed=6),
                       dict(top=[(10, 28.6), (15.8, 29.2), (16, 31), (18.8, 31.6), (19, 35.6), (21.8, 36), (22, 43)], sun=1, scale=0.5, tilt=0.10, x0=10, x1=22, seed=7),
                       dict(top=[(46, 43), (47.8, 42), (48, 37), (50.8, 36), (51, 30), (55, 29), (55.2, 22), (58.8, 21), (59, 14.6), (64, 13)], sun=0, scale=0.8, tilt=-0.14, x0=46, x1=64, seed=8),
                       dict(top=[(0, 9), (5.8, 9.4), (6, 11), (8.8, 11.6), (9, 21), (11, 21.6), (11.2, 29), (13.8, 29.6), (14, 37), (15.8, 37.6), (16, 46)], sun=1, scale=0.96, tilt=0.16, x0=0, x1=16, seed=9)],
                ledge=54, shelf=(52, 37), seat=(0, 25), climb=(6, 40)),
}

# the beds from the canyon floor up: the height each one ends at, its ramp in the sun and step, its ramp in the shade and step. No two alike in width; the lower rock red, the upper cream
BEDS = [(5.0, 'nv_red', 5.6, 'nv_redshade', 2.8), (6.4, 'nv_coral', 6.8, 'nv_violet', 3.4), (11.2, 'nv_red', 6.2, 'nv_redshade', 3.2), (12.6, 'nv_cream', 6.2, 'nv_violet', 5.0), (14.0, 'nv_coral', 6.8, 'nv_redshade', 4.2),
        (18.6, 'nv_red', 5.8, 'nv_redshade', 3.4), (22.0, 'nv_cream', 6.6, 'nv_violet', 5.2), (23.4, 'nv_pink', 6.4, 'nv_violet', 4.2), (24.8, 'nv_red', 6.4, 'nv_redshade', 3.8), (99, 'nv_cream', 6.8, 'nv_violet', 5.4)]


def cap(T, C):
    """The old grey limestone that lies over the sandstone, set back from the cliff's edge: low broken steps, no colour."""
    x = XX + 0.5
    top = curve(C['top'], x)
    on = (YY + 0.5 >= top) & (x >= C.get('x0', 0)) & (x <= C.get('x1', 64)) & (YY < 34)
    d = YY + 0.5 - top
    st = (5.6 if C['sun'] else 3.0) + 1.3 * (vn(x / 3.0, YY / 1.6, 1.0, C['seed']) - 0.5) + 0.9 * (d < 1) - 1.0 * (vn(x / 7.0, (YY + 0.2 * x) / 1.1, 1.0, C['seed'] + 1) > 0.66)
    T.put(on, 'nv_grey', whole(st, 2))


def wall(T, art, W):
    """One wall of the canyon: level beds that run towards the mouth, cut by upright joints into blocks that stand out or lie back, broken ledges, and streaks of dark varnish."""
    x, s = XX + 0.5, W['seed']
    top = curve(W['top'], x)
    on = (YY + 0.5 >= top) & (x >= W['x0']) & (x <= W['x1']) & (YY < 58)
    # upright blocks: unlike widths, their joints a little crooked
    u = x + 1.6 * (vn(YY / 9.0, 0 * XX, 1.0, s + 20) - 0.5)
    cuts, at = [], W['x0'] - 2.0
    wide = 2.6 + 2.6 * W['scale']
    for i in range(20):
        at += wide * (0.6 + 1.0 * float(_hash(i, 1, s)))
        cuts.append(at)
    k = np.searchsorted(cuts, u.ravel()).reshape(N, N)
    left = np.concatenate([[W['x0'] - 9], cuts])[k]
    right = np.concatenate([cuts, [99]])[k]
    # the height in the beds: along the wall they fall towards the horizon; each block has slipped a little
    near = (W['x1'] - x) if W['tilt'] > 0 else (x - W['x0'])
    h = (EYE[art] + 3 - YY - 0.5) / W['scale'] * (1 - abs(W['tilt']) * near / (W['x1'] - W['x0'])) + 1.5 * (_hash(k, 0 * k, s + 1) - 0.5) + 1.2 * (vn(x / 9.0, YY / 9.0, 1.0, s + 2) - 0.5)
    i = np.searchsorted([b[0] for b in BEDS], h.ravel()).reshape(N, N)
    tone = 1.5 * (_hash(k, 0 * k + 3, s) - 0.5) + 0.9 * (vn(x / 2.4, YY / 3.6, 1.0, s + 4) - 0.5)
    joint = (right - u < 1) & (vn(YY / 6.0, k * 7.0, 1.0, s + 5) > 0.36)
    lit = (u - left < 1)
    sun = W['sun']
    for n, (_, name, st, dim, sd) in enumerate(BEDS):
        here = on & (i == n)
        if sun:
            T.put(here, name, whole(st + tone - 2.4 * joint + 0.7 * lit, 2))
            if name == 'nv_cream':
                T.put(here & joint, 'nv_pink', 4.6)
        else:
            T.put(here, dim, whole(sd + 0.8 * tone - 1.2 * joint + 0.6 * lit + W.get('air', 0.0), 2))
    # broken ledges where one bed overhangs the next: a dark line under the lip
    under = on & (i != np.roll(i, 1, 0)) & (np.roll(i, 1, 0) > i) & (np.roll(on, 1, 0)) & (_hash(k, i, s + 6) > 0.42)
    T.lift(under, -1.7 if sun else -0.9)
    # dark varnish that water has drawn down the pale rock
    v = on & (vn(x / 1.5, YY / 16.0, 1.0, s + 7) > 0.73) & (h > 12) & (h < 29)
    T.lift(v & ~T.isa('nv_cream'), -1.2 if sun else -0.6)
    T.put(v & T.isa('nv_cream'), 'nv_pink', whole(5.6 + tone, 2))
    edge = on & (YY + 0.5 < top + 1)
    T.lift(edge, 0.8 if sun else 1.0)
    return on


SKYLINE = [(0, 1.0), (24, 1.6), (27, 2.6), (30, 2.4), (32, 2.6), (33, 3.6), (38, 3.8), (39.6, 2.8), (43, 2.6), (47, 1.6), (64, 1.4)]          # the low range on the far side of the valley
TOWN = [(28, 41, 1), (30, 32, 2), (35, 36, 2), (39, 41, 2)]              # the city: low blocks melting into the haze, first and last column and rows
GLINT = {30: 3, 33: 9, 36: 17, 39: 24}                                    # which of its windows send back the sun, and the pose at which each is brightest


def valley(T, art, p=None):
    """Through the canyon's mouth: a low blue range, the valley's haze with a few faint blocks, the pale desert floor. With a pose: only the glints on the far windows."""
    g = int(EYE[art])
    if p is not None:
        for x, q in GLINT.items():
            by = min((p - q) % BEATS, (q - p) % BEATS)
            if by < 4:
                T.dot(x, g - 2, 'nv_lamp', (9.0, 8.4, 7.8, 7.2)[by])
        return
    h = curve(SKYLINE, XX + 0.5)
    T.put((YY + 0.5 >= g - 1 - h) & (YY <= g), 'nv_range', whole(6.6 + 0.4 * (YY - g + 4), 2))
    T.put(YY >= g - 2, 'nv_late', whole(7.0 + 0.5 * (YY - g), 4))
    for x0, x1, r in TOWN:
        T.put(box(x0, g - 1 - r, x1, g - 1), 'nv_violet', whole(8.0 + 0.5 * (YY - g + 2), 2))
    T.put(YY > g, 'nv_sand', whole(6.4 - 0.25 * (YY - g) + 0.8 * (vn(XX / 5.0, YY, 1.0, 4) - 0.5), 2))


JUNIPER = [(19, 6, 0), (24, 5, 1), (43, 5, 0), (11, 9, 2), (4, 6, 1)]                          # left column, rows below the horizon of the foot, which drawing
TREES = [['.gg.', 'dgGg', 'ddgG', '.dd.'], ['.gG', 'dgg', '.d.'], ['..gg..', '.dgGg.', 'ddggGg', 'dddgg.', '.dd...']]


def floor(T, art):
    """The canyon floor, which the south wall has already put in shade; its edge climbs the foot of the sunlit wall."""
    g = EYE[art]
    edge = curve([(0, g + 1.6), (10, g + 2.4), (18, g + 3.4), (26, g + 3.0), (34, g + 1.6), (40, g + 0.6), (46, g + 1), (64, g + 2)], XX + 0.5) + 1.6 * (vn(XX / 3.0, 0 * YY, 1.0, 14) - 0.5)
    on = YY + 0.5 >= edge
    d = YY + 0.5 - edge
    T.put(on, 'nv_redshade', whole(3.3 - 0.07 * d + 0.8 * (vn(XX / 8.0 + 0.2 * YY, YY / 2.0, 1.0, 15) - 0.5), 2))
    T.put(on & (d < 1), 'nv_violet', 3.4)
    T.put(on & (vn(XX / 6.0 - 0.3 * YY, YY / 1.6, 1.0, 17) > 0.6), 'nv_sage', whole(1.7 - 0.06 * d, 2))
    for x, r, n in JUNIPER:
        T.sprite(TREES[n], x, int(g) + r, dict(G=('nv_pine', 4.6), g=('nv_pine', 3.4), d=('nv_pine', 1.6)))


CRACK = (22, 26)                                                          # the open joint in the ledge: its first and last column


def ledge_row(art, x):
    """The top row of the near ledge under column x: it climbs to the right in broken steps, and the far side of the crack lies a row lower."""
    b = PLAN[art]['ledge']
    return b + np.where(np.asarray(x) < CRACK[0], np.where(np.asarray(x) < 9, 4, 3), np.where(np.asarray(x) < 34, 2, np.where(np.asarray(x) < 46, 1, 0)))


def ledge(T, art):
    """The near ledge: a slab of striped sandstone in the last sun, its top edge pale, its beds running with it, crooked joints, and one open crack."""
    top = ledge_row(art, XX)
    d = YY - top
    slip = np.select([XX < 13, XX <= CRACK[1], XX < 37, XX < 51], [0.9, 0.0, 0.6, -0.5], 0.4)          # each block has settled a little
    v = YY - (PLAN[art]['ledge'] + 4.0 - 0.07 * XX) + slip + 2.0 * (vn(XX / 9.0, YY / 9.0, 1.0, 71) - 0.5)
    on = d >= 0
    lay = [(2.7, 'nv_cream', 6.4), (3.6, 'nv_coral', 6.4), (5.6, 'nv_red', 5.8), (6.4, 'nv_pink', 6.2), (8.6, 'nv_coral', 5.6), (9.6, 'nv_cream', 6.2), (99, 'nv_red', 5.0)]
    i = np.searchsorted([b[0] for b in lay], v.ravel()).reshape(N, N)
    swell_ = 1.8 * (vn(XX / 7.0, YY / 5.0, 1.0, 74) - 0.5) + 1.0 * (vn(XX / 3.0, YY / 1.5, 1.0, 72) - 0.5)
    for n, (_, name, st) in enumerate(lay):
        T.put(on & (i == n), name, whole(st + swell_ - 0.16 * d, 2))
    T.put(on & (d < 1), 'nv_cream', whole(7.6 + 1.0 * (vn(XX / 3.0, 0 * YY, 1.0, 73) - 0.5), 2))
    for x0, lean, n in ((12, 0.3, 1), (36, -0.4, 2), (50, 0.3, 3)):
        j = on & (d > 0) & (np.abs(XX - np.floor(x0 + lean * d + 1.2 * (_hash(np.floor(d / 2), 0 * d, n) - 0.5))) < 0.5)
        T.put(j, 'nv_red', whole(3.4 - 0.1 * d, 2))
        T.lift(shifted(j, 1, 0) & on, 0.8)
    # the crack: open to the shade below, narrowing downwards
    c0, c1 = CRACK
    gap = on & (XX >= c0 + np.floor((d + 2) / 5)) & (XX <= c1 - np.floor((d + 1) / 4))
    T.put(gap, 'nv_redshade', whole(2.4 - 0.12 * d, 2))
    T.lift(shifted(gap, 1, 0) & on & ~gap, 0.8)


# a clump of dry grass in a crack, its blades leaning over the way the wind blows
GRASS = ['.g..g..',
         '.gg.gg.',
         'gGgGg.g',
         'GgGGgG.',
         'dGGGGd.',
         '.dGdd..']
STRAW = dict(g=('nv_drygrass', 7.4), G=('nv_drygrass', 5.6), d=('nv_sage', 3.4))


# ---- the story, pose by pose: the left column of each sheep, which way it faces (1: left, towards the far wall), the drawing, rows above the rock
EWE_AT = {p: (27, 1, 'stand', 0) for p in range(BEATS)}
EWE_AT.update({3: (27, 1, 'peer', 0), 4: (17, 1, 'leap', 3), 5: (10, 1, 'peer', 0), 6: (7, 1, 'walk0', 0), 7: (5, 1, 'walk1', 0), 8: (3, 1, 'walk0', 0)})
EWE_AT.update({p: (3, 1, 'graze', 0) for p in range(9, 17)})
EWE_AT.update({12: (3, 1, 'stand', 0), 17: (4, 1, 'turn', 0), 18: (5, -1, 'walk0', 0), 19: (8, -1, 'walk1', 0), 20: (10, -1, 'peer', 0), 21: (19, -1, 'leap', 3), 22: (27, -1, 'peer', 0), 23: (27, -1, 'stand', 0), 24: (27, 1, 'turn', 0)})
LAMB_AT = {p: (39, 1, 'stand', 0) for p in range(BEATS)}
LAMB_AT.update({5: (37, 1, 'walk0', 0), 6: (33, 1, 'stand', 0), 7: (29, 1, 'walk0', 0), 8: (27, 1, 'peer', 0), 9: (28, 1, 'stand', 0), 10: (27, 1, 'peer', 0), 11: (20, 1, 'leap', 3), 12: (14, 1, 'peer', 0), 13: (13, 1, 'stand', 0),
                14: (13, 1, 'stand', 0), 15: (13, -1, 'turn', 0), 16: (15, -1, 'peer', 0), 17: (22, -1, 'leap', 4), 18: (29, -1, 'peer', 0), 19: (33, -1, 'walk0', 0), 20: (36, -1, 'stand', 0), 21: (39, -1, 'walk0', 0), 22: (39, -1, 'stand', 0), 23: (39, 1, 'turn', 0)})
RAM_AT = {p: 'up' for p in range(BEATS)}
RAM_AT.update({8: 'mid', 19: 'mid'})
RAM_AT.update({p: 'graze' for p in range(9, 19)})
RAM_X = 48

# ---- the climbers: h helmet, s skin, t jacket, a sleeve, l trousers, k shoe
SEAT = {'hold': ['.hhh..',
                 '.osn..',
                 '.ttt..',
                 'ttaas.',
                 'tttll.',
                 '....l.',
                 '....k.'],
        'pull': ['.hhh..',
                 '.osns.',
                 '.ttaa.',
                 'tttt..',
                 'tttll.',
                 '....l.',
                 '....k.']}
CLIMB = {'rest': ['....s',
                  '.hha.',
                  '.ooa.',
                  '.ttt.',
                  'attt.',
                  's.ll.',
                  '.lll.',
                  '.l.l.',
                  '.k..k'],
         'reach': ['s....',
                   'ahh..',
                   'aoo..',
                   '.ttt.',
                   '.ttta',
                   '.ll.s',
                   '.lll.',
                   '.l.l.',
                   'k..k.']}
GEAR = dict(h=('nv_cloth_yellow', 6.8), o=('nv_hair', 1.4), s=('nv_skin', 8.0), n=('nv_skin', 7.0), t=('nv_cloth_teal', 4.6), a=('nv_cloth_teal', 6.0), l=('nv_denim', 1.2), k=('nv_hair', 0.4))
GEAR2 = dict(GEAR, t=('nv_cloth_plum', 2.6), a=('nv_cloth_plum', 4.4), s=('nv_skin', 2.6), n=('nv_skin', 3.6), h=('nv_cloth_red', 5.4), l=('nv_denim', 2.4))
# pose by pose: the climber's drawing and rows up the wall; the partner's hands; the slack in the rope
CLIMB_AT = {p: ('rest', 2, 'hold', 1.2) for p in range(BEATS)}
CLIMB_AT.update({10: ('reach', 1, 'hold', 1.8), 11: ('rest', 0, 'hold', 1.2)})
CLIMB_AT.update({p: ('rest', 0, 'hold', 1.2) for p in range(12, 27)})
CLIMB_AT.update({26: ('reach', 0, 'hold', 1.2), 27: ('reach', 1, 'hold', 2.2), 28: ('rest', 2, 'hold', 3.2), 29: ('rest', 2, 'pull', 2.2), 30: ('rest', 2, 'hold', 2.2), 31: ('rest', 2, 'pull', 1.2)})


def climbers(T, art, p):
    kind, up, hands, slack = CLIMB_AT[p]
    (sx, sy), (cx, cy) = PLAN[art]['seat'], PLAN[art]['climb']
    T.put(box(sx - 1, sy - 1, sx + 3, sy - 1), 'nv_cream', 7.6)            # the partner's ledge, and its shade
    T.lift(box(sx - 1, sy, sx + 2, sy), -1.6)
    T.put(box(sx - 1, sy - 8, sx + 4, sy - 2), 'nv_cream', whole(6.2 + 0.8 * (vn(XX / 2.0, YY / 3.0, 1.0, 41) - 0.5), 2))      # a smooth hollow, so that the figure stands out
    a, b = (sx + 5, sy - 3), (cx + 1, cy - up - 5)
    last = a[0]
    for r in range(a[1], b[1] + 1):
        q = (r - a[1]) / max(1, b[1] - a[1])
        x = int(round(a[0] + (b[0] - a[0]) * q - slack * np.sin(np.pi * q)))
        for m in range(min(x, last + 1), max(x, last - 1) + 1):
            if 0 <= m < N:
                T.dot(m, r, *(('nv_violet', 4.4) if T.names[T.name[r, m]] in ('nv_cream', 'nv_pink') else ('nv_linen', 6.0)))
        last = x
    T.sprite(SEAT[hands], sx, sy, GEAR2)
    T.sprite(CLIMB[kind], cx, cy - up, GEAR)


# ---- a few pebbles that the ram's hoof sends down the face of the ledge: (first pose, column, columns it drifts)
PEBBLES = [(19, 50, 0.5), (20, 47, -0.4), (21, 52, 0.3), (22, 49, 0.2)]


def pebbles(T, art, p):
    for q, x, dx in PEBBLES:
        k = p - q
        if 0 <= k <= 5:
            y, c = int(ledge_row(art, x)) + (0, 1, 3, 5, 8, 11)[k], int(round(x + dx * k))
            if y < N:
                pale = T.names[T.name[y, c]] in ('nv_cream', 'nv_pink')
                T.dot(c, y, 'nv_red' if pale else 'nv_cream', 3.4 if pale else 8.0)


def shade_under(T, art, x0, x1):
    """A sheep's own shade on the ledge, thrown a little to the left, away from the sun."""
    top = ledge_row(art, XX)
    T.lift((XX >= x0) & (XX <= x1) & (YY == top) & ~((XX >= CRACK[0]) & (XX <= CRACK[1])), -2.2)


def stand(T, art, rows, x, face, up, feet):
    """A sheep on the ledge: its hooves on the highest rock that its `feet` columns touch."""
    r = min(int(ledge_row(art, x + f)) for f in feet) if not up else int(ledge_row(art, 30)) - up
    if not up:
        shade_under(T, art, x + feet[0] - 3, x + feet[1])
    T.sprite(rows, x, r - 1, FLEECE, face < 0)


# the second ewe, farther off on a shelf of the shaded wall
FAR = {'up': ['..h.....',
              '.fh.....',
              'wfm.....',
              '.mmdddd.',
              '..mmmmmw',
              '..mbbbmw',
              '..l.L.lL'],
       'graze': ['........',
                 '........',
                 '........',
                 '..mdddd.',
                 '.hmmmmmw',
                 '.fmbbbmw',
                 'wfl.L.lL']}
DIM = {c: (n, max(0, v - 0.8)) for c, (n, v) in FLEECE.items()}


def sheep(T, art, p):
    x, r = PLAN[art]['shelf']
    T.sprite(FAR['graze' if p in (6, 7, 8, 9, 10, 11, 12, 25, 26, 27, 28) else 'up'], x, r, DIM)
    stand(T, art, RAM[RAM_AT[p]], RAM_X, 1, 0, (5, 13))
    x, face, kind, up = LAMB_AT[p]
    stand(T, art, LAMB[kind], x, face, up, (3, 7) if face > 0 else (1, 5))
    x, face, kind, up = EWE_AT[p]
    stand(T, art, EWE[kind], x, face, up, (4, 10) if face > 0 else (1, 7))


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nv_late', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        valley(T, art)
        for C in PLAN[art]['caps']:
            cap(T, C)
        for W in PLAN[art]['walls']:
            wall(T, art, W)
        if not art:
            T.step[40:44, 23], T.name[40:44, 23] = T.step[40:44, 24], T.name[40:44, 24]                      # no joint here: where it met a bed it made a small upright cross
        floor(T, art)
        ledge(T, art)
        T.sprite(GRASS, -1, int(ledge_row(art, 1)) - 1, STRAW)
        x, r = PLAN[art]['shelf']
        T.put(box(x, r + 1, x + 8, r + 1) | box(x - 3, r + 2, x - 1, r + 2), 'nv_violet', whole(5.0 + 1.6 * (vn(XX / 3.0, 0 * YY, 1.0, 52) - 0.5), 2))
        T.put(box(x, r + 2, x + 8, r + 2), 'nv_redshade', 2.4)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    valley(T, art, p)
    climbers(T, art, p)
    pebbles(T, art, p)
    sheep(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'afternoon')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_late', i / 10))) for t in TEXT for i in range(27, 101)) >= 4.55
    skies = {'late': [(y, pk.shade('nv_late', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
