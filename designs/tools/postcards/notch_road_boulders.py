"""notch-road-boulders: a narrow road squeezes between house-sized boulders in a mountain notch, yellow birches, a small car waiting its turn; Vermont, held for 2028, on a 64x64 LED panel.

The picture. Smugglers' Notch on a clear October afternoon, seen from a ledge on its western wall, a little above the road. The notch's two walls close in toward its far end: the western one, on
the left, steep and in its own cool blue shadow with a lit rim along its crest; the eastern one, on the right, a broad grey cliff in full low sun, long slanting cracks and ledges with dark stains of
weathering running down from them, gold birch woods on its ledges; between them, at the top, a strip of clear blue sky and the far end of the notch in haze. On the floor the road comes in wide
from the lower right and curves in toward the far end, between house-sized boulders that fell from the walls, and at the squeeze it narrows to one car's width between two of them: a tall block
leaning over it from behind and a low one in front, both nearly touching it. Beyond the squeeze it goes out of sight behind the great block at the left, nearer us, taller than a house, its broken
top catching the sun and its faces in shadow; at the right behind the road a broad sunlit block with a worn top. Each is rock: a rough mass of flat facets with worn shoulders, undercut and dark
where it sits in the ground, a few cracks, moss on the faces that look up, lichen spots, and no two alike. Yellow birches, leaning, several stems each, peeling bronze bark and open crowns of pale
gold, grow in the gaps between the boulders and on the ledges, their crowns cut by the rock; a few spruce in the woods behind. The sun slants in from the left, so the left wall's long shadow lies
over the near part of the floor and the road goes from shade into sun at the squeeze.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a small red car waits on the wide part of the road, short of the squeeze. A blue car comes the other way
from behind the left boulder, squeezes through the gap alone and passes the waiting car on the wide part, and drives off the panel on the right. Then the red car moves on: it goes through the gap
and out of sight behind the boulder. The road lies quiet in the sun, until the next car comes in from the right and stops in the same place to wait its turn. Two cars are never in the gap at once.

The face. The sky holds the clock; the walls rise only at the edges, and the boulders, the road and the cars lie below row 28.

Scale (a person is 1.7 m, a car 4.5 m long and 1.45 m high). The road where the cars pass is about 30 m from us at 3.4 px a metre in the art: a car is 16 px long and 6 rows with its wheels, the
right boulder about 6 m long and 6 m high (21 px by 21 rows), the leaning one at the squeeze 5 m by 5 m, the left one about 9 m across and 12 m high. The face is the same floor drawn at 0.9 of the width and 0.72 of the height,
the cars 13 px long.

Ramps: the series' vt_* from the opener (covered_bridge_brook.py on vermont-a), and vt_notch_* added here: the road's asphalt, yellow birch bark, lichen. Helpers copied from the opener: Tones,
poly, uncross, inks, curve, vn, ease, whole, colours, beat, sky, far_hills, spire. New here: `walk` (an irregular line), `cliff` (a notch wall), `woods` (the woods behind the boulders), `birch` (a
yellow birch), `shift`, `edge_distance` and `boulder` (a fallen block: facets over a worn dome, lit by the way each pixel faces the sun), `floor`, `long_shadow`, `car` (the CAR sprites, side on)
and `drive` (where each car is at each pose)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'notch-road-boulders'
FRAMES, SPEED = 48, 200
META = {"title": "Through the Notch", "category": "nature",
        "description": "A narrow road squeezes between house-sized boulders in Smugglers' Notch on an October afternoon, yellow birches in the gaps, a small car waiting its turn while another "
                       "comes through the other way. #vermont #autumn #pixelart"}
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
    # ---- added for the notch
    # the road's asphalt, old and grey: blue shade (0-2), grey (3-5), sunlit (6-8), pale (9-10)
    'vt_notch_road': pk.make_ramp(['#1A1C30', '#2C2E44', '#46485A', '#666676', '#8E8C96', '#C6C2C2']),
    # yellow birch bark, peeling bronze: dark (0-2), bronze (3-5), lit gold (6-8), pale curls (9-10)
    'vt_notch_bark': pk.make_ramp(['#22162A', '#4E3434', '#82603E', '#B48C56', '#DCBC84', '#F6E6C0']),
    # lichen and pale moss on rock: blue grey (0-3), sage (4-6), pale (7-10)
    'vt_notch_lichen': pk.make_ramp(['#1E2836', '#3C4C54', '#667A72', '#94A890', '#C2D0AE', '#ECF0D6']),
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


def line_mask(pts):
    """The pixels of a polyline of (x, row) points, one to a column or a row, whichever the segment runs along."""
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            t = i / n
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            if 0 <= x < N and 0 <= y < N:
                on[y, x] = True
    return on


# ---- the light: a clear low October sun on the left, slanting into the notch over its western wall; SUN points toward it (left, up, out of the picture)

SUN = np.array([-0.55, -0.62, 0.56]) / np.linalg.norm([-0.55, -0.62, 0.56])


def walk(x, y, dx, n, seed, jitter=0.6):
    """An irregular line: n rows down from (x, y), drifting dx a row with a random stagger, as a list of (x, row) points one to a row."""
    pts = []
    for i in range(int(n)):
        pts.append((x, y + i))
        x += dx + jitter * (float(_hash(i, x, seed)) - 0.5) * 2
    return pts


# ---- the notch's walls

def cliff(T, outline, lit, seed, ledges=(), rim=None, cracks=8):
    """A wall of the notch from its outline: long sheets of rock leaning down to the left in a few tones, dark streaks of weathering run down from its ledges and down its face, long irregular
    slanting cracks with a lit lip on their sunward side. lit: the wall faces the sun (the eastern wall) or stands in its own shadow (the western one). ledges: (x0, row0, x1, row1), never level:
    a dark line under each and a lit lip on top, streaks hanging below. rim: the crest's own line, lit along its top pixel where the low sun grazes it. Returns the mask."""
    on = poly(outline)
    u = XX + 0.5 * YY
    sheet = vn(u / 3.2, YY / 16.0, 1.0, seed)
    broad = vn(XX / 10.0, YY / 10.0, 1.0, seed + 1)
    base, spread = (6.0, 1.0) if lit else (2.6, 0.5)
    tone = base + spread * np.select([sheet < 0.25, sheet < 0.72], [-1.0, 0.0], 1.0) + 1.6 * spread * (broad - 0.5)
    streak = (vn(XX / 1.0, YY / 14.0, 1.0, seed + 2) > 0.84) & (vn(XX / 6.0, YY / 6.0, 1.0, seed + 3) > 0.55)
    tone = tone - np.where(streak, 1.2 if lit else 0.6, 0.0)
    T.put(on, 'vt_granite', whole(tone, 2))
    ys, xs = np.where(on)
    for i in range(cracks):                           # long slanting cracks from points spread over the face
        j = int(float(_hash(i, 1, seed + 4)) * len(xs))
        pts = walk(float(xs[j]), float(ys[j]), -0.5 - 0.3 * float(_hash(i, 2, seed + 5)), 8 + 14 * float(_hash(i, 3, seed + 6)), seed + 7 + i)
        run = line_mask(pts) & on
        T.put(run, 'vt_granite', 1.4 if lit else 0.9)
    for k, (x0, y0, x1, y1) in enumerate(ledges):
        ledge = line_mask([(x0, y0), (x1, y1)]) & on
        T.put(ledge, 'vt_granite', 1.4 if lit else 0.9)
        lip = np.roll(ledge, -1, 0) & on & ~ledge
        T.put(lip, 'vt_granite', 7.6 if lit else 3.6)
        for y, x in zip(*np.where(ledge)):           # stains hanging from the ledge, of unlike length
            n = int(7 * float(_hash(x, k, seed + 8)) ** 1.5)
            for dy in range(1, n + 1):
                if y + dy < N and on[y + dy, x] and not ledge[y + dy, x] and float(_hash(x, y + dy, seed + 9)) > 0.15:
                    T.step[y + dy, x] = max(0.6, T.step[y + dy, x] - (1.0 if lit else 0.5))
    if rim is not None:
        crest = on & ~shift(on, 1, 0, True)
        T.put(crest & (XX <= rim), 'vt_granite', 6.4)
    return on


