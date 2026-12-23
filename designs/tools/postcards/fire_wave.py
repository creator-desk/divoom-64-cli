"""fire-wave: a great curl of banded sandstone against a hard blue sky, a hiker on its crest and a lizard on the warm rock; Nevada, the opener, on a 64x64 LED panel.

The picture. We lie on a slab of warm rock and look across a dark drop and a strip of desert at the outside of the wave. It climbs from the lower left to a crest at the right, turns under in a blunt lip, and leaves a hollow in
violet shade. The beds of red, coral, pink, cream and a thin violet fan out from the crest. Three things keep them rock: bulges that run down the slope, lit on the left and dim on the right; crooked joints that cut across the beds;
and beds that end where the rock pinches them out. The slab in front is a plane of its own, with a crisp lit edge, coarse grain and an open joint; the sages at the wave's foot are small. Behind, small and sharp, stand dark red
ridges and a long blue range.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The hiker shades their eyes and looks out, takes hold of a pack strap, turns, walks down along the crest, stops to look the other way and
climbs back up. On the warm rock in front a lizard does three push-ups. A tuft of seed drifts past; the lizard dashes after it, watches the wind lift it over the lip, comes round and runs back to its warm spot.

How the loop closes. The hiker goes down and up over the same rock. The lizard runs out and home over the same rock and turns through a drawn pose each way. Only the seed leaves, carried off by the wind, and it comes in
again from the left once a loop.

The face. The rock is drawn again as a longer, lower wave: a thin foot at the left, a rise that steepens past the hiker, and a lip that hooks down over a dark hollow with sky and the blue range under it. The hiker stands on row 39,
just behind the lip, so that their cap stays below row 28 all the way. The clock and date have plain deep blue sky and the light text pair.

Facts, from written sources. The Fire Wave is a low, rounded mound of Aztec sandstone, striped red, pink and white, in the Valley of Fire. The lizard is a side-blotched lizard, 10-15 cm long with its tail, which comes out to bask
on warm winter days when other lizards sleep; the dark blue blotch behind the foreleg is its mark.

Scale. The hiker stands about 15 m away: 7 px a metre, 12 rows. The wave is 33 rows high in the art, about 4.7 m, and 19 on the face, about 2.7 m. The lizard is little more than half a metre from the eye: 25 px for about 14 cm.

Set here for the series: the nv_* ramps and the text pairs (see "Set by the opener of Nevada" in the brief); `depth`, `beds`, `rock`, `far`, `ground`, `slab`, `hiker`, `lizard`, `bush`; and, tried only in still scenes, `tube`, `snowfield`, `pine`, `rock_wall`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fire-wave'
FRAMES, SPEED = 48, 200
META = {"title": "Fire Wave", "category": "nature",
        "description": "A great curl of red, pink and cream sandstone rises like a breaking wave in the Valley of Fire, Nevada. A hiker looks out from its crest while a small lizard does push-ups on the warm rock below. "
                       "#nevada #desert #pixelart"}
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


# ---- the plan of each version: rows and columns on the panel

# crest: the skyline of the rock from the left edge to the tip of its lip; lines: the guide lines of the beds, (how deep into the rock, points), from the crest down to our feet;
# hollow, air: the same two as closed outlines, for the face's hooked lip; foot: the desert floor's near end; slab: the edge of the near rock; sage: (x, foot, wide, high)
# edge: where the sunlit back turns under into the hollow, from the tip down; rim: the hollow's own outline against the air; floor: the row where the desert begins
PLAN = {
    True: dict(crest=[(0, 45), (6, 43.6), (12, 40.8), (18, 36.6), (24, 31.4), (30, 26.4), (36, 22.4), (42, 19.6), (47, 18.4), (52, 18), (56, 18.8), (59.4, 20.6), (61, 22), (62.4, 25.4)],
               lines=[(0.20, [(0, 46.4), (12, 43.8), (24, 36.4), (36, 27.2), (46, 22), (54, 21.6), (62, 26)]),
                      (0.42, [(0, 47.8), (12, 46.2), (24, 41), (36, 33), (46, 26.6), (53, 24.8), (62, 27)]),
                      (0.62, [(0, 49.2), (12, 48.4), (24, 45.2), (36, 39), (46, 33), (52, 28.5), (62, 28)]),
                      (0.80, [(0, 50.4), (12, 50), (24, 48.6), (36, 44.6), (44, 41), (50, 37), (62, 30)]),
                      (1.00, [(0, 51.6), (12, 51.6), (24, 51.4), (36, 50), (46, 48.2), (54, 48.4), (64, 49.4)])],
               edge=[(25.4, 61.6), (27, 58), (29.4, 54), (32, 51), (35.6, 49), (40, 48.4), (44, 49.4), (48, 52), (51, 56), (54, 64)],
               rim=[(25.4, 62.2), (28, 62.4), (31, 60), (34, 58.6), (37, 58.2), (41, 59), (44, 61), (47, 65)],
               sky=[(0, 1.2), (10, 2.9), (22, 5.0), (34, 7.6), (40, 8.6)], land=39, top=(41, 19), home=(4, 61),
               foot=[(0, 50.6), (12, 51.2), (30, 51.4), (46, 50.4), (56, 51), (64, 50.6)],
               slab=[(0, 53), (9, 53.4), (17, 54.4), (29, 54.4), (37, 55.4), (50, 55.6), (55, 56.8), (64, 58)],
               sage=[(58, 52, 6, 4), (50, 51, 3, 2), (6, 51, 4, 2)]),
    False: dict(crest=[(0, 52), (8, 51.6), (16, 50.4), (23, 48.4), (29, 46), (35, 43.4), (40, 41.2), (44, 39.9), (48, 37.8), (52, 35.8), (55, 34.9), (57.4, 35), (59.4, 36), (61, 38), (62, 40.6), (62.4, 43.6)],
                lines=[(0.20, [(0, 52.8), (16, 51.6), (24, 49.8), (34, 45.8), (44, 42), (50, 38.4), (55, 36), (59, 37.2), (62.4, 43.8)]),
                       (0.42, [(0, 53.4), (16, 52.6), (24, 51.2), (34, 47.9), (44, 44.2), (50, 40), (55, 37.2), (59, 38.6), (62.4, 44)]),
                       (0.62, [(0, 54), (16, 53.4), (24, 52.4), (34, 49.8), (44, 46.8), (50, 41.8), (55, 38.4), (59, 40), (62.4, 44.2)]),
                       (0.80, [(0, 54.4), (16, 54.2), (24, 53.6), (34, 51.8), (44, 49.6), (50, 43.4), (55, 39.4), (59, 41.4), (62.4, 44.4)]),
                       (1.00, [(0, 55), (24, 55), (36, 54.6), (44, 54), (64, 54)])],
                edge=[(39.8, 55), (40.2, 52), (42, 49), (45, 47), (48.4, 46.4), (51.6, 47.6), (55, 51)],
                rim=[(39.8, 64), (42, 57), (44.4, 53), (47, 52.4), (49.8, 53.2), (52, 55.6), (53.4, 63)],
                hollow=[(70, 43.6), (60.8, 43.6), (59, 41.6), (55.6, 40), (52, 40.2), (49, 42), (47, 45), (46.4, 48.4), (47.6, 51.6), (51, 55), (70, 55)],
                air=[(70, 43.6), (60.8, 43.6), (59.4, 43), (57, 41.8), (54.6, 42.4), (53, 44.4), (52.4, 47), (53.2, 49.8), (55.6, 52), (59, 53), (70, 53.4)],
                sky=[(0, 1.1), (12, 2.1), (25, 3.6), (34, 5.8), (47, 8.6)], land=46, top=(41, 39), home=(4, 62),
                foot=[(0, 52.6), (14, 53), (34, 53.4), (50, 53), (64, 52.6)],
                slab=[(0, 54.6), (9, 55), (17, 55.7), (29, 55.7), (37, 56.4), (50, 56.6), (55, 57.6), (64, 58.6)],
                sage=[(60, 54, 5, 3), (12, 53, 4, 2)]),
}

# the beds from the crest down: how deep each ends, its ramp and its step in full sun; no two alike in width, and fewer on the smaller face
FEET = [(9.0, 'nv_red', 5.4)]
BEDS = {True: [(0.07, 'nv_red', 6.8), (0.12, 'nv_coral', 7.4), (0.17, 'nv_red', 5.8), (0.25, 'nv_cream', 6.4), (0.28, 'nv_violet', 5.4), (0.38, 'nv_red', 6.2), (0.45, 'nv_coral', 7.2), (0.53, 'nv_pink', 7.4),
               (0.57, 'nv_violet', 6.0), (0.65, 'nv_red', 5.4), (0.71, 'nv_coral', 6.8), (0.745, 'nv_violet', 5.6), (0.80, 'nv_red', 5.4), (0.89, 'nv_pink', 6.8), (0.94, 'nv_cream', 6.8)] + FEET,
        False: [(0.12, 'nv_red', 6.6), (0.21, 'nv_coral', 7.2), (0.39, 'nv_cream', 6.7), (0.54, 'nv_red', 5.9), (0.70, 'nv_pink', 7.0), (0.84, 'nv_red', 5.6), (0.97, 'nv_coral', 6.8)] + FEET}
# joints that cross the beds, each a crooked line of (x, row) points
CRACKS = {True: [[(27, 29), (28, 33), (26.6, 36), (28.4, 40), (28, 44)], [(41, 21), (40.4, 24), (42, 27), (41, 31)]],
          False: [[(39, 42), (40, 45), (39, 49)]]}


def depth(art):
    """How deep into the beds each pixel lies: 0 on the skyline, 1 at our feet, read between the guide lines column by column."""
    P = PLAN[art]
    rows = np.array([curve(P['crest'], np.arange(N) + 0.5)] + [curve(L, np.arange(N) + 0.5) for _, L in P['lines']])
    rows = np.maximum.accumulate(rows + np.arange(len(rows))[:, None] * 1e-3, axis=0)
    deep = [0.0] + [v for v, _ in P['lines']]
    out = np.zeros((N, N))
    for x in range(N):
        out[:, x] = np.interp(np.arange(N) + 0.5, rows[:, x], deep)
    return out


def beds(v, plain, thick, layers):
    """Which bed each depth falls in; a bed that would be thinner than `thick` rows there gives way to the one above it. `plain`: the depths before any bulge, so that a bed ends once and not in dashes."""
    ends = np.array([b[0] for b in layers])
    i = np.searchsorted(ends, v.ravel()).reshape(N, N)
    per = np.maximum(np.gradient(plain, axis=0), 1e-4)                    # depth for each row
    wide = np.diff(np.concatenate([[0], ends]))
    for _ in range(3):
        i = np.where((i > 0) & (wide[i] / per < thick), i - 1, i)
    return i


def rock(T, art):
    """The wave: its sunlit back, banded, and the shaded hollow under its lip."""
    P = PLAN[art]
    v = plain = depth(art)
    # bulges that run down the rock: the beds bend round them, their left sides take the sun, their right sides lose it
    c = XX - 0.45 * (YY - 40)
    bulge = lambda d: vn((c + d) / 11.0, YY / 40.0, 1.0, 15) + 0.24 * vn((c + d) / 4.0, YY / 15.0, 1.0, 16)      # noqa: E731
    v = v + (0.07 * (bulge(0) - 0.6) + 0.03 * (vn(XX / 9.0, YY / 7.0, 1.0, 3) - 0.5)) * np.clip(1.6 * v, 0, 1) * np.clip((1.3 - v) / 0.4, 0.3, 1)
    top = curve(P['crest'], XX + 0.5)
    ex = np.interp(YY + 0.5, [r for r, _ in P['edge']], [x for _, x in P['edge']])
    rx = np.interp(YY + 0.5, [r for r, _ in P['rim']], [x for _, x in P['rim']])
    lip = P['edge'][0][0]
    back = (YY + 0.5 >= top) & (XX + 0.5 < np.where(YY + 0.5 < lip, 63, ex))
    under = (YY + 0.5 >= lip) & (XX + 0.5 >= ex) & (XX + 0.5 < rx)
    if 'hollow' in P:                                                     # a lip that hooks downwards: the hollow and the air under it as outlines
        back, under = (YY + 0.5 >= top) & (XX < 63) & ~poly(P['hollow']), poly(P['hollow']) & ~poly(P['air'])
    # light on the back: full on the shoulder that faces the low sun at the left, falling off towards the turn of the lip; long swells and hollows run with the beds
    near = np.clip((ex - XX) / 13.0, 0, 1)
    swells = vn(XX / 15.0 + v * 2, v * 4.2, 1.0, 9) - 0.5
    turn = np.clip((bulge(1.6) - bulge(-1.6)) * 5.0, -2.2, 1.0) * np.clip((YY - top) / 6.0, 0.25, 1) * np.clip((1.25 - v) / 0.3, 0.25, 1)
    sun = 1.7 * near - 1.1 + 0.9 * swells + turn + 0.8 * (YY + 0.5 < top + 1.2)
    grain = 1.0 * (vn(XX / 16.0, v * 46.0, 1.0, 12) - 0.5)
    i = beds(v, plain, 1.3 + 0.9 * np.clip((24 - XX) / 18.0, 0, 1), BEDS[art])
    i = np.where((XX > np.where(art, 47 + 1.4 * (YY - top), 52.5)) & (YY + 0.5 < lip + 5) & (v > 0.12), 0, i)                    # the lip itself is one plain red bed: a pale line there is a mouth
    i = np.where(np.isin(i, [k for k, b in enumerate(BEDS[art]) if b[1] == 'nv_violet']) & (XX < 22 + 3 * vn(XX, YY, 3.0, 8)) & (plain < 1), i - 1, i)      # the violet beds pinch out at the left
    for k, (_, name, st) in enumerate(BEDS[art]):
        T.put(back & (i == k), name, whole(st + sun + grain, 2))
    # the hollow: the same beds seen from inside, bent along its curve, in violet shade that takes a little warm light back from the ground
    t = np.clip((XX + 0.5 - ex) / np.maximum(rx - ex, 0.5), 0, 1)
    j = np.searchsorted([0.22, 0.36, 0.6, 0.74], (t + 0.16 * (vn(XX / 5.0, YY / 6.0, 1.0, 5) - 0.5)).ravel()).reshape(N, N)
    warm = 1.4 * np.clip((YY - lip - 8) / 14.0, 0, 1)
    for k, (name, st) in enumerate((('nv_redshade', 3.4), ('nv_violet', 2.4), ('nv_redshade', 2.6), ('nv_red', 2.4), ('nv_redshade', 4.8))):
        T.put(under & (j == k), name, whole(st + warm + 0.8 * (vn(XX / 3.0, YY / 5.0, 1.0, 6) - 0.5) + 1.7 * (_hash(np.floor((YY - 0.5 * XX) / 3.4 + 2 * vn(XX / 4.0, YY / 9.0, 1.0, 7)), 0 * XX, 8) - 0.5), 2))
    for n, line in enumerate(CRACKS[art]):
        q = np.array(line)
        for r in np.arange(np.ceil(q[0, 1] - 0.5), q[-1, 1]):
            x = int(np.interp(r + 0.5, q[:, 1], q[:, 0]))
            if 0 <= x < N and r < N and _hash(r, n, 31) > 0.12:
                on = box(x, r, x, r) & back & (plain < 0.98)
                T.lift(on, -3.0)
                T.lift(shifted(on, 1, 0) & back, 0.8)
    return back, under


# the far range and the red ridges on the skyline: (column, rows above the desert floor)
RANGE = [(0, 5), (4, 7.4), (7, 6), (11, 8.6), (14, 7), (18, 7.8), (22, 5.6), (26, 6.6), (30, 5), (57, 5.4), (60, 7.8), (64, 6.2)]
RIDGE = [(-1, 6), (1, 6.6), (3, 4.2), (4.5, 4.4), (6, 1.8), (8, 2.4), (9.5, 4.4), (11, 3.4), (12.4, 4), (14, 1.6), (17, 1), (19, 2.8), (21, 1.8), (24, 1.2), (56, 1.4), (58, 3), (59.6, 2.2), (61.4, 4.6), (64, 3.4)]


def far(T, art):
    """What lies behind, small and sharp in the dry air: a long blue range, dark red jagged ridges, and the desert floor with its sage."""
    g = PLAN[art]['land']
    for pts, name, lit, dark in ((RANGE, 'nv_range', 6.4, 4.6), (RIDGE, 'nv_red', 4.6, 2.4)):
        low = np.where((XX > 50) & (not art), np.where(pts is RIDGE, 0.0, 0.4), 1.0)     # on the face the skyline stays low under the lip, so that sky shows there
        h = curve(pts, XX + 0.5) * low
        slope = curve(pts, XX + 1.5 + 0.5 * (YY - g)) - curve(pts, XX - 0.5 + 0.5 * (YY - g))
        T.put((YY + 0.5 >= g - h) & (YY <= g) & (low > 0), name, whole(np.where(slope > 0, lit, dark) + 0.12 * (YY - g) + 0.8 * (vn(XX / 2.0, YY / 2.0, 1.0, 43) - 0.5), 2))
    T.put(YY > g, 'nv_sand', whole(4.8 - 0.16 * (YY - g) + 1.0 * (vn(XX / 5.0, YY / 1.2, 1.0, 50) - 0.5), 2))
    T.put((YY > g) & (vn(XX / 1.8, YY / 0.9, 1.0, 52) > 0.70), 'nv_sage', whole(3.4 + 0.1 * (YY - g), 2))


def ground(T, art):
    """The desert floor at the foot of the wave, quiet and small, with the wave's shade on it and a few small sages."""
    P = PLAN[art]
    on = YY + 0.5 >= curve(P['foot'], XX + 0.5)
    T.put(on, 'nv_sand', whole(5.6 + 0.8 * (vn(XX / 6.0, YY / 1.2, 1.0, 50) - 0.5), 2))
    T.put(on & (XX > 49 + 1.2 * (YY - 50)), 'nv_violet', 4.0)
    for n, (x, foot, wide, high) in enumerate(P['sage']):
        bush(T, x, foot, wide, high, 7 + n)


