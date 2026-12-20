"""pancake-griddle: a farmhouse stove at breakfast, pancakes flipping, a jug of amber syrup in the window light, red trees outside, steam; Vermont, on a 64x64 LED panel.

The picture. A farmhouse kitchen on an October morning. An old cast-iron cookstove stands under a sash window, and on it a long black griddle runs off the panel to the right, with four round
pancakes on it, golden with darker lacy edges. Through the window, in low morning sun, red and orange maples stand under a pale sky; on the sill a small glass jug of maple syrup has the sun
behind it and glows amber, throwing a warm patch on the sill. On the stove top at the left a white plate holds a stack of pancakes with a pat of butter and syrup running down the front.
The window has one meeting rail and no upright bar; the jug has a handle and a small spout and no label.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). The cook's hand, in a plain blue sleeve from the right edge, holds a steel turner with its blade on the
iron just in front of the near right pancake. Frame 0: the pancake rising off the raised turner, tilted a little toward us. It climbs a few rows, turns through thin and tilted poses (always the
same cake at the same distance, never turned full face to us) and lands where it lay, both its sides cooked alike, with a puff of steam, while the turner draws back to rest. The flip takes
about 16 frames. The griddle stands quiet while the steam rises in a few soft wisps; then the turner slides in under the cake, lifts it a row and tosses it, and it is where it began.

The face. The window is wide and tall, and its pale sky holds the clock and the date in the series' dark pair; the maples rise only at the window's right side and low along its foot. The
stove and griddle lie lower, and the steam fades out before row 29, so nothing at x 10-54 above row 28 changes.

Ramps: the series' vt_* from the opener (covered_bridge_brook.py), and the kitchen's own: vt_kitchen_wall (plaster in the morning), vt_kitchen_iron (cast iron), vt_kitchen_cake (pancakes,
from lacy brown to pale batter) and vt_kitchen_syrup (amber syrup with the sun through it). Helpers from the opener: `Tones`, `poly`, `uncross`, `inks`, `curve`, `veil`, `vn`, `ease`,
`whole`, `colours`, `beat`, `sky`, `far_hills`, `hill`, `spire`, `maple`. This design's: `wall`, `window` (a sash window with one meeting rail, the view through it painted apart and laid
inside the glass), `jug` (a glass syrup jug against the light), `stove`, `griddle`, `cake` (a pancake lying or tilted in the air), `plate`, `stack`, `turner` (the turner and the cook's hand,
`HAND`), `FLIP` and `flip_at` (the toss, pose by pose), `steam`, `uncross_rgb`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pancake-griddle'
FRAMES, SPEED = 48, 200
META = {"title": "Pancakes and Syrup", "category": "creative",
        "description": "Pancakes flip on a cast-iron griddle on an old farmhouse stove one October morning in Vermont, steam rising, a glass jug of amber syrup glowing on the sill, red maples outside. "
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



# ---- the outside: sky, far hills, maples (from the opener)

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



# ---- this design's own ramps: the kitchen
pk.register_ramps({
    # kitchen plaster in the morning: lilac shade (0-2), warm grey (3-5), cream (6-8), sunlit (9-10)
    'vt_kitchen_wall': pk.make_ramp(['#2A2234', '#544656', '#8A7676', '#BCA48C', '#E6CCA4', '#FFEEC8']),
    # cast iron: ink (0-2), iron (3-5), worn shine (6-8), a glint (9-10)
    'vt_kitchen_iron': pk.make_ramp(['#0C0A14', '#1E1A26', '#34303C', '#57505A', '#8E8282', '#E6D6C0']),
    # pancakes: lacy dark brown (0-2), toasted (3-4), golden (5-7), pale batter (8-10)
    'vt_kitchen_cake': pk.make_ramp(['#3A161A', '#78341C', '#B66028', '#E2983E', '#F6C66E', '#FFEEC4']),
    # amber syrup with the sun through it: deep amber (0-2), amber (3-5), glowing gold (6-8), shine (9-10)
    'vt_kitchen_syrup': pk.make_ramp(['#300E14', '#74220E', '#B6500C', '#E8861A', '#FFC250', '#FFF2C6']),
})


def over(T, V, on):
    """Copy the painting V into T where `on`."""
    for i, nm in enumerate(V.names):
        here = on & (V.name == i)
        if here.any():
            T.put(here, nm, V.step)


def ellipse(cx, cy, rx, ry):
    return ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 < 1


# ---- the room: wall, window, sill and jug, stove and griddle

def wall(T, P):
    """Plaster down to the stove's back edge, lit by the window on the left and falling into a warm grey shade on the right, where the steam shows against it."""
    x0, x1 = P['win'][0], P['win'][2]
    away = np.clip((XX - x1) / 30.0, 0, 1)
    step = 6.0 - 2.0 * away - 0.6 * np.clip((YY - P['wall'] + 10) / 10.0, 0, 1) + 0.5 * (vn(XX / 2.0, YY / 3.0, 2.0, 5) - 0.5)
    step = np.where(XX < x0, 5.2 + 0.4 * (vn(XX, YY / 3.0, 2.0, 6) - 0.5), step)
    T.put(YY < P['wall'], 'vt_kitchen_wall', whole(step, 2))


