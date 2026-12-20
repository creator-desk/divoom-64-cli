"""charles-river-rowing: a crew of eight pulls past a white-domed boathouse and red trees on the Charles at sunrise, mist, geese unmoved; Massachusetts, on a 64x64 LED panel.

The picture. Sunrise on the Charles in late October, seen from the near bank a little above the water. Across the river stands a brick boathouse of two storeys with a slate hipped roof and a
white dome on a drum at its middle, its doors open to the water over a low float; red maples and gold oaks crowd the far bank on both sides of it. The sun is low behind us on the left, so the far
bank, the dome and the mist are lit warm, and the sky ahead is the pink of the shadow side of a sunrise, paling to cream at the trees. Ragged mist lies on the water along the far bank. On the river
an eight glides left to right: one thin dark hull, eight rowers in plain blue tops facing the stern, the coxswain low in the stern, four oars on our side and the blades of the far four, all at a
sweep. The water mirrors the sky and the bank, broken by soft ripples, the shell's wake running back from its stern and the puddles its blades leave. Along the foot of the panel runs our own bank, a granite edge and autumn grass, where three Canada
geese stand and sit and pay no attention.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The crew takes four strokes, eight poses each: the catch, two poses of the drive, the finish, four of the
recovery; the oars move together and never pass square to the hull. The camera keeps pace with the shell: it holds its place, whole on the panel all loop, surging two columns ahead while the blades pull through and
settling back through the recovery, while the river slides past it toward the stern at its speed, 16 columns a stroke and one width of the panel a loop: the ripples, the wake, the breaks in the
shell's reflection, the mist lying on the near water, and the puddle each finish leaves, which fades over a stroke as it drifts back. The far bank, its trees and the boathouse are far enough
that their drift does not show, so they hold still. The mist thins slowly to the loop's middle and gathers again. The geese do not
move. Frame 0: the whole shell in the middle of the panel, at the catch.

The face. The sky holds the clock and the date; the boathouse stands at the right with its dome in the side column, low trees run along the far bank under the date, and everything that moves is
below row 28.

Scale (a rowing eight is 17.5 m long; a Canada goose 0.8 m long). One pinhole camera per version, the eye 9 m above the water on the embankment, looking level. Art: f = 72 px a metre at 1 m,
horizon on row 16; the far bank 55 m away (1.31 px a metre: its waterline on row 28, the boathouse 24 m long = 31 px, eaves 8 m on row 17, the drum and dome 7 m across = 9 px, the dome's top 15.5 m
on row 7); the shell 24 m away (3.0 px a metre: 52 px long, its waterline on row 43, a seated rower's head 1.15 m up on row 39, seats 1.4 m = 4.2 px apart, an oar 2.6 m outboard of its pin = up to
7 px along the hull, a metre toward us 1.1 rows down); the geese on our bank 14 m away at the foot of the panel (5.1 px a metre: 4 px long). Face: f = 56, horizon on row 25; the far bank 55-60 m
away (waterline on row 34, the boathouse 24 m = 22 px, its dome's top on row 17); the shell 20 m away (2.8 px a metre: 49 px, waterline on row 50); the geese on our bank 13 m away (4.2 px a metre:
3-4 px long).

Ramps: the series' ma_* ramps, copied from the opener (salem_halloween_street.py on massachusetts-a), and two of this design's own: ma_charles_water (the river at sunrise: slate violet to rose and
cream, the sky in it) and ma_charles_mist (lilac shade to peach-lit mist). Helpers from the opener: Tones, poly, box, curve, vn, ease, whole, colours, beat, Camera, sky, glow. This design's own:
`bank` (a far bank of ragged autumn crowns), `boathouse` (brick, slate hipped roof, a white dome on a drum, bay doors to the water, a float), `river` (the mirror of sky and bank, broken by soft
ripples), `mist`, `shell` (hull, rowers, coxswain, near oars and far blades for a stroke pose), `wake`, `puddles`, `vnp` (value noise that repeats across the panel), `ripples`, `shore`, `GEESE` and `goose`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'charles-river-rowing'
FRAMES, SPEED = 48, 200
META = {"title": "Early Rowers", "category": "creative",
        "description": "A crew of eight glides along the Charles at sunrise past a white-domed boathouse and red autumn trees, mist on the water and geese unbothered on the bank. "
                       "#massachusetts #rowing #pixelart"}
# the series' text pairs (from the opener): dark for pale day skies, light for dusk, rain, lamplight and night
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
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh')   # quarter steps; the others in half steps

# this design's own: the river at sunrise (slate violet 0-2, lilac 3-4, rose 5-6, peach 7-8, cream glint 9-10) and the mist on it (lilac shade 0-3, rose grey 4-6, peach-lit 7-10)
pk.register_ramps({
    'ma_charles_water': pk.make_ramp(['#2E2C52', '#4E4A78', '#86709A', '#C08CA4', '#E8B2AE', '#F8DCCC']),
    'ma_charles_mist': pk.make_ramp(['#5A5276', '#857796', '#B49CB0', '#DCBDBE', '#F4D8CC', '#FFF0E4']),
})
FINE = FINE + ('ma_charles_water', 'ma_charles_mist')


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

def lap(p):
    """Where the shell sits at pose p, from its place at the catch: the camera keeps pace with it, so it only surges ahead a little on the drive and settles back through the recovery."""
    return SURGE[p % 8]


def flow(p):
    """How far the river has slid toward the stern (left) at pose p: the shell's speed through the water, 16 columns a stroke, 64 (the panel's width) a loop, so every mark on it closes the loop."""
    return 2 * p


def vnp(x, y, cells, seed=0):
    """Smooth value noise like vn, repeating every 64 columns: `cells` features across the panel (a whole number), rows in units of one feature."""
    fx, fy = np.asarray(x, float) * cells / N, np.asarray(y, float)
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    xa, xb = np.mod(x0, cells), np.mod(x0 + 1, cells)
    a, b = _hash(xa, y0, seed), _hash(xb, y0, seed)
    c, d = _hash(xa, y0 + 1, seed), _hash(xb, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# a stroke in eight poses: the catch first, two poses pulling the blades through, the finish, four poses of recovery. Per pose: the oar's angle in the plan from square to the hull (degrees, + toward the bow), the blade's
# height (buried, at the surface or feathered above it: one, nought, minus one), how far the seat has slid (minus one: toward the stern) and how the body leans (minus one: forward to the
# stern; plus one: back toward the bow).
# The oars pass square to the hull between poses 0 and 1 and between 4 and 5, never in a pose, so no oar stands upright across the hull.
ANGLE = [55, -5, -30, -42, -20, 32, 48, 56]
BLADE = [1, 1, 1, 0, -1, -1, -1, 0]
SLIDE = [-1, 0, 1, 1, 1, 0, -1, -1]
LEAN = [-1, 0, 1, 1, 0, -1, -1, -1]
SURGE = [0, 1, 2, 2, 1, 1, 0, 0]           # the shell's place ahead of the catch's in each pose, in columns: it surges on the drive and settles back

SEATS = [3.6 + 1.4 * i for i in range(8)]   # metres from the stern: the stroke seat first, the bow seat last
COX = 2.0
LENGTH = 17.5
NEAR = (0, 2, 4, 6)                          # the stroke seat's side is ours: seats 8, 6, 4, 2 row on our side, 7, 5, 3, 1 on the far side
CREW = [  # (skin, hair) on ma_skin and ma_hair, stroke seat first
    (7.4, 3.0), (1.6, 0.4), (4.6, 1.4), (8.4, 6.0), (2.8, 0.8), (6.2, 4.0), (3.6, 1.0), (8.0, 1.8)]
COX_INK = (2.2, 0.6)
# the oars' look: dark shafts and blades (plain, no colours), the far oars' shafts a step lighter beyond their rowers, no hand pixel at the handle (it merges with the torso)
STYLE = dict(shaft=('ma_steel', 1.6), blade=('ma_steel', 2.4), far=True, far_shaft=('ma_steel', 3.0), hands=False)
OUT, IN = 2.6, 1.1                           # an oar's length outboard of its pin (to the blade's tip) and inboard (to the hands), metres


def line_px(x0, y0, x1, y1):
    """The pixels of a straight line from (x0, y0) to (x1, y1), in order, each once."""
    n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 2
    out = []
    for t in np.linspace(0, 1, n):
        q = (int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t)))
        if not out or out[-1] != q:
            out.append(q)
    return out


def oar_ends(phi, blade, A, Bq, Cd, far=False):
    """An oar's blade end and hands from its pin, in pixels (dx, dy), for an angle phi from square (+ toward the bow) and a blade height. Seen from the bank a little above the water and a little
    ahead: a metre along the hull is A px, a metre toward us Bq px across and Cd px down."""
    s, c = np.sin(np.radians(phi)), np.cos(np.radians(phi))
    side = -1 if far else 1
    h = {1: 1.0, 0: 0.3, -1: -0.6}[blade]
    out = (OUT * (s * A + side * c * Bq), side * OUT * c * Cd + h)
    hands = (-IN * (s * A + side * c * Bq), -side * IN * c * Cd - 0.6)
    return out, hands


def shell(T, P, p, x_off=0.0):
    """The eight at pose p, drawn with its stern at its place for the pose plus x_off: far oars, rowers, the coxswain, the hull, then the near oars in front of it. Returns the near blades' (x, row)."""
    W, A, Bq, Cd = P['W'], P['A'], P['Bq'], P['Cd']
    s = p % 8
    xs = P['X0'] + lap(p) + x_off
    phi, blade, slide, lean = ANGLE[s], BLADE[s], SLIDE[s], LEAN[s]
    blades = []
    shaft, tip = STYLE['shaft'], STYLE['blade']
    # the far oars first, beyond the far gunwale (their pins half a row above ours): only the part out past the rowers, from 2 px beyond the pin, with its blade
    for i, u in enumerate(SEATS):
        if i in NEAR:
            continue
        pin = (xs + u * A - 1.5, W - 1.6)
        (dx, dy), _ = oar_ends(phi, blade, A, Bq, Cd, far=True)
        pts = line_px(pin[0], pin[1], pin[0] + dx, pin[1] + dy)
        for j, (x, y) in enumerate(pts):
            if j >= len(pts) - 2 and blade < 1:
                T.dot(x, y, *tip)
            elif STYLE['far'] and j >= 2:
                T.dot(x, y, *STYLE['far_shaft'])
    # rowers, facing the stern (left): a head (face and hair), shoulders, a torso; the stroke seat nearest the coxswain
    for i, u in enumerate(SEATS):
        xr = int(round(xs + u * A)) + slide
        skin, hair = CREW[i]
        hx = xr + lean
        T.dot(hx, W - 4, 'ma_skin', skin + (1.2 if skin < 5 else 0.6))
        T.dot(hx + 1, W - 4, 'ma_hair', hair)
        sx = xr + (lean if lean < 0 else 0)
        T.dot(sx, W - 3, 'ma_denim', 3.2)
        T.dot(sx + 1, W - 3, 'ma_denim', 2.2)
        T.dot(xr, W - 2, 'ma_denim', 2.8)
        T.dot(xr + 1, W - 2, 'ma_denim', 1.8)
        T.dot(xr, W - 1, 'ma_steel', 1.4)
        T.dot(xr + 1, W - 1, 'ma_steel', 1.0)
    # the coxswain low in the stern, facing the crew and the bow (right): hair behind, face in front, a dark jacket
    cx = int(round(xs + COX * A))
    T.dot(cx, W - 3, 'ma_hair', COX_INK[1])
    T.dot(cx + 1, W - 3, 'ma_skin', COX_INK[0] + 1.2)
    T.dot(cx, W - 2, 'ma_steel', 1.6)
    T.dot(cx + 1, W - 2, 'ma_steel', 2.4)
    # the hull: one thin dark line, two rows where the crew sits, one at the ends, a pointed bow
    for x in range(int(np.floor(xs + 0.3 * A)), int(np.ceil(xs + LENGTH * A))):
        u = (x + 0.5 - xs) / A
        if 0.3 <= u <= LENGTH:
            T.dot(x, W, 'ma_hull', 0.8)
        if 2.6 <= u <= 14.6 and x % 3 == 0:
            T.dot(x, W - 1, 'ma_hull', 1.8)
    # the near oars, in front of the hull: from the hands down through the pin to the blade
    for i in NEAR:
        u = SEATS[i]
        pin = (xs + u * A - 1.5, W - 1.0)
        (dx, dy), (hx, hy) = oar_ends(phi, blade, A, Bq, Cd)
        pts = line_px(pin[0] + hx, pin[1] + hy, pin[0] + dx, pin[1] + dy)
        for j, (x, y) in enumerate(pts):
            if j == 0 and STYLE['hands']:
                T.dot(x, y, 'ma_skin', CREW[i][0] + 1.0)
            elif j >= len(pts) - 2 and blade < 1:
                T.dot(x, y, *tip)
            elif j == len(pts) - 1:
                T.dot(x, y, 'ma_foam', 6.2)          # a buried blade: the water it stirs
            else:
                T.dot(x, y, *shaft)
        blades.append(pts[-1])
    return blades


