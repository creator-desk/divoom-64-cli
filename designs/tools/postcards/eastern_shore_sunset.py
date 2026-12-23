"""eastern-shore-sunset: a child on a rope swing goes out over the shallows of Mobile Bay from a great live oak at sunset, somebody with them on the bank, an egret in the marsh grass and a sailboat far out; Alabama,
the opener, on a 64x64 LED panel.

The picture. We stand on the low marshy eastern shore and look west over a very wide, calm bay. The sun is a soft disc going down into thin bands of cloud, its path broken into level bars of gold on coral, rose
and mauve water that turns bronze, olive and blue-violet toward us. A live oak leans in from the right: bark in long broken ridges, a heavy limb reaching out over the water, small flat masses of leaves with sky
between them, resurrection fern along the wood, a few thin wisps of Spanish moss. From the limb hangs the swing, a wide wooden seat on two ropes, with a child on it. On the bank stands the grown-up who pushes it.
At the left a great egret hunts at the edge of the cordgrass.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The swing goes out and back twice, eased like a pendulum, with a gentle push each time it comes back. Going out the second time the
child lets their toes down and they touch the water: rings run out through the bars of the sun's path. As they reach the egret it stands tall, takes one slow step, aims, strikes, looks up again, and later draws the
foot back. The loop begins just after the touch, with the child furthest out and the first ring open.

How the loop closes. The swing's position is a cosine with two whole turns in the loop. The rings have died away before the next touch. The sailboat sails north across the light, comes about, and sails back south over
the same water: it is one boat and it is never swapped. The moss and the breathing of the light on the water run whole cycles, and the egret's foot is back in its place long before the end.

The face. The picture is laid out again for it: a limb comes in low, under the date, so that the clock and date have plain blue-violet sky, and nothing moves above row 28 between columns 10 and 54.

The place, from written sources. Mobile Bay is about 50 km long and from 13 to 39 km wide; Daphne, Fairhope and Point Clear stand on its eastern shore. The other side is a line of haze one pixel high, partly seen.
The tree, the swing, the people and the view are invented.

Scale. 13.5 px a metre at the swing in both versions: the grown-up 1.7 m = 22 rows, the child about 1.2 m, the seat 0.9 m = 12 px, the egret 1.0 m = 15 rows at full stretch, a little nearer than the swing. The ropes are
35 rows = 2.6 m in the art and 19 rows = 1.4 m on the face. A swing on 2.6 m ropes takes 3.2 s; this one takes 4.8 s, slower on purpose. The sun is drawn some ten times its true width, and the sailboat, 9 m long,
is 5 px, as it would be about 145 m out.

Set here for the series: the al_* ramps and the text pairs (see "Set by the opener of Alabama" in the brief); `tube`, `bark`, `leaves`, `ferns`, `drape`, `breeze`, `sky`, `bay`, `path`, `rings`, `doubles`, `child`,
`grown`, `egret`, `boat`, `shore`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'eastern-shore-sunset'
FRAMES, SPEED = 48, 200
META = {"title": "Eastern Shore", "category": "nature",
        "description": "Sunset on the marshy eastern shore of Mobile Bay, Alabama: a child swings out over the shallows from a live oak, a great egret hunts in the gold grass and a sailboat crosses the light. "
                       "#alabama #sunset #pixelart"}
# the series' text pairs: dark for dawn, day and fog skies; light for sunset, dusk, night and lamplight
TEXT = ('#0A1744', '#520E2C')
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    # ---- skies
    # dawn over fog: lilac (0-3), rose (4-5), peach (6-8), cream (10)
    'al_dawn': pk.make_ramp(['#4A4C7E', '#7E78A8', '#B79DBC', '#E6B4AE', '#FAD2A8', '#FFF0D0']),
    # soft warm blue (2-5) going to cream at the horizon (8-10)
    'al_day': pk.make_ramp(['#3E6C9E', '#6C9CC4', '#98BED6', '#C2D6D8', '#EAE0C6', '#FFF2D6']),
    # sunset: blue-violet overhead (0-3), mauve (4), rose (5-6), coral (7-8), gold at the horizon (9-10)
    'al_sunset': pk.make_ramp(['#2C2F72', '#4A4794', '#84609E', '#D07890', '#F89A72', '#FFD680']),
    # dusk: indigo plum (0-3), plum (4-5), pink (6-8), the last peach (10)
    'al_dusk': pk.make_ramp(['#1E1C4A', '#38306A', '#644684', '#A4628E', '#E48E92', '#FFC6A0']),
    # afterglow: lilac blue (0-4), apricot band (7-9)
    'al_after': pk.make_ramp(['#262C5C', '#444A80', '#7470A0', '#B68A9C', '#F2AA7C', '#FFDC9C']),
    # night over lamps: ink (0-2), blue (3-6), the last light (8-10)
    'al_night': pk.make_ramp(['#0C1030', '#161E4A', '#273468', '#445286', '#7E7EA6', '#D2BEC0']),
    # fog: plum blue in shade, rose cream toward the sun
    'al_fog': pk.make_ramp(['#4E5C78', '#7A88A0', '#AAAEB8', '#D2C6BC', '#F0D8B8', '#FFF2DA']),
    # ---- water
    # the bay at sunset: blue-green shade (0-2), olive (3), bronze (4-6), coral gold (8), gold (10)
    'al_bay': pk.make_ramp(['#1A2846', '#33475C', '#6C6660', '#B07E62', '#ECA868', '#FFE49C']),
    # a clear river over sandstone: deep green (0-3), green over buff (5-7), sky in it (9-10)
    'al_river': pk.make_ramp(['#10302E', '#1E5248', '#447A5E', '#84A070', '#C6C494', '#F2ECCC']),
    # a deep cold pool, blue
    'al_pool': pk.make_ramp(['#0C2848', '#144C70', '#247C98', '#5CAEB4', '#A8D8CC', '#ECF8E6']),
    # the Gulf inlet: slate (0-2), green (4-6), pale green (8-10)
    'al_gulf': pk.make_ramp(['#1A2E48', '#2C5264', '#4A8084', '#7EAE9E', '#BCD6B8', '#F2F2D4']),
    # a lake under fog, steel
    'al_lake': pk.make_ramp(['#22344A', '#3E566C', '#64808E', '#94A8A8', '#C8CCBC', '#F2E8CE']),
    # foam and rings: mauve in shade, cream in the light
    'al_foam': pk.make_ramp(['#5A5682', '#8C82A6', '#C0AEBC', '#EACEC0', '#FFE8C8', '#FFF8E4']),
    # ---- ground
    # red clay
    'al_clay': pk.make_ramp(['#34182E', '#662A34', '#A0442E', '#CC6C40', '#EA9C68', '#FFD2A2']),
    # sandstone, buff to orange
    'al_sandstone': pk.make_ramp(['#3A2A44', '#6E4E56', '#A87656', '#D49E66', '#F0C88C', '#FFEBC0']),
    # limestone, grey-green
    'al_limestone': pk.make_ramp(['#1E2E3A', '#3E5052', '#68786C', '#98A28A', '#C8C8A8', '#F0EACC']),
    # white sand, tinted
    'al_sand': pk.make_ramp(['#565074', '#8E84A0', '#C4B2B6', '#EAD4C0', '#FAEBD2', '#FFF9EA']),
    # marsh grass, plum green at the foot (0-2), gold green (4-6), straw gold (8-10)
    'al_marsh': pk.make_ramp(['#262A40', '#48483E', '#7E7038', '#BC9A40', '#ECC464', '#FFEAA4']),
    'al_grass': pk.make_ramp(['#16303A', '#2A5040', '#4E7842', '#86A050', '#C4C878', '#F0ECB4']),
    # fallen leaves, plum brown to copper straw
    'al_leaflitter': pk.make_ramp(['#2A1C32', '#543438', '#8A543A', '#B87E4C', '#DEAE72', '#F8DEAC']),
    'al_moss': pk.make_ramp(['#142C2C', '#285038', '#4C7A3A', '#86A448', '#C2CC70', '#F0F0B4']),
    # ---- trees
    # live oak: blue-green (0-3), dark green (4-5), olive lit (6-7), leaf edges in low sun (8-10)
    'al_liveoak': pk.make_ramp(['#142238', '#1E3A44', '#34563E', '#6A7A3C', '#C0A44C', '#FFDC86']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    # copper oaks
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    # gold leaves
    'al_gold': pk.make_ramp(['#46283A', '#865030', '#C48428', '#F0B438', '#FFD974', '#FFF4C2']),
    # citrus leaf, glossy
    'al_citrus': pk.make_ramp(['#0E2A34', '#17503E', '#2C7A3C', '#64A648', '#AED072', '#ECF4C0']),
    'al_pecan': pk.make_ramp(['#262C34', '#4A4E36', '#7E7A36', '#B4A048', '#DCC878', '#F8EEBE']),
    # pecan bark, grey brown
    'al_pecanbark': pk.make_ramp(['#241E34', '#463C4C', '#746460', '#A48E7C', '#D0B898', '#F2E2C0']),
    # live oak bark: plum (0-3), brown (4-5), copper in the low sun (7-8), gold (10)
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_twig': pk.make_ramp(['#2A2240', '#4C3850', '#765658', '#A47C66', '#D0A882', '#F2D6AC']),
    'al_fern': pk.make_ramp(['#183038', '#2C5640', '#568442', '#94AC4C', '#D2D06C', '#FFF2AC']),
    # Spanish moss: blue-green grey (0-3), grey-green (4-6), gold where the sun is behind it (8-10)
    'al_spanishmoss': pk.make_ramp(['#2A3450', '#4A5A66', '#768474', '#A6A882', '#DEC48C', '#FFECB4']),
    'al_seaoats': pk.make_ramp(['#3A3444', '#6A5C48', '#A48A50', '#D4B466', '#F2D890', '#FFF4C8']),
    # ---- made things
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_brick': pk.make_ramp(['#281630', '#542838', '#8C403A', '#B86448', '#DE9A70', '#FAD2A8']),
    'al_concrete': pk.make_ramp(['#2E3048', '#565A6C', '#868688', '#B2AEA0', '#D8CEB6', '#F6ECD2']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    # polished piano wood
    'al_piano': pk.make_ramp(['#1A0E22', '#381A2A', '#64302A', '#96522E', '#CE8A4C', '#FFD494']),
    'al_brass': pk.make_ramp(['#3A2236', '#74482E', '#B07C2C', '#E2AC42', '#FFD97C', '#FFF6CE']),
    'al_burlap': pk.make_ramp(['#362838', '#645044', '#967A54', '#C2A472', '#E2CA9C', '#FAECCA']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_glass': pk.make_ramp(['#101C36', '#20385A', '#3C6280', '#74949E', '#B8C4B4', '#F6ECC8']),
    # lamps and lit windows: rose (0-2), amber (4-6), bright (8-10)
    'al_lamp': pk.make_ramp(['#42223E', '#86423A', '#CE7C36', '#FAB44E', '#FFDC8E', '#FFF8DE']),
    # welders' and grinding sparks: ember (0-3), orange (4-6), white-gold (8-10)
    'al_spark': pk.make_ramp(['#401832', '#90302E', '#DC5C2C', '#FF9C3C', '#FFD878', '#FFFADC']),
    # red oxide primer
    'al_primer': pk.make_ramp(['#30142E', '#602430', '#963A32', '#BC5E48', '#DE927A', '#FAD0B6']),
    'al_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'al_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'al_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'al_paint_green': pk.make_ramp(['#0E2A36', '#18543F', '#307E4C', '#62A85C', '#A8D088', '#E8F4CC']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    # ---- living things
    # great egret: blue-violet shade (0-3), lilac white (5-6), warm white (8), lit (10)
    'al_egret': pk.make_ramp(['#4A4A80', '#7C7CAE', '#B0A8C8', '#E0CED2', '#FFEFDC', '#FFFCF0']),
    'al_heron': pk.make_ramp(['#161C32', '#323E5A', '#5A6C84', '#8A9AA6', '#C4CAC4', '#FAF2DE']),
    'al_pelican': pk.make_ramp(['#1E1A2C', '#403844', '#6E6262', '#A08E7A', '#D4C09C', '#FCF0CE']),
    # red-tailed hawk
    'al_hawk': pk.make_ramp(['#22182A', '#4C3234', '#825038', '#B87A4C', '#E4B47C', '#FEEBC8']),
    'al_pigeon': pk.make_ramp(['#1C2036', '#3E4460', '#6A6E8A', '#969AAC', '#C6C4C4', '#F2EADC']),
    'al_mockingbird': pk.make_ramp(['#22243A', '#484A5C', '#767478', '#A6A09A', '#D6CEBC', '#FCF4E2']),
    'al_owl': pk.make_ramp(['#241C2E', '#4C3E44', '#7E6656', '#AC906E', '#D8BE96', '#FAEACA']),
    'al_dolphin': pk.make_ramp(['#1E283E', '#3A4C62', '#5E7484', '#8E9EA2', '#C6C6BC', '#F4E8D2']),
    'al_squirrel': pk.make_ramp(['#281E30', '#544044', '#866450', '#B48C66', '#DCB88C', '#FAE6C2']),
    'al_dog': pk.make_ramp(['#24182A', '#543634', '#8E5E3C', '#C08E58', '#E6C08C', '#FFEDCC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('al_dawn', 'al_day', 'al_sunset', 'al_dusk', 'al_after', 'al_night', 'al_fog', 'al_bay', 'al_river', 'al_pool', 'al_gulf', 'al_lake', 'al_foam')   # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the plan of each version: rows and columns on the panel

# far: the first row of water; sun: its middle and radius; rope: the columns of the two ropes at rest and the row they leave the limb; seat: the row of the seat's top at rest;
# reach: how far the swing goes out to each side, in pixels; grown: the first column of the grown-up's sprite and the row of their feet; egret: its first column and the row of its feet
PLAN = {
    True: dict(far=30, sun=(17.5, 25.0, 4.4), rope=(29, 38, 14), seat=49, reach=7.0, grown=(48, 61), egret=(1, 62), boat=(9, 29),
               sky=[(0, 0.2), (8, 1.4), (15, 3.1), (21, 5.2), (26, 7.1), (30, 8.4)],
               clouds=[(17, 27.6, 7.6, 2.0, 3), (5, 26, 7, 0.9, 6), (52, 22, 9, 1.2, 8), (4, 21, 11, 1.0, 11), (50, 27, 8, 0.8, 5)],
               limbs=[([(56, 24), (60, 12), (66, 2)], 3.4, 2.4, 1), ([(55, 18), (47, 6), (38, 1), (30, -3)], 2.8, 1.4, 2),
                      ([(67, 68), (63, 52), (61, 38), (57, 24), (50, 14), (42, 11), (34, 12.4), (25, 10.4), (17, 7), (9, 6.8), (1, 3)], 7.0, 0.6, 3)],
               leaves=[(60, 2, 9, 4), (49, 2, 8, 3.4), (62, 9, 5, 3.4), (39, 1.6, 7, 2.4), (45, 6.6, 6, 2), (26, 6, 6, 1.8), (17, 3.4, 6, 2), (6, 4, 6, 1.8), (1, 9, 4, 1.6), (12, 8.6, 4, 1.2), (61, 16, 3, 2.2), (53, 8, 4, 1.8)],
               fern=(41, 52), moss=[(46, 15, 12, 3, 1), (50, 18, 7, 2, 2), (22, 11, 8, 3, 3), (9, 9, 10, 3, 5), (3, 8, 5, 2, 6), (61, 17, 10, 3, 7)]),
    False: dict(far=41, sun=(17.5, 36.8, 3.9), rope=(29, 38, 33), seat=52, reach=5.0, grown=(46, 62), egret=(1, 62), boat=(8, 40),
                sky=[(0, 0.2), (12, 1.3), (25, 2.8), (30, 4.8), (35, 7.0), (41, 9.2)],
                clouds=[(17, 39.2, 7.4, 1.9, 3), (5, 37.4, 7, 0.9, 6), (49, 36, 9, 0.9, 8), (2, 34, 8, 0.9, 11)],
                limbs=[([(61, 40), (60, 26), (63, 12), (60, 1)], 3.0, 1.4, 1), ([(60, 24), (66, 14)], 2, 1.6, 2),
                       ([(68, 68), (65, 54), (63, 43), (59, 35.5), (51, 32.0), (43, 32.0), (35, 30.6), (26, 31.6), (18, 30.2), (11, 27.8), (5, 25.6), (0, 21)], 6.2, 0.5, 3)],
                leaves=[(62, 2, 5, 3.4), (63, 10, 5, 3), (60, 20, 3.4, 2), (63, 25, 4, 2.4), (3, 22, 5, 2), (5, 29, 5, 1.6), (53, 34, 4, 1.4), (61, 32, 4, 2)],
                fern=(44, 55), moss=[(48, 34, 5, 3, 1), (4, 27, 9, 3, 5), (10, 29, 5, 2, 6), (60, 34, 9, 3, 7), (60, 5, 9, 2, 4)]),
}


# ---- the oak

def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies (0..1), how far off its middle (-1 upper or left edge, 1 lower or right edge) and whether it is inside."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        r = r1 + (r0 - r1) * (1 - s) ** 0.8
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


def bark(T, pts, r0, r1, seed):
    """A limb of the oak: long broken ridges that run with it, plum above and behind, copper and gold on the side the low sun reaches (left and underneath)."""
    along, off, best = tube(pts, r0, r1)
    on = best <= 1.0 + 0.22 * (vn(along / 3.0, np.sign(off), 1.0, seed) - 0.5)
    ridge = vn(along / 5.0, off * 0.42 * (r0 + r1) * 1.2, 1.0, seed + 2) - 0.5
    T.put(on, 'al_bark', whole(2.6 + 1.9 * off + 4.4 * ridge, 2))
    edge = on & (~shifted(on, 1, 0) | (~shifted(on, 0, -1) & (off > 0)))          # the low sun catches the near edge, here and there
    T.lift(edge & (vn(XX / 2.0, YY / 2.6, 1.0, seed + 5) > 0.36), 2.4)
    return on


def leaves(T, blobs, seed, on_sky):
    """Small flat masses of leaves with sky between them: dark blue-green inside, olive toward the sun, the leaves at the sunny edge rimmed with gold."""
    every = np.zeros((N, N), bool)
    for i, (cx, cy, rx, ry) in enumerate(blobs):
        ux, uy = (XX - cx) / rx, (YY - cy) / ry
        on = np.hypot(ux, uy) < 0.50 + 1.05 * (0.6 * vn(XX / 2.6, YY / 1.5, 1.0, seed + i) + 0.4 * _hash(XX, YY, seed + i) - 0.10)
        on &= vn(XX / 1.9, YY / 1.2, 1.0, seed + 40 + i) < 0.80
        g = 0.6 * vn(XX / 1.8, YY / 1.0, 1.0, seed + 80 + i) + 0.4 * _hash(XX, YY, seed + 81 + i) - 0.5
        T.put(on, 'al_liveoak', whole(3.9 - 1.5 * ux + 0.8 * uy + 3.6 * g, 2))
        every |= on
    rim = every & ~shifted(every, 1, 0) & on_sky
    T.lift(rim & (_hash(XX, YY, seed + 7) > 0.30), whole(1.6 + 1.8 * vn(XX, YY, 5.0, seed + 9), 2))
    return every


def ferns(T, wood, a, b):
    """Resurrection fern: small upright tufts along the top of the limb between two columns."""
    for x in range(a, b + 1):
        col = np.nonzero(wood[:, x])[0]
        if len(col):
            h = int(0.4 + 2.4 * float(vn(np.array(x / 1.6), np.array(0.0), 1.0, 31)))
            for j in range(h + 1):
                T.dot(x, col[0] - j + 1, 'al_fern', 3.4 + 1.2 * j + (x % 3 == 0))


def drape(T, x, y, long, wide, seed, lean):
    """Spanish moss: a few thin wisps from one twig, each with its own length, thinning out downward; the ends drift by `lean` pixels."""
    for i in range(wide):
        n = max(2, int(round(long * (1.0 if i == wide // 2 else 0.25 + 0.45 * float(_hash(i, 1, seed))))))
        for j in range(n):
            t = j / max(long - 1, 1)
            x_ = x + i + 0.7 * np.sin(j / 2.3 + seed) * min(1, j / 3) + lean * t ** 1.5 * long / 11.0
            T.dot(x_, y + j, 'al_spanishmoss', 3.2 + 1.6 * (i == 0) + 1.6 * t + 1.6 * float(_hash(i, j // 2, seed + 5)))


def breeze(p, x):
    """How far a breath of air moves the ends of the moss, in pixels: once out and back a loop, passing from right to left."""
    return 1.5 * np.sin(2 * np.pi * (p / BEATS + x / 90.0))


# ---- sky and bay

_STILL = {}


def sky(art):
    """The evening sky with the sun going into thin bands of cloud, and a trace of the far shore."""
    P = PLAN[art]
    sx, sy, r = P['sun']
    T = Tones()
    d = np.hypot((XX - sx) / 1.5, YY - sy)
    glow = 1.4 * np.clip(1 - d / 13.0, 0, 1) ** 1.3 * (YY > (0 if art else 28))
    T.put(YY >= 0, 'al_sunset', whole(sky_steps(P['sky'], YY) + glow, 4))
    disc = (np.hypot(XX - sx, YY - sy) < r) & (YY < P['far'] - 2)              # its foot is lost in the haze: a disc joined to its path is a mushroom
    T.put(disc, 'al_lamp', whole(9.4 - 0.16 * (YY - sy + r), 2))
    for cx, cy, half, thick, seed in P['clouds']:
        u = (XX - cx) / half
        y = cy + 0.9 * np.sin(u * 2.2 + seed) + 0.8 * (vn(XX / 6.0, 0 * XX, 1.0, seed) - 0.5)
        w = thick * (1 - np.abs(u) ** 1.6) * (0.45 + 1.1 * vn(XX / 4.0, 0 * XX, 1.0, seed + 1))
        on = (np.abs(YY - y) < w) & (np.abs(u) < 1)
        near = np.clip(1 - np.hypot((XX - sx) / 1.6, YY - sy) / 12.0, 0, 1)
        base = float(np.interp(cy, [q for q, _ in P['sky']], [v for _, v in P['sky']]))
        T.put(on, 'al_sunset', whole(np.clip(base - 1.9 + 1.0 * near, 1, 8), 4))
        T.lift(on & ~shifted(on, 0, -1) & (vn(XX / 3.0, 0 * XX, 1.0, seed + 2) > 0.35), 1.6 + 1.0 * near)
    far = (YY == P['far'] - 1) & (XX > 43)
    T.put(far & (vn(XX / 6.0, 0 * XX, 1.0, 4) > 0.2), 'al_sunset', 5.6)
    return T


def bay(art, p, sky_im):
    """The bay, very calm: the sky's gold and rose in it far out, bronze and olive nearer, blue-green in the shallows, in long level strokes; the sun's path in fixed bars that only breathe."""
    P = PLAN[art]
    far = P['far']
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    broad = vn(XX / (15 - 5 * t), YY / 1.1, 1.0, 21) - 0.5
    fine = vn(XX / 4.0, YY / 0.9, 1.0, 23) - 0.5
    slow = np.round(2 * np.sin(2 * np.pi * (p / BEATS + vn(XX / 9.0, YY / 1.0, 1.0, 25)))) / 2
    shade = np.clip((XX - 34) / 30.0, 0, 1) * t                 # the oak's own dark double lies over the shallows on the right
    step = np.interp(t, [0, 0.05, 0.12, 0.35, 0.65, 1.0], [7.9, 7.7, 6.7, 4.6, 2.6, 1.2]) + 1.6 * broad + 1.1 * fine + 0.22 * slow - 1.6 * shade
    im = colours('al_bay', whole(step, 4))
    # the upper sky lies in the water too, in long strokes: rose far out, mauve and blue-violet toward us
    mid = np.exp(-((XX - P['rope'][1]) / 16.0) ** 2 - ((t - 0.4) / 0.22) ** 2)                 # and most of all behind the child, so that brown skin stands on rose
    m = np.clip(sky_steps([(0, 7.3), (0.3, 5.0), (0.65, 2.7), (1, 0.8)], t) + 1.0 * fine + 0.2 * slow - 1.0 * shade + 0.9 * mid, 0, 10)
    mix = np.round(np.clip((vn(XX / 10.0, YY / 1.2, 1.0, 27) - 0.42 + 0.34 * mid) * 5, 0, 1) * 3)[..., None] / 3 * 0.85
    im = im * (1 - mix) + colours('al_sunset', whole(m, 4)) * mix
    return im


def path(art, p):
    """The sun's light on the water as steps of its own ramp and how much of it there is (0..1): bars in fixed places, close together under the sun, few and loose toward us."""
    P = PLAN[art]
    far, sx = P['far'], P['sun'][0]
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    half = 3.0 + 5.0 * t
    row = np.floor(YY)
    mid = sx + 2.4 * (_hash(0 * XX, row, 33) - 0.5) * (0.6 + t)
    d = np.abs(XX - mid) / (half * (0.45 + 0.75 * _hash(0 * XX, row, 34)))
    gap = vn(XX / 2.2, row * 3.0, 1.0, 35) < 0.10 + 0.42 * t
    on = (YY >= far) & (d < 1) & ~gap & (t < 0.80) & ((t < 0.3) | (_hash(0 * XX, row, 39) > 0.22 + 0.25 * t))
    on &= (XX > 14) | (t < 0.4)                                 # none behind the egret's bill
    on &= (YY % 2 == 0) | (t < 0.4)                             # near bars are one row deep: two joined make a shape with ears
    breathe = np.round(3 * np.sin(2 * np.pi * (p / BEATS + 2 * vn(XX / 6.0, YY / 1.0, 1.0, 37)))) / 3
    step = 10.0 - 1.6 * t - 2.2 * d + 0.35 * breathe
    return on, whole(step, 4)


