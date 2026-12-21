"""carlsbad-big-room: a paved path winds through the immense Big Room of Carlsbad Caverns, past towering columns and draperies lit by soft lamps hidden at their feet; very small visitors walk it,
and a still pool mirrors a column until one drip rings it; New Mexico, on a 64x64 LED panel.

The picture. Inside the Big Room, lamplit. On the left a huge column of joined stalagmite and stalactite rises from a broad base of stacked lobes, faintly fluted, its foot lit cream-gold by a lamp
hidden in front of it, its upper part falling off into the dark of a vault too high to see. In front of it lies a still pool, its far bank a pale line, the column mirrored in it deeper and cooler.
On the right a drapery hangs from the sloping ceiling in fine folds, glowing apricot along its wavy hem where lamps below shine up through it; under it stand a tall stalagmite and a group of
domes. A paved path comes in at the bottom right, winds away past the pool behind a low rail on evenly spaced posts, goes behind the stalagmites and comes out again on a level stretch beyond,
where very small visitors in plain clothes walk across in front of a lamplit bank and pass behind the column. Stalactites hang from the vault, and far columns show dim between the formations,
so the dark is a deep blue-brown, never a black void.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The visitors walk steadily along the far stretch, each crossing it once a loop. A drop gathers at the tip of a
stalactite high in the vault, falls, and a slow ring spreads across the pool and fades; then the pool is still again. The lamps stay steady.

The face. The vault holds the clock; the column stands in the left side columns and the drapery in the right ones; the drop's stalactite hangs beside the clock's space and the drop itself, the
pool, a lit dome and the walkers lie below row 28.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 2.4 m above the floor and level. Art: f = 52 px a metre at 1 m, horizon on row 33; the visitors' stretch 20.7 m away at
2.5 px a metre, so an adult is 4 rows and a child of 1.2 m 3 rows; the column 13 m away, 5.8 m across its base (23 px), more than 10 m of it in view; the rail 0.85 m high on posts 1.6 m apart.
Face: f = 36, horizon on row 40; the visitors 19.2 m away at 1.9 px a metre (an adult 3 rows, a child 2), the column 10.8 m away, 5.3 m across.

Ramps: the series' nm_* from the opener (balloon_glow.py on newmexico-a), and nm_cave_stone, nm_cave_drape, nm_cave_path and nm_cave_pool for the cavern. Helpers: the opener's `Tones`, `poly`,
`uncross`, `inks`, `vn`, `ease`, `whole`, `colours`, `beat`, `curve` and `Camera`; here `lamp_light` (light from lamps hidden at the formations' feet), `formation` (a column, stalagmite or
stalactite drawn from (row, centre, half-width) stops, lit from below and rounded toward its lamps, with ragged edges, irregular flutes and creases between its lobes), `drapery` (a curtain in
uneven folds with one continuous wavy hem, glowing where the lamps below shine through), `ledge` (a low bank of flowstone), `stalactites`, `floor` (the cave floor, the paved path and the pool
traced on the ground plane), `mirror` (the pool's reflection, each column mirrored at its own water's edge, and the drip's ring), `rail` (posts at even distances along the path's edge, the
rail from top to top), `walkers` (small visitors crossing the far stretch as a conveyor), `drip_at` and `despeckle`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'carlsbad-big-room'
FRAMES, SPEED = 48, 200
META = {"title": "The Big Room", "category": "nature",
        "description": "A paved path winds through the immense Big Room of Carlsbad Caverns, past towering columns and draperies lit by hidden lamps; small visitors walk it, and one drip rings a still pool. "
                       "#newmexico #cave #pixelart"}
# the series' text pairs: dark for pale turquoise skies, light for dusk, lamplight and night
TEXT = ('#0B1640', '#4E1430')
TEXT_LIGHT = ('#FFF6EC', '#FFD08A')

pk.register_ramps({
    # ---- skies
    # turquoise day sky: deep cobalt (0-2), turquoise blue (3-5), pale turquoise (6-8), warm haze (9-10)
    'nm_day': pk.make_ramp(['#123C8C', '#1E64B0', '#2E92C8', '#62BED8', '#A8DEE4', '#EEF4E6']),
    # high-desert blue, deeper and clearer at altitude: ink blue (0-2), cobalt (3-5), blue (6-8), pale (9-10)
    'nm_desert_blue': pk.make_ramp(['#0C1A5C', '#14308A', '#2250B4', '#3E78D0', '#7EA8E2', '#D4E4F4']),
    # sunset: violet (0-2), rose (3-5), coral (6-8), gold (9-10)
    'nm_sunset': pk.make_ramp(['#2A1E5E', '#5E3478', '#B44E7A', '#EE7A5A', '#FFB45A', '#FFE6A0']),
    # deep violet dusk to turquoise: indigo violet (0-2), violet blue (3-5), steel blue (6-7), turquoise (8-10)
    'nm_dusk': pk.make_ramp(['#140E34', '#2A1E5C', '#3E3C86', '#3C6C9E', '#4EA2AE', '#A6DCCC']),
    # clear cold night: ink (0-2), night violet blue (3-5), stars (8-10)
    'nm_night': pk.make_ramp(['#06061A', '#0E0E30', '#1C1C4C', '#363A72', '#8088BA', '#F2F0FF']),
    # far ranges: dark violet silhouette (0-2), mauve (3-6), pale haze (7-10)
    'nm_haze': pk.make_ramp(['#161430', '#2C2450', '#4E3E6E', '#7E6A8E', '#B8A6B6', '#ECE0E0']),
    # lamplight and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'nm_lamp': pk.make_ramp(['#3A1C20', '#8A4220', '#D8862A', '#FFC04A', '#FFE498', '#FFFBE6']),
    # cavern dark: rock out of the lamps' reach (0-4), warm limestone where they fall (5-10)
    'nm_cavern': pk.make_ramp(['#0C0A12', '#1E1820', '#3A2E30', '#5E4A42', '#8C7058', '#C8A47E']),
    # ---- adobe, earth and shade
    # adobe pink: violet shade (0-2), rose brown (3-5), adobe pink in sun (6-8), pale (9-10)
    'nm_adobe': pk.make_ramp(['#2E1E36', '#5A3442', '#8E5450', '#C47E68', '#E6AA8A', '#F8DCC4']),
    # tan earth, dirt and sand: violet shade (0-2), brown (3-5), tan in sun (6-8), dust (9-10)
    'nm_tan': pk.make_ramp(['#2A2236', '#56404A', '#8A6A5A', '#B8946E', '#DCBE92', '#F6E6C8']),
    # cool shadow laid over sunlit walls and sand: deep violet (0-2), violet blue (3-6), lilac (7-10)
    'nm_shade': pk.make_ramp(['#141230', '#262250', '#3E386E', '#5E5688', '#8A7EA6', '#BDB0C8']),
    # ---- plants
    # cottonwood gold: olive shade (0-2), ochre (3-4), gold (5-7), lemon lit (8-10)
    'nm_cottonwood': pk.make_ramp(['#2E2620', '#6A5020', '#B88A18', '#ECBE24', '#FFE070', '#FFF6C8']),
    # juniper and pinon, dark blue green
    'nm_juniper': pk.make_ramp(['#0C1618', '#16282A', '#24403A', '#3A5C48', '#62845E', '#A8BE94']),
    # sagebrush and chamisa leaves, grey green
    'nm_sage': pk.make_ramp(['#1E2430', '#3A4648', '#5E6E62', '#86967E', '#B2BEA0', '#E0E6CC']),
    # yucca leaves (0-7) and its cream flower stalk (8-10)
    'nm_yucca': pk.make_ramp(['#14201E', '#24402E', '#3E6438', '#6A8A44', '#A8B86A', '#E8EAB8']),
    # grass gold and a field at dusk: blue violet shade (0-2), olive brown (3-4), gold (5-7), straw (8-10)
    'nm_grass': pk.make_ramp(['#1A1A30', '#3A3436', '#6E5E3A', '#A88E48', '#D6BC6E', '#F4E6B0']),
    # ---- rock
    # gypsum white: blue lilac shade (0-3), lilac white (4-6), white (7-10)
    'nm_gypsum': pk.make_ramp(['#3A4074', '#6C74A6', '#A6AACC', '#D6D8E8', '#F4F2F0', '#FFFFFF']),
    # red rock bands: wine shade (0-2), brick (3-5), red orange lit (6-8), pale (9-10)
    'nm_red_rock': pk.make_ramp(['#2A1222', '#5E1E26', '#963428', '#C85A36', '#E8906A', '#F8C8A8']),
    # ochre and cream bands
    'nm_ochre': pk.make_ramp(['#2E2226', '#644630', '#A47A3A', '#D4AA52', '#EED08A', '#FAF0D0']),
    # grey granite
    'nm_granite': pk.make_ramp(['#1A1C2C', '#383C50', '#62667A', '#9094A2', '#C0C2C8', '#EEEEEA']),
    # pink granite, watermelon at sunset
    'nm_granite_pink': pk.make_ramp(['#2A1A2C', '#56303E', '#8C5258', '#C07E7C', '#E4AEA6', '#F8DED6']),
    # black basalt of the gorge's rim
    'nm_basalt': pk.make_ramp(['#0A0A12', '#18181F', '#2A2A32', '#44424A', '#6E6A70', '#A8A2A2']),
    # ---- water
    # the Rio Grande: deep teal (0-2), green teal (3-5), sky in the water (6-8), foam (9-10)
    'nm_river': pk.make_ramp(['#0A1820', '#14303A', '#20505A', '#3A7680', '#7AAAB0', '#D4E8E4']),
    # ---- chile and paint
    'nm_red_chile': pk.make_ramp(['#2A0A1A', '#600E22', '#A01826', '#D42C24', '#F46A44', '#FFC4A0']),
    'nm_green_chile': pk.make_ramp(['#0E1E14', '#1C3A1C', '#2E5E22', '#4E8A2C', '#8EBC56', '#DCEEA8']),
    # turquoise paint on doors and window frames
    'nm_turquoise': pk.make_ramp(['#0E2A3A', '#145A66', '#1E8C8E', '#3CBCB0', '#8EE2D2', '#E6FAF2']),
    # ---- balloons: the burner's flame, and fabric dim at dusk (0-3) and lit from inside (5-10)
    'nm_flame': pk.make_ramp(['#3A0E1E', '#8A2A14', '#E0641A', '#FFA830', '#FFE07A', '#FFFCE8']),
    'nm_fabric_red': pk.make_ramp(['#1C0C26', '#481834', '#902434', '#E04A30', '#FF9A4C', '#FFE6A6']),
    'nm_fabric_gold': pk.make_ramp(['#241A2E', '#5A3E36', '#A87A2A', '#F2B828', '#FFE068', '#FFF8D0']),
    'nm_fabric_orange': pk.make_ramp(['#221228', '#5C2A30', '#B0501E', '#F68420', '#FFBC58', '#FFEDB8']),
    'nm_fabric_blue': pk.make_ramp(['#0C0E30', '#1A2460', '#2E4C9A', '#4A84D0', '#96C2EE', '#EEF6FF']),
    'nm_fabric_teal': pk.make_ramp(['#0A1A28', '#143E4C', '#1E7478', '#36AC9C', '#86DCC0', '#E8FAE6']),
    'nm_fabric_purple': pk.make_ramp(['#140C2C', '#2E1A52', '#5C2C86', '#9A4CB4', '#D492D8', '#FAE2F4']),
    'nm_fabric_green': pk.make_ramp(['#0C1A1E', '#1A3C2A', '#2E6A30', '#5AA43A', '#AAD866', '#F0FAC8']),
    'nm_fabric_white': pk.make_ramp(['#1E1C34', '#4A465E', '#868092', '#C8BEB6', '#F4E6CE', '#FFFCF0']),
    # wicker baskets and woven things
    'nm_wicker': pk.make_ramp(['#1A1218', '#3A2624', '#664430', '#966A44', '#C49C6C', '#EED4AC']),
    # ---- animals
    'nm_horse_grey': pk.make_ramp(['#1A1A26', '#3A3A48', '#62606E', '#908C96', '#C2BEC2', '#F0EEEA']),
    'nm_roadrunner': pk.make_ramp(['#1A1418', '#3C2C28', '#6A5040', '#9A7A5E', '#C8AC8C', '#F2E6D2']),
    'nm_elk': pk.make_ramp(['#1E1218', '#46281E', '#7A4628', '#A86E3E', '#D0A070', '#F0D8B4']),
    'nm_pronghorn': pk.make_ramp(['#2A1A1A', '#5E3A24', '#9C6630', '#CC9248', '#EAC48A', '#FAF2E4']),
    'nm_bighorn': pk.make_ramp(['#1E1A20', '#423832', '#6E5E4E', '#9A8870', '#C6B69C', '#EEE6D8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'nm_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'nm_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'nm_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'nm_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'nm_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'nm_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'nm_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'nm_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'nm_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass')      # ramps laid in quarter steps; the others in half steps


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




# ---- the camera: a pinhole at the eye, looking level; ground at height 0

class Camera:
    """f: px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the grass; the axis on column cx."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def ground(self):
        """Each pixel's place on the grass (x, z) in metres; z is inf at and above the horizon."""
        dy = YY + 0.5 - self.h
        z = np.where(dy > 0, self.f * self.eye / np.maximum(dy, 1e-6), np.inf)
        x = (XX - self.cx) * np.where(np.isfinite(z), z, 0) / self.f
        return x, z



