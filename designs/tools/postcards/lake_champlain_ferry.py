"""lake-champlain-ferry: a small car ferry crosses Lake Champlain at sunset toward the blue Adirondacks, gulls behind, passengers at the rail; Vermont, on a 64x64 LED panel.

The picture. The sun is going down behind the Adirondacks, a little left of ahead, and the lake is wide and still under it in broad ragged bands of gold, coral, rose and violet, the sun's path
glittering down it in thin broken dashes. The mountains stand across the water in three blue layers, palest and farthest at the top. A small open-deck car ferry, plain red of hull, is crossing
away from us toward them at a slant, seen from a little above: we see its stern and its long near side, two lanes of small cars on its open deck, a low bulwark with a rail along the near side
and across the stern, and on the far side amidships a low white deckhouse with a small pilot house on it, each with one band of glass. Everything we see of it faces away from the sun, so its
sides are in cool shade and only its tops catch the light. Passengers stand at the stern rail looking back at the gulls, one at the side rail looking ahead, and the gulls follow behind over
the wake that trails back from the stern toward us.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the ferry in the middle of its crossing, the gulls wheeling behind. It surges forward a little on the swell
and eases back while the wake runs back from the stern, the gulls wheel round once each, and the light moves gently down the sun's path; it ends as it began.

The face. The violet sky holds the clock in the light text pair; the ridges rise only at the sides, the sun sits in a saddle at the left, the ferry lower, the gulls to the right below the ridges.

Scale (a person is 1.7 m, a car 1.45 m tall). Each version has one camera, the eye 8 m over the water. The ferry is 22 m long and 8.5 m wide, its deck 1.2 m over the water, the bulwark 0.5 m
over the deck and the rail 1.05 m; the pilot house's roof 5.45 m over the water. Art: the stern about 30 m away, 4.3 px a metre there and 2.5 at the bow, so a passenger at the stern is 7 rows
(5 over the bulwark) and a car 4-6 rows. Face: 3.2 px a metre at the stern, a passenger 5 rows. Gulls, 1.4 m across the wings, fly about 20 m from us: 9 px.

Ramps: the series' vt_* from the opener (covered_bridge_brook.py), and vt_champlain_ridge (the Adirondacks against the low sun) and vt_champlain_gull (gulls and pale paint in the dusk).
Helpers: `sky` (with a glow), `drifts` (level cloud lit from below), `sun` (its upper limb over a ridge), `ridges` (layered mountains), `lake` (sunset water in broad ragged bands and the
far shore's mirror), `glitter_bars` and `glitter` (the sun's path: fixed dashes whose light moves), `Camera` and `Ferry` (an open-deck car ferry traced pixel by pixel from boxes in metres),
`paint_ferry`, `rails` (rail and evenly stepped posts laid from their projected ends), `passengers`, `gulls` (three hand-drawn poses wheeling on small ellipses), `wake`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'lake-champlain-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Champlain", "category": "nature",
        "description": "A small car ferry crosses Lake Champlain at sunset toward the blue Adirondacks, passengers at the rail, gulls following over its wake and the sun's path glittering on the water. "
                       "#vermont #autumn #pixelart"}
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
FINE = ('vt_day', 'vt_overcast', 'vt_dusk', 'vt_night', 'vt_haze', 'vt_lake', 'vt_brook', 'vt_sunset_water', 'vt_champlain_ridge')      # ramps laid in quarter steps; the others in half steps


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



pk.register_ramps({
    # ---- Lake Champlain at sunset
    # the Adirondacks against the low sun: indigo (0-2), blue (3-5), blue lilac haze (6-8), pale (9-10)
    'vt_champlain_ridge': pk.make_ramp(['#161A44', '#262E62', '#3A4884', '#5866A2', '#8890C2', '#CCC4DC']),
    # gulls and pale paint in the dusk: slate (0-3), lilac grey (4-6), warm white (7-10)
    'vt_champlain_gull': pk.make_ramp(['#1C1E3A', '#3A3C60', '#626488', '#9290B0', '#CEC0CC', '#FFF0E2']),
})


# ---- the light: the sun just setting behind the Adirondacks, a little left of ahead; everything we see of the ferry faces away from it

def sky(T, stops, ramp='vt_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach across, reach up, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, rx, ry, up = glow
        s = s + up * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.75), 4))


def drifts(T, puffs, ramp='vt_dusk'):
    """Level drifts of cloud, each a row of flat puffs (column, row, half length, step), lit from below by the set sun: a warm lower edge, a darker body."""
    for x, y, half, step in puffs:
        on = (np.abs(XX - x) <= half - 1.2 * np.abs(YY - y) - 0.8 * vn(XX, 0 * XX + y, 2.0, int(x))) & (np.abs(YY - y) <= 1)
        T.put(on, ramp, whole(np.where(YY > y, step + 1.6, step), 4))
        T.put(on & (YY == y + 1), ramp, whole(step + 2.2, 4))


def sun(T, x, y, r, below):
    """The sun's upper limb, gold, with everything under row `below` (the ridge) left alone."""
    on = (np.hypot(XX - x, (YY - y) * 1.05) <= r) & (YY < below)
    T.put(on, 'vt_dusk', 9.75)
    rim = (np.hypot(XX - x, (YY - y) * 1.05) <= r + 1.0) & ~on & (YY < below) & T.isa('vt_dusk')
    T.step = np.where(rim, np.maximum(T.step, 9.0), T.step)