def slab(T, art):
    """The near slab across the bottom of the panel, a plane of its own: a dark drop behind it, a crisp lit edge, and grain far coarser than the wave's because it is under our nose."""
    e = curve(PLAN[art]['slab'], XX + 0.5)
    T.put((YY + 0.5 >= e - 1.1 - XX / 40.0) & (YY + 0.5 < e), 'nv_redshade', whole(2.6 + 1.2 * (vn(XX / 5.0, YY / 2.0, 1.0, 61) - 0.5), 2))
    on = YY + 0.5 >= e
    down = np.floor(YY + 0.5 - e)
    lumps = vn(XX / 7.0 + 0.2 * YY, YY / 2.6, 1.0, 63) - 0.5
    T.put(on, 'nv_coral', whole(8.0 + 1.8 * lumps - 0.06 * down, 2))
    T.put(on & (vn(XX / 9.0 + 0.3 * YY, YY / 2.2, 1.0, 68) > 0.62), 'nv_pink', whole(7.6 + 1.2 * lumps, 2))
    pit = on & (down >= 2) & (_hash(np.floor(XX / 2), YY, 66) > 0.93) & ~box(0, PLAN[art]['home'][1] - 8, 51, PLAN[art]['home'][1])        # none where the lizard goes: a red pit at its mouth is a tongue
    T.put(pit, 'nv_red', 6.4)
    T.lift(shifted(pit, 0, 1) & on & ~pit, 1.0)
    joint = on & (np.abs(XX - 54 - np.floor(0.6 * down) - (down == 3)) < 0.5)
    T.put(joint, 'nv_redshade', 3.4)
    T.lift(shifted(joint, 1, 0) & on & ~joint, 1.2)
    T.put(on & (down < 1), 'nv_cream', whole(7.6 + 1.6 * (vn(XX / 4.0, 0 * YY, 1.0, 64) - 0.5), 2))


