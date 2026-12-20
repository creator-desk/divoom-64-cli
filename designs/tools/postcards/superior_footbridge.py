"""superior-footbridge: hikers cross a swaying footbridge over a river mouth on Lake Superior, waves pounding the rocks, dark spruce and gold birch; Ontario, on a 64x64 LED panel.

The picture. An October afternoon of broken cloud on the north shore of Lake Superior, seen from the river's bank a little upstream of its mouth. A small suspension footbridge crosses the mouth
from bank to bank: a level timber deck running into the trees at both edges, two timber towers, one cable dipping between their tops and a hanger every metre down to the deck. Beyond it the
river opens between two low points of pink granite onto the lake's deep blue and a long horizon. Two hikers with packs walk across it. Dark spruce stand on both banks, a gold birch on the right
and low red blueberry and sumac on the rock; the near banks are rounded granite shelves stepping down into the dark river under the bridge.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the hikers mid-span, a wave bursting on the right point behind them. They walk on into the trees on the
right and come round again from the left, 2 px a pose, 64 px a loop. Each burst is the end of a crest that runs in over the lake; its surge rolls on under the bridge toward us as a raised band
with a ragged foam front and strikes a near bank, throwing a smaller splash up the rock and white water along its foot. Two waves a loop, on the right point and then the left, each striking
the opposite near bank. Between them the lake's swell runs in under the bridge as soft bands.

The face. The sky holds the clock; the bridge's towers stand at the side columns and its cable stays under row 28, the deck and all that moves lie lower. Nothing at x 10-54 above row 28
changes.

Scale (a person is 1.7 m). The bridge 5 px a metre: a hiker is 9 rows, the span between the towers 48 px (9.6 m), the towers 22 rows (4.4 m) over the deck, the cable 11 rows (2.2 m) over it at
mid-span, two rows over the hikers' heads; hangers every 5 px. The bridge is laid out as distances from its middle line, so towers, cable and hangers are exactly symmetric and evenly spaced. The
deck is level: one row for its whole width in every pose. The bridge is drawn still; its sway is left out, because a deck that moves by a pixel reads as broken.

Ramps (on_*) and helpers copied from the opener, algonquin_canoe_maples.py on ontario-a. New here: `bridge`, the hikers (`WALK`, `HIKERS`), `shelf`, `wet_line` and `boulder` (near granite), `burst` (a low
broken spray fan that collapses into foam), `crest`, `surge`, `foliage` (loose birch leaves), `shrubs` (red scrub in a flat band), `screen` (the trees' foot that hides the deck's ends and the hikers going round)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'superior-footbridge'
FRAMES, SPEED = 48, 200
META = {"title": "Superior Footbridge", "category": "nature",
        "description": "Two hikers cross a small suspension footbridge over a river mouth on Lake Superior on an October afternoon, as waves burst on the pink granite points and surge in "
                       "under the bridge, between dark spruce and a gold birch. #ontario #autumn #pixelart"}
# the series' text pair for pale skies
TEXT = ('#0A1E4C', '#4E1248')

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








# ---- sky and far hills

def sky(T, stops, ramp='on_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift) round the low sun's side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cumulus(T, lobes, base, ramp='on_overcast', seed=3):
    """A cloud of hand-laid lobes (column, row, radius across, radius up, step), each lit at its upper right with a knobbed edge, cut level on `base` with a shaded underside."""
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed)
        face = np.hypot(u - 0.42, v + 0.6)
        here = (d < 1) & (YY <= base)
        T.put(here, ramp, whole(np.clip(step + np.select([face < 0.5, face < 0.9, face < 1.3], [1.6, 0.6, -0.6], -1.6), 0.5, 9.8), 2))
        cloud |= here
    T.put(cloud & (YY >= base - 1), ramp, max(0.5, min(s for *_, s in lobes) - 2.0))





def spruce(T, x, foot, tall, seed=0):
    """A tall near spruce: a dark spire with level tiers of branches stepping out and back, a lit edge on the right, a few rows of bare trunk at its foot."""
    top = foot - tall
    widest = 0
    for y in range(int(top), int(foot) + 1):
        k = (y - top) / tall
        if k > 0.94:
            T.dot(x, y, 'on_wood', 1.6)
            continue
        w = 0.6 + 3.6 * k * (0.75 + 0.5 * ((y + seed) % 3 == 0))
        # near the tip it only widens downward, so no wider row stands out from the stem as a cross
        if k < 0.3:
            w = max(w, widest)
        widest = max(widest, int(w))
        for dx in range(-int(w), int(w) + 1):
            edge = dx >= int(w) - 0
            T.dot(x + dx, y, 'on_spruce', 3.4 if edge and dx > 0 else 1.0 if dx < 0 else 2.0)


# ---- the footbridge, laid out as distances from its middle line (between columns 31 and 32), so that every piece is plotted at 31.5 - d and 31.5 + d and the bridge is exactly symmetric.
# Scale 5 px a metre on the bridge: a hiker is 9 rows (1.7 m); the span between the towers 48 px (9.6 m); the towers stand 22 rows (4.4 m) over the deck; the cable dips to 11 rows (2.2 m) over
# the deck at mid-span, two rows over the hikers' heads; a hanger every 5 px (1 m).
TOWER_D = (24.5, 25.5)            # the towers' two columns, 6-7 and 56-57
HANGER_D = (2.5, 7.5, 12.5, 17.5)  # the hangers, 29 34, 24 39, 19 44, 14 49
CABLE_D = 23.5                    # the cable leaves each tower's inner column at 8 and 55


def mirrored(d):
    return int(round(31.5 - d)), int(round(31.5 + d))


def cable_row(d, top, mid):
    """The cable's row at distance d from the middle: a parabola from the towers' tops to its lowest point, the same on both sides."""
    return int(round(mid - (mid - top) * (min(d, CABLE_D) / CABLE_D) ** 2))


def bridge(T, D, top, mid):
    """The suspension footbridge: a level deck of three rows on row D (lit planks, the stringer, its shadow) running into the banks at both edges; two timber towers, each lit on its right;
    one main cable from tower top to tower top with a backstay out to each bank; hangers from the cable to the deck's top, each ending on the deck so nothing crosses."""
    for x in range(N):
        T.dot(x, D, 'on_wood', 6.4)
        T.dot(x, D + 1, 'on_wood', 3.2)
        T.dot(x, D + 2, 'on_wood', 1.4)
    for d in np.arange(0.5, CABLE_D + 0.01, 1.0):
        y = cable_row(d, top, mid)
        for x in mirrored(d):
            T.dot(x, y, 'on_steel', 2.6)
    for d in HANGER_D:
        y0 = cable_row(d, top, mid)
        for x in mirrored(d):
            for y in range(y0 + 1, D):
                T.dot(x, y, 'on_steel', 4.4)
    # the backstays, out and down from the towers' tops to anchors in the banks (mostly behind the trees)
    for j in range(1, 8):
        for x in mirrored(TOWER_D[1] + j):
            T.dot(x, top + j, 'on_steel', 2.6)
    for y in range(top, D + 5):
        xl, xr = mirrored(TOWER_D[1])       # 6 and 57: the outer columns
        il, ir = mirrored(TOWER_D[0])       # 7 and 56: the inner columns
        # the sun is on the right: each tower's right column lit
        T.dot(xl, y, 'on_wood', 2.4)
        T.dot(il, y, 'on_wood', 5.0)
        T.dot(ir, y, 'on_wood', 2.4)
        T.dot(xr, y, 'on_wood', 5.0)


