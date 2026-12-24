"""duquesne-incline-snow: two red cable cars pass each other on the steep track up Mount Washington in Pittsburgh, at dusk in falling snow; Pennsylvania, the opener, on a 64x64 LED panel.

The picture. We stand beside the track near the upper station, whose timber wall and lit window close the right edge. A red wooden car has stopped next to us, level on its iron wedge; the two tracks fall away to the lower left on one trestle, down to the water. Far below lies the Point,
a snowy wedge of low lit blocks of our own invention between two rivers that meet in front of it and flow off as a third. The water is dark steel and keeps some rose from the sky. Two level bridges cross the river behind the Point. Bare woods, snow and one bare tree fill the slope.

The story, twice told in a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A child rides in one car and a dog in the other, each with a grown-up. The child at the top breathes on the glass, wipes a round hole with a yellow mitten and looks down for the dog. The cars set off, pass each other at
mid track, and both heads turn to follow. Then the dog stands at the top, fogs its own window and licks it clear. The child comes up again. It rides up and down all evening just to pass the dog.

How the loop closes. Both cars hang on one cable, so one goes up while the other comes down, and the way down is the way up run backwards. After 32 poses each car, each head and each patch of breath is where it began. The mist on a window grows from the mouth and is wiped or licked away in view. Near flakes fall
two rows a pose and far ones one row, so each is back in its place after a whole number of falls. The roof snow and the cabin are brighter while a car stands under the station's lamps, and the light fades over two poses as it leaves.

The face. The horizon lies 15 rows lower than in the art, on row 29, and nothing changes at x 10-54 above row 28: the clock and date have plain dusk sky and the light text pair. The lower car then goes out of the picture at the bottom edge and comes back by the same edge. The art shows the whole track.

Facts, from written sources (the Wikipedia article on the incline, the HawkinsRails page and a travel report of 2016). It opened in 1877, is about 240 m long, climbs about 120 m at 30.5 degrees and has two counterweighted cars that pass midway. The cabins are panelled in wood, with amber glass over the windows;
17 or 18 people fit in one. From Mount Washington the Allegheny and the Monongahela meet at the Point and become the Ohio.

Where it departs from them. The track is drawn at 27 to 28 degrees, because the view is a little oblique. A car is 26 px long beside us, so a head at true scale would be a pixel or two: the windows and heads are drawn about four times too large. The passing cars are closer together than the real ones. Only the bridges over the
Allegheny are drawn. The city has no known building, and there is no name, sign or flag anywhere.

Set here for the series: the pa_* ramps and the text pairs; Tones and the small helpers around it; `car`, `slope`, `rivers`, `lamps`, `flakes` and `flake`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'duquesne-incline-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Incline in the Snow", "category": "creative",
        "description": "A child rides the Duquesne Incline up and down Mount Washington in Pittsburgh on a snowy evening, just to pass the dog in the other car. "
                       "#pittsburgh #snow #pixelart"}
# the series' text pairs: light for dusk, blue hour, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- skies
    'pa_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'pa_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'pa_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'pa_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'pa_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'pa_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'pa_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    # ---- water
    'pa_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'pa_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'pa_falls': pk.make_ramp(['#141C1E', '#2A3A30', '#4C6048', '#7C8A62', '#B6BC96', '#EEEFDC']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'pa_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    # ---- snow
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'pa_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'pa_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    # ---- land
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_cliff': pk.make_ramp(['#362848', '#6C4854', '#A8705C', '#D8A070', '#F4CC94', '#FFF0CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    # ---- made things
    'pa_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'pa_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'pa_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'pa_shutter_blue': pk.make_ramp(['#101A3A', '#1E3460', '#345888', '#6486AC', '#A6BCCC', '#E6ECE6']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'pa_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_bridgeyellow': pk.make_ramp(['#3C2C38', '#80592E', '#CC942E', '#F4C24A', '#FFE28A', '#FFF7D0']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_incline': pk.make_ramp(['#2C0E2C', '#5E1A32', '#9A2A34', '#CE4838', '#F0805C', '#FFCCA0']),
    'pa_barn': pk.make_ramp(['#2A1428', '#561E2C', '#8C2E2E', '#B85240', '#DE8E6E', '#F8D2B0']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'pa_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'pa_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'pa_fire': pk.make_ramp(['#38122C', '#8A2428', '#DC4C28', '#FA9032', '#FFD060', '#FFF6C4']),
    'pa_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'pa_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'pa_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- food
    'pa_beef': pk.make_ramp(['#22121E', '#4A2828', '#7C4634', '#AC7048', '#D8A272', '#F8DAAE']),
    'pa_onion': pk.make_ramp(['#5A3A34', '#9C6C3C', '#D2A050', '#EEC878', '#FAE6AE', '#FFFAE2']),
    'pa_roll': pk.make_ramp(['#4A2428', '#8A4C2C', '#C47E3C', '#E8AE60', '#FAD694', '#FFF2CC']),
    'pa_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'pa_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'pa_pretzel': pk.make_ramp(['#2E1424', '#60281E', '#98481E', '#C87630', '#EAB06A', '#FEE4B4']),
    'pa_orange': pk.make_ramp(['#4C1C2C', '#9A3C24', '#E06C20', '#FA9A34', '#FFC672', '#FFECC0']),
    'pa_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    # ---- living things
    'pa_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'pa_heron': pk.make_ramp(['#1A2038', '#364460', '#5C7088', '#8C9EAC', '#C0C8C8', '#F2F0E4']),
    'pa_cat': pk.make_ramp(['#1C1826', '#3C343E', '#665A5A', '#948678', '#C6B8A0', '#F4EAD2']),
    'pa_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'pa_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'pa_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'pa_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('pa_slate', 'pa_dusk', 'pa_night', 'pa_bluehour', 'pa_morning', 'pa_late', 'pa_overcast', 'pa_river', 'pa_blackwater', 'pa_falls', 'pa_ice', 'pa_foam', 'pa_citywater', 'pa_snow', 'pa_snowshade', 'pa_nightsnow', 'pa_lampsnow')   # quarter steps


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


# ---- the plan of each version. One camera (80 px to the unit) in both; the face has its horizon 15 rows lower.

# lift: rows by which the second track lies higher at the top stop; hor: the horizon's row; van: the point (column, row) the tracks run to, far below; stop: the near car at rest at the top: left and right column, last row of its body, the rail's row under its middle
PLAN = {
    True: dict(lift=5.0, hor=14, van=(-6.0, 67.0), stop=(31, 57, 32, 40.0), sky=[(0, 1.4), (5, 2.8), (8, 4.6), (11, 6.8), (14, 8.0)]),
    False: dict(lift=3.4, hor=29, van=(-20.0, 87.0), stop=(31, 57, 46, 53.0), sky=[(0, 0.9), (12, 1.8), (23, 3.0), (25, 4.4), (27, 6.6), (29, 8.0)]),
}
FAR = 0.87                                                                 # the second track lies farther off: the size of its car beside ours


# ---- the cars: a level wooden body on a wedge of iron, painted at any size from its measures

# how near each pose: 1 at rest at the top beside us, 0.2 at rest far below. The other car is half a loop behind, and since both hang on one cable the way down is the way up run backwards.
DOWN = [1.0, 1.0, 1.0, .98, .955, .92, .85, .77, .72, .64, .56, .495, .42, .365, .285, .235, .21]


def near(p):
    """How near a car is at pose p: down over poses 0-16, up again over 16-32."""
    p %= BEATS
    return DOWN[p if p <= 16 else 32 - p]


def rail(art, x, far=False):
    """The row of a track's near rail at column x."""
    P = PLAN[art]
    (vx, vy), (x0, x1, _, r) = P['van'], P['stop']
    k = (x - vx) / ((x0 + x1) / 2 - vx)
    return vy - (vy - r) * k - (P['lift'] * k if far else 0)