# ---- the hiker

HEAD = ['.ccc.',
        'cccc.',
        'csen.',
        'hSss.']
AWAY = ['.ccc.',                                    # the back of the head, on the way round
        '.ccc.',
        '.hhh.',
        '.hhh.']
PACK = ['.jPPj.',
        'jPPPPj',
        'jPPPPj',
        '.PPPP.']
TORSO = ['.Pjj..',
         'PPjjj.',
         'PPjjJ.',
         '.PjjJ.']
LEGS = {'stand': ['..ddD.', '..ddD.', '..d.D.', '..kk.k'],
        'wide': ['..ddD.', '.dd.DD', '.d...D', 'kk...k'],
        'pass': ['..ddD.', '..ddD.', '..dDk.', '..kk..']}
CLOTH = dict(c=('nv_cloth_red', 6.4), h=('nv_hair', 1.0), s=('nv_skin', 5.0), S=('nv_skin', 3.8), n=('nv_skin', 5.6), e=('nv_hair', 0.0), j=('nv_cloth_yellow', 6.4), J=('nv_cloth_yellow', 4.6),
             P=('nv_cloth_teal', 5.0), d=('nv_sand', 6.8), D=('nv_sand', 4.6), k=('nv_bark', 2.4))
# pose by pose: pixels back from the top of the crest, which way the hiker faces, the legs, what the hands do
ON = {}
for _p in (0, 1, 2, 3, 4, 5, 30, 31):
    ON[_p] = (0, 1, 'stand', 'brow')
