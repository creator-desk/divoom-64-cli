"""muskoka-steamer: an old white steamship with a tall funnel passes boathouses and red maples on a Muskoka lake, a child at the rail; Ontario, on a 64x64 LED panel.

The picture. A clear October morning on a Muskoka lake, seen from a cottage deck high on the shore. Across the water a low hill of maples at their reddest, scarlet, orange and gold with a few
dark spruce among them, comes down to a rim of pink granite at the water, where two boathouses stand in the lake: one of dark red-brown boards, one painted cream, each with a hipped roof of
grey shingles, white trim under the eaves, one small window and a wide dark boat slip at the water. In front of them an old lake steamer passes from left to right, side on: a white hull with
a gentle sheer and a counter stern, a varnished strake and a dark boot top; a long saloon on the main deck with a row of narrow windows and the open after deck under the overhang; on the
upper deck an open rail, the varnished wheelhouse forward with windows across its front and side under a white roof, and amidships the tall buff funnel with its black top and a pale steam pipe
up its front, raked a little aft, its coal smoke trailing back over the hill. It is a generic steamer of the lakes, with no name, flag or line's colours. At the after end of the upper rail stand a grown-up in a red jacket and a child in a yellow one. The lake
is a deep, calm blue: the far shore lies in it as a short broken band, the steamer as a few short level bands of paler blue under its hull, fading downward, and its bow wave and wake spread white across it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the child waves, arm high, as the whistle on the funnel's front sends up a white puff of steam. The
child waves on while the steam rises and thins away, then rests both hands on the rail; the steamer goes steadily on, its bow wave and wake running back along the water and its smoke
drifting back over the hill, until the whistle blows again and the child waves.

The face. The sky holds the clock; the hill keeps below row 28 between the side columns and rises only at the edges. The far shore, the boathouses and the steamer lie below it. The funnel's
top, its smoke and the whistle's steam stay under row 28.

Scale (a person is 1.7 m). f = 150 px. Art: the eye is 8 m above the water, the horizon on row 19; a point Y m away lies 8 f / Y rows under it. The steamer is 45 m out, 3.3 px a metre:
17.6 m long is 58 px, the upper deck 3.4 m over the water, the funnel 1.5 m across (5 px) and its top 7.5 m (13 rows over the upper deck); the grown-up at its rail is 6 rows, the child, about ten, 5 rows, with a pale lens of glassy
water behind their heads. The far
shore is 200 m off, 0.75 px a metre: a boathouse 13 m long and 9 m high is 10 x 7 px, the hill 25 m high 19 rows. Face: the eye is 12 m up, the horizon on row 27; the steamer is 58 m out, 2.6
px a metre (46 px long, the funnel 4 px across, the grown-up 5 rows, the child 4), the far shore again 200 m off.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pair, the on_* ramps, Tones, uncross, curve, veil, sky, far_hills, hill_crowns, hill, spire, lake, mirror (here
with a reach, and leaving the boat slips out), vn, ease, whole, colours, beat. Its own: the ramp on_muskoka_buff (the funnel); `granite_rim`, `boathouse`, `ship_masks` and `steamer` (the
steamer from a plan in metres, at any px a metre), `whistle_at`, `upper_rail`, `people`, `glassy`, `ship_mirror`, `wake`, `plume` (the smoke) and `puff` (the whistle's steam)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'muskoka-steamer'
FRAMES, SPEED = 48, 200
META = {"title": "Muskoka Steamer", "category": "nature",
        "description": "An old white lake steamer with a tall buff funnel passes boathouses and red October maples on a Muskoka lake, smoke trailing back, as a child at the upper rail waves. "
                       "#ontario #autumn #pixelart"}
# the series' dark text pair, for pale skies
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

# ---- the lake

def lake(T, top, stops):
    """The lake from the far shore down: dark still blue, (row, step) stops paling a little toward the far shore where it holds the sky."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    on = YY >= top
    T.put(on, 'on_lake', whole(s, 4))
    return on


