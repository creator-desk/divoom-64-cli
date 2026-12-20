"""algonquin-canoe-maples: a yellow canoe crosses a dark still lake in Algonquin Park below a hillside of scarlet maples, mist, a moose at the bend; Ontario, the opener, on a 64x64 LED panel.

The picture. An October morning on a lake in Algonquin Park, seen from a low rock on the shore. Across the water a long hillside of maples at their reddest, scarlet with orange and gold crowns among
them and dark spruce spires standing through, comes down to the far shore, lower and hazier toward the right where the lake runs on between blue hills. Mist lies along the foot of the hill and drifts
slowly. The lake is dark and still: the hill lies in it as broken red bands. On the left a low point of pink granite with two spruces and red blueberry scrub comes out into the lake, and where the
shore bends round it a bull moose stands in the shallows, far across the water. Nearer, a yellow canoe crosses from left to right, two paddlers in life jackets, its wake spreading behind it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: both paddlers mid-stroke, the moose's head up. They paddle on while it lowers its head and drinks; it lifts
its head again and looks, and the paddlers rest their paddles across the gunwales and watch it, then paddle on. The canoe holds its place in the picture while its wake runs back from it; the mist drifts right.

The face. The sky holds the clock; the hill keeps below row 28 between the side columns and rises only at the edges, behind the spruces on the left and on the right. The lake, the canoe and the moose
lie below.

Scale (a person is 1.7 m). The eye is 3 m above the water, the horizon on row H; a point Y m away lies 3 f / Y rows under it, f = 150 px. The canoe is 25 m out, 6 px a metre: 4.9 m long is 29 px,
its gunwale 2 rows over the water amidships and 4 at the ends; the seated paddlers' heads are 5 rows over it (0.85 m). The moose is 55 m out, 2.7 px a metre: 3.7 m nose to rump is 12 px, 2.2 m
at the hump 8 rows over the water (the legs drawn a little long), ankle deep, 30 m beyond the canoe, which is heading away from it. The far shore is 400 m off, where a maple crown 12 m across is 4 or 5 px. The face uses the same canoe and moose,
lower on the panel.

Ramps (on_*) set here for the series; see "Set by the opener of Ontario" in the brief. Helpers in the picture: `hill` (a hillside of maple crowns and spruce spires), `far_hills`, `point` (granite with
scrub), `spruce`, `lake` with `mirror` (the reflection in broken bands), `mist` (a drifting veil), `canoe` (two paddlers in stroke poses), `wake`, `moose`. Helpers tested in still scenes only, for the
series: `cumulus`, `stars`, `moon`, `rain`, `lamp`, `street`, `bricks`, `birches`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'algonquin-canoe-maples'
FRAMES, SPEED = 48, 200
META = {"title": "Algonquin", "category": "nature",
        "description": "A yellow canoe crosses a dark still lake in Algonquin Park below a hillside of scarlet October maples, mist drifting along the shore and a moose standing in the shallows at the bend. "
                       "#ontario #autumn #pixelart"}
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


# ---- the maple hillside: crowns laid from the top of the hill down, the nearer (lower) over the farther, so the hill reads as one canopy of round crowns

def hill_crowns(skyline, foot, seed=11, cell=(4.2, 3.0), lean=0.0):
    """The crowns of a maple hillside, as (x, row, radius, kind, rank), on a staggered grid jittered by hash, from just under the skyline down to the shore; kind 0 scarlet, 1 orange, 2 gold, 3 spruce.
    A few more orange and gold near the shore, spruce spires mostly up the slope."""
    out = []
    cw, ch = cell
    row = 0
    y = float(min(p[1] for p in skyline)) - 1
    while y < foot + 1:
        off = (row % 2) * cw / 2
        x = -2.0 + off
        while x < N + 2:
            jx = (_hash(x, y, seed) - 0.5) * cw * 0.7
            jy = (_hash(x, y, seed + 1) - 0.5) * ch * 0.6
            cx, cy = x + jx, y + jy
            top = float(curve(skyline, np.array([cx]))[0])
            if top + 1.0 <= cy <= foot + 0.5:
                h = _hash(cx, cy, seed + 2)
                low = (cy - top) / max(1.0, foot - top)
                kind = 3 if h < 0.18 * (1 - low) ** 2 else 2 if h < 0.22 else 1 if h < 0.42 + 0.08 * low else 0
                r = 1.7 + 1.0 * _hash(cx, cy, seed + 3) + 0.5 * low
                out.append((cx, cy, r, kind, row))
            x += cw
        y += ch
        row += 1
    return out


CROWN_RAMP = ('on_scarlet', 'on_ember', 'on_gold')


def hill(T, skyline, foot, seed=11, haze=0.0, cell=(4.2, 3.0)):
    """A hillside of maples across the lake, from its skyline of (x, row) points to the shore on row `foot`. Under all, crimson shade; over it each crown a dome a little wider than tall, its upper right
    lit (the sun is high on the right), its lower left in shade, its edge knobbed; spruce spires stand narrow and dark among them, a few through the skyline. haze lifts the steps of the far top of
    the hill toward the sky."""
    line = curve(skyline, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    up = np.clip((foot - YY) / max(1.0, foot - float(np.min(line))), 0, 1)
    T.put(on, 'on_scarlet', whole(1.4 + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 9) + haze * up, 2))
    for cx, cy, r, kind, rank in hill_crowns(skyline, foot, seed, cell):
        if kind == 3:
            spire(T, cx, cy + r, 2 * r + 2.5, on, haze * float(np.clip((foot - cy) / 20.0, 0, 1)))
            continue
        u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        here = (d < 1) & (YY >= np.round(line))
        lit = np.hypot(u - 0.45, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2)
        tone = tone + haze * float(np.clip((foot - cy) / 20.0, 0, 1)) + 0.4 * (_hash(cx, cy, seed + 5) - 0.5)
        T.put(here, CROWN_RAMP[kind], whole(tone - (0.6 if kind == 2 else 0.0), 2))
    return on


def spire(T, x, foot, tall, inside=None, haze=0.0):
    """A spruce spire: a narrow dark cone `tall` rows high, its foot on row `foot`, one column wide at the tip widening to three, a lit column on its right, ragged tiers of branches."""
    x = int(round(x))
    top = foot - tall
    for y in range(int(np.ceil(top)), int(foot) + 1):
        k = (y - top) / max(1.0, tall)
        w = 0 if k < 0.25 else 1 if k < 0.75 or (y % 2) else 2
        for dx in range(-w, w + 1):
            if inside is None or (0 <= y < N and 0 <= x + dx < N and inside[y, x + dx]):
                T.dot(x + dx, y, 'on_spruce', (3.2 if dx > 0 else 1.6 if dx < 0 else 2.4) + haze)


def spruce(T, x, foot, tall, seed=0):
    """A tall near spruce on the point: a dark spire with level tiers of branches stepping out and back, a lit edge on the right, a few rows of bare trunk at its foot."""
    top = foot - tall
    for y in range(int(top), int(foot) + 1):
        k = (y - top) / tall
        if k > 0.94:
            T.dot(x, y, 'on_wood', 1.6)
            continue
        w = 0.6 + 3.6 * k * (0.75 + 0.5 * ((y + seed) % 3 == 0))
        for dx in range(-int(w), int(w) + 1):
            edge = dx >= int(w) - 0
            T.dot(x + dx, y, 'on_spruce', 3.4 if edge and dx > 0 else 1.0 if dx < 0 else 2.0)


def point(T, top, foot, scrub=(), seed=21):
    """A low point of pink granite coming out from the left into the lake: a lit sloping top, a darker front face down to the water with upright cracks of grey blue, a dark wet line at the waterline;
    red blueberry scrub and a gold shrub or two in low clumps on its top. top: its skyline (x, row) points; foot: the waterline row."""
    line = curve(top, XX)
    tip = max(p[0] for p in top)
    on = (YY >= np.round(line)) & (YY <= foot) & (XX <= tip)
    dd = YY - np.round(line)
    face = dd >= 2
    crack = face & (np.abs(((XX + 0.3 * YY) % 5.0) - 2.5) < 0.5) & (vn(XX, YY / 3.0, 1.0, seed) > 0.4)
    T.put(on, 'on_granite', whole(np.where(face, 4.8 - 0.3 * (dd - 2), 7.0 - 0.6 * dd) + 0.6 * (vn(XX / 2.0, YY, 1.0, seed + 1) - 0.5), 2))
    T.put(on & crack, 'on_granite', 2.0)
    T.put(on & (YY == foot), 'on_granite', 1.2)
    for x0, x1, h, ramp in scrub:
        for x in range(x0, x1 + 1):
            yb = int(np.round(curve(top, np.array([float(x)]))[0]))
            hh = int(round(h * (0.6 + 0.6 * _hash(float(x), 1.0, seed + 3)) * (1 - abs((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1)) ** 2)))
            for j in range(hh):
                T.dot(x, yb - 1 - j, ramp, 5.4 - 1.2 * j + (1.2 if (x + j) % 3 == 0 else 0.0))
    return on


# ---- the lake

def lake(T, top, stops):
    """The lake from the far shore down: dark still blue, (row, step) stops paling a little toward the far shore where it holds the sky."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    on = YY >= top
    T.put(on, 'on_lake', whole(s, 4))
    return on


