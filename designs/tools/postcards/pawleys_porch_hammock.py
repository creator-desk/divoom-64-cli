"""pawleys-porch-hammock: a rope hammock sways on a screened porch on Pawleys Island facing the marsh at dusk, a cat curled in it, egrets flying home over the marsh; South Carolina, on a
64x64 LED panel.

The picture. Inside a screened porch on the creek side of Pawleys Island, looking west across the salt marsh just after sunset. Two white-painted porch posts stand at the sides on a
low knee wall with a plain cap rail below the hammock; between and beyond them the screen is one faint even veil over the view, with no grid drawn. Out there the sky goes from violet-blue overhead to coral
over the mainland's low dark treeline, a few level cloud drifts lit rose from below; the marsh runs gold under the afterglow far off and violet near, a tidal creek winding through it with
the sky in it. In the porch a cream rope hammock hangs between the posts from an eye hook in each, a fan of strings from each hook's ring to a wooden spreader bar, and between the bars the
open diamond net sags in a long curve, darker in its hollow. A grey tabby cat sleeps curled in the hollow, small: its back a smooth arc, one pair of ears with a gap, its tail wrapped round
to the front. The porch floor is grey boards in the shade.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The hammock sways slowly, once a loop, about the line through its hooks: the bed swings toward us and back,
its spreader bars tilting with it and the cat riding in it. Three great egrets fly home across the dusk in a loose line, wings beating slowly in three hand-drawn poses, and pass out of the
picture; the sky is then empty until they come round again. Halfway through, while the sky is empty, the cat's tail tip lifts and settles. Frame 0: the egrets in the middle of the view.

The face. The sky holds the clock; the posts stand in the side columns, the hooks and everything that moves below row 28.

Scale (the cat 0.45 m long curled and 0.2 m high; a great egret 1.0 m long, 1.3 m across the wings; the hammock 2 m between its spreaders, hung 0.58 m above the floor at its lowest, the knee wall 0.42 m; porch
posts 2.4-2.7 m). One pinhole camera per version, the eye 1.7 m above the porch floor and level, looking a little down into the hammock, the porch floor 2.6 m above the marsh. Art: f = 44 px a metre at 1 m, horizon on row 30;
the posts, the knee wall and the hammock's hook line 2.6 m away (16.9 px a metre: the bed 34 px between its spreaders, the cat 8 px long and 3-4 rows high, hooks 3.2 m apart on 54
columns); the egrets 8-11 m out (5.5-4.0 px a metre: 7-8 px long with their trailing legs, 3-4 rows). Face: f = 38, horizon on row 36, the hook line 2.7 m away (14.1 px a metre: the cat
7 px), the egrets 9-12 m out.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pawleys-porch-hammock'
FRAMES, SPEED = 48, 200
META = {"title": "Porch Hammock", "category": "creative",
        "description": "A rope hammock sways on a screened porch on Pawleys Island at dusk, a cat curled asleep in it, while egrets fly home low over the gold and violet marsh. "
                       "#southcarolina #pawleysisland #pixelart"}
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



def glow(T, x, y, reach, lift, only=None):
    """Light from a lamp or fire at (x, y) lifting what lies round it along its own ramp by up to `lift` steps; only: a mask it may fall on."""
    d = np.hypot(XX - x, (YY - y) * 1.3)
    up = lift * np.exp(-(d / reach) ** 2)
    on = d < 2.5 * reach
    if only is not None:
        on &= only
    T.lift(on, up)


# ---- this design's own ramps (the opener's palette names a rope, a cat, an egret and a screen but has no ramp for them yet)
pk.register_ramps({
    # the hammock's rope: violet-brown in the porch's shade (0-3), tan (4-5), cream (6-8), the rim the afterglow lights (9-10)
    'sc_porch_rope': pk.make_ramp(['#1E161E', '#443230', '#745E4E', '#A28A72', '#CCB896', '#F2E4C6']),
    # the cat: a grey tabby, charcoal in the shade (0-2), grey-brown (3-5), its warm rim (6-8)
    'sc_porch_cat': pk.make_ramp(['#100E14', '#242026', '#403639', '#645850', '#92806C', '#C4B298']),
    # great egret white, cooled by the dusk: violet shade (0-4), lilac white (6-8), warm white (9-10)
    'sc_porch_egret': pk.make_ramp(['#34324E', '#625E7E', '#948EAA', '#C4BCCC', '#E8E0E2', '#FFFAF0']),
    # the marsh at dusk, as the afterglow leaves it: violet near (1-3), mauve and rose-brown (4-5), spartina gold far off under the glow (6-8)
    'sc_porch_marsh': pk.make_ramp(['#16121E', '#30243A', '#563E56', '#84604E', '#B68A48', '#E0BC6C']),
    # white porch paint in the dusk shade: violet-grey (0-4), pale where the sky lights it (6-10)
    'sc_porch_paint': pk.make_ramp(['#14121E', '#2A2636', '#464056', '#6C667C', '#A09AAA', '#DCD8DC']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold',
        'sc_porch_marsh')   # quarter steps

# the screen: what is seen through it is mixed this far toward its own dim grey, evenly, with no grid
VEIL, VEIL_MIX = np.array(rgb('#201E2C'), float), 0.16

# ---- the porch, in metres: the eye 1.5 m above the floor, the marsh 2.6 m below the floor
EYE, DOWN = 1.7, 2.6
RAIL_Y = 0.42                  # the low knee wall's cap, under the hammock's lowest point
HOOK_X, HOOK_Y = 1.6, 1.85     # eye hooks in the posts' inner faces
RING_DROP = 0.12               # the ring hangs this far under its hook
BAR_X, BAR_Y, BAR_W = 1.0, 1.02, 0.9   # the spreader bars: 2 m apart, 0.9 m long, across the bed
SAG, DIP, CINCH = 0.32, 0.12, 0.25      # the edges sag 0.32 m, the middle dips 0.12 m more, the bed narrows by a quarter in the middle under the weight
SWAY = np.radians(11.0)        # the swing's reach either way about the hook line

PLAN = {
    True: dict(cam=(44.0, 30), z=2.6, post_w=4,
               sky=[(0, 2.8), (10, 4.0), (20, 5.6), (30, 8.8)], glow=(20, 29, 15, 0.9),
               clouds=[(30, 61, 9, 1.0, 4), (1, 22, 15, 1.4, 5), (40, 63, 20, 0.8, 6)],
               creek=[(1, 46, 0.8), (2.5, 52, 1.6), (4.5, 42, 2.4), (7, 28, 3.4), (10, 22, 4.2), (14, 33, 5.6), (18, 47, 7.0), (22, 56, 9.0)],
               birds=[('big', 30, 21, 0), ('mid', 41, 18, 2), ('small', 52, 23, 4)],
               cat='art'),
    False: dict(cam=(38.0, 36), z=2.7, post_w=3,
                sky=[(0, 2.6), (14, 3.6), (26, 5.0), (36, 8.6)], glow=(22, 35, 14, 0.9),
                clouds=[(0, 11, 13, 0.8, 4), (52, 63, 21, 0.9, 5)],
                creek=[(1, 46, 0.8), (2.5, 51, 1.4), (4.5, 42, 2.2), (7, 29, 3.2), (10, 24, 4.0), (13, 34, 5.2), (16, 46, 6.6), (20, 54, 8.4)],
                birds=[('mid', 28, 31, 0), ('small', 38, 30, 2), ('small', 48, 32, 4)],
                cat='face'),
}


def cam_of(P):
    f, h = P['cam']
    return Camera(f, h, eye=EYE)


# ---- outside, seen through the screen

def clouds(T, drifts, seed=5):
    """Level cloud drifts (x0, x1, row, thickness px, seed) with ragged ends: mauve above, lit rose underneath by the glow below the horizon."""
    for x0, x1, y, th, s in drifts:
        t = (XX - x0) / max(1, x1 - x0)
        edge = np.clip(np.minimum(t, 1 - t) * 6, 0, 1) * (0.55 + 0.45 * vn(XX / 3.0, 0 * XX, 1.0, s))
        top = y - th * edge - 0.4 * (vn(XX / 2.0, 0 * XX + 3, 1.0, s + 1) - 0.5)
        on = (YY + 0.5 > top) & (YY - 0.5 < y + 0.6 * edge) & (edge > 0.25)
        under = on & (YY >= y)
        T.lift(on & ~under, -0.6)
        T.lift(under, 0.9)


def treeline(T, H, seed=7):
    """The mainland's woods along the horizon, far across the marsh: rounded clumps of unlike height with a few pine tops, a dark violet silhouette against the glow."""
    x = np.arange(N, dtype=float)
    bumps = [(2, 1.4, 3.0), (8, 2.2, 3.6), (14, 1.6, 2.8), (21, 2.6, 4.0), (27, 1.2, 2.6), (33, 2.0, 3.4), (40, 2.8, 4.2), (46, 1.5, 2.8), (52, 2.3, 3.6), (59, 1.7, 3.2)]
    h = np.full(N, 0.6) + 0.5 * vn(x / 1.5, 0 * x, 1.0, seed)
    for c, a, w in bumps:
        h = np.maximum(h, a * np.sqrt(np.clip(1 - ((x - c) / w) ** 2, 0, 1)) + 0.3 * vn(x, 0 * x + 5, 1.0, seed))
    return H - h


