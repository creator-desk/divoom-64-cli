"""berkshires-steam: October in the Berkshires; hills of russet and gold round a small valley town with a steeple and a mill, the morning fog burning off, a red-tailed hawk riding up on a thermal; Massachusetts, on a 64x64 LED panel.

The picture. An October morning seen from an overlook high on a hillside, across a valley in the Berkshires. The low sun stands just off the panel on the left, so every slope facing left is lit warm and
every slope facing right lies in cool shade: the wooded hills fold into ridges and gullies, their woods in drifts of russet oak, gold and dark pine and hemlock, ragged where they meet. The left hill
faces away from the sun and is mostly in shade, its spurs lit along their sunward sides; the right hill faces the sun and glows gold. Far behind, a long hazy ridge with a broad summit closes the view.
In the valley's head lies a small town by its river: white clapboard houses with grey and brick-red roofs, a two-storey brick block, a small plain white steeple far off (no cross on it or anywhere),
and on the far bank a small brick mill with a short square chimney. Fog lies along the river and up the gullies in ragged tongues, gold where the sun reaches it and lilac in the left hill's shadow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fog thins slowly as the sun burns it off and gathers again, its tongues swaying a little along the valley; a
red-tailed hawk rises out of the valley in slow circles on a thermal, its dark back and rufous tail seen from above while it is below us, its pale underside once it rises past our eye, and it leaves
the panel at the top (on the face, over the right edge); a few poses are quiet before it comes up again. Frame 0: the fog at its fullest round the town, the hawk banking over the right hill.

The face. The sky holds the clock; the hills rise only at the panel's sides and the far ridge stays below row 26; the hawk keeps below row 28 until it is beyond column 54.

Scale (a red-tailed hawk is 0.55 m long and 1.2 m across). One long lens per version, looking level from the overlook: art f = 330 px a metre at 1 m. The town is 1.1 km away (0.3 px a metre): a house
10 m wide is 3 px, its ridge 9 m up 3 rows; the steeple 27 m tall is 8 rows; the mill 40 m long and 13 m high is 12 px by 4 rows, its short chimney 7 m over its roof (2 rows). The hills round
the valley rise about 300 m at 3-4 km (25-35 rows), the far ridge 600 m at 13 km (15 rows). The hawk circles 44 m away: 9 px across the wings, 3-4 px from head to tail; its circle, 20 px across, is
a turn of about 1.3 m each side of the thermal's middle (a tight thermal turn, drawn a little small so it stays on the panel). Face: the same view at 0.72 of the size (f = 238), the town redrawn at that
size (a house 2-3 px); the hawk 32 m away keeps its 9 px, its circle 18 px across.

Ramps: the series' ma_* from the opener (salem_halloween_street.py on massachusetts-a), and four of this design's own: ma_berkshires_sky (a morning sky, pale blue over a rose-gold haze toward the
sun), ma_berkshires_haze (far ridges in morning haze), ma_berkshires_fog (valley fog, lilac in shade to cream gold in the sun) and ma_berkshires_field (valley fields, olive to straw). Helpers: `sky`,
`hill` (a wooded hillside from its skyline, foot and spurs: ridges lit on their sunward side, gullies dark, woods in drifts of three ramps with a crown texture), `ridge_haze` (a far ridge), `floor`
(the valley fields with hedgerows and the hill's shadow), `river`, `town` (hand-drawn per version), `fog` (ragged tongues that thin and gather once a loop) and `hawk` (hand-drawn poses, mirrored by
direction, never rotated)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'berkshires-steam'
FRAMES, SPEED = 48, 200
META = {"title": "October in the Berkshires", "category": "nature",
        "description": "Hills of russet and gold fold round a small valley town in the Berkshires with a white steeple and a brick mill by the river; the morning fog burns off and a red-tailed hawk "
                       "rides a thermal up out of the valley. #massachusetts #autumn #pixelart"}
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
    # a clear October morning: blue overhead (0-3), pale blue (4-5), rose pearl (6), pale gold haze toward the low sun (7-10)
    'ma_berkshires_sky': pk.make_ramp(['#385890', '#6286BC', '#92AECF', '#C8C0CA', '#EED0AC', '#FCEACC']),
    # far ridges in the morning haze: violet shade (0-2), lilac (3-5), rose haze (6-8), pale (9-10)
    'ma_berkshires_haze': pk.make_ramp(['#2E2C4C', '#4C486A', '#76708A', '#A496A6', '#CCB6B2', '#EED8CA']),
    # valley fog: lilac grey in shade (2-5), pearl (6-7), cream gold where the sun is on it (8-10)
    'ma_berkshires_fog': pk.make_ramp(['#3A3A56', '#6A6886', '#9C98AE', '#C8C0C8', '#EEDAC2', '#FFF2DC']),
    # valley fields: shade (0-2), olive (3-5), straw green (6-8), pale (9-10)
    'ma_berkshires_field': pk.make_ramp(['#1C2218', '#38402A', '#5A6238', '#84844C', '#B0A466', '#DCCE9E']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh',
        'ma_berkshires_sky', 'ma_berkshires_haze', 'ma_berkshires_fog')   # quarter steps; the others in half steps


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



# ---- the two views: art coordinates (the art version's pixels) to each version's screen

class View:
    """A version's view of the scene, drawn in the art version's pixel measures: screen x = cx + s (x - cx), screen row = oy + s * row. XA, YA: the art coordinates each screen pixel sees."""

    def __init__(self, art):
        self.art = art
        self.s, self.oy, self.cx = (1.0, 0.0, 32.0) if art else (0.72, 18.0, 32.0)
        self.XA = self.cx + (XX - self.cx) / self.s
        self.YA = (YY - self.oy) / self.s

    def row(self, ya):
        return self.oy + self.s * np.asarray(ya, float)

    def col(self, xa):
        return self.cx + self.s * (np.asarray(xa, float) - self.cx)

    def top(self, pts, rough=0.0, seed=0, scale=1.6):
        """The screen row of a line of (x, row) art points at each column, roughened by `rough` px."""
        return self.row(curve(pts, self.XA)) + rough * (vn(XX / scale, 0 * XX, 1.0, seed) - 0.5)


# ---- sky

def sky(T, stops, glow, ramp='ma_berkshires_sky'):
    """The morning sky from (row, step) stops in quarter steps; glow (column, row, reach, lift): the low sun just off the panel's left edge, warming the haze round it."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = glow
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- far ridges in haze