def mirror(T, shore, depth=0.35, seed=41, reach=99):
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
            if y - s > reach:
                continue
            # each row of the mirror slides a column or two on the swell, so nothing in it stands as an upright post
            xs = int(np.clip(x + np.round(2.6 * (_hash(float(y), 0.0, seed + 1) - 0.5)), 0, N - 1))
            br = vn(x / 9.0 + 0.3 * y, y / 1.3, 1.0, seed) + 0.45 * far
            name = T.names[src_name[ys, xs]]
            if name == 'on_steel':
                continue
            if name in ('on_day', 'on_haze'):
                T.step[y, x] = whole(min(6.4, 4.6 + 0.3 * (src_step[ys, xs] - 4.0)) - 0.8 * far - 0.8 * (br > 0.75), 4)
                continue
            if br > 0.78 - 0.2 * far or far > (0.85 if name in ('on_scarlet', 'on_ember') and x >= 20 else 0.55):
                continue
            T.step[y, x] = max(0.4, src_step[ys, xs] * (1 - depth) - 1.6 * far - (1.0 if name == 'on_gold' else 0.0))
            T.name[y, x] = src_name[ys, xs]


# ---- this design's own ramps
pk.register_ramps({
    # the steamer's funnel, buff: umber shade (0-2), ochre (3-5), buff (6-8), cream lit (9-10)
    'on_muskoka_buff': pk.make_ramp(['#3A2A2C', '#6E5038', '#A8834E', '#D2AE72', '#ECD29C', '#FFF2D2']),
})


# ---- the far shore: maples and pines on a low hill, a rim of pink granite, and the boathouses at the water

def granite_rim(T, foot, seed=23):
    """A low rim of pink granite along the far shore: two rows, the top one lit, broken by the trees in a few places."""
    for x in range(N):
        if vn(float(x), 0.0, 3.0, seed) > 0.78:
            continue
        T.dot(x, foot, 'on_granite', 5.0 + 1.6 * (vn(float(x), 1.0, 2.0, seed + 1) > 0.55))


def boathouse(T, x, foot, w, wall, seed=0):
    """A Muskoka boathouse standing in the water, seen side on from across the lake, 7 rows: a hipped roof of grey shingles (three rows, lit toward the sun, its eaves a column past the walls),
    white trim under the eaves, two rows of boarded upper storey in its paint (wall: (ramp, step)) with one small window off to the right, and at the water one wide dark boat slip on the left.
    Its foot is on the waterline row `foot`."""
    ramp, step = wall
    top = foot - 6
    for j in range(3):
        for i in range(2 - 2 * (j > 0) - (j > 1), w - 2 + 2 * (j > 0) + (j > 1)):
            T.dot(x + i, top + j, 'on_greystone', (4.6 if j == 0 else 3.2 if j == 1 else 2.2) + (1.0 if i >= w - 3 + j else 0.0))
    for i in range(w):
        T.dot(x + i, top + 3, 'on_white', 7.6)
        for j in (4, 5, 6):
            T.dot(x + i, top + j, ramp, step + (0.8 if i == w - 1 else 0.0) - 0.4 * (j == 6))
    T.dot(x + w - 3, top + 4, 'on_lake', 3.0)
    for i in range(1, w - 4):
        for j in (5, 6):
            T.dot(x + i, top + j, 'on_steel', 0.6 + 0.6 * (j == 5))


# ---- the steamer: a generic old lake steamer, bow to the right, side on. Drawn from a plan in metres, from the stern at u = 0 to the stem at u = 17.6, with heights z over the waterline,
# so that each version can draw it at its own px a metre. The hull white with a varnished strake and a dark boot top; a long saloon on the main deck with a row of windows, an open after deck
# under the overhang of the upper deck; on the upper deck an open rail, the wheelhouse forward with windows across its front and side, and the tall buff funnel with its black top and steam pipe amidships.
SHIP = dict(L=17.6, deck=1.3, stern=1.7, bow=2.4, rise=10.0, counter=1.6, stem=17.3, rake=0.0, saloon=(2.6, 12.4), roof=3.4, over=(0.9, 13.2), rail=0.95,
            pilot=(11.4, 13.6, 5.5), funnel=(8.6, 1.5, 7.5), band=0.6)


