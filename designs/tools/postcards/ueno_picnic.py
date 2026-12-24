"""ueno-picnic: four friends on a blue sheet under a cherry tree in a Tokyo park at dusk, with lunch boxes, green tea and a string of paper lanterns; Japan, on a 64x64 LED panel.

The picture. We sit on the grass a few steps from the sheet. Dusk at the end of March: blue violet overhead, rose low down. An old cherry leans in from the left; its blossom is lilac where only the sky reaches it
and rose to peach where the lanterns shine up into it. Behind are far cherries, dark trunks, two other groups with a lantern each and a few lit windows of the city.

Facts, from written guides to blossom picnics and to the park: people sit on blue plastic sheets on the lawns beside the lantern-hung avenue, shoes come off and stand in a row at the sheet's edge, and paper lanterns hang
in the trees and are lit at sunset. Ours are blank.

The friends, left to right: the eldest, kneeling on her heels, pours the tea from a steel flask and has a cup of her own; the owner of the cup sits cross-legged; the neighbour has one knee up; the youngest hugs her knees.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A petal has just landed in a cup and two faces bend over it. Everybody laughs, the tea is drunk, petal and all, and meanwhile the youngest passes
the small lunch box across and the neighbour eats a strawberry from it.

How the loop closes. The empty cup is held out and filled again from the flask, the box is set back on the sheet, the youngest points up at the next petal, and it drifts down past the lantern into the cup. The petal is another
petal each time. The strawberry is the one thing not accounted for: the box shows the same two berries when it is back.

The face. The sky behind the clock and date is plain, the trunk and blossom keep to the sides, and the lanterns hang on one sagging string just below the date. The picnic is the same size as in the art.

Scale. About 14 px a metre at the sheet: seated friends 18 to 20 rows, lanterns 6 to 9 rows for 0.5 m, the flask 9 rows (a large one), a cup 6 px across, twice its true size so that the petal in it can be seen.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ueno-picnic'
FRAMES, SPEED = 48, 200
META = {"title": "Blossom Picnic", "category": "creative",
        "description": "Friends share lunch boxes and tea on a blue sheet under the cherry trees of Ueno Park, Tokyo, at dusk. Paper lanterns glow in the boughs, and one petal lands in a cup. "
                       "#japan #cherryblossom #pixelart"}
# the light pair of the series: for dusk, night, dark sea and lamplit rooms
TEXT_LIGHT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # dusk: blue violet (0-4), mauve (5-6), rose (8), peach (10)
    'jp_dusk': pk.make_ramp(['#181C4A', '#2C326E', '#544E90', '#94669C', '#D68A9A', '#F8C0A6']),
    # ---- blossom
    # someiyoshino: violet shade (0-2), lilac (3-5), pale pink (6-8), nearly white (10)
    'jp_sakura': pk.make_ramp(['#4E4468', '#7A6A92', '#A690B0', '#D0B2C4', '#F0D4D8', '#FFF1EC']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    'jp_moss': pk.make_ramp(['#16302C', '#2C5032', '#507634', '#86A042', '#BCC86C', '#EAECB0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    'jp_earth': pk.make_ramp(['#2A1E2E', '#503C40', '#806450', '#AE8E6A', '#D4B890', '#F4E4C4']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    # lit paper: lanterns and windows
    'jp_paper': pk.make_ramp(['#4C2C46', '#8E4E4C', '#D0884E', '#F8BC66', '#FFE2A2', '#FFF8E2']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_rope': pk.make_ramp(['#3A2A34', '#6C5444', '#A0845A', '#CCB07C', '#E8D4A6', '#FAF0D2']),
    # the blue picnic sheet
    'jp_sheet': pk.make_ramp(['#142050', '#1E3C86', '#2E62B8', '#5C92D4', '#9CC2E4', '#E0F0F4']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    # ---- food
    'jp_mochi': pk.make_ramp(['#6A3458', '#A45A7A', '#D48A9E', '#F0B4BA', '#FCD8D4', '#FFF4EE']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- added here
    # blossom lit from below by paper lanterns: lilac shade, rose, peach, cream
    'jp_lampbloom': pk.make_ramp(['#4E4468', '#86608A', '#C48A9E', '#ECB4A4', '#FBD6B2', '#FFF0D8']),
    # rose and coral lantern paper
    'jp_lamprose': pk.make_ramp(['#4A2446', '#8A3E5A', '#CC6C78', '#F2A294', '#FFD0B4', '#FFF4E0']),
    'jp_lampcoral': pk.make_ramp(['#46183A', '#8C2E40', '#D0503E', '#F67E52', '#FFB67E', '#FFECC8']),
    # trodden grass at dusk, warm under the lanterns
    'jp_duskgrass': pk.make_ramp(['#1C2244', '#2E3A54', '#4A5656', '#7A7A5C', '#B0A06C', '#E6D49C']),
    # green tea
    'jp_tea': pk.make_ramp(['#1E3428', '#3E5E30', '#6A8A34', '#9CB446', '#CCD678', '#F0F2BC']),
})
FINE = ('jp_dusk', 'jp_steam')   # quarter steps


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

# down: how many rows the picnic sits lower than in the art; far: the row where the park's ground begins; string: the points the lanterns' string hangs through;
# lamps: (column, row of the top, size, paper, light) of each lantern
PLAN = {
    True: dict(down=0, far=40,
               sky=[(0, 0.6), (12, 1.7), (22, 3.2), (32, 4.9), (40, 6.3)],
               string=[(7, 18), (20, 23.5), (34, 25.5), (50, 23), (64, 17)],
               lamps=[(14, 23, 'M', 'cream', 0.9), (28, 26, 'L', 'rose', 1.0), (45, 25, 'M', 'coral', 0.85), (58, 21, 'S', 'cream', 0.8)]),
    False: dict(down=0, far=40,
                sky=[(0, 1.0), (12, 2.1), (25, 3.9), (28, 4.6), (34, 5.9), (41, 6.6)],
                string=[(5, 26), (18, 29), (33, 30), (48, 29), (64, 24)],
                lamps=[(11, 28, 'M', 'cream', 0.9), (28, 31, 'M', 'rose', 1.0), (45, 30, 'S', 'coral', 0.85), (57, 27, 'M', 'cream', 0.8)]),
}

# ---- the lanterns

# k the dark cap and foot, a the edge, b the paper, c its bright middle, r and s a rib
LAMP = {'L': ['..kkk..',
              '.abcba.',
              'abcccba',
              'arsssra',
              'abcccba',
              'arsssra',
              'abcccba',
              '.abcba.',
              '..kkk..'],
        'M': ['.kkk.',
              'abcba',
              'abccb',
              'arssr',
              'abccb',
              'abcba',
              '.kkk.'],
        'S': ['.kk.',
              'abca',
              'abcb',
              'arsr',
              'abca',
              '.kk.']}
PAPER = {'cream': ('jp_paper', 6.0, 7.6, 9.0), 'rose': ('jp_lamprose', 5.4, 7.0, 8.8), 'coral': ('jp_lampcoral', 4.6, 6.2, 8.0)}


def middles(art):
    """The middle of each lantern and its strength."""
    return [(x + len(LAMP[z][0]) / 2 - 0.5, y + len(LAMP[z]) / 2, s) for x, y, z, _, s in PLAN[art]['lamps']]


def glow(art, wide=11.0, flat=1.0):
    """How much lantern light falls on each pixel, 0 to about 1.5."""
    out = np.zeros((N, N))
    for x, y, s in middles(art):
        out += s * np.exp(-((XX - x) ** 2 + ((YY - y) * flat) ** 2) / (2 * wide ** 2))
    return out


def lanterns(T, art, p):
    P = PLAN[art]
    for i, (x, y, z, paper, s) in enumerate(P['lamps']):
        name, a, b, c = PAPER[paper]
        b_ = 0.25 * np.sin(2 * np.pi * (p / BEATS + 0.31 * i))
        b_ = round(b_ * 4) / 4
        T.sprite(LAMP[z], x, y + len(LAMP[z]) - 1, dict(k=('jp_cherrybark', 1.2), a=(name, a + b_), b=(name, b + b_), c=(name, c + b_), r=(name, b - 1.0 + b_), s=(name, c - 1.0 + b_)))


def string(T, art):
    pts = PLAN[art]['string']
    for x in range(int(pts[0][0]), N):
        T.dot(x, round(float(curve(pts, x))), 'jp_cherrybark', 1.6)


# ---- the tree overhead

# trunk and boughs as (x, row) points with the radius at the root and at the tip
WOOD = {
    True: [([(4, 47), (4, 36), (5, 26), (8, 16), (13, 8), (18, -2)], 3.6, 2.2), ([(6, 24), (0, 14), (-4, 8)], 1.6, 0.8), ([(9, 15), (20, 11), (32, 11), (44, 14), (54, 12), (66, 14)], 1.7, 0.6),
           ([(13, 8), (26, 3), (40, 3), (52, 0)], 1.4, 0.6), ([(20, 11), (25, 16), (31, 18)], 0.9, 0.4), ([(44, 14), (50, 18), (56, 18)], 0.8, 0.4)],
    False: [([(2, 50), (2, 40), (2, 30), (3, 18), (6, 8), (6, -2)], 3.2, 2.0), ([(3, 28), (9, 26), (15, 27), (21, 28)], 1.2, 0.5), ([(70, 22), (62, 24), (55, 26), (49, 28)], 1.1, 0.5),
            ([(4, 14), (8, 10), (10, 5)], 0.9, 0.5), ([(68, 6), (62, 9), (57, 13)], 0.9, 0.5)],
}
# banks of blossom: column, row, half width, half height
BLOOM = {
    True: [(-1, 9, 5, 4), (4, 3, 6, 4), (14, 2, 7, 3.4), (27, 1, 8, 3.4), (41, 1, 8, 3.2), (55, 1, 8, 3.6), (63, 6, 5, 4), (19, 10, 5, 3), (29, 9, 6, 3), (40, 12, 6, 3), (51, 10, 6, 3.2), (62, 13, 5, 3.4),
           (29, 17, 4, 2.2), (54, 18, 4.4, 2.2), (-1, 16, 3, 3)],
    False: [(0, 3, 5, 4), (8, 1.4, 3, 3), (1, 12, 3.4, 4), (8, 7, 2, 3), (1, 21, 3, 3.4), (8, 26.6, 5, 2.2), (16, 28.6, 5, 2.2), (22, 31, 2.4, 1.5), (62, 3, 4.6, 4), (60, 10, 4, 3.6), (63, 18, 3, 4), (61, 24.6, 5, 2.4),
            (52, 28, 5, 1.8)],
}


def bark(T, art):
    for i, (pts, r0, r1) in enumerate(WOOD[art]):
        along, off, d = tube(pts, r0, r1)
        g = glow(art, 9.0)
        T.put(d <= 1.0, 'jp_cherrybark', whole(1.6 + 1.1 * off * (r0 > 2) + 1.4 * np.clip(g, 0, 1.3) + 1.2 * (vn(XX / 3.0, YY / 1.1, 1.0, 3 + i) - 0.5), 2))


def bloom(T, art):
    """Blossom in small loose bunches: warm from below where the lanterns reach, lilac above where only the sky does, with gaps between."""
    g = np.clip(glow(art, 13.0, 0.85), 0, 1.5)
    for i, (x, y, rx, ry) in enumerate(BLOOM[art]):
        n = int(3 + rx * ry * (0.52 if art else 0.62))
        spots = []
        for k in range(n):
            a, q, m = 2 * np.pi * float(_hash(k, i, 1)), float(_hash(k, i, 2)) ** 0.6, float(_hash(k, i, 3))
            spots.append((y + ry * q * np.sin(a), x + rx * q * np.cos(a), 1.0 + 1.2 * m))
        for k, (cy, cx, r) in enumerate(sorted(spots)):
            cx, cy = round(cx), round(cy)
            u, v = (XX - cx) / r, (YY - cy) / r
            grain = _hash(XX - cx, YY - cy, k + 7 * i)
            on = np.hypot(u / 1.25, v / 0.85) + 0.5 * (grain - 0.5) < 1
            low = (cy - y) / ry
            lit = g * (0.62 + 0.26 * low + 0.24 * v)
            T.put(on & (lit <= 0.36), 'jp_sakura', whole(np.clip(2.1 - 1.1 * v + 0.4 * u - 0.6 * low + 1.4 * (grain - 0.5), 1.4, 5.0), 2))
            T.put(on & (lit > 0.36), 'jp_lampbloom', whole(np.clip(2.2 + 3.2 * lit + 0.9 * v + 1.4 * (grain - 0.5), 3.4, 9.0), 2))


def smooth(T):
    """Take out single pixels that stand as a small plus among the blossom: each gets the tone beside it."""
    im = np.zeros((N, N, 3))
    T.lay(im)
    lum = im @ np.array([0.299, 0.587, 0.114])
    for y in range(1, 34):
        for x in range(1, N - 1):
            c = (lum[y, x], lum[y - 1, x], lum[y + 1, x], lum[y, x - 1], lum[y, x + 1])
            d = (lum[y - 1, x - 1], lum[y - 1, x + 1], lum[y + 1, x - 1], lum[y + 1, x + 1])
            if min(c) > max(d) + 8 or max(c) < min(d) - 8:
                T.step[y, x], T.name[y, x] = T.step[y - 1, x - 1], T.name[y - 1, x - 1]


# ---- behind

def behind(T, art):
    P = PLAN[art]
    far = P['far']
    # the city's edge, two blocks above the trees
    for x0, x1, up in ((51, 55, 11), (56, 60, 7), (46, 49, 6)):
        T.put(box(x0, far - up, x1, far), 'jp_dusk', 4.0)
    # far cherries, lilac in the dusk
    top = far - 3.2 - 2.4 * vn(XX / 5.0, 0 * XX, 1.0, 6) - 1.0 * vn(XX / 2.0, 0 * XX, 1.0, 7)
    T.put((YY >= top) & (YY <= far), 'jp_sakura', whole(1.3 + 1.6 * (vn(XX / 2.0, YY / 1.4, 1.0, 9) - 0.3) + 0.35 * (far - YY), 2))
    T.put((YY >= far - 1) & (YY <= far) & (vn(XX / 3.0, 0 * XX, 1.0, 12) > 0.42) & (XX < 52), 'jp_cherrybark', 1.6)
    for x, w in ((14, 1), (27, 0), (50, 1)):
        T.put(box(x, far - 5, x + w, far + 1), 'jp_cherrybark', 1.8)
    for x, y in ((52, 9), (54, 6)):
        T.dot(x, far - y, 'jp_paper', 6.6)
        T.dot(x + 1, far - y, 'jp_paper', 5.2)
    # the ground: trodden grass in the dusk, warmer under the lanterns
    d = (YY - far) / (N - far)
    T.put(YY > far, 'jp_duskgrass', whole(1.6 + 1.6 * d + 1.4 * np.exp(-((XX - 32) / 20.0) ** 2) * (d < 0.35) + 1.5 * (vn(XX / 5.0, YY / 1.4, 1.0, 14) - 0.5), 2))
    # a nearer cherry hangs low at the right, so that the youngest one's hair stands against pale blossom
    low = np.where(XX >= 58, far + 9, far) + 1.5 * (vn(XX / 2.2, 0 * XX, 1.0, 17) - 0.5)
    near = (XX >= 51 + 1.5 * vn(YY / 1.6, 0 * YY, 1.0, 18)) & (YY >= top) & (YY <= low)
    T.put(near, 'jp_sakura', whole(3.2 + 1.8 * (vn(XX / 2.0, YY / 1.4, 1.0, 19) - 0.4), 2))


def others(T, art):
    """Other groups on their own sheets, small and dim, each under one lantern of its own."""
    far = PLAN[art]['far']
    for x, y, lamp in ((10, 45, (13, far - 4)), (43, 44, (62, far - 6))):
        T.put(box(x - 1, y, x + 8, y + 1), 'jp_sheet', 2.2)
        T.sprite(['.hh..', '.sh..', 'cccc.', 'ccccc'], x, y, dict(h=('jp_hair', 1.0), s=('jp_skin', 3.6), c=('jp_cloth_plum', 2.6)))
        T.sprite(['hh..', 'hs..', 'cccc'], x + 5, y, dict(h=('jp_hair', 2.0), s=('jp_skin', 4.6), c=('jp_cloth_teal', 2.4)))
        T.put(box(lamp[0], lamp[1], lamp[0] + 1, lamp[1] + 1), 'jp_paper', 7.0)
        T.put(box(lamp[0], lamp[1] + 2, lamp[0] + 1, lamp[1] + 2), 'jp_paper', 5.0)


# ---- the sheet and what stands on it

def sheet(T, art):
    a, b = 47, 59
    on = poly([(10, a), (54, a), (64.6, b + 0.6), (-0.6, b + 0.6)])
    u = (XX - 32) / (22 + 10.6 * (YY - a) / (b - a))
    v = (YY - a) / (b - a)
    st = 1.9 + 1.6 * np.exp(-(u ** 2) / 0.4 - (v - 0.45) ** 2 / 0.3) + 0.9 * (vn(XX / 6.0, YY / 2.2, 1.0, 31) - 0.5)
    for c in (-0.62, 0.02, 0.58):                                    # the folds it was carried in
        w = u - c - 0.03 * np.sin(5 * v + 9 * c)
        st = st + 0.8 * ((w > 0) & (w < 0.045)) - 0.6 * ((w <= 0) & (w > -0.045))
    T.put(on, 'jp_sheet', whole(st, 2))
    T.lift(on & (YY == b), 1.4 + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, 33) - 0.5))
    for x in (6, 15, 30, 44, 57):                                    # the hem's eyelets
        T.dot(x, b, 'jp_sheet', 7.4)
    T.put(YY == b + 1, 'jp_duskgrass', 0.8)
    for x, y in ((13, 50), (47, 56), (34, 57), (32, 53), (60, 58), (9, 59)):       # a few petals already down
        T.dot(x, y, 'jp_sakura', 7.0)


# four pairs beside the sheet: canvas shoes, low boots, slip-ons and the youngest one's trainers. k the shoe, d its opening, w the sole
SHOES = [(3, ['dkk..', 'kkkkk', 'wwwww'], 'jp_cloth_plum', 4.8), (18, ['dkk..', 'kkkk.', 'wwwww'], 'jp_timber', 5.6), (34, ['.....', 'dkkkk', 'wwwww'], 'jp_cloth_green', 4.4), (49, ['dk..', 'kkkk', 'wwww'], 'jp_cloth_red', 5.2)]


def shoes(T, art):
    """In a row on the grass beside the sheet, toes outward."""
    for x, rows, ramp, s in SHOES:
        for i in (1, 0):
            T.sprite(rows, x + (len(rows[0]) + 1) * i, 62, dict(k=(ramp, s - 0.8 * i), d=(ramp, s - 2.4), w=('jp_paint_cream', 4.6 - 0.8 * i)))


# the open lunch boxes. x the lacquer rim, o its inside, r rice with sesame, g greens, e rolled omelette, s salmon, t small tomato, b strawberry
BOX = ['xxxxxxxxxxx',
       'xrgrxeexssx',
       'xrrrxeegssx',
       'XXXXXXXXXXX']
BOX2 = ['yyyyyyyy',
        'ybbyggey',
        'ybbyggey',
        'YYYYYYYY']
FOOD = dict(y=('jp_wood', 6.2), Y=('jp_wood', 4.4), x=('jp_bean', 3.4), X=('jp_bean', 2.0), r=('jp_paint_cream', 6.2), e=('jp_cloth_yellow', 6.4), s=('jp_mochi', 4.6), g=('jp_youngleaf', 6.6), b=('jp_cloth_red', 5.4))
# a cup from a little above: green tea, and once the petal p
CUP = ['wggggw',
       'wwwwwW',
       'wwwwWW',
       '.wwWW.']
PLAIN = dict(w=('jp_cloth_white', 5.4), W=('jp_cloth_white', 4.0), g=('jp_tea', 6.0))
CUPINK = dict(w=('jp_paint_cream', 5.6), W=('jp_paint_cream', 4.2), g=('jp_tea', 5.6), e=('jp_paint_cream', 3.4), p=('jp_mochi', 6.0))


FLASK = ['.KK.',
         'KKKk',
         'KKKk',
         'fFFg',
         'fFFg',
         'fFFg',
         'fFFg',
         'fFFg',
         'FFgg']
TILTED = ['Ff......',
          'gFff....',
          'ggFFfff.',
          '.ggFFFFf',
          '...gggFo']
STEEL = dict(K=('jp_cloth_teal', 5.0), k=('jp_cloth_teal', 3.4), f=('jp_steel', 8.0), F=('jp_steel', 5.8), g=('jp_steel', 3.8), o=('jp_steel', 1.0))
DISH = ['.ebbgge.',
        'yyyyyyyy',
        'YYYYYYYY']                      # the small box as it is passed across, from the side


def supper(T, p):
    T.sprite(BOX, 23, 58, FOOD)
    if p not in HELD:
        T.sprite(BOX2, 37, 58, FOOD)
    if p not in POUR:
        T.sprite(FLASK, 15, 54, STEEL)
    if 15 <= p <= 25:                                  # the eldest's own cup waits on the sheet while she pours
        T.sprite(['wggw', 'wwwW', '.wW.'], 11, 59, PLAIN)


# ---- the friends

HEADS = {
    # the eldest: grey hair in a small bun
    'a': {'on': ['...hhhhh..', '..hihihhh.', '.hhhhhsss.', 'HHhhhsses.', 'HHhEsssssn', '..hSssssm.', '...Ssssss.', '....SSs...'],
          'down': ['...hhhhh..', '..hihihhh.', '.hhhhhhhs.', 'HHhhhhsss.', 'HHhEssses.', '..hSsssssn', '...Sssms..', '....SS....'],
          'laugh': ['...hhhhh..', '..hihihhh.', '.hhhhhsss.', 'HHhhhsses.', 'HHhEsssssn', '..hSsssMM.', '...Ssssms.', '....SSs...']},
    # a round head of black curls, deep brown skin
    'b': {'on': ['..hihihh..', '.hhhhhhih.', 'hihhhhlll.', 'hhhhhsles.', 'hhhhEsslln', '.hhhSsslm.', '..hSsslll.', '....SSs...'],
          'down': ['..hihihh..', '.hhhhhhih.', 'hihhhhhhl.', 'hhhhhhsll.', 'hhhhEslel.', '.hhhSsslln', '..hSslms..', '....SS....'],
          'laugh': ['..hihihh..', '.hhhhhhih.', 'hihhhhlll.', 'hhhhhsles.', 'hhhhEsslln', '.hhhSssMM.', '..hSsslml.', '....SSs...']},
    # short black hair
    'c': {'on': ['...hhihh..', '..hhhhihh.', '..hhhhsss.', '..hhhsses.', '..hhEssssn', '...Sssssm.', '...Ssssss.', '....SSs...'],
          'down': ['...hhihh..', '..hhhhihh.', '..hhhhhhs.', '..hhhhsss.', '..hhEsses.', '...Ssssssn', '...Sssms..', '....SS....'],
          'laugh': ['...hhihh..', '..hhhhihh.', '..hhhhsss.', '..hhhsses.', '..hhEssssn', '...SsssMM.', '...Ssssms.', '....SSs...']},
    # the youngest: warm brown hair over the whole crown, a level fringe and a long ponytail that swings clear of the neck (its last two rows hang behind the shoulder)
    'd': {'on': ['....iiiii...', '...ihhhhhi..', '...hhhhhhhh.', '.iihhhhhsss.', 'ihhhhhhsses.', 'ihh.hhEssssn', 'hhh..Sssssm.', 'hhh..Ssssss.', '.hh...SSs...', '.hh.........', '.h..........'],
          'down': ['....iiiii...', '...ihhhhhi..', '...hhhhhhhh.', '.iihhhhhhss.', 'ihhhhhhssss.', 'ihh.hhEsses.', 'hhh..Ssssssn', 'hhh..Sssms..', '.hh...SS....', '.hh.........', '.h..........'],
          'laugh': ['....iiiii...', '...ihhhhhi..', '...hhhhhhhh.', '.iihhhhhsss.', 'ihhhhhhsses.', 'ihh.hhEssssn', 'hhh..SsssMM.', 'hhh..Ssssms.', '.hh...SSs...', '.hh.........', '.h..........']},
}
BODIES = {
    # kneeling on her heels
    'a': ['...cccc........', '..cccccc.......', '..ccccccc......', '..ccccccc......', '..Cccccccc.....', '..Cccccccc.....', '..Ccccccdddd...', '..CCdddddddddd.', '..ddddddddddddd', 'kkDDDDDDDDDDDdd', 'kkkDDDDDDDDDDD.'],
    # cross-legged, half turned to us
    'b': ['....cccc.......', '..cccccccc.....', '.cccccccccc....', '.cccccccccc....', '..Ccccccccc....', '..Cccccccc.....', '..Ccccccccdd...', '.dddccccdddddd.', 'ddddddddddddddd', 'dddDDDddDDDDddd', '.DkkkkDDkkkkDD.'],
    # one knee up, the other leg folded under
    'c': ['....cccc.......', '...cccccc......', '..cccccccc.....', '..cccccccc.....', '..Ccccccccc....', '..Cccccccc.dd..', '..Cccccccddddd.', '..CccccccddDdd.', '.ddddddddDDDdd.', 'dddddddddDDDdd.', '.DDDDDDDDDDkkkk'],
    # knees drawn up
    'd': ['...cccc........', '..cccccc.......', '..ccccccc..dd..', '..ccccccc.dddd.', '..Cccccc.dddddd', '..Cccccccddd.dd', '..CcccccdddD.dD', '..CccccdddD..dD', '..ddddddddD..dD', '..dDDDDDDD...dD', '...DDDDD....kkk'],
}
INK = {
    'a': dict(h=('jp_hair', 8.2), i=('jp_hair', 9.4), H=('jp_hair', 7.4), s=('jp_skin', 7.6), S=('jp_skin', 6.0), E=('jp_skin', 6.4), n=('jp_skin', 8.0), e=('jp_hair', 0.0), m=('jp_skin', 5.0), M=('jp_bean', 3.0),
              c=('jp_cloth_plum', 5.4), C=('jp_cloth_plum', 3.6), d=('jp_rope', 5.0), D=('jp_rope', 3.4), k=('jp_paint_cream', 5.4)),
    'b': dict(h=('jp_hair', 0.6), i=('jp_hair', 2.6), l=('jp_skin', 3.7), s=('jp_skin', 3.0), S=('jp_skin', 2.0), E=('jp_skin', 3.6), n=('jp_skin', 4.2), e=('jp_hair', 0.0), m=('jp_skin', 1.6), M=('jp_bean', 1.2),
              c=('jp_cloth_yellow', 5.8), C=('jp_cloth_yellow', 4.0), d=('jp_cloth_plum', 4.0), D=('jp_cloth_plum', 2.6), k=('jp_paint_cream', 5.0)),
    'c': dict(h=('jp_hair', 0.8), i=('jp_hair', 2.8), s=('jp_skin', 7.0), S=('jp_skin', 5.4), E=('jp_skin', 5.8), n=('jp_skin', 7.4), e=('jp_hair', 0.0), m=('jp_skin', 4.6), M=('jp_bean', 3.0),
              c=('jp_cloth_red', 5.4), C=('jp_cloth_red', 3.8), d=('jp_moss', 4.8), D=('jp_moss', 3.4), k=('jp_paint_cream', 5.0)),
    'd': dict(h=('jp_hair', 3.5), i=('jp_hair', 5.6), s=('jp_skin', 4.9), S=('jp_skin', 3.6), E=('jp_skin', 4.0), n=('jp_skin', 5.4), e=('jp_hair', 0.0), m=('jp_skin', 2.8), M=('jp_bean', 1.6),
              c=('jp_cloth_green', 5.6), C=('jp_cloth_green', 4.0), d=('jp_earth', 4.4), D=('jp_earth', 3.0), k=('jp_paint_cream', 5.0)),
}


BONE = 4.2                                                # half an arm, the same for all four friends and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for somebody who faces `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin, thumb=None):
    """An arm from the shoulder a over its elbow to the hand b, two pixels thick, darker beneath; the hand is two pixels square with a thumb at `thumb` from its upper left pixel."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:                              # the second pixel lies behind a steep part and under a level one
        T.dot(x - side * steep, y + (not steep), ramp, step - 1.6)
    for x, y, _ in path:
        T.dot(x, y, ramp, step)
    x, y = round(b[0]), round(b[1])
    for dx, dy, s in ((0, 0, 0.6), (1, 0, 0.6), (0, 1, 0), (1, 1, 0)) + ((thumb + (0.6,),) if thumb else ()):
        T.dot(x + dx, y + dy, 'jp_skin', skin + s)