RIPPLE = 28                            # the pose at which the toes touch the water


def rings(im, art, p):
    """Two flat rings run out from where the toes touched, each a lit crest with a dark back; they thin out as they widen, and break the bars of the sun's path as they cross it."""
    P = PLAN[art]
    cx, cy = P['rope'][1] - 12.5, P['seat'] + 7
    for lag, most in ((0, 1.0), (6, 0.7)):
        age = (p - RIPPLE - lag) % BEATS + 0.5
        fade = float(np.clip((14.0 - age) / 8.0, 0, 1)) * most
        if fade <= 0:
            continue
        r = 1.2 + 1.15 * age
        if lag:                                                        # the second one only once it is open: a filled spot inside a ring is an eye
            fade *= float(np.clip((r - 3.5) / 3.0, 0, 1))
        e = np.hypot(XX - cx, (YY - cy) * 2.7) - r
        lit = np.clip(1 - np.abs(XX - P['sun'][0]) / 16.0, 0, 1)               # brighter where the crest crosses the sun's path
        for on, st, k in ((np.abs(e) < (1.15 if r > 4 else 1.7), 6.6 + 2.6 * lit, 0.85), ((e <= -1.15) & (e > -2.6) & (r > 5), 1.2 + 0 * lit, 0.4)):
            on &= YY >= P['far'] + 8
            im[on] = im[on] * (1 - fade * k) + colours('al_bay', whole(st, 4))[on] * fade * k


