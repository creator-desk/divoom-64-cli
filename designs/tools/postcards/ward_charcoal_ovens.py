"""ward-charcoal-ovens: six great stone beehives in a row across a snowy sage valley, a patch of winter sun sliding down the row, elk grazing below; Nevada, on a 64x64 LED panel.

The picture. We stand on a low rise and look along the row at an angle, so that each oven is smaller than the last and half hides behind the one before it. The nearest shows its courses of rough stone, its arched door, two stones gone
from the rim and the snow the storm left on one shoulder. The sun comes from the left, so the doors lie on the shaded side: they are cold, dark and empty. The upper opening of each oven is on the side away from us. Behind stands
a dark range with bands of snow, and heavy slate cloud breaks to pale gold just above it. Sage pokes through the snow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A patch of sun comes over the valley towards us. It reaches the farthest oven first and warms one after another, grey to honey. As it reaches the elk the
bull lifts his head; his breath shows; he turns to look at the ovens. The light crosses the herd and is gone. The bull goes back to grazing. The calf steps back from the hole it has eaten out, the cow paws it open again, two strokes
with snow flying, and stands guard while the calf comes in to eat.

How the loop closes. Frame 0 is the middle of the story: sun on the nearest ovens, its edge just at the bull. The patch travels one way, as a gap in moving cloud does; it leaves under our feet, the whole valley lies in shade for
about two and a half seconds, and the next one starts far off behind the last oven. Heads go down where they came up. Loose snow slides into the hole when the calf steps away, and the cow clears it again. The far elk never stop grazing.

The light. The valley is painted twice, under cloud and in the sun, and each pixel is mixed by how near its place on the ground is (`near`), so the patch keeps its shape over ground, stone and animals alike (`bright`); its edge lies aslant and slides across each wall. The long blue
shadows exist only in the sunlit painting, so they come and go with the light.

The face. The clock and date stand on still, dark cloud with the light text pair. The row runs across the lower half, its first oven just below row 28. The elk there are drawn again at a smaller size, so that the ovens stay huge.

Facts, from written sources. Six ovens south of Ely, built by itinerant Swiss Italian masons for the smelters at Ward and worked from 1876 to 1879: 30 feet high, 27 feet across at the foot, walls about 2 feet thick, of quartz latite
welded tuff. Rocky Mountain elk have a dark shaggy neck, a paler body and a buff rump.

Scale. The nearest oven is 9 m high: 37 rows in the art, 28 on the face; its door is 2 m. A bull stands 1.5 m at the shoulder and is nearer to us than the ovens: 11 rows in the art, 8 on the face. The cow beside the second oven's
door, at the ovens' own distance, is 5 rows high beside a door of 6.

Helpers: `trace` (a line of sight onto a round stone oven, giving height, bearing and slope, so rings, doors and snow follow the curve), `shadowed`, `near`, `bright`, `pit`, `breath`, `sage`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ward-charcoal-ovens'
FRAMES, SPEED = 48, 200
META = {"title": "Charcoal Ovens", "category": "nature",
        "description": "Six stone charcoal ovens, tall as houses and shaped like beehives, stand in a row in a snowy sage valley near Ely, Nevada. A patch of winter sun slides down the row while elk graze below. "
                       "#nevada #elk #pixelart"}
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
    # heavy winter cloud (added): dark slate that carries the light text pair (0-3), dove (5-6), the pale gold of the break (8-10)
    'nv_storm': pk.make_ramp(['#2C3850', '#46526A', '#646E82', '#98989E', '#DCC69C', '#FFF0C6']),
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
    # the ovens' stone under cloud, grey with a little brown, and in the sun, honey (both added): the light runs from one to the other
    'nv_ovenshade': pk.make_ramp(['#1C1C32', '#363649', '#565460', '#7A7576', '#A29C96', '#CCC6BA']),
    'nv_ovensun': pk.make_ramp(['#2A2238', '#54424C', '#846658', '#B48E6C', '#DEBE92', '#FCEAC6']),
    # the dark range under heavy cloud (added): slate, not the clear-air blue of nv_range
    'nv_slate': pk.make_ramp(['#182038', '#28354F', '#3E4F68', '#62758C', '#94A3B2', '#CCD2D4']),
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
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_storm', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade')   # quarter steps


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


# ---- the plan of each version, in metres and rows

# focus: pixels a metre at one metre off; eye: metres above the snow; level: the horizon's row; middle: the column straight ahead;
# first, step: where the nearest oven's middle stands (metres right, metres off) and how far it is from one to the next
PLAN = {
    True: dict(focus=90.0, eye=3.9, level=26.0, middle=32.0, first=(-4.2, 21.6), step=(4.95, 9.6), sky=[(0, 1.0), (10, 2.4), (16, 4.4)]),
    False: dict(focus=62.0, eye=3.3, level=46.5, middle=32.0, first=(-5.7, 20.2), step=(5.5, 9.5), sky=[(0, 0.8), (14, 1.7), (27, 2.5), (32, 4.4)]),
}
HIGH, WIDE = 9.0, 4.1                   # an oven's height and the radius of its foot
SUN = np.array([-0.80, 0.40, -0.45]) / np.linalg.norm([-0.80, 0.40, -0.45])      # towards the sun: from the left, a little behind us


def round_at(h):
    """The oven's radius h metres above the snow: steep below, drawn in above, cut off blunt at the rim."""
    return WIDE * np.clip(1 - np.clip(h / 10.3, 0, 1) ** 1.8, 0, 1) ** 0.72


