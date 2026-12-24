"""cranberry-ice: a small truck spreads sand over a frozen cranberry bed, and a wild turkey tries to get at a berry under the ice before the sand reaches it; Wisconsin, for 27 January 2028, on a 64x64 LED panel.

The picture. A cranberry marsh in central Wisconsin on a January evening, under a wide pink sky. A small blue dump truck crawls over the ice of a bed and flings a fan of sand from a spinner at its tail. In front of the sand the ice is clear, and the dark red vines show in it: thin runners in uneven rows, small wine and olive leaves, a few last berries, one white forked crack, a few bubbles and a tongue of swept snow. Behind the sand's grainy edge everything is tan and matt. Beyond the truck lie the snowy dike of the bed, more square beds between dikes that run to one point, one of them sanded already, and an uneven line of pines.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A turkey stands on the clear ice, its bill over a large berry. It pecks at the ice twice and leaves two white chips. It stretches over the berry and looks at it from the other side. It is so busy that it does not see the sand falling on its tail and then on its back. It scratches with one foot, and the foot slides off on the bare ice: down it sits, one wing up, its legs straight out in front. The sand falls on its head, and it shuts its eyes. When it stands up, it stands firmly, for now there is sand under its feet; but the berry is under the sand too. It looks for it, puffs itself up, shakes the sand off and stalks past the edge to the clear ice, where the next berry comes along.

How the loop closes. The picture travels with the truck. The truck, the fan and the edge of the sand keep their places on the panel, and the bed slides to the left under them, one lap of 48 pixels at the turkey's feet in a loop. So clear ice always comes in at the right and sanded ice leaves at the left, and nothing that is covered has to come back. Berries lie one lap apart: the one the turkey reaches in the last pose is the one it stands over in the first. While the turkey stands still the ice carries it toward the sand; when it walks it gains that way back. The wheels turn once.

The face. The marsh ends on row 35 instead of 18, and clock and date stand on plain pink sky with the dark text pair; nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (Cranberry Production in Wisconsin and Wild Turkey Ecology & Damage Management, both of the University of Wisconsin's Extension; a Northwoods grocer's page on a cranberry farm). Growers flood the beds in the first bitter cold and let the water freeze solid over the vines; on that farm the ice grows over a foot thick, enough for trucks. Every few years a dump truck spreads an even layer of sand on it, about one half to one inch. In spring the ice melts and the sand settles on the bed, which rejuvenates the vines. The leaves are small and stay on the vine for about two years. Wild turkeys were brought back to Wisconsin from 1976 on, live in all its counties and eat berries among much else. That the vines turn dark red in the cold is general knowledge, not from these pages.

Sizes. 22 px to the metre at the turkey's feet: the bird is 18 px long without its head and about 19 high, so 0.85 m long and high. At the truck's row a metre is 6.4 px in the art and 6.5 on the face: the truck is 30 px or 4.7 m long and 13 px or 2 m high.

Where it departs from them. Real sanding trucks are longer, 6 to 8 m, and faster; this one makes about 1 km/h. A berry is 4 px wide, which would be 18 cm, and leaves and runners are as much too large, or nobody would see them. Small patches of vine come round again after one lap. The far beds stand still although the picture travels, and they lie closer together than real beds, some 45 m wide and 180 m or more long, would. The truck and its driver are of no make, and the box carries no mark. A turkey among sanding trucks is invented; that they eat berries is not.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cranberry-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Sand on the Ice", "category": "nature",
        "description": "A small truck crawls over a frozen cranberry bed in Wisconsin under a pink evening sky and spreads a fan of sand, and dark red vines show through the clear ice. A wild turkey has found a berry it can see but cannot reach. "
                       "#cranberry #wisconsin #pixelart"}
# the series' text pair for pale and pink skies: clock, date
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'wi_bogice': pk.make_ramp(['#0C1228', '#1E2848', '#3E4468', '#7C6A92', '#C896AA', '#F8D2C2']),   # clear ice over a cranberry bed at sunset: ink blue (0-1), slate violet (2-4), the pink sky in it (6-10)
    'wi_vinered': pk.make_ramp(['#1C0E1E', '#4A1A2C', '#76323A', '#985246', '#BC8A68', '#E8CCA6']),   # cranberry vines in January, wine red: black wine (0-1), wine brown (2-4), russet (5-6), lit (8)
    'wi_vinegreen': pk.make_ramp(['#12141E', '#2A2C2C', '#484638', '#726C48', '#A29C6E', '#D8D2A6']),   # cranberry vines in January, green brown: ink (0-1), olive brown (2-4), dull olive (5-6), lit (8)
    'wi_icesand': pk.make_ramp(['#42304A', '#755660', '#A58070', '#CBA682', '#E8CCA2', '#FBEACC']),   # damp sand on ice under a pink sky: plum shade (0-2), rosy tan (4-5), tan (6-7), lit (8-10)
    'wi_turkey': pk.make_ramp(['#150F1E', '#33222C', '#5E3E34', '#92653F', '#C99A62', '#F2D9A8']),   # bronze plumage of a wild turkey: black plum (0-1), bronze brown (3-5), copper (6-7), buff tips (8-10)
    'wi_turkeyhead': pk.make_ramp(['#2C2A44', '#525478', '#8088A6', '#A8B4C6', '#D2DCE0', '#F4F6F0']),   # the bare head of a wild turkey: slate (0-3), blue grey (4-6), pale (8-10)
    # ---- from the opener of the series, unchanged
    'wi_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'wi_pinkdusk': pk.make_ramp(['#2C3060', '#565088', '#93699C', '#D088A0', '#F2B0A8', '#FFE2C4']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'wi_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
})
# drawn in quarter steps
FINE = ('wi_pinkdusk', 'wi_drift', 'wi_bogice', 'wi_icesand')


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version

# hor: the row where the marsh ends; foot: the row the turkey stands on; px: pixels to the metre there; truck: its tail's column and the row of its wheels; dike: the row of the snowy dike behind it; sky: steps by row
PLAN = {
    True: dict(hor=18, foot=57, px=22.0, truck=(29, 29), dike=26, sky=[(0, 3.4), (8, 4.8), (13, 6.4), (18, 8.4)]),
    False: dict(hor=35, foot=60, px=22.0, truck=(29, 42), dike=39, sky=[(0, 5.45), (12, 5.55), (25, 5.9), (30, 6.6), (35, 8.0)]),
}
MID = 32                                                                      # the column straight ahead of the eye
LAP = 48                                                                      # pixels of ice that pass at the turkey's feet in one loop: 1.5 a pose
VP = 40                                                                       # the column in which the dikes meet


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def near(art, row):
    """How large a thing on the ice at this row is, against one at the turkey's feet."""
    P = PLAN[art]
    return np.maximum(row - P['hor'] + .5, .4) / (P['foot'] - P['hor'] + .5)


