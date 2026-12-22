"""ribblehead-steam: a steam train crosses the long stone viaduct on a frosty Yorkshire moor, its steam lit gold, sheep moving off below; United Kingdom, on a 64x64 LED panel.

The picture. The long straight viaduct at Ribblehead crosses the whole panel at a gentle angle, seen from the moor below it: tall tapering piers and round arches, all of one size, growing smaller
with distance on one straight perspective. The low sun, behind us and to the left, turns its face honey; the piers' sides and the arches' undersides stay blue-grey. Through the arches show the sky,
a long flat-topped hill under thin frost and the tawny moor behind, striped by the viaduct's own long shadow, which falls away from us as the sun stands on our side. In front: sheep on the moor,
blue frost lying in the hollows and a dry-stone wall. An invented engine, dark plum-slate, draws a tender and three deep teal coaches with a cream band. No name, number or crest, and no real
railway's colours.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Frame 0: the train well out on the viaduct, its steam streaming back over the coaches. It runs on toward us
and off to the right; its steam lies over the empty line, thins and clears; the sheep wander back, grazing. Then the engine comes in at the far end, the sheep turn, trot off a few steps and look
up, and the train is where it began. It moves 6.8 m a pose, so a lap of 32 poses is 218 m and the join is an ordinary step.

The face. The clock stands on plain sky; the viaduct, the train and all of the steam stay below row 28.

Scale. One pinhole camera per version, the eye 2 m over the moor. An arch and its pier 15.5 m, the opening 13.7 m, the parapet 22.5 m over the ground in the art and 19 m on the face (the real one
is up to 32 m high in the middle and lower toward its ends). Art: 1.2 px a metre at the right edge to 0.64 at the left (an arch 19 px down to 6); face: 1.0 to 0.55. The train is drawn 1.45 times over
true size in height (1.55 on the face) so that it reads: 5 to 8 rows for the engine. The viaduct is 5 m through, less than the real one, so that daylight shows through the far arches. All piers are alike,
though one source has every sixth thicker, so that the spacing stays steady; each stands even about its own middle, and only the nearest one in the art is thick enough to show its taper. Sheep 6 to 9 px
long by their distance, 0.7 m at the shoulder.

Set here: `Line` (a straight viaduct traced from its measures: `row`, `at`, `scale`, `stone`), `trace`, `shaded` (its shadow on rising ground), `texture` and `lay_train` (a train in metres laid on
the line), `steam` (one cloud from many billows, shaded as one), `SHEEP`, `walk`, `flock`, the wall in `moor`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ribblehead-steam'
FRAMES, SPEED = 48, 200
META = {"title": "Ribblehead", "category": "nature",
        "description": "A steam train crosses the long stone viaduct at Ribblehead on a frosty Yorkshire morning, its steam lit gold by the low sun, sheep moving off across the moor below. "
                       "#yorkshire #steamtrain #pixelart"}
# the series' dark text pair, for pale winter skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- skies
    # winter dawn away from or beside the sun: slate blue (0-2), blue-grey (3-5), rose (6-7), honey cream (8-10)
    'uk_dawn': pk.make_ramp(['#34466E', '#5E759E', '#8A9FC2', '#C2B4C4', '#F0CDB0', '#FFECC8']),
    # pale cold winter blue
    'uk_day': pk.make_ramp(['#2C4468', '#4C6E96', '#7698BA', '#A4BED2', '#D0DEE2', '#F4F2E8']),
    # low gold over the moor and the plain: slate (0-1), mauve grey (2-3), amber (4-5), honey (6-8), cream (9-10)
    'uk_honey': pk.make_ramp(['#3C4260', '#746C80', '#B49080', '#E4B474', '#FAD690', '#FFF0C8']),
    # sunset over the sea: violet (0-3), rose (4-5), apricot (6-8), pale gold (9-10)
    'uk_sunset': pk.make_ramp(['#2A2450', '#544078', '#965A80', '#DC7E6C', '#FAB070', '#FFE2A8']),
    # dusk: slate blue overhead (0-4), mauve (5-6), rose at the horizon (7-9)
    'uk_dusk': pk.make_ramp(['#141C38', '#243256', '#405078', '#746C90', '#BC8494', '#F2B49C']),
    # mist on river and moor: blue in shade, cream where the sun is in it
    'uk_mist': pk.make_ramp(['#4A5876', '#7082A0', '#98A8BE', '#C0C6CE', '#E6DCCC', '#FFF2DC']),
    # ---- ground
    # hoar frost: blue shade (0-4), pale blue (5), honey (7-8), honey white (9-10)
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    # snow: violet blue shade, rose in pink light, cream
    'uk_snow': pk.make_ramp(['#2E3A66', '#5A6CA0', '#8E9CC8', '#C8BCD6', '#F4CCC6', '#FFEEDC']),
    # winter grass under frost: blue-green shade, sage, straw gold in the sun
    'uk_grass': pk.make_ramp(['#16283A', '#2C4A56', '#4C6E6A', '#7E9474', '#B8B678', '#ECE0A8']),
    # moor: heather brown to tawny gold
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_sand': pk.make_ramp(['#2C3040', '#565460', '#8A7E74', '#B8A284', '#DEC8A0', '#FAECCC']),
    # ---- water
    # a clear shallow chalk stream: deep blue-green, weed green, the sky at 6-10
    'uk_stream': pk.make_ramp(['#0E2234', '#1C3E50', '#32606C', '#5C8890', '#98B4B8', '#DCE4DA']),
    # the Thames: grey-green to pearl
    'uk_thames': pk.make_ramp(['#141E2A', '#2A3A46', '#46585E', '#6E7E7E', '#A6ACA2', '#E4DCC6']),
    # the green Atlantic swell, light through it at 6-8
    'uk_swell': pk.make_ramp(['#08202A', '#10404A', '#1C665E', '#40927A', '#88C0A0', '#D6ECCC']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    # foam: blue shade, white, cream; tint it toward the sky's ramp
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    # ---- stone
    # Cotswold limestone: blue-violet in frost shade (0-4), honey in the sun (6-8), cream gold (9-10)
    'uk_honeystone': pk.make_ramp(['#1E2A4E', '#3E4C74', '#6E7898', '#BE8E62', '#EEBA66', '#FFE4A4']),
    # stone-tile roofs: slate blue shade, lichen brown, honey grey in the sun
    'uk_stonetile': pk.make_ramp(['#1C2744', '#384868', '#5E6E8C', '#8E7064', '#C4905C', '#F0CE90']),
    # pale northern limestone (Ribblehead, Hadrian's Wall)
    'uk_limestone': pk.make_ramp(['#262C40', '#4C5468', '#7C808C', '#ACA496', '#DCCCA6', '#FAEECC']),
    'uk_basalt': pk.make_ramp(['#0C1018', '#1E2630', '#38424A', '#62645E', '#9E947C', '#DECCA2']),
    'uk_sarsen': pk.make_ramp(['#20263A', '#40485C', '#686C78', '#989082', '#CEB88E', '#F6E4BA']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    # clay pantiles and red brick
    'uk_pantile': pk.make_ramp(['#2A1A2E', '#5A2C3A', '#94423A', '#C46444', '#E69260', '#FACC9C']),
    'uk_brick': pk.make_ramp(['#28182A', '#522A38', '#80423E', '#AC6450', '#D29272', '#F2C8A4']),
    # ---- trees and reeds
    # bare twigs: plum brown, grey-brown, frosted at 8-10
    'uk_twig': pk.make_ramp(['#1E1A2C', '#3A3244', '#5E5058', '#8A7468', '#BCA488', '#EEDCB8']),
    'uk_bark': pk.make_ramp(['#161424', '#2C2838', '#4A4148', '#6E5E54', '#A08664', '#DCBE8A']),
    'uk_reed': pk.make_ramp(['#262436', '#4C4648', '#7C6A4C', '#AE9054', '#DCC07A', '#F8E8B8']),
    'uk_evergreen': pk.make_ramp(['#0C1822', '#162E34', '#264A44', '#40684E', '#728E60', '#B4BE88']),
    # ---- made things
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    # painted bridge blue
    'uk_steelblue': pk.make_ramp(['#101E3C', '#1E3C68', '#346496', '#6494BA', '#A4C2D2', '#E6ECE4']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    # rust-red sails
    'uk_sail': pk.make_ramp(['#26121E', '#542028', '#8A342C', '#B85636', '#DE8A54', '#F8C692']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    # an invented engine's dark plum-slate paint, no railway's green, black, blue or maroon
    'uk_engine': pk.make_ramp(['#0E0C18', '#221C34', '#3A3050', '#5C4C68', '#94807C', '#DCC8A0']),
    # lamps and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    # steam and smoke: blue below, gold where they reach the sun
    'uk_steam': pk.make_ramp(['#38466A', '#647698', '#96A6BE', '#CCCACC', '#F8DCAC', '#FFF6E0']),
    'uk_smoke': pk.make_ramp(['#3A4A70', '#5C6E96', '#8494B4', '#B8AEB8', '#F0C896', '#FFE8C0']),
    # house paints
    'uk_paint_red': pk.make_ramp(['#2A1230', '#661C34', '#A4302E', '#D25440', '#F08E68', '#FFCCA8']),
    'uk_paint_yellow': pk.make_ramp(['#3A3048', '#7A6048', '#BC9038', '#E8BC48', '#FADC84', '#FFF4C8']),
    'uk_paint_blue': pk.make_ramp(['#141E48', '#243E7A', '#3E68A8', '#6E98C4', '#AACADC', '#E8F0EA']),
    'uk_paint_green': pk.make_ramp(['#10242E', '#1E4844', '#357058', '#669A70', '#A6C69A', '#E4EECC']),
    'uk_paint_rose': pk.make_ramp(['#34223E', '#6A425E', '#A66A7C', '#D49894', '#F2C4B0', '#FFE8D4']),
    # ---- living things
    'uk_sheep': pk.make_ramp(['#282A3A', '#525266', '#86828A', '#B8AE9E', '#E4D4B0', '#FCF0D2']),
    # reindeer: grey-brown bodies (2-5), pale necks (7-9)
    'uk_reindeer': pk.make_ramp(['#201C2A', '#42383E', '#6A5A52', '#968470', '#C8B69C', '#F2E6D0']),
    'uk_pony': pk.make_ramp(['#1A121A', '#3A2428', '#643E30', '#926042', '#C49668', '#F0D2A4']),
    'uk_seal': pk.make_ramp(['#1E222E', '#40464E', '#6C6E6E', '#9E9A8E', '#D0C6AE', '#FAF2DC']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    # mallard browns: dark (0-2), brown (3-6), buff breast and pale flank (7-10)
    'uk_duck': pk.make_ramp(['#14121C', '#34282A', '#5E4634', '#8C6C4A', '#C0A27C', '#EEDFC2']),
    # a drake's head, dark green with a sheen
    'uk_drake': pk.make_ramp(['#08161C', '#0E3030', '#16544A', '#2C7E62', '#6AAE84', '#C0E0B4']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_green': pk.make_ramp(['#0E2428', '#184A38', '#2A6E42', '#549A50', '#9AC67E', '#E2F0C8']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
})
FINE = ('uk_dawn', 'uk_day', 'uk_honey', 'uk_sunset', 'uk_dusk', 'uk_mist', 'uk_frost', 'uk_snow', 'uk_stream', 'uk_thames', 'uk_swell', 'uk_sea', 'uk_foam')   # quarter steps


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



# ---- this picture's own materials

pk.register_ramps({
    # the viaduct's limestone: blue-grey in the shade of the arches (1-4), honey in the low sun (6-8)
    'uk_ribblehead_stone': pk.make_ramp(['#1E2848', '#40507A', '#707E9E', '#B89678', '#E8BC7C', '#FFE6B4']),
    # the coaches' deep teal, an invented colour
    'uk_ribblehead_teal': pk.make_ramp(['#08182A', '#0E3040', '#16505A', '#2C7674', '#6CA894', '#C4DCB8']),
    # the coaches' cream band and roofs
    'uk_ribblehead_cream': pk.make_ramp(['#3C4058', '#6E6E80', '#A89E98', '#D8C8A8', '#F6E2B4', '#FFF4D8']),
})


# ---- the viaduct, traced from its measures in metres

PITCH, SPAN = 15.5, 13.7              # an arch and its pier; the opening at the springing
PIER_TOP, PIER_FOOT = 1.8, 3.6        # a pier's thickness under the arch and 24 m further down
STEP_AT = 3.0                         # where a pier's taper shows as a step, over the eye
CROWN = 2.4                           # masonry from an arch's crown to the parapet's top
DEEP = 5.0                            # through the viaduct from face to face
EYE = 2.0                             # the eye over the moor
SUB = 5                               # samples a pixel each way


class Line:
    """The viaduct's straight line through a pinhole camera: f px a metre at 1 m, the horizon on row h. Its scale (px a metre) runs evenly from `left` at column 0 to `right` at column 63, as it does
    for any straight level line. A point is (s, t, y): s m along it toward the near end, t m back from its face, y m over the eye. `top`: the parapet's top over the eye; `s0`: where a pier stands."""

    def __init__(self, f, h, left, right, top, s0):
        self.f, self.h, self.top, self.s0 = f, h, top, s0
        self.slope, self.mid = (right - left) / 63.0, (left + right) / 2
        a = np.arctan(self.slope / self.mid * f)
        self.nx, self.nz = np.sin(a), np.cos(a)
        self.D = f * self.nz / self.mid

    def scale(self, x):
        return self.mid + self.slope * (np.asarray(x, float) - 31.5)

    def row(self, x):
        """The parapet's whole row at a column."""
        return np.floor(self.h - self.top * self.scale(x) + 0.5).astype(int)

    def at(self, x, t=0.0):
        """How far along (s) the plane t m behind the face is seen at column x."""
        d = (np.asarray(x, float) - 31.5) / self.f
        z = (self.D + t) / (d * self.nx + self.nz)
        return z * (d * self.nz - self.nx)

    def col(self, s, t=0.0):
        """The column where the point s along and t back is seen."""
        return 31.5 + self.f * ((self.D + t) * self.nx + s * self.nz) / ((self.D + t) * self.nz - s * self.nx)

    def stone(self, s, y):
        """Whether the wall is solid at s along and y up: 0 open, 1 wall."""
        k = np.round((s - self.s0) / PITCH - 0.5)
        u = np.abs(s - self.s0 - (k + 0.5) * PITCH)       # from the middle of the nearest arch
        spring = self.top - CROWN - SPAN / 2
        taper = (PIER_FOOT - PIER_TOP) / 2 / 24.0
        half = np.where(y > spring, np.sqrt(np.clip((SPAN / 2) ** 2 - (y - spring) ** 2, 0, None)), SPAN / 2 - taper * (spring - y))
        return ((u >= half) | (y > self.top - CROWN)) & (y <= self.top)


