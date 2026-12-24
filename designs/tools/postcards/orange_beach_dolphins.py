"""orange-beach-dolphins: afterglow over a narrow pass at Orange Beach, Alabama, a bottlenose dolphin and her calf rolling beside a small waiting boat, a child leaning out to look; a 64x64 LED panel.

The picture. We are low on the water just inside the pass and look out to the open Gulf. The sun has gone: ember and rose lie low between two arms of land, blue violet above, one bright planet at the left. On the left a jetty of
big broken rocks reaches out, wet edges lit, with the channel's steady red light on a post at its end (red is on the right hand of a boat coming in, so on the left as we look out). On the right is a low dark shore with a palm, houses
on stilts and their first windows, and the lights' broken doubles in the water. The water is deep blue-green and carries the afterglow in long level strokes. A small open skiff waits with its engine tilted up and one lamp on a staff.
In it stand a grown-up with deep brown skin in a yellow jacket and a child with brown skin in a coral life jacket.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A dolphin comes up beside the boat, breathes, and her puff of mist catches the afterglow; she rolls (the first frame is the best of the roll), beak and
brow, back and fin, tail stock, gone. Her calf rolls just ahead of her. The child leans out over the bow and points, the grown-up's hand on the back of the life jacket. Then the child looks round and up, the grown-up smiles, and both
look down again as a third dolphin, a young one, comes through nearer to us. Rings spread where each went down, and faint lines on the water drift by with the tide.

How the loop closes. Every dolphin goes under before the end and is out of sight for the rest of the loop: about six seconds for the mother, eight for the others. When one comes up again in the same place it stands for the next of a
long string of dolphins coming through with the tide, not for the same one come back. The people end in the pose they began in; the water's strokes keep their places and only breathe, and the drifting lines run a whole length.

The face. The same scene with the horizon eight rows lower, clock and date on plain blue violet, and everything that moves below row 28.

The place, from written sources: an encyclopedia, a cruising guide and an engineers' report (a pass between two jetties of piled rock, lighted beacons just inside them). The view, the houses and the boat are invented, and the road
bridge across the pass is behind us. For the dolphins, a field study and a marine park's pages: the beak comes up first, then the brow, the blowhole and the curved fin; the flukes seldom show.

Scale. The eye is 1.8 m above the water. The near dolphin cuts it 23 rows below the horizon in the art, 12 to 13 pixels to a metre: 27 px of a 2.5 m animal show, the tail being under. The boat lies at 10 pixels to a metre,
turned a little away from us, about 4 m long. The grown-up shows 15 rows above the rail and the child 11 or 12, about a third over true size, so that their faces can be read. The calf (14 px) and the young dolphin (17 px) swim nearer to
us and are drawn at about two thirds of the size that distance asks for, so that the mother stays the largest.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'orange-beach-dolphins'
FRAMES, SPEED = 48, 200
META = {"title": "Pass at Dusk", "category": "nature",
        "description": "Afterglow over the pass at Orange Beach, Alabama: a dolphin and her calf roll beside a small waiting boat, a child leans out to see them, "
                       "and the first lights are on along the shore. #alabama #dolphins #pixelart"}
# the series' light text pair, for dusk skies
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    # ---- this place
    # the afterglow: blue violet overhead (0-3), plum (4), rose (5-6), ember (7-8), the last light on the Gulf (9-10)
    'al_afterglow': pk.make_ramp(['#1C2252', '#2E3068', '#5A427E', '#B4547A', '#F0785A', '#FFB868']),
    # the pass at dusk: deep blue-green (0-4), a paler teal where the sky lies in it (5-7)
    'al_pass': pk.make_ramp(['#0A1E32', '#103448', '#1C4E60', '#386E7C', '#6E94A0', '#B0BCC0']),
    # the afterglow lying on that water: dusk violet (0-2), mauve (3-4), rose (5-6), peach (7-10)
    'al_passglow': pk.make_ramp(['#1A3050', '#46426E', '#7E4E7C', '#BE6678', '#EE8A6C', '#FFC488']),
    # a wet dolphin: blue slate (0-4), lilac grey (5-6), rose where the sky catches it (7-10)
    'al_wetdolphin': pk.make_ramp(['#121C32', '#24364E', '#42566E', '#7A7A92', '#D08E94', '#FFCEAA']),
    # wet jetty rock against the light: near black plum (0-2), violet grey (3-5), rose along the edges (7-10)
    'al_wetrock': pk.make_ramp(['#101428', '#20243E', '#3A3A58', '#66546E', '#B87478', '#FFBC8C']),
    # lamps and windows ashore
    'al_shorelamp': pk.make_ramp(['#3C2A50', '#7E4650', '#C87848', '#F8B454', '#FFDC90', '#FFF4D2']),
    # ---- from the opener
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_brass': pk.make_ramp(['#3A2236', '#74482E', '#B07C2C', '#E2AC42', '#FFD97C', '#FFF6CE']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
FINE = ('al_afterglow', 'al_pass', 'al_passglow')   # quarter steps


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

# far: the first row of the Gulf; boat: the row of the boat's waterline at the bow; roll: the rows where the near dolphin, her calf and the third one cut the water; sky: stops on al_afterglow
PLAN = {
    True: dict(far=28, boat=46, sky=[(0, 0.0), (8, 1.2), (15, 3.0), (20, 5.0), (24, 6.9), (28, 8.8)], planet=(9, 8),
               roll=(51, 59, 57), calf=31, dark=[(19, 8, 19)]),
    False: dict(far=36, boat=53, sky=[(0, 0.0), (12, 0.8), (25, 2.6), (29, 4.8), (33, 7.0), (36, 8.8)], planet=(5, 12),
                roll=(57, 62, 61), calf=34, dark=[(9, 5, 13), (11, 15, 25), (13, 1, 9), (15, 12, 24), (17, 3, 11), (18, 27, 34), (22, 10, 21)]),
}
GLOW = 26                                   # the column over which the sun went down

_STILL = {}


# ---- sky and shore

def sky(art):
    """The sun has gone: ember and rose low over the Gulf, strongest where it went down, blue violet above, one planet."""
    P = PLAN[art]
    T = Tones()
    low = np.clip((YY - (P['far'] - (14 if art else 7))) / 8.0, 0, 1)
    side = np.clip(np.abs(XX - GLOW) / 34.0, 0, 1) ** 1.3
    T.put(YY >= 0, 'al_afterglow', whole(sky_steps(P['sky'], YY) - 1.9 * side * low, 4))
    x, y = P['planet']
    T.dot(x, y, 'al_shorelamp', 10)
    return T


# the low shore across the pass, from column 44 to the edge, its last row on the horizon: p a palm and scrub pine, h H s a house on stilts in shade, light and end wall, g the dune's scrub
SHORE = ['.............pp.....',
         '...........pppp.....',
         '............pppp.hh.',
         '.....hh.....p.p.hhhh',
         '....hhhh......pshhhh',
         '....shhhh..pp.pshhhh',
         '..g.shhhhg.gpgpshhhh',
         '.gggghghggggggggghgh',
         'gggggggggggggggggggg']


def shore(art):
    """The shore and its first lamps: two windows and a porch, a window upstairs and one below, a lamp on the path and one at the water's edge."""
    f = PLAN[art]['far']
    T = Tones()
    T.sprite(SHORE, 44, f, dict(p=('al_pine', 1.2), g=('al_pine', 0.4), h=('al_wetrock', 1.6), s=('al_wetrock', 3.6)))
    lamps = [(50, f - 3, 7.4), (51, f - 3, 6.6), (53, f - 1, 6.0), (62, f - 5, 6.4), (61, f - 2, 8.4), (56, f - 1, 8.8), (46, f, 7.6)]
    for x, y, s in lamps:
        T.dot(x, y, 'al_shorelamp', s)
    return T


