"""ghost-ranch-cliffs: Painted Cliffs, a long wall of banded sandstone cliffs, red, yellow and cream, above juniper flats near Abiquiu in late sun, a lone rider, a raven; New Mexico, on a
64x64 LED panel.

The picture. Late afternoon in October on the juniper and sage flat below the cliffs near Abiquiu, looking north across it at a long mesa wall. Our own view: a broadside wall that runs off both
sides of the panel, no peak and no gap framed between cliffs. The wall is in two stretches: a nearer one on the left, whose end stands out as a buttress with its side in shade, and a farther one
set back behind it on the right, under the buttress's long shadow. Each is banded by its own rock, bottom to top: deep red and maroon slopes of mudstone with two thin pale beds, a red-orange
band where the cliff begins, a sheer yellow band, a sheer cream band, and a thin darker cap, then the grey-green mesa top with pinyon. The bands are beds of rock at their own heights above
the flat, so they thicken and thin along the wall, close up with distance toward the right, notch and break where gullies cut back into the cliff (the gully's left wall in shade, its right wall
in sun, its floor a chute of fallen rock), and are buried in talus where the cliff meets the slopes and where fans of rubble spill out of the gullies over the red. Scattered junipers dot the slopes
and the flat; the low sun from the left, a little behind us, lays their long shadows across the ground to the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A lone rider on a grey horse walks the track across the flat from right to left, in four walking poses at an even
pace, out from behind a juniper on the right and on behind one on the left, a long shadow trailing on the ground behind; horse and rider are out of sight for a quarter of the loop and come out
again on the right, once a loop. A raven glides in from the left along the cliff, drifts down, tips into a bank and levels, and passes off the right side; the cliffs then stand quiet until it comes again. Frame 0:
the rider in the middle of the flat and the raven gliding across the cream band.

The face. The far stretch of wall sinks below row 26 behind the clock, so the clock and the date stand on the turquoise sky in the series' dark text pair; the near buttress rises only in the
left side columns. The rider and the raven move below row 28.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up and level, so the wall's foot lies on the horizon. Art: f = 90 px a metre at 1 m, horizon on row 41; the near wall
about 630 m away at its left end and 750 m at its buttress (0.14 to 0.12 px a metre: about 230 m from the flat to the cap's top in 28 to 33 rows), the far wall 870 to 1080 m. The rider walks
20.5 m away at 4.4 px a metre: the horse 1.6 m at the withers (7 rows) and 2.4 m long (10 px chest to rump, its head 4 px more), the rider 1.7 m, the hat's top 2.75 m up (12 rows). The raven,
0.6 m long with wings of 1.25 m, glides 9 m away and about 4 m above the flat, at 10 px a metre (13 px across, seen from below), against the cliff. Junipers 2.5 to 3.6 m tall; the two near
ones the rider passes behind stand 13.5 and 15 m away. Face: f = 70, horizon on row 50; the near wall 460 to 560 m away, the far wall 650 to 760 m; the rider 16 m away and the raven 7 m,
so both keep the art's sizes; the near junipers 11 and 12 m away.

Helpers: `Camera` (from the opener), `wall` (a stretch of banded cliff traced per pixel from beds at their own heights, with gullies, chutes, talus, a buttress's shaded side and slope
junipers), `cast` (a nearer stretch's shadow on a farther one), `flat` (ground in perspective with grass, sage, a track and long shadows), `juniper` (a juniper from overlapping ragged billows,
lit at its upper left), `rider_rows`, `rider_at` and `rider` (the rider on the grey horse, four walking poses, with their long shadow), `raven_at` and `raven` (three hand-drawn poses).

Ramps (nm_*) and helpers are the opener's, from balloon_glow.py; this design adds `nm_cliff_maroon` (the deep red mudstone slopes), `nm_cliff_cream` (the cream sandstone), `nm_cliff_cap`
(the darker cap rock and fallen blocks) and `nm_cliff_talus` (talus and the fans of rubble)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ghost-ranch-cliffs'
FRAMES, SPEED = 48, 200
META = {"title": "Painted Cliffs", "category": "nature",
        "description": "Banded cliffs of red, yellow and cream rise above a juniper flat near Abiquiu in the late October sun, a lone rider walking the track below and a raven gliding along "
                       "the face. #newmexico #cliffs #pixelart"}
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



# ---- this design's ramps
pk.register_ramps({
    # deep red and maroon mudstone slopes: violet shade (0-2), maroon (3-5), red in sun (6-8), pale (9-10)
    'nm_cliff_maroon': pk.make_ramp(['#22101E', '#481A2C', '#782A36', '#A4423C', '#CA6C52', '#ECAA8A']),
    # cream sandstone: violet grey shade (0-2), buff (3-5), cream in sun (6-8), pale (9-10)
    'nm_cliff_cream': pk.make_ramp(['#30263A', '#625058', '#9C8274', '#D0B08E', '#EED4AA', '#FFF2DA']),
    # the darker cap rock and fallen blocks: grey brown
    'nm_cliff_cap': pk.make_ramp(['#1A1620', '#342C34', '#584C4C', '#807062', '#A89880', '#D6CAB4']),
    # talus and rubble fans, mixed fallen rock
    'nm_cliff_talus': pk.make_ramp(['#281E2E', '#52404A', '#846658', '#B28E6A', '#D6B88C', '#F2E0C0']),
})


# ---- the light: the sun low on the left and a little behind us

SUN = (-0.8, -0.6)       # toward the sun on the ground plane (across, depth)
REACH = 2.14             # a shadow's length for each metre of height (the sun 25 degrees up)
SHADE = 2.0              # what a shadow takes off a material's step


def hsh(*k):
    """A fixed pseudo-random number in 0..1 from integers."""
    v = np.sin(sum((i + 1) * 12.9898 * float(q) for i, q in enumerate(k)) + 78.233) * 43758.5453
    return float(v - np.floor(v))


# ---- the cliffs

# beds of rock from the flat up: (ramp, step in sun, mean height of the bed's top in metres, swing in metres, noise length in metres, pale bed broken)
BEDS = [
    ('nm_cliff_maroon', 4.6, 36.0, 7.0, 90.0, False),
    ('nm_granite_pink', 4.6, 41.0, 2.5, 50.0, True),       # a thin pale bed in the mudstone
    ('nm_cliff_maroon', 5.0, 79.0, 8.0, 110.0, False),
    ('nm_cliff_cream', 4.2, 84.0, 2.5, 60.0, True),        # another, paler
    ('nm_red_rock', 4.8, 117.0, 7.0, 120.0, False),
    ('nm_red_rock', 6.0, 133.0, 6.0, 40.0, False),         # the red-orange foot of the cliff
    ('nm_ochre', 6.2, 176.0, 13.0, 55.0, False),           # the sheer yellow band
    ('nm_cliff_cream', 7.0, 221.0, 8.0, 120.0, False),     # the sheer cream band
    ('nm_cliff_cap', 4.0, 231.0, 2.5, 80.0, False),        # the darker cap
]
CLIFF = 117.0            # the sheer cliff rises from here; below it the slopes


def ramp_x(cols, x0, x1, a, b):
    """A straight line through (x0, a) and (x1, b), carried on past both ends."""
    return a + (b - a) * (cols - x0) / (x1 - x0)


def wall(T, cam, W, seed):
    """A stretch of banded cliff, traced per pixel: each pixel's ray meets the wall at a height, and the height picks the bed. W: x0, x1 and zl, zr (its distance at those columns), top (the
    cap's top in metres), gullies (column, half width in px, notch in m, set-back), corner (the column where a buttress ends it, its side then turning away in shade), back (the mesa top's
    rise behind the cap). Returns its mask; T.depth takes its distance."""
    cols = np.arange(N) + 0.5
    z = ramp_x(cols, W['x0'], W['x1'], W['zl'], W['zr'])
    s = cam.f / z
    u = (cols - cam.cx) * z / cam.f + W.get('u0', 0.0)            # along the wall, in metres
    e = cam.eye + (cam.h - (YY + 0.5)) / s[None, :]               # each pixel's height on the wall
    notch, rec, chute = np.zeros(N), np.zeros(N), np.zeros(N)
    for gx, w, dn, dr in W['gullies']:
        d = np.abs(cols - gx) / w
        v = np.clip(1 - d, 0, 1)
        notch += dn * v ** 1.6
        rec += dr * v
        chute = np.maximum(chute, np.clip(1 - np.abs(cols - gx) / max(1.0, 0.22 * w), 0, 1))
    top = W['top'] + 4.0 * (vn(u / 30.0, 0 * u, 1.0, seed) - 0.5) * 2 - notch
    side = np.zeros((N, N), bool)
    if W.get('corner') is not None:
        xc = W['corner']
        rec = rec + np.clip(cols - xc, 0, None) * 4.0
        # the buttress's side: a narrow face under the cap, flaring over the slopes toward the foot
        reach = 2.6 + 0.8 * np.clip(CLIFF - e, 0, None) * s[None, :] + 0.8 * (vn(YY / 2.0, 0 * YY, 1.0, seed + 5) - 0.5)
        side = (cols[None, :] > xc) & (cols[None, :] - xc < reach)
        inside = (cols[None, :] <= xc) | side
    else:
        inside = np.ones((N, N), bool)
    g = np.gradient(rec)
    nx, nz = g / np.hypot(g, 1.0), -1.0 / np.hypot(g, 1.0)
    lam = np.clip(nx * SUN[0] + nz * SUN[1], 0, 1)                 # sun on each column's face
    shadowed = np.zeros(N, bool)
    for i in range(N):
        j = np.arange(i)
        shadowed[i] = bool(np.any(rec[j] < rec[i] - 0.75 * (i - j) - 0.4))
    on = inside & (e >= 0) & (e <= top[None, :])
    # the beds, each top swinging along the wall
    k = np.zeros((N, N), int)
    tops = []
    for i, (_, _, mean, swing, length, _) in enumerate(BEDS):
        b = mean + swing * 2 * (vn(u / length, 0 * u + i * 7.0, 1.0, seed + i) - 0.5)
        tops.append(b)
        k += (e > b[None, :]).astype(int)
    k = np.clip(k, 0, len(BEDS) - 1)
    # a pale bed wanders a row up and down along the wall, breaks into runs of unlike length, fades at their ends and stops at the gullies: elsewhere it takes the bed below
    near_gully = np.zeros(N, bool)
    for gx, w, _, _ in W['gullies']:
        near_gully |= np.abs(cols - gx) < 0.8 * w + 0.5
    faint = np.zeros((N, N), bool)
    for i, bed in enumerate(BEDS):
        if bed[5]:
            wob = (vn(u / 14.0, 0 * u + 9.0, 1.0, seed + 70 + i) - 0.5) * 2.4 / s
            lo, hi = tops[i - 1] + wob, tops[i] + wob
            inb = (e > lo[None, :]) & (e <= hi[None, :])
            k = np.where((k == i) & ~inb, np.where(e <= lo[None, :], i - 1, i + 1), k)
            k = np.where(inb & ((k == i - 1) | (k == i + 1)), i, k)
            g = vn(u / 22.0, 0 * u + 3.0, 1.0, seed + 20 + i)
            gap = (g < 0.52) | near_gully
            k = np.where((k == i) & gap[None, :], i - 1, k)
            faint |= (k == i) & (g < 0.64)[None, :]
    cliff = e >= CLIFF
    L = np.broadcast_to(lam[None, :], (N, N))
    tone = np.zeros((N, N))
    # sheer cliff: big facets, lit or shaded by the gullies, with long slanting cracks and dark streaks from the cap
    facet = np.round(3 * vn(cols[None, :] / 2.6 + YY / 14.0, YY / 11.0, 1.0, seed + 30)) / 3 - 0.5
    # the slopes: spurs and ravines running down from the cliff's foot, leaning a little, lit on their left flanks
    rib = vn(cols[None, :] / 3.4 + YY * 0.1, YY / 14.0, 1.0, seed + 31)
    dr = np.roll(rib, -1, 1) - np.roll(rib, 1, 1)
    rill = vn(cols[None, :] / 1.3, YY / 5.0, 1.0, seed + 32)
    for i, (name, base, _, _, _, _) in enumerate(BEDS):
        here = on & (k == i)
        if not here.any():
            continue
        t = np.where(cliff, base + 2.4 * (L - 0.55) + 0.9 * facet, base + 1.3 * (L - 0.55) - 4.0 * dr + 0.4 * (rill - 0.5))
        t = np.where(shadowed[None, :] | side, base - SHADE + 0.3 * facet, t)
        if BEDS[i][5]:
            t = t - 0.8 * faint
        T.put(here, name, whole(np.clip(t, 0.6, 9.4), 2))
        tone = np.where(here, t, tone)
    # dark streaks down from the cap, of unlike lengths
    for i in range(W.get('streaks', 0)):
        x = int(W['x0'] + hsh(seed, i, 1) * (min(N, (W.get('corner') or N)) - W['x0']))
        if not 0 <= x < N:
            continue
        y0 = int(np.ceil(cam.h - s[x] * (top[x] - cam.eye)))
        n = int(2 + hsh(seed, i, 2) * s[x] * 60)
        for y in range(y0 + 1, min(N, y0 + 1 + n)):
            if on[y, x] and e[y, x] > CLIFF + 8 and T.name[y, x] != T.index('nm_cliff_cap'):
                T.step[y, x] = max(0.6, T.step[y, x] - 1.0)
    # long slanting cracks
    for x0, y0, n, slope in W.get('cracks', ()):
        for j in range(n):
            x, y = int(round(x0 + j * slope)), y0 + j
            if 0 <= x < N and 0 <= y < N and on[y, x] and cliff[y, x]:
                T.step[y, x] = max(0.6, T.step[y, x] - 1.5)
    # the chute down each gully's floor and the talus where the cliff meets the slopes
    # talus: a thin ragged skirt at the cliff's foot, and cones of fallen rock leaning on it, highest under the gullies
    up = 1.5 + 3.0 * vn(u / 14.0, 0 * u, 1.0, seed + 40)
    for c, w, ph in [(g[0], 1.4 * g[1], 6.0 + 0.6 * g[2]) for g in W['gullies']] + list(W.get('cones', ())):
        up = np.maximum(up, ph * np.clip(1 - np.abs(cols - c) / w, 0, 1) ** 1.3)
    down = 3.0 + 1.3 * up + 3.0 * vn(u / 9.0, 0 * u, 1.0, seed + 41)
    grain = np.vectorize(lambda x, y: hsh(seed, x, y))(XX.astype(int), YY.astype(int))
    rubble = on & ~side & (((e < CLIFF + up[None, :]) & (e > CLIFF - down[None, :])) | ((chute[None, :] > 0.6) & (e < top[None, :] - 6.0)))
    slope = np.gradient(up)
    T.put(rubble, 'nm_cliff_talus', whole(np.clip(4.6 + 1.6 * (L - 0.55) - 0.25 * slope[None, :] + 1.0 * (grain - 0.5) - 1.6 * shadowed[None, :], 1.0, 8.0), 2))
    # fans of rubble out of the gullies, widening over the red slopes, lit on their left flank
    for gx, w, dn, dr_ in W['gullies']:
        if dn < 16:
            continue
        hw = 0.5 + 0.3 * np.clip(CLIFF - e, 0, None) * s[None, :] + 0.9 * (vn(YY / 1.7, 0 * YY + gx, 1.0, seed + 50) - 0.5)
        dx = cols[None, :] - gx
        fan = on & ~side & (np.abs(dx) < hw) & (e < CLIFF) & (e > CLIFF * 0.25)
        lit = np.clip(-dx / np.maximum(hw, 0.5), -1, 1)
        stones = vn(XX / 1.4, YY / 1.2, 1.0, seed + 51) > 0.5
        T.put(fan & stones, 'nm_cliff_talus', whole(np.clip(4.6 + 0.8 * lit + 0.8 * (grain - 0.5) - SHADE * shadowed[None, :], 1.0, 8.0), 2))
        T.put(fan & ~stones, 'nm_red_rock', whole(np.clip(4.4 + 0.8 * lit - SHADE * shadowed[None, :], 1.0, 8.0), 2))
    # the mesa top behind the cap: grey-green with pinyon
    back = top + W.get('back', 6.0) * (0.4 + vn(u / 26.0, 0 * u, 1.0, seed + 60))
    mesa = inside & ~side & (e > top[None, :]) & (e <= back[None, :])
    T.put(mesa, 'nm_sage', whole(4.2 + 0.8 * (L - 0.55) + 0.8 * (grain - 0.5), 2))
    T.put(mesa & (grain > 0.8), 'nm_juniper', 2.5)
    on = on | mesa
    # junipers dotted over the slopes, never two side by side
    placed = []
    for i in range(W.get('dots', 0)):
        x = int(hsh(seed, i, 7) * N)
        y = int(cam.h - 1 - hsh(seed, i, 8) ** 1.6 * 12)
        if not (0 <= x < N and 0 <= y < N) or not on[y, x] or e[y, x] > CLIFF - 6 or side[y, x]:
            continue
        if any(abs(x - a) < 6 and abs(y - b) < 4 for a, b in placed):
            continue
        placed.append((x, y))
        # a small clump: lit on its left toward the sun, dark on its right, a short shadow on the slope beyond
        T.dot(x, y, 'nm_juniper', 4.0)
        if x + 1 < N and on[y, x + 1]:
            T.dot(x + 1, y, 'nm_juniper', 2.2)
        if hsh(seed, i, 9) > 0.5 and y - 1 >= 0 and on[y - 1, x]:
            T.dot(x, y - 1, 'nm_juniper', 3.2)
        for dx in (2, 3):
            if x + dx < N and on[y, x + dx]:
                T.step[y, x + dx] = max(0.6, T.step[y, x + dx] - 1.5)
    T.depth = np.where(on, np.broadcast_to(z[None, :], (N, N)), T.depth)
    W['_top_row'] = cam.h - s * (top - cam.eye)
    return on


def cast(T, on, x0, top, length, flare):
    """A nearer stretch's long shadow on a farther one: below row `top`, from column x0 for `length` columns, its right edge leaning out by `flare` px a row toward the foot."""
    edge = x0 + length + flare * (YY - top)
    sh = on & (XX + 0.5 > x0) & (XX + 0.5 < edge) & (YY >= top)
    T.step = np.where(sh, np.clip(T.step - SHADE, 0.4, 10), T.step)
    T.shade = T.shade | sh