def ridge_haze(T, V, line, step, lift, seed=3):
    """A far ridge from a skyline of art (x, row) points: a soft lilac-rose silhouette, its top a little lighter where the sun grazes it, faint warm drifts of woods, lifting toward the haze below."""
    top = V.top(line, 0.6, seed)
    on = YY >= np.round(top)
    d = YY - top
    wash = vn(XX / 5.0, YY / 2.5, 1.0, seed + 1)
    T.put(on, 'ma_berkshires_haze', whole(step + 0.5 * (d < 1.0) + 0.4 * (wash - 0.5) + lift * np.clip(d / 14.0, 0, 1), 4))
    return on


# ---- wooded hills

WOODS = ('ma_pine', 'ma_russet', 'ma_oak')


def relief(V, spurs):
    """The hillside's shape across it: each spur a rounded ridge running down the hill, an art line ((x0, row0), (x1, row1)) with its half-width w (art px) and height a, fading out past its ends.
    Returns the summed height and its slope across (d height / d x, per screen px)."""
    h = np.zeros((N, N))
    dh = np.zeros((N, N))
    for (x0, y0), (x1, y1), w, a in spurs:
        u = (V.YA - y0) / max(1e-6, y1 - y0)
        live = np.clip(1.4 - np.abs(2 * u - 1) * 1.4 + 1.0, 0, 1) * np.clip((u + 0.3) / 0.3, 0, 1)
        xs = x0 + (x1 - x0) * np.clip(u, 0, 1)
        dx = V.XA - xs
        g = a * live * np.exp(-(dx / w) ** 2)
        h += g
        dh += -2 * dx / w ** 2 * g / V.s
    return h, dh


def big_patches(m, least):
    """The pixels of `m` lying in 4-connected patches of at least `least` pixels."""
    lab = np.where(m, np.arange(m.size).reshape(m.shape) + 1, 0)
    while True:
        nb = np.maximum.reduce([lab] + [np.roll(lab, s, a) for s in (-1, 1) for a in (0, 1)])
        new = np.where(m, nb, 0)
        if (new == lab).all():
            break
        lab = new
    size = np.bincount(lab.ravel())
    return m & (size[lab] >= least)


