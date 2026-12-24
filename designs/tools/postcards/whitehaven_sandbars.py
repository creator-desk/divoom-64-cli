"""whitehaven-sandbars: straight down over white sand and turquoise shallows at Whitehaven in the Whitsundays, Queensland, a yacht at anchor and a ray passing; Australia, held for 2029, on a 64x64 LED panel.

The picture. A deep blue channel comes in from the top and bends away to the lower left. Fingers of white sand leave the banks on both sides at a slant and run out with the current, wide at the root and feathered at the tip, some dry, some under a hand of water. Low green scrub stands on the shore at the upper left, for scale.
A white yacht lies at anchor at the edge of the channel, its shadow on the pale bottom beside it with lit water between the two, which is what makes the water clear. A grown-up in red and a child in a yellow hat wade below it, and their footprints come down the dry bar behind them.

One current. `stream` gives every pixel its place along (s) and across (t) the tide, from six guide lines drawn by hand. Channel, flats, fingers, the grain of the sand and the moving ripples are all functions of s and t, so nothing can curl against the flow: no closed loop, no spiral, no marble.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). A ray comes in over the flats and slips under the yacht; somebody aboard crosses the cockpit to see it come out on the other side. It goes once round the waders. They turn with it, and the child keeps the grown-up between itself and the ray all the way round.
When the ray makes for the channel the child runs after it, waves, sees the next one coming and is back behind the grown-up in time.

How the loop closes. Each ray needs two loops for its way (`WAY`), in at one edge of the panel and out at another, so there are always two on the same line, one loop apart: where one is at the end of the loop, the other is at its start. The ripples drift along the current by exactly one repeat of their noise (`pvn`). The yacht, its shadow and the sand stand still.

Light. The sun is an hour or two up, in the east-south-east, and low at the left of the picture, a little up the panel, so south is up. Shadows fall to the right and a little down: lilac beside the scrub, blue green on the bottom, long behind the waders. Sand is cream where it faces the sun and rose grey where it does not.

The face. The channel is widest under the clock and the date, which take the light text pair; nothing stirs there. The yacht and the waders lie in the lower half and the ray comes in from the right. In the art the channel is narrower, the shore's trees and the fingers are larger, and the ray comes in from the top.

Facts, from written sources. The sand is about 98 per cent silica; the tide moves it into new patterns through the shallow inlet at the northern end of the beach. The islands carry vine forest and eucalypt woodland. A charter yacht of 12.7 m is common here, about 4.1 m wide. Spotted eagle rays are most often 2 to 3 m across.
The channel, the bars and the shore are invented: this is no chart of the inlet.

Scale. The yacht is 13 m long, 22 px in the art and 18 on the face: 1.7 and 1.35 px a metre. The ray is about 9 px across in both, two to three times its true size, and the waders are about four times theirs from above, or neither would be seen; the waders' shadows have the true length for a sun 22 degrees up. The scrub's shadows are drawn short.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whitehaven-sandbars'
FRAMES, SPEED = 48, 200
META = {"title": "Whitehaven", "category": "nature",
        "description": "Straight down over Whitehaven in the Whitsundays, early: the tide combs white sand through turquoise shallows round an anchored yacht. A ray slips under the keel, circles two waders who hardly dare move, and leaves by the channel as the next one comes in. "
                       "#australia #ocean #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- made things
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_canvas': pk.make_ramp(['#443C64', '#7C7288', '#B2A298', '#DCC8A8', '#F6E6C6', '#FFFAE6']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    # ---- living things
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- new here
    'au_tide': pk.make_ramp(['#0C2F5C', '#0F557E', '#1C8A9C', '#58C0B2', '#AEDCC2', '#EFE3C4']),
    'au_silica': pk.make_ramp(['#5E6290', '#978FB0', '#C6B4B6', '#E6D0B6', '#F7E6C6', '#FFF6E0']),
    'au_islewood': pk.make_ramp(['#10203A', '#1C3A44', '#305548', '#587650', '#939C62', '#DCCB8C']),
    'au_ray': pk.make_ramp(['#141A3C', '#2A3258', '#475478', '#74839C', '#AEB6BC', '#E8E2D2']),
})
FINE = ('au_tide', 'au_silica')   # quarter steps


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


# ---- one current: every bar, band and ripple is a function of how far along the tide's stream it lies (s) and how far across (t)
# guide streamlines from the wooded shore across the inlet, each through (x, row) points from where the tide comes in to where it leaves
GUIDES = {
    True: [[(-18, -16), (-11, 10), (-20, 36), (-44, 60)],
           [(9, -18), (14, 12), (4, 40), (-22, 66)],
           [(26, -18), (32, 14), (21, 44), (-6, 74)],
           [(42, -18), (49, 14), (41, 46), (14, 80)],
           [(60, -18), (68, 12), (64, 46), (42, 84)],
           [(84, -18), (98, 12), (100, 46), (82, 88)]],
    False: [[(-21, -18), (-15, 10), (-24, 36), (-48, 58)],
            [(4, -18), (8, 12), (0, 40), (-26, 64)],
            [(20, -18), (25, 16), (15, 44), (-12, 72)],
            [(42, -18), (48, 16), (40, 48), (12, 80)],
            [(60, -18), (68, 14), (66, 48), (44, 86)],
            [(84, -18), (98, 12), (100, 46), (82, 88)]],
}
# fingers of sand: across (at its root, at its tip), half its width, along (root, tip), the height of its crest
BARS = {
    True: [(0.200, 0.225, 0.046, 0.02, 0.80, 10.2), (0.235, 0.300, 0.030, 0.26, 0.98, 9.6), (0.250, 0.372, 0.017, 0.36, 0.86, 8.7), (0.300, 0.405, 0.012, 0.52, 1.00, 7.4),
           (0.900, 0.850, 0.050, 0.12, 0.98, 10.4), (0.850, 0.740, 0.036, 0.30, 1.05, 10.3), (0.800, 0.655, 0.016, 0.40, 0.92, 9.3), (0.700, 0.600, 0.012, 0.50, 1.00, 7.8), (0.790, 0.700, 0.022, 0.02, 0.62, 8.5)],
    False: [(0.215, 0.232, 0.032, 0.02, 0.84, 10.2), (0.235, 0.305, 0.030, 0.34, 0.98, 9.6), (0.250, 0.380, 0.017, 0.46, 0.88, 8.7), (0.300, 0.415, 0.012, 0.58, 1.00, 7.4),
            (0.900, 0.860, 0.050, 0.14, 0.98, 10.4), (0.860, 0.745, 0.036, 0.38, 1.05, 10.3), (0.800, 0.660, 0.016, 0.46, 0.94, 9.3), (0.700, 0.605, 0.012, 0.54, 1.00, 7.8), (0.860, 0.760, 0.022, 0.10, 0.62, 8.8)],
}
# the channel's middle and half its width (across) at the inlet and farther down, and its deepest step there; how high the flats lie on each side of it
CHANNEL = {True: ((0.480, 0.100, 1.3), (0.485, 0.070, 1.7)), False: ((0.488, 0.176, 0.7), (0.500, 0.075, 1.4))}
FLATS = {True: (5.4, 6.6), False: (5.4, 6.6)}


def spline(points, u):
    """A smooth line through evenly spaced points at u in 0..1; points: an array whose first axis runs along the line."""
    p = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    n = len(points) - 1
    i = np.clip((np.asarray(u) * n).astype(int), 0, n - 1)
    f = (np.asarray(u) * n - i).reshape((-1,) + (1,) * (points.ndim - 1))
    a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def stream(art, n=260):
    """For each pixel its place along (s) and across (t) the current, both 0..1."""
    g = np.array(GUIDES[art], float)
    u = np.linspace(0, 1, n)
    flat = spline(np.swapaxes(spline(g, u), 0, 1), u).reshape(-1, 2)     # s, t in turn: (x, row)
    near = np.zeros((N, N), int)
    for y in range(N):
        for x in range(N):
            near[y, x] = int(np.argmin((flat[:, 0] - x) ** 2 + (flat[:, 1] - y) ** 2))
    return u[near // n], u[near % n]


def finger(s, t, at, to, wide, root, tip, high):
    """A finger of sand: it leaves its bank at a slant, runs with the current and feathers out to its tip."""
    along = np.clip((s - root) / (tip - root), 0, 1)
    middle = at + (to - at) * ease(along * 1.7)
    w = wide * np.clip(1 - along, 0.02, 1) ** 0.7
    lead = np.clip((s - root) / 0.10 + 1, 0, 1)
    end = np.clip(1 - (s - tip) / 0.12, 0, 1)
    off = np.abs(t - middle) / w
    return high * lead * end * (1 - 0.30 * along ** 2) - 2.3 * np.maximum(off - 0.55, 0) ** 1.1


def ground(art):
    """The height of the sand in steps of the water's ramp: 0 the deep channel, above DRY out of the water; and the current's s and t."""
    s, t = stream(art)
    g = ease((s - 0.34) / 0.22)
    (m0, h0, d0), (m1, h1, d1) = CHANNEL[art]
    off = t - (m0 + (m1 - m0) * g) - 0.012 * np.sin(5.0 * s + 1.0)
    half, deep = h0 + (h1 - h0) * g, d0 + (d1 - d0) * g
    flat = np.where(off < 0, *FLATS[art])
    d = deep + (flat - deep) * ease((np.abs(off) - half * 0.5) / (half * 0.7 + 0.075))
    comb = vn(s * 7.0, t * 48.0, 1.0, 4) - 0.5 + 0.45 * (vn(s * 11.0, t * 80.0, 1.0, 9) - 0.5)
    d = d + comb * 1.9 * np.clip((d - 1.6) / 3, 0, 1)
    for b in BARS[art]:
        d = np.maximum(d, finger(s, t, *b) + 0.8 * comb)
    edge, end = WOOD[art]
    fall = 9.7 + 0.7 * comb - 14 * np.maximum(0, s - end + 0.25 * (edge - t) + 0.10 * (vn(XX, YY, 5.0, 2) - 0.5))
    d = np.where(t < edge + 0.05, np.maximum(d, fall), d)                  # the ground the trees stand on, sloping off at its end
    if not art:                                                            # deep enough behind the clock and the date
        d = np.minimum(d, 1.9 + 1.9 * np.hypot(np.maximum(0, np.abs(XX - 31) - 14), 0.36 * np.maximum(0, np.abs(YY - 13) - 11)))
    x, y = PLAN[art]['waders']
    pool = ease((14 - np.hypot(XX - x, YY - y)) / 4) * ease((d - 3) / 2)                     # ankle deep all round the waders
    return s, t, d + pool * (np.clip(d, 6.0, 7.7) - d)
SUN = np.array([1.0, 0.5]) / np.hypot(1.0, 0.5)     # the way shadows fall: the sun is low, at the left and a little up the panel
FINE_GRID = 8                                       # drawn this many times finer, then brought down to whole pixels


def fine(x, y, turn, px):
    """The panel's fine grid in the coordinates of a thing at (x, y) that points along `turn` (radians, down the panel positive), px pixels to its unit: ahead, and to its right."""
    k = (np.arange(N * FINE_GRID) + 0.5) / FINE_GRID - 0.5
    X, Y = np.meshgrid(k, k)
    X, Y = X - x, Y - y
    c, s_ = np.cos(turn), np.sin(turn)
    return (X * c + Y * s_) / px, (-X * s_ + Y * c) / px


