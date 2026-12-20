"""plum-island-swallows: a twisting cloud of tree swallows over a gold salt marsh at Plum Island at sunset, haystack-shaped mounds of salt hay along a winding blue creek; Massachusetts, on a 64x64 LED panel.

The picture. Sunset over the Great Marsh at Plum Island at the end of October, looking west from the dike across the salt marsh toward the mainland. The sun has just gone down behind the far
shore's low woods, a violet lump on the horizon, and the sky runs from gold and coral at the horizon through rose to violet overhead. The marsh is salt hay gold, backlit, in long level streaks far off and
short tufts near. A blue creek winds out of the foot of the panel through the marsh to the horizon in two or three bends, its ragged banks cut dark on the far side; it mirrors the sky on its own blue
ramp, the far reaches pale with the bright low sky and the near ones deep blue under the violet. Along its banks stand stacks of cut salt hay on their staddles: rounded domes about as tall as they are wide,
many, of unlike sizes and unevenly spaced, light golden tan against the gold grass, a few darker hay strands down the sides of the large ones, a rim lit by the low sun along the top and the sun's side, the far side a step or two darker, a short strip of shade at the foot. Over the marsh a cloud of tree swallows twists: a ribbon of many tiny dark birds,
dense and dark where it folds edge-on, thin and scattered where it lies open, with loose birds at its edges.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The ribbon turns half a turn about its own length, so its fold rolls slowly along it and a new fold comes in
behind, while a slow wave runs along its middle; the cloud changes its shape smoothly and comes back to frame 0's shape at the loop's end. Nine birds in ten move under half a pixel a pose and none more than about a pixel. The marsh,
the creek and the mounds hold still. Frame 0: the cloud in its broad sweep over the marsh, folded at its middle.

The face. The sky holds the clock and the date; the swallows sweep low over the marsh below row 28, one end climbing the left side column and the other dropping toward the reeds on the right.

Scale (a tree swallow is 0.13 m). One pinhole camera per version, the eye 3 m up on the dike, looking level. Art: f = 48 px a metre at 1 m, horizon on row 36; the cloud about 200 m away and 25-120 m up,
where a swallow is 0.03 px, so each dark pixel stands for a bird or a few; the creek 3.4 m across (8 px at 20 m, 1 px at 160 m), the creek's nearest reach 5 m away at the foot of the panel; the
salt hay stacks 1.9-3.0 m high and 2.2-4.1 m across on staddles 0.3 m high, 14-95 m away (at 14 m 9 rows high and 12 px across, at 37 m 3 rows and 4 px, the farthest drawn as small domes of 2 rows); only five stand far off, at unlike gaps.
Face: f = 44, horizon on row 44, the same marsh and mounds (13-105 m), the cloud lower in the sky.

Ramps: the series' ma_* ramps, copied from the opener (salem_halloween_street.py on massachusetts-a), and two of this design's own: ma_plum_creek (the creek at sunset, the sky in it kept blue:
deep blue, marsh blue, lilac, rose, pale gold) and ma_plum_straw (stacked cut hay, a light golden tan, paler and less saturated than the living marsh). Helpers from the opener: Tones, poly, box, curve, uncross, vn, ease, whole, colours, beat, Camera, sky. This design's own: `sky_steps` (the sky's
step anywhere, also the sky a mirror shows below the horizon), `marsh`, `far_shore`, `creek_mid` and `creek` (the winding creek in perspective, mirroring the sky), `mound` (a stack of salt hay on its
staddle), `banks`, `Cloud` (the twisting ribbon of swallows, birds in mirrored pairs) and `unplus` (no small plus among the birds).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'plum-island-swallows'
FRAMES, SPEED = 48, 200
META = {"title": "Swallow Cloud", "category": "nature",
        "description": "A twisting cloud of tree swallows over the gold salt marsh at Plum Island at sunset, low mounds of salt hay along a winding blue creek. "
                       "#massachusetts #marsh #pixelart"}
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



# ---- from the opener: the sky and a light's glow

def sky(T, stops, ramp='ma_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), the afterglow low on one side."""
    T.put(YY < N, ramp, whole(np.clip(sky_steps(stops, glow), 0, 10), 4))