# ---- the flat

def bushes(cam, P, seed):
    """Sage and chamisa bushes scattered over the flat, (x, z, height, width, chamisa), evenly over the ground's area from the panel's foot to 70 m, none on the track or under a juniper."""
    rng = np.random.default_rng(seed)
    zmin = max(11.0, cam.f * cam.eye / (N - cam.h))
    out = []
    while len(out) < P['bushes']:
        z = float(np.sqrt(rng.uniform(zmin ** 2, 70.0 ** 2)))
        x = float(rng.uniform(-0.55, 0.55) * N * z / cam.f)
        h, w, gold = float(rng.uniform(0.45, 0.9)), float(rng.uniform(0.7, 1.4)), bool(rng.random() < 0.18)
        if z < 14.0:
            h, w = 0.6 * h, 0.7 * w
        if -4.5 < z - P['track'](x) < 1.5 + 0.03 * z:
            continue
        if any(abs(x - jx) < 0.6 * jw and abs(z - jz) < 1.5 for jx, jz, _, jw, _ in P['junipers']):
            continue
        out.append((x, z, h, w, gold))
    return out


def lying(gx, gz, x, z, h, w):
    """The long shadow of a thing h tall and w wide standing at (x, z), on the ground away from the sun."""
    rx, rz = gx - x, gz - z
    t = -(rx * SUN[0] + rz * SUN[1])
    perp = rx * SUN[1] - rz * SUN[0]
    Ls = REACH * h
    return (t > 0) & (t < Ls) & (np.abs(perp) < 0.45 * w * np.sqrt(np.clip(1 - (t / Ls) ** 2, 0, 1)) + 0.1)


