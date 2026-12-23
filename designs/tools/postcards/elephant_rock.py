"""elephant-rock: a red sandstone arch with a trunk of stone resting on the ground, at sunrise in the Valley of Fire, and a roadrunner that stops to look up at it; Nevada, the last of the series, on a 64x64 LED panel.

The picture. We are down on the sand between two near rocks. On a worn hump of red sandstone stands the arch: a broad domed head, a back that runs off the panel, and a thick trunk that leans out, bends and rests its toe on the rock, with sky and a violet range in the gap. The sun is just up behind it at the left.
Whatever faces it has a crisp gold and coral edge, the near faces are still wine red, and the shadows of trunk and pillar come towards us over rippled sand. The likeness comes from the outline alone: no eye, no ear, no tusk, and the head is kept plain, with no spot or crack on it.
At the front, large, a roadrunner: brown and streaked, a pale breast, a shaggy dark crest, a long stout bill, blue and orange skin behind the eye, a tail as long as its body.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The roadrunner looks up at the rock, crest and tail raised. It cocks its head and waits. Nothing happens. It drops its tail, turns up the feathers of its back and lets the first sun fall on the dark skin beneath, shakes itself, flattens and runs.

How the loop closes. It runs off behind the near rock at the right. A moment later it is seen small in the distance: out from behind the pillar, through the gap, past the trunk's toe, down over the bare rock and behind the near rock at the left. From behind that same rock it dashes in again, large, stops dead, throws up its tail and its crest, and looks up.
Rock hides it both times, never the panel's edge, and it is never in two places at once. The sun and the shadows hold still.

The face. The same place, with the arch drawn again as a lower, broader one that stands below the date; the head is at row 26, the gap is 11 rows high and 12 wide. Clock and date have the plain cool blue top of the sky and the light text pair.

Facts, from written sources. Elephant Rock is a natural arch of Aztec sandstone, old dunes turned to stone, near the park's east entrance; nobody may climb on it. A greater roadrunner is about 0.55 m long, half of it tail; on cold mornings it turns its back to the sun and raises its feathers so that the dark skin takes the warmth.

Scale. The bird at the front is 32 px long when it runs, 58 px a metre. The arch is 40 rows high in the art and 22 on the face; at about 5 m that is 8 and 4.5 px a metre. The bird in the distance is 11 px long, about two and a half times true size in the art and four and a half on the face, so that it can be seen.

Added here: the ramps nv_sunrise (light text pair up to step 2.2), nv_firstlight, nv_wine, nv_dawnsand, nv_dawnrange and nv_runner; `inland`, `arch`, `hump`, `sand`, `stone`, `tuft`, `streak`, `bird`, `far_bird`. `tube` is the opener's.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'elephant-rock'
FRAMES, SPEED = 48, 200
META = {"title": "Elephant Rock", "category": "nature",
        "description": "The first sun catches Elephant Rock, a red sandstone arch in Nevada's Valley of Fire with a trunk of stone resting on the ground. A roadrunner stops dead, looks up at it, warms its back in the light and runs round for another look. "
                       "#nevada #roadrunner #pixelart"}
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
    # ---- added for this design: first light
    # a winter sunrise that carries the light text pair: still cool blue (0-3), lilac (4-5), rose (6-7), apricot and pale gold where the sun comes up (8-10)
    'nv_sunrise': pk.make_ramp(['#17386E', '#29568E', '#6678AC', '#C28AA8', '#F6AE8E', '#FFE6AE']),
    # what the first sun touches on red rock: wine (0-2), red (3-4), coral (5-7), gold (8-10)
    'nv_firstlight': pk.make_ramp(['#4A1C44', '#8A2E46', '#CC4E40', '#F07E50', '#FFB868', '#FFEAB0']),
    # red rock that the sun has not reached: indigo wine to dusty rose
    'nv_wine': pk.make_ramp(['#1E1238', '#3A1A44', '#5E264C', '#843A54', '#AC5C60', '#D88C7C']),
    # the desert floor before the sun is on it: plum to rose sand
    'nv_dawnsand': pk.make_ramp(['#281C46', '#46305A', '#6C4A68', '#966C74', '#C89480', '#F6CC9C']),
    'nv_dawnrange': pk.make_ramp(['#262456', '#3C3670', '#5A4C88', '#82689C', '#B08CAC', '#DEB6B4']),
    # a roadrunner in warm light: blue black (0-1), brown (3-5), buff (6-7), cream (8-10)
    'nv_runner': pk.make_ramp(['#141230', '#35243A', '#69463E', '#A67850', '#DDB684', '#FFF0CC']),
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
FINE = ('nv_noon', 'nv_day', 'nv_morning', 'nv_late', 'nv_dusk', 'nv_night', 'nv_dawn', 'nv_overcast', 'nv_turquoise', 'nv_lake', 'nv_river', 'nv_ice', 'nv_foam', 'nv_snow', 'nv_snowshade', 'nv_sunrise', 'nv_dawnrange')   # quarter steps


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

# sky: (row, step) stops; sun: the middle of its small disc; land: the row where the desert floor begins; skin: the outside of the rock, from the trunk's toe up over the head to the back;
# gap: the opening under the trunk; trunk: the line down its middle, from the head to the toe; hump: the bare rock it stands on; sage: (column, foot, wide, high, seed)
PLAN = {
    True: {'sky': [(0, 0.3), (10, 1.6), (20, 3.4), (30, 5.6), (38, 7.4), (45, 9.0)], 'sun': (11, 43), 'land': 46,
           'skin': [(22, 49), (22.6, 47), (25, 45), (26.6, 42), (26.8, 37), (26.2, 32.4), (27, 27.4), (29.2, 22.8), (32.4, 19), (35.4, 16.2), (37, 12.8), (39.6, 9.2), (43, 7), (47.4, 6.2), (51.4, 7.2), (54.4, 9.8), (56.4, 12),
                    (58.8, 11.2), (61.4, 9.4), (65, 8.4), (65, 52), (22, 52)],
           'gap': [(35.4, 49), (34.4, 45.6), (33.8, 41), (33.8, 36.4), (34.8, 32), (37, 28.6), (40, 27.2), (42.8, 28), (44.8, 30.8), (45.6, 35), (46.2, 40), (47.4, 44.6), (48.6, 49)],
           'hump': [(14, 52), (19, 50), (23, 47.6), (28, 46.8), (36, 47.4), (46, 47), (52, 46), (65, 45)],
           'trunk': [(42, 17), (35, 23), (30.6, 29.6), (30.2, 37), (30.4, 48)]},
    False: {'sky': [(0, 0.2), (12, 0.9), (25, 2.3), (33, 4.8), (40, 7.2), (46, 9.0)], 'sun': (11, 44), 'land': 47,
            'skin': [(23.4, 50), (24, 48.2), (26.4, 46.4), (27.8, 43.8), (27.8, 40), (28.8, 36.6), (31.6, 35), (35, 33.2), (37, 31), (38.8, 28), (42, 26), (46.4, 25.6), (50.4, 26.6), (53, 29.2), (55, 31.8),
                     (57.6, 31.2), (60.6, 29.4), (65, 28.4), (65, 53), (23.4, 53)],
            'gap': [(35.2, 50), (34.4, 47), (34.2, 43.6), (35, 40.6), (37.2, 38.6), (40.2, 38), (43, 39), (44.6, 41.6), (45.4, 45), (46.6, 50)],
            'hump': [(14, 53), (19, 51), (23, 49), (28, 48.2), (36, 48.6), (46, 48.4), (52, 47.6), (65, 47)],
            'trunk': [(42, 31), (35.4, 34.6), (31.4, 39), (31, 44), (31, 50)]},
}
FRONT = [(0, 52), (10, 52.6), (20, 53.6), (34, 54.4), (46, 54), (64, 53)]          # where the near sand begins
STONE = {'left': [(-1, 47.6), (2, 46.6), (4.4, 47.4), (6, 49.4), (6.8, 52.6), (8, 56), (8.6, 60), (9.8, 65), (-1, 65)],
         'right': [(47, 65), (47.6, 61), (49.4, 57.4), (50.2, 53.6), (52.6, 51), (55.6, 50.2), (58, 48.4), (61, 47.6), (65, 47.8), (65, 65)]}


def inland(on, dx, dy, far_):
    """How many pixels in from the edge of the mask `on` each pixel lies, looking along (dx, dy): 1 on the edge itself, `far_` at most."""
    out = np.full((N, N), float(far_))
    m = on.copy()
    pad = np.pad(on, 1, mode='edge')                                      # rock that runs off the panel has no edge there
    for k in range(1, far_):
        q = np.pad(on, k, mode='edge')
        sx, sy = int(round(dx * k)), int(round(dy * k))
        there = q[k + sy:k + sy + N, k + sx:k + sx + N]
        out = np.where(m & ~there & (out == far_), k, out)
    del pad
    return np.where(on, out, 0)


def sky(T, art):
    P = PLAN[art]
    sx, sy = P['sun']
    st = sky_steps(P['sky'], YY)
    glow = np.exp(-np.hypot((XX - sx) / 20.0, (YY - sy) / 9.0) ** 2)
    st = st + 1.3 * glow * (YY > (0 if art else 27)) - 0.9 * np.clip((XX - sx) / 50.0, 0, 1) * np.clip((YY - 28) / 12.0, 0, 1)
    T.put(YY >= 0, 'nv_sunrise', whole(st, 4))
    # a few thin level bars of cloud, lit from below
    for x0, x1, y, by in ((-1, 9, 34, 1.4), (3, 15, 35, 1.8), (17, 22, 31, 1.1), (47, 64, 36, 0)) if art else ((-1, 8, 35, 1.2), (3, 14, 36, 1.7), (17, 24, 33, 0.9)):
        T.lift(box(x0, y, x1, y), by)


def sun(T, art):
    x, y = PLAN[art]['sun']
    d = np.hypot(XX - x, YY - y)
    T.put(d < 2.6, 'nv_lamp', whole(9.6 - 0.3 * np.maximum(YY - y, 0), 2))


RANGES = [([(0, 3), (3, 4.4), (6, 2.6), (10, 1.6), (14, 1.2), (18, 2.2), (21, 4), (24, 3), (28, 4.6), (33, 3.4), (37, 5.2), (41, 3.8), (46, 5), (64, 5)], 'nv_dawnrange', 6.2, 5.2),
          ([(0, 1.6), (4, 2.4), (8, 1.0), (13, 0.6), (18, 0.8), (23, 1.6), (30, 2.6), (35, 1.4), (40, 2.4), (46, 1.6), (64, 1.6)], 'nv_dawnrange', 3.8, 2.8)]


def far(T, art):
    """Two violet ranges, the farther one paler, and the desert floor running up to them."""
    g = PLAN[art]['land']
    for pts, name, lit, dark in RANGES:
        h = curve(pts, XX + 0.5)
        slope = curve(pts, XX + 1.5 + 0.5 * (YY - g)) - curve(pts, XX - 0.5 + 0.5 * (YY - g))
        T.put((YY + 0.5 >= g - h) & (YY <= g), name, whole(np.where(slope > 0, lit, dark), 4))
    T.put(YY > g, 'nv_dawnsand', whole(5.4 - 0.25 * (YY - g) + 1.4 * (vn(XX / 6.0, YY / 1.1, 1.0, 50) - 0.5), 2))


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


def arch(T, art):
    """The rock: a trunk that grows out of a broad head and rests its toe on the ground. Near faces in wine shade, everything that faces the low sun at the left lit."""
    P = PLAN[art]
    on = poly(P['skin']) & ~poly(P['gap'])
    al, off, best = tube(P['trunk'], 6.5 if art else 5.0, 4.2 if art else 3.6)
    limb = on & (best < 1.5) & (al > (6 if art else 4)) & (XX < 37)
    # the beds of old dunes: slanting, of unlike width, bent a little; in the trunk they run on down with it
    v = YY + 0.42 * XX + 5.0 * (vn(XX, YY, 13.0, 71) - 0.5)
    v = np.where(limb, 0.8 * YY - 0.5 * XX + 4.0 * (vn(XX, YY, 8.0, 74) - 0.5) + 20, v)
    k = np.floor(v / 3.7 + 1.5 * vn(v / 6.0, 0 * v, 1.0, 72))
    beds_ = 1.5 * (_hash(k, 0 * k, 73) - 0.5)
    lumps = 1.8 * (vn(XX, YY, 7.0 if art else 5.5, 75) - 0.5) + 0.8 * (vn(XX, YY, 2.4, 76) - 0.5)
    low = np.clip((YY - (30 if art else 38)) / 18.0, 0, 1)                 # a little light comes back from the ground
    head = np.exp(-np.hypot((XX - P['trunk'][0][0]) / 9.0, (YY - P['trunk'][0][1]) / 7.0) ** 2)      # plain where an eye would be: this is rock
    T.put(on, 'nv_wine', whole(3.8 + 0.4 * head + (1 - 0.8 * head) * (beds_ + lumps) + 0.9 * low, 2))
    # the sun from the left and low: a crisp rim, then coral, then red, then the shade
    a = inland(on, -1, 0, 9)
    b = inland(on, -1, -1, 9)
    ragged = 1.6 * (vn(XX, YY, 3.2, 77) - 0.5) + 0.9 * beds_
    rim = np.minimum(a, b + 0.6)
    broad = 1.0 + 0.9 * (XX > 42) * np.clip((YY - (28 if art else 40)) / 5.0, 0, 1)      # the pillar's inner face looks straight at the sun
    lit = rim / broad - 0.45 * ragged
    T.put(tidy(on & (lit < 4.6)), 'nv_wine', whole(5.6 + 0.5 * beds_, 2))
    T.put(tidy(on & (lit < 3.4)), 'nv_firstlight', whole(3.4 + 0.8 * beds_, 2))
    T.put(tidy(on & (lit < 2.3)), 'nv_firstlight', whole(5.6 + 0.8 * beds_, 2))
    T.put(on & (rim <= 1), 'nv_firstlight', whole(7.4 + 1.2 * beds_ + 2.4 * (vn(XX, YY, 5.0, 79) - 0.5), 2))
    # the back edge of the trunk, away from the sun, and the roof of the gap: deepest shade
    c = inland(on, 1, 0, 4)
    T.lift(on & (c <= 2) & (XX < 42) & (rim > 3), -1.2)
    d = inland(on, 0, 1, 5)
    T.lift(on & (d <= 2) & (XX > 34) & (XX < 46) & (YY < (32 if art else 43)), -1.0)
    for x0, x1, y in LEDGES[art]:                                          # one or two beds stand proud: a lit edge with a dark line under it, slanting with the rest
        r = np.round(y - 0.42 * (XX - x0) + 1.2 * (vn(XX, 0 * YY, 4.0, int(y)) - 0.5))
        here = on & (XX >= x0) & (XX <= x1) & (rim > 4)
        T.lift(here & (YY == r), 1.0)
        T.lift(here & (YY == r + 1), -1.3)
    return on


LEDGES = {True: [(51, 63, 39.0), (55, 63, 26.0)], False: [(52, 63, 42.0), (56, 63, 35.6)]}


def hump(T, art):
    """The rough bare rock the arch stands on: two or three worn steps, each lit where it turns up to the light, wine below."""
    e = curve(PLAN[art]['hump'], XX + 0.5) + 1.2 * (vn(XX, 0 * YY, 3.0, 81) - 0.5) * (XX < 52)
    on = (YY + 0.5 >= e) & (XX > 11)
    dn = YY + 0.5 - e
    T.put(on, 'nv_wine', whole(4.6 - 0.10 * dn + 1.8 * (vn(XX + 1.6 * YY, YY * 2.2, 5.0, 82) - 0.5), 2))
    T.put(on & (dn < 1), 'nv_firstlight', whole(4.8 + 3.0 * (vn(XX, 0 * YY, 5.0, 84) - 0.5) + 1.2 * (XX < 24), 2))
    for x0, x1, y, tilt, st in ((15, 24, 51.2, -0.10, 5.2), (32, 41, 50.4, 0.06, 3.8), (39, 49, 51.6, -0.05, 3.2), (20, 31, 52.8, 0.03, 3.4)):
        r = np.round(y + (0 if art else 0.8) + tilt * (XX - x0) + 0.8 * (vn(XX, 0 * YY, 5.0, int(y * 10)) - 0.5))
        step_ = on & (dn >= 1.5) & (XX >= x0) & (XX <= x1)
        T.put(step_ & (YY == r), 'nv_firstlight', whole(st - 0.10 * (XX - x0), 2))
        T.lift(step_ & (YY == r + 1), -1.4)


def ray(art, x, y):
    """How far to the side of the sun's own column the light that falls at (x, y) has come over the ground: constant along a shadow."""
    sx, _ = PLAN[art]['sun']
    g = PLAN[art]['land'] - 15.0
    return (x - sx) / np.maximum(y - g, 0.5)