def person(T, who, x, foot, head, flip=False, turn=None, hx=0, hy=0):
    """One friend: the body, then the head (`turn`: the way it looks, when that is not the body's way), moved by hx, hy."""
    rows = BODIES[who]
    T.sprite(rows, x, foot, INK[who], flip=flip)
    if hy < 0:                                            # the neck stretches with a laugh
        T.sprite(HEADS[who][head][-1:], x + (5 if flip else 0) + hx, foot - len(rows), INK[who], flip=flip if turn is None else turn)
    T.sprite(HEADS[who][head], x + (5 if flip else 0) + hx, foot - len(rows) + hy + (2 if who == 'd' else 0), INK[who], flip=flip if turn is None else turn)


# ---- the story, pose by pose (32 to a loop; pose 0 is the still people see first)

A, B, C_, D_ = 57, 53, 53, 57                             # the lowest row of each friend
POUR = range(17, 25)                                      # the flask is in the eldest's hands
HELD = {10: (40, 54), 11: (40, 50), 12: (40, 48), 13: (40, 48), 14: (39, 48), 15: (37, 48), **{q: (34, 48) for q in range(16, 23)}, 23: (35, 51), 24: (37, 54)}


def cup_of(p):
    """Where the cup with the petal is, and what is in it."""
    if p <= 3 or p == 31:
        return 28, 49, ('wgppgw' if p <= 3 else 'wggggw')
    if p <= 11:
        return 29, 49, 'wgppgw'
    if p <= 15:
        return None
    if p <= 17:
        return 27, 50, 'weeeew'
    if p <= 24:
        return 15, 52, ('weeeew' if p <= 19 else 'wggggw')
    return 28, 49, 'wggggw'


