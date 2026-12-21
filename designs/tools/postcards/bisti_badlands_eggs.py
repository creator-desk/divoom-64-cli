"""bisti-badlands-eggs: Cracked Eggs. Speckled stone eggs lie about a grey badland in the Bisti badlands of New Mexico under a huge low moon, a small walker with a lantern passing along a wash, long shadows; New Mexico, on a 64x64 LED panel.

The picture. A clear cold night in the Bisti badlands, looking east-north-east. A huge full moon has just risen low on the left, cream with soft grey maria, its lower edge behind the far mounds, and it
lights the whole badland from that side. Behind, banded grey-and-cream mudstone mounds with dark coal and umber seams, furrowed by rills, and on the far rise a few hoodoos, each a short stout pillar
under its own tilted dark caprock. In front a dry sandy wash winds across between the mounds, and the near slope of pale grey clay is strewn with the "cracked eggs": rounded sandstone
concretions from egg-sized to boulder-sized, tan and speckled with darker flecks, lying alone and in loose clusters, some cracked into plates along one or two lines, one split open with its piece
fallen aside. Every egg is lit on its moon side and shaded on the other, and throws a long blue-black shadow away from the moon across the clay. The sky is deep blue, lifting toward the moon, with
a few steady stars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Frame 0: a walker in plain modern outdoor clothes stands still on the wash beside a cluster of eggs, a lantern
in the hand, its steady warm pool lighting the eggs round it. Then they walk on along the wash to the right at an easy pace, the warm pool moving with them, warming each egg and the clay as it
passes and leaving it to the moonlight again, out of the panel on the right and in again from the left, until they stop at the cluster once more. The lantern never flickers.

The face. The clock and date sit in the deep blue sky; the moon rises in the left column, the hoodoos stand in the right, and everything that moves (the walker and the pool) stays low on the wash.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up on the near slope, looking level, so the walker's head stands on the horizon. A concretion is 0.15-1.3 m across. Art:
f = 56 px a metre at 1 m, horizon on row 34; the walker 9.5 m away on the wash (5.9 px a metre: 10 rows), eggs beside them 0.3-0.9 m (2-5 px), the near eggs 3.5-6 m away (0.6-1.3 m, 6-15 px).
Face: f = 40, horizon on row 44; the walker 8.5 m away (4.7 px a metre: 8 rows), the near eggs 4-7 m away (4-10 px).

Ramps: the series' nm_* (see "Set by the opener of New Mexico" in the brief), and nm_bisti_clay (grey mudstone and clay by moonlight), nm_bisti_cream (cream bands), nm_bisti_umber (dark umber and
coal seams), nm_bisti_egg (the sandstone concretions), nm_bisti_sand (the wash), nm_bisti_moon (the moon's face, cream with grey maria). Helpers: `moon` (a round disc, soft maria grouped on one side,
one limb a little shaded, a halo in the sky), `far_rise`, `hoodoo`, `mound` (a banded dome lit from the moon's side, with rills, its bands one set of level strata per rank), `slope` and `wash` (the
clay and the sandy wash in perspective), `Egg` (a concretion traced as a part-buried ellipsoid lit by the moon, speckled, cracked into plates along one or two lines that never cross, its long shadow
laid along the ground away from the moon), `WALKER` sprites (a walker in profile with a lantern), `walk_at` (the walk along the wash) and `lantern` (the warm pool, laid on the moonlit colours)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bisti-badlands-eggs'
FRAMES, SPEED = 48, 200
META = {"title": "Cracked Eggs", "category": "nature",
        "description": "Speckled stone eggs lie about a grey badland in the Bisti badlands of New Mexico under a huge low moon, as a walker with a lantern passes along a wash, long shadows across the clay. "
                       "#newmexico #badlands #pixelart"}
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


# ---- sky, stars and the far range

def sky(T, stops, ramp='nm_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def stars(T, spots, ramp='nm_night'):
    """Steady stars at hand-laid spots (x, row, step): single pixels, never in a line of three, never behind the clock."""
    for x, y, st in spots:
        T.dot(x, y, ramp, st)


def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='nm_haze', spurs=(), seed=3):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest; it lifts toward the haze at its foot. spurs: (x, row, length, slope)
    slanting ridges a quarter step lighter, so the face is not a flat cut-out."""
    top = curve(line, XX) + 0.7 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 4))
    for x0, y0, length, slope in spurs:
        for i in range(int(length)):
            x, y = x0 + i, y0 + i * slope
            if 0 <= int(round(x)) < N and 0 <= int(round(y)) < N and on[int(round(y)), int(round(x))]:
                T.dot(x, y, ramp, step + 0.5 + lift[int(round(y)), int(round(x))])
    return on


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

