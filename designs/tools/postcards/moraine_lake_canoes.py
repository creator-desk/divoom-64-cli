"""moraine-lake-canoes: a row of red canoes nodding at their dock on a bright blue mountain lake, the opener of the Alberta series on a 64x64 LED panel.

The picture. A clear morning at Moraine Lake. Five red canoes with pale gunwales lie side by side at a low plank dock, the near one large, the far ones smaller. The water is opaque, powdery turquoise-blue, with the mountains' light only in broken
level bands. Behind it stand sharp limestone peaks, cream on the sunny side and cool blue in shade, with level beds, two small hanging glaciers and cones of scree that run into dark spruce. At the near right corner bleached driftwood logs lie
jammed against a rock, and two visitors are on top of it. Farther out two paddlers in life jackets cross the lake in one more red canoe. The outlines of the mountains are invented.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A stone breaks loose high in a gully on the left, and puffs of dust follow it down. The standing visitor points. A ring spreads from the far shore, and when it reaches
the dock the canoes nod one after another, the farthest first, and settle. Meanwhile the paddlers leave on the right and come in again on the left, and they are back where they began as the loop ends.

The face. The tall peaks stand at the sides and the wall between them is low, so the clock has plain sky. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep lake blue and a date in canoe wine, dark on pale. Dusk and night: TEXT_LIGHT, a clock in cream and a date in canola gold, light on dark. SAFE gives the lowest step of each ramp that may lie behind the
dark pair, SAFE_LIGHT the highest behind the light pair, None where no step may; both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the left and high (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); uncross (breaks small plus shapes, for still parts only); inks (a sprite's legend);
- sky, cloud, along, curve, vn, ease, whole, colours, beat;
- peak (a limestone peak with beds, spurs and snow), scree, hanging_ice, trees, lake, bands, ripple, rockfall;
- canoe (moored, near), far_canoe (with paddlers), dock, log, boulder, visitor;
- glacier, mist, steam, badlands, leaves, water, glow, gleams, line, spruce, milky_way, meteor;
- grass, field, sunflower, elevator, boxcar, towers, person."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'moraine-lake-canoes'
FRAMES, SPEED = 48, 200
META = {"title": "Moraine Lake", "category": "nature",
        "description": "Red canoes nod at their dock on bright blue Moraine Lake in Alberta, below a row of sharp limestone peaks, as a little rockfall puffs dust down a far gully. "
                       "#alberta #canoe #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')
# the series' light pair, for dusk and night: a clock in cream and a date in canola gold
TEXT_LIGHT = ('#FFF4DC', '#FFD68C')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'ab_day': 1.9, 'ab_evening': 1.9, 'ab_blue': 6.9, 'ab_night': 7.9, 'ab_cloud': 0.0, 'ab_storm': 6.6, 'ab_mist': 1.8, 'ab_steam': 4.8, 'ab_snow': 1.6, 'ab_ice': 3.0, 'ab_moraine': 6.3,
    'ab_lake': 3.9, 'ab_emerald': 4.8, 'ab_river': 5.2, 'ab_dusk_water': 5.9, 'ab_lime': 4.4, 'ab_shade': 6.4, 'ab_range': 2.7, 'ab_scree': 4.4, 'ab_clay': 3.7, 'ab_bentonite': 5.3, 'ab_iron': 6.1,
    'ab_bone': 3.7, 'ab_drift': 4.2, 'ab_spruce': 7.0, 'ab_poplar': 5.7, 'ab_grass': 3.8, 'ab_crop': 4.0, 'ab_canola': 2.5, 'ab_wheat': 3.4, 'ab_sunflower': 3.5, 'ab_bloom': 4.4, 'ab_barn_red': 6.5,
    'ab_barn_green': 5.9, 'ab_boxcar': 6.5, 'ab_hopper': 4.3, 'ab_timber': 5.4, 'ab_plank': 5.3, 'ab_steel': 7.2, 'ab_tower': 5.5, 'ab_white': 1.5, 'ab_lamp': 5.2, 'ab_red': 7.0, 'ab_orange': 4.7,
    'ab_yellow': 2.9, 'ab_teal': 4.0, 'ab_denim': 5.5, 'ab_plum': 5.7, 'ab_fur': 6.8, 'ab_skin': 5.5}
SAFE_LIGHT = {
    'ab_day': None, 'ab_evening': None, 'ab_blue': 3.7, 'ab_night': 6.2, 'ab_cloud': None, 'ab_storm': 4.2, 'ab_mist': None, 'ab_steam': 2.2, 'ab_snow': None, 'ab_ice': 0.5, 'ab_moraine': 3.6,
    'ab_lake': 0.9, 'ab_emerald': 2.0, 'ab_river': 2.6, 'ab_dusk_water': 3.1, 'ab_lime': 1.8, 'ab_shade': 3.7, 'ab_range': None, 'ab_scree': 1.5, 'ab_clay': 1.3, 'ab_bentonite': 2.8, 'ab_iron': 3.5,
    'ab_bone': 1.4, 'ab_drift': 2.2, 'ab_spruce': 4.3, 'ab_poplar': 2.9, 'ab_grass': 1.2, 'ab_crop': 1.2, 'ab_canola': 0.2, 'ab_wheat': 1.3, 'ab_sunflower': 1.8, 'ab_bloom': 1.6, 'ab_barn_red': 3.8,
    'ab_barn_green': 3.3, 'ab_boxcar': 4.1, 'ab_hopper': 2.3, 'ab_timber': 2.9, 'ab_plank': 3.0, 'ab_steel': 5.3, 'ab_tower': 3.1, 'ab_white': None, 'ab_lamp': 3.2, 'ab_red': 3.6, 'ab_orange': 2.3,
    'ab_yellow': 1.0, 'ab_teal': 1.7, 'ab_denim': 3.1, 'ab_plum': 3.4, 'ab_fur': 4.5, 'ab_skin': 3.2}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # clear mountain day: strong blue (0-2), azure (3-4), light blue (5-6), pearl (7-8), cream haze over the peaks (9-10)
    'ab_day': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#DCF0F6', '#FFF6DC']),
    # golden prairie evening: blue (0-1), lilac (2-3), rose (4-5), gold peach (6-7), gold (8-9), pale gold (10)
    'ab_evening': pk.make_ramp(['#4A78D2', '#8A94DC', '#D8A2C8', '#FFB488', '#FFCC66', '#FFF0A8']),
    # blue hour: night blue (0-1), royal blue (2-4), violet blue (5-6), lilac rose (7-8), peach (9-10)
    'ab_blue': pk.make_ramp(['#0A1A50', '#16388C', '#3260BE', '#7482D4', '#C89CCC', '#FFC4A4']),
    # prairie night and the Milky Way: ink (0-1), deep blue (2-4), blue (5-6), lilac blue (7-8), star cream (9-10)
    'ab_night': pk.make_ramp(['#040A28', '#081B4C', '#133876', '#3456A4', '#8C96D2', '#FFF4DE']),
    # clean white cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), white (7-10)
    'ab_cloud': pk.make_ramp(['#78A0DE', '#A4C2EE', '#CEDFF6', '#ECF0F6', '#FFFAF0', '#FFFFFC']),
    # storm cloud: blue black (0-2), slate blue (3-4), violet grey (5-6), gold rose (7-8), cream (9-10)
    'ab_storm': pk.make_ramp(['#101C48', '#24386E', '#46589A', '#8C80B4', '#F0B49C', '#FFF0C8']),
    # river mist, steam and spray: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'ab_mist': pk.make_ramp(['#4E70AC', '#7E9ECC', '#AEC6E2', '#D6E2EC', '#F6EEDE', '#FFFCF0']),
    # steam at dusk: blue violet (0-2), lilac (3-5), rose pearl (6-7), lamp cream (8-10)
    'ab_steam': pk.make_ramp(['#24306E', '#4E549C', '#8480C0', '#BEA8D0', '#F2CEC4', '#FFF0D4']),
    # ---- snow, ice, water
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # glacier ice: deep blue (0-1), glacier blue (2-4), aqua ice (5-6), pale ice (7-8), white (9-10)
    'ab_ice': pk.make_ramp(['#145494', '#2A88C2', '#5AB6DC', '#9CDAEA', '#DAF2F4', '#FFFFFA']),
    # dark moraine and glacier grit: blue black (0-1), slate (2-3), grey violet (4-5), warm grey (6-7), sand (8-10)
    'ab_moraine': pk.make_ramp(['#181E40', '#363E66', '#62648A', '#968EA2', '#C8B8B2', '#F2E4CC']),
    # opaque turquoise lake: deep blue (0-1), lake blue (2-3), blinding turquoise blue (4-6), powder turquoise (7-8), glare (9-10)
    'ab_lake': pk.make_ramp(['#0B4C9E', '#0C78C2', '#10A4DC', '#4ACCE6', '#A2ECEE', '#F4FFF2']),
    # green lake: deep pine green (0-1), lake green (2-4), emerald (5-6), pale jade (7-8), shine (9-10)
    'ab_emerald': pk.make_ramp(['#0A3C5C', '#0C6A76', '#18988C', '#58C4A4', '#ACE6C6', '#F6FEE2']),
    # fast green river: deep teal (0-1), bottle green (2-4), jade (5-6), pale jade (7-8), broken water (9-10)
    'ab_river': pk.make_ramp(['#0A3250', '#0E5C6A', '#2A8A82', '#70B8A2', '#BCE2CC', '#FCFFF0']),
    # water under an evening or a blue-hour sky: night blue (0-2), blue (3-4), lilac (5-6), rose (7-8), gold (9-10)
    'ab_dusk_water': pk.make_ramp(['#0A1C50', '#1C4486', '#4A72B8', '#A090CC', '#F4AEA8', '#FFE09C']),
    # ---- rock and clay
    # limestone, one ramp from shade to sun: blue violet (0-1), blue grey (2-3), grey (4-5), warm grey (6), cream (7-8), pale cream (9-10)
    'ab_lime': pk.make_ramp(['#263468', '#4C609A', '#8090B8', '#BEB2B2', '#F0D6B4', '#FFF4DA']),
    # limestone wholly in shade or in shadow: ink blue (0-1), slate blue (2-4), blue grey (5-7), pale blue grey (8-10)
    'ab_shade': pk.make_ramp(['#161F4E', '#2C3E78', '#4C64A0', '#788EC0', '#AABADA', '#DCE4F0']),
    # far peaks in haze: blue (0-1), hazy blue (2-4), lilac grey (5-6), cream rose (7-8), cream (9-10)
    'ab_range': pk.make_ramp(['#4472B4', '#668EC8', '#8FACD8', '#BCC4DC', '#ECD8CC', '#FFF0D8']),
    # scree and river gravel: violet grey (0-2), taupe (3-5), sand grey (6-7), cream (8-10)
    'ab_scree': pk.make_ramp(['#3C406E', '#646490', '#988CA0', '#C6B0A6', '#E8D2B4', '#FFF2D6']),
    # badlands clay, buff: violet (0-1), mauve brown (2-3), tan (4-5), buff (6-7), cream (8-10)
    'ab_clay': pk.make_ramp(['#4A3A72', '#86608A', '#C8927E', '#EEC08A', '#FFE0AE', '#FFF6DA']),
    # badlands clay, grey bentonite: indigo (0-1), slate violet (2-4), grey lilac (5-7), pale (8-10)
    'ab_bentonite': pk.make_ramp(['#242452', '#48487E', '#7674A6', '#A8A2C4', '#D8CEDC', '#FCF0EA']),
    # ironstone beds: wine (0-1), maroon (2-3), rust (4-5), terracotta (6-7), apricot (8-10)
    'ab_iron': pk.make_ramp(['#34163C', '#6C2C46', '#A84C42', '#DA7C50', '#F8B47E', '#FFE6C0']),
    # fossil bone and field plaster: violet shade (0-1), mauve brown (2-3), tan (4-5), bone (6-7), cream (8-10)
    'ab_bone': pk.make_ramp(['#4A3862', '#84607A', '#C2967E', '#ECC89A', '#FFE8C2', '#FFFBEA']),
    # bleached driftwood: plum (0-1), mauve brown (2-3), warm silver (4-6), straw silver (7-8), cream (9-10)
    'ab_drift': pk.make_ramp(['#2E2450', '#68506E', '#A68E8C', '#D6BC9E', '#F4DEB8', '#FFF8E0']),
    # ---- what grows
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # poplar and river-valley wood: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'ab_poplar': pk.make_ramp(['#0A2E4C', '#105856', '#24844E', '#62B04C', '#B4D862', '#F4F8AC']),
    # prairie grass: teal shade (0-1), green (2-3), sage gold (4-5), straw gold (6-7), pale straw (8-10)
    'ab_grass': pk.make_ramp(['#16505C', '#347C54', '#82A654', '#CCC464', '#F4E08C', '#FFF8C8']),
    # green crop and mown turf: teal (0-1), green (2-4), fresh green (5-6), lime (7-8), pale (9-10)
    'ab_crop': pk.make_ramp(['#0E505C', '#1C7C50', '#4AAA4C', '#92CE54', '#D4EA7A', '#FCFCC2']),
    # canola in flower: green shade (0-1), leaf (2-3), yellow green (4), canola yellow (5-7), pale yellow (8-10)
    'ab_canola': pk.make_ramp(['#1E6454', '#629A3C', '#CCC22C', '#FFDC34', '#FFEC78', '#FFFBD0']),
    # ripe wheat: plum (0-1), copper (2-3), amber (4-5), gold (6-7), straw (8-10)
    'ab_wheat': pk.make_ramp(['#5C3254', '#A45E48', '#E0983E', '#FAC856', '#FFE48E', '#FFF8D4']),
    # sunflower petals: wine brown (0-1), rust (2-3), orange gold (4-5), sun yellow (6-7), lemon (8-10)
    'ab_sunflower': pk.make_ramp(['#4A1C34', '#A04A2C', '#F09428', '#FFC828', '#FFE564', '#FFF9C4']),
    # pink and lilac flowers: violet (0-2), orchid (3-5), pink (6-7), white (8-10)
    'ab_bloom': pk.make_ramp(['#482C80', '#8C48B0', '#D468B8', '#FA9CCC', '#FFD2E0', '#FFFCF6']),
    # ---- what people build
    # faded red paint of an elevator or a barn: plum (0-1), maroon (2-3), faded red (4-6), chalky rose (7-8), pale (9-10)
    'ab_barn_red': pk.make_ramp(['#321240', '#6A2246', '#A64248', '#D0705E', '#F0AC8E', '#FFE4CC']),
    # faded green paint: ink green (0-1), bottle (2-3), faded green (4-6), chalky green (7-8), pale (9-10)
    'ab_barn_green': pk.make_ramp(['#12284A', '#1E4C58', '#3E7864', '#78A47E', '#B8CE9E', '#F2F2D0']),
    # oxide-brown freight car: ink plum (0-1), brown (2-3), oxide (4-5), dusty oxide (6-7), peach (8-10)
    'ab_boxcar': pk.make_ramp(['#28143A', '#5A2A3C', '#904A3E', '#BE7A58', '#E8B48C', '#FFE6C8']),
    # grain hopper, mustard: plum (0-1), umber (2-3), mustard (4-5), gold (6-7), cream (8-10)
    'ab_hopper': pk.make_ramp(['#3C2248', '#7C4A44', '#BE8638', '#E8B64C', '#FFDC88', '#FFF6D2']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'ab_plank': pk.make_ramp(['#321842', '#6A3444', '#A86644', '#DC9C5C', '#FACC90', '#FFF0D0']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # city glass and concrete: deep blue (0-1), glass blue (2-4), blue grey (5-6), pale glass (7-8), cream (9-10)
    'ab_tower': pk.make_ramp(['#14205A', '#264488', '#4C74B0', '#86A6CE', '#C6D4E2', '#FFF0D8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'ab_lamp': pk.make_ramp(['#1A205C', '#5C2C68', '#BC524E', '#FF9A3E', '#FFD470', '#FFF8D8']),
    # ---- paint and cloth
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'ab_teal': pk.make_ramp(['#10325E', '#127088', '#22A8A4', '#60D6C2', '#B2F0DC', '#F4FEF0']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # ---- animals and people
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
FINE = ('ab_day', 'ab_evening', 'ab_blue', 'ab_night')                    # ramps laid in quarter steps; the others in half steps



def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left and high, off the panel


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='ab_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='ab_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the peaks, the shore and the lake

def peak(T, outline_, ridge, foot, lit=6.9, dark=2.5, spurs=(), snow=(), light=0.0, beds=1.0, ramp='ab_lime', seed=5):
    """One sharp limestone peak. outline_: (column, row) corners from left to right over the summit; ridge: the crooked line from the summit down that parts the sunny left face from the shaded one; foot: the row it stands on;
    spurs: (polygon, step) pieces over it, lesser ridges that start part-way down; snow: (polygon, step) on its ledges. Level beds step the outline in and out and run through both faces as broken lines."""
    bed = np.floor((YY + seed) / 4.0)
    jog = np.round(1.1 * (_hash(bed, 2.0 + 0 * bed, seed) - 0.5) * np.clip((YY - min(q[1] for q in outline_) - 3) / 3, 0, 1) + 0.9 * (vn(XX * 0, YY, 1.3, seed) - 0.5))
    on = poly(list(outline_) + [(outline_[-1][0], foot + 1), (outline_[0][0], foot + 1)], jog) & (YY <= foot)
    mid = np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge]) + jog
    sunny = XX < mid
    T.put(on, ramp, np.where(sunny, lit, dark))
    for pts, step in spurs:
        T.put(on & poly(pts, jog), ramp, step)
    at = np.mod(YY + np.round(0.12 * XX) + seed, 4)                        # the beds dip a little
    run = vn(XX, YY * 5.0, 2.6, seed)
    top = min(r[1] for r in ridge)
    s = T.step - beds * np.where(T.step > 5, 1.5, 0.8) * ((at == 2) & (run > 0.5) & (YY > top + 2)) + beds * 0.7 * ((at == 3) & (run > 0.55))
    T.step = np.where(on, np.clip(s + light, 0, 10), T.step)
    for pts, step in snow:
        T.put(on & poly(pts), 'ab_snow', step)


def scree(T, apex, left, right, foot, lit=7.0, dark=4.2, seed=3):
    """A cone of scree: from its apex (column, row) at a gully's mouth it widens downward, hollow in outline, to the columns left and right on the row foot; its left side in the sun."""
    x, y = apex
    u = np.clip((YY - y) / (foot - y), 0, 1) ** 1.35
    a, b = x + (left - x) * u - 0.6, x + (right - x) * u + 0.6
    on = (YY >= y) & (YY <= foot) & (XX >= a) & (XX <= b)
    across = (XX - a) / np.maximum(b - a, 1)
    s = np.where(across + 0.25 * (vn(XX, YY, 3.0, seed) - 0.5) < 0.56, lit, dark)
    T.put(on, 'ab_scree', whole(s - 0.8 * (vn(XX + 0.5 * YY, YY, 1.7, seed + 1) > 0.7), 1))