def doubles(im, art, p):
    """What the swing and the child leave in the shallows under them: a few dark level dashes that go with them."""
    P = PLAN[art]
    dx, _ = swing(art, p)
    x0, y = P['rope'][0] + dx, P['seat'] + 8
    for j, (a, b, name, st, w) in enumerate(((0, 8, 'al_timber', 3.0, 0.45), (1, 7, 'al_cloth_red', 3.4, 0.30), (3, 6, 'al_cloth_teal', 3.6, 0.38), (2, 7, 'al_cloth_teal', 3.0, 0.24))):
        on = box(x0 + a - j % 2, y + j, x0 + b - j % 2, y + j)
        im[on] = im[on] * (1 - w) + colours(name, np.full((N, N), st))[on] * w


# ---- the swing

TURN = 16                              # poses to a full swing out and back: two a loop


def swing(art, p):
    """Where the swing is at pose p: pixels to the right of rest (negative: out over the water) and up."""
    P = PLAN[art]
    a = -P['reach'] * np.cos(2 * np.pi * p / TURN)
    long = P['seat'] - P['rope'][2]
    return int(round(a)), int(round(long - np.sqrt(long ** 2 - a ** 2)))


HEAD = ['....hhhh...',
        '...hhhhhh..',
        '...sshhhhh.',
        '...seshhhh.',
        '...sssSh...']