def sand(T, art):
    """The near sand: soft ripples across it, their crests lit, and the long shadows of trunk and pillar reaching towards us with a path of light between them."""
    e = curve(FRONT, XX + 0.5)
    on = YY + 0.5 >= e
    dn = YY + 0.5 - e
    u = ray(art, XX, YY) + 0.10 * (vn(XX, YY, 3.0, 91) - 0.5)
    foot = PLAN[art]['land'] + 2.0
    lo, hi, gl = ray(art, 26.5, foot), ray(art, 35.0, foot), ray(art, 47.0, foot)
    dark = tidy(((u > lo * 0.93) & (u < hi)) | (u > gl))
    T.put(on, 'nv_dawnsand', whole(5.1 + 0.9 * (vn(XX, YY * 2.4, 9.0, 93) - 0.5), 2))
    row = 0.0
    for n in range(4):                                                    # each ripple a wandering line that comes and goes, farther apart towards us
        row += 2.0 + 0.5 * n
        r = np.round(53.2 + row - 0.07 * (XX - 30) + 1.5 * (vn(XX + 17 * n, 0 * YY, 8.0, 110 + n) - 0.5))
        here = on & (vn(XX + 9 * n, 0 * YY, 6.0, 120 + n) > 0.40)
        T.put(here & (YY == r), 'nv_dawnsand', whole(6.3 + 0.8 * (vn(XX, 0 * YY, 4.0, 130 + n) - 0.5), 2))
        T.lift(here & (YY == r + 1), -0.6)
    T.lift(on & dark, -2.4)
    T.put(on & (dn < 1) & ~dark, 'nv_dawnsand', 7.8)
    return on