def cover(on):
    """How much of each pixel a fine mask covers."""
    return on.reshape(N, FINE_GRID, N, FINE_GRID).mean((1, 3))


def hull(a, b):
    """The outline of the yacht's hull, 13 m long and 4.1 m wide, for its shadow: a pointed bow, its widest a little aft of the middle, a broad stern."""
    ahead = np.clip((a + 1.2) / 7.7, 0, 1)
    aft = np.clip((-1.2 - a) / 5.3, 0, 1)
    half = 2.05 * (1 - ahead ** 2.1) * (1 - 0.26 * aft ** 2)
    return (np.abs(b) < half) & (a > -6.5) & (a < 6.5)


# the yacht from above, bow up and to the left. w gunwale in the sun, s in the shade, d teak deck, c cabin roof, k hatch and windows, m mast, t the sail furled on the boom, h sprayhood, n bench, b cockpit floor, o wheel
YACHT = {
    True: (39, 11, ['ww..........',
                    'wds.........',
                    'wdds........',
                    'wdkds.......',
                    'wdccds......',
                    'wdcccds.....',
                    '.wkcccs.....',
                    '.wkccmds....',
                    '.wdcccttds..',
                    '.wdkcccttds.',
                    '.wdkccccttd.',
                    '..wdhhhddtt.',
                    '..wdhhhhdstt',
                    '...wnbbbnd.t',
                    '...wnbbbbns.',
                    '...wnbobbns.',
                    '....wnbbbns.',
                    '....wnnbbns.',
                    '....wwddds..',
                    '.....wwss...']),
    False: (36, 29, ['w........',
                     'ws.......',
                     'wds......',
                     'wdds.....',
                     'wkcds....',
                     'wdccds...',
                     '.wkcms...',
                     '.wdcctt..',
                     '.wdccctt.',
                     '..wdhhdtt',
                     '..wdhhdst',
                     '..wnbbbs.',
                     '...wnobns',
                     '...wnbbns',
                     '...wwndds',
                     '....wwss.']),
}
FITTED = dict(w=('au_cloth_white', 9.0), s=('au_cloth_white', 4.6), d=('au_canvas', 5.4), c=('au_cloth_white', 8.4), k=('au_paint_blue', 1.8), m=('au_timber', 1.4), t=('au_paint_blue', 2.6),
              h=('au_canvas', 3.6), n=('au_canvas', 6.6), b=('au_timber', 5.0), o=('au_cloth_white', 7.0))