CHILD = {
    'L': ['..pttt..',
          '.tTTTtt.',
          '.tTTttt.',
          '.qqqqqqq',
          '.llsshh.',
          '.lelsEh.',
          'nllssSh.',
          '.lmlsS..',
          '..ccccc.'],
    'M': ['.tTt.',
          'tTttt',
          'qqqqq',
          'lelsS',
          'nllsH',
          '.ccc.'],
    'F': ['.tTt.',
          'tTttt',
          'qqqqq',
          'lelel',
          '.lls.',
          '.ccc.'],
    'S': ['ttt',
          'lsS',
          'ccc'],
}
DOG = {
    'L': ['...oooo.',
          '..wooooo',
          '.wwoOOOo',
          '.wewOOOO',
          'wwwwOOOO',
          'kwwwoOO.',
          '.wwwwoo.',
          '..rrrro.'],
    'M': ['..ooo',
          '.wooO',
          'wewOO',
          'kwwoO',
          '.rrr.'],
    'F': ['.owo.',
          'OowoO',
          'OeweO',
          '.wkw.',
          '.rrr.'],
    'S': ['.oo',
          'wwO',
          'rro'],
}
GROWN = {
    'L': ['.uuuu.',
          'uUuuuu',
          'vvvvvv',
          'lsssgg',
          'lelsgg',
          'nlssg.',
          '.msS..',
          'bbbbb.'],
    'M': ['uuuu',
          'vvvv',
          'lelS',
          'nlsG',
          'bbbb'],
    'S': ['uu',
          'ls',
          'bb'],
}
INK = {
    'child': dict(t=('pa_cloth_teal', 4.4), T=('pa_cloth_teal', 5.6), q=('pa_cloth_teal', 3.0), p=('pa_cloth_white', 7.0), l=('pa_skin', 5.0), s=('pa_skin', 4.2), S=('pa_skin', 3.4), E=('pa_skin', 3.4), n=('pa_skin', 5.2), m=('pa_skin', 3.0),
                  e=('pa_hair', 0.0), h=('pa_hair', 0.8), H=('pa_hair', 3.0), c=('pa_cloth_plum', 3.6)),
    'dog': dict(o=('pa_dog', 3.4), O=('pa_dog', 1.8), w=('pa_dog', 9.0), e=('pa_hair', 0.0), k=('pa_hair', 0.0), r=('pa_cloth_teal', 4.6), R=('pa_cloth_red', 6.4)),
    'adult': dict(u=('pa_cloth_plum', 4.4), U=('pa_cloth_plum', 5.6), v=('pa_cloth_plum', 2.8), l=('pa_skin', 7.2), s=('pa_skin', 6.6), S=('pa_skin', 5.6), n=('pa_skin', 7.4), m=('pa_skin', 5.2), e=('pa_hair', 0.6), g=('pa_hair', 8.0), G=('pa_hair', 8.0),
                  b=('pa_denim', 3.6)),
    'walker': dict(u=('pa_wool', 5.6), U=('pa_wool', 7.0), v=('pa_wool', 3.8), l=('pa_skin', 3.4), s=('pa_skin', 2.8), S=('pa_skin', 2.0), n=('pa_skin', 3.6), m=('pa_skin', 1.6), e=('pa_hair', 0.0), g=('pa_hair', 0.6), G=('pa_hair', 3.0),
                  b=('pa_cloth_green', 4.0)),
}


