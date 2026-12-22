"""shem-creek-dusk: shrimp boats tied along a tidal creek at dusk, lights coming on along the docks, a heron on a piling, paddleboards coming home; South Carolina, Shem Creek in Mount Pleasant, on a 64x64 LED panel.

The picture. Shem Creek at dusk, seen from a dock on the near bank, the eye 4.5 m above the water. The sun has set behind the far marsh on the left: the sky runs from violet-blue
overhead through mauve to coral low down, brightest low on the left, and the creek mirrors it, coral under the far bank and violet toward us. Across the creek the far bank is a low band of
spartina gone gold, dimmed by the dusk. Two invented shrimp trawlers lie tied up along the docks on the far side, side on, with open water between them: the nearer one bow to the left,
its outrigger booms raised in a V from a short mast aft of the wheelhouse at unlike angles, a net of grey-tan twine draping from just under each boom's tip down to the deck like a thin
curtain; the farther one, at the next dock up the creek, bow to the right, its booms bare spars at other angles. White hulls in dusk shade, a teal rub rail, a dark boot top, one band of dark glass in each wheelhouse with the glow's
glint in it; no name, number or flag. The docks behind them stand on evenly spaced pilings, and small lamps on short posts stand along them. On the left, on the end piling of the near dock,
a great blue heron stands in profile against the afterglow: slate body, S-neck, white face under the black crown stripe, a dagger bill. Two paddleboarders in life jackets stand on their
boards in the middle of the creek, paddling home up it to the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The dock lamps come on one after another, each brightening over four poses, then go out again one
after another over the quiet poses, and come on again; one lamp at the near dock's end stays lit. Each lamp's reflection is a broken column of light down the water, brightening with it.
The paddleboarders paddle slowly to the left, 1.25 px a pose, their paddles going through a four-pose stroke (in ahead, pulled back beside the feet, out and forward), a faint wake
behind each board; they are 40 columns apart on an 80-column lap, so each ends the loop where the other began and nobody turns back. The heron stands still and turns its head once to
look back over its shoulder (poses 10-18). The creek's ripples drift slowly. Frame 0: every lamp lit, both paddlers on the water, the heron in profile.

The face. The sky holds the clock in the light text pair; the booms' tips stay below row 26 and everything that moves is below row 32.

Scale (a person 1.7 m; a trawler 18 m long, the booms 11 m; the heron 1.1 m; a paddleboard 3.3 m). One pinhole camera per version, the eye 4.5 m up and level. Art: f = 52, horizon on
row 26: the near trawler 33 m away (1.58 px a metre: 28 px long, the booms' tips 9 m above the water), the far one 48 m (1.08: 19 px), the docks 36 and 51 m, the far bank 95 m; the
paddlers 12 m (4.3 px a metre: 7 rows to the head, boards 14 px, paddles 8 px); the heron 4.8 m (10.8 px a metre: 12 rows) on a piling 4.1 m above the water, 0.3 m = 3 px across. Face:
f = 50, horizon on row 40: the trawlers 33 and 45 m, the docks 36 and 48 m, the paddlers 11.5 m and the heron 4.6 m, so the same sprites serve.

Ramps: the series' sc_* from the opener (rainbow_row_morning.py on southcarolina-a), and this design's own: sc_creek_water (the creek's dusk reflection, rose, lilac and blue),
sc_creek_paint (white trawler paint in dusk shade), sc_creek_heron (great blue heron) and sc_creek_glint (lamplight on dusk water, rose to coral to gold, never through olive).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'shem-creek-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Creek at Dusk", "category": "creative",
        "description": "Shem Creek in Mount Pleasant at dusk: shrimp boats tied along the docks, the dock lights coming on one by one over the coral water, a great blue heron on a piling "
                       "and two paddleboarders heading home up the creek. #southcarolina #shemcreek #pixelart"}
# the series' text pairs: dark for pale day and sunrise skies, light for dusk, firelight, lamplight and night (this design's clock sits on the dusk sky: TEXT_LIGHT)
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

pk.register_ramps({
    # ---- this design's own (sc_creek_*)
    # the creek at dusk, the sky's coral and violet in it: night blue (0-1), violet blue (2-3), slate violet (4), mauve (5-6), coral rose (7-8), peach (9-10)
    'sc_creek_water': pk.make_ramp(['#0C1230', '#22285A', '#42407A', '#7A5682', '#C07280', '#F0A888']),
    # white trawler paint in dusk shade: deep violet (0-1), slate lilac (2-4), lilac grey (5-6), rose white where the glow catches it (8-10)
    'sc_creek_paint': pk.make_ramp(['#16182C', '#34344E', '#5A5670', '#8A8296', '#C4B8C0', '#F4E6DE']),
    # great blue heron: black crown stripe (0), dark slate (1-2), slate blue (3-4), blue grey (5-6), pale grey neck (7-8), white face (9-10)
    'sc_creek_heron': pk.make_ramp(['#12141C', '#283046', '#46526C', '#727E98', '#AEB4C2', '#F0EEE8']),
    # a lamp's light broken on the dusk water, rose to coral to amber to gold: never through olive
    # net twine, grey-tan going rust in the shade: plainly not leaves in this light
    'sc_creek_twine': pk.make_ramp(['#1A1614', '#3A2E28', '#5E4C40', '#86705C', '#B09A80', '#D8C8B0']),
    'sc_creek_glint': pk.make_ramp(['#5A3A66', '#A8566E', '#E07A62', '#FFB050', '#FFDC8A', '#FFF6D8']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold',
        'sc_creek_water', 'sc_creek_glint')   # quarter steps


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

    def mask(self):
        return self.step >= 0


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the water; the axis on column cx. World: X right, Y up, Z away."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def per(self, z):
        return self.f / z


def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


def sky_steps(stops, glow_at=None, rows=None):
    """The sky's step on sc_dusk at every pixel (or at the given rows, mirrored for the water), from (row, step) stops; glow_at: (column, row, reach, lift), the afterglow low on one side."""
    yy = YY if rows is None else rows
    s = np.interp(yy, [r for r, _ in stops], [v for _, v in stops])
    if glow_at:
        x, y, r, up = glow_at
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((yy - y) / (0.6 * r)) ** 2)
    return np.clip(s, 0, 10)


