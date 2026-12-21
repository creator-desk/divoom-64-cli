"""bosque-cottonwoods: Golden Cottonwoods, a sandy trail through a tunnel of huge gold cottonwoods along the Rio Grande in Albuquerque, a rider on a grey horse, a roadrunner crossing;
New Mexico, on a 64x64 LED panel.

The picture. A late-October afternoon in the bosque, the cottonwood woods along the Rio Grande in Albuquerque. We stand on a sandy trail and look along it: it runs away from us between two
uneven rows of huge old cottonwoods and bends a little to the right where it leaves the tunnel. Their thick grey trunks are deeply furrowed, flare at the foot, lean each its own way and fork low
into massive limbs that reach up and out over the trail, where their ragged gold crowns meet overhead: colour in drifts (gold, deeper orange gold, gold still touched with green), lit through
along the edges turned toward the low sun, darker underneath, with a few holes of turquoise sky. The sun stands low ahead on the left, over the river: the trunks are lit along their left edges,
their long shadows run across the trail toward us and to the right between bands of light, and faint shafts of sun slant down through the air under the crowns. On the left, between the trunks,
lies a glimpse of the river: water that takes the sky, a pale sandbar, the far bank's gold trees in haze.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A rider on a grey horse walks across the view from right to left on a riders' path that crosses the trail, in four
walking poses at an even pace, passing in front of the farther trunks and behind the nearest; for about a sixth of the loop it is out of sight, behind the nearest
trunk on the right and off the left side, and comes in again from the right, exactly once round a loop. In front of it a roadrunner dashes in
over the near trail from the right, stops dead on the shaded sand, standing tall with its crest raised and its tail cocked up, as roadrunners do, then dashes off to the left; the trail lies quiet until it comes again. Frame 0: the rider
in the middle of the view and the roadrunner in its pause. A few gold leaves drift down, slowly.

The face. The eye stands four rows lower and the view is wider, so the canopy fills the top behind the clock and the date, lit gold there and in the series' dark text pair; the rider, the
roadrunner and the leaves move below row 28 or in the side columns.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up and level. Sand three metres across; cottonwoods 0.7 to 1.55 m through, forking 2.6 to 4.8 m up into limbs 5.5 to 7.5 m
long. The horse is 1.6 m at the withers and 2.4 m long, the rider 1.7 m tall, the hat's crown 2.7 m up, walking 8 m away: art f = 56, horizon on row 34, 7 px a metre (the horse 17 px chest to
rump with its long head and neck 5 px farther, 11 rows to the withers, the rider's hat top 19 rows up); face f = 44, horizon on row 38, 5.5 px a metre (13 px and 4,
9 rows, 15). The roadrunner, 0.3 m tall and 0.55 m long, crosses 3.4 m away in
the art at 16.5 px a metre (9 px from breast to tail tip, 13 with the long beak; standing, 8 rows to the raised crest and tail) and 3.0 m away on the face at 14.7 px
a metre (8 px, 11 with the beak, 7 rows).

Helpers: `Camera` (with `height`), `mid` (the trail's bend), `sunlit` (bands of light on the ground cut by the trunks' long shadows), `far` (sky, the far bosque and the far bank), `river`,
`ground`, `trunk`, `limb_path`, `limbs`, `billows_of` and `crowns` (the canopy as ragged billows with a depth test), `holes`, `specks`, `shafts`, `horse_rows` and `horse` (the rider on the grey
horse, four walking poses), `runner` (the roadrunner, two running poses and a still one), `leaves`, `text_ground`.

Ramps (nm_*) and helpers are the opener's, from balloon_glow.py; this design adds `nm_bosque_bark` (the furrowed grey bark), `nm_bosque_amber` and `nm_bosque_green` (drifts of deeper orange
gold and of gold still touched with green among the crowns) and `nm_bosque_litter` (fallen leaves on the woods' floor)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bosque-cottonwoods'
FRAMES, SPEED = 48, 200
META = {"title": "Golden Cottonwoods", "category": "nature",
        "description": "A sandy trail runs through a tunnel of huge gold cottonwoods along the Rio Grande in Albuquerque in late October light, a rider on a grey horse walking across and a "
                       "roadrunner dashing over the trail. #newmexico #autumn #pixelart"}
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


# ---- this design's own ramps
pk.register_ramps({
    # furrowed grey cottonwood bark: deep furrows (0-1), grey shade (2-4), grey (5-6), warm grey in the sun (7-10)
    'nm_bosque_bark': pk.make_ramp(['#16141E', '#34303A', '#58525A', '#837C7C', '#B2A898', '#E6DABE']),
    # drifts of deeper orange gold among the crowns
    'nm_bosque_amber': pk.make_ramp(['#2A1A1E', '#62341E', '#A65C1C', '#DA8A26', '#F4BE58', '#FFE8B2']),
    # drifts of gold still touched with green
    'nm_bosque_green': pk.make_ramp(['#221E16', '#4A4A1C', '#807A22', '#BAAE2E', '#E2D466', '#F6F2C0']),
    # fallen leaves on the woods' floor: violet brown shade (0-2), brown gold (3-5), gold in the sun (6-8)
    'nm_bosque_litter': pk.make_ramp(['#221A26', '#46302A', '#76522E', '#A87C36', '#D4AA4E', '#F2DC9E']),
})
CROWN_RAMPS = ('nm_cottonwood', 'nm_bosque_amber', 'nm_bosque_green')


# ---- the camera: a pinhole at the eye, looking level along the trail; ground at height 0

class Camera:
    """f: px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the ground; the axis on column cx."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def height(self, z):
        """The height each row's middle looks at, at a distance z."""
        return self.eye + (self.h - (YY + 0.5)) * z / self.f

    def ground(self):
        """Each pixel's place on the ground (x, z) in metres; z is inf at and above the horizon."""
        dy = YY + 0.5 - self.h
        z = np.where(dy > 0, self.f * self.eye / np.maximum(dy, 1e-6), np.inf)
        x = (XX + 0.5 - self.cx) * np.where(np.isfinite(z), z, 0) / self.f
        return x, z