ON.update({6: (0, 1, 'stand', 'low'), 7: (0, 1, 'stand', 'strap'), 8: (0, 1, 'stand', 'strap'), 9: (0, 1, 'stand', 'strap'), 10: (0, 1, 'stand', 'strap'), 11: (0, 0, 'stand', 'low'),
           12: (2, -1, 'wide', 'low'), 13: (5, -1, 'pass', 'low'), 14: (7, -1, 'wide', 'low'), 15: (10, -1, 'pass', 'low'), 16: (12, -1, 'wide', 'low'), 17: (14, -1, 'stand', 'low'), 18: (14, -1, 'stand', 'brow'), 19: (14, -1, 'stand', 'brow'),
           20: (14, 0, 'stand', 'low'), 21: (12, 1, 'wide', 'knee'), 22: (10, 1, 'pass', 'low'), 23: (8, 1, 'wide', 'knee'), 24: (6, 1, 'pass', 'low'), 25: (4, 1, 'wide', 'knee'), 26: (2, 1, 'pass', 'low'), 27: (0, 1, 'wide', 'knee'),
           28: (0, 1, 'stand', 'low'), 29: (0, 1, 'stand', 'low')})


def reach(T, a, b, ink, hand):
    """An arm from the shoulder a to the hand b."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, *(hand if i == n else ink))


def hiker(T, art, p):
    P = PLAN[art]
    away, face, legs, hands = ON[p]
    x = P['top'][0] - away
    foot = int(np.ceil(curve(P['crest'], x + 3.0) - 0.5)) - 1           # the row above the rock's first row, under the middle of the body
    flip = face < 0
    on = T.sprite(LEGS[legs], x, foot, CLOTH, flip)
    for q in np.nonzero(on[foot])[0]:                                    # on the slope the lower leg reaches down to the rock
        low = int(np.ceil(curve(P['crest'], q + 0.5) - 0.5)) - 1
        for r in range(foot, low):
            T.dot(q, r, 'nv_sand', 5.6)
            T.dot(q, r + 1, 'nv_bark', 2.4)
    T.sprite(TORSO if face else PACK, x, foot - 4, CLOTH, flip)
    T.sprite(HEAD if face else AWAY, x + (0 if flip else 1), foot - 8, CLOTH, flip)
    at = lambda i, r: (x + (5 - i if flip else i), foot - r)             # noqa: E731  a place on the body: columns forward from the back, rows up from the foot
    arm, skin = ('nv_cloth_yellow', 7.6), ('nv_skin', 5.6)
    if hands == 'brow':
        for q in ((3, 6), (4, 6), (5, 6), (5, 7), (6, 7), (5, 8), (6, 8)):
            T.dot(*at(*q), *arm)
        for q in ((6, 9), (5, 10), (6, 10)):
            T.dot(*at(*q), *skin)
    elif hands == 'strap':
        reach(T, at(3, 6), at(5, 6), arm, skin)
    elif hands == 'knee':
        reach(T, at(3, 6), at(5, 4), arm, skin)
    elif face:
        reach(T, at(3, 6), at(3, 4), arm, skin)


# ---- the lizard

# D dark spot, d back, m side, l belly, B the dark blotch behind the foreleg, e eye, f foot
REST = ['...........ddd...',
        '..dDddDddDdmmem..',
        '.dmmmDmmDmmmmmmm.',
        'mmmmmmmmBmmmlll..',
        'f.fmlllllllmf.f.f']
PUSH = ['...........dddd..',
        '..........dmmemm.',
        '.......dDdmmmmmmm',
        '...dDddmmDmmlll..',
        '.ddmmDmmmBmml....',
        'mmmmmmlllll.mm...',
        '.mmm.........m...',
        'f.f.f.......f.f.f']
RUN = [['..........ddDd...',
        '..dDddDddmmmmem..',
        'ddmmDmmmBmmmmmmll',
        '..mmmllllllmm....',
        'mmm..........mm..',
        'f.f...........f.f'],
       ['..........ddDd...',
        '..dDddDddmmmmem..',
        'ddmmDmmmBmmmmmmll',
        '...mmlllllmmm....',
        '....mm...mm......',
        '...f.f..f.f......']]
# coming round, seen half from the front
ROUND = ['..dddd............',
         '.mmemmdDdd........',
         'llmmmmmmdDdd......',
         '..mBmmmmmmmdd.....',
         '..mm..lmmmmmddd...',
         '.mm....mm..mmddD..',
         'f.f.f.f.f.f..ddDdd']
SCALE = dict(D=('nv_lizard', 1.4), d=('nv_lizard', 3.6), m=('nv_lizard', 4.6), l=('nv_lizard', 6.8), B=('nv_paint_blue', 1.4), e=('nv_hair', 0.0), f=('nv_lizard', 3.4))
# pose by pose: pixels from its warm spot, which way it faces, the drawing
AT = {p: (0, 1, 'rest') for p in range(BEATS)}
AT.update({2: (0, 1, 'push'), 4: (0, 1, 'push'), 6: (0, 1, 'push'),
           14: (3, 1, 'run0'), 15: (8, 1, 'run1'), 16: (12, 1, 'run0'), 17: (15, 1, 'rest'), 18: (15, 1, 'rest'), 19: (15, 1, 'rest'), 20: (13, -1, 'round'),
           21: (12, -1, 'run0'), 22: (7, -1, 'run1'), 23: (3, -1, 'run0'), 24: (0, -1, 'rest'), 25: (0, -1, 'rest'), 26: (1, 1, 'round')})
SEED = {8 + i: xy for i, xy in enumerate([(-1, 14), (4, 12), (9, 13), (14, 11), (19, 12), (24, 10), (30, 11), (36, 9), (42, 11), (47, 14), (51, 18), (56, 23), (61, 29)])}      # the drifting seed: column and rows above the lizard's feet


def lizard(T, art, p):
    away, face, kind = AT[p]
    x, foot = PLAN[art]['home'][0] + 9 + away, PLAN[art]['home'][1]
    rows = {'rest': REST, 'push': PUSH, 'run0': RUN[0], 'run1': RUN[1], 'round': ROUND}[kind]
    flip = face < 0 if kind != 'round' else p == 26
    w = len(rows[0])
    # the tail: long, thin, lying on the rock behind it
    if kind != 'round':
        h = 1 if kind == 'rest' else 3
        bend = [0, 0, 0.3, 0.4, 1.0, 1.0, 1.0, 0.4, 0] if kind == 'rest' else [0, 0.4, 0.8, 1.0, 1.4, 2.0, 2.0, 1.4, 1.0] if kind == 'push' else [0, 0, -0.4, -0.8, -0.4, 0, 0.4, 0.6, 0.4]
        for i, b in enumerate(bend):
            u = (x + w - 1 + i) if flip else (x - i)
            T.dot(u, foot - h + b, 'nv_lizard', 3.8 if i % 3 else 2.4)
            if i < 4:
                T.dot(u, foot - h + b + 1, 'nv_lizard', 5.0)
    T.sprite(rows, x, foot, SCALE, flip)


def shade_under(T, art, p):
    """The lizard's own soft shadow, thrown to the right on the rock."""
    away, face, kind = AT[p]
    x, foot = PLAN[art]['home'][0] + 9 + away, PLAN[art]['home'][1]
    on = np.hypot((XX - x - 9) / 8.5, (YY - foot + 0.5) / 1.3) < 1
    T.lift(on, -2.4)


