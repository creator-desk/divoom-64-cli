"""kites-on-ice: a dog hunts the shadow of a dragon kite's tail over the ice until the tail itself comes down behind it; Wisconsin, for 27 January 2029, on a 64x64 LED panel.

The picture. A wide white lake at noon under a clear deep blue sky. Three great kites of soft bright cloth sway over it: a mint green dragon with a rose crest, golden horns and a lilac tuft at the end of its tail, a golden octopus, and a rose red fish with teal fins. Their lines run down side by side to plum coloured bags on the ice. Two children lie on their backs on mats and look up, the left one with an arm that points and a knee up, the right one with an arm behind the head and one leg crossed over the other. A red-brown dachshund with a teal collar runs between them and the kites. Grown-ups and a small child stand further out, and a low wooded shore with a few roofs closes the lake. The ice is pale and swept, with two windows of dark clear ice.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dog runs after the blue shadow of the dragon's tail. The wind swings the tail, the shadow turns and slides away under the dog's nose; the dog skids, turns and goes after it, to the left and back to the right, and pounces. Then the wind drops. The kites sink a little, the octopus lets its arms hang, and the shadow slips off behind the dog, which sniffs the bare ice where it was. Behind it the real tail comes down and strokes along its back. The dog freezes, the right child sits up and laughs, the left one kicks both legs. The dog turns round, nose to tuft.

How the loop closes. The wind fills the kites again and the tail lifts off the ice. The dog gazes up after it, and as the tail climbs, its shadow slides out over the ice to the other side. The dog sees it, turns and runs, and is where it was. The shadow lies further to the right of the tail the higher the tail is, so tail and shadow meet only where the tail touches the ice.

The face. The shore lies on row 45 instead of 35. The dragon is stretched out below the date and has no paws, the fish is smaller and stands in the column at the left, the octopus hangs in the column at the right. Clock and date stand on plain blue sky with the light text pair, and nothing changes at x 10-54 above row 28. The story is the same in both versions.

Facts, from written sources (the news pages of the University of Wisconsin and Madison's newspapers; makers of large kites). Kites on Ice was a winter festival in Madison from the late 1990s to the middle of the 2000s, held on the frozen Lake Monona and later on Lake Mendota. Its largest kites were as big as a lorry with its trailer. Octopus kites are soft kites which the wind fills; they are sold from 4 m long, and those of the large shows are 10 to 30 m. A large soft kite is tied to an anchor and is often steadied by a second kite on the same line.

Sizes. The dog is 18 px long in a run, half as long again as life, the lying children 26 to 27 px, about 20 px to the metre on their row; the grown-ups on the far ice are 5 px tall, about 3 px to the metre. At that second scale the dragon is about 30 m long with its tail, the octopus 7 m and the fish 6 m.

Where it departs from them. The kites are an invention and copy no maker's kite. They hang far lower and closer together than anyone would fly them, no steadying kite is shown, and the lines are thicker than life. A tail of that size would be much larger beside the dog; here it is drawn at the dog's own scale at its tip. Shadows at noon in January would be about twice as long as things are high; people and dog have short ones. The tail's shadow is moved for the story and is not worked out from the sun. Heads are larger than life. The picture shows no named place and no banner of the festival.

Set here: the ramps wi_mintcloth, wi_rosecloth, wi_goldcloth and wi_sausagedog; `at_pose`, `between`, `smooth`, `tube`, `swaying`, `tail_end`, `shadow_end`, `dragon_path`, `tassel`, `dragon`, `fish`, `octopus`, `line`, `lying`, `mitten`, `mat`, `child_a`, `child_b`, `dog`, `tail_shadow` and `kite_shadow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kites-on-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Kites on the Ice", "category": "creative",
        "description": "A fish, an octopus and a long dragon, all of soft bright cloth, sway over a frozen Wisconsin lake at noon. Children lie on their backs to look, and a dog hunts the shadow of the dragon's tail, until the tail itself comes down behind it. "
                       "#kites #wisconsin #pixelart"}
# the series' two text pairs: here the light one stands on the deep blue of noon
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'wi_goldcloth': pk.make_ramp(['#5E2840', '#AC5430', '#EC9830', '#FCC844', '#FFE88C', '#FFFBE0']),
    'wi_mintcloth': pk.make_ramp(['#0C3A52', '#167070', '#34AE88', '#7CDC9A', '#C4F2B8', '#F8FFE8']),
    'wi_rosecloth': pk.make_ramp(['#48103C', '#8C1C4C', '#D43C54', '#F6745E', '#FEB48E', '#FFE8D0']),
    'wi_sausagedog': pk.make_ramp(['#260E1A', '#58221E', '#8E3C24', '#C26C38', '#E8AA6C', '#FBE2BC']),
    # ---- from the opener of the series
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_blueice': pk.make_ramp(['#0C1C34', '#183654', '#2A5878', '#5086A6', '#8EB8D2', '#DCECF0']),
    'wi_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'wi_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'wi_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_rinkice': pk.make_ramp(['#50688A', '#7A96B2', '#A8C0D0', '#CEDEE4', '#EAF2F0', '#FFFFFA']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'wi_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
})
# drawn in quarter steps
FINE = ('wi_blueice', 'wi_hardblue', 'wi_rinkice', 'wi_snowshade', 'wi_whiteice',)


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

# hor: the row where the lake ends; way: the row the dog runs on; sky: steps by row; line: how far a kite line moves right for each row down
PLAN = {
    True: dict(hor=35, way=47, sky=[(0, 2.0), (12, 2.8), (24, 4.2), (35, 6.0)], lean=1.6, line=.06),
    False: dict(hor=45, way=54, sky=[(0, 2.2), (16, 3.0), (28, 3.8), (45, 6.0)], lean=1.6, line=.06),
}
ICE, CLEAR, SHADE = 'wi_rinkice', 'wi_blueice', 'wi_whiteice'


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def between(table, p):
    """A value that runs straight from one entry to the next."""
    k = sorted(table)
    v = np.array([np.atleast_1d(table[q]) for q in k], float)
    return np.array([np.interp(p, k, v[:, i]) for i in range(v.shape[1])])


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


def cloth(T, on, name, step, up=1.0, down=1.0):
    """A soft body: its left edge in the sun, its right edge in shade."""
    T.put(on, name, step)
    T.lift(on & ~shifted(on, 1, 0), up)
    T.lift(on & ~shifted(on, -1, 0), -down)
    return on


def smooth(pts, n=60):
    """A curve through points (column, row), sampled evenly."""
    P = np.array(pts, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, 24, endpoint=False):
            a, b, c, d = P[i - 1:i + 3]
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out + [P[-2]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(out, axis=0).T))]
    u = np.linspace(0, s[-1], n)
    return np.c_[np.interp(u, s, out[:, 0]), np.interp(u, s, out[:, 1])], s[-1]


def tube(path, r0, r1):
    """A soft tube along a path: its mask, how far along it each pixel lies (0-1), and how far across (-1 the upper or left edge, 1 the other)."""
    n = len(path)
    d2 = np.stack([(XX - x) ** 2 + (YY - y) ** 2 for x, y in path])
    i = d2.argmin(0)
    r = r0 + (r1 - r0) * i / (n - 1)
    t = np.gradient(path, axis=0)
    t /= np.maximum(1e-6, np.hypot(t[:, 0], t[:, 1]))[:, None]
    nx, ny = -t[:, 1], t[:, 0]
    side = np.where(nx * -.45 + ny * -.9 > 0, -1.0, 1.0)                        # which side looks at the sun, up and to the left
    c = ((XX - path[i, 0]) * nx[i] + (YY - path[i, 1]) * ny[i]) * side[i] / r
    return np.sqrt(d2.min(0)) <= r, i / (n - 1), np.clip(c, -1.2, 1.2)


# ---- the wind, and the way of the dragon's tail and its shadow
WIND = {0: 1, 14: 1, 19: 0, 25: 0, 30: 1}
# the tail's end, columns and rows above the dog's way
TAIL = {True: {0: (10, 26), 2: (11, 27.5), 3: (11, 25), 5: (9, 19), 7: (8, 14), 9: (7, 10.5), 10: (7, 11), 12: (8, 18), 14: (9, 21), 15: (9, 20), 16: (11, 15), 17: (14, 10), 18: (19, 4), 19: (24, 1), 20: (28, 2), 21: (31, 6), 22: (34, 7),
              23: (34, 7), 24: (26.5, 2), 26: (26.5, 2), 27: (24, 6), 28: (19, 13), 29: (13, 20), 30: (11, 23.5), 32: (10, 26)}}
TAIL[False] = {k: (x, min(y, 7 + .45 * (y - 7))) for k, (x, y) in TAIL[True].items()}                  # the face has less sky for it


# at most one great kite changes at a pose, and none of them where the dog leaps or turns if it can be helped
OCTO = {0: (-.6, .76), 4: (0, .88), 9: (1.5, 1), 14: (3, .9), 15: (4, .7), 19: (5.2, .5), 23: (6.4, .45), 25: (7.4, .76)}      # how far its wave has come, in eighths, and how full of wind it is
FISHES = {0: (1, 0), 3: (0, 1), 7: (1, 1), 16: (1, 0), 17: (2, 1), 20: (2, 0), 28: (1, 0)}            # the fish: rows lower, and its tail


LOW = {0: 0, 18: 1, 26: 0}                                                    # the dragon's head and back, rows lower
SAG = {0: 0, 18: .5, 20: 1, 26: .5, 31: 0}                                    # and its body
SWAY = {0: 0}                                                                 # sixteenths of a wave along the dragon, added up; it rests while the dog turns
for _p, _d in {2: 1, 6: 1, 8: 1.2, 10: 1, 13: 1.4, 18: 1.2, 21: 1.2, 22: 1.4, 23: 1, 31: 1.4}.items():
    SWAY[_p] = SWAY[max(SWAY)] + _d


def swaying(p):
    return at_pose(SWAY, p) * 2 * np.pi / (max(SWAY.values()) + 1)


def tail_end(art, p):
    x, h = between(TAIL[art], p)
    return x, PLAN[art]['way'] - h, h


def shadow_end(art, p):
    x, h = between(TAIL[True], p)
    return x + PLAN[art]['lean'] * h


# ---- sky, shore, ice
def country(T, art):
    P = PLAN[art]
    H = P['hor']
    T.put(YY < H, 'wi_hardblue', whole(sky_steps(P['sky'], YY) + .4 * np.clip(1 - XX / 40.0, 0, 1) * np.clip((YY - (6 if art else 27)) / 10.0, 0, 1), 4))
    far = H - 1.8 - 1.5 * vn(XX / 11.0, 0 * XX, 1.0, 15)
    T.put((YY >= np.round(far)) & (YY < H), 'wi_snowshade', 3.4)
    wood = H - 1.0 - 2.0 * vn(XX / 7.0 + 3, 0 * XX, 1.0, 17)
    T.put((YY >= np.round(wood)) & (YY < H), 'wi_hillside', whole(2.4 + 1.2 * (vn(XX / 1.8, YY, 1.0, 18) - .4), 2))
    for x, w, name, v in ((3, 3, 'wi_barnred', 4.0), (25, 3, 'wi_drystone', 4.0), (58, 2, 'wi_brick', 4.0)):
        T.put(box(x, H - 2, x + w - 1, H - 1), name, v)
        T.put(box(x, H - 2, x + w - 1, H - 2), ICE, 4.2)


# windows of clear ice: corners, and the crack that forks through each and runs on over the pale ice
WINDOWS = {True: [([(26, 52.6), (30, 50.4), (34, 51.6), (37.4, 51), (38, 54), (35, 57.4), (30, 57.8), (27, 56)], [[(25, 60), (31, 55), (40, 50)], [(31, 55), (36, 58)]]),
                  ([(-1, 43), (5, 42), (10, 43), (13, 44.6), (8, 46.6), (-1, 47)], [[(0, 46), (5, 44), (16, 43)]])],
           False: [([(27, 57), (31, 55.6), (35, 56.4), (37.4, 58), (35, 61), (30, 61.4)], [[(26, 62), (31, 59), (39, 55)], [(31, 59), (36, 60)]]),
                   ([(-1, 49), (4, 48.4), (9, 49), (12, 50.4), (6, 52.4), (-1, 52.4)], [[(0, 52), (5, 50), (14, 49)]])]}
LOBES = {True: [(52, 46, 11, 2.4, 31), (20, 53, 10, 2.0, 37), (52, 61, 12, 2.6, 41)], False: [(52, 50, 10, 2.0, 31), (20, 58, 8, 1.6, 37)]}


def scratch(T, pts, up, white=None):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for t in np.linspace(0, 1, n):
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            if 0 <= x < N and 0 <= y < N:
                on = (XX == x) & (YY == y) & ~T.cut
                T.cut |= on
                if white is not None:
                    T.put(on & T.isa(CLEAR), CLEAR, white)
                T.lift(on & T.isa(ICE), up)


def ice(T, art):
    H = PLAN[art]['hor']
    near = (YY - H) / (N - H)
    T.put(YY >= H, ICE, whole(np.interp(near, [0, .3, 1], [3.3, 3.0, 2.6]), 4))
    for x, y, a, b, seed in LOBES[art]:
        r = np.hypot((XX - x) / a, (YY - y) / b) + .6 * (vn(XX / 4.0, YY / 1.6, 1.0, seed) - .5)
        T.lift((YY >= H) & (r < 1), .5)
    for pts, lines in WINDOWS[art]:
        m = poly(pts)
        inner = shifted(m, 1, 0) & shifted(m, -1, 0) & shifted(m, 0, 1) & shifted(m, 0, -1)
        T.put(m, CLEAR, np.where(inner, 3.4, 5.6))
        for line in lines:
            scratch(T, line, .6, 8.6)


def cast(T, m):
    """A shadow lying flat: clear blue on the pale ice, a little darker in a window."""
    m = m & ~T.fallen
    T.fallen |= m
    T.put(m & T.isa(ICE), SHADE, 1.75)
    T.lift(m & T.isa(CLEAR), -.6)


# ---- the three great kites
DRAGON = ['....oo........',
          '..r.oGoo......',
          '.rr.GGGo......',
          'rr.GGGGGG.....',
          '.rGGGGeGGGGG..',
          'rrGGGGGGGGGGG.',
          '.rgggggggggnG.',
          'rrgggggkkkkgg.',
          '..gccccccccck.',
          '...ccccccccc..']
DINK = dict(G=('wi_mintcloth', 6.8), g=('wi_mintcloth', 5.0), k=('wi_mintcloth', 2.2), n=('wi_mintcloth', 2.6), e=('wi_hair', 0), c=('wi_goldcloth', 8.4), o=('wi_goldcloth', 6.4), r=('wi_rosecloth', 5.0))


def dragon_path(art, p):
    w = float(between(WIND, p // 2 * 2)[0])
    ex, ey, _ = tail_end(art, p)
    sway, s = swaying(p), at_pose(SAG, p)
    top = 7.5 if art else 35.6
    amp = (1.6 if art else 2.6) - .5 * (1 - w)
    body = [(x, top + s + amp * min(1, (54 - x) / 12) * np.sin(x / (6.6 if art else 4.8) + sway)) for x in (52, 48, 44, 38, 32, 26, 20, 14)]
    bend = [(7.5, top + 2 + s), (4.0, top + (6.5 if art else 5.5) + 1.5 * s)]
    y0 = bend[-1][1]
    x0 = 4.0
    wag = 1.6 * np.sin(sway)
    bend += [(x0 + .10 * (ex - x0) + wag * .5 - 1, y0 + .36 * (ey - y0)), (x0 + .42 * (ex - x0) - wag * .7 - .5, y0 + .72 * (ey - y0))]
    return smooth(body + bend + [(ex, ey)], 150)


def tassel(T, x, y, d, turn):
    """The end of the tail: a soft tuft of three cloth tongues."""
    d = d / max(1e-6, np.hypot(*d))
    q = np.array([-d[1], d[0]])
    m = np.zeros((N, N), bool)
    for k, (a, b) in enumerate(((3.6, -2.0), (4.4, .2 + .8 * turn), (3.4, 2.2))):
        e = np.array([x, y]) + d * a + q * b
        one = thick((x, y), e, .9, .65)
        T.put(one, 'wi_cloth_plum', (8.0, 6.8, 5.8)[k])
        m |= one
    return m


def dragon(T, art, p):
    path, long = dragon_path(art, p)
    m, along, c = tube(path, 2.7 if art else 2.5, .9)
    # a crest of rounded fins along the back
    for i in range(6, int(len(path) * .66), 9 if art else 11):
        t = path[min(i + 2, len(path) - 1)] - path[i - 2]
        t /= max(1e-6, np.hypot(*t))
        q = np.array([-t[1], t[0]])
        q = q if q @ (-.35, -.95) > 0 else -q
        r = 2.7 - 1.8 * i / len(path)
        a = path[i] + q * (r - .3)
        T.put(thick(a, a + q * (1.9 - .9 * i / len(path)) + t * .8, 1.3 - .4 * i / len(path), .6) & ~m, 'wi_rosecloth', 5.2 if i % 16 else 5.8)
    cell = np.floor(along * long / 5.0)
    seam = (np.abs(along * long / 5.0 - cell) < .13) & (along < .72)
    T.put(m, 'wi_mintcloth', whole(5.6 - 1.7 * c - .7 * seam, 2))
    T.put(m & (c > .42) & (along < .8), 'wi_goldcloth', whole(8.4 - 1.6 * (c - .4) - .9 * seam, 2))
    d = path[-1] - path[-5]
    T.tuft = tassel(T, *path[-1], d, (p // 2) % 2)
    # two pairs of small paws
    s = at_pose(LOW, p)
    for x in (43, 22) if art else ():                                          # so near the ice, paws would make it walk
        i = int(np.argmin(np.abs(path[:90, 0] - x)))
        a = path[i]
        cloth(T, thick((a[0], a[1] + 2), (a[0] - 1.5, a[1] + 4.4), 1.1, .9), 'wi_mintcloth', 4.4, .6, .6)
        T.put(box(round(a[0] - 2.5), round(a[1] + 5), round(a[0] - .5), round(a[1] + 5)), 'wi_goldcloth', 7.6)
    foot = (12 if art else 40) + s
    T.sprite(DRAGON, 49, foot, DINK)
    return 60, foot


# the fish, drawn looking right
FISH = {
    True: ['..........yYYy.......',
           '........yYyYyYy......',
           '........rRRRRRrr.....',
           '......rRRpRRRRRRrr...',
           'yy...rRRpRRRpRRRRRr..',
           'YYy.rRRpRRRpRRRRReRr.',
           '.YYyrrRpRRRpRRRRRRrRr',
           '.yYYrrrPrrrPrryyrrrrk',
           '.yYyrrrPrrrPrryYyrrk.',
           'yYy..rrrPrrrPrryYrr..',
           'yy....qrrPrrrrrrrq...',
           '.......cqrrrrrrqc....',
           '.........ccccc.......',
           '..........yYy........',
           '...........yy........'],
    False: ['.......yYy.....',
            '......yYyYy....',
            '.....rRRRRRr...',
            'yy..rRpRRRRRr..',
            'YYyrRpRRpRRReR.',
            '.YYrrpRRpRRRrRr',
            '.yYrrPrrPryyrrk',
            'yYy.rrPrrryYrr.',
            'yy...cqrrrrrc..',
            '.......cccc....',
            '........yy.....'],
}
FINK = dict(r=('wi_rosecloth', 4.4), R=('wi_rosecloth', 5.8), p=('wi_rosecloth', 7.6), P=('wi_rosecloth', 5.8), q=('wi_rosecloth', 3.2), k=('wi_rosecloth', 2.0), e=('wi_hair', 0), c=('wi_goldcloth', 8.6), y=('wi_cloth_teal', 4.8), Y=('wi_cloth_teal', 6.4))


def fish(T, art, p):
    sink, wag = at_pose(FISHES, p)
    x, foot = (37, 29) if art else (0, 20)
    if art:                                                                    # beside the clock it stands still, and only its tail moves
        foot += sink
    rows = FISH[art]
    # the tail fin swings: its columns stand a row higher or lower
    on = np.zeros((N, N), bool)
    edge = 4 if art else 3
    body = [r[:edge].replace('y', '.').replace('Y', '.') + r[edge:] for r in rows]
    fin = [''.join(ch if ch in 'yY' and i < edge else '.' for i, ch in enumerate(r)) for r in rows]
    on |= T.sprite(fin, x, foot + (1 if wag else 0), FINK)
    on |= T.sprite(body, x, foot, FINK)
    return on, x + (17 if art else 11), foot - (4 if art else 3)


ARMS = [(-4.5, 1.0, 1.45, 15, .0), (-3.4, 3.0, 1.30, 16.5, 1.3), (-1.5, 4.6, 1.15, 15, 2.5), (.6, 5.4, 1.0, 13.5, 3.7), (2.4, 5.2, .82, 12, 5.0), (4.0, 4.2, .62, 10, .8)]


def octopus(T, art, p):
    q, w = at_pose(OCTO, p)
    sink = round(2 * (1 - w) + .01) if art else 0
    cx, cy, rx, ry = (30.5, 18 + sink, 5.8, 6.0) if art else (59, 9, 4.6, 5.2)
    sway = 2 * np.pi * q / 8
    on = np.zeros((N, N), bool)
    for k in (5, 4, 0, 3, 1, 2) if art else (0, 3, 1, 2):
        dx, dy, a, long, ph = ARMS[k]
        if not art:                                                 # four slim arms with sky between them
            dx, dy, long, ph = 2.1 * k - 3.1, 3.6, (12, 15, 13.5, 11)[k], .35 * k
        a0 = np.pi - (np.pi / 2 - .1) * (.55 + .45 * (1 - w)) * (.35 + a / 1.45 * 0 + k * .17) if art else np.pi / 2
        x, y = cx + dx, cy + dy
        pts = [(x, y)]
        for j in range(1, 6):
            b = a0 + (.32 if art else .2) * np.sin(j * 1.25 + ph - sway)
            x, y = x + np.cos(b) * long / 5, y + np.sin(b) * long / 5
            if not art and y < 29:
                x = min(max(x, 56), 62.4)
            pts.append((x, y))
        path, _ = smooth(pts, 50)
        m, along, c = tube(path, 1.75 if art else .8, .6 if art else .5)
        if not art:
            m &= (XX >= 55) | (YY >= 28)
        T.put(m, 'wi_goldcloth', whole((5.4 if k % 2 else 6.4) - 1.2 * c - .8 * along, 2))
        T.put(m & (c > .3) & (np.floor(along * 9) % 2 == 0) & (along < .9), 'wi_rosecloth', 5.6)
        on |= m
    X, Y = (XX - cx) / rx, (YY - cy) / ry
    m = X ** 2 + Y ** 2 <= 1
    light = np.sqrt(np.clip(1 - X ** 2 - Y ** 2, 0, 1)) * .45 - .55 * X - .7 * Y
    T.put(m, 'wi_goldcloth', whole(4.9 + 2.6 * light, 1))
    for x, y in (((-2, -3), (1, -4), (-4, 0)) if art else ((-2, -2), (1, -3))):
        T.put(box(cx + x, cy + y, cx + x + 1, cy + y), 'wi_goldcloth', 4.0)
    for x in ((-2.6, 1.4) if art else (-2, 1)):
        T.dot(cx + x, cy + 2, 'wi_hair', 0)
    return on | m, cx + (2 if art else -1), cy + ry - 1


def line(T, x, y, art, foot):
    """A kite line down to its bag of snow on the ice."""
    for r in range(int(y), foot):
        on = (YY == r) & (XX == round(x + PLAN[art]['line'] * (r - y)))
        T.put(on & T.isa('wi_hardblue'), 'wi_hardblue', 7.4)
        T.put(on & T.isa('wi_hillside', 'wi_snowshade'), 'wi_hillside', 6.0)
        T.lift(on & T.isa(ICE), -1.6)
    return round(x + PLAN[art]['line'] * (foot - y))


# ---- people far out, by hand
FOLK = {'hold': ['.aa.', '.ss.', 'cccc', '.cc.', '.cc.', '.ll.', '.ll.'], 'stand': ['.aa', '.ss', 'ccc', 'ccc', '.ll', '.ll'], 'wee': ['aa', 'ss', 'cc', 'll']}


def folk(T, x, foot, kind, a, s, c, flip=False):
    rows = FOLK[kind]
    cast(T, box(x + 1, foot, x + 5, foot))
    T.sprite(rows, x, foot, dict(a=a, s=('wi_skin', s), c=c, l=('wi_denim', 1.6)), flip)


def bag(T, x, foot):
    cast(T, box(x + 1, foot, x + 4, foot))
    T.put(box(x - 1, foot - 1, x + 1, foot), 'wi_cloth_plum', 3.4)
    T.put(box(x - 1, foot - 1, x, foot - 1), 'wi_cloth_plum', 5.4)


# ---- the children on their backs
def ink(skin, hair, hat, band, bob):
    return dict(s=('wi_skin', skin), S=('wi_skin', skin + .8), n=('wi_skin', skin + 1.2), r=('wi_skin', skin - .8), m=('wi_skin', max(0, skin - 1.8)), M=('wi_skin', max(0, skin - 3.4)), e=('wi_hair', 0), h=('wi_hair', hair), a=hat, A=(hat[0], hat[1] + 1.4), q=(hat[0], hat[1] - 1.4), b=band, o=bob)


HEAD = {'look': ['..oo...', '.aaAA..', 'qaaaAA.', 'qaaaaA.', 'bbbbbb.', 'hhssSS.', 'hhsseS.', 'hrsssSn', '.sssmS.', '..sss..'],
        'laugh': ['..oo...', '.aaAA..', 'qaaaAA.', 'qaaaaA.', 'bbbbbb.', 'hhssSS.', 'hhsseS.', 'hrsssSn', '.sssrM.', '..ssS..']}


def lying(rows):
    """An upright head looking right, laid on its back: the hat to the left, the nose up."""
    return [''.join(r[i] for r in rows) for i in range(len(rows[0]) - 1, -1, -1)]


def mitten(T, x, y, name, step):
    T.put(box(round(x) - 1, round(y) - 1, round(x), round(y) + 1), name, step)


KID = {'a': dict(ink=ink(3.6, .8, ('wi_newgrass', 5.6), ('wi_cloth_white', 7.0), ('wi_cloth_white', 7.6)), coat=('wi_cloth_raspberry', 5.8), legs=('wi_cloth_plum', 4.4), boot=('wi_cloth_teal', 3.4), mitt=('wi_cloth_teal', 5.0), mat=('wi_paint_yellow', 6.0)),
       'b': dict(ink=ink(7.0, 4.0, ('wi_cloth_plum', 5.0), ('wi_cloth_plum', 8.0), ('wi_paint_yellow', 6.6)), coat=('wi_cloth_teal', 5.0), legs=('wi_paint_yellow', 5.0), boot=('wi_cloth_plum', 3.0), mitt=('wi_cloth_plum', 6.4), mat=('wi_paint_blue', 3.0))}


def mat(T, K, x0, x1, foot):
    cast(T, box(x0 + 2, foot + 1, x1 + 2, foot + 1))
    m = poly([(x0 + 2, foot - 2), (x1 + 2, foot - 2), (x1, foot + 1), (x0, foot + 1)])
    T.put(m, *K['mat'])
    T.lift(m & (YY == foot), -1.4)


def child_a(T, art, p):
    """At the left, the head to the left: one knee up, an arm that points at the dragon's tail."""
    K = KID['a']
    x, foot = (2, 61) if art else (1, 62)
    fun = 22 <= p < 30
    mat(T, K, x - 1, x + 25, foot + 1)
    c, l = K['coat'], K['legs']
    kick = p % 2 if fun else 0
    cloth(T, thick((x + 17, foot - 1.8), (x + 23, foot - (1 if not fun else 3 + 2 * kick)), 1.6, 1.2), l[0], l[1] - 1, .4, .4)
    fx, fy = x + 24, foot - (1 if not fun else 3 + 2 * kick)
    T.put(box(fx, fy - 2, fx + 1, fy + 1), *K['boot'])
    m = thick((x + 10, foot - 2.2), (x + 17, foot - 1.8), 2.6, 2.3)
    T.put(m, *c)
    T.lift(m & ~shifted(m, 0, 1), 1.0)
    T.lift(m & ~shifted(m, 0, -1), -1.0)
    knee, sole = (x + 20.5, foot - 6.0), (x + 21.5, foot + .2)
    if fun:
        knee, sole = (x + 20, foot - 5.5 + kick), (x + 24, foot - 7 + 2 * kick)
    cloth(T, thick((x + 17, foot - 1.8), knee, 1.8, 1.5) | thick(knee, sole, 1.5, 1.2), l[0], l[1], .8, .6)
    T.put(box(round(sole[0]) - 1, round(sole[1]) - (1 if not fun else 1), round(sole[0]) + 1, round(sole[1]) + (0 if not fun else 0)), *K['boot'])
    T.sprite(lying(HEAD['laugh' if fun else 'look']), x, foot, K['ink'])
    a = (x + 11.5, foot - 3.2)
    if fun:
        h = (x + 15.5, foot - 5.0)
    else:
        q = at_pose({0: 0, 5: 1, 9: 2, 12: 1, 15: 2, 19: 3, 20: 4, 30: 1, 31: 0}, p)
        h = [(x + 14.5, foot - 11), (x + 13.5, foot - 11.5), (x + 12.5, foot - 12), (x + 14.5, foot - 10.5), (x + 16.5, foot - 9.5)][q]
        h = (h[0] + (0 if art else 2), h[1])
        if not art and 17 <= p < 22:                                          # the tail comes past low there: the arm stays out of its way
            h = (x + 16, foot - 7)
    m = thick(a, h, 1.35, 1.0)
    cloth(T, m, c[0], c[1] + .8, .6, 1.4)
    mitten(T, h[0] + .5, h[1] - .5, *K['mitt'])
    T.dot(round(h[0] + .5) + 1, round(h[1] - .5), *K['mitt'])                  # the thumb