# ---- the world, in metres: x to the right of the trail's start, z along it, h up

def mid(z):
    """The trail's middle at a distance z: straight for 12 m, then bending gently to the right."""
    s = np.clip(np.asarray(z, float) - 12.0, 0, 60)
    return 0.0028 * s * s


HALF = 1.5            # half the sand's width
SUN = (-0.77, 0.64)   # toward the low sun on the ground (x, z): ahead and to the left, over the river
SHADOW = (0.77, -0.64)
REACH = 2.75          # a shadow's length for each metre of height (the sun about 20 degrees up)

# the cottonwoods: (x from the trail's middle, z, trunk through, lean a metre up, fork height, limbs as (turn from upright in degrees, length, through), seed)
TREES = [
    # the two great near trunks that frame the view, each forking low into massive limbs
    (-4.2, 4.6, 1.55, 0.10, 2.6, [(-20, 6.5, 0.85), (28, 7.5, 0.8), (62, 6.0, 0.55)], 1),
    (3.6, 6.2, 1.3, -0.05, 3.0, [(-48, 7.0, 0.6), (-12, 7.0, 0.7), (30, 5.5, 0.6)], 2),
    # along the river side of the trail (left)
    (-3.7, 10.0, 1.05, 0.16, 3.4, [(-30, 6.0, 0.5), (10, 7.0, 0.55), (44, 6.5, 0.45)], 3),
    (-3.2, 16.0, 0.95, -0.08, 3.8, [(-36, 6.0, 0.45), (22, 7.5, 0.5)], 4),
    (-4.4, 22.5, 0.9, 0.12, 4.2, [(-14, 7.0, 0.45), (40, 6.5, 0.4)], 5),
    (-3.4, 30.0, 0.8, 0.05, 4.0, [(-30, 6.0, 0.4), (24, 6.5, 0.4)], 6),
    (-3.8, 41.0, 0.8, -0.06, 4.5, [(-20, 6.5, 0.4), (30, 6.0, 0.35)], 7),
    (-3.3, 55.0, 0.75, 0.08, 4.5, [(-24, 6.0, 0.35), (20, 6.0, 0.35)], 8),
    # the deeper bosque side (right)
    (3.4, 12.5, 1.1, -0.12, 3.2, [(-40, 7.0, 0.5), (8, 6.5, 0.55), (46, 6.0, 0.45)], 9),
    (6.8, 15.5, 0.9, 0.06, 3.6, [(-26, 6.0, 0.45), (30, 6.0, 0.4)], 10),
    (3.9, 19.5, 0.85, -0.04, 3.9, [(-30, 7.0, 0.45), (26, 6.0, 0.4)], 11),
    (3.1, 27.0, 0.85, 0.10, 4.2, [(-18, 6.5, 0.4), (36, 6.0, 0.4)], 12),
    (5.6, 33.0, 0.7, -0.08, 4.4, [(-30, 6.0, 0.35), (16, 6.0, 0.35)], 13),
    (3.6, 38.0, 0.8, -0.05, 4.4, [(-24, 6.5, 0.4), (28, 6.0, 0.35)], 14),
    (3.8, 50.0, 0.75, 0.06, 4.6, [(-20, 6.0, 0.35), (24, 6.0, 0.35)], 15),
    (4.2, 64.0, 0.7, -0.05, 4.8, [(-22, 6.0, 0.35), (22, 6.0, 0.35)], 16),
]


def hsh(*k):
    """A fixed pseudo-random number in 0..1 from numbers."""
    v = np.sin(sum(float(a) * b for a, b in zip(k, (12.9898, 78.233, 37.719, 19.19))) + 0.5) * 43758.5453
    return float(v - np.floor(v))


def sunlit(gx, gz):
    """1 where the low sun reaches the ground through the crowns, 0 in their shade: bands of light that run toward us and to the right from gaps in the crowns, with ragged edges, cut by the
    long shadows of the trunks."""
    gx, gz = np.asarray(gx, float), np.asarray(gz, float)
    c = 0.64 * gx + 0.77 * gz                     # across the light
    a = 0.77 * gx - 0.64 * gz                     # along it
    rag = (0.9 * (vn(a * 0.7, c * 1.4, 1.0, 31) - 0.5) + 0.4 * (vn(a * 2.5, c * 3.0, 1.0, 32) - 0.5)) * np.clip(gz / 8.0, 0.6, 2.5)
    on = np.zeros(np.broadcast(gx, gz).shape, bool)
    for c0, c1, a0, a1 in LIGHT:
        on |= (c + rag >= c0) & (c - rag <= c1) & (a >= a0) & (a <= a1)
    for x, z, d, lean, hf, limbs, seed in TREES:
        xt = x + mid(z)
        dx, dz = gx - xt, gz - z
        along = dx * SHADOW[0] + dz * SHADOW[1]
        across = np.abs(dx * 0.64 + dz * 0.77)
        on &= ~((along > 0) & (along < REACH * (hf + 2.0)) & (across < 0.5 * d * (1.0 - 0.3 * np.clip(along / (REACH * hf), 0, 1))))
    return on


