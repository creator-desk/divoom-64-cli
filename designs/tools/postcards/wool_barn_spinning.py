"""wool-barn-spinning: a barn loft hung with skeins in autumn colours, a spinner at a wheel by the window, sheep below, dust in the sun; Vermont, on a 64x64 LED panel.

The picture. A barn loft in Vermont on an October afternoon, seen square to its gable wall of wide weathered boards, evenly spaced and symmetrical about the panel's middle, with two
rafters running up from the top corners as mirror images. On the left a plain barn window, one sash bar across it and no upright bar, looks out on pale sky and a hillside of scarlet,
orange and butter-yellow maples. The low sun comes in through it as a soft shaft of light, slanting down across the loft to a bright patch on the floor, and a few motes of dust drift
slowly in it. In the shaft, below the window, stands a spinning wheel of honey-coloured maple, its drive wheel turned on nine thin spokes, and a spinner sits side on at it on a low
stool: one person in a plain teal jumper and dark jeans, brown skin, dark hair tied back, the near foot on the treadle and the other on the floor, the front hand at the orifice and the
back hand drawing out the yarn from a tuft of fibre. Skeins of yarn hang from a pole on the wall, each a twisted hank with a loop at its foot, in scarlet, rust, gold, moss and plum, at
slightly unlike lengths; hay bales are stacked at the right. The loft floor ends in a beam, and below it, in the dim pen under the far side of the loft, three small dark-faced sheep
stand, graze and lie in the straw.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). The wheel turns once round the loop, its spokes moving a step at a time, and the treadle and
the foot on it rise and fall with its crank. Frame 0: the spinner is half way through a draw. The back hand draws out to its full length, rests while the twist runs up the yarn, feeds the
yarn back toward the orifice to wind on, rests, and starts the next draw. Meanwhile the grazing sheep lifts its head and looks round for a while, and the dust drifts through the light.

The face. The clock and the date sit on the plain boards, a little darker behind them, in the series' light pair. The window stands in the left column, the skeins hang lower on the right
above the bales, and everything that moves (the wheel, the hands, the treadle, the dust) stays below row 28 or outside x 10-54.

Scale. A person is 1.7 m. The spinner sits about 6 m from us: 20 px a metre in the art (seated, 1.25 m to the top of the head, 25 rows), 17 on the face. The wheel is 0.72 m across
(art 14 px, face 12); a hay bale 0.9 by 0.45 m. The sheep stand about 11 m away, down under the far side of the loft: 11 px a metre in the art (a sheep 1.25 m long, 0.75 m to its back:
14 by 8 px), 9 on the face (12 by 7).

Ramps: the series' vt_* from the opener (covered_bridge_brook.py), and the loft's own: vt_loft_board (weathered boards inside), vt_loft_wood (the wheel's maple), vt_loft_straw (hay and
straw), vt_loft_wool (fleece and yarn in the natural) and vt_loft_moss (moss-green yarn). Helpers from the opener: `Tones`, `poly`, `uncross`, `veil`, `vn`, `ease`, `whole`, `colours`,
`beat`. This design's: `View`, `cover` and `lay_solids` (figures and machines as solids in metres, each pixel whole to the nearest solid covering most of it, lit from the window's side),
`wall`, `rafters`, `window`, `pole` and `skein`, `bales`, `floor`, `pen`, `SHEEP` and `sheep`, `wheel_parts` and `wheel` (an odd count of spokes, so no two ever lie in one line through the
axle and no turn makes a cross), `body` and `spinner` with the hand-drawn `HEAD`, `draft_at`, `shaft_mask`, `light`, `motes`, `uncross_rgb`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'wool-barn-spinning'
FRAMES, SPEED = 48, 200
META = {"title": "Spinning Wool", "category": "creative",
        "description": "A spinner works a wheel by the window of a Vermont barn loft on an October afternoon, skeins of autumn-coloured yarn hanging from a pole, dust drifting in a shaft of low sun "
                       "and sheep in the pen below. #vermont #autumn #pixelart"}
# the series' text pairs: dark for pale skies, light for dusk, lamplight and night
TEXT = ('#0A1C4A', '#521236')
TEXT_LIGHT = ('#FFF8EA', '#FFD468')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), warm haze (9-10)
    'vt_day': pk.make_ramp(['#173C94', '#2A5CB8', '#4C88D2', '#8CB8E4', '#CCE0EE', '#F6EEDC']),
    # soft overcast: slate (0-3), grey lilac (4-6), pearl (7-10)
    'vt_overcast': pk.make_ramp(['#2E3450', '#505874', '#7C829C', '#A8ACC0', '#D2D2DC', '#F4F2EE']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'vt_dusk': pk.make_ramp(['#141A4A', '#34306E', '#6A4686', '#C0607C', '#F4986A', '#FFD898']),
    # starry night and blue hour's end: ink (0-2), night blue (3-5), stars (8-10)
    'vt_night': pk.make_ramp(['#05071C', '#0C1438', '#182854', '#32487E', '#7C8EBE', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'vt_haze': pk.make_ramp(['#2C3866', '#4C5886', '#7A789E', '#A898AE', '#CEBEC6', '#F0E4E2']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'vt_scarlet': pk.make_ramp(['#2A0C26', '#62142C', '#A61E2A', '#DE3628', '#FF7448', '#FFCCA8']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'vt_orange': pk.make_ramp(['#341228', '#7A2C26', '#C4521E', '#F4881C', '#FFBA4C', '#FFE8B0']),
    # butter-yellow maple: olive shade (0-2), ochre (3-4), butter (5-6), lemon lit (7-10)
    'vt_butter': pk.make_ramp(['#3A2C26', '#7C5A22', '#C0921C', '#F0C432', '#FFE27C', '#FFF6D0']),
    # birch gold, greener: olive (0-2), brass (3-5), gold (6-10)
    'vt_birch_gold': pk.make_ramp(['#2E2E22', '#5E5A20', '#9C8E1C', '#D2BE2C', '#F2E27A', '#FCF8D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'vt_spruce': pk.make_ramp(['#08121C', '#0E222E', '#183A3E', '#2A584C', '#56846C', '#A6C6A4']),
    # white pine and cedar, greener
    'vt_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # green pasture in low sun: blue shade (0-2), green (3-5), sunlit (6-8), pale (9-10)
    'vt_pasture': pk.make_ramp(['#142640', '#1E4446', '#2E6C36', '#5A9A34', '#9CC452', '#E2EEA0']),
    # first snow: blue shade (0-3), lilac white (4-6), sunlit white (7-10)
    'vt_snow': pk.make_ramp(['#3A4478', '#6E7AAE', '#A6B2D6', '#D8E0F0', '#F6F4F2', '#FFFFFF']),
    # bark of maples and birch's dark marks
    'vt_bark': pk.make_ramp(['#18121C', '#342630', '#56403E', '#7E6250', '#AC8C70', '#DCC6A8']),
    # ---- rock and ground
    # grey granite and fieldstone, grey blue in its cracks (1.5-2.5): (0-2) shade, (3-6) grey, (7-10) lit
    'vt_granite': pk.make_ramp(['#1C2032', '#3C4660', '#68728A', '#98A0B0', '#C8CCD2', '#F2F0EC']),
    # slate and dark roofing: ink (0-2), slate (3-6), lit (7-10)
    'vt_slate': pk.make_ramp(['#14141E', '#2A2C3E', '#46485E', '#6C6E84', '#9C9CAE', '#D6D4DC']),
    # dirt road: blue violet shade (0-2), brown (3-5), sunlit tan (6-8), pale dust (9-10)
    'vt_dirt': pk.make_ramp(['#24223E', '#4C3E52', '#7E5E4A', '#A8845E', '#CCAE84', '#F0DEB8']),
    # ---- water
    # brook water: deep tea teal (0-2), teal (3-5), sky in the water (6-8), foam (9-10)
    'vt_brook': pk.make_ramp(['#0A1A26', '#143442', '#1E5664', '#3A8092', '#80B6C8', '#E2F2F4']),
    # lake blue: ink (0-2), deep blue (3-5), blue (6-7), shine (8-10)
    'vt_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # sunset water: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'vt_sunset_water': pk.make_ramp(['#1A1A44', '#3C3266', '#784A7A', '#C8687A', '#F6A276', '#FFDCA6']),
    # mist, steam, dust in the sun (laid as a veil toward one pale step)
    'vt_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- paint and wood
    # red barn and bridge paint: wine shade (0-2), barn red (3-5), sunlit red (6-8), rose (9-10)
    'vt_barn_red': pk.make_ramp(['#2A0E26', '#5A1430', '#8C1E30', '#BC3030', '#E0644A', '#F6B498']),
    # white paint, mostly in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'vt_white': pk.make_ramp(['#4A62A8', '#8A9CD0', '#C4CCE4', '#EEE8E0', '#FFF6E6', '#FFFFFA']),
    # weathered wood, grey brown: ink (0-1), dark (2-3), grey brown (4-6), silver (7-10)
    'vt_weathered': pk.make_ramp(['#16121C', '#362C34', '#5C4E50', '#8A786E', '#B8A692', '#E6D8C2']),
    # lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'vt_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # cellar dark: stone and shelves out of the lamp's reach (0-4), warm where it falls (5-10)
    'vt_cellar': pk.make_ramp(['#0E0C14', '#1E1A24', '#342C32', '#544640', '#80684E', '#B89A70']),
    # ---- animals
    # cow black and white: black (0-1), slate (2-4), grey (5-6), white (7-10)
    'vt_cow': pk.make_ramp(['#0C0C16', '#242430', '#4A4A5A', '#8A8A9A', '#D0D0D8', '#FAFAF4']),
    # fox orange: shade (0-2), rust (3-4), fox (5-6), lit (7-10)
    'vt_fox': pk.make_ramp(['#2A1020', '#6A2618', '#B44A1C', '#E8781E', '#FFB060', '#FFE6C4']),
    # pumpkin orange: shade (0-2), rust (3-4), pumpkin (5-6), lit (7-10)
    'vt_pumpkin': pk.make_ramp(['#3A1422', '#7E3018', '#CC5A12', '#F68A1C', '#FFBC52', '#FFE6A8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'vt_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'vt_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'vt_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'vt_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'vt_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'vt_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'vt_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'vt_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'vt_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('vt_day', 'vt_overcast', 'vt_dusk', 'vt_night', 'vt_haze', 'vt_lake', 'vt_brook', 'vt_sunset_water')      # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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
        out.__dict__.update(self.__dict__)
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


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


def veil(im, thick, ramp='vt_mist', step=8.0, most=0.85, levels=6):
    """Lay a veil over a coloured picture: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]




