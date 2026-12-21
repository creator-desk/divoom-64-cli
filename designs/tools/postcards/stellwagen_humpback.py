"""stellwagen-humpback: a humpback's tail lifts beside a small whale-watching boat on Stellwagen Bank, shearwaters wheeling, the low autumn sun on grey-blue water; Massachusetts, on a 64x64 LED panel.

The picture. Open sea on Stellwagen Bank in late October, the sun low over the water ahead of us and a little to the right. The sky is gold low down, apricot and lilac grey higher up; the sea is
grey-blue, its long swells rolling toward us, and the sun lays a broken path of glitter down the water under it. A small white whale-watching boat lies broadside across the middle distance, its bow
to the left: a white hull in its own shade with a navy boot stripe, one band of cabin windows, an upper deck with a rail and a small wheelhouse, its edges lit by the sun behind it. Tiny people stand
along its rails and at the bow. Off the bow and nearer to us a humpback dives: its dark back arches out of the water, its tail stock rises and the flukes lift clear, pale underside toward us, the
notched trailing edge dark, water streaming off them in a few slow drops, before the tail slides straight down and leaves a smooth slick on the swell. Two great shearwaters wheel low over the near
water on long, stiff, straight wings: each climbs once above the horizon, a dark silhouette against the gold sky, then shears down and skims the swell banked, its pale belly and underwing
flashing. They bank at unlike angles, never in a V. No name, no lettering and no flag on the boat; no land in sight.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Frame 0: the flukes at their highest, water streaming. They hold, then slide under over the next poses; the
slick fades; quiet; the back arches, the stock rises and the flukes lift back to the top. The glitter dashes keep their places and brighten and dim slowly in turn; the swells roll one wave nearer;
the shearwaters pass, each a lap of 96 columns a loop at 3 px a pose, in one wide low arc that climbs above the horizon and shears back down to skim the water.

The face. The gold sky holds the clock in the series' dark pair; the boat, the whale and the birds stay below row 28 at x 10-54, the sun in the right-hand column.

Scale (a humpback's flukes 4.5 m across, a small whale-watching boat 25 m, a shearwater 1.1 m across the wings, a person 1.7 m). One pinhole camera per version, the eye 5 m above the sea and level.
Art: f = 72 px a metre at 1 m, horizon on row 20; the boat 36 m away (2 px a metre: 50 px long, its stern
past the panel's right edge, its waterline on row 30, its wheelhouse roof 7.5 m up on row 16, people 2-3 px above the rails); the whale 16 m away (4.5 px a metre: flukes 20 px across, its waterline on
row 42, the flukes' tips 3 m up on row 29); the shearwaters 8-8.6 m away, skimming 1.2-1.6 m up and climbing to 6-6.6 m (11 px across, rows 6-56). Face: f = 56, horizon on row 34; the boat 44 m away (1.3 px a metre: 32 px,
waterline on row 40), the whale 19 m away (2.9 px a metre: flukes 13 px, waterline on row 48), the shearwaters 7-7.4 m away, 1.8-5.3 m up, their highest just above the horizon and below row 28.

Ramps: the series' ma_* ramps, copied from the opener (salem_halloween_street.py on massachusetts-a), and ma_stellwagen_glint (the sun's glitter on grey-blue water)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stellwagen-humpback'
FRAMES, SPEED = 48, 200
META = {"title": "Whale off the Bow", "category": "nature",
        "description": "Off the bow of a small whale-watching boat on Stellwagen Bank a humpback lifts its tail and slides under, shearwaters wheeling low and the low autumn sun glittering on grey-blue water. "
                       "#massachusetts #whale #pixelart"}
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
    # ---- this design's own: the sun's glitter on grey-blue water, from the water's blue (0-2) through pale blue-green (3-4) and cream (5-6) to gold (7-8) and pale gold (9-10)
    'ma_stellwagen_glint': pk.make_ramp(['#2A4664', '#56788F', '#7FA6B6', '#D8D4B4', '#FFE2A0', '#FFF8E0']),
})
FINE = ('ma_stellwagen_glint', 'ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh')   # quarter steps; the others in half steps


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


# ---- the open sea

def sea(T, cam, foot, far, near, p, ramp='ma_sea', seed=21):
    """Open water from the horizon to row `foot`: a step from `far` at the horizon to `near` at the panel's foot, long level swells that roll one wave nearer a loop (two trains, crossing a
    little), their crests broken into long soft dashes. The swells are laid in world measures, so they shorten toward the horizon."""
    on = (YY > cam.h - 0.5) & (YY <= foot)
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.35)
    wx = (XX - cam.cx) * z / cam.f
    t = np.clip((YY - cam.h) / max(1.0, foot - cam.h), 0, 1) ** 0.7
    a = np.cos(2 * np.pi * (z / 9.0 + wx / 61.0 - p / BEATS) + 2.0 * vn(wx / 7.0, z / 5.0, 1.0, seed))
    b = np.cos(2 * np.pi * (z / 5.3 - wx / 23.0 - 2 * p / BEATS) + 1.5 * vn(wx / 5.0, z / 4.0, 1.0, seed + 1))
    h = 0.62 * a + 0.38 * b
    rough = vn(wx / 3.0, z / 2.0, 1.0, seed + 2)
    amp = 0.35 + 0.75 * t
    step = far + (near - far) * t + amp * h + 0.7 * ((h > 0.62) & (rough > 0.45)) * (0.4 + 0.6 * t)
    T.put(on, ramp, whole(step, 4))
    return on, h


def sun(T, x, y, r, ramp='ma_gold'):
    """The low sun's disc, soft-edged on the sky's own ramp: 10 at its middle, a ring at 9."""
    d = np.hypot(XX - x, YY - y)
    T.put(d < r + 0.6, ramp, whole(np.clip(10.6 - 1.2 * np.clip(d - r + 1.0, 0, 2), 0, 10), 4))


def streaks(T, spots, ramp='ma_gold'):
    """Thin level clouds lit from below by the low sun: (x0, x1, row, step), ragged at both ends."""
    for x0, x1, y, st in spots:
        T.put(box(x0, y, x1, y), ramp, st)
        T.put(box(x0 + 2, y - 1, x1 - 3, y - 1), ramp, st - 0.5)


GLINT_SEED = 5


def glitter(T, cam, cx, foot, p, half=(1.2, 7.5), lean=-0.08, seed=GLINT_SEED, only=None):
    """The sun's path on the water: thin level dashes of unlike length laid once at fixed places in a column under the sun that widens toward us (half-width from half[0] at the horizon to half[1]
    at the foot), irregular, never a grid. Each dash brightens and dims slowly on its own phase (a 16-pose breath) along ma_stellwagen_glint, from the water's own blue to gold."""
    rs = np.random.RandomState(seed)
    out, taken = [], set()
    for y in range(int(cam.h) + 1, foot + 1):
        t = (y - cam.h) / max(1.0, foot - cam.h)
        hw = half[0] + (half[1] - half[0]) * t
        mid = cx + lean * (y - cam.h)
        n = 1 + int(rs.rand() < 0.35 + 0.4 * t)
        for _ in range(n):
            if rs.rand() < 0.22:
                continue
            u = rs.rand() * 2 - 1
            x0 = mid + u * hw * (0.55 + 0.45 * rs.rand())
            ln = 1 + int(rs.rand() * (1.5 + 3.0 * t))
            core = 1.0 - abs(u) ** 1.6
            ph = rs.rand()
            xs = range(int(round(x0)) - 1, int(round(x0)) + ln + 1)
            if any((x, y - 1) in taken or (x, y) in taken for x in xs):
                continue          # never touching a dash in the row above or beside: no blocks, no T or L shapes
            taken.update((int(round(x0)) + i, y) for i in range(ln))
            out.append((int(round(x0)), y, ln, core, ph))
    for x0, y, ln, core, ph in out:
        br = 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + ph))
        st = whole(3.4 + 4.8 * core + 1.6 * br - 0.6 * (1 - core) * (1 - br), 2)
        for i in range(ln):
            x = x0 + i
            if 0 <= x < N and (only is None or only[y, x]):
                T.dot(x, y, 'ma_stellwagen_glint', st - (0.8 if i in (0, ln - 1) and ln > 2 else 0))
    return out


