"""gingerbread-cottages: tiny wooden cottages in candy colours with lacy trim around a green on Martha's Vineyard at dusk, rocking chairs on the porches, lanterns lit, leaves drifting down;
Massachusetts, on a 64x64 LED panel.

The picture. Dusk in the late October in Wesleyan Grove at Oak Bluffs, looking across the green at the cottages that ring it. Each is a narrow front-gabled cottage of a storey and a half, about
twice as tall as it is wide, the gable steep, painted a candy colour (pink, mint, lilac, lemon, sky blue) with its trim in white or a second candy colour: a bargeboard along both rakes with a row
of round scallops hanging from it, mirrored about the apex with a short drop under it, a scalloped valance under the porch roof, square corner posts at the porch's two ends, double doors (the
right leaf open on a lit hall), one window beside the doors and one in the gable, each with one sash bar. Lanterns hang on iron hooks under the porch eaves, and rocking chairs stand on the
porches, two with someone sitting in them. Oaks of the grove stand dark behind the roofs; in the art a near oak on the green frames the right edge. The green is open mown lawn, a few leaves lying
on it. Above, the sky deepens from rose low on the left to violet overhead.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The two sitters rock slowly, each on its own 16-pose rock (upright, back, upright, forward); the lanterns breathe
slowly, each its own phase; a few gold and red leaves drift down 2 rows a pose with a slow sway, each round a lap of 72 rows so that it leaves at the foot as it comes in at the top. Frame 0: the
lanterns at their brightest, the sitters upright.

The face. The sky holds the clock and the date; five cottages stand under it with their apexes at rows 23-27, the outer two nearer, as the cottages ring the green; leaves fall only in the side
columns above row 29.

Scale (a person 1.7 m; the cottages 4-4.4 m wide, their apexes 8.8 m up, as Wesleyan Grove's are about twice as tall as wide; a rocking chair 1.1 m tall). One pinhole camera per version, the eye
1.7 m up and level. Art: f = 48 px a metre at 1 m, horizon on row 42; the cottages 10 m away (4.8 px a metre: 21 px wide, the ground on row 50, side walls 5.2 m on row 25, the porch roof 3.0 m on
row 36, the apex on row 8); a chair 6-7 rows, a sitter's head 2 px; the near oak 4 m away, its trunk 0.4 m (5 px). Face: f = 44, horizon on row 46; the middle three 16 m away (2.75 px a metre:
11 px, the ground on row 51, apex row 27), the outer two 13.5 m (13 px, ground row 52, apex row 23).

Ramps (ma_*) from the opener (salem_halloween_street.py on massachusetts-a), copied as they are, and two of this design's own: ma_cottages_sky (candy sky blue paint) and ma_cottages_lawn (the green
at dusk). Helpers copied from the opener: `Tones`, `poly`, `box`, `uncross`, `curve`, `vn`, `ease`, `whole`, `colours`, `beat`, `Camera`, `sky`, `stars`, `glow`. Helpers of this design: `tree`
(an oak crown behind the roofs), `oak` (the near oak), `lawn`, `cottage` (a cottage front from its measures in pixels), `bargeboard` (a scalloped trim board mirrored about the apex), `lantern`
(on a hook at a fixed distance), `CHAIR`, `SITTER`, `rocked`, `rock_at` and `chair` (rocking chairs side on), `gap`, `leaves` and `leaf_at` (drifting leaves), `lying`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gingerbread-cottages'
FRAMES, SPEED = 48, 200
META = {"title": "Gingerbread Cottages", "category": "creative",
        "description": "Tiny wooden cottages in candy colours with lacy trim ring a green on Martha's Vineyard at dusk: lanterns glow on the porches, rocking chairs rock slowly and a few autumn leaves "
                       "drift down. #massachusetts #marthasvineyard #pixelart"}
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
})
# this design's own: candy sky-blue cottage paint, and the green at dusk
pk.register_ramps({
    'ma_cottages_sky': pk.make_ramp(['#142440', '#244A78', '#3C78AE', '#6EA6D6', '#A8D0EE', '#EEF6FC']),
    'ma_cottages_lawn': pk.make_ramp(['#0A1612', '#14281C', '#22422A', '#386036', '#5E8448', '#A8C07E']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh')   # quarter steps; the others in half steps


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


# ---- the camera: a pinhole at the eye, looking level; ground at height 0

class Camera:
    """f: px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the lane; the axis on column cx."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def per(self, z):
        return self.f / z

    def depth(self, row):
        """The distance of the ground seen on a row (below the horizon)."""
        return self.f * self.eye / max(1e-6, row + 0.5 - self.h)


# ---- sky

