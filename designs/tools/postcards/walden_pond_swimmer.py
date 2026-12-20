"""walden-pond-swimmer: The Pond; a lone swimmer crosses a still green pond ringed with gold oaks in Concord, steam on the water, a small cabin among the trees; Massachusetts, on a 64x64 LED panel.

The picture. A cold late-October morning at Walden Pond, seen from the wooded bank a little above the water. The low sun stands behind us on the right, so the far shore is lit full on: a ring of
oaks gone gold, a few red oaks gone russet among them and far russet woods behind, their trunks showing in the shade along the stony shore. The side shores curve in toward
us, their oaks taller and nearer, so the pond lies in a bowl of trees. On the right-hand shore, up the bank among the trees, stands a small plain one-room wooden cabin with a shingled roof and a
brick chimney at one end, one door and one window. The pond is still and green; the gold of the oaks and the dark of the shady shore lie mirrored in it, darker and greener toward us, where the water's
own green shows. The water is warmer than the air, so steam lies on it in ragged, slow wisps. A lone swimmer in a red cap and a dark wetsuit crosses the pond from left to right at a steady crawl: the
near arm comes out behind, swings over with a high elbow and reaches in ahead of the cap, then the far arm; a little white water at the kick, and a V wake that spreads behind and fades.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The swimmer crosses at 3 px a pose on a lap of 96 columns, so a few poses are quiet while it is out of sight and only
its wake lingers; four whole stroke cycles of eight poses a loop. The steam wisps thicken and thin in turn, each over the whole loop, drifting a few pixels with the air; the trees and the cabin are
still. Frame 0: the swimmer in the middle of the pond, its near arm high over the water, the wake spread behind it.

The face. The sky holds the clock; the far shore's trees stay below row 26 in the middle and the near oaks of the side shores rise only in the side columns; everything that moves is below row 33.

Scale (a swimmer's head 0.25 m, an arm 0.65 m, the feet 1.7 m behind the head; the cabin 4.6 m long, 3 m deep, its walls 2.4 m and its ridge 4.2 m high; an oak 16-21 m, a white pine 22-27 m).
One pinhole camera per version, looking level from the water's edge. Art: f = 110 px a metre at 1 m, the eye 1.6 m over the water, the horizon on row 27; the swimmer 11 m away (10 px a metre:
the head 3 px by 2 rows, the arm 6-7 px, the kick 16-17 px behind the head), the far shore 88-96 m away (1.1-1.25 px a metre: an oak is 18-24 rows), the cabin 72 m away (1.5 px a metre: 7 px
long and 2 px of gable end, its walls 4 rows, its ridge 7 rows up). Face: f = 88, the eye 1.0 m up, horizon on row 36; the swimmer 8.8 m away (the same 10 px a metre and the same drawings),
the far shore 96-130 m away (0.7-0.9 px a metre), the cabin 62 m away (1.4 px a metre).

Ramps: the series' ma_* from the opener (salem_halloween_street.py on massachusetts-a), and three of this design's own: ma_walden_gold (the oaks' gold mirrored in green water), ma_walden_sky_water
(the sky mirrored in green water) and ma_walden_steam (steam, lilac grey in shade to warm pearl in the sun). Helpers: `sky`, `Shore` (the shore's distance by column, and its waterline), `oak`
(a ragged canopy of lit billows over a dark body, with a trunk and a fork), `pine` (a white pine of uneven flat tiers; in the code, not in this picture), `cabin` (a one-room cabin from its measures), `bank` (the shady
understory and the stony waterline), `mirror` (the water: each column's picture mirrored about its own waterline, on the water's ramps, greener toward us), `wake` (a V that spreads and fades
behind the swimmer), `steam` (ragged wisps lying on the water, each thickening and thinning once a loop), `swimmer` (hand-drawn stroke poses)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'walden-pond-swimmer'
FRAMES, SPEED = 48, 200
META = {"title": "The Pond", "category": "nature",
        "description": "A lone swimmer crosses a still green pond in Concord on a cold October morning, steam lying on the water and a V wake spreading behind; gold oaks ring the shore, mirrored "
                       "in the pond, and a small cabin stands among the trees. #massachusetts #autumn #pixelart"}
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
    # the oaks' gold mirrored in green water: deep green (0-1), olive (2-4), gold (5-7), pale gold (8-10)
    'ma_walden_gold': pk.make_ramp(['#101C16', '#26361E', '#4C5226', '#887430', '#BC9A42', '#E6C67A']),
    # the sky mirrored in green water: deep green (0-2), green grey (3-5), pale blue green (6-10)
    'ma_walden_sky_water': pk.make_ramp(['#0C1A16', '#183028', '#2C4A42', '#4C6E68', '#82A2A0', '#C4D8D4']),
    # steam on the water: lilac grey in shade (0-3), pearl (4-7), warm pearl in the sun (8-10)
    'ma_walden_steam': pk.make_ramp(['#5A5A72', '#827E94', '#A8A4B2', '#C8C2C6', '#E6DCD4', '#FBF3E8']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh',
        'ma_walden_gold', 'ma_walden_sky_water', 'ma_walden_steam')   # quarter steps; the others in half steps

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



# ---- the view

class View:
    """One version's camera and pond: f px a metre at 1 m, the horizon on row `horizon`, the eye `eye` m over the water; shore: (column, distance in m) points round the pond."""

    def __init__(self, f, horizon, eye, shore):
        self.cam = Camera(f, horizon, eye)
        self.f, self.h, self.eye = f, horizon, eye
        self.shore = shore

    def dist(self, x):
        """The distance of the shore seen at column x."""
        return np.interp(x, [p[0] for p in self.shore], [p[1] for p in self.shore])

    def wl(self, x):
        """The waterline's row at column x."""
        return self.cam.row(0.0, self.dist(x))

    def per(self, z):
        return self.f / z

    def water_row(self, z):
        return self.cam.row(0.0, z)


