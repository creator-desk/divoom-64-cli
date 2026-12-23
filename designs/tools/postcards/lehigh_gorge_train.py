"""lehigh-gorge-train: an old steam train winds along a snowy river gorge below a Victorian hill town, and a child on the bank races it into a snowdrift; Pennsylvania, on a 64x64 LED panel.

The picture. A slate December afternoon at river level. The river comes down out of the gorge at the right, dark between shelves of ice, and the railway follows it on a stone ledge. Behind the line a tight town of tall painted houses climbs the slope, two chimneys smoking; bare plum-grey woods and a few hemlocks close the gorge.
A short train comes round the bend: a small engine with one tall chimney, a tender and two varnished carriages with every window lit. Its steam trails back over the roofs, and the windows lie broken in the water. A child with a sledge stands on the near bank.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child on the bank waves, and a child at the first carriage window waves back. The one on the bank runs along beside the train, up onto the deep drift, and goes in to the waist, both arms in the air. The last carriage drags low steam behind it, which sinks from the rails over the river and onto the bank and follows the train downstream; it passes over the drift and hides everything, and behind it only the hat shows.
Then a mitten comes up beside the hat and goes on waving. The next train is already coming round the bend, so the child climbs out, hat full of snow, and runs back to the sledge to begin again.

How the loop closes. The train that comes in is the next trip, drawn the same, 192 columns behind the one that left; real trips are far more than ten seconds apart. The child goes out and comes back in view. The trodden line and the hole in the drift are there from the start: this happens with every train.
The plume is tied to the time since the chimney passed a column, the low steam to the time since the last carriage did, so it thins and leaves at the left before the next engine comes; the chimney smoke turns once a loop.

The curve. Each vehicle rides the line by itself: it leans by whole rows at its window posts, so that it keeps its shape, and its wheels stand on the rail. The panes are six columns apart and the train runs six columns a pose, so lit panes follow lit panes and nothing flashes; the wheels' cranks go three eighths of a turn a pose, a little more than their size asks.

The face. The horizon and the rail lie lower than in the art. Clock and date stand on plain slate cloud with the light text pair, the town climbs the left edge, and nothing changes between columns 10 and 54 above row 28: the one smoking chimney there leans out over the edge. The art gives those rows to two more tiers of houses and to the gorge's walls.

Facts, from written sources (the Wikipedia articles on the town, on Lehigh Gorge State Park and on the railway company). Jim Thorpe lies on the west bank of the Lehigh against the slopes of a mountain, with many 19th-century houses; excursion trains run up the gorge beside the river and back again.

Where it departs from them. Today's trains there are usually pulled by diesels; the engine, its colours and the carriages are invented and carry no name, number or crest. A carriage is 23 columns long and 13 rows high, at some 3 pixels a metre in height but only 1 in length, so that heads can be read and three vehicles fit. The child stands at about 14 pixels a metre, five times nearer.
The houses are drawn at about a third of the train's scale, as they lie farther back. The town has no known building, no church tower and no clock tower.

New here: the ramp pa_chestnut; `house`, `river`, `stand`, `dents`, `hemlock`, `woods`, `tilt`, `train`, `lamps`, `steam`, `smoke` and `drift`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lehigh-gorge-train'
FRAMES, SPEED = 48, 200
META = {"title": "Gorge Train", "category": "creative",
        "description": "An old steam train winds along the snowy Lehigh Gorge below the hill town of Jim Thorpe. A child on the bank races it, meets a snowdrift, and goes on waving. "
                       "#pennsylvania #steamtrain #pixelart"}
# the series' light text pair: a dark slate sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- from the opener, unchanged
    'pa_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'pa_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'pa_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'pa_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'pa_shutter_blue': pk.make_ramp(['#101A3A', '#1E3460', '#345888', '#6486AC', '#A6BCCC', '#E6ECE6']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'pa_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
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
    'pa_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'pa_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
    # ---- new here
    'pa_chestnut': pk.make_ramp(['#241226', '#4A2430', '#7C402E', '#AE6A3E', '#D9A26A', '#F6DCAE']),
})
FINE = ('pa_slate', 'pa_river', 'pa_ice', 'pa_snowshade', 'pa_window')   # quarter steps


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




# ---- the plan of each version: the same train, child and bank; the art has the town and the gorge at their full height

# line: the rail's row at (column, row) points, level near us and climbing out of sight as the river bends away; water, bank: first row of the river at the left, of the near bank
PLAN = {
    True: dict(line=[(-90, 43.0), (22, 43.0), (40, 41.6), (52, 39.7), (64, 37.7), (100, 31.7)], bank=55,
               sky=[(0, 1.6), (8, 2.6), (16, 4.4), (22, 5.4)]),
    False: dict(line=[(-90, 47.0), (22, 47.0), (40, 45.8), (52, 44.2), (64, 42.4), (100, 37.0)], bank=55,
                sky=[(0, 1.2), (8, 1.7), (18, 2.1), (25, 2.3), (28, 3.4), (33, 4.8)]),
}


def rail(art, x):
    """The rail's row at a column."""
    return curve(PLAN[art]['line'], x)


def sky(T, art):
    """Low slate cloud, a little paler over the gap."""
    n = 0.5 * (vn(XX / 15.0, YY / 3.4, 1.0, 71) - 0.5) * np.clip((40 - YY) / 20, 0, 1)
    T.put(YY < N, 'pa_slate', whole(sky_steps(PLAN[art]['sky'], YY) + n, 4))


