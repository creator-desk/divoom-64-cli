"""falls-park-bridge: a curved footbridge hangs over wide waterfalls in the middle of Greenville, red maples, families on the rocks, lamps coming on; South Carolina, on a 64x64 LED panel.

The picture. Falls Park on the Reedy in Greenville at dusk, seen from low on the rocks by the pool, close under the falls, looking upstream. The Liberty Bridge, a curved
suspension footbridge, arcs across the upper part of the picture seen from below: its deck curves in plan away from the falls, so it runs from off the top on the left down to
the right, its pale underside and edge beam showing, a dim rail along its top. One cable hangs on its downstream side only (toward us), and suspenders drop from it to the rail
at even distances along the curve; the far mast leans away from the deck at the right edge. Under it the falls fill the middle of the picture, pouring over a wide mass of
dark, rounded wet granite in five sheets of clearly unlike width and height whose lips step at unlike levels: the main fall in the middle; right of it a fall that breaks
over a mid-height rock into a second short drop; a thin thread on the left; a short fall over the lowest ledge on the right. They are drawn as montmorency-falls draws its
curtain and amicalola-falls its boulders and mist: each taller than it is wide, hung in one plane, fed by a tongue of the dark river above, one bright row at a level lip,
near-vertical soft sides, a dusk-blue body of strong 1 px threads sliding down, and a low uneven cloud of foam at each foot (about a quarter of the sheet's height). Red maples
in full November colour stand at both sides; dark woods line the far bank, with path lamps along it. On the near rock at the left stand one family, a parent and a child, both
deep brown, the child pointing up at the bridge's lamps. Plain modern clothes; each head in profile (hair on the crown and back, a lit ear, one eye, a lit nose and chin).

The light. Dusk in mid-November, looking north-west up the Reedy: coral and mauve low on the left where the sun has set, violet-blue overhead (`sc_dusk`). White water at dusk is
the series' foam tinted toward the dusk sky (`sc_falls_foam`), the pools tidal blue tinted the same way (`sc_falls_pool`), the bridge's concrete and paint the series' tabby
cooled toward the dusk (`sc_falls_bridge`): three ramps of this design's own, each mixed from the series' ramps.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Lamps come on one by one, unevenly spaced along the bridge's rail and the paths on the banks: each
lamp's head moves along `sc_lamp` from dim to bright over four poses and lifts a warm pool round it, the next starting two to two and a half poses later. A child points up at
them, raising an arm over two poses and holding it. When all are lit the scene holds, then every lamp dims back together over six poses before the next dusk begins. The falls
churn all the while in 16 held states, one every two poses with a 50/50 blend between, so no pixel strobes. Frame 0 is story pose 20: every lamp on and the child pointing.

The face. The sky holds the clock; the bridge crosses under it with its still cable rising into the side columns, its rail lamps and the path lamps all below row 28,
so nothing that changes at x 10-54 is above row 28. Everything that moves is below row 28.

Scale (metres; the world measured from the old viewpoint on the rocks: X right, Y up, Z upstream). The bridge (`arc`, `masts`, `cable_point`): about 105 m long with the
approaches, its curved span bulging 8.5 m downstream, the deck 3.7 m wide with a 0.8 m edge beam and a 1.1 m rail, about 12 m over the pool; masts 27 m leaning 15 degrees away
from the deck; 26 suspenders at even distances along the curve. The falls 34-38 m upstream: the main sheet 4.2 m wide falling 8.4 m, the others 1.3-3.2 m wide. Lamp posts
3.8 m, one upright and a lantern, no arm. Art: f = 62, the camera 9 m upstream and 9 m right of the old viewpoint, the eye 0.6 m up (low by the pool), horizon on row 37; the
main fall 18 rows tall and 9 wide, its lip just under the deck's far end; the parent 8.1 m away (13 rows for 1.7 m), the child of 1.15 m (9 rows). Face: f = 69, the camera
18 m farther back, horizon on row 49; the main fall 12 rows tall; the same sprites.

Ramps (sc_*) and helpers copied from the opener (`rainbow_row_morning.py` on southcarolina-a, bbceaaec): `Tones`, `poly`, `box`, `shifted`, `curve`, `vn`, `ease`, `whole`, `colours`, `beat`,
`Camera`, `sky`, `glow`, `crown`. New here: `Eye` (the camera moved), `arc`, `cable_point`, `masts`, `bridge`, `falls` with `LEDGES`, `CURTAINS`, `STONES`, `stone`, `river`, `far_town`, `boulder`,
`maple`, `trunk`, `lamp_post`, `lamp_light`, the two family sprites and `ink`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'falls-park-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Bridge over the Falls", "category": "creative",
        "description": "Falls Park on the Reedy in Greenville at dusk: the curved Liberty Bridge hangs over wide falls, red maples in November colour, families on the rocks and lamps coming on one by one. "
                       "#southcarolina #greenville #pixelart"}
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




# ---- this design's own ramps (sc_falls_*), each mixed from the series' ramps

def _mix_ramp(a, b, t):
    """A ramp whose six keys lie t of the way from ramp a's keys toward ramp b's (both made by make_ramp from six keys at steps 0, 2, 4, 6, 8, 10)."""
    ka = [rgb(pk.paint_kit.RAMPS[a][i]) for i in (0, 2, 4, 6, 8, 10)]
    kb = [rgb(pk.paint_kit.RAMPS[b][i]) for i in (0, 2, 4, 6, 8, 10)]
    return pk.make_ramp([hexc(tuple(int(round(x + (y - x) * t)) for x, y in zip(p, q))) for p, q in zip(ka, kb)])


pk.register_ramps({
    # white water at dusk: the series' foam tinted a quarter of the way toward the dusk sky, lilac in shade, rose-cream where it catches the afterglow
    'sc_falls_foam': _mix_ramp('sc_foam', 'sc_dusk', 0.25),
    # the Reedy's pools under a dusk sky: tidal blue a third of the way toward the dusk ramp
    'sc_falls_pool': _mix_ramp('sc_tidal', 'sc_dusk', 0.35),
    # the bridge's pale grey concrete deck and painted steel, cooled by the dusk: tabby a fifth of the way toward the dusk ramp
    'sc_falls_bridge': _mix_ramp('sc_tabby', 'sc_dusk', 0.2),
})
FINE = FINE + ('sc_falls_foam', 'sc_falls_pool')


# ---- the world: X right, Y up from our own rock (the eye 1.7 m over it), Z away, in metres; we stand on the rocks below the falls, looking upstream

POOL = -3.6                     # the Reedy's pool and runs below the falls, under the boulder we stand on
DECK = 8.2                      # the bridge's deck, about 12 m over the pool
RAIL = 1.1                      # the rail above it
FASCIA = 0.8                    # the deck's edge beam below it
WIDTH = 3.7                     # the deck
MAST = 27.0                     # each mast, from its foot on the bank
LEAN = np.radians(15.0)         # the masts lean away from the deck
# the deck's outer (downstream) edge in plan: a curve from the near end on the left bank to the far end on the right bank, bulging downstream, toward us
END0, END1, BULGE = (-27.0, 13.0), (25.0, 47.0), 8.5
# the falls: three ledges of dark granite, each (crest height, crest Z, foot height, foot Z), the top one beyond the bridge's middle
LEDGES = [(POOL + 9.0, 38.0, POOL + 4.4, 37.4), (POOL + 4.4, 33.5, POOL + 1.4, 33.0), (POOL + 1.4, 29.5, POOL, 29.2)]
RIVER = (-19.0, 21.0)           # the falls' width across, X from the left bank to the right


def arc(s):
    """The deck's outer edge in plan at s (0 the near end, 1 the far end), and the unit vector across the deck toward the falls (the inner edge lies WIDTH along it)."""
    s = np.asarray(s, float)
    (x0, z0), (x1, z1) = END0, END1
    dx, dz = x1 - x0, z1 - z0
    L = np.hypot(dx, dz)
    nx, nz = dz / L, -dx / L                        # across the chord, downstream (toward us)
    cx, cz = (x0 + x1) / 2 + 2 * BULGE * nx, (z0 + z1) / 2 + 2 * BULGE * nz
    X = (1 - s) ** 2 * x0 + 2 * s * (1 - s) * cx + s * s * x1
    Z = (1 - s) ** 2 * z0 + 2 * s * (1 - s) * cz + s * s * z1
    tx = 2 * (1 - s) * (cx - x0) + 2 * s * (x1 - cx)
    tz = 2 * (1 - s) * (cz - z0) + 2 * s * (z1 - cz)
    tl = np.hypot(tx, tz)
    return X, Z, -tz / tl, tx / tl                  # inward (toward the falls) is the tangent turned left