def flat(T, cam, P, seed=11):
    """The ground from the horizon down: tan earth with soft drifts of gold grass, sampled on the ground plane so they shrink with distance; the track, a band of paler worn earth; the long
    shadows of every juniper and bush, laid on the ground away from the sun. Returns the mask."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e4)
    far = np.clip(np.log(zz / 15.0) / np.log(30.0), 0, 1)
    tone = 5.0 + 0.7 * far + 0.3 * (vn(gx / 3.0, zz / 3.0, 1.0, seed) - 0.5) + 0.5 * (vn(gx / 0.4, zz / 0.4, 1.0, seed + 5) - 0.5) * (1 - far)
    grass = on & (vn(gx / 4.0, zz / 3.0, 1.0, seed + 1) + 0.25 * vn(gx / 0.6, zz / 0.6, 1.0, seed + 6) > 0.66)
    tz = P['track'](gx)
    track = on & (np.abs(zz - tz) < 0.6 + 0.02 * zz) & (vn(gx / 0.8, 0 * gx, 1.0, seed + 4) > 0.12)
    T.put(on, 'nm_tan', whole(tone, 2))
    T.put(grass & ~track, 'nm_grass', whole(5.2 + 0.7 * far + 0.5 * (vn(gx / 1.3, zz / 1.3, 1.0, seed + 3) - 0.5), 4))
    T.put(track, 'nm_tan', whole(6.6 + 0.4 * far, 2))
    for x, z, h, w, _ in P['junipers']:
        sh = on & lying(gx, zz, x, z, h, w)
        T.step = np.where(sh & ~T.shade, np.clip(T.step - SHADE, 0.4, 10), T.step)
        T.shade = T.shade | sh
    for x, z, h, w, _ in P['_bushes']:
        if z < 45:
            sh = on & lying(gx, zz, x, z, h, w)
            T.step = np.where(sh & ~T.shade, np.clip(T.step - SHADE + 0.4, 0.4, 10), T.step)
            T.shade = T.shade | sh
    T.depth = np.where(on, zz, T.depth)
    T.ground = on
    return on


def bush(T, cam, x, z, h, w, gold, seed):
    """A sage or chamisa bush standing on the flat: a low rounded clump of grey-green, lit at its upper left; a chamisa's top in gold flower."""
    per = cam.f / z
    cx, foot = cam.col(x, z), cam.row(0.0, z)
    H, Wd = h * per, w * per
    if H < 0.7:
        return
    dx, dy = (XX + 0.5 - cx) / max(0.6, Wd / 2), (YY + 0.5 - (foot - 0.45 * H)) / max(0.55, 0.55 * H)
    rag = 0.5 * (vn(XX / 1.1, YY / 1.1, 1.0, seed) - 0.5) if H > 3 else 0.0
    on = (dx * dx + dy * dy + rag < 1.0) & (YY + 0.5 <= foot + 0.5) & (z < T.depth)
    light = np.clip(-(dx * 0.7 + dy * 0.7), -1, 1)
    T.put(on, 'nm_sage', whole(4.0 + 1.2 * light, 2))
    if gold:
        T.put(on & (dy < 0.1) & (vn(XX / 1.4, YY / 1.4, 1.0, seed + 3) > 0.5), 'nm_grass', whole(5.4 + 0.8 * light, 4))
    T.depth = np.where(on, z, T.depth)


