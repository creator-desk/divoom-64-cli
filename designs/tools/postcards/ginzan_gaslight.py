"""ginzan-gaslight: gas lamps come on up a snowy street of tall wooden inns in Ginzan Onsen, and friends on a red bridge turn to follow the light; Japan, on a 64x64 LED panel.

The picture. One perspective, looking up the stream at blue dusk: `scale` gives the pixels a metre at each column for what stands a given distance from the stream's middle, `row` the row of a height above the banks. The
eye is 3.4 m above the banks, so the snowy banks rise behind the people's heads. Inns of two to four floors stand on both sides, an invented street and no real inn's front: each is a string for every floor (`INNS`), one
letter a column, with unequal windows, plaster panels, uprights and balconies on the upper floors. A dark hill with cedars closes the valley. Two arched red-brown bridges cross the stream one behind the other.

The people. Two friends in winter coats on the near bridge, a younger man with short black twists and an older woman with silver hair, and someone from an inn in a padded jacket with a snow shovel.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). All the lamps are lit. The snow on the near eave sags, a lump slides off and breaks on the man's back in a soft puff. He turns to look, both
laugh, and his friend brushes the snow off; the shovel is tipped over the rail into the stream. The lamps dim one after another while the steam thickens, the friends look up the street, and the lamps come on again from the
far end toward us, each over several steps, until the nearest lights the bridge.

How the loop closes. Nothing snaps off: `level` lets each lamp dim as slowly as it comes on, in the same order. The snow left on the eave creeps down to fill the gap, and the shovel is filled again behind the rail. The sky
does not change, as the clock and the date stand on it; the dusk deepens only by the lamps' going out.

The face. The same street with the eye's level twelve rows lower: tall inns only in the outer nine columns at each side, lower ones between, all below row 28 where the date stands above them. Nothing there changes above
row 28 between columns 10 and 54.

Scale. Near figures are 18 rows to the soles, about 10 px a metre, a little larger than the bridge they stand on (about 9 px a metre for a stream just under 6 m wide). Lamps are 3.6 m to the glass. Inns 6.4 to 10.8 m to the eave.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ginzan-gaslight'
FRAMES, SPEED = 48, 200
META = {"title": "Ginzan Onsen", "category": "creative",
        "description": "Gas lamps come on one after another along a stream between tall wooden inns in Ginzan Onsen, Japan, in the last snow of March. Friends on a red bridge turn to watch the light arrive, and snow slides off an eave. "
                       "#japan #onsen #pixelart"}
# the series' light text pair (from himeji_blossom.py, as are the jp_* ramps not marked here), for dusk and night skies
TEXT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # this design's own: blue dusk at the end of March, ink blue (0-1), cobalt (2-4), periwinkle (6), lilac rose at the last light (8-10)
    'jp_bluedusk': pk.make_ramp(['#141C4A', '#22327A', '#3A539A', '#6A80BA', '#A8A8CC', '#E2CACC']),
    # this design's own: old snow under gaslight, deep blue (0-2), evening blue (3-4), lilac rose (5-6), honey (8), cream (10)
    'jp_lampsnow': pk.make_ramp(['#263264', '#40548E', '#6E82B6', '#B496AC', '#F2C080', '#FFEDBC']),
    # this design's own: the glass of a gas lamp, dusk blue when out (0), rose grey (2), amber (4), gaslight (6-10)
    'jp_lampglass': pk.make_ramp(['#3A4A68', '#6C647A', '#B08460', '#EFBE5C', '#FFE294', '#FFF8DC']),
    # this design's own: the stream in its channel, ink teal (0-2), slate blue (4), rose brown (6), gaslight (8-10)
    'jp_channel': pk.make_ramp(['#0C1A34', '#17345A', '#325C80', '#86747E', '#E0A862', '#FFE8A8']),
    # this design's own: the channel's stone, blue shade (0-4) to lamplit (8-10)
    'jp_channelstone': pk.make_ramp(['#161C38', '#2C3658', '#4A5474', '#7E7078', '#BC946C', '#F0D09A']),
    # this design's own: inn timber at dusk, violet black (0-2), brown (4-6), lamplit honey (8-10)
    'jp_dusktimber': pk.make_ramp(['#130F24', '#271E38', '#443146', '#70493F', '#AE7440', '#E8BC78']),
    'jp_cedar': pk.make_ramp(['#122030', '#20383E', '#365242', '#5C7450', '#92A06E', '#CED0A4']),
    'jp_snow': pk.make_ramp(['#4A5C86', '#7C90B2', '#ACBCD0', '#D2DAE0', '#EEEBE6', '#FFFCF4']),
    'jp_plaster': pk.make_ramp(['#4C5078', '#7A7CA2', '#A8A4BE', '#D4C8CC', '#F5E7D6', '#FFF9EA']),
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    'jp_paper': pk.make_ramp(['#4C2C46', '#8E4E4C', '#D0884E', '#F8BC66', '#FFE2A2', '#FFF8E2']),
    'jp_gaslamp': pk.make_ramp(['#3A2A48', '#7C5244', '#C48C3E', '#F2C85A', '#FFEA9E', '#FFFBE6']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_redrail': pk.make_ramp(['#2E0F26', '#5E1C2C', '#962E30', '#C4543E', '#E48E68', '#FACAA4']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('jp_bluedusk', 'jp_lampsnow', 'jp_channel', 'jp_snow', 'jp_steam')   # quarter steps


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




def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle and whether it is inside (below 1)."""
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
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version