def arc_length_steps(n):
    """n + 1 values of s evenly spaced along the deck's length (so suspenders and lamps stand at even distances)."""
    s = np.linspace(0, 1, 2001)
    X, Z, _, _ = arc(s)
    d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Z)))])
    return np.interp(np.linspace(0, d[-1], n + 1), d, s), d[-1]


def cable_point(s):
    """The one cable at s: from the near mast's top down along the deck's outer edge to just over the rail at mid-span and up to the far mast's top. (X, Y, Z)."""
    X, Z, ix, iz = arc(s)
    u = np.abs(2 * np.asarray(s, float) - 1)
    lift = DECK + RAIL + 0.6 + (MAST + 1.6 - DECK - RAIL - 0.6) * u ** 2.1
    out = 5.0 * u ** 3                               # toward the masts it swings out beside the deck, where the masts lean
    return X - out * ix, lift, Z - out * iz


def masts():
    """Each mast as (foot, top) in world points: its top is where the cable ends, its foot on the bank beside the deck's end, so that it leans out away from the deck."""
    out = []
    for s in (0.0, 1.0):
        top = cable_point(s)
        X, Z, ix, iz = arc(s)
        h = MAST
        back = h * np.tan(LEAN)
        tx, tz = iz, -ix                                # along the span, away from the middle at each end
        sgn = -1.0 if s == 0.0 else 1.0
        foot = (top[0] + back * (ix * 0.6 - sgn * tx * 0.6), top[1] - h, top[2] + back * (iz * 0.6 - sgn * tz * 0.6))
        out.append((foot, top))
    return out


# ---- drawing in the camera

def seg_mask(cam, a, b, width=1.0):
    """The pixels along the projected segment from world point a to b, about `width` px wide."""
    ca, cb = np.array(cam.screen(*a)), np.array(cam.screen(*b))
    d = cb - ca
    L = max(1e-6, np.hypot(*d))
    px, py = XX + 0.5 - ca[0], YY + 0.5 - ca[1]
    t = np.clip((px * d[0] + py * d[1]) / L ** 2, 0, 1)
    dist = np.hypot(px - t * d[0], py - t * d[1])
    return dist < width / 2 + 0.01


def line_px(cam, pts):
    """The pixels a projected polyline of world points passes through, one per column step (thin, no doubled corners)."""
    on = np.zeros((N, N), bool)
    P = np.array([cam.screen(*p) for p in pts])
    for (c0, r0), (c1, r1) in zip(P[:-1], P[1:]):
        n = int(max(abs(c1 - c0), abs(r1 - r0)) * 2) + 1
        for t in np.linspace(0, 1, n + 1):
            c, r = int(np.floor(c0 + (c1 - c0) * t)), int(np.floor(r0 + (r1 - r0) * t))
            if 0 <= c < N and 0 <= r < N:
                on[r, c] = True
    return on