def seed(T, art, p):
    if p in SEED:
        x, h = SEED[p]
        y = PLAN[art]['home'][1] - round(h * (1 if art else 0.8))
        for dx, dy, st in (((0, 0, 10), (1, 0, 9), (1, -1, 7.6), (-1, 1, 6.6)), ((0, 0, 10), (0, -1, 9), (-1, -1, 7.6), (1, 1, 6.6)))[p % 2]:
            T.dot(x + dx, y + dy, 'nv_cloth_white', st)


def bush(T, x, foot, wide, high, seed_, ramp='nv_sage'):
    """A low dry bush in a crack: a dark heart, uneven twiggy tufts that lean apart, pale where they face the sun at the left."""
    for i in range(wide * 3):
        a = _hash(i, 1, seed_) * 2 - 1
        tall = high * (0.55 + 0.45 * _hash(i, 2, seed_)) * (1 - 0.55 * a * a)
        n = int(tall * 2)
        for j in range(n + 1):
            q = j / max(n, 1)
            T.dot(x + a * wide * 0.5 * (0.35 + 0.65 * q), foot - tall * q, ramp if i % 4 else 'nv_drygrass', 1.8 + 4.6 * q - 1.3 * a + 1.2 * (_hash(i, 3, seed_) - 0.5))


