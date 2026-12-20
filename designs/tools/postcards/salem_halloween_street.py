"""salem-halloween-street: a lane of dark gabled houses in Salem on Halloween at dusk, jack-o'-lanterns on every step, people in costumes strolling with lanterns, a black cat on a fence; Massachusetts, the opener, on a 64x64 LED panel.

The picture. Dusk on Halloween in a narrow lane of Salem, looking across it. On the far side stand old dark gabled houses, clapboard and shingle, two with their gable ends to the lane and one with its long
roof toward it, warm lamplit windows (one sash bar each), plain doors with lit fanlights and granite steps with small glowing jack-o'-lanterns on every step, a gas lamp on its one post between them. Above the
roofs the sky deepens from rose low down to violet overhead. Near us on the left a granite stoop climbs out of the panel's corner, a carved jack-o'-lantern on each step, of unlike sizes, two turned away.
Near us on the right a plain board fence runs along the sidewalk, and on its top board stands a black cat with its back arched and its tail curled up. Between them, on the lane, people stroll by with
lanterns: a parent with a child in a pumpkin suit and a child in a robot suit, then a second parent with a child in a dinosaur suit and a child in a bee suit.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The strollers walk left to right across the lane, a panel's width a loop, leaving behind the fence as they come in past the
stoop, so the loop closes with no one turning back. The cat turns its head to watch the first group go by and its tail tip curls and uncurls slowly; the candles in the jack-o'-lanterns breathe slowly,
each over many poses; windows and the gas lamp are steady. Frame 0: both groups in the open lane, the cat looking along the fence.

The face. The sky holds the clock; a low house stands under it, the tall gables rise only at the panel's sides, and everything that moves is below row 28.

Scale (a person is 1.7 m; a cat 0.25 m tall and 0.45 m long). One pinhole camera per version, the eye 1.7 m up and level, so every adult's head stands on the horizon. Art: f = 48 px a metre at 1 m,
horizon on row 38; the strollers 6.8 m away (an adult 12 rows, a child of 1.1-1.2 m 8 rows); the far house fronts 13 m away (3.7 px a metre: eaves 5.5 m, ridges 8.5-9.5 m); the stoop 3.2 m away
(a jack-o'-lantern of 0.3-0.45 m is 5-7 px); the fence 2.7 m away, its top board 1.2 m up on row 47, the cat on it 8 px long and 4-5 rows to its back. Face: f = 44, horizon on row 44; the strollers
6.2 m away (the same 12 rows), the houses 11 m away, the stoop 3.4 m, the fence 2.6 m (the same cat).

Ramps (ma_*) set here for the series; see "Set by the opener of Massachusetts" in the brief. Helpers in the picture: `sky`, `stars`, `house` (a gabled house front from its measures in pixels: clapboard or
shingle, gable end or long roof, windows with one sash bar, a door with a fanlight, granite steps with small lanterns, a chimney), `gas_lamp`, `lane` (sidewalks, curb and street with warm pools),
`stoop` (granite steps in profile), `pumpkin` (a jack-o'-lantern from a hand-drawn sprite, its candle breathing), `fence` (plain boards under a cap board), `cat`, `walkers` (hand-drawn strollers in
side profile, each with a lantern on a short bail). Helpers tested in still scenes only, for the series: `ridge`, `water`, `glow`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salem-halloween-street'
FRAMES, SPEED = 48, 200
META = {"title": "Halloween in Salem", "category": "creative",
        "description": "A lane of dark gabled houses in Salem at dusk on Halloween: jack-o'-lanterns glow on every step, families in costumes stroll by with lanterns and a black cat watches from a fence. "
                       "#massachusetts #halloween #pixelart"}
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


# ---- the far houses

def window(T, x, y, w, h, lit, sash=True):
    """A window from (x, y), w by h px: lit (a step on ma_candle) or dark (None), one sash bar across its middle (never an upright: no + anywhere)."""
    on = box(x, y, x + w - 1, y + h - 1)
    if lit is None:
        T.put(on, 'ma_slate', 1.0)
        T.put(on & (YY == y), 'ma_dusk', 3.0)              # the sky's glint on the top pane
        return on
    T.put(on, 'ma_candle', whole(lit - 0.6 * (YY < y + h / 2) + 0.4 * (XX == x + w // 2), 2))
    if sash and h >= 4:
        T.put(on & (YY == y + (h - 1) // 2), 'ma_candle', lit - 2.4)
    return on


def house(T, x0, x1, foot, eave, ridge, wall, roof='ma_slate', kind='gable', windows=(), door=None, chimney=None, steps=None, seed=1):
    """A far house front from column x0 to x1, its sill on row `foot`, eaves on row `eave`, the ridge on row `ridge`. wall: (ramp, step); kind 'gable' (the gable end to the lane, the rakes symmetric
    about the middle) or 'long' (the long side to the lane, the roof a plane rising to a level ridge). Clapboard is faint level courses every second row, broken in places; shingle a faint stagger.
    windows: (x, y, w, h, lit or None); door: (x, w, h, fanlight lit or None); chimney: (x, w, top); steps: (x, w, rows, lanterns) granite steps under the door with small lanterns [(x, size)]."""
    ramp, step = wall
    mid = (x0 + x1) / 2.0
    if kind == 'gable':
        half = (x1 - x0) / 2.0 + 1.0
        slope = (eave - ridge) / half
        top = np.maximum(ridge + slope * np.abs(XX + 0.5 - (mid + 0.5)), ridge)
        body = (XX >= x0) & (XX <= x1) & (YY >= np.where(YY >= eave, eave, np.round(top))) & (YY <= foot)
        rake = (XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= np.round(top) - 1) & (YY < np.round(top) + 1) & (YY < eave + 1)
    else:
        body = (XX >= x0) & (XX <= x1) & (YY >= eave) & (YY <= foot)
        rake = (XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= ridge) & (YY < eave)
    tex = 0.35 * (vn(XX / 3.0, YY, 1.0, seed) - 0.5)
    if ramp == 'ma_shingle':
        course = ((YY + (XX // 3) % 2) % 2 == 0) & (vn(XX, YY, 1.5, seed + 3) > 0.45)
    else:
        course = (YY % 2 == 0) & (vn(XX / 4.0, YY, 1.0, seed + 5) > 0.3)
    warm = 0.9 * np.clip((YY - (eave + 4)) / max(1.0, foot - eave - 4), 0, 1)
    T.put(body, ramp, whole(step + tex - 0.5 * course + warm, 2))
    # the roof: a dark plane (long side) or the rakes' boards (gable end), its upper edge catching the sky
    if kind == 'long':
        T.put(rake, roof, whole(1.4 + 0.4 * (vn(XX / 2, YY, 1.0, seed + 7) - 0.5), 2))
        T.put(rake & (YY == ridge), roof, 3.6)
        T.put(box(x0 - 1, eave, x1 + 1, eave), roof, 0.6)
    else:
        T.put(rake, roof, 1.2)
        edge = rake & ~np.roll(rake, 1, 0)
        T.put(edge, roof, 3.4)
    if chimney:
        cx, cw, ct = chimney
        base = ridge + 2 if kind == 'gable' else ridge + 1
        T.put(box(cx, ct, cx + cw - 1, base), 'ma_brick', 2.0)
        T.put(box(cx, ct, cx + cw - 1, ct), 'ma_brick', 3.0)
    for wx, wy, ww, wh, lit in windows:
        window(T, wx, wy, ww, wh, lit)
    if door:
        dx, dw, dh, fan = door
        T.put(box(dx, foot - dh + 1, dx + dw - 1, foot), 'ma_wood', 0.6)
        if fan is not None:
            T.put(box(dx, foot - dh, dx + dw - 1, foot - dh), 'ma_candle', fan)
    if steps:
        sx, sw, rows, lanterns = steps
        for r in range(rows):
            T.put(box(sx - r, foot + 1 + r, sx + sw - 1 + r, foot + 1 + r), 'ma_granite', 3.0 - 0.6 * r)
        for lx, size, ly in lanterns:
            little_lantern(T, lx, ly, size)
    return body | rake


def little_lantern(T, x, foot, size=2):
    """A jack-o'-lantern far off on a step: 2 or 3 px of pumpkin, a lit carved pixel, sitting on row `foot`."""
    if size >= 3:
        T.put(box(x, foot - 1, x + 2, foot), 'ma_pumpkin', 4.6)
        T.dot(x + 1, foot - 2, 'ma_pine', 2.0)
        T.dot(x + 1, foot - 1, 'ma_candle', 7.0)
    else:
        T.put(box(x, foot - 1, x + 1, foot), 'ma_pumpkin', 4.4)
        T.dot(x + 1, foot - 1, 'ma_candle', 6.6)


