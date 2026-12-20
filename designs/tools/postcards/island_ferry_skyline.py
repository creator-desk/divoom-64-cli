"""island-ferry-skyline: a small white ferry leaves a wooded island for the towers of Toronto at sunset, bicycles on deck, geese in the way; Ontario, on a 64x64 LED panel.

The picture. An October sunset seen from the shore of the Toronto Islands, looking north-east across the inner harbour to the towers of downtown. The sun has gone low behind us on the left, so
its last light falls full on the city: the towers' faces glow gold and amber, their upper floors brightest, their shaded sides cool slate blue, the low waterfront below them already in the
blue shade of evening with a row of lamps lit along it. Over them the clear sky deepens from a pink band along the horizon through lilac to blue overhead. A small white passenger ferry has
just pulled out from behind the island on the left and crosses the harbour toward the city: a low white hull, a cabin with a long band of glass, an open upper deck where three passengers
stand at the rail, and a small wheelhouse under an overhanging roof; cabin and wheelhouse have bands of dark glass between white mullions. On the open bow deck two bicycles, a
red one and a teal one, lean on the bulwark a little apart. Three Canada geese swim on the near water
ahead of its bow. The island's maples, two scarlet, one orange and one gold, fill the left side over a grassy bank, a strip of sand and the end of the dock. The harbour is deep blue,
holding the pink sky and the towers' gold in broken level bands, the gold shimmering slowly; the open water where the geese swim is left clear of it.
The skyline is generic: towers of our own shapes and widths, with flat, stepped and notched tops, setbacks and plant rooms on their roofs, each with its east side in shade and faint
broken rows of windows there. No famous tower stands in it, no needle of any kind, and no building, the ferry or anything
else carries a sign, a name, a number, a livery or a flag. The lit windows are a few scattered lamps and the glare on two towers, in no pattern.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the ferry is just clear of the island's trees, the geese ahead of its bow. The ferry crosses to the
right and out of the picture, 3 px a pose; the geese paddle out of its way toward us, wait while it passes and ride its wake, then swim slowly back to their places facing the other way.
The geese move only on the beat's held frame, when the ferry stands still, so the two never jump on the same frame. The harbour is empty for a moment, only the light on the water moving,
and then the next ferry noses out from behind the island, which hides everything left of column 16 in the ferry's rows.

The face. The clock sits in the clear blue sky; the city's mid-rise towers keep below row 28 between the side columns and only the tallest stand at the right edge; the island's maples rise
at the left edge. The ferry, the geese and all that moves lie lower.

Scale (a person is 1.7 m). The eye is on the island's dock 2 m above the water. The ferry is about 120 m out, at 3.5 px a metre: 12 m long is 42 px, 21 rows from its wheelhouse roof to its
waterline, which lies 7 rows under the horizon. A person on it is 6 rows (1.7 m). The bicycles are 9 px long and 6 rows high, drawn about half again larger than
their 1.7 m so their wheels show round. The geese are nearer, about 65 m out, at about 6.5 px a metre: a goose 1 m long is 7 px, and their waterline lies 11 to 14 rows under the
horizon. The towers are 2-3 km off across the harbour; the tallest stands 28 rows over the waterfront, and on the face the middle ones are drawn lower to keep the clock's sky clear. The
ferry makes 3 px a pose, about 10 px a second: 2.9 m a second, under 6 knots, as it eases away from the dock.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pairs, the on_* ramps, Tones, poly, uncross, inks, curve, veil, sky, vn, ease, whole, colours, beat. Its own: the
ramps on_island_sky (the north-east sky at sunset), on_tower_sun, on_tower_shade and on_tower_stone (the towers' lit glass, shaded glass and pale stone); `skyline` (towers with flat,
stepped and notched tops, setbacks and plant rooms, lit on their left and front, shaded on the right, upper floors brightest), `waterfront`, `harbour`, `mirror` (the city and the sky in broken level
bands), `glints` (the gold bars of the mirror shimmering), `swell`, `island` (maples, a grassy bank, the sand and the dock), `ferry` with `FERRY_ROWS`, `BIKE` and `PERSON`, `wake`,
`geese` with `GOOSE`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'island-ferry-skyline'
FRAMES, SPEED = 48, 200
META = {"title": "Island Ferry", "category": "creative",
        "description": "A small white ferry leaves a wooded island at sunset and crosses the harbour toward the gold-lit towers of Toronto, bicycles on its bow deck, as three Canada geese paddle "
                       "out of its way. #ontario #toronto #pixelart"}
# the series' text pairs: dark for pale skies, light for dusk, rain and night
TEXT = ('#0A1E4C', '#4E1248')
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), haze (9-10)
    'on_day': pk.make_ramp(['#163A98', '#2858BA', '#4A84D4', '#88B4E6', '#C6DEF2', '#F4F2EA']),
    # soft overcast and cloud-broken day: slate (0-3), grey lilac (4-6), pearl (7-10)
    'on_overcast': pk.make_ramp(['#2C3252', '#4E5676', '#7A829E', '#A8AEC4', '#D2D4E0', '#F6F4F0']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'on_dusk': pk.make_ramp(['#121848', '#302E70', '#644488', '#BC5E80', '#F49870', '#FFDCA2']),
    # rain at dusk: ink (0-2), slate (3-5), wet grey (6-8), pale (9-10)
    'on_rain': pk.make_ramp(['#0C1224', '#1C263E', '#323E5A', '#545E7A', '#8A90A6', '#C8C8D0']),
    # starry night: ink (0-2), night blue (3-5), stars and the moon (8-10)
    'on_night': pk.make_ramp(['#04061A', '#0A1236', '#162652', '#30467C', '#7A8CBC', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'on_haze': pk.make_ramp(['#2A3468', '#4A5486', '#76739C', '#A496AE', '#CCBCC6', '#EEE4E6']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    # gold maple, birch and aspen gold: olive shade (0-2), ochre (3-4), gold (5-6), lemon lit (7-10)
    'on_gold': pk.make_ramp(['#382A28', '#785424', '#BC8A1C', '#ECBC2A', '#FFE07A', '#FFF6D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'on_spruce': pk.make_ramp(['#08121E', '#0E2430', '#1A3C40', '#2C5A4E', '#5A8670', '#A8C8A8']),
    # cedar and white pine, greener: (0-2) shade, (3-5) green, (6-10) lit
    'on_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # birch bark, white paint: blue grey (0-3), grey (4-6), white (7-10)
    'on_birch': pk.make_ramp(['#2A2C3E', '#585C72', '#9294A8', '#C8C8D2', '#ECEAE6', '#FFFFFA']),
    # blueberry scrub, sumac: deep wine (0-2), crimson (3-5), rose lit (6-10)
    'on_scrub': pk.make_ramp(['#200C22', '#4A1430', '#7E1E36', '#B23440', '#E46C5C', '#FFC0A4']),
    # ---- water
    # deep lake blue: ink (0-2), deep blue (3-5), blue (6-7), pale shine (8-10)
    'on_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # turquoise shallows: deep teal (0-2), teal (3-5), turquoise (6-8), foam (9-10)
    'on_shallows': pk.make_ramp(['#0C283C', '#125866', '#1C8C90', '#4CBEB2', '#A0E6D6', '#EEFFF6']),
    # ---- rock
    # pink granite, with grey blue in its cracks and shade: blue grey (0-2), mauve (3-4), pink (5-7), pale (8-10)
    'on_granite': pk.make_ramp(['#1E2236', '#464A64', '#80707E', '#B88A88', '#E0B4A4', '#FAE2D4']),
    # grey granite and slate: (0-2) shade, (3-6) grey, (7-10) lit
    'on_greystone': pk.make_ramp(['#1A1E2E', '#3C4256', '#666E86', '#96A0B2', '#C8CED8', '#F2F4F6']),
    # white quartzite (Killarney): blue shade (0-3), pale grey (4-6), white (7-10)
    'on_quartzite': pk.make_ramp(['#383C5A', '#747A98', '#AEB4CA', '#DCE0EA', '#F4F4F6', '#FFFFFF']),
    # white limestone (Niagara escarpment, Bruce): warm grey shade (0-3), buff (4-6), cream (7-10)
    'on_limestone': pk.make_ramp(['#383230', '#6C6258', '#9E9482', '#CCC2AC', '#ECE4CE', '#FFFAEE']),
    # ---- town
    # wet street at dusk: ink (0-2), slate (3-5), sheen (6-10)
    'on_wet': pk.make_ramp(['#0A0C16', '#1A1E2E', '#2E3446', '#4C5266', '#7E8296', '#C4C6D0']),
    # red brick: shade (0-2), brick (3-5), lit (6-10)
    'on_brick': pk.make_ramp(['#24101A', '#5A1E22', '#8E3428', '#BE5A3A', '#E08E64', '#F8CCA8']),
    # warm lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'on_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # mist, steam, spray (laid as a veil toward one pale step)
    'on_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- things and people (cloth, skin, wood, steel), copied from Idaho's opener with their names changed
    'on_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'on_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'on_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'on_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'on_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'on_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'on_wood': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'on_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('on_day', 'on_overcast', 'on_dusk', 'on_rain', 'on_night', 'on_haze', 'on_lake')      # ramps laid in quarter steps; the others in half steps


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and mirrors follow each material's own ramp. A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def veil(im, thick, ramp='on_mist', step=8.0, most=0.85, levels=6):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- sky and far hills

def sky(T, stops, ramp='on_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift) round the low sun's side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))



# ---- this design's own ramps
pk.register_ramps({
    # the north-east sky at sunset, the sun low behind us: deep blue (0-2), blue (3-4), lilac (5-6), pink (7-8), peach (9-10)
    'on_island_sky': pk.make_ramp(['#16265E', '#2A4288', '#5A64A8', '#9C86BA', '#E6A2AC', '#FFD4B6']),
    # the towers' glass in the last sun: rose shade (0-2), amber (3-5), gold (6-8), cream glare (9-10)
    'on_tower_sun': pk.make_ramp(['#3A2244', '#7C4252', '#BE6C50', '#EC9E50', '#FFCE76', '#FFF2CC']),
    # the towers' shaded sides, dark glass holding the blue sky, the waterfront in the evening shade: navy (0-2), slate blue (3-5), lilac (6-8), pale (9-10)
    'on_tower_shade': pk.make_ramp(['#121838', '#24305C', '#3E4C84', '#6A72A4', '#A09CC4', '#DCD2E6']),
    # pale stone and concrete towers in the last sun: mauve shade (0-3), rose (4-6), peach lit (7-10)
    'on_tower_stone': pk.make_ramp(['#2A2242', '#584466', '#946C80', '#CC9488', '#F2C0A0', '#FFE8D2']),
})
FINE = FINE + ('on_island_sky', 'on_tower_sun', 'on_tower_shade', 'on_tower_stone')


# ---- the city across the harbour: generic towers of our own shapes, the low sun behind us on the left lighting their faces

# each tower: (left column, width, height in rows over the base, top, kind). Tops: flat; step (its right two columns three rows lower); notch (a narrow box on its roof at the
# left); setback (its upper third a column narrower on each side); mech (a flat plant room on its roof, its top two rows, one or two columns narrower on each side, in shade); slant
# (falling a row a column to the right; unused here, as on a narrow tower it reads as a ladder). Kinds: gold (glass lit gold), stone (pale stone, a faint line every second floor), dark
# (dark glass holding the blue sky, the sunset caught in its upper floors). Every tower's east side, away from the sun, is in shade: one column, two on the wider ones, with faint broken
# rows of windows in it. No needle tower: the plan leaves out the famous one, so none stands here, and no spire.
TOWERS = {
    True: dict(base=35,
               far=[(14, 5, 9, 'flat', 'stone'), (19, 3, 14, 'mech', 'gold'), (24, 7, 17, 'setback', 'dark'), (38, 5, 21, 'step', 'stone'), (48, 4, 15, 'mech', 'gold'),
                    (57, 7, 13, 'flat', 'stone')],
               near=[(20, 4, 11, 'notch', 'dark'), (27, 8, 20, 'setback', 'gold'), (34, 5, 27, 'mech', 'dark'), (39, 4, 16, 'mech', 'gold'), (42, 9, 24, 'setback', 'gold'),
                     (50, 4, 18, 'flat', 'dark'), (54, 6, 22, 'step', 'gold'), (60, 4, 10, 'flat', 'stone')],
               glare=[(44, 1, 14, 5), (56, 2, 17, 4)]),
    False: dict(base=41,
                far=[(14, 5, 5, 'flat', 'stone'), (19, 3, 8, 'mech', 'gold'), (24, 7, 10, 'setback', 'dark'), (38, 5, 12, 'step', 'stone'), (47, 4, 9, 'mech', 'gold')],
                near=[(20, 4, 7, 'mech', 'dark'), (27, 8, 11, 'setback', 'gold'), (34, 5, 13, 'mech', 'dark'), (39, 4, 9, 'flat', 'gold'), (42, 9, 12, 'setback', 'gold'),
                      (50, 4, 10, 'flat', 'dark'), (55, 6, 24, 'step', 'gold'), (60, 4, 17, 'flat', 'dark')],
                glare=[(56, 2, 20, 4)]),
}


def tower_rows(x0, w, h, top, base):
    """Each row of a tower from its highest to the base: (row, first column, last column, in the plant room)."""
    out = []
    t = base - h
    if top == 'notch':
        out += [(t - 2, x0, x0 + 1, False), (t - 1, x0, x0 + 1, False)]
    inset = 1 if w < 6 else 2
    k = max(2, int(round(0.3 * h)))
    for y in range(t, base + 1):
        a, b, plant = x0, x0 + w - 1, False
        if top == 'step' and y < t + 3:
            b = x0 + w - 3
        elif top == 'slant':
            b = min(b, x0 + (y - t))
        elif top == 'setback' and w >= 5 and y < t + k:
            a, b = x0 + 1, x0 + w - 2
        elif top == 'mech' and y < t + 2:
            a, b, plant = x0 + inset, x0 + w - 1 - inset, True
        out.append((y, a, b, plant))
    return out


def tower(T, x0, w, h, top, kind, base, far):
    """One tower: lit by the low sun on its front, its west edge brightest, warmer toward the top, a little darker toward the east; its east side in shade, one or two columns, with
    faint broken rows of windows; dark glass towers with faint broken window rows too; the two rows over the base in the waterfront's shade. Far towers sit a step back toward the sky."""
    rows = tower_rows(x0, w, h, top, base)
    haze = 0.8 if far else 0.0
    sw = 2 if w >= 6 else 1
    own = 0.6 * (_hash(float(x0), float(h), 33) - 0.5)
    first = {}
    for y, a, b, plant in rows:
        for c in range(a, b + 1):
            first.setdefault(c, y)
    for y, a, b, plant in rows:
        up = (base - y) / max(1.0, h)
        win = (base - y) % 2 == 1 and _hash(float(x0), float(y), 35) > 0.4
        for c in range(a, b + 1):
            if not 0 <= c < N:
                continue
            roof = y == first[c] and top != 'slant'
            if plant:
                T.dot(c, y, 'on_tower_shade', (2.2 if c == b else 3.4 + 0.8 * (c == a)) + haze)
            elif c > b - sw and w > 2:
                T.dot(c, y, 'on_tower_shade', 2.2 + 1.2 * up + haze + 0.9 * (win and _hash(float(c), float(y), 36) > 0.3))
            elif base - y < 2:
                T.dot(c, y, 'on_tower_shade', 3.0 + haze)
            elif kind == 'dark' and up < 0.62:
                T.dot(c, y, 'on_tower_shade', 2.6 + 0.8 * (c == a) + 0.6 * up + haze + 0.7 * (win and vn(c / 2.5, float(y), 1.0, 37) > 0.45))
            elif kind == 'stone':
                T.dot(c, y, 'on_tower_stone', 5.6 + 2.0 * up + 0.8 * (c == a) - 0.6 * ((base - y) % 2 == 0) + 0.6 * roof - haze + own)
            else:
                T.dot(c, y, 'on_tower_sun', 4.4 + 2.7 * up ** 0.8 + 0.8 * (c == a) - 0.2 * (c - a) + 0.8 * roof - haze + own)


