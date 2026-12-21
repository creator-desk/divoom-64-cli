"""radio-telescopes: Listening. A row of huge white radio dishes turns together on a high desert plain in New Mexico at twilight, pronghorn grazing under them, the first stars; on a 64x64 LED panel.

The picture. Twilight on a wide high grass plain in New Mexico, looking north, ringed by low dark mountains. A row of large white radio dishes (each 25 m across) stands along a
track that curves gently away from us: the nearest large on the left, the next to the right, the farther two smaller as the curve bends back behind them. Each dish is a deep bowl on our own mount, a tapered white
column on a low plinth with a housing at the top, seen three-quarter: the bowl's inside in soft blue shade, its back and rim lit pale by the afterglow, the feed at the focus held on
a narrow tripod of three legs that meet at one point. The afterglow lies apricot low in the west (left), the sky deepens through violet to deep blue overhead, and the first steady stars
come out. Pronghorn graze in the grass in front of the near dishes, tan and white with dark horns, small beside the dishes' columns. No logo, no lettering, no named observatory.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Frame 0: every dish aimed low to the east-south-east, still. Then all of them tilt together,
one clean step a pose, up and round to a higher aim, hold, and tilt back as one to where they began, followed by quiet. As they start to turn, one pronghorn lifts its head and
watches, and lowers it again to graze once they are still. Stars brighten one by one over several poses each and fade back slowly, never blinking.

The face. The clock and date sit in the deep blue sky; the dishes stand below row 29, so nothing beside the clock changes; stars there are still.

Scale (a person is 1.7 m; a pronghorn 0.9 m at the shoulder). One pinhole camera per version, the eye 1.7 m up, looking level. A dish is a paraboloid 25 m across and 4.6 m
deep (focal length 8.5 m), its elevation axis 13 m up on a column 5.6 m across at the foot, on a plinth 1.8 m high; the dishes stand 40-60 m apart. Art: f = 56 px a metre at 1 m,
horizon on row 47; the nearest dish 54 m away (1.04 px a metre: the bowl 26 px across, 13 rows from the plinth's foot to the axis), the others 73, 132 and 176 m. The pronghorn
come in three sizes, 6, 5 and 4 rows to the shoulder, so they stand 8.4, 10.1 and 12.6 m away (6.7, 5.6, 4.4 px a metre), each on its distance's foot row. Face: f = 40, horizon on
row 51; the nearest dish 47 m away (0.85 px a metre: 21 px across), the pronghorn 7.2 and 9.0 m away (5 and 4 rows to the shoulder).

Ramps: the series' nm_* (see "Set by the opener of New Mexico" in the brief), and nm_dish_white (white paint at twilight: blue shade to apricot-lit white) and nm_dish_sky (the
twilight sky: deep blue overhead, violet, rose, apricot afterglow at the west horizon). Helpers: `Dish` (a dish traced per ray from its measures: bowl, column, plinth and housing,
lit by the afterglow and the sky; a pale lip round each hollow; its feed tripod drawn as lines meeting at the feed), `aim_at` (the turn), `PRONGHORN` sprites in three sizes (graze,
level, head up) and `herd`, `star_at`, `dusk_sky`, `plain` (grass and track)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'radio-telescopes'
FRAMES, SPEED = 48, 200
META = {"title": "Listening", "category": "nature",
        "description": "A row of huge white radio dishes turns together on a high desert plain in New Mexico at twilight, pronghorn grazing under them as the first stars come out. "
                       "#newmexico #pronghorn #pixelart"}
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

# ---- this design's own: the dishes' white paint at twilight, and the twilight sky with its afterglow
pk.register_ramps({
    # white paint at twilight: deep blue shade (0-2), soft blue (3-5), lilac white (6-7), white lit by the afterglow (8-10)
    'nm_dish_white': pk.make_ramp(['#181A44', '#34407C', '#6874AA', '#A8AED0', '#E6E2E6', '#FFE8D4']),
    # the twilight sky: deep blue overhead (0-2), violet blue (3-4), mauve (5-6), rose (7-8), apricot afterglow at the west horizon (9-10)
    'nm_dish_sky': pk.make_ramp(['#0E0C2C', '#1E1C52', '#363680', '#6E5494', '#D08884', '#FFC890']),
    # pronghorn at twilight: cinnamon tan, less orange than nm_pronghorn: dark brown (0-2), cinnamon (3-5), tan lit by the afterglow (6-8), pale (9-10)
    'nm_dish_pronghorn': pk.make_ramp(['#1E1418', '#46302A', '#76543C', '#A47C56', '#CAA67C', '#EAD6B8']),
})
FINE = FINE + ('nm_dish_sky', 'nm_dish_white')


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




# ---- the dishes: traced ray by ray from their measures

F_LEN, RA = 8.5, 12.5                 # focal length and rim radius (m): a deep bowl 25 m across
DEPTH = RA * RA / (4 * F_LEN)         # 4.6 m from the vertex to the rim's plane
AXIS_H, VERTEX = 13.0, 0.9            # the elevation axis 13 m up; the bowl's vertex 0.9 m in front of it
COLUMN = (2.8, 1.6, 11.0)            # the column's radius at its foot and top, and its height
PLINTH = (3.2, 1.8)                   # the plinth on the track: half its width, its height
HOUSING = (3.2, 1.6, 1.6)             # the housing round the elevation axis: half its length along the axis, height, depth
FEED = 0.85                           # the feed's radius at the focus
LEGS = (90.0, 210.0, 330.0)           # where the tripod's legs meet the rim, round the bowl from its upper edge
LIGHT = np.array([-0.88, 0.34, -0.33]) / np.linalg.norm([-0.88, 0.34, -0.33])   # toward the afterglow: low in the west-south-west, left and a little behind us
SS = 3                                # rays a pixel, each way
SHADOW = (-LIGHT[0] / np.hypot(LIGHT[0], LIGHT[2]), -LIGHT[2] / np.hypot(LIGHT[0], LIGHT[2]))   # on the ground, away from the afterglow


def aim_vec(el, az):
    """A unit vector at elevation el above the horizon and azimuth az (0 north, away from us; 90 east, to the right), in degrees."""
    e, a = np.radians(el), np.radians(az)
    return np.array([np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a)])


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def rays(cam):
    """One ray a sub-pixel from the eye, scaled so that its depth component is 1: a hit's t is its distance ahead."""
    o = (np.arange(N * SS) + 0.5) / SS
    U, V = np.meshgrid(o, o)
    return np.stack([(U - cam.cx) / cam.f, (cam.h - V) / cam.f, np.ones_like(U)], -1)