# ---- the hikers, 5 px a metre, side on and walking right, a pack on the back. 9 rows: hair, face (the back of the head hair, a lit cheek, a soft eye in front), neck, three rows of jacket with
# a sleeve two rows thick, a row of hips and two of legs and boots. h hair, e soft eye, S lit cheek in front, n neck, p pack, j J jacket (shade, lit), a sleeve, t T legs (far, near), b boots
WALK = {
    'stride': ['.hhh.',
               '.heS.',
               '..n..',
               'pjjJ.',
               'pjjJa',
               'pjjJa',
               '.ttT.',
               '.t..T',
               'b...b'],
    'pass': ['.hhh.',
             '.heS.',
             '..n..',
             'pjjJ.',
             'pjjJa',
             'pjjJa',
             '.ttT.',
             '..tT.',
             '..bb.'],
}
CYCLE = ('stride', 'pass', 'stride', 'pass')
HIKERS = (
    # leading: deep brown skin, black hair, a red jacket, khaki trousers, a plum pack
    dict(start=30, phase=0, ink=dict(h=('on_fur', 0.6), S=('on_skin', 4.4), e=('on_skin', 2.6), n=('on_skin', 3.2), p=('on_plum', 2.2), j=('on_red', 3.4), J=('on_red', 4.8),
                                      a=('on_red', 3.0), t=('on_wood', 3.8), T=('on_wood', 5.0), b=('on_fur', 0.4))),
    # following: fair skin, brown hair, a yellow jacket, charcoal trousers, a teal pack
    dict(start=19, phase=1, ink=dict(h=('on_fur', 3.0), S=('on_skin', 8.6), e=('on_skin', 6.0), n=('on_skin', 7.4), p=('on_teal', 2.4), j=('on_yellow', 4.6), J=('on_yellow', 6.4),
                                      a=('on_yellow', 4.0), t=('on_steel', 1.2), T=('on_steel', 2.4), b=('on_fur', 0.4))),
)
LAP = 64        # a hiker walks 2 px a pose: 64 px in the loop's 32 poses, hidden in the trees at both ends while it goes round


