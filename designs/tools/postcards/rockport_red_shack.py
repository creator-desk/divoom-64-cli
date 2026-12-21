"""rockport-red-shack: the red fishing shack hung with buoys on its granite wharf at Rockport, boats on the mud at low tide, a painter packing up, gulls; Massachusetts, on a 64x64 LED panel.

The picture. Low autumn sun on Rockport's inner harbour at low tide, seen from down on the harbour floor rather than across the water: the granite wharf rises before us, its face of rounded blocks
with slanting cracks, dry and pink-grey above the tide line, dark and wet below it, rockweed hanging at its foot. On it stands the red shack, its near gable end turned to the sun low on the
right and lit warm, its long front in softer light, its grey roof rising to the ridge. Lobster buoys of unlike sizes and colours hang on short ropes in a loose cluster on the gable end and the front,
each throwing a small shadow to the left. Beyond the wharf's far end, the far side of the harbour, low and hazed against the sun. On the mud a small lobster boat sits on its keel at the wharf's foot, bow lifted, and a dory lies
pressed into the mud near us; pools hold the sky, stones lie wet. To the right a painter on the gravel finishes at a field easel, a box at their feet. Gulls cross the sky; one stands on a stone.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The painter makes a last stroke or two, steps back to look, lifts the canvas off the easel, bends to lay it in the
box and shuts the lid, folds the easel's legs and stands holding it, looking at the shack; then sets it all up again for the next loop. Two gulls cross the sky, a lap of the panel a loop each, the
other way from each other, their wings beating in their own orders. The standing gull looks round once. Frame 0: the painter at the easel, the canvas on it.

The face. The sky holds the clock; the shack stands low under it, its peak on row 26 or below, and everything that moves is below row 28.

Scale (a person 1.7 m; a herring gull 1.4 m across). One pinhole camera per version, the eye 1.7 m above the harbour floor and level, so the painter's head stands on the horizon. Art: horizon on
row 40, f 70 px; the wharf 18-24 m away, its face 3.5 m high (10 rows at the far end, 19 at the near), the shack on it with eaves 4 m and ridge 6.5 m above the capstones (3.1-4.5 px a metre); the
lobster boat at the wharf's foot, 6.5 m long (25 px); the dory 13 m away (4.5 m, 21 px); the painter 10.8 m away (11 rows), the easel 1.6 m (10 rows); the gulls 6-9 px across. Face: horizon on
row 47; the same at about 0.65 of the size, the painter 11 rows on the near gravel.

Ramps: the ma_* ramps and text pairs of the opener (salem_halloween_street.py), and three of Rockport's own: ma_rockport_sky (clear autumn blue overhead through a rose haze to low gold),
ma_rockport_mud (wet harbour mud with the sky's sheen) and ma_rockport_weed (rockweed)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rockport-red-shack'
FRAMES, SPEED = 48, 200
META = {"title": "The Red Shack", "category": "creative",
        "description": "The red fishing shack on its granite wharf at Rockport in low autumn sun: buoys hang on its wall, boats sit on the mud at low tide, a painter packs up an easel and gulls "
                       "wheel overhead. #massachusetts #harbor #pixelart"}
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
    # ---- Rockport's own
    # low autumn sun sky: clear blue overhead (0-3), pale blue (4-5), a rose haze (6), peach (7-8), low gold (9-10)
    'ma_rockport_sky': pk.make_ramp(['#2A5A9E', '#4C82C2', '#8CB2DA', '#CEC6D6', '#F2CAA6', '#FFE4B2']),
    # wet harbour mud at low tide: plum-brown shade (0-2), grey-brown mud (3-5), the sky's sheen on it (6-8), glint (9-10)
    'ma_rockport_mud': pk.make_ramp(['#1E1820', '#3A2E30', '#5C4C48', '#867264', '#B4A08C', '#E6D8C0']),
    # rockweed: dark olive (0-2), olive brown (3-5), amber (6-8), pale gold (9-10)
    'ma_rockport_weed': pk.make_ramp(['#1A1A12', '#363218', '#5E5420', '#8C7A2C', '#BCA24C', '#E8D490']),
})
FINE = ('ma_sunrise', 'ma_day', 'ma_gold', 'ma_sunset', 'ma_dusk', 'ma_night', 'ma_fog', 'ma_rain', 'ma_sea', 'ma_sea_green', 'ma_river', 'ma_pond', 'ma_marsh',
        'ma_rockport_sky')   # quarter steps; the others in half steps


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
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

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


def glow(T, x, y, reach, lift, only=None):
    """Light from a source at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


# ---- sky and the far harbour