def box_hit(O, D, c, axes, half):
    """A ray's entry into an oriented box: (t, normal); t inf where it misses."""
    tmin = np.full(D.shape[:-1], -np.inf)
    tmax = np.full(D.shape[:-1], np.inf)
    nrm = np.zeros(D.shape)
    for b, h in zip(axes, half):
        o = float(np.dot(O - c, b))
        d = D @ b
        d = np.where(np.abs(d) < 1e-9, 1e-9, d)
        t1, t2 = (-h - o) / d, (h - o) / d
        near = np.minimum(t1, t2)
        upd = near > tmin
        nrm = np.where(upd[..., None], -np.sign(d)[..., None] * b, nrm)
        tmin = np.where(upd, near, tmin)
        tmax = np.minimum(tmax, np.maximum(t1, t2))
    hit = (tmax >= tmin) & (tmin > 0)
    return np.where(hit, tmin, np.inf), nrm


class Dish:
    """A dish on the track at (X, Z) in metres, its plinth set along the track's heading (degrees). aim(el, az) turns it; trace() finds what each ray meets."""

    def __init__(self, X, Z, heading=0.0):
        self.X, self.Z, self.heading = X, Z, heading
        self.aim(*AIM_A)

    def aim(self, el, az):
        a = aim_vec(el, az)
        e1 = unit(np.cross(a, [0.0, 1.0, 0.0]))       # the elevation axis, level
        e2 = np.cross(e1, a)
        if e2[1] < 0:
            e1, e2 = -e1, -e2
        self.a, self.e1, self.e2 = a, e1, e2
        self.E = np.array([self.X, AXIS_H, self.Z])
        self.V = self.E + VERTEX * a
        self.focus = self.V + F_LEN * a
        self.rim = [self.V + DEPTH * a + RA * (np.cos(np.radians(p)) * e1 + np.sin(np.radians(p)) * e2) for p in LEGS]

    def trace(self, O, D):
        """(t, ramp index 0 white / 1 steel, step, inside: the ray meets the bowl's hollow, the step its rim would take there) for every ray."""
        best = np.full(D.shape[:-1], np.inf)
        mat = np.zeros(D.shape[:-1], int)
        step = np.zeros(D.shape[:-1])
        hol = np.zeros(D.shape[:-1], bool)
        lip = np.zeros(D.shape[:-1])

        def take(t, m, s, h=False, rs=0.0):
            nonlocal best, mat, step, hol, lip
            w = t < best
            best, mat, step = np.where(w, t, best), np.where(w, m, mat), np.where(w, s, step)
            hol, lip = np.where(w, h, hol), np.where(w, rs, lip)

        sky_of = lambda n: 0.5 + 0.5 * n[..., 1]
        sun_of = lambda n: np.clip(n @ LIGHT, 0, 1)
        # the bowl: (u, v, w) on (e1, e2, a) from the vertex, u^2 + v^2 = 4 F w, u^2 + v^2 <= RA^2
        a, e1, e2 = self.a, self.e1, self.e2
        q = O - self.V
        ou, ov, oa = q @ e1, q @ e2, q @ a
        du, dv, da = D @ e1, D @ e2, D @ a
        A = du * du + dv * dv
        B = 2 * (ou * du + ov * dv - 2 * F_LEN * da)
        C = ou * ou + ov * ov - 4 * F_LEN * oa
        disc = B * B - 4 * A * C
        sq = np.sqrt(np.maximum(disc, 0))
        tb = np.full(A.shape, np.inf)
        for t in ((-B + sq) / (2 * A), (-B - sq) / (2 * A)):
            r2 = (ou + t * du) ** 2 + (ov + t * dv) ** 2
            ok = (disc >= 0) & (t > 0) & (r2 <= RA * RA)
            tb = np.where(ok & (t < tb), t, tb)
        u = ou + np.where(np.isfinite(tb), tb, 0) * du
        v = ov + np.where(np.isfinite(tb), tb, 0) * dv
        n_in = unit(-u[..., None] * e1 - v[..., None] * e2 + 2 * F_LEN * a)
        inside = (D * n_in).sum(-1) < 0
        n_out = -n_in
        r = np.sqrt(u * u + v * v)
        radial = unit(u[..., None] * e1 + v[..., None] * e2)
        hollow = 0.55 + 0.45 * np.clip(r / RA, 0, 1)            # the bottom of the bowl sees less of the sky
        s_in = 1.6 + 2.6 * sky_of(n_in) * hollow + 3.6 * sun_of(n_in) * hollow
        s_out = 2.6 + 1.6 * sky_of(n_out) + 5.4 * sun_of(n_out)
        s = np.where(inside, s_in, s_out)
        rs = 6.0 + 3.0 * sun_of(radial) + 0.8 * np.clip(radial[..., 1], 0, 1)
        s = np.where(r > RA - 0.75, np.maximum(s, rs), s)
        take(tb, 0, s, inside, rs)
        # the feed at the focus
        qf = O - self.focus
        bq = D @ qf
        cq = qf @ qf - FEED * FEED
        dd = (D * D).sum(-1)
        df = bq * bq - dd * cq
        tf = np.where(df >= 0, (-bq - np.sqrt(np.maximum(df, 0))) / dd, np.inf)
        tf = np.where(tf > 0, tf, np.inf)
        pf = O + np.where(np.isfinite(tf), tf, 0)[..., None] * D
        nf = unit(pf - self.focus)
        take(tf, 0, 5.0 + 1.2 * sky_of(nf) + 3.0 * sun_of(nf))
        # the housing round the elevation axis, set to the dish's azimuth
        hz = unit(np.array([a[0], 0.0, a[2]]))
        th, nh = box_hit(O, D, self.E, (self.e1, np.array([0.0, 1.0, 0.0]), hz), HOUSING)
        take(th, 0, 2.6 + 1.0 * sky_of(nh) + 4.6 * sun_of(nh))
        # the column, a cone from the plinth to the housing
        r0, r1, hc = COLUMN
        k = (r1 - r0) / hc
        qx, qz = O[0] - self.X, O[2] - self.Z
        ry0, kd = r0 + k * O[1], k * D[..., 1]
        A = D[..., 0] ** 2 + D[..., 2] ** 2 - kd * kd
        B = 2 * (qx * D[..., 0] + qz * D[..., 2] - ry0 * kd)
        C = qx * qx + qz * qz - ry0 * ry0
        disc = B * B - 4 * A * C
        tc = (-B - np.sqrt(np.maximum(disc, 0))) / (2 * A)
        y = O[1] + tc * D[..., 1]
        tc = np.where((disc >= 0) & (tc > 0) & (y >= PLINTH[1]) & (y <= hc), tc, np.inf)
        pc = O + np.where(np.isfinite(tc), tc, 0)[..., None] * D
        nc = unit(np.stack([pc[..., 0] - self.X, np.zeros(tc.shape), pc[..., 2] - self.Z], -1))
        take(tc, 0, 2.4 + 0.5 + 4.8 * sun_of(nc))
        # the plinth on the track
        hd = np.radians(self.heading)
        ax = (np.array([np.cos(hd), 0.0, -np.sin(hd)]), np.array([0.0, 1.0, 0.0]), np.array([np.sin(hd), 0.0, np.cos(hd)]))
        tp, npl = box_hit(O, D, np.array([self.X, PLINTH[1] / 2, self.Z]), ax, (PLINTH[0], PLINTH[1] / 2, PLINTH[0]))
        take(tp, 1, 1.4 + 0.8 * sky_of(npl) + 2.4 * sun_of(npl))
        # a little of the sky's haze with distance
        haze = np.clip((best - 60) / 600, 0, 0.3)
        return best, mat, step + (4.6 - step) * haze, hol, lip + (4.6 - lip) * haze


