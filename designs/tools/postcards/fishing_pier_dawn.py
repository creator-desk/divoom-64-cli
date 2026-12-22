"""fishing-pier-dawn: a long wooden pier runs into a calm green sea at sunrise near Myrtle Beach, anglers small, a laughing gull waiting by a bucket for scraps; South Carolina, on a 64x64 LED panel.

The picture. A long wooden fishing pier near Myrtle Beach at sunrise in November, seen from beside its root: the pier runs from the near right corner out over a calm green sea to one
vanishing point on the horizon, its deck edges straight, a pair of piles at every bent, 5 m apart, each pair smaller than the last. The piles stand in the water under the deck's edge
beams (the two nearest with a soft broken ring of foam a step lighter than the water at the foot); posts on the far edge, half a bay along from them, carry the rail on their tops, and a
low kerb board runs along the near edge: T junctions only, no braces. The deck is boards laid across the pier, their seams wide apart near and closing with distance, gone before they
would shimmer, neighbouring boards a little unlike in tone, with a warm sheen from the sunrise on the left, over a darker edge beam of constant depth. The sun sits on the horizon to the left of
the pier's line, the sky rose overhead and peach to cream gold low down, a few level drifts of cloud lit from below; the sea is green-grey, paler toward the horizon and under the sun,
with soft broad swells rolling in and thin 1-row dashes of the sun's path on the open water. Three anglers in plain clothes stand at the far rail at the size their distance gives them,
fishing off the far side, their rods at unlike angles, each a joined line dark at the hand and lighter at the tip; the line shows only in the cast. On the near planks a laughing gull in winter plumage (white head with a grey smudge behind the
eye, dark grey back, black wingtips, dark bill and legs) waits beside a plain grey bait bucket with a handle, each with a soft shadow on the boards falling to the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat; 32 poses). The nearest angler reels the rig up, swings the rod back and casts, the line flying out and
settling, then rests (poses 10-21); the second reels in, its rod tip dipping every fourth pose; the far one waits. The gull tilts its head (poses 6-9), steps toward the bucket and
stretches up to look into it (12-23), and steps back (24). The swells roll in one wavelength a loop, and the sun's dashes come and go, each held at least four poses.

The face. The sky holds the clock; the horizon is on row 34, and everything that moves is below row 28 or at its foot.

Scale (an adult 1.7 m; rods 2-3 m; the laughing gull 0.45 m from bill to wingtips, about 0.28 m tall standing; the bucket 0.3 m). One pinhole camera per version, level, the eye 1.7 m
above the deck at the pier's root and 1.5 m to the left of its near edge; the deck 4.5 m above the sea and 5 m wide, rails 1.05 m, posts 0.3 m, bents every 5 m out to 330 m. Art: f 56
px a metre at 1 m, horizon row 24, vanishing point column 16. The gull 2.9 m away (20 px a metre, drawn 11 px long, 7 rows with its legs), the bucket 3.1 m (6 x 8 rows with the handle);
the anglers 11 m (5.1 px a metre: 9 rows, rod 12 px = 2.4 m), 17 m (6 rows, rod 7.5 px = 2.3 m) and 29 m (4 rows, rod 4 px = 2.1 m). Face: f 46, horizon row 34, vanishing point
column 14. The gull 2.6 m (10 px, 6 rows), the bucket 2.9 m; the anglers 13.5 m (6 rows, rod 8 px), 20 m (4 rows) and 30 m (3 rows).

The light. The sun just risen, 4 degrees up and about 25 degrees left of the pier's line: the piles' ends facing the camera are against the light (sc_wood 1.4), their sides toward
the sun lit (3.0), the rail's and kerb's tops 6.8 and 6.2 with a warm sheen, the deck top 5.0 warmed toward sc_dawn 8.0, the edge beam 1.8; the far pier fades into the haze over the sea. Ramps: the opener's sc_* (copied from
rainbow_row_morning.py on southcarolina-a), and sc_pier_gull for the gull. The pier is ray-cast from boxes in 4 x 4 samples a pixel; the figures are hand-drawn sprites hidden only by
what stands nearer than them."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fishing-pier-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "The Long Pier", "category": "nature",
        "description": "A long wooden fishing pier runs out into a calm green sea at sunrise near Myrtle Beach: anglers cast from the rail, and a laughing gull waits by a bait bucket for scraps. "
                       "#southcarolina #myrtlebeach #pixelart"}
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


# ---- ramps added for the pier (the rest are the opener's, copied from rainbow_row_morning.py on southcarolina-a)
pk.register_ramps({
    # laughing gull in winter plumage: black wingtips (0-1), dark grey back (2-4), the grey smudge behind the eye (5-6), white (8-10)
    'sc_pier_gull': pk.make_ramp(['#0E0E12', '#2E3238', '#565C66', '#9298A0', '#D6D8D8', '#FFF8F0']),
})


# ---- the pier, measured in metres (X right, Y up from the sea, Z away along the pier)

DECK = 4.5            # the deck's top above the calm sea
EYE = 1.7             # the eye above the deck: a standing adult at the pier's root, beside it
NEAR = 1.5            # the near edge of the deck, to the right of the eye
WIDTH = 5.0           # deck width
BAY = 5.0             # bent spacing: a pair of posts every 5 m
FIRST = 4.0           # the first pair in view
LENGTH = 330.0        # out to the end
RAIL = 1.05           # rail top above the deck
POST = 0.3            # posts 0.3 m square, through the deck to the rail
SUN = np.array([-0.42, 0.07, 0.90])     # the sun low ahead and to the left


def bents():
    z = FIRST
    while z < LENGTH:
        yield z
        z += BAY


def pier_boxes():
    """The pier as boxes (x0, x1, y0, y1, z0, z1, material, seed): at each bent a pair of piles standing in the water under the deck's edge beams; rail posts on the far edge
    half a bay along from the piles, so that no post and pile line up across a beam, and the rail resting on their tops (no braces); a low kerb board along the near edge, the deck of
    boards laid across the pier, and the edge beam under the near edge."""
    out = []
    far = NEAR + WIDTH
    for i, z in enumerate(bents()):
        out.append((NEAR + 0.05, NEAR + 0.05 + POST, -0.8, DECK - 0.5, z - POST / 2, z + POST / 2, 'pile', i))
        out.append((far - 0.05 - POST, far - 0.05, -0.8, DECK - 0.5, z - POST / 2, z + POST / 2, 'pile', i + 500))
        zp = z + BAY / 2
        out.append((far - 0.16, far, DECK, DECK + RAIL, zp - 0.08, zp + 0.08, 'post', i + 1500))
    zp = FIRST - BAY / 2                                                     # the post just behind the first pile pair
    out.append((far - 0.16, far, DECK, DECK + RAIL, zp - 0.08, zp + 0.08, 'post', 1499))
    out.append((far - 0.2, far + 0.02, DECK + RAIL, DECK + RAIL + 0.1, 0.3, LENGTH, 'rail', 0))
    out.append((NEAR, NEAR + 0.12, DECK, DECK + 0.15, 0.3, LENGTH, 'kerb', 0))
    out.append((NEAR, far, DECK - 0.25, DECK, 0.3, LENGTH, 'deck', 0))
    out.append((NEAR - 0.08, NEAR, DECK - 0.5, DECK - 0.02, 0.3, LENGTH, 'beam', 0))
    return out


# (material, face): step of sc_wood. Faces: 'x' the side toward us and the sun, 'z' the end facing us (against the light), 'up' the top, 'down' an underside
WOOD = {('pile', 'x'): 3.0, ('pile', 'z'): 1.4, ('pile', 'up'): 2.4, ('pile', 'down'): 1.0,
        ('post', 'x'): 3.8, ('post', 'z'): 2.0, ('post', 'up'): 4.0, ('post', 'down'): 1.4,
        ('rail', 'x'): 3.6, ('rail', 'z'): 3.0, ('rail', 'up'): 6.8, ('rail', 'down'): 2.0,
        ('deck', 'x'): 1.8, ('deck', 'z'): 1.8, ('deck', 'up'): 5.0, ('deck', 'down'): 1.0,
        ('kerb', 'x'): 3.2, ('kerb', 'z'): 2.6, ('kerb', 'up'): 6.2, ('kerb', 'down'): 1.4,
        ('beam', 'x'): 1.8, ('beam', 'z'): 1.6, ('beam', 'up'): 1.8, ('beam', 'down'): 1.0}
BOARD = 0.55          # deck boards laid across the pier, drawn a little wider than life so that the near ones read at this size


class View:
    """One version's pinhole: f px a metre at 1 m, the horizon on row hz, the pier's vanishing point on column vp; S x S samples a pixel."""

    def __init__(self, f, hz, vp, S=4):
        self.f, self.hz, self.vp, self.S = f, hz, vp, S
        ys, xs = np.mgrid[0:N * S, 0:N * S]
        self.c, self.r = (xs + 0.5) / S, (ys + 0.5) / S
        self.dx, self.dy = (self.c - vp) / f, -(self.r - hz) / f
        self.ye = DECK + EYE

    def col(self, x, z):
        return self.vp + self.f * x / z

    def row(self, y, z):
        return self.hz - self.f * (y - self.ye) / z

    def down(self, a):
        """Samples to pixels: the mean of each S x S block."""
        S = self.S
        return a.reshape(N, S, N, S, *a.shape[2:]).mean((1, 3))


def cast_pier(v):
    """Ray-cast the pier: per sample its depth (inf where the ray misses it) and colour."""
    t = np.full(v.c.shape, np.inf)
    col = np.zeros(v.c.shape + (3,))
    dz = np.ones_like(v.dx)
    with np.errstate(divide='ignore', invalid='ignore'):
        for x0, x1, y0, y1, z0, z1, mat, seed in pier_boxes():
            tx0, tx1 = x0 / v.dx, x1 / v.dx
            ty0, ty1 = (y0 - v.ye) / v.dy, (y1 - v.ye) / v.dy
            tz0, tz1 = z0 / dz, z1 / dz
            enter = np.stack([np.minimum(tx0, tx1), np.minimum(ty0, ty1), np.minimum(tz0, tz1)])
            tn, tf = enter.max(0), np.stack([np.maximum(tx0, tx1), np.maximum(ty0, ty1), np.maximum(tz0, tz1)]).min(0)
            hit = (tn <= tf) & (tn > 0) & (tn < t)
            if not hit.any():
                continue
            axis = enter.argmax(0)
            face = np.where(axis == 0, 0, np.where(axis == 1, np.where(v.dy < 0, 2, 3), 1))
            steps = np.choose(face, [WOOD[(mat, 'x')], WOOD[(mat, 'z')], WOOD[(mat, 'up')], WOOD[(mat, 'down')]])
            if mat in ('post', 'pile'):
                steps = steps + 0.9 * (_hash(seed, 3, 5) - 0.5)          # posts uneven in tone
            sheen = np.zeros_like(steps)
            if mat == 'deck':
                top = face == 2
                zz, xx = tn, v.dx * tn
                rows = v.f * EYE * BOARD / np.maximum(zz, 0.3) ** 2      # rows a board covers here
                board = np.floor(zz / BOARD)
                seen = np.clip((rows - 0.6) / 1.4, 0, 1)                  # neighbouring boards unlike in tone, fading out before they shimmer
                steps = steps + top * 1.4 * (_hash(board, 7, 23) - 0.5) * seen
                seam = ((zz / BOARD) % 1.0) < 0.16
                steps = steps - top * 2.2 * seam * np.clip((rows - 0.9) / 0.8, 0, 1)
                knot = (_hash(board, np.floor(xx / 0.5), 29) > 0.93) & (np.abs((zz / BOARD) % 1.0 - 0.5) < 0.12) & (np.abs((xx / 0.5) % 1.0 - 0.5) < 0.1)
                steps = steps - top * 1.4 * knot * (rows > 1.8)
                # the sunrise sheen from the left, warmest toward the near edge and the far end
                sheen = top * (0.16 + 0.12 * np.clip(1 - (xx - NEAR) / WIDTH, 0, 1) + 0.12 * np.clip(zz / 40.0, 0, 1))
            if mat in ('rail', 'kerb'):
                sheen = (face == 2) * 0.3
            t[hit] = tn[hit]
            c = colours('sc_wood', steps)
            c = c * (1 - sheen[..., None]) + colours('sc_dawn', 8.0) * sheen[..., None]
            col[hit] = c[hit]
    # the far pier fades into the morning haze over the sea
    haze = np.clip(1 - np.exp(-np.where(np.isfinite(t), t, 0) / 150.0), 0, 0.75)[..., None]
    col = col * (1 - haze) + colours('sc_sea', 6.6) * haze
    return t, col


def sky_sea(v, P, p):
    """The sky and the sea, per sample, at pose p: the dawn sky with the sun's glow; the calm green sea with soft broad swells rolling in, one swell's length a loop."""
    sx, sy = P['sun']
    up = v.r < v.hz
    s = np.interp(v.r, [a for a, _ in P['sky']], [b for _, b in P['sky']])
    s = s + P['glow'] * np.exp(-((v.c - sx) / 13.0) ** 2 - ((v.r - v.hz) / 7.0) ** 2)
    for x0, x1, y, th in P.get('clouds', ()):                             # level drifts lit from below
        w = np.clip(np.minimum(v.c - x0, x1 - v.c) / 4.0, 0, 1) * np.clip(1 - np.abs(v.r - y) / th, 0, 1)
        w = w * (vn(v.c, v.r * 3, 5.0, 9) > 0.32)
        s = s + w * (1.6 * np.clip((v.r - y) / th + 0.6, 0, 1) - 0.5)
    im = np.where(up[..., None], colours('sc_dawn', np.clip(s, 0, 9.99)), 0.0)
    # the sea
    zw = v.ye / np.maximum(-v.dy, 1e-4)
    xw = v.dx * zw
    d = np.clip((v.r - v.hz) / 40.0, 0, 1)
    st = 6.3 - 3.2 * d ** 0.6
    st = st + 1.1 * np.exp(-((v.c - sx) / 9.0) ** 2) * (1 - 0.6 * d)        # the sea brightening under the sun
    sw = np.cos(2 * np.pi * (zw / 7.0 + xw / 45.0 + p / BEATS))
    st = st + 0.42 * sw * np.clip(1.4 - zw / 30.0, 0, 1)                 # swells: soft broad bands, fading into the distance
    sea = colours('sc_sea', st)
    warm = 0.22 * np.exp(-((v.c - sx) / 10.0) ** 2) * (1 - 0.5 * d)
    sea = sea * (1 - warm[..., None]) + colours('sc_dawn', 8.6) * warm[..., None]
    im = np.where(up[..., None], im, sea)
    # the sun, its lower rim on the horizon
    r = np.hypot(v.c - sx, (v.r - sy) * 1.05)
    disc = (r < P['sun_r']) & up
    im[disc] = colours('sc_dawn', np.full(disc.sum(), 9.99))
    return im


def sun_path(P, hz, p):
    """The sun's path on the water: thin 1-row dashes on every other row under the sun, each lit a while and then rested, lifting the sea a step or two. {(x, y): lift}."""
    sx = P['sun'][0]
    out = {}
    for y in range(hz + 1, N, 2):
        k = y - hz
        half = 1.0 + 0.3 * k
        for j in range(2):
            ph = int(_hash(y, j, 11) * 8)
            slot = (p + ph) // 4
            h = _hash(y * 7 + j, slot, 13)
            if h < 0.45:
                continue
            ln = 1 + int(_hash(y, slot + j, 17) * (2 + k / 14))
            x0 = int(round(sx + (2 * _hash(y + j, slot, 19) - 1) * half - ln / 2))
            fade = 1.0 if (p + ph) % 4 else 0.5
            lift = (0.7 + 0.6 * (1 - k / 45)) * fade
            for x in range(x0, x0 + ln):
                if 0 <= x < N:
                    out[(x, y)] = max(out.get((x, y), 0), lift)
    return out