def gas_lamp(T, x, foot, top):
    """A gas lamp on one upright post: the post from `foot` up to the lantern, a lantern 3 px wide and 4 tall with a cap as wide as it (no arm, no finial)."""
    T.put(box(x, top + 4, x, foot), 'ma_steel', 1.0)
    T.put(box(x - 1, top + 4, x + 1, top + 4), 'ma_steel', 1.4)
    T.put(box(x - 1, top + 1, x + 1, top + 3), 'ma_candle', 8.4)
    T.put(box(x - 1, top, x + 1, top), 'ma_steel', 1.6)


def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


# ---- the lane

def lane(T, cam, far_foot, curb, near_from, warm, seed=11):
    """Ground from the far houses' sills (far_foot) down: the far brick sidewalk, a granite curb, the street in perspective, our own brick sidewalk from row near_from. warm: (x, row, reach, lift)
    pools of light from windows, lamps and lanterns."""
    on = YY > far_foot
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.3)
    tone = np.where(YY < curb, 2.2, 2.2 + 0.4 * np.clip((YY - curb) / 12.0, 0, 1))
    walk = on & (YY < curb)
    street = on & (YY >= curb + 1) & (YY < near_from)
    near = on & (YY >= near_from)
    T.put(walk, 'ma_brick', whole(1.6 + 0.4 * (vn(XX / 2, YY, 1.0, seed) - 0.5), 2))
    T.put(on & (YY == curb), 'ma_granite', 2.6)
    T.put(street, 'ma_cobble', whole(tone + 0.5 * (vn(XX / (1.0 + 6.0 / z), YY, 1.0, seed + 1) - 0.5), 2))
    T.put(near, 'ma_brick', whole(1.3 + 0.5 * (vn(XX / 3, YY / 2, 1.0, seed + 2) - 0.5) - 0.4 * ((YY % 3 == 0) & (vn(XX / 5, YY, 1.0, seed + 3) > 0.4)), 2))
    for x, y, reach, lift in warm:
        glow(T, x, y, reach, lift, only=on)
    return on


