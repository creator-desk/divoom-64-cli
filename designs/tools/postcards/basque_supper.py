"""basque-supper: a steaming bowl of beans goes round a long table from hand to hand, warm lamplight inside and blue snow outside; Nevada, on a 64x64 LED panel.

The picture. We stand at the near end of a long table in an old panelled dining room. A cloth with a brick-red border runs away from us, with a glazed tureen of soup, a platter of lamb, a loaf and small glasses of water on it.
Strangers sit along both sides: a woman with her hair in a puff, an old man, a child (in the art), a bearded man and a woman with long copper hair, in plain jumpers. Our end and the far end are empty, so nobody sits in the
middle. Behind them stand the carved bar, plain copper lamps and a window with one middle bar on a snowy roof at dusk. The blue bowl is the one strong cool shape on the table, so the eye follows it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat; 32 poses). The bowl goes up the left side, across the far end above the tureen, and down the right side. Each person takes it from the last one's hands,
lifts a spoonful out, puts it on their plate and passes it on; whoever gives turns to the taker, and somebody laughs. Meanwhile the bartender fills a tall stemmed glass from a small jug, sets it down and takes up the next.

How the loop closes. The bowl goes all the way round and comes home. What lies on each plate is eaten up, spoon by spoon, before the bowl is back. In the art two alike glasses go round as well: the guest at the bar drinks one while
the other is filled, then pushes the empty one back. On the face the full glass goes down behind the counter and an empty one comes up. Flakes fall the height of the window a whole number of times and steam climbs by whole periods.

The face. The clock and date stand on plain dark panelling with the light text pair, and nothing between columns 10 and 54 above row 28 changes. The table is drawn lower and shorter, with four people instead of five; the window
and the first lamp are in the left column, the bartender and the second lamp in the right one.

Facts, from written sources. Elko's old Basque hotels were winter homes for sheepherders; their dining rooms still seat strangers together at long tables and send round soup, beans, bread and lamb in shared bowls, with a bar in front
where a tall stemmed glass of picon punch, brown and orange with a twist of lemon, is the usual drink. The room here is invented and stands for none of them.

Scale. The nearest heads are 12 rows for about 0.27 m with the hair, 44 px a metre; the next pair 9 rows, the child 8, so the far end is drawn somewhat larger than true. The cloth is 48 px wide at our feet and 23 at the far end, about a
metre. The near bowl is 13 px, 0.3 m; the tall glass is 7 rows beside a bartender's head of 7, about a third over its true 0.18 m, because a stem, a bowl and three levels of drink need the rows.

Added here: the ramps nv_lampcloth (white cloth in lamplight), nv_roomgreen (a dim painted back wall) and nv_steam; `elbow`, `limb`, `reach` and `shown` (arms of one length in every pose, hands that close on a point), `portion`, `bowl`, `steam`, `glass`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'basque-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Basque Supper", "category": "creative",
        "description": "Snow falls outside an old hotel dining room in Elko, Nevada. At one long table a steaming bowl of beans goes round from hand to hand, past soup, lamb and bread, while the bartender fills a tall glass. "
                       "#nevada #supper #pixelart"}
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
    # ---- added for this room
    # white cloth in lamplight: plum shade (0-2), warm dove (4), candle cream (8-10)
    'nv_lampcloth': pk.make_ramp(['#2A1E3C', '#5A4254', '#96745E', '#C8A278', '#EACFA2', '#FFF4D8']),
    # a painted wall in lamplight: deep sage teal, warm where the lamp reaches
    'nv_roomgreen': pk.make_ramp(['#141C30', '#1E3440', '#345250', '#5A7662', '#94A07C', '#D6D2A4']),
    # steam under a lamp
    'nv_steam': pk.make_ramp(['#5A4C60', '#7E7078', '#A69690', '#CCBCA8', '#EADCC2', '#FFF8E4']),
})
FINE = ('nv_timber', 'nv_lampcloth', 'nv_roomgreen', 'nv_steam', 'nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade')   # quarter steps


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


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the plan of each version

# table: the cloth's corners (far left, far right, near right, near left); wall: the row where the floor begins; lamps: (column, row of its rim, half width)
PLAN = {
    True: dict(table=[(21, 33), (44, 33), (56, 65), (8, 65)], floor=27, lamps=[(26, 7, 5), (58, 3, 3)], window=(3, 3), bar=(33, 63, 18), panel=0),
    False: dict(table=[(21, 38), (43, 38), (56, 65), (8, 65)], floor=34, lamps=[(4, 7, 4), (59, 4, 3)], window=(0, 13), bar=(24, 63, 27), panel=0),
}


def lampglow(art, reach=16.0):
    """How much lamplight falls on each pixel of the walls, 0 to about 1."""
    g = np.zeros((N, N))
    for x, y, half in PLAN[art]['lamps']:
        g += (half / 5.0) * np.exp(-((XX - x) / reach) ** 2 - ((YY - y - 5) / (reach * 0.75)) ** 2)
    return np.clip(g, 0, 1.2)


def room(T, art):
    """The panelled wall, the floor and the lamps' pools of light on them."""
    P = PLAN[art]
    f = P['floor']
    glow = lampglow(art)
    if not art:
        glow = glow * np.clip(np.abs(XX - 31) / 24.0, 0, 1) ** 2
    T.put(YY < f, 'nv_timber', whole((1.2 if art else 1.6) + 1.1 * glow, 4))
    for x in range(1 if art else 2, N, 9):                        # upright boards of the panelling, a groove with a lit edge
        T.lift(box(x, 0, x, f - 1), -0.7)
        T.lift(box(x + 1, 0, x + 1, f - 1), 0.4)
    T.put(box(0, f - 1, 63, f - 1), 'nv_timber', 1.0)
    # the floor, lit by the lamps, darker toward our feet
    T.put(YY >= f, 'nv_timber', whole(2.7 - 0.02 * (YY - f), 4))
    T.lift(box(0, f, 63, f), -0.8)