def blob(cx, cy, rx, ry, rough, seed, grain=1.6):
    """An ellipse whose edge is roughened by smooth noise: ragged, never a clean ball."""
    d = np.sqrt(((XX - cx) / max(rx, 0.5)) ** 2 + ((YY - cy) / max(ry, 0.5)) ** 2)
    return d < 1.0 + rough * (vn(XX, YY, grain, seed) - 0.5) * 2


def oak(T, cx, base, per, height, width, low, seed, ramp='ma_oak', lift=0.0, lean=0.0, trunk=True):
    """An oak standing on row `base` at `per` px a metre: a ragged canopy from `low` m up to `height` m, `width` m across, as a dark body under 8-14 overlapping billows lit from the sun
    behind us on the right, its trunk showing below the canopy with a fork into it. ramp: ma_oak (gold), ma_russet (a red oak) or ma_maple."""
    rng = np.random.RandomState(seed)
    top, bot = base - height * per, base - low * per
    cy, ry, rx = (top + bot) / 2, max(1.0, (bot - top) / 2), max(1.0, width * per / 2)
    tk = 1 if per < 2.4 else 2
    bark = 3.2 + 1.6 * rng.uniform()
    if trunk and (per > 1.4 or rng.uniform() < 0.6):
        rows = np.arange(int(np.floor(bot - 0.25 * ry)), int(np.ceil(base)) + 1)
        for y in rows:
            x = int(round(cx + lean * (base - y)))
            T.put(box(x, y, x + tk - 1, y), 'ma_wood', 2.0 if y < bot else bark)
            if tk == 2:
                T.dot(x, y, 'ma_wood', 2.4)                                # the trunk's shaded left side
        # a fork: two limbs from the trunk's top into the canopy, at a slant (never level)
        fx, fy = int(round(cx + lean * (base - bot))), int(round(bot))
        for s, dxs in ((-1, 1), (1, 1)):
            for k in range(1, int(1 + 0.45 * ry)):
                T.dot(fx + s * dxs * k * (0.6 + 0.2 * (s > 0)), fy - k, 'ma_wood', 1.6)
    body = blob(cx, cy, rx, ry, 0.22, seed, 1.2 + 0.4 * per)
    T.put(body, ramp, whole(1.6 + lift + 0.5 * vn(XX, YY, 1.0, seed + 1), 2))
    nb = int(8 + 6 * min(1.0, rx * ry / 60.0))
    spots = []
    for i in range(nb):
        a = rng.uniform(0, 2 * np.pi)
        rr = np.sqrt(rng.uniform(0.0, 1.0))
        bx, by = cx + 0.72 * rr * rx * np.cos(a), cy + 0.72 * rr * ry * np.sin(a) - 0.12 * ry
        r = rng.uniform(0.30, 0.46) * min(rx, ry) + 0.5
        spots.append((by, bx, r, i))
    for by, bx, r, i in sorted(spots, reverse=True):                      # lower billows first, the upper ones over them
        on = blob(bx, by, r, r * 0.9, 0.28, seed + 7 * i + 3, 1.0)
        nx, ny = (XX - bx) / r, (YY - by) / r
        light = np.clip(0.62 + 0.30 * nx - 0.42 * ny, 0, 1) * np.clip(1.25 - 0.55 * np.hypot(nx, ny), 0, 1)
        grain = 0.9 * (vn(XX, YY, 0.9, seed + 11 * i) - 0.5)
        T.put(on, ramp, whole(2.6 + lift + 5.0 * light + grain, 2))
    return body