def leaves(T, spots):
    """A few fallen leaves lying still on the ground: (x, row, ramp, step)."""
    for x, y, ramp, st in spots:
        T.dot(x, y, ramp, st)


# ---- the near stoop and its jack-o'-lanterns

def stoop(T, x0, foot, treads, riser, tread, step0=3.4, seed=9):
    """Granite steps seen in profile, climbing to the right out of the panel: `treads` steps, each `riser` rows high and `tread` columns deep, the lowest step's front at column x0, the ground on
    row `foot` (it may lie below the panel). Each tread's top edge is lit, each riser's face a little darker, the end toward us faintly mottled. Returns each tread's (top row, first column, last
    column), lowest first."""
    tops = []
    for i in range(treads):
        y_top = foot - (i + 1) * riser + 1
        xl = x0 + i * tread
        T.put(box(xl, y_top, N - 1, foot), 'ma_granite', whole(step0 + 0.4 * i + 0.4 * (vn(XX / 2, YY / 2, 1.0, seed) - 0.5), 2))
        T.put(box(xl, y_top, N - 1, y_top), 'ma_granite', step0 + 1.8 + 0.4 * i)
        T.put(box(xl, y_top + 1, xl, foot), 'ma_granite', step0 - 1.4)
        tops.append((y_top - 1, xl, xl + tread - 1))
    return tops