def sky(T, stops, ramp='ma_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), the afterglow low on one side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def stars(T, spots, ramp='ma_night'):
    """Steady stars at hand-laid spots (x, row, step): single pixels, never in a line of three, never behind the clock."""
    for x, y, st in spots:
        T.dot(x, y, ramp, st)


def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)



# ---- this design's own

def loop(p, period):
    """A phase 0..1 that repeats every `period` poses (a whole fraction of the loop)."""
    return (p % period) / float(period)


def breath(p, phase):
    """A lantern's slow breath over 16 poses, 0..1."""
    return 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + phase))


def tree(T, x, y, r, seed=5, ramp='ma_russet', base=1.0, lit=0.8, hang=1.4):
    """An oak's crown behind the cottages at dusk, its top at row y: a ragged mass r px each side of column x, carried down to the ground behind the houses (no trunk shows, so no lollipop);
    a few clumps a step lighter in the last light."""
    rough = 1.2 * (vn(XX / 1.3, YY / 1.3, 1.0, seed) - 0.5)
    top = y + r * (1 - np.sqrt(np.clip(1 - ((XX - x) / r) ** 2, 0, 1))) * hang
    on = (np.abs(XX - x) < r + rough) & (YY >= top + rough)
    T.put(on, ramp, whole(base + lit * (vn(XX / 1.2, YY / 1.2, 1.0, seed + 1) > 0.62) - 0.4 * np.clip((YY - y) / 20.0, 0, 1), 2))
    return on


def oak(T, trunk, crown, seed=23):
    """The near oak on the green: a trunk (x0, x1, top, foot) with a flared foot and a lit edge toward the afterglow, under a ragged crown from a polygon of (x, row) corners, gold and russet in
    clumps, darker inside."""
    x0, x1, top, foot = trunk
    flare = np.clip((YY - (foot - 3)) / 3.0, 0, 1) * 1.6
    on = (XX >= x0 - flare) & (XX <= x1 + flare) & (YY >= top) & (YY <= foot)
    T.put(on, 'ma_wood', whole(1.6 + 0.8 * (vn(XX / 1.0, YY / 4, 1.0, seed) - 0.5), 2))
    T.put(on & (XX < x0 + 1 - flare + 0.5), 'ma_wood', 3.0)
    T.put(on & (vn(XX / 0.8, YY / 3, 1.0, seed + 2) > 0.72), 'ma_wood', 0.8)
    body = poly(crown)
    edge = vn(XX / 1.4, YY / 1.4, 1.0, seed + 4)
    body &= ~(poly(crown) & (edge > 0.78) & ~np.roll(poly(crown), -2, 1))     # a ragged left edge
    clump = vn(XX / 2.2, YY / 2.0, 1.0, seed + 6)
    T.put(body, 'ma_russet', whole(1.2 + 0.8 * (clump > 0.55), 2))
    T.put(body & (clump > 0.7), 'ma_oak', 2.6)
    T.put(body & (vn(XX / 1.1, YY / 1.1, 1.0, seed + 8) > 0.8), 'ma_maple', 2.0)
    return on | body


def lawn(T, top, near, far_step, near_step, warm, seed=31):
    """The green from row `top` down to the panel's foot: mown grass going darker toward us, soft patches, warmed by the porches' lanterns: warm (x, row, reach, lift)."""
    on = YY >= top
    t = np.clip((YY - top) / max(1.0, near - top), 0, 1)
    tex = 0.5 * (vn(XX / 3.0, YY / 1.2, 1.0, seed) - 0.5) + 0.3 * (vn(XX / 1.0, YY, 1.0, seed + 1) > 0.8)
    T.put(on, 'ma_cottages_lawn', whole(far_step + (near_step - far_step) * t + tex, 2))
    for x, y, reach, lift in warm:
        glow(T, x, y, reach, lift, only=on)
    return on


# the cottage's measures in pixels for each scale: the porch deck's rows (its lit edge and a dark skirt under it), the porch roof's rows, the door (w, h), the side window (w, h), the upper window
# (w, h), the valance's scallop period, the bargeboard's thickness and scallop period and depth
SCALE = {
    'art': dict(deck=1, skirt=0, roof=2, door=(5, 9), window=(3, 6), upper=(3, 7), val=3, lobes=(1, 1, 0), skip=3, steps=5),
    'face': dict(deck=1, skirt=1, roof=1, door=(3, 5), window=(2, 3), upper=(3, 4), val=0, lobes=(0,), skip=1, steps=3),
}