def thin(mask):
    """A line mask kept 1 px thick: where two pixels of a column-run touch diagonally and also side by side, drop the inner corner (no L-blobs, no little crosses)."""
    m = mask.copy()
    corner = m & shifted(m, 1, 0) & shifted(m, 0, 1) & ~shifted(m, 1, 1)
    return m & ~corner


# ---- the sky and the far town

def far_town(T, cam, seed=5):
    """Beyond the falls: dark woods along the far bank and a few plain far blocks of the city over them, no signs, no spires; some windows lit, never two side by side."""
    # woods 60-70 m off, their crowns 13-16 m up, a ragged rounded line
    zt = 64.0
    top = cam.row(13.0 + 2.4 * vn(XX * 70.0 / cam.f, 0 * XX, 5.0, seed) + 1.2 * vn(XX * 140.0 / cam.f, 0 * XX, 2.0, seed + 1), zt)
    woods = YY >= np.round(top)
    blocks = np.zeros((N, N), bool)
    lit = np.zeros((N, N), bool)
    # far blocks 110-160 m off: (X centre, half width, height) in metres
    for X, w, h, z in ((-34, 9, 30, 150.0), (-12, 6, 40, 160.0), (8, 10, 26, 130.0), (30, 7, 36, 150.0), (52, 9, 28, 140.0)):
        c0, c1 = cam.col(X - w, z), cam.col(X + w, z)
        r = cam.row(h, z)
        b = (XX >= np.floor(c0)) & (XX <= np.ceil(c1) - 1) & (YY >= np.round(r))
        blocks |= b
    T.put(blocks & ~woods, 'sc_slate', whole(2.0 + 0.5 * (XX % 7 == 0), 2))
    # their lit windows: single pixels on every third row, at hashed places, none within 3 px of another (never a pair)
    for y in range(N):
        for x in range(N):
            if blocks[y, x] and not woods[y, x] and y % 3 == 1 and _hash(x, y, seed) > 0.86 and not lit[max(0, y - 3):y + 1, max(0, x - 3):x + 4].any():
                lit[y, x] = True
    T.put(lit & ~woods, 'sc_lamp', 4.4)
    T.put(woods, 'sc_pine', whole(1.4 + 0.5 * (vn(XX * 2, YY * 2, 1.5, seed + 3) - 0.5), 2))
    return woods | blocks


# ---- the falls

# Sheets of falling water, each hanging in one plane: (X of its middle, lip height, Z, width m, foot height, feed). feed: None when the sheet is fed straight from the river
# above (a dark tongue from the upstream strip down to its lip), or the rows of dark water standing on its ledge over the lip. The main fall in the middle; right of it a
# fall that breaks over a mid-height rock into a second short drop; a thin thread on the left; a short fall over the lowest ledge on the right. Lips at unlike heights.
CURTAINS = [(7.0, POOL + 9.2, 38.0, 4.2, POOL + 0.8, None),
            (13.4, POOL + 7.6, 37.4, 2.4, POOL + 4.4, None),
            (13.9, POOL + 4.0, 35.6, 3.2, POOL + 0.8, 1),
            (2.2, POOL + 7.4, 37.8, 1.3, POOL + 0.8, None),
            (19.0, POOL + 4.8, 34.4, 2.2, POOL + 0.6, 2)]
# the granite between and around them: rounded boulders (X, height of the middle, Z, half-width m, half-height m, lit-top step), back ones first
STONES = [(-17.0, POOL + 6.5, 37.0, 4.6, 3.6, 2.6), (2.6, POOL + 6.2, 37.2, 4.4, 3.4, 2.8), (19.0, POOL + 6.6, 36.5, 4.2, 3.2, 2.4),
          (-13.0, POOL + 2.6, 32.5, 3.6, 2.6, 3.0), (3.4, POOL + 2.2, 32.0, 3.2, 2.3, 3.2), (12.6, POOL + 4.4, 34.5, 2.6, 2.4, 2.6),
          (21.0, POOL + 2.4, 31.5, 3.0, 2.2, 2.8), (-19.5, POOL + 1.2, 30.5, 2.8, 1.8, 2.6), (8.0, POOL + 1.0, 30.6, 2.2, 1.5, 3.0)]


def stone(T, cx, cy, rx, ry, seed, top=2.8):
    """A rounded granite boulder in panel pixels (the amicalola-falls boulder): a lumpy ellipse cut flat at the foot, lit on its upper-left crown, dark wet below. Returns its mask."""
    ux, uy = (XX + 0.5 - cx) / rx, (YY + 0.5 - cy) / ry
    a = np.arctan2(uy, ux)
    on = (np.hypot(ux, uy) < 0.95 + 0.2 * (vn(a * 1.7 + 6, 0 * a + seed, 1.0, seed) - 0.5)) & (uy < 0.75)
    s = top - 2.0 - 1.4 * uy - 0.6 * ux + 0.6 * (vn(XX, YY, 2.0, seed) - 0.5)
    rim = on & ~shifted(on, 0, 1)                     # the crown's top row: the light catches it, never a hard pale bar (it follows the curve)
    s = np.where(rim, top, s)
    T.put(on, 'sc_granite', whole(np.clip(s, 0.5, top), 2))
    return on


