"""narwhal-sound: a pod of narwhals at the surface of a calm ice-blue sound in low amber sun, the opener of the Nunavut series on a 64x64 LED panel.

The picture. A wide, calm sound on an August evening, the sun low and far out on the left. Six narwhals are at the surface, all going left. A bull in the middle lifts his head and his long straight tusk clear of the water at a slant; a smaller
bull farther out holds his lower. A cow's long back rolls in front, her small grey calf beside her; one back rolls far off on the left, and on the right a tail is going under. The tusks are pale gold against blue water. Behind stands the front
of a glacier between two dark headlands, warm where its faces turn to the sun and blue in the splits, with the ice cap climbing away behind it; it meets the sea on one level row. A few small pans of ice float about. Far off a small open boat with
two people in life jackets has stopped to watch. The place is invented from what such sounds have in common.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The pod rests. Then the animals roll under one after another, the bull last but one, and their rings spread and fade until the sound is still. They rise again where they
were, each with a small soft blow, and the bull lifts his tusk into the light and holds it, which is where the loop began.

The face. The glacier is low, the tall headland stands to the right of the clock, and the clock has plain sky. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep sound blue and a date in tundra wine, dark on pale. Dusk and night: TEXT_LIGHT, a clock in cotton white and a date in low-sun amber, light on dark. SAFE gives the lowest step of each ramp that may lie
behind the dark pair, SAFE_LIGHT the highest behind the light pair, None where no step may; both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the left and low (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); uncross (breaks small plus shapes, for still parts only); inks (a sprite's legend);
- sky, cloud, along, curve, vn, ease, whole, colours, beat;
- sound (calm water), dashes (light on it), ice_front, headland, pan, ring, breath, boat, narwhal;
- only tested in still scenes: aurora, house, berg, tundra, cotton, river, water, glow, gleams, line, milky_way, steam, boulder, person."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'narwhal-sound'
FRAMES, SPEED = 48, 200
META = {"title": "Narwhals", "category": "nature",
        "description": "A pod of narwhals surfaces in a calm sound in Nunavut, long tusks catching the low sun below a front of blue and amber ice, as a small boat waits far off. #nunavut #narwhal #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')
# the series' light pair, for dusk and night: a clock in cotton white and a date in low-sun amber
TEXT_LIGHT = ('#F6FAFF', '#FFD084')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'nu_day': 1.0, 'nu_evening': 1.8, 'nu_dusk': 6.9, 'nu_night': 7.6, 'nu_aurora': 5.2, 'nu_cloud': 0.4, 'nu_grey': 3.9, 'nu_mist': 2.3, 'nu_sound': 4.6, 'nu_deep': 6.1, 'nu_sea': 5.5,
    'nu_glass': 4.9, 'nu_river': 3.8, 'nu_night_water': 7.1, 'nu_ice': 2.6, 'nu_blue_ice': 4.0, 'nu_foot': 3.8, 'nu_cap': 1.4, 'nu_granite': 7.4, 'nu_cliff': 6.5, 'nu_gravel': 5.2,
    'nu_mud': 5.9, 'nu_tundra': 5.4, 'nu_scarlet': 6.9, 'nu_gold': 3.8, 'nu_rust': 6.2, 'nu_cotton': 1.4, 'nu_berry': 6.4, 'nu_saxifrage': 6.4, 'nu_house_red': 6.9, 'nu_house_yellow': 3.5,
    'nu_house_blue': 5.6, 'nu_house_green': 5.2, 'nu_white': 1.8, 'nu_steel': 6.8, 'nu_window': 5.3, 'nu_wood': 5.5, 'nu_canvas': 3.3, 'nu_char': 4.9, 'nu_narwhal': 6.2, 'nu_ivory': 3.3,
    'nu_bear': 2.1, 'nu_walrus': 6.0, 'nu_fur': 6.5, 'nu_bird': 6.1, 'nu_skin': 5.5, 'nu_hair': 7.8, 'nu_orange': 4.8, 'nu_teal': 4.4, 'nu_plum': 5.8, 'nu_denim': 5.8}
SAFE_LIGHT = {
    'nu_day': None, 'nu_evening': None, 'nu_dusk': 3.6, 'nu_night': 5.8, 'nu_aurora': 2.9, 'nu_cloud': None, 'nu_grey': 0.8, 'nu_mist': None, 'nu_sound': 2.3, 'nu_deep': 3.5, 'nu_sea': 2.7,
    'nu_glass': 2.2, 'nu_river': 1.0, 'nu_night_water': 4.3, 'nu_ice': 0.1, 'nu_blue_ice': 1.3, 'nu_foot': 1.0, 'nu_cap': None, 'nu_granite': 4.3, 'nu_cliff': 3.6, 'nu_gravel': 1.9,
    'nu_mud': 2.9, 'nu_tundra': 2.1, 'nu_scarlet': 3.4, 'nu_gold': 1.5, 'nu_rust': 3.3, 'nu_cotton': None, 'nu_berry': 4.0, 'nu_saxifrage': 3.4, 'nu_house_red': 3.4, 'nu_house_yellow': 1.2,
    'nu_house_blue': 2.8, 'nu_house_green': 2.3, 'nu_white': None, 'nu_steel': 4.5, 'nu_window': 3.1, 'nu_wood': 2.8, 'nu_canvas': 0.6, 'nu_char': 2.0, 'nu_narwhal': 3.7, 'nu_ivory': 1.0,
    'nu_bear': None, 'nu_walrus': 3.2, 'nu_fur': 3.9, 'nu_bird': 4.5, 'nu_skin': 2.8, 'nu_hair': 5.9, 'nu_orange': 2.0, 'nu_teal': 1.7, 'nu_plum': 3.3, 'nu_denim': 3.0}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # amber evening: periwinkle blue (0-1), lilac (2-3), rose (4-5), amber (6-7), gold (8-9), pale gold (10)
    'nu_evening': pk.make_ramp(['#5A82CC', '#9A98D4', '#E0A4B8', '#FFB27C', '#FFCB70', '#FFEFB4']),
    # blue hour: night blue (0-1), royal blue (2-4), periwinkle (5-6), lilac rose (7-8), amber ember (9-10)
    'nu_dusk': pk.make_ramp(['#0B1C50', '#183A86', '#3A62B4', '#7E88CC', '#CFA0BE', '#FFC08C']),
    # first dark night: ink (0-1), deep blue (2-4), steel blue (5-6), pale blue (7-8), star cream (9-10)
    'nu_night': pk.make_ramp(['#050C2A', '#0A1E4C', '#163C74', '#3A619E', '#98AAD4', '#FFF6E2']),
    # aurora over that night: the night's own blue (0-1), blue green (2-3), green (4-6), pale green (7-8), green white (9-10)
    'nu_aurora': pk.make_ramp(['#0A1E4C', '#0E4A66', '#128A78', '#34C886', '#98F0AC', '#EEFFDC']),
    # white cloud in low sun: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'nu_cloud': pk.make_ramp(['#7896CE', '#A6B4DE', '#D4CCE0', '#F6DED2', '#FFF2DC', '#FFFFF8']),
    # grey cloud, fog and drizzle: slate blue (0-2), blue grey (3-5), silver (6-7), pearl (8-10)
    'nu_grey': pk.make_ramp(['#3C4C78', '#62749E', '#8E9EBE', '#B8C2D4', '#DCDEE2', '#F6F0E6']),
    # a whale's breath, spray, waterfall mist: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nu_mist': pk.make_ramp(['#3E6AA8', '#6E98C8', '#A4C2E0', '#D4DCE8', '#FBEBD2', '#FFFCF0']),
    # ---- water
    # ice-blue sound in low sun: deep blue (0-1), blue (2-3), ice blue (4-5), pale lilac (6), apricot (7-8), gold shine (9-10)
    'nu_sound': pk.make_ramp(['#0D2C62', '#1B5592', '#4A92C4', '#A9C6DC', '#F8CFA0', '#FFE9A8']),
    # deep blue open sea: ink blue (0-1), deep blue (2-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'nu_deep': pk.make_ramp(['#08204E', '#0E3C7C', '#2068AC', '#5C9ED0', '#AED4E8', '#FFF2D4']),
    # grey-green sea, tidal shallows: ink teal (0-1), sea green (2-4), grey green (5-6), pale (7-8), shine (9-10)
    'nu_sea': pk.make_ramp(['#0C2E4A', '#1C5462', '#3F8482', '#80B2A6', '#C6DACA', '#FFF2D6']),
    # a lake like glass, holding a low-sun sky: navy (0-1), blue (2-3), periwinkle (4-5), rose (6-7), gold (8-9), pale gold (10)
    'nu_glass': pk.make_ramp(['#12285E', '#2A5698', '#6C8CC8', '#C8A6C4', '#FBC69C', '#FFEDBA']),
    # milky glacial river: slate teal (0-1), glacier green (2-4), milky jade (5-6), pale jade (7-8), shine (9-10)
    'nu_river': pk.make_ramp(['#1E4A6C', '#3C7A90', '#70AAB0', '#A8CCC8', '#D8E6DA', '#FFF8E4']),
    # water under blue hour and night: ink (0-1), night blue (2-4), steel (5-6), lilac (7-8), lamp gold (9-10)
    'nu_night_water': pk.make_ramp(['#071436', '#0F2E62', '#2A5690', '#6C84B8', '#DCA890', '#FFDC94']),
    # ---- ice and snow
    # ice in low sun: glacier blue (0-1), clear blue (2-3), pale blue (4-5), lilac rose (6), amber cream (7-8), warm white (9-10)
    'nu_ice': pk.make_ramp(['#1C5AA0', '#4894D0', '#94C6E8', '#D6D0E0', '#FFDAB2', '#FFF8E4']),
    # ice wholly in shade, a blue berg: cobalt (0-1), blue (2-3), aqua blue (4-5), pale aqua (6-7), cold white (8-10)
    'nu_blue_ice': pk.make_ramp(['#103C88', '#1E6CB8', '#4AA4D8', '#8CCEE8', '#CDEAF2', '#FAFFFA']),
    # the drowned foot of ice: deep teal (0-1), teal (2-4), pale green (5-7), mint (8-10)
    'nu_foot': pk.make_ramp(['#0E4A74', '#1A7C94', '#42B0AC', '#86D6C0', '#C4F0D6', '#F2FFEE']),
    # ice cap and old snow: blue shade (0-2), pale blue (3-5), lilac pearl (6), cream (7-8), white (9-10)
    'nu_cap': pk.make_ramp(['#4C7CC4', '#80ACE0', '#B4D0F0', '#E2DFEA', '#FFEFD8', '#FFFFF6']),
    # ---- rock and shore
    # dark headland rock and granite: ink blue (0-1), slate violet (2-3), plum grey (4-5), rose brown (6-7), amber edge (8-10)
    'nu_granite': pk.make_ramp(['#141B42', '#30345E', '#585478', '#8E7680', '#CCA084', '#FFDCA6']),
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # tidal mud, wet: slate (0-1), brown violet (2-3), taupe (4-5), silver sheen (6-7), peach shine (8-10)
    'nu_mud': pk.make_ramp(['#2A2C54', '#4E4866', '#7C6C7A', '#A89AA2', '#DABFAC', '#FFE6BE']),
    # ---- tundra
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in scarlet, bearberry: wine violet (0-1), crimson (2-3), scarlet (4-6), coral (7-8), pale (9-10)
    'nu_scarlet': pk.make_ramp(['#3A1644', '#7C1C44', '#C42C3C', '#EE5A40', '#FF9C6C', '#FFDCB0']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # tundra in rust, lichen, iron stone: plum (0-1), brown red (2-3), rust (4-5), orange (6-7), peach (8-10)
    'nu_rust': pk.make_ramp(['#30183E', '#6A3042', '#A85038', '#DA8044', '#F8B880', '#FFE6C2']),
    # cotton grass heads, white fur: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white (9-10)
    'nu_cotton': pk.make_ramp(['#5C7CBC', '#94A8D6', '#CCCEE6', '#F4E6DE', '#FFF6E4', '#FFFFFA']),
    # blueberries and their leaves' shade: ink violet (0-1), indigo (2-3), blue (4-5), dusty blue (6-8), bloom (9-10)
    'nu_berry': pk.make_ramp(['#161446', '#2A2A7C', '#4452B0', '#7C8CD6', '#BCC6EE', '#F2F4FA']),
    # purple saxifrage: ink violet (0-1), purple (2-3), magenta violet (4-5), orchid (6-7), pink (8-10)
    'nu_saxifrage': pk.make_ramp(['#2C1456', '#641E86', '#A634AC', '#DC68C4', '#F8AEDC', '#FFE8F2']),
    # ---- what people build; shade side 2.5 to 3.5, sunny side 6 to 7
    # red house paint: plum (0-1), deep red (2-3), red (4-5), warm red (6-7), coral edge (8-10)
    'nu_house_red': pk.make_ramp(['#3A1242', '#7E1C40', '#C42E38', '#EC5840', '#FF9A70', '#FFE0BC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # blue house paint: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'nu_house_blue': pk.make_ramp(['#12205C', '#20469A', '#3A78CC', '#70AAE4', '#B4D8F2', '#FFF4DC']),
    # green house paint: ink green (0-1), deep green (2-3), green (4-5), fresh green (6-7), pale (8-10)
    'nu_house_green': pk.make_ramp(['#0E2E50', '#14605C', '#2C9268', '#72BE7C', '#C0E09A', '#FFF8C8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # lit windows, lamps, and what stands in their light: night violet (0-1), plum (2-3), brick (4), orange (5-6), honey (7-8), cream (9-10)
    'nu_window': pk.make_ramp(['#1A2260', '#5A2E68', '#B8544E', '#FF9C42', '#FFD674', '#FFF8DA']),
    # weathered wood, racks, planks, crates: plum (0-1), brown violet (2-3), driftwood (4-5), honey grey (6-7), cream (8-10)
    'nu_wood': pk.make_ramp(['#2A1C48', '#5C4058', '#927062', '#C8A07A', '#F0D0A0', '#FFF2D4']),
    # canvas tent, sailcloth: violet shade (0-1), mauve (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'nu_canvas': pk.make_ramp(['#4A4678', '#867A9A', '#C0A69C', '#EAD0A6', '#FFECC6', '#FFFBEC']),
    # arctic char, split and drying: wine (0-1), red (2-3), orange (4-6), salmon (7-8), pale (9-10)
    'nu_char': pk.make_ramp(['#541A40', '#A83234', '#EC6230', '#FF8E4E', '#FFC094', '#FFEBD6']),
    # ---- animals
    # narwhal, mottled: ink blue (0-1), slate (2-3), grey (4-5), pearl grey (6-7), buff in the sun (8-9), cream (10)
    'nu_narwhal': pk.make_ramp(['#10183E', '#29365E', '#566182', '#94979E', '#E2C8A0', '#FFF2D2']),
    # tusk ivory, pale horn, antler: violet brown (0-1), brown gold (2-3), gold (4-6), pale gold (7-8), ivory (9-10)
    'nu_ivory': pk.make_ramp(['#4A3A60', '#96704E', '#DCA850', '#FFD678', '#FFEFB4', '#FFFDEC']),
    # polar bear: blue shade (0-2), lilac (3-4), warm pearl (5), butter (6-7), cream (8-10)
    'nu_bear': pk.make_ramp(['#566EAE', '#8E98CA', '#C8BCD0', '#F2DABA', '#FFEFD0', '#FFFEF4']),
    # walrus hide: plum (0-1), brown (2-3), cinnamon (4-5), rose tan (6-7), pale (8-10)
    'nu_walrus': pk.make_ramp(['#2E1A44', '#63384E', '#9A5C50', '#CC8C6C', '#F0C09A', '#FFE8CC']),
    # caribou, dog, brown fur and wood bark: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'nu_fur': pk.make_ramp(['#1E1436', '#4A2E42', '#7E5446', '#B4845E', '#E6BE90', '#FFF0D4']),
    # black-and-white seabirds, and a raven (0-4 only): ink (0-1), blue black (2-3), slate (4-5), silver (6-7), white (8-10)
    'nu_bird': pk.make_ramp(['#080C26', '#182044', '#3C4870', '#8A98BC', '#DCE0EA', '#FFFDF4']),
    # ---- people
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
})
FINE = ('nu_day', 'nu_evening', 'nu_dusk', 'nu_night', 'nu_aurora')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.96, -0.28)                  # toward the sun on the panel (right, down): far out on the left and low, off the panel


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

def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='nu_cloud', sun=-1, seed=3):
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


# ---- ice, rock and water of the sound

def sound(T, rows, ramp='nu_sound', seed=4, on=None):
    """Calm water: rows of (first row, step), each a level band whose edge is broken into long pieces; far bands thin, near ones deep."""
    ys, ss = zip(*rows)
    at = YY + 1.5 * (vn(XX / 7.0, YY * 1.3, 1.0, seed) - 0.5) * np.clip((YY - ys[0]) / 8, 0, 1)
    s = np.interp(at, ys, ss)
    n = vn(XX / 8.0, YY * 1.1, 1.0, seed + 1)
    T.put((YY >= ys[0]) if on is None else on, ramp, whole(s + 0.5 * (n > 0.76) - 0.5 * (n < 0.2), 2))


def dashes(T, pieces, ramps=('nu_sound',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def ice_front(T, crest, foot, shelf, upper, lower, clefts=(), light=0.0, ramp='nu_ice', seed=3):
    """The front of a glacier in low sun. crest: its broken top as (column, row) points; foot: the one level row it stands on; shelf: a broken line across it, (column, row) points, where the ice has split; upper and lower: the blocks above and
    below that line, from left to right, each (first column at its top, at its foot, step): unlike widths, leaning, left faces warm and right ones blue, never one edge running down through both. clefts: (points, step), short blue cracks. The
    last row is deep blue, worn back by the sea."""
    top = np.floor(np.interp(XX, *zip(*crest)) + 0.5)
    split = np.floor(np.interp(XX, *zip(*shelf)) + 0.5)
    on = (YY >= top) & (YY <= foot) & (XX >= crest[0][0]) & (XX <= crest[-1][0])
    s = np.full((N, N), 5.0)
    for blocks, a, b in ((upper, top, split), (lower, split, foot + 0 * top)):
        u = np.clip((YY - a) / np.maximum(b - a, 1), 0, 1)
        for c, d, step in blocks:
            s = np.where((YY >= a) & (XX >= np.floor(c + (d - c) * u + 0.5)), step, s)
    s = s - 0.9 * (vn(XX, YY * 1.4, 1.8, seed) > 0.72) - 1.0 * (foot - YY < 3) + 1.0 * (YY == top) - 1.4 * ((YY == split) & (vn(XX, 0 * YY, 2.4, seed + 2) > 0.36))
    T.put(on, ramp, whole(s + light, 1))
    for pts, step in clefts:
        for x, y in along(pts, 8):
            x, y = math.floor(x + 0.5), math.floor(y + 0.5)
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                T.dot(x, y, ramp, step)
    T.put(on & (YY == foot) & (vn(XX, 0 * YY, 2.2, seed + 4) > 0.2), ramp, 1.0)


def headland(T, outline_, faces, foot, dark=1.8, beds=0.8, dip=0.10, light=0.0, ramp='nu_granite', snow=(), seed=5):
    """A dark rock headland: its outline as (column, row) points along the crest, standing on the level row `foot`; faces: (polygon, step), hand-laid lit faces and deep clefts; level beds, dipping `dip` rows a column, run through them
    as broken lines; snow: (path of (column, row) points, step), old snow in a gully, 1 to 2 px wide; let it slant, since an upright bar is a window."""
    jog = np.round(1.2 * (vn(XX * 0, YY, 1.5, seed) - 0.5))
    on = poly(list(outline_) + [(outline_[-1][0], foot + 1), (outline_[0][0], foot + 1)], jog) & (YY <= foot)
    T.put(on, ramp, dark + light)
    for pts, step in faces:
        T.put(on & poly(pts, jog), ramp, step + light)
    at = np.mod(np.floor(YY + dip * XX + seed), 4)
    run = vn(XX, YY * 3.0, 2.8, seed)
    s = T.step - beds * ((at == 1) & (run > 0.42)) + 0.8 * beds * ((at == 2) & (run > 0.58))
    T.step = np.where(on, np.clip(s, 0.4, 10), T.step)
    for pts, step in snow:
        for i, (x, y) in enumerate(along(pts, 8)):
            for c in range(2 if i % 16 > 9 else 1):
                T.dot(math.floor(x + 0.5) + c, math.floor(y + 0.5), 'nu_cap', step - c)

# loose ice pans: W lit top, w softer top, b blue side, d dark water under it, g the pale green foot
PANS = {'big': ['..wWWWw...', 'wWWWWWWWwb', '.bbbbbbbb.', '..ggg.gg..'], 'mid': ['.wWWw..', 'wWWWWwb', '.bbbbb.', '..gg...'], 'small': ['.WWw.', 'wWWbb', '.ggg.'], 'bit': ['wWb', '.g.']}


def pan(T, x, foot, size, flip=False, light=0.0):
    """A small loose ice pan, its foot under water on the row `foot`."""
    T.sprite(PANS[size], x, foot, dict(W=('nu_ice', 9.0), w=('nu_ice', 7.4), b=('nu_ice', 2.6), g=('nu_foot', 4.4)), flip=flip, light=light)


# ---- the pod. Each sprite is the whole animal as far as it ever shows; sinking moves it down behind the level water.

def skin(light=0.0, tusk=0.0):
    return inks('nu_narwhal', light, T=('nu_ivory', 8.2 + tusk), t=('nu_ivory', 6.0 + tusk))


NARWHALS = {
    # a bull lifting his head and tusk clear of the water, going left: a round brow above the tusk, a pale cheek and throat, one dark eye
    'bull': [
        'TT........................',
        '..TT.........onm..........',
        '....TT.....pnnmmll........',
        '......TT..qpnmmllml.......',
        '........TTrqommnlmlll.....',
        '..........srpjommnlmllk...',
        '..........ssrqponnmmllk...',
        '...........ssrqqommnnmllk.',
        '............ssrrqponommllk'],
    'bull mid': [
        'TT....................',
        '..TT......onml........',
        '....TT..pnmmlll.......',
        '......TTrommlmllk.....',
        '........srjomnmlllk...',
        '........ssrqonnmllk...',
        '.........ssrqpoonmllk.',
        '..........ssrqqponmllk'],
    'bull far': [
        'TTT.............',
        '...TTT.onm......',
        '......qpnmlk....',
        '......rqonmllk..',
        '.......rqpommllk'],
    # the long low back of a cow rolling forward: a blunt head, a low ridge and no fin, a long slope to the tail
    'back': [
        '.........mmllkk.........',
        '....ponmnmmlmnmllk......',
        '..rqonmnpnmlnomlmmllkk..',
        'srrqpnpqonmpoonmonmmllkk'],
    'back mid': [
        '......nmllkk......',
        '...ponmnmlnmllk...',
        'rqponmonpmmommllkk'],
    'back far': [
        '..pnmllk...',
        'rqpommnllkk'],
    'calf': [
        '..pponn...',
        '.qplpoonn.',
        'rqqpppoonnm'],
    'calf mid': [
        '.qponn..',
        'rqlpoonnm'],
    # a tail going under: two unlike flukes with a curved trailing edge, on a thick stem
    'flukes': [
        '.qo.......nm..',
        'qponn...nnmml.',
        '.rpnnmonmmmllk',
        '...qpnmmll...k',
        '.....qnml.....',
        '.....qnmlk....',
        '....rqnmllk...'],
}


def narwhal(T, kind, x, water, sunk=0, light=0.0, flip=False):
    """One animal of NARWHALS with its left column at x, cut off level by the water: `water` is the last row that shows. sunk: rows it has gone under."""
    rows = NARWHALS[kind]
    show = len(rows) - sunk
    if show > 0:
        ink = skin(light)
        if show < {'bull': 5, 'bull mid': 4, 'bull far': 3}.get(kind, 0):
            del ink['T']                                                   # the tusk goes under with the head: never a tusk alone on the water
        T.sprite(rows[:show], x, water, ink, flip=flip)
    return max(show, 0)


def ring(T, x, y, half, much=1.0, flat=0.26, ramp='nu_sound', seed=2, gap=0.34):
    """One level ripple round an animal at the waterline (x, y): a pale broken ellipse `half` px to each side, its near arc brighter, a darker one just inside; much: its strength, 0 to 1."""
    if much <= 0 or half < 1:
        return
    for k, (lift, r) in enumerate(((1.6, half), (-0.8, half - 2.0))):
        for c in range(int(x - r), int(x + r) + 2):
            v = 1 - ((c - x) / max(r, 0.1)) ** 2
            if v < 0:
                continue
            for side in (-1, 1):
                q = math.floor(y + side * r * flat * math.sqrt(v) + 0.5)
                if 0 <= c < N and 0 <= q < N and T.names[T.name[q, c]] == ramp and float(vn(c / 2.2, 3.0 * side + k, 1.0, seed)) > gap:
                    T.step[q, c] = np.clip(T.step[q, c] + whole(lift * much * (1.0 if side > 0 else 0.6), 2), 0.5, 8.0)

# a whale's breath, age by age: one soft bushy puff that leans and drifts to the right, then wears into holes; W thick, w thin
BREATH = (['.wW', 'wW.'], ['.wWWw', 'wWWWw', '.WWw.', '.W...'], ['..wWWw.', '.wWWWWw', '.WWWWw.', '..WWw..', '..w....'], ['...wW.w.', '..wWWw.w', '..w.Ww..', '...w....'], ['....w.w.', '..w..w..'])


def breath(T, x, foot, age, small=False):
    """The small soft blow of an animal whose blowhole is in the column x, its lowest row on `foot`, one clear row above the back. age: 0 to 4; small: a calf's."""
    if small and 0 < age < 4:
        age = 0 if age == 1 else 3 + age // 2
    if 0 <= age < len(BREATH):
        rows = BREATH[age]
        T.sprite(rows, x - 1 + (age > 0) * (age - 2), foot - (age > 1) - (age > 2), dict(W=('nu_mist', 5.4 - 0.6 * age), w=('nu_mist', 3.6 - 0.4 * age)))