def hikers(T, D, p):
    for h in HIKERS:
        x = (h['start'] + 2 * p) % LAP - 6
        T.sprite(WALK[CYCLE[(p + h['phase']) % 4]], x, D - 1, h['ink'])


# ---- the rock: two low points of pink granite at the river's mouth behind the bridge, and the near banks in front

def granite(T, on, top, seed, lit=7.0, face=4.8, cracks=5.0):
    """Granite over the mask `on`, its skyline row per column `top`: a lit top two rows deep, a darker face below with upright grey-blue cracks that break, a mottle of half steps."""
    dd = YY - top
    tone = np.where(dd < 2, lit - 0.6 * dd, face - 0.25 * (dd - 2)) + 0.6 * (vn(XX / 2.0, YY, 1.0, seed) - 0.5)
    T.put(on, 'on_granite', whole(np.clip(tone, 2.4, 9), 2))
    crack = on & (dd >= 2) & (np.abs(((XX + 0.25 * YY + 7 * seed) % cracks) - cracks / 2) < 0.5) & (vn(XX, YY / 3.0, 1.0, seed + 1) > 0.42)
    T.put(crack, 'on_granite', 2.0)


def skyline(on):
    """The first row of a mask in each column, as an N x N array (N where the column is empty)."""
    col = np.where(on.any(0), on.argmax(0), N)
    return np.broadcast_to(col[None, :], (N, N)).astype(float)


def far_points(T, P):
    for i, pts in enumerate(P['points']):
        on = poly(pts)
        granite(T, on, skyline(on), 70 + i)
    for x0, x1, h in P['scrub']:
        for x in range(x0, x1 + 1):
            yb = int(np.argmax(T.name[:, x] == T.index('on_granite')))
            hh = int(round(h * (0.6 + 0.6 * _hash(float(x), 1.0, 73)) * (1 - abs((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1)) ** 2)))
            for j in range(hh):
                T.dot(x, yb - 1 - j, 'on_scrub', 5.0 - 1.2 * j + (1.2 if (x + j) % 3 == 0 else 0.0))