# ---- for the designs that follow: tried only in still scenes, called by nothing in this picture

def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle and whether it is inside (below 1)."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


def snowfield(T, on, seed_=1, light=0.3, turn=-1, base=3.0):
    """Snow over the mask `on`: a few broad swells, cream where they face the sun (turn: 1 from the right, -1 from the left), blue behind them. light 0: all in shade; `base`: the step of its shade."""
    a = vn(XX / 15.0, YY / 5.0, 1.0, seed_)
    b = vn((XX + 2.0 * turn) / 15.0, (YY - 0.6) / 5.0, 1.0, seed_)
    face = np.clip((a - b) * 9.0, -1, 1)
    T.put(on, 'nv_snow', whole(base + light * (2.2 + 1.7 * face) + (1 - light) * 0.7 * face, 4))


def pine(T, x, foot, tall, snow=0.7, turn=-1, seed_=0):
    """A narrow mountain pine `tall` rows high with drooping loads of snow: unlike tiers, a dark ragged underside to each, left and right a row apart."""
    k = max(3, int(tall / 4.2))
    half = tall * 0.21
    T.put((np.abs(XX - x) < 0.62 * half * np.clip((YY - foot + tall) / tall, 0, 1) + 0.3) & (YY > foot - tall) & (YY < foot - 1), 'nv_pine', 1.6)
    for i in range(k):
        t = (i + 1.0) / k
        y0 = foot - tall + tall * (i + 0.15) / k
        for side in (-1, 1):
            w = half * t ** 0.8 * (0.78 + 0.44 * float(_hash(i, side, seed_)))
            y = y0 + (side > 0)
            for d in range(int(round(w)) + 1):
                r = y + 0.55 * d + tall / k * 0.35
                T.dot(x + side * d, r + 1, 'nv_pine', 2.2)
                T.dot(x + side * d, r + 2, 'nv_pine', 1.4 if d % 2 else 2.8)
                T.dot(x + side * d, r, 'nv_snow' if d < w * (0.4 + 0.7 * snow) and snow > 0 else 'nv_pine', (7.0 if side == turn else 3.4) if snow > 0 else 4.0)
    for y in range(int(foot - tall * 0.16), int(foot) + 1):
        T.dot(x, y, 'nv_bark', 2.0)