# ---- the boat

def boat(T, x, keel, light=0.0, flip=False):
    """A small open boat, stopped, 9 px long, far off: two people in plain jackets and life jackets sitting in it, one turned to the other; a high bow on the right, a low stern."""
    T.sprite(['..h...H..', '..n...f..', '.oo..yy.B', 'Bov..yYBB', 'BBBBBBBBb', '.bbbbbbb.'], x, keel, dict(h=('nu_hair', 0.6), H=('nu_teal', 4.6), n=('nu_skin', 5.6), f=('nu_skin', 6.6), o=('nu_orange', 5.4), v=('nu_orange', 3.6), y=('nu_house_yellow', 6.4),
             Y=('nu_house_yellow', 4.6), B=('nu_white', 7.6), b=('nu_steel', 3.0)), light=light, flip=flip)
    for i in range(1, 8):
        T.dot(x + i, keel + 1, 'nu_sound', 2.0)


# ---- for the other designs of the series (not in this picture, tested only in still scenes)

def aurora(T, veils, p=0, ramp='nu_aurora', sky_='nu_night', seed=6):
    """Northern lights over a night sky. veils: (hem as (column, row) points, rows it reaches up, strength in steps): each a soft curtain, brightest just above its ragged hem and fading upward in uneven rays; the brightness walks slowly along it,
    once a loop. Only sky pixels take it."""
    for k, (hem, tall, much) in enumerate(veils):
        x0, x1 = hem[0][0], hem[-1][0]
        low = curve(hem, np.clip(XX, x0, x1)) + 1.2 * (vn(XX, 0 * XX, 2.6, seed + k) - 0.5)
        up = (low - YY) / (tall * (0.65 + 0.7 * vn(XX, 0 * XX, 3.4, seed + 9 + k)))
        ray = 0.72 + 0.5 * (vn(XX, 0 * XX, 2.0, seed + 3 + k) - 0.5) + 0.22 * np.sin(2 * math.pi * (XX / 40.0 - p / BEATS) + k)
        ends = np.clip(np.minimum(XX - x0, x1 - XX) / 8.0, 0, 1)
        s = much * ray * ends * np.where(up < 0, np.clip(1 + (YY * 0 + low - YY) / 2.2, 0, 1), np.clip(1 - up, 0, 1) ** 1.3)
        here = np.isin(T.name, [T.index(sky_), T.index(ramp)]) & (s > 0.6)
        old = np.where(T.name == T.index(ramp), T.step, 0.0)
        T.put(here, ramp, np.clip(np.maximum(old, 0) * 0.5 + 0.8 + s, 0, 8.6))