def stone(T, side):
    """A near rock in the corner of the panel: its sun side gold, the rest in wine shade. The bird goes round behind it."""
    on = poly(STONE[side])
    v = YY - 0.35 * XX + 4 * (vn(XX, YY, 9.0, 101) - 0.5)
    k = np.floor(v / 3.3 + vn(v / 5, 0 * v, 1.0, 102))
    T.put(on, 'nv_wine', whole(3.0 + 1.5 * (_hash(k, 0 * k, 103) - 0.5) + 1.6 * (vn(XX, YY, 4.0, 104) - 0.5), 2))
    if side == 'right':
        a = np.minimum(inland(on, -1, 0, 7), inland(on, -1, -1, 7) + 0.4) - 0.9 * (vn(XX, YY, 3.0, 105) - 0.5)
        T.put(on & (a < 3.6), 'nv_firstlight', 2.6)
        T.put(on & (a < 2.4), 'nv_firstlight', 5.0)
        T.put(on & (a < 1.3), 'nv_firstlight', 7.8)
    else:                                                                 # this one stands between us and the sun: only its top edge and its right shoulder catch light
        a = np.minimum(inland(on, 0, -1, 5), inland(on, 1, -1, 5) + 0.6)
        T.put(on & (a < 2.2), 'nv_wine', 5.6)
        T.put(on & (a < 1.2) & (YY < 54), 'nv_firstlight', 6.6)
    return on


