"""boiled-peanut-stand: a roadside stand with a steaming kettle of peanuts, paper bags, a pickup, pines, an old dog guarding the change jar; South Carolina, held for 2028, on a 64x64 LED panel.

The picture. A plain wooden roadside stand on the sandy shoulder of a two-lane country road, under tall longleaf pines in the late-afternoon sun. In front of its counter a big steel kettle
stands on a low gas burner, full to the rim with peanuts in their shells, a ladle leaning out of it and steam rising from it in slow ragged plumes; small blue-and-gold flame tongues
lick under the pot. On the counter stand brown paper bags of unlike heights with gaps between them, most rolled
open on a heap of peanuts, one folded shut. An old black-and-tan dog with a grey muzzle lies on the sand in front of the counter beside an upturned crate, and on the crate a glass jar
with a tin lid and coins in its bottom. An ordinary old pickup in faded red, an invented plain model with no badge, grille mark or lettering, is parked at an angle on the shoulder
beyond, nose toward the road; the road runs away to the left. Across it a dark band of pine woods; the longleafs' straight bare trunks rise into a gold sky, their crowns tufts on
crooked limbs. No signs, prices, lettering or brands anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Steam rises the whole time, one row a pose, leaning a little with the breeze. The dog lies with its head on
its paws, lifts it, looks along the road, thumps its tail once, and lays its head down again. Frame 0: the head raised, beside the jar.

The face. The sky holds the clock; the woods stay below row 30, the pines rise only in the side columns, and the steam fades out under row 29.

Scale (an adult 1.7 m; the pickup 5.6 m long and 1.9 m tall; the dog 0.9 m long, 0.3 m lying, 0.5 m with its head up; the kettle 0.75 m across on a 0.35 m burner; bags 0.25-0.4 m; the
jar 0.2 m; pines 20-25 m). One pinhole camera per version, the eye 1.7 m up and level, the sun low on the left and a little behind. Art: f = 70 px a metre at 1 m, horizon on row 30;
the kettle 3.6 m away (19 px a metre: 15 px across, its rim on row 44), the dog 3.8 m (18 px a metre: its body 13 px, 5 rows lying, 8 with the head up), the counter 5.4 m (13 px a
metre: 0.9 m high on rows 40-52), the eave 2.2 m and the ridge 2.9 m, the pickup 15 m (4.7 px a metre: 9 rows, 21 px seen at its angle); the far woods 60-100 m. Face: f = 48,
horizon on row 42; the kettle 3.7 m (11 px), the counter 5.5 m, the pickup 12 m, the same dog and pickup sprites.

Ramps: the series' sc_* (see "Set by the opener of South Carolina" in the brief), and three of this design's own: sc_peanut_kettle (steel in warm low sun), sc_peanut_tin (a rusted tin
roof) and sc_peanut_truck (sun-faded red paint)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boiled-peanut-stand'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Boiled Peanuts", "category": "creative",
        "description": "A roadside stand under tall longleaf pines in the late afternoon sun: a big steel kettle of boiled peanuts steaming on its burner, paper bags on the counter, "
                       "a pickup on the sandy shoulder and an old dog lying by the change jar. #southcarolina #boiledpeanuts #pixelart"}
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
    # ---- the peanut stand's own (sc_peanut_*): the steel kettle in warm low sun, the stand's rusted tin roof, the pickup's faded paint
    # the kettle: cool grey steel in shade (0-3) to warm cream where it takes the sky and the sun (8-10)
    'sc_peanut_kettle': pk.make_ramp(['#16181E', '#34383E', '#5E6064', '#949088', '#CCC0A8', '#FFF0D6']),
    # old corrugated tin gone to rust: dark rust under the eaves (0-2), rust (3-6), the unrusted grey where the sun catches it (8-10)
    'sc_peanut_tin': pk.make_ramp(['#1E1210', '#40221A', '#6A3624', '#8E5232', '#AE7A5A', '#CCB4A0']),
    # the pickup's sun-faded paint: an old dull red, plum shade (0-2), faded red (4-6), chalky where the sun hits (8-10)
    'sc_peanut_truck': pk.make_ramp(['#22161E', '#44202A', '#6E3234', '#94483E', '#B87262', '#DCAA98']),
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


# ---- light and ground

# the sun: low in the south-west, beyond the panel's left edge and a little behind the camera, so the fronts facing us are lit from the left and shadows fall to the right
SUN_X = -0.80                     # sideways reach of a shadow per metre of height, in metres (to the right on screen)
SUN_Z = 0.55                      # its reach away from the camera per metre of height


def sky(T, stops, glow):
    """The low gold afternoon sky from (row, step) stops on sc_honey, in quarter steps; glow: (column, row, reach, lift) toward the sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = glow
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.7 * r)) ** 2)
    T.put(YY < N, 'sc_honey', whole(np.clip(s, 0, 10), 4))


