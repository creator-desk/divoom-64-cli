"""yoshino-mountain: wild cherry trees in flower up a whole mountainside, mist between the ridges, and a small tea house on stilts; Yoshino in Nara, Japan, on a 64x64 LED panel.

The picture. We stand level with the veranda and look across a fold of the valley to the slopes. Four ridges cross one another up the picture, each planted tree by tree: wild cherries in pearl and rose with
bronze young leaves, and dark cedars in groups between them. The first sun comes from the right and reaches the top of the farthest ridge only. In front, at the left, a plain modern tea house of one room opens
on a floor that runs out over the slope on five unequal posts. A near cherry with its trunk and limbs stands at the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Three people look up at the lit summit and the oldest points. The host takes back an empty bowl and goes in to fill another
while mist drifts over the slopes. When the mist lifts, from the valley up, the lower trees are in flower and the upper ones in bud, and the opening climbs from tree to tree to the top. She brings the tea,
the younger friend drinks and looks up, and the sun reaches the summit as the last trees open.

What is true and how the loop closes. This is a season told in one morning: on the mountain the flowers climb from the lowest groves to the highest over a week or more. The trees go back to bud, and
the sun back off the summit, only while the mist lies thick over all of them (three poses in which none of the slope that changes can be seen). The lowest trees stay in flower throughout. One bowl goes in
and one comes out, so the veranda ends as it began.

The face. The slopes are laid out again below row 28 and rise beside the clock at the right edge alone; the house and the near tree stand two rows lower than in the art. At its crest the mist has the sky's own
colour, so that it never shows against the plain sky behind the clock and the date.

Scale. People and house: about 9.5 px a metre, seated 13 rows, the host 15. The posts are 3 to 11 rows, up to about 1.2 m, where real ones are 3 to 6 m: at that height the people would be too small to read.
The mountain has no single scale: tree crowns are 3 px wide at the top and 10 px close by.

Added here for the series: the ramps jp_yamazakura (bud to flower), jp_firstsun and jp_suncedar; `Hill` (a slope planted tree by tree), `full`, `sun`, `veil` and `slopes`; the heads that look up.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'yoshino-mountain'
FRAMES, SPEED = 48, 200
META = {"title": "Yoshino", "category": "nature",
        "description": "Wild cherry trees open up the slopes of Mount Yoshino in Japan, from the valley to the top, as the mist lifts between the ridges. Friends on a tea house veranda look up as the first sun reaches the summit. "
                       "#japan #cherryblossom #pixelart"}
# the series' dark pair: for pearl, day, dawn, mist and snow skies
TEXT = ('#0B1A46', '#4C0C2C')

pk.register_ramps({
    # wild cherry on the hill, from bare twigs (2) and mauve buds (3-4) to pearl (8) and cream (10), so that a tree opens up one ramp
    'jp_yamazakura': pk.make_ramp(['#2C2840', '#523F52', '#8C6678', '#C396A8', '#EAC6CC', '#FFF0E8']),
    # the same blossom in the first sun
    'jp_firstsun': pk.make_ramp(['#3A2844', '#6C4058', '#AC6478', '#E4938E', '#FFC8AC', '#FFF2D8']),
    # cedars in the first sun
    'jp_suncedar': pk.make_ramp(['#142434', '#26403E', '#4C5E40', '#84804E', '#BEB07A', '#E8DCB0']),
    # dawn: blue violet (0-2), lilac (3-4), rose (5-6), peach (8)
    'jp_dawn': pk.make_ramp(['#383E74', '#67669C', '#A08CB6', '#D6A9B4', '#F4C9AE', '#FFEAD0']),
    # sunrise mist: violet blue in the folds, pearl, rose cream toward the sun
    'jp_mist': pk.make_ramp(['#565F82', '#868CAA', '#B6B0C2', '#DCCACC', '#F3DFD4', '#FFF6EA']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    'jp_cedar': pk.make_ramp(['#122030', '#20383E', '#365242', '#5C7450', '#92A06E', '#CED0A4']),
    'jp_moss': pk.make_ramp(['#16302C', '#2C5032', '#507634', '#86A042', '#BCC86C', '#EAECB0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    # ---- ground
    # castle and moat walls
    'jp_stone': pk.make_ramp(['#1E2638', '#3A4454', '#606872', '#8C908E', '#BCB8AA', '#E8E0CC']),
    # grey roof tiles
    'jp_tile': pk.make_ramp(['#182034', '#2E3A50', '#4E5C70', '#76838E', '#A6AEB0', '#D8D8CE']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    # lit paper: lanterns and windows
    'jp_paper': pk.make_ramp(['#4C2C46', '#8E4E4C', '#D0884E', '#F8BC66', '#FFE2A2', '#FFF8E2']),
    'jp_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('jp_dawn', 'jp_mist')   # quarter steps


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


# ---- the plan of each version: rows and columns on the panel

# spires: no cedar on the farthest ridge left of this column; down: how many rows lower the house stands
# ridges, the farthest first: the crest as (column, row) points, the rows of trees below it, a tree's radius there, how much haze lies on it, how thickly cedars stand
PLAN = {
    True: dict(sky=[(0, 2.6), (6, 3.4), (14, 4.8), (24, 5.6)],
               ridges=[([(0, 17), (10, 14), (20, 12), (29, 7), (37, 5), (44, 3), (50, 4), (57, 8), (64, 10)], 24, 1.7, 0.26, 0.38),
                       ([(8, 34), (20, 30), (32, 24), (42, 20), (50, 15), (58, 14), (64, 11)], 24, 2.2, 0.14, 0.38),
                       ([(0, 23), (9, 22), (20, 27), (30, 32), (42, 38), (52, 43), (64, 46)], 18, 2.7, 0.06, 0.36),
                       ([(26, 50), (36, 45), (46, 41), (54, 37), (64, 33)], 30, 3.3, 0.0, 0.38)],
               top=3, low=40, down=0, spires=0),
    False: dict(sky=[(0, 3.7), (24, 3.75), (30, 4.4), (36, 5.0)],
                ridges=[([(0, 34), (16, 34), (24, 33), (32, 31.6), (42, 31), (50, 30.8), (55, 29.8), (57, 26.5), (60, 21.5), (62, 18), (64, 15)], 22, 1.45, 0.26, 0.36),
                        ([(14, 45), (28, 42), (40, 39), (50, 36), (58, 32.5), (64, 29)], 16, 1.9, 0.14, 0.30),
                        ([(0, 38), (14, 41), (28, 43), (42, 45), (54, 47), (64, 49)], 16, 2.5, 0.06, 0.36),
                        ([(26, 53), (36, 50), (46, 47), (54, 43), (64, 37)], 30, 3.2, 0.0, 0.36)],
                top=20, low=45, down=2, spires=27),
}


# ---- the mountain

NOTHING, CHERRY, CEDAR, EARTH = range(4)


class Hill:
    """The mountain as maps, one value a pixel: what grows there, its light and shade, the haze on it, the ridge it belongs to and how soon its tree opens."""

    def __init__(self, art):
        P = PLAN[art]
        self.kind = np.zeros((N, N), int)
        self.tone, self.haze, self.when, self.leaf = (np.zeros((N, N)) for _ in range(4))
        self.ridge = np.full((N, N), -1)
        self.rise = np.clip((P['low'] - YY) / (P['low'] - P['top']), 0, 1)              # 0 in the valley, 1 at the top
        for i, (pts, deep, r, haze, dark) in enumerate(P['ridges']):
            first = min(x for x, _ in pts)
            crest = np.where(XX >= first, curve(pts, XX), 99)
            on = YY >= crest + 0.5
            self.lay(on, i, EARTH, 1.2 + 1.2 * vn(XX, YY, 2.0, 90 + i), haze, 0, 0)
            self.trees(P, pts, deep, r, haze, dark, i, first)
        self.close()
        if not art:                                      # the clock's sky stays plain
            clear = box(9, 0, 55, 28)
            self.kind[clear], self.ridge[clear] = NOTHING, -1

    def lay(self, on, i, kind, tone, haze, when, leaf):
        for a, v in ((self.kind, kind), (self.tone, tone), (self.haze, haze), (self.when, when), (self.leaf, leaf), (self.ridge, i)):
            a[on] = np.broadcast_to(v, (N, N))[on]

    def close(self):
        """A lone dark gap between crowns becomes the shaded side of the tree beside it."""
        c = self.kind == CHERRY
        n = sum(shifted(c, *d).astype(int) for d in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        lone = (self.kind == EARTH) & (n >= 3)
        for y, x in zip(*np.nonzero(lone)):
            u = x - 1 if x and c[y, x - 1] else min(x + 1, N - 1)
            self.kind[y, x], self.tone[y, x], self.when[y, x] = CHERRY, -1.6, self.when[y, u]

    def trees(self, P, pts, deep, r, haze, dark, i, first):
        """Trees in loose rows down the slope, the nearer over the farther, larger as they come nearer; cedars stand among them in small groups."""
        k = 0
        y = 0.0
        while y < deep:
            size = r * (1 + 0.022 * y)
            x = first - 2 + 2.0 * size * float(_hash(k, y, i))
            while x < N + 3:
                k += 1
                j, g, m = (float(_hash(k, c + 3 * i, 5)) for c in (1, 2, 3))
                cx, cy = x + 1.4 * (j - 0.5), float(curve(pts, x)) + y + size * 0.5 + 1.3 * (g - 0.5)
                group = float(vn(cx / 6.5, cy / 4.5, 1.0, 17 + i))
                when = float(np.clip((P['low'] - cy) / (P['low'] - P['top']), 0, 1)) + 0.16 * (m - 0.5)
                # no cedar behind the host's head: dark hair needs a pale ground
                if group < dark + 0.10 * m and (i or cx > P['spires']) and not (12 < cx < 27 and 27 < cy + 0.6 * size < 46):
                    self.cedar(cx, cy + size * 0.6, size, haze, i, k)
                else:
                    self.cherry(cx, cy, size * (0.85 + 0.35 * m), haze, i, k, when)
                x += size * (1.55 + 0.5 * m)
            y += size * 1.25

    def cherry(self, cx, cy, r, haze, i, k, when):
        """A wild cherry: a low rounded crown broken at its edge, lit from the upper right, shaded below; a stem where it is near enough."""
        u, v = (XX - cx) / (r * 1.18), (YY - cy) / (r * 0.86)
        rough = 0.35 * (_hash(XX, YY, k) - 0.5) if r > 2.0 else 0.0
        on = u * u + v * v < 1.0 + rough
        tone = 0.9 * u - 1.5 * v + 1.1 * (float(_hash(k, 4, i)) - 0.5) + 0.7 * (_hash(XX, YY, k + 3) - 0.5)
        if r > 2.3:
            foot = (np.abs(XX - round(cx)) < 0.5) & (YY > cy) & (YY < cy + r + 1.2)
            self.lay(foot & ~on, i, EARTH, 1.0, haze, 0, 0)
        leaf = (float(_hash(k, 6, i)) > 0.45) * (_hash(XX, YY, k + 9) > 0.80) * (v > -0.35) * (r > 1.7)
        self.lay(on, i, CHERRY, tone, haze, when, leaf)

    def cedar(self, cx, foot, r, haze, i, k):
        """A cedar: a narrow dark spire, its bough ends ragged, lit down one side."""
        tall = r * (1.7 + 1.5 * float(_hash(k, 12, i)))
        h = (YY - (foot - tall)) / tall
        half = 0.35 + 0.72 * r * np.clip(h, 0, 1) ** 0.8 + 0.35 * (_hash(0 * XX + k, YY, 3) - 0.5)
        x = round(cx)
        on = (h >= 0) & (h <= 1) & (np.abs(XX - x) <= half)
        self.lay(on, i, CEDAR, 2.0 + 1.1 * (XX > x) - 0.5 * (XX < x) + 0.8 * (_hash(XX, YY, k) - 0.5), haze, 0, 0)


_HILL = {}


def hill(art):
    if art not in _HILL:
        _HILL[art] = Hill(art)
    return _HILL[art]


# the story of the slope, pose by pose (32 to a loop; pose 0 is the still people see first)
OPEN = (16.0, 27.0)               # the poses in which the opening climbs from the middle slopes to the top
SUN = (22.0, 29.0)                # and the poses in which the first sun comes to the summit
HIDDEN = 13                       # by this pose the mist lies over everything that changes


def full(p, when):
    """How far a tree has opened, 0 bud to 1 flower: the valley is in flower all along, the slopes above it follow one after another, and behind the mist they are in bud again."""
    if p < HIDDEN:
        return np.ones((N, N))
    go = OPEN[0] + (OPEN[1] - OPEN[0] - 4.5) * (when - 0.22) / 0.78
    return np.where(when < 0.22, 1.0, ease((p - go) / 4.5))


def sun(p, art):
    """The first sun on the upper slopes, 0 to 1, from the top down."""
    P, H = PLAN[art], hill(art)
    amount = 1.0 if p < HIDDEN else float(ease((p - SUN[0]) / (SUN[1] - SUN[0])))
    line = P['top'] + (0.52 if art else 0.74) * (P['low'] - P['top']) - 0.10 * (XX - 32)
    reach = np.clip((line - YY) / 9.0 + 0.45 * (vn(XX / 7.0, YY / 4.0, 1.0, 61) - 0.5), 0, 1)
    return np.where((H.ridge >= 0) & (H.ridge < 2), amount * reach, 0)


def veil(p, art):
    """How thick the mist lies over each pixel of the slopes, 0 to 1: it drifts in from the left, covers all that changes, and lifts from the valley up."""
    P = PLAN[art]
    rough = vn((XX - 2.0 * p) / 11.0, YY / 4.0, 1.0, 71) - 0.5
    if p < 4:
        return np.zeros((N, N))
    if p < 15:
        front = -30 + 124 * float(np.clip((p - 4) / 8.0, 0, 1))
        a = ease((front - XX + 14 * rough) / 34.0)
        return np.where(p >= HIDDEN - 1, 1.0, a)
    t = np.clip((p - 14) / 11.0, 0, 1)
    edge = P['low'] + 8 - (P['low'] - P['top'] + 22) * t
    return ease((edge - YY + 6 * rough) / 13.0)


def slopes(p, art):
    """The whole mountain at pose p, over its sky."""
    P, H = PLAN[art], hill(art)
    sky = colours('jp_dawn', whole(sky_steps(P['sky'], YY), 4))
    im = sky.copy()
    f, s = full(p, H.when), whole(sun(p, art), 4)
    # blossom: from bud to flower up one ramp
    bud = 2.2 + 0.45 * H.tone
    flower = (4.6 if art else 3.5) + (0.8 + 0.4 * s) * H.tone + (2.6 if art else 3.4) * s - 0.7 * np.clip((YY - 42) / 8.0, 0, 1)
    step = whole(bud + (flower - bud) * f, 2)
    cherry = H.kind == CHERRY
    c = colours('jp_yamazakura', np.clip(step, 1.0, 8.6))
    c = c + (colours('jp_firstsun', np.clip(step, 1.0, 9.0)) - c) * s[..., None]
    leaf = whole(np.where(H.leaf > 0, 0.75 * f, 0), 4)[..., None]
    c = c + (colours('jp_youngleaf', np.full((N, N), 3.4)) - c) * leaf
    im[cherry] = c[cherry]
    dark = H.kind == CEDAR
    c = colours('jp_cedar', whole(H.tone, 2))
    c = c + (colours('jp_suncedar', whole(H.tone + 0.8, 2)) - c) * s[..., None]
    im[dark] = c[dark]
    earth = H.kind == EARTH
    im[earth] = colours('jp_cedar', whole(H.tone, 2))[earth]
    # haze: the farther ridges stand paler and bluer
    haze = H.haze[..., None]
    land = H.ridge >= 0
    im[land] = (im + (colours('jp_mist', np.full((N, N), 2.4)) - im) * haze)[land]
    # mist in the folds, thick at each ridge's foot where the next one rises before it
    for i in range(3):
        pts = P['ridges'][i + 1][0]
        first = min(x for x, _ in pts)
        over = curve(pts, np.maximum(XX, first)) + np.where(XX < first, (first - XX) * 0.10, 0)
        rag = pvn((XX - 2 * p) / 16.0, YY / 3.0 + 7 * i, 4, 31 + i)
        a = np.clip(1.0 - (over - YY - 0.5) / ((7.0 if art else 4.6) + 6.0 * (rag - 0.35)), 0, 1) * 0.92
        a = whole(np.where(H.ridge == i, a, 0), 6)[..., None]
        im = im + (colours('jp_mist', whole((2.5 if art else 1.5) + 1.1 * rag - 0.25 * (2 - i), 4)) - im) * a
    # a bank of mist that never leaves the hollow behind the veranda
    rag = pvn((XX - p) / 8.0, YY / 3.0, 4, 57)
    top = (31.5 if art else 35.5) + 0.10 * np.abs(XX - 30) - 5.0 * np.clip((27 - XX) / 6.0, 0, 1) + 2.6 * rag
    a = 0.82 * np.clip((YY - top) / 5.0, 0, 1) * np.clip((52 - XX) / 9.0, 0, 1) * np.clip((57 - YY) / 8.0, 0.25, 1)
    a = whole(np.where(land, a, 0), 6)[..., None]
    im = im + (colours('jp_mist', whole((2.5 if art else 2.1) + 0.9 * rag, 4)) - im) * a
    # the mist that comes and goes: at the crest it has the sky's own colour, so that the summit melts into it
    a = whole(veil(p, art), 6)
    down = np.clip((YY - (6 if art else 29)) / 14.0, 0, 1)[..., None]
    bank = colours('jp_mist', whole(2.0 + 1.3 * vn((XX - 2.0 * p) / 13.0, YY / 4.5, 1.0, 77), 4))
    c = sky + (bank - sky) * down
    a = np.where(H.ridge == 3, a * np.clip(1 - (YY - curve(P['ridges'][3][0], XX)) / 7.0, 0, 0.5), a)[..., None]
    return im + (c - im) * a


# ---- the tea house

DECK = 47                         # the row of the veranda's floor
EDGE = 48                         # its last column
ROOM = 13                         # the room's last column
POSTS = [3, 11, 22, 33, 44]       # the stilts' left columns


def ground(x):
    """The slope the stilts stand on."""
    return 51.5 + 0.17 * x + 0.8 * np.sin(x / 5.0)


def house(T):
    """A plain modern tea house: one room with a wide open window, a single sloping roof, and a floor that runs out over the slope on tall uneven posts."""
    g = np.round(ground(XX))
    bank = YY >= g
    T.put(bank, 'jp_moss', whole(2.1 - 0.2 * (YY - g) + 2.0 * (vn(XX, YY, 2.2, 41) - 0.5), 2))
    T.lift(bank & (YY == g) & (_hash(XX, YY, 42) > 0.4), 1.2)
    # the shade of the floor on the slope
    T.lift(bank & (XX < 34) & (YY < g + 3), -0.9)
    for i, x in enumerate(POSTS):
        foot = int(round(ground(x + 0.5)))
        T.put(box(x, DECK + 2, x, foot), 'jp_timber', 3.6)
        T.put(box(x + 1, DECK + 2, x + 1, foot), 'jp_timber', 6.2)
        T.put(box(x - 1, foot + 1, x + 2, foot + 1), 'jp_stone', 4.6)
        T.put(box(x, foot + 1, x + 2, foot + 1), 'jp_stone', 6.0)
    # floor: boards, a lit edge, the beam under it
    T.put(box(0, DECK, EDGE, DECK), 'jp_wood', whole(5.2 - 0.6 * (XX % 7 == 3), 2))
    T.put(box(0, DECK + 1, EDGE, DECK + 1), 'jp_timber', 4.6)
    T.put(box(0, DECK + 2, EDGE - 2, DECK + 2), 'jp_timber', 2.4)


def rail(T):
    """The low rail along the veranda's far side."""
    for x in (22, 31, 40, 47):
        T.put(box(x, DECK - 4, x, DECK - 1), 'jp_timber', 4.0)
    T.put(box(ROOM + 1, DECK - 5, EDGE - 1, DECK - 5), 'jp_timber', 5.4)


