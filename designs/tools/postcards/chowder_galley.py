"""chowder-galley: a pot of clam chowder steaming on a harbour kitchen stove on a rainy night, rain on the window, crackers, a yellow oilskin dripping on its hook; Massachusetts, on a 64x64 LED panel.

The picture. A small kitchen by the harbour on a wet October night, lamplit. On a black cast-iron range stands a straight-sided steel stockpot, its foot on the burner's grate, a ladle leaning out over
its rim; inside lies the chowder's cream with clams, potato dice and a fleck of parsley showing. Steam rises from it in a few soft wisps. Behind it a white-painted window with one meeting rail across
shows rain on the dark glass and the harbour beyond: the far shore's line, its lights single and unevenly placed, their reflections broken in the black water. On the counter beside the range stand a
glass oil lamp, a plain cracker box with no lettering, an enamel bowl of chowder and a few oyster crackers. On the left a yellow oilskin jacket hangs by its collar loop from an iron hook on a board
(no head, no hood), its sleeves down its sides, water gathering on its hem and dripping onto the floor.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Steam climbs from the pot half a row a pose in pieces that thin out as they rise, the wisps swaying a little more the
higher they go; raindrops run slowly down the glass one at a time, each leaving a wet trail that fades; drips swell under the oilskin's hem and fall one at a time to the puddle; the lamp's flame
breathes slowly. Frame 0: the steam full, a drop part way down the upper pane.

The face. The dark glass and the wall hold the clock and the date; the window's lower panes, the pot and its steam, the counter and the oilskin sit below row 28 and at the sides.

Scale (a stockpot 0.30 m across and 0.25 m tall; the jacket 0.9 m long; the window 0.6 m wide). Art: the pot 0.9 m from us (23 px across, 77 px a metre); the wall 1.5 m away (about 45 px a metre:
the window 27 px, the jacket 38 rows). Face: the pot 1.1 m away (19 px across), the wall 2 m away (the jacket 24 rows).

Ramps (ma_*) from the opener (salem_halloween_street.py on massachusetts-a), copied as they are. Helpers copied from it: `Tones`, `poly`, `box`, `curve`, `vn`, `ease`, `whole`, `colours`, `beat`,
`Camera`, `glow`. Helpers of this design: `boards` (a wall of painted boards), `window_frame` (one meeting rail, a sill), `harbour` (night, rain, the shore's lights and their reflections),
`beads` and `drops` (rain on glass), `oil_lamp`, `coat` and `hook` (an oilskin hanging by its collar loop), `drips`, `stove`, `burner`, `pot`, `chowder_bits`, `ladle`, `counter`, `bowl`,
`crackers`, `cracker_box`, `floor`, `steam` (translucent wisps laid over the colours)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chowder-galley'
FRAMES, SPEED = 48, 200
META = {"title": "Chowder Night", "category": "creative",
        "description": "A pot of clam chowder steams on a harbour kitchen stove on a rainy October night in Massachusetts: rain runs down the window over the harbour's lights, crackers wait on the counter "
                       "and a yellow oilskin drips on its hook. #massachusetts #chowder #pixelart"}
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


def ellipse(cx, cy, a, b):
    """The pixels whose middles lie inside an ellipse centred on (cx, cy) with half-axes a and b."""
    return ((XX + 0.5 - cx) / a) ** 2 + ((YY + 0.5 - cy) / b) ** 2 < 1.0


def loop(p, period=BEATS):
    """A pose's place in a cycle of `period` poses, 0..1."""
    return (p % period) / float(period)


# ---- the kitchen wall

def boards(T, x0, x1, y0, y1, rows, ramp='ma_brick', step=2.0, seed=21):
    """A wall of level painted boards from row y0 to y1: `rows` the board heights from the top, each board a little unlike its neighbours, a dark seam row under each and a faint grain."""
    edges, y = [], y0
    k = 0
    while y <= y1:
        edges.append((y, y + rows[k % len(rows)] - 1, k))
        y += rows[k % len(rows)]
        k += 1
    for a, b, k in edges:
        on = box(x0, a, x1, min(b, y1))
        T.put(on, ramp, whole(step + 0.3 * ((k * 5) % 3 - 1) + 0.35 * (vn(XX / 7.0, YY, 1.0, seed + k) - 0.5), 2))
        T.put(on & (YY == b), ramp, step - 1.2)
        T.put(on & (YY == a), ramp, step + 0.4)


# ---- the window: rain on dark glass, the harbour's lights beyond, one sash bar