def ridges(T, layers, foot):
    """The Adirondacks in layers, farthest first: each a skyline of (x, row) points, notched by noise, at one step on the ridge ramp, a little paler toward its foot where the lake's haze lies."""
    for i, (line, step) in enumerate(layers):
        top = curve(line, XX) + 1.0 * (vn(XX, 0 * XX + 3 * i, 4.5, 60 + i) - 0.5)
        top = np.round(top)
        on = (YY >= top) & (YY <= foot)
        T.put(on, 'vt_champlain_ridge', whole(step + 0.07 * np.clip(YY - top, 0, 12), 4))


def lake(T, P, seed=5):
    """The lake below the horizon in broad ragged bands of sunset colour: a base by row (bright under the sky's glow, dark toward us), lifted toward the sun's column, and broken into level bands
    two to four rows deep whose ends wander (each band's own noise along x), so no closed shape forms. Just under the far shore a broken band of the ridges' blue mirror."""
    H = P['H']
    sx = P['sun'][0]
    rows = np.interp(YY, [r for r, _ in P['water']], [v for _, v in P['water']])
    dep = np.clip((YY - H) / 30.0, 0, 1)
    lift = P['sunward'] * np.exp(-((XX - sx) / (10 + 26 * dep)) ** 2) * (1 - 0.6 * dep)
    band = np.zeros((N, N))
    y, k = H + 1, 0
    while y < N:
        thick = 2 + int(3 * float(_hash(k, 1, seed)))
        amp = (0.9 if k % 2 else -0.7) * (0.6 + 0.6 * float(_hash(k, 2, seed)))
        keep = vn(XX + 13 * k, 0 * XX + k, 7.0 + 3 * float(_hash(k, 3, seed)), seed + k) > 0.42
        here = (YY >= y) & (YY < y + thick)
        band = np.where(here & keep, amp, band)
        y += thick
        k += 1
    s = rows + lift + band + 0.3 * (vn(XX / 14, YY / 3, 1.0, seed + 9) - 0.5)
    water = YY > H
    T.put(water, 'vt_sunset_water', whole(np.clip(s, 0.5, 9.5), 4))
    # the far shore's mirror: two rows of ridge blue, broken into lengths, none under the sun
    for dy, st in ((1, 2.6), (2, 3.4)):
        on = (YY == H + dy) & (vn(XX, 0 * XX + dy, 5.0, seed + 20 + dy) > 0.35) & (np.abs(XX - sx) > 4 + dy)
        T.put(on, 'vt_champlain_ridge', st)
    T.put(YY == H, 'vt_champlain_ridge', whole(np.where(np.abs(XX - sx) < 3, 5.0, 1.8), 4))
    return water


def glitter_bars(P, seed=7):
    """The sun's path on the water: thin broken dashes on every second row from the horizon down, the path widening toward us; each dash (row, x0, x1) has its own place, so nothing lines up."""
    H = P['H']
    sx = P['sun'][0]
    out = []
    for y in range(H + 1, N, 2):
        half = 1.5 + 0.13 * (y - H)
        x = sx - half
        k = 0
        while x < sx + half:
            ln = 1 + int(3.2 * float(_hash(y, k, seed)))
            gap = 1 + int(3.0 * float(_hash(y, k, seed + 1)) + 0.08 * (y - H))
            if float(_hash(y, k, seed + 2)) < (0.85 - 0.6 * abs(x - sx) / half) * (1 - 0.95 * (y - H) / (N - H)) ** 1.5:
                out.append((y, int(round(x)), int(round(x)) + ln - 1, float(_hash(y, k, seed + 3))))
            x += ln + gap
            k += 1
    return out