def window(T, P):
    """A sash window in a painted casing, in the room's shade: one meeting rail across it and no upright bar, so nothing makes a cross. Through it, low morning sun on red and orange maples
    under a pale sky; a broad sill under it, lit by the sun that comes in."""
    x0, y0, x1, y1, rail, sill = P['win']
    glass = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put((XX >= x0 - 3) & (XX <= x1 + 3) & (YY <= y1 + 1), 'vt_white', 5.0)
    T.put((XX == x0 - 1) & (YY <= y1), 'vt_white', 3.4)                                  # the jambs' inner edges: the left in shade, the right lit by the sun coming in
    T.put((XX == x1 + 1) & (YY <= y1), 'vt_white', 7.0)
    V = Tones()
    sky(V, P['sky'])
    far_hills(V, P['far'], y1)
    hill(V, **P['hill'])
    maple(V, **P['outside'])
    over(T, V, glass)
    T.put(glass & (YY == rail), 'vt_white', 7.4)                                         # the meeting rail: its top lit, its face in shade
    T.put(glass & (YY == rail + 1), 'vt_white', 4.4)
    T.put((XX >= x0 - 4) & (XX <= x1 + 4) & (YY >= sill) & (YY <= sill + 1), 'vt_white', np.where(YY == sill, 8.0, 7.2))
    T.put((XX >= x0 - 4) & (XX <= x1 + 4) & (YY == sill + 2), 'vt_white', 3.0)
    T.put((XX >= x0 - 3) & (XX <= x1 + 3) & (YY == sill + 3), 'vt_kitchen_wall', 2.4)    # the sill's shadow on the wall


