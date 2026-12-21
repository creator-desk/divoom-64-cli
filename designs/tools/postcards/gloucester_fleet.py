"""gloucester-fleet: trawlers come home to Gloucester at sunset with gulls streaming behind them, nets on the drum, wet decks; Massachusetts, on a 64x64 LED panel.

The picture. Gloucester's outer harbour at sunset in late October, looking west toward the low dark hills of the town with a few windows lit along them. The sun sits low over the hills on the left
and lays a broken path of glitter down the water; the sky runs from violet overhead through rose to coral and gold at the horizon, and the water carries the same colours, deeper toward us. Three
trawlers come home, all heading left toward the sun, each broadside and whole on the panel at one scale with its distance, staggered so that nothing on one crosses another, with open water between:
the nearest low in the middle, a second far off on the left under the sun, the third small and farther still, over open water behind the nearest one's mast and above its stern, clear of its lines and of the gulls. Each is a western-rig dragger: a high
bow, a white wheelhouse forward with one band of glass and one light (a lamp inside or the sunset in the pane), a mast behind it, one short boom leaning aft from the mast's foot to about half the
mast's height (never level, so no gallows), on the nearest its topping lift running to the mast's top (the far two: mast and boom only), and at the stern the net drum wound with green net, a loop of net
hanging from it to the stern. The open after deck is wet and shines with the sunset; the rails catch the light. A bow wave folds white at each stem, the wake churns behind each stern and spreads
toward us, and each hull's dark reflection breaks up in the swell. From the nearest boat's stern a loose stream of eight herring gulls rises and curls over the open violet
sky, 5 px near the stern and 7 px at most as they come nearer, wings in an M or raised, at unlike angles and gaps. No names, numbers, lettering or flags; no lighthouse, no memorial.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). The boats hold their places as the camera rides with them: the water, its swells, the glitter's breath, the
bow waves and the wakes run past them toward their sterns. The gulls keep station in the ribbon, each flapping in its own order and drifting a pixel or two about its place. One gull peels off the
ribbon, swoops low over the water behind the nearest stern and climbs back to its place; the rest of the loop is quiet. Frame 0: the whole fleet with the ribbon full.

The face. The sky holds the clock in the series' light pair; the hills and the boats stay below row 28 at x 10-54, the gulls rise from the stern into the right-hand column, and the sun's glow
lies just off the left edge.

The scene is laid out heading right, as the helpers draw, and turned over at the end.

Scale (a trawler 25 m long, a herring gull 1.4 m across the wings). One pinhole camera per version, the eye 12 m up on the harbour's high granite shore and level. Art: f = 64 px a metre at 1 m,
horizon on row 26; the nearest trawler 42 m away (1.52 px a metre: 38 px long, waterline on row 45, mast top 12.5 m up on row 26), the second 90 m (0.7 px a metre: 18 px, waterline on row 35), the
third 140 m (0.45 px a metre: 11 px, waterline on row 31); the gulls 13-18 m away, nearer than the boats, 5-7 px across. Face: f = 56, horizon on row 36; the trawlers 37 m (1.51 px a metre: 38 px,
waterline on row 54), 80 m (18 px, row 44) and 125 m (11 px, row 41); the gulls the same sizes.

Ramps: the series' ma_* ramps, copied from the opener (salem_halloween_street.py on massachusetts-a), and ma_gloucester_water (sunset harbour water), ma_gloucester_glint (the sun's glitter on
it), ma_gloucester_net (green trawl net) and ma_gloucester_deck (a wet steel deck in the sunset)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gloucester-fleet'
FRAMES, SPEED = 48, 200
META = {"title": "The Fleet Comes In", "category": "creative",
        "description": "Three trawlers come home to Gloucester at sunset, green nets wound on their stern drums and wet decks shining, gulls streaming behind them over the glittering harbour. "
                       "#massachusetts #harbor #pixelart"}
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




def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


# ---- Gloucester's own ramps

pk.register_ramps({
    # sunset harbour water: ink navy (0-1), indigo (2-3), violet (4-5), mauve rose (6-7), coral (8-9), gold (10)
    'ma_gloucester_water': pk.make_ramp(['#0E1230', '#22264C', '#3E3662', '#704C70', '#B06A6A', '#EEA868']),
    # the sun's glitter on that water: violet (0-2), rose (3-4), coral (5-6), gold (7-8), pale gold (9-10)
    'ma_gloucester_glint': pk.make_ramp(['#3A3462', '#7A4E70', '#C06C62', '#F09C56', '#FFD07A', '#FFF2C4']),
    # green trawl net: black green (0-1), net green (2-4), lit green (5-7), the sunset on it (8-10)
    'ma_gloucester_net': pk.make_ramp(['#0C1814', '#183424', '#265232', '#3E7A3C', '#86A452', '#E0D08A']),
    # a wet steel deck in the sunset: plum shade (0-2), wet rose (3-5), coral shine (6-8), gold (9-10)
    'ma_gloucester_deck': pk.make_ramp(['#1A1426', '#3C2A3E', '#6E4250', '#B0645E', '#EC9A66', '#FFDCA0']),
})
FINE = FINE + ('ma_gloucester_water', 'ma_gloucester_glint')


# ---- sky, sun, hills

def sun(T, x, y, r, ramp='ma_sunset'):
    """The low sun's disc, soft-edged on the sky's own ramp: 10 at its middle, a ring at 9."""
    d = np.hypot(XX - x, YY - y)
    T.put(d < r + 0.6, ramp, whole(np.clip(10.6 - 1.2 * np.clip(d - r + 1.0, 0, 2), 0, 10), 4))


def streaks(T, spots, ramp='ma_sunset'):
    """Thin level clouds lit from below by the low sun: (x0, x1, row, lift), ragged at both ends: each lifts the sky under it by `lift` steps, its upper row half as much."""
    for x0, x1, y, up in spots:
        T.lift(box(x0, y, x1, y), up)
        T.lift(box(x0 + 2, y - 1, x1 - 3, y - 1), 0.5 * up)


def back_hills(T, line, foot, step, seed=7):
    """A farther ridge behind the town, hazed toward the sunset: one smooth rolling outline a step or two lighter than the town, lighter still at its foot."""
    top = np.round(curve(line, XX[0]) + 0.6 * (vn(np.arange(N) / 2.5, 0 * np.arange(N), 1.0, seed) - 0.5))[None, :] * np.ones((N, 1))
    on = (YY >= top) & (YY <= foot)
    T.put(on, 'ma_dusk', whole(step + 0.6 * np.clip((YY - top) / 4.0, 0, 1), 2))
    return on


def hills(T, line, foot, step, windows, back=None, seed=3):
    """The town's low hills against the sunset, a flat violet silhouette from a skyline of (x, row) points down to row `foot`: roofs as short level runs that step by one row (no towers, no
    spires), and a few lit windows, single pixels unevenly spaced and never two side by side."""
    if back:
        back_hills(T, back, foot, step + 1.4)
    base = curve(line, XX[0])
    cells = np.floor((np.arange(N) + 0.5 * seed) / 3.0)
    roof = np.round(base + (vn(cells * 1.7, 0 * cells, 1.0, seed) > 0.55) * -1.0 + (vn(cells * 2.3, 0 * cells + 3, 1.0, seed + 1) > 0.7) * 1.0)
    top = roof[None, :] * np.ones((N, 1))
    on = (YY >= top) & (YY <= foot)
    T.put(on, 'ma_dusk', whole(step + 0.5 * np.clip((YY - top) / max(1.0, foot - float(base.min())), 0, 1), 2))
    for x, y, st in windows:
        T.dot(x, y, 'ma_candle', st)
    return on


# ---- the water

def sea(T, cam, foot, far, near, p, sunx, seed=21):
    """Open water from the horizon to row `foot` on ma_gloucester_water: the sky's rose and coral near the horizon, deepening toward us, warmer toward the sun's column; long level swells laid in
    world measures, so they shorten toward the horizon. The camera rides with the boats, so the swells run past from bow to stern (to the left), a whole number of waves a loop."""
    on = (YY > cam.h - 0.5) & (YY <= foot)
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.35)
    wx = (XX - cam.cx) * z / cam.f
    t = np.clip((YY - cam.h) / max(1.0, foot - cam.h), 0, 1) ** 0.6
    a = np.cos(2 * np.pi * (z / 9.0 + wx / 41.0 + p / BEATS) + 2.0 * vn(wx / 7.0, z / 5.0, 1.0, seed))
    b = np.cos(2 * np.pi * (z / 5.3 - wx / 19.0 + 2 * p / BEATS) + 1.5 * vn(wx / 5.0, z / 4.0, 1.0, seed + 1))
    h = 0.6 * a + 0.4 * b
    rough = vn(wx / 3.0, z / 2.0, 1.0, seed + 2)
    amp = 0.3 + 0.7 * t
    warm = 1.6 * np.exp(-((XX - sunx) / 16.0) ** 2) * (1 - 0.5 * t)
    step = far + (near - far) * t + warm + amp * h + 0.6 * ((h > 0.6) & (rough > 0.45)) * (0.4 + 0.6 * t)
    T.put(on, 'ma_gloucester_water', whole(step, 4))
    return on


GLINT_SEED = 5


def glitter(T, cam, cx, foot, p, half=(1.2, 7.5), lean=0.06, seed=GLINT_SEED, only=None):
    """The sun's path on the water: thin level dashes of unlike length laid once at fixed places in a column under the sun that widens toward us, irregular, never a grid, no dash touching another
    in its own row or the row above. Each brightens and dims slowly on its own phase (a 16-pose breath) along ma_gloucester_glint, from rose to gold."""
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
            ln = 2 + int(rs.rand() * (1.0 + 2.5 * t))          # never a lone pixel: a bright dot on dark water makes a small plus
            core = 1.0 - abs(u) ** 1.6
            ph = rs.rand()
            xs = range(int(round(x0)) - 1, int(round(x0)) + ln + 1)
            if any((x, y - 1) in taken or (x, y) in taken for x in xs):
                continue
            taken.update((int(round(x0)) + i, y) for i in range(ln))
            out.append((int(round(x0)), y, ln, core, ph))
    for x0, y, ln, core, ph in out:
        br = 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + ph))
        st = whole(3.0 + 4.8 * core + 1.6 * br - 0.6 * (1 - core) * (1 - br), 2)
        for i in range(ln):
            x = x0 + i
            if 0 <= x < N and (only is None or only[y, x]):
                T.dot(x, y, 'ma_gloucester_glint', st - (0.8 if i in (0, ln - 1) and ln > 2 else 0))
    return out


# ---- the trawlers

def px_line(T, a, b, ramp, step, skip=None):
    for x, y in pk.line(*a, *b):
        if 0 <= x < N and 0 <= y < N and (skip is None or not skip[y, x]):
            T.dot(x, y, ramp, step)


def sheer(u):
    """The height of a trawler's rail above the water, in metres, u metres aft of the stem: a high bow falling to a low working deck aft."""
    return 1.7 + 2.5 * np.clip(1 - u / 12.0, 0, 1) ** 1.5


