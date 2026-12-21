"""balloon-glow: tethered hot air balloons stand on a field at dusk in Albuquerque and light up one after another, burners flaring, families between them; New Mexico, the opener, on a 64x64 LED panel.

The picture. Dusk turning to early night on a wide field in Albuquerque, looking east. Six hot air balloons stand inflated on the dark grass in rows at different depths, of unlike sizes, each with its
basket on the ground, its burner under the envelope's mouth and a few small crew beside it. Their envelopes carry our own plain geometric patterns: bands, a chevron band, checks and panels.
Behind them the Sandia Mountains lie along the east horizon as a long dark violet silhouette, under a sky that deepens from turquoise over the crest to deep violet overhead, with a few steady stars.
Families stand small on the field between the balloons, seen from behind, a child on a parent's shoulders.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). In turn, each balloon's burner flares: a flame rises into the mouth over a few poses, and the envelope lights from
inside, its colours warming and brightening over five poses, holding, and fading slowly over eight, while the grass round its basket warms with it. Then the next balloon fires. Frame 0: the
nearest, largest balloon at its brightest, its neighbour still fading. A short quiet with only the last glow fading comes before the first balloon fires again.

The face. The sky holds the clock; the central balloon stands below row 28, and two near balloons rise only at the panel's edges, so nothing beside the clock changes.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up, looking level, so every adult's head stands on the horizon. A balloon is 14-25 m from basket to crown, its envelope
0.48 as wide each side as it is tall above the mouth; the mouth 4.4 m up, the burner 2.6-2.9 m, the basket 1.15 m high and 1.3 m wide. Art: f = 56 px a metre at 1 m, horizon on row 46; the nearest
balloon 28 m away at 2.0 px a metre (40 rows from basket to crown), crew beside it 3-4 rows, the near family 11.5 m away at 4.9 px a metre (an adult 8 rows, the child on the shoulders to 11). Face:
f = 40, horizon on row 55; the central balloon 32 m away at 1.25 px a metre (26 rows), the family 9 m away (an adult 7 rows).

Ramps (nm_*) set here for the series; see "Set by the opener of New Mexico" in the brief. Helpers in the picture: `sky`, `stars`, `ridge` (a far range's silhouette with spurs), `field` (dark grass
in perspective with glow pools), `Balloon` (an envelope traced as a surface of revolution from its measures, with gores, patterns, its dusk light and its glow from inside; skirt, cables, burner,
flame and basket), `crew`, `family` (hand-drawn people seen from behind). Helpers tested in still scenes only, for the series: `lamp`, `dune`, `adobe_wall`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'balloon-glow'
FRAMES, SPEED = 48, 200
META = {"title": "Balloon Glow", "category": "creative",
        "description": "Tethered hot air balloons stand on a field at dusk in Albuquerque under the dark Sandia Mountains and light up one after another, burners flaring, families watching between them. "
                       "#newmexico #balloons #pixelart"}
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


def field(T, cam, pools, seed=21):
    """The dark field from the horizon down: grass in perspective, a little lighter far off where it takes the sky, dark near us, with faint mown swaths along the depth. pools: (x, z, reach, light)
    each balloon's glow on the grass round its basket. Returns the mask."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e4)
    base = 1.0 + 0.7 * np.clip(np.log(zz / 8.0) / np.log(20.0), 0, 1)
    swath = vn(gx / 3.0, np.log(np.maximum(zz, 1)) * 6, 1.0, seed)
    tone = base + 0.35 * (swath - 0.5)
    for x, z, reach, light in pools:
        d = np.hypot(gx - x, (zz - z) * 0.8)
        tone = tone + light * 2.6 * np.exp(-(d / reach) ** 2)
    T.put(on, 'nm_grass', whole(tone, 4))
    return on


# ---- the balloon

