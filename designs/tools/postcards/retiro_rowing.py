"""retiro-rowing: two friends have one oar each, one of them watches the ducks instead, and the boat goes round; Spain, 15 February 2029, on a 64x64 LED panel.

The picture. The great lake in Madrid's Retiro park at noon on a bright winter Sunday: green water, small blue hire boats, bare trees and evergreens on the far bank, and one wing of a curved colonnade of pale stone that sweeps back and leaves the picture before its middle. The view is to the east, so the noon sun stands outside the picture at the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two friends sit one behind the other with their backs to the bow, each with one oar. The one in the red jumper rows with might, frowning. The one behind, in violet, has let the oar trail and looks at three ducks, so the boat turns on the spot and the ducks follow the stern in a neat line. The rower keeps looking at the colonnade that goes by again.
When the boat has come round, the friend laughs, takes the oar, and both pull together: the boat goes straight, the ducks in tow. Then the ducks catch the friend's eye once more, the oar trails, and the boat begins to turn.

How the loop closes. The ducks swim out of the way to the front, wait, look round at each other as the boat comes about, and as the stern passes they fall in behind it one after another: the first picture again. Boat and ducks both go round once a loop and always forward; nothing leaves the picture and nothing jumps.

The face. The far bank lies on row 35 instead of 24, the colonnade is lower and there are evergreens only, no bare trees, so clock and date have plain blue sky and the dark text pair; nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (Wikipedia on the monument to Alfonso XII; the city's tourist office and the city newspaper on the lake). The design of the colonnade won the competition of 1902; its architect died in 1919; another finished it, and it was opened in 1922. The monument is 86 m long and stands on the lake's east side. The lake is 280 m by 140 m and at most about 1.8 m deep; about a hundred rowing boats are for hire, for up to four people each.

Sizes. 11 px to the metre at the near boat: 3.6 m long and 1.5 m wide, 40 px side on and about 17 end on. The boats further off are 15 and 9 px. A duck is 11 px long.

Where it departs from them. Heads are drawn more than three times and ducks nearly twice as large as the boat's scale would make them, so that faces can be read. The rider's monument in the middle of the colonnade, its statues and lions are left out, and the wing has fewer columns, set further apart. The boats carry no numbers. A boat rowed on one side turns in a wider ring than this.

Helpers: `View` (a boat kept in metres, turned by its heading and looked down on), `hull_back`, `hull_front`, `rim`, `oar`, `draw_oar`, `sitter`, `arm`, `head` with `HEADS` (five sides of two heads, mirrored to eight directions), `ducks` with `DUCK`, `colonnade`, `bare_tree`, `crown`, `lake`, `others`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'retiro-rowing'
FRAMES, SPEED = 48, 200
META = {"title": "Rowing in the Retiro", "category": "creative",
        "description": "Bright winter noon on the lake of the Retiro park in Madrid. Two friends have one oar each; one of them watches the ducks instead, so the little blue boat goes round and round, and the ducks fall in behind. "
                       "#madrid #rowing #pixelart"}
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_parklake': pk.make_ramp(['#0E2C34', '#1B4C48', '#33745A', '#5F9C6E', '#A8D09A', '#F4FAE0']),      # ~green park lake at noon: bottle green (0-2), green (4-5), pale sunlit green (7-8), glint (10)
    'sp_boatblue': pk.make_ramp(['#14204E', '#24458A', '#3B72BC', '#6FA3DA', '#B4D5EE', '#F4FAFA']),      # hired rowing boats: navy shade (0-2), blue (4-5), sunlit pale blue (7-8), glint (10)
    'sp_noonstone': pk.make_ramp(['#4A4468', '#766E90', '#A69AA6', '#D2C2B2', '#F0E2C6', '#FFF8E4']),      # pale stone in noon sun: violet shade (0-3), warm grey (4-5), cream (7-10)
    'sp_mallard': pk.make_ramp(['#0A1C28', '#124438', '#1E7050', '#44A06C', '#98D0A0', '#E8F6DC']),      # a drake's glossy head: blue black (0-1), bottle green (3-5), sheen (7-8)
    'sp_duckgrey': pk.make_ramp(['#2C3444', '#535C68', '#7C858C', '#A6ACAC', '#CED0C8', '#F6F2E4']),      # a drake's grey flank: slate (0-2), grey (4-5), silver (7-10)
    'sp_henduck': pk.make_ramp(['#2A1C20', '#54382C', '#855E3E', '#B48C5C', '#DCBE8E', '#F6E6C6']),      # a hen mallard: dark streaks (0-2), brown (4-5), buff (6-8)
    'sp_copperhair': pk.make_ramp(['#3A1626', '#6C2A24', '#A24A28', '#D07638', '#F0AC68', '#FFE2B4']),      # copper hair: wine shade (0-2), copper (4-5), sheen (7-8)
    # ---- the series' own, unchanged
    'sp_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'sp_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'sp_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'sp_orangeleaf': pk.make_ramp(['#0C2426', '#164236', '#2A6640', '#4E8E4A', '#8CB866', '#DCE8A8']),
    'sp_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'sp_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('sp_clearmorning',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# shore: the row of the far waterline; at: the middle of the boat's round; ring: the ducks' round, half its width and height; px: pixels to the metre; tilt: how much of a depth is seen as height
PLAN = {True: dict(shore=24, at=(32.3, 47.2), ring=(26.5, 10.6), px=11.0, tilt=.42),
        False: dict(shore=35, at=(31.7, 51.6), ring=(26.5, 7.6), px=10.6, tilt=.33)}
SKY = {True: [(0, 2.2), (10, 3.8), (18, 5.2), (24, 6.4)], False: [(0, 2.95), (12, 3.2), (24, 3.9), (29, 5.2), (35, 6.4)]}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


def stroke(T, a, b, name, step):
    """A line one pixel thick."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) + .5) or 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- the far shore