TUFTS = [['....ss.s...', '.s.sssSsg..', '.ssSssSsSs.', 'sSssSSsSSss', '.sSSSSSSSS.', '..SSSSSSS..'],
         ['...ss..s...', '.gssSsss.s.', '.sSssSsSss.', 'sSSsSSsSSs.', '..SSSSSSS..']]


def tuft(T, x, foot, k, flip=False):
    """A brittlebush by hand: a low rounded bush, grey green leaves over a dark heart, a dry flower head or two."""
    T.sprite(TUFTS[k], x, foot, dict(g=('nv_drygrass', 5.6), s=('nv_sage', 4.4), S=('nv_sage', 2.0)), flip)


# ---- the roadrunner
# drawn facing right, in parts that move against each other: tail, body, head, legs. t tail, T its paler edge, w white tips and belly, f streaked feathers (see `streak`), d dark, b brown, m buff, c cream,
# k crest, K its lit points, e the eye, y the pale line over it, B and O the bare skin behind the eye, n and N the bill, l the near leg, L the far one, s bare dark skin under the lifted feathers, r an edge in the sun
INK = dict(t=('nv_runner', 1.2), T=('nv_runner', 3.4), w=('nv_runner', 9.2), d=('nv_runner', 2.2), b=('nv_runner', 4.4), m=('nv_runner', 6.4), c=('nv_runner', 8.2), k=('nv_runner', 1.2), K=('nv_runner', 3.6),
           e=('nv_hair', 0.0), y=('nv_runner', 9.6), B=('nv_paint_blue', 6.4), O=('nv_firstlight', 5.4), n=('nv_steel', 5.8), N=('nv_steel', 3.6), l=('nv_steel', 6.6), L=('nv_steel', 4.0), s=('nv_runner', 0.6), r=('nv_firstlight', 9.0))