def shelf(T, x0, x1, top, foot, side, tone, seed):
    """One near shelf of granite, from the panel's edge out to its rounded end toward the river (`side` +1 the river to its right): a lit top two rows deep, a face below it a little lit at
    the end that faces the sun (on the right) and cool at the other, one long wandering crack along the face, a wet dark band at its waterline."""
    edge = np.where(YY < top + 3, x1 - (3 - (YY - top)) ** 2 / 3.0, x1) if side > 0 else np.where(YY < top + 3, x1 + (3 - (YY - top)) ** 2 / 3.0, x1)
    tilt = top - side * 0.12 * (XX - x1) - 0.8 + np.round(0.9 * vn(XX / 2.5, 0 * XX + seed, 1.0, seed + 5))
    on = (YY >= tilt) & (YY < foot) & ((XX <= edge) if side > 0 else (XX >= edge)) & ((XX >= x0) if side > 0 else (XX <= x0))
    top = np.round(tilt)
    d = np.abs(XX - edge)
    rim = (1.4 if side > 0 else 0.4) * np.exp(-d / 3.0)
    t = np.where(YY - top < 2, tone + 2.4 - 0.6 * (YY - top), tone + rim - 0.1 * (YY - top)) + 0.6 * (vn(XX / 3.0, YY / 2.0, 1.0, seed) - 0.5)
    T.put(on, 'on_granite', whole(np.clip(t, 2.2, 9), 2))
    if foot - top.max() >= 8:
        # one long crack running down and out along the face, broken
        cy = top + 3 + 0.35 * np.abs(XX - x0)
        crack = on & (np.abs(YY - cy) < 0.5) & (d > 1.5) & (vn(XX / 2.0, 0 * XX + seed, 1.0, seed + 3) > 0.3)
        T.put(crack, 'on_granite', 2.4)
    return on


def wet_line(T):
    """Where the near granite meets the river: the rock's last two pixels beside the water a wet dark band, and the row of water at its foot a step darker."""
    g, w = T.name == T.index('on_granite'), T.name == T.index('on_lake')
    near = np.roll(w, 1, axis=1) | np.roll(w, -1, axis=1) | np.roll(w, -1, axis=0)
    beside = g & near & (YY > PLAN_D[0] + 3)
    inner = g & ~beside & (np.roll(beside, 1, axis=1) | np.roll(beside, -1, axis=1)) & (YY > PLAN_D[0] + 3)
    T.step[beside] = np.minimum(T.step[beside], 1.2)
    T.step[inner] = np.minimum(T.step[inner], 2.6)
    under = w & np.roll(g, 1, axis=0) & (YY > PLAN_D[0] + 3)
    T.step[under] = np.maximum(T.step[under] - 1.0, 3.0)


def boulder(T, x, y, a, b, tone, seed):
    """A rounded boulder in the river, lit at its upper right, its foot dark and wet."""
    u, v = (XX - x) / a, (YY - y) / b
    d = np.hypot(u, v) + 0.12 * (vn(XX, YY, 1.5, seed) - 0.5)
    on = (d < 1) & (YY <= y + 0.4 * b)
    lit = np.hypot(u - 0.45, v + 0.55)
    T.put(on, 'on_granite', whole(np.select([lit < 0.6, lit < 1.0], [tone + 2.0, tone + 0.8], tone - 0.6), 2))
    T.put(on & (YY >= y + 0.4 * b - 1), 'on_granite', 1.6)


def near_banks(T, P):
    PLAN_D[0] = P['D']
    for i, (x0, x1, top, foot, side, tone) in enumerate(P['shelves']):
        shelf(T, x0, x1, top, foot, side, tone, 80 + i)
    for i, b in enumerate(P['boulders']):
        boulder(T, *b, 90 + i)
    wet_line(T)


PLAN_D = [0]


# ---- water

