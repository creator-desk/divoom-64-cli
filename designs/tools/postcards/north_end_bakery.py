"""north-end-bakery: The Bakery at Midnight, an all-night bakery window in an old brick street of Boston's North End: trays of pastries sliding in, a baker in white, a queue in coats, no sign; Massachusetts, on a 64x64 LED panel.

The picture. Midnight, cold, in an old brick street of the North End, looking straight across the narrow street at a bakery that never closes. The shop front is cut into a dark brick
wall: a dark green frame with one row of transom panes over a single big pane (two uprights meeting the bar in T junctions, no cross anywhere), a granite sill, a cornice over door and
window, and beside it a dark green door whose glass glows. No sign, no lettering, no brand, no flag. Inside, the window shows depth: a hanging lamp, a shelf of loaves on the back wall,
the brick bread oven on the right with its arched mouth glowing and lighting the wall, a baker in plain whites and a round cap (no brim, no mark), and just behind the glass the display:
a front tier on the window's bed and a back tier above it, each a tray of small warm pastries (sfogliatelle, cannoli, sugared bomboloni, cherry tarts, chocolate) laid by hand in rows
that are never a regular grid. The window's light falls out across the brick pavement, starting a little way out from the wall (the sill's riser shades the foot of it). On the sidewalk
left of the door a queue in coats waits in profile, facing the door, lit on their fronts by it and dark at their backs: three people in the art, four on the face, skin tones from deep
brown to fair, one in a knit hat.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the baker at the back tier's open end, both hands on a fresh tray. The baker slides it along the
tier a pixel a pose, stepping with it, pushing the row (the farthest tray goes on behind the window's left pier), lets go, turns to the oven, walks back, reaches into the mouth and draws
the next tray out, turns round with it and waits at the tier's end, so the loop closes on the same tray positions. Breath shows in the cold: a faint pale puff from each person in turn,
growing and drifting toward the door as it thins, always behind the heads. The last in line shifts their weight forward for a while and settles back. The lamp, the oven and the
windows are steady.

The face. The upper wall's dark brick holds the clock and the date; the cornice is below them and everything that moves is below row 40.

Scale (a person 1.7 m; trays 0.6 m). One pinhole camera per version, the eye 1.7 m up and level, so every adult's head stands on the horizon. Art: f = 87.5, the front 7.0 m away
(12.5 px a metre: the window 2.3 m = 29 columns, glass 0.78-2.45 m on rows 21-41, door 0.8 m), horizon on row 30; the queue 6.55 m away (13.4 px a metre, 23 rows, heads 5 rows); the
baker 0.9 m inside (11 px a metre, cap on row 27); trays 7 px. Face: f = 66.5, the front 7.0 m away (9.5 px a metre), horizon on row 44; the queue 17 rows, heads 4 rows; trays 5 px.

Ramps (ma_*) from the opener (salem_halloween_street.py on massachusetts-a), copied as they are, with none added. Helpers copied from it: `Tones`, `poly`, `box`, `curve`, `uncross`, `vn`, `ease`,
`whole`, `colours`, `beat`, `glow`. Helpers of this design: `View` (the camera in metres), `bricks`, `boxes`, `facade` (the
shop front), `upper_window`, `sidewalk` (pavers and the window's thrown light), `room`, `oven_front`, `tray`, `display`, `baker` and `story` (the baker's loop), `HEADS`, `BODIES`, `LEGS`,
`person_ink`, `queue_pose`, `breath`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'north-end-bakery'
FRAMES, SPEED = 48, 200
META = {"title": "The Bakery at Midnight", "category": "creative",
        "description": "An all-night bakery on an old brick street in Boston's North End at midnight: the oven glows, a baker in white slides a fresh tray of pastries into the window and a queue in coats waits in the cold. "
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




def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)




def glow_box(x0, y0, x1, y1):
    """Distance in px from each pixel to a box (0 inside it)."""
    dx = np.maximum(np.maximum(x0 - XX, XX - x1), 0)
    dy = np.maximum(np.maximum(y0 - YY, YY - y1), 0)
    return np.hypot(dx, dy)


def R(v):
    return int(round(v))


# ---- the view: one pinhole camera per version, the eye 1.7 m up and level

class View:
    """A camera looking straight at the shop front: X along the wall in metres (0 at the pier between the door and the window, growing to the right), y up from the sidewalk, z away from
    us; the front `wall` m away, f px a metre at 1 m, the horizon (1.7 m, every adult's eye) on row `horizon`, X = 0 on column cx."""

    def __init__(self, f, horizon, cx, wall):
        self.f, self.h, self.cx, self.wall = f, horizon, cx, wall

    def row(self, y, z=None):
        return self.h - self.f * (y - 1.7) / (z or self.wall)

    def col(self, X, z=None):
        return self.cx + self.f * X / (z or self.wall)

    def per(self, z=None):
        return self.f / (z or self.wall)

    def ground(self):
        """Each pixel's distance and place along the wall where it sees the ground (below the horizon)."""
        z = self.f * 1.7 / np.maximum(YY + 0.5 - self.h, 0.05)
        return z, (XX + 0.5 - self.cx) * z / self.f


# ---- the shop front's measures, in metres (X along the wall, y up)
DOOR = (-0.92, -0.12)           # the door's opening, its frame inside it
WINDOW = (0.12, 2.42)           # the display window's opening
GLASS = (0.78, 2.45)            # the big pane, bottom rail to the transom bar
TRANSOM = 2.90                  # the row of transom panes over the bar (two uprights, T junctions only) reaches this
HEAD = 3.0                      # the frame's head; the cornice above it to 3.45 m
CORNICE = 3.45
DOOR_TOP = 2.3                  # the door leaf; its own transom pane above, to the window's head
UPPER_SILL = 4.0                # the upper storey's window sills


def bricks(T, on, step, seed=1, spread=0.5):
    """Brick in courses: one tone for each brick, 4 px long and 2 rows high, every second course shifted by half a brick, no long joints (lit and shaded by `step`, a number or array)."""
    course = np.floor(YY / 2.0)
    bx = np.floor((XX + 2 * (course % 2)) / 4.0)
    t = _hash(bx, course, seed) - 0.5
    T.put(on, 'ma_brick', whole(step + spread * t + 0.3 * (vn(XX / 3, YY / 3, 1.0, seed + 1) - 0.5), 2))


def boxes(V):
    """The shop front in pixels: door and window columns, the glass's rows, the transom, the frame's head, the cornice's top, the sill, the sidewalk's first row."""
    gl = R(V.row(GLASS[0])) - 1
    return dict(d0=R(V.col(DOOR[0])), d1=R(V.col(DOOR[1])) - 1, w0=R(V.col(WINDOW[0])), w1=R(V.col(WINDOW[1])) - 1, foot=R(V.row(0.0)),
                glass_top=R(V.row(GLASS[1])), glass_low=gl, bar=R(V.row(GLASS[1])) - 1, tr_top=R(V.row(TRANSOM)), head=R(V.row(HEAD)) - 1,
                cornice=R(V.row(CORNICE)), sill=gl + 2, door_top=R(V.row(DOOR_TOP)), door_glass=(R(V.row(DOOR_TOP)) + 2, R(V.row(1.05))))


def facade(T, V, B, P):
    """The brick wall with the shop front cut into it: everything but the glass, which shows the room painted before it. Paint dark green; the granite sill projects a column each side and
    catches the window's light on its top; the cornice runs over door and window; the brick is cold plum away from the light and warms round the openings."""
    w0, w1, d0, d1 = B['w0'], B['w1'], B['d0'], B['d1']
    glass = box(w0 + 1, B['glass_top'], w1 - 1, B['glass_low'])
    tr = box(w0 + 1, B['tr_top'], w1 - 1, B['bar'] - 1)
    dg0, dg1 = B['door_glass']
    door_glass = box(d0 + 2, dg0, d1 - 2, dg1)
    door_tr = box(d0 + 1, B['tr_top'], d1 - 1, B['door_top'] - 2)
    holes = glass | tr | door_glass | door_tr
    near = np.minimum(glow_box(w0, B['tr_top'], w1, B['sill']), glow_box(d0, B['tr_top'], d1, B['foot']))
    warm = 1.4 * np.exp(-near / 2.5) + 0.5 * np.clip((YY - B['sill'] + 2) / 8.0, 0, 1) * np.exp(-near / 8.0)
    wall = (YY < B['foot']) & ~holes
    bricks(T, wall, P['brick'] + warm - 0.4 * np.clip((B['cornice'] - YY) / 14.0, 0, 1), seed=P['seed'])
    T.put(wall & (YY == B['foot'] - 1), 'ma_granite', whole(1.4 + 1.0 * np.exp(-near / 4.0), 2))
    paint = 'ma_pine'
    # the window frame: head, stiles, the transom bar and its two uprights (T junctions under the head), the bottom rail
    T.put(box(w0, B['head'], w1, B['head']), paint, 1.2)
    T.put(box(w0, B['head'], w0, B['glass_low'] + 1), paint, 1.8)
    T.put(box(w1, B['head'], w1, B['glass_low'] + 1), paint, 1.4)
    T.put(box(w0, B['bar'], w1, B['bar']), paint, 2.2)
    for share in (1 / 3.0, 2 / 3.0):
        u = R(w0 + share * (w1 - w0))
        T.put(box(u, B['tr_top'], u, B['bar'] - 1), paint, 1.8)
    T.put(box(w0, B['glass_low'] + 1, w1, B['glass_low'] + 1), paint, 2.4)
    # the granite sill, a column wider each side, its top lit by the window, its front in shade
    T.put(box(w0 - 1, B['sill'], w1 + 1, B['sill']), 'ma_granite', 4.4)
    T.put(box(w0 - 1, B['sill'] + 1, w1 + 1, B['sill'] + 1), 'ma_granite', 1.8)
    # the door: frame, leaf, glass pane, a kick panel, a brass knob, its transom pane, a granite step
    T.put(box(d0, B['head'], d1, B['foot'] - 1) & ~door_glass & ~door_tr, paint, 1.4)
    T.put(box(d0 + 1, B['door_top'] - 1, d1 - 1, B['door_top'] - 1), paint, 2.2)
    T.put(box(d0 + 1, dg0 - 1, d1 - 1, dg0 - 1), paint, 2.0)
    T.put(box(d0 + 1, dg1 + 1, d1 - 1, B['foot'] - 2), paint, 2.0)
    T.put(box(d0 + 2, dg1 + 3, d1 - 2, B['foot'] - 3), paint, 1.2)
    T.put(box(d0, B['head'], d0, B['foot'] - 1) & ~door_tr, paint, 1.0)
    T.dot(d1 - 2, R(V.row(1.0)), 'ma_oak', 5.0)
    T.put(box(d0 - 1, B['foot'] - 1, d1 + 1, B['foot'] - 1), 'ma_granite', 3.6)
    # what shows through the door: the lit shop, a counter's top low in the pane
    T.put(door_glass, 'ma_candle', whole(5.4 - 1.4 * np.clip((YY - dg0) / max(1, dg1 - dg0), 0, 1), 2))
    T.put(door_glass & (YY >= dg1 - 1), 'ma_wood', 3.4)
    T.put(door_tr, 'ma_russet', 5.0)
    # the cornice over the whole front: a lit top edge in the night's cold light, a moulding, a shadow line
    c0, c1 = d0 - 2, w1 + 2
    T.put(box(c0, B['cornice'], c1, B['head'] - 1), paint, 1.0)
    T.put(box(c0 - 1, B['cornice'], c1 + 1, B['cornice']), paint, 2.6)
    T.put(box(c0, B['cornice'] + 1, c1, B['cornice'] + 1), paint, 1.6)
    T.put(box(c0, B['head'] - 1, c1, B['head'] - 1), paint, 0.6)
    return dict(glass=glass, tr=tr, door_glass=door_glass, door_tr=door_tr)


def upper_window(T, x0, x1, top, sill):
    """An upper storey's window, dark, one meeting rail across it, a faint cold glint on the upper pane, a granite sill."""
    T.put(box(x0, top, x1, sill - 1), 'ma_slate', 1.0)
    T.put(box(x0, top, x1, sill - 1) & (YY < top + 2) & (XX > x0), 'ma_slate', 1.8)
    mid = (top + sill) // 2
    T.put(box(x0, mid, x1, mid), 'ma_pine', 1.4)
    T.put(box(x0 - 1, sill, x1 + 1, sill), 'ma_granite', 2.2)


# ---- the sidewalk and the light the window throws on it

def sidewalk(T, V, B, P):
    """Brick pavers from the wall toward us, the window's and the door's light thrown out across them (a pool as wide as the opening, widening and fading as it comes out, starting a little
    way from the wall, which the sill's riser shades), and the granite curb and street if they show."""
    z, X = V.ground()
    on = YY >= B['foot']
    curb = R(V.row(0.0, V.wall - P['walk']))
    pav = on & (YY < curb)
    tone = 0.9 + 0.5 * (vn(XX / 2.5, YY, 1.0, 31) - 0.5) - 0.3 * ((YY + (XX // 3)) % 3 == 0)
    light = np.zeros((N, N))
    out = np.clip(V.wall - z, 0, None)                    # metres out from the wall
    for (o0, o1), k, shade in ((WINDOW, 1.0, 0.45), (DOOR, 0.55, 0.05)):
        spread = 0.3 * out
        edge = np.clip(1 - np.maximum(o0 - spread - X, X - o1 - spread) / (0.25 + 0.2 * out), 0, 1)
        light += k * edge * np.clip((out - shade) / 0.35, 0, 1) / (1 + (out / 2.2) ** 2)
    T.put(pav, 'ma_brick', whole(tone + 3.0 * np.clip(light, 0, 1.2), 2))
    T.put(on & (YY == curb), 'ma_granite', whole(2.0 + 1.2 * np.clip(light, 0, 1), 2))
    T.put(on & (YY > curb), 'ma_cobble', whole(1.4 + 0.4 * (vn(XX / 2, YY, 1.0, 33) - 0.5), 2))
    return pav, light


# ---- the room seen through the glass

def room(T, V, B, P):
    """The bakery inside, painted under the whole front: the back wall of warm plaster, darker up toward the ceiling, shelves of loaves on it, the brick oven on the right with its mouth
    glowing and its light on the wall, a lamp hanging over the display."""
    T.put(YY < N, 'ma_russet', 3.6)
    ox, oy = P['oven_glow']
    lx, ly = P['lamp']
    d = np.hypot(XX - ox, (YY - oy) * 1.2)
    dl = np.hypot(XX - lx, (YY - ly - 3) * 1.1)
    T.put(YY < N, 'ma_russet', whole(3.0 + 2.6 * np.exp(-(d / 8.0) ** 2) + 1.6 * np.exp(-(dl / 7.0) ** 2) - 0.8 * np.clip((B['glass_top'] + 5 - YY) / 6.0, 0, 1), 2))
    T.put(YY < B['bar'], 'ma_russet', 5.0)
    for r, x0, x1, loaves in P['shelves']:
        T.put(box(x0, r, x1, r), 'ma_wood', 2.6)
        T.put(box(x0, r + 1, x1, r + 1), 'ma_russet', 2.4)
        T.sprite([loaves[0], loaves[1]], x0, r - 1, LOAF)
    oven_front(T, P['oven_box'], P['mouth'])
    # the lamp: a short cord from the ceiling, a shade dark on top, its bulb under it
    T.put(box(lx, B['glass_top'], lx, ly - 1), 'ma_steel', 1.4)
    T.put(box(lx - 1, ly, lx + 1, ly), 'ma_pine', 2.0)
    T.dot(lx, ly + 1, 'ma_candle', 9.4)


LOAF = {'l': ('ma_hawk', 4.2), 'L': ('ma_hawk', 5.8), 'g': ('ma_oak', 4.6), 'G': ('ma_oak', 6.2)}


def oven_front(T, ob, mouth):
    """A bread oven's brick front, lit round its arched mouth by the fire inside: a bright heart low at the back, deep orange at the rim, a granite hearth stone under the mouth."""
    x0, y0, x1, y1 = ob
    mx0, my0, mx1, my1 = mouth
    d = glow_box(mx0, my0, mx1, my1)
    course = np.floor(YY / 2.0)
    t = _hash(np.floor((XX + 2 * (course % 2)) / 3.0), course, 41) - 0.5
    T.put(box(x0, y0, x1, y1), 'ma_brick', whole(2.6 + 0.5 * t + 2.6 * np.exp(-d / 2.2), 2))
    T.put(box(x0, y0, x1, y0), 'ma_brick', 2.0)
    T.put(box(x0, y0 + 1, x0, y1), 'ma_brick', 2.2)
    mo = box(mx0, my0, mx1, my1) & ~((YY == my0) & ((XX == mx0) | (XX == mx1)))
    cx = (mx0 + mx1) / 2.0
    heat = np.clip(1 - np.hypot((XX - cx) / (mx1 - mx0 + 1), (YY - my1) / (my1 - my0 + 1)), 0, 1)
    T.put(mo, 'ma_oven', whole(6.2 + 3.4 * heat, 2))
    T.put(box(mx0 - 1, my1 + 1, mx1 + 1, my1 + 1), 'ma_granite', 4.8)


# ---- pastries: small warm shapes laid by hand on the trays, in rows that are never a regular grid
# a sfogliatella (gold, its lit top A), c a cannolo (cream, C its darker ends), b a sugared bombolone (pale, B its lit top), r a cherry tart's fruit (R its crust), k chocolate (K its lit top),
# t a twist (T lit); s the tray's rim (S its lit end)
PASTRY = {'a': ('ma_oak', 5.2), 'A': ('ma_oak', 7.0), 'c': ('ma_chowder', 6.8), 'C': ('ma_oak', 4.2), 'b': ('ma_chowder', 7.8), 'B': ('ma_chowder', 9.0),
          'r': ('ma_cloth_red', 4.8), 'R': ('ma_oak', 5.8), 'k': ('ma_wood', 2.8), 'K': ('ma_wood', 4.8), 't': ('ma_pumpkin', 5.0), 'T': ('ma_pumpkin', 6.6),
          's': ('ma_granite', 2.6), 'S': ('ma_granite', 4.6)}


def tray(T, rows, x, rim):
    """A tray: pastries' rows over its rim on row `rim`, from column x."""
    w = max(len(r) for r in rows)
    T.sprite(rows + ['S' + 's' * (w - 1)], x, rim, PASTRY)


def display(T, D):
    """The window's display, just behind the glass: the front tier on the window's bed, the dark face of the step behind it, and the back tier above (its trays are laid by the story)."""
    x0, x1 = D['span']
    T.put(box(x0, D['step'][0], x1, D['step'][1]), 'ma_wood', 2.0)
    T.put(box(x0, D['step'][0], x1, D['step'][0]), 'ma_wood', 3.2)
    tray(T, D['front'], x0, D['front_rim'])


# ---- the baker: in whites and a plain round cap (no brim, no mark), in profile behind the display, hand-drawn poses: push (facing left, both hands on a tray's end), stand (arms
# down), walk (facing the oven: stand mirrored), reach (facing right, into the oven: push mirrored). W white lit by the shop's lamp, w white in shade, o white warmed by the oven behind,
# u a sleeve's fold, x the apron's string at the waist, h hair, s skin, n skin lit, e the eye, f hand
BAKER = {
    True: {
        'push': ['...wWWw.',
                 '..wWWWWo',
                 '..nnnnho',
                 '.nnenns.',
                 '..nnnso.',
                 '...ns...',
                 '..WWWWwo',
                 '.fWWWWwo',
                 'ffWuWWwo',
                 '...wWWwo',
                 '...xxxx.'],
        'stand': ['...wWWw.',
                  '..wWWWWo',
                  '..nnnnho',
                  '.nnenns.',
                  '..nnnso.',
                  '...ns...',
                  '..WWWWwo',
                  '..WWuWwo',
                  '..WWuWwo',
                  '..WWfWwo',
                  '...xxxx.'],
    },
    False: {
        'push': ['..wWWo',
                 '..nnnh',
                 '.nenns',
                 '..nnso',
                 '..WWWo',
                 'ffWuWo',
                 '..wWWo'],
        'stand': ['..wWWo',
                  '..nnnh',
                  '.nenns',
                  '..nnso',
                  '..WWWo',
                  '..WuWo',
                  '..fWWo']
    },
}
BAKER_INK = {'W': ('ma_chowder', 8.8), 'w': ('ma_clapboard', 5.4), 'o': ('ma_oven', 6.6), 'u': ('ma_clapboard', 4.4), 'x': ('ma_clapboard', 3.8),
             'h': ('ma_hair', 3.0), 's': ('ma_skin', 5.6), 'n': ('ma_skin', 6.6), 'e': ('ma_hair', 0.0), 'f': ('ma_skin', 7.0)}
# facing the oven, the lamp lights the baker's back and the fire the front
BAKER_INK_RIGHT = dict(BAKER_INK, W=('ma_chowder', 8.0), o=('ma_clapboard', 5.8))


def baker(T, art, pose, x, foot):
    """Draw a pose with its column 0 at x; reach is push mirrored, its hands at the right."""
    if pose == 'reach':
        T.sprite(BAKER[art]['push'], x, foot, BAKER_INK_RIGHT, flip=True)
    elif pose == 'walk':
        T.sprite(BAKER[art]['stand'], x, foot, BAKER_INK_RIGHT, flip=True)
    else:
        T.sprite(BAKER[art][pose], x, foot, BAKER_INK)


def story(u, S):
    """The baker's loop, pose u of 32, from the plan's S: (pose, sprite column, slide in px, where the carried tray is or None). Push: the tray at the back tier's open end slides L px
    along it, pushing the row (the farthest tray goes on behind the window's left pier), the baker stepping with it; let go; turn to the oven; walk back; reach in and draw the next tray
    out; turn round with it (the tray hidden in front of the body); hold at the tier's end (frame 0 is the push about to begin)."""
    L, B, A, reach = S['L'], S['B'], S['A'], S['reach']
    t = u
    if t <= L:
        return 'push', B - t, t, (A - t, 'hands')
    t -= L + 1
    if t < 2:
        return 'stand', B - L, L, None
    t -= 2
    if t < 2:
        return 'walk', B - L, L, None
    t -= 2
    walk = reach - (B - L)
    if t < walk:
        return 'walk', B - L + t + 1, L, None
    t -= walk
    if t < 4:
        return 'reach', reach, L, ((reach + S['oven_tray'], 'oven') if t >= 2 else None)
    t -= 4
    if t < 2:
        return 'walk', reach, L, None
    return 'push', B, 0, (A, 'hands')


# ---- the queue: people in coats on the sidewalk, in profile facing the door (to the right), lit on their fronts by the door and the window; each is a head, a neck, a body and legs.
# h hair, H its lit edge, s skin, n skin lit, N the nose (as lit as the cheek, never paler, never jutting), e the eye (one pixel inside lit skin), c coat, C its lit front edge, d a fold
# or quilting, q scarf, Q its lit edge, b a knit hat, B its lit edge, f hand, p trousers, k shoes
HEADS = {
    True: {'short': ['.hhH..', 'hhhnn.', 'hsnen.', 'hhnnN.', '.hnnn.', '..sn..'],
           'long': ['.hhH..', 'hhhnn.', 'hhnen.', 'hhnnN.', 'hhnnn.', 'hhsn..'],
           'beanie': ['.bbB..', 'bbbBB.', 'bbbBB.', 'hsnen.', 'hhnnN.', '.hnnn.', '..sn..']},
    False: {'short': ['.hhH.', 'hhnnn', 'hnenN', '.nnn.', '..sn.'],
            'long': ['.hhH.', 'hhnnn', 'hhenN', 'hhnn.', 'h.sn.'],
            'beanie': ['.bbB.', 'bbbBB', 'hnnnn', 'hnenN', '.nnn.', '..sn.']},
}
BODIES = {
    True: {'long': ['.qqQQ.', 'ccqQC.', 'cccdC.', 'cccdC.', 'ccdcC.', 'ccdcC.', 'ccdfC.', 'ccccC.', 'ccccC.', 'ccccC.', 'cccccC'],
           'puffer': ['.qqQQ.', 'cccccC', 'ccccCC', 'dddddC', 'ccdcCC', 'ccdcCC', 'dddfdC', 'ccccCC', '.cccC.', '.pppp.', '.pppp.'],
           'pea': ['.qqQQ.', 'cccCC.', 'ccdcC.', 'ccdcC.', 'ccdcC.', 'ccdfC.', 'ccccC.', 'ccccC.', 'cccCC.', '.pppp.', '.pp.p.']},
    False: {'long': ['.qqQ.', 'cqQC.', 'ccdC.', 'cdcC.', 'cdfC.', 'cccC.', 'cccC.', 'ccccC'],
            'puffer': ['.qqQ.', 'ccccC', 'dddCC', 'cdcCC', 'ddfdC', '.ccC.', '.ppp.', '.ppp.'],
            'pea': ['.qqQ.', 'ccCC.', 'cdcC.', 'cdcC.', 'cdfC.', 'cccC.', '.pp.p', '.pp.p']},
}
LEGS = {
    True: {'stand': ['.p.pp.', '.p.pp.', '.p..p.', '.p..p.', '.p..p.', 'kk.kk.'],
           'shift': ['.p.pp.', '.p..p.', '.p...p', '.p...p', '.p...p', 'kk...kk']},
    False: {'stand': ['.p.p.', '.p.p.', '.p.p.', 'kk.kk'],
            'shift': ['.p.p.', '.p..p', '.p..p', 'kk..kk']},
}


def person_rows(art, head, body, legs):
    return HEADS[art][head] + BODIES[art][body] + LEGS[art][legs]


def person_ink(skin, hair, coat, scarf, hat=None, trousers=('ma_steel', 1.4), lit=1.0):
    hat = hat or scarf
    up = (1.2 if skin < 5 else 0.6) * lit
    return dict(h=('ma_hair', hair), H=('ma_hair', hair + 1.6 + 0.8 * lit), s=('ma_skin', skin), n=('ma_skin', skin + up), N=('ma_skin', skin + up), e=('ma_hair', 0.0),
                c=(coat[0], coat[1]), C=(coat[0], coat[1] + 0.8 + 1.2 * lit), d=(coat[0], coat[1] - 0.8), q=(scarf[0], scarf[1]), Q=(scarf[0], scarf[1] + 0.6 + 1.0 * lit),
                b=(hat[0], hat[1]), B=(hat[0], hat[1] + 0.6 + 1.0 * lit), f=('ma_skin', skin + 0.8 * lit), p=trousers, k=('ma_steel', 0.6))


def queue_pose(i, u):
    """Who moves: the last in line shifts their weight forward for a while (a step, the body a column on), then settles back."""
    if i == 2 and 12 <= u < 22:
        return 'shift', 1
    return 'stand', 0


# ---- breath in the cold: each person's breath shows as a faint pale puff in front of the mouth, growing and drifting up toward the door as it thins
BREATH = 8          # poses a puff lives


def breath(im, puffs, colour=(196, 206, 222)):
    """Lay faint puffs over the finished colours: (x, y, age) for each, its strength rising for three poses and thinning for five; soft-edged, never above a third."""
    c = np.array(colour, float)
    for x, y, age in puffs:
        a = 0.32 * min(1.0, (age + 1) / 3.0) * min(1.0, (BREATH - age) / 5.0)
        cx, cy = x + 0.5 + 0.55 * age, y - 0.35 * age
        rx, ry = 0.5 + 0.35 * age, 0.5 + 0.2 * age
        al = a * np.exp(-((XX - cx) / rx) ** 2 - ((YY - cy) / ry) ** 2)
        al = np.round(al * 12) / 12
        im[:] = im * (1 - al[..., None]) + c * al[..., None]


# ---- the plan of each version

PLAN = {
    True: dict(
        # f 87.5, the front 7.0 m away (12.5 px a metre), horizon on row 30, X = 0 on column 32.5: door columns 21-30, window 34-62, glass rows 21-41, cornice from row 8, the
        # sidewalk 2.2 m to the curb on row 61
        view=(87.5, 30, 32.5, 7.0),
        brick=1.0, seed=3, walk=2.2,
        lamp=(40, 24),
        oven_glow=(58, 33),
        oven_box=(53, 25, 62, 38),
        mouth=(55, 30, 59, 35),
        shelves=[(27, 35, 43, ['.LL.GGg.LL', 'llll.ggglll'])],
        display=dict(span=(35, 61), step=(37, 38), front_rim=41,
                     front=['.AA...BB...r..KK....BB..AA..', 'aaa.cCc.bb.RRR.kk.cCc.bb.aaa']),
        # the back tier: trays 7 px long (0.6 m) with 2 px between, so a push of 9; the baker 0.9 m in (11 px a metre), cap on row 27, hands on the tray's end
        back=dict(rim=36, tray=['.AA.BB.', 'aaa.bb.']),
        slide=dict(L=9, A=40, B=47, reach=47, oven_tray=8, foot=37),
        # people 6.55 m away (13.4 px a metre): 23 rows, heads on rows 30-34, feet on row 52
        queue=[(('short', 'long', 'stand'), 14, 52, dict(skin=1.6, hair=0.4, coat=('ma_cloth_plum', 2.0), scarf=('ma_cloth_teal', 3.0), lit=1.0)),
               (('beanie', 'puffer', 'stand'), 7, 52, dict(skin=8.2, hair=4.4, coat=('ma_denim', 1.6), scarf=('ma_cloth_red', 3.4), hat=('ma_cloth_red', 2.6), lit=0.75)),
               (('long', 'pea', 'stand'), 0, 52, dict(skin=4.4, hair=1.2, coat=('ma_cloth_green', 1.8), scarf=('ma_oak', 3.6), lit=0.5))],
        mouths=[(5, 3), (5, 4), (5, 3)],
        breaths=[0, 11, 5],
        upper=[],
    ),
    False: dict(
        # f 66.5, the front 7.0 m away (9.5 px a metre), horizon on row 44, X = 0 on column 38.5: door columns 30-36, window 40-60, glass rows 37-52, cornice from row 27
        view=(66.5, 44, 38.5, 7.0),
        brick=1.0, seed=3, walk=2.5,
        lamp=(46, 40),
        oven_glow=(57, 47),
        oven_box=(54, 41, 60, 53),
        mouth=(56, 45, 59, 49),
        shelves=[(42, 41, 47, ['.LL.GG', 'lllggg'])],
        display=dict(span=(41, 59), step=(48, 49), front_rim=52,
                     front=['.AA..BB..r.KK..BB.', 'aaa.cCc.bRRR.kk.bba']),
        back=dict(rim=47, tray=['.AA.B', 'aaabb']),
        slide=dict(L=7, A=46, B=51, reach=51, oven_tray=6, foot=48),
        # people 6.55 m away (10.2 px a metre): 17 rows, heads on rows 44-47, feet on row 60
        queue=[(('short', 'long', 'stand'), 24, 60, dict(skin=1.6, hair=0.4, coat=('ma_cloth_plum', 2.0), scarf=('ma_cloth_teal', 3.0), lit=1.0)),
               (('beanie', 'puffer', 'stand'), 18, 60, dict(skin=8.2, hair=4.4, coat=('ma_denim', 1.6), scarf=('ma_cloth_red', 3.4), hat=('ma_cloth_red', 2.6), lit=0.8)),
               (('long', 'pea', 'stand'), 12, 60, dict(skin=4.4, hair=1.2, coat=('ma_cloth_green', 1.8), scarf=('ma_oak', 3.6), lit=0.6)),
               (('short', 'long', 'stand'), 6, 60, dict(skin=6.4, hair=5.6, coat=('ma_cloth_red', 2.0), scarf=('ma_denim', 3.0), lit=0.45))],
        mouths=[(4, 2), (4, 3), (4, 2), (4, 2)],
        breaths=[0, 11, 5, 14],
        upper=[(2.05, 3.2)],
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    V = View(*P['view'])
    B = boxes(V)
    T = Tones()
    room(T, V, B, P)
    S, D, K = P['slide'], P['display'], P['back']
    pose, bx, s, held = story(p, S)
    baker(T, art, pose, bx, S['foot'])
    # the back tier: every tray already on it, slid s px along (the farthest go on behind the left pier); the one in the baker's hands at the open end, or one drawn out of the oven
    for k in range(-1, -5, -1):
        tray(T, K['tray'], S['A'] - s + k * S['L'], K['rim'])
    if s > 0 or (held and held[1] == 'hands'):
        tray(T, K['tray'], S['A'] - s, K['rim'])
    if held and held[1] == 'oven':
        tray(T, K['tray'], held[0], P['mouth'][3])
    display(T, D)
    facade(T, V, B, P)
    for a, b in P['upper']:
        upper_window(T, R(V.col(a)), R(V.col(b)) - 1, 0, R(V.row(UPPER_SILL)))
    sidewalk(T, V, B, P)
    tops = []
    before = (T.step.copy(), T.name.copy())
    for i, ((head, body, legs), x, foot, ink) in enumerate(P['queue']):
        legs, dx = (queue_pose(i, p) if legs == 'stand' else (legs, 0))
        rows = person_rows(art, head, body, legs)
        T.sprite(rows, x + dx, foot, person_ink(**ink))
        tops.append((x + dx, foot - len(rows) + 1 + (1 if head == 'beanie' else 0)))
    people = (T.step != before[0]) | (T.name != before[1])
    return T, tops, people


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T, tops, people = scene(art, p)
    T.lay(im)
    keep = im.copy()
    P = PLAN[art]
    puffs = []
    for (x, top), (mx, my), ph in zip(tops, P['mouths'], P['breaths']):
        for start in (ph, ph + 16):
            age = (p - start) % 32
            if age < BREATH:
                puffs.append((x + mx + 1, top + my, age))
    breath(im, puffs)
    im[people] = keep[people]          # breath goes behind every head, never over a face
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bakery')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    skies = {'bakery wall': [(0, pk.shade('ma_brick', 0.4)), (12, pk.shade('ma_brick', 1.8)), (25, pk.shade('ma_brick', 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
