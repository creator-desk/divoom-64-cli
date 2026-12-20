"""beacon-hill-gaslight: Gaslight, a steep cobbled lane of brick houses on Boston's Beacon Hill at dusk, gas lamps glowing, ivy red, a figure with a pumpkin; Massachusetts, on a 64x64 LED panel.

The picture. Dusk in the last week of October, looking straight across a cobbled lane that falls steeply to the right, toward the river and the last light. On the far side a row of brick
row houses steps down the hill: each house's floor and cornice are level, so every front stands a step below the one uphill of it, and a granite base course shows under the brick as a
wedge that deepens downhill. Sash windows with one bar, some lit and some dark, black shutters on some fronts, dark doors with lit transoms over granite steps, a slate mansard with one
lit dormer, brick chimneys. Boston ivy gone red climbs the brick in ragged drifts. Gas lamps stand on the far sidewalk, evenly spaced, each one upright post with its lantern on top
(no arm); in the art version one more stands close on our own sidewalk, its flame large. The lane's setts run in courses along the slope, and someone in plain clothes (a blue jacket,
jeans) walks up the hill carrying a pumpkin home in both arms.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The walker climbs the lane from right to left, 2 px a pose, one panel's width a loop, leaving at the uphill
edge as they come in again from the foot of the hill, so the loop closes with nobody turning back; in the art version they pass behind the near lamp's post. The gas flames breathe
slowly, each over 16 poses at its own phase; windows are steady.

The face. The sky holds the clock; the roofs step down below it from the panel's left column, and everything that moves is below row 28.

Scale (a person is 1.7 m). One pinhole camera per version, the eye at standing height (1.7 m) and level, so the walker's head stays on the eye's line and every line along the
lane falls 0.25 rows a column (a 1 in 4 grade, steeper than most of the hill's lanes, so the slope reads at this size). Art: f = 40 px a metre at 1 m, horizon on row 43; the house fronts
12 m away (3.3 px a metre: windows 1.0 by 1.8 m = 3 by 6 px, storeys 3.1 m, cornices about 10 m up); far lamps 11 m away, posts 2.6 m to the lantern; the near lamp 3 m away (13 px a
metre); the walker 5.2 m away, 13 rows; the pumpkin 0.35 m = 3 px. Face: f = 34, horizon on row 44; the fronts 18 m away (1.9 px a metre), the far lamps 16.8 m, the walker 4.45 m
(the same 13 rows).

Ramps: the series' ma_* ramps and text pairs from the opener (salem_halloween_street.py on massachusetts-a), with none added. Helpers: those of the opener (Tones, vn, beat, sky, stars,
glow, uncross ...), and here `Hill` (the camera on a sloping lane), `row_house` (a brick row house from its measures in metres), `pane`, `ivy` (climbing drifts), `lane` (sidewalks, curbs
and setts in courses along the slope), `lamp` and `near_lamp` (one upright post, the lantern on top, no arm), the walker's sprite."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'beacon-hill-gaslight'
FRAMES, SPEED = 48, 200
META = {"title": "Gaslight", "category": "creative",
        "description": "A steep cobbled lane of brick houses on Boston's Beacon Hill at dusk: gas lamps glow, red ivy climbs the brick and someone carries a pumpkin home up the hill. "
                       "#massachusetts #boston #pixelart"}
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
pk.register_ramps({
    # Boston ivy gone red on Beacon Hill's brick, its own hue apart from the brick's: wine leaf shadow (0-2), crimson (3-4), scarlet (5-6), orange-scarlet (7-8), lamplit orange tips (9-10)
    'ma_beacon_ivy': pk.make_ramp(['#2A0616', '#6E0A22', '#B4122A', '#E8301E', '#FF6A1E', '#FFB04A']),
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



# ---- the lane on its hill: one pinhole camera looking straight across the lane, the lane falling to the right

class Hill:
    """The camera (f px a metre at 1 m, the horizon on row `horizon`, the eye at standing height (`eye` m), the axis on column cx) and the lane's fall: the ground drops `fall` m for each
    metre to the right. Looking straight across, every line along the lane (sills of the ground, the curbs, a walker's path) slopes by `fall` rows a column on the panel."""

    def __init__(self, f, horizon, fall, eye=1.7, cx=31.5):
        self.f, self.h, self.fall, self.eye, self.cx = f, horizon, fall, eye, cx

    def x(self, col, z):
        return (col - self.cx) * z / self.f

    def col(self, x, z):
        return self.cx + self.f * x / z

    def ground(self, x):
        return -self.fall * x

    def row(self, x, y, z):
        """The row of a point x m along the lane, y m above the level of the ground where we stand, z m away."""
        return self.h - self.f * (y - self.eye) / z

    def foot(self, col, z):
        """The row of the ground z m away under column `col` (the pixel's middle)."""
        return self.h + self.f * self.eye / z + self.fall * (col + 0.5 - self.cx)

    def depth(self):
        """The distance of the ground seen at each pixel (inf above the horizon's slope)."""
        v = YY + 0.5 - self.fall * (XX + 0.5 - self.cx) - self.h
        return np.where(v > 0.05, self.f * self.eye / np.maximum(v, 0.05), 1e4)


def candle_at(p, phase):
    """A flame's slow breath, over 16 poses, 0..1."""
    return 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + phase))


