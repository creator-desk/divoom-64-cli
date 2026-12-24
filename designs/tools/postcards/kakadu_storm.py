"""kakadu-storm: The Wet. A jabiru wades on the flooded plains of Kakadu in the Northern Territory while lightning walks through a purple storm; Australia, the fifth design, on a 64x64 LED panel.

The picture. We look west-south-west over still flood water to a flat horizon. The sun has just gone, and all that is left of the day is a dull green gold band under a heavy violet storm. The water doubles the band. A far line of paperbarks lies on the horizon,
three taller ones stand in the flood at the left, rain falls far off at the right. In front, lily pads, a few flowers on their stalks, and the jabiru, the black-necked stork, at the right, facing left. Open water only: no rock, no escarpment.

The story, once a loop (48 frames at 200 ms, 32 poses on a three-frame beat). The jabiru stalks two slow steps to the left, bends and puts its bill in the water, and comes up with a drop and no fish. Meanwhile two buds among the lilies blink. A glow walks through the
cloud from the right over the middle to the left, and by its light the buds are seen to be nearer, with a nostril in front of them. The bird stops on one leg and looks at them. They look back, shut their eyes, and sink without a ripple. The bird draws itself up and goes
back two steps with its head high, and the eyes come up again where they began. Nobody lunges and nobody is caught: the two are never closer than about sixteen columns, but for the bill's tip when it feels for fish.

How the loop closes. The bird takes back the steps it took, foot by foot, without turning round. The crocodile goes home under water while nothing of it shows. The three lights rise and sink within the loop. Cloud, water, leaves and trees stand still, so nothing drifts and nothing
has to be brought round.

The lightning. Light grows inside the cloud over three or four poses, stands for one or two and fades over five or six, in one place after another, never two at full strength. Most of it goes to whole bulges of the cloud, like a lamp behind a curtain. One thin bolt
stands for one pose inside a glow that has already risen, and fades over two more; it leans, has one short branch and ends behind the paperbarks. No step makes more than about 3% of the panel jump by 20 L*.

The face. The horizon lies on row 36. The clock and date stand on still dark cloud with the light text pair. The light walks down the right side, under the cloud's edge and up the left side; it fades to nothing before column 10 and column 54 above row 28.

Facts, from written sources. The black-necked stork stands 1.1 to 1.4 m tall, with a glossy blue black head and neck, a white back and belly, a black tail and a black band along the wing, coral red legs and a long heavy black bill; the female's eye is yellow. It hunts mostly in
shallow water. The plains flood in the wet season. The blue lily's floating leaves are up to about 29 cm across, split to the stalk, with wavy edges, and its flowers, violet, blue or white, 7 to 16 cm across, stand up to 30 cm above the water.

Scale. The jabiru is 34 rows from crown to water in the art and 30 on the face, for about 1.3 m: 26 and 23 px a metre. A near leaf is 7 to 12 px, 0.3 to 0.5 m; a flower 5 or 6 px, about a third larger than life so that it reads. The crocodile shows 16 px from the back of
its eyes to its nostrils, about 0.6 m: a big one, and a little nearer to us than the bird.

New here: the ramps au_wetcloud, au_wetglow, au_wetfoot, au_wetwater, au_wetlily and au_lilyblue; `billows`, `glow`, `water`, `pads`, `blooms`, `croc`, `jabiru`, `leg`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kakadu-storm'
FRAMES, SPEED = 48, 200
META = {"title": "The Wet", "category": "nature",
        "description": "Lightning walks through a purple storm over the flooded plains of Kakadu. A jabiru wades among the water lilies and finds two buds that blink. #australia #kakadu #pixelart"}
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')         # the series' light pair, for a storm sky

pk.register_ramps({
    # ---- from the opener of the series
    'au_headland': pk.make_ramp(['#141A38', '#232C4A', '#38465A', '#5A6A64', '#969672', '#E0CC94']),
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_gumbark': pk.make_ramp(['#342C4A', '#665468', '#A08482', '#CEB2A0', '#EED8BC', '#FFF6E0']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_jabiru': pk.make_ramp(['#0C1230', '#143050', '#2C5C6C', '#9CA4AC', '#DAD8D0', '#FCF8EA']),
    'au_croc': pk.make_ramp(['#121A20', '#28342E', '#4A543C', '#787C54', '#B0AC7E', '#E8DEB4']),
    # ---- new here
    'au_wetcloud': pk.make_ramp(['#14152F', '#272650', '#423B70', '#665689', '#957E9E', '#CDB6B0']),
    'au_wetglow': pk.make_ramp(['#2A2658', '#4E4396', '#8068C8', '#B69CE6', '#E3D4F4', '#FFF8E8']),
    'au_wetfoot': pk.make_ramp(['#1F2440', '#42434E', '#77704A', '#B49A4C', '#E6C463', '#FBE6A0']),
    'au_wetwater': pk.make_ramp(['#0E1629', '#1A2740', '#333E60', '#566078', '#8A8C8C', '#CFC4A6']),
    'au_wetlily': pk.make_ramp(['#122A34', '#1E4A46', '#35704F', '#64995A', '#A4C076', '#E4E8AC']),
    'au_lilyblue': pk.make_ramp(['#343A78', '#5662A8', '#8494CC', '#B4C2E2', '#DCE2EE', '#FFF6DC']),
})
FINE = ('au_wetcloud', 'au_wetglow', 'au_wetfoot', 'au_wetwater')          # quarter steps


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

# hor: the water's first row; foot: the row where the jabiru's legs enter the water; body: left column and top row of its body at pose 0; base: the cloud's lower edge; croc: left column and lowest row of what shows of it
PLAN = {
    True: dict(hor=34, foot=59, body=(40, 34), base=24.5, croc=(1, 60)),
    False: dict(hor=36, foot=58, body=(42, 37), base=29.0, croc=(1, 61)),
}
# the bulges of the storm's underside, near the horizon first, those over our heads last: column, row, half width, half height, tone
CLOUD = {
    True: [(3, 22, 10, 3, 2.6), (18, 23, 9, 2.6, 3.2), (35, 22, 11, 3, 2.5), (54, 23, 11, 2.6, 3.0), (28, 18, 12, 4.4, 3.9), (10, 16.6, 13, 5, 3.2), (46, 17.4, 12, 4.6, 3.5), (62, 15, 9, 5.4, 2.9),
           (22, 9.6, 14, 6.6, 4.3), (2, 8, 11, 6.6, 3.1), (42, 8.6, 13, 6.4, 3.3), (60, 5.6, 12, 6.6, 3.9), (30, 0, 17, 6.4, 2.6), (10, -1, 13, 6, 2.4), (50, -2, 14, 6, 2.1)],
    False: [(4, 27, 10, 3, 2.4), (20, 28, 10, 2.6, 2.9), (38, 27, 12, 3, 2.3), (56, 28, 11, 2.6, 2.8), (30, 23, 13, 4.6, 3.4), (9, 21.4, 13, 5.4, 3.0), (49, 22, 12, 5, 3.1), (64, 18, 9, 6, 3.0),
            (22, 14, 15, 7, 3.7), (1, 12, 11, 7, 3.0), (43, 12.6, 14, 7, 2.9), (60, 9, 11, 7, 3.5), (31, 2, 18, 7, 2.3), (9, 1, 13, 6.6, 2.2), (51, 0, 15, 6.6, 1.9)],
}
# the glow walks from the right to the left: column, row, half width, half height, strength, and the poses in which it rises, stands, sinks and is gone
WALK = {
    True: [(58, 9, 10, 9, 0.68, (-1, 2, 3, 8)), (30, 14, 12, 8, 0.78, (5, 9, 10, 15)), (12, 13, 13, 11, 1.0, (12, 16, 18, 24))],
    False: [(63, 19, 10, 14, 0.74, (-1, 2, 3, 8)), (57, 31, 10, 3, 0.40, (-1, 2, 3, 8)), (33, 30, 14, 4, 0.72, (5, 9, 10, 15)), (4, 20, 11, 15, 1.0, (12, 16, 18, 24)), (9, 31, 13, 4, 0.62, (12, 16, 18, 24))],
}
STRIKE = 17                                                                 # the pose in which the one bolt stands


def glow(p, art):
    """How strongly the lamp behind the curtain lights each pixel of the sky, 0 to 1, and the same light on the water below it. In the cloud most of it goes to whole bulges, by the distance of their middles."""
    _, core, _, mx, my = billows(art)
    up, down = np.zeros((N, N)), np.zeros((N, N))
    d = YY - PLAN[art]['hor']
    for x, y, a, b, s, (t0, t1, t2, t3) in WALK[art]:
        k = s * max(swell(p, t0, t1, t2, t3), swell(p - BEATS, t0, t1, t2, t3))
        if k > 0:
            whole_, own = (np.clip(1.25 - 0.95 * np.hypot((u - x) / a, (v - y) / b), 0, 1) for u, v in ((mx, my), (XX, YY)))
            up = np.maximum(up, k * (0.72 * whole_ + 0.28 * own) * core * np.minimum(1, 4 * own))
            down = np.maximum(down, k * np.exp(-((XX - x - 0.10 * d) / (a * 0.8 + 0.12 * d)) ** 2) * np.exp(-((d - 12) / 15.0) ** 2))
    return up, down


def billows(art):
    """The storm's heavy underside as tones: bulges that hang down over one another, each paler towards its lower edge, where the light from the horizon reaches it. Also how near each pixel lies to the middle of its bulge, and where that middle is."""
    base = PLAN[art]['base']
    st, core = np.full((N, N), 1.4), np.full((N, N), 0.3)
    mx, my = XX.copy(), YY.copy()
    for i, (x, y, a, b, tone) in enumerate(CLOUD[art]):
        rag = 0.30 * (vn(XX / 2.8, YY / 2.2, 1.0, 20 + i) - 0.5)
        u, v = (XX - x) / a, (YY - y) / b
        r = np.hypot(u, v) + rag
        on = r < 1
        t = tone - 1.9 + 2.3 * np.clip(0.45 + 0.65 * v - 0.3 * u, 0, 1) + 0.5 * (vn(XX / 5.0, YY / 2.2, 1.0, 50 + i) - 0.5)
        below = shifted(on, 0, 1) & ~on
        st = np.where(below, np.minimum(st, np.maximum(tone - 1.5, st - 0.7)), st)                                  # a crease of shade under each
        st = np.where(on, t, st)
        core = np.where(on, np.clip(1.15 - 0.45 * r - 0.25 * (vn(XX / 3.0, YY / 2.0, 1.0, 90 + i) - 0.5), 0.4, 1), core)
        mx, my = np.where(on, x, mx), np.where(on, y, my)
    edge = base + 1.8 * (vn(XX / 7.0, 0 * XX, 1.0, 5) - 0.5) + 1.0 * (vn(XX / 2.5, 0 * XX, 1.0, 6) - 0.5)
    return np.clip(st, 0.6, 4.6), core, edge, mx, my