def bargeboard(T, x0, x1, ridge, eave, trim, roof, scale):
    """The roof's front edge and its lacy bargeboard along both rakes of a gable from column x0 to x1 (w odd, so the apex is one column): row by row from the apex, the roof's edge two pixels
    wide (the outer one catching the sky), the trim board one pixel inside it, and under the board the scallops, a lobe every few rows that swells inward one or two pixels and comes back,
    so the board's inner edge is a row of rounded scallops, never points. Measured as offsets from the middle column, so both rakes mirror each other exactly. No finial, no cross."""
    S = SCALE[scale]
    c = (x0 + x1) // 2
    half = (x1 - x0) / 2.0 + 0.5
    slope = (eave - ridge) / half
    prof = S['lobes']
    for y in range(ridge, eave + 2):
        e = int(np.floor((y - ridge) / slope + 0.5))
        j = y - ridge - S['skip']
        deep = prof[j % len(prof)] if (j >= 0 and y <= eave - 1) else 0
        for sign in ((1,) if e == 0 else (-1, 1)):
            def at(off, name, st):
                if off >= 0 and off <= half + 0.5:
                    T.dot(c + sign * off, y, name, st)
            at(e + 1, roof[0], roof[1] + 2.0)
            at(e, roof[0], roof[1])
            if y <= eave:
                at(e - 1, trim[0], trim[1])
                for k in range(deep):
                    at(e - 2 - k, trim[0], trim[1] - 1.0 - 0.6 * k)
        if e == 0:
            T.dot(c - 1, y, roof[0], roof[1] + 2.0)


def lantern(T, x, hook, size, lit):
    """A lantern hanging from the porch valance just inside a corner post, on a visible iron hook: the hook's pixel on row `hook`, a dark cap two pixels wide, then the glass two pixels wide
    (three rows in the art, two on the face), its lowest row a warmer amber, always the same distance below the hook; in the art a soft amber halo one pixel round the glass. Returns the
    glass's middle."""
    T.dot(x, hook, 'ma_steel', 2.4)
    if size == 'art':
        T.put(box(x, hook + 1, x + 1, hook + 1), 'ma_steel', 1.2)
        T.put(box(x, hook + 2, x + 1, hook + 3), 'ma_candle', lit)
        T.dot(x + 1, hook + 2, 'ma_candle', lit + 0.4)
        T.put(box(x, hook + 4, x + 1, hook + 4), 'ma_oven', lit - 1.0)
        return x + 0.5, hook + 3.0
    T.put(box(x, hook + 1, x + 1, hook + 2), 'ma_candle', lit)
    T.put(box(x, hook + 2, x + 1, hook + 2), 'ma_oven', lit - 1.0)
    return x + 0.5, hook + 1.5


def halo(T, x, hook, lift, keep):
    """The lantern's soft halo: the pixels round its glass (not its cap) warmed to amber on ma_oven, `lift` steps above the dim; keep: a mask the halo leaves alone (the posts)."""
    ring = (box(x - 1, hook + 2, x + 2, hook + 5) & ~box(x, hook + 2, x + 1, hook + 4)) & ~(box(x - 1, hook + 5, x - 1, hook + 5) | box(x + 2, hook + 5, x + 2, hook + 5)) & ~keep
    T.put(ring, 'ma_oven', 3.0 + 0.8 * lift)


# rocking chairs and their sitters, side on and facing right, as three poses (rocked back, upright, rocked forward): w the chair's frame, W its lit side, r the curved rocker, h hair, s skin, n skin
# lit by the lantern, c shirt, d its shade, p trousers, k shoes
CHAIR = {
    'art': ['.w.....',
            '.w.....',
            '.w.....',
            '.WwwwW.',
            '.w...w.',
            'r.....r',
            '.rrrrr.'],
    'face': ['w...',
             'w...',
             'Www.',
             'rrrr'],
}
SITTER = {
    'art': ['..hh...',
            '.whns..',
            '.wccn..',
            '.wcdc..',
            '.wcppp.',
            '.WwwWp.',
            '.w...pk',
            'r.....r',
            '.rrrrr.'],
    'face': ['.hn.',
             'wcc.',
             'wcp.',
             'Wwwp',
             'rrrr'],
}


def rocked(rows, lean, seat):
    """A chair's rows rocked back (lean -1) or forward (+1): the rows above the seat shift a column, the seat and the legs stay, and the rocker's far end lifts a row."""
    if lean == 0:
        return rows
    out = []
    w = len(rows[0])
    for j, r in enumerate(rows):
        if j < seat:
            r = ('.' + r[:-1]) if lean > 0 else (r[1:] + '.')
        out.append(r[:w])
    if len(rows) >= 3 and rows[-1].strip('.').startswith('r') and w > 4:
        last, above = out[-1], out[-2]
        if lean > 0:            # forward: the back end of the runner lifts
            out[-2] = 'r' + above[1:]
            out[-1] = '.' + last[1:]
        else:
            out[-2] = above[:-1] + 'r'
            out[-1] = last[:-1] + '.'
    return out