# ---- the cavern's own ramps (0 shadow to 10 light)
pk.register_ramps({
    # lit limestone: deep blue-brown shade out of the lamps' reach (0-2), umber (3-4), warm tan (5-6), gold (7-8), cream beside a lamp (9-10)
    'nm_cave_stone': pk.make_ramp(['#111422', '#282634', '#4A3B3E', '#80604A', '#C8965E', '#FFE6B6']),
    # draperies and flowstone, thin enough to glow: wine shade (0-2), rust (3-4), orange (5-6), apricot (7-8), cream (9-10)
    'nm_cave_drape': pk.make_ramp(['#150F1E', '#361F2C', '#6C3A34', '#B06A3C', '#EAA65E', '#FFE2A8']),
    # the paved path: blue-grey shade to warm pale concrete in a lamp's pool
    'nm_cave_path': pk.make_ramp(['#14141E', '#2C2A30', '#4E463F', '#7E705C', '#B4A284', '#ECDCC0']),
    # the still pool: the rock mirrored deeper and cooler, its lit parts gold
    'nm_cave_pool': pk.make_ramp(['#070B17', '#111B2B', '#22303E', '#4A4446', '#8A6E50', '#D0A874']),
})


# ---- light: lamps hidden at the formations' feet

def lamp_light(lamps, cx=None, s=None, front=7.0):
    """The light each pixel takes from the hidden lamps (x, row, strength, reach): a lamp shines up and to the sides, reaching far upward and little below its own row. Given a formation's
    centre column cx and each pixel's place s across it (-1 .. 1), a pixel takes more light where its surface faces the lamp (the lamp stands `front` px in front of the formation)."""
    X, Y = XX + 0.5, YY + 0.5
    out = np.zeros((N, N))
    for lx, ly, a, r in lamps:
        up = ly - Y
        ry = np.where(up > 0, r * 1.7, r * 0.4)
        f = a * np.exp(-((X - lx) / r) ** 2 - (up / ry) ** 2)
        if cx is not None:
            dx = lx - cx
            n = np.hypot(dx, front)
            face = np.clip(s * dx / n + np.sqrt(np.clip(1 - s * s, 0, 1)) * front / n, 0, 1)
            f = f * (0.12 + 0.88 * face ** 1.3)
        out = out + f
    return out