BODY = {
    'stand': ['........mfcc.',
              '......mffccdc',
              '....rmffffccc',
              '..rmffffffcdc',
              '.rmfffffffccw',
              'mffffffffbcw.',
              'dfffffffbww..',
              '.ddfffbwww...',
              '...dbbwww....'],
    'half': ['......r..mcc.',
             '....rmr.mfcdc',
             '..rmfmfmffccc',
             '.rmfssfmffcdc',
             'rmfsssffffccw',
             'mfffsfffffcw.',
             'dfffffffbww..',
             '.ddfffbwww...',
             '...dbbwww....'],
    'open': ['...r..r..r....',
             '.r.m.rm..m.cc.',
             '.mrdmsdmrddcdc',
             'r.dsmssdmsdfcc',
             'mrssdssmssdfdc',
             '.dmsssdsssffcw',
             'mfdsdsssffbcw.',
             'dffffdfffbww..',
             '.ddfffbbwww...',
             '...dbbwwww....'],
    'run': ['...........mcc',
            '..rmrmmfmffcdc',
            'mffffffffffccw',
            'dffffffffffcww',
            '.ddffffbbwwww.',
            '....dbbwwww...'],
}
HEAD = {
    'level': ['..k.........',
              'k.kkk.......',
              '.kkkkkK.....',
              'kkkkKkbb....',
              '..kkbyybnn..',
              '..mOBebnNNNn',
              '...cbccc...N',
              '...dccc.....',
              '...cdcc.....'],
    'up': ['............',
           '..........n.',
           '.........nN.',
           '..k.....nN..',
           'k.kkk..nnN..',
           '.kkkkKbnN...',
           'kkkkKbyb....',
           '..kkbBebc...',
           '..kmObccc...',
           '...mbcdc....',
           '...cdcc.....'],
    'tilt': ['.k..........',
             '.kkk.k......',
             'k.kkkkK.....',
             '.kkkkKkb....',
             '..kkbyyb....',
             '..mOBebbn...',
             '...cbccnNn..',
             '...dccc.NNn.',
             '...cdcc...N.'],
    'flat': ['..kkkkkb....',
             'kkkkbyybnn..',
             '..mOBebnNNNn',
             '...cbccc...N',
             '...cdcc.....'],
}
TAIL = {
    'up': ['wT.........',
           'wtT........',
           '.ttT.......',
           '..ttT......',
           '...ttT.....',
           '...tttT....',
           '....tttT...',
           '.....tttT..',
           '......tttT.',
           '.......ttt.'],
    'mid': ['wT..........',
            '.ttTT.......',
            '..wtttTT....',
            '....wttttTT.',
            '.......ttttt'],
    'back': ['wTTTTTTT.....',
             '.ttttttttTTTT',
             '...wttttttttt'],
}
LEGS = {
    'stand': ['..bb.bbb..',
              '...L..ll..',
              '..L...l...',
              '..L...l...',
              '...L...l..',
              '...L...l..',
              '...LL..lll'],
    'crouch': ['.bb..bb.',
               'L...ll..',
               '.L...l..',
               '.LLL.lll'],
    'r0': ['..bb...bb....',
           '.LL.....ll...',
           'L.........l..',
           '.L.........l.',
           '..........lll'],
    'r1': ['....bbbb.....',
           '...LL.ll.....',
           '..L....l.....',
           '...L..l......',
           '......lll....'],
}
# whole postures: (tail, its left column, rows up from the feet to its top), (body, ...), (head, ...), (legs, ...)
POSTURE = {
    'look': (('up', -4, 19), ('stand', 3, 14), ('up', 9, 23), ('stand', 4, 6)),
    'level': (('up', -4, 19), ('stand', 3, 14), ('level', 9, 21), ('stand', 4, 6)),
    'tilt': (('up', -4, 19), ('stand', 3, 14), ('tilt', 9, 21), ('stand', 4, 6)),
    'half': (('mid', -6, 12), ('half', 3, 14), ('level', 9, 21), ('stand', 4, 6)),
    'sun': (('mid', -6, 11), ('open', 3, 15), ('level', 9, 21), ('stand', 4, 6)),
    'sun2': (('mid', -6, 11), ('open', 3, 15), ('tilt', 9, 21), ('stand', 4, 6)),
    'shake': (('mid', -5, 13), ('half', 4, 14), ('tilt', 9, 20), ('stand', 4, 6)),
    'skid': (('mid', -6, 14), ('stand', 3, 14), ('flat', 9, 18), ('stand', 4, 6)),
    'crouch': (('back', -8, 7), ('run', 2, 9), ('flat', 12, 12), ('crouch', 6, 3)),
    'run0': (('back', -8, 8), ('run', 2, 10), ('flat', 12, 13), ('r0', 3, 4)),
    'run1': (('back', -8, 8), ('run', 2, 10), ('flat', 12, 13), ('r1', 3, 4)),
}
HOME = (6, 61)                                                            # its left column and the row its feet stand on
# pose by pose: (column, posture) of the large bird; it is away behind the rocks in between
AT = {p_: (HOME[0], v_) for p_, v_ in enumerate(['look'] * 4 + ['tilt'] * 3 + ['half'] + ['sun'] * 2 + ['sun2'] * 2 + ['half', 'shake', 'crouch'])}
AT.update({15: (14, 'run0'), 16: (25, 'run1'), 17: (38, 'run0'), 28: (-6, 'run1'), 29: (2, 'run0'), 30: (6, 'skid'), 31: (6, 'level')})
# the same bird far off: (column, feet in rows above the row the arch stands on, drawing): from behind the pillar through the gap, past the trunk's toe, down over the bare rock and behind the near rock at the left
OFF = {22: (42, 0, 0), 23: (34, 0, 1), 24: (26, 0, 0), 25: (17, -3, 1), 26: (7, -4, 0)}
FAR = [['.kkk.......',
        'nneb.....tt',
        '..wbrrr.tt.',
        '..wmbmbbt..',
        '...wwbbb...',
        '...l...l...',
        '..l.....l..'],
       ['.kkk.......',
        'nneb......t',
        '..wbrrr.ttt',
        '..wmbmbbt..',
        '...wwbbb...',
        '....ll.....',
        '....l.l....']]