def layout(wide, k):
    """Measures of a car `wide` columns across: columns of the child's window, the second window and the door, rows of the parts from the roof down."""
    post = 2 if wide >= 22 else 1
    inner = wide - 3 - post
    a = int(round(inner * 0.43))
    b = int(round(inner * 0.285))
    cols = [(1, a), (1 + a + post, a + post + b), (2 + a + post + b, wide - 2)]
    rows = dict(snow=2 if k > 0.6 else 1, eave=1, trim=1 if k > 0.45 else 0, glass=max(2, int(round(9 * k))), sill=1 if k > 0.6 else 0, panel=max(1, int(round(3 * k))), base=1)
    return cols, rows


def place(art, k, far):
    """Where a car of nearness k stands: its left and right columns and the last row of its body."""
    P = PLAN[art]
    (vx, vy), (x0, x1, foot, r) = P['van'], P['stop']
    if far:
        mid = (x0 + x1) / 2 - 1.0
        half = (x1 - x0) / 2 * FAR
        x0, x1 = mid - half, mid + half
        foot = rail(art, mid, True) - (r - foot) * FAR
    return int(round(vx + (x0 - vx) * k)), int(round(vx + (x1 - vx) * k)), int(round(vy + (foot - vy) * k))


def head(T, rows, x, y, ink, flip, clip):
    """A head in a window: letters laid from its top left corner, only inside the pane `clip` (x0, y0, x1, y1)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in ink and clip[0] <= x + i <= clip[2] and clip[1] <= y + j <= clip[3]:
                T.dot(x + i, y + j, *ink[ch])


# what happens on the glass at the top: a breath spreads over it from the mouth, then a round hole is cleared. pose: (radius of the breath, radius of the hole, the hole's middle, where the mitten or the tongue is), from the pane's corner
GLASS = {'child': {28: (2.6, 0, (4, 5), None), 29: (9, 0, (4, 5), None), 30: (9, 2.4, (4, 5), (4, 5)), 31: (9, 3.8, (4, 4.6), (6, 3)), 0: (9, 4.8, (4, 4.2), None), 1: (9, 4.8, (4, 4.2), None), 2: (9, 4.8, (4, 4.2), None),
                   3: (9, 5.2, (4, 4), None), 4: (9, 5.6, (4, 4), None)},
         'dog': {13: (2.4, 0, (2, 5), None), 14: (4.2, 0, (2, 5), None), 15: (9, 0, (2, 5), None), 16: (9, 2.7, (2, 5), (0, 6)), 17: (9, 4.0, (3, 4), (0, 4)), 18: (9, 4.6, (3.5, 3.6), None), 19: (9, 5.0, (3.5, 3.6), None)}}


def breath(T, pane, who, pose):
    if pose not in GLASS[who]:
        return
    x0, y0, x1, y1 = pane
    out, hole, mid, hand = GLASS[who][pose]
    on = box(*pane) & (np.hypot(XX - x0 - 1.5, YY - y1 + 2.5) <= out)
    if hole:
        on &= np.hypot(XX - x0 - mid[0], YY - y0 - mid[1]) > hole
    shape = on & ~T.isa('pa_window')                                       # behind the breath the head is only a shape
    T.put(on, 'pa_paint_cream', whole(5.4 - 0.14 * (YY - y0) - 1.0 * shape, 2))
    if hand:
        x, y = x0 + hand[0], y0 + hand[1]
        if who == 'child':
            T.put(box(x, y, x + 1, y + 1) & box(*pane), 'pa_cloth_yellow', 5.0)
            T.put(box(x, y + 2, x + 1, y1) & box(*pane), 'pa_cloth_plum', 4.0)
        else:
            T.put(box(x, y, x + 1, y) | box(x, y - 1, x, y - 1), 'pa_cloth_red', 6.4)


def car(T, art, k, far, who, look, pose):
    """One car. who: 'child' or 'dog' at the big window; look: -1 downhill (left), 1 uphill, 0 turning; pose: for the breath on its window."""
    size = k * (FAR if far else 1.0)
    x0, x1, foot = place(art, k, far)
    wide = x1 - x0 + 1
    cols, rows = layout(wide, size)
    tall = sum(rows.values())
    top = foot - tall + 1
    dim = 0.5 if far else 0.0
    away = {0: 0.0, 1: 0.25, 15: 0.25, 2: 0.6, 14: 0.6}.get((pose + 16 * far) % 16 if k > 0.99 else 9, 1.0)    # the station's lamps light the roof snow and the cabin while the car stands at the top; a moving car keeps close tones, so it never flashes
    # the wedge under the body, dark iron plates between uprights, a beam along the rail, a wheel at each end
    line = lambda x: rail(art, x, far)                                     # noqa: E731
    under = (XX >= x0) & (XX <= x1) & (YY > foot)
    r = line(XX)
    T.put(under & (YY < r - 0.4), 'pa_iron', 2.2)
    if size > 0.4:
        for x in range(x0, x1 - 1, max(3, int(round(6 * size)))):
            T.put(under & (XX == x) & (YY < r - 0.4), 'pa_iron', 3.0)
    T.put(under & (YY > r - 1.0 - 1.5 * size) & (YY < r - 0.4), 'pa_iron', 3.0)
    if size > 0.3:
        for x in (x0 + 1 + (size > 0.7), x1 - 2 - (size > 0.7)):
            y = int(round(line(x) - 1.0))
            T.put(box(x, y - (size > 0.55), x + (size > 0.55), y), 'pa_steel', 0.6)
    # the body from the roof down
    y = top
    body = box(x0, top + rows['snow'], x1, foot)
    T.put(body, 'pa_incline', 4.6 - dim)
    T.put(body & (XX == x1), 'pa_incline', 3.2 - dim)
    if rows['panel'] > 1:
        T.put(box(x0, foot - rows['panel'], x1 - 1, foot - rows['panel']), 'pa_incline', 4.8 - dim)
    for j in range(rows['snow']):
        in_ = 1 if j == 0 and rows['snow'] > 1 else 0
        T.put(box(x0 + 2 * in_, y + j, x1 - in_, y + j), 'pa_snowshade', 8.2 - 1.6 * j - (3.1 - 1.7 * j) * away)
    y += rows['snow']
    T.put(box(x0 - (size > 0.6), y, x1 + (size > 0.6), y), 'pa_incline', 4.5)
    y += 1
    band = ('pa_incline', 5.6 - dim)
    if rows['trim']:
        T.put(box(x0, y, x1, y), *band)
        y += 1
    g0, g1 = y, y + rows['glass'] - 1
    for i, (a, b) in enumerate(cols):
        T.put(box(x0 + a, g0, x0 + b, g1), 'pa_window', 5.4 - 0.9 * away)
        T.put(box(x0 + a, g0, x0 + b, g0) if rows['glass'] > 5 else YY < 0, 'pa_window', 4.0 + 0.3 * away)
    if rows['glass'] > 6:                                                  # the cabin's own lamp
        a, b = cols[2]
        T.put(box(x0 + (a + b) // 2, g0 + 1, x0 + (a + b) // 2 + 1, g0 + 1), 'pa_window', 8.0 - 3.0 * away)
    if wide <= 9:                                                          # far below: one band of light with a post well off its middle, never two eyes
        T.put(box(x0 + 1, g0, x1 - 1, g1), 'pa_window', 4.6)
        T.put(box(x1 - 2, g0, x1 - 2, g1), 'pa_incline', 4.5)
    a, b = cols[2]                                                         # the door's lower half is wood inside its frame
    if rows['glass'] > 4:
        T.put(box(x0 + a, g1 - rows['glass'] // 3 + 1, x0 + b, g1), 'pa_incline', 3.4 - dim)
    y = g1 + 1
    if rows['sill']:
        T.put(box(x0, y, x1, y), *band)
        y += 1
    T.put(box(x0, foot, x1, foot), 'pa_incline', 2.8)
    # who looks out
    kind = 'L' if size > 0.82 else 'M' if size > 0.5 else 'S' if size > 0.3 else None
    if kind:
        for name, sheet, (a, b), turn in ((who, CHILD if who == 'child' else DOG, cols[0], look), ('adult' if who == 'child' else 'walker', GROWN, cols[1], 1 if who == 'child' else -1)):
            art_ = sheet['F' if turn == 0 and kind == 'M' else kind]
            w = len(art_[0])
            x = x0 + a + max(0, (b - a + 1 - w)) // 2
            head(T, art_, x, g1 - len(art_) + 1, INK[name], turn > 0, (x0 + a, g0, x0 + b, g1))
        if kind == 'L':
            breath(T, (x0 + cols[0][0], g0, x0 + cols[0][1], g1), who, pose)
    return dict(x0=x0, x1=x1, top=top, foot=foot, glass=(x0 + cols[0][0], g0, x0 + cols[0][1], g1), size=size)


# ---- the city and its rivers, laid out in metres and seen from 100 m above the water

EYE, FOCAL = 100.0, 80.0
POINT = (-236.0, 640.0)                                                    # where the two rivers meet: metres to the right of the view's middle, metres away
SHORE = 0.40                                                               # how fast the near river's far shore draws away from us towards the right
NORTH = -474.0                                                             # the far bank of the river that comes from behind


def ground(art):
    """For each pixel below the horizon the place on the water's level it shows: metres to the right, metres away."""
    d = np.maximum(YY + 0.5 - PLAN[art]['hor'], 0.25)
    z = FOCAL * EYE / d
    return (XX + 0.5 - 32) * z / FOCAL, z