def glitter(T, bars, p, H, cover=None):
    """Lay the dashes; their light moves over them, never their places: each dash lifts and falls on a slow wave running down the path, once a loop, in whole quarter steps on the beat."""
    for y, x0, x1, ph in bars:
        far = (y - H) / 30.0
        base = 9.75 - 1.6 * far
        wave = 0.5 + 0.5 * np.cos(2 * np.pi * (p / BEATS - 0.08 * (y - H) / 2 + 0.35 * ph))
        st = base - 0.75 * wave
        for x in range(x0, x1 + 1):
            if 0 <= x < N and 0 <= y < N and (cover is None or not cover[y, x]):
                T.dot(x, y, 'vt_dusk', round(st * 4) / 4)


# ---- the camera and the ferry, traced pixel by pixel from measures in metres

class Camera:
    """A pinhole at the origin looking along +z, y up; f: px per metre at 1 m; the horizon on row H; the eye EYE m above the water."""
    EYE = 8.0

    def __init__(self, f, H, cx=31.5):
        self.f, self.H, self.cx = f, H, cx
        self.D = np.stack([(XX - cx) / f, -(YY - H) / f, np.ones_like(XX)], -1)

    def screen(self, Q):
        x, y, z = Q
        return self.cx + self.f * x / z, self.H - self.f * y / z


# lanes across the deck (w, metres) and the cars in them: (u of the rear, lane, kind, cloth ramp, step of its paint in shade)
CARS = [(4.6, 0, 'car', 'vt_champlain_gull', 4.8), (11.0, 0, 'pickup', 'vt_pine', 3.4), (17.2, 0, 'car', 'vt_bark', 4.4),
        (6.2, 1, 'car', 'vt_weathered', 4.6), (12.8, 1, 'van', 'vt_haze', 4.4)]
LANES = (-2.4, 0.4, 3.05)
# each kind's measures: length, the belt line (top of the body) and the roof over the deck, and how far the glasshouse stands in from the rear and the front
CAR_SHAPE = {'car': (4.2, 0.85, 1.45, 0.5, 1.1), 'van': (4.6, 1.15, 1.95, 0.1, 0.9), 'pickup': (5.0, 0.95, 1.6, 2.4, 1.0)}