def mix(a, b, t):
    t = np.asarray(t, float)
    return a * (1 - t[..., None]) + b * t[..., None] if t.ndim else a * (1 - t) + b * t


# ---- the far bank

def far_bank(T, cam, P):
    """The far side of the creek: the marsh, spartina gone gold and dimmed by the dusk, its ragged tops lit by the afterglow on the left, running out to the open horizon.
    Returns the bank's waterline row for each column."""
    h = cam.h
    bank = np.full(N, cam.row(0.0, P['bank_z']))
    top = h - 0.6 + 0.9 * vn(XX[0] / 1.3, 0 * XX[0], 1.0, 9) * (vn(XX[0] / 5, 0 * XX[0], 1.0, 4) > 0.45)
    marsh = (YY >= np.round(top)[None, :]) & (YY < np.ceil(bank)[None, :])
    lit = np.exp(-((XX - P['glow'][0]) / 26.0) ** 2)
    t = np.clip((YY - h) / max(1.0, bank[0] - h), 0, 1)
    T.put(marsh, 'sc_marsh_gold', whole(1.8 + 0.9 * lit - 0.6 * t + 0.5 * (vn(XX / 1.2, YY, 1.0, 21) - 0.5), 4))
    T.put(marsh & ~np.roll(marsh, 1, axis=0), 'sc_marsh_gold', whole(2.6 + 1.4 * lit, 4))
    return np.ceil(bank).astype(int)


