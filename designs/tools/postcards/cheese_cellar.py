"""cheese-cellar: a stone cellar lined with wheels of cheese, a cheesemaker tapping one and listening, lantern light, a hopeful mouse; Vermont, on a 64x64 LED panel.

The picture. A low vaulted cellar of rough fieldstone, seen from the right of the middle of its aisle and turned a little toward the left wall. Wooden shelves run along
both walls in four tiers, receding toward the far end, and on every board lie wheels of cheese, round and squat, rinds from cream to tan, each a little different in size
and shade, their curved sides toward the aisle and, on the tiers below the eye, their tops showing as ovals. A small electric lantern hangs on a chain from the vault
near the left shelves and gives one warm, steady light; a reflector behind its bulb sends most of it to the left wall. The near wheels and the stones round it glow honey
and amber, the light falls off along the aisle into blue-grey shade, the far end wall almost dark, and the shelves along the right wall stand in blue shade with only a
little light on their wheels. Each board throws the tier under it into shadow where the light comes in over its edge. At the left shelves, at one scale with them, a
cheesemaker in a green work shirt, a soft teal knit cap, dark trousers, boots and a pale apron stands side-on: the feet together under the hips, leaning a little from
the hips toward a wheel on the third tier. The apron is a cream canvas panel on the front of the body, a narrow bib over the chest and a wider skirt over the thighs to
the knees, tied at the waist with the string running round to a knot at the back. The near arm runs shoulder, elbow, forearm to the knuckles at the wheel's rind, the
far hand rests on the edge of the board below, and the head, in three-quarter view toward the wheel (one eye, the nose on the wheel side, the near ear, hair under the
cap at the back of the neck), leans in to listen. On the floor in front of the shelves a mouse creeps out of the bottom shelf's shadow: a solid small shape, warm
grey-brown in the lantern's light and a little lighter along the back, with a pointed head, a round ear standing up, one dark eye and a tail trailing straight back to
the floor. No wheel, board or wall carries a mark or a word.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). Frame 0: the cheesemaker is tapping, knuckles at the rind, and the mouse is a
little way out of the shadow. Six slow taps, one every second pose, while the mouse creeps forward a pixel every second pose; the tapping stops and the mouse freezes,
nose up. The cheesemaker holds still, listening, then straightens a little and lifts the head from the wheel, and the mouse turns and slips back under the shelf.
The cheesemaker leans in again, the tapping starts, and the mouse peeks out once more: frame 0. The lantern never changes.

The face. The same cellar from a little further back and lower in the panel, so the clock and the date sit on the stones of the vault in the series' light pair; there
the lantern hangs at the left of the clock over the top shelf, and the vault behind the text is held dark enough for the pair (`hold_text`). The cheesemaker's head stays
below row 28, so nothing at x 10-54 above it changes.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.3 m over the floor right of the aisle's middle, turned 11 degrees (art) or 30 (face) toward the left
wall; the cellar is 3.4 m wide and 9 m long, its walls 1.95 m to the vault's springing and the vault's crown 2.6 m. Shelves 0.55 m deep with boards at 0.28, 0.72, 1.16
and 1.60 m; wheels 0.34-0.44 m across and 0.13-0.19 m thick (the tapped one 0.40 by 0.24). The cheesemaker stands 2.66 m (art) or 2.9 m (face) from the eye along its
view: art 18.1 px a metre, 30.7 rows for 1.7 m, drawn 30 rows leaning and 31 straightened; face 13.8 px a metre, 23.5 rows, drawn 24 and 25. The mouse (0.09 m from
nose to rump, 0.08 m of tail) is about 2 m from the eye: 2.2 px in the art and 1.7 px on the face by measure, drawn 7 and 6 px from nose to rump with a 3 px tail
so that it reads at all.

Ramps: the series' vt_* from the opener (covered_bridge_brook.py), and the cellar's own: vt_cellar_stone (fieldstone and the floor's flags, blue-grey shade through mauve
to honey), vt_cellar_wood (shelf boards), vt_cellar_rind and vt_cellar_tan (cream and tan rinds). Helpers from the opener: `Tones`, `poly`, `uncross`, `inks`, `curve`,
`vn`, `ease`, `whole`, `colours`, `beat`. This design's: `Camera` (with a turn), `survey` (the cellar traced in metres: vault, walls, floor, shelves, the posts against
the wall and the wheels on the boards), `wheel_hit`, `stones` (fieldstone and flags as irregular domed cells with soft joints), `lit` (the lantern's light, its cap and
reflector, the boards' and wheels' shadows), `pixels` (each pixel whole to what covers most of it), `figure` (the cheesemaker drawn by hand for each version in `FIG`:
a body, an arm for each pose and a head for listening or looking), `lantern`, `MICE`, `hold_text` (keeps the stones behind the clock dark enough for the light pair)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cheese-cellar'
FRAMES, SPEED = 48, 200
META = {"title": "Cheese Cellar", "category": "creative",
        "description": "In a vaulted fieldstone cellar in Vermont, shelves of cheese wheels glow in a lantern's warm light while a cheesemaker taps one and listens, and a hopeful mouse creeps out below. "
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

pk.register_ramps({
    # ---- the cellar's own, lit by one warm lamp: blue-grey where its light does not reach, mauve, then honey and amber
    # fieldstone and floor flags: ink (0-1), blue-grey (2-3), mauve grey (4-5), warm stone (6-7), honey (8-10)
    'vt_cellar_stone': pk.make_ramp(['#0E0E1A', '#22243A', '#44445C', '#76646C', '#B48A70', '#F2C88E']),
    # shelf boards: blue-brown shade (0-2), brown (3-5), amber lit (6-8), pale edge (9-10)
    'vt_cellar_wood': pk.make_ramp(['#120C18', '#2C1E28', '#4E3430', '#80542E', '#BA8440', '#EEC274']),
    # cream rinds: violet-grey shade (0-2), dusty cream (3-5), lit cream (6-8), pale (9-10)
    'vt_cellar_rind': pk.make_ramp(['#1E1A2C', '#4C3E46', '#8A7056', '#C8A460', '#EED088', '#FFF2C8']),
    # tan rinds: plum shade (0-2), brown tan (3-5), lit tan (6-8), pale (9-10)
    'vt_cellar_tan': pk.make_ramp(['#22162A', '#502C34', '#8E5236', '#C47E3E', '#E8AC5E', '#FCDC9C']),
})

SUB = 4                                # rays a pixel, each way

# ---- the cellar in metres: x across the aisle (right +), y up, z down the aisle away from the eye
HALF = 1.7                             # half the cellar's width
SPRING, CROWN = 1.95, 2.6              # the vault springs from the walls at 1.95 m; its crown
YC = (CROWN ** 2 - SPRING ** 2 - HALF ** 2) / (2 * (CROWN - SPRING))     # the vault's circle: its middle and radius
RV = CROWN - YC
END = 9.0                              # the far end wall
DEEP = 0.55                            # shelves, wall to front edge
TIERS = (0.28, 0.72, 1.16, 1.60)       # the boards' tops
BOARD = 0.05
POSTS = (0.25, 2.65, 5.05, 7.45)
ZP = 2.5                               # the cheesemaker's plane
TAPPED = (-HALF + 0.32, 2, ZP + 0.05)  # the wheel being tapped: x of its middle, tier, z

# what a ray can land on
STONE, FLOOR, WOOD, RIND, RIND_TOP = range(5)
SKY = -1


class Camera:
    """A pinhole looking down the aisle, turned `yaw` degrees toward the left wall: f px a metre at 1 m, the eye at `eye`, the view's middle at (u0, v0) on the panel."""

    def __init__(self, f, u0, v0, eye, yaw=0.0):
        self.f, self.u0, self.v0, self.eye = f, u0, v0, np.array(eye, float)
        a = math.radians(yaw)
        self.fw, self.rt, self.up = np.array([-math.sin(a), 0, math.cos(a)]), np.array([math.cos(a), 0, math.sin(a)]), np.array([0, 1.0, 0])

    def screen(self, p):
        q = np.asarray(p, float) - self.eye
        d = q @ self.fw
        return self.u0 + self.f * (q @ self.rt) / d, self.v0 - self.f * q[..., 1] / d

    def rays(self, k=SUB, norm=True):
        g = (np.arange(N * k) + 0.5) / k
        sx, sy = np.meshgrid(g, g)
        D = self.fw + ((sx - self.u0) / self.f)[..., None] * self.rt + (-(sy - self.v0) / self.f)[..., None] * self.up
        D = D.reshape(-1, 3)
        return D / np.linalg.norm(D, axis=1)[:, None] if norm else D