# jack-o'-lanterns, hand-drawn: o shell, O shell's lit side, r rib (shade), g stem, G stem lit, Y carved light (triangle eyes, a toothy grin), y the carving's dimmer edge
PUMPKINS = {
    'big': ['....gG...',
            '..rOOOor.',
            '.ooYoOYoo',
            'oYYYoYYYo',
            'oroOoooro',
            'oYYYYYYYo',
            '.oYYoYYo.',
            '..rooor..'],
    'mid': ['...gG..',
            '.rOOor.',
            'oYoOYoo',
            'YYYoYYo',
            'oooOooo',
            'oYYYYYo',
            '.oYoYo.',
            '..ooo..'],
    'small': ['..gG..',
              '.rOOr.',
              'oYoOYo',
              'oyYYyo',
              '.oooo.'],
    'back': ['...Gg...',
             '.roOOro.',
             'ooOOrooo',
             'oroOrooo',
             'oroOroor',
             '.roOroo.',
             '..rooo..'],
    'back_small': ['.Gg..',
                   'rOOro',
                   'oOroo',
                   '.ooo.'],
}


def pumpkin(T, kind, x, foot, candle, flip=False):
    """A jack-o'-lantern sitting with its last row on row `foot`; candle 0..1 the light inside (the carved face from amber to bright; the shell a little warmer)."""
    lit = 0.6 + 0.4 * candle
    legend = {'o': ('ma_pumpkin', 4.2 + 0.4 * lit), 'O': ('ma_pumpkin', 5.4 + 0.4 * lit), 'r': ('ma_pumpkin', 2.6), 'g': ('ma_wood', 3.0), 'G': ('ma_oak', 3.6),
              'y': ('ma_candle', 6.0 + 1.6 * lit), 'Y': ('ma_candle', 7.2 + 1.8 * lit)}
    T.sprite(PUMPKINS[kind], x, foot, legend, flip=flip)


# ---- the fence and the cat

def fence(T, x0, x1, top, foot, seed=13):
    """A plain board fence from column x0 to x1: upright boards of unlike widths under one level cap board on row `top` (T junctions only, no rails on our side), weathered dark wood."""
    edges = [x0]
    k = 0
    while edges[-1] < x1:
        k += 1
        edges.append(edges[-1] + (4 if k % 3 else 3) + (k % 2))
    for i in range(len(edges) - 1):
        a, b = edges[i], edges[i + 1] - 1
        on = box(a, top + 2, b, foot)
        T.put(on, 'ma_wood', whole(3.2 + 0.4 * (i % 2) + 0.6 * (vn(XX / 1.5, YY / 4, 1.0, seed + i) - 0.5) - 0.8 * np.clip((YY - top) / 30.0, 0, 1), 2))
        T.put(box(b, top + 2, b, foot), 'ma_wood', 1.4)
    T.put(box(x0, top, x1, top), 'ma_wood', 5.0)
    T.put(box(x0, top + 1, x1, top + 1), 'ma_wood', 2.0)


# the black cat, standing on the fence's top board, facing left: back arched high, head low at the front with two ears and a gap between them, legs straight, tail up from the rump curling forward
# at its tip. Poses: looking along the fence, its head turned toward the lane (the ears closer, the eye moved), and the tail's tip curled further. c body, C its rim of light, k ear, e the one eye
CAT = {
    'look': ['.........CC',
             '.....cc....C',
             'k.k.cccc...C',
             'kkkcccccc.C.',
             'ceccccccccc.',
             'ccc.....ccc.',
             '.c.c....c.c.',
             '.c.c....c.c.'],
    'turn': ['.........CC',
             '.....cc....C',
             '.kk.cccc...C',
             'kkkcccccc.C.',
             'ccecccccccc.',
             'ccc.....ccc.',
             '.c.c....c.c.',
             '.c.c....c.c.'],
    'curl': ['.........C.',
             '.....cc...CC',
             'k.k.cccc...C',
             'kkkcccccc.C.',
             'ceccccccccc.',
             'ccc.....ccc.',
             '.c.c....c.c.',
             '.c.c....c.c.'],
}