def rock_at(p, phase):
    """A slow rock over 16 poses: upright, back, upright, forward, each held three or five poses."""
    q = (p + phase) % 16
    return 0 if q < 3 else -1 if q < 8 else 0 if q < 11 else 1


def chair(T, x, foot, scale, lean=0, sitter=None, flip=False, lit=0.0):
    """A rocking chair standing on the porch floor with its runner on row `foot`, empty or with someone sitting in it (sitter: skin, hair, shirt (ramp, step), trousers (ramp, step))."""
    rows = SITTER[scale] if sitter else CHAIR[scale]
    seat = 4 if (sitter and scale == 'art') else 3 if scale == 'art' else (2 if sitter else 2)
    rows = rocked(rows, lean, seat + (1 if sitter and scale == 'art' else 0))
    legend = {'w': ('ma_clapboard', 4.4 + lit), 'W': ('ma_clapboard', 5.4 + lit), 'r': ('ma_clapboard', 3.6 + lit)}
    if sitter:
        skin, hair, shirt, trousers = sitter
        legend.update(h=('ma_hair', hair), s=('ma_skin', skin), n=('ma_skin', skin + (1.4 if skin < 5 else 0.6) * (0.5 + lit)),
                      c=(shirt[0], shirt[1] + lit), d=(shirt[0], shirt[1] - 0.8), p=(trousers[0], trousers[1] + 0.5 * lit), k=('ma_steel', 0.8))
    T.sprite(rows, x, foot, legend, flip=flip)