def sky(T, stops, ramp='ma_rockport_sky', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), the low sun's haze off one side (no disc)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_shore(T, F):
    """The far side of the harbour beyond the wharf's end, low against the sun: a low headland of dark woods with a few small grey houses on it, hazed; a strip of channel water under it at low tide
    catching the sky. F: dict(x1, line (x, row) skyline, foot (the waterline row), houses [(x, w, h)], water (row0, row1))."""
    top = np.round(curve(F['line'], XX))
    land = (XX <= F['x1']) & (YY >= top) & (YY <= F['foot'])
    T.put(land, 'ma_pine', whole(3.4 + 0.8 * (vn(XX / 1.5, YY / 1.5, 1.0, 31) > 0.6), 2))
    for x, w, h, ramp in F['houses']:
        b = int(F['foot'])
        T.put(box(x, b - h + 1, x + w - 1, b), ramp, 5.0 if ramp != 'ma_shack_red' else 4.4)
        T.put(box(x, b - h, x + w - 1, b - h), 'ma_slate', 3.6)
        T.put(box(x + w - 1, b - h + 1, x + w - 1, b), ramp, 3.6 if ramp != 'ma_shack_red' else 3.4)
    r0, r1 = F['water']
    wat = (XX <= F['x1'] + 2) & (YY >= r0) & (YY <= r1)
    T.put(wat, 'ma_sea_green', whole(6.6 - 1.2 * (YY - r0) / max(1, r1 - r0) + 0.9 * (vn(XX / 5, YY, 1.0, 33) > 0.7), 4))


# ---- the harbour floor at low tide

def harbour_mud(T, M, foot):
    """Wet harbour mud from the wharf's foot (and the channel's edge beyond it) to the panel's foot: grey-brown, darker and wetter at the wall, long level sheens of sky, a few ragged pools that
    mirror the sky with a dark near edge and current lines, stones and rockweed laid on later. M: dict(from_row beyond the wharf, end, pools [(x, y, rx, ry)])."""
    on = ((XX >= M['end']) & (YY > np.round(foot))) | ((XX < M['end']) & (YY >= M['from_row']))
    t = np.clip((YY - 40) / 24.0, 0, 1)
    near_wall = np.clip(1 - (YY - foot) / 3.0, 0, 1) * (XX >= M['end'])
    sheen = (vn(XX / 12.0, YY / 1.1, 1.0, 41) > 0.64) & (YY > foot + 2)
    tone = 3.6 - 0.6 * t + 0.7 * (vn(XX / 2.5, YY / 1.5, 1.0, 43) - 0.5) - 1.2 * near_wall + 1.2 * sheen
    T.put(on, 'ma_rockport_mud', whole(tone, 2))
    for x, y, rx, ry in M['pools']:
        d = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.35 * (vn(XX * 1.3, YY * 1.3, 1.0, 47 + x) - 0.5)
        pool = on & (d < 1)
        # the sky high overhead in the pool, blue, a little paler toward its far edge, a current line or two, the near edge dark
        refl = 3.6 - 1.0 * (YY - (y - ry)) / max(1.0, 2 * ry) + 0.8 * ((vn(XX / 4, YY, 1.0, 53) > 0.72))
        T.put(pool, 'ma_rockport_sky', whole(refl, 4))
        edge = pool & ~np.roll(pool, -1, 0)
        T.put(edge, 'ma_rockport_mud', 1.6)
    return on