# ---- the whale-watching boat, broadside, its bow to the left; drawn by hand for each version. The sun is beyond it, so the side toward us is in its own shade and its upper edges are lit.
# S lit roof edge, s roof, w wheelhouse wall, g one band of glass, r the upper deck's rail, u the upper deck's edge, c cabin wall, C cabin's lit edge, H the sheer's lit edge, h hull in shade,
# b navy boot stripe, B the bottom at the waterline, f the foredeck's low bulwark
BOAT = {
    True: ['..............SSSSSSSSS...............',
           '.............wgggggggggw..............',
           '............rwgggggggggwrrrrrrrrrrrrrr',
           '............rwwwwwwwwwwwrrrrrrrrrrrrrr',
           '..........Cuuuuuuuuuuuuuuuuuuuuuuuuuuu',
           '..........cccccccccccccccccccccccccccc',
           '..........cggggggggggggggggggggggggggg',
           '..........cggggggggggggggggggggggggggg',
           '..........cccccccccccccccccccccccccccc',
           '..........cccccccccccccccccccccccccccc',
           'HHH.......cccccccccccccccccccccccccccc',
           '.hhHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH',
           '..hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh',
           '...bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
           '.....BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB'],
    False: ['..........SSSSS..................',
            '.........wgggggw.................',
            '.......rrrrrrrrrrrrrrrrrrr.......',
            '......Cuuuuuuuuuuuuuuuuuuuuu.....',
            '......cggggggggggggggggggggcc....',
            'HHH...ccccccccccccccccccccccc....',
            '.hhhHHHHHHHHHHHHHHHHHHHHHHHHHHH.',
            '..hhhhhhhhhhhhhhhhhhhhhhhhhhhhh.',
            '...bbbbbbbbbbbbbbbbbbbbbbbbbbbb.',
            '.....BBBBBBBBBBBBBBBBBBBBBBBBBB.'],
}
BOAT_INK = {'S': ('ma_clapboard', 9.0), 's': ('ma_clapboard', 5.0), 'w': ('ma_clapboard', 5.4), 'g': ('ma_slate', 1.8), 'r': ('ma_clapboard', 6.6), 'u': ('ma_clapboard', 3.6),
            'c': ('ma_clapboard', 5.0), 'C': ('ma_clapboard', 8.6), 'H': ('ma_clapboard', 8.4), 'h': ('ma_clapboard', 4.4), 'b': ('ma_hull', 1.6), 'B': ('ma_hull', 0.6),
            'f': ('ma_clapboard', 6.0)}