def sky_steps(stops, glow=None, rows=None):
    """The sky's step at each pixel (or on the given rows, which may lie below the horizon: the sky a mirror shows there)."""
    r = YY if rows is None else rows
    s = np.interp(r, [a for a, _ in stops], [v for _, v in stops])
    if glow:
        x, y, rr, up = glow
        s = s + up * np.exp(-((XX - x) / rr) ** 2 - ((r - y) / (0.6 * rr)) ** 2)
    return s


# ---- this design's own

pk.register_ramps({
    # the creek at sunset, the sky in it kept blue: deep blue (0-2), marsh blue (3-5), lilac (6-7), rose (8), pale gold (9-10)
    'ma_plum_creek': pk.make_ramp(['#0E1634', '#1E3466', '#3A5C9C', '#7A7CB8', '#D894A4', '#FFD8A0']),
    # cut salt hay, stacked: light golden tan, paler and less saturated than the living marsh: brown shade (0-2), tan (3-5), pale straw (6-8), sunlit rim (9-10)
    'ma_plum_straw': pk.make_ramp(['#3E2E1E', '#755A36', '#A6865A', '#CCAE7C', '#E6CE9C', '#F8EAC4']),
})
FINE = FINE + ('ma_plum_creek',)


def creek_mid(cam, z, bend):
    """The creek's middle, in columns, at distance z (m): it winds in bends that repeat with the logarithm of the distance, so near and far each show a bend or two. bend: (swing, phase, offset m)."""
    swing, phase, off = bend
    return cam.cx + cam.f * (swing * np.sin(2.8 * np.log(z) + phase) + off / z)


def marsh(T, cam, sun, seed=21):
    """The salt marsh from the horizon to our feet: salt hay gold, backlit by the low sun, in level streaks far off and short upright tufts near, its far rows hazed and lifted toward the sun's
    column."""
    on = YY > cam.h
    near = np.clip((YY - cam.h) / (N - cam.h), 0, 1)
    sx = 1.2 + 4.0 * (1 - near)                         # far: long level streaks; near: tufts
    sy = 0.6 + 2.4 * near
    grain = vn(XX / sx, YY / sy, 1.0, seed) - 0.5
    tuft = vn(XX / 1.1, YY / 2.2, 1.0, seed + 1)
    tone = 4.0 - 2.1 * near ** 0.7 + 0.9 * grain + 0.8 * (tuft > 0.68) * near
    x, reach, lift = sun
    tone = tone + lift * np.exp(-((XX - x) / reach) ** 2) * (1 - near) ** 2
    T.put(on, 'ma_salt_hay', whole(tone, 2))
    return on


def far_shore(T, cam, line, seed=4):
    """The mainland's low wooded shore across the marsh: one uneven violet lump a row or three high on the horizon, from rounded rises (x, height, reach)."""
    rise = sum(hh * np.exp(-((XX - x) / r) ** 2) for x, hh, r in line)
    top = cam.h + 0.5 - 0.8 - rise
    on = (YY >= np.round(top)) & (YY <= cam.h)
    T.put(on, 'ma_dusk', whole(2.6 + 0.4 * (vn(XX / 3, YY, 1.0, seed + 1) - 0.5) + 0.6 * (YY == cam.h), 2))
    return on


def creek(T, cam, bend, width, stops, glow_, seed=31):
    """The winding creek: from far off at the horizon to the foot of the panel, `width` m across with ragged banks. It mirrors the sky on its own blue ramp (the far reaches the bright low sky,
    the near ones the violet sky overhead), a few faint current lines along it, a dark cut bank where the marsh meets it on the far side and the bank's darker mirror under it."""
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.25)
    mid = creek_mid(cam, z, bend)
    half = cam.f * (width / 2.0) * (0.8 + 0.4 * vn(z / 6.0, 0 * z, 1.0, seed)) / z
    rag = 0.9 * (vn(XX / 1.5, YY / 1.2, 1.0, seed + 1) - 0.5)
    on = (YY > cam.h) & (np.abs(XX + 0.5 - mid) < half + rag) & (half > 0.35)
    mirror = 2 * cam.h - YY
    s = sky_steps(stops, glow_, rows=mirror)
    step = 0.3 + 0.82 * s
    cur = (vn(XX / 3.0, YY / 0.7, 1.0, seed + 2) > 0.78) & (YY > cam.h + 3)
    step = step + 0.8 * cur
    T.put(on, 'ma_plum_creek', whole(np.clip(step, 0, 9.5), 4))
    return on, half


