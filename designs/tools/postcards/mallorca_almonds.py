"""mallorca-almonds: a lamb asks one sheep after another for its mother, and she lies under a drift of almond petals all the time; Spain, the opener, for 14 February 2028, on a 64x64 LED panel.

The picture. An orchard of old almond trees on Mallorca in the middle of February: pale pink flower on bare, dark, crooked wood, the trees wide apart in two rows on dug red earth, new grass between them, a limestone range in blue air behind and a dry stone wall in front of us. The sun is low and stands outside the picture at the left. It lights left sides and upper edges, and violet shade runs away from every tree and every sheep to the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A lamb has lost its mother and calls. The near ewe lifts her head, chews, and is not the one. The next one looks up, then a third. Beside the lamb, at the foot of the nearest tree, lies a drift of fallen petals; the lamb stands next to it and calls the other way.
The drift opens an eye. A head comes out of it, then a ewe stands up, hindquarters first, and the petals slide off her back. The lamb turns, runs to her and drinks, and its tail goes.

How the loop closes. When the lamb has had enough the ewe rubs herself against the trunk, and that shakes a shower of petals out of the tree. She lies down under it, front knees first, shuts her eye and is covered again. The lamb has skipped off with its back to her, stands where it stood at the start and looks round for its mother. Nothing leaves the picture. At every moment of the first half her ear and her dark nose can be seen at the left end of the drift.

The face. The plain ends on row 35 instead of 25, the mountains are lower and the near tree stays outside column 47 as far down as row 27, so clock and date have plain blue sky and the dark text pair; nothing changes at x 10-54 above row 28. The third sheep stands at the right instead of the left. The tale is the same in both versions.

Facts, from written sources (the Balearic government's page on the red sheep of Mallorca; the herbarium of the University of the Balearic Islands and a nursery's page on the almond; the Majorca Daily Bulletin and guides to the island on the blossom). Almonds flower there from late January through much of February, white or pink, before the leaves.
Sheep graze under them, and dry stone walls frame the fields. The island's red sheep has a cream fleece that covers the trunk of the body and leaves head, legs and belly bare; those are an intense red. Its ears are thick and hang a little, ewes have no horns, the tail is short and triangular. Lambs are born dark and grow paler as their wool comes. Sheep stand up hindquarters first and lie down front knees first.

Sizes. The near ewes are 17 px long and 10 high at the back: about 14 px to the metre, 1.2 m and 0.7 m. The lamb is 11 px long and stands 7 high at the back, 0.5 m. The near tree would be 4 m high and runs off the top of the art. The whole trees behind are 5 to 22 px high.

Where it departs from them. The far sheep are drawn larger than the distance would make them, up to one and a half times, so that head and legs can be seen. A shower that covers a ewe in two seconds is far more than one rub would bring down. Most sheep on the island are of the white breed; the red one is rare, and is taken for its colour.

Set here for the series: the sp_* ramps and the text pairs; `limb`, `twigs`, `blossoms`, `far_tree`, `near_tree`, `treeshade`, `mountains`, `ground`, `wall` with `WALL`, `animal`, `footing`, and the sheep.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mallorca-almonds'
FRAMES, SPEED = 48, 200
META = {"title": "Almond Blossom", "category": "nature",
        "description": "Old almond trees in pale pink flower below the mountains of Mallorca, red earth and long morning shade. A lamb asks every sheep for its mother, and never looks at the drift of petals under the tree. "
                       "#almondblossom #lamb #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses
pk.register_ramps({
    'sp_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'sp_almond': pk.make_ramp(['#5E3E68', '#9A6A94', '#CE98B4', '#EEBCCC', '#FBDCDE', '#FFF5EE']),
    'sp_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'sp_redearth': pk.make_ramp(['#30204A', '#5C3254', '#944A42', '#C0704E', '#E0A276', '#F8D8AE']),
    'sp_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'sp_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'sp_limerange': pk.make_ramp(['#2C3C6C', '#4A6298', '#7290BC', '#AAB4C6', '#DCCDB8', '#F8E6C4']),
    'sp_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'sp_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'sp_sheepface': pk.make_ramp(['#2A121C', '#5C2A26', '#94482E', '#C2713F', '#E4A272', '#FAD8B0']),
    'sp_lamb': pk.make_ramp(['#20101A', '#44201F', '#743826', '#A65A38', '#D08E60', '#F2CCA0']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# hor: the row where the plain ends; foot: the row the near sheep stand on; sky: steps by row; range: the crest of the mountains as (column, row); trees: the far and middle trees as (column, foot row, height, seed)
PLAN = {
    True: dict(hor=25, foot=53, sky=[(0, 1.8), (8, 2.9), (15, 4.4), (22, 6.8)],
               crest=[(0, 17), (4, 15), (7, 15.5), (12, 11), (15, 9.4), (17, 10.6), (20, 10), (24, 13.5), (28, 13), (32, 16), (37, 15), (41, 17.5), (47, 18), (52, 17), (58, 19), (64, 18)],
               trees=[(26, 28, 6, 3), (35, 28, 6, 5), (18, 31, 11, 7), (41, 33, 12, 12), (4, 38, 22, 9)]),
    False: dict(hor=35, foot=54, sky=[(0, 2.95), (12, 3.2), (24, 3.9), (28, 5.2), (33, 7.4)],
                crest=[(0, 29), (5, 27.6), (9, 28), (14, 25.9), (18, 25.7), (21, 26.2), (25, 26), (30, 28.4), (36, 28), (42, 30), (48, 29.4), (56, 31), (64, 30)],
                trees=[(26, 38, 6, 3), (35, 38, 5, 5), (17, 40, 10, 7), (41, 42, 10, 12), (4, 41, 17, 9)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def around(m):
    return shifted(m, 1, 0) | shifted(m, -1, 0) | shifted(m, 0, 1) | shifted(m, 0, -1)


# ---- sky, mountains, ground
def sky(T, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY) + .5 * np.clip(1 - XX / 40.0, 0, 1) * np.clip((YY - (4 if art else 25)) / 10.0, 0, 1)
    T.put(YY <= P['hor'], 'sp_clearmorning', whole(st, 4))


def mountains(T, art):
    """A limestone range in blue air: one ragged crest, spurs that run down from it, each with a sunlit side at the left and a blue one at the right."""
    P = PLAN[art]
    H = P['hor']
    top = curve(P['crest'], XX) + 1.3 * (vn(XX / 1.7, 0 * XX, 1.0, 21) - .5)
    on = (YY >= np.round(top)) & (YY <= H)
    deep = (YY - top) / np.maximum(H - top, 1)
    side = XX + (YY - top) * .55 + 2.4 * vn(XX / 4.0, YY / 4.0, 1.0, 22)       # gullies lean away from the crest
    rib = vn(side / 5.2, YY / 9.0, 1.0, 23) - vn((side + 2.0) / 5.2, YY / 9.0, 1.0, 23) + .10 * (vn(XX / 1.6, YY / 1.3, 1.0, 26) - .5)
    lit = np.clip(rib * 7.5, -1.4, 2.8) * (1 - .7 * deep)
    T.put(on, 'sp_limerange', whole(3.9 + lit + 1.3 * deep, 2))
    foot = H - 1.2 - 1.6 * vn(XX / 5.0, 0 * XX, 1.0, 24)                        # holm oaks at the foot of the slopes
    T.put((YY >= foot) & (YY <= H), 'sp_corkoak', whole(4.6 + 1.6 * vn(XX / 1.8, YY, 1.0, 25), 2))


def ground(T, art):
    """Red earth with thin new grass coming up between the rows of trees, all running back to one point; long bars of shade from trees that stand outside the picture at the left."""
    P = PLAN[art]
    H, foot = P['hor'], P['foot']
    d = np.maximum(YY - H, 1)
    on = YY > H
    fan = (XX - 31) / (d + 1.0)
    T.put(on, 'sp_newgrass', whole(np.interp(d, [1, 6, 16, 32], [6.2, 5.6, 4.9, 4.6]) + 1.3 * (vn(XX / 5.0, d / 1.6, 1.0, 31) - .5) + .6 * (vn(XX / 1.7, d / 1.0, 1.0, 32) - .5), 2))
    rag = 1.1 * (vn(XX / 4.5, d / 1.5, 1.0, 33) - .5) + .5 * (vn(XX / 1.7, d / 1.0, 1.0, 34) - .5)
    dug = np.minimum(np.abs(fan - (1.24 if art else 1.75)) / (.44 if art else .50), np.abs(fan + (1.80 if art else 1.45)) / .66)                    # the strips dug under the two rows of trees
    clear = np.minimum.reduce([np.hypot((XX - 37) / 7.5, (YY - foot + 9) / 7) if art else np.hypot((XX - 39) / 7, (YY - foot + 11) / 5), np.hypot((XX - 15) / 8, (YY - foot + 8) / 8) if art else np.hypot((XX - 9) / 14, (YY - foot + 5) / 11), np.hypot((XX - (13 if art else 51)) / 3, (YY - (35 if art else 40)) / 2)]) + rag * .5 < 1                # plain grass behind the heads of the near ewes
    T.put(on & (dug + rag * .8 < 1) & ~clear, 'sp_redearth', whole(np.interp(d, [1, 10, 32], [7.0, 6.0, 5.2]) + 1.5 * (vn(XX / 3.0, d / 1.2, 1.0, 35) - .5), 2))
    for a, b, wide in ((.46, .10, .055), (.93, .05, .05)):                # shade that comes in from the left and thins out
        mid = H + (foot + 3 - H) * (a + b * XX / 64.0) + 1.2 * (vn(XX / 7.0, 0 * XX, 1.0, int(a * 100)) - .5)
        half = (foot - H) * wide * (1.15 - .75 * XX / 64.0)
        shade(T, art, on & (np.abs(YY - mid) < half + 1.1 * (vn(XX / 2.2, YY / 1.0, 1.0, 36) - .5)), 1.9)


GROUND = ('sp_newgrass', 'sp_redearth')


def shade(T, art, on, by=2.4):
    T.lift(on & T.isa(*GROUND), -by)


def treeshade(T, art, x, foot, tall):
    """The long shadow of a tree: away from the sun, to the right and a little toward us, a thin stem and then a broken crown."""
    P = PLAN[art]
    k = (foot - P['hor']) / 30.0
    u = XX - x
    mid = foot + 1 + u * .10
    stem = (u >= 0) & (u < tall * .6) & (np.abs(YY - mid) <= .6 + .8 * k)
    r = tall * .62
    crown = np.hypot((u - tall * 1.15) / r, (YY - mid) / (r * .22 + .6)) < .74 + .5 * vn(XX / 2.4, YY / 1.3, 1.0, int(x) + 40)
    shade(T, art, stem | crown, 2.0)


# ---- almond trees
def limb(T, pts, wide, name='sp_bark', step=2.6, dim=0.0):
    """A crooked limb through (column, row) points, `wide` px thick at its start and thinner toward its end, lit on its left."""
    n = 0
    total = sum(max(abs(b[0] - a[0]), abs(b[1] - a[1])) for a, b in zip(pts, pts[1:]))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        long = max(abs(x1 - x0), abs(y1 - y0), 1)
        level = abs(x1 - x0) > abs(y1 - y0) * 1.3
        for i in range(int(long * 2) + 1):
            t = i / (long * 2)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            w = max(1, int(round(wide * (1 - .75 * (n + long * t) / total))))
            for k in range(w):
                s = step + (2.6 if k == 0 and w > 1 else -.5 * k)
                if level:
                    T.dot(x, y + k, name, s - dim)
                else:
                    T.dot(x - w // 2 + k, y, name, s - dim)
        n += long


def blossoms(T, spots, seed, centre, size, high=8.4, low=3.0, lean=.55):
    """Loose clusters of blossom at (column, row, radius) spots, pale at the crown's sunny upper left and mauve at its lower right; frayed, so that sky shows between them."""
    cx, cy = centre
    rx, ry = size
    for i, (x, y, r) in enumerate(spots):
        d = np.hypot(XX - x, (YY - y) * 1.25)
        fray = _hash(XX, YY, seed + i % 7)
        on = d < r * (.62 + .62 * fray)
        sun = .5 - lean * ((x - cx) / rx * .6 + (y - cy) / ry * .8) - .34 * ((XX - x) + (YY - y)) / max(r, 1)
        s = low + (high - low) * np.clip(sun, 0, 1) + 1.0 * (_hash(XX, YY, seed + 50) - .5)
        T.put(on, 'sp_almond', whole(np.clip(s, 1.6, 9.4), 2))