# the jetty from the left edge, its first row three above the horizon: broken boulders, L l their wet tops in the afterglow, m d the faces in shade, k the cracks between
JETTY = ['.LLL...............',
         'LmmmLl.............',
         'mmmddkLLL..........',
         'mmdddkmmmLl........',
         'ddddkkmmddkLLl.....',
         'kkkkLLLddkmmmdkLL..',
         'LLLkLmmmLlkddkmmdl.',
         'mmmLkmmmddkLLLkddkk',
         'mmmmdkddddkmmmdkk..',
         'mddddkkddkkddddk...',
         'kddkkLLLkkkkkk.....',
         'LLkkLmmmdk.........',
         'mmmLkmdddk.........',
         'mmddkkddk..........',
         'dddkkkk............',
         'kkkk...............']


def jetty(art):
    """A dark jetty of big broken rocks reaching out from the left; at its end a post with the channel's steady red light."""
    f = PLAN[art]['far']
    T = Tones()
    T.sprite(JETTY, 0, f + 12, dict(L=('al_wetrock', 7.0), l=('al_wetrock', 5.0), m=('al_wetrock', 3.0), d=('al_wetrock', 1.8), k=('al_wetrock', 0.4)))
    T.put(box(14, f - 8, 14, f + 2), 'al_wetrock', 1.0)
    T.put(box(14, f - 10, 15, f - 9), 'al_cloth_red', 6.4)
    return T


