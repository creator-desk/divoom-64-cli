"""congaree-boardwalk: a boardwalk winds among giant copper cypress and their knees in still dark water at Congaree, an owl, shafts of sun; South Carolina, on a 64x64 LED panel.

The picture. Congaree in the second week of November, mid-morning, looking along the low boardwalk into the flooded old-growth bottomland. The boardwalk, weathered planks on evenly spaced
posts, comes in from below and winds away, right, then left, then right again, among the trunks until the mist takes it. Giant bald cypress stand in still black tea-coloured water, each
trunk flaring into fluted buttresses where it meets its own reflection, and round them their knees rise out of the water in loose clusters of unlike heights, leaning, round-tipped. The
needles have gone copper and russet: the crowns far off are a copper band in the haze, and near limbs hang copper sprays into the top of the picture. The sun is low in the south-east, to
the left and ahead, and its light comes through gaps in the canopy as soft slanting shafts, all parallel, lighting the mist they pass through, the trunks beyond them and small pools on the
water and the planks where they land. A barred owl sits on a low limb of the nearest cypress on the right, small, seen from the side against the pale mist.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A thin cloud passes over the sun: the shafts soften and fade a little over several seconds and come back. While
they are faint the owl turns its head slowly away from the boardwalk, looks back over its shoulder the other way, and turns back; then all is still until the loop comes round. Frame 0:
the shafts at their strongest, the owl looking along the boardwalk.

The face. Between the near trunks at the panel's sides the canopy opens on pale sky and sunlit mist, which holds the clock and the date; the far trunks fade upward into the mist below
row 26. Only the shafts below row 28 and the owl, perched at the right below row 28, change.

Scale (an adult would be 1.7 m; the barred owl 0.5 m tall perched). One pinhole camera per version, level, the eye 1.7 m above the deck, which stands 1.0 m above the water. Art: f = 48 px
a metre at 1 m, horizon on row 38; the boardwalk 1.4 m wide, 18 px across at its near end 3.7 m away and 2 px where the mist takes it 35 m off; posts every 2.4 m; the owl 3.4 m away
(14 px a metre: 7 rows); trunks 1.0-1.4 m thick above flared bases 2.2-3.2 m across, 4.6-17 m away, and far ones to 90 m; knees 0.3-1.5 m tall. Face: f = 40, horizon on row 46; the
same boardwalk, the owl 2.9 m away (the same 7-row sprite).

Ramps (sc_*) are the series' own, copied from rainbow_row_morning.py (the opener) at commit bbceaaec, with one added for this design: sc_congaree_haze, the morning mist under the canopy."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'congaree-boardwalk'
FRAMES, SPEED = 48, 200
META = {"title": "Congaree", "category": "nature",
        "description": "Congaree on a November morning: a boardwalk winds among giant copper bald cypress and their knees in still black water, shafts of sun slant through the canopy and a "
                       "barred owl turns its head on a low limb. #southcarolina #congaree #pixelart"}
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


# ---- this design's own ramp
pk.register_ramps({
    # morning mist under the canopy: cool grey in shade (0-3), grey-green (4-5), sunlit cream gold (7-10)
    'sc_congaree_haze': pk.make_ramp(['#1C1E22', '#3E4448', '#6E726A', '#A6A486', '#D6CEA4', '#F8F0D4']),
})
FINE = FINE + ('sc_congaree_haze',)

EYE = 2.7          # the eye above the water: 1.7 m above the deck, which stands 1.0 m above the water
DECK = 1.0
CANOPY_MIST = 20.0  # the far crowns are seen through less mist than their depth: it lies low
HAZE_REACH = 45.0  # metres of mist that take away about two thirds of a thing's own colour


class Stage(Tones):
    """Tones with a depth for each pixel, so that whatever is nearest wins whatever order things are painted in, and the row where what is painted there meets the water: its mirror
    line. Sky and mist lie at no depth, mirrored about the horizon."""

    def __init__(self, cam):
        super().__init__()
        self.cam = cam
        self.z = np.full((N, N), np.inf)
        self.wl = np.full((N, N), float(cam.h))

    def paint(self, on, name, step, z, wl=None):
        z = np.broadcast_to(np.asarray(z, float), (N, N))
        m = on & (z < self.z)
        self.put(m, name, step)
        self.z[m] = z[m]
        w = self.cam.row(0.0, z) if wl is None else np.broadcast_to(np.asarray(wl, float), (N, N))
        self.wl[m] = w[m]
        return m

    def copy(self):
        out = Stage(self.cam)
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        out.z, out.wl = self.z.copy(), self.wl.copy()
        return out


# ---- the sky and the mist

def air(S, P):
    """The sky seen through the canopy's gap, then the morning mist under it, one ramp, brightest toward the sun (upper left); `P['air']`: (row, step) stops and the sun's glow."""
    s = np.interp(YY, [r for r, _ in P['air']], [v for _, v in P['air']])
    x, y, r, up = P['sun_glow']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.8 * r)) ** 2)
    gx, gy, gr, gup = P['far_glow']
    s = s + gup * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.5 * gr)) ** 2)
    S.put(YY < N, 'sc_congaree_haze', whole(np.clip(s, 0, 9.6), 4))
    sky = (YY < curve(P['sky_line'], XX) + 2.4 * (vn(XX / 2.5, 0 * XX + 5, 1.0, 13) - 0.5))
    S.put(sky, 'sc_day', whole(np.clip(np.interp(YY, [0, 20], [6.6, 7.6]) + 0.6 * up * np.exp(-((XX - x) / r) ** 2), 0, 9.0), 4))


def far_canopy(S, line, foot, z, seed=5, gap=None):
    """The far crowns: a copper band in the mist between a ragged skyline and a ragged foot, both (x, row) points. Built of overlapping crowns, each a dark body with billows lit on the
    sun's side (left) and above, the lowest hanging in uneven tongues, with broad gaps of mist between some of them. Returns the foot's row for each column."""
    top = curve(line, XX[0])
    low = curve(foot, XX[0])
    on = np.zeros((N, N), bool)
    rng = np.random.default_rng(seed)
    x = -4.0
    k = 0
    while x < N + 4:
        k += 1
        c = int(np.clip(round(x), 0, N - 1))
        t0, t1 = top[c], low[c]
        rx = rng.uniform(3.0, 5.5)
        cy = rng.uniform(t0 + 0.4 * (t1 - t0), t0 + 0.65 * (t1 - t0))
        ry = 0.5 * (t1 - t0) * rng.uniform(0.8, 1.15)
        d = np.hypot((XX + 0.5 - x) / rx, (YY + 0.5 - cy) / ry) + 0.32 * (vn(XX * 1.3, YY * 1.1, 1.0, seed + k) - 0.5)
        here = (d < 1.0) & ~on
        if gap and gap[0] < x < gap[1]:
            here[:] = False
        face = (-(XX + 0.5 - x) / rx - (YY + 0.5 - cy) / ry) / 1.4
        tuft = vn(XX * 1.2, YY * 0.8, 1.0, seed + 40 + k)
        st = 3.0 + 1.8 * np.clip(face, -0.6, 1.0) + 1.2 * (tuft - 0.5) - 0.6 * (d > 0.75)
        S.paint(here, 'sc_cypress', whole(np.clip(st, 1.0, 6.8), 2), z)
        on |= here
        x += rx * rng.uniform(1.1, 1.6)
    under = np.full(N, -1)
    for c in range(N):
        rows = np.nonzero(on[:, c])[0]
        under[c] = rows.max() if len(rows) else int(low[c])
    return under


# ---- the cypress: trunks with flared, fluted feet, knees, limbs, copper sprays

def trunk(S, X, z, thick, base, flare_h, seed=0, lean=0.0, sway=0.0, top=None, light=0.0):
    """A bald cypress's trunk standing in the water at (X, z): `thick` m across above its buttresses, flaring to `base` m at the water over its lowest `flare_h` m (a swelling that
    starts slow and widens fast near the water, one side further than the other), straight above, leaning `lean` m a metre up and bowing `sway` m. Lit from the left, where the sun is;
    vertical fibres and the deep folds between buttresses; the feet meet the water at unlike rows. top: the row it is hidden above (behind crowns), if any. Returns its mask."""
    cam = S.cam
    per = cam.per(z)
    Y = cam.eye + (cam.h - (YY + 0.5)) * z / cam.f              # the height each row sees at this depth
    f = np.clip(1 - Y / flare_h, 0, 1)
    swell = f ** 2.6
    w = thick + (base - thick) * swell
    side = 0.35 * np.sin(seed * 1.7)                           # the flare reaches further on one side
    cx = cam.col(X + lean * Y + sway * np.sin(np.clip(Y / 25.0, 0, 1) * np.pi) + side * (base - thick) * swell * 0.5, z)
    u = (XX + 0.5 - cx) / np.maximum(0.5, w * per / 2)
    wl = cam.row(0.0, z)
    toes = wl - 0.6 * (np.abs(u) > 0.55) * (vn(XX * 1.7, 0 * XX, 1.0, seed) > 0.45)
    on = (np.abs(u) <= 1.0) & (YY <= toes) & (Y > -0.2)
    if top is not None:
        on &= YY >= top
    s = 2.8 - 1.9 * u + 1.6 * (u < -0.72) + light
    fib = vn(u * 3.2 + 20 + seed, Y * 0.12, 1.0, seed)
    s = s + 1.2 * (fib - 0.5) * (1 - f)
    for g in (-0.48, 0.06, 0.52):                               # the grooves between the buttresses, each with its ridge lit on the left
        d = u - g - 0.08 * np.sin(seed + 7 * g)
        reach = f > 0.18 + 0.28 * abs(g)
        s = np.where((np.abs(d) < 0.12) & reach, s - 1.8, s)
        s = np.where((d >= 0.12) & (d < 0.3) & reach, s + 0.9, s)
    s = np.where(np.abs(u) > 0.88, s - 0.7, s)                 # the round of the trunk going away at both edges
    S.paint(on, 'sc_bark', whole(np.clip(s, 0.8, 8.6), 2), z, wl)
    return on


def knees(S, X, z, picks, seed=0):
    """Cypress knees round a trunk at (X, z): picks are (dx, dz, height m, lean m) from the trunk. Each a knobbly cone, wide at the water, rounded at the tip, lit on the left, the tip
    a little paler; drawn far to near."""
    cam = S.cam
    for i, (dx, dz, h, lean) in sorted(enumerate(picks), key=lambda q: -(q[1][1])):
        kz = z + dz
        per = cam.per(kz)
        wl = cam.row(0.0, kz)
        tip = cam.row(h, kz)
        r0 = (0.12 + 0.08 * h) * per
        t = np.clip((wl - (YY + 0.5)) / max(0.5, wl - tip), 0, 1)            # 0 at the water, 1 at the tip
        cx = cam.col(X + dx + lean * t ** 1.5, kz)
        half = np.maximum(0.45, r0 * (1 - t) ** 0.9 + 0.3 * (1 - t))
        knob = 0.25 * np.sin(t * 9 + i + seed)                                 # knobbly sides
        u = (XX + 0.5 - cx) / (half + knob)
        on = (np.abs(u) <= 1.0) & (YY + 0.5 >= tip) & (YY < wl)
        s = 3.0 + 4.2 * t - 1.4 * u + 0.4 * (vn(XX * 2, YY * 2, 1.0, i + seed) - 0.5)       # dark and wet at the water, grey-tan toward the tip
        s = s + 1.0 * (YY + 0.5 < tip + 1.2)                                                 # the tip catches the light
        S.paint(on, 'sc_bark', whole(np.clip(s, 1.0, 8.0), 2), kz, wl)


def limb(S, pts, z, ramp='sc_bark', step=3.0):
    """A limb from (x, row, width px) points, its underside a step darker."""
    on = np.zeros((N, N), bool)
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            f = i / n
            x, y, w = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, w0 + (w1 - w0) * f
            on |= (np.abs(XX + 0.5 - x) < 0.6) & (YY + 0.5 >= y - w / 2) & (YY + 0.5 < y + w / 2)
    lower = on & ~shifted(on, 0, 1)
    S.paint(on, ramp, step + 1.2, z)
    S.paint(lower & on, ramp, step - 0.8, z - 0.01)
    S.z[lower & on] = z
    return on


def spray(S, x, y, rx, ry, z, seed=0, light=0.0):
    """A hanging spray of copper November needles: a ragged dark body drooping at its foot, then short flat tufts over it, lit above and on the sun's side (left)."""
    u, v = (XX + 0.5 - x) / rx, (YY + 0.5 - y) / ry
    edge = 0.62 + 0.5 * vn(XX * 1.3, YY * 1.1, 1.7, seed)
    on = (np.hypot(u, v * (1 - 0.25 * (v > 0))) < edge)
    body = 2.0 + light - 0.9 * u - 0.6 * v
    S.paint(on, 'sc_cypress', whole(np.clip(body, 0.6, 8), 2), z)
    tuft = on & (vn(XX * 1.5 + seed, YY * 0.7, 1.0, seed + 3) > 0.46)
    tone = 4.6 + light - 1.3 * u - 1.3 * v + 0.8 * (vn(XX, YY, 1.0, seed + 5) - 0.5)
    S.paint(tuft, 'sc_cypress', whole(np.clip(tone, 1.2, 8.2), 2), z - 0.01)
    return on