def slide(art, row, at, p):
    """Columns of a thing on the ice, once for every lap in sight; at: its share of a lap."""
    k = float(near(art, row))
    way = LAP * k
    x = MID + (at - p / BEATS) * way
    n = int(np.floor((x + 14) / way))
    x -= n * way
    out = []
    while x < N + 14:
        out.append(int(np.floor(x + .5)))
        x += way
    return out


# ---- the sky, the pines and the far beds
def sky(T, art):
    P = PLAN[art]
    s = sky_steps(P['sky'], YY + .5)
    up = P['hor'] - YY
    if art:                                                                   # long low bars of thin cloud, lit from below
        for x, r, long, by in ((10, 5, 15, .7), (50, 8, 17, .8), (24, 12, 13, .7), (58, 14, 12, .8), (4, 15, 9, .5)):
            m = np.abs(XX - x) / long
            c = YY - r - .8 * np.sin(x + XX / 6)
            s = s + by * ((c > -1.6 * (1 - m)) & (c < .6) & (m < 1)) + .5 * ((np.abs(c) < .6) & (m < .7))
    T.put(up > -1, 'wi_pinkdusk', whole(s, 4))


PINES = [3, 4, 3, 2, 3, 5, 4, 3, 4, 3, 2, 2, 3, 4, 6, 4, 3, 3, 2, 3, 3, 4, 3, 2, 2, 3, 2, 3, 4, 3, 2, 3, 2, 2, 3, 2, 2, 1, 2, 2, 1, 2, 3, 2, 2, 3, 2, 3, 3, 2, 3, 4, 3, 3, 5, 4, 3, 4, 6, 5, 3, 4, 4, 3]