TOP = ['....f...sS...f..',
       '.....aaattTTa...',
       '.......tttTT....',
       '.......tttTT....',
       '........ttTT....']
KID = {
    'out': (['kk...yyyyYY.....', 'kllllyyyyyYY....', '...LLL..........'], 1),
    'mid': (['.....yyyyYY.....', '..lllyyyyyYY....', '..lL............', '.llL............', '.lL.............', 'kkL.............', 'kk..............'], 5),
    'touch': (['.....yyyyYY.....', '..lllyyyyyYY....', '..llL...........', '..lL............', '..lL............', '.llL............', '.lL.............', 'kk..............', 'k...............'], 7),
    'tuck': (['.....yyyyYY.....', '..lllyyyyyYY....', '..llL...........', '...lL...........', '...llL..........', '....lkk.........', '.....kk.........'], 5),
}
LEGS_AT = {11: 'mid', 12: 'mid', 26: 'mid', 27: 'touch', 28: 'touch', 29: 'touch', 30: 'mid', 18: 'mid', 2: 'mid'}


def pose_of(p):
    """Legs out as the swing flies forward, tucked under as it falls back; once a loop, let down so that the toes touch the water."""
    return LEGS_AT.get(p, 'out' if p % TURN in (13, 14, 15, 0, 1) else 'tuck')