class Ferry:
    """A small open-deck car ferry, in metres: u along it from the stern end (0) to the bow (L), w across (the near side at -B/2), h up from the water. A plain hull with a low solid bulwark
    round the car deck, two lanes of cars, and on the far side amidships a low deckhouse with a door and one band of windows, carrying a small pilot house with one band of glass and a
    flat roof; the cars are each a body and a narrower glasshouse. Its middle at the stern, on the water, is at world (X, Z); it heads away to the left at theta degrees from the camera's axis."""
    L, B, DECK, PLATE, RAIL = 22.0, 8.5, 1.2, 1.7, 2.25

    def __init__(self, cam, X, Z, theta):
        self.cam = cam
        th = np.radians(theta)
        self.d = np.array([-np.sin(th), 0.0, np.cos(th)])
        self.e = np.array([np.cos(th), 0.0, np.sin(th)])
        self.P = np.array([X, -cam.EYE, Z])
        L, B, Dk, Pl = self.L, self.B, self.DECK, self.PLATE
        b = [('hull', 0.0, L, -B / 2, B / 2, 0.0, Dk),
             ('plate', 0.0, L, -B / 2, -B / 2 + 0.15, Dk, Pl),
             ('plate', 0.0, L, B / 2 - 0.15, B / 2, Dk, Pl + 0.3),
             ('plate', 0.0, 0.15, -B / 2, B / 2, Dk, Pl),
             ('plate', L - 0.15, L, -B / 2, B / 2, Dk, Pl),
             ('house', 7.4, 17.4, B / 2 - 2.0, B / 2 - 0.12, Dk, 3.5),
             ('cabin', 10.0, 15.4, B / 2 - 1.9, B / 2 - 0.25, 3.5, 4.9),
             ('roof', 9.7, 15.7, B / 2 - 2.15, B / 2 - 0.05, 4.9, 5.15)]
        for i, (u, lane, kind, ramp, st) in enumerate(CARS):
            w = LANES[lane]
            ln, belt, top, back, front = CAR_SHAPE[kind]
            b += [(f'car{i}', u, u + ln, w - 0.9, w + 0.9, Dk + 0.15, Dk + belt),
                  (f'cab{i}', u + back, u + ln - front, w - 0.72, w + 0.72, Dk + belt, Dk + top)]
        self.boxes = b
        self.trace()

    def world(self, u, w, h):
        return self.P + u * self.d + w * self.e + np.array([0.0, h, 0.0])

    def screen(self, u, w, h):
        return self.cam.screen(self.world(u, w, h))

    def per_m(self, u, w):
        return self.cam.f / float(self.world(u, w, 0)[2])

    def trace(self):
        """Each pixel's nearest box: its name, the face it enters by (stern, bow, near, far, top, bottom), its local (u, w, h) and depth."""
        D = self.cam.D
        o = np.array([-self.P @ self.d, -self.P @ self.e, -self.P[1]])
        r = np.stack([D @ self.d, D @ self.e, D[..., 1]], -1)
        best = np.full((N, N), np.inf)
        name = np.full((N, N), '', dtype=object)
        face = np.full((N, N), '', dtype=object)
        uvh = np.zeros((N, N, 3))
        faces = (('stern', 'bow'), ('near', 'far'), ('bottom', 'top'))
        with np.errstate(divide='ignore', invalid='ignore'):
            for nm, u0, u1, w0, w1, h0, h1 in self.boxes:
                lo, hi = np.array([u0, w0, h0]), np.array([u1, w1, h1])
                t1, t2 = (lo - o) / r, (hi - o) / r
                tn, tf = np.minimum(t1, t2), np.maximum(t1, t2)
                near, ax = tn.max(-1), tn.argmax(-1)
                far = tf.min(-1)
                hit = (near < far) & (near > 0) & (near < best)
                best = np.where(hit, near, best)
                name[hit] = nm
                ent = np.take_along_axis(r, ax[..., None], -1)[..., 0] > 0
                for a in range(3):
                    face[hit & (ax == a) & ent] = faces[a][0]
                    face[hit & (ax == a) & ~ent] = faces[a][1]
                uvh = np.where(hit[..., None], o + near[..., None] * r, uvh)
        self.t, self.name, self.face, self.uvh = best, name, face, uvh
        self.on = name != ''


B_DOOR = (2.9, 3.5)          # the deckhouse's door at its stern end, across (w, metres)