def sky(T, art):
    P = PLAN[art]
    st, _, edge, _, _ = billows(art)
    on = YY < P['hor']
    # the lit foot: dull olive under the cloud, green gold at the horizon, brightest a little left of the middle
    u = np.clip((YY + 0.5 - P['base']) / (P['hor'] - P['base']), 0, 1)
    foot = 3.0 + 5.2 * u ** 0.8 - 1.4 * ((XX - 24) / 40.0) ** 2 + 1.5 * (vn(XX / 9.0, YY / 1.1, 1.0, 12) - 0.5)
    # slanting rain far off at the right, thinning towards the water
    v = (XX + 0.8 * (YY - P['base']) - 56) / 11.0
    foot = foot - (2.4 - 1.4 * u) * ease(1.15 - np.abs(v)) * (0.75 + 0.5 * vn((XX + 0.8 * YY) / 1.8, 0 * XX, 1.0, 7))
    T.put(on, 'au_wetfoot', whole(foot, 2))
    T.put(on & (YY < edge), 'au_wetcloud', whole(st, 2))


FARLINE = [(0, 0), (12, 0), (13, 1.6), (15, 2.6), (18, 1.3), (20, 0.1), (40, 0.0), (43, 1.0), (47, 2.3), (51, 1.2), (55, 1.8), (59, 2.9), (64, 2.2)]