# the crests of the three slopes: the far ridge that closes the gorge, the town's hill at the left, the wooded wall at the right
CREST = {
    True: dict(far=[(0, 14), (30, 14), (42, 16), (64, 14)], town=[(-2, 1), (8, 3), (20, 6), (30, 12), (39, 19), (46, 28), (54, 40)], wall=[(30, 40), (40, 31), (46, 21), (52, 12), (59, 5), (66, 1)]),
    False: dict(far=[(0, 28), (30, 28.6), (42, 30.0), (64, 28)], town=[(-2, 9), (5, 13), (9, 19), (12, 24.6), (22, 27.4), (34, 31), (46, 40)], wall=[(34, 42), (42, 34), (49, 30), (54, 27), (57, 21), (66, 11)]),
}


def woods(T, on, crest, seed, tone):
    """Bare woods on a steep slope: soft plum-grey masses, a ragged top, snow showing between them on the ledges."""
    d = YY - crest
    mass = vn((XX + 0.7 * YY) / 6.5, (YY - 0.4 * XX) / 5.0, 1.0, seed)
    fine = vn(XX / 1.6, YY / 3.2, 1.0, seed + 1) - 0.5
    T.put(on, 'pa_hillside', whole(tone + 1.5 * (mass - 0.5) + 0.7 * fine + 0.7 * np.clip(1 - d / 3.0, 0, 1), 2))
    gap = vn((XX - 0.9 * YY) / 8.0, (YY + 0.35 * XX) / 2.4, 1.0, seed + 2)
    T.put(on & (gap > 0.70) & (d > 2.5), 'pa_snowshade', whole(3.0 + 2.6 * (gap - 0.70) / 0.3, 4))


def crest_row(art, name, seed, rough=1.6):
    return curve(CREST[art][name], XX) + rough * (vn(XX, 0 * XX, 2.3, seed) - 0.5) + 0.8 * (vn(XX, 0 * XX, 1.1, seed + 4) - 0.5)