# ---- the laughing gull, the bucket and the anglers: hand-drawn sprites, each with its depth (m)

GULL_INK = dict(W=('sc_pier_gull', 9.6), w=('sc_pier_gull', 7.8), v=('sc_pier_gull', 6.6), g=('sc_pier_gull', 5.0), e=('sc_pier_gull', 0.0),
                b=('sc_pier_gull', 1.0), K=('sc_pier_gull', 3.2), j=('sc_pier_gull', 4.2), k=('sc_pier_gull', 0.6), l=('sc_pier_gull', 1.6))
# side view facing left (toward the bucket): white head with the winter smudge behind the eye, dark bill, dark grey back, black wingtips past the tail, dark legs
GULL = {
    'stand': ['..WW.......',
              '.WeWg......',
              'bbWWWvKK...',
              '..WWWjKKkkk',
              '..vWWWwKkk.',
              '...vwwwv...',
              '....l..l...'],
    'tilt': ['b.WW.......',
             '.bWeWg.....',
             '..WWWvKK...',
             '..WWWjKKkkk',
             '..vWWWwKkk.',
             '...vwwwv...',
             '....l..l...'],
    'peer': ['..WWW......',            # neck stretched up to look over the rim into the bucket
             '.bWeWg.....',
             'b..WWv.....',
             '...WWvKK...',
             '..WWWjKKkkk',
             '..vWWWwKkk.',
             '...vwwwv...',
             '....l..l...'],
}
# the same gull and bucket a little farther off on the face: round head with the eye at its front, short bill, sloping grey back, white breast, black tips past the tail, two legs
GULL_FACE = {
    'stand': ['.WWg.......',
              '.eWWvKK....',
              'bWWWjKKkkk.',
              '.vWWwKk....',
              '..vwwv.....',
              '...l.l.....'],
    'tilt': ['bWWg.......',
             '.eWWvKK....',
             '.WWWjKKkkk.',
             '.vWWwKk....',
             '..vwwv.....',
             '...l.l.....'],
    'peer': ['.WWg.......',
             '.eWv.......',
             'bWWvKK.....',
             '.WWWjKKkkk.',
             '.vWWwKk....',
             '..vwwv.....',
             '...l.l.....'],
}
BUCKET_INK = dict(h=('sc_oyster', 5.0), R=('sc_oyster', 7.4), r=('sc_oyster', 5.8), i=('sc_sea', 1.0), B=('sc_oyster', 5.6), d=('sc_oyster', 3.8))
BUCKET_FACE = ['.hhh.',
               'h...h',
               'RiiiR',
               'rRRRd',
               '.BBd.',
               '.BBd.']