def banks(T, cam, half, hay, seed=34):
    """The creek's cut bank, dark where the marsh meets the water on its far side (only where the creek is wider than 2 px, and broken), and the bank's darker mirror just under it. Laid after
    the mounds, on the water that still shows."""
    on = T.isa('ma_plum_creek') & (YY > cam.h)
    bank = ~on & ~hay & np.roll(on, -1, 0) & (YY > cam.h + 1) & (np.roll(half, -1, 0) > 1.2) & (vn(XX / 1.3, YY, 1.0, seed) > 0.3)
    T.put(bank, 'ma_wood', 1.6)
    T.lift(on & ~np.roll(on, 1, 0), -1.4)


def mound(T, cam, x, z, h, w, sun_x, seed=0):
    """A stack of salt hay on its staddle, as they stand in the marsh: a rounded dome of cut straw (h m high, w m across, about as tall as it is wide), a light golden tan, paler and less saturated than the
    living grass round it, with a few darker strands down the sides of a large one. The low sun behind it lights a rim along its top and down its sun-facing side; its far side is a step or two darker; a short dark strip of shade lies on the ground at its foot only.
    Far off, where it is under 2 rows, it is still a small dome of 2 rows. x: its middle (m from our axis), z its distance (m)."""
    xc = cam.cx + cam.f * x / z
    foot = int(round(cam.row(0.3, z)))
    hp, hw = max(2.0, cam.f * h / z), max(1.5, cam.f * w / 2.0 / z)
    dxc = (XX + 0.5 - xc) / hw
    flat = 0.5 if hp < 3 else 1.0                                         # a small stack's top at least 2 px wide, never a spike
    top = np.round(foot + 1 - hp * np.sqrt(np.clip(1 - dxc ** 2, 0, 1)) ** flat)  # one smooth curve, highest in the middle
    body = (np.abs(dxc) < 1) & (YY >= top) & (YY <= foot)
    if not body.any():
        return body
    u = np.clip((foot + 1 - (YY + 0.5)) / hp, 0, 1)
    haze = np.clip((z - 12) / 120.0, 0, 1)
    toward = np.sign(sun_x - xc) or 1.0
    dx = dxc * toward                                                     # 1 on the sun's side, -1 on the far side
    tone = 4.2 + 0.6 * haze + 0.6 * u - 1.8 * np.clip(-dx + 0.2, 0, 1)
    T.put(body, 'ma_plum_straw', whole(tone, 2))
    # a few hay strands down the sides of a large stack, at unlike places, none on the small ones
    if 2 * hw >= 8:
        for off, reach in ((-0.55, 0.55), (0.12, 0.4), (0.6, 0.5)):
            col = int(np.floor(xc + off * hw * toward))
            T.lift(body & (XX == col) & (u < reach), -1.0)
    rim = body & (YY == top)
    T.lift(rim & (dx > -0.5), 1.6)
    T.lift(body & (dx > 0.75) & ~rim, 0.8)
    # the staddle's shade on the ground at its foot only
    under = (YY == foot + 1) & (np.abs(XX + 0.5 - xc) <= 0.9 * hw + 0.3) & (YY > cam.h)
    T.put(under, 'ma_salt_hay', 1.4 + 1.2 * haze)
    return body | under


# ---- the swallows: a ribbon of many tiny dark birds, twisting slowly