def crown(T, x, y, rx, ry, name, v, seed):
    """An evergreen's crown: ragged, lit from the right."""
    r = np.hypot((XX - x) / rx, (YY - y) / ry) + .55 * (vn(XX / 2.1, YY / 1.7, 1.0, seed) - .5)
    on = r < 1
    T.put(on, name, whole(v + 1.5 * (XX - x) / rx * .7 - 1.3 * (YY - y) / ry * .7 + 2.0 * (vn(XX / 1.7, YY / 1.2, 1.0, seed + 1) - .5), 2))


def bare_tree(T, x, foot, tall, seed, v=3.6):
    """A bare plane or chestnut in winter: forks that rise and fan out, thinner and paler toward the tips."""
    def grow(x0, y0, a, long, depth, n):
        x1, y1 = x0 + np.sin(a) * long, y0 - np.cos(a) * long
        tone = v + 1.0 * (3 - depth)
        stroke(T, (x0, y0), (x1, y1), 'sp_bark', tone)
        if depth == 3:
            stroke(T, (x0 + 1, y0), (x1 + 1, y1), 'sp_bark', tone + 1.6)
        if depth:
            for i, d in enumerate((-.50, -.05, .46) if depth == 3 else (-.34, .30)):
                h = float(_hash(n * 3 + i, depth, seed))
                grow(x1 + (depth == 3 and d > 0), y1, a * .85 + d + .24 * (h - .5), tall * (.30 if depth == 3 else .20) * (.8 + .4 * h), depth - 1, n * 3 + i + 1)
    grow(x, foot, .03, tall * .42, 3, 1)


def colonnade(T, art):
    """One wing of a half ring of columns, its open side toward the lake: the near end stands at the left, the wing sweeps back to the right and leaves the picture before its middle."""
    H = PLAN[art]['shore']
    k = 1.0 if art else .60
    left, width = (17, 58) if art else (15, 60)
    # along the wing, a is the angle from the middle of the ring; each point has a column, a foot row and a height
    A = np.linspace(0, 1.18, 200)
    X = left + width * (1 - np.sin(A) / np.sin(1.18))
    far = (np.cos(A) - np.cos(1.18)) / (1 - np.cos(1.18))                      # 0 at the near end, 1 at the back
    foot = H - 2.2 * k * far - (2.4 if art else 1.6)
    high = (17.0 - 9.6 * far) * k if art else 8.6 - 3.0 * far
    o = np.argsort(X)
    ft, hi, fr = (np.interp(XX, X[o], q[o]) for q in (foot, high, far))
    top = np.round(ft - hi)
    ft = np.round(ft)
    on = XX >= left
    beam = 3 if art else 2
    lit = 7.2 - 1.5 * fr
    T.put(on & (YY >= top + beam) & (YY < ft), 'sp_violetshade', whole(3.4 + .8 * (vn(XX / 2.5, YY / 5.0, 1.0, 5) - .5) + 1.2 * (YY - top) / 14.0, 2))
    # columns stand at even angles, so they crowd together toward the near end; each has its own share of sun
    for i, a in enumerate(np.arange(.03, 1.1, .092)):
        x = int(round(float(left + width * (1 - np.sin(a) / np.sin(1.18)))))
        if x > 63:
            continue
        v = float(lit[0, min(x, 63)]) - [0, .7, .2, 1.1, .4, .9, 0, 1.3, .3, .8, .1, .6][i % 12]
        rows = (YY >= top) & (YY < ft)
        T.put(rows & (XX == x) & (YY >= top + beam), 'sp_noonstone', v - 1.6)
        T.put(rows & (XX == x + 1) & (YY >= top + beam), 'sp_noonstone', v)
    T.put(on & (YY >= top) & (YY < top + beam), 'sp_noonstone', whole(lit - .4 - 1.6 * (YY == top + beam - 1), 2))
    T.put(on & (YY == top), 'sp_noonstone', whole(lit + .7, 2))
    T.put(box(left - 1, 0, left + 2, H) & (YY >= top[0, left] - 1) & (YY < ft[0, left]), 'sp_noonstone', whole(6.6 - 1.4 * (XX == left - 1) + .9 * (XX == left + 2) - 1.0 * (YY == top[0, left] + 2), 2))      # the pier at its end
    steps = (XX >= left - 3) & (YY >= ft) & (YY <= H)                          # steps go down to the water
    T.put(steps, 'sp_noonstone', whole(6.4 - .5 * fr - 1.5 * ((YY - ft) % 2 == 1), 2))


