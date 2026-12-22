"""rainbow-row-morning: a row of old houses in pink, yellow, mint and blue on a Charleston street at sunrise, palmettos, a cyclist, long shadows; South Carolina, the opener, on a 64x64 LED panel.

The picture. Rainbow Row in Charleston, the morning after sunrise, seen from the far side of the street. The fronts face east, so the low November sun, behind us and to the left, lights them
full and rakes across them from the left. Four three-storey row houses of old stucco stand side by side, each its own width and height: pink with a plain parapet, a tall yellow one with a
deeper parapet, a narrow mint one set a little back under a shallow hipped roof, and blue with a parapet. Each has shuttered windows with one sash bar, an iron balcony or a window box, and on
the ground floor one street door and one window, unequal. Above the roofs the western sky is lilac high up and rose-peach low down. Palmettos stand on the far sidewalk, one alone and two
together, each a slim, slightly curved trunk with old leaf boots under a starburst of stiff fan fronds with sky between them; their long shadows fall to the right across the walls, as do the balconies' and the cornices' and the yellow house's edge
on the mint one set behind it. The street is grey asphalt in the sun, our own sidewalk in the long shadow of the buildings behind us, and three palmettos behind us laying straight trunk shadows across it, each ending in a ragged crown shadow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A cyclist in plain clothes on an ordinary bicycle rides across from left to right, out of the shadow into the
sun, wheels turning and pedals going round, the rider's long shadow sliding over the asphalt beside the bicycle; then the street is quiet until the cyclist comes in again. Frame 0: the
cyclist in the sun, a little left of the middle.

The face. The sky holds the clock; the rooftops stay below row 27 under it, and the two tallest palmettos rise only in the side columns. Everything that moves is below row 40.

Scale (a person 1.7 m; the bicycle 1.75 m long on 0.7 m wheels). One pinhole camera per version, the eye 1.7 m up and level. Art: f = 36 px a metre at 1 m, horizon on row 40; the house fronts
18 m away (2.0 px a metre: eaves 11-12 m on rows 19-21, parapets to 13.5 m on row 16, fronts 6.5-10 m wide = 13-20 px); the palmettos 15.5-16 m away (2.2-2.3 px a metre: 10-12.5 m tall,
crowns 4.5 m = 10-11 px across; their trunks are 2 px, wider than the true 0.35 m, so that no 1 px pole makes a cross); the cyclist 5 m away (7.2 px a metre: 12 rows to the helmet's top,
13 px long on 5 px wheels). Face: f = 30, horizon on row 46; the fronts 18 m away (1.7 px a metre), the palmettos 14-16 m, the cyclist 4.5 m (6.7 px a metre: the same sprite).

The sun. 12 degrees up, its light crossing the fronts 50 degrees from square (from the left), so that it rakes along the row: a shadow on a wall lies d tan 50 = 1.19 d to the right of what
casts it and d tan 12 / cos 50 = 0.33 d lower, d its distance in front of the wall; on the ground a thing h high casts a shadow 4.7 h long, away from us and to the right.

Ramps (sc_*) set here for the series; see "Set by the opener of South Carolina" in the brief. Helpers in the picture: `Tones`, `sky`, `Camera` (`row`, `col`, `per`, `screen`, `world`),
`front` (a row-house front from its measures in pixels: parapet or hipped roof, cornice, `window` with a lintel, full-height louvred shutters and one sash bar, `balcony`, `window_box`, a door with its transom and step),
`wall_shadow` (what stands d metres in front of a wall darkens it at the sun's offset, its mask cleaned by `tidy`), `cast`, `ground_shadow` (a figure's pixels laid along the ground away from the sun), `street`, `palmetto`
(a trunk with boots and a starburst crown of hand-placed fronds, `frond_path` and `frond_pixels`), `rider_rows` and `CYCLIST_INK` (the cyclist in 4 crank poses with turning spokes). Helpers tested in still scenes only: `ridge`, `water`, `marsh`, `crown`, `glow`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rainbow-row-morning'
FRAMES, SPEED = 48, 200
META = {"title": "Rainbow Row", "category": "creative",
        "description": "Rainbow Row in Charleston at sunrise: old pink, yellow, mint and blue houses in the low sun, palmettos casting long shadows across the walls and a cyclist riding by. "
                       "#southcarolina #charleston #pixelart"}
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


# the sun: 12 degrees up, behind us and to the left, its light raking across the fronts 50 degrees from square
SUN_UP, SUN_ACROSS = np.radians(12.0), np.radians(50.0)


def wall_offset(d, per):
    """Where the shadow of a thing d m in front of a wall falls on it, in px (right, down) at `per` px a metre."""
    return d * np.tan(SUN_ACROSS) * per, d * np.tan(SUN_UP) / np.cos(SUN_ACROSS) * per


def ground_shadow(cam, mask, z, sub=3):
    """The shadow on the ground of what the mask shows standing at depth z: each pixel, in sub x sub points, laid along the ground away from the sun (4.7 times its height, away from us and
    to the right) and seen again by the camera. A mask of the pixels it darkens."""
    out = np.zeros((N, N), bool)
    ys, xs = np.nonzero(mask)
    reach = 1.0 / np.tan(SUN_UP)
    for y, x in zip(ys, xs):
        for a in range(sub):
            for b in range(sub):
                X, Y, Z = cam.world(x + (a + 0.5) / sub - 0.5, y + (b + 0.5) / sub - 0.5, z)
                L = max(0.0, Y) * reach
                gx, gz = X + L * np.sin(SUN_ACROSS), Z + L * np.cos(SUN_ACROSS)
                c, r = cam.col(gx, gz), cam.row(0.0, gz)
                c, r = int(round(c)), int(round(r))
                if 0 <= c < N and 0 <= r < N:
                    out[r, c] = True
    return out


def cast(cam, pts, wall_z):
    """Shadows of world points (X, Y, Z) cast away from the sun onto the ground (Y = 0) or onto the fronts' plane (Z = wall_z), whichever each ray meets first. Returns two masks: the
    ground's, the wall's."""
    ground, wall = np.zeros((N, N), bool), np.zeros((N, N), bool)
    reach = 1.0 / np.tan(SUN_UP)
    for X, Y, Z in pts:
        L = max(0.0, Y) * reach                                    # how far along the ground it would fall
        to_wall = (wall_z - Z) / np.cos(SUN_ACROSS)
        if L <= to_wall:
            gx, gy, gz, m = X + L * np.sin(SUN_ACROSS), 0.0, Z + L * np.cos(SUN_ACROSS), ground
        else:
            gx, gy, gz, m = X + to_wall * np.sin(SUN_ACROSS), Y - to_wall * np.tan(SUN_UP), wall_z, wall
        if gz < 0.5:                                               # still behind the camera
            continue
        c, r = int(round(cam.col(gx, gz))), int(round(cam.row(gy, gz)))
        if 0 <= c < N and 0 <= r < N:
            m[r, c] = True
    return ground, wall


def palm_points(X, Z, height, crown=2.3, seed=1):
    """Points of a palmetto standing at (X, Z) behind or beside the camera, for its shadow: a trunk 0.35 m thick and a ragged fan crown, flattened toward the sun's plane."""
    pts = []
    for y in np.arange(0.0, height, 0.05):
        for dx in (-0.12, 0.0, 0.12):
            pts.append((X + dx, y, Z))
    rng = np.random.default_rng(seed)
    for _ in range(2600):
        a, r = rng.uniform(0, 2 * np.pi), crown * np.sqrt(rng.uniform(0, 1))
        spike = 0.6 + 0.4 * np.cos(9 * a + seed)
        if r > crown * spike:
            continue
        pts.append((X + r * np.cos(a), height + 0.16 * r * np.sin(a) - 0.12 * (r / crown) ** 2, Z + 0.5 * r * np.sin(a + 0.6)))
    return pts