def profile(t, R, rm, teq=0.6):
    """The envelope's radius at height t (0 at the mouth, 1 at the crown): a long convex taper from the mouth up to the widest girth at teq, then a rounded, slightly flattened crown."""
    u = np.clip(t / teq, 0, 1)
    lo = rm + (R - rm) * (1 - (1 - u) ** 1.9)
    v = np.clip((t - teq) / (1 - teq), 0, 1)
    hi = R * np.clip(1 - v ** 2.3, 0, 1) ** (1 / 2.3)
    return np.where(t < teq, lo, hi)


MOUTH, BURNER, BASKET = 4.4, (2.6, 2.95), (1.15, 0.65)


class Balloon:
    """A balloon standing on its basket: sx the column of its axis, z its distance (m), H its height from the grass to the crown (m), its pattern and colours, gores round it and a turn of
    the pattern. Painted from its measures: each pixel inside the envelope knows its height t and its turn round the axis, so bands, chevrons, checks and panels wrap round it, foreshortened at
    the limbs; seams between gores show dark only where a gore is wide enough."""

    def __init__(self, cam, sx, z, H, pattern, cols, gores=16, turn=0.0, R=0.48, seams=True, lit=8.0):
        self.cam, self.sx, self.z, self.H = cam, sx, z, H
        self.pattern, self.cols, self.gores, self.turn, self.seams, self.lit = pattern, cols, gores, turn, seams, lit
        self.x = (sx - cam.cx) * z / cam.f
        self.E = H - MOUTH
        self.R, self.rm = R * self.E, 1.55 + 0.03 * self.E
        self.per = cam.f / z

    def env_mask(self):
        cam = self.cam
        Y = cam.eye + (cam.h - (YY + 0.5)) / self.per
        t = (Y - MOUTH) / self.E
        u = (XX + 0.5 - self.sx) / self.per
        r = profile(np.clip(t, 0, 1), self.R, self.rm)
        on = (t >= 0) & (t <= 1) & (np.abs(u) < r)
        s = np.clip(u / np.maximum(r, 1e-6), -1, 1)
        return on, t, s

    def fabric(self, t, s):
        """Each pixel's (ramp index, its own lift) from the pattern."""
        az = np.arcsin(s) + self.turn
        g = az / (2 * np.pi) * self.gores
        gi = np.floor(g).astype(int)
        cols, pat = self.cols, self.pattern
        k = np.zeros(t.shape, int)
        if pat == 'bands':
            # cols: [(ramp, from_t)...] bottom up
            for i, (_, t0) in enumerate(cols):
                k = np.where(t >= t0, i, k)
        elif pat == 'chevron':
            # two colours above and below a zigzag band; cols: [low, band, high, crown], band from a to b
            a, b = self.band
            zig = 0.055 * np.abs(((g % 2) - 1.0))
            k = np.where(t < a + zig, 0, np.where(t < b + zig, 1, 2))
            k = np.where(t > 0.86, 3, k)
        elif pat == 'checks':
            a, b, rows = self.band
            row = np.floor((t - a) / (b - a) * rows).astype(int)
            inband = (t >= a) & (t < b)
            k = np.where(inband, 1 + (gi + row) % 2, 0)
            k = np.where(t >= b, 3, k)
        elif pat == 'panels':
            k = gi % len(cols)
        return k, g

    def paint(self, T, glow, flame):
        """Lay the envelope, skirt, cables, burner, flame and basket. glow 0..1 lights the fabric from inside; flame 0..1 its burner's flame."""
        cam, per = self.cam, self.per
        on, t, s = self.env_mask()
        k, g = self.fabric(t, s)
        face = np.sqrt(np.clip(1 - s * s, 0, 1))
        # at dusk: soft light from the afterglow behind us on the front, the limbs dark, the crown taking a little sky
        dim = 1.5 + 1.1 * face + 0.4 * np.clip(t - 0.6, 0, 1)
        # from inside: brightest low in the middle, where the flame's light comes through, softer toward the crown and at the limbs
        inner = (0.62 + 0.38 * face) * (1.0 - 0.45 * np.clip((t - 0.35) / 0.65, 0, 1)) * (0.8 + 0.2 * np.clip(t / 0.2, 0, 1))
        step = dim + glow * inner * (self.lit - dim)
        if self.seams:
            # a seam is the column where the gore changes, one pixel wide and unbroken, only where a gore is at least 3 px wide on the panel
            gi = np.floor(g)
            change = (gi != np.roll(gi, 1, 1)) & on & np.roll(on, 1, 1)
            gw = per * self.R * 2 * np.pi / self.gores * face
            seam = change & (gw >= 3.2) & (t > 0.12) & (t < 0.8)
            step = step - seam * (0.5 + 1.0 * glow)
        names = [c[0] if isinstance(c, tuple) else c for c in self.cols]
        for i, nm in enumerate(names):
            here = on & (k == i)
            T.put(here, nm, whole(step, 2))
        self.on = on
        # the skirt: a short drum of fabric under the mouth, in the lowest colour, lit by the flame from inside
        y0, y1 = cam.row(MOUTH, self.z), cam.row(MOUTH - 0.9, self.z)
        rs = self.rm * per
        sk = (YY + 0.5 >= y0) & (YY + 0.5 < y1 + 0.01) & (np.abs(XX + 0.5 - self.sx) < rs * 0.92)
        T.put(sk, names[0], whole(1.2 + 0.6 * face_col(self.sx, rs) + glow * 4.0 + flame * 1.0, 2))
        # cables from the skirt's edge to the burner frame, the frame's uprights to the basket's corners
        fb = cam.row(BURNER[1], self.z)
        bw = BASKET[1] * per
        for side in (-1, 1):
            for x0, ya, x1, yb in ((self.sx + side * rs * 0.8, y1, self.sx + side * max(0.6, bw * 0.8), fb),
                                   (self.sx + side * max(0.6, bw * 0.8), fb, self.sx + side * bw * 0.95, cam.row(BASKET[0], self.z))):
                n = int(max(2, abs(yb - ya) * 2 + 2))
                for i in range(n):
                    q = i / (n - 1)
                    T.dot(x0 + (x1 - x0) * q - 0.5, ya + (yb - ya) * q - 0.5, 'nm_steel', 1.2 + 1.6 * glow)
        # the burner: a small dark block on the frame
        by0, by1 = cam.row(BURNER[1], self.z), cam.row(BURNER[0], self.z)
        bur = (YY + 0.5 >= by0) & (YY + 0.5 <= by1 + 0.6) & (np.abs(XX + 0.5 - self.sx) <= max(0.6, 0.35 * per))
        T.put(bur, 'nm_steel', 1.6 + 2.0 * glow)
        # the basket on the grass
        top, foot = cam.row(BASKET[0], self.z), cam.row(0.0, self.z)
        bk = (YY + 0.5 >= top) & (YY + 0.5 <= foot + 0.5) & (np.abs(XX + 0.5 - self.sx) <= bw)
        T.put(bk, 'nm_wicker', whole(1.6 + 2.6 * glow + 1.0 * (YY + 0.5 < top + 1), 2))
        # the flame, rising from the burner into the mouth
        if flame > 0.05:
            reach = (by0 - y0) * flame + 0.6
            fl = (YY + 0.5 < by0 + 0.3) & (YY + 0.5 > by0 - reach) & (np.abs(XX + 0.5 - self.sx) <= max(0.5, 0.28 * per))
            hgt = np.clip((by0 - (YY + 0.5)) / max(reach, 0.5), 0, 1)
            T.put(fl, 'nm_flame', whole(3.6 + 5.4 * flame - 3.0 * hgt, 2))
        self.basket = (self.sx, foot)