def juniper(T, cam, x, z, h, w, seed):
    """A juniper from 4-6 overlapping ragged billows on a short trunk, dark blue-green, lit at its upper left toward the sun."""
    per = cam.f / z
    cx, foot = cam.col(x, z), cam.row(0.0, z)
    H, Wd = h * per, w * per
    on = np.zeros((N, N), bool)
    tone = np.full((N, N), 9.0)
    nb = 4 + int(hsh(seed, 1) * 3) + (4 if H > 8 else 0)
    for i in range(nb):
        bx = cx + (hsh(seed, i, 2) - 0.5) * 0.7 * Wd
        by = foot - H * (0.18 + 0.6 * hsh(seed, i, 3)) * (1 - 0.35 * abs(hsh(seed, i, 2) - 0.5))
        rx = max(0.7, Wd * (0.18 + 0.12 * hsh(seed, i, 4)))
        ry = max(0.6, H * (0.16 + 0.1 * hsh(seed, i, 5)))
        dx, dy = (XX + 0.5 - bx) / rx, (YY + 0.5 - by) / ry
        rag = 0.9 * (vn(XX / 1.2, YY / 1.2, 1.0, seed + i) - 0.5) if H > 5 else 0.0
        blob = dx * dx + dy * dy + rag < 1.0
        blob &= YY + 0.5 >= foot - H
        light = np.clip(-(dx * 0.75 + dy * 0.65), -1, 1)
        here = blob & ~on
        tone = np.where(here, 2.0 + 1.5 * light, np.where(blob, np.minimum(tone, 1.8 + 1.3 * light), tone))
        on |= blob
    if H > 6:
        tk = (np.abs(XX + 0.5 - cx - 0.3) < 0.8) & (YY + 0.5 > foot - 0.12 * H) & (YY + 0.5 <= foot + 0.5) & ~on
        T.put(tk & (z < T.depth), 'nm_cliff_cap', 2.4)
        T.depth = np.where(tk, np.minimum(T.depth, z), T.depth)
    on &= z < T.depth
    T.put(on, 'nm_juniper', whole(np.clip(tone, 0.6, 4.6), 2))
    T.depth = np.where(on, z, T.depth)
    return on


