"""quechee-gorge: a green steel arch bridge spans a deep narrow gorge of red and gold trees, the river a thread below, small figures at the rail; Vermont, held for 2028, on a 64x64 LED panel.

The picture. Quechee Gorge on a clear October afternoon, seen from the downstream rim a little above the deck: the bridge set square across the middle of the panel, a spandrel-braced
steel deck arch in muted green, symmetrical about its crown, its eleven uprights evenly spaced along ten panels, its lower chord a parabola springing from concrete footings on the banks. Through
its spandrels and under its arch the gorge runs on upstream into haze. Below it the two walls fall from both rims into a narrow V toward us: faceted dark schist with ledges slanting down into the
gorge, the west wall in the shade, the east wall lit gold by the low sun down to the edge of the west rim's shadow, which runs to the vanishing point. Red, orange and gold trees run down both walls
in tongues from the rims, and the near rim's trees fill the lower corners; a scarlet maple and an orange one frame the bridge's ends. At the very bottom of the V the river is a thin bright thread
with a little white water, winding away under the bridge and slipping behind a nose of the east wall.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: people stand along the near rail. A leaf lets go from the west rim and tumbles slowly down into the gorge;
one of the people raises an arm over the rail and points down after it; a second leaf follows from the east rim; where the first comes down, the river glints and settles. Then the gorge is quiet
again until the loop comes round.

The face. The sky holds the clock; the bridge and gorge, laid smaller and lower, keep the rail on row 29 and the people's heads on row 28, the maples at the edges only.

Scale (a person is 1.7 m). The bridge is 87 m long, its main arch 57 m across in ten panels of 5.7 m, the lower chord 2.6 m under the deck at the crown and 14 m at the hinges, the river 50 m
below the deck. Art: 0.88 px a metre at the bridge, so a panel is 5 px, the arch 50 px across and a person 1.5 rows: drawn two rows, head over shoulders at the rail, legs behind its mesh.
Looking down from above the deck, the gorge's 50 m below it is foreshortened into the V. Face: 0.70 px a metre, a panel 4 px; the people are kept two rows tall there too (1.2 rows at that scale) so that they still read.

Ramps: the series' `vt_*` from the opener (covered_bridge_brook.py on vermont-a), and four of the gorge's own: `vt_quechee_green` (the bridge's paint), `vt_quechee_schist` (schist in the
shade), `vt_quechee_schist_sun` (schist in the low sun) and `vt_quechee_river` (the river far below). Helpers of this design: `Bridge` (the arch laid pixel by pixel from its measures and
mirrored about its crown), `facets` (a schist wall broken into lit and shaded facets, with ledges), `forest` (a wooded slope of crowns inside any outline), `crown`, `rough` (an outline broken into steps),
`sunlit` (the lit side of a shadow edge running to the vanishing point), `river`, `people` (PERSON sprites), `leaves_at`, `glint`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'quechee-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "The Gorge", "category": "nature",
        "description": "A green steel arch bridge spans Quechee Gorge in clear October light, red and gold trees clinging to its dark rock walls, the river a bright thread far below and small figures at the rail, one pointing down as a leaf drifts into the depths. "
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
    # ---- set here for the gorge
    # the bridge's muted green paint: shade (0-2), sage green (3-5), lit (6-8), pale (9-10)
    'vt_quechee_green': pk.make_ramp(['#0C1A1C', '#1A3430', '#2C5246', '#4A7660', '#7EA08A', '#CCDCC8']),
    # dark schist: blue black (0-2), slate grey with a green cast (3-5), lit (6-8), mica shine (9-10)
    'vt_quechee_schist': pk.make_ramp(['#111420', '#262C3C', '#40485A', '#646E7C', '#98A0A4', '#DCDCD4']),
    # the river far below: deep pool (0-2), green brown (3-5), sky in it (6-8), white water (9-10)
    # schist in the low sun: warm grey shade (0-2), ochre grey (3-5), gold lit (6-8), pale (9-10)
    'vt_quechee_schist_sun': pk.make_ramp(['#221C26', '#46363C', '#6E5650', '#98745C', '#C49C74', '#ECD4AE']),
    'vt_quechee_river': pk.make_ramp(['#0C1626', '#173040', '#245058', '#4C8890', '#A6D2D8', '#F4FAF6']),
})
FINE = ('vt_day', 'vt_overcast', 'vt_dusk', 'vt_night', 'vt_haze', 'vt_lake', 'vt_brook', 'vt_sunset_water', 'vt_quechee_river')      # ramps laid in quarter steps; the others in half steps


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


def far_hills(T, ridges, foot):
    """Far rounded hills in haze, each a skyline of (x, row) points and a step: the farthest palest; each ridge darkens a little toward its foot and carries a faint warm wash of autumn."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        dd = YY - top
        wash = vn(XX / 3.0, YY / 1.5, 1.0, 34 + i) > 0.62
        T.put(on, 'vt_haze', whole(step - 0.08 * dd + 0.5 * wash, 4))


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on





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