WIN = (3, 33, 10, 41)             # the window: first column and row, last column and row


def inside(T):
    """What shows through the window: a lit back wall, a shelf with a few bowls, a lamp out of sight above."""
    x0, y0, x1, y1 = WIN
    T.put(box(x0, y0, x1, y1), 'jp_paper', whole(6.4 - 0.22 * (YY - y0) - 0.12 * np.abs(XX - 6), 2))
    T.put(box(x0, 36, x0 + 3, 36), 'jp_timber', 5.0)
    T.dot(x0, 35, 'jp_cloth_teal', 4.0)
    T.dot(x0 + 2, 35, 'jp_bean', 4.0)


def room(T):
    """The room's front, drawn over whoever stands inside it."""
    x0, y0, x1, y1 = WIN
    wall = box(0, 29, ROOM, DECK - 1) & ~box(x0, y0, x1, y1)
    T.put(wall, 'jp_timber', whole(5.0 - 0.7 * (XX % 4 == 1) - 0.05 * (YY - 30), 2))
    T.put(box(ROOM, 29, ROOM, DECK - 1), 'jp_timber', 7.0)
    T.put(box(x0 - 1, y1 + 1, x1 + 1, y1 + 1), 'jp_wood', 5.6)
    # the roof: one plane, higher at the back left, its edge lit
    for x in range(0, 20):
        y = 24 + int(x * 0.2)
        T.put(box(x, y, x, y), 'jp_tile', 5.4)
        T.put(box(x, y + 1, x, y + 1), 'jp_tile', 3.4)
        T.put(box(x, y + 2, x, y + 2), 'jp_timber', 2.6)
    T.put(box(0, 27, ROOM, 31) & (YY > 26 + np.floor(XX * 0.2)), 'jp_timber', 3.0)