# tiny people on deck, each 1 px wide: (column in the boat, row in the boat of the head, hair, skin, jacket (ramp, step)); heads on the rails' rows, bodies a row below
PEOPLE = {
    True: [(5, 9, 1.0, 2.0, ('ma_cloth_red', 3.4)), (7, 9, 5.0, 8.0, ('ma_cloth_teal', 3.0)), (12, 0, 6.6, 8.4, ('ma_oilskin', 4.4)), (26, 0, 0.6, 4.4, ('ma_denim', 2.6)),
           (27, 0, 1.4, 6.6, ('ma_cloth_plum', 3.0)), (32, 0, 2.2, 2.6, ('ma_cloth_green', 2.6))],
    False: [(3, 4, 1.0, 2.0, ('ma_cloth_teal', 2.6)), (5, 4, 5.0, 8.0, ('ma_denim', 2.4)), (7, 1, 6.6, 8.4, ('ma_oilskin', 4.4)), (17, 1, 0.6, 4.4, ('ma_denim', 2.6)), (22, 1, 2.2, 2.6, ('ma_cloth_green', 2.6))],
}


def boat(T, art, x0, wl):
    rows = BOAT[art]
    T.sprite(rows, x0, wl, BOAT_INK)
    top = wl - len(rows) + 1
    for cx, hy, hair, skin, cloth in PEOPLE[art]:
        T.dot(x0 + cx, top + hy, 'ma_hair', hair) if hair > 3 else T.dot(x0 + cx, top + hy, 'ma_skin', skin)
        T.dot(x0 + cx, top + hy + 1, cloth[0], cloth[1])
    return top