FAR_INK = dict(k=('nv_runner', 1.2), e=('nv_runner', 7.4), n=('nv_steel', 4.6), b=('nv_runner', 5.2), m=('nv_runner', 6.8), w=('nv_runner', 9.0), r=('nv_firstlight', 8.6), t=('nv_runner', 1.6), l=('nv_steel', 5.0))


def far_bird(T, art, p):
    """The bird small in the distance, seen between the pillar and the near rock: behind the pillar, in front of the trunk."""
    if p not in OFF:
        return
    x, up, k = OFF[p]
    keep = T.copy()
    on = T.sprite(FAR[k], x, PLAN[art]['land'] + 1 - up, FAR_INK)
    back = on & poly(PLAN[art]['skin']) & ~poly(PLAN[art]['gap']) & (XX > 40)
    T.step[back] = keep.step[back]
    T.name[back] = np.array([T.index(n) for n in keep.names])[keep.name[back]]


def streak(i, j, lean):
    """The tone of one back feather pixel: dark streaks that run along the body, each with a buff edge above it, broken into dashes."""
    c = int(np.floor(j + lean * i + 0.5))
    dash = (i + 2 * c) % 5
    return 2.0 if c % 3 == 0 and dash != 1 else 6.6 if c % 3 == 2 and dash != 3 else 4.6