def formation(T, stops, ramp, lamps, ambient=1.2, top=9.4, flutes=0, creases=(), seed=0, rag=0.6, dim_above=None, ridge=0.0, deep=1.0):
    """A column, stalagmite or stalactite from (row, centre, half-width) stops, top to bottom, the shape between them straight. Lit from below by the lamps, facing them by its roundness;
    flutes: about how many grooves run down it, irregular and merging; creases: rows where one lobe sits on another (a darker line that curves down at the sides as a ring seen from in
    front). dim_above: (row, reach) where its light fades into the vault's dark. Returns its mask and its steps."""
    ys = [a for a, _, _ in stops]
    y = YY + 0.5
    c = np.interp(y, ys, [b for _, b, _ in stops]) + 0.5 * (vn(YY / 3.0, 0 * XX, 1.0, seed + 5) - 0.5) * rag
    r = np.interp(y, ys, [w for _, _, w in stops]) + (vn(YY / 1.5, 0 * XX, 1.0, seed) - 0.5) * rag
    on = (np.abs(XX + 0.5 - c) < r) & (y >= ys[0]) & (y <= ys[-1])
    s = np.clip((XX + 0.5 - c) / np.maximum(r, 0.5), -1, 1)
    light = lamp_light(lamps, c, s)
    if isinstance(ambient, tuple):
        ambient = np.interp(y, [ys[0], ys[-1]], ambient) * (0.8 + 0.2 * np.sqrt(np.clip(1 - s * s, 0, 1)))
    step = ambient + light
    if dim_above:
        row, reach = dim_above
        step = step * np.clip(1 - (row - y) / reach, 0.25, 1)
    if flutes:
        g = (np.arcsin(s) / np.pi + 0.5) * flutes + 0.9 * (vn(YY / 7.0, s * 2.0, 1.0, seed + 1) - 0.5) + 0.25 * np.sin(YY / 5.0 + seed)
        d = g - np.round(g)
        groove = np.abs(d) < 0.14
        step = step - deep * groove * np.clip(0.2 + 0.22 * light, 0, 1.0)
        if ridge:
            # the lit crest beside each groove, on the side toward the lamp
            step = step + ridge * ((d > 0.14) & (d < 0.34)) * np.clip(0.3 + light / 4, 0, 1)
    for row in creases:
        cr = row + 1.4 * s * s
        step = step - 0.8 * (np.abs(y - cr) < 0.5) * np.clip(0.15 + 0.2 * light, 0, 0.9)
        # the bulge of the lobe below a crease takes more lamp light on its upper part
        step = step + 0.5 * ((y - cr) > 0.5) * ((y - cr) < 2.5) * np.clip(light / 3, 0, 1)
    step = np.clip(step, 0.4, top)
    T.put(on, ramp, whole(step, 2))
    return on, step


