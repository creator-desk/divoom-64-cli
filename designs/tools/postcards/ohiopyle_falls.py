"""ohiopyle-falls: Ohiopyle Falls on the Youghiogheny in snow, with a kayak that waits for spring and two river otters who use it as a slide; Pennsylvania, on a 64x64 LED panel.

The picture. A bright grey noon after snow. The river comes in over its ledge across nearly the whole panel, brown-green and smooth where it bends over the lip, white from where it strikes the first shelf. The lip is broken: every chute starts at its own row, a block of sandstone stands clear in the middle, curtains of ice hang at both ends. Behind it lie a snowy bank, hemlocks and bare grey-violet woods. The pool carries its foam away to the left. On the near bank a red kayak lies on its side, half drifted over, its stern up on a snowed-over rock.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). An otter stands on the kayak, looks down the slope and cannot make up its mind. The one behind it has waited long enough and gives it a push with its nose. Down it goes on its belly, over the bow and into the pool. The pusher steps up to the edge, very pleased with itself, looks down, and cannot make up its mind either. Meanwhile the first one swims round behind the boat, climbs out on the ice, shakes itself and gets in line.

How the loop closes. Both otters walk one round of 64 poses, half a round apart (`track`). After 32 poses each stands exactly where the other one stood, in the same pose, and the next one to be pushed is the one that pushed. Nothing is hidden: the whole way round is in view. The polished track along the boat and the footprints are there from the first frame. White water falls 32 rows a loop, four rounds of its pattern; the pool drifts 32 or 64 columns, whole rounds as well.

The face. Clock and date stand on plain pale cloud with the dark text pair; the falls lie lower and flatter, boat and otters keep their size three rows further down, and nothing changes between columns 10 and 54 above row 28. The small rock in the falls is left out there.

Sizes. Boat and otters: 14 pixels a metre. The boat is 40 columns, 2.8 m; an otter 21 columns with its tail, 1.45 m. The falls: 13 to 20 rows in the art and 9 to 14 on the face for 6 m.

Facts, from written sources (the water trail guide of the Pennsylvania Fish and Boat Commission, the Pennsylvania Game Commission's page on river otters, and a study of sliding in river otters watched on the Youghiogheny): the falls are about 20 feet high and 150 feet wide, over Pottsville sandstone; an otter is 30 to 40 inches long and its tail 12 to 15 more; on snow otters take a few running steps and slide on their bellies, two to five metres at a time. Otters were brought back to this river in the 1990s.

Where it departs from them. We see about 28 of the 46 m of the falls, and the strip of river above the lip as if from a little higher than the rest. The otters are a tenth too long, and the far part of the swim is drawn larger than its distance allows, so that a head can be read. Boat, bank and rocks are invented; the boat has no name or mark.

New here: the ramps pa_brownfall, pa_peatpool, pa_wetledge, pa_boatred and pa_otter; `chutes`, `river`, `falls`, `crags`, `curtains`, `pool`, `kayak`, `drift`, `track`, `otter` and `splash`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ohiopyle-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Ohiopyle Falls", "category": "nature",
        "description": "Ohiopyle Falls on the Youghiogheny pours brown and white over its broken ledge between snowy banks. A kayak waits in the snow for spring, and two otters have found a use for it. "
                       "#pennsylvania #otter #pixelart"}
# the series' dark text pair: a pale winter sky
TEXT = ('#0A1844', '#4A0C28')


pk.register_ramps({
    # ---- from the opener, unchanged
    'pa_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    # ---- new here
    'pa_brownfall': pk.make_ramp(['#262A24', '#4E5038', '#838466', '#B9C1B4', '#DCE5E4', '#FAFBF6']),     # falling water: peat brown green (0-4), thinning (5-6), white (8-10)
    'pa_peatpool': pk.make_ramp(['#0F1A20', '#1F3132', '#3F534C', '#73837A', '#B0BBB2', '#F0F2EA']),     # the pool under the falls: peat dark (0-3), the grey sky on it (4-6), foam (8-10)
    'pa_wetledge': pk.make_ramp(['#1A1822', '#383036', '#64544C', '#947E68', '#C2AC8C', '#ECDCBE']),     # wet sandstone, buff and rust
    'pa_boatred': pk.make_ramp(['#3A0E26', '#7A1A2C', '#C22C30', '#EC5236', '#FF9468', '#FFDCBC']),      # the kayak's hull
    'pa_otter': pk.make_ramp(['#120C16', '#2E1C20', '#54362A', '#85593C', '#C09A74', '#F0E0C4']),        # a river otter: wet dark (1-2), brown (3-5), lit (6), throat (8-9)
})
FINE = ('pa_overcast', 'pa_ice', 'pa_snow', 'pa_foam', 'pa_brownfall', 'pa_peatpool')   # quarter steps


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


# ---- the plan of each version: one level camera on the near bank, the eye about 2.4 m over the pool, lower than the lip

# sky: (row, step); crest, snow, lip, base: (column, row) lines of the far hill, the snowy bank behind the river, the lip and the foot of the falls; shore: the edge of the near snow; low: rows the kayak and the otters lie lower
PLAN = {
    True: dict(sky=[(0, 3.6), (8, 5.4), (14, 6.6)],
               crest=[(0, 1), (9, 3), (20, 8), (30, 12), (36, 12.6), (44, 10), (55, 5), (64, 2)],
               lip=[(0, 20.4), (6, 20), (13, 20.6), (18, 19.2), (23, 18.8), (27, 20), (34, 19.4), (39, 18), (45, 17.6), (49, 18.8), (55, 17.2), (64, 16.4)],
               base=[(0, 32), (12, 32.6), (30, 33.4), (46, 35), (64, 37)], up=2.6, low=0),
    False: dict(sky=[(0, 2.5), (16, 3.0), (25, 3.8), (31, 5.6)],
                crest=[(0, 18), (5, 20), (10, 24.4), (20, 25.6), (30, 26.2), (36, 26.6), (44, 25), (54, 22.6), (59, 20), (64, 18)],
                lip=[(0, 31.8), (6, 31.4), (13, 32), (18, 30.8), (23, 30.4), (27, 31.6), (34, 31), (39, 30.2), (45, 29.8), (49, 30.6), (55, 29.4), (64, 29)],
                base=[(0, 40), (12, 40.4), (30, 41), (46, 42), (64, 43.4)], up=1.4, low=3),
}
# where the water comes over: (first column, last column, rows its lip lies under the line, where it strikes a shelf on the way as a share of the drop, rows its foot lies nearer to us)
CHUTES = [(8.0, 13.0, 1.6, 0.50, 0.0), (13.0, 24.0, 0.0, 0.28, 0.6), (24.0, 32.0, 2.0, 0.55, 0.4), (32.0, 39.0, 0.3, 0.30, 1.4), (39.0, 46.0, 1.3, 0.60, 0.8), (46.0, 50.6, 2.4, 0.45, 0.0), (50.6, 57.6, 0.2, 0.30, 0.8)]
# bare ledge that stands clear in the falls, as corners (column, share of the drop)
CRAGS = [[(16.6, 1.1), (17.0, 0.66), (18.4, 0.60), (18.8, 0.36), (20.4, 0.32), (20.8, 0.22), (24.6, 0.20), (25.4, 0.30), (25.6, 0.56), (28.4, 0.62), (28.8, 0.76), (31.4, 0.80), (32.0, 1.1)],
         [(35.6, 1.1), (36.0, 0.84), (37.0, 0.70), (39.4, 0.66), (40.0, 0.80), (41.6, 0.86), (42.0, 1.1)]]


def sky(T, art):
    n = 0.8 * (vn(XX / 19.0, YY / 3.4, 1.0, 71) - 0.5) * (1.0 if art else np.clip((YY - 22) / 6, 0.3, 1))
    T.put(YY < N, 'pa_overcast', whole(sky_steps(PLAN[art]['sky'], YY) + n, 4))


def hemlock(T, x, foot, tall, wide, seed, up=0.0):
    """A hemlock, narrow and lopsided, its drooping boughs with cushions of snow."""
    for j in range(tall):
        y = foot - j
        w = wide * (1 - j / tall) ** 0.8 * (0.72 + 0.5 * float(_hash(j // 2, seed, 1))) + 0.3
        lean = 0.8 * (float(_hash(j // 3, seed, 2)) - 0.5)
        for i in range(int(np.floor(x + lean - w)), int(np.ceil(x + lean + w)) + 1):
            if abs(i - x - lean) <= w:
                side = (i - x - lean) / max(w, 0.6)
                T.dot(i, y, 'pa_hemlock', 3.0 + up - 1.2 * side + 0.8 * (float(_hash(i, y, seed)) - 0.5))
        if j % 3 == seed % 3 and w > 1.0:                                   # snow along a bough, on one side and then the other
            s = -1 if (j // 3 + seed) % 2 else 1
            for k in range(max(2, int(w))):
                T.dot(np.floor(x + lean) + s * k, y, 'pa_snow', 4.4 - 0.5 * k)


def woods(T, art):
    """The far hill: bare woods in soft masses over snow, darker hemlocks low down, then the snowy bank behind the river."""
    P = PLAN[art]
    crest = curve(P['crest'], XX) + 1.6 * (vn(XX, 0 * XX, 2.3, 3) - 0.5)
    lip = curve(P['lip'], XX)
    on = (YY >= crest) & (YY < lip + 2)
    d = (YY - crest) / np.maximum(lip - crest, 1)
    mass = vn(XX + 0.6 * YY, YY * 0.8, 6.0, 11)
    st = 5.3 - 1.4 * d + 2.2 * (mass - 0.5) + 0.9 * (_hash(XX, np.floor(YY / 3), 12) - 0.5)
    T.put(on, 'pa_hillside', whole(np.where(YY < crest + 1, 6.2, st), 2))
    floor = on & (vn(XX - YY, YY * 1.7, 4.0, 15) > 0.63) & (d > 0.15)        # the snowy ground shows between the trees
    T.put(floor, 'pa_snow', whole(2.6 + 1.0 * d, 4))


TREES = {True: [(3, 19, 17, 3.4, 1), (8.6, 20, 12, 2.6, 2), (60.4, 17, 15, 3.4, 3), (54, 17, 9, 2.4, 6), (15, 19, 7, 2.0, 5), (47, 18, 6, 1.8, 7), (28, 19, 5, 1.6, 8)],
         False: [(2, 31, 17, 3.0, 1), (7.6, 31, 10, 2.2, 2), (61.4, 29, 15, 3.0, 3), (57, 29, 9, 2.0, 6), (15, 30, 5, 1.8, 5), (48, 30, 4, 1.6, 7)]}


def bank(T, art):
    """The far bank along the river behind the lip, and the hemlocks on it."""
    lip = curve(PLAN[art]['lip'], XX)
    for x, foot, tall, wide, seed in TREES[art]:
        hemlock(T, x, foot, tall, wide, seed)
    top = lip - PLAN[art]['up'] - 1.4 - 1.2 * vn(XX, 0 * XX, 5.0, 21)
    T.put((YY >= top) & (YY < lip + 1), 'pa_snow', whole(4.4 + 0.8 * (vn(XX, YY, 4.0, 22) - 0.5), 4))


def chutes(art):
    """For every column: the row of the lip there, whether water comes over it, the share of the drop where it strikes a shelf, and the row of its foot."""
    lip, base = curve(PLAN[art]['lip'], XX), curve(PLAN[art]['base'], XX)
    wet, step, foot = np.zeros((N, N), bool), np.full((N, N), 0.5), base.copy()
    x = XX + 0.5 + 1.0 * (vn(XX, YY, 2.6, 35) - 0.5)                         # ragged sides
    for a, b, o, st, near in CHUTES:
        on = (x >= a) & (x < b)
        lip = np.where(on, lip + o * (1.0 if art else 0.75), lip)
        wet, step, foot = wet | on, np.where(on, st, step), np.where(on, base + near, foot)
    return np.round(lip), wet, step, np.round(foot)


def river(T, art, p):
    """The river above the falls, a narrow dark band between snowy banks, running to the lip."""
    top, lip = curve(PLAN[art]['lip'], XX) - PLAN[art]['up'], chutes(art)[0]
    on = (YY >= np.round(top)) & (YY <= lip)
    n = pvn((XX + p) / 4.0, YY / 1.0, 8, 47)
    T.put(on, 'pa_peatpool', whole(2.6 + 2.6 * np.clip((n - 0.62) * 8, 0, 1) + 0.5 * (YY - top), 4))
    for x, w, h in ((27.0, 2.0, 2), (46.0, 1.4, 1), (11.0, 1.4, 1), (4.0, 3.0, 2), (60.0, 3.0, 2)):     # rocks in it, under snow
        y = float(curve(PLAN[art]['lip'], x))
        for i in range(int(round(x - w)), int(round(x + w)) + 1):
            k = int(round(h * np.sqrt(max(0.0, 1 - ((i - x) / (w + 0.6)) ** 2))))
            for j in range(k):
                T.dot(i, y - j, 'pa_snow' if j >= k - 2 else 'pa_wetledge', 4.8 - 0.4 * (i - x) / w if j >= k - 2 else 2.0)


def falls(T, art, p):
    """The falls: smooth brown-green water at the lip that tears into white, a bare ledge under snow and ice between the chutes; the white moves down a row a pose."""
    lip, wet, step, foot = chutes(art)
    line = np.round(curve(PLAN[art]['lip'], XX))
    v = (YY - lip) / np.maximum(foot - lip, 1)
    ledge = (YY >= line) & (YY <= foot)
    bed = vn(XX / 5.0, (YY - 0.15 * XX) / 1.6, 1.0, 31)                      # courses of sandstone of unlike thickness
    T.put(ledge & ~wet, 'pa_wetledge', whole(2.7 + 3.6 * (bed - 0.5) + 1.0 * (vn(XX, YY, 2.0, 32) - 0.5), 2))
    on = wet & (YY >= lip) & (YY <= foot)
    d = YY - lip
    lean = XX + 0.7 * np.sin(XX / 3.0) * v
    strand = _hash(np.floor(lean + 0.5), 0, 42)                              # each column of water is thin and brown, or thick and white
    streak = pvn((YY - p) / 4.0, lean / 1.1, 8, 41)                          # drifts 32 rows a loop: one round of eight cells
    white = np.clip((v - step * (0.35 + 1.1 * strand)) * 5.0 + 0.4, 0, 1)
    st = (3.0 + 1.4 * (strand - 0.4)) * (1 - white) + (7.0 + 1.6 * (strand - 0.5)) * white + 1.5 * (streak - 0.5)
    st = np.where(d == 0, 3.6 + 1.2 * (strand - 0.5), st)                    # the glassy bend over the lip
    T.put(on, 'pa_brownfall', whole(np.clip(st, 2.2, 8.8), 4))


def crags(T, art):
    """The ledge where it stands clear of the water: broken blocks of sandstone with snow on whatever faces up."""
    for i, pts in enumerate(CRAGS if art else CRAGS[:1]):                    # the small one would sit on the swimmer's head on the face
        on = poly([(x, float(curve(PLAN[art]['lip'], x)) + v * float(curve(PLAN[art]['base'], x) - curve(PLAN[art]['lip'], x)) + (0.8 if v > 1 else 0)) for x, v in pts])
        bed = vn((XX - 0.4 * YY) / 3.2, (YY + 0.45 * XX) / 1.9, 1.0, 34 + i)
        mid = (pts[0][0] + pts[-1][0]) / 2
        T.put(on, 'pa_wetledge', whole(3.6 - 0.32 * (XX - mid) + 3.2 * (bed - 0.5), 2))
        T.put(on & ~shifted(on, 0, 1), 'pa_snow', 5.2)
        T.put(on & shifted(on, 0, 1) & ~shifted(on, 0, 2) & (XX < mid + 1) & (vn(XX, YY, 2.0, 38 + i) > 0.42), 'pa_snow', 4.0)


# the ice at both ends: (column, rows its root lies under the lip line, length as a share of the fall), thick columns of unlike length with rounded feet
ICICLES = [(0, 0, 1.0), (1, 0, 1.0), (2, 0, 0.94), (3, 0, 0.66), (4, 1, 1.0), (5, 1, 0.9), (6, 1, 0.72), (7, 2, 0.5), (8, 2, 0.32), (57, 1, 0.36), (58, 1, 0.62), (59, 0, 1.0), (60, 0, 0.95), (61, 0, 0.7), (62, -1, 1.0), (63, -1, 1.0)]


def curtains(T, art):
    """The curtains of ice at both ends, over dark rock: each column lit on its left and blue on its right."""
    P = PLAN[art]
    line, base = curve(P['lip'], XX), curve(P['base'], XX)
    on = ((XX < 8) | (XX > 57)) & (YY >= np.round(line)) & (YY <= base + 1)
    T.put(on, 'pa_ice', whole(1.0 + 1.2 * (vn(XX, YY, 2.4, 53) - 0.5), 4))
    for x, d, long_ in ICICLES:
        a, b = float(curve(P['lip'], x)) + d, float(curve(P['base'], x))
        for y in range(int(round(a)), int(round(a + (b - a) * long_)) + 1):
            v = (y - a) / (b - a)
            T.dot(x, y, 'pa_ice', 3.0 + 3.8 * float(_hash(x, 7, 51)) + 1.6 * (float(vn(x, y / 2.0, 2.0, 52)) - 0.5) + (1.4 if y - a < 1 else 0) - 0.8 * v)


# boulders at the foot of the falls: middle column, rows below the base line, half width, height
ROCKS = [(5, 1.4, 4.6, 3.2), (16.5, 1.4, 2.2, 1.8), (48.0, 1.8, 2.6, 2.4), (60, 2.2, 5.0, 3.6)]


def boulders(T, art):
    for i, (x, dy, w, h) in enumerate(ROCKS):
        foot = float(curve(PLAN[art]['base'], x)) + dy
        h = h * (1.0 if art else 0.8)
        r = ((XX - x) / w) ** 2 + (np.maximum(foot - YY, 0) / h) ** 2 + 0.5 * (vn(XX, YY, 2.0, 60 + i) - 0.5)
        on = (r < 1) & (YY <= foot)
        T.put(on, 'pa_wetledge', whole(2.8 - 1.2 * (XX - x) / w + 1.0 * (vn(XX, YY, 2.0, 70 + i) - 0.5), 2))
        cap = on & ~shifted(on, 0, 2)
        T.put(cap, 'pa_snow', whole(4.6 - 0.8 * (XX - x) / w, 4))


def pool(T, art, p):
    """The plunge pool: heaps of foam under the falls, then peat-brown water that carries its foam away to the left, faster near us."""
    lip, wet, step, foot = chutes(art)
    base = np.round(curve(PLAN[art]['base'], XX))
    d = YY - base
    st = 2.3 + 0.9 * (vn(XX / 9.0, YY / 1.3, 1.0, 81) - 0.5) + 1.6 * np.clip(1 - d / 10.0, 0, 1)
    sheen = vn(XX / 11.0, YY / 1.0, 1.0, 87)                                 # level strokes of grey sky on it
    st = st + np.clip((sheen - 0.62) * 12, 0, 1) * 1.5
    far, near = pvn((XX + p) / 8.0, YY / 1.0, 4, 83), pvn((XX + 2 * p) / 8.0, YY / 1.0, 8, 84)
    st = st + np.clip((np.where(d < 8, far, near) - 0.70) * 12, 0, 1) * 2.6
    T.put(d > 0, 'pa_peatpool', whole(st, 4))
    # the foam heaps up where each chute lands and thins out to the left
    amount = np.zeros(N)
    for a, b, o, s_, k in CHUTES:
        x = np.arange(N) + 0.5
        amount = np.maximum(amount, np.clip(np.minimum((x - a + 4) / 4.0, (b + 1.5 - x) / 2.0), 0, 1) * (1.6 + 1.6 * k))
    puff = pvn((XX + p) / 4.0, YY / 2.0, 8, 86)
    reach = amount[None, :] + 2.2 * (puff - 0.45)
    on = (YY >= foot - 1.4 * (puff > 0.55)) & (d <= reach) & (amount[None, :] > 0.2)
    T.put(on, 'pa_brownfall', whole(np.clip(8.6 - 0.8 * np.maximum(d, 0) + 2.0 * (puff - 0.5), 5.4, 9.2), 4))


def shelf(T, art):
    """A shelf of ice along the bank at the right, where the otters climb out."""
    low = PLAN[art]['low']
    on = poly([(49.0, 44.2 + low), (52.0, 42.6 + low), (57.0, 41.6 + low), (64.0, 41.2 + low), (64.0, 52 + low), (48.0, 52 + low)])
    T.put(on, 'pa_ice', whole(5.4 + 1.2 * (vn(XX, YY, 4.0, 97) - 0.5), 4))
    T.put(on & ~shifted(on, 0, 1), 'pa_ice', 7.6)
    T.put(on & ~shifted(on, 1, 0), 'pa_ice', 3.0)


def shore(T, art):
    """The near bank under deep snow, its icy edge at the water."""
    low = PLAN[art]['low']
    edge = curve([(-1, 62.4), (4, 61), (10, 59), (20, 57), (32, 54.5), (42, 50.5), (48, 48.5), (54, 47), (64, 46)], XX) + low + 0.8 * (vn(XX, 0 * XX, 4.0, 91) - 0.5)
    on = YY >= edge
    T.put(on, 'pa_snow', whole(4.0 + 1.3 * (vn(XX + 1.5 * YY, YY * 1.6, 9.0, 92) - 0.5) - 0.05 * (YY - edge), 4))
    T.put(on & (YY < edge + 1), 'pa_ice', 7.0)
    T.put(on & (YY >= edge + 1) & (YY < edge + 2) & (XX < 24), 'pa_ice', 3.6)
# ---- the kayak, on its side with its deck towards us, its stern up on the snowed-over rock

BOW, STERN = (9.0, 57.6), (49.0, 48.6)


def top(art, x):
    """The row of the boat's upper edge at a column: where the otters' feet go."""
    s = np.clip((x - BOW[0]) / (STERN[0] - BOW[0]), 0, 1)
    return BOW[1] + PLAN[art]['low'] + (STERN[1] - BOW[1]) * s - 4.7 * np.sin(np.pi * s ** 0.92) ** 0.72


def kayak(T, art):
    """A short plastic river boat, 2.8 m: a red hull with a paler line along the seam of its deck, a cockpit with a black rim."""
    s = (XX - BOW[0]) / (STERN[0] - BOW[0])
    mid = BOW[1] + PLAN[art]['low'] + (STERN[1] - BOW[1]) * s
    half = 4.7 * np.sin(np.pi * np.clip(s, 0, 1) ** 0.92) ** 0.72
    d = YY - mid
    on = (s >= 0) & (s <= 1) & (np.abs(d) <= half)
    T.put(on, 'pa_boatred', whole(5.2 - 1.6 * np.clip(d / np.maximum(half, 1), -1, 1), 2))
    T.put(on & (np.round(mid + 0.55 * half) == YY), 'pa_boatred', 6.6)        # the seam
    rim, hole = np.hypot((XX - 27.5) / 5.6, d / 2.7) < 1, np.hypot((XX - 27.5) / 4.5, d / 1.8) < 1
    T.put(on & rim, 'pa_shutter_black', 5.6)
    T.put(on & hole, 'pa_shutter_black', 1.2)
    T.put(on & hole & (d > 0.4 + 0.5 * np.sin(XX * 0.9)), 'pa_snow', 3.4)     # snow has blown into it
    T.put(on & ~shifted(on, 0, 1), 'pa_ice', 7.0)                            # the track along its upper edge, polished to ice
    T.put(on & ~shifted(on, 0, 1) & (_hash(XX, 2, 94) > 0.6), 'pa_ice', 9.0)
    for x, w, h in ((14.5, 3.0, 2.4), (38.0, 5.5, 1.9)):                      # what is left of the snow on the deck
        T.put(on & (((XX - x) / w) ** 2 + ((YY - top(art, x) - 1.0) / h) ** 2 < 1 + 0.4 * (vn(XX, YY, 2.0, 93) - 0.5)), 'pa_snow', whole(5.0 - 0.4 * (YY - top(art, x)), 4))


# their own footprints in the snow, two and two, from the shelf to the boat: (column, row)
PRINTS = {True: [(61, 50), (58, 51), (54, 51), (51, 53), (47, 54), (45, 56)], False: [(61, 50), (58, 51), (54, 51), (51, 53), (47, 54), (45, 56)]}


def drift(T, art):
    """The snow that has covered the boat's lower side, and the rock it lies on at the right."""
    low = PLAN[art]['low']
    line = curve([(-1, 65), (6, 62), (11, 60.4), (18, 60.6), (26, 59.4), (34, 57), (41, 53.6), (46, 50.6), (50, 47.6), (55, 46.6), (64, 46.4)], XX) + low + 0.7 * (vn(XX, 0 * XX, 3.0, 95) - 0.5)
    on = YY >= line
    T.put(on, 'pa_snow', whole(4.3 + 1.5 * (vn(XX + 1.5 * YY, YY * 1.8, 8.0, 96) - 0.5) - 0.10 * (YY - line), 4))
    T.put(on & (YY < line + 1), 'pa_snow', 6.0)
    for x, y in PRINTS[art]:
        T.dot(x, y + low, 'pa_snow', 2.0), T.dot(x + 1, y + low, 'pa_snow', 2.6)
    # the rock's bare face: broken blocks down to the corner, a dark line under the snow's lip
    dy = low * 0.7
    face = poly([(43.6, 65), (45.0, 61.4 + dy), (49.0, 60.6 + dy), (50.4, 58.0 + dy), (55.0, 57.4 + dy), (56.6, 55.0 + dy), (65, 54.0 + dy), (65, 65)])
    bed = vn((XX - 0.5 * YY) / 4.6, (YY + 0.30 * XX) / 2.2, 1.0, 98)
    T.put(face, 'pa_wetledge', whole(2.9 + 3.6 * (bed - 0.5) + 0.9 * (vn(XX, YY, 2.0, 99) - 0.5), 2))
    step = curve([(49, 64.5), (53, 61.8), (58, 61.2), (65, 58.4)], XX) + dy      # snow on a step of it
    T.put(face & (np.abs(YY - step) < 0.8) & (XX > 50), 'pa_snow', 3.6)
    T.put(face & ~shifted(face, 0, 1), 'pa_wetledge', 1.0)
