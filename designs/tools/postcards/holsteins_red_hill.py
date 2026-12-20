"""holsteins-red-hill: black and white cows graze a bright green hill under a wall of red maples, a round barn, a farm dog on duty; Vermont, on a 64x64 LED panel.

The picture. A clear October afternoon, the sun low on the left and a little behind us. From the foot of a pasture we look up a long even slope of bright green grass to its crest, where a
red round barn stands on its fieldstone footing: a broad drum of boards, a white band under the eave and a ring of small dark windows, a grey cone of roofing with a small white cupola, its big
doors on the sunny side with one leaf slid half open. Behind the crest rises a wall of red maples, scarlet and orange with a few dark spruce, under a clear blue sky; a near orange maple
frames the left. Holsteins graze up the slope at unlike distances, sizes and gaps, heads down in the grass, each with her own black patches; their long blue shadows run away to the right
over the green, and the near grass lies in the ragged shadow of trees behind us. In front, a brown farm dog with a white collar stands on watch, tail up.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The herd grazes. The dog trots left across the front of it to the cow that grazes apart, the nearest one, and
turns to face her; she lifts her head and backs a step away from him toward the herd, and stands watching while he trots home and turns to face the herd again. Then she lowers her head and,
grazing, steps forward to where she was. A few leaves fall from the near maple all the while.

The face. The sky holds the clock; the barn, small and far, keeps its cupola below the date, the maples rise only at the edges, and the animals graze below row 28.

Scale. One pinhole camera per version, the eye 1.7 m over the grass. A Holstein is 2.4 m long (2.64 m with her head down) and about 1.5 m at the shoulder, the dog about 0.5 m at the shoulder (0.7 m to his ear tips) and
1.2 m from nose to tail; each stands at the distance where its sprite has that size, on the grass traced there, so only distance changes it. Art: the stray cow 13.7 m away at 6.4 px a metre,
the herd at 16.6, 21.1 and 25.8 m (5.3, 4.2 and 3.4 px a metre), the dog 10.6 m (8.3 px a metre); the barn (20 m across, walls 9 m, cone 9.6 m) 92 m up the slope at 0.96 px a metre.
Face: the same sprites at 11.5 to 21.7 m and the dog at 8.9 m; the barn 125 m away at 0.59 px a metre.

Ramps: the series' vt_* ramps and text pairs, copied from covered_bridge_brook.py on vermont-a, with its helpers `Tones`, `poly`, `curve`, `uncross`, `vn`, `whole`, `colours`, `beat`,
`sky`, `far_hills`, `hill` and `hill_crowns`, `spire`, `maple`, `spruce`, `litter`. New here: `Camera` and `Hill` (the pasture traced pixel by pixel as a height field), `Barn` (a round barn
traced from its measures, with `blocked` for its shadow), `lit_sprite` and `place` (sprites lit by the low sun, each with its long shadow laid along the ground away from the sun),
`shade`, `drop`, `grass`, `leaves` (falling), the `COWS` and `DOG` sprites and the story in `stray_at` and `dog_at`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'holsteins-red-hill'
FRAMES, SPEED = 48, 200
META = {"title": "Cows on the Hill", "category": "nature",
        "description": "Black and white cows graze a bright green Vermont hill in low October sun under a wall of red maples, a round barn on the rise and a farm dog on duty. "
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




def sky(T, stops, ramp='vt_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_hills(T, ridges, foot):
    """Far rounded hills in haze, each a skyline of (x, row) points and a step: the farthest palest; each ridge darkens a little toward its foot and carries a faint warm wash of autumn."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        dd = YY - top
        wash = vn(XX / 3.0, YY / 1.5, 1.0, 34 + i) > 0.62
        T.put(on, 'vt_haze', whole(step - 0.08 * dd + 0.5 * wash, 4))


CROWN_RAMP = ('vt_scarlet', 'vt_orange', 'vt_butter')


def hill_crowns(skyline, foot, seed=11, cell=(4.2, 3.0), mix=(0.18, 0.22, 0.42)):
    """The crowns of a maple hillside, as (x, row, radius, kind), on a staggered grid jittered by hash, from just under the skyline down to its foot; kind 0 scarlet, 1 orange, 2 butter, 3 spruce. No two butter crowns touch."""
    out = []
    cw, ch = cell
    row = 0
    y = float(min(p[1] for p in skyline)) - 1
    while y < foot + 1:
        off = (row % 2) * cw / 2
        x = -2.0 + off
        while x < N + 2:
            jx = (float(_hash(x, y, seed)) - 0.5) * cw * 0.7
            jy = (float(_hash(x, y, seed + 1)) - 0.5) * ch * 0.6
            cx, cy = x + jx, y + jy
            top = float(curve(skyline, np.array([cx]))[0])
            if top + 1.0 <= cy <= foot + 0.5:
                h = float(_hash(cx, cy, seed + 2))
                low = (cy - top) / max(1.0, foot - top)
                kind = 3 if h < mix[0] * (1 - low) ** 2 else 2 if h < mix[1] else 1 if h < mix[2] + 0.08 * low else 0
                r = 1.7 + 1.0 * float(_hash(cx, cy, seed + 3)) + 0.5 * low
                out.append((cx, cy, r, kind))
            x += cw
        y += ch
        row += 1
    # butter crowns stand alone: one touching an earlier butter crown turns orange, so the gold lies in separate clusters and never joins into a stroke that reads as a letter
    for i, (cx, cy, r, kind) in enumerate(out):
        if kind == 2 and any(k == 2 and np.hypot(cx - x2, cy - y2) < 1.15 * (r + r2) for x2, y2, r2, k in out[:i]):
            out[i] = (cx, cy, r, 1)
    return out