def boat_mirror(T, art, x0, wl, p, seed=31):
    """The boat's reflection: two or three rows under the hull, the white hull's light mixed most of the way into the water's own blue, broken by the swell into pieces (a third of it open
    water), a pale line along the waterline."""
    w = max(len(r) for r in BOAT[art])
    last, prev = BOAT[art][-1].ljust(w, '.'), BOAT[art][-2].ljust(w, '.')
    for dy in (1, 2, 3):
        y = wl + dy
        for i in range(w):
            x = x0 + i
            if not (0 <= x < N):
                continue
            if last[i] == '.' and prev[i] == '.':
                continue
            gap = vn(x / 3.0 + 0.9 * dy, p / 4.0 + dy, 1.0, seed) > (0.62 - 0.08 * dy)
            if gap or (dy == 3 and (x + p) % 3):
                continue
            T.dot(x, y, 'ma_sea', 5.0 - 0.6 * dy if dy > 1 else 2.0)


# ---- the humpback, hand-drawn. d the flukes' dark trailing edge and tips, p the pale underside, P its side lit by the low sun, m its shade toward the stock, k the dark stock and back, K the
# wet sheen along their top toward the sun. The flukes are seen a little turned, the far (left) tip higher. Each sprite's last row lies on the waterline; what lies below it is under water and is
# never drawn. The whale heads away to the left as it dives: its back arches to the left of the stock, nearer the bow, and the flukes come up with their underside toward us.
TAIL = {
    True: {
        'up': ['dd..................',
               '.ppdd............dPd',
               '..ppppppd..dPPPPPPP.',
               '...ppppppppmPPPPPP..',
               '....pppppppmmPPPP...',
               '......pppmmmPP......',
               '........kmmK........',
               '........kkkK........',
               '........kkkK........',
               '........kkkK........',
               '.......kkkkK........',
               '.......kkkkkK.......',
               '......kkkkkkK.......',
               '.....kkkkkkkkK......'],
        'arch1': ['....KKKKKK....',
                  '.KKkkkkkkkkKK.',
                  'kkkkkkkkkkkkkk'],
        'arch2': ['.............kK.....',
                  '........KKKKKkkKK...',
                  '...KKKKKkkkkkkkkkKK.',
                  '.kkkkkkkkkkkkkkkkkkk'],
        'arch3': ['...............KKKK...',
                  '..........kK.KKkkkkK..',
                  '......KKKKkkKkkkkkkkK.',
                  '..KKKKkkkkkkkkkkkkkkkk',
                  '.kkkkkkkkkkkkkkkkkkkkk'],
    },
    False: {
        'up': ['dd...........',
               '.ppd......dPd',
               '..pppd.dPPPP.',
               '...ppppmPPP..',
               '....pmmmP....',
               '.....kmK.....',
               '.....kkK.....',
               '.....kkK.....',
               '....kkkK.....',
               '....kkkkK....',
               '...kkkkkK....'],
        'arch1': ['.....KKKK....',
                  '..kkkkkkkkk..'],
        'arch2': ['.........kK..',
                  '.....KKKKkkK.',
                  '..KKKkkkkkkkK',
                  '.kkkkkkkkkkkk'],
        'arch3': ['...........KK..',
                  '.......kKKKkkK.',
                  '....KKKkkkkkkkK',
                  '.kkkkkkkkkkkkkk'],
    },
}
TAIL_INK = {'d': ('ma_whale', 1.6), 'p': ('ma_whale', 8.6), 'P': ('ma_whale', 9.6), 'm': ('ma_whale', 5.4), 'k': ('ma_whale', 1.2), 'K': ('ma_whale', 4.2)}
# where each arch sits against the tail's column (its x0): the whale heads away to the right, toward the bow, so the arches are drawn mirrored and lie to the right of the stock, their high end
# (the peduncle) over the stock
ARCH_AT = {True: {'arch1': 8, 'arch2': 7, 'arch3': 8}, False: {'arch1': 5, 'arch2': 4, 'arch3': 5}}
# the blow, one bushy fan from a narrow foot, leaning in the breeze, at five ages: v its thin edge, b its body, B its densest part (pale grey-blue, never pure white)
BLOW = [['.vb.',
         '..b.'],
        ['v.bv..',
         '.vbBv.',
         '..bBv.',
         '...bv.',
         '...b..'],
        ['v.b.vb.v.',
         '.vbBbBv..',
         '..vbBBbv.',
         '..vbBBv..',
         '...vbBv..',
         '...vbb...',
         '....bv...',
         '....b....'],
        ['v..v..v..',
         '.v.bv.v..',
         '..vbbv...',
         '..vbbv...',
         '...vbv...',
         '....v....'],
        ['v...v....',
         '..v......',
         '.....v...']]
