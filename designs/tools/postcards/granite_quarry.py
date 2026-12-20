"""granite-quarry: Granite Quarry, a vast stepped quarry of pale grey granite with a green pool at the bottom, a derrick, a truck like a toy, red hills round the rim; Vermont, on a 64x64 LED panel.

The picture. A clear October morning at a deep granite quarry in Vermont, seen from its rim with the sun low on the left behind us. The pit falls 80 m from the rim to its floor, and its sheer cut
walls of pale grey granite step down in benches of uneven height and width, each wall scored by the drill lines it was split along, long faint parallel verticals evenly spaced and all of one length
on each bench face, with a few straight rust stains running down from seams under the taller benches and a dark wet foot where the walls meet the water. The left wall is in shade and throws a long blue diagonal shadow across the far wall. Cut blocks and rubble lie about on the benches. At the bottom a pool of
green-teal water fills the deepest cut, jade where the sun reaches into it and deep teal in the walls' shadow; it mirrors the far wall in broken level bands, a pale line runs along its edge, and
the wind raises small pale streaks of ripples on it. On the right a working shelf 40 m down stands out over the pool. On it stands a
guy derrick as at Barre: a tall steel mast and its boom rising from one shared foot in a narrow V, the boom pivoting at the mast's foot and climbing steeply out toward the pool to a tip well
below the mast's top, the topping cable from the top down to the tip, the hoist falling from the tip, and four guy cables fanning from the top back to the rim, all of them thin and faint.
From the derrick's foot a haul road of pale tan crushed stone, its edge lit, climbs to the right along the foot of the bench behind the shelf, and a yellow dump truck, its tipper body behind and its cab in front with a small dark window,
is near its top, clear of the derrick, tiny against the walls, a pale plume of dust hanging over the road behind it. Round the rim the woods stand 8-16 m tall, a ragged canopy of red, orange and gold in
broad drifts, with darker gaps where the crowns part and dark spruce spires among them; between the trees and the lip bare pale rim stone shows, broken. Hazy hills lie behind under a
clear blue sky. There is no lettering and there are no
people.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a granite block lies on the shelf under the boom's tip, the hoist line hanging straight above it, and the
quarry is still but for the ripples. The block rises slowly off the shelf, its shadow sliding out from under it, hangs for a moment, and is let down as slowly onto the same spot; then the
quarry is quiet again until the loop ends.

The face. The sky holds the clock and the date; the rim and its woods lie below row 18 at the sides and below row 25 in the middle (the trees there stand no higher, so the sky stays
clear behind the date), and nothing between columns 10 and 54 above row 28 moves. The face looks from the same eye with a wider lens, so the pool lies along the bottom and the derrick
and truck stand at the bottom right; its woods are a step darker than the art's.

Scale. One camera for each version, the eye 2 m above the rim's edge, with a pinhole lens of 46 px (art) or 34 px (face) to a unit of depth. The pit is 80 m deep to its floor and its walls
stand 50-60 m above the pool; the far wall is 80-100 m away, at about 0.5 px a metre in the art (60 m of wall about 30 rows) and 0.4 on the face. The derrick stands 40 m below the rim
and 45 m away: its mast is 34 m and its boom 26 m at 62 degrees, so the mast is 35 rows in the art (26 on the face) and the boom's tip 11 rows below its top; the block (3.6 by 1.6 m) is
5 by 3 px. The truck is 49 m away, at 0.94 px a metre in the art and 0.70 on the face: 8 m long and 3.5 m high, it is 8 by 4 px in the art and 6 by 3 on the face.

Ramps: the series' vt_* ramps and text pairs from the opener (covered-bridge-brook), with `vt_quarry_pool` (water from deep teal to sky) and `vt_quarry_rust` (rust stains) added here.
Helpers: `Pit` (the quarry as a heightfield on a half-metre grid, laid from hand-drawn cuts, pools, ramps and blocks, with the rim's trees standing on it, and traced pixel by pixel into
bench tops, wall faces, water and woods, with a second trace toward the sun for shadow), `View` (the camera), `stone` (granite: lit and shaded faces, drill lines, rust stains, pale lips), `woods` (a ragged canopy of irregular
crown clumps, colour in drifts, spruce spires, a broken edge at the lip), `derrick` (mast, boom, guys and topping line drawn from their measures, with their shadows), `block`, `truck`,
`dust`, `ripples` (wind streaks that slide in lanes and come back once a loop)
and `unplus` (breaks a small plus where a cable crosses a pale lip, never the cable)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'granite-quarry'
FRAMES, SPEED = 48, 200
META = {"title": "Granite Quarry", "category": "nature",
        "description": "A deep granite quarry in Vermont seen from its rim in low October sun: sheer pale grey walls and benches stepping down to a green pool, a derrick slowly lifting a block, "
                       "a truck like a toy on a bench road, and red and gold hills round the rim. #vermont #autumn #pixelart"}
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



def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on



pk.register_ramps({
    # the quarry's pool: deep jade (0-2), green teal (3-5), the sky in the water, bluer (6-8), glint (9-10)
    'vt_quarry_pool': pk.make_ramp(['#061A20', '#0C3840', '#15605C', '#2C8A80', '#7CB8C4', '#DAEEF2']),
    # rust stains on the granite: blue grey shade (0-2), rust brown (3-5), ochre in the sun (6-8), pale (9-10)
    'vt_quarry_rust': pk.make_ramp(['#20202E', '#463A44', '#76584A', '#A47A52', '#C8A276', '#ECD8BC']),
})
FINE = FINE + ('vt_quarry_pool',)


# ---- the light: a clear low October sun behind us on the left, 26 degrees up (in the camera's x, up, depth; turned into the quarry's measures by the camera's yaw)

SUN_CAM = np.array([-0.62, 0.62, -0.48])
SUN_CAM = SUN_CAM / np.linalg.norm(SUN_CAM)


# ---- the quarry, a height field in metres: u across, v away from the near rim, y up from the rim

CELL, U0, V0, NU, NV = 0.5, -60.0, -30.0, 520, 440


def inside(pts, U, V):
    """The grid cells whose middles lie inside a polygon of (u, v) corners."""
    on = np.zeros(U.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > V) != (yj > V)) & (U < (xj - xi) * (V - yi) / (yj - yi) + xi)
        j = i
    return on


class Pit:
    """The quarry as heights on a grid of half-metre cells: the ground at 0 round it, each cut a rectangle sunk to its own level (later cuts inside earlier ones, so the walls stand sheer
    and the benches between them are as wide as the cuts leave them), blocks and rubble standing on the benches, and a ramp road. Water stands at WL in whatever lies below it."""

    def __init__(self, P):
        self.P = P
        H = np.zeros((NV, NU))
        uu = U0 + CELL * (np.arange(NU) + 0.5)
        vv = V0 + CELL * (np.arange(NV) + 0.5)
        U, V = np.meshgrid(uu, vv)
        for u0, u1, v0, v1, y in P['cuts']:
            H[(U >= u0) & (U < u1) & (V >= v0) & (V < v1)] = y
        for pts, y in P['pools']:
            H[inside(pts, U, V)] = y
        self.cut = H < -0.01
        # ramps: (u0, u1, v0, v1, height at the start, height at the end, the axis they climb along)
        self.road = np.zeros((NV, NU), bool)
        self.rut = np.zeros((NV, NU), bool)
        for u0, u1, v0, v1, ya, yb, ax in P['ramps']:
            on = (U >= u0) & (U < u1) & (V >= v0) & (V < v1)
            k = (U - u0) / (u1 - u0) if ax == 'u' else (V - v0) / (v1 - v0)
            H[on] = (ya + (yb - ya) * k)[on]
            self.road |= on
            # two wheel ruts a truck's track apart, along the road
            a, w = (V, (v0 + v1) / 2) if ax == 'u' else (U, (u0 + u1) / 2)
            if ax == 'u':
                self.rut |= on & ((np.abs(a - (w - 1.1)) < 0.3) | (np.abs(a - (w + 1.1)) < 0.3))
        self.block = np.zeros((NV, NU), bool)
        for u0, u1, v0, v1, h in P['blocks']:
            on = (U >= u0) & (U < u1) & (V >= v0) & (V < v1)
            H[on] = H[on] + h
            self.block |= on
        # the woods round the rim: trees 8-16 m tall standing back from the lip by 1.5-5 m (ragged, so pale rim stone shows between), their crowns a rough surface; none on the
        # near rim we stand on
        reach = np.full(H.shape, 99.0)
        grow = self.cut.copy()
        for k in range(1, 12):
            grow = grow | np.roll(grow, 1, 0) | np.roll(grow, -1, 0) | np.roll(grow, 1, 1) | np.roll(grow, -1, 1)
            reach[grow & (reach > 98)] = k * CELL
        back = 1.5 + 3.5 * vn(U, V, 7.0, 31)
        self.tree = ~self.cut & (V >= 17.0) & (reach >= back)
        crown = 8.0 + 6.0 * vn(U, V, 6.0, 33) + 2.5 * vn(U, V, 1.6, 34)
        H[self.tree] = crown[self.tree]
        self.WL = P['WL']
        self.H = H
        # the lip of every drop: a cell with a neighbour more than a metre lower
        lo = np.minimum.reduce([np.roll(H, 1, 0), np.roll(H, -1, 0), np.roll(H, 1, 1), np.roll(H, -1, 1)])
        self.lip = (np.maximum(lo, self.WL) < H - 1.0)

    def cells(self, Q):
        j = np.floor((Q[..., 0] - U0) / CELL).astype(int)
        i = np.floor((Q[..., 2] - V0) / CELL).astype(int)
        out = (j < 0) | (j >= NU) | (i < 0) | (i >= NV)
        return np.clip(i, 0, NV - 1), np.clip(j, 0, NU - 1), out

    def trace(self, O, D, tmax=440.0, dt=0.12):
        """March rays from O along D through the heights. kind: 0 a top (bench, rim, block), 1 a wall facing along u, 2 a wall facing along v, 3 water, 9 away (out of the grid: sky
        and the far land). Returns kind, the distance, the cell hit and, for walls, the cell the ray came from (the foot of the wall)."""
        sh = D.shape[:-1]
        D = D.reshape(-1, 3)
        O = np.broadcast_to(np.asarray(O, float), D.shape).copy() if np.ndim(O) == 1 else O.reshape(-1, 3).copy()
        n, H, WL = len(D), self.H, self.WL
        kind, T = np.full(n, 9), np.full(n, np.inf)
        hi, hj, fi, fj = (np.zeros(n, int) for _ in range(4))
        act = np.arange(n)
        pi, pj, _ = self.cells(O)
        t = 0.0
        while len(act) and t < tmax:
            t += dt
            Q = O[act] + t * D[act]
            i, j, out = self.cells(Q)
            he = np.maximum(H[i, j], WL)
            hit = (Q[:, 1] <= he) & ~out
            if hit.any():
                a = act[hit]
                ci, cj, qi, qj = i[hit], j[hit], pi[act][hit], pj[act][hit]
                with np.errstate(divide='ignore', invalid='ignore'):
                    tu = (U0 + CELL * np.maximum(cj, qj) - O[a, 0]) / D[a, 0]
                    tv = (V0 + CELL * np.maximum(ci, qi) - O[a, 2]) / D[a, 2]
                    ty = (he[hit] - O[a, 1]) / D[a, 1]
                both = (ci != qi) & (cj != qj)
                # crossing two cell lines in one step: the ray entered the high cell through the line it crossed into it; the cell between tells which
                mid_u = np.maximum(H[qi, cj], WL)           # crossed u's line first
                mid_v = np.maximum(H[ci, qj], WL)
                y_u = O[a, 1] + tu * D[a, 1]
                y_v = O[a, 1] + tv * D[a, 1]
                via_u = np.where(both, np.where(tu < tv, mid_u >= y_u, ~(mid_v >= y_v)), cj != qj)
                up = np.maximum(H[qi, qj], WL) < he[hit] - 0.35       # a rise of less than a hand's breadth (a ramp's cells) is ground, not a wall
                wet = H[ci, cj] < WL
                k = np.where(wet, 3, np.where(up & via_u, 1, np.where(up & (ci != qi), 2, np.where(up & (cj != qj), 1, 0))))
                tt = np.where((k == 0) | (k == 3), ty, np.where(k == 1, tu, tv))
                tt = np.where(np.isfinite(tt) & (tt > 0), tt, t)
                kind[a], T[a] = k, tt
                hi[a], hj[a], fi[a], fj[a] = ci, cj, qi, qj
            gone = out | hit
            pi[act], pj[act] = i, j
            act = act[~gone]
        r = lambda x: x.reshape(sh)
        return r(kind), r(T), r(hi), r(hj), r(fi), r(fj)

    def lit(self, Q, sun, dt=0.3, reach=260.0):
        """Is each point Q in the sun? March toward it until it rises clear of everything."""
        sh = Q.shape[:-1]
        Q = Q.reshape(-1, 3)
        free = np.ones(len(Q), bool)
        act = np.arange(len(Q))
        top = float(self.H.max()) + 0.5
        t = 0.4
        while len(act) and t < reach:
            R = Q[act] + t * sun
            i, j, out = self.cells(R)
            hit = (R[:, 1] < self.H[i, j]) & ~out
            free[act[hit]] = False
            act = act[~(hit | out | (R[:, 1] > top))]
            t += dt
        return free.reshape(sh)


class View:
    """A pinhole on the near rim: f px per metre at 1 m, the horizon on row H, turned `yaw` degrees to the right of the quarry's v; the eye at (u, y, v)."""

    def __init__(self, f, H, yaw, eye):
        self.f, self.H, self.yaw, self.eye = f, H, np.radians(yaw), np.asarray(eye, float)
        c, s = np.cos(self.yaw), np.sin(self.yaw)
        dx, dy = (XX - 31.5) / f, -(YY - H) / f
        D = np.stack([c * dx + s, dy, -s * dx + c], -1)
        self.D = D / np.linalg.norm(D, axis=-1, keepdims=True)
        self.sun = np.array([c * SUN_CAM[0] + s * SUN_CAM[2], SUN_CAM[1], -s * SUN_CAM[0] + c * SUN_CAM[2]])

    def screen(self, Q):
        """(column, row, depth) of a point in the quarry's measures."""
        d = np.asarray(Q, float) - self.eye
        c, s = np.cos(self.yaw), np.sin(self.yaw)
        x, z = c * d[..., 0] - s * d[..., 2], s * d[..., 0] + c * d[..., 2]
        return 31.5 + self.f * x / z, self.H - self.f * d[..., 1] / z, z

    def row_of(self, D):
        """The row a direction would come out on: for the sky and the far land seen in the water."""
        c, s = np.cos(self.yaw), np.sin(self.yaw)
        z = s * D[..., 0] + c * D[..., 2]
        return self.H - self.f * D[..., 1] / np.maximum(z, 1e-3)