def pourer(T, p):
    head = 'laugh' if 6 <= p <= 11 else 'down' if p in POUR else 'on'
    person(T, 'a', 0, A, head)
    sleeve = ('jp_cloth_plum', 6.6, 7.4)
    if p == 17:
        T.sprite(FLASK, 14, 53, STEEL)
        limb(T, (5.5, A - 8), (13, A - 7), 1, *sleeve, thumb=(1, -1))
    elif p in POUR:
        T.sprite(TILTED, 10, 51, STEEL)
        limb(T, (5.5, A - 8), (12, A - 7), 1, *sleeve, thumb=(1, -1))
        if 19 <= p <= 22:
            for y in range(52, 54):
                T.dot(18, y, 'jp_tea', 7.8)
    elif p in (15, 16, 25):
        limb(T, (5.5, A - 8), (11, A - 4), 1, *sleeve, thumb=(2, 1))
    elif 2 <= p <= 5:                                     # a sip of her own
        T.sprite(['.ww.', 'wwwW', 'wwW.'], 8, A - 11, PLAIN)
        limb(T, (5.5, A - 8), (9, A - 10), 1, *sleeve, thumb=(2, 0))
    else:
        T.sprite(['wggw', 'wwwW', '.wW.'], 10, A - 6, PLAIN)
        limb(T, (5.5, A - 8), (9, A - 7), 1, *sleeve, thumb=(2, 1))