def window(T, art, p):
    """A tall window with one middle bar: blue dusk, a snowy roof across the street, a pickup under snow, and slow snow."""
    x0, y0 = PLAN[art]['window']
    if art:
        w, h, mid = 15, 16, 7
    else:
        w, h, mid = 9, 14, 3
    Y = YY - y0
    T.put(box(x0, y0, x0 + w - 1, y0 + h - 1), 'nv_timber', 4.6)
    T.put(box(x0, y0, x0 + w - 1, y0), 'nv_timber', 5.6)
    ix0, ix1 = (x0 + 1, x0 + w - 2) if art else (0, x0 + w - 2)
    iy0, iy1 = y0 + 1, y0 + h - 2
    pane = box(ix0, iy0, ix1, iy1)
    T.put(pane, 'nv_noon', whole(1.1 + 2.2 * (Y / h), 4))
    # the house across: a snowy roof, one lit window, the snowy street
    gx = x0 + (9 if art else 5)
    roof = pane & (YY >= iy1 - 9 + 0.6 * np.abs(XX - gx)) & (YY < iy1 - 4) & (np.abs(XX - gx) < 7)
    T.put(roof, 'nv_snowshade', 5.2)
    T.lift(roof & ~shifted(roof, 0, 1), 1.0)
    T.put(pane & (YY >= iy1 - 4) & (YY <= iy1 - 2) & (np.abs(XX - gx) < 5), 'nv_canyon', 1.8)
    T.put(pane & box(gx + 2, iy1 - 4, gx + 3, iy1 - 3), 'nv_lamp', 6.2)
    T.put(pane & (YY >= iy1 - 1), 'nv_snowshade', whole(4.8 - 0.5 * (YY - iy1 + 1), 4))
    # flakes: each falls the height of the glass a whole number of times a loop
    H = iy1 - iy0 + 1
    for i in range(9 if art else 5):
        x = ix0 + (i * 5 + 1) % (ix1 - ix0 + 1)
        y = (H * float(_hash(i, 3, 12)) + H * p / BEATS * (1 + (i % 3 == 0))) % H
        T.dot(x, iy0 + int(y), 'nv_snow', 7.4 if i % 3 == 0 else 5.6)
    T.put(box(x0 + mid, y0 + 1, x0 + mid, y0 + h - 2), 'nv_timber', 3.8)
    T.put(box(x0 - 1, y0 + h - 1, x0 + w, y0 + h - 1), 'nv_timber', 5.4)


def lamps(T, art):
    """Plain copper shades on cords, lit underneath."""
    for x, y, half in PLAN[art]['lamps']:
        T.put(box(x, 0, x, y - 3), 'nv_timber', 0.6)
        for r in range(4):
            w = [half, half - 0.5, half * 0.6, half * 0.3][r]
            T.put((np.abs(XX - x) <= w) & (YY == y - r), 'nv_copper', [6.6, 5.0, 4.4, 3.6][r])
        T.lift((XX < x - half * 0.3) & (YY > y - 4) & (YY <= y) & T.isa('nv_copper'), 0.8)
        T.put((np.abs(XX - x) <= half - 1) & (YY == y + 1), 'nv_lamp', 8.6)
        if half > 3:
            T.put((np.abs(XX - x) <= half - 3) & (YY == y + 2), 'nv_lamp', 9.4)


# the tall stemmed glass, empty to full, and the jug
def glass(T, x, foot, level):
    """A stemmed glass, foot on row `foot`, 3 wide and 7 high; level 0 to 3."""
    for i, y in enumerate(range(foot - 6, foot - 2)):
        full = level >= 4 - i or (level == 3 and i == 1)
        for dx in (0, 1, 2):
            if full:
                T.dot(x + dx, y, 'nv_copper', [6.2, 5.2, 4.2][dx])
            elif dx != 1:
                T.dot(x + dx, y, 'nv_glass', [7.4, 0, 6.0][dx])
            else:
                T.dot(x + dx, y, 'nv_glass', 3.4)
    if level == 3:
        T.dot(x + 2, foot - 6, 'nv_paint_yellow', 6.4)
    T.dot(x + 1, foot - 2, 'nv_glass', 6.4)
    T.dot(x + 1, foot - 1, 'nv_glass', 6.4)
    for dx in (0, 1, 2):
        T.dot(x + dx, foot, 'nv_glass', 7.0)


def backbar(T, art):
    x0, x1, c = PLAN[art]['bar']
    if art:
        # the carved back bar: a cornice with a row of scallops, turned posts, a dim mirror and one shelf of upturned glasses
        T.put(box(x0, 1, x1, c - 1), 'nv_timber', 2.2)
        T.put(box(x0 - 1, 1, x1, 1), 'nv_timber', 4.6)
        T.put(box(x0, 2, x1, 2), 'nv_timber', 3.4)
        for x in range(x0, x1, 4):
            T.put(box(x, 3, x + 2, 3), 'nv_timber', 3.8)
        T.put(box(x0 + 3, 5, x1, c - 1), 'nv_roomgreen', whole(2.0 + 1.4 * lampglow(art, 11.0), 2))
        T.put(box(x0 + 3, 10, x1, 10), 'nv_timber', 4.0)
        for i, x in enumerate(range(x0 + 5, x1, 3)):
            T.dot(x, 9, 'nv_glass', 5.4)
            T.dot(x, 8, 'nv_glass', 5.0 if i % 3 else 6.0)
        T.put(box(x0, 4, x0 + 1, c - 1), 'nv_timber', 4.2)
        T.put(box(x0 + 1, 4, x0 + 1, c - 1), 'nv_timber', 3.0)
    # the counter
    f = PLAN[art]['floor']
    T.put(box(x0 - 1, c, x1, c), 'nv_timber', 6.0)
    T.put(box(x0 - 1, c + 1, x1, c + 1), 'nv_timber', 2.6)
    T.put(box(x0, c + 2, x1, f - 1), 'nv_timber', 3.0)
    for x in range(x0 + 1, x1, 8):
        T.put(box(x, c + 3, x + 5, f - 2), 'nv_timber', 2.2)
        T.put(box(x, f - 2, x + 5, f - 2), 'nv_timber', 3.8)


BARMAN = {'down': ['.hhihh.', 'hhhhhhh', 'hllllsh', 'hlssssh', 'sesseSE', '.nsssS.', '..mmS..', '..SSS..'],
          'on': ['.hhihh.', 'hhhhhhh', 'hllllsh', 'hsessesh'[:7], 'EssnssE', '.lsssS.', '..mmS..', '..SSS..'],
          'side': ['.hhihh.', 'hhhhhhh', 'hhlllls', 'hhslesl', 'hEssssn', '.SssmM.', '..Sss..', '..SSS..']}
BARMAN_INK = dict(h=('nv_hair', 5.0), i=('nv_hair', 6.4), s=('nv_skin', 5.4), l=('nv_skin', 6.0), S=('nv_skin', 4.2), E=('nv_skin', 4.8), n=('nv_skin', 6.6), e=('nv_hair', 0.0), m=('nv_skin', 3.4), M=('nv_skin', 3.0))