def mirror(T, shore, depth=0.35, seed=41):
    """The still water's mirror of everything above the shore row: the hill, the point, the trees and sky turned over and darkened toward the lake, laid in level bands broken in ragged lengths,
    with dark lake showing between them; deeper down the bands thin out. shore: the shore row per column (array of N)."""
    src_step, src_name = T.step.copy(), T.name.copy()
    lake_i = T.index('on_lake')
    for x in range(N):
        s = int(shore[x])
        for y in range(s + 1, N):
            ys = 2 * s - y + 1
            if ys < 0 or T.name[y, x] != lake_i:
                continue
            far = (y - s) / 22.0
            # each row of the mirror slides a column or two on the swell, so nothing in it stands as an upright post
            xs = int(np.clip(x + np.round(2.6 * (_hash(float(y), 0.0, seed + 1) - 0.5)), 0, N - 1))
            br = vn(x / 9.0 + 0.3 * y, y / 1.3, 1.0, seed) + 0.45 * far
            name = T.names[src_name[ys, xs]]
            if name in ('on_day', 'on_haze'):
                T.step[y, x] = whole(min(6.4, 4.6 + 0.3 * (src_step[ys, xs] - 4.0)) - 0.8 * far - 0.8 * (br > 0.75), 4)
                continue
            if br > 0.78 - 0.2 * far or far > (0.85 if name in ('on_scarlet', 'on_ember') and x >= 20 else 0.55):
                continue
            T.step[y, x] = max(0.4, src_step[ys, xs] * (1 - depth) - 1.6 * far - (1.0 if name == 'on_gold' else 0.0))
            T.name[y, x] = src_name[ys, xs]