BUCKET = ['.hhhh.',
          'h....h',
          'rRRRRr',
          'RiiiiR',
          'rRRRRd',
          '.BBBd.',
          '.BBBd.',
          '.BBdd.']

# anglers seen at their true size: c cap, h hair, s skin, S lit skin, t/T shirt, a arm, j jeans, k shoes
ANGLER_A = ['.cC',      # casting, from the far rail, facing right (out over it), seen from behind and to the left: cap, hair at the back, lit cheek
            'hSs',
            'tTa',
            'tT.',
            'tT.',
            'jj.',
            'jj.',
            'j.j',
            'k.k']
ANGLER_B = ['hs',       # reeling in, facing right
            'Ta',
            'TT',
            'jj',
            'jj',
            'kk']
ANGLER_A6 = ['cS',     # the caster, farther off on the face
             'Ta',
             'TT',
             'jj',
             'jj',
             'kk']
ANGLER_B4 = ['hS',
             'Ta',
             'jj',
             'kk']
ANGLER_C3 = ['hS',
             'TT',
             'jj']
ANGLER_C = ['sh',       # facing left, over the near rail
            'aT',
            'jj',
            'kj']


def ink(skin, shirt, cap=None, hair=('sc_hair', 1.0)):
    out = dict(h=hair, s=('sc_skin', skin), S=('sc_skin', skin + 1.2), t=(shirt[0], shirt[1] - 1.2), T=(shirt[0], shirt[1]), a=('sc_skin', skin + 0.6),
               j=('sc_denim', 1.6), k=('sc_steel', 0.8))
    if cap:
        out.update(c=(cap[0], cap[1]), C=(cap[0], cap[1] + 1.0))
    return out