def hill(T, V, skyline, foot, spurs, bias=0.0, haze=0.0, seed=11, pine=0.27, gold=0.60, grain=1.0, k=6.0):
    """A wooded hillside from its skyline down to its foot (art lines of (x, row) points), lit by the low sun on the left. Spurs run down it as rounded ridges: the flank of each that faces the sun is
    lit, the far flank falls into shade and the hollow between lies darkest, so the hill folds into ridges and valleys. bias: the whole hill's turn to the sun (+ toward it). The woods lie in large
    drifts of russet, gold and pine with ragged edges, every pixel carrying a crown's grain lit at its upper left; haze lifts it toward the far air. Returns the hill's pixels and its hollows (0..1)."""
    top = V.top(skyline, 1.1, seed, 1.4)
    low = V.top(foot)
    xs = [p[0] for p in skyline]
    on = (YY >= np.round(top)) & (YY <= np.round(low)) & (V.XA >= min(xs) - 0.5) & (V.XA <= max(xs) + 0.5)
    h, dh = relief(V, spurs)
    L = 0.75 * np.tanh(k * dh) + bias - 0.35 * np.exp(-h / 0.35) + 0.35
    d = (YY - top) / V.s
    # the low sun has reached the upper slopes; the hills' feet and the valley still lie in the morning's shade
    L = L + 0.35 * np.exp(-d / 4.0) + 0.5 * np.clip(1 - d / 10.0, 0, 1) - 0.7 * np.clip((d - 10.0) / 14.0, 0, 1)
    g = grain
    dn = 0.55 * vn(XX / (6.0 * g), YY / (4.0 * g), 1.0, seed + 1) + 0.45 * vn(XX / (1.8 * g), YY / (1.6 * g), 1.0, seed + 2)
    kind = np.where(dn < pine, 0, np.where(dn > gold, 2, 1))
    kind = np.where(on, kind, 1)               # only this hill's own pines count below
    # no small pine blocks: a patch of pine under 14 px joins the woods round it, and the edges of the drifts left are frayed, so pines lie in ragged drifts, never in spots or square blocks that
    # read as eyes, windows or signs
    kind = np.where((kind == 0) & ~big_patches(kind == 0, 14), 1, kind)
    fray = (vn(XX / 0.9, YY / 0.8, 1.0, seed + 5) > 0.55)
    edge = (kind == 0) & (sum(np.roll(kind != 0, s, a) for s in (-1, 1) for a in (0, 1)) >= 1)
    kind = np.where(edge & fray, 1, kind)
    for _ in range(2):                          # nor lone pines left by the fraying
        pn = sum(np.roll(kind == 0, s, a) for s in (-1, 1) for a in (0, 1))
        kind = np.where((kind == 0) & (pn < 2), 1, kind)
        side = np.roll(kind == 0, 1, 1) | np.roll(kind == 0, -1, 1)
        kind = np.where((kind == 0) & ~side, 1, kind)   # nor upright one-pixel strands
    e = vn(XX / (1.2 * g), YY / (1.1 * g), 1.0, seed + 3) - vn((XX + 1) / (1.2 * g), (YY + 1) / (1.1 * g), 1.0, seed + 3)
    e = e * (1.0 + 0.9 * (g - 1.0)) + (g - 1.0) * 1.6 * (vn(XX / 1.0, YY / 0.9, 1.0, seed + 4) - 0.5)
    base = np.choose(kind, [2.6 + 1.4 * L + 1.6 * e, 3.6 + 2.4 * L + 2.4 * e, 3.4 + 2.2 * L + 2.2 * e]) + haze
    for kk, ramp in enumerate(WOODS):
        T.put(on & (kind == kk), ramp, whole(base, 2))
    return on, np.exp(-h / 0.35) * on, kind, L


# ---- the valley floor