def window_frame(T, x0, y0, x1, y1, sash, sill, ramp='ma_wood', step=4.0):
    """A window's wooden frame from (x0, y0) to (x1, y1), 2 px wide, one meeting rail (the sash bar) across on rows sash..sash+1 and no upright inside it, so it makes only T junctions; a sill
    from row `sill` sticking out a column at each end, its top lit."""
    T.put(box(x0, y0, x1, y1) & ~box(x0 + 2, y0 + 2, x1 - 2, y1 - 2), ramp, step)
    T.put(box(x0 + 1, y0 + 1, x1 - 1, y0 + 1), ramp, step - 1.0)                 # the frame's inner edge in shade under the head
    T.put(box(x0 + 2, sash, x1 - 2, sash + 1), ramp, step + 0.4)
    T.put(box(x0 + 2, sash + 1, x1 - 2, sash + 1), ramp, step - 0.6)
    T.put(box(x0 - 1, sill, x1 + 1, sill + 1), ramp, step + 0.6)
    T.put(box(x0 - 1, sill, x1 + 1, sill), ramp, step + 2.0)
    T.put(box(x0 - 1, sill + 2, x1 + 1, sill + 2), ramp, step - 1.6)


def harbour(T, x0, y0, x1, y1, horizon, shore, lights, seed=31):
    """What shows through the glass at night in the rain: a low sky lit faintly from the town, the far shore's dark line on row `horizon` and the water under it, the harbour's lights single and
    unevenly placed with their broken reflections, a few still beads and runs of rain on the glass."""
    on = box(x0, y0, x1, y1)
    t = np.clip((YY - y0) / max(1.0, horizon - y0), 0, 1)
    T.put(on & (YY < horizon), 'ma_rain', whole(0.4 + 1.9 * t ** 2.2 + 0.4 * (vn(XX / 3.0, YY / 2.0, 1.0, seed) - 0.5), 4))
    land = on & (YY >= curve(shore, XX)) & (YY <= horizon)
    T.put(land, 'ma_night', whole(0.8 + 0.3 * (vn(XX / 2.0, YY, 1.0, seed + 1) - 0.5), 4))
    sea = on & (YY > horizon)
    T.put(sea, 'ma_sea', whole(0.9 + 0.5 * (vn(XX / 5.0, YY, 1.0, seed + 2) - 0.5) + 0.4 * np.clip((YY - horizon) / 6.0, 0, 1), 2))
    for x, y, ramp, st, refl in lights:
        T.dot(x, y, ramp, st)
        for k, (dy, dx) in enumerate(refl):
            if 0 <= y + dy <= y1:
                T.dot(x + dx, y + dy, ramp, st - 2.6 - 0.5 * k)
    # rain on the glass: a few short wet runs, never in rows or columns
    for x, y, n in ((x0 + 3, y0 + 2, 3), (x0 + 9, y0 + 6, 2), (x1 - 4, y0 + 3, 3), (x0 + 14, horizon - 5, 2), (x1 - 2, horizon + 2, 2), (x0 + 1, horizon + 3, 2)):
        T.lift(box(x, y, x, y + n - 1) & on, 0.6)
    return on


def beads(T, spots):
    """Still drops on the glass: a short wet streak a little lighter than the glass, its lowest pixel the drop itself (grey-blue, never white, so no bead reads as a star)."""
    for x, y, st in spots:
        T.dot(x, y - 2, 'ma_rain', st - 2.2)
        T.dot(x, y - 1, 'ma_rain', st - 1.4)
        T.dot(x, y, 'ma_rain', st)


# drops running down the glass: (column, top row, bottom row, first pose, rows a pose, drift a row)
def drops(T, runs, p, glass):
    """Raindrops running slowly down the glass, a few at a time and never in step: each head is spread between two rows by its sub-pixel place and leaves a wet trail that fades over six poses;
    a drop drifts a little sideways as it goes."""
    for x, top, bottom, start, speed, drift in runs:
        span = (bottom - top) / speed
        for age in ((p - start) % BEATS,):
            y = top + speed * min(age, span)
            fade = 1.0 if age <= span else max(0.0, 1.0 - (age - span) / 3.0)
            if fade <= 0:
                continue
            for r in range(top, int(np.floor(y)) + 1):
                ago = (y - r) / speed
                xx = int(round(x + drift * (r - top)))
                if 0 <= xx < N and glass[r, xx]:
                    T.lift(box(xx, r, xx, r), fade * 1.1 * max(0.0, 1.0 - ago / 6.0))
            yi = int(np.floor(y))
            f = y - yi
            xx = int(round(x + drift * (y - top)))
            for r, w in ((yi, 1 - f), (yi + 1, f)):
                if 0 <= r < N and 0 <= xx < N and glass[r, xx] and w > 0.05:
                    T.lift(box(xx, r, xx, r), fade * w * 4.2)


# ---- the lamp