KINK = dict(h=('al_hair', 0.8), s=('al_skin', 3.3), S=('al_skin', 2.1), e=('al_hair', 0.0), f=('al_skin', 3.6), a=('al_skin', 3.0), t=('al_cloth_teal', 6.0), T=('al_cloth_teal', 4.0),
            y=('al_cloth_red', 6.2), Y=('al_cloth_red', 4.4), l=('al_skin', 3.0), L=('al_skin', 1.8), k=('al_cloth_red', 7.0))


def child(T, art, p):
    """The two ropes, the wide seat and the child on it, facing the water."""
    P = PLAN[art]
    dx, up = swing(art, p)
    a, b, top = P['rope']
    y = P['seat'] - up
    for x in (a, b):
        for r in range(top, y):
            T.dot(x + dx * (r - top) / (y - top), r, 'al_bark', 1.0 if r % 4 else 2.4)
    x0 = b + dx - 13
    legs, low = KID[pose_of(p)]
    lean = int(round(-dx * 7.0 / (y - top)))                       # the ropes' slant: hands stay on them, and the body leans with them
    T.put(box(x0 + 3, y, x0 + 14, y), 'al_timber', 7.6)
    T.put(box(x0 + 3, y + 1, x0 + 14, y + 1), 'al_timber', 4.4)
    T.sprite(TOP, x0 + lean, y - 3, KINK)
    T.sprite(legs, x0, y - 1 + low, KINK)
    T.sprite(HEAD, x0 + 4 + lean, y - 8, KINK)