# bands of light across the ground: (from, to across the light; from, to along it)
LIGHT = [(0.2, 1.8, -4.0, 1.5), (5.2, 6.4, -6.0, 3.0), (9.6, 10.8, -8.0, 4.0), (14.6, 16.4, -9.0, 6.0), (21.0, 23.5, -12.0, 8.0), (29.0, 33.0, -16.0, 10.0),
         (40.0, 46.0, -20.0, 12.0), (52.0, 70.0, -30.0, 20.0)]


# ---- the far bosque, the river and its far bank, the sky

def far(T, cam, P):
    """The sky (turquoise, paler toward the low sun on the left), and along the horizon the far bosque: gold crowns in haze over a darker understorey, brighter where the trail comes out of
    the tunnel into the sun, lower on the left where the river's far bank lies across the water."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + 1.2 * np.exp(-((XX + 6) / 26.0) ** 2 - ((YY - cam.h + 8) / 14.0) ** 2)
    T.put(YY < N, 'nm_day', whole(np.clip(s, 0, 8.8), 4))
    T.depth[:] = 1e4
    H = cam.h
    vx = float(cam.col(mid(80.0), 80.0))
    # the far bank's cottonwoods on the left: a low ragged band of hazy gold over a thin dark foot
    bank = (XX < vx - 6) & (YY <= H) & (YY >= H - 3.0 - np.round(1.6 * vn(XX / 2.2, 0 * XX, 1.0, 41)) + 0.04 * (XX - vx))
    T.put(bank, 'nm_cottonwood', whole(5.6 + 1.0 * (vn(XX / 1.5, YY, 1.0, 42) - 0.5) - 0.7 * (YY >= H - 0.5), 2))
    # the far bosque ahead and on the right, its top a soft ragged line, gold in haze
    top = H - P['far_top'] - 2.0 * vn(XX / 3.0, 0 * XX, 1.0, 43) - 1.0 * vn(XX / 1.2, 0 * XX, 1.0, 44)
    wood = (XX >= vx - 6) & (YY >= top) & (YY <= H)
    glow = np.exp(-((XX - vx) / 6.0) ** 2 - ((YY - H) / 4.0) ** 2)
    k = np.clip((YY - top) / np.maximum(H - top, 1), 0, 1)
    tone = 6.0 - 1.6 * k + 0.8 * (vn(XX / 1.6, YY / 1.4, 1.0, 45) - 0.5) + 1.2 * glow
    T.put(wood, 'nm_cottonwood', whole(np.clip(tone - 0.8, 2.4, 7.0), 2))
    # far trunks: a few thin grey strokes, melting up into the crowns
    for i in range(P['far_trunks']):
        x = int(round(vx - 4 + 26 * hsh(i, 7.1) if i % 2 else vx - 2 - 14 * hsh(i, 3.3)))
        if abs(x - vx) < 2.5:
            continue
        h0 = H - 2 - int(3 * hsh(i, 5.5))
        on = (XX == x) & (YY >= h0) & (YY <= H)
        T.put(on & wood, 'nm_bosque_bark', 3.5)


def river(T, cam, P, gx, gz):
    """The Rio Grande beyond the bank on the left: water that takes the sky, pale sandbars lying along the flow, a darker wet edge, short level glints of the sun."""
    bank = -5.4 - 0.04 * gz + 0.8 * (vn(gz / 4.0, 0 * gz, 1.0, 51) - 0.5)
    water = np.isfinite(gz) & (gx < bank)
    far_k = np.clip(np.log(np.maximum(gz, 1) / 12.0) / np.log(10.0), 0, 1)
    tone = 5.4 + 1.6 * far_k + 0.5 * (vn(gx / 6.0, gz / 3.0, 1.0, 52) - 0.5)
    T.put(water, 'nm_river', whole(tone, 4))
    bar = water & (vn(gx / 7.0, gz / 16.0, 1.0, 53) > 0.56) & (gx < bank - 2.0) & (gx > bank - 60)
    T.put(bar, 'nm_tan', whole(6.4 + 0.5 * far_k, 2))
    wet = water & ~bar & (np.roll(bar, -1, 0) | np.roll(bar, 1, 1))
    T.put(wet, 'nm_tan', 4.4)
    edge = np.isfinite(gz) & (gx >= bank) & (gx < bank + 0.6 + 0.02 * gz)
    T.put(edge, 'nm_tan', whole(5.0 + 0.8 * far_k, 2))
    for x, y, n in P['glints']:
        on = (YY == y) & (XX >= x) & (XX < x + n) & water & ~bar
        T.put(on, 'nm_river', 9.0)
    return water | edge


def ground(T, cam, P):
    """Every pixel below the horizon: the sandy trail (pale tan in the sun, violet brown in the shade), the woods' floor of fallen leaves either side, a faint path across where riders go, the
    river beyond the bank on the left."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e4)
    lit = sunlit(gx, zz)
    m = mid(zz)
    edge = HALF + 0.25 * (vn(zz * 1.3, 0 * zz, 1.0, 61) - 0.5) + 0.15 * np.sign(gx - m)
    trail = on & (np.abs(gx - m) < edge)
    far_k = np.clip((zz - 4) / 40.0, 0, 1)
    # the woods' floor: leaf litter in drifts
    drift = vn(gx / 1.6, zz / 2.4, 1.0, 62)
    floor = np.where(lit, 5.8 + 0.6 * drift, 2.4 + 0.8 * drift) + 0.6 * far_k
    T.put(on, 'nm_bosque_litter', whole(floor, 2))
    # the trail: sand, a few leaves drifted onto it near its edges
    sand = np.where(lit, 6.2, 3.3 + 0.6 * far_k) + 0.4 * (vn(gx * 2, zz * 1.5, 1.0, 63) - 0.5)
    T.put(trail, 'nm_tan', whole(sand, 2))
    leafy = trail & (np.abs(gx - m) > edge - 0.45 - 0.3 * vn(zz * 2, gx, 1.0, 64))
    T.put(leafy, 'nm_bosque_litter', whole(np.where(lit, 6.2, 3.0) + 0.5 * far_k, 2))
    # the riders' path across, at the horse's distance: the leaves thinner, sand showing
    path = on & ~trail & (np.abs(zz - P['horse_z'] - 0.2 * (vn(gx, 0 * gx, 1.0, 65) - 0.5)) < 0.55)
    T.put(path, 'nm_tan', whole(np.where(lit, 5.8, 3.0), 2))
    wet = river(T, cam, P, gx, zz)
    T.depth = np.where(on, zz, T.depth)
    T.lit = lit & on & ~wet
    T.gx, T.gz = gx, zz