def owner(T, p):
    """The one whose cup it is."""
    left = 18 <= p <= 24
    head = 'down' if p <= 3 or 29 <= p else 'laugh' if 6 <= p <= 11 else 'down' if 19 <= p <= 23 else 'on'
    person(T, 'b', 16, B, head, turn=left, hx=2 if left else 0, hy=-1 if 8 <= p <= 9 else 0)
    cup = cup_of(p)
    sleeve = ('jp_cloth_yellow', 7.0, 3.4)
    if not left:                                          # the other hand lies on the knee, behind the flask
        limb(T, (19.5, B - 7), (16, B - 2), -1, 'jp_cloth_yellow', 5.0, 3.4)
    if cup is None:                                       # the tea is drunk, petal and all
        T.sprite(['..ww.', 'wwwwW', 'wwwWW', '.wWW.'], 24, B - 11, CUPINK)
        limb(T, (24, B - 8), (26, B - 10), 1, *sleeve, thumb=(2, 0))
        return
    x, y, tea = cup
    if left:
        limb(T, (24, B - 8), (28, B - 2), 1, *sleeve, thumb=(2, 1))
        T.sprite([tea] + CUP[1:], x, y + 3, CUPINK)
        limb(T, (19.5, B - 7), (20, B), -1, 'jp_cloth_yellow', 5.0, 3.4)
        return
    T.sprite([tea] + CUP[1:], x, y, CUPINK)
    limb(T, (24, B - 8), (x - 1, B - 4), 1, *sleeve, thumb=(2, 1))


