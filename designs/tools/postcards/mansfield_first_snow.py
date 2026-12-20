"""mansfield-first-snow: Mount Mansfield's long ridge white with the first snow above bands of grey, orange and green forest, a hiker on a ledge; Vermont, on a 64x64 LED panel.

The picture. A clear, cold October morning, the sun low behind us on the left. We stand on a granite outcrop east of Mount Mansfield, and its long, low, rounded ridge fills the upper
third of the panel, rising gently from the left, out of blue haze, to the Chin, a modest rounded high point near its right end, never a cone, its whole skyline crisp against the sky. From
here the first snow's dusting reads as a white mountain: the upper slopes nearly all pale, white in the sun and blue in the shade of every rib, with a soft grey-blue stipple and thin dark
rib lines running downslope, its lower edge ragged, fingering down the gullies into the bare grey hardwoods. Below them the colour lies in broad sweeps of large orange, butter and scarlet
crowns, then green with dark spruce spires, and the valley's pastures between woods. On the outcrop a hiker stands looking at the ridge, side and back to us, a pack on their back and a
knit cap; along the bottom ragged red blueberry scrub, and the tops of a few near spruce rise from below.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0 is still. A gust picks up the new snow on the Chin: a low, thin spindrift skims the crest a row above
it and streams sideways along the ridge downwind, staying on the crest, then thins away where it lies; the ridge stands quiet again until the loop ends on frame 0.

The face. The sky holds the clock; the ridge runs low under the date, the Chin at the right, its spindrift kept to the right-hand column above row 28.

Scale (a person is 1.7 m). The hiker stands on the ledge about 11 m from us: 10 rows in the art (5.9 px a metre) and 8 rows on the face (4.7 px a metre). The summit is some 3 km away, its
1339 m crest about 1000 m above the valley; the bands are laid by height (spruce and fir under the dusting of snow above 980 m, its flecks from 960 m, bare hardwoods to 870 m, the colour to
640 m, spruce and pasture below).

Ramps (vt_*) copied from the opener (`covered_bridge_brook.py` on `vermont-a`), and one of this design's own: `vt_mansfield_bare` (bare hardwoods in their winter grey). Helpers copied from the
opener: `Tones`, `poly`, `uncross`, `curve`, `veil`, `vn`, `whole`, `colours`, `beat`, `sky`, `line_mask`, and `spruce`. `spire` (the opener's, with a shade). Helpers of this design: `massif` (a long
ridge laid in screen space from its skyline, ribs and heights: forest bands, rock and a broken dusting of snow, every face lit or shaded by the ribs), `canopy` (a forest roof of lit
crowns and spruce spires), `valley`, `ledge` (a granite outcrop cut as a block), `heath` (ragged blueberry scrub), `specks` (removes lone and paired bright dots in dark ground), `fragments` (removes small slivers of crown colour),
`hiker`, `plume` (spindrift skimming a crest, as a veil that drifts on the beat)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mansfield-first-snow'
FRAMES, SPEED = 48, 200
META = {"title": "First Snow on the Ridge", "category": "nature",
        "description": "Mount Mansfield's long ridge white with the first snow on a clear October morning, above bands of grey, orange and green forest, a hiker on a granite ledge "
                       "and a thin plume of snow blowing off the summit. #vermont #autumn #pixelart"}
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


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def veil(im, thick, ramp='vt_mist', step=8.0, most=0.85, levels=6):
    """Lay a veil over a coloured picture: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]



# ---- sky, far hills and the maple hillside