# ---- the near tree on the slope below the veranda

def near(T, art):
    """A wild cherry close to us: a leaning trunk, limbs that rise from it, loose bunches of blossom with bronze young leaves, gaps between them."""
    trunk = [([(60, 66), (59, 61), (57, 57), (56, 54)], 2.1, 1.3), ([(56.5, 56), (53, 52), (50, 47.5)], 1.2, 0.55), ([(57, 57), (60, 52), (62, 46)], 1.2, 0.55), ([(53, 52), (50, 51.5), (47, 50)], 0.7, 0.5)]
    for pts, a, b in trunk:
        along, off, d = tube(pts, a, b)
        T.put(d <= 1.05, 'jp_cherrybark', whole(2.4 + 1.9 * (off < 0) + 0.8 * (vn(XX, YY, 1.6, 8) - 0.5), 2))
    puffs = [(52, 47, 3.0), (57, 44, 3.2), (62, 47, 3.2), (48, 50, 2.3), (55.5, 48.5, 1.9), (63.5, 51.5, 1.9), (47, 53, 1.8), (64, 56, 1.7), (51.5, 55, 1.7), (61, 43.5, 2.0), (57.5, 51, 1.2)]
    for k, (x, y, r) in enumerate(puffs):
        u, v = (XX - x) / (r * 1.25), (YY - y) / (r * 0.8)
        n = _hash(XX, YY, k + 60)
        on = u * u + v * v + 0.9 * (n - 0.5) < 1.0
        T.put(on, 'jp_yamazakura', whole(np.clip((6.1 if art else 5.6) + 0.8 * u - 1.5 * v + 1.2 * (_hash(XX, YY, k + 80) - 0.5), 4.4, 8.8), 2))
        T.put(on & (_hash(XX, YY, k + 95) > 0.89), 'jp_youngleaf', 3.2)