def hanging_ice(T, pts, light=0.0, ramp='ab_ice'):
    """A small hanging glacier in a hollow between two peaks, its outline by hand as (column, row) points: white and pale blue above, a blue broken front on its last two rows."""
    on = poly(pts)
    low = np.where(on, YY, -1).max(0)
    T.put(on, ramp, whole(np.where(low - YY < 1, 4.4, 8.6 - 1.4 * (vn(XX, YY * 1.5, 2.0, 4) > 0.6)) + light, 1))


def trees(T, line_, foot, light=0.0, tall=4.0, seed=2, ramp='ab_spruce'):
    """Far spruce wood along a shore: the crest by hand as (column, row) points, narrow tips of unlike height along it, their left sides paler, a dark foot on the row `foot` (a number or an array)."""
    crest = np.interp(XX, *zip(*line_))
    tip = np.floor(crest + tall * 0.5 * (vn(XX * 1.0, 0 * XX, 1.15, seed) - 0.5) * 2 + 0.5)
    on = (YY >= tip) & (YY <= foot)
    n = vn(XX, YY * 0.6, 1.4, seed + 3)
    s = 2.4 + 1.5 * (n > 0.6) - 0.8 * (n < 0.3) + 1.6 * (YY - tip < 1) - 1.0 * (foot - YY < 1) + 0.9 * (vn(XX, YY, 6.0, seed + 5) - 0.5) + light
    T.put(on, ramp, whole(s, 1))