def hemlock(T, x, foot, h, wide, dark=2.0):
    """One hemlock: narrow, drooping, lopsided, with thin snow on its boughs."""
    for j in range(h):
        u = (j + 1) / h
        a = wide * u * (0.75 + 0.5 * float(_hash(x, j, 31)))
        b = wide * u * (0.75 + 0.5 * float(_hash(x, j, 32)))
        y = foot - h + 1 + j
        for c in range(int(round(x - a)), int(round(x + b)) + 1):
            T.dot(c, y, 'pa_hemlock', dark + (0.9 if c > x else 0))
        if j % 3 == 1 and j > 1 and wide > 1.5:
            s = -1 if (j // 3) % 2 else 1
            for c in range(1, max(2, int(round((a if s < 0 else b) * 0.8))) + 1):
                T.dot(x + s * c, y, 'pa_snowshade', 5.2)


# the town, back row first: column, foot row, width of the gable front, its height to the eaves, rows of the gable, depth of the long side to the right, ramp, step, windows [(column, row up from the foot, lit)], chimney column or None
TOWN = {
    True: [
        (3, 13, 6, 6, 4, 4, 'pa_brickshade', 4.6, [(1, 4, 1), (4, 1, 0)], 11),
        (16, 16, 5, 6, 3, 4, 'pa_paint_cream', 3.0, [(1, 4, 0), (3, 1, 1)], None),
        (-3, 24, 7, 7, 4, 3, 'pa_shutter_blue', 4.0, [(4, 5, 0), (5, 1, 1)], None),
        (8, 24, 6, 7, 4, 3, 'pa_paint_yellow', 2.6, [(1, 5, 1), (4, 4, 0), (3, 1, 0)], None),
        (20, 25, 6, 6, 4, 4, 'pa_brick', 3.4, [(1, 4, 0), (4, 3, 1)], 27),
        (32, 28, 5, 6, 3, 3, 'pa_paint_cream', 2.8, [(1, 4, 1), (3, 1, 0)], None),
        (2, 36, 6, 8, 4, 3, 'pa_brick', 3.0, [(1, 6, 0), (4, 5, 1), (2, 1, 0)], None),
        (13, 36, 6, 7, 4, 4, 'pa_shutter_green', 4.8, [(1, 5, 1), (4, 1, 0)], None),
        (25, 36, 6, 6, 4, 4, 'pa_brickshade', 4.6, [(1, 4, 0), (4, 1, 1)], None)],
    False: [
        (1, 21, 5, 6, 3, 2, 'pa_brickshade', 4.6, [(1, 4, 1), (3, 1, 0)], 6),
        (-3, 32, 7, 7, 4, 3, 'pa_shutter_blue', 4.0, [(4, 5, 0), (5, 1, 1)], None),
        (9, 33, 6, 6, 3, 3, 'pa_paint_yellow', 2.6, [(1, 4, 1), (4, 3, 0)], None),
        (20, 34, 5, 5, 3, 4, 'pa_paint_cream', 2.8, [(1, 3, 0), (3, 2, 1)], None),
        (2, 42, 6, 7, 4, 3, 'pa_brick', 3.0, [(1, 5, 0), (4, 4, 1), (2, 1, 0)], None),
        (13, 42, 6, 6, 4, 4, 'pa_shutter_green', 4.8, [(1, 4, 1), (4, 1, 0)], None),
        (26, 42, 5, 5, 3, 4, 'pa_brickshade', 4.6, [(1, 3, 0), (3, 1, 1)], None)],
}


def house(T, x, foot, w, h, g, deep, ramp, step, panes, stack):
    """A tall painted house: a gable front toward us, its long side in shade to the right under a roof of snow, narrow windows, a chimney."""
    cold = 1.4 if foot > 35 else 0.0                                         # the lowest houses lie deepest in the gorge
    eave = foot - h + 1                                                     # the first row of the wall under the gable
    mid = x + (w - 1) / 2.0
    peak = eave - g
    if stack is not None:
        T.put(box(stack, peak - 2, stack + 1, eave), 'pa_brickshade', 3.4)
        T.put(box(stack, peak - 3, stack + 1, peak - 3), 'pa_snowshade', 7.0)
    T.put(box(x + w, eave, x + w - 1 + deep, foot), ramp, step - 1.3)
    for j in range(g + 1):                                                   # the roof's snow slope over the long side, leaning with the gable
        y = peak + j
        half = (w / 2.0 + 0.6) * j / g
        a, b = mid - half, mid + half
        T.put((YY == y) & (XX >= np.ceil(a - 0.5)) & (XX <= np.floor(b + 0.5)), ramp, step + 0.3)
        T.put((YY == y) & (XX > np.floor(b + 0.5) - 1) & (XX <= np.floor(b + 0.5) + deep), 'pa_snowshade', 6.2 - cold - 0.25 * j)
        T.put((YY == y) & (XX >= np.ceil(a - 0.5)) & (XX <= np.ceil(a - 0.5)), 'pa_snowshade', 7.0 - cold)
    T.put(box(x, eave, x + w - 1, foot), ramp, step)
    T.put(box(x + w, eave, x + w - 1 + deep, eave), ramp, step - 1.9)
    for c, up, lit in panes:
        T.put(box(x + c, foot - up - 1, x + c, foot - up), 'pa_window' if lit else 'pa_shutter_black', 5.6 if lit else 2.6)
    T.put(box(x, foot + 1, x + w - 1 + deep, foot + 1), 'pa_snowshade', 5.4 if foot < 35 else 3.6)


def ledge(art):
    """First row of the river under the railway's stone wall: the wall is tall near us and low where the line bends away."""
    r = rail(art, XX)
    return np.round(r + curve([(-1, 4.4), (30, 4.0), (48, 2.8), (64, 2.0)], XX))


def river(T, art):
    """Dark steel water between shelves of ice; the ice is thickest along both banks and where the bend slows the river."""
    P = PLAN[art]
    top, low = ledge(art), P['bank'] + 1
    on = (YY >= top) & (YY <= low + 2)
    d = (YY - top) / np.maximum(low - top, 1)
    st = 2.6 + 1.6 * np.clip(XX / 64.0, 0, 1) + 1.0 * (vn(XX / 9.0, YY / 1.2, 1.0, 21) - 0.5)
    T.put(on, 'pa_river', whole(st, 4))
    shelf = 0.16 + 0.10 * (vn(XX, 0 * XX, 5.0, 22) - 0.5) + 0.05 * np.clip((XX - 30) / 30, 0, 1)
    n = vn(XX, 0 * XX, 6.0, 23)
    near = curve([(0, 0.80), (16, 0.72), (30, 0.50), (48, 0.46), (64, 0.60)], XX) - 0.12 * (n - 0.5)
    T.put(on & (d < shelf) & (YY > top - 1), 'pa_ice', whole(2.0 + 0.8 * vn(XX, 0 * XX, 3.0, 24), 4))
    sheet = tidy(on & (d > near))
    T.put(sheet, 'pa_ice', whole(2.4 + 1.0 * (d - near) + 0.6 * vn(XX / 4.0, YY, 1.0, 25), 4))
    T.put(sheet & ~shifted(sheet, 0, 1), 'pa_ice', 3.8)


def stand(art, x):
    """The row on which boots stand at a column of the near bank: it climbs a little onto the drift at the left."""
    return PLAN[art]['bank'] + int(round(float(curve([(22, 4.0), (30, 4.6), (44, 7.0)], x))))


def dents(T, art):
    """What earlier trains have left: a trodden line from the sledge to the deep drift, and the hole where it ends."""
    for i, x in enumerate((48, 45, 41, 38, 35, 32)):
        y = stand(art, x) + i % 2
        T.put(box(x, y, x + 1, y), 'pa_snowshade', 3.2)
    foot = stand(art, 25)
    hole = ((XX - 25.5) / (6.6 - 0.9 * (YY < foot))) ** 2 + ((YY - foot + 0.4) / 2.2) ** 2 + 0.5 * (vn(XX, YY, 2.2, 47) - 0.5) < 1
    T.put(shifted(hole, 0, 1) | shifted(hole, 1, 0) | shifted(hole, -1, 0), 'pa_snowshade', 5.0)
    T.put(hole, 'pa_snowshade', whole(2.8 + 0.5 * (YY - foot + 1) + 0.5 * vn(XX, YY, 3.0, 48), 4))


SLEDGE = ['t.........',
          't.........',
          'ttttttttt.',
          '.i..i..i.i',
          '.iiiiiiii.']


def bank(T, art):
    """The near bank: a smooth lit rim, a deep drift at the left, soft blue hollows."""
    b = PLAN[art]['bank']
    top = np.round(b + curve([(-1, 3.0), (6, 1.6), (14, 0.2), (22, 0.0), (30, 0.8), (40, 2.0), (52, 2.4), (66, 1.4)], XX))
    on = YY >= top
    st = 4.9 - 0.12 * (YY - top) + 1.4 * (vn((XX + 1.2 * YY) / 13.0, YY / 4.5, 1.0, 44) - 0.5)
    T.put(on, 'pa_snowshade', whole(st, 4))
    T.put(YY == top, 'pa_snowshade', 6.8)
    T.put(YY == top + 1, 'pa_snowshade', 5.8)
    return on


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    T = Tones()
    sky(T, art)
    r = np.round(rail(art, XX))
    far = crest_row(art, 'far', 3, 2.0)
    T.put((YY >= far) & (YY < r), 'pa_hillside', whole(4.4 + 0.8 * (vn(XX / 3.0, YY / 2.0, 1.0, 8) - 0.5), 2))
    wall = crest_row(art, 'wall', 11)
    woods(T, (YY >= wall) & (YY < r), wall, 51, 2.7)
    for x, f, h, w in FIRS[art]:
        hemlock(T, x, f, h, w)
    hill = crest_row(art, 'town', 13)
    woods(T, (YY >= hill) & (YY < r), hill, 61, 3.0)
    lots = TOWN[art]
    for lot in lots:                                                        # trodden snow round each house, so that it stands on its hill
        x, foot, w, h, g, deep = lot[:6]
        f = ((XX - x - (w + deep) / 2.0) / ((w + deep) * 0.75)) ** 2 + ((YY - foot - 0.5) / 2.6) ** 2 < 1
        T.put(f & (YY < r) & (YY >= hill), 'pa_snowshade', whole((4.2 if foot < 30 else 3.0) + 0.8 * (vn(XX / 3.0, YY / 2.0, 1.0, 66) - 0.5), 4))
    for lot in lots:
        house(T, *lot)
    if art:
        T.put(box(13, 7, 13, 7), 'pa_hillside', 3.0)                            # one pixel of snow that made a small cross with its neighbours
    # the railway's ledge: a snowy shelf, the wall of rough stone under it
    T.put((YY >= r - 2) & (YY < r), 'pa_snowshade', whole(2.0 + 0.6 * (vn(XX, 0 * XX, 4.0, 52) - 0.5), 4))
    river(T, art)
    w = ledge(art)
    stone = (YY > r) & (YY < w)
    T.put(stone, 'pa_ledge', whole(2.8 + 1.2 * (vn(XX / 2.4, YY / 1.0, 1.0, 53) - 0.5), 2))
    T.put(stone & (YY == r + 1), 'pa_snowshade', whole(5.0 + 0.8 * (vn(XX, 0 * XX, 3.0, 54) - 0.5), 4))
    T.put(YY == r, 'pa_steel', 2.2)
    bank(T, art)
    dents(T, art)
    T.sprite(SLEDGE, 53, PLAN[art]['bank'] + 7, dict(t=('pa_chestnut', 5.6), i=('pa_shutter_black', 1.6)), flip=True)
    T.put(box(54, PLAN[art]['bank'] + 8, 61, PLAN[art]['bank'] + 8), 'pa_snowshade', 3.2)
    _STILL[art] = T
    return T


FIRS = {
    True: [(45, 30, 9, 2.0), (50, 22, 7, 1.7), (57, 27, 10, 2.2), (61, 16, 8, 2.0), (39, 32, 6, 1.6)],
    False: [(49, 40, 8, 1.9), (58, 32, 8, 2.0), (62, 24, 7, 1.8)],
}


# ---- the train: hand-drawn, facing left; each vehicle rides the line by itself

STEP, START = 6, 5                         # columns the train runs a pose; the column of its buffers at pose 0
LAP = BEATS * STEP                         # the next trip follows 192 columns behind
ENGINE = ['.kkkk................',
          '..KK........sssssss..',
          '..KK..Bb..RRRRRRRRRR.',
          '..KK..Bb...CW1111CC..',
          '.hhhhhhYhhhCW1111CC..',
          '.HHHHHHyHHHCW1111CC..',
          '.HHHHHHyHHHCCCCCCCC..',
          '.GGGGGGyGGGCCCCCCCC..',
          '.gggggggggggcccccccc.',
          'LPPPPPPPPPPPPPPPPPPPo']
AXLES = (3, 9, 15)                         # the middle columns of the engine's three pairs of wheels
CHIMNEY = 2.5
TENDER = ['.oO.oo..',
          'oOooOooo',
          'CCCCCCCC',
          'CCCCCCCC',
          'cccccccc',
          'PPPPPPPP']
COACH = ['..sssssssssssssssssss..',
         'RRRRRRRRRRRRRRRRRRRRRRR',
         'E11111E22222E33333EdddC',
         'E11111E22222E33333EdddC',
         'E11111E22222E33333EdddC',
         'E11111E22222E33333EdddC',
         'E11111E22222E33333ECCCC',
         'CTTTTTTTTTTTTTTTTTECCcC',
         'CCCCCCCCCCCCCCCCCCECCcC',
         'ccccccccccccccccccccccc',
         '.PPPPPPPPPPPPPPPPPPPPP.']
assert all(len(r) == len(q[0]) for q in (ENGINE, TENDER, COACH) for r in q)
BOGIES = (4, 18)
TRAIN_INK = dict(k=('pa_slateroof', 4.4), K=('pa_slateroof', 2.5), h=('pa_slateroof', 4.4), H=('pa_slateroof', 3.0), G=('pa_slateroof', 2.8), g=('pa_slateroof', 2.4), Y=('pa_paint_yellow', 3.4), y=('pa_paint_yellow', 2.4), B=('pa_paint_yellow', 4.0), b=('pa_paint_yellow', 3.0),
                 s=('pa_snowshade', 3.75), R=('pa_slateroof', 4.5), C=('pa_chestnut', 4.0), c=('pa_chestnut', 3.0), E=('pa_chestnut', 4.0), T=('pa_chestnut', 5.5), d=('pa_window', 5.0), W=('pa_window', 5.25),
                 P=('pa_shutter_black', 3.4), L=('pa_lamp', 6.0), o=('pa_shutter_black', 2.8), O=('pa_shutter_black', 4.0))

# heads at the windows, five columns by five rows, looking out to the left or right; the last is the driver's
FACES = {
    'kid': ['.tttt', 'mlllS', 'mlelS', 'nllsS', '.rrrr'],
    'kid2': ['mtttt', 'mlllS', '.lelS', 'nllsS', '.rrrr'],
    'old': ['.ggg.', '.llgg', '.lelg', 'nllsg', '.ccc.'],
    'cap': ['vvvv.', '.lllh', '.lelh', 'nlls.', '.ccc.'],
    'braid': ['.hhh.', 'hhll.', 'hlel.', 'hslln', 'hccc.'],
    'driver': ['vvvv', '.les', 'nlls'],
}
SEATS = [('kid', None, 'old'), ('braid', 'cap', None)]
SKIN = {'driver': 6.0, 'kid': 3.2, 'old': 7.0, 'cap': 5.4, 'braid': 4.2}
WEAR = {'driver': dict(v=('pa_denim', 4.0)), 'kid': dict(t=('pa_cloth_teal', 5.0), m=('pa_wool', 7.0), r=('pa_cloth_plum', 4.6), h=('pa_hair', 2.6)), 'old': dict(g=('pa_hair', 7.4), c=('pa_cloth_green', 5.0)),
        'cap': dict(v=('pa_shutter_blue', 4.8), c=('pa_cloth_plum', 5.0), h=('pa_hair', 3.4)), 'braid': dict(h=('pa_hair', 5.0), c=('pa_cloth_red', 5.0))}


def ink(who):
    s = SKIN[who]
    return dict(WEAR[who], l=('pa_skin', s + 0.9), s=('pa_skin', s), S=('pa_skin', s - 0.5), n=('pa_skin', s + 1.2), e=('pa_hair', 0.0))


def tilt(art, x0, n, posts):
    """The row of the rail under each column of a stiff vehicle at column x0: it leans by whole rows at its posts, so that it keeps its shape as it runs round the curve."""
    a, b = float(rail(art, x0)), float(rail(art, x0 + n - 1))
    k = min(len(posts), int(round(a - b)))
    base = int(round((a + b) / 2 + k / 2.0))
    use = {0: (), 1: (len(posts) // 2,), 2: (0, len(posts) - 1)}.get(k, range(k))
    cuts = [posts[i] for i in use]
    return [base - sum(j >= q for q in cuts) for j in range(n)]


def wheel(T, x, y):
    """A wheel five pixels across: a disc of worn steel with a lighter tyre; dark shows only between two wheels, so that no rod crosses a spoke."""
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if abs(dx) == 2 and abs(dy) == 2:
                continue
            edge = max(abs(dx), abs(dy)) == 2
            T.dot(x + dx, y + dy, 'pa_steel', 4.0 if edge else 3.0)


CRANK = [(-1, 0), (1, 1), (0, -1), (-1, 1), (1, 0), (-1, -1), (0, 1), (1, -1)]                 # the crank pin pose by pose: three eighths of a turn, rolling to the left


def front(p):
    """The column of the engine's buffers at pose p: falling, to the left."""
    return START - STEP * p


def vehicle(T, rows, x, off, up, who=None):
    top = next((i for i, row in enumerate(rows) if '1' in row), 0)                      # the first row of its glass
    for i, row in enumerate(rows):
        for j, ch in enumerate(row):
            y = off[j] - up - (len(rows) - 1 - i)
            if ch in '123' and who:
                w = who[int(ch) - 1]
                c = FACES[w[0]][i - top][j - row.index(ch)] if w else '.'
                T.dot(x + j, y, *(ink(w[1])[c] if c != '.' else ('pa_window', 5.25)))
            elif ch in TRAIN_INK:
                T.dot(x + j, y, *TRAIN_INK[ch])


def train(T, art, p, x):
    """The engine with its buffers at column x, its tender and two carriages, coupled."""
    n = len(ENGINE[0])
    if x + n > -1 and x < N + 1:
        off = tilt(art, x, n, (6, 12, 18))
        for j in range(1, n - 1):
            for u in range(1, 6):
                T.dot(x + j, off[j] - u, 'pa_shutter_black', 2.0)
        for c in AXLES:
            wheel(T, x + c, off[c] - 3)
        vehicle(T, ENGINE, x, off, 5, [('driver', 'driver')])
        dx, dy = CRANK[p % 8]
        for j in range(AXLES[0], AXLES[-1] + 1):
            T.dot(x + j + dx, off[j] - 3 + dy, 'pa_steel', 5.5)
    x += n
    n = len(TENDER[0])
    if x + n > -1 and x < N + 1:
        off = tilt(art, x, n, (3, 6))
        for j in range(1, n - 1):
            for u in (1, 2, 3):
                T.dot(x + j, off[j] - u, 'pa_shutter_black', 3.2)
        for c in (1, 5):
            T.put(box(x + c, off[c] - 2, x + c + 1, off[c] - 1), 'pa_steel', 2.2)
        vehicle(T, TENDER, x, off, 3)
    x += n
    for q, seats in enumerate(SEATS):
        T.dot(x, round(rail(art, x)) - 4, 'pa_shutter_black', 4.0)                       # the coupling, and the bellows over it
        T.dot(x, round(rail(art, x)) - 5, 'pa_shutter_black', 4.0)
        x += 1
        n = len(COACH[0])
        if x + n > -1 and x < N + 1:
            off = tilt(art, x, n, (6, 12, 18, 22))
            for j in range(2, n - 2):
                T.dot(x + j, off[j] - 2, 'pa_shutter_black', 2.8)
                T.dot(x + j, off[j] - 1, 'pa_shutter_black', 2.8)
            for c in BOGIES:
                for e in (c - 2, c + 1):
                    T.put(box(x + e, off[c] - 2, x + e + 1, off[c] - 1), 'pa_steel', 2.2)
            who = [s and (s if s != 'kid' or p % 4 < 2 else 'kid2', s) for s in seats]
            vehicle(T, COACH, x, off, 3, who)
        x += n


# the broken image of each window, unlike its neighbours' and never on two rows that touch: row under the ice, column, width
GLINTS = [((1, 0, 4), (3, 1, 2), (6, 0, 2)), ((1, 1, 3), (4, 0, 3)), ((1, 0, 2), (3, 0, 4), (5, 2, 2)), ((2, 1, 3), (4, 2, 2)), ((1, 0, 3), (3, 2, 3), (6, 1, 2)), ((1, 2, 3), (3, 0, 2), (5, 1, 3))]


def lamps(T, art, x):
    """The lit windows in the dark river: broken level strokes under each pane, only on open water."""
    x += len(ENGINE[0]) + len(TENDER[0])
    water = T.isa('pa_river')
    for q in range(len(SEATS)):
        x += 1
        for i in (0, 1, 2):
            a = x + 1 + 6 * i
            if a > N or a + 5 < 0:
                continue
            top = int(ledge(art)[0, min(max(a + 2, 0), N - 1)])
            for d, dx, w in GLINTS[(3 * q + i) % len(GLINTS)]:
                T.put(box(a + dx, top + d, a + dx + w - 1, top + d) & water, 'pa_window', 4.25 - 0.25 * d)
        x += len(COACH[0])


# ---- the steam

def steam(im, art, p):
    """One long cloud over the line: every few columns the chimney leaves a billow, which swells, stands in the cold air, drifts back along the hill and thins away; all melted into one body and shaded as one."""
    gap, life = 2.0, 15.0
    body, old = np.zeros((N, N)), np.zeros((N, N))
    mouth = front(p) + CHIMNEY
    per = int(LAP / gap)
    top = 17.2
    for i in range(int(-14 / gap), int(N / gap) + 8):
        c = START + CHIMNEY + i * gap
        a = ((c - mouth) % LAP) / STEP                                       # poses since the chimney was there
        if a > life:
            continue
        j = float(_hash(i % per, 0, 3))
        g = 1 - np.exp(-a / 2.4)
        r = (1.3 + (2.2 if art else 1.9) * g) * (0.6 + 0.7 * j)
        up = top + (1.6 if art else 0.4) * g * (0.4 + 0.8 * float(_hash(i % per, 2, 5))) 
        q = 1 - ((XX - c - 0.35 * a) / (r * 1.5)) ** 2 - ((YY - float(rail(art, c)) + up) / r) ** 2
        w = np.clip(q, 0, 1) * (1 - (a / life) ** 1.5)
        body += w
        old = np.maximum(old, np.where(w > 0.02, a / life, 0))
    n = vn(XX / 4.4, YY / 2.8, 1.0, 61) - 0.5
    n2 = vn(XX / 1.9, YY / 1.7, 1.0, 62) - 0.5
    d = body * 1.5 - (0.10 + 0.42 * old) + (0.6 * n + 0.3 * n2) * (0.3 + 0.9 * old)
    a = np.clip(d * 1.2, 0, 1) * (1.0 - 0.45 * old) * (body > 0.05)
    if not art:
        a = a * np.clip((YY - 28.0) / 1.5 + 0.34, 0, 1)
    a = whole(a, 6)
    a[a < 0.16] = 0
    over = sum(shifted(body, 0, k) for k in (1, 2, 3))
    c = colours('pa_steam', whole(np.clip(6.8 - 1.0 * np.clip(over, 0, 2.6) + 1.6 * n + 0.6 * n2 - 1.6 * old, 3.4, 7.2), 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


# ---- wood smoke from the chimneys

def smoke(im, art, p):
    """Thin unbroken columns from the chimneys of the town: they widen as they climb, bend a little and fade."""
    for x, y, tall, seed, bend in SMOKE[art]:
        u = (y - YY - 0.0) / tall                                            # 0 at the pot, 1 where it is gone
        t = 2 * np.pi * (p / BEATS)
        mid = x + bend * np.clip(u, 0, 1) ** 1.6 + 0.9 * u * np.sin(6.0 * u - t + seed)
        wide = 0.8 + 1.5 * u
        a = np.clip(1.25 - np.abs(XX - mid) / wide, 0, 1) * np.clip(1 - u, 0, 1) ** 0.7 * (u >= 0) * 0.62
        a = whole(a, 6)
        c = colours('pa_steam', whole(4.8 + 0.8 * (XX < mid), 2))
        im[:] = im * (1 - a[..., None]) + c * a[..., None]


SMOKE = {True: ((11.5, 3, 8, 0.0, 5.0), (27.5, 13, 13, 2.6, 5.0)), False: ((6.5, 12, 12, 0.0, -4.0),)}


TAIL = 82                                                                     # the column where the last carriage ends in pose 0
THICK = {11: (47, .20), 12: (41, .34), 13: (39, .62), 14: (34, .92), 15: (25.6, 1.0), 16: (24.5, 1.0), 17: (17, .74), 18: (10, .60), 19: (3, .45)}  # the thickest billow: its column and how far it closes, over the hole in poses 15 and 16


def drift(im, art, p, billow=False):
    """The low steam the last carriage drags out behind it. Next to the carriage it is fresh and lies on the rails; the older it is, the farther back it lies and the lower it has sunk: over the ledge, over the river, onto the bank, where it tears and thins. So it follows the train to the left as one long sloping sheet, passes over the hole for two poses and goes on out of the picture. With `billow` only its thickest part is laid."""
    if not 3 <= p <= 24:
        return
    b = PLAN[art]['bank']
    age = (XX - (TAIL - STEP * p)) / 4.5                                      # poses since the carriage let it go
    sunk = np.clip((age - 0.8) / 5.6, 0, 1)
    sunk = sunk * sunk * (3 - 2 * sunk)
    top = rail(art, XX) + 0.5
    mid = top + (b + 1.0 + 0.04 * np.clip(XX - 25, 0, 40) - top) * sunk
    w = XX + 1.5 * p                                                          # the billows themselves only creep to the left
    n = vn(w / 6.5, YY / 3.0 + 9, 1.0, 91) - 0.5
    n2 = vn(w / 2.8, YY / 1.7 + 9, 1.0, 93) - 0.5
    d = YY - mid + 2.4 * n
    wide = 2.6 + 3.0 * np.clip(age / 6.0, 0, 1)
    thick = curve([(-1.6, 0), (0.6, .37), (3.2, .44), (6, .74), (8.6, .76), (10.4, .42), (12.4, 0)], age)
    a = np.clip(1.7 * (1 - np.abs(d) / wide), 0, 1) * thick * np.clip(1.0 + 1.3 * n + 0.8 * n2, 0.1, 1.2)
    x, k = THICK.get(p, (0, 0))
    rx, ry, torn = (11.4, 8.0, 0.22) if p in (15, 16) else (14.5, 6.6, 0.8)    # long and torn on its way, closed only over the hole
    core = np.clip((2.3 if p in (15, 16) else 1.6) * (1 - np.hypot((XX - x) / rx, (YY - b - 1.4) / ry) + torn * n + 0.4 * torn * n2), 0, 1) * k
    a = core if billow else np.maximum(a, core)
    a = np.where(XX > 50, a * np.clip((b + 5 - YY) / 3, 0, 1), a)              # behind the sledge, not over it
    a = whole(np.clip(a, 0, 1), 10)
    a[a < 0.1] = 0
    c = colours('pa_steam', whole(np.clip(5.0 - 0.16 * d + 1.6 * n + 0.6 * n2, 3.6, 6.6), 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


# ---- the child on the bank, drawn facing left: twelve columns, seventeen rows, boots on the last

HEAD = ['....zzz.....',
        '....zzz.....',
        '....yyyy....',
        '...yyyyyy...',
        '...YyYYyY...',
        '...llsssh...',
        '...lelssh...',
        '..nllssSh...',
        '...qlssS....']
GRIN = HEAD[:8] + ['...ollsS....']
def lift(rows, *edits):                                                    # noqa: E302
    """Rows with other letters written into them: (row, column, letters)."""
    out = [list(r) for r in rows]
    for y, x, s in edits:
        out[y][x:x + len(s)] = s
    return [''.join(r) for r in out]


BODY = ['..rrrrrrr...', '....Rrrrrr..', '....Rrrrdr..', '....Rrrrdm..', '....rrrrr...', '....jjjjj...', '....jj.jj...', '...bbb.bb...']
DEEP = ['..rrrrrrrr..', '....Rrrrr...', '....Rrrrd...', '....Rrrrd...', '....rrrrr...', '....jjjjj...', '....jj.jj...', '....bb.bb...']
CHILD = {
    # one arm up toward the train
    'wave': lift(HEAD, (2, 0, 'mm'), (3, 0, 'mm'), (4, 1, 'r'), (5, 1, 'r'), (6, 1, 'r'), (7, 1, 'r'), (8, 1, 'rr')) + BODY,
    'wave2': lift(HEAD, (3, 0, 'mm'), (4, 0, 'mm'), (5, 1, 'r'), (6, 1, 'r'), (7, 1, 'r'), (8, 1, 'rr')) + BODY,
    # running through snow
    'run': GRIN + ['...rrrrrr...', '.mrrRrrrrr..', '....Rrrrdrm.', '....Rrrrd...', '....rrrrr...', '...jjjjjj...', '.bjj...jjj..', '.b.......bb.'],
    'run2': GRIN + ['....rrrrr...', '...rRrrrr...', '..mmRrrrr...', '....Rrrrd...', '....rrrrr...', '.....jjj....', '....jjjjjb..', '....bb......'],
    # in up to the waist, both arms up
    'whoa': lift(GRIN, (2, 0, 'mm'), (3, 0, 'mm'), (4, 1, 'r'), (5, 1, 'r'), (6, 1, 'r'), (7, 1, 'r'), (8, 1, 'rr'), (2, 10, 'mm'), (3, 10, 'mm'), (4, 10, 'r'), (5, 10, 'r'), (6, 10, 'r'), (7, 9, 'rr'), (8, 8, 'rr')) + DEEP,
    'whoa2': lift(GRIN, (3, 0, 'mm'), (4, 0, 'mm'), (5, 1, 'r'), (6, 1, 'r'), (7, 1, 'r'), (8, 1, 'rr'), (3, 10, 'mm'), (4, 10, 'mm'), (5, 10, 'r'), (6, 10, 'r'), (7, 9, 'rr'), (8, 8, 'rr')) + DEEP,
}
CHILD_INK = dict(z=('pa_wool', 7.0), y=('pa_cloth_yellow', 4.6), Y=('pa_cloth_yellow', 3.2), m=('pa_cloth_yellow', 5.4), l=('pa_skin', 7.4), s=('pa_skin', 6.6), S=('pa_skin', 5.8), n=('pa_skin', 7.8), q=('pa_skin', 5.4), o=('pa_skin', 3.8), e=('pa_hair', 0.0), h=('pa_hair', 4.5),
                 r=('pa_cloth_red', 4.6), R=('pa_cloth_red', 5.6), d=('pa_cloth_red', 3.2), j=('pa_denim', 4.5), b=('pa_bark', 2.4), w=('pa_snowshade', 7.6))
# only the hat above the snow, then a mitten beside it, waving
CHILD['hat'] = HEAD[:5] + ['............'] * 12
CHILD['hat_a'] = lift(CHILD['hat'], (0, 0, 'mm'), (1, 0, 'mm'), (2, 0, '.r'), (3, 1, 'r'), (4, 1, 'r'))
CHILD['hat_b'] = lift(CHILD['hat'], (1, 1, 'mm'), (2, 1, 'mm'), (3, 1, 'r'), (4, 1, 'r'))
CHILD['snowy'] = lift(CHILD['whoa2'], (1, 5, 'w'), (2, 6, 'ww'), (9, 3, 'w'), (9, 8, 'w'))


def tale():
    """Who, where, how deep: for each pose the sprite, its left column, the rows of it under the snow, and whether it looks right."""
    t = [('wave', 42, 0, False)] * BEATS
    for p in (29, 31, 1, 3, 5):
        t[p] = ('wave2', 42, 0, False)
    for i, x in enumerate((39, 36, 33, 30, 27, 24)):
        t[6 + i] = ('run2' if i % 2 else 'run', x, 0 if i < 5 else 1, False)
    t[12], t[13], t[14], t[15] = ('whoa', 21, 4, False), ('whoa2', 20, 7, False), ('whoa', 20, 9, False), ('whoa2', 20, 11, False)
    for p in range(16, 20):
        t[p] = ('hat', 20, 12, False)
    t[20], t[21], t[22] = ('hat_a', 20, 12, False), ('hat_b', 20, 12, False), ('hat_a', 20, 12, False)
    t[23] = ('snowy', 20, 7, False)
    for i, x in enumerate((24, 29, 34, 38)):
        t[24 + i] = ('run' if i % 2 else 'run2', x, 1 if i == 0 else 0, True)
    return t


TALE = tale()


def child(T, art, p):
    name, x, deep, right = TALE[p]
    foot = stand(art, x + 3)
    rows = CHILD[name]
    T.sprite(rows[:len(rows) - deep] if deep else rows, x, foot, CHILD_INK, flip=right)


# ---- the scene

def scene(p, art):
    T = still(art).copy()
    for x in (front(p), front(p) + LAP):
        lamps(T, art, x)
        train(T, art, p, x)
    im = np.zeros((N, N, 3))
    T.lay(im)
    smoke(im, art, p)
    steam(im, art, p)
    F = Tones()
    child(F, art, p)
    if p < 15:                                                             # the steam is still behind the child
        drift(im, art, p)
    F.lay(im)
    if p >= 12:                                                            # its thick part reaches the child from the right, then all of it is in front
        drift(im, art, p, p < 15)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'engine')


if __name__ == '__main__':
    skies = {'slate cloud': [(y, pk.shade('pa_slate', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