def oil_lamp(T, x, foot, size, flame):
    """A glass oil lamp standing on row `foot`, its middle on column x: a round glass font, a brass collar, a tall glass chimney with the flame inside; size 1 (art) or 0 (face). flame 0..1 breathes the
    flame slowly. No arm, no hook: it stands."""
    if size:
        T.put(box(x - 3, foot - 1, x + 3, foot), 'ma_oak', 3.0)                      # the foot
        T.put(box(x - 2, foot - 5, x + 2, foot - 2) | box(x - 3, foot - 4, x + 3, foot - 3), 'ma_candle', 4.0)   # the font, oil in glass
        T.put(box(x + 1, foot - 5, x + 2, foot - 3), 'ma_candle', 5.6)
        T.put(box(x - 2, foot - 6, x + 2, foot - 6), 'ma_oak', 4.6)                  # the collar
        T.put(box(x - 1, foot - 13, x + 1, foot - 7), 'ma_candle', 6.4 + 0.4 * flame)  # the chimney's glass, lit
        T.put(box(x - 2, foot - 10, x + 2, foot - 8), 'ma_candle', 6.0 + 0.4 * flame)  # its bulge
        T.put(box(x, foot - 10, x, foot - 8), 'ma_candle', 9.2 + 0.6 * flame)        # the flame
        T.dot(x, foot - 11, 'ma_candle', 8.2 + 0.6 * flame)
        T.put(box(x - 1, foot - 14, x + 1, foot - 14), 'ma_candle', 4.6)             # the chimney's rim
        return (x, foot - 9)
    T.put(box(x - 2, foot, x + 2, foot), 'ma_oak', 3.0)
    T.put(box(x - 2, foot - 3, x + 2, foot - 1), 'ma_candle', 4.2)
    T.put(box(x - 1, foot - 4, x + 1, foot - 4), 'ma_oak', 4.6)
    T.put(box(x - 1, foot - 9, x + 1, foot - 5), 'ma_candle', 6.4 + 0.4 * flame)
    T.put(box(x, foot - 7, x, foot - 5), 'ma_candle', 9.2 + 0.6 * flame)
    T.put(box(x - 1, foot - 10, x + 1, foot - 10), 'ma_candle', 4.6)
    return (x, foot - 6)


# ---- the oilskin on its hook

def coat(T, hx, hy, s, light=1.0):
    """A yellow oilskin jacket hanging by its collar loop from an iron hook at (hx, hy) on a board: no head and no hood. A stiff collar as a level band under the hook, barely above the shoulders,
    the front falling open in a narrow shaded V below it, square shoulders, both sleeves hanging down its sides with a dark gap between sleeve and body and a darker cuff, the front closed below
    the V, folds of unlike length, glossy wet light on the side toward the lamp (the right). s: its size (1 at 38 rows). Returns the hem's row and the drip points."""
    def P(pts):
        return poly([(hx + 0.5 + s * dx, hy + s * dy) for dx, dy in pts])
    half = [(0, 0.6), (3.0, 0.6), (3.6, 1.6), (7.8, 3.2), (9.0, 5.0), (9.2, 27.8), (6.0, 27.8), (6.3, 30.5), (7.0, 37.6)]
    out = P(half + [(-dx, dy) for dx, dy in reversed(half)])
    dx = (XX + 0.5 - (hx + 0.5)) / s
    dy = (YY + 0.5 - hy) / s
    lit = np.clip(dx / 8.0, -1, 1) * light
    T.put(out, 'ma_oilskin', whole(4.4 + 1.1 * lit + 0.25 * (vn(XX / 2.0, YY / 5.0, 1.0, 41) - 0.5), 2))
    # the shoulders' top edge catches the lamp
    T.put(out & (dy < 5.4) & (np.abs(dx) > 3.0) & ~np.roll(out, 1, 0), 'ma_oilskin', whole(5.4 + 1.4 * lit, 2))
    # sleeves: rounded across, darker toward their outer edge; the gap to the body; the cuff
    for sgn in (-1, 1):
        sl = out & (dx * sgn >= 6.0) & (dy >= 5.0)
        u = np.clip((dx * sgn - 6.0) / 3.2, 0, 1)
        T.put(sl, 'ma_oilskin', whole(4.0 + 1.4 * (sgn > 0) * light + 0.9 * np.sin(np.pi * np.clip(u * 1.2, 0, 1)) - 0.6 * (u > 0.8), 2))
        T.put(out & (np.abs(dx * sgn - 5.7) < 0.55 / s) & (dy >= 8.0) & (dy <= 27.8), 'ma_oilskin', 2.4)
        T.put(sl & (dy >= 25.6), 'ma_oilskin', 3.0)
        T.put(sl & (dy >= 26.8), 'ma_oilskin', 2.2)
    # the collar: a level band under the hook, lit along its top
    col = out & (dy < 2.8) & (np.abs(dx) < 3.4)
    T.put(col, 'ma_oilskin', whole(5.0 + 1.0 * lit, 2))
    T.put(col & (dy < 1.4), 'ma_oilskin', whole(6.0 + 1.0 * lit, 2))
    # the front falling open in a narrow V under the collar (a shaded fold, never a dark hole), then the closed front's seam with its lit flap
    T.put(out & (dy >= 2.6) & (dy < 10.0) & (np.abs(dx) < 0.5 + 0.16 * (10.0 - dy)), 'ma_oilskin', 2.6)
    T.put(out & (np.abs(dx - 0.2) < 0.55 / s) & (dy >= 10.0), 'ma_oilskin', 2.6)
    T.put(out & (np.abs(dx - 1.3) < 0.55 / s) & (dy >= 10.0) & (dy < 36.4), 'ma_oilskin', whole(5.2 + 0.8 * light, 2))
    # folds of unlike length on the body below the sleeves
    for fx, f0, f1 in ((-3.4, 24.0, 37.0), (4.0, 29.0, 37.0)):
        T.put(out & (np.abs(dx - fx) < 0.55 / s) & (dy > f0) & (dy < f1), 'ma_oilskin', 3.2)
    # glossy wet light down the right sleeve
    T.put(out & (np.abs(dx - 7.2) < 0.55 / s) & (dy > 7.0) & (dy < 24.0) & (vn(XX, YY / 3, 1.0, 43) > 0.3), 'ma_oilskin', whole(6.4 + 1.2 * light, 2))
    # the hem, a little darker and wet
    hem = int(np.max(np.where(out.any(1))[0]))
    T.put(out & (YY == hem), 'ma_oilskin', 3.2)
    return hem, [int(round(hx + s * d)) for d in (-5.0, 1.0, 4.6)]


