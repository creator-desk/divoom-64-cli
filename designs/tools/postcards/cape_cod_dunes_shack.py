"""cape-cod-dunes-shack: a weathered shack alone in high Cape Cod dunes, beach grass bowing, a coyote's tracks, the Atlantic rolling in behind; Massachusetts, on a 64x64 LED panel.

The picture. A late October morning in the high dunes of the Cape Cod shore, the low autumn sun to the right over the sea. On a bench of sand just under a high dune's summit stands one small
dune shack of grey weathered shingle: a low gabled box seen corner-on, its long front wall in half-light with one window and a plain board door, its gable end toward the sun and the sea lit pale,
a dark roof and a thin stovepipe. It sits right on the sand, with sand drifted against its sill, and lays a long blue shadow to the left. The dune falls away from the summit in one sharp crest that
sweeps down toward us: to its left the steep slip face in lilac-grey shade, to its right the long windward slope lit gold, crossed by fine wind ripples. Beyond the slope's falling skyline lies the
beach and the Atlantic: slate-blue water to the horizon, lines of surf breaking and running up the wet sand. Clumps of beach grass stand in loose groups over the slopes, each a fan of thin blades
laying its own long shadow, the biggest near us at the foot of the crest. A coyote has gone by in the night: a line of paw prints, each a small pit with its shadow, its toes and its lit rim,
comes down off the crest near us and runs up across the lit slope toward the beach, smaller and closer together as it goes. No coyote is drawn; no lighthouse, no lettering, no flag.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). A light breeze sways the grass. A gust comes in off the sea: it reaches the right of the panel first and
crosses to the left, the grass bows deep and springs back, and sand streams in short level streaks off the crest over the slip face before it settles; then quiet again. All the while the
surf rolls in: two swells, half a loop apart and each its own shape, break at the outer bar, peel along their length and roll in slowly, and each runs up the beach as a thin sheet with a foam edge
and slides back. Frame 0: the breeze before the gust, one swell rolling in toward the beach, the next just rising at the bar.

The face. The sky holds the clock in the series' dark pair; the shack stands low at the left, the sea, the surf and the grass all lie below row 28.

Scale (a dune shack about 4 m by 3.4 m, walls 2.4 m, ridge 3.4 m; beach grass 0.5-1 m; a coyote's print about 6-7 cm, its trot stride 0.4-0.5 m). Art: the shack about 28 m away at 2.9 px a metre
(front wall 11 px, the gable end 6 px seen aslant, walls 7 rows, ridge 10 rows over the sill, the pipe 3 rows over the roof); the grass at the crest's foot 3-5 m away (8-13 rows), on the slope
8-20 m (3-7 rows), by the shack 3 rows; the prints from about 3 m (a pit with its toes and rim 4 px across, the stride 6 px) to about 20 m (1 px, the stride 1-2 px), the print drawn about twice
its true size so that it reads. Face: the shack about 34 m away at 2.4 px a metre (front 9 px, gable 5, walls 5 rows, ridge 8 rows), the grass 2-9 rows and the prints 1-3 px.

Ramps: the series' ma_* ramps, copied from the opener (salem_halloween_street.py on massachusetts-a), and ma_dunes_sky (clear autumn blue to the low sun's warm haze) and ma_dunes_sand (dune sand
from lilac-grey shade to gold-lit cream)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-cod-dunes-shack'
FRAMES, SPEED = 48, 200
META = {"title": "Dune Shack", "category": "nature",
        "description": "A weathered shingle shack alone in the high Cape Cod dunes in low October sun: beach grass bows in a gust off the sea, a coyote's tracks cross the sand and the Atlantic rolls in behind. "
                       "#massachusetts #capecod #pixelart"}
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
    # ---- this design's own
    # the dunes' sky: clear autumn blue (0-3), pale blue (4-5), grey haze (6), the low sun's warm haze (7-10)
    'ma_dunes_sky': pk.make_ramp(['#2A5CA2', '#4A84C6', '#86B0DA', '#C4CCD8', '#EED6B6', '#FFEAC8']),
    # dune sand: violet shade (0-1), lilac grey shade (2-4), warm tan (5-6), gold-lit cream (7-9), pale (10)
    'ma_dunes_sand': pk.make_ramp(['#2E2C48', '#58506A', '#907C7E', '#C8A47E', '#E8C68C', '#FBEAC4']),
    # beach grass in October: dark olive at the root (0-2), olive (3-4), khaki (5-6), straw tips (7-8), pale (9-10)
    'ma_dunes_grass': pk.make_ramp(['#1C1C12', '#3A3920', '#605C34', '#8A8046', '#B6A462', '#E0D094']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh', 'ma_dunes_sky', 'ma_dunes_sand')   # quarter steps; the others in half steps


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



def wrap(t, n):
    """t folded into -n/2 .. n/2, for things that come round once a loop."""
    return (np.asarray(t, float) + n / 2.0) % n - n / 2.0


# ---- the wind: a light breeze always, and one gust off the sea a loop that reaches the right first

def gust(p, x):
    """The gust's strength 0..1 at pose p and column x: it peaks at pose 15 in the middle of the panel, two poses earlier at the right-hand edge."""
    return np.exp(-(wrap(p - 15.0 + (np.asarray(x, float) - 32.0) / 16.0, BEATS) / 4.6) ** 2)


