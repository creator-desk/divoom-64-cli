"""georgian-bay-grotto: a sea-cave grotto in white limestone on Georgian Bay, the water glowing turquoise from below, cedars, two small swimmers on the ledge; Ontario, on a 64x64 LED panel.

The picture. A clear September day at the Grotto on the Bruce Peninsula, seen from the water just off the shore. A cliff of white dolostone stands on the left in a few thick beds, the upper jutting over
the lower, grey blue under its ledges, with eastern white cedars clinging to its top, their roots over the rock and one leaning out over the edge. At its foot the grotto opens, wider than tall under a broken ledge:
dark inside, its lower walls lit teal, the water within glowing turquoise from below where the light comes in through the drowned passage, and the glow spills out round the mouth in broken bands.
On a flat ledge beside it two swimmers rest: one stands looking into the cave, one sits on the edge with feet over the water. To the right the bay runs out deep blue to a far headland.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the swimmers at rest. The sitting swimmer kicks the water three times and small
rings spread from the feet; the standing one points into the cave and lowers the arm; quiet again. The pale bands on the water drift slowly right all loop.

The face. The sky holds the clock; the cliff and its cedars rise high only in the left side columns and keep below row 28 between them. The cave, the ledge, the swimmers and the bay lie below.

Scale (a person is 1.7 m). The eye is 2 m above the water, the horizon on row H; a point Y m away lies 2 f / Y rows under it, f = 150 px. The ledge is 30 m off, 5 px a metre: a standing swimmer is
9 rows, a sitting one 5 rows over the ledge with the shins hanging over it. The cliff's foot is about 40 m off, 3.75 px a metre: the grotto's mouth about 8 m wide is 31 px and 2.5 m high 9 rows;
the cliff is 9 m high, its cedars 2 to 3 m.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pairs, the on_* ramps, Tones, poly, uncross, inks, curve, veil, sky, far_hills, lake, vn, ease, whole, colours, beat.
Its own: the ramp on_grotto_glow; `cliff` (dolostone in a few thick, overhanging beds), `cave`, `water` (the glow and drifting bands), `shelf`, `cedar` and `fringe`, `bay`, the swimmers and their `rings`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'georgian-bay-grotto'
FRAMES, SPEED = 48, 200
META = {"title": "The Grotto", "category": "nature",
        "description": "A sea cave opens in the white limestone cliff of the Grotto on Georgian Bay, its water glowing turquoise from below, cedars clinging to the clifftop and two small swimmers resting on the ledge. "
                       "#ontario #georgianbay #pixelart"}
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


def far_hills(T, ridges, foot):
    """Far rounded hills in haze, each a skyline of (x, row) points and a step: the farthest palest; each ridge darkens a little toward its foot and carries a faint warm wash of autumn on its crown."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        dd = YY - top
        wash = vn(XX / 3.0, YY / 1.5, 1.0, 34 + i) > 0.62
        T.put(on, 'on_haze', whole(step - 0.08 * dd + 0.5 * wash, 4))