def normals(kind, D):
    n = np.zeros(kind.shape + (3,))
    n[..., 1] = np.where((kind == 0) | (kind == 3), 1.0, 0.0)
    n[..., 0] = np.where(kind == 1, -np.sign(D[..., 0]), 0.0)
    n[..., 2] = np.where(kind == 2, -np.sign(D[..., 2]), 0.0)
    return n


def stone(Pit, kind, Q, hi, hj, fi, fj, lam, sun, seed=3, lens=46.0, eye_v=15.0):
    """The granite's step at each hit, where it is stained with rust, and where it is marked at all (drill lines and stains), from what was hit and how the low sun falls on it.
    Walls: pale grey in the sun, blue grey in shade, with the drill lines of the cut running straight down them, evenly spaced and all of one length on each bench face, one step
    darker and a pixel wide however far the wall stands (lens and eye_v: the camera's, to space them); rust stains running down from a few seams under the benches; and a dark wet foot where they go into
    the water. Tops (benches, blocks, the rim): paler, gritty with rubble, a bright lip along every edge that drops away."""
    u, y, v = Q[..., 0], Q[..., 1], Q[..., 2]
    wall = (kind == 1) | (kind == 2)
    s = np.where(kind == 1, v, u)                     # along the wall
    top = np.minimum(Pit.H[hi, hj], 0.0)             # a wall under the woods stops at the ground, not at the treetops
    foot = np.maximum(Pit.H[fi, fj], Pit.WL)
    seat = np.round(top)
    face = np.where(wall, np.where(sun, 2.6 + 4.6 * lam, 2.3 + 0.4 * (vn(s * 0.6, y * 0.3, 1.0, seed) - 0.5)), 0.0)
    # drill lines: one pixel wide, on the pixel where each line along the wall falls (every 6 m, or 12, 24 or 48 on far walls, so they stand 4 px apart), from the bench's top down 0.6 of its height; none where the wall turns so far
    # from us that they would crowd closer than 4 px (and no stain closer than 3 px to them)
    run = top - y
    dsdx = np.abs(np.gradient(s, axis=-1))
    # on a wall facing us the spacing is set by its distance alone, so it is one spacing for the whole face: 6, 12, 24 or 48 m, whichever stands 4 px apart or more
    across = np.maximum(v - eye_v, 1.0) / lens
    gap = np.where(kind == 2, 6.0 * 2.0 ** np.clip(np.ceil(np.log2(np.maximum(4.0 * across / 6.0, 1e-3))), 0, 3), 6.0)

    def lines(off, apart):
        k = np.floor(s / gap + off)
        return wall & np.roll(wall, 1, -1) & (k != np.roll(k, 1, -1)) & (gap / np.maximum(dsdx, 1e-3) >= apart)
    drill = lines(0.0, 4.0) & (run > 0.3) & (run < 0.6 * np.maximum(1.0, top - foot))
    face = face - 1.0 * drill
    # rust: a few stains bleeding straight down from seams under the taller benches, a pixel wide, halfway between drill lines, each running its own length
    col = np.floor(s / gap + 0.5)
    reach = 4.0 + 12.0 * _hash(col, seat, seed + 4)
    rust = lines(0.5, 6.0) & (top > -36) & (top < -12) & (top - foot >= 8.0) & (_hash(col, seat, seed + 3) < 0.16) & (run > 0.4) & (run < reach)
    face = face - 1.3 * (wall & (foot <= Pit.WL + 0.01) & (y - foot < 1.0))
    flat = np.where(sun, 6.4 + 1.2 * lam, 3.4) + 0.8 * (vn(u * 1.1, v * 1.1, 1.0, seed + 6) - 0.5)
    flat = flat + np.where(Pit.lip[hi, hj], np.where(sun, 1.4, 0.8), 0.0) + 0.6 * Pit.block[hi, hj]
    step = np.where(wall, face, flat)
    return step, rust, drill | rust


