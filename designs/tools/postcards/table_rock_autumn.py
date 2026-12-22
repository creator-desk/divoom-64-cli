"""table-rock-autumn: a huge bare granite dome above a lake and russet forest in the Blue Ridge foothills, a canoe, a hawk; South Carolina, held for 2028, on a 64x64 LED panel.

The picture. Table Rock seen from the south across a small lake at its foot, in the low sun of a November afternoon. The mountain is one broad mass with a level, wooded top: on the
left a long forested ridge climbs from a small knob (the Stool) to the table, and on the right the top ends in a rounded shoulder and a steep drop. Below the wooded cap the south
face is bare granite, warm grey in the sun, streaked like a hanging curtain by long dark water stains that run down and a little aslant, with a few short lit ledges between them, and forest
climbing up its gullies from the foot. The east flank, turned from the sun, is in cool shade. Behind, the hazy blue ridges of the Blue Ridge fade off both sides. Round the lake the foothills are russet, gold and
red with dark pines among them; the lake mirrors the dome, the forest and the sky, darker and greener. A near granite bank with sumac and grass closes the lake on the right, a low
boulder on the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A green canoe with two paddlers in life jackets crosses the lake from left to right, paddles dipping on
the far side in time, a soft V wake spreading behind; it comes out from behind the boulder on the left and goes behind the bank on the right, one lap of the panel a loop. Above the
ridge a red-tailed hawk rides a thermal in one slow circle, wings open: on the near side of the circle it banks away and shows its pale underside with the dark bars at the leading
edge, on the far side it banks toward the viewer and shows its dark back and red tail.

The face. The sky holds the clock; the dome stands below row 28 on the left of the middle, its steep side to the right, and the hawk circles over the hazy ridges at the right below
row 28. The canoe crosses the lake below.

Scale (a canoe 4.8 m; paddlers' heads 0.9 m above the water; a red-tailed hawk 0.55 m long, 1.2 m across). One pinhole camera per version, the eye 1.5 m above the water and level,
so the lake's far shore lies on the horizon. Art: f = 75 px a metre at 1 m, horizon on row 40; Table Rock about 1.8 km away (0.042 px a metre: its 620 m above the lake on 26 rows,
its massif some 1.5 km across); the canoe 20 m away (3.75 px a metre: 18 px long, heads 4 rows above its waterline on row 46); the hawk about 8 m away and 9 m up
(9 px a metre: 11 px, drawn 13 so its wingtips read). Face: f = 56, horizon on row 47; the mountain 1.85 km away (0.030 px a metre, 19 rows), the canoe 15 m (3.7 px a metre, the same sprite,
its waterline on row 52), the hawk the same sprite (6 m off). Context checked against public descriptions: the summit is 952 m (3,124 ft), the lake below about 330 m, so the dome rises about
620 m over the water; the sources give its bare face itself as about 300 m high, the lower part of that rise.

The sun. Low in the south-west, behind the viewer and to the left, about 15 degrees up: the south face is lit full and warm, the east flank in shade; the trees' upper left sides are lit.

Ramps: the series' sc_* from rainbow_row_morning.py on southcarolina-a, and two of this design's own: sc_tablerock_sky (soft blue overhead to warm haze at the horizon, the low
afternoon light) and sc_tablerock_granite (granite in warm afternoon sun: violet-grey shade, dark water stains at 1-3, warm grey lit face at 6-8). Helpers copied from the opener: `Tones`,
`poly`, `box`, `shifted`, `curve`, `vn`, `ease`, `whole`, `colours`, `beat`, `Camera`. This design's own: `Land` (the landscape drawn in the art's coordinates and mapped into either
version), `massif`, `forest`, `lake` (the mirror), `canoe` with `CANOE_ROWS` and `PADDLES`, `wake`, `HAWK` and `hawk_at`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'table-rock-autumn'
FRAMES, SPEED = 48, 200
META = {"title": "Table Rock", "category": "nature",
        "description": "Table Rock in the South Carolina foothills on an autumn afternoon: the bare granite dome above a russet forest and a still lake, a canoe paddling across and a "
                       "red-tailed hawk circling. #southcarolina #tablerock #pixelart"}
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
    # ---- this design's own
    # the afternoon sky over the foothills: soft blue overhead (3-5), pale haze (6-7), warm low haze toward the sun (8-10)
    'sc_tablerock_sky': pk.make_ramp(['#3A5A8E', '#5A7CB0', '#86A2C8', '#B4C2D0', '#E2D6BC', '#F6E2B6']),
    # granite in warm afternoon sun: violet-grey shade (1-3), dark water stains, warm grey lit face (6-8), pale sheets (9-10)
    'sc_tablerock_granite': pk.make_ramp(['#1C1A22', '#3C3842', '#686268', '#989088', '#C6BAA8', '#EEE2CC']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold',
        'sc_tablerock_sky')   # quarter steps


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



# ---- the landscape, drawn in the art's coordinates (x, row; the lake's far shore on row 40) and mapped into either version

class Land:
    """Where each pixel of a version lies in the art's coordinates: x = 31.5 + (column - cx) / s, row = 40 - (horizon - row) / s. The art: s 1, cx 31.5, horizon 40."""

    def __init__(self, s, cx, horizon):
        self.s, self.cx, self.h = s, cx, horizon
        self.AX = 31.5 + (XX - cx) / s
        self.AY = 40.0 - (horizon - YY) / s

    def x(self, ax):
        return self.cx + (ax - 31.5) * self.s

    def y(self, ay):
        return self.h - (40.0 - ay) * self.s


