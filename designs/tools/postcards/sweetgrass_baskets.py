"""sweetgrass-baskets: a Gullah basket maker coils sweetgrass at a roadside stand under a shady oak, finished baskets on the rails, a small child learning; South Carolina, on a 64x64 LED panel.

The picture. A Gullah sweetgrass basket stand on the roadside verge in the Lowcountry on a November afternoon, under the shade of a live oak. The oak's trunk rises at the right and its crown
spreads over the top, Spanish moss hanging from it in ragged beards; flecks of sun fall through it onto the ground and the stand's shelf. The stand is a light open frame of weathered boards with a
lean-to roof, a rail and a shelf, every board meeting a post in a T; finished baskets in honey and straw with darker bulrush bands sit on both, in unlike shapes and sizes (low round baskets, bread
baskets, lidded sewing baskets, a fanner tray), and two more stand on the ground before it. Behind the stand a low thicket of wax myrtle and yaupon lies in the shade, so the baskets show against
dark leaves. Beyond the oak's shade the roadside grass lies in honey sun, the road crosses it, and far woods stand in the haze under a honey sky. The basket maker, an adult in plain everyday
clothes (a teal shirt and jeans), sits on a wooden chair at the left in profile, a new basket on the lap: a wide coil with its open mouth, a bundle of fresh green sweetgrass feeding into it,
one hand at the rim with a tool, the other drawing a pale palmetto binding strand up through the coil. A child of about 1.0 m stands beside the maker's knee, facing the maker's hands, holding
a small started coil of their own. Both are drawn in profile with one eye pixel set in lit skin, the brow, nose and chin lit by the afternoon light, the hair one shape.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet first, the strand held high; the maker's hand goes down to the coil and draws the strand up through it, twice;
the child copies, drawing a strand from the small coil, once after each of the maker's stitches; then quiet again. The flecks of sun drift a little round a small circle and come back. Frame 0:
the strand held high, the child watching.

The face. The clock sits on the honey sky seen under the oak's crown, which reaches in only at the corners and along the top; the trunk stands in the right-hand column. The stand's roof is on
row 28 and everything that moves is below row 29.

Scale (an adult 1.7 m, seated 1.3 m; the child 1.0 m). One pinhole camera per version, the eye 1.7 m up and level. Face: f = 58, horizon on row 35.3; the stand's front 4.2 m away (13.8 px
a metre: the roof at 2.25 m on row 28, the rail at 1.15 m on row 43, the shelf at 0.7 m on row 49, its ground on row 59, 2.1 m = 29 px long), its baskets 0.25-0.5 m (4-7 px); the maker 3.6 m
away (16 px a metre: 22 rows seated), the child 3.7 m (15.7 px a metre: 16 rows). Art: f = 64, horizon on row 25, the camera 0.6 m nearer and 0.35 m to the left; the stand's front 3.6 m
away (17.8 px a metre: the roof on row 15, the rail on row 35, the shelf on row 43), its baskets 0.25-0.55 m (4-10 px); the maker 2.6 m away (24.6 px a metre: 32 rows seated, the feet
below the panel's edge), the child 2.9 m (22 px a metre: 23 rows). The oak 15-20 m tall reaches out of the picture.

Ramps: the series' sc_* (rainbow_row_morning.py on southcarolina-a), and sc_sweetgrass_honey for finished baskets (sc_sweetgrass is the fresh green-straw grass). Helpers copied from the
opener: Tones, poly, box, shifted, curve, vn, ease, whole, colours, beat, Camera, sky, glow, ridge, water, marsh, crown. This design's own: View (a camera standing elsewhere), the stand, the
shrubs, the baskets (`basket` from a profile of half-widths), the dapples, the oak, the moss, and the people's sprites (the face's people are the art's earlier, smaller drawing; `shrink`
leaves out chosen rows and columns)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sweetgrass-baskets'
FRAMES, SPEED = 48, 200
META = {"title": "Sweetgrass", "category": "creative",
        "description": "Gullah sweetgrass basketry at a roadside stand under a live oak in the South Carolina Lowcountry: a basket maker coils a new basket in the afternoon light, "
                       "a child copies with a coil of their own, finished baskets on the rails. #southcarolina #sweetgrass #pixelart"}
# the series' text pairs (rainbow_row_morning.py on southcarolina-a): dark for pale day and sunrise skies, light for dusk, firelight, lamplight and night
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


# ---- this design's own ramps
pk.register_ramps({
    # finished baskets: sweetgrass dried to honey and straw (sc_sweetgrass is the fresh green-straw grass); shade olive-brown (0-3), honey (4-6), straw lit (7-10)
    'sc_sweetgrass_honey': pk.make_ramp(['#2A2012', '#584222', '#8C6C36', '#BE984E', '#E0BE74', '#F6E2AE']),
})


# ---- the cameras: one pinhole per version, the eye 1.7 m up and level

class View(Camera):
    """A Camera standing at (ox, oz) in the world, looking the same way."""

    def __init__(self, f, horizon, ox=0.0, oz=0.0):
        super().__init__(f, horizon)
        self.ox, self.oz = ox, oz

    def row(self, y, z):
        return super().row(y, z - self.oz)

    def col(self, x, z):
        return super().col(x - self.ox, z - self.oz)

    def per(self, z):
        return super().per(z - self.oz)


# the face from the road's edge; the art 0.6 m nearer and a step to the left, so the maker's hands and the baskets are larger
CAM = {True: View(64.0, 25.0, ox=-0.35, oz=0.6), False: View(58.0, 35.3)}

# the stand: a light open frame of weathered boards 2.1 m long and 0.5 m deep, its front 4.2 m away; a shelf at 0.7 m, a rail at 1.15 m, a lean-to roof of boards from 2.25 m at the front to 2.05 m at the back
STAND = dict(x0=-0.9, x1=1.2, z0=4.2, z1=4.7, shelf=0.7, rail=1.15, roof=2.25, roof_back=2.05)
# where the oak's shade ends on the ground beyond the stand (m), the road's near and far edges (m)
SHADE_Z, ROAD = 7.0, (15.0, 21.0)
# wax myrtle and yaupon behind the stand, in the oak's shade: (x, z, height) in m
SHRUBS = [(-0.6, 6.4, 1.5), (-0.1, 6.8, 1.7), (0.4, 6.3, 1.4), (0.9, 6.6, 1.65), (1.4, 6.2, 1.45), (1.9, 6.7, 1.6), (2.4, 6.4, 1.5)]


def sky_and_far(T, art):
    """The honey afternoon sky, the far woods along the road hazed by the low sun, the roadside grass beyond the oak's shade in full sun, and the road."""
    cam = CAM[art]
    h = cam.h
    if art:
        sky(T, [(0, 5.4), (12, 6.4), (24, 7.2), (h, 7.6)], ramp='sc_honey')
    else:
        sky(T, [(0, 4.0), (12, 4.6), (26, 5.6), (h, 7.0)], ramp='sc_honey')
    # far woods: rounded clumps of oak and pine, hazed toward the honey sky; their tops 9-14 m at 90-140 m
    top = h - (cam.f * (np.interp(XX, [0, 9, 17, 26, 34, 43, 52, 63], [9.5, 12.5, 10.5, 13.5, 11.0, 12.0, 14.0, 11.0]) - 1.7) / 110.0)
    top = top - 1.0 * (vn(XX, 0 * XX, 2.2, 5) - 0.5)
    woods = (YY >= np.round(top)) & (YY < h + 1)
    T.put(woods, 'sc_live_oak', whole(4.2 + 1.4 * vn(XX, YY, 2.0, 9) + 0.8 * (YY - top < 1.5), 2))
    T.put(woods & (vn(XX, YY, 3.0, 3) > 0.62), 'sc_pine', whole(3.6 + 0.8 * vn(XX, YY, 1.5, 4), 2))
    # the ground beyond: grass in the low sun, the road across it, the near verge
    beyond = YY >= h + 1
    zg = cam.f * cam.eye / np.maximum(1e-3, YY + 0.5 - h) + cam.oz
    T.put(beyond, 'sc_marsh_gold', whole(5.8 - 0.4 * (zg < 30) + 0.7 * (vn(XX / (1 + 3 * (zg < 30)), YY, 1.0, 21) - 0.5), 4))
    road = beyond & (zg >= ROAD[0]) & (zg <= ROAD[1])
    T.put(road, 'sc_asphalt', 5.0)
    T.put(road & (zg < ROAD[0] + 1.5), 'sc_asphalt', 6.4)
    return zg


