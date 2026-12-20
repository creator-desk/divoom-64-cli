"""sleeping-giant: a long cliff-edged headland lies like a sleeper across Lake Superior at sunrise, a small sailboat, gulls; Ontario, on a 64x64 LED panel.

The picture. An October sunrise seen from the shore at Thunder Bay, looking east across the bay to the Sleeping Giant, the long headland of the Sibley Peninsula. It lies low across the whole panel:
one long continuous ridge of dark diabase, three broad rises with long gentle saddles between them, its forested talus widening to the water, with steep cliffs only at its two ends: a short
one on the left where the land runs on north in haze, and the sheer cape on the right where it drops into the lake. It is a landform only: no face, profile or limbs are drawn on it. The sun is
just rising over the last saddle, partly hidden by the ridge, so the headland stands in shade against a sky going from night violet overhead through rose to gold, with level drifts of cloud lit from below. The
lake is still and holds the sky: the headland lies in it as a dark broken band, the sun's path runs down it in level gold dashes, and a few long ripples catch the light. On the left a small sloop
rides on the water, its sails pale against the dark rock.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: two gulls fly over the headland from the right. They cross the sky, their wings going from a shallow v to raised and to lowered, and
leave on the left; the bay is quiet with only the sun's path shimmering, its dashes still in their places while their brightness moves slowly over them; then the gulls come in again from the right.

The face. The sky holds the clock in its darker violet rows; the headland, the sun and the gulls keep below row 28. The lake and the sloop lie below.

Scale (a person is 1.7 m). The eye is on the shore 5 m above the water, about 25 km from the headland, through a long lens, f = 900 px: a point Y m away lies 5 f / Y rows under the horizon. On the
face the ridge, 200-280 m over the lake, stands 7-10 rows; its length is drawn at about a quarter of the lens, so that the whole profile fits. The art version lifts the headland's heights
by 1.3. The sloop is about 750 m out: 7.5 m long is 9 px, its mast 8.5 m over the water 10 rows, its waterline 6 rows under the horizon. The gulls, 1.4 m across the wings, are about 160 m off:
6-7 px. At this distance nobody aboard the sloop shows, so it is drawn without crew.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pairs, the on_* ramps, Tones, uncross, sky (with a glow that eases in below a row), vn, ease,
whole, colours, beat. Its own: the ramps on_superior_dawn (the lake holding the sunrise) and on_giant (the headland in shade through the haze);
`heights` and `headland` (one ridge with gentle rises and saddles, cliffs only at its ends, talus), `far_land`, `sun`, `clouds`, `lake`, `mirror`, `glitter` (the sun's path), `ripples`, `sloop`, `gulls`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'sleeping-giant'
FRAMES, SPEED = 48, 200
META = {"title": "Sleeping Giant", "category": "nature",
        "description": "The Sleeping Giant, a long cliff-ended headland, lies across Lake Superior at sunrise, the sun rising over its ridge, a small sailboat on the still water and two gulls crossing. "
                       "#ontario #lakesuperior #pixelart"}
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








# ---- sky

def sky(T, stops, ramp='on_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift, from row) round the low sun, eased in over 8 rows below `from row`."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, below = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2) * ease((YY - below) / 8.0)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))



# ---- this design's own ramps
pk.register_ramps({
    # Lake Superior at sunrise, holding the sky: navy (0-2), blue (3-4), lilac (5-6), rose (7-8), peach (9-10)
    'on_superior_dawn': pk.make_ramp(['#0A1236', '#1A2858', '#363E78', '#6C5A90', '#C47E8C', '#FFC898']),
    # the headland against the sunrise, 25 km of haze between: ink violet (0-1), slate violet (2-3), mauve haze (4-6), pale haze (7-10)
    'on_giant': pk.make_ramp(['#16142E', '#272646', '#3C3A5E', '#5A5276', '#8A7494', '#C8A4B2']),
})
FINE = FINE + ('on_superior_dawn', 'on_giant')


# ---- the headland: one long continuous ridge across the bay, three broad rises with long gentle saddles between them, forested talus to the water, seen in shade with the sun rising behind it

# the ridge line as (column, rows over the waterline) on the face, straight between the points; the art version lifts it by ART_LIFT. Its tops slope a row in 3-6 columns; the only steep steps
# are its two ends: a short cliff at the left where the land runs on north, and the sheer cape at the right.
RIDGE = [(5, 1.0), (6, 5.2), (7, 6.6), (14, 8.8), (20, 8.0), (23, 6.8), (26, 6.8), (34, 10.0), (40, 9.4), (44, 7.2), (48, 7.0), (53, 8.2), (58, 8.2), (59, 7.6),
         (60, 1.4), (61, 0.0), (64, 0.0)]
ART_LIFT = 1.3
SUN_X = 46.0


def heights(lift):
    """Each column's height over the waterline, in whole rows."""
    x = np.arange(N, dtype=float)
    hgt = np.interp(x, [p[0] for p in RIDGE], [p[1] for p in RIDGE]) * lift
    hgt[x < RIDGE[0][0]] = 0
    return np.round(hgt)


