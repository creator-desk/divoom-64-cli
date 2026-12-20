"""covered-bridge-brook: a red covered bridge over a stony brook, maples blazing on both banks, a cyclist riding out of the dark, leaves on the water; Vermont, the opener, on a 64x64 LED panel.

The picture. A clear October afternoon in Vermont, the sun low behind us on the left. A red covered bridge crosses a stony brook, seen from the near bank at a slant, so that its near portal faces
us on the right and its long boarded side runs away to the left across the water to the far bank, a narrow row of dark openings under its eaves and a grey gable roof over it, symmetrical about
its ridge. The side is in full low sun and glows red; the portal, turned away from the sun, is in cool shade, and its mouth is dark. It stands on stone abutments of laid fieldstone. Under it the
brook comes out of the bridge's blue shadow over a bed of broken grey rocks, bright riffles running between them, and a few maple leaves drift on the water. On both banks the maples are at their
height, scarlet, orange and butter yellow, with dark spruce among them, and a hillside of colour rises behind the bridge under a clear blue sky. A dirt road comes out of the portal toward us on
the right, and across the near bank and the water lies the long blue shadow of trees behind us, with tongues where their trunks reach out.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a cyclist rides out of the dark portal, half in its shade. They ride out into the sun along the road and
away off the panel on the right, their long shadow running ahead of them; then the bridge stands quiet while the leaves drift on and the riffles run, until the cyclist comes again out of the
dark at the loop's end.

The face. The sky holds the clock; the bridge, smaller and lower, keeps its roof below row 28 between the side columns, and the maples rise only at the edges.

Scale (a person is 1.7 m). Each version has one camera, the eye at a person's height over the deck; the bridge is 22 m long, 5.6 m wide outside, its portal 4.0 m high and 4.2 m wide, its eaves at 4.6 m and
its ridge 2.0 m above them. Art: the near portal 15 m away at 4.2 px a metre, so the portal's mouth is 17 rows high and the cyclist (1.8 m with the bicycle, wheels 0.68 m) 8 rows over 3 px
wheels. Face: 3.4 px a metre at the portal, the mouth 14 rows and the cyclist 7.

Ramps (vt_*) set here for the series; see "Set by the opener of Vermont" in the brief. Helpers: `Camera` and `Bridge` (a covered bridge traced pixel by pixel from its measures in metres: boarded
sides with a row of openings, portal, gable roof, deck beam, fieldstone abutments, the dark inside, its shadow from the low sun), `land` (grass, the dark under the bridge, the brook and
the road out of the portal), `hill` (a hillside of maple crowns), `maple` (a near tree of overlapping billows), `spruce`, `spire`, `brook`, `rocks` (broken rocks of hand-laid facets),
`riffles` (that run with the current), `leaves` (drifting on the water), `bank`, `litter` (fallen leaves on grass), `shade` (a ragged foreground shadow with trunk tongues), `rider` (a
cyclist in the bridge's measures, dim in the mouth and lit in the sun, with a shadow on the road). Helpers tested in still scenes only, for the
series: `cumulus`, `stars`, `lamp`, `pasture`, `snowcap`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'covered-bridge-brook'
FRAMES, SPEED = 48, 200
META = {"title": "Red Covered Bridge", "category": "nature",
        "description": "A red covered bridge crosses a stony Vermont brook in low October sun, maples blazing on both banks, a cyclist riding out of its dark portal and a few leaves drifting on the water. "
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


# ---- the camera and the bridge, traced pixel by pixel from measures in metres

class Camera:
    """A pinhole at the origin looking along +z, y up; f: px per metre at 1 m; the horizon on row H; the eye EYE m above the road (the bridge's deck)."""
    EYE = 1.7

    def __init__(self, f, H, cx=31.5):
        self.f, self.H, self.cx = f, H, cx
        D = np.stack([(XX - cx) / f, -(YY - H) / f, np.ones_like(XX)], -1)
        self.D = D

    def screen(self, Q):
        """(column, row) of a world point."""
        x, y, z = Q
        return self.cx + self.f * x / z, self.H - self.f * y / z


class Bridge:
    """A covered bridge, in metres: its near portal's foot (deck level, the middle of the road) at world (X, Z); it runs away from us along d at angle theta from the screen's left; e points
    across it, away from us. Local measures: u along it (0 at the near portal, L at the far one), w across (the side we see at -W/2), h up from the deck."""
    L, W, Wo, Ho, Hw, R, oh, eave = 22.0, 5.6, 4.2, 4.0, 4.6, 2.0, 0.5, 0.45
    WIN = (2.9, 3.55, 0.8, 2.4)        # the row of openings: from h, to h, width, spacing along u
    WATER = -2.3                         # the brook's surface, below the deck
    NEAR, FAR, SLOPE = 2.4, 19.6, 0.75   # the brook's waterlines along u, and the banks' slope (rise over run)
    BEAM = (-0.95, -0.55)                # the deck beam's bottom and top, under the boarding

    def __init__(self, cam, X, Z, theta):
        self.cam = cam
        th = np.radians(theta)
        self.d = np.array([-np.cos(th), 0.0, np.sin(th)])
        self.e = np.array([np.sin(th), 0.0, np.cos(th)])
        self.P = np.array([X, -cam.EYE, Z])
        self.trace()

    def world(self, u, w, h):
        return self.P + u * self.d + w * self.e + np.array([0.0, h, 0.0])

    def screen(self, u, w, h):
        return self.cam.screen(self.world(u, w, h))

    def local(self, Q):
        q = Q - self.P[None, None, :] if Q.ndim == 3 else Q - self.P
        return q @ self.d, q @ self.e, q[..., 1]

    def roof_h(self, w):
        return self.Hw + self.R * (1 - np.abs(w) / (self.W / 2 + self.eave))

    def gable_h(self, w):
        return self.Hw + self.R * (1 - np.abs(w) / (self.W / 2))

    def trace(self):
        """Trace every pixel: the nearest surface of the bridge it sees, as a material, local (u, w, h) and depth t; through the portal's mouth the ray goes on inside."""
        D = self.cam.D
        Pd, Pe = self.P @ self.d, self.P @ self.e
        Dd, De, Dy = D @ self.d, D @ self.e, D[..., 1]
        E = self.cam.EYE
        L, W, Hw = self.L, self.W, self.Hw
        best = np.full((N, N), np.inf)
        mat = np.full((N, N), '', dtype=object)
        uu, ww, hh = (np.zeros((N, N)) for _ in range(3))

        def at(t):
            return t * Dd - Pd, t * De - Pe, t * Dy + E

        def take(t, ok, m):
            nonlocal best
            ok = ok & (t > 0) & (t < best)
            u, w, h = at(np.where(ok, t, 0))
            best = np.where(ok, t, best)
            mat[ok] = m
            uu[ok], ww[ok], hh[ok] = u[ok], w[ok], h[ok]

        with np.errstate(divide='ignore', invalid='ignore'):
            # the side we see
            t = (-W / 2 + Pe) / De
            u, w, h = at(t)
            take(t, (u >= 0) & (u <= L) & (h >= self.BEAM[1]) & (h <= Hw), 'side')
            take(t, (u >= -0.3) & (u <= L + 0.3) & (h >= self.BEAM[0]) & (h < self.BEAM[1]), 'beam')
            # the near portal, with its gable; its mouth lets the ray through
            t = (0 + Pd) / Dd
            u, w, h = at(t)
            face = (np.abs(w) <= W / 2) & (h >= self.BEAM[1]) & (h <= self.gable_h(w))
            mouth = (np.abs(w) <= self.Wo / 2) & (h >= 0) & (h <= self.Ho - np.maximum(0, np.abs(w) - (self.Wo / 2 - 0.6)))
            take(t, face & ~mouth, 'portal')
            take(t, (np.abs(w) <= W / 2 + 0.3) & (h >= self.BEAM[0]) & (h < self.BEAM[1]), 'beam')
            self.mouth = mouth & (t > 0) & (t < best)
            # the roof: two planes, and the bargeboard along the near gable
            Wr = W / 2 + self.eave
            k = self.R / Wr
            for sgn in (-1, 1):
                t = (Hw + self.R - E + sgn * k * Pe) / (Dy + sgn * k * De)
                u, w, h = at(t)
                take(t, (u >= -self.oh) & (u <= L + self.oh) & (sgn * w >= 0) & (sgn * w <= Wr), 'roof')
            t = (-self.oh + Pd) / Dd
            u, w, h = at(t)
            take(t, (np.abs(w) <= Wr) & (h <= self.roof_h(w) + 0.05) & (h >= self.roof_h(w) - 0.38), 'barge')
            # the fieldstone abutments: the near one under the portal and carrying the road, the far one under the far end
            for name, u0, u1, top in (('stone', -1.6, 0.0, 0.0), ('stone', 0.0, self.NEAR, self.BEAM[0]), ('stone', self.FAR, L, self.BEAM[0]), ('stone', L, L + 1.6, 0.0)):
                wa = W / 2 + 0.3
                t = (-wa + Pe) / De
                u, w, h = at(t)
                take(t, (u >= u0) & (u <= u1) & (h >= self.WATER - 0.6) & (h <= top), name + '_front')
                for uf, side in ((u0, 'end'), (u1, 'end')):
                    t = (uf + Pd) / Dd
                    u, w, h = at(t)
                    take(t, (np.abs(w) <= wa) & (h >= self.WATER - 0.6) & (h <= top), name + '_' + side)
            # inside, seen through the mouth: the far wall's inner face with its openings, the floor, the ceiling
            inner = np.full((N, N), np.inf)
            imat = np.full((N, N), '', dtype=object)
            for t, m, okf in (((W / 2 + Pe) / De, 'in_wall', lambda u, w, h: (u >= 0) & (u <= L) & (h >= 0) & (h <= Hw)),
                              ((0 - E) / Dy, 'in_floor', lambda u, w, h: (u >= 0) & (u <= L) & (np.abs(w) <= W / 2)),
                              ((Hw - E) / Dy, 'in_ceiling', lambda u, w, h: (u >= 0) & (u <= L) & (np.abs(w) <= W / 2))):
                u, w, h = at(t)
                ok = okf(u, w, h) & (t > 0) & (t < inner) & self.mouth
                inner = np.where(ok, t, inner)
                imat[ok] = m
                uu[ok], ww[ok], hh[ok] = u[ok], w[ok], h[ok]
            mat[self.mouth] = imat[self.mouth]
            best = np.where(self.mouth, inner, best)
        self.t, self.mat, self.u, self.w, self.h = best, mat, uu, ww, hh

    def blocked(self, u, w, h):
        """Is a local point in the bridge's shadow? Walk toward the sun and see whether the walls, the attic or the roof stand in the way."""
        s = np.array([SUN @ self.d, SUN @ self.e, SUN[1]])
        u, w, h = (np.asarray(a, float) for a in (u, w, h))
        hit = np.zeros(np.broadcast(u, w, h).shape, bool)
        for k in np.arange(0.0, 40.0, 0.25):
            uk, wk, hk = u + s[0] * k, w + s[1] * k, h + s[2] * k
            box = (uk >= 0) & (uk <= self.L) & (np.abs(wk) <= self.W / 2) & (hk >= self.BEAM[0]) & (hk <= self.gable_h(wk))
            roof = (uk >= -self.oh) & (uk <= self.L + self.oh) & (np.abs(wk) <= self.W / 2 + self.eave) & (hk >= self.roof_h(wk) - 0.3) & (hk <= self.roof_h(wk))
            inside = box | roof
            hit |= inside & (k > 0.3)
        return hit

    def paint(self, T, seed=5):
        """Lay the bridge's materials. The low sun from behind us on the left lights the long side full and leaves the portal in shade."""
        m, u, w, h = self.mat, self.u, self.w, self.h
        # the side: red boards in sun; the openings dark; under the eaves the roof's shadow
        side = m == 'side'
        lo, hi, ww_, sp = self.WIN
        T.put(side, 'vt_barn_red', whole(6.6 - 0.02 * u + 0.4 * (vn(u * 2.0, h * 0.6, 1.0, seed) - 0.5), 2))
        # battens, one pixel each, only where they stand three pixels apart or more
        du = np.abs(np.gradient(u, axis=1))
        bat = side & ((u / 0.9) % 1 < du / 0.9) & (0.9 / np.maximum(du, 1e-6) >= 3.0)
        T.step = np.where(bat, T.step - 0.6, T.step)
        T.put(side & (h > self.Hw - 0.45), 'vt_barn_red', 4.4)
        # the row of openings: each a dark slot, one size in metres, evenly spaced along the side. On the panel each takes a whole size that only steps down with
        # distance (2 px wide while it spans 1.5 px or more, 3 rows high while 2.6 or more), and the gap to the next is its projected gap rounded, never wider than the gap
        # before it, at most 1 px narrower, and never under 2 px, so the row shrinks evenly into the distance instead of reading as dashes of a code
        uk, x_prev, gap_prev = 1.3, None, None
        while uk < self.L - 1.6:
            xa, ya = self.screen(uk - ww_ / 2, -self.W / 2, hi)
            xb, yb = self.screen(uk + ww_ / 2, -self.W / 2, lo)
            pw = 2 if abs(xa - xb) >= 1.5 else 1
            ph = 3 if abs(yb - ya) >= 2.6 else 2
            x0 = int(np.floor((xa + xb) / 2 - pw / 2 + 0.5))
            if x_prev is not None:
                gap = max(x_prev - x0 - pw, 2)
                if gap_prev is not None:
                    gap = min(max(gap, gap_prev - 1), gap_prev)
                x0, gap_prev = x_prev - pw - gap, gap
            x_prev = x0
            y0 = int(round(min(ya, yb)))
            for yy in range(y0, y0 + ph):
                for xx in range(x0, x0 + pw):
                    if 0 <= xx < N and 0 <= yy < N and side[yy, xx]:
                        T.dot(xx, yy, 'vt_weathered', 0.8)
            uk += sp
        T.put(m == 'beam', 'vt_weathered', 1.4)
        # the portal in shade: boards in two tones by turns, its mouth framed by a darker edge
        por = m == 'portal'
        board = (np.floor((w + 3) / 0.5) % 2) == 0
        T.put(por, 'vt_barn_red', np.where(board, 3.6, 3.2) + 0.0 * u)
        edge = por & (np.abs(w) <= self.Wo / 2 + 0.3) & (h <= self.Ho + 0.3)
        T.put(edge, 'vt_barn_red', 2.4)
        # the roof: weathered slate grey, lit from the left; its eave a dark line, the bargeboard pale
        roof = m == 'roof'
        T.put(roof, 'vt_slate', whole(np.where(w < 0, 6.0, 4.4) - 0.02 * u + 0.4 * (vn(u * 1.5, w * 3, 1.0, seed + 1) - 0.5), 2))
        T.put(roof & (w < -self.W / 2 - self.eave + 0.35), 'vt_slate', 3.0)
        T.put(m == 'barge', 'vt_weathered', 5.0)
        # stone: laid fieldstone in uneven courses, the front in sun, the ends toward us in shade
        for face, base in (('_front', 5.6), ('_end', 3.4)):
            on = np.isin(m, ['stone' + face])
            a = np.where(face == '_front', u, w) if face == '_front' else w
            course = np.floor((h + 4) / 0.55 + 0.4 * (vn(a * 1.2, 0 * a, 1.0, seed + 3) - 0.5))
            blk = np.floor(a / 0.9 + 0.5 * course + 0.6 * vn(a, course, 1.0, seed + 4))
            tone = base + 1.0 * (_hash(blk, course, seed + 5) - 0.5)
            joint = (np.abs(((h + 4) / 0.55) % 1 - 0.5) > 0.42)
            wet = h < self.WATER + 0.35
            T.put(on, 'vt_granite', whole(np.where(joint, base - 2.0, tone) - 1.6 * wet, 2))
        # inside: dark wood; the far wall's openings bright with the day beyond; a patch of sun on the floor
        T.put(m == 'in_wall', 'vt_weathered', 0.9)
        T.put(m == 'in_ceiling', 'vt_weathered', 0.5)
        T.put(m == 'in_floor', 'vt_weathered', whole(np.clip(3.2 - 0.9 * u, 1.0, 3.2), 2))
        T.put((m == 'in_wall') & (u < 1.5), 'vt_weathered', 1.6)
        return side | por | roof | (m == 'barge') | (m == 'beam') | np.isin(m, ['stone_front', 'stone_end'])


def land(T, B, P, seed=9):
    """The ground round the bridge. Grass everywhere below the hills first; then the brook, hand-laid (it comes out from under the bridge and bends toward us on the left): its surface traced
    as a plane 2.3 m under the deck, so the bridge's shadow on it is the bridge's own shape, (row, step) stops paler toward us where the sky lies in it; under the span the far bank upstream in shade;
    then the dirt road out of the near portal, traced on the deck's level, with the shadows of the bridge and of whatever stands on it."""
    D = B.cam.D
    Pd, Pe = B.P @ B.d, B.P @ B.e
    grass = YY >= P['cam'][1] - 1
    T.put(grass, 'vt_pasture', whole(5.4 + 0.8 * (vn(XX / 2.5, YY / 1.2, 1.0, seed + 2) - 0.5) + 0.03 * (YY - P['cam'][1]), 2))
    under = poly(P['under'])
    T.put(under, 'vt_pasture', whole(1.6 + 0.6 * (vn(XX / 2, YY, 1.0, seed + 5) - 0.5), 2))
    water = poly(P['water'])
    with np.errstate(divide='ignore', invalid='ignore'):
        t = (B.WATER - B.cam.EYE) / D[..., 1]
    u, w = t * (D @ B.d) - Pd, t * (D @ B.e) - Pe
    shade = B.blocked(u, w, np.full((N, N), B.WATER)) & (t > 0)
    s = np.interp(YY, [r for r, _ in P['brook']], [v for _, v in P['brook']])
    T.put(water, 'vt_brook', whole(s - 1.8 * shade + 0.3 * (vn(XX / 5.0, YY / 2.0, 1.0, seed) - 0.5), 4))
    with np.errstate(divide='ignore', invalid='ignore'):
        t = (0 - B.cam.EYE) / D[..., 1]
    u, w = t * (D @ B.d) - Pd, t * (D @ B.e) - Pe
    half = 2.1
    rd = (t > 0) & (u <= 0) & (u >= -30) & (np.abs(w) <= half + 0.3 * vn(u, 0 * u, 2.0, seed)) & ~water
    shade = B.blocked(u, w, np.zeros((N, N)))
    rut = np.abs(np.abs(w) - 0.9) < 0.22
    T.put(rd, 'vt_dirt', whole(6.4 - 0.8 * rut + 0.5 * (vn(u * 2, w * 2, 1.0, seed + 1) - 0.5) - 3.0 * shade, 2))
    gr = (t > 0) & (u <= 0) & ~rd & grass & ~water & (YY >= P['cam'][1])
    T.step = np.where(gr & shade, T.step - 2.6, T.step)
    T.road = rd
    T.road_uw = (u, w)
    T.ground_t = np.where(rd, t, np.inf)
    return water & ~under, rd


# ---- the brook

def brook(T, region, stops, seed=31):
    """The brook's water over the mask `region`: (row, step) stops, deep teal-brown in the bridge's shadow and paler where the sky lies in it toward us."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(region, 'vt_brook', whole(s + 0.4 * (vn(XX / 3.0, YY, 1.0, seed) - 0.5), 4))


FACET_STEP = {'top': 7.0, 'front': 4.2, 'side': 2.8}


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on


def rocks(T, stones, water=None, seed=41):
    """The brook's broken rocks, each hand-laid as facets with straight edges: (facets, cracks). Facets are (kind, polygon): its top lit by the low sun, its front toward us in blue-grey shade,
    its side away from the sun darker still; cracks (x0, row0, x1, row1) split it in grey-blue. Along each rock's foot a dark wet line, and the water breaks pale along the upstream half of its top edge
    (to the right, where the brook comes from)."""
    out = np.zeros((N, N), bool)
    for i, (facets, cracks) in enumerate(stones):
        on = np.zeros((N, N), bool)
        for kind, pts in facets:
            f = poly(pts)
            T.put(f, 'vt_granite', whole(FACET_STEP[kind] + 0.5 * (vn(XX, YY, 1.3, seed + i) - 0.5), 2))
            on |= f
        for x0, y0, x1, y1 in cracks:
            T.put(line_mask(x0, y0, x1, y1) & on, 'vt_granite', 1.8)
        foot = on & ~np.roll(on, -1, 0)
        T.put(foot, 'vt_granite', 1.4)
        if water is not None:
            rim = np.roll(on, -1, 0) & ~on & water & (XX >= np.mean(np.nonzero(on)[1]))
            T.put(rim, 'vt_brook', 8.6)
        out |= on
    return out


def riffle_field(region, flow, seed=51):
    """Where the water breaks white: a still mask of strength 0..1 (more near rocks and chutes), given by `flow`: a list of (x, row, reach, strength) spots."""
    f = np.zeros((N, N))
    for x, y, r, k in flow:
        f = np.maximum(f, k * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2))
    return f * region


FLOW = np.array([-0.82, 0.57])          # the current's direction on the panel: down and to the left


def riffles(T, field, p, seed=53, period=16):
    """Pale riffles running with the current: short streaks along it, staggered across it, sliding one pixel every second pose so each comes back after `period` px, a whole loop."""
    s = XX * FLOW[0] + YY * FLOW[1]
    a = -XX * FLOW[1] + YY * FLOW[0]
    lane = np.floor(a / 1.2)
    ph = _hash(lane, 0 * lane, seed) * period
    shift = p // 2
    z = ((s - shift + ph) % period) / period
    streak = (z < 0.28) * field
    strong = streak > 0.55
    weak = (streak > 0.25) & ~strong
    T.step = np.where(strong & T.isa('vt_brook'), np.maximum(T.step, 8.4), T.step)
    T.step = np.where(weak & T.isa('vt_brook'), np.maximum(T.step, 6.8), T.step)


# leaves: (start x, start row, path direction, kind, phase); each drifts along its own lane with the current, half a pixel a pose
LEAF_INK = (('vt_scarlet', 6.0, 4.0), ('vt_orange', 6.4, 4.2), ('vt_butter', 6.4, 4.4))


def leaves(T, lanes, p, water):
    """A few leaves on the water, each two or three pixels, drifting with the current half a pixel a pose (one pixel every second pose), along lanes of unlike length and place so they never
    make a grid; a leaf that drifts off the water comes back at its lane's start, out of sight under the bridge or a rock."""
    for x0, y0, length, kind, ph in lanes:
        s = (ph + (p // 2)) % length
        x, y = x0 + FLOW[0] * s * 1.25, y0 + FLOW[1] * s * 1.25
        x, y = int(round(x)), int(round(y))
        ramp, lit, dark = LEAF_INK[kind]
        for dx, dy, st in ((0, 0, lit), (1, 0, dark), (0, 1, dark) if kind == 1 else (-1, 0, lit - 0.8)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < N and 0 <= yy < N and water[yy, xx]:
                T.dot(xx, yy, ramp, st)


# ---- the cyclist, riding toward us and to the right, side on. h helmet, s skin (S lit cheek), a hair, j jacket (J lit), p trousers, b bicycle frame, w tyre, c tyre corner (half dark), k saddle
# and bars, o pedal and foot
CYCLIST = {
    True: [['.....hhh.',
            '....jjsS.',
            '...jjjJ..',
            '...ppj.J.',
            '...kpbbbk',
            'cwc.o.cwc',
            'w.w...w.w',
            'cwc...cwc'],
           ['.....hhh.',
            '....jjsS.',
            '...jjjJ..',
            '...pp..J.',
            '...kbpbbk',
            'cwco..cwc',
            'w.w..ow.w',
            'cwc...cwc']],
    False: [['.....hhh.',
             '....jjsS.',
             '...ppjJ..',
             '...kpbbbk',
             'cwc.o.cwc',
             'w.w...w.w',
             'cwc...cwc'],
            ['.....hhh.',
             '....jjsS.',
             '...ppjJ..',
             '...kbpbbk',
             'cwco..cwc',
             'w.w.o.w.w',
             'cwc...cwc']],
}
CYCLIST_INK = dict(h=('vt_cloth_yellow', 5.6), S=('vt_skin', 4.6), s=('vt_skin', 3.4), a=('vt_hair', 1.0), j=('vt_cloth_teal', 3.4), J=('vt_cloth_teal', 5.4),
                   p=('vt_denim', 2.0), b=('vt_cloth_red', 4.4), w=('vt_steel', 1.6), c=('vt_steel', 3.6), k=('vt_steel', 1.2), o=('vt_steel', 1.0))


# ---- tested in still scenes only, for the series' other designs

def cumulus(T, lobes, base, ramp='vt_overcast', seed=3):
    """A cloud of hand-laid lobes (column, row, radius across, radius up, step), each lit at its upper left with a knobbed edge, cut level on `base` with a shaded underside."""
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed)
        face = np.hypot(u + 0.42, v + 0.6)
        here = (d < 1) & (YY <= base)
        T.put(here, ramp, whole(np.clip(step + np.select([face < 0.5, face < 0.9, face < 1.3], [1.6, 0.6, -0.6], -1.6), 0.5, 9.8), 2))
        cloud |= here
    T.put(cloud & (YY >= base - 1), ramp, max(0.5, min(s for *_, s in lobes) - 2.0))


def stars(T, ramp='vt_night', count=40, below=None, seed=9):
    """Single stars on a night sky, at least 2 px apart, two strengths; none below the row `below`."""
    here, put = T.name == T.index(ramp), []
    for i in range(count * 3):
        x, y = int(64 * float(_hash(float(i), 1.0, seed))), int(64 * float(_hash(float(i), 2.0, seed)))
        if here[y, x] and (below is None or y < below) and all(abs(x - a) > 2 or abs(y - b) > 2 for a, b in put):
            put.append((x, y))
            T.dot(x, y, ramp, 8.0 + 1.4 * (i % 3 == 0))
        if len(put) >= count:
            break


def lamp(T, x, y, reach=6.0):
    """A lamp's glow at (x, y): a 2 px bright head and a warm halo lifting what lies round it along its own ramp."""
    d = np.hypot(XX - x, (YY - y) * 1.2)
    lift = whole(3.0 * np.exp(-(d / reach) ** 2), 2)
    T.step = np.where((T.step >= 0) & (d < 2.5 * reach), np.clip(T.step + lift, 0, 10), T.step)
    T.put((np.abs(XX - x) <= 0.5) & (np.abs(YY - y) <= 0.5), 'vt_lamp', 9.0)


def pasture(T, top, swells, seed=19):
    """A pasture hill from its skyline of (x, row) points down: bright green in the low sun, each swell lit at its crest and shaded blue in its hollow, mown bands faint along the slope."""
    line = curve(top, XX)
    on = YY >= np.round(line)
    dd = YY - line
    swell = sum(a * np.sin(XX / wl + ph) for a, wl, ph in swells)
    T.put(on, 'vt_pasture', whole(6.4 - 0.08 * dd + 0.6 * swell + 0.5 * (vn(XX / 2, YY, 1.0, seed) - 0.5), 2))
    return on


def snowcap(T, ridge, depth=3.0, seed=23):
    """The first snow on a high ridge: white on its crest, lilac blue in the gullies, thinning downward into the forest in tongues of unlike length."""
    line = curve(ridge, XX)
    dd = YY - line
    reach = depth * (0.5 + vn(XX / 2.0, 0 * XX, 1.0, seed))
    on = (dd >= 0) & (dd < reach)
    T.put(on, 'vt_snow', whole(np.where(vn(XX, YY / 2, 1.5, seed + 1) > 0.55, 4.2, 7.6), 2))


# ---- the plan of each version: measures and shapes laid by hand (x, row)

PLAN = {
    True: dict(
        cam=(92.0, 34), bridge=(3.5, 22.0, 48.0),
        sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
        far=[([(0, 30), (20, 28), (40, 30), (64, 29)], 6.6)],
        hill=dict(skyline=[(0, 10), (10, 8), (20, 11), (30, 14), (40, 13), (50, 10), (58, 7), (64, 6)], foot=36, haze=1.0, mix=(0.22, 0.38, 0.72)),
        maples=[dict(trunk=[(60, 41, 60, 24, 2), (60, 30, 56, 22, 1)], billows=[(58, 6, 6), (54, 12, 5), (62, 12, 5), (57, 18, 5), (63, 21, 4), (53, 19, 4), (61, 0, 5), (50, 8, 3)], ramp='vt_scarlet', seed=2),
                dict(trunk=[(4, 44, 4, 30, 2)], billows=[(3, 18, 5), (7, 24, 4), (1, 28, 4), (9, 20, 3), (4, 12, 4), (8, 30, 3)], ramp='vt_orange', seed=4)],
        spruces=(),
        under=[(0, 26), (32, 26), (32, 44), (0, 39)],
        water=[(0, 38.5), (31, 43.5), (31, 51), (34, 56), (37, 64), (0, 64)],
        cover=[(34, 64), (31, 56), (36, 53.5), (42, 52.5), (47, 46), (54, 44.5), (64, 44.5), (64, 64)],
        brook=[(40, 2.0), (46, 3.6), (52, 4.6), (64, 5.6)],
        stones=[
            ([('top', [(3, 55.5), (5, 52.5), (12, 52), (16, 53.5), (16.5, 55.5)]), ('front', [(3, 55.5), (16.5, 55.5), (16.5, 61), (3.5, 61)]),
              ('side', [(16.5, 55.5), (18.5, 57), (18.5, 60.5), (16.5, 61)])],
             [(10, 56, 9.5, 61)]),
            ([('top', [(19.5, 58.5), (22, 56.5), (28, 56.5), (31, 58.5), (20, 59.5)]), ('front', [(19.5, 58.5), (27, 59), (27, 64), (20, 64)]),
              ('side', [(27, 59), (31, 58.5), (31.5, 63), (27, 64)])],
             [(23.5, 59.5, 23, 64)]),
            ([('top', [(22, 48.5), (25, 46.5), (29, 47), (30.5, 49), (26, 49.5)]), ('front', [(22, 48.5), (26, 49.5), (26, 51.5), (22.5, 51.5)]), ('side', [(26, 49.5), (30.5, 49), (30, 51), (26, 51.5)])],
             []),
            ([('top', [(9, 48.5), (11, 47), (14, 47.5), (13, 49)]), ('front', [(9, 48.5), (13, 49), (12.5, 50.5), (9.5, 50.5)])], []),
            ([('top', [(31, 55), (33, 53), (36, 54), (35, 55.5)]), ('front', [(31, 55), (35, 55.5), (35, 57.5), (31.5, 57.5)])], []),
            ([('top', [(15.5, 53), (17.5, 51.8), (19.8, 52.5), (18.5, 53.5)]), ('front', [(15.5, 53), (18.5, 53.5), (18, 55), (16, 55)])], []),
            ([('top', [(0, 50), (2, 48.5), (4.5, 49.5), (3, 50.5)]), ('front', [(0, 50), (3, 50.5), (3, 52.5), (0, 52.5)])], []),
        ],
        shade=([(0, 59), (14, 61), (28, 58), (40, 60), (52, 57), (64, 58)], [(40, 58, 64, 51, 1.6), (22, 58, 40, 52, 1.2)]),
        litter=[(57, 46, 2), (61, 49, 2)],
        flow=[(1, 62.5, 2.5, 0.9), (19, 50.5, 3, 0.8), (18, 63.5, 2.5, 0.8), (29, 57.5, 2.2, 0.8), (7, 50.5, 2.2, 0.8), (33, 49, 2.5, 0.6)],
        lanes=[(30, 44, 30, 0, 3), (22, 45, 28, 2, 17), (36, 50, 34, 1, 9), (16, 44, 24, 0, 21)],
        ride=dict(w=0.6, u0=1.7, speed=0.55)),
    False: dict(
        cam=(75.0, 45), bridge=(4.5, 22.0, 48.0),
        sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
        far=[([(0, 40), (20, 39), (40, 41), (64, 40)], 6.6)],
        hill=dict(skyline=[(0, 12), (6, 18), (11, 27), (20, 30), (32, 33), (44, 31), (52, 27), (57, 18), (64, 12)], foot=47, haze=1.0, mix=(0.22, 0.38, 0.72)),
        maples=[dict(trunk=[(61, 50, 61, 34, 2)], billows=[(60, 12, 5), (57, 18, 4), (62, 20, 4), (59, 26, 4), (63, 30, 3), (61, 6, 4), (56, 30, 3)], ramp='vt_scarlet', seed=2),
                dict(trunk=[(3, 52, 3, 38, 2)], billows=[(3, 20, 4), (6, 26, 4), (1, 30, 4), (5, 34, 3), (2, 14, 4), (7, 38, 3)], ramp='vt_orange', seed=4)],
        spruces=(),
        under=[(0, 38), (34, 38), (34, 53), (0, 49)],
        water=[(0, 48.5), (33, 53.5), (33, 59), (35, 62), (36, 64), (0, 64)],
        cover=[(36, 64), (33, 60), (38, 59.5), (44, 57), (48, 53.5), (54, 52.5), (64, 52.5), (64, 64)],
        brook=[(48, 2.0), (52, 3.6), (57, 4.6), (64, 5.4)],
        stones=[
            ([('top', [(2.5, 58.5), (4, 56.8), (13, 56.8), (14, 58.5)]), ('front', [(2.5, 58.5), (14, 58.5), (14, 63), (3, 63)]),
              ('side', [(14, 58.5), (15.5, 59.8), (15.5, 62.5), (14, 63)])],
             [(8.5, 59.5, 8, 63)]),
            ([('top', [(18.5, 60.5), (20, 59), (26, 59), (27.5, 60.5)]), ('front', [(18.5, 60.5), (24.5, 61), (24.5, 64), (19, 64)]),
              ('side', [(24.5, 61), (27.5, 60.5), (28, 63.5), (24.5, 64)])],
             []),
            ([('top', [(21, 53.5), (23.5, 52), (27, 52.5), (28, 54), (24.5, 54.5)]), ('front', [(21, 53.5), (24.5, 54.5), (24.5, 56), (21.5, 56)])], []),
            ([('top', [(9, 53.5), (11, 52.5), (13.5, 53), (12.5, 54)]), ('front', [(9, 53.5), (12.5, 54), (12, 55.5), (9.5, 55.5)])], []),
            ([('top', [(28.5, 57.5), (30.5, 56.5), (33, 57.5), (32, 58.5)]), ('front', [(28.5, 57.5), (32, 58.5), (32, 60), (29, 60)])], []),
        ],
        shade=([(0, 61), (14, 62.5), (28, 60), (40, 62), (52, 60), (64, 61)], [(40, 61, 64, 56, 1.3)]),
        litter=[(58, 54, 2)],
        flow=[(1, 62.5, 2.2, 0.8), (18, 55, 2.5, 0.8), (16.5, 63.5, 2.2, 0.8), (27, 60, 2.0, 0.7), (7, 55, 2.0, 0.8)],
        lanes=[(27, 50, 26, 0, 3), (19, 51, 24, 2, 15), (31, 55, 26, 1, 9)],
        ride=dict(w=0.6, u0=1.7, speed=0.55)),
}

_STILL = {}


def shade(T, edge, tongues, seed=71):
    """The long blue shadow of the trees behind us on the left, over the foreground: everything below a ragged edge (hand-laid (x, row) points, broken into the round lobes of the crowns that
    throw it) and inside long thin tongues (x0, row0, x1, row1, half width) where their trunks' shadows reach out across the sunlit bank. Each material drops along its own ramp into its blue shade,
    so the grass keeps its texture and the water stays water. Returns the mask."""
    line = curve(edge, XX) + 1.4 * (vn(XX / 3.0, 0 * XX, 1.0, seed) - 0.5) - 1.2 * np.abs(np.sin(XX / 3.1 + 0.7))
    on = YY >= np.round(line)
    for x0, y0, x1, y1, hw in tongues:
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0))
        on |= d <= hw * (1 - 0.5 * t)
    drop = {'vt_pasture': 2.6, 'vt_dirt': 2.6, 'vt_brook': 1.6, 'vt_granite': 2.0, 'vt_scarlet': 1.6, 'vt_orange': 1.6, 'vt_butter': 1.6, 'vt_bark': 1.0}
    for nm, k in drop.items():
        if nm in T.names:
            here = on & (T.name == T.index(nm))
            T.step = np.where(here, np.maximum(0.4, T.step - k), T.step)
    return on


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


def bank(T, cover, seed=13):
    """The near bank in front of the abutment: grass sloping to the water over a band of bare earth and stones at its foot."""
    on = poly(cover)
    T.put(on, 'vt_pasture', whole(5.4 + 0.8 * (vn(XX / 2, YY / 1.2, 1.0, seed) - 0.5) + 0.6 * (vn(XX / 6, YY / 2, 1.0, seed + 1) > 0.6), 2))
    # the foot of the bank, where it meets the water: bare earth with small stones, wider where the bank is steep
    edge = on & (np.roll(~on, 1, 1) | np.roll(~on, 2, 1) | (np.roll(~on, 3, 1) & (vn(XX, YY, 2.0, seed + 3) > 0.45)))
    T.put(edge, 'vt_dirt', whole(4.0 + 1.0 * (vn(XX, YY, 1.0, seed + 4) - 0.5), 2))
    pebble = edge & (_hash(XX, YY, seed + 5) > 0.72)
    T.put(pebble, 'vt_granite', 6.0)
    return on


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        cam = Camera(*P['cam'])
        B = Bridge(cam, *P['bridge'])
        sky(T, P['sky'])
        far_hills(T, P['far'], P['cam'][1] + 6)
        hill(T, **P['hill'])
        for x, foot, tall, seed in P['spruces']:
            spruce(T, x, foot, tall, seed)
        maple(T, **P['maples'][0])
        water, rd = land(T, B, P)
        B.mat[B.t >= T.ground_t] = ''
        B.mouth &= B.t < T.ground_t
        B.paint(T)
        cover = bank(T, P['cover'])
        water &= ~cover
        litter(T, cover & ~T.road, P['litter'])
        rocks(T, P['stones'], water)
        T.shade = shade(T, *P['shade'])
        for m in P['maples'][1:]:
            maple(T, **m)
        uncross(T)
        T.B, T.water = B, water & T.isa('vt_brook')
        T.flow = riffle_field(T.water, P['flow'])
        _STILL[art] = T
    return _STILL[art]


def ride_at(p, P):
    """Where the cyclist's middle is along the road at pose p (u, metres from the near portal; positive inside), or None while they are away: from pose 28 they come out of the dark, at pose 0
    they are half out of the mouth, and by pose 11 they have ridden off the panel."""
    r = P['ride']
    q = (p + 4) % BEATS
    if q > 15:
        return None
    return r['u0'] - r['speed'] * q


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    T0 = still(art)
    B = T0.B
    riffles(T, T0.flow, p)
    leaves(T, P['lanes'], p, T0.water)
    u = ride_at(p, P)
    if u is not None:
        rider(T, B, u, P['ride']['w'], (p // 2) % 2, art)
    return T


def rider(T, B, u, w, pose, art):
    """The cyclist with their middle at u along the road: each pixel lit by where it is: inside the bridge only what the mouth shows, and dim; in the bridge's shadow at the mouth half lit; then
    full sun, with a long blue shadow thrown across the road away from us."""
    rows = CYCLIST[art][pose % 2]
    x, foot = B.screen(u, w, 0.0)
    x0, foot = int(round(x)) - len(rows[0]) // 2, int(round(foot))
    per = B.cam.f / (B.P[2] + u * B.d[2] + w * B.e[2])          # px a metre here
    sunlit = ~B.blocked(np.array(u - 0.4), np.array(w), np.array(1.0))
    s_l = np.array([SUN @ B.d, SUN @ B.e, SUN[1]])
    legend = CYCLIST_INK
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in legend:
                continue
            xx, yy = x0 + i, foot - len(rows) + 1 + j
            if not (0 <= xx < N and 0 <= yy < N):
                continue
            up = (len(rows) - 1 - j) / per                     # metres above the road
            along = (i - len(row) / 2 + 0.5) / per             # metres ahead of the middle (toward -u)
            up_i = u - along
            if up_i > 0.05:
                if not B.mouth[yy, xx]:
                    continue
                lv = 0.12
            else:
                lv = 1.0 if sunlit else 0.55
            ramp, st = legend[ch]
            T.dot(xx, yy, ramp, 0.6 + (st - 0.6) * lv)
            # its shadow: the point laid along the road away from the sun
            if lv == 1.0 and up > 0.2:
                k = up / s_l[2]
                sx, sy = B.screen(up_i - k * s_l[0], w - k * s_l[1], 0.0)
                sx, sy = int(round(sx)), int(round(sy))
                if 0 <= sx < N and 0 <= sy < N and T.road[sy, sx]:
                    T.step[sy, sx] = min(T.step[sy, sx], 3.4)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'brook')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'vermont afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