def wheels():
    """Every wheel on the shelves: (x, y0, z, radius, height, ramp, tone): lying flat, a little apart, unlike in size and shade, a gap here and there."""
    out = []
    for side in (-1, 1):
        for i, ty in enumerate(TIERS):
            z = 0.22 + 0.2 * _hash(i, side, 61)
            while z < END - 0.3:
                h = float(_hash(z * 7, i + 3 * side, 62))
                r = 0.17 + 0.05 * float(_hash(z * 3, i - side, 63))
                if h > 0.08:
                    x = side * (HALF - DEEP / 2 + 0.05 * (float(_hash(z, i, 64)) - 0.5))
                    tall = 0.13 + 0.06 * float(_hash(z * 5, i, 65))
                    ramp = 'vt_cellar_tan' if float(_hash(z * 11, i + side, 66)) < 0.4 else 'vt_cellar_rind'
                    out.append((x, ty, z + r, r, tall, ramp, 0.8 * (float(_hash(z * 13, i, 67)) - 0.5)))
                z += 2 * r + 0.16 + 0.16 * float(_hash(z * 2, i + side, 68))
    # the tapped wheel: brought to the board's front edge, so its rind faces the cheesemaker, in front of any it lands on
    x, i, z = TAPPED
    out = [w for w in out if not (w[0] < 0 and w[1] == TIERS[i] and abs(w[2] - z) < 0.42)]
    out.append((x, TIERS[i], z, 0.2, 0.24, 'vt_cellar_rind', 0.3))
    return out


