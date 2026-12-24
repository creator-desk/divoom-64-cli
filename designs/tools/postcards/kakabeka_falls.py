"""kakabeka-falls: a wide brown-gold waterfall drops off a shale ledge at Kakabeka, spray and a rainbow, a boardwalk, gold aspens; Ontario, held for 2028, on a 64x64 LED panel.

The picture. A clear October morning at Kakabeka Falls on the Kaministiquia River west of Thunder Bay, seen from a viewing platform on the boardwalk along the gorge's rim, the sun behind us and to
the left. Across the head of the gorge the river, dark under the woods of gold aspen, orange and scarlet maple and dark spruce, slides to a gently curving lip of shale with one small outcrop in it and falls as one wide sheet
across most of the gorge's head, its sides drawing in toward the foot and thinning into separate threads with dark rock between. Its front is many thin upright streaks of unlike length and
tone: amber, the colour of tea, in the top third, then tan, cream where it breaks on a ledge at mid height. At the foot an uneven patch of cream and pale tan foam runs up into the streaks and
trails out to the left in broken curls on the brown river; spray rises over it in soft patches, with a rainbow in it. The gorge's walls are shale in thin beds of uneven thickness, slumped into
scree at the foot and streaked dark where wet: the left wall warm in the sun, the right in shade with two jutting ledges, a ragged tuft of shrub on one. The river runs out toward us, dark root
beer with long lines of foam. Two
people stand at the platform's rail, seen from behind: an adult in a red jacket and a child in teal. Gold aspens lean in at both edges.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: still air, the rainbow clear. The water runs down two rows a pose all the loop. A breath of wind lifts the
spray higher and thicker over the pool (poses 6-22), and the rainbow fades into it; as the spray settles the rainbow comes back and the child points up at it (poses 23-28), then lowers the arm.

The face. The sky holds the clock; the woods keep below row 28 between the side columns and rise only at the edges in the aspens. The falls, the pool, the river and the platform lie below.

Scale (a person is 1.7 m). The falls are about 40 m high: 20 rows from the left lip to the pool on the art version (0.5 px a metre, about 300 m off), 16 on the face. The people are about
20 m from us at 7 px a metre: the adult 13 rows with the head, the child 9; the rail 1 m (7 rows over the floor). A far aspen crown of 10 m is 4-5 px.

Copied from the opener (algonquin_canoe_maples.py on ontario-a): the text pairs, the on_* ramps, Tones, poly, uncross, inks, curve, veil, sky, spire, vn, ease, whole, colours, beat. Its own
ramps: on_kakabeka_water (the tannin water, root beer to cream), on_kakabeka_river (the river below, root beer to foam grey), on_kakabeka_shale (the gorge's shale), on_kakabeka_sunrock (the same shale in the sun). Its own helpers: `woods`
(small crowns, mostly aspen gold), `aspen`, `shale` and `wall` (thin uneven beds, wet streaks, scree), `ledge` (with shrubs), `falls` with `chute_at` and `lip_at` (one sheet off a curving lip, streaks, threads at its sides, a ledge, an outcrop in the lip), `upper_river`,
`head`, `pool`, `boardwalk`, `people`, `rainbow`, `spray`, `unplus` (breaks small pluses, by luma and by colour, on each pose after the spray and rainbow are laid)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kakabeka-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Kakabeka Falls", "category": "nature",
        "description": "A wide brown-gold waterfall drops off a ledge of dark shale into its gorge at Kakabeka Falls in northern Ontario, spray rising with a rainbow in it, people watching from the boardwalk and gold aspens on the rims. "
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



pk.register_ramps({
    # Kakabeka's tannin water: root beer (0-2), amber (3-5), gold tan (6-7), cream foam (8-10)
    'on_kakabeka_water': pk.make_ramp(['#22100E', '#522A16', '#8C521E', '#C68E48', '#EED6A6', '#FFFAF0']),
    # the gorge's shale in thin beds: blue black (0-2), slate (3-5), grey brown in the sun (6-8), pale (9-10)
    # the river below the falls: dark root beer (0-3), brown grey with the sky on it (4-6), foam grey (7-10)
    'on_kakabeka_river': pk.make_ramp(['#120E10', '#2A1C1A', '#4A3028', '#6E5048', '#9C8A88', '#DCD8DC']),
    # the same shale in the sun, warmer: plum black (0-2), brown slate (3-5), warm grey brown (6-8), pale buff (9-10)
    'on_kakabeka_sunrock': pk.make_ramp(['#14101A', '#30262C', '#524240', '#7E6656', '#AC9076', '#DCC8AE']),
    'on_kakabeka_shale': pk.make_ramp(['#0C0E1A', '#22242E', '#3C3A46', '#625A60', '#958A86', '#D2C8BE']),
})
WATER, SHALE = 'on_kakabeka_water', 'on_kakabeka_shale'


# ---- the far woods above the falls and the near aspens

def woods(T, skyline, foot, seed=11, cell=(3.6, 2.6)):
    """The woods along the river above the falls, from a skyline of (x, row) points down to row `foot`: small round crowns on a jittered staggered grid, mostly aspen gold, with orange and
    scarlet maples among them and dark spruce spires standing through; each crown lit at its upper left (the sun is behind us, to the left), the nearer (lower) laid over the farther."""
    line = curve(skyline, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    T.put(on, 'on_gold', whole(1.6 + 0.8 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 9), 2))
    cw, ch = cell
    y, row = float(min(p[1] for p in skyline)), 0
    while y < foot + 1:
        x = -2.0 + (row % 2) * cw / 2
        while x < N + 2:
            cx = x + (_hash(x, y, seed) - 0.5) * cw * 0.7
            cy = y + (_hash(x, y, seed + 1) - 0.5) * ch * 0.6
            top = float(curve(skyline, np.array([cx]))[0])
            if top + 0.8 <= cy <= foot + 0.5:
                h = _hash(cx, cy, seed + 2)
                r = 1.5 + 0.9 * _hash(cx, cy, seed + 3)
                if h < 0.2:
                    spire(T, cx, cy + r, 2 * r + 3.0, on)
                else:
                    ramp, lift = (('on_gold', 0.0) if h < 0.66 else ('on_ember', 0.0) if h < 0.84 else ('on_scarlet', -0.4))
                    u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
                    turn = np.arctan2(v, u)
                    d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx)
                    lit = np.hypot(u + 0.45, v + 0.50)
                    tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.2, 5.8, 4.6], 3.4) + lift + 0.4 * (_hash(cx, cy, seed + 5) - 0.5)
                    T.put((d < 1) & on, ramp, whole(tone, 2))
            x += cw
        y += ch
        row += 1
    return on


def aspen(T, x, foot, top, clumps, seed=0):
    """A near aspen at the gorge's rim: a pale trunk with dark marks from `foot` up into its crown, and gold clumps ((dx, row, radius) from the trunk) lit at their upper left. The trunk shows
    only below the crown's lowest edge (`top` is ignored above it), and not at all if under 3 rows would show, so nothing crosses a pale stem."""
    top = max(top, int(np.ceil(max(cy + r for _, cy, r in clumps))) + 1)
    for y in range(top, foot + 1 if foot - top >= 2 else top):
        T.dot(x, y, 'on_birch', 2.4 if (y * 7 + seed) % 5 == 0 else 7.2)
    for i, (dx, cy, r) in enumerate(clumps):
        cx = x + dx
        u, v = (XX - cx) / (r * 1.1), (YY - cy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.12 * np.sin(6 * turn + i + seed) - 0.07 * np.sin(11 * turn + 2 * i)
        lit = np.hypot(u + 0.45, v + 0.45)
        tone = np.select([lit < 0.5, lit < 0.9, lit < 1.3], [7.6, 6.2, 4.8], 3.2) + 0.6 * (vn(XX, YY, 1.6, seed + i) - 0.5)
        T.put(d < 1, 'on_gold', whole(tone, 2))


# ---- the gorge: shale walls in thin broken beds

def shale(T, on, lit, seed=5, ramp=SHALE, foot=None):
    """Shale over the mask `on`, in thin beds of uneven thickness (1-4 rows) that wave a little across the wall, each bed its own tone, with a soft lit top row on some; a few dark wet streaks run
    down it, and at its foot (row `foot`) a slope of slumped scree, paler and grainy, spreads out to the water; lit: steps of sun (an array or a number)."""
    w = YY + 2.2 * vn(XX / 7.0, 0 * YY, 1.0, seed) + 0.8 * vn(XX / 2.5, YY / 9.0, 1.0, seed + 6)
    edges = np.cumsum([0.0] + [1.2 + 2.8 * _hash(float(i), 3.0, seed) ** 1.5 for i in range(80)]) - 4.0
    bed = np.searchsorted(edges, w) - 1
    inbed = (w - edges[bed]) / (edges[bed + 1] - edges[bed])
    fb = bed.astype(float)
    tone = 2.1 + 1.4 * (_hash(fb, 0 * w, seed + 3) - 0.5) + 0.3 * (vn(XX / 9.0, fb, 1.0, seed + 4) - 0.5)
    tone = tone + np.where((inbed < 0.3) & (_hash(fb, 1 + 0 * w, seed + 2) > 0.45), 0.9, 0.0)
    wet = (np.abs(XX - np.round(XX / 9.0) * 9.0 - 3.0 * (_hash(np.round(XX / 9.0), 0 * w, seed + 7) - 0.5)) < 0.5) & (vn(XX, YY / 6.0, 1.0, seed + 8) > 0.45)
    tone = np.clip(tone + lit - 1.4 * wet, 0.4, 9.0)
    if foot is not None:
        rise = foot - YY + 4.0 * vn(XX / 4.0, 0 * YY, 1.0, seed + 9)
        scree = rise < 5
        tone = np.where(scree, 3.2 + lit * 0.6 + 1.2 * (_hash(XX, YY, seed + 10) - 0.5) - 0.2 * np.clip(rise, 0, 5), tone)
    T.put(on, ramp, whole(tone, 2))


# a ragged tuft of shrub on a ledge, uneven and lopsided (g shade, G lit, o a russet leaf)
TUFT = ['G...G.',
        '.gG.Go',
        'gGgog.']


def ledge(T, x0, x1, y, shrubs, seed=31):
    """A ledge jutting from the shaded wall: a lit top row, a dark shadow under it, and ragged uneven tufts of autumn shrub on it, each (x, width, ramp)."""
    for x in range(x0, x1 + 1):
        T.dot(x, y, 'on_kakabeka_sunrock', 4.4)
        T.dot(x, y + 1, SHALE, 0.6)
    for x, wd, ramp in shrubs:
        T.sprite([r[:wd] for r in TUFT], x, y - 1, {'g': (ramp, 3.6), 'G': (ramp, 6.0), 'o': ('on_ember', 4.0)})


def wall(left, edge, top, bottom, seed=77):
    """A gorge wall's mask: the columns left (or right) of `edge` ((row, x) points, the face's edge) from row `top` ((x, row) points) down to `bottom`; every few rows a bed sticks out or in by a
    column, so the edge steps and breaks."""
    e = curve(edge, YY) + np.round(1.4 * (vn(0 * YY, YY / 2.5, 1.0, seed) - 0.5))
    t = curve(top, XX)
    side = (XX <= np.round(e)) if left else (XX >= np.round(e))
    return side & (YY >= np.round(t)) & (YY <= bottom)


def lip_at(P, x):
    return float(curve(P['lip'], np.array([float(x)]))[0])


def chute_at(c, y):
    """A sheet's columns on row y, or None above its lip: (x0, x1, lip, ledge, spread); a negative spread draws it in toward the foot."""
    x0, x1, lip, ledge, spread = c
    if y < lip:
        return None
    d = y - lip
    a, b = x0 - spread * d, x1 + spread * d
    return int(round(a)), int(round(b))


def falls(T, P, p, seed=7):
    """The falls at pose p: one wide sheet across most of the gorge's head off a gently curving lip, its sides going straight down or drawing in toward the foot, never bulging. The front is
    broken into many thin upright streaks of unlike length and tone: amber, the colour of tea, in the top third, then tan, and cream where it breaks on a ledge at mid height. Toward each side the
    sheet thins into separate threads with dark rock between them, each thread ending at its own depth, so the fall has no outline. One small outcrop of rock sits in the lip. The water runs
    down two rows a pose in long soft streaks 16 rows apart, 64 rows a loop."""
    foot = P['foot']
    col = _hash(XX, 0 * XX, seed + 14)                                # each column's own streak tone
    reach = 5.0 + 9.0 * vn(XX / 1.3, 0 * XX, 1.0, seed)                # how far each column's amber hangs
    phase = _hash(XX, 0 * XX, seed + 1) * 0.5 + 0.3 * vn(XX / 3.0, 0 * XX, 1.0, seed + 2)
    for c in P['chutes']:
        x0, x1, lip0, ledge, spread = c
        for y in range(lip0, foot + 1):
            a, b = chute_at(c, y)
            for x in range(a, b + 1):
                lip = int(np.round(lip_at(P, x)))
                d = y - lip
                if d < 0:
                    continue
                side = min(x - a, b - x)
                if side < 5:
                    # the thin sides: threads on every other column or so, each ending at its own depth
                    if col[0, x] < 0.45 or d > (foot - lip) * (0.45 + 0.55 * col[0, x]) - 4 * (5 - side) * 0.3:
                        continue
                flow = 0.9 * np.sin(2 * np.pi * ((y - 2 * p) / 16.0 + phase[y, x])) * min(1.0, d / 3.0)
                streak = 1.4 * (col[0, x] - 0.5)
                if d == 0:
                    s = 5.4 + 0.8 * (reach[0, x] < 8)
                elif d < reach[0, x]:
                    s = 3.0 + 0.3 * d + 0.5 * flow + streak
                else:
                    s = 5.4 + 0.04 * (d - reach[0, x]) * 4 + 0.8 * flow + streak
                    s = min(s, 7.6)
                    ly = ledge + int(np.round(1.6 * (vn(x / 3.0, 0.0, 1.0, seed + 6) - 0.5)))
                    if ledge and 0 <= y - ly < 3:
                        s = max(s, 8.4 - 1.0 * (y - ly) + 0.8 * streak - 1.2 * (_hash(float(x), float(ly), seed + 7) < 0.25))
                T.dot(x, y, WATER, s - 0.8 * (side < 5))
    for x0, x1, top, bottom in P['spurs']:
        # a small outcrop of shale in the lip, the water parting round it
        for y in range(top, bottom + 1):
            for x in range(x0 + (y > top), x1 + 1 - (y > top)):
                T.dot(x, y, 'on_kakabeka_sunrock', 3.8 if x == x0 + (y > top) else 2.0)


def upper_river(T, P, seed=19):
    """The river above the falls, between the woods and the lip: dark amber water running to the edge, with the sky's sheen in long level streaks."""
    top = curve(P['upper'], XX)
    a, b = P['span']
    lip = curve(P['lip'], XX)
    on = (YY >= np.round(top)) & (YY < np.round(lip)) & (XX >= a) & (XX <= b)
    sheen = vn(XX / 8.0, YY / 0.7, 1.0, seed) > 0.58
    T.put(on, 'on_lake', whole(3.4 + 0.25 * (YY - top) + 2.2 * sheen, 4))
    T.put(on & (YY >= np.round(lip) - 1), WATER, 4.6)
    return on


def head(P):
    """The head of the gorge, the cliff under the lip that the water falls over: a mask from the lip down to the pool between the walls."""
    a, b = P['span']
    lip = curve(P['lip'], XX)
    return (YY >= np.round(lip)) & (YY <= P['foot']) & (XX >= a - 3) & (XX <= b + 3)


def pool(T, P, seed=23, only=None):
    """The plunge pool under the falls: an uneven patch of foam, cream and pale tan with white on only a few pixels, under the middle of the sheet, its top edge running up into the falling streaks
    at unlike heights so the foot has no level line, trailing out to the left in a few broken curls (P['curls']: (x, row, length) each); the river runs out of it toward us, dark root beer, a
    little of the sky's grey on it, deeper toward us, with a few long thin broken lines of foam (P['foam_lines']: (row, x0, x1, unused)). only: a mask the foam is limited to."""
    foot = P['foot']
    rag = foot - np.round(3.5 * vn(XX / 1.5, 0 * YY, 1.0, seed + 8))
    on = (YY >= rag) & (YY > foot - 4) & (YY > foot if only is None else only)
    T.put(on & (YY > foot), 'on_kakabeka_river', whole(3.0 - 0.07 * (YY - foot) + 1.6 * np.clip(vn(XX / 9.0, YY / 1.6, 1.0, seed + 2) - 0.45, 0, 1), 2))
    a, b = chute_at(P['chutes'][0], foot)
    cx, hw = (a + b) / 2.0, (b - a) / 2.0 * 0.62
    f = np.exp(-np.abs((XX - cx) / hw) ** 2.2 - ((YY - foot) / (0.5 * P['foam'])) ** 2)
    n = vn(XX / 2.2, YY / 1.3, 1.0, seed) + 0.6 * (vn(XX / 5.0, YY / 3.0, 1.0, seed + 6) - 0.5)
    froth = on & (f * (0.7 + 0.7 * n) > 0.45)
    T.put(froth, WATER, whole(np.clip(6.8 + 2.6 * f * (0.6 + 0.5 * n), 6.6, 9.0), 2))
    T.put(froth & (f * n > 0.62) & (_hash(XX, YY, seed + 9) > 0.5), 'on_mist', 9.4)
    for y, x0, x1, _ in P['foam_lines']:
        for x in range(x0, x1 + 1):
            if _hash(float(x), float(y), seed + 4) > 0.2 and vn(x / 4.0, float(y), 1.0, seed + 5) > 0.3 and not froth[y, x] and on[y, x]:
                T.dot(x, y, 'on_kakabeka_river', 7.0 - 0.1 * (y - foot))
    for x, y, length in P['curls'] if only is None else ():
        for i in range(length):
            if (i + x) % 5 == 4:
                continue
            T.dot(x - i, y + 0.12 * i * i / length + (i > length // 2), WATER, 7.4 - 2.0 * i / length)
    return on


# ---- the boardwalk and the people on it

def boardwalk(T, P):
    """The viewing platform at the near rim, bottom right: a level rail of pale wood on posts that stop under it (never above), a dark front board and a floor of level planks."""
    x0, rail, edge = P['deck']
    for x in range(x0, N):
        T.dot(x, rail, 'on_wood', 7.0)
        T.dot(x, rail + 1, 'on_wood', 3.4)
    for x in range(x0, N, 7):
        for y in range(rail + 2, edge):
            T.dot(x, y, 'on_wood', 3.0)
            T.dot(x + 1, y, 'on_wood', 4.6)
    for y in range(edge, N):
        a = x0 - int(1.6 * (y - edge))
        for x in range(max(0, a), N):
            T.dot(x, y, 'on_wood', 2.0 if y == edge else 5.0 + 0.8 * ((y - edge) % 2) - 0.6 * (x == a))


# two people at the rail, seen from behind, looking at the falls: a round head of hair with an ear each side, a neck, shoulders wider than the head, sleeves two rows thick.
# h H hair (shade, lit), e ear, n neck, r R red jacket, t T teal jacket, a sleeve, g G grey trousers, b boots
ADULT = ['..Hhh..',
         '.Hhhhh.',
         '.Hhhhh.',
         '.ehhhe.',
         '..hnh..',
         '.rRRRr.',
         'rrRRRrr',
         'arRRRra',
         'arrRrra',
         'n.rrr.n',
         '..g.G..',
         '..g.G..',
         '..b.b..']
CHILD = {'down': ['...HHH.',
                  '..HHHhH',
                  '..eHHhe',
                  '...HhH.',
                  '..tTTTt',
                  '..tTTTt',
                  '..tTTtt',
                  '..ng.Gn',
                  '...b.b.'],
         'point': ['...HHH.',
                   'n.HHHhH',
                   'n.eHHhe',
                   '.a.HhH.',
                   '..tTTTt',
                   '...TTTt',
                   '...TTtt',
                   '...g.Gn',
                   '...b.b.']}       # the raised arm is as long as the hanging one, 3 px from shoulder to hand
PEOPLE_INK = dict(h=('on_fur', 3.0), H=('on_fur', 4.8), e=('on_skin', 4.0), n=('on_skin', 4.8), r=('on_red', 3.2), R=('on_red', 4.6), a=('on_red', 2.6),
                  g=('on_steel', 2.6), G=('on_steel', 3.6), b=('on_steel', 0.8), t=('on_teal', 3.0), T=('on_teal', 4.4))
CHILD_INK = dict(PEOPLE_INK, H=('on_gold', 6.0), h=('on_gold', 4.4), e=('on_skin', 7.0), n=('on_skin', 8.0), a=('on_teal', 3.0))


def people(T, P, pose):
    ax, cx, feet = P['people']
    T.sprite(ADULT, ax, feet, PEOPLE_INK)
    T.sprite(CHILD[pose], cx, feet, CHILD_INK)


# ---- the rainbow in the spray, and the spray itself

BOW = ['#FF5A4A', '#FFA23E', '#FFE45E', '#6CD070', '#5A8CFF', '#9466E0']      # outside to inside


def rainbow(im, P, strength, keep):
    """The rainbow in the spray over the pool: six bands a pixel each, red outside, over the mist below the falls only (never up across the curtain's edges), fading at its ends into the river;
    stronger over dark water than over pale foam (0.6 to 0.3)."""
    cx, cy, r = P['bow']
    d = np.hypot(XX - cx, (YY - cy) * 1.05)
    band = np.floor(r - d).astype(int)
    lo, hi = P['foot'] - 5, P['foot'] + P['foam'] + 2
    fade = np.clip((hi - YY) / 4.0, 0, 1) * np.clip((YY - lo + 1) / 2.0, 0, 1)
    out = im.copy()
    for i, c in enumerate(BOW):
        on = (band == i) & ~keep & (YY >= lo) & (YY <= hi)
        a = strength * (0.62 - 0.32 * (im[on] @ np.array([0.299, 0.587, 0.114])) / 255.0) * fade[on]
        out[on] = im[on] + (np.array(rgb(c), float) - im[on]) * a[:, None]
    return out


def spray(P, p, gust):
    """The spray's thickness at pose p: thickest just over the pool, rising up the falls' lower third and spreading over the foam, in soft banks drifting right a column a pose (32 a loop); `gust`
    (0..1) lifts it higher and thicker for a while."""
    foot = P['foot']
    x = (XX - p) % 32.0
    bank = 0.65 + 0.35 * np.sin(2 * np.pi * x / 32.0) * 0.7 + 0.3 * np.sin(4 * np.pi * x / 32.0 + 1.3) * 0.5
    bank = bank * (0.55 + 0.45 * np.sin(2 * np.pi * (XX - p) / 16.0 + 2.0 * np.sin(YY / 2.7 + XX / 9.0)))       # soft patches, two a lap
    reach = 12.0 + 5.0 * gust
    up = np.clip(1 - (foot - YY) / reach, 0, 1) ** 1.4
    down = np.clip(1 - (YY - foot) / (P['foam'] + 3.0), 0, 1)
    t = np.where(YY <= foot, up, down) * bank * (0.7 + 0.3 * gust)
    lo, hi = P['span'][0] - 4, P['span'][1] + 4
    return t * np.clip(1 - np.maximum(lo - XX, XX - hi) / 4.0, 0, 1)


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)],
        woods=[(0, 4), (5, 8), (10, 12), (18, 13), (26, 14.5), (34, 14), (42, 15), (48, 13), (54, 10), (64, 8)], woods_foot=28,
        upper=[(6, 20), (12, 18.5), (22, 18.5), (30, 19), (38, 20), (46, 22), (51, 23)],
        span=(6, 51), lip=[(6, 22.5), (12, 21.2), (20, 20.4), (28, 20.6), (36, 21.6), (42, 22.8), (48, 24.2), (51, 25)], lip_top=20,
        chutes=[(8, 48, 20, 32, -0.06)], spurs=[(31, 33, 21, 22)], ledges=[(49, 56, 30, [(50, 6, 'on_gold')]), (52, 59, 39, [])], foot=44, foam=6, curls=[(17, 47, 12), (12, 49, 9), (20, 50, 8)], foam_lines=[(51, 6, 20, 0.12), (53, 18, 34, -0.1), (55, 3, 15, 0.15), (58, 12, 30, 0.1), (61, 2, 14, 0.12), (49, 28, 38, 0.1)],
        left=dict(edge=[(18, 6), (30, 5), (44, 4), (64, 1)], top=[(0, 16), (6, 19), (8, 22)]),
        right=dict(edge=[(18, 52), (30, 52), (44, 53), (64, 55)], top=[(50, 22), (56, 19), (64, 18)]),
        aspens=[(57, 21, 6, [(-2, 8, 3.6), (2, 5, 3.4), (4, 11, 3.2), (-1, 14, 3.0), (5, 17, 2.8)]),
                (3, 18, 10, [(-1, 11, 3.2), (2, 14, 2.8), (-2, 17, 2.6), (1, 20, 2.4)])],
        deck=(36, 52, 57), people=(45, 52, 61), bow=(24, 57, 13)),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        woods=[(0, 10), (6, 16), (10, 25), (14, 27), (24, 27.5), (34, 27), (44, 27.5), (51, 26.5), (55, 20), (64, 14)], woods_foot=36,
        upper=[(6, 30), (12, 29), (22, 29), (30, 29.2), (38, 30), (46, 31.4), (51, 32.4)],
        span=(6, 51), lip=[(6, 32.5), (12, 31.2), (20, 30.4), (28, 30.6), (36, 31.6), (42, 32.6), (48, 33.6), (51, 34.2)], lip_top=30,
        chutes=[(8, 48, 30, 40, -0.06)], spurs=[(31, 33, 31, 32)], ledges=[(50, 57, 40, [(51, 6, 'on_gold')])], foot=50, foam=5, curls=[(16, 52, 10), (13, 54, 7)], foam_lines=[(56, 6, 20, 0.12), (58, 18, 34, -0.1), (61, 3, 16, 0.12), (55, 28, 38, 0.1)],
        left=dict(edge=[(28, 6), (38, 5), (50, 4), (64, 1)], top=[(0, 24), (6, 28), (8, 31)]),
        right=dict(edge=[(28, 52), (38, 52), (50, 53), (64, 55)], top=[(50, 31), (56, 27), (64, 26)]),
        aspens=[(58, 29, 12, [(-2, 16, 3.4), (2, 13, 3.0), (3, 19, 3.0), (-1, 22, 2.8), (4, 25, 2.6)]),
                (3, 26, 16, [(-1, 18, 3.0), (2, 21, 2.6), (-2, 24, 2.4), (1, 27, 2.4)])],
        deck=(38, 57, 61), people=(46, 52, 63), bow=(20, 61, 11)),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