GROWN_HEAD = ['..hhhhh.',
              '..hhhhhh',
              '..sshhhh',
              '..seshhh',
              '..sssSh.',
              '...sSS..']
GROWN = {
    'wait': ['....utttT.',
             '...utttTTT',
             '...tattTTT',
             '..aa.utTTT',
             '.aa.uttTTT',
             '.f..utttT.',
             '....utttT.',
             '....ddDDC.',
             '....cddDC.',
             '....cddDC.',
             '....cdDDC.',
             '....cd.DC.',
             '....cd.DC.',
             '....cd.DC.',
             '....cd.DC.',
             '...kkkKKK.'],
    'push': ['....utttT.',
             'faaauttTTT',
             'faaauttTTT',
             '....uttTTT',
             '....uttTTT',
             '....utttT.',
             '....utttT.',
             '....ddDDC.',
             '....cddDC.',
             '....cddDC.',
             '....cdDDC.',
             '...cd..DC.',
             '...cd..DC.',
             '...cd...DC',
             '..cd....DC',
             '..kkk...KK'],
}
GINK = dict(KINK, h=('al_hair', 1.2), s=('al_skin', 4.4), S=('al_skin', 3.0), f=('al_skin', 4.8), a=('al_skin', 4.2), u=('al_cloth_yellow', 7.0), t=('al_cloth_yellow', 5.8), T=('al_cloth_yellow', 4.2),
            c=('al_denim', 5.4), d=('al_denim', 4.2), D=('al_denim', 3.0), C=('al_denim', 2.0), k=('al_cloth_white', 7.4), K=('al_cloth_white', 4.0))