# somebody aboard, at the right rail or the left: columns and rows from the sprite's corner, three places from rail to rail
CREW = {True: [(8, 15), (6, 15), (4, 15)], False: [(6, 12), (5, 12), (4, 12)]}


def yacht(T, art, crew):
    """The yacht at anchor and the one aboard who crosses the cockpit to see the ray come out on the other side. crew: 0 at the right rail, 1 half way, 2 at the left."""
    x, y, rows = YACHT[art]
    T.sprite(rows, x, y + len(rows) - 1, FITTED)
    i, j = CREW[art][crew]
    T.sprite(['gg', 'aq'] if crew == 2 else ['gg', 'qa'], x + i, y + j + 1, dict(g=('au_cloth_teal', 6.4), q=('au_hair', 3.0), a=('au_skin', 7.0)))


def ray_shape(a, b, beat_):
    """An eagle ray from above in halves of its span: a blunt snout, broad swept wings with pointed tips. beat_: 0 wings out, 1 tips drawn in."""
    r = np.abs(b) / (1.0 - 0.13 * beat_)
    front = 0.36 - 0.52 * r ** 1.7
    back = -0.50 + 0.26 * r ** 1.5
    return ((r < 1) & (a < front) & (a > np.minimum(back, front - 0.13))) | (np.hypot((a - 0.34) / 0.30, b / 0.22) < 1)


