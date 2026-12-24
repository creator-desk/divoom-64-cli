"""edisto-shark-teeth: a grandparent and a child hunt fossil shark teeth along Edisto Beach at low tide, a bucket of shells, a dog splashing, a shrimp boat far out; South Carolina, held for 2028, on a 64x64 LED panel.

The picture. Edisto Beach at low tide on a November afternoon, looking out to sea with the low sun behind us and to the right. The sky runs from soft blue overhead to honey cream at the
horizon; the green-grey Atlantic comes in in slow slanting breakers over the shallows; the wet flat in front mirrors the sky, with drier patches of sand, a brimming runnel and dark pebbly
beds of old shell and fossil gravel where the teeth are found. A child in a yellow sweatshirt squats by a bed and holds up a tiny dark tooth to a grandparent with silver hair, who stoops to
look; a small red pail of shells stands at their feet, and both are mirrored faintly in the wet sand. A medium dog splashes through the wash, and an invented shrimp trawler sits far out on
the horizon with its outriggers raised in a narrow V.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the child holds the tooth up and it glints in the sun. The child drops it in the pail and stands, the
grandparent straightens, and they look along the beach; then the grandparent stoops, the child squats and searches the bed, finds another and holds it up again. The dog comes in from the
left, splashes along the wash at 3 px a pose, turns round over two poses and runs back out the way it came; the shallows are quiet for ten poses until it comes in again. Breakers roll in a
quarter row a pose, two at a time, half a loop apart.

The face. The sky holds the clock; the horizon is on row 33 and everything that moves lies below row 34.

Scale. One pinhole camera per version, the eye 1.7 m up and level. Art: f = 64 px a metre at 1 m, horizon on row 28; the pair 6.4 m away (10 px a metre: a standing adult 17 rows, the
grandparent 16 rows nearly upright and 13 stooping, the child 11 standing and 7 squatting), the pail 6 m (3 rows of pail), the dog 8.5 m (7.5 px a metre: 4 rows at the shoulder, 7 px
long); the water's edge 7.6-9.6 m. Face: f = 56, horizon on row 33; the pair 5.6 m, the dog 7.5 m (the same sprites). The trawler (about 20 m) is drawn 10 px long so that its
outriggers read; at its true distance, well over a kilometre out, it would be a pixel. A tooth is a single dark pixel in the child's raised hand.

Ramps: the opener's sc_* (copied from rainbow_row_morning.py on southcarolina-a), and four of this design's own: sc_edisto_sky (one sky from blue to honey cream), sc_edisto_wet (wet sand
mirroring it), sc_edisto_fossil (the teeth and their dark beds, which the opener's set lacks) and sc_edisto_silver (silver hair: sc_hair's top is warm cream and reads blond). Helpers from
the opener: Tones, poly, box, shifted, curve, vn, ease, whole, colours, beat, Camera, sky; this design's own: ink, stamp, mirror, story, dog_at, backdrop, surf.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'edisto-shark-teeth'
FRAMES, SPEED = 48, 200
META = {"title": "Shark Teeth", "category": "nature",
        "description": "Edisto Beach at low tide in the low afternoon sun: a grandparent and a child hunting fossil shark teeth on the wet sand, a bucket of shells at their feet, a dog splashing "
                       "through the shallows and a shrimp boat far out. #southcarolina #edistobeach #pixelart"}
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



# ---- this design's own ramps (sc_edisto_*), each for a material the opener's set lacks

pk.register_ramps({
    # one sky from soft November blue overhead to honey cream at the sea's horizon, the low sun behind us and to the right: blue (0-4), pale haze (5-7), honey cream (8-10)
    'sc_edisto_sky': pk.make_ramp(['#2A4A80', '#46699E', '#7093C0', '#A9BCD2', '#E6D6BC', '#FFEDCE']),
    # wet low-tide sand mirroring that sky at much the same lightness: dark wet sand (0-2), the soft mirrored blue (4), honey grey (6), honey (8-10)
    'sc_edisto_wet': pk.make_ramp(['#2A282A', '#42424E', '#5C6C8C', '#82786A', '#A69274', '#D2C09C']),
    # fossil shark teeth and the dark pebbly beds they lie in: glossy black (0-2), grey-brown (4-6), worn grey (8-10)
    'sc_edisto_fossil': pk.make_ramp(['#0E0C0E', '#262224', '#423A36', '#625650', '#8C8078', '#BCB2A8']),
    # silver hair, cool grey: shade (2-4), silver (6-8), white in the sun (9-10); sc_hair's top is warm cream and reads blond
    'sc_edisto_silver': pk.make_ramp(['#262830', '#4A4E58', '#767C88', '#A4AAB4', '#CED2D8', '#F4F4F2']),
})
FINE = FINE + ('sc_edisto_sky', 'sc_edisto_wet')


def mix(a, b, t):
    """a toward b by t (arrays of colour, t broadcast)."""
    t = np.asarray(t, float)
    if t.ndim == 2:
        t = t[..., None]
    return a + (b - a) * t


def ink(rows, legend):
    """A sprite drawn on its own: (colours h x w x 3, mask h x w) from rows of letters; legend {letter: (ramp, step)}."""
    h, w = len(rows), max(len(r) for r in rows)
    col, on = np.zeros((h, w, 3)), np.zeros((h, w), bool)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                name, st = legend[ch]
                col[j, i] = colours(name, np.array(whole(st, 4 if name in FINE else 2)))
                on[j, i] = True
    return col, on


def stamp(im, sprite, x0, foot, flip=False, cover=None):
    """Lay a sprite (from `ink`) on im with its last row on row `foot`, its left column at x0; returns its mask on the panel. cover: a panel mask it may not paint (what stands in front)."""
    col, on = sprite
    if flip:
        col, on = col[:, ::-1], on[:, ::-1]
    h, w = on.shape
    out = np.zeros((N, N), bool)
    y0 = int(foot) - h + 1
    for j in range(h):
        for i in range(w):
            x, y = int(x0) + i, y0 + j
            if on[j, i] and 0 <= x < N and 0 <= y < N and (cover is None or not cover[y, x]):
                im[y, x] = col[j, i]
                out[y, x] = True
    return out


def mirror(im, sprite, x0, foot, only, strength, flip=False, cover=None):
    """The sprite's reflection in wet sand or shallow water: turned over about the row under its foot and laid at `strength` over what lies there, a little softened, only on `only`."""
    col, on = sprite
    if flip:
        col, on = col[:, ::-1], on[:, ::-1]
    h, w = on.shape
    for j in range(h):
        for i in range(w):
            x, y = int(x0) + i, int(foot) + (h - j)
            if on[j, i] and 0 <= x < N and 0 <= y < N and only[y, x] and (cover is None or not cover[y, x]):
                fade = strength * (1.0 - 0.45 * (h - 1 - j) / max(1, h - 1))
                im[y, x] = mix(im[y, x], col[j, i] * 0.8 + im[y, x] * 0.2, fade)