def house(T, x, foot, wide=9, tall=6, side=4, paint='nu_house_red', light=0.0, lit=False, legs=2):
    """A plain boxy northern house on short legs over bare rock: a sunny front on the left, a shaded side on the right, a low roof jutting 1 px, one window and a door a step out of line, never two panes side by side; lit: a light on."""
    top = foot - legs - tall + 1
    T.put((XX >= x) & (XX < x + wide) & (YY >= top) & (YY <= foot - legs), paint, whole(6.2 - 0.9 * (YY == foot - legs) + light, 1))
    T.put((XX >= x + wide) & (XX < x + wide + side) & (YY >= top) & (YY <= foot - legs), paint, 2.8 + light)
    T.put((XX >= x - 1) & (XX <= x + wide + side) & (YY == top - 1), 'nu_steel', np.where(XX < x + wide, 7.0, 4.0) + light)
    T.put((XX >= x + 1) & (XX < x + wide + side) & (YY == top - 2), 'nu_steel', 5.4 + light)
    for c in range(x, x + wide + side, 4):
        T.put((XX == c) & (YY > foot - legs) & (YY <= foot), 'nu_steel', 1.6)
    pane = ('nu_window', 8.2) if lit else ('nu_steel', 3.4)
    for c, r in ((x + 1, top + 1), (x + 2, top + 1), (x + 3, top + 1), (x + 1, top + 2), (x + 2, top + 2), (x + 3, top + 2)):
        T.dot(c, r, *pane)
    T.put((XX >= x + wide - 3) & (XX < x + wide - 1) & (YY > foot - legs - 4) & (YY <= foot - legs), 'nu_white', 6.6 + light)