def far_tree(T, x, foot, tall, seed, dim=0.0):
    """A small almond tree: a crooked trunk that forks low, and a flat, uneven crown with sky in it."""
    rnd = [float(_hash(i, seed, 3)) for i in range(60)]
    lean = (rnd[0] - .5) * .24 * tall
    fork = foot - tall * (.30 + .08 * rnd[1])
    wide = max(1, tall / 8.0)
    fx = x + lean * .5
    spots = []
    m = 3 if tall < 14 else 5
    tips = []
    for i in range(m):
        a = (i / (m - 1) - .5) * 2
        ex, ey = fx + a * tall * (.46 + .12 * rnd[10 + i]), foot - tall * (.66 + .24 * (1 - a * a) + .10 * (rnd[20 + i] - .5))
        mx, my = fx + a * tall * .22, fork - tall * (.10 + .12 * rnd[30 + i])
        tips.append([(fx, fork), (mx, my), (ex, ey)])
        n = max(2, int(tall / 4))
        for k in range(n):
            t = (k + .7) / n
            spots.append((mx + (ex - mx) * t + (rnd[40 + i] - .5) * tall * .16, my + (ey - my) * t - tall * .12 * (rnd[35 + k] - .3), max(.9, min(1.7, tall * (.068 + .036 * rnd[(i * 5 + k) % 50])))))
    spots += [(q[2][0], q[2][1], 1.2) for q in tips]                            # no bare tip stands up like a post
    for q in tips:
        limb(T, q, max(1, wide * .5), step=3.6 + dim)
    limb(T, [(x, foot), (x + lean * .2 + (.6 if tall > 14 else 0), foot - tall * .16), (fx, fork)], wide, step=2.6 + dim)
    blossoms(T, spots, seed, (fx, foot - tall * .68), (tall * .55, tall * .34), high=9.0, low=4.2)
    if tall > 14:
        for q in tips[1:-1]:                                                   # the limbs show again between the clusters
            limb(T, [q[0], ((q[0][0] + 2 * q[1][0]) / 3, (q[0][1] + 2 * q[1][1]) / 3)], 1, step=3.0)