# the mountain's skyline: the far knob (the Stool) on the left, the long forested ridge, the level wooded table, the rounded shoulder and the steep east drop
TOP = [(-14, 33.5), (-8, 32.0), (-3, 30.0), (1, 28.0), (4, 26.6), (7, 25.9), (10, 26.4), (13, 27.8), (16, 28.4), (19, 27.0), (22, 24.6), (25, 21.4), (28, 17.6), (30, 15.4),
       (33, 14.2), (38, 13.7), (43, 13.5), (48, 13.4), (51, 13.8), (53.5, 14.9), (55.5, 17.0), (57.0, 20.4), (58.3, 24.6), (59.6, 28.8), (61.0, 32.4), (63.0, 35.2), (66, 37.0),
       (72, 38.0)]
# the wooded cap's lower edge across the face, and the forest's upper edge climbing from the foot (gullies reach higher)
CAP = [(27, 21.0), (29, 18.6), (33, 17.6), (36, 17.3), (40, 17.0), (44, 17.3), (47, 16.8), (50, 17.3), (52.5, 17.9), (54.5, 19.4), (56.2, 22.0)]
FOOT = [(26, 23.0), (28, 25.5), (30, 27.4), (32, 28.6), (34, 28.0), (36, 30.4), (39, 31.4), (41, 29.6), (43, 31.0), (46, 32.8), (48, 31.2), (50, 32.6), (53, 34.4), (55, 33.0),
        (57, 34.6), (59.5, 33.4), (62, 36.0), (66, 37.0)]
# the east flank, turned from the sun: east of this line the granite is in shade
FLANK = [(52.0, 14.0), (54.2, 18.0), (55.6, 22.0), (56.6, 26.0), (57.6, 30.0), (58.6, 34.0)]
# lit ledges across the face: (x0, row0, x1, row1), unlike in length and height, rising a little to the right
# water stains: long dark streaks down the whole face like a hanging curtain, at unlike spacing, starts, lengths and depths: (x, start row, length, depth, side tone)
def _streaks(seed=9):
    rng = np.random.default_rng(seed)
    out, x = [], 28.6
    while x < 57.5:
        out.append((x, 17.4 + rng.uniform(0.0, 5.0) ** 1.3, rng.uniform(6.0, 17.0), rng.uniform(1.0, 2.2), rng.uniform(0.0, 1.0)))
        x += rng.uniform(1.5, 3.6)
    return out