# ---- the people: one scale, 10 px a metre (a standing adult 17 rows), in plain clothes; heads in profile with hair on the crown and the back, an ear, the eye set inside lit skin, a lit nose
# The grandparent faces left, toward the child: a silver head of hair, deep brown skin, a dark red windbreaker, khaki trousers rolled at the ankle, dark shoes.
# a silver hair, A its lit edge, s skin, n skin lit (brow, cheek, chin), N the nose, e the eye, j jacket, J its lit edge, d the sleeve, f hand, p near leg, q far leg, w bare ankle, k shoe
GRAND = {
    # nearly upright, the head bowed a little toward the child: 16 rows (1.6 m). Each head, from the top: silver hair rounding the crown and the back; a lit forehead under it; the eye one
    # pixel in from the front with lit skin before and behind it; the nose on the row below, one pixel past the face line; the chin beside the collar
    'up': ['.aaaA..',
           '.nnaA..',
           '.nenA..',
           'Nnns...',
           '.njJJ..',
           '.djjJJ.',
           '.djjjJ.',
           '.djjjJ.',
           '.djjjJ.',
           '.djjjj.',
           '.fpppq.',
           '..pp.q.',
           '..pp.q.',
           '..pp.q.',
           '..ww.w.',
           '.kkk.kk'],
    # stooping from the hips toward the child's hand, the near arm hanging toward it: 13 rows (1.3 m)
    'stoop': ['.aaaA....',
              '.nnaA....',
              '.nenAJJ..',
              'Nnns.jjJ.',
              '.n.djjjJJ',
              '...d.jjjJ',
              '...d..jjj',
              '...d.pppq',
              '..d..pp.q',
              '..f..pp.q',
              '.....pp.q',
              '.....ww.w',
              '....kkk.kk'],
    # half way between, the head coming up to look: 15 rows
    'half': ['.aaaA...',
             '.nnaA...',
             '.nenA...',
             'Nnns.J..',
             '.n.jjJ..',
             '..djjjJ.',
             '..djjjJJ',
             '..d.jjjJ',
             '..d.pppq',
             '..d.pp.q',
             '..f.pp.q',
             '....pp.q',
             '....pp.q',
             '....ww.w',
             '...kkk.kk'],
}
# The child faces right, toward the grandparent: dark hair on the crown and the back of the head, brown skin, a yellow sweatshirt, jeans rolled to the shin, bare ankles, dark shoes.
# Each head, from the top: hair; a lit forehead with the hair rounding the back; the eye one pixel in from the front, lit skin before it and the ear behind; the nose on the row below,
# one pixel past the face line; the chin beside the collar. Nothing dark at the back on the eye's row or the one below. h hair, H its lit edge; s ear and the side of the head; y shirt,
# Y its lit edge; d jeans, D far leg; t the tooth. The arm is 3.5 px from shoulder over elbow to hand in every pose (5.3 on the grandparent)
CHILD = {
    # standing, 12 rows (1.15 m)
    'stand': ['hhhH.',
              'hhnn.',
              'hsen.',
              'ssnnN',
              '.ynY.',
              'yyyYy',
              'yyyYy',
              'yyyYy',
              'fddDf',
              '.dd.D',
              '.ss.s',
              '.kk.kk'],
    # squatting, the back upright, a hand down at the sand in front of the knees: 8 rows
    'search': ['hhhH..',
               'hhnn..',
               'hsen..',
               'ssnnN.',
               '.ynYy.',
               '.yYddy',
               '.dDd.y',
               'kkk.kf'],
    # squatting, the hand coming up with something in it
    'lift': ['.......',
             'hhhH...',
             'hhnn...',
             'hsen..t',
             'ssnnN.f',
             '.ynYy.y',
             '.yYddy.',
             'kkkD.kk'],
    # squatting, holding the tooth up toward the grandparent at the height of the eyes, clear of the face
    'hold': ['.......',
             '.......',
             'hhhH...',
             'hhnn..t',
             'hsen..f',
             'ssnnN.y',
             '.ynYyy.',
             '.yYddd.',
             '.dDd..d',
             'kkk..kk'],
    # squatting, dropping it into the bucket
    'drop': ['hhhH...',
             'hhnn...',
             'hsen...',
             'ssnnN..',
             '.ynYy..f',
             '.yYddyy.',
             '.dDd.d.',
             'kkk.kk.'],
}