def pane(T, c0, r0, w, h, lit):
    """A sash window, w by h px from (c0, r0): lit (a step on ma_candle) with one sash bar across, a little dimmer in its upper sash; or dark (None), slate with the sky's glint on its top row.
    Never an upright bar, so no + anywhere."""
    on = box(c0, r0, c0 + w - 1, r0 + h - 1)
    if lit is None:
        T.put(on, 'ma_slate', 1.8)
        T.put(on & (YY == r0), 'ma_dusk', 3.0)
        return on
    T.put(on, 'ma_candle', whole(lit - 0.6 * (YY < r0 + h / 2), 2))
    if h >= 4:
        T.put(on & (YY == r0 + (h - 1) // 2), 'ma_candle', lit - 2.4)
    return on


def row_house(T, hill, z, x0, x1, height, storeys, bays, lit, wall=2.6, door=None, shutters=False, cornice='ma_slate', chimney=None, roof=None, seed=1):
    """One brick row house, its front z m away from x0 to x1 m along the lane. Its floor is level, 0.25 m above the sidewalk at its uphill (left) end, so a granite base course shows under the
    brick as a wedge that deepens downhill; its cornice is level, `height` m above the floor. storeys: how many floors of windows; bays: each window's middle as a share of the front's width;
    lit: one string a storey, ground floor first, 'L' lit or '.' dark for each bay. door: the bay it takes on the ground floor (a dark door, a lit transom, a granite step down to the
    sidewalk). chimney: (share across, metres above the cornice); roof: metres of slate mansard above the cornice, with a dormer at the share given ((m, share))."""
    c0, c1 = int(round(hill.col(x0, z))), int(round(hill.col(x1, z))) - 1
    ppm = hill.f / z
    floor = hill.ground(x0) + 0.15
    top = int(round(hill.row(0, floor + height, z)))
    cols = (XX >= c0) & (XX <= c1)
    walk = hill.foot(XX, z)
    base = hill.row(0, floor, z)
    body = cols & (YY >= top) & (YY < walk)
    # brick: a faint mottle in cells of 2 x 1 px, the courses shifted, no joints (at this distance a brick is under a pixel); warmer toward the sidewalk
    cell = vn(np.floor((XX + (YY % 2)) / 2.0) * 2.0, YY, 1.0, seed)
    tone = wall - 0.3 + 0.5 * (cell - 0.5) + 0.3 * (vn(XX / 3.0, YY / 3.0, 1.0, seed + 2) - 0.5) + 0.5 * np.clip((YY - top) / max(1.0, base - top), 0, 1)
    T.put(body & (YY < np.round(base)), 'ma_brick', whole(tone, 2))
    T.put(body & (YY >= np.round(base)), 'ma_granite', whole(1.8 + 0.3 * (vn(XX / 2.0, YY, 1.0, seed + 4) - 0.5), 2))
    T.put(cols & (YY == np.round(base)) & body, 'ma_granite', 3.2)
    # the cornice: one level dark band with its upper edge catching the sky
    T.put(cols & (YY == top + 1), cornice, 0.8)
    T.put(cols & (YY == top), cornice, 3.0)
    if roof:
        rh, share = roof
        rt = int(round(hill.row(0, floor + height + rh, z)))
        T.put(cols & (YY >= rt) & (YY < top), 'ma_slate', whole(1.6 + 0.4 * (vn(XX / 2, YY, 1.0, seed + 6) - 0.5), 2))
        T.put(cols & (YY == rt), 'ma_slate', 3.2)
        if share is not None:
            dc = int(round(c0 + share * (c1 - c0)))
            T.put(box(dc - 1, rt - 1, dc + 1, top - 1), 'ma_slate', 2.2)
            T.put(box(dc - 1, rt - 1, dc + 1, rt - 1), 'ma_slate', 3.4)
            T.put(box(dc, rt + 1, dc, top - 1), 'ma_candle', 6.4)
    if chimney:
        share, up = chimney
        cc = int(round(c0 + share * (c1 - c0)))
        ct = int(round(hill.row(0, floor + height + up, z)))
        T.put(box(cc, ct, cc + 1, top - 1), 'ma_brick', 2.2)
        T.put(box(cc, ct, cc + 1, ct), 'ma_brick', 3.2)
    # windows: 1.0 m wide, 1.8 m tall (the ground floor's 2.1 m), sills 0.8 m above each floor; storeys 3.1 m
    ww = max(2, int(round(1.0 * ppm)))
    wins = []
    for k in range(storeys):
        sill = floor + 0.8 + 3.1 * k
        tall = 2.1 if k == 0 else 1.8
        r0 = int(round(hill.row(0, sill + tall, z)))
        r1 = int(round(hill.row(0, sill, z)))
        for b, share in enumerate(bays):
            mc = c0 + share * (c1 - c0 + 1)
            wc = int(round(mc - ww / 2.0))
            if k == 0 and door == b:
                dh = int(round(2.5 * ppm))
                dr1 = int(round(base))
                T.put(box(wc, dr1 - dh + 1, wc + ww - 1, dr1), 'ma_pine', 1.0)
                T.put(box(wc, dr1 - dh, wc + ww - 1, dr1 - dh), 'ma_candle', 6.2)
                # the granite step from the door down to the sidewalk
                T.put(box(wc - 1, dr1 + 1, wc + ww, int(np.ceil(hill.foot(wc + ww, z))) - 1) & (YY < walk), 'ma_granite', 3.6)
                wins.append(('door', wc, dr1 - dh, ww, dh + 1))
                continue
            st = lit[k][b] if k < len(lit) and b < len(lit[k]) else '.'
            if shutters:
                T.put(box(wc - 1, r0, wc - 1, r1 - 1) | box(wc + ww, r0, wc + ww, r1 - 1), 'ma_slate', 0.6)
            pane(T, wc, r0, ww, r1 - r0, 6.6 + 0.2 * ((b + k) % 2) if st == 'L' else None)
            T.put(box(wc, r1, wc + ww - 1, r1), 'ma_granite', 2.6)           # the sill
            wins.append((st, wc, r0, ww, r1 - r0))
    return dict(cols=cols, body=body, top=top, c0=c0, c1=c1, base=base, wins=wins)


def ivy(T, house, drifts, lamps=(), seed=21):
    """Boston ivy gone red on a house's brick, climbing from the ground in broad ragged drifts: (share across where it roots, share of the front's height it reaches, half-width share at
    its widest, lean in columns). Each drift is built of leafy clumps 3-5 px across on a jittered lattice, each lit from the upper left (scarlet), crimson in its body and wine in its own
    shadow below, with clear edges against the brick, which is a step darker where the ivy grows. A clump near a lamp (lamps: lantern (column, row)) turns a tip or two orange. It never
    covers a lit window or the door."""
    c0, c1, top, base = house['c0'], house['c1'], house['top'], house['base']
    w, h = c1 - c0 + 1, base - top
    def inside(x, y):
        found = False
        for sx, reach, half, lean in drifts:
            up = min(1.0, max(0.0, (base - y) / max(1.0, reach * h)))
            mid = c0 + sx * w + lean * up
            wide = half * w * (0.6 + 0.4 * np.sqrt(min(1.0, up * 1.6))) * (1.0 - 0.5 * min(1.0, max(0.0, (up - 0.75) / 0.25)))
            rag = 2.4 * (float(vn(x / 1.3, y / 1.8, 1.0, seed)) - 0.5)
            found |= abs(x - mid) < wide + rag and base - reach * h + 4.0 * (float(vn(x / 2.5, 0.0, 1.0, seed + 2)) - 0.5) <= y <= base + 1
        return found
    clumps = []
    for gy in range(int(top) - 2, int(base) + 3, 3):
        for gx in range(c0 - 2, c1 + 3, 3):
            cx = gx + 2.6 * float(_hash(gx, gy, seed + 8)) - 0.8
            cy = gy + 2.6 * float(_hash(gx, gy, seed + 9)) - 0.8
            if inside(cx, cy):
                clumps.append((cy, cx, 1.5 + 0.9 * float(_hash(gx, gy, seed + 10))))
    clumps.sort()
    body = house['body'] & ~T.isa('ma_candle', 'ma_pine')
    area = np.zeros((N, N), bool)
    for cy, cx, r in clumps:
        area |= np.hypot(XX - cx, (YY - cy) * 1.1) < r + 0.8
    T.lift(area & body & T.isa('ma_brick'), -1.0)                    # the brick in the ivy's shade
    on = np.zeros((N, N), bool)
    for n, (cy, cx, r) in enumerate(clumps):
        d = np.hypot(XX - cx, (YY - cy) * 1.1)
        leaf = (d < r) & body & (YY <= np.round(base))
        rel = (-0.45 * (XX - cx) + (YY - cy)) / r                     # -1 toward the light (upper left), +1 away
        t = 3.0 - 1.4 * rel
        t = t - 1.6 * ((d < r * 0.55) & (_hash(XX, YY, seed + 11 + n) > 0.72))   # a dark leaf shadow inside
        near = min([np.hypot(cx - lx, cy - ly) for lx, ly in lamps] or [99.0])
        if near < 9.0:
            tip = leaf & (rel < -0.55) & (_hash(XX, YY, seed + 12 + n) > 0.5)
            t = np.where(tip, 7.0, t)
        T.put(leaf, 'ma_beacon_ivy', whole(np.clip(t, 1.0, 8.6), 2))
        on |= leaf
    return on


def lane(T, hill, z_wall, z_curb, z_near, warm, seed=11):
    """The ground: the far brick sidewalk from the house fronts to the granite curb, the cobbled lane, our own curb and brick sidewalk. Setts about 0.24 m, in courses along the lane, each
    course cut at its own places; joints a darker shade of the stone, shown only where a sett is two pixels or more. warm: (x, row, reach, lift) pools of lamplight."""
    z = hill.depth()
    on = z < z_wall
    T.put(on & (z >= z_curb), 'ma_brick', whole(1.6 + 0.4 * (vn(XX / 2, YY, 1.0, seed) - 0.5), 2))
    curb = on & (z < z_curb) & (z >= z_curb - 0.35)
    T.put(curb, 'ma_granite', 2.8)
    road = on & (z < z_curb - 0.35) & (z >= z_near)
    # the setts, drawn a little larger than life so that they read: courses along the lane whose depth on the panel grows toward us (one row far off, up to four near), each
    # course cut into stones about 1.6 times as long as the course is deep, at its own places. Where a course is two rows or more each stone is rounded: a dark joint round it, its
    # top lit, its foot in shade. Far off, where a course is one row, the stones are told apart by tone and a dark end; neighbouring courses alternate a little in tone
    v = YY + 0.5 - hill.fall * (XX + 0.5 - hill.cx)        # the row with the lane's fall taken out
    v0 = hill.h + hill.f * hill.eye / (z_curb - 0.35)
    edges = [v0]
    while edges[-1] < N + 16:
        d = edges[-1] - v0
        edges.append(edges[-1] + (1.0 if d < 3 else 1.5 if d < 5.5 else 2.0 if d < 9 else 3.0 if d < 14 else 4.0))
    edges = np.array(edges)
    k = np.clip(np.searchsorted(edges, v, side='right') - 1, 0, len(edges) - 2)
    deep = edges[k + 1] - edges[k]
    long = np.round(1.6 * deep + 1.4)
    jit = np.floor(_hash(k, 0 * k, seed + 5) * long)
    a = (XX + jit) % long                                    # column within the stone
    j = np.floor((XX + jit) / long)
    b = v - edges[k]                                         # row within the course
    stone = _hash(k, j, seed + 7)
    dx = (a + 0.5) / long * 2 - 1
    dy = b / deep * 2 - 1
    big = deep >= 2.0
    joint = np.where(big, dx * dx * 1.0 + dy * dy * 0.9 > 0.95, a == long - 1)
    t = 1.9 + 0.7 * np.clip((v - v0) / 16.0, 0, 1) + 0.9 * (stone - 0.5) + 0.3 * (k % 2) * ~big
    t = t + np.where(big, 0.7 * (dy < -0.25) - 0.5 * (dy > 0.45), 0.0)
    T.put(road, 'ma_cobble', whole(np.where(joint, 0.6 + 0.4 * ~big, t), 2))
    # a warm glint of lamplight on a few stone tops near each lamp
    for x, y, reach, lift in warm:
        near = road & big & ~joint & (dy < -0.25) & (np.abs(dx) < 0.45) & (np.hypot(XX - x, (YY - y) * 1.6) < 2.2 * reach) & (stone > 0.45)
        T.put(near, 'ma_candle', whole(2.6 + 1.0 * np.exp(-((XX - x) ** 2 + ((YY - y) * 1.6) ** 2) / reach ** 2), 2))
    near = on & (z < z_near) & (z >= z_near - 0.3)
    T.put(near, 'ma_granite', 3.0)
    T.put(on & (z < z_near - 0.3), 'ma_brick', whole(1.4 + 0.5 * (vn(XX / 3, YY / 2, 1.0, seed + 2) - 0.5), 2))
    for x, y, reach, lift in warm:
        glow(T, x, y, reach, lift, only=on)
    return on, road


def lamp(T, hill, x, z, flame, height=2.6):
    """A Beacon Hill gas lamp: one upright black post (no arm, no ladder bar), a collar, a lantern of four panes seen as one lit block with a dark cap as wide as it; the flame breathes a
    little (flame 0..1). Returns the lantern's middle (column, row)."""
    c = int(round(hill.col(x, z)))
    g = hill.ground(x)
    foot = int(np.floor(hill.foot(c, z)))
    lo = int(round(hill.row(x, g + height, z)))
    ppm = hill.f / z
    lh = max(3, int(round(0.75 * ppm)))
    T.put(box(c, lo + 1, c, foot), 'ma_steel', 1.0)
    T.put(box(c - 1, lo, c + 1, lo), 'ma_steel', 1.6)
    T.put(box(c - 1, lo - lh, c + 1, lo - 1), 'ma_candle', whole(7.6 + 0.6 * flame + 0.6 * (XX == c), 2))
    T.put(box(c - 1, lo - lh - 1, c + 1, lo - lh - 1), 'ma_steel', 1.8)
    return c, lo - lh / 2.0


# the near gas lamp, hand-drawn: a cap of slate-dark iron tapering up to a blunt top (no finial), four panes seen as one lit glass between dark corner frames, the flame inside, a
# collar and the post. k iron, K iron's lit edge, L glass, M glass's brighter middle, F flame, P post
NEAR_LAMP = ['.kkk.',
             'kkkkK',
             'kLLLK',
             'kLMLK',
             'kMFMK',
             'kMFMK',
             'kLMLK',
             'kLLLK',
             'kkkkK',
             '.kkK.',
             '.kkK.']


def near_lamp(T, hill, x, z, flame, height=2.6):
    """The lamp on our own sidewalk, close: one upright post 2 px wide from the sidewalk to the lantern's collar, no arm across. Returns the flame's (column, row)."""
    c = int(round(hill.col(x, z)))
    foot = int(np.floor(hill.foot(c + 1, z)))
    lo = int(round(hill.row(x, hill.ground(x) + height, z)))
    T.put(box(c, lo + 1, c + 1, foot), 'ma_steel', whole(1.0 + 0.6 * (XX == c + 1), 2))
    T.put(box(c - 1, foot - 1, c + 2, foot), 'ma_steel', 1.2)
    legend = {'k': ('ma_steel', 1.0), 'K': ('ma_steel', 2.2), 'L': ('ma_candle', 7.0 + 0.5 * flame), 'M': ('ma_candle', 8.0 + 0.5 * flame), 'F': ('ma_candle', 9.0 + 0.6 * flame)}
    T.sprite(NEAR_LAMP, c - 2 + 1, lo, legend)
    return c + 1, lo - 6


# ---- the one walker: someone in plain clothes carrying a pumpkin home up the hill, in profile facing left (uphill), leaning a little into the slope
# h hair, H its lit edge, s skin, n skin lit (brow, cheek), N the nose, e the one eye, c coat, C its lit back edge, d the sleeve's shade, f hand, o pumpkin, O its lit side, r its rib, g stem,
# p trousers, k shoes
WALKER_BODY = ['..HHhH..',
               '..nesh..',
               '..nssh..',
               '...ncC..',
               '...cccC.',
               '..dccccC',
               '.gddcccC',
               'oOofccdC',
               'oorocccC',
               '.ooocccC']
WALKER_LEGS = (['...pp.p.',
                '..p...p.',
                '.kk....k'],
               ['....pp..',
                '....pp..',
                '...kkk..'])


def walker_rows(pose):
    return WALKER_BODY + list(WALKER_LEGS[pose % 2])


def walker_ink(skin, hair, coat, trousers, lit=1.0):
    return dict(h=('ma_hair', hair), H=('ma_hair', hair + 2.2 * lit), s=('ma_skin', skin), n=('ma_skin', skin + 0.6 * lit), e=('ma_hair', 0.0),
                c=(coat[0], coat[1]), C=(coat[0], coat[1] + 1.2 * lit), d=(coat[0], coat[1] - 0.8), f=('ma_skin', skin + 0.8),
                o=('ma_pumpkin', 4.4), O=('ma_pumpkin', 5.6), r=('ma_pumpkin', 3.0), g=('ma_oak', 2.4), p=trousers, k=('ma_steel', 0.6))


# ---- the plan of each version

PLAN = {
    True: dict(
        hill=(40.0, 43, 0.25),
        sky=[(0, 1.8), (8, 3.0), (16, 4.2), (26, 5.6), (36, 7.2)],
        glow=(60, 30, 20, 1.6),
        stars=[(6, 2, 7.4), (19, 5, 7.0), (34, 1, 7.6), (47, 6, 7.0), (58, 2, 7.2)],
        z=dict(wall=12.0, curb=10.6, near=3.4),
        houses=[
            dict(x0=-12.5, x1=-6.0, height=10.4, storeys=3, bays=[0.25, 0.68], lit=['.L', 'L.', '..'], door=None, shutters=True, chimney=(0.7, 1.4), wall=2.6, seed=1),
            dict(x0=-6.0, x1=0.2, height=10.2, storeys=3, bays=[0.3, 0.57, 0.84], lit=['L..', '.L.', 'L..'], door=2, shutters=False, roof=(1.2, 0.55), wall=2.9, seed=2),
            dict(x0=0.2, x1=5.6, height=10.0, storeys=3, bays=[0.3, 0.72], lit=['L.', '..', '.L'], door=1, shutters=True, chimney=(0.12, 1.2), wall=2.4, seed=3),
            dict(x0=5.6, x1=12.0, height=10.4, storeys=3, bays=[0.25, 0.55, 0.82], lit=['L..', 'L..', '..L'], door=2, shutters=False, roof=(1.0, None), wall=2.7, seed=4),
        ],
        ivy=[(1, [(0.6, 0.55, 0.34, -2), (0.95, 0.3, 0.2, 1)]), (2, [(0.12, 0.7, 0.26, 3)]), (3, [(0.1, 0.38, 0.16, 1)]), (0, [(0.52, 0.62, 0.14, 2)])],
        lamps=[(-2.6, 11.0), (6.4, 11.0)],
        near_lamp=(-1.55, 3.0),
        walker=dict(z=5.23, start=36, ink=dict(skin=4.2, hair=0.8, coat=('ma_denim', 1.6), trousers=('ma_denim', 2.6))),
    ),
    False: dict(
        hill=(34.0, 44, 0.25),
        sky=[(0, 1.8), (10, 2.6), (24, 3.6), (34, 5.2), (44, 7.2)],
        glow=(62, 40, 16, 1.4),
        stars=[(3, 3, 7.4), (6, 14, 7.0), (58, 4, 7.4), (61, 13, 7.0)],
        z=dict(wall=18.0, curb=16.5, near=3.6),
        houses=[
            dict(x0=-18.0, x1=-11.6, height=10.4, storeys=3, bays=[0.3, 0.72], lit=['.L', 'L.', '..'], door=None, shutters=True, chimney=(0.85, 1.4), wall=2.6, seed=1),
            dict(x0=-11.6, x1=-5.4, height=9.0, storeys=2, bays=[0.25, 0.55, 0.82], lit=['..L', '.L.'], door=0, shutters=False, roof=(1.2, 0.55), wall=2.9, seed=2),
            dict(x0=-5.4, x1=0.6, height=9.6, storeys=3, bays=[0.3, 0.72], lit=['L.', '..', '.L'], door=1, shutters=True, chimney=(0.12, 1.2), wall=2.4, seed=3),
            dict(x0=0.6, x1=6.8, height=10.0, storeys=3, bays=[0.25, 0.55, 0.82], lit=['...', 'L..', '..L'], door=0, shutters=False, roof=(1.0, None), wall=2.7, seed=4),
            dict(x0=6.8, x1=13.0, height=10.2, storeys=3, bays=[0.3, 0.72], lit=['.L', 'L.', '..'], door=1, shutters=True, chimney=(0.2, 1.3), wall=2.5, seed=5),
            dict(x0=13.0, x1=19.0, height=10.0, storeys=3, bays=[0.3, 0.72], lit=['L.', '..', '.L'], door=0, shutters=False, wall=2.8, seed=6),
        ],
        ivy=[(2, [(0.55, 0.45, 0.5, -1)]), (3, [(0.15, 0.55, 0.4, 1)]), (5, [(0.85, 0.4, 0.4, -1)])],
        lamps=[(-6.6, 16.8), (6.4, 16.8)],
        walker=dict(z=4.45, start=36, ink=dict(skin=4.2, hair=0.8, coat=('ma_denim', 1.6), trousers=('ma_denim', 2.6))),
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    hill = Hill(*P['hill'])
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    stars(T, P['stars'])
    z = P['z']
    houses = [row_house(T, hill, z['wall'], **h) for h in P['houses']]
    spots = [(hill.col(x, lz), hill.row(x, hill.ground(x) + 2.6, lz) - 2.0) for x, lz in P['lamps']]
    if P.get('near_lamp'):
        nx, nz = P['near_lamp']
        spots.append((hill.col(nx, nz) + 1, hill.row(nx, hill.ground(nx) + 2.6, nz) - 6))
    leaves = np.zeros((N, N), bool)
    for i, drifts in P['ivy']:
        leaves |= ivy(T, houses[i], drifts, lamps=spots, seed=21 + i)
    lamps = []
    for i, (x, lz) in enumerate(P['lamps']):
        c = int(round(hill.col(x, lz)))
        lamps.append((c, int(np.floor(hill.foot(c, lz))), x, lz, i))
    warm = [(c, ft, 6.0, 1.8) for c, ft, x, lz, i in lamps]
    ground, road = lane(T, hill, z['wall'], z['curb'], z['near'], warm)
    walls = np.zeros((N, N), bool)
    for h in houses:
        walls |= h['body']
    for c, ft, x, lz, i in lamps:
        cc, cr = lamp(T, hill, x, lz, candle_at(p, 0.37 * i))
        glow(T, cc, cr, 5.5, 1.6, only=walls & ~leaves)
        T.lift(box(cc - 1, cr - 3, cc + 1, cr + 3) & T.isa('ma_steel'), 0.0)
    uncross(T, keep=T.isa('ma_candle'))
    W = P['walker']
    halo = None
    if P.get('near_lamp'):
        nx, nz = P['near_lamp']
        nc = int(round(hill.col(nx, nz)))
        halo = (nc + 1, int(round(hill.row(nx, hill.ground(nx) + 2.6, nz))) - 6)
        glow(T, halo[0], halo[1], 8.0, 2.0, only=~T.isa('ma_candle', 'ma_beacon_ivy'))
        glow(T, nc + 1, hill.foot(nc, nz), 9.0, 1.6, only=ground)
    rows = walker_rows(p)
    col = (W['start'] - 2 * p) % N
    for xx in (col, col + N, col - N):
        mid = xx + 4
        foot = int(round(hill.foot(mid, W['z']) - 0.5))
        T.sprite(rows, xx, foot, walker_ink(**W['ink']))
    if P.get('near_lamp'):
        near_lamp(T, hill, nx, nz, candle_at(p, 0.71))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lane')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    skies = {'beacon hill dusk': [(y, pk.shade('ma_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