def lake(T, top, bottom, stops, caps, seed=91):
    """Lake Superior from the horizon to the bridge: deep blue, paler toward the horizon, a few short whitecaps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put((YY >= top) & (YY <= bottom), 'on_lake', whole(s, 4))
    for y, x0, x1 in caps:
        for x in range(x0, x1 + 1):
            T.dot(x, y, 'on_lake', 7.6 if _hash(float(x), float(y), seed) > 0.3 else 6.8)


def river(T, P, p, seed=93):
    """The river's mouth under the bridge: dark cold water, and the lake's swell running in toward us as soft bands, nearer ones farther apart, twice a loop; a few long pale streaks."""
    D, H = P['D'], P['H']
    s = np.interp(YY, [r for r, _ in P['river']], [v for _, v in P['river']])
    dist = 30.0 / np.maximum(1.0, YY - H)
    amp = 0.6 * np.clip((YY - D - 3) / 6.0, 0, 1)
    band = amp * np.cos(2 * np.pi * (1.6 * dist + 2.0 * p / BEATS))
    T.put(YY >= D + 3, 'on_lake', whole(s + band + 0.3 * (vn(XX / 7.0, YY / 1.2, 1.0, seed) - 0.5), 4))
    for y, x0, x1 in P['streaks']:
        for x in range(x0, x1 + 1):
            if _hash(float(x), float(y), seed + 1) > 0.22:
                T.dot(x, y, 'on_lake', 6.2)


# ---- the waves: a crest runs in over the lake and bursts on a point's tip; its surge rolls on into the mouth under the bridge toward us and bursts again on a near rock

# the drops thrown up and out of a burst: (angle from straight up toward the open water, how far beyond its rim as a share of its size)
DROPS = ((-0.7, 1.3), (0.2, 1.35), (1.0, 1.25))


def burst(T, at, side, size, rel, seed):
    """A wave bursting on rock at `at`, the open water to `side`: a low spray fan wider than tall, rooted on the rock face where the wave hits and opening out over the water, mostly broken
    white and pale blue-grey with the water showing through it, a few drops thrown up and out; then it collapses into a foam patch on the water at its foot that spreads and fades over four
    poses. rel: the pose since the wave hit; at 0 only the white water where it strikes."""
    if not 0 <= rel < 7:
        return
    bx, by = at
    w, h = size
    cx = bx + side * 0.3 * w
    lake_i = T.index('on_lake')
    if 1 <= rel < 3:
        g = (1.0, 1.0, 0.85)[rel]
        u, v = (XX - cx) / (w * g), (by - YY) / (h * g)
        turn = np.arctan2(u, np.maximum(v, 1e-3))
        rim = 1 - 0.3 * vn(turn * 6.0 + 2 * seed, 0 * XX + rel, 1.0, seed + 21)
        on = (v >= 0) & (np.hypot(u, v) < rim)
        # gaps run out along rays from the root, so the water shows through between streaks of spray
        rays = vn(turn * 7.0 + 3 * seed, np.hypot(u, v) * 2.5 + rel, 1.0, seed + 23)
        holes = (rays > 0.68 - 0.1 * rel) | (vn(XX / 1.3 + seed, YY / 1.3 + 2 * rel, 1.0, seed + 29) > 0.78 - 0.08 * rel)
        on &= ~holes
        # no spray pixel touching the rest only at its corners, so the holes never make a checker
        side4 = np.roll(on, 1, 0) | np.roll(on, -1, 0) | np.roll(on, 1, 1) | np.roll(on, -1, 1)
        on &= side4
        # and no hole shaped like a plus: a gap with spray on all four corners is filled
        corners = np.roll(np.roll(on, 1, 0), 1, 1) & np.roll(np.roll(on, 1, 0), -1, 1) & np.roll(np.roll(on, -1, 0), 1, 1) & np.roll(np.roll(on, -1, 0), -1, 1)
        on |= corners
        # beside a hanger (drawn over the spray later) a one-pixel gap would leave the hanger crossed by spray at its corners: fill it
        for hx in [x for d in HANGER_D for x in mirrored(d)]:
            for c in (hx - 1, hx + 1):
                col = on[:, c].copy()
                on[1:-1, c] |= col[:-2] & col[2:]
        white = vn(XX / 1.8 + 3 * seed, YY / 1.5, 1.0, seed + 25) < 0.5
        tone = np.where(white, 8.6, 6.4) - 0.5 * (v > 0.75) - 0.6 * rel
        T.put(on & (YY >= 0), 'on_mist', whole(tone, 2))
        if rel == 1:
            for a, r in DROPS:
                ang = a * side
                rr = r + 0.15 * rel
                T.dot(cx + np.sin(ang) * w * rr, by - np.cos(ang) * h * rr + (rel - 1), 'on_mist', 7.6 - 0.8 * rel)
    # the foam at its foot: a low broken patch on the water, starting at the rock on each row and reaching out, spreading and fading
    k = max(0, rel - 2)
    reach = w * ((0.5 if rel == 0 else 1.0) + 0.3 * k)
    for y in range(int(by) - 1, int(by) + 3):
        if not 0 <= y < N:
            continue
        x = int(bx)
        while 0 <= x < N and T.name[y, x] != lake_i and abs(x - bx) < w:
            x += side
        if not (0 <= x < N) or T.name[y, x] != lake_i:
            continue
        length = int(round(reach * (1 - abs(y - by - 0.5) / 2.5)))
        for j in range(length):
            xx = x + side * j
            # gaps by position along the row, shifted a little row to row, so the patch breaks into uneven runs with no notches or checkers
            if 0 <= xx < N and T.name[y, xx] == lake_i and vn(xx / 2.3 + seed + 0.6 * y, float(k), 1.0, seed + 27) > 0.28 + 0.08 * k + 0.3 * (j > length - 3):
                T.dot(xx, y, 'on_mist', (7.4 if j < 2 and y == int(by) else 5.0 if j < length / 2 else 4.2) - 0.5 * k)


def crest(T, P, wave, rel):
    """The breaking wave's crest coming in over the lake, three poses before it hits: a broken pale line moving toward the point's tip."""
    D, H = P['D'], P['H']
    if not 0 <= rel < 3:
        return
    tx = wave['tip'][0]
    y = int(round(H + 1 + rel * (D - 3 - H) / 2.0))
    hangers = [x for d in HANGER_D for x in mirrored(d)]
    for x in range(N):
        # the line breaks a pixel either side of each hanger, so no hanger crosses it
        if T.name[y, x] != T.index('on_lake') or any(abs(x - hx) <= 1 for hx in hangers):
            continue
        near = 1 - abs(x - tx) / 22.0
        if near > 0 and _hash(float(x), float(wave['seed']), 5) < 0.55 + 0.45 * near:
            T.dot(x, y, 'on_mist', 6.2 + 1.2 * near)


def surge(T, P, wave, rel):
    """The wave's surge moving in under the bridge toward us: a band of raised water bowed toward us in the middle, and along its front one wavering line of foam, one or two rows thick,
    pale blue-grey with white on a few crest pixels and broken by uneven gaps; it comes down the panel faster as it nears and thins out."""
    t = rel - 3
    if t < 0:
        return
    y0 = P['D'] + 5 + 1.1 * t + 0.16 * t * t
    if y0 >= N + 3:
        return
    bow = 0.6 + 0.25 * t
    lake_i = T.index('on_lake')
    sd = float(wave['seed'])
    for x in range(N):
        fx = float(x)
        y = y0 + bow * (1 - ((x - 31.5) / 22.0) ** 2) + 1.4 * (vn(fx / 5.0, sd, 1.0, 97) - 0.5)
        yl = int(round(y))
        # the raised water behind the foam: lighter water, no foam
        for k in (-2, -1):
            yy = yl + k
            if 0 <= yy < N and T.name[yy, x] == lake_i:
                T.step[yy, x] = whole(min(7.0, T.step[yy, x] + 0.8 - 0.06 * t), 4)
        if vn(fx / 2.6 + 3 * sd, 0.7 * t, 1.0, 95) < 0.3 + 0.04 * t:
            continue
        thick = 2 if vn(fx / 3.3 + sd, 0.5 * t, 1.0, 99) > 0.55 else 1
        for k in range(thick):
            yy = yl + k
            if not (0 <= yy < N) or T.name[yy, x] != lake_i:
                continue
            crest = k == 0 and vn(fx / 1.7 + 7 * sd, 0.9 * t, 1.0, 101) > 0.8
            T.dot(x, yy, 'on_mist', (7.6 if crest else 4.8 if k == 0 else 3.8) - 0.12 * t)


# ---- the trees on the banks: dark spruce, a gold birch, low red shrubs on the rock



def foliage(T, ramp, lumps, seed, back=2.6):
    """Loose autumn leaves over the union of `lumps` (x, row, radius): broken clumps from large soft noise with sky showing through near the edge, deep in the middle, lit at the upper right of
    each lump."""
    env = np.zeros((N, N))
    lit = np.full((N, N), 9.0)
    for cx, cy, r in lumps:
        dd = np.hypot((XX - cx) / (1.2 * r), (YY - cy) / r)
        env = np.maximum(env, 1 - dd)
        lit = np.minimum(lit, np.hypot((XX - cx) / (1.2 * r) - 0.4, (YY - cy) / r + 0.5))
    n = vn(XX / 1.4, YY / 1.2, 1.0, seed)
    on = (env > 0) & (n > 0.62 - 0.9 * env)
    tone = np.select([lit < 0.5, lit < 0.95], [back + 4.6, back + 3.0], back + 1.2) + 0.8 * (vn(XX, YY, 1.0, seed + 1) > 0.7)
    T.put(on, ramp, whole(tone, 2))
    return on


def shrubs(T, x0, x1, row, seed):
    """Low red blueberry and sumac hugging the rock in a flat band, its foot on `row` (a shelf's top): one to three rows, a ragged top, deep wine inside and at the foot, crimson, rose where
    the sun catches."""
    for x in range(x0, x1 + 1):
        hgt = int(round(3.2 * vn(float(x) / 2.2, 0.0, 1.0, seed) - 0.4))
        for j in range(hgt):
            n = vn(float(x) / 1.5, float(j), 1.0, seed + 1)
            tone = 1.8 if j == 0 and n < 0.5 else 3.6 if n < 0.55 else 5.4 if j == hgt - 1 else 4.4
            T.dot(x, row - j, 'on_scrub', tone)


def screen(T, x0, x1, y0, y1):
    """Dark spruce boughs filling the trees' foot where the deck and the hikers go in, so a hiker is hidden there whole."""
    on = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put(on, 'on_spruce', whole(1.2 + 1.2 * (vn(XX / 1.5, YY / 1.0, 1.0, 107) > 0.55), 2))
    return on


def trees(T, P):
    S = P['trees']
    for x0, x1, y0, y1 in S['screens']:
        screen(T, x0, x1, y0, y1)
    x, top, foot = S['birch']
    for y in range(top, foot + 1):
        T.dot(x, y, 'on_birch', 7.4 if (y * 7 + 3) % 5 else 2.0)
    leaves = foliage(T, 'on_gold', S['birch_crown'], 111)
    uncross(T, keep=~leaves)
    for x, foot, tall, seed in S['spruces']:
        spruce(T, x, foot, tall, seed)
    for x0, x1, row, seed in S['shrubs']:
        shrubs(T, x0, x1, row, seed)


# ---- the plan of each version: shapes laid by hand (x, row), most of them from the deck's row D and the horizon's row H

def plan(art):
    D = 40 if art else 48
    H = D - 6
    P = dict(D=D, H=H, top=D - 22, mid=D - 11)
    P['sky'] = [(0, 5.0), (10, 6.2), (24, 7.2), (34, 7.6)] if art else [(0, 4.4), (4, 5.0), (26, 6.2), (42, 7.0)]
    P['clouds'] = ([([(18, 12, 5, 3, 6.4), (24, 10, 6, 4, 7.0), (31, 12, 5, 3, 6.6)], 14), ([(44, 6, 4, 2.4, 6.8), (49, 5, 3.5, 2.2, 7.2)], 7)] if art else
                   [])
    P['lake'] = [(H, 6.6), (D, 5.4)]
    P['caps'] = [(H + 2, 24, 27), (H + 4, 33, 35)]
    P['points'] = [[(0, H - 2), (6, H - 1), (12, H + 1), (16, H + 2.5), (19.5, D - 2), (21, D + 1), (0, D + 1)],
                   [(64, H - 3), (58, H - 2), (53, H), (48, H + 2), (44.5, D - 2), (43, D + 1), (64, D + 1)]]
    P['scrub'] = [(3, 7, 2.0), (13, 15, 1.6), (55, 59, 2.0), (49, 50, 1.4)]
    tops = (3, 8, 14) if art else (3, 7, 11)
    P['shelves'] = [(0, 12, D + tops[0], D + tops[1] + 3, 1, 4.8), (0, 16, D + tops[1], D + tops[2] + 3, 1, 4.6), (0, 20, D + tops[2], 64, 1, 4.4),
                    (63, 52, D + tops[0], D + tops[1] + 3, -1, 4.6), (63, 48, D + tops[1], D + tops[2] + 3, -1, 4.4), (63, 45, D + tops[2], 64, -1, 4.2)]
    P['boulders'] = [(23, D + 22, 3.2, 2.2, 4.6), (42, D + 20, 2.4, 1.6, 4.4)]
    P['river'] = [(D + 3, 5.4), (63, 4.4)]
    P['streaks'] = [(D + 8, 24, 32), (D + 15, 22, 30), (D + 19, 30, 40)]
    P['waves'] = [dict(tip=(44, D - 2), side=-1, hit=30, seed=1, near=(16, D + (11 if art else 9)), near_side=1),
                  dict(tip=(20, D - 2), side=1, hit=14, seed=2, near=(48, D + (12 if art else 10)), near_side=-1)]
    P['burst'] = (9, 4.5) if art else (7, 3.5)
    P['near_burst'] = (8, 5) if art else (6, 4)
    P['trees'] = dict(screens=[(0, 4, D - 12, D + 3), (58, 63, D - 12, D + 3)],
                      birch=(60, 13 if art else 19, D - 12),
                      birch_crown=([(60, 4, 4.0), (55, 7, 3.4), (60, 11, 3.6), (57, 15, 2.6)] if art else
                                   [(61, 5, 3.6), (58, 10, 3.2), (61, 15, 3.4), (59, 20, 2.6)]),
                      spruces=[(1, D + 4, D + 2, 0), (62, D + 4, D - 6, 1)],
                      shrubs=[(0, 13, D + tops[1], 115), (50, 57, D + tops[1], 117)])
    return P


PLAN = {True: plan(True), False: plan(False)}


def picture(art, p):
    """Pose p: back to front, the sky and its clouds, the lake and the points, the waves on them, the bridge, the hikers, the river with its swell and surge, the near banks, the trees."""
    P = PLAN[art]
    D, H = P['D'], P['H']
    T = Tones()
    sky(T, P['sky'])
    for lobes, base in P['clouds']:
        cumulus(T, lobes, base)
    lake(T, H, D + 2, P['lake'], P['caps'])
    far_points(T, P)
    for w in P['waves']:
        crest(T, P, w, (p - w['hit'] + 3) % BEATS)
        burst(T, w['tip'], w['side'], P['burst'], (p - w['hit']) % BEATS, w['seed'])
    bridge(T, D, P['top'], P['mid'])
    hikers(T, D, p)
    river(T, P, p)
    for w in P['waves']:
        surge(T, P, w, (p - w['hit']) % BEATS)
    near_banks(T, P)
    for x in mirrored(TOWER_D[1]) + mirrored(TOWER_D[0]):
        for y in range(D + 3, D + 5):
            T.dot(x, y, 'on_wood', 2.4 if x in (6, 56) else 5.0)
    for w in P['waves']:
        x0, y0 = w['near']
        g = np.where(T.name[y0] == T.index('on_granite'))[0]
        root = int(g[g < 32].max()) if w['near_side'] > 0 else int(g[g >= 32].min())
        burst(T, (root, y0), w['near_side'], P['near_burst'], (p - w['hit'] - 7) % BEATS, w['seed'] + 5)
    trees(T, P)
    return T


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for p in range(BEATS):
            im = np.zeros((N, N, 3))
            picture(art, p).lay(im)
            poses[p] = np.clip(im, 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mouth')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    skies = {'superior afternoon': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