def neighbour(T, p):
    """The friend beside: looks into the cup, laughs, takes the lunch box, eats, puts it back."""
    right = 12 <= p <= 16
    head = 'down' if p <= 5 or p >= 30 else 'laugh' if p <= 11 else 'down' if 17 <= p <= 18 or 22 <= p <= 24 else 'on'
    person(T, 'c', 31, C_, head, flip=True, turn=not right, hx=-1 if right or p <= 5 else 0, hy=-1 if 10 <= p <= 11 else 0)
    sleeve = ('jp_cloth_red', 6.4, 7.0)
    if p in HELD and p >= 14:
        x, y = HELD[p]
        T.sprite(DISH, x, y, FOOD)
        if 19 <= p <= 21:                                 # a strawberry on the way to the mouth
            limb(T, (39.5, C_ - 8), (34, C_ - 10), -1, *sleeve, thumb=(-1, 0))
            T.dot(39, C_ - 4, 'jp_cloth_red', 3.8)            # the other hand is under the box
            T.dot(37, C_ - 4, 'jp_skin', 6.4)
            T.dot(38, C_ - 4, 'jp_skin', 6.4)
            T.sprite(['gg', 'bb', 'bb'], 34, C_ - 11, dict(g=('jp_youngleaf', 7.4), b=('jp_cloth_red', 4.2)))
        else:
            limb(T, (39.5, C_ - 8), (x + 6, y - 2) if p == 24 else (x + 4, y) if p == 23 else (min(x + 3, 39), y + 1), -1, *sleeve)
    elif p in (12, 13):
        limb(T, (39.5, C_ - 8), (39, C_ - 4), -1, *sleeve)
    else:
        limb(T, (39.5, C_ - 8), (34, C_ - 7), -1, *sleeve, thumb=(-1, 1))