def woods(T, cam, top, seed=5):
    """The far pine woods across the road: a dark band from the horizon up to a ragged skyline of rounded crowns (rows near `top`), lit a little on their left, with a few trunks
    and a darker understory at its foot."""
    rng = np.random.default_rng(seed)
    line = np.full(N, float(cam.h))
    x = -3.0
    while x < N + 3:
        w = rng.uniform(2.2, 4.2)
        h = rng.uniform(0.0, 3.4)
        c = x + w
        u = np.clip((np.arange(N) + 0.5 - c) / w, -1, 1)
        bump = (top - h) + 0.9 * w * (1 - np.sqrt(1 - u * u))
        line = np.minimum(line, np.where(np.abs(np.arange(N) + 0.5 - c) < w, bump, cam.h))
        x += w * rng.uniform(1.1, 1.6)
    line = line + 0.6 * (vn(np.arange(N), 0 * np.arange(N), 1.3, seed) - 0.5)
    top_row = np.round(line)[None, :]
    on = (YY >= top_row) & (YY <= cam.h)
    depth = YY - top_row
    lit = (vn(XX / 2.2, YY / 1.6, 1.0, seed + 1) - 0.5)
    T.put(on, 'sc_pine', whole(2.6 - 0.12 * np.clip(depth, 0, 8) + 0.9 * lit + 0.9 * (depth < 1.5) * (vn(XX, YY, 1.6, seed + 2) > 0.45), 2))
    foot = on & (YY >= cam.h - 3)
    T.put(foot, 'sc_pine', whole(1.4 + 0.6 * (vn(XX / 1.4, YY, 1.0, seed + 3) - 0.5), 2))
    return on


def ground(T, cam, road, seed=9):
    """The ground from the horizon down, traced pixel by pixel on the ground plane: a two-lane road (road: angle, offset, width) receding to the left, grey asphalt with a white edge
    line and a double yellow centre line, then the sandy shoulder in the low sun with soft drifts of pine straw. Each pixel is the average of 4 x 4 points. Returns the masks
    {'road', 'sand'}."""
    a, c, width = road
    ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a))
    asphalt = np.zeros((N, N))
    edge = np.zeros((N, N))
    centre = np.zeros((N, N))
    k = 4
    for i in range(k):
        for j in range(k):
            yy, xx = YY + (j + 0.5) / k, XX + (i + 0.5) / k
            Z = cam.f * cam.eye / np.maximum(yy - cam.h, 1e-3)
            X = (xx - cam.cx) * Z / cam.f
            w = X * ca - Z * sa + c                   # across the road: 0 its right edge, negative over it
            asphalt += (w < 0) & (w > -width)
            edge += (w < -0.08) & (w > -0.24)
            centre += (np.abs(w + width / 2 - 0.11) < 0.07) | (np.abs(w + width / 2 + 0.11) < 0.07)
    below = YY > cam.h
    asphalt, edge, centre = asphalt / k / k, edge / k / k, centre / k / k
    Z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.3)
    sand = below & (asphalt < 0.5)
    tone = 5.6 + 0.5 * np.clip((Z - 6) / 20, 0, 1) + 0.5 * (vn(XX / (1 + 6 / Z), YY / 1.2, 1.0, seed) - 0.5)
    straw = vn(XX / 3.0, YY / 1.4, 1.0, seed + 1) > 0.66
    T.put(sand, 'sc_sand', whole(tone - 0.7 * straw, 2))
    rd = below & (asphalt >= 0.5)
    T.put(rd, 'sc_asphalt', whole(4.6 + 0.6 * np.clip((Z - 6) / 20, 0, 1) + 0.4 * (vn(XX / 3, YY / 1.5, 1.0, seed + 3) - 0.5), 2))
    T.put(rd & (edge > 0.3), 'sc_tabby', whole(5.6 + 1.2 * np.clip(edge, 0, 1), 2))
    T.put(rd & (centre > 0.3), 'sc_hickory', whole(5.0 + 1.6 * np.clip(centre, 0, 1), 2))
    return {'road': rd, 'sand': sand}


