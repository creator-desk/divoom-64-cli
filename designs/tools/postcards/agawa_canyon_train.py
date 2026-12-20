"""agawa-canyon-train: a passenger train curves over a tall trestle in a canyon of orange birch and maple, a waterfall beside it, faces at the windows; Ontario, on a 64x64 LED panel.

The picture. An October morning in the canyon country north of Sault Ste. Marie, seen from the near rim beside the end of a tall curved steel trestle. The trestle comes from the right edge and curves
away to the far wall of the canyon, rising as it goes, on steel towers that stand on the canyon floor, each tower's legs splayed and braced with single diagonals. Under it the river runs toward us
between banks of birch and maple. The far wall on the left is dark granite with maples and gold birches on its ledges, and down its face a waterfall drops in a long white ribbon into the river.
Up the canyon, behind the trestle, slopes of scarlet and orange maple fade into blue haze. A gold birch stands at the right edge, nearest of all. Across the trestle runs a long passenger train, so long that its ends are in the trees: green coaches with a cream line and a grey
roof, wide pale windows with small heads in them. Such a train is plain and of no railway: no name, number, colours or model of any real one.

The story, once a loop (48 frames at 200 ms; everything steps on the first frame of each three and holds two, 16 steps a loop). The train rolls on toward us one coach's length a loop, coming
out of the maples at the far end and running in behind the birch. As each coach comes nearest, the child at its third window waves, hand up and down, for six steps; then quiet again until the
next coach brings the next wave, back where frame 0 began. The water in the fall runs down two rows a step, 32 rows a loop.

The face. The sky holds the clock; the canyon's walls rise above row 28 only in the side columns: the far wall and its waterfall on the left, the birch on the right. The trestle, the train, the
far slopes and the river lie below.

Scale (a person is 1.7 m). The trestle is about 40 m high; its deck is drawn at 1.0 px a metre (height) where it meets the far wall and 2.0 px a metre at the right edge, and along the track at
0.42 of that, as the curve turns away from us. A coach is 22 m long and 4.2 m high: 8 rows near, 4 rows far; a seated passenger's head is 2 rows in a window and is left out where the train is far. The
towers stand 34 m apart along the track. The waterfall, about 68 m high, falls 36 rows down the far wall, which lies a little beyond the deck's far end at about 0.5 px a metre.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pairs, the on_* ramps, Tones, uncross, curve, sky, far_hills, hill_crowns, hill, spire, vn, whole,
colours. Its own: `cliff` (granite with ledges), `fall` (the waterfall's ribbon and its running threads), `river`, `track` (the curve's rows, scales and metres), `trestle` (towers,
bracing and deck), `train` (drawn column by column along the track from a profile in metres), `birch` (the near tree). The train is generic: no railway's colours, name, number or model."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'agawa-canyon-train'
FRAMES, SPEED = 48, 200
META = {"title": "Canyon Train", "category": "nature",
        "description": "A passenger train curves over a tall steel trestle in a canyon of orange maple and gold birch in northern Ontario, a waterfall dropping down the granite wall beside it and small faces at its windows. "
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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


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




# ---- the canyon's rock, water and trees

def cliff(T, top, foot, ledges=(), cracks=(), seed=5):
    """A wall of dark granite under the forest: from its ragged top line `top` ((x, row) points; only the columns they span) down to the row `foot`. Upright faces in grey and mauve, the right
    side of each block lit, cracks of blue grey that run down and break, and ledges ((x0, x1, row)) with a lit lip, where small trees stand;
    and `cracks` ((x0, row0), (x1, row1)): long dark fissures slanting across the blocks, so the face has no level or upright symmetry."""
    x0, x1 = min(p[0] for p in top), max(p[0] for p in top)
    line = curve(top, XX)
    on = (YY >= np.round(line)) & (YY <= foot) & (XX >= x0) & (XX <= x1)
    block = np.floor(XX / 3.0 + 0.6 * vn(XX / 2.0, YY / 6.0, 1.0, seed))
    lit = ((XX / 3.0 + 0.6 * vn(XX / 2.0, YY / 6.0, 1.0, seed)) % 1.0) > 0.55
    base = 1.5 + 0.8 * (_hash(block, np.floor(YY / 7.0), seed + 1) - 0.5) + 1.2 * lit
    T.put(on, 'on_granite', whole(base - 0.03 * (YY - line), 2))
    crack = on & ~lit & (((XX / 3.0 + 0.6 * vn(XX / 2.0, YY / 6.0, 1.0, seed)) % 1.0) < 0.18) & (vn(XX, YY / 4.0, 1.0, seed + 2) > 0.35)
    T.put(crack, 'on_granite', 1.6)
    for a, b, y in ledges:
        for x in range(a, b + 1):
            if on[y, x]:
                T.dot(x, y, 'on_granite', 6.4)
                T.dot(x, y + 1, 'on_granite', 2.0)
    for (ax, ay), (bx, by) in cracks:
        n = int(max(abs(bx - ax), abs(by - ay)))
        for i in range(n + 1):
            x, y = int(round(ax + (bx - ax) * i / n)), int(round(ay + (by - ay) * i / n))
            if on[y, x]:
                T.dot(x, y, 'on_granite', 0.6)
    return on


def fall(T, path, p, width, ledges=(), cover=None, seed=7):
    """The waterfall: a ribbon of pale blue-grey water down the rock along `path` ((row, column of its middle) points, a slight curve), 2-3 px where it pours from a cleft partway down
    the wall and widening downward to 4-5, `width` ((row, px) points). It is a shadowed blue-grey; at each ledge row in `ledges` it shifts and widens toward the river,
    with a soft pale fringe on the ledge's lower lip on that side only; white only in the mist. Its edges are darker and melt into the rock; lighter threads run down it two rows a pose, 8 rows apart, 32 rows a loop, one column in three; no gaps in it.
    Nothing is drawn where `cover` is set: a crown in front hides a few rows of it. At its foot a patch of pale mist over the river."""
    if cover is None:
        cover = np.zeros((N, N), bool)
    rows = sorted(r for r, _ in path)
    y0, y1 = int(rows[0]), int(rows[-1])
    for y in range(y0, y1 + 1):
        cx = float(curve([(r, c) for r, c in path], np.array([float(y)]))[0])
        w = float(curve(width, np.array([float(y)]))[0])
        spread = sum((1.2, 0.6, 0.0)[y - ly] for ly in ledges if 0 <= y - ly < 3)          # over a ledge it spreads to one side, downhill
        ragged = w > 2.2          # below the narrow top the edges fray, each side on its own
        a = int(np.floor(cx - w / 2 + 0.5 - (ragged and _hash(float(y // 2), 3.0, seed) > 0.7)))
        b = int(np.floor(cx + w / 2 + spread + 0.5 + (ragged and _hash(float(y // 2), 4.0, seed) > 0.7)))
        for x in range(a, b + 1):
            edge = (x in (a, b)) and b - a >= 2
            run = (x % 3 == 1) and ((y - 2 * p + int(5 * _hash(float(x), 1.0, seed))) % 8) < 2
            lip = [y - ly for ly in ledges if y - ly in (1, 2)]          # the lower lip of a ledge, on the downhill (river) side of the thread only
            splash = (5.4 if lip[0] == 1 else 4.4) if lip and x > cx and x < b + (lip[0] == 1) else 0.0
            thread = 1.8 + 1.2 * _hash(float(x), 5.0, seed)          # in the granite's shadow          # threads of unlike tone, running down the veil
            if not cover[y, x]:          # behind the crown that hides part of it
                T.dot(x, y, 'on_mist', splash if splash else 1.2 if edge else 3.6 if run else thread)
    x0 = int(round(float(curve([(r, c) for r, c in path], np.array([float(y0)]))[0])))
    for d in range(1, 4):          # the cleft it pours from, slanting up to the left
        T.dot(x0 - d, y0 - d, 'on_granite', 0.8)
        T.dot(x0 - d + 1, y0 - d, 'on_granite', 1.4)
    xm = float(curve([(r, c) for r, c in path], np.array([float(y1)]))[0])
    d = np.hypot((XX - xm) / 5.2, (YY - y1 - 0.5) / 2.6) + 0.35 * (vn(XX / 1.5, YY / 1.5, 1.0, seed) - 0.5)
    T.put((d < 1) & (YY >= y1 - 2), 'on_mist', whole(5.0 - 2.6 * d, 2))          # ragged, brightest at its middle, thinning out into the rock and the river


def river(T, banks, stops, seed=9):
    """The river on the canyon floor between banks ((row, left x, right x) points), deep blue growing darker toward us, with short level pale dashes where it runs over stones."""
    on = np.zeros((N, N), bool)
    for y in range(N):
        a = float(np.interp(y, [r for r, _, _ in banks], [l for _, l, _ in banks]))
        b = float(np.interp(y, [r for r, _, _ in banks], [r_ for _, _, r_ in banks]))
        if y >= banks[0][0]:
            on[y] |= (XX[y] >= round(a)) & (XX[y] <= round(b))
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(on, 'on_lake', whole(s, 4))
    edge = on & ~(np.roll(on, 1, axis=1) & np.roll(on, -1, axis=1))          # the banks: a 1 px line of wet stones along each side
    T.put(edge & (YY < N - 1), 'on_greystone', 4.4)
    dash = on & ~edge & (vn(XX / 3.0, YY, 1.0, seed) > 0.72) & (YY % 2 == 0)
    T.put(dash, 'on_lake', whole(s + 2.4, 4))
    return on


def birch(T, x, top, foot, crown, seed=13):
    """The near birch at the panel's edge: a white trunk 2 px wide, leaning a little (two columns to the left over its height), lit on the right, with black marks across it, one or both columns,
    about one row in three; three branches leave it and run up into the crown, which half hides them; its gold crown a dark body under overlapping billows lit at the upper right. Its foot is hidden in the foliage, drawn after it."""
    lean = lambda y: x - int(2.0 * (foot - y) / (foot - top + 1) + 0.35)          # noqa: E731
    for y in range(top, foot + 1):
        xx = lean(y)
        for dx, st in ((0, 5.8), (1, 8.0)):
            T.dot(xx + dx, y, 'on_birch', st)
        h = _hash(float(y), 0.0, seed)
        if (y % 3 == 0 and h > 0.25) or h > 0.85:
            side = _hash(float(y), 2.0, seed) > 0.5
            for dx in ((0, 1) if _hash(float(y), 1.0, seed) > 0.55 else ((1,) if side else (0,))):
                T.dot(xx + dx, y, 'on_steel', 0.6)
    body = np.zeros((N, N), bool)
    for i, (cx, cy, r) in enumerate(crown):
        u, v = (XX - cx) / (r * 1.1), (YY - cy) / r
        turn = np.arctan2(v, u)
        body |= np.hypot(u, v) - 0.14 * np.sin(5 * turn + 1.3 * i) - 0.1 * np.sin(9 * turn + i) < 1
    T.put(body, 'on_gold', whole(3.0 + 0.6 * vn(XX, YY, 2.0, seed), 2))
    # branches: from the trunk's top up and out into the crown, pale with a dark knot where each leaves; the billows cover them in places
    for (y0, x1, y1) in ((top + 2, x - 5, top - 7), (top + 5, x + 3, top - 2), (top - 1, x + 1, top - 11)):
        x0 = lean(y0) + (1 if x1 > x else 0)
        n = int(max(abs(x1 - x0), abs(y1 - y0)))
        for i in range(n + 1):
            t = i / max(1, n)
            bx, by = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            if by >= top or (0 <= bx < N and body[by, bx]):          # never past the crown's edge
                T.dot(bx, by, 'on_birch', 6.4 if i else 1.2)
    for y in range(top - 6, top):
        for dx, st in ((0, 5.8), (1, 7.6)):
            if body[y, lean(top) + dx]:
                T.dot(lean(top) + dx, y, 'on_birch', st)
    # billows over the dark body, each lit at its upper right: unlike sizes, scattered by hash inside each mass
    for i, (cx, cy, r) in enumerate(crown):
        for j in range(7):
            bx = cx + (r * 0.75) * (2 * _hash(float(i), float(j), seed + 1) - 1)
            by = cy + (r * 0.7) * (2 * _hash(float(i), float(j), seed + 2) - 1)
            br = r * (0.35 + 0.25 * _hash(float(i), float(j), seed + 3))
            u, v = (XX - bx) / br, (YY - by) / br
            here = (np.hypot(u, v) < 1) & body
            lit = np.hypot(u - 0.5, v + 0.5)
            T.put(here, 'on_gold', np.select([lit < 0.7, lit < 1.15], [7.6, 6.0], 4.6))


# ---- the trestle: a curve seen from beside its near end. Each version has its own rows; the scale (rows a metre, in height) grows from the far end to the near, and the metres along the track
# that one column holds come from it (foreshortened as the curve turns away).

def track(P):
    """For each column from the far end of the deck: (deck row, rows a metre, metres along the track from the far end) at the column's middle; nan before the far end."""
    xf, yf, xn, yn, sf, sn = P['track']
    xs = np.arange(N, dtype=float)
    shape = lambda x: np.clip((x - xf) / (xn - xf), 0, 1)          # noqa: E731
    deck = yf + (yn - yf) * shape(xs) ** 1.5
    s = sf + (sn - sf) * shape(xs)
    fine = np.linspace(xf, N, 1200)
    per = 0.42 * (sf + (sn - sf) * shape(fine))          # px along the track a metre
    run = np.concatenate([[0.0], np.cumsum(np.diff(fine) / per[1:])])
    u = np.interp(xs, fine, run)
    on = xs >= xf
    return np.where(on, deck, np.nan), s, np.where(on, u, np.nan)