LEAF_INK = (('vt_scarlet', 6.0, 4.0), ('vt_orange', 6.4, 4.2), ('vt_butter', 6.4, 4.4))


# ---- the bridge, seen square on from downstream: a spandrel-braced steel deck arch, laid pixel by pixel from its measures and mirrored about its crown

SPAN, PANELS, LONG = 57.0, 10, 87.0            # the main arch's span and panels, the whole bridge's length (m)
CROWN, SPRING, RAIL = 2.6, 14.0, 1.1           # the lower chord under the deck at the crown and at the hinges, the rail over it (m)
GREEN = 'vt_quechee_green'


class Bridge:
    """Quechee Gorge's bridge from downstream, its near truss square to us, so its far truss stands hidden behind it. Measures in metres, laid at `s` px a metre with the deck's top on row `deck`
    and the crown on column `cx`: the main arch's ten Pratt panels are each a whole number of pixels wide, so the eleven uprights stand evenly. The lower chord is a parabola from 2.6 m under the deck
    at the crown to 14 m at the hinges on their concrete footings; plate-girder side spans carry the deck on to the rims. At this size the panels' Pratt diagonals are left out: between uprights
    five pixels apart they made Z and N shapes that read as letters, so the bracing is the uprights alone and no member crosses another. Everything is drawn on the left half and the crown's column, then mirrored, so the bridge is symmetrical pixel for pixel."""

    def __init__(self, cx, deck, s):
        self.cx, self.deck, self.s = cx, deck, s
        self.panel = int(round(SPAN / PANELS * s))
        self.half = self.panel * PANELS // 2
        self.ends = int(round(LONG / 2 * s))

    def low(self, x):
        """The lower chord's top row at column x (whole rows)."""
        k = (np.asarray(x, float) - self.cx) / self.half
        return np.round(self.deck + self.s * (CROWN + (SPRING - CROWN) * k ** 2)).astype(int)

    def pixels(self):
        """{(x, row): (part, step)} of the whole bridge."""
        out = {}
        cx, d, a = self.cx, self.deck, self.half

        def put(x, y, part, step):
            if (x, y) not in out or out[(x, y)][0] in ('vert', 'diag'):
                out[(x, y)] = (part, step)
        for x in range(cx - self.ends, cx + 1):
            put(x, d - 1, 'rail', 6.0)                              # the rail's top, steel over the sidewalk
            put(x, d, 'top', 5.8)                                   # the deck's edge, lit by the low sun
            put(x, d + 1, 'top', 3.8)                               # its underside, in shade
            if x < cx - a:
                put(x, d + 2, 'girder', 3.0)                        # the side span's plate girder
        for x in range(cx - a, cx + 1):
            y = int(self.low(x))
            put(x, y, 'low', 5.2)
            put(x, y + 1, 'low', 3.4)
            # where the chord steps down by more than a row, fill the step so it stays one unbroken band
            if x > cx - a:
                yp = int(self.low(x - 1))
                for yy in range(y + 2, yp + 2):
                    put(x, yy, 'low', 3.4)
        posts = [cx - a + i * self.panel for i in range(PANELS // 2 + 1)]
        for i, x in enumerate(posts):
            y = int(self.low(x))
            for yy in range(d + 2, y):
                put(x, yy, 'vert', 5.0)
            if i == 0:
                for yy in range(d + 2, y + 2):
                    put(x - 1, yy, 'post', 5.6)                     # the end post: two columns, the outer one in the sun
                    put(x, yy, 'post', 4.2)
        # the footings: concrete under each hinge
        y = int(self.low(cx - a)) + 2
        for dx in (-2, -1, 0, 1):
            for yy in (y, y + 1):
                put(cx - a + dx, yy, 'foot', 5.0 if yy == y else 3.4)
        # mirror the left half about the crown's column
        for (x, y), v in list(out.items()):
            if x < cx:
                out[(2 * cx - x, y)] = v
        return out

    def lay(self, T):
        on = np.zeros((N, N), bool)
        for (x, y), (part, step) in self.pixels().items():
            if 0 <= x < N and 0 <= y < N:
                T.dot(x, y, 'vt_granite' if part == 'foot' else 'vt_steel' if part == 'rail' else GREEN, step)
                on[y, x] = True
        return on


# ---- the gorge, laid by hand on the panel: far walls in haze under the arch, the V below the bridge, the river at its bottom, the trees

def crown(T, x, y, r, kind, light=1.0, inside=None, seed=0):
    """One small tree crown clinging to a ledge or a rim: a knobbed dome a little wider than tall, lit at its upper left (the low sun is behind us on the left), shaded below right. light 1 in
    the sun, 0 in the gorge's shade. Spruce (kind 3) is a narrow dark spire instead."""
    if kind == 3:
        spire(T, x, y + r, 2 * r + 2.5, inside, -1.2 * (1 - light))
        return
    u, v = (XX - x) / (r * 1.15), (YY - y) / r
    turn = np.arctan2(v, u)
    d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * x) - 0.06 * np.sin(8 * turn + y)
    here = d < 1
    if inside is not None:
        here &= inside
    lit = np.hypot(u + 0.45, v + 0.50)
    tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2) + 0.4 * (float(_hash(x, y, seed + 5)) - 0.5)
    tone = tone - (1 - light) * 2.6 - (0.6 if kind == 2 else 0.0)
    T.put(here, CROWN_RAMP[kind], whole(tone, 2))