def shade_hits(Pit, V, O, D, kind, t, hi, hj, fi, fj):
    Q = O + np.where(np.isfinite(t), t, 0.0)[..., None] * D
    n = normals(kind, D)
    lam = np.clip(n @ V.sun, 0, 1)
    sun = Pit.lit(Q + 0.06 * n, V.sun) & (lam > 0.02)
    step, rust, mark = stone(Pit, kind, Q, hi, hj, fi, fj, lam, sun, lens=V.f, eye_v=float(V.eye[2]))
    return Q, n, lam, sun, step, rust, mark


# ---- the plan of each version: the camera, the cuts, measures and shapes laid by hand

CUTS = [(0, 96, 16, 112, -9), (4, 96, 16, 107, -21), (46, 96, 16, 112, -21), (7, 96, 16, 101, -27), (52, 96, 16, 109, -27), (10, 96, 16, 99, -44),
        (30, 52, 16, 96, -44), (60, 96, 16, 105, -44)]
# the pool's deep cut, hand-laid (u, v); the working shelf on the right, and a bench behind it, 8 m higher
POOLS = [([(7.5, 16), (92, 16), (92, 92), (52, 92), (52, 95.5), (30, 95.5), (30, 93), (10, 93), (10, 70), (7.5, 70)], -80.0),
         ([(58, 16), (96, 16), (96, 67.5), (58, 67.5)], -40.0),
         ([(66, 67.5), (96, 67.5), (96, 92), (66, 92)], -32.0)]