def pines(T, art):
    """A dark line of pines at the marsh's end, its top uneven, higher at both sides."""
    P = PLAN[art]
    tall = np.array(PINES, float)
    top = P['hor'] - tall[None, :]
    m = (YY >= top) & (YY < P['hor'])
    T.put(m, 'wi_spruce', 2.6 + 1.0 * (YY - top < 1) + .8 * (vn(XX, YY, 2.0, 5) > .62))


def beds(T, art):
    """The other beds: square sheets of ice between snowy dikes that run to one point."""
    P = PLAN[art]
    on = (YY >= P['hor']) & (YY < P['dike'])
    d = YY - P['hor'] + .5
    full = P['dike'] - P['hor']
    T.put(on, 'wi_bogice', whole(8.4 - 2.0 * d / full, 4))
    c = (XX - VP) / d
    T.put(on & (c > 1.7) & (c < 5), 'wi_icesand', 6.0)                        # one bed already sanded
    for r in (0, int(full * .4)):                                             # dikes along the truck's way lie level, those across it run to one point
        T.put(on & (YY == P['hor'] + r), 'wi_drift', 6.4 + .1 * r)
    for q in (-6.0, -1.9, 1.7, 5.0):
        T.put(on & (np.abs(c - q) * d <= .45 + abs(q) / 2 * (d > 1)), 'wi_drift', 6.8)


def dike(T, art):
    """The dike behind the truck: snow on it, its near side in blue shade."""
    P = PLAN[art]
    r = int(P['dike'])
    T.put(YY == r, 'wi_drift', 8.0)
    T.put(YY == r + 1, 'wi_drift', 4.2 - .8 * (vn(XX, YY, 3.0, 9) > .6))


# ---- the near bed: clear ice, vines under it, sand on it
def edge(art, row, p):
    """The column where the sand ends at a row: from the truck's tail down to the left; ragged, and the raggedness slides with the ice."""
    P = PLAN[art]
    t = np.clip((row - P['truck'][1]) / (63 - P['truck'][1]), 0, 1)
    x = P['truck'][0] + 1.5 - 1.5 * t - 4.6 * t ** 3
    k = near(art, row)
    u = (x - MID) / (LAP * k) + p / BEATS                                     # which piece of ice this is
    return x + (.8 + 1.7 * k) * (pvn(u * 9, row / 3.0, 9, 3) - .5) * 2


def depth(k):
    """The step of clear ice: far off it holds the pink sky, near by one looks down into it."""
    return np.interp(k, [.15, .3, .45, .7, 1.1], [7.2, 6.0, 4.9, 3.9, 3.3])


def ice(T, art, p):
    T.put(YY >= PLAN[art]['dike'] + 2, 'wi_bogice', whole(depth(near(art, YY)), 4))


# two leaves at a joint of a runner, each a small slanting oval: root, middle, tip
LEAVES = (((-1, -1, -2, -1, -2, -2), (1, -1, 2, -1, 2, -2)), ((0, 1, -1, 1, -1, 2), (1, -1, 2, -2, 2, -1)), ((-1, 1, -2, 1, -2, 2), (0, -1, 1, -1, 1, -2)), ((-1, -1, -2, -1, -3, -1), (1, 1, 2, 1, 2, 2)), ((0, -1, -1, -1, -1, -2), (2, -1, 3, -1, 3, -2)))