# the nearest tree, whose trunk the heap lies against: limbs from thick to thin, (width, points)
NEAR = {
    True: [(6, [(56, 55), (55.4, 51), (57, 46), (55, 41), (56, 37)]), (4, [(55.6, 40), (52, 35), (52, 30), (47, 25), (46, 19)]), (3, [(56, 38), (60, 32), (59, 26), (63, 19)]), (3, [(52, 31), (54, 24), (53, 17), (56, 9)]),
           (2, [(48, 26), (42, 24), (38, 26)]), (2, [(47, 21), (43, 17), (44, 13), (40, 8)]), (1, [(43, 24), (39, 20), (36, 20)]), (2, [(54, 20), (51, 15), (52, 10), (49, 4)]), (1, [(60, 28), (64, 27)])],
    False: [(6, [(57, 56), (56.4, 53), (58, 49), (56, 45), (57, 41)]), (4, [(56.6, 44), (53, 39), (53, 35), (49, 32), (44, 31)]), (3, [(57, 42), (61, 37), (60, 31), (62, 24)]), (2, [(53, 37), (56, 31), (54, 26), (56, 20)]), (1, [(62, 25), (60, 18), (62, 11)]), (1, [(46, 31), (41, 30), (37, 32)]), (1, [(56, 21), (54, 15), (57, 10), (55, 6)])],
}
def uncross(T, name):
    """Give any flower that stands as a plus sign a fifth petal at its corner."""
    m = T.isa(name) & (T.step >= 0)
    arms = m & shifted(m, 1, 0) & shifted(m, -1, 0) & shifted(m, 0, 1) & shifted(m, 0, -1)
    corners = shifted(m, 1, 1) | shifted(m, -1, 1) | shifted(m, 1, -1) | shifted(m, -1, -1)
    for y, x in zip(*np.nonzero(arms & ~corners)):
        T.dot(x - 1, y - 1, name, 8.4)
        T.dot(x, y - 1, name, 8.4)