def floor(T, V, top, shadow, seed=21):
    """The valley's fields from the art row `top` down, seen from the overlook: a patchwork of uneven fields (jittered cells, wider than tall and larger toward us) in pasture olive, straw and
    stubble, a few woodlots of russet and pine among them, broken hedgerows of russet trees along some of their edges; the part west of `shadow` (art (x, row) points) lies in the left hill's morning
    shadow. Returns the floor's pixels and the shadow."""
    on = YY >= np.round(V.row(top))
    shade = V.XA < np.interp(V.YA, [p[1] for p in shadow], [p[0] for p in shadow])
    cells = []
    y, row = top - 1.0, 0
    while y < 80:
        h = 2.6 + 0.12 * (y - top)
        x = -12.0 + 4.0 * (row % 2)
        while x < 78:
            w = 7.5 + 0.25 * (y - top)
            cells.append((x + (float(_hash(x, y, seed)) - 0.5) * w * 0.6, y + (float(_hash(x, y, seed + 1)) - 0.5) * h * 0.5, w, h, float(_hash(x, y, seed + 2))))
            x += w
        y += h
        row += 1
    d = np.stack([np.hypot((V.XA - cx) / cw, (V.YA - cy) / ch) for cx, cy, cw, ch, _ in cells])
    order = np.argsort(d, axis=0)
    near, second = order[0], order[1]
    d1 = np.take_along_axis(d, order[:1], 0)[0]
    d2 = np.take_along_axis(d, order[1:2], 0)[0]
    pick = np.array([c[4] for c in cells])[near]
    grain = 0.5 * (vn(XX / 2.0, YY / 1.5, 1.0, seed + 3) - 0.5)
    sun = ~shade
    field = np.select([pick < 0.42, pick < 0.66, pick < 0.82], [3.8, 4.6, 4.2], 3.4) + grain + 0.5 * sun - 1.0 * shade
    T.put(on, 'ma_berkshires_field', whole(field, 2))
    wood = on & (pick >= 0.92)
    T.put(wood, 'ma_russet', whole(2.8 + 1.2 * grain * 2 + 0.6 * sun - 1.0 * shade, 2))
    stub = on & (pick >= 0.82) & (pick < 0.92)
    T.put(stub, 'ma_oak', whole(3.2 + grain + 0.5 * sun - 1.0 * shade, 2))
    hedge = on & ((d2 - d1) < 0.09 * (1 + 0.04 * (V.YA - top))) & (vn(XX / 6.0, YY / 1.2, 1.0, seed + 4) > 0.5) & (np.array([c[4] for c in cells])[second] > 0.55)
    T.put(hedge, 'ma_russet', whole(2.2 + 0.6 * sun + grain - 0.6 * shade, 2))
    return on, shade


def river(T, V, pts, w0, grow, seed=31):
    """The river winding toward us from the valley's head: art points (x, row) of its middle, w0 px wide at its far end widening by `grow` a row; the sky's pale light in it, a few long current
    lines, darker in the hill's shadow, a 1 px dark bank on its near side."""
    xr = np.interp(V.YA, [p[1] for p in pts], [p[0] for p in pts])
    w = w0 + grow * np.clip(V.YA - pts[0][1], 0, None)
    on = (np.abs(V.XA - xr) * V.s < w * V.s / 2 + 0.25) & (V.YA >= pts[0][1]) & (V.YA <= pts[-1][1] + 2)
    cur = vn(XX / 4.0, YY * 1.5, 1.0, seed) > 0.72
    T.put(on, 'ma_river', whole(6.2 + 0.03 * (YY - V.row(pts[0][1])) - 1.0 * (vn(XX / 3, YY / 2, 1.0, seed + 1) > 0.65) + 1.0 * cur, 4))
    bank = ~on & np.roll(on, -1, 0) & (YY < N - 1)
    T.put(bank & (YY >= V.row(pts[0][1])), 'ma_berkshires_field', 2.0)
    return on, xr


# ---- the town, drawn by hand for each version
# W clapboard lit, w its shade; R grey roof lit, r its shade; K brick-red roof lit, k its shade; B brick lit, b its shade; d a dark window; S the steeple lit, s its shade; G gold tree, g its shade;
# T russet tree, t its shade; p pine; C chimney lit, c its shade
TOWN_LEGEND = {'W': ('ma_clapboard', 8.5), 'w': ('ma_clapboard', 5.2), 'R': ('ma_slate', 4.6), 'r': ('ma_slate', 2.6), 'K': ('ma_brick', 5.2), 'k': ('ma_brick', 3.2),
               'B': ('ma_brick', 5.6), 'b': ('ma_brick', 4.4), 'd': ('ma_brick', 2.6), 'S': ('ma_clapboard', 8.0), 's': ('ma_clapboard', 5.0),
               'G': ('ma_oak', 5.6), 'g': ('ma_oak', 3.6), 'T': ('ma_russet', 5.6), 't': ('ma_russet', 3.6), 'p': ('ma_pine', 2.2), 'C': ('ma_brick', 4.6), 'c': ('ma_brick', 2.6)}
