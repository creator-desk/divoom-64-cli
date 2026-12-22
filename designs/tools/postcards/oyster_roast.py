"""oyster-roast: oysters steam under wet burlap on a sheet of iron over a fire, people with gloves round a wooden table at dusk, the marsh behind; South Carolina, on a 64x64 LED panel.

The picture. An oyster roast in a back yard on the edge of the salt marsh, at dusk in November, looking west over the marsh. On the left a sheet of iron about 1.2 m square rests on cinder
blocks over a wood fire: wet burlap is heaped low over most of it, brown, lumpy and darker where it is wettest, and steam leaks from its folds and edges into a slow ragged plume; at the sheet's
near right corner the burlap is turned back from a low heap of steamed oysters, single grey-white shells with dark gaps between. Under the sheet the fire burns in the opening between the blocks, flames rising from the ember bed in ragged tongues with dark between them, the
tallest licking up past the sheet's front edge; a log is fed in at the front, and the light warms the blocks' inner faces and the ground round it. To the right a plain wooden table, its long side running away from us, has a hole cut in its middle for the empty shells and a can under
it; oysters lie heaped at its near end and in small piles along it. Three people in plain work coats and gloves work at it: one between the fire and the table carries the oysters over on a
shovel; one on the table's far side, nearest us, shucks with a short knife; one beyond does the same. Behind them the marsh lies gold and flat to the horizon with a tidal creek winding
through it on the left, holding the sky's light, and a hammock of live oaks dark on the far edge. The sky is gold at the horizon, rose and mauve above, violet overhead.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The shoveller tips a shovelful onto the table's heap (frame 0), turns round empty to the fire, bends
and scoops more from the uncovered corner, straightens, turns back and tips again: 16 slots of two poses each. The near shucker holds an oyster, works the knife into its hinge, twists it open
and reaches for the next; the one beyond does the same, out of step. The steam rises a whole number of noise cells a loop, so it comes back to where it began; the fire breathes over the loop
and the embers over half of it. The shoveller changes on even poses and the shuckers on odd ones, so no one step changes much of the panel.

The face. The sky holds the clock; the roast sits farther left and lower, and above row 29 its steam keeps to the first nine columns. Everything else that moves is below row 30.

Scale (an adult 1.65-1.75 m; the table 0.9 m high, 1.2 by 2.4 m; the iron sheet 1.2 m square on blocks 0.45 m high; an oyster 0.08-0.15 m). One pinhole camera per version, the eye 1.7 m
up and level, so every adult's head stands on the horizon. Art: f = 42 px a metre at 1 m, horizon on row 24; the roast 2.0-3.2 m away (21-13 px a metre); the table 3.0-5.4 m away along
its length; the shoveller 3.3 m (12.7 px a metre: 22 rows), the near shucker 3.4 m (12.4 px a metre: 21 rows), the one beyond 5.4 m (7.8 px a metre: 13 rows); an oyster 1-2 px. Face:
the same camera with the horizon on row 36 and the roast 0.7 m farther and 0.5 m more to the left (the same sprites).

Ramps: the series' sc_* from the opener (rainbow_row_morning.py on southcarolina-a, commit bbceaaec), and sc_roast_dusk, the dusk over the marsh from gold at the horizon through rose and
mauve to violet, which the light text pair reads on up to step 5. Helpers from the opener: `Tones`, `poly`, `box`, `shifted`, `curve`, `vn`, `_hash`, `ease`, `whole`, `colours`, `beat`,
`Camera`, `sky`, `glow`. Here: `Moved` (the camera from the roast's or the table's own origin), `quad` (a world polygon seen by the camera), `hammock`, `marsh_and_yard`, `heap` (a low lumpy
pile of burlap or oysters on a level surface, traced back to front), `roast` (the sheet on its blocks, the fire, the burlap and the uncovered oysters), `table_back`, `table_top`,
`table_front`, `figure` (a person from a hand-drawn sprite, rim-lit on the fire's side), `shoveller` (arms, shaft and blade traced from each slot's grip and blade anchor), `steam` (a plume
from noise that repeats once a loop as it rises)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'oyster-roast'
FRAMES, SPEED = 48, 200
META = {"title": "Oyster Roast", "category": "creative",
        "description": "An oyster roast on the edge of the South Carolina salt marsh at dusk: oysters steaming under wet burlap on a sheet of iron over a wood fire, friends in work gloves "
                       "shucking round a wooden table, the marsh gold and violet behind. #southcarolina #lowcountry #pixelart"}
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


# ---- the roast's own ramp
pk.register_ramps({
    # the dusk over the marsh, looking west: night violet overhead (0-2), violet (3-4), mauve (5-6), rose (7), apricot and gold at the horizon (8-10)
    'sc_roast_dusk': pk.make_ramp(['#141232', '#2C2458', '#54397A', '#9A5884', '#E68E6A', '#FCCB78']),
})
FINE = FINE + ('sc_roast_dusk',)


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


def sky(T, stops, ramp='sc_dawn_west', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift), a brighter patch low on one side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp or fire at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


# ---- the world, in metres: X right, Y up, Z away from the eye. The roast and the table each have their own origin, placed per version.

ROAST = dict(x0=-0.6, x1=0.6, z0=0.0, z1=1.2, top=0.45)           # the iron sheet on its blocks, about its near edge's middle
CORNER = (0.38, 0.42)                                               # the burlap turned back from the sheet's near right corner: how far along X and Z
FIRE = (0.0, 0.18, 0.2)                                            # the fire's heart under the sheet
TABLE = dict(x0=0.0, x1=1.2, z0=0.0, z1=2.4, top=0.9)             # about its near left corner
HOLE = (0.6, 1.25, 0.15)                                           # the shell hole: middle (x, z) and radius
HEAP = (0.3, 0.42)                                                 # where the shovel tips
PILES = [(1.0, 0.5, 0.13, 0.05, 31), (1.03, 2.0, 0.12, 0.05, 32), (0.2, 2.1, 0.11, 0.04, 33)]   # small piles in front of each shucker: (x, z, radius, height, seed)

PLAN = {
    True: dict(cam=(42.0, 24, 31.5),
               sky=[(0, 0.8), (7, 2.2), (14, 4.0), (19, 6.0), (24, 8.8)],
               glow=(48, 24, 13, 0.8),
               roast=(-0.85, 2.0), table=(0.45, 3.0), shoveller=(0.12, 3.3), shucker=(2.05, 3.4), far=(1.95, 5.4),
               # the steam's middle line: (row, column), and its half-width at the foot and the top
               plume=[(41, 15.0), (28, 14.0), (14, 11.5), (0, 9.5)], plume_w=(6.0, 10.0), clip=None),
    False: dict(cam=(42.0, 36, 31.5),
                sky=[(0, 0.8), (12, 2.4), (24, 4.2), (31, 6.4), (36, 8.8)],
                glow=(48, 36, 13, 0.8),
                roast=(-1.53, 2.7), table=(0.45, 3.0), shoveller=(-0.12, 3.3), shucker=(2.05, 3.4), far=(1.95, 5.4),
                plume=[(51, 12.0), (40, 9.0), (28, 5.0), (0, 3.0)], plume_w=(5.5, 5.0), clip=(9, 29)),
}


class Moved:
    """The camera seen from a thing's own origin, placed at (dx, dz) in the world."""

    def __init__(self, cam, dx, dz):
        self.cam, self.dx, self.dz = cam, dx, dz
        self.f, self.h, self.eye, self.cx = cam.f, cam.h, cam.eye, cam.cx

    def row(self, y, z):
        return self.cam.row(y, z + self.dz)

    def col(self, x, z):
        return self.cam.col(x + self.dx, z + self.dz)

    def screen(self, x, y, z):
        return self.col(x, z), self.row(y, z)

    def per(self, z):
        return self.cam.per(z + self.dz)

    def local(self, y):
        """The (X, Z) on a level plane y high seen at each pixel, in the thing's own frame."""
        z = self.f * (self.eye - y) / np.maximum(YY + 0.5 - self.h, 0.05)
        return (XX + 0.5 - self.cx) * z / self.f - self.dx, z - self.dz