def breeze(p, x):
    """A light breeze's sway, -1..1, a slow wave running to the left (twice a loop)."""
    return np.cos(2 * np.pi * (p / 16.0 + np.asarray(x, float) / 37.0))


def lean(p, x):
    """How far the grass bows to the left (away from the sea), in radians at the tip."""
    return 0.32 + 0.12 * breeze(p, x) + 0.62 * gust(p, x)


# ---- the sea and the surf

def sea(T, top, shore, far, near, seed=21):
    """Open water from the horizon row `top` down to the shore row: slate blue from `far` at the horizon to `near` at the shore, long level swells as soft dashes that lengthen toward the horizon."""
    on = (YY >= top) & (YY < shore)
    t = np.clip((YY - top) / max(1.0, shore - top), 0, 1)
    sw = vn(XX / (2.0 + 5.0 * (1 - t)), YY * 1.0, 1.0, seed)
    T.put(on, 'ma_sea', whole(far + (near - far) * t + 0.7 * (sw - 0.5) - 0.5 * (sw < 0.22), 4))
    return on


def beach(T, shore, wet, foot, seed=23):
    """The beach under the sea from the shore row: wet sand (`wet` rows) dark and shining with the sky, then dry sand lit by the low sun down to row `foot`."""
    wetm = (YY >= shore) & (YY < shore + wet)
    dry = (YY >= shore + wet) & (YY <= foot)
    T.put(wetm, 'ma_dunes_sand', whole(4.4 + 0.6 * (vn(XX / 3.0, YY, 1.0, seed) - 0.5), 4))
    T.put(wetm & (YY == shore) & (vn(XX / 2.0, 0 * XX, 1.0, seed + 1) > 0.55), 'ma_sea', 6.0)
    T.put(dry, 'ma_dunes_sand', whole(5.2 + 0.3 * (vn(XX / 4.0, YY / 2.0, 1.0, seed + 2) - 0.5), 4))


# each swell: (phase in the loop, the column where it first breaks, how far its front leans across the panel in rows, how far it runs up in rows, noise seed)
SWELLS = [(0.0, 50, 0.9, 1.0, 31), (0.5, 41, -0.7, 0.85, 37)]