def cottage(T, x0, w, foot, eave, porch, ridge, wall, trim, door, roof=('ma_slate', 1.4), scale='art', window=None, upper=None, lantern_at=None, opens=1, lit=7.4, seed=1):
    """A Wesleyan Grove cottage front from column x0, w px wide (odd, so the gable has a middle column): the ground on row `foot`, the side walls' tops on row `eave`, the porch roof on row `porch`,
    the steep gable's apex on row `ridge`. wall: (candy ramp, step) in the dusk light, warming toward the porch; trim: (ramp, step) for the bargeboard, valance, posts, brackets and railing;
    door: (ramp, step) for the double doors (one leaf stands open on a lit hall, on the side `opens`). window: (side -1 or 1, lit step or None) the one ground-floor window; upper: the lit step of
    the one window in the gable (or None, dark). lantern_at: (side -1 or 1) the corner its lantern hangs in: in the art the doors stand in that bay of the porch and the window in the other.
    Returns the lantern (x, hook row, glass middle) or None, the row the chairs stand on, and the porch's railing (for `railing`, drawn after the chairs) or None."""
    S = SCALE[scale]
    ramp, step = wall
    x1 = x0 + w - 1
    c = x0 + w // 2
    half = (x1 - x0) / 2.0 + 0.5
    d = np.abs(XX - c)
    top = ridge + (eave - ridge) / half * d
    low = foot - 1 if scale == 'art' else foot - S['deck'] - S['skirt']           # the wall's lowest row
    # the front wall: the gable triangle and the two storeys under it, faint clapboard courses every second row
    body = (XX >= x0) & (XX <= x1) & (YY >= np.round(top)) & (YY <= low)
    course = (YY % 2 == 0) & (vn(XX / 4.0, YY, 1.0, seed + 5) > 0.35)
    warm = 1.0 * np.clip((YY - porch) / max(1.0, foot - porch), 0, 1) + 0.3 * np.clip((YY - eave) / 8.0, 0, 1)
    T.put(body, ramp, whole(step + 0.25 * (vn(XX / 3.0, YY, 1.0, seed) - 0.5) - 0.5 * course + warm - 0.5 * (YY < eave), 2))
    # corner boards up to the eaves
    T.put(body & ((XX == x0) | (XX == x1)) & (YY >= eave) & (YY < porch), trim[0], trim[1] - 0.6)
    # the gable's window, centred, one sash bar
    uw, uh = S['upper']
    uy = eave - uh // 2 - (1 if scale == 'art' else 0)
    on = box(c - uw // 2, uy, c + uw // 2, uy + uh - 1)
    if upper is None:
        T.put(on, 'ma_slate', 1.0)
        T.put(on & (YY == uy), 'ma_dusk', 3.0)
    else:
        T.put(on, 'ma_candle', whole(upper - 0.6 * (YY < uy + uh / 2), 2))
        T.put(on & (YY == uy + (uh - 1) // 2), 'ma_candle', upper - 2.4)
    T.put(box(c - uw // 2 - 1, uy + uh, c + uw // 2 + 1, uy + uh), trim[0], trim[1] - 0.4)        # the sill
    if scale == 'art':
        lamp, stand, rail = open_porch(T, x0, x1, c, foot, porch, trim, door, roof, window, opens, lantern_at, lit)
    else:
        lamp, stand, rail = face_porch(T, x0, x1, c, foot, porch, trim, door, roof, window, opens, lantern_at, lit, seed), foot - S['skirt'] - S['deck'], None
    # the bargeboard over it all
    bargeboard(T, x0, x1, ridge, eave, trim, roof, scale)
    if scale == 'art':
        T.put(box(c, ridge + 1, c, ridge + 3), trim[0], trim[1])        # the drop under the apex
        T.dot(c, ridge + 4, trim[0], trim[1] - 1.0)
    else:
        T.dot(c, ridge + 1, trim[0], trim[1])
    return lamp, stand, rail


def put_window(T, wx, wy, ww, wh, wl):
    """A ground-floor window, dark (wl None, the sky's glint on its top row) or lit with one sash bar."""
    on = box(wx, wy, wx + ww - 1, wy + wh - 1)
    if wl is None:
        T.put(on, 'ma_slate', 1.0)
        T.put(on & (YY == wy), 'ma_dusk', 3.0)
    else:
        T.put(on, 'ma_candle', whole(wl - 0.6 * (YY < wy + wh / 2), 2))
        if wh >= 4:
            T.put(on & (YY == wy + (wh - 1) // 2), 'ma_candle', wl - 2.4)


def open_porch(T, x0, x1, c, foot, porch, trim, door, roof, window, opens, lantern_at, lit):
    """The art's open porch. A porch roof two rows deep with a two-pixel overhang, its scalloped valance under it; three posts evenly spaced (both corners and the middle), each with a 1 px
    bracket under the valance on each side; the doors in the lantern's bay, the window in the other; the floor one row above the grass on row `foot`, two steps down at the doors. The railing
    is returned for `railing`, so that the chairs stand behind it."""
    S = SCALE['art']
    floor = foot
    T.put(box(x0 - 2, porch - 1, x1 + 2, porch), roof[0], roof[1])
    T.put(box(x0 - 2, porch - 1, x1 + 2, porch - 1), roof[0], roof[1] + 1.8)
    T.put(box(x0 - 1, porch + 1, x1 + 1, porch + 1), trim[0], trim[1])
    dd = np.abs(XX - c)
    T.put(((dd % S['val']) != 1) & (XX >= x0 - 1) & (XX <= x1 + 1) & (YY == porch + 2), trim[0], trim[1] - 1.6)
    posts = (x0, c, x1)
    keep = np.zeros((N, N), bool)
    for px in posts:
        T.put(box(px, porch + 2, px, floor - 1), trim[0], trim[1] - 0.2)
        keep |= box(px, 0, px, N - 1)
        for bx in (px - 1, px + 1):
            T.dot(bx, porch + 2, trim[0], trim[1] - 0.2)        # the valance carried over the bracket, so the post and its brackets make no plus
            T.dot(bx, porch + 3, trim[0], trim[1] - 0.8)
    side = lantern_at or -1
    # the doors in the lantern's bay, a column clear of the lantern and of the middle post
    dw, dh = S['door']
    dx0 = (x0 + 4) if side < 0 else (x1 - 8)
    dtop = floor - dh
    T.put(box(dx0, dtop, dx0 + dw - 1, floor - 1), door[0], door[1])
    mid = dx0 + dw // 2
    T.put(box(mid, dtop, mid, floor - 1), door[0], door[1] - 1.2)                              # the leaves' meeting stile
    hall = box(mid + 2, dtop, dx0 + dw - 1, floor - 1) if opens > 0 else box(dx0, dtop, mid - 2, floor - 1)
    T.put(hall, 'ma_candle', whole(5.4 + 0.8 * (YY < dtop + 3), 2))
    T.put(box(mid + opens, dtop, mid + opens, floor - 1), door[0], door[1] + 0.8)              # the open leaf's edge
    # the window in the other bay, toward its corner
    if window:
        ww, wh = S['window']
        wx = (x0 + 2) if side > 0 else (x1 - 1 - ww)
        put_window(T, wx, dtop + 1, ww, wh, window[1])
    # the floor, a row above the grass, and two steps down to it at the doors
    T.put(box(x0 - 1, floor, x1 + 1, floor), 'ma_wood', 3.6)
    T.put(box(dx0, floor + 1, dx0 + dw - 1, floor + 1), 'ma_wood', 3.2)
    T.put(box(dx0 - 1, floor + 2, dx0 + dw, floor + 2), 'ma_wood', 2.6)
    lamp = None
    if lantern_at:
        lx = (x0 + 1) if side < 0 else (x1 - 2)
        lamp = (lx, porch + 3)
    # the railing: across the window's bay and the rest of the doors' bay, a pixel clear of every post and of the steps
    spans = []
    if side < 0:
        spans += [(c + 2, x1 - 2), (dx0 + dw + 1, c - 2)]
    else:
        spans += [(x0 + 2, c - 2), (c + 2, dx0 - 2)]
    return lamp, floor - 1, dict(spans=[sp for sp in spans if sp[1] >= sp[0]], top=floor - 3, foot=floor - 1, trim=trim, keep=keep)


def railing(T, rail):
    """A low porch railing about a third of the porch's height: a top rail with balusters under it every other pixel, standing on the floor; each span stops a pixel short of the posts, so no
    rail crosses a post."""
    trim = rail['trim']
    for a, b in rail['spans']:
        T.put(box(a, rail['top'], b, rail['top']), trim[0], trim[1] - 0.4)
        for x in range(a, b + 1):
            if (x - a) % 2 == 0:
                T.put(box(x, rail['top'] + 1, x, rail['foot']), trim[0], trim[1] - 1.2)


def face_porch(T, x0, x1, c, foot, porch, trim, door, roof, window, opens, lantern_at, lit, seed):
    """The face's small porch: a porch roof with its valance, posts at the two corners, the doors in the middle, one window beside them, the floor's edge, a dark skirt and steps."""
    S = SCALE['face']
    T.put(box(x0, porch, x1, porch), roof[0], roof[1] + 1.8)
    T.put(box(x0, porch + 1, x1, porch + 1), trim[0], trim[1])
    floor = foot - S['skirt']
    for px in (x0, x1):
        T.put(box(px, porch + 1, px, floor - S['deck']), trim[0], trim[1] - 0.2)
    dw, dh = S['door']
    dx0 = c - dw // 2
    dtop = floor - S['deck'] - dh + 1
    T.put(box(dx0, dtop, dx0 + dw - 1, floor - S['deck']), door[0], door[1])
    T.put(box(c, dtop, c, floor - S['deck']), door[0], door[1] - 1.2)
    T.dot(c + opens, dtop + 1, 'ma_candle', 5.6)
    T.dot(c + opens, dtop + 2, 'ma_candle', 5.2)
    if window:
        ww, wh = S['window']
        wx = (x0 + 1) if window[0] < 0 else (x1 - ww)
        put_window(T, wx, dtop + 1, ww, wh, window[1])
    T.put(box(x0, floor - S['deck'] + 1, x1, floor), 'ma_slate', 4.0)
    T.put(box(x0, floor + 1, x1, foot), 'ma_wood', whole(1.2 + 0.4 * (vn(XX / 1.5, YY, 1.0, seed + 9) - 0.5), 2))
    sw = S['steps']
    for r in range(S['skirt']):
        T.put(box(c - sw // 2 - r, floor + 1 + r, c + sw // 2 + r, floor + 1 + r), 'ma_wood', 3.6 - 0.6 * r)
    if lantern_at:
        return ((x0 + 1) if lantern_at < 0 else (x1 - 2), porch + 2)
    return None


def gap(T, x0, x1, top, foot, seed=4):
    """The dark space between two cottages: the yards and sheds behind, in shade, from row `top` down."""
    T.put(box(x0, top, x1, foot), 'ma_wood', whole(0.8 + 0.5 * (vn(XX / 2, YY / 2, 1.0, seed) - 0.5), 2))


def leaf_at(leaf, p, lap):
    """Where a drifting leaf is at pose p: it falls 2 rows a pose (as a leaf falls at about a metre a second here) round a lap of `lap` rows, swaying sideways and drifting with the breeze."""
    x0, y0, drift, sway, ph, kind = leaf
    q = (y0 + 2 * p) % lap
    t = q / float(lap)
    x = x0 + drift * t + sway * np.sin(2 * np.pi * (2 * t + ph))
    return int(np.round(x)), int(q) - 4, kind


# a leaf in two turns: lying flat (two pixels side by side) and tipped (a diagonal pair); its colour (ramp, step)
LEAF_TONE = {'gold': ('ma_oak', 5.2), 'red': ('ma_maple', 4.6), 'rust': ('ma_russet', 5.0)}


def leaves(T, spots, p, lap, keep_out=None):
    for lf in spots:
        x, y, kind = leaf_at(lf, p, lap)
        ramp, st = LEAF_TONE[kind]
        if (p + int(lf[4] * 8)) % 4 < 2:
            pix = [(x, y, st), (x + 1, y, st - 1.0)]
        else:
            pix = [(x, y, st), (x + 1, y + 1, st - 1.2)]
        for a, b, s in pix:
            if keep_out is not None and 0 <= a < N and 0 <= b < N and keep_out(a, b):
                continue
            T.dot(a, b, ramp, s)


def lying(T, spots):
    """Fallen leaves lying still on the grass: (x, row, ramp, step)."""
    for x, y, ramp, st in spots:
        T.dot(x, y, ramp, st)


# ---- the plan of each version

PLAN = {
    True: dict(
        # f 48, horizon on row 42; the cottages 10 m away (4.8 px a metre): 4.4 m wide (21 px), the ground on row 50, side walls 5.2 m (row 25), the porch roof 3.0 m (row 36), the apex 8.8 m (row 8)
        sky=[(0, 1.8), (10, 3.0), (20, 4.2), (32, 5.8), (42, 7.2)],
        glow=(8, 36, 22, 1.6),
        stars=[(24, 2, 7.4), (36, 6, 7.0), (6, 4, 7.2), (31, 12, 6.8)],
        grove=[(31, 16, 7.0, 3), (4, 11, 6.0, 7), (57, 19, 5.0, 9)],
        cottages=[
            dict(x0=-12, w=21, foot=50, eave=25, porch=36, ridge=8, wall=('ma_candy_lilac', 3.2), trim=('ma_candy_yellow', 6.4), door=('ma_candy_mint', 4.0),
                 window=(1, 6.6), upper=None, lantern_at=None, seed=7),
            dict(x0=9, w=21, foot=50, eave=25, porch=36, ridge=8, wall=('ma_candy_pink', 3.5), trim=('ma_clapboard', 6.6), door=('ma_candy_mint', 3.6),
                 window=(-1, None), upper=6.8, lantern_at=-1, opens=1, seed=1),
            dict(x0=35, w=21, foot=50, eave=25, porch=36, ridge=8, wall=('ma_candy_mint', 3.3), trim=('ma_candy_pink', 6.0), door=('ma_candy_lilac', 3.4),
                 window=(1, 6.8), upper=None, lantern_at=1, opens=-1, seed=3),
        ],
        gaps=[(8, 8, 24, 50), (30, 34, 26, 50), (56, 58, 24, 50)],
        # chairs on the porch floors (row 47): (x, sitter or None, rock phase, flip)
        chairs=[(20, (2.0, 0.6, ('ma_cloth_plum', 3.0), ('ma_denim', 1.6)), 0, True),
                (37, (8.2, 4.2, ('ma_cloth_teal', 2.6), ('ma_steel', 1.8)), 8, False)],
        lawn=dict(top=51, near=63, far_step=2.8, near_step=1.6),
        warm=[(19, 50, 5, 1.0), (45, 50, 5, 1.0), (25, 52, 6, 1.2), (39, 52, 6, 1.2)],
        lying=[(14, 55, 'ma_oak', 3.6), (27, 58, 'ma_maple', 3.0), (33, 54, 'ma_oak', 3.0), (48, 61, 'ma_maple', 2.6), (6, 60, 'ma_russet', 3.4), (52, 56, 'ma_oak', 3.2)],
        # the near oak 4 m away on the green, its foot on row 62
        oak=((59, 63, 6, 62), [(49, -1), (64, -1), (64, 22), (60, 20), (57, 16), (53, 12), (49, 6)]),
        # drifting leaves: (column, start row, drift over a lap, sway, phase, colour); a lap of 72 rows
        leaves=[(55, 4, -10, 1.6, 0.1, 'gold'), (12, 40, 6, 1.2, 0.55, 'red'), (40, 22, -6, 1.4, 0.3, 'gold'), (27, 62, 8, 1.0, 0.8, 'rust')],
        lap=72,
    ),
    False: dict(
        # f 44, horizon on row 46; the middle cottages 16 m away (2.75 px a metre: 11 px wide, the ground on row 51, the apex on row 27), the outer two 13.5 m (3.26 px: 13 px, ground on row 52,
        # apex on row 23), as the cottages ring the green
        sky=[(0, 1.8), (10, 2.6), (24, 3.6), (34, 5.2), (46, 7.2)],
        glow=(4, 42, 16, 1.4),
        stars=[(3, 3, 7.4), (7, 12, 7.0), (58, 4, 7.4), (61, 14, 7.0)],
        grove=[(13, 30, 3.0, 3), (26, 32, 2.4, 5), (38, 31, 2.6, 7), (51, 30, 3.0, 9)],
        cottages=[
            dict(x0=-1, w=13, foot=52, eave=36, porch=43, ridge=23, wall=('ma_cottages_sky', 3.8), trim=('ma_clapboard', 6.4), door=('ma_candy_pink', 3.6),
                 window=(-1, None), upper=6.6, lantern_at=1, seed=7),
            dict(x0=14, w=11, foot=51, eave=38, porch=44, ridge=27, wall=('ma_candy_pink', 4.0), trim=('ma_clapboard', 6.6), door=('ma_candy_mint', 3.6),
                 window=(1, 6.6), upper=None, lantern_at=-1, seed=1),
            dict(x0=27, w=11, foot=51, eave=38, porch=44, ridge=27, wall=('ma_candy_yellow', 3.4), trim=('ma_candy_lilac', 5.6), door=('ma_candy_lilac', 3.0),
                 window=None, upper=6.8, lantern_at=1, seed=2),
            dict(x0=40, w=11, foot=51, eave=38, porch=44, ridge=27, wall=('ma_candy_mint', 3.8), trim=('ma_candy_pink', 6.0), door=('ma_candy_lilac', 3.4),
                 window=(-1, 6.8), upper=None, lantern_at=1, seed=3),
            dict(x0=53, w=13, foot=52, eave=36, porch=43, ridge=23, wall=('ma_candy_lilac', 3.6), trim=('ma_candy_yellow', 6.4), door=('ma_candy_mint', 4.0),
                 window=(1, 6.6), upper=None, lantern_at=-1, seed=5),
        ],
        gaps=[(12, 13, 38, 52), (25, 26, 40, 51), (38, 39, 40, 51), (51, 52, 38, 52)],
        chairs=[(0, (2.0, 0.6, ('ma_cloth_plum', 3.0), ('ma_denim', 1.6)), 0, False),
                (61, None, 0, True)],
        lawn=dict(top=52, near=63, far_step=3.2, near_step=2.0),
        warm=[(10, 53, 4, 1.0), (16, 52, 4, 0.8), (36, 52, 4, 0.8), (48, 52, 4, 0.8), (53, 53, 4, 1.0)],
        lying=[(8, 58, 'ma_oak', 3.4), (22, 61, 'ma_maple', 3.0), (35, 57, 'ma_oak', 3.0), (47, 62, 'ma_maple', 2.6), (57, 59, 'ma_russet', 3.4)],
        oak=None,
        # drifting leaves stay in the side columns above row 29 and drift inward only below it
        leaves=[(4, 10, 8, 1.2, 0.2, 'gold'), (59, 36, -9, 1.2, 0.6, 'red'), (6, 54, 6, 1.0, 0.45, 'rust')],
        lap=72,
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    stars(T, P['stars'])
    for x, y, r, sd in P['grove']:
        tree(T, x, y, r, seed=sd)
    for x0, x1, y0, y1 in P['gaps']:
        gap(T, x0, x1, y0, y1)
    scale = 'art' if art else 'face'
    lamps, stands, rails = [], [], []
    if art:
        lawn(T, warm=P['warm'], **P['lawn'])            # first, so the porch steps lie on it
    for i, c in enumerate(P['cottages']):
        b = breath(p, 0.31 * i)
        lamp, stand, rail = cottage(T, scale=scale, **c)
        stands.append((c['x0'], c['x0'] + c['w'] - 1, stand))
        if rail:
            rails.append(rail)
        if lamp:
            x1 = c['x0'] + c['w'] - 1
            posts = (c['x0'], c['x0'] + c['w'] // 2, x1) if art else (c['x0'], x1)
            lamps.append((lamp, b, c['x0'], x1, posts))
    if not art:
        lawn(T, warm=P['warm'], **P['lawn'])
    # the lanterns' light on the fronts, posts, floors and the grass just below, then the lanterns themselves with their halos
    for (lx, hook), b, x0, x1, posts in lamps:
        gx, gy = lx + 0.5, hook + (3 if art else 1.5)
        glow(T, gx, gy, 4.5 if art else 3.0, 1.0 + 0.3 * b, only=(XX >= x0 - 1) & (XX <= x1 + 1) & (YY > gy + 1) & ~T.isa('ma_candle'))
        glow(T, gx, gy, 3.0 if art else 2.0, 0.6 + 0.2 * b, only=(XX >= x0) & (XX <= x1) & (YY < gy - 1) & (YY > gy - 6) & ~T.isa('ma_candle', 'ma_steel'))
        keep = np.zeros((N, N), bool)
        for px in posts:
            keep |= box(px, 0, px, N - 1)
        if art:
            halo(T, lx, hook, 1.0 + 0.6 * b, keep)
        lantern(T, lx, hook, scale, 7.0 + 0.6 * b)
    lying(T, P['lying'])
    for x, sitter, ph, flip in P['chairs']:
        fl = [st for a, z, st in stands if a <= x + 2 <= z][0]
        lean = rock_at(p, ph) if sitter else 0
        chair(T, x, fl, scale, lean=lean, sitter=sitter, flip=flip, lit=0.8)
    for rail in rails:
        railing(T, rail)
    if P['oak']:
        oak(T, *P['oak'])
    keep_out = None if art else (lambda a, b: 9 <= a <= 55 and b <= 28)
    leaves(T, P['leaves'], p, P['lap'], keep_out=keep_out)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'porches')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    skies = {'cottages dusk': [(y, pk.shade('ma_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