def ground(P, x):
    """The row the towers stand on at column x: the canyon floor, falling away toward us."""
    return float(curve(P['floor'], np.array([float(x)]))[0])


TOWERS = [(8.0 + 34.0 * i, 10.0) for i in range(6)]          # (metres from the far end, tower length along the track)


def trestle(T, P):
    """The towers and the deck. A tower is two bents a tower's length apart along the track, each a leg splaying outward toward the floor, 1 px (2 near), its right column lit; between the
    two legs of a tower single diagonals zigzag down, meeting at the legs in V shapes, never crossing; between towers the deck girder spans open. The deck: the girder, 1.4 m deep, dark steel
    with its top edge and lower flange lit."""
    deck, s, u = track(P)
    xs = np.arange(N)
    ok = ~np.isnan(u)
    col = lambda m: float(np.interp(m, u[ok], xs[ok]))          # noqa: E731
    for m0, ln in TOWERS:
        if m0 > np.nanmax(u):
            break
        xa, xb = col(m0), col(m0 + ln)
        sc = float(np.interp(xa, xs, s))
        top = float(np.interp(xa, xs, deck)) + 1.4 * sc
        floor = ground(P, xa)
        wide = 2 if sc > 1.25 else 1
        legs = []
        for x_, side in ((xa, -1), (xb, 1)):
            path = []
            for y in range(int(round(top)), min(N, int(round(floor)) + 1)):
                x = x_ + side * 0.10 * (y - top) * sc
                path.append((x, y))
                for k in range(wide):
                    T.dot(x + k, y, 'on_steel', 3.6 if k == wide - 1 and side > 0 else 2.0)
            legs.append(path)
        # the zigzag: from the left leg down to the right one and back, a panel as tall as the tower is wide
        if len(legs[0]) > 3:
            y, left = int(round(top)) + 1, True
            while True:
                wpx = max(2.0, (xb - xa) + 0.2 * (y - top) * sc)
                y2 = y + int(round(wpx))
                if y2 >= min(N, floor):
                    break
                lx0, rx0 = xa - 0.10 * (y - top) * sc, xb + 0.10 * (y - top) * sc
                lx1, rx1 = xa - 0.10 * (y2 - top) * sc, xb + 0.10 * (y2 - top) * sc
                a, b = ((lx0, y), (rx1, y2)) if left else ((rx0, y), (lx1, y2))
                n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
                for i in range(1, n):
                    tt = i / n
                    T.dot(a[0] + (b[0] - a[0]) * tt, a[1] + (b[1] - a[1]) * tt, 'on_steel', 2.6)
                y, left = y2, not left
        for path in legs:
            x, y = path[-1] if path else (xa, floor)
            if y < N - 1:
                for k in (-1, 0, 1):
                    T.dot(x + k, y, 'on_greystone', 5.0 if k > 0 else 3.6)
    for x in xs[ok]:
        d, sc = deck[x], s[x]
        depth = 1.4 * sc
        for y in range(int(round(d)), int(round(d + depth)) + 1):
            T.dot(x, y, 'on_steel', 4.6 if y == int(round(d)) else 3.4 if y == int(round(d + depth)) else 2.4)
    return deck, s, u