def ovens(P):
    return [(P['first'][0] + i * P['step'][0], P['first'][1] + i * P['step'][1]) for i in range(6)]


def trace(P, ox, oz, seed_):
    """Where the line of sight through each pixel meets one oven: is it hit, its height and bearing there, its distance and which way the wall faces."""
    dx, dy = (XX + 0.5 - P['middle']) / P['focus'], (P['level'] - YY - 0.5) / P['focus']
    hit, height, turn, far_ = np.zeros((N, N), bool), np.zeros((N, N)), np.zeros((N, N)), np.full((N, N), 1e9)
    for z in np.linspace(oz - 4.6, oz + 1.5, 260):
        x, h = dx * z - ox, P['eye'] + dy * z
        a = np.arctan2(x, -(z - oz))                                     # 0 faces along the line towards us, positive to the right
        rim = HIGH - 0.55 * (np.abs(a - 0.5) < 0.34) - 0.25 * (np.abs(a + 0.9) < 0.2)    # two stones gone from the rim
        new = ~hit & (h >= 0) & (h < rim) & (np.hypot(x, z - oz) < round_at(h))
        hit |= new
        height[new], turn[new], far_[new] = h[new], a[new], z
    slope = (round_at(height + 0.1) - round_at(height - 0.1)) / 0.2
    face = np.stack([np.sin(turn), -slope, -np.cos(turn)]) / np.sqrt(1 + slope ** 2)
    return hit, height, turn, far_, face


DOOR = 0.60                                                             # the doors look out to the right of us, on the side away from the sun


def shadowed(P, x, h, z, skip=None):
    """Is a place in the shadow of an oven, when the sun is out?"""
    out = np.zeros(np.shape(x), bool)
    for i, (ox, oz) in enumerate(ovens(P)):
        if i == skip:
            continue
        for t in np.linspace(0.3, 24, 80):
            y = h + SUN[1] * t
            out |= (y < HIGH) & (np.hypot(x + SUN[0] * t - ox, z + SUN[2] * t - oz) < round_at(y))
    return out


def near(z):
    """How near a distance is, in even steps for the eye: the light's place is measured on this scale."""
    return -np.log(np.maximum(z, 1e-3)) + np.log(90.0)


