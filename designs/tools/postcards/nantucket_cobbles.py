"""nantucket-cobbles: Nantucket Evening, grey shingled houses and a cobbled street on Nantucket in sea fog, a bicycle with a basket, lamps like moons; Massachusetts, on a 64x64 LED panel.

The picture. An evening at the end of October on Nantucket, the sea fog in. We stand in a narrow cobbled lane and look along it as it runs off to the right. On its far side a row of old
houses in grey cedar shingle with white trim (corner boards, rakes, window casings) stands close together, one with its gable end to the lane and a white board fence before its dooryard,
the next with its long side to the lane, some with a brick chimney, and so on away down the lane, each one softer and paler in the fog than the one before until the last are only shapes.
Warm windows, each with one sash bar, some lit and some dark. The lane is laid with rounded cobbles of unlike sizes and colours, dark joints between them, damp, catching the lamps in small
glints; a brick sidewalk and a granite curb run along the far side. Lamps stand on the far sidewalk, each one upright post with its lantern on top and no arm, unevenly spaced, and in the
fog each lantern hangs in a soft round glow like a moon. A bicycle with a wicker basket of faded hydrangeas leans against the white fence, no rider.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fog drifts slowly along the lane in ragged banks, thickening and thinning: as a bank passes, the far
houses fade and come back and the moons round the lanterns swell and soften a little. Windows are steady. Frame 0: the fog thin enough to show the row of houses at its clearest.

The face. The fog holds the clock; the house fronts stand below it, the near gable's rake only in the panel's left columns, and nothing changes beside the clock (the fog's drift fades out over
four pixels before the clock's space).

Scale (a person is 1.7 m; a bicycle 1.75 m long, wheels 0.66 m, its basket 1.0 m up). One pinhole camera per version, the eye 1.7 m up and level, so the horizon is the eye's line and
every foot row follows from its distance. The lane runs off at 45 degrees from the panel's plane. Art: f = 48 px a metre at 1 m, horizon on row 32; the fence 1.1 m high, 2.4-7.7 m
away; the bicycle 4.2 m away (11.4 px a metre: wheels 7 px, 19 px long with the basket, 13 rows to the grips); the near house front 3.0-8.6 m away (a window 0.9 by 1.6 m, 7-8 by 13 px
at its nearest); the last house 27-32 m away; the near lamp 6.5 m away (7.4 px a metre: 2.6 m to the lantern, the lantern 3 px wide), the far one 12.6 m. Face: f = 40, horizon on
row 46, the camera 0.4 m farther back, the houses set back 3 m more and lower (eaves 5.0-5.6 m) so that no roof reaches the clock; the bicycle 4.0 m away (10.0 px a metre: wheels 6 px,
16 px long); the near lamp 6.3 m away, the far one 12.1 m; stones of 0.5 m rather than 0.42 m, so that the lane still reads as cobbles in the fewer rows it has.

Ramps: the series' ma_* ramps and text pairs from the opener (salem_halloween_street.py on massachusetts-a), and here ma_nantucket_moon (a lamp's glow in fog, from the fog's own blue
grey through mauve to warm cream, so the glow never turns olive). Helpers from the opener: Tones, vn, ease, colours, whole, beat, box, uncross; here `Street` (the camera on the lane,
with rays met against convex solids), `houses` (shingled house fronts, roofs, chimneys and trim from their measures in metres), `fence`, `cobbles` (rounded stones in the ground's own
plane, joints dark, tops lit, glints under the lamps), `fog` (distance haze and drifting banks), `moon` (a lamp's round glow), `lamp`, the bicycle's sprite."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'nantucket-cobbles'
FRAMES, SPEED = 48, 200
META = {"title": "Nantucket Evening", "category": "creative",
        "description": "Grey shingled houses and a cobbled lane on Nantucket in the evening sea fog: lamps glow like moons, a bicycle with a basket leans on a white fence and the fog drifts by in banks. "
                       "#massachusetts #nantucket #pixelart"}
# the series' text pairs: dark for pale day skies, light for dusk, rain, lamplight and night
TEXT = ('#0A1A46', '#5A0E24')
TEXT_LIGHT = ('#FFF6EA', '#FFD27A')

pk.register_ramps({
    # ---- skies
    # sunrise pink and mist: slate violet (0-2), mauve (3-4), rose pink (5-6), peach (7-8), mist cream (9-10)
    'ma_sunrise': pk.make_ramp(['#2A2A5A', '#5A4A7E', '#A8708E', '#E8A0A0', '#F8CDB8', '#FFF2E4']),
    # clear autumn blue: deep blue (0-2), clear blue (3-5), pale blue (6-8), haze (9-10)
    'ma_day': pk.make_ramp(['#143C88', '#2260AE', '#3C86CC', '#72AEE0', '#B2D4EE', '#EEF4F2']),
    # low gold sun: dusk blue (0-1), lilac grey (2-3), apricot (4-6), gold (7-8), pale gold (9-10)
    'ma_gold': pk.make_ramp(['#34386A', '#6A5E7C', '#B4846E', '#E8AE62', '#FFD47A', '#FFF2C8']),
    # sunset: violet (0-2), rose (3-5), coral (6-7), gold (8-10)
    'ma_sunset': pk.make_ramp(['#26204E', '#5A2E62', '#A2485E', '#E0704E', '#FFAA5A', '#FFE2A0']),
    # dusk violet to night: night indigo (0-2), violet (3-5), plum rose (6-7), rose and amber at the horizon (8-10)
    'ma_dusk': pk.make_ramp(['#100C2C', '#221A4A', '#3E2E68', '#6E4478', '#B46878', '#EEA474']),
    # night sky: ink (0-2), night blue (3-5), stars (8-10)
    'ma_night': pk.make_ramp(['#06081A', '#0E1230', '#1C2250', '#34406E', '#7C88B0', '#EEF0FA']),
    # sea fog: blue shade (0-2), grey blue (3-5), silver (6-8), pearl (9-10)
    'ma_fog': pk.make_ramp(['#262C3E', '#4A5266', '#76808E', '#A6ACB4', '#CED2D4', '#F0F0EC']),
    # rain: storm slate (0-2), rain grey (3-5), wet light (6-10)
    'ma_rain': pk.make_ramp(['#161C2C', '#2A3648', '#465466', '#6A7A8A', '#9CA8B2', '#D4DADC']),
    # ---- walls, roofs, paint
    # brick red: plum shade (0-2), brick (3-5), lit brick (6-8), pale (9-10)
    'ma_brick': pk.make_ramp(['#2A1420', '#561E26', '#8A2E2C', '#B44A36', '#D8785A', '#F2B496']),
    # ivy gone red: wine (0-2), crimson (3-5), scarlet (6-8), pale (9-10)
    'ma_ivy': pk.make_ramp(['#2A0C1E', '#5A1028', '#921A2C', '#C8302E', '#EA6A4A', '#FFB49A']),
    # slate roofs: ink blue (0-2), slate (3-5), wet shine (6-10)
    'ma_slate': pk.make_ramp(['#0E101C', '#1E2238', '#343A54', '#525A74', '#8890A6', '#C8CCD8']),
    # grey shingle: violet shade (0-2), grey (3-5), silver (6-8), sunlit (9-10)
    'ma_shingle': pk.make_ramp(['#1C1824', '#38323E', '#5A545E', '#847C82', '#B2AAA6', '#E4DCD2']),
    # white clapboard and paint, much of it in shade: blue (0-2), lilac grey (3-5), white (6-10)
    'ma_clapboard': pk.make_ramp(['#2C3250', '#585F80', '#8C92AA', '#BEC0CC', '#E4E2E0', '#FFFCF4']),
    # weathered dark wood: old clapboard of the gabled houses, fences, docks, bark: black brown (0-2), brown (3-5), honey (6-8), sunlit (9-10)
    'ma_wood': pk.make_ramp(['#120C14', '#281C22', '#443030', '#684C42', '#987862', '#D2B898']),
    # candy cottage colours
    'ma_candy_pink': pk.make_ramp(['#3A1E36', '#7A3A5C', '#C0628A', '#EC94B0', '#FCC4D2', '#FFF0F2']),
    'ma_candy_mint': pk.make_ramp(['#12302E', '#22604E', '#3C9478', '#70C4A2', '#AEE6CC', '#EEFAF0']),
    'ma_candy_lilac': pk.make_ramp(['#241E44', '#4A3C76', '#7C66AA', '#AA96D0', '#D4C8EA', '#F6F2FC']),
    'ma_candy_yellow': pk.make_ramp(['#4A3424', '#8A6430', '#D0A034', '#F4CC4A', '#FFE68E', '#FFFAE0']),
    # red shack paint: wine shade (0-2), barn red (3-5), lit red (6-8), pale (9-10)
    'ma_shack_red': pk.make_ramp(['#2A0E16', '#5C1420', '#94202A', '#C43A32', '#E2725A', '#F6B4A0']),
    # ---- water
    # slate-blue sea: deep (0-2), slate blue (3-5), sky in the water (6-8), glint (9-10)
    'ma_sea': pk.make_ramp(['#0C1626', '#182C44', '#2A4664', '#466888', '#7C98B2', '#C4D4DE']),
    # green-grey sea and harbour water
    'ma_sea_green': pk.make_ramp(['#0E1A1E', '#1C3236', '#30504E', '#4E7068', '#80988E', '#C4D0C6']),
    # river water: deep steel (0-2), teal steel (3-5), sky in it (6-8), glint (9-10)
    'ma_river': pk.make_ramp(['#0C1820', '#18303C', '#2A4C5A', '#486E7A', '#80A0A6', '#CCDCDA']),
    # still green pond
    'ma_pond': pk.make_ramp(['#0C1610', '#1A2C1E', '#2C4630', '#466440', '#7A9064', '#C0CCA4']),
    # marsh creek, blue
    'ma_marsh': pk.make_ramp(['#101830', '#1E3058', '#30508A', '#5078B0', '#8EAED4', '#DCE8F2']),
    # foam and spray: blue shade (0-2), pale blue (3-5), white (6-10)
    'ma_foam': pk.make_ramp(['#2A3448', '#566478', '#8696A6', '#B6C2CA', '#E0E6E8', '#FFFFFF']),
    # ---- stone
    # granite, pink grey: violet shade (0-2), mauve grey (3-5), pink grey (6-8), sunlit (9-10)
    'ma_granite': pk.make_ramp(['#1C1824', '#3C323E', '#64545E', '#92808A', '#C0AEB0', '#EEE2DE']),
    # cobbles, paving and streets: ink (0-2), grey brown (3-5), lit (6-10)
    'ma_cobble': pk.make_ramp(['#121220', '#242432', '#3A3846', '#585460', '#848088', '#C0B8B8']),
    # ---- trees and ground
    'ma_oak': pk.make_ramp(['#2A2018', '#5A4220', '#9A7024', '#D0A030', '#F0CE6A', '#FFF2C0']),
    'ma_maple': pk.make_ramp(['#2A0C14', '#5E1420', '#A0222A', '#D8402E', '#F8803C', '#FFC488']),
    # russet hills and far woods: plum (0-2), russet (3-5), tan gold (6-8), pale (9-10)
    'ma_russet': pk.make_ramp(['#22141E', '#482824', '#78442E', '#A8683A', '#D29A5E', '#F2D0A2']),
    'ma_pine': pk.make_ramp(['#0A1416', '#142628', '#203C36', '#305444', '#4C7458', '#8AA888']),
    'ma_beach_grass': pk.make_ramp(['#1E2418', '#3C4426', '#68703A', '#98984E', '#C8C27A', '#EEE8B8']),
    'ma_dune': pk.make_ramp(['#3A3040', '#6A5A5E', '#A08C7E', '#CCB698', '#E8D6B8', '#FAF0DE']),
    'ma_salt_hay': pk.make_ramp(['#2A2018', '#584224', '#906A2C', '#C49A40', '#E6C470', '#FAEAB4']),
    # ---- lights and the kitchen
    # pumpkin orange: shade (0-2), deep orange (3-4), orange (5-6), lit (7-8), pale (9-10)
    'ma_pumpkin': pk.make_ramp(['#2A1018', '#6A2416', '#B8461A', '#EE7A1E', '#FFB040', '#FFE69A']),
    # candle and gas-lamp gold, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'ma_candle': pk.make_ramp(['#3A1E1E', '#8C4A22', '#D88A2A', '#FFC24A', '#FFE49A', '#FFFBE8']),
    'ma_oven': pk.make_ramp(['#2E0E12', '#701E14', '#C04418', '#F27A22', '#FFB858', '#FFEAB0']),
    'ma_chowder': pk.make_ramp(['#3A3030', '#6E6058', '#A89884', '#D8CAB0', '#F2E8D4', '#FFFCF2']),
    'ma_oilskin': pk.make_ramp(['#3E2A1A', '#7E5A1A', '#C49018', '#F0C022', '#FFE068', '#FFF8C8']),
    # ---- animals
    'ma_whale': pk.make_ramp(['#0E1018', '#1E222E', '#343A48', '#566070', '#9CA4AE', '#E8E8E2']),
    'ma_gull': pk.make_ramp(['#16181E', '#34383E', '#5A6068', '#8A9096', '#C2C6C8', '#F4F4F0']),
    'ma_goose': pk.make_ramp(['#16120E', '#33291E', '#58483A', '#86705A', '#B8A288', '#EAE0D0']),
    'ma_hawk': pk.make_ramp(['#1E120E', '#44261A', '#764024', '#A8643A', '#D49868', '#F4D6B0']),
    # cat black: black (0-1), charcoal (2-3), its rim and fur sheen (4-6), grey (7-10)
    'ma_cat': pk.make_ramp(['#07060C', '#141018', '#241C28', '#3A3244', '#5E5470', '#9A90AA']),
    # ---- people: skin, hair, cloth, costumes, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'ma_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'ma_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'ma_denim': pk.make_ramp(['#101C50', '#1E4084', '#3868B6', '#6A9CDA', '#AACCF0', '#EEF6FA']),
    'ma_cloth_red': pk.make_ramp(['#3A0C30', '#7A1232', '#BC1E2E', '#EA4434', '#FF8C6A', '#FFDCC6']),
    'ma_cloth_yellow': pk.make_ramp(['#5A2E3A', '#A86830', '#E8A630', '#FFD24A', '#FFEC94', '#FFFCDC']),
    'ma_cloth_green': pk.make_ramp(['#0C2826', '#145036', '#22783E', '#4AA448', '#96D07A', '#E4F4CC']),
    'ma_cloth_teal': pk.make_ramp(['#0E2C56', '#126482', '#1E9C9C', '#58CCB8', '#AAEAD4', '#F0FCEE']),
    'ma_cloth_plum': pk.make_ramp(['#22124E', '#4E2A7C', '#8048A8', '#B282CC', '#DEBCE6', '#F8EEF6']),
    # silver costume cloth (a robot, an astronaut), foil and white suits
    'ma_silver': pk.make_ramp(['#141826', '#2C3244', '#4E5668', '#7E8898', '#B8C0CA', '#F0F2F4']),
    'ma_steel': pk.make_ramp(['#0A0C1E', '#1A203C', '#323C60', '#56688E', '#98A8C8', '#E2EAF4']),
    # boat paint: navy and teal hulls
    'ma_hull': pk.make_ramp(['#0A1424', '#12283E', '#1C4258', '#2C6674', '#5A9AA0', '#B4DCD6']),
    # ---- Nantucket: a lamp's glow in sea fog, from the fog's own blue grey (0-2) through mauve grey (3-4) and rose tan (5-6) to warm cream (7-10)
    'ma_nantucket_moon': pk.make_ramp(['#3E4558', '#625E6E', '#8E7E80', '#C0A48C', '#E8CFA8', '#FFF2D6']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh',
        'ma_nantucket_moon')   # quarter steps; the others in half steps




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

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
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
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])



# ---- the lane: a pinhole camera at the eye, looking level along a lane that runs off to the right

class Street:
    """A pinhole camera (f px a metre at 1 m, the horizon on row `horizon`, the eye `eye` m up, its axis on column cx) standing at `at` = (s, t) on the lane. Places are given in the
    lane's own measures: s metres along it (growing to the right and away), t metres across it (growing away from us, toward the far houses), y metres up. The lane runs off at `phi`
    degrees from the panel's plane, so every line along it falls toward one vanishing point off the panel's right edge. Depths are measured along the camera's axis."""

    def __init__(self, f, horizon, phi, at=(0.0, 0.0), eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx
        self.c, self.sn = np.cos(np.radians(phi)), np.sin(np.radians(phi))
        self.o = np.array([at[0], at[1], eye], float)
        dx = (XX + 0.5 - cx) / f
        dy = -(YY + 0.5 - horizon) / f
        self.d = np.stack([dx * self.c + self.sn, -dx * self.sn + self.c, dy])
        self.norm = np.sqrt(dx * dx + dy * dy + 1.0)

    def project(self, s, t, y):
        """The (column, row, depth) of a place on the lane."""
        a, b = s - self.o[0], t - self.o[1]
        x, z = a * self.c - b * self.sn, a * self.sn + b * self.c
        return self.cx + self.f * x / z, self.h - self.f * (y - self.eye) / z, z

    def solid(self, planes):
        """Where each pixel's ray meets a convex solid given as half-spaces a . p <= b: (hit, depth, the face it enters by)."""
        lo, hi = np.full((N, N), -np.inf), np.full((N, N), np.inf)
        face, out = np.full((N, N), -1), np.zeros((N, N), bool)
        for i, (a, b) in enumerate(planes):
            a = np.asarray(a, float)
            num = b - float(a @ self.o)
            den = a[0] * self.d[0] + a[1] * self.d[1] + a[2] * self.d[2]
            with np.errstate(divide='ignore', invalid='ignore'):
                r = num / den
            up = (den < -1e-12) & (r > lo)
            lo, face = np.where(up, r, lo), np.where(up, i, face)
            hi = np.where((den > 1e-12) & (r < hi), r, hi)
            out |= (np.abs(den) <= 1e-12) & (num < 0)
        return (lo <= hi) & (lo > 0) & ~out, lo, face

    def ground(self):
        """The depth at which each ray meets the ground (inf above the horizon)."""
        dy = self.d[2]
        return np.where(dy < -1e-9, self.eye / np.maximum(-dy, 1e-9), np.inf)

    def at(self, lam):
        """The lane's (s, t, y) where each ray has gone `lam` deep."""
        return self.o[:, None, None] + self.d * lam

    def plane_t(self, t0):
        """(s, y, depth) where each ray meets the upright plane t = t0 (a house front), and how far s and y change from one pixel to the next there."""
        lam = (t0 - self.o[1]) / np.where(np.abs(self.d[1]) > 1e-9, self.d[1], 1e-9)
        s = self.o[0] + lam * self.d[0]
        y = self.o[2] + lam * self.d[2]
        return s, y, lam, np.abs(np.gradient(s, axis=1)), np.abs(np.gradient(y, axis=0))

    def plane_s(self, s0):
        """(t, y, depth) where each ray meets the upright plane s = s0 (a house's side), and the pixel's footprint there."""
        lam = (s0 - self.o[0]) / np.where(np.abs(self.d[0]) > 1e-9, self.d[0], 1e-9)
        t = self.o[1] + lam * self.d[1]
        y = self.o[2] + lam * self.d[2]
        return t, y, lam, np.abs(np.gradient(t, axis=1)), np.abs(np.gradient(y, axis=0))


def boxs(s0, s1, t0, t1, y0, y1):
    """A box in the lane's measures as half-spaces; its faces: 0 left (s0), 1 right (s1), 2 front (t0, toward the lane), 3 back, 4 bottom, 5 top."""
    return [((-1, 0, 0), -s0), ((1, 0, 0), s1), ((0, -1, 0), -t0), ((0, 1, 0), t1), ((0, 0, -1), -y0), ((0, 0, 1), y1)]


def roof_solid(h):
    """A house's roof as half-spaces. 'gable' (the gable end to the lane, the ridge running back from it): faces 0 the gable wall, 1 back, 2 soffit, 3 the left slope, 4 the right slope.
    'long' (the long side to the lane, the ridge level along it): faces 0 the left gable end, 1 the right, 2 soffit, 3 the front slope, 4 the back slope."""
    s0, s1, tf, dp, eave, ridge = h['s0'], h['s1'], h['t'], h['depth'], h['eave'], h['ridge']
    if h['kind'] == 'gable':
        o = 0.25
        p = (ridge - eave) / ((s1 - s0) / 2.0 + o)
        return [((0, -1, 0), -tf), ((0, 1, 0), tf + dp + o), ((0, 0, -1), -eave), ((-p, 0, 1), eave - p * (s0 - o)), ((p, 0, 1), eave + p * (s1 + o))], p
    o = 0.3
    p = (ridge - eave) / (dp / 2.0 + o)
    return [((-1, 0, 0), -s0), ((1, 0, 0), s1), ((0, 0, -1), -eave), ((0, -p, 1), eave - p * (tf - o)), ((0, p, 1), eave + p * (tf + dp + o))], p


# ---- the lane's things, in metres: the far houses, the fence, the lamps and the bicycle

LAMP_HEIGHT, LANTERN = 2.6, 0.5          # a lamp's post to the lantern's foot; the lantern's height
NONE = np.zeros((N, N), bool)


def wall_tex(s, y, dy, seed):
    """Weathered cedar shingle on a wall: courses 0.3 m high, each course of shingles 0.2-0.3 m wide set at its own places, every shingle its own silver-grey tone; where a course is two
    pixels or more its lower edge is drawn one pixel deep, a little darker, jittered along the wall. Returns steps to add to the wall's tone."""
    k = np.floor(y / 0.3 + 0.3 * vn(s / 0.5, 0 * s, 1.0, seed))
    ka = np.floor((y + dy) / 0.3 + 0.3 * vn(s / 0.5, 0 * s, 1.0, seed))
    edge = (ka != k) & (dy < 0.16)
    u = s / (0.2 + 0.1 * _hash(k, 0 * k, seed + 4)) + _hash(k, 0 * k, seed + 1) * 3.0
    shingle = _hash(k, np.floor(u), seed + 2)
    fine = dy < 0.2
    return np.where(fine, 0.8 * (shingle - 0.5) - 0.35 * edge, 0.0) + 0.4 * (vn(s / 0.9, y / 1.4, 1.0, seed + 3) - 0.5)


def openings(T, on, s, y, ds, dy, h, lift):
    """Windows, a door and their white casings on a house front (`on`: its pixels; s, y: the front's measures there; ds, dy: one pixel's footprint; lift: the lamps' light there).
    Lit windows are warm (ma_candle, the upper sash a little dimmer, one sash bar 2.4 steps darker across the middle row and no upright, so no + anywhere); dark ones slate with a glint
    of fog on the top row. Casings only where a pixel is under 0.2 m. Returns the lit pixels and each light's (s, y, step)."""
    lit, out = np.zeros((N, N), bool), []
    fine = ds < 0.2
    e, ev = np.maximum(0.1, 0.9 * ds), np.maximum(0.1, 0.9 * dy)
    for w0, w1, y0, y1, st in h['windows']:
        glass = on & (s >= w0) & (s < w1) & (y >= y0) & (y < y1)
        case = on & fine & (s >= w0 - e) & (s < w1 + e) & (y >= y0 - ev) & (y < y1 + ev) & ~glass
        T.put(case, 'ma_clapboard', whole(2.6 + lift, 2))
        if st is None:
            T.put(glass, 'ma_slate', 0.9)
            T.put(glass & (y + dy >= y1), 'ma_fog', 2.2)
            continue
        mid = (y0 + y1) / 2.0
        T.put(glass, 'ma_candle', whole(st - 0.6 * (y > mid), 2))
        T.put(glass & (np.abs(y - mid) < 0.5 * dy) & (dy < 0.3), 'ma_candle', st - 2.4)
        lit |= glass
        out.append(((w0 + w1) / 2.0, mid, st))
    if h.get('door'):
        d0, d1, paint, step = h['door']
        leaf = on & (s >= d0) & (s < d1) & (y < 2.1)
        fan = on & (s >= d0) & (s < d1) & (y >= 2.1) & (y < 2.4)
        case = on & fine & (s >= d0 - e) & (s < d1 + e) & (y < 2.4 + ev) & ~leaf & ~fan
        T.put(case, 'ma_clapboard', whole(2.6 + lift, 2))
        T.put(leaf, paint, whole(step + 0.4 * lift, 2))
        T.put(fan, 'ma_candle', 5.6)
        lit |= fan
        out.append(((d0 + d1) / 2.0, 2.25, 5.6))
    return lit, out


def lamp_light(P, lamps, nrm=None, reach=3.2):
    """How far the lamps lift a surface at the places P (s, t, y arrays), in ramp steps: each lamp's light falls off over about 3 m; on a wall (nrm: its outward normal) only where it
    faces the lamp."""
    up = np.zeros((N, N))
    for ls, lt, strength in lamps:
        dv = np.stack([P[0] - ls, P[1] - lt, P[2] - (LAMP_HEIGHT + LANTERN / 2)])
        d = np.sqrt((dv ** 2).sum(0))
        face = 1.0
        if nrm is not None:
            face = np.clip(-(nrm[0] * dv[0] + nrm[1] * dv[1] + nrm[2] * dv[2]) / np.maximum(d, 1e-6), 0, 1) ** 0.5
        up = up + strength * face * np.exp(-(d / reach) ** 2)
    return up


def window_light(P, spots, reach=1.3):
    """The warm light lit windows throw on what is near them (P: places; spots: (s, t, y, step)), in steps."""
    up = np.zeros((N, N))
    for ws, wt, wy, st in spots:
        d = np.sqrt((P[0] - ws) ** 2 + (P[1] - wt) ** 2 + ((P[2] - wy) * 0.8) ** 2)
        up = up + 0.25 * (st - 4.0) * np.exp(-(d / reach) ** 2)
    return up


def stones(s, t, cell, seed):
    """The stone each lane place lies on: rounded fieldstones on a jittered grid `cell` m apart, of unlike sizes (a weighted distance). Returns the stone's (i, j), the distance to its
    middle and to the next stone's, in cells."""
    gs, gt = s / cell, t / cell
    i0, j0 = np.floor(gs), np.floor(gt)
    f1, f2 = np.full(gs.shape, 9.0), np.full(gs.shape, 9.0)
    si, sj = np.zeros(gs.shape), np.zeros(gs.shape)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            ci, cj = i0 + di, j0 + dj
            px = ci + 0.15 + 0.7 * _hash(ci, cj, seed)
            py = cj + 0.15 + 0.7 * _hash(ci, cj, seed + 1)
            d = np.hypot(gs - px, gt - py) / (0.8 + 0.4 * _hash(ci, cj, seed + 2))
            nearer = d < f1
            f2 = np.where(nearer, f1, np.minimum(f2, d))
            si, sj = np.where(nearer, ci, si), np.where(nearer, cj, sj)
            f1 = np.where(nearer, d, f1)
    return si, sj, f1, f2


def cobbles(T, cam, on, P, lamps, cell=0.42, seed=31):
    """The cobbled lane: rounded fieldstones about 0.4 m across (a little larger than most, so that they read), of unlike sizes, grey granite and a few pink-grey, laid in the ground's own
    plane. Where a stone is two rows or more, each pixel's stone is found at its middle: a one-pixel dark joint along each stone's lower and right edge, its top row lit (the rounded top
    catching the fog's light), its body by its own tone. Farther off, where stones are smaller than that, nine samples a pixel average into the lane's tone with the joints' darkness in
    it. The lamps' pools lift the stones, and the lit top of a few stones near each lamp takes a pale warm glint."""
    s, t = P[0], P[1]
    si, sj, f1, f2 = stones(s, t, cell, seed)
    sid = si * 1009.0 + sj
    z = (s - cam.o[0]) * cam.sn + (t - cam.o[1]) * cam.c
    rows_per = cell * cam.f * cam.eye / np.maximum(z, 0.5) ** 2
    crisp = on & (rows_per >= 1.7)
    other = lambda dy_, dx_: np.roll(np.roll(sid, dy_, 0), dx_, 1) != sid
    joint = crisp & (other(-1, 0) | other(0, -1))
    rim = crisp & other(1, 0) & ~joint
    tone = 2.1 + 1.0 * (_hash(si, sj, seed + 3) - 0.5)
    pink = _hash(si, sj, seed + 4) > 0.7
    # far off: the average of nine samples
    acc = np.zeros((N, N))
    for ox in (-1 / 3, 0, 1 / 3):
        for oy in (-1 / 3, 0, 1 / 3):
            dx = (XX + 0.5 + ox - cam.cx) / cam.f
            dy = -(YY + 0.5 + oy - cam.h) / cam.f
            ls = np.where(dy < -1e-9, cam.eye / np.maximum(-dy, 1e-9), 1e4)
            a, b, g1, g2 = stones(cam.o[0] + ls * (dx * cam.c + cam.sn), cam.o[1] + ls * (-dx * cam.sn + cam.c), cell, seed)
            acc += np.where(g2 - g1 < 0.22, 0.6, 2.1 + 1.0 * (_hash(a, b, seed + 3) - 0.5) + 0.5 * (g1 < 0.5))
    far = acc / 9.0
    up = lamp_light(P, lamps)
    step = np.where(crisp, tone + 0.9 * rim - 0.3 * (f1 > 0.6), far) + 1.1 * up
    step = np.where(joint, 0.5 + 0.5 * up, step)
    T.put(on & ~(pink & crisp), 'ma_cobble', whole(step, 2))
    T.put(on & pink & crisp & ~joint, 'ma_granite', whole(step - 0.3, 2))
    # the damp stones under each lamp: its light runs down the lane toward us in a broken streak (its mirror image would lie below the lamp's foot, at the eye's height under the
    # ground), lifting the tops of the stones in a band 3 px wide and putting a pale warm glint on the lit top of a few; the joints stay dark, so the streak is broken stone by stone
    for ls, lt, strength in lamps:
        c, foot, zl = cam.project(ls, lt, 0.0)
        if cam.f / zl < 6.0:
            continue                                     # a far lamp's streak would be a pale stick: its pool alone
        mirror = cam.h + cam.f * (LAMP_HEIGHT + LANTERN / 2 + cam.eye) / zl
        span = max(4.0, mirror - foot)
        run = np.exp(-((YY - mirror) / (0.8 * span)) ** 2) * (YY > foot + 2) * np.clip(1.0 - np.abs(XX + 0.5 - c) / 2.2, 0, 1)
        wet = on & crisp & (run > 0.08) & ~joint
        T.lift(wet, 2.4 * run * strength / 2.4)
        glint = wet & rim & (run > 0.3) & (_hash(si, sj, seed + 5) > 0.3)
        T.put(glint, 'ma_nantucket_moon', whole(4.4 + 2.4 * run, 4))
    # and a few stones in each lamp's pool, off the streak, catch a glint at the middle of their lit top
    mid_col = np.abs(XX - np.round(_stone_mid(sid, rim))) < 0.5
    T.put(rim & mid_col & (_hash(si, sj, seed + 6) > 0.8) & (up > 0.5), 'ma_nantucket_moon', 5.0)
    return crisp


def _stone_mid(sid, rim):
    """For each pixel, the middle column of the lit top row of its stone (where it has one)."""
    out = np.full((N, N), -9.0)
    ys, xs = np.nonzero(rim)
    groups = {}
    for y, x in zip(ys, xs):
        groups.setdefault((int(y), float(sid[y, x])), []).append(int(x))
    for (y, key), cols in sorted(groups.items()):
        m = (min(cols) + max(cols)) / 2.0
        for x in cols:
            out[y, x] = np.floor(m)
    return out


def ground(T, cam, W, P, on, lamps, spots):
    """The ground: the cobbled lane up to the far curb, a granite curb, the far brick sidewalk, dark dooryards behind the fences and between the houses."""
    s, t = P[0], P[1]
    L = W['lane']
    cobbles(T, cam, on & (t < L['curb']), P, lamps, cell=L.get('cell', 0.42))
    up = lamp_light(P, lamps) + window_light(P, spots)
    T.put(on & (t >= L['curb']) & (t < L['walk']), 'ma_granite', whole(2.4 + up, 2))
    back = np.full((N, N), 99.0)
    for h in W['houses']:
        front = W['fence']['t'] if h.get('fenced') else h['t']
        back = np.where((s >= h['s0'] - 0.3) & (s <= h['s1'] + 0.3), front, back)
    back = np.where(back > 90, L['walk'] + 1.0, back)
    walk = on & (t >= L['walk']) & (t < back)
    course = (np.floor(t / 0.11) % 2 == 0) & (vn(s / 0.4, t / 0.11, 1.0, 41) > 0.5)
    T.put(walk, 'ma_brick', whole(0.4 + 0.4 * (vn(s / 0.3, t / 0.2, 1.0, 43) - 0.5) - 0.3 * course + up, 2))
    T.put(on & (t >= back), 'ma_pine', whole(0.9 + 0.4 * (vn(s / 0.4, t / 0.4, 1.0, 47) - 0.5) + 0.6 * up, 2))


def houses(T, cam, W, best, lamps):
    """Every house front, side, roof and chimney where it is the nearest thing a pixel sees (best: {key: mask}). Returns the lit windows' places for their light."""
    spots = []
    for i, h in enumerate(W['houses']):
        seed = 3 + 7 * i
        s, y, lam, ds, dy = cam.plane_t(h['t'])
        P = cam.at(lam)
        front = best.get(('body', i, 2), NONE) | (best.get(('roof', i, 0), NONE) if h['kind'] == 'gable' else NONE)
        up = lamp_light(P, lamps, nrm=(0, -1, 0))
        T.put(front, 'ma_shingle', whole(h['wall'] + wall_tex(s, y, dy, seed) + 0.5 * np.clip((2.4 - y) / 2.4, 0, 1) + up, 2))
        # white trim: corner boards, a frieze under the eaves of a long front, the rakes of a gable end; a brick foundation
        e = np.maximum(0.16, 0.9 * ds)
        trim = front & ((s < h['s0'] + e) | (s > h['s1'] - e))
        if h['kind'] == 'long':
            trim |= front & (y > h['eave'] - np.maximum(0.28, 0.9 * dy))
        else:
            _, p = roof_solid(h)
            top = h['eave'] + p * np.minimum(s - (h['s0'] - 0.25), (h['s1'] + 0.25) - s)
            trim |= front & (y > h['eave']) & ((y > top - np.maximum(0.3, 1.1 * dy)) | (s < h['s0']) | (s > h['s1']))
        T.put(trim, 'ma_clapboard', whole(2.4 + 0.8 * up, 2))
        T.put(front & (y < 0.3) & ~trim, 'ma_brick', whole(1.0 + 0.5 * up, 2))
        lit, g = openings(T, front & ~trim, s, y, ds, dy, h, 0.8 * up)
        mine = [(ws, h['t'] - 0.3, wy, st) for ws, wy, st in g]
        spots += mine
        wl = window_light(P, mine, reach=0.9)
        T.lift(front & ~lit & (wl > 0.05), wl)
        # its left side, seen in the gap before it: shingle in shade, a corner board at the front
        ts, ys, ls, dts, dys = cam.plane_s(h['s0'])
        side = best.get(('body', i, 0), NONE) | (best.get(('roof', i, 0), NONE) if h['kind'] == 'long' else NONE)
        T.put(side, 'ma_shingle', whole(h['wall'] - 0.9 + wall_tex(ts, ys, dys, seed + 5) + 0.6 * lamp_light(cam.at(ls), lamps, nrm=(-1, 0, 0)), 2))
        T.put(side & (ts < h['t'] + np.maximum(0.16, 0.9 * dts)), 'ma_clapboard', 2.0)
        # roof slopes: dark weathered shingle; the soffit under the eaves in shade
        for f in (3, 4):
            m = best.get(('roof', i, f), NONE)
            T.put(m, 'ma_slate', whole(1.3 + 0.4 * (vn(XX / 2.0, YY, 1.0, seed + 9) - 0.5) - 0.3 * (f == 4), 2))
        T.put(best.get(('roof', i, 2), NONE), 'ma_clapboard', 1.4)
        ch = best.get(('chimney', i, 2), NONE) | best.get(('chimney', i, 0), NONE)
        T.put(ch, 'ma_brick', whole(1.4 + 0.4 * (vn(XX, YY, 1.0, seed + 11) - 0.5), 2))
        T.put(best.get(('chimney', i, 5), NONE), 'ma_brick', 0.8)
    return spots


def fence(T, cam, W, best, lamps, spots):
    """The white board fence before the near house: boards 0.15 m wide of slightly unlike tone (no dark seams, so the bicycle's tubes cross nothing), posts a little paler every 2.4 m, a
    cap rail lit along its top, a darker kick board at its foot; white paint at night in fog is a lilac grey."""
    F = W['fence']
    m = best.get(('fence', 0, 2), NONE)
    s, y, lam, ds, dy = cam.plane_t(F['t'])
    P = cam.at(lam)
    up = lamp_light(P, lamps, nrm=(0, -1, 0)) + window_light(P, spots)
    board = np.floor(s / 0.15)
    post = ((s - F['s0']) % 2.4) < np.maximum(0.12, 0.9 * ds)
    tone = 2.4 + 0.5 * (_hash(board, 0 * board, 51) - 0.5) + 0.4 * post - 0.6 * np.clip((0.9 - y) / 0.9, 0, 1) + up
    T.put(m, 'ma_clapboard', whole(tone, 2))
    T.put(m & (y > F['height'] - np.maximum(0.1, 0.9 * dy)), 'ma_clapboard', whole(3.8 + up, 2))
    T.put(m & (y < 0.15), 'ma_clapboard', whole(1.4 + 0.5 * up, 2))
    T.put(best.get(('fence', 0, 5), NONE), 'ma_clapboard', 4.0)


def look(cam, W):
    """What each pixel sees first: {key + (face,): mask} for every solid's faces, the depth (along the axis) of the nearest thing (inf for the open fog), and the ground's mask."""
    solids = []
    for i, h in enumerate(W['houses']):
        solids.append((('body', i), boxs(h['s0'], h['s1'], h['t'], h['t'] + h['depth'], 0.0, h['eave'])))
        solids.append((('roof', i), roof_solid(h)[0]))
        if h.get('chimney'):
            c0, c1, t0, t1, top = h['chimney']
            solids.append((('chimney', i), boxs(c0, c1, t0, t1, h['eave'], top)))
    F = W['fence']
    solids.append((('fence', 0), boxs(F['s0'], F['s1'], F['t'], F['t'] + 0.05, 0.0, F['height'])))
    best_lam, best_k, faces = cam.ground(), np.full((N, N), -1), np.full((N, N), -1)
    for k, (key, planes) in enumerate(solids):
        hit, lam, face = cam.solid(planes)
        nearer = hit & (lam < best_lam)
        best_lam, best_k, faces = np.where(nearer, lam, best_lam), np.where(nearer, k, best_k), np.where(nearer, face, faces)
    best = {}
    for k, (key, _) in enumerate(solids):
        for f in range(6):
            m = (best_k == k) & (faces == f)
            if m.any():
                best[key + (f,)] = m
    return best, best_lam, (best_k == -1) & np.isfinite(best_lam)


# ---- the bicycle, leaning on the fence with no rider, seen from the side with its front to the right: two wheels as rings, their hubs joined to the frame; the frame's triangle
# (top tube, seat tube and down tube meeting at the crank), seat and chain stays, the fork; the saddle up behind, the handlebars rising at the front with a wicker basket hung on them,
# faded hydrangeas in it. o tyre, h hub, f frame, s saddle, g bars and stem, G a grip, B the basket's rim and lit side, b wicker, k its weave in shade (in rows, never two dots side by
# side), l hydrangea, L its paler heads, p crank and pedal
BIKE_ART = ['...........Gg..lLl.',
            '.............gBBBBB',
            '....ssss.....gbbbbB',
            '......f......fkkkbB',
            '......ffffffff.....',
            '.....ff......f.....',
            '..oooff.....f.foo..',
            '.o..fo.f...f.of..o.',
            'o...f.of..f.o..f..o',
            'o..h..of.f..o..h..o',
            'o...fffff...o.....o',
            '.o...o..pp...o...o.',
            '..ooo.........ooo..']
BIKE_FACE = ['.........Gg..lL.',
             '...........gBBBB',
             '.....sss...gkkkB',
             '......ffffff....',
             '.....ff....f....',
             '.ooof.f...fofoo.',
             'o...fo.f.fo.f..o',
             'o..f.o.ff.o..f.o',
             'o.hfffff..o..h.o',
             'o....o..p.o....o',
             '.oooo..pp..oooo.']


def bike(T, rows, x0, foot, lit=1.0):
    T.sprite(rows, x0, foot, {'o': ('ma_steel', 0.6), 'h': ('ma_steel', 3.0), 'f': ('ma_cloth_red', 2.4 + 0.4 * lit),
                              's': ('ma_wood', 1.0), 'g': ('ma_steel', 3.2 + 0.6 * lit), 'G': ('ma_wood', 1.4), 'B': ('ma_oak', 3.4 + 0.8 * lit), 'b': ('ma_oak', 2.6),
                              'k': ('ma_oak', 1.6), 'l': ('ma_candy_lilac', 2.6), 'L': ('ma_candy_lilac', 4.0), 'p': ('ma_steel', 2.2)})


# ---- fog, moons and lamps, laid in colour over the painted scene

def bank_field(p, seed=61):
    """The fog's ragged banks at pose p, 0..1: soft-edged patches stretched along the lane, drifting right 0.75 px a pose. Two drawings of the same noise, one a loop's drift behind the
    other, are blended across the loop so that it closes; the blend thins the banks a little mid-loop and they thicken again."""
    v, n = 0.75, float(BEATS)
    u = p / n
    def field(off):
        x = XX - off
        return 0.62 * vn(x / 11.0, YY / 4.0, 1.0, seed) + 0.38 * vn(x / 4.5, YY / 2.2, 1.0, seed + 1)
    nz = (1 - u) * field(v * p) + u * field(v * (p - n))
    return np.clip((nz - 0.38) / 0.32, 0, 1) ** 1.3


def fog(im, dist, bank, stops, near=2.5, reach=11.0):
    """Lay the fog over the painted scene: each pixel mixes toward the fog's colour (steps of ma_fog by row, a bank a little paler) by 1 - exp(-(d - near) / reach), d its distance in
    metres, a bank thickening it beyond about 4 m (the banks pass down the lane, not between us and the fence); the open fog, where nothing is seen, is the fog's colour alone."""
    rows = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    col = colours('ma_fog', whole(rows + 0.55 * bank, 4))
    a = 1 - np.exp(-np.maximum(0, dist - near) / reach * (0.75 + 1.1 * bank * np.clip((dist - 4.0) / 6.0, 0, 1)))
    a = np.where(np.isfinite(dist), a, 1.0)[..., None]
    return im * (1 - a) + col * a


def moon(im, x, y, r, strength):
    """A lamp's glow in the fog: a round soft disc, flat across its middle and fading over about a pixel and a half at its rim, a little brighter toward the lantern, coloured along
    ma_nantucket_moon from the fog's own blue grey to warm cream (never olive)."""
    d = np.hypot(XX + 0.5 - x, YY + 0.5 - y)
    disc = 1.0 / (1.0 + np.exp((d - r) / 0.55))
    core = np.exp(-(d / (0.5 * r)) ** 2)
    step = whole(np.clip(2.0 + strength * (3.6 * disc + 2.6 * core), 0, 9.8), 4)
    a = np.clip(strength * (0.75 * disc + 0.25 * core), 0, 0.95)[..., None]
    return im * (1 - a) + colours('ma_nantucket_moon', step) * a


def lamp(im, cam, s, t, haze):
    """A lamp on the far sidewalk: one upright black post (no arm), a lantern of glass as wide as its cap with a collar under it, the fog over it by its distance (haze(z): 0..1).
    Returns the lantern's middle (column, row)."""
    cx, foot, z = cam.project(s, t, 0.0)
    _, top, _ = cam.project(s, t, LAMP_HEIGHT + LANTERN)
    _, base, _ = cam.project(s, t, LAMP_HEIGHT)
    c = int(round(cx - 0.5))
    a = haze(z)
    top, base = int(round(top)), int(round(base))

    def put(x0, x1, y0, y1, colour):
        for yy in range(max(0, int(round(y0))), min(N, int(round(y1)) + 1)):
            for xx in range(max(0, x0), min(N, x1 + 1)):
                im[yy, xx] = colour * (1 - a) + im[yy, xx] * a
    steel, steel_lit = colours('ma_steel', np.array(1.0)), colours('ma_steel', np.array(2.0))
    glass, core = colours('ma_candle', np.array(8.4)), colours('ma_candle', np.array(9.4))
    put(c, c, base + 1, foot - 0.5, steel)
    if cam.f / z >= 5.0:
        put(c - 1, c + 1, base, base, steel_lit)                       # the collar
        put(c - 1, c + 1, top + 1, base - 1, glass)
        put(c, c, top + 2, base - 2, core)
        put(c - 1, c + 1, top, top, steel_lit)                         # the cap, as wide as the glass
    else:
        put(c, c, top + 1, base, glass)
        put(c, c, top, top, steel_lit)
    return c + 0.5, (top + base) / 2.0 + 0.5


# ---- the plan of each version: the camera and the lane's things, in metres

def _row(kind, s0, s1, t, eave, ridge, wall, windows, door=None, chimney=None, fenced=False, depth=None):
    return dict(kind=kind, s0=s0, s1=s1, t=t, depth=depth or (8.0 if kind == 'gable' else 7.0), eave=eave, ridge=ridge, wall=wall, windows=windows, door=door,
                chimney=chimney, fenced=fenced)


# each house: (kind, s0, s1, front t, eaves, ridge, wall step, windows (s0, s1, sill, head, lit step or None), door (s0, s1, paint ramp, step), chimney (s0, s1, t0, t1, top))
ART_HOUSES = [
    _row('gable', -1.6, 6.3, 5.9, 6.0, 9.4, 2.0, [(1.9, 2.8, 0.8, 2.4, 6.6), (4.4, 5.3, 0.8, 2.4, None), (1.9, 2.8, 3.6, 5.2, None), (4.4, 5.3, 3.6, 5.2, 6.4)], fenced=True),
    _row('long', 6.9, 12.8, 4.65, 5.6, 8.4, 2.2, [(7.5, 8.4, 0.8, 2.4, None), (10.9, 11.8, 0.8, 2.4, 6.4), (7.5, 8.4, 3.4, 4.9, 6.2), (9.2, 10.1, 3.4, 4.9, None),
                                                (10.9, 11.8, 3.4, 4.9, None)], door=(8.9, 9.9, 'ma_hull', 1.6), chimney=(9.3, 10.3, 7.6, 8.6, 8.9)),
    _row('gable', 13.6, 19.2, 5.6, 6.0, 9.2, 2.1, [(14.3, 15.2, 0.8, 2.4, 6.4), (17.4, 18.3, 0.8, 2.4, None), (14.3, 15.2, 3.6, 5.2, None), (17.4, 18.3, 3.6, 5.2, 6.2),
                                                  (15.9, 16.6, 6.6, 7.6, None)], door=(15.8, 16.8, 'ma_cloth_red', 1.6)),
    _row('long', 19.9, 26.0, 4.65, 5.6, 8.4, 2.2, [(20.6, 21.5, 0.8, 2.4, 6.4), (23.8, 24.7, 3.4, 4.9, 6.2)], door=(22.4, 23.4, 'ma_hull', 1.6), chimney=(22.8, 23.8, 7.6, 8.6, 8.9)),
    _row('gable', 26.8, 33.0, 5.4, 6.0, 9.2, 2.1, [(27.6, 28.5, 0.8, 2.4, None), (30.8, 31.7, 3.6, 5.2, 6.2)]),
    _row('long', 33.8, 41.0, 4.65, 5.6, 8.4, 2.2, [(35.0, 35.9, 0.8, 2.4, 6.2)], chimney=(37.0, 38.0, 7.6, 8.6, 8.9)),
]
# on the face the houses stand back behind deeper dooryards and their roofs are lower, so that every roof stays under the clock
FACE_HOUSES = [
    _row('gable', -1.6, 4.9, 9.12, 5.0, 7.1, 2.0, [(0.6, 1.5, 0.8, 2.4, None), (3.2, 4.1, 0.8, 2.4, 6.6), (0.6, 1.5, 3.2, 4.6, 6.4), (3.2, 4.1, 3.2, 4.6, None)], fenced=True),
    _row('long', 5.6, 11.6, 8.12, 5.4, 7.4, 2.2, [(6.2, 7.1, 0.8, 2.4, None), (9.6, 10.5, 0.8, 2.4, 6.4), (6.2, 7.1, 3.2, 4.7, 6.2), (7.9, 8.8, 3.2, 4.7, None),
                                               (9.6, 10.5, 3.2, 4.7, None)], door=(7.6, 8.6, 'ma_hull', 1.6)),
    _row('gable', 12.4, 17.8, 8.72, 5.6, 8.0, 2.1, [(13.1, 14.0, 0.8, 2.4, 6.4), (16.0, 16.9, 0.8, 2.4, None), (13.1, 14.0, 3.4, 4.9, None), (16.0, 16.9, 3.4, 4.9, 6.2)],
          door=(14.4, 15.4, 'ma_cloth_red', 1.6)),
    _row('long', 18.6, 24.6, 8.12, 5.4, 7.4, 2.2, [(19.3, 20.2, 0.8, 2.4, 6.4), (22.4, 23.3, 3.2, 4.7, 6.2)], door=(21.0, 22.0, 'ma_hull', 1.6)),
    _row('gable', 25.4, 31.4, 8.72, 5.6, 8.0, 2.1, [(26.2, 27.1, 0.8, 2.4, None), (29.4, 30.3, 3.4, 4.9, 6.2)]),
    _row('long', 32.2, 39.4, 8.12, 5.4, 7.4, 2.2, [(33.4, 34.3, 0.8, 2.4, 6.2)]),
]

PLAN = {
    True: dict(
        cam=dict(f=48.0, horizon=32, phi=45.0, at=(0.0, 0.0)),
        world=dict(houses=ART_HOUSES, fence=dict(s0=-1.0, s1=6.4, t=4.45, height=1.1), lane=dict(curb=3.45, walk=3.65)),
        fog=[(0, 1.3), (18, 1.9), (32, 2.7), (64, 2.7)],
        lamps=[(5.6, 3.62, 2.4), (14.2, 3.62, 2.0)],         # (s, t, light) on the far sidewalk
        moons=[8.0, 4.2],                                    # each moon's radius in px
        bike=(1.7, 4.25, BIKE_ART),                          # the rear hub's s and t; the sprite
    ),
    False: dict(
        cam=dict(f=40.0, horizon=46, phi=45.0, at=(0.3, -0.38)),
        world=dict(houses=FACE_HOUSES, fence=dict(s0=-1.0, s1=5.2, t=4.45, height=1.1), lane=dict(curb=3.45, walk=3.65, cell=0.5)),
        fog=[(0, 1.2), (26, 1.9), (46, 2.7), (64, 2.7)],
        lamps=[(5.2, 3.62, 2.4), (13.4, 3.62, 2.0)],
        moons=[6.0, 3.4],
        reach=13.0,
        bike=(1.35, 4.25, BIKE_FACE),
    ),
}


def calm_mask():
    """1 where the face may change, 0 beside the clock (x 10-54, rows 0-27), fading over four pixels between."""
    d = np.hypot(np.maximum(np.maximum(10 - XX, XX - 54), 0), np.maximum(YY - 27, 0))
    return np.clip(d / 4.0, 0, 1)


def scene(art, p=0):
    """The finished colour picture at pose p, an array 64 x 64 x 3."""
    P_ = PLAN[art]
    cam, W, lamps = Street(**P_['cam']), P_['world'], P_['lamps']
    best, lam, gnd = look(cam, W)
    T = Tones()
    spots = houses(T, cam, W, best, lamps)
    fence(T, cam, W, best, lamps, spots)
    ground(T, cam, W, cam.at(np.where(np.isfinite(lam), lam, 1.0)), gnd, lamps, spots)
    dist = np.where(np.isfinite(lam) & (T.step >= 0), lam * cam.norm, np.inf)
    # the bicycle against the fence
    bs, bt, rows = P_['bike']
    bx, bfoot, bz = cam.project(bs + 0.55, bt, 0.0)
    before = T.step.copy()
    bike(T, rows, int(round(bx - len(rows[0]) / 2.0)), int(round(bfoot - 0.5)))
    dist = np.where(T.step != before, bz * 1.02, dist)
    uncross(T, keep=T.isa('ma_candle', 'ma_nantucket_moon'))
    im = np.zeros((N, N, 3))
    T.lay(im)
    bank = bank_field(p)
    im = fog(im, dist, bank, P_['fog'], reach=P_.get('reach', 11.0))
    for i, (ls, lt, _) in enumerate(lamps):
        cx, cy, z = cam.project(ls, lt, LAMP_HEIGHT + LANTERN / 2)
        k = float(bank[int(np.clip(cy, 0, N - 1)), int(np.clip(cx, 0, N - 1))])
        im = moon(im, cx, cy, P_['moons'][i] * (0.94 + 0.12 * k), 0.62 + 0.18 * k)
    for ls, lt, _ in lamps:
        lamp(im, cam, ls, lt, lambda z: 1 - np.exp(-max(0.0, z * 1.05 - 2.5) / P_.get('reach', 11.0) * 0.9))
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:
            m = calm_mask()[..., None]
            poses = {p: (poses[0] + m * (im - poses[0])).round() for p, im in poses.items()}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fog')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_fog', i / 10))) for t in TEXT_LIGHT for i in range(0, 26)) >= 4.55
    skies = {'nantucket fog': [(y, pk.shade('ma_fog', s)) for y, s in PLAN[False]['fog'][:2]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