def far_trees(T, art):
    """The far line of paperbarks: low clumps, blue with distance, sinking to nothing in the brightest part."""
    P = PLAN[art]
    h = curve(FARLINE, XX + 0.5) + 0.7 * (_hash(XX, 0 * XX, 8) - 0.5)
    on = (YY < P['hor']) & (YY + 0.5 > P['hor'] - h)
    T.put(on, 'au_headland', whole(2.6 + 1.2 * vn(XX / 2.6, YY, 1.0, 4), 2))
    T.put((YY == P['hor'] - 1) & ~on, 'au_wetfoot', 4.0)                    # where it is too far off to stand up at all


# the stand of paperbarks at the left. g, m, o crown from shade to light, t and s stem, lit and shaded
STAND = {
    True: ['..ggm.........',
           '.gmmoom.......',
           'gggmmmmg......',
           '..gg.ggg.gm...',
           '.mmo.s.gmmoo..',
           'gmmmog.ggmmmg.',
           'gggmmt...gg...',
           '..g.gt.gmmm...',
           '..t..s.ggmmo..',
           '..t.gmm..gsg..',
           '..s..t....t...',
           '...t.t....t...',
           '...t.s....s...',
           '...s..t..t....',
           '...t..t..t....'],
    False: ['.gmm......',
            'ggmmom....',
            '.gggmmg...',
            'mm.sg.gm..',
            'mmo.sgmmo.',
            'ggmmtggmmg',
            '.ggmt..gg.',
            '.s..tgmm..',
            '.t..s.gsg.',
            '.t.gt..t..',
            '..t.t..t..',
            '..t.s..s..',
            '..s..t.t..'],
}