FOAM = {art: (YY >= P['foot'] - 3) & (YY <= P['foot']) & (XX >= P['chutes'][0][0] - 2) & (XX <= P['chutes'][-1][1] + 2) for art, P in PLAN.items()}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        woods(T, P['woods'], P['woods_foot'])
        upper_river(T, P)
        pool(T, P)
        L, R = P['left'], P['right']
        lw = wall(True, L['edge'], L['top'], N - 1)
        rw = wall(False, R['edge'], R['top'], N - 1)
        shale(T, lw, 2.0 + 0.6 * (YY < P['foot']), ramp='on_kakabeka_sunrock', foot=P['foot'] + 6)
        shale(T, rw, 0.0, seed=8, foot=P['foot'] + 6)
        shale(T, head(P) & ~lw & ~rw, 0.8, seed=9)
        for x0, x1, y, shrubs in P['ledges']:
            ledge(T, x0, x1, y, shrubs)
        for x, foot, top, clumps in P['aspens']:
            aspen(T, x, foot, top, clumps, seed=x)
        boardwalk(T, P)
        uncross(T)
        T.near = np.zeros((N, N), bool)
        x0, rail, edge = P['deck']
        T.near[rail - 14:, x0 - 2:] = True
        T.near |= (T.name == T.index('on_gold')) & (YY > P['woods_foot'])
        T.near |= (T.name == T.index('on_birch'))
        _STILL[art] = T
    return _STILL[art]