def headland(T, wl, lift, seed=71):
    """The headland from its ridge line to the waterline `wl`, seen in shade with the sun behind it: forest over talus, mottled in large soft patches, paling toward the foot where the morning
    haze lies on the water; bare rock a step lighter only on the steep ends, with dark upright joints at uneven places. Near the sun a broken 1 px rim of light along the top. Returns the mask and
    the top row per column."""
    hgt = heights(lift)
    top = np.where(hgt > 0, wl - hgt, wl + 1).astype(int)
    on = (YY >= top[None, :]) & (YY <= wl)
    dd = YY - top[None, :]
    tone = 1.5 - 0.02 * dd + 0.7 * (vn(XX / 2.5, YY / 1.5, 1.0, seed + 1) - 0.5)
    # the steep ends, where the next column stands three rows or more lower: bare cliff a step lighter down its height, a dark joint in every third column
    for x in range(N):
        for nb in (x - 1, x + 1):
            if 0 <= nb < N and hgt[x] - hgt[nb] >= 3:
                wall = on[:, x] & (dd[:, x] <= hgt[x] - hgt[nb])
                tone[:, x] = np.where(wall, np.maximum(tone[:, x], 3.4 - 0.8 * (x % 3 == 1)), tone[:, x])
    foot = np.clip((YY - (wl - 3)) / 3.0, 0, 1)
    tone = tone + 1.4 * foot
    T.put(on, 'on_giant', whole(tone, 2))
    for x in range(N):
        if hgt[x] <= 0 or abs(x - SUN_X) > 8 or _hash(float(x), 3.0, seed + 4) < 0.2:
            continue
        T.dot(x, top[x], 'on_dusk', 9.6 - 0.1 * abs(x - SUN_X))
    return on, top


def far_land(T, wl, seed=73):
    """The low land beyond the headland's left end, where the peninsula runs on north: a pale hazy band two or three rows high."""
    top = wl - 1.4 - 1.4 * vn(XX / 3.0, 0 * XX, 1.0, seed) + 0.12 * np.maximum(XX - 6, 0)
    on = (YY >= np.round(top)) & (YY <= wl) & (XX <= 14)
    T.put(on, 'on_giant', 3.8)


def sun(T, x, y, r=3.0):
    """The sun just rising over the ridge's last saddle: a cream disc with a gold edge, its lower part hidden behind the ridge."""
    d = np.hypot(XX - x + 0.5, YY - y + 0.5)
    free = T.name == T.index('on_dusk')
    T.put(free & (d < r + 0.6), 'on_dusk', 9.2)
    T.put(free & (d < r - 0.2), 'on_lamp', 9.6)