SUN_UP = np.tan(np.radians(9.0))
SUN = (-0.74, -0.67)                  # toward the sun, on the ground: (along, back): behind us, a little to the left, so faces are lit and the piers' visible sides are not
RISE = 0.105                          # the moor climbs away behind the viaduct


def shaded(L, s, t, y):
    """Where the viaduct keeps the sun off points behind it."""
    out = np.zeros(np.shape(s), bool)
    for d in (0.0, DEEP / 2, DEEP):
        k = (t - d) / -SUN[1]
        out |= (k > 0) & L.stone(s + SUN[0] * k, y + SUN_UP * k)
    return out


def trace(L):
    """What each pixel sees of the viaduct and the moor behind it: 0 past it, 1 its sunlit face, 2 a pier's side in shade, 3 an arch's underside, 4 moor in the sun, 5 moor in its shadow; and the
    place along and the height seen on the face."""
    votes = np.zeros((6, N, N))
    o = (np.arange(SUB) + 0.5) / SUB - 0.5
    for oy in o:
        for ox in o:
            d, e = (XX + ox - 31.5) / L.f, (L.h - YY - oy) / L.f
            a = d * L.nx + L.nz
            kind = np.zeros((N, N), int)
            # the moor behind: a plane climbing from the viaduct's foot
            z = (-EYE - RISE * L.D) / np.where(np.abs(e - RISE * a) < 1e-6, 1e-6, e - RISE * a)
            t = z * a - L.D
            on = (z > 0) & (t > 0) & (t < 330)
            sh = shaded(L, z * (d * L.nz - L.nx), t, z * e)
            kind[on] = np.where(sh, 5, 4)[on]
            open_ = np.ones((N, N), bool)
            for i, t in enumerate(np.linspace(0, DEEP, 13)):
                z = (L.D + t) / a
                s, y = z * (d * L.nz - L.nx), z * e
                hit = open_ & L.stone(s, y) & (y > -EYE - 1.5)
                inner = np.where(y > L.top - CROWN - SPAN / 2, 3, 2)
                kind = np.where(hit, 1 if i == 0 else inner, kind)
                open_ &= ~hit
            for k in range(6):
                votes[k] += kind == k
    # stone where it covers half the pixel or more, whatever lies behind it, so that a pier's edges run clean
    stone = votes[1] + votes[2] + votes[3]
    behind = np.array([0, 4, 5])[votes[[0, 4, 5]].argmax(0)]
    kind = np.where(stone < SUB ** 2 / 2, behind, np.where(votes[1] >= votes[2] + votes[3], 1, np.where(votes[2] >= votes[3], 2, 3)))
    # below the arches each pier is laid by whole columns about its own middle: even sides, and its taper a pixel a side, half a pixel first, on a pier 3 px thick or more; a thinner one keeps its width
    spring, foot = L.top - CROWN - SPAN / 2, -EYE - 1.5
    y = (L.h - YY) / L.scale(XX)
    soft = np.zeros((N, N), bool)
    low = (y <= spring) & np.isin(kind, (1, 2, 3))
    kind[low] = behind[low]
    for k in range(-30, 30):
        s = L.s0 + k * PITCH
        if (L.D + DEEP) * L.nz - (s + 9) * L.nx < 5:
            continue
        a, b, c = L.col(s - PIER_TOP / 2), L.col(s + PIER_TOP / 2), L.col(s + PIER_TOP / 2, DEEP)
        if c < -3 or a > N + 2:
            continue
        w = max(1, int(round((b - a) * 1.4)))               # its thickness half-way down
        x0 = int(np.ceil((a + b) / 2 - w / 2))
        x1 = x0 + w - 1
        x2 = int(np.floor(c))
        mid = L.scale((x0 + x1) / 2)                        # one scale for the whole pier, so its springing and its step lie level
        rows = (L.h - YY) / mid
        out = (w >= 3) * (rows < STEP_AT)
        on = (rows <= spring + 1.2 / mid) & (rows > foot)
        kind[on & (XX > x1 + out) & (XX <= x2 + out)] = 2
        kind[on & (XX >= x0 - out) & (XX <= x1 + out)] = 1
        if w >= 3:
            soft |= on & ~out & (rows < STEP_AT + 5.5) & ((XX == x0 - 1) | (XX == x1 + 1))
    return kind, votes / SUB ** 2, soft


