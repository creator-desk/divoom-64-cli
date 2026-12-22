"""cape-romain-skimmers: black skimmers skim a calm tidal inlet at Cape Romain at sunset, lower beaks cutting the water, a crowd of them resting on a sandbar; South Carolina, on a
64x64 LED panel.

The picture. Cape Romain at sunset, seen from low on the shore of a calm tidal inlet, looking west. The sun has just gone down behind the far marsh: no disc, only a gold glow low on the
right, the sky coral and rose under violet-blue. The inlet is mirror-calm and holds the sky in broad soft bands, gold in a soft column under the glow, deepening to violet toward the
viewer. Across it lies a low rounded sandbar with long tapering ends: damp sand in broad low bars, warm light along its side toward the glow, a dark wet band at its foot melting into
the water and a soft reflection. Five black skimmers rest on it, side on, apart and overlapping in depth: black cap and back, white face and belly, a red bill with a black tip,
short red legs; all but one face into the wind, one lies with its chin on the sand. Two skimmers skim the near water from right to left, side on: a slim body tilted head-down to a
short pointed tail, a rounded head with a black cap and white forehead and cheek, the bill at 45 degrees with its lower half two pixels longer, its tip alone on the water; two wings
raised in a bend at the wrist, the near one broad at the shoulder with a pale trailing edge, the far one plum-brown, shorter, a little forward. The body clears the water by four
rows; its faint reflection lies below, apart from it. Each bill leaves one thin straight bright line that fades behind it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The two skimmers cross from right to left at 4 px a pose, each stepping 8 px on its own half of the
beat (the near one into odd poses, the far one into even), so they never change on the same frame; both wings beat together, slowly and shallowly (mid, high, mid, flat). Their
lines grow behind the bills and fade over about eight poses; they leave and the inlet is quiet for about a third of the loop before they come in again. On the sandbar one bird
stretches a wing up and folds it. Frame 0: both skimmers in full view over the gold.

The face. The sky holds the clock in violet and plum (at most step 5.0 of `sc_skimmer_sky` behind the text); the far shore lies on row 36 and everything that moves is below row 37.

Scale (a black skimmer 0.45 m long, 1.1 m across the wings). One pinhole camera per version, the eye low and level, so every thing's distance sets both its size and its row (rows
below the horizon = eye height x px a metre). Art: f 48, horizon on row 27, the eye 0.7 m up; the near skimmer about 1 m away (47 px a metre: 21 px from bill tip to tail, its
water line on row 60), the far one about 1.3 m (36 px a metre: 14 px, row 52); the sandbar 3.3-5 m away (rows 30-38). Its birds are drawn 7-10 px long, about 1.6 times their true
4.5-6 px, so that each keeps its cap, face, bill and legs. Face: f 40, horizon on row 36, the eye 0.55 m up; the same flying sprites (water lines on rows 62 and 57); the sandbar
rows 37-44, its birds the same sprites.

Ramps: the sc_* palette of the series, copied from the opener (`rainbow_row_morning.py` on `southcarolina-a`), with five added for this scene: `sc_skimmer_sky` (sc_dusk ends in peach
and sc_coral in cream; this sky needs gold at the set sun), `sc_skimmer_mirror` (the inlet's own ramp for the reflection, so it never turns khaki), `sc_skimmer` (black above, white
below), `sc_skimmer_far` (the far wing, plum-brown) and `sc_skimmer_bill` (red-orange to its black tip). Helpers from the opener: `Tones`, `poly`, `curve`, `vn`, `whole`, `beat`, `glow`; here: `sky_steps`, `shore_line`,
`backdrop` (sky, shore and mirror), `sandbar`, `FLY` and `FLY_SMALL` (the skimming sprites in three wing poses), `REST` (standing, alert, lying, stretching), `own_pose`, `wake`, `flyer`, `crowd`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-romain-skimmers'
FRAMES, SPEED = 48, 200
META = {"title": "Black Skimmers", "category": "nature",
        "description": "Black skimmers at Cape Romain at sunset: they fly low over a mirror-calm tidal inlet, their long lower bills cutting bright lines in the water, while a crowd of "
                       "them rests on a sandbar. #southcarolina #caperomain #pixelart"}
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
    # ---- Cape Romain at sunset (cape-romain-skimmers)
    # the sunset sky over the marsh: sc_dusk ends in peach and sc_coral in pale cream, and this sky needs gold at the sun: night violet-blue overhead (0-1), violet (2-3),
    # plum mauve (4-5), coral rose (6-7), coral salmon (8), gold at the sun (9-10)
    'sc_skimmer_sky': pk.make_ramp(['#1C1C44', '#33295E', '#603C72', '#A64E6E', '#EA7A5E', '#FFC86C']),
    # the inlet's mirror of that sky, a little deeper and cooler, its own ramp so that the reflection never turns khaki
    'sc_skimmer_mirror': pk.make_ramp(['#10142E', '#22224A', '#46305E', '#80405F', '#C86454', '#F6AE5E']),
    # black skimmer: black above (0-1), slate sheen (2-3), shaded white (5-7), white warmed by the sunset (8-10)
    'sc_skimmer': pk.make_ramp(['#0A080E', '#1E1A26', '#3E3A4A', '#8A8494', '#D8CCC8', '#FFF2E6']),
    # the far wing seen behind the near one, plum-brown in the afterglow
    'sc_skimmer_far': pk.make_ramp(['#1E141C', '#3A2832', '#5A3C48', '#7A5260', '#A27484', '#CCA8B0']),
    # its bill: black tip (0-1), deep red (2-4), red-orange (5-7), lit orange (8-10)
    'sc_skimmer_bill': pk.make_ramp(['#140A0C', '#4A1214', '#9A2018', '#E04A22', '#FF8A3A', '#FFC890']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold',
        'sc_skimmer_sky', 'sc_skimmer_mirror')   # quarter steps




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



# ---- light

def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp or fire at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)



# ---- the sky, the far shore and the mirror

def sky_steps(P, rows, cols):
    """The sky's step at (fractional) rows and columns: (row, step) stops between, and the glow of the sun just set behind the far marsh (column, row, reach, lift), no disc."""
    stops = P['sky']
    s = np.interp(rows, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = P['glow']
    return s + up * np.exp(-((cols - x) / r) ** 2 - ((rows - y) / (0.55 * r)) ** 2)


def shore_line(P):
    """The far shore's skyline, a row for each column: low spartina with rounded clumps of wax myrtle and cedar here and there, lowest toward the sun."""
    x = np.arange(N, dtype=float)
    line = curve(P['shore'], x) + 0.7 * (vn(x, 0 * x, 2.5, 5) - 0.5)
    for cx, w, high in P['clumps']:
        bump = high * np.sqrt(np.clip(1 - ((x - cx) / w) ** 2, 0, 1)) * (0.8 + 0.4 * vn(x * 1.7, 0 * x + cx, 1.0, 9))
        line = np.minimum(line, P['cam'][1] - bump)
    return line


def backdrop(T, P):
    """Sky, the far shore in silhouette against the afterglow, and the calm inlet mirroring them in broad soft bands, the gold of the set sun in a soft column under it."""
    h = P['cam'][1]
    T.put(YY <= h, 'sc_skimmer_sky', whole(np.clip(sky_steps(P, YY, XX), 0, 10), 4))
    top = shore_line(P)
    land = (YY >= np.round(top)[None, :]) & (YY <= h)
    lit = np.exp(-((XX - P['glow'][0]) / 16.0) ** 2)                       # the rim nearest the sun catches a little light
    rim = land & ~np.roll(land, 1, axis=0)
    trees = land & (YY < h - 1.5)
    T.put(land, 'sc_marsh_gold', whole(0.5 + 0.4 * vn(XX, YY, 2.0, 3) + 1.2 * lit * rim, 4))
    T.put(trees, 'sc_live_oak', whole(0.5 + 0.5 * vn(XX * 1.3, YY * 1.3, 1.0, 4) + 0.8 * lit * rim, 2))
    # the water: each row mirrors a sky row above the horizon, the reflection drawn toward the horizon (a faint swell) and darker toward the viewer
    water = YY > h
    d = YY - h
    t = np.clip(d / (N - h), 0, 1)
    q = h - 0.6 - d * P['mirror']
    s = sky_steps(P, q, XX) * (0.96 - 0.1 * t) - 0.4
    s += 0.45 * (vn(XX / 9.0, YY / 1.6, 1.0, 21) - 0.5)                    # broad soft horizontal bands
    sx = P['glow'][0]
    col = np.exp(-((XX - sx) / (2.6 + 4.0 * t)) ** 2) * np.exp(-1.6 * t)
    s += P['column'] * col * (0.8 + 0.4 * vn(XX / 4.0, YY / 1.2, 1.0, 22))
    q1 = h - 0.6 - d                                                      # the far shore mirrors at its own height
    shore = (q1 >= top[None, :] - 0.5) & (q1 <= h)                        # its dark reflection just under the horizon
    s = np.where(shore & water, 2.4 + 0.6 * lit, s)
    T.put(water, 'sc_skimmer_mirror', whole(np.clip(s, 0, 10), 4))
    return water


# ---- the sandbar

def sandbar(T, P):
    """A low rounded sandbar with long tapering ends: damp sand in broad low bars, warm light along the side toward the glow, a dark wet band along its foot melting into the water,
    and a soft reflection under it. bar: (left end, right end, base row, crest height, crest place 0-1)."""
    x0, x1, base, high, peak = P['bar']
    u = np.clip((XX - x0) / (x1 - x0), 0, 1)
    shape = np.where(u < peak, np.sin(0.5 * np.pi * u / peak), np.sin(0.5 * np.pi * (1 - u) / (1 - peak))) ** 0.8
    inside = (XX > x0) & (XX < x1)
    top = base - high * shape
    foot = base + 0.5 + 0.9 * shape
    on = inside & (YY + 0.5 >= top) & (YY + 0.5 <= foot)
    depth = np.clip((YY + 0.5 - top) / np.maximum(foot - top, 0.5), 0, 1)
    warm = np.exp(-((XX - P['glow'][0]) / 16.0) ** 2) * np.clip((XX - x0 - (x1 - x0) * peak) / 6.0, 0, 1)
    st = 4.8 - 1.4 * depth + 0.5 * (vn(XX / 11.0, YY / 1.3, 1.0, 31) - 0.5) + 1.3 * warm * (1 - depth)
    T.put(on, 'sc_sand', whole(st, 2))
    wet = on & (YY + 1.5 > foot)
    T.put(wet, 'sc_pluff', whole(2.4 + 0.8 * warm, 2))                     # the wet foot, glossy and dark
    spit = on & (u > 0.86)                                                # the low end, a thin wet spit breaking up into the water
    T.put(spit & (YY + 1.5 > foot) & ((XX % 5 != 2) | (u < 0.93)), 'sc_sand', 2.6)
    below = inside & (YY + 0.5 > foot) & (YY + 0.5 < foot + 1.0 + 2.2 * shape)
    T.lift(below, -1.6 * (1 - np.clip((YY + 0.5 - foot) / (1.0 + 2.2 * shape), 0, 1)))   # its soft reflection, fading into the mirror
    return on, top


# ---- black skimmers

# skimming, flying left, side on: a slim body tilted head-down, tapering to a short pointed tail; a rounded head with a black cap, white forehead and cheek; the bill at 45 degrees,
# red at the base and black at the tip, the lower half two pixels longer, only its tip on the water line (the last row); two wings rising up and back with a bend at the wrist, the
# near one broad at the shoulder with a pale trailing edge, the far one plum-brown, shorter and a little forward. The body clears the water by four rows. Three wing poses.
FLY = {
    'high': ['.....................kk.',
             '...................kkk..',
             '................fkkkke..',
             '...............fkkkke...',
             '.............ffkkkee....',
             '............ffkkke......',
             '............ffkkke......',
             '...........ffkkke.......',
             '..........fffkkke....k..',
             '..........ffkkke.kkkkk..',
             '......kkkk...kkkkkkkw...',
             '.....wkkkkkkkkkkkwww....',
             '.....wwwwkkkkwwww.......',
             '....rR...wwww...........',
             '...rR...................',
             '..dR....................',
             '..d.....................',
             '.d......................'],
    'mid': ['........................',
            '......................kk',
            '....................kkk.',
            '.................fkkkke.',
            '...............fkkkke...',
            '.............ffkkkee....',
            '............ffkkke......',
            '...........ffkkke.......',
            '..........fffkkke....k..',
            '..........ffkkke.kkkkk..',
            '......kkkk...kkkkkkkw...',
            '.....wkkkkkkkkkkkwww....',
            '.....wwwwkkkkwwww.......',
            '....rR...wwww...........',
            '...rR...................',
            '..dR....................',
            '..d.....................',
            '.d......................'],
    'flat': ['........................',
             '........................',
             '........................',
             '.......................k',
             '..................fkkkke',
             '................fkkkke..',
             '.............ffkkkee....',
             '...........ffkkkee......',
             '..........fffkkke....k..',
             '..........ffkkke.kkkkk..',
             '......kkkk...kkkkkkkw...',
             '.....wkkkkkkkkkkkwww....',
             '.....wwwwkkkkwwww.......',
             '....rR...wwww...........',
             '...rR...................',
             '..dR....................',
             '..d.....................',
             '.d......................'],
}
# the farther one: the same bird smaller and simpler, still with both wings
FLY_SMALL = {
    'high': ['...........kk..',
             '..........kkke.',
             '........fkkke..',
             '.......fkkke...',
             '.......fkkke...',
             '......ffkke....',
             '......fkkke....',
             '....kk.fkkkkkk.',
             '...wkkkkkkkkw..',
             '...wwkkkkkww...',
             '..rRwwwww......',
             '.dR............',
             '.d.............',
             'd..............'],
    'mid': ['..............k',
            '............kk.',
            '..........kkke.',
            '........fkkke..',
            '.......fkkke...',
            '......ffkke....',
            '......fkkke....',
            '....kk.fkkkkkk.',
            '...wkkkkkkkkw..',
            '...wwkkkkkww...',
            '..rRwwwww......',
            '.dR............',
            '.d.............',
            'd..............'],
    'flat': ['...............',
             '...............',
             '.............kk',
             '...........kkke',
             '........fkkke..',
             '......ffkkke...',
             '......fkkke....',
             '....kk.fkkkkkk.',
             '...wkkkkkkkkw..',
             '...wwkkkkkww...',
             '..rRwwwww......',
             '.dR............',
             '.d.............',
             'd..............'],
}
FLY_INK = dict(k=('sc_skimmer', 0.4), w=('sc_skimmer', 9.2), e=('sc_skimmer', 4.6), f=('sc_skimmer_far', 4.0), r=('sc_skimmer_bill', 6.0), R=('sc_skimmer_bill', 5.0),
               d=('sc_skimmer_bill', 0.6))
# the wing's slow shallow beat, both wings together, a pose for each two poses of the loop: mostly raised, never below the body
BEAT_WINGS = ('mid', 'mid', 'high', 'high', 'mid', 'mid', 'flat', 'flat')

# resting on the sand, side on, facing left into the wind (flip for the right): black cap and back, white face and belly, the red bill level or a little down with a black tip,
# short red legs; one pale pixel at most on a head
REST = {
    'stand': ['...kk.....',
              '..wkkkkk..',
              'drrwkkkkkk',
              '...wwwwkk.',
              '....b.b...'],
    'alert': ['..kk.....',
              '.wkk.....',
              'drwkkkkk.',
              '..wwkkkkk',
              '..wwwwkk.',
              '...b.b...'],
    'small': ['..kk...',
              '.wkkkk.',
              'drwkkkk',
              '..wwwk.',
              '...b...'],
    'lie': ['.....kkkk.',
            '...kkkkkkk',
            'drrwwwwkk.'],
    'stretch_a': ['.......k..',
                  '...kk.kk..',
                  '..wkkkkk..',
                  'drrwkkkkkk',
                  '...wwwwkk.',
                  '....b.b...'],
    'stretch_b': ['........k.',
                  '.......kk.',
                  '......kk..',
                  '...kk.k...',
                  '..wkkkkk..',
                  'drrwkkkkkk',
                  '...wwwwkk.',
                  '....b.b...'],
}
REST_INK = dict(k=('sc_skimmer', 0.6), w=('sc_skimmer', 8.4), r=('sc_skimmer_bill', 5.6), d=('sc_skimmer_bill', 0.8), b=('sc_skimmer_bill', 3.6))


def own_pose(p, group):
    """The pose a flyer of `group` shows at pose p: group 0 changes only on the beat's first change (into odd poses), group 1 only on its second (into even poses), so the two
    skimmers never step on the same frame (both at once would flash). Each changes once every three frames, two poses' worth at a time."""
    return p - (p % 2 == group)


def lap_x(x0, speed, lap, p):
    """A flyer's column at pose p: `speed` px a pose to the left, round a lap of `lap` columns (the panel and some way off it)."""
    return (x0 - speed * p + 30) % lap - 30


def wake(T, P, f, p, water):
    """The thin straight line the lower bill cuts in the mirror, brightest at the bill and fading behind it over several poses, on the water line only."""
    x = lap_x(f['x0'], f['speed'], f['lap'], p)
    for c in range(N):
        dist = (c - x) % f['lap']
        if 1 <= dist <= f['trail']:
            fade = (1 - dist / f['trail']) ** 0.8
            r = f['row']
            if water[r, c]:
                T.step[r, c] = min(10, T.step[r, c] + (9.4 - T.step[r, c]) * fade)


def flyer(T, P, f, p, water):
    x = lap_x(f['x0'], f['speed'], f['lap'], p)
    rows = (FLY if f['size'] == 'big' else FLY_SMALL)[BEAT_WINGS[(p + f['phase']) // 1 % len(BEAT_WINGS)]]
    foot = f['row']
    # its reflection in the calm water, upside down under the water line, faint: the body's lies four rows down, apart from the bird
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        if not 1 <= up <= 9:
            continue
        for i, ch in enumerate(row):
            c, r = int(x + i), foot + up
            if ch in FLY_INK and 0 <= c < N and r < N and water[r, c]:
                delta = {'k': -1.0, 'w': 0.5, 'e': -0.5, 'f': -0.5, 'r': 0.3, 'R': 0.3, 'd': -0.5}[ch] * (1 - up / 12)
                T.step[r, c] = np.clip(T.step[r, c] + delta, 0, 10)
    T.sprite(rows, x, foot, FLY_INK)


def crowd(T, P, p):
    """The resting crowd on the sandbar: unlike sizes, gaps and postures, overlapping in depth, all but one facing into the wind (left), one lying with its chin on the sand; one
    stretches a wing and folds it."""
    for i, (x, foot, kind, flip) in enumerate(P['crowd']):
        if i == P['stretch']:
            kind = STRETCH[p]
        T.sprite(REST[kind], x, foot, REST_INK, flip=flip)


# one bird's stretch: the wing rises over two poses, holds, and folds
STRETCH = ['stand'] * 8 + ['stretch_a', 'stretch_b', 'stretch_b', 'stretch_b', 'stretch_b', 'stretch_a'] + ['stand'] * 18


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(48.0, 27, 0.5),
        sky=[(0, 1.4), (9, 3.2), (18, 5.8), (27, 8.4)],
        glow=(44, 27, 14, 1.8),
        mirror=0.45, column=2.2,
        shore=[(0, 25.6), (30, 26.2), (64, 26.6)],
        clumps=[(5, 5, 3.4), (13, 4, 2.2), (60, 4, 1.8)],
        bar=(-3, 61, 37.6, 7.6, 0.36),
        crowd=[(2, 35, 'small', False), (11, 34, 'alert', False), (19, 36, 'stand', False), (29, 34, 'lie', False), (42, 35, 'stand', True)],
        stretch=2,
        flyers=[dict(size='big', row=60, x0=16, speed=4, lap=128, trail=34, phase=0, group=0),
                dict(size='small', row=52, x0=48, speed=4, lap=128, trail=24, phase=3, group=1)],
    ),
    False: dict(
        cam=(40.0, 36, 0.5),
        sky=[(0, 1.2), (25, 5.0), (31, 6.8), (36, 8.4)],
        glow=(46, 36, 12, 1.8),
        mirror=0.45, column=2.0,
        shore=[(0, 34.6), (64, 35.4)],
        clumps=[(5, 4, 2.6), (13, 3, 1.8)],
        bar=(-3, 56, 43.2, 5.6, 0.34),
        crowd=[(1, 42, 'small', False), (9, 41, 'alert', False), (17, 43, 'stand', False), (27, 41, 'lie', False), (38, 42, 'stand', True)],
        stretch=2,
        flyers=[dict(size='big', row=62, x0=15, speed=4, lap=128, trail=34, phase=0, group=0),
                dict(size='small', row=57, x0=46, speed=4, lap=128, trail=24, phase=3, group=1)],
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    water = backdrop(T, P)
    sandbar(T, P)
    crowd(T, P, p)
    for f in sorted(P['flyers'], key=lambda f: f['row']):
        q = own_pose(p, f['group'])
        wake(T, P, f, q, water)
        flyer(T, P, f, q, water)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'skimmers')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_skimmer_sky', i / 10))) for t in TEXT_LIGHT for i in range(0, 53)) >= 4.55
    skies = {'cape romain sunset': [(y, pk.shade('sc_skimmer_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
