"""niagara-grape-harvest: pickers fill lugs between rows of purple grapes on the Niagara Bench at golden hour, Lake Ontario blue behind, a red tractor with its bin, starlings plotting; Ontario, on a 64x64 LED panel.

The picture. A late afternoon in early October in a vineyard on the Niagara Bench, the slope between the escarpment and Lake Ontario. We stand on the grass headland where the rows begin and look
along them at a slant: the near rows' end posts step away to the left, each row a hedge of vine leaves on a trellis with a band of dark purple bunches hanging under the canopy, and the alleys
between them run off toward the right, where the rows close up into a level green field. Behind the vines lies the lake, a deep blue band with a hazy shore, and over it a violet sky going gold
low down. The sun is low on the left: the rows' sunward faces glow yellow-green and the alleys are in shadow. Three pickers work at the near rows' ends. Two stand back to back in the first alley: one in a teal knit cap and a rust jacket faces left into the row on the alley's left, the
low sun on the face, and one in a lilac hoodie faces right into the row on its right; a yellow lug of grapes sits on the grass between them. The third, in a pale knit cap and a blue
jacket, stands on the headland at the next alley's mouth holding a full lug at the waist, and one more full lug waits on the grass in front. Beyond, on the headland in front of the
row ends, a small red tractor waits side-on with a trailer and a grey bin of grapes behind it. Three starlings sit on top of the nearest row.

The story, once a loop (48 frames at 200 ms on the shared three-frame beat, 32 poses). The starlings sit plotting over the grapes, one sidling along. At pose 10 they lift off one after another and
swing out over the vines in a wide loop, flapping, and come back to the same perches; while they are away the pickers stop and look up at them. Otherwise the picker in the teal cap reaches, cuts and
drops bunches toward the lug, the picker in the hoodie cuts on its own beat, and the one with the lug waits. The tractor is parked; nothing else moves.

The face. The sky holds the clock, lighter than the art's so the dark text pair reads (lilac to peach); the lake lies on rows 29 to 31 and the vines below. The starlings' loop on the face stays
low, over the vines, below row 29.

Scale (a person is 1.7 m). The eye is 3.4 m up (we stand on the bench's slope looking down a little); a ground point Z m away lies on row HZ + f (EYE / Z + SLOPE), f = 56 px. The rows run 2.6 m
apart at a slant (TILT): the near rows' ends are 5 to 9 m off. The picker in the teal cap is 7.2 m off, 7.8 px a metre: 13 px; the one in the hoodie
7.6 m, 7.4 px a metre: 12 px; the one with the lug 6.5 m, 8.6 px a metre: 15 px. The row ends' posts beside them (2.0 m) are 15 to 17 px, nearer than the pickers. The tractor is 9.2 m
off on the headland, 6 px a metre: 2.3 m to the roof bar is 14 rows, and it stands in front of the row ends, so the end posts behind it show only between the tractor and its trailer.
The trellis is 2.0 m tall with the fruit at 0.85 to 1.2 m; posts are every 6 m and trunks every
1.2 m, set out along each row so they recede with it. The starlings are 0.21 m long (drawn 3 px, a little large, perched) and come nearer in flight, where the 0.37 m wings are 5 px.

Helpers in the picture: `trace` (a supersampled raycast of the rows, their tops, their ends and the ground), `material` (leaves, fruit, soil tracks, grass, sky and lake), `land`, `rim` (the near
row's lit top edge), `vines` (posts, trunks and bunches), `place` and `at_row` (a figure's feet on the ground between two rows), `birds`, `glints` (light through the canopy behind a dark head), `figures`. The ramps on_nia_* are this design's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'niagara-grape-harvest'
FRAMES, SPEED = 48, 200
META = {"title": "Grape Harvest", "category": "nature",
        "description": "Pickers fill crates between rows of purple grapes on the Niagara Bench at golden hour, Lake Ontario blue behind, a tractor waiting with its bin and starlings plotting. "
                       "#ontario #harvest #pixelart"}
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



# ---- Niagara's own ramps (0 shadow to 10 light)
pk.register_ramps({
    # golden hour over the lake: blue (0-2), lilac (3-4), peach (5-6), gold (7-8), cream (9-10)
    'on_nia_sky': pk.make_ramp(['#4A4C8E', '#7A78B0', '#B896B4', '#E8AE92', '#FAC882', '#FFEAC0']),
    # vine leaves in October: blue shade (0-2), olive (3-4), green gold (5-6), gold in the low sun (7-8), pale (9-10)
    'on_nia_leaf': pk.make_ramp(['#121A30', '#22382E', '#3E5A28', '#768A2C', '#BCB040', '#F2E494']),
    # purple grapes with their blue bloom: ink (0-2), purple (3-5), violet bloom (6-8), pale (9-10)
    'on_nia_grape': pk.make_ramp(['#120A26', '#2E1444', '#56246A', '#7A4892', '#A88EC4', '#E2DAF0']),
    # the alley's grass: blue shade (0-2), green (3-4), dry gold in the sun (6-8)
    'on_nia_grass': pk.make_ramp(['#141A2E', '#2A3A34', '#4E6036', '#868A40', '#C4AE5C', '#F0DCA2']),
    # soil under the vines and in the wheel tracks: (0-2) shade, (3-5) brown, (6-10) lit
    'on_nia_soil': pk.make_ramp(['#120E1E', '#2C202C', '#563A34', '#865C44', '#BA8C62', '#E8C89C']),
})
FINE = FINE + ('on_nia_sky',)

# ---- the camera and the vineyard. x right, Z ahead (north, toward the lake), h up from the ground under a point. The ground falls toward the lake by SLOPE a metre,
# so the rows run down to a vanishing point F x SLOPE rows under the true horizon, and the lake shows between them.
F, EYE, SLOPE = 56.0, 3.4, 0.06
TILT = -0.8                       # each row runs X = c + TILT Z: toward a vanishing point off the left edge
NRM = float(np.hypot(1.0, TILT))   # c is the row's offset across X; its true distance from the camera's line is c / NRM
WIDE, TOP, FRUIT = 0.5, 2.0, 0.85  # canopy width, its top and the bottom of the leaves (m)
SPACE = 2.6                        # from row to row (m)
ROWS = tuple(NRM * (1.4 + SPACE * k) for k in range(-1, 40))
S0 = 5.5                           # the rows begin this far along their length from the camera's crossing, at the headland we stand on
Z_END = 150.0                      # where the block ends above the lake's plain
_L = np.array([-0.92, 0.20, -0.30])
SUN = _L / np.linalg.norm(_L)       # toward the low sun, west and a little south, behind us on the left
HZ = {True: 20, False: 29}
# the face's sky (row, step on on_nia_sky) behind the dark text pair, and the lowest step safe behind it
FACE_SKY = ((0, 4.2), (6, 4.8), (20, 6.4), (29, 7.6))
SKY_DARK_FROM = 4
FACE, UNDER, TOPS, GROUND, FAR, END = 1, 2, 3, 4, 5, 6


def to_screen(art, X, Z, h):
    """A point on the vineyard to panel coordinates (pixel middles at .5)."""
    return 32 + F * X / Z, HZ[art] + F * SLOPE + F * (EYE - h) / Z


def along(X, Z):
    """How far along the rows a point lies (m), from the camera's crossing."""
    return (TILT * X + Z) / NRM