def grown(T, art, p):
    x, foot = PLAN[art]['grown']
    pose = 'push' if p % TURN in (7, 8, 9) else 'wait'
    x -= pose == 'push'
    T.sprite(GROWN[pose], x, foot, GINK)
    T.sprite(GROWN_HEAD, x + 2, foot - 16, GINK)


# ---- the egret

BODY = ['.....www..',
        '...wwwwww.',
        '.nwwwwwwn.',
        'nn.nnnn...']
NECK = {'rest': ['......www....',
                 '......wewYYy.',
                 '......ww.....',
                 '.......ww....',
                 '.......nw....'],
        'tall': ['.......www...',
                 '.......wewYYy',
                 '.......ww....',
                 '........w....',
                 '........w....',
                 '.......nw....'],
        'aim': ['.........ww...',
                '........wewY..',
                '........w..Yy.',
                '.......nw.....'],
        'strike': ['.......nww....',
                   '.........ww...',
                   '..........w...',
                   '..........nw..',
                   '..........wew.',
                   '...........wY.',
                   '............y.']}
LEGS = {'stand': ['...l.m....', '...l.m....', '...l.m....', '...l..m...', '..ll.mm...'],
        'lift': ['...l.m....', '...l.mm...', '...l..m...', '...l......', '..ll......'],
        'step': ['...l.m....', '...l..m...', '...l..m...', '...l...m..', '..ll..mm..']}