def lake(T, top, stops):
    """The lake from the far shore down: dark still blue, (row, step) stops paling a little toward the far shore where it holds the sky."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    on = YY >= top
    T.put(on, 'on_lake', whole(s, 4))
    return on




# ---- The Grotto's own: the glow of the water lit from below
pk.register_ramps({
    # the grotto's glow, water lit from beneath through the drowned passage: deep teal shade (0-2), emerald teal (3-5), glowing turquoise (6-8), pale (9-10)
    'on_grotto_glow': pk.make_ramp(['#06222E', '#08525A', '#0C8A86', '#28C8B2', '#86F0D6', '#E6FFF4']),
})


# ---- the cliff

def cliff(T, top, edge, foot, beds, cracks, streaks, seed=5):
    """A cliff of white dolostone from its top line (x, row points) down to the waterline `foot`, its right side at `edge` (row, x points). It stands in a few thick beds of unlike heights:
    `beds` gives the top row of each bed under the first and how far it is set out (+) or back (-) from the edge, the upper beds jutting over the lower, the lowest undercut and darkest. Under each
    overhang the bed below lies in deep grey-blue shadow, darkest at the ledge. The faces are weathered: tone drifting softly within a bed, never block by block; small pits; a few long, faint
    streaks of water and lichen (x, first row, length) running down. Only a few long cracks (x, first row, last row) run through several beds, wandering a column. Along the waterline a ragged dark notch is worn out of the foot. Returns the mask."""
    line = curve(top, XX) + np.round(1.6 * (vn(XX / 1.5, 0 * XX, 1.0, seed + 7) - 0.5))
    ex = curve(edge, YY)
    rows = [int(np.floor(min(p[1] for p in top))) - 2] + [r for r, _ in beds] + [foot + 1]
    juts = [0] + [j for _, j in beds]
    n = len(rows) - 1
    soft = vn(XX / 6.0, YY / 4.0, 1.0, seed) - 0.5
    fine = vn(XX / 1.5, YY / 1.5, 1.0, seed + 1) - 0.5
    wav = [np.round(3.2 * (vn(XX / 7.0, 0 * XX + i, 1.0, seed + 2) - 0.5) + 1.0 * (vn(XX / 2.0, 0 * XX + i, 1.0, seed + 6) - 0.5)) for i in range(n + 1)]
    on = np.zeros((N, N), bool)
    for i in range(n):
        b0 = rows[i] + (wav[i] if 0 < i else 0)
        b1 = rows[i + 1] + (wav[i + 1] if i + 1 < n else 0)
        right = ex + juts[i] + np.round(1.6 * (vn(0 * XX, YY / 1.3, 1.0, seed + 3 + i) - 0.5))
        here = (YY >= b0) & (YY < b1) & (YY >= line) & (XX <= right)
        on |= here
        d = YY - b0
        base = 5.8 - 1.5 * i / max(1, n - 1)
        T.put(here, 'on_limestone', whole(base + 1.6 * soft + 0.5 * fine - 0.03 * d, 2))
        if i:
            T.put(here & (d < 1), 'on_greystone', whole(1.6 + 0.6 * fine, 2))
            T.put(here & (d >= 1) & (d < 3), 'on_greystone', whole(3.2 + 0.6 * d + 1.0 * soft, 2))
        T.put(here & (d >= 3) & (vn(XX / 0.9, YY / 0.9, 1.0, seed + 4) > 0.86) & (soft < 0.1), 'on_limestone', whole(base - 1.4 + soft, 2))
        T.put(here & (XX > right - 2.5) & (d >= 1), 'on_greystone', whole(4.0 + 0.8 * soft, 2))
    T.put(on & (YY == np.round(line)), 'on_limestone', 7.4)
    T.put(on & (YY == np.round(line) + 1), 'on_limestone', whole(6.4 + soft, 2))
    # a few long, faint streaks of water and lichen (x, first row, length), none over the cave
    for sx, y0, ln in streaks:
        t = np.clip((YY - y0) / ln, 0, 1)
        T.put(on & (XX == sx) & (YY >= y0) & (YY < y0 + ln) & (T.name == T.index('on_limestone')), 'on_greystone', whole(4.6 + 1.0 * t, 2))
    # the long cracks
    for x, r0, r1 in cracks:
        cx = x + np.round(3.0 * (vn(0 * XX + x, YY / 4.0, 1.0, seed + 14) - 0.5) + (YY - r0) / 7.0)
        run = on & (YY >= r0) & (YY <= r1)
        T.put(run & (XX == cx), 'on_greystone', 1.8)
        T.put(run & (XX == cx + 1) & (T.name == T.index('on_limestone')), 'on_limestone', whole(3.8 + soft, 2))
    # the notch worn along the waterline
    h = 1 + np.round(2.4 * vn(XX / 3.0, 0 * XX, 1.0, seed + 15))
    T.put(on & (YY > foot - h), 'on_greystone', whole(1.4 + 0.8 * fine + 0.3 * (foot - YY), 2))
    return on


def cave(T, mouth, wl, seed=9):
    """The grotto's mouth at the cliff's foot, polygon `mouth` of (x, row): an opening wider than tall whose roof is the underside of the overhanging bed above, uneven and lower at its right end,
    dark along its edge, the bed going on across above it; its right side a broken buttress of rock. Inside, dark grey-blue rock;
    only the walls just over the water catch the teal light thrown up by it; the water inside, seen to the back of the cave, glows turquoise from below, brightest at the back where the light comes in,
    in level bands broken in ragged lengths. One opening, never round, with no pale spikes at its edges."""
    on = poly(mouth)
    rim = np.roll(on, -1, 0) & ~on
    T.put(rim, 'on_greystone', 1.2)
    T.put(np.roll(rim, -1, 0) & ~on & ~rim, 'on_greystone', 2.6)
    tex = vn(XX / 1.6, YY / 1.0, 1.0, seed) - 0.5
    xs = [p[0] for p in mouth]
    mid = (min(xs) + max(xs)) / 2.0
    T.put(on, 'on_greystone', whole(0.8 + 0.8 * tex, 2))
    T.put(on & (YY >= wl - 5) & (YY < wl - 3), 'on_grotto_glow', whole(1.6 + 0.8 * (YY - wl + 5) + 0.6 * tex, 2))
    inside = on & (YY >= wl - 3) & (YY <= wl)
    band = vn(XX / 3.0, YY / 0.7, 1.0, seed + 3)
    back = np.clip(1 - np.abs(XX - mid) / 12.0, 0, 1)
    T.put(inside, 'on_grotto_glow', whole(5.0 + 2.6 * back - 0.5 * (wl - YY) - 1.4 * (band < 0.35), 2))
    return on


def water(T, top, glow, deep, p, solid, seed=21):
    """The bay below the cliff from row `top`, wherever no rock stands (`solid`): clear green water over drowned ledges near the rock, deep blue farther out (deep: a mask with a ragged edge); out of the
    cave mouth the turquoise glow from below spreads in a lobe that fades as it comes toward us, in level bands broken in ragged lengths. The pale bands (sunlight broken by the swell) drift right half
    a column a pose, 16 columns a loop. glow: (x0, x1, reach) under the mouth."""
    on = (YY >= top) & ~solid
    s = np.where(deep, 5.0 + 1.6 * np.clip((top + 8 - YY) / 8.0, 0, 1) - 0.02 * (YY - top), 3.2 - 0.04 * (YY - top))
    T.put(on & deep, 'on_lake', whole(s, 4))
    T.put(on & ~deep, 'on_shallows', whole(s, 2))
    x0, x1, reach = glow
    mid, half = (x0 + x1) / 2.0, (x1 - x0) / 2.0
    out = YY - top + 0.6 * (vn(XX / 3.0, YY / 1.5, 1.0, seed + 3) - 0.5)
    side = np.maximum(np.abs(XX - mid) - half, 0) / (3.0 + 1.5 * np.maximum(out, 0))
    g = np.clip(1 - out / reach, 0, 1) * np.clip(1 - side, 0, 1)
    wave = np.sin(2 * np.pi * ((XX - p / 2.0) / 16.0 + 1.7 * vn(0 * XX, YY / 0.8, 1.0, seed)))
    lit = (wave > 0.45) & (vn(XX / 3.0, YY / 0.7, 1.0, seed + 1) > 0.35)
    dark = (wave < -0.6) & (vn(XX / 3.0, YY / 0.7, 1.0, seed + 2) > 0.5)
    # the glow in level bands of ragged length: whole near the mouth, breaking up and thinning as it comes out
    bands = vn(XX / 5.0, YY / 0.6, 1.0, seed + 4) + 0.25 * (vn(XX / 1.5, YY / 0.6, 1.0, seed + 5) - 0.5)
    glowing = on & (bands > 1.05 - 1.4 * g) & (g > 0)
    T.put(glowing, 'on_grotto_glow', whole(3.4 + 3.0 * g + 1.0 * lit - 0.8 * dark, 2))
    T.put(on & ~glowing & (g > 0.45), 'on_shallows', whole(3.0 + 1.6 * g + 0.8 * lit, 2))
    T.put(on & (g <= 0.0) & ~deep & lit, 'on_shallows', whole(s + 0.8, 2))
    T.put(on & (g <= 0.0) & deep & lit, 'on_lake', whole(s + 0.8, 4))
    return on


def shelf(T, x0, x1, top, wl, seed=31):
    """The flat ledge the swimmers sit and stand on, a slab of limestone jutting from the cliff's foot: its top two rows lit, its front face down to the water with joints of grey blue, a dark wet line
    at the water. Its front edge runs level, its ends broken."""
    end = x1 - np.where(YY > top + 1, 1 + (YY - top) // 2, 0) + np.where(YY == top, -1, 0)
    on = (XX >= x0) & (XX <= end) & (YY >= top) & (YY <= wl)
    grain = vn(XX / 2.0, YY, 1.0, seed) - 0.5
    T.put(on, 'on_limestone', whole(4.8 + 0.6 * grain, 2))
    T.put(on & (YY <= top + 1), 'on_limestone', whole(7.0 - 0.8 * (YY - top) + 0.4 * grain, 2))
    for x in (x0 + 4, x0 + 11, x1 - 3):
        T.put(on & (XX == x) & (YY > top + 1), 'on_greystone', 2.0)
    T.put(on & (YY == wl), 'on_greystone', 1.4)
    T.put(on & (XX == end) & (YY > top), 'on_greystone', 3.6)


def cedar(T, x, foot, tall, lean=0.0, roots=3, seed=0):
    """An eastern white cedar clinging to the cliff top: a narrow, ragged cone of flat sprays, dark green with lit yellow-green sprays on its sunny left and dark gaps, its tip leaning `lean` columns
    out over the edge; at its foot a bare grey-brown trunk and roots running down over the rock."""
    top = foot - tall
    for j in range(roots):
        rx = x - roots // 2 + j * 2 - (roots > 2)
        for k in range(2 + (j + seed) % 2):
            T.dot(rx - (k if j < roots // 2 else -k) * 0.6, foot + 1 + k, 'on_wood', 2.2)
    T.dot(x, foot, 'on_wood', 3.2)
    k = np.clip((YY - top) / tall, 0, 1)
    cx = x + lean * (1 - k)
    w = 1.0 + 2.4 * k ** 0.6 + 1.0 * (vn(YY / 1.2, 0 * YY, 1.0, seed) - 0.5)
    on = (YY >= top) & (YY <= foot - 1) & (np.abs(XX - cx) <= w)
    gap = vn(XX / 1.1, YY / 1.4, 1.0, seed + 3) < 0.25
    spray = vn(XX / 2.0, YY / 0.8, 1.0, seed + 5) > 0.6
    tone = np.where(XX < cx - 0.3, 4.6, 3.2) + 1.4 * spray - 1.4 * gap
    T.put(on, 'on_pine', whole(tone, 2))


def fringe(T, top, x0, x1, tall=(6, 12), seed=40):
    """The cedar forest along the cliff top from column x0 to x1: unlike cedars close together, `tall` (least, most) rows, their feet on the cliff's top line (x, row points)."""
    x, i = float(x0), 0
    while x < x1:
        foot = int(np.round(curve(top, np.array([x]))[0])) - 1
        high = tall[0] + int((tall[1] - tall[0] + 1) * _hash(x, float(i), seed))
        high = tall[1] + 4 if x < 8 else high
        cedar(T, int(x), foot, high, lean=(_hash(x, 2.0, seed) - 0.5) * 2, roots=2 if i % 3 == 1 else 0, seed=seed + i)
        x += 3 + 3 * _hash(x, 1.0, seed)
        i += 1