def skyline(T, P):
    """The towers back to front (the taller near ones first, so the lower stand in front), then the sun's glare on two lit faces: a pale column down part of a face."""
    for x0, w, h, top, kind in P['far']:
        tower(T, x0, w, h, top, kind, P['base'], True)
    for x0, w, h, top, kind in sorted(P['near'], key=lambda t: (-t[2], t[0])):
        tower(T, x0, w, h, top, kind, P['base'], False)
    for x, w, y, n in P['glare']:
        for c in range(x, x + w):
            for j in range(n):
                T.dot(c, y + j, 'on_tower_sun', 9.4 - 0.3 * j)


LAMPS = ((16, 1), (25, 2), (31, 1), (38, 2), (47, 1), (52, 2), (59, 1))


def waterfront(T, base, seed=31):
    """The low waterfront under the towers, in the evening shade: a ragged band of low buildings and park trees two to four rows high, a few windows already lit in it, each alone."""
    top = base - 2 - np.round(2.0 * vn(XX / 3.0, 0 * XX, 1.0, seed))
    on = (YY >= top) & (YY <= base) & (XX >= 12)
    T.put(on, 'on_tower_shade', whole(2.0 + 0.8 * (vn(XX / 2.0, YY, 1.0, seed + 1) > 0.55), 2))
    for x, up in LAMPS:
        T.dot(x, base - up, 'on_lamp', 6.4)