def lake(T, top, far=5.4, near=3.2, ramp='ab_lake', seed=4, on=None):
    """An opaque, powdery lake from the row `top` down: one flat bright tone growing a little deeper toward us, with a few long level streaks."""
    q = (YY - top) / (N - top)
    s = whole(np.interp(q, [0, 0.10, 0.3, 0.6, 1], [far, far - 0.4, far - 0.9, (far + near) / 2, near]), 2)
    n = vn(XX / 7.0, YY * 1.0, 1.0, seed)
    s = s + 0.5 * (n > 0.74) - 0.5 * (n < 0.20)
    T.put((YY >= top) if on is None else on, ramp, s)


def bands(T, top, pieces, ramp='ab_lake'):
    """The peaks mirrored in powdery water: hand-laid level pieces only, (row under `top`, first column, last column, step), shade a little deeper than the lake and sunny rock a little paler."""
    for d, a, b, step in pieces:
        for x in range(a, b + 1):
            if 0 <= x < N and top + d < N and T.names[T.name[top + d, x]] == ramp:
                T.dot(x, top + d, ramp, step)


# ---- canoes

def canoe(T, x, y, long, nod=0.0, slope=0.05, wide=0.088, deep=0.092, paint='ab_red', light=0.0, water_='ab_lake', shade=1.8):
    """A moored canoe from a little above, its side toward us, its stern at the column x, the middle of its near rail on the row y, `long` px from end to end. nod: rows its bow (on the right) is lifted, its stern sinks by a third of that.
    Both ends rise; a pale near rail, a softer far one, dark inside with two seats and a yoke between, the red side below, then the dark waterline."""
    half = (long - 1) / 2
    for i in range(int(round(long))):
        u = (i - half) / half                                             # -1 stern .. 1 bow
        a = abs(u)
        rise = long * 0.10 * a ** 5.0 * (1.15 if u > 0 else 1.0)
        tilt = slope * (i - half) - nod * (0.33 + 0.67 * u if u > -0.5 else 0.0)
        rail = y + tilt - rise
        far = rail - max(2.0, long * wide) * max(0.0, 1 - a ** 2.4) ** 0.7
        keel = y + tilt + long * deep * max(0.0, 1 - a ** 5.0) ** 0.6 - 0.25 * rise
        r, f, k = (math.floor(v + 0.5) for v in (rail, far, keel))
        c = int(round(x)) + i
        for j in range(f + 1, r):                                          # inside: the far wall catches a little light, the floor is dark
            T.dot(c, j, paint, (3.0 if j == f + 1 else 1.2) + light)
        n = k - r
        for j in range(r + 1, k + 1):
            v = (j - r) / max(1, n)
            T.dot(c, j, paint, (6.4 if v <= 0.45 else 5.2 if v < 0.95 else 3.4) - (0.8 if u > 0.55 else 0) - (1.0 if u > 0.86 else 0) + light)
        T.dot(c, k + 1, water_, shade)
        for at, w in ((-0.56, 2), (0.02, 1), (0.50, 2)):
            if f < r - 1 and 0 <= i - round(half + at * half) < w:
                for j in range(f + 1, r):
                    T.dot(c, j, 'ab_plank', 6.6 + light)
        if f < r:
            T.dot(c, f, 'ab_plank', 5.4 + light)
        T.dot(c, r, 'ab_plank', (8.6 if u < 0.7 else 7.6) + light)