def shade_ground(T, art, zg, p):
    """The oak's shade on the near verge: sandy soil and grass in cool shade, its far edge ragged with the crown's own gaps, and flecks of sun drifting slowly over it."""
    cam = CAM[art]
    edge_row = cam.row(0.0, SHADE_Z)
    edge = edge_row + 1.6 * (vn(XX, 0 * XX, 3.0, 31) - 0.5) + 1.2 * np.sin(XX / 5.0)
    near = YY >= edge
    soil = vn(XX / 5.0, YY / 2.0, 1.0, 41)
    T.put(near, 'sc_sand', whole(3.6 + 0.6 * soil + 0.4 * np.clip((YY - edge) / 20.0, 0, 1), 2))
    # a few tufts of grass along the shade's edge, where some light reaches
    tufts = near & (YY - edge < 2.5) & (vn(XX / 1.5, YY / 0.8, 1.0, 43) > 0.7)
    T.put(tufts, 'sc_marsh_gold', whole(2.4 + 0.8 * vn(XX, YY, 1.0, 44), 4))
    return near


def dapples(p, seed=51, share=0.28, scale=5.0, art=True):
    """Where flecks of sun fall through the crown at pose p: a smooth noise field, flattened as light lying on the ground is, drifting round a small circle over the loop, so each fleck slides
    a little and comes back. Returns how strongly each pixel is lit, 0..1."""
    a = 2 * np.pi * p / BEATS
    dx, dy = 1.4 * np.cos(a), 0.7 * np.sin(a)
    f = vn((XX + dx) * 1.0, (YY + dy) * 1.8, scale, seed)
    return np.clip((f - (1.0 - share)) / 0.06, 0, 1)