def vines(T, art, p):
    """Vines under the ice: thin brown runners in uneven rows, small leaves in twos on either side of them. Far off they are only a duller tint."""
    P = PLAN[art]
    k = near(art, YY)
    way = LAP * k
    u = (XX - MID + np.floor(p / BEATS * way + .5)) / way
    dull = pvn(u * 14, YY / 1.3, 14, 51)
    T.lift((YY >= P['dike'] + 4) & (k < .44) & (dull > .56), -.8)
    r = P['hor'] + .44 * (P['foot'] - P['hor']) + 1
    i = 0
    while r < N + 3:
        k = float(near(art, r))
        dim = float(np.interp(k, [.4, 1.0], [.45, 1]))
        n = max(5, int(round(LAP * k / (2.6 + 3.2 * k))))
        for x0 in slide(art, r, _hash(i, 1, 7), p):
            for j in range(n):
                a, b = int(round(j * LAP * k / n)), int(round((j + 1) * LAP * k / n))
                y = [int(round(r + 2.3 * k * np.sin(q / n * 2 * np.pi * (1 + i % 2) + i))) for q in (j, j + 1)]
                bare = _hash(i, j, 14)
                if bare < .92:                                                # the runner: wine red, or so deep that it is only a shadow
                    for q in range(a, b):
                        T.dot(x0 + q, y[0] if q < (a + b) / 2 else y[1], *(('wi_vinered', 1.9 + .3 * dim) if bare < .5 else ('wi_bogice', depth(k) - 1.0)))
                h = _hash(i, j, 11)
                if h < .1:
                    continue
                name = 'wi_vinered' if _hash(i, j, 12) < .76 else 'wi_vinegreen'
                for m, leaf in enumerate(LEAVES[(j + int(h * 2.99) * 2) % 5]):
                    if k < .5 and m:
                        break
                    step = 2.5 + dim * (.6 + 1.0 * h + .4 * m)
                    for q in range(1 if k < .5 else 2 if k < .72 else 3):     # root, middle, tip: small ovals, the tip catching the light
                        T.dot(x0 + a + leaf[2 * q], y[0] + leaf[2 * q + 1], name, step + .4 * q * dim)
        r += 1.2 + 4.8 * k * (.8 + .4 * _hash(i, 3, 5))
        i += 1


# a crack through the ice, seldom straight, with one fork: corners as shares of a lap and rows from the turkey's (in the turkey's rows)
CRACK = [[(.14, -13.5), (.24, -12.5), (.40, -8), (.52, -6.5), (.62, -3), (.76, -2.5)], [(.40, -8), (.54, -10), (.66, -9.5)]]
BUBBLES = [(.70, 4), (.73, 3), (.72, 6), (.30, -3), (.33, -4), (.08, 5), (.92, -5), (.95, -4)]


TONGUES = [(.80, 5, 8, 1.5)]


def tongues(T, art, p):
    """Thin tongues of swept snow that have stayed on the ice."""
    for n, (at, dy, long, thick) in enumerate(TONGUES):
        y = PLAN[art]['foot'] + dy
        k = float(near(art, y))
        for x in slide(art, y, START + at, p):
            u = (XX - x) / (long * (.4 + .6 * k))
            top = thick * (.5 + .5 * k) * (1 - np.abs(u) ** 1.5) * (.75 + .5 * _hash(np.round(XX - x), n, 41))
            m = (np.abs(u) < 1) & (np.abs(YY - y - .8 * u) < top)
            T.put(m, 'wi_drift', 4.8)
            T.put(m & ~shifted(m, 0, 1), 'wi_drift', 7.0)


def cracks(T, art, p):
    """One white forked crack and a few bubbles in the ice, above the vines."""
    P = PLAN[art]
    on = np.zeros((N, N), bool)
    for line in CRACK:
        for (a0, r0), (a1, r1) in zip(line, line[1:]):
            for t in np.linspace(0, 1, 40):
                y = int(round(P['foot'] + r0 + (r1 - r0) * t))
                if P['dike'] + 5 < y < N:
                    for x in slide(art, y, START + a0 + (a1 - a0) * t, p):
                        if 0 <= x < N:
                            on[y, x] = True
    k = near(art, YY)
    T.put(on, 'wi_drift', whole(np.interp(k, [.3, .6, 1.0], [4.0, 5.0, 6.0]), 2))
    for at, dy in BUBBLES:
        y = P['foot'] + dy
        if y < N:
            for x in slide(art, y, START + at, p):
                T.dot(x, y, 'wi_bogice', 6.2)