TOWN = {
    True: ['........S............',
           '........S............',
           '........Ss...........',
           '..t.....Ss......T....',
           '.tTt....Ss.....TtT.t.',
           'tTTtKKkrSsRRrKKktTRRr',
           'tKKkWWwWWWWwBBBbtWWWw',
           'pWWwWWwWWWWwBBBbtWWWw'],
    False: ['.....S........',
            '.....Ss.......',
            '.t...Ss...T...',
            'tTKkrSsRrKkTtt',
            'tWWwWWWwBbtWwt',
            'pWWwWWWwBbtWwp'],
}
# the mill on the river's far bank: a long brick block, a low roof, a short square chimney at its upstream end, a few faint windows
MILL = {
    True: ['..........Cc',
           '..........Cc',
           'rRRRRRRRRRCc',
           'BdBBdBdBBdBb',
           'BBBBBBBBBBBb',
           'BdBdBBdBdBBb'],
    False: ['......Cc',
            '......Cc',
            'rRRRRRCc',
            'BdBdBBdb',
            'BBBBBBBb'],
}


# ---- fog

def fog_alpha(V, p, layers, tongues, clear, spill, seed=41):
    """How thick the fog lies on each pixel at pose p, in sixths. It lies in the valley between the hills, so each hill fades into it toward its own foot: layers are (the hill's pixels, the screen
    row of its foot at each column, how many art rows above the foot the fog reaches, strength), the fog's upper side lumpy and billowing (noise along it, never a straight edge). Tongues (art x, row
    of their floor, half-length, height, rise a column, strength) lie on the floor and up the hollows, a frayed flat underside and a billowing top. It lies thinner over `clear` (the town on its
    rise) and spills a little onto the floor (`spill`) below each foot. Over the loop the fog sinks and thins as the sun burns it off, gaps opening in it, and gathers again, slowly, swaying a pixel along the valley."""
    ph = 2 * np.pi * p / BEATS
    thin = 0.5 - 0.5 * np.cos(ph)               # 0 at frame 0 (fullest), 1 half a loop on
    a = np.zeros((N, N))
    for i, (on, foot, reach, st) in enumerate(layers):
        drift = 1.0 * np.sin(ph) * (1 if i % 2 else -1)
        lump = 0.65 * vn((XX - drift) / 5.0, 0 * XX + 11 * i, 1.0, seed + 100 + i) + 0.35 * vn((XX - drift) / 1.8, 0 * XX + 13 * i, 1.0, seed + 110 + i) - 0.5
        r = reach * V.s * (1 - 0.35 * thin) * (1 + 0.8 * lump)
        t = (YY - (foot - r)) / np.maximum(r, 0.5)
        holes = 0.6 * vn((XX - drift) / 4.5, YY / 1.8, 1.0, seed + 120 + i) + 0.4 * vn((XX - drift) / 1.7, YY / 1.3, 1.0, seed + 130 + i)
        body = np.clip(t * 1.4, 0, 1) * np.clip((holes - 0.08 - 0.30 * thin + 0.25 * np.clip(t, 0, 1)) / 0.25, 0, 1)
        a = np.maximum(a, on * st * (1 - 0.3 * thin) * body)
        below = (YY >= foot) & spill
        sp = np.clip(1 - (YY - foot) / np.maximum(2.6 * V.s * (1 - 0.4 * thin) * (1 + 0.9 * lump), 0.5), 0, 1)
        a = np.maximum(a, below * st * 0.8 * (1 - 0.3 * thin) * sp * np.clip((holes - 0.15 - 0.30 * thin) / 0.25, 0, 1))
    for i, (cx, cy, ha, hb, rise, st) in enumerate(tongues):
        drift = 1.0 * np.sin(ph) * (1 if i % 2 else -1)
        x = (V.XA - cx) * V.s - drift
        u = x / (ha * V.s * (1 - 0.2 * thin))
        base = V.row(cy + rise * (V.XA - cx))
        lump = vn((XX - drift) / 3.2, 0 * XX + 3 * i, 1.0, seed + i) - 0.5
        height = hb * V.s * (1 - 0.3 * thin) * np.clip(1 - u ** 2, 0, 1) ** 0.35 * (1 + 0.8 * lump)
        up = base - YY                          # rows above the tongue's floor
        under = 0.8 + 0.8 * (vn((XX - drift) / 2.2, 0 * XX + 5 * i, 1.0, seed + 20 + i) - 0.5)
        body = np.clip((height - up) / 2.2, 0, 1) * np.clip((up + under) / np.maximum(under, 0.5), 0, 1)
        holes = 0.7 * vn((XX - drift) / 4.0, YY / 2.0, 1.0, seed + 40 + i) + 0.3 * vn((XX - drift) / 1.6, YY / 1.3, 1.0, seed + 60 + i)
        body = body * np.clip((holes - 0.05 - 0.40 * thin) / 0.25, 0, 1)
        a = np.maximum(a, st * (1 - 0.35 * thin) * body)
    a = a * (1 - clear)
    return np.round(np.clip(a, 0, 1) * 0.9 * 6) / 6