def ray(im, x, y, turn, px, beat_, deep, off):
    """Lay a ray and its shadow over the picture. deep: how deep the water is there, 0 shallow to 1 the channel, where it is dimmer and its shadow falls farther off."""
    a, b = fine(x + off[0], y + off[1], turn, px)
    c = cover(ray_shape(a, b, beat_))[..., None] * (0.34 - 0.12 * deep)
    im[:] = im * (1 - c) + np.array(rgb(pk.shade('au_tide', 1.2)), float) * c
    a, b = fine(x, y, turn, px)
    c = cover(ray_shape(a, b, beat_))
    tail = cover((np.abs(b + 0.10 * np.sin(3 * a)) < 0.42 / px) & (a < -0.5) & (a > -1.9))
    light = cover(b * np.sign(np.sin(turn - np.arctan2(SUN[1], SUN[0]))) > -0.12)
    step = np.where(c > 0.5, 2.2 + 1.2 * light, 2.4) + 1.6 * deep
    alpha = np.maximum(np.where(c > 0.72, 1.0, c), np.minimum(tail * 0.9, 0.6)) * (0.96 - 0.12 * deep)
    im[:] = im * (1 - alpha[..., None]) + colours('au_ray', whole(step, 2)) * alpha[..., None]


# people from straight above: H hat, h its lit side, S shoulders; one drawing for each way the shoulders can lie, then mirrored
FACING = {
    'adult': {'side': ['SSa', 'hH.', 'HH.', 'SS.'], 'up': ['a...', 'ShHS', 'SHHS'], 'slant': ['SSa.', 'ShH.', '.HHS', '..SS']},
    'child': {'side': ['S.', 'hH', 'HH', 'S.'], 'up': ['.hH.', 'SHHS'], 'slant': ['S..', 'hH.', 'HHS']},
}
DRESS = {'adult': dict(S=('au_cloth_red', 5.6), H=('au_hair', 1.6), h=('au_hair', 4.0), a=('au_skin', 4.6)), 'child': dict(S=('au_cloth_plum', 3.4), H=('au_cloth_yellow', 5.6), h=('au_cloth_yellow', 7.6))}
WAYS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]