def sky(T, stops, ramp='vt_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))



def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on




pk.register_ramps({
    # bare hardwoods below the snow, their twigs grey and mauve: shade (0-2), grey mauve (3-6), lit grey (7-10)
    'vt_mansfield_bare': pk.make_ramp(['#24223A', '#443E56', '#6A6074', '#908692', '#B8B0B4', '#E2DCDA']),
})


# ---- the light: a clear low October morning sun behind us on the left (from the south-east): every face of the mountain that turns left is lit

def seg_dist(pts):
    """The distance of every pixel from a polyline of (x, row) points."""
    d = np.full((N, N), np.inf)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        vx, vy = x1 - x0, y1 - y0
        t = np.clip(((XX - x0) * vx + (YY - y0) * vy) / (vx * vx + vy * vy), 0, 1)
        d = np.minimum(d, np.hypot(XX - x0 - t * vx, YY - y0 - t * vy))
    return d


SNOW_LINE, BARE_LINE, COLOUR_LINE, FOOT = 1010.0, 870.0, 640.0, 350.0     # metres: the first snow's ragged lower edge, the bare hardwoods, the colour, the valley


def skyline(P, seed=61):
    """The crest: the hand-laid line with small notches of unlike width (whole rows, so the crest never shows 1 px battlements)."""
    x = np.arange(N, dtype=float)
    line = curve(P['ridge'], x) + P['notch'] * (vn(x, 0 * x, 2.3, seed) - 0.5) + 0.5 * P['notch'] * (vn(x, 0 * x + 3, 1.1, seed + 1) - 0.5)
    return np.round(line)


def spire(T, x, foot, tall, inside=None, shade=0.0):
    """A spruce spire (from the opener): a narrow dark cone `tall` rows high, its foot on row `foot`, one column at the tip widening to three, a lit column on its left, ragged tiers."""
    x = int(round(x))
    top = foot - tall
    for y in range(int(np.ceil(top)), int(foot) + 1):
        k = (y - top) / max(1.0, tall)
        w = 0 if k < 0.25 else 1 if k < 0.75 or (y % 2) else 2
        for dx in range(-w, w + 1):
            if inside is None or (0 <= y < N and 0 <= x + dx < N and inside[y, x + dx]):
                T.dot(x + dx, y, 'vt_spruce', (3.4 if dx < 0 else 1.4 if dx > 0 else 2.4) - shade)


KIND_RAMP = {'bare': 'vt_mansfield_bare', 'orange': 'vt_orange', 'scarlet': 'vt_scarlet', 'butter': 'vt_butter', 'fir': 'vt_spruce', 'pine': 'vt_pine'}


def canopy(T, region, kind_at, face, cell, rad, grow, seed):
    """A forest roof of crowns, laid from the top row down so nearer crowns overlap farther ones: under all a ground of each band's own middle tone, so neighbours stay close in value; on a jittered staggered grid inside `region`
    each crown a dome a little wider than tall, lit at its upper left toward the low sun, a shaded underside, a step darker on the faces of the ribs turned from the sun. kind_at(x, row) names the
    crown: a hardwood (bare, orange, scarlet, butter), or 'spire' for a spruce. Crowns grow by `grow` a row toward us."""
    base = {k: 4.4 for k in KIND_RAMP}
    names = np.empty((N, N), dtype=object)
    for y in range(N):
        for x in range(N):
            if region[y, x]:
                names[y, x] = kind_at(x, y)
    for k, ramp in KIND_RAMP.items():
        here = region & (names == k)
        T.put(here, ramp, whole(base[k] + 0.4 * vn(XX / 4, YY / 3, 1.0, seed) - 0.6 * (face < 0) - (0.4 if k == 'butter' else 0.0), 2))
    here = region & (names == 'spire')
    T.put(here, 'vt_spruce', whole(3.2 + 0.4 * vn(XX / 4, YY / 3, 1.0, seed), 2))
    cw, ch = cell
    ys = np.nonzero(region.any(1))[0]
    if not len(ys):
        return
    y, row = float(ys[0]), 0
    while y < ys[-1] + 1.5:
        g = 1 + grow * (y - ys[0])
        off = (row % 2) * cw * g / 2
        x = -1.0 + off
        while x < N + 1:
            cx = x + (float(_hash(x, y, seed)) - 0.5) * cw * g * 0.6
            cy = y + (float(_hash(x, y, seed + 1)) - 0.5) * ch * g * 0.5
            ix, iy = int(round(cx)), int(round(cy))
            if 0 <= ix < N and 0 <= iy < N and region[iy, ix]:
                k = kind_at(ix, iy)
                dark = 1.0 if face[iy, ix] < 0 else 0.0
                if k == 'spire':
                    spire(T, cx, cy + 1, 3.0 * g + 1.5 * float(_hash(cx, cy, seed + 2)), region, 0.6 * dark - 1.2)
                else:
                    r = rad * g * (0.8 + 0.4 * float(_hash(cx, cy, seed + 3)))
                    u, v = (XX - cx) / (r * 1.2), (YY - cy) / r
                    dome = (np.hypot(u, v) < 1) & region
                    lit = np.hypot(u + 0.45, v + 0.55)
                    tone = np.select([lit < 0.6, lit < 1.05], [6.0, 5.2], 4.4) - 0.6 * dark + 0.3 * (float(_hash(cx, cy, seed + 4)) - 0.5)
                    T.put(dome, KIND_RAMP[k], whole(tone - (0.5 if k == 'butter' else 0.0), 2))
            x += cw * g
        y += ch * g
        row += 1


def massif(T, P, seed=61):
    """Mount Mansfield from the east, laid in screen space: a long, low, rounded ridge with the Chin a modest high point near its right end. Every pixel under the skyline gets a height in
    metres from its row (crest height at the skyline, the valley at the foot row), lifted on the ribs so the bands run down the spurs. Each rib's left face, turned to the low sun, is lit, its
    right face a step darker, through every band. The forest is a roof of crowns: dark spruce and fir on the top of the ridge, the bare grey hardwoods under it, then orange, scarlet and
    butter, then spruce spires among the last hardwoods. Over the top lies the first snow, a dusting: white in the sun and blue in the shade, broken by the dark spruce and rock showing
    through, thinning downslope into the grey hardwoods."""
    top = skyline(P, seed)
    on = YY >= top[None, :]
    z = np.zeros((N, N))
    for pts, w in P['ribs']:
        z = np.maximum(z, np.clip(1 - seg_dist(pts) / w, 0, 1))
    gx = np.gradient(z, axis=1)
    big = np.where(XX > P['summit'][0] + 2, -1.0, 1.0)
    face = np.where(gx > 0.03, 1.0, np.where(gx < -0.03, -1.0, big))
    crest = curve(P['crest_e'], XX)
    foot = curve(P['foot'], XX)
    frac = np.clip((foot - YY) / np.maximum(1.0, foot - top[None, :]), 0, 1)
    elev = FOOT + (crest - FOOT) * frac + 40 * z + 40 * (vn(XX / 4.0, YY / 2.0, 1.0, seed + 2) - 0.5)
    mix = vn(XX / 7.0, YY / 3.0, 1.0, seed + 8)

    def kind_at(x, y):
        e, m = elev[y, x], mix[y, x]
        if e > BARE_LINE:
            return 'bare'
        if e > COLOUR_LINE:
            return 'orange' if m < 0.45 else 'butter' if m < 0.75 else 'scarlet'
        return 'spire' if m < 0.35 else 'pine' if m < 0.75 or e < P['low_orange'] else 'orange'      # no orange crowns below `low_orange` m
    canopy(T, on, kind_at, face, P['cell'], P['rad'], P['grow'], seed + 20)
    # the first snow: from here a dusting reads as a white mountain, the upper slopes nearly all pale, white in the sun and blue in the shade, with a soft grey-blue stipple and thin dark rib
    # lines running downslope; its lower edge ragged, fingering down the gullies (where the ribs are low) into the grey hardwoods
    snow_e = FOOT + (crest - FOOT) * frac + 80 * (1 - z) - 20 * z + 50 * (vn(XX / 1.6, YY / 1.2, 1.0, seed + 5) - 0.5)
    snow = on & (snow_e > SNOW_LINE)
    sh = (face < 0)
    s = np.where(sh, 4.2 - 0.6 * (z < 0.3), 7.2) + 0.4 * (vn(XX / 3.0, YY / 2.0, 1.0, seed + 6) - 0.5)
    stipple = vn(XX / 0.8, YY / 0.8, 1.0, seed + 7) > 0.8
    s = np.where(stipple, s - 1.4, s)
    T.put(snow, 'vt_snow', whole(s, 2))
    dmin = np.full((N, N), np.inf)
    for pts, w in P['ribs']:
        dmin = np.minimum(dmin, seg_dist(pts))
    below = YY - top[None, :]
    rib = snow & (dmin < 0.55) & (below >= 2) & (vn(XX / 1.2, YY / 3.0, 1.0, seed + 3) > 0.4)
    T.put(rib, 'vt_granite', whole(np.where(sh, 3.0, 4.0), 2))
    rim = (YY == top[None, :]) & snow & ~sh
    T.put(rim, 'vt_snow', 8.8)
    T.massif, T.top = on, top
    return on


def valley(T, P, seed=74):
    """The valley floor between the mountain's foot and our ledge: a few smooth pastures in the low sun between woods of larger crowns, spruce spires and maples."""
    foot = curve(P['foot'], XX)
    on = YY >= np.round(foot)
    field = (vn(XX / 12.0, YY / 4.0, 1.0, seed) > 0.55) & (YY < foot + P['vfield'])       # pastures only as far off as `vfield` rows below the foot
    T.put(on & field, 'vt_pasture', whole(4.2 + 0.4 * (vn(XX / 6, YY / 2, 1.0, seed + 1) - 0.5) + 0.04 * (YY - foot), 2))
    mix = vn(XX / 6.0, YY / 3.0, 1.0, seed + 2)
    a, b, c, d = P['vmix']                      # the shares of spire, pine, orange and butter (the rest scarlet)

    def kind_at(x, y):
        m = mix[y, x]
        return 'spire' if m < a else 'pine' if m < b else 'orange' if m < c else 'butter' if m < d else 'scarlet'
    canopy(T, on & ~field, kind_at, np.zeros((N, N)), P['vcell'], P['vrad'], 0.04, seed + 30)
    return on


def ledge(T, facets, cracks, seed=81):
    """The granite outcrop the hiker stands on, cut as a block from hand-laid facets (tone, polygon): a flat top lit by the low sun with a pale lip, a front turned toward the sun, a front
    toward us in shade and a side away from the sun darker still; short upright cracks on the fronts, off centre, never across the top."""
    on = np.zeros((N, N), bool)
    for i, (tone, pts) in enumerate(facets):
        f = poly(pts)
        T.put(f, 'vt_granite', whole(tone + 0.6 * (vn(XX / 1.5, YY, 1.5, seed + i) - 0.5), 2))
        if i == 0:
            T.put(f & ~np.roll(f, 1, 0), 'vt_granite', tone + 1.0)
        on |= f
    for x0, y0, x1, y1 in cracks:
        T.put(line_mask(x0, y0, x1, y1) & on & ~poly(facets[0][1]), 'vt_granite', 1.8)
    return on


def heath(T, edge, seed=85):
    """The summit heath along the bottom, in the long blue shadow of the trees behind us: dark low growth under ragged, irregular patches of wine-red blueberry scrub, each lit along its
    upper edge, with a ragged top edge of its own."""
    line = curve(edge, XX) + 2.4 * (vn(XX / 1.5, 0 * XX, 1.0, seed) - 0.5)
    on = YY >= np.round(line)
    T.put(on, 'vt_spruce', whole(1.8 + 0.6 * vn(XX / 3.0, YY / 2.0, 1.0, seed + 2), 2))
    berry = on & (vn(XX / 2.2, YY / 1.4, 1.0, seed + 3) > 0.42)
    T.put(berry, 'vt_scarlet', whole(3.0 + 0.6 * vn(XX / 1.5, YY, 1.0, seed + 4), 2))
    T.put(berry & ~np.roll(berry, 1, 0), 'vt_scarlet', 4.6)
    return on


def spruce(T, x, foot, tall, seed=0):
    """A near spruce (from the opener): a dark spire with drooping tiers stepping out and back, a lit edge on the left toward the sun; its foot may lie below the panel."""
    top = foot - tall
    for y in range(int(top), int(foot) + 1):
        k = (y - top) / tall
        w = 0.8 + 7.0 * k * (0.7 + 0.5 * ((y + seed) % 3 == 0))
        for dx in range(-int(w), int(w) + 1):
            edge = dx <= -int(w) + 1
            T.dot(x + dx, y, 'vt_spruce', 4.0 if edge and dx < 0 else 1.6 if dx > 0 else 2.6)


def fragments(T, region, names, least=5):
    """Remove crown slivers left where nearer things cut a crown: inside `region`, any patch of one of the ramps `names` smaller than `least` pixels (4-connected) takes the tone of the
    pixel above it, or failing that below it, so no lone small shape of colour sits on green. The scan runs in a fixed order."""
    idx = [T.index(n) for n in names]
    seen = np.zeros((N, N), bool)
    for y0 in range(N):
        for x0 in range(N):
            if seen[y0, x0] or not region[y0, x0] or T.name[y0, x0] not in idx:
                continue
            k, patch, todo = T.name[y0, x0], [], [(y0, x0)]
            seen[y0, x0] = True
            while todo:
                y, x = todo.pop()
                patch.append((y, x))
                for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                    if 0 <= yy < N and 0 <= xx < N and not seen[yy, xx] and region[yy, xx] and T.name[yy, xx] == k:
                        seen[yy, xx] = True
                        todo.append((yy, xx))
            if len(patch) < least:
                ys = [y for y, _ in patch]
                for y, x in sorted(patch):
                    src = (min(ys) - 1, x) if min(ys) > 0 else (max(ys) + 1, x)
                    T.step[y, x], T.name[y, x] = T.step[src], T.name[src]


def specks(T, keep, lum=34):
    """Remove lone and paired bright dots in dark ground (a bright dot, or two side by side, in a dark patch reads as eyes): a pixel brighter by `lum` than the middle of its eight
    neighbours, with at most one neighbour as bright as itself, takes the tone of its darkest neighbour. keep: a mask never changed."""
    for _ in range(3):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        pad = np.pad(g, 1, mode='edge')
        nb = np.stack([pad[1 + dy:N + 1 + dy, 1 + dx:N + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx])
        alike = (np.abs(nb - g[None]) < 20).sum(0)
        hit = (g > np.median(nb, 0) + lum) & (alike <= 1) & ~keep
        if not hit.any():
            return
        for y, x in zip(*np.nonzero(hit)):
            best = min((g[y + dy, x + dx], y + dy, x + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and 0 <= y + dy < N and 0 <= x + dx < N)
            T.step[y, x], T.name[y, x] = T.step[best[1], best[2]], T.name[best[1], best[2]]


# ---- the hiker, side and back to us, looking right at the summit. b knit cap (B lit), H hair, S cheek, P pack (Q lit edge, toward the sun), j jacket (J lit), d trousers (D lit), k boots
HIKER = {
    True: ['..bB..',
           '.bBBB.',
           '.HHHS.',
           '.QPjj.',
           'QPPjjJ',
           'QPPjjj',
           '.QPjJ.',
           '..dDd.',
           '..d.D.',
           '.kk.kk'],
    False: ['.bB..',
            'bBBB.',
            'HHHS.',
            'QPjJ.',
            'QPjjJ',
            '.dDd.',
            '.d.D.',
            'kk.kk'],
}
HIKER_INK = dict(b=('vt_cloth_teal', 4.0), B=('vt_cloth_teal', 5.6), H=('vt_hair', 5.4), S=('vt_skin', 4.6), P=('vt_cloth_yellow', 3.4), Q=('vt_cloth_yellow', 5.0),
                 j=('vt_cloth_red', 3.6), J=('vt_cloth_red', 5.0), d=('vt_steel', 2.4), D=('vt_steel', 3.8), k=('vt_bark', 1.0))


def hiker(T, x0, foot, art):
    T.sprite(HIKER[art], x0, foot, HIKER_INK)


# ---- spindrift along the crest

def plume(p, P, top, seed=101):
    """How thick the blown snow lies over each pixel at pose p: spindrift, a low thin streak skimming the crest a row above it, from the Chin along the ridge downwind to the right; it stays on
    the crest the whole way. The gust starts at pose `start` and blows until `stop`, and the drift has thinned away where it lies by pose `gone`; a slow grain travels with it at `speed` px a
    pose, so it drifts and never flickers."""
    x0, _ = P['summit']
    start, stop, gone, speed, reach, w0, grow, lead = P['plume']
    s = XX - (x0 - lead)
    centre = top[None, :] - 1.0 - 0.04 * np.maximum(s, 0)
    across = (YY - centre) / (w0 + grow * np.maximum(s, 0))
    front, back = speed * (p - start), speed * (p - stop)
    along = ease((front - s) / 3.0) * ease((s - back) / 5.0) * np.clip(s / 2.0, 0, 1)
    fade = ease((gone - p) / 8.0)
    grain = 0.55 + 0.45 * vn((s - speed * p) / 1.0, YY / 1.0, 3.0, seed)
    a = (s >= 0) * along * fade * grain * np.exp(-across ** 2) * np.exp(-np.maximum(s, 0) / reach)
    return np.clip(a, 0, 1)


# ---- the plan of each version: measures and shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
        ridge=[(-1, 19.7), (8, 18.7), (16, 18.0), (24, 16.8), (32, 15.3), (38, 13.6), (43, 11.7), (47, 10.2), (50, 9.8), (53, 10.2), (56, 11.7), (60, 14.4), (65, 17.3)],
        notch=1.0, summit=(50, 9.5),
        ribs=[([(50, 10.0), (49, 22.1), (47, 34.3), (46, 44.0)], 5.0), ([(44, 11.2), (40, 23.4), (37, 35.5)], 4.5), ([(55, 11.2), (58, 23.4), (60, 34.3)], 4.5), ([(36, 14.4), (33, 25.8), (31, 37.9)], 4.0), ([(27, 16.1), (24, 27.0), (22, 37.9)], 4.0), ([(18, 17.8), (15, 28.2), (13, 39.1)], 3.5), ([(9, 18.5), (6, 29.4)], 3.0), ([(62, 15.5), (64, 23.4)], 2.5)],
        crest_e=[(0, 1150), (20, 1185), (38, 1240), (50, 1339), (58, 1290), (64, 1200)],
        foot=[(0, 44), (64, 44)],
        cell=(4.0, 2.8), rad=2.0, grow=0.02, vcell=(5.0, 3.2), vrad=2.6, vfield=64, vmix=(0.3, 0.5, 0.75, 0.9), low_orange=0,
        haze=(34.0, 0.30),
        ledge=[(6.8, [(3, 46.5), (12, 45.4), (22, 45.6), (29, 47), (25, 48.6), (10, 49), (4, 48.6)]), (5.6, [(4, 48.6), (10, 49), (11, 56), (2, 57), (1, 52)]),
               (4.4, [(10, 49), (25, 48.6), (26, 56), (11, 56)]), (2.8, [(25, 48.6), (29, 47), (32, 50.5), (31, 56), (26, 56)])],
        cracks=[(18, 49.5, 17, 55), (28, 50, 29, 54), (6, 51, 7, 55)],
        heath=[(-1, 52), (8, 55), (20, 56), (30, 55), (40, 58), (52, 59), (64, 58)],
        spruces=[(37, 72, 22, 0), (47, 70, 25, 1), (58, 72, 26, 2)],
        hiker=(15, 46),
        plume=(3, 18, 27, 1.0, 16.0, 0.8, 0.05, 2.0)),
    False: dict(
        sky=[(0, 4.6), (4, 5.0), (26, 6.0), (45, 7.0)],
        ridge=[(-1, 29.8), (10, 29.1), (20, 28.4), (30, 27.7), (40, 26.8), (46, 25.9), (50, 24.8), (54, 23.7), (57, 23.0), (60, 23.2), (63, 24.1), (65, 24.8)],
        notch=0.8, summit=(57.5, 22.6),
        ribs=[([(57, 23.0), (56, 33.1), (55, 44.4)], 4.0), ([(52, 24.1), (49, 34.2), (47, 44.4)], 3.5), ([(61, 23.6), (63, 32.0)], 3.0), ([(44, 26.4), (41, 35.4), (40, 45.5)], 3.5), ([(34, 27.5), (31, 36.5), (30, 45.5)], 3.0), ([(23, 28.3), (21, 37.6)], 3.0), ([(12, 29.0), (10, 38.8)], 2.5)],
        crest_e=[(0, 1150), (30, 1185), (46, 1240), (57.5, 1339), (64, 1290)],
        foot=[(0, 50), (64, 49)],
        cell=(3.4, 2.4), rad=1.7, grow=0.02, vcell=(3.2, 2.2), vrad=2.4, vfield=3, vmix=(0.38, 0.66, 0.9, 0.97), low_orange=560,
        haze=(40.0, 0.30),
        ledge=[(6.8, [(2, 53.5), (9, 52.6), (17, 52.8), (22, 54), (19, 55.4), (8, 55.7), (3, 55.4)]), (5.6, [(3, 55.4), (8, 55.7), (9, 61), (1, 61.5), (1, 57.5)]),
               (4.4, [(8, 55.7), (19, 55.4), (20, 61), (9, 61)]), (2.8, [(19, 55.4), (22, 54), (24.5, 57), (24, 61), (20, 61)])],
        cracks=[(14, 56, 13.5, 60), (6, 57, 6.5, 60)],
        heath=[(-1, 57), (10, 58), (22, 58.5), (32, 57.5), (46, 58), (64, 57.5)],
        spruces=[(5, 72, 24, 3), (31, 72, 18, 0), (39, 70, 20, 1), (55, 72, 19, 2)],
        hiker=(10, 53),
        plume=(3, 18, 27, 0.8, 10.0, 0.7, 0.05, 1.5)),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        massif(T, P)
        valley(T, P)
        low = heath(T, P['heath'])
        for x, foot, tall, sd in P['spruces']:
            spruce(T, x, foot, tall, sd)
        if not art:
            fragments(T, (YY >= curve(P['foot'], XX) - 2) & ~low, ('vt_orange', 'vt_butter', 'vt_scarlet'))
        on = ledge(T, P['ledge'], P['cracks'])
        sky_px = T.isa('vt_day')
        hiker(T, P['hiker'][0], P['hiker'][1], art)
        figure = T.isa('vt_cloth_teal', 'vt_hair', 'vt_skin', 'vt_cloth_yellow', 'vt_cloth_red', 'vt_steel', 'vt_bark')
        uncross(T, keep=figure)
        specks(T, sky_px | figure | on)
        uncross(T, keep=figure)
        T.ledge = on
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the far ridge on the left lies in blue haze
    x1, most = P['haze']
    hz = np.clip((x1 - XX) / x1, 0, 1) * T.massif * (YY < curve(P['foot'], XX) - 2)
    im = veil(im, hz, 'vt_haze', 8.0, most, levels=6)
    a = plume(p, P, T.top) * (YY < T.top[None, :])
    if not art:
        a = a * ((XX >= 55) | (YY >= 28))          # the face keeps the clock's columns still
    return veil(im, a, 'vt_snow', 9.0, 0.75, levels=6)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ridge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    skies = {'vermont morning': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