class Cloud:
    """A twisting ribbon of tree swallows: a band along a centre line (x, row points) that turns about its own length, so that where it lies edge-on it folds into a dense dark line and where it
    lies flat it thins to scattered birds. Each bird is one pixel. Birds come in pairs mirrored across the band, so that half a turn of the band gives the same picture and the loop closes.
    Over a loop the band turns half a turn (its folds roll along it) and a slow wave runs along its middle, so nine birds in ten move under half a pixel a pose and none more than about a pixel."""

    def __init__(self, line, width, pairs, turns=1.15, phase=0.5, wave=1.3, seed=29, strays=0.07, ban=None):
        rng = np.random.default_rng(seed)
        self.phase = phase
        self.line, self.width, self.turns, self.wave, self.ban = line, width, turns, wave, ban
        self.s = rng.beta(1.7, 1.7, pairs)
        self.v = rng.random(pairs) + rng.random(pairs) - 1.0            # denser in the middle of the band, thinner at its edges
        self.j = rng.normal(0, 0.45, pairs)
        loose = rng.random(pairs) < strays
        self.j[loose] = rng.normal(0, 2.6, loose.sum())
        self.a = rng.normal(0, 0.6, pairs)                                    # a little scatter along the band

    def centre(self, s):
        xs = np.array([p[0] for p in self.line], float)
        ys = np.array([p[1] for p in self.line], float)
        # a smooth line through the points (cubic through each four, Catmull-Rom)
        k = np.clip((s * (len(xs) - 1)).astype(int), 0, len(xs) - 2)
        t = s * (len(xs) - 1) - k
        def pt(arr, i):
            return arr[np.clip(i, 0, len(arr) - 1)]
        out = []
        for arr in (xs, ys):
            p0, p1, p2, p3 = pt(arr, k - 1), pt(arr, k), pt(arr, k + 1), pt(arr, k + 2)
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
        return out[0], out[1]

    def birds(self, p):
        """Every bird's (x, row) at pose p (0..BEATS)."""
        t = p / float(BEATS)
        x0, y0 = self.centre(self.s)
        x1, y1 = self.centre(np.clip(self.s + 0.01, 0, 1))
        x2, y2 = self.centre(np.clip(self.s - 0.01, 0, 1))
        tx, ty = x1 - x2, y1 - y2
        ln = np.hypot(tx, ty) + 1e-9
        tx, ty = tx / ln, ty / ln
        nx, ny = -ty, tx
        y0 = y0 + self.wave * np.sin(2 * np.pi * (0.9 * self.s - t))
        hw = np.interp(self.s, [w[0] for w in self.width], [w[1] for w in self.width])
        th = 2 * np.pi * self.turns * self.s + np.pi * t + self.phase
        c = np.cos(th)
        thick = 1.0
        out = []
        for sign in (1, -1):
            off = sign * self.v * hw * c + self.j * thick
            out.append((x0 + nx * off + tx * self.a, y0 + ny * off + ty * self.a))
        return np.concatenate([out[0][0], out[1][0]]), np.concatenate([out[0][1], out[1][1]])

    def paint(self, T, p):
        """The birds at pose p over the sky: one bird a pale dark pixel, two darker, three or more the darkest (the folds)."""
        bx, by = self.birds(p)
        ix, iy = np.floor(bx).astype(int), np.floor(by).astype(int)
        ok = (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N)
        if self.ban is not None:
            ok &= ~self.ban[np.clip(iy, 0, N - 1), np.clip(ix, 0, N - 1)]
        count = np.zeros((N, N), int)
        np.add.at(count, (iy[ok], ix[ok]), 1)
        unplus(count, self.ban)
        sky_ = T.isa('ma_sunset')
        for c, st in ((1, 4.6), (2, 3.2), (3, 2.0), (4, 1.0)):
            T.put((count >= c) & sky_, 'ma_dusk', st)
        if self.ban is not None:
            sky_ &= ~self.ban
        uncross(T, keep=~sky_)
        return count


def unplus(count, ban=None, rounds=4):
    """No small plus among the birds: a bird with birds on its four sides and open sky at its four corners gets one more bird at its upper left corner, and a gap of sky with sky on its
    four sides and birds at its four corners gets a bird in its middle."""
    for _ in range(rounds):
        b = count > 0
        c = np.stack([b[1:-1, 1:-1], b[:-2, 1:-1], b[2:, 1:-1], b[1:-1, :-2], b[1:-1, 2:]])
        d = np.stack([b[:-2, :-2], b[:-2, 2:], b[2:, :-2], b[2:, 2:]])
        full = c.all(0) & ~d.any(0)
        hole = ~c.any(0) & d.all(0)
        if not (full.any() or hole.any()):
            return
        for y, x in zip(*np.where(full)):
            if ban is None or not ban[y, x]:
                count[y, x] = 1
        for y, x in zip(*np.where(hole)):
            count[y + 1, x + 1] = 1


# ---- the plan of each version