# ---- sky

def sky(T, stops, ramp='sc_dawn_west', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), a brighter patch low on one side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the house fronts

def window(T, x, y, w, h, shutters='sc_iron', sash=True, closed=False):
    """A window w by h px from (x, y): a plain stone lintel across its head, dark old glass a little darker in its lower sash, one sash bar across its meeting rail (never an upright:
    no + anywhere), a pale sill under it, and an open shutter as a full-height side panel in Charleston green on each side, its louvres in 1 px darker rows. Nothing pale stands above the
    glass. Closed, the shutters cover the glass in level louvres. Returns (the glass, the shutters, the sill and lintel)."""
    glass = box(x, y, x + w - 1, y + h - 1)
    T.put(glass, 'sc_slate', whole(3.0 - 0.4 * (YY >= y + h // 2), 2))
    if sash and h >= 4:
        T.put(glass & (YY == y + h // 2), 'sc_tabby', 6.0)
    sh = box(x - 1, y, x - 1, y + h - 1) | box(x + w, y, x + w, y + h - 1)
    if shutters:
        T.put(sh, shutters, whole(6.0 - 1.0 * ((YY - y) % 2 == 1), 2))
    if closed:                                      # the shutters closed over the glass: louvres in level slats
        T.put(glass | sh, shutters, whole(6.0 - 1.0 * ((YY - y) % 2 == 1), 2))
        T.put(glass & (XX == x - 1 + (w + 2) // 2), shutters, 4.6)
    lintel = box(x - 1, y - 1, x + w, y - 1)
    T.put(lintel, 'sc_tabby', 7.0)
    sill = box(x - 1, y + h, x + w, y + h)
    T.put(sill, 'sc_tabby', 7.6)
    return glass, sh if shutters else np.zeros((N, N), bool), sill | lintel


def balcony(T, x0, x1, rail, floor):
    """An iron balcony from column x0 to x1: a level top rail on row `rail`, balusters on every second column hanging from it to the floor slab on row `floor` (T junctions only), the end
    posts on its two ends; brackets under the slab in the wall's shade (never black: black brackets read as eyes)."""
    on = box(x0, rail, x1, rail)
    for x in range(x0, x1 + 1):
        if (x - x0) % 2 == 0 or x == x1:
            on |= box(x, rail + 1, x, floor - 1)
    T.put(on, 'sc_iron', 2.6)
    T.put(box(x0, rail, x1, rail), 'sc_iron', 6.4)
    slab = box(x0, floor, x1, floor)
    T.put(slab, 'sc_tabby', 5.0)
    return on | slab


def window_box(T, x, y, w, flowers, seed=7):
    """A window box under a sill on row y: the box one row deep, a row of leaves over it with a few blooms; flowers: (ramp, step)."""
    T.put(box(x, y + 1, x + w - 1, y + 1), 'sc_wood', 2.4)
    leaves = box(x, y, x + w - 1, y)
    T.put(leaves, 'sc_live_oak', whole(4.6 + 1.2 * (vn(XX, YY, 1.0, seed) > 0.5), 2))
    for i in range(w):
        if (i * 5 + seed) % 3 == 0:
            T.dot(x + i, y, *flowers)
    return box(x, y, x + w - 1, y + 1)


def front(T, x0, x1, foot, top, wall, kind='parapet', eave=None, step=6.2, windows=(), door=None, shop=None, balconies=(), boxes=(), seed=1):
    """A row-house front from column x0 to x1, its sill on row `foot`. kind 'parapet': the wall rises to row `top`, a coping row and a cornice band two rows lower with its shade under it;
    kind 'hip': the wall stops at row `eave` under a cornice, and a shallow hipped roof of slate rises from it to a level ridge on row `top`, set in from both ends.
    wall: the plaster ramp, lit at `step` with an old chalky mottle. windows: (x, y, w, h) or (x, y, w, h, 'closed'); door: (x, w, h) with a dark transom over it and a stone step; shop: (x, w, h) the ground floor's one
    window; balconies: (x0, x1, rail, floor); boxes: (x, y, w, (ramp, step)). Returns {'wall', 'relief'}: the plaster, and what stands proud of it (sills, shutters, iron, cornice) with how far
    in metres."""
    tex = 0.45 * (vn(XX / 2.2, YY / 1.6, 1.0, seed) - 0.5) + 0.25 * (vn(XX, YY, 1.0, seed + 9) - 0.5)
    up = 0.3 * np.clip((foot - YY) / max(1.0, foot - top), 0, 1)              # a little paler toward the top, where the sky lights it
    if kind == 'parapet':
        body = box(x0, top, x1, foot)
    else:
        body = box(x0, eave, x1, foot)
    T.put(body, wall, whole(step + tex + up, 2))
    relief = []
    if kind == 'parapet':
        T.put(box(x0, top, x1, top), wall, step + 1.6)
        corn = box(x0, top + 2, x1, top + 2)
        T.put(corn, wall, step + 1.0)
        relief.append((corn, 0.3))
        relief.append((box(x0, top, x1, top), 0.2))
    else:
        roof = poly([(x0 - 0.5, eave), (x0 + 3.5, top - 0.01), (x1 - 2.5, top - 0.01), (x1 + 1.5, eave)]) & (YY < eave)
        T.put(roof, 'sc_slate', whole(3.6 + 0.8 * (vn(XX / 2, YY, 1.0, seed + 3) - 0.5) + 0.8 * (YY - top) / max(1, eave - top), 2))
        T.put(roof & (YY == top), 'sc_slate', 5.4)
        T.put(roof & poly([(x0 - 0.5, eave), (x0 + 3.5, top - 0.01), (x0 + 4.5, top - 0.01), (x0 + 1.0, eave)]), 'sc_slate', 5.0)      # the hip toward the sun
        corn = box(x0, eave, x1, eave)
        T.put(corn, wall, step + 1.4)
        relief.append((corn, 0.4))
    for wx, wy, ww, wh, *closed in windows:
        g, sh, sill = window(T, wx, wy, ww, wh, closed=bool(closed))
        relief += [(sh, 0.08), (sill, 0.12)]
    if door:
        dx, dw, dh = door
        d = box(dx, foot - dh + 1, dx + dw - 1, foot)
        T.put(d, 'sc_iron', whole(2.6 + 0.6 * (XX == dx), 2))
        T.put(box(dx, foot - dh, dx + dw - 1, foot - dh), 'sc_slate', 2.2)
        T.put(box(dx - 1, foot - dh - 1, dx + dw, foot - dh - 1), wall, step + 1.2)       # the door's head
        relief.append((box(dx - 1, foot - dh - 1, dx + dw, foot - dh - 1), 0.12))
        T.put(box(dx, foot - dh + 1, dx, foot), 'sc_iron', 1.6)                        # its reveal in shade on the left
    if shop:                                        # the ground floor's one window, set high over a plain plastered dado
        sx, sw, sh_ = shop
        g = box(sx, foot - sh_ - 3, sx + sw - 1, foot - 4)
        T.put(g, 'sc_slate', whole(3.4 + 0.6 * (XX == sx) - 0.4 * (YY > foot - 4 - sh_ / 2), 2))
        T.put(g & (YY == foot - sh_ - 3) & (XX == sx + sw - 1), 'sc_dawn_west', 4.4)
        T.put(box(sx - 1, foot - 3, sx + sw, foot - 3), 'sc_tabby', 7.6)               # its sill
        T.put(box(sx - 1, foot - sh_ - 4, sx + sw, foot - sh_ - 4), 'sc_tabby', 7.0)      # its lintel
        relief.append((box(sx - 1, foot - sh_ - 4, sx + sw, foot - sh_ - 4) | box(sx - 1, foot - 3, sx + sw, foot - 3), 0.1))
    for bx0, bx1, rail, floor in balconies:
        relief.append((balcony(T, bx0, bx1, rail, floor), 0.9))
    for bx, by, bw, fl in boxes:
        relief.append((window_box(T, bx, by, bw, fl, seed + bx), 0.3))
    return {'wall': body, 'relief': relief, 'x0': x0, 'x1': x1}


def wall_shadow(T, casters, per, only, strength=3.2, keep=None):
    """Darken what lies on the fronts under each caster's shadow: casters are (mask, d metres in front of the wall); each one's shadow sits at the sun's offset and falls on everything
    on the wall in `only` but itself (a palmetto's shadow crosses shutters and sills too). keep: pixels never darkened (what stands in front, drawn later)."""
    shade = np.zeros((N, N), bool)
    for mask, d in casters:
        dx, dy = wall_offset(d, per)
        shade |= shifted(mask, int(round(dx)), int(round(dy))) & ~mask
    on = tidy(shade) & only
    if keep is not None:
        on &= ~keep
    T.lift(on, -strength)
    return on


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the street

def street(T, cam, far_kerb, near_kerb, seed=11):
    """The ground from the fronts' sills down: the far brick sidewalk, a tabby kerb, the asphalt street in perspective in the sun (a little paler far off, where it catches the sky),
    our own kerb and brick sidewalk. Returns the masks {'walk', 'street', 'near'}."""
    walk = (YY > far_kerb - 1.5) & (YY < far_kerb)
    T.put(walk, 'sc_brick', whole(5.6 + 0.5 * (vn(XX / 2, YY, 1.0, seed) - 0.5), 2))
    kerb = YY == far_kerb
    T.put(kerb, 'sc_tabby', 7.4)
    st = (YY > far_kerb) & (YY < near_kerb)
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - cam.h, 0.3)
    tone = 5.8 + 0.6 * np.clip((14 - z) / 10.0, -1, 0) + 0.3 * (vn(XX / (1.0 + 8.0 / z), YY, 1.0, seed + 1) - 0.5)
    T.put(st, 'sc_asphalt', whole(tone + 0.4 * (vn(XX / 6, YY / 2, 1.0, seed + 2) > 0.72), 2))
    T.put(YY == near_kerb, 'sc_tabby', 6.8)
    near = YY > near_kerb
    T.put(near, 'sc_brick', whole(5.0 + 0.5 * (vn(XX / 3, YY / 2, 1.0, seed + 3) - 0.5) - 0.6 * ((YY + (XX // 4) % 2) % 2 == 0) * (vn(XX / 3, YY, 1.0, seed + 4) > 0.4), 2))
    return {'walk': walk | kerb, 'street': st, 'near': (YY >= near_kerb)}


# ---- palmettos

def frond_path(ox, oy, a, ln, droop, step=0.25):
    """The centre line of one frond from the crown's heart at (ox, oy): angle a (degrees, 0 = right, 90 = up), ln px long, its outer part bent down by `droop` px at the tip
    (sideways fronds hang, upright ones stand). A list of (x, y, r) points, r the distance along it."""
    t = np.radians(a)
    out = []
    for r in np.arange(0.0, ln + 1e-6, step):
        out.append((ox + r * np.cos(t), oy - r * np.sin(t) + droop * (r / ln) ** 2, r))
    return out


def frond_pixels(ox, oy, a, ln, droop, fingers=3, splay=13.0, seed=0):
    """One palmetto frond as pixels: a 1 px stalk over its inner half, then a fan of `fingers` stiff 1 px leaflets splaying `splay` degrees apart, of unlike lengths so the tip is
    ragged. Returns (stalk pixels, fan pixels) as sets of (x, y), kept in drawing order as sorted lists."""
    stalk, fan = {}, {}
    path = frond_path(ox, oy, a, ln * 0.6, droop * 0.3)
    for x, y, r in path:
        stalk[(int(np.floor(x)), int(np.floor(y)))] = True
    bx, by, _ = path[-1]
    for k in range(fingers):
        off = (k - (fingers - 1) / 2) * splay
        cut = 0.4 * ln * (0.8 + 0.4 * ((k * 7 + seed) % 3) / 2)
        for x, y, r in frond_path(bx, by, a + off, cut, droop * (0.75 + 0.1 * k)):
            fan[(int(np.floor(x)), int(np.floor(y)))] = True
    return sorted(stalk), sorted(fan)


def palmetto(T, x, foot, height, fronds, lean=0.0, boots=4, skirt_rows=3, seed=3):
    """A cabbage palmetto: a 2 px trunk from row `foot` up `height` rows, leaning `lean` px over its height, lit on its left (the sun's side), with faint rings; old leaf boots in its top
    `boots` rows, a pixel wider in a criss-cross; then a crown of hand-placed fronds round its top, drawn in their order (the back ones first) as (angle, length px, droop px, leaflets). Each is a 1 px stalk and a fan of stiff 1 px leaflets of unlike lengths, lit when it faces up or toward the sun, with sky between
    fronds; a negative length is a dead frond hanging brown. Returns the mask of the whole tree."""
    on = np.zeros((N, N), bool)
    top = foot - height
    cx_top = int(round(x + lean))
    for r in range(int(top), int(foot) + 1):
        t = (foot - r) / max(1, height)
        cx = int(round(x + lean * t * t))
        boot = r < top + boots
        if boot:
            for i, xx in enumerate((cx - 1, cx, cx + 1, cx + 2)):
                if i in (0, 3) and (r + i + seed) % 2:
                    continue
                st = 3.6 if (xx + r) % 2 == 0 else 2.2
                T.dot(xx, r, 'sc_bark', st - 0.8 * (i >= 2))
                if 0 <= xx < N and 0 <= r < N:
                    on[r, xx] = True
        else:
            ring = (r - int(seed)) % 3 == 0
            T.dot(cx, r, 'sc_bark', 5.4 - 0.8 * ring)
            T.dot(cx + 1, r, 'sc_bark', 3.6 - 0.4 * ring)
            for xx in (cx, cx + 1):
                if 0 <= xx < N and 0 <= r < N:
                    on[r, xx] = True
    ox, oy = cx_top + 1.0, top + 0.5
    crown = np.zeros((N, N), bool)
    # the skirt of old dead frond bases just under the crown, dark boots in a criss-cross, then a small dark heart
    skirt = (np.abs(XX + 0.5 - ox) < 1.2 + 0.3 * (YY - oy)) & (YY >= oy) & (YY < oy + skirt_rows + (XX.astype(int) + seed) % 2)
    T.put(skirt, 'sc_bark', whole(2.4 + 1.0 * ((XX + YY + seed) % 3 == 0), 2))
    heart = (np.abs(XX + 0.5 - ox) < 1.1) & (np.abs(YY + 0.5 - oy + 0.4) < 0.9)
    T.put(heart, 'sc_palmetto', 2.4)
    on |= skirt | heart
    for i, (a, ln, droop, fingers) in enumerate(fronds):
        stalk, fan = frond_pixels(ox, oy, a, abs(ln), droop, fingers=fingers, seed=seed + i)
        facing = np.cos(np.radians(a - 120))
        for j, (xx, yy) in enumerate(stalk + fan):
            if not (0 <= xx < N and 0 <= yy < N):
                continue
            if ln < 0:                                   # a dead frond hanging brown
                T.dot(xx, yy, 'sc_bark', 3.0 + 0.6 * (j % 2))
            else:
                outer = j >= len(stalk)
                st = 4.4 + 1.6 * facing + 1.0 * outer + 0.6 * (vn(xx * 2.0, yy * 2.0, 1.0, seed + i) - 0.5)
                T.dot(xx, yy, 'sc_palmetto', whole(float(np.clip(st, 2.0, 8.6)), 2))
            crown[yy, xx] = True
    return on | crown


# ---- the cyclist, in side profile riding to the right: a plain jacket, jeans, a helmet, an ordinary steel bicycle with no marks
# h helmet, H its lit edge, a hair (a block under the helmet's back, behind the ear), s skin (the ear), n skin lit (brow, cheek, chin), N the nose, e the eye, j jacket, J its lit edge, d the sleeve, f hand, p near leg, q far leg, k shoe, K far shoe,
# t saddle, m bars and stem, b frame, w tyre, W tyre's lit top, u the wheel's inside seen through turning spokes, x a spoke, o hub, g chainring
_BASE = ['......hhhhH..',
         '......hnneN..',
         '.....jaasnn..',
         '....jjJJd....',
         '....jJJ..d...',
         '...tt....df..',
         '.....bbbbm...',
         '.WWWb...bWWW.',
         'w...w..bw...w',
         'w...w.b.w...w',
         'w...w...w...w',
         '.www.....www.']
# wheel centres (col, row) and the bottom bracket
_HUBS, _BB = ((2, 9), (10, 9)), (6, 10)
# the ring of a 5 x 5 wheel's inside, in turning order
_INSIDE = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
# one leg at each quarter turn of the crank, 0 the pedal forward: (thigh and shin pixels, foot pixels)
_LEG = {0: ([(4, 4), (5, 4), (6, 5), (7, 6), (7, 7), (7, 8), (7, 9)], [(7, 10), (8, 10)]),
        1: ([(4, 4), (5, 4), (6, 5), (7, 6), (7, 7), (6, 8), (6, 9), (6, 10)], [(6, 11), (7, 11)]),
        2: ([(4, 4), (5, 4), (5, 5), (6, 6), (6, 7), (5, 8), (5, 9)], [(4, 10), (5, 10)]),
        3: ([(4, 4), (5, 4), (6, 4), (7, 5), (8, 5), (7, 6), (7, 7), (6, 8)], [(6, 9), (7, 9)])}


def rider_rows(p):
    """The cyclist's rows at pose p: the crank turns a quarter every second pose (the far leg half a turn behind the near one), the wheels a quarter every pose."""
    g = [list(r) for r in _BASE]
    crank = (p // 2) % 4
    def put(x, y, ch, under=False):
        if 0 <= y < len(g) and 0 <= x < len(g[0]) and (not under or g[y][x] == '.'):
            g[y][x] = ch
    for (cx, cy) in _HUBS:
        turn = (2 * p) % 8
        for i, (dx, dy) in enumerate(_INSIDE):
            put(cx + dx, cy + dy, 'x' if (i - turn) % 8 in (0, 3, 5) else 'u')
        put(cx, cy, 'o')
    far, ffoot = _LEG[(crank + 2) % 4]
    for x, y in far:
        put(x, y, 'q')
    for x, y in ffoot:
        put(x, y, 'K')
    put(*_BB, 'g')
    near, nfoot = _LEG[crank]
    for x, y in near:
        put(x, y, 'p')
    for x, y in nfoot:
        put(x, y, 'k')
    return [''.join(r) for r in g]


CYCLIST_INK = dict(h=('sc_cloth_red', 3.6), H=('sc_cloth_red', 5.2), a=('sc_hair', 1.6), s=('sc_skin', 2.4), n=('sc_skin', 3.6), N=('sc_skin', 4.4), e=('sc_hair', 0.0),
                   j=('sc_cloth_green', 2.4), J=('sc_cloth_green', 3.8), d=('sc_cloth_green', 1.6), f=('sc_skin', 3.4),
                   p=('sc_denim', 2.4), q=('sc_denim', 1.0), k=('sc_steel', 0.8), K=('sc_steel', 0.4),
                   t=('sc_steel', 1.0), m=('sc_steel', 2.6), b=('sc_cloth_red', 2.8), g=('sc_steel', 4.0),
                   w=('sc_steel', 1.0), W=('sc_steel', 2.6), u=('sc_asphalt', 4.0), x=('sc_steel', 5.0), o=('sc_steel', 6.0))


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


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(36.0, 40),
        sky=[(0, 3.2), (8, 4.4), (17, 6.0)],
        glow=(8, 16, 18, 0.4),
        # fronts 18 m away (2.0 px a metre); sills on row 43
        fronts=[
            dict(x0=0, x1=13, foot=43, top=18, wall='sc_plaster_pink', kind='parapet', step=6.2,
                 windows=[(2, 22, 2, 4, 'closed'), (7, 22, 2, 4), (2, 29, 2, 5), (7, 29, 2, 5)], door=(8, 2, 5), shop=(1, 4, 4),
                 balconies=[(0, 10, 32, 34)], boxes=[], seed=1),
            dict(x0=14, x1=29, foot=43, top=16, wall='sc_plaster_yellow', kind='parapet', step=6.0,
                 windows=[(16, 21, 2, 4), (21, 21, 2, 4, 'closed'), (26, 21, 2, 4), (16, 28, 2, 5), (21, 28, 2, 5), (26, 28, 2, 5, 'closed')], door=(16, 2, 5), shop=(21, 7, 4),
                 balconies=[], boxes=[(20, 33, 4, ('sc_cloth_red', 5.4))], seed=2),
            dict(x0=30, x1=42, foot=43, top=17, eave=21, wall='sc_plaster_mint', kind='hip', step=6.2,
                 windows=[(33, 23, 2, 4), (38, 23, 2, 4), (33, 30, 2, 4, 'closed'), (38, 30, 2, 4)], door=(38, 2, 5), shop=(32, 3, 4),
                 balconies=[], boxes=[(32, 27, 4, ('sc_cloth_plum', 5.6))], seed=3),
            dict(x0=43, x1=63, foot=43, top=19, wall='sc_plaster_blue', kind='parapet', step=6.2,
                 windows=[(48, 23, 2, 4), (53, 23, 2, 4), (58, 23, 2, 4, 'closed'), (48, 30, 2, 4), (53, 30, 2, 5), (58, 30, 2, 4)], door=(61, 2, 5), shop=(49, 7, 4),
                 balconies=[(51, 56, 33, 35)], boxes=[], seed=4),
        ],
        setback=(30, 42),            # the mint front stands 0.6 m back: the yellow one's edge shadows it
        street=dict(far_kerb=44, near_kerb=60),
        # the long shadow of the buildings behind us over our corner of the street, its edge stepped by their parapets
        behind=[(0, 53), (5, 54), (5, 56), (14, 59), (14, 60), (64, 60), (64, 64), (0, 64)],
        # palmettos on the far sidewalk: (x, foot, height rows, fronds, lean, depth m)
        palms=[(11, 44, 25, 'tall', 1.6, 14.5), (41, 44, 21, 'mid', -1.4, 14.7), (45, 44, 28, 'tall_b', 1.8, 14.9)],
        ride=dict(z=5.0, foot=52, x0=16, speed=4),
        near_palms=[(-22.2, -5.5, 4.8, 1.4, 5), (-18.6, -4.7, 5.2, 1.3, 6), (-11.3, -5.3, 4.4, 1.4, 7)],
    ),
    False: dict(
        cam=(30.0, 46),
        sky=[(0, 3.2), (14, 4.4), (28, 6.0)],
        glow=(8, 26, 16, 0.3),
        fronts=[
            dict(x0=0, x1=9, foot=48, top=29, wall='sc_plaster_blue', kind='parapet', step=6.2,
                 windows=[(6, 32, 2, 3), (6, 38, 2, 3)], door=(5, 2, 4), shop=None, balconies=[], boxes=[], seed=4),
            dict(x0=10, x1=23, foot=48, top=28, wall='sc_plaster_pink', kind='parapet', step=6.2,
                 windows=[(13, 32, 2, 3), (19, 32, 2, 3, 'closed'), (13, 38, 2, 4), (19, 38, 2, 4)], door=(18, 2, 4), shop=(11, 4, 3),
                 balconies=[(12, 20, 39, 41)], boxes=[], seed=1),
            dict(x0=24, x1=37, foot=48, top=27, wall='sc_plaster_yellow', kind='parapet', step=6.0,
                 windows=[(26, 31, 2, 3, 'closed'), (30, 31, 2, 3), (34, 31, 2, 3), (26, 37, 2, 3), (30, 37, 2, 3), (34, 37, 2, 3, 'closed')], door=(26, 2, 4), shop=(30, 5, 3),
                 balconies=[], boxes=[(29, 40, 4, ('sc_cloth_red', 5.4))], seed=2),
            dict(x0=38, x1=50, foot=48, top=28, eave=31, wall='sc_plaster_mint', kind='hip', step=6.2,
                 windows=[(41, 33, 2, 3), (46, 33, 2, 3), (41, 38, 2, 3), (46, 38, 2, 3)], door=(46, 2, 4), shop=(41, 3, 3),
                 balconies=[], boxes=[(40, 36, 4, ('sc_cloth_plum', 5.6))], seed=3),
            dict(x0=51, x1=63, foot=48, top=28, wall='sc_plaster_blue', kind='parapet', step=6.2,
                 windows=[(53, 32, 2, 3), (57, 32, 2, 3), (53, 38, 2, 3, 'closed'), (57, 38, 2, 4)], door=(53, 2, 4), shop=(57, 3, 3),
                 balconies=[], boxes=[(56, 41, 4, ('sc_cloth_red', 5.0))], seed=5),
        ],
        setback=(38, 50),
        street=dict(far_kerb=49, near_kerb=62),
        behind=[(0, 57), (4, 58), (4, 59), (12, 61), (12, 62), (64, 62), (64, 64), (0, 64)],
        palms=[(2, 49, 27, 'tall', 1.6, 14.0), (22, 49, 15, 'small', 1.2, 14.6), (61, 49, 29, 'tall_b', -1.6, 14.3)],
        ride=dict(z=4.5, foot=57, x0=16, speed=4),
        near_palms=[(-23.2, -5.5, 4.8, 1.4, 5), (-18.5, -4.7, 5.2, 1.3, 6), (-10.3, -5.3, 4.4, 1.4, 7)],
    ),
}

# fronds by tree: (angle, length, spread); negative length: a dead frond hanging
FRONDS = {
    # (angle, length px, droop px, leaflets): the dead and hanging lower fronds first, then the sides, then the rising upper ones in front; about 40 degrees apart, so sky shows
    # between them past the heart
    'tall': [(-70, -4.0, 0.8, 1), (-30, 6.4, 3.2, 2), (212, 6.2, 3.4, 2), (8, 7.0, 2.6, 3), (172, 7.0, 2.4, 3),
             (46, 6.8, 1.2, 2), (134, 6.6, 1.2, 2), (90, 6.0, 0.0, 2)],
    'tall_b': [(250, -4.0, 0.8, 1), (-26, 6.4, 3.4, 2), (206, 6.2, 3.0, 2), (12, 7.2, 2.8, 3), (166, 7.0, 2.6, 3),
               (52, 6.8, 1.2, 2), (128, 6.8, 1.2, 2), (86, 5.8, 0.0, 2)],
    'mid': [(-30, 5.6, 2.8, 2), (210, 5.4, 2.8, 2), (8, 6.2, 2.2, 3), (172, 6.0, 2.0, 3), (48, 6.0, 1.0, 2), (132, 6.0, 1.0, 2), (90, 5.2, 0.0, 2)],
    'small': [(-30, 4.4, 2.2, 2), (210, 4.4, 2.0, 2), (10, 5.0, 1.8, 2), (170, 5.0, 1.6, 2), (50, 4.8, 0.8, 2), (130, 4.8, 0.8, 2), (90, 4.2, 0.0, 2)],
}


def ride_x(p, P):
    """The cyclist's column at pose p: 4 px a pose to the right, a 128-column lap a loop (64 on the panel, 64 off it), at x0 in frame 0."""
    r = P['ride']
    return (r['x0'] + r['speed'] * p + 32) % (r['speed'] * BEATS) - 32


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    walls = np.zeros((N, N), bool)
    relief = []
    for fr in P['fronts']:
        out = front(T, **fr)
        walls |= out['wall']
        relief += out['relief']
    per = cam.per(18.0)
    # the yellow front's edge, 0.6 m proud of the mint one, and every sill, shutter, cornice and balcony
    sx0, sx1 = P['setback']
    edge = box(sx0 - 6, 0, sx0 - 1, 48) & walls
    relief.append((edge, 0.6))
    ground = street(T, cam, **P['street'])
    # palmettos: drawn into their own layer first, to find their shadows
    palm_t, palm_masks = Tones(), []
    for x, foot, h, kind, lean, z in P['palms']:
        palm_masks.append((palmetto(palm_t, x, foot, h, FRONDS[kind], lean=lean, seed=x), z))
    shade = np.zeros((N, N), bool)
    for m, z in palm_masks:
        d = 18.0 - z
        relief.append((m & (YY < P['street']['far_kerb']), d))
    wall_shadow(T, relief, per, walls)
    for m, z in palm_masks:
        shade |= ground_shadow(cam, m, z) & ground['walk']
    shade |= poly(P['behind']) & ground['near']
    # palmettos behind us, out of the picture: each lays a straight thin trunk shadow across the street, all parallel at the sun's angle, ending in its own ragged crown shadow on the
    # street
    for spec in P.get('near_palms', ()):
        pts = palm_points(*spec)
        g_t, w_t = cast(cam, [q for q in pts if q[1] < spec[2] - 0.3], 18.0)      # the trunk: a thin line, kept as cast
        g_s, w_s = cast(cam, [q for q in pts if q[1] >= spec[2] - 0.3], 18.0)     # the crown: cleaned of lone pixels and pinholes
        g_s, w_s = g_t | tidy(g_s), w_t | w_s
        shade |= g_s & (ground['street'] | ground['near'] | ground['walk'])
        T.lift(w_s & walls, -3.2)
    # the cyclist and its shadow
    r = P['ride']
    x = ride_x(p, P)
    bike = Tones()
    bmask = bike.sprite(rider_rows(p), x, r['foot'], CYCLIST_INK)
    shade |= ground_shadow(cam, bmask, r['z']) & ground['street']
    T.lift(shade & ~bmask, -2.6)
    # palms over everything but the rider
    on = palm_t.step >= 0
    for i, name in enumerate(palm_t.names):
        m = on & (palm_t.name == i)
        T.put(m, name, palm_t.step)
    sunlit = ~(poly(P['behind']) & ground['near'])
    bike.lift(~sunlit, -2.0)
    on = bike.step >= 0
    for i, name in enumerate(bike.names):
        m = on & (bike.name == i)
        T.put(m, name, bike.step)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'street')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dawn_west', i / 10))) for t in TEXT for i in range(24, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    skies = {'rainbow row sunrise': [(y, pk.shade('sc_dawn_west', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