# ---- the otters: hand-drawn poses in letters, facing left

INK = {'B': ('pa_otter', 5.0), 'b': ('pa_otter', 3.8), 'k': ('pa_otter', 2.2), 't': ('pa_otter', 8.6), 'm': ('pa_otter', 7.2), 'n': ('pa_otter', 0.2), 'e': ('pa_otter', 0.0), 'E': ('pa_otter', 10.0), 'c': ('pa_otter', 1.4),
       's': ('pa_snow', 7.5), 'w': ('pa_brownfall', 8.5)}
POSES = {
    'stand': ['..BBBb.............',
              '.BBBBbk............',
              '.BeBBbb............',
              'nmmBBbbb.BBBBBB....',
              'mmtttbbBBBbbbbbBB..',
              '..tttbbbbbbbbbbbbB.',
              '...ttbbbbbbbbbbbbbb.',
              '....bbk.kk..bbb.kbbb.',
              '....kk..k...kk..k..kbb'],
    'step': ['..BBBb.............',
             '.BBBBbk............',
             '.BeBBbb............',
             'nmmBBbbb.BBBBBB....',
             'mmtttbbBBBbbbbbBB..',
             '..tttbbbbbbbbbbbbB.',
             '...ttbbbbbbbbbbbbbb.',
             '...bbk.kk..bbb..kkbbb',
             '..kk....k.kk.....k..kb'],
    'walk': ['..BBBb..BBBBBB.....',
             '.BBBBbkBBbbbbBBB...',
             '.BeBBbbbbbbbbbbbB..',
             'nmmBBbbbbbbbbbbbbB.',
             'mmtttbbbbbbbbbbbbbb.',
             '...ttbbk.k..kbbb.bbb.',
             '....kbbk.....kbbk..bbb',
             '.....kk.......kk.....b'],
    'peer': ['..........BBBBB.....',
             '.......BBBbbbbbBB...',
             '..BBBkbbbbbbbbbbbB..',
             '.BBBBbbbbbbbbbbbbbb.',
             'BeBBbbbbbbkbbbb.kbbb.',
             'nmmBbb.kk..kk..kk..kbb',
             'mmtt................'],
    'back': ['.....BBBB..........',
             '....kbBBBB.........',
             '....bbBBeB.........',
             '...bbbBBmmnBBBB....',
             '...bbbbttmmbbbbBB..',
             '...tbbbbttbbbbbbbB.',
             '...ttbbbbbbbbbbbbbb.',
             '....bbk.kk..bbb.kbbb.',
             '....kk..k...kk..k..kbb'],
    'nudge': ['...BBBk....BBBBB....',
              '.BBBBbbbBBBbbbbBB...',
              '.BeBBbbbbbbbbbbbbB..',
              'nmmBBbbbbbbbbbbbbbb.',
              'mmttbbbbbbbbbbbbbbbb.',
              '..tt.kbbk...kbbb.kbbb.',
              '....kk..k..kk...k...bb'],
    'glad': ['.nBBBb.............',
             'mmBBBBb............',
             'mmcBBbk............',
             '.tmcBbbb.BBBBBB....',
             '..tttbbBBBbbbbbBB..',
             '..tttbbbbbbbbbbbbB.',
             '...ttbbbbbbbbbbbbbb.',
             '....bbk.kk..bbb.kbbb.',
             '....kk..k...kk..k..kbb'],
    'slide': ['..BBBB.',
              '.BeBBBk',
              'nmmBBbb',
              'mmttbbb',
              '.tttbbb'],
    'shake': ['..bBBBb............',
              '.kBeBBeBk..........',
              '.bBBmmBBbBBBBB.....',
              '.BmmnnmmbbbBBbbB...',
              '..mttttmkbbbbkbbB..',
              '...tttbbbkbbbbkbbB.',
              '..tttbbbbbkbbbbkbbb',
              '...bbk.kk..bbb..kkb',
              '..kkk..kk..kk...kk.'],
    'shiver': ['...BBBb............',
               '.kBeBBeBk..........',
               '..BBmmBBb.BBBBBB...',
               '.bmmnnmmBBBbbbbBB..',
               '..mttttmbbbkbbbbkB.',
               '..tttbbbbbkbbbbkbb.',
               '...tbbbbbkbbbbkbbbb',
               '...bbk.kk..bbb..kkb.',
               '..kkk..kk..kk...kk.bb'],
}