def hook(T, x0, x1, row, hx):
    """The board the hook is screwed to (a short level plank, its top lit) and the iron hook curling up from it at column hx."""
    T.put(box(x0, row, x1, row + 2), 'ma_wood', 3.4)
    T.put(box(x0, row, x1, row), 'ma_wood', 5.2)
    T.put(box(x0, row + 2, x1, row + 2), 'ma_wood', 1.6)
    T.put(box(hx, row + 1, hx, row + 3), 'ma_steel', 1.0)
    T.dot(hx + 1, row + 3, 'ma_steel', 1.4)


def drips(T, hem, points, floor, p, starts, wet=None):
    """Water dripping from the oilskin's hem, slowly and one at a time: a bead swells under the hem over four poses, lets go and falls to the floor over the next poses, where it lands in a small
    puddle. starts: each drip point's first pose."""
    for x, start in zip(points, starts):
        age = (p - start) % BEATS
        if age < 4:
            T.dot(x, hem + 1, 'ma_rain', 3.0 + 0.9 * age)
        elif age < 4 + 14:
            t = age - 4
            y = hem + 1 + min(floor - hem - 1, 0.35 * t * t + 0.6 * t)
            if y < floor:
                yi = int(np.floor(y))
                f = y - yi
                T.dot(x, yi, 'ma_rain', 3.0 + 3.6 * (1 - f))
                T.dot(x, yi + 1, 'ma_rain', 3.0 + 3.6 * f)
                if f < 0.5:
                    T.dot(x, yi - 1, 'ma_rain', 3.0 + 1.2 * (1 - f))
            elif wet is not None:
                land = next(k for k in range(40) if hem + 1 + 0.35 * k * k + 0.6 * k >= floor)
                if t - land < 2:
                    T.lift(wet & (np.abs(XX - x) <= 1 + (t - land)), 1.2 - 0.5 * (t - land))     # the landing: a small ring spreading in the puddle


# ---- the stove, the pot, the ladle

def stove(T, x0, x1, top, lip, foot, handle):
    """A black cast-iron range from column x0 to x1: its top seen from a little above (rows top..lip-1), a lit steel rail along its front edge on row `lip`, the oven door's face below with a level steel
    handle on row `handle` and no knobs (two would read as eyes)."""
    T.put(box(x0, top, x1, lip - 1), 'ma_steel', whole(1.6 + 0.6 * (YY - top) / max(1, lip - top) + 0.3 * (vn(XX / 3.0, YY, 1.0, 51) - 0.5), 2))
    T.put(box(x0, top, x1, top), 'ma_steel', 1.0)
    T.put(box(x0, lip, x1, lip), 'ma_silver', 5.6)
    T.put(box(x0, lip + 1, x1, foot), 'ma_steel', whole(0.8 + 0.3 * (vn(XX / 4.0, YY / 3, 1.0, 52) - 0.5), 2))
    T.put(box(x0 + 3, lip + 2, x1 - 3, lip + 2), 'ma_steel', 0.2)
    T.put(box(x0 + 4, handle, x1 - 4, handle), 'ma_silver', 4.6)
    T.put(box(x0, top, x0, foot), 'ma_steel', 1.8)


def burner(T, cx, row, a, b):
    """A burner's iron grate ring on the range top round the pot's foot: an elliptic ring a shade lighter than the iron."""
    ring = ellipse(cx, row, a, b) & ~ellipse(cx, row, a - 1.2, b - 0.8)
    T.put(ring, 'ma_steel', 3.4)
    T.put(ring & (YY + 0.5 > row), 'ma_steel', 4.0)