def youngest(T, p):
    """Points at the falling petal, laughs, and passes the lunch box across."""
    head = 'down' if p in (9, 10) else 'laugh' if 5 <= p <= 8 or 14 <= p <= 17 else 'on'
    person(T, 'd', 47, D_, head, flip=True)
    sleeve = ('jp_cloth_green', 6.6, 4.9)
    if p in HELD and p <= 13:
        x, y = HELD[p]
        T.sprite(DISH, x, y, FOOD)
        limb(T, (54, D_ - 8), (x + 8 if p == 10 else x + 7, min(y, 53)), -1, *sleeve, thumb=(0, -1))
    elif p in (9, 14):
        limb(T, (54, D_ - 8), (48, D_ - 6), -1, *sleeve, thumb=(-1, 0))
    elif 24 <= p <= 29:
        limb(T, (54, D_ - 8), (47, D_ - 12), -1, *sleeve, thumb=(0, -1))
        T.dot(46, D_ - 14, 'jp_skin', 5.5)                # the finger
    else:
        limb(T, (54, D_ - 8), (49, D_ - 10), -1, *sleeve, thumb=(-1, 1))


# ---- petals and steam

# the pose each lets go, the points it drifts through as (column, row), the poses it takes; the first lands in the cup
FALL = {True: [(14, [(24, 21), (27, 26), (25.4, 31), (26.4, 37), (29.4, 43), (30.6, 46)], 18), (3, [(50, 19), (52, 26), (49, 32), (49, 38), (46, 43)], 24), (20, [(22, 15), (21, 22), (22, 29), (14, 36), (13, 43)], 26)],
        False: [(14, [(23, 30), (25.6, 33), (25, 37), (27, 41), (29.6, 44), (30.6, 46)], 18), (3, [(51, 30), (52, 33), (49, 38), (46, 43)], 20), (20, [(12, 36), (15, 39), (12, 43)], 12)]}