# ---- the cottonwoods: trunks, limbs and crowns

def furrows(k, h, width, seed):
    """Deep furrows down a trunk's face, braided: 1 in a furrow, 0 on a ridge; k across the face 0..1, h up it in metres, width on the panel in px."""
    n = max(1.0, width / 3.4)
    w = k * n + 0.7 * vn(k * 3.0 + seed, h * 1.6, 1.0, seed) + 0.25 * np.sin(h * 2.1 + seed)
    return (np.abs((w % 1.0) - 0.5) < 0.17).astype(float)


def trunk(T, cam, tree, i):
    """A trunk, flaring at its foot, leaning, its outline wavering like old bark, lit along its left edge by the low sun, with deep furrows; up to the fork."""
    x, z, d, lean, hf, limbs, seed = tree
    per = cam.f / z
    h = cam.height(z)
    hc = np.clip(h, 0, None)
    xb = x + mid(z)
    c = xb + lean * hc + 0.07 * d * (vn(hc * 1.3, 0 * hc, 1.0, seed) - 0.5) * 2
    r = 0.5 * d * (1 + 0.5 * np.exp(-hc / 0.45)) * (1 - 0.12 * np.clip(hc / hf, 0, 1))
    c0, c1 = cam.col(c - r, z), cam.col(c + r, z)
    on = (XX + 0.5 > c0) & (XX + 0.5 < c1 + 0.01) & (h >= -0.05 * z / cam.f * 4) & (h <= hf + 0.4 * d) & (z < T.depth)
    k = np.clip((XX + 0.5 - c0) / np.maximum(c1 - c0, 1e-3), 0, 1)
    wpx = 2 * r[:, :1] * per if np.ndim(r) else 2 * r * per
    fur = furrows(k, hc, float(np.max(wpx)), seed) if d * per >= 5 else 0.0
    tone = np.where(k < 0.18, 6.2, np.where(k < 0.5, 4.4, np.where(k < 0.82, 3.4, 2.4))) - 2.0 * fur * (k > 0.12)
    tone = tone + 0.6 * (fur == 0) * (np.roll(fur, 1, 1) > 0) * (k < 0.55) if d * per >= 5 else tone
    if d * per < 3:
        tone = np.where(k < 0.4, 5.0, 3.6)
    T.put(on, 'nm_bosque_bark', whole(np.clip(tone, 0.8, 7.5), 2))
    T.depth = np.where(on, z, T.depth)
    return xb + lean * hf


def limb_path(x0, h0, turn, length, n=40):
    """A limb's points in metres (x, h) from the fork: out at its turn from upright, bending upward as it goes; the widest ones sag a little first."""
    pts = []
    a = np.radians(turn)
    x, h = x0, h0
    ds = length / n
    for j in range(n + 1):
        pts.append((x, h, j / n))
        a_now = a * (1 - 0.45 * j / n)
        x += ds * np.sin(a_now)
        h += ds * np.cos(a_now)
    return pts


def limbs(T, cam, tree, top, i):
    """Each massive limb from the fork: a tapering stroke of discs, lit on its upper left, its furrows running along it on the near ones; returns where each ends."""
    x, z, d, lean, hf, ls, seed = tree
    per = cam.f / z
    tips = []
    for j, (turn, length, through) in enumerate(ls):
        pts = limb_path(top + np.sign(turn) * 0.22 * d * (abs(turn) > 12), hf - 0.3, turn + 8 * (hsh(seed, j) - 0.5), length)
        for px, ph, s in pts:
            r = 0.5 * through * (1 - 0.55 * s) * per
            if r < 0.45:
                r = 0.45
            cx, cy = cam.col(px, z), cam.row(ph, z)
            u, v = XX + 0.5 - cx, YY + 0.5 - cy
            dd = np.hypot(u, v)
            on = (dd < r + 0.1) & (z - 0.01 < T.depth + 0.02)
            lit = (-0.8 * u - 0.6 * v) / max(r, 0.5)
            tone = np.where(lit > 0.45, 6.0, np.where(lit > -0.3, 4.2, 2.8))
            T.put(on, 'nm_bosque_bark', whole(tone, 2))
            T.depth = np.where(on, z - 0.005, T.depth)
        tips.append((pts[-1][0], pts[-1][1], pts[int(0.6 * len(pts))][:2], np.radians(turn), pts))
    return tips