def surf(T, top, shore, p, run, swells=SWELLS):
    """The surf: each swell breaks at the outer bar (about a third of the way from the horizon to the shore), peels along its length from where it first breaks, rolls in slowly as a ragged
    white line with churned foam behind it, and runs up the wet sand `run` rows as a thin sheet with a foam edge before it slides back; once a loop each, the two half a loop apart.
    Returns the foam's strength on every pixel."""
    foam = np.zeros((N, N))
    sheet = np.zeros((N, N), bool)
    bar = top + 0.32 * (shore - top)
    for phase, peel, tilt, reach, seed in swells:
        a = (p / BEATS + phase) % 1.0
        # rolling in: 0 .. 0.66 of its life
        if a < 0.66:
            u = a / 0.66
            row = bar + (shore - 0.6 - bar) * u ** 0.85
            rc = row + tilt * (XX - 47.0) / 30.0 + 0.8 * (vn(XX / 7.0, 0 * XX, 1.0, seed) - 0.5)
            broken = np.clip((4.0 + 40.0 * u - np.abs(XX - peel)) / 3.0, 0, 1)
            s = broken * np.clip((vn(XX / 4.0, 0 * XX, 1.0, seed + 1) - 0.22) / 0.3, 0, 1) * np.clip(a / 0.16, 0, 1) * (0.7 + 0.3 * vn(XX / 1.6, 0 * XX, 1.0, seed + 5))
            crest = np.clip(1.0 - np.abs(YY - rc) / 0.8, 0, 1)
            behind = np.where(YY < rc, 0.6 * np.exp(-(rc - YY) / 1.5), 0) * np.clip((vn(XX / 1.8, YY * 1.3, 1.0, seed + 2) - 0.3) * 2.2, 0, 1)
            f = s * np.maximum(crest, behind)
            foam = np.maximum(foam, np.where((YY >= top + 1) & (YY < shore), f, 0))
        # running up and back: 0.58 .. 1
        if a >= 0.58:
            b = (a - 0.58) / 0.42
            e = shore + run * reach * np.sin(np.pi * b) ** 0.7 * (0.55 + 0.6 * vn(XX / 6.0, 0 * XX, 1.0, seed + 3))
            on = (YY >= shore) & (YY < e - 0.5)
            sheet |= on
            edge = (YY >= np.floor(e - 0.5)) & (YY < e + 0.5) & (YY >= shore)
            foam = np.maximum(foam, np.where(edge, np.clip(b / 0.2, 0, 1) * (1.0 - 0.75 * b) * np.clip(vn(XX / 3.0, 0 * XX, 1.0, seed + 4) * 1.5, 0, 1), 0))
    return foam, sheet


def lay_surf(T, foam, sheet, water):
    """Lay the foam and the thin sheet of the run-up: strong foam white on ma_foam, weak foam a lift of the water's own blue."""
    T.put(sheet & ~water, 'ma_sea', 5.75)
    strong = foam > 0.34
    T.put(strong, 'ma_foam', whole(5.5 + 3.5 * foam, 2))
    weak = (foam > 0.05) & ~strong & (water | sheet)
    T.lift(weak, 2.6 * foam)


# ---- the dunes

def side_of(pts, y):
    """The column of a line given as (x, row) points, at each row (in any order of rows)."""
    pts = sorted(pts, key=lambda q: q[1])
    return np.interp(y, [q[1] for q in pts], [q[0] for q in pts])


def smooth_side(pts, y, seed=43):
    """The column of a crest given as (x, row) points, top first, on each row: a smooth curve through the points (Catmull-Rom), so that it bends rather than runs in ruled straight pieces,
    with a slight wander of its own."""
    q = [pts[0]] + list(pts) + [pts[-1]]
    xs, ys = [], []
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = (np.array(q[j], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, 24, endpoint=False):
            c = 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)
            xs.append(c[0])
            ys.append(c[1])
    xs.append(pts[-1][0])
    ys.append(pts[-1][1])
    ys, xs = np.maximum.accumulate(np.array(ys)), np.array(xs)
    return np.interp(y, ys, xs) + 0.6 * (vn(0 * y, np.asarray(y, float) / 4.0, 1.0, seed) - 0.5)