class Trawler:
    """A western-rig dragger 25 m long, broadside, heading right: bow column `bow`, waterline row `wl`, `s` px a metre. hull: (ramp, step) of its paint in the shade toward us (the sun is beyond, ahead
    of it, so the stem, the wheelhouse front and the upper edges are lit and the side is in shade). deck: rows of wet after deck seen over the rail (0-2). Laid out in metres from the stem: wheelhouse
    3.8-10 m, a low deckhouse 10-13 m, the mast 11.5 m aft and 12.5 m high, one boom from the mast's foot leaning aft to 18.5 m and 9 m up, the topping lift and a forward stay to the mast's top, the
    net drum at 21.3 m on a stand, a loop of net hanging aft from it."""

    def __init__(self, bow, wl, s, hull, deck=1, lamp='lamp', seed=1):
        self.bow, self.wl, self.s, self.hull, self.deck, self.lamp, self.seed = bow, wl, s, hull, deck, lamp, seed
        self.stern = int(round(bow + 1 - 25 * s))

    def col(self, u):
        return int(round(self.bow + 0.5 - u * self.s))

    def row(self, h):
        return int(round(self.wl + 0.5 - h * self.s))

    def rail_row(self, x):
        u = (self.bow + 1 - (x + 0.5)) / self.s
        return self.wl + 1 - max(1, int(round(sheer(u) * self.s)))

    def paint(self, T, p):
        s, wl = self.s, self.wl
        hr, hs = self.hull
        hull = np.zeros((N, N), bool)
        rails = {}
        for x in range(self.stern, self.bow + 1):
            u = (self.bow + 1 - (x + 0.5)) / s
            top = self.rail_row(x)
            low = wl
            if u < 1.6:                                       # the raked stem: the hull's foot rises toward the bow
                low = wl - int(round((1 - u / 1.6) ** 1.3 * (wl - top) * 0.75))
            if 0 <= x < N:
                hull[top:low + 1, x] = True
                rails[x] = top
        deep = np.clip((YY - np.array([rails.get(int(x), wl) for x in range(N)])[None, :]) / max(1.0, 2.6 * s), 0, 1)
        T.put(hull, hr, whole(hs + 0.4 - 0.9 * deep, 2))
        T.put(hull & (YY == wl), hr, max(0.4, hs - 1.4))                     # the dark waterline
        for x, top in rails.items():
            T.dot(x, top, hr, hs + 2.4)                                      # the rail catching the sky
        bx = self.bow
        T.put(hull & (XX == bx), 'ma_sunset', 7.6)                            # the stem lit by the sun ahead
        if self.bow - 1 in rails:
            T.dot(self.bow - 1, rails[self.bow - 1], 'ma_sunset', 8.6)
        # the stern: a darker transom column
        T.put(hull & (XX == self.stern), hr, max(0.4, hs - 0.8))
        # the wet after deck over the rail, between the deckhouse and the drum: glints breathing slowly, each on its own phase
        x_from, x_to = self.col(20.4), self.col(13.2)
        for x in range(x_from, x_to + 1):
            if x not in rails:
                continue
            for k in range(1, self.deck + 1):
                y = rails[x] - k
                if k == self.deck and self.deck >= 2:
                    T.dot(x, y, hr, hs + 0.6)                                # the far bulwark's top, in shade
                    continue
                ph = vn(x * 1.7, k * 3.0, 1.0, self.seed + 7)
                br = 0.5 + 0.5 * np.cos(2 * np.pi * (p / 16.0 + ph))
                lit = vn(x / 1.6, 0.0, 1.0, self.seed + 3) > 0.5
                T.dot(x, y, 'ma_gloucester_deck', whole(4.6 + 2.6 * lit + 1.2 * br * lit + 0.6 * (x - x_from) / max(1, x_to - x_from), 2))
        # the wheelhouse forward of amidships, white in its own shade, its front lit; one band of glass under the roof with a lamp lit inside; a low deckhouse behind it
        wf, wa = self.col(3.8), self.col(10.0)
        deck_h = sheer(7.0) - 0.9
        wtop = self.row(deck_h + 3.7)
        wfoot = min(rails.get(x, wl) for x in range(wa, wf + 1)) - 1
        T.put(box(wa, wtop, wf, wfoot), 'ma_clapboard', 4.2)
        T.put(box(wf, wtop, wf, wfoot), 'ma_sunset', 7.0)                    # its front toward the sun
        T.put(box(wa, wtop - 1, wf + (1 if s > 1 else 0), wtop - 1), 'ma_clapboard', 6.6)       # the roof, its edge to the sky
        if wfoot - wtop >= 1:
            g = box(wa + 1, wtop, wf - 1, wtop)
            T.put(g, 'ma_slate', 1.4)                                         # one band of glass
            if self.lamp == 'lamp' and wf - wa >= 4:
                T.dot(wa + 2, wtop, 'ma_candle', 6.4)                         # a lamp lit inside (one light to a wheelhouse: two read as eyes)
            elif self.lamp == 'glint':
                T.dot(wf - 1, wtop, 'ma_gloucester_glint', 6.0)               # the sunset in the front pane
        hf, ha = self.col(10.0) - 1, self.col(13.0)
        htop = self.row(sheer(11.5) - 0.9 + 2.0)
        hfoot = min(rails.get(x, wl) for x in range(ha, hf + 1)) - 1
        if hf >= ha and htop <= hfoot:
            T.put(box(ha, htop, hf, hfoot), 'ma_clapboard', 3.4)
            T.put(box(ha, htop, hf, htop), 'ma_clapboard', 5.4)
        # the mast, the boom from its foot, the topping lift and the forward stay to its top
        mx = self.col(11.5)
        mtop = self.row(12.5)
        mfoot = htop - 1 if hf >= ha else wtop - 2
        T.put(box(mx, mtop, mx, mfoot), 'ma_steel', 1.0)
        tip = (self.col(15.5), self.row(6.6))
        foot = (mx - 1, self.row(sheer(12.5) + 0.6))
        mast = box(mx, 0, mx, N - 1)
        px_line(T, foot, tip, 'ma_steel', 1.6, skip=mast)
        if s >= 1.0:
            px_line(T, tip, (mx - 1, mtop + 1), 'ma_steel', 2.6, skip=mast)     # the topping lift to the mast's top; the far boats carry mast and boom only (under 1 px a metre the lift hugs the mast)
            T.dot(tip[0] + 1, tip[1], 'ma_steel', 2.0)                       # the boom's end block, so the two lines meet in a solid point (no open > to read as a cross)
        # the net drum at the stern on its frame: a round steel flange, dark, two pixels of its rim catching the sunset at the top toward the sun, the green net wound inside it; a dark steel
        # frame under it on the deck (no thin post: a tree); the net's end hangs from the drum's after side over the stern in a sagging loop toward the water
        r = 1.6 * s
        dcx = self.bow + 1 - 21.3 * s
        dcy = self.wl + 1 - (sheer(21.3) - 0.9 + 1.0 + 1.6) * s
        d = np.hypot(XX + 0.5 - dcx, (YY + 0.5 - dcy))
        drum = d <= r + 0.35
        frame = poly([(dcx - 0.55 * r, dcy), (dcx + 0.55 * r, dcy), (dcx + 0.9 * r, wl + 1), (dcx - 0.9 * r, wl + 1)]) & ~hull
        rows = DRUM[3 if s >= 1.2 else 2 if s >= 0.7 else 1]
        x0, foot = int(round(dcx - len(rows[0]) / 2.0)), int(round(dcy + len(rows) / 2.0 - 0.5))
        drum = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                y, x = foot - len(rows) + 1 + j, x0 + i
                if ch != '.' and 0 <= x < N and 0 <= y < N:
                    drum[y, x] = True
        T.put(frame & ~drum, 'ma_steel', 1.2)
        T.sprite(rows, x0, foot, DRUM_INK)
        if s > 0.6:
            a = (dcx - r - 0.3, dcy + 0.2)
            b = (self.stern - 0.6, wl - 0.2)
            mid = (min(a[0], b[0]) - 0.4 * s, wl - 0.3 * s)
            for t in np.linspace(0, 1, 16):
                x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mid[0] + t * t * b[0]
                y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * mid[1] + t * t * b[1]
                xi, yi = int(np.floor(x)), int(np.floor(y))
                if 0 <= xi < N and 0 <= yi < N and not drum[yi, xi]:
                    T.dot(xi, yi, 'ma_gloucester_net', 3.0)
        self.mask = hull
        return hull