def quad(cam, pts):
    """The pixels inside a world polygon (X, Y, Z corners) as the camera sees it."""
    return poly([cam.screen(*p) for p in pts])


# ---- sky, marsh, yard

def hammock(T, bumps, foot, seed=5):
    """A far hammock of live oaks on the marsh's edge, dark against the dusk: rounded clumps (column, height in rows, half-width), never flat-topped, the sky's rim on their tops."""
    top = np.full(N, 99.0)
    for x, h, w in bumps:
        dx = (np.arange(N) + 0.5 - x) / w
        top = np.minimum(top, np.where(np.abs(dx) < 1, foot - h * np.sqrt(np.clip(1 - dx * dx, 0, 1)), 99.0))
    top = top + 0.6 * (vn(np.arange(N) / 1.3, 0 * np.arange(N), 1.0, seed) - 0.5)
    on = (YY >= np.round(top)[None, :]) & (YY < foot)
    T.put(on, 'sc_live_oak', whole(0.8 + 0.6 * (vn(XX / 2, YY / 2, 1.0, seed + 1) - 0.5), 2))
    rim = on & ~shifted(on, 0, 1)
    T.put(rim, 'sc_live_oak', 2.0)
    return on


def creek_x(z):
    """The tidal creek's middle (X m) at distance z: it comes in on the left behind the roast and winds away to the horizon there, clear of the heads."""
    pts = [(9.0, -5.0), (16.0, -10.0), (35.0, -6.0), (100.0, -14.0), (400.0, -9.0)]
    return np.interp(z, [a for a, _ in pts], [b for _, b in pts])