def cat(T, pose, x, foot):
    T.sprite(CAT[pose], x, foot, {'c': ('ma_cat', 1.0), 'C': ('ma_cat', 1.4), 'k': ('ma_cat', 1.6), 'e': ('ma_oak', 4.6)})


# ---- the strollers, in side profile walking to the right; two poses each (legs in a stride, legs passing)
# h hair, s skin, n skin lit by the lantern (brow, cheek, chin), N its brightest (the nose), e the one eye, c coat or costume, C its lit front edge, d a sleeve's shade, b a costume's second colour, B its lit edge, w a pale part
# (wings), v a robot's eye light, a an antenna, p trousers or tights, k shoes, f hand (skin), l the lantern's bail, L the lantern's light, t the lantern's top
LEGS = {
    'adult': (['..pp..',
               '.p..p.',
               'p....p',
               'k....kk'],
              ['..pp..',
               '..pp..',
               '..pp..',
               '..kkk.']),
    'child': (['.p..p.',
               'k...kk'],
              ['..pp..',
               '..kkk.']),
}
BODIES = {
    'adult_a': ['.HHH..',
                'hhnnn.',
                'hsneN.',
                '.hnnn.',
                '..sn..',
                '.ccCC.',
                'ccccC.',
                'ccdcC.',
                'ccdcC.',
                'cccdCf',
                'ccccC.',
                'ccccC.'],
    'adult_b': ['.HHH..',
                'hhhsn.',
                'hhsen.',
                'hhss..',
                'h.ss..',
                '.ccCC.',
                'ccccC.',
                'ccdcC.',
                'ccdcC.',
                'cccdCf',
                '.cccC.',
                '.bbbB.'],
    'pumpkin': ['.HHH..',
                'hseN..',
                '.hnn..',
                '..bb..',
                '.ccCC.',
                'cdccCf',
                'cdccC.',
                'cdccc.',
                '.cccC.'],
    'robot': ['..ra..',
              '..a...',
              'ccccC.',
              'cccCv.',
              'ccccC.',
              '.dd...',
              'ccccC.',
              'cdbcCf',
              '.ccC..'],
    'dino': ['..ccC..',
             '.bccccC',
             'bccen..',
             '.ccss..',
             'bccCC..',
             '.cccCf.',
             'bcccC..',
             'ccccC..',
             'c.cccC.'],
    'bee': ['.HHH..',
            'hseN..',
            '.hnn..',
            'w.cC..',
            'wwbBf.',
            '.ccC..',
            '.bbB..',
            '.ccC..'],
}


def figure(kind, pose):
    """A stroller's rows: its body over its legs at pose 0 (stride) or 1 (passing); a dinosaur's tail rests on the ground behind its legs."""
    body = BODIES[kind]
    legs = LEGS['adult' if kind.startswith('adult') else 'child'][pose]
    w = max(len(r) for r in body)
    rows = [r.ljust(w, '.') for r in body] + [r.ljust(w, '.')[:w] if len(r) <= w else r for r in legs]
    if kind == 'dino':
        rows[-2] = 'c' + rows[-2][1:]
        rows[-1] = 'c' + rows[-1][1:]
    return rows


def person_ink(skin, hair, cloth, second=None, trousers=('ma_denim', 1.4), lit=1.0):
    """A figure's legend: skin on ma_skin, hair on ma_hair, cloth and a second colour as (ramp, step); lit 0..1 how much warm light from its lantern reaches its front."""
    second = second or cloth
    return dict(h=('ma_hair', hair), H=('ma_hair', hair + 2.6), s=('ma_skin', skin), n=('ma_skin', skin + (1.2 if skin < 5 else 0.6) * lit), N=('ma_skin', skin + (2.0 if skin < 5 else 1.0) * lit), e=('ma_hair', 0.0), f=('ma_skin', skin + 1.0),
                c=(cloth[0], cloth[1]), C=(cloth[0], cloth[1] + 1.0 + 0.8 * lit), d=(cloth[0], cloth[1] - 0.8), b=(second[0], second[1]), B=(second[0], second[1] + 1.4),
                w=('ma_silver', 5.6), v=('ma_cloth_teal', 6.4), a=('ma_silver', 5.0), r=('ma_cloth_red', 5.0), p=trousers, k=('ma_steel', 0.6),
                l=('ma_steel', 2.6), t=('ma_steel', 2.0), L=('ma_candle', 7.6))