def octant(look):
    return int(np.floor(look / (np.pi / 4) + 0.5)) % 8


def long_shadow(who, x, y):
    """The shadow a low sun gives somebody who stands at (x, y): two rows wide, narrower at the feet."""
    shade = np.zeros((N, N), bool)
    for i in range(1, {'adult': 7, 'child': 5}[who] + 1):
        for j in range(2 if i > 1 else 1):
            shade |= (XX == x + i + 1) & (YY == y + (i + 1) // 2 + j)
    return shade


def person(T, who, x, y, look, wave=0):
    """Someone in the shallows seen from above, facing along the angle `look`. wave: a hand held out ahead, 1 or 2 pixels off."""
    k = octant(look)
    name = ('side', 'slant', 'up', 'slant')[k % 4]
    rows = FACING[who][name]
    if k in (3, 4) or k == 2:                       # drawn facing right and up: turned over for the other half
        rows = [r[::-1] for r in rows[::-1]] if k == 3 else [r[::-1] for r in rows] if k == 4 else rows[::-1]
    if k in (1, 5):                                 # facing down to the right or up to the left: shoulders from lower left to upper right
        rows = rows[::-1] if k == 1 else [r[::-1] for r in rows]
    T.sprite(rows, x - (len(rows[0]) - 1) // 2, y - (len(rows) - 1) // 2 + len(rows) - 1, DRESS[who])
    if wave:
        dx, dy = WAYS[k]
        T.dot(x + (dx > 0) + dx * 1 + (dy != 0 and dx == 0) * (wave - 1), y + (dy > 0) + dy * 1 + (dx != 0 and dy == 0) * (wave - 1), 'au_skin', 5.0)
        T.dot(x + (dx > 0) + dx * 2 + (dy != 0 and dx == 0) * (wave - 1), y + (dy > 0) + dy * 2 + (dx != 0 and dy == 0) * (wave - 1), 'au_skin', 6.0)
DRY = 8.9
PLAN = {
    True: dict(yacht=(43.0, 20.0), px=1.62, turn=-1.95, off=(8.0, 4.0), waders=(45, 49), span=5.4, round=10.0, tread=[(63, 33), (59, 41)]),
    False: dict(yacht=(39.0, 36.0), px=1.30, turn=-2.0, off=(6.5, 3.2), waders=(46, 55), span=4.8, round=8.8, tread=[(63, 40), (59, 48)]),
}
WOOD = {True: (0.200, 0.66), False: (0.205, 0.64)}  # how far across the shore's trees stand, and how far along they reach
# the ray's way: in over the flats, under the yacht, once round the waders, away down the channel. Each ray takes two loops for it, so one comes in as another leaves.
WAY = {True: ([(84, -26), (70, -12), (56, 3), (43, 20), (32, 32), (31, 44)], [(24, 60), (10, 76)]), False: ([(96, 26), (78, 29), (59, 33), (38, 37), (25, 43), (32, 55)], [(24, 62), (10, 76)])}
FIRST = 0.4375                                       # where on its way the first ray is at pose 0, in loops


def way(art):
    """The ray's way as a dense line of points at equal steps."""
    came, gone = WAY[art]
    (x, y), r = PLAN[art]['waders'], PLAN[art]['round']
    ring = [(x - 0.2 + 1.08 * r * np.cos(a), y + 0.5 + r * (0.95 if art else 0.88) * np.sin(a)) for a in np.radians([125, 85, 45, 5, -35, -75, -115, -155, -195])]
    pts = np.array(came + ring + gone, float)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    out = [pts[0]]
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    for i in range(len(pts) - 1):
        a, b, c, d = ext[i:i + 4]
        f = np.linspace(0, 1, 40)[1:, None]
        out.extend(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3))
    out = np.array(out)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])
    q = np.linspace(0, run[-1], 641)
    return np.stack([np.interp(q, run, out[:, 0]), np.interp(q, run, out[:, 1])], 1)