def jug(T, x, foot, k, sill):
    """A small glass jug of maple syrup on the sill with the low sun behind it: a round body glowing amber, brightest low in its middle, darker at the rims where the glass is thick; a short
    neck, a flared mouth with a small spout to the left, a loop handle on the right; a pale gleam down its left shoulder; and the warm patch its light throws on the sill to the right."""
    cy, rx, ry = foot - 4.6 * k, 3.75 * k, 5.1 * k
    body = ellipse(x, cy, rx, ry) & (YY <= foot) & ((YY > cy - 0.3 * ry) | ellipse(x, cy + 0.2 * ry, rx * 1.05, ry * 0.95))
    top = int(round(cy - ry - 2.0 * k))
    neck = (XX >= x - 1) & (XX <= x) & (YY >= top) & (YY < cy - ry + 1)
    mouth = (YY == top - 1) & (XX >= x - 2) & (XX <= x + 1)
    spout = (YY == top - 1) & (XX == x - 3)
    hx, hy, hr = x + 1.3 * k, cy - ry + 0.2, 2.0 * k                                   # the handle: a ring from the neck to the shoulder
    ring = (np.abs(np.hypot(XX - hx, (YY - hy) * 1.1) - hr) < 0.62) & (XX >= x + 1) & (YY <= cy - 0.5 * ry) & ~body & ~neck
    # its light on the sill: an amber patch reaching right and toward us
    patch = (YY >= sill) & (YY <= sill + 1) & (XX > x + rx - 1) & (XX <= x + rx + 6 * k)
    fall = np.clip(1 - (XX - x - rx) / (6.5 * k), 0, 1)
    T.put(patch & (fall > 0.15), 'vt_kitchen_syrup', whole(6.6 + 2.0 * fall - 0.8 * (YY == sill + 1), 2))
    u, v = (XX - x) / rx, (YY - cy) / ry
    r = np.hypot(u, v)
    glow = 7.4 - 3.0 * np.hypot(u * 1.1, v - 0.15) ** 2
    glow = np.where(r > 0.80, 3.0 + 0.8 * (u < 0), glow)                                  # the rim, where the glass and syrup are thick
    glow = np.where(YY >= foot, 2.6, glow)                                                # the heavy foot
    T.put(body, 'vt_kitchen_syrup', whole(glow, 2))
    T.put(neck, 'vt_kitchen_syrup', np.where(XX == x - 1, 3.4, 4.8))
    T.put(mouth, 'vt_kitchen_syrup', 5.6)
    T.put(mouth & (XX == x - 2), 'vt_white', 8.6)
    T.put(spout, 'vt_white', 7.6)
    T.put(ring, 'vt_kitchen_syrup', 3.6)
    gleam = body & (np.abs(u + 0.55) < 0.5 / rx * 1.1) & (v > -0.75) & (v < 0.1)           # a pale gleam down the glass on the left
    T.put(gleam, 'vt_white', 8.8)


def stove(T, P):
    """The old cast-iron cookstove: its dark top from the wall to a nickel rail along its front, the front below in deep shade."""
    top, rail = P['stove']
    T.put((YY >= top) & (YY < rail), 'vt_kitchen_iron', whole(1.8 + 0.5 * vn(XX / 3.0, YY, 2.0, 7) + 0.6 * np.clip((P['win'][2] + 8 - XX) / 20.0, 0, 1), 2))
    T.put(YY == top, 'vt_kitchen_iron', 4.0)
    T.put(YY == rail, 'vt_steel', 8.0)
    T.put(YY == rail + 1, 'vt_steel', 5.0)
    T.put(YY >= rail + 2, 'vt_kitchen_iron', whole(1.0 + 0.8 * np.exp(-((XX - 30) / 18.0) ** 2), 2))


def griddle(T, P):
    """A long cast-iron griddle across the stove top, running off the panel on the right: its back rim level on one row and lit, its left end leaning a little, its front lip catching the
    light over a dark front face; its black face with a soft warm sheen of the window in it."""
    top, front, left = P['grid']
    edge = left - 0.22 * (YY - top)
    on = (YY >= top) & (YY <= front + 1) & (XX >= np.round(edge))
    sx = left + 10
    sheen = np.exp(-((XX - sx - 0.9 * (YY - top)) / 6.0) ** 2) * np.clip((front - YY) / (front - top), 0.2, 1)
    T.put(on, 'vt_kitchen_iron', whole(2.2 + 2.0 * sheen + 0.3 * (vn(XX, YY, 2.5, 8) - 0.5), 2))
    T.put(on & (XX < np.round(edge) + 1), 'vt_kitchen_iron', 4.6)
    T.put(on & (YY == top), 'vt_kitchen_iron', 5.4)
    T.put(on & (YY == front), 'vt_kitchen_iron', 5.0)
    T.put(on & (YY == front + 1), 'vt_kitchen_iron', 0.8)
    return on


# ---- the pancakes