def dune(T, skyline, crest, sun_top, foot, shade=(1.9, 3.7), seed=41):
    """The high dune: its body under the skyline (x, row points). One sharp crest falls from the summit toward us (crest: (x, row) points, top first, drawn as a smooth curve); to its left the
    steep slip face in shade, lilac grey, lightest by the crest where it takes the sky's light and darker toward its foot, with a few faint avalanche runnels running down it; at its foot
    (below the line `foot`) the flat sand comes back into the sun. To the crest's right the windward slope lit by the low sun, warmest and brightest by the crest and the summit (sun_top), a
    gold rim along the crest itself, dimming downhill, with wind ripples. Returns (body, lit, the crest's column on each row)."""
    top = curve(skyline, XX) + 0.35 * (vn(XX / 2.0, 0 * XX, 1.0, seed) - 0.5)
    body = YY >= np.round(top)
    cx = smooth_side(crest, YY)
    cx = np.where(YY < crest[0][1], -99, cx)
    apron = body & (YY >= curve(foot, XX)) & (XX + 0.5 < cx)
    lit = body & ((XX + 0.5 >= cx) | apron)
    slip = body & ~lit
    d = np.clip((cx - XX) / 14.0, 0, 1)
    down = np.clip((YY - crest[0][1]) / 44.0, 0, 1)
    st = shade[1] - (shade[1] - shade[0]) * np.clip(0.75 * d + 0.35 * down * d + 0.2 * down, 0, 1)
    # avalanche runnels: faint streaks down the fall line (down and away from the crest), a darker groove with a paler edge, broken
    run = YY + 0.75 * XX
    groove = vn(run / 1.1, YY / 9.0, 1.0, seed + 3)
    st = st - 0.35 * (groove > 0.8) + 0.2 * ((groove > 0.66) & (groove <= 0.8))
    st = st + 0.12 * (vn(XX / 1.5, YY / 5.0, 1.0, seed + 1) - 0.5)
    T.put(slip, 'ma_dunes_sand', whole(st, 4))
    # the crest's edge is soft in places: a pixel half way between the shade and the light
    soft = slip & (XX + 1.5 >= cx) & (vn(0 * XX, YY / 3.0, 1.0, seed + 4) > 0.55)
    T.put(soft, 'ma_dunes_sand', 0.5 * (shade[1] + sun_top))
    # the foot in the sun again, dimmer where the slip face's shadow is near
    T.put(apron, 'ma_dunes_sand', whole(sun_top - 1.0 - 0.6 * np.clip(1.0 - (YY - curve(foot, XX)) / 3.0, 0, 1) + 0.12 * (vn(XX / 3.0, YY / 2.0, 1.0, seed + 5) - 0.5), 4))
    # the lit slope: brighter near the crest and the summit, dimming downhill and toward the right
    near_crest = np.exp(-np.clip(XX - cx, 0, None) / 6.0)
    st = sun_top - 1.2 * np.clip((YY - top) / 30.0, 0, 1) - 0.35 * np.clip((XX - 30) / 34.0, 0, 1) + 0.8 * near_crest
    st = st + 0.14 * (vn(XX / 5.0, YY / 4.0, 1.0, seed + 2) - 0.5)
    side = body & (XX + 0.5 >= cx)
    T.put(side, 'ma_dunes_sand', whole(st, 4))
    T.put(side & (XX - 0.5 < cx), 'ma_gold', 6.2)
    # the lip where the slope rolls over toward the beach catches the sun
    T.put(side & (XX > 36) & (YY < np.round(top) + 1), 'ma_dunes_sand', sun_top + 0.6)
    return body, lit, cx


def ripples(T, lit, cx, rows, seed=51, avoid=None):
    """Wind ripples on the lit slope: thin wavy lines lying across the slope, each a dark trough with its lit face above it, of unlike lengths and gaps, wider apart near us, none by the crest.
    rows: (first row, last row, the gap at the first row, the gap at the last)."""
    rs = np.random.RandomState(seed)
    y0, y1, g0, g1 = rows
    y = float(y0)
    while y < y1:
        x = -2.0 + 6.0 * rs.rand()
        tilt = 0.12 * (rs.rand() - 0.5)
        amp, wl, ph = 0.5 + 0.5 * rs.rand(), 9.0 + 8.0 * rs.rand(), 6.3 * rs.rand()
        while x < N:
            ln = 5 + int(10 * rs.rand())
            for xx in range(int(x), min(N, int(x) + ln)):
                yy = int(round(y + tilt * (xx - 32) + amp * np.sin(xx / wl * 6.283 + ph)))
                if 1 <= yy < N and lit[yy, xx] and xx - cx[yy, xx] > 3 and (avoid is None or not avoid[yy, xx]):
                    T.step[yy, xx] = max(0, T.step[yy, xx] - 0.5)
                    if lit[yy - 1, xx]:
                        T.step[yy - 1, xx] = min(10, T.step[yy - 1, xx] + 0.25)
            x += ln + 2 + int(6 * rs.rand())
        t = (y - y0) / max(1.0, y1 - y0)
        y += (g0 + (g1 - g0) * t) * (0.8 + 0.45 * rs.rand())


def spindrift(T, slip_band, p, cx, x_of_gust, seed=71):
    """Sand blown off the crest by the gust: short level streaks drifting left over the slip face near the crest, lighter on the shade's own ramp, only while the gust blows."""
    g = gust(p, x_of_gust)
    if g < 0.08:
        return
    f = vn((XX + 2.4 * p) / 3.0, YY / 0.7, 1.0, seed)
    fade = np.clip(1.0 - (cx - XX) / 9.0, 0, 1)
    T.lift(slip_band & (f > 0.58), whole(1.6 * g * fade, 4))