def water_base(T, cam, P, p, bank):
    """The creek: each row the colour of the sky it mirrors, a step and a half darker on the creek's own ramp, with long low ripples drifting slowly (on the beat). Returns the water's mask."""
    h = cam.h
    on = YY >= bank[None, :]
    mirrored = sky_steps(P['sky'], P['glow'], rows=2 * h - YY - 1)
    t = np.clip((YY - h) / 30.0, 0, 1)
    rip = vn((XX + 0.5 * p) / (7.0 - 3.0 * t), YY / (0.7 + 0.8 * t), 1.0, 31) - 0.5
    st = np.maximum(0.9 * mirrored - 1.0, 2.4 + 0.4 * t) + (0.6 + 0.4 * t) * rip + 1.0 * (rip > 0.32) * t
    T.put(on, 'sc_creek_water', whole(np.clip(st, 0.4, 9.2), 4))
    return on


# ---- the docks and their lamps

def dock(T, cam, d):
    """A wooden dock seen from across the creek: a deck of weathered boards one row deep, the dark space under it and its pilings, evenly spaced (every `gap` px), reaching down to
    the water; at its end a corner piling a row proud of the deck. Returns (its mask, its waterline row)."""
    z, x0, x1 = d['z'], d['x0'], d['x1']
    deck = int(round(cam.row(d['deck'], z)))
    wl = int(round(cam.row(0.0, z)))
    on = np.zeros((N, N), bool)
    top = box(x0, deck, x1, deck)
    T.put(top, 'sc_wood', whole(2.8 + 0.6 * (vn(XX / 2, YY, 1.0, x0) - 0.5), 2))
    T.put(top & (XX == x1), 'sc_wood', 3.6)
    on |= top
    under = box(x0, deck + 1, x1, wl - 1)
    T.put(under, 'sc_wood', 0.4)
    on |= under
    for x in range(int(x1), int(x0) - 1, -d['gap']):
        pile = box(x, deck + 1, x, wl - 1)
        T.put(pile, 'sc_wood', 2.2)
    T.put(box(x1, deck - 1, x1, deck - 1), 'sc_wood', 3.0)
    on |= box(x1, deck - 1, x1, deck - 1)
    return on, wl


def lamp_level(i, q):
    """How lit dock lamp i is at story pose q, 0..1. Lamps 0-3 come on one after another (each over four poses, from q 4, 8, 12, 16) and go out again one after another
    (from q 22, 24, 26, 28, each over four poses); the others stay on."""
    if i >= 4:
        return 1.0
    on = 4 + 4 * i
    off = 22 + 2 * i
    if q < on:
        return 0.0
    if q < on + 4:
        return (q - on + 1) / 4.0
    if q < off:
        return 1.0
    if q < off + 4:
        return (off + 3 - q) / 4.0
    return 0.0


def lamp_post(T, cam, d, x, v):
    """One lamp on a 1 px post from the deck, its lantern a single pixel on top (no arm: a T or cross never forms); v: how lit, 0..1. Returns (its mask, its lantern (x, row))."""
    deck = int(round(cam.row(d['deck'], d['z'])))
    lr = int(round(cam.row(d['deck'] + 1.5, d['z'])))
    post = box(x, lr + 1, x, deck - 1)
    T.put(post, 'sc_iron', 2.0)
    T.dot(x, lr, 'sc_lamp', 0.6 + 8.4 * v)
    return post | box(x, lr, x, lr), (x, lr)


# ---- the shrimp boats