# the haul road: from the shelf it climbs to the right along the foot of the bench behind it, up onto that bench
RAMPS = [(76, 96, 62, 67.5, -40.0, -33.0, 'u')]
# cut blocks and rubble standing on the benches and the shelf (u0, u1, v0, v1, height)
BLOCKS = [(20, 23, 108, 110, 1.6), (34, 35.8, 109, 111, 1.0), (40, 43, 108.5, 110.5, 1.4), (14, 17.6, 102, 104, 1.8), (26, 27.2, 104, 105, 0.8), (44, 47, 102.5, 104.5, 1.6),
          (18, 19.4, 99.3, 100.6, 1.0), (34, 37.6, 97, 99, 1.6), (48, 49.6, 98, 99.6, 1.2), (88, 90, 109.5, 111.5, 1.2), (92, 95.6, 106, 108, 1.6), (5, 6.6, 60, 63, 1.2),
          (8, 9.6, 80, 82, 1.4),
          (84, 87.6, 59, 60.6, 1.6), (88, 91.6, 52, 53.6, 1.6), (73, 76.6, 45, 46.6, 1.6), (90, 92.4, 44, 47, 2.4), (92.6, 93.6, 45, 46, 0.8),
          (89, 90, 50, 51, 0.6), (71, 72.2, 54, 55, 0.7)]