# ---- the rider on the grey horse

# drawn facing left at 4.4 px a metre; the horse 2.4 m long and 1.6 m at the withers, the rider 1.7 m. Letters: g horse grey, G its sunlit back, d its shaded belly and far legs, m mane,
# tail and lower legs, q the head (a step darker than the body), e an ear, n the dark muzzle; the rider: h hat crown, b brim, S lit skin, a hair, j jacket, J its lit front, f hand, p jeans,
# P jeans lit, k boots and hooves
HORSE = ['..e...........',
         '.qqm..........',
         'qqqqm.........',
         'n.qggm.GGGGG..',
         '...gggmggggGG.',
         '...ggggggggggm',
         '....dgddddgd.m']
LEGS = [['.....g.d..d.g.',
         '.....m..m.m..m',
         '.....k..k.k..k'],
        ['.....gd...dg..',
         '.....mm...mm..',
         '.....kk...k.k.'],
        ['.....d.g..g.d.',
         '.....m..m.m..m',
         '.....k..k.k..k'],
        ['.....dg...gd..',
         '.....m.m..mm..',
         '.....k..k.k.k.']]
RIDER = ['......hh......',
         '.....bbbb.....',
         '.....Sa.......',
         '.....Jjj......',
         '....fJjj......',
         '......Pp......',
         '......p.......',
         '.....kk.......']