def line_px(x0, y0, x1, y1):
    """The pixels of a straight 1 px line, in order from its start."""
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    out = []
    for i in range(n):
        q = (int(round(x0 + (x1 - x0) * i / max(1, n - 1))), int(round(y0 + (y1 - y0) * i / max(1, n - 1))))
        if q not in out:
            out.append(q)
    return out


class Canvas:
    """The picture as colours, with the pier's depth and cover per pixel, so that what stands behind a post or the rail is hidden by it."""

    def __init__(self, im, depth, cover):
        self.im, self.depth, self.cover = im, depth, cover

    def seen(self, x, y, z):
        # only what stands clearly nearer hides it: the planks under a figure's feet do not
        return 0 <= x < N and 0 <= y < N and not (self.cover[y, x] > 0.5 and self.depth[y, x] < 0.8 * z)

    def dot(self, x, y, z, rgbv, a=1.0):
        if self.seen(x, y, z):
            self.im[y, x] = self.im[y, x] * (1 - a) + np.asarray(rgbv) * a

    def sprite(self, rows, x0, foot, legend, z, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(int(x0 + i), int(foot - len(rows) + 1 + j), z, colours(*legend[ch]))


# ---- the plan of each version

PLAN = {
    True: dict(
        view=(56.0, 24, 16.0), eye=1.7,
        sky=[(0, 5.0), (10, 6.2), (20, 7.8), (24, 8.6)], glow=1.3,
        sun=(7.0, 21.6), sun_r=2.4,
        clouds=[(-4, 22, 9.0, 1.6), (26, 60, 6.0, 1.3), (2, 14, 16.5, 1.0)],
        gull=dict(x=53, foot=57, z=2.85, rows=GULL, shadow=3), bucket=dict(x=47, foot=54, z=3.1, rows=BUCKET, shadow=3),
        # anglers: (sprite, x, foot, z, ink, rod (hand dx, dy, length px), facing)
        anglers=[dict(rows=ANGLER_A, x=46, foot=33, z=11.0, ink=ink(1.8, ('sc_cloth_teal', 3.0), cap=('sc_cloth_red', 2.8)), hand=(2, -6), rod=12.0, story='cast', face=1),
                 dict(rows=ANGLER_B, x=35, foot=30, z=17.0, ink=ink(7.0, ('sc_cloth_plum', 4.0), hair=('sc_hair', 4.2)), hand=(1, -4), rod=7.5, story='reel', face=1),
                 dict(rows=ANGLER_C, x=28, foot=27, z=29.0, ink=ink(4.4, ('sc_cloth_yellow', 3.6), hair=('sc_hair', 0.6)), hand=(1, -2), rod=4.0, story='still', face=1)],
    ),
    False: dict(
        view=(46.0, 34, 14.0), eye=1.7,
        sky=[(0, 5.0), (16, 6.0), (28, 7.6), (34, 8.6)], glow=1.2,
        sun=(6.0, 31.6), sun_r=2.4,
        clouds=[(-4, 18, 29.6, 1.2), (40, 70, 30.5, 1.0)],
        gull=dict(x=52, foot=62, z=2.6, rows=GULL_FACE, shadow=2), bucket=dict(x=46, foot=59, z=2.9, rows=BUCKET_FACE, shadow=2),
        anglers=[dict(rows=ANGLER_A6, x=34, foot=40, z=13.5, ink=ink(1.8, ('sc_cloth_teal', 3.0), cap=('sc_cloth_red', 2.8)), hand=(1, -4), rod=8.0, story='cast', face=1),
                 dict(rows=ANGLER_B4, x=27, foot=38, z=20.0, ink=ink(7.0, ('sc_cloth_plum', 4.0), hair=('sc_hair', 4.2)), hand=(1, -2), rod=5.0, story='reel', face=1),
                 dict(rows=ANGLER_C3, x=22, foot=37, z=30.0, ink=ink(4.4, ('sc_cloth_yellow', 3.6), hair=('sc_hair', 0.6)), hand=(1, -1), rod=3.5, story='still', face=1)],
    ),
}

# the gull's story: (pose, dx) by pose; it tilts its head, steps toward the bucket, looks in, and steps back
GULL_STORY = [('stand', 0)] * 6 + [('tilt', 0)] * 4 + [('stand', 0)] * 2 + [('stand', -1)] * 2 + [('peer', -1)] * 6 + [('stand', -1)] * 4 + [('stand', 0)] * 8
# the cast, by pose: rod angle (degrees up from level, toward the facing side; over 90 swings back over the head) and the line: 'out', 'short', 'none', 'fly1', 'fly2'
CAST = [(35, 'out')] * 10 + [(50, 'short')] * 3 + [(80, 'none')] * 2 + [(112, 'none')] * 2 + [(70, 'none')] + [(28, 'fly1')] * 2 + [(30, 'fly2')] * 2 + [(35, 'out')] * 10


def rod(cv, a, p, A):
    """An angler's rod and line, drawn behind nothing nearer than the angler."""
    hx, hy = A['x'] + A['hand'][0], A['foot'] + A['hand'][1]
    s = A['face']
    ang, ln = np.radians(a), A['rod']
    bend = 0
    if A['story'] == 'reel':
        bend = 1 if (p // 4) % 2 else 0
    tx, ty = hx + s * ln * np.cos(ang), hy - ln * np.sin(ang) + bend
    # one joined line: sampled finely and spread over the pixels it passes, so a slanting rod has no gaps at its corners; dark at the hand, lighter at the tip
    cover, tone = {}, {}
    n = int(np.hypot(tx - hx, ty - hy) / 0.2) + 1
    for i in range(n + 1):
        u = i / n
        x, y = hx + (tx - hx) * u, hy + (ty - hy) * u
        for X in (int(np.floor(x)), int(np.floor(x)) + 1):
            for Y in (int(np.floor(y)), int(np.floor(y)) + 1):
                w = max(0.0, 1 - abs(x - X)) * max(0.0, 1 - abs(y - Y)) * 0.2 * 1.1
                if w > 0:
                    cover[(X, Y)] = cover.get((X, Y), 0.0) + w
                    tone[(X, Y)] = 0.8 + 1.8 * u
    for (x, y) in sorted(cover):
        a = min(1.0, cover[(x, y)])
        if a > 0.25:
            cv.dot(x, y, A['z'], colours('sc_steel', tone[(x, y)]), a=a)
    return tx, ty


def fishing_line(cv, tip, kind, A):
    """A fine line from the rod's tip, fading as it falls toward the water."""
    tx, ty = tip
    s = A['face']
    if kind in ('none', 'out', 'short'):           # the lines are too fine to see at rest: only the cast's line in flight shows
        return
    if kind == 'short':
        pts = [(tx, ty + 1), (tx, ty + 2)]
    elif kind == 'out':
        pts = [(tx + s * 0.15 * i, ty + i) for i in range(1, 4)]       # hanging nearly straight down to a weight
    elif kind == 'fly1':
        pts = [(tx + s * (1 + i), ty - 1 + 0.12 * i * i) for i in range(0, 6)]
    else:
        pts = [(tx + s * (1 + i * 0.9), ty + 0.3 * i + 0.1 * i * i) for i in range(0, 7)]
    for i, (x, y) in enumerate(pts):
        cv.dot(int(round(x)), int(round(y)), A['z'], colours('sc_foam', 9.0), a=(0.3 if kind == 'out' else 0.5) * (1 - i / len(pts)))


_PIER = {}


def pier(art):
    if art not in _PIER:
        P = PLAN[art]
        v = View(*P['view'])
        t, col = cast_pier(v)
        hit = np.isfinite(t)
        S = v.S
        depth = np.where(hit, t, np.inf).reshape(N, S, N, S).min((1, 3))
        _PIER[art] = (v, hit, col, depth, v.down(hit.astype(float)))
    return _PIER[art]


def foam(cv, v):
    """A soft broken ring of foam where the two nearest piles in view stand in the water: a pixel either side of the foot and a broken run under it, a step or two lighter than the
    water round it, never white."""
    done = 0
    for z in bents():
        y = int(np.floor(v.row(0.0, z)))
        if y >= N - 1:
            continue
        if done == 2:
            break
        done += 1
        L, R = int(np.floor(v.col(NEAR + 0.05, z))), int(np.floor(v.col(NEAR + 0.05 + POST, z) - 0.01))
        ring = [(L - 1, y), (R + 1, y)] + [(x, y + 1) for x in range(L - 1, R + 2) if (x - L) % 3 != 1]
        for x, yy in ring:
            if 0 <= x < N and 0 <= yy < N and cv.cover[yy, x] < 0.5:
                cv.im[yy, x] = cv.im[yy, x] * 0.45 + colours('sc_sea', 6.2) * 0.55


def contact(cv, x0, x1, foot, reach):
    """A soft contact shadow on the boards: under the feet or base from x0 to x1 on row foot, falling to the right, away from the sun, and fading."""
    for x in range(int(x0), int(x1 + reach) + 1):
        f = 1.0 if x <= x1 else max(0.0, 1 - (x - x1) / (reach + 1))
        for dy, k in ((0, 0.42), (1, 0.18)):
            y = foot + dy
            if 0 <= x < N and 0 <= y < N and cv.cover[y, x] > 0.5:
                cv.im[y, x] = cv.im[y, x] * (1 - k * f) + colours('sc_wood', 1.2) * k * f


def scene(art, p=0):
    P = PLAN[art]
    v, hit, col, depth, cover = pier(art)
    bg = sky_sea(v, P, p)
    full = np.where(hit[..., None], col, bg)
    im = v.down(full)
    cv = Canvas(im, depth, cover)
    # the sun's path: thin dashes on the open water
    pale = colours('sc_sea', 9.0) * 0.6 + colours('sc_dawn', 9.4) * 0.4
    for (x, y), lift in sun_path(P, v.hz, p).items():
        if cover[y, x] < 0.2:
            im[y, x] = im[y, x] * (1 - 0.2 * lift) + pale * 0.2 * lift
    foam(cv, v)
    for A in P['anglers']:
        cv.sprite(A['rows'], A['x'], A['foot'], A['ink'], A['z'], flip=False)
        if A['story'] == 'cast':
            a, kind = CAST[p]
        elif A['story'] == 'reel':
            a, kind = 62, 'out'
        else:
            a, kind = 24, 'out'
        tip = rod(cv, a, p, A)
        fishing_line(cv, tip, kind, A)
    g, B = P['gull'], P['bucket']
    pose, dx = GULL_STORY[p]
    contact(cv, B['x'] + 1, B['x'] + len(B['rows'][0]) - 2, B['foot'], B['shadow'])
    feet = [i for i, ch in enumerate(g['rows'][pose][-1]) if ch == 'l']
    contact(cv, g['x'] + dx + feet[0] - 1, g['x'] + dx + feet[-1] + 1, g['foot'], g['shadow'])
    cv.sprite(B['rows'], B['x'], B['foot'], BUCKET_INK, B['z'])
    cv.sprite(g['rows'][pose], g['x'] + dx, g['foot'], GULL_INK, g['z'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pier')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dawn', i / 10))) for t in TEXT for i in range(49, 101)) >= 4.55
    skies = {'long pier sunrise': [(y, pk.shade('sc_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