# the net drum, hand-drawn for three sizes: the green net wound round and heaped high (n, N lit by the sky, m a darker fold), L the steel flange's rim catching the sun, k its dark lower rim
DRUM = {3: ['.NNNN.',
            'NnnnnL',
            'nnmnnn',
            'nnnnmk',
            '.kkkk.'],
        2: ['.NN.',
            'nnnL',
            '.kk.'],
        1: ['nN']}
DRUM_INK = {'n': ('ma_gloucester_net', 3.8), 'N': ('ma_gloucester_net', 5.2), 'm': ('ma_gloucester_net', 2.4), 'L': ('ma_sunset', 6.4), 'k': ('ma_steel', 1.6)}


def mirror(T, boat, p, rows, seed=31):
    """A boat's reflection: the hull and what stands on it turned over under the waterline, the hull nearly 1:1 and the rest squashed, on the water's own darker steps, broken by the swell into
    pieces that slip in pairs of rows as the water runs past (about a third open water), a pale line along the waterline under the lit stem."""
    B = Tones()
    boat.paint(B, p)
    wl = boat.wl
    for d in range(1, rows + 1):
        y = wl + d
        if y >= N:
            break
        src = wl - int(round((d - 1) * (1.0 if d <= 3 else 1.6)))
        pair = (d - 1) // 2
        for x in range(N):
            if src < 0 or B.step[src, x] < 0 or B.name[src, x] == B.index('ma_steel'):
                continue                                                      # masts and booms are left out of the mirror: a thin dark upright there crosses the hull's band
            gap = vn(x / 2.6 + 3.1 * pair - 0.75 * p, 1.7 * pair, 1.0, seed) > 0.66 - 0.05 * d
            if gap:
                continue
            bright = B.name[src, x] in [B.index(n) for n in ('ma_sunset', 'ma_clapboard', 'ma_gloucester_glint', 'ma_candle')] and B.step[src, x] >= 6
            st = (T.step[y, x] - 1.6 - 0.2 * d) if not bright else max(T.step[y, x], 5.6)
            T.put(box(x, y, x, y), 'ma_gloucester_water', whole(max(0.6, st), 4))