def track(q):
    """One otter's round in 64 poses, two loops: (pose, column of its nose, row of its feet over the art's), or a word for what it does in the water."""
    if q < 5:
        return ('stand', 'peer', 'back', 'back', 'peer')[q], 27, 49
    if q < 10:
        return 'slide', (21, 17, 12, 6, 0)[q - 5], None
    if q < 21:
        return 'swim', None, None
    if q < 32:
        return (('out', 50, 45), ('shake', 47, 46), ('shiver', 47, 46), ('shake', 47, 46), ('shiver', 47, 46), ('stand', 47, 46), ('stand', 46, 47), ('stand', 46, 47), ('stand', 46, 47), ('stand', 45, 47), ('stand', 45, 47))[q - 21]
    if q < 48:
        return (('walk', 45, 47), ('step', 45, 47), ('nudge', 44, 47), ('nudge', 43, 48), ('nudge', 42, 48), ('stand', 43, 48), ('stand', 43, 48), ('walk', 39, 48), ('step', 35, 48), ('walk', 31, 49), ('stand', 27, 49),
                ('glad', 27, 49), ('glad', 27, 49), ('glad', 27, 49), ('glad', 27, 49), ('peer', 27, 49))[q - 32]
    return ('peer', 'peer', 'peer', 'peer', 'peer', 'stand', 'stand', 'back', 'back', 'back', 'stand', 'stand', 'peer', 'peer', 'peer', 'stand')[q - 48], 27, 49