def paint_ferry(T, F, seed=3):
    """Lay the ferry's materials. All we see of it faces away from the low sun, so its sides are in cool shade and only what faces the sky is lit: the deck, the car roofs and the roofs
    of the deckhouse and pilot house, whose top edges carry a light rim. The hull is a plain deep red of our own, its stern darker than its side; the bulwark is pale paint."""
    nm, fc = F.name, F.face
    u, w, h = F.uvh[..., 0], F.uvh[..., 1], F.uvh[..., 2]
    hull = nm == 'hull'
    T.put(hull & (fc == 'near'), 'vt_barn_red', 3.4)
    T.put(hull & (fc == 'stern'), 'vt_barn_red', 2.0)
    T.put(hull & (fc == 'top'), 'vt_steel', 4.2)
    plate = nm == 'plate'
    T.put(plate, 'vt_champlain_gull', np.where(fc == 'stern', 3.6, np.where(fc == 'near', 4.6, 5.2)))
    T.put(plate & (fc == 'top'), 'vt_champlain_gull', 6.0)
    T.put(plate & (fc == 'far'), 'vt_champlain_gull', 4.0)
    T.put(plate & (fc == 'near') & (w > 0), 'vt_champlain_gull', 5.4)
    # the deckhouse along the far side and the pilot house on it: white paint in the dusk, one band of glass each, a flat roof with a lit edge
    house = np.isin(nm, ['house', 'cabin'])
    T.put(house, 'vt_white', np.where(fc == 'stern', 2.0, 3.0))
    T.put(house & (fc == 'top'), 'vt_white', 4.6)
    # windows: a row of separate panes in each, pale frames between them (single upright bars, nothing across)
    band = (nm == 'house') & np.isin(fc, ['stern', 'near']) & (h > 2.25) & (h < 2.95) & (u > 8.0) & (u < 16.8)
    T.put(band & ~((fc == 'near') & ((u - 8.0) % 2.2 < 0.55)), 'vt_steel', 2.4)
    glass = (nm == 'cabin') & np.isin(fc, ['stern', 'near']) & (h > 3.95) & (h < 4.6)
    frame = ((fc == 'near') & (((u - 10.0) % 1.8 < 0.55) | (u > 14.9))) | ((fc == 'stern') & (np.abs(w - (F.B / 2 - 1.07)) < 0.28))
    T.put(glass & ~frame, 'vt_steel', 3.0)
    T.put((nm == 'house') & (fc == 'stern') & (w > B_DOOR[0]) & (w < B_DOOR[1]) & (h < 3.0), 'vt_steel', 2.6)
    T.put(nm == 'roof', 'vt_champlain_gull', np.where(fc == 'top', 5.4, 2.6))
    # cars: paint in shade on the sides that face us, the roof catching the sky, glass dark with the eastern sky in it
    for i, (cu, lane, kind, ramp, st) in enumerate(CARS):
        body, cab = nm == f'car{i}', nm == f'cab{i}'
        T.put(body, ramp, np.where(fc == 'stern', st - 0.8, np.where(fc == 'top', st + 1.6, st)))
        T.put(cab, 'vt_champlain_ridge', np.where(fc == 'stern', 5.0, 4.0))
        T.put(cab & (fc == 'top'), ramp, st + 2.4)
        T.put(cab & (fc != 'top') & (h > F.DECK + CAR_SHAPE[kind][2] - 0.14), ramp, st + 0.8)
    on = F.on
    # each car's shadow on the deck round its foot
    car = np.char.startswith(nm.astype(str), 'car')
    car |= np.char.startswith(nm.astype(str), 'cab')
    near_car = np.zeros_like(car)
    for dy, dx_ in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)):
        near_car |= np.roll(np.roll(car, dy, 0), dx_, 1)
    foot = hull & (fc == 'top') & near_car
    T.put(foot, 'vt_steel', 2.2)
    # the rim: where the sun grazes the top of anything, its top pixel turns gold, unless it is glass
    top = on & ~np.roll(on, 1, 0) | (on & np.roll(on, 1, 0) & (np.roll(F.t, 1, 0) > F.t + 2.0))
    top[0] = False
    rimmed = top & (np.isin(nm, ['roof', 'house']) | np.char.startswith(nm.astype(str), 'cab'))
    T.step = np.where(rimmed, np.minimum(9.5, T.step + 2.4), T.step)
    return on


def mast(T, F):
    """A short mast on the pilot house's roof, one pixel wide and nothing across it, with its lit lamp at the top."""
    u, w = 13.6, F.B / 2 - 1.1
    x0, y0 = F.screen(u, w, 5.15)
    x1, y1 = F.screen(u, w, 7.0)
    x = int(round(x0))
    for y in range(int(round(y1)), int(round(y0))):
        T.dot(x, y, 'vt_champlain_gull', 2.4)
    T.dot(x, int(round(y1)) - 1, 'vt_lamp', 8.0)


def rails(T, F):
    """The rail over the low bulwark along the near side and across the stern, laid on the panel from its projected ends: a top rail one pixel thick and upright posts between rail and bulwark,
    every 3.3 m along the side and every 2.125 m across the stern. Along the side the posts' gaps step down with distance, each at most the gap before and at most 1 px less, so they read as
    one even row and never as a code; a post stands only under the rail and on the bulwark, so nothing crosses. Returns the rail's pixels."""
    out = np.zeros((N, N), bool)
    B, Pl, R = F.B, F.PLATE, F.RAIL

    def top(a, b):
        for x, y in pk.line(*F.screen(a[0], a[1], R), *F.screen(b[0], b[1], R)):
            if 0 <= x < N and 0 <= y < N:
                T.dot(x, y, 'vt_champlain_gull', 7.8)
                out[y, x] = True

    def post(xi, u, w):
        yt = int(round(F.screen(u, w, R)[1]))
        yb = int(round(F.screen(u, w, Pl)[1]))
        for y in range(yt + 1, yb + 1):
            if 0 <= xi < N and 0 <= y < N:
                T.dot(xi, y, 'vt_champlain_gull', 1.4)
                out[y, xi] = True

    top((0.0, -B / 2), (F.L, -B / 2))
    top((0.0, -B / 2), (0.0, B / 2))
    # along the side, from the stern corner forward
    xs = [F.screen(k * 3.3, -B / 2, R)[0] for k in range(7)]
    placed = [int(round(xs[0]))]
    gap = None
    for x in xs[1:]:
        g = int(round(placed[-1] - x))
        if gap is not None:
            g = min(gap, max(gap - 1, g))
        placed.append(placed[-1] - g)
        gap = g
    for k, xi in enumerate(placed):
        post(xi, k * 3.3, -B / 2)
    # across the stern
    for k in range(1, 5):
        w = -B / 2 + k * B / 4
        post(int(round(F.screen(0.0, w, R)[0])), 0.0, w)
    return out