BOOT = 5                 # the rider's boot lies on the horse's row 5


def rider_rows(leg):
    """The horse with its legs in one of four walking poses and the rider laid over it."""
    body = HORSE + LEGS[leg]
    rows = ['.' * len(HORSE[0])] * (len(RIDER) - 1 - BOOT) + body
    rows = [list(r) for r in rows]
    for j, r in enumerate(RIDER):
        for i, ch in enumerate(r):
            if ch != '.':
                rows[j][i] = ch
    return [''.join(r) for r in rows]


RIDER_INK = dict(g=('nm_horse_grey', 6.4), G=('nm_horse_grey', 8.0), d=('nm_horse_grey', 4.2), m=('nm_horse_grey', 2.4), n=('nm_horse_grey', 2.0), q=('nm_horse_grey', 6.6),
                 e=('nm_horse_grey', 3.0), h=('nm_cliff_cap', 6.0), b=('nm_cliff_cap', 4.6), S=('nm_skin', 6.0), a=('nm_hair', 0.8), j=('nm_cloth_teal', 1.6), J=('nm_cloth_teal', 2.8),
                 f=('nm_skin', 5.6), p=('nm_denim', 1.4), P=('nm_denim', 2.4), k=('nm_steel', 0.8))
WALK = 24                # poses of a loop the rider is in view; the other eight behind the junipers