def shore(T, art):
    H = PLAN[art]['shore']
    T.put(YY <= H, 'sp_clearmorning', whole(sky_steps(SKY[art], YY), 4))
    if art:
        for q in ((26, 13, 7, 8, 11), (38, 12, 8, 6, 12), (48, 13, 7, 8, 13), (60, 11, 8, 7, 14)):
            crown(T, *q[:4], 'sp_corkoak', 4.6, q[4])
    else:
        for q in ((24, 32, 7, 5, 11), (36, 32, 8, 4, 12), (47, 32, 7, 4.5, 13), (60, 29, 6, 8, 14)):
            crown(T, *q[:4], 'sp_corkoak', 4.6, q[4])
    colonnade(T, art)
    # the bank at the left: evergreens and bare trees before the end of the wing
    T.put((YY <= H) & (YY >= H - 4 - 2.5 * vn(XX / 4.0, 0 * XX, 1.0, 41)) & (XX < 19), 'sp_orangeleaf', whole(3.4 + 1.8 * (vn(XX / 1.8, YY / 1.3, 1.0, 42) - .3), 2))
    if art:
        crown(T, 3, 12, 6, 10, 'sp_corkoak', 4.2, 15)
        bare_tree(T, 12, 23, 24, 33, 3.0)
        bare_tree(T, 51, 23, 25, 39, 3.0)
        crown(T, 60, 20, 4, 4, 'sp_orangeleaf', 4.0, 17)
    else:
        crown(T, 2, 25, 6, 11, 'sp_corkoak', 4.2, 15)
        crown(T, 49.5, 29, 4.2, 3.2, 'sp_corkoak', 3.6, 19)
        T.put(box(49, 32, 50, 35), 'sp_bark', 3.0)
        crown(T, 61, 33, 4, 2.6, 'sp_orangeleaf', 4.0, 17)
    T.put((YY == H) & (XX < 19), 'sp_noonstone', 4.6)
    T.put(YY == H + 1, 'sp_noonstone', whole(2.4 + .8 * vn(XX / 3.0, 0 * XX, 1.0, 43), 2))


def lake(T, art):
    H = PLAN[art]['shore']
    d = YY - H - 1
    on = d > 0
    far = np.clip(d / (62.0 - H), 0, 1)
    wave = vn(XX / (3.0 + 7 * far), d / (.7 + .9 * far), 1.0, 51) - .5
    T.put(on, 'sp_parklake', whole(5.7 - 1.1 * far ** .7 + 1.5 * wave, 2))
    pale = on & (d < (9 if art else 6)) & (XX > 15) & (vn(XX / 3.2, d / .8, 1.0, 52) > .40 + .035 * d)
    T.put(pale, 'sp_parklake', whole(7.6 - .16 * d, 2))                          # the colonnade in the water, broken to level strokes
    dark = on & (d < 7) & (XX < 17) & (vn(XX / 3.0, d / .8, 1.0, 53) > .36 + .05 * d)
    T.put(dark, 'sp_parklake', whole(3.6 + .15 * d, 2))


def glitter(T, art, p):
    """Sun on the ripples, toward the right where the light comes from: a few short strokes, half of them change with every pose."""
    H = PLAN[art]['shore']
    for i in range(8):
        q = (p + i) // 4 % 8
        x = 64 - 26 * float(_hash(i, q, 61)) ** 1.3
        y = H + 4 + (60 - H) * float(_hash(i, q, 62))
        for j in range(2 + i % 2):
            if 0 <= round(x) + j < N and T.isa('sp_parklake')[int(y), int(round(x)) + j]:
                T.dot(round(x) + j, int(y), 'sp_parklake', 6.6)


# ---- the small boats further off: hull 14 or 9 px long, two people each, resting on their oars and drifting there and back
SMALL = {'b': ('sp_boatblue', 4.6), 'B': ('sp_boatblue', 3.0), 'r': ('sp_boatblue', 7.0), 'y': ('sp_cloth_yellow', 5.4), 'g': ('sp_cloth_green', 5.4), 'w': ('sp_cloth_white', 6.4), 'p': ('sp_cloth_plum', 5.0), 'k': ('sp_hair', 1.4), 'K': ('sp_hair', 4.4),
         's': ('sp_skin', 6.2), 'S': ('sp_skin', 4.0), 'o': ('sp_drygrass', 6.4), 'c': ('sp_cloth_red', 5.0)}
MIDDLE = ['...kk.....KK...',
          '...kS.....sK...',
          '..yyy....www...',
          '..yyyy..wwww...',
          'rrrrrrrrrrrrrrr',
          '.bbbbbobbbbbbB.',
          '..BBBBBoBBBBB..',
          '........o......']