def cake(T, cx, cy, rx, ry, seed, lying=True):
    """A pancake, golden with a darker lacy edge, lit from the window at its upper left: rx across, ry its depth as seen (negative: its other side toward us, cooked alike; under 0.9 it is
    seen edge on). Lying, it shows its thickness as a toasted row under its front and a dark shadow on the iron."""
    a = abs(ry) if lying else abs(ry) + 0.35                                            # in the air a thin cake keeps a rounded edge, with no lone pixel on top
    if a < 0.9:
        on = (np.abs(XX - cx) <= rx - 0.4) & (YY == int(round(cy)))
        T.put(on, 'vt_kitchen_cake', 6.4)
        T.put(np.roll(on, 1, 0) & (np.abs(XX - cx) <= rx - 1.4), 'vt_kitchen_cake', 3.4)
        return
    u, v = (XX - cx) / rx, (YY - cy) / a
    turn = np.arctan2(v, u)
    wob = (1.0 if lying else 0.3) * min(1.0, rx / 7.45) ** 2
    d = np.hypot(u, v) - wob * (0.035 * np.sin(7 * turn + seed) + 0.025 * np.sin(11 * turn + 2 * seed))
    on = d < 1
    if lying:
        under = np.roll(on, 1, 0) & ~on
        T.put(np.roll(np.roll(on, 1, 0), 1, 1) & ~on & ~under, 'vt_kitchen_iron', 0.6)
        T.put(under, 'vt_kitchen_cake', np.where(_hash(XX, YY, seed + 3) > 0.7, 3.6, 2.4))
    lit = -0.55 * u - 0.75 * v * np.sign(ry)
    tone = 6.6 + 0.9 * lit + 1.0 * (vn(XX * 1.4 + 9 * seed, YY * 2.0, 2.0, seed) - 0.5)
    lace = d > 0.74 + 0.10 * vn(XX * 2.0, YY * 3.0, 1.5, seed + 1)
    tone = np.where(lace, 3.4 + 1.6 * (_hash(XX, YY, seed + 2) > 0.62) + 0.6 * lit, tone)
    T.put(on, 'vt_kitchen_cake', whole(tone, 2))


def plate(T, cx, cy, rx, ry):
    """A white plate on the stove top: a pale rim, its well a step darker, its shadow on the iron."""
    T.put(ellipse(cx + 1, cy + 1, rx, ry) & ~ellipse(cx, cy, rx, ry), 'vt_kitchen_iron', 0.4)
    T.put(ellipse(cx, cy, rx, ry), 'vt_white', np.where(YY > cy, 5.4, 8.2))
    T.put(ellipse(cx, cy - 0.2, rx * 0.72, ry * 0.66), 'vt_white', 6.6)


def stack(T, cx, base, rx, ry, n, seed=5):
    """A stack of n pancakes on the plate, each a little off the one under it: of each only a toasted band shows at the front, a paler row over a lacy dark one; on the top one a pat of butter
    and a pool of syrup that runs over the front edge in one long drip and one short, and pools on the plate."""
    tops = []
    for i in range(n):
        x = cx + 0.6 * (float(_hash(i, 1.0, seed)) - 0.5)
        y = base - 2 * i
        T.put(ellipse(x, y + 1, rx, ry), 'vt_kitchen_cake', np.where(vn(XX * 1.7, YY + 5 * i, 1.6, seed + i) > 0.62, 3.4, 2.4))
        T.put(ellipse(x, y, rx, ry), 'vt_kitchen_cake', np.where(XX < x - rx * 0.6, 4.4, 5.4))
        tops.append((x, y))
    x, y = tops[-1]
    cake(T, x, y, rx, ry, seed + 9, lying=False)
    # syrup: a pool on top, off to the right of the butter, running over the front
    pool = ellipse(x + 1.2, y + 0.3, rx * 0.62, ry * 0.62)
    T.put(pool, 'vt_kitchen_syrup', whole(3.2 + 1.0 * (vn(XX, YY, 1.5, seed) - 0.5), 2))
    T.dot(x + 2.5, y - 0.4, 'vt_kitchen_syrup', 8.6)
    for dx, long in ((rx * 0.62, 2 * n - 0.5), (-rx * 0.45, 2.0)):
        col = int(round(x + dx))
        y0 = int(round(y + ry * np.sqrt(max(0.0, 1 - (dx / rx) ** 2)))) - 1
        for yy in range(y0, int(round(y0 + long))):
            T.dot(col, yy, 'vt_kitchen_syrup', 3.4 if yy > y0 else 4.6)
        T.dot(col, y0 + long, 'vt_kitchen_syrup', 2.8)
    end = int(round(y + 2 + 2 * n))
    T.put(ellipse(x + rx * 0.62 + 0.6, end - 1, 2.2, 0.9), 'vt_kitchen_syrup', 3.0)
    # the butter, a pale pat a little left of the middle, its front edge in shade
    bx, by = int(round(x - 1.5)), int(round(y - 0.6))
    T.put((XX >= bx) & (XX <= bx + 2) & (YY == by), 'vt_butter', 9.0)
    T.put((XX >= bx) & (XX <= bx + 2) & (YY == by + 1), 'vt_butter', 7.0)