def marsh_and_creek(T, cam, P, rail_row, seed=21):
    """The salt marsh from the horizon to the rail: spartina gold far off under the afterglow, violet near, in soft drifts finer far off; a tidal creek winding out across it with the
    dusk sky in it, a dark bank of pluff mud under its far edge."""
    H = cam.h
    on = (YY > H) & (YY <= rail_row)
    d = np.maximum(YY + 0.5 - H, 0.3)
    Z = cam.f * (EYE + DOWN) / d                     # the marsh's distance on each row
    far = np.clip(np.log(Z / 12.0) / np.log(600 / 12.0), 0, 1)
    gx, gy, gr, gl = P['glow']
    under_glow = np.exp(-((XX - gx) / 26.0) ** 2)
    tuft = vn(XX / (0.8 + 2.4 * (1 - far)), YY / (0.5 + 1.2 * (1 - far)), 1.0, seed)
    step = 3.2 + 3.8 * far ** 0.7 + 1.3 * under_glow * far + 1.0 * (tuft - 0.5)
    T.put(on, 'sc_porch_marsh', whole(np.clip(step, 1.2, 8.4), 4))
    # the creek: a winding channel drawn on the screen, out from the far right, across, and toward us at the left; (row below the horizon, centre column, width px)
    path = P['creek']
    dr = YY + 0.5 - H
    mid = np.interp(dr, [q[0] for q in path], [q[1] for q in path])
    half = 0.5 * np.interp(dr, [q[0] for q in path], [q[2] for q in path])
    meander = 0.6 * (vn(YY / 2.0, 0 * YY, 1.0, seed + 2) - 0.5)
    water = on & (np.abs(XX + 0.5 - mid - meander) < np.maximum(half, 0.6)) & (dr > 2.0)
    sky_s = np.interp(2 * H - YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    ripple = vn(XX / 3.0, YY * 1.6, 1.0, seed + 5)
    T.put(water, 'sc_dusk', whole(np.clip(sky_s - 0.5 + 0.8 * under_glow + 0.7 * (ripple - 0.5), 2.0, 9.4), 4))
    return on, water


def outside(P):
    """What lies beyond the screen, as colour: sky, clouds, the far woods, the marsh and its creek, softened a little (the screen's veil comes later, over the birds too)."""
    cam = cam_of(P)
    T = Tones()
    sky(T, P['sky'], ramp='sc_dusk', glow=P['glow'])
    clouds(T, P['clouds'])
    marsh_and_creek(T, cam, P, rows(P)['rail'] + 1)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the woods: each pixel covered by the share of it under the skyline, so the crowns' tops are round, not stepped
    top = treeline(T, cam.h)[None, :]
    cover = np.clip(YY + 1.0 - top, 0, 1) * (YY <= cam.h)
    wood = colours('sc_dusk', 1.2 + 0.4 * np.clip((YY - top) / 3.0, 0, 1))
    im = im * (1 - cover[..., None]) + wood * cover[..., None]
    soft = im.copy()
    soft[1:-1] = (im[:-2] + 2 * im[1:-1] + im[2:]) / 4
    soft[:, 1:-1] = (soft[:, :-2] + 2 * soft[:, 1:-1] + soft[:, 2:]) / 4
    below = (YY > cam.h)[..., None]                   # soften the marsh only: the sky's drifts and the woods stay crisp
    return np.where(below, 0.7 * im + 0.3 * soft, im)


# ---- the porch

def rows(P):
    """The rows the porch's parts fall on in a version."""
    cam = cam_of(P)
    z = P['z']
    return dict(rail=int(round(cam.row(RAIL_Y, z))), floor=int(round(cam.row(0.0, z))),
                hook_l=cam.col(-HOOK_X, z), hook_r=cam.col(HOOK_X, z), hook_row=cam.row(HOOK_Y, z))


def posts(P):
    """The two posts' columns: each stands with its inner face just outside its hook."""
    R = rows(P)
    w = P['post_w']
    left = int(round(R['hook_l'] - 0.5)) - w + 1, int(round(R['hook_l'] - 0.5))
    right = int(round(R['hook_r'] + 0.5)), int(round(R['hook_r'] + 0.5)) + w - 1
    return left, right


def porch(P):
    """The porch in its shade: the posts standing on the knee wall's cap (T junctions only: below the cap a post is the wall itself), the wall, the grey board floor running
    into the room toward us. Returns (Tones, the screen's opening as a mask)."""
    cam = cam_of(P)
    R = rows(P)
    T = Tones()
    rail, floor = R['rail'], R['floor']
    (l0, l1), (r0, r1) = posts(P)
    post = (box(l0, 0, l1, rail - 1) | box(r0, 0, r1, rail - 1))
    T.put(post, 'sc_porch_paint', whole(2.6 + 0.3 * (YY / rail), 2))
    T.put(box(l1, 0, l1, rail - 1) | box(r0, 0, r0, rail - 1), 'sc_porch_paint', whole(4.0 + 0.4 * (YY / rail), 2))   # the faces toward the opening catch the afterglow
    T.put(box(l0, 0, l0, rail - 1) | box(r1, 0, r1, rail - 1), 'sc_porch_paint', 1.8)
    # the cap rail, lit along its top by the sky, its shade under it, then the wall
    T.put(box(0, rail, N - 1, rail), 'sc_porch_paint', 5.2)
    T.put(box(0, rail + 1, N - 1, rail + 1), 'sc_porch_paint', 1.6)
    wall = box(0, rail + 2, N - 1, floor - 1)
    T.put(wall, 'sc_porch_paint', whole(3.2 - 0.6 * (YY - rail) / max(1, floor - rail) + 0.25 * (vn(XX / 2.0, YY / 6.0, 1.0, 3) - 0.5), 2))
    T.put(box(0, floor - 1, N - 1, floor - 1), 'sc_porch_paint', 1.4)        # the baseboard's shade
    # the floor: boards running toward us, seams converging on the horizon's middle, a little sky on the far boards
    fl = YY >= floor
    Z = cam.f * EYE / np.maximum(YY + 0.5 - cam.h, 0.3)
    X = (XX + 0.5 - cam.cx) * Z / cam.f
    seam = np.abs(((X / 0.14) % 1.0) - 0.5) > 0.5 - 0.09 * Z / 1.0 / 2.0
    tone = 1.8 + 1.2 * np.clip((Z - 1.2) / (P['z'] - 1.2), 0, 1) - 0.5 * seam + 0.3 * (vn(XX / 2.0, YY / 1.0, 1.0, 9) - 0.5)
    T.put(fl, 'sc_wood', whole(np.clip(tone, 0.4, 4), 2))
    opening = (YY < rail) & ~post
    return T, opening


# ---- the hammock

def swing(P, th):
    """The hammock at swing angle th (radians, positive toward the screen), turned about the line through its hooks."""
    z = P['z']
    c, s = np.cos(th), np.sin(th)

    def turn(Y, Z):
        return HOOK_Y - RING_DROP + (Y - HOOK_Y + RING_DROP) * c - (Z - z) * s, z + (Y - HOOK_Y + RING_DROP) * s + (Z - z) * c
    return turn


def bed_samples(P, th, nu=760, nv=150):
    """Points on the bed with their tone on the rope ramp, kept only where a cord is: (X, Y, Z, step). The net is a diamond mesh of cords running slantwise from bar to bar, laid along
    the sag; three long cords run the whole length (the two edges and the middle), and the hollow is darker."""
    turn = swing(P, th)
    u = np.linspace(-1, 1, nu)[:, None] * np.ones((1, nv))
    v = np.ones((nu, 1)) * np.linspace(-1, 1, nv)[None, :]
    hw = BAR_W / 2 * (1 - CINCH * (1 - u ** 2))
    X = u * BAR_X
    Zl = P['z'] + v * hw
    Y = BAR_Y - SAG * (1 - u ** 2) - DIP * (1 - v ** 2) * (1 - u ** 2) ** 0.8
    Y, Z = turn(Y, Zl)
    s, t = X / 0.24, v * 2.0                      # the mesh: about 0.24 m a diamond along the bed, four across it
    d1, d2 = (s + t) % 1.0, (s - t) % 1.0
    mesh = (np.minimum(d1, 1 - d1) < 0.11) | (np.minimum(d2, 1 - d2) < 0.11)
    long_cord = (np.abs(np.abs(v) - 0.97) < 0.03) | (np.abs(v) < 0.04)
    cord = mesh | long_cord
    hollow = (1 - v ** 2) * (1 - u ** 2)
    step = np.where(v > 0, 5.2, 4.4) - 1.2 * hollow
    step = np.where(long_cord & (v > 0.5), 6.8, np.where(long_cord & (v < -0.5), 6.0, step))
    step = np.where(long_cord & (np.abs(v) < 0.1), step + 0.4, step)
    near_edge = (v < -0.94)
    return X[cord], Y[cord], Z[cord], step[cord], near_edge[cord]


def strings(P, th, side):
    """The fan of strings from one hook's ring to its spreader bar, and the bar: world points (X, Y, Z, step, kind)."""
    turn = swing(P, th)
    z = P['z']
    hx, ry = side * HOOK_X, HOOK_Y - RING_DROP
    out = []
    for w in (-BAR_W / 2, 0.0, BAR_W / 2):
        by, bz = turn(BAR_Y, z + w)
        for a in np.linspace(0, 1, 160):
            out.append((hx + (side * BAR_X - hx) * a, ry + (by - ry) * a, z + (bz - z) * a, 3.8, 'string'))
    for a in np.linspace(-1, 1, 120):
        by, bz = turn(BAR_Y, z + a * BAR_W / 2 * 1.08)
        out.append((side * BAR_X, by, bz, 4.2 + 1.2 * (a < 0), 'bar'))
    for a in np.linspace(0, 1, 30):                 # the short rope from the hook to its ring
        out.append((hx, HOOK_Y - RING_DROP * a, z, 4.2, 'string'))
    return out


SS = 4                          # samples a pixel, each way, for the hammock's soft edges


def raster(cam, X, Y, Z, step, ramp, width=1):
    """World points into colour and cover at the panel's size: each lands on a fine grid (SS x SS a pixel), the nearest wins there, and each pixel takes the mean colour of its fine
    cells and the share of them covered. width: fine cells a point covers each way. Returns (rgb, cover, nearest depth)."""
    c = (cam.cx + cam.f * np.asarray(X) / np.asarray(Z)) * SS
    r = (cam.h - cam.f * (np.asarray(Y) - cam.eye) / np.asarray(Z)) * SS
    col = colours(ramp, whole(np.asarray(step, float), 2))
    ci, ri = np.floor(c).astype(int), np.floor(r).astype(int)
    G = N * SS
    cc = np.concatenate([ci + dx for dx in range(width) for dy in range(width)])
    rr = np.concatenate([ri + dy for dx in range(width) for dy in range(width)])
    cs = np.concatenate([col] * (width * width))
    zs = np.concatenate([np.asarray(Z, float)] * (width * width))
    ok = (cc >= 0) & (cc < G) & (rr >= 0) & (rr < G)
    pix, cs, zs = rr[ok] * G + cc[ok], cs[ok], zs[ok]
    order = np.lexsort((pix, zs))                    # nearest first, ties by place
    pix, cs, zs = pix[order], cs[order], zs[order]
    _, first = np.unique(pix, return_index=True)
    fine = np.zeros(((N * SS) ** 2, 3))
    cover = np.zeros((N * SS) ** 2)
    depth = np.full((N * SS) ** 2, np.inf)
    fine[pix[first]] = cs[first]
    cover[pix[first]] = 1.0
    depth[pix[first]] = zs[first]
    fine, cover, depth = fine.reshape(N, SS, N, SS, 3), cover.reshape(N, SS, N, SS), depth.reshape(N, SS, N, SS)
    a = cover.mean(axis=(1, 3))
    rgb_ = fine.sum(axis=(1, 3)) / np.maximum(cover.sum(axis=(1, 3)), 1)[..., None]
    return rgb_, a, depth.min(axis=(1, 3))


def over(im, rgb_, a):
    return im * (1 - a[..., None]) + rgb_ * a[..., None]


# the cat, curled asleep, seen from the side: its head at the left tucked low with one pair of ears and a gap between them, the back a smooth arc, the tail wrapped round the front
# to its tip under the chin. e ear, h head, b body, r the back's rim (the sky lights it), t tail, T the tail's tip
CAT = {
    'art': {'still': ['.e.e.....',
                      '.hhhrrrr.',
                      'hhhbbbbbr',
                      'Tttttbbbb'],
            'flick': ['.e.e.....',
                      'Thhhrrrr.',
                      'thhbbbbbr',
                      '.ttttbbbb']},
    'face': {'still': ['e.e.....',
                       'hhhrrrr.',
                       'hhbbbbbr',
                       'Ttttbbbb'],
             'flick': ['e.e.....',
                       'Thhrrrr.',
                       'thbbbbbr',
                       '.tttbbbb']},
}
CAT_INK = dict(e=('sc_porch_cat', 2.0), h=('sc_porch_cat', 2.6), b=('sc_porch_cat', 3.4), r=('sc_porch_cat', 4.2), t=('sc_porch_cat', 2.2), T=('sc_porch_cat', 3.0))

# the egrets, flying left: three sizes, each in three poses (wings raised, level, down); w wing lit, W wing in shade, b body, h head, y the yellow bill, n the neck's tucked S
# hanging under it, L the black legs trailing behind. The body's row is listed with each pose, so poses line up.
EGRET = {
    'big': {'up': (['...ww...', '...Www..', 'yhbbbbLL', '.n......'], 2),
            'mid': (['..wwww..', 'yhbbbbLL', '.n......'], 1),
            'down': (['yhbbbbLL', '.nwwW...', '...ww...'], 0)},
    'mid': {'up': (['..ww...', '..Www..', 'yhbbbLL', '.n.....'], 2),
            'mid': (['..www..', 'yhbbbLL', '.n.....'], 1),
            'down': (['yhbbbLL', '.nwW...', '..ww...'], 0)},
    'small': {'up': (['..w...', '..Ww..', 'yhbbLL'], 2),
              'mid': (['.www..', 'yhbbLL'], 1),
              'down': (['yhbbLL', '..wW..', '..w...'], 0)},
}
EGRET_INK = dict(w=('sc_porch_egret', 8.6), W=('sc_porch_egret', 6.4), b=('sc_porch_egret', 9.0), h=('sc_porch_egret', 9.4), n=('sc_porch_egret', 7.6),
                 y=('sc_hickory', 6.0), L=('sc_porch_cat', 0.6))
WINGS = ['up', 'up', 'mid', 'down', 'down', 'mid']     # one slow beat over six poses
FLY = 5                                                # px a pose, to the left: a 160-column lap a loop


def egrets(P, p):
    """The egrets at pose p into their own Tones: each flies left at FLY px a pose on its own row, its wings a beat of six poses at its own phase."""
    E = Tones()
    lap = FLY * BEATS
    for size, x0, row, phase in P['birds']:
        x = (x0 - FLY * p + 24) % lap - 24
        rows_, body = EGRET[size][WINGS[(p + phase) % len(WINGS)]]
        E.sprite(rows_, x, row + len(rows_) - 1 - body, EGRET_INK)
    return E


def sway_at(p):
    return SWAY * np.sin(2 * np.pi * p / BEATS)


def flick_at(p):
    """The cat's tail tip lifts for three poses halfway round the loop, while the sky is empty."""
    return 15 <= p <= 17


def scene(art, p=0):
    P = PLAN[art]
    cam = cam_of(P)
    im = OUTSIDE[art].copy()
    E = egrets(P, p)
    E.lay(im)
    im = im * (1 - VEIL_MIX) + VEIL * VEIL_MIX             # the screen, one even veil over everything beyond it
    T, opening = porch(P)
    inside = np.zeros((N, N, 3))
    T.lay(inside)
    im = np.where(opening[..., None], im, inside)
    th = sway_at(p)
    # the strings, bars and hooks
    for side in (-1, 1):
        pts = strings(P, th, side)
        for kind, w in (('string', 2), ('bar', 4)):
            q = [a for a in pts if a[4] == kind]
            rgb_, a, _ = raster(cam, [a[0] for a in q], [a[1] for a in q], [a[2] for a in q], [a[3] for a in q], 'sc_porch_rope' if kind == 'string' else 'sc_wood', width=w)
            im = over(im, rgb_, np.clip(a * (1.0 if kind == 'bar' else 1.8), 0, 1))
    R = rows(P)
    for hx in (R['hook_l'], R['hook_r']):
        x, y = int(np.floor(hx)), int(round(R['hook_row']))
        im[y, x] = colours('sc_iron', 1.0)
    # the bed: its far part, the cat, then the part nearer than the cat over it
    X, Y, Z, st, edge = bed_samples(P, th)
    turn = swing(P, th)
    cy, cz = turn(BAR_Y - SAG - DIP, P['z'])
    rgb_, a, _ = raster(cam, X, Y, Z, st, 'sc_porch_rope', width=1)
    im = over(im, rgb_, np.clip(a * 1.5, 0, 1))
    # the cat on the bed's floor, then the near edge's cord again over its lowest row
    rows_ = CAT[P['cat']]['flick' if flick_at(p) else 'still']
    C = Tones()
    C.sprite(rows_, int(round(cam.col(0.06, cz) - len(rows_[0]) / 2)), int(round(cam.row(cy + 0.10, cz))), CAT_INK)
    cim = np.zeros((N, N, 3))
    C.lay(cim)
    im = np.where((C.step >= 0)[..., None], cim, im)
    rgb_, a, _ = raster(cam, X[edge], Y[edge], Z[edge], st[edge], 'sc_porch_rope', width=1)
    im = over(im, rgb_, np.clip(a * 1.5, 0, 1) * ((C.step >= 0) | (a > 0.4)))
    return np.clip(im, 0, 255)


OUTSIDE = {art: outside(PLAN[art]) for art in (True, False)}


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hammock')


def look(path, poses=(0, 4, 8, 16, 24), scale=8):
    """Poses of both versions side by side at `scale`, for drawing (no build)."""
    from PIL import Image
    ims = [np.clip(frame_at(p, a), 0, 255).astype('uint8') for a in (True, False) for p in poses]
    W = Image.new('RGB', (len(poses) * (N * scale + 8), 2 * (N * scale + 8)), (24, 24, 24))
    for i, im in enumerate(ims):
        W.paste(Image.fromarray(im).resize((N * scale, N * scale), Image.NEAREST), ((i % len(poses)) * (N * scale + 8), (i // len(poses)) * (N * scale + 8)))
    W.save(path)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'look':
        look(sys.argv[2], scale=int(sys.argv[3]) if len(sys.argv) > 3 else 8)
        sys.exit(0)
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 63)) >= 4.55
    face0 = film(False)[0]
    skies = {'porch dusk through the screen': [(y, hexc(face0[y, 31])) for y in range(0, 28, 3)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