def twigs(limbs, seed, free):
    """Twigs that spring from the outer part of each limb, as short bent lines, and the places of the flowers along them; `free(x, y)` says where they may go."""
    lines, spots = [], []
    n = 0
    for w, pts in limbs[1:]:
        for (x0, y0), (x1, y1) in zip(pts[1:], pts[2:] + [pts[-1]]):
            long = max(abs(x1 - x0), abs(y1 - y0), 2)
            for k in range(int(long / 2) + 1):
                n += 1
                h = [float(_hash(n, seed, i)) for i in range(5)]
                t = min(1, (k + h[0]) * 2.0 / long)
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                a = -np.pi / 2 + (h[1] - .5) * 2.9
                r = 3.0 + 4.0 * h[2]
                ex, ey = x + r * np.cos(a), y + r * np.sin(a) + .8 * h[4]
                if not free(ex, ey):
                    continue
                lines.append([(x, y), (ex, ey)])
                for q in (.55, 1.0) if h[3] > .3 else (1.0,):
                    spots.append((x + (ex - x) * q + h[4] - .5, y + (ey - y) * q, .9 + .8 * h[(n + int(q * 2)) % 5]))
    return lines, spots


# flowers set by hand where the twigs leave the crown too bare
MORE = {
    True: [(58, 4, 1.6), (62, 2, 1.5), (61, 14, 1.6), (63, 21, 1.5), (58, 25, 1.4), (45, 6, 1.4), (54, 13, 1.4), (62, 9, 1.4)],
    False: [(56, 5, 1.4), (59, 8, 1.6), (62, 5, 1.6), (57, 12, 1.5), (63, 12, 1.7), (61, 16, 1.6), (54, 16, 1.4), (58, 20, 1.6), (63, 21, 1.6), (54, 23, 1.4), (59, 25, 1.5), (62, 28, 1.5)],
}