def calm(T, at, shore, seed=45):
    """A stretch of glassy water at the bend behind the moose, where the mist hides the hill's mirror: pale misty blue in a long lens with ragged ends, so the moose stands dark against it."""
    x, wl = at
    d = np.hypot((XX - x - 6) / 12.0, (YY - wl + 3) / 5.0) + 0.25 * (vn(XX / 2.0, YY / 1.0, 1.0, seed) - 0.5)
    on = (d < 1) & (YY > shore) & (T.name != T.index('on_granite'))
    T.put(on, 'on_lake', whole(6.6 - 0.6 * (d > 0.75), 4))


def ripples(T, rows, seed=47):
    """A few long thin pale lines on the open water, each (row, x0, x1): the light catching the lake's slight swell, level and still."""
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if _hash(float(x), float(y), seed) > 0.18:
                T.dot(x, y, 'on_lake', 6.4)


def mist(p, band, seed=51):
    """The mist along the foot of the hill at pose p, as thickness 0..1: thickest just over the water and fading up the hill, in long soft banks that drift right a column a pose, 32 columns a loop,
    so the loop has no seam. band: (top row, waterline row, thickness)."""
    top, wl, most = band
    x = (XX - p) % 32.0
    bank = 0.55 + 0.45 * np.sin(2 * np.pi * x / 32.0) * 0.6 + 0.4 * np.sin(2 * np.pi * (2 * x / 32.0) + 1.3) * 0.5
    rise = np.clip((YY - top) / max(1.0, wl - top), 0, 1) ** 1.6
    below = np.clip(1 - (YY - wl - 10) / 5.0, 0, 1) * (YY > wl)
    foot = np.clip(1 - (wl - YY) / 5.0, 0, 1)
    return np.clip(most * np.where(YY <= wl, np.maximum(bank * rise, 0.8 * foot), (0.5 + 0.25 * bank) * below + 0.3 * (YY <= wl + 4)), 0, 1)