PLAN = {
    True: dict(view=(46.0, 15.0, -2.0, (66.0, 2.0, 15.0)), cuts=CUTS, pools=POOLS, ramps=RAMPS, blocks=BLOCKS, WL=-60.0,
               sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
               far=[([(0, 7), (12, 5), (26, 6), (40, 4), (54, 6), (64, 5)], 6.8)],
               hill=dict(skyline=[(0, 10), (8, 9), (20, 11), (34, 12), (48, 11), (58, 9), (64, 10)], haze=1.0)),
    False: dict(view=(34.0, 29.0, -2.0, (66.0, 2.0, 15.0)), cuts=CUTS, pools=POOLS, ramps=RAMPS, blocks=BLOCKS, WL=-60.0,
                sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
                far=[([(0, 22), (14, 21), (30, 23), (46, 22), (64, 21)], 6.6)],
                hill=dict(skyline=[(0, 18), (8, 22), (14, 25), (34, 25), (50, 25), (56, 21), (64, 18)], haze=1.0, dim=1.0, cap=True)),
}


def woods(T, region, skyline, seed=11, haze=1.0, dim=0.0):
    """The red, orange and gold woods round the rim and on the hills behind it, as one ragged canopy laid only where the rays leave the quarry: crowns in irregular clumps of smooth
    noise, wider than tall, lit on their upper left toward the low sun and dark in the gaps between them; the colour in broad drifts of scarlet, orange and butter, not crown by crown;
    dark spruce spires standing up through it; a ragged top against the far hills, and a broken edge at the quarry's lip, where pale rim stone shows between the trees and a few crowns
    hang over the drop. haze lifts the far rows toward the sky; dim darkens the whole canopy by that many steps."""
    line = np.round(curve(skyline, XX))
    if not region.any():
        return
    foot = int(np.max(np.nonzero(region)[0]))
    up = np.clip((foot - YY) / max(1.0, foot - float(np.min(line))), 0, 1)

    # crowns: jittered seeds on a staggered grid, each pixel belonging to its nearest seed, measured through a smooth warp so that the clumps come out irregular and run together;
    # a crown is lit toward its upper left and darkens to its edge, and where no crown reaches there is a dark gap
    cw, ch = 4.6, 2.9
    wx = XX + 2.2 * (vn(XX, YY, 3.0, seed + 3) - 0.5)
    wy = YY + 1.6 * (vn(XX, YY, 3.0, seed + 4) - 0.5)
    best = np.full((N, N), 9.0)
    lean = np.zeros((N, N))
    gy0 = np.floor(wy / ch)
    for dj in (-1, 0, 1):
        gy = gy0 + dj
        off = (gy % 2) * 0.5
        gx0 = np.floor(wx / cw - off)
        for di in (-1, 0, 1):
            gx = gx0 + di
            sx = (gx + off + 0.2 + 0.6 * _hash(gx, gy, seed + 5)) * cw
            sy = (gy + 0.2 + 0.6 * _hash(gx, gy, seed + 6)) * ch
            r = 0.75 + 0.5 * _hash(gx, gy, seed + 7)
            d = np.hypot((wx - sx) / (cw * 0.62 * r), (wy - sy) / (ch * 0.66 * r))
            near = d < best
            best = np.where(near, d, best)
            lean = np.where(near, ((sx - wx) / cw + (sy - wy) / ch), lean)    # positive on the crown's upper-left side
    c = np.clip(1.0 - best, 0, 1)
    on = region
    tone = 3.4 + 2.4 * c + 1.8 * np.clip(lean, -0.6, 0.8) + 1.2 * haze * up - dim
    gap = (c < 0.06) | ((c < 0.16) & (lean < -0.2))     # dark where crowns part, on their shaded lower right
    drift = vn(XX / 15.0, YY / 6.0, 1.0, seed + 2) + 0.16 * (vn(XX / 4.0, YY / 3.0, 1.0, seed + 5) - 0.5)
    kinds = (('vt_scarlet', drift < 0.36), ('vt_orange', (drift >= 0.36) & (drift < 0.64)), ('vt_butter', drift >= 0.64))
    for name, m in kinds:
        T.put(on & m & ~gap, name, whole(np.clip(tone, 1.6, 9.0), 2))
    T.put(on & gap, 'vt_scarlet', whole(1.0 + 0.8 * c + 1.2 * haze * up - dim, 1).clip(0.4, 10))
    # the broken edge at the lip: the canopy's lowest row and the one above it, where the rays below go into the quarry
    below = np.roll(region, -1, 0)
    below[-1] = True
    edge = on & ~below
    edge2 = on & np.roll(edge, -1, 0)
    rough = _hash(XX, YY, seed + 7)
    stone = (edge & (vn(XX / 2.5, 0 * YY, 1.0, seed + 8) > 0.55)) | (edge2 & (vn(XX / 2.5, 0 * YY, 1.0, seed + 8) > 0.78))
    T.put(stone, 'vt_granite', whole(np.where(rough > 0.5, 7.4, 6.6), 1))
    hang = np.roll(edge & ~stone, 1, 0) & ~region & (vn(XX / 2.0, 0 * YY, 1.0, seed + 9) > 0.62)
    T.put(hang, 'vt_scarlet', 1.6)
    # spruce spires among the maples, on a jittered grid, taller in the near rows
    inside = on & ~stone
    top = int(np.min(np.nonzero(region)[0]))
    for row in range(top + 4, foot + 1, 5):
        for col in range(-2, N + 2, 8):
            h = _hash(col, row, seed + 11)
            if h < 0.4:
                x = col + int(3 * _hash(col, row, seed + 12))
                if 0 <= x < N and inside[min(row, N - 1), x]:
                    spire(T, x, row, 3 + 3 * (1 - float(up[min(row, N - 1), x])) * _hash(col, row, seed + 13), inside=inside, haze=0.6 * haze * float(up[min(row, N - 1), x]))


# ---- the derrick, the block it lifts and the truck, in the quarry's measures