# ---- the train, invented: drawn in metres, u back from the front buffers, v up from the rail

MOVE = 20.4 / 3                       # metres a pose: a coach passes in three
LAP = MOVE * BEATS
COACH = 20.4
COACHES = 3
TENDER_END = 19.6
CHIMNEY = 2.4

# inks: (ramp, step)
INK = [None, ('uk_engine', 1.0), ('uk_engine', 3.4), ('uk_engine', 7.6), ('uk_engine', 0.2), ('uk_engine', 6.0), ('uk_iron', 5.0),
       ('uk_ribblehead_teal', 3.4), ('uk_ribblehead_teal', 1.8), ('uk_ribblehead_cream', 7.4), ('uk_iron', 2.0), ('uk_ribblehead_cream', 5.2), ('uk_iron', 0.8)]
DARK, PAINT, SHINE, BLACK, BRASS, STEEL, TEAL, DEEP_TEAL, CREAM, GLASS, ROOF, UNDER = range(1, 13)


def texture(u, v):
    """The train's ink at u m behind its front and v m over the rail (arrays); 0 where there is none."""
    k = np.zeros(np.shape(u), int)

    def r(u0, u1, v0, v1, ink):
        k[(u >= u0) & (u < u1) & (v >= v0) & (v < v1)] = ink

    # the engine: smokebox, chimney, a long boiler with a shine along its top, a dome, a cab; six coupled wheels
    r(0.6, 12.8, 0.0, 1.3, BLACK)
    for c in (4.6, 7.0, 9.4):
        w = np.hypot(u - c, v - 0.75)
        k[(w < 1.0) & (w > 0.45) & (v < 1.6)] = STEEL
    r(0.0, 0.6, 0.6, 1.5, PAINT)
    r(0.6, 12.8, 1.3, 1.6, PAINT)
    r(0.9, 3.3, 1.5, 3.3, DARK)
    r(3.3, 10.6, 1.6, 3.2, PAINT)
    r(3.3, 10.6, 1.6, 2.1, DARK)
    r(3.3, 10.6, 2.75, 3.35, SHINE)
    r(1.8, 3.1, 3.2, 4.5, BLACK)
    r(6.2, 7.5, 3.3, 4.1, BRASS)
    r(10.6, 13.0, 1.3, 3.7, PAINT)
    r(11.2, 12.5, 2.4, 3.3, BLACK)
    r(10.3, 13.4, 3.6, 4.1, SHINE)
    # the tender, coal in it
    r(13.6, TENDER_END, 0.0, 1.2, BLACK)
    r(13.4, TENDER_END, 1.2, 2.9, PAINT)
    r(13.4, TENDER_END, 2.5, 2.9, SHINE)
    r(14.2, TENDER_END - 0.4, 2.9, 3.4, BLACK)
    k[v < 0] = 0
    return k