def spot(art, x, z, y=-EYE):
    """The column and row of a place in metres; y: its height against the eye."""
    return 31.5 + FOCAL * x / z, PLAN[art]['hor'] - 0.5 - FOCAL * y / z


def sky(T, art):
    P = PLAN[art]
    T.put(YY <= P['hor'] + 1, 'pa_dusk', whole(sky_steps(P['sky'], YY), 4))


def land(T, art):
    """Far hills, the far bank, the wedge of the city between its two rivers with low lit blocks, thin level bridges."""
    H = PLAN[art]['hor']
    x, z = ground(art)
    top = H - 0.6 - 2.2 * vn(XX / 9.0, 0 * XX, 1.0, 3) - 0.8 * vn(XX / 3.0, 0 * XX, 1.0, 5)
    T.put((YY >= top) & (YY <= H + 3), 'pa_hillside', whole(3.6 + 1.2 * (vn(XX / 3.0, YY / 1.4, 1.0, 8) - 0.5) + 0.3 * (YY - H), 2))
    below = YY > H + 2
    T.put(below, 'pa_river', whole(rivers(art), 4))
    shore = POINT[1] + SHORE * (x - POINT[0])
    city = below & (x > POINT[0] + 0.02 * (z - POINT[1])) & (z > shore)
    far = below & (x < NORTH + 0.06 * (z - POINT[1])) & (z > 700) | below & (z > 2300)
    T.put(far, 'pa_hillside', whole(3.2 + 1.6 * (vn(XX / 2.0, YY / 1.0, 1.0, 12) - 0.5), 2))
    T.put(city, 'pa_snowshade', whole(4.6 + 1.0 * (vn(XX / 2.0, YY / 1.0, 1.0, 13) - 0.5), 4))
    for z_ in (1000.0, 1560.0):                                           # bridges over the river from behind
        a, r = spot(art, NORTH - 20, z_)
        b, _ = spot(art, POINT[0] + 20, z_)
        T.put((YY == round(r)) & (XX >= round(a)) & (XX <= round(b)), 'pa_steel', 2.4)
    for zz, u, w, h, seed in BLOCKS:
        a, r = spot(art, u, zz)
        b, _ = spot(art, u + w, zz)
        _, t = spot(art, u, zz, -EYE + h)
        a, b, t, r = int(round(a)), int(round(b)) - 1, int(round(t)), int(round(r))
        if b < a:
            continue
        tone = 1.2 + 1.2 * float(_hash(seed, 1, 3)) + (zz - 800) / 900.0
        T.put(box(a, t, b, r), 'pa_citylight', whole(tone + 0.8 * (XX == a), 2))
        T.put(box(a, t, b, t), 'pa_snowshade', 3.6)


    lamps(T, city)
    # lamps in the water: short level pieces under the near blocks, each a little aside from the one above
    for x_, bars in ((20, ((1, 0, 2), (3, 1, 2))), (26, ((1, 0, 1), (2, 1, 3), (5, 0, 2))), (34, ((1, 0, 3), (3, 1, 2), (4, -1, 1))), (42, ((2, 0, 2),)), (49, ((1, 0, 2), (3, -1, 3), (6, 1, 2))), (57, ((2, 0, 3),))):
        r = np.nonzero(city[:, x_])[0].max()
        for dy, dx, w in bars:
            T.put(box(x_ + dx, r + dy, x_ + dx + w - 1, r + dy) & below & ~city, 'pa_citywater', 6.8 - 0.35 * dy)