def stones(T, S):
    """Wet stones lying on the mud, (x, y foot, w, h): rounded, the top lit from the low sun on the left, a dark wet foot, one shine pixel; rockweed draped over some."""
    for i, (x, y, w, h, weed) in enumerate(S):
        u, v = (XX - (x + w / 2.0 - 0.5)) / (w / 2.0), (YY - (y - h / 2.0 + 0.5)) / (h / 2.0)
        on = (u * u + v * v < 1.15) & (YY <= y)
        own = 0.6 * u - 0.8 * v
        T.put(on, 'ma_granite', whole(4.4 + 1.6 * (own > 0.35) - 1.4 * (own < -0.45), 2))
        T.dot(x + w // 2, y - h + 1, 'ma_granite', 7.6)
        T.put(box(x, y + 1, x + w - 1, y + 1) & (T.step >= 0), 'ma_rockport_mud', 1.4)
        if weed:
            wm = on & (v > 0.0) & (vn(XX * 1.7, YY, 1.0, 61 + i) > 0.42)
            T.put(wm, 'ma_rockport_weed', whole(3.6 + 1.6 * (own > 0.2), 2))


# ---- the granite wharf

def wharf(T, W, seed=21):
    """The granite wharf seen from the harbour floor: its face from the capstones (`top`, a clear slope, nearer to the right) down to the mud (`foot`). Rounded blocks of unlike sizes in loose
    courses whose joints slant and wander, some joints faint, so it never reads as a grid; a few long slanting cracks through the blocks. Dry and pink-grey above the tide line, darker and wet below it,
    a pale ragged barnacle line and hanging rockweed at the foot. The wharf's far end, in shade, on the left. Returns the face's mask and the top line."""
    rng = np.random.default_rng(seed)
    top, foot = curve(W['top'], XX), curve(W['foot'], XX)
    x0 = W['end']
    on = (XX >= x0) & (YY >= np.round(top)) & (YY <= np.round(foot))
    span = np.maximum(foot - top, 1.0)
    v = (YY + 0.5 - top) / span
    # blocks: one rounded granite block round each of a scatter of centres laid in loose courses (each course its own height and drift, centres jittered), so the joints slant and wander;
    # each block lit on its upper and sunward (right) side, shaded below and to the left, its corners rounded off into the joints; about a third of the joints left faint
    cen = []
    vv = 0.0
    while vv < 1.08:
        hgt = rng.uniform(0.13, 0.22)
        xs = x0 - rng.uniform(0, 4)
        while xs < N + 6:
            scale = 3.0 + 2.6 * (xs - x0) / max(1.0, N - x0)
            cen.append((xs + rng.uniform(-1.0, 1.0), vv + hgt / 2 + rng.uniform(-0.04, 0.04), scale))
            xs += scale * rng.uniform(1.1, 2.3)
        vv += hgt
    cx = np.array([c[0] for c in cen])
    cv = np.array([c[1] for c in cen])
    cy = curve(W['top'], cx) + cv * (curve(W['foot'], cx) - curve(W['top'], cx))
    d = np.stack([np.hypot((XX + 0.5 - x) / 1.7, YY + 0.5 - y) for x, y in zip(cx, cy)])
    order = np.argsort(d, axis=0)
    i1, i2 = order[0], order[1]
    d1 = np.take_along_axis(d, i1[None], 0)[0]
    d2 = np.take_along_axis(d, i2[None], 0)[0]
    gap = d2 - d1
    base = 5.4 + 1.2 * _hash(i1.astype(float), 0 * XX, seed)
    ox = (XX + 0.5 - cx[i1]) / 1.7
    oy = YY + 0.5 - cy[i1]
    r = np.maximum(np.hypot(ox, oy), 1e-3)
    facing = (0.55 * ox - 0.85 * oy) / r                       # toward the sun up and to the right
    rim = gap < 1.6
    tone = base + 0.25 * (vn(XX / 1.2, YY / 1.2, 1.0, seed) - 0.5) + 0.9 * rim * (facing > 0.3) - 1.0 * rim * (facing < -0.3)
    deep = _hash(np.minimum(i1, i2).astype(float), np.maximum(i1, i2).astype(float), seed + 1) > 0.33
    crack = (gap < 0.75) & deep
    tone = np.where(crack, base - 2.6, tone)
    tone = np.where((gap < 0.75) & ~deep, base - 1.0, tone)
    # long slanting cracks through the blocks
    for (xa, va, xb, vb) in W['cracks']:
        for s in np.linspace(0, 1, 40):
            x = xa + (xb - xa) * s
            vv = va + (vb - va) * s
            xi = int(round(x))
            if 0 <= xi < N:
                yi = int(round(curve(W['top'], xi) + vv * (curve(W['foot'], xi) - curve(W['top'], xi))))
                if 0 <= yi < N and on[yi, xi]:
                    tone[yi, xi] = min(tone[yi, xi], 3.2)
    wet = ease((v - W['tide']) / 0.10)
    tone = tone - 2.0 * wet - 0.4 * np.clip(v - W['tide'], 0, 1)
    T.put(on, 'ma_granite', whole(tone, 2))
    # the capstones' top edge, lit
    T.put(on & (YY == np.round(top)), 'ma_granite', 7.6)
    # the barnacle line, a pale broken row just under the tide
    bar = on & (np.abs(v - W['tide'] - 0.03) * span < 0.6) & (vn(XX * 1.5, YY, 1.0, seed + 9) > 0.45)
    T.put(bar, 'ma_granite', 6.8)
    # rockweed hanging at the foot: ragged strands of unlike length, a darker heart, paler tips toward the sun
    hang = 2.0 + 3.2 * vn(XX / 1.6, 0 * XX, 1.0, seed + 11) + 1.0 * (_hash(XX, 0 * XX, seed + 12) > 0.6)
    weed = (XX >= x0) & (YY > foot - hang) & (YY <= np.round(foot) + 1)
    T.put(weed, 'ma_rockport_weed', whole(2.6 + 1.2 * (vn(XX * 1.4, YY / 2, 1.0, seed + 13) > 0.55) + 1.4 * (YY < foot - hang + 1.2), 2))
    # the wharf's far end, turned away from the sun
    end_on = (XX >= x0 - W['end_w']) & (XX < x0) & (YY >= np.round(curve(W['top'], x0) + 0.5 * (x0 - XX))) & (YY <= np.round(curve(W['foot'], x0) - 0.3 * (x0 - XX)))
    T.put(end_on, 'ma_granite', whole(3.6 - 1.2 * wet[:, int(x0)][:, None] * np.ones((1, N)) + 0.4 * (vn(XX, YY / 2, 1.0, seed + 15) - 0.5), 2))
    T.put(end_on & (YY == np.round(curve(W['top'], x0) + 0.5 * (x0 - XX))), 'ma_granite', 5.4)
    return on | end_on, top


# ---- the red shack

def shack(T, S, top):
    """The red fishing shack on the wharf, seen from below and to the side: the near gable end turned to the low sun on the right and lit, the long front in softer light, the roof's plane seen rising to the ridge.
    S: front (x0, x1), eave rows at x0 and x1, the gable end's width g and the drop of its far eave, the peak (x, row); door (x, w, h), window (x, y, w, h), loft (x, y, w, h) on the gable end,
    buoys [(x, y, kind, main, band)]. The walls run down behind the wharf's capstones. Returns the shack's mask."""
    x0, x1 = S['x0'], S['x1']
    e0, e1 = S['eave']
    g, drop = S['g'], S['drop']
    px, py = S['peak']
    b0, b1 = curve(top, x0) + 3, curve(top, x1 + g) + 3
    eave_at = lambda x: e0 + (e1 - e0) * (x - x0) / (x1 - x0)
    front = poly([(x0, b0), (x0, e0), (x1 + 0.5, e1), (x1 + 0.5, b1)])
    end = poly([(x1 + 0.5, e1), (px, py), (x1 + g, e1 + drop), (x1 + g, b1), (x1 + 0.5, b1)])
    dx, dy = px - (x1 + 0.5), py - e1
    roof = poly([(x0 - 1.0, e0 + 0.2), (x1 + 0.5, e1), (px, py - 0.4), (x0 - 1.0 + dx, e0 + 0.2 + dy)]) & ~end
    # walls: shingle courses every second row, faintly staggered, a few darker joints; the eave's shadow on the front wall
    course = ((YY - np.round(eave_at(XX))) % 2 == 0) & (vn(XX / 2.0, YY, 1.0, 71) > 0.5)
    under = YY - eave_at(XX)
    ftone = 4.2 + 0.3 * (vn(XX / 3.0, YY / 2.0, 1.0, 73) - 0.5) - 0.6 * course - 1.8 * (under < 1.5) - 0.8 * ((under >= 1.5) & (under < 2.5))
    ftone = ftone + 0.6 * np.clip((XX - x0) / max(1.0, x1 - x0), 0, 1)           # warmer toward the sunny corner
    T.put(front, 'ma_shack_red', whole(ftone, 2))
    eunder = YY - (e1 + drop * (XX - x1) / g)
    T.put(end, 'ma_shack_red', whole(7.0 - 0.6 * course + 0.2 * (vn(XX, YY / 2, 1.0, 75) - 0.5) - 1.0 * ((eunder > -0.5) & (eunder < 1.0)), 2))
    T.put(front & (XX == x1), 'ma_shack_red', 7.4)                                 # the sunny corner board
    # the roof: grey shingle lit low by the sun, darker toward the ridge, a bright ridge edge against the sky, the rakes dark
    rv = np.clip((YY - (py + (e0 - e1) * (x1 - XX) / (x1 - x0))) / max(1.0, e1 - py), 0, 1)
    T.put(roof, 'ma_slate', whole(4.6 - 1.0 * (1 - rv) + 0.4 * ((YY % 2 == 0) & (vn(XX / 2, YY, 1.0, 77) > 0.55)), 2))
    ridge = roof & ~np.roll(roof, 1, 0)
    T.put(ridge, 'ma_slate', 6.0)
    T.put(roof & (np.abs(YY - eave_at(XX)) < 0.5), 'ma_slate', 2.6)              # the eave's dark edge
    rake = end & ~np.roll(end, 1, 0) & (YY < e1 + drop * (XX - x1) / g - 0.5)
    T.put(rake, 'ma_slate', 2.4)
    # door, window, loft
    if S.get('door'):
        x, w, h = S['door']
        bot = int(round(curve(top, x + w / 2))) - 1
        T.put(box(x, bot - h, x + w - 1, bot), 'ma_shack_red', 2.8)
        T.put(box(x, bot - h, x, bot), 'ma_shack_red', 4.2)
        T.put(box(x + w // 2, bot - h + 1, x + w // 2, bot), 'ma_shack_red', 2.0)
    if S.get('window'):
        x, y, w, h = S['window']
        T.put(box(x, y, x + w - 1, y + h - 1), 'ma_slate', 2.2)
        T.put(box(x, y, x + w - 1, y), 'ma_slate', 3.4)                         # the sky's glint along the top of the pane
    if S.get('loft'):
        x, y, w, h = S['loft']
        T.put(box(x, y, x + w - 1, y + h - 1), 'ma_slate', 2.2)
        T.put(box(x, y, x + w - 1, y), 'ma_slate', 3.4)
    for b in S['buoys']:
        buoy(T, *b)
    return front | end | roof


# buoys, hand-drawn: m main colour, M its lit side, q its shade, b the band, B the band lit, s the spindle (wood)
BUOYS = {
    'spar': ['MM', 'Mm', 'BB', 'Mq', 'Mq', '.s'],
    'fat': ['.Mm.', 'MMmq', 'BBbq', 'MMmq', '.mq.', '.s..'],
    'small': ['Mm', 'Bq', 'mq'],
    'egg': ['.M.', 'MMq', 'Mmq', 'BBb', '.q.'],
    'long': ['Mq', 'Mq', 'Mq', 'Bb', 'Mq', 's.'],
    'ball': ['MMq', 'Mmq', '.q.'],
}


def buoy(T, x, y, kind, main, band=None, rope=1):
    """A lobster buoy hanging on the wall from a nail on a short rope, (x, y) its top-left: `main` and `band` (ramp, step); its shadow falls on the wall down and to the left, away from the sun on the right."""
    rows = BUOYS[kind]
    band = band or main
    h, w = len(rows), max(len(r) for r in rows)
    sh = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.':
                xx, yy = x + i - 1, y + j + 1
                if 0 <= xx < N and 0 <= yy < N:
                    sh[yy, xx] = True
    T.lift(sh & T.isa('ma_shack_red'), -1.6)
    for r in range(rope):
        T.dot(x + w // 2 - (w > 2), y - 1 - r, 'ma_wood', 4.6)
    T.sprite(rows, x, y + h - 1, {'m': main, 'M': (main[0], main[1] + 1.2), 'q': (main[0], main[1] - 1.4), 'b': band, 'B': (band[0], band[1] + 1.0), 's': ('ma_wood', 5.2)})


# ---- boats on the mud

def hull_mask(x0, x1, sheer, bottom):
    """The pixels between a hull's sheer line and its bottom line, both callables of x, from column x0 to x1."""
    s, b = sheer(XX + 0.5), bottom(XX + 0.5)
    return (XX >= x0) & (XX <= x1) & (YY + 0.5 >= s) & (YY + 0.5 <= b), s, b


def dory(T, D):
    """A dory lying on the mud, heeled a little toward us so its far gunwale and dark inside show: a high raked bow on the left, a narrow transom on the right, a flat bottom pressed into the mud,
    painted buff-green with a pale gunwale and a red-brown bottom. D: dict(x0, x1, base (the bottom's row), deep (rows from sheer to bottom amidships), rise (the ends' rise)). Its wet shadow falls
    to the right."""
    x0, x1, base, deep, rise = D['x0'], D['x1'], D['base'], D['deep'], D['rise']
    L = x1 - x0
    u = lambda x: np.clip((x - x0) / L, 0, 1)
    sheer = lambda x: base - deep - rise * ((2 * u(x) - 1) ** 2) - 0.8 * rise * np.clip(1 - u(x) / 0.12, 0, 1) - 0.6 * (u(x) < 0.5) * (0.5 - u(x))
    rake = lambda x: np.clip(1 - u(x) / 0.18, 0, 1)
    bottom = lambda x: base - deep * 0.85 * rake(x) ** 1.2 - 0.6 * np.clip((u(x) - 0.92) / 0.08, 0, 1) * deep
    on, s, b = hull_mask(x0, x1, sheer, bottom)
    depth = np.clip((YY + 0.5 - s) / np.maximum(b - s, 1), 0, 1)
    T.put(on, D.get('ramp', 'ma_cloth_green'), whole(D.get('paint', 4.2) + 0.8 * (depth < 0.45) - 1.2 * (depth > 0.8) + 0.8 * (XX > x1 - 0.3 * L), 2))
    gun = on & (YY + 0.5 - s < 1.0)
    T.put(gun, 'ma_clapboard', 7.4)
    low = on & (b - (YY + 0.5) < 1.0) & (XX > x0 + 0.2 * L)
    T.put(low, 'ma_brick', 3.0)
    # the far gunwale and the dark inside, over the middle
    inside = (XX >= x0 + 0.16 * L) & (XX <= x1 - 0.08 * L) & (YY + 0.5 < s) & (YY + 0.5 >= s - D.get('open', 1.2) * np.sin(np.pi * u(XX + 0.5)) - 0.2)
    T.put(inside, 'ma_wood', 3.4)
    far = inside & ~np.roll(inside, 1, 0)
    T.put(far, 'ma_clapboard', 5.6)
    # wet shadow on the mud to the right of the hull and under its bottom
    shade = (XX > x0 + 2) & (XX <= x1 + 3) & (YY >= base) & (YY <= base + 1) & ~on
    T.lift(shade & T.isa('ma_rockport_mud'), -1.6)
    return on | inside


def lobster_boat(T, B):
    """A small lobster boat sitting on its keel in the mud at low tide, bow on the left and lifted a little: a navy hull, one white boot stripe, a red-brown bottom out of the water, a pale gunwale;
    a white wheelhouse forward of amidships, no taller than the hull is deep, with one wide pane and one narrow (no bar across), its roof a dark plank; no mast, no name.
    B: dict(x0, x1, keel (row at the stern), sheer0, sheer1 (rows at bow and stern), cabin (x, w, h), pitch (rows the keel rises to the bow))."""
    x0, x1 = B['x0'], B['x1']
    L = x1 - x0
    u = lambda x: np.clip((x - x0) / L, 0, 1)
    pitch = B['pitch']
    sheer = lambda x: B['sheer0'] + (B['sheer1'] - B['sheer0']) * u(x) ** 0.7
    keel = lambda x: B['keel'] - pitch * (1 - u(x)) - 4.0 * np.clip(1 - u(x) / 0.2, 0, 1) ** 1.6
    on, s, b = hull_mask(x0, x1, sheer, keel)
    depth = np.clip((YY + 0.5 - s) / np.maximum(b - s, 1), 0, 1)
    T.put(on, 'ma_hull', whole(2.2 + 1.0 * (XX > x0 + 0.7 * L) - 0.6 * (depth > 0.3), 2))
    T.put(on & (YY + 0.5 - s < 1.0) & (XX < x1), 'ma_clapboard', 7.2)              # the gunwale, stopping short of the transom
    stripe = on & (np.abs(depth - B.get('stripe', 0.56)) * np.maximum(b - s, 1) < 0.5)
    T.put(stripe, 'ma_clapboard', 6.4)
    T.put(on & (depth > B.get('stripe', 0.56) + 0.5 / np.maximum(b - s, 1)), 'ma_brick', whole(3.2 + 0.8 * (XX > x0 + 0.7 * L), 2))
    # the wheelhouse
    cx, cw, ch = B['cabin']
    deck = int(round(float(sheer(cx + cw / 2))))
    T.put(box(cx, deck - ch, cx + cw - 1, deck - 1), 'ma_clapboard', 5.6)
    T.put(box(cx + cw - 2, deck - ch, cx + cw - 1, deck - 1), 'ma_clapboard', 7.4)
    T.put(box(cx + 1, deck - ch + 1, cx + 3, deck - ch + 1), 'ma_slate', 1.6)           # the wide pane
    T.dot(cx + 5, deck - ch + 1, 'ma_slate', 1.6)                                     # the narrow pane
    T.dot(cx + 1, deck - ch + 1, 'ma_rockport_sky', 5.4)
    T.put(box(cx - 1, deck - ch - 1, cx + cw, deck - ch - 1), 'ma_slate', 2.4)          # the roof
    # where the keel and bilge press into the mud: a dark wet ring, the shadow to the right
    rest = (XX >= x0 + 0.25 * L) & (XX <= x1) & (np.abs(YY + 0.5 - b) < 1.0) & ~on
    T.lift(rest & T.isa('ma_rockport_mud'), -1.6)
    return on


# ---- the painter, the easel and the box

# The painter, 11 rows (1.7 m), plain modern clothes: a dark green field jacket, jeans, boots, short pale grey hair, the head in profile with one eye pixel and the nose. Drawn facing left
# and shown mirrored, facing right toward the easel and the low sun, which lights the face and front.
# h hair, H hair's lit edge, s skin, n skin lit, N the nose, e the eye, c jacket, C its lit front, d its shade, f hand, b the brush, p jeans, P jeans lit, k boots
PAINTER = {
    'paint': ['...hhh.',
              '..Neshh',
              '...nsh.',
              '..CCcd.',
              'bfCCcd.',
              '..CCcd.',
              '..Cccd.',
              '..PPpp.',
              '..P..p.',
              '..P..p.',
              '.kk.kk.'],
    'dab': ['...hhh.',
            '..Neshh',
            '...nsh.',
            '..CCcd.',
            '.fCCcd.',
            'b.CCcd.',
            '..Cccd.',
            '..PPpp.',
            '..P..p.',
            '..P..p.',
            '.kk.kk.'],
    'look': ['...hhh.',
             '..Neshh',
             '...nsh.',
             '..CCcd.',
             '..CCcd.',
             '..CCcd.',
             '..fccd.',
             '..PPpp.',
             '..P.p..',
             '..P.p..',
             '.kk.kk.'],
    'hold': ['...hhh.',
             '..Neshh',
             '...nsh.',
             '..CCcd.',
             '.fCCcd.',
             '..CCcd.',
             '..Cccd.',
             '..PPpp.',
             '..P..p.',
             '..P..p.',
             '.kk.kk.'],
    'bend': ['.......',
             '.......',
             '....hhh',
             '...Neshh',
             '....nshd',
             '...CCccd',
             '..fCCcd.',
             '...PPpp.',
             '...P.pp.',
             '...P..p.',
             '..kk.kk.'],
    'carry': ['...hhh.',
              '..Neshh',
              '...nsh.',
              '..CCcd.',
              '.fCCcd.',
              '..CCcd.',
              '..Cccd.',
              '..PPpp.',
              '..P..p.',
              '..P..p.',
              '.kk.kk.'],
}


def painter_ink(skin, hair, jacket):
    return dict(h=('ma_hair', hair), s=('ma_skin', skin), n=('ma_skin', skin + 1.2), N=('ma_skin', skin + 2.0), e=('ma_hair', 0.0),
                c=(jacket[0], jacket[1]), C=(jacket[0], jacket[1] + 1.4), d=(jacket[0], jacket[1] - 1.0), f=('ma_skin', skin + 1.4), b=('ma_wood', 1.4),
                p=('ma_denim', 2.0), P=('ma_denim', 3.2), k=('ma_steel', 0.8))


def leg(T, a, b, ramp, step, only=None):
    """A thin straight wooden leg from a=(x, row) to b, one pixel a row."""
    (xa, ya), (xb, yb) = a, b
    for y in range(int(ya), int(yb) + 1):
        x = xa + (xb - xa) * (y - ya) / max(1, yb - ya)
        if only is None or only(y):
            T.dot(x, y, ramp, step)


def easel(T, x, foot, state):
    """A folding field easel seen from the side, 1.6 m (10 rows): `canvas` its two legs open in a narrow inverted V with the canvas (3 x 5, its painted face turned three-quarter to us) hung below
    the apex; `open` the same with no canvas; `half` the legs closing; `shut` folded to one slanted bundle. The legs meet only at the apex: never a cross."""
    ax, ay = x + 3, foot - 9
    if state == 'shut':
        leg(T, (ax, ay), (x + 4, foot), 'ma_wood', 8.6)
        leg(T, (ax - 1, ay + 1), (x + 3, foot), 'ma_wood', 6.6)
        return
    spread = {'canvas': 3, 'open': 3, 'half': 2}[state]
    leg(T, (ax, ay), (ax + spread, foot), 'ma_wood', 8.6)
    leg(T, (ax, ay + 1), (ax - spread, foot), 'ma_wood', 6.6)
    if state == 'canvas':
        canvas(T, ax, ay + 1)


CANVAS = ['Www', 'Wxy', 'Wyz', 'Wzz', 'Www']


def canvas(T, x, y):
    """The small canvas, 3 x 5, from (x, y): a cream ground with the shack's red, the sea's blue and the gold of the sky dabbed on it, its edge lit."""
    T.sprite(CANVAS, x, y + 4, {'w': ('ma_chowder', 8.0), 'W': ('ma_chowder', 6.0), 'x': ('ma_rockport_sky', 7.0), 'y': ('ma_shack_red', 5.0), 'z': ('ma_sea', 5.0)})


def paint_box(T, x, foot, lid):
    """The painter's wooden box, 4 x 3, its lid open (a board standing up behind it, paints showing) or shut with a handle."""
    T.put(box(x, foot - 2, x + 3, foot), 'ma_wood', 5.4)
    T.put(box(x + 3, foot - 2, x + 3, foot), 'ma_wood', 3.6)
    T.put(box(x, foot - 2, x + 3, foot - 2), 'ma_wood', 6.6)
    if lid:
        T.put(box(x + 1, foot - 5, x + 3, foot - 3), 'ma_wood', 4.6)
        T.dot(x + 1, foot - 2, 'ma_cloth_teal', 5.0)
        T.dot(x + 2, foot - 2, 'ma_cloth_yellow', 5.0)
    else:
        T.dot(x + 1, foot - 3, 'ma_steel', 1.6)
        T.dot(x + 2, foot - 3, 'ma_steel', 1.6)


# The packing up, one state every two poses: (painter pose, flip, easel, box lid open, canvas in the hands)
STORY = [('paint', False, 'canvas', True, False), ('dab', False, 'canvas', True, False), ('paint', False, 'canvas', True, False), ('look', False, 'canvas', True, False),
         ('hold', False, 'open', True, True), ('bend', True, 'open', True, False), ('carry', False, 'open', False, False), ('hold', False, 'half', False, False),
         ('carry', False, 'shut', False, False), ('look', False, 'shut', False, False), ('look', False, 'shut', False, False), ('carry', False, 'shut', False, False),
         ('hold', False, 'half', False, False), ('bend', True, 'open', True, False), ('hold', False, 'open', True, True), ('look', False, 'canvas', True, False)]


def painter(T, Pp, p):
    """The painter at pose p, standing on the capstones at the wharf's near end, facing the easel on the left, the box behind them on the right."""
    pose, flip, ez, lid, holding = STORY[(p // 2) % len(STORY)]
    x, foot, ink = Pp['x'], Pp['foot'], Pp['ink']
    # the easel stands on its own legs to the left; folded, it leans in the painter's front hand
    easel(T, x + 3 if ez == 'shut' else x + 6, foot, ez)
    paint_box(T, x - 5, foot, lid)
    T.sprite(PAINTER[pose], x, foot, painter_ink(**ink), flip=not flip)
    if holding:
        canvas(T, x + 5, foot - 8)


# ---- gulls

# herring gulls in flight, about 1.4 m across: hand-drawn poses facing left (flip for right); W white head and body, w its shade, g grey back and wing, d the wing's darker edge, K the black tips, y the bill
GULL = {
    'glide': ['K........',
              '.dg......',
              '..dgg.gdK',
              '..ggWg...',
              'yWWWw....',
              '..ww.....'],
    'up': ['..K......',
           '..dg.....',
           '...gg..dK',
           '...gWggg.',
           '.yWWWw...',
           '...ww....'],
    'down': ['.........',
             '.........',
             '...gWg...',
             '.yWWWWggd',
             '...wwg..K',
             '..dK.....'],
    'stand': ['.WW....',
              'yWWgg..',
              '.WWgggK',
              '..www..',
              '...l...'],
    'peer': ['.WWy...',
             '.WWgg..',
             '.WWgggK',
             '..www..',
             '...l...'],
}
GULL_INK = dict(W=('ma_gull', 9.4), w=('ma_gull', 7.2), g=('ma_gull', 6.2), d=('ma_gull', 4.6), K=('ma_gull', 0.8), y=('ma_oilskin', 6.0), l=('ma_skin', 7.4))


def gulls(T, G, p):
    """Gulls crossing the sky, each a whole lap a loop at its own speed and height, drawn twice so it leaves one edge as it comes in at the other; their poses change every second pose, each its own
    order of wingbeats, so no two ever match. A gull is drawn only while 3 px or more of it are on the panel. A gull standing on a stone looks round once."""
    for i, (x0, y, speed, flip, order) in enumerate(G['fly']):
        x = (x0 + speed * p * (1 if flip else -1)) % G['lap']
        pose = order[(p // 2) % len(order)]
        w = len(GULL[pose][0])
        for xx in (x, x - G['lap']):
            if -(w - 3) <= xx <= N - 3:                 # at least 3 px of a gull show, never a lone wing tip at the panel's edge
                T.sprite(GULL[pose], int(round(xx)), y, GULL_INK, flip=flip)
    if G.get('stand'):
        x, y = G['stand']
        T.sprite(GULL['peer' if 9 <= p < 17 else 'stand'], x, y, GULL_INK)


# ---- the plan of each version

PLAN = {
    True: dict(
        sky=[(0, 1.6), (12, 2.8), (24, 4.4), (34, 6.2), (40, 7.4)],
        glow=(63, 34, 20, 1.2),
        shore=dict(x1=7, line=[(0, 35), (4, 34), (7, 36)], foot=38, houses=[(0, 2, 3, 'ma_shingle'), (3, 3, 2, 'ma_clapboard')], water=(39, 41)),
        mud=dict(from_row=42, end=8, pools=[(47, 57, 6, 1.3), (38, 54, 4, 1.0), (8, 62, 5, 1.3)]),
        # the wharf 18-24 m away, its face 3.5 m from the mud to the capstones; nearer to the right
        wharf=dict(end=8, end_w=2, top=[(8, 35), (64, 30)], foot=[(8, 45), (64, 50)], tide=0.30,
                   cracks=[(15, 0.2, 18, 0.55), (31, 0.1, 28, 0.48), (47, 0.4, 52, 0.85), (59, 0.06, 56, 0.4)]),
        shack=dict(x0=9, x1=30, g=11, drop=2.0, eave=(21, 17), peak=(36.0, 10.0), door=(20, 3, 8), window=(12, 24, 2, 3), loft=(38, 21, 2, 3),
                   buoys=[(31, 20, 'spar', ('ma_cloth_teal', 4.4), ('ma_clapboard', 7.0)), (33, 23, 'fat', ('ma_candy_yellow', 5.0), ('ma_clapboard', 7.4)),
                          (37, 27, 'small', ('ma_pumpkin', 5.4), None), (32, 29, 'ball', ('ma_candy_pink', 5.0), None),
                          (14, 28, 'egg', ('ma_clapboard', 7.4), ('ma_denim', 3.0)), (24, 23, 'long', ('ma_candy_mint', 5.0), ('ma_candy_yellow', 6.0)),
                          (17, 21, 'small', ('ma_denim', 4.4), ('ma_clapboard', 7.0))]),
        boat=dict(x0=10, x1=34, keel=48, sheer0=40, sheer1=42, cabin=(15, 6, 4), pitch=1.5, stripe=0.5),
        dory=dict(x0=1, x1=22, base=58, deep=4, rise=2, ramp='ma_cloth_green', paint=4.0, open=1.4),
        stones=[(26, 61, 5, 3, True), (53, 62, 4, 2, False), (39, 59, 3, 2, True), (61, 57, 3, 2, False)],
        # the painter on the firm gravel 10.8 m away: 1.7 m is 11 rows, the head on the horizon (row 40)
        painter=dict(x=42, foot=51, ink=dict(skin=4.4, hair=9.2, jacket=('ma_cloth_green', 2.6))),
        gulls=dict(lap=64, fly=[(40, 6, 2, False, ['glide', 'glide', 'up', 'glide', 'down', 'glide', 'glide', 'up']),
                                (10, 14, 2, True, ['up', 'glide', 'down', 'glide', 'glide', 'up', 'glide', 'glide'])], stand=(26, 58)),
    ),
    False: dict(
        sky=[(0, 3.0), (14, 3.4), (28, 4.6), (40, 6.4), (47, 7.6)],
        glow=(63, 40, 16, 1.0),
        shore=dict(x1=13, line=[(0, 41), (6, 40), (13, 42)], foot=44, houses=[(1, 3, 2, 'ma_shingle'), (6, 2, 3, 'ma_clapboard')], water=(45, 46)),
        mud=dict(from_row=47, end=14, pools=[(36, 61, 5, 1.0), (25, 57, 4, 1.0)]),
        wharf=dict(end=14, end_w=2, top=[(14, 44), (64, 39.5)], foot=[(14, 50), (64, 54.5)], tide=0.30,
                   cracks=[(20, 0.2, 22, 0.6), (33, 0.1, 31, 0.5), (50, 0.3, 53, 0.8)]),
        shack=dict(x0=15, x1=34, g=8, drop=1.0, eave=(37, 33), peak=(38.5, 27.0), door=(26, 3, 6), window=None, loft=(40, 35, 1, 2),
                   buoys=[(36, 34, 'spar', ('ma_cloth_teal', 4.4), ('ma_clapboard', 7.0)), (39, 36, 'egg', ('ma_clapboard', 7.4), ('ma_denim', 3.0)),
                          (19, 37, 'fat', ('ma_candy_yellow', 5.0), ('ma_clapboard', 7.4)), (24, 40, 'small', ('ma_candy_pink', 5.0), None),
                          (31, 35, 'small', ('ma_pumpkin', 5.4), None)]),
        boat=dict(x0=14, x1=33, keel=54, sheer0=47, sheer1=49, cabin=(18, 5, 3), pitch=1.0, stripe=0.5),
        dory=dict(x0=1, x1=16, base=61, deep=3, rise=1.5, ramp='ma_cloth_green', paint=4.0, open=1.0),
        stones=[(40, 62, 4, 2, True), (17, 63, 3, 2, False)],
        painter=dict(x=46, foot=58, ink=dict(skin=4.4, hair=9.2, jacket=('ma_cloth_green', 2.6))),
        gulls=dict(lap=64, fly=[(30, 33, 2, False, ['glide', 'glide', 'up', 'glide', 'down', 'glide', 'glide', 'up'])], stand=None),
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    far_shore(T, P['shore'])
    W = P['wharf']
    harbour_mud(T, P['mud'], curve(W['foot'], XX))
    shack(T, P['shack'], W['top'])
    wharf(T, W)
    lobster_boat(T, P['boat'])
    dory(T, P['dory'])
    stones(T, P['stones'])
    painter(T, P['painter'], p)
    gulls(T, P['gulls'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    lo = min(s for r, s in PLAN[False]['sky'] if r <= 28)
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_rockport_sky', i / 10))) for t in TEXT for i in range(int(lo * 10), 101)) >= 4.55
    skies = {'rockport low sun': [(y, pk.shade('ma_rockport_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