# ---- the train: a plain diesel and two coaches, a short train that crosses the curve once a loop toward us, coming out of the maples at the far end and running in behind the birch; the
# next one follows after a gap, so the loop closes. Each column shows the part of the train at its own metre along the track (m back from the nose). Its rows come from a fixed plan for its height
# in rows, the height taken at the middle of each car, so a car keeps its bands level for its whole length: wheels, lower body, cream belt, glass, upper body, roof.
LOCO, COACH, GAP = 17.0, 22.0, 1.0
CARS = [(0.0, LOCO, 'loco'), (LOCO + GAP, LOCO + GAP + COACH, 'coach'), (LOCO + 2 * GAP + COACH, LOCO + 2 * GAP + 2 * COACH, 'coach')]
LENGTH = CARS[-1][1]
FRONT = 1.6                        # metres of the nose's front face, seen beyond the nose as the train comes toward us
CYCLE = LENGTH + FRONT + 20.0      # metres from one train's nose to the next: the trestle stands empty a moment between them
RUN = CYCLE / 16                   # metres a step
GREEN = 'on_pine'


def bands(rows):
    """The part on each row over the rail (0 the lowest) for a car `rows` tall."""
    glass = 2 if rows >= 6 else 1
    plan = ['wheels'] + (['lower'] if rows >= 5 else []) + ['belt'] + ['glass'] * glass
    plan += ['upper'] * max(0, rows - 1 - len(plan)) + ['roof']
    return plan[:rows]