def bird(T, art, p):
    """The large bird at the front, and its shadow on the sand."""
    if p not in AT:
        return
    x, kind = AT[p]
    T_, B_, H_, L_ = POSTURE[kind]
    U = Tones()
    for rows, (part, dx, up) in ((TAIL[T_[0]], T_), (LEGS[L_[0]], L_), (BODY[B_[0]], B_), (HEAD[H_[0]], H_)):
        top = HOME[1] - up
        U.sprite(rows, x + dx, top + len(rows) - 1, INK)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'f':
                    U.dot(x + dx + i, top + j, 'nv_runner', streak(i, j, 0.3 if part == 'run' else 0.7))
    on = U.step >= 0
    ys, xs = np.nonzero(on)
    shade = np.zeros((N, N), bool)
    for y_, x_ in zip(ys, xs):
        h = HOME[1] - y_
        a, b = int(round(x_ + 0.75 * h)), int(round(HOME[1] + 0.22 * h))
        if 0 <= a < N and 0 <= b < N:
            shade[b, a] = True
    shade |= shifted(shade, 1, 0) & shifted(shade, -1, 0)
    T.lift(tidy(shade) & ~on & (T.name == T.index('nv_dawnsand')), -1.8)
    for i, name in enumerate(U.names):
        m = U.name == i
        T.put(m, name, U.step)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        sun(T, art)
        far(T, art)
        arch(T, art)
        hump(T, art)
        sand(T, art)
        tuft(T, 33, 56, 0)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    far_bird(T, art, p)
    bird(T, art, p)
    stone(T, 'left')
    stone(T, 'right')
    tuft(T, 54, 50 if art else 51, 1)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_sunrise', i / 10))) for t in TEXT_LIGHT for i in range(0, 23)) >= 4.55
    skies = {'sunrise': [(y, pk.shade('nv_sunrise', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