def grand_ink(lit=0.0):
    sk = 2.8
    return dict(a=('sc_edisto_silver', 6.4 + lit), A=('sc_edisto_silver', 8.2 + lit), s=('sc_skin', sk + lit), n=('sc_skin', sk + 1.2 + lit), N=('sc_skin', sk + 2.0 + lit),
                e=('sc_hair', 0.0), j=('sc_cloth_red', 2.0 + lit), J=('sc_cloth_red', 3.2 + lit), d=('sc_cloth_red', 1.2 + lit), f=('sc_skin', sk + 0.8 + lit),
                p=('sc_paper', 4.4 + lit), q=('sc_paper', 3.0 + lit), w=('sc_skin', sk + 0.4 + lit), k=('sc_steel', 0.8 + lit))


def child_ink(glint=0.0, lit=0.0):
    sk = 4.4
    return dict(h=('sc_hair', 0.6 + lit), H=('sc_hair', 2.2 + lit), s=('sc_skin', sk + 0.6 + lit), n=('sc_skin', sk + 1.2 + lit), N=('sc_skin', sk + 2.0 + lit), e=('sc_hair', 0.0),
                y=('sc_cloth_yellow', 3.4 + lit), Y=('sc_cloth_yellow', 4.8 + lit), f=('sc_skin', sk + 0.8 + lit), d=('sc_denim', 2.4 + lit), D=('sc_denim', 1.4 + lit),
                k=('sc_steel', 0.8 + lit), t=('sc_edisto_fossil', 0.6))


# ---- the bucket: a small red pail with a wire handle, pale shells heaped over its rim (0.3 m: 3 rows of pail at 10 px a metre)
# h handle, o shell lit, O shell shade, c shell pink, R pail, r its shaded side, L its lit side
BUCKET = ['..h..',
          '.h.h.',
          '.oOco',
          'RRRL.',
          'rRRL.',
          '.rR..']