def shadow(X, Z, h):
    """True where a point (arrays) lies in the shadow of any row's canopy toward the sun."""
    out = np.zeros(np.shape(X), bool)
    lx, ly, lz = SUN
    for c in ROWS:
        for cf in (c - WIDE * NRM / 2, c + WIDE * NRM / 2):
            t = (cf - X + TILT * Z) / (lx - TILT * lz)
            h2 = h + (ly + SLOPE * lz) * t
            z2 = Z + lz * t
            out |= (t > 0.02) & (h2 >= 0) & (h2 <= TOP) & (z2 > 0.3) & (along(X + lx * t, z2) >= S0)
    return out


def trace(art, ss=3):
    """Cast a ray through each of ss x ss points of every pixel: what it meets first (kind), which row, how far (Z), along the row and how high."""
    n = N * ss
    sy, sx = (np.mgrid[0:n, 0:n] + 0.5) / ss
    u = (sx - 32) / F
    g = (HZ[art] - sy) / F + SLOPE
    big = 1e9
    best = np.where(g < 0, -EYE / np.minimum(g, -1e-9), big)
    kind = np.where(best < Z_END, GROUND, 0)
    best = np.where(kind == GROUND, best, big)
    row = np.full((n, n), -1)
    hh = np.zeros((n, n))
    for i, c in enumerate(ROWS):
        side = c - WIDE * NRM / 2 if c > 0 else c + WIDE * NRM / 2
        den = u - TILT
        with np.errstate(divide='ignore', invalid='ignore'):
            zf = np.where(den * side > 0, side / den, big)
        hf = EYE + g * zf
        ragged = TOP + 0.22 * vn(zf, 0 * zf + i, 0.45, 70 + i)
        face = (zf < best) & (zf > 0.4) & (zf < Z_END) & (hf >= FRUIT) & (hf <= ragged) & (along(u * zf, zf) >= S0)
        best = np.where(face, zf, best)
        kind = np.where(face, FACE, kind)
        row = np.where(face, i, row)
        hh = np.where(face, hf, hh)
        zt = np.where(g < 0, (TOP - EYE) / np.minimum(g, -1e-9), big)
        top = (zt < best) & (zt > 0.4) & (zt < Z_END) & (np.abs(u * zt - c - TILT * zt) <= WIDE * NRM / 2) & (along(u * zt, zt) >= S0)
        best = np.where(top, zt, best)
        kind = np.where(top, TOPS, kind)
        row = np.where(top, i, row)
        hh = np.where(top, TOP, hh)
        # the row's cut end at the headland
        with np.errstate(divide='ignore', invalid='ignore'):
            ze = np.where(TILT * u + 1 > 0, S0 * NRM / (TILT * u + 1), big)
        he = EYE + g * ze
        cap = (ze < best) & (ze > 0.4) & (np.abs(u * ze - TILT * ze - c) <= WIDE * NRM / 2) & (he >= FRUIT) & (he <= TOP + 0.1)
        best = np.where(cap, ze, best)
        kind = np.where(cap, END, kind)
        row = np.where(cap, i, row)
        hh = np.where(cap, he, hh)
    hh = np.where(kind == GROUND, 0.0, hh)
    return dict(kind=kind, row=row, Z=best, X=u * best, h=hh, sy=sy, sx=sx)