def fog_colour(V, shade_line):
    """The fog's colour: cream gold where the low sun reaches it, lilac grey in the left hill's shadow, a little paler on its upper side."""
    sun = np.clip((V.XA - np.interp(V.YA, [p[1] for p in shade_line], [p[0] for p in shade_line])) / 4.0 + 0.5, 0, 1)
    step = 5.6 + 2.8 * sun + 0.5 * np.clip((44 - V.YA) / 6.0, 0, 1)
    return colours('ma_berkshires_fog', whole(step, 4))


# ---- the hawk, by the way it flies round its circle (R right, D toward us, L left, U away, and between), seen from a little above while it is below our eye: w dark wing and its fingered tips,
# W the wing's sunlit coverts, b back, h head, t the rufous tail, T its sunlit side. Above our eye the same drawings take the underside's inks (pale wings with a dark leading edge, pale tail).
HAWK = {
    'R': ['.....ww..',
          '....wWw..',
          '...wWW...',
          'tTbbbbh..',
          '.tWWWw...',
          '.ww......'],
    'DR': ['.......ww',
           '.....wWW.',
           '..tTWWW..',
           '..tbbWb..',
           '.wWWbbh..',
           'ww.......'],
    'D': ['..........w',
          'w...tT.wWWw',
          'wwWWbbWWW..',
          '..wWWbb....',
          '.....h.....'],
    'DL': ['ww.......',
           '.WWWw....',
           '..WWWTt..',
           '..bWbbt..',
           '..hbbWWw.',
           '.......ww'],
    'L': ['..ww.....',
          '..wWw....',
          '...WWw...',
          '..hbbbbTt',
          '...wWWWt.',
          '......ww.'],
    'UL': ['.......ww',
           '..h..wWW.',
           '..bbWWW..',
           '.wWbbTt..',
           'ww...t...'],
    'U': ['w..........',
          'wWW.h......',
          '..wWWbb.ww.',
          '....WWbbWWw',
          '......Tt...'],
    'UR': ['ww.......',
           '.WWw..h..',
           '..WWWbb..',
           '..tTbbWw.',
           '...t...ww'],
}
TURN = ('D', 'DL', 'L', 'UL', 'U', 'UR', 'R', 'DR')          # anticlockwise as seen, from the near side of its circle
ABOVE = {'w': ('ma_hawk', 1.0), 'W': ('ma_hawk', 3.4), 'b': ('ma_hawk', 2.0), 'h': ('ma_hawk', 3.0), 't': ('ma_hawk', 4.4), 'T': ('ma_hawk', 6.0)}
BELOW = {'w': ('ma_hawk', 1.4), 'W': ('ma_hawk', 8.4), 'b': ('ma_hawk', 7.4), 'h': ('ma_hawk', 4.0), 't': ('ma_hawk', 6.6), 'T': ('ma_hawk', 8.0)}
HAWK_LEGEND = ABOVE

# ---- the plan, in the art version's measures (the face sees it through View(False))