# cx, cy: the point the street runs to, on the eye's own level; deck: the row of the near bridge's ends; sky: (row, step) stops on jp_bluedusk; ridge: the closing hill's crest as (x, row) points
PLAN = {True: dict(cx=36, cy=24, deck=52, sky=[(0, 1.4), (8, 3.0), (18, 5.6), (24, 6.6)], ridge=[(18, 15), (26, 11.6), (31, 9.6), (36, 11), (41, 13.4), (47, 12.4), (54, 15)],
                   stars=[(27, 2, 7.6), (45, 5, 6.4)],
                   cedars=[(26, 17, 6), (28, 18, 5), (30, 20, 8), (32, 21, 6), (40, 21, 6), (42, 19, 7), (45, 17, 5)]),
        False: dict(cx=36, cy=36, deck=61, sky=[(0, 1.2), (12, 2.4), (25, 4.2), (34, 6.0)], ridge=[(8, 30), (18, 28.6), (27, 27), (33, 28.4), (40, 30), (47, 29), (58, 31)],
                    stars=[(57, 3, 7.0), (61, 11, 6.0)],
                    cedars=[(29, 34, 5), (31, 35, 6), (34, 36, 5), (41, 36, 5), (43, 35, 4)])}
EYE, EDGE, BED = 3.4, 2.9, -1.5            # metres: the eye above the banks, half the stream's width, the water below the banks


def scale(art, x, off):
    """Pixels a metre at column x for what stands `off` metres to the side of the stream's middle."""
    return np.abs(x - PLAN[art]['cx']) / off


def row(art, s, up):
    """The row of a height `up` metres above the banks, where a metre is s pixels."""
    return PLAN[art]['cy'] - s * (up - EYE)


# ---- the inns

# Each inn: first and last column, metres from the stream's middle, height of its eave, what its walls are, and a string for each floor from the top down, one letter a column.
# W bright window, w warm, m dim, d dark pane, | upright, . boards, p plaster, D doorway
INNS = {
    True: [(28, 32, 8.6, 9.6, 'b', ['p|m.p', '.w|d.', '.|W|.']),
           (17, 27, 8.8, 8.2, 'p', ['p|dd|pp|w|p', '|ww|mm|.d|.', 'pp|WW|.DD|.']),
           (0, 16, 9.0, 10.8, 'b', ['pp|ddd|pp|www|pp', '.|www|mm|.|dd|..', 'pp|dd|WWW|pp|w|p', '...|WWW|WW|.DD|.']),
           (39, 43, 8.6, 8.8, 'p', ['p|w|.', '.d|m|', '.|W|.']),
           (44, 51, 8.8, 10.4, 'b', ['p|m|pp|', '.|ww|d|', 'p|d|WW|', '.WW|DD|.']),
           (52, 63, 9.0, 9.4, 'p', ['p|dd|pp|WW|p', '.|WW|m|.|ww|', '.|DD|.WWW|pp'])],
    False: [(27, 32, 8.6, 8.4, 'b', ['p|m|p.', '.|W|d.']),
            (18, 26, 10.0, 7.0, 'p', ['pp|dd|pp|', '.|WW|.w|.']),
            (9, 17, 11.0, 6.4, 'b', ['p|ww|pp|d', '.WW|.DD|.']),
            (0, 8, 9.0, 10.8, 'b', ['pp|ddd|pp', '|ww|.mm|.', 'p|WWW|pp|', '.|WW|.DD|']),
            (39, 44, 8.6, 8.0, 'p', ['p|w|p.', '.d|W|.']),
            (45, 54, 10.6, 6.6, 'b', ['pp|dd|p|m|', '.|W|.DD|w|']),
            (55, 63, 9.2, 9.6, 'p', ['p|w|ppp|d', '.|mm|.|WW', '.|DD|WW|p'])]}
LIT = dict(W=('jp_gaslamp', 6.6), w=('jp_paper', 4.6), m=('jp_paper', 2.6), D=('jp_paper', 3.6))