# a guy derrick as at Barre: a tall steel mast, the boom pivoting from the mast's own foot and rising steeply to a tip well below the mast's top, the topping cable from top to tip,
# and guy cables fanning from the top back to the rim
DERRICK = dict(foot=(74.0, -40.0, 60.0), mast=34.0, boom=26.0, luff=62.0, slew=(-0.97, -0.24), heel=1.0,
               guys=((104.0, 0.0, 30.0), (106.0, 0.0, 56.0), (103.0, 0.0, 84.0), (92.0, 0.0, 116.0)))
LANDING = -40.0                         # the block lies on the shelf, at its far corner by the drop
BLOCK = (3.6, 1.6, 1.6)                 # the block: long along u, deep along v, tall


def derrick_points(D=DERRICK):
    """The mast's foot and top, the boom's heel and tip, in metres."""
    F = np.array(D['foot'])
    M = F + np.array([0.0, D['mast'], 0.0])
    Hh = F + np.array([0.0, D['heel'], 0.0])
    a = np.radians(D['luff'])
    d = np.array([D['slew'][0], 0.0, D['slew'][1]])
    d = d / np.linalg.norm(d)
    tip = Hh + D['boom'] * (np.cos(a) * d + np.array([0.0, np.sin(a), 0.0]))
    return F, M, Hh, tip


def lift_at(p):
    """How many rows the block stands above its bed at pose p: still until pose 6, up over eight poses, held four, down over eight, then still to the loop's end."""
    if p < 6 or p >= 26:
        return 0
    if p < 14:
        return int(round(5 * ease((p - 5) / 8.0)))
    if p < 18:
        return 5
    return int(round(5 * ease((26 - p) / 8.0)))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        V = View(*P['view'])
        Pit_ = Pit(P)
        sky(T, P['sky'])
        far_hills(T, P['far'], int(P['view'][1]) + 4)
        kind, t, hi, hj, fi, fj = Pit_.trace(V.eye, V.D)
        Q, n, lam, sun, step, rust, mark = shade_hits(Pit_, V, V.eye, V.D, kind, t, hi, hj, fi, fj)
        # a wall face is the quarry's however high its top: only bench tops and faces at the ground's own level count as the rim's land
        cut = (Pit_.cut[hi, hj] | (np.nan_to_num(Q[..., 1], nan=1.0) < -0.3)) & (kind < 9)
        land = (kind < 9) & ~cut
        trees = land & Pit_.tree[hi, hj]
        ledge = land & ~trees                       # the bare rim between the trees and the lip
        hills = (kind == 9) & (YY >= np.round(curve(P['hill']['skyline'], XX)))
        if 'cap' in P['hill']:
            # the face keeps the sky clear behind the clock and date: the trees stand no higher than its skyline there, raggedly
            trees = trees & (YY >= np.round(curve(P['hill']['skyline'], XX) + 1.4 * vn(XX, 0 * YY, 2.0, 37) - 0.4))
        woods(T, trees | hills, P['hill']['skyline'], haze=P['hill']['haze'], dim=P['hill'].get('dim', 0.0))
        T.put(ledge, 'vt_granite', whole(np.where(sun, 7.0, 4.6) + 0.6 * (vn(XX, YY, 1.5, 35) - 0.5), 2))
        rock = cut & (kind != 3)
        road = Pit_.road[hi, hj] & (kind == 0) & rock          # the bench road up to the rim: crushed granite, laid as the benches are
        T.put(rock & ~rust, 'vt_granite', whole(step, 2))
        T.put(rock & rust, 'vt_quarry_rust', whole(step + 0.6, 2))
        # the haul road: crushed granite gone tan with dust, its two wheel ruts darker
        T.put(road, 'vt_dirt', np.where(sun, 7.4, 4.6) - 0.8 * Pit_.rut[hi, hj] + np.where(Pit_.lip[hi, hj], np.where(sun, 1.6, 1.0), 0.0))
        # the pool: what the water mirrors, traced again, laid on the pool's own ramp
        wet = kind == 3
        R = V.D * np.array([1.0, -1.0, 1.0])
        k2, t2, hi2, hj2, fi2, fj2 = Pit_.trace(Q, R)
        Q2, n2, lam2, sun2, step2, rust2, _ = shade_hits(Pit_, V, Q, R, k2, t2, hi2, hj2, fi2, fj2)
        sky_in = (k2 == 9) | ~Pit_.cut[hi2, hj2]
        deep = Pit_.H[hi, hj] < Pit_.WL - 4
        # the water's own green where the sun reaches into it, deep teal in the walls' shadow, paler over the shelf under it; what it mirrors laid over that in broken level bands
        bright = Pit_.lit(Q + np.array([0.0, 0.05, 0.0]), V.sun)
        body = np.where(bright, 5.8, 3.4) + np.where(deep, 0.0, 0.8) + 0.5 * (vn(XX / 9.0, YY / 3.0, 1.0, 63) - 0.5)
        mirror = np.where(sky_in, 7.6, 1.0 + 0.72 * step2)
        band = vn(XX / 7.0, YY / 1.2, 1.0, 61) > 0.42
        pool = body + np.where(band, 0.4, 0.15) * (mirror - body)
        T.put(wet, 'vt_quarry_pool', whole(pool, 4))
        # a pale line where the water meets the walls
        edge = wet & np.roll(rock & ~road, 1, 0)
        T.put(edge, 'vt_quarry_pool', whole(np.where(np.roll(sun, 1, 0), 7.6, 5.2), 4))
        T.V, T.Pit, T.kind, T.Q, T.sun, T.wet, T.rock, T.bright, T.mark = V, Pit_, kind, Q, sun, wet, rock, bright & wet, mark & rock
        T.t = np.where(np.isfinite(t), t, 1e9)
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def segment(T, V, A, B, ramp, step, keep_behind=True, darken=None, wide=None, only=None):
    """A straight member from A to B (metres), drawn where it stands in front of what the pixel shows: one pixel wide, or with wide=step a second column on its right in that
    (shaded) step. darken: instead of a tone, darken what lies behind by that many steps (a cable). only: a mask it is drawn on, no further."""
    ca, ra, za = V.screen(A)
    cb, rb, zb = V.screen(B)
    pts = pk.line(ca, ra, cb, rb)
    for i, (x, y) in enumerate(pts):
        if not (0 <= x < N and 0 <= y < N):
            continue
        k = i / max(1, len(pts) - 1)
        z = za + (zb - za) * k
        d = z / max(1e-6, float(V.D[y, x] @ np.array([np.sin(V.yaw), 0.0, np.cos(V.yaw)])))
        if keep_behind and d > T.t[y, x] + 0.5:
            continue
        if only is not None and not only[y, x]:
            continue
        if darken is not None:
            T.step[y, x] = max(0.3, T.step[y, x] - darken)
        else:
            T.dot(x, y, ramp, step)
            T.keep[y, x] = True
            if wide is not None and x + 1 < N:
                T.dot(x + 1, y, ramp, wide)
                T.keep[y, x + 1] = True