PLAN = dict(
    # the far ridge 13 km off, a broad summit right of the middle
    far=[(-30, 18), (0, 17.5), (10, 16.5), (20, 18), (30, 15), (38, 12.5), (44, 12), (50, 13), (58, 15.5), (64, 17), (95, 19)],
    # the hill that closes the valley's head behind the town, in haze; spurs ((x, row) top, (x, row) foot, half-width, height)
    back=dict(skyline=[(-20, 30), (6, 26), (16, 24.5), (26, 27), (36, 29), (46, 27), (56, 24), (66, 23), (90, 26)], foot=[(-20, 46), (90, 46)],
              spurs=[((16, 25), (12, 44), 5.0, 1.0), ((56, 24.5), (60, 44), 5.5, 1.0)]),
    # the left hill, turned from the sun, its spurs lit on their sunward flanks
    left=dict(skyline=[(-30, 18), (-8, 20), (2, 22), (10, 22.5), (16, 25), (22, 30), (28, 35), (33, 39.5), (36, 41.5)],
              foot=[(-30, 62), (0, 52), (12, 47), (24, 44), (36, 41.5)],
              spurs=[((2, 23), (10, 52), 5.0, 1.0), ((14, 24.5), (20, 47), 3.5, 0.8), ((24, 31), (30, 44), 3.0, 0.8)]),
    # the right hill, turned to the sun
    right=dict(skyline=[(30, 42), (38, 40), (43, 36), (48, 31), (54, 27), (60, 25), (66, 24.5), (80, 23), (100, 25)],
               foot=[(30, 42), (38, 40), (50, 43), (64, 46), (100, 52)],
               spurs=[((50, 29.5), (44, 42), 3.5, 0.9), ((62, 25), (57, 46), 5.0, 1.0), ((78, 23.5), (72, 50), 5.0, 1.0)]),
    # the slopes below the overlook, nearest, at the bottom corners
    near_left=dict(skyline=[(-30, 46), (0, 50.5), (6, 52), (12, 55), (18, 59), (23, 66)], foot=[(-30, 70), (40, 70)],
                   spurs=[((2, 53), (6, 66), 4.0, 1.0)]),
    near_right=dict(skyline=[(40, 66), (46, 60), (53, 56), (64, 54), (90, 50)], foot=[(40, 70), (100, 70)],
                    spurs=[((58, 57), (55, 66), 4.0, 1.0)]),
    floor_top=40,
    shadow=[(14, 39), (16, 46), (12, 56), (8, 64), (6, 80)],         # (x, row): west of it the left hill's shadow
    river=[(37, 46), (35, 48), (33, 50), (27, 54), (23, 58), (21, 64), (20, 70)],
    # fog tongues: (x, row, half-length, half-height, rise a column, strength)
    # fog tongues on the floor: (x, row, half-length, height, rise a column, strength)
    tongues=[(30, 49.5, 11, 3.0, 0.08, 0.8), (14, 55.0, 7, 2.5, -0.1, 0.6), (50, 52.0, 6, 2.5, 0.0, 0.6)],
    # how far the fog climbs each hill from its foot (art rows), and how thick it lies there
    fog_reach=dict(back=(9.0, 0.95), left=(9.0, 0.85), right=(8.0, 0.9)),
)

# where each version puts the town and the mill (screen x, foot row) and its sky
SITE = {
    True: dict(town=(17, 46), mill=(41, 46), sky=[(0, 2.6), (6, 3.2), (12, 4.4), (18, 6.0), (24, 6.8)], glow=(-4, 15, 18, 2.2)),
    False: dict(town=(21, 51), mill=(38, 51), sky=[(0, 3.0), (14, 3.3), (26, 4.2), (32, 5.6), (40, 6.8)], glow=(-5, 28, 14, 1.8)),
}


# ---- the hawk's thermal

VIS = 28                 # poses the hawk is in view, of the loop's 32
S0 = 14                  # frame 0 sits this far into its climb


def hawk_at(p, art):
    """The hawk's place, view and inks at pose p, or None while it is out of sight: it comes up out of the valley under the panel, circles once and a half on the thermal (a circle every 18
    poses, anticlockwise as seen), climbs about 2.7 rows a pose in the art (1.5 on the face), and leaves at the top (on the face, drifting right, over the right edge)."""
    s = (p + S0) % BEATS
    if s >= VIS:
        return None
    th = 2 * np.pi * s / 18.0 + 2.44
    if art:
        x, y, eye = 42 + 10 * np.cos(th), 70 - 2.7 * s + 2.5 * np.sin(th), 26
    else:
        x, y, eye = 30 + 1.4 * s + 9 * np.cos(th), 68 - 1.35 * s + 2.0 * np.sin(th), 37
    view = TURN[int(round(th / (np.pi / 4))) % 8]
    return int(round(x)), int(round(y)), view, (ABOVE if y > eye else BELOW)