def sunlit(pt, vp):
    """The pixels above a line through pt and the vanishing point: the part of the east wall the low sun still reaches over the west rim, the shadow's edge running into the distance."""
    (x0, y0), (x1, y1) = pt, vp
    return (XX - x0) * (y1 - y0) - (YY - y0) * (x1 - x0) < 0


def river(T, path, seed=0, region=None):
    """The river a thin bright thread far below: (x, row, width) points along it, the sky in it pale, a little white water over its stones and dark stones at its edges."""
    pts = sorted(path, key=lambda p: p[1])
    ys = np.array([p[1] for p in pts], float)
    xs = np.array([p[0] for p in pts], float)
    ws = np.array([p[2] for p in pts], float)
    mid, wide = np.interp(YY, ys, xs), np.interp(YY, ys, ws)
    on = (np.abs(XX - mid) <= wide / 2) & (YY >= ys[0]) & (YY <= ys[-1])
    if region is not None:
        on &= region
    near = np.clip((YY - ys[0]) / max(1.0, ys[-1] - ys[0]), 0, 1)
    tone = 5.6 + 1.2 * near + 0.8 * (vn(XX, YY / 2.0, 1.0, seed) - 0.5)
    white = on & (vn(XX / 1.5, YY / 1.5, 1.0, seed + 1) > 0.68)
    T.put(on, 'vt_quechee_river', whole(np.where(white, 8.8, tone), 4))
    edge = (np.abs(XX - mid) <= wide / 2 + 1) & ~on & (YY >= ys[0]) & (YY <= ys[-1])
    if region is not None:
        edge &= region
    T.put(edge & (_hash(XX, YY, seed + 3) > 0.5), 'vt_quechee_schist', 1.4)
    return on


def rough(pts, seed, step=2.0, amp=0.8):
    """An outline broken up: each edge cut into pieces about `step` px long, each new corner moved up or down by hash, so a crag's edge steps and breaks instead of running straight."""
    out = []
    for i, (x0, y0) in enumerate(pts):
        x1, y1 = pts[(i + 1) % len(pts)]
        n = max(1, int(np.hypot(x1 - x0, y1 - y0) / step))
        for k in range(n):
            t = k / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if k and 0 < x < N - 1 and y < N - 1:
                y += amp * (2 * float(_hash(x, y, seed)) - 1)
            out.append((x, y))
    return out