# ---- the badland's own ramps
pk.register_ramps({
    # grey mudstone and clay by moonlight: blue-black shadow (0-2), slate grey (3-5), moonlit pale grey (6-8), silver (9-10)
    'nm_bisti_clay': pk.make_ramp(['#0E101C', '#232838', '#424A5E', '#6A7286', '#9AA0B0', '#CED0D6']),
    # cream bands in the mounds and hoodoo pillars: violet shade (0-2), grey cream (3-6), pale cream (7-10)
    'nm_bisti_cream': pk.make_ramp(['#1A1820', '#38343E', '#655E5C', '#958B7E', '#C3B8A2', '#EAE2CC']),
    # dark umber and coal seams, the hoodoos' caprock
    'nm_bisti_umber': pk.make_ramp(['#0C0A10', '#1E1820', '#382A32', '#584450', '#806C76', '#B0A0A6']),
    # the sandstone concretions: blue shade (0-3), grey (4-5), light tan (6-7), moonlit cream (8-10)
    'nm_bisti_egg': pk.make_ramp(['#1E2032', '#464658', '#7C7468', '#AE9E82', '#D8C8A4', '#F6ECD2']),
    # the wash's dry sand, a little warmer than the clay
    'nm_bisti_sand': pk.make_ramp(['#12121E', '#2C2C3A', '#54525C', '#807B7E', '#ADA59E', '#D9D1C4']),
    # the moon: grey maria (4-7), cream face (8-10)
    'nm_bisti_moon': pk.make_ramp(['#2C2A38', '#66626E', '#A09A9C', '#CCC4B8', '#EEE6D2', '#FFFCF0']),
})
FINE = FINE + ('nm_bisti_clay', 'nm_bisti_egg', 'nm_bisti_sand', 'nm_bisti_moon')

MOON_L = np.array([-0.86, 0.42, -0.02]) / np.linalg.norm([-0.86, 0.42, -0.02])   # toward the moon: low on the left, a little beyond the scene (x right, y up, z toward us)
SHADOW = (1.0, 0.22)                 # a shadow's way across the panel, away from the moon: right and a little toward us
LAMP = np.array([224.0, 146.0, 70.0])  # the lantern's warm light, added to what it falls on
LANTERN_UP = 0.5                     # the lantern hangs 0.5 m above the ground
REACH = 1.9                          # the pool's reach, metres


class Lit(Tones):
    """Tones that also keep, for each pixel, how much of the lantern's light it takes (0: sky, moon, far rock and the walker), its place in metres (x right, height, depth) and its surface's
    facing (x right, y up, z toward us)."""

    def __init__(self):
        super().__init__()
        self.recv = np.zeros((N, N))
        self.wpos = np.zeros((N, N, 3))
        self.nrm = np.zeros((N, N, 3))
        self.nrm[..., 1] = 1.0

    def take(self, on, recv, pos=None, nrm=None):
        self.recv[on] = recv
        if pos is not None:
            self.wpos[on] = np.broadcast_to(pos, (N, N, 3))[on]
        if nrm is not None:
            self.nrm[on] = np.broadcast_to(nrm, (N, N, 3))[on]


# ---- sky, moon and the far rise

def moon(T, cx, cy, r, foot):
    """A round full moon low on the horizon: cream, its limb a little shaded on the lower right, soft grey maria grouped as one broken patch on the upper left with a faint arm toward the middle,
    never two spots; a halo lifts the sky round it. foot: rows from here down are left for the land."""
    d = np.hypot(XX + 0.5 - cx, YY + 0.5 - cy)
    u, v = (XX + 0.5 - cx) / r, (YY + 0.5 - cy) / r
    halo = 1.5 * np.exp(-np.clip(d - r, 0, None) / 5.0) + 0.6 * np.exp(-np.clip(d - r, 0, None) / 14.0)
    sky_on = (T.isa('nm_night')) & (d > r)
    T.step[sky_on] = np.clip(T.step[sky_on] + whole(halo, 4)[sky_on], 0, 6.6)
    disc = d <= r
    limb = np.clip((0.55 * u + 0.45 * v) * 1.2, 0, 1) * np.clip((d / r - 0.55) / 0.45, 0, 1)
    # the maria: one broad, ragged patch of soft grey lying aslant over the left half, mottled inside, never an arc, a heart or separate spots; the highlands faintly mottled
    ru, rv = 0.82 * (u + 0.24) + 0.57 * (v + 0.02), -0.57 * (u + 0.24) + 0.82 * (v + 0.02)
    m = np.exp(-((ru / 0.52) ** 2 + (rv / 0.30) ** 2)) * (0.65 + 0.7 * vn(XX * 1.0, YY * 1.0, 1.7, 41))
    mare = np.clip((m - 0.40) / 0.40, 0, 1)
    step = 9.5 - 1.4 * limb - 2.4 * ease(mare) - 0.35 * (vn(XX, YY, 1.3, 43) > 0.7)
    T.put(disc & (YY < foot), 'nm_bisti_moon', whole(step, 4))
    return disc