TINY = ['..k...K..',
        '..S...s..',
        '.cc...yy.',
        'rrrrrrrrr',
        '.bbbbbbB.']


def others(T, art, p):
    H = PLAN[art]['shore']
    sway = at_pose({0: 0, 7: 1, 13: 2, 17: 1, 24: 0}, p)
    for rows, x, y, by in ((MIDDLE, 3, H + 11, 1), (TINY, 53, H + 6, -1)) if art else ((MIDDLE, 3, H + 9, 1), (TINY, 53, H + 5, -1)):
        x += by * sway
        w = len(rows[0])
        T.lift(box(x + 1, y + 1, x + w - 2, y + 2) & T.isa('sp_parklake'), -1.4)
        T.sprite(rows, x, y, SMALL)


# ---- the near boat, kept in metres: u forward to the bow, v to its left side, z up; turned by its heading and looked down on
def heading(p):
    """Where the bow points, in degrees: 0 right, 90 away from us, 180 left. It goes round once a loop and straight on, to the right, from pose 12 to 19."""
    return 180 + 15 * min(p, 12) + 15 * max(0, p - 19)


def _track(a=.08):
    """The boat's place at each pose, in metres from the middle of its round: always forward, a little faster toward the left, so that it ends where it began."""
    H = np.radians([heading(p) for p in range(BEATS)])
    b = a * np.cos(H).sum() / (np.cos(H) ** 2).sum()
    go = a - b * np.cos(H)
    x, y = np.cumsum(go * np.cos(H)), np.cumsum(go * np.sin(H))
    x, y = np.roll(x, 1), np.roll(y, 1)
    return x - (x.max() + x.min()) / 2, y - (y.max() + y.min()) / 2


TRACK = _track()


class View:
    """The near boat's frame at a pose."""

    def __init__(self, art, p):
        P = PLAN[art]
        self.k, self.s, self.deg = P['tilt'], P['px'], heading(p)
        t = np.radians(self.deg)
        self.c, self.n = np.cos(t), np.sin(t)
        self.x = P['at'][0] + TRACK[0][p] * self.s
        self.y = P['at'][1] - TRACK[1][p] * self.s * self.k

    def __call__(self, u, v, z=0.0):
        X, Y = u * self.c - v * self.n, u * self.n + v * self.c
        return self.x + self.s * X, self.y - self.s * (self.k * Y + z)

    def depth(self, u, v):
        return u * self.n + v * self.c


HALF = [(-1.72, .46), (-1.3, .62), (-.6, .72), (.2, .73), (.9, .60), (1.4, .36), (1.72, .13), (1.86, 0)]     # the gunwale: along the boat, half its width
RAIL = [(u, w) for u, w in HALF] + [(u, -w) for u, w in HALF[-2::-1]]


def rail_z(u):
    return .40 + .05 * max(0, u) ** 2 + .015 * u * u


def hull_back(T, V):
    """What lies behind the rowers: the inside of the boat, floor, thwarts and the far rail."""
    ring = [V(u, w, rail_z(u)) for u, w in RAIL]
    low = [V(u * .93, w * .8, 0) for u, w in RAIL]
    under = poly([(x, y + 1.6) for x, y in low]) | poly([(x, y + 2.4) for x, y in low])
    T.lift(under & T.isa('sp_parklake'), -1.7)                                    # its shade and its reflection
    T.put(poly(low), 'sp_boatblue', 2.6)
    inside = poly(ring)
    T.put(inside, 'sp_boatblue', 2.8)
    floor = poly([V(u * .9, w * .78, .08) for u, w in RAIL])
    T.put(inside & floor, 'sp_drygrass', 3.0)
    for u in (-1.45, -.5, .62):
        w = float(np.interp(u, *zip(*HALF))) * .93
        T.put(poly([V(u - .15, w, .3), V(u - .15, -w, .3), V(u + .15, -w, .3), V(u + .15, w, .3)]) & inside, 'sp_drygrass', 4.6)
    rim(T, V, False)


def near(V, i):
    """Whether the hull between corner i and the next one is turned toward us."""
    (u0, w0), (u1, w1) = RAIL[i], RAIL[(i + 1) % len(RAIL)]
    nu, nv = -(w1 - w0), u1 - u0                                              # the outward side of a rail that runs along the left side to the bow and back
    X, Y = nu * V.c - nv * V.n, nu * V.n + nv * V.c
    return Y < -1e-6, X / np.hypot(X, Y)


def rim(T, V, front):
    for i in range(len(RAIL)):
        if near(V, i)[0] == front:
            (u0, w0), (u1, w1) = RAIL[i], RAIL[(i + 1) % len(RAIL)]
            stroke(T, V(u0, w0, rail_z(u0)), V(u1, w1, rail_z(u1)), 'sp_boatblue', 6.2 + .4 * near(V, i)[1] if front else 5.6)