def lamps(T, city):
    """Lit windows in the blocks: steady, scattered with gaps, never two side by side and never three above each other."""
    dark = (T.name == T.index('pa_citylight'))
    lit = np.zeros((N, N), bool)
    for y in range(1, N - 1):
        for x in range(1, N - 1):
            if dark[y, x] and dark[y - 1, x] and _hash(x, y, 31) > 0.60 and not (lit[y, x - 1] or lit[y - 1, x] or lit[y - 1, x - 1] and lit[y - 1, x + 1]):
                lit[y, x] = True
    T.put(lit, 'pa_citylight', whole(5.8 + 2.4 * _hash(XX, YY, 32), 2))


def blocks():
    """The city's low blocks, far rows first: metres away, metres to the right, width, height, a number for its lamps."""
    out, rnd = [], np.random.RandomState(11)
    for zz in (2000, 1600, 1320, 1120, 960, 840):
        u = POINT[0] + 70 + 0.02 * (zz - POINT[1]) + (120 if zz == 840 else 0)
        while u < 700:
            w = int(rnd.randint(50, 105))
            if zz > POINT[1] + SHORE * (u - POINT[0]) + 40:
                out.append((zz, u, w, int(rnd.randint(28, 64)), len(out)))
            u += w + int(rnd.choice([10, 16, 45]))
    return out