# ---- the shack, seen corner-on: its long front wall to us in its own shade, its gable end to the right toward the sun and the sea lit
# P stovepipe, r the ridge catching the sun, R the roof (tar paper), E the roof's edge over the gable (the rake), G the gable end lit, g a shingle course on it, W the front wall, w a course on it,
# S the shade under the eave, D the door (weathered boards), d the door's lit edge, N the glass, n the sky's glint on it, s sand drifted against the sill
SHACK = {
    True: ['.....P............',
           '.....P............',
           '.....P............',
           '...rrrrrrrrrrrEE..',
           '..RRRRRRRRRRREGGE.',
           '.RRRRRRRRRRREGGGGE',
           'RRRRRRRRRRRRGGGGGG',
           '.SSSSSSSSSSSGGGGGG',
           '.WWWWWWWWWWWggGGgg',
           '.WnnNWWWDDWWGGGGGG',
           '.WNNNWWWDDWWGGGGGG',
           '.wwwwwwwDdwwGgggGG',
           '.WWWWWWWDdWWGGGGGG',
           'ssWWWWWWDdWWGGGGss'],
    False: ['....P..........',
            '....P..........',
            '...rrrrrrrrrE..',
            '..RRRRRRRRREGE.',
            '.RRRRRRRRREGGGE',
            'RRRRRRRRRRGGGGG',
            '.SSSSSSSSSGGGGG',
            '.WnnWWWDDWGGGGG',
            '.WNNWWWDDWGGGGG',
            '.wwwwwwDdwggGgg',
            'sWWWWWWDdWGGGss'],
}
SHACK_INK = {'P': ('ma_steel', 1.4), 'r': ('ma_slate', 4.4), 'R': ('ma_slate', 2.0), 'E': ('ma_slate', 3.0), 'G': ('ma_shingle', 7.4), 'g': ('ma_shingle', 6.6),
             'W': ('ma_shingle', 4.4), 'w': ('ma_shingle', 3.8), 'S': ('ma_shingle', 2.6), 'D': ('ma_wood', 2.0), 'd': ('ma_wood', 3.4),
             'N': ('ma_slate', 1.4), 'n': ('ma_dunes_sky', 4.0), 's': ('ma_dunes_sand', 6.0)}


def shack(T, art, x, foot):
    """The shack with its sill on row `foot`, its left eave at column x. Returns its mask."""
    rows = SHACK[art]
    T.sprite(rows, x, foot, SHACK_INK)
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            yy, xx = foot - len(rows) + 1 + j, x + i
            if ch != '.' and 0 <= yy < N and 0 <= xx < N:
                on[yy, xx] = True
    return on


def shack_shadow(T, sx, foot, length, drop, base=8, lit=None):
    """The shack's long shadow, cast away from the low sun: a wedge from the foot of its front wall out to the left and a little toward us, `length` px long and `drop` rows down at its tip,
    thinning to a point and fading as it goes (3.2 steps down the sand's own ramp at the wall, 0.6 at the tip)."""
    on = poly([(sx + base, foot + 0.6), (sx + 0.4, foot + 0.6), (sx - length, foot + drop), (sx - 0.5 * length, foot + 0.55 * drop + 1.6), (sx + 0.6 * base, foot + 2.6)])
    t = np.clip(np.hypot(XX - (sx + 0.5 * base), (YY - foot) * 2.0) / (length + 0.5 * base), 0, 1)
    by = -(3.2 - 2.6 * t)
    if lit is not None:
        T.lift(on & lit, by)
        T.lift(on & ~lit, 0.3 * by)
    return on


# ---- beach grass: each clump a fan of thin blades from one root, bowing to the left in the wind

def clump(seed, size, n):
    """A clump's blades: (angle from upright, length, tone), hand-varied from its seed so that no two clumps are alike."""
    rs = np.random.RandomState(seed)
    out = []
    for i in range(n):
        u = (i + 0.5) / n
        ang = -0.55 + 1.05 * u + 0.22 * (rs.rand() - 0.5)
        ln = size * (0.7 + 0.4 * np.sin(np.pi * (0.2 + 0.6 * u)) + 0.3 * (rs.rand() - 0.5))
        out.append((ang, ln, rs.rand()))
    return out