STREAKS = _streaks()
# a few short lit ledges across the face, only where no stain runs: (x0, row0, x1, row1)
LEDGES = [(31.0, 21.0, 36.5, 20.6), (44.5, 25.4, 50.0, 24.9), (37.0, 28.4, 41.5, 28.0)]
# far Blue Ridge: a higher ridge behind on the left (toward Pinnacle), lower ranges off the right
FAR_LEFT = [(-14, 24.0), (-6, 22.6), (0, 21.8), (5, 22.4), (10, 23.6), (15, 25.4), (20, 27.0), (26, 28.0)]
FAR_RIGHT = [(52, 30.0), (56, 28.4), (60, 27.2), (64, 27.6), (68, 26.6), (74, 27.4), (80, 28.6)]
FAR_RIGHT2 = [(55, 33.0), (60, 31.6), (65, 31.0), (70, 31.8), (80, 32.4)]
# the near foothills in front of the mountain's foot, and the lake's far shore on row 40
HILLS = [(-14, 35.4), (-6, 34.6), (0, 35.0), (6, 34.0), (12, 33.4), (18, 34.6), (24, 35.8), (30, 35.2), (36, 36.4), (42, 37.2), (48, 36.0), (54, 36.6), (60, 37.6), (66, 36.8),
         (74, 37.4)]


def forest(T, L, on, base, haze=0.0, seed=5):
    """Autumn forest over the mask `on`: crowns in drifts of russet, red maple, hickory gold and dark pine, each crown's upper left lit by the low sun and its foot dark; haze lifts
    and greys the far woods. Colour comes in drifts, never in single scattered pixels."""
    AX, AY = L.AX, L.AY
    drift = vn(AX / 5.5, AY / 3.2, 1.0, seed) + 0.25 * (vn(AX / 2.0, AY / 1.6, 1.0, seed + 1) - 0.5)
    cr = vn(AX / 1.25, AY / 1.0, 1.0, seed + 2)          # single crowns
    lit = vn((AX + 0.45) / 1.25, (AY + 0.45) / 1.0, 1.0, seed + 2)   # the same crowns seen from up-left: brighter where the crown rises toward the sun
    shape = 1.1 * (cr - 0.5) + 0.7 * (cr - lit) * 3
    kinds = [('sc_pine', 2.6, drift < 0.3), ('sc_maple', 3.0, (drift >= 0.3) & (drift < 0.38)), ('sc_russet', 4.4, (drift >= 0.38) & (drift < 0.76)),
             ('sc_hickory', 4.2, drift >= 0.76)]
    for ramp, mid, m in kinds:
        T.put(on & m, ramp, whole(mid + base + haze * 0.6 + shape, 2))
    return on


def massif(T, L, seed=3):
    """Table Rock: the forested ridge and table, the bare south face below the wooded cap with its stains and ledges, the east flank in shade, the forest climbing its foot. Returns
    the masks {'mount', 'face'}."""
    AX, AY = L.AX, L.AY
    top = curve(TOP, AX) + 0.55 * (vn(AX / 1.1, 0 * AX, 1.0, seed) - 0.5)                  # trees ragged along the skyline
    mount = (AY >= top) & (AY < 40.5)
    forest(T, L, mount, -0.8, haze=0.5, seed=seed + 10)
    cap = curve(CAP, AX) + 0.9 * (vn(AX / 1.4, 0 * AX, 1.0, seed + 1) - 0.5)
    foot = curve(FOOT, AX) + 1.6 * (vn(AX / 1.3, 0 * AX, 1.0, seed + 2) - 0.5)
    face = mount & (AY >= cap) & (AY < foot) & (AX > 26.5) & (AX < 62.5) & (AY >= top + 1.0)
    # the granite: lit warm at the top, cooler toward its foot; long dark stains running down and a little aslant, never in pairs; paler sheets between
    t = np.clip((AY - 14) / 20.0, 0, 1)
    tone = 7.4 - 1.6 * t + 0.5 * (vn(AX / 3.0, AY / 2.0, 1.0, seed + 3) - 0.5)
    # broad sheets of exfoliated granite: soft paler and darker bands running down the face
    tone = tone + 0.7 * (vn(AX / 4.5 + 0.1 * AY, AY / 14.0, 1.0, seed + 4) - 0.5)
    dark = np.zeros((N, N), bool)
    stain = np.zeros((N, N), bool)
    for x, y0, ln, depth, side in STREAKS:
        sx = x + 0.1 * (AY - y0)
        along = (AY >= y0) & (AY < y0 + ln)
        core = (np.abs(AX - sx) < 0.5 / L.s * 0.9) & along
        fade = np.clip((AY - y0) / max(1.0, ln), 0, 1)
        tone = np.where(core, tone - depth * (1.0 - 0.5 * fade), tone)
        if side > 0.55:                          # a softer stain beside the core on the side away from the sun
            beside = (np.abs(AX - sx - 1.0 / L.s) < 0.5 / L.s * 0.9) & along & (AY > y0 + 1.5)
            tone = np.where(beside & ~core, tone - 0.7 * depth * (1.0 - fade), tone)
        dark |= core & (depth > 1.6)
        stain |= core | ((np.abs(AX - sx - 1.0 / L.s) < 0.5 / L.s * 0.9) & along)
    # the face rounds away from the sun toward the east: a broad shading across it
    tone = tone - 1.2 * np.clip((AX - 44) / 14, 0, 1)
    flank = AX > curve([(y, x) for x, y in FLANK], AY)
    tone = np.where(flank, 3.8 + 0.5 * (vn(AX / 2, AY / 3, 1.0, seed + 6) - 0.5) - 1.6 * dark, tone)
    for x0, y0, x1, y1 in LEDGES:
        ly = y0 + (y1 - y0) * np.clip((AX - x0) / (x1 - x0), 0, 1)
        ledge = (AX >= x0) & (AX <= x1) & (np.abs(AY - ly) < 0.5 / max(L.s, 0.75) * 0.8) & ~stain & ~flank
        tone = np.where(ledge, tone + 1.2, tone)
    T.put(face, 'sc_tablerock_granite', whole(tone, 2))
    # the wooded cap's shadow on the face just under it
    T.lift(face & (AY < cap + 1.2), -1.0)
    return {'mount': mount, 'face': face, 'top': top}