BLOCKS = blocks()


def rivers(art):
    """Dark steel water that keeps the last light: rose far out, darker towards us, in broken level strokes."""
    d = YY - PLAN[art]['hor']
    st = np.interp(d, [2, 6, 12, 20, 34, 50], [7.6, 6.8, 5.8, 4.6, 3.2, 2.4])
    n = vn(XX / 6.0, YY / 1.2, 1.0, 21) - 0.5
    last = (vn(XX / 5.0, YY * 1.0, 1.0, 23) > 0.70) & (d > 4) & (d < 26) & (XX < 40 - d)      # level strokes that still hold the rose of the sky
    return st + 1.3 * n + 0.9 * last


def slope(T, art):
    """The snowy hillside under the tracks, bare woods beyond them, the two tracks on their trestle."""
    P = PLAN[art]
    vx, vy = P['van']
    k = np.clip((XX - vx) / (47 - vx), 0.01, 2)
    a, b = rail(art, XX), rail(art, XX, True)
    wood = b - (2.0 + 3.4 * vn(XX / 2.6, 0 * XX, 1.0, 41)) * k ** 0.6 - 0.5
    T.put(YY > wood, 'pa_hillside', whole(2.6 + 1.8 * (vn(XX / 1.3, YY / 2.4, 1.0, 42) - 0.5), 2))
    snow = a + (7.0 + 2.0 * (vn(XX / 7.0, 0 * XX, 1.0, 43) - 0.5)) * k
    T.put(YY > snow, 'pa_snowshade', whole(4.6 + 1.6 * (vn((XX + 1.4 * YY) / 9.0, (YY - 0.5 * XX) / 5.0, 1.0, 44) - 0.5), 4))
    for far, line in ((True, b), (False, a)):
        f = FAR if far else 1.0
        for n in range(-6, 60):                                           # posts: upright, evenly spaced along the track
            q = 1.0 / (1 + (n + 0.4) * 0.115)
            if q < 0.12 or q > 1.6:
                continue
            x = int(round(vx + (47 - vx) * q))
            T.put((XX == x) & (YY > line) & (YY <= (snow if not far else a)), 'pa_iron', 2.6)
        T.put((YY >= np.round(line)) & (YY < np.round(line) + np.maximum(1, np.round(2.0 * k * f))), 'pa_iron', 1.8)
        T.put(YY == np.round(line - 1.6 * k * f), 'pa_steel', 3.0)
        T.put((YY > np.round(line - 1.6 * k * f)) & (YY < np.round(line)), 'pa_snowshade', 4.0)
        T.put(YY == np.round(line), 'pa_steel', 5.6)