def woods(T, skyline, foot, seed=11, lit=True, inside=None, orange=0.74, spires=6):
    """Trees at the foot of a wall or on its shelves, from a skyline of (x, row) points down to row `foot`: one ragged mass of small clumps of birch gold, lit along its top, with patches of
    maple orange, dark gaps of spruce shadow in it, a few spruce spires and slanting pale trunks seen in the gaps. inside: a mask they stay in."""
    line = curve(skyline, XX) + 2.4 * (vn(XX / 1.7, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(line)) & (YY <= foot)
    if inside is not None:
        on &= inside
    a, b = vn(XX / 2.0, YY / 1.7, 1.0, seed + 1), vn(XX, YY, 1.1, seed + 2)
    depth = YY - line
    litk = 0.7 * a + 0.3 * b - 0.035 * depth
    gap = on & (a < 0.36) & (depth > 1.5)
    gain = -1.0 if lit else -2.6
    tone = np.select([litk > 0.6, litk > 0.45, litk > 0.32], [7.0, 5.6, 4.2], 2.8) + gain
    T.put(on, 'vt_birch_gold', whole(np.clip(tone, 0.6, 9), 2))
    maple = on & (vn(XX / 3.4, YY / 2.8, 1.0, seed + 3) > orange)
    T.put(maple, 'vt_orange', whole(np.clip(tone - 0.8, 0.6, 9), 2))
    T.put(gap, 'vt_spruce', whole(np.clip(2.4 + 0.8 * b + 0.5 * gain, 0.6, 9), 2))
    for i in range(int(N / 7)):                       # trunks in the gaps, leaning a little
        x = 7.0 * i + 5.0 * float(_hash(i, 0, seed + 8))
        lean = 0.35 * (float(_hash(i, 1, seed + 8)) - 0.5)
        for y in range(int(foot), 0, -1):
            xx = int(round(x + lean * (foot - y)))
            if 0 <= xx < N and gap[y, xx]:
                T.dot(xx, y, 'vt_notch_bark', (5.4 if lit else 3.0) + (2.6 if float(_hash(xx, y, seed + 9)) > 0.8 else 0.0))
    for i in range(spires):
        x = N * float(_hash(i, 2, seed + 10))
        top = float(curve(skyline, np.array([x]))[0])
        tall = 4.0 + 3.0 * float(_hash(i, 3, seed + 10))
        spire(T, x, top + tall - 1.0, tall, on, 0.0 if lit else -0.6)
    return on


def birch(T, base, stems, seed=0, lit=1.0, crown=1.0):
    """A yellow birch from its base (x, row): several stems, each (lean, height, width, bend), leaning and a little bowed, bronze bark lit on its sunward edge with pale curls and dark tears
    of peeling bark at unlike rows, two short limbs near the top; over them an open crown of small clumps of pale gold leaves scattered about each stem's top, lit at their upper left, the stems
    and limbs seen through the gaps. lit: 1 in the sun, less in the shade."""
    bx, by = base
    tops = []
    for k, (dx, h, w, bend) in enumerate(stems):
        n = int(round(h)) + 1
        for i in range(n):
            t = i / max(1, n - 1)
            x, y = bx + dx * t + bend * np.sin(np.pi * t), by - h * t
            peel = float(_hash(round(y), k, seed + 3))
            for j in range(w if t < 0.6 else 1):
                step = (6.4 if j == 0 else 3.4) if w > 1 and t < 0.6 else 5.0
                if peel > 0.8 and j == 0:
                    step = 8.6
                elif peel < 0.1:
                    step = 1.8
                T.dot(x + j, y, 'vt_notch_bark', 0.8 + (step - 0.8) * lit)
        tx, ty = bx + dx, by - h
        tops.append((tx, ty, h))
        for sgn in (-1, 1):                           # two limbs forking near the top
            ly = ty + 0.3 * h
            for i in range(int(2 + 0.2 * h)):
                T.dot(tx - dx * 0.3 + sgn * (1 + i), ly - 1 - i, 'vt_notch_bark', 0.8 + 4.2 * lit)
    clumps = []
    for k, (tx, ty, h) in enumerate(tops):
        rx, ry = (0.22 * h + 1.3) * crown, (0.2 * h + 1.1) * crown
        for i in range(int(4 + 0.45 * h)):
            ang = 2 * np.pi * float(_hash(i, k, seed + 4))
            r = np.sqrt(float(_hash(i, k, seed + 5)))
            clumps.append((tx + rx * r * np.cos(ang), ty + 0.6 + ry * r * np.sin(ang), 0.8 + 0.75 * float(_hash(i, k, seed + 6)), ty))
    for cx, cy, cr, ty in sorted(clumps, key=lambda c: -c[1]):
        d = np.hypot((XX - cx) / 1.15, YY - cy)
        litk = np.hypot(XX - cx + 0.6 * cr, YY - cy + 0.6 * cr) / cr
        tone = np.select([litk < 0.7, litk < 1.25], [7.6, 6.0], 4.4) - (1.0 if cy > ty + 2 else 0.0)
        T.put(d < cr, 'vt_birch_gold', whole(0.8 + (tone - 0.8) * lit, 2))


# ---- the boulders: rough masses, each a few flat facets with worn shoulders, undercut where they sit in the ground

def shift(m, dy, dx, fill=False):
    """A mask moved dy rows down and dx columns right, without wrapping round the panel: what comes in from outside is `fill`."""
    out = np.full_like(m, fill)
    ys, yd = (slice(0, N - dy), slice(dy, N)) if dy >= 0 else (slice(-dy, N), slice(0, N + dy))
    xs, xd = (slice(0, N - dx), slice(dx, N)) if dx >= 0 else (slice(-dx, N), slice(0, N + dx))
    out[yd, xd] = m[ys, xs]
    return out


def edge_distance(pts):
    """Each pixel's distance to the nearest side of a polygon of (x, row) corners."""
    d = np.full((N, N), 99.0)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        vx, vy = x1 - x0, y1 - y0
        t = np.clip(((XX - x0) * vx + (YY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
        d = np.minimum(d, np.hypot(XX - x0 - t * vx, YY - y0 - t * vy))
    return d


def boulder(T, S, place, seed, under=None):
    """A fallen block from its outline in art (x, row), placed on the panel by `place`. Its body is a low dome under a few flat facets (cells about seed points, each tilted its own way and by
    the block's tilt): flat faces inside, the shoulders rolling off within S['round'] px of the edge. Each pixel takes its tone from the way it faces the sun, in the sun or in the wall's shadow
    (S['shadow']: 'edge', a line across the block, shade below; 'west', the floor's shadow line, shade to its left). Dark breaks where facets meet with a step in tone, short stepped cracks, moss on
    the faces that look up with beards over their lower edges, a few spots of lichen, a dark undercut along its foot and, on the painting under it (`under`), its shadow on the ground and a dark rim where it stands in front. Returns its mask."""
    pts = [place(*q) for q in S['outline']]
    on = poly(pts)
    if 'edge' in S:
        lit_here = YY < curve([place(*q) for q in S['edge']], XX)
    elif 'west' in S:
        lit_here = XX >= curve([place(*q)[::-1] for q in S['west']], YY)
    else:
        lit_here = np.ones((N, N), bool)
    scale = place(1, 1)[1] - place(1, 0)[1]          # the face draws the floor smaller: its shoulders narrower in step
    h = np.sqrt(np.clip(edge_distance(pts) / (S.get('round', 3.0) * scale), 0, 1)) * on
    hy, hx = np.gradient(h)
    ys, xs = np.where(on)
    k = S.get('facets', 6)
    pick = np.argsort(_hash(xs, ys, seed))[:k]
    cells = np.argmin(np.stack([np.hypot(XX - xs[i], (YY - ys[i]) * 1.3) for i in pick]), 0)
    tx, ty = S.get('tilt', (0.0, 0.0))
    ax = 1.2 * (_hash(np.arange(k), 0, seed + 1) - 0.5) + tx
    ay = 0.9 * (_hash(np.arange(k), 1, seed + 2) - 0.5) + ty
    nx, ny = -2.2 * hx + ax[cells], -2.2 * hy + ay[cells]
    lam = np.clip((nx * SUN[0] + ny * SUN[1] + SUN[2]) / np.sqrt(nx * nx + ny * ny + 1), 0, 1)
    tone = np.where(lit_here, 1.0 + 7.0 * lam, 0.6 + 3.2 * lam)
    coarse = vn(XX, YY * 1.4, 1.8, seed + 3)
    tone = tone + 0.5 * (coarse > 0.8) - 0.5 * (coarse < 0.2)
    tone = whole(tone, 2)
    for sx, sy in ((1, 0), (0, 1)):                   # a break where two facets meet and the tone steps: the darker side darkens
        nb_cell, nb_tone, nb_on = np.roll(cells, (-sy, -sx), (0, 1)), np.roll(tone, (-sy, -sx), (0, 1)), shift(on, -sy, -sx)
        brk = on & nb_on & (nb_cell != cells) & (tone <= nb_tone - 2.5)
        tone = np.where(brk, np.maximum(0.4, tone - 1.0), tone)
    foot = on & ~shift(on, -1, 0, True)
    sole = foot | (on & ~shift(on, -2, 0, True) & (h < 0.9))
    tone = np.where(sole, np.where(foot, 0.4, 0.9), tone)
    T.put(on, 'vt_granite', tone)
    sgn = 1 if float(_hash(0, 5, seed + 4)) > 0.5 else -1
    for i in range(S.get('cracks', 3)):               # short stepped cracks, all slanting one way so that they never cross
        j = int(float(_hash(i, 4, seed + 4)) * len(xs))
        run = line_mask(walk(float(xs[j]), float(ys[j]), sgn * (0.4 + 0.5 * float(_hash(i, 6, seed + 4))), 4 + 4 * float(_hash(i, 7, seed + 4)), seed + 5 + i, 0.15)) & on & ~sole
        T.put(run, 'vt_granite', np.where(lit_here, 1.4, 0.8))
    up = on & (hy > 0.12) & (ny < -0.4) & ~sole & (vn(XX / 2.0, YY / 1.2, 1.0, seed + 6) > S.get('moss', 0.5))
    T.put(up, 'vt_pine', whole(np.where(lit_here, np.where(vn(XX, YY, 1.4, seed + 7) > 0.5, 5.6, 4.6), 2.2), 2))
    for y, x in zip(*np.where(up & ~shift(up, -1, 0))):
        for j in range(1, int(3 * float(_hash(x, y, seed + 8)) ** 2) + 1):
            if y + j < N and on[y + j, x] and not sole[y + j, x]:
                T.dot(x, y + j, 'vt_pine', (3.8 if lit_here[y, x] else 1.8) - 0.4 * j)
    spots = on & ~up & ~sole & (_hash(XX, YY, seed + 9) > 0.985)
    T.put(spots, 'vt_notch_lichen', np.where(lit_here, 5.4, 3.0))
    if under is not None:                             # its shadow on the ground under its foot
        below = (shift(on, 1, 0) | shift(on, 2, 0)) & ~on & (under.step >= 0)
        ring = (shift(on, 0, 1) | shift(on, 0, -1) | shift(on, -1, 0)) & ~on & ~below & (under.step >= 0) & (under.name != under.index('vt_notch_road'))
        under.step = np.where(below, np.maximum(0.3, under.step - 2.6), np.where(ring, np.maximum(0.3, under.step - 1.4), under.step))
    return on


STONES = {
    # the great block at the left, nearer us, tilted toward the road: its broken top in the sun, its faces in the western wall's shadow; the road goes behind its right flank
    'left': dict(edge=[(0, 34), (12, 36), (28, 41)], round=3.5, facets=8, tilt=(0.25, -0.1), cracks=4, moss=0.48, outline=[
        (-3, 66), (-3, 33), (0, 29), (3, 27.5), (6, 25), (11, 23.5), (15, 24.5), (19, 26), (22, 28.5), (25, 31), (27, 35), (27.5, 40), (26.5, 45), (27.5, 50), (27, 56), (28.5, 61),
        (28, 66)]),
    # the gatepost behind the road at the squeeze: a tall block leaning toward the road, undercut at its foot on the road's far edge
    'gate': dict(west=[(33, 26), (31, 46), (27, 66)], round=2.5, facets=5, tilt=(-0.35, 0.1), cracks=2, outline=[
        (29.5, 48), (28.5, 44), (29, 39), (29.5, 36.5), (33, 34), (37, 31.5), (40.5, 30.2), (42.5, 31.5), (45, 35.5), (44, 38.5), (45.5, 42.5), (44.5, 46.5), (42, 48.3), (35, 48.5)]),
    # the broad block behind the road at the right, sunlit, its worn top rounded, a split down it, sitting a little down in the ground
    'right': dict(round=4.0, facets=7, tilt=(0.1, -0.1), cracks=2, moss=0.46, outline=[
        (47.5, 49.5), (47, 44), (48.5, 38.5), (51, 34), (55, 31), (60, 30), (64, 31.5), (68, 33.5), (68, 51.5), (60, 51), (53, 50.2)]),
    # the low block in front of the squeeze, its top just under the road's near edge, half in the shadow
    'near': dict(west=[(33, 26), (31, 46), (27, 66)], round=3.0, facets=5, tilt=(0.0, -0.2), cracks=2, outline=[
        (27.5, 66), (28, 59), (30, 55.5), (33, 54.2), (38, 54.2), (42, 55.5), (45, 58.5), (46, 62), (45, 66)]),
}


# ---- the floor of the notch: the ground, the road, the long shadow

def floor(T, P, place):
    """The notch's floor under everything on it: dark earth and leaf litter with moss, and the road, a narrow band of old asphalt between its far and near edges, wide where it comes in at the
    right, curving in and pinched to one car's width at the squeeze. Returns (ground, road)."""
    ground = poly([place(*q) for q in P['ground']])
    T.put(ground, 'vt_dirt', whole(4.2 + 1.2 * (vn(XX / 2.0, YY / 1.2, 1.0, 61) - 0.5), 2))
    moss = ground & (vn(XX / 3.0, YY / 1.5, 1.0, 62) > 0.55)
    T.put(moss, 'vt_pine', whole(5.0 + 1.0 * (vn(XX, YY, 1.3, 63) - 0.5), 2))
    leaves = ground & (_hash(XX, YY, 64) > 0.86)
    T.put(leaves & (_hash(XX, YY, 65) > 0.5), 'vt_birch_gold', 6.4)
    T.put(leaves & (_hash(XX, YY, 65) <= 0.5), 'vt_orange', 5.6)
    road = poly([place(*q) for q in P['far']] + [place(*q) for q in P['near']])
    T.put(road, 'vt_notch_road', whole(5.6 + 0.6 * (vn(XX / 3.0, YY, 1.0, 66) - 0.5), 2))
    worn = road & (vn(XX / 4.0, YY / 1.0, 1.0, 67) > 0.68)
    T.step = np.where(worn, T.step + 0.5, T.step)
    T.put(road & ~np.roll(road, -1, 0), 'vt_dirt', 5.8)
    return ground, road


def long_shadow(T, P, place, inside):
    """The western wall's long shadow over the near part of the floor: everything left of a slanting edge (a hand-laid line, a little ragged), each material dropping along its own ramp."""
    edge = curve([place(*q)[::-1] for q in P['shadow']], YY)
    on = inside & (XX < edge + 0.8 * (vn(0 * XX, YY / 2.0, 1.0, 71) - 0.5))
    drop = {'vt_dirt': 2.6, 'vt_pine': 2.4, 'vt_notch_road': 3.0, 'vt_birch_gold': 2.6, 'vt_orange': 2.2}
    for nm, k in drop.items():
        if nm in T.names:
            here = on & (T.name == T.index(nm))
            T.step = np.where(here, np.maximum(0.4, T.step - k), T.step)
    return on


# ---- the cars, side on, facing left (flipped for the one going right). t roof, v windscreen, g side glass, p pillar, h hood and top of the body (lit), s body, n boot lid, l headlamp,
# r tail lamp, m bumper, x tyre, z hub
CAR = {
    True: ['......tttttt....',
           '.....vggpgggq...',
           '..hhhhhhhhhhhhn.',
           '.lssssssssssssr.',
           '.msxxxssssssxxxm',
           '...xzx......xzx.'],
    False: ['.....ttttt...',
            '....vgpgggq..',
            '.hhhhhhhhhhn.',
            'lsssssssssssr',
            '.xzx.....xzx.'],
}
PAINT = {'red': ('vt_barn_red', 6.8, 5.0), 'blue': ('vt_denim', 4.2, 2.8)}


def car_ink(colour, light):
    ramp, lit, side = PAINT[colour]
    k = lambda s: 0.6 + (s - 0.6) * light  # noqa: E731
    return dict(t=(ramp, k(lit + 0.6)), h=(ramp, k(lit)), n=(ramp, k(lit - 0.6)), s=(ramp, k(side)), p=(ramp, k(side - 0.6)), q=(ramp, k(side - 1.0)),
                v=('vt_steel', k(6.4)), g=('vt_steel', k(5.0)), l=('vt_white', k(8.0)), r=('vt_cloth_red', k(5.2)), m=('vt_steel', k(2.2)),
                x=('vt_steel', k(1.0)), z=('vt_steel', k(4.2)))


# ---- the plan of each version: the sky and the walls laid by hand for each; the floor laid once in the art's (x, row) and placed on the face at 0.9 of the width and 0.72 of the height

FLOOR = dict(
    ground=[(-8, 45), (68, 45), (68, 66), (-8, 66)],
    far=[(-2, 45.5), (14, 46.5), (26, 47.6), (40, 47.6), (46, 49.2), (56, 50.6), (68, 51.6)],
    near=[(68, 63.6), (60, 63.2), (52, 62.6), (47, 60.4), (43, 57), (39, 54.2), (28, 53.6), (14, 52.2), (-2, 51.6)],
    shadow=[(33, 26), (31, 46), (27, 66)],
    woods=[dict(skyline=[(-4, 24), (4, 20.5), (10, 23), (16, 21.5), (22, 24.5), (27, 22.5), (31, 25), (35, 23), (40, 25.5), (46, 22), (52, 24), (58, 21), (66, 23)], foot=50, seed=11)],
    birches=[dict(base=(45.5, 49), stems=[(-4, 16, 2, 1.5), (3, 14, 1, -1.0), (7, 10, 1, 0.0)], seed=3, lit=0.95),
             dict(base=(23.5, 36), stems=[(3, 12, 1, 0.6), (7, 9, 1, -0.6)], seed=9, lit=0.8)]
)

PLAN = {
    True: dict(
        sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
        far=[([(24, 12), (28, 15.5), (32, 17.5), (36, 16), (40, 12)], 4.6), ([(26, 18), (31, 19.5), (35, 19), (39, 17)], 3.4)],
        left=dict(outline=[(-1, -1), (19, -1), (20, 3), (21, 5), (23, 8), (24, 12), (26, 14), (28, 17), (29, 19), (31, 21), (31, 46), (-1, 46)],
                  ledges=[(1, 10, 8, 14), (11, 5, 18, 9), (13, 15, 22, 20)], rim=31),
        right=dict(outline=[(65, -1), (44, -1), (43, 3), (42, 5), (40, 9), (39, 12), (37, 14), (35.5, 17), (34, 20), (33, 22), (33, 46), (65, 46)],
                   ledges=[(48, 23, 64, 16), (43, 13, 53, 8), (50, 5, 60, 1)]),
        trees=[dict(skyline=[(43, 12), (47, 10.5), (52, 8)], depth=2, seed=15)],
        birches=[dict(base=(9, 27), stems=[(-3, 17, 2, 1.0), (3, 15, 1, -1.0), (6, 11, 1, 0.0)], seed=5, lit=0.8),
                 dict(base=(58, 19), stems=[(-4, 13, 2, 1.0), (1, 11, 1, -0.6), (4, 8, 1, 0.0)], seed=7, lit=1.0)],
        fx=1.0, fy=1.0),
    False: dict(
        sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
        far=[([(16, 28), (24, 28.5), (32, 29), (40, 28.5), (48, 28)], 4.6), ([(18, 31), (30, 30), (38, 30.5), (48, 31)], 3.4)],
        left=dict(outline=[(-1, -1), (5, -1), (6, 4), (7, 9), (8, 14), (8.5, 19), (9.5, 24), (12, 27), (16, 29), (22, 31), (31, 32), (31, 46), (-1, 46)],
                  ledges=[(0, 11, 6, 15), (2, 24, 9, 28)], rim=31),
        right=dict(outline=[(65, -1), (59, -1), (58, 4), (57, 9), (56, 14), (55.5, 19), (54.5, 24), (51, 27), (47, 29), (42, 31), (33, 32), (33, 46), (65, 46)],
                   ledges=[(58, 13, 64, 9), (55, 27, 64, 21)]),
        trees=[dict(skyline=[(57, 12), (60, 10.5), (66, 9)], depth=3, seed=13), dict(skyline=[(52, 27), (57, 24), (66, 21.5)], depth=4, seed=15),
               dict(skyline=[(-2, 16), (4, 17), (8, 18.5)], depth=3, seed=19, lit=False)],
        birches=[dict(base=(5, 37), stems=[(-2, 16, 2, 0.8), (4, 13, 1, -0.8)], seed=5, lit=0.9),
                 dict(base=(59, 37), stems=[(-3, 17, 2, 1.0), (2, 14, 1, -0.6), (-6, 11, 1, 0.0)], seed=7, lit=1.0)],
        fx=0.9, fy=0.72),
}


def placer(art):
    P = PLAN[art]
    return lambda x, y: (31.5 + (x - 31.5) * P['fx'], 63 - (63 - y) * P['fy'])


class Layer(Tones):
    """A painting laid over another only where it has paint."""

    def over(self, T):
        on = self.step >= 0
        for i, name in enumerate(self.names):
            here = on & (self.name == i)
            T.step[here], T.name[here] = self.step[here], T.index(name)


_STILL = {}


def still(art):
    """The still picture in two layers: behind the road's cars (sky, walls, woods, the floor and road, the birches, the boulders behind the road) and in front of them (the left boulder, the
    low block in front of the squeeze, the corner stone)."""
    if art not in _STILL:
        P, place = PLAN[art], placer(art)
        T = Tones()
        sky(T, P['sky'])
        far_hills(T, P['far'], 40)
        cliff(T, P['left']['outline'], False, 21, P['left']['ledges'], P['left']['rim'], cracks=4)
        cliff(T, P['right']['outline'], True, 23, P['right']['ledges'], cracks=5)
        for w in FLOOR['woods']:
            woods(T, [place(*q) for q in w['skyline']], place(0, w['foot'])[1], w['seed'], lit=True)
        rock = poly(P['left']['outline']) | poly(P['right']['outline'])
        for w in P['trees']:
            woods(T, w['skyline'], max(q[1] for q in w['skyline']) + w['depth'], w['seed'], lit=w.get('lit', True), orange=0.9, spires=0,
                  inside=rock & (YY <= curve(w['skyline'], XX) + w['depth']))
        for b in P['birches']:
            birch(T, b['base'], b['stems'], b['seed'], b['lit'])
        ground, road = floor(T, FLOOR, place)
        T.shade = long_shadow(T, FLOOR, place, ground | road)
        fx, fy = P['fx'], P['fy']
        for b in FLOOR['birches']:
            birch(T, place(*b['base']), [(dx * fx, h * fy, w, bend * fx) for dx, h, w, bend in b['stems']], b['seed'], b['lit'], 1.0 if art else 0.8)
        boulder(T, STONES['gate'], place, 41, under=T)
        boulder(T, STONES['right'], place, 49, under=T)
        F = Layer()
        boulder(F, STONES['left'], place, 43, under=T)
        boulder(F, STONES['near'], place, 47, under=T)
        uncross(T)
        C = T.copy()                                  # and once more with the front layer laid on, mending the front layer where it has paint
        F.over(C)
        uncross(C)
        mine = F.step >= 0
        for i, name in enumerate(C.names):
            here = mine & (C.name == i)
            F.step[here], F.name[here] = C.step[here], F.index(name)
        T.road, T.front = road, F
        _STILL[art] = T
    return _STILL[art]


# ---- the story: where each car is at each pose, as (left column, foot row) in the art's measures. The red car waits short of the squeeze; the blue one comes through it from the far end
# of the notch and passes on the wide part; then the red one goes through and out of sight behind the left boulder; the road lies empty; the next red car comes in and stops.

WAIT = (49, 61)
ONCOMING = [(12, 52), (17, 52), (22, 52), (27, 52), (32, 52), (37, 52), (42, 53), (47, 54), (52, 54), (57, 54), (63, 54)]   # poses 2-12
GOING = [(46, 60), (43, 58), (40, 55), (36, 53), (31, 52), (26, 52), (21, 52), (14, 52)]                                  # poses 15-22
COMING = [(66, 61), (61, 61), (57, 61), (53, 61), (50, 61)]                                                                # poses 27-31


def drive(p):
    """[(colour, facing left, left column, foot row)] at pose p."""
    out = []
    if p <= 14:
        out.append(('red', True) + WAIT)
    elif p <= 22:
        out.append(('red', True) + GOING[p - 15])
    elif p >= 27:
        out.append(('red', True) + COMING[p - 27])
    if 2 <= p <= 12:
        out.append(('blue', False) + ONCOMING[p - 2])
    return out


def car(T, art, colour, left, x0, foot):
    """A car with its left column at x0 (art) and its wheels on row `foot`, dimmed in the long shadow, with its own short shadow on the road to its right."""
    place = placer(art)
    rows = CAR[art]
    w = len(rows[0])
    cx, fy = place(x0 + 7.5, foot)
    x0, foot = int(round(cx - (w - 1) / 2)), int(round(fy + 1e-6))
    edge = float(curve([place(*q)[::-1] for q in FLOOR['shadow']], np.array([foot]))[0])
    light = 0.6 if x0 + w / 2 < edge else 1.0
    ink = car_ink(colour, light)
    if light == 1.0:                                  # its shadow: the wheels' row, thrown a little to the right
        for i in range(1, w + 2):
            xx = x0 + i
            if 0 <= xx < N and T.road[foot, xx] and T.name[foot, xx] == T.index('vt_notch_road'):
                T.step[foot, xx] = min(T.step[foot, xx], 3.4)
    T.sprite(rows, x0, foot, ink, flip=not left)


def scene(art, p=0):
    T0 = still(art)
    T = T0.copy()
    T.road = T0.road
    for colour, left, x0, foot in sorted(drive(p), key=lambda c: c[3]):
        car(T, art, colour, left, x0, foot)
    T0.front.over(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'notch')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'notch afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