def marsh_and_yard(T, cam, P, seed=21):
    """The marsh from the horizon to the yard's edge 9 m away: spartina gone dusky gold, backlit, its tops catching the afterglow, a tidal creek through it holding the sky; then the yard's
    ground, grey sand and shell dust, dark at dusk, and a ragged fringe of grass along its edge. Returns {'marsh', 'yard', 'water'}."""
    h = cam.h
    bank_row = cam.row(0.0, 9.0)
    edge = bank_row + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, seed) - 0.5)
    below = YY + 0.5 > h
    z = cam.f * cam.eye / np.maximum(YY + 0.5 - h, 0.05)
    X = (XX + 0.5 - cam.cx) * z / cam.f
    marsh = below & (YY < edge)
    t = np.clip((YY - h) / max(1.0, bank_row - h), 0, 1)
    tuft = vn(XX / (1.0 + 2.0 * t), YY / (0.5 + 1.0 * t), 1.0, seed)
    T.put(marsh, 'sc_marsh_gold', whole(1.7 + 0.8 * t + 0.9 * (tuft - 0.5) + 1.0 * (tuft > 0.8) + 0.6 * (YY < h + 1), 4))
    # the creek: the sky mirrored about the horizon, a little darker, with level ripples; pluff-mud banks one pixel wide
    d = np.abs(X - creek_x(z))
    half = 2.4 + 0.03 * z
    water = marsh & (d < half)
    mirror = 2 * h - YY - 1
    sky_step = np.interp(mirror, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    rip = vn(XX / 3.5, YY * 2.0, 1.0, seed + 4)
    T.put(water, 'sc_roast_dusk', whole(np.clip(np.maximum(sky_step, 8.2) - 0.8 + 0.6 * (rip > 0.72) - 0.5 * (rip < 0.25), 0, 10), 4))
    mud = marsh & ~water & (d < half + 1.2 + 0.015 * z)
    T.put(mud, 'sc_pluff', whole(1.2 + 0.8 * (vn(XX, YY * 2, 1.0, seed + 5) > 0.6), 2))
    # the yard
    yard = below & (YY >= edge)
    near = np.clip((YY - bank_row) / max(1.0, N - bank_row), 0, 1)
    T.put(yard, 'sc_pluff', whole(2.0 - 0.6 * near + 0.5 * (vn(XX / 2.5, YY / 1.5, 1.0, seed + 6) - 0.5), 2))
    fringe = yard & (YY < edge + 1.5) & (vn(XX / 0.8, YY, 1.0, seed + 7) > 0.45)
    T.put(fringe, 'sc_marsh_gold', whole(1.8 + 0.8 * (vn(XX, YY, 1.0, seed + 8) > 0.6), 2))
    return {'marsh': marsh, 'yard': yard, 'water': water}


# ---- heaps of burlap and oysters

def heap(cam, x0, x1, z0, z1, hfun, base, res=0.012):
    """A low pile on a level surface at height `base`: hfun(X, Z) its height in metres (0 where there is none). Traced back to front, each sample filling its column from the surface up to
    its top. Returns (mask, X, Z, H, slope toward us) per pixel, for the caller's tones."""
    on = np.zeros((N, N), bool)
    PX, PZ, PH, PS = (np.zeros((N, N)) for _ in range(4))
    xs = np.arange(x0, x1, res)
    for zz in np.arange(z1, z0, -res):
        Z = np.full_like(xs, zz)
        H = hfun(xs, Z)
        S = (hfun(xs, Z + 0.03) - hfun(xs, Z - 0.03)) / 0.06
        cols = np.round(cam.col(xs, Z) - 0.5).astype(int)
        tops = np.round(cam.row(base + H, Z) - 0.5).astype(int)
        bots = np.round(cam.row(base, Z) - 0.5).astype(int)
        for c, t, b, x, hh, s in zip(cols, tops, bots, xs, H, S):
            if hh <= 0.004 or not (0 <= c < N):
                continue
            for r in range(max(0, t), min(N - 1, max(t, b)) + 1):
                on[r, c] = True
                PX[r, c], PZ[r, c], PH[r, c], PS[r, c] = x, zz, hh, s
    return on, PX, PZ, PH, PS


def oyster_tones(on, PX, PZ, PH, seed, top_rim=True):
    """Steamed oysters: rough grey-white shells in clusters with dark gaps between, the odd one open with its pale inside, the tops a little lighter where the sky reaches them."""
    cell = vn(PX / 0.045, PZ / 0.045, 1.0, seed)
    fine = vn(PX / 0.02, PZ / 0.02, 1.0, seed + 1)
    st = 4.4 + 2.0 * (cell - 0.5) + 1.0 * (fine - 0.5) + 6.0 * PH
    st = np.where(cell < 0.3, 1.8, st)
    st = np.where((cell > 0.8) & (fine > 0.6), 8.4, st)
    if top_rim:
        rim = on & ~shifted(on, 0, 1)
        st = np.where(rim, st + 0.8, st)
    return st


# ---- the roast

def burlap_h(X, Z):
    """The wet burlap's height over the sheet: low lumps and folds, thinning to the edges and draping a little over the front, turned back in a roll from the near right corner."""
    r = ROAST
    cx_, cz_ = r['x1'] - CORNER[0], r['z0'] + CORNER[1]
    inside = (X > r['x0'] - 0.03) & (X < r['x1'] + 0.01) & (Z > r['z0'] - 0.04) & (Z < r['z1'] - 0.02)
    lump = 0.07 + 0.08 * vn(X / 0.22, Z / 0.18, 1.0, 41) + 0.04 * vn(X / 0.08, Z / 0.1, 1.0, 42)
    edge = np.minimum.reduce([X - r['x0'] + 0.03, r['x1'] - X + 0.01, Z - r['z0'] + 0.04, r['z1'] - Z - 0.02])
    lump = lump * np.clip(edge / 0.1, 0.25, 1)
    gap = (X > cx_) & (Z < cz_)
    roll = 0.07 * np.exp(-(np.maximum(-np.minimum(X - cx_, cz_ - Z), 0) / 0.07) ** 2)
    return np.where(inside & ~gap, lump + roll, 0.0)


def corner_oysters_h(X, Z):
    """The steamed oysters where the burlap is turned back: a low ragged mound of shells on the iron, not a block."""
    r = ROAST
    cx_, cz_ = r['x1'] - CORNER[0], r['z0'] + CORNER[1]
    inside = (X > cx_ + 0.01) & (X < r['x1'] - 0.02) & (Z > r['z0'] + 0.02) & (Z < cz_)
    u = (X - cx_) / (r['x1'] - cx_)
    v = (Z - r['z0']) / (cz_ - r['z0'])
    d = np.hypot((u - 0.5) / 0.55, (v - 0.45) / 0.6) + 0.3 * (vn(X / 0.05, Z / 0.05, 1.0, 44) - 0.5)
    h = 0.065 * np.clip(1 - d, 0, 1) ** 0.6 * (0.6 + 0.8 * vn(X / 0.035, Z / 0.035, 1.0, 49))
    return np.where(inside, h, 0.0)


_STATIC = {}


def roast_static(cam, key):
    """The parts of the roast that never change: burlap, uncovered oysters (as tone arrays)."""
    if ('roast', key) not in _STATIC:
        r = ROAST
        b = heap(cam, r['x0'] - 0.04, r['x1'] + 0.02, r['z0'] - 0.05, r['z1'], burlap_h, r['top'] + 0.01)
        o = heap(cam, r['x1'] - CORNER[0], r['x1'], r['z0'], r['z0'] + CORNER[1], corner_oysters_h, r['top'] + 0.01)
        _STATIC[('roast', key)] = (b, o)
    return _STATIC[('roast', key)]


def roast(T, cam, key, p):
    """The iron sheet on its cinder blocks over the fire: blocks at the front corners and along the near side, the fire in the opening between them, flames licking up past the sheet's lit edge, embers on
    the ground and a log fed in at the front; on the sheet the burlap heap and the uncovered oysters. Returns masks."""
    r = ROAST
    x0, x1, z0, z1, top = r['x0'], r['x1'], r['z0'], r['z1'], r['top']
    breathe = 0.35 * np.cos(2 * np.pi * p / BEATS)
    # under the sheet, seen through the front opening and the side: dark, an ember bed glowing along the ground, the sheet's underside lit warm, and flames rising from the bed in
    # ragged tongues with dark between them (drawn last, as some lick up past the sheet's front edge)
    cavity = quad(cam, [(x0, 0, z0), (x1, 0, z0), (x1, top, z0), (x0, top, z0)]) | quad(cam, [(x1, 0, z0), (x1, 0, z1), (x1, top, z1), (x1, top, z0)])
    gr = cam.row(0.0, z0)
    fx, fy = cam.screen(FIRE[0], FIRE[1], FIRE[2])
    heat = np.exp(-((XX + 0.5 - fx) / 6.5) ** 2 - ((YY + 0.5 - fy) / 4.0) ** 2)
    T.put(cavity, 'sc_fire', whole(np.clip(0.3 + 0.6 * heat + 0.2 * breathe, 0.2, 1.4), 2))
    under = cavity & (np.abs(YY + 0.5 - (cam.row(top, z0) + 0.8)) < 0.5) & (np.abs(XX + 0.5 - fx) < 3.0)
    T.put(under, 'sc_fire', whole(np.clip(1.4 + 0.8 * heat + 0.5 * breathe, 1.0, 2.6), 2))
    bed = cavity & (YY + 0.5 >= gr - 1.4) & (vn(XX / 1.4, YY, 1.0, 55) > 0.3)
    T.put(bed, 'sc_fire', whole(np.clip(2.6 + 2.6 * heat + 0.9 * (vn(XX * 1.5, YY * 1.5, 1.0, 52) - 0.5) + breathe, 2.5, 8), 2))
    for i, (ex, ey) in enumerate([(0.25, 0.2), (0.55, 0.15), (0.75, 0.3), (0.4, 0.42), (0.62, 0.4)]):
        c, rr = cam.screen(x0 + ex * (x1 - x0), 0.0, z0 + ey * 0.6)
        T.dot(c - 0.5, rr - 0.5, 'sc_fire', 6.0 + 1.6 * np.cos(2 * np.pi * (p / 16.0 + 0.37 * i)))
    # the cinder blocks, two courses: at the front's two corners and along the near side
    blocks = np.zeros((N, N), bool)
    faces = []
    for bx0, bx1 in ((x0, x0 + 0.4), (x1 - 0.4, x1)):
        faces.append(('front', quad(cam, [(bx0, 0, z0), (bx1, 0, z0), (bx1, top - 0.01, z0), (bx0, top - 0.01, z0)]), bx0, bx1))
    for bz0, bz1 in ((z0, z0 + 0.4), (z1 - 0.4, z1)):
        faces.append(('side', quad(cam, [(x1, 0, bz0), (x1, 0, bz1), (x1, top - 0.01, bz1), (x1, top - 0.01, bz0)]), bz0, bz1))
    for kind, m, a, b in faces:
        tex = 0.5 * (vn(XX * 1.2, YY * 1.2, 1.0, 53) - 0.5)
        T.put(m, 'sc_tabby', whole((1.6 if kind == 'front' else 1.0) + tex, 2))
        blocks |= m
    inner = blocks & (shifted(cavity & ~blocks, 1, 0) | shifted(cavity & ~blocks, -1, 0))
    T.put(inner, 'sc_lamp', whole(np.clip(0.4 + 0.9 * np.clip((YY + 0.5 - cam.row(top, z0)) / max(1.0, cam.row(0.0, z0) - cam.row(top, z0)), 0, 1) + 0.3 * breathe, 0.4, 2.4), 2))
    T.lift(blocks & ~shifted(blocks, 0, 1), 0.8)
    # one level joint between the courses on each face; no upright joints, so no +
    for kind, m, a, b in faces:
        if kind == 'front':
            jr = cam.row(0.2, z0)
        else:
            c0, c1 = cam.col(x1, a), cam.col(x1, b)
            jr0, jr1 = cam.row(0.2, a), cam.row(0.2, b)
            jr = jr0 + (jr1 - jr0) * (XX + 0.5 - c0) / max(0.5, c1 - c0)
        T.put(m & (np.abs(YY + 0.5 - jr) < 0.5), 'sc_tabby', 1.2)
    # the sheet: its top under the burlap, its front and side edges lit by the fire beneath
    sheet = quad(cam, [(x0, top, z0), (x1, top, z0), (x1, top, z1), (x0, top, z1)])
    T.put(sheet, 'sc_iron', 1.4)
    fr = cam.row(top, z0)
    lip = quad(cam, [(x0 - 0.02, top - 0.03, z0 - 0.01), (x1 + 0.01, top - 0.03, z0 - 0.01), (x1 + 0.01, top + 0.01, z0 - 0.01), (x0 - 0.02, top + 0.01, z0 - 0.01)])
    lip |= sheet & (np.abs(YY + 0.5 - fr) < 0.6)
    T.put(lip, 'sc_iron', whole(3.4 + 1.6 * np.exp(-((XX + 0.5 - fx) / 7.0) ** 2) + 0.5 * breathe, 2))
    side = quad(cam, [(x1, top - 0.03, z0), (x1, top - 0.03, z1), (x1, top + 0.01, z1), (x1, top + 0.01, z0)])
    T.put(side & ~lip, 'sc_iron', 2.6)
    # a log fed in at the front, lying level on the ground, its end glowing
    lc0, lr = cam.screen(x0 + 0.45, 0.06, z0 - 0.28)
    lc1, _ = cam.screen(x0 + 0.72, 0.06, z0 - 0.28)
    log = (YY == int(round(lr - 0.5))) & (XX >= int(round(lc0))) & (XX <= int(round(lc1)))
    log |= shifted(log, 0, -1) & (XX >= int(round(lc0)) + 1) & (XX <= int(round(lc1)) - 1)
    T.put(log, 'sc_bark', 1.6)
    T.put(log & (XX == int(round(lc1))), 'sc_fire', 5.0 + breathe)
    (b_on, BX, BZ, BH, BS), (o_on, OX, OZ, OH, OS) = roast_static(cam, key)
    # the oysters: single shells a pixel or two across, grey-white, with dark gaps between, the odd pale inside
    sh = _hash(XX, YY, 46)
    ost = np.where(sh < 0.33, 1.2, 4.8 + 3.4 * (sh - 0.5))
    ost = np.where(sh > 0.92, 8.2, ost)
    T.put(o_on, 'sc_oyster', whole(ost, 2))
    # the wet burlap: a sagging lumpy heap, dark where it is wettest, soft folds whose tops catch the light in broken bits
    lump = vn(BX / 0.07, BZ / 0.07, 1.0, 47)
    wet = vn(BX / 0.22, BZ / 0.22, 1.0, 48)
    ridge = 1 - np.abs(2 * vn(BX / 0.12, BZ / 0.1, 1.0, 45) - 1)
    bst = 2.5 + 1.2 * np.clip(-BS * 2, 0, 1) - 0.7 * np.clip(BS * 2, 0, 1) + 4.0 * BH + 1.0 * (lump - 0.5) - 0.8 * (wet < 0.4)
    bst = bst + 1.3 * ((ridge > 0.86) & (lump > 0.45)) - 0.9 * (ridge < 0.1)
    brim = b_on & ~shifted(b_on, 0, 1)
    bst = np.where(brim & (lump > 0.4), bst + 0.8, bst)
    T.put(b_on, 'sc_burlap', whole(np.clip(bst, 0.6, 5.0), 2))
    # the flames: a few tongues from the bed, a pixel or two wide, yellow at the root and red at the tip, each rising and falling slowly; some lick past the sheet's edge
    flames = np.zeros((N, N), bool)
    ca, cb = cam.col(x0 + 0.4, z0), cam.col(x1 - 0.4, z0)
    span = cam.row(0.0, z0) - cam.row(top, z0)
    for i, (f, base, ph) in enumerate([(0.18, 0.75, 0.0), (0.5, 1.05, 0.4), (0.82, 0.85, 0.7)]):
        c0 = ca + f * (cb - ca)
        h = int(round(span * base - 1.0 + 1.6 * np.cos(2 * np.pi * (p / 16.0 + ph))))
        for k in range(max(2, h)):
            t = k / max(2, h)
            c = int(np.floor(c0 + 0.5 * t * np.sin(0.6 * k + 2 * np.pi * (ph + p / 32.0))))
            rr = int(round(gr - 2.5 - k))
            cols = (c, c + 1) if t < 0.4 else (c,)
            for cc in cols:
                if 0 <= cc < N and 0 <= rr < N:
                    T.dot(cc, rr, 'sc_fire', 8.2 - 4.6 * t - (0.8 if cc != c else 0.0))
                    flames[rr, cc] = True
    return {'roast': cavity | blocks | sheet | lip | side | b_on | o_on | log | flames, 'blocks': blocks, 'top': b_on}


def fire_glow(T, cam, p, only, reach=14.0, lift=2.2):
    """The fire's light on what lies round it, along each material's own ramp; it breathes with the fire."""
    fx, fy = cam.screen(FIRE[0], 0.0, FIRE[2] - 0.4)
    glow(T, fx, fy, reach, lift * (1 + 0.1 * np.cos(2 * np.pi * p / BEATS)), only=only)


# ---- the table

def table_static(cam, key):
    if ('table', key) not in _STATIC:
        t = TABLE

        def heap_h(X, Z):
            d = np.hypot((X - HEAP[0]) / 0.28, (Z - HEAP[1]) / 0.32)
            h = 0.13 * np.clip(1 - d, 0, 1) ** 0.8 * (0.8 + 0.4 * vn(X / 0.07, Z / 0.07, 1.0, 61))
            for px, pz, pr, ph, s in PILES:
                dd = np.hypot((X - px) / pr, (Z - pz) / (pr * 1.2))
                h = np.maximum(h, ph * np.clip(1 - dd, 0, 1) ** 0.7 * (0.7 + 0.6 * vn(X / 0.05, Z / 0.05, 1.0, s)))
            return np.where((X > t['x0'] + 0.02) & (X < t['x1'] - 0.02), h, 0.0)
        _STATIC[('table', key)] = heap(cam, t['x0'], t['x1'], t['z0'], t['z1'], heap_h, t['top'] + 0.005)
    return _STATIC[('table', key)]


def table_back(T, cam):
    """What lies under and behind the table's top: its shade on the sand, the far legs, the can under the hole."""
    t = TABLE
    under = quad(cam, [(t['x0'], 0, t['z0']), (t['x1'], 0, t['z0']), (t['x1'], 0, t['z1']), (t['x0'], 0, t['z1'])])
    T.lift(under, -0.8)
    for lx in (t['x0'] + 0.05, t['x1'] - 0.05):
        c, r0 = cam.screen(lx, t['top'] - 0.05, t['z1'] - 0.05)
        _, r1 = cam.screen(lx, 0.0, t['z1'] - 0.05)
        T.put(box(int(round(c - 0.5)), int(round(r0)), int(round(c - 0.5)), int(round(r1 - 0.5))), 'sc_wood', 1.8)
    hx, hz, _ = HOLE
    c, rb = cam.screen(hx, 0.0, hz)
    _, rt = cam.screen(hx, 0.62, hz)
    w = cam.per(hz) * 0.22
    can = (np.abs(XX + 0.5 - c) <= w) & (YY + 0.5 >= rt) & (YY + 0.5 <= rb)
    T.put(can, 'sc_steel', whole(2.0 + 0.8 * (XX + 0.5 < c - w + 1.2) - 0.6 * (XX + 0.5 > c + w - 1.2), 2))
    T.put(can & (np.abs(YY + 0.5 - (rt + 1.2)) < 0.5), 'sc_steel', 1.2)
    return under | can


def table_top(T, cam, key):
    """The table's top: plywood catching the sky, its grain running along it; the thin edge at its near end and its left side; the hole in its middle; the oysters heaped at its near end
    and in small piles."""
    t = TABLE
    top = quad(cam, [(t['x0'], t['top'], t['z0']), (t['x1'], t['top'], t['z0']), (t['x1'], t['top'], t['z1']), (t['x0'], t['top'], t['z1'])])
    X, z = cam.local(t['top'])
    grain = vn(X / 0.4, z / 0.06, 1.0, 62)
    T.put(top, 'sc_wood', whole(4.6 + 0.5 * (grain - 0.5) + 0.4 * np.clip((z - 1.0) / 1.5, 0, 1), 2))
    hx, hz, hr = HOLE
    T.put(top & (np.hypot((X - hx) / hr, (z - hz) / (hr * 1.4)) < 1), 'sc_wood', 0.4)
    edge = quad(cam, [(t['x0'], t['top'] - 0.05, t['z0']), (t['x1'], t['top'] - 0.05, t['z0']), (t['x1'], t['top'], t['z0']), (t['x0'], t['top'], t['z0'])])
    er = cam.row(t['top'], t['z0'])
    edge |= (np.abs(YY + 0.5 - (er + 0.5)) < 0.5) & (XX + 0.5 >= cam.col(t['x0'], t['z0'])) & (XX + 0.5 <= cam.col(t['x1'], t['z0']))
    T.put(edge & ~top, 'sc_wood', 2.6)
    lside = quad(cam, [(t['x0'], t['top'] - 0.05, t['z0']), (t['x0'], t['top'] - 0.05, t['z1']), (t['x0'], t['top'], t['z1']), (t['x0'], t['top'], t['z0'])])
    T.put(lside & ~top & ~edge, 'sc_wood', 3.0)
    on, PX, PZ, PH, PS = table_static(cam, key)
    T.put(on, 'sc_oyster', whole(np.clip(oyster_tones(on, PX, PZ, PH, 63), 1.0, 9.0), 2))
    return top | edge | lside | on


def table_front(T, cam):
    """The near legs, in front of everything behind the table: 2 px posts, lit on the fire's side, straight down from the top's edge (no rails, no braces, no crosses)."""
    t = TABLE
    on = np.zeros((N, N), bool)
    for lx in (t['x0'] + 0.05, t['x1'] - 0.05):
        c, r0 = cam.screen(lx, t['top'] - 0.05, t['z0'] + 0.05)
        _, r1 = cam.screen(lx, 0.0, t['z0'] + 0.05)
        c0 = int(round(c - 1.0))
        leg = box(c0, int(round(r0)), c0 + 1, int(round(r1 - 0.5)))
        T.put(leg, 'sc_wood', 2.2)
        T.put(leg & (XX == c0), 'sc_wood', 3.2)
        on |= leg
    return on


# ---- people
# s skin, n skin lit (brow, cheek, chin), N the nose, a the ear, e the eye, h hair, H its rim, u cap, U its rim, c coat, d sleeve, g glove, G glove lit, x knife, o oyster, O its pale inside,
# p trousers, k boots. Every sprite faces left; flip=True faces it right. The fire's side of every figure is rim-lit afterwards. No hair pixel at the back of a head on its eye's row: the ear
# is there, in skin.

def person_ink(skin, hair, coat, glove, trousers, cap=None):
    """A figure's legend: skin on sc_skin (deep brown 1-3, brown 4-5, tan 6-7, fair 8-9), its front lit by the fire (1.2 steps up, the nose 2.0, so a deep brown face stays deep brown);
    hair on sc_hair; coat, glove, trousers and cap as (ramp, step)."""
    lit = 1.2 if skin < 5 else 0.7
    ink = dict(s=('sc_skin', skin), n=('sc_skin', skin + lit), N=('sc_skin', skin + (2.0 if skin < 5 else 1.1)), a=('sc_skin', skin - 0.3), e=('sc_hair', 0.0),
               h=('sc_hair', hair), H=('sc_hair', hair + 1.6),
               c=coat, C=(coat[0], coat[1] + 1.2), d=(coat[0], coat[1] - 0.9),
               g=glove, G=(glove[0], glove[1] + 1.0),
               x=('sc_steel', 5.2), o=('sc_oyster', 4.6), O=('sc_oyster', 8.6),
               p=trousers, P=(trousers[0], trousers[1] + 0.8), k=('sc_steel', 0.6))
    if cap:
        ink.update(u=cap, U=(cap[0], cap[1] + 1.2))
    return ink


# the near shucker, 21 rows
SHUCKER = {
    'hold': ['.....hhh..',
             '....nnnhH.',
             '....nensa.',
             '...Nnssa..',
             '....nnsc..',
             '....ccccc.',
             '....dcccc.',
             '....dcccc.',
             '..xgdcccc.',
             '.oGgdcccc.',
             '....ccccc.',
             '....ccccc.',
             '....ccccc.',
             '....ppppp.',
             '....pp.pp.',
             '....pp.pp.',
             '....pp.pp.',
             '....pp.pp.',
             '....pp.pp.',
             '....pp.pp.',
             '...kkk.kk.'],
}
SHUCKER['pry'] = SHUCKER['hold'][:8] + ['..ggdcccc.', 'xoGddcccc.'] + SHUCKER['hold'][10:]
SHUCKER['open'] = SHUCKER['hold'][:8] + ['.Oggdcccc.', 'oo.ddcccc.'] + SHUCKER['hold'][10:]
SHUCKER['reach'] = SHUCKER['hold'][:7] + ['...ddcccc.', 'Gg..dcccc.', '....dcccc.'] + SHUCKER['hold'][10:]

# the shucker beyond, 13 rows
FAR = {
    'hold': ['..hhh.',
             '.nena.',
             'Nnssa.',
             '.nsc..',
             '.cccc.',
             '.dccc.',
             'xgdcc.',
             'oGccc.',
             '.cccc.',
             '.pppp.',
             '.pp.p.',
             '.pp.p.',
             'kk.kk.'],
}
FAR['pry'] = FAR['hold'][:6] + ['.gdcc.', 'xoGcc.'] + FAR['hold'][8:]
FAR['open'] = FAR['hold'][:6] + ['Ogdcc.', 'o.Gcc.'] + FAR['hold'][8:]
FAR['reach'] = FAR['hold'][:5] + ['.ddcc.', 'Gg.cc.', '..ccc.'] + FAR['hold'][8:]

# the shoveller, 22 rows, facing left; arms, shaft and blade are traced per pose
BODY = {
    'stand': ['...uuU...',
              '..uuuuu..',
              '..nessa..',
              '..NnssH..',
              '...nsc...',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ccccc..',
              '..ppppp..',
              '..pp.pp..',
              '..pp.pp..',
              '..pp.pp..',
              '..pp.pp..',
              '..pp.pp..',
              '..pp.pp..',
              '..pp.pp..',
              '.kkk.kkk.'],
    'bend': ['.........',
             '.uuU.....',
             'uuuuu....',
             'nessa....',
             'NnssHc...',
             '.nccccc..',
             '.cccccc..',
             '..ccccc..',
             '..ccccc..',
             '..ccccc..',
             '..ccccc..',
             '..ccccc..',
             '..ccccc..',
             '..ppppp..',
             '.pp..pp..',
             '.pp..pp..',
             'pp...pp..',
             'pp...pp..',
             'pp....pp.',
             'pp....pp.',
             'pp....pp.',
             'kkk...kkk'],
}
SHOULDER = {'stand': ((3, 6), (5, 6)), 'bend': ((2, 6), (4, 6))}       # near and far shoulder, in the sprite facing left
# the shoveller's story, one entry a slot (two poses): facing, body, rear hand (sprite facing left), the blade's heel (an anchor and an offset; 'front' held toward us while turning),
# loaded, tipped (0 level, 1 tilting, 2 tipped right over)
SHOVEL = [
    ('R', 'stand', (5, 12), ('heap', -3, -1), 1, 1),
    ('R', 'stand', (5, 12), ('heap', -2, -2), 0, 2),
    ('R', 'stand', (5, 12), ('heap', -4, 0), 0, 0),
    ('R', 'stand', (5, 12), ('front', 0, 0), 0, 0),
    ('L', 'stand', (5, 12), ('front', 0, 0), 0, 0),
    ('L', 'stand', (5, 12), ('body', -9, 12), 0, 0),
    ('L', 'bend', (4, 12), ('sheet', 3, -1), 0, 0),
    ('L', 'bend', (4, 12), ('sheet', 0, 0), 0, 0),
    ('L', 'bend', (4, 12), ('sheet', -1, 0), 1, 0),
    ('L', 'bend', (4, 12), ('sheet', 1, -2), 1, 0),
    ('L', 'stand', (5, 12), ('body', -9, 11), 1, 0),
    ('L', 'stand', (5, 12), ('front', 0, 0), 1, 0),
    ('R', 'stand', (5, 12), ('front', 0, 0), 1, 0),
    ('R', 'stand', (5, 12), ('body', 9, 11), 1, 0),
    ('R', 'stand', (5, 12), ('heap', -2, -2), 1, 0),
    ('R', 'stand', (5, 12), ('heap', -3, -2), 1, 1),
]


def line_px(a, b, step=0.2):
    """The pixels along a straight line from a to b (column, row), in order."""
    n = max(1, int(np.hypot(b[0] - a[0], b[1] - a[1]) / step))
    out = []
    for i in range(n + 1):
        q = (int(np.floor(a[0] + (b[0] - a[0]) * i / n)), int(np.floor(a[1] + (b[1] - a[1]) * i / n)))
        if not out or out[-1] != q:
            out.append(q)
    return out


def shoveller(T, slot, x, foot, anchors, ink):
    """The shoveller at a slot of the story: the body sprite, the far arm behind it to the rear hand, the shaft through both hands to the blade, the near arm over it to the front hand,
    gloves on both; the blade loaded with oysters, or tipping them onto the heap. Returns the mask."""
    face, body, rear, (an, ox, oy), loaded, tip = SHOVEL[slot]
    rows = BODY[body]
    w = len(rows[0])
    x0 = int(round(x - w / 2))
    y0 = foot - len(rows) + 1
    flip = face == 'R'

    def at(sx, sy):                            # a place in the sprite facing left, on the panel
        return (x0 + (w - 1 - sx if flip else sx) + 0.5, y0 + sy + 0.5)
    sgn = 1 if flip else -1                    # the way it faces on the panel
    A = at(*rear)
    if an == 'front':
        H = (A[0] + sgn * 2.5, A[1] + 1.0)
    elif an == 'body':
        H = (A[0] + sgn * abs(ox), y0 + oy + 0.5)
    else:
        H = (anchors[an][0] + ox, anchors[an][1] + oy)
    B = (A[0] + 0.4 * (H[0] - A[0]), A[1] + 0.4 * (H[1] - A[1]))
    near_s, far_s = (at(*s) for s in SHOULDER[body])
    on = np.zeros((N, N), bool)

    def put(px, name, step):
        for c, r in px:
            if 0 <= c < N and 0 <= r < N:
                T.dot(c, r, name, step)
                on[r, c] = True
    coat = ink['c']
    put(line_px(far_s, A) + line_px((far_s[0], far_s[1] + 1), (A[0], A[1] + 0.6)), coat[0], coat[1] - 1.2)
    on |= T.sprite(rows, x0, foot, ink, flip=flip)
    u = np.array(H) - np.array(A)
    u = u / max(1e-6, np.hypot(*u))
    shaft = line_px(A, H) if an == 'front' else line_px((A[0] - 1.2 * u[0], A[1] - 1.2 * u[1]), H)
    put(shaft, 'sc_wood', 5.0)
    put(line_px(near_s, B) + line_px((near_s[0] + sgn * 0.6, near_s[1] + 0.8), (B[0], B[1] + 0.6)), coat[0], coat[1] - 0.6)
    put([(int(np.floor(A[0])), int(np.floor(A[1])))], ink['g'][0], ink['g'][1] - 0.8)
    put([(int(np.floor(B[0])), int(np.floor(B[1]))), (int(np.floor(B[0])), int(np.floor(B[1])) + 1)], ink['g'][0], ink['g'][1])
    # the blade: 3 px on along the shaft (tilted down when tipping), 2 rows deep; foreshortened to 2 x 2 when held toward us
    tipp = H
    if an == 'front':
        blade = [(int(np.floor(H[0])) + i, int(np.floor(H[1])) + j) for i in (0, sgn) for j in (0, 1)]
        top_px = blade[:1]
    else:
        ang = np.arctan2(u[1], u[0]) + sgn * (0, 0.6, 1.1)[tip]
        v = np.array([np.cos(ang), np.sin(ang)])
        tipp = (H[0] + 3.2 * v[0], H[1] + 3.2 * v[1])
        blade = line_px(H, tipp) + line_px((H[0], H[1] + 1), (tipp[0], tipp[1] + 1))
        top_px = line_px((H[0] + 0.8 * v[0], H[1] + 0.8 * v[1] - 1), (tipp[0], tipp[1] - 1))
    put(blade, 'sc_steel', 3.4)
    if loaded:
        for i, (c, r) in enumerate(top_px[:3]):
            put([(c, r)], 'sc_oyster', (5.6, 7.4, 4.6)[i % 3])
    if tip == 1:
        put([(int(tipp[0] + sgn * 0.5), int(tipp[1] + 1.5)), (int(tipp[0] - sgn * 0.5), int(tipp[1] + 3))], 'sc_oyster', 6.0)
    elif tip == 2:
        put([(int(tipp[0]), int(tipp[1] + 2))], 'sc_oyster', 5.4)
    return on


def figure(T, rows, x, foot, ink, flip=False):
    """A person from a sprite centred on column x, its last row on row `foot`. Returns its mask."""
    w = max(len(r) for r in rows)
    x0 = int(round(x - w / 2))
    return T.sprite([r.ljust(w, '.') for r in rows], x0, foot, ink, flip=flip)


def rim(T, on, by=0.9):
    """Rim-light a figure's side toward the fire (the left), on its clothes."""
    edge = on & ~shifted(on, 1, 0)
    T.lift(edge & ~T.isa('sc_skin', 'sc_hair', 'sc_oyster', 'sc_steel'), by)


def place(cam, x, z):
    """Where someone standing at (x, z) has their feet: (column, row)."""
    c, foot = cam.screen(x, 0.0, z)
    return c, int(round(foot - 0.5))


# ---- steam

def vnp(x, y, py, seed=0):
    """Value noise in 0..1 whose lattice repeats every `py` cells down y: steam that rises a whole number of cells a loop comes back to where it began."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)

    def hsh(ix, iy):
        return _hash(ix, np.mod(iy, py), seed)
    a, b = hsh(x0, y0), hsh(x0 + 1, y0)
    c, d = hsh(x0, y0 + 1), hsh(x0 + 1, y0 + 1)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


RISE = 21.0                    # px the steam rises a loop: 6 cells of 3.5 px, 12 of 1.75


def steam(im, P, p, vents=()):
    """The plume over the burlap: a soft column round its middle line, ragged with noise that rises a little each pose and repeats once a loop; dense and warm low down where the fire
    lights it, thinner and bluer as it climbs, in six fixed levels. On the face it keeps to the side columns above the clip row."""
    rows = [r for r, _ in P['plume']][::-1]
    cols = [c for _, c in P['plume']][::-1]
    foot = P['plume'][0][0]
    c = np.interp(YY, rows, cols)
    t = np.clip((foot - YY) / foot, 0, 1)                      # 0 at the burlap, 1 at the top
    w0, w1 = P['plume_w']
    w = w0 + (w1 - w0) * t
    off = RISE * p / BEATS
    n = 0.65 * vnp(XX / 3.5, (YY + off) / 3.5, 6, 71) + 0.35 * vnp(XX / 1.75, (YY + off) / 1.75, 12, 72)
    d = (XX + 0.5 - c) / w + 0.35 * (n - 0.5)
    env = np.clip(1 - d * d, 0, 1) * np.clip((foot - YY + 1) / 3.0, 0, 1) * (0.75 + 0.2 * np.clip(t * 4, 0, 1) - 0.5 * t)
    a = np.clip(env * (0.2 + 1.3 * (n - 0.25)), 0, 0.8)
    # wisps leaking from the burlap's folds and edges, a few rows high, drifting into the plume
    for vc, vr in vents:
        dy = vr - (YY + 0.5)
        cx_ = vc + 0.35 * dy
        e = np.exp(-((XX + 0.5 - cx_) / (0.7 + 0.2 * np.maximum(dy, 0))) ** 2) * np.clip(1 - dy / 7.0, 0, 1) * (dy >= 0)
        a = np.maximum(a, np.clip(e * (0.9 * n - 0.1), 0, 0.4))
    q = np.pad(a, 1, mode='edge')                            # a soft 3x3 blur, diagonals included, so no wisp is a small plus
    a = sum(w * q[1 + dy:N + 1 + dy, 1 + dx:N + 1 + dx] for dy, dx, w in
            [(0, 0, 4), (-1, 0, 2), (1, 0, 2), (0, -1, 2), (0, 1, 2), (-1, -1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, 1)]) / 16.0
    if P['clip']:
        cx_, cy_ = P['clip']
        a = a * np.where(YY <= cy_, np.clip((cx_ - XX) / 3.0, 0, 1), 1.0)
    a = np.round(a * 6) / 6
    col = colours('sc_steam', 3.2 + 3.4 * (1 - t))
    return im * (1 - a[..., None]) + col * a[..., None]


# ---- the scene

POSES = ['hold', 'hold', 'pry', 'pry', 'pry', 'open', 'open', 'reach']


def scene(art, p=0):
    P = PLAN[art]
    f, hz, cx = P['cam']
    cam = Camera(f, hz, cx=cx)
    rc, tc = Moved(cam, *P['roast']), Moved(cam, *P['table'])
    T = Tones()
    sky(T, P['sky'], ramp='sc_roast_dusk', glow=P['glow'])
    hammock(T, [(1, 5, 6), (8, 7, 6), (15, 5, 5), (21, 3.5, 5), (26, 2, 4)], cam.h + 1)
    hammock(T, [(57, 2, 5), (63, 3, 5)], cam.h + 1, seed=9)
    ground = marsh_and_yard(T, cam, P)
    shade = table_back(T, tc)
    # beyond the table, the table, the near shucker, the near legs, the roast, the shoveller. The shoveller changes on even poses, the shuckers on odd ones.
    q = p - 1 if p % 2 == 0 else p
    c, foot = place(cam, *P['far'])
    ink = person_ink(6.4, 5.0, ('sc_cloth_teal', 1.2), ('sc_oyster', 6.0), ('sc_steel', 1.6))
    ink.update(h=('sc_steam', 2.2), H=('sc_steam', 3.2))                 # grey hair, darker than the face so the head is no pale ball
    rim(T, figure(T, FAR[POSES[(q // 4 + 3) % 8]], c, foot, ink), 0.6)
    table_top(T, tc, art)
    c, foot = place(cam, *P['shucker'])
    rim(T, figure(T, SHUCKER[POSES[(q // 2) % 8]], c, foot, person_ink(2.4, 0.6, ('sc_cloth_plum', 2.0), ('sc_oyster', 7.0), ('sc_steel', 1.2))))
    table_front(T, tc)
    rs = roast(T, rc, art, p)
    fire_glow(T, rc, p, (ground['yard'] | shade) & ~rs['roast'])
    fire_glow(T, rc, p, rs['blocks'], reach=8.0, lift=0.9)
    anchors = {'sheet': rc.screen(0.42, ROAST['top'] + 0.08, 0.22), 'heap': tc.screen(HEAP[0], TABLE['top'] + 0.16, HEAP[1])}
    c, foot = place(cam, *P['shoveller'])
    ink = person_ink(4.4, 1.0, ('sc_cloth_green', 1.8), ('sc_paper', 4.8), ('sc_denim', 1.2), cap=('sc_cloth_red', 3.0))
    rim(T, shoveller(T, (p // 2) % 16, c, foot, anchors, ink))
    return T


def vents(art):
    """Where steam leaks from the burlap: its front edge, its left side, the fold at the turned-back corner, a hump at the back (column, row)."""
    P = PLAN[art]
    f, hz, cx = P['cam']
    rc = Moved(Camera(f, hz, cx=cx), *P['roast'])
    r = ROAST
    return [rc.screen(x, r['top'] + h, z) for x, h, z in
            [(-0.35, 0.1, 0.02), (0.0, 0.12, 0.05), (-0.58, 0.1, 0.55), (r['x1'] - CORNER[0], 0.14, r['z0'] + CORNER[1]), (-0.15, 0.2, 0.85)]]


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return steam(im, PLAN[art], p, vents(art))


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'roast')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_roast_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 50)) >= 4.55
    skies = {'oyster roast dusk': [(y, pk.shade('sc_roast_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