TREE = ['..........i....i...',
        '....i....i..i..i...',
        '.i...i..i...i.i..i.',
        '..i..i.i.i..ii..i..',
        '...i.ii..i..b..i...',
        'i...ib...i.bi.i....',
        '.ii..bb..b.b.i.....',
        '...ii.bb.bbb....i..',
        '......ibbbb...ii...',
        '........bbb.ii.....',
        '...i....bbbb.......',
        '....iib.bb.........',
        '.......bbb.........',
        '........bb.........',
        '........bb.........',
        '.......bbb.........']
SHRUB = ['....i...i.',
         '.i..i..i..',
         '..i.i.i..i',
         '...ibii.i.',
         '.i..bb.i..',
         '..i.bbb...',
         '...bbb....',
         '....bb....',
         '....bb....']


def bare(T, rows, x0, foot, step=1.4):
    """A leafless tree or shrub from letters: a dark stem, paler twigs, a little snow on the limbs that lean."""
    on = T.sprite(rows, x0, foot, {'b': ('pa_bark', step), 'i': ('pa_bark', step + 1.8)})
    rest = shifted(on, 0, -1) & ~on & (shifted(on, 1, 0) | shifted(on, -1, 0)) & (_hash(XX, YY, 8) > 0.5) & (YY < foot - 3)
    T.put(rest, 'pa_snowshade', 7.4)