BLOW_INK = {'v': ('ma_sea', 6.6), 'b': ('ma_sea', 8.2), 'B': ('ma_foam', 7.2)}
BLOW_AT = {True: (14, 1), False: (10, 1)}     # (column in the arch, rows above the waterline of its foot)


def whale_at(p):
    """What the whale shows at pose p: [(sprite, rows sunk below its full height)], frame 0 the flukes at their highest. They hold four poses, slide under over nine, leave a slick; seven quiet
    poses; the back arches over six, and the tail lifts over six more."""
    if p <= 3:
        return [('up', 0)]
    if p <= 12:
        return [('up', [1, 2, 3, 4, 4, 5, 6, 10, 13][p - 4])]
    if p <= 19:
        return []
    if p <= 25:
        return [(['arch1', 'arch2', 'arch2', 'arch3', 'arch3', 'arch3'][p - 20], [0, 0, 0, 0, 0, 0][p - 20])]
    return [[('arch3', 2)], [('arch3', 3), ('up', 5)], [('arch3', 4), ('up', 3)], [('up', 2)], [('up', 1)], [('up', 0)]][p - 26]


def foam(T, cx, wl, half, p, strength=1.0, seed=41):
    """White water round the stock where it leaves the water: a low ragged collar on the waterline, wider than the stock, a few loose flecks a row above, changing slowly."""
    for dx in range(-half - 1, half + 2):
        x = cx + dx
        u = vn(x / 1.3 + 0.0, p / 3.0, 1.0, seed)
        edge = abs(dx) / (half + 1.0)
        if u > 0.25 + 0.55 * edge:
            T.dot(x, wl, 'ma_foam', whole(5.4 + 2.8 * strength * (1 - edge) + 1.0 * (u > 0.7), 2))
        if abs(dx) > 1 and vn(x / 1.1, p / 3.0 + 5, 1.0, seed + 1) > 0.78 - 0.1 * strength:
            T.dot(x, wl - 1, 'ma_foam', 6.0)


# water off the flukes: (first pose, column in the tail sprite, row in the sprite where it leaves, rows it falls): a thread under the right lobe, a drop or two off the left; slow, one row a pose
DROPS = {
    True: [(28, 16, 4, 9), (30, 4, 4, 10), (31, 17, 3, 10), (0, 15, 5, 9), (2, 3, 3, 11), (3, 16, 4, 10), (5, 5, 4, 10)],
    False: [(28, 10, 4, 6), (30, 2, 2, 7), (31, 11, 3, 7), (1, 10, 4, 6), (3, 2, 2, 8), (5, 3, 3, 7)],
}


# where water pours off the lobes in threads to the sea: columns of the tail sprite, unlike on the two sides
THREADS = {True: [(4, 0, 2), (16, 1, 5)], False: [(10, 1, 2)]}      # (column, phase, longest reach in rows)