BUCKET_INK = dict(h=('sc_steel', 6.0), o=('sc_oyster', 8.4), O=('sc_oyster', 6.2), c=('sc_plaster_pink', 7.0), R=('sc_cloth_red', 3.0), r=('sc_cloth_red', 2.0), L=('sc_cloth_red', 4.4))


# ---- the dog: a medium dog, wet and dark, running right through the wash, its tail up, ears, four legs in a two-pose gallop; 0.55 m at the shoulder, 0.9 m long (7.5 px a metre: 4 rows, 7 px)
# t tail, r ear, b coat, B its lit back, m muzzle, o nose, l leg
DOG = [['t.......r..',
        '.t.....bBmo',
        '.bBBBBBBb..',
        '..bbbbbbb..',
        '.ll.....ll.',
        'l.........l'],
       ['.t......r..',
        '..t....bBmo',
        '..bBBBBBb..',
        '..bbbbbb...',
        '...lllll...',
        '...l..l.l..'],
       # turning: the side view shortened as it swings round, one ear, the tail up behind
       ['.....r..',
        '.t..bBmo',
        '..bBBb..',
        '..bbbb..',
        '..l..l..',
        '..l..l..']]
DOG_INK = dict(t=('sc_dog', 3.4), r=('sc_dog', 1.6), b=('sc_dog', 2.4), B=('sc_dog', 4.0), m=('sc_dog', 3.6), o=('sc_steel', 0.4), l=('sc_dog', 2.0))
# spray thrown up by the feet in each pose: (dx, dy from the foot row, foam step)
SPLASH = [[(-1, -1, 8.4), (-2, -2, 7.4), (0, 0, 8.8), (1, 0, 7.6), (9, 0, 8.6), (11, -1, 8.0), (12, -2, 7.0)],
          [(2, 0, 8.8), (3, -1, 7.8), (7, 0, 8.6), (8, -1, 8.2), (9, -2, 7.2), (-1, 0, 7.0)],
          [(1, 0, 8.6), (0, -1, 7.6), (5, 0, 8.8), (6, -1, 7.8), (3, 0, 7.4)]]


# ---- the shrimp boat far out: an invented trawler, bow to the left. A white hull whose sheer rises to the raked bow, a dark band at the waterline, a stepped wheelhouse forward with a
# flat roof and one short dark window bar; two thin outriggers in an open V from two feet on the deck aft of it, in a mid blue-grey near the sky's own tone, neither crossing the other, no mast above them
# u outrigger, w wheelhouse, g its window, H hull, S hull side in shade, h waterline band
BOAT = ['...........u',
        '....u.....u.',
        '.....u...u..',
        '..www.u.u...',
        'Hwggww.uu...',
        'HHHHHHHHHHH.',
        '.SSSSSSSSSS.',
        '..hhhhhhhh..']
BOAT_INK = dict(u=('sc_slate', 7.0), w=('sc_hull', 8.6), g=('sc_slate', 1.6), H=('sc_hull', 9.2), S=('sc_hull', 7.4), h=('sc_hull', 1.6))


# ---- the plan of each version: one pinhole camera, the eye 1.7 m up and level
PLAN = {
    True: dict(
        cam=(64.0, 28),
        sky=[(0, 4.0), (12, 5.0), (22, 6.4), (27, 7.8)],
        glow=(63, 26, 20, 0.6),
        # the water's edge, slanting a little (z 7.6 m on the left to 9.6 m on the right)
        edge=[(0, 42.3), (64, 39.3)],
        # breakers: rows they roll in over a loop, two at a time
        surf=(30.0, 37.0),
        boat=(9, 28),
        grand=dict(x=40, foot=45),
        child=dict(x=29, foot=45),
        bucket=dict(x=35, foot=47),
                beds=[(19, 49.5, 6, 3.2, 1), (50, 55, 5, 3.0, 2), (9, 59, 6, 3.4, 3), (33, 47.2, 4, 1.8, 5)],
        runnel=[(0, 55), (20, 53.5), (40, 54.5), (64, 52.5)],
        dry=[(36, 70, 50.0, 1.4, 1), (-6, 28, 60.0, 1.8, 2)],
    ),
    False: dict(
        cam=(56.0, 33),
        sky=[(0, 4.8), (14, 5.2), (26, 6.2), (32, 7.6)],
        glow=(63, 31, 18, 0.6),
        edge=[(0, 47.0), (64, 44.2)],
        surf=(35.0, 42.0),
        boat=(4, 33),
        grand=dict(x=42, foot=50),
        child=dict(x=31, foot=50),
        bucket=dict(x=37, foot=52),
                beds=[(20, 55, 5, 3.0, 1), (52, 58.5, 5, 2.6, 2), (10, 60, 5, 2.4, 3), (35, 52.2, 4, 1.6, 5)],
        runnel=[(0, 59), (22, 58), (44, 59), (64, 57.5)],
        dry=[(38, 70, 54.5, 1.2, 1), (-6, 26, 61.6, 1.5, 2)],
    ),
}