def station(T, art):
    """The edge of the upper station at the right, where the line ends: a dark timber wall, a snowy eave and one lamp."""
    foot = PLAN[art]['stop'][2]
    top = foot - 18
    T.put(box(61, top, 63, foot + 7), 'pa_timber', whole(2.4 - 0.6 * (YY % 3 == 0), 2))
    T.put(box(61, top, 61, foot + 7), 'pa_timber', 3.2)
    T.put(box(59, top - 1, 63, top - 1), 'pa_timber', 1.0)
    T.put(box(60, top - 2, 63, top - 2) | box(62, top - 3, 63, top - 3), 'pa_snowshade', 6.4)
    T.put(box(62, top + 5, 63, top + 11), 'pa_window', 5.0)
    T.put(box(62, top + 5, 63, top + 5), 'pa_window', 3.6)


def flakes(p, art):
    """Snow in the air at a pose: (column, row, near). Near flakes fall two rows a pose, far ones one, so each comes back to its place after 32 poses; on the face none in the clock's space."""
    out = []
    for i in range(22):
        close = i % 4 == 0
        x, y = 64 * float(_hash(i, 1, 90)), 64 * float(_hash(i, 2, 90))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def light(T, x, y):
    """L* of what is painted at a pixel."""
    c = np.array(rgb(pk.shade(T.names[T.name[y, x]], float(T.step[y, x]))), float) / 255
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(v) - 16


def flake(T, x, y, close):
    """A far flake is at most 19 L* lighter than what lies behind it, so that the fall of the snow is quiet; a near one is pale."""
    T.dot(x, y, 'pa_snowshade', 8.2 if close else min(8.0, float(np.interp(light(T, x, y) + 18.5, [22, 29, 36, 44, 52, 59, 66, 72, 78], range(9)))))


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        land(T, art)
        slope(T, art)
        station(T, art)
        if not art:
            T.put(box(57, 38, 57, 38), 'pa_citylight', 2.5)                            # one patch of snow that made a small cross with its neighbours
        bare(T, TREE if art else SHRUB, 41 if art else 51, 63)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    snow = flakes(p, art)
    for f in snow:
        flake(T, *f)
    # the car on the far track first
    b = car(T, art, near(p + 16), True, 'dog', 0 if p in (8, 24) else 1 if p < 8 or p > 24 else -1, p)
    a = car(T, art, near(p), False, 'child', 0 if p in (8, 24) else -1 if p < 8 or p > 24 else 1, p)
    for x, y, fast in snow:
        if fast and not any(c['x0'] - 1 <= x <= c['x1'] + 1 and c['top'] <= y <= c['foot'] for c in (a, b)):
            flake(T, x, y, fast)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cars')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('pa_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