# ---- the canoe and its paddlers, bow to the right. Scale 6 px a metre at 25 m: the canoe 29 px, its gunwale 2 rows over the water amidships rising to 4 at the stems; a paddler sitting low shows 5 rows
# over the gunwale: hair, face with a lit cheek, three of life jacket with a sleeve two rows thick. Paddles are 9 px (1.5 m).
# y canoe's lit side, Y its shade under the gunwale, g gunwale rail, d its dark waterline; h k hair, s S skin (fair, brown) with lit cheek c C, e eye, r R red jacket (shade, lit), b B blue jacket,
# a A their sleeves
CANOE = ['g...........................g',
         'yg.........................gy',
         'yyggggggggggggggggggggggggggy',
         'YyyyyyyyyyyyyyyyyyyyyyyyyyyyY',
         '.YYYYYYYYYYYYYYYYYYYYYYYYYYY.',
         '..ddddddddddddddddddddddddd..']
CANOE_INK = dict(g=('on_yellow', 9.2), y=('on_yellow', 6.4), Y=('on_yellow', 3.6), d=('on_lake', 0.6))
# the two paddlers, facing right, their seats at these columns of the canoe (stern, bow)
SEATS = (5, 21)
PADDLER = {
    'stern': ['.kk.',
              'kkSC',
              '.rRa',
              '.rRa',
              '.rr.'],
    'bow': ['.hh.',
            'hhsc',
            '.bBA',
            '.bBA',
            '.bb.'],
}
PADDLER_INK = dict(k=('on_fur', 0.8), S=('on_skin', 3.0), C=('on_skin', 4.4), r=('on_red', 3.4), R=('on_red', 4.6), a=('on_red', 3.0),
                   h=('on_fur', 4.2), s=('on_skin', 7.0), c=('on_skin', 8.4), b=('on_denim', 3.4), B=('on_denim', 4.8), A=('on_denim', 3.0))
# the paddle's stroke, by pose of a stroke of six poses: (top hand dx, top hand dy over the gunwale, blade dx, blade dy below it) from the paddler's chest column; None: resting across the gunwales
STROKE = [(0, -3, 5, 2), (0, -3, 4, 2), (0, -3, 3, 2), (2, -3, -1, 2), (1, -2, -2, 0), (0, -2, 3, 0)]


def paddle(T, x0, y0, x1, y1, inside, hide=None, hull=lambda x, y: False):
    """A paddle from the top hand (x0, y0) to the blade's tip (x1, y1): a thin wooden shaft, its blade the last two pixels, darker under water; hide: a row from which it is behind the hull."""
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n):
        t = i / max(1, n - 1)
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if hide is not None and round(y) >= hide:
            continue
        wet = inside(x, y)
        T.dot(x, y, 'on_wood', (2.0 if wet else 7.0) if i >= n - 2 else (2.6 if wet else 7.4 if hull(x, y) else 5.0))


def canoe(T, x, wl, p_stroke, rest):
    """The canoe, its waterline row `wl`, with its two paddlers; p_stroke: the pose in the stroke (0..5), the bow and stern a pose apart; rest: the paddles lie across the gunwales."""
    rows = CANOE
    T.sprite(rows, x, wl, CANOE_INK)
    gun = wl - len(rows) + 3          # the gunwale's row amidships
    for who, sx in zip(('stern', 'bow'), SEATS):
        T.sprite(PADDLER[who], x + sx, gun - 1, PADDLER_INK)
        cx = x + sx + 3
        if rest:
            for i in range(-2, 6):
                T.dot(cx + i, gun - 1, 'on_wood', 6.0 if i < 4 else 7.2)
            continue
        k = STROKE[(p_stroke + (1 if who == 'bow' else 0)) % len(STROKE)]
        # the stern paddles on our side, its shaft over the hull and its blade in the water; the bow on the far side, its shaft hidden below the gunwale
        paddle(T, cx + k[0], gun + k[1], cx + k[2], wl + k[3] - 1, lambda px, py: py > wl - 2, hide=gun if who == 'bow' else None,
               hull=lambda px, py: gun <= round(py) <= wl - 1)
    for i in range(1, len(rows[0]) - 1):
        T.dot(x + i, wl + 1, 'on_lake', 0.4)