WHEELS = wheels()


def boxes():
    """The shelves' boards and the posts behind their front edges, as (x0, x1, y0, y1, z0, z1)."""
    out = []
    for side in (-1, 1):
        x0, x1 = sorted((side * HALF, side * (HALF - DEEP)))
        for ty in TIERS:
            out.append((x0, x1, ty - BOARD, ty, 0.0, END - 0.12))
        px = side * (HALF - 0.04)
        for pz in POSTS:
            out.append((min(px, px + side * 0.07), max(px, px + side * 0.07), 0.0, TIERS[-1] - BOARD, pz, pz + 0.07))
    return out


BOXES = boxes()


def box_hit(O, D, b):
    """Where rays from O (one point or one a ray) meet a box: distance (inf: none) and which face (0 x, 1 y, 2 z)."""
    lo, hi = np.array(b[0::2]), np.array(b[1::2])
    with np.errstate(divide='ignore', invalid='ignore'):
        a, c = (lo - O) / D, (hi - O) / D
    near, far = np.minimum(a, c), np.maximum(a, c)
    t0, t1 = near.max(1), far.min(1)
    return np.where((t0 < t1) & (t0 > 1e-4), t0, np.inf), near.argmax(1)


def wheel_hit(O, D, w):
    """Where rays meet one lying wheel: distance, whether on its top, and the normal (the side bulges a little, the top's rim is rounded)."""
    cx, y0, cz, r, h = w[:5]
    ox, oz = O[0] - cx, O[2] - cz
    dx, dy, dz = D[:, 0], D[:, 1], D[:, 2]
    a = dx * dx + dz * dz
    b = 2 * (ox * dx + oz * dz)
    c = ox * ox + oz * oz - r * r
    disc = b * b - 4 * a * c
    with np.errstate(invalid='ignore', divide='ignore'):
        ts = (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a)
        ys = O[1] + ts * dy
        side = (disc > 0) & (ts > 0) & (ys >= y0) & (ys <= y0 + h)
        tt = (y0 + h - O[1]) / dy
        px, pz = ox + tt * dx, oz + tt * dz
        top = (dy < 0) & (tt > 0) & (px * px + pz * pz <= r * r)
    t = np.where(side, ts, np.inf)
    t = np.where(top & (tt < t), tt, t)
    on_top = top & (tt <= np.where(side, ts, np.inf))
    sx, sz = (ox + ts * dx) / r, (oz + ts * dz) / r
    u = (ys - y0) / h * 2 - 1                                 # -1 foot .. 1 shoulder of the side
    n_side = np.stack([sx, 0.22 * u, sz], 1)
    rad = np.sqrt(px * px + pz * pz) / r
    rim = np.clip((rad - 0.85) / 0.15, 0, 1)                  # the top rounds over into the side
    n_top = np.stack([px / r * rim * 1.4, np.ones_like(px), pz / r * rim * 1.4], 1)
    n = np.where(on_top[:, None], n_top, n_side)
    n = n / np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]
    return t, on_top, n, np.where(on_top, rad, np.abs(u))


