"""organ-mountains-yucca: Organ Mountains, needle peaks of grey granite glowing orange above yucca and creosote near Las Cruces at golden hour, a quail family crossing in a line; New Mexico,
on a 64x64 LED panel.

The picture. Golden hour in October on the bajada east of Las Cruces, looking east at the Organ Mountains with the low sun behind us and a little to the right. The range runs off both sides:
a long ragged crest of grey granite needles and spires of unlike heights and spacing, the tallest standing left of the middle, a lower broken run to the right and the north end falling away
on the left, nearer buttresses overlapping the farther line. The sun lights their west and south faces orange and gold and leaves the faces turned from it grey, with violet shade in the clefts
where a nearer spire's shadow falls on the rock behind it; long joints run down the lit faces. Below the needles the range's body falls in spurs and gullies to its foot. The sky is clear,
deep high-desert blue overhead, paling and warming toward the crest. The bajada, a long gentle slope of tan gravel, runs down toward us, dotted with dark olive creosote bushes spaced evenly in
a loose way, as creosote is, smaller with distance, with a little dry gold grass; two soaptree yuccas stand on it, round grey-green heads on pale trunks under tall stalks hung with cream
seed pods and the last flowers. Every bush, yucca and bird throws a long shadow away from the sun, up the slope and to the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A family of Gambel's quail, the cock (plume, chestnut cap, black throat) in front, four chicks and the hen
behind, runs out in a loose single file from under a near creosote on the left across the open gravel; the cock stops and looks about, the chicks bunch up behind him and the straggler
catches up, then the file runs on into the creosote on the right, and the gravel lies quiet until they come again. The light draws back a little from its warmest and warms again, slowly,
over the loop. Frame 0: the family bunched behind the stopped cock in the middle, the light at its warmest.

The face. The sky holds the clock; the range stands below row 26 and its light is held still in the clock's space (x 10-54 above row 28, fading over 4 px); the quail run along the foot.

Scale (a Gambel's quail is 0.25 m). One pinhole camera per version, the eye low, as when kneeling at a bush: art f = 124 px a metre at 1 m, the eye 1.3 m up, the bajada's far edge on row 29;
face f = 84, the eye 0.875 m, its far edge on row 40. The quail run 5.2 m away in the art (row 60) and 3.5 m on the face (row 61), both at about 24 px a metre: the adults 7-8 px from bill to
tail and 6-7 rows to the plume, the chicks 3 px. The near creosotes they hide behind are 0.5 m tall (12 rows); the field's creosotes 0.6-1.2 m, younger and lower near us; the yuccas
about 4.6 m to the top of the stalk (27 rows) and 2.4 m (14 rows), on the art at 21 m and 27 m.

Ramps: the series' nm_* from Balloon Glow, and nm_organ_sky (the clear evening sky looking east), nm_organ_rock (the needles' grey granite in the low sun), nm_organ_slope (the range's lower
slopes), nm_organ_creosote, nm_organ_leaf (the yucca's head), nm_quail and nm_quail_warm (the quail).
Helpers: the opener's `Tones`, `vn`, `ease`, `whole`, `colours`, `beat`, `curve`, `uncross` and `Camera` (with `at_row`); here `sky`, `massif` (the range's body with spurs), `needles` (spires
traced from their tips and spreads, lit and shaded from the sun, casting their shade into the clefts), `bajada`, `shade_ground`, `lying` (a bush's long shadow), `cast_of` (a sprite's long
shadow), `creosote`, `creosote_field`, the `YUCCA` and `QUAIL` sprites, `file_of` (the file of quail stretching and bunching) and `family`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'organ-mountains-yucca'
FRAMES, SPEED = 48, 200
META = {"title": "Organ Mountains", "category": "nature",
        "description": "The granite needles of the Organ Mountains glow orange above a bajada of yucca and creosote near Las Cruces at golden hour, a family of Gambel's quail running across in a line. "
                       "#newmexico #organmountains #pixelart"}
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
pk.register_ramps({
    # ---- Organ Mountains
    # the clear evening sky looking east, away from the low sun: deep high-desert blue (0-3), soft blue (4-6), lilac (7), warm rose and peach along the horizon (8-10)
    'nm_organ_sky': pk.make_ramp(['#142C7C', '#2250A6', '#4A7CC0', '#8C9CC8', '#E0AEB4', '#FFD2A6']),
    # the needles' grey granite at golden hour: violet shade in the clefts (0-2), grey granite turned from the sun (3-5), orange (6-8), gold and peach where the low sun strikes square (9-10)
    'nm_organ_rock': pk.make_ramp(['#201C34', '#423E56', '#6E6670', '#B0785E', '#EC9C5E', '#FFD49A']),
    # the range's lower slopes, foothills and talus, duller and hazier than the needles: violet (0-2), mauve brown (3-5), warm tan in the light (6-10)
    'nm_organ_slope': pk.make_ramp(['#262040', '#463852', '#6C5258', '#946E5E', '#B89070', '#DCBA96']),
    # creosote bushes: dark olive in their own shade (0-2), olive (3-5), yellow olive where the low sun lights them (6-8)
    'nm_organ_creosote': pk.make_ramp(['#121812', '#222C1E', '#364226', '#52602E', '#7A8840', '#AEB874']),
    # the soaptree yucca's head of leaves: grey-green, no greener than sage
    'nm_organ_leaf': pk.make_ramp(['#262A30', '#464E4A', '#6C7666', '#94A086', '#BCC4A6', '#E4E8D2']),
    # Gambel's quail: slate grey back and breast (2-5), its black face and plume (0-1), pale buff and white streaks (8-10)
    'nm_quail': pk.make_ramp(['#141218', '#2A2830', '#4A4A58', '#6E7080', '#9A9AA4', '#E6DEC8']),
    # the quail's warm parts: chestnut crown and flanks (2-4), buff belly and the chicks' down (5-8)
    'nm_quail_warm': pk.make_ramp(['#24120E', '#522616', '#8A4222', '#B8703A', '#DCA668', '#F4DCAE']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass', 'nm_organ_sky', 'nm_organ_rock', 'nm_organ_slope', 'nm_tan')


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




# ---- the camera: a pinhole at the eye, looking level; the bajada's long slope taken as one tilted plane, so its far edge under the range is the horizon row

class Camera:
    """f: px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the gravel; the axis on column cx."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def at_row(self, row):
        """The distance (m) of the ground seen on a row, and its px a metre there."""
        z = self.f * self.eye / (row - self.h)
        return z, self.f / z

    def ground(self):
        """Each pixel's place on the gravel (x, z) in metres; z is inf at and above the horizon."""
        dy = YY + 0.5 - self.h
        z = np.where(dy > 0, self.f * self.eye / np.maximum(dy, 1e-6), np.inf)
        x = (XX - self.cx) * np.where(np.isfinite(z), z, 0) / self.f
        return x, z