def paint_ovens(A, B, P, where):
    for i in range(5, -1, -1):
        ox, oz = ovens(P)[i]
        hit, h, a, z, face = trace(P, ox, oz, i)
        k = P['focus'] / oz                                              # pixels a metre
        course = 0.60 if k > 3.4 else 0.74 if k > 2.3 else 1.0
        up = h + 0.22 * (vn(a * 4.0, h / 0.8, 1.0, i + 60) - 0.5)
        row = np.floor(up / course)
        long_ = (1.05 if k > 3.4 else 1.5 if k > 2.3 else 2.0) * (0.75 + 0.6 * _hash(row, 0 * row, i + 11))
        along = a * round_at(h) / long_ + 7.3 * _hash(row, 0 * row, i)
        stone = _hash(np.floor(along), row, i + 3)
        tone = (2.6 * (stone - 0.5) - 1.3 * (stone > 0.86)) * min(1.0, k / 3.2) + 1.2 * (vn(a * 3, h / 2.2, 1.0, i) - 0.5)
        joint = ((up / course - row < 0.36) & (_hash(np.floor(along), row, i + 8) > 0.35) | (along - np.floor(along) < 0.9 / (k * long_))) & (k > 2.0)
        lit = np.clip(np.tensordot(SUN, face, 1), 0, 1)
        sky_ = 0.5 + 0.5 * face[1]
        st = 3.3 + 1.7 * sky_ + (1.2 + 0.28 * i) * face[0] * -1 + 0.8 * tone - 0.9 * joint
        limb = hit & ~shifted(hit, -1, 0)                                # the far edge of each wall is darkest, so that no two ovens melt together under the cloud
        A.put(hit, 'nv_ovenshade', whole(st + 0.5 * (i % 2) - 1.0 * limb, 2))
        B.put(hit, 'nv_ovensun', whole(np.where(lit > 0.04, 4.2 + 4.3 * lit ** 0.7 + 0.9 * tone - 1.5 * joint, 3.2 + 0.6 * tone - 0.7 * joint), 2))
        B.put(hit & (stone > 0.84) & (lit > 0.04) & ~joint & (k > 2.0), 'nv_stone', whole(4.4 + 2.9 * lit ** 0.7, 2))      # a few stones stay grey in the sun
        # the doorway: an arch 1.8 m high, deep and cold; only its left cheek catches a little light
        side = (a - DOOR) * WIDE
        arch = hit & (np.abs(side) < 0.95) & (h < 1.3 + 0.7 * np.sqrt(np.clip(1 - (side / 0.95) ** 4, 0, 1)))
        frame = hit & ~arch & (np.abs(side) < 1.5) & (h < 1.9 + 0.75 * np.sqrt(np.clip(1 - (side / 1.5) ** 2, 0, 1))) & (h > 1.0)
        for T, n, s in ((A, 'nv_ovenshade', 1.0), (B, 'nv_ovensun', 1.2)):
            T.lift(frame, s * 0.9)
            T.put(arch, n, whole(0.3 + 0.9 * (side < -0.35), 2))
        # snow that the storm left on one shoulder, and round the foot
        lie = 0.55 * vn(a * 5.0, h / 0.9, 1.0, i + 20) + 0.45 * vn(a * 11.0, h / 0.45, 1.0, i + 40)
        cap = hit & (np.abs(a + 0.75) < 0.6) & (h > 4.4) & (lie + 0.06 * (h - 7.2) - 0.45 * np.abs(a + 0.75) + 0.10 * (up / course - row) > 0.44)
        top = hit & (h > HIGH - 0.45) & (np.abs(a + 0.4) < 0.7)
        foot = hit & (h < (0.25 + 0.9 * vn(a * 3.4, 0 * a, 1.0, i + 9) + 0.8 * (i == 0)) * np.clip(np.abs(a - DOOR) * 1.3 - 0.35, 0, 1))
        for T, up in ((A, 0.0), (B, 1.0)):
            T.put(cap | top, 'nv_snow', whole(2.9 + 0.9 * sky_ + up * 3.6 * np.clip(lit, 0, 1) ** 0.6 + 0.8 * (lie - 0.5), 4))
            T.put(foot, 'nv_snow', whole(2.2 + 0.5 * sky_ + up * 2.6 * np.clip(lit, 0, 1) ** 0.6, 4))
        where[hit] = (near(oz - 2.0) - 0.27 * np.clip((dxz(P, z) - ox) / WIDE, -1, 1))[hit]      # the light's edge lies aslant, so it slides across each wall from right to left


def dxz(P, z):
    return (XX + 0.5 - P['middle']) / P['focus'] * z


def sky(T, P, art):
    """Heavy cloud: slate banks with paler heads, drawn in long level drifts, and a ragged break of pale gold low over the range."""
    st = sky_steps(P['sky'], YY)
    big = vn(XX / 17.0, YY / 4.6, 1.0, 5) - 0.5
    small = vn(XX / 7.0, YY / 2.4, 1.0, 9) - 0.5
    under = vn(XX / 17.0, (YY + 1.6) / 4.6, 1.0, 5) - 0.5
    st = st + 1.9 * big + 1.0 * small + 3.4 * np.clip(big - under, -0.3, 0.3)
    if not art:
        st = np.where((YY < 25), np.clip(st, 0.4, 2.75), st)
    T.put(YY >= 0, 'nv_storm', whole(st, 4))
    low = 13.6 if art else 29.0
    for gx, gy, wide, deep in ((47, low, 23, 3.0), (34, low - 3.2, 11, 1.1), (58, low - 4.2, 9, 1.0)):
        rag = 2.6 * (vn(XX / 4.0, 0 * XX, 1.0, gx) - 0.5)
        gap = 1 - np.hypot((XX - gx) / wide, (YY - gy - rag) / (deep * (0.55 + 0.9 * vn(XX / 5.0, 0 * XX, 1.0, gx + 7))))
        T.put((gap > 0.04) & (YY > (0 if art else 25)), 'nv_storm', whole(5.0 + 4.8 * np.clip(gap, 0, 0.7) / 0.7, 4))


RANGE = {True: [(-2, 13), (5, 11), (12, 14), (20, 17), (27, 18), (34, 15.4), (41, 17), (47, 16.0), (53, 16.2), (58, 14.4), (66, 18)],
         False: [(-2, 28), (4, 29), (10, 32), (18, 34.6), (26, 33), (33, 35), (40, 32), (46, 29.4), (51, 31.4), (57, 28.6), (62, 30), (66, 31)]}