_STILL = {}


def trees(T, art, s, t):
    """The wooded shore from above: round crowns in clumps, each lit from the left, their long shadows on the beach."""
    edge, end = WOOD[art]
    crowns = []
    for j in range(-1, 16):
        for i in range(-1, 16):
            h = [float(_hash(i, j, q)) for q in (3, 5, 7, 11)]
            x, y = 4.3 * i + 2.6 * h[0] + (j % 2) * 2.0, 3.9 * j + 2.4 * h[1]
            xi, yi = int(np.clip(round(x), 0, 63)), int(np.clip(round(y), 0, 63))
            if x < 34 and t[yi, xi] < edge - 0.02 * h[2] - 0.10 * max(0, s[yi, xi] - end + 0.12) / 0.12:
                crowns.append((x, y, 2.1 + 1.3 * h[2], h[3]))
    wood = np.zeros((N, N), bool)
    for x, y, r, _ in crowns:
        wood |= np.hypot(XX - x, YY - y) < r
    wide = wood | shifted(wood, 1, 0) | shifted(wood, -1, 0) | shifted(wood, 0, 1) | shifted(wood, 0, -1)
    wood |= wide & (shifted(wide, 1, 0) | (XX == 0)) & (shifted(wide, -1, 0)) & (shifted(wide, 0, 1) | (YY == 0)) & shifted(wide, 0, -1)       # no pinholes
    cast = np.zeros((N, N), bool)
    for k in range(1, 6):
        cast |= shifted(wood, k, int(round(k * 0.5)))
    T.lift(cast & ~wood, -2.2)
    T.put(wood, 'au_islewood', 1.4)
    for x, y, r, h in sorted(crowns, key=lambda c: c[0] + 0.5 * c[1], reverse=True):
        u, v = (XX - x) / r, (YY - y) / r
        q = np.hypot(u, v)
        lit = -(u * SUN[0] + v * SUN[1])
        T.put(q < 1.0, 'au_islewood', whole(2.7 + 1.6 * h + 1.9 * lit - 1.0 * (q > 0.8) * (lit < 0), 2))
    return wood


def still(art):
    s, t, d = ground(art)
    T = Tones()
    slope = d - np.roll(np.roll(d, 1, 1), 1, 0)      # rising toward the shadow side: the face that looks to the sun
    slope[:, 0] = slope[0, :] = 0
    T.put(YY >= 0, 'au_tide', np.clip(d, 0, 8.7))
    T.put(d > DRY, 'au_silica', 6.4 + 0.9 * np.clip(slope, -2, 1.5) + 0.6 * (d - DRY))
    (x0, y0), (x1, y1) = PLAN[art]['tread']          # their footprints on the sand: two pairs of feet, one step longer than the other
    for i in range(6):
        f = i / 5
        side = 1 if i % 2 else -1
        T.lift((np.round(x0 + (x1 - x0) * f + side * 0.9) == XX) & (np.round(y0 + (y1 - y0) * f + side * 0.45) == YY) & T.isa('au_silica'), -2.0)
    wood = trees(T, art, s, t)
    return T, s, t, d, wood