def level_at(p):
    """How full the glass under the jug is."""
    return int(np.clip(1 + (p - 25) // 3, 0, 3)) if p >= 24 else 3


# one arm length for each person, shoulder to the middle of the hand, in every pose: half of it to the elbow and half beyond
ARM = dict(nl=21.0, nr=21.0, ml=15.0, mr=15.0, fl=12.0, barman=10.0, guest=9.0)


def elbow(who, a, c, to=(0, 1)):
    """The elbow between the shoulder a and the hand c, on the side that points more toward `to` (down unless told)."""
    a, c = np.array(a, float), np.array(c, float)
    d = c - a
    n = np.hypot(*d)
    assert n <= ARM[who], f'{who}: a hand {n:.1f} away'
    out = np.array((-d[1], d[0])) / n
    return (a + c) / 2 + np.sqrt(ARM[who] ** 2 - n ** 2) / 2 * out * (1 if out @ np.array(to) >= 0 else -1)


def limb(T, who, a, c, r, name, st, to=(0, 1), clip=True, stop=1.0):
    """A sleeve from the shoulder a by the elbow toward the hand's middle c, `stop` short of it, lit above and shaded below."""
    e = elbow(who, a, c, to)
    d = np.array(c, float) - e
    w = np.array(c, float) - d / np.hypot(*d) * stop
    on = thick(tuple(a), tuple(e), r * 1.15, r) | thick(tuple(e), tuple(w), r, r * 0.8)
    n = shifted(on, 1, 0).astype(int) + shifted(on, -1, 0) + shifted(on, 0, 1) + shifted(on, 0, -1)
    on = (on | (n >= 3)) & clip                           # no notch at the elbow
    T.put(on, name, st)
    T.lift(on & ~shifted(on, 0, 1), 0.9)
    T.lift(on & ~shifted(on, 0, -1), -1.1)
    own = T.isa(name)                                     # the crease of a folded arm holds cloth, not a speck of the room
    near = [shifted(own, *d) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    by = shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)
    T.put(~own & by & (sum(m.astype(int) for m in near) >= 3) & clip, name, st - 1.1)


def sleeve(T, a, c, to=(0, 1), flip=False, below=18):
    """The bartender's arm from the shoulder a, and a small hand with its middle at c; nothing below the counter's top."""
    limb(T, 'barman', a, c, 1.0, 'nv_cloth_plum', 3.8, to, YY < below)
    T.sprite(['ll.', 'lsS'], c[0] - 1, c[1], dict(l=('nv_skin', 6.2), s=('nv_skin', 5.4), S=('nv_skin', 4.6)), flip)


JUG = ['kk..', 'kKk.', 'KKkk', '.kk.']


def barman(T, art, p):
    """Fills the tall glass from a small jug, hands it over, takes up the empty one."""
    x0, x1, c = PLAN[art]['bar']
    x = 43 if art else 58
    pour = p >= 24 or p <= 5
    T.put(poly([(x, c - 7), (x + 7, c - 7), (x + 9, c - 4), (x + 9, c), (x - 2, c), (x - 2, c - 4)]), 'nv_cloth_plum', 1.9)
    T.lift(box(x + 5, 0, x + 9, c) & T.isa('nv_cloth_plum'), -1.0)
    T.put(box(x + 1, c - 5, x + 5, c - 1), 'nv_cloth_white', 2.4)
    T.lift(box(x + 5, c - 5, x + 5, c - 1), -1.0)
    look = 'down' if pour or p in (13, 14) else 'side' if art and 7 <= p <= 12 else 'on'
    T.sprite(BARMAN[look], x, c - 7, BARMAN_INK)
    g = 37 if art else 55                                 # the glass being filled
    jug = dict(k=('nv_steel', 5.4), K=('nv_steel', 7.6))
    if pour:
        top = c - 11 if art else c - 12
        T.sprite(JUG, g + 1, top + 3, jug)
        n = level_at(p)
        for y in range(top + 1, (c if art else c - 1) - (1 + n if n < 3 else 5)):
            T.dot(g, y, 'nv_copper', 6.4)
        if art:
            sleeve(T, (44.5, c - 5), (g + 4, top + 3), below=c)
        else:
            sleeve(T, (65.5, c - 5), (58, c - 8), below=c)
    if art:
        gl = {6: (37, c), 7: (38, c - 1), 8: (41, c - 2), 9: (46, c - 1), 10: (51, c)}
        if pour:
            glass(T, g, c, level_at(p))
        elif p in gl:
            gx, gy = gl[p]
            glass(T, gx, gy, 3)
            sleeve(T, (50, c - 5) if p in (8, 9) else (44.5, c - 5), (gx + (2 if p < 9 else 1), gy - 2), below=c)
        # the empty one comes back
        back = {5: 51, 6: 50, 7: 49, 8: 49, 9: 50, 10: 48, 11: 47, 12: 46, 13: 42, 14: 38}
        if 15 <= p <= 23:
            glass(T, 37, c, 0)
        elif 7 <= p <= 14 and p != 9:
            glass(T, back[p], c - (p in (12, 13)), 0)
            if p >= 11:
                sleeve(T, (50, c - 5) if p < 14 else (44.5, c - 5), (back[p] + 2, c - 2), below=c)
        if 15 <= p <= 23:
            sleeve(T, (44.5, c - 5), (41, c - 1), below=c)
    else:
        dy = {6: 0, 7: -1, 8: -2, 9: -1, 10: 2, 11: 5, 14: 5, 15: 2}.get(p, 0 if p < 6 or p >= 16 else 9)
        if dy < 8:
            on = T.copy()
            glass(T, g, c - 1 + dy, level_at(p) if pour else 3 if p < 12 else 0)
            hide = YY >= c
            T.step[hide], T.name[hide] = on.step[hide], on.name[hide]
        if 6 <= p < 24:
            sleeve(T, (65.5, c - 5), (g + 3, min(c - 1, c + dy - 2) if dy < 8 and p < 16 else c - 1), below=c)


GUEST = ['..hih.', '.hhhhh', 'hhihhh', 'hhhhhh', 'Hhhhih', '.HhhhH', '..SS..']
SIPS = (14, 15, 20, 21, 26, 27)


def guest(T, p):
    """Somebody at the bar, seen from behind, with the other tall glass; drinks it down in three sips and pushes the empty one back."""
    c = PLAN[True]['bar'][2]
    T.put(poly([(57, c - 2), (62, c - 2), (64, c), (64, c + 9), (56, c + 9), (55, c + 1)]), 'nv_cloth_green', 2.4)
    T.lift(box(55, c - 2, 57, c + 10) & T.isa('nv_cloth_green'), 0.9)
    T.sprite(GUEST, 57, c - 2, dict(h=('nv_hair', 6.4), i=('nv_hair', 7.4), H=('nv_hair', 5.2), S=('nv_skin', 6.6)))
    have = 11 <= p or p <= 6
    level = 3 if 11 <= p <= 15 else 2 if p <= 21 and p >= 11 else 1 if p <= 27 and p >= 11 else 0
    x, y = (54, c - 4) if p in SIPS else ({5: 52, 6: 50}.get(p, 53), c)
    if have:
        glass(T, x, y, level)
    hx, hy = x + 3, y - 1 if have else c - 1
    limb(T, 'guest', (58, c + 1), (hx, hy), 1.1, 'nv_cloth_green', 4.0)
    T.sprite(['lls', '.sS'], hx - 1, hy, dict(l=('nv_skin', 7.0), s=('nv_skin', 6.4), S=('nv_skin', 5.8)))


# ---- the table and the food

def table(T, art):
    P = PLAN[art]
    a, b, c, d = P['table']
    on = poly([a, b, c, d])
    pool = np.exp(-((XX - 32) / 20.0) ** 2 - ((YY - 50) / 18.0) ** 2)
    T.put(on, 'nv_lampcloth', whole((1.5 if art else 1.8) + 2.1 * pool, 4))
    # a woven stripe along each side
    left, right = curve([(a[1], a[0]), (d[1], d[0])], YY), curve([(b[1], b[0]), (c[1], c[0])], YY)
    share = (XX + 0.5 - left) / (right - left)
    near = (YY - a[1]) / 30.0
    for at in (0.055, 0.945):
        T.put(on & (np.abs(share - at) * (right - left) < 0.6 + 0.3 * near), 'nv_cloth_red', whole(2.6 + 1.0 * pool, 4))
    T.put(on & (YY == a[1]), 'nv_lampcloth', 4.8)
    edge = on & (~shifted(on, 1, 0) | ~shifted(on, -1, 0))
    T.lift(edge, -0.9)


def plate(T, x, y, w, food):
    """A plate seen aslant, its middle at (x, y), w wide; food 0 to 3."""
    if w < 6:                                             # the farthest one: two level rows, or it is a cross
        T.put(box(x - 2, y - 1, x + 2, y - 1), 'nv_paint_cream', 5.6)
        T.put(box(x - 2, y, x + 2, y), 'nv_paint_cream', 4.0)
        for i in range(food):
            T.dot(x - 1 + i, y - 1, 'nv_beans', 4.2 + 1.4 * (i == 1))
        return
    rx, ry = w / 2.0, w / 4.6
    d = np.hypot((XX - x) / rx, (YY - y) / ry)
    T.lift(np.hypot((XX - x - 0.5) / rx, (YY - y - 1) / ry) <= 1.05, -1.2)
    T.put(d <= 1, 'nv_paint_cream', 5.0)
    T.put((d <= 1) & (YY < y - ry + 1), 'nv_paint_cream', 6.0)
    T.put(d <= 0.66, 'nv_paint_cream', 4.2)
    if food:
        n = {1: 0.30, 2: 0.45, 3: 0.62}[food]
        on = np.hypot((XX - x + 0.4) / (rx * n + 0.3), (YY - y + 0.3) / (ry * n + 0.4)) <= 1
        T.put(on, 'nv_beans', whole(4.2 + 1.8 * (_hash(XX, YY, 5) > 0.72), 2))


CREAM = dict(w=('nv_sage', 7.0), W=('nv_sage', 5.0), v=('nv_sage', 3.8), V=('nv_sage', 2.6), s=('nv_soup', 6.0), S=('nv_soup', 4.8), g=('nv_paint_green', 6.0), c=('nv_paint_yellow', 5.0),
             k=('nv_steel', 5.4), K=('nv_steel', 7.4))
TUREEN = {True: ['.........K..',
                 '........k...',
                 '..wwwwkwww..',
                 '.wSscskgSSw.',
                 'vwwSSsSSwwWv',
                 'v.WWwwwWWv.v',
                 '.vWWWWWWvvv.',
                 '..vWWWWvvV..',
                 '...vvvvVV...'],
          False: ['.......K..',
                  '..wwwwkw..',
                  '.wSscsgSw.',
                  'vWwwwwwWvv',
                  '.vWWWWWvv.',
                  '..vWWWvV..',
                  '...vvVV...']}
LAMB = ['..b....b......',
        '...bllL.bllL..',
        '.blLLmDlLLmDb.',
        'wLLmDDLmmDlLmw',
        'WwmDgDDmDDgDwW',
        '.WWwwwwwwwwWW.']
LAMB_INK = dict(l=('nv_lamb', 7.0), L=('nv_lamb', 5.8), m=('nv_lamb', 4.6), D=('nv_lamb', 3.0), b=('nv_paint_cream', 7.4), g=('nv_paint_green', 5.0), w=('nv_paint_cream', 6.6), W=('nv_paint_cream', 4.6))
BREAD = ['....lllllll.....',
         '..lnnlllnnllLL..',
         '.llLnnLLLnnLLLa.',
         'alLLLnnLLLnnLLaA',
         'AaLLLLLLLLLLaaAA',
         '.AAaaaaaaaaaAAA.']
BREAD_INK = dict(l=('nv_bread', 5.4), n=('nv_bread', 7.6), L=('nv_bread', 4.6), a=('nv_bread', 3.8), A=('nv_bread', 2.8))


def tumbler(T, x, foot, tall=4):
    """A small glass of water."""
    for y in range(foot - tall + 1, foot + 1):
        T.dot(x, y, 'nv_glass', 7.6)
        T.dot(x + 1, y, 'nv_glass', 5.4 if y > foot - tall + 1 else 7.0)
        T.dot(x + 2, y, 'nv_glass', 6.4)


# where the things on the table stand: plates (seat: x, row, width), tumblers
PLACES = {
    True: dict(plates=dict(nl=(18, 59, 9), ml=(22.5, 42, 7), fl=(25, 36, 5), mr=(42, 42, 7), nr=(46, 59, 9)), tumblers=[(38, 37), (46, 51)], tureen=(27, 42), lamb=(26, 49), bread=(24, 63)),
    False: dict(plates=dict(nl=(18, 60, 9), ml=(24, 44, 7), mr=(40, 44, 7), nr=(46, 60, 9)), tumblers=[(46, 52)], tureen=(27, 45), lamb=(26, 50), bread=(24, 64)),
}


def food(T, art, p):
    L = PLACES[art]
    for k, (x, y, w) in L['plates'].items():
        plate(T, x, y, w, portion(art, k, p))
    x, y = L['tureen']
    T.sprite(TUREEN[art], x, y, CREAM)
    T.sprite(LAMB, L['lamb'][0], L['lamb'][1], LAMB_INK)
    T.sprite(BREAD, L['bread'][0], L['bread'][1], BREAD_INK)
    for x, y in L['tumblers']:
        tumbler(T, x, y)


BOWL = {3: ['....bqBbb....',
            '..bBbbBqbbBb.',
            'rRBbqbBbbqBRr',
            'urrRRRRRRRrrU',
            '.uvvvvuuuuuU.',
            '..uvvuuuuUU..',
            '...uuuUUU....'],
        2: ['...bqBb...',
            '.rBbbBqbr.',
            'rrRRRRRrrU',
            '.uvvuuuuU.',
            '..uvuuUU..',
            '...uUUU...'],
        1: ['..bqBb..',
            'rrRRRRrU',
            '.uvvuuU.',
            '..uuUU..']}
BOWL_INK = dict(b=('nv_beans', 4.6), B=('nv_beans', 3.4), q=('nv_beans', 6.8), r=('nv_paint_cream', 6.8), R=('nv_paint_cream', 5.4), u=('nv_paint_blue', 4.2), v=('nv_paint_blue', 5.8), U=('nv_paint_blue', 2.8))


# ---- the people. Heads face right; the ones at the right of the table are mirrored

HEADS = {
    # deep brown skin, black hair gathered in a round puff
    'nl': {'on': ['..hih.......',
                  '.hhhhi......',
                  '.hhhhhhhh...',
                  '..hhhihhhhh.',
                  '..hhhhhhlll.',
                  '.hhhhhhslll.',
                  '.hhhhsslesl.',
                  '.hhEsssslsln',
                  '..hSsssslls.',
                  '..ySssssmMl.',
                  '...Ssssslll.',
                  '....SSssl...',
                  '....SSS.....'],
           'glad': ['..hih.......',
                    '.hhhhi......',
                    '.hhhhhhhh...',
                    '..hhhihhhhh.',
                    '..hhhhhhlll.',
                    '.hhhhhhslll.',
                    '.hhhhsslesl.',
                    '.hhEssssslln',
                    '..hSsssclls.',
                    '..ySssstttl.',
                    '...SsssMMl..',
                    '....SSsslL..',
                    '....SSS.....'],
           'down': ['............',
                    '..hihh......',
                    '.hhhhihhh...',
                    '.hhhhhhhhhh.',
                    '..hhhihhhhhl',
                    '..hhhhhhhlll',
                    '.hhhhhhssll.',
                    '.hhhhsssels.',
                    '.hhEssssslln',
                    '..hSssssslL.',
                    '..ySssssmM..',
                    '....SSsll...',
                    '....SSS.....'],
           'away': ['...hih......',
                    '..hhhhi.....',
                    '..hhhhhhh...',
                    '..hhhhihhh..',
                    '.hhhihhhhhl.',
                    '.hhhhhhhhhl.',
                    '.hhhhhhhhsl.',
                    '.hhhhhEhhsl.',
                    '..hhhhSsssln',
                    '..hhhySsssl.',
                    '...hhSsssl..',
                    '....SSSs....',
                    '....SSS.....']},
    # fair skin, short silver hair, an old man with thick brows
    'ml': {'on': ['..hhhhi...',
                  '.hhhihhh..',
                  '.Hhhhllll.',
                  '.HHhslblb.',
                  '.HHEssels.',
                  '..Hsssslln',
                  '..Sssssmm.',
                  '...Sssll..',
                  '...SSS....'],
           'glad': ['..hhhhi...',
                    '.hhhihhh..',
                    '.Hhhhllll.',
                    '.HHhslblb.',
                    '.HHEssels.',
                    '..Hsscclln',
                    '..SsscMM..',
                    '...Sssll..',
                    '...SSS....'],
           'front': ['..hhhih...',
                     '.hhhhhhh..',
                     '.Hllllllh.',
                     '.Hbblblbh.',
                     '.Eselssel.',
                     '.Sssslnss.',
                     '..Ssmmll..',
                     '...Sssl...',
                     '...SSS....'],
           'away': ['..hhhih...',
                    '.hhhihhh..',
                    '.hhhhhhhl.',
                    '.Hhhhhhsl.',
                    '.HHhEhhsb.',
                    '..HHSsssln',
                    '...HSsssl.',
                    '....SSsl..',
                    '...SSS....']},
    # tan skin, a child with brown hair in a fringe
    'fl': {'on': ['...hhih..',
                  '.hhhhhhh.',
                  '.hhhihhh.',
                  '.hhhhsls.',
                  '.hhEsses.',
                  '..hssssln',
                  '..Sssmms.',
                  '...SSs...'],
           'glad': ['...hhih..',
                    '.hhhhhhh.',
                    '.hhhihhh.',
                    '.hhhhsls.',
                    '.hhEsses.',
                    '..hsccsln',
                    '..SsMMs..',
                    '...SSs...'],
           'front': ['..hhhih..',
                     '.hhhhhhh.',
                     '.hhihhih.',
                     '.hslsslh.',
                     '.EselseE.',
                     '..scnlc..',
                     '..SsmMs..',
                     '...SSs...']},
    # brown skin, short black hair, a trimmed beard; faces right here and is mirrored
    'mr': {'on': ['...hhhih..',
                  '..hhhhhhh.',
                  '.hhhhhsll.',
                  '.hhhhslll.',
                  '.hhEssesl.',
                  '..hbssslln',
                  '..hbbssmm.',
                  '...bbbbbb.',
                  '...SSSb...'],
           'glad': ['...hhhih..',
                    '..hhhhhhh.',
                    '.hhhhhsll.',
                    '.hhhhslll.',
                    '.hhEssesl.',
                    '..hbscclln',
                    '..hbbsMMl.',
                    '...bbbbb..',
                    '...SSSb...'],
           'front': ['...hhih...',
                     '..hhhhhhh.',
                     '..hllllhh.',
                     '.ElllllsE.',
                     '..lelsesE.',
                     '..Sslnls..',
                     '..SbmmbS..',
                     '...bbbS...',
                     '...SSS....']},
    # light tan skin, long dark brown hair
    'nr': {'on': ['....hhhih...',
                  '..hhhhhhhh..',
                  '.hhhihhhhhh.',
                  '.hhhhhhhlll.',
                  '.hhhhhhslll.',
                  '.hhhhsslesl.',
                  '.hhhEsssssln',
                  '.hihSsssssl.',
                  '.hhhSssssmM.',
                  '.hhhhSsssll.',
                  '.hhih.SSs...',
                  '.hhhh.SS....'],
           'glad': ['....hhhih...',
                    '..hhhhhhhh..',
                    '.hhhihhhhhh.',
                    '.hhhhhhhlll.',
                    '.hhhhhhslll.',
                    '.hhhhsslesl.',
                    '.hhhEssccsln',
                    '.hihSsssssl.',
                    '.hhhSssttMl.',
                    '.hhhhSsMMl..',
                    '.hhih.SSs...',
                    '.hhhh.SS....'],
           'down': ['............',
                    '....hhhih...',
                    '..hhhhhhhh..',
                    '.hhhihhhhhh.',
                    '.hhhhhhhhll.',
                    '.hhhhhhslll.',
                    '.hhhhhssels.',
                    '.hihEssssssn',
                    '.hhhSssssls.',
                    '.hhhhSssmM..',
                    '.hhih.SSs...',
                    '.hhhh.SS....'],
           'away': ['....hhhih...',
                    '..hhhhhhhh..',
                    '.hhhhihhhhh.',
                    '.hhhhhhhhhh.',
                    '.hhhhihhhhs.',
                    '.hhhhhhhhhs.',
                    '.hhihhhhhssn',
                    '.hhhhhhhsss.',
                    '.hhhhhhhSs..',
                    '..hhhihhS...',
                    '..hhhhhh....',
                    '...hhhh.....']},
}


def skin(s):
    return dict(s=('nv_skin', s), l=('nv_skin', s + 1.0), L=('nv_skin', s + 0.6), S=('nv_skin', s - 1.0), E=('nv_skin', s + 0.3), n=('nv_skin', s + 1.5), c=('nv_skin', s + 0.7), m=('nv_skin', s - 1.4), M=('nv_skin', s - 1.8),
                e=('nv_hair', 0.0), t=('nv_paint_cream', 6.4))


INK = {
    'nl': dict(skin(3.0), h=('nv_hair', 0.6), i=('nv_hair', 3.0), y=('nv_lamp', 7.0)),
    'ml': dict(skin(7.6), h=('nv_hair', 8.7), i=('nv_hair', 9.8), H=('nv_hair', 7.4), b=('nv_hair', 7.4)),
    'fl': dict(skin(6.4), h=('nv_hair', 4.6), i=('nv_hair', 6.0)),
    'mr': dict(skin(4.6), h=('nv_hair', 0.8), i=('nv_hair', 3.0), b=('nv_hair', 3.2)),
    'nr': dict(skin(7.0), h=('nv_copper', 3.0), i=('nv_copper', 4.4), m=('nv_skin', 5.4), M=('nv_beans', 4.6)),
}
BASE = dict(nl=3.0, ml=7.6, fl=6.4, mr=4.6, nr=7.0)
SHIRT = dict(nl=('nv_cloth_yellow', 2.8), ml=('nv_cloth_teal', 3.4), fl=('nv_cloth_red', 4.6), mr=('nv_cloth_white', 2.4), nr=('nv_cloth_plum', 3.4))
SIDE = dict(nl=1, ml=1, fl=1, mr=-1, nr=-1)
# seat: head's left column and the row of its neck; torso's outline; shoulders (near arm, far arm); half width of an arm
SEATS = {
    True: dict(fl=dict(head=(15, 30), body=[(17, 30), (23, 30), (25, 33), (25, 40), (14, 40), (14, 33)], arms=((17, 33), (23, 32)), r=1.0),
               ml=dict(head=(8, 37), body=[(10, 36), (16, 36), (19, 38.5), (20.5, 43), (20, 50), (6, 50), (6, 42), (7, 39)], arms=((10, 41), (18, 40)), r=1.3),
               mr=dict(head=(46, 36), body=[(48.5, 35), (54.5, 35), (57.5, 37), (59, 41), (59, 50), (45, 50), (44.5, 42), (46, 37.5)], arms=((56, 40), (47, 39)), r=1.4),
               nl=dict(head=(1, 50), body=[(1, 50), (9, 50), (14, 54), (16, 64), (-1, 64), (-1, 52)], arms=((5, 55), (12, 54)), r=1.9),
               nr=dict(head=(51, 50), body=[(55, 50), (63, 50), (65, 52), (65, 64), (48, 64), (50, 54)], arms=((59, 55), (52, 54)), r=1.9)),
    False: dict(ml=dict(head=(8, 38), body=[(10, 37), (16, 37), (19, 39.5), (20.5, 44), (20, 50), (6, 50), (6, 43), (7, 40)], arms=((10, 42), (18, 41)), r=1.3),
                mr=dict(head=(46, 37), body=[(48.5, 36), (54.5, 36), (57.5, 38), (59, 42), (59, 50), (45, 50), (44.5, 43), (46, 38.5)], arms=((56, 41), (47, 40)), r=1.4),
                nl=dict(head=(1, 51), body=[(1, 51), (9, 51), (14, 55), (16, 64), (-1, 64), (-1, 53)], arms=((5, 56), (12, 55)), r=1.9),
                nr=dict(head=(51, 51), body=[(55, 51), (63, 51), (65, 53), (65, 64), (48, 64), (50, 55)], arms=((59, 56), (52, 55)), r=1.9)),
}


def torso(T, art, who):
    S = SEATS[art][who]
    name, st = SHIRT[who]
    on = poly(S['body'])
    T.put(on, name, st)
    k = SIDE[who]
    T.lift(on & ~shifted(on, 0, 1), 0.9)
    T.lift(on & (shifted(on, k, 0) == 0), -1.0)
    T.lift(on & (shifted(on, 2 * k, 0) == 0), -0.6)


HANDS = {3: {'grip': ['.ll.', 'llsl', 'lssl', '.Sss', '..SS'], 'rest': ['.lll', 'llss', '.SsS'], 'hold': ['.ll.', 'llsl', 'lssS', '.SS.'], 'cup': ['lllss.', '.SssSS']},
         2: {'grip': ['.l.', 'lsl', 'sss', '.SS'], 'rest': ['ll.', 'sss'], 'hold': ['.ll', 'lls', '.sS']},
         1: {'grip': ['l.', 'sl', 'SS'], 'rest': ['ls', '.S'], 'hold': ['l.', 'ls', '.S']}}


# ---- the story

SPOON = ('nv_steel', 5.2)
# the bowl, pose by pose: (middle column, row of its foot, size, what happens)
#   'xy' both x and y hold it; 'x' x carries it; 'x.' it stands on the cloth and x's hand is on it; 'x^' x lifts beans out; 'x>' x puts them on the plate
WAY = {True: {31: (32, 56, 3, 'nr nl'), 0: (32, 56, 3, 'nr nl'), 1: (32, 56, 3, 'nr nl'), 2: (28, 56, 3, 'nl'), 3: (27, 57, 3, 'nl.'), 4: (27, 57, 3, 'nl^'), 5: (27, 57, 3, 'nl>'), 6: (24, 51, 2, 'nl'),
              7: (22, 48, 2, 'nl ml'), 8: (22, 48, 2, 'nl ml'), 9: (22, 49, 2, 'ml.'), 10: (22, 49, 2, 'ml^'), 11: (22, 49, 2, 'ml>'), 12: (24, 43, 2, 'ml'),
              13: (26, 39, 1, 'ml fl'), 14: (26, 39, 1, 'ml fl'), 15: (30, 36, 1, 'fl.'), 16: (30, 36, 1, 'fl^'), 17: (30, 36, 1, 'fl>'), 18: (31, 34, 1, 'fl'),
              19: (33, 33, 1, 'fl mr'), 20: (33, 33, 1, 'fl mr'), 21: (40, 38, 1, 'mr.'), 22: (40, 38, 1, 'mr^'), 23: (40, 38, 1, 'mr>'), 24: (41, 45, 2, 'mr'),
              25: (42, 48, 2, 'mr nr'), 26: (42, 48, 2, 'mr nr'), 27: (39, 54, 3, 'nr'), 28: (37, 57, 3, 'nr^'), 29: (37, 57, 3, 'nr>'), 30: (36, 56, 3, 'nr')},
       False: {31: (32, 57, 3, 'nr nl'), 0: (32, 57, 3, 'nr nl'), 1: (32, 57, 3, 'nr nl'), 2: (32, 57, 3, 'nr nl'), 3: (28, 57, 3, 'nl'), 4: (27, 58, 3, 'nl.'), 5: (27, 58, 3, 'nl^'), 6: (27, 58, 3, 'nl>'), 7: (24, 52, 2, 'nl'),
               8: (22, 49, 2, 'nl ml'), 9: (22, 49, 2, 'nl ml'), 10: (22, 50, 2, 'ml.'), 11: (22, 50, 2, 'ml^'), 12: (22, 50, 2, 'ml>'), 13: (24, 45, 2, 'ml'), 14: (26, 40, 1, 'ml'),
               15: (32, 38, 1, 'ml mr'), 16: (33, 38, 1, 'ml mr'), 17: (34, 38, 1, 'ml mr'), 18: (39, 40, 1, 'mr'), 19: (40, 41, 1, 'mr.'), 20: (40, 41, 1, 'mr^'), 21: (40, 41, 1, 'mr>'), 22: (41, 46, 2, 'mr'),
               23: (42, 49, 2, 'mr nr'), 24: (42, 49, 2, 'mr nr'), 25: (39, 55, 3, 'nr'), 26: (37, 58, 3, 'nr.'), 27: (37, 58, 3, 'nr^'), 28: (37, 58, 3, 'nr>'), 29: (37, 58, 3, 'nr.'), 30: (36, 57, 3, 'nr')}}
LOOK = {True: dict(nl={0: 'glad', 1: 'glad', 31: 'on', 3: 'down', 4: 'down', 5: 'down', 6: 'away', 7: 'away', 8: 'away', 9: 'away', 18: 'glad', 19: 'glad', 20: 'glad', 12: 'down', 13: 'down', 24: 'down', 25: 'down'},
                   ml={6: 'front', 7: 'front', 8: 'front', 12: 'away', 13: 'away', 14: 'away', 15: 'away', 20: 'glad', 21: 'glad', 22: 'glad', 0: 'glad', 1: 'glad', 31: 'glad'},
                   fl={12: 'front', 13: 'front', 14: 'front', 19: 'glad', 20: 'glad', 21: 'glad', 22: 'glad', 2: 'front', 3: 'front', 4: 'front'},
                   mr={24: 'front', 25: 'front', 26: 'front', 19: 'glad', 20: 'glad', 8: 'glad', 9: 'glad', 10: 'glad', 30: 'front', 31: 'front', 0: 'front'},
                   nr={0: 'glad', 31: 'glad', 1: 'glad', 2: 'glad', 24: 'away', 25: 'away', 26: 'away', 27: 'down', 28: 'down', 29: 'down', 9: 'down', 10: 'down', 16: 'glad', 17: 'glad'})}
LOOK[False] = dict(LOOK[True], nl=dict(LOOK[True]['nl']), nr=dict(LOOK[True]['nr']))


def portion(art, who, p):
    """How much lies on a plate: a spoonful when the bowl has been there, eaten up before it comes back."""
    served = next(k for k, v in WAY[art].items() if v[3] == who + '>')
    d = (p - served) % BEATS
    return 0 if d == 0 or d > 23 else 3 if d < 9 else 2 if d < 17 else 1


EATS = {True: dict(nl=(13, 20, 27), ml=(18, 25, 3), fl=(24, 30, 9), mr=(2, 9, 15), nr=(5, 12, 19)),
        False: dict(nl=(14, 21, 27), ml=(19, 26, 4), mr=(28, 4, 12), nr=(5, 12, 19))}
SPOTS = {True: dict(nl=(18, 55), ml=(20, 44), fl=(22, 36), mr=(44, 44), nr=(46, 55)),
         False: dict(nl=(18, 56), ml=(20, 45), mr=(43, 45), nr=(46, 56))}
SIZE = dict(nl=3, ml=2, fl=1, mr=2, nr=3)


def reach(T, art, who, x, y, kind='grip', which=0):
    """An arm of the person's one length whose finger tips touch the point (x, y). which: 0 the near arm, 1 the far one."""
    S, k = SEATS[art][who], SIDE[who]
    rows = HANDS[SIZE[who]][kind]
    w = len(rows[0])
    name, st = SHIRT[who]
    middle = (x - k * (w - 1) / 2, y)
    clip = ~T.isa('nv_cloth_teal') if who == 'fl' else True   # the child sits behind the old man
    limb(T, who, S['arms'][which], middle, S['r'], name, st + 0.4 - 0.8 * which, clip=clip, stop={3: 1.6, 2: 1.0, 1: 0.6}[SIZE[who]])
    T.sprite(rows, x - (w - 1) if k > 0 else x, y + len(rows) // 2, skin(BASE[who] + 0.2), k < 0)


def shown(T, art, who, p, act):
    """A diner's hands: on the bowl, on the spoon, or by the plate."""
    bx, by, size, what = WAY[art][p]
    half = {3: 6, 2: 5, 1: 4}[size]
    high = {3: 6, 2: 5, 1: 3}[size]
    k, n = SIDE[who], SIZE[who]
    if act is None and p in EATS[art][who]:               # a spoonful on its way to the mouth
        x, y = SEATS[art][who]['head']
        x, y = (x + {3: 14, 2: 11, 1: 9}[n], y - n + 2) if k > 0 else (x - {3: 3, 2: 2, 1: 1}[n], y - n + 2)
        reach(T, art, who, x, y, 'hold')
        for i in range(n):
            T.dot(x - k * i, y - n + 1 - (i > 1), *(('nv_steel', 6.8) if i < n - 1 else ('nv_beans', 4.4)))
        return
    if act is None:                                       # a hand by the plate
        reach(T, art, who, *SPOTS[art][who], 'rest')
        return
    if act == 'hold':
        pair = {w[:2] for w in what.split()}
        x, y = bx - k * (half - 1), by - 2
        if size == 3 and len(pair) == 1:                  # the big bowl alone: the far hand on the rim, the near one under it
            reach(T, art, who, x, y, 'grip', 1)
            reach(T, art, who, x + k * 2, by, 'cup')
        elif pair in ({'nl', 'ml'}, {'mr', 'nr'}) and n == 2:
            reach(T, art, who, bx - k, by - high - 1)     # from the far side, on the back rim
        elif pair == {'ml', 'fl'} and who == 'fl':
            reach(T, art, who, bx - 1, by - high - 1)
        else:
            a = SEATS[art][who]['arms'][0]                # the near arm, or the far one where only that one gets there
            far = n < 3 and np.hypot(x - k * (n / 2) - a[0], y - a[1]) > ARM[who] - 0.5
            reach(T, art, who, x, y, 'grip', int(far))
        return
    if act == '.':
        reach(T, art, who, bx - k * (half - 1), by - high)
        return
    px, py, w = PLACES[art]['plates'][who]
    if act == '^':
        hx, hy = bx - k * {3: 4, 2: 1, 1: 2}[size], by - high - {3: 3, 2: 4, 1: 2}[size]
    else:
        hx, hy = px + dict(nl=2, ml=-1, fl=1, mr=2, nr=-2)[who], py - 5
    for i in range(1, 3 + (n == 3)):
        T.dot(hx + k * i * 0.5, hy + i, *SPOON)
    ty = hy + 3 + (n == 3)
    for dx, st in ((0, 6.0), (k, 4.8)):
        T.dot(hx + k + dx, ty, 'nv_beans', st)
    reach(T, art, who, hx, hy, 'hold')


def people(T, art, p, who):
    S = SEATS[art][who]
    T.sprite(HEADS[who]['on' if p in EATS[art][who] else LOOK[art][who].get(p, 'on')], S['head'][0], S['head'][1], INK[who], SIDE[who] < 0)


def bowl(T, art, p):
    x, y, size, what = WAY[art][p]
    rows = BOWL[size]
    wide = len(rows[0])
    down = what[-1] in '.^>'
    f = 0 if down else {3: 3, 2: 2, 1: 1}[size]
    T.lift((np.hypot((XX - x) / (wide * 0.5), (YY - y - f) / 1.4) < 1) & T.isa('nv_lampcloth'), -1.1)
    T.sprite(rows, x - wide // 2, y, BOWL_INK)
    if what[-1] not in '^>':
        for i in range(3 if size == 3 else 2):
            T.dot(x + 2 + i * 0.6, y - len(rows) + 1 - i, *SPOON)


def steam(im, p, x, foot, high, half, seed_, much=0.6, top=0):
    """A soft curl of steam over (x, foot) that climbs and closes with the loop."""
    up = foot - YY
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX - x + 0.4 * up) / 2.4 + 20, 3, seed_)
    mid = x + 1.3 * np.sin(up / 2.6 + 2 * np.pi * p / BEATS + seed_)
    a = np.exp(-((XX - mid) / (half + 0.10 * np.clip(up, 0, 20))) ** 2) * (0.25 + 1.1 * n) * np.clip((up + 1) / 1.5, 0, 1) * np.clip((high - up) / (high * 0.6), 0, 1)
    a = np.round(np.clip(a * much, 0, 0.7) * 8) / 8
    a[(up < 0) | (YY < top)] = 0
    im += (colours('nv_steam', 6.0 + 0 * XX) - im) * a[..., None]


def scene(p, art):
    im = np.zeros((N, N, 3))
    T = Tones()
    seats = [w for w in ('fl', 'ml', 'mr', 'nl', 'nr') if w in SEATS[art]]
    room(T, art)
    window(T, art, p)
    backbar(T, art)
    barman(T, art, p)
    if art:
        guest(T, p)
    lamps(T, art)
    for who in seats:
        torso(T, art, who)
    table(T, art)
    food(T, art, p)
    bx, by, size, what = WAY[art][p]
    acts = {}
    for w in what.split():
        acts[w[:2]] = w[2:] or 'hold'
    behind_tureen = by <= (34 if art else 40)
    if behind_tureen:
        hidden = T.copy()
        bowl(T, art, p)
        for who in seats:
            if who in acts:
                people(T, art, p, who)
                shown(T, art, who, p, acts[who])
        pot = hidden.isa('nv_sage', 'nv_soup', 'nv_steel') & box(26, 33, 39, 47)
        T.step[pot], T.name[pot] = hidden.step[pot], np.array([T.index(n) for n in hidden.names])[hidden.name[pot]]
    for who in seats:
        if who not in acts or not behind_tureen:
            if who not in acts:
                shown(T, art, who, p, None)
    if not behind_tureen:
        bowl(T, art, p)
    for who in seats:
        if not (behind_tureen and who in acts):
            people(T, art, p, who)
            if who in acts:
                shown(T, art, who, p, acts[who])
    T.lay(im)
    tx, ty = PLACES[art]['tureen']
    steam(im, p, tx + 5, ty - 7, 12, 1.8, 3, 0.55, 0 if art else 28)
    steam(im, p, bx, by - {3: 7, 2: 6, 1: 4}[size], 9 if size > 1 else 6, 1.6, 8, 0.7, 0 if art else 28)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_timber', i / 10))) for t in TEXT_LIGHT for i in range(0, 36)) >= 4.55
    skies = {'wall': [(0, pk.shade('nv_timber', 2.5)), (28, pk.shade('nv_timber', 2.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