def forest(T, region, light=None, seed=11, cell=(4.0, 3.0), mix=(0.14, 0.34, 0.70)):
    """The wooded slope above the rock: under all, crimson shade; over it crowns on a jittered staggered grid (laid top down, so nearer crowns overlap farther ones), each a knobbed dome lit
    at its upper left, a few dark spruce spires among them, gold crowns laid last and whole. Only inside `region`; in the sun where `light` is, a shade darker elsewhere."""
    if not region.any():
        return
    cols = region.any(axis=0)
    first = np.where(cols, np.argmax(region, axis=0), N)
    xs = np.arange(N)
    sky_line = [(float(x), float(first[x])) for x in xs if cols[x]]
    foot = int(np.max(np.nonzero(region)[0]))
    lt = light if light is not None else np.zeros((N, N), bool)
    T.put(region, 'vt_scarlet', whole(np.where(lt, 1.8, 1.2) + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 9), 2))
    crowns = hill_crowns(sky_line, foot, seed, cell, mix)
    for cx, cy, r, kind in [c for c in crowns if c[3] != 2] + [c for c in crowns if c[3] == 2]:
        sun = lt[int(np.clip(round(cy), 0, N - 1)), int(np.clip(round(cx), 0, N - 1))]
        crown(T, cx, cy, r, kind, 1.0 if sun else 0.15, inside=region, seed=seed + int(cx * 3 + cy))


def facets(T, region, top, light=None, seed=0, cell=(5.0, 4.0), ledges=(), lean=(-0.5, -0.85)):
    """A wall of schist falling away into the gorge, broken into facets: each the nearest of a jittered grid of centres, a flat tone of its own, lit on its side toward the sun (`lean`) and
    darker on the other, split from its neighbours by thin darker joints; a few upright cracks; ledges (x0, row0, x1, row1) slanting down into the gorge, lit along their top and shaded under.
    In the sun where `light` is (on the warm ramp), in the gorge's shade elsewhere."""
    cw, chh = cell
    best = np.full((N, N), np.inf)
    second = np.full((N, N), np.inf)
    cid = np.zeros((N, N))
    off = np.zeros((N, N, 2))
    for j in range(-1, int(N / chh) + 2):
        for i in range(-1, int(N / cw) + 2):
            cx = (i + 0.5 * (j % 2) + 0.8 * (float(_hash(i, j, seed)) - 0.5)) * cw
            cy = (j + 0.8 * (float(_hash(i, j, seed + 1)) - 0.5)) * chh
            d = np.hypot((XX - cx) / cw, (YY - cy) / chh)
            closer = d < best
            second = np.where(closer, best, np.minimum(second, d))
            best = np.where(closer, d, best)
            cid = np.where(closer, i * 131 + j, cid)
            off[closer] = np.stack([(XX - cx) / cw, (YY - cy) / chh], -1)[closer]
    face = off[..., 0] * lean[0] + off[..., 1] * lean[1]
    tone = top + 1.2 * (_hash(cid, 0 * cid, seed + 2) - 0.5) + 1.4 * np.clip(face, -0.6, 0.6)
    tone = np.where(second - best < 0.12, tone - 1.3, tone)
    crack = (vn(XX / 1.2, YY / 9.0, 1.0, seed + 3) > 0.82) & (second - best > 0.2)
    tone = np.where(crack, tone - 1.0, tone)
    for x0, y0, x1, y1 in ledges:
        on = line_mask(x0, y0, x1, y1)
        tone = np.where(on, tone + 1.6, tone)
        tone = np.where(np.roll(on, 1, 0), tone - 1.4, tone)
    lt = region & (light if light is not None else np.zeros((N, N), bool))
    T.put(region & ~lt, 'vt_quechee_schist', whole(tone, 2))
    T.put(lt, 'vt_quechee_schist_sun', whole(tone + 2.2, 2))