def falls(T, cam, k, seed=31):
    """The falls in the camera, drawn as the library's falls are (montmorency-falls' curtain and ribbon, amicalola-falls' boulders and mist): a mass of dark, rounded wet granite
    across the river, lit only on the boulders' crowns, and over it the sheets of `CURTAINS`, each taller than wide. Each is fed by the river strip above it, has one bright row
    at a level lip ragged by a pixel, near-vertical sides with a soft ragged edge (outer pixels painted at part coverage, darker), and a dusk-blue body of 1 px threads 1.9 steps
    apart with brighter pulses sliding down a row a state. At each foot a low, uneven cloud of foam (about a quarter of the sheet's height) spreads into the pool and breathes
    slowly. 16 held states a loop (k, 0..15; a fraction blends two). Returns {'water', 'rock', 'white'} masks."""
    water = np.zeros((N, N), bool)
    white = np.zeros((N, N), bool)
    xs = XX[0] + 0.5
    k0 = int(np.floor(k)) % 16
    frac = k - np.floor(k)

    def Xat(z):
        return (xs - cam.cx) * (z - cam.z0) / cam.f + cam.x0

    def blend(fn):
        return fn(k0) * (1 - frac) + fn(k0 + 1) * frac

    # the river above the falls: a strip of dark water under the far woods, a darker shade-line at its top (the gap to the treeline)
    top = int(np.floor(cam.row(LEDGES[0][0], LEDGES[0][1]))) - 2
    bot = np.round(cam.row(POOL, 24.0))
    X0 = Xat(36.0)
    inriver = ((X0 > RIVER[0] + 1.5 * vn(0 * X0, X0, 3, seed + 2)) & (X0 < RIVER[1] - 1.5 * vn(0 * X0 + 1, X0, 3, seed + 3)))[None, :]
    span = (YY >= top) & (YY < bot) & inriver
    T.put(span & (YY < top + 3), 'sc_falls_pool', whole(3.4 + 0.6 * (vn(XX / 3, YY, 1.0, seed) - 0.5) - 1.2 * (YY == top), 4))
    water |= span & (YY < top + 3)
    # the granite mass the water falls over: dark and wet, faint long cracks, from under the upstream strip down to the pool
    pool_top = np.round(cam.row(POOL, 29.0))
    mass = (YY >= top + 2) & (YY < pool_top) & inriver
    crack = vn(XX * 0.8 + YY * 0.6, YY * 0.5 - XX * 0.2, 2.4, seed + 11)
    T.put(mass, 'sc_granite', whole(1.0 + 0.5 * (crack > 0.6) - 0.3 * (crack < 0.3), 2))
    # the plunge pool below it to where the river takes over
    plunge = (YY >= pool_top) & (YY < bot) & inriver
    T.put(plunge, 'sc_falls_pool', whole(2.6 + 0.6 * (vn(XX / 3, YY, 1.0, seed + 4) - 0.5), 4))
    water |= plunge
    # the boulders, back to front
    rock = mass.copy()
    for i, (X, Y, Z, rx, ry, st) in enumerate(STONES):
        rock |= stone(T, cam.col(X, Z), cam.row(Y, Z), rx * cam.per(Z), ry * cam.per(Z), seed + 20 + i, st)
    # the curtains: each a sheet hanging in one plane, a level lip ragged by a pixel, near-vertical soft sides, strong 1 px threads sliding down
    feet = []
    for ci, (X, yt, Z, w, yb, fed) in enumerate(CURTAINS):
        r0, r1 = cam.row(yt, Z), cam.row(yb, Z)
        y0, y1 = int(np.floor(r0)), int(np.ceil(r1))
        c0, hw0 = cam.col(X, Z), 0.5 * w * cam.per(Z)
        x = np.arange(N) + 0.5
        lip = y0 + (_hash(np.arange(N), ci + 3.0, seed + 45) > 0.75)                          # the lip: level, a pixel lower here and there
        thread = np.floor(x - c0 + hw0 + 0.6 * vn(x, 0 * x + ci, 4.0, seed + 47))              # whole-pixel threads across the sheet
        lit = np.where(_hash(thread, ci + 1.0, seed + 50) > 0.45, 1.0, -0.9)                   # brighter and darker threads, 1.6 steps apart, in unlike runs
        ph = 8 * _hash(thread, ci + 2.0, seed + 51)
        for y in range(y0, y1 + 1):
            t = np.clip((y + 0.5 - r0) / max(1.0, r1 - r0), 0, 1)
            a = c0 - hw0 - 0.5 * t + 0.7 * (vn(ci * 9 + 2, y, 2.0, seed + 41) - 0.5)       # the sides drop nearly straight: under a pixel of fan, a soft ragged edge
            b = c0 + hw0 + 0.5 * t + 0.7 * (vn(ci * 9 + 4, y, 2.0, seed + 42) - 0.5)
            cov = np.clip(x + 0.5 - a, 0, 1) * np.clip(b - (x - 0.5), 0, 1) * (y >= lip)
            row = (YY == y) & (cov > 0.45)[None, :]
            if not row.any():
                continue
            u = np.clip((x - a) / max(1.0, b - a), 0, 1)

            def tone(kk):
                band = 0.5 + 0.5 * np.cos(2 * np.pi * (y - kk - ph) / 8.0)                    # a brighter pulse sliding down each thread, a row a state
                return 2.3 + 0.5 * t + np.where((u < 0.18) | (u > 0.82), 0.3, lit) + 1.2 * (band - 0.5)   # the outer threads mid-toned: no dark frame
            s = blend(tone)
            # the body in the dusk-blue water ramp, so the sheet is darker than its lip and its foam: threads from deep blue to pale blue-grey
            s = 4.4 + 1.6 * (s - 2.3)
            s = 3.4 + (s - 3.4) * np.clip(cov / 0.85, 0, 1)                                     # part-covered edge pixels soften toward the body's middle tone, no dark outline
            S = np.broadcast_to(s[None, :], (N, N))
            T.put(row, 'sc_falls_pool', whole(np.clip(S, 2.4, 8.4), 4))
            top_row = row & (YY == lip[None, :])                                                # one bright row where the water turns over the lip, on the foam ramp
            T.put(top_row, 'sc_falls_foam', whole(np.broadcast_to((5.4 + (1.4 + 1.6 * (_hash(x, 7.0 + ci, seed + 46) > 0.4)) * np.clip(cov / 0.85, 0, 1))[None, :], (N, N)), 4))
            water |= row
            white |= top_row
        # the river sliding toward the lip: from the upstream strip (or from the water standing on its ledge) down to the lip, dark blue, a little wider than the sheet
        feed = (YY >= (top if fed is None else y0 - fed)) & (YY < lip[None, :]) & (np.abs(XX + 0.5 - c0) < hw0 - 0.2)
        T.put(feed, 'sc_falls_pool', whole(3.6 + 0.9 * (YY >= lip[None, :] - 2) + 0.9 * (YY >= lip[None, :] - 1), 4))   # quickening and catching the sky as it nears the lip
        water |= feed
        feet.append((c0, r1, w * cam.per(Z), r1 - r0))
    rock &= ~water
    # the foam at each foot: a soft uneven cloud a little wider than the water, no taller than a quarter of the fall, spreading into the pool, breathing slowly
    for ci, (fx, fy, fw, fh) in enumerate(feet):
        def cloud(kk):
            b = 0.5 - 0.5 * np.cos(2 * np.pi * kk / 16)
            rx, ry = 0.5 * fw + 0.9 + 0.3 * b, max(1.2, 0.13 * fh) + 0.2 * b
            up = YY + 0.5 < fy
            d = np.hypot((XX + 0.5 - fx) / rx, (YY + 0.5 - fy) / np.where(up, 1.2 * ry, ry))
            lump = vn(XX * 0.7 + 3 * np.cos(2 * np.pi * kk / 16), YY * 1.2 + 3 * np.sin(2 * np.pi * kk / 16), 2.0, seed + 60 + ci)
            return np.clip(1 - d + 0.7 * (lump - 0.5), 0, 1)
        al = blend(cloud)
        on = (al > 0.18) & ((YY >= fy - 2) | water)
        T.put(on, 'sc_falls_foam', whole(np.clip(4.4 + 4.4 * al ** 0.8, 4.4, 8.6), 4))
        water |= on
        white |= on & (al > 0.4)
        rock &= ~on
    # the banks: granite rising on both sides toward the woods, rounded, lit on their crowns
    zb = 33.0
    Xb = Xat(zb)
    out = np.maximum(RIVER[0] - Xb, Xb - RIVER[1])
    bank_top = np.round(cam.row(LEDGES[0][0] + 0.6 + 0.35 * np.clip(out, 0, 12) + 0.8 * (vn(Xb, 0 * Xb, 2.0, seed + 70) - 0.5), zb))[None, :]
    bank = (out[None, :] > -0.6 + 1.2 * vn(0 * XX, YY, 2.0, seed + 71)) & (YY >= bank_top) & (YY < bot)
    lump = vn(XX * 0.6, YY * 0.8, 3.0, seed + 72)
    T.put(bank, 'sc_granite', whole(1.2 + 1.2 * lump + 1.4 * (YY == bank_top) + 0.6 * (YY == bank_top + 1), 2))
    rock |= bank
    water &= ~bank
    white &= ~bank
    return {'water': water, 'rock': rock, 'white': white}