# two paddlers in life jackets, far out, going right, 12 and 9 px long: h and H hair, n and f skin, o v and y Y the jackets, R r d the hull
PADDLERS = {12: ['...h...H....', '...n...f....', '..oo..yy....', 'R.ovr.yYr..R', 'RrrrrrrrrrrR', '.ddddddddd..'], 9: ['..h..H...', '..n..f...', 'R.o..y..R', 'RrvrrYrrR', '.ddddddd.']}


def far_canoe(T, x, y, long=12, stroke=0, light=0.0):
    """The far canoe, its stern at the column x, its keel on the row y. stroke: 0 the paddles forward, 1 in the water beside them, 2 trailing, 3 lifted; each shaft is always aslant."""
    T.sprite(PADDLERS[long], x, y, dict(h=('ab_fur', 1.0), H=('ab_fur', 3.4), n=('ab_skin', 4.6), f=('ab_skin', 7.6), o=('ab_orange', 5.6), v=('ab_orange', 4.0), y=('ab_yellow', 6.4), Y=('ab_yellow', 4.6), R=('ab_red', 6.2), r=('ab_red', 5.0),
                                        d=('ab_red', 2.6)), light=light)
    for i in range(1, long - 1):
        T.dot(x + i, y + 1, 'ab_lake', 2.6)
    if long < 12:
        for at in (3, 6):
            dx = (2, 1, 0, 1)[stroke % 4]
            T.dot(x + at + min(dx, 1), y - 2, 'ab_plank', 7.6)
            T.dot(x + at + dx, y - 1 + (stroke % 4 < 3), 'ab_plank', 9.0)
        return
    for at, skin in ((4, 4.8), (8, 7.6)):
        for dx, dy, what in (((0, 3, 'hand'), (1, 2, 'shaft'), (2, 1, 'shaft'), (3, 0, 'blade')), ((0, 3, 'hand'), (1, 2, 'shaft'), (1, 1, 'shaft'), (2, 0, 'blade')), ((0, 3, 'hand'), (0, 2, 'shaft'), (-1, 1, 'shaft'), (-1, 0, 'blade')),
                             ((0, 3, 'hand'), (1, 3, 'shaft'), (2, 2, 'shaft'), (3, 2, 'blade')))[stroke % 4]:
            T.dot(x + at + dx, y - dy, *dict(hand=('ab_skin', skin), shaft=('ab_plank', 7.6), blade=('ab_plank', 9.0))[what])


# ---- the near shore

# the sawn or broken end of a log, 3, 4 and 5 rows deep: O pale wood, o its shaded rim, x the heart
ENDS = {3: ['OO.', 'OOo', '.oo'], 4: ['.OO.', 'OOOo', 'OxOo', '.ooo'], 5: ['.OO..', 'OOOOo', 'OOxOo', 'OOOoo', '.ooo.']}


def log(T, x, y, thick, slope, long, light=0.0, seed=1, ramp='ab_drift'):
    """A bleached driftwood log, its end toward us with the upper left corner at (x, y), its body running `long` px to the right, falling `slope` rows a column (negative: climbing). thick: 3, 4 or 5 rows. The upper side in the sun, one or two long
    cracks, a dark foot and a darker line under it."""
    tones = {3: (8.2, 6.2, 3.4), 4: (8.4, 7.2, 5.4, 3.2), 5: (8.4, 8.0, 6.2, 4.8, 3.0)}[thick]
    for i in range(2, long):
        c, r = x + i, y + math.floor(slope * i + 0.5)
        for j, s in enumerate(tones):
            crack = 0 < j < thick - 1 and float(vn(i + 0.0, 9.0 * j, 3.4, seed)) > 0.72
            T.dot(c, r + j, ramp, s - 1.8 * crack + light)
        T.dot(c, r + thick, ramp, 0.5)
    T.sprite(ENDS[thick], x, y + thick - 1, dict(O=('ab_plank', 8.6), o=('ab_plank', 5.8), x=('ab_plank', 4.2)), light=light)


def boulder(T, pts, light=0.0, seed=2, ramp='ab_lime'):
    """A block of fallen limestone: its outline as corners, a pale flat top, a lit left face, a shaded right one parted by a crooked edge."""
    on = poly(pts, 0.8 * (vn(XX, YY, 2.0, seed) - 0.5))
    top = np.where(on, YY, 99).min(0)
    xs = [q[0] for q in pts]
    u = (XX - min(xs)) / (max(xs) - min(xs))
    s = np.where(YY - top < 2, 7.8, np.where(u < 0.42 + 0.10 * (vn(YY, 0 * YY, 2.5, seed) - 0.5), 6.0, 3.0))
    s = s - 0.9 * (vn(XX, YY, 2.3, seed + 2) > 0.68)
    T.put(on, ramp, whole(s + light, 1))


def dock(T, edge, top, light=0.0):
    """The low plank dock on the left, seen along its length: edge: (column, row) points of its outer side, from near to far; a plank's joint every few rows, closer together far away, and a dark side over the water."""
    out = np.interp(YY, [q[1] for q in edge[::-1]], [q[0] for q in edge[::-1]])
    on = (XX <= out) & (YY >= top)
    T.put(on, 'ab_plank', whole(7.0 - 0.8 * (vn(XX * 0.3, YY, 2.2, 3) > 0.6) + light, 1))
    y, gap = float(N), 5.0
    while y > top:
        T.put(on & (YY == math.floor(y)), 'ab_plank', 4.0 + light)
        y, gap = y - gap, max(2.0, gap * 0.86)
    T.put((XX > out) & (XX <= out + 1) & (YY >= top), 'ab_plank', 2.0 + light)


VISITORS = {
    'stand': ['.hhh', '.shh', '.ss.', '.ccd', 'zccd', 's.cd', '.ttq', '.t.q', '.u.u'],
    'point': ['..hhh', '..shh', 's.ss.', '.zccd', '..ccd', '..ccd', '..ttq', '..t.q', '..u.u'],
    'sit': ['..hhh.', '..shh.', '..ss..', '..ccd.', '.zccdd', 'sttccd', 'ttttq.', 't.....', 'u.....'],
}
LOOKS = (dict(h=('ab_fur', 1.0), s=('ab_skin', 4.6), z=('ab_yellow', 5.6), c=('ab_yellow', 6.6), d=('ab_yellow', 4.0), t=('ab_denim', 2.6), q=('ab_denim', 1.4), u=('ab_steel', 1.4)),
         dict(h=('ab_fur', 4.6), s=('ab_skin', 8.0), z=('ab_teal', 3.4), c=('ab_teal', 4.8), d=('ab_teal', 2.4), t=('ab_plum', 2.6), q=('ab_plum', 1.4), u=('ab_white', 5.0)))


def visitor(T, x, foot, pose, look):
    T.sprite(VISITORS[pose], x - (pose == 'point'), foot, LOOKS[look])


# ---- for the other designs of the series (not in this picture, tested only in still scenes)