PLAN = {
    True: dict(
        sky=[(0, 4.4), (12, 5.6), (24, 6.8), (34, 8.0)],
        bridge=(32, 26, 0.877), vp=(35, 25), shadow=(64, 60),
        far=[([(0, 26.5), (14, 25.5), (28, 27), (42, 26), (54, 25), (64, 26)], 6.4)], far_foot=36,
        far_walls=dict(west=[(0, 28), (22, 29), (31, 31), (34.5, 35), (35, 64), (0, 64)], east=[(64, 27.5), (46, 28.5), (38, 31), (35, 35), (35, 64), (64, 64)]),
        # the gorge below the bridge, falling into a V toward us: each wall from its rim down to the river, the river at the V's bottom
        walls=dict(west=[(0, 41), (9, 40.5), (18, 41.5), (27, 42.5), (34.5, 44), (33.5, 47.5), (31, 51), (31.5, 55), (28, 59), (26.5, 64), (0, 64)],
                   east=[(64, 40.5), (55, 40.5), (46, 41.5), (39, 43), (36.5, 46), (32.5, 50.5), (35.5, 53), (33.5, 57), (31, 61), (30.5, 64), (64, 64)]),
        river=[(35.4, 43.5, 1), (34.6, 46, 1.2), (33.0, 49, 1.4), (33.4, 52, 1.6), (32.0, 55, 1.8), (30.0, 58, 2.0), (29.2, 61, 2.4), (28.6, 64, 2.8)],
        ledges=dict(west=[(1, 47, 12, 49), (14, 45, 25, 47), (3, 55, 15, 58), (18, 51, 27, 54)],
                    east=[(62, 46, 50, 48), (48, 45, 40, 47), (60, 54, 47, 57), (44, 51, 38, 54)]),
        # trees: the banks the arch springs from, tongues running down the walls from the rims, the near rim's trees in the lower corners
        banks=dict(west=[(0, 23), (4, 24), (7, 30), (8, 37), (10, 41), (0, 43)], east=[(64, 23), (60, 24), (57, 30), (56, 37), (54, 41), (64, 43)]),
        tongues=dict(west=[[(0, 40), (9, 40), (18, 41), (27, 42), (34, 43.5), (31, 46), (28, 45), (25.5, 50), (22, 47), (18, 49), (15, 54), (12, 49.5), (8, 51), (5, 56), (2, 52), (0, 53)]],
                     east=[[(64, 40), (55, 40), (46, 41), (39, 42.5), (35.5, 43.5), (37.5, 46), (40, 46.5), (42.5, 51.5), (45, 47.5), (49, 49), (52, 55), (55, 49.5), (59, 51), (61.5, 56.5),
                             (64, 54)]]),
        near=dict(west=[(0, 50), (4, 50.5), (9, 53), (14, 57), (18, 61), (20, 64), (0, 64)], east=[(64, 48), (60, 49.5), (54, 53), (49, 57.5), (45.5, 61), (44, 64), (64, 64)]),
        maples=[dict(trunk=[(2, 46, 2, 30, 2)], billows=[(2, 18, 4), (5, 23, 4), (1, 25, 4), (4, 30, 4), (0, 34, 3), (6, 35, 3), (2, 40, 3)], ramp='vt_scarlet', seed=2),
                dict(trunk=[(62, 46, 62, 30, 2)], billows=[(62, 19, 4), (59, 24, 4), (63, 26, 4), (60, 31, 3), (64, 34, 3), (58, 36, 3), (62, 40, 3)], ramp='vt_orange', seed=4)],
    ),
}