def rider_at(P, p):
    """The rider's left column and leg pose at pose p, or None while out of sight: from behind the right juniper to behind the left one at an even pace, once a loop."""
    a, b = P['walk']
    q = (p - P['rider_p0']) % BEATS
    if q >= WALK:
        return None
    return int(np.floor(a + (b - a) * q / WALK + 0.5)), q % 4


def rider(T, cam, P, p):
    at = rider_at(P, p)
    if at is None:
        return
    x0, leg = at
    rows = rider_rows(leg)
    z = P['rider_z']
    foot = int(np.floor(cam.row(0.0, P['track']((x0 + 7 - cam.cx) * z / cam.f))))
    # the long shadow first: each pixel of horse and rider laid along the ground away from the sun
    for j, row in enumerate(rows):
        hr = len(rows) - 1 - j
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            for k in range(2):
                x = int(round(x0 + i + 1.71 * (hr + 0.5 * k)))
                y = int(round(foot - 0.106 * (hr + 0.5 * k)))
                if 0 <= x < N and 0 <= y < N and T.ground[y, x] and T.depth[y, x] >= z - 3 and not T.shade[y, x]:
                    T.step[y, x] = max(0.4, T.base[y, x] - SHADE)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch in RIDER_INK and 0 <= x < N and 0 <= y < N and z < T.depth[y, x]:
                T.dot(x, y, *RIDER_INK[ch])


# ---- the raven, seen from below in a glide: two long straight wings swept a little up with spread fingertips, a small head jutting forward, a wedge tail; nothing hangs under it

RAVEN = {
    'glide': ['k...........k',
              '.kk...h...kk.',
              '...kkkKkkk...',
              '...ttt.......'],
    'flat': ['kk....h....kk',
             '..kkkkKkkkk..',
             '...ttt.......'],
    'bank': ['...........kk',
             '.......hkkk..',
             '...kkkKkk....',
             'kkk.ttt......'],
}
RAVEN_INK = dict(k=('nm_steel', 0.3), K=('nm_steel', 1.4), t=('nm_steel', 0.6), h=('nm_steel', 0.3))
PASS = 22                # poses the raven is in view
RAVEN_POSE = ['glide'] * 6 + ['flat'] * 3 + ['bank'] * 3 + ['flat'] * 4 + ['glide'] * 6


def raven_at(P, p):
    """The raven's left column, its top row and pose at pose p, or None while it is away."""
    q = (p - P['raven_p0']) % BEATS
    if q >= PASS:
        return None
    (xa, ya), (xb, yb), dip = P['raven']
    t = q / (PASS - 1)
    x = xa + (xb - xa) * t
    y = ya + (yb - ya) * t + dip * np.sin(np.pi * t)
    return int(np.floor(x + 0.5)), int(np.floor(y + 0.5)), RAVEN_POSE[q]