def wake(L, P, p, x_off=0.0):
    """The wake: two unbroken arms running back from the stern and spreading (the near one down toward us, the far one up), the water lighter on them, fading with distance. L: {(x, row): light}."""
    W, A, Cd = P['W'], P['A'], P['Cd']
    xs = P['X0'] + lap(p) + x_off + 0.3 * A
    for d in range(1, 24):
        fade = 1.0 - d / 24.0
        spread = 0.34 * d / A * Cd * 1.6
        for row, st in ((W + 1 + spread, 0.5), (W - 0.6 - 0.6 * spread, 0.3)):
            q = (int(round(xs - d)), int(round(row)))
            L[q] = max(L.get(q, 0.0), round(st * fade, 1))


def puddles(L, P, p):
    """The puddle each near blade leaves where it comes out at the finish, carried back past the stern with the river, fading over a stroke: a pale swirl either side of a darker heart. L: {(x, row): light}."""
    for j in range(4):
        pf = 8 * j + 3
        age = (p - pf) % BEATS
        if age >= 8:
            continue
        lift = (0.5, 0.5, 0.4, 0.4, 0.3, 0.3, 0.2, 0.2)[age]
        for x, y in shell(Tones(), P, pf):
            x -= flow(p) - flow(pf) if p >= pf else flow(p + BEATS) - flow(pf)
            if not 1 <= x < N - 1:
                continue
            for xx in (x - 1, x + 1):
                L[(xx, y)] = max(L.get((xx, y), 0.0), lift)
            L[(x, y)] = -0.6 * lift