def berg(T, outline_, planes, water, light=0.0, ramp='nu_ice', foot=3):
    """An iceberg standing on the level row `water`: its outline as (column, row) corners; planes: (polygon, step) laid by hand, warm ones on the left, blue ones on the right; a dark waterline and a pale green foot, `foot` rows under water."""
    on = poly(list(outline_) + [(outline_[-1][0], water + 1), (outline_[0][0], water + 1)]) & (YY <= water)
    T.put(on, ramp, 4.2 + light)
    for pts, step in planes:
        T.put(on & poly(pts), ramp, step + light)
    T.put(on & (YY == water), ramp, 1.4 + light)
    xs = np.nonzero(on.any(0))[0]
    for j in range(1, foot + 1):
        T.put((YY == water + j) & (XX >= xs[0] + 1.5 * j) & (XX <= xs[-1] - j) & (vn(XX, YY, 2.6, 5) > 0.22 * j), 'nu_foot', 5.2 - j)


def tundra(T, on, mats, seed=3, light=0.0, size=(1.6, 4.4), top=24):
    """Open tundra, low mats of plants and no tree: every patch, in rows that each have one size and their own start (a size that changes inside a row fans out into crop rows), takes one ramp of `mats` ((ramp, share, step), ...), larger toward us, its upper left edge lit and its lower right shaded; shares add up to 1."""
    near = np.clip((YY - top) / (N - top), 0, 1)
    grow = (size[1] - size[0]) / (N - top)
    v = np.log(1 + grow * np.maximum(YY - top, 0) / size[0]) / grow
    best, who, dx, dy = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for j in (-1, 0, 1):
        cy = np.floor(v) + j
        u = XX / (1.9 * size[0] * np.exp(grow * (cy + 0.5))) + 9 * _hash(cy, 0 * cy, seed + 3)
        for i in (-1, 0, 1):
            cx = np.floor(u) + i
            px, py = cx + _hash(cx, cy, seed), cy + _hash(cx, cy, seed + 1)
            d = np.hypot(u - px, v - py)
            nearer = d < best
            best, who, dx, dy = np.where(nearer, d, best), np.where(nearer, _hash(cx, cy, seed + 2), who), np.where(nearer, u - px, dx), np.where(nearer, v - py, dy)
    from_ = 0.0
    drift = np.clip(0.55 * who + 0.45 * np.clip(1.6 * vn(XX, YY * 2.0, 13.0, seed + 5) - 0.3, 0, 1), 0, 0.999)
    for ramp, share, step in mats:
        here = on & (drift >= from_) & (drift < from_ + share)
        T.put(here, ramp, whole(step + light + np.where(-0.8 * dx - 0.6 * dy > 0.22, 1.3, np.where(0.8 * dx + 0.6 * dy > 0.28, -1.6, 0)) - 0.6 * near, 1))
        from_ += share