def paperbarks(T, art):
    """Three paperbarks standing in the flood at the left: crooked pale stems, ragged grey olive crowns with sky between them."""
    ink = {'g': ('au_gum', 1.0), 'm': ('au_gum', 2.0), 'o': ('au_gum', 3.4), 't': ('au_gumbark', 4.8), 's': ('au_gumbark', 3.0)}
    T.sprite(STAND[art], 0, PLAN[art]['hor'], ink)


def water(T, art):
    """Still flood water: the sky turned over, darker and a little longer, with a few level strokes where the air touches it."""
    P, S = PLAN[art], T.copy()
    hor = P['hor']
    on = YY >= hor
    d = np.maximum(YY - hor, 0)
    src = np.clip(hor - 1 - d * 0.62 - 1.0 * (d > 0) + 0.9 * (vn(XX / 9.0, YY * 1.0, 1.0, 71) - 0.5) * np.minimum(d / 6, 1), 0, hor - 1).round().astype(int)
    col = XX.astype(int)
    step = S.step[src, col]
    gold, dark = S.isa('au_wetfoot')[src, col], S.isa('au_headland', 'au_gum', 'au_gumbark')[src, col]
    T.put(on, 'au_wetwater', whole(1.0 + 0.72 * step + 0.02 * d, 2))
    T.put(on & gold, 'au_wetfoot', whole(np.clip(0.88 * step - 0.05 * d, 0, 10), 2))
    # the stand's image: one soft dark patch that narrows towards us, with a lit stroke or two through it, not a fence of stems
    near = on & (d < 11) & (XX < 10.5 - 0.75 * d + 5.0 * (vn(XX / 5.0, YY * 1.0, 1.0, 77) - 0.5)) & ~((d == 4) & (XX > 3)) & ~((d == 7) & (XX < 4))
    T.put(on & dark & ~near & (d >= 1), 'au_wetfoot', whole(4.6 - 0.12 * d, 2))
    T.put(on & dark & (d > 9), 'au_wetwater', 2.0)
    T.put(on & ((dark & (d < 1)) | near), 'au_wetwater', whole(2.0 + 0.7 * (vn(XX / 6.0, YY * 1.0, 1.0, 78) - 0.5), 2))
    n = vn(XX / (5.0 + 0.3 * d), YY * 1.0, 1.0, 33)
    T.lift(on & (d > 1) & (n > 0.76), 1.0)
    T.lift(on & (d > 1) & (n < 0.17), -0.8)


# ---- the lilies