def pot(T, cx, rim, a, b, base):
    """A straight-sided steel stockpot seen from a little above, standing on the range: its rim an ellipse centred on row `rim` (half-axes a, b), its sides down to the curved foot round row `base`.
    The side toward the lamp (the right) is lit, with one bright upright highlight; the rim is a bright line in front and darker behind; inside lies the chowder's cream. Two short flat handles at the
    sides (not loops, which read as ears)."""
    foot = base + b * np.sqrt(np.clip(1 - ((XX + 0.5 - cx) / a) ** 2, 0, 1))
    side = (np.abs(XX + 0.5 - cx) <= a) & (YY >= rim) & (YY + 0.5 <= foot)
    n = (XX + 0.5 - cx) / a
    tone = 2.6 + 1.8 * np.clip(n * 0.9 + 0.25, -1, 1) - 1.0 * (np.abs(n) > 0.9)
    tone = tone + 2.6 * np.exp(-((n - 0.55) / 0.09) ** 2) + 0.6 * np.exp(-((n + 0.55) / 0.12) ** 2)
    tone = tone - 0.8 * np.clip((YY - (base - 2)) / 3.0, 0, 1)
    T.put(side, 'ma_silver', whole(tone, 2))
    T.put(side & (YY == rim + 1), 'ma_silver', 1.6)          # the shadow under the rolled rim
    top = ellipse(cx, rim + 0.5, a + 0.4, b)
    T.put(top, 'ma_silver', 1.4)                             # the inner wall behind the surface
    soup = ellipse(cx, rim + 1.1, a - 1.0, b - 1.0)
    T.put(soup, 'ma_chowder', whole(6.4 + 0.9 * np.clip((XX - cx) / a, -1, 1) + 0.6 * (vn(XX / 2.0, YY, 1.0, 61) - 0.5), 2))
    rimring = top & ~ellipse(cx, rim + 0.5, a - 0.6, b - 0.7)
    T.put(rimring & (YY + 0.5 >= rim + 0.5), 'ma_silver', whole(6.0 + 2.0 * np.clip(n, -1, 1), 2))
    T.put(rimring & (YY + 0.5 < rim + 0.5), 'ma_silver', whole(4.0 + 1.4 * np.clip(n, -1, 1), 2))
    for sgn in (-1, 1):
        hx = int(round(cx + sgn * (a + 0.5) - (0.5 if sgn > 0 else 0.5)))
        T.put(box(min(hx, hx + sgn), rim + 2, max(hx, hx + sgn), rim + 2), 'ma_steel', 1.4 if sgn < 0 else 3.4)
    return soup


def chowder_bits(T, bits, soup):
    """What shows in the chowder's cream: clam meats and their half shells (grey-violet with a dark lip), potato dice (pale gold), a fleck of parsley and of pepper; never two dark bits side by side."""
    legend = {'c': ('ma_granite', 4.6), 'C': ('ma_granite', 6.4), 'k': ('ma_granite', 2.2), 'm': ('ma_chowder', 4.0), 'p': ('ma_cloth_yellow', 6.6), 'P': ('ma_cloth_yellow', 5.6),
              'g': ('ma_cloth_green', 3.4), 'x': ('ma_wood', 2.6), 'w': ('ma_chowder', 8.6)}
    for x, y, rows in bits:
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch in legend and soup[y + j, x + i]:
                    T.dot(x + i, y + j, *legend[ch])


def ladle(T, pts, bowl=None):
    """A steel ladle standing in the pot, its long handle leaning out over the rim at a slant (never level or upright, so it crosses nothing square), its tip turned over in a small hook."""
    (x0, y0), (x1, y1) = pts
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n):
        t = i / max(1, n - 1)
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        T.dot(x, y, 'ma_silver', 6.4)
        T.dot(x - 1, y, 'ma_silver', 3.2)
    T.dot(x1 + 1, y1, 'ma_silver', 5.0)
    T.dot(x1 + 1, y1 + 1, 'ma_silver', 3.6)


# ---- the counter: the bowl, the crackers, the box

def counter(T, x0, x1, top, lip, foot):
    """A wooden counter beside the range, its worn top seen from a little above (honey, the grain running along it), a lit front edge on row `lip` and a dark cupboard below with one door gap."""
    T.put(box(x0, top, x1, lip - 1), 'ma_wood', whole(4.2 + 0.8 * (YY - top) / max(1, lip - top) - 0.5 * (vn(XX / 9.0, YY, 1.0, 71) > 0.7), 2))
    T.put(box(x0, top, x1, top), 'ma_wood', 3.6)
    T.put(box(x0, lip, x1, lip), 'ma_wood', 6.6)
    T.put(box(x0, lip + 1, x1, foot), 'ma_wood', whole(2.0 + 0.3 * (vn(XX / 3.0, YY / 6, 1.0, 72) - 0.5), 2))
    T.put(box(x0, lip + 1, x1, lip + 1), 'ma_wood', 1.0)