def hill(T, skyline, foot, seed=11, haze=0.0, cell=(4.2, 3.0), mix=(0.18, 0.22, 0.42)):
    """A hillside of maples behind the bridge, from its skyline of (x, row) points down to row `foot`. Under all, crimson shade; over it each crown a dome a little wider than tall, lit at its upper
    left (the low sun is behind us on the left), shaded at its lower right, its edge knobbed; spruce spires stand narrow and dark among them. haze lifts the far top toward the sky."""
    line = curve(skyline, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    up = np.clip((foot - YY) / max(1.0, foot - float(np.min(line))), 0, 1)
    T.put(on, 'vt_scarlet', whole(1.4 + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 9) + haze * up, 2))
    crowns = hill_crowns(skyline, foot, seed, cell, mix)
    # butter crowns last and whole: cut by the crowns below them they leave thin slanting slivers of gold that read as strokes of a letter
    for cx, cy, r, kind in [c for c in crowns if c[3] != 2] + [c for c in crowns if c[3] == 2]:
        hz = haze * float(np.clip((foot - cy) / 20.0, 0, 1))
        if kind == 3:
            spire(T, cx, cy + r, 2 * r + 2.5, on, hz)
            continue
        u, v = (XX - cx) / (r * 1.15), (YY - cy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        here = (d < 1) & on
        lit = np.hypot(u + 0.45, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2)
        tone = tone + hz + 0.4 * (float(_hash(cx, cy, seed + 5)) - 0.5)
        T.put(here, CROWN_RAMP[kind], whole(tone - (0.6 if kind == 2 else 0.0), 2))
    return on


def spire(T, x, foot, tall, inside=None, haze=0.0):
    """A spruce spire: a narrow dark cone `tall` rows high, its foot on row `foot`, one column at the tip widening to three, a lit column on its left (toward the sun), ragged tiers."""
    x = int(round(x))
    top = foot - tall
    for y in range(int(np.ceil(top)), int(foot) + 1):
        k = (y - top) / max(1.0, tall)
        w = 0 if k < 0.25 else 1 if k < 0.75 or (y % 2) else 2
        for dx in range(-w, w + 1):
            if inside is None or (0 <= y < N and 0 <= x + dx < N and inside[y, x + dx]):
                T.dot(x + dx, y, 'vt_spruce', (3.2 if dx < 0 else 1.4 if dx > 0 else 2.4) + haze)


def maple(T, trunk, billows, ramp, seed=0, shadow_side=1):
    """A near maple: a trunk (a list of (x0, y0, x1, y1, width) limbs) under a crown of overlapping billows (x, row, radius). The crown's body is laid dark first, then every billow lit on its
    upper left, toward the sun, so the crown reads as one mass and not as separate clumps; a few gaps of sky are left near its edge."""
    for x0, y0, x1, y1, wdt in trunk:
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n):
            t = i / max(1, n - 1)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for dx in range(int(-wdt // 2), int(wdt - wdt // 2)):
                lit = dx == int(-wdt // 2)
                T.dot(x + dx, y, 'vt_bark', 4.4 if lit else 1.6)
    body = np.zeros((N, N), bool)
    for x, y, r in billows:
        body |= np.hypot((XX - x) / 1.1, YY - y) < r * 0.9
    T.put(body, ramp, whole(1.6 + 0.8 * vn(XX, YY, 2.0, seed), 2))
    for i, (x, y, r) in enumerate(billows):
        u, v = (XX - x) / (r * 1.1), (YY - y) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.12 * np.sin(5 * turn + 1.7 * i + seed) - 0.07 * np.sin(9 * turn + i)
        lit = np.hypot(u + 0.5, v + 0.55)
        tone = np.select([lit < 0.5, lit < 0.9, lit < 1.3], [7.2, 5.8, 4.4], 2.8)
        T.put(d < 1, ramp, whole(tone + 0.5 * (float(_hash(x, y, seed + 7)) - 0.5), 2))


def spruce(T, x, foot, tall, seed=0):
    """A near spruce: a dark spire with drooping tiers stepping out and back, a lit edge on the left toward the sun, a few rows of bare trunk at its foot."""
    top = foot - tall
    for y in range(int(top), int(foot) + 1):
        k = (y - top) / tall
        if k > 0.94:
            T.dot(x, y, 'vt_bark', 1.4)
            continue
        w = 0.6 + 3.2 * k * (0.75 + 0.5 * ((y + seed) % 3 == 0))
        for dx in range(-int(w), int(w) + 1):
            edge = dx == -int(w)
            T.dot(x + dx, y, 'vt_spruce', 3.6 if edge and dx < 0 else 1.0 if dx > 0 else 2.0)


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on



LEAF_INK = (('vt_scarlet', 6.0, 4.0), ('vt_orange', 6.4, 4.2), ('vt_butter', 6.4, 4.4))


def litter(T, region, spots, seed=81):
    """Fallen leaves on the grass: small clumps of two or three pixels of scarlet, orange and butter at hand-laid spots (x, row, count), each leaf on its own hashed place near the spot."""
    for i, (x, y, n) in enumerate(spots):
        for j in range(n):
            lx = int(round(x + 4 * (float(_hash(i, j, seed)) - 0.5)))
            ly = int(round(y + 2 * (float(_hash(i, j, seed + 1)) - 0.5)))
            ramp, lit, dark = LEAF_INK[(i + j) % 3]
            for dx, st in ((0, lit - 0.6), (1, dark)):
                if 0 <= lx + dx < N and 0 <= ly < N and region[ly, lx + dx]:
                    T.dot(lx + dx, ly, ramp, st)



# ---- the light: a clear low October sun on the left and a little behind us, 20 degrees up, so the cows' flanks and the barn's front take it and the shadows run long to the right and away

SUN = np.array([-0.82, 0.36, -0.46])
SUN = SUN / np.linalg.norm(SUN)
GO = np.array([-SUN[0], -SUN[2]]) / np.hypot(SUN[0], SUN[2])        # the way shadows run over the ground (x, depth)
LONG = np.hypot(SUN[0], SUN[2]) / SUN[1]                              # metres of shadow for each metre of height


# ---- the camera and the hill, traced pixel by pixel from measures in metres

class Camera:
    """A pinhole at the origin looking along +z, y up; f: px per metre at 1 m; the horizon on row H; the eye EYE m above the grass at our feet."""
    EYE = 1.7

    def __init__(self, f, H, cx=31.5):
        self.f, self.H, self.cx = f, H, cx
        self.D = np.stack([(XX - cx) / f, -(YY - H) / f, np.ones_like(XX)], -1)

    def screen(self, x, y, z):
        """(column, row) of a world point; y is height above the grass at our feet."""
        return self.cx + self.f * x / z, self.H - self.f * (y - self.EYE) / z


class Hill:
    """The pasture: level at our feet, then one long even slope rising s m a metre away from us to a crest at depth zc, a little higher toward the right, with low rolls across it; beyond
    the crest it falls away behind the maples."""

    def __init__(self, z0, zc, s, tilt, rolls):
        self.z0, self.zc, self.s, self.tilt, self.rolls = z0, zc, s, tilt, rolls

    def e(self, x, z):
        k = np.clip(z, self.z0, self.zc) - self.z0
        up = (self.s + self.tilt * x / 100.0) * k + 3.2 * np.sin(x / 17.0 + 1.0) * k / (self.zc - self.z0)
        roll = sum(a * np.sin(x / wx + z / wz + ph) for a, wx, wz, ph in self.rolls) * np.clip((z - self.z0) / 8.0, 0, 1)
        return up + roll - 0.35 * np.maximum(z - self.zc, 0)

    def normal(self, x, z):
        d = 0.05
        gx = (self.e(x + d, z) - self.e(x - d, z)) / (2 * d)
        gz = (self.e(x, z + d) - self.e(x, z - d)) / (2 * d)
        n = np.stack([-gx, np.ones_like(gx), -gz], -1)
        return n / np.linalg.norm(n, axis=-1, keepdims=True)

    def trace(self, cam, far=400.0):
        """For every pixel the depth z (and x) where its ray first meets the grass, or inf; marched along the ray and refined by halving."""
        D = cam.D
        ts = np.geomspace(1.0, far, 900)
        x = ts[:, None, None] * D[None, ..., 0]
        y = cam.EYE + ts[:, None, None] * D[None, ..., 1]
        under = y <= self.e(x, np.broadcast_to(ts[:, None, None], x.shape))
        hit = under.any(0)
        i = np.argmax(under, 0)
        lo = np.where(i > 0, ts[np.maximum(i - 1, 0)], ts[0])
        hi = ts[i]
        for _ in range(24):
            mid = (lo + hi) / 2
            below = cam.EYE + mid * D[..., 1] <= self.e(mid * D[..., 0], mid)
            hi, lo = np.where(below, mid, hi), np.where(below, lo, mid)
        z = np.where(hit, hi, np.inf)
        return z, np.where(hit, z * D[..., 0], 0.0)

    def foot(self, cam, x, z):
        """(column, row) of the grass at a world (x, z)."""
        return cam.screen(x, float(self.e(np.array(x), np.array(z))), z)


# ---- the round barn: a drum of red boards on a fieldstone footing, a white band under the eave, a shallow cone of grey roofing, a small white cupola with its own cap; big doors on its
# sunny side, one slid half open, and a ring of small dark windows under the eave

class Barn:
    R, Hw, Rr, eave, foot = 10.0, 9.0, 9.6, 0.4, 0.7     # radius, wall height, roof rise, eave overhang, fieldstone footing
    CUP = (1.6, 2.0, 1.2)                                # cupola: radius, wall height, cap rise
    DOOR = (-0.42, 0.24, 4.8)                            # doors: middle angle (radians from facing us, left negative), half width (radians), height in metres
    WIN = (6.2, 7.4, 20)                                 # windows: from h, to h, how many round the drum

    def __init__(self, cam, hill, x, z):
        self.cam, self.x, self.z = cam, x, z
        self.base = float(hill.e(np.array(x), np.array(z - self.R)))      # its footing level with the grass in front, set into the slope behind
        self.trace()

    def inside(self, X, Y, Z):
        """Is a world point inside the barn's solid?"""
        h = Y - self.base
        r = np.hypot(X - self.x, Z - self.z)
        Re = self.R + self.eave
        wall = (r <= self.R) & (h >= -2.0) & (h <= self.Hw)
        roof = (h > self.Hw - 0.25) & (h <= self.Hw + self.Rr) & (r <= Re * (1 - (h - self.Hw) / self.Rr))
        cr, ch, cc = self.CUP
        top = self.Hw + self.Rr * (1 - cr / Re)
        cup = (r <= cr) & (h > top - 0.5) & (h <= top + ch)
        cap = (h > top + ch) & (h <= top + ch + cc) & (r <= (cr + 0.35) * (1 - (h - top - ch) / cc))
        return wall | roof | cup | cap

    def trace(self):
        """March every ray through the barn's solid and keep the first point inside: its part, height, angle round the drum and depth."""
        D = self.cam.D
        t = np.full((N, N), np.inf)
        ts = np.arange(self.z - self.R - 3, self.z + 2, 0.03)
        found = np.zeros((N, N), bool)
        for s in ts:
            X, Y, Z = s * D[..., 0], self.cam.EYE + s * D[..., 1], s * np.ones((N, N))
            new = ~found & self.inside(X, Y, Z)
            t[new] = s
            found |= new
        self.t = t
        tt = np.where(found, t, 0.0)
        X, Y, Z = tt * D[..., 0], self.cam.EYE + tt * D[..., 1], tt
        self.h = np.where(found, Y - self.base, 0)
        self.a = np.arctan2(X - self.x, -(Z - self.z))          # 0 facing us, negative to the left
        r = np.hypot(X - self.x, Z - self.z)
        cr, ch, cc = self.CUP
        top = self.Hw + self.Rr * (1 - cr / (self.R + self.eave))
        part = np.full((N, N), 'roof', dtype=object)
        part[found & (self.h <= self.Hw - 0.25) & (r >= self.R - 0.2)] = 'wall'
        part[found & (self.h > top - 0.5) & (self.h <= top + ch) & (r <= cr + 0.05)] = 'cupola'
        part[found & (self.h > top + ch)] = 'cap'
        part[~found] = ''
        self.part, self.found = part, found

    def blocked(self, X, Y, Z):
        """Does the barn stand between a world point and the sun?"""
        hit = np.zeros(np.shape(X), bool)
        for k in np.arange(0.4, 60.0, 0.35):
            hit |= self.inside(X + SUN[0] * k, Y + SUN[1] * k, Z + SUN[2] * k)
        return hit

    def paint(self, T, seed=5):
        m, h, a = self.part, self.h, self.a
        n = np.stack([np.sin(a), np.zeros_like(a), -np.cos(a)], -1)
        lam = np.clip(n @ SUN, 0, 1)
        wall = m == 'wall'
        # boards: each a hair lighter or darker, by its place round the drum
        board = _hash(np.floor(a / 0.075), 0 * a, seed) - 0.5
        tone = 3.0 + 4.2 * lam ** 0.8 + 0.35 * board
        T.put(wall, 'vt_barn_red', whole(tone, 2))
        # the fieldstone footing, and the white band under the eave, both following the light
        T.put(wall & (h < self.foot), 'vt_granite', whole(2.0 + 3.6 * lam + 0.8 * (_hash(np.floor(a / 0.09), np.floor(h / 0.5), seed + 1) - 0.5), 2))
        T.put(wall & (h > self.Hw - 1.15), 'vt_white', whole(3.6 + 4.6 * lam, 2))
        # the doors: a pair of closed leaves a step darker than the wall, framed in white laid by pixel, one column at each side and the row over them, so the frame is the same
        # on both sides and no white mark stands alone beside the opening
        da, dw, dh = self.DOOR
        door = wall & (np.abs(a - da) <= dw) & (h >= self.foot) & (h <= dh)
        T.put(door, 'vt_barn_red', whole(tone - 1.6, 2))
        ys, xs = np.nonzero(door)
        if len(xs):
            x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
            frame = np.zeros((N, N), bool)
            frame[y0:y1 + 1, [x0, x1]] = True
            frame[y0, x0:x1 + 1] = True
            T.put(frame & wall, 'vt_white', whole(np.full((N, N), 3.6 + 3.0 * float(lam[door].mean())), 2))
        # windows: small dark panes round the drum under the eave, each one pixel laid at its projected middle, evenly round the drum, dropped where it would come within
        # 3 columns of the last one (toward the drum's sides) or onto the door's frame
        lo, hi, k = self.WIN
        if self.cam.f / self.z >= 0.8:          # too small to draw on the face: they would come and go as single pixels
            last = None
            for i in range(k):
                ang = -np.pi + (i + 0.5) * 2 * np.pi / k
                if abs(ang) > 1.35:
                    continue
                X, Y, Z = self.x + self.R * np.sin(ang), self.base + (lo + hi) / 2, self.z - self.R * np.cos(ang)
                c, r = self.cam.screen(X, Y, Z)
                c, r = int(round(c)), int(round(r))
                if 0 <= c < N and 0 <= r < N and wall[r, c] and (last is None or c - last >= 3):
                    T.dot(c, r, 'vt_cellar', 1.6)
                    last = c
        # the roof: a cone, lit on the left and dark on the right, its lower edge a dark eave line
        roof = m == 'roof'
        rn = np.stack([np.sin(a) * 0.68, np.full_like(a, 0.73), -np.cos(a) * 0.68], -1)
        rl = np.clip(rn @ SUN, 0, 1)
        T.put(roof, 'vt_slate', whole(3.4 + 4.4 * rl + 0.3 * (_hash(np.floor(a / 0.1), np.floor(h / 0.6), seed + 2) - 0.5), 2))
        T.put(roof & (h <= self.Hw + 0.25), 'vt_slate', whole(2.6 + 2.0 * rl, 2))
        T.put(m == 'cupola', 'vt_white', whole(3.6 + 4.6 * lam, 2))
        T.put(m == 'cap', 'vt_slate', whole(3.0 + 4.4 * rl, 2))
        return self.found


# ---- the animals: fixed hand-drawn sprites. Cows: K black, W white, P pink (muzzle, udder), H hoof, and k, w the far legs; the dog: B coat, D its dark saddle, C white chest, L legs,
# E ears, N nose, T tail. Drawn facing left; flipped to face right, then lit: the sun is always on the left

# the stray cow, 17 px: her head and neck (4 columns), body (13) and legs, put together for each pose
BIG_BODY = ['KKKWWKKKKWKK.',
            'KKKWWWKKKKWWK',
            'KWWWWWWKKKWWK',
            'WWWWWWWKKWWWK',
            'WWWWWWWWWWWW.']
BIG_HEAD = {'graze': ['....', '...K', '..KK', '.KKK', 'KKK.', 'KKK.', 'KKP.', '.PP.', '....'],
            'up': ['.KK.', 'KKKK', 'PKK.', '..KK', '...W', '....', '....', '....', '....']}
BIG_LEGS = {'stand': ['W.w.....wPW.K',
                      'W.w.....w.W.K',
                      'W.w.....w.W..',
                      'H.H.....H.H..'],
            'step': ['Ww......wPW.K',
                     'W.w....w..W.K',
                     'W..w..w....W.',
                     'H..H..H....H.']}


def _big(head, legs):
    return [BIG_HEAD[head][j] + (BIG_BODY + BIG_LEGS[legs])[j] for j in range(9)]


COWS = {
    'big': _big('graze', 'stand'),            # grazing, head down in the grass
    'big_up': _big('up', 'stand'),            # her head up, looking
    'big_step': _big('up', 'step'),           # mid-stride, head up
    'big_graze': _big('graze', 'step'),       # mid-stride, grazing
    # 14 px, mostly black, grazing with her head a little higher
    'mid': ['...KKKKKKWKKK.',
            '..KKKKKWWWKKKK',
            '.KKKKWWWKKKKWK',
            'KKKKKKWWWKKWWK',
            'KK.WWWWWWWWWW.',
            'KP.W.w....wPW.',
            '.P.W.w....w.W.',
            '...H.H....H.H.'],
    # 11 px, white with two black blobs
    'small': ['..WWKKKWWK.',
              '.KWWKKKKWKK',
              'KKWWWKKWWWK',
              'KK.WWWWWWW.',
              'KP.W.w..wW.',
              '.P.W.w..wW.',
              '...H.H..HH.'],
    # 9 px, black in front and white behind
    'tiny': ['.KKKKWWK.',
             'KKKKWWWWK',
             'KKWWWWWW.',
             'P.Kw..wW.',
             '..H...H..'],
}
COW_STEP = dict(K=('vt_cow', 0.8), W=('vt_cow', 8.8), P=('vt_skin', 7.6), H=('vt_cow', 0.3), k=('vt_cow', 0.5), w=('vt_cow', 5.8))

DOG = {
    'stand': ['.EE.....T.',
              'BBBB....TT',
              'NBBCDDDDT.',
              '..CCBBBBB.',
              '...L.L.LL.',
              '...L.L.L.L'],
    'trot1': ['.EE.....T.',
              'BBBB....TT',
              'NBBCDDDDT.',
              '..CCBBBBB.',
              '..L..L.L..',
              '.L....L..L'],
    'trot2': ['.EE.....T.',
              'BBBB....TT',
              'NBBCDDDDT.',
              '..CCBBBBB.',
              '...LL..LL.',
              '...L....L.'],
}
DOG_STEP = dict(B=('vt_hair', 4.0), D=('vt_hair', 1.4), C=('vt_white', 7.0), L=('vt_hair', 5.4), E=('vt_hair', 1.8), N=('vt_hair', 0.4), T=('vt_hair', 4.6))
DOG_LONG = 1.2          # metres from nose to tail across the dog's sprite


def lit_sprite(rows, flip, inks, top=1.2, sun=0.8, belly=-1.0):
    """A sprite as a list of (column, row from its top, ramp, step), flipped to face right if asked, then lit by the low sun on the left: pixels open to the sky a step brighter, those open to
    the left brighter still, those over a gap (the belly) darker."""
    rows = [r[::-1] for r in rows] if flip else rows
    hgt, wid = len(rows), max(len(r) for r in rows)
    on = lambda i, j: 0 <= j < hgt and 0 <= i < len(rows[j]) and rows[j][i] in inks
    out = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in inks:
                continue
            ramp, st = inks[ch]
            if ch.isupper() and ch not in 'HN':
                if not on(i, j - 1):
                    st += top
                if not on(i - 1, j):
                    st += sun
                if on(i, j - 1) and not on(i, j + 1) and j < hgt - 1:
                    st += belly
            out.append((i, j, ramp, st))
    return out, wid, hgt


def place(T, cam, hill, x, z, rows, flip, inks, shadow=None):
    """Lay a sprite standing on the grass at world (x, z): its middle column over x, its last row on the grass's row; and its long shadow, each pixel laid along the ground away from the sun."""
    px, wid, hgt = lit_sprite(rows, flip, inks)
    cx, row = hill.foot(cam, x, z)
    x0, foot = int(round(cx - wid / 2)), int(round(row))
    per = cam.f / z
    if shadow is not None:
        e0 = float(hill.e(np.array(x), np.array(z)))
        for i, j, ramp, st in px:
            up = (hgt - 1 - j + 0.5) / per
            for sx in (0.25, 0.75):
                for sy in (0.0, 0.5):
                    wx = x + (i + sx - wid / 2) / per
                    k = (up + sy / per) * LONG
                    gx, gz = wx + GO[0] * k, z + GO[1] * k
                    ge = float(hill.e(np.array(gx), np.array(gz)))
                    c, r = cam.screen(gx, ge, gz)
                    c, r = int(np.floor(c)), int(round(r))
                    if 0 <= c < N and 0 <= r < N and abs(ge - e0) < 3:
                        shadow[r, c] = True
    for i, j, ramp, st in px:
        T.dot(x0 + i, foot - hgt + 1 + j, ramp, st)
    return x0, foot


# ---- the plan of each version: measures in metres, shapes laid by hand (x, row). Each cow stands where her sprite's length is 2.64 m (2.4 m of body and her head) at that
# distance, the dog where his 10 columns are 1.2 m, so all keep one scale and only distance changes their size

PLAN = {
    True: dict(
        cam=(88.0, 46), hill=(8.0, 110.0, 0.27, 0.06, [(0.25, 11.0, 9.0, 0.4), (0.15, 6.0, 17.0, 2.1)]),
        sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
        far=[([(0, 15), (14, 13), (26, 16), (40, 17), (64, 16)], 6.4)],
        wall=dict(skyline=[(0, 12), (8, 9), (16, 8), (24, 9), (32, 7), (40, 5), (48, 6), (56, 4), (64, 5)], foot=31, haze=1.2, mix=(0.10, 0.0, 0.24)),
        spruces=[(33, 26, 14, 1), (62, 26, 16, 2)],
        barn=(13.0, 92.0),
        cows=[('big', 15.0, False), ('mid', 45.0, False), ('small', 31.0, True), ('tiny', 58.0, True)],
        stray=0, dog=dict(home=54.0, reach=9.0),
        maples=[dict(trunk=[(2, 46, 2, 24, 2), (2, 30, 6, 22, 1)], billows=[(2, 6, 5), (7, 12, 4), (1, 16, 4), (9, 4, 4), (5, 19, 3), (11, 8, 3), (3, 0, 5), (13, 1, 3)], ramp='vt_orange', seed=4)],
        shade=([(0, 59), (16, 61), (32, 63), (48, 62), (64, 60)], [(0, 58, 32, 54, 1.6), (0, 53, 15, 50.5, 1.1)]),
        litter=[(8, 54, 2), (40, 57, 1)],
        lanes=[(7, 16, (0.4, 2), 30, 0), (12, 21, (-0.3, 2), 22, 11), (3, 24, (0.5, 2), 34, 21)]),
    False: dict(
        cam=(74.0, 52), hill=(5.0, 140.0, 0.214, 0.06, [(0.25, 11.0, 9.0, 0.4), (0.15, 6.0, 17.0, 2.1)]),
        sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
        far=[([(0, 32), (20, 31), (40, 33), (64, 32)], 6.6)],
        wall=dict(skyline=[(0, 14), (6, 20), (11, 28), (20, 30), (32, 31), (44, 30), (52, 28), (57, 20), (64, 14)], foot=40, haze=1.0, mix=(0.10, 0.0, 0.24)),
        spruces=[(41, 38, 9, 1)],
        barn=(19.0, 125.0),
        cows=[('big', 14.0, False), ('mid', 44.0, False), ('small', 30.0, True), ('tiny', 56.0, True)],
        stray=0, dog=dict(home=53.0, reach=10.0),
        maples=[dict(trunk=[(3, 58, 3, 36, 2)], billows=[(3, 20, 4), (6, 26, 4), (1, 30, 4), (5, 34, 3), (2, 14, 4), (7, 38, 3)], ramp='vt_orange', seed=4),
                dict(trunk=[(61, 56, 61, 36, 2)], billows=[(60, 14, 5), (57, 20, 4), (62, 22, 4), (59, 28, 4), (63, 32, 3), (61, 8, 4), (56, 32, 3)], ramp='vt_scarlet', seed=2)],
        shade=([(0, 62), (16, 63), (32, 64), (48, 64), (64, 63)], [(0, 61, 30, 58.5, 1.2)]),
        litter=[(12, 61, 2)],
        lanes=[(2, 30, (1, 2), 26, 0), (6, 34, (1, 2), 24, 13)]),
}


def cow_world(cam, kind, col):
    """World (x, z) of a cow whose sprite is centred on column col: at the distance where her sprite is 2.64 m long."""
    z = cam.f * 2.64 / len(COWS[kind][0])
    return (col - cam.cx) * z / cam.f, z


def dog_world(cam, col):
    z = cam.f * DOG_LONG / len(DOG['stand'][0])
    return (col - cam.cx) * z / cam.f, z


def shade(edge, tongues, seed=71):
    """The long blue shadow of trees behind us on the left, over the near grass: everything below a ragged edge (hand-laid (x, row) points broken into the lobes of the crowns that throw it),
    and long tongues (x0, row0, x1, row1, half width) rising to the right where trunks' shadows reach up the slope away from the sun. Returns the mask."""
    line = curve(edge, XX) + 1.4 * (vn(XX / 3.0, 0 * XX, 1.0, seed) - 0.5) - 1.2 * np.abs(np.sin(XX / 3.1 + 0.7))
    on = YY >= np.round(line)
    for x0, y0, x1, y1, hw in tongues:
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0))
        on |= d <= hw * (1 - 0.6 * t) * (0.8 + 0.4 * vn(XX / 2.0, YY, 1.0, seed + 3))
    return on


def drop(T, on):
    """Each material under a shadow drops along its own ramp into its blue shade."""
    for nm, k in {'vt_pasture': 3.2, 'vt_scarlet': 1.6, 'vt_orange': 1.6, 'vt_butter': 1.6, 'vt_bark': 1.0, 'vt_granite': 2.0}.items():
        if nm in T.names:
            here = on & (T.name == T.index(nm))
            T.step = np.where(here, np.maximum(0.4, T.step - k), T.step)


def grass(T, hill, cam, z, x, seed=19):
    """The pasture in the low sun: each swell lit by how it faces the sun, paler with distance as the haze comes in, grazed in faint patches."""
    ground = np.isfinite(z) & (z <= hill.zc + 3)
    zz = np.where(ground, z, 50.0)
    n = hill.normal(x, zz)
    lam = np.clip(n @ SUN, 0, 1)
    far = np.clip((zz - 10) / 80, 0, 1)
    tone = 3.0 + 6.0 * lam + 0.4 * far + 0.5 * (vn(XX / 2.5, YY / 1.5, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 1.2, YY / 1.2, 1.0, seed + 1) > 0.7)
    T.put(ground, 'vt_pasture', whole(tone, 2))
    return ground


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        cam = Camera(*P['cam'])
        hl = Hill(*P['hill'])
        z, x = hl.trace(cam)
        sky(T, P['sky'])
        far_hills(T, P['far'], P['wall']['foot'])
        hill(T, **P['wall'])
        for sx, foot, tall, seed in P['spruces']:
            spruce(T, sx, foot, tall, seed)
        ground = grass(T, hl, cam, z, x)
        B = Barn(cam, hl, *P['barn'])
        B.found &= B.t < np.where(ground, z, np.inf)
        B.part[~B.found] = ''
        # the shadows on the grass: the barn's, the trees' off the panel to the left, and the herd's
        gz = np.where(ground, z, 50.0)
        gy = hl.e(x, gz)
        shadow = ground & B.blocked(x, gy, gz)
        shadow |= ground & shade(*P['shade'])
        herd = np.zeros((N, N), bool)
        for j, (kind, col, flip) in enumerate(P['cows']):
            if j != P['stray']:
                place(Tones(), cam, hl, *cow_world(cam, kind, col), COWS[kind], flip, COW_STEP, herd)
        drop(T, shadow | herd)
        B.paint(T)
        litter(T, ground & ~shadow & (YY > 50), P['litter'])
        uncross(T)
        T.shadow = shadow | herd
        T.cam, T.hl, T.ground = cam, hl, ground
        _STILL[art] = T
    return _STILL[art]


def stray_at(p):
    """The stray cow at pose p: (columns moved to the right, pose). She grazes; lifts her head as the dog comes; backs a step from it; stands watching; grazes again and steps forward
    to where she was."""
    if p < 10:
        return 0, 'big'
    if p < 12:
        return 0, 'big_up'
    if p < 13:
        return 1, 'big_step'
    if p < 18:
        return 2, 'big_up'
    if p < 26:
        return 2, 'big'
    if p < 27:
        return 1, 'big_graze'
    return 0, 'big'


def dog_at(p, P):
    """The dog at pose p: (column, pose, facing right). On watch at home, facing the herd; trots left across the front of it to the stray cow's head; turns to face her and stands
    while she backs off; trots home; turns to face the herd again."""
    d = P['dog']
    home, reach = d['home'], d['reach']
    run = (home - reach) / 8.0
    if p < 4:
        return home, 'stand', False
    if p < 12:
        return home - run * (p - 3), ('trot1', 'trot2')[p % 2], False
    if p < 16:
        return reach, 'stand', True
    if p < 24:
        return reach + run * (p - 15), ('trot1', 'trot2')[p % 2], True
    return home, 'stand', False


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    cam, hl = T0.cam, T0.hl
    # the stray cow and the dog move: their shadows first, then every cow far to near, the dog in front
    kind, col, flip = P['cows'][P['stray']]
    dx, pose = stray_at(p)
    dcol, dpose, dflip = dog_at(p, P)
    moving = np.zeros((N, N), bool)
    place(Tones(), cam, hl, *cow_world(cam, kind, col + dx), COWS[pose], flip, COW_STEP, moving)
    place(Tones(), cam, hl, *dog_world(cam, dcol), DOG[dpose], dflip, DOG_STEP, moving)
    drop(T, moving & T0.ground & ~T0.shadow)
    leaves(T, P['lanes'], p, still_maples(art) | T.isa('vt_orange', 'vt_scarlet'))        # the leaves drift down behind the animals, so none ever sits on a cow's head
    herd = []
    for j, (k2, c2, f2) in enumerate(P['cows']):
        cx, cz = cow_world(cam, k2, c2 + (dx if j == P['stray'] else 0))
        herd.append((cz, cx, pose if j == P['stray'] else k2, f2))
    for cz, cx, k2, f2 in sorted(herd, reverse=True):
        place(T, cam, hl, cx, cz, COWS[k2], f2, COW_STEP)
    place(T, cam, hl, *dog_world(cam, dcol), DOG[dpose], dflip, DOG_STEP)
    for m in P['maples']:
        maple(T, **m)
    return T


LEAF_FALL = (('vt_scarlet', 6.4, 4.2), ('vt_orange', 6.6, 4.4), ('vt_butter', 6.4, 4.6))


def still_maples(art):
    """Where the near maples' crowns stand, for hiding the leaves inside them."""
    if ('crowns', art) not in _STILL:
        T = Tones()
        for m in PLAN[art]['maples']:
            maple(T, **m)
        _STILL['crowns', art] = T.isa('vt_orange', 'vt_scarlet')
    return _STILL['crowns', art]


def leaves(T, lanes, p, crown):
    """A few leaves falling from the near maple: each drops a pixel and drifts every second pose along its own lane, turning over as it goes; lanes of unlike length and start, so they
    never fall in a grid. A leaf among the near maple's own leaves is hidden by them, so each comes into sight below the crown."""
    for x0, y0, (vx, vy), length, ph in lanes:
        s = (ph + p // 2) % length
        x = x0 + vx * s * 0.5 + 0.8 * np.sin(s * 0.9 + ph)
        y = y0 + vy * s * 0.5
        x, y = int(round(x)), int(round(y))
        ramp, lit, dark = LEAF_FALL[ph % 3]
        flat = s % 2 == 0
        for ddx, ddy, st in ((0, 0, lit), (1, 0, dark) if flat else (1, 1, dark)):
            if 0 <= x + ddx < N and 0 <= y + ddy < N and not crown[y + ddy, x + ddx]:
                T.dot(x + ddx, y + ddy, ramp, st)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pasture')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'vermont afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