def ship_masks(x0, wl, s):
    """The steamer's parts as masks over the panel, its stern at column x0 and its waterline on row wl, at s px a metre."""
    S = SHIP
    U = (XX + 0.5 - x0) / s
    Z = (wl + 0.5 - YY) / s
    sheer = np.where(U < S['rise'], S['deck'] + (S['stern'] - S['deck']) * ease(1 - U / 4.0), S['deck'] + (S['bow'] - S['deck']) * ease((U - S['rise']) / (S['L'] - S['rise'])))
    # the deck edge in whole rows, so the sheer steps cleanly
    deck_row = np.round(wl + 0.5 - sheer * s)
    stern = S['counter'] * np.clip(1 - Z / S['stern'], 0, 1) ** 1.6
    stem = S['stem'] + S['rake'] * Z / S['bow']
    hull = (YY <= wl) & (YY >= deck_row) & (U >= stern) & (U <= stem)
    roof_row = int(round(wl + 0.5 - S['roof'] * s))
    rail_row = int(round(wl + 0.5 - (S['roof'] + S['rail']) * s))
    o0, o1 = S['over']
    a0, a1 = S['saloon']
    saloon = (YY < deck_row) & (YY > roof_row) & (U >= a0) & (U <= a1)
    aft = (YY < deck_row) & (YY > roof_row) & (U >= o0) & (U < a0)
    roof = (YY == roof_row) & (U >= o0) & (U <= o1)
    p0, p1, ptop = S['pilot']
    ptop_row = int(round(wl + 0.5 - ptop * s))
    pilot = (YY < roof_row) & (YY >= ptop_row) & (U >= p0) & (U <= p1)
    fc, fw, ftop = S['funnel']
    ftop_row = int(round(wl + 0.5 - ftop * s))
    lean = 0.11 * np.clip(Z - S['roof'], 0, None)
    fu = U + lean
    funnel = (YY < roof_row) & (YY >= ftop_row) & (np.abs(fu - fc) <= fw / 2)
    # the steam pipe: one pale column up the funnel's front, from the deck to the whistle two rows under the black top
    pipe = np.zeros((N, N), bool)
    for y in range(ftop_row + 2, roof_row):
        xs = np.nonzero(funnel[y])[0]
        if len(xs) and xs.max() + 1 < N:
            pipe[y, xs.max() + 1] = True
    return dict(U=U, Z=Z, deck_row=deck_row, hull=hull, saloon=saloon, aft=aft, roof=roof, pilot=pilot, funnel=funnel, pipe=pipe,
                roof_row=roof_row, rail_row=rail_row, ptop_row=ptop_row, ftop_row=ftop_row, fu=fu)


def col(x0, s, u):
    """The column of a point u metres from the stern."""
    return int(np.floor(x0 + u * s))