def threads(T, art, x0, wl, p, vis):
    """Water pouring off the lobes' lower edges in broken 1 px threads down to the waterline, the breaks sliding down a row a pose."""
    top = wl - len(vis) + 1
    for col, ph, reach in THREADS[art]:
        low = max((j for j, r in enumerate(vis) if col < len(r) and r[col] != '.'), default=None)
        if low is None:
            continue
        for y in range(top + low + 1, min(wl, top + low + 1 + reach)):
            if (y - p + ph) % 3:
                T.dot(x0 + col, y, 'ma_foam', 6.8 if (y - p + ph) % 3 == 1 else 5.8)


def drops(T, art, x0, wl, p, top):
    """The drops falling from the lobes: each one row a pose, a pale fleck on the dark water, gone at the waterline; `top` the row the sprite's first row stands on this pose."""
    for p0, col, row, fall in DROPS[art]:
        age = (p - p0) % BEATS
        if age >= fall:
            continue
        y = top + row + age
        if y >= wl:
            continue
        T.dot(x0 + col, y, 'ma_foam', 7.4 if age < 2 else 6.6)
        if age == 0:
            T.dot(x0 + col, y - 1, 'ma_foam', 5.6)


def slick(T, cx, wl, rx, p, start=12, last=19):
    """The smooth patch the flukes leave on the swell: a calm oval of a little lighter water, fading out over the quiet poses."""
    if not (start <= p <= last):
        return
    k = 1.0 - (p - start) / float(last - start + 1)
    on = (((XX - cx) / rx) ** 2 + ((YY - wl - 0.4) / 1.5) ** 2 < 1) & T.isa('ma_sea')
    if on.any():
        m = float(np.mean(T.step[on]))
        T.step[on] = whole(np.clip(m + 0.6 * k + (T.step[on] - m) * (1 - 0.7 * k), 0, 10), 4)