COTTON = {3: ['WW.', 'WWw', '.ww'], 2: ['Ww', 'ww'], 1: ['W']}


def cotton(T, x, foot, tall, big=3, lean=0):
    """One stalk of cotton grass: a thin stem to the row `foot` and a soft white tuft of `big` px nodding `lean` columns over."""
    for j in range(tall):
        T.dot(x + (lean if j < tall * 0.4 else 0), foot - tall + 1 + j, 'nu_tundra', 5.0)
    T.sprite(COTTON[big], x + lean - big // 2, foot - tall, dict(W=('nu_cotton', 8.6), w=('nu_cotton', 5.0)))


def river(T, pts, wide, ramp='nu_river', step=6.0, only=None, seed=3):
    """A milky river or one thread of a braided one along hand-laid (column, row) points, far to near; wide: (far, near) half widths in px; a dark bank above it and a pale broken lip below."""
    P = along(pts, 20)
    for k in range(2):
        for i, (x, y) in enumerate(P):
            h = wide[0] + (wide[1] - wide[0]) * i / len(P)
            on = (np.abs(XX - x) <= h * 1.6 + (k == 0)) & (np.abs(YY - y + (k == 0) * 0.9) <= h * 0.62)
            if only is not None:
                on &= only
            if k == 0:
                T.put(on, 'nu_gravel', 1.6)
            else:
                T.put(on, ramp, whole(step - 1.2 * (vn(XX / 3.0, YY * 1.2, 1.0, seed) > 0.62) + 1.2 * (vn(XX / 3.0, YY * 1.2 + 9, 1.0, seed) > 0.72), 1))


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='nu_deep', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: nu_deep, nu_sea, nu_river, nu_night_water; nu_glass with a small lift for a lake that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in nu_window, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='nu_night_water', seed=3):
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