# ---- the story, once a loop on the shared beat (32 poses): the child crouched holds up the tooth to the grandparent, who stoops to see it, and it glints in the sun (frame 0); the child
# drops it in the bucket and stands, the grandparent straightens; they look along the beach while the dog splashes past behind them; then the grandparent stoops, the child crouches and
# searches the dark bed, finds another and holds it up again.
def story(p):
    """(grandparent pose, child pose, glint 0..1) at pose p."""
    if p <= 5:
        c = 'hold'
    elif p <= 7:
        c = 'drop'
    elif p <= 9:
        c = 'search'
    elif p <= 21:
        c = 'stand'
    elif p <= 27:
        c = 'search'
    elif p <= 29:
        c = 'lift'
    else:
        c = 'hold'
    if p <= 7 or p >= 26:
        g = 'stoop'
    elif p <= 9 or 24 <= p <= 25:
        g = 'half'
    else:
        g = 'up'
    glint = {0: 1.0, 1: 0.7, 2: 0.4, 30: 0.4, 31: 0.7}.get(p, 0.0)
    return g, c, glint


def dog_at(p):
    """The dog at pose p: (column, pose, running left) or None while it is out of the picture. It comes in from the left, splashes along the wash to the right at 3 px a pose (frame 0),
    turns round toward the sea over two poses, and runs back out the way it came; then the shallows are quiet until it comes in again."""
    q = (p - 24) % BEATS
    if q <= 9:
        return -11 + 3 * q, q % 2, False
    if q <= 11:
        return 17, 2, False
    if q <= 21:
        return 14 - 3 * (q - 12), q % 2, True
    return None


# ---- the ground