# ---- the harbour

def harbour(T, top, stops):
    on = YY > top
    T.put(on, 'on_lake', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))
    return on


def mirror(T, shore, calm, depth=16, seed=41):
    """The harbour's mirror of the city: row y holds row 2 x shore + 1 - y, on every second row only, in level bands broken in ragged lengths, each row slid a column on the swell, darkened
    and thinning with depth, `depth` rows deep, and none of it on `calm`: the open water where the geese swim, and the water along the island's bank. The towers' gold lies in it as gold bars, their shade and the waterfront as dark blue; the pink sky as a pale band along the far shore."""
    src_step, src_name = T.step.copy(), T.name.copy()
    lake = T.index('on_lake')
    for y in range(shore + 1, N):
        far = (y - shore) / float(depth)
        ys = 2 * shore + 1 - y
        if ys < 0:
            break
        xs_off = int(np.round(2.4 * (_hash(float(y), 0.0, seed) - 0.5)))
        for x in range(N):
            if T.name[y, x] != lake:
                continue
            xs = int(np.clip(x + xs_off, 0, N - 1))
            name = T.names[src_name[ys, xs]]
            if name == 'on_island_sky':
                if y - shore <= 2:
                    T.step[y, x] = 6.6 - 0.8 * (y - shore)
                continue
            br = vn(x / 6.0 + 0.3 * y, y / 1.2, 1.0, seed + 1)
            if far > 1.0 or (y - shore) % 2 == 0 and y - shore > 1 or br > 0.8 - 0.3 * far or calm[y, x]:
                continue
            if name in ('on_tower_sun', 'on_tower_stone'):
                T.step[y, x], T.name[y, x] = max(1.0, src_step[ys, xs] * 0.95 - 1.4 * far - 0.4), src_name[ys, xs]
            else:
                T.step[y, x], T.name[y, x] = max(0.8, 2.2 - 1.0 * far), T.index('on_tower_shade')