# ---- the people

HEADS = {
    # a round head of black curls, deep brown skin
    'a': {'on': ['.hihh..',
                 'hhhhih.',
                 'ihhlll.',
                 'hhhlel.',
                 '.hEslln',
                 '..Ssm..'],
          'up': ['.hih...',
                 'hhihll.',
                 'hhhlel.',
                 'ihEslln',
                 '.hSssm.',
                 '..SSs..'],
          'down': ['.hihh..',
                   'hhhhih.',
                   'ihhhhl.',
                   'hhhlel.',
                   '.hEsln.',
                   '..SS...']},
    # an older man: short silver hair, warm and lighter than the mist
    'b': {'on': ['.hihh..',
                 'hhhhhs.',
                 'Hhhsss.',
                 'HhEses.',
                 '.HSsssn',
                 '..Ssm..'],
          'up': ['.iih...',
                 'hhhhss.',
                 'HhEses.',
                 'HHSsssn',
                 '.HSssm.',
                 '..SSs..'],
          'down': ['.hihh..',
                   'hhhhhh.',
                   'Hhhhhs.',
                   'HhEses.',
                   '.HSssn.',
                   '..SS...']},
    # the host: a dark brown bob
    'c': {'on': ['.hhih..',
                 'hihhhh.',
                 'hhhsss.',
                 'hhhses.',
                 'hhSsssn',
                 'hhSsm..'],
          'up': ['.hih...',
                 'hihhss.',
                 'hhhses.',
                 'hhSsssn',
                 'hhSssm.',
                 '.hSSs..'],
          'down': ['.hhih..',
                   'hihhhh.',
                   'hhhhhs.',
                   'hhhses.',
                   'hhSssn.',
                   'hhSS...']},
}
# cross-legged on a flat cushion
SIT = ['..cccc...',
       '.cccccc..',
       '.cccccc..',
       '.Ccccccd.',
       '.Cccddddd',
       'ddddDDddd',
       'qqqqqqqqq']