def grass(T, x0, y0, blades, bow, lit=1.0):
    """Draw one clump rooted at (x0, row y0): each blade curves from its angle further left by `bow` toward its tip; a dark heart at the root, olive blades, straw tips lit on the sun's side."""
    for ang, ln, tone in blades:
        x, y, a = x0 + 0.5, y0 + 0.5, ang
        n = max(2, int(ln / 0.35))
        for k in range(n):
            t = (k + 1) / n
            a = ang - bow * 1.25 * t ** 1.3
            x += np.sin(a) * ln / n
            y -= np.cos(a) * ln / n
            if t < 0.25:
                st = 2.0 + 0.6 * tone
            elif t < 0.65:
                st = 3.6 + 0.8 * tone
            elif t > 0.86 and ang > -0.15:
                T.dot(x - 0.5, y - 0.5, 'ma_salt_hay', (5.8 + 0.7 * tone) * lit)
                continue
            else:
                st = (5.6 + 1.4 * tone) if ang > -0.15 else (4.6 + 1.0 * tone)
            T.dot(x - 0.5, y - 0.5, 'ma_dunes_grass', st if t < 0.25 else lit * st)
    w = 1 if blades[0][1] < 6 else 2
    for dx in range(-w + 1, w + 1):
        T.dot(x0 + dx, y0, 'ma_dunes_grass', 1.6)


def grass_shadow(T, x0, y0, blades, bow, dx=1.2, dy=0.6):
    """A clump's shadow on the sand, from its blades at their resting bow: laid along the ground away from the sun, a soft lowering of the sand's own ramp."""
    sh = np.zeros((N, N), bool)
    for ang, ln, tone in blades[::2]:
        x, y, a = x0 + 0.5, y0 + 0.5, ang
        n = max(2, int(ln / 0.35))
        for k in range(n):
            t = (k + 1) / n
            a = ang - bow * 1.25 * t ** 1.3
            x += np.sin(a) * ln / n
            y -= np.cos(a) * ln / n
            h = y0 + 0.5 - y
            if t < 0.4:
                continue
            sx, sy = int(np.floor(x - dx * h)), int(np.floor(y0 + 0.5 + dy * h))
            if 0 <= sx < N and 0 <= sy < N:
                sh[sy, sx] = True
    return sh


# ---- the coyote's tracks: pits in the sand, each with its shadow on the sun's side and a lit far rim

PRINT = {
    3: [('m', 0, -2), ('m', 2, -2), ('l', -1, -1), ('k', 0, -1), ('k', 1, -1), ('m', 2, -1), ('l', -1, 0), ('k', 0, 0), ('k', 1, 0), ('k', 2, 0), ('l', 0, 1), ('m', 1, 1)],
    2: [('m', 0, -2), ('m', 1, -2), ('l', -1, -1), ('k', 0, -1), ('m', 1, -1), ('l', -1, 0), ('k', 0, 0), ('k', 1, 0)],
    1: [('l', -1, 0), ('k', 0, 0)],
    0: [('m', 0, 0)],
}


def tracks(T, path, on):
    """The coyote's prints at (x, row, size) from near to far, set down at a trot a little to each side of the line by turns: each a pit in its own shadow (k), a half shadow (m) at its
    edge toward the sun and a lit rim (l) on its far side; only on sand still in the sun (mask `on`)."""
    for i, (x, y, size) in enumerate(path):
        x = x + (0.8 if i % 2 else -0.8) * (0.5 + 0.5 * size / 3.0)
        for ch, dx, dy in PRINT[size]:
            xx, yy = int(round(x)) + dx, int(round(y)) + dy
            if 0 <= xx < N and 0 <= yy < N and on[yy, xx]:
                s = T.step[yy, xx]
                T.dot(xx, yy, 'ma_dunes_sand', {'k': s - 3.6, 'l': s + 1.5, 'm': s - 1.8}[ch])


# ---- the plan of each version