def steamer(T, x0, wl, s):
    """Lay the steamer. Light from the upper right: the sides facing us mid-lit cream, what faces the bow lit, the undersides of the decks in blue shade."""
    S = SHIP
    m = ship_masks(x0, wl, s)
    U, hull = m['U'], m['hull']
    dr = m['deck_row']
    # hull: cream, shading toward the waterline as it curves under, a lit gunwale, a varnished strake two rows under it, a dark boot top, the counter's underside in shade
    T.put(hull, 'on_white', 6.2)
    T.put(hull & (YY >= wl - 1), 'on_white', 4.6)
    T.put(hull & (YY == dr), 'on_white', 8.6)
    T.put(hull & (YY == dr + 2) & (U < S['rise'] + 1.5), 'on_wood', 5.2)
    T.put(hull & (YY == wl) & (U > S['counter'] - 0.2), 'on_steel', 1.2)
    T.put(hull & (U < S['counter'] + 0.1) & (YY >= wl - 1), 'on_white', 3.0)
    bow = hull & (U > S['stem'] + S['rake'] * m['Z'] / S['bow'] - 1.0 / s)
    T.put(bow & (YY < wl), 'on_white', 8.4)
    # the open after deck under the overhang: dim, a low white bulwark two rows high, one post at the corner
    aft = m['aft']
    T.put(aft, 'on_white', 3.0)
    T.put(aft & (YY >= dr - 2), 'on_white', 6.0)
    T.put(aft & (np.abs(U - S['over'][0] - 0.5 / s) < 0.5 / s), 'on_white', 6.0)
    # the saloon: cream walls, a shade row under the overhanging deck, a row of windows two rows tall
    sal = m['saloon']
    T.put(sal, 'on_white', 6.6)
    T.put(sal & (YY == m['roof_row'] + 1), 'on_white', 3.4)
    a0, a1 = S['saloon']
    wtop = m['roof_row'] + 3
    tall = 2 if s > 3 else 1
    for x in range(col(x0, s, a0) + 2, col(x0, s, a1) - 1, 2):
        T.dot(x, wtop, 'on_lake', 3.4)
        if tall > 1:
            T.dot(x, wtop + 1, 'on_lake', 2.2)
    T.put(sal & (U > a1 - 1.0 / s), 'on_white', 8.0)
    # the upper deck's edge: lit
    T.put(m['roof'], 'on_white', 9.0)
    T.put(m['roof'] & (U < S['over'][0] + 1.0 / s), 'on_white', 6.0)
    # the wheelhouse: varnished wood, its front lit; a row of window panes along its side with wood between, glass across its front; a white roof a column wider at each end
    pil = m['pilot']
    p0, p1, ptop = S['pilot']
    T.put(pil, 'on_wood', 6.0)
    front = pil & (U > p1 - 1.0 / s)
    T.put(front, 'on_wood', 7.4)
    g0 = m['ptop_row'] + 2
    rows = (YY >= g0) & (YY <= g0 + (1 if s > 3 else 0))
    xa = col(x0, s, p0)
    pane = rows & pil & ~front & (XX > xa) & ((XX - xa) % 2 == 1)
    T.put(pane, 'on_lake', np.where(YY == g0, 4.0, 2.8))
    T.put(rows & front, 'on_lake', np.where(YY == g0, 5.2, 3.8))
    T.put(pil & (YY == m['ptop_row']), 'on_white', 9.2)
    T.put(pil & (YY == m['ptop_row'] + 1), 'on_wood', 4.4)
    top = np.nonzero(pil[m['ptop_row']])[0]
    T.dot(int(top.max()) + 1, m['ptop_row'], 'on_white', 9.4)
    T.dot(int(top.min()) - 1, m['ptop_row'], 'on_white', 7.8)
    # the funnel: buff, lit on its right, a black top, a brass whistle on its front
    fun = m['funnel']
    fc, fw, ftop = S['funnel']
    rel = (m['fu'] - fc) / (fw / 2)
    T.put(fun, 'on_muskoka_buff', np.where(rel < -0.45, 3.6, np.where(rel < 0.4, 5.6, 7.4)))
    T.put(fun & (YY <= m['ftop_row'] + int(round(S['band'] * s)) - 1), 'on_steel', np.where(rel < 0.4, 1.0, 2.4))
    T.put(m['pipe'], 'on_white', 8.8)
    wx, wy = whistle_at(m, x0, s)
    T.dot(wx, wy, 'on_muskoka_buff', 8.6)
    return m


def whistle_at(m, x0, s):
    """The whistle: at the top of the steam pipe, two rows under the funnel's black top."""
    ys, xs = np.nonzero(m['pipe'])
    y = int(ys.min())
    return int(xs[ys == y][0]), y


def upper_rail(T, m, x0, s, people):
    """The upper deck's open rail: a lit top rail and stanchions about 1.3 m apart, none within a column of a person or the funnel, stopping at the wheelhouse."""
    S = SHIP
    r, d = m['rail_row'], m['roof_row']
    x_a = col(x0, s, S['over'][0] + 0.15)
    x_b = col(x0, s, S['pilot'][0]) - 1
    busy = set()
    for px, w in people:
        busy |= set(range(px - 1, px + w + 1))
    busy |= {x for x in range(N) if m['funnel'][d - 1, x] or m['pipe'][d - 1, x]}
    busy |= {x + 1 for x in busy} | {x - 1 for x in busy if x - 1 in busy}
    for x in range(x_a, x_b + 1):
        if not (m['funnel'][r, x] or m['pipe'][r, x]):
            T.dot(x, r, 'on_white', 8.2)
    step = max(3, int(round(1.3 * s)))
    for x in range(x_a, x_b + 1, step):
        if x in busy:
            continue
        for y in range(r + 1, d):
            T.dot(x, y, 'on_white', 6.4)