# far to near: column, row, half width, half height, where the notch opens (radians, 0 right, down positive), tone
PADS = {
    True: [(20, 45, 3.4, 0.9, 0.4, 3.0), (27, 46.4, 2.4, 0.8, 2.4, 3.6), (4, 47, 3.8, 1.0, 2.8, 3.2), (62, 46, 3.4, 0.9, 0.3, 3.2), (12, 50.4, 3.4, 1.1, 0.5, 4.0), (19, 52, 4.6, 1.5, 2.6, 3.4),
           (1, 54, 5.4, 1.8, 0.4, 4.2), (27.6, 56.4, 3.8, 1.4, 0.8, 3.8), (37, 53, 3.6, 1.2, 0.4, 3.4), (8, 63, 5.4, 1.6, 2.6, 3.8), (36, 62.4, 5.4, 1.9, 2.4, 3.6), (59.6, 61.4, 6.0, 2.2, 2.7, 4.2), (25, 63.0, 5.4, 1.8, 0.4, 4.4)],
    False: [(18, 47, 3.2, 0.9, 0.4, 3.0), (26, 48.4, 2.4, 0.8, 2.4, 3.6), (3, 49, 3.6, 1.0, 2.8, 3.2), (63, 47, 3.2, 0.9, 0.3, 3.2), (11, 52, 3.2, 1.1, 0.5, 4.0), (18, 54, 4.4, 1.5, 2.6, 3.4),
            (0, 56, 5.0, 1.7, 0.4, 4.2), (27, 58, 3.6, 1.3, 0.8, 3.8), (36, 54, 3.4, 1.2, 0.4, 3.4), (36, 63, 5.2, 1.7, 2.4, 3.6), (60, 62.4, 5.6, 1.9, 2.7, 4.2)],
}
SPECKS = {True: [(9, 40, 3), (15, 41, 2), (31, 42, 4), (57, 41, 3), (52, 48, 3), (36, 47, 3)], False: [(8, 43, 3), (13, 44, 2), (29, 45, 4), (58, 43, 3), (53, 49, 3), (33, 49, 3)]}
# column and row of the stalk's foot, height, colour, drawing
BLOOMS = {True: [(10, 50, 3, 'au_paint_rose', 0), (59, 61, 8, 'au_paint_rose', 1), (36, 52, 4, 'au_lilyblue', 2)], False: [(9, 52, 4, 'au_paint_rose', 0), (60, 62, 7, 'au_paint_rose', 1), (35, 53, 4, 'au_lilyblue', 2)]}
FLOWER = [['..l..', 'l.pll', 'plplp', '.pyp.'], ['...l..', '.l.pl.', 'lplplp', 'dplyyp', '.ddpd.'], ['.l.l.', 'plpld', '.ppd.']]


def pads(T, art):
    for x, y, w in SPECKS[art]:                                             # leaves too far off to show a shape
        for i in range(w):
            T.dot(x + i, y, 'au_wetlily', 3.0 + 0.6 * (i == 1))
    for i, (x, y, a, b, notch, tone) in enumerate(PADS[art]):
        u, v = (XX - x) / a, (YY - y) / b
        r = np.hypot(u, v)
        ang = np.abs((np.arctan2(v, u) - notch + np.pi) % (2 * np.pi) - np.pi)
        on = (r < 1.08) & ~((ang < 0.42) & (r > 0.15))
        if b > 1:                                                           # the notch: one dark row from the middle to the edge
            on &= ~((YY == round(y)) & (u * np.cos(notch) > 0.1))
        T.put(shifted(on, 0, 1) & ~on, 'au_wetwater', 0.8)                  # the thin dark line of its own shadow
        T.put(on, 'au_wetlily', whole(tone + 1.0 * (v < -0.3) - 0.5 * u + 0.7 * (vn(XX / 2.0, YY, 1.0, 30 + i) - 0.5), 2))
        T.put(on & (r > 0.8) & (v < 0) & (u < 0.3), 'au_wetlily', whole(tone + 2.0, 2))