def badlands(T, on, hills, light=0.0, beds=((3, 'ab_clay', 0.0), (2, 'ab_iron', 0.4), (4, 'ab_bentonite', 0.2), (1, 'ab_iron', -0.4), (5, 'ab_clay', 0.5), (2, 'ab_bentonite', -0.3), (2, 'ab_iron', 0.8)), seed=3):
    """Striped clay hills on the mask `on`. hills: far ones first, (column of the top, its row, columns the foot spreads to the left, to the right, sunny step); one set of beds, (rows deep, ramp, steps), counted by panel row, runs level through all of them.
    Each hill is worn into folds that start part-way down and fan out, sunlit on the left and shaded on the right."""
    total, edges = sum(b[0] for b in beds), np.cumsum([0] + [b[0] for b in beds])
    for k, (x, y, left, right, sunny) in enumerate(hills):
        fall_ = np.clip((YY - y) / (N - y), 0, 1)
        half = np.where(XX < x, left, right) * fall_ ** 0.72 + 1.5 + 2.0 * (vn(XX * 0, YY, 2.0, seed + k) - 0.5)
        u = (XX - x) / half
        here = on & (np.abs(u) < 1) & (YY >= y)
        fold = vn(u * 4.2 + 9 * k, 0 * u, 1.0, seed + 5 + k) - vn(u * 4.2 + 9 * k - 0.5, 0 * u, 1.0, seed + 5 + k)
        s = sunny - 2.6 * (u > 0.10 + 0.16 * (vn(YY, 0 * YY, 5.0, seed + k) - 0.5)) + np.where(fold > 0.12, 1.1, np.where(fold < -0.14, -1.3, 0)) * np.clip(fall_ * 4, 0, 1) + light
        at = np.mod(YY + np.round(0.9 * (vn(XX, 0 * XX, 9.0, seed) - 0.5)), total)
        bed = np.clip(np.searchsorted(edges, at, side='right') - 1, 0, len(beds) - 1)
        for name in sorted({b[1] for b in beds}):
            T.put(here & np.array([b[1] == name for b in beds])[bed], name, whole(np.clip(s + np.array([b[2] for b in beds])[bed], 0, 10), 1))