def drapery(T, top, hem, x0, x1, lamps, period=(3.4, 6.4), wave=1.1, glow=2.6, seed=11):
    """A drapery hanging from the ceiling between columns x0 and x1: top and hem are (x, row) curves. Its folds, of uneven width, gather toward the top and open toward the hem, each a
    lit crest and a fine dark crease; the hem is one continuous wavy edge, lowest under each crest. The lamp below lights it from beneath and glows through it as a band along the hem."""
    X, Y = XX + 0.5, YY + 0.5
    t, h = curve(top, X), curve(hem, X)
    per = period[0] + (period[1] - period[0]) * vn(X / 9.0, 0 * X, 1.0, seed)
    v = np.clip((Y - t) / np.maximum(h - t, 1.0), 0, 1)
    xa = (x0 + x1) / 2
    u = (X - xa) / (per * (0.72 + 0.28 * v)) + 0.22 * np.sin(Y / 7.0 + X / 13.0)
    fold = 0.5 + 0.5 * np.cos(2 * np.pi * u)
    fr = u - np.floor(u)
    edge = h + wave * (fold - 0.5) * 2
    on = (X >= x0) & (X <= x1) & (Y >= t) & (Y <= edge)
    light = lamp_light(lamps)
    near = np.exp(-np.clip(edge - Y, 0, None) / 2.2)
    step = 1.8 + 0.8 * fold + light * (0.55 + 0.45 * fold) + glow * near * (0.75 + 0.25 * fold)
    crease = np.abs(fr - 0.5) < 0.11
    step = step - crease * np.clip(0.4 + 0.2 * light, 0, 1.1)
    step = np.clip(step, 0.5, 9.0)
    # thin stone glows orange only in a band along the hem, where the lamp shines through it; higher up it is the cave's own limestone
    T.put(on, 'nm_cave_stone', whole(step, 2))
    T.put(on & (edge - Y < 3.2), 'nm_cave_drape', whole(step, 2))
    return on


def curtain(T, top, lower, lamps, folds, seed=0, glow=3.0):
    """A drapery: one thin folded sheet hanging from the vault's ledge `top` (x, row points). lower: its lower edge as (x, row) points left to right, ends at the ledge, tapering to
    uneven points. folds: (x at the top, x at the bottom) for each fold, unequal; each fold a lit crest with a fine dark crease beside it, swaying a little. Translucent: where it is thin,
    within a few rows of its lower edge, the lamp behind it shines through apricot."""
    X, Y = XX + 0.5, YY + 0.5
    xs = [p[0] for p in lower]
    t = curve(top, X)
    b0 = np.interp(X, xs, [p[1] for p in lower])
    v = np.clip((YY + 0.5 - t) / max(1.0, max(p[1] for p in lower) - min(p[1] for p in top)), 0, 1)
    light = lamp_light(lamps)
    step = 1.9 + 0.5 * v + 0.45 * light
    b = b0.copy()
    for i, (xa, xb) in enumerate(folds):
        xf = xa + (xb - xa) * v + 0.9 * np.sin(Y / 4.6 + 1.9 * i + seed) * (0.4 + 0.6 * v)
        k = 0.2 + 0.8 * v
        step = step + k * ((np.abs(X - xf) < 0.55) * (0.7 + 0.3 * light) - ((X - xf >= 0.55) & (X - xf < 1.55)) * 0.7)
        # each fold hangs a little lower than the sheet beside it, so the hem waves
        b = b + 0.9 * np.exp(-((X - xb) / 1.1) ** 2)
    on = (X >= xs[0]) & (X <= xs[-1]) & (Y >= t) & (Y <= b)
    thin = np.clip(1 - (b - Y) / 4.0, 0, 1)
    glowing = on & (thin > 0) & (b - t > 4)
    T.put(on, 'nm_cave_stone', whole(np.clip(step, 0.6, 6.0), 2))
    T.put(glowing, 'nm_cave_drape', whole(np.clip(2.8 + glow * thin + 0.5 * light + 0.6 * (step - 2.4), 1.5, 8.4), 2))
    return on


def skirt(T, lobes, foot, lamps, ambient=3.0, seed=0):
    """The lumpy flowstone skirt at a column's foot: rounded lobes (centre, top row, half-width) down to row `foot`, drawn back to front, each lit from below with a darker rim."""
    X, Y = XX + 0.5, YY + 0.5
    out = np.zeros((N, N), bool)
    for i, (cx, top, w) in enumerate(lobes):
        hh = foot - top
        rr = ((X - cx) / w) ** 2 + ((Y - foot) / hh) ** 2
        on = (rr < 1) & (Y <= foot + 0.5)
        s = np.clip((X - cx) / w, -1, 1)
        light = lamp_light(lamps, cx, s)
        step = ambient + light * (0.8 + 0.2 * vn(X / 2, Y / 2, 1.0, seed + i)) - 0.9 * (rr > 0.72) * np.clip(0.4 + light / 6, 0, 1)
        T.put(on, 'nm_cave_stone', whole(np.clip(step, 1.2, 9.4), 2))
        out |= on
    return out


def vault_ledge(T, lip, x0, x1, ambient=1.3):
    """The ledge in the vault that the draperies hang from: dark rock from the top down to its lip (x, row points), the lip itself a little lit from below."""
    X, Y = XX + 0.5, YY + 0.5
    l = curve(lip, X) + 0.6 * (vn(X / 2, 0 * X, 1.0, 7) - 0.5)
    on = (X >= x0) & (X <= x1) & (Y <= l)
    T.put(on, 'nm_cave_stone', whole(ambient + (0.3 + 0.5 * vn(X / 3, 0 * X, 1.0, 9)) * (l - Y < 1.2), 2))
    return on


def outline(T, on, keep, k=0.8):
    """Darken a one-pixel ring round the mask `on` in whatever lies behind it, sparing the pixels in `keep` (the visitors), so a formation stands crisp against a lit bank."""
    near = np.zeros((N, N), bool)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        near |= np.roll(np.roll(on, dy, 0), dx, 1)
    ring = near & ~on & ~keep & (T.step >= 0)
    T.step[ring] = np.clip(T.step[ring] - k, 0.3, None)


def halo(T, back, solid, k=0.7):
    """Darken the cave behind every formation for one pixel round its outline, so each stands crisp against the dark behind it. back: the painting of the vault alone."""
    bg = (T.name == back.name) & (T.step == back.step)
    near = np.zeros((N, N), bool)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        near |= np.roll(np.roll(solid, dy, 0), dx, 1)
    on = near & ~solid & bg
    T.step[on] = np.clip(T.step[on] - k, 0.3, None)


def ledge(T, top, x0, x1, foot, lamps, ramp='nm_cave_stone', ambient=1.6, cap=8.0, seed=71, avoid=None):
    """A low bank of flowstone from column x0 to x1: its ragged top a curve of (x, row) points, down to row `foot`, lit from below by the lamps, with soft rounded bumps along its top."""
    X, Y = XX + 0.5, YY + 0.5
    t = curve(top, X) + 1.2 * (vn(X / 2.5, 0 * X, 1.0, seed) - 0.5)
    on = (X >= x0) & (X <= x1) & (Y >= t) & (Y <= foot)
    if avoid is not None:
        on &= ~avoid
    light = lamp_light(lamps)
    rim = 0.8 * np.exp(-np.clip(Y - t, 0, None) / 1.2)
    step = ambient + light * (0.75 + 0.25 * vn(X / 3, Y / 2, 1.0, seed + 1)) + rim * np.clip(light / 3, 0, 1)
    T.put(on, ramp, whole(np.clip(step, 0.5, cap), 2))
    return on