def survey(cam):
    """One look down the aisle: for every ray its thing (obj), material, place, normal and a tone of its own (the stone's cell, the wheel's shade)."""
    O, D = cam.eye, cam.rays()
    n = len(D)
    T = np.full(n, np.inf)
    mat, obj = np.full(n, SKY), np.full(n, -1)
    tone, nrm = np.zeros(n), np.zeros((n, 3))
    ramp = np.zeros(n, int)                                  # 0 stone, 1 wood, 2 rind, 3 tan

    def take(t, m, o, s, normal, rp):
        on = t < T
        T[on], obj[on], ramp[on] = t[on], o, rp
        mat[on] = np.broadcast_to(m, (n,))[on]
        tone[on] = np.broadcast_to(s, (n,))[on]
        nrm[on] = np.broadcast_to(normal, (n, 3))[on]

    with np.errstate(divide='ignore', invalid='ignore'):
        # floor
        t = np.where(D[:, 1] < 0, -O[1] / D[:, 1], np.inf)
        p = O + D * np.where(np.isfinite(t), t, 0)[:, None]
        take(t, FLOOR, 0, stones(p[:, 0], p[:, 2], (0.62, 0.48), 3, flags=True), (0, 1, 0), 0)
        # side walls up to the springing
        for side, o in ((-1, 1), (1, 2)):
            t = np.where(D[:, 0] * side > 0, (side * HALF - O[0]) / D[:, 0], np.inf)
            y = O[1] + D[:, 1] * t
            t = np.where(y <= SPRING, t, np.inf)
            p = O + D * np.where(np.isfinite(t), t, 0)[:, None]
            take(t, STONE, o, stones(p[:, 2], p[:, 1], (0.36, 0.22), 5 + o), (-side, 0, 0), 0)
        # the vault
        oy = O[1] - YC
        a = D[:, 0] ** 2 + D[:, 1] ** 2
        b = 2 * (O[0] * D[:, 0] + oy * D[:, 1])
        c = O[0] ** 2 + oy ** 2 - RV ** 2
        t = (-b + np.sqrt(np.maximum(b * b - 4 * a * c, 0))) / (2 * a)
        p = O + D * np.where(np.isfinite(t), t, 0)[:, None]
        t = np.where(p[:, 1] > SPRING, t, np.inf)
        arc = RV * np.arctan2(p[:, 0], p[:, 1] - YC)
        vn_ = np.stack([-p[:, 0], -(p[:, 1] - YC), 0 * p[:, 0]], 1) / RV
        take(t, STONE, 3, stones(p[:, 2], arc, (0.38, 0.21), 9), vn_, 0)
        # the end wall
        t = np.where(D[:, 2] > 0, (END - O[2]) / D[:, 2], np.inf)
        p = O + D * np.where(np.isfinite(t), t, 0)[:, None]
        take(t, STONE, 4, stones(p[:, 0], p[:, 1], (0.34, 0.22), 11), (0, 0, -1), 0)
    for i, b in enumerate(BOXES):
        t, face = box_hit(O[None, :], D, b)
        normal = np.where((face == 1)[:, None], (0, 1.0, 0), np.where((face == 0)[:, None], (np.sign(-b[0] - b[1]) * -1.0, 0, 0), (0, 0, -1.0)))
        normal = np.where((face == 1)[:, None] & (D[:, 1:2] > 0), (0, -1.0, 0), normal)
        grain = 0.5 * (float(_hash(i, 0, 71)) - 0.5) + np.where(face == 0, 0.4, 0.0)
        take(t, WOOD, 10 + i, grain, normal, 1)
    for i, w in enumerate(WHEELS):
        t, top, nn, rad = wheel_hit(O, D, w)
        p = O + D * np.where(np.isfinite(t), t, 0)[:, None]
        mottle = 0.5 * (vn(p[:, 0] * 40 + p[:, 2] * 30, p[:, 1] * 40 + p[:, 2] * 25, 1.0, 80 + i) - 0.5)
        s = w[6] + mottle + np.where(top, 1.5 - 0.4 * rad, 0.4 * (1 - rad) - 0.8)
        take(t, np.where(top, RIND_TOP, RIND), 100 + i, s, nn, 2 if w[5] == 'vt_cellar_rind' else 3)
    P = O + D * np.where(np.isfinite(T), T, 20)[:, None]
    return dict(T=T, mat=mat, obj=obj, tone=tone, n=nrm, P=P, ramp=ramp)


def stones(u, v, size, seed, flags=False):
    """Fieldstone (or the floor's flags) on a surface's own (u, v) in metres: irregular cells of unlike tone, each a little domed, with soft dark joints. Returns a tone in
    ramp steps to add (joints about -1.3)."""
    cw, ch = size
    fu, fv = u / cw, v / ch
    iu, iv = np.floor(fu), np.floor(fv)
    d1, d2 = np.full(u.shape, 9.0), np.full(u.shape, 9.0)
    cell = np.zeros(u.shape)
    for du in (-1, 0, 1):
        for dv in (-1, 0, 1):
            cu, cv = iu + du, iv + dv
            off = (cv % 2) * 0.5 if not flags else 0.0          # courses half-staggered, but every stone moved on its own
            px = cu + off + 0.15 + 0.7 * _hash(cu, cv, seed)
            py = cv + 0.2 + 0.6 * _hash(cu, cv, seed + 1)
            d = np.hypot((fu - px) * cw, (fv - py) * ch * (1.25 if not flags else 1.0))
            nearer = d < d1
            d2 = np.where(nearer, d1, np.minimum(d2, d))
            cell = np.where(nearer, _hash(cu, cv, seed + 2), cell)
            d1 = np.where(nearer, d, d1)
    border = d2 - d1
    joint = np.clip((0.028 - border) / 0.02, 0, 1)
    dome = np.clip(1 - d1 / (0.55 * min(cw, ch)), 0, 1)
    return (1.0 if not flags else 0.6) * (cell - 0.5) + 0.55 * dome - (1.3 if not flags else 0.9) * joint