def ground_shadow(T, V, A, B, y0, drop=2.0):
    """The shadow of a member from A to B cast by the sun onto the level y0, darkening what lies there."""
    s = V.sun
    a = A - s * (A[1] - y0) / s[1]
    b = B - s * (B[1] - y0) / s[1]
    ca, ra, _ = V.screen(a)
    cb, rb, _ = V.screen(b)
    for x, y in pk.line(ca, ra, cb, rb):
        if 0 <= x < N and 0 <= y < N and T.rock[y, x] and abs(T.Q[y, x, 1] - y0) < 0.6:
            T.step[y, x] = max(0.4, T.step[y, x] - drop)


def derrick(T, V, art):
    """The guy derrick on the shelf: a steel mast and its boom from one shared foot, the boom rising steeply out toward the pool, both two pixels wide in rusted steel, lit on the left;
    the topping cable from the mast's top down to the boom's tip; four guy cables fanning from the top to the rim, faint; and the shadows of mast and boom on the shelf."""
    F, M, Hh, tip = derrick_points()
    for g in DERRICK['guys']:
        segment(T, V, M, np.array(g), None, None, darken=1.5, only=T.rock)
    segment(T, V, M, tip, None, None, darken=1.8)
    ground_shadow(T, V, F, M, F[1])
    ground_shadow(T, V, Hh, tip, F[1], drop=1.6)
    segment(T, V, F, M, 'vt_quarry_rust', 5.0, wide=3.2)
    segment(T, V, Hh, tip, 'vt_quarry_rust', 5.6, wide=3.6)
    # the foot: a low dark housing for the bull wheel the mast turns on
    c, r, _ = V.screen(F)
    for dx in (-1, 0, 1, 2):
        T.dot(c + dx, r, 'vt_weathered', 1.2 if dx in (-1, 2) else 0.8)
        if 0 <= int(round(r)) < N and 0 <= int(round(c + dx)) < N:
            T.keep[int(round(r)), int(round(c + dx))] = True


BLOCK_ROWS = ['ttttt',
              'ffffs',
              'ffffs']
# the dump truck, side on, climbing to the right: the tipper body behind, its top edge lit and its tail sloped; the cab in front with a dark window; tandem wheels under the body
TRUCK = ['.TTTT.cc',
         'BBBBBywy',
         'bbbbbyyy',
         '.oo.o.o.']
# the same truck at the face's scale (0.69 px a metre against the art's 0.94): 6 px by 3 rows
TRUCK_FACE = ['.TTT.c',
              'bBBByw',
              '.oo.o.']
TRUCK_INK = dict(T=('vt_cloth_yellow', 7.6), B=('vt_cloth_yellow', 5.4), b=('vt_cloth_yellow', 3.8), c=('vt_cloth_yellow', 7.0), y=('vt_cloth_yellow', 5.8),
                 w=('vt_steel', 0.6), k=('vt_steel', 1.2), o=('vt_steel', 0.6))


def block(T, V, p):
    """The granite block under the boom's tip, raised by lift_at(p) rows; the hoist line from the tip down to it; its shadow on the shelf, which slides away as it rises."""
    F, M, Hh, tip = derrick_points()
    up = lift_at(p)
    bed = np.array([tip[0], LANDING, tip[2]])
    c, r, z = V.screen(bed)
    x0, foot = int(round(c - 2)), int(round(r))
    pxm = V.f / z
    # the shadow on the bed, thrown away from the sun by the height it stands at
    h = up / pxm
    sh = bed - V.sun * h / V.sun[1]
    sc, sr, _ = V.screen(sh)
    if up:
        for dx in range(5):
            for dy in (0, 1):
                xx, yy = int(round(sc - 2)) + dx, int(round(sr)) - dy
                if 0 <= xx < N and 0 <= yy < N and T.rock[yy, xx]:
                    T.step[yy, xx] = max(0.4, T.step[yy, xx] - 2.0)
    top = foot - up - len(BLOCK_ROWS) + 1
    tc, tr, _ = V.screen(tip)
    for y in range(int(round(tr)) + 1, top):
        x = int(round(tc))
        if 0 <= x < N and 0 <= y < N:
            T.step[y, x] = max(0.4, T.step[y, x] - 2.0)              # a thin wire: the wall behind it a little darker
            T.keep[y, x] = True
    if not up:
        for dx in range(5):
            xx, yy = x0 + dx, foot + 1
            if 0 <= xx < N and 0 <= yy < N and T.rock[yy, xx]:
                T.step[yy, xx] = max(0.4, T.step[yy, xx] - 2.4)
    T.sprite(BLOCK_ROWS, x0, foot - up, dict(t=('vt_granite', 8.4), f=('vt_granite', 4.2), s=('vt_granite', 2.2)))
    T.keep[max(0, foot - up - 2):max(0, foot - up + 1), max(0, x0):max(0, x0 + 5)] = True