def land(L, P):
    """The still landscape above the waterline, in Tones."""
    T = Tones()
    sky_stops = P['sky']
    s = np.interp(YY, [r for r, _ in sky_stops], [v for _, v in sky_stops])
    gx, gy, gr, gu = P['glow']
    s = s + gu * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.7 * gr)) ** 2)
    T.put(YY < N, 'sc_tablerock_sky', whole(np.clip(s, 0, 10), 4))
    AX, AY = L.AX, L.AY
    for line, step, seed in ((FAR_LEFT, 3.0, 31), (FAR_RIGHT, 3.2, 32), (FAR_RIGHT2, 2.6, 33)):
        top = curve(line, AX) + 0.5 * (vn(AX / 1.8, 0 * AX, 1.0, seed) - 0.5)
        on = (AY >= top) & (AY < 41)
        T.put(on, 'sc_dawn_west', whole(step - 0.5 * np.clip((AY - top) / 8, 0, 1), 4))
    m = massif(T, L)
    hills = (AY >= curve(HILLS, AX) + 0.6 * (vn(AX / 1.2, 0 * AX, 1.0, 41) - 0.5)) & (AY < 40.5)
    forest(T, L, hills, 0.2, seed=44)
    # where the foothills thin to a row or two at the far shore (the face's right, under the far ranges), a continuous low band of woods instead of single crowns
    thin = (hills & (YY >= L.h - 6) & (YY < L.h - 1)).sum(axis=0) < 3
    band = thin[None, :] & (YY >= L.h - 4 + np.round(1.6 * vn(XX / 1.3, 0 * XX, 1.0, 48))) & (YY < L.h - 1)
    T.put(band, 'sc_russet', whole(3.6 + 0.8 * (vn(XX / 1.5, YY, 1.0, 46) - 0.5) - 0.8 * (YY == L.h - 2), 2))
    T.put(band & (vn(XX / 4.0, 0 * XX, 1.0, 47) < 0.3), 'sc_pine', 2.4)
    stray = thin[None, :] & hills & (YY < L.h - 3)
    T.put(stray, 'sc_dawn_west', whole(2.6 + 0 * XX, 4))
    # the far shore: a dark band of trunks and shade at the water's edge
    shore = (YY == L.h - 1)
    T.put(shore, 'sc_pine', whole(1.4 + 0.6 * (vn(XX / 2, 0 * XX, 1.0, 45) > 0.6), 2))
    return T, m