def face_col(sx, rs):
    return np.sqrt(np.clip(1 - ((XX + 0.5 - sx) / max(rs, 0.5)) ** 2, 0, 1))


# ---- the story: each balloon's burner and glow, in turn

RISE, HOLD, FADE = 5, 2, 7


def glow_at(q):
    """A balloon's glow q poses after its burner first fires: rising over RISE poses, held, then fading over FADE; 0 outside."""
    if q < 0 or q >= RISE + HOLD + FADE:
        return 0.0
    if q < RISE:
        return (q + 1) / RISE
    if q < RISE + HOLD:
        return 1.0
    return 1.0 - (q - RISE - HOLD + 1) / (FADE + 1)


def flame_at(q):
    """The burner's flame: grows over two poses, roars for three, shrinks over two."""
    return {0: 0.4, 1: 0.75, 2: 1.0, 3: 1.0, 4: 1.0, 5: 0.6, 6: 0.3}.get(q, 0.0)


# ---- people

# seen from behind, facing the balloons, so no face shows: a head of hair with an ear, shoulders wider than the head. h hair, H hair's lit edge, e ear (skin), j jacket, J jacket's lit rim,
# p trousers, k shoes. The child: a hair, f hand (skin), c hoodie, C its lit rim, d jeans. Every adult's head stands on the horizon (the eye is at a person's height).
FAMILY_ART = {
    # a parent with a child on the shoulders: the child's torso hides the parent's head, its legs hang over the shoulders, one arm raised and waving
    'carry': ['.f....',
              '.Caa..',
              '.Caa..',
              '..ccC.',
              '.dccd.',
              '.dhhd.',
              '.shhs.',
              '.jjjj.',
              '.jjjj.',
              '..pp..',
              '..pp..',
              '..pp..',
              '..kk..'],
    'adult': ['.HH.',
              'ehh.',
              'jjjJ',
              'jjjj',
              'jjjj',
              '.pp.',
              '.pp.',
              '.pp.',
              '.kk.'],
    'kid': ['.aa',
            '.aa',
            'ccC',
            'ccc',
            '.dd',
            '.kk'],
    'small': ['.H.',
              'eh.',
              'jjJ',
              'jjj',
              '.p.',
              '.k.'],
}
FAMILY_FACE = {
    'carry': ['f....',
              '.Ca..',
              '.dcd.',
              '.dhd.',
              '.Jjj.',
              '.jjj.',
              '.jjj.',
              '..p..',
              '..p..',
              '..k..'],
    'adult': ['.H.',
              'eh.',
              'jjJ',
              'jjj',
              'jjj',
              '.p.',
              '.k.'],
    'kid': ['a.',
            'cC',
            'cc',
            'd.'],
    'small': ['H.',
              'jJ',
              'jj',
              'p.'],
}