# ---- the loft's own ramps

pk.register_ramps({
    # weathered barn boards inside a loft, warm: shadow (0-2), brown boards (3-5), sunlit honey (6-8), pale (9-10)
    'vt_loft_board': pk.make_ramp(['#140E16', '#33242A', '#5A3E36', '#8A6446', '#BE9866', '#F0D6A2']),
    # the spinning wheel's honey maple wood: dark (0-2), honey (3-5), lit (6-8), pale (9-10)
    'vt_loft_wood': pk.make_ramp(['#22121A', '#4E2A1E', '#86502A', '#BC8040', '#E8B466', '#FFE6AE']),
    # straw and hay: shadow (0-2), straw (3-5), sunlit gold (6-8), pale (9-10)
    'vt_loft_straw': pk.make_ramp(['#24181E', '#4E3A26', '#86682E', '#BC9A40', '#E4C670', '#FFF0BC']),
    # sheep's wool and fleece: violet grey shade (0-2), oatmeal (3-5), cream (6-8), white (9-10)
    'vt_loft_wool': pk.make_ramp(['#2A2234', '#56485A', '#86787C', '#B6A898', '#DCCEB6', '#FAF2DE']),
    # moss-green yarn: shade (0-2), moss (3-5), lit (6-10)
    'vt_loft_moss': pk.make_ramp(['#141A12', '#2C3A1A', '#4C6022', '#76882E', '#A6B252', '#DCE29A']),
})
FINE = FINE + ('vt_loft_board',)


# ---- drawing in metres: the solids of a figure or a machine, each pixel whole to the solid nearest us that covers most of it

SS = 6
_SUB = (np.arange(N * SS) + 0.5) / SS - 0.5
FY, FX = np.meshgrid(_SUB, _SUB, indexing='ij')


def cover(on_fine):
    """The share of each pixel a fine mask covers."""
    return on_fine.reshape(N, SS, N, SS).mean(axis=(1, 3))