def bowl(T, cx, row, a, b, deep):
    """An enamel bowl of chowder on the counter seen from a little above: white enamel shaded round its side, a blue rim, the cream inside with a broken cracker afloat; its foot `deep` rows under
    the rim."""
    n = (XX + 0.5 - cx) / a
    foot = row + deep - 0.8 * (deep - 1) * np.clip(n ** 2, 0, 1) ** 2
    body = (np.abs(n) <= 1) & (YY >= row) & (YY + 0.5 <= foot + 0.5) & (np.abs(n) <= 1 - 0.35 * np.clip((YY - row) / deep, 0, 1) ** 2)
    T.put(body, 'ma_clapboard', whole(5.6 + 2.2 * np.clip(n, -1, 1) - 1.0 * (YY >= row + deep - 1), 2))
    top = ellipse(cx, row + 0.5, a + 0.3, b)
    T.put(top, 'ma_denim', 2.8)
    T.put(top & (YY + 0.5 > row + 0.5) & ~ellipse(cx, row + 0.5, a - 0.5, b - 0.4), 'ma_denim', 4.0)
    T.put(ellipse(cx, row + 0.4, a - 0.9, b - 0.5), 'ma_chowder', whole(6.6 + 0.8 * np.clip(n, -1, 1), 2))


# a pilot cracker, round and plain, lying flat: o its top, O the lit far rim, s its edge, d its shadow on the counter
PILOT = ['.OOo.',
         'ooooo',
         '.ssd.']


def crackers(T, spots):
    """Plain round crackers lying flat on the counter by the bowl, a little apart and unevenly placed, each a pale round with a lit far rim and a darker edge: no marks on them."""
    legend = {'o': ('ma_chowder', 5.6), 'O': ('ma_chowder', 7.2), 's': ('ma_oak', 3.4), 'd': ('ma_wood', 2.4)}
    for x, foot in spots:
        T.sprite(PILOT, x, foot, legend)


def cracker_box(T, x0, y0, x1, y1):
    """A plain card box of crackers, no lettering and no marks: a deep teal front lit from the lamp's side, a darker end, its top open with one flap folded back and the crackers' pale tops
    showing."""
    T.put(box(x0, y0, x1, y1), 'ma_cloth_teal', 1.4)
    T.put(box(x1, y0, x1, y1), 'ma_cloth_teal', 2.4)
    T.put(box(x0, y0, x0, y1), 'ma_cloth_teal', 0.6)
    T.put(box(x0, y0, x1, y0), 'ma_chowder', 5.6)
    T.put(box(x0 + 1, y0, x1 - 2, y0), 'ma_chowder', 7.0)
    T.put(box(x0 - 1, y0 - 2, x0, y0 - 1), 'ma_cloth_teal', 2.0)          # the flap folded back
    T.dot(x0 - 1, y0 - 3, 'ma_cloth_teal', 2.8)


def shelf(T, x0, x1, row):
    """A plain level shelf board on row `row`, its front edge lit, its shadow on the wall under it; held by a block at its left end (no bracket that could make a cross)."""
    T.put(box(x0, row, x1, row + 1), 'ma_wood', 3.6)
    T.put(box(x0, row, x1, row), 'ma_wood', 5.4)
    T.put(box(x0, row + 2, x1, row + 2), 'ma_brick', 0.8)
    T.put(box(x0, row + 2, x0 + 1, row + 4), 'ma_wood', 2.6)


def floor(T, x0, x1, top, foot, puddle):
    """The floor under the hanging oilskin, from row `top`: a skirting board along the wall's foot (its top lit), worn floorboards running away from us in a few long seams that spread as they
    come nearer, and the wet patch where the oilskin drips: a soft-edged puddle of the window's grey-blue with a smear of the coat's yellow in it."""
    T.put(box(x0, top - 2, x1, top - 1), 'ma_wood', 2.6)
    T.put(box(x0, top - 2, x1, top - 2), 'ma_wood', 3.8)
    fl = box(x0, top, x1, foot)
    T.put(fl, 'ma_wood', whole(2.0 + 0.5 * (YY - top) / max(1, foot - top), 2))
    for sx in (3.0, 9.5, 15.0):
        T.put(fl & (np.abs(XX + 0.5 - (sx + (sx - 8.0) * 0.35 * (YY - top))) < 0.5), 'ma_wood', 1.4)
    px0, px1, py = puddle
    mid = (px0 + px1 + 1) / 2.0
    wet = fl & ellipse(mid, py + 1.0, (px1 - px0 + 1) / 2.0, 1.1)
    T.put(wet, 'ma_rain', whole(2.2 + 0.8 * (YY <= py), 2))
    T.put(wet & (YY == py) & (np.abs(XX + 0.5 - mid) < 1.5), 'ma_oilskin', 2.4)
    return wet