def stalactites(T, spots, ramp='nm_cave_stone', lamps=(), ambient=1.0, seed=31, top=6.0):
    """Stalactites hanging from the vault: (x, from row, length, half-width at the top); each tapers to a tip, darker than what is behind it, its tip a little lit."""
    out = np.zeros((N, N), bool)
    for i, (x, y0, length, w) in enumerate(spots):
        stops = [(y0, x, w), (y0 + length * 0.5, x + 0.2, w * 0.55), (y0 + length, x + 0.3, 0.45)]
        out |= formation(T, stops, ramp, lamps, ambient=ambient, top=top, seed=seed + i, rag=0.3)[0]
    return out


# ---- the floor, the path and the pool, traced on the ground plane

def nearest(gx, gz, pts):
    """Each ground point's distance (m) to a polyline of (x, z) points, and its place along it (m from the first point)."""
    best = np.full(gx.shape, np.inf)
    along = np.zeros(gx.shape)
    run = 0.0
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        dx, dz = bx - ax, bz - az
        L = np.hypot(dx, dz)
        t = np.clip(((gx - ax) * dx + (gz - az) * dz) / (L * L), 0, 1)
        d = np.hypot(gx - ax - t * dx, gz - az - t * dz)
        closer = d < best
        best = np.where(closer, d, best)
        along = np.where(closer, run + t * L, along)
        run += L
    return best, along


def pool_shape(gx, gz, P):
    """The pool on the ground: an oval with lobed shores, in metres."""
    cx, cz, ax, az, seed = P
    th = np.arctan2(gz - cz, gx - cx)
    lobe = 1.0 + 0.10 * np.sin(3 * th + seed) + 0.06 * np.sin(5 * th + 2 * seed)
    return np.hypot((gx - cx) / ax, (gz - cz) / az) < lobe


def floor(T, cam, P):
    """The cave floor from the horizon down (rough flowstone, dark, lifted round each lamp), the paved path on it with a pool of light under each path lamp, and the pool's mask."""
    gx, gz = cam.ground()
    below = np.isfinite(gz)
    zz = np.where(below, gz, 1e4)
    light = lamp_light(P['lamps'])
    rough = vn(gx * 1.3, zz * 1.3, 1.0, 41)
    ground = 1.3 + 0.5 * rough + 0.45 * light - 0.6 * np.clip((zz - 14) / 20, 0, 1)
    T.put(below, 'nm_cave_stone', whole(np.clip(ground, 0.6, 8.0), 2))
    d, along = nearest(gx, zz, P['path'])
    path = below & (d < P['half'])
    lit = np.zeros((N, N))
    for lx, lz, a in P['path_lamps']:
        lit = lit + a * np.exp(-(np.hypot(gx - lx, (zz - lz) * 0.9) / 1.3) ** 2)
    tone = 1.5 + 1.3 * lit + 0.4 * light - 0.8 * np.clip((zz - 10) / 10, 0, 1) + (1.1 + 0.3 * lit) * (d > P['half'] - 0.2) * (zz < 19)
    T.put(path, 'nm_cave_path', whole(np.clip(tone, 0.8, 7.4), 2))
    water = below & pool_shape(gx, zz, P['pool']) & ~path
    return water, path


def ring_pixels(x, y, rad, squash=0.4):
    """The pixels of a ring spreading on still water: one thin hollow ellipse, one pixel wide, seen from above the pool at a low slant, round the pixel (x, y)."""
    cx, cy = int(np.floor(x)), int(np.floor(y))
    a, b = max(1, int(round(rad))), max(1, int(round(squash * rad)))
    out = set()
    for dx in range(-a, a + 1):
        dy = int(round(b * np.sqrt(max(0.0, 1 - (dx / a) ** 2))))
        out |= {(cx + dx, cy + dy), (cx + dx, cy - dy)}
    for dy in range(-b, b + 1):
        dx = int(round(a * np.sqrt(max(0.0, 1 - (dy / b) ** 2))))
        out |= {(cx + dx, cy + dy), (cx - dx, cy + dy)}
    return sorted(out)


def mirror(T, water, ring=None, behind=None, bright=None):
    """The pool: each column mirrored at its own water's edge (its first water row from the top), the rock deeper and cooler on nm_cave_pool, a pale line where the far bank meets the water.
    ring: (x, row, radius, strength) a ring spreading from where the drip fell, lifting the water along a flattened circle. behind: (the painting before the visitors, after them): the
    visitors are too far beyond the pool to show in it."""
    src = T.copy()
    if behind is not None:
        bg, walked = behind
        moved = (walked.step != bg.step) | (walked.name != bg.name)
        moved &= (src.step == walked.step) & (src.name == walked.name)
        src.step[moved], src.name[moved] = bg.step[moved], bg.name[moved]
    lift = np.zeros((N, N))
    if ring:
        rx, ry, rad, a = ring
        for x, y in ring_pixels(rx, ry, rad):
            if 0 <= x < N and 0 <= y < N:
                lift[y, x] = a
    for x in range(N):
        rows = np.where(water[:, x])[0]
        if not len(rows):
            continue
        edge = rows[0]
        for y in rows:
            sy = int(2 * edge - y - 1)
            st = 0.6
            if 0 <= sy < N and src.step[sy, x] >= 0 and not water[sy, x]:
                # the column (bright) mirrored clearly; everything else deeper, so the water stays dark and still
                st = src.step[sy, x] - 0.6 if bright is not None and bright[sy, x] else min(1.5, src.step[sy, x] - 1.6)
            st = max(0.6, st)
            if y == edge:
                T.dot(x, y, 'nm_cave_stone', max(3.4, src.step[y, x] + 1.0))
                continue
            T.dot(x, y, 'nm_cave_pool', st + lift[y, x])
    # the rim of the near shore: lit stone along the water's front edge
    for x in range(N):
        rows = np.where(water[:, x])[0]
        if len(rows) and rows[-1] + 1 < N and not water[rows[-1] + 1, x] and src.name[rows[-1] + 1, x] == src.index('nm_cave_stone'):
            T.dot(x, rows[-1] + 1, 'nm_cave_stone', 3.6)