def lit(S, plan):
    """Every ray's tone as a ramp step: its own tone, a cool fill that dies along the aisle, and the lantern's light, with the boards' shadows."""
    P, n, mat = S['P'], S['n'], S['mat']
    lamp = np.array(plan['lamp'])
    v = lamp - P
    d = np.linalg.norm(v, axis=1)
    cos = np.clip((n * v).sum(1) / np.maximum(d, 1e-6), 0, 1)
    shadow = np.zeros(len(P), bool)
    Dl = v / np.maximum(d, 1e-6)[:, None]
    for b in BOXES:
        t, _ = box_hit(P + Dl * 0.01, Dl, b)
        shadow |= t < d - 0.02
    for w in WHEELS:
        if abs(w[2] - lamp[2]) < 2.5:
            t, _, _, _ = wheel_hit_from(P + Dl * 0.01, Dl, w)
            shadow |= t < d - 0.02
    att = 1.0 / (1.0 + (d / plan['reach']) ** 2)
    cap = np.clip((0.9 + Dl[:, 1]) / 0.3, 0.3, 1.0)       # the lantern's cap shades the stones straight above it
    back = np.clip((Dl[:, 0] + 0.5) / 0.7, plan['spill'], 1.0)   # the lantern's reflector sends its light to the left shelves; the aisle's other side gets a spill
    light = cos * att * cap * back * np.where(shadow, 0.3, 1.0)
    base = {STONE: 0.9, FLOOR: 0.8, WOOD: 1.0, RIND: 1.4, RIND_TOP: 1.6}
    gain = {STONE: 8.2, FLOOR: 7.0, WOOD: 7.4, RIND: 8.0, RIND_TOP: 8.0}
    step = np.zeros(len(P))
    for m in (STONE, FLOOR, WOOD, RIND, RIND_TOP):
        on = mat == m
        fill = 0.7 * np.exp(-np.maximum(d[on] - 1.0, 0) / 3.0)
        step[on] = base[m] + S['tone'][on] + fill + gain[m] * light[on] ** 0.62
    return np.clip(step, 0, 9.6)


def wheel_hit_from(O, D, w):
    """wheel_hit for rays that each start from their own point."""
    cx, y0, cz, r, h = w[:5]
    ox, oy, oz = O[:, 0] - cx, O[:, 1], O[:, 2] - cz
    dx, dy, dz = D[:, 0], D[:, 1], D[:, 2]
    a = dx * dx + dz * dz
    b = 2 * (ox * dx + oz * dz)
    c = ox * ox + oz * oz - r * r
    disc = b * b - 4 * a * c
    with np.errstate(invalid='ignore', divide='ignore'):
        ts = (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a)
        ys = oy + ts * dy
    t = np.where((disc > 0) & (ts > 0) & (ys >= y0) & (ys <= y0 + h) & (c > 0), ts, np.inf)
    return t, None, None, None


RAMPS = ('vt_cellar_stone', 'vt_cellar_wood', 'vt_cellar_rind', 'vt_cellar_tan')


def pixels(S, step):
    """Give each pixel whole to one thing: the object that covers most of it, then its own mean tone."""
    order = lambda a: a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)
    obj, step, ramp = order(S['obj'] + 1), order(step), order(S['ramp'])
    T = Tones()
    for y in range(N):
        for x in range(N):
            o = np.bincount(obj[y, x]).argmax()
            m = obj[y, x] == o
            T.dot(x, y, RAMPS[int(ramp[y, x][m][0])], float(step[y, x][m].mean()))
    return T


# ---- the cheesemaker, drawn by hand in side view facing left (toward the left shelves), lit from the lantern up and to their left. One body: the feet together under
# the hips, a slight lean forward from the hips, the apron on the front of it (a bib over the chest, tied at the waist with the string round to a knot at the back,
# hanging to the knees, the bib narrower than the skirt), the far hand resting on the edge of the board below; an arm for each pose (shoulder, elbow, forearm to the
# knuckles at the rind, or drawn back) and a head laid over it in three-quarter view toward the wheel (one eye, the nose on the wheel side, the near ear, hair under
# the cap at the back of the neck), leant in toward the wheel while listening and raised when they straighten. Letters: c cap, C lit cap, h hair, s skin, S lit skin,
# d shaded skin, r ear, e eye, n nose; K knuckles, k their shade; g shirt, G lit shoulder, q sleeve, Q lit sleeve, f far sleeve, F far hand; a apron, A its lit front
# edge, u its shaded fold, w the waist string, W its knot; p trousers, P lit shin, x their shaded back; b boots, B lit toe. FOOT: the column and row standing on the floor.