def person_ink(skin, hair, cloth, trousers, rim):
    """A legend for a figure lit from in front of it (the balloons): dark on our side, a warm rim where the glow reaches round its edges. rim 0..1."""
    return dict(h=('nm_hair', hair), H=('nm_hair', hair + 1.5 + 2.0 * rim), e=('nm_skin', skin), s=('nm_skin', skin + 1.0 + 1.5 * rim),
                j=(cloth[0], cloth[1]), J=(cloth[0], cloth[1] + 1.0 + 2.5 * rim), p=(trousers, 1.2), P=(trousers, 2.2 + 1.5 * rim), k=('nm_steel', 0.6))


def child_ink(skin, hair, cloth, rim):
    return dict(a=('nm_hair', hair), f=('nm_skin', skin + 0.8 + 1.2 * rim), c=(cloth[0], cloth[1]), C=(cloth[0], cloth[1] + 1.0 + 2.5 * rim), d=('nm_denim', 1.4))


def crew(T, B, spots, glow):
    """Small crew beside a basket: (offset in metres from the basket, height in metres); one dark column of a body and a head, warmed by the glow."""
    per = B.per
    for dx, h in spots:
        x = int(round(B.sx + dx * per - 0.5))
        foot = int(round(B.cam.row(0.0, B.z) - 0.5))
        top = B.cam.row(h, B.z) - 0.5
        n = max(2, int(round(foot - top)))
        for j in range(n):
            y = foot - j
            if j == n - 1:
                T.dot(x, y, 'nm_hair', 0.8 + 2.0 * glow)
            else:
                T.dot(x, y, 'nm_steel', 0.8 + 1.8 * glow)