# ---- the boardwalk

def path_points(ctrl, ds=0.05):
    """A smooth line through (X, Z) control points (Catmull-Rom), sampled every `ds` metres along it: arrays of X, Z, the distance along it and its direction."""
    P = np.array(ctrl, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, 60, endpoint=False):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2])
    q = np.array(out)
    seg = np.hypot(*np.diff(q, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    even = np.arange(0, s[-1], ds)
    X, Z = np.interp(even, s, q[:, 0]), np.interp(even, s, q[:, 1])
    d = np.gradient(np.stack([X, Z], 1), axis=0)
    d /= np.hypot(*d.T)[:, None]
    return X, Z, even, d


def boardwalk(S, ctrl, width=1.4, post_every=2.4, seed=9):
    """The low boardwalk along a smooth line of (X, Z) points: a deck of weathered planks across it, a fascia board along the side we see, posts at even steps along both edges into
    the water. Drawn quad by quad, every 5 cm along it, so that the planks fall where they should; what is nearer wins. Returns the deck's mask and each pixel's distance along it."""
    cam = S.cam
    X, Z, s, d = path_points(ctrl)
    nx, nz = d[:, 1], -d[:, 0]                       # to the right of the way it runs
    half = width / 2
    deck = np.zeros((N, N), bool)
    along = np.full((N, N), -1.0)
    yt, yb = DECK, DECK - 0.22
    for i in range(len(s) - 1):
        if Z[i] < 1.0:
            continue
        a, b = i, i + 1
        L0, R0 = (X[a] - half * nx[a], Z[a] - half * nz[a]), (X[a] + half * nx[a], Z[a] + half * nz[a])
        L1, R1 = (X[b] - half * nx[b], Z[b] - half * nz[b]), (X[b] + half * nx[b], Z[b] + half * nz[b])
        zq = 0.25 * (L0[1] + R0[1] + L1[1] + R1[1])
        quad = poly([cam.screen(L0[0], yt, L0[1]), cam.screen(R0[0], yt, R0[1]), cam.screen(R1[0], yt, R1[1]), cam.screen(L1[0], yt, L1[1])])
        if not quad.any():
            # thinner than a pixel: mark the pixel its middle falls in
            c, r = cam.screen(X[a], yt, Z[a])
            if 0 <= int(c) < N and 0 <= int(r) < N:
                quad = np.zeros((N, N), bool)
                quad[int(r), int(c)] = True
        plank = int(s[a] // 0.15)
        per = cam.per(zq)
        grain = 0.35 * ((plank * 7 + seed) % 5 - 2) / 2
        seam = (s[a] % 0.15) < 0.045 and per * 0.15 >= 2.2
        tone = 6.4 + grain - 1.2 * seam - 0.6 * np.clip((zq - 6) / 20, 0, 1)
        m = S.paint(quad, 'sc_wood', whole(tone, 2), zq, cam.row(0.0, zq))
        deck |= m
        along[m] = s[a]
        # the fascia along whichever edge faces us
        for (P0, P1) in ((L0, L1), (R0, R1)):
            mid = (0.5 * (P0[0] + P1[0]), 0.5 * (P0[1] + P1[1]))
            out = (mid[0] - X[a], mid[1] - Z[a])
            if out[0] * (0 - mid[0]) + out[1] * (0 - mid[1]) <= 0:
                continue
            face = poly([cam.screen(P0[0], yt, P0[1]), cam.screen(P1[0], yt, P1[1]), cam.screen(P1[0], yb, P1[1]), cam.screen(P0[0], yb, P0[1])])
            S.paint(face & ~quad, 'sc_wood', 2.4 + 0.6 * (out[0] < 0), mid[1] - 0.02, cam.row(0.0, mid[1]))
    # posts: every post_every metres along both edges, from under the fascia to the water
    k = 0
    for i in range(len(s)):
        if s[i] < k * post_every:
            continue
        k += 1
        if Z[i] < 1.5:
            continue
        for side in (-1, 1):
            px, pz = X[i] + side * (half - 0.08) * nx[i], Z[i] + side * (half - 0.08) * nz[i]
            per = cam.per(pz)
            c = cam.col(px, pz)
            top, wl = cam.row(yb, pz), cam.row(0.0, pz)
            wpx = max(1.0, 0.16 * per)
            on = (np.abs(XX + 0.5 - c) <= wpx / 2 + 0.01) & (YY + 0.5 >= top) & (YY + 0.5 < wl + 0.5)
            if wpx < 1.5:
                on = (XX == int(np.floor(c))) & (YY + 0.5 >= top) & (YY + 0.5 < wl + 0.5)
            S.paint(on, 'sc_wood', whole(1.2 + 2.0 * (XX + 0.5 < c) + 0.4 * (side < 0), 2), pz + 0.05, wl)
    return deck, along


# ---- the barred owl, seen from the side at a distance, greyer and paler than the bark: a round head with no ear tufts, wider than its neck, a pale grey-buff facial disc with a darker
# rim and one dark brown eye, a small yellow bill, a buff collar over a pale chest with soft brown streaks, a grey-brown wing and the tail's end below the limb
# h head, H its pale crown bar, b a faint bar on the back of the head, D the facial disc, r the disc's darker rim, E the dark eye, y the bill, c the collar's buff-brown bar, P the pale
# buff-white chest, s a soft mid-brown streak, w the wing, t the tail
OWL_BODY = ['..Pcw..',
            '.PPsww.',
            '..PPww.',
            '...tt..']
OWL_HEADS = {
    'left': ['..hHh..', '.hDDhh.', '.DEDhh.', '.yDrhh.'],        # looking left, along the boardwalk
    'left3': ['..hhh..', '.rhhhh.', '.Dhhhh.', '.rhhhh.'],       # turning away from us: the disc's edge only
    'back': ['..hhh..', '.hhhbh.', '.hhhhh.', '.hhhhh.'],        # the back of its head, barred
    'right3': ['..hhh..', '.hhhhr.', '.hhhhD.', '.hhhhr.'],
    'right': ['..hHh..', '.hhDDh.', '.hhDED.', '.hhrDy.'],       # looking back over its shoulder
}
OWL_INK = dict(h=('sc_driftwood', 3.2), H=('sc_driftwood', 5.4), D=('sc_driftwood', 8.0), r=('sc_driftwood', 2.0), E=('sc_owl', 0.4),
               y=('sc_hickory', 7.0), c=('sc_owl', 5.6), b=('sc_driftwood', 4.0), P=('sc_driftwood', 8.4), s=('sc_owl', 5.2),
               w=('sc_driftwood', 2.8), t=('sc_driftwood', 2.4))
# the head's pose at each of the 32 poses: still, turned slowly away and over the shoulder, held, and back
OWL_TURN = ['left'] * 11 + ['left3'] * 2 + ['back'] * 2 + ['right3'] * 2 + ['right'] * 4 + ['right3'] * 2 + ['back'] * 2 + ['left3'] * 2 + ['left'] * 5


def owl_rows(p):
    head = OWL_HEADS[OWL_TURN[p % len(OWL_TURN)]]
    return head + OWL_BODY


# ---- the shafts of sun

def shaft_band(P):
    """Each shaft's soft band (0..1) over the panel, as a list: parallel, slanting down to the right from the sun's side, soft-edged (about 2.6 px), fading in under the canopy and out
    toward the water."""
    ang = np.radians(P['shaft_angle'])
    out = []
    for x0, w, z, y0 in P['shafts']:
        u = (XX + 0.5 - x0) * np.cos(ang) - (YY + 0.5) * np.sin(ang)
        edge = np.clip((w / 2 + 1.3 - np.abs(u)) / 2.6, 0, 1)
        b = ease(edge)
        b = b * np.clip((YY - y0) / 6.0, 0, 1)
        out.append((b, z))
    return out


def strength(p):
    """The sun's strength at pose p (1 full, at frame 0): a thin cloud fades it to 0.55 and back, slowly, with quiet at both ends."""
    if p < 6 or p >= 28:
        return 1.0
    t = (p - 6) / 22.0
    return 1.0 - 0.45 * np.sin(np.pi * t) ** 2


def calm_free(art):
    """Where the shafts may change: everywhere on the art; on the face nowhere near the clock (x 10-54, rows 0-27), fading in over 4 px outside it."""
    if art:
        return np.ones((N, N))
    dx = np.maximum(np.maximum(9.5 - XX, XX - 54.5), 0)
    dy = np.maximum(YY - 27.5, 0)
    d = np.where((XX >= 10) & (XX <= 54), dy, np.hypot(dx, dy) + np.where(YY <= 27, dx, 0) * 0)
    d = np.where((XX < 10) | (XX > 54), np.maximum(dx, dy), d)
    return np.clip(d / 4.0, 0, 1)


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(48.0, 38),
        air=[(0, 7.0), (8, 6.0), (20, 3.6), (30, 3.4), (38, 4.6)],
        sun_glow=(10, 10, 18, 1.4),
        far_glow=(36, 37, 11, 1.6),
        sky_line=[(0, 4), (14, 7), (26, 5), (40, 3), (52, 5), (64, 2)],
        canopy=dict(line=[(0, 10), (10, 7), (20, 9), (30, 6), (40, 8), (52, 5), (64, 9)], foot=[(0, 20), (12, 17), (24, 21), (36, 18), (48, 22), (64, 19)], z=95.0),
        # far trunks in the mist: (X, z, thick)
        far=[(-26, 60, 1.2), (-14, 70, 1.1), (-6, 52, 1.3), (5, 66, 1.2), (12, 48, 1.0), (21, 74, 1.3), (30, 58, 1.2), (-19, 44, 1.1), (37, 80, 1.1), (-34, 78, 1.2)],
        # trunks: X, z, thick, base, flare height, seed, lean, sway
        trunks=[(-11.0, 36.0, 1.1, 2.4, 3.0, 3, 0.004, 0.0), (7.4, 34.0, 1.0, 2.2, 2.6, 4, -0.006, 0.0),
                (-4.6, 21.0, 1.2, 2.8, 3.2, 5, 0.0, 0.2), (9.0, 22.0, 1.0, 2.4, 2.8, 6, 0.005, 0.0),
                (-2.4, 15.0, 1.3, 3.0, 3.4, 7, -0.004, 0.0), (3.6, 12.0, 1.1, 2.6, 3.0, 8, 0.003, -0.2),
                (-3.4, 6.6, 1.4, 3.2, 3.6, 9, 0.006, 0.0), (3.2, 4.6, 1.2, 2.6, 3.0, 10, -0.004, 0.0)],
        knees=[(-3.4, 6.6, [(2.0, -1.2, 1.2, 0.08), (2.7, -2.2, 0.6, -0.05), (1.4, -2.6, 0.9, 0.07), (3.0, 0.4, 0.45, 0.0), (2.4, 1.2, 1.0, -0.06),
                            (0.6, -2.0, 0.45, 0.03), (2.6, -0.4, 1.45, -0.08)]),
               (-2.4, 15.0, [(-2.0, -0.8, 1.0, 0.05), (-1.3, 1.4, 0.6, 0.07)]),
               (3.6, 12.0, [(1.8, -1.4, 1.1, -0.06), (2.5, 1.0, 0.5, 0.05), (-0.9, -3.6, 0.9, 0.06), (-0.4, -4.4, 0.5, -0.04), (-1.0, -5.0, 1.3, 0.05),
                            (-0.3, -2.8, 0.35, 0.0)]),
               (-4.6, 21.0, [(-2.0, -0.8, 1.1, 0.05)]),
               (9.0, 22.0, [(-1.6, 1.5, 1.2, -0.06)])],
        walk=[(-0.2, 2.4), (0.6, 5.2), (1.4, 8.0), (1.0, 11.0), (-0.4, 14.5), (-1.0, 18.5), (-0.2, 23.5), (1.2, 29.0), (1.4, 36.0)],
        # near limbs with hanging copper sprays: (limb points, z, sprays (x, y, rx, ry))
        limbs=[([(4, -1, 2.2), (9, 6, 1.6), (15, 10, 1.0)], 6.6, [(2, 2, 7, 4), (13, 9, 5, 3.5), (22, 4, 6, 4)]),
               ([(60, 1, 2.2), (52, 5, 1.4), (45, 4, 1.0)], 4.6, [(50, 2, 7, 4), (40, 6, 5, 3.5), (62, 6, 4, 4)])],
        owl=dict(z=3.4, x=33, foot=26, limb=[(64, 34, 2.6), (58, 32, 2.0), (52, 30.2, 1.6), (46, 28.4, 1.4), (40, 26.8, 1.2), (34, 26.2, 1.0)]),
        shaft_angle=24.0,
        # shafts: (column at row 0, width px, the depth they fall at, the row they start below)
        shafts=[(10, 5.0, 9.0, 4), (21, 3.0, 15.0, 6), (30, 6.0, 11.0, 5), (44, 3.5, 20.0, 8)],
        face=False,
    ),
    False: dict(
        cam=(40.0, 46),
        air=[(0, 7.4), (22, 7.2), (30, 4.8), (38, 3.4), (46, 4.4)],
        sun_glow=(14, 12, 22, 1.0),
        far_glow=(36, 45, 10, 1.4),
        sky_line=[(0, 0), (8, 2), (14, 6), (20, 9), (32, 10), (44, 9), (50, 6), (56, 2), (64, 0)],
        canopy=dict(line=[(0, 6), (8, 8), (14, 12), (50, 12), (56, 8), (64, 6)],
                    foot=[(0, 22), (10, 24), (16, 28), (48, 28), (54, 24), (64, 22)], z=95.0, gap=(15, 49)),
        far=[(-24, 60, 1.2), (-12, 70, 1.1), (-5, 52, 1.3), (6, 66, 1.2), (13, 48, 1.0), (22, 74, 1.3), (30, 58, 1.2), (-18, 44, 1.1), (38, 80, 1.1), (-33, 78, 1.2)],
        trunks=[(-13.0, 34.0, 1.1, 2.4, 3.0, 3, 0.0, 0.0), (8.5, 30.0, 1.0, 2.2, 2.6, 4, 0.0, 0.0),
                (-4.5, 21.0, 1.2, 2.8, 3.2, 5, 0.0, 0.0), (4.6, 17.0, 1.0, 2.4, 2.8, 6, 0.0, 0.0),
                (-6.2, 10.5, 1.3, 3.0, 3.4, 7, 0.0, 0.0), (8.0, 13.0, 1.1, 2.6, 3.0, 8, 0.0, 0.0),
                (-4.2, 5.8, 1.4, 3.2, 3.6, 9, 0.0, 0.0), (3.9, 4.6, 1.2, 2.6, 3.0, 10, 0.0, 0.0)],
        knees=[(-4.2, 5.8, [(2.2, -1.4, 1.1, 0.08), (3.0, -2.4, 0.55, -0.05), (1.5, -2.8, 0.85, 0.07), (2.8, -0.2, 0.9, -0.06), (3.3, -3.2, 1.25, -0.08)]),
               (-6.2, 10.5, [(2.4, -1.0, 0.9, 0.06), (3.2, 0.6, 0.5, -0.04)]),
               (8.0, 13.0, [(-1.9, -1.2, 1.0, -0.06), (-2.6, 0.8, 0.5, 0.05)]),
               (-4.5, 21.0, [(2.0, -0.8, 1.1, 0.05)]),
               (4.6, 17.0, [(1.6, 1.5, 1.2, -0.06)])],
        walk=[(-0.2, 2.4), (0.6, 5.2), (1.4, 8.0), (1.0, 11.0), (-0.4, 14.5), (-1.0, 18.5), (-0.2, 23.5), (1.2, 29.0), (1.4, 36.0)],
        limbs=[([(3, -1, 2.0), (7, 5, 1.4), (11, 9, 1.0)], 5.8, [(2, 3, 6, 4), (12, 1, 6, 2.5), (9, 10, 4, 3), (4, 17, 5, 5), (8, 24, 3, 3)]),
               ([(61, 1, 2.0), (56, 6, 1.4), (53, 9, 1.0)], 4.6, [(58, 4, 6, 4), (51, 1, 6, 2.5), (53, 11, 4, 3), (60, 18, 5, 5), (57, 25, 3, 3)])],
        owl=dict(z=2.9, x=45, foot=36, limb=[(64, 42, 2.4), (59, 40, 1.8), (54, 38.4, 1.4), (49, 36.6, 1.2), (45, 35.4, 1.0), (42, 33.4, 1.0)]),
        shaft_angle=24.0,
        shafts=[(12, 4.0, 9.0, 6), (24, 3.0, 15.0, 8), (32, 5.0, 11.0, 8), (44, 3.0, 20.0, 10)],
        face=True,
    ),
}


def still(art):
    """Everything that does not move: (the Stage, the boardwalk's mask)."""
    P = PLAN[art]
    cam = Camera(*P['cam'], eye=EYE)
    S = Stage(cam)
    air(S, P)
    c = P['canopy']
    low = far_canopy(S, c['line'], c['foot'], c['z'], gap=c.get('gap'))
    for i, (X, z, th) in enumerate(P['far']):
        x = int(np.clip(np.round(cam.col(X, z)), 0, N - 1))
        trunk(S, X, z, th, th * 2.0, 2.6, seed=20 + i, top=low[x] - 1)
    for X, z, th, base, fh, seed, lean, sway in P['trunks']:
        x = int(np.clip(np.round(cam.col(X, z)), 0, N - 1))
        trunk(S, X, z, th, base, fh, seed=seed, lean=lean, sway=sway)
    for X, z, picks in P['knees']:
        knees(S, X, z, picks, seed=int(z))
    deck, along = boardwalk(S, P['walk'])
    for pts, z, sprays in P['limbs']:
        limb(S, pts, z)
        for j, (x, y, rx, ry) in enumerate(sprays):
            spray(S, x, y, rx, ry, z - 0.3, seed=j + int(z * 3))
    o = P['owl']
    limb(S, o['limb'], o['z'] + 0.1, step=3.2)
    return S, deck


_STILL = {}


def lay_rgb(S):
    im = np.zeros((N, N, 3))
    S.lay(im)
    return im


def mist(S, im, P, in_air):
    """The morning mist between us and each thing: its colour taken by its depth toward the sky and mist behind it (shafts and all); on the face the trunks in the middle also dissolve
    upward into it from row 36 to row 26, so that the clock's ground stays plain."""
    z = S.z
    zz = np.where(np.isfinite(z), np.where(z > 90, CANOPY_MIST, np.minimum(z, 60.0)), 0)
    a = np.where(np.isfinite(z), 1 - np.exp(-zz / HAZE_REACH), 0.0)
    if P['face']:
        side = np.clip((XX - 9.5) / 3.0, 0, 1) * np.clip((54.5 - XX) / 3.0, 0, 1)
        lift = np.clip((36.0 - YY) / 10.0, 0, 1) * side * (np.isfinite(z) & (z > 9))
        a = a + (1 - a) * lift
    B = Stage(S.cam)
    air(B, P)
    B.lift(in_air > 0, in_air)
    hz = lay_rgb(B)
    return im * (1 - a[..., None]) + hz * a[..., None]


def water(S, im, P, light):
    """The still black water: the scene mirrored about each thing's own waterline (nearest wins), darkened and taken toward the tea-brown of the water by how bright it is; brighter
    toward the horizon where the water mirrors more; lifted where a shaft lands."""
    cam = S.cam
    h = cam.h
    wet = (~np.isfinite(S.z) | (S.z > 80)) & (YY + 0.5 > S.wl + 0.01) & (YY >= h)
    refl = np.zeros((N, N, 3))
    best = np.full((N, N), np.inf)
    ys, xs = np.nonzero(YY < S.wl)
    t = np.round(2 * S.wl[ys, xs] - ys - 1).astype(int)
    ok = (t >= 0) & (t < N)
    ys, xs, t = ys[ok], xs[ok], t[ok]
    zs = np.where(np.isfinite(S.z[ys, xs]), S.z[ys, xs], 1e9)
    order = np.argsort(-zs, kind='stable')
    for j in order:
        if zs[j] <= best[t[j], xs[j]]:
            best[t[j], xs[j]] = zs[j]
            refl[t[j], xs[j]] = im[ys[j], xs[j]]
    hole = wet & ~np.isfinite(best)
    for _ in range(N):
        if not hole.any():
            break
        up = np.roll(refl, 1, 0)
        upok = np.roll(np.isfinite(best), 1, 0)
        fill = hole & upok
        refl[fill] = up[fill]
        best[fill] = 0
        hole &= ~fill
    soft = refl.copy()                                          # still water, but not glass: each row a little softened along itself
    soft[:, 1:-1] = 0.25 * refl[:, :-2] + 0.5 * refl[:, 1:-1] + 0.25 * refl[:, 2:]
    refl = soft
    lum = refl @ np.array([0.299, 0.587, 0.114]) / 255.0
    far = np.clip(1 - (YY - h) / 14.0, 0, 1)
    k = np.clip((lum - 0.04) / 0.68, 0, 1)
    step = 0.9 + 9.6 * k ** 1.15 * (0.45 + 0.55 * far) + light
    # long soft ripple lines, a little lighter and darker by turns, so that dark mirrored bases read as water, not as blocks
    step = step + 0.9 * (vn(XX / 6.0, YY / 0.8, 1.0, 31) - 0.5)
    # a pale line where each thing meets the water
    meet = wet & ~np.roll(wet, 1, 0) & np.roll(np.isfinite(S.z), 1, 0) & (YY > h)
    step = step + 2.2 * meet
    tea = colours('sc_blackwater', whole(np.clip(step, 0, 9.5), 4))
    mixed = tea * 0.7 + refl * (0.3 * k)[..., None]
    out = im.copy()
    out[wet] = mixed[wet]
    return out, wet


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    base, deck = _STILL[art]
    S = base.copy()
    cam = S.cam
    k = strength(p)
    free = calm_free(art)
    gain = 1.0 - (1.0 - k) * free
    # the shafts: light falls on what lies at or beyond the depth each passes, the mist inside each glows, a pool on the water or the planks where each lands
    on_water = np.zeros((N, N))
    in_air = np.zeros((N, N))
    for b, z in shaft_band(P):
        reach = cam.row(0.0, z)
        b = b * (YY <= reach + 1.5)
        lit = b * gain
        behind = np.isfinite(S.z) & (S.z >= z)
        S.lift(behind & (lit > 0.02), 2.0 * lit)
        S.lift(~np.isfinite(S.z) & (lit > 0.02), 3.0 * lit)
        in_air = np.maximum(in_air, 3.0 * lit)
        on_deck = deck & (np.abs(S.z - z) < 2.0) & (lit > 0.02)
        S.lift(on_deck, 1.4 * lit)
        pool = np.exp(-((YY + 0.5 - reach) / 1.4) ** 2) * b * gain
        on_water = np.maximum(on_water, pool * 2.2)
    o = P['owl']
    owl = Stage(cam)
    owl.sprite(owl_rows(p), o['x'], o['foot'], OWL_INK)
    on = owl.step >= 0
    for i, name in enumerate(owl.names):
        m = on & (owl.name == i)
        S.paint(m, name, owl.step, o['z'])
    im = lay_rgb(S)
    im = mist(S, im, P, in_air)
    im, wet = water(S, im, P, on_water)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'swamp')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_day', i / 10))) for t in TEXT for i in range(47, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_congaree_haze', i / 10))) for t in TEXT for i in range(70, 101)) >= 4.55
    skies = {'congaree canopy gap': [(y, pk.shade('sc_day', s)) for y, s in ((0, 6.6), (20, 7.6))] + [(27, pk.shade('sc_congaree_haze', 7.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