PLAN = {
    True: dict(
        # the eye 3 m up on the dike, looking west over the marsh: f 48, horizon on row 36
        cam=(48.0, 36),
        sky=[(0, 1.0), (10, 1.9), (20, 3.0), (28, 4.4), (33, 6.0), (36, 7.4)],
        glow=(41, 36, 16, 1.3),
        shore=[(3, 1.6, 7), (14, 0.9, 5), (27, 0.6, 6), (50, 0.7, 6), (60, 1.4, 6)],
        sun=(41, 14, 1.2),
        bend=(0.30, 1.1, -0.6),
        width=3.4,
        # stacks of salt hay along the creek: (side, gap m from the bank, z m, height m, width m), spaced unevenly
        mounds=[(-1, 3.0, 14, 2.7, 3.4), (1, 5.0, 18, 2.7, 3.4), (1, 2.5, 24, 2.5, 2.6), (-1, 6.0, 29, 3.0, 4.1), (-1, 2.0, 37, 2.4, 3.2),
                (1, 4.9, 44, 2.5, 2.6), (1, 12.8, 52, 2.7, 2.8), (1, 33.4, 70, 1.9, 2.4),
                (-1, 58.5, 95, 2.1, 2.4),
                (1, 17.0, 33, 2.5, 3.4), (-1, 33.7, 64, 2.8, 2.9)],
        cloud=dict(line=[(0, 22), (11, 24), (23, 23), (34, 19), (45, 14), (55, 12), (64, 14)],
                   width=[(0, 1.5), (0.18, 5.5), (0.45, 6.0), (0.75, 9.0), (1, 4.0)], pairs=650, turns=0.9, phase=1.9, wave=1.6),
    ),
    False: dict(
        cam=(44.0, 44),
        sky=[(0, 1.0), (12, 1.9), (25, 3.0), (34, 4.5), (41, 6.2), (44, 7.4)],
        glow=(42, 44, 13, 1.2),
        shore=[(3, 1.4, 6), (15, 0.8, 5), (28, 0.5, 6), (52, 0.6, 6), (61, 1.2, 5)],
        sun=(42, 12, 1.2),
        bend=(0.30, 1.1, -0.6),
        width=3.4,
        mounds=[(-1, 3.0, 13, 2.5, 3.4), (1, 4.0, 17, 2.6, 3.5), (1, 2.5, 23, 2.4, 2.8), (-1, 6.0, 28, 2.9, 3.0), (-1, 2.0, 36, 2.3, 2.4),
                (1, 3.5, 44, 2.5, 2.6), (1, 13.4, 54, 3.0, 3.8), (-1, 30.3, 105, 1.9, 2.6),
                (1, 16.0, 31, 2.2, 2.5), (1, 36.6, 75, 2.1, 2.4)],
        cloud=dict(line=[(1, 13), (3, 21), (8, 28), (16, 33), (26, 34), (37, 31), (47, 33), (56, 36), (62, 39)],
                   width=[(0, 3.0), (0.15, 5.0), (0.45, 5.0), (0.75, 5.5), (1, 2.0)], pairs=520, turns=0.9, phase=1.9),
    ),
}

CALM = (XX >= 10) & (XX <= 54) & (YY <= 27)
CLOUDS = {art: Cloud(ban=None if art else CALM, **PLAN[art]['cloud']) for art in (True, False)}


def creek_x_at(cam, bend, z):
    return creek_mid(cam, np.array([float(z)]), bend)[0]


def still(art):
    """Everything but the birds."""
    P = PLAN[art]
    cam = Camera(*P['cam'], eye=3.0)
    T = Tones()
    sky(T, P['sky'], ramp='ma_sunset', glow=P['glow'])
    far_shore(T, cam, P['shore'])
    marsh(T, cam, P['sun'])
    _, half = creek(T, cam, P['bend'], P['width'], P['sky'], P['glow'])
    hay = np.zeros((N, N), bool)
    for i, (side, gap, z, h, w) in sorted(enumerate(P['mounds']), key=lambda m: -m[1][2]):
        mid = (creek_x_at(cam, P['bend'], z) - cam.cx) * z / cam.f
        x = mid + side * (P['width'] / 2.0 + gap + w / 2.0)
        hay |= mound(T, cam, x, z, h, w, P['sun'][0], seed=40 + i)
    banks(T, cam, half, hay)
    uncross(T)
    return T


def scene(art, p=0):
    T = still(art).copy()
    CLOUDS[art].paint(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'swallows')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_sunset', i / 10))) for t in TEXT_LIGHT for i in range(0, 37)) >= 4.55
    skies = {'plum island sunset': [(y, pk.shade('ma_sunset', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