def light_water(im, L, colour=(255, 240, 226)):
    """Lighten (or, below zero, darken) the water at each place of L by its amount."""
    c = np.array(colour, float)
    for (x, y), v in L.items():
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = im[y, x] + v * (c - im[y, x]) if v > 0 else im[y, x] * (1 + v)


# the geese, Canada geese resting on our own bank at the water's edge, 14-15 m away (4.9 px a metre in the art, 4.1 in the face: 0.8 m is 4-5 px), one standing tall, one sitting, one grazing:
# drawn facing left (flip faces right), no diagonals: k the black neck and head, rising straight from the front of a level body (straight down to the grass when grazing, its chin then hidden), w the white chin
# strap beside the head, b the grey-brown body, B its lit back, u the white under the tail at the back, l the legs
GEESE = {
    'stand': ['kw...',
              'k....',
              'bBBbu',
              '.l.l.'],
    'sit': ['kw...',
            'bBBbu'],
    'graze': ['kbBbu',
              'k..l.'],
}


def goose(T, kind, x, foot, flip=False):
    T.sprite(GEESE[kind], x, foot, {'k': ('ma_goose', 0.4), 'w': ('ma_goose', 9.2), 'b': ('ma_goose', 2.6), 'B': ('ma_goose', 3.6), 'd': ('ma_goose', 1.8),
                                    'u': ('ma_goose', 8.8), 'l': ('ma_goose', 1.0)}, flip=flip)