# ---- longleaf pines

def trunk(T, x, top, foot, w=2, seed=1):
    """A longleaf pine's straight trunk from row `top` to `foot`, w px wide: lit orange-brown plates on its left (the sun's side), grey-brown on its right."""
    on = box(x, top, x + w - 1, foot)
    plate = vn(XX, YY / 1.5, 1.0, seed) - 0.5
    lit = XX == x
    T.put(on & lit, 'sc_russet', whole(3.8 + 0.8 * plate, 2))
    T.put(on & ~lit, 'sc_bark', whole(2.6 + 0.8 * plate, 2))
    return on


def tufts(T, spots, seed=3):
    """Longleaf crowns: crooked limbs ending in tufts of long needles. spots: (x, y, r, limb) per tuft: a ragged clump r px across at (x, y), its limb to the trunk at column limb (or
    None), dark green with a lit upper left and loose needle ends round its edge."""
    on = np.zeros((N, N), bool)
    for i, (x, y, r, limb) in enumerate(spots):
        if limb is not None:
            for t in np.linspace(0, 1, 24):
                lx = limb + (x - limb) * t
                ly = y + 1.2 + 1.5 * (1 - t) * t * 2 - 1.0 * t
                T.dot(lx, ly, 'sc_bark', 2.2)
        d = np.hypot((XX + 0.5 - x) / r, (YY + 0.5 - y) / (0.62 * r)) + 0.45 * (vn(XX * 1.7, YY * 1.7, 1.0, seed + i) - 0.5)
        here = d < 1.0
        face = -(XX + 0.5 - x) * 0.6 - (YY + 0.5 - y) * 0.8
        T.put(here, 'sc_pine', whole(2.6 + 2.2 * np.clip(face / r, -0.4, 1.0) + 0.6 * (vn(XX * 2, YY * 2, 1.0, seed + 7 * i) - 0.5), 2))
        on |= here
    return on


# ---- the stand

def stand(T, S, seed=2):
    """A plain wooden roadside stand seen from in front: a counter of weathered horizontal boards on the sand, its top a lit plank lip; two square posts at its ends up to a
    rusted tin roof that slopes up away from us to its ridge (its front slope seen, the eave's shadow under it); a dark board back wall in the roof's shade. S: measures in px.
    Returns the masks {'counter', 'top', 'wall', 'roof', 'posts', 'all'}."""
    x0, x1, foot, top = S['x0'], S['x1'], S['foot'], S['top']
    eave, ridge, (rx0, rx1), (kx0, kx1) = S['eave'], S['ridge'], S['roof'], S['ridge_x']
    wall = box(x0, eave + 1, x1, top - 1)
    T.put(wall, 'sc_wood', whole(1.6 + 0.4 * (vn(XX / 3, YY, 1.0, seed) - 0.5) + 0.5 * ((YY - eave) % 4 == 0) * 0 + 0.6 * np.clip((YY - eave - 2) / 10, 0, 1), 2))
    T.put(box(x0, eave + 1, x1, eave + 1), 'sc_wood', 0.8)                     # the eave's shadow
    roof = poly([(rx0 - 0.01, eave + 0.99), (kx0, ridge - 0.01), (kx1 + 1, ridge - 0.01), (rx1 + 1.01, eave + 0.99)])
    rust = vn(XX / 2.5, YY / 1.2, 1.0, seed + 3)
    T.put(roof, 'sc_peanut_tin', whole(4.0 + 1.0 * (YY - ridge) / max(1, eave - ridge) + 1.6 * (rust - 0.5) + 1.2 * (rust > 0.74) + 0.6 * ((XX - rx0) < (eave - YY) * 0.2), 2))
    T.put(roof & (YY == eave), 'sc_peanut_tin', 7.2)                          # the tin's lit lower edge
    T.put(roof & (YY == ridge), 'sc_peanut_tin', 3.0)                         # the ridge cap
    posts = np.zeros((N, N), bool)
    for px in S['posts']:
        p = box(px, eave + 1, px + 1, top - 1)
        T.put(p & (XX == px), 'sc_wood', 4.6)
        T.put(p & (XX == px + 1), 'sc_wood', 3.2)
        posts |= p
    counter = box(x0 - 1, top, x1 + 1, foot)
    seam = np.zeros((N, N), bool)
    for r in S['seams']:
        seam |= YY == r
    T.put(counter, 'sc_wood', whole(5.2 + 0.5 * (vn(XX / 4, YY / 0.8, 1.0, seed + 5) - 0.5) - 1.4 * seam - 0.5 * (YY == foot) - 0.6 * (XX == x1 + 1), 2))
    lip = box(x0 - 1, top, x1 + 1, top)
    T.put(lip, 'sc_wood', 7.0)
    T.put(lip & (XX == x1 + 1), 'sc_wood', 5.4)
    return {'counter': counter, 'top': lip, 'wall': wall, 'roof': roof, 'posts': posts, 'all': wall | roof | posts | counter}


