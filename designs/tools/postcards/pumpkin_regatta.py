"""pumpkin-regatta: people paddle hollowed-out giant pumpkins across a harbour in daft hats, one going in circles, a crowd on the dock; Vermont, on a 64x64 LED panel.

The picture. A clear October afternoon on a small Vermont harbour, the sun low on the left. Across the still blue water a hillside of maples rises in scarlet, orange and butter yellow under a
clear sky, dropping on the right to a low shore under pale far hills; its colour lies in broken bands in the water under the far shore. Three giant pumpkins, hollowed out and afloat, each
2.4 m across, ribbed, a stalk stump at one side and the opening cut in the top, carry one paddler each, sitting inside with their upper body showing, in a life jacket and a daft soft hat, a
double paddle in their hands. Nearest, a paddler in a wobbly gold felt crown paddles on one side only and turns slowly round and round where they are, a ring of ripples round them. Behind,
two racers paddle steadily left, one in a teal bobble hat and one in a floppy pink sun hat, each with a small wake opening behind it. On the right a level plank dock on evenly spaced posts
runs out from the shore, and a small crowd stands along its rail watching. No face is carved in any pumpkin.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The two racers paddle left, stroke by stroke, one side then the other, each crossing the whole panel once a
loop (64 px, 2 px a pose) and coming in again from the right; the far one's beat runs a frame ahead, so the two never step on the same frames. The near pumpkin makes one full slow turn a
loop in eight headings, its paddler seen from the side, the front, the other side and the back in turn, the stalk swinging round with it, while it drifts round a small circle; its heading
changes on the frames the racers hold. A child on the dock raises an arm for a while and lowers it again.

The face. The sky holds the clock; the hills stay low between the side columns, and everything that moves stays below row 28.

Scale (a person is 1.7 m). One camera per version, f = 100 px, the eye 4.5 m over the water (art) or 4.2 m (face); a thing whose waterline lies r rows under the horizon is drawn at
r / eye px a metre, and each pumpkin is drawn at its paddler's scale. Art: the turning pumpkin 9 px a metre (22 px across), the near racer 5.5, the far racer 4.5, the dock and crowd 3
(a grown-up 6 rows). Face: 6, 4.5, 3 and 2.6. The turning pumpkins sit a row or two lower than their scale gives, so the racers pass clear behind them.

Ramps: the series' vt_* ramps and text pairs, copied from covered_bridge_brook.py on vermont-a, with its helpers `Tones`, `poly`, `curve`, `uncross`, `inks`, `vn`, `whole`, `colours`, `beat`,
`sky`, `far_hills`, `hill` and `hill_crowns`, `spire`, `line_mask`. New here: `vt_regatta_water` (harbour blue in clear daylight), `harbour` (the water in broad ragged bands with the hills'
broken mirror), `dock` (deck, fascia, posts and rail), `crowd`, `pumpkin` (a giant pumpkin boat from its measures: ribs lit by the low sun, the cut opening and its lip, a stalk stump, a
broken reflection), the `PADDLERS` and `TURNER` sprites, `paddle` (a double paddle that stays 22 to 40 degrees off level), `wake` and `rings`, and the story in `racer_at` and `turner_at`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pumpkin-regatta'
FRAMES, SPEED = 48, 200
META = {"title": "Pumpkin Regatta", "category": "creative",
        "description": "Paddlers in daft hats race hollowed-out giant pumpkins across a Vermont harbour in low October sun, one going round in circles, a crowd watching from the dock under red and gold hills. "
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


# ---- the light: a clear low October sun on the left, a little beyond the bridge, 18 degrees up

SUN = np.array([-0.88, 0.32, 0.08])
SUN = SUN / np.linalg.norm(SUN)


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


def hill_crowns(skyline, foot, seed=11, cell=(4.2, 3.0), mix=(0.18, 0.22, 0.42), size=1.0):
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
                r = (1.7 + 1.0 * float(_hash(cx, cy, seed + 3)) + 0.5 * low) * size
                out.append((cx, cy, r, kind))
            x += cw
        y += ch
        row += 1
    # butter crowns stand alone: one touching an earlier butter crown turns orange, so the gold lies in separate clusters and never joins into a stroke that reads as a letter
    for i, (cx, cy, r, kind) in enumerate(out):
        if kind == 2 and any(k == 2 and np.hypot(cx - x2, cy - y2) < 1.15 * (r + r2) for x2, y2, r2, k in out[:i]):
            out[i] = (cx, cy, r, 1)
    return out


def hill(T, skyline, foot, seed=11, haze=0.0, cell=(4.2, 3.0), mix=(0.18, 0.22, 0.42), size=1.0):
    """A hillside of maples behind the bridge, from its skyline of (x, row) points down to row `foot`. Under all, crimson shade; over it each crown a dome a little wider than tall, lit at its upper
    left (the low sun is behind us on the left), shaded at its lower right, its edge knobbed; spruce spires stand narrow and dark among them. haze lifts the far top toward the sky."""
    line = curve(skyline, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    up = np.clip((foot - YY) / max(1.0, foot - float(np.min(line))), 0, 1)
    T.put(on, 'vt_scarlet', whole(1.4 + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 9) + haze * up, 2))
    crowns = hill_crowns(skyline, foot, seed, cell, mix, size)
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




pk.register_ramps({
    # harbour water in clear October daylight: ink (0-1), deep blue (2-4), blue (5-6), the sky lying in it (7-8), shine (9-10)
    'vt_regatta_water': pk.make_ramp(['#0A1A3A', '#163C6A', '#245E92', '#3C80B4', '#74AAD2', '#CCE2EE']),
    # a pumpkin's reflection in that water: navy (0-2), slate plum (3-4), dull rust (5-6), muted orange (7-10)
    'vt_regatta_mirror': pk.make_ramp(['#142448', '#2C3460', '#523E62', '#7A4C58', '#A2644E', '#C88A5E']),
})
FINE = FINE + ('vt_regatta_water',)


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on


# ---- the harbour: water, the hills' broken mirror, the shore

def harbour(T, P, seed=5):
    """The harbour below the far shore in broad ragged bands: a base by row (the sky lying pale in the far water, deeper blue toward us), broken into level bands two to four rows deep whose ends
    wander (each band's own noise along x), so nothing closes into a shape. Under the shore the hills lie in the water for a few rows, broken into level runs and slid a column here and there,
    darker and fading with depth; a pale line marks the waterline."""
    top = P['shore']
    rows = np.interp(YY, [r for r, _ in P['water']], [v for _, v in P['water']])
    band = np.zeros((N, N))
    y, k = top + 1, 0
    while y < N:
        thick = 2 + int(3 * float(_hash(k, 1, seed)))
        amp = (0.7 if k % 2 else -0.6) * (0.6 + 0.6 * float(_hash(k, 2, seed)))
        keep = vn(XX + 13 * k, 0 * XX + k, 7.0 + 3 * float(_hash(k, 3, seed)), seed + k) > 0.42
        here = (YY >= y) & (YY < y + thick)
        band = np.where(here & keep, amp, band)
        y += thick
        k += 1
    s = rows + band + 0.25 * (vn(XX / 14, YY / 3, 1.0, seed + 9) - 0.5)
    water = YY >= top
    src = T.copy()
    T.put(water, 'vt_regatta_water', whole(np.clip(s, 1.0, 9.5), 4))
    # the hills' mirror: each row takes the colour of the row as far above the waterline, slid by up to a column, in runs broken by noise
    for dy in range(P['mirror']):
        y = top + dy
        sy = top - 1 - dy - 1
        slide = int(np.round(1.4 * (float(_hash(dy, 7, seed)) - 0.5)))
        for x in range(N):
            sx = min(N - 1, max(0, x + slide))
            nm = src.names[src.name[sy, sx]] if src.name[sy, sx] >= 0 else ''
            if nm in ('vt_scarlet', 'vt_orange', 'vt_butter', 'vt_spruce', 'vt_granite') and vn(x / 6.0, dy, 1.0, seed + 30 + dy) > 0.36 + 0.10 * dy:
                T.dot(x, y, nm, max(0.6, 0.62 * src.step[sy, sx] - 0.4 - 0.4 * dy))
    T.put((YY == top) & (vn(XX / 2.0, 0 * XX, 1.0, seed + 40) > 0.35), 'vt_regatta_water', 8.5)
    return water


def shore(T, P, seed=15):
    """The far shore under the hill: a ragged line of grey rocks and dark spruce feet just over the water."""
    y = P['shore'] - 1
    rock = vn(XX / 2.0, 0 * XX, 1.0, seed) > 0.45
    T.put((YY == y) & rock, 'vt_granite', whole(4.2 + 1.6 * (vn(XX, 0 * XX, 1.0, seed + 1) - 0.5), 2))
    T.put((YY == y) & ~rock, 'vt_spruce', 1.6)


# ---- the dock and its crowd

def dock(T, D, shore_row):
    """A level plank dock running in from the right edge, parallel to us: two rows of sunlit deck (plank ends in two tones by turns), a fascia board and a dark beam under it, posts 2 px wide every
    8 px down to the water with a dark wet foot and a short broken mirror, the water under the deck in its shade; a rail of one pale bar on thin posts that stop under it (no post rises past it).
    Returns the rows: (rail, deck back, deck front)."""
    x0, wl = D['x0'], D['wl']
    dt = int(round(wl - 1.0 * D['s'])) - 1          # the deck's front row
    xs = np.arange(N)
    on = xs >= x0
    # the water under the deck, in its shade
    under = (XX >= x0 + 1) & (YY > dt + 2) & (YY <= wl + 1)
    T.step = np.where(under & T.isa('vt_regatta_water'), np.maximum(1.0, T.step - 2.2), T.step)
    # deck
    for x in xs[on]:
        T.dot(x, dt - 1, 'vt_weathered', 4.0 if (x // 2) % 2 else 4.4)          # the back row, in the rail's shade
        T.dot(x, dt, 'vt_weathered', 5.8 if (x // 2) % 2 else 6.4)
        T.dot(x, dt + 1, 'vt_weathered', 4.2)
        T.dot(x, dt + 2, 'vt_weathered', 1.6)
    posts = list(range(x0, N, 8))
    for px in posts:
        for y in range(dt + 2, int(np.floor(wl)) + 1):
            T.dot(px, y, 'vt_weathered', 4.0)
            T.dot(px + 1, y, 'vt_weathered', 2.6)
        wet = int(np.floor(wl))
        T.dot(px, wet, 'vt_weathered', 1.6)
        T.dot(px + 1, wet, 'vt_weathered', 1.2)
        for dy in (1, 2):
            if vn(px, dy, 1.0, 3) > 0.3:
                T.dot(px + (dy == 2), wet + dy, 'vt_regatta_water', 2.2)
    # rail: a pale bar two rows over the deck's back row, on thin posts at every deck post
    rail = dt - 2
    for x in xs[on]:
        T.dot(x, rail, 'vt_weathered', 7.4)
    for px in posts:
        T.dot(px, rail + 1, 'vt_weathered', 4.6)
    # the dock's end, facing left: a darker board
    for y in range(dt - 1, dt + 2):
        T.dot(x0, y, 'vt_weathered', 3.6)
    return rail, dt - 1, dt


# people on the dock, facing the water: (x, height in rows, hair, skin step, jacket ramp, jacket step, legs). No drawn face: one tone of skin.
def person_rows(n, arm=False):
    """A spectator n rows tall, 2 px wide: hair, a skin row, the jacket (two rows, one for a child), legs; arm: one arm raised beside the head, on the right."""
    rows = ['aa', 'ss'] + ['cC'] * (2 if n >= 6 or n == 4 else 1) + ['tt'] * (n - (4 if n >= 6 or n == 4 else 3))
    if arm:
        rows = ['..w'] + [r + ('w' if i < 2 else '.') for i, r in enumerate(rows)]
    return rows


def crowd(T, who, rail, back, arm_up=None):
    """The crowd along the rail, feet on the deck's back row; the rail's bar is laid back over them, so each stands behind it."""
    keep = T.copy()
    for i, (x, n, hair, skin, cloth, cs) in enumerate(who):
        raised = arm_up == i
        rows = person_rows(n, raised)
        legs = (('vt_denim', 1.6), ('vt_weathered', 3.2), ('vt_steel', 1.2), ('vt_dirt', 4.2))[i % 4]
        ink = dict(a=('vt_hair', hair), s=('vt_skin', skin), c=(cloth, cs), C=(cloth, cs + 1.0), t=legs, w=(cloth, cs + 1.0))
        T.sprite(rows, x, back, ink)
    bar = (YY == rail) & keep.isa('vt_weathered')
    T.step[bar], T.name[bar] = keep.step[bar], keep.name[bar]


# ---- the giant pumpkins

def pumpkin(T, cx, wl, s, view, turn=0.0, D=2.4, ribs=12):
    """A hollowed giant pumpkin afloat, traced pixel by pixel from its measures: a squat sphere D m across and 0.62 D high, its middle 0.22 m over the water, its top cut off at 0.74 of its
    half height above the middle, seen from a little above (view: the sine of the angle down to it) at s px a metre, the front of its waterline on row wl and its middle on column cx. The
    outer skin: each pixel's normal lit by the low sun on the left; twelve ribs turned by `turn` (the heading, radians: 0 toward us, -pi/2 to the left), each rib's bulge lit on its left and
    the grooves between them darker, the grooves fading out toward the sides where they crowd. Through the opening the far inner wall in shade, round it the cut lip in pale flesh. A stalk
    stump stands on the rim where the heading points, hidden when it points away. Returns its masks and measures."""
    A, B, yc = D / 2, 0.62 * D / 2, 0.22
    ycut = yc + 0.74 * B
    rc = A * np.sqrt(1 - 0.74 ** 2)
    sa = view
    ca = np.sqrt(1 - sa * sa)
    rw = A * np.sqrt(1 - (yc / B) ** 2)
    wl0 = wl - 0.5 - rw * sa * s                     # the screen row of the world origin (the middle of the waterline)
    X = (XX + 0.5 - cx) / s
    SY = (wl0 - (YY + 0.5)) / s
    qa = sa * sa / B ** 2 + ca * ca / A ** 2
    qb = 2 * ((SY * ca - yc) * sa / B ** 2 - SY * sa * ca / A ** 2)
    qc = X * X / A ** 2 + (SY * ca - yc) ** 2 / B ** 2 + (SY * sa) ** 2 / A ** 2 - 1
    disc = qb * qb - 4 * qa * qc
    hit = disc > 0
    root = np.sqrt(np.where(hit, disc, 0))
    t1, t2 = (-qb + root) / (2 * qa), (-qb - root) / (2 * qa)

    def at(t):
        return X, SY * ca + t * sa, -SY * sa + t * ca

    x1, y1, z1 = at(t1)
    x2, y2, z2 = at(t2)
    tc = (ycut - SY * ca) / sa
    xc, _, zc = at(tc)
    body = hit & (y1 >= 0) & (y1 <= ycut)
    opening = hit & (y1 > ycut) & (xc * xc + zc * zc < rc * rc) & (y2 <= ycut)
    phi = np.arctan2(x1, z1)
    per = 2 * np.pi / ribs
    d = ((phi - turn) % per) / per - 0.5
    nx, ny, nz = x1 / A ** 2, (y1 - yc) / B ** 2, z1 / A ** 2
    nn = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9
    lam = (-0.78 * nx + 0.42 * ny + 0.46 * nz) / nn
    face = nz / nn
    bulge = -0.7 * np.sin(2 * np.pi * d) * np.clip(face * 1.6, 0, 1)
    groove = (np.abs(d) > 0.38) & (face > 0.30)
    tone = 4.0 + 3.4 * np.clip(lam, -0.35, 1) + bulge - 2.4 * groove
    T.put(body, 'vt_pumpkin', whole(np.clip(tone, 1.6, 8.2), 2))
    lip_out = body & (y1 > ycut - 0.05)
    T.put(lip_out, 'vt_butter', whole(np.where(x1 < 0, 6.6, 5.4), 2))
    T.put(opening, 'vt_pumpkin', whole(np.clip(1.6 + 1.6 * np.clip(y2 / ycut, 0, 1) + 0.6 * (x2 > 0), 1.4, 3.6), 2))
    lip_in = opening & (y2 > ycut - 0.07)
    T.put(lip_in, 'vt_butter', whole(np.where(x2 < 0, 5.0, 6.2), 2))
    lip = {}
    for x in range(N):
        col = np.nonzero(opening[:, x])[0]
        if len(col):
            lip[x] = int(col.max())
    stump = None
    hx, hz = np.sin(turn), np.cos(turn)
    if hz > -0.5:
        px, py, pz = rc * 1.02 * hx, ycut, rc * 1.02 * hz
        sx, sy = cx - 0.5 + px * s, wl0 - (py * ca - pz * sa) * s - 0.5
        stump = (sx, sy)
        out = 1 if hx >= 0 else -1
        for dx, dy, st in ((0, 0, 3.4), (0, -1, 4.6), (out, -1, 3.0)):
            T.dot(sx + dx, sy + dy, 'vt_bark', st)
    return dict(body=body, opening=opening, lip=lip, cut=wl0 - ycut * ca * s, a=A * s, b=B * s, ar=rc * s, rho=rc * sa * s, stump=stump)


def mirror(T, pm, wl, water, seed=0):
    """The pumpkin's reflection: a broken, wobbling patch joined to its waterline, two rows deep, darker and bluer than the pumpkin (`vt_regatta_mirror`), each row slid a column its own
    way and torn by fine noise into short pieces, narrower in the second row; never a level bar."""
    w0 = int(np.ceil(wl - 0.5))
    xs = [x for x in range(N) if pm['body'][:, x].any()]
    if not xs:
        return
    mid, half = (xs[0] + xs[-1] + 1) / 2, (xs[-1] - xs[0] + 1) / 2
    for dy in range(0, 2):
        y = w0 + dy
        if y >= N:
            break
        slide = (-1, 1)[dy] * (1 if seed % 2 else -1)
        for x in xs:
            u = x + 0.5 - mid - slide
            keep = vn(x / 1.6, dy * 2.3, 1.0, seed + 7 * dy) > 0.36 + 0.14 * dy
            if abs(u) < half * (0.80 - 0.22 * dy) and water[y, x] and keep:
                T.dot(x, y, 'vt_regatta_mirror', 4.6 - 0.8 * dy - 0.8 * (u > 0) + 0.6 * (vn(x / 2.0, dy, 1.0, seed + 3) - 0.5))


def paddle(T, ax, ay, s, slant, low_behind, pm, wl, ink, half=1.15):
    """A double paddle held at the chest point (ax, ay), slant +1 low on the left ('/'), -1 low on the right ('\\'). The low blade reaches the water on a line 30 to 40 degrees off level; the
    high half is `half` m long at the same angle, so the shaft never stands upright or lies level. The low end under the water is not drawn, but a pale splash where it enters; if low_behind
    it dips beyond the pumpkin, and whatever of it falls on the pumpkin is hidden. Over the pumpkin the shaft is pale, elsewhere dark; blades 2 px deep in their colour; two hands on the
    shaft, one each side of the chest point."""
    drop = max(1.0, wl - 0.5 - ay)
    ang = np.radians(np.clip(np.degrees(np.arctan2(drop, pm['a'] + 2.0)), 22, 40))
    c, sn = np.cos(ang), np.sin(ang)
    reach = drop / sn
    L = half * s
    lx, ly = ax - slant * c * reach, ay + sn * reach
    hx, hy = ax + slant * c * L, ay - sn * L
    pts = pk.line(hx, hy, lx, ly)
    n = len(pts)
    bl = max(2, int(round(0.42 * s)))
    hidden = pm['body'] | pm['opening']
    splash = None
    for i, (x, y) in enumerate(pts):
        if not (0 <= x < N and 0 <= y < N):
            continue
        low = i > n / 2
        if y + 0.5 >= wl:
            if splash is None:
                splash = (x, y)
            continue
        if low and low_behind and hidden[y, x]:
            continue
        blade = i < bl or i >= n - bl - 1
        if blade:
            T.dot(x, y, *ink['blade'])
            if i < bl:
                T.dot(x - slant, y, ink['blade'][0], ink['blade'][1] - 1.2)
        elif hidden[y, x]:
            T.dot(x, y, 'vt_steel', 5.6)
        else:
            T.dot(x, y, 'vt_steel', 2.0)
    if splash is not None and not (low_behind and hidden[min(N - 1, splash[1]), splash[0]]):
        for dx in (-1, 0, 1):
            T.dot(splash[0] + dx, splash[1], 'vt_regatta_water', 8.6 if dx == 0 else 7.4)
    # hands on the shaft, either side of the chest point
    t = max(1.0, 0.24 * s)
    for k in (1.0, -0.8):
        T.dot(ax - slant * c * t * k, ay + sn * t * k, *ink['hand'])
    return (lx, ly), (hx, hy)


def wake(T, pm, cx, wl, water, s, seed=0):
    """A racer's small wake: from the back of its waterline (on the right, as it heads left) two soft broken lines open behind it, the far one rising a row in five columns, the near one falling a
    row in three, paler water that fades along them; a little churn right behind the stern. Fixed to the boat, so it moves with it and never shimmers."""
    x0 = cx + pm['a'] * 0.85
    y0 = wl - 0.5
    ln = 1.1 * pm['a'] * 2
    for (vx, vy), sd, st in (((5.0, -1.0), 1, 6.8), ((3.0, 1.0), 2, 7.0)):
        nrm = np.hypot(vx, vy)
        for i in range(int(ln)):
            t = i / nrm * nrm
            x, y = x0 + vx / nrm * t, y0 + vy / nrm * t
            if vn(i / 2.5, sd, 1.0, seed + sd) < 0.42:
                continue
            xi, yi = int(round(x)), int(round(y))
            if 0 <= xi < N and 0 <= yi < N and water[yi, xi] and not pm['body'][yi, xi]:
                T.dot(xi, yi, 'vt_regatta_water', st - 1.2 * i / ln)
    for dx in range(0, 3):
        xi, yi = int(round(x0 + dx)), int(round(y0))
        if 0 <= xi < N and water[yi, xi] and not pm['body'][yi, xi] and (dx + seed) % 2 == 0:
            T.dot(xi, yi, 'vt_regatta_water', 7.0)


def rings(T, cx, wl, s, view, water, seed=0):
    """Ripples round the turning pumpkin: two shallow broken arcs a little wider than its body on the water round it, the near one under its waterline and the far one beside it, slightly paler."""
    a = 1.2 * s
    for R, st in ((1.45, 7.2), (1.85, 6.8)):
        rx, ry = R * a, max(1.4, R * a * view)
        d = np.hypot((XX + 0.5 - cx) / rx, (YY + 0.5 - (wl - 0.6)) / ry)
        ang = np.arctan2((YY + 0.5 - (wl - 0.6)) / ry, (XX + 0.5 - cx) / rx)
        on = (np.abs(d - 1) < 0.5 / ry + 0.06) & water & (vn(ang * 4.0, 0 * ang + R, 1.0, seed + int(R * 10)) > 0.45)
        T.step = np.where(on & T.isa('vt_regatta_water'), np.maximum(T.step, st), T.step)


SIZE_S = {'L': 9.0, 'M': 6.0, 'S': 4.5, 'XS': 3.0}


def boat(T, size, cx, wl, who, rows, slant, low_behind, view, turn, water, seed=0, racing=True, s=None):
    """A pumpkin with its paddler: its broken reflection and its wake on the water, the pumpkin, the paddler sitting in the opening (their sprite's last row just over the near lip), arms, then
    the paddle and hands. The paddler's size sets the pumpkin's (both at s px a metre)."""
    s = s or SIZE_S[size]
    ink = WHO[who]
    pm = pumpkin(Tones(), cx, wl, s, view, turn)          # measured first, for the water's marks
    if s >= 5.0:          # a far pumpkin's reflection is too small to read as anything but a stick
        mirror(T, pm, wl, water, seed)
    if racing:
        wake(T, pm, cx, wl, water, s, seed)
    pm = pumpkin(T, cx, wl, s, view, turn)
    w = len(rows[0])
    x0 = int(round(cx - w / 2))
    mid = int(np.floor(cx))
    foot = pm['lip'].get(mid, int(pm['cut'])) - 1
    legend = {k: v for k, v in ink.items() if len(k) == 1}
    T.sprite(rows, x0, foot, legend)
    torso = sum(1 for r in rows if any(ch in 'jJk' for ch in r))
    chest = foot - torso + 1 + max(1, torso // 2)
    # arms from each shoulder toward the paddle's hands, in the shirt's colour
    low, high = paddle(Tones(), cx - 0.5, chest, s, slant, low_behind, pm, wl, ink)
    sh = foot - torso + 1
    if size in ('L', 'M'):
        for sx, (tx, ty) in ((x0 - 0.0, low if slant > 0 else high), (x0 + w - 1, high if slant > 0 else low)):
            k = 0.32 if size == 'L' else 0.25
            ex, ey = sx + (tx - sx) * k, sh + 1 + (ty - sh - 1) * k
            for x, y in pk.line(sx, sh + 1, ex, ey):
                if not (x0 <= x < x0 + w and sh <= y <= foot):
                    T.dot(x, y, *ink['arm'])
    if racing:
        paddle(T, cx - 0.5, chest, s, slant, low_behind, pm, wl, ink)
    else:
        side_paddle(T, x0, w, chest, s, slant, pm, wl, ink)
    return pm


def side_paddle(T, x0, w, chest, s, slant, pm, wl, ink):
    """The turner's paddle, held on the side it dips (slant +1 the left, -1 the right): the hand at that shoulder, the low blade in the water just beyond the pumpkin's side, the shaft
    rising from it past the hand and on a short way over the shoulder, 25 to 40 degrees off level. Whatever of it falls on the hull is behind the hull and is not drawn, so it crosses the
    rim only at the paddler's side and never shows below or in front of the pumpkin."""
    side = -slant
    cols = [x for x in range(N) if pm['body'][:, x].any()]
    ax = x0 - 1 if side < 0 else x0 + w
    ay = chest
    lx = (cols[0] - 2) if side < 0 else (cols[-1] + 2)
    ly = wl - 1.0
    dx, dy = lx - ax, ly - ay
    ang = np.degrees(np.arctan2(dy, abs(dx)))
    if ang > 40:
        lx = ax + side * dy / np.tan(np.radians(40))
    elif ang < 25:
        ly = ay + abs(dx) * np.tan(np.radians(25))
    dx, dy = lx - ax, ly - ay
    n = np.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    over = 0.45 * s
    hx, hy = ax - ux * over, ay - uy * over
    pts = pk.line(hx, hy, lx, ly)
    bl = max(2, int(round(0.42 * s)))
    hull = pm['body'] | pm['opening']
    for i, (x, y) in enumerate(pts):
        if not (0 <= x < N and 0 <= y < N) or hull[y, x]:
            continue
        if i >= len(pts) - bl or i < 2:
            T.dot(x, y, *ink['blade'])
            if i >= len(pts) - bl:
                T.dot(x + side, y, ink['blade'][0], ink['blade'][1] - 1.2)
        else:
            T.dot(x, y, 'vt_steel', 2.0)
    ex, ey = int(round(lx)), int(round(ly)) + 1
    for d in (-1, 0, 1):
        if 0 <= ex + d < N and 0 <= ey < N and not hull[ey, ex + d]:
            T.dot(ex + d, ey, 'vt_regatta_water', 8.6 if d == 0 else 7.4)
    T.dot(ax, ay, *ink['hand'])
    T.dot(ax - ux * 1.6, ay - uy * 1.6, *ink['hand'])
# ---- the paddlers. h hat, H hat lit, g its bobble or band, a hair, s skin, S lit cheek, e a soft eye, j life jacket, J its lit side, k its dark edge or strap. Profiles face left.

PADDLERS = {
    # the near racer: a teal bobble hat with a yellow bobble, deep brown skin, a red life jacket
    'bobble-L': ['..gg..',
                 '.Hhhh.',
                 'HHhhhh',
                 'hhhhhh',
                 '.Sesa.',
                 'SSssa.',
                 '.Ssa..',
                 '.JJjk.',
                 'JJjjjk',
                 'JJjjjk',
                 'Jjjjjk'],
    'bobble-M': ['.gg.',
                 'Hhhh',
                 'hhhh',
                 'Sesa',
                 'SSsa',
                 'JJjk',
                 'Jjjk',
                 'Jjjk'],
    'bobble-S': ['.g.',
                 'Hhh',
                 'Sea',
                 'Ssa',
                 'JJk',
                 'Jjk'],
    # the far racer: a floppy pink sun hat, its brim drooping, fair skin, a yellow life jacket
    'brim-S': ['.Hh..',
               'HHhhh',
               'hSaah',
               '.sa..',
               'JJjk.',
               'Jjjk.'],
    'brim-XS': ['.Hh.',
                'Hhhh',
                '.Sa.',
                'JJk.',
                'Jjk.'],
}

# the turner: a wobbly gold felt crown, tan skin, a teal life jacket, seen at eight headings (left, toward-left, front, back-left, back; the rest mirrored)
TURNER = {
    'L': {'L': ['..h...',
                'H.hh.h',
                'HHhhhh',
                '.Sesaa',
                'SSssaa',
                '.Ssaa.',
                '.JJjk.',
                'JJjjjk',
                'JJjjjk',
                'Jjjjjk'],
          'FL': ['..h...',
                 'H.hh.h',
                 'HHhhhh',
                 'Sesesa',
                 'SSsssa',
                 '.Sssa.',
                 '.JJjjk',
                 'JJjkjk',
                 'JJjkjk',
                 'Jjjkjk'],
          'F': ['..h...',
                'H.hh.h',
                'HHhhhh',
                'aessea',
                'aSsssa',
                '.Ssss.',
                'JJjkjj',
                'JJjkjk',
                'JJjkjk',
                'Jjjkjk'],
          'BL': ['..h...',
                 'H.hh.h',
                 'HHhhhh',
                 'Saaaaa',
                 'Saaaaa',
                 '.saaa.',
                 '.JJjjk',
                 'JJjjjk',
                 'JJjjjk',
                 'Jjjjjk'],
          'B': ['..h...',
                'H.hh.h',
                'HHhhhh',
                'aaaaaa',
                'saaaas',
                '.aaaa.',
                'JJjjjk',
                'JJjjjk',
                'JJjjjk',
                'Jjjjjk']},
    'M': {'L': ['h..h.',
                'Hh.hh',
                'HHhhh',
                '.Seaa',
                '.Ssaa',
                '.JJjk',
                'JJjjk',
                'Jjjjk'],
          'FL': ['h..h.',
                 'Hh.hh',
                 'HHhhh',
                 'Sesaa',
                 'Sssaa',
                 'JJjjk',
                 'JJjjk',
                 'Jjjjk'],
          'F': ['h..h.',
                'Hh.hh',
                'HHhhh',
                'aesea',
                'aSssa',
                'JJkjj',
                'JJkjj',
                'Jjkjj'],
          'BL': ['h..h.',
                 'Hh.hh',
                 'HHhhh',
                 'Saaaa',
                 'saaaa',
                 'JJjjk',
                 'JJjjk',
                 'Jjjjk'],
          'B': ['h..h.',
                'Hh.hh',
                'HHhhh',
                'aaaaa',
                'saaas',
                'JJjjk',
                'JJjjk',
                'Jjjjk']},
    'S': {'L': ['h.h.',
                'HHhh',
                'Seaa',
                'JJjk',
                'Jjjk'],
          'FL': ['h.h.',
                 'HHhh',
                 'Ssaa',
                 'JJjk',
                 'Jjjk'],
          'F': ['h.h.',
                'HHhh',
                'aSsa',
                'JJjj',
                'Jjjk'],
          'BL': ['h.h.',
                 'HHhh',
                 'saaa',
                 'JJjk',
                 'Jjjk'],
          'B': ['h.h.',
                'HHhh',
                'aaaa',
                'JJjk',
                'Jjjk']},
}

WHO = {
    'bobble': dict(h=('vt_cloth_teal', 3.8), H=('vt_cloth_teal', 5.4), g=('vt_cloth_yellow', 6.0), a=('vt_hair', 1.0), s=('vt_skin', 3.6), S=('vt_skin', 4.6), e=('vt_skin', 2.4),
                   j=('vt_cloth_red', 3.6), J=('vt_cloth_red', 5.0), k=('vt_cloth_red', 2.2), arm=('vt_denim', 2.6), hand=('vt_skin', 3.6), blade=('vt_cloth_yellow', 5.4)),
    'brim': dict(h=('vt_cloth_plum', 5.0), H=('vt_cloth_plum', 6.4), g=('vt_cloth_plum', 4.0), a=('vt_hair', 6.0), s=('vt_skin', 8.0), S=('vt_skin', 8.8), e=('vt_skin', 6.4),
                 j=('vt_cloth_yellow', 4.4), J=('vt_cloth_yellow', 5.6), k=('vt_cloth_yellow', 2.6), arm=('vt_cloth_green', 3.4), hand=('vt_skin', 8.0), blade=('vt_cloth_red', 4.6)),
    'crown': dict(h=('vt_butter', 5.6), H=('vt_butter', 7.2), g=('vt_butter', 4.4), a=('vt_hair', 3.0), s=('vt_skin', 6.0), S=('vt_skin', 7.0), e=('vt_skin', 4.6),
                  j=('vt_cloth_teal', 3.6), J=('vt_cloth_teal', 5.0), k=('vt_cloth_teal', 2.2), arm=('vt_cloth_plum', 3.0), hand=('vt_skin', 6.4), blade=('vt_cloth_plum', 6.0)),
}


def flip(rows):
    return [r[::-1] for r in rows]


def turner_rows(size, heading):
    """The turner's sprite at heading 0..7: 0 left, 1 toward-left, 2 front, 3 toward-right, 4 right, 5 away-right, 6 back, 7 away-left (turning anticlockwise seen from above)."""
    V = TURNER[size]
    return {0: V['L'], 1: V['FL'], 2: V['F'], 3: flip(V['FL']), 4: flip(V['L']), 5: flip(V['BL']), 6: V['B'], 7: V['BL']}[heading]




# ---- the plan of each version (x, row). A thing at s px a metre has its waterline eye * s rows under the horizon H.

PLAN = {
    True: dict(
        H=19, eye=4.5, f=100.0, shore=22, mirror=2,
        sky=[(0, 4.4), (8, 5.4), (16, 6.6), (22, 7.4)],
        far=[([(0, 11), (12, 9), (26, 11), (40, 12), (50, 14), (58, 13), (64, 14)], 6.0)],
        hill=dict(skyline=[(0, 9), (8, 11), (18, 13), (26, 12), (34, 15), (40, 19), (44, 21), (64, 21)], foot=21, haze=0.8, mix=(0.24, 0.40, 0.64), cell=(2.4, 1.7), size=0.52),
        water=[(22, 7.6), (26, 6.8), (34, 6.0), (46, 5.4), (64, 4.8)],
        dock=dict(x0=40, s=3.0),
        crowd=[(42, 6, 1.0, 3.4, 'vt_cloth_green', 3.4), (45, 6, 6.2, 8.4, 'vt_cloth_plum', 4.0), (47, 5, 3.0, 6.2, 'vt_cloth_yellow', 4.6),
               (51, 6, 8.8, 8.0, 'vt_denim', 3.6), (54, 6, 2.0, 4.6, 'vt_cloth_red', 4.0), (56, 5, 1.0, 3.6, 'vt_cloth_teal', 4.0), (60, 6, 4.0, 7.0, 'vt_weathered', 5.0)],
        arm=5,
        racers=[dict(size='M', who='bobble', rows='bobble-M', x=50, ph=0, seed=1, s=5.5), dict(size='S', who='brim', rows='brim-S', x=12, ph=1, seed=2)],
        turner=dict(size='L', who='crown', x=24, r=0.45, ph=1, seed=3, wl=64.0)),
    False: dict(
        H=32, eye=4.2, f=100.0, shore=34, mirror=2,
        sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
        far=[([(0, 22), (8, 26), (20, 28), (36, 28), (48, 27), (58, 25), (64, 23)], 6.2)],
        hill=dict(skyline=[(0, 14), (6, 18), (10, 25), (20, 28), (30, 29), (38, 30), (43, 33), (64, 33)], foot=33, haze=0.8, mix=(0.24, 0.40, 0.64), cell=(2.2, 1.6), size=0.48),
        water=[(34, 7.6), (38, 6.8), (46, 6.0), (64, 5.0)],
        dock=dict(x0=46, s=2.6),
        crowd=[(48, 5, 1.0, 3.4, 'vt_cloth_green', 3.4), (51, 5, 6.2, 8.4, 'vt_cloth_plum', 4.0), (53, 4, 3.0, 6.2, 'vt_cloth_yellow', 4.6),
               (57, 5, 8.8, 8.0, 'vt_denim', 3.6), (60, 4, 1.0, 3.6, 'vt_cloth_teal', 4.0), (62, 5, 2.0, 4.6, 'vt_cloth_red', 4.0)],
        arm=4,
        racers=[dict(size='S', who='bobble', rows='bobble-S', x=40, ph=0, seed=1), dict(size='XS', who='brim', rows='brim-XS', x=8, ph=1, seed=2)],
        turner=dict(size='M', who='crown', x=20, r=0.45, ph=1, seed=3, wl=62.5)),
}

TURN_POSES = BEATS // 8      # the turner holds each of its eight headings for four poses


def waterline(P, s):
    return P['H'] + P['eye'] * s


def scale(R):
    return R.get('s', SIZE_S[R['size']])


def boat_wl(P, R):
    return R.get('wl', waterline(P, scale(R)))


def view(P, wl):
    return float(np.clip((wl - P['H']) / P['f'], 0.12, 0.45))


_STILL = {}


def still(art):
    """Everything that does not move: sky, far hills, the maple hillside, the shore, the harbour with the hills' mirror, the dock, the crowd (arm down), the ripples round the turner."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], P['shore'] - 1)
        on = hill(T, **P['hill'])
        # soft blue haze lying on the hillside's upper slopes, in broad patches
        top = curve(P['hill']['skyline'], XX)
        mist = on & (YY - top < 5) & (vn(XX / 6.0, YY / 2.5, 1.0, 61) > 0.52)
        T.put(mist, 'vt_haze', whole(5.2 + 0.25 * (YY - top), 2))
        shore(T, P)
        water = harbour(T, P)
        D = dict(P['dock'], wl=waterline(P, P['dock']['s']))
        T.rows = dock(T, D, P['shore'])
        R = P['turner']
        s = scale(R)
        wl = boat_wl(P, R)
        rings(T, R['x'], wl, s, view(P, wl), water, R['seed'])
        uncross(T)
        T.water = water & T.isa('vt_regatta_water')
        T.base = T.copy()
        crowd(T, P['crowd'], T.rows[0], T.rows[1])
        _STILL[art] = T
    return _STILL[art]


def stroke_at(p):
    """The racers' stroke: four poses on the near side (the low blade forward on the left), four on the far side."""
    return 1 if (p // 4) % 2 == 0 else -1


_LAYERS = {}


def layer(art, key, paint):
    """A mover painted once on an empty panel, kept as its pixels, so that moving it changes nothing of its look."""
    if (art, key) not in _LAYERS:
        L = Tones()
        paint(L)
        on = L.step >= 0
        _LAYERS[(art, key)] = [(int(x), int(y), L.names[L.name[y, x]], float(L.step[y, x])) for y, x in zip(*np.nonzero(on))]
    return _LAYERS[(art, key)]


def stamp(T, px, dx, dy=0, wrap=False):
    for x, y, nm, st in px:
        xx, yy = x + dx, y + dy
        if wrap:
            xx %= N
        if 0 <= xx < N and 0 <= yy < N:
            T.dot(xx, yy, nm, st)


def racer_at(k, R):
    """A racer's place and stroke at frame k: 2 px to the left a pose on its own beat (a whole panel a loop); the far racer's beat runs a frame ahead, so the two never step on the same
    pair of frames. The stroke changes every four poses."""
    p = beat(k + R['ph']) % BEATS
    return -2 * p, stroke_at(p)


def turner_at(k, R, P):
    """The turner at frame k: its heading (0 left, then anticlockwise seen from above: toward-left, front, toward-right, right, away-right, back, away-left), and its place on a small circle
    round a fixed middle, the middle always on its left as it turns."""
    p = beat(k + R['ph']) % BEATS
    h = ((p + TURN_POSES // 2) // TURN_POSES) % 8          # half a hold off the racers' stroke changes
    th = -np.pi / 2 + h * np.pi / 4                         # 0 facing us
    hx, hz = np.sin(th), -np.cos(th)                         # heading: right, away
    s = scale(R)
    wl = boat_wl(P, R)
    ox, oz = hz, -hx                                         # its right hand
    dx = int(round(R['r'] * s * ox))
    dy = int(round(-R['r'] * s * view(P, wl) * oz))
    return h, th, dx, dy


# the turner's paddle at each heading: (slant, low blade behind the pumpkin); it paddles on its right only
TURNER_PADDLE = {0: (-1, True), 1: (1, True), 2: (1, False), 3: (1, False), 4: (1, False), 5: (-1, False), 6: (-1, False), 7: (-1, True)}


def scene(art, k):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    water = T0.water
    # the child's arm, raised for a while in the middle of the loop
    p = beat(k) % BEATS
    if 10 <= p < 22:
        T.step, T.name = T0.base.step.copy(), T0.base.name.copy()
        crowd(T, P['crowd'], T0.rows[0], T0.rows[1], arm_up=P['arm'])
    racers = P['racers']
    order = [racers[1], racers[0], 'turner']
    for R in order:
        if R == 'turner':
            R = P['turner']
            h, th, dx, dy = turner_at(k, R, P)
            wl = boat_wl(P, R)
            slant, behind = TURNER_PADDLE[h]

            def paint(L, R=R, h=h, th=th, wl=wl, slant=slant, behind=behind):
                boat(L, R['size'], R['x'], wl, R['who'], turner_rows(R['size'], h), slant, behind, view(P, wl), th, water, R['seed'], racing=False, s=scale(R))
            stamp(T, layer(art, ('turner', h), paint), dx, dy)
        else:
            dx, slant = racer_at(k, R)
            wl = boat_wl(P, R)

            def paint(L, R=R, wl=wl, slant=slant):
                boat(L, R['size'], R['x'], wl, R['who'], PADDLERS[R['rows']], slant, slant < 0, view(P, wl), -np.pi / 2, water, R['seed'], s=scale(R))
            stamp(T, layer(art, (R['rows'], slant), paint), dx, wrap=True)
    # break any small plus where a paddle crosses a rib or a lip; only what moves may change
    uncross(T, keep=(T.step == T0.step) & (T.name == T0.name))
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'regatta')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'vermont afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