def inns(T, art):
    for x0, x1, off, high, kind, floors in INNS[art]:
        n = len(floors)
        for x in range(x0, x1 + 1):
            s = float(scale(art, x, off))
            foot, top = row(art, s, 0.0), row(art, s, high)
            edge = [int(round(top + (foot - top) * i / n)) for i in range(n + 1)]
            for i, cols in enumerate(floors):
                c = cols[min(x - x0, len(cols) - 1)]
                a, b = edge[i], edge[i + 1]
                h = b - a
                rail = 0 if i == n - 1 or h < 5 else 2 if h < 8 else 3
                for y in range(a, b):
                    j = y - a
                    pane = j >= (1 if h < 7 else 2) and j < h - rail
                    if c == 'p':
                        T.dot(x, y, 'jp_plaster', (2.5 if kind == 'p' else 2.1) - 0.8 * (j == 0) - 0.5 * (j == 1 and h > 4))
                    elif c == '|':
                        T.dot(x, y, 'jp_dusktimber', 2.2)
                    elif c == '.':
                        T.dot(x, y, 'jp_dusktimber', 3.2 - 1.0 * (j == 0))
                    elif c == 'd':
                        T.dot(x, y, 'jp_bluedusk', 1.4 if pane else 0.4)
                    elif c in LIT:
                        T.dot(x, y, LIT[c][0] if pane else 'jp_dusktimber', LIT[c][1] - 0.5 * (j == h - rail - 1) if pane else 2.4)
                    if rail and j >= h - rail:                       # the balcony: a pale rail over dark boards, along the whole floor
                        T.dot(x, y, 'jp_dusktimber', 4.6 if j == h - rail else 2.6 - 0.8 * (x % 2))
            # the snow on the eave between the two lowest floors, and the roof with its deep eave
            y = edge[n - 1]
            T.dot(x, y, 'jp_dusktimber', 1.0)
            clear = min(abs(x - q) for q, _ in LAMPS[art]) > 2               # no snow line behind a lamp's post, or the two make a cross
            if clear:
                T.dot(x, y - 1, 'jp_lampsnow', 4.2)
            if s > 2.4 and clear:
                T.dot(x, y - 2, 'jp_lampsnow', 3.4)
            t = edge[0]
            thick = max(1, int(round(0.75 * s)))
            T.dot(x, t, 'jp_dusktimber', 0.6)
            if s > 1.7:
                T.dot(x, t + 1, 'jp_dusktimber', 1.4)
            for j in range(1, thick + 1):
                T.dot(x, t - j, 'jp_lampsnow', 4.4 - 0.5 * (j - 1) + (0.5 if j == 1 else 0) - 0.5 * (_hash(x // 3, x0, 4) > 0.6))


# ---- the hill, the banks and the stream

def hill(T, art):
    """The hill that closes the valley: old snow in the dusk, darker than the sky, with cedars in groups along its shoulders."""
    P = PLAN[art]
    crest = curve(P['ridge'], XX) + 0.8 * (vn(XX / 2.2, 0 * XX, 1.0, 3) - 0.5)
    on = (YY >= crest) & (YY <= P['cy'] + 4)
    T.put(on, 'jp_lampsnow', whole(1.1 + 1.1 * (vn((XX - 1.2 * YY) / 3.0, YY / 2.6, 1.0, 7) - 0.4) + 0.05 * (YY - crest), 4))
    T.lift((YY == np.ceil(crest)) & on, 1.0)
    for x, y, h in P['cedars']:
        for j in range(h):
            for q in range(-(j // 3), (j + 1) // 3 + 1):
                T.dot(x + q, y - h + 1 + j, 'jp_cedar', 1.6 + 0.8 * (q > 0) - 0.5 * (j % 2))


def ground(art):
    """Where the snow of the banks lies, the channel's walls and the water, as masks, with the size of a metre on each."""
    P = PLAN[art]
    d, dx = YY - P['cy'], np.abs(XX - P['cx'])
    s = np.maximum(d, 0.2) / EYE
    snow = (d > 0) & (dx > EDGE * s) & (dx < 11.5 * s)
    wet = (d > 0) & (dx <= EDGE * np.maximum(d, 0.2) / (EYE - BED))
    wall = (d > 0) & ~snow & ~wet & (dx <= EDGE * s)
    return snow, wall, wet, s


# the lamps, from the far end of the street to the near one: column, and the order in which each comes on
LAMPS = {True: [(32, 0), (41, 1), (29, 2), (46, 3), (18, 4), (61, 5)], False: [(32, 0), (41, 1), (28, 2), (47, 3), (18, 4), (61, 5)]}


def level(p, i):
    """How bright lamp i burns at pose p: they dim one after another as slowly as they come on again."""
    down = 10.0 + 0.7 * i
    up = 18.6 + 1.3 * i
    if p < down or p >= up + 5.5:
        return 1.0
    if p < up:
        return float(1 - ease((p - down) / 5.0))
    return float(ease((p - up) / 5.5))


def lampfoot(art, x):
    s = float(scale(art, x, 3.5))
    return s, int(round(row(art, s, 0.0))), int(round(row(art, s, 3.6)))


def light(art, p):
    """The lamplight on the ground at each pixel, 0 to about 1."""
    out = np.zeros((N, N))
    for x, i in LAMPS[art]:
        s, foot, _ = lampfoot(art, x)
        out += (0.55 if i == 4 else 1.0) * level(p, i) * np.exp(-((XX - x) / (1.7 * s + 0.8)) ** 2 - ((YY - foot) / (0.85 * s + 0.6)) ** 2)
    return np.clip(np.round(out * 10) / 10, 0, 1.1)


def banks(T, art, p):
    P = PLAN[art]
    snow, wall, wet, s = ground(art)
    g = light(art, p)
    far = np.clip((YY - P['cy']) / 26.0, 0, 1)
    side = np.where(XX < P['cx'], 1, -1)
    drift = vn((XX - side * 0.9 * YY) / 4.0, YY / 2.2, 1.0, 21)
    trod = np.abs(np.abs(XX - P['cx']) / s - 5.6 - 0.8 * np.sin(YY / 2.0)) < 0.7           # a path trodden along each bank
    T.put(snow, 'jp_lampsnow', whole(3.9 - 0.3 * far + 0.9 * (drift - 0.5) - 0.7 * trod + 4.0 * g, 4))
    # the stone channel: big courses, snow along its lip
    m = np.abs(XX - P['cx']) / EDGE
    deep = (YY - P['cy']) / np.maximum(m, 0.1) - EYE
    course = np.floor(deep / 0.5)
    z = 40.0 / np.maximum(m, 0.1)
    block = np.floor(z / 1.7 + 0.5 * course)
    T.put(wall, 'jp_channelstone', whole(3.0 + 1.4 * _hash(block, course, 5) + 0.6 * side - 0.7 * deep + 3.0 * g, 2))
    T.lift(wall & (np.abs(z / 1.7 + 0.5 * course - block) < 0.1), -1.0)
    T.put(wall & shifted(snow, 0, 1), 'jp_lampsnow', whole(5.0 + 3.4 * g, 4))


def stream(T, art, p):
    """Dark quick water: level strokes that keep their places, brighter under each lamp, with a white thread where it breaks on a stone."""
    P = PLAN[art]
    _, _, wet, s = ground(art)
    d = YY - P['cy']
    t = np.clip(d / 28.0, 0, 1)
    r = vn(XX / (1.4 + 3.4 * t) + 3.0 * _hash(YY, 0 * YY, 11), YY * 1.0, 1.0, 12)
    slow = np.round(2 * np.sin(2 * np.pi * (2 * p / BEATS - 0.13 * YY + r))) / 2
    st = 2.9 + 1.5 * (r - 0.5) + 0.7 * (1 - t) + 0.3 * slow
    for x, i in LAMPS[art]:
        sc, foot, _ = lampfoot(art, x)
        at = P['cx'] + (x - P['cx']) * 0.55
        k = np.exp(-(np.abs(XX - at - 1.6 * (_hash(YY, 0 * YY, 13 + i) - 0.5)) / (0.34 * sc + 0.7)) ** 2) * (YY > foot - 0.4 * sc - 1) * np.exp(-np.maximum(YY - foot - 1.5 * sc, 0) / (1.4 * sc))
        k *= np.where(_hash(YY, 0 * YY, 30 + i) < 0.3, 0.35, 1.0)
        st += 4.6 * k * np.round(level(p, i) * 10) / 10
    T.put(wet, 'jp_channel', whole(np.clip(st, 0.8, 8.6), 4))


# ---- the bridges

def bridge(T, art, s, half):
    """The far bridge: an arched beam with its rail and evenly spaced posts, snow along the rail."""
    cx = PLAN[art]['cx']
    w = int(round(half * s))
    for x in range(cx - w, cx + w + 1):
        u = (x - cx) / w
        y = int(round(row(art, s, 0.25 + 0.5 * (1 - u * u))))
        h = max(2, int(round(1.0 * s)))
        T.dot(x, y, 'jp_redrail', 3.2)
        T.dot(x, y + 1, 'jp_redrail', 1.8)
        T.dot(x, y - h, 'jp_redrail', 5.4)
        if (x - cx) % 4 == 0:
            for j in range(1, h):
                T.dot(x, y - j, 'jp_redrail', 4.0)
        if vn(x / 3.0, 0.0, 1.0, 41) > 0.45:
            T.dot(x, y - h - 1, 'jp_lampsnow', 4.6)


HALF, RISE = 27, 4.0


def deckrow(art, x):
    u = (x - PLAN[art]['cx']) / HALF
    return PLAN[art]['deck'] - RISE * (1 - np.clip(u * u, 0, 1.4))


def near_bridge(T, art, p, front):
    """The bridge the friends stand on: its deck and far rail behind them, then (`front`) its near rail and beam."""
    cx = PLAN[art]['cx']
    glow = np.round(level(p, 5) * 5) / 5
    for x in range(0, N):
        u = (x - cx) / HALF
        y = int(round(float(deckrow(art, x))))
        warm = glow * float(np.exp(-((x - 60) / 12.0) ** 2))
        if not front:
            if abs(u) <= 1:
                for j in range(-3, 3):                                   # the planks, swept, with old snow along the far side
                    T.dot(x, y + j, 'jp_lampsnow' if j == -3 else 'jp_dusktimber', 4.4 if j == -3 else 5.4 - 0.9 * (x % 4 == 0) + 1.4 * warm)
            continue
        if abs(u) > 1.0:
            continue
        T.dot(x, y + 3, 'jp_redrail', 5.0 + 1.4 * warm)                  # the beam
        T.dot(x, y + 4, 'jp_redrail', 3.0 + warm)
        T.dot(x, y + 5, 'jp_redrail', 1.6)
        post = (x - cx) % 9 == 0
        T.dot(x, y - 3, 'jp_redrail', 5.8 + 1.4 * warm)
        T.dot(x, y - 2, 'jp_redrail', 3.6 + warm)
        if post:
            for j in range(-3, 4):
                T.dot(x, y + j, 'jp_redrail', 4.4 + warm)
                T.dot(x + 1, y + j, 'jp_redrail', 2.6 + warm)
        if vn(x / 4.0, 0.0, 1.0, 44) > 0.5 and not 40 <= x <= 50:
            T.dot(x, y - 4, 'jp_lampsnow', 5.0 + 2.6 * warm)


# ---- lamps, steam, snow

def lamps(T, art, p, near):
    for x, i in LAMPS[art]:
        s, foot, neck = lampfoot(art, x)
        if (i >= 4) != near:
            continue
        g = np.round(level(p, i) * 10) / 10
        for y in range(neck, foot + 1):
            T.dot(x, y, 'jp_steel', 1.0)
        a, b, c = 0.4 + 7.0 * g, 1.0 + 8.4 * g, 0.4 + 7.8 * g
        ink = dict(k=('jp_steel', 0.8), a=('jp_lampglass', a), b=('jp_lampglass', b), c=('jp_lampglass', c), s=('jp_lampsnow', 4.4 + 2.0 * g))
        if s > 4:
            T.sprite(['.ss.', 'kkkk', 'abba', 'abba', 'acca', '.kk.'], x - 1, neck, ink)
            for y in range(neck, foot + 1):
                T.dot(x + 1, y, 'jp_steel', 2.2)
        elif s > 1.6:
            T.sprite(['kk', 'bb', 'aa'], x, neck, ink)
        else:
            T.sprite(['kk', 'ab', 'ba'], x, neck + 1, ink)


def halo(im, art, p):
    """The soft round glow about each lamp: the air takes the colour of the gaslight, in small fixed steps."""
    a = np.zeros((N, N))
    for x, i in LAMPS[art]:
        s, _, neck = lampfoot(art, x)
        cx, cy = x + 0.5 * (s > 1.6), neck - (2.5 if s > 4 else 1)
        r = np.hypot(XX - cx, YY - cy) / (1.15 * s + 2.2)
        a += 0.62 * level(p, i) * np.clip(1 - r, 0, 1) ** 1.5
    a = np.round(np.clip(a, 0, 0.7) * 14) / 14
    if not art:
        a[(YY < 28) & (XX >= 10) & (XX <= 54)] = 0
    im += (np.array(rgb('#FFC468'), float) - im) * a[..., None]


# where the steam rises: column, row above the horizon's row, half width, how high
WISPS = {True: [(27, 9, 2.4, 13), (44, 8, 2.2, 14), (33, 5, 1.8, 9)], False: [(27, 9, 2.4, 10), (45, 8, 2.2, 10), (33, 5, 1.8, 7)]}


def steam(im, art, p):
    P = PLAN[art]
    a = np.zeros((N, N))
    thick = 1.0 + 0.5 * swell(p, 9, 15, 19, 26)
    for i, (x, down, half, tall) in enumerate(WISPS[art]):
        up = P['cy'] + down - YY
        n = pvn((YY + 12 * p / BEATS) / 4.0, (XX + 0.6 * up) / 3.0, 3, 50 + i)
        mid = x + 0.22 * up + 1.2 * np.sin(up / 3.2 + 2 * np.pi * p / BEATS + i)
        a += np.exp(-((XX - mid) / (half + 0.22 * np.clip(up, 0, 14))) ** 2) * (0.1 + 1.1 * n) * np.clip((up + 1) / 2.0, 0, 1) * np.clip((tall - up) / (0.6 * tall), 0, 1) * 0.72 * thick
    a = np.round(np.clip(a, 0, 0.75) * 10) / 10
    if not art:
        a[YY < 28] = 0
    im += (colours('jp_steam', np.full((N, N), 4.6)) * np.array([0.86, 0.94, 1.12]) - im) * a[..., None]


# the near eave at the left, over the bridge's end: its row, and how the snow on its edge goes and comes back, pose by pose
def near_eave(T, art, p):
    y = 20 if art else 32
    foot = PLAN[art]['deck'] + 4
    T.put(box(0, y + 1, 2, foot), 'jp_dusktimber', whole(3.4 - 1.8 * (XX == 2), 2))
    T.put(box(0, y + 6, 1, foot - 9), 'jp_paper', 4.0)
    T.put(box(0, y + 11, 1, y + 11), 'jp_dusktimber', 2.4)
    T.put(poly([(0, y + 1), (6, y + 1), (0, y + 4)]), 'jp_dusktimber', 2.0)           # the bracket under the eave
    T.put(box(0, y, 7, y), 'jp_dusktimber', 1.0)
    T.put(box(0, y - 1, 8, y - 1), 'jp_dusktimber', 4.2)
    gone = {4: 4, 5: 4, 6: 4, 7: 4, 8: 4, 9: 4, 10: 4, 11: 3, 12: 3, 13: 3, 14: 3, 15: 2, 16: 2, 17: 2, 18: 2, 19: 1, 20: 1, 21: 1, 22: 1}.get(p, 0)
    sag = 1 if p in (2, 3) else 0
    for x in range(0, 9 + sag - gone):
        h = 4 - (x >= 7 + sag - gone) - (x >= 8 + sag - gone) - (x < 2)
        for j in range(h):
            T.dot(x, y - 2 - j, 'jp_lampsnow', 5.6 - 0.6 * (h - 1 - j))
    if sag:
        T.dot(9, y - 1, 'jp_lampsnow', 4.8)


def slide(T, art, p):
    """The lump that slides off, breaks on a shoulder with a soft puff and trickles down."""
    y = 20 if art else 32
    fall = {4: y - 2, 5: y + 2, 6: y + 7}
    if p in fall:
        T.sprite(['..ss..', '.sssst', 'ssssst', 'ssstt.', '.stt..'], 7, fall[p] + 4, dict(s=('jp_snow', 5.2), t=('jp_snow', 2.8)))
        for x, d in ((8, -2), (11, -3)) if p > 4 else ():
            T.dot(x, fall[p] + d, 'jp_snow', 3.6)


def puff(im, art, p):
    if 7 <= p <= 10:
        t = p - 7
        q = (YY - (PLAN[art]['deck'] - 10 + 0.6 * t)) / (2.4 + 0.5 * t)
        r = np.hypot((XX - 10) / (3.6 + 1.0 * t), q) + 0.5 * (vn(XX, YY, 1.6, 60 + t) - 0.5)
        a = np.round(np.clip(1.25 - r, 0, 0.9) * [0.95, 0.7, 0.42, 0.2][t] * 8) / 8
        im += (colours('jp_snow', np.full((N, N), 4.4)) - im) * np.clip(a, 0, 1)[..., None]


# ---- the people

HEADS = {
    # deep brown skin, short black twists
    'a': {'on': ['..hihihi..', '.hhhhhhih.', '.hhhhhlll.', '.hhhhsles.', '..hhEsslln', '..hSssslm.', '...Ssslll.'],
          'away': ['..hihihi..', '.hhihhhhh.', '.hhhhhhhh.', '.hhhhhEhs.', '..hhhhEsl.', '..hhhSssl.', '...SSSss..'],
          'glad': ['..hihihi..', '.hhhhhhih.', '.hhhhhlll.', '.hhhhsles.', '..hhEsslln', '...SssmMs.', '...Ssslll.']},
    # fair skin, silver hair to the collar
    'b': {'on': ['...hhihh..', '..hhihhhh.', '.Hhhhhsss.', '.Hhhhsses.', '.HhhEssssn', '.HhhSsssm.', '.HhhSssss.'],
          'away': ['...hhihh..', '..hhihhhh.', '.Hhhhhhhh.', '.Hhihhhhs.', '.Hhhhhhss.', '.Hhhhhsss.', '.HhhhhSs..'],
          'glad': ['...hhihh..', '..hhihhhh.', '.Hhhhhsss.', '.Hhhhsses.', '.HhhEssssn', '.HhhSsmMs.', '.HhhSssss.']},
    # tan skin, a knitted hat
    'c': {'on': ['...uuuuu..', '..uuuuuuu.', '..vvvvvvv.', '..hhhsses.', '..hhEssssn', '...Sssssm.', '...Ssssss.'],
          'down': ['..........', '...uuuuu..', '..uuuuuuu.', '..uvvvvvv.', '..hhhsses.', '..hhEssssn', '...Ssssm..'],
          'glad': ['...uuuuu..', '..uuuuuuu.', '..vvvvvvv.', '..hhhsses.', '..hhEssssn', '...SssmMs.', '...Ssssss.']},
}
COAT = ['...ffff...',
        '..cffffc..',
        '.Ccccccc..',
        '.Cccccccl.',
        '.Cccccccl.',
        '.Cccccccl.',
        '.Cccccccl.',
        '.Cccccccl.',
        '..dddddd..',
        '..dd.ddd..',
        '..kk..kkk.']
INK = {
    'a': dict(h=('jp_hair', 0.6), i=('jp_hair', 3.0), l=('jp_skin', 3.8), s=('jp_skin', 3.1), S=('jp_skin', 2.1), E=('jp_skin', 3.7), n=('jp_skin', 4.3), e=('jp_hair', 0.0), m=('jp_skin', 2.4), M=('jp_skin', 1.2),
              c=('jp_cloth_teal', 4.4), C=('jp_cloth_teal', 3.0), L=('jp_cloth_teal', 5.4), f=('jp_cloth_yellow', 5.6), d=('jp_denim', 2.4), k=('jp_dusktimber', 5.4)),
    'b': dict(h=('jp_hair', 9.0), i=('jp_hair', 10.0), H=('jp_hair', 7.8), s=('jp_skin', 7.8), S=('jp_skin', 6.0), E=('jp_skin', 6.4), n=('jp_skin', 8.2), e=('jp_hair', 0.0), m=('jp_skin', 5.0), M=('jp_skin', 4.2),
              c=('jp_cloth_red', 5.2), C=('jp_cloth_red', 3.8), L=('jp_cloth_red', 6.4), f=('jp_cloth_white', 6.4), d=('jp_cloth_plum', 2.2), k=('jp_hair', 3.6)),
    'c': dict(u=('jp_cloth_plum', 5.0), v=('jp_cloth_plum', 3.4), h=('jp_hair', 0.8), s=('jp_skin', 6.2), S=('jp_skin', 4.8), E=('jp_skin', 5.2), n=('jp_skin', 6.8), e=('jp_hair', 0.0), m=('jp_skin', 4.0), M=('jp_skin', 3.2),
              c=('jp_cloth_yellow', 4.0), C=('jp_cloth_yellow', 2.8), L=('jp_cloth_yellow', 5.4), f=('jp_cloth_green', 4.0), d=('jp_denim', 1.8), k=('jp_steel', 2.0)),
}


BONE = 3.4                                                                    # half an arm: 6.8 px from the shoulder over the elbow to the hand, for everybody and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b, below and behind the line between them for somebody who faces `side` (1 right, -1 left); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin):
    """An arm from shoulder a over its elbow to hand b, two pixels thick, the hand in skin at its end."""
    pts = [a, elbow(a, b, side), b]
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:                                                  # the second pixel lies beside a hanging part and under a level one
        T.dot(round(x) + steep, round(y) + (not steep), ramp, step - 1.0)
    for x, y, _ in path:
        T.dot(round(x), round(y), ramp, step)
    for dx, dy, s in ((0, 0, 0.6), (1, 0, 0.6), (0, 1, 0), (1, 1, 0)):
        T.dot(b[0] + dx, b[1] + dy, 'jp_skin', skin + s)


def person(T, who, look, x, foot, flip, p, turn=False):
    """One figure, its boots on row `foot`; the coat's side toward the lamps takes a lit edge as the near lamp comes on."""
    ink = dict(INK[who])
    ramp, st = ink['c']
    ink['l'] = ink['l'] if 'l' in ink else ink['L']
    body = dict(ink)
    body['l'] = (ramp, st + 1.6 * (np.round(level(p, 5) * 4) / 4))
    T.sprite(COAT, x, foot, body, flip=flip)
    T.sprite(HEADS[who][look], x, foot - len(COAT) + 1, ink, flip=flip if not turn else not flip)


def friends(T, art, p):
    a, b = int(round(float(deckrow(art, 13)))), int(round(float(deckrow(art, 25))))
    # the one under the eave: snow lands on his back, he turns round to look up at the eave, laughs, and turns to the street again
    round_ = 8 <= p <= 13
    look = 'glad' if 9 <= p <= 14 else 'away' if 16 <= p <= 24 else 'on'
    person(T, 'a', look, 8, a, round_, p)
    if round_:
        limb(T, (12.4, a - 8), (9, a - 6), -1, 'jp_cloth_teal', 5.0, 3.0)
    else:
        limb(T, (13.6, a - 8), (17, a - 6), 1, 'jp_cloth_teal', 5.0, 3.0)
    for x, y, s in {7: [(9, 9, 4.6), (10, 9, 5.4), (11, 9, 5.0), (10, 8, 4.0), (9, 8, 3.6)], 8: SNOWY, 9: SNOWY, 10: SNOWY, 11: SNOWY[:4], 12: SNOWY[:2]}.get(p, []):
        T.dot(x, a - y, 'jp_snow', s)
    # the friend beside: turns, laughs, brushes the snow off his back, turns to the street again
    left = 9 <= p <= 14
    person(T, 'b', 'glad' if 10 <= p <= 15 else 'away' if 17 <= p <= 25 else 'on', 20, b, left, p)
    if 10 <= p <= 12:
        limb(T, (22.4, b - 8), {10: (18, a - 9), 11: (17, a - 7), 12: (18, a - 6)}[p], -1, 'jp_cloth_red', 6.2, 7.0)
        for x, y in {11: [(18, 4)], 12: [(16, 4), (19, 3)]}.get(p, []):
            T.dot(x, a - y, 'jp_snow', 4.6)
    elif left:
        limb(T, (22.4, b - 8), (19, b - 6), -1, 'jp_cloth_red', 6.2, 7.0)
    else:
        limb(T, (25.6, b - 8), (29, b - 6), 1, 'jp_cloth_red', 6.2, 7.0)


SNOWY = [(16, 7, 4.2), (15, 7, 3.6), (16, 8, 5.4), (15, 8, 4.8), (15, 9, 5.8), (14, 9, 5.0)]


def worker(T, art, p):
    """Someone from the inn in a padded jacket clears the bridge: holds a full snow shovel, tips it over the rail into the stream, and dips it again behind the rail."""
    x = 51
    f = int(round(float(deckrow(art, x + 4))))
    person(T, 'c', 'glad' if 9 <= p <= 13 else 'on', x, f, True, p)
    blade = dict(b=('jp_cloth_blue', 5.8), B=('jp_cloth_blue', 4.2), s=('jp_snow', 4.6), t=('jp_snow', 3.0))
    if p in (14, 15, 16):                                              # tipped: the blade hangs, the snow slides off it
        T.sprite(['..bb', '.bb.', 'bb..', 'B...'], 44, f - 5, blade)
        hold = (48, f - 8)
    elif 19 <= p <= 21:                                                # down behind the rail
        T.sprite(['bbbbb', 'bBBBB'], 44, f, blade)
        hold = (48, f - 3)
    else:
        full = p <= 13 or p >= 22
        T.sprite((['.sss..', 'ssstt.'] if full else ['......', '......']) + ['bbbbbb', 'BBBBBB'], 43, f - 5, blade)
        hold = (48, f - 7)
    a, b = hold, (54, f - 8 if hold[1] < f - 3 else f - 7)
    for k in range(7):
        T.dot(a[0] + (b[0] - a[0]) * k / 6, a[1] + (b[1] - a[1]) * k / 6, 'jp_dusktimber', 8.4)
    limb(T, (56, f - 8), (51, round((a[1] + b[1]) / 2)), -1, 'jp_cloth_yellow', 5.4, 6.0)


def tipped(T, art, p):
    """The shovel's snow on its way down to the water, before the bridge."""
    f = int(round(float(deckrow(art, 55))))
    drops = {14: [(43, -2), (44, -2), (43, -1), (44, -1)], 15: [(43, 1), (44, 1), (43, 2), (44, 2), (42, 3)], 16: [(43, 5), (44, 5), (43, 6), (44, 6), (45, 4)], 17: [(43, 9), (44, 9), (42, 10)]}
    for x, y in drops.get(p, []):
        T.dot(x, f + y, 'jp_snow', 4.2 - 0.6 * (x == 44))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'jp_bluedusk', whole(sky_steps(P['sky'], YY), 4))
        for x, y, s in P['stars']:
            T.dot(x, y, 'jp_bluedusk', s)
        hill(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    T = still(art)
    banks(T, art, p)
    stream(T, art, p)
    inns(T, art)
    im = np.zeros((N, N, 3))
    lamps(T, art, p, False)
    bridge(T, art, 2.6, EDGE)
    lamps(T, art, p, True)
    T.lay(im)
    halo(im, art, p)
    steam(im, art, p)
    T = Tones()
    near_bridge(T, art, p, False)
    near_eave(T, art, p)
    friends(T, art, p)
    worker(T, art, p)
    near_bridge(T, art, p, True)
    slide(T, art, p)
    tipped(T, art, p)
    T.lay(im)
    puff(im, art, p)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1828 1245 25A0 1880 2280 5680 1993 7789 8889 1A05 38B3 5EB3 1AFA 2F75 38FA 1D84 1682 2E72 1E80 3E80 6480 1E80 9280 9880 1EE5 2CE4 6E9D 2180 4380 6880 2280 3280 7A80 2480 4880 6D80 26AD 303B 511F 271D 1E43 382D 274F 3A51 3E49 2880 4D80 7280 28D9 3A73 814A 2A74 37DD 5468 2A81 9E7E A07F 2ACA 20DF 3055 2B83 527F 7681 2DF7 23C5 3CE5 2E83 5780 7B80 2F83 379D 6E96 30FB 45CE 8DCE 3282 5C7F 8080 3380 2D80 4880 3480 7280 4880 34CE 409E 5FEB 365A 29A1 3D0A 370E 43DD 5371 3726 5A47 9CF1 3735 461E 7C86 37DD 3503 50C5 3860 AA18 A753 38F2 516E 986E 39A0 47FC 41FC 3A1D 4728 663D 3B71 2DF5 3471 3B7F 4DB1 865A 3C75 5FA7 80F1 3CB7 2EF1 407F 406E 3C3A 58BC 4080 8A80 9B80 4174 2CA7 2E79 418B 36F5 4DEF 4403 4DCD 6CF3 4436 56D0 8E85 4598 3531 4083 45D3 5316 639C 46F4 5180 7EBE 4755 62D4 8149 4925 4D7F 5497 49DE 4454 5E89 4A61 6261 A516 4B2A A6C7 ABC7 4B2B 5466 7366 4C7A 3AD1 3923 4E80 2A80 6A80 4E95 5BB9 7ACD 4ED8 3821 4421 4EF7 5CA8 8B66 4F95 41F6 4FFC 5038 646C 9ABF 5166 C3B3 B688 5280 1980 2A80 5330 64B9 7F6A 5402 5B3D 64F7 5541 4D3A 6252 55A1 4216 41C9 5605 5838 72A6 578C 6BA5 A26E 592A 55C1 5893 5B63 6973 8A39 5B8A 4256 4615 5C3E 6817 7F8E 5D6E 4D10 5387 5D9D 719A A759 5E80 1C80 2C80 6080 8880 BE80 60D1 5806 69EA 6293 76A2 AC68 62C7 6152 7784 639B 6366 65A1 63D6 AE3C B580 653A 43B1 4076 6580 2B80 3D80 6580 737D 9883 666B 6AE7 8017 677B 5FE8 59AE 67AB 4E2C 479C 67CD 54CC 53F1 6880 3680 3080 68BC 7CA3 B117 6B80 3A80 4F80 6C80 2080 2D80 6E84 8266 B64A 6F2A 747C 9910 7080 4080 8680 7081 497E 3F86 7100 64B8 6CD3 7213 6C7A 65D7 7232 6DBD 7C62 7280 4880 6080 734D 7548 8E6A 75A2 58E6 4A8E 75DA 5FB2 5874 76CD 84FB B5FA 76E5 69A1 5B30 7780 4080 3380 7943 7D60 A2B2 795E BD05 C096 7A80 2580 2E80 7BA6 8C3E BC94 7CC2 727E 7D79 7E80 3380 3F80 807C 5474 4099 80A4 72CE 67AD 80B7 885D B41A 817A 60CF 4E5B 8180 4180 5180 8355 8180 9BF6 842A 95D1 C579 8580 4F80 6280 8590 745A 5B7E 8643 8686 A983 8680 4B80 3680 8735 9237 BDC2 8784 73F3 7F79 8880 2A80 2F80 8898 8B44 B0FF 8980 5D80 7380 8CC1 86A4 978E 8D77 9B48 C7F9 8DFC 8C8C A6F4 8E05 6B41 5198 8E80 4E80 4C80 8F5F 5E55 40EA 8FAD 7C08 782D 917C 8CCA B1A8 9221 7E0F 61C8 9480 6380 A380 9540 986C BE46 9540 A32A C21D 9580 5680 3980 95FB A284 CDBE 9680 2E80 3080 968E 8B57 9481 9765 9195 A20C 9780 3B80 4180 9880 4880 5280 9897 562B 6265 9A4C 8F16 AF85 9A80 6280 7480 9AF9 7BFD 975F 9B80 6F80 8580 9B86 7214 5772 9CD5 82A9 76B2 9DDF 5CCB 4D7E A11C 9155 8EF6 A261 AE16 CA50 A26E 91D9 AE1D A280 3880 3480 A38A 96CA 9CD8 A480 6080 3C80 A5B8 9C3F BC0D A831 87FB 7547 A980 8780 9B80 AACC 941B AD54 ABF0 7847 6626 AC00 7F28 8AAB AD59 A5C1 C1A4 AD80 4180 3780 AE80 7380 7B80 AEBB 6C6E 4BAA B0B4 72D8 5600 B10A 90FC 853E B180 6980 6B80 B27B A3EB 9BC3 B2A8 91F9 6072 B380 5F80 5B80 B41B 8E33 7224 B449 96C8 ACFE B480 3080 3680 B625 C422 D43D B680 5580 4B80 B780 8180 3380 B78A 85A6 6A02 B7A8 A5D1 B4AE B880 4A80 3A80 BC0E 9B9F A648 BC2F A109 869A BC80 8680 4E80 BE1D 80C1 5B9A BF30 9501 6C1D C0A2 7BF0 4FA1 C0FD ADC0 AEA7 C450 A097 A1C7 C480 5480 3E80 C4EE CFD1 DAB5 C8BC 8B76 5DDD CAAC 43A4 3C8C CB1E 9BAA 68C4 CB44 A694 9CC7 CC80 6280 4880 CF59 C585 BE8E D071 892B 4F88 D314 ABBB 964A D3B0 BD2E 9B90 D480 7180 5380 D5FE A204 65E3 D801 96C5 6262 D880 9E80 3280 DA2D C024 83EE DB79 AFE6 8E64 DBBB 96DA 54FE DE10 D323 BDA8 DFCF A2D9 70BD E080 A980 3980 E0B5 570E 42EA E0D1 A7B4 627F E25B CBCF A387 E27F B6AD 8BAA E30E C798 9237 E3DF B0D0 6C0B E709 BD10 733E E828 AEE1 7E79 EC80 7680 5A80 EC80 E680 E080 ED53 C4A8 7F52 EDE3 BAF3 89E8 F1DB DE59 B6D3 F280 BF80 4780 F30F C6AF 5C09 F360 CE5A 84F0 F5F7 D021 6B72 F880 C680 9A80 FDE3 D127 7AC7 FF64 D895 928E FF80 E7F2 B2C9'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gaslight')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_bluedusk', i / 10))) for t in TEXT for i in range(0, 43)) >= 4.55
    skies = {'blue dusk': [(y, pk.shade('jp_bluedusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