def pine(T, cx, base, per, height, width, seed, lift=0.0):
    """A white pine: a dark straight trunk to its tip and five or six flat, uneven tiers held out to one side or the other, gaps between them; lit along their tops (never a Christmas tree)."""
    rng = np.random.RandomState(seed)
    top = base - height * per
    for y in range(int(np.floor(top + 1)), int(np.ceil(base)) + 1):
        T.dot(cx, y, 'ma_wood', 1.4)
    tiers = rng.randint(5, 7)
    hs = np.linspace(0.42, 0.96, tiers) + rng.uniform(-0.03, 0.03, tiers)
    for j, hh in enumerate(hs):
        y = base - hh * height * per
        w = width * per * (0.55 - 0.32 * (hh - 0.42) / 0.54) * rng.uniform(0.75, 1.2)
        side = rng.uniform(-0.45, 0.45) * w
        th = max(1.0, per * rng.uniform(1.6, 2.4))
        on = blob(cx + side, y, w, th, 0.35, seed + 5 * j, 1.0) & (YY <= y + th * 0.6)
        T.put(on, 'ma_pine', whole(1.4 + lift + 0.8 * (vn(XX, YY, 1.0, seed + j) - 0.3), 2))
        T.put(on & ~np.roll(on, 1, 0), 'ma_pine', 3.4 + lift)              # the tier's lit top edge
    T.dot(cx, top, 'ma_pine', 3.0 + lift)