def milky_way(T, pts, wide=7.0, ramp='nu_night', seed=12):
    """The Milky Way on a nu_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
    xs, _ = zip(*pts)
    d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / wide
    band = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    here = T.name == T.index(ramp)
    T.step = np.where(here, np.clip(T.step + whole(4.5 * np.clip(band, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if here[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


def steam(T, x, y, tall, p=0, lean=0.35, ramp='nu_mist', light=0.0, seed=3):
    """A narrow plume from (x, y), `tall` rows high, leaning right: overlapping puffs that widen, wear thin and pale toward blue as they climb, each moving into the next one's place once in eight poses."""
    n = 7
    for i in range(n - 1, -1, -1):
        u = (i + p % 8 / 8) / n
        cx, cy, r = x + lean * tall * u ** 1.3, y - tall * u, 1.6 + 0.20 * tall * u
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.8 * r)) + 0.5 * (vn(XX, YY, 2.4, seed + i) - 0.5) + 0.3 * u
        own = -0.6 * (XX - cx) / r - 0.8 * (YY - cy) / r
        T.put(d < 0.95, ramp, whole(np.select([own > 0.3, own > -0.3], [8.4, 7.0], 5.4) - 2.4 * u + light, 1))


def boulder(T, pts, light=0.0, seed=2, ramp='nu_granite'):
    """A block of fallen rock: its outline as corners, a pale flat top, a lit left face, a shaded right one parted by a crooked edge."""
    on = poly(pts, 0.8 * (vn(XX, YY, 2.0, seed) - 0.5))
    top = np.where(on, YY, 99).min(0)
    xs = [q[0] for q in pts]
    u = (XX - min(xs)) / (max(xs) - min(xs))
    s = np.where(YY - top < 2, 7.4, np.where(u < 0.42 + 0.10 * (vn(YY, 0 * YY, 2.5, seed) - 0.5), 6.0, 3.0))
    s = s - 0.9 * (vn(XX, YY, 2.3, seed + 2) > 0.68)
    T.put(on, ramp, whole(s + light, 1))

PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}