# ---- steam, laid over the colours

def steam(im, wisps, rim, top, cut=None, p=0):
    """Steam rising from the pot in a few soft, slow wisps of unlike height, each leaning and swaying a little more as it rises, in pieces that climb half a row a pose and thin out as they go; laid
    over the picture as a translucent warm white. wisps: (column, lean a row, sway, width, strength, phase). Over 32 poses each piece climbs 16 rows, the pattern's own period, so the loop closes.
    cut: a mask where no steam is laid (the face's clock)."""
    a = np.zeros((N, N))
    u = rim - (YY + 0.5)                       # height above the rim
    for x0, lean, sway, w0, strength, ph in wisps:
        s = u - 0.5 * p                        # the place along the rising pattern
        cx = x0 + lean * u + sway * np.clip(u / 10.0, 0, 1.4) * np.sin(2 * np.pi * (s / 16.0 + ph))
        w = w0 + 0.07 * np.clip(u, 0, None)
        puff = 0.5 + 0.35 * np.cos(2 * np.pi * (s / 16.0 + ph + 0.2)) + 0.15 * np.cos(2 * np.pi * (2 * s / 16.0 + 1.7 * ph))
        env = np.clip(u / 2.5, 0, 1) * np.clip((top - u) / (0.45 * top), 0, 1)
        a += strength * np.exp(-((XX + 0.5 - cx) / w) ** 2) * np.clip(puff, 0, 1) ** 1.4 * env
    a = np.clip(a, 0, 0.6)
    if cut is not None:
        a[cut] = 0
    col = np.array(rgb('#EEE6DA'), float)
    return im * (1 - a[..., None]) + col * a[..., None]


# ---- the plan of each version

PLAN = {
    True: dict(
        wall=dict(x0=0, x1=63, y0=0, y1=59, rows=(5, 4, 6, 5, 4, 6, 5, 5, 4, 6, 5, 5), step=1.5),
        # the window: frame (x0, y0, x1, y1), the meeting rail's row, the sill's row; the glass inside the frame
        window=dict(x0=20, y0=2, x1=46, y1=31, sash=16, sill=32),
        horizon=25, shore=[(22, 24), (28, 24), (34, 23), (40, 22), (44, 22)],
        lights=[(24, 24, 'ma_candle', 7.4, [(2, 0), (3, 0), (5, 1)]), (32, 23, 'ma_candle', 6.2, [(3, 0), (4, 0)]), (41, 24, 'ma_fog', 7.4, [(2, 0), (4, 0)])],
        beads=[(25, 8, 4.2), (41, 11, 3.8), (36, 6, 3.6), (23, 14, 3.8), (31, 28, 3.8)],
        runs=[(27, 4, 15, 0, 0.55, 0.05), (39, 4, 15, 13, 0.6, -0.04), (34, 18, 29, 6, 0.5, 0.0), (43, 18, 29, 21, 0.5, 0.06), (24, 18, 29, 27, 0.45, 0.0)],
        hook=dict(x0=2, x1=16, row=3, hx=9),
        coat=dict(hx=9, hy=6, s=1.0, light=0.8),
        floor=dict(x0=0, x1=16, top=58, foot=63, puddle=(2, 15, 61)),
        drip_starts=[0, 11, 21],
        stove=dict(x0=17, x1=47, top=50, lip=57, foot=63, handle=60),
        burner=(32, 53.0, 14.0, 3.2),
        pot=dict(cx=32, rim=38, a=11.5, b=4.6, base=50.5),
        bits=[(24, 37, ['Cc', 'kc']), (29, 39, ['p', 'P']), (37, 37, ['pp']), (33, 40, ['Cc', '.k']), (31, 37, ['g']), (40, 39, ['m']), (26, 40, ['pP']), (38, 40, ['g'])],
        ladle=((38, 37), (46, 26)),
        counter=dict(x0=48, x1=63, top=50, lip=55, foot=63),
        lamp=(59, 49, 1),
        box=(49, 41, 53, 49),
        bowl=dict(cx=53.0, row=50, a=4.4, b=1.8, deep=5),
        crackers=[(57, 53), (59, 55)],
        glow=[(59, 40, 13.0, 1.8), (32, 30, 16.0, 0.6)],
        steam=dict(rim=37, top=21, wisps=[(26.5, -0.08, 1.0, 0.7, 0.70, 0.00), (31.5, 0.06, 1.3, 0.8, 0.75, 0.37), (36.5, 0.16, 1.1, 0.7, 0.60, 0.71)]),
    ),
    False: dict(
        # the clock and the date (columns 19-43, rows 6-22) sit on the painted boards; the window is below them, so it never reads as a screen round the clock
        wall=dict(x0=0, x1=63, y0=0, y1=59, rows=(5, 4, 6, 5, 4, 6, 5, 5, 4, 6, 5, 5), step=1.7),
        window=dict(x0=18, y0=25, x1=46, y1=43, sash=33, sill=44),
        horizon=39, shore=[(20, 39), (27, 39), (33, 38), (39, 37), (44, 37)],
        lights=[(22, 39, 'ma_candle', 7.0, [(2, 0), (3, 0)]), (31, 38, 'ma_candle', 6.2, [(2, 0), (3, 0)]), (42, 37, 'ma_fog', 7.4, [(3, 0)])],
        beads=[(23, 30, 3.8), (42, 32, 3.6), (33, 30, 3.4)],
        runs=[(39, 27, 33, 3, 0.35, 0.0), (26, 27, 33, 19, 0.3, 0.0), (43, 36, 42, 11, 0.3, 0.0)],
        hook=dict(x0=0, x1=14, row=5, hx=7),
        coat=dict(hx=7, hy=8, s=0.74, light=0.7),
        floor=dict(x0=0, x1=13, top=59, foot=63, puddle=(1, 12, 61)),
        drip_starts=[0, 11, 21],
        stove=dict(x0=14, x1=48, top=54, lip=59, foot=63, handle=61),
        burner=(31, 56.5, 11.5, 2.2),
        pot=dict(cx=31, rim=47, a=9.5, b=3.6, base=54.4),
        bits=[(24, 46, ['Cc', 'kc']), (29, 48, ['p']), (32, 46, ['pP']), (35, 47, ['C', 'k']), (27, 47, ['g']), (30, 46, ['x'])],
        ladle=((36, 46), (42, 38)),
        counter=dict(x0=49, x1=63, top=53, lip=58, foot=63),
        lamp=(60, 52, 0),
        shelf=(49, 63, 36),
        box=(53, 29, 58, 35),
        bowl=dict(cx=54.0, row=54, a=3.6, b=1.3, deep=3),
        crackers=[(58, 57)],
        glow=[(60, 46, 11.0, 1.6), (31, 40, 12.0, 0.5)],
        steam=dict(rim=46, top=18, wisps=[(26.5, -0.08, 0.9, 0.7, 0.70, 0.00), (30.5, 0.05, 1.1, 0.8, 0.75, 0.37), (34.5, 0.12, 1.0, 0.7, 0.60, 0.71)]),
    ),
}