def boat(T, cam, b):
    """An invented shrimp trawler seen side on, tied up: a white hull with a raked bow and a square stern, the sheer high at the bow; a teal rub rail, a dark red boot top; the
    wheelhouse forward with one band of dark glass (never two panes: they read as eyes), a short mast just aft of it, and the two outrigger booms raised from the mast's foot at
    unlike angles (never level, never crossing: no + or X), the near one's nets hung as thin curtains from just under the tips, the far one's booms bare; the net drum aft. No name, number or flag.
    b: z, bow (the bow's column at the waterline), facing (-1 bow left, +1 bow right), L (m), booms ((degrees from upright, + toward the bow), ...), nets ('hang', or 'bare' for bare spars). Returns
    (its mask, its waterline row)."""
    z, per = b['z'], cam.per(b['z'])
    wl = cam.row(0.0, z)
    L, face = b['L'], b['facing']
    sgn = -face                      # + s runs toward the stern

    def P(s, y):
        return b['bow'] + sgn * s * per, wl - y * per

    on = np.zeros((N, N), bool)
    sheer = [(-0.9, 3.4), (0.08 * L, 2.95), (0.3 * L, 2.45), (0.62 * L, 2.1), (L, 1.95)]
    hull = poly([P(-0.9, 3.4), P(0.0, 0.0), P(L, 0.0)] + [P(s, y) for s, y in sheer[::-1]])
    top = np.zeros(N, float)
    cols = np.arange(N)
    xs = [P(s, y)[0] for s, y in sheer]
    ys = [P(s, y)[1] for s, y in sheer]
    order = np.argsort(xs)
    top = np.interp(cols + 0.5, np.array(xs)[order], np.array(ys)[order])
    rows_down = YY + 0.5 - top[None, :]
    T.put(hull, 'sc_creek_paint', whole(4.6 + 0.4 * (rows_down < 2.0), 2))
    bow_col = int(round(P(-0.9, 3.4)[0]))
    T.put(hull & (np.abs(XX - bow_col) <= 1) & (rows_down < 3.5), 'sc_creek_paint', 5.6 if face < 0 else 4.4)
    first = hull & ~np.roll(hull, 1, axis=0)
    second = hull & np.roll(first, 1, axis=0)
    band = second if b.get('rail', True) else np.zeros_like(hull)
    T.put(first, 'sc_creek_paint', 6.4)
    T.put(band, 'sc_hull', 2.4)
    wl_i = int(round(wl))
    boot = hull & (YY == wl_i - 1)
    T.put(boot, 'sc_slate', 1.2)
    on |= hull
    # the deckhouse forward, the wheelhouse raised on its forward end with one band of glass
    def span(s0, s1):
        xa, xb = sorted((P(s0, 0)[0], P(s1, 0)[0]))
        return int(round(xa)), int(round(xb)) - 1

    def sheer_at(x):
        return int(round(np.interp(x + 0.5, np.array(xs)[order], np.array(ys)[order])))

    ha, hb = span(0.10 * L, 0.40 * L)
    wa, wb = span(0.10 * L, 0.25 * L) if face < 0 else span(0.25 * L, 0.40 * L)
    if face > 0:
        wa, wb = span(0.10 * L, 0.25 * L)
    base = sheer_at((ha + hb) / 2)
    house_top = int(round(wl - (2.45 + b.get('house', 2.6) - 1.0) * per))
    roof = int(round(wl - (2.45 + b.get('house', 2.6)) * per))
    house = box(ha, house_top + 1, hb, base) & ~hull
    T.put(house, 'sc_creek_paint', whole(4.6 + 0.6 * (XX == (ha if face < 0 else hb)), 2))
    T.put(box(ha, house_top, hb, house_top), 'sc_creek_paint', 6.2)
    wh = box(wa, roof + 1, wb, house_top)
    T.put(wh, 'sc_creek_paint', whole(5.2 + 0.6 * (XX == (wa if face < 0 else wb)), 2))
    T.put(box(wa - 1, roof, wb + 1, roof), 'sc_creek_paint', 7.0)
    glass_row = roof + 1 + max(0, (house_top - roof - 1) // 2)
    gl = box(wa + 1, glass_row, wb - 1, glass_row)
    T.put(gl, 'sc_slate', 1.0)
    T.dot(wa + 1 if face < 0 else wb - 1, glass_row, 'sc_dusk', 6.5)
    on |= house | box(ha, house_top, hb, house_top) | wh | box(wa - 1, roof, wb + 1, roof)
    # a short mast just aft of the house, lower than the booms' tips
    mx = int(round(P(0.42 * L, 0)[0]))
    mtop = int(round(wl - b.get('mast', 8.0) * per))
    mast = box(mx, mtop, mx, base)
    T.put(mast & ~on, 'sc_steel', 1.2)
    on |= mast
    px, py = P(0.42 * L, 2.9)
    for i, a in enumerate(b['booms']):
        r = np.radians(a)
        ln = 11.0 * per
        tx, ty = px - sgn * np.sin(r) * ln, py - np.cos(r) * ln
        pts = pk.line(px, py, tx, ty)
        for x, y in pts:
            T.dot(x, y, 'sc_steel', 1.8)
            if 0 <= x < N and 0 <= y < N:
                on[y, x] = True
        if b['nets'] == 'hang':
            # the net hangs from a point just below the boom's tip and drapes down and in toward the deck: a long thin curtain of grey-tan twine, sagging a little outward,
            # one pixel at the top, two lower down, with the sky showing through it here and there; the tip stays a bare spar
            boom = set(pts)
            sx, sy = px + 0.86 * (tx - px), py + 0.86 * (ty - py) + 1.0
            ex, ey = px + 0.4 * (tx - px), py - 0.5
            out = 1.0 if tx > px else -1.0
            seen = []
            for t in np.linspace(0.0, 1.0, 60):
                x = sx + (ex - sx) * t + out * 1.1 * np.sin(np.pi * t)
                y = sy + (ey - sy) * t
                q = (int(round(x)), int(round(y)))
                if q not in seen:
                    seen.append(q)
            for k, (x, y) in enumerate(seen):
                cells = [(x, y)]
                if k > len(seen) * 0.3 and k % 3 != 1:
                    cells.append((x + int(out), y))
                for j, (cx, cy) in enumerate(cells):
                    if (cx, cy) in boom or not (0 <= cx < N and 0 <= cy < N) or on[cy, cx]:
                        continue
                    T.dot(cx, cy, 'sc_creek_twine', 3.6 - 0.8 * j - 0.6 * (k % 4 == 2))
                    on[cy, cx] = True
    # the net drum aft, low on the deck
    dx, _ = P(0.76 * L, 0)
    dx = int(round(dx))
    dtop = int(round(np.interp(dx + 0.5, np.array(xs)[order], np.array(ys)[order]))) - b.get('drum', 2)
    drum = box(dx - 1, dtop, dx, dtop + b.get('drum', 2) - 1)
    T.put(drum & ~hull, 'sc_creek_twine', 2.0)
    T.put(drum & ~hull & (YY == dtop), 'sc_creek_twine', 3.6)
    on |= drum
    return on, wl_i


# ---- the heron, at true scale on the end piling of the near dock

# k black crown stripe and plume, Y bill, W white face, g grey nape, n pale neck, N its streaked front, B slate body, b darker belly and wing edge, U lit back (the afterglow on it),
# t tail, r rufous thigh, l legs and feet
HERON = {
    'left': ['....kk.....',
             'YYYWWkk....',
             '....ng.....',
             '.....n.....',
             '.....n.....',
             '....nUUU...',
             '....NBBBBU.',
             '.....bBBBBt',
             '......rBb..',
             '......l.l..',
             '......l.l..',
             '.....ll.ll.'],
    'mid': ['....kk.....',
            '....WWk....',
            '....Yg.....',
            '.....n.....',
            '.....n.....',
            '....nUUU...',
            '....NBBBBU.',
            '.....bBBBBt',
            '......rBb..',
            '......l.l..',
            '......l.l..',
            '.....ll.ll.'],
    'right': ['...kk......',
              '..kkWWYYY..',
              '....gn.....',
              '.....n.....',
              '.....n.....',
              '....nUUU...',
              '....NBBBBU.',
              '.....bBBBBt',
              '......rBb..',
              '......l.l..',
              '......l.l..',
              '.....ll.ll.'],
}
HERON_INK = dict(k=('sc_creek_heron', 0.4), Y=('sc_hickory', 3.4), W=('sc_creek_heron', 9.2), g=('sc_creek_heron', 5.0), n=('sc_creek_heron', 7.0), N=('sc_creek_heron', 8.0),
                 B=('sc_creek_heron', 3.2), b=('sc_creek_heron', 2.0), U=('sc_creek_heron', 4.6), t=('sc_creek_heron', 2.4), r=('sc_hawk', 3.0), l=('sc_creek_heron', 1.2))


def heron_pose(p):
    """The heron stands still and turns its head once: to look back over its shoulder at poses 11-17, through a pose with the bill toward us on each side."""
    if p in (10, 18):
        return 'mid'
    if 11 <= p <= 17:
        return 'right'
    return 'left'


def piling(T, x, top, bottom):
    """A near dock piling 3 px wide: its left side catching the afterglow, grain down its length, a paler cut top."""
    for i, st in enumerate((3.6, 2.6, 1.6)):
        col = box(x + i, top, x + i, bottom)
        T.put(col, 'sc_wood', whole(st + 0.5 * (vn(XX * 3, YY / 3, 1.0, 40 + i) - 0.5), 2))
    T.put(box(x, top, x + 2, top), 'sc_wood', 4.4)
    return box(x, top, x + 2, bottom)


# ---- the paddleboarders: standing, side on, heading left (home up the creek), in life jackets, paddles on the near side

# N the nose, a step past the face, n lit face, s skin behind it (cheek and ear), a hair on the crown, j life jacket, J its lit front edge, f hand, p shorts or leggings, l legs, x paddle shaft, X blade, o board top, O board's nose and tail, w board's side
_PAD_BASE = ['.....aa',
             '....Nns',
             '.....jj',
             '.....Jj',
             '.....pp',
             '.....ll',
             '.....ll',
             'Ooooooooooooow']
W_PAD = 14
# the stroke in four poses: the shaft from the top hand to the blade; the blade enters ahead, pulls back beside the feet, and swings forward again out of the water
_STROKE = [((3, 1), (0, 8)), ((3, 1), (1, 8)), ((3, 2), (2, 8)), ((3, 0), (0, 6))]


def paddler_rows(p, phase=0):
    g = [list(r.ljust(W_PAD, '.')) for r in _PAD_BASE] + [list('.' * W_PAD)]
    (x0, y0), (x1, y1) = _STROKE[(p + phase) % 4]
    pts = pk.line(x0, y0, x1, y1)
    for i, (x, y) in enumerate(pts):
        if 0 <= y < len(g) and 0 <= x < W_PAD:
            if i == len(pts) - 1:
                g[y][x] = 'X'
            elif g[y][x] in '.oO':
                g[y][x] = 'x'
    g[2][4] = 'f'                       # the lower hand on the shaft, at the jacket's front
    return [''.join(r) for r in g]


PADDLERS = [
    dict(ink=dict(n=('sc_skin', 3.4), N=('sc_skin', 4.2), s=('sc_skin', 2.2), a=('sc_hair', 0.6), j=('sc_cloth_red', 3.4), J=('sc_cloth_red', 5.0), f=('sc_skin', 3.0), p=('sc_denim', 1.6), l=('sc_denim', 2.6),
                  x=('sc_steel', 6.2), X=('sc_steel', 5.2), o=('sc_cloth_teal', 3.0), O=('sc_cloth_teal', 2.0), w=('sc_cloth_teal', 1.4)), phase=0),
    dict(ink=dict(n=('sc_skin', 7.6), N=('sc_skin', 8.4), s=('sc_skin', 6.6), a=('sc_hair', 4.2), j=('sc_cloth_yellow', 3.0), J=('sc_cloth_yellow', 4.2), f=('sc_skin', 7.0), p=('sc_denim', 1.6), l=('sc_skin', 6.6),
                  x=('sc_steel', 6.2), X=('sc_steel', 5.2), o=('sc_creek_paint', 6.6), O=('sc_creek_paint', 5.2), w=('sc_creek_paint', 4.0)), phase=2),
]


def paddle_x(p, P, i):
    """Paddler i's column at pose p: 1.25 px a pose to the left, 40 a loop, on an 80-column lap, the two 40 apart: each comes to where the other was, so the loop closes."""
    x = P['paddle']['x0'] + 40 * i - int(np.floor(1.25 * p))
    return (x + 17) % 80 - 17


# ---- the plan of each version

PLAN = {
    True: dict(
        # f 52, horizon on row 26, the eye 4.5 m up (standing on the near dock): 1.86 px a metre at the near boat, 4.33 at the paddlers, 10.8 at the heron
        cam=(52.0, 26, 4.5),
        sky=[(0, 1.6), (9, 2.75), (18, 4.75), (26, 8.0)],
        glow=(4, 24, 20, 1.6),
        bank_z=95.0,
        docks=[dict(z=51.0, x0=42, x1=63, deck=1.7, gap=3), dict(z=36.0, x0=13, x1=42, deck=1.7, gap=4)],
        # lamps: (dock index, column); the first four come on in turn, the others stay lit
        lamps=[(1, 29), (0, 49), (1, 36), (0, 62), (1, 42)],
        boats=[dict(z=48.0, bow=63.0, facing=1, L=18.0, booms=(10.0, -27.0), nets='bare', house=2.4, mast=4.6, drum=1),
               dict(z=33.0, bow=13.0, facing=-1, L=18.0, booms=(24.0, -14.0), nets='hang', house=3.0, mast=5.0, drum=2)],
        heron=dict(z=4.8, x=0, top=4.1),
        paddle=dict(z=12.0, x0=12),
    ),
    False: dict(
        # f 50, horizon on row 40: the sky holds the clock, the booms' tips stay below row 26; the same sprites
        cam=(50.0, 40, 4.5),
        sky=[(0, 1.4), (14, 2.5), (28, 4.0), (40, 7.75)],
        glow=(4, 38, 16, 1.4),
        bank_z=95.0,
        docks=[dict(z=48.0, x0=41, x1=63, deck=1.7, gap=3), dict(z=36.0, x0=12, x1=41, deck=1.7, gap=4)],
        lamps=[(1, 28), (0, 48), (1, 34), (0, 62), (1, 40)],
        boats=[dict(z=45.0, bow=63.0, facing=1, L=18.0, booms=(10.0, -27.0), nets='bare', house=2.4, mast=4.6, drum=1),
               dict(z=33.0, bow=13.0, facing=-1, L=18.0, booms=(24.0, -14.0), nets='hang', house=3.0, mast=5.0, drum=2)],
        heron=dict(z=4.6, x=0, top=4.1),
        paddle=dict(z=11.5, x0=13),
    ),
}

STORY0 = 20       # the lamps' story pose at frame 0: all of them lit


def scene(art, p=0):
    """The picture at pose p, in colour (64 x 64 x 3)."""
    P = PLAN[art]
    cam = Camera(*P['cam'])
    q = (p + STORY0) % BEATS
    # sky and the far bank
    T = Tones()
    T.put(YY < N, 'sc_dusk', whole(sky_steps(P['sky'], P['glow']), 4))
    bank = far_bank(T, cam, P)
    water = water_base(T, cam, P, p, bank)
    # every layer that stands in the water, far to near: (tones, waterline row, how much of the water's colour its reflection takes)
    lamps = []
    docks = {}
    for i, d in enumerate(P['docks']):
        L = Tones()
        m, wl = dock(L, cam, d)
        docks[i] = (L, m, wl)
    for k, (di, x) in enumerate(P['lamps']):
        L, m, wl = docks[di]
        v = lamp_level(k, q)
        pm, (lx, ly) = lamp_post(L, cam, P['docks'][di], x, v)
        lamps.append((lx, ly, wl, v, P['docks'][di]['z']))
        glow(T, lx, ly, 1.3, 1.3 * v)
        deck = int(round(cam.row(P['docks'][di]['deck'], P['docks'][di]['z'])))
        L.lift(box(lx - 4, deck, lx + 4, deck) & (L.step >= 0), 1.4 * v * np.exp(-((XX - lx) / 2.6) ** 2))
    boats = []
    for b in P['boats']:
        B = Tones()
        m, wl = boat(B, cam, b)
        boats.append((B, wl))
    # far dock, far boat, near dock, near boat
    layers = [(docks[0][0], docks[0][2], 0.55), (boats[0][0], boats[0][1], 0.5), (docks[1][0], docks[1][2], 0.55), (boats[1][0], boats[1][1], 0.45)]
    # paddlers
    pz = P['paddle']['z']
    pwl = int(round(cam.row(0.0, pz)))
    for i, pd in enumerate(PADDLERS):
        S = Tones()
        x = paddle_x(p, P, i)
        S.sprite(paddler_rows(p, pd['phase']), x, pwl, pd['ink'])
        layers.append((S, pwl, 0.5))
    # the near piling and the heron
    hz, hx = P['heron']['z'], P['heron']['x']
    htop = int(round(cam.row(P['heron']['top'], hz)))
    H = Tones()
    piling(H, hx + 4, htop, N - 1)
    H.sprite(HERON[heron_pose(p)], hx, htop - 1, HERON_INK)
    im = np.zeros((N, N, 3))
    T.lay(im)
    wcol = im.copy()
    refl = np.zeros((N, N), bool)          # where a reflection lies on the water
    # reflections, far to near, each mirrored at its own waterline and broken by the ripples
    for L, wl, a in layers:
        sim = np.zeros((N, N, 3))
        L.lay(sim)
        m = L.mask()
        for y in range(wl, N):
            sy = 2 * wl - 1 - y
            if sy < 0:
                continue
            d = y - wl
            shift = int(np.round(0.9 * np.sin(0.8 * (y // 2) + 2 * np.pi * p / 16.0 + wl)))
            if d < 1:
                shift = 0
            alpha = np.clip(a + 0.045 * d, 0, 0.92)
            for x in range(N):
                sx = x + shift
                if 0 <= sx < N and m[sy, sx] and water[y, x]:
                    im[y, x] = mix(sim[sy, sx], wcol[y, x], alpha)
                    refl[y, x] = refl[y, x] or alpha < 0.8
    # the lamps' broken reflections: a column of light down the water under each lamp, brightest about the lamp's mirror row, broken by two or three dark gaps; one level dash
    # either side at its brightest
    for k, (lx, ly, wl, v, z) in enumerate(lamps):
        if v <= 0:
            continue
        mirror = 2 * wl - ly
        reach = max(2.0, 0.55 * (mirror - wl))
        for y in range(wl, min(N, mirror + 4)):
            if (y * 7 + lx * 3) % 5 == 0 and y > wl + 1:
                continue
            prof = max(0.3, float(np.exp(-((y - mirror) / reach) ** 2)))
            xs = [lx]
            if any(refl[yy, lx] for yy in (y - 1, y, y + 1) if 0 <= yy < N and 0 <= lx < N) and y > wl + 1:
                continue                   # broken where a boat's reflection crosses it, so no + forms
            for x in xs:
                if 0 <= x < N and water[y, x]:
                    w = v * prof * (0.6 if x != lx else 1.0)
                    g = colours('sc_creek_glint', whole(np.array(1.0 + 7.0 * w), 4))
                    im[y, x] = mix(im[y, x], g, float(np.clip(1.4 * w, 0, 1)))
    # the paddlers' wakes: two faint lines spreading behind each board's tail
    for i in range(len(PADDLERS)):
        tail = paddle_x(p, P, i) + W_PAD
        for j in range(5):
            for y, xo in ((pwl, tail + j), (pwl + 1, tail + 1 + j)):
                if 0 <= xo < N and 0 <= y < N and water[y, xo]:
                    im[y, xo] = mix(im[y, xo], colours('sc_foam', np.array(4.0)), 0.32 * (1 - j / 5.0))
    # the things themselves, far to near
    for L, wl, a in layers + [(H, N, 0)]:
        sim = np.zeros((N, N, 3))
        L.lay(sim)
        m = L.mask()
        im[m] = sim[m]
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'creek')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    skies = {'creek at dusk': [(y, pk.shade('sc_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