# the swim: (column of the nose, row of the water, size) from the splash round behind the boat to the shelf
SWIM = {12: (7, 53, 2), 13: (11, 49, 2), 14: (15, 45, 2), 15: (20, 42, 1), 16: (26, 40, 1), 17: (32, 39, 1), 18: (38, 39, 1), 19: (44, 40, 1), 20: (50, 42, 1)}
FACE_SWIM = {12: 56, 13: 52, 14: 48, 15: 45, 16: 44, 17: 44, 18: 44, 19: 44, 20: 45}        # on the face the pool is shallower: its rows there
SWIMMER = {2: ['........bBB..',
               '.......bkBeBB',
               '.BBBb.bbBBmmn',
               'bbbbbbbbbtttm'],
           1: ['.....bBB.',
               '.BB.bBeBn',
               'bbbbbbmmm']}


def otter(T, art, q):
    low = PLAN[art]['low']
    name, x0, foot = track(q)
    x0 = x0 - 2 if name not in ('swim', 'slide') else x0
    if name == 'swim':
        if q in SWIM:
            x, y, size = SWIM[q]
            rows = SWIMMER[size]
            x0, y0 = x - len(rows[0]) + 1, (y if art else FACE_SWIM[q])
            T.sprite(rows, x0, y0, INK)
            for i in range(2 + 2 * size):                                   # the wake, a pale V behind it
                T.dot(x0 - 1 - i, y0 + 1, 'pa_peatpool', 5.4), T.dot(x0 - 1 - 2 * i, y0, 'pa_peatpool', 5.0)
            T.put(box(x0 + 2, y0 + 1, x + 1, y0 + 1), 'pa_peatpool', 5.6)
        return
    if name == 'slide':                                                     # flat on its belly, the body following the boat's edge, the tail out behind
        water = 57 + low

        def belly(x):
            return float(top(art, max(x, BOW[0] + 1))) + 0.4 * max(0.0, BOW[0] + 1 - x)
        for i in range(5, 22):
            x = x0 + i
            thick = 4.6 if i < 13 else 4.6 - 0.62 * (i - 12) if i < 17 else 1.4
            foot_ = int(np.ceil(belly(x))) - 1
            head = min(foot_, int(np.floor(belly(x) - thick + 0.5)))           # its back is one smooth line
            for y in range(head, foot_ + 1):
                if x > BOW[0] + 1 or y < water:
                    T.dot(x, y, *INK['B' if y == head and i < 17 else 'k' if y == foot_ and i in (8, 9, 14, 15) else 'b'])
        T.sprite(POSES['slide'][:max(0, water - (int(np.ceil(belly(x0 + 4))) - 6))], x0, min(int(np.ceil(belly(x0 + 4))) - 1, water - 1), INK)
        return
    if name == 'out':
        rows = [r[::-1] for r in POSES['stand']]
        T.sprite(rows, x0 - 5, foot + low, INK)
        return
    T.sprite(POSES[name], x0, foot + low + (1 if name == 'peer' else 0), INK)