FIG = {
    True: dict(
        body=['.................',
              '.................',
              '.................',
              '.................',
              '.................',
              '.................',
              '........swGg.....',
              '........AauGgz...',
              '........Aauggz...',
              '........Aauggz...',
              '........Aaugggz..',
              '.........Aauggz..',
              '.......ffAauggz..',
              '......ff.Aawwwww.',
              '.....ff..AaaupxwW',
              '....ff...Aaaupx..',
              '..FFf....Aaauppx.',
              '.........Aaauppx.',
              '.........Aaaupx..',
              '.........Aaaupx..',
              '.........Aaaupx..',
              '.........Aaaupx..',
              '.........Aaaupx..',
              '.........uuuupx..',
              '..........PPpx...',
              '..........PPpx...',
              '..........PPpx...',
              '..........PPpx...',
              '........BBbbbX...',
              '........bbbbbX...'],
        arm={'tap': ['.................',
                     '.................',
                     '.................',
                     '.................',
                     '.................',
                     '.................',
                     '.........QQq.....',
                     '...KS.....Qqz....',
                     '...kSQ....Qqz....',
                     '.....QQq..Qqz....',
                     '.......QQqQqz....',
                     '.........qqqz....'],
             'lift': ['.................',
                      '.................',
                      '.................',
                      '.................',
                      '.................',
                      '.................',
                      '.........QQq.....',
                      '.....KS...Qqz....',
                      '.....kSQ..Qqz....',
                      '.......QQ.Qqz....',
                      '........QqQqz....',
                      '.........qqqz....']},
        head={'listen': ['..cCC.',
                         '.cCCCc',
                         '.SSSrh',
                         '.eSsrh',
                         'nSSsdh',
                         '..Ssd.'],
              'up': ['..cCC.',
                     '.cCCCc',
                     '.SSSrh',
                     '.eSsrh',
                     'nSSsdh',
                     '..Ssd.']},
        head_at={'listen': (5, 0), 'up': (6, -1)}, nose=(6, 4), neck=(8, 5), foot=(12, 29)),
    False: dict(
        body=['.............',
              '.............',
              '.............',
              '.............',
              '......swG....',
              '......AaGgz..',
              '......Aaggz..',
              '......Aaggz..',
              '.....ffAagz..',
              '....ff.Aawwww',
              '..FFf..AaupxW',
              '.......Aaupx.',
              '.......Aaupx.',
              '.......Aaupx.',
              '.......Aaupx.',
              '.......uuupx.',
              '........PPx..',
              '........PPx..',
              '........PPx..',
              '........PPx..',
              '........PPx..',
              '......BBbbX..',
              '......bbbbX..'],
        arm={'tap': ['.............',
                     '.............',
                     '.............',
                     '.............',
                     '.......QQ....',
                     '...KS...Qz...',
                     '.....QQ.Qz...',
                     '.......QQz...'],
             'lift': ['.............',
                      '.............',
                      '.............',
                      '.............',
                      '.......QQ....',
                      '.....KS.Qz...',
                      '......QQQz...',
                      '.......QQz...']},
        head={'listen': ['.cCc.',
                         '.SSrh',
                         'neSrh',
                         '.Ssdh',
                         '..sd.'],
              'up': ['.cCc.',
                     '.SSrh',
                     'neSrh',
                     '.Ssdh',
                     '..sd.']},
        head_at={'listen': (4, -1), 'up': (5, -2)}, nose=(5, 2), neck=(7, 3), foot=(9, 22)),
}
SKIN = 4.2                              # brown skin (vt_skin 4-5)
FIGURE_INK = dict(h=('vt_hair', 0.8), c=('vt_cloth_teal', 2.8), C=('vt_cloth_teal', 4.2), s=('vt_skin', SKIN), S=('vt_skin', SKIN + 1.4), d=('vt_skin', SKIN - 1.2),
                  r=('vt_skin', SKIN - 0.6), n=('vt_skin', SKIN + 0.6), e=('vt_hair', 0.3), K=('vt_skin', SKIN + 1.4), k=('vt_skin', SKIN - 0.6),
                  g=('vt_cloth_green', 2.4), G=('vt_cloth_green', 3.6), z=('vt_cloth_green', 1.4), q=('vt_cloth_green', 3.6), Q=('vt_cloth_green', 4.8), f=('vt_cloth_green', 2.0), F=('vt_skin', SKIN + 0.4),
                  a=('vt_weathered', 7.6), A=('vt_weathered', 8.6), u=('vt_weathered', 6.2), w=('vt_weathered', 6.4), W=('vt_weathered', 7.0),
                  p=('vt_steel', 2.0), P=('vt_steel', 3.0), x=('vt_steel', 1.2), X=('vt_steel', 0.8), b=('vt_steel', 0.8), B=('vt_steel', 1.8))