def child_b(T, art, p):
    """At the right, the head to the right, hands behind it, one boot on the other knee; sits up on the elbows to see the dog."""
    K = KID['b']
    x, foot = (61, 60) if art else (62, 61)
    up = 21 <= p < 27
    c, l = K['coat'], K['legs']
    mat(T, K, x - 25, x - 1, foot + 1)
    hip = (x - 17, foot - 1.8)
    low = 0 if art else 2.2
    knee = (x - 20.5, foot - 6.2 + low)
    cloth(T, thick(hip, knee, 1.7, 1.5) | thick(knee, (x - 21.5, foot + .2), 1.5, 1.2), l[0], l[1] - 1.0, .4, .4)
    T.put(box(x - 23, foot - 1, x - 21, foot), *K['boot'])
    wag = (p // 2) % 2
    toe = (x - 24.5, foot - 7.5 - wag) if art else (x - 26, foot - 4 - wag)   # on the face it stays below the dog's paws
    cloth(T, thick(hip, (x - 18.5, foot - 6.4 + low), 1.7, 1.5) | thick((x - 18.5, foot - 6.4 + low), toe, 1.4, 1.1), l[0], l[1], .8, .6)
    T.put(box(round(toe[0]) - 1, round(toe[1]) - 1, round(toe[0]), round(toe[1]) + 1), *K['boot'])
    if up:
        sh = (x - (9.5 if art else 7.5), foot - 6.5)
        cloth(T, thick((sh[0] + .5, sh[1] + 1), (x - (6 if art else 4), foot - 1), 1.4, 1.2), c[0], c[1] - 1.2)
        mitten(T, x - (6 if art else 4), foot, *K['mitt'])
        m = thick(hip, sh, 2.4, 2.4)
        cloth(T, m, *c)
        T.sprite(HEAD['laugh'], round(sh[0]) - 3, round(sh[1]) - 2, K['ink'], True)
    else:
        m = thick((x - 9, foot - 2.2), hip, 2.6, 2.3)
        T.put(m, *c)
        T.lift(m & ~shifted(m, 0, 1), 1.0)
        T.lift(m & ~shifted(m, 0, -1), -1.0)
        cloth(T, thick((x - 9.5, foot - 2), (x - 3, foot - .2), 1.3, 1.2), c[0], c[1] - 1.0, .4, .4)
        T.sprite([r[::-1] for r in lying(HEAD['look'])], x - 9, foot - 1, K['ink'])
        cloth(T, thick((x - 10, foot - 1.2), (x - 4, foot + .3), 1.0, .9), c[0], c[1] + .8, .4, .8)


# ---- the dog, drawn looking right
COAT = dict(b=('wi_sausagedog', 4.2), l=('wi_sausagedog', 5.6), d=('wi_sausagedog', 2.4), t=('wi_sausagedog', 7.2), n=('wi_hair', 0), e=('wi_hair', 0), y=('wi_cloth_teal', 6.0))
DOG = {
    'run1': ['..............bb..', '.............lbeb.', 'l.........ddddbbbn', '.l.........ddybttt', '..bllllllllllyy...', '...bbbbbbbbbbbb...', '..bbbbbbbbbttbbb..', 'tbb..........dbbt.', '................t.'],
    'run2': ['.............bb...', '............lbeb..', '.............dbbbn', '.l........dddybttt', 'l.bllllllllldyy...', '..bbbbbbbbbbbb....', '...bbbbbbbttbb....', '....bbb..bbbd.....', '......tt.t........'],
    'skid': ['.l...........bb...', 'l...........lbeb..', 'l...........ddbbbn', '.bllll......dybttt', '.bbbbblllllldyy...', '.bbbbbbbbbbbbb....', '..bbbbbbbbttbbb...', '...dbbb......dbbt.', '...ttt..........tt'],
    'front': ['.........', '..lbbbb..', '.ddbbbdd.', '.dbebebd.', '.dbbttbd.', '..btntb..', '..yyyyy..', '..bbtbb..', '..bb.bb..', '..tt.tt..'],
    'pounce': ['l.................', '.l................', '.bbll.............', '.bbbblll...bb.....', '.bbbbbbllllbeb....', '..bbbbbbbbdybbbn..', '..dbb..bbbddbttt..', '..dbb......bbbbt..', '..ttt........ttt..'],
    'sniff1': ['..l...............', '...l..............', '...bllllllll......', '...bbbbbbbbblbb...', '...bbbbbbbbdybeb..', '...bbbbbbbbddbbbt.', '...db.bd..bbd..bnn', '...tt.tt..tt.tt...'],
    'sniff2': ['...l..............', '..l...............', '...bllllllll......', '...bbbbbbbbblbb...', '...bbbbbbbbdybeb..', '...bbbbbbbbddbbbt.', '...db.bd..bbd.tnn.', '...tt.tt..tt.tt...'],
    'freeze': ['............bbb...', '...........lbbeb..', '..........ddbbbbn.', '..........ddbbtt..', '...........dyy....', 'llbllllllllbbb....', '...bbbbbbbbbbb....', '...bbbbbbbbttb....', '...db.bd..bb.bd...', '...tt.tt..tt.tt...'],
    'meet': ['..l...............', '..l...............', '..bl.........bb...', '..bbllllll..lbeb..', '..bbbbbbbblddbbbbn', '..bbbbbbbbbddybttt', '..bbbbbbbbbbbyy...', '..db.bd.ttbb......', '..tt.tt..tt.tt....'],
    'gaze': ['.............bbn..', '............bebb..', '...........lbbtt..', '...........ddbb...', '...........ddyy...', '..bllllllllbbb....', '.lbbbbbbbbbbbb....', 'l.bbbbbbbbbttb....', '..db.bd..bb.bd....', '..tt.tt..tt.tt....'],
}
# pose: drawing, middle column, looks left, rows above the ice
CHASE = {0: ('run1', 40, 0, 1), 1: ('run2', 44, 0, 0), 2: ('run1', 47, 0, 1), 3: ('skid', 49, 0, 0), 5: ('front', 48, 0, 0), 6: ('run2', 45, 1, 0), 7: ('run1', 41, 1, 1), 8: ('run2', 37, 1, 0), 9: ('run1', 33, 1, 1), 10: ('skid', 30, 1, 0),
         11: ('front', 30, 0, 0), 12: ('run2', 32, 0, 0), 13: ('run1', 36, 0, 1), 14: ('run2', 39, 0, 0), 15: ('pounce', 41, 0, 0), 16: ('sniff1', 41, 0, 0), 17: ('sniff2', 41, 0, 0), 18: ('sniff1', 41, 0, 0), 19: ('sniff2', 41, 0, 0),
         20: ('sniff1', 41, 0, 0), 21: ('freeze', 41, 0, 0), 24: ('meet', 41, 1, 0), 27: ('gaze', 40, 1, 0), 29: ('front', 37, 0, 0), 30: ('run2', 34, 0, 0), 31: ('run1', 37, 0, 1)}


def dog(T, art, p):
    kind, x, left, up = at_pose(CHASE, p)
    rows, foot = DOG[kind], PLAN[art]['way']
    w = len(rows[0])
    x0 = int(x - w // 2)
    n = 4 if kind == 'front' else 6
    cast(T, (box(x - n + 2, foot + 1, x + n + 2, foot + 1) | box(x - n + 4, foot + 2, x + n + 3, foot + 2)))
    return lambda: T.sprite(rows, x0, foot - up, COAT, bool(left))


def tail_shadow(T, art, p):
    """The dragon's tail once more, flat and blue on the ice: the end is sharp, what flies higher is lost."""
    x, g = shadow_end(art, p), PLAN[art]['way'] - 1
    h = tail_end(art, p)[2]
    if h < 1.2:
        return
    s = p // 2 * 2 * np.pi / 16
    pts = [(x + 3 + d, g + 1.2 * np.sin(d / 3.2 + s) - .1 * d) for d in np.arange(0, 15, 1.0)]
    m = np.zeros((N, N), bool)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        m |= thick(a, b, .8, .8)
    for a, b in ((-2.0, -2.0), (-5.0, -.6), (-3.4, 1.4)):
        m |= thick((x + 3.5, pts[0][1]), (x + 2 + a, pts[0][1] + b), 1.0, .6)
    cast(T, m & (YY >= PLAN[art]['hor'] + 1))


def kite_shadow(T, art, mask, off, row):
    """A kite's own shape, flat on the far ice."""
    y, x = np.nonzero(mask)
    m = np.zeros((N, N), bool)
    c = (y.min() + y.max()) / 2
    for a, b in zip(x + off, np.round(row + (y - c) * .12).astype(int)):
        if 0 <= a < N and 0 <= b < N:
            m[b, a] = True
    cast(T, m & (YY > PLAN[art]['hor'] + 1))


def scene(p, art):
    p %= BEATS
    T = Tones()
    T.cut = np.zeros((N, N), bool)
    T.fallen = np.zeros((N, N), bool)
    country(T, art)
    ice(T, art)
    K = T.copy()                                                              # the kites by themselves, to know where their lines and shadows go
    f, fx, fy = fish(K, art, p)
    o, ox, oy = octopus(K, art, p)
    dx, dy = dragon(K, art, p)
    foot = PLAN[art]['hor'] + (6 if art else 5)
    kite_shadow(T, art, o, 7 if art else -14, foot - 3)
    kite_shadow(T, art, f, 8, foot - 3)
    tail_shadow(T, art, p)
    late = dog(T, art, p)
    a = line(T, dx, dy, art, foot)
    b = line(T, fx, fy, art, foot + (1 if art else -2))
    c = line(T, ox, oy, art, foot - (3 if art else 0))
    for x, r in ((a, foot), (b, foot + (1 if art else -2)), (c, foot - (3 if art else 0))):
        bag(T, x, r)
    fish(T, art, p)
    octopus(T, art, p)
    folk(T, 57 if art else 54, PLAN[art]['hor'] + 4, 'hold', ('wi_barnred', 4.6), 6.6, ('wi_paint_blue', 4.0), True)
    folk(T, 39 if art else 24, PLAN[art]['hor'] + 3, 'stand', ('wi_cloth_white', 6.0), 3.0, ('wi_barnred', 4.4), True)
    folk(T, 44 if art else 29, PLAN[art]['hor'] + 3, 'wee', ('wi_goldcloth', 5.6), 3.4, ('wi_cloth_teal', 4.4))
    behind = p < 20 or p > 26
    if behind:
        dragon(T, art, p)
        late()
    else:
        late()
        dragon(T, art, p)
    child_b(T, art, p)
    child_a(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kites over a frozen lake')


if __name__ == '__main__':
    skies = {'blue noon': [(y, pk.shade('wi_hardblue', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