PEOPLE_INK = [dict(h=('nu_hair', 0.6), s=('nu_skin', 6.2), z=('nu_skin', 4.8), c=('nu_teal', 5.0), d=('nu_teal', 3.2), t=('nu_denim', 3.0), q=('nu_denim', 2.0), u=('nu_steel', 1.6)),
              dict(h=('nu_plum', 5.0), s=('nu_skin', 5.6), z=('nu_skin', 4.4), c=('nu_orange', 5.4), d=('nu_orange', 3.4), t=('nu_steel', 3.4), q=('nu_steel', 2.4), u=('nu_house_green', 3.4)),
              dict(h=('nu_hair', 3.4), s=('nu_skin', 7.2), z=('nu_skin', 6.0), c=('nu_house_red', 4.8), d=('nu_house_red', 3.0), t=('nu_denim', 4.2), q=('nu_denim', 3.0), u=('nu_steel', 2.2)),
              dict(h=('nu_hair', 1.4), s=('nu_skin', 6.6), z=('nu_skin', 5.2), c=('nu_plum', 6.4), d=('nu_plum', 4.2), t=('nu_fur', 3.0), q=('nu_fur', 2.0), u=('nu_house_yellow', 5.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('nu_hair', 1.6 if skin[1] > 5 else 0.0), v=('nu_orange', 4.6), **wear), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (6, 2.5), (12, 5.0), (18, 7.0), (24, 8.5)], glow=(-4, 18, 24, 1.4, 0.6),
        waterline=26,
        cap=((4, 22), (12, 16), (20, 13), (28, 11.4), (35, 8.6), (42, 7.4), (50, 6.6), (56, 8)),
        left=dict(outline_=((-3, 15), (2, 15.4), (5, 17), (7, 20), (10, 22), (12, 26)), dark=2.6, faces=((((-3, 15), (2, 15), (1, 19), (3, 22), (2, 26), (-3, 26)), 4.2), (((5, 17), (7, 20), (8, 23), (9, 26), (5, 26), (6, 22)), 4.0)), seed=3),
        right=dict(outline_=((45, 26), (47, 23), (49, 18), (51, 14), (52, 8), (55, 5.6), (57, 3), (61, 2), (67, 2.4)), dark=1.6,
                   faces=((((52, 8), (55, 5.6), (55, 12), (51, 14)), 4.8), (((57, 3), (60, 2), (60.4, 10), (57.4, 11)), 4.6), (((62, 2), (64, 2), (64, 10), (62.4, 9)), 3.4),
                          (((45, 26), (49, 18), (51, 13), (53, 13.4), (54, 19), (56, 26)), 5.4), (((53, 13.4), (54.4, 18), (58, 26), (54.6, 26), (53, 19)), 3.2),
                          (((57, 26), (58.4, 18), (59.4, 11), (61, 12), (61, 19), (62, 26)), 4.8), (((61, 12), (62.6, 19), (67, 26), (61.6, 26), (60.8, 18)), 2.8)), beds=0.8, seed=8),
        front=dict(crest=((7, 18.6), (10, 17.4), (13, 17.6), (14, 16), (19, 16.4), (21, 14.6), (26, 15.4), (28, 13.6), (33, 14.2), (35, 12.6), (41, 13.6), (43, 12.4), (48, 13), (50, 14)),
                   shelf=((7, 21), (13, 21.6), (14, 20), (20, 21.4), (22, 19), (29, 21), (30, 19), (37, 20.6), (38, 18), (46, 20.4), (50, 20)),
                   upper=((7, 7, 7.8), (10, 11, 4.6), (14, 13, 8.4), (17, 18, 5.4), (21, 20, 8.0), (25, 27, 3.8), (28, 28, 8.6), (31, 30, 6.4), (33, 34, 3.6), (35, 34, 8.2), (39, 41, 4.6), (43, 42, 8.6), (46, 46, 5.6)),
                   lower=((7, 7, 5.0), (9, 9, 7.4), (12, 13, 3.8), (16, 15, 7.8), (19, 21, 4.4), (24, 23, 7.6), (28, 29, 5.6), (31, 32, 3.0), (33, 35, 8.0), (38, 38, 4.8), (40, 39, 7.4), (44, 45, 3.6)),
                   clefts=((((23, 16), (22, 18)), 3.0), (((37, 14), (36, 17)), 3.4)), seed=3),
        rows=[(26, 5.0), (28, 4.4), (31, 3.8), (36, 3.2), (44, 2.6), (54, 2.2), (63, 1.6)],
        glints=((26, 9, 15, 6.6), (26, 21, 24, 7.4), (26, 33, 38, 7.6), (26, 43, 46, 7), (27, 10, 13, 6), (27, 20, 26, 6.6), (27, 35, 41, 6.6), (28, 23, 25, 6), (28, 36, 38, 6), (29, 40, 47, 5),
                (28, 0, 4, 8.4), (29, 1, 9, 7.6), (30, 0, 2, 8.6), (31, 4, 11, 8.6), (32, 0, 6, 7.4), (33, 9, 12, 7), (34, 1, 5, 8.4), (35, 5, 13, 7.4), (36, 0, 3, 7), (37, 3, 8, 8), (39, 0, 2, 7), (39, 9, 12, 6), (43, 2, 4, 6.6), (46, 0, 5, 6),
                (33, 30, 41, 4.4), (36, 22, 29, 4), (44, 47, 60, 3.8), (52, 18, 33, 3.2), (60, 36, 52, 2.8)),
        pans=((39, 30, 'small', False), (13, 38, 'bit', False), (58, 45, 'small', True), (39, 62, 'mid', False)),
        boat=(21, 34),
        pod=(('back far', 3, 43), ('bull far', 45, 39), ('bull', 16, 50), ('flukes', 47, 57), ('back', 1, 59), ('calf', 25, 60)),
    ),
    False: dict(
        sky=[(0, 0.5), (5, 1.0), (14, 2.25), (22, 4.0), (27, 6.25), (34, 8.75)], glow=(-4, 27, 22, 1.2, 0.6),
        waterline=35,
        cap=((4, 32), (14, 28), (24, 26.4), (34, 25.4), (45, 25), (48.4, 22.6), (52, 18), (56, 17)),
        left=dict(outline_=((-3, 24), (1, 24.4), (4, 26), (6, 29), (9, 31), (11, 35)), dark=2.6, faces=((((-3, 24), (1, 24), (1, 28), (3, 31), (2, 35), (-3, 35)), 4.2), (((4, 26), (6, 29), (7, 32), (8, 35), (4, 35), (5, 31)), 4.0)), seed=3),
        right=dict(outline_=((46, 35), (48, 32), (50, 27), (52, 23), (53, 16), (56, 13), (58, 9), (61, 7), (67, 7)), dark=1.6,
                   faces=((((53, 16), (56, 13), (56, 20), (52, 23)), 4.8), (((58, 9), (61, 7), (61.4, 16), (58.4, 18)), 4.6), (((46, 35), (50, 27), (52, 22), (54, 22.4), (55, 28), (57, 35)), 5.4), (((54, 22.4), (55.4, 27), (59, 35), (55.6, 35), (54, 28)), 3.2),
                          (((58, 35), (59.4, 27), (60.4, 18), (62, 19), (62, 27), (63, 35)), 4.8), (((62, 19), (63.6, 27), (67, 35), (62.6, 35), (61.8, 27)), 2.8)), beds=0.8, seed=8),
        front=dict(crest=((6, 29), (9, 28), (12, 28.4), (14, 27), (19, 27.4), (21, 26), (26, 27), (28, 25.6), (34, 26.4), (36, 25), (42, 26), (44, 25.2), (51, 26)),
                   shelf=((6, 31), (13, 31.6), (14, 30), (20, 31.4), (22, 29.4), (29, 31), (30, 29), (37, 30.6), (38, 28.6), (46, 30.4), (51, 30)),
                   upper=((6, 6, 7.8), (10, 11, 4.6), (14, 13, 8.4), (17, 18, 5.4), (21, 20, 8.0), (25, 26, 3.8), (28, 28, 8.6), (31, 30, 6.4), (34, 34, 3.6), (36, 35, 8.2), (40, 41, 4.6), (44, 43, 8.6), (47, 47, 5.6)),
                   lower=((6, 6, 5.0), (9, 9, 7.4), (12, 13, 3.8), (16, 15, 7.8), (19, 20, 4.4), (24, 23, 7.6), (28, 29, 5.6), (31, 32, 3.0), (33, 35, 8.0), (38, 38, 4.8), (40, 39, 7.4), (45, 46, 3.6)), seed=3),
        rows=[(35, 5.0), (37, 4.4), (39, 3.8), (43, 3.2), (49, 2.6), (56, 2.2), (63, 1.8)],
        glints=((35, 9, 15, 6.6), (35, 21, 24, 7.4), (35, 33, 38, 7.6), (35, 43, 46, 7), (36, 10, 13, 6), (36, 20, 26, 6.6), (36, 35, 41, 6.6), (37, 23, 25, 6), (38, 40, 47, 5),
                (37, 0, 4, 8.4), (38, 1, 8, 7.6), (39, 0, 2, 8.6), (40, 3, 10, 8.6), (41, 0, 5, 7.4), (46, 0, 5, 8), (47, 3, 9, 7), (49, 0, 2, 7), (51, 2, 6, 6.4), (54, 0, 4, 6),
                (42, 32, 42, 4.4), (47, 48, 60, 3.8), (56, 20, 33, 3.2), (62, 34, 50, 2.8)),
        pans=((37, 39, 'small', False), (14, 42, 'bit', False), (37, 62, 'small', False)),
        boat=(21, 41),
        pod=(('back far', 3, 45), ('bull far', 43, 46), ('bull mid', 17, 54), ('flukes', 49, 59), ('back mid', 1, 60), ('calf mid', 20, 61)),
    ),
}