# ---- passengers at the rails, at one scale with the cars: a person 1.7 m tall is drawn as many rows as 1.7 m spans where they stand. Those at the stern face us, looking back at the gulls
# (no drawn face: one tone of skin under the hair); those at the side look forward toward the sunset (a skin pixel on the side toward the bow). Hair, a skin row, a jacket with its lit edge,
# trousers; the bulwark and rail in front of them are laid back over them.

def person_rows(n, kind):
    """A passenger's sprite n rows tall, 2 px wide: kind 'back' (from behind, turned toward the bow), 'front', 'turn' (looking aside)."""
    face = {'front': 'ss', 'turn': 'as', 'back': 'sa'}[kind]
    jacket = max(1, n - 4)
    return ['aa', face] + ['cC'] * jacket + ['tt'] * (n - 2 - jacket)


def person_ink(skin, hair, cloth, cs):
    return dict(a=('vt_hair', hair), s=('vt_skin', skin), c=(cloth, cs), C=(cloth, cs + 1.0), t=('vt_denim', 1.4))


def passengers(T, F, who, rail):
    """Each passenger stands on the deck at (u, w); their sprite is laid foot on the deck's row there, and whatever of the bulwark and rail is nearer than they are is laid back over them."""
    keep = T.copy()
    for u, w, kind, ink in who:
        x, foot = F.screen(u, w, F.DECK)
        n = int(round(1.7 * F.per_m(u, w)))
        T.sprite(person_rows(n, kind), int(round(x - 0.5)), int(round(foot)), person_ink(*ink))
    front = (F.name == 'plate') & (((F.face == 'stern') & (F.uvh[..., 0] < 0.5)) | ((F.face == 'near') & (F.uvh[..., 1] < 0)))
    back = rail | front
    T.step[back], T.name[back] = keep.step[back], keep.name[back]


# ---- gulls following the ferry: three hand-drawn poses, never rotated; wings leave the body at its sides. k wing, l the wing's lit edge, b body, h head
GULL = {
    'up': ['k.......l', 'kk.....kl', '.kkhbbkk.'],
    'glide': ['kk.....kl', '.kkhbbkk.'],
    'down': ['.kkhbbkk.', 'kk.....kl'],
}
GULL_INK = dict(k=('vt_champlain_gull', 2.0), l=('vt_champlain_gull', 4.4), b=('vt_champlain_gull', 7.4), h=('vt_champlain_gull', 8.4))
WINGS = ('up', 'glide', 'down', 'glide')