def bank(T, line, foot, seed=21):
    """The far bank: a ragged wall of autumn crowns from a skyline of (x, row) points down to the water, red maple, gold oak and russet in drifts, each billow lit on its upper left (the sun low
    behind us on the left), a darker band where the crowns meet the bank."""
    top = curve(line, XX) + 1.4 * (vn(XX / 1.3, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    kind = vn(XX / 5.0, YY / 4.0, 1.0, seed + 1)
    bill = vn(XX / 1.5, YY / 1.5, 1.0, seed + 2)
    lit = (bill > 0.55) & (vn((XX + 1) / 1.5, (YY + 1) / 1.5, 1.0, seed + 2) <= bill)
    deep = -1.4 * np.clip((YY - top) / 10.0, 0, 1)
    maple, oak = on & (kind < 0.46), on & (kind > 0.64)
    russet = on & ~maple & ~oak
    T.put(maple, 'ma_maple', whole(3.8 + 1.6 * lit + deep, 2))
    T.put(oak, 'ma_oak', whole(4.2 + 1.4 * lit + deep, 2))
    T.put(russet, 'ma_russet', whole(3.6 + 1.4 * lit + deep, 2))
    T.put(on & (YY >= foot - 1), 'ma_pine', 2.0 + 0.6 * (vn(XX / 2, YY, 1.0, seed + 3) > 0.5))
    return on


def boathouse(T, x0, x1, foot, eave, floor, ridge, hip, dome, doors, windows):
    """A brick boathouse of two storeys seen along its river front: pale trim at the eaves and between the storeys, a row of upper windows, arched bay doors open to the water, a slate hipped roof,
    and at its middle a white drum and a low white dome with a small lantern (no finial, no cross). dome: (first column, width, drum top row, dome top row)."""
    body = box(x0, eave, x1, foot - 1)
    T.put(body, 'ma_brick', whole(5.0 + 0.5 * (vn(XX / 2, YY, 1.0, 31) - 0.5) - 0.8 * (XX > x1 - 2), 2))
    T.put(box(x0, eave, x1, eave), 'ma_clapboard', 7.4)
    T.put(box(x0, floor, x1, floor), 'ma_clapboard', 6.8)
    for wx in windows:
        T.put(box(wx, eave + 2, wx, floor - 2), 'ma_slate', 1.6)
        T.dot(wx, eave + 2, 'ma_slate', 3.6)
    for dx, dw in doors:
        T.put(box(dx, floor + 2, dx + dw - 1, foot - 1), 'ma_wood', 0.8)
        T.put(box(dx + 1, floor + 1, dx + dw - 2, floor + 1), 'ma_wood', 0.8)
    # the roof: a trapezoid from the eaves to the ridge, its left hip catching the sun
    roof = poly([(x0 - 1, eave + 0.01), (x0 - 1 + hip, ridge), (x1 + 2 - hip, ridge), (x1 + 2, eave + 0.01)])
    T.put(roof, 'ma_slate', whole(3.4 + 0.3 * (vn(XX / 2, YY, 1.0, 33) - 0.5), 2))
    T.put(roof & (XX < x0 - 1 + hip), 'ma_slate', 4.4)
    T.put(roof & (YY == ridge), 'ma_slate', 5.0)
    # the drum and the dome, lit on the left: a drum as wide as the dome, a row of small windows (odd in number, or none), a round dome from its row insets, a one-pixel lantern
    dx0, dw, drum, top, dwin, insets = dome
    mid = dx0 + (dw - 1) / 2.0
    T.put(box(dx0, drum, dx0 + dw - 1, ridge - 1), 'ma_clapboard', whole(7.2 - 2.6 * (XX > mid), 2))
    T.put(box(dx0, drum, dx0 + dw - 1, drum), 'ma_clapboard', whole(5.8 - 2.0 * (XX > mid), 2))
    for wx in dwin:
        T.put(box(wx, drum + 1, wx, ridge - 1), 'ma_slate', 2.4)
    for k, y in enumerate(range(drum - 1, top - 1, -1)):
        a, b = dx0 + insets[k], dx0 + dw - 1 - insets[k]
        T.put(box(a, y, b, y), 'ma_clapboard', whole(np.where(XX < mid - 0.6, 8.6, np.where(XX < mid + 0.6, 7.4, 5.6)), 2))
        T.dot(a, y, 'ma_sunrise', 9.6)
    T.dot(int(round(mid)), top - 1, 'ma_clapboard', 6.4)


def shore(T, top, clear=(), seed=81):
    """Our own bank across the foot of the panel: a granite edge at the water on row `top`, lit along its top, then autumn grass sloping up toward us with a few fallen leaves lying still, none under the columns in `clear` (where the geese stand)."""
    T.put(YY == top, 'ma_granite', whole(4.6 + 0.6 * (vn(XX / 2, YY, 1.0, seed) - 0.5), 2))
    T.put(YY > top, 'ma_salt_hay', whole(4.6 + 0.8 * (vn(XX / 2.5, YY / 1.5, 1.0, seed + 1) - 0.5) - 0.3 * (YY - top), 2))
    for x in range(N):
        y = top + 1 + int(vn(np.array([x / 1.0]), np.array([0.0]), 1.0, seed + 2)[0] * 3)
        if x not in clear and vn(np.array([x / 1.0]), np.array([5.0]), 1.0, seed + 3)[0] > 0.78:
            T.dot(x, y, 'ma_maple' if x % 3 else 'ma_oak', 3.6)


def sky_row(stops, y):
    return np.interp(y, [r for r, _ in stops], [v for _, v in stops])


def river(im, P):
    """The river below the far bank's waterline: the mirror of the sky and the bank (softened over 3 x 3 pixels), mixed with the water's own rose and violet, darker toward us, its rows slid in pairs by soft ripples; the long
    pale dashes of sky laid by `ripples`."""
    B = P['B']
    soft = im.copy()
    pad = np.pad(im, ((1, 1), (1, 1), (0, 0)), mode='edge')
    soft[:] = sum(pad[1 + dy:1 + dy + N, 1 + dx:1 + dx + N] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9.0
    for y in range(B + 1, N):
        t = (y - B) / float(N - 1 - B)
        src = B - (y - B) + 1
        amp = 1.0 + 1.2 * t
        sh = int(round(amp * 2 * (vn(np.array([7.0]), np.array([y // 2 * 1.0]), 1.3, 41)[0] - 0.5)))
        base = colours('ma_charles_water', np.full(N, P['water'][0] + (P['water'][1] - P['water'][0]) * t))
        if src >= 0:
            row = soft[src, (np.arange(N) - sh) % N]
        else:
            row = colours('ma_sunrise', np.full(N, sky_row(P['sky'], src)))
        k = 0.56 - 0.26 * t
        im[y] = (k * row + (1 - k) * base) * 0.94


def ripples(im, P, p):
    """The river's marks, long pale dashes of sky and a few darker troughs, sliding toward the stern with the river; each row's pattern repeats across the panel, so the loop closes."""
    B = P['B']
    xs = np.arange(N) + flow(p)
    for y in range(B + 1, P['shore']):
        t = (y - B) / float(N - 1 - B)
        cells = int(round(N / (5.0 + 9.0 * t)))
        dash = vnp(xs, np.full(N, y * 1.0), cells, 43)
        c = im[y]
        c = np.where((dash > 0.86)[:, None], c + 0.22 * (255 - c), c)
        im[y] = np.where((dash < 0.10)[:, None], c * 0.86, c)


def mist(im, P, p):
    """Ragged mist lying on the water: bands of (row, half-thickness, strength), each thick in ragged lobes with thinner water between, its top lit peach and its foot lilac; it thins slowly to
    the loop's middle and gathers again, swaying a little; the bands on the near water drift back past the shell with the river, the one at the far bank's foot holds. Laid in six levels, so it never shimmers."""
    sway = 1.6 * np.sin(2 * np.pi * p / BEATS)
    thin = 0.16 * (1 - np.cos(2 * np.pi * p / BEATS)) / 2
    a = np.zeros((N, N))
    mid_all = np.zeros((N, N))
    hw_all = np.ones((N, N))
    for k, (c0, hw0, strength) in enumerate(P['mist']):
        X = XX + sway + (flow(p) if k else 0)
        mid = c0 + 2.0 * (vnp(X, 0 * XX, 5, 51 + k) - 0.5)
        hw = hw0 * (0.6 + 0.8 * vnp(X, 0 * XX, 7, 53 + k))
        band = np.clip(1 - np.abs(YY - mid) / hw, 0, 1) ** 0.7
        lobes = np.clip((vnp(X, 0 * XX + 3.0 * k, 6, 57 + k) - 0.22) / 0.3, 0, 1)
        dens = strength * band * (0.5 + 0.7 * vnp(X, YY / 1.7, 11, 55 + k)) * (0.45 + 0.55 * lobes)
        ak = np.clip((dens - 0.18 - thin) / 0.3, 0, 1)
        take = ak > a
        mid_all, hw_all = np.where(take, mid, mid_all), np.where(take, hw, hw_all)
        a = np.maximum(a, ak)
    a = np.round(a * 5) / 5 * 0.9
    a[YY <= P['B'] - 3] = 0
    col = colours('ma_charles_mist', np.clip(8.8 - 1.8 * np.clip((YY - mid_all + hw_all * 0.5) / (hw_all + 0.1), 0, 1) + 0.4 * (XX < 24), 0, 10))
    im[:] = im * (1 - a[..., None]) + col * a[..., None]


def lay_over(im, T):
    """Colour the painted pixels of T over im; returns the mask painted."""
    T.lay(im)
    return T.step >= 0


def reflect_shell(im, Ts, W, p, seed=61):
    """The shell's mirror under its waterline, darker and mixed with the water, broken into open water where the river's ripples pass under it."""
    src = np.zeros((N, N, 3))
    on = lay_over(src, Ts)
    gap = vnp(XX + flow(p), YY, 32, seed) > 0.62
    for y in range(W - 5, W + 1):
        ry = 2 * W + 1 - y
        if 0 <= ry < N:
            m = on[y] & ~gap[ry]
            im[ry, m] = im[ry, m] * 0.7 + src[y, m] * 0.3 * 0.7


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(72.0, 16.2, 9.0),
        sky=[(-40, 2.4), (0, 4.4), (6, 5.6), (12, 7.0), (20, 8.6), (28, 9.2)],
        # the far bank 55 m away: crowns 12-19 m high, the waterline on row 28
        skyline=[(0, 7), (3, 5), (7, 8), (10, 12), (14, 15), (35, 15), (39, 11), (43, 6), (48, 4), (53, 7), (57, 5), (61, 9), (64, 8)],
        B=28,
        boathouse=dict(x0=10, x1=40, foot=28, eave=17, floor=23, ridge=13, hip=5, dome=(20, 9, 11, 7, (), (0, 0, 1, 2)),
                       doors=[(12, 3), (17, 3), (27, 3), (32, 3), (37, 3)], windows=[12, 15, 18, 21, 28, 31, 34, 37]),
        float=(8, 42),
        water=(6.0, 3.4),
        mist=[(28.6, 2.6, 0.9), (41.0, 6.5, 1.7)],
        # the shell 24 m away: 3.0 px a metre, its waterline on row 43; a metre toward us is 0.9 px across and 1.1 px down
        W=43, A=3.0, Bq=-0.9, Cd=1.125, X0=6.0,
        shore=58,
        # the geese on our bank 14 m away, feet on the grass four rows in from its edge, apart
        geese=[('stand', 41, 62, False), ('sit', 49, 62, True), ('graze', 57, 62, False)],
    ),
    False: dict(
        cam=(56.0, 25, 9.0),
        sky=[(-40, 3.4), (0, 4.8), (14, 5.4), (26, 6.6), (34, 7.8)],
        skyline=[(0, 9), (3, 7), (7, 10), (10, 18), (12, 25), (18, 27), (28, 26), (36, 27), (42, 26), (46, 27), (58, 27), (60, 16), (62, 12), (64, 13)],
        B=34,
        boathouse=dict(x0=45, x1=66, foot=34, eave=26, floor=30, ridge=22, hip=3, dome=(52, 7, 20, 17, (), (0, 0, 1)),
                       doors=[(46, 2), (50, 2), (58, 2), (62, 2)], windows=[47, 50, 53, 57, 60, 63]),
        float=(43, 63),
        water=(5.8, 3.0),
        mist=[(34.6, 2.4, 0.9), (48.0, 5.6, 1.7)],
        W=50, A=2.8, Bq=-0.84, Cd=1.26, X0=7.5,
        shore=59,
        geese=[('stand', 3, 63, False), ('graze', 11, 63, True), ('sit', 19, 63, True)],
    ),
}


_BACK = {}


def backdrop(art):
    """What never moves: sky, far bank and boathouse, the river's mirror of them, the float."""
    if art not in _BACK:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], ramp='ma_sunrise')
        bank(T, P['skyline'], P['B'] - 1)
        boathouse(T, **P['boathouse'])
        im = np.zeros((N, N, 3))
        T.lay(im)
        river(im, P)
        F = Tones()
        a, b = P['float']
        F.put(box(a, P['B'], b, P['B']), 'ma_wood', whole(5.0 + 0.6 * (vn(XX / 2, YY, 1.0, 71) - 0.5), 2))
        F.put(box(a + 1, P['B'] + 1, b - 1, P['B'] + 1), 'ma_wood', 1.6)
        shore(F, P['shore'], {x + i for _, x, _, _ in P['geese'] for i in range(-1, 6)})
        F.lay(im)
        _BACK[art] = im
    return _BACK[art].copy()


def frame_at(p, art):
    P = PLAN[art]
    im = backdrop(art)
    ripples(im, P, p)
    mist(im, P, p)
    G = Tones()
    for kind, x, foot, flip in P['geese']:
        goose(G, kind, x, foot, flip)
    G.lay(im)
    L = {}
    puddles(L, P, p)
    wake(L, P, p)
    light_water(im, L)
    S = Tones()
    shell(S, P, p)
    reflect_shell(im, S, P['W'], p)
    S.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crew')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_sunrise', i / 10))) for t in TEXT for i in range(48, 101)) >= 4.55
    skies = {'charles sunrise': [(y, pk.shade('ma_sunrise', s)) for y, s in PLAN[False]['sky'] if y >= 0]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