# the low sun stands behind us and a little to the right, about 11 degrees up: shadows run away from us and a little to the left, five times as long as what casts them
SUN_AWAY = np.array([-0.26, 0.966])
REACH = 5.0
SHADE = 2.4                 # how far a shadow drops lit gravel down nm_tan


def warmth(p):
    """How far the light has drawn back from frame 0's warmest glow, in ramp steps (0 at pose 0, at most 1 half-way round), eased so it moves slowly."""
    return 0.5 - 0.5 * np.cos(2 * np.pi * p / BEATS)


def hsh(*k):
    """A fixed pseudo-random number in 0..1 from integers."""
    v = np.sin(sum((i + 1) * 91.7 * float(x) for i, x in enumerate(k)) + 13.1) * 43758.5453
    return float(v - np.floor(v))


# ---- the sky

def sky(T, stops, ramp='nm_organ_sky'):
    """The clear sky from (row, step) stops, in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the range: a broad massif with its spurs and gullies, and the needles standing up out of it

def massif(T, line, foot, spurs, cool, lit=5.6, shade=3.6, seed=7):
    """The range's body under the needles, from a skyline of (x, row) points down to row `foot`: its spurs run down from the crest, each lit on its right (south-west) side and shaded on its
    left, the gullies between them darker, the whole lifting a little toward haze at the foot. spurs: (x at the crest, row there, px across a row). Returns the mask."""
    top = curve(line, XX) + 0.6 * (vn(XX / 1.3, 0 * XX, 1.0, seed) - 0.5)
    on = (YY + 0.5 >= top) & (YY <= foot)
    side = np.full((N, N), 0.5)
    best = np.full((N, N), 99.0)
    for x0, y0, slope in spurs:
        cx = x0 + slope * (YY + 0.5 - y0)
        d = XX + 0.5 - cx
        near = (np.abs(d) < best) & (YY + 0.5 >= y0 - 1)
        side = np.where(near, ease((d + 2.0) / 4.0), side)
        best = np.where(near, np.abs(d), best)
    depth = np.clip((YY + 0.5 - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    st = shade + (lit - shade) * side + 1.0 * depth - cool * 0.4
    T.put(on, 'nm_organ_slope', whole(st, 4))
    return on


def needles(T, spires, foot, cool, keep=None):
    """The needles and spires of granite standing along the crest, farthest first. Each is (x of its tip, row of its tip, spread to the left and right in px at one row down, lean in px a row,
    depth 0 near .. 1 far, cracks as (place across its face -1..1, from, to rows below the tip)). A spire's half-width grows as the 0.8 power of the depth below its tip, so its top is a sharp
    needle and its flanks steepen into a buttress. The low sun from the right and behind us lights its front and right faces gold and orange and leaves its left face in violet shade; a nearer
    spire throws its shade onto the farther rock to its left, which makes the clefts. cool: how far the light has drawn back (0..1); keep: where it may not change (the face's clock)."""
    owner = np.full((N, N), -1)
    for i in sorted(range(len(spires)), key=lambda j: -spires[j][5]):
        x0, top, wl, wr, lean, depth, cracks = spires[i]
        d = YY + 0.5 - top
        ax = x0 + lean * np.maximum(d, 0)
        dx = XX + 0.5 - ax
        hw = np.where(dx < 0, wl, wr) * np.maximum(d, 0) ** 0.8
        on = (d >= 0) & (np.abs(dx) <= hw + 0.35) & (YY <= foot)
        u = np.clip(dx / np.maximum(hw, 0.6), -1, 1)
        sun = ease((u + 0.55) / 0.7)
        down = np.clip(d / 20.0, 0, 1)
        lit = 8.4 - 2.4 * down - 1.2 * depth
        dark = 1.6 + 0.8 * down + 0.6 * depth
        c = cool if keep is None else cool * keep
        grain = 0.9 * (vn(XX / 1.4 - lean * YY, YY / 4.0, 1.0, 31 + i) - 0.5)
        st = dark + (lit - c * 0.9 + grain - dark) * sun
        # its shade on the farther rock to its left: the cleft
        cast = np.zeros((N, N), bool)
        for s in (1, 2, 3):
            cast |= np.roll(on, -s, 1)
        cast &= ~on & (owner >= 0) & (YY + 0.5 > top + 2)
        T.step = np.where(cast & T.isa('nm_organ_rock'), np.minimum(T.step, 1.4 + 0.8 * down + 0.6 * depth), T.step)
        T.put(on, 'nm_organ_rock', whole(st, 4))
        # long joints down each face, the spire's own and three more at set places
        more = [(-0.1 + 0.8 * hsh(i, k), 2 + 3 * hsh(i, k, 1), 6 + 14 * hsh(i, k, 2)) for k in range(3)]
        for cu, a, b in list(cracks) + more:
            cxk = ax + cu * hw
            k = on & (np.abs(XX + 0.5 - cxk) < 0.5) & (d >= max(a, 5.0)) & (d <= b) & (sun > 0.45)
            T.step = np.where(k, T.step - 1.6, T.step)
        owner = np.where(on, i, owner)
    rock = owner >= 0
    # no lone dark pit in a lit face: a pixel more than 2 steps under the lightest three of its four neighbours takes their middle
    st = T.step
    nb = np.stack([np.roll(st, 1, 0), np.roll(st, -1, 0), np.roll(st, 1, 1), np.roll(st, -1, 1)])
    mid = np.sort(nb, 0)[1:].mean(0)
    pit = rock & (st < np.sort(nb, 0)[1] - 2.0) & (YY > 0) & (YY < N - 1) & (XX > 0) & (XX < N - 1)
    T.step = np.where(pit, mid, st)
    return rock


# ---- the bajada: tan gravel running down toward us

def bajada(T, cam, grass, cool, seed=11):
    """The long gravel slope from the range's foot down to us, sampled on the ground so its grain shrinks with distance; a little dry grass in drifts. Returns the mask."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e4)
    far = np.clip(np.log(zz / 12.0) / np.log(25.0), 0, 1)
    tone = 4.5 + 0.8 * far + 0.35 * (vn(gx / 2.5, zz / 2.5, 1.0, seed) - 0.5) + 0.7 * (vn(gx / 0.18, zz / 0.18, 1.0, seed + 5) - 0.5) * (1 - far) - 0.5 * cool
    T.put(on, 'nm_tan', whole(tone, 4))
    tufts = on & (vn(gx / 3.0, zz / 2.0, 1.0, seed + 1) + 0.35 * vn(gx / 0.35, zz / 0.35, 1.0, seed + 6) > grass)
    T.put(tufts, 'nm_grass', whole(6.0 + 0.6 * far + 0.6 * (vn(gx / 0.5, zz / 0.5, 1.0, seed + 3) - 0.5) - 0.5 * cool, 4))
    T.ground = on
    return on, gx, zz


def shade_ground(T, mask, by=SHADE):
    """Lay a shadow on the lit gravel and grass: each drops SHADE steps down its own ramp toward violet, with a half-tone edge."""
    m = mask.astype(float)
    edge = (np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 4
    a = np.where(m > 0, np.where(edge < 1, 0.8, 1.0), np.where(edge > 0, 0.25, 0.0))
    g = T.ground & T.isa('nm_tan', 'nm_grass')
    T.step = np.where(g & (a > 0), T.step - by * a, T.step)


def lying(gx, gz, x, z, h, w):
    """The long shadow of a bush h tall and w wide standing at (x, z), on the ground away from the sun."""
    rx, rz = gx - x, gz - z
    t = rx * SUN_AWAY[0] + rz * SUN_AWAY[1]
    perp = rx * SUN_AWAY[1] - rz * SUN_AWAY[0]
    Ls = REACH * h
    return (t > -0.2 * w) & (t < Ls) & (np.abs(perp) < 0.45 * w * np.sqrt(np.clip(1 - (t / Ls) ** 2, 0, 1)) + 0.05)


def cast_of(rows, x0, foot, cam, z, legend, reach=REACH):
    """The shadow on the ground of a hand-drawn sprite standing on row `foot` at distance z: every drawn pixel's height in metres carried away from the sun along the ground."""
    per = cam.f / z
    xm = (x0 - cam.cx) * z / cam.f
    out = np.zeros((N, N), bool)
    H = len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in legend:
                continue
            for sy in (0.0, 0.5):
                for sx in (0.25, 0.75):
                    hgt = (foot + 1 - (foot - H + 1 + j) - sy) / per
                    gx = xm + (i + sx) / per + hgt * reach * SUN_AWAY[0]
                    gzz = z + hgt * reach * SUN_AWAY[1]
                    c, r = int(np.floor(cam.col(gx, gzz))), int(np.floor(cam.row(0.0, gzz)))
                    if 0 <= c < N and 0 <= r < N:
                        out[r, c] = True
    return out


# ---- creosote, yucca, grass

def creosote(T, cam, x, z, h, w, seed, dense=False, lift=0.0):
    """A creosote bush: an open vase of many thin stems from one base, leafy in small dark olive clumps, wider at the top than the foot; the low sun lights its right and upper side yellow
    olive. Far off it is a small dark dab. dense: thick low leaves round the foot (cover for the quail)."""
    per = cam.f / z
    cx, foot = cam.col(x, z), cam.row(0.0, z)
    H, Wd = h * per, w * per
    if H < 0.8:
        return None
    on = np.zeros((N, N), bool)
    tone = np.zeros((N, N))
    nb = 3 + int(hsh(seed, 1) * 3) + (int(H // 2.5) if H > 5 else 0)
    for i in range(nb):
        a = (hsh(seed, i, 2) - 0.5) * 2
        up = 0.35 + 0.6 * hsh(seed, i, 3)
        bx = cx + a * 0.5 * Wd * (0.45 + 0.55 * up)
        by = foot - H * up
        rx = max(0.6, Wd * (0.13 + 0.09 * hsh(seed, i, 4)))
        ry = max(0.55, H * (0.12 + 0.08 * hsh(seed, i, 5)))
        dx, dy = (XX + 0.5 - bx) / rx, (YY + 0.5 - by) / ry
        rag = 0.8 * (vn(XX / 1.1, YY / 1.1, 1.0, seed + i) - 0.5) if H > 6 else 0.0
        blob = (dx * dx + dy * dy + rag < 1.0) & (YY + 0.5 >= foot - H)
        light = np.clip(dx * 0.6 - dy * 0.6, -1, 1)
        tone = np.where(blob & ~on, 2.6 + 1.8 * light, np.where(blob, np.maximum(tone, 2.4 + 1.6 * light), tone))
        on |= blob
    if H > 10:
        # stems: a few thin dark lines fanning up from the base into the clumps
        for i in range(3 + int(H // 6)):
            a = (hsh(seed, i, 7) - 0.5) * 2
            for t in np.linspace(0, 0.7, int(H * 1.5)):
                sx, sy = cx + a * 0.4 * Wd * t, foot - H * t
                if 0 <= int(sx) < N and 0 <= int(sy) < N and not on[int(sy), int(sx)]:
                    on[int(sy), int(sx)] = True
                    tone[int(sy), int(sx)] = 1.4
    if dense and H > 6:
        dx, dy = (XX + 0.5 - cx) / (0.5 * Wd), (YY + 0.5 - (foot - 0.22 * H)) / (0.3 * H)
        low = (dx * dx + dy * dy + 0.5 * (vn(XX / 1.3, YY / 1.3, 1.0, seed + 40) - 0.5) < 1.0) & (YY <= foot)
        light = np.clip(dx * 0.6 - dy * 0.4, -1, 1)
        tone = np.where(low, np.maximum(tone, 2.0 + 1.6 * light) * on + (2.0 + 1.6 * light) * ~on, tone)
        on |= low
    on &= YY <= foot
    T.put(on, 'nm_organ_creosote', whole(np.clip(tone + lift, 0.8, 6.0), 2))
    return on


# soaptree yucca sizes: (half-width of the leafy head, rows of trunk, rows of skirt, rows of stalk above the head)
YUCCA_SIZE = {'big': (6.0, 2, 3, 13), 'mid': (4.5, 1, 3, 9), 'small': (3.2, 1, 2, 6)}
# the seed pods in small groups on short side branches of the stalk's top third, never side by side across it: (row, column from the stalk)
YUCCA_PODS = {'big': [(0, 0), (1, 0), (2, 1), (1, 2), (3, -1), (2, -2), (3, -2), (5, 1), (4, 2)],
              'mid': [(0, 0), (1, 0), (2, -1), (1, -2), (3, 1), (2, 2)],
              'small': [(0, 0), (1, 1), (0, 2)]}


def yucca_rows(kind, seed):
    """A soaptree yucca in October as sprite rows, drawn solid and lit from the right: a ragged spray of stiff narrow leaves radiating from one heart (G in the sun, g away from it, d the
    dark heart), a straw skirt of dead leaves hanging under it as a ragged fringe narrower than the head (w), a short pale trunk wider at its foot (t), and the stalk rising from the head's
    middle (y), with a few short side branches in its top third carrying the cream seed pods and last flowers in small groups (Y)."""
    R, th, sh, st = YUCCA_SIZE[kind]
    W = int(2 * R + 3) | 1
    c = W // 2
    Hh = int(R) + 1
    hy = st + int(R * 0.6)                    # the heart's row
    rows_n = max(hy + 2 + sh + th + 1, st + Hh + 1)
    g = [['.'] * W for _ in range(rows_n)]
    nleaf = 12 if kind == 'big' else (9 if kind == 'mid' else 7)
    for k in range(nleaf):
        a = np.pi * (1.12 * k / (nleaf - 1) - 0.06) + 0.12 * (hsh(seed, k) - 0.5)   # from a little below level on the right, up and over, to a little below on the left
        L = R * (0.72 + 0.34 * hsh(seed, k, 1))
        for t in np.linspace(0.0, 1.0, int(L * 3) + 2):
            x = c + 0.5 + np.cos(a) * L * t * 1.15
            y = hy + 0.5 - np.sin(a) * L * t
            i, j = int(np.floor(x)), int(np.floor(y))
            if 0 <= i < W and 0 <= j < rows_n:
                g[j][i] = 'd' if t < 0.3 else ('G' if np.cos(a) > -0.15 else 'g')
    for j in range(hy - 1, hy + 2):
        for i in range(c - 1, c + 2):
            g[j][i] = 'd' if (i + j) % 2 else ('G' if i > c else 'g')
    # the straw skirt, a ragged fringe under the head
    sk0 = hy + 2
    for i in range(c - int(R * 0.55), c + int(R * 0.55) + 1):
        drop = sh - (1 if hsh(seed, i, 7) < 0.4 else 0) - (1 if abs(i - c) > R * 0.4 else 0)
        for j in range(sk0, sk0 + max(1, drop)):
            if g[j][i] == '.':
                g[j][i] = 'w'
    # the trunk, wider at its foot
    for j in range(sk0 + sh, rows_n):
        g[j][c] = 't'
        if j >= rows_n - 2:
            g[j][c - 1 if j == rows_n - 1 else c + 1] = 't'
    # the stalk and its pods
    for j in range(0, hy - 1):
        if g[j][c] == '.' or j < hy - int(R * 0.6):
            g[j][c] = 'y'
    for j, i in YUCCA_PODS[kind]:
        if 0 <= c + i < W:
            g[j][c + i] = 'Y'
    return [''.join(r) for r in g]


YUCCA_INK = dict(G=('nm_organ_leaf', 4.6), g=('nm_organ_leaf', 2.4), d=('nm_organ_leaf', 0.8), w=('nm_grass', 4.6), t=('nm_tan', 3.8), y=('nm_grass', 6.6), Y=('nm_fabric_white', 8.2))


def near_creosote(T, cam, x, z, h, w, seed):
    """A near creosote: an open shrub of thin dark stems fanning up from a narrow base, small olive leaf clusters along their outer parts with lit tips toward the sun, the ground showing
    between them; the lower part thicker, with low leafy stems, so that what passes behind it is hidden."""
    per = cam.f / z
    cx, foot = cam.col(x, z), cam.row(0.0, z)
    H, Wd = h * per, w * per
    tone = np.full((N, N), -1.0)
    stems = 11
    for i in range(stems):
        ang = (i + 0.5) / stems - 0.5 + 0.08 * (hsh(seed, i, 1) - 0.5)
        L = H * (0.75 + 0.3 * hsh(seed, i, 2)) * (1 - 0.35 * abs(ang))
        bend = 0.25 * (hsh(seed, i, 3) - 0.5)
        tx, ty = cx + ang * 1.15 * Wd, foot - L * np.cos(ang * 1.2)
        for t in np.linspace(0, 1, int(L * 2) + 2):
            sx = cx + (tx - cx) * t + bend * L * t * (1 - t)
            sy = foot - (foot - ty) * t
            c, r = int(np.floor(sx)), int(np.floor(sy))
            if 0 <= c < N and 0 <= r < N and tone[r, c] < 0:
                tone[r, c] = 1.0
            # small leaf clusters along the outer part of each stem
            if t > 0.5 and hsh(seed, i, int(t * 9), 4) < 0.4:
                rr = 0.7 + 0.5 * hsh(seed, i, int(t * 9), 5)
                d = (XX + 0.5 - sx) ** 2 + ((YY + 0.5 - sy) * 1.2) ** 2 < rr * rr
                lit = np.clip((XX + 0.5 - sx) / rr * 0.6 - (YY + 0.5 - sy) / rr * 0.5, -1, 1)
                tone = np.where(d, np.maximum(tone, 2.6 + 1.6 * lit + 1.2 * t * (ang > -0.1)), tone)
    # the thick lower part
    dx, dy = (XX + 0.5 - cx) / (0.5 * Wd), (YY + 0.5 - (foot - 0.12 * H)) / (0.36 * H)
    low = (dx * dx + dy * dy + 0.6 * (vn(XX / 1.2, YY / 1.2, 1.0, seed + 40) - 0.5) < 1.0) & (YY <= foot)
    gaps = (vn(XX / 1.0, YY / 1.0, 1.0, seed + 41) > 0.72) & (YY < foot - 0.32 * H)
    tone = np.where(low & ~gaps, np.maximum(tone, 2.0 + 1.0 * np.clip(dx * 0.6 - dy * 0.4, -1, 1)), tone)
    on = (tone >= 0) & (YY <= foot)
    T.put(on, 'nm_organ_creosote', whole(np.clip(tone, 0.8, 6.0), 2))
    return on


# ---- Gambel's quail: a family runs across the open gravel in a line, from under one creosote to the next

# drawn facing right at about 27 px a metre: an adult 0.25 m long is 7 px, its plume 2 rows over the head; chicks 0.1 m are 3 px. Letters: p the black plume, curling forward; c the chestnut crown;
# f the male's black face, k the bill, e the eye (the hen's), h the hen's grey-brown head, g slate grey back, G its lit top, s chestnut flank, S a white streak, b buff belly, x the male's dark
# belly patch, t the tail, l legs; chicks: d their striped brown back, u buff down, n the head
QUAIL = {
    'cock': [['......p.',
              '.....p..',
              '....ccc.',
              '.GGGggfk',
              'tgggggf.',
              '.gsSsbb.',
              '..l..l..'],
             ['......p.',
              '.....p..',
              '....ccc.',
              '.GGGggfk',
              'tgggggf.',
              '.gsSsbb.',
              '...ll...']],
    'look': ['.p......',
             '..p.....',
             '.ccc....',
             'kfggGGG.',
             '.fggggg.',
             '.gsSsbbt',
             '..l..l..'],
    'hen': [['......p.',
             '....hhh.',
             '.GGGghek',
             'tggggghb',
             '.gsSbbb.',
             '..l..l..'],
            ['......p.',
             '....hhh.',
             '.GGGghek',
             'tggggghb',
             '.gsSbbb.',
             '...ll...']],
    'chick': [['.n.',
               'ddn',
               'uuu',
               '.l.'],
              ['.n.',
               'ddn',
               'uuu',
               'l.l']],
}
QUAIL_INK = dict(p=('nm_quail', 0.4), c=('nm_quail_warm', 2.6), f=('nm_quail', 0.6), k=('nm_quail', 1.2), e=('nm_quail', 0.4), h=('nm_quail', 4.4), g=('nm_quail', 4.0), G=('nm_quail', 5.4),
                 s=('nm_quail_warm', 3.0), S=('nm_quail', 9.0), b=('nm_quail_warm', 7.0), x=('nm_quail', 1.2), t=('nm_quail', 2.6), l=('nm_quail_warm', 2.0),
                 d=('nm_roadrunner', 2.0), u=('nm_quail_warm', 5.0), n=('nm_roadrunner', 4.0))


# ---- the plan of each version

# the needles of the art: (x of the tip, row of the tip, spread left, spread right, lean, depth, cracks). Unlike heights and gaps: the tallest stand left of the middle, a lower broken run
# to the right, a stub or two, and the north end falling away on the left; never an even row.
SPIRES_ART = [
    # the farther line along the crest
    (3.5, 18.0, 1.0, 0.9, 0.04, 0.85, []),
    (11.0, 12.5, 0.7, 0.85, -0.03, 0.7, [(0.35, 4, 13)]),
    (16.0, 10.0, 0.62, 0.75, 0.05, 0.9, []),
    (22.5, 5.5, 0.5, 0.66, 0.03, 0.6, [(0.3, 3, 15), (0.7, 6, 11)]),
    (26.5, 9.5, 0.45, 0.55, -0.05, 0.85, []),
    (33.0, 12.0, 0.72, 0.9, 0.02, 0.7, [(0.45, 3, 11)]),
    (39.5, 9.0, 0.55, 0.7, -0.03, 0.8, [(0.4, 2, 9)]),
    (44.0, 15.5, 0.85, 0.6, 0.06, 0.65, []),
    (51.0, 14.0, 0.9, 1.1, 0.0, 0.8, [(0.5, 3, 8)]),
    (57.5, 19.5, 1.2, 1.0, -0.02, 0.75, []),
    (63.0, 17.0, 1.0, 1.1, 0.0, 0.9, []),
    # the nearer buttresses, lower and broader, overlapping the far line
    (7.5, 19.0, 1.1, 1.0, 0.03, 0.25, [(0.4, 3, 11)]),
    (19.0, 14.0, 0.8, 1.05, 0.04, 0.15, [(0.3, 3, 13), (0.75, 5, 10)]),
    (29.5, 16.5, 0.95, 0.9, -0.02, 0.1, [(0.5, 2, 10)]),
    (36.5, 18.5, 1.0, 1.25, 0.05, 0.2, [(0.35, 3, 9)]),
    (47.5, 19.5, 1.05, 1.3, 0.0, 0.3, [(0.45, 3, 9)]),
    (55.0, 23.5, 1.4, 1.4, 0.0, 0.35, []),
]


def squash(spires, k, top0, row0):
    """The art's needles for the face: heights scaled by k from row `row0` of the art to `top0` of the face, spreads widened so each keeps its shape."""
    w = (1 / k) ** 0.8
    return [(x, top0 + (y - row0) * k, wl * w, wr * w, lean / k, d, [(u, a * k, b * k) for u, a, b in cr]) for x, y, wl, wr, lean, d, cr in spires]


def creosote_field(cam, lane, z_max, seed, avoid, near=15.0):
    """Creosote bushes spaced evenly in a loose way, as creosote is: one to a cell of a grid on the ground 5 m across, nudged within it, none on the quail's lane or by a yucca."""
    out = []
    zmin = cam.f / near
    for j in range(60):
        z = zmin + 3.2 * j * (1 + 0.05 * j)
        if z > z_max:
            break
        half = 0.55 * N * z / cam.f
        for i in range(-int(half // 3.2) - 1, int(half // 3.2) + 2):
            x = 3.2 * i + 2.4 * (hsh(seed, i, j) - 0.5) + 1.6 * (j % 2)
            zz = z + 3.0 * (hsh(seed, i, j, 1) - 0.5)
            if abs(x) > half or zz < zmin:
                continue
            if abs(zz - lane) < 2.5 or (zz > 24 and hsh(seed, i, j, 4) < min(0.5, (zz - 24) / 60)):
                continue
            col, hw = cam.col(x, zz), 0.5 * (0.8 + 0.7 * hsh(seed, i, j, 3)) * cam.f / zz
            if any(abs(col - ac) < 0.6 * aw + 0.8 * hw and (zz < az + 4.0 or abs(col - ac) < aw + hw + 1) for ac, az, aw in avoid):
                continue
            h = (0.6 + 0.6 * hsh(seed, i, j, 2)) * min(1.0, 0.45 + zz / 40)
            w = 0.8 + 0.7 * hsh(seed, i, j, 3)
            out.append((x, zz, h, w, 1000 * j + i))
    return out


ART_MASSIF = [(0, 27), (6, 24.5), (12, 22), (18, 20.5), (25, 21), (31, 22.5), (37, 23), (43, 22), (49, 23.5), (55, 25), (60, 26.5), (64, 27)]
ART_SPURS = [(4, 26, -0.4), (10, 23, -0.3), (17, 21, 0.25), (24, 21.5, -0.2), (30, 22.5, 0.3), (36, 23, -0.25), (42, 22, 0.35), (48, 23.5, -0.3), (54, 25, 0.3), (60, 26, -0.2)]
# the range is drawn once on a 30-row grid (tips from row 5.5, foot on row 36) and set into each version: the art's 0.79 as tall with its foot on row 29, the face's 0.45 as tall on row 40
ART_K, FACE_K = 0.79, 0.45


def ART_ROW(r):
    return 5.0 + (r - 5.5) * ART_K


def FACE_ROW(r):
    return 26.5 + (r - 5.5) * FACE_K


PLAN = {
    True: dict(
        cam=(124.0, 29, 1.3),
        sky=[(0, 1.2), (8, 2.0), (16, 3.2), (24, 4.6), (30, 6.2), (35, 8.0)],
        massif=[(x, ART_ROW(r)) for x, r in ART_MASSIF],
        spurs=[(x, ART_ROW(r), s / ART_K) for x, r, s in ART_SPURS],
        spires=squash(SPIRES_ART, ART_K, ART_ROW(5.5), 5.5),
        foot=29,
        grass=0.98,
        yuccas=[(4, 43, 'big', 11.5), (51, 41, 'mid', 13.6), (40, 39, 'small', 16.5)],
        cover=[(-0.95, 4.9, 0.5, 0.56, 'left'), (0.99, 4.9, 0.48, 0.58, 'right')],
        lane=5.2, near=15.0, quail_row=60, quail_x=6, start=-10),
    False: dict(
        cam=(84.0, 40, 0.875),
        sky=[(0, 1.2), (12, 1.8), (26, 2.4), (31, 4.0), (36, 6.0), (43, 8.4)],
        massif=[(x, FACE_ROW(r)) for x, r in ART_MASSIF],
        spurs=[(x, FACE_ROW(r), s / FACE_K) for x, r, s in ART_SPURS],
        spires=squash(SPIRES_ART, FACE_K, FACE_ROW(5.5), 5.5),
        foot=40,
        grass=0.98,
        yuccas=[(1, 48, 'mid', 9.2), (50, 47, 'small', 11.2)],
        cover=[(-0.95, 3.3, 0.5, 0.56, 'left'), (0.99, 3.3, 0.48, 0.58, 'right')],
        lane=3.5, near=8.0, quail_row=61, quail_x=6, start=-10),
}


def keep_zone(art):
    """1 where the light may change, 0 in the face's clock space (x 10-54 above row 28), fading over 4 px."""
    if art:
        return np.ones((N, N))
    inside = np.clip((XX - 6) / 4, 0, 1) * np.clip((58 - XX) / 4, 0, 1)
    above = np.clip((32 - YY) / 4, 0, 1)
    return 1 - inside * above


# the family in file, front to back: (kind, width, gap kept behind the bird ahead while it runs, gap when it has stopped, px a pose). The chicks keep loose, uneven gaps and close up
# behind the cock when he stops; the fourth chick straggles, slower; the hen comes last.
FAMILY = [('cock', 8, 0, 0, 3), ('chick', 3, 2, 1, 3), ('chick', 3, 1, 1, 3), ('chick', 3, 3, 1, 3), ('chick', 3, 6, 3, 3), ('hen', 8, 2, 1, 3)]
GO, STOP = 7, 5             # the cock runs out for GO poses, stops and looks about for STOP poses, then runs on into the far bush


def file_of(x0):
    """Each bird's (left column, running) at every loop pose, the cock setting out from x0 behind the near bush and the others in file behind him, hidden by the bush and the panel's edge: a follower runs only
    while the gap to the bird ahead is wider than it keeps, so the file stretches as they run and bunches up when the cock stops."""
    xs = [float(x0)]
    for kind, w, gap, _, _ in FAMILY[1:]:
        xs.append(xs[-1] - gap - w)
    out = []
    for q in range(BEATS):
        moved = []
        for i, (kind, w, gap, bunch, v) in enumerate(FAMILY):
            if i == 0:
                go = q < GO or q >= GO + STOP
                step = v if go else 0
            else:
                ahead_x, ahead_moved = xs[i - 1], moved[i - 1]
                g = gap if ahead_moved else bunch
                step = int(np.clip(ahead_x - g - w - xs[i], 0, v))
            xs[i] += step
            moved.append(step > 0)
        out.append([(int(x), m) for x, m in zip(xs, moved)])
    return out


def family(P, p):
    """Each bird's (kind, sprite rows, left column) at pose p: running legs alternate; the cock looks back over his shoulder in the middle of his stop."""
    q = (p - P['start']) % BEATS
    out = []
    for n, ((kind, *_), (x, moving)) in enumerate(zip(FAMILY, file_of(P['quail_x'])[q])):
        if x > N + 1:
            continue
        leg = (q + n) % 2 if moving else 0
        rows = QUAIL[kind][leg]
        if kind == 'cock' and not moving and GO + 1 <= q < GO + 3:
            rows = QUAIL['look']
        out.append((kind, rows, x))
    return out


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    keep = keep_zone(art)
    cool = warmth(p) * keep
    sky(T, P['sky'])
    massif(T, P['massif'], P['foot'], P['spurs'], cool)
    needles(T, P['spires'], P['foot'], warmth(p), keep)
    on, gx, gz = bajada(T, cam, P['grass'], cool)
    # what stands on the gravel, far to near
    things = []
    yz = []
    for x0, foot, kind, z in P['yuccas']:
        rows = yucca_rows(kind, 3 + len(things))
        things.append((z, 'yucca', (rows, x0, foot)))
        yz.append((x0 + len(rows[0]) / 2, z, len(rows[0]) / 2))
    for x, z, h, w, side in P['cover']:
        things.append((z, 'cover', (x, z, h, w, 77 if side == 'left' else 78)))
    zmax = cam.f * cam.eye / 1.6
    for x, z, h, w, sd in creosote_field(cam, P['lane'], zmax, 5 if art else 6, yz + [(cam.col(x, z), z, 0.5 * w * cam.f / z) for x, z, _, w, _ in P['cover']], P['near']):
        things.append((z, 'bush', (x, z, h, w, sd)))
    birds = family(P, p)
    for kind, rows, x0 in birds:
        things.append((P['lane'], 'quail', (rows, x0, P['quail_row'])))
    # their long shadows first, on the gravel
    sh = np.zeros((N, N), bool)
    qsh = np.zeros((N, N), bool)
    for z, what, a in things:
        if what in ('bush', 'cover'):
            x, zz, h, w, _ = a
            if zz < 90:
                sh |= lying(gx, gz, x, zz, h, w)
        elif what == 'yucca':
            rows, x0, foot = a
            sh |= cast_of(rows, x0, foot, cam, z, YUCCA_INK)
        else:
            rows, x0, foot = a
            qsh |= cast_of(rows, x0, foot, cam, z, QUAIL_INK, reach=2.2)
    shade_ground(T, sh & on)
    shade_ground(T, qsh & ~sh & on, 1.4)
    for z, what, a in sorted(things, key=lambda t: -t[0]):
        if what == 'bush':
            x, zz, h, w, sd = a
            creosote(T, cam, x, zz, h, w, sd, lift=float(np.clip((zz - 30) / 70, 0, 1)) * 1.6)
        elif what == 'cover':
            x, zz, h, w, sd = a
            near_creosote(T, cam, x, zz, h, w, sd)
        elif what == 'yucca':
            rows, x0, foot = a
            T.sprite(rows, x0, foot, YUCCA_INK)
        else:
            rows, x0, foot = a
            T.sprite(rows, x0, foot, QUAIL_INK)
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'quail')


def safe_light(ramp, text=TEXT_LIGHT):
    """The highest tenth of a step up to which every step of a ramp is safe behind the light text pair."""
    s = 0.0
    while s + 0.1 <= 10 and min(pk.contrast(rgb(t), rgb(pk.shade(ramp, s + 0.1))) for t in text) >= 4.55:
        s += 0.1
    return round(s, 1)


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    face_top = max(s for y, s in PLAN[False]['sky'] if y <= 26)
    assert face_top <= safe_light('nm_organ_sky'), (face_top, safe_light('nm_organ_sky'))
    skies = {'organ mountains evening': [(y, pk.shade('nm_organ_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