def cabin(T, x0, base, per):
    """A plain one-room wooden cabin (4.6 m long, 3 m deep, walls 2.4 m, ridge 4.2 m) at `per` px a metre, seen a little from its left: the shaded gable end, the long side lit, a shingled roof
    plane up to a level ridge, a brick chimney at the right end of the ridge; one door and one window, unequal and apart. Returns its mask."""
    L, D = int(round(4.6 * per)), max(2, int(round(3.0 * per * 0.55)))
    eave, ridge = int(round(base - 2.4 * per)), int(round(base - 4.2 * per))
    end = box(x0, eave + 1, x0 + D - 1, base)
    mid = x0 + (D - 1) / 2.0
    gable = (XX >= x0) & (XX <= x0 + D - 1) & (YY <= eave) & (YY >= ridge + np.abs(XX - mid) * (eave - ridge) / max(1.0, D / 2.0) - 0.4)
    side = box(x0 + D, eave + 1, x0 + D + L - 1, base)
    roof = (XX >= x0 + D) & (XX <= x0 + D + L - 1) & (YY >= ridge) & (YY <= eave) & (XX >= mid + 1 + (YY - ridge) * 0.0)
    T.put(end | gable, 'ma_wood', 5.6)
    T.put(gable & (YY <= ridge + 1), 'ma_wood', 5.0)
    T.put(side, 'ma_wood', whole(8.2 - 0.4 * (YY % 2 == 0) - 0.4 * (vn(XX, YY, 1.0, 5) > 0.6), 2))
    T.put(roof, 'ma_shingle', whole(3.0 + 1.0 * (YY - ridge) / max(1, eave - ridge), 2))
    T.put(roof & (YY == ridge), 'ma_shingle', 5.6)
    T.put(box(x0 + D, eave + 1, x0 + D + L - 1, eave + 1), 'ma_wood', 6.0)   # the eave's shadow on the wall
    T.put(box(x0 - 1, base + 1, x0 + D + L, base + 1), 'ma_wood', 1.2)       # the sill on the ground
    # the door, toward the left of the long side, and one window toward the right
    dx = x0 + D + max(1, L // 4)
    T.put(box(dx, base - max(2, int(round(2.0 * per))) + 1, dx, base), 'ma_wood', 1.0)
    wx = x0 + D + L - max(2, int(round(1.3 * per)))
    wy = eave + 2
    T.put(box(wx, wy, wx, wy + max(0, int(round(0.7 * per)) - 1)), 'ma_slate', 1.0)
    T.dot(wx, wy, 'ma_day', 6.0)                                           # the sky's glint on the pane
    # the chimney at the ridge's right end
    cw = 1 if per < 2.2 else 2
    cx = x0 + D + L - 1 - cw
    T.put(box(cx, ridge - max(2, int(round(1.2 * per))), cx + cw - 1, ridge), 'ma_brick', 3.0)
    T.dot(cx + cw - 1, ridge - max(2, int(round(1.2 * per))), 'ma_brick', 4.4)
    return end | gable | side | roof


def grove(V, x_from, x_to, seed, far_back=18.0, cabin_at=None, ceiling=None):
    """The trees round the pond from column x_from to x_to: each a (distance, kind, column, measures) placed along the shore, a few rows deep up the bank, farthest first. Hand-set kinds come
    from a fixed sequence, so every run gives the same grove."""
    rng = np.random.RandomState(seed)
    out = []
    for row_back in (2, 1, 0):
        x = x_from + rng.uniform(0, 3)
        while x < x_to:
            back = row_back * far_back / 2 + rng.uniform(0, 4)
            z = V.dist(x) + back
            per = V.per(z)
            r = rng.uniform()
            if cabin_at and abs(x - cabin_at[0]) < cabin_at[1] and row_back == 0:
                x += 2
                continue
            if r < 0.22:
                kind, h, w = 'pine', rng.uniform(22, 27), rng.uniform(7, 9)
            elif r < 0.33:
                kind, h, w = 'russet', rng.uniform(15, 19), rng.uniform(10, 13)
            elif r < 0.39 and row_back == 0 and not 10 < x < 54:
                kind, h, w = 'maple', rng.uniform(12, 15), rng.uniform(8, 10)
            else:
                kind, h, w = 'oak', rng.uniform(16, 21), rng.uniform(11, 15)
            low, lean, sd, ground = rng.uniform(3.5, 7.0), rng.uniform(-0.16, 0.16), int(rng.randint(1, 9999)), 0.5 + 0.3 * back
            if ceiling:
                room = (V.cam.row(ground, z) - curve(ceiling, x)) / per
                if h > room * 0.8:
                    kind = 'oak' if kind == 'pine' else kind
                    h = max(5.0 + 4.0 * (sd * 0.618 % 1.0), room * rng.uniform(0.62, 1.0))      # unlike heights, not all at one floor
                    w = min(w, 0.85 * h)
            out.append((z, kind, x, h, w, low, lean, sd, ground))
            x += max(2.0, w * per * rng.uniform(0.45, 0.7))
    out.sort(key=lambda t: (-t[0], t[2]))
    return out


def woods(T, V, trees, hill):
    """The far rim's woods first (a hazed canopy so no sky shows low between the crowns), then each tree, farthest first."""
    xs = np.arange(N, dtype=float)
    floor_row = curve(hill, xs)
    on = (YY >= floor_row[None, :] + 2.0) & (YY <= V.wl(XX))
    T.put(on, 'ma_russet', whole(2.2 + 0.4 * (vn(XX, YY, 2.0, 64) - 0.5), 2))
    # far crowns: two tiers of rounded crowns of unlike sizes along the rim, the lower tier in front, each shaded as a ball lit from the upper right (no flat tops, no square notches)
    rng = np.random.RandomState(61)
    for tier in (0, 1):
        x = -5.0 + 2.0 * tier
        while x < N + 5:
            rx = rng.uniform(2.6, 5.0)
            ry = rx * rng.uniform(0.75, 1.05)
            cx, cy, sd = x, curve(hill, x) + 0.5 * ry + 3.0 * tier + rng.uniform(0.0, 1.5), int(rng.randint(1, 999))
            nx, ny = (XX + 0.5 - cx) / rx, (YY + 0.5 - cy) / ry
            r2 = nx ** 2 + ny ** 2
            dome = (r2 < 1.0 + 0.18 * (vn(XX, YY, 1.1, sd) - 0.5)) & (YY <= V.wl(XX))
            nz = np.sqrt(np.clip(1 - r2, 0, 1))
            lam = np.clip(0.42 * nx - 0.5 * ny + 0.75 * nz, 0, 1)
            T.put(dome, 'ma_russet', whole(1.8 + 3.6 * lam + 0.5 * (vn(XX, YY, 1.0, sd + 1) - 0.5), 2))
            x += rng.uniform(3.2, 5.8)
    low = on & (YY > V.wl(XX) - 5)
    T.put(low, 'ma_pine', whole(1.4 + 0.8 * (vn(XX, YY, 1.4, 66) > 0.6), 2))   # the shade under the woods, a few sunlit gaps
    for z, kind, x, h, w, low, lean, seed, ground in trees:
        per = V.per(z)
        base = V.cam.row(ground, z)
        if kind == 'pine':
            pine(T, int(round(x)), base, per, h, w, seed)
        else:
            ramp = {'oak': 'ma_oak', 'russet': 'ma_russet', 'maple': 'ma_maple'}[kind]
            oak(T, x, base, per, h, w, low, seed, ramp=ramp, lift={'oak': 0.0, 'russet': 0.6, 'maple': -0.2}[kind], lean=lean)


def bank(T, V, seed=71):
    """The shore under the trees: the shady understory over a stony waterline, pale stones in the sun with gaps (one row far off, two near)."""
    wl = V.wl(XX)
    under = (YY > wl - 2.5) & (YY < np.round(wl)) & ~T.isa('ma_wood')
    T.lift(under, -0.6)
    shore = YY == np.round(wl)
    stones = vn(XX, 0 * YY, 1.3, seed)
    T.put(shore & (stones > 0.38), 'ma_granite', whole(3.6 + 1.6 * (stones > 0.62), 2))
    T.put(shore & (stones <= 0.38), 'ma_pine', 1.0)


# what each material turns into, mirrored in the green water: (ramp, scale, offset) on its step
MIRROR = {
    'ma_oak': ('ma_walden_gold', 1.0, 1.3), 'ma_russet': ('ma_walden_gold', 0.85, 1.0), 'ma_maple': ('ma_maple', 0.8, -0.8),
    'ma_pine': ('ma_pond', 0.8, -0.1), 'ma_wood': ('ma_pond', 0.7, 0.2), 'ma_day': ('ma_walden_sky_water', 0.8, -0.5),
    'ma_granite': ('ma_walden_gold', 0.6, 0.6), 'ma_slate': ('ma_pond', 0.7, 0.8), 'ma_shingle': ('ma_pond', 0.7, 0.8), 'ma_brick': ('ma_maple', 0.6, 0.0),
}


def mirror(T, V, sky_top, seed=81):
    """The pond: every column's picture mirrored about its own waterline onto the water's ramps, then darker and greener toward us, where the eye looks down into the water; above the panel's top
    edge the mirror shows deeper sky. Rows are mirrored in pairs, a few pairs slipped by a pixel, so the mirror is still but not a print."""
    wl = np.round(V.wl(XX))
    water = YY > wl
    slip = np.round(1.0 * (vn(0 * XX, YY // 2, 3.0, seed) - 0.5)).astype(int)
    ym = (2 * wl - YY).astype(int)
    xs = np.clip(XX.astype(int) + slip, 0, N - 1)
    t = np.clip((YY - wl) / np.maximum(1.0, N - wl), 0, 1)
    src_name = np.where(ym >= 0, T.name[np.clip(ym, 0, N - 1), xs], -1)
    src_step = np.where(ym >= 0, T.step[np.clip(ym, 0, N - 1), xs], sky_top + 0.05 * ym)
    W = T.copy()
    deep = 1.2 * np.clip((t - 0.4) / 0.6, 0, 1)
    for i, name in enumerate(list(T.names)):
        ramp, a, b = MIRROR.get(name, ('ma_pond', 0.7, 0.0))
        on = water & (src_name == i)
        W.put(on, ramp, whole(np.clip(a * src_step + b - deep, 0.3, 10), 4 if ramp in FINE else 2))
    on = water & (src_name < 0)
    W.put(on, 'ma_walden_sky_water', whole(np.clip(0.8 * src_step - 0.8 - deep, 0.3, 10), 4))
    return W, water


# ---- the swimmer, crawling to the right at 10 px a metre, drawn round its head: (column, row) from the back of the head and from its waterline (row 0)
# r the cap, R its lit front, f the face, h a hand (lit skin), k the wetsuit's arm, K its lit top, b the wet back breaking the surface, B its lit top, a the far arm (in shadow), g its hand,
# d the near arm pulling under the water (darkens the water), w foam, W bright foam
BODY = {(0, -2): 'r', (1, -2): 'R', (0, -1): 'r', (1, -1): 'R', (2, -1): 'f',
        (-1, -1): 'B', (-2, -1): 'B', (-1, 0): 'b', (-2, 0): 'b', (-3, 0): 'b', (-4, 0): 'B', (3, 0): 'W', (3, 1): 'w', (2, 0): 'w'}
ARMS = [
    # 0: the near arm comes out behind, elbow first, the hand trailing with a drip of foam
    dict(K=[(-3, -2), (-4, -2), (-6, -3), (-7, -3)], k=[(-4, -1), (-5, -2), (-8, -2)], h=[(-9, -1)], w=[(-9, 0)]),
    # 1: the elbow high over the shoulder, the forearm hanging
    dict(K=[(-2, -3), (-3, -4), (-4, -4)], k=[(-2, -2), (-3, -2), (-3, -3), (-5, -3), (-5, -2)], h=[(-6, -1)]),
    # 2: the arm swings forward over the cap
    dict(K=[(-1, -3), (0, -4), (1, -4), (2, -4)], k=[(-2, -2), (-1, -2), (3, -3)], h=[(4, -2)]),
    # 3: the arm reaches in ahead of the cap, a splash where the hand enters
    dict(K=[(0, -3), (1, -3), (2, -3), (3, -3)], k=[(-1, -2), (4, -2)], h=[(5, -1)], W=[(5, 0), (6, -1)], w=[(4, 0), (6, 0), (5, 1)]),
    # 4: the near arm pulls under the water; the far arm comes out behind
    dict(a=[(-4, -2), (-5, -2), (-6, -3)], g=[(-7, -2)], d=[(3, 1), (4, 1), (5, 1)]),
    # 5: the far arm's elbow high behind the cap
    dict(a=[(-2, -3), (-3, -4), (-4, -3), (-4, -2)], g=[(-5, -1)], d=[(1, 1), (2, 1), (3, 1)]),
    # 6: the far arm swings over
    dict(a=[(-1, -3), (0, -4), (1, -4), (2, -4), (3, -3)], g=[(4, -2)], d=[(-1, 1), (0, 1)]),
    # 7: the far arm reaches in, a small splash
    dict(a=[(2, -3), (3, -3), (4, -2)], g=[(5, -1)], w=[(5, 0), (6, 0)], d=[(-3, 1), (-2, 1)]),
]
KICK = [((-16, 0, 'w'),), ((-15, 0, 'w'), (-16, -1, 'w')), ((-17, 0, 'w'),), ((-15, -1, 'w'), (-16, 0, 'w'))]
SKIN = 3.2


def swimmer_ink():
    return {'r': ('ma_cloth_red', 5.4), 'R': ('ma_cloth_red', 7.0), 'f': ('ma_skin', SKIN + 1.4), 'h': ('ma_skin', SKIN + 1.8), 'g': ('ma_skin', SKIN + 0.4),
            'k': ('ma_steel', 1.0), 'K': ('ma_steel', 4.6), 'b': ('ma_steel', 1.4), 'B': ('ma_steel', 5.0), 'a': ('ma_steel', 0.8),
            'w': ('ma_foam', 5.6), 'W': ('ma_foam', 7.6)}


LAP, SPEED_PX = 96, 3                             # columns a lap, px a pose: 32 poses a loop


def head_at(p, x0):
    return (x0 + SPEED_PX * p + 16) % LAP - 16


def swimmer(T, p, x0, row):
    """The swimmer at pose p, the back of its head on column head_at(p): the stroke cycles every 8 poses, the kick's white water every 2. Returns the mask of the near arm's dark shape under the
    water (d), which darkens the water instead of covering it."""
    x = head_at(p, x0)
    ink = swimmer_ink()
    under = np.zeros((N, N), bool)
    parts = dict(BODY)
    for ch, pts in ARMS[(p + 1) % 8].items():
        for q in pts:
            parts[q] = ch
    for dx, dy, ch in KICK[(p // 2) % 4]:
        parts[(dx, dy)] = ch
    for (dx, dy), ch in sorted(parts.items()):
        X, Y = x + dx, row + dy
        if ch == 'd':
            if 0 <= X < N and 0 <= Y < N:
                under[Y, X] = True
        else:
            T.dot(X, Y, *ink[ch])
    return under


def wake(im, V, p, x0, row, z):
    """A soft V fanning out from the swimmer's head, in its own frame so it travels with it: two pale crest lines (the sky in the water) that spread with the distance behind (a half-angle of
    about 30 degrees seen in perspective, the near arm a little wider) and fade, each laid smoothly across the two rows it falls between, a fainter trough just outside. Drawn for this lap's
    swimmer and the last one's, which has left on the right."""
    per = V.per(z)
    rpm = V.eye * V.f / z ** 2                    # rows per metre toward or away from us, at the swimmer
    pale, dark = np.array(rgb('#C2D8D0')), np.array(rgb('#16241C'))
    for xh in (head_at(p, x0), head_at(p, x0) + LAP):
        for d in range(0, 62):
            x = xh + 2 - d
            if not 0 <= x < N:
                continue
            spread = (d / per) * 0.8
            s = np.exp(-d / 20.0) * min(1.0, 0.35 + d / 6.0)
            for side, k in ((1, 1.0), (-1, 0.8)):
                yf = row + 0.3 + side * spread * rpm * k
                y0 = int(np.floor(yf))
                fr = yf - y0
                for y, wgt in ((y0, 1 - fr), (y0 + 1, fr)):
                    if 0 <= y < N:
                        a = 0.9 * s * wgt
                        im[y, x] = im[y, x] * (1 - a) + pale * a
                yo = int(round(yf + side * 1.2))
                if 0 <= yo < N and d > 4:
                    a = 0.35 * s
                    im[yo, x] = im[yo, x] * (1 - a) + dark * a


def steam(im, V, p, wisps):
    """Steam lying on the water in ragged wisps, each at its own distance: three or four long low strands whose tops are torn by noise that travels with the wisp, thickening and thinning
    once a loop and drifting a few px with the air; warm pearl where the sun reaches the top, lilac grey low down. wisps: (distance m, middle column, half-length px, height m, drift px, phase,
    strength)."""
    acc = np.zeros((N, N))
    lit = np.zeros((N, N))
    for i, (z, xm, half, hm, drift, phase, amt) in enumerate(wisps):
        rng = np.random.RandomState(200 + i)
        ph = (p / BEATS + phase) % 1.0
        life = np.sin(np.pi * ph) ** 2
        x = xm + drift * (ph - 0.5)
        base = V.water_row(z) + 0.5
        hh = max(1.4, hm * V.per(z))
        dens = np.zeros((N, N))
        for k in range(rng.randint(3, 5)):
            sx = x + rng.uniform(-0.45, 0.45) * half
            sl = half * rng.uniform(0.45, 0.85)
            sy = base - hh * rng.uniform(0.35, 0.75)
            th = max(0.7, hh * rng.uniform(0.25, 0.45))
            lx = XX - sx
            torn = vn(lx / 2.2, 0 * YY + k, 1.0, 300 + 7 * i + k) - 0.5
            yc = sy + 1.6 * th * torn
            u = lx / sl
            d = np.exp(-u ** 4) * np.exp(-((YY - yc) / th) ** 2) * (0.75 + 0.5 * (vn(lx / 5.0, YY / 3.0, 1.0, 400 + i) - 0.5))
            dens = np.maximum(dens, d)
        v = np.clip((base - YY) / hh, 0, 1)
        a = np.clip(amt * life * dens * np.clip((base - YY) / (0.45 * hh), 0, 1), 0, 0.7)        # thinnest at the water
        lit = np.where(a > acc, v, lit)
        acc = 1 - (1 - acc) * (1 - a)
    a = np.round(acc * 8) / 8
    c = colours('ma_walden_steam', whole(5.5 + 4.5 * lit, 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


# ---- the plan of each version

PLAN = {
    True: dict(
        view=(110.0, 27, 1.6, [(-8, 36), (4, 58), (14, 88), (26, 96), (40, 94), (50, 70), (58, 52), (72, 34)]),
        sky=[(0, 5.0), (6, 5.6), (14, 6.6), (24, 7.4)],
        hill=[(-4, 4), (10, 9), (22, 11), (34, 10), (46, 12), (58, 8), (68, 4)],
        grove=(-8, 72, 7),
        ceiling=[(-8, -20), (4, -6), (14, 10), (24, 13), (40, 13), (50, 10), (58, -6), (72, -20)],
        cabin=(50, 72.0, 2.2),          # column of its left end, distance, its ground's height up the bank (m)
        swim=(38, 11.0),                # the head's column at pose 0, the swimmer's distance
        wisps=[(84, 5, 7, 2.4, 5, 0.00, 0.95), (82, 25, 5, 1.8, 4, 0.50, 0.9), (79, 46, 8, 2.8, 5, 0.25, 0.95), (77, 61, 5, 2.0, 4, 0.75, 0.85),
               (46, 14, 9, 1.4, 6, 0.40, 0.6), (32, 36, 11, 1.0, 7, 0.10, 0.55), (22, 56, 8, 0.8, 6, 0.65, 0.5), (15, 22, 10, 0.6, 7, 0.90, 0.45),
               (12, 48, 7, 0.5, 6, 0.30, 0.45)],
    ),
    False: dict(
        view=(88.0, 36, 1.0, [(-8, 26), (4, 44), (14, 96), (26, 128), (40, 130), (50, 80), (56, 52), (64, 36), (72, 28)]),
        sky=[(0, 5.0), (12, 5.4), (26, 6.4), (38, 7.4)],
        hill=[(-4, 20), (10, 28), (22, 30), (34, 29), (46, 30), (58, 24), (68, 18)],
        grove=(-8, 72, 9),
        ceiling=[(-8, -20), (6, -10), (12, 24), (16, 27), (48, 27), (52, 24), (58, -10), (72, -20)],
        cabin=(53, 62.0, 1.8),
        swim=(36, 8.8),
        wisps=[(94, 5, 7, 2.8, 5, 0.00, 0.95), (92, 25, 5, 2.2, 4, 0.50, 0.9), (88, 46, 8, 3.2, 5, 0.25, 0.95), (86, 61, 5, 2.4, 4, 0.75, 0.85),
               (40, 14, 9, 1.4, 6, 0.40, 0.6), (24, 36, 11, 1.0, 7, 0.10, 0.55), (16, 56, 8, 0.8, 6, 0.65, 0.5), (11, 22, 10, 0.6, 7, 0.90, 0.45)],
    ),
}


def still(art):
    """Everything that does not move: the sky, the woods, the cabin, the bank and the mirror."""
    P = PLAN[art]
    V = View(*P['view'])
    T = Tones()
    sky(T, P['sky'], ramp='ma_day')
    cx, cz, cg = P['cabin']
    trees = grove(V, *P['grove'], cabin_at=(cx + 5, 7), ceiling=P['ceiling'])
    woods(T, V, [t for t in trees if t[0] > cz], P['hill'])
    cabin(T, cx, V.cam.row(cg, cz), V.per(cz))
    cper, cbase = V.per(cz), V.cam.row(cg, cz)
    c0, c1, ctop = cx - 1, cx + int(round(4.6 * cper)) + int(round(3.0 * cper * 0.55)) + 1, cbase - 6.0 * cper
    for z, kind, x, h, w, low, lean, seed, ground in [t for t in trees if t[0] <= cz]:
        per = V.per(z)
        base = V.cam.row(ground, z)
        reach = 0.6 * w * per
        if c0 - 1 <= x <= c1 + 1 or (base - low * per + 2 > ctop and x + reach > c0 and x - reach < c1):
            continue                               # nothing nearer stands in front of the cabin: it stands in a small clearing
        if kind == 'pine':
            pine(T, int(round(x)), base, per, h, w, seed)
        else:
            ramp = {'oak': 'ma_oak', 'russet': 'ma_russet', 'maple': 'ma_maple'}[kind]
            oak(T, x, base, per, h, w, low, seed, ramp=ramp, lift={'oak': 0.0, 'russet': 0.6, 'maple': -0.2}[kind], lean=lean)
    bank(T, V)
    T.put(YY > np.round(V.wl(XX)), 'ma_pond', 2.0)
    W, water = mirror(T, V, P['sky'][0][1])
    uncross(W)
    im = np.zeros((N, N, 3))
    W.lay(im)
    return V, soften(im, water)


def soften(im, water):
    """Still water at this size: each pixel with its two neighbours along the row (1-2-1), then each pair of rows drawn 60/40 toward each other, so the mirror reads as water, not as a second
    print of the woods."""
    h = (np.roll(im, 1, 1) + 2 * im + np.roll(im, -1, 1)) / 4
    h[:, 0], h[:, -1] = (3 * im[:, 0] + im[:, 1]) / 4, (3 * im[:, -1] + im[:, -2]) / 4
    pair = h.copy()
    for y in range(0, N - 1, 2):
        pair[y], pair[y + 1] = 0.6 * h[y] + 0.4 * h[y + 1], 0.4 * h[y] + 0.6 * h[y + 1]
    out = im.copy()
    out[water] = pair[water]
    return out


_STILL = {}


def frame_at(p, art):
    if art not in _STILL:
        _STILL[art] = still(art)
    V, base = _STILL[art]
    P = PLAN[art]
    x0, z = P['swim']
    row = int(round(V.water_row(z)))
    im = base.copy()
    wake(im, V, p, x0, row, z)
    steam(im, V, p, P['wisps'])
    S = Tones()
    under = swimmer(S, p, x0, row)
    im[under] = im[under] * 0.6 + np.array(rgb('#0E1A14')) * 0.4
    on = S.step >= 0
    top = np.zeros((N, N, 3))
    S.lay(top)
    im[on] = top[on]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pond')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    skies = {'walden morning': [(y, pk.shade('ma_day', s)) for y, s in PLAN[False]['sky']]}
    keep = [pk.shade('ma_day', s / 4) for s in range(20, 31)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