def seg_dist(X, Y, a, b):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    t = np.clip(((X - ax) * dx + (Y - ay) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
    return np.hypot(X - ax - t * dx, Y - ay - t * dy)


class View:
    """Screen places for things measured in metres: u to the right, v up from the floor; `x0` the column of u = 0, `floor` the row of v = 0, `S` pixels a metre."""

    def __init__(self, x0, floor, S):
        self.x0, self.floor, self.S = x0, floor, S

    def at(self, u, v):
        return self.x0 + self.S * u, self.floor - self.S * v

    def solid(self, kind, pars):
        if kind == 'cap':
            a, b, r = pars
            return cover(seg_dist(FX, FY, self.at(*a), self.at(*b)) <= r * self.S)
        if kind == 'ell':
            (u, v), ru, rv = pars
            cx, cy = self.at(u, v)
            return cover(((FX - cx) / (ru * self.S)) ** 2 + ((FY - cy) / (rv * self.S)) ** 2 <= 1)
        if kind == 'box':
            (u0, v0), (u1, v1) = pars
            (x0, y1), (x1, y0) = self.at(u0, v0), self.at(u1, v1)
            return cover((FX >= x0) & (FX < x1) & (FY >= y0) & (FY < y1))
        raise ValueError(kind)


def lit_edges(on):
    """Each pixel's light from the window on the left: +1 on a solid's left edge, +0.4 on its top, -0.8 on its right."""
    left = on & ~np.roll(on, 1, 1)
    top = on & ~np.roll(on, 1, 0)
    right = on & ~np.roll(on, -1, 1)
    return 1.0 * left + 0.4 * (top & ~left) - 0.8 * (right & ~left)


def lay_solids(T, V, parts, keep=0.5):
    """Paint parts (name, kind, pars, ramp, step) far to near; returns {name: mask}."""
    out = {}
    for name, kind, pars, ramp, step in parts:
        on = V.solid(kind, pars) >= keep
        if not on.any():
            continue
        T.put(on, ramp, step + lit_edges(on))
        out[name] = on
    return out


# ---- the loft: boards, rafters, the window

def wall(T, P):
    """The gable wall of weathered boards, square to us: upright boards 7 columns wide, symmetrical about the panel's middle, each its own tone with a faint grain and a seam a little
    darker; brighter round the window and darker toward the roof."""
    top, base = 0, P['base']
    on = (YY >= top) & (YY < base)
    col = np.floor((XX - 0.5) / 7.0)
    tone = 0.25 * np.where(col % 2 == 0, 1, -1) + 0.3 * (_hash(col, 0 * col, 3) - 0.5)
    grain = 0.35 * (vn(XX * 3.0, YY / 4.0, 1.0, 5) - 0.5)
    seam = (XX % 7 == 0)
    wx, wy = P['window_glow']
    glow = P['glow'] * np.exp(-((XX - wx) / 16.0) ** 2 - ((YY - wy) / 14.0) ** 2)
    step = P['board'] + tone + grain - 0.5 * seam + glow - P['up_dark'] * np.clip((P['dark_to'] - YY) / P['dark_to'], 0, 1)
    if not P['art']:
        step = step - 0.9 * np.exp(-((XX - 31) / 17.0) ** 4 - ((YY - 14) / 12.0) ** 4)          # a little darker behind the clock and the date, for the light pair
        step = step + 0.6 * np.clip((YY - 26) / 6.0, 0, 1)                                     # and lighter below them
    T.put(on, 'vt_loft_board', np.clip(step, 0.6, 10))
    T.wall = on.copy()


def rafters(T, P):
    """Two rafters, mirror images about the panel's middle, running up from the corners under the roof's dark boards."""
    (x0, y0), (x1, y1) = P['rafter']
    for flip in (False, True):
        X = 63 - XX if flip else XX
        line = y0 + (X - x0) * (y1 - y0) / (x1 - x0)
        above = YY < line - 1.5
        T.put(above, 'vt_loft_board', 0.8 + 0.5 * (vn(X / 3.0, YY / 1.0, 1.0, 11) - 0.5))
        beam = (YY >= line - 1.5) & (YY <= line + 1.5) & (X <= x1 + 2)
        under = beam & (YY > line + 0.5)
        T.put(beam, 'vt_loft_board', np.where(under, 3.2, 1.8))
        T.wall &= ~(above | beam)


def window(T, P):
    """A barn window: a plain wood frame, one sash bar across the middle and no upright bar, a sill, and the October view through the glass: pale sky with the low sun's glare at the
    upper left, a far hill in haze, and maples in scarlet, orange and butter yellow."""
    x0, y0, x1, y1 = P['window']
    bar = P['bar']
    glass = (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)
    sky = 7.0 + 2.2 * (YY - y0) / (y1 - y0) + 2.0 * np.exp(-((XX - x0) / 4.0) ** 2 - ((YY - y0) / 4.0) ** 2)
    T.put(glass, 'vt_day', whole(np.clip(sky, 0, 9.75), 4))
    hilltop = bar + 2 + 1.2 * np.sin(XX / 3.0 + 1.0)
    T.put(glass & (YY >= np.round(hilltop)), 'vt_haze', 6.0)
    crowns = glass & (YY >= np.round(bar + 3.5 + 1.5 * vn(XX / 2.0, 0 * XX, 1.0, 17)))
    pick = vn(XX / 1.6, YY / 1.6, 1.0, 19)
    lit = 1.6 * (vn(XX / 1.2, YY / 1.2, 1.0, 21) - 0.5)
    for lo, hi, ramp, st in ((0.0, 0.38, 'vt_scarlet', 5.4), (0.38, 0.7, 'vt_orange', 5.8), (0.7, 1.01, 'vt_butter', 5.6)):
        on = crowns & (pick >= lo) & (pick < hi)
        T.put(on, ramp, whole(st + lit - 0.15 * (YY - bar), 2))
    frame = ((XX >= x0) & (XX <= x1) & ((YY == y0) | (YY == y1))) | (((XX == x0) | (XX == x1)) & (YY >= y0) & (YY <= y1))
    T.put(frame, 'vt_loft_board', np.where(XX == x0, 6.4, 5.0))
    T.put((XX > x0) & (XX < x1) & (YY == bar), 'vt_loft_board', 5.6)
    sill = (XX >= x0 - 1) & (XX <= x1 + 1) & (YY > y1) & (YY <= y1 + 1)
    T.put(sill, 'vt_loft_board', 6.0)
    T.wall &= ~(glass | frame | sill)
    T.glass = glass


# ---- skeins of yarn on a pole

YARN = (('vt_scarlet', 4.6), ('vt_orange', 3.6), ('vt_butter', 4.6), ('vt_loft_moss', 4.4), ('vt_cloth_plum', 3.6))


def skein(T, x0, top, w, length, ramp, base, seed):
    """A skein hung over the pole: a few strands wrapped over the pole's top, the hank twisted on itself below like a rope, its lit twists running down to the left in a stripe of their
    own, and at its foot a rounded loop with the wall showing through its middle."""
    col = [-0.5, 0.4, 0.1, -0.8] if w == 4 else [-0.3, 0.3, -0.7]
    twist = [1.3, 0.4, -0.4, -1.1]
    for i in range(1, w - 1):
        T.dot(x0 + i, top - 1, ramp, base + 0.8 - 0.4 * i)           # the strands over the pole
    for j in range(length):
        y = top + j
        ph = (j + seed) % 4
        for i in range(w):
            q = (ph + i) % 4
            if j == length - 1 and i in (0, w - 1):
                continue                                              # the rounded foot, as wide as the hank
            if j == length - 3 and 0 < i < w - 1 and (w == 3 or i == 1):
                continue                                              # the loop's open middle
            T.dot(x0 + i, y, ramp, base + twist[q] + col[i])


def pole(T, P):
    x0, x1, y = P['pole']
    T.put((XX >= x0) & (XX <= x1) & (YY == y), 'vt_loft_wood', 4.6)
    T.put((XX >= x0) & (XX <= x1) & (YY == y + 1), 'vt_loft_wood', 2.4)
    for px in P['pegs']:
        T.put((XX >= px) & (XX <= px + 1) & (YY == y + 2), 'vt_loft_board', 1.4)
    T.wall &= ~((XX >= x0) & (XX <= x1) & (YY >= y) & (YY <= y + 1))
    for k, (x, w, length) in enumerate(P['skeins']):
        ramp, base = YARN[k]
        skein(T, x, y, w, length, ramp, base, k)
        T.wall &= ~((XX >= x) & (XX < x + w) & (YY >= y - 1) & (YY <= y + length))
        T.yarn |= (XX >= x) & (XX < x + w) & (YY >= y - 1) & (YY <= y + length)


# ---- hay bales, the loft floor and the pen below

def bales(T, P):
    """Rectangular hay bales stacked against the wall: a lit top, a front of straw in short level streaks, a shaded end, two twines round each."""
    for x0, y0, w, h in P['bales']:
        on = (XX >= x0) & (XX < x0 + w) & (YY >= y0) & (YY < y0 + h)
        streak = 0.9 * (vn(XX / 3.0, YY * 1.0, 1.0, 41 + x0) - 0.5)
        st = 4.6 + streak - 0.12 * (YY - y0)
        st = np.where(YY == y0, 6.2, st)
        st = np.where(XX == x0, st + 0.6, st)
        st = np.where(XX >= x0 + w - 1, st - 1.4, st)
        T.put(on, 'vt_loft_straw', whole(st, 2))
        for f in (1 / 3, 2 / 3):
            tx = int(round(x0 + f * w))
            T.put(on & (XX == tx) & (YY > y0), 'vt_loft_straw', 2.6)
        T.wall &= ~on


def floor(T, P):
    """The loft floor seen a little from above: wide boards running across, wider toward us, a few wisps of hay; its front edge a beam over the drop to the pen."""
    a, b = P['floor']
    on = (YY >= a) & (YY < b)
    seams = P['floor_seams']
    st = 4.2 + 0.3 * (YY - a) / max(1, b - a) + 0.4 * (vn(XX / 5.0, YY, 1.0, 51) - 0.5)
    for s in seams:
        st = np.where(YY == s, st - 0.8, st)
    T.put(on, 'vt_loft_board', st)
    T.floor = on
    for x, y, n in P['wisps']:
        for i in range(n):
            T.dot(x + i, y - (i % 2), 'vt_loft_straw', 5.2 - 0.6 * (i % 2))
    e0, e1 = P['beam']
    T.put((YY == e0), 'vt_loft_board', 4.4)
    T.put((YY > e0) & (YY <= e1), 'vt_loft_board', 1.6 + 0.3 * (vn(XX / 4.0, YY, 1.0, 53) - 0.5))


def pen(T, P):
    """The pen below the loft, in its own dim light from a door off to the left: a back wall of narrower boards, straw on the floor, a low partition of planks at the right."""
    ground = P['pen'][1]
    wall_on = (YY > P['beam'][1]) & (YY < ground)
    st = 2.8 - 1.2 * XX / 63 + 0.25 * np.where(np.floor(XX / 4.0) % 2 == 0, 1, -1) - 0.8 * (YY <= P['beam'][1] + 1)
    T.put(wall_on, 'vt_loft_board', np.clip(st, 0.6, 10))
    straw = YY >= ground
    T.put(straw, 'vt_loft_straw', whole(3.8 - 1.2 * XX / 63 + 0.9 * (vn(XX / 2.0, YY, 1.0, 61) - 0.5), 2))
    x0, y0 = P['partition']
    part = (XX >= x0) & (YY >= y0)
    plank = np.where((YY - y0) % 3 == 0, 3.0, 2.0) - 0.6 * (XX == x0)
    T.put(part, 'vt_loft_board', plank)
    T.pen_on = wall_on | straw


SHEEP_INK = dict(W=('vt_loft_wool', 6.6), w=('vt_loft_wool', 5.4), v=('vt_loft_wool', 3.8), k=('vt_cow', 0.8), K=('vt_cow', 2.2))

SHEEP = {
    True: {
        'stand': ["..kk..........",
                  ".kKkk.wwwwww..",
                  ".kKkkwWWWWWWw.",
                  "..kkwWWWWWWWwv",
                  "....wWWWWWWwvv",
                  ".....wwwwwwvv.",
                  ".....k.k..k.k.",
                  ".....k.k..k.k."],
        'graze': ["..............",
                  "...wwwwwww....",
                  "..wWWWWWWWww..",
                  ".wWWWWWWWWwwv.",
                  ".wWWWWWWWwwvk.",
                  "..wwwwwwwvvkKk",
                  "...k.k...k.kkk",
                  "...k.k...k...."],
        'look': ["...........kk.",
                 "...wwwwwww.kKk",
                 "..wWWWWWWWwkkk",
                 ".wWWWWWWWWwwk.",
                 ".wWWWWWWWwwv..",
                 "..wwwwwwwvvv..",
                 "...k.k...k.k..",
                 "...k.k...k.k.."],
        'lie': ["..........kk",
                "...wwwww.kKk",
                "..wWWWWWwkk.",
                ".wWWWWWWwwv.",
                "wwwwwwwwvvv."],
    },
    False: {
        'stand': [".kk.........",
                  "kKkkwwwww...",
                  ".kkwWWWWWww.",
                  "..wWWWWWwwvv",
                  "...wwwwwwvv.",
                  "....k.k.k.k.",
                  "....k.k.k.k."],
        'graze': ["............",
                  "..wwwwww....",
                  ".wWWWWWWwv..",
                  ".wWWWWWwwvk.",
                  "..wwwwwwvkKk",
                  "...k.k.k.kk.",
                  "...k.k.k...."],
        'look': ["..........k.",
                 "..wwwwww.kKk",
                 ".wWWWWWWwkk.",
                 ".wWWWWWwwv..",
                 "..wwwwwwvv..",
                 "...k.k.k.k..",
                 "...k.k.k.k.."],
    },
}


def sheep(T, P, p):
    """The sheep in the pen, small and far below: dark-faced, cream wool lit from the door on the left. The grazing one lifts its head for a while once a loop."""
    for kind, x, foot in P['sheep']:
        if kind == 'graze' and P['look'][0] <= p < P['look'][1]:
            kind = 'look'
        T.sprite(SHEEP[P['art']][kind], x, foot, SHEEP_INK)


# ---- the spinning wheel

def wheel_parts(P, phi):
    """The wheel's bench, legs, treadle, footman stub and the flyer on its mother-of-all, in metres (the wheel itself is laid in colour, `wheel`)."""
    lift = 0.02 * np.sin(phi)
    return [
        ('leg_a', 'cap', ((-1.50, 0.17), (-1.60, 0.0), 0.022), 'vt_loft_wood', 2.6),
        ('leg_b', 'cap', ((-0.72, 0.20), (-0.64, 0.0), 0.022), 'vt_loft_wood', 2.6),
        ('footman', 'cap', ((-1.00, 0.16), (-1.00, 0.05 + 0.5 * lift), 0.018), 'vt_loft_wood', 2.0),
        ('treadle', 'cap', ((-1.38, 0.03), (-0.56, 0.06 + lift), 0.024), 'vt_loft_wood', 3.4),
        ('bench', 'cap', ((-1.56, 0.19), (-0.64, 0.23), 0.03), 'vt_loft_wood', 3.6),
        ('post', 'cap', ((-0.68, 0.24), (-0.68, 0.66), 0.024), 'vt_loft_wood', 3.2),
        ('moa', 'cap', ((-0.76, 0.675), (-0.47, 0.675), 0.022), 'vt_loft_wood', 3.8),
        ('maiden_a', 'cap', ((-0.72, 0.69), (-0.72, 0.74), 0.02), 'vt_loft_wood', 3.4),
        ('maiden_b', 'cap', ((-0.50, 0.69), (-0.50, 0.74), 0.02), 'vt_loft_wood', 3.4),
        ('bobbin', 'cap', ((-0.69, 0.765), (-0.53, 0.765), 0.028), 'vt_loft_wool', 3.4),
        ('whorl', 'ell', ((-0.745, 0.765), 0.02, 0.03), 'vt_loft_wood', 4.4),
        ('orifice', 'cap', ((-0.50, 0.765), (-0.46, 0.765), 0.016), 'vt_steel', 4.4),
    ]


NSPOKES = 9          # an odd count: no two spokes ever lie in one line through the axle, so no turn of the wheel can make a cross


def wheel(im, P, phi, light):
    """The drive wheel in colour, antialiased: a rim, nine thin turned spokes and a hub, its wood lifted where the sun's shaft falls on it. phi: how far it has turned."""
    V = P['view']
    cx, cy = V.at(*P['hub'])
    R = P['R']
    d = np.hypot(FX - cx, FY - cy)
    spokes = np.zeros_like(FX, bool)
    for k in range(NSPOKES):
        a = phi + 2 * np.pi * k / NSPOKES + P['spoke0']
        b = (cx + (R - 0.9) * np.cos(a), cy + (R - 0.9) * np.sin(a))
        spokes |= (seg_dist(FX, FY, (cx, cy), b) <= 0.36) & (d >= 1.5)
    rim = (d <= R) & (d >= R - 1.5)
    hub = (np.abs(FX - cx + 0.5) <= 1.0) & (np.abs(FY - cy + 0.5) <= 1.0)          # a square hub of 2 x 2: a round one of this size is a plus
    lift = light
    for on, st in ((cover(spokes & ~rim & ~hub), 6.4), (cover(rim), 2.8), (cover(hub), 2.0)):
        if not on.any():
            continue
        on = np.clip((on - 0.15) / 0.6, 0, 1)
        col = colours('vt_loft_wood', np.clip(st + lift, 0, 9.9))
        im[:] = im * (1 - on[..., None]) + col * on[..., None]
    # the rim's lit upper left, where the window's light falls on it
    up = cover(rim & (FX - cx < 0) & (FY - cy < 0.5 * (cx - FX)))
    col = colours('vt_loft_wood', np.clip(5.0 + lift, 0, 9.9))
    im[:] = im * (1 - 0.6 * up[..., None]) + col * 0.6 * up[..., None]
    hx, hy = int(np.floor(cx - 0.5)), int(np.floor(cy - 0.5))
    im[hy, hx] = colours('vt_loft_wood', np.array(min(9.9, 4.6 + lift[hy, hx])))


# ---- the spinner

def elbow(a, b, upper, fore):
    """The elbow of an arm from shoulder a to hand b with bones of fixed length, on the side below and behind for someone facing left."""
    d = np.hypot(b[0] - a[0], b[1] - a[1])
    turn = np.arctan2(b[1] - a[1], b[0] - a[0]) + np.arccos(np.clip((upper ** 2 + d ** 2 - fore ** 2) / (2 * upper * d), -1, 1))
    return a[0] + upper * np.cos(turn), a[1] + upper * np.sin(turn)


def body(P, t):
    """The spinner, seated side on, facing the wheel on the left, in metres from the front of the seat: a plain teal jumper and dark jeans, the near foot on the treadle and the other
    flat on the floor. The front hand pinches the yarn at the orifice; the back hand, with the fibre in it, has drawn back t of the way: upper arm
    and forearm keep their lengths, so the elbow goes behind the back."""
    hand = (-0.30 + 0.24 * t, 0.79 + 0.03 * t)
    shoulder, upper, fore = (0.0, 0.90), 0.24, 0.26
    bend = elbow(shoulder, hand, upper, fore)
    wrist = tuple(h + 0.14 * (b - h) for h, b in zip(hand, bend))
    skin = P['skin']
    return [
        ('stool_seat', 'box', ((-0.06, 0.42), (0.24, 0.47)), 'vt_loft_wood', 3.0),
        ('stool_a', 'cap', ((-0.03, 0.42), (-0.11, 0.0), 0.024), 'vt_loft_wood', 2.4),
        ('stool_b', 'cap', ((0.21, 0.42), (0.29, 0.0), 0.024), 'vt_loft_wood', 2.4),
        ('far_thigh', 'cap', ((0.08, 0.51), (-0.32, 0.53), 0.07), 'vt_denim', 0.8),
        ('far_shin', 'cap', ((-0.32, 0.50), (-0.31, 0.07), 0.05), 'vt_denim', 0.8),
        ('far_foot', 'cap', ((-0.31, 0.035), (-0.43, 0.03), 0.035), 'vt_hair', 0.6),
        ('far_upper', 'cap', ((-0.04, 0.90), (-0.15, 0.75), 0.045), 'vt_cloth_teal', 1.4),
        ('far_fore', 'cap', ((-0.15, 0.75), (-0.36, 0.80), 0.04), 'vt_cloth_teal', 1.6),
        ('front_hand', 'ell', ((-0.39, 0.805), 0.05, 0.04), 'vt_skin', skin - 0.6),
        ('torso', 'cap', ((0.07, 0.57), (-0.03, 0.88), 0.125), 'vt_cloth_teal', 2.2),
        ('neck', 'cap', ((-0.05, 0.99), (-0.07, 1.06), 0.04), 'vt_skin', skin - 0.8),
        ('near_thigh', 'cap', ((0.05, 0.49), (-0.38, 0.49), 0.075), 'vt_denim', 1.3),
        ('near_shin', 'cap', ((-0.38, 0.47), (-0.47, 0.10), 0.055), 'vt_denim', 1.1),
        ('near_foot', 'cap', ((-0.47, 0.075), (-0.61, 0.07 + 0.02 * P['tread']), 0.04), 'vt_hair', 0.8),
        ('near_upper', 'cap', (shoulder, bend, 0.05), 'vt_cloth_teal', 2.6),
        ('near_fore', 'cap', (bend, wrist, 0.045), 'vt_cloth_teal', 2.6),
        ('back_hand', 'ell', (hand, 0.05, 0.04), 'vt_skin', skin),
    ], hand


HEAD = {True: [".HHh..",
                ".Shhhh",
                "Sesshh",
                "Ssssh.",
                ".szz.."],
        False: [".Hh..",
                 "Shhhh",
                 "Seshh",
                 ".sz.."]}
HEAD_AT = {True: (2, 2), False: (2, 1)}          # the sprite's column of the head's middle, and its last row below it


def spinner(T, P, t, tread):
    V = P['view']
    parts, hand = body(dict(P, tread=tread), t)
    lay_solids(T, V, parts)
    # the head, drawn by hand in profile over the solid one: hair over the crown and down the back to a low knot, one soft eye, a lit cheek, a nose
    hx, hy = V.at(-0.085, 1.135)
    T.sprite(HEAD[P['art']], int(round(hx)) - HEAD_AT[P['art']][0], int(round(hy)) + HEAD_AT[P['art']][1], dict(
        h=('vt_hair', 1.0), H=('vt_hair', 2.2), S=('vt_skin', P['skin'] + 1.2), s=('vt_skin', P['skin']), z=('vt_skin', P['skin'] - 1.0), e=('vt_skin', P['skin'] - 2.6)))
    # the yarn: from the orifice through the front hand, then the thin drafting zone to the fibre in the back hand
    ox, oy = V.at(-0.45, 0.765)
    fx, fy = V.at(-0.39, 0.805)
    bx, by = V.at(*hand)
    T.dot(int(round(ox)), int(round(oy)), 'vt_loft_wool', 5.8)
    n = max(1, int(round(abs(bx - fx))))
    for i in range(1, n):
        x = fx + (bx - fx) * i / n
        y = fy + (by - fy) * i / n - 0.6
        T.dot(int(round(x)), int(round(y)), 'vt_loft_wool', 5.2)
    tx, ty = int(round(bx + P['tuft'][0])), int(round(by + P['tuft'][1]))
    for dx, dy, st in ((0, 0, 7.2), (1, 0, 7.8), (2, 1, 6.2)):
        T.dot(tx + dx, ty + dy, 'vt_loft_wool', st)


def draft_at(p):
    """How far the back hand has drawn back at pose p (0 by the front hand, 1 at full length): from mid-draw at pose 0 out to the full length, a pause while the twist runs up, the yarn fed
    back onto the bobbin, a pause, and the next draw."""
    keys = [(0, 0.5), (6, 1.0), (12, 1.0), (22, 0.0), (26, 0.0), (32, 0.5)]
    for (p0, a), (p1, b) in zip(keys, keys[1:]):
        if p0 <= p <= p1:
            return a + (b - a) * ease((p - p0) / (p1 - p0))
    return 0.5


# ---- the sun's shaft and the dust in it

def shaft_mask(P):
    """The shaft of low sun from the window to the floor, soft at its edges (about 2.6 px), weaker as it reaches toward us."""
    hard = poly(P['shaft'])
    soft = hard.astype(float)
    for _ in range(3):
        soft = (soft + np.roll(soft, 1, 0) + np.roll(soft, -1, 0) + np.roll(soft, 1, 1) + np.roll(soft, -1, 1)) / 5
    soft = np.clip(soft * 1.15, 0, 1)
    x0, y0 = P['shaft'][0]
    far = np.clip(np.hypot(XX - x0, YY - y0) / 50.0, 0, 1)
    return soft * (1 - 0.35 * far)


def light(T, P, sh):
    """Lift each material along its own ramp where the shaft falls: things in it by up to two steps, the floor's sunlit patch more, the wall behind it only a little."""
    lift = np.where(T.wall, 0.6, 2.0) * sh
    lift = np.where(T.floor & T.isa('vt_loft_board'), 2.8 * sh, lift)
    lift = np.where(T.glass | T.pen_on, 0.0, lift)
    on = T.step >= 0
    T.step = np.where(on, np.minimum(10, T.step + lift), T.step)
    return lift


MOTES = {True: [(10, 30, 1, 1, 0), (18, 26, 1, 0, 6), (24, 37, 0, 1, 12), (14, 39, 1, 1, 18), (30, 40, 1, 0, 24), (20, 33, 1, 1, 27)],
         False: [(8, 33, 1, 1, 0), (14, 41, 1, 0, 9), (20, 44, 1, 1, 17), (6, 39, 0, 1, 25)]}


def motes(im, P, sh, p):
    """A few motes of dust drifting slowly in the shaft, each a pixel every three poses along its own lane, fading in and out once a loop at its own time; never in a grid, never
    blinking. On the face they stay below row 29."""
    gold = colours('vt_lamp', np.array(8.4))
    for x, y, dx, dy, ph in MOTES[P['art']]:
        q = (p - ph) % BEATS
        a = min(1.0, q / 6.0, (BEATS - 1 - q) / 6.0)
        a = np.round(a * 4) / 4 * 0.55
        mx, my = x + dx * (q // 3), y + dy * (q // 3) // 2
        if a <= 0 or not (0 <= mx < N and 0 <= my < N) or sh[my, mx] < 0.3:
            continue
        if not P['art'] and my < 29:
            continue
        im[my, mx] = im[my, mx] * (1 - a) + gold * a


# ---- the two versions

VIEW_ART = View(36, 46, 20.0)          # the spinner 20 px a metre; the wheel 0.65 m across is 13 px
VIEW_FACE = View(30, 50, 17.0)

PLAN = {
    True: dict(
        art=True, view=VIEW_ART, base=44, board=5.2, up_dark=0.8, dark_to=16, glow=1.3, window_glow=(9, 20),
        rafter=((-1, 7), (25, -6)), window=(2, 10, 15, 26), bar=18,
        pole=(30, 61, 8), pegs=(31, 59),
        skeins=[(31, 4, 10), (37, 4, 13), (43, 4, 11), (49, 4, 14), (55, 4, 12)],
        bales=[(45, 38, 14, 7), (59, 38, 8, 7), (51, 31, 14, 7)],
        floor=(44, 50), floor_seams=(46, 48), wisps=[(41, 47, 3), (6, 49, 2), (52, 48, 3)], beam=(50, 52),
        pen=(53, 60), partition=(53, 57),
        sheep=[('stand', 4, 62), ('graze', 21, 62), ('lie', 38, 62)], look=(10, 20),
        hub=(-1.15, 0.60), R=7.2, spoke0=0.17,
        skin=4.4, tuft=(1, 0),
        shaft=[(3, 11), (14, 11), (47, 49), (36, 49), (22, 46), (3, 25)],
    ),
    False: dict(
        art=False, view=VIEW_FACE, base=47, board=4.6, up_dark=0.4, dark_to=26, glow=1.0, window_glow=(6, 22),
        rafter=((-1, 4), (20, -6)), window=(1, 13, 11, 29), bar=21,
        pole=(44, 63, 25), pegs=(45,),
        skeins=[(46, 3, 8), (50, 3, 10), (54, 3, 7), (58, 3, 9), (62, 3, 8)],
        bales=[(41, 43, 13, 6), (54, 43, 12, 6), (48, 37, 14, 6)],
        floor=(47, 52), floor_seams=(49, 51), wisps=[(36, 50, 3), (3, 51, 2)], beam=(52, 54),
        pen=(55, 60), partition=(52, 57),
        sheep=[('stand', 6, 62), ('graze', 24, 62)], look=(10, 20),
        hub=(-1.15, 0.60), R=6.1, spoke0=0.17,
        skin=4.4, tuft=(1, 0),
        shaft=[(2, 14), (10, 14), (33, 50), (16, 50), (2, 28)],
    ),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.glass = np.zeros((N, N), bool)
        T.floor = np.zeros((N, N), bool)
        T.pen_on = np.zeros((N, N), bool)
        T.yarn = np.zeros((N, N), bool)
        wall(T, P)
        rafters(T, P)
        window(T, P)
        pole(T, P)
        bales(T, P)
        floor(T, P)
        pen(T, P)
        uncross(T, keep=T.yarn)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T = still(art).copy()
    T.wall, T.floor, T.glass, T.pen_on = [getattr(still(art), k) for k in ('wall', 'floor', 'glass', 'pen_on')]
    phi = 2 * np.pi * p / BEATS                     # one turn of the wheel a loop
    sheep(T, P, p)
    lay_solids(T, P['view'], wheel_parts(P, phi))
    spinner(T, P, draft_at(p), np.sin(phi))
    T.wall = T.wall & ~np.isin(T.name, [T.index(n) for n in ('vt_skin', 'vt_denim', 'vt_bark', 'vt_steel', 'vt_hair', 'vt_loft_wood', 'vt_loft_wool')])
    sh = shaft_mask(P)
    cx, cy = P['view'].at(*P['hub'])
    inner = np.hypot(XX - cx, YY - cy) <= P['R'] - 0.5
    light(T, P, sh)
    T.step = np.where(inner & T.wall, np.maximum(0.6, T.step - 1.0 - 0.6 * sh), T.step)       # the wheel's own shade on the wall behind it
    im = np.zeros((N, N, 3))
    T.lay(im)
    wheel(im, P, phi, 1.8 * sh)
    im = veil(im, np.where(inner, 0.0, np.where(T.wall | T.floor, 0.2, 0.08)) * sh, 'vt_lamp', 8.0, 1.0, 6)
    im = uncross_rgb(im)
    motes(im, P, sh, p)
    return im


def uncross_rgb(im, lum=12, rounds=4):
    """uncross for a finished picture (as in lake_champlain_ferry.py): a small plus's left arm takes the colour of the corner above it."""
    for _ in range(rounds):
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = list(zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))))
        if not hits:
            return im
        for y, x in hits:
            im[y + 1, x] = im[y, x]
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 5D80 7C80 1280 6C80 8680 1480 2680 6380 1680 7A80 8D80 1880 1880 2380 1880 3080 7080 1980 8880 9480 1C6B 1457 1B6B 1C80 3A80 7D80 1C80 9680 9B80 2080 4480 8A80 2080 A480 A280 20C1 15FD 1DFD 2480 1980 2080 2480 2480 3080 2680 4F80 9780 2880 1C80 2280 2C89 1E76 2572 2D80 5A80 A480 2F80 2180 2880 3380 2480 2A80 3480 4480 1C80 3480 6580 B180 3880 2780 2C80 3A80 7080 BE80 3B80 5280 8380 3C80 2A80 2D80 3C80 4D80 1E80 3F80 5B80 8E80 4180 2E80 2E80 4180 8480 8A80 4480 5680 2080 4480 9080 9080 4680 2680 7B80 4680 3180 3080 4680 5480 7880 4780 9B80 9580 4980 5C80 8380 4A80 6E80 A580 4B80 3480 3280 4C80 6080 2280 4D80 6480 8D80 4D80 B180 A080 507C 3880 3380 5280 2C80 8680 5580 8180 BB80 5588 3B80 3481 5680 6A80 2580 5780 7680 A280 5809 4438 3A50 5AA1 3E98 3677 5C80 3480 2180 5C80 4680 2880 5C80 7F80 AC80 5D80 7280 9380 5F0F 3C87 2E78 5F80 3580 9280 608F 498F 3B9A 609C 438C 3874 6180 7480 2880 6290 3F80 3060 6358 3A68 25B4 668D 486B 3A55 66E7 3CB9 25E3 67E6 430C 3059 6880 2680 2680 6A80 3480 3680 6A80 5180 2A80 6C63 4C73 3C3B 6C6A 3E80 2485 6C80 3E80 9D80 6C80 7E80 2B80 6D72 46E8 30F9 7073 4F81 3C40 7080 9280 B880 71D6 4BB1 3433 727C 519E 3E79 7380 1680 2C80 7496 4BE9 31D9 761E 5417 3E0C 7680 8880 2E80 771B 45D6 2780 7880 5C80 2C80 7904 56BC 4022 7980 4780 A880 7A06 4CD5 2E80 7A80 2C80 2680 7AB7 5048 3430 7B80 5E80 4980 7C80 8980 9780 7EA8 5ABD 41EF 7EBD 4CB4 2ABD 8075 52BB 32FD 825B 574B 38C5 8478 5FFF 4417 8480 1980 2B80 8579 53E2 309A 864C 5080 2A99 8680 5080 B480 8680 6880 2E80 8680 7880 7C80 86BC 59A5 3778 8780 9C80 AE80 8922 6AAE 4F0B 89C0 6122 3F74 8A25 5546 2E99 8A98 6550 4604 8B80 A280 B680 8C80 3680 2480 8D80 6880 2080 8DA2 5766 2E1F 8E67 6008 39EF 8E7C 6F75 5075 8E9B 6856 4614 90AE 5C8A 317A 9189 6B49 484D 9280 5E80 BC80 9280 8480 8380 9380 7380 5280 9480 5C80 3080 9480 7480 3280 94D2 67A5 3F73 9580 1C80 2A80 9680 5480 3C80 976B 7049 4A4C 987D 7681 5485 9980 9B80 9680 9B80 A080 9B80 9B9F 6DA2 41F0 9CF3 7384 4A22 9D80 7A80 5580 9E80 7680 1F80 9E80 7885 5285 9E80 9080 8A80 9F80 3F80 2280 9F80 6D80 C480 A05C 77C8 4D31 A175 687D 3585 A180 8180 3780 A1A3 7E82 5779 A376 7307 4309 A380 AE80 AD80 A480 5E80 3E80 A48B 7623 46C7 A610 6E9C 3AF9 A680 1E80 2A80 A680 B380 B380 A685 7E80 5375 A6A3 7C9D 4EAE A76D 838A 5A9E A880 9880 AE80 AA19 8E19 69B3 AA80 9C80 9180 AC19 88E6 5E4C AC3A 7A3A 45E7 AC80 7C80 CC80 ACFB 81CB 50B9 AE80 8E80 3C80 AE92 74A6 3ABA AF80 8480 1E80 B172 8E76 6086 B280 4880 2080 B280 6C80 4880 B287 86A7 52E3 B2C0 9540 6B80 B47A 812D 48E7 B480 2480 2A80 B480 D180 EA80 B680 A880 9880 B738 92E6 636B B880 9FE6 7719 B8D5 8BE7 5548 BAC0 9AA0 6C40 BACE 84E3 4883 BBD6 897C 4E83 BC80 9A80 4080 BC80 D680 EC80 BC90 8090 4090 BF7C 915B 5719 C080 7A80 5280 C080 9280 1C80 C080 B280 A080 C08E 8867 48AA C10A A5A0 7800 C136 A080 6FED C280 2A80 2980 C3AD 8F58 5086 C480 5280 1E80 C480 DB80 ED80 C508 9618 5945 C5AA A855 7800 C633 8C59 49C7 C840 94B3 542C C880 9E80 6580 C980 BB80 A780 CA80 AD2A 7A63 CACA 91DD 4DD7 CC50 9C0C 5B52 CC80 9E80 2280 CC80 A880 7280 CC80 E080 EE80 CE80 8880 5C80 CEE3 9841 5350 D080 3080 2880 D080 6080 1E80 D09C B59C 8298 D0C0 B0FF 5980 D180 E280 EC80 D280 C480 AE80 D3A2 9DCF 5774 D442 A2CE 5E56 D514 B9F5 849E D59A B080 754A D680 E480 EA80 D880 AB80 2780 D8B3 B54C 7AB3 DA13 A771 603D DAF3 A490 5B04 DC80 6D80 1D80 DC80 9680 6680 DC80 C180 8980 DC80 CE80 B680 DE80 3680 2880 DEFF E680 E680 DFE9 AC5C 6231 E119 BFB3 8219 E180 BB80 7A80 E480 A280 7480 E480 B880 2C80 E580 C580 8680 E5B2 B12F 6419 E680 4680 3080 E880 7A80 1C80 EA80 BA80 6E80 EB80 AD80 8280 ED80 C280 7880 EDB3 CBCC 88CC F080 C480 3280 F480 8880 1C80 F480 CC80 4480'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'loft')


def behind_text():
    """The brightest colour the face shows anywhere the clock or the date can sit (x 18-44, rows 5-23)."""
    f = film(False)[:, 5:24, 18:45].reshape(-1, 3)
    return f[np.argmax(f @ np.array([0.2126, 0.7152, 0.0722]))]


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    top = hexc(behind_text())
    skies = {'loft wall': [(0, top), (63, top)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