def truck(T, V, art):
    """The dump truck on the haul road near its top, climbing to the right, drawn from its measures: 8 m long and 3.5 m high, so 8 by 4 in the art and 6 by 3 on the face."""
    F = np.array(PLAN_TRUCK)
    c, r, z = V.screen(F)
    rows = TRUCK if art else TRUCK_FACE
    x0, foot = int(round(c - len(rows[0]) // 2)), int(round(r))
    T.sprite(rows, x0, foot, TRUCK_INK)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.' and 0 <= foot - len(rows) + 1 + j < N and 0 <= x0 + i < N:
                T.keep[foot - len(rows) + 1 + j, x0 + i] = True


PLAN_TRUCK = (90.0, -35.1, 64.75)     # on the haul road, near its top


def dust(T, V, art, p):
    """The pale dust the truck has raised, hanging over the road behind it (downhill, to the left): one soft plume from the road to two metres up, thickest at the tail and thinning
    away from it, its density breathing slowly along it in a wave that runs back once a loop."""
    u0, h0, v0 = PLAN_TRUCK
    tail = u0 - 4.2
    seen = set()
    for d in np.arange(0.0, 8.0, 0.25):
        u = tail - d
        h = -40.0 + 7.0 * (u - 76.0) / 20.0
        k = d / 8.0
        for lift in (1.0, 1.8, 2.6):
            x, y, _ = V.screen(np.array([u, max(-40.0, h) + lift + 0.6 * k, v0]))
            x, y = int(round(x)), int(round(y))
            if (x, y) in seen or not (0 <= x < N and 0 <= y < N) or T.keep[y, x] or T.kind[y, x] == 3:
                continue
            seen.add((x, y))
            wave = 0.5 + 0.5 * np.cos(2 * np.pi * (p / BEATS + d / 4.0))
            thick = (1 - k) * (1.0 - 0.3 * (lift - 0.5)) * (0.65 + 0.35 * wave)
            if thick > 0.3:
                T.dot(x, y, 'vt_dirt', min(9.8, 8.4 + 1.6 * thick))
                T.keep[y, x] = True


def ripples(T, p, seed=67, period=16):
    """Wind ripples on the pool: short pale level streaks, the sky caught on the little waves, in lanes two rows apart, each lane at its own phase, sliding one pixel every
    second pose, 16 px over the 32 poses, so each comes back to its place once a loop; fewer near the walls."""
    lane = np.floor(YY / 2.0)
    ph = _hash(lane, 0 * lane, seed) * period
    z = ((XX - (p // 2) * np.where(lane % 2 == 0, 1, -1) + ph) % period) / period
    away = np.ones((N, N))
    for k in (1, 2, 3):
        away = away * (np.roll(T.wet, k, 0) & np.roll(T.wet, k, 1) & np.roll(T.wet, -k, 1))
    on = T.wet & (YY % 2 == 0) & (z < 0.2) & (away > 0) & (vn(XX / 6.0, YY / 2.0, 1.0, seed + 1) > 0.35)
    T.step = np.where(on, np.minimum(9.0, T.step + 1.75), T.step)


def scene(art, p=0):
    T = still(art).copy()
    V = T.V
    ripples(T, p)
    T.keep = np.zeros((N, N), bool)
    dust(T, V, art, p)
    truck(T, V, art)
    derrick(T, V, art)
    block(T, V, p)
    # where a member or the hoist line crosses a pale lip it makes a small plus: break the lip there, never the members
    # no rust stain touching a member, where it would read as a bracket on the steel
    near = T.keep | np.roll(T.keep, 1, 1) | np.roll(T.keep, -1, 1) | np.roll(T.keep, 2, 1) | np.roll(T.keep, -2, 1)
    stain = near & ~T.keep & (T.name == T.index('vt_quarry_rust'))
    T.name[stain] = T.index('vt_granite')
    unplus(T, T.keep)
    return T


def unplus(T, keep, lum=12, rounds=6):
    """Break every small plus of five pixels that stands out from its four corners, as `uncross` does, but by changing whichever of its pixels is not kept (an arm, else the
    middle): it takes the tone of the corner beside it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = list(zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))))
        if not hits:
            return
        for y, x in hits:
            cy, cx = y + 1, x + 1
            for (ay, ax), (by, bx) in (((cy, cx - 1), (cy - 1, cx - 1)), ((cy, cx + 1), (cy + 1, cx + 1)), ((cy - 1, cx), (cy - 1, cx + 1)), ((cy + 1, cx), (cy + 1, cx - 1)),
                                       ((cy, cx), (cy - 1, cx - 1))):
                if not keep[ay, ax]:
                    T.step[ay, ax], T.name[ay, ax] = T.step[by, bx], T.name[by, bx]
                    break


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'derrick')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'vermont afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