DISH_RAMPS = ('nm_dish_white', 'nm_steel')


def dishes(T, cam, row, el, az):
    """Lay the row of dishes, all at one aim, far to near, each pixel what most of its rays meet; then the feed tripods as lines. Returns the depth of each pixel (inf: sky or ground)."""
    D = rays(cam)
    O = np.array([0.0, cam.eye, 0.0])
    best = np.full(D.shape[:-1], np.inf)
    mat = np.zeros(D.shape[:-1], int)
    step = np.zeros(D.shape[:-1])
    hol = np.zeros(D.shape[:-1], bool)
    lip = np.zeros(D.shape[:-1])
    who = np.full(D.shape[:-1], -1)
    for k, d in enumerate(row):
        d.aim(el, az)
        t, m, s, h, rs = d.trace(O, D)
        w = t < best
        best, mat, step = np.where(w, t, best), np.where(w, m, mat), np.where(w, s, step)
        hol, lip, who = np.where(w, h, hol), np.where(w, rs, lip), np.where(w, k, who)
    hit = np.isfinite(best).reshape(N, SS, N, SS)
    cover = hit.sum((1, 3))
    m4 = mat.reshape(N, SS, N, SS)
    s4 = step.reshape(N, SS, N, SS)
    b4 = np.where(np.isfinite(best), best, 1e9).reshape(N, SS, N, SS)
    on = cover * 2 > SS * SS
    depth = np.where(on, b4.min((1, 3)), np.inf)
    for i, name in enumerate(DISH_RAMPS):
        n_i = (hit & (m4 == i)).sum((1, 3))
        mean = np.where(n_i > 0, (s4 * (hit & (m4 == i))).sum((1, 3)) / np.maximum(n_i, 1), 0)
        mine = on & (n_i * 2 >= cover) & ((i == 0) | (n_i * 2 > cover))
        T.put(mine, name, whole(mean, 2))
    # the rim: a pale lip all round each bowl's hollow, where the hollow meets anything else (the sky, its own back, another dish)
    h4 = (hol & np.isfinite(best)).reshape(N, SS, N, SS)
    hollow = on & (h4.sum((1, 3)) * 2 > cover)
    w4 = who.reshape(N, SS, N, SS)
    owner = np.array([[np.bincount(w4[y, :, x, :].ravel() + 1, minlength=len(row) + 1).argmax() - 1 for x in range(N)] for y in range(N)])
    l4 = lip.reshape(N, SS, N, SS)
    lipm = np.where(h4.sum((1, 3)) > 0, (l4 * h4).sum((1, 3)) / np.maximum(h4.sum((1, 3)), 1), 0)
    pad_h, pad_o = np.pad(hollow, 1), np.pad(owner, 1, constant_values=-1)
    edge = np.zeros((N, N), bool)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nh = pad_h[1 + dy:N + 1 + dy, 1 + dx:N + 1 + dx]
        no = pad_o[1 + dy:N + 1 + dy, 1 + dx:N + 1 + dx]
        edge |= hollow & (~nh | (no != owner))
    T.put(edge, 'nm_dish_white', whole(np.maximum(lipm, T.step), 2))
    # the tripods: three legs from the rim to the feed, each one pixel wide, a little paler than the bowl behind them; then the feed, one pale block at the focus
    for d in sorted(row, key=lambda d: -d.Z):
        fx, fy = cam.col(d.focus[0], d.focus[2]), cam.row(d.focus[1], d.focus[2])
        for p in d.rim:
            px, py = cam.col(p[0], p[2]), cam.row(p[1], p[2])
            n = int(max(abs(fx - px), abs(fy - py)) * 1.5) + 2
            for i in range(n):
                q = i / (n - 1)
                x, y = px + (fx - px) * q - 0.5, py + (fy - py) * q - 0.5
                z = p[2] + (d.focus[2] - p[2]) * q
                xi, yi = int(round(x)), int(round(y))
                if 0 <= xi < N and 0 <= yi < N and z < depth[yi, xi] + 3.0:
                    under = T.step[yi, xi] if T.name[yi, xi] == T.index('nm_dish_white') else LEG_STEP - 1.4
                    T.dot(xi, yi, 'nm_dish_white', float(np.clip(under + (0.8 if T.name[yi, xi] == T.index('nm_dish_white') else 1.4), 4.0, 7.0)))
                    depth[yi, xi] = min(depth[yi, xi], z)
        big = cam.f / d.focus[2] * 2 * FEED >= 1.6
        x0, y0 = int(round(fx - (1.0 if big else 0.5))), int(round(fy - (1.0 if big else 0.5)))
        for dx in range(2 if big else 1):
            for dy in range(2 if big else 1):
                if 0 <= x0 + dx < N and 0 <= y0 + dy < N:
                    T.dot(x0 + dx, y0 + dy, 'nm_dish_white', FEED_STEP - 1.0 * dy - 0.5 * dx)
                    depth[y0 + dy, x0 + dx] = min(depth[y0 + dy, x0 + dx], d.focus[2])
    return depth