def lake(im, L, P):
    """The lake below the far shore: each row mirrors the land and sky above the waterline, broken by slow fixed ripples, mixed toward the lake's green, darker and greener far off
    and nearer."""
    h = L.h
    out = im.copy()
    for y in range(h, N):
        t = (y - h) / max(1, N - 1 - h)
        src = 2 * h - 1 - y
        if src < 0:
            src = 0
        dx = int(round(1.2 * t * (vn(np.array([0.0]), np.array([y // 2 * 1.0]), 1.0, 51)[0] - 0.5) * 2))
        row = np.roll(im[src], dx, axis=0)
        base = colours('sc_lake', np.full(N, 3.4 - 1.0 * t))
        a = 0.58 + 0.12 * t
        out[y] = row * (1 - a) + base * a
        # slow long ripples: a few soft darker and lighter streaks across, still
        rip = vn(XX[y] / (5 + 9 * t), np.full(N, y * 1.0), 1.0, 52)
        out[y] = out[y] * (1 + 0.10 * (rip > 0.72) - 0.08 * (rip < 0.22))[:, None]
    return out


# ---- the canoe: side view, bow to the right, two paddlers in life jackets on the far side

CANOE_ROWS = ['....aa.......bb...',
              '....aS.......bF...',
              'g..jjj......JJJ..g',
              'GGGGGGGGGGGGGGGGGG',
              '.hhhhhhhhhhhhhhhh.']
CANOE_INK = dict(a=('sc_hair', 0.6), b=('sc_hair', 4.6), S=('sc_skin', 3.8), F=('sc_skin', 8.2), j=('sc_cloth_red', 4.6), J=('sc_cloth_yellow', 6.2),
                 g=('sc_cloth_green', 6.0), G=('sc_cloth_green', 6.6), h=('sc_cloth_green', 3.6), w=('sc_wood', 7.4), W=('sc_wood', 8.4))
HEADS = (5, 13)        # each paddler's front column (the face), the paddle's hands just ahead of it
# the far-side stroke in four poses: (dx, dy) of shaft pixels from the paddler's face column, row 0 the head's top; the blade is hidden behind the hull while it is in the water
PADDLES = [[(1, 0, 'w'), (2, 1, 'w'), (3, 2, 'w')],             # the catch: reaching forward, the shaft slanting down to the water beyond the bow side
           [(1, 0, 'w'), (1, 1, 'w'), (2, 2, 'w')],             # the pull: nearly upright beside the jacket
           [(-3, 2, 'W'), (-4, 2, 'W')],                        # the exit: the blade lifts out behind, just over the gunwale
           [(1, 1, 'w'), (2, 2, 'W'), (3, 2, 'W')]]             # the recovery: swung forward low, blade feathered over the water
STROKE = 4             # poses a stroke


def canoe(p, x0, foot):
    """The canoe at pose p with its stern on column x0 and its waterline on row `foot`, as a Tones layer, and its mask."""
    C = Tones()
    on = C.sprite(CANOE_ROWS, x0, foot, CANOE_INK)
    k = p % STROKE
    top = foot - len(CANOE_ROWS) + 1
    for hc in HEADS:
        for dx, dy, ch in PADDLES[k]:
            cx = hc + dx
            if 0 <= cx < len(CANOE_ROWS[0]) and CANOE_ROWS[dy][cx] in 'abSFjJ':
                continue                        # the shaft passes behind the paddler
            x, y = int(x0 + cx), top + dy
            if 0 <= x < N and 0 <= y < N:
                C.dot(x, y, *CANOE_INK[ch])
                on[y, x] = True
    return C, on


def wake(im, x0, foot, length=22, keep=None):
    """A soft V wake behind the stern on column x0: one arm spreading toward the far shore (rising slowly), one toward the viewer (falling faster), fading with distance; a small bow wave.
    Each arm lifts the water toward a pale sky colour, split between two rows by its sub-row place."""
    pale = colours('sc_tablerock_sky', np.array(8.4))
    for i in range(1, length):
        x = x0 - i
        if not 0 <= x < N:
            continue
        f = 0.55 * (1 - i / length) ** 1.1
        for slope, off in ((-0.07, -0.2), (0.3, 0.9)):
            yy = foot + off + slope * i
            y0 = int(np.floor(yy))
            w = yy - y0
            for y, a in ((y0, f * (1 - w)), (y0 + 1, f * w)):
                if 0 <= y < N and (keep is None or not keep[y, x]):
                    im[y, x] = im[y, x] * (1 - a) + pale * a
    for x, y, a in ((x0 + 18, foot, 0.3), (x0 + 18, foot + 1, 0.18), (x0 + 17, foot + 1, 0.12)):
        if 0 <= x < N and 0 <= y < N and (keep is None or not keep[y, x]):
            im[y, x] = im[y, x] * (1 - a) + pale * a


# ---- the hawk: a red-tailed hawk soaring, 13 px across the wings, seen from the side and a little below, heading right: wings raised in a shallow V, the head at the right, the red tail
# trailing low at the left; the underside pale with dark leading edges, the back dark brown; level and banked

HAWK = {
    'under': ['kk.........kk',
              '.DDD.....DDD.',
              '..pDDDdDDDp..',
              '....ppPPphh..',
              '...rrpp......',
              '..rr.........'],
    'under_bank': ['.kk..........',
                   '..DDD........',
                   '...pDDd......',
                   '....ppPPphh..',
                   '...rrppDDD...',
                   '..rr....pDDk.',
                   '..........kk.'],
    'back': ['kk.........kk',
             '.BBB.....BBB.',
             '..bBBBBBBBb..',
             '....bbBBBHH..',
             '...RRbb......',
             '..RR.........'],
    'back_bank': ['.kk..........',
                  '..BBB........',
                  '...bBBB......',
                  '....bbBBBHH..',
                  '...RRbbBBB...',
                  '..RR....bBBk.',
                  '..........kk.'],
}
HAWK_INK = dict(h=('sc_hawk', 5.4), H=('sc_hawk', 1.8), D=('sc_hawk', 2.0), d=('sc_hawk', 4.6), p=('sc_hawk', 8.8), P=('sc_hawk', 9.8), r=('sc_hawk', 7.2),
                B=('sc_hawk', 2.6), b=('sc_hawk', 4.0), k=('sc_hawk', 1.0), R=('sc_hawk', 5.8))


def hawk_at(p, P):
    """Where the hawk is at pose p and which drawing it shows: one slow circle a loop. On the near side of the circle (the upper half on the panel) it banks away and shows its
    underside, on the far side its back; near the ends of the circle it banks. Mirrored for its heading."""
    cx, cy, rx, ry, ph = P['hawk']
    a = 2 * np.pi * p / BEATS + ph
    x, y = cx + rx * np.cos(a), cy + ry * np.sin(a)
    heading = -np.sin(a)                       # moving right when sin < 0 (counter-clockwise on the panel)
    side = np.sin(a)
    end = abs(np.cos(a)) > 0.78
    kind = ('back' if side > 0 else 'under') + ('_bank' if end else '')
    return int(round(x)) - 6, int(round(y)) + 3, kind, heading < 0


# ---- the near banks that hide the canoe at the panel's edges

def line_mask(x0, y0, x1, y1):
    """The pixels along a line from (x0, y0) to (x1, y1), one a row or a column, whichever is longer."""
    on = np.zeros((N, N), bool)
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for t in np.linspace(0, 1, n + 1):
        x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on


def sumac(T, base, tip, r, seed):
    """A spray of sumac gone red: a thin dark stem leaning from the rock, a ragged cluster of red leaflets round its tip and a few along its upper half, lit on the upper left,
    with gaps where the lake shows through. Returns its mask."""
    bx, by = base
    tx, ty = tip
    stem = line_mask(bx, by, tx, ty)
    T.put(stem, 'sc_bark', 2.2)
    lean = np.sign(tx - bx) or 1.0
    hang = 0.5 if r > 2.3 else 0.15                          # big sprays hang out past the stem's tip; small far ones sit on it, so none reads as a pennant
    cx, cy = tx + hang * lean * r, ty + 0.3 * r
    d = np.hypot((XX - cx) / ((0.9 + hang) * r), (YY - cy) / (0.85 * r))
    rag = vn(XX * 1.3, YY * 1.3, 1.0, seed)
    leaves = (d < 1.0) & (rag > 0.55 * d * d)          # a full clump, ragged only at its rim
    # leaflets in pairs along the upper half of the stem, one side then the other, never level across it
    for i, t in enumerate((0.3, 0.45, 0.6, 0.75)):
        x, y = bx + (tx - bx) * t, by + (ty - by) * t
        side = 1 if i % 2 else -1
        leaves |= (np.abs(XX - (x + side * 1.0)) < 0.6) & (np.abs(YY - (y + 0.4)) < 0.6) & (r > 2.0)
    lit = np.clip(((tx - XX) + (ty - YY)) / (1.5 * r), -1, 1)
    T.put(leaves, 'sc_maple', whole(3.2 + 1.0 * lit + 0.6 * (vn(XX * 1.5, YY * 1.5, 1.0, seed + 1) - 0.5), 2))
    return stem | leaves


def near_banks(P):
    """The near shore at the panel's two edges, nearer than the canoe: on the right an uneven granite bank, its top broken and sloping up to the right, cut by cracks into
    lit and shaded facets, with sumac in separate ragged red sprays on thin stems; on the left a low rounded boulder with a few touches of lichen. Returns the picture as colour
    and a mask, each with its own dark reflection under its waterline. Between them they hide 18 columns, the canoe's length, so the canoe crosses the lake once a loop and never
    shows at both edges at once."""
    T = Tones()
    rb, rw = P['right_bank'], P['right_water']
    top = curve(rb, XX) + 0.5 * (vn(XX / 1.1, 0 * XX, 1.0, 61) - 0.5)
    rock = (YY >= np.round(top)) & (YY <= rw) & (XX >= rb[0][0] - 0.5)
    tone = 5.0 + 0.9 * (vn(XX / 2.2, YY / 2.6, 1.0, 66) - 0.5) - 0.22 * np.clip(YY - top, 0, 9)
    cracks = np.zeros((N, N), bool)
    for x0, y0, x1, y1 in P['cracks']:
        c = line_mask(x0, y0, x1, y1)
        cracks |= c
        # the facet left of a crack faces the sun, the one right of it turns away
        tone = tone + 0.9 * (shifted(c, -1, 0) & ~c) - 0.7 * (shifted(c, 1, 0) & ~c)
    edge = rock & ~shifted(rock, 0, 1)                      # the broken top edge, catching the light
    tone = np.where(edge, tone + 1.6, tone)
    tone = np.where(cracks, 3.0, tone)
    tone = np.where(YY == rw, 2.6, tone)                    # wet at the waterline
    T.put(rock, 'sc_tablerock_granite', whole(tone, 2))
    on = rock.copy()
    for i, (bx, by, tx, ty, r) in enumerate(P['sumac']):
        on |= sumac(T, (bx, by), (tx, ty), r, 80 + i)
    right = on
    lb, lw = P['left_bank'], P['left_water']
    ltop = curve(lb, XX) + 0.4 * (vn(XX / 1.2, 0 * XX, 1.0, 67) - 0.5)
    ledge = curve([(y, x) for x, y in lb], YY)
    left = (YY >= ltop) & (YY <= lw) & (XX <= ledge)
    cx, cy = P['boulder']
    sun = np.clip(((cx - XX) + (cy - YY)) / 6.0, -1, 1)
    T.put(left, 'sc_tablerock_granite', whole(4.2 + 1.4 * sun + 0.7 * (vn(XX / 2, YY / 2, 1.0, 68) - 0.5) - 1.0 * (XX > ledge - 1.2), 2))
    for x, y in P['lichen']:
        T.dot(x, y, 'sc_sweetgrass', 6.4)
    T.put(left & (YY == lw), 'sc_tablerock_granite', 2.4)
    im = np.zeros((N, N, 3))
    T.lay(im)
    on = right | left
    # reflections: each column mirrored at its own waterline, a third as tall, darkened toward the lake's deep green
    deep = colours('sc_lake', np.array(1.4))
    rim, ron = im.copy(), on.copy()
    for mask, w in ((rock, rw), (left, lw)):          # the rock and the boulder; the sumac's thin sprays leave no clear mirror
        for y in range(w + 1, min(N, w + 9)):
            src = w - (y - w) * 3
            if src < 0:
                continue
            m = mask[src] & ~on[y]
            rim[y, m] = im[src, m] * 0.35 + deep * 0.65
            ron[y] |= m
    return rim, ron


PLAN = {
    True: {'land': (1.0, 31.5, 40), 'sky': [(0, 4.5), (14, 5.6), (30, 7.4), (40, 8.0)], 'glow': (-6, 34, 22, 0.6),
           'foot': 46, 'canoe_x0': 14, 'hawk': (20.0, 6.0, 9.0, 2.4, 0.4),
           'right_bank': [(50.5, 49.0), (51.5, 44.0), (52.5, 40.6), (54, 40.0), (55.5, 38.6), (57.5, 38.9), (59, 37.4), (61.5, 36.8), (64, 36.0)], 'right_water': 49,
           'cracks': [(53.5, 41.5, 52.5, 47.5), (57.0, 39.5, 55.5, 46.5), (60.5, 38.0, 61.5, 44.0), (56.5, 44.0, 59.5, 42.8)],
           'sumac': [(54.5, 40.0, 53.0, 34.4, 2.4), (57.5, 38.6, 58.5, 32.2, 2.8), (61.5, 36.6, 63.0, 31.6, 2.6), (59.8, 37.2, 60.3, 35.0, 1.5)],
           'boulder': (1.5, 43.0), 'lichen': [(1, 41), (2, 41), (4, 42), (0, 46)],
           'left_bank': [(-1, 39.0), (2, 39.4), (4.5, 40.6), (6, 43.0), (6.6, 47.0), (6.4, 51.0)], 'left_water': 51},
    False: {'land': (0.73, 23.6, 47), 'sky': [(0, 4.4), (26, 4.9), (40, 5.4), (47, 5.8)], 'glow': (-6, 42, 20, 0.6),
            'foot': 52, 'canoe_x0': 14, 'hawk': (48.0, 34.0, 6.5, 2.0, 0.4),
            'right_bank': [(50.5, 56.0), (51.2, 49.0), (52.2, 46.6), (53.5, 46.2), (55, 45.2), (56.5, 45.4), (58, 44.4), (60.5, 44.0), (64, 43.4)], 'right_water': 56,
            'cracks': [(53.5, 47.5, 52.6, 53.0), (56.5, 46.2, 55.4, 52.5), (60.2, 45.0, 61.0, 50.5)],
            'sumac': [(54.8, 45.6, 54.6, 42.8, 1.5), (57.6, 45.0, 57.8, 41.4, 2.3), (61.4, 44.0, 61.6, 40.2, 2.3)],
            'boulder': (1.5, 50.0), 'lichen': [(1, 48), (3, 48), (0, 52)],
            'left_bank': [(-1, 46.2), (2, 46.6), (4.5, 47.6), (6, 50.0), (6.6, 54.0), (6.4, 57.0)], 'left_water': 57},
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        L = Land(*P['land'])
        T, m = land(L, P)
        im = np.zeros((N, N, 3))
        T.lay(im)
        # haze over the mountain's woods, 1.8 km off: a quarter of the way to the low sky's colour
        hz = m['mount'] & ~m['face']
        im[hz] = im[hz] * 0.66 + colours('sc_dawn_west', np.array(3.2)) * 0.34
        im = lake(im, L, P)
        _STILL[art] = (im, near_banks(P), L)
    return _STILL[art]


def canoe_x(p, P):
    return (P['canoe_x0'] + 2 * p) % N


def frame_at(p, art):
    P = PLAN[art]
    base, (bim, bon), L = still(art)
    im = base.copy()
    foot = P['foot']
    x0 = canoe_x(p, P)
    for x in (x0, x0 - N):                       # the canoe and the copy a lap behind: the banks hide the seam
        wake(im, x, foot)
        C, on = canoe(p, x, foot)
        cim = np.zeros((N, N, 3))
        C.lay(cim)
        for dy in range(1, 4):                   # its reflection: hull and jackets mirrored under the waterline, mixed into the water
            src, dst = foot - dy, foot + dy
            if 0 <= dst < N:
                m = on[src]
                im[dst, m] = im[dst, m] * 0.62 + cim[src, m] * 0.3
        C.lay(im)
        m = on[foot]                             # the hull's waterline row half in the water
        im[foot, m] = im[foot, m] * 0.7 + base[foot, m] * 0.3
    im[bon] = bim[bon]
    hx, hy, kind, flip = hawk_at(p, P)
    H = Tones()
    H.sprite(HAWK[kind], hx, hy, HAWK_INK, flip=flip)
    H.lay(im)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_tablerock_sky', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    skies = {'table rock afternoon': [(y, pk.shade('sc_tablerock_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