# ---- the water

def runs(on):
    """Level strokes only: gaps under three pixels are filled and strokes under three taken out."""
    for fill in (True, False):
        for y in range(N):
            x = 0
            while x < N:
                e = x
                while e < N and on[y, e] == on[y, x]:
                    e += 1
                if on[y, x] != fill and e - x < 3 and x > 0 and e < N:
                    on[y, x:e] = fill
                x = e
    return on


def water(art, p):
    """The tide coming in: deep blue-green with the ember lying on it in long level strokes, broad under the light and thinner to the sides. The strokes keep their places and only breathe; faint slick lines drift with the current."""
    P = PLAN[art]
    f = P['far']
    d = YY - f                                                       # rows below the horizon
    t = np.clip(d / 34.0, 0, 1)
    turn = 2 * np.pi * p / BEATS
    base = np.interp(d, [0, 2, 8, 18, 35], [5.4, 4.4, 3.4, 2.3, 1.4]) + 1.0 * (vn(XX / (6 + 6 * t), YY / 1.0, 1.0, 21) - 0.5)
    # slicks carried along by the tide, 16 or 32 pixels a loop
    run = np.where(d < 10, 16, 32)
    line = pvn((XX - run * p / BEATS) / 4.0, np.floor(YY / 2.0) * 3.7, 8 if art else 8, 23)
    base = base + 1.6 * np.clip((line - 0.64) / 0.2, 0, 1) * (d > 3)
    im = colours('al_pass', whole(np.clip(base, 0.4, 7), 4))
    # the ember
    mid = np.interp(d, [0, 8, 18, 35], [GLOW, 20, 19, 27])
    wide = np.interp(d, [0, 4, 12, 24, 35], [25, 21, 21, 20, 17])
    under = np.clip(1.3 - np.abs(XX - mid) / wide, 0, 1)
    n = 0.7 * vn(XX / 10.0, YY / 1.0, 1.0, 31) + 0.3 * vn(XX / 3.8, YY, 1.0, 33)
    gap = 0.34 * (vn(0 * XX, YY, 1.0, 37) > 0.58) * np.clip((d - 5) / 6.0, 0, 1)                   # whole rows where the blue-green comes through
    k = 0.92 * under + 1.25 * (n - 0.5) - 0.26 * t - gap - 0.10
    for x, y, wx, wy, up in ((15, P['roll'][0] - 4, 15.0, 5.0, 0.42), (24, P['roll'][0] - 2, 7.0, 2.6, 0.6), (P['calf'] + 6, P['roll'][1] - 2, 9.0, 2.4, 0.75)):          # the dolphins show dark against the light
        k = k + up * np.exp(-((XX - x) / wx) ** 2 - ((YY - y) / wy) ** 2)
    glow = np.interp(d, [0, 3, 9, 20, 35], [7.6, 7.2, 6.5, 5.5, 4.0]) + 1.8 * (n - 0.5) + 0.25 * np.round(2 * np.sin(turn + 9 * vn(XX / 9.0, YY, 1.0, 35))) / 2
    for dy, x0, x1 in P['dark']:                                     # a few dark troughs between the strokes, or the lit water is one slab
        k = np.where((YY == f + dy) & (XX >= x0) & (XX <= x1), 0.0, k)
    on = runs(k > 0.30)
    edge = ((k > 0.17) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on
    im[on] = colours('al_passglow', whole(np.clip(glow, 0, 9.4), 4))[on]
    im[edge] = colours('al_passglow', whole(np.clip(glow - 2.6, 0.4, 9), 4))[edge]
    # the lights ashore, broken into short dashes
    for x, dy, half, step in ((47, 2, 0, 5.0), (46, 4, 1, 3.6), (51, 3, 1, 4.6), (56, 2, 1, 5.4), (57, 5, 1, 3.8), (61, 3, 1, 5.0), (62, 6, 1, 3.6)):
        T_ = (np.abs(XX - x - 0.5) <= half + 0.4) & (YY == f + dy)
        im[T_] = colours('al_shorelamp', np.array(step))
    for dy, k2 in ((5, 0.5), (8, 0.35)):                              # the red light
        m = box(14, f + dy, 15, f + dy)
        im[m] = colours('al_cloth_red', np.array(8.0 * k2 + 1.0))
    return im


# ---- dolphins

# Three dolphins, each drawn by hand pose by pose, the last row in the water: (first column from the animal's own zero, rows).
# D wet dark back, R r the sky along it, m flank, p throat and belly, F f the fin, k the eye, d the beak
MOTHER = {
    -6: (11, ['..RRr....',
              '.DDDDdbbb',
              'DDDmmdddd']),
    -5: (6, ['.....rRRr......',
             '...DDDDDDR.....',
             '..DDDDDkDDdbbbb',
             '.DDDmmmmmmddddd',
             'DDDmmmppppp....',
             'DDmmmpppp......']),
    -4: (4, ['........rRRr......',
             '.....DDDDDDDR.....',
             '...DDDDDDDDDDR....',
             '..DDDDDDDDkDDD....',
             '.DDDDmmmmmmmmdbbbb',
             'DDDDmmmmmmpppddddd',
             'DDmmmmmppppppp....']),
    -3: (2, ['..f....................',
             '...FF......rRRr........',
             '...FFFr.DDDDDDDRr......',
             '..DDFFDDDDDDDDDDDR.....',
             '.DDDDDDDDDDDDDDDDDR....',
             'DDDDDDDDDDDDDDDkDDD....',
             'DDDDmmmmmmmmmmmmmmdbbbb',
             'DDDmmmmmmmmmppppppddddd',
             'DDmmmmmmmmmpppppppp....']),
    -2: (2, ['.....f..................',
             '......FF................',
             '......FFFr..............',
             '......FFFFrRRRr.........',
             '...rDDFFFDDDDDDRRr......',
             '.rDDDDDDDDDDDDDDDDDR....',
             'DDDDDmmmmmmmmmmDkDDD....',
             'DDDmmmmmmmmmmmmmmmmdbbbb',
             'DDmmmmmmmmppppppppmddddd',
             '.Dmmmmmmmpppppppppp.....']),
    0: (1, ['.........f.................',
            '..........FF...............',
            '..........FFFr.............',
            '..........FFFFr............',
            '......rDDDFFFFFDRRr........',
            '...rDDDDDDDDDDDDDDDRr......',
            '.rDDDDDDDDDDDDDDDDDDDR.....',
            '.DDDDDmmmmmmmmmmmmDkDDD....',
            'DDDDmmmmmmmmmmmmmmmmmmdbbbb',
            'DDmmmmmmmmmppppppppppmddddd',
            '.Dmmmmmmmpppppppppppp......']),
    1: (3, ['..........f...............',
            '...........FFr............',
            '...........FFFr...........',
            '...........FFFFr..........',
            '......rDDDDFFFFFDDRr......',
            '...rDDDDDDDDDDDDDDDDDRr...',
            '.rDDDDDDDDDDDDDDDDDDDDDR..',
            '.DDDDDmmmmmmmmmmmmmDDDDDR.',
            'DDDDmmmmmmmmmmmmmmmmkDDDDr',
            'DDmmmmmmmmppppppppmmmmmDdd']),
    2: (6, ['...........ff..........',
            '............FFr........',
            '............FFFr.......',
            '......rDDDDDFFFFDRr....',
            '...rDDDDDDDDDDDDDDDRr..',
            '.rDDDDDDDDDDDDDDDDDDDR.',
            '.DDDDDDDDDDDDDDDDDDDDDr',
            'DDDDmmmmmmmmmmmmmDDDDDD',
            'DDmmmmmmmmmmmmmmmmmDDDD']),
    3: (6, ['...............ff.....',
            '................FFr...',
            '....rRRDDDD.....FFFr..',
            '..DDDDDDDDDDDDDDFFFDr.',
            '.DDDDDDDDDDDDDDDDDDDDr',
            'DDDDmmmmmmmmmDDDDDDDDD',
            'DDmmm...mmmmmmmmDDDDD.']),
    4: (8, ['...rRRDDD.......',
            '..DDDDDDDDDr....',
            '.DDDDDDDDDDDDDr.',
            'DDDmm..mmmDDDDDD']),
    5: (13, ['r..rRDDD...',
             'DDDDDDDDDDr',
             '.D...mmDDDD']),
}
MOTHER[-1] = (0, MOTHER[0][1])
CALF = {
    0: (0, ['....rRr.....',
            '..DDDDDR....',
            '.DDDDkDDdbbb',
            'DDDmmmmmdddd',
            'DDmmppppp...']),
    1: (1, ['..f...........',
            '...FFrRRr.....',
            '..DFFDDDDR....',
            '.DDDDDDkDDdbbb',
            'DDDmmmmmmmdddd',
            'DDmmmppppp....']),
    2: (3, ['....f........',
            '.....FFr.....',
            '...DDFFDDRr..',
            '.DDDDDDDDDDR.',
            'DDDmmmmmmkDDd']),
    3: (5, ['......fr..',
            '..rRD.FFr.',
            '.DDDDDDFDr',
            'DDmm.mmDDD']),
    4: (8, ['.rRD...',
            'DDDDDDr',
            'D...mDD']),
}
THIRD = {
    0: (0, ['.....rRr.....',
            '...DDDDDR....',
            '..DDDDkDDdbbb',
            '.DDDmmmmmdddd',
            'DDDmmppppp...']),
    1: (0, ['...f.............',
            '....FF..rRr......',
            '....FFrDDDDRr....',
            '..DDFFDDDDDDDR...',
            '.DDDDDDDDDDkDD...',
            'DDDmmmmmmmmmmdbbb',
            'DDmmmmmmppppddddd']),
    2: (1, ['......f...........',
            '.......FF.........',
            '.......FFFr.......',
            '...rDDDFFFFDRr....',
            '.DDDDDDDDDDDDDDr..',
            'DDDDDDDDDDDDDDDDR.',
            'DDDmmmmmmmmmmkDDDd']),
    3: (4, ['.........ff...',
            '..rRD.....FFr.',
            '.DDDDDDD.DFFDr',
            'DDDDDDDDDDDDDD',
            'DDmmm..mmmmDDD']),
    4: (7, ['..rRD...',
            '.DDDDDDr',
            'DDD..mDD']),
}
WET = dict(D=('al_wetdolphin', 1.8), m=('al_wetdolphin', 3.6), p=('al_wetdolphin', 5.0), d=('al_wetdolphin', 3.8), b=('al_wetdolphin', 1.6), F=('al_wetdolphin', 1.4), f=('al_wetdolphin', 1.4), r=('al_wetdolphin', 7.0), R=('al_wetdolphin', 9.0), k=('al_wetdolphin', 0.0))


def lay_dolphin(T, sprites, q, x, row):
    """One pose of a dolphin whose zero is column x, cutting the water at `row`; broken bright water at both ends of what shows."""
    if q not in sprites:
        return
    dx, rows = sprites[q]
    T.sprite(rows, x + dx, row, WET)
    last = rows[-1]
    on = [i for i, c in enumerate(last) if c != '.']
    for i, s in ((on[0], -1), (on[-1], 1)):
        T.dot(x + dx + i + s, row, 'al_passglow', 8.0)
        T.dot(x + dx + i + 2 * s, row, 'al_passglow', 6.0)


def rings(im, row, cx, age, wide, life=17.0):
    """What a dolphin leaves: one broken ring, lit in front and dark behind, widening and carried a little to the right by the tide."""
    if not 2 <= age < life:
        return
    fade = float(np.clip((life - age) / 8.0, 0, 1))
    r = wide * (0.45 + 0.055 * age)
    x = cx + 0.25 * age
    e = np.hypot(XX - x, (YY - row) * 4.4)
    part = vn(np.arctan2(YY - row, XX - x) * 2.2 + 9, 0 * XX, 1.0, 71) > 0.30
    part &= np.abs(XX - x) < 0.80 * r                               # only its near and far sides: a whole flat ring's ends are letters
    lit = im[..., 0] > im[..., 2]                                   # where the ring runs over the ember, and where over the dark
    for on, over_lit, over_dark, k in (((e < r - 0.9) & (e > r - 3.0), ('al_passglow', 3.4), ('al_pass', 1.0), 0.45), (np.abs(e - r) < 0.9, ('al_passglow', 8.6), ('al_pass', 5.6), 0.7)):
        for m, (name, step) in ((on & part & lit, over_lit), (on & part & ~lit, over_dark)):
            im[m] = im[m] * (1 - k * fade) + colours(name, np.array(step)) * k * fade


# a dolphin's breath: one bushy fan, up over two poses, held, then thinning as the breeze takes it back; o strong, x middling, v faint
PUFF = {
    0: ['.v.x..', '.vxxv.', '..oox.', '..oo..', '...o..'],
    1: ['.vvxv...', 'vxxoxxv.', 'xxoooxxv', '.xooooxv', '.vxooox.', '..xooo..', '...ooo..'],
    2: ['..vxv.....', 'vxxxxvvv..', 'xxoxxxxxv.', 'xoooxoxxxv', 'vxooooooxx', '.xxoooooxv', '..vxoooox.', '...xoooo..', '....ooox..'],
    3: ['.vvv..vv..', 'vxxxvvxxv.', 'xxoxxxxxxv', 'vxxxooxxxv', '.vxxxoxxv.', '..vxxxxv..', '....vxv...'],
    4: ['.vvv..v...', 'vvxxvvvvv.', 'vxxxvxxvv.', '.vvvxxvv..', '...vvv....'],
    5: ['.vv...v...', 'vvvv.vvv..', '..vvvv....'],
}


def blow(im, x, y, age, small=False):
    """Lay the breath over the picture, its foot at the blowhole (x, y)."""
    if age not in PUFF or (small and age > 3):
        return
    rows = PUFF[age]
    if small:
        rows = [r[1:] for r in rows[1::2]]
    foot = {0: 0, 1: 0, 2: 0, 3: 1, 4: 3, 5: 5}[age]
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            X, Y = x - 4 + i + (small or age == 0) - age // 3, y - foot - len(rows) + 1 + j
            if c != '.' and 0 <= X < N and 0 <= Y < N:
                k = {'o': 0.85, 'x': 0.6, 'v': 0.32}[c]
                im[Y, X] = im[Y, X] * (1 - k) + colours('al_wetdolphin', np.array(9.8 - 0.25 * j)) * k


# ---- the boat and the people in it

# all face left. The child, brown skin, black hair in one puff, a coral life jacket over a pale blue shirt: head bent to look down (down), level (out), turned up to the grown-up behind (up)
CHILD = {
    'down': ['....hhhh...',
             '..hhhhhhhH.',
             '.hhhhhhhhhH',
             '.SShhhhhhhh',
             'gSSShehh.h.',
             'gSkSshh....',
             'GSSSSh.....',
             '.gmSs......'],
    'turn': ['...hhhh...',
             '.Hhhhhhh..',
             'hhhhhhhSS.',
             'hhhhhhSSSg',
             'hh.heSSkSg',
             '...hfSSSSG',
             '....sSmmg.',
             '.....SSg..'],
}
CHILD_INK = dict(h=('al_hair', 0.8), H=('al_hair', 3.0), s=('al_skin', 3.2), S=('al_skin', 4.4), g=('al_skin', 6.0), G=('al_skin', 5.4), e=('al_skin', 3.4), k=('al_hair', 0.0), m=('al_skin', 2.6))
# the grown-up: deep brown skin, short black curls
GROWN = {
    'down': ['..HhHhh..',
             '.Hhhhhhh.',
             '.SShhhhhh',
             'gSSSShhhh',
             'gSSSSehhh',
             'gSkSSfhh.',
             'GSSSSshh.',
             '.gmSSss..',
             '..gSSss..'],
    'smile': ['..HhHhh..',
              '.Hhhhhhh.',
              '.SShhhhhh',
              'gSSSShhhh',
              'gSkSSehhh',
              'gSSSSfhh.',
              'GSSmSshh.',
              '.gmSSss..',
              '..gSSss..'],
}
GROWN_INK = dict(h=('al_hair', 0.6), H=('al_hair', 3.2), s=('al_skin', 1.9), S=('al_skin', 2.9), g=('al_skin', 4.8), G=('al_skin', 4.0), e=('al_skin', 2.3), f=('al_skin', 1.4), k=('al_hair', 0.0), m=('al_skin', 1.6))


def boat(T, art):
    """A small open skiff seen from its bow quarter, bow to the left, waiting with its engine tilted up."""
    w = PLAN[art]['boat']
    rail = np.round(curve([(21, w - 9), (26, w - 8), (34, w - 7), (45, w - 7), (55, w - 7)], XX))
    back = np.round(curve([(21, w - 9), (30, w - 10), (54, w - 9)], XX))
    foot = np.round(curve([(21, w - 8), (23, w - 4), (27, w), (40, w), (55, w - 1)], XX))
    inside = (XX >= 22) & (XX <= 55) & (YY >= back) & (YY < rail)
    T.put(inside, 'al_cloth_white', 0.6)
    T.put(inside & (YY == back), 'al_cloth_white', 3.4)
    hull = (XX >= 21) & (XX <= 55) & (YY >= rail) & (YY <= foot)
    T.put(hull, 'al_cloth_white', whole(3.6 - 0.35 * (YY - rail) - 0.02 * (XX - 21), 2))
    T.put(hull & (YY == rail), 'al_cloth_white', 6.0)
    T.put(hull & (YY == rail + 2), 'al_cloth_teal', 3.0)
    T.put(hull & (YY == foot) & (XX > 26), 'al_cloth_teal', 1.2)
    # the engine, tilted up over the stern: cowling, leg, propeller clear of the water
    T.sprite(['.cccc....',
              'cCCCCc...',
              'cCCCCCk..',
              'kkkkkkk..',
              '..kkgg...',
              '...kggg..',
              '....kggg.',
              '.....kgg.',
              '....bbkgg',
              '......b.g'], 54, w - 4, dict(c=('al_cloth_white', 2.6), C=('al_cloth_white', 3.8), k=('al_iron', 2.4), g=('al_iron', 4.6), b=('al_brass', 3.4)))
    # one steady lamp on a short staff at the stern
    T.put(box(51, w - 14, 51, w - 9), 'al_iron', 4.0)
    T.put(box(50, w - 16, 51, w - 15), 'al_shorelamp', 9.6)
    return T


def double(im, art):
    """What the boat leaves on the water below it: a dark broken mirror of its hull, and its lamp in short level dashes."""
    w = PLAN[art]['boat']
    for j, (a, b, k) in enumerate(((29, 55, 0.62), (33, 56, 0.55), (34, 50, 0.45), (38, 55, 0.3), (36, 44, 0.2))):
        m = box(a, w + 1 + j, b, w + 1 + j) & (vn(XX / 4.0, YY, 1.0, 91) > 0.12 * j)
        im[m] = im[m] * (1 - k) + colours('al_pass', np.array(0.8)) * k
    for y, a, b, k in ((3, 49, 52, 6.4), (6, 50, 52, 5.4), (9, 48, 50, 4.4), (13, 50, 52, 3.4)):
        m = box(a, w + y, b, w + y)
        im[m] = colours('al_shorelamp', np.array(k))


def tilt(T, rows, x, y, name):
    """A piece of clothing given row by row: (first column, last column, step) from row y down, both from column x."""
    for j, (a, b, st) in enumerate(rows):
        T.put(box(x + a, y + j, x + b, y + j), name, st)


def people(T, art, st):
    w = PLAN[art]['boat']
    r = w - 7                                                       # the near rail
    # the grown-up stands amidships, a hand on the back of the child's life jacket
    tilt(T, [(36, 43, 5.4), (35, 44, 5.0), (35, 45, 4.4), (35, 45, 4.0), (35, 45, 3.6), (35, 45, 3.4)], 0, r - 6, 'al_cloth_yellow')
    T.put(box(43, r - 5, 45, r - 1), 'al_cloth_yellow', 2.6)
    T.sprite(GROWN[st['grown']], 34, r - 7, GROWN_INK)
    up = st['child'] == 'turn'
    if up:                                                          # upright, turned to the grown-up
        tilt(T, [(25, 30, 5.6), (24, 31, 5.4), (24, 32, 5.0), (24, 32, 4.4)], 0, r - 4, 'al_cloth_red')
        T.put(box(25, r - 2, 31, r - 2), 'al_cloth_white', 5.0)
        T.sprite(CHILD['turn'], 23, r - 5, CHILD_INK)
        arm = ((24, r - 4), (23, r - 4), (23, r - 3), (22, r - 3), (22, r - 2), (21, r - 2), (21, r - 1))
        hand = ((20, r - 1), (19, r))
    else:                                                           # leaning out over the bow
        tilt(T, [(25, 30, 5.6), (24, 32, 5.6), (25, 33, 5.2), (26, 34, 4.6), (27, 34, 4.2)], 0, r - 4, 'al_cloth_red')
        T.put(box(26, r - 2, 33, r - 2), 'al_cloth_white', 5.0)
        T.sprite(CHILD['down'], 20, r - 4, CHILD_INK)
        arm = ((24, r - 3), (23, r - 2), (23, r - 3), (22, r - 2), (21, r - 1), (22, r - 1), (20, r), (21, r))
        hand = ((19, r + 1), (18, r + 1))
    for x, y in arm:
        T.dot(x, y, 'al_cloth_teal', 7.4)
    for x, y in hand:
        T.dot(x, y, 'al_skin', 4.4)
    # the arm to the jacket
    for x, y, k in ((36, r - 4, 6.2), (35, r - 4, 6.2), (35, r - 3, 5.0), (34, r - 3, 6.0), (36, r - 3, 5.0)):
        T.dot(x, y, 'al_cloth_yellow', k)
    T.put(box(32, r - 3, 33, r - 2), 'al_skin', 3.8)


# ---- the story, pose by pose

NEXT = 14                                   # the pose in which the third dolphin comes up


def story(p):
    return dict(child='turn' if 8 <= p <= 11 else 'down', grown='smile' if 9 <= p <= 12 else 'down')


def scene(p, art):
    P = PLAN[art]
    if art not in _STILL:
        back = np.zeros((N, N, 3))
        sky(art).lay(back)
        S = shore(art)
        _STILL[art] = back, S, jetty(art)
    back, S, J = _STILL[art]
    im = back.copy()
    sea = water(art, p)
    wet = YY >= P['far']
    im[wet] = sea[wet]
    S.lay(im)
    J.lay(im)
    a, b, c = P['roll']
    q = (p + 16) % BEATS - 16                                       # poses from the best of the near dolphin's roll, -16..15
    rings(im, a, 22, q - 4, 24)
    rings(im, b, P['calf'] + 9, q - 5, 13, 12.0)
    rings(im, c, 20, p - NEXT - 5, 15, 13.0)
    double(im, art)
    T = Tones()
    boat(T, art)
    people(T, art, story(p))
    T.lay(im)
    T = Tones()
    if -5 <= q <= 0:
        blow(im, 13, a - 6, q + 5)
    lay_dolphin(T, MOTHER, q, 0, a)
    lay_dolphin(T, CALF, q, P['calf'], b)
    if 0 <= p - NEXT <= 3:
        blow(im, 14, c - 5, p - NEXT, True)
    lay_dolphin(T, THIRD, p - NEXT, 8, c)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_afterglow', i / 10))) for t in TEXT_LIGHT for i in range(0, 28)) >= 4.55
    skies = {'afterglow': [(y, pk.shade('al_afterglow', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