def gull_at(g, p):
    """A gull wheeling once a loop round its own small ellipse, moving every second pose; its wings beat on their own count, offset per gull."""
    cx, cy, rx, ry, ph, beat_ph, flip = g
    q = (p // 2) * 2
    a = 2 * np.pi * (q / BEATS + ph)
    x, y = cx + rx * np.cos(a), cy + ry * np.sin(a)
    pose = WINGS[((p // 2) + beat_ph) % len(WINGS)]
    return int(round(x)), int(round(y)), pose, flip


def gulls(T, flock, p):
    for g in flock:
        x, y, pose, flip = gull_at(g, p)
        rows = GULL[pose]
        T.sprite(rows, x, y, GULL_INK, flip=flip)


# ---- the wake

def wake(T, F, dx, p, water, seed=91):
    """The ferry's wake behind its stern, laid on the panel from the stern's two corners at the waterline (the true wake runs off the panel toward us, so it is drawn as it reads): a V of foam,
    two soft broken lines opening back from the corners, and between them, just behind the stern, churned paler water fading out within a few rows. Everything is a smooth field (no thresholds
    on noise), so no squares form. The churn and the breaks run back from the stern on a cosine 6 px long that moves a sixteenth of it every second pose: once round a loop. dx: the ferry's
    slide, in columns."""
    ax, ay = F.screen(0.0, -F.B / 2, 0.0)
    bx, by = F.screen(0.0, F.B / 2, 0.0)
    ax, bx = ax + dx, bx + dx
    k = (p // 2) / 16.0
    # rows below the stern's waterline, between its corners
    t = np.clip((XX - ax) / (bx - ax), 0, 1)
    below = YY - (ay + (by - ay) * t)
    ok = water & (below > 0)
    run = 0.5 + 0.5 * np.cos(2 * np.pi * (below / 6.0 - k))
    inside = (XX > ax - 0.5 * below) & (XX < bx + 1.4 * below)
    c = np.exp(-below / 5.0) * inside * (0.7 + 0.3 * run)
    T.step = np.where(ok, np.clip(T.step + 1.8 * c, 0, 9.0), T.step)
    T.put(ok & (c > 0.6), 'vt_champlain_gull', whole(3.6 + 3.0 * c, 2))
    # the V: from each corner a soft line spreading back, broken along its length
    for (x0, y0, vx, vy), sd in (((ax, ay, -0.5, 1.0), 1), ((bx, by, 1.0, 0.42), 2)):
        n = np.hypot(vx, vy)
        vx, vy = vx / n, vy / n
        along = (XX - x0) * vx + (YY - y0) * vy
        off = np.abs(-(XX - x0) * vy + (YY - y0) * vx)
        line = np.clip(1 - off / (1.1 + 0.05 * along), 0, 1)
        brk = np.clip((vn(along / 4.0, 0 * along + sd, 1.0, seed + sd) - 0.15) / 0.35, 0, 1)
        r2 = 0.5 + 0.5 * np.cos(2 * np.pi * (along / 6.0 - k))
        a = line * brk * np.clip(1 - along / 30.0, 0, 1) * (0.7 + 0.3 * r2) * (along > 0.5)
        T.step = np.where(water & (a > 0.15), np.clip(T.step + 2.8 * a, 0, 9.0), T.step)
        T.put(water & (a > 0.5), 'vt_champlain_gull', whole(3.8 + 2.6 * a, 2))


# ---- the plan of each version (x, row)

PLAN = {
    True: dict(
        H=22, cam=(120.0, 19), ferry=(4.0, 30.0, 32.0), sun=(12, 17.5, 3.4),
        sky=[(0, 2.6), (6, 3.8), (12, 5.4), (18, 7.0), (22, 8.2)], glow=(12, 19, 15, 7, 1.4),
        puffs=[(46, 6, 9, 4.6), (36, 9, 6, 5.2), (7, 4, 6, 4.0)],
        ridges=[([(0, 14), (5, 12.5), (9, 14), (15, 16.5), (22, 18), (30, 15), (36, 13), (40, 10.5), (44, 12), (50, 13.5), (56, 10), (60, 11.5), (64, 12.5)], 5.6),
                ([(0, 17), (6, 16), (12, 18.5), (20, 19.5), (27, 17.5), (33, 16.5), (40, 18), (47, 15.5), (52, 17), (64, 15.5)], 4.0),
                ([(0, 20), (10, 20.5), (20, 21.2), (28, 20.5), (36, 21), (44, 19.8), (54, 20.5), (64, 19.5)], 2.4)],
        water=[(22, 6.6), (28, 5.0), (36, 4.0), (48, 2.9), (64, 2.2)], sunward=1.4,
        people=[(0.6, -3.5, 'front', (2.2, 0.8, 'vt_cloth_yellow', 3.6)), (0.6, -2.85, 'turn', (8.2, 6.6, 'vt_cloth_teal', 2.8)),
                (0.6, -0.95, 'front', (5.0, 2.4, 'vt_cloth_red', 3.2)), (0.6, 3.0, 'turn', (7.0, 3.6, 'vt_cloth_plum', 3.0)),
                (19.0, -3.75, 'back', (6.0, 1.6, 'vt_cloth_green', 3.6))],
        gulls=[(48, 39, 4, 2, 0.0, 0, False), (52, 30, 3, 1.5, 0.37, 1, False), (44, 26, 3, 1.2, 0.71, 2, True)],
        slide=2),
    False: dict(
        H=32, cam=(100.0, 30), ferry=(3.5, 34.0, 32.0), sun=(15, 26.0, 2.6),
        sky=[(0, 1.6), (8, 2.6), (18, 3.6), (25, 4.2), (32, 7.6)], glow=(15, 28, 10, 3, 1.2),
        puffs=[],
        ridges=[([(0, 21), (4, 19.5), (8, 22), (13, 25), (18, 27), (26, 27.5), (34, 26.5), (42, 26.5), (48, 24), (53, 21), (57, 19), (61, 21), (64, 20)], 5.6),
                ([(0, 25), (5, 24), (10, 27), (16, 28.5), (24, 29.5), (32, 28.5), (40, 29), (46, 27.5), (52, 25.5), (58, 26.5), (64, 24.5)], 4.0),
                ([(0, 30.5), (10, 31), (20, 31.5), (30, 30.8), (40, 31.2), (50, 30.6), (58, 31), (64, 30)], 2.4)],
        water=[(32, 6.8), (38, 5.6), (46, 4.6), (56, 3.6), (64, 2.8)], sunward=1.4,
        people=[(0.6, -3.5, 'front', (2.2, 0.8, 'vt_cloth_yellow', 3.6)), (0.6, -2.85, 'turn', (8.2, 6.6, 'vt_cloth_teal', 2.8)),
                (0.6, -0.95, 'front', (5.0, 2.4, 'vt_cloth_red', 3.2)), (0.6, 3.0, 'turn', (7.0, 3.6, 'vt_cloth_plum', 3.0))],
        gulls=[(46, 42, 3, 1.5, 0.0, 0, False), (56, 36, 2, 0.8, 0.45, 2, True)],
        slide=1),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        cam = Camera(*P['cam'])
        F = Ferry(cam, *P['ferry'])
        sky(T, P['sky'], glow=P['glow'])
        drifts(T, P['puffs'])
        sun(T, *P['sun'], below=P['H'])
        ridges(T, P['ridges'], P['H'])
        water = lake(T, P)
        bars = glitter_bars(P)
        # the ferry, laid on its own: what it covers and its tones, to be slid over the lake
        S = Tones()
        on = paint_ferry(S, F)
        rail = rails(S, F)
        mast(S, F)
        passengers(S, F, P['people'], rail)
        uncross(S, keep=~(S.step >= 0))
        T.F, T.water, T.bars, T.ship = F, water, bars, S
        T.ship_on = S.step >= 0
        T.hull_on = on
        _STILL[art] = T
    return _STILL[art]


def slide_at(p, P):
    """How far the ferry has slid forward (to the left, columns) at pose p: still, then a slow surge forward by `slide` columns in half steps, a hold, an easing back, quiet before the loop's end."""
    n = P['slide']
    t = np.interp(p, [0, 5, 13, 18, 26, BEATS], [0, 0, n, n, 0, 0])
    return round(t * 2) / 2


def shifted(S, dx):
    """The ferry's layer moved dx whole columns."""
    out = S.copy()
    out.step = np.roll(S.step, dx, 1)
    out.name = np.roll(S.name, dx, 1)
    if dx < 0:
        out.step[:, dx:] = -1
    elif dx > 0:
        out.step[:, :dx] = -1
    return out


def scene(art, p, dx):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    S = shifted(T0.ship, dx)
    cover = S.step >= 0
    wake(T, T0.F, dx, p, T0.water & ~cover)
    glitter(T, T0.bars, p, P['H'], cover)
    # the hull's broken reflection, two rows under its waterline, darker
    low = np.roll(cover, 1, 0) & ~cover & T0.water
    low2 = np.roll(low, 1, 0) & ~cover & T0.water & (vn(XX, YY, 2.0, 4) > 0.4)
    T.step = np.where(low, np.maximum(0.6, T.step - 2.4), T.step)
    T.step = np.where(low2, np.maximum(0.6, T.step - 1.4), T.step)
    for i, nm in enumerate(S.names):
        on = cover & (S.name == i)
        T.put(on, nm, S.step)
    # break any small plus the foam and glitter leave on the open water
    uncross(T, keep=~(T0.water & ~cover))
    gulls(T, P['gulls'], p)
    return T


def uncross_rgb(im, keep, lum=12, rounds=4):
    """uncross for a finished picture (a half-step blend has no tones): a small plus's left arm takes the colour of the corner above it; keep: pixels never changed."""
    for _ in range(rounds):
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if not keep[y + 1, x]]
        if not hits:
            return im
        for y, x in hits:
            im[y + 1, x] = im[y, x]
    return im


def frame_at(p, art):
    """A pose's picture; while the ferry is half way between two columns, the mean of the two."""
    P = PLAN[art]
    s = slide_at(p, P)
    out = []
    for dx in sorted({int(np.floor(s)), int(np.ceil(s))}):
        im = np.zeros((N, N, 3))
        scene(art, p, -dx).lay(im)
        out.append(im)
    if len(out) == 1:
        return out[0]
    return uncross_rgb(sum(out) / 2, keep=~still(art).water)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 43)) >= 4.55
    skies = {'champlain sunset': [(y, pk.shade('vt_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