def shrubs(T, art):
    """Wax myrtle and yaupon in a low thicket behind the stand, in the oak's shade: a dark body of billows, lit a little on the right."""
    cam = CAM[art]
    bill = []
    for x, z, hgt in SHRUBS:
        c, per = cam.col(x, z), cam.per(z)
        top = cam.row(hgt, z)
        r = 0.42 * per
        bill += [(c, top + r, r), (c - 0.5 * r, top + 2.2 * r, 1.1 * r), (c + 0.6 * r, top + 2.0 * r, r)]
    on = crown(T, bill, body=('sc_live_oak', 1.5), lit_from=(0.6, -0.8))
    foot = YY <= max(cam.row(0, z) for _, z, _ in SHRUBS)
    return on & foot


# ---- the stand

def stand(T, art):
    """The stand from its measures: two end frames of weathered boards (front and back posts side by side), a shelf at 0.7 m, a rail at 1.15 m and a lean-to roof of boards, every rail meeting
    a post in a T. Returns {name: mask} and the screen positions the baskets sit on."""
    cam, S = CAM[art], STAND
    out = {}
    cf0, cf1 = cam.col(S['x0'], S['z0']), cam.col(S['x1'], S['z0'])
    cb0, cb1 = cam.col(S['x0'], S['z1']), cam.col(S['x1'], S['z1'])
    L0, L1 = int(round(cf0)), int(round(cf1))
    # roof: the underside of the boards seen from below, from the front beam back to the lower back edge
    rf, rb = cam.row(S['roof'], S['z0']), cam.row(S['roof_back'], S['z1'])
    roof = box(L0 - 1, int(round(rf)), L1 + 1, int(round(rb)))
    T.put(roof, 'sc_wood', whole(2.0 + 0.3 * ((XX.astype(int) * 7 // 5) % 3 == 0), 2))
    beam = box(L0 - 2, int(round(rf)) - 1, L1 + 2, int(round(rf)))
    T.put(beam, 'sc_wood', 3.0)
    T.put(beam & (YY == int(round(rf)) - 1), 'sc_wood', 4.0)
    out['roof'] = roof | beam
    # the shelf: its top seen from above (front edge to back edge) and its front board
    sf, sb = cam.row(S['shelf'], S['z0']), cam.row(S['shelf'], S['z1'])
    shelf_top = box(L0 + 2, int(round(sb)), L1 - 2, int(round(sf)) - 1)
    shelf_face = box(L0 + 2, int(round(sf)), L1 - 2, int(round(sf)) + 1)
    T.put(shelf_top, 'sc_wood', 4.0)
    T.put(shelf_face, 'sc_wood', 2.6)
    out['shelf'] = shelf_top | shelf_face
    # the rail: one board at 1.45 m, almost at the eye, so a thin edge
    rr = cam.row(S['rail'], S['z0'])
    rail = box(L0 + 2, int(round(rr)), L1 - 2, int(round(rr)) + 1)
    T.put(rail, 'sc_wood', 3.2)
    T.put(rail & (YY == int(round(rr))), 'sc_wood', 4.4)
    out['rail'] = rail
    # posts: front and back of each end frame side by side, from the ground to the roof
    posts = np.zeros((N, N), bool)
    for cf, cb, side in ((cf0, cb0, -1), (cf1, cb1, 1)):
        c = int(round(cf))
        front = box(c - (1 if side < 0 else 0), int(round(rf)), c + (0 if side < 0 else 1), int(round(cam.row(0, S['z0']))))
        back = box(int(round(cb)) - (0 if side < 0 else 1), int(round(rb)), int(round(cb)) + (0 if side < 0 else 0), int(round(cam.row(0, S['z1']))))
        T.put(back & ~front, 'sc_wood', 1.8)
        T.put(front, 'sc_wood', 3.0)
        T.put(front & (XX == (c + 1 if side > 0 else c)), 'sc_wood', 3.8)
        posts |= front | back
    out['posts'] = posts
    out['places'] = dict(shelf=int(round(sf)) - 1, rail=int(round(rr)) - 1, x0=L0 + 2, x1=L1 - 2)
    return out


# ---- the baskets

# each kind: (half-widths from the foot up, as a share of the basket's half-width) and its rush bands (rows from the foot) and whether it has a lid
KINDS = {
    # a shallow fanner tray, flaring wide
    'tray': dict(profile=[0.72, 0.9, 1.0], bands=[], lid=False),
    # a bread basket, flaring, one rush band under the rim
    'bowl': dict(profile=[0.6, 0.74, 0.86, 0.96, 1.0], bands=[3], lid=False),
    # a lidded sewing basket: straight sides, a flat lid a little wider, a knob
    'lidded': dict(profile=[0.86, 0.94, 0.98, 1.0, 1.0], bands=[1], lid=True),
    # a tall flower basket, narrow at the foot and opening to a wide mouth
    'tall': dict(profile=[0.5, 0.54, 0.58, 0.64, 0.7, 0.78, 0.88, 1.0], bands=[5], lid=False),
    # a low round basket, straight sided
    'round': dict(profile=[0.84, 0.96, 1.0, 1.0], bands=[], lid=False),
    # a market basket: a flaring body, one rush band, a hoop handle of coiled grass fixed at the rim's two ends
    'handle': dict(profile=[0.7, 0.86, 0.96, 1.0], bands=[2], lid=False, handle=True),
    # a flat fanner, two coils high
    'fanner': dict(profile=[0.76, 1.0], bands=[], lid=False),
}


def basket(T, cx, foot, w, kind, eye_above=True, light=0.0, seed=0):
    """A finished coiled basket from its profile: coils as level rows (each a little lighter at its top), rounded light from the upper right, darker rush bands as whole rows, the open mouth
    seen from above (a dark row inside the rim) when it sits below the eye, a domed lid with a knob when it has one. cx: its middle column; foot: its lowest row; w: its width in px.
    Returns its mask."""
    K = KINDS[kind]
    prof = K['profile']
    rows = len(prof)
    on = np.zeros((N, N), bool)
    half = w / 2.0
    for j, s in enumerate(prof):
        y = foot - j
        hw = half * s
        cols = (XX + 0.5 > cx - hw) & (XX + 0.5 < cx + hw) & (YY == y)
        u = np.clip((XX + 0.5 - cx) / max(0.5, hw), -1, 1)
        tone = 4.6 + 1.3 * u + 0.4 * (1 - u * u) - 0.6 * (j == 0) + 0.25 * (j % 2) + light
        if j in K['bands']:
            T.put(cols, 'sc_rush', whole(3.2 + 1.2 * u + 0.4 * light, 2))
        else:
            T.put(cols, 'sc_sweetgrass_honey', whole(tone, 2))
        on |= cols
    top = foot - rows + 1
    hw = half * prof[-1]
    if K['lid']:
        # a low domed lid a little wider than the mouth, a knob on top
        y = top - 1
        cols = (XX + 0.5 > cx - hw - 0.5) & (XX + 0.5 < cx + hw + 0.5) & (YY == y)
        u = np.clip((XX + 0.5 - cx) / max(0.5, hw), -1, 1)
        T.put(cols, 'sc_sweetgrass_honey', whole(6.0 + 1.2 * u + light, 2))
        on |= cols
        k = (XX + 0.5 > cx - 1) & (XX + 0.5 < cx + 1) & (YY == y - 1)
        T.put(k, 'sc_sweetgrass_honey', whole(5.0 + light, 2))
        on |= k
    elif eye_above:
        # the open mouth: the rim's far edge a step lighter above a dark inside
        mouth = (XX + 0.5 > cx - hw + 1) & (XX + 0.5 < cx + hw - 1) & (YY == top)
        T.put(mouth, 'sc_sweetgrass_honey', whole(1.6 + 0.6 * np.clip((XX - cx) / hw, -1, 1) + light, 2))
        rim = (XX + 0.5 > cx - hw + 0.6) & (XX + 0.5 < cx + hw - 0.6) & (YY == top - 1)
        T.put(rim, 'sc_sweetgrass_honey', whole(5.4 + 1.2 * np.clip((XX - cx) / hw, -1, 1) + light, 2))
        on |= rim
    if K.get('handle'):
        # the hoop: a half ellipse standing on the rim's two ends, one pixel thick, lit on the right
        base, a = top - 2, hw - 0.5
        ht = max(2, int(round(w * 0.5)))
        cols = list(range(int(np.ceil(cx - a - 0.5)), int(np.floor(cx + a - 0.5)) + 1))
        tops = [base - int(round(ht * np.sqrt(max(0.0, 1 - ((c + 0.5 - cx) / a) ** 2)))) for c in cols]
        for k, (c, y) in enumerate(zip(cols, tops)):
            # each column from its own height down to its lower neighbour's, so the hoop stays joined; the two ends run down to the rim
            low = base if k in (0, len(cols) - 1) else max(y, max(tops[k - 1], tops[k + 1]) - 1)
            for yy in range(y, low + 1):
                if 0 <= c < N and 0 <= yy < N:
                    T.dot(c, yy, 'sc_sweetgrass_honey', 5.0 + 1.2 * np.clip((c + 0.5 - cx) / a, -1, 1) + light)
                    on[yy, c] = True
    return on


# ---- the people, seated and standing, in the stand's shade with the afternoon light on them from the right
# the basket maker, seated in profile facing right on a plain wooden chair, a basket on the lap. h hair, H its sheen, s skin, n skin lit (brow, cheek, chin), N the nose, e the eye, f hand, F hand lit,
# c shirt, C its lit front, d its shade (the near arm), p trousers, P their lit top, k shoes, w chair, W its lit edge, b the work basket, B its lit coil, r its rush row, i its open mouth, l the binding strand
# (pale palmetto), t the tool (a flattened spoon handle), g the bundle of fresh sweetgrass feeding in
_MAKER_TOP = ['.....hhhH.........',
              '.....hhnnn........',
              '.....hsnen........',
              '.....ssnnnN.......',
              '......snnn........',
              '......sn..........',
              '...ccCCC..........',
              '.w..cccCCC........',
              '.w..cdcCCC........',
              '.w..cdcCCC........',
              '.w..cdccCC........']
# the arms and the work, by pose: 'down' the far hand at the coil, 'mid' drawing the strand up, 'up' the strand drawn through and held high
_MAKER_WORK = {
    'down': ['.w..ccdcCff.......',
             '.w..cccdcCfFfBOB..',
             '.w..ccccdffBmFmoBg',
             '.w..cccccfFbBBBBbG',
             '.w..ccccc...bbbbgg'],
    'mid':  ['.w..ccdcCfffffF...',
             '.w..cccdcC..BBOB..',
             '.w..ccccdffBmOmoBg',
             '.w..cccccfFbBBBBbG',
             '.w..ccccc...bbbbgg'],
    'up':   ['.w..ccdcCfff..l...',
             '.w..cccdcC..BBOB..',
             '.w..ccccdffBmOmoBg',
             '.w..cccccfFbBBBBbG',
             '.w..ccccc...bbbbgg'],
}
# above the work: the forearm goes on from the sleeve to the hand, as long as when it is down at the coil
_MAKER_HIGH = {'down': {}, 'mid': {10: {14: 'f'}}, 'up': {9: {13: 'f', 14: 'F'}, 10: {10: 'f', 11: 'f', 12: 'f', 14: 'l'}}}
_MAKER_LEGS = ['.wppppppppprrrrpgP',
               '.wwwwwwwwwwwwpppgG',
               '.w........w.ppP.g.',
               '.w........w.ppP.G.',
               '.w........w.ppP...',
               '.w........w.ppP...',
               '.w........w.ppP...',
               '.w........w.ppP...',
               '.w........w.kkkkk.']


def maker_rows(pose):
    rows = [list(r) for r in _MAKER_TOP + _MAKER_WORK[pose] + _MAKER_LEGS]
    for j, cols in _MAKER_HIGH[pose].items():
        for i, ch in cols.items():
            rows[j][i] = ch
    return [''.join(r) for r in rows]


# the child, standing beside the maker, facing left toward the maker's hands, holding a small started coil of their own: o the coil, O its lit edge; the rest as the maker's
_CHILD = {
    'hold': ['..hhh.',
             '.nnhhh',
             '.nenhh',
             'Nnnsh.',
             '.nnns.',
             '.fsn..',
             '.cccC.',
             '.ccccC',
             '.cdccC',
             'ofdccC',
             'oOfccC',
             '.ccccC',
             '.ppppP',
             '.pp.pP',
             '.ss.sn',
             '.ss.sn',
             '.ss.sn',
             '.ss.sn',
             'kkk.kk'],
    'pull': ['..hhh.',
             '.nnhhh',
             '.nenhh',
             'Nnnsh.',
             '.nnns.',
             'ffsn..',
             'lccdC.',
             'lfcdcC',
             '.cdccC',
             'ofdccC',
             'oOcccC',
             '.ccccC',
             '.ppppP',
             '.pp.pP',
             '.ss.sn',
             '.ss.sn',
             '.ss.sn',
             '.ss.sn',
             'kkk.kk'],
}


# ---- the art's people, nearer (about 24 px a metre): the same two in more detail
BIG_MAKER_TOP = ['......hhhH..................',
                 '.....hhhhhh.................',
                 '.....hhhhnn.................',
                 '.....snnnen.................',
                 '.....ssnnnnN................',
                 '......snnnn.................',
                 '.......ssn..................',
                 '.......ss...................',
                 '.....cccCCC.................',
                 '.w..ccccCCCC................',
                 '.w.cccccCCCCC...............',
                 '.w.cddccCCCCC...............']
BIG_MAKER_WORK = ['.w.cddccCCCCC....BBOBB......',
                  '.w.cdddcCCCC...BommmmBb.....',
                  '.w.ccsscCCCC..BomooOoomob...',
                  '.w.cccnsscCCffBBBBOBBBBBbg..',
                  '.w.ccccc.nssFfbbbbbbbbbbbgg.',
                  '.w.cccccc.....mmmmmmmmmmgGg.',
                  '.wwppppppppppppprrrrrrrpPgg.']
BIG_MAKER_LEGS = ['.wppppppppppppppppppppppPg.g',
                  '.wppppppppppppppppppppppPG..',
                  '.wwwwwwwwwwwwwwwwwppppppPg..',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w..ppppP...',
                  '.w...............w.kkkkkkk..']
# the far arm and the strand by pose, over rows 8-15: (row, col, letter); the strand runs from the coil's rim to the hand
BIG_ARM = {
    'down': [(12, 12, 'f'), (12, 13, 'f'), (13, 14, 'f'), (13, 15, 'f'), (14, 16, 'f'), (15, 17, 'F')],
    'mid': [(12, 12, 'f'), (11, 13, 'f'), (11, 14, 'f'), (11, 15, 'f'), (11, 16, 'f'), (10, 17, 'f'), (10, 18, 'F'), (11, 19, 'l'), (11, 20, 'l')],
    'up': [(12, 12, 'f'), (11, 13, 'f'), (10, 14, 'f'), (10, 15, 'f'), (9, 16, 'f'), (9, 17, 'f'), (8, 18, 'f'), (8, 19, 'F'), (9, 20, 'l'), (10, 21, 'l'), (11, 22, 'l'),
           (12, 22, 'l')],
}


def big_maker_rows(pose):
    rows = [list(r) for r in BIG_MAKER_TOP + BIG_MAKER_WORK + BIG_MAKER_LEGS]
    for j, i, ch in BIG_ARM[pose]:
        rows[j][i] = ch
    # the forearm two pixels thick: its shaded underside below each lit pixel
    for j, i, ch in BIG_ARM[pose]:
        if ch in 'fF' and rows[j + 1][i] in '.cCd':
            rows[j + 1][i] = 's'
    return [''.join(r) for r in rows]


BIG_CHILD = {
    'hold': ['..hhhH..',
             '.hhhhhH.',
             '.nnhhhh.',
             '.nennss.',
             'Nnnnnss.',
             '.nnnss..',
             '...ss...',
             '..cccCC.',
             '.ccccCCC',
             'fccdcCCC',
             'oOfdcCCC',
             'oOfdccCC',
             '.ccdccCC',
             '.cccccCC',
             '.ppppppP',
             '.ppp.ppP',
             '.ss..ssn',
             '.ss..ssn',
             '.ss..ssn',
             '.ss..ssn',
             '.ss..ssn',
             '.ss..ssn',
             'kkk..kkk'],
}
BIG_CHILD['pull'] = list(BIG_CHILD['hold'])
BIG_CHILD['pull'][7] = 'f.cccCC.'
BIG_CHILD['pull'][8] = 'lcccCCCC'
BIG_CHILD['pull'][9] = 'lfcdcCCC'


def ink(skin, hair, cloth, trousers, shoes=('sc_steel', 1.0), lit=1.0):
    """A figure's legend: skin on sc_skin, hair on sc_hair, cloth and trousers as (ramp, step); lit 0..1 how much of the afternoon light reaches its front."""
    return dict(h=('sc_hair', hair), H=('sc_hair', hair + 2.2), s=('sc_skin', skin), n=('sc_skin', skin + 1.2 * lit), N=('sc_skin', skin + 2.0 * lit), e=('sc_hair', 0.0),
                f=('sc_skin', skin + 0.8 * lit), F=('sc_skin', skin + 1.6 * lit),
                c=(cloth[0], cloth[1]), C=(cloth[0], cloth[1] + 1.2 * lit), d=(cloth[0], cloth[1] - 0.8),
                p=trousers, P=(trousers[0], trousers[1] + 1.0 * lit), k=shoes,
                w=('sc_wood', 2.4), W=('sc_wood', 3.6),
                b=('sc_sweetgrass_honey', 4.6), B=('sc_sweetgrass_honey', 6.6), r=('sc_rush', 2.8), i=('sc_sweetgrass_honey', 1.8),
                l=('sc_palm_strip', 6.0), t=('sc_steel', 6.4), g=('sc_sweetgrass', 5.2), G=('sc_sweetgrass', 6.6),
                o=('sc_sweetgrass_honey', 5.0), O=('sc_sweetgrass_honey', 6.8), m=('sc_sweetgrass_honey', 2.8))


MAKER_INK = ink(skin=1.8, hair=0.6, cloth=('sc_cloth_teal', 2.0), trousers=('sc_denim', 0.8), shoes=('sc_steel', 0.8))
CHILD_INK = ink(skin=2.2, hair=0.4, cloth=('sc_cloth_red', 3.6), trousers=('sc_denim', 1.6), shoes=('sc_steel', 4.0))


def shrink(rows, drop_rows=(), drop_cols=()):
    """A smaller sprite made by leaving out chosen rows and columns, so the edges stay crisp."""
    return [''.join(ch for i, ch in enumerate(r) if i not in drop_cols) for j, r in enumerate(rows) if j not in drop_rows]


# ---- the oak

def trunk(T, art):
    """The live oak's trunk at the right edge, broad and leaning, its bark ridged, its left side toward us in shade and a warm edge on the right where the low sun reaches round; a great limb
    leaves it high up and reaches left over the stand."""
    if art:
        left = curve([(0, 54.0), (20, 57.0), (40, 58.0), (58, 56.0), (64, 54.0)], YY)
    else:
        left = curve([(0, 53.0), (24, 56.0), (44, 56.5), (58, 54.0), (64, 52.0)], YY)
    on = XX >= left
    # the limb: leaving the trunk high up and reaching left, thinning as it goes, a little lit along its top
    if art:
        top, bot = curve([(10, 5.0), (30, 3.0), (50, 1.0), (60, 0.0)], XX), curve([(10, 7.0), (30, 6.0), (50, 6.0), (60, 7.0)], XX)
        limb = (XX >= 10) & (YY >= np.round(top)) & (YY <= np.round(bot))
    else:
        top, bot = curve([(42, -1.0), (50, 2.0), (56, 5.0)], XX), curve([(42, 1.0), (50, 5.0), (56, 10.0)], XX)
        limb = (XX >= 44) & (YY >= np.round(top)) & (YY <= np.round(bot))
    on |= limb
    ridge = vn(XX * 2.2, YY / 6.0, 1.0, 61)
    T.put(on, 'sc_bark', whole(2.4 + 1.4 * ridge + 0.6 * (XX - left < 1.0), 2))
    T.put(limb & (YY == np.round(top)), 'sc_bark', 3.6)
    return on


def canopy(T, art):
    """The underside of the crown: a dark body with billows lit from the right, gaps of honey sky between; Spanish moss in ragged beards of unlike length."""
    if art:
        billows = [(2, -1, 7), (12, 1, 6), (22, -2, 7), (32, 1, 7), (42, -2, 7), (53, 0, 8), (62, 5, 7), (5, 6, 5), (16, 7, 4), (27, 6, 4), (37, 8, 4), (47, 7, 5), (58, 10, 5),
                   (0, 11, 4), (22, 9, 2.6), (43, 10, 2.6)]
        holes = []
    else:
        billows = [(1, 2, 6), (8, -2, 6), (0, 12, 5), (62, 2, 7), (56, -2, 6), (63, 14, 5), (59, 22, 3), (20, -4, 5), (44, -4, 5), (32, -5, 5)]
        holes = [(3, 8, 1.6), (60, 9, 1.6)]
    on = crown(T, billows, body=('sc_live_oak', 1.4), lit_from=(0.6, -0.8))
    for x, y, r in holes:
        hole = on & (np.hypot(XX - x, (YY - y) * 1.2) < r)
        on &= ~hole
        T.put(hole, 'sc_honey', 6.6)
    return on


def moss(T, crown, clumps):
    """Spanish moss in a few clumps hung from the crown's underside: each strand (column, length, wide) starts on the lowest leaf pixel of its column, two pixels wide through its upper
    half when wide, then one, a long strand drifting a pixel aside low down so it hangs loose; leaf-dark grey-green where it joins the crown, paler and greyer toward the tip, the right of a wide strand
    a little lit."""
    on = np.zeros((N, N), bool)
    for strands in clumps:
        for k, (cx, ln, wide) in enumerate(strands):
            leaf = np.flatnonzero(crown[:30, cx])
            if not len(leaf):
                continue
            top = leaf[-1] + 1
            for j in range(ln):
                t = j / max(ln - 1, 1)
                x = cx + ((1 if k % 2 else -1) if ln > 5 and j >= ln * 0.55 else 0)
                cols = [x - 1, x, x + 1] if j == 0 else [x, x + 1] if wide and j < ln // 2 else [x]
                for i, px in enumerate(cols):
                    if 0 <= px < N and top + j < N and not crown[top + j, px]:
                        if j == 0:
                            T.dot(px, top + j, 'sc_live_oak', 2.4 + 0.4 * i)
                        else:
                            T.dot(px, top + j, 'sc_moss', 1.6 + 1.5 * t + 0.4 * i)
                        on[top + j, px] = True
    return on


# ---- each version's plan
PLAN = {
    True: dict(maker=(-1, 67), child=(27, 63),
               shelf=[('tray', 38.0, 9), ('lidded', 47.5, 7), ('bowl', 54.5, 6)],
               rail=[('round', 28.0, 6), ('bowl', 37.0, 9), ('lidded', 46.5, 6), ('round', 54.0, 5)],
               ground=[('lidded', 43.0, 10, 61), ('tray', 54.0, 9, 61)],
               moss=[[(1, 6, True), (4, 10, False), (6, 4, False), (8, 8, True)], [(13, 5, False), (15, 11, True), (18, 6, False)]]),
    False: dict(maker=(5, 63), child=(23, 62),
                shelf=[('fanner', 35.0, 7), ('tray', 43.0, 5)],
                rail=[('bowl', 25.0, 6), ('lidded', 33.5, 5), ('handle', 42.5, 6)],
                ground=[('lidded', 35.0, 7, 60), ('tray', 44.5, 7, 60)],
                moss=[[(0, 7, True), (3, 10, False), (5, 4, False), (7, 6, False)]]),
}
# the maker's arm through the story, pose by pose (32 a loop): quiet with the strand held high, two stitches (down, through, drawn up), quiet again
MAKER_STORY = ('up up up up mid mid down down down mid mid up up up up up '
               'mid mid down down down mid mid up up up up up up up up up').split()
CHILD_STORY = ('hold hold hold hold hold hold hold hold hold hold hold hold hold pull pull pull '
               'pull pull hold hold hold hold hold hold pull pull pull pull hold hold hold hold').split()
# leaving out these rows and columns makes the face's people from the art's (the face's camera is a little farther)
FACE_DROP = dict(maker=((8, 14, 19), (11, 15)), child=((11, 12, 15), ()))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    zg = sky_and_far(T, art)
    near = shade_ground(T, art, zg, p)
    shrubs(T, art)
    # the stand and its baskets
    st = stand(T, art)
    pl = st['places']
    for kind, cx, w in P['rail']:
        basket(T, cx, pl['rail'], w, kind, eye_above=True, light=0.0)
    for kind, cx, w in P['shelf']:
        basket(T, cx, pl['shelf'], w, kind, eye_above=True, light=-0.4)
    for kind, cx, w, foot in P['ground']:
        basket(T, cx, foot, w, kind, eye_above=True, light=-0.4)
    # flecks of sun on the ground, the stand and the baskets in the shade
    fl = dapples(p, art=art)
    where = (near | st['shelf']) & ~st['posts'] & (YY >= 29 if not art else YY >= 0)
    up = whole(2.8 * fl, 2) * where
    # no lone flecks: a lit pixel keeps its light only with at least two lit neighbours
    on = up > 0
    nb = sum(np.roll(np.roll(on, dy, 0), dx, 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    T.lift(on & (nb >= 2), up)
    trunk(T, art)
    crown = canopy(T, art)
    moss(T, crown, P['moss'])
    # the people
    mx, mf = P['maker']
    cx_, cf = P['child']
    if art:
        rows, crow = big_maker_rows(MAKER_STORY[p]), BIG_CHILD[CHILD_STORY[p]]
    else:
        rows = shrink(maker_rows(MAKER_STORY[p]), *FACE_DROP['maker'])
        crow = shrink(_CHILD[CHILD_STORY[p]], *FACE_DROP['child'])
    T.sprite(rows, mx, mf, MAKER_INK)
    T.sprite(crow, cx_, cf, CHILD_INK)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stand')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_honey', i / 10))) for t in TEXT for i in range(39, 101)) >= 4.55
    skies = {'sweetgrass afternoon': [(y, pk.shade('sc_honey', s)) for y, s in [(0, 4.4), (12, 5.2), (26, 6.4)]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