def hull_front(T, V):
    """The side turned toward us, over the rowers' legs: two strakes, lit from the right."""
    for i in range(len(RAIL)):
        on, right = near(V, i)
        if on:
            (u0, w0), (u1, w1) = RAIL[i], RAIL[(i + 1) % len(RAIL)]
            z0, z1 = rail_z(u0), rail_z(u1)
            q = [V(u0, w0, z0), V(u1, w1, z1), V(u1 * .93, w1 * .8, -.05), V(u0 * .93, w0 * .8, -.05)]
            m = poly(q)
            T.put(m, 'sp_boatblue', whole(4.3 + 1.1 * right, 2))
            low = [V(u0 * .95, w0 * .86, z0 * .42), V(u1 * .95, w1 * .86, z1 * .42), q[2], q[3]]
            T.put(poly(low), 'sp_boatblue', whole(3.2 + 1.0 * right, 2))
    rim(T, V, True)


LOCK = {'rower': (-.12, -.74, .52), 'friend': (.98, .62, .54)}
SEAT = {'rower': (-.56, -.14), 'friend': (.58, .16)}


def oar(V, who, swing, dip, out_of=1.62):
    """Handle, rowlock and blade of an oar as points in the boat: swing in degrees (blade toward the bow positive), dip: how far the blade is in the water, 1, or up in the air, 0."""
    u, v, z = LOCK[who]
    side = np.sign(v)
    a = np.radians(swing)
    along, out = np.sin(a), np.cos(a) * side
    tip = -.08 if dip else .42
    drop = (tip - z) / out_of
    return (u - along * .56, v - out * .56, z - drop * .56), (u, v, z), (u + along * out_of, v + out * out_of, tip)


def draw_oar(T, V, o, part):
    h, k, b = (V(*q) for q in o)
    n = np.array(b) - np.array(k)
    if part == 'in':
        stroke(T, h, k, 'sp_drygrass', 5.4)
    else:
        m = np.array(k) + n * .72
        stroke(T, k, m, 'sp_drygrass', 5.4)
        T.put(thick(m, b, .75, 1.0), 'sp_drygrass', 5.0)
        if o[2][2] < 0:                                                       # the blade's end is under water, with a ring round it
            T.put(thick((b[0] - 1.6, b[1] + .6), (b[0] + 1.6, b[1] + .6), .5, .5), 'sp_parklake', 6.6)
        T.dot(k[0], k[1], 'sp_steel', 2.4)


# ---- heads, each drawn from five sides looking right: side, turned a quarter toward us, front, turned a quarter away, back
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .8), S=('sp_skin', v - .8), n=('sp_skin', v + 1.2), m=('sp_skin', v - 1.7), c=('sp_skin', v - .8), d=('sp_skin', v - 1.6), e=('sp_hair', 0))