def blooms(T, art):
    """A few flowers on stalks, clear of the water and of the leaves."""
    for x, y, tall, ramp, kind in BLOOMS[art]:
        rows = FLOWER[kind]
        for r in range(tall):
            T.dot(x + 0.6 * np.sin(r / tall * 2.0), y - r, 'au_wetlily', 4.6)
        T.sprite(rows, x - len(rows[0]) // 2 + 1, y - tall, {'l': (ramp, 8.6), 'p': (ramp, 6.6), 'd': (ramp, 4.4), 'y': ('au_wetfoot', 9.0)})


# ---- the crocodile: what shows of it. Two eye bumps, the line of the snout just awash, a nostril bump, facing right

CROC = {
    'up': ['.gg...gg........', 'gekg.gekg.......', 'gggg.gggd.....gg', 'dddddddddd.dddgn'],
    'shut': ['.gg...gg........', 'gddg.gddg.......', 'gggg.gggd.....gg', 'dddddddddd.dddgn'],
    'low': ['................', '.gg...gg........', 'gekg.gekg.......', 'dggd.dggd.....dd'],
    'wet': ['................', '................', '................', '.dd...dd........'],
}
SLIDE = {12: 1, 13: 2, 14: 3, 15: 4, 16: 5}


def croc_at(p):
    """Its drawing and how far it has come, pose by pose: at home among the leaves, nearer while the bird is busy, under, and up again at home."""
    if 24 <= p <= 28:
        return None, 0
    kind = {22: 'low', 23: 'wet', 29: 'wet', 30: 'low', 4: 'shut', 5: 'shut', 19: 'shut', 20: 'shut'}.get(p, 'up')
    return kind, 0 if p < 12 or p > 28 else SLIDE.get(p, 6)


def croc(T, art, p, lamp):
    kind, dx = croc_at(p)
    if kind:
        x, y = PLAN[art]['croc']
        g = 1.6 * lamp
        T.sprite(CROC[kind], x + dx, y, {'g': ('au_croc', 5.4 + g), 'd': ('au_croc', 1.8 + g), 'e': ('au_croc', 7.4), 'k': ('au_croc', 0), 'n': ('au_croc', 1.0)})


# ---- the jabiru, facing left. w white, s white in shade, k black, t the green sheen of the wing band

BODY = {
    True: ['....wwwwww..........',
           '..wwwwwwwwwww.......',
           '.wwwwwwwwwwwwwww....',
           'wwwwwwwwwwwwwwwwk...',
           'wwwwwkkkkkkkkkkkkk..',
           'wwwwkkttttkkkkkkkkk.',
           '.wwsskkkkkkwwwskkkkk',
           '.sssssswwwwwwsss.kkk',
           '..ssssssssssss....k.',
           '....ssssssss........'],
    False: ['...wwwwww.......',
            '.wwwwwwwwwww....',
            'wwwwwwwwwwwwwk..',
            'wwwwkkkkkkkkkkk.',
            'wwwskktttkkkkkkk',
            '.sssswwwwwwskkkk',
            '..sssssssssss.kk',
            '....sssssss.....'],
}
# the neck as points from its root (column, row) to the back of the head, in the face's scale, and the slope of the bill
NECK = {
    'tall': ([(0, 0), (0.6, -3), (0.2, -6), (-1, -8.6)], 0.0),
    'walk': ([(0, 0), (-1.4, -2.6), (-1.4, -5.4), (-3.2, -7.8)], 0.25),
    'lean': ([(0, 0), (-3, -2), (-5, -3.4), (-7.4, -3.6)], 0.8),
    'dip': ([(0, 0), (-3, 0.4), (-5.0, 3.6), (-5.8, 7.6)], 3.0),
    'near': ([(0, 0), (-3.2, -0.8), (-6, 0.4), (-8, 2.8)], 1.6),
    'lift': ([(0, 0), (-2.6, -1.6), (-4.4, -3.2), (-6.4, -4.4)], 0.5),
    'look': ([(0, 0), (-0.4, -3.4), (-1.4, -6.4), (-4.0, -7.0)], 1.0),
}
HIGH, FOLD, REACH = 'high', 'fold', 'reach'
# pose by pose: columns walked, rows sunk, neck, far foot and near foot: the column where it stands, or how the leg is lifted
STEP = {
    0: (0, 0, 'walk', HIGH, 2), 1: (-2, 0, 'walk', REACH, 2), 2: (-4, 0, 'walk', -6, 2), 3: (-4, 0, 'walk', -6, 2), 4: (-4, 0, 'walk', -6, HIGH), 5: (-6, 0, 'walk', -6, REACH),
    6: (-8, 0, 'walk', -6, -10), 7: (-8, 0, 'look', -6, -10), 8: (-8, 0, 'lean', -6, -10), 9: (-8, 0, 'near', -6, -10), 10: (-8, 0, 'dip', -6, -10), 11: (-8, 0, 'dip', -6, -10),
    12: (-8, 0, 'near', -6, -10), 13: (-8, 0, 'lift', -6, -10), 14: (-8, 0, 'walk', -6, -10), 15: (-8, 0, 'walk', -6, -10), 16: (-8, 0, 'walk', -6, HIGH),
    25: (-8, 0, 'tall', -6, FOLD), 26: (-6, 0, 'tall', -6, HIGH), 27: (-4, 0, 'tall', -6, 2), 28: (-4, 0, 'tall', -6, 2), 29: (-2, 0, 'tall', HIGH, 2), 30: (0, 0, 'tall', -2, 2), 31: (0, 0, 'walk', -2, 2),
}
STEP.update({p: (-8, 0, 'look', -6, FOLD) for p in range(17, 25)})


DROP = {True: {13: (13, 41), 14: (13, 47)}, False: {13: (19, 43), 14: (19, 49)}}                 # one drop off the bill, and no fish


def limb(T, a, b, ramp, step):
    """A one-pixel line from a to b, one pixel in each row or column."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, ramp, step)


def leg(T, art, hip, foot, step, home):
    """A leg from the belly: planted in the water, or lifted, its joint pointing back."""
    P, k = PLAN[art], 1.2 if art else 1.0
    if foot in (HIGH, FOLD, REACH):
        jx, jy, fx, fy = {HIGH: (5, 6, 3, 10), REACH: (1, 6, -4, 10), FOLD: (6, 5, 3, 8)}[foot]
        j, f = (hip[0] + jx, hip[1] + round(jy * k)), (hip[0] + round(fx * k), hip[1] + round(fy * k))
        limb(T, hip, j, 'au_paint_red', step)
        limb(T, j, f, 'au_paint_red', step)
        T.dot(f[0] - 1, f[1] + 1, 'au_paint_red', step - 0.6)               # the toes hang
        T.dot(f[0], f[1] + 1, 'au_paint_red', step - 1.0)
    else:
        f = (home + foot, P['foot'])
        j = (round((hip[0] + f[0]) / 2 + 0.8), round((hip[1] + f[1]) / 2 - 1))
        limb(T, hip, j, 'au_paint_red', step)
        limb(T, j, f, 'au_paint_red', step)
        T.dot(j[0], j[1], 'au_paint_red', step + 1.0)
        for r in (2, 3, 5):                                                # what the still water shows of it
            T.dot(f[0] + (r == 3), f[1] + r, 'au_paint_red', step - 2.6)
        T.dot(f[0] - 1, f[1] + 1, 'au_wetwater', 5.4)
        T.dot(f[0] + 1, f[1] + 1, 'au_wetwater', 5.0)


def jabiru(T, art, p):
    P, k = PLAN[art], 1.24 if art else 1.0
    dx, dy, neck, far, near = STEP[p]
    x0, y0 = P['body'][0] + dx, P['body'][1] + dy
    rows = BODY[art]
    belly = y0 + len(rows) - 1
    home = P['body'][0] + (8 if art else 6)
    leg(T, art, (x0 + (9 if art else 7), belly), far, 3.6, home)
    T.sprite(rows, x0, belly, {'w': ('au_jabiru', 8.6), 's': ('au_jabiru', 6.6), 'k': ('au_jabiru', 0.8), 't': ('au_jabiru', 2.8)})
    leg(T, art, (x0 + (8 if art else 6), belly), near, 5.4, home)
    pts, slope = NECK[neck]
    pts = [(x0 + (2 if art else 1.5) + a * k, y0 + (3.6 if art else 2.6) + b * k) for a, b in pts]
    _, off, nearby = tube(pts, 1.9 if art else 1.45, 1.35 if art else 1.0)
    T.put(nearby < 1, 'au_jabiru', whole(1.6 - 1.4 * off, 2))
    hx, hy = round(pts[-1][0]), round(pts[-1][1])
    head = ['.kkk.', 'kkkkk', 'kkykk', 'kkkk.'] if art else ['.kkk', 'kykk', 'kkk.']
    T.sprite(head, hx - (3 if art else 2), hy + (2 if art else 1), {'k': ('au_jabiru', 1.2), 'y': ('au_wetfoot', 3.0 if p == 21 else 9.0)})
    # the bill: long, straight and heavy, black
    n = 10 if art else 8
    bx, by = hx - (4 if art else 3), hy + (1 if art else 0)
    for i in range(n):
        x, y = (bx - i, by + round(slope * i)) if slope <= 1 else (bx + 1 - round(i / slope), by + 1 + i)
        T.dot(x, y, 'au_jabiru', 0.6)
        tip = x, y
        if i < n * (0.3 if slope == 0.25 else 0.7):
            T.dot(x + (slope > 1), y + (slope <= 1), 'au_jabiru', 0.0)


    if neck == 'dip':                                                      # two short strokes where the bill is in the water
        T.put(box(tip[0] - 4, P['foot'] - 1, tip[0] - 2, P['foot'] - 1) | box(tip[0] + 2, P['foot'] - 1, tip[0] + 3 + (p == 10), P['foot'] - 1), 'au_wetwater', 6.6)
    if p in DROP[art]:
        T.dot(*DROP[art][p], 'au_wetglow', 7.6)


# the one bolt: a thin crooked line that leans, with one short branch, ending behind the trees
BOLT = {True: ([(18, 13), (16, 15), (17, 17), (13, 20), (14, 22), (11, 25), (11, 27), (8, 30)], [(17, 17), (19, 19), (19, 20)]),
        False: ([(8, 11), (7, 13), (8, 15), (5, 18), (6, 20), (3, 23), (4, 25), (2, 28)], [(8, 15), (9, 16), (9, 18)])}
_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        far_trees(T, art)
        paperbarks(T, art)
        wet = YY >= PLAN[art]['hor']
        cloud, air = T.isa('au_wetcloud') & ~wet, T.isa('au_wetfoot') & ~wet
        water(T, art)
        pads(T, art)
        _STILL[art] = T, cloud, air, wet & T.isa('au_wetwater', 'au_wetfoot')
    return _STILL[art]


def calm_edge(art):
    """1 where the sky may change; on the face it falls to 0 beside and above the clock's own space."""
    if art:
        return np.ones((N, N))
    wander = 4.0 * vn(YY / 3.6, 0 * YY, 1.0, 13)                            # the edge of the light wanders with the bulges, so that it is no pillar
    side = ease((np.maximum(9.9 - XX, XX - 54.1) - wander) / 4.5)
    return np.maximum(side, np.clip((YY - 27.4) / 1.5, 0, 1))


def scene(p, art):
    T, cloud, air, wet = still(art)
    up, down = glow(p, art)
    up = up * calm_edge(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the lamp behind the curtain: whole billows take the light, their edges stay dark
    a = whole(np.where(cloud, up, np.where(air, 0.45 * up, 0)), 16)[..., None]
    im = im * (1 - a) + colours('au_wetglow', np.clip(3.6 + T.step + 1.6 * up, 0, 9.4)) * a
    bars = 0.55 + 0.45 * (vn(XX / 7.0, YY * 1.0, 1.0, 33) > 0.5)
    a = whole(np.where(wet, 0.62 * down * bars, 0), 16)[..., None]
    im = im * (1 - a) + colours('au_wetglow', np.clip(3.4 + T.step + down, 0, 9)) * a
    t = p - STRIKE                                                         # the bolt, in a glow that has already risen: one pose bright, two more fading
    if t in (0, 1, 2):
        B = Tones()
        for i, path in enumerate(BOLT[art]):
            for q, r in zip(path, path[1:]):
                limb(B, q, r, 'au_wetglow', 9.6 - 1.4 * i)
        a, m = (B.step >= 0) & (cloud | air), (0.9, 0.5, 0.22)[t]
        im[a] = (im * (1 - m) + colours('au_wetglow', np.clip(B.step, 0, 10)) * m)[a]
    F = Tones()
    croc(F, art, p, float(down[PLAN[art]['croc'][1], 14]))
    jabiru(F, art, p)
    blooms(F, art)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wet')


if __name__ == '__main__':
    skies = {'storm': [(0, pk.shade('au_wetcloud', 2.0)), (25, pk.shade('au_wetcloud', 4.3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