def backdrop(art):
    """Everything that never moves, as a Tones painting, and the masks the movers need: {'T', 'sea', 'wet', 'edge'}."""
    P = PLAN[art]
    cam = Camera(*P['cam'])
    H = cam.h
    T = Tones()
    sky(T, P['sky'], ramp='sc_edisto_sky', glow=P['glow'])
    edge = curve(P['edge'], XX)                                     # the row where the wash meets the sand, at each column
    sea = (YY >= H) & (YY + 0.5 < edge)
    # the sea: green-grey, darker far out, the sky's haze mirrored in long soft swells, paler toward the shallows
    t = np.clip((YY - H) / np.maximum(1.0, edge - H), 0, 1)
    sw = vn(XX / (4 + 5 * (1 - t)), YY / 1.5, 1.0, 17)
    T.put(sea, 'sc_sea', whole(4.0 + 1.8 * t ** 1.4 + 0.2 * (sw - 0.5), 2))
    T.put(sea & (YY == H), 'sc_sea', 3.6)
    # the shallows over the sand: a sheet of water mirroring the pale sky low down, the last two rows before the edge
    sheet = sea & (YY + 0.5 >= edge - 2.6)
    T.put(sheet, 'sc_edisto_sky', whole(5.8 + 0.6 * (vn(XX / 3, YY, 1.0, 5) - 0.5), 4))
    # the wet flat mirroring the sky: soft blue by the wash, warming to honey toward us, in broad level bands with soft edges
    wet = (YY + 0.5 >= edge)
    t = np.clip((YY - edge) / np.maximum(1.0, N - 1 - edge), 0, 1)
    band = vn(XX / 22.0, YY / 2.6, 1.0, 9) - 0.5
    T.put(wet, 'sc_edisto_wet', whole(3.2 + 1.6 * t + 0.9 * band, 4))
    # a shallow runnel across the near flat, brimming, mirroring the blue sky higher up
    rl = curve(P['runnel'], XX)
    runnel = wet & (np.abs(YY - rl) < 0.9 + 0.5 * vn(XX / 4, 0 * XX, 1.0, 3))
    T.put(runnel, 'sc_edisto_sky', whole(4.0 + 0.4 * (vn(XX / 5, YY, 1.0, 4) - 0.5), 4))
    # drier sand: two broad low bars, tapering at their ends, their edges stepped down through the honey of the wet flat, a tone or two from it
    dry = np.zeros((N, N), bool)
    for x0, x1, row, half, seed in P['dry']:
        taper = np.clip((XX - x0) / 7.0, 0, 1) * np.clip((x1 - XX) / 7.0, 0, 1)
        off = np.abs(YY - row - 1.2 * (vn(XX / 9.0, 0 * XX, 1.0, seed) - 0.5))
        core = wet & ~runnel & (off < half * taper)
        rim = wet & ~runnel & ~core & (off < half * taper + 0.9) & (taper > 0)
        T.put(rim, 'sc_edisto_wet', 5.4)
        T.put(core, 'sc_sand', whole(3.6 + 0.4 * (vn(XX / 3, YY, 1.0, seed + 5) - 0.5), 2))
        dry |= core | rim
    # the dark pebbly beds, long and low along the beach, ragged: dark grains of old shell and fossil gravel with pale bits of shell hash
    for bx, by, bw, bh, seed in P['beds']:
        d = ((XX - bx) / bw) ** 2 + ((YY - by) / bh) ** 2 + 0.9 * (vn(XX / 2.5, YY / 1.5, 1.0, seed) - 0.5)
        near = wet & ~runnel & (d < 1.3)
        # single dark grains, denser in the bed's ragged heart and thinning out past it, with nothing under them: a filled or darkened patch has an edge, and an edge reads as a shape (a fish, a rock)
        tone = vn(XX / 1.3, YY / 1.3, 1.0, seed + 21)
        T.put(scatter(near, d, seed), 'sc_edisto_fossil', np.where(tone < 0.35, 2.0, np.where(tone < 0.7, 3.2, 4.4)))
    # the boat, far out, standing on the horizon
    bx, foot = P['boat']
    T.sprite(BOAT, bx, foot + 1, BOAT_INK)
    return {'T': T, 'sea': sea, 'wet': wet & ~dry, 'edge': edge, 'cam': cam}       # wet: the shining sand that mirrors, not the drier patches


def scatter(where, d, seed):
    """Pebbles over a bed: candidate pixels taken in a fixed shuffled order, kept with a chance that falls from the bed's heart (d 0) to its edge (d 1.3), and only where no kept pebble
    touches them, even at a corner: irregular single grains in a random packing, which never join into a stroke and never settle into a checker."""
    out = np.zeros((N, N), bool)
    keep = 0.6 * np.clip(1.25 - d, 0, 1) * (0.3 + 0.7 * vn(XX / 1.7, YY / 1.7, 1.0, seed + 33))     # clumped, so no row or ring of even dots
    ys, xs = np.nonzero(where)
    rng = np.random.default_rng(seed + 30)                          # a fixed seed: the same pebbles on every build
    order = rng.permutation(len(xs))
    roll = rng.random(len(xs))
    for i in order:
        y, x = ys[i], xs[i]
        if roll[i] < keep[y, x] and not out[max(0, y - 1):y + 2, max(0, x - 1):x + 2].any():
            out[y, x] = True
    return out


_BACK = {}


def back_image(art):
    if art not in _BACK:
        B = backdrop(art)
        im = np.zeros((N, N, 3))
        B['T'].lay(im)
        _BACK[art] = (im, B)
    im, B = _BACK[art]
    return im.copy(), B


def surf(im, B, P, p):
    """Two breaker lines rolling in over the loop, half a loop apart, each a ragged foam line brightening as it nears the edge, then spreading thin into the shallows; crisp held states
    with soft edges, moving a quarter row a pose."""
    r0, r1 = P['surf']
    foam = np.array(colours('sc_foam', np.array(8.0)))
    a = np.zeros((N, N))
    for k in range(2):
        ph = ((p / BEATS) + k / 2) % 1.0
        row = r0 + (r1 - r0) * ph - 0.05 * (XX - 32)
        width = 0.55 + 0.5 * ph
        gaps = vn((XX + 9 * k) / 6.0, 0 * XX + k, 1.0, 40 + k) > 0.38 - 0.2 * ph
        strength = np.sin(np.pi * ph) ** 0.6 * 0.7
        a = np.maximum(a, strength * gaps * np.exp(-((YY - row) / width) ** 2))
    a = np.round(a * 4) / 4 * B['sea']
    im[:] = mix(im, np.broadcast_to(foam, im.shape), a)