def bay(T, horizon, haze, stops):
    """The open bay: a far headland in haze along the horizon, and the water down from it, (row, step) stops on `on_lake`."""
    far_hills(T, haze, horizon)
    lake(T, horizon + 1, stops)


# ---- the swimmers, 5 px a metre at 30 m: standing 9 rows (1.7 m), sitting 5 rows over the ledge with the shins hanging over its edge. Plain modest swimwear: a one-piece swimsuit; a swim shirt
# and swim shorts. The sun is on the left. h hair, s skin, S lit cheek, n neck, w W swimsuit (shade, lit), a arm, l L leg (shade, lit), t shorts, u shirt, U its lit side
SWIMMER = {
    # facing left toward the cave, deep brown skin, black hair, a teal one-piece
    'stand': ['.hh.',
              '.Ssh',
              '..n.',
              '.Ww.',
              '.Ww.',
              '.Ww.',
              '.Ll.',
              '.Ll.',
              '.Ll.'],
    # pointing into the cave, the near arm raised forward
    'point': ['.hh.',
              '.Ssh',
              '..n.',
              'aaw.',
              '.Ww.',
              '.Ww.',
              '.Ll.',
              '.Ll.',
              '.Ll.'],
    # sitting on the ledge's edge facing right over the bay, fair, brown hair, a red swim shirt and navy shorts, the shins hanging down
    'sit': ['.hh..',
            '.hsS.',
            '..n..',
            '.Uua.',
            '.Uua.',
            '.tttl',
            '....l',
            '....l'],
    'kick': ['.hh..',
             '.hsS.',
             '..n..',
             '.Uua.',
             '.Uua.',
             '.tttl',
             '....l',
             '.....l'],
}
INK_STAND = dict(h=('on_fur', 0.6), s=('on_skin', 3.0), S=('on_skin', 4.4), n=('on_skin', 2.4), a=('on_skin', 3.4), l=('on_skin', 2.6), L=('on_skin', 3.6), w=('on_teal', 3.4),
                 W=('on_teal', 5.0))