def rail(T, cam, pts, spacing, height, lamps):
    """A low dark metal rail along the path's edge, against the lit paving: posts at even distances along the polyline pts (x, z), from the floor to the rail's height, and the rail
    straight from each post's top to the next. The posts end at the rail (T junctions only)."""
    L = [0.0]
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        L.append(L[-1] + np.hypot(bx - ax, bz - az))
    tops = []
    s = 0.0
    while s <= L[-1] + 1e-6:
        x = np.interp(s, L, [p[0] for p in pts])
        z = np.interp(s, L, [p[1] for p in pts])
        tops.append((cam.col(x, z), cam.row(height, z), cam.row(0.0, z)))
        s += spacing
    light = lamp_light(lamps)
    for cx, top, foot in tops:
        xi = int(np.floor(cx))
        for y in range(int(round(top)) + 1, int(round(foot)) + 1):
            if 0 <= xi < N and 0 <= y < N:
                T.dot(xi, y, 'nm_cave_path', 0.9 + 0.1 * light[y, xi])
    for (ax, ay, _), (bx, by, _) in zip(tops, tops[1:]):
        n = int(max(abs(bx - ax), abs(by - ay)) * 2) + 2
        for i in range(n):
            q = i / (n - 1)
            x, y = int(np.floor(ax + (bx - ax) * q)), int(round(ay + (by - ay) * q))
            if 0 <= x < N and 0 <= y < N:
                T.dot(x, y, 'nm_cave_path', min(2.2, 1.2 + 0.15 * light[y, x]))
    return tops


# ---- the visitors: seen side on, walking left along the far stretch; h hair, s skin, j jacket, J its lit edge, p trousers, k shoes. Two poses: a stride and feet together.

VISITORS_ART = {
    'adult': [['sh.', 'jJ.', 'jj.', 'p.p'],
              ['sh.', 'jJ.', 'jj.', '.p.']],
    'child': [['sh', 'jJ', 'p.'],
              ['sh', 'jJ', '.p']],
}
VISITORS_FACE = {
    'adult': [['sh.', 'jJ.', 'p.p'],
              ['sh.', 'jJ.', '.p.']],
    'child': [['s.', 'jJ'],
              ['s.', 'jJ']],
}