STAND = {'still': ['..ccc..', '.ccccc.', '.Ccccc.', '.aaaaa.', '.AaaaA.', '.Aaaaa.', '.Aaaa..', '..dDd..', '..kkkk.'],
         'step': ['..ccc..', '.ccccc.', '.Ccccc.', '.aaaaa.', '.AaaaA.', '.Aaaaa.', '.Aaaaa.', '.dd.DD.', '.kk.kkk']}
INK = {
    'a': dict(h=('jp_hair', 0.6), i=('jp_hair', 2.6), l=('jp_skin', 3.8), s=('jp_skin', 3.1), S=('jp_skin', 2.0), E=('jp_skin', 3.4), n=('jp_skin', 4.3), e=('jp_hair', 0.0), m=('jp_skin', 1.8),
              c=('jp_cloth_teal', 5.0), C=('jp_cloth_teal', 3.4), d=('jp_cloth_plum', 3.8), D=('jp_cloth_plum', 2.6), q=('jp_cloth_blue', 3.6)),
    'b': dict(h=('jp_hair', 9.0), i=('jp_hair', 10.0), H=('jp_hair', 8.0), s=('jp_skin', 7.2), S=('jp_skin', 5.6), E=('jp_skin', 6.0), n=('jp_skin', 7.6), e=('jp_hair', 0.0), m=('jp_skin', 4.8),
              c=('jp_cloth_red', 5.4), C=('jp_cloth_red', 3.8), d=('jp_denim', 3.6), D=('jp_denim', 2.4), q=('jp_cloth_blue', 3.6)),
    'c': dict(h=('jp_hair', 2.0), i=('jp_hair', 4.0), s=('jp_skin', 5.6), S=('jp_skin', 4.2), E=('jp_skin', 4.6), n=('jp_skin', 6.0), e=('jp_hair', 0.0), m=('jp_skin', 3.4),
              c=('jp_cloth_yellow', 5.6), C=('jp_cloth_yellow', 4.2), a=('jp_cloth_green', 4.4), A=('jp_cloth_green', 3.0), d=('jp_denim', 2.8), D=('jp_denim', 1.8), k=('jp_timber', 2.0)),
}