CUT = (XX >= 10) & (XX <= 54) & (YY <= 27)       # the face's still space round the clock and date


def flame_at(p):
    """The lamp's flame breathing slowly, over 16 poses, 0..1."""
    return 0.5 + 0.5 * np.cos(2 * np.pi * p / 16.0)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    boards(T, **P['wall'])
    W = P['window']
    gx0, gy0, gx1, gy1 = W['x0'] + 2, W['y0'] + 2, W['x1'] - 2, W['sill'] - 1
    glass = harbour(T, gx0, gy0, gx1, gy1, P['horizon'], P['shore'], P['lights'])
    beads(T, P['beads'])
    glass = glass & ~box(gx0, W['sash'], gx1, W['sash'] + 1)
    window_frame(T, W['x0'], W['y0'], W['x1'], W['sill'] - 1, W['sash'], W['sill'])
    hook(T, **P['hook'])
    hem, points = coat(T, **P['coat'])
    wet = floor(T, **P['floor'])
    stove(T, **P['stove'])
    burner(T, *P['burner'])
    soup = pot(T, **P['pot'])
    chowder_bits(T, P['bits'], soup)
    ladle(T, P['ladle'])
    counter(T, **P['counter'])
    if P.get('shelf'):
        shelf(T, *P['shelf'])
    if P['box']:
        cracker_box(T, *P['box'])
    lx, lf, size = P['lamp']
    flame = flame_at(p)
    oil_lamp(T, lx, lf, size, flame)
    bowl(T, **P['bowl'])
    crackers(T, P['crackers'])
    for gx, gy, reach, lift in P['glow']:
        glow(T, gx, gy, reach, lift, only=~glass)
    drips(T, hem, points, P['floor']['puddle'][2], p, P['drip_starts'], wet)
    drops(T, P['runs'], p, glass if art else glass & ~CUT)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    S = PLAN[art]['steam']
    return steam(im, S['wisps'], S['rim'], S['top'], cut=None if art else CUT, p=p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'galley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    still = film(False)
    assert not np.any(still[:, CUT] != still[:1, CUT]), 'something moves beside the clock'
    # the ground behind the clock and date: the painted boards (their lit edges, faces and seams)
    skies = {'galley boards': [(0, pk.shade('ma_brick', 2.4)), (14, pk.shade('ma_brick', 1.7)), (27, pk.shade('ma_brick', 0.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