# ---- the people at the after rail of the upper deck, seen side on from the water, facing us a little. A child waving, a grown-up beside.
# k hair, e ear, S skin, C c lit cheek, y Y jacket (shade, lit), t trousers, a sleeve, h hand
PEOPLE = {
    True: {
        'child_rest': ['kkk..',
                       'eSc..',
                       'yYY..',
                       'yYYa.',
                       '.tt..'],
        'child_wave': ['...h.',
                       'kkka.',
                       'eSca.',
                       'yYY..',
                       'yYY..',
                       '.tt..'],
        'child_high': ['....h',
                       'kkk.a',
                       'eSca.',
                       'yYY..',
                       'yYY..',
                       '.tt..'],
        'adult': ['.kk.',
                  '.SC.',
                  '.yY.',
                  'ayY.',
                  '.yY.',
                  '.tt.'],
    },
}
PEOPLE[False] = {     # the face's steamer is drawn smaller, 2.6 px a metre: the grown-up 5 rows, the child 4
    'child_rest': ['kkk..',
                   'eSc..',
                   'yYYa.',
                   '.tt..'],
    'child_wave': ['...h.',
                   'kkka.',
                   'eSca.',
                   'yYY..',
                   '.tt..'],
    'child_high': ['....h',
                   'kkk.a',
                   'eSca.',
                   'yYY..',
                   '.tt..'],
    'adult': ['.kk.',
              '.SC.',
              'ayY.',
              '.yY.',
              '.tt.'],
}
CHILD_INK = dict(k=('on_fur', 0.6), e=('on_skin', 3.4), S=('on_skin', 4.0), c=('on_skin', 5.6), y=('on_yellow', 4.8), Y=('on_yellow', 6.6), a=('on_yellow', 5.6), h=('on_skin', 4.0), t=('on_denim', 2.6))
ADULT_INK = dict(k=('on_fur', 3.6), S=('on_skin', 7.0), C=('on_skin', 8.4), y=('on_red', 3.4), Y=('on_red', 4.8), a=('on_red', 3.2), h=('on_skin', 7.6), t=('on_steel', 2.2))


PEOPLE_AT = {True: [(8, 4), (12, 4)], False: [(12, 4), (16, 4)]}     # (column, width): the grown-up, then the child


def people(T, m, x0, s, pose, art):
    """The two at the after rail, standing on the upper deck (their feet on the row over its edge), drawn over the rail so that no upright of them crosses it."""
    S = PEOPLE[art]
    foot = m['roof_row'] - 1
    (ax, _), (cx, _) = PEOPLE_AT[art]
    T.sprite(S['adult'], ax, foot, ADULT_INK)
    T.sprite(S['child_' + pose], cx, foot, CHILD_INK)


# ---- the water round the steamer

def glassy(T, m, at, seed=67):
    """A lens of glassy pale water behind the heads at the after rail, where the lake holds the sky, so dark hair and brown skin stand against light: ragged at its ends."""
    (x0, _), (x1, w1) = at
    top, bottom = m['roof_row'] - 8, m['roof_row'] - 1
    d = np.hypot((XX - (x0 + x1 + w1) / 2.0) / ((x1 + w1 - x0) / 2.0 + 4), (YY - (top + bottom) / 2.0) / ((bottom - top) / 2.0 + 0.5))
    d = d + 0.25 * (vn(XX / 2.0, YY, 1.0, seed) - 0.5)
    on = (d < 1) & (T.name == T.index('on_lake'))
    T.put(on, 'on_lake', np.where(d < 0.7, 7.4, 6.8))


# the mirror's bands: (rows under the waterline, step on the lake's ramp, share of each run lit)
BANDS = ((1, 6.6, 0.8), (2, 6.0, 0.7), (4, 5.8, 0.55), (5, 5.5, 0.45), (8, 5.4, 0.35), (11, 5.2, 0.25))