def whale(T, art, x0, wl, p):
    """Lay the whale at pose p, its water and its slick. Returns the sprites shown."""
    shown = whale_at(p)
    W = len(TAIL[art]['up'][0])
    cx = x0 + W // 2
    for kind, sunk in shown:
        rows = TAIL[art][kind]
        vis = rows[:len(rows) - sunk] if sunk else rows
        if not vis:
            continue
        arch = kind.startswith('arch')
        ax = x0 + (ARCH_AT[art][kind] if arch else 0)
        T.sprite(vis, ax, wl, TAIL_INK, flip=arch)
        if kind == 'up':
            foam(T, cx, wl, 3 if sunk < 8 else W // 2 if sunk < 12 else 4, p, strength=1.0 if sunk < 8 else 0.7 if sunk < 12 else 0.35)
            drops(T, art, x0, wl, p, wl - len(vis) + 1)
            if p <= 12 or p >= 27:
                threads(T, art, x0, wl, p, vis)
        else:
            w = len(rows[0])
            T.dot(ax + 1, wl, 'ma_foam', 6.0)
            T.dot(ax + w - 2, wl, 'ma_foam', 5.4)
    if 19 <= p <= 23:
        col, up = BLOW_AT[art]
        b = BLOW[p - 19]
        T.sprite(b, x0 + ARCH_AT[art]['arch2'] + col - len(b[0]) // 2, wl - up, BLOW_INK)
    slick(T, cx, wl, W // 2 + 1, p)
    return shown


# ---- the shearwaters: long stiff straight wings held out, 11 px across (1.1 m about 8 m away), never bent into a V, M or W. d the dark brown-grey upper side, D its lit edge, w the pale
# belly and underwing, W its sunlit part, g the underwing's dark-edged tip, k the dark cap and bill. Flying to the right. Three hand-drawn poses, never rotated: climbing with the dark back toward
# us (right wing up), gliding level at the top of the arc, and banking down (left wing up): its dark back toward us while it is against the sky or the white boat ('shear'), its pale underside
# flashing once it is below the boat's waterline, over open water ('bank').
BIRD = {
    'climb': ['.........dd',
              '.....dDddd.',
              '.dddDDDk...',
              'dd..d......'],
    'glide': ['.....Dk....',
              '.ddddDDdddd',
              'd..dd.....d'],
    'bank': ['.gw........',
             '...wwwgk...',
             '....wWWwwg.',
             '.........wd'],
    'shear': ['dDd........',
              '...dddDk...',
              '....dDDddd.',
              '.........dd'],
}
BIRD_INK = {'d': ('ma_goose', 1.8), 'D': ('ma_goose', 3.6), 'w': ('ma_gull', 9.0), 'W': ('ma_gull', 9.8), 'g': ('ma_gull', 6.0), 'k': ('ma_whale', 1.0)}

# each bird: (offset along a 96-column lap, its distance in m, lowest and highest flight in m above the sea). Both fly to the right, half a lap apart, each in one wide low arc a lap: skimming in
# from the left, climbing above the horizon against the gold sky, and shearing back down to skim off to the right.
BIRDS = {
    True: [(0, 8.0, 1.2, 6.6), (48, 8.6, 1.6, 6.0)],
    False: [(8, 7.0, 1.8, 5.3), (56, 7.4, 2.2, 5.2)],
}

TOP, DROP = 0.3, 0.2   # the arc peaks 0.3 of the way along the lap and shears back down to the water over the next 0.2; the rest is a long low skim, banked, the pale underside showing


def birds(T, art, cam, p):
    for off, z, lo, hi in BIRDS[art]:
        u = (off + 3 * p) % 96
        x = u - 16
        s = (u + 0.5) / 96.0
        q = 0.5 * s / TOP if s < TOP else 0.5 + 0.5 * (s - TOP) / DROP if s < TOP + DROP else 1.0
        h = lo + (hi - lo) * 0.5 * (1 - np.cos(2 * np.pi * q))
        slope = np.sin(2 * np.pi * q)
        kind = 'climb' if slope > 0.45 else 'bank' if slope < -0.25 or h < lo + 0.3 * (hi - lo) else 'glide'
        row = cam.row(h, z)
        if kind == 'bank' and row < PLAN[art]['boat'][1] + 2:
            kind = 'shear'
        rows = BIRD[kind]
        body = 2 if kind == 'climb' else 1
        y = int(round(row)) + len(rows) - 1 - body
        T.sprite(rows, x, y, BIRD_INK)


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(72.0, 20, 5.0),
        sky=[(0, 3.0), (8, 4.6), (14, 6.2), (20, 7.6)],
        glow=(53, 11, 18, 1.8),
        sun=(53, 10, 2.9),
        streaks=[(4, 20, 7, 4.2), (34, 46, 4, 4.2)],
        sea=dict(foot=63, far=5.6, near=1.8),
        glint=dict(cx=53, half=(1.0, 9.0)),
        boat=(26, 30),
        whale=(3, 42),
    ),
    False: dict(
        cam=(56.0, 34, 5.0),
        sky=[(0, 4.4), (20, 4.6), (28, 5.6), (34, 7.0)],
        glow=(59, 27, 14, 1.6),
        sun=(59, 27, 2.6),
        streaks=[],
        sea=dict(foot=63, far=5.6, near=1.8),
        glint=dict(cx=59, half=(0.8, 5.5)),
        boat=(30, 40),
        whale=(10, 48),
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], ramp='ma_gold', glow=P['glow'])
    streaks(T, P['streaks'])
    sun(T, *P['sun'])
    water, _ = sea(T, cam, p=p, **P['sea'])
    glitter(T, cam, P['glint']['cx'], 63, p, half=P['glint']['half'], only=water)
    bx, bw = P['boat']
    boat_mirror(T, art, bx, bw, p)
    boat(T, art, bx, bw)
    wx, ww = P['whale']
    whale(T, art, wx, ww, p)
    birds(T, art, cam, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'whale')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_gold', i / 10))) for t in TEXT for i in range(43, 101)) >= 4.55
    skies = {'stellwagen gold': [(y, pk.shade('ma_gold', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