# ---- the turner, the hand and the flip

# the cook's right hand round the turner's handle, seen from the front: the handle comes in at the top left (H, h) under the thumb (T) laid along it; four curled fingers (F), each parted from
# the next by a dark crease (d) that notches the fist's outline, wrap it down the front of the fist; the back of the hand (S, m, s) runs to the wrist, then a pale cuff (r) and a plain sleeve (C, c) going off the panel to the right
HAND = [
    'Hh........',
    '.HTTTs....',
    '..dTSSSm..',
    '.FFdSSSmr.',
    '..ddSSSmrC',
    '.FFFdSSmrC',
    '..ddSSsmrC',
    '.FFFdSsmrC',
    '..ddsssmrC',
    '..FFdssmr.',
]
HAND_INK = dict(H=('vt_weathered', 5.6), h=('vt_weathered', 3.0), T=('vt_skin', 5.8), F=('vt_skin', 5.0), d=('vt_skin', 2.4), S=('vt_skin', 5.4), m=('vt_skin', 4.4),
                s=('vt_skin', 3.4), r=('vt_denim', 7.4), C=('vt_denim', 4.4), c=('vt_denim', 3.0))


def turner(blade, near, tip, row, lift, art):
    """A steel turner and the hand that holds it. The blade lies flat on the griddle (into `blade`, so a cake can lie over it), its front edge at column `tip` on `row`, raised `lift` rows at the
    front; a short shank and a wooden handle run from its back corner down to the right into the cook's fist (into `near`), and the forearm in a plain sleeve leaves the panel at the lower
    right. The handle crosses only the griddle's open face; the fist covers it where it would cross the griddle's front lip."""
    wide = 5
    for j in range(wide + 1):
        up = int(round(lift * (1 - j / wide)))
        for dy in (-1, 0, 1):
            blade.dot(tip + j, row + dy - up, 'vt_steel', (8.4, 6.6, 3.6)[dy + 1] - 0.4 * (j == wide))
    x, y = tip + wide + 1, row
    n = 2
    for j in range(n):
        near.dot(x + j, y + 0.5 * j, 'vt_steel' if j < 1 else 'vt_weathered', 5.4)
        if j:
            near.dot(x + j, y + 0.5 * j + 1, 'vt_weathered', 3.0)
    gx, gy = int(round(x + n)), int(round(y + 0.5 * n))
    near.sprite(HAND, gx, gy + len(HAND) - 1, HAND_INK)
    # the sleeve beyond the sprite, to the panel's edge
    for r in range(gy + 4, gy + len(HAND) - 1):
        for xx in range(gx + len(HAND[0]), N):
            near.dot(xx, r, 'vt_denim', 5.4 if r == gy + 4 else 3.0 if r == gy + len(HAND) - 2 else 4.4)


# the flip, pose by pose: (rows risen, its depth as seen against its depth lying (negative: the other side toward us), the turner's travel back from under the cake or None, the blade's
# lift, a drift to the right in the air). Always the same cake at the same distance: tilted a little rounder than lying at most, never turned full face to us.
FLIP = {1: (0, 1.0, 3.5, 0, 0), 2: (0, 1.0, 2, 0, 0), 3: (0, 1.0, 0.8, 0, 0), 4: (0, 1.0, 0, 0, 0), 5: (1, 1.0, 0, 1, 0), 6: (3, 1.3, 0, 2, 0),
        7: (6, 1.45, 0, 1, 1), 8: (8, 0.55, 0.8, 0, 1), 9: (7, -0.9, 2, 0, 1), 10: (4, -1.3, 3.5, 0, 1), 11: (1, -1.1, 5, 0, 0)}