PLAN = {
    True: dict(
        sky=[(0, 1.8), (8, 2.7), (14, 3.9), (18, 5.2), (20, 6.2)],
        glow=(62, 17, 26, 2.0),
        sea=dict(top=20, shore=27, far=4.4, near=2.8),
        beach=dict(shore=27, wet=2, foot=40),
        run=2.4,
        skyline=[(-1, 24), (4, 18.5), (9, 15.6), (13, 18.0), (16, 19.6), (31, 19.6), (35, 20.6), (39, 23.2), (43, 26.6), (48, 28.8), (56, 29.8), (64, 30.4)],
        crest=[(9, 15.6), (9.5, 22), (11, 30), (14.5, 38), (20, 46), (28, 54), (40, 63)],
        sun_top=6.2,
        ripples=(21, 63, 2.4, 5.5),
        shack=(17, 19),
        shadow=(12, 5.0, 9),
        foot=[(-1, 59.5), (8, 60.5), (18, 61.5), (28, 63), (36, 65)],
        prints=[(42, 62, 3), (42.5, 56, 3), (44, 50.8, 2), (46, 46.6, 2), (48.5, 43.2, 2), (50.5, 40.4, 1), (52.5, 38.2, 1), (54, 36.3, 1), (55.4, 34.8, 0), (56.6, 33.5, 0), (57.6, 32.4, 0)],
        # beach grass: (x, root row, size, blades, seed)
        grass=[(37, 22, 3, 4, 11), (40, 24, 3, 4, 12), (32, 33, 5, 8, 5), (37, 35, 4, 6, 6), (24, 38, 4, 6, 7), (29, 45, 6, 10, 8),
               (44, 28, 4, 6, 13), (51, 30, 3, 5, 14), (61, 31, 4, 6, 15), (21, 30, 3, 5, 16),
               (24, 57, 11, 13, 1), (19, 50, 8, 10, 2), (58, 63, 13, 15, 3)],
    ),
    False: dict(
        sky=[(0, 3.0), (14, 3.05), (24, 3.4), (30, 4.4), (36, 6.0)],
        glow=(62, 33, 22, 1.8),
        sea=dict(top=36, shore=42, far=4.4, near=2.8),
        beach=dict(shore=42, wet=2, foot=56),
        run=2.0,
        skyline=[(-1, 34), (3, 31), (6, 29.8), (9, 32.2), (11, 33.6), (26, 33.6), (29, 35), (32, 37.5), (36, 41), (42, 43.6), (52, 44.6), (64, 45.2)],
        crest=[(6, 29.8), (6.5, 36), (9, 43), (14, 50), (22, 57), (33, 63)],
        sun_top=5.2,
        ripples=(36, 63, 2.8, 5.0),
        shack=(11, 33),
        shadow=(8, 4.5, 7),
        foot=[(-1, 59), (8, 60), (16, 61.5), (26, 63.5), (34, 65)],
        prints=[(30, 62.5, 2), (34.5, 59.5, 2), (38, 56.5, 2), (41, 53.8, 1), (43.5, 51.6, 1), (45.5, 49.8, 1), (47, 48.4, 0), (48.4, 47.2, 0)],
        grass=[(28, 36, 2, 3, 11), (30, 45, 3, 5, 5), (35, 47, 3, 4, 6), (55, 53, 5, 8, 8), (29, 38, 2, 3, 13), (48, 46, 3, 4, 14), (60, 46, 3, 5, 15),
               (21, 60, 8, 7, 1), (27, 62, 6, 6, 2), (58, 62, 9, 8, 3)],
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='ma_dunes_sky', glow=P['glow'])
    water = sea(T, **P['sea'])
    beach(T, **P['beach'])
    foam, sheet = surf(T, P['sea']['top'], P['sea']['shore'], p, P['run'])
    lay_surf(T, foam, sheet, water)
    body, lit, cx = dune(T, P['skyline'], P['crest'], P['sun_top'], P['foot'])
    sx, sf = P['shack']
    rows = SHACK[art]
    keep_off = box(sx - 2, sf - len(rows), sx + len(rows[0]) + 1, sf + 1)
    ripples(T, lit, cx, P['ripples'], avoid=keep_off)
    # the shack's long shadow, then each clump's, on the sand
    sh = shack_shadow(T, sx, sf, *P['shadow'], lit=lit & body) & body
    clumps = [(x, y, clump(seed, size, n)) for x, y, size, n, seed in P['grass']]
    for x, y, bl in clumps:
        g = grass_shadow(T, x, y, bl, 0.32)
        T.lift(g & lit & ~sh, -0.9)
    tracks(T, P['prints'], lit & ~sh)
    slip_band = body & ~lit & (XX > cx - 9)
    spindrift(T, slip_band, p, cx, 12.0 if art else 8.0)
    for x, y, bl in clumps:
        grass(T, x, y, bl, float(lean(p, x)), lit=1.0 if lit[min(y, N - 1), x] else 0.72)
    shack(T, art, sx, sf)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dunes')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dunes_sky', i / 10))) for t in TEXT for i in range(30, 101)) >= 4.55
    skies = {'dunes morning': [(y, pk.shade('ma_dunes_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