def ink(kind, part, j, c, front=False):
    """(ramp, step) of a part of a car; j: the column counted from the car's front end column, c: metres from its front end."""
    if part == 'roof':
        return ('on_greystone', 3.8 if front else 2.8)
    if part == 'wheels':
        if kind == 'loco' and front:
            return ('on_steel', 2.4)
        span = LOCO if kind == 'loco' else COACH
        return ('on_steel', 0.8) if (1.2 < c < 5.0) or (span - 5.0 < c < span - 1.2) else (GREEN, 2.0)
    if part == 'belt':
        return ('on_limestone', 8.8)
    if kind == 'coach' and part == 'glass':          # windows in pairs, two columns each, a green post between them: the sky's reflection, a step below the cream belt
        return (GREEN, 4.0) if j % 4 in (0, 1) or c > COACH - 1.2 else ('on_lake', 6.8)
    if kind == 'loco' and part == 'glass' and (front or 1 <= j <= 2):
        return ('on_lake', 7.4)                     # the windshield and the cab's side window, catching the sky
    if kind == 'loco' and part == 'lower' and front:
        return ('on_lamp', 8.6)                     # the headlights, low on the nose
    return (GREEN, 6.6 if front else 5.0 if part != 'lower' else 4.2)


# a few looks for the passengers: (hair ramp, step), skin step; deep brown to fair skin, black, brown, grey and fair hair
LOOKS = [(('on_fur', 0.8), 2.4), (('on_fur', 1.6), 7.0), (('on_birch', 5.0), 8.4), (('on_fur', 0.8), 4.6), (('on_gold', 4.0), 8.0), (('on_fur', 2.2), 6.0)]
WAVER = (1, 2)                     # the child who waves: the first coach, its third window
CHILD = (('on_fur', 3.6), 5.0)