def far_rise(T, line, foot, step=3.0):
    """The far badland on the horizon: a low dark rise from a skyline of (x, row) points, lit a little on its moon side."""
    top = curve(line, XX) + 0.6 * (vn(XX / 1.3, 0 * XX, 1.0, 17) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lit = 0.5 * (curve(line, XX + 1) > curve(line, XX - 1))
    T.put(on, 'nm_bisti_clay', whole(step + lit + 0.4 * (YY - top < 1), 4))
    return on


def hoodoo(T, x, base, height, width=3, cap=(5, 0, 1)):
    """A small far hoodoo: a short stout pillar of banded mudstone `width` px wide at its top, flaring into its talus at the foot, lit on its moon side, under a caprock slab. cap: (width, offset
    right, tilt: 1 to lean the slab, its underside a pixel to the right of its top). The cap is a flat, angular, tilted slab two rows thick, dark umber with a moonlit top, never a dome."""
    top = base - height
    for y in range(int(top), int(base) + 1):
        f = (y - top) / max(1, height)
        grow = 0 if f < 0.5 else (1 if f < 0.85 else 2)
        x0, x1 = x - grow, x + width - 1 + grow
        for xx in range(x0, x1 + 1):
            band = ('nm_bisti_cream', 4.4) if (y // 2) % 3 != 2 else ('nm_bisti_clay', 3.8)
            lit = 1.4 if xx == x0 else (-1.2 if xx == x1 else 0.0)
            T.dot(xx, y, band[0], band[1] + lit)
    cw, off, tilt = cap
    cx0 = x + (width - cw) // 2 + off
    # a slab: its top row and its underside, the underside shifted by `tilt` px so the slab leans, never a hook or a dome
    for i in range(cw - (1 if tilt else 0)):
        T.dot(cx0 + i, top - 2, 'nm_bisti_umber', 5.2 if i < (cw + 1) // 2 else 4.2)
    for i in range(cw - (1 if tilt else 0)):
        T.dot(cx0 + i + (1 if tilt else 0), top - 1, 'nm_bisti_umber', 2.4)


def mound(T, cam, xp, top, hw, foot, strata, seed=0):
    """A banded mudstone mound: a rounded dome from its peak (xp, top) down to row `foot`, hw (left, right) its half widths at the foot; its bands one set of level strata for the rank (strata:
    (row from, ramp, step) from the top down); lit on the moon's side (left), shaded on the right, its face furrowed by rills."""
    hl, hr = hw
    k = np.where(XX + 0.5 < xp, (xp - XX - 0.5) / hl, (XX + 0.5 - xp) / hr)
    sky = top + (foot - top) * np.clip(k, 0, 1.5) ** 1.7 + 0.8 * (vn(XX / 1.5, 0 * XX + seed, 1.0, seed) - 0.5)
    on = (YY + 0.5 >= sky) & (YY <= foot) & (k < 1.3)
    rs = [r for r, _, _ in strata]
    idx = np.clip(np.searchsorted(rs, YY + 0.5 + 1.6 * (vn(XX / 7.0, YY / 3.0, 1.0, seed + 3) - 0.5) + 0.8 * (k ** 2), side='right') - 1, 0, len(strata) - 1)
    lit = np.clip(0.55 - 0.75 * (XX + 0.5 - xp) / np.where(XX + 0.5 < xp, hl, hr), 0, 1.1)
    broken = vn(XX / 5.0, YY / 2.0, 1.0, seed + 11) < 0.2
    for i, (_, ramp, st) in enumerate(strata):
        here = on & (idx == i)
        if ramp == 'nm_bisti_umber':
            gap = here & broken
            T.put(gap, 'nm_bisti_clay', whole(5.0 + 2.2 * (lit - 0.5), 2))
            here = here & ~broken
        T.put(here, ramp, whole(st + 2.2 * (lit - 0.5) + 0.35 * (vn(XX, YY, 1.6, seed + 7) - 0.5), 2))
    # furrows: the rilled face of a badland mound as soft noise drawn out down the slope, darker in the furrows, so it never makes lines that cross the bands
    fur = vn(XX / 1.1 + 0.25 * (YY - top) * np.sign(XX + 0.5 - xp), YY / 7.0, 1.0, seed + 9)
    T.step[on] = np.clip(T.step[on] - whole(0.9 * np.clip(fur - 0.45, 0, 1) / 0.55 * np.clip((YY - sky) / 3.0, 0, 1), 4)[on], 0, 10)
    # each pixel's place for the lantern: an upright face standing at the depth of its foot
    z = cam.f * cam.eye / max(0.5, foot + 0.5 - cam.h)
    pos = np.stack([(XX + 0.5 - cam.cx) * z / cam.f, (foot - YY) * z / cam.f, np.full((N, N), z)], -1)
    T.take(on, 0.8, pos, np.array([0.0, 0.2, 1.0]))
    return on, sky


def slope(T, cam, near_top, lumps=0.45, base=5.4, seed=31):
    """The near clay slope and everything below `near_top` (a line of (x, row)): grey mudstone lit by the moon, in soft lumps lit on their left, darker far off where it turns from the moon."""
    gx, gz = cam.ground()
    edge = curve(near_top, XX)
    on = YY + 0.5 >= edge
    n = vn(XX / 1.0, YY * 1.6, 5.0, seed)
    side = (vn((XX - 1) / 1.0, YY * 1.6, 5.0, seed) - vn((XX + 1) / 1.0, YY * 1.6, 5.0, seed))
    tone = base + lumps * 3.2 * side + 0.6 * (n - 0.5) - 0.5 * np.clip((YY - 56) / 8, 0, 1) - 0.25 * (vn(XX, YY, 1.4, seed + 5) > 0.72)
    T.put(on, 'nm_bisti_clay', whole(tone, 4))
    T.take(on, 1.0, np.stack([gx, np.zeros((N, N)), np.where(np.isfinite(gz), gz, 100.0)], -1), np.array([0.0, 1.0, 0.0]))
    return on


def wash(T, cam, centre, half, seed=51):
    """The dry wash: sandy, flat, winding across between the mounds along `centre` (x, row), `half` rows each side, with ragged edges and a few faint level ripples."""
    gx, gz = cam.ground()
    c = curve(centre, XX)
    w = half * (0.75 + 0.5 * vn(XX / 3.0, 0 * XX, 1.0, seed))
    top = c - w * 0.8 - 0.6 * (vn(XX / 1.2, 0 * XX + 3, 1.0, seed + 1) > 0.6)
    bot = c + w * 1.1 + 0.7 * (vn(XX / 1.3, 0 * XX + 5, 1.0, seed + 2) > 0.55)
    on = (YY + 0.5 >= top) & (YY + 0.5 <= bot)
    rip = 0.45 * (vn(XX / 3.5, YY * 3.0, 1.0, seed + 4) > 0.7)
    tone = 6.4 - 0.6 * ((YY + 0.5) < top + 1) - rip
    T.put(on, 'nm_bisti_sand', whole(tone, 4))
    T.take(on, 1.0, np.stack([gx, np.zeros((N, N)), np.where(np.isfinite(gz), gz, 100.0)], -1), np.array([0.0, 1.0, 0.0]))
    return on, c


# ---- the eggs

class Egg:
    """A sandstone concretion lying part-buried in the clay: a smooth ovoid w px wide and h px showing above its foot row `base`, its middle on column cx, tilted by `tilt` degrees. Pale grey-cream
    sandstone, lit cream on the moon's side (left), blue-grey in shade, a little sky on its top and the pale clay's light on its foot, with a few fine flecks. crazed: its shell crazed by a few thin
    dark cracks into 3-5 irregular plates, joined at one Y off the middle and a T (under 10 px wide, one crack in from the rim), never one central crease and never a + or an X. split: the egg broken open, its right piece fallen this many px
    away and tipped over on its own, showing its pale fresh face toward the moon. piece: draw this egg as that fallen piece."""

    def __init__(self, cam, cx, base, w, h, tilt=0.0, crazed=False, split=0, seed=0, piece=False):
        self.cam, self.cx, self.base, self.w, self.h = cam, cx, base, w, h
        self.tilt, self.crazed, self.split, self.seed, self.piece = np.radians(tilt), crazed, split, seed, piece
        self.a = w / 2.0
        self.b = h * 0.54
        self.cy = base + 0.5 - h + self.b
        self.z = cam.f * cam.eye / max(0.5, base + 0.5 - cam.h)
        self.per = cam.f / self.z
        self.x = (cx - cam.cx) / self.per

    def local(self, X, Y):
        dx, dy = X + 0.5 - self.cx, Y + 0.5 - self.cy
        c, s = np.cos(self.tilt), np.sin(self.tilt)
        return (c * dx + s * dy) / self.a, (-s * dx + c * dy) / self.b

    def to_screen(self, uu, vv):
        c, s = np.cos(self.tilt), np.sin(self.tilt)
        return self.cx + c * uu * self.a - s * vv * self.b, self.cy + s * uu * self.a + c * vv * self.b

    def mask(self):
        u, v = self.local(XX, YY)
        return (u * u + v * v <= 1.0) & (YY <= self.base), u, v

    def cut(self, u, v):
        """The broken edge of a split egg: the part right of a slanting line, gone."""
        return u > 0.30 - 0.25 * v

    def shadow(self, T, ground):
        """Its long shadow away from the moon on the ground below: the egg's footprint drawn out along SHADOW, narrowing toward its end, blue-black."""
        L = 3.0 * self.h + 2.0
        on = np.zeros((N, N), bool)
        for t in np.linspace(0, L, int(L * 2) + 2):
            q = t / L
            ra, rb = self.a * (1.0 - 0.45 * q) + 0.2, max(0.8, 0.55 * self.b * (1.0 - 0.3 * q))
            on |= ((XX + 0.5 - self.cx - SHADOW[0] * t - 0.25 * self.a) / ra) ** 2 + ((YY + 0.5 - self.base - 0.3 - SHADOW[1] * t) / rb) ** 2 <= 1.0
        on &= ground & (YY > self.base - 0.5)
        sand = T.isa('nm_bisti_sand')
        core = np.roll(on, 1, 0) & np.roll(on, -1, 0)
        T.step[on] = np.where(sand[on], 2.0, 1.8) - 0.5 * core[on]
        T.recv[on] *= 0.35          # the lantern's light reaches into a shadow less
        return on

    def cracks(self):
        """The crazing: three rays from one junction off the middle toward the moon's side, at uneven angles (a Y), and one branch from a ray to the rim (a T); each ray bends a little.
        Returns polylines in the egg's own measure."""
        r = [float(_hash(self.seed, k, 5.5)) for k in range(6)]
        ju, jv = -0.28 + 0.16 * r[0], -0.12 + 0.18 * r[1]
        lines = []
        for k, ang in enumerate((105 + 30 * r[2], 222 + 25 * r[3], 338 + 22 * r[4])):
            pts = []
            for t in np.linspace(0, 1.15, 24):
                a = np.radians(ang + 14 * np.sin(3.1 * t + k))
                pts.append((ju + t * np.cos(a), jv - t * np.sin(a)))
            lines.append(pts)
        mu, mv = lines[0][9]
        a = np.radians(105 + 30 * r[2] - 75 - 20 * r[5])
        lines.append([(mu + t * np.cos(a), mv - t * np.sin(a)) for t in np.linspace(0.08, 1.1, 20)])
        return lines

    def paint(self, T):
        on, u, v = self.mask()
        if self.w >= 5:
            # no lone pixel standing up from the outline (a knob reads as an ear or a hood)
            lone = on & ~np.roll(on, 1, 1) & ~np.roll(on, -1, 1)
            on = on & ~lone
        gone = on & self.cut(u, v) if self.split else np.zeros((N, N), bool)
        on = on & ~gone
        nz = np.sqrt(np.clip(1 - u * u - v * v, 0, 1))
        n = np.stack([u, -v, nz], -1)
        # wrapped light, so the shade turns round the egg gradually and it reads round and smooth
        diff = np.clip((n @ MOON_L + 0.45) / 1.45, 0, 1) ** 1.5
        amb = 0.5 + 0.5 * n[..., 1]
        bounce = np.clip(-n[..., 1], 0, 1)
        step = 3.0 + 6.0 * diff + 0.6 * amb + 0.5 * bounce
        # a few fine flecks, lone pixels a little darker, only on the lit side and never two side by side
        hsh = _hash(XX * 1.7 + self.seed, YY * 2.3 - self.seed, 9.1 + self.seed)
        fl = (hsh > 0.955) & (diff > 0.45) & (self.w >= 6)
        fl = fl & ~np.roll(fl, 1, 1) & ~np.roll(fl, 1, 0) & ~np.roll(np.roll(fl, 1, 0), 1, 1) & ~np.roll(np.roll(fl, 1, 0), -1, 1)
        step = step - 0.7 * fl
        rim = np.clip((u * u + v * v - 0.66) / 0.34, 0, 1)
        step = step + rim * np.where(n @ MOON_L > 0.15, 0.4, -0.6)
        step = step - 0.8 * (YY >= self.base) * (np.abs(u) < 0.95)
        if self.piece:
            # the fallen piece's fresh broken face, turned toward the moon: its left two pixels in each row pale cream
            first = on & ~np.roll(on, 1, 1)
            second = on & np.roll(first, 1, 1)
            step = np.where(first, 8.2, np.where(second, 7.4, step))
        if self.split:
            # the broken edge left on the egg, in its own shade
            edge = on & np.roll(gone, -1, 1)
            step = np.where(edge, 3.0, step)
        T.put(on, 'nm_bisti_egg', whole(step, 4))
        if self.crazed and self.w >= 7:
            seen = []
            # a big egg crazed into plates; a smaller one only one crack in from its rim, ending inside
            for line in (self.cracks() if self.w >= 10 else self.cracks()[1:2]):
                for uu, vv in line:
                    if uu * uu + vv * vv > 0.86:
                        break
                    X, Y = self.to_screen(uu, vv)
                    xi, yi = int(np.floor(X)), int(np.floor(Y))
                    if (xi, yi) not in seen and 0 <= xi < N and 0 <= yi < N and on[yi, xi]:
                        seen.append((xi, yi))
            for xi, yi in seen:
                T.step[yi, xi] = max(1.6, T.step[yi, xi] - 3.0)
        pos = np.stack([self.x + (XX + 0.5 - self.cx) / self.per, (self.base + 0.5 - (YY + 0.5)) / self.per, np.full((N, N), self.z)], -1)
        T.take(on, 1.0, pos, n)
        self.on = on
        return on

    def fallen(self):
        """The piece that broke off a split egg, lying tipped over to its right."""
        return Egg(self.cam, self.cx + 0.55 * self.a + self.split + 0.25 * self.w, self.base + 0.5, round(0.5 * self.w), max(3, round(0.6 * self.h)), tilt=-38.0, seed=self.seed + 50, piece=True)


# ---- the walker

# A walker seen from the side, walking right along the wash: hair at the back of the head and one skin pixel at the front (a cheek; the nose its lit edge), a small pack on the back, a
# jacket, trousers and boots; the near arm hangs a little forward to the lantern, steady in every pose. Letters: h hair, H its moonlit back, s skin, S skin lit by the lantern, B pack, b its moonlit edge, j jacket,
# J its lantern-lit front, p trousers, P their lit front, k boots, f hand, L the lantern's glass, l its lower glass, t its frame.
WALKER = {
    True: {
        'stand': ['..Hh....',
                  '..hS...',
                  '.bjj...',
                  '.BjJJ..',
                  '.BjJ.f.',
                  '..jJ..t.',
                  '..pP..LL',
                  '..pP..ll',
                  '..pP....',
                  '..kk....'],
        'a': ['..Hh...',
              '..hS...',
              '.bjj...',
              '.BjJJ..',
              '.BjJ.f.',
              '..jJ..t.',
              '..pP..LL',
              '.p..P.ll',
              'p....P..',
              'k.....k.'],
        'b': ['..Hh...',
              '..hS...',
              '.bjj...',
              '.BjJJ..',
              '.BjJ.f.',
              '..jJ..t.',
              '..pP..LL',
              '..pP..ll',
              '..pPP...',
              '..kkk...'],
        'c': ['..Hh...',
              '..hS...',
              '.bjj...',
              '.BjJJ..',
              '.BjJ.f.',
              '..jJ..t.',
              '..pP..LL',
              '.P..p.ll',
              'P....p..',
              'k.....k.'],
    },
    False: {
        'stand': ['.Hh...',
                  '.hS...',
                  'bjj...',
                  'BjJJ..',
                  '.jJ.f.',
                  '.pP..LL',
                  '.pP..ll',
                  '.kk...'],
        'a': ['.Hh...',
              '.hS...',
              'bjj...',
              'BjJJ..',
              '.jJ.f.',
              '.pP..LL',
              'p..P.ll',
              'k...k.'],
        'b': ['.Hh...',
              '.hS...',
              'bjj...',
              'BjJJ..',
              '.jJ.f.',
              '.pP..LL',
              '.pPP.ll',
              '.kkk..'],
        'c': ['.Hh...',
              '.hS...',
              'bjj...',
              'BjJJ..',
              '.jJ.f.',
              '.pP..LL',
              'P..p.ll',
              'k...k.'],
    },
}
LANTERN_AT = {True: (6.5, 6.5), False: (5.5, 5.5)}      # the lantern glass's column and row in each sprite


def walker_ink():
    return dict(h=('nm_hair', 0.8), H=('nm_hair', 2.8), s=('nm_skin', 3.0), S=('nm_skin', 4.4), B=('nm_cloth_teal', 1.0), b=('nm_cloth_teal', 2.4), j=('nm_cloth_red', 1.8), J=('nm_cloth_red', 3.6),
                p=('nm_denim', 0.8), P=('nm_denim', 2.2), k=('nm_steel', 0.5), f=('nm_skin', 4.4), L=('nm_lamp', 9.0), l=('nm_lamp', 7.6), t=('nm_steel', 2.4))


STOP = 4                    # poses the walker stands at the cluster (0 .. STOP-1); then walks the whole loop round in the rest


def walk_at(p, x0):
    """The walker's left column (a float, round the panel) and leg pose at pose p: standing at x0 for STOP poses, then walking right at an even pace, one panel width over the other poses, so the
    loop closes at the cluster."""
    if p < STOP:
        return x0, 'stand'
    q = p - STOP + 1
    d = q * N / (BEATS - STOP + 1)
    if q == BEATS - STOP + 1:
        return x0, 'stand'
    return x0 + d, 'abcb'[int(q) % 4]


def lantern(im, T, cam, lx, lrow, lz, strength=1.0):
    """The lantern's steady warm light on what lies round it: each pixel that takes it (T.recv) lifted toward the lantern's warm colour by its distance and its facing, in eighths, so the pool
    has soft fixed steps; a faint glow in the air round the lantern itself."""
    lpos = np.array([(lx - cam.cx) * lz / cam.f, LANTERN_UP, lz])
    d = T.wpos - lpos
    r = np.linalg.norm(d, axis=-1)
    u = -d / np.maximum(r[..., None], 1e-6)
    face = np.clip((T.nrm * u).sum(-1), 0, 1)
    s = strength * T.recv * (0.3 + 0.7 * face) * np.exp(-(r / REACH) ** 2)
    s = np.floor(np.clip(s, 0, 1) * 8 + 0.35) / 8
    out = im + s[..., None] * LAMP * (0.55 + 0.45 * im / 255.0)
    g = np.hypot(XX + 0.5 - lx, (YY + 0.5 - lrow) * 1.1)
    air = np.floor(np.clip(0.38 * np.exp(-(g / 2.0) ** 2), 0, 1) * 8) / 8 * (g > 0.9)
    return np.clip(out + air[..., None] * LAMP * 0.8, 0, 255)


# ---- the plan of each version

STARS_ART = [(34, 3, 8.2), (50, 1, 7.4), (44, 3, 8.6), (54, 16, 7.6), (39, 22, 7.2), (58, 8, 7.4), (47, 14, 7.2), (29, 13, 7.4), (62, 23, 7.2)]
STARS_FACE = [(3, 4, 8.4), (7, 14, 7.4), (57, 3, 8.0), (61, 14, 7.4), (56, 21, 7.2), (24, 1, 7.4), (46, 0, 7.6), (63, 32, 7.2)]

# the strata of the mounds, one set for each rank: (row from, ramp, step), from the top down
STRATA_ART = [(0, 'nm_bisti_clay', 5.2), (30, 'nm_bisti_cream', 5.6), (32, 'nm_bisti_clay', 5.0), (34, 'nm_bisti_umber', 4.4), (35, 'nm_bisti_cream', 5.8), (37, 'nm_bisti_clay', 5.4),
              (39, 'nm_bisti_umber', 4.2), (40, 'nm_bisti_clay', 5.0), (42, 'nm_bisti_cream', 5.4)]
STRATA_FACE = [(0, 'nm_bisti_clay', 5.2), (39, 'nm_bisti_cream', 5.6), (41, 'nm_bisti_umber', 4.4), (42, 'nm_bisti_clay', 5.2), (44, 'nm_bisti_cream', 5.6), (46, 'nm_bisti_umber', 4.2),
               (47, 'nm_bisti_clay', 5.0)]

PLAN = {
    True: dict(
        cam=(56.0, 34),
        sky=[(0, 3.0), (16, 4.2), (34, 5.6)],
        moon=(12.5, 21.5, 10.5),
        rise=dict(line=[(0, 33), (10, 32.4), (22, 32.8), (34, 31.6), (44, 31.2), (52, 32.2), (64, 31.8)], foot=36),
        hoodoos=[dict(x=34, base=32, height=3, width=2, cap=(4, 1, 0)), dict(x=44, base=32, height=6, width=4, cap=(7, -1, 1)), dict(x=56, base=31, height=3, width=3, cap=(5, 0, 1))],
        mounds=[dict(xp=4, top=29.5, hw=(14, 16), foot=43, seed=1),
                dict(xp=58, top=31.5, hw=(14, 12), foot=42, seed=2),
                dict(xp=27, top=34.5, hw=(10, 12), foot=42, seed=3)],
        wash=dict(centre=[(0, 45.6), (12, 45.0), (24, 44.6), (36, 44.3), (48, 43.7), (64, 43.0)], half=2.0),
        near=[(0, 47.0), (16, 47.5), (32, 47.2), (48, 46.6), (64, 46.0)],
        strata=STRATA_ART,
        stars=STARS_ART,
        # eggs: (cx, base, w, h, tilt, cracks, split, seed)
        # eggs: (cx, base, w, h, tilt, crazed, split, seed); near ones of unlike sizes and gaps
        eggs=[(13.0, 60, 16, 10, -8, True, 0, 1),
              (30.0, 62, 8, 6, 14, True, 0, 2),
              (4.5, 52, 6, 5, 0, False, 0, 3),
              (44.5, 59, 11, 8, -5, True, 2, 4),
              (60.5, 63, 9, 5, 18, False, 0, 5),
              (35.0, 55, 4, 3, -20, False, 0, 6),
              (24.0, 53.5, 6, 4, 28, False, 0, 7),
              (42.5, 47, 6, 4, 0, False, 0, 8),
              (49.0, 43, 4, 3, 0, False, 0, 9),
              (31.0, 46, 4, 3, 0, False, 0, 10),
              (53.0, 46, 5, 4, -15, False, 0, 11),
              (18.5, 47, 5, 4, 10, False, 0, 12),
              (9.0, 44, 4, 3, 0, False, 0, 13),
              (58.5, 42, 4, 3, 0, False, 0, 14),
              (24.0, 42, 4, 2, 0, False, 0, 15)],
        walker=34),
    False: dict(
        cam=(40.0, 44),
        sky=[(0, 3.0), (26, 4.2), (44, 5.6)],
        moon=(8.5, 35.5, 8.5),
        rise=dict(line=[(0, 43), (14, 42.4), (30, 42.8), (44, 41.6), (54, 41.4), (64, 42)], foot=45),
        hoodoos=[dict(x=56, base=41, height=6, width=4, cap=(7, -1, 1)), dict(x=62, base=42, height=4, width=2, cap=(4, 0, 0)), dict(x=40, base=42, height=3, width=3, cap=(5, 1, 1))],
        mounds=[dict(xp=2, top=40.5, hw=(12, 14), foot=50, seed=1),
                dict(xp=50, top=43.5, hw=(12, 12), foot=50, seed=2),
                dict(xp=26, top=44.5, hw=(9, 10), foot=50, seed=3)],
        wash=dict(centre=[(0, 53.4), (16, 52.8), (32, 52.4), (48, 52.0), (64, 51.4)], half=1.6),
        near=[(0, 55.0), (20, 55.2), (40, 54.8), (64, 54.0)],
        strata=STRATA_FACE,
        stars=STARS_FACE,
        eggs=[(11.0, 62, 12, 7, -8, True, 0, 1),
              (25.0, 63, 6, 4, 14, False, 0, 2),
              (44.5, 62, 9, 6, -5, True, 2, 4),
              (58.5, 63, 7, 4, 18, False, 0, 5),
              (34.0, 59, 4, 3, -20, False, 0, 6),
              (3.5, 58, 5, 4, 0, False, 0, 3),
              (40.5, 55, 5, 3, 0, False, 0, 8),
              (44.0, 51.5, 4, 2, 0, False, 0, 9),
              (29.0, 54.5, 4, 2, 0, False, 0, 10),
              (52.0, 54, 4, 3, -15, False, 0, 11),
              (17.0, 55, 4, 3, 10, False, 0, 12),
              (56.0, 51, 4, 2, 0, False, 0, 14)],
        walker=33),
}


def scene(art, p=0):
    """The badland at pose p: a Lit painting and the walker's lantern (column, row, depth)."""
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Lit()
    sky(T, P['sky'], ramp='nm_night')
    stars(T, P['stars'])
    mx, my, mr = P['moon']
    moon(T, mx, my, mr, N)
    far_rise(T, **P['rise'])
    for h in P['hoodoos']:
        hoodoo(T, **h)
    for m in P['mounds']:
        mound(T, cam, strata=P['strata'], **m)
    ground = slope(T, cam, P['near'])
    won, wc = wash(T, cam, **P['wash'])
    ground = ground | won
    eggs = [Egg(cam, cx, base, w, h, tilt, crazed, split, seed) for cx, base, w, h, tilt, crazed, split, seed in P['eggs']]
    eggs += [E.fallen() for E in eggs if E.split]
    for E in eggs:
        E.shadow(T, ground)
    # the walker: on the wash, its foot on the wash's middle at its column
    x, pose = walk_at(p, P['walker'])
    rows = WALKER[art][pose]
    lc, lr = LANTERN_AT[art]
    foot_col = x + 2.5
    foot = int(round(float(np.interp((foot_col % N), XX[0], wc[0]))))
    lz = cam.f * cam.eye / max(0.5, foot + 0.5 - cam.h)
    behind = [E for E in eggs if E.base <= foot]
    front = [E for E in eggs if E.base > foot]
    for E in sorted(behind, key=lambda e: e.base):
        E.paint(T)
    ink = walker_ink()
    wl = []
    for shift in (0, -N):
        xi = int(round(x)) + shift
        before = T.name.copy()
        T.sprite(rows, xi, foot, ink)
        hit = T.name != before
        T.recv[hit] = 0.0
        wl.append((xi + lc + 0.5, foot - len(rows) + 1 + lr + 0.5))
    for E in sorted(front, key=lambda e: e.base):
        E.paint(T)
    uncross(T)
    return T, cam, wl, lz


def frame_at(p, art):
    T, cam, wl, lz = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for lx, lrow in wl:
        if -6 < lx < N + 6:
            im = lantern(im, T, cam, lx, lrow, lz)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'walker')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 69)) >= 4.55
    skies = {'bisti night': [(y, pk.shade('nm_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