# the berries: share of a lap from the first one's, rows from the turkey's, large or small; the first is the one the tale is about
START = .417                                                                  # where the first lies at pose 0, in shares of a lap right of the middle
BERRIES = [(0, 0, 1), (.52, -8, 0), (.36, 3, 0), (.97, -14, 0), (.70, 2, 0)]


def berry(T, x, y, big):
    if big:
        for j, row in enumerate(('.rr.', 'rgrr', 'rrrd', '.dd.')):
            for i, ch in enumerate(row):
                if ch != '.':
                    T.dot(x + i - 1, y + j - 2, 'wi_cranberry', {'r': 5.6, 'g': 8.0, 'd': 4.2}[ch])
    else:
        for i, j, s in ((0, 0, 5.4), (1, 0, 5.0), (0, 1, 4.6), (1, 1, 4.2)):
            T.dot(x + i, y + j, 'wi_cranberry', s)


def berries(T, art, p):
    for at, dy, big in BERRIES:
        y = PLAN[art]['foot'] + dy
        for x in slide(art, y, START + at, p):
            berry(T, x, y, big)
            if big and 3 <= p < STAY and x < 56:                              # what the bill has done to the ice: two small white chips
                T.dot(x - 1, y - 3, 'wi_drift', 6.4)
                if p > 4:
                    T.dot(x + 2, y - 2, 'wi_drift', 6.4)


def sand(T, art, p):
    """The sand that lies: tan and matt, with a grainy border."""
    P = PLAN[art]
    on = YY >= P['dike'] + 2
    e = edge(art, YY, p)
    k = near(art, YY)
    x0 = np.floor(p / BEATS * LAP * k + .5)
    drift = pvn(((XX - MID) / (LAP * k) + p / BEATS) * 5, YY / 2.2, 5, 61)     # low swells where one throw lies over another
    grain = _hash((XX - MID + x0) % np.maximum(np.round(LAP * k), 1), YY, 21)
    m = on & (XX < e)
    T.put(m, 'wi_icesand', whole(np.interp(k, [.15, .5, 1.1], [5.6, 5.1, 4.7]) - (0 if art else .6) + 1.0 * (drift - .5) + .5 * (grain > .84) - .5 * (grain < .13), 4))
    T.put(on & ~m & (XX < e + 5 * k + 1) & (grain > .55 + .4 * (XX - e) / (5 * k + 1)), 'wi_icesand', 3.6)


TRUCK = ['......sssss...................',
         '...sssSSSSSsss..rrrrrr........',
         '.BBBBBBBBBBBBBB.CCCCCCC.......',
         '.BbbbbbbbbbbbbB.CwooowwC......',
         '.BbdbbbdbbbdbbB.CwfFFwwC......',
         '.BbdbbbdbbbdbbB.CwjjwwwcCCCC..',
         '.BbdbbbdbbbdbbB.CccccccccccCC.',
         '..bbbbbbbbbbbbb.Cccccccccccccl',
         '..gggggggggggggggccccccccccccc',
         't.gggkkgkkkggggggggkkkggggggg.',
         'tt.kkkkkkkkkg......kkkkk......',
         't..kkkkkkkkk.......kkkkk......',
         '....kkk.kkk.........kkk.......']
TINK = dict(s=('wi_icesand', 5.0), S=('wi_icesand', 6.6), r=('wi_paint_cream', 6.6), B=('wi_steel', 7.6), b=('wi_steel', 5.8), d=('wi_steel', 4.8), C=('wi_paint_blue', 5.4), c=('wi_paint_blue', 3.8), w=('wi_pinkdusk', 3.0), g=('wi_iron', 1.2),
            k=('wi_asphalt', 1.0), h=('wi_steel', 6.0), t=('wi_iron', 3.6), l=('wi_headlight', 8.6), f=('wi_hair', 1.0), F=('wi_skin', 5.0), o=('wi_paint_yellow', 5.4), j=('wi_paint_green', 5.0))