def river(T, cam, k, top_z=22.0, seed=71):
    """The Reedy from the falls' foot down to our rocks: dark water with the dusk sky in it, long foam streaks drifting toward us, slowly, in the same 16 states."""
    top = np.round(cam.row(POOL, top_z))
    on = YY >= top
    z = cam.f * (cam.eye - POOL) / np.maximum(YY + 0.5 - cam.h, 0.3)
    t = np.clip((top_z - z) / top_z, 0, 1)
    k0 = int(np.floor(k)) % 16
    frac = k - np.floor(k)

    def streak(kk):
        # foam lines along the current (toward us, so down the panel and spreading), sliding a row a state
        return vn(XX / (1.2 + 2.5 * t), (YY - kk * (0.5 + 0.8 * t)) / (0.6 + 1.2 * t) + 0.0, 1.0, seed)
    sv = streak(k0) * (1 - frac) + streak(k0 + 1) * frac
    T.put(on, 'sc_falls_pool', whole(3.0 + 1.2 * (1 - t) + 1.6 * (sv > 0.74) * (1.2 - t) + 0.5 * (vn(XX / 3, YY, 1.0, seed + 2) - 0.5), 4))
    return on


# ---- banks, rocks and trees

def boulder(T, pts, top_step=4.6, seed=1, ramp='sc_granite'):
    """A granite boulder from a polygon: a lit rounded top, a shaded front with a long slanting crack, a wet dark foot. Returns its mask."""
    on = poly(pts)
    if not on.any():
        return on
    ys = np.nonzero(on)[0]
    y0, y1 = ys.min(), ys.max()
    t = (YY - y0) / max(1, y1 - y0)
    top = on & ~shifted(on, 0, 1)
    st = top_step - 2.2 * t + 0.6 * (vn(XX * 1.3, YY * 1.3, 1.4, seed) - 0.5)
    T.put(on, ramp, whole(st, 2))
    T.put(shifted(top, 0, 1) & on, ramp, top_step + 0.8)
    T.put(top, ramp, 0.8)
    foot = on & ~shifted(on, 0, -1)
    T.put(foot, ramp, 0.8)
    return on