# who strolls: (kind, offset along the lap, legend arguments); the first group (a robot, a parent, a pumpkin) and the second (a bee, a parent, a dinosaur), each leading child in front
WALKERS = [
    ('robot', 0, dict(skin=6.0, hair=2.0, cloth=('ma_silver', 4.2), second=('ma_cloth_red', 5.4), trousers=('ma_silver', 3.0))),
    ('adult_a', 7, dict(skin=1.8, hair=0.4, cloth=('ma_cloth_plum', 2.4), trousers=('ma_steel', 1.4))),
    ('pumpkin', 14, dict(skin=4.4, hair=1.0, cloth=('ma_pumpkin', 4.8), second=('ma_cloth_green', 2.6), trousers=('ma_steel', 1.0))),
    ('bee', 25, dict(skin=2.8, hair=0.6, cloth=('ma_cloth_yellow', 3.6), second=('ma_cat', 1.4), trousers=('ma_steel', 0.8))),
    ('adult_b', 31, dict(skin=8.0, hair=4.4, cloth=('ma_cloth_teal', 2.2), second=('ma_denim', 2.0), trousers=('ma_denim', 1.8))),
    ('dino', 38, dict(skin=6.6, hair=3.0, cloth=('ma_cloth_green', 3.4), second=('ma_cloth_green', 5.4), trousers=('ma_cloth_green', 2.4))),
]


def walkers(T, p, x0, foot, ground=None):
    """Every stroller at pose p: each moves 2 px a pose, a whole lap of the panel's 64 columns a loop, drawn twice so it leaves at one edge as it comes in at the other; neighbours step out of time.
    A lantern hangs from each hand on a 1 px bail, always the same distance below it: a dark top, then two rows of light, 1 px wide for a child and 2 for an adult; its light warms the ground."""
    lamps = []
    for i, (kind, off, ink) in enumerate(WALKERS):
        x = (x0 + off + 2 * p) % N
        rows = figure(kind, (p + i) % 2)
        y0 = foot - len(rows) + 1
        hands = [(xi, y0 + j) for j, r in enumerate(rows) for xi, ch in enumerate(r) if ch == 'f']
        for xx in (x, x - N):
            for hx, hy in hands:
                lamps.append((xx + hx, hy, kind.startswith('adult')))
    if ground is not None:
        for lx, ly, big in lamps:
            glow(T, lx + 0.5, foot, 3.5, 1.4, only=ground)
    for i, (kind, off, ink) in enumerate(WALKERS):
        x = (x0 + off + 2 * p) % N
        rows = figure(kind, (p + i) % 2)
        for xx in (x, x - N):
            T.sprite(rows, xx, foot, person_ink(**ink))
    for lx, ly, big in lamps:
        T.dot(lx, ly + 1, 'ma_steel', 2.6)
        T.dot(lx, ly + 2, 'ma_steel', 1.6)
        for dy in (3, 4):
            T.dot(lx, ly + dy, 'ma_candle', 8.0 if dy == 3 else 7.0)
            if big:
                T.dot(lx + 1, ly + dy, 'ma_candle', 7.0 if dy == 3 else 6.2)
        if big:
            T.dot(lx + 1, ly + 2, 'ma_steel', 1.6)


# ---- tested in still scenes only, for the series' other designs

