"""jocassee-waterfall: a waterfall drops straight into a clear green mountain lake, two kayaks nosing close, gold hickories; South Carolina, held for 2028, on a 64x64 LED panel.

The picture. Lake Jocassee in the Blue Ridge foothills on a clear autumn day. On the right a steep wooded cliff, and in a notch of dark wet granite a waterfall pours from a flat bright
lip in one tall single drop straight into the lake. The stream feeds it in a short sloping run from the left over the lip's low shoulder; the higher shoulder on the right is half
hidden by leaves. The drop's edges step a pixel in or out here and there, a dark wet rock breaks its edge part way down, and its white strands are of unlike width and spacing. There are no rocks at its foot: only a churned white ring spreading
into the clear green water and a soft veil of spray. The slopes on both sides are gold hickories with a few red maples and dark green pines among them, ragged crowns overlapping
down the hillside; across the lake the far shore is a low line of gold woods under two hazy blue ridges, and the sky is a soft November blue. The lake mirrors the slopes, mixed
toward its green; near us the water is so clear that stones and gravel show through the shallows. Two kayaks, a red one near us and a yellow one further out, each with a paddler in a
life jacket, point toward the fall.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fall's white threads slide down without pause, the ring's ripples spread outward and the spray
breathes. The near kayak rests, then noses toward the fall in slow strokes, holds a moment in the spray's sound, and backs away to where it began; the far kayak does the same a few
poses later. Frame 0: both kayaks resting, the fall at full flow.

The face. The clear sky holds the clock; the far ridges stay below row 26, and the cliff, the stream and the fall rise only in the right-hand columns, the wooded slope on the left
in the left-hand columns. Everything that moves above row 28 is right of column 54.

Scale (a kayak 3.5-4.3 m, its paddler's head 0.9 m above the water; the fall about 24 m; hickories 20-25 m). One pinhole camera per version, the eye 3 m above the water (standing on
the shore rocks). Art: f = 60 px a metre at 1 m, horizon on row 28; the fall 60 m away (1.0 px a metre: 24 rows from the lip on row 7 to the lake on row 31, 7-8 px wide); the near
kayak 7.5 m away (8 px a metre: 24 px long, 8 rows from the water to the paddler's head), the far one 10 m away (6 px a metre: 19 px, 7 rows). Face: f = 44, horizon on row 36; the
fall 56 m away (0.8 px a metre: 19 rows from row 19 to row 38, 5-6 px wide), the same kayaks 6-8 m away. Heads are drawn larger than true (4 rows) so that each has hair, a
lit brow, an eye, a nose and a chin.

Ramps (sc_*) from the series' opener, rainbow-row-morning; this design adds sc_jocassee_haze (the far ridges), sc_jocassee_shallows (stones seen through the water) and
sc_jocassee_rock (wet granite)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jocassee-waterfall'
FRAMES, SPEED = 48, 200
META = None   # set below
# the series' text pairs: dark for pale day and sunrise skies, light for dusk, firelight, lamplight and night
TEXT = ('#0A1A48', '#561028')
TEXT_LIGHT = ('#FFF6EA', '#FFD27A')

pk.register_ramps({
    # ---- skies
    # sunrise looking toward the sun: night blue (0-1), mauve (2-3), rose (4-6), peach (7-8), cream gold (9-10)
    'sc_dawn': pk.make_ramp(['#2C2E5C', '#5E5486', '#A86E92', '#E8949A', '#FCC09E', '#FFEACC']),
    # the western sky at sunrise, away from the sun: hazy blue (0-2), lilac (3-5), rose (6-7), peach cream (8-10)
    'sc_dawn_west': pk.make_ramp(['#4A5A8E', '#7E8CBA', '#B2AED2', '#E0BCCC', '#F8D2C4', '#FFF0E2']),
    # soft hazy November blue, never hard cyan: deep (0-2), blue (3-5), pale haze (6-10)
    'sc_day': pk.make_ramp(['#22406E', '#3A64A0', '#5E8AC0', '#8EB0D6', '#C0D4E6', '#EEF2EE']),
    # low gold afternoon sky, the set's one light: dusk blue (0-1), lilac grey (2-3), apricot (4-5), honey gold (6-8), pale (9-10)
    'sc_honey': pk.make_ramp(['#3A3660', '#76647A', '#C08C6A', '#EAB466', '#FAD68A', '#FFF2CC']),
    # sunset coral and salmon: violet (0-1), plum (2-3), coral (4-6), salmon (7-8), pale gold (9-10)
    'sc_coral': pk.make_ramp(['#2E2050', '#6A3460', '#B4505E', '#EC7660', '#FCA882', '#FFDDB8']),
    # coral at the horizon to violet-blue overhead: night (0-1), violet blue (2-4), mauve (5-6), coral (8-10)
    'sc_dusk': pk.make_ramp(['#0E1030', '#221E52', '#3E3470', '#704C80', '#BA6A7A', '#F0A07A']),
    # night sky over lamps and fires: ink (0-2), night blue (3-5), stars (8-10)
    'sc_night': pk.make_ramp(['#060A1C', '#0E1434', '#1C2656', '#344274', '#7A88B2', '#EEF0FA']),
    # ---- water
    # tidal creek and harbour blue, slate in shade
    'sc_tidal': pk.make_ramp(['#0C1828', '#183048', '#2A4C6C', '#466E8E', '#7E9CB6', '#C6D6E0']),
    # the Atlantic's green-grey, greener toward the pier
    'sc_sea': pk.make_ramp(['#0C1A1C', '#1A3434', '#2C5250', '#4A766C', '#7EA294', '#C6DACC']),
    # clear mountain lake green (Jocassee, Table Rock's lake)
    'sc_lake': pk.make_ramp(['#08201E', '#10403A', '#1E6458', '#3A8C78', '#78B8A0', '#CCE8D8']),
    # tannin swamp water, tea-brown to black, the sky's reflection at 6-10
    'sc_blackwater': pk.make_ramp(['#080606', '#1A120C', '#2E2216', '#4A3A28', '#7A6E5E', '#B8B4AA']),
    # foam and spray: blue shade (0-2), pale (3-5), white (6-10); pink at sunrise by mixing toward sc_dawn
    'sc_foam': pk.make_ramp(['#2C3848', '#5A6878', '#8C9AA6', '#BCC6CC', '#E4E8E6', '#FFFFFA']),
    # ---- marsh and shore
    # spartina gone gold in November, the set's signature ground
    'sc_marsh_gold': pk.make_ramp(['#2A2414', '#5A4A1E', '#94782C', '#C8A23E', '#E8C870', '#FAEAB0']),
    # pluff mud, glossy grey-brown; sky glints at 8-10
    'sc_pluff': pk.make_ramp(['#141210', '#2A2620', '#463E34', '#6A5E50', '#968A7C', '#CCC4BA']),
    # sand, damp mid-brown (3-4) to pale (8-10): start dark
    'sc_sand': pk.make_ramp(['#2E2620', '#5A4A3A', '#8A7258', '#B49874', '#D8C09C', '#F4E6CC']),
    # bleached silver-grey driftwood, warm in the sun
    'sc_driftwood': pk.make_ramp(['#2A2828', '#545050', '#86807A', '#B4ACA2', '#DAD2C4', '#F8F2E6']),
    # oyster shell grey-white and rake beds
    'sc_oyster': pk.make_ramp(['#24242A', '#4A4A52', '#76767A', '#A6A29E', '#D2CCC2', '#F6F2EA']),
    # ---- trees
    'sc_live_oak': pk.make_ramp(['#0E140C', '#1C2816', '#30401E', '#4A5A2A', '#727C40', '#AEB078']),
    'sc_moss': pk.make_ramp(['#2A2E28', '#4C5448', '#727C6A', '#9AA08C', '#C0C2AE', '#E4E4D4']),
    # palmetto green, yellower and sharper than the oak: shade (0-3), green (4-6), lit (7-10)
    'sc_palmetto': pk.make_ramp(['#0E1C10', '#1E3A18', '#34601E', '#568A26', '#8EB43A', '#D0E07A']),
    'sc_cypress': pk.make_ramp(['#2A140C', '#5A2812', '#8E401A', '#BC6224', '#DE9044', '#F6C888']),
    'sc_pine': pk.make_ramp(['#081410', '#10261C', '#1C3C28', '#2C5434', '#4C744A', '#8AA87E']),
    'sc_maple': pk.make_ramp(['#2A0A12', '#5E121C', '#A01E24', '#D63C2C', '#F47C44', '#FFC08C']),
    'sc_hickory': pk.make_ramp(['#2E2210', '#644A14', '#A6801C', '#D8AE28', '#F4D260', '#FFF0B0']),
    'sc_russet': pk.make_ramp(['#24161A', '#4A2A22', '#7A4428', '#A8663A', '#CE9662', '#EED0A6']),
    # trunks: cypress and palmetto grey-brown, old leaf boots at 2-4
    'sc_bark': pk.make_ramp(['#141010', '#2C221E', '#4A3C34', '#6E5E50', '#9A8A78', '#CEC2B0']),
    # ---- stone and building
    # Rainbow Row's pastels: low saturation, chalky, warmed by the sun; cool violet-grey in shade (2-4), lit (6-8)
    'sc_plaster_pink': pk.make_ramp(['#3A2A40', '#6E4E66', '#A87482', '#D89C9C', '#F4C4B8', '#FFE8DC']),
    'sc_plaster_yellow': pk.make_ramp(['#38344A', '#76687A', '#B49A6E', '#E2C26C', '#F6DC98', '#FFF4D2']),
    'sc_plaster_mint': pk.make_ramp(['#283246', '#4C6070', '#709A8C', '#98BCA0', '#C6DCC2', '#EEF6E8']),
    'sc_plaster_blue': pk.make_ramp(['#262E50', '#485A80', '#7088AA', '#9CB2CA', '#C8D6E2', '#F0F4F2']),
    # tabby grey (oyster-shell concrete), old walls, kerbs, stone steps and trim
    'sc_tabby': pk.make_ramp(['#26242A', '#4C4848', '#787268', '#A49C8E', '#CAC2B2', '#EEE8DA']),
    'sc_brick': pk.make_ramp(['#2A1418', '#561E22', '#86342C', '#AE5440', '#D28466', '#F0BCA0']),
    # slate roofs and dark glass
    'sc_slate': pk.make_ramp(['#0C0E18', '#1C2030', '#30384C', '#4C566C', '#808CA0', '#C4CAD6']),
    'sc_granite': pk.make_ramp(['#22222A', '#46464E', '#706E72', '#9C9898', '#C6C2BC', '#EEEAE2']),
    # weathered wood: docks, piers, stands, tables, old doors
    'sc_wood': pk.make_ramp(['#16100E', '#30241C', '#504030', '#76644E', '#A49278', '#D4C8B0']),
    # wrought iron and Charleston green shutters (green-black), the roast's sheet, kettles, lamp posts
    'sc_iron': pk.make_ramp(['#06080A', '#101614', '#1E2A24', '#30443A', '#567062', '#94A89C']),
    # asphalt streets and roads: shade (0-3), grey in the sun (4-6), pale (7-10)
    'sc_asphalt': pk.make_ramp(['#16141C', '#2C2830', '#48424C', '#6A6268', '#968C8C', '#CAC2BC']),
    # ---- craft and food
    'sc_sweetgrass': pk.make_ramp(['#2A2C14', '#565A22', '#8A8A34', '#B8AC4E', '#DCCC7C', '#F6EAB8']),
    'sc_rush': pk.make_ramp(['#140E0A', '#2C1E14', '#4A3220', '#6E4C30', '#967050', '#C4A080']),
    'sc_palm_strip': pk.make_ramp(['#3A3424', '#6C6244', '#A09670', '#CCC29C', '#E8E0C4', '#FAF6E8']),
    'sc_burlap': pk.make_ramp(['#1E1610', '#3A2C1E', '#5E4A30', '#866C48', '#B09468', '#D8C49C']),
    'sc_fire': pk.make_ramp(['#2A0A0A', '#701A0E', '#C03C10', '#F07A1C', '#FFB848', '#FFEEA8']),
    # lamp and window gold: dim (0-3), amber (4-6), bright (7-10)
    'sc_lamp': pk.make_ramp(['#3A2018', '#8A4C20', '#D88E2C', '#FFC650', '#FFE6A0', '#FFFBEA']),
    # steam: blue-grey in shade (0-4), warm white in light (7-10)
    'sc_steam': pk.make_ramp(['#3A4252', '#66708A', '#98A0B2', '#C4C8CE', '#E6E4E0', '#FFFCF4']),
    'sc_peanut': pk.make_ramp(['#2E2016', '#5A4026', '#8A6A44', '#B49468', '#D6BC90', '#F2E2C4']),
    'sc_paper': pk.make_ramp(['#3A3026', '#6E5C48', '#A08A6C', '#C8B290', '#E4D4B6', '#F8F0DE']),
    # ---- animals
    # brown pelican: dark belly (0-2), grey-brown back (3-5), pale head (8-10)
    'sc_pelican': pk.make_ramp(['#14161C', '#2E3440', '#545C68', '#848A90', '#B8B6AE', '#F2EEDC']),
    # wood stork: black flight feathers (0-1), grey head (2-4), white (8-10)
    'sc_stork': pk.make_ramp(['#0C0C10', '#262830', '#50545C', '#8C9098', '#CCCED0', '#FAFAF6']),
    'sc_owl': pk.make_ramp(['#1A120C', '#3A2A1C', '#644A30', '#8E7050', '#BCA07C', '#EEE0C4']),
    'sc_dolphin': pk.make_ramp(['#141A22', '#2C3644', '#4E5A6A', '#7A8694', '#AEB6C0', '#E4E8EA']),
    'sc_hawk': pk.make_ramp(['#1E120E', '#44261A', '#764024', '#A8643A', '#D49868', '#F4D6B0']),
    'sc_gator': pk.make_ramp(['#0A0C08', '#1A1E14', '#2E3420', '#48502E', '#727650', '#A8A888']),
    'sc_dog': pk.make_ramp(['#1C140E', '#3E2C1C', '#6A4C2C', '#9A7444', '#C6A272', '#EED8B4']),
    # ---- people, boats, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'sc_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'sc_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'sc_denim': pk.make_ramp(['#101C50', '#1E4084', '#3868B6', '#6A9CDA', '#AACCF0', '#EEF6FA']),
    'sc_cloth_red': pk.make_ramp(['#3A0C30', '#7A1232', '#BC1E2E', '#EA4434', '#FF8C6A', '#FFDCC6']),
    'sc_cloth_yellow': pk.make_ramp(['#5A2E3A', '#A86830', '#E8A630', '#FFD24A', '#FFEC94', '#FFFCDC']),
    'sc_cloth_green': pk.make_ramp(['#0C2826', '#145036', '#22783E', '#4AA448', '#96D07A', '#E4F4CC']),
    'sc_cloth_teal': pk.make_ramp(['#0E2C56', '#126482', '#1E9C9C', '#58CCB8', '#AAEAD4', '#F0FCEE']),
    'sc_cloth_plum': pk.make_ramp(['#22124E', '#4E2A7C', '#8048A8', '#B282CC', '#DEBCE6', '#F8EEF6']),
    # trawler paint: navy and teal (1-4), white hulls (8-10)
    'sc_hull': pk.make_ramp(['#0E1E26', '#1C3E48', '#2C6670', '#5E9A9C', '#B8D4D0', '#F8FAF4']),
    # nets: tarred green-brown
    'sc_net': pk.make_ramp(['#141A10', '#2A3420', '#465230', '#6A6E44', '#958E60', '#C4BC94']),
    # steel, black paint, tyres, bicycles, kettles' burners
    'sc_steel': pk.make_ramp(['#0A0C1E', '#1A203C', '#323C60', '#56688E', '#98A8C8', '#E2EAF4']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold')   # quarter steps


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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the camera and the sun

class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the ground; the axis on column cx. World: X right, Y up, Z away."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def per(self, z):
        return self.f / z

    def screen(self, x, y, z):
        return self.col(x, z), self.row(y, z)

    def world(self, col, row, z):
        """The point at depth z seen at (col, row)."""
        return (col - self.cx) * z / self.f, self.eye + (self.h - row) * z / self.f, z

    def depth(self, row):
        """The distance of the ground seen on a row (below the horizon)."""
        return self.f * self.eye / max(1e-6, row + 0.5 - self.h)


# ---- sky

def sky(T, stops, ramp='sc_dawn_west', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), a brighter patch low on one side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- tested in still scenes only, for the series' other designs

def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp or fire at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='sc_russet', seed=3):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest, lifting toward the haze at its foot."""
    top = curve(line, XX) + 0.7 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 2))
    return on