def figure(cam, pose, art):
    """The cheesemaker in one pose: {(x, y): (ramp, step)} of the pixels it covers."""
    F = FIG[art]
    fx, fy = cam.screen(np.array([-0.66, 0.0, ZP]))
    x0, y0 = int(round(float(fx))) - F['foot'][0], int(round(float(fy))) - F['foot'][1]
    out = {}
    for rows in (F['body'], F['arm']['lift' if pose == 'lift' else 'tap']):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in FIGURE_INK:
                    out[(x0 + i, y0 + j)] = FIGURE_INK[ch]
    look = 'up' if pose == 'up' else 'listen'
    hx, hy = F['head_at'][look]
    if pose == 'mid':
        hy -= 1
    for j, row in enumerate(F['head'][look]):
        for i, ch in enumerate(row):
            if ch in FIGURE_INK:
                out[(x0 + hx + i, y0 + hy + j)] = FIGURE_INK[ch]
    if look == 'up':
        out[(x0 + hx + F['nose'][0] - hx, y0 + hy + F['nose'][1])] = FIGURE_INK['n']
    if hy < F['head_at']['listen'][1]:                         # the neck, a pixel longer when the head comes up
        out[(x0 + F['neck'][0], y0 + F['neck'][1])] = FIGURE_INK['d']
    return out


# ---- the lantern: a small electric hurricane lantern, a steady bulb in a glass globe between a cap and a base, on a chain from the vault

LANTERN = {
    True: ['.kk.',
           'kKKk',
           'lGGl',
           'lWWl',
           'lGGl',
           'kKKk'],
    False: ['kKk',
            'lWl',
            'lGl',
            'kKk'],
}
LANTERN_INK = dict(k=('vt_steel', 1.0), K=('vt_steel', 2.6), l=('vt_lamp', 5.6), G=('vt_lamp', 7.6), W=('vt_lamp', 9.6))


def lantern(T, cam, art, lamp):
    rows = LANTERN[art]
    x, y = cam.screen(lamp)
    x0, y0 = int(round(float(x))) - len(rows[0]) // 2, int(round(float(y))) - len(rows) // 2
    T.sprite(rows, x0, y0 + len(rows) - 1, LANTERN_INK)
    # the chain up to the vault: one dark column in links, stopping where the stones begin
    top = YC + math.sqrt(RV ** 2 - lamp[0] ** 2)
    _, ty = cam.screen(np.array([lamp[0], top, lamp[2]]))
    cx = x0 + len(rows[0]) // 2 - (0 if art else 1)
    for yy in range(max(0, int(round(float(ty)))), y0):
        T.dot(cx, yy, 'vt_steel', 0.8 if (yy % 2) else 1.6)


# ---- the mouse, drawn by hand facing right (out of the shelf's shadow into the aisle), warm grey-brown and lit by the lantern: a rounded body, a pointed head with a
# round ear standing up behind the nose, one dark eye, the body filled solid and a little lighter along the back, the tail trailing straight back and down to the
# floor. B lit back, b body, o ear, e eye, N snout, t tail, k its shadow on the floor.
MICE = {
    True: {'creep': ['........oo..',
                     '.....BBBBbe.',
                     '....bbbbbbbN',
                     '...tbbbbbb..',
                     '.tt.kkkkkk..'],
           'up': ['........oo..',
                  '.......BBbe.',
                  '.....BBbbbN.',
                  '....bbbbbb..',
                  '...tbbbbbb..',
                  '.tt.kkkkk...']},
    False: {'creep': ['.......o..',
                      '....BBBbe.',
                      '...bbbbbbN',
                      '..tbbbbb..',
                      'tt.kkkkk..'],
            'up': ['.......o..',
                   '......Bbe.',
                   '....BBbbN.',
                   '...bbbbb..',
                   '..tbbbbb..',
                   'tt.kkkk...']},
}
MOUSE_INK = {v: dict(B=('vt_bark', 6.4 - d), b=('vt_bark', 4.2 - d), o=('vt_bark', 4.8 - d), e=('vt_hair', 0.2), N=('vt_bark', 5.4 - d),
                     t=('vt_bark', 3.8 - d), k=('vt_bark', 1.6)) for v, d in ((True, 0.0), (False, 0.3))}


# ---- the story, pose by pose (32 poses on the beat): what the cheesemaker does, and where the mouse is (px out from the shelf's edge; None: out of sight under it)

def act(p):
    """The cheesemaker's pose at pose p: taps on even poses from 28 round to 6, then rests the knuckles on the rind, straightens to think from 14 to 21, and leans in again."""
    if p >= 27 or p <= 6:
        return 'tap' if p % 2 == 0 else 'lift'
    if p <= 13 or p >= 23:
        return 'rest'
    return 'mid' if p in (14, 22) else 'up'