def train(T, P, q, cover):
    """The train at step q; nothing is drawn where `cover` (the trees in front) is set. In the near coaches a few windows have a head in them, hair over skin; the child in the first
    coach waves while it passes the plan's `wave` columns."""
    deck, s, u = track(P)
    ok = ~np.isnan(u)
    xs = np.arange(N)
    col = lambda m: float(np.interp(m, u[ok], xs[ok], left=-99, right=99))          # noqa: E731
    for k in range(-2, 3):
        nose = P['nose0'] + RUN * q - k * CYCLE
        if nose + FRONT < u[ok][0] or nose - LENGTH > u[ok][-1]:
            continue
        for ci, (a, b, kind) in enumerate(CARS):
            fa, fb = nose - a, nose - b          # the car's front and back, metres along the track
            if fa + FRONT < u[ok][0] or fb > u[ok][-1]:
                continue
            xf = int(round(col(fa)))
            mid = float(np.interp((fa + fb) / 2, u[ok], s[ok]))
            rows = int(round(4.2 * mid))
            plan = bands(rows)
            if kind == 'loco':
                hood = plan[:-2] + ['roof'] if rows >= 5 else plan
            for x in range(N):
                if not ok[x]:
                    continue
                c = fa - u[x]
                front = kind == 'loco' and -FRONT <= c < 0
                if not (0 <= c < b - a or front):
                    continue
                rail = int(round(deck[x]))
                here = plan if kind == 'coach' or c < 4.5 else hood
                for r, part in enumerate(here):
                    y = rail - 1 - r
                    if 0 <= y < N and not cover[y, x]:
                        T.dot(x, y, *ink(kind, part, xf - x, c, front))
            # the dark gap behind each car
            xb = int(round(col(fb - GAP / 2)))
            if 0 <= xb < N and ok[xb] and ci < len(CARS) - 1 and fb - GAP > u[ok][0]:          # only where the car behind is on the trestle too
                rail = int(round(deck[xb]))
                na, nb = nose - CARS[ci + 1][0], nose - CARS[ci + 1][1]
                low = min(rows, int(round(4.2 * float(np.interp((na + nb) / 2, u[ok], s[ok])))))
                for r in range(1, low - 1):
                    if not cover[rail - 1 - r, xb]:
                        T.dot(xb, rail - 1 - r, 'on_steel', 0.6)
            if kind != 'coach' or mid < 1.45:
                continue
            g = [r for r, part in enumerate(plan) if part == 'glass']
            for n in range(6):
                x = xf - 4 * n - 2 - (n % 2)
                if not (0 <= x < N) or (ci, n) != WAVER and _hash(float(n), float(ci), 77) < 0.45:
                    continue
                if not ok[x] or not 0 <= fa - u[x] < COACH - 1.2:
                    continue
                rail = int(round(deck[x]))
                ys, yh = rail - 1 - g[0], rail - 1 - g[-1]
                if cover[ys, x] or cover[yh, x]:
                    continue
                hair, skin = CHILD if (ci, n) == WAVER else LOOKS[int(_hash(float(n), float(ci), 78) * len(LOOKS))]
                T.dot(x, ys, 'on_skin', skin)
                T.dot(x, yh, *hair)
                if (ci, n) == WAVER and P['wave'][0] <= x <= P['wave'][1]:
                    T.dot(x - 1, yh - (1 if q % 2 == 0 else 0), 'on_skin', skin + 0.6)