def water(T, top, foot, far, near, ramp='sc_tidal', seed=17):
    """Open water from row `top` (the horizon) to `foot`: a step from far to near, long soft swells, brighter crests broken into dashes of unlike length."""
    on = (YY >= top) & (YY <= foot)
    t = np.clip((YY - top) / max(1.0, foot - top), 0, 1)
    sw = vn(XX / (6 + 10 * (1 - t)), YY, 1.0, seed)
    T.put(on, ramp, whole(far + (near - far) * t + 0.8 * (sw - 0.5) + 1.2 * (sw > 0.82), 4 if ramp in FINE else 2))
    return on


def marsh(T, top, foot, far=3.6, near=5.6, seed=21):
    """Spartina gone gold from row `top` to `foot`: drifts lit along their tops, dark at their feet, finer far off; tidal creeks are laid over it afterwards."""
    on = (YY >= top) & (YY <= foot)
    t = np.clip((YY - top) / max(1.0, foot - top), 0, 1)
    tuft = vn(XX / (1.0 + 2.5 * t), YY / (0.6 + 1.5 * t), 1.0, seed)
    T.put(on, 'sc_marsh_gold', whole(far + (near - far) * t + 1.4 * (tuft - 0.5), 4))
    return on


def crown(T, billows, body=('sc_live_oak', 1.6), lit_from=(-0.6, -0.8)):
    """A tree crown (a live oak) as a dark body with overlapping billows lit on the sun's side: billows (x, y, r) in px, drawn back to front, each with its upper-left rim a step or two up."""
    on = np.zeros((N, N), bool)
    ramp, base = body
    for i, (x, y, r) in enumerate(billows):
        d = np.hypot(XX - x, (YY - y) * 1.15) / r + 0.18 * (vn(XX * 1.5, YY * 1.5, 1.0, i) - 0.5)
        here = d < 1
        face = (XX - x) * lit_from[0] + (YY - y) * lit_from[1]
        T.put(here, ramp, whole(base + 1.2 + 1.6 * np.clip(face / r, -0.5, 1.0), 2))
        on |= here
    return on