def bags(T, top, specs):
    """Brown paper bags of boiled peanuts standing on the counter with gaps between them, each 3 px wide: (x, height, open). An open bag's top is rolled back in a pale rim with
    peanuts heaped in it; a closed one is folded over in a darker flap. Lit on the left."""
    on = np.zeros((N, N), bool)
    for x, h, opened in specs:
        y0 = top - h
        body = box(x, y0 + 1, x + 3, top - 1)
        T.put(body, 'sc_paper', whole(3.4 + 0.8 * (XX == x) - 0.8 * (XX == x + 3) - 0.4 * (YY == top - 1) + 0.4 * ((XX + YY + x) % 3 == 0) * (XX > x) * (XX < x + 3), 2))
        if opened:
            T.put(box(x, y0 + 1, x + 3, y0 + 1), 'sc_paper', 5.0)             # the rolled rim, crinkled
            T.dot(x, y0 + 1, 'sc_paper', 6.0)
            T.dot(x + 2, y0 + 1, 'sc_paper', 4.2)
            T.dot(x, y0, 'sc_peanut', 6.4)                                   # peanuts heaped in it
            T.dot(x + 1, y0, 'sc_peanut', 4.6)
            T.dot(x + 2, y0, 'sc_peanut', 5.8)
            T.dot(x + 3, y0, 'sc_peanut', 3.6)
            on |= box(x, y0, x + 3, y0)
        else:
            T.put(box(x, y0, x + 3, y0), 'sc_paper', 2.6)                     # the folded flap
            T.dot(x, y0, 'sc_paper', 4.0)
            on |= box(x, y0, x + 3, y0)
        on |= body
    return on


# ---- the kettle on its burner