def raven(T, P, p):
    at = raven_at(P, p)
    if at is None:
        return
    x0, y0, pose = at
    rows = RAVEN[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RAVEN_INK:
                T.dot(x0 + i, y0 + j, *RAVEN_INK[ch])


# ---- the plan of each version

def track_art(x):
    return 20.5 + 0.12 * x


PLAN = {
    True: dict(
        cam=(90.0, 41),
        sky=[(0, 4.8), (10, 5.6), (22, 6.8), (41, 7.6)],
        walls=[dict(x0=0, x1=64, zl=870, zr=1080, top=236, u0=400.0, back=8.0, streaks=6, dots=10,
                    gullies=[(41, 4.0, 18, 3.0), (55, 3.0, 7, 2.0), (48, 2.5, 5, 1.5), (12, 3.0, 6, 1.5)], cones=[(62, 4.0, 12.0)],
                    cracks=[(44, 24, 6, 0.35), (60, 21, 5, -0.3)]),
                    dict(x0=0, x1=34, zl=630, zr=745, top=233, back=6.0, streaks=9, dots=10, corner=33.5,
                    gullies=[(9, 3.5, 7, 2.0), (22, 3.6, 20, 3.0), (15, 2.2, 4, 1.2), (29, 2.4, 6, 1.5)], cones=[(3, 4.0, 10.0)],
                    cracks=[(3, 16, 8, 0.4), (15, 13, 9, -0.35), (28, 17, 7, 0.3)])],
        shadow=(33.5, 24, 13, 0.25),
        junipers=[(-5.2, 13.5, 2.5, 3.2, 1), (5.6, 15.0, 3.0, 3.0, 2),
                  (-1.5, 31.0, 2.6, 2.4, 3), (4.0, 44.0, 3.0, 2.8, 4), (-9.0, 60.0, 3.2, 3.0, 5), (12.0, 75.0, 2.8, 2.6, 6),
                  (-20.0, 95.0, 3.2, 3.2, 7), (2.5, 110.0, 2.6, 2.6, 8), (25.0, 130.0, 3.0, 3.0, 9), (-38.0, 150.0, 3.4, 3.2, 10),
                  (-8.0, 170.0, 2.8, 2.8, 11), (48.0, 190.0, 3.0, 3.0, 12), (18.0, 210.0, 3.2, 3.0, 13), (-60.0, 230.0, 3.0, 3.0, 14),
                  (34.0, 260.0, 3.4, 3.2, 15), (-28.0, 280.0, 3.0, 3.0, 16), (70.0, 300.0, 3.2, 3.0, 17)],
        track=track_art, bushes=300, rider_z=20.5, walk=(52, -6), rider_p0=-12,
        raven=((-14, 12), (64, 17), 2.5), raven_p0=-8),
    False: dict(
        cam=(70.0, 50),
        sky=[(0, 4.8), (12, 5.6), (26, 6.6), (50, 7.6)],
        walls=[dict(x0=0, x1=64, zl=650, zr=760, top=236, u0=300.0, back=8.0, streaks=6, dots=8,
                    gullies=[(22, 3.0, 8, 2.0), (31, 3.5, 18, 3.0), (40, 2.5, 6, 1.5), (49, 3.0, 10, 2.0), (58, 2.5, 6, 1.5)],
                    cracks=[(34, 33, 5, 0.3)]),
                    dict(x0=0, x1=15, zl=460, zr=560, top=233, back=6.0, streaks=4, dots=5, corner=14.5,
                    gullies=[(7, 3.0, 8, 2.0)],
                    cracks=[(3, 24, 6, 0.35)])],
        shadow=(14.5, 32, 10, 0.25),
        junipers=[(-3.6, 11.0, 2.4, 3.0, 1), (4.2, 12.0, 3.0, 2.8, 2),
                  (-1.0, 28.0, 2.6, 2.4, 3), (5.0, 40.0, 3.0, 2.8, 4), (-8.0, 55.0, 3.2, 3.0, 5), (11.0, 70.0, 2.8, 2.6, 6),
                  (-16.0, 90.0, 3.2, 3.2, 7), (3.0, 105.0, 2.6, 2.6, 8), (22.0, 125.0, 3.0, 3.0, 9), (-30.0, 150.0, 3.4, 3.2, 10),
                  (40.0, 180.0, 3.0, 3.0, 12), (-50.0, 210.0, 3.0, 3.0, 14)],
        track=lambda x: 16.0 + 0.12 * x, bushes=260, rider_z=16.0, walk=(52, -6), rider_p0=-12,
        raven=((-14, 30), (64, 33), 2.0), raven_p0=-8),
}


def late_sky(T, stops):
    """The late-afternoon sky from (row, step) stops on nm_day, in quarter steps, a little paler low on the left toward the sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    s = s + 0.5 * np.exp(-((XX + 10) / 30.0) ** 2) * np.clip(YY / 30.0, 0, 1)
    T.put(YY < N, 'nm_day', whole(np.clip(s, 0, 10), 4))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(*P['cam'])
        T = Tones()
        T.depth = np.full((N, N), np.inf)
        T.shade = np.zeros((N, N), bool)
        late_sky(T, P["sky"])
        far_w, near_w = P['walls']
        on_far = wall(T, cam, far_w, 101)
        x0, top, length, flare = P['shadow']
        cast(T, on_far, x0, top, length, flare)
        wall(T, cam, near_w, 202)
        P['_bushes'] = bushes(cam, P, 31)
        flat(T, cam, P)
        things = [(z, 0, i) for i, (x, z, h, w, sd) in enumerate(P['junipers'])] + [(b[1], 1, i) for i, b in enumerate(P['_bushes'])]
        for z, kind, i in sorted(things, reverse=True):
            if kind == 0:
                juniper(T, cam, *P['junipers'][i])
            else:
                bush(T, cam, *P['_bushes'][i], seed=50 + i)
        uncross(T)
        T.haze = (T.depth > 0.98 * P['walls'][0]['zl']) & np.isfinite(T.depth)
        T.base = T.step.copy()
        T.cam = cam
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    T.depth, T.ground, T.shade, T.base, T.haze = T0.depth, T0.ground, T0.shade, T0.base, T0.haze
    rider(T, T0.cam, P, p)
    raven(T, P, p)
    T.moved = (T.step != T0.step) | (T.name != T0.name)
    return T


HAZE = 0.14             # the far stretch of wall, a kilometre off, takes this much of the sky's colour low down


def frame_at(p, art):
    T = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    far = T.haze[..., None] & ~T.moved[..., None]
    return np.where(far, im * (1 - HAZE) + HAZE * colours('nm_day', 7.0), im)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cliffs')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    skies = {'late-sun sky': [(y, pk.shade('nm_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