def near_tree(T, art):
    P = PLAN[art]
    limbs = NEAR[art]
    lines, spots = twigs(limbs, 5, (lambda x, y: y < 38) if art else (lambda x, y: y < 44 and (x > 50 or y > 27)))
    spots += MORE[art]
    for q in lines:
        limb(T, q, 1, step=3.0)
    for w, pts in limbs[::-1]:
        limb(T, pts, w, step=3.0)
    bare = T.copy()
    blossoms(T, spots, 77, (50, 15) if art else (53, 22), (16, 18) if art else (13, 16), high=9.6, low=4.6)
    uncross(T, 'sp_almond')
    front = np.zeros((N, N), bool)
    for w, pts in limbs[1:]:                                                  # dark limbs run in front of much of the blossom
        if w > 1:
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / max((x1 - x0) ** 2 + (y1 - y0) ** 2, 1), 0, 1)
                front |= np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)) < w
    front &= bare.isa('sp_bark') & (vn(XX / 2.0, YY / 2.0, 1.0, 9) > .46)
    T.put(front, 'sp_bark', bare.step)
    trunk = box(50, P['foot'] - 15, 63, P['foot']) & T.isa('sp_bark')
    edge = trunk & ~shifted(trunk, 1, 0)
    T.lift(trunk, .9)
    T.lift(edge | (shifted(edge, 1, 0) & trunk & (vn(XX, YY / 3.0, 1.0, 12) > .5)), 1.3)
    T.lift(trunk & ((XX + YY // 2) % 4 == 0) & (vn(XX / 1.5, YY / 3.0, 1.0, 11) > .4), -1.4)                        # splits that wind up the old trunk


def rug(T, art):
    """Fallen petals under the near tree, thick at its foot and thin farther out."""
    foot = PLAN[art]['foot']
    d = np.hypot((XX - 51) / 19.0, (YY - foot) / 4.6)
    on = (vn(XX / 1.7, YY / 1.05, 1.0, 61) + .12 * _hash(XX, YY, 63) > .30 + .62 * d) & T.isa(*GROUND) & (YY > foot - 5)
    T.put(on, 'sp_almond', whole(4.0 + 3.2 * _hash(XX, YY, 62), 2))


# the wall, a letter for each stone, a blank for the gap between two; '.' lets the field show
WALL = [
    '......................bbbbbb....................................',
    'aaaaaaa....AAAAAAAA..bbbbbbbbb.....ddd........eeeeeeeeee.....hhh',
    'aaaaaaaa..AAAAAAAAAA bbbbbbbbb cccdddddd....eeeeeeeeeeeee.gghhhh',
    'aaaaaaa ff AAAAAAAAA  bbbbbbb cccccdddddd iii eeeeeeeeeee gggghh',
    'jj aaa fffff AAAAAA kkkk bb   ccccc dddd iiiii  eeeee   m ggggg ',
    'jjjj  llfffff      kkkkkkk nnn cccc  dd iiiiiii ooooo mmmm ggg q',
    'jjjjj lllfff pppppp kkkkk nnnnnn   rrrrr iiiii ooooooo mmmmm qqq',
    'jjjj llllll pppppppp kkk nnnnnnnn rrrrrrr iii ooooooooo mmmm qqq',
    'jjj lllllll ppppppp     nnnnnnnnn rrrrrr     sooooooooo mmm qqqq',
]


def wall(T, art):
    """The dry stone wall in front of us: rough stones of all sizes laid without mortar, a few long ones along the top; dark gaps, one lit upper edge here and there, petals caught on it."""
    rows = WALL
    top = PLAN[art]['foot'] + 3
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            y = top + j
            if ch == '.' or y >= N:
                continue
            above = rows[j - 1][i] if j else '.'
            left = row[i - 1] if i else ch
            if ch == ' ':
                T.dot(i, y, 'sp_drystone', .6 + .8 * float(_hash(i, j, 73)))
                continue
            s = 4.2 + 1.7 * (float(_hash(ord(ch), 2, 76)) > .55) + 1.0 * float(_hash(ord(ch), 5, 74)) + .6 * (float(_hash(i, j, 75)) - .5) - .22 * j
            if above in '. ':
                s += 2.4 if above == '.' else 1.3
            elif left == ' ':
                s += .8
            T.dot(i, y, 'sp_drystone', s)
    shade(T, art, box(0, top - 1, 63, top - 1), 1.0)
    for x, j in ((9, 1), (22, 0), (35, 2), (44, 1), (52, 1), (53, 1), (60, 2)):
        if rows[j][x] not in '. ':
            T.dot(x, top + j, 'sp_almond', 6.6)


# ---- sheep: w fleece, r red face and legs, f the far legs, b bare belly, k eye, n nose, e ear, h hoof, m mouth; drawn looking right
EWE = {
    'graze': ['....wwwwwwww......',
              '..wwwwwwwwwwww....',
              '.wwwwwwwwwwwwww...',
              'twwwwwwwwwwwwwwe..',
              'twwwwwwwwwwwwwrre.',
              't.wwwwwwwwwww.rkr.',
              '...rbbbbbbbrr..rrr',
              '...r.f....r.f..rrr',
              '...r.f....r.f...nr',
              '...h.h....h.h.....'],
    'half': ['....wwwwwwww......',
             '..wwwwwwwwwwwwe...',
             '.wwwwwwwwwwwwwrrr.',
             'twwwwwwwwwwwwerkrr',
             'twwwwwwwwwwwww.rrr',
             't.wwwwwwwwwww...nn',
             '...rbbbbbbbrr.....',
             '...r.f....r.f.....',
             '...r.f....r.f.....',
             '...h.h....h.h.....'],
    'look': ['............rrr...',
             '...........errkr..',
             '..........ee.rrrr.',
             '...........wwrrrn.',
             '....wwwwwwwwwwrr..',
             '..wwwwwwwwwwwww...',
             '.wwwwwwwwwwwwww...',
             'twwwwwwwwwwwwww...',
             'twwwwwwwwwwwww....',
             't.wwwwwwwwwww.....',
             '...rbbbbbbbrr.....',
             '...r.f....r.f.....',
             '...r.f....r.f.....',
             '...h.h....h.h.....'],
}
EWE['chew'] = EWE['look'][:3] + ['...........wwrrrrn', '....wwwwwwwwwwwrr.'] + EWE['look'][5:]
MID = {
    'graze': ['...wwwwww...',
              '.wwwwwwwww..',
              'twwwwwwwwwe.',
              't.wwwwwwwrr.',
              '..rbbbbr.rkr',
              '..r.f..r.frr',
              '..h.h..h.h.n'],
    'look': ['.........rr.',
             '........erkr',
             '........wrrn',
             '...wwwwwwww.',
             '.wwwwwwwwww.',
             'twwwwwwwwww.',
             't.wwwwwwww..',
             '..rbbbbbr...',
             '..r.f..rf...',
             '..h.h..hh...'],
}
FARS = {
    'graze': ['..wwwww..',
              '.wwwwwww.',
              'twwwwwwre',
              '..r...rrr',
              '..r...r.n'],
    'look': ['......rrr',
             '.....erkn',
             '..wwwwww.',
             '.wwwwwww.',
             'twwwwww..',
             '..r...r..',
             '..r...r..'],
    'tiny': ['.www..', 'wwwwr.', '.r..rr'],
}
LAMB = {
    'stand': ['.......rrr.',
              '.....eerkrr',
              '.lllleerrrn',
              'llllllllrr.',
              'tlllllllll.',
              'tlllllllll.',
              'T.lllllll..',
              '..r.f...rf.',
              '..r.f...rf.',
              '..h.h...hh.'],
    'call': ['.......rrrr',
             '.....eerkrrn',
             '.lllleerrm..',
             'llllllllrrr.',
             'tlllllllll..',
             'tlllllllll..',
             'T.lllllll...',
             '..r.f...rf..',
             '..r.f...rf..',
             '..h.h...hh..'],
    'walk': ['.......rrr.',
             '.....eerkrr',
             '.lllleerrrn',
             'llllllllrr.',
             'tlllllllll.',
             'tlllllllll.',
             'T.lllllll..',
             '..rf....rf..',
             '.r..f..r..f.',
             '.h..h..h..h.'],
    'run': ['..........rrr.',
            '........eerkrr',
            '..lllllleerrrn',
            'Tlllllllllrr..',
            '.llllllllll...',
            '..llllllll....',
            '.rr.....rrff..',
            'r.ff......r.f.',
            'h..h......h..h'],
    'leap': ['.........rrr.',
             'T......eerkrr',
             'tt.lllleerrrn',
             '.tlllllllrr..',
             '..llllllllr..',
             '..lllllll.hr.',
             '..r.lll...hf.',
             '..r..f.......',
             '...h..h......'],
    'drink': ['............',
              '............',
              '...lll......',
              '.llllllleerr',
              '.llllllllrkr',
              '.lllllllllrr',
              '..lllllll...',
              '..r.f...ffr.',
              '..r.f....hh.',
              '..h.h.......'],
}
# ---- the mother, drawn looking left; the same letters, and p petals lying on her, P petals in the sun, c an eye that is shut
MUM = {
    'heap': ['..........pPPp......',
             '......pPPpppPPpp....',
             '....pPppppPppppppp..',
             '..eepPppPpppppppppp.',
             '.ppcpppppppPpppppppp',
             'nrppPpppppppppppppppp'],
    'wake': ['..........pPPp......',
             '..e...pPPpppPPpp....',
             '..eepPppppPppppppp..',
             '.rrepPppPpppppppppp.',
             'rkrrpppppppPpppppppp',
             'nrppPpppppppppppppppp'],
    'head': ['.rre...............',
             'rkrre..............',
             'nrrwp..pPPPp.......',
             '..wwpPPpppPPpp.....',
             '...wwppPppppppp...',
             '....wPppppppppppp..',
             '...rwpppppppppppppp.',
             '...rrrppppppppppppppp'],
    'rise': ['.............pPpp..',
             '.rre......pPPppPPp.',
             'rkrre..pPPppppwwpp.',
             'nrrww.PPppppwwwwwwt',
             '..wwwwwpppwwwwwwwwt',
             '...wwwwwwwwwwwwwww.',
             '....wwwwwwwwbbbbr..',
             '....rrbbb....f..r..',
             '...rr........f..r..',
             '....rrh......h..h..'],
    'laden': ['...rrr............',
              '..rkrree..........',
              '.rrrrwe...........',
              '.nrrwwpPPPPpp.....',
              '...wwwpPppppPPpp..',
              '....wpppppppppppp.',
              '....wwppwwwppwwpp.',
              '....wwwwwwwwwwwwwt',
              '.....wwwwwwwwwwwwt',
              '......wwwwwwwwww.t',
              '......rrbbbbbbr...',
              '......f.r....f.r..',
              '......f.r....f.r..',
              '......h.h....h.h..'],
    'stand': ['...rrr............',
              '..rkrree..........',
              '.rrrrwe...........',
              '.nrrwww...........',
              '...wwwwwwwwwww....',
              '....wwwwwwwwwwww..',
              '....wwwwwwwwwwwww.',
              '....wwwwwwwwwwwwwt',
              '.....wwwwwwwwwwwwt',
              '......wwwwwwwwww.t',
              '......rrbbbbbbr...',
              '......f.r....f.r..',
              '......f.r....f.r..',
              '......h.h....h.h..'],
    'sniff': ['.rrr..............',
              'rkrree............',
              'rrrrwwwwwwwwww....',
              'nrrwwwwwwwwwwwww..',
              '...wwwwwwwwwwwwww.',
              '....wwwwwwwwwwwwwt',
              '.....wwwwwwwwwwwwt',
              '......wwwwwwwwww.t',
              '......rrbbbbbbr...',
              '......f.r....f.r..',
              '......f.r....f.r..',
              '......h.h....h.h..'],
    'kneel': ['.rre.........wwww..',
              'rkrre.....wwwwwwww.',
              'nrrww..wwwwwwwwwwwt',
              '..wwwwwwwwwwwwwwwwt',
              '...wwwwwwwwwwwwwww.',
              '....wwwwwwwwbbbbr..',
              '....rrbbb....f..r..',
              '...rr........f..r..',
              '....rrh......h..h..'],
    'down': ['.rre...............',
             'rkrre..............',
             'nrrww...wwwww......',
             '..wwwwwwwwwwwwww...',
             '...wwwwwwwwwwwwww..',
             '....wwwwwwwwwwwwww.',
             '...rwwwwwwwwwwwwwwt',
             '...rrrwwwwwwwwwwwt.'],
}


def animal(T, rows, x, foot, flip=False, dim=0.0, coat='sp_sheep', red='sp_sheepface', base=6.6):
    """An animal from its letters, its last row on row `foot`; the light is laid on by the outline (upper and left edges lit, the lower rows in violet shade), so a mirrored one is lit from the same side."""
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    ink = dict(w=(coat, base), t=(coat, base - 1.4), r=(red, 4.6), f=(red, 2.4), b=(red, 3.0), k=(red, 0), n=(red, .8), e=(red, 5.6), h=(red, .6), c=(red, 2.0), l=('sp_lamb', 4.6), d=('sp_lamb', 2.6), m=('sp_flesh', 3.4), p=('sp_almond', 6.0), P=('sp_almond', 8.0))
    if coat == 'sp_lamb':
        ink.update(l=('sp_sheep', 7.4), r=('sp_lamb', 4.4), f=('sp_lamb', 2.4), e=('sp_lamb', 3.2), k=('sp_lamb', 0), n=('sp_lamb', .4), h=('sp_lamb', .6), t=('sp_sheep', 7.0), T=('sp_sheep', 9.0))
    A = Tones()
    A.sprite(rows, x, foot, ink, flip)
    A.lift(A.isa('sp_almond'), 2.4 * (_hash(XX - x, YY - foot, 83) - .5))
    A.lift(A.isa(coat) & (A.step > 5), .9 * (vn((XX - x) / 1.6, (YY - foot) / 1.4, 1.0, 86) - .5))
    body = A.isa(coat, 'sp_almond') if coat != 'sp_lamb' else A.isa('sp_sheep')
    up = body & ~shifted(body, 0, 1)
    left = body & ~shifted(body, 1, 0)
    low = body & ~shifted(body, 0, -1)
    low2 = body & ~low & ~shifted(body, 0, -2)
    face = A.isa(red) & (A.step > 4) & (YY < foot - 3)
    A.lift(face & ~shifted(face, 0, 1), 1.3)
    A.lift(up, 1.4)
    A.lift(left & ~up, 1.2)
    A.lift(low & ~up, -2.4)
    A.lift(low2 & ~up, -1.2)
    right = body & ~shifted(body, -1, 0) & ~up & ~low
    A.lift(right, -1.0)
    on = A.step >= 0
    for i, name in enumerate(A.names):
        m = on & (A.name == i)
        T.put(m, name, A.step - dim)
    return on


def footing(T, art, x0, x1, foot, long):
    """The long violet shade of an animal: from its feet away from the sun."""
    on = box(x0, foot, x1 + long, foot + 1) & ~(box(x1 + long - 1, foot, x1 + long, foot) | box(x0, foot + 1, x0 + 2, foot + 1))
    shade(T, art, on | (box(x0, foot, x1, foot)), 1.9)


# ---- the tale, by pose
S_, C_, W_, R_, L_, D_ = 'stand', 'call', 'walk', 'run', 'leap', 'drink'
# the lamb: column of its left edge, rows above the ground, drawing, looks left
LAMBS = {0: (21, 0, S_, 1), 1: (21, 0, C_, 1), 3: (21, 0, S_, 1), 5: (22, 0, S_, 0), 6: (22, 0, C_, 0), 8: (23, 0, W_, 0), 9: (24, 0, S_, 0), 10: (24, 0, C_, 0), 12: (23, 0, S_, 1), 13: (23, 0, C_, 1), 15: (23, 0, S_, 1), 17: (23, 0, S_, 0), 18: (27, 1, R_, 0),
         19: (34, 0, D_, 0), 25: (31, 0, S_, 0), 26: (29, 0, S_, 1), 27: (25, 0, W_, 1), 28: (22, 2, L_, 1), 29: (21, 0, W_, 1), 30: (21, 0, S_, 1)}
NEAREWE = {0: 'graze', 2: 'half', 3: 'look', 4: 'chew', 5: 'look', 6: 'chew', 7: 'half', 8: 'graze'}
MIDEWE = {0: 'graze', 7: 'look', 11: 'graze'}
FAREWE = {0: 'graze', 11: 'look', 15: 'graze'}
MOTHER = {0: 'heap', 14: 'wake', 15: 'head', 16: 'rise', 17: 'laden', 18: 'stand', 21: 'sniff', 24: 'stand', 27: 'kneel', 28: 'down', 29: 'half', 30: 'most', 31: 'heap'}
RUB = {0: 0, 24: 1, 25: 0, 26: 1, 27: 0}                                      # she rubs herself on the trunk, and that shakes the petals down


def flock(T, art, p):
    at = (dict(mid=(20, 42), far=(5, 36), tiny=[(24, 32), (32, 29)]) if art else dict(mid=(21, 43), far=(43, 42), tiny=[(9, 40)]))
    for x, y in at['tiny']:
        T.lift(box(x + 2, y, x + 8, y) & T.isa(*GROUND), -1.6)
        animal(T, FARS['tiny'], x, y, flip=x < 40, base=7.0, dim=.4)
    x, y = at['far']
    footing(T, art, x + 1, x + 7, y, 6)
    animal(T, FARS[at_pose(FAREWE, p)], x, y, dim=.3)
    x, y = at['mid']
    footing(T, art, x + 1, x + 9, y, 8)
    animal(T, MID[at_pose(MIDEWE, p)], x, y, dim=.2)


def mother(T, art, p):
    foot = PLAN[art]['foot']
    k = at_pose(MOTHER, p)
    x = 36 + at_pose(RUB, p)
    if 17 <= p < 29:                                                          # what slid off her lies about her feet
        T.put(box(39, foot - 1, 56, foot) & (vn(XX / 1.8, YY / 1.05, 1.0, 88) > .38 + .16 * (YY < foot)) & T.isa(*GROUND, 'sp_almond'), 'sp_almond', whole(5.6 + 2.6 * _hash(XX, YY, 89), 2))
    if k in ('half', 'most'):
        A = animal(T, MUM['down'] if k == 'half' else MUM['wake'], x, foot, dim=.2)
        if k == 'half':
            T.put(A & T.isa('sp_sheep') & (_hash(XX, YY, 84) > .5), 'sp_almond', whole(6.2 + 2.4 * (_hash(XX, YY, 85) - .3), 2))
            T.dot(x + 1, foot - 6, 'sp_sheepface', 2.4)                           # her eye falls shut
        else:
            T.put(A & T.isa('sp_almond') & (_hash(XX, YY, 84) < .22) & (YY > foot - 5), 'sp_sheep', 5.0)
            T.dot(x + 1, foot - 1, 'sp_sheepface', 2.4)
        return
    footing(T, art, x + 4, x + 17, foot, 5)
    animal(T, MUM[k], x, foot, dim=.2)


# petals that slide off her back (17 to 19) and the shower that covers her (26 to 30): column, row over the ground
SLIDE = {17: [(40, 10), (52, 9), (39, 7), (54, 5), (47, 12)], 18: [(38, 4), (41, 6), (45, 5), (49, 4), (52, 5), (54, 2), (43, 2), (48, 7)], 19: [(37, 1), (41, 1), (46, 1), (50, 1), (54, 1), (44, 2)]}
SHOWER = {24: [(44, 21), (49, 19)], 25: [(43, 17), (48, 15), (40, 22), (46, 22), (51, 20), (53, 23)], 26: [(42, 14), (47, 12), (39, 18), (45, 18), (50, 16), (52, 19), (43, 22), (48, 22), (37, 21), (54, 22)],
          27: [(46, 10), (38, 15), (44, 14), (49, 13), (51, 15), (42, 18), (47, 18), (36, 18), (53, 19), (40, 21), (50, 22)], 28: [(37, 11), (43, 11), (48, 10), (51, 11), (41, 14), (46, 14), (35, 14), (53, 15), (39, 18), (49, 18), (44, 20)],
          29: [(40, 10), (45, 10), (35, 10), (38, 14), (48, 14), (52, 11), (43, 16), (50, 18), (46, 21)], 30: [(38, 10), (47, 11), (42, 12), (49, 14), (45, 17)], 31: [(41, 9), (48, 10), (44, 13)]}
# single petals that drift from the tree to the left, over the wall: start pose, column, row, then a step to the left and down with every pose
DRIFTS = [(0, 38, 34, 11), (6, 46, 37, 10), (12, 33, 33, 11), (20, 34, 36, 10), (24, 60, 40, 9)]


def petals(T, art, p):
    foot = PLAN[art]['foot']
    for table in (SLIDE, SHOWER):
        for x, up in table.get(p, ()):
            T.dot(x, foot - up, 'sp_almond', 7.4 if (x + up) % 3 else 6.0)
    for s, x, y, n in DRIFTS:
        k = (p - s) % BEATS
        if k < n:
            T.dot(x - 2 * k + (k % 3 == 1), y + (0 if art else 1) + int(k * 2.2), 'sp_almond', 7.6)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    foot = P['foot']
    T = Tones()
    sky(T, art)
    mountains(T, art)
    ground(T, art)
    for x, y, tall, seed in P['trees']:
        treeshade(T, art, x, y, tall)
    trees = sorted(P['trees'], key=lambda q: q[1])
    for x, y, tall, seed in trees:
        far_tree(T, x, y, tall, seed, dim=max(0, (14 - tall) * .16))
    flock(T, art, p)
    treeshade(T, art, 57, foot - 1, 18)
    rug(T, art)
    near_tree(T, art)
    k = at_pose(NEAREWE, p)
    footing(T, art, 3, 15, foot + 1, 8)
    animal(T, EWE[k], 0, foot + 1)
    mother(T, art, p)
    x, up, kind, left = at_pose(LAMBS, p)
    footing(T, art, x + 1, x + 9, foot + 1, 5)
    rows = list(LAMB[kind])
    if kind == 'drink':                                                       # the tail goes while it drinks, once there and back in two poses
        for r, ch in ((3, 't'), (4, 't'), (5, 'T')) if p % 2 else ((2, 'T'), (3, 't'), (4, 't')):
            rows[r] = ch + rows[r][1:]
    was = T.copy()
    A = animal(T, rows, x, foot + 1 - up, bool(left), coat='sp_lamb', red='sp_lamb')
    T.lift(around(A) & ~A & was.isa('sp_sheep', 'sp_almond'), -2.4)               # its shade parts it from her fleece
    petals(T, art, p)
    wall(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'almond blossom')


if __name__ == '__main__':
    skies = {'clear morning': [(y, pk.shade('sp_clearmorning', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