def rock_wall(T, on, name, step, seed_=1, tilt=0.5, shelf=None):
    """A rock face over the mask `on`: a few large leaning masses in three or four tones, a dark joint between some, a lit edge at the left of each; shelf: a ramp to lie on its few ledges."""
    u = XX + tilt * YY + 5.0 * (vn(XX, YY, 13.0, seed_) - 0.5)
    k = np.floor(u / 7.0)
    part = u / 7.0 - k
    tone = 2.6 * (_hash(k, np.floor((YY + 6 * _hash(k, 0 * k, seed_)) / 11.0), seed_) - 0.5)
    T.put(on, name, whole(step + tone + 1.2 * (vn(XX / 2.2, YY / 4.0, 1.0, seed_ + 3) - 0.5) + 0.9 * (part < 0.20) - 1.9 * (part > 0.87), 2))
    if shelf:
        lies = on & ((YY + 9 * _hash(k, 0 * k, seed_ + 5)) % 13.0 < 1.4) & (part > 0.05) & (part < 0.1 + 0.75 * _hash(k, 0 * k + 1, seed_))
        T.put(lies, shelf, 5.0)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nv_noon', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        far(T, art)
        rock(T, art)
        ground(T, art)
        slab(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    shade_under(T, art, p)
    hiker(T, art, p)
    seed(T, art, p)
    lizard(T, art, p)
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