def glints(T, shore, p, depth=16, seed=43):
    """The towers' gold lying in the harbour shimmers: each bar of their mirror keeps its place while a slow swell of brightness runs over it (16 poses a cycle), so nothing blinks."""
    for y in range(shore + 1, min(N, shore + depth + 1)):
        for x in range(N):
            name = T.names[T.name[y, x]]
            if name not in ('on_tower_sun', 'on_tower_stone'):
                continue
            ph = vn(x / 3.0 + 7 * y, 0.0, 1.0, seed)
            lift = 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + ph))
            T.step[y, x] = whole(T.step[y, x] + 1.2 * lift, 2)


def swell(T, rows, seed=49):
    """A few long thin lines of the sky's light on the harbour's slow swell, each (row, x0, x1), level, still and broken."""
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if vn(x / 4.0, float(y), 1.0, seed) > 0.35 and T.name[y, x] == T.index('on_lake'):
                T.dot(x, y, 'on_lake', T.step[y, x] + 0.8)


# ---- the island on the left, nearest of all: maples in scarlet, orange and gold over a grassy bank, the end of the dock the ferry has just left

def crown(T, cx, cy, rx, ry, ramp, seed, billows=None):
    """A tree's crown: a dark body with a ragged edge, then overlapping billows laid from the top down, each lit on its upper left (the sun low behind us on the left)."""
    u, v = (XX - cx) / rx, (YY - cy) / ry
    d = np.hypot(u, v) + 0.22 * (vn(XX / 1.6, YY / 1.6, 1.0, seed) - 0.5)
    body = d < 1
    T.put(body, ramp, 2.4)
    pts = []
    for i in range(billows or int(0.8 * rx * ry) + 6):
        a = 2 * np.pi * _hash(float(i), 1.0, seed)
        rr = np.sqrt(_hash(float(i), 2.0, seed)) * 0.85
        pts.append((cx + rr * rx * np.cos(a), cy + rr * ry * np.sin(a), 1.1 + 0.9 * _hash(float(i), 3.0, seed)))
    for bx, by, br in sorted(pts, key=lambda q: (q[1], q[0])):
        du, dv = (XX - bx) / (br * 1.1), (YY - by) / br
        here = (np.hypot(du, dv) < 1) & body
        lit = np.hypot(du + 0.45, dv + 0.5)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2) + 0.4 * (_hash(bx, by, seed + 5) - 0.5)
        # the whole crown lit from its upper left and shaded toward its lower right
        tone = tone - 1.3 * np.clip(0.5 + 0.45 * u + 0.55 * v, 0, 1.2)
        T.put(here, ramp, whole(tone - (0.8 if ramp == 'on_gold' else 0.0), 2))
    return body