def mouse_at(p):
    """(offset in px, sprite, facing right, in shade) at pose p: it creeps out a pixel every second pose while the tapping goes on, freezes nose up when it stops, slips back
    under the shelf when the cheesemaker straightens, and peeks out again as the tapping starts."""
    if p >= 28:
        return (-2 + (p - 28) // 2, 'creep', True)
    if p <= 6:
        return (p // 2, 'creep', True)
    if p <= 15:
        return (3, 'up', True)
    if p <= 21:
        return (18 - p, 'creep', False)
    return None


PLAN = {
    True: dict(cam=(48.0, 36.0, 27.0, (0.4, 1.3, 0.0), 11.0), reach=5.0, spill=0.5, lamp=(-0.90, 1.80, 1.5), mouse=(-1.12, 1.7), shelf_edge=-1.15),
    False: dict(cam=(40.0, 31.5, 36.0, (0.8, 1.3, 0.0), 30.0), reach=5.0, spill=0.5, lamp=(-1.05, 1.80, 1.4), mouse=(-1.05, 1.38), shelf_edge=-1.08, quiet=(0, 63, 24)),
}

_STILL = {}


def ceiling(r):
    """The highest step of a ramp, in half steps, that the light text pair reads on at 4.6:1."""
    st = 10.0
    while st > 0 and min(pk.contrast(rgb(t), tuple(colours(r, np.array(st)))) for t in TEXT_LIGHT) < 4.6:
        st -= 0.5
    return st


def hold_text(T, box):
    """Keep the stones behind the clock and the date dark enough for the light pair: find how far each pixel there stands over its ramp's ceiling, spread that excess
    smoothly over the box (so the stones keep their own differences and no edge shows), take it off, and then hold any pixel still over its ceiling to it."""
    x0, x1, y1 = box
    top = {r: ceiling(r) for r in T.names}
    over = np.zeros((N, N))
    for y in range(0, y1 + 1):
        for x in range(x0, x1 + 1):
            over[y, x] = max(0.0, T.step[y, x] - top[T.names[T.name[y, x]]])
    k = np.exp(-0.5 * (np.arange(-6, 7) / 3.0) ** 2)
    soft = np.apply_along_axis(lambda v: np.convolve(v, k / k.sum(), 'same'), 0, over)
    soft = 1.6 * np.apply_along_axis(lambda v: np.convolve(v, k / k.sum(), 'same'), 1, soft)
    fade = np.clip((y1 + 3 - YY) / 4, 0, 1) * np.clip((XX - x0 + 4) / 4, 0, 1) * np.clip((x1 + 4 - XX) / 4, 0, 1)
    T.step = np.where(T.step >= 0, np.maximum(T.step - soft * fade, 0), T.step)
    for y in range(0, y1 + 1):
        for x in range(x0, x1 + 1):
            T.step[y, x] = min(T.step[y, x], top[T.names[T.name[y, x]]])


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(*P['cam'])
        S = survey(cam)
        T = pixels(S, lit(S, P))
        lantern(T, cam, art, np.array(P['lamp']))
        if 'quiet' in P:
            hold_text(T, P['quiet'])
        uncross(T)
        T.cam = cam
        _STILL[art] = T
    return _STILL[art]


def scene(art, p):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    cam = T0.cam
    for (x, y), (r, s) in figure(cam, act(p), art).items():
        T.dot(x, y, r, s)
    m = mouse_at(p)
    if m is not None:
        off, kind, right = m
        mx, my = cam.screen(np.array([P['mouse'][0], 0.0, P['mouse'][1]]))
        ex, _ = cam.screen(np.array([P['shelf_edge'], 0.0, P['mouse'][1]]))
        rows = MICE[art][kind]
        x0 = int(round(float(mx))) + off
        foot = int(round(float(my)))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row if right else row[::-1]):
                if ch in MOUSE_INK[art]:
                    xx, yy = x0 + i, foot - len(rows) + 1 + j
                    ramp, st = MOUSE_INK[art][ch]
                    T.dot(xx, yy, ramp, st if xx >= ex else 0.4 + 0.35 * st)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cellar')


def ground():
    """The stones behind the clock and the date on the face, row by row: the lightest pixel each row holds where any time or date can be drawn (x 18-44, rows 5-23,
    as panel_contrast reads it), for build()'s text check; rows below 23 repeat row 23, as nothing of the text reaches them."""
    im = film(False)[0]
    x0, x1 = 18, 44
    out = []
    for y in range(0, 24):
        row = im[y, x0:x1 + 1]
        c = row[np.argmax(row @ np.array([0.2126, 0.7152, 0.0722]))]
        out.append((y, hexc(c)))
    return out


if __name__ == '__main__':
    skies = {'cellar vault': ground()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