def kettle(T, K, seed=4):
    """A big steel kettle on a low gas burner and a ladle leaning out of the pot. K: the kettle's left
    column `x`, width `w`, its rim row `rim`, the depth of its top ellipse in rows `open_rows`, its body to row `base`, the burner's foot row `foot`. The pot is a cylinder lit from
    the left, its open top full of peanuts in their shells in a darker brine. Returns the masks {'pot', 'all'} and the brine's middle (x, y)."""
    x, w, rim, er, base, foot = K['x'], K['w'], K['rim'], K['open_rows'], K['base'], K['foot']
    cx, r = x + w / 2.0, w / 2.0
    u = np.clip((XX + 0.5 - cx) / r, -1, 1)
    body = (np.abs(XX + 0.5 - cx) < r) & (YY > rim + er / 2) & (YY <= base)
    face = -0.75 * u + 0.45 * np.sqrt(1 - u * u)
    shine = np.exp(-((u + 0.45) / 0.16) ** 2)
    T.put(body, 'sc_peanut_kettle', whole(3.6 + 3.2 * face + 2.4 * shine - 0.6 * (YY == base), 2))
    bands = body & ((YY == rim + er // 2 + 3) | (YY == base - 2))                   # two rolled bands round the pot
    T.lift(bands, -1.0)
    top_ell = (((XX + 0.5 - cx) / r) ** 2 + ((YY + 0.5 - rim - er / 2.0) / (er / 2.0 + 0.5)) ** 2) < 1.0
    inner = (((XX + 0.5 - cx) / (r - 1.0)) ** 2 + ((YY + 0.5 - rim - er / 2.0) / (er / 2.0 - 0.3)) ** 2) < 1.0
    T.put(top_ell & ~inner, 'sc_peanut_kettle', whole(7.4 - 2.6 * (XX + 0.5 > cx + r * 0.5), 2))    # the rim
    T.put(inner, 'sc_peanut', 1.8)                                              # the brine between the shells
    rng = np.random.default_rng(seed)
    ys, xs = np.nonzero(inner)
    for i in rng.permutation(len(xs)):                                           # peanuts in their shells, each two pixels, lying every way, in a fixed order
        x0_, y0_ = int(xs[i]), int(ys[i])
        dx_, dy_ = ((1, 0), (1, 0), (0, 1), (1, -1))[int(rng.integers(4))]
        tone = 6.8 - 1.8 * max(0.0, (x0_ + 0.5 - cx) / r) - rng.uniform(0, 1.2)
        if rng.uniform() < 0.62:
            T.dot(x0_, y0_, 'sc_peanut', tone)
            if inner[min(N - 1, max(0, y0_ + dy_)), min(N - 1, x0_ + dx_)]:
                T.dot(x0_ + dx_, y0_ + dy_, 'sc_peanut', tone - 1.4)
    # the burner: a squat ring of black steel under the pot, three splayed legs, and small blue-and-gold flame tongues with dark gaps between them
    ring = box(int(cx - r + 1), base + 1, int(cx + r - 2), base + 1)
    T.put(ring, 'sc_tabby', whole(3.4 - 1.6 * (XX + 0.5 > cx), 2))
    flame = np.zeros((N, N), bool)
    T.put(box(int(cx - r + 2), base + 2, int(cx + r - 3), base + 2), 'sc_steel', 0.4)
    for i, (fx, hgt) in enumerate(((int(cx - r + 3), 2), (int(cx) - 1, 1), (int(cx) + 2, 2))):
        T.dot(fx, base + 2, 'sc_steel', 4.4)                                  # the blue foot of the flame
        flame[base + 2, fx] = True
        if hgt > 1:
            T.dot(fx, base + 1, 'sc_fire', 4.8 + 0.6 * i)                       # its gold tongue licking up under the pot
        else:
            T.dot(fx + 1, base + 2, 'sc_fire', 4.2)
            flame[base + 2, fx + 1] = True
    legs = np.zeros((N, N), bool)
    for lx in (cx - r + 1, cx + r - 2):
        for yy in range(base + 2, foot + 1):
            T.dot(lx, yy, 'sc_tabby', 3.0 if lx < cx else 1.6)
            legs[yy, int(round(lx))] = True
        T.dot(lx + (-1 if lx < cx else 1), foot, 'sc_tabby', 2.4 if lx < cx else 1.4)    # its foot
        legs[foot, int(round(lx + (-1 if lx < cx else 1)))] = True
    T.put(box(int(cx - r + 2), base + 3, int(cx + r - 3), base + 3) & ~legs, 'sc_tabby', 1.2)   # the burner's iron bowl
    # the ladle: its handle leaning out of the pot to the right, the bowl down in the peanuts
    lad = np.zeros((N, N), bool)
    hx0, hy0 = K['ladle']
    for s in np.linspace(0, 1, 16):
        xx, yy = hx0 - 4.0 * s, rim + er / 2.0 - 0.5 - 6.0 * s
        T.dot(xx, yy, 'sc_peanut_kettle', 7.4 - 3.0 * s)
        lad[int(round(yy)), int(round(xx))] = True
    pot = body | top_ell
    return {'pot': pot, 'ladle': lad, 'all': pot | ring | flame | legs | lad | box(int(cx - r + 2), base + 3, int(cx + r - 3), base + 3)}, (cx, rim + er / 2.0)


# ---- the old dog, in side profile lying on the sand and facing right toward the change jar
# T tail, L coat lit (its back, in the sun from the left), B coat, b brindle, D belly in shade, E ear, M grey muzzle, m muzzle in shade, N nose, e eye, P paws
# each pose whole: the neck (3 px or more) joins the back of the skull to the shoulders, the chest comes down to the front legs folded forward along the sand, the ear hangs
# from the top of the skull; lying, the head rests on the paws, still joined to the body
DOG = {
    'up': ['............LLLL....',
           '...........LLEELeg..',
           '..........LBBEEgMMN.',
           '...LLLL..BBBBEBmmm..',
           '..LBBBBLLLBBBBB.....',
           '.LBbbBBBBBBBBBB.....',
           '.TBbBBBDDDDDBBB.....',
           'TTDPPDDDDDDDBPPPPPP.'],
    'mid': ['....................',
            '............LLLL....',
            '...........LLEELeg..',
            '...LLLL...LBBEEgMMN.',
            '..LBBBBLLLBBBBEBmmm.',
            '.LBbbBBBBBBBBBB.....',
            '.TBbBBBDDDDDBBB.....',
            'TTDPPDDDDDDDBPPPPPP.'],
    'down': ['....................',
             '....................',
             '....................',
             '...LLLL.............',
             '..LBBBBLLLLLLLLL....',
             '.LBbbBBBBBBBLEELBg..',
             '.TBbBBBDDDDBBEEgMMN.',
             'TTDPPDDDDDDDPPPPmmP.'],
}
DOG_INK = dict(L=('sc_dog', 5.6), B=('sc_dog', 4.2), b=('sc_dog', 3.0), D=('sc_dog', 3.0), E=('sc_dog', 1.4), M=('sc_oyster', 7.2), m=('sc_oyster', 5.0),
               g=('sc_oyster', 6.0), N=('sc_dog', 0.0), e=('sc_dog', 0.0), P=('sc_dog', 6.6), T=('sc_dog', 3.4))


def dog_rows(head, tail_up):
    """The dog's rows: head raised (up), half down (mid) or resting on its paws (down, the eye closed), and the tail lying on the sand or lifted in its one thump."""
    rows = [list(r) for r in DOG[head]]
    if tail_up:
        rows[7][0], rows[7][1] = '.', 'D'
        rows[5][0], rows[4][0] = 'T', 'T'
    return [''.join(r) for r in rows]


# ---- the change jar on an upturned crate: glass with a tin lid, coins in its bottom
# k a flat grey tin lid, g the glass's pale left edge, w its one highlight, h its right edge, clear glass between (the background shows through); a low flat heap of coins in the
# bottom third: C copper, S dull silver, G a little gold
JAR = ['kkkkk',
       'gw..h',
       'g...h',
       'g...h',
       'gCSGh',
       'gSCSh']
JAR_INK = dict(k=('sc_tabby', 5.2), g=('sc_steam', 6.4), w=('sc_steam', 9.4), h=('sc_steam', 4.6), C=('sc_cypress', 4.4), S=('sc_oyster', 5.8), G=('sc_hickory', 5.2))
CRATE = ['tttttt',
         'ssssss',
         'dddddd',
         'ssssss',
         'ffffff']
CRATE_INK = dict(t=('sc_wood', 6.8), s=('sc_wood', 5.0), d=('sc_wood', 1.6), f=('sc_wood', 3.8))


# ---- the pickup: an invented plain old pickup in faded red, seen three-quarter from the front left, nose toward the road; no badge, no lettering, no maker's grille
# a the cab's flat roof, w windshield, G its one side window, p the cab's back pillar, k the open bed's dark inside, t its near top rail (a straight line), e and E the
# tailgate's edge, h the hood lit, b the front lit, L a small headlight, R the near corner, r the side, B a plain bumper, d shade under the body, O black tyre, o its small grey hub
TRUCK = ['.....aaaaaa.........',
         '....wwGGGGp.........',
         '...wwwGGGGp.........',
         'hhhhhhrrrrrkkkkkkkke',
         'bbbbLRrrrrrttttttttE',
         'bbbbbRrrrrrrrrrrrrrE',
         'BBBBBdOOOddddOOOdddE',
         '.....OOoO....OOoO...',
         '.....OOOO....OOOO...',
         '......OO......OO....']
TRUCK_INK = dict(a=('sc_peanut_truck', 6.6), w=('sc_slate', 3.6), G=('sc_slate', 1.8), p=('sc_peanut_truck', 3.6), k=('sc_wood', 0.8),
                 t=('sc_peanut_truck', 6.2), e=('sc_peanut_truck', 5.4), E=('sc_peanut_truck', 3.0), h=('sc_peanut_truck', 6.8), b=('sc_peanut_truck', 7.2), L=('sc_lamp', 8.0),
                 R=('sc_peanut_truck', 5.8), r=('sc_peanut_truck', 4.4), B=('sc_tabby', 5.0), d=('sc_peanut_truck', 1.8), O=('sc_asphalt', 0.4), o=('sc_tabby', 5.6))


# ---- steam

def steam_alpha(p, src, rise, top, cap, seed=6):
    """How thick the steam is over each pixel at pose p: one unbroken column from the brine at src (x, row), rising `rise` rows, widening and leaning a little to the right with
    the breeze as it climbs, thinning out at the top; ragged plumes ride up it one row a pose (their pattern repeats every 16 and 32 rows, so the loop closes). Nothing above row
    `cap`. Blurred 3 x 3 and held to sixths, so that it rises in soft shapes."""
    sx, sy = src
    h = np.clip(sy - YY, 0, None)
    t = np.clip(h / rise, 0, 1)
    sway = 0.8 * np.sin(2 * np.pi * (p / BEATS) + h / 7.0)
    cx = sx + 0.12 * h + 0.004 * h * h + sway * t
    width = 1.5 + 0.12 * h
    across = np.exp(-((XX + 0.5 - cx) / width) ** 2)
    phase = 2 * np.pi * (YY + p) / 16.0 + 2 * np.pi * XX / 11.0
    puffs = 0.50 + 0.30 * np.sin(phase) + 0.20 * np.sin(2 * np.pi * (YY + p) / 32.0 * 2 - 2 * np.pi * XX / 17.0 + seed)
    a = across * puffs * (1 - t) ** 1.8 * (YY < sy) * (YY >= max(cap, top))
    a = a * np.clip((sy - YY) / 2.0, 0, 1)
    pad = np.pad(a, 1, mode='edge')
    a = sum(pad[1 + dy:1 + dy + N, 1 + dx:1 + dx + N] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9.0
    a[YY < max(cap, top)] = 0
    return np.round(np.clip(a * 2.0, 0, 0.85) * 6) / 6


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(70.0, 30),
        sky=[(0, 4.4), (8, 5.6), (16, 6.6), (30, 7.6)],
        glow=(-4, 18, 22, 0.8),
        woods_top=16,
        road=(-28.0, -0.81, 6.8),
        trunks=[(1, 0, 30, 2), (14, 3, 30, 1), (47, 0, 16, 2), (61, 0, 18, 2)],
        tufts=[(3, 2, 4.0, 1.5), (-1, 7, 3.2, 1.5), (7, 9, 3.0, 2), (14, 2, 3.0, 14.5), (18, 6, 2.6, 14.5), (10, 0, 2.6, None),
               (43, 2, 3.4, 48), (50, 6, 3.6, 48), (47, 9, 2.6, 48), (57, 3, 3.6, 62), (64, 7, 3.8, 62), (59, 10, 2.8, 62), (53, 0, 2.6, None)],
        stand=dict(x0=23, x1=62, foot=52, top=40, eave=23, ridge=17, roof=(19, 63), ridge_x=(21, 63), posts=(23, 61), seams=(43, 46, 49)),
        bags=[(37, 4, True), (43, 5, True), (49, 3, False), (54, 5, True)],
        kettle=dict(x=19, w=15, rim=44, open_rows=4, base=55, foot=62, ladle=(23, 0)),
        crate=(57, 61), jar=(58, 56),
        dog=(37, 62),
        truck=(2, 38),
        cap=0,
    ),
    False: dict(
        cam=(48.0, 42),
        sky=[(0, 4.4), (14, 5.2), (28, 6.4), (42, 7.4)],
        glow=(-4, 30, 18, 0.6),
        woods_top=30,
        road=(-24.0, 1.4, 6.8),
        trunks=[(2, 0, 42, 2), (58, 0, 31, 2)],
        tufts=[(4, 2, 3.6, 2.5), (0, 7, 3.0, 2.5), (8, 10, 2.4, 2.5), (60, 2, 3.4, 58.5), (55, 8, 2.6, 58.5), (63, 10, 3.0, 58.5)],
        stand=dict(x0=27, x1=60, foot=56, top=47, eave=37, ridge=31, roof=(24, 63), ridge_x=(26, 61), posts=(27, 59), seams=(50, 52, 54)),
        bags=[(39, 4, True), (45, 5, True), (50, 3, False), (54, 4, True)],
        kettle=dict(x=24, w=11, rim=49, open_rows=3, base=57, foot=62, ladle=(27, 0)),
        crate=(57, 63), jar=(58, 58),
        dog=(37, 63),
        truck=(6, 49),
        cap=29,
    ),
}

# the story in poses (32 a loop): the dog lies with its head on its paws, lifts it, looks along the road, thumps its tail once, and lays its head down again
LIFT, LOOK, THUMP, LOWER = 4, 6, 11, 18
STORY_AT_0 = 12                   # frame 0 is a moment of the story with the head up (an even number of poses, so the beat holds)


def dog_pose(s):
    if LIFT <= s < LIFT + 2 or LOWER <= s < LOWER + 2:
        head = 'mid'
    elif LIFT + 2 <= s < LOWER:
        head = 'up'
    else:
        head = 'down'
    return head, THUMP <= s < THUMP + 2


def scene(art, p=0):
    P = PLAN[art]
    s = (p + STORY_AT_0) % BEATS
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], P['glow'])
    woods(T, cam, P['woods_top'])
    gd = ground(T, cam, P['road'])
    for i, (x, top, foot, w) in enumerate(P['trunks']):
        trunk(T, x, top, foot, w, seed=i)
    tufts(T, P['tufts'])
    # the pickup and its shadow on the sand to its right
    tx, tfoot = P['truck']
    tr = Tones()
    tmask = tr.sprite(TRUCK, tx, tfoot, TRUCK_INK)
    T.lift(poly([(tx + 18, tfoot - 1.5), (tx + 22, tfoot - 2.5), (tx + 27, tfoot - 1.5), (tx + 26, tfoot + 0.6), (tx + 17, tfoot + 0.9)]) & gd['sand'], -1.6)
    T.lift(box(tx + 4, tfoot - 0, tx + 20, tfoot) & gd['sand'], -1.4)
    for i, name in enumerate(tr.names):
        T.put(tmask & (tr.name == i), name, tr.step)
    stand(T, P['stand'])
    # the stand's shadow on the sand in front of the counter, falling right
    st = P['stand']
    T.lift(box(st['x0'], st['foot'] + 1, 63, st['foot'] + 1) & gd['sand'], -1.2)
    bags(T, st['top'], P['bags'])
    K, src = kettle(T, P['kettle'])
    k = P['kettle']
    T.lift(poly([(k['x'] + 6, k['foot'] - 0.5), (k['x'] + 16, k['foot'] - 1.8), (k['x'] + 18, k['foot'] + 0.3), (k['x'] + 8, k['foot'] + 1.2)]) & gd['sand'] & ~K['all'], -1.8)
    cx_, cfoot = P['crate']
    T.lift(box(cx_ + 3, cfoot - 1, cx_ + 9, cfoot) & gd['sand'], -1.4)
    T.sprite(CRATE, cx_, cfoot, CRATE_INK)
    jx, jfoot = P['jar']
    T.lift(box(jx + 1, jfoot - 4, jx + 3, jfoot - 2), 0.8)                       # the background seen through the glass, a little paler
    T.sprite(JAR, jx, jfoot, JAR_INK)
    head, tail = dog_pose(s)
    dx, dfoot = P['dog']
    T.lift(box(dx + 2, dfoot, dx + 19, dfoot) & gd['sand'], -1.0)
    T.sprite(dog_rows(head, tail), dx, dfoot, DOG_INK)
    a = steam_alpha(p, src, 24 if art else 20, 0, P['cap'])
    a[K['ladle']] = 0                       # the ladle's handle stands out of the steam
    return T, a


def frame_at(p, art):
    T, a = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam = colours('sc_steam', np.full((N, N), 9.0))
    return im * (1 - a[..., None]) + steam * a[..., None]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kettle')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_honey', i / 10))) for t in TEXT for i in range(39, 101)) >= 4.55
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/boiled-peanut-stand/')
        ps = [int(a) for a in sys.argv[2:]] or [0]
        W = Image.new('RGB', (len(ps) * 2 * 520, 520), (24, 24, 24))
        for i, p in enumerate(ps):
            for j, art in enumerate((False, True)):
                im = Image.fromarray(np.clip(frame_at(p, art), 0, 255).astype('uint8')).resize((512, 512), 0)
                W.paste(im, ((2 * i + j) * 520, 0))
        W.save(out + 'look.png')
        sys.exit(0)
    skies = {'peanut stand afternoon': [(y, pk.shade('sc_honey', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