REST = {True: 4, False: 4}                                 # the rest of the loop the cook holds the turner ready, its blade on the iron just in front of the cake
Q0 = 7                                  # frame 0 shows the cake rising off the turner, tilted toward us, the hand still raised
TRAVEL = (0.0, 1.0)                     # the turner slides in under the cake and back out along this line
LAND = 12                               # the pose the cake lies down again, with a puff of steam


def flip_at(q):
    return FLIP.get(q, (0, 1.0, None, 0, 0))


# ---- steam

PUFFS = 5


def steam(im, P, p, q, clear, art):
    """Steam off the griddle in a few soft wisps: puffs that leave each cake one after another, swelling, leaning and breaking up as they climb, born thin over the iron and thickest against
    the wall, then gone; one more puff when the flipped cake lands. Each pixel is mixed toward a pale tint of what lies under it, in five fixed levels; never over `clear`."""
    thick = np.zeros((N, N))
    for j, (x, y, lean, size, rise, seed) in enumerate(P['steam']):
        for i in range(PUFFS):
            age = (p / BEATS + (i + 0.41 * j) / PUFFS) % 1.0
            h = rise * age
            cx = x + lean * h + (0.6 + 1.6 * age) * np.sin(h / 4.2 + 1.7 * j + 2 * np.pi * p / BEATS)
            r = size * (0.6 + 0.9 * age)
            d = np.hypot((XX - cx) / r, (YY - y + h) / (1.6 * r)) + 0.9 * (vn(XX + 7 * i, YY + h + 5 * j, 2.6, seed + i) - 0.5)
            thick += np.clip(1.2 - d, 0, 1) * np.sin(np.pi * age) ** 1.4 * min(1.0, 2.5 * age)
    x, y = P['cakes'][-1][:2]
    if LAND <= q <= LAND + 3:                                                            # the landing
        a = (q - LAND + 1) / 4.0
        d = np.hypot((XX - x) / (4 + 6 * a), (YY - y + 1 + 4 * a) / (1.5 + 1.5 * a)) + 0.6 * (vn(XX, YY * 2, 3.0, 61) - 0.5)
        thick += np.clip(1.1 - d, 0, 1) * (1 - a) * 0.6
    s = np.round(np.clip(thick, 0, 1) * 5) / 5 * 0.62
    if not art:
        s = s * np.clip((YY - 28.5) / 8.0, 0, 1) ** 1.5                                # on the face nothing above row 28 between the side columns changes: the steam thins out before it
    s = np.where(clear, 0, s)
    tint = im * 0.25 + np.array([248, 242, 238]) * 0.75
    return im * (1 - s[..., None]) + tint * s[..., None], s > 0


def uncross_rgb(im, keep, lum=12, rounds=4):
    """uncross for a finished picture (from lake_champlain_ferry.py): a small plus's left arm takes the colour of the corner above it; keep: pixels never changed."""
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


# ---- the plan of each version: measures and shapes laid by hand (x, row)