META = {"title": "Lake Jocassee", "category": "nature",
        "description": "Lake Jocassee in the Blue Ridge foothills on a clear autumn day: a waterfall pours from a wooded cliff straight into the clear green lake, two kayakers paddle up "
                       "toward its spray, and gold hickories with a few red and green trees cover the steep slopes. #southcarolina #jocassee #pixelart"}

pk.register_ramps({
    # far Blue Ridge ridges in the clear autumn air: blue-violet shade (0-3), hazy blue (4-7), pale haze (8-10)
    'sc_jocassee_haze': pk.make_ramp(['#2A3252', '#465274', '#6A7694', '#909CB4', '#B8C4D2', '#E2E8EC']),
    # stones and gravel seen through the clear green shallows: dark olive (0-2), green-tan (3-6), lit (7-10)
    'sc_jocassee_shallows': pk.make_ramp(['#0E2622', '#24423A', '#3E604E', '#648268', '#94AC86', '#C8D8B0']),
    # wet granite behind the fall: near black where the spray soaks it (0-2), grey-green (3-6), dry and lit (7-10)
    'sc_jocassee_rock': pk.make_ramp(['#0E1214', '#20262A', '#384040', '#565E58', '#82887E', '#BCBEB2']),
})
FINE = FINE + ('sc_jocassee_haze', 'sc_jocassee_shallows')