def trunk(T, x, y0, y1, lean=0.0):
    """A trunk two columns wide, lit on its left, from its crown down to the bank."""
    for y in range(int(y0), int(y1) + 1):
        c = int(round(x + lean * (y1 - y)))
        T.dot(c, y, 'on_wood', 3.4)
        T.dot(c + 1, y, 'on_wood', 1.6)


def island(T, P):
    """The island's end: trunks, maples in scarlet, orange and gold, a grassy bank sloping into the harbour with sumac along its top, and the dock's end with its pilings. Returns the island's mask,
    which stands in front of everything farther (the ferry goes behind it)."""
    before_step, before_name = T.step.copy(), T.name.copy()
    for x, y0, y1, lean in P['trunks']:
        trunk(T, x, y0, y1, lean)
    for cx, cy, rx, ry, ramp, seed in P['crowns']:
        crown(T, cx, cy, rx, ry, ramp, seed)
    # the bank: autumn grass in the trees' shade, a strip of sand along its foot, its edge wandering a column either way, a darker wet line at the water
    rows, xs = zip(*P['bank'])
    edge = np.interp(YY, rows, xs) + np.round(1.6 * (vn(0 * XX, YY / 2.5, 1.0, 62) - 0.5))
    bank = (XX <= edge) & (YY >= rows[0]) & (YY <= rows[-1])
    T.put(bank, 'on_pine', whole(3.4 + 1.0 * vn(XX / 2.0, YY / 1.5, 1.0, 61) - 0.04 * (YY - rows[0]), 2))
    T.put(bank & (XX > edge - 2.0 - 0.3 * (YY - rows[0]) + 1.5 * vn(0 * XX + 3, YY / 3.0, 1.0, 65)), 'on_limestone', whole(5.0 + 0.8 * vn(XX, YY / 2.0, 1.0, 64), 2))
    T.put(bank & (XX > edge - 0.5), 'on_limestone', 3.6)
    # sumac and scrub along the top of the bank, under the crowns
    for x0, x1, y, ramp in P['scrub']:
        for x in range(x0, x1 + 1):
            h = 2 + int(2 * _hash(float(x), float(y), 63))
            for j in range(h):
                T.dot(x, y - j, ramp, 3.2 + 2.0 * (j == h - 1) + 0.8 * (x % 2))
    # the dock: a level deck of planks on one row for its whole length, its lit top and dark side, square pilings under it to the water
    dx0, dx1, dy = P['dock']
    for x in range(dx0, dx1 + 1):
        T.dot(x, dy, 'on_wood', 6.4)
        T.dot(x, dy + 1, 'on_wood', 2.6)
    for px in (dx1 - 1, dx1 - 7):
        for y in range(dy + 2, dy + 4):
            T.dot(px, y, 'on_wood', 2.0)
            T.dot(px + 1, y, 'on_wood', 1.2)
    return (T.step != before_step) | (T.name != before_name)