def leafy(Z, h, cf, row, size=0.15):
    """Leaf clumps on a row face: noise in (cf / size) ln Z along the face and h / size up it, so each clump is about `size` across on the panel at any depth."""
    return vn(cf / size * np.log(np.maximum(Z, 0.5)), h / size + 7.3 * row, 1.4, 5)


def material(art, r):
    """Ramp and step for each traced point."""
    kind, row, Z, X, h = r['kind'], r['row'], r['Z'], r['X'], r['h']
    n = kind.shape[0]
    name = np.full((n, n), '', object)
    step = np.zeros((n, n))
    Zc = np.clip(Z, 0.5, Z_END)
    far = np.clip(Zc / 110.0, 0, 1)
    lit = ~shadow(X, Zc, h)
    cs = np.array(ROWS)[np.clip(row, 0, None)]
    facing = np.where(cs > 0, 1.0, 0.0)        # right rows show their sunny west face, left rows their shaded east face
    # leaves are solid things: their size on the panel is 0.15 m at their own distance, so along a slanting face the texture runs in log(Z) (see `leafy`)
    cf = np.abs(np.where(cs > 0, cs - WIDE * NRM / 2, cs + WIDE * NRM / 2))
    clump = leafy(Zc, h, cf, row)
    # canopy faces: lit in the low sun above the shadow of the row before, blue-olive below it; the fruit zone darker inside
    sun = lit & (facing > 0)
    # each clump of leaves in three tones, lit along its upper edge; the fruit zone under the leaves in their shade; far off the contrast falls and the haze lifts it
    up = leafy(Zc, h + 0.07, cf, row)
    lv = np.select([clump > 0.6, clump > 0.42], [2.0, 1.0], 0.0)
    edge = ((clump - up) > 0.04) & (Zc < 16)
    calm_ = np.clip((Zc - 9.0) / 16.0, 0, 1)
    lv = lv + (1.0 - lv) * calm_
    leaf = np.where(sun, 4.2 + 1.7 * lv + 1.0 * edge + 1.6 * (h - 1.6), 1.6 + 0.9 * lv + 0.6 * edge)
    leaf = leaf - np.where(h < 1.3, 1.2, 0.0) + np.where(sun, 0.2, 1.0) * far
    on = kind == FACE
    name[on], step[on] = 'on_nia_leaf', leaf[on]
    on = kind == TOPS
    name[on] = 'on_nia_leaf'
    step[on] = np.where(lit, 6.2 + 1.6 * (clump - 0.5), 2.8 + clump)[on] + (0.6 * far)[on]
    on = kind == UNDER
    name[on], step[on] = 'on_nia_soil', (0.6 + 0.6 * clump + 1.6 * far)[on]
    on = kind == GROUND
    rel = X - TILT * Zc
    d = (rel - np.array(ROWS)[np.argmin(np.abs(rel[..., None] - np.array(ROWS)), axis=-1)]) / NRM
    q = np.abs(np.abs(d) - SPACE / 2)              # from the alley's middle
    sa = along(X, Zc)
    head = sa < S0
    soil = np.where(head, (np.abs(sa - 1.9) < 0.28) | (np.abs(sa - 3.7) < 0.28), (np.abs(d) < 0.45) | (np.abs(q - 0.5) < 0.13))
    gn = vn(Zc * 1.5, rel * 4.0, 0.5, 9)
    gstep = np.where(lit, 5.2 + 1.6 * (gn - 0.5), 2.6 + 1.2 * (gn - 0.5)) + 1.6 * far
    name[on & soil], step[on & soil] = 'on_nia_soil', (gstep - 0.4)[on & soil]
    name[on & ~soil], step[on & ~soil] = 'on_nia_grass', gstep[on & ~soil]
    on = kind == END
    name[on], step[on] = 'on_nia_leaf', (2.8 + 1.6 * (clump > 0.5) + 1.0 * (h > 1.6))[on]
    # the far land and the lake beyond the block, and the sky
    y = r['sy']
    hz = HZ[art]
    rest = kind == 0
    sky_s = np.interp(y, [0, 8, 15, hz], [0.6, 2.2, 4.4, 6.4]) if art else np.interp(y, [r_ for r_, _ in FACE_SKY], [v_ for _, v_ in FACE_SKY])
    sky_s = sky_s + (1.4 if art else 0.0) * np.exp(-((r['sx'] + 6) / 30.0) ** 2 - ((y - hz) / 12.0) ** 2)
    up = rest & (y < hz)
    name[up], step[up] = 'on_nia_sky', sky_s[up]
    lk = rest & (y >= hz) & (y < hz + 3)
    name[lk], step[lk] = 'on_lake', (6.6 - 0.5 * (y - hz))[lk]
    sh = rest & (y >= hz + 3)
    name[sh], step[sh] = 'on_haze', (4.2 + 0.6 * (vn(r['sx'], 0 * y, 3.0, 3) - 0.5))[sh]
    return name, step