def _face(P, k=0.8, deck=30):
    """The face's plan: the art's gorge laid smaller and lower round the crown (k its scale, the deck on row `deck`), outlines that reached the panel's edges kept there."""
    cx, d0 = P['bridge'][0], P['bridge'][1]

    def at(x, y):
        return (0.0 if x <= 0 else 64.0 if x >= 64 else cx + (x - cx) * k), min(64.0, deck + (y - d0) * k) if y < 64 else 64.0

    def pts(lst):
        return [at(x, y) for x, y in lst]

    def lines(lst):
        return [at(x0, y0) + at(x1, y1) for x0, y0, x1, y1 in lst]
    F = dict(P)
    F.update(sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)], bridge=(cx, deck, 0.70), vp=at(*P['vp']), shadow=at(*P['shadow']),
             far=[([at(x, y) for x, y in line], st) for line, st in P['far']], far_foot=at(0, P['far_foot'])[1],
             far_walls={s: pts(v) for s, v in P['far_walls'].items()},
             river=[at(x, y) + (max(1.0, w * k),) for x, y, w in P['river']],
             walls={s: pts(v) for s, v in P['walls'].items()}, ledges={s: lines(v) for s, v in P['ledges'].items()},
             banks={s: pts(v) for s, v in P['banks'].items()}, tongues={s: [pts(t) for t in v] for s, v in P['tongues'].items()},
             near={s: pts(v) for s, v in P['near'].items()},
             maples=[dict(trunk=[(2, 50, 2, 34, 2)], billows=[(3, 20, 3), (5, 25, 3), (1, 27, 3), (4, 31, 3), (1, 35, 3), (6, 36, 2.5), (3, 40, 3)], ramp='vt_scarlet', seed=2),
                     dict(trunk=[(62, 50, 62, 34, 2)], billows=[(61, 21, 3), (59, 26, 3), (63, 28, 3), (60, 32, 3), (64, 35, 3), (58, 37, 2.5), (62, 40, 3)], ramp='vt_orange', seed=4)])
    return F


PLAN[False] = _face(PLAN[True])

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    far_hills(T, P['far'], P['far_foot'])
    vp = P['vp']
    lit = sunlit(P['shadow'], vp)
    # upstream, under the arch: the far walls in haze, the east one's top still in the sun, darkening into the gorge
    fw, fe = poly(P['far_walls']['west']), poly(P['far_walls']['east'])
    T.put(fw, 'vt_haze', whole(3.0 + 0.4 * (vn(XX / 2, YY / 3, 1.0, 3) - 0.5) - 0.16 * np.clip(YY - vp[1] - 4, 0, 20), 4))
    T.put((fw | fe) & (np.abs(XX - vp[0]) < 0.25 * (YY - vp[1]) + 0.5) & (YY > vp[1] + 9), 'vt_haze', 1.6)
    T.put(fe, 'vt_haze', whole(np.where(lit, 5.0, 3.4) + 0.4 * (vn(XX / 2, YY / 3, 1.0, 4) - 0.5) - 0.16 * np.clip(YY - vp[1] - 4, 0, 20), 4))
    B = Bridge(*P['bridge'])
    T.bridge = B.lay(T)
    T.B = B
    for side, sun, seed in (('west', (XX < 6) & (YY < 34), 61), ('east', lit | (XX > 58), 67)):
        forest(T, poly(rough(P['banks'][side], seed, amp=0.7)) & ~T.bridge, sun, seed=seed)
    # the V below the bridge: the river at its bottom first, then each wall down to it, its trees running down from the rim in tongues
    T.water = river(T, P['river'], seed=8)
    for side, top, sun, seed in (('west', 3.6, None, 41), ('east', 4.0, lit, 47)):
        rock = poly(rough(P['walls'][side], seed, amp=0.6))
        facets(T, rock, top, sun, seed=seed, ledges=P['ledges'][side], lean=(-0.5, -0.85) if side == 'east' else (0.5, -0.85))
        for i, t in enumerate(P['tongues'][side]):
            forest(T, poly(rough(t, seed + i, amp=0.6)), sun if sun is not None else None, seed=seed + 11 * i, cell=(3.6, 2.8))
    # the near rim's trees in the lower corners, lit by the low sun behind us
    for side, seed in (('west', 71), ('east', 77)):
        forest(T, poly(rough(P['near'][side], seed, amp=0.8)), YY > 0, seed=seed, cell=(4.6, 3.4))
    for m in P['maples']:
        maple(T, **m)
    T.water &= T.isa('vt_quechee_river')
    uncross(T)
    _STILL[art] = T
    return T