# ---- the ferry, a small white passenger ferry heading right, 3.5 px a metre: 42 px long (12 m) and 21 rows from its wheelhouse roof to its waterline (the last row).
# Its parts by row, (first column, last column, letter): R the wheelhouse roof, overhanging its walls a column each side; W white in the sun; u the shadow under the wheelhouse
# roof and under the upper deck, which overhangs the cabin; H the lit rails and sheer; h the hull; d the dark boot-top at the waterline; g G the windows' dark glass (darker under the
# overhang, paler below, holding the sky); M the white mullions between the panes, every third column, so the panes keep their places as the ferry moves 3 px a pose; v the inside of the bow's bulwark, pale blue in the shade, behind the bicycles.
FERRY_ROWS = [
    [(11, 21, 'R')],
    [(12, 20, 'u')],
    [(12, 12, 'W'), (13, 14, 'g'), (15, 15, 'M'), (16, 17, 'g'), (18, 18, 'M'), (19, 19, 'g'), (20, 20, 'W')],
    [(12, 12, 'W'), (13, 14, 'G'), (15, 15, 'M'), (16, 17, 'G'), (18, 18, 'M'), (19, 19, 'G'), (20, 20, 'W')],
    [(12, 20, 'W')],
    [(2, 21, 'H')],
    [(2, 20, 'W')],
    [(2, 20, 'W')],
    [(2, 20, 'u')],
    [(3, 20, 'W')],
    [(3, 3, 'W'), (4, 5, 'g'), (6, 6, 'M'), (7, 8, 'g'), (9, 9, 'M'), (10, 11, 'g'), (12, 12, 'M'), (13, 14, 'g'), (15, 15, 'M'), (16, 18, 'g'), (19, 20, 'W'), (21, 38, 'H')],
    [(3, 3, 'W'), (4, 5, 'G'), (6, 6, 'M'), (7, 8, 'G'), (9, 9, 'M'), (10, 11, 'G'), (12, 12, 'M'), (13, 14, 'G'), (15, 15, 'M'), (16, 18, 'G'), (19, 20, 'W'), (21, 38, 'v'),
     (39, 40, 'H')],
    [(3, 19, 'W'), (20, 40, 'v'), (41, 41, 'H')],
    [(3, 19, 'W'), (20, 40, 'v'), (41, 41, 'W')],
    [(2, 19, 'W'), (20, 40, 'v'), (41, 41, 'W')],
    [(2, 19, 'W'), (20, 39, 'v'), (40, 41, 'W')],
    [(0, 41, 'H')],
    [(0, 41, 'h')],
    [(0, 40, 'h')],
    [(1, 39, 'h')],
    [(2, 38, 'd')],
]
FERRY_LEN = 42
FERRY_INK = dict(R=('on_white', 9.6), W=('on_white', 7.6), u=('on_white', 3.0), H=('on_white', 9.6), M=('on_white', 6.8),
                 h=('on_white', 6.8), d=('on_steel', 1.2), g=('on_steel', 1.2), G=('on_steel', 2.4), v=('on_white', 1.8))

# a person, 6 rows (1.7 m) and 2 px wide, facing right: hair, a face with the skin in front, a top three rows deep, legs.
PERSON = ['hh',
          'hS',
          'cC',
          'cC',
          'cC',
          'tt']
# a bicycle side on, 9 px long and 6 rows high, facing right: the saddle and the handlebar (s), the top tube, the seat tube and the down tube meeting at the pedals in the frame's colour (f), two round wheels (o), each a
# ring four pixels across with its corners cut, a column apart, the tyres on the deck. Dark against the pale bulwark. It is drawn about half again larger than its 1.7 m, so that its
# wheels show round.
BIKE = ['..s...s..',
        '..fffff..',
        '.oof.foo.',
        'o..ofo..o',
        'o..o.o..o',
        '.oo...oo.']