def front(p, home):
    """How far along the front buffers stand at pose p."""
    return home + MOVE * p


def lay_train(T, L, p, home, big, hide=0.75):
    """The train behind the parapet at pose p: each column of it stands on the parapet's own row, its wheels' feet hidden (`hide` m) by the stone."""
    base = L.row(XX[0])[None, :]
    k = L.scale(XX) * big
    votes = np.zeros((len(INK), N, N))
    for ox in (-0.375, -0.125, 0.125, 0.375):
        s = L.at(XX + ox, DEEP / 2)
        mid = L.at(31.5, DEEP / 2)
        for lap in (-1, 0, 1):
            u = (front(p, home) + mid + lap * LAP - s)
            for oy in (-0.33, 0.0, 0.33):
                v = (base - 0.5 - YY - oy) / k + hide
                ink = texture(u, v)
                ink[YY >= base] = 0
                for i in range(1, len(INK)):
                    votes[i] += ink == i
    votes[0] = 12 - votes[1:].sum(0)
    votes[0] *= 0.8
    best = votes.argmax(0)
    for i in range(1, len(INK)):
        T.put(best == i, *INK[i])
    # the coaches, whole rows in every column: a pale roof, a band of windows between cream posts, teal below, a dark foot
    mid = L.at(31.5, DEEP / 2)
    s = L.at(XX[0], DEEP / 2)
    px = L.scale(XX[0]) ** 2 * L.D / L.f                    # px a metre along the line
    for x in range(N):
        q = (front(p, home) + mid - s[x] + LAP) % LAP - TENDER_END - 0.6
        if not 0 <= q < COACH * COACHES:
            continue
        c, b, h = q % COACH, base[0, x], max(3, int(round(3.5 * L.scale(x) * big)))
        if min(c, COACH - c) < 0.55 / px[x]:                 # the gap between two coaches
            for j in range(1, h - 1):
                T.dot(x, b - j, 'uk_engine', 0.6)
            continue
        post = (c + 0.6) % (MOVE / 2) < max(1.1, 0.95 / px[x]) or COACH - c < 1.6
        rows = [('uk_ribblehead_teal', 1.6)] * (h >= 5) + [('uk_ribblehead_teal', 3.6)] * (1 + (h >= 4)) + [('uk_ribblehead_cream', 7.0) if post else ('uk_iron', 1.6)] + [('uk_ribblehead_cream', 7.4)] * (h >= 6)
        rows += [('uk_ribblehead_cream', 4.6)]
        for j, ink in enumerate(rows):
            T.dot(x, b - 1 - j, *ink)
    return best > 0