def billows_of(tree, tips, i):
    """A tree's crown as billows (x, h, z, radius m, ramp, seed): ragged clusters round each limb's end and along its upper part, the clusters spreading in over the trail, so the two rows
    meet overhead; colour chosen by broad drifts across the woods, so neighbouring clumps share it."""
    x, z, d, lean, hf, ls, seed = tree
    out = []
    for j, (tx, th, (mx, mh), ang, pts) in enumerate(tips):
        if z >= 15:
            # a farther crown: foliage closes over the upper half of each limb, so it reads as a crown, not a bare fork
            for q in range(10):
                a, b, c, e = (hsh(seed, j, q, w) for w in (21, 22, 23, 24))
                px, ph, _ = pts[int((0.45 + 0.55 * a) * (len(pts) - 1))]
                out.append((px + (b - 0.5) * 3.2, ph + (c - 0.3) * 2.4, z - 0.3 + 1.2 * e, 1.3 + 1.2 * e))
        n = 11 if z < 35 else 6
        ex, eh = tx + 1.6 * np.sin(ang * 0.6), th + 1.4
        for q in range(n):
            a, b, c, e = (hsh(seed, j, q, w) for w in (1, 2, 3, 4))
            inward = -np.sign(x) * 1.6 * a
            bx = ex + (a - 0.5) * 5.0 + inward
            bh = eh + (b - 0.4) * 3.4
            bz = z + 0.5 + 1.6 * c
            R = 1.2 + 1.4 * e
            out.append((bx, bh, bz, R))
        for q in range(3):
            a, b, c = (hsh(seed, j, q, w) for w in (11, 12, 13))
            out.append((mx + (a - 0.5) * 3.0, mh + 1.0 + 1.5 * b, z + 0.4 + c, 1.1 + 0.9 * c))
        a = hsh(seed, j, 9)
        out.append((tx + 0.3 * (a - 0.5), th + 0.5, z - 0.3, 1.0 + 0.4 * a))
    res = []
    for bx, bh, bz, R in out:
        n = vn(bx / 6.5 + 2.0, bh / 4.0 + bz / 7.0, 1.0, 70)
        ramp = 'nm_bosque_amber' if n < 0.27 else 'nm_bosque_green' if n > 0.76 else 'nm_cottonwood'
        res.append((bx, bh, bz, R, ramp, hsh(bx, bh, bz)))
    return res


CROWN_BODY = {'nm_cottonwood': 5.0, 'nm_bosque_amber': 4.8, 'nm_bosque_green': 4.8}


def crowns(T, cam, B):
    """All billows far to near with a depth test. A billow is a ragged dome; the low sun behind the crowns shines through the edges turned toward it, so each glows gold to lemon along its
    upper left and darkens to olive ochre underneath; clumps low in the canopy are darker than those high in it."""
    B = sorted(B, key=lambda b: (-b[2], -b[1], b[0]))
    for rank, (bx, bh, bz, R, ramp, sd) in enumerate(B):
        if bz < 1.0:
            continue
        per = cam.f / bz
        sx, sy, r = float(cam.col(bx, bz)), float(cam.row(bh, bz)), R * per
        if sx + r < -1 or sx - r > N + 1 or sy + r < -1 or sy - r > N + 1:
            continue
        u, v = (XX + 0.5 - sx) / (r * 1.15), (YY + 0.5 - sy) / r
        turn = np.arctan2(v, u)
        dd = np.hypot(u, v) - 0.13 * np.sin(5 * turn + 7 * sd) - 0.08 * np.sin(8 * turn + 3 * sd) - 0.18 * (vn(XX / 1.3, YY / 1.3, 1.0, 71 + rank % 5) - 0.5)
        deep = bz - 0.4 - 1e-4 * rank
        here = (dd < 1) & (deep < T.depth)
        s = -0.72 * np.clip(u, -1, 1) - 0.62 * np.clip(v, -1, 1)
        body = CROWN_BODY[ramp] + 0.8 * np.clip((bh - 9.0) / 5.0, -1, 1) + 0.8 * (sd - 0.5)
        tone = body + np.where(s > 0.25, 1.4 + 1.2 * (s > 0.7) * (dd > 0.5), np.where(s > -0.4, 0.0, -1.4))
        tone = np.where((dd > 0.75) & (v > 0.35), tone - 0.6, tone)
        T.put(here, ramp, whole(np.clip(tone, 1.4, 8.0), 2))
        T.depth = np.where(here, deep, T.depth)


def specks(T, below, most=7):
    """Fill every patch of sky above row `below` smaller than `most` pixels (four-connected) with the crown tone beside it: lone sky pixels among leaves read as stars or letters."""
    sky = T.isa('nm_day') & (YY < below)
    seen = np.zeros((N, N), bool)
    for y0 in range(N):
        for x0 in range(N):
            if not sky[y0, x0] or seen[y0, x0]:
                continue
            todo, part = [(y0, x0)], []
            seen[y0, x0] = True
            while todo:
                y, x = todo.pop()
                part.append((y, x))
                for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                    if 0 <= yy < N and 0 <= xx < N and sky[yy, xx] and not seen[yy, xx]:
                        seen[yy, xx] = True
                        todo.append((yy, xx))
            if len(part) < most:
                for y, x in part:
                    T.step[y, x], T.name[y, x] = 6.2, T.index('nm_cottonwood')