# ---- the near foliage: larger crowns of unlike size, dark shade showing between them, a few spruces

def foliage(T, skyline, foot, seed, cell=(6.0, 4.4), size=(2.2, 4.6), spruces=()):
    """Near foliage under a skyline ((x, row) points) down to `foot`: deep crimson shade first, then maple and birch crowns of unlike size on a jittered grid, a few left out so the shade
    shows; each lit at its upper right with a knobbed edge; then hand-placed spruces ((x, foot, tall))."""
    line = curve(skyline, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    T.put(on, 'on_scarlet', whole(0.8 + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed), 2))
    cw, ch = cell
    y, row = float(np.min(line)), 0
    while y < foot + 3:
        x = -2.0 + (row % 2) * cw / 2
        while x < N + 3:
            cx = x + (_hash(x, y, seed) - 0.5) * cw * 0.8
            cy = y + (_hash(x, y, seed + 1) - 0.5) * ch * 0.6
            top = float(curve(skyline, np.array([cx]))[0])
            h = _hash(cx, cy, seed + 2)
            if top + 1.0 <= cy and h > 0.16:
                r = size[0] + (size[1] - size[0]) * _hash(cx, cy, seed + 3)
                kind = 2 if h < 0.34 else 1 if h < 0.6 else 0
                u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
                turn = np.arctan2(v, u)
                d = np.hypot(u, v) - 0.12 * np.sin(5 * turn + 2.3 * cx) - 0.07 * np.sin(8 * turn + cy)
                lit = np.hypot(u - 0.45, v + 0.5)
                tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.0) - (0.6 if kind == 2 else 0.0)
                T.put((d < 1) & on, CROWN_RAMP[kind], whole(tone, 2))
            x += cw
        y += ch
        row += 1
    for x, f, tall in spruces:
        spruce(T, x, f, tall, seed)
    return on