def splash(T, art, p):
    """Where it goes in: a crown of drops, then rings that widen and are carried off."""
    low = PLAN[art]['low']
    x, y = 4, 56 + low
    if p == 9:
        crown = [(-3, -4), (0, -6), (4, -7), (7, -4), (-4, -1), (-3, -1), (-3, -2), (1, -3), (5, -2), (5, -1), (6, -1), (-4, 0), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)]
    elif p == 10:
        crown = [(-5, -5), (-3, -7), (0, -6), (3, -8), (6, -5), (8, -4), (-3, -2), (0, -3), (3, -3), (5, -2), (-5, 0), (-4, 0), (-3, 0), (-1, -1), (0, -1), (1, -1), (2, -1), (4, 0), (5, 0), (6, 0), (0, 0), (1, 0), (2, 0), (3, 0)]
    elif p == 11:
        crown = [(-6, -3), (7, -4), (2, -5), (-5, 0), (-4, 0), (-3, 1), (6, 0), (5, 1), (4, 1), (0, -1), (1, -1), (2, 1), (1, 1), (0, 1), (-1, 1)]
    else:
        crown = []
    for i, j in crown:
        if j == 0 or T.names[T.name[y + j, max(0, x + i)]] != 'pa_otter':
            T.dot(x + i, y + j, 'pa_brownfall', 8.6 if j < -1 else 7.6)
    if p in (12, 13, 14):
        r = (4, 6, 8)[p - 12]
        for i in range(-r, r + 1):
            if abs(i) > r - 3 and 0 <= x + i:
                T.dot(x + i, y + (0 if abs(i) == r else 1), 'pa_peatpool', 6.4 - 0.5 * (p - 12))