# ---- tested in still scenes only, for the series' other designs

def lamp(T, x, y, reach=6.0, ramp='nm_lamp'):
    """A lamp's glow at (x, y): a 2 px bright head and a warm halo lifting what lies round it along its own ramp."""
    d = np.hypot(XX - x, (YY - y) * 1.2)
    lift = whole(3.0 * np.exp(-(d / reach) ** 2), 2)
    T.step = np.where((T.step >= 0) & (d < 2.5 * reach), np.clip(T.step + lift, 0, 10), T.step)
    T.put((np.abs(XX - x) <= 0.5) & (np.abs(YY - y) <= 0.5), ramp, 9.0)


def dune(T, crest, foot, lit=7.4, shade=3.2, ramp='nm_gypsum', seed=5):
    """A dune drawn in screen space: crest (x, row) points of one smooth curving crest; below it the lit back slope on the left of the crest's high point in two soft steps, the slip face on the
    right in shade, every row down to `foot` sand, with soft level ripples on the lit side."""
    line = curve(crest, XX)
    on = (YY >= np.round(line)) & (YY <= foot)
    peak = max(crest, key=lambda q: -q[1])[0]
    side = np.clip((XX - peak) / 6.0, 0, 1)
    dd = np.clip((YY - line) / max(1.0, foot - float(np.min(line))), 0, 1)
    rip = 0.4 * (np.sin(YY * 1.9 + 1.3 * vn(XX / 4, YY, 1.0, seed) * 3) > 0.7) * (1 - side)
    T.put(on, ramp, whole(lit - 1.0 * dd - (lit - shade) * ease(side) - rip, 2))
    return on