# ---- the steam

def patches(on, least):
    """A mask without its patches of fewer than `least` pixels (joined side by side, not corner to corner)."""
    out, seen = on.copy(), ~on
    for y0, x0 in zip(*np.nonzero(on)):
        if seen[y0, x0]:
            continue
        todo, patch = [(y0, x0)], []
        seen[y0, x0] = True
        while todo:
            y, x = todo.pop()
            patch.append((y, x))
            for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= v < N and 0 <= u < N and not seen[v, u]:
                    seen[v, u] = True
                    todo.append((v, u))
        if len(patch) < least:
            for y, x in patch:
                out[y, x] = False
    return out


def steam(im, L, p, home, spec, hidden):
    """One long cloud over the line: every 2.6 m the chimney leaves a billow, which swells, climbs a little, stands in the still cold air and thins away. Gold on top where the sun reaches it, blue
    beneath. The billows are melted into one body and shaded as one."""
    mid = L.at(31.5, DEEP / 2)
    s = L.at(XX, DEEP / 2) - mid
    k = L.scale(XX)
    z = (L.row(XX[0])[None, :] - YY) / k                    # m over the parapet
    body = np.zeros((N, N))
    old = np.zeros((N, N))
    mouth = front(p, home) - CHIMNEY
    lo, hi = float(s.min()) - 14, float(s.max()) + 14
    life = spec['life']
    for i in range(int(lo // 2.6), int(hi // 2.6) + 1):
        j = _hash(i, 0, 3)
        c = i * 2.6 + 1.6 * (_hash(i, 1, 4) - 0.5)
        a = ((mouth - c) % LAP) / MOVE                      # poses since it left the chimney
        if a > life:
            continue
        g = 1 - np.exp(-a / 2.6)
        r = (1.0 + spec['swell'] * g) * (0.62 + 0.5 * j + 0.35 * (vn(i / 4.0, 0, 1.0, 9) - 0.5))
        up = spec['rise'] + spec['climb'] * g * (0.5 + 0.8 * _hash(i, 2, 5)) - spec['sink'] * a
        c -= 0.22 * a
        q = 1 - ((s - c) / (r * 1.55)) ** 2 - ((z - up) / r) ** 2
        w = np.clip(q, 0, 1) * (1 - (a / life) ** 1.6)
        body += w
        old = np.maximum(old, np.where(w > 0.02, a, 0))
    n = vn(s / 2.3 + 0.12 * p, z / 1.7 - 0.10 * p, 1.0, 61) - 0.5
    n2 = vn(s / 1.1, z / 1.1 - 0.15 * p, 1.0, 62) - 0.5
    thin = np.clip(old / life, 0, 1)
    d = body * 1.5 - (0.18 + 0.42 * thin) + (0.55 * n + 0.3 * n2) * (0.35 + 0.9 * thin)
    a = np.clip(d * 1.9, 0, 1) * (1 - 0.55 * thin)
    a[YY >= L.row(XX[0])[None, :]] = 0
    a *= spec['cap'](XX, YY)
    a = whole(a, 5)
    a[(a < 0.3) | hidden] = 0
    # shade the body as one: how deep each pixel lies under the cloud's own top
    dens = np.clip(body, 0, 1.4)
    over = np.zeros((N, N))
    for dy in range(1, 6):
        for dx, wt in ((0, 0.6), (-1, 0.4)):
            over += wt * shifted(dens, dx * dy // 2, dy) * k * 0.9
    lit = 8.9 - spec['shade'] * over + 1.6 * n + 0.6 * n2
    c = colours('uk_steam', whole(np.clip(np.maximum(lit, 3.9 + 1.8 * n + 0.8 * n2), 2.6, 9.4), 2))
    for least in 2 * (24, 18, 14, 10, 6):                       # no lone scraps left in the sky, counted by what the eye can tell from it
        seen = (np.abs(c - im) * a[..., None]).max(-1) > least
        a[seen & ~patches(seen, 6)] = 0
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


# ---- sheep: horned moorland sheep, pale fleece, dark faces and legs; facing left, the last row their feet
# F lit fleece, f fleece, s its blue shade, d dark face, n pale nose, l leg

SHEEP = {
    'big_up': ['.dd.......',
               'ddd.......',
               'ndd.FFFF..',
               '..dFFFFFF.',
               '...FFFFffs',
               '...fffsss.',
               '...l.l.ll.',
               '...l.l.l.l'],
    'big_step': ['.dd.......',
                 'ddd.......',
                 'ndd.FFFF..',
                 '..dFFFFFF.',
                 '...FFFFffs',
                 '...fffsss.',
                 '...ll..ll.',
                 '..l..l.l..'],
    'big_graze': ['....FFFF..',
                  '...FFFFFF.',
                  '..dFFFFffs',
                  '.ddfffsss.',
                  'ddd.l..ll.',
                  'nd.l.l.l.l'],
    'mid_up': ['.d......',
               'dd.FFF..',
               'nddFFFF.',
               '..FFFffs',
               '..ffsss.',
               '..l.l.l.'],
    'mid_step': ['.d......',
                 'dd.FFF..',
                 'nddFFFF.',
                 '..FFFffs',
                 '..ffsss.',
                 '.l..ll..'],
    'mid_graze': ['...FFF..',
                  '..FFFFF.',
                  '.dFFFffs',
                  'ddffsss.',
                  'nd.l.l.l'],
    'far_up': ['d.....', 'ddFFF.', '.FFffs', '..l.l.'],
    'far_step': ['d.....', 'ddFFF.', '.FFffs', '.l..l.'],
    'far_graze': ['..FFF.', '.dFFfs', 'dd.l.l'],
}
SHEEP_INK = dict(F=('uk_sheep', 8.0), f=('uk_sheep', 6.2), s=('uk_sheep', 3.8), d=('uk_sheep', 0.5), n=('uk_sheep', 4.6), l=('uk_sheep', 0.8))


def walk(p, spec):
    """(how far off, stepping?, head down?, turned round?) of one sheep at pose p. They move off as the train comes, stand and look, and drift back grazing once it has gone."""
    go, n, back = spec                                    # the pose it starts at, how many px it goes, the pose it starts back
    q = (p - go) % BEATS
    b = (back - go) % BEATS
    if q < n:
        return q + 1, True, False, False
    if q < b:
        return n, False, q > b - 3, False
    m = min(n, (q - b) // 2)
    return n - m, m < n and (q - b) % 2 == 0, True, True


def flock(T, art, p):
    for size, x, foot, flip, spec in PLAN[art]['sheep']:
        off, step, down, turned = walk(p, spec)
        name = f"{size}_{'graze' if down else 'step' if step else 'up'}"
        rows = SHEEP[name]
        w = len(rows[0])
        x1 = x + (off if flip else -off)
        for i in range(2, w):           # its shadow, away from the sun
            T.dot(x1 + i + 1, foot, 'uk_moor', 3.2)
        T.sprite(rows, x1, foot, SHEEP_INK, flip=flip != turned)


# ---- the land

def land(T, art, L, kind, votes):
    P = PLAN[art]
    T.put(YY < N, 'uk_dawn', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    # the long flat-topped hill, blue with distance, thin frost on its top and in its gullies
    top = curve(P['hill'], XX) + 0.7 * (vn(XX, 0 * XX, 4.0, 11) - 0.5)
    on = YY >= np.round(top)
    d = YY - top
    lean = vn((XX + 1.5 * d) / 3.2, d / 7.0, 1.0, 12) - 0.5
    T.put(on, 'uk_frost', whole(2.1 + 0.12 * np.clip(d, 0, 9) + 1.2 * lean, 4))
    T.put(on & (d < 1.0), 'uk_frost', 5.6)
    T.put(on & (d >= 1.0) & (lean > 0.2) & (d < 6), 'uk_frost', 4.7)
    # the moor behind the viaduct, climbing to the hill's foot
    n = vn(XX / 5.0, YY / 1.3, 1.0, 14) - 0.5
    far = (kind == 4) | (kind == 5)
    dim = votes[5] / np.maximum(votes[4] + votes[5], 1e-6)
    dim = (2 * dim + shifted(dim, 1, 0) + shifted(dim, -1, 0)) / 4
    T.put(far, 'uk_moor', whole(4.9 + 1.0 * n - 2.2 * dim, 2))


BENTS = [['r..', '.r.r', '.rr.', '.dd.'], ['..r', 'r.r', '.rd'], ['.r', 'rd']]


def moor(T, art, L):
    """The near moor: tawny bents in the sun, blue frost lying in the hollows; the wall."""
    P = PLAN[art]
    edge = curve(P['brow'], XX) + 0.8 * (vn(XX, 0 * XX, 3.0, 31) - 0.5)
    on = YY >= np.round(edge)
    d = np.clip((YY - L.h) / (N - L.h), 0.05, 1)
    slow = vn(XX / (9 * d + 2), YY / (2.2 * d + 0.6), 1.0, 34) - 0.5
    fine = vn(XX / 1.3, YY / 0.8, 1.0, 33) - 0.5
    T.put(on, 'uk_moor', whole(P['tawny'] + 1.7 * slow + 0.5 * fine, 2))
    # hollows the sun has not reached, each with its own frost: broad soft lenses, bents standing through their edges
    clump = vn(XX / 2.4 + 0.5 * YY, YY / 0.9, 1.0, 72)
    for cx, cy, a, b in P['hollows']:
        q = ((XX - cx - 1.5 * (YY - cy)) / a) ** 2 + ((YY - cy) / b) ** 2 + 0.9 * fine + 0.8 * slow
        T.put(on & (q < 1.0) & (clump < 0.62), 'uk_frost', whole(3.4 + 0.9 * fine + 0.5 * (q > 0.6), 4))
    for x, y in P['bents']:                                          # a few tufts of bent grass, unlike each other
        T.sprite(BENTS[(x + y) % 3], x, y, dict(r=('uk_reed', 4.8), d=('uk_moor', 2.6)))
    # the dry-stone wall: its foot runs in perspective, 1.3 m high, rough, a line of cope stones with frost on them, its shadow behind
    (x0, f0), (x1, f1) = P['wall']
    q = (XX - x0) / (x1 - x0)
    foot = f0 + (f1 - f0) * q
    high = np.maximum(1.5 * (foot - L.h) / EYE + 0.5 * (vn(XX, 0 * XX, 1.6, 35) - 0.5), 1.2)
    w = (q >= 0) & (q <= 0.96) & (YY <= np.round(foot)) & (YY > np.round(foot - high))
    st = vn(XX / 1.5 + 0.7 * np.floor(YY / 1.0), YY, 1.0, 36) - 0.5
    T.put(w, 'uk_limestone', whole(4.4 + 2.4 * st, 2))
    T.put(w & ~shifted(w, 0, 1), 'uk_limestone', whole(7.4 + 1.0 * st, 2))
    T.put(w & ~shifted(w, 0, -1), 'uk_limestone', 1.8)


def lay_viaduct(T, L, kind, P):
    """The stone: honey where the sun meets it, blue-grey on the piers' sides and under the arches."""
    s, k = L.at(XX), L.scale(XX)
    y = (L.h - YY) / k
    course = vn(s / 2.2, y / 1.2, 1.0, 21) - 0.5
    big = vn(s / 9.0, y / 6.0, 1.0, 22) - 0.5
    row = L.row(XX[0])[None, :]
    face = (kind == 1) & (YY >= row)
    T.put(face, 'uk_ribblehead_stone', whole(P['stone'] + 1.1 * course + 0.7 * big, 2))
    T.put((kind == 2) & (YY >= row), 'uk_ribblehead_stone', whole(2.9 + 0.7 * course, 2))
    T.put((kind == 3) & (YY >= row), 'uk_ribblehead_stone', whole(2.2 + 0.5 * course, 2))
    T.put(YY == row, 'uk_ribblehead_stone', 8.3)                               # the parapet's top, in the sun
    T.put(YY == row + 1, 'uk_ribblehead_stone', whole(6.9 + 0.8 * course, 2))
    T.put((YY == row + 2) & face, 'uk_ribblehead_stone', 5.6)                  # the shadow under the string course
    T.step[YY < 0] = -1


def cap_art(x, y):
    return np.ones((N, N))


def cap_face(x, y):
    """Nothing of the steam rises over row 28."""
    return np.clip((y - 27.5) / 2.5, 0, 1)


PLAN = {
    True: dict(line=(60.0, 47, 0.64, 1.2, 20.5, 6.0), home=19.0, big=1.45, bents=[(3, 63), (20, 63), (45, 63), (62, 60), (30, 55)],
               sky=[(0, 1.1), (12, 2.1), (24, 4.0), (36, 6.6)],
               hill=[(-1, 29.5), (6, 28), (12, 27.4), (24, 27.4), (32, 28), (38, 30.5), (46, 33.5), (54, 35.5), (64, 39)],
               brow=[(0, 50), (20, 50.6), (40, 51), (64, 51.5)], stone=6.5, tawny=4.7, hollows=[(45, 51.6, 13, 1.6), (7, 62.4, 9, 1.5), (60, 57.2, 9, 1.4), (36, 56.4, 7, 1.0)], wall=((-1, 58), (34, 50)),
               steam=dict(rise=6.4, shade=1.35, life=21, swell=3.7, climb=4.8, sink=0.16, cap=cap_art),
               sheep=[('far', 45, 53, False, (23, 3, 9)), ('far', 54, 55, True, (24, 3, 9)), ('mid', 18, 59, False, (22, 4, 10)), ('mid', 40, 58, True, (23, 4, 11)),
                      ('big', 31, 63, False, (23, 5, 12)), ('big', 49, 63, True, (22, 5, 10))]),
    False: dict(line=(56.0, 53, 0.55, 1.0, 17.0, 6.0), home=16.0, big=1.55, bents=[(4, 64), (18, 64), (41, 64)],
                sky=[(0, 2.8), (5, 3.35), (24, 3.55), (34, 3.6), (46, 5.2)],
                hill=[(-1, 38.5), (6, 37), (12, 36.4), (24, 36.4), (32, 37), (38, 39), (46, 41.5), (54, 43), (64, 45.5)],
                brow=[(0, 55), (20, 55.2), (40, 55.4), (64, 55.6)], stone=6.2, tawny=3.8, hollows=[(43, 56, 12, 1.2), (8, 63, 9, 1.0)], wall=((-1, 61), (30, 55)),
                steam=dict(rise=6.4, shade=2.5, life=19, swell=2.6, climb=2.2, sink=0.1, cap=cap_face),
                sheep=[('far', 38, 58, False, (23, 3, 9)), ('far', 55, 58, True, (22, 3, 10)), ('mid', 25, 62, False, (22, 4, 10)), ('mid', 46, 62, True, (23, 4, 11)),
                       ('far', 15, 63, False, (24, 3, 12))]),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        L = Line(*PLAN[art]['line'])
        kind, votes, soft = trace(L)
        T = Tones()
        land(T, art, L, kind, votes)
        back = np.zeros((N, N, 3))
        T.lay(back)
        back[soft] = 0.5 * back[soft] + 0.5 * colours('uk_ribblehead_stone', np.array(PLAN[art]['stone']))
        V = Tones()
        lay_viaduct(V, L, kind, PLAN[art])
        moor(V, art, L)
        _STILL[art] = L, back, V
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    L, back, V = still(art)
    im = back.copy()
    T = V.copy()
    R = Tones()
    lay_train(R, L, p, P['home'], P['big'])
    steam(im, L, p, P['home'], P['steam'], R.step >= 0)
    R.lay(im)
    flock(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'moor')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_dawn', i / 10))) for t in TEXT for i in range(33, 101)) >= 4.55
    skies = {'frosty morning': [(y, pk.shade('uk_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