def otters(T, art, p):
    """Two otters on one round of 64 poses, half a round apart: after a loop each stands where the other stood."""
    for q in sorted((p, p + 32), key=lambda q: (q >= 32, q)):
        otter(T, art, q)
    splash(T, art, p)
    for i in range((0, 9, 11, 8, 4)[max(0, p - 21)] if p < 26 else 0):       # the drops it shakes off
        t, r = -np.pi * (0.04 + 0.92 * float(_hash(i, p, 61))), 5.0 + 6.0 * float(_hash(i, p, 62))
        x, y = 53 + 1.3 * r * np.cos(t), 41 + PLAN[art]['low'] + 0.8 * r * np.sin(t)
        if 0 <= x < N - 0.5 and T.names[T.name[int(round(y)), int(round(x))]] != 'pa_otter':
            T.dot(x, y, 'pa_brownfall', 9.0)
# ---- the scene

_STILL = {}


def still(art):
    """What stays as it is behind the water."""
    if art not in _STILL:
        T = Tones()
        sky(T, art), woods(T, art), bank(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    river(T, art, p), falls(T, art, p), crags(T, art), curtains(T, art), pool(T, art, p), boulders(T, art), shelf(T, art)
    shore(T, art), kayak(T, art), drift(T, art)
    otters(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'grey cloud': [(y, pk.shade('pa_overcast', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