RIDERS = (
    # the upper deck: three passengers at the rail, head and shoulders over it
    dict(at=(3, 4), ink=dict(h=('on_fur', 0.6), S=('on_skin', 3.6), c=('on_teal', 3.4), C=('on_teal', 5.0))),
    dict(at=(6, 4), ink=dict(h=('on_fur', 3.4), S=('on_skin', 8.4), c=('on_plum', 3.0), C=('on_plum', 4.6))),
    dict(at=(9, 4), ink=dict(h=('on_fur', 1.6), S=('on_skin', 6.2), c=('on_yellow', 4.2), C=('on_yellow', 6.0))),
)
# the bicycles on the bow deck, leaning on the bulwark three columns apart: (column, foot row, frame colour)
BIKES = ((20, 15, ('on_red', 5.0)), (32, 15, ('on_teal', 3.0)))


def paste(T, S, on):
    """Lay the pixels `on` of the painting S over T."""
    for y, x in zip(*np.nonzero(on)):
        T.step[y, x], T.name[y, x] = S.step[y, x], T.index(S.names[S.name[y, x]])


def ferry(T, x, wl, hide):
    """The ferry with its left end at column x and its boot-top on row wl; hide: the pixels in front of it (the island)."""
    top = wl - len(FERRY_ROWS) + 1
    S = Tones()
    for j, segs in enumerate(FERRY_ROWS):
        for a, b, ch in segs:
            for c in range(a, b + 1):
                S.dot(x + c, top + j, *FERRY_INK[ch])
    # the upper deck's passengers stand behind its rail: only head and shoulders show over it
    for r in RIDERS:
        cx, foot = r['at']
        S.sprite(PERSON[:4], x + cx, top + foot, r['ink'])
    for bx, foot, frame in BIKES:
        S.sprite(BIKE, x + bx, top + foot, dict(s=('on_steel', 7.8), f=frame, o=('on_steel', 6.2)))
    paste(T, S, (S.step >= 0) & ~hide)