PLAN = {
    True: dict(
        wall=32, stove=(32, 59), grid=(34, 56, 20),
        win=(4, 0, 28, 23, 12, 24),
        sky=[(0, 5.0), (12, 6.6), (23, 8.2)],
        far=[([(4, 18), (14, 17), (28, 18)], 7.4)],
        hill=dict(skyline=[(3, 22.5), (12, 22), (17, 20), (23, 17), (29, 14)], foot=24, haze=0.6, seed=11, mix=(0.10, 0.18, 0.55)),
        outside=dict(trunk=[(27, 24, 27, 11, 2)], billows=[(27, 3, 4), (24, 7, 3), (29, 9, 3), (23, 1, 3), (27, 11, 2.6)], ramp='vt_scarlet', seed=3),
        jug=(10, 23, 1.0),
        cakes=[(24.5, 38.6, 4.95, 2.1, 1), (36, 38.3, 4.95, 2.1, 2), (29, 47.0, 7.45, 3.2, 3), (48, 47.0, 7.45, 3.2, 4)],
        plate=(9.5, 54.4, 9.45, 3.0), stack=(9.5, 52.4, 7.45, 2.3, 4),
        steam=[(24.5, 37, 0.10, 1.9, 24, 21), (36, 36, 0.20, 1.9, 27, 23), (29, 45, 0.06, 2.2, 23, 25)]),
    False: dict(
        wall=36, stove=(36, 61), grid=(39, 58, 18),
        win=(4, 0, 59, 29, 24, 30),
        sky=[(0, 4.6), (4, 5.2), (24, 6.4), (29, 7.2)],
        far=[([(4, 27), (30, 26), (59, 25)], 7.0)],
        hill=dict(skyline=[(3, 27), (12, 26), (20, 28), (34, 27), (44, 26), (50, 22), (55, 19), (60, 17)], foot=29, haze=0.6, seed=13, mix=(0.10, 0.18, 0.55)),
        outside=dict(trunk=[(58, 29, 58, 14, 2)], billows=[(58, 3, 4), (55, 9, 3), (60, 11, 3), (54, 2, 3), (57, 16, 3), (60, 20, 3), (56, 22, 2.6)], ramp='vt_scarlet', seed=3),
        jug=(9, 29, 0.8),
        cakes=[(23.5, 43.0, 4.7, 1.8, 1), (35, 42.8, 4.7, 1.8, 2), (27, 49.5, 6.45, 2.8, 3), (45, 49.5, 6.45, 2.8, 4)],
        plate=(7.5, 57.0, 7.45, 2.5), stack=(7.5, 55.2, 5.6, 1.8, 4),
        steam=[(23.5, 41, 0.10, 1.7, 11, 21), (35, 40, 0.18, 1.7, 11, 23), (27, 47, 0.05, 2.0, 15, 25)]),
}

_STILL = {}


def still(art):
    """Everything that never moves: the room, the stove, the griddle, three cakes, the plate."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        wall(T, P)
        window(T, P)
        jug(T, *P['jug'], P['win'][5])
        stove(T, P)
        griddle(T, P)
        for cx, cy, rx, ry, seed in P['cakes'][:-1]:
            cake(T, cx, cy, rx, ry, seed)
        before = T.copy()
        plate(T, *P['plate'])
        stack(T, *P['stack'])
        T.front = (T.step != before.step) | (T.name != before.name)                      # the plate and its stack stand nearer than the steam
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def scene(art, q):
    """The still picture and the movers at story pose q: (behind the steam, in front of it)."""
    P = PLAN[art]
    T = still(art).copy()
    near = Tones()
    cx, cy, rx, ry, seed = P['cakes'][-1]
    rise, f, back, lift, drift = flip_at(q)
    back = REST[art] if back is None else min(REST[art], back)
    tip, row = cx - 0.45 * rx + TRAVEL[0] * back, cy + TRAVEL[1] * back
    turner(T, near, int(round(tip)), int(round(row)) - (1 if rise else 0), lift, art)
    if rise:
        cake(near, cx + drift, cy - rise, rx, ry * f, seed, lying=False)
    else:
        cake(T, cx, cy, rx, ry, seed)
    return T, near


def frame_at(p, art):
    """The picture at pose p (the panel's order): story pose (p + Q0) mod BEATS."""
    q = (p + Q0) % BEATS
    im = np.zeros((N, N, 3))
    T, near = scene(art, q)
    T.lay(im)
    im, veiled = steam(im, PLAN[art], p, q, still(art).front, art)
    im = uncross_rgb(im, keep=~veiled)                                                 # a wisp between two cakes can leave a faint plus
    near.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'griddle')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(46, 101)) >= 4.55
    skies = {'kitchen window': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