def hawk(T, p, art):
    h = hawk_at(p, art)
    if h is None:
        return
    x, y, view, ink = h
    rows = HAWK[view]
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, ink)


# ---- painting

def back_layer(art):
    """Everything behind the fog, which never moves: sky, far ridge, the hill at the valley's head, the floor, the river, the town and mill, the two hills round them. Also the hills' hollows (where
    fog climbs) and the town's place (where it lies thinner)."""
    V = View(art)
    S = SITE[art]
    T = Tones()
    sky(T, S['sky'], S['glow'])
    ridge_haze(T, V, PLAN['far'], 5.0, 0.6)
    b = PLAN['back']
    on, _, kind, L = hill(T, V, b['skyline'], b['foot'], b['spurs'], bias=0.2, seed=51, grain=0.9)
    layers = [(on, np.minimum(V.top(b['foot']), V.row(PLAN['floor_top']) + 1.0)) + PLAN['fog_reach']['back']]
    # the back hills sit in haze: their woods go onto the haze ramp, keeping their light and a trace of their drifts
    T.put(on, 'ma_berkshires_haze', whole(3.4 + 0.9 * L + 0.7 * (kind - 1), 4))
    flo, _ = floor(T, V, PLAN['floor_top'], PLAN['shadow'])
    river(T, V, PLAN['river'], 1.2, 0.16)
    for name, bias, seed in (('left', -0.45, 61), ('right', 0.45, 71)):
        h = PLAN[name]
        on, _, _, _ = hill(T, V, h['skyline'], h['foot'], h['spurs'], bias=bias, seed=seed)
        layers = [(lay & ~on, foot) + tuple(rest) for lay, foot, *rest in layers]
        layers.append((on, V.top(h['foot'])) + PLAN['fog_reach'][name])
    # the town and the mill stand on the floor in front of the hills' feet
    tx, tf = S['town']
    T.sprite(TOWN[art], tx, tf, TOWN_LEGEND)
    mx, mf = S['mill']
    T.sprite(MILL[art], mx, mf, TOWN_LEGEND)
    # the town stands clear of the fog, its edges a little veiled
    clear = np.zeros((N, N))
    for x0, f, rows in ((tx, tf, TOWN[art]), (mx, mf, MILL[art])):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.' and 0 <= f - len(rows) + 1 + j < N and 0 <= x0 + i < N:
                    clear[f - len(rows) + 1 + j, x0 + i] = 1.0
    clear = np.maximum(clear, 0.5 * np.maximum.reduce([np.roll(clear, s, a) for s in (-1, 1) for a in (0, 1)]))
    spill = flo & ~np.logical_or.reduce([lay for lay, *_ in layers])
    return V, T, layers, clear, spill


def front_layer(art):
    """The slopes below the overlook, nearest of all, over the fog."""
    V = View(art)
    T = Tones()
    for name, bias, seed in (('near_left', -0.6, 81), ('near_right', 0.2, 91)):
        h = PLAN[name]
        hill(T, V, h['skyline'], h['foot'], h['spurs'], bias=bias, seed=seed, grain=1.5, pine=-1.0)
    return T


_STILL = {}


def still(art):
    if art not in _STILL:
        V, T, layers, clear, spill = back_layer(art)
        uncross(T)
        im = np.zeros((N, N, 3))
        T.lay(im)
        F = front_layer(art)
        uncross(F)
        front = np.zeros((N, N, 3))
        F.lay(front)
        _STILL[art] = (V, im, layers, clear, spill, F.step >= 0, front, fog_colour(V, PLAN['shadow']))
    return _STILL[art]


def frame_at(p, art):
    V, back, layers, clear, spill, near, front, fogc = still(art)
    a = fog_alpha(V, p, layers, PLAN['tongues'], clear, spill)[..., None]
    im = back * (1 - a) + fogc * a
    im[near] = front[near]
    H = Tones()
    hawk(H, p, art)
    bird = np.zeros((N, N, 3))
    H.lay(bird)
    on = H.step >= 0
    im[on] = bird[on]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_berkshires_sky', i / 10))) for t in TEXT for i in range(30, 101)) >= 4.55
    skies = {'berkshires morning': [(y, pk.shade('ma_berkshires_sky', s)) for y, s in SITE[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