# ---- the people at the rail: at the deck's 0.88 px a metre (art) a person of 1.7 m is two rows, head over shoulders above the rail, legs behind its mesh; plain modern clothes, no faces.
# Each two columns wide in every row: h hair, s skin, S skin lit, j jacket, J jacket lit (toward the sun on the left), a the pointing arm's sleeve, f its hand
PERSON = {'stand': ['hs', 'Jj'], 'point': ['hs.', 'Jja', '..f']}
# (column offset from the crown, skin step, hair step, jacket ramp, jacket step); the pointer is the third
PEOPLE = [(-16, 2.6, 0.6, 'vt_cloth_teal', 4.0), (-12, 7.2, 4.6, 'vt_cloth_plum', 4.4), (-8, 4.4, 1.0, 'vt_cloth_red', 4.8), (7, 8.2, 6.8, 'vt_denim', 4.2), (11, 5.2, 1.4, 'vt_cloth_yellow', 3.6)]
POINTER = 2


def people(T, B, p):
    """The people along the near rail, standing on the sidewalk; the third raises an arm over the rail and points down into the gorge from pose 5 to pose 20."""
    k = B.s / PLAN[True]['bridge'][2]
    for i, (dx, skin, hair, cloth, st) in enumerate(PEOPLE):
        x0 = B.cx + int(round(dx * k))
        pose = 'point' if i == POINTER and 5 <= p <= 20 else 'stand'
        ink = dict(h=('vt_hair', hair), s=('vt_skin', skin), S=('vt_skin', skin + 1.0), j=(cloth, st), J=(cloth, st + 1.2), a=(cloth, st + 0.6), f=('vt_skin', skin + 0.6))
        T.sprite(PERSON[pose], x0, B.deck - 2 + len(PERSON[pose]) - 1, ink)


# ---- the story: two leaves let go from the rim trees and drift down into the gorge; the river glints where the first comes down

# leaves: (first pose, last pose, path as (pose, column, row) keys in the art's frame, kind)
LEAVES = [(3, 25, [(3, 10.0, 41.0), (8, 14.0, 44.0), (13, 18.5, 47.0), (18, 23.5, 50.0), (22, 28.5, 52.5), (25, 32.0, 54.0)], 0),
          (11, 25, [(11, 54.0, 43.0), (15, 50.5, 46.0), (19, 46.5, 48.5), (23, 42.5, 51.0), (25, 40.5, 52.5)], 2)]
GLINT = (32.0, 55.0, 23, 28)          # the river's glint: column, row, first and last pose


def at_face(x, y):
    P = PLAN[True]
    cx, d0 = P['bridge'][0], P['bridge'][1]
    return cx + (x - cx) * 0.8, 30 + (y - d0) * 0.8


def leaves_at(T, p, art):
    """Each leaf two pixels, tumbling (lying level, then on edge, by turns every second pose), drifting down its path a pixel a pose at most; it darkens as it sinks into the gorge's shade."""
    for first, last, keys, kind in LEAVES:
        if not first <= p <= last:
            continue
        ps = [k[0] for k in keys]
        x, y = float(np.interp(p, ps, [k[1] for k in keys])), float(np.interp(p, ps, [k[2] for k in keys]))
        if not art:
            x, y = at_face(x, y)
        x, y = int(round(x)), int(round(y))
        ramp, lit, dark = LEAF_INK[kind]
        sink = min(1.0, (p - first) / max(1, last - first)) * 0.8
        level = (p // 2) % 2 == 0
        for dx, dy, st in ((0, 0, lit - sink), (1, 0, dark - sink) if level else (0, 1, dark - sink)):
            T.dot(x + dx, y + dy, ramp, st)


def glint(T, p, art):
    """Where the first leaf comes down, the river catches the sun: its pixels there lift to white water a step at a time on the beat, and settle again."""
    x, y, a, b = GLINT
    if not art:
        x, y = at_face(x, y)
    if not a <= p <= b:
        return
    lift = [1.0, 2.0, 2.4, 2.0, 1.2, 0.6][p - a]
    near = (np.abs(XX - x) <= 1.5) & (np.abs(YY - y) <= 1.0) & T.isa('vt_quechee_river')
    T.step = np.where(near, np.minimum(9.6, T.step + lift), T.step)


def scene(art, p=0):
    T0 = still(art)
    T = T0.copy()
    glint(T, p, art)
    people(T, T0.B, p)
    leaves_at(T, p, art)
    return T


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gorge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'vermont afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