LEG_STEP = 6.5
FEED_STEP = 8.0


# ---- the turn: every dish at one aim, stepping from one to the other and back

AIM_A, AIM_B = (36.0, 113.0), (50.0, 119.0)
TURN = (6, 8, 4, 8)                 # poses held at A, turning, held at B, turning back; the rest held at A


def aim_at(p):
    """(elevation, azimuth) at pose p: one clean step a pose."""
    h0, tu, hb, tb = TURN
    if p < h0:
        f = 0.0
    elif p < h0 + tu:
        f = (p - h0 + 1) / tu
    elif p < h0 + tu + hb:
        f = 1.0
    elif p < h0 + tu + hb + tb:
        f = 1.0 - (p - h0 - tu - hb + 1) / tb
    else:
        f = 0.0
    return tuple(a + (b - a) * f for a, b in zip(AIM_A, AIM_B))


# ---- sky, mountains and the plain

def dusk_sky(T, cam, stops, west):
    """The twilight sky on nm_dish_sky from (row, step) stops, lifted toward the apricot afterglow low in the west: west = (column, reach across, rise up, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    gx, rx, ry, up = west
    s = s + up * np.exp(-((XX - gx) / rx) ** 2) * np.exp(-np.clip(cam.h - YY, 0, None) / ry)
    T.put(YY < N, 'nm_dish_sky', whole(np.clip(s, 0, 10), 4))


def _to_line(gx, gz, pts):
    """Each ground point's distance (m) to a polyline of (x, z) points."""
    dist = np.full(gx.shape, np.inf)
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        vx, vz = x1 - x0, z1 - z0
        tt = np.clip(((gx - x0) * vx + (gz - z0) * vz) / (vx * vx + vz * vz), 0, 1)
        dist = np.minimum(dist, np.hypot(gx - x0 - tt * vx, gz - z0 - tt * vz))
    return dist