def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='ma_russet', seed=3):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest, lifting toward the haze at its foot."""
    top = curve(line, XX) + 0.7 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 2))
    return on


def water(T, top, foot, far, near, ramp='ma_sea', seed=17):
    """Open water from row `top` (the horizon) to `foot`: a step from far to near, long soft swells, brighter crests broken into dashes of unlike length."""
    on = (YY >= top) & (YY <= foot)
    t = np.clip((YY - top) / max(1.0, foot - top), 0, 1)
    sw = vn(XX / (6 + 10 * (1 - t)), YY, 1.0, seed)
    T.put(on, ramp, whole(far + (near - far) * t + 0.8 * (sw - 0.5) + 1.2 * (sw > 0.82), 4 if ramp in FINE else 2))
    return on


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(48.0, 36),
        sky=[(0, 1.8), (8, 3.0), (16, 4.2), (26, 5.6), (36, 7.2)],
        glow=(6, 34, 22, 1.6),
        stars=[(27, 2, 7.4), (44, 5, 7.0), (55, 1, 7.6), (62, 6, 7.0)],
        # far house fronts 14 m away (3.4 px a metre): sills on row 42, eaves 5.5 m up (row 23-24), ridges 8.5-9.5 m (rows 9-11)
        houses=[
            dict(x0=17, x1=36, foot=42, eave=23, ridge=9, wall=('ma_wood', 2.8), kind='gable',
                 windows=[(20, 25, 3, 4, 6.6), (31, 25, 3, 4, None), (30, 33, 3, 5, 6.8)],
                 door=(21, 3, 7, 6.0), chimney=None, steps=(21, 4, 1, [(19, 2, 42), (25, 2, 42)]), seed=1),
            dict(x0=41, x1=58, foot=42, eave=24, ridge=11, wall=('ma_shingle', 2.6), kind='gable',
                 windows=[(44, 26, 3, 4, None), (53, 26, 3, 4, 6.4), (44, 33, 3, 5, 7.0)],
                 door=(52, 3, 7, 6.2), chimney=None, steps=(52, 4, 1, [(50, 2, 42), (56, 3, 42)]), seed=3),
            dict(x0=62, x1=75, foot=42, eave=25, ridge=17, wall=('ma_slate', 3.2), kind='long',
                 windows=[(63, 28, 3, 4, 6.2)], door=None, chimney=None, steps=None, seed=2),
        ],
        # back sheds and yards between the houses, dark under the trees
        backs=[(37, 40, 26, 42), (59, 61, 27, 42)],
        trees=[(39, 15, 4.0), (60, 18, 3.4)],
        lamp=(39, 42, 28),
        lane=dict(far_foot=42, curb=44, near_from=55),
        warm=[(22, 43, 4, 1.2), (31, 43, 4, 0.8), (45, 43, 4, 1.0), (39, 38, 6, 1.6), (53, 43, 4, 1.0), (54, 60, 10, 1.8)],
        leaves=[(20, 58, 'ma_maple', 3.0), (31, 61, 'ma_oak', 3.0), (25, 56, 'ma_maple', 2.0), (37, 59, 'ma_oak', 2.4)],
        # the strollers 5.1 m away: an adult 16 rows from row 36 (the horizon) to 51
        walk=(18, 51),
        # the stoop 2.6 m away (18.5 px a metre): risers 0.17 m (3 rows), treads 0.32 m (6 columns), the ground below the panel
        stoop=dict(x0=44, foot=65, treads=3, riser=3, tread=6),
        # pumpkins on the treads, lowest first: (kind, x, flip); 0.25-0.45 m wide
        pumpkins=[('small', 44, False), ('back', 49, True), ('big', 55, False)],
        # a board fence 2.0 m high, 2.6 m away: its cap on row 31, the cat 0.45 m long (8 px) on it, against the afterglow
        fence=dict(x0=0, x1=15, top=31, foot=63),
        cat=(2, 30),
    ),
    False: dict(
        cam=(44.0, 42),
        sky=[(0, 1.8), (10, 2.6), (24, 3.6), (34, 5.2), (44, 7.2)],
        glow=(4, 40, 16, 1.4),
        stars=[(3, 3, 7.4), (7, 12, 7.0), (58, 4, 7.4), (61, 15, 7.0)],
        houses=[
            dict(x0=14, x1=39, foot=50, eave=37, ridge=29, wall=('ma_slate', 3.2), kind='long',
                 windows=[(17, 40, 3, 4, 6.4), (26, 40, 3, 4, None), (34, 43, 3, 4, 7.0)],
                 door=(22, 3, 6, 6.4), chimney=(30, 3, 26), steps=None, seed=2),
            dict(x0=44, x1=62, foot=50, eave=33, ridge=20, wall=('ma_wood', 2.8), kind='gable',
                 windows=[(47, 35, 3, 4, 6.6), (57, 35, 3, 4, None), (56, 42, 3, 4, 6.8)],
                 door=(47, 3, 6, 6.0), chimney=None, steps=None, seed=1),
        ],
        backs=[(40, 43, 34, 50), (11, 13, 34, 50)],
        trees=[(41, 30, 3.0), (12, 31, 2.6)],
        lamp=(42, 50, 38),
        lane=dict(far_foot=50, curb=52, near_from=62),
        warm=[(23, 51, 4, 1.0), (35, 51, 4, 1.2), (42, 46, 6, 1.6), (48, 51, 4, 1.0), (56, 62, 8, 1.6)],
        leaves=[(24, 63, 'ma_maple', 3.0), (34, 62, 'ma_oak', 3.0)],
        walk=(14, 57),
        stoop=dict(x0=46, foot=66, treads=3, riser=3, tread=6),
        pumpkins=[('small', 47, False), ('back_small', 53, False), ('mid', 57, False)],
        fence=dict(x0=0, x1=11, top=39, foot=63),
        cat=(1, 38),
    ),
}


def tree(T, x, y, r, seed=5):
    """A street tree behind the houses at dusk, its crown's top at row y: a ragged mass r px across each side, carried down to the ground behind the houses (no trunk shows, so no lollipop);
    russet in the last light, a few clumps a step lighter toward the afterglow."""
    rough = 1.2 * (vn(XX / 1.3, YY / 1.3, 1.0, seed) - 0.5)
    top = y + r * (1 - np.sqrt(np.clip(1 - ((XX - x) / r) ** 2, 0, 1))) * 1.4
    on = (np.abs(XX - x) < r + rough) & (YY >= top + rough)
    T.put(on, 'ma_russet', whole(1.0 + 0.8 * (vn(XX / 1.2, YY / 1.2, 1.0, seed + 1) > 0.62) - 0.4 * np.clip((YY - y) / 20.0, 0, 1), 2))
    return on


def candle_at(p, phase):
    """A candle's breath: slow, over 16 poses, 0..1."""
    return 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + phase))