def clouds(T, streaks, seed=75):
    """Thin level drifts of cloud, (row, x0, x1, thickness): dark violet above, their undersides lit rose and gold by the sun below the horizon."""
    for y0, x0, x1, th in streaks:
        mid = (x0 + x1) / 2
        half = (x1 - x0) / 2
        for x in range(x0, x1 + 1):
            k = 1 - ((x - mid) / half) ** 2
            rows = int(round(th * (0.5 + 0.5 * k) + 0.4 * (_hash(float(x), float(y0), seed) - 0.5)))
            for j in range(rows):
                y = y0 - j
                base = T.step[y, x]
                T.dot(x, y, 'on_dusk', base + (1.6 if j == 0 else 0.6 if j == 1 else -0.4))


# ---- the lake

def lake(T, wl, stops):
    on = YY > wl
    T.put(on, 'on_superior_dawn', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))
    return on


def mirror(T, wl, top, depth=0.6, seed=81):
    """The headland's mirror in the still lake: for each column a dark band under the waterline as deep as `depth` of the rock's height, laid in level rows broken in ragged lengths (each row slid a
    column on the swell), thinning with depth; the rim's light mirrored as a rose glint on its first row."""
    for x in range(N):
        h = wl - top[x]
        if h <= 0:
            continue
        reach = max(1, int(round(h * depth)))
        for j in range(1, reach + 1):
            y = wl + j
            if y >= N:
                break
            xs = int(np.clip(x + np.round(2.4 * (_hash(float(y), 0.0, seed) - 0.5)), 0, N - 1))
            if wl - top[xs] <= 0:
                continue
            far = j / max(1.0, reach)
            if vn(x / 7.0 + 0.4 * y, y / 1.2, 1.0, seed + 1) > 0.86 - 0.35 * far:
                continue
            T.dot(x, y, 'on_superior_dawn', 1.6 + 1.2 * far + 0.25 * (j == 1))


def glitter(T, x0, wl, p, seed=83):
    """The sun's path on the water below it: a solid gold streak for the first rows under the sun, then level dashes from smooth noise along each row (each row its own offset), on every
    second row below them, breaking up and widening toward us. The dashes are still in their places and their brightness moves slowly over them (16 poses a cycle), so nothing blinks. Lone pixels are dropped:
    single dots stacked on rows read as letters."""
    for y in range(wl + 1, N):
        dy = y - wl
        half = 0.9 + 0.22 * dy
        xs = [x for x in range(int(np.floor(x0 - half)), int(np.ceil(x0 + half)) + 1) if abs(x - x0 + 0.5) <= half]
        off = 37.0 * _hash(float(y), 1.0, seed)
        lit = [x for x in xs if dy <= 2 or dy % 2 == 0 and vn(x / 2.4 + off, 0.0, 1.0, seed + 1) > 0.26 + 0.016 * dy]
        lit = [x for x in lit if (x - 1 in lit) or (x + 1 in lit)]
        for x in lit:
            ph = vn(x / 3.0 + off, 0.0, 1.0, seed + 3)
            lift = 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + ph))
            base = 10.0 - 0.1 * dy - 0.6 * abs(x - x0 + 0.5) / max(1.0, half)
            T.dot(x, y, 'on_superior_dawn', whole(base - 1.0 + 1.0 * lift, 2))


def ripples(T, rows, seed=85):
    """A few long thin lines of light on the open water, each (row, x0, x1): the sky caught on the lake's slow swell, level, still and broken."""
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if vn(x / 5.0, float(y), 1.0, seed) > 0.3 and T.name[y, x] == T.index('on_superior_dawn') and T.step[y, x] < 5.5:
                T.dot(x, y, 'on_superior_dawn', T.step[y, x] + 1.0)


# ---- the sailboat, a sloop heading left (its bow on the left), about 750 m out: 9 px on the water, the mast 10 rows over it, the sails pale against the dark headland.
# j jib, S mainsail lit edge s its shade, m mast, h hull, H its lit top edge
SLOOP = ['....m....',
         '...jmS...',
         '...jmS...',
         '..jjmSs..',
         '..jjmSs..',
         '.jjjmSSs.',
         '.jjjmSSs.',
         'jjjjmSSSs',
         'HHHHHHHHh',
         '.hhhhhh..']