def gust(p):
    """The story's envelope: 0 still air, 1 the spray at its highest, poses 6-22."""
    return float(ease((p - 6) / 5.0) * ease((22 - p) / 5.0))


def scene(art, p):
    P = PLAN[art]
    T = still(art).copy()
    falls(T, P, p)
    pool(T, P, only=FOAM[art])          # the foam's top rows lie over the falls' foot
    people(T, P, 'point' if 23 <= p <= 28 else 'down')
    return T


def frame_at(p, art):
    """A pose: the spray laid as a veil over the falls' foot, the pool and the walls round it, never over the platform, its people or the near aspens; the rainbow in it, faint while the spray
    is up and clear again as it settles."""
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T0 = still(art)
    T = scene(art, p)
    T.lay(im)
    near = T0.near.copy()
    if not art:
        near |= YY < 28
    g = gust(p)
    im = veil(im, np.where(near, 0.0, spray(P, p, g)), step=7.0, most=0.8)
    return rainbow(im, P, 1.0 - 0.8 * g, near)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0C80 2080 2C80 1180 2A80 3480 1280 1480 1F80 1280 1680 3080 1480 3080 3880 1518 2BB1 5AE2 1780 1980 2480 1980 8880 9480 1C80 1E80 2980 2080 2880 4A80 2280 2480 2E80 2880 2A80 3480 28A7 4C09 846C 2A80 1C80 1A80 2E80 3680 5C80 2F80 2F80 3A80 3080 B080 AA80 328B 2198 1EA0 3697 344D 4060 3723 26E4 2AD6 3A74 269A 2181 3ABD 3931 2919 3C70 3B14 472D 3D95 4020 5DDD 3E80 4580 2F3C 3EC0 2D04 34CC 3F4C 3439 3FF2 4180 3480 3680 4272 2BCC 2496 4453 53A4 35C9 4508 3E0C 2D13 4580 4780 5180 465E 4270 4C89 4759 2F5E 3C6F 4865 5158 7F16 4980 4B80 5580 4A80 3B80 3B80 4B29 6B7C 40FE 4EB1 33C8 2393 4F7B 2A9C 252A 4F80 5080 5980 4F8D 3C86 279E 4FC3 3638 55DB 5220 6F54 43F5 5284 4271 4073 5490 5471 5E85 5680 2E80 3080 5685 4998 478B 5731 4D35 51A6 58BE 5424 4B7A 591E 5CCB 7970 5963 870C 4F46 597F 597F 6381 59B6 3C96 27D6 5A80 9080 D880 5BFC 682F 512F 5C80 6506 8F51 5D61 48CB 2C16 5D8E 4B7E 4689 5D8F 4D9E 4A9B 5E70 5D60 689F 5E7A 50E5 5ABD 6027 2FCF 28D8 6080 3480 1880 6087 4387 3E03 6180 9680 DB80 61DE 7F31 587A 6280 5880 5B80 6419 5E80 514C 6519 704C 5633 6680 6380 6D80 67C2 51F8 6EE3 6825 5454 4B6E 6849 9171 5F13 6980 5E80 5F80 6980 9C80 DD80 6CE2 4EFB 49D8 6D83 5D33 4C98 6E42 5989 30F1 6E96 7096 7896 6F80 3E80 1A80 7012 4889 28DF 708F 637C 637E 7122 3479 2CA3 7180 A280 DF80 7399 5E08 503F 7598 86E1 6106 759A 5533 48CC 768B 6474 6CFA 76E6 5F4C 34E6 7878 6C7C 5B7C 7880 5480 2480 7880 A880 E280 796C 7971 8271 7980 6B80 6780 7AC4 5EB3 58B1 7C80 7D80 8680 7D56 5F80 6914 7E55 65F9 569E 7E80 4880 1C80 7F5B 74D6 7384 8080 AE80 E480 815B 8136 8B12 8186 7284 6C84 8322 83CC 754C 8380 9880 7480 83AE 5F46 4981 8507 7340 4F04 85BE 4FFD 4A1F 8680 1A80 2D80 8880 B480 E680 8980 4C80 3680 8980 6280 2280 8A20 5E80 5693 8A55 67A2 559B 8AAA 58B9 2C55 8ADD 6FDD 5980 8B30 7934 7023 8B82 3ADB 31EC 8BB4 755D 3A7C 8C80 5280 1E80 8E5B 852C 8668 8E80 1380 3480 9080 B980 E880 90B1 7C9F 7628 9480 8A80 8980 95B8 6A5A 4576 9880 BE80 E980 9A58 5D80 5580 9A80 6180 2880 9A80 6F80 2080 9A8D 7080 5472 9AC8 5211 4A22 9B24 8719 5291 9B80 9080 8D80 9C38 7E94 6A23 9C77 8BA2 70D5 9D57 6FA8 479A 9D80 9F80 A780 9FDF C4BB EA97 A051 1768 32DD A0C6 419A 3627 A0FF 66D5 30D5 A140 89C0 41C0 A19A 7288 6D04 A30F 95E6 9142 A3A5 9BFB 9D31 A480 5E80 3E80 A982 7061 3372 A9C0 43AB 3895 AA31 91BB 43F6 AA80 9A80 6C80 AA81 7C02 5057 AAD8 939A 56BE AB80 7C80 1E80 AE80 4580 2280 B0E7 7927 449D B10B 5497 4A97 B1AD 8888 6777 B1ED 9BB6 54ED B5C5 8896 5994 B680 2680 2C80 B680 A167 6CF9 B880 7F80 3E80 B980 9780 7880 B9D5 68D5 612A C080 4E80 2080 C080 7A80 5280 C180 9480 6180 C180 AB80 9280 C280 A080 7E80 C5F4 B83A 7680 C680 8E80 4880 C880 9680 2080 C91F B811 A348 C9D5 C115 8A2A CA89 A996 8489 CBC5 2622 300B CC5D 973B 4A80 CD6D 5D6D 206D CD83 A085 697F CF08 C108 B0D5 D080 A080 607F D280 3280 2A80 D380 B280 8B80 D480 A380 2380 D57F AF86 7C7D D96E BD76 9970 D9C2 AD8B 5F80 DA7F B285 777F DD7E BD87 8F84 DE80 CC80 B680 DF4B C82B A798 E080 B080 2680 E280 D380 BF80 E481 C47C 8E82 E580 D380 B580 E583 CB6D A270 E680 7680 1E80 E7C0 9260 66A0 E851 D984 C873 E880 4880 3280 E8D5 CB2A ADAF EAB9 E155 D2B3 EB17 AE09 83E8 EB80 E580 D980 EB8E DE71 C38D EC80 BC80 2A80 ECBC 9D12 7598 ECF7 A44E 80A0 EDAC DA63 B581 EE84 D65A A6DF EE89 E372 CE84 EFD3 D437 BBE4 F02A CE5C A07A F04A E891 DA0F F080 5980 3B80 F09B E172 C395 F180 C580 3E80 F1EB C725 B080 F280 8480 1E80 F281 DF7C B884 F28B C9DF 97C4 F335 B3A8 9ACA F380 E880 D280 F3B1 C800 8D34 F3FA B02C 91B8 F46E ABB3 86B3 F474 C48B 82A1 F4ED F5ED F892 F54C BB0F A836 F680 CE80 5280 F680 E880 CB80 F6A3 B797 A1FA F880 9D80 3680 FA80 C480 9E80 FA80 D780 6680 FC80 AA80 4280 FC80 FC80 FC80 FF80 E080 7A80'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def unplus(im, lum=12, rounds=6):
    """The spray and the rainbow are laid after uncross() has run, and the water's streaks move: break once more, on each pose, any small plus of five pixels that stands out from its four
    corners (its left arm takes the colour of the corner above it)."""
    for _ in range(rounds):
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        # and by colour: four arms that match the middle while all four corners differ from it, as a pale stem in a gold crown does at one luma
        m = im[1:-1, 1:-1]
        far = lambda q: np.sqrt(((q - m) ** 2).sum(-1))
        arms = np.all([far(q) < 45 for q in (im[:-2, 1:-1], im[2:, 1:-1], im[1:-1, :-2], im[1:-1, 2:])], 0)
        corners = np.all([far(q) > 60 for q in (im[:-2, :-2], im[:-2, 2:], im[2:, :-2], im[2:, 2:])], 0)
        hits = list(zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum) | (arms & corners))))
        if not hits:
            break
        for y, x in hits:
            im[y + 1, x] = im[y, x]
    return im


def film(art):
    if art not in _CACHE:
        poses = {p: hold(unplus(np.clip(frame_at(p, art), 0, 255).round())) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'kakabeka morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