def ripple(p, art, s, t, d):
    """The tide's ripples, in steps of the water's ramp: they drift along the current by exactly one repeat a loop."""
    cells = 3
    n = pvn(s * 15.0 - cells * p / BEATS, t * 46.0, cells, 21) - 0.5
    m = np.clip((d - 0.8) / 3, 0.25, 1) * (d < 8.6)
    if not art:                                     # nothing stirs behind the clock and the date
        m = m * np.clip(np.maximum((YY - 28) / 5, np.maximum((8 - XX) / 4, (XX - 56) / 4)), 0, 1)
    return 1.7 * n * m


# the one aboard: over to the left rail once the ray is under the keel, back to the right one when the next is due
CREWED = {**{p: 0 for p in range(6)}, 6: 1, 7: 1, **{p: 2 for p in range(8, 22)}, 22: 1, 23: 1, **{p: 0 for p in range(24, 32)}}


def rays_at(p, art):
    """Where the two rays are at a pose, each with its heading, the one that came first last."""
    line = _STILL[art][1]
    out = []
    for i in (0, 1):
        q = int(round(((p / BEATS + FIRST) % 1.0 + i) * 320))
        (x, y), (x1, y1), (x0, y0) = line[q], line[min(q + 6, 640)], line[max(q - 6, 0)]
        out.append((x, y, float(np.arctan2(y1 - y0, x1 - x0))))
    return out


# the child's run after the ray that leaves and back again, from the grown-up: columns, rows and the waving hand
RUN = {6: (5, 0, 0), 7: (4, -3, 0), 8: (1, -5, 0), 9: (-3, -4, 0), 10: (-5, 0, 1), 11: (-5, 2, 2), 12: (-5, 2, 1), 13: (-5, 0, 0), 14: (-4, -3, 0), 15: (0, -5, 0), 16: (4, -3, 0)}


def child_place(p, art):
    """The angle both waders look along, the child's place and its waving hand. While a ray is close the child keeps the grown-up between itself and the ray; when it leaves, the child runs after it, waves, and is back in time for the next."""
    wx, wy = PLAN[art]['waders']
    new, old = rays_at(p, art)
    if p in RUN:
        seen = old if p < 13 else new
    else:
        seen = min((new, old), key=lambda q: np.hypot(q[0] - wx, q[1] - wy))
    look = float(np.arctan2(seen[1] - wy, seen[0] - wx))
    if p in RUN:
        dx, dy, wave = RUN[p]
        return look, wx + dx, wy + dy, wave
    return look, int(round(wx - 5.0 * np.cos(look))), int(round(wy - 4.6 * np.sin(look))), 0


def scene(p, art):
    if art not in _STILL:
        _STILL[art] = still(art), way(art)
    T, s, t, d, wood = _STILL[art][0]
    T = T.copy()
    P = PLAN[art]
    water = T.isa('au_tide')
    T.lift(water, ripple(p, art, s, t, d))
    x, y = P['yacht']
    a, b = fine(x + P['off'][0], y + P['off'][1], P['turn'], P['px'])
    T.lift(tidy(cover(hull(a, b)) > 0.5) & ~wood, -2.0)
    for i in range(2, 9 if art else 6):                         # the anchor's line, running out from the bow through clear water
        T.lift((XX == YACHT[art][0] - i // 2) & (YY == YACHT[art][1] - i + 1), 0.9)
    rays = rays_at(p, art)
    wx, wy = P['waders']
    look, cx, cy, wave = child_place(p, art)
    T.lift((long_shadow('adult', wx, wy) | long_shadow('child', cx, cy)) & (T.step > 4.5), -2.4)
    person(T, 'child', cx, cy, look, wave)
    person(T, 'adult', wx, wy, look)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for i, (x, y, turn) in enumerate(rays):
        xi, yi = int(np.clip(round(x), 0, 63)), int(np.clip(round(y), 0, 63))
        deep = float(np.clip((7.0 - d[yi, xi]) / 6.0, 0, 1))
        ray(im, x, y, turn, P['span'], (0, 0.5, 1, 0.5)[(p + 2 * i) % 4], deep, (1.6 + 3.0 * deep, 0.9 + 1.5 * deep))
    B = Tones()
    yacht(B, art, CREWED[p])
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'channel': [(0, pk.shade('au_tide', 0.7)), (28, pk.shade('au_tide', 0.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