def ferry_mirror(T, x, wl, hide, seed=45):
    """The ferry's mirror under it: its white hull and cabin as pale broken level bands on every second row, darker downward; the boot-top's dark row first."""
    for j in range(1, 7):
        y = wl + j
        for c in range(x + 2, x + FERRY_LEN - 2 - j // 2):
            if not 0 <= c < N or y >= N or hide[y, c]:
                continue
            if j == 1:
                T.dot(c, y, 'on_lake', 1.0)
            elif vn(c / 5.0 + 3 * j, float(j), 1.0, seed) < 0.72 and j % 2 == 0:
                T.dot(c, y, 'on_lake', 7.6 - 0.6 * j)


def wake(T, x, wl, p, hide, length=20, seed=47):
    """The wake: foam folding off the bow, and two pale lines spreading back from the stern, broken into dashes that run back along them a column a pose."""
    for i, (dx, dy) in enumerate(((FERRY_LEN, 0), (FERRY_LEN, -1), (FERRY_LEN + 1, 0), (FERRY_LEN - 1, 1), (FERRY_LEN - 4, 1))):
        c, y = x + dx, wl + dy
        if 0 <= c < N and not hide[y, c]:
            T.dot(c, y, 'on_mist', 8.6 - 1.0 * (i > 2))
    for side, slope in ((0, 0.0), (1, 0.22)):
        for j in range(1, length):
            c, y = x - j, int(round(wl + side + slope * j))
            if (j + p + 3 * side) % 6 < 2 or not 20 <= c < N or y >= N or hide[y, c]:
                continue
            T.dot(c, y, 'on_mist', 6.0 - 0.15 * j)


# ---- the geese: three Canada geese swimming, 6 px a metre (a goose 7 px long, its head 5 rows over the water), facing right. k black head, neck and tail, c white cheek, b B brown back
# and its lit edge, P pale breast, l the pale flank line at the water
GOOSE = {'up': ['....kk.',
                '....ckk',
                '....k..',
                '.bbbkP.',
                'kbBBbPP',
                '.lllll.'],
         # the neck drawn in, the head held low and forward, swimming hard
         'low': ['....kk.',
                 '....ckk',
                 '.bbbkP.',
                 'kbBBbPP',
                 '.lllll.']}
GOOSE_INK = dict(k=('on_steel', 0.8), c=('on_white', 8.4), b=('on_fur', 2.6), B=('on_fur', 4.0), P=('on_fur', 5.6), l=('on_white', 5.0))
# each goose: its home (column, waterline row), its drawing and whether it faces left, toward the ferry. Unlike rows and gaps, three columns of water between them.
GEESE = {True: ((37, 49, 'up', False), (47, 47, 'low', False), (56, 50, 'up', True)),
         False: ((37, 55, 'up', False), (47, 53, 'low', False), (56, 56, 'up', True))}
# the geese's own steps, 16 a loop, each three frames long and changing on the beat's held frame, when the ferry stands still: (columns, rows, turned). Out of the ferry's way toward us
# as it bears down on them, held while it passes, then back home slowly once it has gone; turned: each faces left while it swims back. The one that faces the ferry at home turns
# away from it to flee.
GOOSE_STEPS = [(0, 0, False), (0, 1, False), (1, 2, False), (1, 3, False), (1, 3, False), (1, 3, False), (1, 3, False), (1, 3, False),
               (1, 3, True), (1, 2, True), (0, 2, True), (0, 1, True), (0, 1, True), (0, 0, True), (0, 0, True), (0, 0, False)]


def goose_step(k):
    """The geese's step at frame k: it changes from frame 3m+1 to 3m+2, the beat's held frame."""
    return (k + 1) // 3 % len(GOOSE_STEPS)


def geese(T, home, g):
    dx, dy, turned = GOOSE_STEPS[g]
    for x, wl, kind, left in home:
        home_here = dx == 0 and dy == 0
        T.sprite(GOOSE[kind], x + dx, wl + dy, GOOSE_INK, flip=turned or (left and home_here))
        for c in range(1, 6):
            T.dot(x + dx + c, wl + dy + 1, 'on_lake', 2.2)


# ---- the plan of each version

PLAN = {
    True: dict(sky=[(0, 0.8), (12, 2.0), (24, 3.8), (30, 5.2), (35, 6.6)], hz=36,
               harbour=[(37, 5.0), (42, 4.4), (50, 3.9), (63, 3.6)], wl=43,
               swell=[(51, 30, 50), (53, 44, 63), (55, 20, 36), (57, 36, 56), (60, 16, 34), (62, 44, 63)],
               island=dict(trunks=[(3, 22, 47, 0.05), (10, 28, 45, -0.08)],
                           crowns=[(3, 12, 10.0, 13.0, 'on_scarlet', 71), (14, 3, 6.5, 5.5, 'on_ember', 73), (12, 22, 5.0, 6.0, 'on_scarlet', 77), (7, 33, 8.5, 6.0, 'on_gold', 75)],
                           bank=[(42, 16), (44, 14), (46, 10), (47, 6), (48, 2)], scrub=[(0, 9, 42, 'on_scrub'), (10, 16, 41, 'on_scrub')], dock=(0, 20, 48)),
               cover=16),
    False: dict(sky=[(0, 0.6), (26, 2.6), (34, 4.8), (41, 6.8)], hz=42,
                harbour=[(43, 5.2), (48, 4.6), (56, 4.2), (63, 4.0)], wl=49,
                swell=[(59, 36, 56), (61, 20, 34), (63, 44, 63)],
                island=dict(trunks=[(2, 26, 52, 0.05), (10, 34, 50, -0.08)],
                            crowns=[(2, 14, 7.5, 14.0, 'on_scarlet', 71), (12, 31, 4.5, 4.0, 'on_ember', 77), (6, 39, 8.5, 6.0, 'on_gold', 75)],
                            bank=[(48, 16), (50, 14), (52, 10), (53, 6), (54, 2)], scrub=[(0, 9, 48, 'on_scrub'), (10, 16, 47, 'on_scrub')], dock=(0, 20, 54)),
                cover=16),
}
LAP = 96          # the ferry makes 3 px a pose: 96 px a loop, out of sight behind the island or past the right edge for three poses of it
X0 = 16           # its left end at frame 0, just clear of the island's trees
_STILL = {}


def ferry_x(p):
    return (X0 + 3 * p + 32) % LAP - 32


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], 'on_island_sky')
        skyline(T, TOWERS[art])
        waterfront(T, TOWERS[art]['base'])
        harbour(T, P['hz'], P['harbour'])
        mirror(T, P['hz'], (XX >= 34) & (YY >= P['wl'] + 1) | (XX >= 36) & (YY >= P['wl'] - 1) | (XX < 20))
        swell(T, P['swell'])
        uncross(T)
        T.back = T.copy()
        T.front = island(T, P['island'])
        # behind the island's edge the ferry is always hidden, from its roof to its wake
        T.front |= (XX < P['cover']) & (YY >= P['wl'] - len(FERRY_ROWS) - 1) & (YY <= P['wl'] + 3)
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0, g=0):
    P = PLAN[art]
    S = still(art)
    T = S.back.copy()
    glints(T, P['hz'], p)
    x = ferry_x(p)
    ferry_mirror(T, x, P['wl'], S.front)
    wake(T, x, P['wl'], p, S.front)
    ferry(T, x, P['wl'], S.front)
    paste(T, S, S.front)
    geese(T, GEESE[art], g)
    return T


def frame_at(p, g, art):
    im = np.zeros((N, N, 3))
    scene(art, p, g).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), goose_step(k), art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ferry')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_island_sky', i / 10))) for t in TEXT_LIGHT for i in range(0, 31)) >= 4.55
    skies = {'island sunset': [(y, pk.shade('on_island_sky', min(3.0, float(np.interp(y, *zip(*PLAN[False]['sky'])))))) for y in (0, 8, 16, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