def maple(T, billows, seed=0, lit_from=(-0.8, -0.5)):
    """A red maple in full November colour: a dark crimson crown body, then billows lit toward the afterglow (left), ragged, with gaps of the dark body between."""
    on = np.zeros((N, N), bool)
    for i, (x, y, r) in enumerate(billows):
        d = np.hypot(XX - x, (YY - y) * 1.1) / r + 0.32 * (vn(XX * 1.7, YY * 1.7, 1.0, seed + i) - 0.5)
        here = d < 1
        face = ((XX - x) * lit_from[0] + (YY - y) * lit_from[1]) / r
        T.put(here, 'sc_maple', whole(np.clip(2.2 + 1.6 * np.clip(face, -0.6, 1.0) + 0.8 * (vn(XX * 2.3, YY * 2.3, 1.0, seed + 30 + i) > 0.62), 1.0, 6.4), 2))
        on |= here
    return on


def trunk(T, x, top, foot, w=2):
    on = box(x, top, x + w - 1, foot)
    T.put(on, 'sc_bark', whole(1.6 + 0.8 * (XX == x), 2))
    return on


# ---- the bridge

def bridge(T, cam, s_lamps):
    """The Liberty Bridge in the camera: the leaning masts, the one cable on the deck's outer side with its suspenders evenly spaced along the curve, the rail, the deck's edge beam and
    its pale underside seen from below. Suspenders stop at the cable and at the rail's top (T junctions only). s_lamps: the rail lamps' places along the deck. Returns masks."""
    out = {}
    # masts first (behind the cable's end): tapered, lit on the left
    mast_on = np.zeros((N, N), bool)
    for foot, top in masts():
        zm = (foot[2] + top[2]) / 2
        w = max(1.0, min(2.2, 0.8 * cam.per(zm)))
        m = seg_mask(cam, foot, top, w)
        lit = XX < (np.mean(np.nonzero(m)[1]) if m.any() else 0)
        T.put(m, 'sc_falls_bridge', whole(3.6 + 1.2 * lit, 2))
        mast_on |= m
    out['mast'] = mast_on
    # the deck: sampled finely along its length
    s = np.linspace(-0.02, 1.02, 900)
    X, Z, ix, iz = arc(s)
    deck = np.zeros((N, N), bool)
    soffit = np.zeros((N, N), bool)
    fascia = np.zeros((N, N), bool)
    rail = np.zeros((N, N), bool)
    rail_top = np.zeros((N, N), bool)
    for i in range(len(s) - 1):
        a = [(X[i], Z[i]), (X[i + 1], Z[i + 1])]
        b = [(X[i] + WIDTH * ix[i], Z[i] + WIDTH * iz[i]), (X[i + 1] + WIDTH * ix[i + 1], Z[i + 1] + WIDTH * iz[i + 1])]
        def q(p, y):
            return cam.screen(p[0], y, p[1])
        # the underside, from the outer beam's foot to the inner one
        so = poly([q(a[0], DECK - FASCIA), q(a[1], DECK - FASCIA), q(b[1], DECK - FASCIA), q(b[0], DECK - FASCIA)])
        fa = poly([q(a[0], DECK + 0.05), q(a[1], DECK + 0.05), q(a[1], DECK - FASCIA), q(a[0], DECK - FASCIA)])
        ra = poly([q(a[0], DECK + RAIL), q(a[1], DECK + RAIL), q(a[1], DECK), q(a[0], DECK)])
        soffit |= so
        fascia |= fa
        rail |= ra
    # the rail's top line, one pixel: the topmost rail pixel in each column
    first = rail & ~shifted(rail, 0, 1)
    rail_top = first
    fascia &= ~rail
    soffit &= ~fascia & ~rail
    deck = soffit | fascia | rail
    # tones: the underside pale where the afterglow lights it from the left, the edge beam a step darker, the rail a dim mesh with the sky through it
    near = np.clip((XX - 0) / 64.0, 0, 1)
    T.put(soffit, 'sc_falls_bridge', whole(3.0 - 1.0 * near, 2))
    T.put(fascia, 'sc_falls_bridge', whole(5.2 - 1.2 * near, 2))
    T.put(rail & ~rail_top, 'sc_falls_bridge', whole(2.6 - 0.6 * near, 2))
    T.put(rail_top, 'sc_falls_bridge', whole(6.4 - 1.0 * near, 2))
    out.update(deck=deck, soffit=soffit, fascia=fascia, rail=rail, rail_top=rail_top)
    # the cable, thin, then the suspenders, evenly spaced along the deck between the masts
    cs = np.linspace(0, 1, 400)
    cable = thin(line_px(cam, [cable_point(c) for c in cs])) & ~deck
    sus = np.zeros((N, N), bool)
    ss, length = arc_length_steps(26)
    for c in ss[1:-1]:
        cx, cy, cz = cable_point(c)
        Xo, Zo, _, _ = arc(c)
        col_c, row_c = cam.screen(cx, cy, cz)
        col_d, row_d = cam.screen(Xo, DECK + RAIL, Zo)
        m = line_px(cam, [(cx, cy, cz), (Xo, DECK + RAIL, Zo)]) & ~deck & ~cable
        sus |= m
    sus &= ~mast_on
    T.put(sus, 'sc_falls_bridge', 2.8)
    T.put(cable, 'sc_falls_bridge', 5.6)
    out.update(cable=cable, suspenders=sus)
    # lamps along the rail: single small lights on the rail's top line at their places, unevenly spaced on the panel by perspective
    lamp_px = []
    for li, c in enumerate(s_lamps):
        Xo, Zo, _, _ = arc(c)
        col, row = cam.screen(Xo, DECK + RAIL * 0.55, Zo)
        lamp_px.append((int(np.floor(col)), int(np.floor(row))))
    out['lamp_px'] = lamp_px
    return out


# ---- lamps