RAMP_ORDER = ('on_nia_sky', 'on_lake', 'on_haze', 'on_nia_leaf', 'on_nia_grape', 'on_nia_soil', 'on_nia_grass')


def land(art, ss=3):
    """The still vineyard as Tones, and per pixel the row it shows (-1 none) and its distance."""
    r = trace(art, ss)
    name, step = material(art, r)
    T = Tones()
    rowpx = np.full((N, N), -1)
    zpx = np.full((N, N), 1e9)
    for y in range(N):
        for x in range(N):
            nm = name[y * ss:(y + 1) * ss, x * ss:(x + 1) * ss].ravel()
            st = step[y * ss:(y + 1) * ss, x * ss:(x + 1) * ss].ravel()
            counts = [int(np.sum(nm == k)) for k in RAMP_ORDER]
            k = RAMP_ORDER[int(np.argmax(counts))]
            T.dot(x, y, k, float(np.mean(st[nm == k])))
            c = r['row'][y * ss + ss // 2, x * ss + ss // 2]
            rowpx[y, x] = c
            zpx[y, x] = r['Z'][y * ss + ss // 2, x * ss + ss // 2]
    kindpx = r['kind'][ss // 2::ss, ss // 2::ss]
    return T, rowpx, zpx, kindpx



# a bunch's width down its length, top to tip: broad shoulders tapering to a rounded point
BUNCH = (0.85, 1.0, 1.0, 0.85, 0.65, 0.45, 0.3)


def near_face(i):
    """The X offset of the face a row shows us (its west face on the right, its east face on the left)."""
    c = ROWS[i]
    return c - WIDE * NRM / 2 if c > 0 else c + WIDE * NRM / 2


def on_row(cf, sa):
    """The (X, Z) of the point `sa` m along a row whose face lies at offset cf."""
    Z = (sa * NRM - TILT * cf) / NRM ** 2
    return cf + TILT * Z, Z


def vines(T, art, rowpx, kindpx, zpx, reach=36.0):
    """What the canopy shows below its leaves: the posts, every 6 m from a stouter end post at the headland, and the vines' trunks 1.2 m apart, in the shade under the leaves; and the purple
    bunches hanging in the fruit zone, solid things whose width does not shrink with the face's slant: 0.16 m across and 0.24 m deep at their own distance."""
    for i, c in enumerate(ROWS):
        xf = near_face(i)
        mine = (rowpx == i) & ((kindpx == FACE) | (kindpx == END))
        if not mine.any():
            continue
        m = 0
        while True:
            sa = S0 + 0.06 + 1.2 * m
            X, Z = on_row(xf, sa)
            if Z > reach:
                break
            post = m % 5 == 0
            x, y0 = to_screen(art, X, Z, 0.0)
            _, y1 = to_screen(art, X, Z, (TOP if m == 0 else FRUIT + 0.1))
            w = max(1, int(round((0.13 if m == 0 else 0.11 if post else 0.07) * F / Z)))
            if post or 0.07 * F / Z >= 0.5:
                for yy in range(int(y1), int(y0) + 1):
                    for dx in range(w):
                        xx = int(x) + dx
                        if 0 <= xx < N and 0 <= yy < N and (zpx[yy, xx] > Z - 0.3 or rowpx[yy, xx] == i):
                            if post:
                                T.dot(xx, yy, 'on_wood', 5.2 if dx == 0 else 3.8)
                            else:
                                T.dot(xx, yy, 'on_fur', 1.4)
            m += 1
        k = 0
        while True:
            sa = S0 + 0.3 + 0.24 * k + 0.12 * (_hash(float(k), float(i), 81) - 0.5)
            X, Z = on_row(xf, sa)
            k += 1
            if Z > reach:
                break
            if _hash(float(k), float(i), 83) > 0.8:
                continue
            ht = 1.28 - 0.1 * _hash(float(k), float(i), 85)
            x, y = to_screen(art, X, Z, ht)
            hp, wp = 0.24 * F / Z, 0.16 * F / Z
            lit = (c > 0) and not bool(shadow(np.array([X]), np.array([Z]), np.array([ht - 0.08]))[0])
            rows_ = max(1, int(round(hp)))
            for j in range(rows_):
                ww = max(1, int(round(wp * BUNCH[min(len(BUNCH) - 1, int(j * len(BUNCH) / rows_))])))
                x0 = int(np.floor(x - ww / 2 + 0.5))
                for dx in range(ww):
                    xx, yy = x0 + dx, int(y) + j
                    if 0 <= xx < N and 0 <= yy < N and (mine[yy, xx] or zpx[yy, xx] > Z + 0.4):
                        berry = 0.9 * ((xx + yy) % 2) if rows_ > 2 else 0.4
                        rim = 1.4 if (dx == 0 and j < rows_ - 1) or (j == 0 and rows_ > 2) else 0.0
                        T.dot(xx, yy, 'on_nia_grape', (3.6 if lit else 2.2) + berry + rim - (0.8 if j == rows_ - 1 and rows_ > 3 else 0.0))


def rim(T, rowpx, kindpx, i=1, lift=1.2):
    """The near row's ragged top edge catching the sun: each of its top pixels a step and a bit lighter, so it stands off the rows beyond."""
    for y in range(1, N):
        for x in range(N):
            if rowpx[y, x] == i and kindpx[y, x] == FACE and rowpx[y - 1, x] != i:
                T.step[y, x] = min(9.0, T.step[y, x] + lift)
            elif rowpx[y, x] > i:
                T.step[y, x] = max(0.0, T.step[y, x] - 0.6)



def at_row(p, sa):
    """The (X, Z) of a point p m across the rows (the camera's line is 0) and sa m along them."""
    return p / NRM + sa * TILT / NRM, -p * TILT / NRM + sa / NRM


# ---- the people (a person is 1.7 m; each figure's size is its own distance, see PLAN). Plain work clothes, gloves; each has a neck, a lit cheek, soft eyes a step under the skin and
# sleeves two rows thick. The low sun is behind us on the left: lit edges on the left, faces and fronts toward the vines in shade.
# h hair, H its lit edge, k knit cap, K its lit edge, s skin, c lit cheek, e eye, n neck, j J jacket (shade, lit), a sleeve, g glove, q Q jeans, z boots, y Y lug (yellow plastic), G grapes
# picker A, 13 px at 7.2 m, deep brown skin, a teal knit cap, a rust jacket; in profile facing left into the row on the alley's left, toward the low sun, so the brow and cheek
# catch the light (f, c over the deep brown s); cutting a bunch at the fruit zone and dropping it in the lug behind
PICK_A = {
    'reach': ['...Kkk..',
              '..Kkkkk.',
              '..ffshh.',
              '.ccesh..',
              '...ssn..',
              'gaaJJjj.',
              '...JJjj.',
              '...Jjjj.',
              '...jjjj.',
              '...Qqq..',
              '...Q.q..',
              '...Q.q..',
              '..zz.zz.'],
    'cut': ['...Kkk..',
            '..Kkkkk.',
            '..ffshh.',
            '.ccesh..',
            '...ssn..',
            '..aJJjj.',
            'gaaJJjj.',
            '...Jjjj.',
            '...jjjj.',
            '...Qqq..',
            '...Q.q..',
            '...Q.q..',
            '..zz.zz.'],
    'drop': ['........',
             '...Kkk..',
             '..Kkkkk.',
             '..ffshh.',
             '.ccesh..',
             '...JJjj.',
             '...JJjja',
             '...Jjjja',
             '...jjjjg',
             '...Qqq..',
             '...Q.q..',
             '...Q..q.',
             '..zz..zz'],
    'look': ['....Kkk.',
             '...Kkkkk',
             '..ffssh.',
             '..cess..',
             '...snn..',
             '...JJjj.',
             '..aJJjj.',
             '..gJjjj.',
             '...jjjj.',
             '...Qqq..',
             '...Q.q..',
             '...Q.q..',
             '..zz.zz.'],
}
INK_A = dict(k=('on_teal', 2.6), K=('on_teal', 4.4), h=('on_fur', 0.6), s=('on_skin', 3.2), f=('on_skin', 4.6), c=('on_skin', 5.0), e=('on_skin', 1.8), n=('on_skin', 2.2),
             j=('on_brick', 3.0), J=('on_brick', 4.6), a=('on_brick', 3.6), g=('on_yellow', 5.0), q=('on_denim', 1.8), Q=('on_denim', 3.0), z=('on_fur', 0.8))
# picker B, 15 px at 6.5 m on the headland, brown skin, black hair, a pale knit cap with a folded cuff, a blue jacket; three quarters toward us, a full lug of grapes held at the
# waist; `look` turns up to the birds
PICK_B = {
    'hold': ['...kK....',
             '..kkkK...',
             '.hbbbbh..',
             '.hesesh..',
             '.hcsss...',
             '..nns....',
             '.jjjjjjj.',
             'Jjjjjjjjj',
             'JaGgGGgGa',
             '.gYYYYYYg',
             '..yyydyy.',
             '..qq.qq..',
             '..Qq.qq..',
             '..Qq.qq..',
             '.zzz.zzz.'],
    'look': ['....kK...',
             '...kkkK..',
             '..hbbbbh.',
             '..hhsese.',
             '...hcss..',
             '...nns...',
             '.jjjjjjj.',
             'Jjjjjjjjj',
             'JaGgGGgGa',
             '.gYYYYYYg',
             '..yyydyy.',
             '..qq.qq..',
             '..Qq.qq..',
             '..Qq.qq..',
             '.zzz.zzz.'],
}
INK_B = dict(k=('on_white', 2.6), K=('on_white', 4.0), b=('on_white', 1.6), h=('on_fur', 0.8), H=('on_fur', 2.8), s=('on_skin', 4.4), c=('on_skin', 5.8), e=('on_skin', 2.4), n=('on_skin', 3.6), j=('on_denim', 3.6), J=('on_denim', 5.2), a=('on_denim', 3.0),
             g=('on_yellow', 5.4), y=('on_yellow', 4.0), Y=('on_yellow', 6.0), G=('on_nia_grape', 4.6), q=('on_steel', 2.0), Q=('on_steel', 3.4), z=('on_fur', 1.0), d=('on_yellow', 1.8))
# picker C, 12 px at 7.6 m in the same alley as A, back to back with it, light skin, brown hair, a lilac hoodie; in profile facing right into the row on the alley's right, cutting
PICK_C = {
    'reach': ['..Hhh..',
              '.Hhses.',
              '.hhsc..',
              '...n...',
              '.RRrraa',
              '.RRrr.g',
              '.RRrr..',
              '.Rrrr..',
              '..Qq...',
              '..Q.q..',
              '..Q.q..',
              '.zz.zz.'],
    'drop': ['.......',
             '..Hhh..',
             '.Hhses.',
             '.hhsc..',
             '.RRrn..',
             '.RRrra.',
             '.RRrra.',
             '.Rrrrg.',
             '..Qq...',
             '..Q.q..',
             '.Q..q..',
             'zz..zz.'],
    'look': ['...Hhh.',
             '..Hhsss',
             '..hhes.',
             '...n...',
             '.RRrra.',
             '.RRrra.',
             '.RRrrg.',
             '.Rrrr..',
             '..Qq...',
             '..Q.q..',
             '..Q.q..',
             '.zz.zz.'],
}
INK_C = dict(h=('on_fur', 2.6), H=('on_fur', 4.4), s=('on_skin', 7.6), c=('on_skin', 8.6), e=('on_skin', 5.4), n=('on_skin', 6.4), g=('on_yellow', 5.0), r=('on_plum', 3.4), R=('on_plum', 5.0), a=('on_plum', 4.0),
             q=('on_denim', 2.0), Q=('on_denim', 3.0), z=('on_fur', 0.8))
# a lug of grapes on the ground, 0.6 m by 0.3 m: purple heaped over yellow plastic with a darker slot
LUG = {'near': ['.GgGgG.',
                'yYYYYYy',
                'yyykyyy',
                'yyyyyyy'],
       'mid': ['GgGgG',
               'YYYYY',
               'yykyy']}
INK_LUG = dict(G=('on_nia_grape', 4.6), g=('on_nia_grape', 3.0), y=('on_yellow', 3.6), Y=('on_yellow', 5.4), k=('on_yellow', 1.6))
# the tractor at 9.2 m (6 px a metre) on the headland beyond the lug-holder, in front of the row ends, waiting for the lugs: a small plain red vineyard tractor seen from the side,
# nose to the left, 2.3 m to its roof bar: a roof bar on two posts over the seat, the hood with its dark grille end, lamp and short exhaust, a small front wheel, the fender over the big
# rear wheel; behind it on a hitch a trailer with a grey bin heaped with grapes, running off the panel's edge.
# t T roof bar, p post, d seat, e hitch and exhaust, r R body (shade, lit), w W tyre (dark, its lit tread), o hub, k grille, l lamp, b B bin (shade, lit), G g grapes
TRACTOR = ['......tTTTTt........',
           '......p....p........',
           '......p....p........',
           '......p....p........',
           '.e....p....p........',
           '.e....p..d.p..GgGgGg',
           '.e....p..ddp..BBBBBB',
           'RRRRRr.RRRRR..bBBBBB',
           'krrrrr.wWWw...bBBBBB',
           'lrrrrrwWwwWw..bbbbbb',
           '.rrrrrwWoowWeeeeeeee',
           '.wWw..wWoowW...wWw..',
           '.wow..wWwwWw...wow..',
           '..w....wWWw.....w...']
INK_TRACTOR = dict(t=('on_steel', 3.0), T=('on_steel', 5.0), p=('on_steel', 2.4), r=('on_red', 3.2), R=('on_red', 5.0), w=('on_steel', 1.0), W=('on_steel', 3.4), o=('on_steel', 5.6),
                   k=('on_steel', 1.4), l=('on_yellow', 7.0), d=('on_steel', 0.8), e=('on_steel', 2.0), b=('on_greystone', 3.6), B=('on_greystone', 5.6), G=('on_nia_grape', 4.4), g=('on_nia_grape', 3.0))


def place(art, p, sa):
    """Where a thing standing p m across and sa m along the rows has its feet: (column, row) on the panel."""
    X, Z = at_row(p, sa)
    x, y = to_screen(art, X, Z, 0.0)
    return int(round(x)), int(round(y - 0.5))


# starlings, 0.21 m long and 0.37 m across the wings: perched on the canopy's top at 6 px a metre they are drawn 3 px long (1.3 px true, too small to read); in flight they come by
# nearer, 4 to 5 m from us, where the wings are 5 px. k back, K glossy lit edge, b bill
BIRD = {'sit': ['.kb',
                'kK.'],
        'sit2': ['bk.',
                 '.Kk'],
        'up': ['k...k',
               '.kKk.'],
        'glide': ['kk.kk',
                  '..K..'],
        'down': ['.kKk.',
                 'k...k']}
INK_BIRD = dict(k=('on_steel', 0.6), K=('on_steel', 2.6), b=('on_yellow', 2.6))
FLAP = ('up', 'glide', 'down', 'glide')

# the plan of each version: (p, sa) for each figure, so that each one's size is its own distance (see the scale note above); birds: their perches (column, row) on the near row's
# top and the size of their loop (across, up)
PLAN = {
    True: dict(A=(2.57, 7.13), B=(4.4, 4.8), C=(3.7, 6.8), tractor=(8.5, 5.0), lugs=((3.0, 6.0, 'mid'), (3.0, 4.6, 'near')),
               perch=((9, 30), (15, 31), (21, 32)), loop=(30, 22, 3, 5), drop=()),
    False: dict(A=(2.57, 7.13), B=(4.4, 4.8), C=(3.7, 6.8), tractor=(8.5, 5.0), lugs=((3.0, 6.0, 'mid'),),
                perch=((9, 39), (15, 40), (21, 41)), loop=(28, 5, 2, 9), drop=()),
}
# the story by pose (32 a loop): the starlings sit plotting over the grapes, one sidling along; at pose 10 they lift, swing out over the vines and come back to the same perches by
# pose 25; the pickers stop and look up while they are away; otherwise picker A cuts and drops, picker C cuts on its own beat and B waits with a full lug
FLY = range(10, 26)
LOOK = range(12, 22)
A_CUT = ('reach', 'reach', 'cut', 'cut', 'drop', 'drop', 'drop', 'reach')
C_CUT = ('reach', 'reach', 'reach', 'drop', 'drop', 'reach')


def drop_rows(rows, gone):
    """A shorter drawing of a figure: the listed rows left out, so its edges stay crisp."""
    return [r for i, r in enumerate(rows) if i not in gone]


def birds(T, art, p):
    P = PLAN[art]
    across, up, lane, spread = P['loop']
    for j, (x0, y0) in enumerate(P['perch']):
        away = range(FLY[0] + j, FLY[-1] - 1 + j)
        if p in away:
            t = (p - away[0] + 0.5) / len(away)
            # a loop out to the right and back, wider and higher in the middle; each bird on its own lane
            x = x0 + (across + spread * j) * 0.5 * (1 - np.cos(2 * np.pi * t))
            y = y0 - (up + lane * j) * np.sin(np.pi * t) + (2 + j) * np.sin(2 * np.pi * t)
            T.sprite(BIRD[FLAP[(p + j) % 4]], int(round(x)) - 2, int(round(y)), INK_BIRD)
        else:
            sidle = 1 if (j == 1 and 4 <= p < 8) else 0
            T.sprite(BIRD['sit2' if (j == 2 and p % 6 < 3) else 'sit'], x0 + sidle - 1, y0, INK_BIRD)


def glints(T, x, y):
    """Light through the canopy behind picker A's head, as broken dashes offset to the back of the head (a patch centred on a head reads as a halo), so the dark face and cap stand clear."""
    for dx, dy, st in ((3, -12, 8.4), (4, -12, 7.6), (4, -10, 8.0), (5, -10, 8.8), (3, -8, 7.4)):
        T.dot(x + dx, y + dy, 'on_nia_leaf', st)


def figures(T, art, p):
    P = PLAN[art]
    look = p in LOOK
    x, y = place(art, *P['tractor'])
    T.sprite(TRACTOR, x - 8, y, INK_TRACTOR)
    for q, sa, kind in P['lugs']:
        x, y = place(art, q, sa)
        T.sprite(LUG[kind], x - len(LUG[kind][0]) // 2, y, INK_LUG)
    x, y = place(art, *P['C'])
    T.sprite(PICK_C['look' if look else C_CUT[(p + 3) % len(C_CUT)]], x - 3, y, INK_C)
    x, y = place(art, *P['A'])
    glints(T, x, y)
    T.sprite(PICK_A['look' if look else A_CUT[p % len(A_CUT)]], x - 4, y, INK_A)
    x, y = place(art, *P['B'])
    T.sprite(drop_rows(PICK_B['look' if look else 'hold'], P['drop']), x - 4, y, INK_B)
    birds(T, art, p)


_STILL = {}


def still(art):
    if art not in _STILL:
        T, rowpx, zpx, kindpx = land(art)
        rim(T, rowpx, kindpx)
        vines(T, art, rowpx, kindpx, zpx)
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    T = still(art).copy()
    figures(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harvest')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_nia_sky', i / 10))) for t in TEXT for i in range(SKY_DARK_FROM * 10, 101)) >= 4.55
    skies = {'niagara golden hour': [(y, pk.shade('on_nia_sky', st)) for y, st in FACE_SKY]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