INK_SIT = dict(h=('on_fur', 3.6), s=('on_skin', 7.2), S=('on_skin', 8.4), n=('on_skin', 6.6), a=('on_skin', 7.4), l=('on_skin', 7.0), u=('on_red', 3.6), U=('on_red', 5.0),
               t=('on_denim', 1.6))


def rings(T, x, y, r):
    """Small rings on the water round a kicking foot, radius r (px): a pale broken oval."""
    if r <= 0:
        return
    d = np.hypot((XX - x) / (r + 0.5), (YY - y) / (0.5 * r + 0.5))
    T.put((np.abs(d - 1) < 0.25) & (YY >= y), 'on_shallows', 7.0)


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.4), (12, 6.8), (36, 8.2)], horizon=36,
        haze=[([(40, 33), (48, 32), (58, 33.5), (64, 33)], 6.8)],
        bay=[(37, 7.0), (46, 5.6), (64, 4.8)],
        cliff=dict(top=[(0, 9), (10, 8), (20, 10), (28, 11), (34, 14), (40, 19)], edge=[(14, 42), (44, 42)], foot=44, beds=[(22, -2), (33, -5)],
                   cracks=[(4, 12, 30), (21, 18, 36), (35, 24, 43)], streaks=[(2, 10, 9), (38, 13, 7), (1, 25, 6)]),
        mouth=[(5, 44), (5, 38), (7, 36), (9, 35), (18, 35), (24, 36), (29, 37), (32, 38), (31, 40), (33, 41), (32, 43), (34, 44)], wl=44,
        shelf=(38, 59, 42, 46),
        water=dict(top=44, glow=(5, 33, 8)), deep=(40, 54),
        fringe=(0, 33, (6, 12)), cedars=((37, 16, 7, 3.0, 3, 4),),
        stand=(43, 41), sit=(51, 41), feet=(56, 46)),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 7.4)], horizon=38,
        haze=[([(40, 35.5), (50, 35), (58, 36), (64, 35.5)], 6.8)],
        bay=[(39, 7.0), (46, 5.6), (64, 4.6)],
        cliff=dict(top=[(0, 16), (5, 22), (9, 30), (20, 31), (28, 32), (34, 34), (38, 36)], edge=[(30, 41), (46, 41)], foot=46, beds=[(28, -1), (39, -3)],
                   cracks=[(4, 20, 37), (33, 35, 45)], streaks=[(2, 19, 8), (7, 31, 6)]),
        mouth=[(9, 46), (9, 42), (11, 40), (14, 39), (22, 39), (27, 40), (31, 41), (30, 43), (32, 44), (31, 46)], wl=46,
        shelf=(37, 58, 44, 48),
        water=dict(top=46, glow=(9, 31, 7)), deep=(40, 52),
        fringe=(0, 31, (3, 5)), cedars=((36, 34, 4, 2.0, 3, 4),),
        stand=(42, 43), sit=(50, 43), feet=(55, 48)),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        bay(T, P['horizon'], P['haze'], P['bay'])
        rock = cliff(T, **P['cliff'])
        cave(T, P['mouth'], P['wl'])
        x0, x1, top, wl = P['shelf']
        shelf(T, x0, x1, top, wl)
        rock |= poly(P['mouth']) | ((XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= wl))
        T.rock = rock
        fringe(T, P['cliff']['top'], *P['fringe'])
        for c in P['cedars']:
            cedar(T, *c)
        uncross(T, keep=CALM if not art else None)
        _STILL[art] = T
    return _STILL[art]


# the story by pose: the seated swimmer kicks, the standing one points into the cave
KICK = (8, 9, 12, 13, 16, 17)
POINT = range(12, 22)


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    dx, dy = P['deep']
    deep = (YY > P['wl'] + 1 + 3 * vn(XX / 2.0, YY / 0.7, 1.0, 61)) | (XX > dx)
    water(T, P['wl'], P['water']['glow'], deep, p, still(art).rock & (YY <= P['wl']))
    sx, sy = P['stand']
    T.sprite(SWIMMER['point' if p in POINT else 'stand'], sx, sy, INK_STAND)
    qx, qy = P['sit']
    T.sprite(SWIMMER['kick' if p in KICK else 'sit'], qx, qy + 3, INK_SIT)
    fx, fy = P['feet']
    k = [q for q in KICK if q <= p]
    if k and p - k[-1] < 6 and p < 22:
        rings(T, fx, fy, 1 + (p - k[-1]) // 2)
    uncross(T, lum=10, rounds=2)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'grotto')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'georgian bay day': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