def holes(T, P):
    """A few large ragged holes of turquoise sky in the canopy overhead (column, row, half width, half height), their edges broken by smooth noise, each ringed by leaves lit where the
    sun comes through."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    for i, (x, y, a, b) in enumerate(P['holes']):
        d = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / b) + 0.8 * (vn(XX / 1.3, YY / 1.1, 1.0, 90 + i) - 0.5) + 0.3 * np.sin(3 * np.arctan2(YY - y, XX - x) + i)
        crown = T.isa(*CROWN_RAMPS)
        T.put((d < 1) & crown, 'nm_day', whole(s + 0.6, 4))
        ring = (d >= 1) & (d < 1.4) & crown & (XX < x + 0.3 * a)
        T.step = np.where(ring, np.maximum(T.step, 5.8), T.step)


def shafts(T, P):
    """Shafts of the low sun slanting down to the right through the air under the crowns: a soft lift along each material's own ramp over what lies in shade (trunks, limbs, the floor, the
    crowns' undersides), never over the sky; a crisp edge, fading as it goes."""
    sx, sy = P['sun']
    ang = np.arctan2(YY + 0.5 - sy, XX + 0.5 - sx)
    dist = np.hypot(XX + 0.5 - sx, YY + 0.5 - sy)
    for a0, a1, lift in P['shafts']:
        a0, a1 = np.radians(a0), np.radians(a1)
        w = np.clip(np.minimum(ang - a0, a1 - ang) / 0.03, 0, 1)
        fade = np.clip(1.2 - (dist - 40) / 70.0, 0.3, 1)
        add = lift * w * fade
        ok = (T.step >= 0) & ~T.isa('nm_day', 'nm_river', *CROWN_RAMPS) & (T.step < 5.5)
        T.step = np.where(ok & (add > 0.05), np.clip(T.step + add, 0, 7.0), T.step)
        leaf = T.isa(*CROWN_RAMPS) & (T.step < 6.0)
        T.step = np.where(leaf & (add > 0.05), np.clip(T.step + 0.5 * add, 0, 6.5), T.step)


# ---- the rider on the grey horse, walking across from right to left on the riders' path

# drawn facing left; the horse 2.4 m long and 1.6 m at the withers, the rider 1.7 m tall, seated. Letters: g horse grey, G its sunlit top, d its shaded underside and far legs, m mane, tail
# and lower legs (a darker grey), q the head (a step darker than the body), e the two ears, n the dark muzzle; the rider: h hat, b its brim, s skin, S lit skin, a hair, j jacket, J its lit front, f hand, p jeans, P jeans lit, k boots and hooves.
HORSE_ART = {
    'boot': 6,
    'horse': ['..e.e.................',
              '..qqqmm...............',
              '.qqqqgmmm.............',
              'qqqddggggmmm.GGGGGG...',
              'qqqd..gggggmmGgggggGG.',
              'nnd...ggggggggggggggGm',
              'nd....gggggggggggggggm',
              '.......ggggggggggggggm',
              '........dggggggggggddm'],
    'rider': ['............hhh.......',
              '...........bbbbb......',
              '...........Ssa........',
              '............sa........',
              '............Jjj.......',
              '...........Jjjj.......',
              '..........f.jjj.......',
              '............Ppj.......',
              '............Ppp.......',
              '............p.........',
              '............p.........',
              '...........kk.........'],
    'legs': [['........gd.......dg..m',
              '.......g..d.....d..g..',
              '.......g..d....d...g..',
              '......m....m...m....m.',
              '......m....m...m....m.',
              '......k....k..k.....k.'],
             ['........gd.......dg..m',
              '........gd.......dg...',
              '........gd.......dg...',
              '........mm.......mm...',
              '........mm......m.m...',
              '........kk......k..k..'],
             ['........dg.......gd..m',
              '.......d..g.....g..d..',
              '.......d..g....g...d..',
              '......m....m...m....m.',
              '......m....m...m....m.',
              '......k....k..k.....k.'],
             ['........dg.......gd..m',
              '........dg.......gd...',
              '........d.g......gd...',
              '........m..m.....mm...',
              '........m...m...m.m...',
              '........k.......k..k..']],
}
HORSE_FACE = {
    'boot': 4,
    'horse': ['.e.e.............',
              '.qqmm............',
              'qqqqgmm..........',
              'qqd.ggmm..GGGG...',
              'nd..gggggmgggggG.',
              'n....gggggggggggm',
              '.....ggggggggggdm',
              '......dgdddddgd.m'],
    'rider': ['.........hh......',
              '........bbbb.....',
              '........Sa.......',
              '........Jjj......',
              '.......fJjj......',
              '.........Pp......',
              '.........p.......',
              '........kk.......'],
    'legs': [['......g.d...d.g..',
              '.....g...d.d...g.',
              '.....m...m.m...m.',
              '.....k...k.k...k.'],
             ['......gd....dg...',
              '......gd....dg...',
              '......mm....mm...',
              '......kk....k.k..'],
             ['......d.g...g.d..',
              '.....d...g.g...d.',
              '.....m...m.m...m.',
              '.....k...k.k...k.'],
             ['......dg....gd...',
              '......d.g...gd...',
              '......m..m..mm...',
              '......k...k.k.k..']],
}


def horse_rows(sp, leg):
    """The horse with its legs in one of four walking poses, and the rider laid over it: the rider's last row (the boot) on the horse's barrel."""
    body = sp['horse'] + sp['legs'][leg]
    W, R = len(body[0]), sp['rider']
    top = len(R) - 1 - sp['boot']
    rows = ['.' * W] * max(0, top) + list(body)
    rows = [list(r) for r in rows]
    for j, r in enumerate(R):
        for i, ch in enumerate(r):
            if ch != '.':
                rows[j][i] = ch
    return [''.join(r) for r in rows]