def far(T, P, art):
    """The dark range across the valley: pinyon slopes nearly black under the cloud, long snow bands that lie along the ledges and run down the gullies."""
    top = curve(RANGE[art], XX) + 1.2 * (vn(XX / 2.6, 0 * XX, 1.0, 2) - 0.5)
    on = (YY > top) & (YY <= P['level'] + 1)
    deep = YY - top
    lean = vn((XX + 1.1 * deep) / 4.2, deep / 6.0, 1.0, 21) - vn((XX + 1.4 + 1.1 * deep) / 4.2, deep / 6.0, 1.0, 21)
    T.put(on, 'nv_slate', whole(2.3 + 3.4 * lean - 0.06 * deep, 2))
    band = (deep + 0.18 * XX + 3 * vn(XX / 9.0, 0 * XX, 1.0, 8)) % 5.6
    snow = on & (band < 1.7) & (vn(XX / 7.0, deep / 2.0, 1.0, 31) > 0.45) & (deep > 0.4) | on & (deep < 1.6) & (vn(XX / 4.0, 0 * XX, 1.0, 33) > 0.42)
    T.put(snow, 'nv_slate', whole(5.6 + 5.0 * lean, 2))
    low = on & (YY > P['level'] - 3.4 + 2.2 * (vn(XX / 3.2, 0 * XX, 1.0, 17) - 0.5))
    T.put(low, 'nv_pine', whole(1.7 + 1.6 * (vn(XX / 1.6, YY / 1.2, 1.0, 6) - 0.4), 2))


SAGE = {True: [(35, 47, 5, 3), (38, 48.6, 4, 2), (30, 45.4, 3, 2), (62, 62, 8, 4), (55, 63.6, 6, 3), (3, 49, 5, 3), (61, 43, 4, 2), (42, 63, 5, 3), (40, 41, 2, 1), (57, 40, 2, 1), (0, 63, 5, 3)],
        False: [(40, 55, 4, 2), (62, 57, 5, 3), (36, 62, 6, 3), (30, 58, 3, 2), (59, 52, 2, 1), (47, 54, 3, 1.6)]}


def ground(A, B, P, art, where):
    """The valley floor: snow in broad low swells, blue under the cloud and cream in the sun, the ovens' long shadows on it only while the sun is out, and sage in loose clumps."""
    on = YY + 0.5 > P['level'] + 1
    z = np.where(on, P['focus'] * P['eye'] / np.maximum(YY + 0.5 - P['level'], 0.5), 1e6)
    where[on] = (near(z) - 0.16 * (XX - 32) / 32)[on]
    u, v = dxz(P, z), z
    a, b = vn(u / 3.4, np.log(v) * 6, 1.0, 4), vn((u - 0.7) / 3.4, np.log(v) * 6 + 0.12, 1.0, 4)
    face = np.clip((a - b) * 5.0, -1, 1)
    dark = shadowed(P, u, 0 * u, v)
    A.put(on, 'nv_snow', whole(3.0 + 0.5 * face + 0.5 * (a - 0.5), 4))
    B.put(on, 'nv_snow', whole(np.where(dark, 2.2 + 0.4 * face, 5.9 + 1.3 * face + 0.7 * (a - 0.5)), 4))
    for T, up in ((A, 0.0), (B, 1.3)):
        for j, (x, foot, wide, high) in enumerate(SAGE[art]):
            sage(T, x, foot, wide, high, j, up)