BONE = 2.8                                                # half an arm, the same for all three and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for an arm that reaches towards `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin, flat=False, wide=True):
    """An arm from the shoulder a over its elbow to the hand b: a lit pixel and a darker one behind or beneath it; the hand is two pixels wide, towards `side`, unless not `wide`, and one more below unless it lies `flat`."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:
        if steep or not flat or y < round(b[1]):
            T.dot(x - side * steep, y + (not steep), ramp, step - (1.0 if steep else 1.6))
    for x, y, _ in path:
        T.dot(x, y, ramp, step)
    x, y = round(b[0]), round(b[1])
    if not flat:
        T.dot(x, y + 1, 'jp_skin', skin)
    for dx in (0, side) if wide else (0,):
        T.dot(x + dx, y, 'jp_skin', skin + 0.6)


def cup(T, x, y):
    """A small tea bowl."""
    T.put(box(x, y, x + 2, y), 'jp_paint_cream', 6.4)
    T.dot(x + 2, y, 'jp_paint_cream', 4.8)
    T.put(box(x, y + 1, x + 2, y + 1), 'jp_paint_cream', 4.6)


A_X, B_X = 24, 39                 # the first column of each friend
SHOULDER = DECK - 7               # the row of their shoulders


def table(T):
    T.put(box(33, DECK - 4, 38, DECK - 4), 'jp_wood', 6.2)
    T.put(box(33, DECK - 3, 38, DECK - 3), 'jp_timber', 4.0)
    for x in (34, 37):
        T.put(box(x, DECK - 2, x, DECK - 1), 'jp_timber', 3.4)
    # the teapot
    T.put(box(35, DECK - 6, 37, DECK - 5), 'jp_cloth_teal', whole(3.6 + 0.8 * (XX > 35), 2))
    T.dot(36, DECK - 7, 'jp_cloth_teal', 2.8)


def friend_a(T, p):
    """The younger friend: hands her empty bowl back, takes the full one, sips, and looks up as the slope opens."""
    x = A_X
    T.sprite(SIT, x, DECK - 1, INK['a'])
    left = 6 <= p <= 8 or 17 <= p <= 19
    head = 'up' if p <= 5 or p >= 23 else 'down' if p in (20, 21) else 'on'
    T.sprite(HEADS['a'][head], x + (0 if left else 1), DECK - 8, INK['a'], flip=left)
    s = ('jp_cloth_teal', 5.8, 3.3)
    one, other = (x + 2, SHOULDER + 1), (x + 5, SHOULDER + 1)               # her shoulders; a hand with nothing to do lies on its knee
    if left:
        limb(T, other, (x + 7, SHOULDER + 5), 1, *s, flat=True)
        if p in (6, 19):
            limb(T, one, (x, SHOULDER), -1, *s)
            cup(T, x - 3, SHOULDER - 1)
        else:
            limb(T, one, (x - 1, SHOULDER + 1), -1, *s)
        return
    limb(T, one, (x + 1, SHOULDER + 5), -1, *s, flat=True)
    if 9 <= p <= 16:
        limb(T, other, (x + 7, SHOULDER + 5), 1, *s, flat=True)
    elif p in (20, 21):
        cup(T, x + 7, SHOULDER - 2)
        limb(T, other, (x + 7, SHOULDER), 1, *s)
    else:
        cup(T, x + 7, SHOULDER)
        limb(T, other, (x + 7, SHOULDER + 2), 1, *s)


def friend_b(T, p):
    """The older friend: points up at the summit, pours himself tea while the mist is down, looks up again."""
    x = B_X
    T.sprite(SIT, x, DECK - 1, INK['b'], flip=True)
    away = p <= 6 or p >= 22
    head = 'up' if away else 'down' if 12 <= p <= 16 else 'on'
    T.sprite(HEADS['b'][head], x + 1, DECK - 8, INK['b'], flip=not away)
    s = ('jp_cloth_red', 6.4, 7.0)
    one, other = (x + 3, SHOULDER + 1), (x + 6, SHOULDER + 1)               # his shoulders; a hand with nothing to do lies on its knee
    if p in (3, 26):
        limb(T, other, (x + 9, SHOULDER), 1, *s)
    elif p >= 27 or p <= 2:
        limb(T, (x + 7, SHOULDER), (x + 11, SHOULDER - 3.9), 1, *s)            # the shoulder comes up and forward with the arm
        for i in (12, 13):                                # the finger goes on along the arm
            T.dot(x + i, SHOULDER + 7 - i, 'jp_skin', 7.6)
    else:
        limb(T, other, (x + 7, SHOULDER + 5), 1, *s, flat=True)
    limb(T, one, (x - 1, SHOULDER + 2) if 12 <= p <= 16 else (x + 1, SHOULDER + 5), -1, *s, flat=not 12 <= p <= 16)


# the host's first column by pose, and which way she faces (True: to the left)
HOST = {**{q: (15, False) for q in (28, 29, 30, 31, 0, 1, 2, 3, 4, 5)}, 6: (14, False), 7: (13, True), 8: (10, True), 9: (6, True), 10: (4, True), 11: (3, False), 12: (3, False), 13: (3, False), 14: (6, False), 15: (9, False),
        16: (12, False), 17: (14, False), 18: (14, False), 19: (14, False), **{q: (15, False) for q in range(20, 28)}}


def host(T, p):
    x, left = HOST[p]
    walk = p in (7, 9, 14, 16)
    T.sprite(STAND['step' if walk else 'still'], x, DECK - 1, INK['c'], flip=left)
    head = 'up' if p <= 5 or p >= 25 else 'down' if p in (6, 11, 12, 13, 18, 19) else 'on'
    T.sprite(HEADS['c'][head], x + (-1 if left else 1), DECK - 10, INK['c'], flip=left)
    s = ('jp_cloth_yellow', 6.4, 5.6)
    y = DECK - 8
    side = -1 if left else 1
    a, sleeve = (x + 3, y), (s[0], 4.2)                  # her near shoulder; what shows of the far sleeve
    if p in (10, 14):                                    # in the room the bowl stands on the counter; here her hand is at its rim
        limb(T, a, (5 if left else 10, y), side, *s, flat=True)
        cup(T, 4 if left else 8, y + 1)
    elif p in (9, 11, 12, 13):                           # one hand at its near side, the other on its rim
        cup(T, a[0] + (-5 if left else 2), y + 1)
        rim = 4 if p == 12 else 3                        # it moves along the rim as she works
        for i in range(2, rim):
            T.dot(a[0] + i * side, y, *sleeve)
        T.dot(a[0] + rim * side, y, 'jp_skin', 4.8)
        limb(T, a, (a[0] + (2 if left else 1) * side, y + 1), side, *s, wide=False)
    elif 6 <= p <= 19:                                   # she takes the bowl, carries it or gives it: a hand at its near side, the other under it
        far = 2 if p in (6, 19) else 0                   # then it is still, or already, in her guest's hand, two columns farther out
        if not far:
            cup(T, x + 3 + (-4 if left else 2), y)
        T.dot(a[0] + (2 + far) * side, y + 2, *sleeve)
        T.dot(a[0] + (3 + far) * side, y + 2, 'jp_skin', 4.8)
        limb(T, (a[0] - far // 2, y), (a[0] + (1 + far) * side, y + 1), side, *s, wide=False)
        T.dot(a[0] + (1 + far) * side, y, 'jp_skin', 5.6)
    else:                                                # she waits with folded arms
        limb(T, a, (x + 4, y + 1), 1, *s, flat=True)
        for i in (3, 4, 5):
            T.dot(x + i, y + 2, *sleeve)
# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1680 3080 2C80 1880 1280 2480 1985 2C85 3785 1C55 84AA 9080 1C80 3880 2E80 1D03 327C 3B03 210D 387A 3F0D 2180 4080 2F80 2680 3E80 3F80 2680 4880 3080 2951 3BAD 474E 2980 6080 4380 2A80 9E80 A080 2BC5 453A 421F 2C80 2080 3080 2C80 3C80 6080 2C80 5080 3280 2D9A 406E 4B85 2E80 2080 2880 3080 5180 9080 3107 4B70 44AE 3115 4519 4EAC 3380 4580 6A80 34D4 49E7 5023 3580 5A80 3280 366E 268B 2E31 3671 5045 489D 3780 AB80 A780 39F8 5004 5063 3A68 4AF6 5900 3A80 4E80 7480 3CCB 2EC2 3CAF 3DF2 502F 5B5D 3E80 2B80 2D80 3E80 6380 3380 3ED6 5540 517E 4080 7D80 4C80 4180 5780 7E80 421D 553B 5C06 44FF 5A5C 52D1 45BE 5363 6240 4680 3080 3080 4780 6C80 3480 483E 5B17 5CDA 498D 5807 6627 4E80 3680 3280 4EE3 5E6A 69F2 5032 618B 5CC0 5080 C480 B680 5361 40F8 4D9E 5459 4832 5CF8 545B 6569 68EB 5480 3880 2C80 55BF 6256 732D 5754 66EE 5CF6 5880 3E80 3680 5A80 3280 7480 5BA7 6955 6DE9 5C7A 5243 6845 5D66 6912 7907 5D72 4D03 6116 5E80 6C80 5D80 6080 4B80 4F80 62CD 56F3 6C27 6380 4580 3A80 63C9 6E65 81DE 647B 7087 7A06 6541 7084 6D4F 678A 537E 6747 6880 3680 3080 6A70 56A7 6ACA 6B4B 7553 85BC 6C24 5CC7 7200 6DE1 76AB 8BF2 6E3E 61C4 7834 6E80 3080 3480 6E80 4C80 3E80 703D 5409 6673 733C 6A72 81E3 736F 7BD3 87C0 739A 7B6C 9068 7476 5B95 6FB2 7684 5E99 7292 76CE 70ED A136 76D1 64AF 79F2 789A 548F 428B 7934 801F 94B6 7A14 70A8 8948 7C80 4880 9080 7D1F 831F 9D55 7DC4 74D8 A5DA 7E72 5CFC 6F11 7EA0 5FD5 5E35 7EBF 7760 90BF 80CB 6B1C 8032 80DD 86BB 97FB 80E6 6511 78FB 8361 869A A0F2 8390 7F01 984F 8494 711F 86D1 84EA 79F8 A88C 8680 4B80 3680 86FF 5B80 4080 87B1 78BF 8E94 87D5 8B62 A5EB 880E 660C 59B5 8AA8 8794 A1CF 8BC1 7E98 ABED 8C3E 6696 78AD 8C80 9080 8E80 8D37 8D0A A6A7 8D70 61F3 4DF8 8D72 90BF AD25 8D79 6CDE 80B5 8DB7 8329 9B29 8DF7 748F 892D 8E60 6948 5CB5 8F16 7CE9 9385 90FF 7191 6AF4 91F5 715B 858C 9216 8FEE A857 9266 886E A0A3 9284 8363 B05B 92FD 958C B01A 933D 7DC8 807D 9380 6C80 8080 940F 77EF 744E 94DB 6DDD 5FA0 9580 5680 3980 95AE 6985 55D3 961D 889A 935F 96D7 7C02 90AC 9859 93E9 AC98 98D8 9A2E B326 98DB 8216 979F 9964 885B B363 996E 7795 8AB5 998A 842A 8770 9A1B 893A 9F81 9A28 7318 8580 9A80 6B80 8080 9B9E 8E8B A5DF 9BD8 8DB7 97A6 9C53 7ADA 8E73 9D41 97C6 B0C0 9E1C 7FFC 7B40 9E7C 903B B4EB 9F0E 9E2D B628 9F48 7A7C 6F15 9F7C 767A 897E A071 8C8C B67C A071 93C6 AA7A A242 956A B3DA A302 850A 991C A3A5 7A81 8D7F A3B7 8A7C 9F50 A46F 9ABE B445 A480 6080 3C80 A4B3 A1C7 B8BD A54B 835F 7393 A5FB 821F 9525 A680 7680 8780 A7E3 91F5 B5C6 A803 7EFB 9176 A9F6 94EF AA31 AA47 8FB0 A3F0 AB65 9A8E B562 ACBA 82EA 934F AD9D 93D7 B654 AE69 9BA8 AF72 B180 6E80 4680 B1BC 8BF5 9EB8 B280 A480 9C80 B2D6 813E 903E B2F4 A538 B41E B380 8280 5A80 B461 96AD B56E B480 3080 3680 B613 984D AB78 B633 9447 A36A B75C 8B33 9B5D B980 8280 8E80 BA3D A26C AE38 BB49 9ABC B556 BE3E AEF3 B652 BE52 8B5B 96B7 BE80 7B80 4F80 BE80 8D80 6180 BF06 96FD A834 C196 A00B A9DC C2B9 953E A1A9 C3C5 A789 AC3A C49E 8B61 9280 C861 9E74 A641 C8F5 9499 9C69 C92C B2CD B3D9 C980 9880 6880 C9FD A2B4 B1B1 CA80 B880 A280 CAD2 A1B4 AAF2 CB80 8880 5880 CE22 A7FF AC87 CEC1 9395 9795 CEE7 9E0E A279 CF80 C580 BE80 D080 8880 4E80 D249 A820 A77C D417 9DBC 9CDB D43B AFC9 B378 D480 A480 7080 D50C BAD4 B63C D57C C19E BB5A D580 4C80 3F80 D580 C280 A780 D880 9680 6280 D880 9E80 3280 D880 A780 A280 D888 B0FA AD7F DA80 9580 5480 DB80 AE80 7A80 DDA2 B08F A75D DE80 BA80 B380 E080 BA80 C380 E247 C280 B5DD E280 CA80 BD80 E2A3 BA45 AD74 E480 A280 5A80 E680 6680 4E80 E880 AE80 7E80 EA80 C680 CC80 EB80 C080 B380 EC80 E680 E080 EE80 AF80 6080 EF80 DC80 B680 F080 BA80 8C80 F280 BF80 4780 F880 BC80 6680 FA80 C680 7580 FB80 D180 6080'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def scene(p, art):
    im = slopes(p, art)
    T = Tones()
    house(T)
    near(T, art)
    inside(T)
    if HOST[p][0] <= ROOM - 3:
        rest = T.copy()
        host(T, p)
        on = XX > ROOM                               # nothing of her or her bowl shows past the wall
        T.step[on], T.name[on] = rest.step[on], rest.name[on]
    room(T)
    rail(T)
    if HOST[p][0] > ROOM - 3:
        behind = T.copy()
        host(T, p)
        on = XX <= ROOM                              # she is still half behind the wall
        T.step[on], T.name[on] = behind.step[on], behind.name[on]
    table(T)
    friend_a(T, p)
    friend_b(T, p)
    d = PLAN[art]['down']
    if d:                                            # on the face the house and the near tree stand lower
        T.step, T.name = np.roll(T.step, d, 0), np.roll(T.name, d, 0)
        T.step[:d], T.name[:d] = -1, -1
    T.lay(im)
    return im


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_dawn', i / 10))) for t in TEXT for i in range(37, 101)) >= 4.55
    skies = {'dawn': [(y, pk.shade('jp_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