RINK = dict(skin(3.7), h=('sp_hair', 1.2), H=('sp_hair', 2.0))
FINK = dict(skin(6.3), h=('sp_copperhair', 4.2), H=('sp_copperhair', 5.2))
FINK.update(m=('sp_skin', 4.8), c=('sp_skin', 5.4))
HEADS = {
    'rower': {
        'side': ['...hhhhh...', '..hhHHhhh..', '.hhhhhhhhh.', '.hhhhhhsss.', '.hhhhsssll.', '.hhhsssesl.', '..hhSsssssn', '...hssssss.', '...Sssssm..', '...Sssss...', '...SSss....'],
        'part': ['...hhhhh...', '..hhHHhhh..', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhsssssl.', '.hhsesssel.', '..hSssssnl.', '..hsssssss.', '...ssscmc..', '...Sssss...', '....SSs....'],
        'front': ['...hhhhh...', '..hhHHhhh..', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhsssssHh.', '.hsesssesh.', '..sssnssl..', '..ssssssl..', '..sscmcsl..', '...Sssss...', '....SSS....'],
        'away': ['...hhhhh...', '..hhHHhhh..', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhs.', '.hhhhhhhss.', '..hhhhhSss.', '..hhhhhSss.', '...hhhhss..', '...SSSss...', '....SSS....'],
        'back': ['...hhhhh...', '..hhHHhhh..', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '..hhhhhhh..', '..hhhhhhh..', '...hhhhh...', '...SSSSS...', '....SSS....']},
    'friend': {
        'side': ['...hhhhh...', '..hHHHhhh..', '.hHHHhhhhh.', '.hHhhhhsss.', '.hHhhhssll.', '.hhhhssesl.', '.hhhhSssssn', '.hhhhsssss.', '.hhhhsssm..', '..hhSssss..', '....SSs....'],
        'part': ['...hhhhh...', '..hHHHhhh..', '.hHHHhhhhh.', '.hHhhhsssh.', '.hhhsssssl.', '.hhsesssel.', '.hhSssssnl.', '.hhhssssss.', '.hhhsscmc..', '..hhssss...', '....SSs....'],
        'front': ['...hhhhh...', '..hHHHhhh..', '.hHHHhhhhh.', '.hhhsssshh.', '.hhsssssHh.', '.hsesssesh.', '.hsssnsslh.', '.hhssssshh.', '.hhscmcshh.', '..hsssssh..', '....SSS....'],
        'away': ['...hhhhh...', '..hHHHhhh..', '.hHHHhhhhh.', '.hHhhhhhhh.', '.hhhhhhhhs.', '.hhhhhhhss.', '.hhhhhhhss.', '.hhhhhhhs..', '.hhhhhhhs..', '..hhhhhs...', '....SSS....'],
        'back': ['...hhhhh...', '..hHHHhhh..', '.hHHHhhhhh.', '.hHhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '.hhhhhhhhh.', '..hhhhhhh..', '....SSS....']},
}


def head(T, who, turn, mood, x, y):
    """A head whose neck stands at (x, y); turn: where the face points in degrees, as the heading. Moods: calm, frown, glad, laugh, puff."""
    o = int(round((turn % 360) / 45.0)) % 8
    kind, flip = [('side', 0), ('away', 0), ('back', 0), ('away', 1), ('side', 1), ('part', 1), ('front', 0), ('part', 0)][o]
    r = [list(q) for q in HEADS[who][kind]]
    eyes = [(j, i) for j, q in enumerate(r) for i, ch in enumerate(q) if ch == 'e']
    mouth = [(j, i) for j, q in enumerate(r) for i, ch in enumerate(q) if ch == 'm']
    if eyes:
        if mood == 'frown':
            for n, (j, i) in enumerate(eyes):
                r[j - 1][i] = 'd'
                k = i + (1 if n == 0 and len(eyes) > 1 else -1)
                r[j - 1][k] = 'd'
        if mood in ('laugh', 'puff'):
            for j, i in eyes:
                r[j][i] = 'd'
                r[j][i - 1 if kind != 'front' or i > 5 else i + 1] = 'd'
        if mood == 'down':                                                    # looks at the water: lids over the eyes
            for j, i in eyes:
                r[j][i], r[j + 1][i] = 'S', 'e'
        (j, i) = mouth[0]
        if mood in ('glad', 'laugh', 'down'):
            w = 'm'
            if kind == 'side':
                r[j][i - 1] = w if mood == 'laugh' else 'c'
                r[j - 1][i - 2] = 'c' if mood == 'laugh' else r[j - 1][i - 2]
            else:
                r[j][i - 1], r[j][i + 1] = w, w
                r[j - 1][i - 2], r[j - 1][i + 2] = 'm', 'm'
    T.sprite([''.join(q) for q in r], int(round(x)) - 5, int(round(y)), RINK if who == 'rower' else FINK, bool(flip))


WEAR = {'rower': dict(coat=('sp_cloth_red', 5.4), cuff=('sp_cloth_red', 7.2), hand=('sp_skin', 4.0), neck=('sp_cloth_white', 6.4), leg=('sp_denim', 3.0)),
        'friend': dict(coat=('sp_cloth_plum', 4.8), cuff=('sp_cloth_plum', 6.8), hand=('sp_skin', 6.4), neck=('sp_cloth_yellow', 5.4), leg=('sp_darkwood', 3.4))}


def arm(T, a, b, who, dim=0.0, bend=2.2):
    """An arm from the shoulder a to the hand b, its elbow hanging a little."""
    W = WEAR[who]
    a, b = np.array(a, float), np.array(b, float)
    e = (a + b) / 2 + (0, bend * max(0, 1 - np.hypot(*(b - a)) / 16.0) + .6)
    on = thick(a, e, 1.5, 1.35) | thick(e, b, 1.35, 1.1)
    T.put(on, W['coat'][0], W['coat'][1] - .5 - dim)
    up, low = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(up & (shifted(up, 1, 0) | shifted(up, -1, 0)), .8)
    T.lift(low & (shifted(low, 1, 0) | shifted(low, -1, 0)), -.8)
    d = (b - e) / max(1e-6, np.hypot(*(b - e)))
    T.put(thick(b - d * .4, b, 1.15, 1.15), *W['cuff'])
    h = b + d * 1.5
    T.put(thick(h, h + d * .3, 1.0, .9), *W['hand'])


def sitter(T, V, art, who, lean, look, mood, hands, bob=0, aside=0):
    """Somebody on a thwart with their back to the bow. lean: toward the stern, in metres; look: where the face points; hands: two points in the boat or on the panel."""
    W = WEAR[who]
    u, v = SEAT[who]
    face = V.deg + 180
    fx = -V.c                                               # toward the stern, on the panel
    hip = V(u, v, .34)
    tall = 8.6 if art else 7.6
    sh = V(u - lean, v, .34)
    sh = (sh[0] + aside, sh[1] - tall + abs(lean) * 5 + bob)
    knee = V(u - .55, v, .42)
    T.put(thick(hip, knee, 2.0, 1.8) | thick(knee, V(u - .62, v, .05), 1.6, 1.4), *W['leg'])
    broad = 4.1 + 1.1 * abs(V.n)
    # the arms' shoulders, one on each side of the body
    side = [V(u - lean, v + s * .30, .34) for s in (1, -1)]
    side = [(x + aside + fx * .8, y - tall + 1.8 + abs(lean) * 5 + bob) for x, y in side]
    order = sorted((0, 1), key=lambda i: -V.depth(u, v + (.3, -.3)[i]))        # the further arm first
    toward = V.n > .35                                                        # the chest is turned to us
    hands = [V(*h) if len(h) == 3 else h for h in hands]
    if not toward:
        first = order if V.n < -.35 else order[:1]
        for i in first:
            arm(T, side[i], hands[i], who, .7)
    body = poly([(hip[0] - broad + .5, hip[1] + 1), (sh[0] - broad, sh[1] + 2), (sh[0] - broad + 1.6, sh[1]), (sh[0] + broad - .6, sh[1]), (sh[0] + broad + 1, sh[1] + 2), (hip[0] + broad + .5, hip[1] + 1)])
    T.put(body, W['coat'][0], whole(W['coat'][1] + .8 * (body & ~shifted(body, -1, 0)) - .9 * (body & ~shifted(body, 1, 0)) - .5 * (XX < sh[0] - 2), 2))
    if toward:
        for i in order:
            arm(T, side[i], hands[i], who)
    elif V.n >= -.35:
        arm(T, side[order[1]], hands[order[1]], who)
    x, y = sh[0] + fx * 1.0, sh[1] + 1
    T.put(box(int(round(x)) - 3, int(round(y)), int(round(x)) + 2, int(round(y))), *W['neck'])
    # the chin comes out over the collar
    head(T, who, face if look is None else look, mood, x + .5, y - 1)


# ---- the tale, by pose
STROKE = {0: (-46, 1, -.08), 1: (-8, 0, .02), 2: (30, 1, .08), 3: (-4, 1, .04)}                    # by pose in fours: the oar's swing, whether it is in the water, the rower's lean


CRANE = {True: {0: 0, 21: -1, 22: -2, 23: -3, 24: -3, 25: -2, 26: -1, 27: 0}, False: {0: 0, 22: -1, 26: 0}}
ASIDE = {5: 3, 6: 1, 23: 1, 24: -4, 25: -2}                                    # and leans over to look past them
HUNCH = {True: {0: 0}, False: {0: 0, 22: 1, 23: 2, 26: 1, 27: 0}}          # the friend stretches to see the ducks over the rower's head, and the rower bends lower


def toward(V, art, x, y):
    """The direction from the boat to a point of the panel, in degrees as the heading."""
    return np.degrees(np.arctan2((V.y - y) / V.k, x - V.x))


def turned(face, want, most=95):
    """The nearest a head on a body that points to `face` can look toward `want`."""
    d = (want - face + 180) % 360 - 180
    return face + np.clip(d, -most, most)


def crew(T, over, art, p):
    V = View(art, p)
    hull_back(T, V)
    face = V.deg + 180
    swing, dip, lean = STROKE[p % 4]
    mine = oar(V, 'rower', swing, dip)
    rows = 13 <= p <= 17
    theirs = oar(V, 'friend', *STROKE[p % 4][:2]) if rows else oar(V, 'friend', -30, 0) if p in (12, 18) else oar(V, 'friend', -66, 1, 1.05)
    sides = {'rower': V.depth(0, -1) > 0, 'friend': V.depth(0, 1) > 0}          # whose oar goes out on the far side
    for who, o in (('rower', mine), ('friend', theirs)):
        if sides[who]:
            draw_oar(T, V, o, 'out')
    second = DUCKS_AT(art, p)[1]
    see = turned(face, toward(V, art, second[0], second[1]))

    def rower():
        look, mood = None, 'calm'
        if 7 <= p <= 11:
            look = turned(face, 90, 80)                                       # there goes the colonnade again
        elif p >= 21 or p < 3:
            mood = 'frown'
        elif 13 <= p <= 18:
            mood = 'glad'
        draw_oar(T, V, mine, 'in')
        h = mine[0]
        sitter(T, V, art, 'rower', lean, look, mood, [(h[0], h[1] + .10, h[2]), (h[0], h[1] - .10, h[2])], at_pose(HUNCH[art], p))

    def friend():
        h = theirs[0]
        u, v = SEAT['friend']
        if rows:
            draw_oar(T, V, theirs, 'in')
            sitter(T, V, art, 'friend', lean, None, 'laugh' if p == 13 else 'glad', [(h[0], h[1] + .10, h[2]), (h[0], h[1] - .10, h[2])])
            return
        knee = [(u - .42, v + .18, .52), (u - .42, v - .18, .52)]
        mood = 'laugh' if p in (10, 11, 12) else 'down' if p >= 28 or p < 2 else 'glad'
        if p in (12, 18):
            sitter(T, V, art, 'friend', .05, None if p == 12 else see, mood, [(h[0], h[1] + .10, h[2]), knee[1]])
            return
        sitter(T, V, art, 'friend', -.02, see, mood, knee, at_pose(CRANE[art], p), ASIDE.get(p, 0))
    for who in sorted((rower, friend), key=lambda f: -V.depth(*SEAT[f.__name__])):
        who()
    hull_front(T, V)
    for who, o in (('rower', mine), ('friend', theirs)):
        if not sides[who]:
            draw_oar(T, V, o, 'out')


# ---- the ducks: one drake and two hens
INKS = {'drake': dict(g=('sp_mallard', 3.4), G=('sp_mallard', 5.4), e=('sp_hair', 0), y=('sp_cloth_yellow', 5.6), w=('sp_cloth_white', 7.4), c=('sp_cloth_rust', 2.8), C=('sp_cloth_rust', 3.8), a=('sp_duckgrey', 5.6), A=('sp_duckgrey', 4.2), k=('sp_hair', 1.0), t=('sp_duckgrey', 7.4)),
        'hen': dict(g=('sp_henduck', 5.0), G=('sp_henduck', 6.2), e=('sp_hair', 0), y=('sp_cloth_rust', 6.0), w=('sp_henduck', 6.6), c=('sp_henduck', 4.2), C=('sp_henduck', 5.4), a=('sp_henduck', 5.4), A=('sp_henduck', 3.2), k=('sp_henduck', 2.4), t=('sp_henduck', 6.8))}
DUCK = {'side': ['......Ggg..', '......gegyy', '......ggg..', '......ww...', 'tkaaaacCc..', '.kaAaaaccc.', '..AAAAAcc..'],
        'back': ['......Ggg..', '....yyegg..', '......ggg..', '......ww...', 'tkaaaacCc..', '.kaAaaaccc.', '..AAAAAcc..']}
WHO = ('drake', 'hen', 'hen')
LAG = (34, 72, 110)                                                           # degrees behind the stern
WAIT = (258, 230, 202)                                                        # where they swim to be out of the way
LINE = (214, 184, 154)                                                        # in tow, while the boat goes straight


def _angle(i, p):
    """How far round a duck is at a pose, counted on over the loop: 360 to a round, even along the way and not by angle."""
    if p <= 12:
        return heading(p) + 180 - LAG[i]
    a, b = heading(12) + 180 - LAG[i], 360 + LINE[i]
    if p <= 19:
        return a + (b - a) * (p - 12) / 7.0
    w = 360 + WAIT[i]
    return max(min(b + (p - 19) * 11.0, w), heading(p) + 180 - LAG[i])


def DUCKS_AT(art, p):
    """Column, row (the middle of the waterline) and angle of the three ducks."""
    P = PLAN[art]
    out = []
    for i in range(3):
        a = _angle(i, p % BEATS)
        rx, ry = P['ring']
        q = np.radians(np.arange(361.0))
        way = np.concatenate([[0], np.cumsum(np.hypot(rx * np.diff(np.cos(q)), ry * np.diff(np.sin(q))))])
        t = float(np.interp((a % 360) / 360.0 * way[-1], way, q))
        out.append((P['at'][0] + rx * np.cos(t), P['at'][1] + 1.5 - ry * (.76 if np.sin(t) > 0 else 1) * np.sin(t), a, np.degrees(np.arctan2(ry * np.cos(t), -rx * np.sin(t))) % 360))
    return out


def ducks(T, art, p, front):
    now, nxt = DUCKS_AT(art, p), DUCKS_AT(art, p + 1)
    for i in sorted(range(3), key=lambda i: now[i][1]):
        x, y, a, way = now[i]
        if (y > PLAN[art]['at'][1] + 1.5) != front:
            continue
        still = abs(nxt[i][2] - a) % 360 < 1
        kind, flip = ('side', way > 90 and way < 270)
        if still:
            flip = False
            if (i, p) in ((0, 24), (0, 25), (1, 26)):
                kind = 'back'
        rows = DUCK[kind]
        w = len(rows[0])
        x0, foot = int(round(x)) - w // 2, int(round(y)) + 2
        T.lift(box(x0 + 1, foot + 1, x0 + w - 2, foot + 1) & T.isa('sp_parklake'), -1.5)
        if not still and kind == 'side':                                     # two strokes of wake behind it
            for j, d in ((1, 0), (3, 1)):
                q = x0 + w - 1 + j if flip else x0 - j
                for z in (0, 1):
                    if 0 <= q + z < N and T.isa('sp_parklake')[min(63, foot - 1 + d), q + z]:
                        T.dot(q + z, foot - 1 + d, 'sp_parklake', 6.2)
        T.sprite(rows, x0, foot, INKS[WHO[i]], flip)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        shore(T, art)
        lake(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    T = still(art)
    glitter(T, art, p)
    others(T, art, p)
    ducks(T, art, p, False)
    crew(T, None, art, p)
    ducks(T, art, p, True)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rowing in the retiro')


if __name__ == '__main__':
    skies = {'winter noon': [(y, pk.shade('sp_clearmorning', float(np.interp(y, *zip(*SKY[False]))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