def rider_ink(lit):
    """The legend for the rider and the horse; lit 0..1 lifts the sun-facing edges where the horse walks through a band of light."""
    return dict(g=('nm_horse_grey', 6.2 + 0.6 * lit), G=('nm_horse_grey', 7.6 + 0.8 * lit), d=('nm_horse_grey', 4.2), m=('nm_horse_grey', 2.4), n=('nm_horse_grey', 2.2),
                q=('nm_horse_grey', 6.4 + 0.6 * lit), e=('nm_horse_grey', 3.0), h=('nm_hair', 3.4), b=('nm_hair', 2.6), s=('nm_skin', 4.2), S=('nm_skin', 5.4 + 0.6 * lit), a=('nm_hair', 0.8),
                j=('nm_cloth_red', 2.4), J=('nm_cloth_red', 3.4 + 0.6 * lit), f=('nm_skin', 4.6), p=('nm_denim', 1.6), P=('nm_denim', 2.6), k=('nm_steel', 0.8))


WALK = 27            # poses of a loop the horse walks where it can be seen; it goes round behind the trunks and off the panel's sides in the other five


def seen(T, cam, P, x0):
    """The share of the horse in view with its left column at x0 (in front of what stands farther, on the panel)."""
    rows = horse_rows(P['horse'][1], 0)
    foot = int(round(cam.row(0.0, P['horse_z']) - 0.5))
    n = k = 0
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                n += 1
                x, y = x0 + i, foot - len(rows) + 1 + j
                k += 0 <= x < N and 0 <= y < N and P['horse_z'] < T.depth[y, x]
    return k / n


def horse_at(T, cam, P, p):
    """The horse's left column and leg pose at pose p. It walks right to left at an even pace over the stretch where a fifth of it or more shows, for WALK poses, and the rest of the loop goes
    round, unseen, behind the nearest trunk and off one side to come in at the other, exactly once a loop."""
    if not hasattr(T, 'track'):
        W = len(P['horse'][1]['horse'][0])
        xs = [x for x in range(-W - 2, N + 3) if seen(T, cam, P, x) >= 0.2]
        a, b = xs[0], xs[-1]
        hidden = (a + W + 2) + (N + 2 - b)
        T.track = (a, b, hidden, W)
    a, b, hidden, W = T.track
    v = (b - a) / WALK
    q = (p + (b - P['horse_x0']) / v) % BEATS
    if q < WALK:
        x = b - v * q
    else:
        x = a - hidden * (q - WALK) / (BEATS - WALK)
        if x < -W - 2:
            x += N + W + 4
    return int(np.floor(x + 0.5)), p % 4


def horse(T, cam, P, p):
    x0, leg = horse_at(T, cam, P, p)
    sprites = P['horse'][1]
    rows = horse_rows(sprites, leg)
    foot = int(round(cam.row(0.0, P['horse_z']) - 0.5))
    lit = 1.0 if T.lit[min(foot, N - 1), int(np.clip(x0 + 8, 0, N - 1))] else 0.0
    ink = rider_ink(lit)
    z = P['horse_z']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= x < N and 0 <= y < N and z < T.depth[y, x]:
                T.dot(x, y, *ink[ch])


# ---- the roadrunner: dashes in from the right across the near trail, stops dead, standing tall with its tail cocked, then dashes off to the left

# drawn facing left, the body tilted up at the front. t the long dark tail, held up, T its tip, b body (brown), B a dark streak, c the shaggy crest, e the eye, k the long straight beak, w the pale
# breast and belly, l the long legs
RUNNER_ART = {
    'run': [['..cc.........',
             '.cbbc........',
             'kkbebb......T',
             '...wbbbB..tt.',
             '...wwbBbbtt..',
             '....wwbbb....',
             '.....l...l...',
             '....l.....l..'],
            ['..cc.........',
             '.cbbc........',
             'kkbebb......T',
             '...wbbbB..tt.',
             '...wwbBbbtt..',
             '....wwbbb....',
             '......ll.....',
             '......l.l....']],
    'stop': [['...cc.......T',
              '..cbbc.....tt',
              'kkkbeb....tt.',
              '...wbbbB.tt..',
              '...wwbBbbt...',
              '....wwbbb....',
              '......l.l....',
              '.....l..l....']],
}
RUNNER_FACE = {
    'run': [['.cc........',
             'cbbc.......',
             'kkbeb.....T',
             '..wbbBbbtt.',
             '...wwbBbt..',
             '....l..l...',
             '...l....l..'],
            ['.cc........',
             'cbbc.......',
             'kkbeb.....T',
             '..wbbBbbtt.',
             '...wwbBbt..',
             '.....ll....',
             '.....l.l...']],
    'stop': [['..cc......T',
              '.cbbc....tt',
              'kkbeb...tt.',
              '..wbBbbtt..',
              '...wwbbb...',
              '.....l.l...',
              '....l..l...']],
}
RUNNER_INK = dict(t=('nm_roadrunner', 1.4), T=('nm_roadrunner', 2.6), b=('nm_roadrunner', 7.6), B=('nm_roadrunner', 3.0), c=('nm_roadrunner', 1.6),
                  e=('nm_roadrunner', 0.8), k=('nm_roadrunner', 7.6), w=('nm_roadrunner', 9.0), l=('nm_steel', 3.6))


def runner_at(p, P):
    """(left column, pose name, pose index) of the roadrunner at pose p, or None while it is away: in from the right over six poses, still for seven, off to the left over six."""
    x_in, x_stop, x_out = P['runner_path']
    q = (p - P['runner_start']) % BEATS
    if q < 6:
        return int(round(x_in + (x_stop - x_in) * (q + 1) / 6.0)), 'run', q % 2
    if q < 13:
        return x_stop, 'stop', 0
    if q < 19:
        return int(round(x_stop + (x_out - x_stop) * (q - 12) / 6.0)), 'run', q % 2
    return None