def walkers(T, P, p, sprites, lamps):
    """The visitors on the far stretch, a conveyor: each covers the whole stretch once a loop, out from behind the stalagmites on the right and in behind the column on the left."""
    x_in, x_out, foot = P['stretch']
    light = lamp_light(lamps)
    span = x_in - x_out
    for kind, phase, skin, hair, cloth, trousers in P['visitors']:
        q = (p / BEATS + phase) % 1.0
        x = int(np.floor(x_in - q * span))
        pose = sprites[kind][(x // 2) % 2]
        lx = min(N - 1, max(0, x + 1))
        rim = float(np.clip(light[foot - 2, lx] / 4.0, 0, 1))
        ink = dict(h=('nm_hair', hair), s=('nm_skin', skin), j=(cloth[0], cloth[1]), J=(cloth[0], cloth[1] + 1.0 + 1.5 * rim),
                   p=(trousers, 1.4 + rim), k=('nm_steel', 0.8))
        T.sprite(pose, x, foot, ink)


# ---- the drip and its ring

DRIP = dict(gather=(8, 12), fall=(12, 16), ring=(16, 30))       # poses


def drip_at(p):
    """(bead 0..1, fall 0..1 or None, ring age in poses or None) at pose p."""
    g0, g1 = DRIP['gather']
    f0, f1 = DRIP['fall']
    r0, r1 = DRIP['ring']
    bead = float(np.clip((p - g0 + 1) / (g1 - g0), 0, 1)) if g0 <= p < f0 else 0.0
    fall = (p - f0 + 1) / (f1 - f0 + 1) if f0 <= p < f1 else None
    ring = p - r0 if r0 <= p < r1 else None
    return bead, fall, ring


def vault(T, P):
    """The vault and the far cavern behind everything: deep blue-brown, lifting a little low in the middle where the far lamps reach, in large soft mottling; never black."""
    y = YY + 0.5
    base = np.interp(y, [r for r, _ in P['vault']], [s for _, s in P['vault']])
    mott = 0.35 * (vn(XX, YY, 9.0, 51) - 0.5) + 0.25 * (vn(XX, YY, 4.0, 52) - 0.5)
    T.put(YY < N, 'nm_cave_stone', whole(np.clip(base + mott + lamp_light(P['far_lamps']), 0.5, 6.5), 2))


# ---- the plan of each version: rows and columns on the panel, (row, centre, half-width) stops top to bottom for each formation

PLAN = {
    True: dict(
        cam=(52.0, 33, 2.4),
        vault=[(0, 0.7), (6, 1.1), (20, 1.4), (34, 1.7), (64, 1.6)],
        far_lamps=[(29, 32, 2.2, 6), (46, 34, 1.0, 5)],
        lamps=[(19, 46, 7.6, 15), (6, 47, 4.6, 11), (41, 46, 4.2, 10), (56, 46, 3.4, 9)],
        far=[[(-1, 28, 3.6), (5, 28.3, 2.2), (14, 28.6, 1.8), (22, 28.2, 2.1), (28, 28, 2.8), (31, 28, 3.6)]],
        near_bank=dict(top=[(44, 48), (49, 45.6), (54, 44.4), (59, 43.6), (64, 42.8)], x0=43, x1=64, foot=64, lamps=[(52, 52, 3.0, 6)]),
        bank=dict(top=[(14, 31), (18, 29.6), (23, 30.8), (27, 29.8), (31, 31.2), (36, 30.2), (40, 31.6), (43, 32.4)], x0=14, x1=43, foot=38.4,
                  lamps=[(28, 40, 4.8, 8), (39, 40, 2.6, 5)]),
        drape=dict(lip=[(33, 1.5), (40, 3.2), (48, 2.6), (56, 3.6), (64, 2.8)], x0=33, x1=64,
                   curtains=[dict(lower=[(36.5, 3), (37, 7), (38.5, 9.5), (40.5, 11.5), (42.5, 14), (43.6, 16.5), (44.6, 14), (45.2, 4)],
                                  folds=[(38.2, 39.6), (42.4, 43.2)], seed=1),
                              dict(lower=[(48.6, 3), (49.2, 8), (51, 11.5), (53.5, 14), (56, 16), (58, 18.5), (60, 21), (61.6, 23.5), (63, 22.5), (64.5, 21)],
                                   folds=[(50.6, 51.6), (54.4, 56.4), (57.4, 59.6), (61.6, 61.8)], seed=4)]),
        drape_lamps=[(42, 26, 4.0, 9), (57, 33, 4.8, 9)],
        group=[dict(stops=[(19, 45.6, 0.8), (21, 45.4, 1.6), (25, 45.1, 2.3), (30, 44.8, 3.0), (34, 44.9, 3.4), (37.5, 44.7, 4.4), (41, 44.8, 5.2)], flutes=0, creases=(34,), amb=(2.6, 3.2)),
               dict(stops=[(24, 57, 1.0), (27, 57, 4.0), (31, 56.5, 6.0), (34, 57, 6.0), (37, 56.5, 7.5), (41.5, 57, 8.5)], flutes=2, creases=(31.5, 37.5), amb=(2.6, 3.2)),
               dict(stops=[(33, 39, 0.5), (36, 39.2, 1.5), (40.6, 39, 2.6)], flutes=0, creases=(), amb=(2.6, 3.0))],
        column=[(-1, 10.5, 10.5), (3, 10.4, 8.0), (7, 10.2, 6.0), (11, 10.0, 4.8), (15, 10.0, 4.3), (19, 10.1, 4.4), (23, 10.0, 5.0), (27, 9.8, 6.0),
                (31, 9.8, 7.2), (35, 9.6, 8.6), (38, 9.6, 9.8), (41, 9.6, 11.0)],
        column_amb=(2.5, 3.0),
        skirt=[(1.5, 36.5, 4.5), (18.5, 37.5, 4.5), (7, 35.5, 5.5), (13, 36.2, 5.0), (22, 39.5, 3.0)], skirt_foot=43.4,
        drip=(24.7, -1, 10, 1.5),                 # the stalactite the drop falls from: column, from row, length, half-width at the top
        land=52,
        vault_tites=[(21, -1, 5, 1.2), (28, -1, 4, 1.0), (30.5, -1, 13, 1.7), (33, -1, 6, 1.1)],
        path=[(1.9, 3.0), (1.3, 5.5), (0.6, 8.0), (0.6, 10.0), (1.4, 12.0), (2.6, 14.0), (3.0, 17.0), (2.6, 18.5), (1.5, 20.5), (-2.0, 20.7), (-8.0, 20.7)],
        half=0.95,
        path_lamps=[(2.6, 4.6, 3.0), (1.8, 9.0, 2.6), (2.2, 12.6, 2.2), (0.0, 21.2, 2.8), (-4.0, 21.2, 2.6)],
        pool=(-3.8, 6.8, 4.6, 5.6, 0.7),
        rail=[(0.95, 3.0), (0.35, 5.5), (-0.35, 8.0)],
        stretch=(44, 14, 39),
        visitors=[('adult', 0.00, 2.0, 0.6, ('nm_cloth_red', 2.0), 'nm_denim'),
                  ('adult', 0.12, 8.0, 5.0, ('nm_cloth_teal', 1.4), 'nm_steel'),
                  ('adult', 0.50, 6.2, 1.6, ('nm_cloth_green', 2.0), 'nm_denim'),
                  ('child', 0.62, 4.6, 0.8, ('nm_cloth_yellow', 1.0), 'nm_denim')]),
    False: dict(
        cam=(36.0, 40, 2.4),
        vault=[(0, 1.0), (8, 1.3), (26, 1.5), (40, 1.8), (64, 1.6)],
        far_lamps=[(30, 40, 2.0, 6), (40, 40, 1.4, 5)],
        lamps=[(13, 50, 7.6, 14), (2, 51, 4.6, 10), (44, 49, 5.5, 7), (58, 48, 4.0, 7)],
        far=[[(31.5, 21.4, 0.5), (34, 21.6, 1.1), (38.6, 21.4, 1.8)],
             [(33, 38.6, 0.5), (35.5, 38.4, 1.0), (38.6, 38.6, 1.5)]],
        mid=[dict(stops=[(28.6, 31.6, 1.6), (29.4, 31.4, 3.4), (30.6, 31.2, 4.8), (32.4, 31, 5.8), (34.4, 31.1, 6.2), (35.8, 31.2, 5.9), (38, 31, 7.0), (41, 31.2, 7.6), (43.6, 31, 8.0)],
                  flutes=5, creases=(35.8,), amb=(2.1, 2.4), lamps=[(26, 40, 4.4, 9), (37, 41, 2.6, 6)])],
        bank=dict(top=[(9, 37.6), (14, 36.6), (19, 37.4), (24, 36.2), (29, 37.2), (34, 36.4), (39, 37.6), (44, 38.4)], x0=9, x1=44, foot=43.6,
                  lamps=[(24, 45, 4.6, 7), (37, 45, 2.6, 5)]),
        drape=dict(lip=[(51, 1.4), (57, 2.6), (64, 2.0)], x0=51, x1=64,
                   curtains=[dict(lower=[(52.2, 2), (52.8, 10), (54.6, 15), (57, 19), (59, 22), (61, 25), (62.6, 28.5), (64.5, 27)],
                                  folds=[(54, 55.4), (57.6, 59.2), (61.4, 62.4)], seed=2)]),
        drape_lamps=[(57, 38, 5.6, 8)],
        group=[dict(stops=[(31, 49.2, 0.7), (33, 49, 1.4), (36.5, 48.8, 2.1), (40, 48.6, 2.7), (43, 48.8, 3.6), (46.6, 48.8, 4.2)], flutes=2, creases=(40,), amb=(2.6, 3.2)),
               dict(stops=[(32, 59, 1.0), (35, 59, 3.4), (38.5, 58.6, 4.8), (41, 59, 4.8), (44.5, 58.6, 6.0), (48, 59, 7.0)], flutes=3, creases=(38.8, 44.8), amb=(2.6, 3.2)),
               dict(stops=[(39.5, 44.6, 0.5), (42, 44.8, 1.3), (46.4, 44.6, 2.2)], flutes=0, creases=(), amb=(2.6, 3.0))],
        column=[(-1, 4.5, 8.0), (3, 4.4, 6.2), (7, 4.2, 4.6), (11, 4.0, 3.6), (16, 4.0, 3.3), (21, 4.1, 3.5), (26, 4.0, 4.2), (31, 3.9, 5.2), (36, 3.8, 6.4),
                (40, 3.8, 7.4), (45, 3.8, 8.4)],
        column_amb=(2.5, 3.0),
        skirt=[(0, 42, 4.0), (10, 42.5, 4.0), (5, 41, 4.6), (13.5, 44.5, 2.6)], skirt_foot=47.4,
        drip=(12.7, -1, 30, 1.6),
        land=56,
        vault_tites=[(46.5, -1, 6, 1.2), (49.5, -1, 10, 1.5), (52, -1, 4, 1.0), (15.5, -1, 8, 1.2)],
        path=[(1.9, 3.0), (1.3, 5.5), (0.6, 8.0), (0.6, 10.0), (1.4, 12.0), (2.6, 13.6), (2.9, 16.0), (1.8, 18.8), (-2.0, 19.2), (-11.0, 19.2)],
        half=0.95,
        path_lamps=[(2.6, 4.6, 3.0), (1.8, 9.0, 2.6), (2.2, 12.4, 2.2), (0.0, 19.8, 2.8), (-4.0, 19.8, 2.6)],
        pool=(-5.4, 6.6, 4.8, 5.4, 0.7),
        rail=[(0.95, 3.0), (0.35, 5.5), (-0.35, 8.0)],
        stretch=(46, 6, 44),
        visitors=[('adult', 0.00, 2.0, 0.6, ('nm_cloth_red', 2.0), 'nm_denim'),
                  ('adult', 0.12, 8.0, 5.0, ('nm_cloth_teal', 1.4), 'nm_steel'),
                  ('adult', 0.50, 6.2, 1.6, ('nm_cloth_green', 2.0), 'nm_denim'),
                  ('child', 0.62, 4.6, 0.8, ('nm_cloth_yellow', 1.0), 'nm_denim')]),
}


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    vault(T, P)
    back = T.copy()
    solid = np.zeros((N, N), bool)
    water, path = floor(T, cam, P)
    for i, stops in enumerate(P['far']):
        solid |= formation(T, stops, 'nm_cave_stone', P['far_lamps'], ambient=2.7, top=4.4, seed=60 + i, rag=0.2)[0]
    for i, g in enumerate(P.get('mid', [])):
        solid |= formation(T, g['stops'], 'nm_cave_stone', g['lamps'], ambient=g['amb'], flutes=g['flutes'], creases=g['creases'], seed=50 + 5 * i, rag=0.25)[0]
    b = P['bank']
    solid |= ledge(T, b['top'], b['x0'], b['x1'], b['foot'], b['lamps'], ambient=2.2)
    d = P['drape']
    vault_ledge(T, d['lip'], d['x0'], d['x1'])
    for c in d['curtains']:
        solid |= curtain(T, d['lip'], c['lower'], P['drape_lamps'], c['folds'], seed=c['seed'])
    before = T.copy()
    walkers(T, P, p, VISITORS_ART if art else VISITORS_FACE, P['lamps'] + b['lamps'])
    walked = T.copy()
    keep = (walked.step != before.step) | (walked.name != before.name)
    for i, g in enumerate(P['group']):
        on = formation(T, g['stops'], 'nm_cave_stone', P['lamps'], ambient=g.get('amb', 1.8), flutes=g['flutes'], creases=g['creases'], seed=80 + 7 * i, rag=0.15)[0]
        outline(T, on, keep)
        solid |= on
    on = formation(T, P['column'], 'nm_cave_stone', P['lamps'], ambient=P['column_amb'], flutes=3, ridge=1.2, deep=2.0, seed=90, rag=0.2)[0]
    on |= skirt(T, P['skirt'], P['skirt_foot'], P['lamps'], seed=93)
    outline(T, on, keep | water)
    solid |= on
    pillar = on.copy()
    dx, dy, dl, dw = P['drip']
    solid |= stalactites(T, [(dx, dy, dl, dw)], lamps=P['lamps'] + P['far_lamps'], ambient=(2.4, 3.2), seed=97)
    dx = int(np.floor(dx + 0.3))
    bead, fall, ring = drip_at(p)
    rg = None
    if ring is not None:
        rg = (dx + 0.5, P['land'] + 0.5, 2.2 + 0.9 * ring, 3.6 * (1 - ring / 15.0))
    mirror(T, water, ring=rg, behind=(before, walked), bright=pillar)
    if 'near_bank' in P:
        b = P['near_bank']
        ledge(T, b['top'], b['x0'], b['x1'], b['foot'], b['lamps'], ambient=1.3, seed=74, avoid=path)
    rail(T, cam, P['rail'], 1.6, 0.85, P['lamps'] + [(cam.col(x, z), cam.row(0, z), a, 6) for x, z, a in P['path_lamps']])
    solid |= stalactites(T, P['vault_tites'], lamps=P['far_lamps'], ambient=(2.4, 3.2), seed=33)
    halo(T, back, solid)
    tip = dy + dl
    if bead > 0:
        T.dot(dx, tip, 'nm_cave_stone', 4.0 + 4.5 * bead)
    if fall is not None:
        y = tip + (P['land'] - tip) * fall ** 1.6
        T.dot(dx, y, 'nm_cave_stone', 7.8)
        T.dot(dx, y - 1, 'nm_cave_stone', 5.6)
    despeckle(T)
    uncross(T)
    return T


def despeckle(T, names=('nm_cave_stone', 'nm_cave_drape', 'nm_cave_path'), lum=20):
    """Lift any lone rock pixel darker than all eight of its neighbours (a dark speck reads as an eye or a hole) to their middle step."""
    im = np.zeros((N, N, 3))
    T.lay(im)
    g = im @ np.array([0.299, 0.587, 0.114])
    rock = T.isa(*names)
    for y in range(1, N - 1):
        for x in range(1, N - 1):
            if rock[y, x]:
                nb = np.delete(g[y - 1:y + 2, x - 1:x + 2].ravel(), 4)
                if g[y, x] < nb.min() - lum and rock[y - 1:y + 2, x - 1:x + 2].all():
                    T.step[y, x] = float(np.median(np.delete(T.step[y - 1:y + 2, x - 1:x + 2].ravel(), 4)))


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cavern')


def vault_stops():
    """The face's vault behind the clock, as (row, colour) stops: its brightest step in each row."""
    T = Tones()
    vault(T, PLAN[False])
    return [(y, pk.shade('nm_cave_stone', float(T.step[y, 10:55].max()))) for y in range(0, 28, 3)]


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies={'cavern vault': vault_stops()})
    pk.finish(problems, code)