def leaves(T, clumps, ramp='ab_poplar', light=0.0, seed=2):
    """A broadleaf crown, a poplar or a far grove: clumps of leaf (column, row, radius across, radius up) laid by hand, few, unlike, far ones first; each has a pale ragged top toward the sun and a dark foot."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.40 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = -0.6 * u - 0.8 * v + 0.6 * (vn(XX, YY, 1.9, seed + 20 + k) - 0.5)
        T.put(d < 1, ramp, whole(3.6 + light + np.select([own > 0.55, own > 0.05, own > -0.5], [3.4, 1.6, -0.2], -2.0), 1))


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='ab_emerald', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: ab_emerald, ab_river, ab_lake, ab_dusk_water, ab_night; a sky ramp for still water that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in ab_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='ab_river', seed=3):
    """The light of one lamp on dark water: level pieces on every second row below `top`, bright and narrow first, then wider, dimmer and further out of line, swaying a pixel in pairs of rows once a loop. Keep two lamps 6 px or more apart."""
    for j in range(0, deep, 2):
        u = j / deep
        long = 1 + int(round((wide - 1) * (0.35 + 0.65 * float(_hash(float(j), float(x), seed))) * (0.5 + 0.5 * u)))
        at = int(round(x - long / 2 + 2.2 * u * (float(_hash(float(j), 7.0 + x, seed)) - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * p / BEATS + j)))
        for i in range(long):
            if 0 <= at + i < N and top + j < N and float(_hash(float(j), x + 3.0, seed)) > 0.12:
                T.dot(at + i, top + j, ramp, whole(warm - 2.6 * u - 0.7 * (i in (0, long - 1) and long > 2), 2))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=1, bare=0.14, ramp='ab_spruce'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'ab_timber', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def milky_way(T, pts, wide=7.0, ramp='ab_night', seed=12):
    """The Milky Way on a ab_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
    xs, _ = zip(*pts)
    d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / wide
    band = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    here = T.name == T.index(ramp)
    T.step = np.where(here, np.clip(T.step + whole(4.5 * np.clip(band, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if here[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


def mist(T, banks, ramp='ab_mist', over_=(), seed=4):
    """River mist: banks (column, row, reach across, reach up, strength 0 to 1), far ones first, laid in whole steps with ragged ends: thick parts in ab_mist, paler at the crest, thin ones only lift what is named in `over_` along its own ramp."""
    for i, (x, y, a, b, much) in enumerate(banks):
        v = (YY - y) / b
        k = much * np.clip(1.5 - np.hypot((XX - x) / a, v) - 1.0 * (vn(XX / 3.2, YY, 2.2, seed + i) - 0.2), 0, 1)
        thin = np.isin(T.name, [T.index(n) for n in over_]) & (k > 0.18)
        T.step = np.where(thin, np.clip(T.step + 1.2, 0, 8), T.step)
        T.put(k > 0.42, ramp, whole(np.clip(7.8 - 1.6 * v, 4.4, 9.0), 1))


def steam(T, x, y, tall, p=0, lean=0.35, ramp='ab_steam', light=0.0, seed=3):
    """A narrow plume from (x, y), `tall` rows high, leaning right: overlapping puffs that widen, wear thin and pale toward blue as they climb, each moving into the next one's place once in eight poses."""
    n = 7
    for i in range(n - 1, -1, -1):
        u = (i + p % 8 / 8) / n
        cx, cy, r = x + lean * tall * u ** 1.3, y - tall * u, 1.6 + 0.20 * tall * u
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.8 * r)) + 0.5 * (vn(XX, YY, 2.4, seed + i) - 0.5) + 0.3 * u
        own = -0.6 * (XX - cx) / r - 0.8 * (YY - cy) / r
        T.put(d < 0.95, ramp, whole(np.select([own > 0.3, own > -0.3], [8.4, 7.0], 5.4) - 2.4 * u + light, 1))


def glacier(T, left, right, top, seed=3):
    """A tongue of glacier ice coming down toward us between its edges, each a list of (column, row) points from far to near; a dark moraine along both and one down the middle; curved crevasses bow downhill."""
    a = np.interp(YY, [q[1] for q in left], [q[0] for q in left])
    b = np.interp(YY, [q[1] for q in right], [q[0] for q in right])
    on = (YY >= top) & (XX >= a) & (XX <= b)
    u = (XX - a) / np.maximum(b - a, 1)
    q = (YY - top) / (N - top)
    bow = YY - 5.0 * q * 4 * u * (1 - u)
    crack = (np.mod(bow, 2.0 + 3.0 * q) < 1) & (vn(XX / 2.2, bow, 2.2, seed) > 0.52)
    T.put(on, 'ab_ice', whole(8.6 - 2.2 * u - 3.4 * crack - 1.2 * (vn(XX, YY, 4.0, seed + 1) > 0.66), 1))
    edge = 0.07 + 0.05 * vn(YY, 0 * YY, 3.0, seed)
    T.put(on & ((u < edge) | (u > 1 - 1.5 * edge)), 'ab_moraine', whole(2.6 + 2.0 * (vn(XX, YY, 1.6, seed + 2) > 0.6), 1))
    T.put(on & (np.abs(u - 0.62) < 0.035) & (vn(YY, 0 * YY, 3.0, seed + 5) > 0.2), 'ab_moraine', 4.0)


def grass(T, on, p=0, base=5.0, gust=1.6, ramp='ab_grass', seed=2):
    """Prairie grass on the mask `on`, combed by the wind: streaks that lean right and grow longer toward us, and one broad ragged gust crossing once a loop, up to `gust` steps paler."""
    near = np.clip((YY - 30) / 34, 0, 1)
    long = 2.2 + 3.4 * near
    n = vn((XX + 0.9 * YY) / long, (YY - 0.35 * XX) * 1.0, 1.0, seed)
    at = np.mod(XX + 0.8 * YY + 14 * (vn(XX, YY, 9.0, seed + 1) - 0.5) - 96 * p / BEATS + 48, 96) - 48
    s = base + 1.3 * (n > 0.64) - 1.5 * (n < 0.30) + gust * np.exp(-(at / 13.0) ** 2) - 0.8 * near
    T.put(on, ramp, whole(np.clip(s, 1, 9.4), 2))


def field(T, on, top, ramp='ab_canola', base=6.0, seed=5):
    """A level crop in flower or ripe, canola or wheat: an even pale band at the horizon row `top`, then flat tufts that grow toward us, with darker gaps between the near ones."""
    q = np.clip((YY - top) / (N - top), 0.02, 1)
    size = 1.2 + 4.0 * q
    n = vn(XX / size * 1.0, (YY - top) / (0.45 * size), 1.0, seed)
    T.put(on, ramp, whole(base + 1.2 * (1 - q) + (1.3 * (n > 0.62) - 1.8 * (n < 0.22 * q + 0.10)) * np.clip(q * 5, 0.2, 1), 1))


def sunflower(T, x, y, big=True, turn=0):
    """A sunflower head seen a little from one side, 9 px or 5 px across, by hand: uneven petals round a dark heart set off the middle. The stem and its two leaves are drawn first."""
    for j in range(3, 18 if big else 9):
        T.dot(x + (j > 8), y + j, 'ab_poplar', 3.4)
    for dx, dy, s in ((-2, 9, 5), (-3, 8, 5), (-1, 10, 3), (3, 12, 4), (4, 11, 5), (2, 13, 3)) if big else ((-1, 6, 4), (2, 7, 5)):
        T.dot(x + dx, y + dy, 'ab_poplar', s)
    rows = ['..p.pP...', '.pPPpPPp.', 'pPPkkPPPp', '.PkkhkkPP', 'pPkhkkkPp', 'PPkkkkkp.', '.pPkkkPPp', '.PpPPpPp.', '...pP.p..'] if big else ['.pP.p', 'PPkkp', 'pPkkP', '.PPPP', 'p.Pp.']
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, dict(P=('ab_sunflower', 7.4), p=('ab_sunflower', 5.4), k=('ab_sunflower', 0.8), h=('ab_sunflower', 2.4)), flip=turn % 2 == 1)


def elevator(T, x, foot, wide=13, tall=26, paint='ab_barn_red', light=0.0):
    """A wooden grain elevator: a tall plain body, sloping shoulders, a narrower cupola under its own gable off the middle, a lit left wall and a shaded right one a third of the width, level boards and one door; no window, which is an eye, and no lettering."""
    top, eave, cup = foot - tall, foot - tall + 11, max(5, round(wide * 0.5))
    edge, a = x + round(wide * 0.66), x + round(wide * 0.2)                # where the shaded side starts; the cupola's left column
    b, mid = a + cup - 1, a + (cup - 1) / 2
    boards = 0.9 * ((YY % 3 == 0) & (vn(XX, YY, 3.0, 5) > 0.45))
    T.put((XX >= x) & (XX < x + wide) & (YY >= eave) & (YY <= foot), paint, whole(np.where(XX < edge, 6.0, 3.0) - boards + light, 1))
    u = np.clip((YY - top - 6) / (eave - top - 6), 0, 1)                    # the sloping shoulders, then the cupola and its gable
    T.put((YY >= top + 6) & (YY <= eave) & (XX >= a + (x - 1 - a) * u) & (XX <= b + (x + wide - b) * u), 'ab_timber', whole(np.where(XX < edge - 1, 6.4, 3.4) + light, 1))
    T.put((XX >= a) & (XX <= b) & (YY >= top + 2) & (YY < top + 7), paint, whole(np.where(XX < b - 1, 6.0, 3.0) + light, 1))
    T.put((YY >= top) & (YY < top + 3) & (np.abs(XX - mid) <= (YY - top + 0.6) * (cup / 2 + 1) / 2.6), 'ab_timber', whole(np.where(XX <= mid, 6.4, 3.4) + light, 1))
    T.put((XX >= x + 2) & (XX < x + 5) & (YY > foot - 5) & (YY <= foot), paint, 1.2 + light)


def boxcar(T, x, foot, long=22, paint='ab_boxcar', light=0.0):
    """A plain freight car, 9 rows high with its wheels: ribbed side, a sliding door off the middle, a pale roof edge, two pairs of dark wheels; no lettering."""
    side = (XX >= x) & (XX < x + long) & (YY > foot - 9) & (YY <= foot - 2)
    T.put(side, paint, whole(5.4 - 1.2 * (np.mod(XX - x, 3) == 2) - 1.0 * (YY == foot - 2) + light, 1))
    T.put((XX >= x + long // 2 - 4) & (XX < x + long // 2 + 2) & (YY > foot - 8) & (YY <= foot - 2), paint, 6.6 + light)
    T.put((XX >= x) & (XX < x + long) & (YY == foot - 8), paint, 7.8 + light)
    for c in (x + 2, x + 5, x + long - 7, x + long - 4):
        T.sprite(['KK', 'KK'], c, foot, dict(K=('ab_steel', 1.0)))


def towers(T, rows, foot, ramp='ab_tower', light=0.0, lit=0.3, seed=4):
    """City towers: rows of (left column, width, roof row), far ones first; a lit left face, a shaded right one, panes in unlike groups glowing in ab_lamp. lit: the share of panes with a light on."""
    for k, (x, w, top) in enumerate(rows):
        here = (XX >= x) & (XX < x + w) & (YY >= top) & (YY <= foot)
        T.put(here, ramp, whole(np.where(XX < x + w * 0.62, 4.6, 2.2) + 0.5 * (k % 3) + light, 1))
        for c in range(x + 1, x + w - 1, 2):
            for r in range(top + 2, foot - 1, 3):
                if float(_hash(float(c), float(r), seed + k)) < lit:
                    T.dot(c, r, 'ab_lamp', 8.0)


def meteor(T, x, y, long=9, light=1.0, ramp='ab_night'):
    """A shooting star falling to the left from (x, y): a slanting streak on the night's own ramp, its head the brightest, 1 px wide."""
    for i in range(long):
        T.dot(x - i, math.floor(y + 0.55 * i + 0.5), ramp, 5.4 + (4.4 * (i + 1) / long) * light)


PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}


PEOPLE_INK = [dict(h=('ab_fur', 1.0), s=('ab_skin', 7.0), z=('ab_skin', 5.6), c=('ab_yellow', 6.6), d=('ab_yellow', 4.6), t=('ab_denim', 2.6), q=('ab_denim', 1.8), u=('ab_white', 7.0)),
              dict(h=('ab_fur', 4.6), s=('ab_skin', 8.2), z=('ab_skin', 6.8), c=('ab_teal', 6.2), d=('ab_teal', 5.2), t=('ab_orange', 3.0), q=('ab_orange', 2.0), u=('ab_timber', 7.0)),
              dict(h=('ab_steel', 0.6), s=('ab_skin', 4.6), z=('ab_skin', 3.4), c=('ab_plum', 7.6), d=('ab_plum', 5.0), t=('ab_steel', 4.2), q=('ab_steel', 3.0), u=('ab_red', 5.0)),
              dict(h=('ab_timber', 4.4), s=('ab_skin', 7.6), z=('ab_skin', 6.2), c=('ab_red', 5.0), d=('ab_red', 3.4), t=('ab_timber', 4.0), q=('ab_timber', 3.0), u=('ab_steel', 2.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('ab_fur', 0.8 if skin[1] > 5 else 0.0), v=('ab_yellow', 4.6), **wear), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (5, 2.0), (10, 4.0), (16, 6.0)],
        shore=28,
        behind=((((-2, 20), (4, 12), (8, 7), (9, 7), (12, 12), (17, 20)), ((8.5, 7), (8, 12), (10, 20)), 0), (((44, 20), (48, 10), (50, 8), (52, 11), (56, 20)), ((50, 8), (49, 13), (51, 20)), 1)),
        peaks=(
            dict(outline_=((10, 27), (13, 17), (15, 12), (18, 7.5), (19, 7.5), (21, 12), (24, 17), (28, 27)), ridge=((18.5, 7), (18, 12), (20, 17), (19, 27)), seed=3,
                 spurs=((((20, 12), (22, 16), (24, 27), (21, 27), (21, 18)), 4.6), (((15, 14), (16, 19), (15, 27), (12, 27), (14, 19)), 5.2)), snow=((((16, 11), (18, 9), (18, 12), (16, 14)), 8.6),)),
            dict(outline_=((30, 27), (32, 16), (35, 10), (37.5, 6), (38.5, 6), (41, 12), (44, 18), (48, 27)), ridge=((38, 6), (38, 11), (36, 16), (38, 27)), seed=8, spurs=((((39, 11), (41, 16), (42, 27), (39, 27), (40, 18)), 4.8),)),
            dict(outline_=((50, 27), (53, 17), (56, 12), (58, 8.5), (59, 8.5), (61, 14), (67, 26)), ridge=((58.5, 8), (58, 13), (60, 18), (58, 27)), seed=6, spurs=((((60, 13), (62, 19), (62, 27), (60, 27)), 4.6),)),
            dict(outline_=((-8, 24), (-4, 12), (0, 6), (2, 3), (3, 3), (5, 8), (8, 15), (13, 27)), ridge=((2.5, 3), (2, 9), (4, 14), (3, 27)), seed=4,
                 spurs=((((5, 10), (7, 15), (9, 27), (6, 27), (6, 18)), 4.8), (((0, 9), (1, 14), (0, 27), (-3, 27), (-1, 15)), 5.0)), snow=((((4, 9), (6, 12), (5, 15), (4, 13)), 5.0),)),
            dict(outline_=((17, 27), (20, 17), (23, 9), (26, 4), (28, 0.5), (29, 0.5), (31, 5), (34, 12), (40, 27)), ridge=((28.5, 0), (28, 5), (26, 10), (29, 17), (27, 27)), seed=5, lit=7.4,
                 spurs=((((30, 7), (32, 13), (35, 27), (31, 27), (32, 19)), 5.0), (((23, 11), (25, 17), (24, 27), (21, 27), (22, 18)), 4.6), (((28, 12), (30, 19), (29, 27), (28, 27)), 1.6)),
                 snow=((((25, 6), (27, 4), (27, 8), (25, 10)), 8.8), (((30, 6), (32, 10), (31, 13)), 5.2))),
            dict(outline_=((37, 27), (40, 18), (43, 10), (46, 4), (47.5, 2.5), (48.5, 4), (51, 11), (58, 27)), ridge=((47.5, 2), (46, 8), (48, 14), (46, 27)), seed=7,
                 spurs=((((49, 8), (51, 14), (53, 27), (50, 27), (50, 18)), 4.8), (((42, 14), (44, 19), (43, 27), (40, 27)), 5.0)), snow=((((44, 9), (46, 6), (46, 10), (44, 12)), 8.6),)),
        ),
        ice=(((32, 12.4), (34.2, 14.4), (36, 14), (38, 17), (36.4, 18.4), (34.6, 17.4), (33.4, 19.4), (32, 16)), ((50.6, 12.4), (52, 15), (55, 15), (54.4, 18), (52.6, 17.2), (51.4, 19.4), (50.4, 16))),
        scree=(((15, 19), 9, 20, 27), ((36, 19), 30, 43, 27), ((54, 20), 49, 59, 27)),
        woods=(dict(line_=((0, 25), (6, 25), (12, 27), (18, 26.5), (24, 25), (30, 26.5), (40, 26), (46, 25), (52, 23), (58, 21), (63, 19)), tall=3.0),),
        dock=(((5.5, 64), (3.5, 48), (2, 37)), 36),
        mirror=((1, 0, 8, 4), (1, 12, 22, 4), (1, 26, 37, 4), (1, 41, 63, 3.6), (2, 3, 12, 5), (2, 20, 25, 7.4), (2, 29, 36, 4.6), (2, 46, 63, 4), (3, 22, 28, 7.4), (3, 31, 40, 4.6), (3, 49, 60, 4.4), (4, 26, 31, 4.8), (4, 42, 47, 7.4), (4, 52, 58, 4.8),
                (5, 20, 27, 7.2), (5, 33, 38, 5), (6, 43, 48, 5), (7, 25, 30, 7)),
        cloud=(((57, 4, 2.6), (61, 3, 3.4), (65, 4, 3.0)), 5),
        rock=((50, 58), (48, 52), (48.4, 48), (50, 45.6), (58, 45.4), (64, 46), (66, 58)),
        perch=((56.5, 47), (57, 43.6), (61, 43), (66, 43.4), (66, 47)),
        heap=((48, 64), (50, 58), (53, 54), (58, 51.5), (64, 51), (64, 64)),
        logs=((50, 50, 3, 0.30, 16, -0.4), (48, 55, 3, 0.18, 18, -0.2), (53, 56, 4, -0.24, 12, 0.0), (45, 59, 5, 0.10, 20, 0.2)),
        visitors=((50, 45, 'stand', 0), (56, 45, 'sit', 1)),
        paddlers=(33, 33, 12), fall=((6, 9), (8, 14), (10, 19), (11.5, 23), (12, 27)), splash=(12, 28), nods=(13, 15, 17, 19, 22),
        row=((2, 38.6, 16), (3, 42.2, 19.4), (4, 46.8, 24), (5, 52.2, 29.5), (6, 59, 36)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.2), (4, 2.0), (14, 2.4), (22, 4.0), (28, 6.0), (33, 7.5)],
    shore=37, cloud=None,
    behind=((((13, 34), (18, 28), (21, 26), (22, 26), (25, 30), (28, 35)), ((21.5, 26), (21, 30), (23, 36)), 0), (((36, 35), (39, 29), (41.5, 26.4), (42.5, 26.4), (45, 30), (49, 35)), ((42, 26), (41, 30), (43, 36)), 1)),
    peaks=(
        dict(outline_=((4, 36), (7, 22), (9.5, 15), (11, 13), (12, 13), (14, 19), (16, 25), (21, 36)), ridge=((11.5, 13), (11, 18), (13, 24), (12, 36)), seed=3, spurs=((((13, 18), (15, 24), (17, 36), (14, 36), (14, 26)), 4.8),)),
        dict(outline_=((21, 36), (24, 30), (27, 27), (29, 25.4), (30, 25.4), (32, 28.6), (35, 31), (39, 36)), ridge=((29.5, 25), (29, 29), (31, 32), (29, 36)), seed=5, lit=7.3, spurs=((((31, 28), (33, 31), (34, 36), (31, 36)), 5.0),), snow=((((26, 28), (29, 26), (28.6, 29), (26, 31)), 8.6),)),
        dict(outline_=((42, 36), (46, 27), (48.5, 19), (50.5, 14), (51.5, 14), (54, 20), (59, 36)), ridge=((51, 14), (50, 19), (52, 25), (50, 36)), seed=7, spurs=((((52, 19), (54, 25), (55, 36), (52, 36)), 4.8), (((47, 25), (48, 29), (46, 36), (44, 36)), 5.0))),
        dict(outline_=((-8, 24), (-4, 14), (0, 7), (2, 4), (3, 4), (5, 9), (8, 18), (12, 36)), ridge=((2.5, 4), (2, 10), (4, 16), (3, 36)), seed=4, spurs=((((5, 12), (7, 18), (9, 36), (6, 36), (6, 22)), 4.8), (((0, 11), (1, 17), (0, 36), (-3, 36)), 5.0))),
        dict(outline_=((52, 36), (54, 24), (57, 13), (59, 5), (60, 3), (61, 3), (63, 8), (70, 28)), ridge=((60.5, 3), (60, 9), (61.5, 15), (60, 24), (61, 36)), seed=5, lit=7.3, spurs=((((62, 10), (64, 16), (65, 36), (62, 36)), 4.8), (((56, 20), (58, 25), (57, 36), (54, 36)), 4.8)),
             snow=((((57, 13), (59, 8), (59.4, 12), (57.6, 16)), 8.6),)),
    ),
    ice=(((53, 22), (55, 24), (56.6, 24), (57, 27), (55.4, 26.6), (54, 29), (53, 26)),),
    scree=(((11, 28), 6, 15, 36), ((37, 31), 32, 41, 36)),
    woods=(dict(line_=((0, 34), (6, 34.5), (14, 36), (22, 35.5), (30, 36), (40, 35.5), (48, 34), (56, 32), (63, 29)), tall=2.6),),
    mirror=((1, 0, 8, 3.8), (1, 12, 24, 3.8), (1, 28, 37, 4), (1, 43, 63, 3.6), (2, 3, 11, 4.6), (2, 24, 30, 7.4), (2, 46, 63, 4), (3, 16, 21, 4.8), (3, 27, 32, 7.2), (3, 50, 58, 4.4), (5, 24, 30, 7)),
    dock=(((5, 64), (3, 52), (2, 44)), 43),
    rock=((50, 64), (48, 60), (49, 56), (51, 53.6), (58, 53.4), (64, 54), (66, 66)), perch=((56.5, 55), (57, 51.6), (61, 51), (66, 51.4), (66, 55)),
    heap=((46, 64), (49, 60), (53, 57), (58, 55.5), (64, 55), (64, 64)),
    logs=((51, 57, 3, 0.24, 14, -0.4), (54, 60, 3, -0.16, 12, 0.0), (47, 60, 4, 0.10, 18, 0.2)),
    visitors=((51, 53, 'stand', 0), (56, 53, 'sit', 1)),
    paddlers=(34, 41, 9), fall=((5, 13), (6, 18), (7, 23), (8.5, 30), (10, 36)), splash=(10, 37), nods=(12, 14, 16, 18, 21),
    row=((2, 46, 13), (3, 49, 16), (4, 52.4, 19.6), (5, 56.4, 24), (6, 61, 29)),
)


LAP = 76                                                                # the panel and the far canoe: it goes out at the right as it comes in at the left, never twice in the picture
NOD = (0.5, 1.0, 1.0, 0.6, 0.0, -0.5, -0.5, 0.0)                          # how a bow lifts and settles, pose by pose, as the ripple passes under it
SPLASH = 9                                                              # the pose at which the first stones reach the water


def rockfall(T, path, p, on=None, first=2, rock=('ab_lime', 'ab_range', 'ab_scree', 'ab_snow'), seed=6):
    """A little rockfall down the gully `path` of (column, row) points: four separate puffs of buff dust, unlike sizes, each bursting as the stone passes, swelling, drifting right and wearing into holes; each is shaded as its own ball. Keep gaps between them: a joined pale column is a waterfall. A dark stone runs ahead."""
    P_ = along(path, 8)
    here = np.isin(T.name, [T.index(n) for n in rock if n in T.names])
    if on is not None:
        here &= on
    for i, (at, big, dx) in enumerate(((0.04, 1.5, 0.0), (0.30, 2.1, -0.6), (0.58, 1.7, 0.8), (0.95, 2.7, 0.2))):
        age = p - first - 2 * i
        if 0 <= age < 10:
            x, y = P_[int(at * (len(P_) - 1))]
            r = big * (0.62 + 0.40 * math.sqrt(age))
            u, v = (XX - x - dx - 0.22 * age) / r, (YY - y + 0.16 * age) / (0.85 * r)
            d = np.hypot(u, v) + 0.35 * (vn(XX, YY, 1.7, seed + i) - 0.5) + 0.12 * max(0, age - 4) * (0.4 + 1.4 * vn(XX, YY, 1.6, seed + 20 + i))
            own = -0.6 * u - 0.8 * v
            T.put(here & (d < 1.0), 'ab_bone', np.select([own > 0.30, own > -0.30], [8.8, 7.4], 5.4) - 0.08 * age)
    n = p - first
    if 0 <= n < 7:
        x, y = P_[int(min(1, (n + 1) / 7) * (len(P_) - 1))]
        T.dot(x, y + 1, 'ab_shade', 0.8)


def ripple(T, at, p, first=SPLASH, speed=4.2, flat=0.5, last=17, ramp='ab_lake'):
    """One light ring spreading over the lake from the place `at` on the far shore, weaker as it grows: a pale crest and a darker row behind it, on the lake's own ramp only."""
    n = p - first
    if not 0 <= n < last:
        return
    r = 2.0 + speed * n
    d = np.hypot(XX - at[0], (YY - at[1]) / flat) + 1.6 * (vn(XX, YY, 5.0, 9) - 0.5)
    wide = 1.6 + 0.05 * r
    much = 1 - 0.7 * n / last
    here = (T.name == T.index(ramp)) & (vn(XX / 1.6, YY, 2.0, 11) > 0.30 + 0.28 * n / last)
    T.step = np.where(here & (np.abs(d - r) < wide), np.clip(T.step + whole(1.5 * much, 2), 0, 9), np.where(here & (np.abs(d - r + 2 * wide) < wide * 0.8), T.step - 0.5, T.step))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='ab_day')
    if P['cloud']:
        cloud(T, *P['cloud'])
    for q, ridge, s in P['behind']:
        peak(T, q, ridge, P['shore'] - 1, lit=7.4, dark=3.4, beds=0.5, ramp='ab_range', seed=s)
    for q in P['peaks']:
        peak(T, foot=P['shore'] - 1, **q)
    for pts in P['ice']:
        hanging_ice(T, pts)
    for apex, a, b, foot in P['scree']:
        scree(T, apex, a, b, foot)
    uncross(T)                                                         # the mountains stand still, so this is safe here
    rockfall(T, P['fall'], p, on=None if art else (YY > 28) | (XX < 9))
    for q in P['woods']:
        trees(T, foot=P['shore'] - 1, **q)
    lake(T, P['shore'])
    bands(T, P['shore'], P['mirror'])
    ripple(T, P['splash'], p)
    x, y, long = P['paddlers']
    x = (x + 12 + int(round(p * LAP / BEATS))) % LAP - 12
    for i in range(5):                                                 # its wake
        T.dot(x - 2 - 2 * i, y + (i % 2), 'ab_lake', 7.4 - 0.4 * i)
    far_canoe(T, x, y, long, p)
    dock(T, *P['dock'])
    for (x, y, long), at in zip(P['row'], P['nods']):
        canoe(T, x, y, long, nod=long / 24 * NOD[p - at] if 0 <= p - at < len(NOD) else 0.0)
    boulder(T, P['rock'], light=-0.8)
    boulder(T, P['perch'], light=-0.4, seed=5)
    for x, y, pose, look in P['visitors']:
        visitor(T, x, y, 'point' if pose == 'stand' and 5 <= p < 19 else pose, look)
    T.put(poly(P['heap'], 1.5 * (vn(XX, YY, 2.0, 7) - 0.5)), 'ab_drift', 0.4)
    for i, (x, y, thick, slope, long, light) in enumerate(P['logs']):
        log(T, x, y, thick, slope, long, light, seed=i + 1)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mountain lake')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('ab_')}
    skies = {'morning': [(y, pk.shade('ab_day', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