def runner(T, cam, P, p):
    at = runner_at(p, P)
    if at is None:
        return
    x0, kind, k = at
    rows = P['runner'][kind][k]
    foot = int(round(cam.row(0.0, P['runner_z']) - 0.5))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RUNNER_INK:
                T.dot(x0 + i, foot - len(rows) + 1 + j, *RUNNER_INK[ch])


# ---- a few gold leaves drifting down, slowly, in lanes

LEAF = [('nm_cottonwood', 7.0), ('nm_bosque_amber', 6.0), ('nm_cottonwood', 5.6)]


def leaves(T, P, p):
    for x0, y0, kind, ph, lane in P['leaves']:
        s = (ph + p // 2) % 16
        if s >= lane:
            continue
        x = x0 + (1 if (s // 3) % 2 else 0) + s // 5
        y = y0 + s
        T.dot(x, y, *LEAF[kind])
        if (s // 2) % 2 == 0:
            T.dot(x + 1, y, LEAF[kind][0], LEAF[kind][1] - 1.0)


# ---- behind the clock on the face

DARK_FROM = {'nm_day': 4.4, 'nm_cottonwood': 4.0, 'nm_bosque_amber': 5.6, 'nm_bosque_green': 5.0}
TEXT_BOX = (17, 4, 45, 24)


def text_ground(T):
    """Behind the clock and the date on the face: each crown pixel there held within half a step of the mean round it (7 x 7) and above its ramp's safe step for the dark text pair, so the
    crowns keep their broad light and shade but no darker leaf pixel sits beside a digit's stroke; anything else there (bark) becomes a lit crown; the change fades out over five pixels."""
    x0, y0, x1, y1 = TEXT_BOX
    gap = np.maximum(np.maximum(x0 - XX, XX - x1), np.maximum(y0 - YY, YY - y1))
    w = np.clip(1 - gap / 5.0, 0, 1)
    box = gap <= 0
    other = box & ~T.isa(*DARK_FROM)
    T.put(other, 'nm_cottonwood', 5.6)
    for name, low in DARK_FROM.items():
        if name not in T.names or name == 'nm_day':
            continue
        leaf = T.isa(name) & (w > 0)
        pad = np.pad(np.where(T.isa(name), T.step, 5.6), 3, mode='edge')
        mean = sum(pad[dy:dy + N, dx:dx + N] for dy in range(7) for dx in range(7)) / 49.0
        calm = np.maximum(np.clip(T.step, mean - 0.5, mean + 0.5), low + 0.6)
        T.step = np.where(leaf, whole(T.step * (1 - w) + calm * w, 2), T.step)
    for name, low in DARK_FROM.items():
        if name in T.names:
            here = box & (T.name == T.index(name))
            T.step = np.where(here, np.maximum(T.step, low + 0.4), T.step)


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(56.0, 34),
        sky=[(0, 5.0), (12, 6.0), (26, 7.0), (34, 7.6)],
        far_top=5.0, far_trunks=8,
        glints=[(2, 36, 3), (7, 37, 2), (0, 38, 2), (12, 35, 2)],
        sun=(-40.0, -6.0), holes=[(36, 2, 5.0, 2.4), (21, 12, 2.6, 1.8)],
        shafts=[(14.0, 18.0, 1.6), (24.0, 26.5, 1.2), (31.5, 35.0, 1.4)],
        horse=(56.0 / 8.0, HORSE_ART), horse_z=8.0, horse_x0=21.0,
        runner=RUNNER_ART, runner_z=3.4, runner_path=(66, 18, -18), runner_start=-6,
        leaves=[(14, 14, 0, 0, 14), (44, 8, 1, 6, 15), (28, 20, 2, 11, 12)]),
    False: dict(
        cam=(44.0, 38),
        sky=[(0, 5.0), (12, 5.8), (28, 7.0), (38, 7.6)],
        far_top=4.0, far_trunks=8,
        glints=[(3, 40, 3), (9, 41, 2), (1, 42, 2), (14, 39, 2)],
        sun=(-40.0, -2.0), holes=[(30, 1, 6.0, 2.6), (52, 4, 3.0, 2.4), (13, 10, 2.4, 2.0)],
        shafts=[(16.0, 20.0, 1.0), (26.0, 28.5, 0.8), (33.0, 36.0, 0.9)],
        horse=(44.0 / 8.0, HORSE_FACE), horse_z=8.0, horse_x0=23.0,
        runner=RUNNER_FACE, runner_z=3.0, runner_path=(66, 25, -16), runner_start=-6,
        leaves=[(3, 20, 0, 0, 14), (57, 16, 1, 6, 15), (30, 30, 2, 11, 12)]),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(*P['cam'])
        T = Tones()
        T.depth = np.full((N, N), np.inf)
        far(T, cam, P)
        ground(T, cam, P)
        B = []
        for i, tree in sorted(enumerate(TREES), key=lambda q: -q[1][1]):
            top = trunk(T, cam, tree, i)
            B += billows_of(tree, limbs(T, cam, tree, top, i), i)
        crowns(T, cam, B)
        holes(T, P)
        specks(T, cam.h - 4)
        shafts(T, P)
        uncross(T)
        if not art:
            text_ground(T)
        T.cam = cam
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    horse_at(T0, T0.cam, P, 0)
    T = T0.copy()
    T.depth, T.lit = T0.depth, T0.lit
    horse(T, T0.cam, P, p)
    runner(T, T0.cam, P, p)
    leaves(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bosque')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_cottonwood', i / 10))) for t in TEXT for i in range(40, 101)) >= 4.55
    skies = {'gold canopy': [(0, pk.shade('nm_cottonwood', 4.4)), (63, pk.shade('nm_cottonwood', 4.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