def wake(T, x, wl, p, length=18, seed=61):
    """The wake behind the stern: two thin pale lines spreading back from the canoe, one row apart at the stern and opening a row every few columns, broken into dashes that run back along them half a
    column a pose (16 columns a loop)."""
    for side, slope in ((-1, 0.07), (1, 0.16)):
        for j in range(1, length):
            y = wl + side * 0.5 + side * slope * j + (0.5 if side > 0 else 0)
            gap = ((j - p // 2) % 8) < 2 + (j > 12)
            if gap or j > length - 6 and _hash(float(j), float(side), seed) > 0.5:
                continue
            T.dot(x - j, y, 'on_lake', 6.4 - 0.12 * j)


# ---- the moose, a bull, far across the water, side on and facing left, 2.7 px a metre. Its outline is a moose's: the shoulder hump the highest point, the back falling to a lower rump on the
# right, a deep chest at the front, a long heavy head held low and forward with a drooping muzzle and a short bell under the throat, two broad pale brown palms of antler spreading sideways over
# the head, and long legs, darker above and a step lighter below, the front pair under the hump and the hind pair under the rump, a body's length apart.
# f coat, F lit hump and back, D dark chest and belly, b bell, m muzzle, a A antler palms (lit, shade), l L legs (upper, lower)
MOOSE = {
    'up': ['aa.aa.......',
           '.aAa..FF....',
           '..f.FFFFF...',
           '.ffffffffFF.',
           'fffDfffffffF',
           'm.bDDffffff.',
           '....DD..DDf.',
           '....l.l..l.l',
           '....L.L..L.L'],
    'drink': ['............',
              '......FF....',
              '....FFFFFF..',
              '...fffffffF.',
              '..ffffffffFF',
              'a.fDDDffffff',
              'aAffDD...Df.',
              '.ff.l.l..l.l',
              '.m..L.L..L.L'],
}
MOOSE_INK = dict(f=('on_fur', 1.4), F=('on_fur', 3.2), D=('on_fur', 0.6), b=('on_fur', 0.8), m=('on_fur', 0.6), a=('on_wood', 4.2), A=('on_wood', 3.0),
                 l=('on_fur', 2.2), L=('on_fur', 3.6))


def moose(T, x, wl, pose):
    """The moose standing ankle deep: its legs end on the row above the waterline `wl`, where a small pale ring shows beside each leg pair; under it the reflection is a broken, darker ripple, a
    short band under each leg pair and a few dashes of the body below it, never a solid mirror or a level bar (that reads as a hut's floor)."""
    rows = MOOSE[pose]
    T.sprite(rows, x, wl - 1, MOOSE_INK)
    legs = [i for i, ch in enumerate(rows[-1]) if ch == 'L']
    pairs = [[i for i in legs if i < 8], [i for i in legs if i >= 8]]
    for pr in pairs:
        T.dot(x + pr[0] - 1, wl, 'on_lake', 6.6)
        T.dot(x + pr[-1] + 1, wl, 'on_lake', 6.6)
        for i in range(pr[0], pr[-1] + 1):
            T.dot(x + i, wl + 1, 'on_fur', 2.4)
    for i in range(legs[0], legs[-1] + 1):
        if (i - legs[0]) % 4 != 2:
            T.dot(x + i, wl + 2, 'on_fur', 3.0)


# ---- tested in still scenes only (p=0, no motion checked), for the series' other designs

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


def stars(T, ramp='on_night', count=40, below=None, seed=9):
    """Single stars on a night sky, at least 2 px apart, two strengths; none below the row `below` or off the sky's own ramp."""
    here, put = T.name == T.index(ramp), []
    for i in range(count * 3):
        x, y = int(64 * _hash(float(i), 1.0, seed)), int(64 * _hash(float(i), 2.0, seed))
        if here[y, x] and (below is None or y < below) and all(abs(x - a) > 2 or abs(y - b) > 2 for a, b in put):
            put.append((x, y))
            T.dot(x, y, ramp, 8.0 + 1.4 * (i % 3 == 0))
        if len(put) >= count:
            break


def moon(T, x, y, r=4.4, ramp='on_night', halo=2.0):
    """A full moon: a pale disc on the night's own ramp with a halo lifting the sky round it."""
    d = np.hypot(XX - x, YY - y)
    sky_ = (T.name == T.index(ramp)) & (d >= r)
    T.step = np.where(sky_, np.clip(T.step + whole(halo * np.exp(-((d - r) / (1.4 * r)) ** 2), 4), 0, 9), T.step)
    T.put(d < r, ramp, 9.6)


def rain(p, slope=0.35, gap=7, seed=13):
    """Rain at pose p as a mask: thin streaks two pixels long leaning with the wind, `gap` px apart along each column so no pixel relights within four poses, falling two rows a pose (a whole number of
    gaps a loop)."""
    lane = (XX * 3 + np.floor(_hash(XX, 0 * XX, seed) * gap)).astype(int)
    y = (YY - slope * XX - 2 * p + lane) % (gap * 2)
    return (y < 2) & (_hash(XX, 0 * XX, seed + 1) > 0.35)


def lamp(T, x, y, reach=6.0, ramp_under=None):
    """A street lamp's glow at (x, y): the lamp a 2 px bright head, a warm halo lifting what lies round it along its own ramp (or turning it to `ramp_under`'s lamplit steps)."""
    d = np.hypot(XX - x, (YY - y) * 1.2)
    lift = whole(3.0 * np.exp(-(d / reach) ** 2), 2)
    T.step = np.where((T.step >= 0) & (d < 2.5 * reach), np.clip(T.step + lift, 0, 10), T.step)
    T.put((np.abs(XX - x) <= 0.5) & (np.abs(YY - y) <= 0.5), 'on_lamp', 9.0)


def street(T, top, lamps=(), seed=17):
    """A wet street from row `top` down: dark asphalt with long sheens, and under each lamp (column) a broken upright streak of its light."""
    on = YY >= top
    T.put(on, 'on_wet', whole(1.6 + 1.0 * (vn(XX / 6.0, YY / 0.8, 1.0, seed) > 0.6) + 0.04 * (YY - top), 2))
    for x in lamps:
        streak = on & (np.abs(XX - x) < 1.2 - 0.02 * (YY - top)) & (vn(XX, YY / 0.7, 1.0, seed + 1) > 0.3)
        T.put(streak, 'on_lamp', whole(6.0 - 0.1 * (YY - top), 2))


def bricks(T, on, light=0.0, course=3, brick=6):
    """A brick wall over the mask `on`: courses `course` rows tall, joints one pixel, bonds offset half a brick, so no joint makes a cross; the joints a step darker."""
    joint_y = (YY % course) == 0
    joint_x = ((XX + (YY // course % 2) * brick / 2) % brick) == 0
    T.put(on, 'on_brick', whole(4.4 + light + 0.6 * (vn(XX / 3.0, YY / 2.0, 1.0, 5) - 0.5), 2))
    T.put(on & (joint_y | (joint_x & ~joint_y & ((YY % course) == 1))), 'on_brick', 2.6 + light)


def birches(T, trunks, crown, seed=4):
    """White birches in autumn: trunks (column, foot, height) with dark marks, then ragged gold clumps over the band of rows `crown` (top, bottom)."""
    for i, (x, foot, tall) in enumerate(trunks):
        for y in range(foot - tall, foot + 1):
            T.dot(x, y, 'on_birch', 7.0)
            if (y + 3 * i) % 4 == 0:
                T.dot(x, y, 'on_birch', 2.0)
    top, bottom = crown
    n = vn(XX, YY * 1.3, 2.2, seed)
    on = (YY >= top + 3 * vn(XX, 0 * XX, 4.0, seed + 1)) & (YY <= bottom - 2 * vn(XX, 0 * XX, 3.0, seed + 2)) & (n > 0.38)
    T.put(on, 'on_gold', whole(np.where(vn(XX - 2, YY + 2, 2.2, seed) > n, 7.0, 4.6), 1))


# ---- the plan of each version: shapes laid by hand (x, row)

H = {True: 34, False: 40}
PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)],
        far=[([(30, 27), (40, 25), (50, 26), (58, 24), (64, 25)], 6.8), ([(36, 31), (46, 29.5), (56, 30), (64, 29)], 5.4)],
        hill=dict(skyline=[(0, 11), (8, 9), (16, 10), (24, 13), (32, 17), (40, 22), (46, 27), (52, 31), (58, 33), (64, 34)], foot=35, haze=1.4),
        lake=[(35, 6.4), (40, 5.4), (52, 4.6), (64, 4.2)],
        spruces=((2, 41, 24, 0), (7, 40, 17, 1)),
        point=dict(top=[(0, 38), (6, 38), (11, 39), (15, 41), (18, 43)], foot=44,
                   scrub=((0, 6, 2.4, 'on_scrub'), (9, 12, 1.8, 'on_gold'), (13, 15, 1.6, 'on_scrub'))),
        ripples=[(41, 46, 60), (47, 36, 50)],
        mist=(28, 35, 0.8), moose=(20, 43), canoe=(33, 53)),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        far=[([(30, 33), (40, 32), (50, 33), (58, 31), (64, 32)], 6.8), ([(36, 37), (46, 36), (56, 36.5), (64, 35)], 5.4)],
        hill=dict(skyline=[(0, 20), (8, 24), (12, 29), (22, 29), (32, 30), (42, 33), (50, 37), (56, 39), (64, 40)], foot=41, haze=1.2),
        lake=[(41, 6.0), (46, 4.8), (56, 4.0), (64, 3.6)],
        spruces=((2, 47, 22, 0), (7, 46, 15, 1)),
        point=dict(top=[(0, 44), (6, 44), (11, 45), (15, 47), (17, 49)], foot=49,
                   scrub=((0, 6, 2.0, 'on_scrub'), (9, 12, 1.6, 'on_gold'))),
        ripples=[(47, 44, 60)],
        mist=(35, 41, 0.8), moose=(19, 49), canoe=(32, 60)),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], H[art] + 1)
        hill(T, **P['hill'])
        lake(T, P['hill']['foot'] + 1, P['lake'])
        for x, foot, tall, seed in P['spruces']:
            spruce(T, x, foot, tall, seed)
        point(T, **P['point'])
        shore = np.full(N, float(P['hill']['foot']))
        pt = P['point']
        tipx = max(q[0] for q in pt['top'])
        shore[:tipx + 1] = pt['foot']
        mirror(T, shore)
        calm(T, P['moose'], P['hill']['foot'])
        ripples(T, P['ripples'])
        uncross(T)
        T.near = (YY > P['hill']['foot'] + 16) | ((T.name == T.index('on_granite')) & (YY > P['hill']['foot']))
        for x, foot, tall, seed in P['spruces']:
            T.near |= (np.abs(XX - x) <= 5) & (YY <= foot) & (T.name == T.index('on_spruce')) & (XX < 12)
        _STILL[art] = T
    return _STILL[art]


# the story by pose: the moose's head down to drink, the paddlers resting
MOOSE_DOWN = range(6, 22)
REST = range(24, 31)


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    mx, mwl = P['moose']
    moose(T, mx, mwl, 'drink' if p in MOOSE_DOWN else 'up')
    cx, cwl = P['canoe']
    wake(T, cx, cwl, p)
    stroke = (p // 2) % len(STROKE)
    canoe(T, cx, cwl, stroke, p in REST)
    return T


def frame_at(p, art):
    """A pose: the mist lies over the far shore and water, behind the point, its spruces, the moose and the canoe."""
    im = np.zeros((N, N, 3))
    T0 = still(art)
    T = scene(art, p)
    T.lay(im)
    near = T0.near | (T.step != T0.step) | (T.name != T0.name)
    return veil(im, np.where(near, 0.0, mist(p, PLAN[art]['mist'])))


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'algonquin morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