SLOOP_INK = dict(j=('on_white', 3.2), S=('on_white', 5.4), s=('on_white', 2.6), m=('on_white', 1.6), h=('on_steel', 1.4), H=('on_white', 4.0))


def sloop(T, x, wl):
    T.sprite(SLOOP, x, wl, SLOOP_INK)
    # its mirror: the hull's dark row, then the sails' pale light in two short broken rows
    for i in range(1, 9):
        T.dot(x + i, wl + 1, 'on_superior_dawn', 1.0)
    for i, (dy, a, b) in enumerate(((2, 2, 7), (3, 3, 5), (5, 4, 6))):
        for xx in range(x + a, x + b + 1):
            if (xx + dy) % 4 != 0:
                T.dot(xx, wl + dy, 'on_superior_dawn', 6.2 - 0.6 * i)


# ---- the gulls: two herring gulls crossing from right to left, 6-7 px across the wings (1.4 m at about 160 m), pale on the sky. A shallow, uneven "v" whose wings change through the flight:
# raised, a shallow v, and level with the tips down; the body one pixel brighter at the joint.
GULL = {'up': ['w.....',
               '.w...w',
               '..wWw.'],
        'v': ['ww...w',
              '..wWw.'],
        'down': ['.wwWw..',
                 'w....w.']}
GULL_INK = dict(w=('on_birch', 7.6), W=('on_birch', 9.2))
FLAP = ('v', 'up', 'v', 'down')
LAP = 128


def gulls(T, lanes, p):
    """Each lane (start column, row, phase): the gull flies left 4 px a pose round a 128-column lap, so it crosses once a loop and is out of sight for the rest; its wings go v, up, v, down."""
    for x0, y, ph in lanes:
        x = (x0 - 4 * p) % LAP - 16
        if x < -10 or x > N:
            continue
        kind = FLAP[(p + ph) % len(FLAP)]
        T.sprite(GULL[kind], x, y, GULL_INK)


# ---- the plan of each version

PLAN = {
    True: dict(wl=40, lift=ART_LIFT, sky=[(0, 2.6), (12, 4.2), (24, 5.8), (33, 7.2), (40, 8.8)], glow=(SUN_X, 33, 12.0, 1.2, 14),
               lake=[(41, 6.6), (45, 5.4), (52, 4.2), (63, 3.0)], clouds=[(10, 0, 22, 3), (17, 36, 63, 3), (21, 4, 16, 2)],
               ripples=[(50, 2, 22), (55, 18, 40), (60, 0, 14), (58, 52, 63)], sloop=(14, 46), gulls=((46, 18, 0), (62, 22, 1))),
    False: dict(wl=44, lift=1.0, sky=[(0, 2.0), (25, 4.4), (31, 5.8), (38, 7.4), (44, 8.8)], glow=(SUN_X, 40, 10.0, 1.2, 26),
                lake=[(45, 6.4), (49, 5.2), (56, 4.0), (63, 3.2)], clouds=[],
                ripples=[(55, 24, 42), (60, 2, 18)], sloop=(13, 50), gulls=((46, 30, 0), (62, 31, 1))),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], 'on_dusk', P['glow'])
        clouds(T, P['clouds'])
        wl = P['wl']
        far_land(T, wl)
        _, top = headland(T, wl, P['lift'])
        sun(T, SUN_X, wl - np.round(7.0 * P['lift']) - 1.5)
        lake(T, wl, P['lake'])
        mirror(T, wl, top)
        ripples(T, P['ripples'])
        sloop(T, *P['sloop'])
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    glitter(T, SUN_X, P['wl'], p)
    gulls(T, P['gulls'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'giant')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 45)) >= 4.55
    skies = {'superior sunrise': [(y, pk.shade('on_dusk', min(4.4, float(np.interp(y, *zip(*PLAN[False]['sky'])))))) for y in (0, 8, 16, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