def rgb_of(T):
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def alpha_over(im, col, a):
    """Lay colour col (an array N x N x 3 or one colour) over im with alpha a (N x N)."""
    a = np.clip(a, 0, 1)[..., None]
    return im * (1 - a) + np.asarray(col, float) * a


def rng_points(x0, y0, x1, y1, cell, seed, jitter=0.45, ystretch=0.8):
    """Crown centres on a jittered grid of `cell` px (rows `ystretch` of it apart), in a fixed order."""
    rng = np.random.default_rng(seed)
    out = []
    dy = cell * ystretch
    j = 0
    y = y0
    while y <= y1:
        x = x0 + (cell / 2 if j % 2 else 0)
        while x <= x1:
            out.append((x + rng.uniform(-jitter, jitter) * cell, y + rng.uniform(-jitter, jitter) * dy, rng.uniform(0, 1), rng.uniform(0, 1)))
            x += cell
        y += dy
        j += 1
    return out


# what grows on the slopes, as (ramp, base step, lit range): most are hickories gone gold, a few red maples and black gums, a few pines and oaks still green
TREES = {'hickory': ('sc_hickory', 4.8, 1.6), 'gold2': ('sc_hickory', 3.6, 1.4), 'maple': ('sc_maple', 4.2, 1.4), 'pine': ('sc_pine', 3.0, 1.2), 'oak': ('sc_live_oak', 4.0, 1.4),
         'russet': ('sc_maple', 7.0, 1.2)}


def kind_of(cx, cy, r1, seed, mix):
    """Which tree stands at a crown centre: drifts of one kind (by large smooth noise), a few others among them."""
    v = float(vn(cx / 11.0, cy / 9.0, 1.0, seed + 5))
    w = float(vn(cx / 6.0, cy / 6.0, 1.0, seed + 8))
    if r1 < mix.get('maple', 0.06):
        return 'maple'
    if v < mix.get('pine', 0.2) or r1 > 1 - mix.get('oak', 0.08):
        return 'pine' if w < 0.6 else 'oak'
    if w > 0.78:
        return 'russet'
    if w < 0.3:
        return 'gold2'
    return 'hickory'


def woods(T, region, cell, seed=1, ground=('sc_russet', 1.0), flat=1.0, mix=None, lift=0.0, order=1):
    """A wooded slope over the mask `region`: a dark understorey, then ragged crowns on a jittered grid of `cell` px, painted from the top down so that each lower (nearer) crown
    overlaps the one above it and darkens its foot. Crowns are lumpy, never round: an uneven outline from noise, lit on the sun's side (upper left), shaded underneath. Pines are dark
    narrow spires. flat < 1 lowers the contrast far off. Returns the mask painted."""
    mix = mix or {}
    ys, xs = np.nonzero(region)
    if len(xs) == 0:
        return region
    T.put(region, ground[0], whole(ground[1] + 0.8 * (vn(XX / 2, YY / 2, 1.0, seed + 1) - 0.5), 2))
    pts = rng_points(xs.min() - cell, ys.min() - cell, xs.max() + cell, ys.max() + cell, cell, seed)
    pts.sort(key=lambda q: (q[1], q[0]))
    if order < 0:
        pts = pts[::-1]
    for i, (cx, cy, r1, r2) in enumerate(pts):
        kind = kind_of(cx, cy, r1, seed, mix)
        ramp, base, rng_ = TREES[kind]
        rx = cell * (0.55 + 0.25 * r2)
        ry = rx * 0.9
        dx, dy = (XX + 0.5 - cx) / rx, (YY + 0.5 - cy) / ry
        rough = 0.32 * (vn(XX * 1.7, YY * 1.7, 1.0, seed * 31 + i) - 0.5)
        if kind == 'pine':
            # a dark spire standing out of the canopy: narrow at the top, a ragged edge of boughs
            ry2 = ry * 1.9
            dyp = (YY + 0.5 - (cy - ry2 * 0.7)) / ry2
            here = (np.abs(dx) < np.clip(dyp, 0, 1) * 0.75 + rough * 0.6 + 0.12 * ((YY.astype(int) + i) % 2)) & (dyp > -0.02) & (dyp < 1.0)
            face = np.clip(-dx, -1, 1)
            st = base + lift + flat * (0.9 * face - 0.6 * (dyp > 0.75))
        else:
            ang = np.arctan2(dy, dx)
            lump = np.hypot(dx, dy) + rough - 0.14 * np.cos(5 * ang + r1 * 6) - 0.08 * np.cos(3 * ang + r2 * 6)
            here = lump < 1.0
            face = np.clip(-0.55 * dx - 0.85 * dy, -1, 1)
            drift = 1.6 * (float(vn(cx / 8.0, cy / 6.0, 1.0, seed + 13)) - 0.5)
            st = base + lift + flat * (drift + rng_ * face + 0.5 * (vn(XX * 2.2, YY * 2.2, 1.0, seed + i) - 0.5) - 1.5 * (dy > 0.4) + 0.7 * (lump > 0.72) * (dy < -0.2) - 0.9 * (lump > 0.75) * (dy >= -0.2))
        here &= region
        if not here.any():
            continue
        T.put(here, ramp, whole(np.clip(st, 0.6, 9.4), 2))
    return region


def ridge_mask(line, foot):
    top = curve(line, XX)
    return (YY >= np.round(top)) & (YY <= foot)


# ---- the waterfall, its rock, its spray