def lamp_post(T, cam, X, Z, ground_y):
    """A path lamp post 3.8 m tall: one upright, a lantern as wide as its cap on top, no arm. Returns (post mask, the lantern's (col, row))."""
    c, r0 = cam.screen(X, ground_y, Z)
    _, r1 = cam.screen(X, ground_y + 3.8, Z)
    c = int(np.floor(c))
    post = box(c, int(round(r1)) + 1, c, int(round(r0)))
    T.put(post, 'sc_iron', 4.6)                                  # the iron catching its own lamp, lighter than the dark woods behind
    return post, (c, int(round(r1))), (c, int(round(r0)))


def lamp_light(T, at, level, reach, lift, only, big=False):
    """A lamp at `at` (col, row) at light level 0..1: its head moves along sc_lamp from dim (1.4) to bright (8.6), and its warm pool lifts what lies round it."""
    c, r = at
    head = box(c, r, c, r) if not big else box(c, r, c, r) | box(c, r - 1, c, r - 1)
    T.put(head, 'sc_lamp', 1.4 + 7.2 * level)
    if level > 0:
        glow(T, c + 0.5, r + 0.5, reach, lift * level, only=only & ~head)
    return head


# ---- the family on the near rock: plain modern clothes, seen side-on facing the falls (right)
# a hair, r ear, s skin, n lit skin (brow, cheek, chin), N the nose, e the eye, c coat, C its lit edge, d sleeve, h hand, l legs, L far leg, k shoes
# the adult 1.7 m and the child 1.15 m at their distance (see PLAN); every head about a fifth of its figure

ADULT_A = ['.aan.',
           '.neN.',
           '..nn.',
           '.ccC.',
           '.ccCd',
           '.ccCd',
           '.cccd',
           '.ccch',
           '.lL..',
           '.lL..',
           '.lL..',
           '.lL..',
           '.kk..']
# the child beside, 1.1 m, pointing up toward the bridge's lamps over three poses: arm down, held out level, pointing up
CHILD_A = [['.ann..',
            '.neN..',
            '..nn..',
            '.ccC..',
            '.ccCd.',
            '.ccCh.',
            '.lL...',
            '.lL...',
            '.kk...'],
           ['.ann..',
            '.neN..',
            '..nn..',
            '.ccCdh',
            '.ccC..',
            '.ccC..',
            '.lL...',
            '.lL...',
            '.kk...'],
           ['.ann.h',
            '.neN..',
            '..nnd.',
            '.ccC..',
            '.ccC..',
            '.ccC..',
            '.lL...',
            '.lL...',
            '.kk...']]

def ink(skin, hair, coat, legs):
    """The legend of a figure in its own colours: skin (ramp step on sc_skin), hair step, coat (ramp, step), legs (ramp, step); lit pixels 1.2 steps up, the nose 2.0 up."""
    return dict(a=('sc_hair', hair), r=('sc_skin', skin + 0.6), s=('sc_skin', skin), n=('sc_skin', skin + 1.2), N=('sc_skin', skin + 2.0), e=('sc_hair', 0.0),
                c=(coat[0], coat[1]), C=(coat[0], coat[1] + 1.4), d=(coat[0], coat[1] - 0.6), h=('sc_skin', skin + 1.0),
                l=(legs[0], legs[1]), L=(legs[0], legs[1] - 0.8), k=('sc_steel', 0.6))


FAMILY_INKS = {
    'adult_a': ink(2.2, 0.4, ('sc_cloth_teal', 2.2), ('sc_denim', 1.6)),          # deep brown skin, black hair, a teal jacket, jeans
    'child_a': ink(2.4, 0.6, ('sc_cloth_yellow', 2.6), ('sc_denim', 2.0)),        # deep brown, a yellow coat
}


class Eye(Camera):
    """The series' pinhole camera, standing at (x0, z0) in the world instead of its origin."""

    def __init__(self, f, horizon, x0=0.0, z0=0.0, eye=1.7):
        super().__init__(f, horizon, eye)
        self.x0, self.z0 = x0, z0

    def row(self, y, z):
        return super().row(y, np.maximum(0.3, z - self.z0))

    def col(self, x, z):
        return super().col(x - self.x0, np.maximum(0.3, z - self.z0))

    def per(self, z):
        return super().per(max(0.3, z - self.z0))


# ---- the story: lamps come on one by one along the bridge and the paths, each fading up over four poses; a child points up at them; the falls churn on

LAMP_UP = 4.0                       # poses for one lamp to come up
LAMP_START = (0.0, 2.5, 5.0, 7.0, 9.5, 12.0, 14.0)      # when each lamp starts, in story poses (the order along PLAN's 'lamps')
FADE = (25.0, 31.5)                 # all lamps dim back together at the loop's end (the next dusk begins)
STORY0 = 20                         # frame 0 shows story pose 20: every lamp on, the child pointing


def lamp_level(i, sp):
    up = ease((sp - LAMP_START[i]) / LAMP_UP)
    down = ease((sp - FADE[0]) / (FADE[1] - FADE[0]))
    return float(up * (1 - down))


def point_pose(sp):
    """The child's arm: 0 down, 1 half raised, 2 pointing, over story poses 8-24."""
    if 9 <= sp < 11 or 22 <= sp < 24:
        return 1
    if 11 <= sp < 22:
        return 2
    return 0