def frame_at(p, art):
    P = PLAN[art]
    im, B = back_image(art)
    surf(im, B, P, p)
    gp, cp, glint = story(p)
    # the dog in the shallows, splashing; its spray and its broken reflection
    at = dog_at(p)
    if at is not None:
        dx, dpose, left = at
        rows = DOG[dpose]
        w = len(rows[0])
        dfoot = int(round(float(curve(P['edge'], np.array(dx + w / 2))) - 1.4))
        dsp = ink(rows, DOG_INK)
        mirror(im, dsp, dx, dfoot, B['sea'], 0.25, flip=left)
        stamp(im, dsp, dx, dfoot, flip=left)
        for sx, sy, st in SPLASH[dpose]:
            x, y = dx + (w - 1 - sx if left else sx), dfoot + sy
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = mix(im[y, x], colours('sc_foam', np.array(st)), 0.85)
    # the bucket, the child and the grandparent; their reflections in the wet sand
    g = ink(GRAND[gp], grand_ink())
    c = ink(CHILD[cp], child_ink(glint))
    bk = ink(BUCKET, BUCKET_INK)
    G, C, K = P['grand'], P['child'], P['bucket']
    mirror(im, g, G['x'], G['foot'], B['wet'], 0.3)
    mirror(im, c, C['x'], C['foot'], B['wet'], 0.3)
    mirror(im, bk, K['x'], K['foot'], B['wet'], 0.3)
    stamp(im, g, G['x'], G['foot'])
    stamp(im, c, C['x'], C['foot'])
    stamp(im, bk, K['x'], K['foot'])
    if glint > 0 and cp == 'hold':
        rows = CHILD['hold']
        j = next(j for j, r in enumerate(rows) if 't' in r)
        tx, ty = C['x'] + rows[j].index('t'), C['foot'] - len(rows) + 1 + j
        gl = colours('sc_lamp', np.array(9.6))
        for (x, y, w) in ((tx + 1, ty - 1, 1.0), (tx, ty - 1, 0.45), (tx + 1, ty, 0.45)):
            im[y, x] = mix(im[y, x], gl, glint * w)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0E80 1180 2680 1280 0C80 1480 1280 1680 2D80 1480 1280 1480 1880 1080 1780 1880 1C80 2A80 1880 3680 4080 1A80 3780 7780 2480 4A80 9080 2680 2280 2480 2880 4A80 4980 2C80 1C80 2080 2C80 5280 5080 3123 3480 43AE 3480 2E80 2D80 3480 5B80 5780 3680 2680 1880 3B80 6480 5E80 3E80 2C80 1C80 4280 4380 4F22 4280 6D80 6580 4880 5380 6F80 4980 3480 2080 4A80 4180 3C80 4A80 5780 7580 4C14 5D14 8180 4C80 5280 6580 4DD6 60CD 8780 4F80 5780 6D80 5000 5BA8 7728 5065 653C 8D80 5142 5D42 78D6 5280 5C80 7580 5280 5E80 7B80 5380 6080 7D80 5380 65D0 8A80 5400 5CFF 7380 5480 3F80 3580 555F 5EFA 75FA 5680 6280 7C80 5680 6880 8E80 56FA 6080 77FA 56FF 44AA 2E80 5780 6180 7971 5980 6180 7880 5980 6780 8480 59C2 6110 7380 5A80 0F80 3180 5A80 6380 7A80 5A80 7880 7680 5B80 62A7 7513 5C80 6C80 8C80 5E80 6480 7680 5E80 7E80 7580 5F80 4480 2880 5F80 6480 7180 5FF0 5CF0 7880 6080 5E80 7980 6080 7E80 7B80 6082 547A 727D 617D 6E7E 8881 6280 7F80 A680 6380 5D80 7480 6380 5F80 7280 6480 5F80 7680 6480 8280 AA76 6580 5EA8 79A8 6580 6380 7880 6580 8080 A780 6580 8580 8080 664A 5C2F 77B5 6680 5765 7465 6680 6F80 8480 6680 7180 8680 6780 8380 AB80 6880 5380 3A80 6880 5B80 7A80 68FF 8400 A880 6980 5480 7080 6980 5E80 7480 6980 6038 7680 6980 6180 7B80 6980 6580 7580 6980 7580 8F80 6A80 4C80 2C80 6A80 5D80 7380 6A80 7080 7F80 6A80 8680 AB80 6A92 692A 789C 6B60 5FA0 7980 6B80 5880 7680 6B80 6B80 7C61 6B80 8C80 8580 6B89 8E7B BC72 6C80 7080 7B80 6C80 7480 8780 6C80 7B66 A699 6C80 7CDD A7F7 6D7A 6E80 81A8 6DA4 6A80 7A5B 6DB6 7849 A349 6E75 7080 84CE 6E80 5B80 3D80 6E80 6191 7691 6E80 6980 7580 6EFD 6C80 7974 6F80 7880 8B80 6FD9 6D80 7C80 6FF6 6EAB 805F 7080 7180 8380 7080 7980 8C80 7080 9380 C080 7120 7180 8180 7180 6B80 7880 7180 7080 7480 7195 7D95 94C0 726A 7475 7B95 7280 7B80 A632 7280 7C80 A780 7280 7D80 A880 7280 7E80 A980 72B6 7180 8280 736D 724F 80AC 737D 6F80 7E80 7380 5B80 6680 7380 7080 7C80 7380 708D 7380 7380 7680 8180 7380 8780 AA80 7463 7480 7A79 746B 7D4F 8FC7 7480 7580 8780 7480 7780 A180 7480 7880 9180 74D5 7280 7E2A 7580 7180 7180 7580 754A 7A14 7680 7680 8780 7680 8080 9480 76A7 7580 78BB 7780 7E80 A861 7780 7F80 A980 7780 8780 A680 7780 9880 C280 77F6 77F6 7680 7880 7580 7280 7880 758A 7780 7880 7C80 A580 7880 7D80 A710 7880 8A80 AB2A 7950 5F50 67B0 7980 7B80 7D80 7980 9280 8580 7A80 1280 3280 7A80 7B80 7B80 7B80 8F80 B080 7C20 6280 6CB0 7C26 7CF3 7B80 7C80 7780 7480 7D1E 8F80 AE80 7DC0 7CFF 79C0 7E80 6880 5080 7E80 9E80 C480 7FB3 9180 B04C 8080 9480 AA80 8180 9980 9080 823C 953C B33C 8280 9380 B180 8280 9480 A780 8480 9580 B280 8580 4780 3680 8580 A380 C780 8780 7380 5A80 8780 9A80 AA80 8880 9780 AA80 8880 9D80 9B80 8980 9F80 9080 8A80 7280 5880 8C80 A280 9E80 8C80 A880 C980 8E80 9B80 AC80 9080 A680 A280 9380 A680 9680 9380 AD80 CB80 9480 5280 3980 9480 9F80 AE80 9680 A980 9D80 9A80 B280 CE80 9B80 1880 3080 A280 5C80 3C80 A280 B780 D080 A280 C680 C380 A680 A280 9E80 A980 BC80 D280 AA80 9480 7580 AE80 B480 BD80 B180 BF80 CF80 B880 C280 CC80 B880 C580 C280 B880 C780 D780 BA80 C680 C780 BA80 C780 C480 BD80 C980 C980 BE80 7880 5080 C080 C680 CA80 C0CC CC80 CBCC C3C0 CEC0 CEC0 C480 CB80 B680 C780 D080 D080 C880 2880 3080 C880 C980 C580 C880 C980 C780 C880 D180 D780 C880 DE80 D980 CA6A D36A D8C0 CC80 8680 5A80 CE80 D280 D880 D080 CC80 C480 D0A4 D8A4 DC36 D3A2 DBA2 DEC5 D580 D480 CE80 D780 D080 C280 D780 DE80 E080 D880 9680 3080 D880 E780 E280 DAE3 E171 E371 DB80 D680 CC80 DC63 E363 E480 DE80 D380 BF80 DE80 E380 E580 E00E E5D5 E6D5 E1D3 E7D3 E88B E280 A080 7280 E4B3 E9B3 E9B3 E680 B080 AA80 E680 D680 BC80 E980 D980 BE80 EC80 DC80 C080 F480 BC80 3D80 FF80 F780 DB80'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'beach')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_edisto_sky', i / 10))) for t in TEXT for i in range(48, 101)) >= 4.55
    skies = {'edisto afternoon': [(y, pk.shade('sc_edisto_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