EINK = dict(w=('al_egret', 8.4), n=('al_egret', 5.0), m=('al_egret', 3.0), e=('al_hair', 0.2), Y=('al_paint_yellow', 6.4), y=('al_paint_yellow', 5.0), l=('al_iron', 2.4))
EINK_LEGS = dict(l=('al_iron', 2.6), m=('al_iron', 1.4))
# what the bird does, pose by pose: the rings reach it, it looks up, takes one slow step, aims, strikes, looks round and draws the foot back
HUNT = [('tall', 'stand')] * 4 + [('tall', 'lift')] * 3 + [('tall', 'step')] * 2 + [('aim', 'step')] * 3 + [('strike', 'step')] * 2 + [('aim', 'step')] + [('tall', 'step')] * 4 + [('rest', 'step')] * 3 + [('rest', 'lift')] * 2 + [('rest', 'stand')] * 8


def egret(T, art, p):
    x, foot = PLAN[art]['egret']
    neck, legs = HUNT[p]
    T.sprite(LEGS[legs], x, foot, EINK_LEGS)
    T.sprite(BODY, x, foot - 5, EINK)
    T.sprite(NECK[neck], x, foot - 1 if neck == 'strike' else foot - 9, EINK)


# ---- the sailboat

SAIL = [['...M..', '..jMM.', '..jMM.', '.jjMMM', '.hhhh.'], ['...M..', '...M..', '...MM.', '..jMM.', '..hh..']]
SINK = dict(M=('al_dusk', 5.0), j=('al_dusk', 6.6), h=('al_dusk', 1.6))


def boat(T, art, p):
    """A small sailboat far out: it sails across the sun's light, comes about, and sails back over the same water, so the loop closes on its own."""
    x, foot = PLAN[art]['boat']
    q = (p + 5) % BEATS
    out = q if q < 16 else 32 - q
    x += int(round(12 * float(ease(out / 16.0))))
    T.sprite(SAIL[q in (0, 1, 15, 16, 17, 31)], x, foot, SINK, flip=2 <= q < 16)


# ---- the shore

def shore(T, art, front):
    """The low marshy bank: behind the people a hummock of grass at the oak's foot; in front (front True) loose fans of gold cordgrass at the left and along the bottom edge."""
    if not front:
        top = np.round(curve([(36, 66), (41, 62.4), (47, 60.4), (54, 59.0), (64, 57)], XX) + 1.2 * (vn(XX, 0 * XX, 2.4, 51) - 0.5))
        on = YY >= top
        T.put(on, 'al_marsh', whole(3.6 + 2.4 * (vn(XX / 1.5, YY / 1.6, 1.0, 53) - 0.5) - 0.3 * (YY - top), 2))
        T.lift(on & (YY == top), 1.6)
        return
    for x, h, lean, s, tufts in BLADES:
        for j in range(h):
            u = j / h
            T.dot(x + lean * u ** 1.7, 63 - j, 'al_marsh', s - 2.6 * (1 - u) ** 2 + 1.8 * (j == h - 1 and h > 4))


def _blades():
    """Cordgrass in clumps of unlike height, each blade its own tone and its own bend; low where the egret's legs stand."""
    out = []
    for c, (cx, n, h, spread) in enumerate(((-2, 6, 9, 3), (3, 5, 4, 5), (9, 4, 2, 6), (16, 6, 7, 4), (21, 5, 6, 4), (26, 4, 3, 5), (34, 4, 3, 4), (42, 4, 5, 3))):
        for i in range(n):
            a, b, q = (float(_hash(c, i, k)) for k in (3, 4, 6))
            side = (i + 0.5) / n - 0.5
            out.append((cx + spread * side + 0.6 * (a - 0.5), max(2, int(h * (0.6 + 0.5 * b))), side * h * 0.75, 4.0 + 3.4 * q, c))
    return sorted(out, key=lambda b: b[3])


BLADES = _blades()


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S_ = sky(art)
        im = np.zeros((N, N, 3))
        S_.lay(im)
        T = Tones()
        shore(T, art, False)
        wood = np.zeros((N, N), bool)
        for pts, r0, r1, seed in P['limbs']:
            wood |= bark(T, pts, r0, r1, seed)
        sky_on = ~wood & (YY < P['far'])
        leaves(T, P['leaves'], 60, sky_on)
        ferns(T, wood, *P['fern'])
        _STILL[art] = (im, T)
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    back, tree = still(art)
    im = back.copy()
    water = bay(art, p, back)
    on, step = path(art, p)
    water[on] = (0.1 * water + 0.9 * colours('al_bay', step))[on]
    doubles(water, art, p)
    rings(water, art, p)
    wet = YY >= P['far']
    im[wet] = water[wet]
    T = Tones()
    boat(T, art, p)
    T.lay(im)
    T = tree.copy()
    for x, y, long, wide, seed in P['moss']:
        drape(T, x, y, long, wide, seed, breeze(p, x))
    child(T, art, p)
    grown(T, art, p)
    egret(T, art, p)
    shore(T, art, True)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_sunset', i / 10))) for t in TEXT_LIGHT for i in range(0, 31)) >= 4.55
    skies = {'sunset': [(y, pk.shade('al_sunset', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