def adobe_wall(T, x0, x1, top, foot, ramp='nm_adobe', lit=6.4, door=None, seed=7):
    """An adobe wall from column x0 to x1, its parapet's top on row `top` with soft rounded corners and a slightly wavering line, plastered in faint mottling; its shadow band under the parapet.
    door: (x, width, height) a plain board door in turquoise paint, its boards upright, an iron latch, no cross panel."""
    wav = 0.5 * (vn(XX / 3.0, 0 * XX, 1.0, seed) - 0.5)
    on = (XX >= x0) & (XX <= x1) & (YY >= np.round(top + wav + (np.minimum(XX - x0, x1 - XX) < 1.5))) & (YY <= foot)
    T.put(on, ramp, whole(lit + 0.6 * (vn(XX / 2, YY / 2, 1.0, seed + 1) - 0.5) - 1.6 * (YY < top + 2.5) * (YY > top + 1.2), 2))
    if door:
        dx, w, h = door
        d = (XX >= dx) & (XX < dx + w) & (YY > foot - h) & (YY <= foot)
        T.put(d, 'nm_turquoise', whole(5.0 - 1.2 * ((XX - dx) % 3 == 2), 2))
        T.dot(dx + w - 2, foot - h // 2, 'nm_steel', 1.0)
    return on


# ---- the plan of each version

STARS_ART = [(4, 3, 8.4), (13, 8, 7.6), (24, 2, 8.0), (58, 5, 8.8), (61, 16, 7.6), (48, 1, 7.6), (33, 6, 7.2)]
STARS_FACE = [(3, 4, 8.6), (8, 13, 7.6), (14, 1, 7.6), (50, 2, 7.8), (60, 9, 8.4), (56, 24, 7.4), (5, 26, 7.2)]

PLAN = {
    True: dict(
        cam=(56.0, 46),
        sky=[(0, 1.0), (14, 2.6), (30, 4.4), (40, 6.0), (46, 7.2)],
        ridge=dict(line=[(0, 42.5), (6, 41), (14, 39.6), (22, 38.8), (30, 38.4), (36, 38.9), (40, 38.3), (46, 39.0), (52, 40.2), (58, 42.0), (64, 43.0)], foot=46,
                   spurs=[(9, 41.5, 4, 0.6), (26, 39.5, 5, 0.7), (43, 40, 4, 0.8)]),
        stars=STARS_ART,
        # sx, z, H, pattern, colours, extra
        balloons=[
            dict(sx=11, z=110, H=20, pattern='bands', cols=[('nm_fabric_orange', 0), ('nm_fabric_gold', 0.55)], gores=12, seams=False, lit=7.5),
            dict(sx=32, z=88, H=22, pattern='bands', cols=[('nm_fabric_purple', 0), ('nm_fabric_gold', 0.68)], gores=12, seams=False, lit=7.5),
            dict(sx=21, z=60, H=24, pattern='checks', cols=[('nm_fabric_blue', 0), ('nm_fabric_gold', 0), ('nm_fabric_purple', 0), ('nm_fabric_blue', 0)], band=(0.42, 0.66, 3), gores=18, lit=7.6),
            dict(sx=62, z=52, H=20, pattern='bands', cols=[('nm_fabric_green', 0), ('nm_fabric_gold', 0.34), ('nm_fabric_teal', 0.5), ('nm_fabric_green', 0.78)], gores=16, lit=7.8),
            dict(sx=2, z=34, H=19, pattern='panels', cols=[('nm_fabric_teal', 0), ('nm_fabric_gold', 0), ('nm_fabric_purple', 0)], gores=18, turn=0.25, lit=7.6),
            dict(sx=44, z=29, H=21.5, pattern='chevron', cols=[('nm_fabric_red', 0), ('nm_fabric_gold', 0), ('nm_fabric_red', 0), ('nm_fabric_purple', 0)], band=(0.36, 0.5), gores=20, lit=8.0),
        ],
        # the order each balloon fires in (index into balloons) and its first pose
        order=[(4, 0), (0, 3), (2, 6), (1, 9), (5, 12), (3, 15)],
        start=-16,
        crew={5: [(-1.8, 1.75), (1.7, 1.6), (2.6, 1.1)], 4: [(1.6, 1.7), (-1.4, 1.65)], 2: [(-1.7, 1.7), (1.5, 1.75)], 3: [(-1.6, 1.7)], 1: [(1.6, 1.7)]},
        # people: (kind, x, foot, near balloon index, skin, hair, cloth, trousers, the child on the shoulders)
        family=[('carry', 12, 57, 2, 2.0, 0.6, ('nm_cloth_red', 2.6), 'nm_denim', dict(skin=7.0, hair=4.0, cloth=('nm_cloth_teal', 2.6))),
                ('adult', 19, 54, 2, 6.4, 2.4, ('nm_cloth_plum', 2.4), 'nm_steel', None),
                ('kid', 23, 54, 2, 4.4, 1.0, ('nm_cloth_green', 2.6), None, None),
                ('small', 54, 51, 3, 8.0, 5.0, ('nm_denim', 2.6), 'nm_steel', None),
                ('small', 57, 51, 3, 3.0, 0.8, ('nm_cloth_yellow', 2.0), 'nm_denim', None)]),
    False: dict(
        cam=(40.0, 55),
        sky=[(0, 1.0), (20, 2.4), (34, 4.2), (46, 5.8), (55, 7.0)],
        ridge=dict(line=[(0, 51.5), (8, 50.2), (16, 49.0), (24, 48.6), (32, 48.4), (38, 48.8), (44, 48.3), (50, 49.2), (58, 50.6), (64, 51.4)], foot=55,
                   spurs=[(12, 50.0, 3, 0.7), (40, 49.5, 3, 0.7)]),
        stars=STARS_FACE,
        balloons=[
            dict(sx=54, z=90, H=24, pattern='bands', cols=[('nm_fabric_orange', 0), ('nm_fabric_gold', 0.55)], gores=12, seams=False, lit=7.5),
            dict(sx=16, z=70, H=22, pattern='checks', cols=[('nm_fabric_blue', 0), ('nm_fabric_gold', 0), ('nm_fabric_purple', 0), ('nm_fabric_blue', 0)], band=(0.42, 0.66, 3), gores=18, lit=7.6),
            dict(sx=45, z=62, H=20, pattern='bands', cols=[('nm_fabric_green', 0), ('nm_fabric_gold', 0.34), ('nm_fabric_teal', 0.5), ('nm_fabric_green', 0.78)], gores=16, lit=7.8),
            dict(sx=-4, z=26, H=19, pattern='panels', cols=[('nm_fabric_teal', 0), ('nm_fabric_gold', 0), ('nm_fabric_purple', 0)], gores=18, turn=0.25, lit=7.6),
            dict(sx=68, z=26, H=20, pattern='bands', cols=[('nm_fabric_purple', 0), ('nm_fabric_gold', 0.6)], gores=16, lit=7.6),
            dict(sx=31, z=32, H=21.5, pattern='chevron', cols=[('nm_fabric_red', 0), ('nm_fabric_gold', 0), ('nm_fabric_red', 0), ('nm_fabric_purple', 0)], band=(0.36, 0.5), gores=20, seams=False, lit=8.0),
        ],
        order=[(3, 0), (1, 3), (2, 6), (0, 9), (5, 12), (4, 15)],
        start=-16,
        crew={5: [(-1.8, 1.75), (1.7, 1.6)], 1: [(1.5, 1.75)], 2: [(-1.6, 1.7)], 0: [(1.6, 1.7)]},
        family=[('carry', 12, 61, 1, 2.0, 0.6, ('nm_cloth_red', 2.6), 'nm_denim', dict(skin=7.0, hair=4.0, cloth=('nm_cloth_teal', 2.6))),
                ('adult', 17, 61, 1, 6.4, 2.4, ('nm_cloth_plum', 2.4), 'nm_steel', None),
                ('kid', 21, 61, 1, 4.4, 1.0, ('nm_cloth_green', 2.6), None, None),
                ('small', 47, 58, 2, 8.0, 5.0, ('nm_denim', 2.6), 'nm_steel', None),
                ('small', 50, 58, 2, 3.0, 0.8, ('nm_cloth_yellow', 2.0), 'nm_denim', None)]),
}


def lights(P, p):
    """Each balloon's (glow, flame) at pose p."""
    out = {}
    for i, s in P['order']:
        q = (p - s - P['start']) % BEATS
        out[i] = (glow_at(q), flame_at(q))
    return out


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'])
    stars(T, P['stars'])
    ridge(T, **P['ridge'])
    L = lights(P, p)
    balloons = []
    for i, b in enumerate(P['balloons']):
        kw = {k: v for k, v in b.items() if k not in ('band',)}
        B = Balloon(cam, **kw)
        if 'band' in b:
            B.band = b['band']
        balloons.append(B)
    pools = [(B.x, B.z, 4.5 + 0.12 * B.H, L[i][0] * (1.0 if B.z < 70 else 0.6)) for i, B in enumerate(balloons)]
    field(T, cam, pools)
    for i in sorted(range(len(balloons)), key=lambda j: -balloons[j].z):
        B = balloons[i]
        B.paint(T, *L[i])
        crew(T, B, P['crew'].get(i, []), L[i][0])
    sprites = FAMILY_ART if art else FAMILY_FACE
    for kind, x, foot, near, skin, hair, cloth, trousers, kid in P['family']:
        rim = L[near][0]
        ink = person_ink(skin, hair, cloth, trousers or 'nm_denim', rim)
        if kid:
            ink.update(child_ink(kid['skin'], kid['hair'], kid['cloth'], rim))
        if kind == 'kid':
            ink = child_ink(skin, hair, cloth, rim)
            ink['k'] = ('nm_steel', 0.6)
        T.sprite(sprites[kind], x, foot, ink)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'balloons')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'albuquerque dusk': [(y, pk.shade('nm_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