def falls_edges(F):
    """The fall's left and right edges row by row from the lip to its foot, in whole pixels: near upright but uneven, each side stepping a pixel in or out every few rows at its own
    places, and a little wider at the foot."""
    rows = np.arange(F['lip'], F['foot'] + 1)
    t = (rows - F['lip']) / max(1, F['foot'] - F['lip'])
    w0, w1 = F['width']
    half = 0.5 * (w0 + (w1 - w0) * t ** 2)
    jl = np.where(_hash(rows // 3, 0 * rows, 4) > 0.62, 1.0, 0.0) - np.where(_hash(rows // 3, 0 * rows, 6) > 0.8, 1.0, 0.0)
    jr = np.where(_hash((rows + 1) // 4, 0 * rows, 9) > 0.6, 1.0, 0.0) - np.where(_hash((rows + 1) // 4, 0 * rows, 2) > 0.82, 1.0, 0.0)
    left = np.round(F['x'] - half - 0.4 * t) - jl
    right = np.round(F['x'] + half + 0.3 * t) + jr
    return rows, left, right


def wet_rocks(F):
    """One or two dark wet rocks breaking the fall's edge part way down: (side, row, width, rows) each, as a mask."""
    rows, left, right = falls_edges(F)
    on = np.zeros((N, N), bool)
    for side, r, w, h in F['rocks']:
        i = r - F['lip']
        for k in range(h):
            y = r + k
            if side == 'L':
                on[y] |= (XX[y] >= left[i]) & (XX[y] < left[i] + w - (k == h - 1))
            else:
                on[y] |= (XX[y] < right[i]) & (XX[y] >= right[i] - w + (k == h - 1))
    return on


def falls_mask(F):
    rows, left, right = falls_edges(F)
    on = np.zeros((N, N), bool)
    for r, a, b in zip(rows, left, right):
        if 0 <= r < N:
            on[r] = (XX[r] >= a) & (XX[r] < b)
    return on & ~wet_rocks(F)


def shoulders(F):
    """The rock on the lip's two sides, of unlike height: a low shoulder on the left the stream comes over, a higher one on the right whose top the leaves overlap."""
    rows, left, right = falls_edges(F)
    lip, (lh, lw), (rh, rw) = F['lip'], F['shoulder_l'], F['shoulder_r']
    on = np.zeros((N, N), bool)
    for k in range(lh):
        y = lip - k
        on[y] |= (XX[y] >= left[0] - lw + k) & (XX[y] < left[0] + (1 if k else 0))
    for k in range(rh):
        y = lip - k
        on[y] |= (XX[y] >= right[0] - (1 if k else 0)) & (XX[y] < right[0] + rw - (k > rh - 3))
    return on


def notch(T, F, seed=5):
    """The rock behind and beside the fall: granite in a notch of the wooded cliff, wider and lit grey on the sun's side (left), narrow and dark on the other, its edges ragged where
    the trees hang over it, with long slanting cracks and a few mossy ledges, darkest where the spray soaks it; the lip's two shoulders; and the wet rocks breaking the fall's edge.
    Returns its mask."""
    rows, left, right = falls_edges(F)
    on = np.zeros((N, N), bool)
    for r, a, b in zip(rows, left, right):
        if 0 <= r < N:
            t = (r - F['lip']) / max(1, F['foot'] - F['lip'])
            spread = F['rock'][0] + (F['rock'][1] - F['rock'][0]) * t
            jag = 2.2 * (vn(XX[r] / 1.5, r / 1.2 + 0 * XX[r], 1.0, seed + 7) - 0.5)
            on[r] = (XX[r] + 0.5 > a - 1.5 * spread + jag) & (XX[r] + 0.5 < b + 0.6 * spread + 0.5 * jag)
    lip = F['lip']
    sh = shoulders(F)
    on |= sh
    crack = np.sin((XX * 0.9 - YY * 0.45) * 1.3 + 3 * vn(XX / 3, YY / 5, 1.0, seed)) > 0.8
    wet = np.clip((YY - lip) / max(1, F['foot'] - lip), 0, 1)
    sun = np.clip((F['x'] - XX) / 6.0, 0, 1)
    st = 2.6 - 1.0 * wet + 2.6 * sun * (1 - 0.5 * wet) + 0.9 * (vn(XX / 2.5, YY / 3.5, 1.0, seed + 1) - 0.5) - 1.6 * crack
    T.put(on, 'sc_jocassee_rock', whole(np.clip(st, 0.4, 7), 2))
    moss = on & (vn(XX / 2, YY / 1.5, 1.0, seed + 2) > 0.74) & (YY < F['foot'] - 6) & ~sh
    T.put(moss, 'sc_pine', whole(3.0 + 1.0 * (vn(XX, YY, 1.0, seed + 3) - 0.5), 2))
    # the shoulders: lit along their tops, shaded below
    top = sh & ~shifted(sh, 0, 1)
    T.put(sh, 'sc_jocassee_rock', whole(3.4 + 1.4 * sun, 2))
    T.put(top, 'sc_jocassee_rock', whole(5.0 + 1.0 * sun, 2))
    # the wet rocks in the fall's edge: near black, a glint of wet light on top
    wr = wet_rocks(F)
    T.put(wr, 'sc_jocassee_rock', 1.0)
    T.put(wr & ~shifted(wr, 0, 1), 'sc_jocassee_rock', 3.0)
    return on | wr


def falls_steps(F, p):
    """The fall at pose p as steps of sc_foam: a flat bright lip, then a body darker than the lip and the foam carrying strands of white of unlike width, strength and spacing (two
    or three broad bright ones (widths in px), a few thin darker gaps broken along their length), all sliding down 2 rows a pose (64 rows a loop, so the loop closes); greyer at its edges.
    Returns (mask, steps)."""
    rows, left, right = falls_edges(F)
    on = falls_mask(F)
    st = np.full((N, N), -1.0)
    s = 2.0 * p
    for r, a, b in zip(rows, left, right):
        if not 0 <= r < N:
            continue
        t = (r - F['lip']) / max(1, F['foot'] - F['lip'])
        u = (XX[r] + 0.5 - a) / max(1.0, b - a)
        edge = np.abs(u - 0.5) * 2
        if r == F['lip']:
            v = np.full(N, 9.0)
        else:
            v = 4.3 + 0.6 * t - 1.0 * edge ** 2
            for i, (uc, w, k) in enumerate(F['strands']):
                flow = 0.72 + 0.28 * np.sin(6.283 * (5 + i) * (r - s) / 64.0 + 1.9 * i)
                v = v + 3.6 * k * np.exp(-((u - uc) * (b - a) / w) ** 2) * flow
            for i, (uc, w) in enumerate(F['gaps']):
                broken = np.sin(6.283 * 3 * (r - s) / 64.0 + 2.3 * i + 1.1) > -0.1
                v = v - 1.8 * np.exp(-((u - uc) * (b - a) / w) ** 2) * broken
            if r == F['lip'] + 1:
                v = np.maximum(v, 7.4 - edge)
        st[r] = v
    return on, np.clip(st, 2.5, 9.6)


def ring_and_spray(im, F, p, water):
    """The churned white ring where the fall meets the lake, spreading into the clear green and thinning: ripples move outward one ring a loop. The spray rises as a soft veil round
    the foot, breathing slowly. No rocks: only water."""
    cx, cy, a, b = F['ring']
    q = np.hypot((XX + 0.5 - cx) / a, (YY + 0.5 - cy) / b)
    white = colours('sc_foam', np.full((N, N), 8.6))
    churn = np.clip(1.5 - q / 0.55, 0, 1) ** 0.6
    ph = 6.283 * (q * 3.2 - p / BEATS)
    ringf = np.clip(1 - (q - 0.35) / 1.4, 0, 1) ** 1.6 * (0.55 + 0.45 * np.cos(ph))
    amt = np.clip(np.maximum(churn, 0.95 * ringf), 0, 0.95) * water
    im = alpha_over(im, white, amt)
    # spray: a soft veil above the foot, its edge broken by slow noise that drifts up a whole period a loop
    sx, sy, rx, ry, strength = F['spray']
    d = ((XX + 0.5 - sx) / rx) ** 2 + ((YY + 0.5 - sy) / ry) ** 2
    drift = 0.5 + 0.5 * np.sin(6.283 * ((YY + 0.0) / 8.0 + p / BEATS) + 1.7 * np.sin(XX * 0.6))
    al = strength * np.exp(-d) * (0.75 + 0.25 * drift)
    al = np.where(d < 3.0, al, 0.0)
    mist = colours('sc_foam', np.full((N, N), 7.8))
    return alpha_over(im, mist, al)


# ---- the lake

def lake(im, P, above, fall=None):
    """The clear green lake below the shoreline: the slopes, the ridges and the fall mirrored in it, mixed toward the lake's green (more of the green toward us), and near us the shallows,
    where stones and gravel show through the water. above: the still picture above the water, to mirror; fall: how much of a short broken pale mirror of the fall to lay under it. Returns (im, the water's mask)."""
    shore = P['shore']
    wl = np.round(curve(shore, XX[0])).astype(int)
    water = YY >= wl[None, :]
    out = im.copy()
    t = np.clip((YY - wl[None, :]) / 32.0, 0, 1)
    green = colours('sc_lake', P['lake'][0] + (P['lake'][1] - P['lake'][0]) * t + 0.25 * (vn(XX / 9, YY / 1.5, 1.0, 41) - 0.5))
    refl = np.zeros_like(im)
    for x in range(N):
        for y in range(wl[x], N):
            s = 2 * wl[x] - 1 - y
            s = max(0, s)
            # average over 3 columns for a soft mirror broken by long ripples
            xs = [min(N - 1, max(0, x + d)) for d in (-1, 0, 1)]
            refl[y, x] = np.mean([above[s, xx] for xx in xs], axis=0)
    a = (P['mirror'] * np.exp(-(YY - wl[None, :]) / P['mirror_reach'])) * (0.85 + 0.3 * (vn(XX / 6, YY / 1.2, 1.0, 43) - 0.5))
    # reflected gold keeps its brightness and is mixed with blue-green, never turned khaki
    bluegreen = np.array(rgb('#6AA8A0'), float)
    refl = refl * 0.75 + bluegreen * 0.25
    col = alpha_over(green, refl, a)
    if fall is not None:
        col = alpha_over(col, colours('sc_foam', np.full((N, N), 6.4)), fall)
    # the shallows near us: stones and gravel seen through the water, more of them and larger toward the bottom
    y0, y1 = P['shallows']
    vis = np.clip((YY - y0 + 3) / max(1.0, y1 - y0), 0, 1) ** 1.1 * 0.92
    bot = np.zeros((N, N), float) + 3.4 + 0.7 * (vn(XX / 0.9, YY / 0.7, 1.0, 51) - 0.5)
    rng = np.random.default_rng(57)
    for k in range(95):
        sy = rng.uniform(y0 - 2, N + 2)
        sx = rng.uniform(-3, N + 3)
        tt = np.clip((sy - y0) / max(1.0, y1 - y0), 0, 1)
        rr = 0.55 + 1.7 * tt ** 1.3 + rng.uniform(-0.1, 0.5) * (0.4 + tt)
        dx, dy = (XX + 0.5 - sx) / (rr * 1.35), (YY + 0.5 - sy) / rr
        d = np.hypot(dx, dy) + 0.12 * (vn(XX * 1.5, YY * 1.5, 1.0, k) - 0.5)
        stone = d < 1
        if not stone.any():
            continue
        shadow = (np.hypot(dx - 0.25, dy - 0.45) < 1.05) & ~stone
        bot = np.where(shadow & (bot > 2.2), 2.0, bot)
        face = np.clip(-0.5 * dx - 0.85 * dy, -1, 1)
        bot = np.where(stone, rng.uniform(4.0, 6.2) + 1.8 * face - 1.0 * (dy > 0.55), bot)
    bottom = colours('sc_jocassee_shallows', whole(np.clip(bot, 0.5, 8.5), 4))
    col = alpha_over(col, bottom, vis)
    out[water] = col[water]
    return out, water




# ---- the kayaks: invented plain sit-on-top shapes with no marks; each paddler in a life jacket, seen in profile heading right, toward the fall
# head, top to bottom: a hair, n lit brow; s ear, e eye one pixel in from the front, n lit front; N the nose one row below the eye, n lit chin. j life jacket, J its lit front, d sleeve,
# f hand; c cockpit rim; h deck, H its lit bow; r hull side; w the hull's shade at the water; p paddle shaft, P blade, o a splash
def kayak_base(length, x_head, torso):
    """A kayak's rows: the paddler's head (4 rows) and torso over a deck, the hull side and its shade at the water. Pointed ends, the bow on the right a little higher."""
    w = length + 2
    g = [['.'] * w for _ in range(4 + torso + 3)]
    hx = x_head
    for y, row in enumerate(('aaa.', 'ann.', 'sen.', '.nnN')):
        for i, ch in enumerate(row):
            if ch != '.':
                g[y][hx + i] = ch
    g[3][hx] = 'j'
    for k in range(torso):
        y = 4 + k
        for x in range(hx - (1 if k else 0), hx + 2):
            g[y][x] = 'j'
        g[y][hx + 1] = 'J'
    torso += 1
    deck, side, wl = 3 + torso, 4 + torso, 5 + torso
    for x in range(2, length):
        g[deck][x] = 'h'
    for x in range(hx - 1, hx + 3):
        g[deck][x] = 'c'
    g[deck][length - 2] = g[deck][length - 1] = 'H'
    g[deck - 1][length] = 'H'                     # the bow's upturned point
    for x in range(1, length):
        g[side][x] = 'r'
    for x in range(3, length - 3):
        g[wl][x] = 'w'
    return g


# paddle poses, the near blade dipping beside the hull at a slant, or raised while the far blade pulls; never square across the paddler or the hull: (letter, col, row) from the
# hand, rows counted from the head's top
STROKES = {
    'A': [[('d', 2, 5), ('f', 3, 5), ('p', 4, 6), ('p', 5, 7), ('P', 6, 8), ('P', 7, 8), ('P', 7, 9), ('o', 8, 9)],
          [('d', 1, 5), ('f', 2, 5), ('p', 3, 6), ('P', 4, 7), ('P', 4, 8), ('P', 5, 8), ('o', 3, 9)],
          [('d', 2, 5), ('f', 3, 4), ('p', 4, 3), ('p', 5, 2), ('p', 6, 1), ('P', 7, 0), ('P', 7, -1), ('P', 8, -1)],
          [('d', 2, 5), ('f', 3, 4), ('p', 4, 3), ('p', 5, 2), ('P', 5, 1), ('P', 6, 1), ('P', 5, 0)]],
    'B': [[('d', 2, 5), ('f', 3, 5), ('p', 4, 6), ('P', 5, 7), ('P', 6, 7), ('P', 6, 8), ('o', 7, 8)],
          [('d', 1, 5), ('f', 2, 5), ('p', 3, 6), ('P', 3, 7), ('P', 4, 8), ('o', 2, 9)],
          [('d', 2, 5), ('f', 3, 4), ('p', 4, 3), ('p', 5, 2), ('P', 6, 1), ('P', 6, 0)],
          [('d', 2, 5), ('f', 3, 4), ('p', 4, 3), ('P', 4, 2), ('P', 5, 2), ('P', 4, 1)]],
}
KAYAKS = {'A': dict(length=24, x_head=9, torso=2), 'B': dict(length=19, x_head=7, torso=2)}
INK = {
    'A': dict(a=('sc_hair', 0.6), s=('sc_skin', 1.6), n=('sc_skin', 2.8), N=('sc_skin', 3.6), e=('sc_hair', 0.0),
              j=('sc_cloth_yellow', 4.4), J=('sc_cloth_yellow', 6.2), d=('sc_cloth_yellow', 3.6), f=('sc_skin', 2.4),
              c=('sc_steel', 0.8), h=('sc_cloth_red', 4.8), H=('sc_cloth_red', 6.2), r=('sc_cloth_red', 3.2), w=('sc_cloth_red', 1.6),
              p=('sc_steel', 4.4), P=('sc_steel', 1.8), o=('sc_foam', 7.4)),
    'B': dict(a=('sc_hair', 3.4), s=('sc_skin', 7.0), n=('sc_skin', 8.2), N=('sc_skin', 8.8), e=('sc_hair', 0.4),
              j=('sc_cloth_plum', 3.6), J=('sc_cloth_plum', 5.4), d=('sc_cloth_plum', 3.0), f=('sc_skin', 7.6),
              c=('sc_steel', 0.8), h=('sc_cloth_yellow', 5.8), H=('sc_cloth_yellow', 7.2), r=('sc_cloth_yellow', 4.2), w=('sc_cloth_yellow', 2.4),
              p=('sc_steel', 4.4), P=('sc_steel', 1.8), o=('sc_foam', 7.4)),
}
TOP = 2      # rows above the head kept for a raised blade


def kayak_rows(kind, stroke):
    """The kayak's rows at a stroke, its waterline the last row but one (a splash may fall below it)."""
    k = KAYAKS[kind]
    base = kayak_base(**k)
    w = len(base[0]) + 2
    g = [['.'] * w for _ in range(TOP)] + [r + ['.', '.'] for r in base] + [['.'] * w]
    hand = k['x_head'] + 1
    for ch, x, y in STROKES[kind][stroke]:
        xx, yy = hand + x, y + TOP
        if 0 <= yy < len(g) and 0 <= xx < w and (g[yy][xx] in '.hrwc' or ch in 'dfpP'):
            if g[yy][xx] in 'aseNnJ' and ch in 'pP':
                continue
            g[yy][xx] = ch
    return [''.join(r) for r in g]


def kayak_at(kind, p):
    """(column offset, stroke) of a kayak at pose p of the 32: it rests, noses toward the fall a px every second pose in strokes, holds, backs away the same way, and rests."""
    lag = 0 if kind == 'A' else 4
    q = (p - lag) % BEATS
    reach = 4 if kind == 'A' else 3
    if q < 5:
        return 0, 0
    if q < 5 + 2 * reach:
        k = q - 5
        return (k + 1) // 2, (k // 2 + 1) % 4 if k % 2 else (k // 2) % 4
    if q < 5 + 2 * reach + 3:
        return reach, 0
    if q < 5 + 4 * reach + 3:
        k = q - (5 + 2 * reach + 3)
        return reach - (k + 1) // 2, (3 - (k // 2) % 4) % 4
    return 0, 0


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(60.0, 28, 3.0),
        sky=[(0, 5.0), (16, 6.2), (28, 7.4)],
        ridges=[([(0, 15), (8, 13), (18, 16), (28, 12), (40, 15), (64, 13)], 6.0), ([(0, 21), (12, 19), (24, 23), (34, 20), (46, 22), (64, 20)], 4.2)],
        far_shore=[(0, 28), (10, 27), (22, 28), (34, 27), (40, 28), (40, 31), (0, 31)],
        left=[(0, 0), (7, 0), (12, 6), (17, 13), (22, 21), (27, 27), (31, 31), (0, 31)],
        right=[(33, 0), (64, 0), (64, 31), (37, 31), (36, 22), (34, 12)],
        falls=dict(x=47.5, lip=7, foot=31, width=(7.0, 9.0), rock=(2.5, 3.6), shoulder_l=(2, 3), shoulder_r=(5, 3),
                   strands=[(0.18, 1.0, 0.9), (0.5, 1.5, 1.15), (0.62, 0.6, 0.6), (0.84, 0.8, 0.75)], gaps=[(0.36, 0.5), (0.72, 0.45)], rocks=[('L', 16, 2, 2), ('R', 22, 1, 2)],
                   ring=(47.5, 31.6, 11.5, 2.9), spray=(47.5, 28.6, 8.0, 3.4, 0.5)),
        shore=[(0, 31), (64, 31)],
        lake=(5.6, 3.4), mirror=0.8, mirror_reach=9.0, shallows=(51, 63),
        kayaks=dict(A=(2, 51), B=(25, 44)),
        woods=dict(left=6.0, right=6.5, far=2.4),
    ),
    False: dict(
        cam=(44.0, 36, 3.0),
        sky=[(0, 5.0), (20, 6.0), (36, 7.2)],
        ridges=[([(0, 29), (10, 30), (24, 27), (36, 29), (48, 27), (64, 28)], 6.0), ([(0, 32), (16, 31), (30, 34), (44, 32), (64, 33)], 4.2)],
        far_shore=[(10, 36), (22, 35), (34, 36), (46, 35), (50, 36), (50, 38), (10, 38)],
        left=[(0, 1), (5, 1), (9, 9), (10, 20), (13, 28), (18, 34), (22, 38), (0, 38)],
        right=[(54, 0), (64, 0), (64, 38), (47, 38), (50, 33), (53, 28), (54, 22)],
        falls=dict(x=59.5, lip=19, run=1, foot=38, width=(5.0, 6.4), rock=(1.6, 2.6), shoulder_l=(2, 2), shoulder_r=(4, 2),
                   strands=[(0.2, 0.9, 0.95), (0.6, 1.3, 1.15), (0.9, 0.6, 0.6)], gaps=[(0.42, 0.5), (0.78, 0.4)], rocks=[('L', 27, 1, 2)],
                   ring=(58.4, 38.6, 8.5, 2.3), spray=(58.4, 36.4, 5.0, 2.8, 0.45), lane=1),
        shore=[(0, 38), (64, 38)],
        lake=(5.6, 3.4), mirror=0.8, mirror_reach=8.0, shallows=(54, 63),
        kayaks=dict(A=(3, 55), B=(28, 49)),
        woods=dict(left=4.8, right=5.0, far=2.0),
    ),
}


def still_scene(art):
    """Everything that never moves, as colour, and what lies above the water for the mirror: the sky, the far ridges, the wooded slopes and cliff, the rock notch."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='sc_day')
    for i, (line, step) in enumerate(P['ridges']):
        top = np.convolve(np.pad(curve(line, np.arange(N) + 0.5), 4, mode='edge'), np.ones(9) / 9, mode='valid') + 0.8 * np.sin(np.arange(N) * 0.31 + i * 2) + 0.5 * np.sin(np.arange(N) * 0.77 + i)
        on = YY >= np.round(top)[None, :]
        T.put(on, 'sc_jocassee_haze', whole(step + 0.7 * np.clip((YY - top[None, :]) / 8, 0, 1) + 0.3 * (vn(XX / 3, YY / 2, 1.0, 21 + i) - 0.5), 4))
    W = P['woods']
    far = poly(P['far_shore'])
    woods(T, far, W['far'], seed=31, flat=0.55, lift=-0.4, mix={'pine': 0.25})
    F = P['falls']
    rock = notch(T, F)
    left = poly(P['left'])
    woods(T, left, W['left'], seed=11, mix={'pine': 0.3, 'maple': 0.05})
    sh = shoulders(F)
    right = poly(P['right']) & ~(rock & ~(sh & (YY < F['lip'] - 2) & (XX >= F['x'])))
    woods(T, right, W['right'], seed=17, mix={'pine': 0.3, 'maple': 0.05})
    return T


def stream_steps(F, p):
    """The stream above the lip: a short sloping run coming in from the upper left over the low shoulder, three rows, widening to the lip's full width as it reaches it; its
    tumbling dashes slide down with the fall."""
    rows, left, right = falls_edges(F)
    L, R, lip = int(left[0]), int(right[0]), F['lip']
    on = np.zeros((N, N), bool)
    run = F.get('run', 3)
    on[lip - 3] = (XX[lip - 3] >= L - run) & (XX[lip - 3] < L - run + 3)
    on[lip - 2] = (XX[lip - 2] >= L - run + 1) & (XX[lip - 2] < L + (R - L) // 2)
    on[lip - 1] = (XX[lip - 1] >= L - 1) & (XX[lip - 1] < R)
    s = 1.0 * p
    dash = np.sin(6.283 * 4 * (YY + 0.5 * XX - s) / 32.0)
    st = 6.6 + 0.8 * dash + 0.8 * (YY == lip - 1) - 0.6 * (YY == lip - 3)
    return on, st


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        T = still_scene(art)
        _STILL[art] = T
    T = _STILL[art].copy()
    F = P['falls']
    on, st = stream_steps(F, p)
    T.put(on, 'sc_foam', st)
    on, st = falls_steps(F, p)
    still = rgb_of(T)
    T.put(on, 'sc_foam', st)
    above = rgb_of(T)
    # the fall's own mirror: short and broken under the ring
    rows, left, right = falls_edges(F)
    wl = F['foot']
    fallm = np.zeros((N, N))
    for y in range(wl + 1, min(N, wl + 7)):
        a_, b_ = left[-1], right[-1]
        fallm[y] = ((XX[y] + 0.5 > a_ + 0.5) & (XX[y] + 0.5 < b_ - 0.5)) * 0.55 * (1 - (y - wl) / 7.0) * (0.6 + 0.4 * (vn(XX[y] / 1.2, y / 0.7 + 0 * XX[y], 1.0, 71)))
    im, water = lake(above, P, still, fallm)
    im = ring_and_spray(im, F, p, water.astype(float))
    # the kayaks, each with its dark mirror and a pale line of ripple along its waterline
    for kind in ('B', 'A'):
        x0, foot = P['kayaks'][kind]
        dx, stroke = kayak_at(kind, p)
        rows = kayak_rows(kind, stroke)
        K = Tones()
        m = K.sprite(rows, x0 + dx, foot + 1, INK[kind])
        col = rgb_of(K)
        hull = K.isa('sc_cloth_red' if kind == 'A' else 'sc_cloth_yellow') & m
        mirror = np.zeros((N, N), bool)
        for y in range(N):
            for x in range(N):
                if hull[y, x] and y >= foot - 1:
                    yy = 2 * foot - y + 1
                    if 0 <= yy < N:
                        mirror[yy, x] = True
        im = alpha_over(im, col * 0.0 + np.array(rgb('#1E3A30'), float), 0.45 * mirror)
        ripple = shifted(hull & (YY == foot), 0, 1) | shifted(hull & (YY == foot), -2, 1)
        im = alpha_over(im, colours('sc_foam', np.full((N, N), 6.6)), 0.35 * (ripple & ~m))
        im[m] = col[m]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_day', i / 10))) for t in TEXT for i in range(47, 101)) >= 4.55
    skies = {'jocassee clear day': [(y, pk.shade('sc_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
