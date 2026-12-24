"""pond-hockey: the smallest player keeps a goal of two boots that nobody ever shoots at, until the dog runs off with the puck, slips, and comes sliding in on its belly; Wisconsin, for Sunday 30 January 2028, on a 64x64 LED panel.

The picture. A pond in the north woods an hour before sunset. A rectangle of ice has been shovelled clear, and the snow stands round it in banks: a low one along the far side and on the left, lit warm by the sun, and a high one at the right whose near side is in blue shade. The sun is low behind the pines at the right, so every shadow lies long and blue across the ice, down to the left. The ice is pale, with the curves that skates have cut in it and one forked crack. Three people play in ordinary winter clothes: a grown-up in a mustard coat and a teal hat, a teenager in a plum jumper and a cream hat, and the smallest in a red snowsuit and a blue hat, who has been sent to stand in goal. The goal is a pair of winter boots.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). Told from the face-off (12-17): two sticks tap the ice, the puck lies between them, the dog sits by the high bank. One stroke, and the puck flies over the dog's head into the snow (18-20), while the smallest waves for a pass (18-21). The dog dives in after it, tail out (21-27). The teenager digs in the wrong place, the grown-up scratches a hat, and the smallest waits. The dog backs out with snow on its head and the puck in its mouth (28-29) and runs off with it (30). Ice is slippery: its legs go from under it (31) and it comes sliding on its belly past everybody (0-1), straight at the goal. The smallest crouches, holds out both arms and stops it (2-5): the save of the day. All three sticks go up (4-9).

How the loop closes. The dog lays the puck on the ice (8), and the smallest at last gets to hit it, back to the middle, where it stops between the two sticks (9-11). The dog trots home to its bank (11-14) and sits down in front of the hole it dug, which it hides until it digs there again. The others are back at their marks, and the sticks tap. Everything that moves is seen moving; nothing is swapped out of sight.

Frame 0 is the dog on its belly in the middle of the ice, with the puck.

The face. The pond's far edge lies on row 39 instead of 33, the sky is dusty blue behind the clock and date in the dark text pair and turns to peach just above the wood, and tall pines stand only at the two sides. Nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (the encyclopedia articles on pond hockey and on shinny; the Eagle River chamber of commerce on its tournament on Dollar Lake). Most pond rinks have no boards, and the snow piled up in clearing them keeps the puck in play; pucks get lost in the snow round the ice. Goals are improvised, often from footwear. Eagle River in the north woods plays a yearly tournament on rinks carved out of the snow on a lake.

Sizes. The grown-up is 23 px with the hat, about 12 px to the metre; the teenager 22; the smallest 18, a little over a metre with a head larger than life. The sticks are 17 px, 1.4 m. The dog is 6 px at the shoulder when it runs, half a metre. The puck is 2 px wide on the ice, where 1 would be true, and 3 in the dog's mouth.

Where it departs from them. Heads are about twice their true size, as everywhere in this series. The puck is too large. The grown-up and the teenager wear no helmets, only thick hats, in a slow game in which nobody touches anybody. There is no window of dark clear ice: between two players it read as open water.

Helpers: `pine`, `country`, `rink`, `heap`, `banks`, `bank_right`, `cast`, `boot`, `person` with `POSES`, `HATS` and `FACE`, `dog` with `DOG`, `puck`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pond-hockey'
FRAMES, SPEED = 48, 200
META = {"title": "Pond Hockey", "category": "creative",
        "description": "Late sun on a shovelled pond in the north woods of Wisconsin: sticks clatter, the puck flies into the snowbank, and the dog runs off with it. The smallest player has guarded the goal all day for nothing, until something comes sliding at last. "
                       "#pondhockey #wisconsin #pixelart"}
# the series' dark text pair, here on a late sky
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- made for this design
    'wi_lateice': pk.make_ramp(['#3C5A92', '#6C90B8', '#9CB8CE', '#CCCED4', '#F2DEC6', '#FFF6E4']),
    'wi_latesky': pk.make_ramp(['#4A74AA', '#86A4C8', '#C4BCCB', '#F0CBB0', '#FBDB9C', '#FFF2CC']),
    'wi_latesnow': pk.make_ramp(['#3E4C8C', '#6C80B8', '#A0AED2', '#DCC8CC', '#FAE2BE', '#FFF8E4']),
    'wi_mustard': pk.make_ramp(['#3C2230', '#7C4C28', '#B87C24', '#DCA438', '#F4CC70', '#FFF0C4']),
    'wi_pinewood': pk.make_ramp(['#0C1830', '#16304A', '#26504E', '#5A7848', '#B49C50', '#F0D890']),
    'wi_spaniel': pk.make_ramp(['#24101E', '#54241E', '#8C4024', '#BC6630', '#E89E58', '#FCDCA8']),
    # ---- from the opener of the series
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
})
# drawn in quarter steps
FINE = ('wi_snowshade', 'wi_whiteice',)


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

# hor: the row where the pond ends; ice: the row where the cleared ice begins; foot: the row of the two big players' skates; low: the row on which the puck, the dog and the keeper are; sky: steps by row
PLAN = {
    True: dict(hor=33, ice=39, foot=53, low=59, sky=[(0, 1.0), (8, 2.6), (15, 4.8), (22, 7.0), (32, 8.4)]),
    False: dict(hor=39, ice=43, foot=56, low=62, sky=[(0, 1.4), (12, 2.1), (25, 3.4), (32, 5.6), (38, 7.4)]),
}
ICE, SNOW, PINE, SKY = 'wi_lateice', 'wi_latesnow', 'wi_pinewood', 'wi_latesky'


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
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


def cloth(T, on, name, step, up=1.0, down=.9):
    """A piece of clothing, lit from the right."""
    T.put(on, name, step)
    T.lift(on & ~shifted(on, -1, 0), up)
    T.lift(on & ~shifted(on, 1, 0), -down)


# ---- sky, woods and the far snow
# pines by hand: column of the stem, rows from the tip to the snow, half its greatest width, seed
FAR_PINES = {True: [(22, 10, 3, 4), (28, 13, 3, 5), (34, 9, 3, 6), (39, 11, 3, 9), (45, 9, 3, 8), (5, 16, 4, 1), (17, 15, 4, 3), (50, 14, 4, 9), (11, 25, 5, 2), (56, 20, 4, 10), (0, 23, 5, 11), (62, 29, 5, 12)],
             False: [(16, 8, 3, 3), (22, 6, 3, 4), (28, 9, 3, 5), (34, 6, 3, 6), (39, 8, 3, 9), (45, 6, 3, 8), (50, 10, 3, 9), (10, 12, 4, 2), (5, 19, 4, 1), (57, 21, 4, 10), (0, 31, 5, 11), (63, 34, 5, 12)]}


def pine(T, x, tall, half, seed, foot):
    """A northern pine: a thin tip, boughs that droop in uneven tufts, one side in the sun."""
    top = foot - tall
    for y in range(max(0, top), foot + 1):
        t = (y - top) / tall
        k = (y - top + seed) % 4                                              # a bough every four rows, longest at its lower edge
        w = half * t ** .75 * (.45, .7, .95, .75)[k] + .3
        a, b = x - w * (.75 + .5 * float(_hash(y // 4, 0, seed))), x + w * (.75 + .5 * float(_hash(y // 4, 1, seed)))
        a, b = int(round(a)), int(round(b))
        for i in range(a, b + 1):
            sun = i > x and i >= b - (1 if k in (1, 2) else 0)
            T.dot(i, y, PINE, (6.4 if k == 1 else 5.0 if k == 2 else 3.6) if sun else 1.3 if i < x else 2.2 + .5 * (k == 1))


def country(T, art):
    """Sky, the wood round the pond, and the pond's unswept snow before it."""
    P = PLAN[art]
    H = P['hor']
    glow = 1.5 * np.exp(-((XX - 50) / 16.0) ** 2) * np.clip((YY - H + 17) / 14.0, 0, 1)          # the sun is behind the wood at the right
    T.put(YY < H, SKY, whole(sky_steps(P['sky'], YY) + glow, 4))
    # the wood behind, one soft dark band with a ragged top, warmer toward the sun at the right
    top = H - (9 if art else 6) - 3.0 * vn(XX / 3.4, 0 * XX, 1.0, 21) - 1.6 * vn(XX / 1.3, 0 * XX, 1.0, 22)
    T.put((YY >= np.round(top)) & (YY < H), 'wi_snowshade', whole(1.6 + 1.0 * vn(XX / 1.5, YY / 3.0, 1.0, 23) + .8 * XX / 63, 2))
    for x, tall, half, seed in FAR_PINES[art]:
        pine(T, x, tall, half, seed, H - 1)
    for _ in range(3):                                                        # no single specks of sky in the wood
        open_ = T.isa(SKY)
        n = sum(shifted(open_, a, b).astype(int) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        T.put(open_ & (n < 2) & (YY > 4) & (YY < H), PINE, 2.0)
    # the pond's unswept snow, with the wood's blue shade across it and the sun coming through in patches
    m = (YY >= H) & (YY < P['ice'] + 2)
    sun = vn(XX / 6.0 + (YY - H) * .5, YY / 3.0, 1.0, 31)
    T.put(m, SNOW, whole(np.where(sun > .52, 6.2, 2.4), 2))


# ---- the ice and the banks round it
def edge_left(art, y):
    """Column where the left bank meets the ice, and the right one's."""
    P = PLAN[art]
    t = (y - P['ice']) / (63.0 - P['ice'])
    return 6.0 - 9.0 * t, 53.5 + 5.0 * t


# one forked crack in the thick ice, by corners (column, share of the ice's depth). There is no dark window of clear ice here: between two players it looked like open water
CRACK = [((37, .99), (44, .84)), ((44, .84), (47, .80)), ((47, .80), (56, .56)), ((45, .82), (53, .90))]


# what the skates have left: pale curves, by their ends (column, share of the ice's depth) and how far they bow
SKATED = [(9, .30, 30, .20, 1.6), (14, .52, 40, .84, -3.2), (18, .60, 34, .30, 2.6), (18, .98, 38, .62, -2.6), (44, .22, 52, .50, -1.4)]


def rink(T, art):
    P = PLAN[art]
    I = P['ice']
    d = (YY - I) / (63.0 - I)
    glare = 1.3 * np.exp(-((XX - 46) / 12.0) ** 2 - ((YY - I - 1.5) / 3.4) ** 2)                 # the low sun over the far bank
    T.put(YY >= I, ICE, whole(np.interp(d, [0, .5, 1], [4.2, 3.7, 3.1]) + glare, 4))
    for x0, y0, x1, y1, bow in SKATED:
        for t in np.linspace(0, 1, 120):
            i, j = int(round(x0 + (x1 - x0) * t)), int(round(I + (y0 + (y1 - y0) * t) * (63 - I) + bow * np.sin(np.pi * t)))
            if 0 <= i < N and I < j < N:
                T.step[j, i] = 5.0
    for (x0, y0), (x1, y1) in CRACK:
        for t in np.linspace(0, 1, 24):
            T.dot(x0 + (x1 - x0) * t, I + (y0 + (y1 - y0) * t) * (63 - I), ICE, 5.9)


def heap(T, on, crest, art, seed):
    """Shovelled snow: lumps with a sunlit top right and a blue foot. `crest`: the row of its top at each column."""
    lump = vn(XX / 2.6, YY / 2.0, 1.0, seed)
    d = YY - crest
    v = np.where(d < 1.0, 8.2, np.where(d < 2.6, 6.6, 3.2)) + 1.6 * (lump - .5)
    T.put(on, SNOW, whole(v, 2))


def banks(T, art):
    """The far bank and the two that come toward us."""
    P = PLAN[art]
    I = P['ice']
    crest = np.round(I - 2.0 - 1.6 * vn(XX / 4.0, 0 * XX, 1.0, 41) - .8 * vn(XX / 1.7, 0 * XX, 1.0, 42))
    crest = np.median([np.roll(crest, k, 1) for k in (-1, 0, 1)], 0)                # no lump one column wide: it would be a small white cross
    foot = vn(XX / 2.2, 0 * XX, 1.0, 43) > .55
    heap(T, (YY >= crest) & (YY <= I + foot), crest, art, 44)
    left, right = edge_left(art, YY)
    # left: we see its sunny inner side
    m = (XX < np.round(left + 1.4 * (vn(YY / 2.0, 0 * XX, 1.0, 45) - .5))) & (YY >= I - 2)
    T.put(m, SNOW, whole(7.0 + 1.8 * (vn(XX / 2.2, YY / 1.8, 1.0, 46) - .5) - .9 * (left - XX < 1.2), 2))


def bank_right(T, art, dent=0):
    """The big bank at the right: its inner side is in shade, its top in the sun."""
    P = PLAN[art]
    I = P['ice']
    left, right = edge_left(art, YY)
    foot = right + 1.2 * (vn(YY / 2.4, 0 * XX, 1.0, 51) - .5)
    m = (XX >= np.round(foot)) & (YY >= I - 3 - .5 * (XX - 53))
    u = XX - foot
    v = np.interp(u, [0, 2.0, 3.6, 5.0, 9.0], [1.7, 2.6, 4.2, 7.0, 7.8]) + 1.5 * (vn(XX / 2.0, YY / 1.7, 1.0, 52) - .5)
    T.put(m, SNOW, whole(v, 2))
    return m


SHADE = [(-1.0, .34)]                                                         # a shadow's way for each row of height: left and toward us


def cast(T, x, y, tall, wide, art):
    """A long flat blue shadow from what stands at (x, y), away from the low sun: to the left and a little toward us."""
    a, b = SHADE[0]
    m = thick((x, y + .3), (x + a * tall, y + b * tall), wide, wide * .8) & (YY >= y)
    T.put(m & T.isa(ICE), 'wi_whiteice', 1.7)
    T.put(m & T.isa(SNOW), SNOW, 2.6)


BOOT = {'near': ['.CccC..', '.cCcC..', '..gGg..', '..gGg..', '..gGgg.', '..gggGg', '..kkkkk'], 'far': ['CcC..', '.gG..', '.gGg.', '.ggGg', '.kkkk']}


def boot(T, x, foot, kind):
    """A winter boot, taken off for skates: one post of the goal."""
    T.sprite(BOOT[kind], x, foot, dict(c=('wi_wool', 7.8), C=('wi_wool', 6.0), g=('wi_varnish', 2.0), G=('wi_varnish', 3.4), k=('wi_iron', 1.2)))


# ---- people. Heads look right; seven columns, the hat apart
def ink(v, hair, hat, band, bob, scarf):
    return dict(s=('wi_skin', v), S=('wi_skin', v + .8), n=('wi_skin', v + 1.3), r=('wi_skin', v - .9), M=('wi_skin', max(v - 1.1, .5)), m=('wi_skin', max(v - 1.9, .4)), e=('wi_hair', 0), h=hair,
                a=hat, A=(hat[0], hat[1] + 1.2), q=(hat[0], hat[1] - 1.1), b=band, B=(band[0], band[1] + 1), o=bob, v=scarf, t=(scarf[0], scarf[1] - 1.1))


HATS = {'cuff': ['.aaAA..', 'qaaaAA.', 'qaaaaA.', 'bbbbBB.'], 'bobble': ['..oo...', '..oo...', '.aaAA..', 'qaaaAA.', 'bbbbBB.']}
FACE = {'calm': ['hhssSS.', 'hhsseS.', 'hrsssSn', '.ssssM.', '..sss..'],
        'glad': ['hhssSS.', 'hhsseS.', 'hrsssSn', '.sssMm.', '..sss..'],
        'gape': ['hhsseS.', 'hhsseS.', 'hrsssSn', '.ssssm.', '..sss..'],
        'shut': ['hhssSS.', 'hhssMS.', 'hrsssSn', '.sssMm.', '..sss..']}
WHO = {
    # a grown-up, a teenager, and the smallest
    'big': dict(ink=ink(2.8, ('wi_hair', .7), ('wi_cloth_teal', 4.2), ('wi_wool', 7.4), ('wi_wool', 8), ('wi_cloth_teal', 4.6)), hat='cuff', coat=('wi_mustard', 5.0), legs=('wi_denim', 2.6), mitt=('wi_cloth_teal', 4.4), hip=8.0, sho=13.6, w=(2.9, 3.0)),
    'mid': dict(ink=ink(7.2, ('wi_cloth_rust', 4.4), ('wi_cloth_white', 7.0), ('wi_cloth_plum', 5.0), ('wi_cloth_plum', 5.6), ('wi_cloth_white', 7.0)), hat='bobble', coat=('wi_cloth_plum', 5.6), legs=('wi_denim', 4.4), mitt=('wi_cloth_rust', 5.4), hip=7.4, sho=12.2, w=(2.4, 2.5)),
    'wee': dict(ink=ink(4.6, ('wi_hair', .8), ('wi_paint_blue', 5.6), ('wi_wool', 7.4), ('wi_wool', 8.2), ('wi_paint_blue', 5.8)), hat='bobble', coat=('wi_barnred', 5.0), legs=('wi_denim', 2.6), mitt=('wi_paint_yellow', 6.0), hip=7.0, sho=10.2, w=(2.2, 2.5)),
}
# a pose: hip and shoulder moved ahead, how far the whole body is lowered, the two feet ahead of the middle, the two hands (ahead of the middle, rows above the skates), and the stick: its blade's heel and its other end
POSES = {
    'ready': dict(hip=-1.6, sho=2.0, down=2.0, feet=(-3.6, 1.6), hands=((5.4, 6.0), (3.0, 9.0)), blade=(6.4, 0), end=(2.6, 10.6)),
    'tap': dict(hip=-1.6, sho=2.0, down=2.0, feet=(-3.6, 1.6), hands=((5.4, 7.0), (3.0, 9.6)), blade=(6.4, 2), end=(2.6, 11.6)),
    'swing': dict(hip=-1.4, sho=1.8, down=1.6, feet=(-4.0, 2.0), hands=((6.4, 6.8), (3.6, 9.6)), blade=(7.6, 1), end=(2.6, 11.4)),
    'look': dict(hip=0, sho=.2, down=0, feet=(-2.2, 2.0), hands=((4.6, 7.0), (4.0, 10.0)), blade=(6.4, 0), end=(3.6, 12.6)),
    'glide': dict(hip=-.6, sho=1.6, down=1.0, feet=(-5.2, 1.6), hands=((6.0, 6.6), (3.6, 9.6)), blade=(9.0, 0), end=(2.6, 11.4)),
    'push': dict(hip=-.6, sho=1.6, down=1.0, feet=(-1.6, 2.4), hands=((6.0, 6.6), (3.6, 9.6)), blade=(9.0, 0), end=(2.6, 11.4)),
    'dig': dict(hip=-1.6, sho=2.4, down=2.0, feet=(-3.6, 1.6), hands=((6.6, 6.4), (4.0, 9.4)), blade=(9.4, 2), end=(3.0, 11.0)),
    'dig2': dict(hip=-1.6, sho=2.4, down=2.0, feet=(-3.6, 1.6), hands=((6.6, 7.4), (4.0, 10.0)), blade=(9.4, 4), end=(3.0, 11.8)),
    'cheer': dict(hip=0, sho=0, down=0, feet=(-2.2, 2.2), hands=((-6.6, 15.0), (5.0, 7.4)), blade=(-8.6, 24), end=(-5.8, 11.0)),
    'reach': dict(hip=-.8, sho=1.8, down=1.4, feet=(-4.4, 1.8), hands=((7.6, 11.0), (-4.0, 7.0)), blade=(-8.4, 0), end=(-2.6, 9.4)),
    'point': dict(hip=0, sho=.4, down=0, feet=(-2.2, 2.0), hands=((-4.6, 7.6), (6.6, 10.6)), blade=(-6.6, 0), end=(-3.8, 12.0)),
    'puzzle': dict(hip=0, sho=.2, down=0, feet=(-2.2, 2.0), hands=((-5.4, 18.6), (4.8, 8.0)), blade=(6.4, 0), end=(4.2, 12.0)),
    'wave': dict(hip=0, sho=0, down=0, feet=(-2.2, 2.2), hands=((-7.6, 27.0), (5.0, 7.0)), blade=(6.6, 0), end=(4.4, 11.0)),
    'save': dict(hip=-1.4, sho=1.2, down=1.6, feet=(-3.6, 2.6), hands=((11.0, 15.0), (7.6, 6.0)), blade=(9.6, 0), end=(6.6, 11.0)),
    'hooray': dict(hip=-1.0, sho=.6, down=1.8, feet=(-2.6, 2.6), hands=((9.4, 22.0), (-9.6, 23.0)), blade=(-12.0, 38), end=(-9.0, 17.0)),
    'hug': dict(hip=-1.0, sho=1.0, down=1.8, feet=(-2.6, 2.6), hands=((9.6, 7.4), (-8.0, 8.6)), blade=(-11.0, 0), end=(-8.0, 9.6)),
}


def person(T, art, who, x, foot, pose, face, flip=False, turn=False, nod=0):
    """One player. x: the middle; pose: a name in POSES; flip: faces left; turn: only the head looks the other way."""
    W, Q = WHO[who], POSES[pose]
    s = -1 if flip else 1
    tall = W['sho'] / 13.6
    k = 1 if who == 'big' else tall + .04
    at = lambda q: (x + s * q[0] * (k if who == 'wee' else 1), foot - q[1] * k)
    hip, sho = (x + s * Q['hip'], foot - W['hip'] + Q['down']), (x + s * Q['sho'], foot - W['sho'] + Q['down'])
    raised = pose in ('cheer', 'point', 'puzzle', 'wave', 'hooray')
    up = pose in ('cheer', 'hooray')
    def leg(dx, by):
        q = (x + s * dx * (.9 if who == 'wee' else 1), foot)
        knee = ((hip[0] + q[0]) / 2 + s * (.5 + .6 * Q['down']), (hip[1] + q[1]) / 2)
        cloth(T, thick(hip, knee, 1.7, 1.5) | thick(knee, (q[0], q[1] - 2), 1.5, 1.1), W['legs'][0], W['legs'][1] + by, .7, .6)
        b = int(round(q[0])) - (1 if s > 0 else 2)
        T.put(box(b, foot - 2, b + 2, foot - 1), 'wi_iron', 2.2)
        T.put(box(b + (3 if s > 0 else 0) - (0 if s > 0 else 0), foot - 1, b + (3 if s > 0 else 0), foot - 1), 'wi_iron', 2.2)
        T.put(box(b, foot, b + 3 - (s < 0), foot), 'wi_steel', 6.4)
    def arm(h, by, back):
        a = (sho[0] + s * (.8 if back else -.6), sho[1] + 1.2)
        e = ((a[0] + h[0]) / 2 - s * .4, (a[1] + h[1]) / 2 + (1.0 if not raised or h[1] > a[1] else .4))
        m = thick(a, e, 1.4, 1.2) | thick(e, h, 1.2, 1.0)
        cloth(T, m, W['coat'][0], W['coat'][1] + by, .7, .7)
        if not back:
            T.lift(shifted(m, -s, 0) & ~m & T.isa(W['coat'][0]), -.9)
        T.put(box(round(h[0]) - (s < 0), round(h[1]) - 1, round(h[0]) + (s > 0), round(h[1])), W['mitt'][0], W['mitt'][1] - (.8 if back else 0))
    def club():
        a, b = at(Q['end']), at(Q['blade'])
        stroke(T, a, b, 'wi_varnish', 6.0)
        bx, by_ = int(round(b[0])), int(round(b[1]))
        o = -s if up or pose in ('point', 'hug') else s                                                    # a slim blade, one row thick
        T.put(box(min(bx, bx + 2 * o), by_, max(bx, bx + 2 * o), by_), 'wi_varnish', 3.0)
    h1, h2 = at(Q['hands'][0]), at(Q['hands'][1])
    bare = T.copy()
    leg(Q['feet'][0], -.9)
    if not raised:
        arm(h2, -1.3, True)
    leg(Q['feet'][1], 0)
    m = thick(hip, sho, *W['w'])
    cloth(T, m, *W['coat'])
    if Q['blade']:
        club()
    arm(h1, .5, False)
    if raised:
        arm(h2, .5, False)
    hx, hy = int(round(sho[0])) - 3 + (s if Q['sho'] > 1 else 0), int(round(sho[1])) - 1 + nod
    if not raised or pose in ('point', 'puzzle'):                           # no shoulder shows in front of the chin
        a, b = (-1, 7) if pose != 'puzzle' else (-1, 1) if flip else (4, 7)
        m = box(hx + a, hy - 3, hx + b, hy - 1) & T.isa(W['coat'][0])
        for i, name in enumerate(bare.names):
            T.put(m & (bare.name == i), name, bare.step)
    T.sprite(HATS[W['hat']] + FACE[face], hx, hy - 1, W['ink'], flip != turn)
    T.sprite(['.tvvvt.'], hx, hy, W['ink'], flip)
    return hx, hy


# ---- the dog, drawn looking left
COAT = dict(r=('wi_skin', 5.0), b=('wi_spaniel', 4.2), l=('wi_spaniel', 5.8), d=('wi_spaniel', 2.2), c=('wi_wool', 8.0), w=('wi_wool', 6.4), n=('wi_hair', 0), e=('wi_hair', 0), y=('wi_paint_yellow', 5.6), P=('wi_iron', .6), f=(SNOW, 8.8))
DOG = {
    'sit': ['...bbl.....', '..cbbdd....', '.ccebdd....', 'nccccdd....', '..cccdb....', '...yyybl...', '...ccbbbl..', '...ccbbbbl.', '...ccwbbbl.', '...cc.bbbbl', '..ccc.ccbbc'],
    'back': ['.....bbl...', '....bbbdd..', '....dbbddl.', '.....bbdd..', '.....bbbb..', '...yyybbl..', '...ccbbbl..', '...ccbbbbl.', '...ccwbbbl.', '...cc.bbbbl', '..ccc.ccbbc'],
    # nose down in the bank: only the hind half and the tail
    'dive': ['..c.........', '..bl........', '...bl.......', '....bbb.....', '...bbbbbb...', '...bbbbbbbb.', '...bbbbbbbbb', '...bbbdwwwww', '...bb..dw...', '....b...d...', '...cc..cc...'],
    'dive2': ['c...........', 'bl..........', '.bbl........', '...bbbb.....', '...bbbbbb...', '...bbbbbbbb.', '...bbbbbbbbb', '...bbbdwwwww', '...bb..dw...', '....b...d...', '...cc..cc...'],
    'proud': ['..fff..........', '..bbl..........', '.cbebd.........', 'nccbbd.......cl', 'cccbdd......bl.', 'PPcddd.....bb..', '...yybbbbbbbl..', '...ccbbbbbbbl..', '...ccwwwwwbbl..', '...cc.....dbb..', '...cw.....d.b..', '..cc.....cc.cc.'],
    'run1': ['...bbl..........', '..cbebd.......cl', '.nccbbdd.....bl.', '.cccbbdd....bb..', 'PPPc.dybbbbbbl..', '.....yybbbbbbbl.', '....cccbbbbbbbl.', '...ccwwwww.dbbb.', '..cc........dd.b', '.c...........d.c'],
    'skid': ['...bbl..........', '..cbebdd......cl', '.nccbbdd.....bl.', '.cccbbd.....bb..', 'PPPc.ybbbbbbbl..', '....ycbbbbbbbbl.', '..cccwwbbbbbbbbl', 'ccc..www....dbbb', '.............ddc'],
    'slide': ['....bbl............', '...cbebdd........cl', '..nccbbddd......bl.', '..cccbbdd......bb..', 'PPPccyybbbbbblbb...', '...ccccbbbbbbbbbbb.', '.cccccwwwwbbbbbddcc'],
    'lie': ['....bbl..........', '...cbebdd......c.', '..nccbbdd.....bl.', '..cccbbdd.....b..', 'PPPccyybbbbblbb..', '....cccbbbbbbbbb.', '..ccccwwwbbbbbddc'],
    'lie2': ['....bbl..........', '...cbebdd........', '..nccbbdd.....ccl', '..cccbbdd.....bb.', 'PPPccyybbbbblbb..', '....cccbbbbbbbbb.', '..ccccwwwbbbbbddc'],
    # still on its belly, the puck laid down
    'rest': ['....bbl..........', '...cbebdd......c.', '..nccbbdd.....bl.', '..cccbbdd.....b..', '...ccyybbbbblbb..', '....cccbbbbbbbbb.', '..ccccwwwbbbbbddc'],
    'rest2': ['....bbl..........', '...cbebdd........', '..nccbbdd.....ccl', '..cccbbdd.....bb.', '...ccyybbbbblbb..', '....cccbbbbbbbbb.', '..ccccwwwbbbbbddc'],
    'trot1': ['..bbl.........cl', '.cbebd.......bl.', 'nccbbdd.....bb..', '..cc.dybbbbbbl..', '.....yybbbbbbbl.', '.....ccbbbbbbbl.', '.....ccwwww.dbb.', '....cc......db..', '....c.......c.c.'],
    'trot2': ['..bbl..........c', '.cbebd........bl', 'nccbbdd......bb.', '..cc.dybbbbbbl..', '.....yybbbbbbbl.', '.....ccbbbbbbbl.', '.....ccwwwwdbb..', '......cc..db....', '......c...cc....'],
}


def dog(T, x, foot, name, flip=False):
    """x: the column of its nose's side."""
    T.sprite(DOG[name], x, foot, COAT, flip)


def puck(T, x, y):
    T.put(box(x, y, x + 1, y), 'wi_iron', .6)


# ---- the tale, by pose; frame 0 is the dog on its belly with the puck
# a player: column, pose, face, looks left, only the head turned
BIG = {0: (30, 'reach', 'gape', 1, 0), 1: (28, 'reach', 'gape', 1, 0), 3: (26, 'point', 'glad', 1, 0), 4: (26, 'cheer', 'glad', 1, 0), 9: (26, 'point', 'glad', 1, 0), 12: (26, 'look', 'glad', 0, 0), 13: (26, 'ready', 'calm', 0, 0),
       16: (26, 'tap', 'calm', 0, 0), 17: (26, 'ready', 'calm', 0, 0), 18: (26, 'swing', 'glad', 0, 0), 20: (26, 'look', 'gape', 0, 0), 22: (28, 'glide', 'gape', 0, 0), 24: (30, 'puzzle', 'calm', 0, 0), 26: (30, 'puzzle', 'calm', 0, 1), 28: (30, 'puzzle', 'gape', 0, 0),
       29: (30, 'look', 'gape', 0, 0), 31: (30, 'point', 'gape', 1, 0)}
MID = {0: (49, 'point', 'glad', 1, 0), 2: (48, 'point', 'glad', 1, 0), 5: (47, 'cheer', 'glad', 1, 0), 10: (47, 'look', 'glad', 1, 0), 14: (47, 'ready', 'calm', 1, 0), 15: (47, 'tap', 'calm', 1, 0), 16: (47, 'ready', 'calm', 1, 0), 17: (47, 'tap', 'calm', 1, 0), 18: (47, 'ready', 'gape', 1, 0),
       19: (47, 'look', 'gape', 1, 1), 21: (47, 'glide', 'calm', 0, 0), 23: (49, 'dig', 'calm', 0, 0), 24: (49, 'dig2', 'calm', 0, 0), 25: (49, 'dig', 'calm', 0, 0), 26: (49, 'dig2', 'calm', 0, 0), 27: (49, 'dig', 'calm', 0, 0), 30: (49, 'point', 'gape', 1, 0)}
WEE = {0: (13, 'save', 'gape', 0, 0), 2: (13, 'hug', 'shut', 0, 0), 5: (13, 'hug', 'glad', 0, 0), 6: (13, 'hooray', 'glad', 0, 0), 8: (13, 'look', 'glad', 0, 0), 9: (13, 'ready', 'glad', 0, 0), 10: (13, 'swing', 'glad', 0, 0), 12: (13, 'look', 'glad', 0, 0), 14: (13, 'look', 'calm', 0, 0), 18: (13, 'wave', 'glad', 0, 0), 22: (13, 'look', 'calm', 0, 0),
       25: (13, 'look', 'shut', 0, 0), 29: (13, 'save', 'gape', 0, 0)}
# the dog: drawing, column, rows below its lane, looks right
PET = {0: ('slide', 26, 0, 0), 1: ('slide', 22, 0, 0), 2: ('slide', 20, 0, 0), 3: ('lie', 19, 0, 0), 4: ('lie2', 19, 0, 0), 5: ('lie', 19, 0, 0), 6: ('lie2', 19, 0, 0), 7: ('lie', 19, 0, 0), 8: ('rest2', 20, 0, 0), 9: ('rest', 20, 0, 0), 10: ('rest2', 20, 0, 0), 11: ('trot1', 20, 1, 1), 12: ('trot2', 26, 1, 1), 13: ('trot1', 32, 1, 1), 14: ('trot2', 41, 1, 1), 15: ('sit', 52, 1, 0), 19: ('back', 52, 1, 0), 21: ('dive', 46, 1, 0), 22: ('dive2', 46, 1, 0), 23: ('dive', 46, 1, 0), 24: ('dive2', 46, 1, 0), 25: ('dive', 46, 1, 0), 26: ('dive2', 46, 1, 0), 27: ('dive', 45, 1, 0),
       28: ('proud', 43, 1, 0), 29: ('proud', 43, 1, 0), 30: ('run1', 38, 0, 0), 31: ('skid', 31, 0, 0)}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    country(T, art)
    rink(T, art)
    banks(T, art)
    f, g = P['foot'], P['low']
    bank_right(T, art)
    boot(T, 2, P['ice'] + 6, 'far')
    big, mid, wee, pet = (at_pose(t, p) for t in (BIG, MID, WEE, PET))
    for (x, *_), y, tall in ((big, f, 20), (mid, f, 18), (wee, g - 1, 14)):
        cast(T, x, y, tall, 1.8, art)
    # the hole the dog has dug; while it sits, it sits in front of it
    if not 15 <= p < 20:
        T.put((np.hypot((XX - 59) / 2.6, (YY - g + 4) / 3.4) < 1) & T.isa(SNOW), SNOW, 1.6)
    low = pet[0] in ('slide', 'lie', 'lie2', 'rest', 'rest2', 'skid')
    cast(T, pet[1] + (6 if low else 9), g + pet[2], 5 if low else 9, 1.6, art)
    person(T, art, 'big', big[0], f, *big[1:])
    person(T, art, 'mid', mid[0], f, *mid[1:])
    if pet[0] in ('dive', 'dive2'):
        rows = DOG[pet[0]]
        T.sprite(rows, pet[1], g + 1, COAT)
    # the puck, when nobody has it: shot over the ice into the bank; and pushed back to the middle
    at = {18: (43, f + 2), 19: (53, f - 4), 8: (20, g), 9: (20, g)}.get(p) or ((36, f) if 10 <= p < 18 else None)
    if at:
        puck(T, *at)
    x, pose, face, a, b = wee
    person(T, art, 'wee', x, g - 1, pose, face, bool(a), bool(b))
    if not pet[0].startswith('dive'):
        dog(T, pet[1], g + pet[2], pet[0], bool(pet[3]))
    if p in (20, 21):                                                         # where it went in, the snow flies up
        for i, j in (((-2, 0), (-1, -2), (1, -3), (2, -1), (0, -1)), ((-4, -1), (-2, -4), (1, -5), (-3, 1)))[p - 20]:
            T.put(box(58 + i, f - 6 + j, 58 + i + (p == 20), f - 6 + j), SNOW, 9.0)
    if 23 <= p < 28:                                                          # what stick and paws throw out
        for i, j in (((53, -3), (55, -6), (51, 7)), ((54, -5), (52, -6), (49, 6)))[p % 2]:
            T.put(box(i, f + j, i + 1, f + j), SNOW, 8.0)
    boot(T, 0, 62, 'near')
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the pond')


if __name__ == '__main__':
    skies = {'late sky': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