# when each animal of the pod rolls under and when it comes up again (the pose of its first step), the rows it moves a step, the pose of its blow (None: the tail going under has none) and the column of its blowhole
TIMES = ((4, 21, 1, 23, 2), (12, 23, 2, 26, 9), (10, 25, 2, 29, 14), (5, 22, 2, None, 0), (7, 20, 1, 24, 7), (9, 21, 1, 24, 4))


def sunk(p, at, rows):
    """How many rows an animal is under at the pose p, and the poses since it last started to go down or come up."""
    down, up, by = at[:3]
    if p < down:
        return 0, p - up + BEATS
    if p < up:
        return min(rows, by * (p - down + 1)), p - down
    return max(0, rows - by * (p - up + 1)), p - up


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    w = P['waterline']
    sky(T, P['sky'], P['glow'])
    top = np.interp(XX, *zip(*P['cap']))
    T.put((YY >= top) & (XX >= P['cap'][0][0]) & (XX <= P['cap'][-1][0]) & (YY < w), 'nu_cap', whole(5.6 - 1.2 * (vn(XX / 3.0, YY * 1.2 + 0.4 * XX, 1.6, 4) > 0.58) + 1.8 * (YY - top < 1.4), 1))
    ice_front(T, foot=w - 1, **P['front'])
    for side in ('left', 'right'):
        headland(T, foot=w - 1, **P[side])
    sound(T, P['rows'])
    dashes(T, [(y, a, b, s + 0.6 * (s > 5.5) * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(a), float(y), 5))))) for y, a, b, s in P['glints']])
    for x, y, size, flip in P['pans']:
        pan(T, x, y, size, flip)
    uncross(T)
    boat(T, *P['boat'])
    pod = []
    for (kind, x, y), at in zip(P['pod'], TIMES):                          # the rings first, all of them, then the animals
        rows = NARWHALS[kind]
        under, age = sunk(p, at, len(rows))
        low = [c for c, ch in enumerate(rows[max(0, len(rows) - 1 - under)]) if ch != '.']
        mid, half = x + (low[0] + low[-1]) / 2, (low[-1] - low[0]) / 2
        ring(T, mid, y + 0.5, half + 3 + 1.2 * min(age, 8), 1 - age / 9, seed=x)
        if under < len(rows):
            ring(T, mid, y + 0.5, half + 3, 0.7, seed=x + 7)
            for c in range(low[0], low[-1] + 1):
                if float(_hash(float((x + c) // 2), float(y), 3)) > 0.25:
                    T.dot(x + c, y + 1, 'nu_sound', 1.0)
        pod.append((kind, x, y, under))
    for kind, x, y, under in pod:
        narwhal(T, kind, x, y, under)
    for (kind, x, y, _), at in zip(pod, TIMES):
        if at[3] is not None:
            breath(T, x + at[4], y - len(NARWHALS[kind]) - 1 + ('bull' in kind), p - at[3], small='calf' in kind)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'narwhal pod')

if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('nu_')}
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