def ship_mirror(T, m, wl, seed=63):
    """The steamer in the water under it: a few broken level bands of its white shifted to the lake's blue, one row each, under the columns where the hull is, in runs of 3-7 px with dark water
    between them, paler and fuller near the hull and thinning and darker downward."""
    lake_i = T.index('on_lake')
    over = m['hull'].any(axis=0)
    for dy, step, share in BANDS:
        y = wl + dy
        if y >= N:
            continue
        x = int(4 * _hash(float(dy), 0.0, seed))
        while x < N:
            run = 3 + int(5 * _hash(float(x), float(dy), seed + 1))
            if _hash(float(x), float(dy), seed + 2) < share:
                for i in range(x, min(N, x + run)):
                    if over[i] and T.name[y, i] == lake_i:
                        T.step[y, i] = step
            x += run + 2 + int(3 * _hash(float(x), float(dy), seed + 3))


def wake(T, m, x0, wl, s, p):
    """The water the steamer pushes aside. At the stem a white crest of foam two rows high and a line of foam back along the waterline; from it the bow wave spreads back and toward us, a white
    line breaking into dashes that run back half a column a pose (16 columns a loop) and pale into the lake's blue. Behind the stern the screw's churn, a band of white foam two rows deep thinning
    back, and the two arms of the wake opening, both in dashes that run back the same way."""
    S = SHIP
    xb = col(x0, s, S['stem'])
    xs = col(x0, s, S['counter'] * 0.6)
    for dx, dy, st in ((1, 0, 9.0), (1, -1, 7.6), (2, 1, 7.0), (0, 1, 8.4), (1, 1, 8.8)):
        T.dot(xb + dx, wl + dy, 'on_white', st)
    for j in range(1, 12):
        if ((j + p // 2) % 6) < 4:
            T.dot(xb - j, wl + 1, 'on_white', 8.2 - 0.3 * j)
    for j in range(0, 30):
        y = wl + 2 + 0.24 * j
        if ((j - p // 2) % 8) < 2 or (j > 20 and _hash(float(j), 1.0, 71) > 0.5):
            continue
        T.dot(xb - 1 - j, y, 'on_white', 8.0 - 0.22 * j) if j < 14 else T.dot(xb - 1 - j, y, 'on_lake', 7.0 - 0.05 * j)
    for j in range(0, 12):
        for k in range(2):
            if ((j + 3 * k - p // 2) % 5) < 3 and j < 12 - 4 * k:
                T.dot(xs - j, wl + k, 'on_white', 8.4 - 0.35 * j - 0.6 * k)
    for side, slope in ((0, 0.04), (1, 0.34)):
        for j in range(4, 28):
            y = wl + 1 + side + slope * j
            if ((j - p // 2) % 8) < 2 or (j > 20 and _hash(float(j), float(side), 73) > 0.5):
                continue
            T.dot(xs - j, y, 'on_white', 7.4 - 0.2 * j) if j < 12 else T.dot(xs - j, y, 'on_lake', 6.8 - 0.05 * j)


def plume(p, at, rise=2.4, keep_below=None, seed=77):
    """The funnel's smoke at pose p as a thickness 0..1: an unbroken column trailing back to the left from the funnel's top, dense there, widening and thinning as it goes, rising a little and then
    lying level; soft swells drift back along it a column a pose, 16 columns apart, so the loop closes."""
    fx, fy = at
    d = fx - XX
    c = fy - 0.6 - rise * (1 - np.exp(-np.clip(d, 0, None) / 6.0)) - 0.02 * rise * d
    h = 1.3 + 0.15 * np.clip(d, 0, None)
    a = np.clip(1.25 - ((YY - c) / h) ** 2, 0, 1) * (d >= -1) * np.exp(-np.clip(d, 0, None) / 30.0)
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * (d - p) / 16.0)
    t = a * swell * (1.0 - 0.35 * (vn(XX / 3.0, YY / 2.0, 1.0, seed) - 0.5))
    if keep_below is not None:
        t = np.where(YY < keep_below, 0.0, t)
    return np.clip(t, 0, 1)


def puff(p, at):
    """The whistle's steam: a small white cloud of three round lobes rising from the whistle, grown over three poses, held two, then rising a little and fading over five (poses 29 round
    to 7). Returns (thickness, shade): the shade is its lower, grey side."""
    k = (p - 29) % BEATS
    z = np.zeros((N, N))
    if k > 10:
        return z, z
    x, y = at
    size = (1.0, 1.1, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.55, 1.6)[k]
    fade = (0.55, 0.9, 1.0, 1.0, 1.0, 0.85, 0.7, 0.55, 0.4, 0.25, 0.12)[k]
    rise = 0.35 * max(0, k - 4)
    t = z
    for ox, oy, r in ((0.8, -3.2, 1.0), (2.4, -3.8, 0.85), (1.2, -4.8, 0.8)):
        cx, cy = x + ox * size, y + oy * size - rise
        d = np.hypot(XX - cx, (YY - cy) / 1.1) / (1.5 * r * size)
        t = np.maximum(t, np.clip(3.2 - 2.6 * d, 0, 1))
    low = np.clip((YY - (y - 3.4 * size - rise)) / 2.0, 0, 1)
    return t * fade, t * fade * low


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)],
        far=[([(0, 14), (16, 12), (30, 14), (44, 11), (64, 13)], 6.6)],
        hill=dict(skyline=[(0, 7), (8, 5), (18, 7), (26, 10), (31, 14), (36, 16), (42, 15), (50, 11), (58, 9), (64, 8)], foot=25, haze=1.2),
        boathouses=[(18, 10, ('on_ember', 2.6)), (50, 9, ('on_birch', 6.4))],
        lake=[(26, 6.6), (34, 6.0), (46, 5.0), (64, 4.2)],
        ship=(4, 46, 3.33)),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        far=[([(0, 24), (14, 30), (30, 31), (48, 30), (64, 23)], 6.6)],
        hill=dict(skyline=[(0, 14), (5, 15), (9, 21), (13, 28), (22, 29), (32, 30), (42, 29), (50, 28), (54, 22), (58, 17), (64, 16)], foot=36, haze=1.0),
        boathouses=[(14, 9, ('on_ember', 2.6)), (46, 8, ('on_birch', 6.4))],
        lake=[(37, 6.4), (44, 5.6), (57, 5.0), (64, 4.4)],
        ship=(9, 58, 2.6)),
}

_STILL = {}


def still(art):
    """Everything that never moves, the steamer included; T.ship keeps its masks."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], P['hill']['foot'])
        hill(T, **P['hill'])
        foot = P['hill']['foot']
        granite_rim(T, foot)
        for x, w, wall in P['boathouses']:
            boathouse(T, x, foot, w, wall)
        lake(T, foot + 1, P['lake'])
        mirror(T, np.full(N, float(foot)), depth=0.5, reach=3)
        x0, wl, s = P['ship']
        glassy(T, ship_masks(x0, wl, s), PEOPLE_AT[art])
        m = steamer(T, x0, wl, s)
        ship_mirror(T, m, wl)
        uncross(T)
        T.ship = m
        _STILL[art] = T
    return _STILL[art]


def child_pose(p):
    """The child waves from pose 28 round to pose 9, arm going between raised and high every two poses, then rests on the rail."""
    k = (p - 28) % BEATS
    if k > 13:
        return 'rest'
    return 'high' if (k // 2) % 2 == 0 else 'wave'


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    m = still(art).ship
    x0, wl, s = P['ship']
    wake(T, m, x0, wl, s, p)
    upper_rail(T, m, x0, s, PEOPLE_AT[art])
    people(T, m, x0, s, child_pose(p), art)
    return T, m


def frame_at(p, art):
    """A pose: the picture, then the funnel's smoke and the whistle's steam laid over it as veils."""
    P = PLAN[art]
    x0, wl, s = P['ship']
    im = np.zeros((N, N, 3))
    T, m = scene(art, p)
    T.lay(im)
    xs = [x for x in range(N) if m['funnel'][m['ftop_row'], x]]
    top = (int(np.mean(xs)), m['ftop_row'])
    im = veil(im, np.where(m['funnel'], 0.0, plume(p, top, 3.6 if art else 0.8, None if art else 28)), ramp='on_mist', step=2.2, most=0.75)
    t, low = puff(p, whistle_at(m, x0, s))
    if not art:
        t, low = np.where(YY < 28, 0.0, t), np.where(YY < 28, 0.0, low)
    im = veil(im, t, ramp='on_mist', step=9.0, most=0.95)
    im = veil(im, low, ramp='on_mist', step=7.0, most=0.25, levels=3)
    return im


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
    skies = {'muskoka morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