def spruce(T, x, foot, tall, seed=0):
    """A near spruce: a dark spire whose tiers step out and back, the left and right boughs a row apart, a lit edge on the right, bare trunk at its foot."""
    top = foot - tall
    for y in range(int(top), int(foot) + 1):
        k = (y - top) / tall
        if k > 0.92:
            T.dot(x, y, 'on_wood', 1.6)
            continue
        w = 0.4 + 3.4 * k * (0.75 + 0.5 * ((y + seed) % 3 == 0))
        wl = int(w) if (y + seed) % 2 else max(0, int(w) - 1)
        for dx in range(-wl, int(w) + 1):
            T.dot(x + dx, y, 'on_spruce', 4.4 if dx == int(w) and dx > 0 else 2.2 if dx < 0 else 3.0)


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)],
        far=[([(14, 19), (24, 17), (34, 18.5), (44, 16), (56, 18), (64, 17)], 6.8), ([(16, 23), (28, 21), (40, 22.5), (52, 20.5), (64, 21)], 5.6)],
        slopes=dict(skyline=[(12, 21), (20, 25), (28, 31), (34, 35), (40, 33), (48, 27), (56, 22), (64, 19)], foot=48, haze=1.0, cell=(3.6, 2.6), seed=17),
        haze=(0.72, 0.25, 22, 46),
        wall=dict(skyline=[(0, 0), (5, 1), (9, 4), (13, 8), (17, 14), (21, 21), (24, 27), (26, 40), (27, 64)], foot=50, haze=0.3, seed=23),
        cliff=dict(top=[(3, 15), (4, 12), (6, 14), (7, 10), (9, 13), (10, 12), (12, 15), (13, 12), (16, 18)], foot=47, ledges=((12, 15, 28), (3, 5, 33), (13, 15, 42)),
                   cracks=(((4, 14), (8, 22)), ((14, 14), (12, 24)), ((3, 36), (6, 44)))),
        fall=dict(path=[(18, 8.8), (26, 9.8), (34, 10.2), (41, 9.8), (48, 11.4), (54, 13.8)], width=[(18, 1.4), (30, 2.0), (44, 2.8), (54, 3.4)], ledges=(27, 41)),
        fallveil=[(10, 34, 2.6)],
        river=dict(banks=[(46, 26, 31), (52, 18, 34), (58, 8, 38), (63, 0, 44)], stops=[(46, 5.4), (63, 3.6)]),
        floor=[(14, 54), (30, 58), (44, 64), (64, 72)],
        floor_trees=dict(skyline=[(0, 46), (16, 44), (26, 45), (40, 43), (56, 42), (64, 42)], foot=63, seed=37, cell=(5.4, 4.0), size=(2.0, 3.8), spruces=((20, 52, 9),)),
        track=(18.0, 26.0, 64.0, 40.0, 1.4, 2.6),
        near=dict(skyline=[(30, 64), (36, 58), (42, 53), (50, 49), (58, 46), (64, 44)], foot=63, seed=29, cell=(7.0, 5.2), size=(2.8, 5.4), spruces=((43, 64, 15), (51, 62, 11))),
        base=[(57, 60, 3.6), (62, 57, 3.4), (60, 63, 3.0)],
        birch=dict(x=60, top=24, foot=63, crown=[(60, 14, 5.5), (56, 21, 4.5), (63, 26, 4.0), (58, 30, 3.2)]),
        endtrees=[(17, 24, 3.2), (20, 28, 2.8), (16, 30, 3.0)],
        ledgetrees=[(2, 3, 3.6), (8, 5, 3.0), (13, 9, 2.6), (2, 19, 3.0), (17, 23, 3.0), (3, 31, 3.2), (16, 35, 3.0), (4, 43, 3.0), (16, 46, 3.2)],
        wave=(45, 50), nose0=37.0),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        far=[([(10, 30), (24, 28.5), (40, 29.5), (54, 28.5), (64, 27)], 6.8), ([(10, 33), (26, 31.5), (42, 32.5), (56, 31), (64, 30)], 5.6)],
        slopes=dict(skyline=[(10, 33), (20, 35), (28, 38), (34, 40), (40, 39), (48, 35), (56, 31), (64, 27)], foot=52, haze=1.0, cell=(3.6, 2.6), seed=17),
        haze=(0.72, 0.25, 32, 50),
        wall=dict(skyline=[(0, 3), (4, 6), (7, 11), (9, 18), (10, 28), (13, 33), (16, 38), (18, 48), (19, 64)], foot=56, haze=0.3, seed=23),
        cliff=dict(top=[(1, 14), (2, 13), (4, 15), (5, 14), (7, 17), (8, 16), (9, 20)], foot=53, ledges=((7, 9, 32), (1, 2, 38), (8, 10, 48)),
                   cracks=(((1, 16), (4, 22)), ((5, 16), (7, 21)))),
        fall=dict(path=[(25, 4.6), (33, 5.4), (44, 5.0), (52, 6.4), (58, 9.2)], width=[(25, 1.4), (38, 2.0), (50, 2.8), (58, 3.4)], ledges=(31, 47)),
        fallveil=[(5, 40, 2.4)],
        river=dict(banks=[(52, 22, 27), (56, 14, 30), (60, 6, 34), (63, 0, 38)], stops=[(52, 5.2), (63, 3.6)]),
        floor=[(10, 58), (30, 61), (44, 66), (64, 74)],
        floor_trees=dict(skyline=[(0, 50), (16, 49), (26, 50), (40, 48), (56, 47), (64, 47)], foot=63, seed=37, cell=(5.4, 4.0), size=(2.0, 3.6), spruces=((18, 57, 8),)),
        track=(14.0, 35.0, 64.0, 47.0, 1.4, 2.5),
        near=dict(skyline=[(30, 64), (38, 61), (46, 57), (54, 54), (64, 52)], foot=63, seed=29, cell=(7.0, 5.2), size=(2.6, 5.0), spruces=((46, 63, 10),)),
        base=[(57, 61, 3.2), (62, 59, 3.2), (60, 63, 2.8)],
        birch=dict(x=60, top=26, foot=63, crown=[(60, 22, 4.4), (58, 29, 3.6), (62, 32, 4.0), (59, 37, 2.8)]),
        endtrees=[(13, 33, 3.0), (16, 37, 2.6), (12, 39, 2.8)],
        ledgetrees=[(0, 24, 2.8), (9, 27, 2.4), (0, 35, 2.8), (9, 40, 2.6), (0, 46, 2.8), (9, 51, 2.6)],
        wave=(41, 46), nose0=42.0),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)