def sage(T, x, foot, wide, high, seed_, up):
    """A sagebrush in the snow: a low uneven mound of grey green twigs, dark at the heart, a little snow caught on top."""
    if wide < 3:
        for i in range(wide):
            T.dot(x + i, foot, 'nv_sage', 2.8 + up)
        T.dot(x, foot - 1, 'nv_sage', 3.8 + up)
        return
    for i in range(-wide // 2, wide // 2 + 1):
        t = 1 - (2.0 * i / (wide + 1)) ** 2
        tall = max(1, int(round(high * t * (0.7 + 0.6 * _hash(i, 1, seed_)))))
        for j in range(tall):
            T.dot(x + i, foot - j, 'nv_sage', 1.9 + 2.6 * j / max(1, high - 1) - 0.25 * i + 1.2 * (_hash(i, j, seed_) - 0.5) + up)
        if tall > 1 and _hash(i, 5, seed_) > 0.72:
            T.dot(x + i, foot - tall, 'nv_drygrass', 4.6 + up)


# ---- the elk, all drawn facing left

BULL = {
    'up': ['........p...p........',
           '.........a..a........',
           '......p..a..a.p......',
           '.......a..a.aa.......',
           '...p...a..aaa........',
           '....a...aaa..........',
           '.p..a.aaa............',
           '..aa.aa..............',
           '....aa.e.............',
           '..HHHHee.............',
           '.HHEHHNN.............',
           'hhHHHNNN.............',
           '...hNNNNN............',
           '....MNNNN............',
           '....MNNNNTTTTTTTT....',
           '....MNNNNBBBBBBBTR...',
           '.....MNNBBBBBBBBBRR..',
           '.....MMNBBBBBBBBBRR..',
           '......MNbbbbbbbBBR...',
           '.......lLbbbbbb.LlR..',
           '.......l.L.....L.l...',
           '.......l.L.....L.l...',
           '.......l.L.....L..l..',
           '.......l.L.....L..l..',
           '.......l.L.....L..l..'],
    'mid': ['.....................', '.....................', '.....................', '.....................',
            '..........p..........',
            '.......p...a.........',
            '........a..a.p.......',
            '....p...a..aa........',
            '.....a..a.aa.........',
            '.....a...aa..........',
            '..p...aaaa...........',
            '...a.aaa.............',
            '....aaa..............',
            '...eaa...............',
            '.HHHeNNNNTTTTTTTT....',
            '.HEHNNNNNBBBBBBBTR...',
            'hHHHNNNNBBBBBBBBBRR..',
            'hhH.MNNNBBBBBBBBBRR..',
            '.....MMNbbbbbbbBBR...',
            '.......lLbbbbbb.LlR..',
            '.......l.L.....L.l...',
            '.......l.L.....L.l...',
            '.......l.L.....L..l..',
            '.......l.L.....L..l..',
            '.......l.L.....L..l..'],
    'graze': ['.....................', '.....................', '.....................', '.....................', '.....................', '.....................', '.....................', '.....................', '.....................',
              '......p..............',
              '.......a.............',
              '...p...a.p...........',
              '....a..aa............',
              '....a..a.............',
              '.p...aaa.TTTTTTTT....',
              '..a..aa.NBBBBBBBTR...',
              '...aaa.NNBBBBBBBBRR..',
              'p..aa.NNNBBBBBBBBRR..',
              '.aaa.NNNNbbbbbbBBR...',
              '...eNNNNlLbbbbb.LlR..',
              '..HHNNM.l.L....L.l...',
              '.HEHNM..l.L....L.l...',
              '.HHH....l.L....L..l..',
              'hHH.....l.L....L..l..',
              'hh......l.L....L..l..'],
}
BULL['turn'] = BULL['up'][:8] + ['....aaee.............', '...HHHe..............', '..hHHHNN.............', '..hhHNNN.............'] + BULL['up'][12:]     # the head turned away from us, towards the ovens
COW = {
    'up': ['...e.ee..............',
           '...eeHe..............',
           '..HHHHN..............',
           '.HHEHNN..............',
           'hHHHNNN..............',
           'hh.HNNN..............',
           '....NNNN.............',
           '....NNNNN............',
           '.....NNNNTTTTTTT.....',
           '.....NNNBBBBBBBTR....',
           '......NNBBBBBBBBRR...',
           '......NBBBBBBBBBRR...',
           '.......NbbbbbbBBR....'],
    'low': ['.....................', '.....................', '.....................', '.....................', '.....................',
            '...e.e...............',
            '..HHee...............',
            '.HEHHNN..............',
            'hHHHNNNNNTTTTTTT.....',
            'hh.HNNNNBBBBBBBTR....',
            '....NNNNBBBBBBBBRR...',
            '.....NNBBBBBBBBBRR...',
            '.......NbbbbbbBBR....'],
    'graze': ['.....................', '.....................', '.....................', '.....................', '.....................', '.....................', '.....................', '.....................',
              '.........TTTTTTT.....',
              '.......NNBBBBBBTR....',
              '......NNNBBBBBBBRR...',
              '.....NNNNBBBBBBBRR...',
              '..eeNNNNbbbbbbBBR....'],
}
LEGS = {
    'stand': ['.......lLbbbbb.LlR...', '.......l.L....L.l....', '.......l.L....L.l....', '.......l.L....L..l...', '.......l.L....L..l...', '.......l.L....L..l...'],
    'raise': ['....lll.Lbbbbb.LlR...', '....l....L....L.l....', '....l....L....L.l....', '.....l...L....L..l...', '.........L....L..l...', '.........L....L..l...'],
    'strike': ['......llLbbbbb.LlR...', '.....l...L....L.l....', '....l....L....L.l....', '...l.....L....L..l...', '...l.....L....L..l...', '..ll.....L....L..l...'],
    'draw': ['.......lLbbbbb.LlR...', '......l..L....L.l....', '......l..L....L.l....', '.......l.L....L..l...', '........lL....L..l...', '.........L....L..l...'],
    'eat': ['..HHNN.lLbbbbb.LlR...', '.HEHN..l.L....L.l....', '.HHH...l.L....L.l....', 'hHH....l.L....L..l...', 'hh.....l.L....L..l...', '.......l.L....L..l...'],
}
CALF = {
    'up': ['..e.e.........',
           '..eHe.........',
           '.HEHN.........',
           'hHHNN.........',
           '...NN.........',
           '...NNTTTTT....',
           '....NBBBBBR...',
           '....NBBBBBR...',
           '.....bbbbBR...'],
    'graze': ['..............', '..............', '..............', '..............', '..............',
              '.....TTTTT....',
              '...NNBBBBBR...',
              '..NNNBBBBBR...',
              '.eNN.bbbbBR...'],
}
CLEGS = {'stand': ['.....lL..Ll...', '.....l.L.L.l..', '.....l.L.L.l..', '.....l.L.L.l..'],
         'wide': ['.....lL..Ll...', '....l..L.L.l..', '....l..L.L..l.', '...l...LL...l.'],
         'pass': ['.....lL..Ll...', '.....lL..Ll...', '......lL..lL..', '......l.L.l...'],
         'eat': ['HHN..lL..Ll...', 'HEH..l.L.L.l..', 'hH...l.L.L.l..', '.h...l.L.L.l..']}
# the same animals a little further off, for the face
BULL_S = {
    'up': ['......p..p.....',
           '......a..a.....',
           '...p..a.aa.....',
           '...a..aaa......',
           '....a.aa.......',
           '.p..aaa........',
           '..aaa.e........',
           '.HHHe..........',
           'HEHNN..........',
           'hHNNN..........',
           '..NNNTTTTTT....',
           '..MNNBBBBBTR...',
           '...MNBBBBBBRR..',
           '...MNbbbbbBR...'],
    'mid': ['...............', '...............', '...............',
            '.......p..p....',
            '.......a..a....',
            '....p..a.aa....',
            '....a..aaa.....',
            '.....a.aa......',
            '..aa.aa........',
            '..eaaa.........',
            'HHHeNTTTTTT....',
            'HEHNNBBBBBTR...',
            'hhMNNBBBBBBRR..',
            '...MNbbbbbBR...'],
    'graze': ['...............', '...............', '...............', '...............', '...............', '...............',
              '....p..........',
              '....a.p........',
              '.p..a.a........',
              '.a..aa.........',
              '..a.a.TTTTT....',
              '..aaNNBBBBTR...',
              '.aaNNNBBBBBRR..',
              '..eNNNbbbbBR...',
              '.HHNlLbbb.Ll...',
              'HEHNl.L..L.l...',
              'HH..l.L..L.l...',
              'h...l.L..L.l...'],
}
_S = ['....lLbbb.Ll...'] + ['....l.L..L.l...'] * 3
BULL_S['turn'] = BULL_S['up'][:7] + ['..HHe..........', '.hHNN..........', '.hNNN..........'] + BULL_S['up'][10:]
for _k in ('up', 'mid', 'turn'):
    BULL_S[_k] = BULL_S[_k] + _S
COW_S = {
    'up': ['...ee........',
           '.HHHe........',
           'HEHN.........',
           'hHNN.........',
           '..NN.........',
           '..NNN........',
           '..NNNTTTTT...',
           '...NBBBBBTR..',
           '...NBBBBBBRR.',
           '....bbbbbBR..'],
    'low': ['.............', '.............', '.............', '.............',
            '...ee........',
            '.HHHe........',
            'HEHNNTTTTT...',
            'hHNNBBBBBTR..',
            '..NNBBBBBBRR.',
            '....bbbbbBR..'],
    'graze': ['.............', '.............', '.............', '.............', '.............', '.............',
              '.....TTTTT...',
              '...NNBBBBTR..',
              '..NNNBBBBBRR.',
              '.eNNbbbbbBR..'],
}
LEGS_S = {
    'stand': ['....lLbb.Ll..', '....l.L.L.l..', '....l.L.L.l..', '....l.L.L.l..'],
    'raise': ['..ll.Lbb.Ll..', '..l...L.L.l..', '...l..L.L.l..', '......L.L.l..'],
    'strike': ['...llLbb.Ll..', '..l...L.L.l..', '..l...L.L.l..', '.ll...L.L.l..'],
    'draw': ['....lLbb.Ll..', '...l..L.L.l..', '....l.L.L.l..', '......L.L.l..'],
    'eat': ['HHN.lLbb.Ll..', 'HEH.l.L.L.l..', 'hH..l.L.L.l..', 'h...l.L.L.l..'],
}
CALF_S = {
    'up': ['..ee.....',
           '.HEN.....',
           'hHHN.....',
           '..NTTTT..',
           '..NBBBBR.',
           '...bbbBR.'],
    'graze': ['.........', '.........', '.........',
              '...TTTT..',
              '.NNBBBBR.',
              'eN.bbbBR.'],
}
CLEGS_S = {'stand': ['...l.L.l.', '...l.L.l.', '...l.L.l.'], 'wide': ['...l.L.l.', '..l..L.l.', '..l.L...l'], 'pass': ['...lL.Ll.', '....l.L..', '....l.L..'], 'eat': ['HN.l.L.l.', 'EH.l.L.l.', 'h..l.L.l.']}
FARCOW = {'tiny': ['..BBBR', '.NBBBR', 'H.l.l.'], 'graze': ['...BBBBR.', '..NBBBBR.', '.NN.bbb..', 'HN.l.L.l.', 'h..l.L.l.'], 'up': ['HH.......', '.NN......', '..NBBBBR.', '..NBBBBR.', '....bbb..', '...l.L.l.', '...l.L.l.']}
HIDE = dict(p=('nv_bighorn', 7.0), a=('nv_bighorn', 5.6), H=('nv_elk', 3.0), E=('nv_hair', 0.0), h=('nv_elk', 0.8), e=('nv_elk', 3.8), N=('nv_elk', 1.9), M=('nv_elk', 1.1), T=('nv_elk', 6.6), B=('nv_elk', 5.6), b=('nv_elk', 4.0),
            R=('nv_elk', 9.0), l=('nv_elk', 1.8), L=('nv_elk', 1.0))
CALFHIDE = dict(HIDE, N=('nv_elk', 2.8), H=('nv_elk', 3.8), B=('nv_elk', 5.2), T=('nv_elk', 6.2))

# where they stand: column of the drawing's left edge, row of the feet; pit: the middle of the place the cow has cleared
HERD = {True: dict(bull=(42, 58), cow=(-1, 61), calf=(23, 60), far=((32, 41, 0),), pit=(20, 60.6)),
        False: dict(bull=(51, 62), cow=(1, 63), calf=(18, 62), far=(), pit=(15.5, 62.5))}
# pose by pose, the still picture first (it is frame 0): the bull's head; the cow's head and legs; the calf's steps back from the pit, head and legs; how wide the pit lies open
BULL_AT = {30: 'mid', 31: 'up', **{p: 'up' for p in range(0, 11)}, **{p: 'turn' for p in range(5, 9)}, 11: 'mid'}
COW_AT = {**{p: ('low', 'stand') for p in range(32)}, 9: ('low', 'stand'), 10: ('graze', 'eat'), 11: ('graze', 'eat'), 12: ('low', 'stand'), 13: ('low', 'raise'), 14: ('low', 'strike'), 15: ('low', 'draw'),
          16: ('low', 'raise'), 17: ('low', 'strike'), 18: ('low', 'draw'), **{p: ('up', 'stand') for p in range(20, 28)}}
CALF_AT = {8: (0, 'up', 'stand'), 9: (1, 'up', 'wide'), 10: (2, 'up', 'pass'), **{p: (3, 'up', 'stand') for p in range(11, 18)}, 18: (2, 'up', 'wide'), 19: (1, 'up', 'pass'), 20: (0, 'up', 'stand')}
PIT = {9: 0.85, 10: 0.7, 11: 0.55, 12: 0.5, 13: 0.5, 14: 0.7, 15: 0.75, 16: 0.75}
SPRAY = {14: [(-3, -1, 7), (-5, -2, 6), (-4, -3, 8), (-1, -2, 7)], 15: [(-6, -1, 7), (-8, -2, 6), (-7, 0, 6)], 17: [(-3, -1, 8), (-5, -3, 7), (-6, -1, 6), (0, -2, 6)], 18: [(-7, -1, 7), (-9, -1, 6), (-6, 0, 6)]}
BREATH = {31: [(0, 0, 1.0)], 0: [(-1.6, -0.4, 1.7)], 1: [(-3.2, -1.2, 2.1)], 2: [(-4.6, -2.0, 1.7)], 9: [(0, 0, 1.0)], 10: [(-1.6, -0.4, 1.6)], 11: [(-3.0, -1.2, 1.7)]}


def pit(A, B, art, p):
    """The place she has pawed clear: sage litter and yellow grass in a shallow hole with a crumbled rim. Loose snow slides in when the calf steps back."""
    x, y = HERD[art]['pit']
    size = PIT.get(p, 1.0) * (1.0 if art else 0.85)
    d = np.hypot((XX - x) / (4.6 * size), (YY - y) / (1.9 * size)) + 0.5 * (vn(XX / 1.6, YY / 1.3, 1.0, 12) - 0.5)
    litter = vn(XX / 1.3, YY / 0.9, 1.0, 3)
    for T, up in ((A, 0.0), (B, 1.4)):
        T.put((d < 1.0) & (litter > 0.30), 'nv_sage', whole(2.4 + 2.2 * litter + up, 2))
        T.put((d < 1.0) & (litter > 0.70), 'nv_drygrass', whole(2.0 + 2.6 * litter + up, 2))
        for dx, dy, st in SPRAY.get(p, ()):
            T.dot(x + dx, y + dy, 'nv_snow', st)


def breath(im, art, p):
    """The bull's breath in the cold: a thin puff that leaves his nose, drifts forward and up, tears into wisps and is gone."""
    x, foot = HERD[art]['bull']
    x, y, size = (x - 1.5, foot - 13.5, 1.0) if art else (x - 1.5, foot - 8.5, 0.75)
    for dx, dy, r_ in BREATH.get(p, ()):
        u, v = XX - x - dx * size, YY - y - dy * size
        d = np.hypot((u + 0.5 * v) / (1.9 * r_ * size), (v - 0.25 * u) / (0.75 * r_ * size)) + 0.9 * (vn(u / 1.5 + 9, v / 0.9 + 9, 1.0, 5) - 0.5)
        a = (np.clip(1.3 - d, 0, 0.8) * {31: 0.9, 0: 0.9, 1: 0.7, 2: 0.4, 9: 0.6, 10: 0.7, 11: 0.4}[p])[..., None]
        im[:] = im * (1 - a) + np.array([246.0, 244, 238]) * a


def bright(P, p):
    """How much sun there is at each distance (on the scale of `near`) at pose p: a soft-edged patch that comes over the valley towards us."""
    c = 1.32 + 0.15 * (p if p < 16 else p - 32)
    return lambda q: whole(ease((0.86 - np.abs(q - c)) / 0.40), 8)


_STILL = {}


def still(art):
    """The empty valley twice over, under the cloud and in the sun, and how near each pixel is."""
    if art not in _STILL:
        P, where = PLAN[art], np.full((N, N), -9.0)
        A = Tones()
        sky(A, P, art)
        far(A, P, art)
        B = A.copy()
        ground(A, B, P, art, where)
        paint_ovens(A, B, P, where)
        _STILL[art] = A, B, where
    return _STILL[art]


def animal(A, B, where, P, rows, x, foot, hide, flip=False, lift=0.0):
    on = A.sprite(rows, x, foot, hide, flip)
    B.sprite(rows, x, foot, {c: (n, s + 1.0 if s > 3 else s + 0.4) for c, (n, s) in hide.items()}, flip)
    where[on] = near(P['focus'] * P['eye'] / (foot + 0.5 - P['level']))
    return on


def shade(A, B, x, foot, wide):
    """An animal's shadow on the snow: faint under the cloud, blue and long to the right in the sun."""
    A.lift((np.hypot((XX - x) / (wide * 0.5), (YY - foot - 0.3) / 1.1) < 1), -0.7)
    on = (np.hypot((XX - x - wide * 0.45) / (wide * 0.8), (YY - foot - 0.1) / 1.4) < 1) & (B.step > 2.2)
    B.lift(on, np.maximum(-3.4, 2.2 - B.step))


def scene(p, art):
    P, H = PLAN[art], HERD[art]
    bull, cow, legs_, calf, clegs = (BULL, COW, LEGS, CALF, CLEGS) if art else (BULL_S, COW_S, LEGS_S, CALF_S, CLEGS_S)
    size = 1.0 if art else 0.68
    A, B, where = still(art)
    A, B, where = A.copy(), B.copy(), where.copy()
    pit(A, B, art, p)
    for (x, foot, f) in H['far']:
        shade(A, B, x + 5, foot, 6)
        animal(A, B, where, P, FARCOW['graze'] if art else FARCOW['tiny'], x, foot, HIDE)
    x, foot = H['bull']
    shade(A, B, x + 12 * size, foot, 13 * size)
    animal(A, B, where, P, bull[BULL_AT.get(p, 'graze')], x, foot, HIDE)
    x, foot = H['calf']
    away, pose, legs = CALF_AT.get(p, (0, 'graze', 'eat'))
    shade(A, B, x + away + 7 * size, foot, 8 * size)
    animal(A, B, where, P, calf[pose] + clegs[legs], x + away, foot, CALFHIDE)
    x, foot = H['cow']
    shade(A, B, x + 9 * size, foot, 12 * size)
    pose, legs = COW_AT.get(p, ('graze', 'eat'))
    animal(A, B, where, P, cow[pose] + legs_[legs], x, foot, HIDE, True)
    a, b = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    A.lay(a)
    B.lay(b)
    s = bright(P, p)(where)[..., None]
    im = a * (1 - s) + b * s
    breath(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_storm', i / 10))) for t in TEXT_LIGHT for i in range(0, 28)) >= 4.55
    skies = {'storm': [(y, pk.shade('nv_storm', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