def petals(T, art, p, first):
    for i, (go, pts, long) in enumerate(FALL[art]):
        t = (p - go) % BEATS
        if (i == 0) != first or t >= long:
            continue
        u = t / (long - 1) * (len(pts) - 1)
        j = min(int(u), len(pts) - 2)
        x, y = (pts[j][k] + (pts[j + 1][k] - pts[j][k]) * (u - j) for k in (0, 1))
        T.dot(x, y, 'jp_sakura', 9.4)
        T.dot(x + 1, y + (t // 2 % 2 if i == 0 else 0), 'jp_sakura', 7.6)


def steam(im, p):
    """A thin wisp from the fresh tea; it fades before the petal comes down."""
    for x0, y0, a, b in ((31, 46, 25, 29),):
        if a <= p <= b:
            for k in range(6):
                x, y = x0 + round(1.2 * np.sin(0.9 * k + 0.6 * p)), y0 - k
                q = 0.42 * (1 - k / 7.0) * min(1, p - a + 0.5, (b - p + 1) / 2)
                im[y, x] = im[y, x] * (1 - q) + np.array(rgb(pk.shade('jp_steam', 8.0))) * q


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'jp_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        behind(T, art)
        others(T, art)
        sheet(T, art)
        bark(T, art)
        bloom(T, art)
        smooth(T)
        string(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    T = still(art)
    lanterns(T, art, p)
    petals(T, art, p, False)
    if p < 27:                                            # behind heads on its way down, in front of everybody over the cup
        petals(T, art, p, True)
    shoes(T, art)
    neighbour(T, p)
    owner(T, p)
    supper(T, p)
    youngest(T, p)
    pourer(T, p)
    if p >= 27:
        petals(T, art, p, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, p)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 48)) >= 4.55
    skies = {'dusk': [(y, pk.shade('jp_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