def wakes(T, boat, p, spread, only):
    """The bow wave folding white at the stem, and the wake behind the stern: churned foam at the waterline running aft and thinning, and one arm spreading toward us at a slant. The foam's
    brightness runs aft along each line (to the left) a whole number of times a loop."""
    s, wl, bow, st = boat.s, boat.wl, boat.bow, boat.stern
    # the bow wave: two or three pixels ahead of the stem and along the forefoot
    for dx, dy, v in ((1, 0, 5.6), (0, 1, 6.4), (-1, 1, 5.8), (-2, 1, 4.6), (1, 1, 4.2), (-3, 2, 4.2)):
        x, y = bow + dx, wl + dy
        if 0 <= x < N and 0 <= y < N and only[y, x]:
            T.dot(x, y, 'ma_foam', v - 0.6 * (s < 0.7))
    # the churned wake behind the stern: foam close under the transom, then a broken wash that spreads toward us (down the panel) as it runs aft and thins out
    for i in range(0, spread + 2):
        x = st - 1 - i
        for dy in range(0, 2 + i // 3):
            y = wl + dy
            if not (0 <= x < N and 0 <= y < N) or not only[y, x]:
                continue
            fade = 1 - i / (spread + 2.0)
            run = 0.5 + 0.5 * np.cos(2 * np.pi * (x / 5.0 + dy * 0.37 + 3 * p / BEATS))
            churn = vn(x / 1.7, dy * 1.3, 1.0, boat.seed + 5)
            v = fade * (0.5 + 0.5 * run) * (1.0 - 0.12 * dy) * (0.5 + 0.7 * churn)
            if v > 0.5 and i < 4 and dy < 2:
                T.dot(x, y, 'ma_foam', whole(3.6 + 3.4 * v, 2))
            elif v > 0.3:
                T.lift(box(x, y, x, y), whole(0.6 + 1.2 * v, 2))


# ---- the gulls (herring gulls, 1.4 m across), hand-drawn in four sizes (5 and 7 px in the picture), flying right with the boats as the scene is laid out. W white body, w its shaded belly, g grey wing lit by the sunset, G grey wing in shade,
# d dark wing tip, y the yellow bill. Their poses change every second pose, each gull in its own order; banked poses give unlike angles in the ribbon.
GULL = {
    9: {'glide': ['........K',
                  '......gd.',
                  'Kdg.ggd..',
                  '...gWg...',
                  '....wWWWy',
                  '.....ww..'],
        'up': ['......K..',
               '.....gd..',
               'K...gg...',
               '.dggWggg.',
               '....wWWWy',
               '.....ww..'],
        'down': ['.........',
                 '.........',
                 '...gWg...',
                 'dggwWWWWy',
                 'K..gww...',
                 '.....Kd..']},
    7: {'glide': ['.gg.gg.',
                  'd..W..d',
                  '...wWy.'],
        'up': ['d.....d',
               '.g...g.',
               '..gWg..',
               '...wWy.'],
        'down': ['..gWg..',
                 '.g.wWyg',
                 'd.....d'],
        'bank': ['d......',
                 '.g...gd',
                 '..gWg..',
                 '...wWy.']},
    5: {'glide': ['gg.gg',
                  '..Wy.'],
        'up': ['d...d',
               '.g.g.',
               '..Wy.'],
        'down': ['.gWg.',
                 'd...d'],
        'bank': ['d....',
                 '.g..d',
                 '..gWy']},
    3: {'up': ['d.d',
               '.W.'],
        'down': ['.W.',
                 'd.d'],
        'bank': ['dW.',
                 '..d']},
}
GULL_INK = {'W': ('ma_gull', 9.0), 'w': ('ma_gull', 7.0), 'g': ('ma_gull', 6.6), 'G': ('ma_gull', 4.6), 'd': ('ma_gull', 2.4), 'K': ('ma_gull', 1.0), 'y': ('ma_oilskin', 6.0)}
SMALL_INK = {'W': ('ma_gull', 8.4), 'w': ('ma_gull', 6.8), 'g': ('ma_gull', 6.0), 'd': ('ma_gull', 3.4), 'K': ('ma_gull', 2.0), 'y': ('ma_gull', 7.0)}
ORDERS = [('glide', 'up', 'glide', 'bank'), ('up', 'glide', 'bank', 'glide'), ('glide', 'glide', 'up', 'up'), ('bank', 'glide', 'up', 'glide'),
          ('up', 'bank', 'glide', 'glide'), ('glide', 'bank', 'glide', 'up')]     # wings in an M or raised, never lowered (a lowered pair is an arch)


def pose_of(size, order, p, ph):
    kinds = GULL[size]
    k = ORDERS[order][((p // 2) + ph) % 4]
    if k not in kinds:
        k = {'glide': 'up', 'bank': 'glide'}.get(k, 'up')
        if k not in kinds:
            k = 'up'
    return kinds[k]


def gulls(T, G, p):
    """Every gull at pose p: (x, row of its body, size, order, phase, drift) where drift (ax, ay) is a slow orbit of a pixel or two about its place, once a loop. One gull, `dive`, leaves its place
    over the story's poses, swoops low behind the nearest stern and climbs back."""
    for i, (x, y, size, order, ph, ax, ay) in enumerate(G['flock']):
        a = 2 * np.pi * (p / BEATS + ph / 8.0)
        gx, gy = x + int(round(ax * np.sin(a))), y + int(round(ay * np.cos(a)))
        if G.get('dive') and G['dive'][0] == i:
            _, (tx, ty), start, length = G['dive']
            q = (p - start) / float(length)
            if 0 <= q <= 1:
                k = 0.5 - 0.5 * np.cos(2 * np.pi * q)
                gx = int(round(gx + (tx - x) * k + 4 * np.sin(np.pi * q) * 0))
                gy = int(round(gy + (ty - y) * k))
        rows = pose_of(size, order, p, ph)
        if G.get('dive') and G['dive'][0] == i and 0 <= p - G['dive'][2] <= G['dive'][3]:
            rows = GULL[size]['up' if (p // 2) % 2 else 'glide']       # wings open and raised all through the swoop (lowered wings over the water read as a scrap afloat)
        w = len(rows[0])
        T.sprite(rows, gx - w // 2, gy + (len(rows) - 2), GULL_INK if size >= 7 else SMALL_INK)


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(64.0, 26, 12.0),
        sky=[(0, 1.2), (8, 2.2), (16, 3.6), (22, 5.4), (26, 6.8)],
        glow=(53, 20, 15, 1.8),
        sun=(53, 18, 2.4),
        streaks=[(3, 17, 13, 1.0), (24, 36, 9, 0.8), (40, 47, 15, 0.8)],
        hills=dict(line=[(0, 23), (6, 22), (13, 23), (20, 24), (27, 22), (34, 23), (40, 24), (46, 25), (52, 25), (58, 25), (63, 24)], foot=26, step=1.8,
                   back=[(0, 20), (9, 19), (18, 21), (29, 19), (37, 20), (44, 22), (50, 24), (63, 23)],
                   windows=[(5, 24, 5.6), (11, 25, 5.0), (21, 25, 6.0), (29, 24, 5.4), (36, 25, 5.0), (61, 25, 5.2)]),
        sea=dict(foot=63, far=6.2, near=1.8),
        glint=dict(cx=53, half=(1.0, 8.0)),
        # laid out heading right (the picture is turned over at the end): (bow column, waterline row, px a metre, hull, deck rows, mirror rows, wake spread)
        boats=[(17, 31, 0.45, ('ma_cloth_green', 1.6), 0, 3, 1), (61, 35, 0.7, ('ma_hull', 2.2), 1, 5, 1), (43, 45, 1.52, ('ma_shack_red', 2.6), 2, 9, 5)],
        gulls=dict(flock=[(5, 34, 5, 0, 0, 0, 0), (2, 29, 5, 1, 3, 0, 1), (5, 23, 7, 2, 5, 1, 0), (3, 16, 5, 3, 1, 0, 1), (9, 11, 7, 4, 6, 0, 1),
                          (15, 7, 7, 0, 2, 1, 1), (22, 10, 5, 1, 4, 1, 0), (28, 5, 5, 5, 7, 0, 1)],
                   dive=(1, (3, 50), 6, 16)),
    ),
    False: dict(
        cam=(56.0, 36, 12.0),
        sky=[(0, 1.2), (12, 2.1), (25, 3.2), (30, 4.4), (36, 6.8)],
        glow=(63, 31, 12, 1.8),
        sun=None,
        streaks=[],
        hills=dict(line=[(0, 34), (7, 33), (15, 34), (23, 35), (30, 33), (38, 34), (45, 35), (52, 35), (63, 35)], foot=36, step=1.8,
                   back=[(0, 31), (10, 30), (20, 32), (31, 30), (40, 31), (48, 33), (63, 34)],
                   windows=[(5, 35, 5.6), (13, 35, 5.0), (22, 35, 6.0), (31, 34, 5.4), (41, 35, 5.0)]),
        sea=dict(foot=63, far=6.2, near=1.8),
        glint=dict(cx=62, half=(0.8, 5.0)),
        boats=[(17, 41, 0.45, ('ma_cloth_green', 1.6), 0, 3, 1), (61, 44, 0.7, ('ma_hull', 2.2), 1, 5, 3), (43, 54, 1.51, ('ma_shack_red', 2.6), 2, 8, 4)],
        gulls=dict(flock=[(5, 47, 5, 0, 0, 0, 0), (2, 42, 5, 1, 3, 0, 1), (5, 35, 7, 2, 5, 0, 1), (3, 29, 5, 3, 1, 0, 1), (5, 23, 7, 4, 6, 0, 1),
                          (2, 14, 5, 5, 2, 0, 1), (4, 8, 7, 0, 4, 0, 0)],
                   dive=(1, (3, 59), 6, 16)),
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], ramp='ma_sunset', glow=P['glow'])
    streaks(T, P['streaks'])
    if P['sun']:
        sun(T, *P['sun'])
    hills(T, **P['hills'])
    sunx = P['glint']['cx']
    water = sea(T, cam, p=p, sunx=sunx, **P['sea'])
    glitter(T, cam, sunx, 63, p, half=P['glint']['half'], only=water)
    boats = [Trawler(b, w, s, hull, deck, lamp=('none', 'glint', 'lamp')[i], seed=i + 1) for i, (b, w, s, hull, deck, _, _) in enumerate(P['boats'])]
    for boat, (_, _, _, _, _, rows, spread) in zip(boats, P['boats']):
        mirror(T, boat, p, rows)
        wakes(T, boat, p, spread, water & ~T.isa('ma_clapboard'))
    for boat in boats:
        boat.paint(T, p)
    gulls(T, P['gulls'], p)
    T.step, T.name = T.step[:, ::-1].copy(), T.name[:, ::-1].copy()      # laid out heading right, shown heading left toward the sun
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fleet')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 65)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ma_sunset', i / 10))) for t in TEXT_LIGHT for i in range(0, 34)) >= 4.55
    skies = {'gloucester sunset': [(y, pk.shade('ma_sunset', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