def truck(T, art, p):
    x, y = PLAN[art]['truck']
    T.sprite(TRUCK, x, y, TINK)
    lug = ((0, -1), (1, 0), (0, 1), (-1, 0))[p * 4 // BEATS]                  # one bright bolt a wheel, once round in a loop
    for hub in (5, 9, 21):
        T.dot(x + hub, y - 1, 'wi_steel', 6.0)
        T.dot(x + hub + lug[0], y - 1 + lug[1], 'wi_steel', 3.4)


def mirror(T, art, p):
    """The truck and the turkey in the clear ice: only a little darker than the ice, squeezed to half their height."""
    x0, y0 = PLAN[art]['truck']
    T2 = Tones()
    truck(T2, art, p)
    turkey(T2, art, p, False)
    y1 = PLAN[art]['foot']
    m = np.zeros((N, N), bool)
    for y in range(y0 + 1, N):
        for base, rows in ((y0, range(y0 + 1, y0 + 7)), (y1, range(y1 + 1, N))):
            if y in rows and base - 2 * (y - base) + 1 >= 0:
                q = T2.step[base - 2 * (y - base) + 1] >= 0
                m[y] |= q
    T.lift(m & T.isa('wi_bogice', 'wi_vinered', 'wi_vinegreen'), -1.1)


# ---- the fan of sand in the air
def fan(im, art, p):
    """Sand flung from the spinner at the truck's tail: thin streaks that spread from it like a fan."""
    P = PLAN[art]
    xs, ys = P['truck'][0] + .5, P['truck'][1] - 2.5
    out = np.hypot(xs - XX, YY - ys)
    ang = np.arctan2(YY - ys, xs - XX + .01)                                  # 0 straight back, a quarter turn straight toward us
    far = np.clip((xs - XX) / 26, 0, 1)
    top = ys - (8.5 if art else 7.5) * far / .2 * np.exp(1 - far / .2)          # the sand rises a little before it falls
    inside = np.clip((YY - top) / 2, 0, 1) * (XX <= edge(art, YY, p) + 1) * np.clip((1.75 - ang) / .15, 0, 1)
    ray = np.clip(2.6 * vn(ang * 10 + 40, 0 * ang, 1.0, 19) - .85, 0, 1)            # sand leaves the spinner in jets with thinner air between them
    streak = .22 + .6 * ray + .35 * pvn(out / 6 - p / 4, ang * 7 + 3, 8, 17)
    a = np.interp(out, [0, 5, 16, 45], [1.0, .85, .6, .12]) * inside * np.clip(streak, 0, 1)
    a = np.round(a * 8) / 8
    im += (colours('wi_icesand', np.full((N, N), 8.4)) - im) * a[..., None]


def grains(im, art, p):
    """The grains themselves: they fly out in arcs, fall and stay."""
    P = PLAN[art]
    xs, ys = P['truck'][0] + .5, P['truck'][1] - 2.5
    for j in range(110):
        reach, land = _hash(j, 0, 31), _hash(j, 1, 31) ** 1.2
        t = np.floor(((p / 8 + _hash(j, 2, 31)) % 1) * 8) / 8
        foot = P['truck'][1] - 2 + land * (N + 2 - P['truck'][1])
        k = near(art, foot)
        x = xs + (float(edge(art, foot, 0)) - xs - 2 - reach * (20 + 10 * k)) * t
        y = ys + (foot - ys) * t - (6 + 9 * _hash(j, 3, 31)) * 4 * t * (1 - t) * (.8 if art else .7)
        x, y = int(round(x)), int(round(y))
        if t > 0 and 0 <= x < N and (0 if art else 29) <= y < N:
            im[y, x] = colours('wi_icesand', np.array(8.5 if j % 2 else 6.8))


# ---- the turkey
REST = ['........lllll.....',
        '.....llBBBBBBl....',
        '...lBBBBBBBBBBl...',
        '..lBBBBBBBBBBBBl..',
        '.tBbbWbbWbBBBBBBc.',
        'ttbbbbWbbWbBBBBBc.',
        'TttbWbbWbbbbBBBBc.',
        'TTtbbWbbWbbbBBBb..',
        '.T...bbbbbbbbbb...',
        '.......kbbbbk.....']
BOW = ['...lll............',
       '.TllBBBlll........',
       'TTtBBBBBBBll......',
       'TttbbWbBBBBBl.....',
       '.TtbbbWbWBBBBl....',
       '..tbWbbbWbBBBBl...',
       '....bWbbbWbBBBBl..',
       '......bbbbbbBBBc..',
       '........bbbbBBBc..',
       '..........kkbbb...']
LEAN = ['...........lll....',
        '.........lBBBBl...',
        '......llBBBBBBBc..',
        '....lBBbBWBBBBBc..',
        '...lBbbWbbBBBBBc..',
        '..tbbWbbWbBBBBB...',
        '.ttbbbWbbbbBBB....',
        'Tttbbbbbbbbbb.....',
        'TTttbbbbbbb.......',
        '.TT..kkkk.........']
PUFF = ['.....l..l..l......',
        '...l.BlBBlBBl.l...',
        '..lBlBBBlBBBlBBl..',
        '.lBBBBmBBBmBBBBBl.',
        'tBlBBmBBmBBBBmBBB.',
        'ttBBmBmBBmBmBBBmBl',
        'TtBBBBBmBBBBBBBBB.',
        'TTtBmBmBBmBBBmBBl.',
        '.TbBBBBBmBBBBBBB..',
        '...bBbBBBbBBbBb...',
        '.....b.bb.bb......']
WING = [['.lll...', 'lWWWl..', 'lBbWWl.', '.bBbWBl', '.bbBbBB', '..bbBBB'], ['.......', '.......', '.lll...', 'lWWWl..', 'lWbWBl.', '.bbbBBB']]
# head and neck: rows, and where they join the body: columns right of the body's first, rows above its last
HEADS = {'up': (['.hH..', 'hHeh.', 'hHhyy', '.nrr.', '.nr..', 'nn...', 'nn...', 'nnn..'], 13, 6),
         'shut': (['.hH..', 'hHHh.', 'hHkyy', '.nrr.', 'nnr..', 'nnn..'], 13, 6),
         'low': (['nn....', 'nnn...', '.nnhh.', '..hHeh', '..nhhy', '....qy'], 14, -1),
         'back': (['nnnn...', '.nnnnn.', '....nhh', '...heHh', '..yyhh.', '..yqq..'], 14, -1),
         'down': (['nn....', 'nnnn..', '..nhh.', '..hHeh', '..nhhy', '..qq.y'], 14, 0)}
BINK = dict(l=('wi_turkey', 7.4), B=('wi_turkey', 5.2), b=('wi_turkey', 3.8), k=('wi_turkey', 1.2), W=('wi_turkey', 6.4), c=('wi_turkey', 6.2), t=('wi_turkey', 4.2), T=('wi_turkey', 8.0), m=('wi_turkey', 6.0), h=('wi_turkeyhead', 5.4), H=('wi_turkeyhead', 7.0),
            e=('wi_iron', .4), y=('wi_paint_yellow', 5.4), r=('wi_cranberry', 5.6), n=('wi_turkeyhead', 3.0), q=('wi_cranberry', 3.4), s=('wi_icesand', 6.6))
# the tale, by pose: body, head, how far the head is pushed (right, down), how high the body is over the ice, the feet right of the body's first column
TALE = {0: ('BOW', 'low', (0, -1), 4, (8, 11)), 2: ('BOW', 'low', (0, 0), 4, (8, 11)), 3: ('BOW', 'low', (-1, -2), 4, (8, 11)), 4: ('BOW', 'low', (0, 0), 4, (8, 11)), 5: ('BOW', 'low', (-1, -2), 4, (8, 11)),
        6: ('BOW', 'back', (0, 0), 4, (8, 11)), 9: ('REST', 'up', (0, 0), 4, (8, 11)), 10: ('REST', 'up', (0, 0), 4, (8, 16)), 11: ('LEAN', 'up', (0, -1), 3, (14, 19)), 12: ('LEAN', 'up', (0, -1), 0, None),
        15: ('LEAN', 'shut', (0, 0), 0, None), 17: ('REST', 'up', (0, 1), 2, (8, 11)), 18: ('BOW', 'low', (0, 0), 4, (8, 11)), 20: ('PUFF', 'shut', (1, 0), 4, (8, 11)), 21: ('PUFF', 'shut', (-1, 0), 4, (8, 11)),
        22: ('REST', 'up', (0, 0), 4, (6, 12)), 23: ('REST', 'up', (1, 0), 4, (8, 10)), 24: ('REST', 'up', (0, 0), 4, (5, 12)), 25: ('REST', 'up', (1, 0), 4, (8, 10)), 26: ('REST', 'up', (0, 0), 4, (6, 12)),
        27: ('REST', 'up', (1, 0), 4, (8, 10)), 28: ('REST', 'up', (0, 0), 4, (5, 12)), 29: ('REST', 'up', (1, 0), 4, (8, 10)), 30: ('REST', 'up', (0, 0), 4, (6, 12)), 31: ('BOW', 'down', (0, 0), 4, (8, 11))}
BODIES = dict(REST=REST, BOW=BOW, LEAN=LEAN, PUFF=PUFF)
STAY = 20                                                                     # until this pose it stands on the ice and is carried off with it; then it walks
FIRST = 33                                                                    # the column of its tail at pose 0


def place(p):
    gone = LAP / BEATS
    if p <= STAY:
        return int(round(FIRST - gone * p))
    a = FIRST - gone * STAY
    return int(round(a + (FIRST - a) * (p - STAY) / (BEATS - STAY)))


def leg(T, hip, x, top, foot, toe=3):
    n = int(foot) - int(top)
    for i in range(n + 1):
        T.dot(hip + (x - hip) * i / n, top + i, 'wi_vinered', 6.0)
    for i in range(1, toe):
        T.dot(x + i, foot, 'wi_vinered', 6.0)


def turkey(T, art, p, dusty=True):
    y = PLAN[art]['foot']
    x = place(p)
    body, head, (dx, dy), high, feet = at_pose(TALE, p)
    if feet:
        for h, f in zip((10, 13) if body == 'LEAN' else (8, 11), feet):
            leg(T, x + h, x + f, y - high - 1, y)
    else:                                                                     # it sits: both legs straight out in front
        for i in range(7):
            T.dot(x + 11 + i, y - (i > 5), 'wi_vinered', 6.0)
            T.dot(x + 11 + i, y - 1 - (i > 4), 'wi_vinered', 5.0)
        T.dot(x + 17, y - 2, 'wi_vinered', 6.0)
    if p in (11, 12):                                                         # a wing goes up as it slips
        T.sprite(WING[p - 11], x + 4, y - high - 7, BINK)
    rows, hx, hy = HEADS[head]
    base = y - high
    T.sprite(rows, x + hx + dx, base - hy + dy, BINK)
    T.sprite(BODIES[body], x, base, BINK)
    if head == 'low' or head == 'back' or head == 'down':
        T.sprite(rows, x + hx + dx, base - hy + dy, BINK)
    if dusty and p <= STAY:                                                   # the sand falls on its tail first, then on its back, then on its head
        lim = float(edge(art, y - 4, 0))
        coat = T.isa('wi_turkey', 'wi_turkeyhead')
        for i in range(24):
            on = np.nonzero(coat[:, min(63, x + i)])[0]
            if x + i < lim - 1 and len(on) and _hash(i, 5, 3) < (.8 if p < 20 else .35):
                T.dot(x + i, on[0], 'wi_icesand', 7.6)
                if _hash(i, 6, 3) < .35:
                    T.dot(x + i, on[0] + 2, 'wi_icesand', 6.4)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    pines(T, art)
    beds(T, art)
    dike(T, art)
    ice(T, art, p)
    vines(T, art, p)
    berries(T, art, p)
    tongues(T, art, p)
    cracks(T, art, p)
    mirror(T, art, p)
    sand(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    fan(im, art, p)
    T = Tones()
    truck(T, art, p)
    T.lay(im)
    T = Tones()
    turkey(T, art, p)
    T.lay(im)
    grains(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sand on the ice')


if __name__ == '__main__':
    skies = {'pink dusk': [(y, pk.shade('wi_pinkdusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