PLAN = {
    True: dict(
        cam=dict(f=62.0, horizon=37, x0=9.0, z0=9.0, eye=0.6),
        sky=[(0, 1.6), (10, 2.6), (20, 4.0), (28, 5.8), (34, 7.2)],
        glow=(6, 26, 18, 1.4),
        # red maples: (billows (x, y, r)), drawn after the bridge on the left (the near bank) and before it on the right
        maples_front=[[(-2, 22, 7), (4, 14, 6), (8, 26, 5), (1, 33, 6), (-3, 8, 6)], [(62, 32, 5), (58, 37, 4), (65, 27, 5)]],
        maples_back=[],
        trunks=[(3, 36, 56, 2), (60, 38, 50, 1)],
        # path lamps along the far bank's path above the falls and on the right bank: (X, Z, ground Y)
        posts=[(-4.0, 60.0, 9.5), (22.5, 41.0, 6.0), (13.5, 62.0, 9.8)],
        # the rail lamps' places along the deck (s, 0 near end .. 1 far end), and every lamp in the order it comes on
        rail_lamps=(0.56, 0.66, 0.76, 0.88),
        order=[('rail', 0), ('post', 0), ('rail', 1), ('rail', 2), ('post', 1), ('rail', 3), ('post', 2)],
        # rocks: polygons (x, row) and their lit top step, back to front
        rocks=[([(34, 64), (37, 60), (45, 57), (55, 56), (64, 58), (64, 64)], 4.4, 3),
               ([(-1, 64), (-1, 58), (5, 56), (17, 55), (26, 57), (31, 61), (32, 64)], 4.8, 4)],
        # the family: (sprite key, x, foot row (lifted to the rock's top under it), distance from the camera m, ink key)
        people=[('adult_a', 5, 56, 8.1, 'adult_a'), ('child_a', 10, 56, 8.1, 'child_a')],
    ),
    False: dict(
        cam=dict(f=69.0, horizon=49, x0=6.0, z0=-9.0, eye=0.6),
        sky=[(0, 1.6), (14, 2.6), (28, 3.8), (38, 5.6), (46, 7.2)],
        glow=(6, 40, 18, 1.4),
        maples_front=[[(-1, 34, 5), (4, 38, 5), (2, 30, 5), (7, 42, 4)], [(61, 40, 4), (58, 43, 3), (64, 36, 4)]],
        maples_back=[],
        trunks=[(1, 40, 58, 2), (60, 42, 54, 2)],
        posts=[(-4.0, 60.0, 9.5), (22.5, 41.0, 6.0), (13.5, 62.0, 9.8)],
        rail_lamps=(0.56, 0.66, 0.76, 0.88),
        order=[('rail', 0), ('post', 0), ('rail', 1), ('rail', 2), ('post', 1), ('rail', 3), ('post', 2)],
        rocks=[([(34, 64), (37, 61), (45, 59), (55, 58), (64, 60), (64, 64)], 4.4, 3),
               ([(-1, 64), (-1, 60), (5, 59), (17, 59), (26, 61), (30, 64)], 4.8, 4)],
        people=[('adult_a', 9, 63, 8.1, 'adult_a'), ('child_a', 14, 63, 8.1, 'child_a')],
    ),
}
SPRITES = {'adult_a': ADULT_A}


def scene(art, p=0):
    P = PLAN[art]
    cam = Eye(**P['cam'])
    sp = (p + STORY0) % BEATS
    k = (p / 2.0) % 16                      # the water's state: one a beat pair, blended on the odd pose
    T = Tones()
    sky(T, P['sky'], ramp='sc_dusk', glow=P['glow'])
    far_town(T, cam)
    falls(T, cam, k)
    river(T, cam, k)
    for billows in P['maples_back']:
        maple(T, billows, seed=11)
    for x, top, foot, w in P['trunks']:
        if x > 32:
            trunk(T, x, top, foot, w)
    levels = [lamp_level(i, sp) for i in range(len(LAMP_START))]
    br = bridge(T, cam, P['rail_lamps'])
    for x, top, foot, w in P['trunks']:
        if x <= 32:
            trunk(T, x, top, foot, w)
    front = np.zeros((N, N), bool)
    for billows in P['maples_front']:
        front |= maple(T, billows, seed=3)
    # path lamps on the banks
    posts = []
    for X, Z, gy in P['posts']:
        post, head, base = lamp_post(T, cam, X, Z, gy)
        posts.append((head, base, post))
    rocks = np.zeros((N, N), bool)
    for pts, st, seed in P['rocks']:
        rocks |= boulder(T, pts, st, seed)
    # lights: rail lamps then path lamps, in their order of coming on (rail 0, path 0, rail 1, ...)
    order = P['order']
    lit_on = br['deck'] | br['suspenders'] | br['cable']
    for i, (kind, j) in enumerate(order):
        lv = levels[i]
        if kind == 'rail':
            lamp_light(T, br['lamp_px'][j], lv, 2.4, 2.4, lit_on)
        else:
            head, base, post = posts[j]
            near = cam.per(P['posts'][j][1])
            lamp_light(T, head, lv, 1.2 + 0.25 * near, 2.6, ~post, big=near > 2.2)
            # the warm pool on the ground round its foot
            glow(T, base[0] + 0.5, base[1] - 0.5, 1.0 + 0.6 * near, 1.8 * lv, only=~post & (YY >= base[1] - 1 - 0.3 * near))
    # the family
    top_rock = np.where(rocks.any(axis=0), np.argmax(rocks, axis=0), N)
    for key, x, foot, z, ik in P['people']:
        rows = CHILD_A[point_pose(sp)] if key == 'child_a' else SPRITES[key]
        # each figure stands on its rock: its shoes on the row just over the rock's dark top edge
        w = max(len(r.rstrip('.')) for r in SPRITES.get(key, CHILD_A[0]))
        foot = min(foot, int(min(top_rock[max(0, x):min(N, x + w)])) - 1)
        T.sprite(rows, x, foot, FAMILY_INKS[ik])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    skies = {'falls park dusk': [(y, pk.shade('sc_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