def plain(T, cam, track, road, bases, seed=11):
    """The high-desert grass plain from the horizon down: olive-brown near us in the dusk, gold-tan farther off where the grass catches the afterglow, warmest toward the west, its
    texture and darker tufts laid on the ground in perspective (large near, fine far, gone at the horizon), each tuft's top lit gold. The track (x, z points) a band of gravel under the
    dishes; road: a faint dirt track of two ruts running out to them; bases: each dish's (x, z), with a dark patch round its plinth and the column's long soft shadow laid away from
    the afterglow. Returns the mask."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e4)
    far = np.clip(np.log(zz / 7.0) / np.log(30.0), 0, 1)
    base = 2.2 + 1.6 * far + 1.0 * far * np.exp(-((XX + 4) / 30) ** 2)
    near = np.clip(9.0 / zz, 0.0, 1.0)
    grain = vn(gx / 0.55, zz / 0.5, 1.0, seed) - 0.5
    swath = vn(gx / 7.0, zz / 9.0, 1.0, seed + 1) - 0.5
    tone = base + 0.5 * swath + 0.6 * near * grain
    tuft = (vn(gx / 0.9 + 7.3, zz / 0.75, 1.0, seed + 2) > 0.7) & (zz < 26)
    tip = np.roll(tuft, -1, 0) & ~tuft          # the pixel above a tuft is its lit top
    tone = np.where(tuft, tone - 1.1, tone)
    tone = np.where(tip & (zz < 26), tone + 0.7, tone)
    for x, z in bases:
        d = np.hypot(gx - x, zz - z)
        tone = tone - 0.9 * np.exp(-(d / 5.0) ** 2)
        sx, sz = SHADOW
        t = (gx - x) * sx + (zz - z) * sz
        side = np.abs((gx - x) * sz - (zz - z) * sx)
        tone = tone - 0.8 * (t > 0) * np.clip(1 - t / 40.0, 0, 1) * (side < 2.4)
    T.put(on, 'nm_grass', whole(tone, 4))
    bed = on & (_to_line(gx, zz, track) < 2.6)
    T.put(bed, 'nm_tan', whole(1.8 + 0.6 * np.clip(np.log(zz / 20.0), 0, 1), 2))
    rd = _to_line(gx, zz, road)
    ruts = on & (rd > 0.6) & (rd < 1.05) & (zz < 60)
    T.put(ruts, 'nm_tan', whole(2.5 + 0.6 * far + 0.4 * near * grain, 2))
    return on


# ---- the pronghorn: hand-drawn in profile, facing left (flipped for those facing right)
# T tan back, t tan in shade, W white rump and throat, w white belly in shade, h the dark face and muzzle, k a dark horn, l a leg

PRONGHORN = {
    'big': {
        'graze': ['....TTTTTt..',
                  '..TTTTTTTWW.',
                  '.TtWWWWWWW..',
                  'Tk.l.....l..',
                  'h..l.....l..',
                  '...lL....lL.',
                  '...lL....lL.'],
        'level': ['kk..........',
                  'hTTT........',
                  '..TTTTTTTTt.',
                  '..wTTTTTTWW.',
                  '...WWWWWWW..',
                  '...l....l...',
                  '...l....l...',
                  '...lL...lL..',
                  '...lL...lL..'],
        'look': ['.k..........',
                 '.kk.........',
                 'hTT.........',
                 '.wT.........',
                 '..Tt........',
                 '..TTTTTTTTt.',
                 '..wTTTTTTWW.',
                 '...WWWWWWW..',
                 '...l....l...',
                 '...l....l...',
                 '...lL...lL..',
                 '...lL...lL..'],
    },
    'mid': {
        'graze': ['...TTTTt.',
                  '.TTTTTTWW',
                  'TtwWWWWW.',
                  'h..l...l.',
                  '...l...l.',
                  '...lL..lL'],
        'level': ['kk.......',
                  'hTTTTTTt.',
                  '..wWWWWW.',
                  '...l...l.',
                  '...l...l.',
                  '...lL..lL'],
        'look': ['.k.......',
                 'hT.......',
                 '.wT......',
                 '..TTTTTt.',
                 '..wWWWWW.',
                 '...l...l.',
                 '...l...l.',
                 '...lL..lL'],
        'walk': ['.k.......',
                 'hT.......',
                 '.wT......',
                 '..TTTTTt.',
                 '..wWWWWW.',
                 '...l...l.',
                 '..l.L.l.L',
                 '.l..L.l.L'],
    },
    'small': {
        'graze': ['...TTTW.',
                  '.TTTTTW.',
                  'TwWWWW..',
                  'h..l..l.',
                  '...lL.lL'],
        'look': ['.k......',
                 'hT......',
                 '.wT.....',
                 '..TTTTW.',
                 '..wWWW..',
                 '...l..l.',
                 '...lL.lL'],
        'level': ['kk......',
                  'hTTTTTW.',
                  '..wWWW..',
                  '...l..l.',
                  '...lL.lL'],
        'walk': ['.k......',
                 'hT......',
                 '.wT.....',
                 '..TTTTW.',
                 '..wWWW..',
                 '..l.L.l.',
                 '.l..L.lL'],
    },
    'far': {
        'graze': ['..TTTW',
                  '.TWWW.',
                  'T.l.l.'],
        'look': ['k.....',
                 'hT....',
                 '.TTTW.',
                 '.l.l..'],
    },
}
SHOULDER = {'big': 7, 'mid': 5, 'small': 4, 'far': 3}   # rows from the hooves to the top of the back in each size: a pronghorn is 0.9 m at the shoulder, so each size stands at its own distance
# lit from the afterglow at their west side: cinnamon tan back, white belly, lower flank, rump and throat band, black horns and muzzle
HIDE = dict(T=('nm_dish_pronghorn', 5.6), t=('nm_dish_pronghorn', 4.6), W=('nm_dish_white', 9.4), w=('nm_dish_white', 8.2), h=('nm_steel', 0.4), k=('nm_steel', 0.0),
            l=('nm_dish_pronghorn', 5.0), L=('nm_dish_pronghorn', 3.8))
LOOK = (7, 9, 19, 21)               # the looker: head level at 7, up 9-18, level at 19-20, grazing again from 21


def head_at(p, does):
    """The pose of a pronghorn that does 'graze', 'alert' (stands watching), 'walk' (in mid-stride) or 'lift' (grazes, lifts its head as the dishes turn, grazes again)."""
    if does != 'lift':
        return {'graze': 'graze', 'alert': 'look', 'walk': 'walk'}[does]
    a, b, c, d = LOOK
    return 'level' if a <= p < b or c <= p < d else 'look' if b <= p < c else 'graze'


def herd(T, cam, band, p):
    """Each pronghorn (size, x of the sprite's left, faces right, what it does) at the distance its size gives (0.9 m at the shoulder), on that distance's foot row, farthest first."""
    for size, x, right, does in sorted(band, key=lambda b: SHOULDER[b[0]]):
        z = cam.f * 0.9 / SHOULDER[size]
        rows = PRONGHORN[size][head_at(p, does)]
        foot = int(round(cam.row(0.0, z) - 0.5))
        T.sprite(rows, x, foot, HIDE, flip=right)


# ---- stars: steady single pixels, some coming out over several poses and fading slowly back

def star_at(q):
    """A star's light q poses after it starts to come out: up over 5 poses, held 9, fading over 12, then out for 6."""
    q %= BEATS
    if q < 5:
        return (q + 1) / 5
    if q < 14:
        return 1.0
    if q < 26:
        return 1.0 - (q - 13) / 13
    return 0.0


def sky_stars(T, spots, p):
    """spots: (x, row, brightest step on nm_night, first pose or None for a star that stays)."""
    for x, y, top, start in spots:
        b = 1.0 if start is None else star_at(p - start)
        if b > 0:
            T.dot(x, y, 'nm_night', 4.6 + (top - 4.6) * b)


# ---- the plan of each version

def row_of(spots):
    return [Dish(x, z, h) for x, z, h in spots]


PLAN = {
    True: dict(
        cam=(56.0, 47),
        sky=[(0, 1.2), (18, 2.6), (35, 4.0), (47, 5.2)],
        west=(-6, 34, 9, 6.6),
        ridges=[dict(line=[(0, 44.0), (5, 43.2), (11, 44.0), (17, 44.6), (24, 45.6), (30, 46.2), (40, 46.4), (48, 45.6), (55, 44.8), (60, 45.4), (64, 45.0)], foot=47, step=2.0,
                     base_lift=0.6, spurs=[(50, 45.4, 3, 0.6)], seed=5),
                dict(line=[(0, 43.0), (3, 42.2), (8, 43.4), (13, 44.8), (18, 46.0), (22, 47.0), (64, 47.0)], foot=47, step=1.0, base_lift=0.4, seed=9)],
        dishes=[(-18.0, 54.0, 62.0), (17.0, 73.0, 20.0), (8.0, 132.0, -30.0), (-18.0, 176.0, -40.0)],
        road=[(2.0, 2.0), (-1.0, 14.0), (-7.0, 30.0), (-14.0, 47.0), (-18.0, 54.0)],
        track=[(-60.0, 48.0), (-18.0, 54.0), (17.0, 73.0), (24.0, 100.0), (8.0, 132.0), (-18.0, 176.0), (-50.0, 230.0)],
        stars=[(40, 3, 8.6, None), (55, 9, 8.0, 2), (61, 2, 8.8, None), (46, 14, 7.4, 10), (29, 6, 7.6, 18), (60, 18, 7.4, 24), (33, 13, 7.2, 6), (23, 19, 7.0, 15)],
        band=[('big', 1, True, 'graze'), ('mid', 23, False, 'lift'), ('small', 33, True, 'alert'), ('mid', 49, False, 'walk'), ('far', 14, False, 'graze'), ('far', 43, True, 'alert')]),
    False: dict(
        cam=(40.0, 51),
        sky=[(0, 1.2), (20, 2.5), (38, 3.9), (51, 5.1)],
        west=(-6, 30, 8, 6.6),
        ridges=[dict(line=[(0, 48.6), (6, 48.0), (12, 48.8), (20, 49.6), (30, 50.4), (40, 50.4), (48, 49.6), (56, 49.0), (64, 49.6)], foot=51, step=2.0, base_lift=0.6, seed=5),
                dict(line=[(0, 47.6), (4, 47.0), (9, 48.2), (14, 49.6), (18, 51.0), (64, 51.0)], foot=51, step=1.0, base_lift=0.4, seed=9)],
        dishes=[(-16.0, 47.0, 62.0), (15.0, 62.0, 20.0), (6.0, 108.0, -30.0), (-15.0, 142.0, -40.0)],
        road=[(3.0, 2.0), (0.0, 12.0), (-6.0, 27.0), (-13.0, 41.0), (-16.0, 47.0)],
        track=[(-60.0, 40.0), (-16.0, 47.0), (15.0, 62.0), (20.0, 84.0), (6.0, 108.0), (-15.0, 142.0), (-45.0, 190.0)],
        stars=[(4, 3, 8.6, None), (60, 5, 8.4, None), (14, 1, 7.6, None), (50, 2, 7.6, None), (6, 22, 7.4, 4), (59, 17, 7.6, 12), (3, 12, 7.2, 20), (36, 33, 7.0, 8),
               (24, 31, 7.0, 26)],
        band=[('mid', 4, True, 'graze'), ('small', 26, False, 'lift'), ('small', 45, True, 'walk'), ('far', 15, False, 'graze'), ('far', 36, False, 'alert')]),
}


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'], cx=32.0)
    T = Tones()
    dusk_sky(T, cam, P['sky'], P['west'])
    sky_stars(T, P['stars'], p)
    for r in P['ridges']:
        ridge(T, **r)
    plain(T, cam, P['track'], P['road'], [(x, z) for x, z, _ in P['dishes']])
    el, az = aim_at(p)
    dishes(T, cam, row_of(P['dishes']), el, az)
    herd(T, cam, P['band'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dishes')


def face_sky_stops():
    """The face's sky behind the clock and date, at the column where the afterglow reaches highest inside the text's box (x 18)."""
    P = PLAN[False]
    cam = Camera(*P['cam'], cx=32.0)
    gx, rx, ry, up = P['west']
    out = []
    for y in range(0, 28):
        s = np.interp(y, [r for r, _ in P['sky']], [v for _, v in P['sky']]) + up * np.exp(-((18 - gx) / rx) ** 2) * np.exp(-max(cam.h - y, 0) / ry)
        out.append((y, pk.shade('nm_dish_sky', round(float(np.clip(s, 0, 10)) * 4) / 40)))
    return out


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT_LIGHT for _, c in face_sky_stops()) >= 4.55
    skies = {'twilight plain': face_sky_stops()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