def crowns(T, spots, seed):
    """A few maple crowns in front of the deck's far end, where the train comes out of the trees: (x, row, radius) each, scarlet and orange."""
    for i, (cx, cy, r) in enumerate(spots):
        u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        lit = np.hypot(u - 0.45, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2)
        T.put(d < 1, CROWN_RAMP[i % 2], tone)


_STILL = {}


def still(art):
    """Everything that stands still, and `cover`: the trees in front of the train."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], P['slopes']['foot'])
        far = hill(T, **P['slopes'])
        most, least, r0, r1 = P['haze']
        T.haze = np.where(far | (T.name == T.index('on_haze')), least + (most - least) * np.clip((r1 - YY) / (r1 - r0), 0, 1), 0.0)
        hz_step, hz_name = T.step.copy(), T.name.copy()
        foliage(T, **P['floor_trees'])
        river(T, **P['river'])
        hill(T, **P['wall'])
        cliff(T, **P['cliff'])
        crowns(T, P['ledgetrees'], 33)
        veil = T.copy()
        crowns(T, P['fallveil'], 39)
        T.fallcover = (T.step != veil.step) | (T.name != veil.name)
        trestle(T, P)
        foliage(T, **P['near'])
        before = T.copy()
        birch(T, **P['birch'])
        crowns(T, P['base'], 35)
        crowns(T, P['endtrees'], 31)
        uncross(T, keep=CALM if not art else None)
        T.cover = (T.step != before.step) | (T.name != before.name)
        T.hz = np.where((T.step == hz_step) & (T.name == hz_name), T.haze, 0.0)
        _STILL[art] = T
    return _STILL[art]


def scene(art, q):
    """Step q of 16: the train run on q steps, the waterfall's threads down 2q rows."""
    P = PLAN[art]
    T = still(art).copy()
    fall(T, p=q, cover=still(art).fallcover, **P['fall'])
    train(T, P, q, still(art).cover)
    return T


HAZE = rgb('#A8A6C4')          # the canyon's blue haze, laid over the far slopes


def frame_at(q, art):
    """A step: the far slopes hazed toward blue lilac, except where the train or anything nearer covers them."""
    im = np.zeros((N, N, 3))
    T0, T = still(art), scene(art, q)
    T.lay(im)
    h = np.where((T.step == T0.step) & (T.name == T0.name), T0.hz, 0.0)
    h = np.round(h * 8) / 8
    return im + (np.array(HAZE, float) - im) * h[..., None]


_CACHE = {}


def unplus(fr, lum=12, rounds=4):
    """The haze is laid after uncross() has run, so break once more any small plus of five pixels that stands still through the loop and stands out from its four corners, on the frames
    themselves: its left arm takes the colour of the corner above it, in every frame."""
    still_ = (fr == fr[:1]).all(axis=(0, 3))
    for _ in range(rounds):
        g = fr[0] @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y + 1, x + 1) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if still_[y:y + 3, x:x + 3].all()]
        if not hits:
            return
        for y, x in hits:
            fr[:, y, x - 1] = fr[:, y - 1, x - 1]


def film(art):
    """48 frames: the train and the water step on the first frame of each three of the beat and hold two."""
    if art not in _CACHE:
        poses = np.stack([np.clip(frame_at(q, art), 0, 255).round() for q in range(FRAMES // 3)])
        _CACHE[art] = np.stack([poses[k // 3] for k in range(FRAMES)])
        unplus(_CACHE[art])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'train')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'canyon morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