def cat_pose(p):
    """The cat looks along the fence, turns its head to the lane as the first group passes, looks back; the tail tip curls a little at the turn's end."""
    if 10 <= p < 18:
        return 'turn'
    if 18 <= p < 22:
        return 'curl'
    return 'look'


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    stars(T, P['stars'])
    for x, y, r in P['trees']:
        tree(T, x, y, r)
    for x0, x1, y0, y1 in P['backs']:
        T.put(box(x0, y0, x1, y1), 'ma_wood', whole(1.0 + 0.4 * (vn(XX / 2, YY / 2, 1.0, 4) - 0.5), 2))
    for h in P['houses']:
        house(T, **h)
    gas_lamp(T, *P['lamp'])
    ground = lane(T, cam, warm=P['warm'], **P['lane'])
    lx, lf, lt = P['lamp']
    glow(T, lx, lt + 2, 5.0, 1.2, only=~box(lx - 1, lt, lx + 1, lt + 3))
    leaves(T, P['leaves'])
    walkers(T, p, *P['walk'], ground=ground)
    tops = stoop(T, **P['stoop'])
    for (row, xa, xb), (kind, x, flip) in zip(tops, P['pumpkins']):
        pumpkin(T, kind, x, row, candle_at(p, x / 23.0), flip=flip)
    fence(T, **P['fence'])
    cat(T, cat_pose(p), *P['cat'])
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
    skies = {'salem dusk': [(y, pk.shade('ma_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
