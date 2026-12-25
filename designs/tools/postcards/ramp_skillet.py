"""ramp-skillet: a family fries wild ramps and potatoes in a mountain cove, and every handful sends a soft puff of steam to the nose of their hound; Ramps, for the North Carolina series, 8 April 2029, on a 64x64 LED panel.

The picture. A cove above the Pigeon River in early April. The wood is still bare, warm grey trunks one behind the other, last year's leaves on the ground, and over them the green of the ramps: single tufts far up, broad leaves that bend over in front. At the left a child in a yellow jacket stands with a tin plate behind the end of a log. A father in a red-brown checked shirt sits on that log right beside a low grey two-burner stove; one hand is at the handle of a black iron skillet, the other stirs from above with a wooden spoon. A grandmother with a grey knot of hair, a pale blouse and a blue-green cardigan sits behind the stove, a tin bowl of washed leaves beside her. At the right, downwind, the hound, brown with a black saddle.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The grandmother drops a handful of leaves into the pan. A wide pale puff rises and drifts along the slope to the hound, which has its chin on its paws. The nose goes up, the head turns away, the front end gets up first, and the hound walks off a few steps and lies down again with its back to it all. The child has held its nose and laughed; then it takes a forkful from its plate after all, and likes it.

How the loop closes. The father stirs once too hard and a piece of golden potato hops out of the pan and lands just where the hound was lying. One eye opens. It gets up, comes back, eats the potato and lies down on the spot, under the next handful, which is already in the grandmother's hand. The leaves wilt to nearly nothing in the pan, as they do, so there is always room for more.

The face. Clock and date stand on the shaded wood in the light text pair; the trunks behind them stay within a step of the wall. The shaded wood passes into the brown slope over some rows, without an edge, and the trunks run on through it. Steam ends at row 29, and nothing moves above it. The art version is the same drawing nine rows higher, with the pale sky through the boughs above, more leaves in front, and one more ramp on a board: two broad leaves that bend apart, a stem that turns from green to red, a small pale bulb with one root.

Facts, each from a page that was read. Wikipedia on the ramp: broad, smooth, light green leaves 20 to 30 cm long with the stalk, often with burgundy tints on the lower stem; most often fried with potatoes in bacon fat or scrambled with eggs. The plant pages of NC State Extension: one, two or three leaves, 4 to 12 inches long and 1 to 3 wide, a conical bulb; one of the earliest edible plants of spring; whoever harvests in the wild should leave the bulb and one leaf in the ground. The National Park Service on the Smokies: the early flowers come up before the trees leaf out, while the full sun reaches the forest floor. Wikipedia on coves: small valleys closed at one end or both, with tulip poplar, basswood, maple, beech and birch; on the Pigeon River: it rises in Haywood County; on portable stoves: two burners set into a table-like surface; on the black and tan coonhound: 53 to 69 cm at the withers. Known only as a search engine quotes them: NC State Extension has ramps growing fast in March and early April, before the canopy closes; shops give an iron skillet as 10.25 inches across, a two-burner stove as 19.5 inches wide.

Sizes, at 14 px to the metre. The father is 22 px seated, from hair to shoe, the child 22 as far as it shows above the log, both a little over the scale so that their faces have room; the grandmother shows 15 above the pan. The hound is 9 px at the withers, 0.6 m, and 22 from nose to tail. A front leaf is 5 to 6 px.

Where it departs from them. The skillet of 0.26 m would be 4 px and is drawn 12, the stove of 0.5 m would be 7 and is drawn 16; the leaves in front, 0.25 m, would be 3 or 4 px. The piece of potato is as large as a fist. The family, their clothes and their hound are our own and copy nobody, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ramp-skillet'
FRAMES, SPEED = 48, 200
META = {"title": "Ramps", "category": "creative",
        "description": "Early April in a mountain cove above the Pigeon River in North Carolina. The trees are still bare, but the whole slope is green with ramps, and a family fries a panful with potatoes in an iron skillet. Every handful sends up a great soft puff, straight to the hound's nose. The hound gets up with a sigh and moves away. Then a piece of potato hops out of the pan. "
                        "#northcarolina #ramps #hound #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_crackglow': pk.make_ramp(['#4A1016', '#9A2214', '#E2520E', '#FF9420', '#FFD468', '#FFF8D8']),
    'nc_barewoods': pk.make_ramp(['#2A2632', '#4E4650', '#7C7070', '#AA9E90', '#D4CAB2', '#F6F2DE']),
    'nc_boulder': pk.make_ramp(['#22262E', '#444A50', '#6E7472', '#9CA094', '#CCCCB8', '#F4F2E2']),
    'nc_horsebay': pk.make_ramp(['#1C1218', '#44241E', '#7A4028', '#B06A3C', '#DEA06A', '#FBE2BA']),
    'nc_brownsugar': pk.make_ramp(['#42201A', '#80421C', '#C07A24', '#EEB040', '#FFDC84', '#FFF8D4']),
    'nc_rampleaf': pk.make_ramp(['#12402C', '#22703A', '#4CA04A', '#8CC86A', '#C8E8A4', '#F6FEE4']),
    'nc_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'nc_skinhoney': pk.make_ramp(['#38202A', '#7A4A38', '#BA7E50', '#E4B07A', '#FAD6A8', '#FFF2DA']),
    'nc_rampstem': pk.make_ramp(['#3A1424', '#7A2A3C', '#B0485A', '#DC8A8E', '#F4C8BC', '#FFF2E6']),
    'nc_check': pk.make_ramp(['#2E161C', '#5A2A28', '#8E4434', '#B8684A', '#DEA078', '#F8DEBE']),
    'nc_greybun': pk.make_ramp(['#3A3434', '#6A6260', '#989088', '#C4BCAE', '#E6E0D0', '#FBF8EE']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'nc_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'nc_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'nc_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nc_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
})
# drawn in quarter steps
FINE = ()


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


# ---- the plan, in the rows of the face; the art version stands UP rows higher
UP = {True: 9, False: 0}
LIFT = [0]


def rows():
    """The row of the plan at each pixel."""
    return YY + LIFT[0]


def at_pose(table, t):
    """What a table of (first pose: state) says at pose t."""
    return table[max(q for q in table if q <= t)]


class Sheet(Tones):
    """Tones whose hand-drawn dots and sprites are placed in the rows of the plan."""

    def dot(self, x, y, name, step):
        super().dot(x, round(y) - LIFT[0], name, step)

    def draw(self, sprite, x0, y0, legend, flip=False):
        """A sprite of letters, its first row on row y0."""
        for j, row in enumerate(sprite):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])


# ---- the wood: grey trunks, the wall of the wood in shade behind them, the slope below
WALL = {False: ((0, .2), (12, .6), (22, 1.1), (27, 1.7), (33, 2.8), (42, 4.0)), True: ((0, 6.4), (6, 5.0), (12, 3.6), (20, 2.8), (28, 3.2), (38, 4.0))}
# foot column, foot row, width, columns by which its top stands to the right, tone against the wall
TRUNKS = ((10, 34, 1, 1, .5), (39, 35, 1, -1, .5), (54, 36, 1, 1, .5), (17, 33, 2, -2, .7), (34, 38, 2, 2, .9), (59, 40, 2, -1, 1.0), (0, 43, 3, 1, 1.2), (47, 42, 3, 3, 1.2))


def wall(T, art):
    T.put(YY >= 0, 'nc_barewoods', whole(np.interp(YY, *zip(*WALL[art])) + (.9 if art else .2) * (vn(XX / 3.4, YY / 9, 1.0, 71) - .5), 4))


def trunks(T, art):
    """Bare trunks of unlike width and distance. Above row 28 of the face they stay within one step of the wall, so that the clock keeps its calm."""
    r = rows()
    for k, (x, foot, w, _, dark) in enumerate(TRUNKS):
        left = trunk_at(k, r)
        on = (XX >= left) & (XX < left + w) & (r <= foot)
        s = T.step - (dark * (.95 if art else np.interp(r, (0, 8, 24, 33), (-.35, 0, .55, 1.1))))
        side = np.where(XX == left, .5, 0) * (w > 1) * (1 if art else np.interp(r, (26, 34), (.6, 1)))
        T.put(on, 'nc_barewoods', whole(s + side, 4))
        if w > 1:                                                             # the roots, standing in the green
            for i in (-1, w):
                T.dot(x + i, foot, 'nc_barewoods', 2.2)


# boughs: which trunk, the row it leaves it, then two reaches of (columns, rows)
LIMBS = ((7, 17, -4, 6, -1, 5), (7, 23, 6, 8, 1, 6), (6, 25, 4, 7, 1, 8), (3, 20, 4, 6, 1, 6), (3, 27, -4, 6, -1, 4), (5, 24, 4, 6, 0, 5), (4, 25, -4, 7, -1, 6), (4, 18, 3, 6, 0, 5))


def trunk_at(k, r):
    """The left column of trunk k at a row of the plan."""
    x, foot, _, lean, _ = TRUNKS[k]
    return np.round(x + lean * (foot - r) / 40 + .5 * np.sin(r / 7 + k))


def limbs(T):
    """Bare boughs of the art version, each rising steeply out of its trunk."""
    for k, y, *way in LIMBS:
        a = (float(trunk_at(k, y + LIFT[0])) + (TRUNKS[k][2] - 1) * (way[0] > 0), y + LIFT[0])
        b = (a[0] + way[0], a[1] - way[1])
        for i, j in stroke(a, b) + stroke(b, (b[0] + way[2], b[1] - way[3])):
            T.dot(i, j, 'nc_barewoods', whole(np.interp(j - LIFT[0], *zip(*WALL[True])) - 1, 4))   # a step under the wall, all the way up


def hill(x):
    """The row where the green of the near slope begins; it climbs to the right."""
    return np.interp(x, (0, 20, 34, 46, 63), (46, 45, 43, 42, 39))


# ---- the ramps: two or three broad soft leaves that rise from one point and bend over. L leaf, l its shaded half, h the shine, r the reddish stem
NEAR = (['....hLL.....', '...hLLl.hL..', '.hLLLl.hLLL.', 'hLLll..LLlLL', 'LLl.lLLLl.lL', 'l....LLl...l', '.....rr.....'],
        ['.hLLL.......', 'hLLlLL..hL..', 'LLl.lL.hLLL.', 'Ll...LLLllLL', 'l....lLl..lL', '......r....l', '......r.....'],
        ['......hL.....', '..hL.hLLl....', 'hLLLLhLl.hLL.', 'LLllLLLl.LLLL', 'l...lLLLLLl.l', '.....rr......'])
MID = (['.hL....', 'LLLL.hL', 'l.lLLLL', '...l..l'], ['...hL.', 'hLLLLL', 'LlLl.l', '..l...'], ['.hLL..', 'LLlLLL', 'l..Lll'])
FAR = (['.LL..', 'LLlL.', '..l..'], ['..LL', 'LLlL'], ['.LL.', 'lL.L'])


def leaf(tone):
    return dict(L=('nc_rampleaf', tone), l=('nc_rampleaf', tone - 1.7), h=('nc_rampleaf', tone + 1.4), r=('nc_rampstem', 3.6))


def plants(T, line, sheet, step, tone, seed):
    """A loose row of plants along a row of the plan, in unlike places and heights; none above the near slope's edge unless line says so."""
    x = -3 + step * float(_hash(line, 1, seed))
    while x < 64:
        a, b = (float(_hash(x, line, seed + i)) for i in (2, 3))
        yield round(x), line + round(2.6 * b - 1.3), sheet[int(a * 2.99)], b > .5
        x += step * (.65 + .8 * a)


def slope(im, art):
    """The far slope: brown leaves of last year, single tufts of green on them, smaller and hazier upward."""
    r = rows()
    edge = 29.5 + 2.5 * vn(XX / 6, 0 * XX, 1.0, 5) - .05 * XX
    clear = np.round(np.clip((r - edge) / 14, 0, 1) * 8)[..., None] / 8
    soft = 1 if art else np.round(np.clip((r - 27) / 7, 0, 1) * 7)[..., None] / 7       # on the face the wood passes into the slope over some rows, with no edge
    ground = colours('nc_leaflitter', whole(3.4 + .8 * (vn(XX / 4, r / 1.4, 1.0, 8) > .6) - .6 * (vn(XX / 3, r / 1.2, 1.0, 9) < .3), 2))
    on = r >= (edge if art else 27)
    a = (.2 + .5 * clear) * soft
    haze = np.array(im)
    im[on] = (ground * a + haze * (1 - a))[on]
    G = Sheet()
    for line, step in ((31, 11), (33, 9), (36, 9), (38, 8), (41, 8), (44, 8)):
        for x, y, tuft, turned in plants(G, line, FAR, step, 0, 41):
            if y <= hill(x) + 2:
                G.draw(tuft, x, y, leaf(3.8), flip=turned)
    tuft = np.array(im)
    G.lay(tuft)
    a = (.3 + .5 * clear) * soft
    im[:] = np.where((G.name >= 0)[..., None], tuft * a + im * (1 - a), im)


def clumps(T):
    """The near slope: ramps in unlike places, small above and large in front, last year's brown leaves between them."""
    r = rows()
    top = np.round(hill(XX) + 1.4 * (vn(XX / 2.5, 0 * XX, 1.0, 3) - .5))
    T.put(r >= top, 'nc_rampleaf', whole(np.interp(r, (40, 50, 62), (3.0, 2.6, 2.0)) + .5 * (vn(XX / 5, r / 2, 1.0, 14) > .6), 2))
    litter = vn(XX / 4.5, r / 1.7, 1.0, 19) > .66
    T.put((r >= top + 1) & litter, 'nc_leaflitter', whole(np.interp(r, (42, 60), (4.4, 3.2)) + .7 * (vn(XX / 1.4, r, 1.0, 23) > .7), 2))
    for line, sheet, step, tone in ((42, FAR, 6, 4.2), (45, MID, 9, 4.3), (49, MID, 9, 4.6), (53, MID, 10, 4.9)):
        for x, y, one, turned in plants(T, line, sheet, step, tone, 7):
            if y > hill(x) - 1:
                T.draw(one, x, y, leaf(tone), flip=turned)


FRONT = ((-4, 59, 0, False), (7, 60, 1, False), (23, 59, 0, False), (38, 59, 2, False), (52, 57, 0, True), (-2, 68, 2, True), (13, 67, 0, True), (28, 69, 1, True), (42, 67, 0, False), (55, 66, 2, False))


def front(T, art):
    for x, y, k, turned in FRONT:
        if art and x == 23:                                                   # there lies the board
            continue
        for i in range(2, 11):
            T.dot(x + i, y + len(NEAR[k]), 'nc_rampleaf', 1.4)
        T.draw(NEAR[k], x, y, leaf(5.2), flip=turned)


RAMP = ['..LLL.............',
        '...LmLL...........',
        '....LLmLL.........',
        '.....lLLmLL.......',
        '...LLLLLlLLss.....',
        '.LLLmmmmmLLsss....',
        'LLmLLLLLLl.ssq....',
        'Lll.........qrwww.',
        'Ll...........rwwuv']


def board(T):
    """The art version only: one more ramp on a board, washed, lying at a slant. Two broad leaves with a light midrib that bend apart, a stem that turns from green to red, a small pale bulb with one root."""
    for y in range(58, 69):
        a = 21 - (y - 58) // 3
        for x in range(a, a + 20):
            T.dot(x, y, 'nc_raftwood', (6.6 if (y - 58) % 5 else 6.0) if y < 67 else 7.6 if y == 67 else 1.6)
    T.draw(RAMP, 21, 58, dict(L=('nc_rampleaf', 4.0), l=('nc_rampleaf', 2.2), m=('nc_rampleaf', 5.6), s=('nc_rampleaf', 5.4), q=('nc_check', 5.0), r=('nc_rampstem', 3.0), w=('nc_whitestone', 9.0), u=('nc_whitestone', 7.0), v=('nc_raftwood', 8.4)))


# ---- the hearth: a flat stone, a stove with two burners, the skillet
PAN = (21, 43)
SHAPE = ['...rrrrrr...', '.rrffffffrr.', 'rffffffffffr', 'rffffffffffr', '.RRffffffRR.', '..kRRRRRRk..', '...kkkkkk...']


def stove(T, t):
    """Low and grey, seen a little from above: the lit burner under the pan, the other one empty beside it."""
    r = rows()
    a = np.clip((np.abs(XX - 28.5) - 8) / 1.6, 0, 2) + (vn(XX / 2.3, 0 * r, 1.0, 6) > .6)
    T.put((r >= 54) & (r <= 57 - a) & (np.abs(XX - 28) <= 9), 'nc_boulder', whole(4.0 - .8 * (r - 54) + .7 * (vn(XX / 3, r, 1.0, 4) > .55), 2))
    T.put((r == 58 - a) & (np.abs(XX - 28) <= 9), 'nc_rampleaf', 1.2)
    on = (XX >= 21) & (XX <= 36)
    T.put(on & (r >= 49) & (r <= 51), 'nc_steel', whole(7.0 - .3 * (r - 49), 2))
    T.put(on & (r >= 52) & (r <= 53), 'nc_steel', whole(5.0 - 1.2 * (r - 52), 2))
    T.put((r == 50) & (XX >= 24) & (XX <= 29), 'nc_crackglow', whole(6.0 - .8 * np.abs(XX - 26.5) + .5 * (t % 8 < 4), 2))
    for x, y in ((33, 49), (34, 49), (32, 50), (35, 50), (33, 51), (34, 51)):  # the empty burner, a ring
        T.dot(x, y, 'nc_castiron', 3.0)


# what lies in the pan, four rows of it from its far side to the near one. g gold, G crisp gold, L fresh leaf, l wilted strip, a dot: the black iron
FOOD = {'fresh': ('.LhLL.', 'LLhLlLhL', 'hLLlLLhL', '.LlLhL.'), 'less': ('..gLL.', 'LggLlggL', 'gLlLggLl', '.LGgLl.'), 'soft': ('..Lgg.', 'ggLlGg.g', 'GgLgglLg', '.lggLG.'),
        'gold': ('..ggL.', '.ggGl.gg', 'ggLlggGg', '.Gg.ggl'), 'turn': ('.gg.g.', 'lggGgLlg', 'g.llggGg', '.ggGgg.'), 'over': ('...gg.', 'gg.lgGgg', 'GgLgg.Ll', '.lggGgg')}
LIES = {0: 'gold', 3: 'fresh', 6: 'less', 9: 'soft', 12: 'gold', 15: 'turn', 18: 'over', 20: 'turn', 24: 'over', 28: 'gold'}


def food(T, t):
    x0, y0 = PAN
    C = dict(g=('nc_brownsugar', 6.4), G=('nc_brownsugar', 4.8), L=('nc_rampleaf', 4.2), l=('nc_rampleaf', 2.6), h=('nc_rampleaf', 6.0))
    for j, (row, i) in enumerate(zip(FOOD[at_pose(LIES, t)], (3, 2, 2, 2))):
        T.draw([row], x0 + i, y0 + 1 + j, C)
    if 3 <= t < 6:                                                            # the fresh heap stands above the rim, then sinks
        T.draw(['..hLL...', '.LLlLhL.'] if t < 5 else ['..LLlL..'], x0 + 2, y0 - (t < 5), C)


def skillet(T, t):
    x0, y0 = PAN
    T.draw(SHAPE, x0, y0, dict(r=('nc_castiron', 5.0), R=('nc_castiron', 4.0), k=('nc_castiron', 1.6), f=('nc_castiron', .8)))
    for i, j, s in ((-1, 3, 3.0), (-2, 4, 3.0), (-1, 4, 2.0), (-3, 4, 2.6), (-3, 5, 1.8), (-2, 5, 1.8)):   # the short handle, turned to the cook
        T.dot(x0 + i, y0 + j, 'nc_castiron', s)
    food(T, t)


# ---- limbs: two bones of one length each, the joint found from both ends
ARMS = []


def joint(a, c, bone, side):
    """The joint between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, side, ramp, tone, bone):
    """A sleeve two pixels wide from shoulder a to wrist c, its lower edge darker."""
    b = joint(a, c, bone, side)
    ARMS.append((who, a, b, c))
    way = stroke(a, b) + stroke(b, c)
    for p, q in ((a, b), (b, c)):
        steep = abs(q[1] - p[1]) > 1.4 * abs(q[0] - p[0])
        for x, y in stroke(p, q):
            T.dot(x + steep, y + 1 - steep, ramp, tone - 1.0)
    for x, y in way:
        T.dot(x, y, ramp, tone)


def fist(T, c, name, tone, shape=((0, 0), (1, 0), (0, 1), (1, 1))):
    for i, j in shape:
        T.dot(int(np.floor(c[0] + .5)) + i, int(np.floor(c[1] + .5)) + j, name, tone)


# ---- the family. h hair, H its light, s skin, n nose, m mouth, o laughing mouth, e eye, z shut eye
TAN, HONEY = 'nc_skintan', 'nc_skinhoney'


def ink(skin, tone, hair, lit):
    return dict(s=(skin, tone), n=(skin, tone), m=(skin, tone - .9), o=(skin, tone - 2.2), z=(skin, tone - 2.6), e=('nc_hair', 0), h=hair, H=lit)


DAD = ['..hHHh..',
       '.hHhhhh.',
       'hhhhsss.',
       'hhssess.',
       'hhsssssn',
       '.hsssss.',
       '..sssmm.',
       '..sssss.',
       '..sss...']


def dad(T, t, arms):
    """He sits on a log right beside the stove, whole, both arms free toward the pan: one hand by its handle, the other stirs from above."""
    C = ink(TAN, 5.2, ('nc_hair', .6), ('nc_hair', 1.8))
    if not arms:
        for x in range(1, 19):                                                # the log lies on its side, bark along it, the sawn end at the left
            for y in range(53, 58):
                T.dot(x, y, 'nc_bark', (5.4, 4.6, 4.0, 3.2, 2.2)[y - 53] - .9 * (_hash(x // 3, y, 12) > .6))
        T.draw(['.ww.', 'wvvw', 'wvuw', 'wvvw', '.ww.'], 0, 53, dict(w=('nc_raftwood', 7.0), v=('nc_raftwood', 6.0), u=('nc_raftwood', 4.4)))
        for y in range(45, 53):                                               # the trunk, checked in two close tones
            for x in range(11 + (y == 45), 18 - (y == 45)):
                T.dot(x, y, 'nc_check', 4.2 + .7 * ((x // 2 + y // 2) % 2) - .6 * (x == 11))
        for y in range(51, 57):                                               # a column of shade parts his leg from the stove
            T.dot(20, y, 'nc_rampleaf', .8)
        for x in range(12, 20):
            for y in (51, 52, 53):
                T.dot(x, y, 'nc_denim', 4.2 - .5 * (y - 51))
        for y in range(53, 56):
            for x in (17, 18, 19):
                T.dot(x, y, 'nc_denim', 3.4 - .5 * (x == 17))
        T.draw(['kKK.', 'kkkK'], 18, 56, dict(k=('nc_hair', .4), K=('nc_hair', 2.2)))   # the shoe, on the ground before the stone
        T.draw(DAD, 11, 36, C)
        return
    hx, hy = STIR[at_pose(SWING, t)]
    way = stroke((hx + .6, hy + .6), SPOON[at_pose(SWING, t)])
    for q in way:                                                             # the wooden spoon, held at its upper end, the bowl in the food
        T.dot(*q, 'nc_raftwood', 8.4)
    for i, j, k in ((0, 0, 8.4), (1, 0, 7.6), (0, 1, 7.6), (1, 1, 7.6)):
        T.dot(way[-1][0] + i, way[-1][1] + j, 'nc_raftwood', k)
    arm(T, 'dad far', (15.6, 46), (hx - 1, hy + 1), 1, 'nc_check', 3.6, BONES['dad'])
    fist(T, (hx, hy), TAN, 5.2, ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 1)))
    arm(T, 'dad near', (12.6, 45.6), (17, 46.6), 1, 'nc_check', 5.6, BONES['dad'])
    fist(T, (17, 46), TAN, 5.4, ((0, 0), (1, 0), (0, 1), (1, 1)))


BONES = {'dad': 4.9, 'gran': 4.4, 'child': 3.2}
STIR = {'a': (22, 38), 'b': (23, 38), 'c': (22, 39), 'd': (22, 37)}
SPOON = {'a': (24, 45), 'b': (25, 45), 'c': (24, 46), 'd': (24, 44)}
SWING = {0: 'a', 5: 'b', 7: 'c', 9: 'a', 11: 'b', 13: 'c', 15: 'a', 17: 'b', 19: 'c', 20: 'c', 21: 'd', 23: 'a', 26: 'b', 28: 'c', 30: 'a'}

GRAN = {'pan': ['....hHHh...',
                '...hHhhhh..',
                '.bBdhhsss..',
                'bBbdhhsses.',
                'bbbdhsssssn',
                '.bb.hsssss.',
                '.....sssmm.',
                '.....sssss.',
                '.....sss...']}
GRAN['smile'] = GRAN['pan'][:3] + ['bBbdhhsszs.'] + GRAN['pan'][4:]


def gran(T, t, arms):
    """She sits on a stone behind the stove, a little higher up the slope; body and skirt go on down behind pan and stove."""
    C = ink(TAN, 5.8, ('nc_greybun', 6.0), ('nc_greybun', 7.4))
    C.update(b=('nc_greybun', 5.6), B=('nc_greybun', 7.2), d=('nc_greybun', 2.6))
    if not arms:
        for y in range(37, 46):
            for x in range(26 + (y < 38), 35 - (y < 38)):
                T.dot(x, y, 'nc_parasolteal', .6 if x in (26, 34) else 3.0 if x == 33 else 1.8)
        for y in range(46, 51):                                               # the skirt, over the thigh to the knee, lit along its upper side
            for x in range(26, 38 - (y == 46)):
                T.dot(x, y, 'nc_cloth_plum', 4.4 if y == 46 else 1.8 if x == 37 else 2.6)
        T.dot(33, 45, 'nc_cloth_plum', 3.6)                                   # and up to the cardigan's hem
        for x, y in ((31, 37), (32, 37), (32, 38), (32, 39)):                 # the blouse at her neck
            T.dot(x, y, 'nc_whitestone', 7.6 - .8 * (y == 39))
        arm(T, 'gran far', (32.4, 39), (35.6, 43.4), 1, 'nc_parasolteal', 1.4, BONES['gran'])
        T.draw(GRAN[at_pose({0: 'pan', 9: 'smile', 13: 'pan'}, t)], 24, 28, C)
        for x in range(35, 39):                                               # a tin bowl with the washed leaves
            T.dot(x, 43, 'nc_rampleaf', 4.6 - .8 * (x == 38))
            T.dot(x, 44, 'nc_steel', 8.4)
        for x in (36, 37):
            T.dot(x, 42, 'nc_rampleaf', 4.6)
            T.dot(x, 45, 'nc_steel', 6.0)
        fist(T, (35, 45), TAN, 5.6, ((0, 0), (-1, 0), (-1, -1)))
        return
    x, y = at_pose(HAND, t)
    arm(T, 'gran near', (28.6, 38.6), (x, y), 1, 'nc_parasolteal', 2.8, BONES['gran'])
    if at_pose(HAS, t):
        T.draw(BUNCH, x - 1, y + 1, dict(L=('nc_rampleaf', 4.8), l=('nc_rampleaf', 2.8), h=('nc_rampleaf', 6.6), r=('nc_rampstem', 3.6)))
    fist(T, (x, y), TAN, 6.2, ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1)))


BUNCH = ['.rr..', 'LLlLL', 'LlLLh', 'LL.LL', 'l...L']
HAND = {0: (32, 37), 2: (31, 37), 4: (30, 39), 6: (30, 41), 27: (30, 40), 28: (32, 38), 29: (32, 37)}
HAS = {0: 1, 3: 0, 27: 1}

CHILD = {'plain': ['..hHhh..',
                   '.hHhhhh.',
                   'hhhhhhhh',
                   'hssssssh',
                   'hsessesh',
                   '.ssnsss.',
                   '.ssssss.',
                   '.ssmmss.',
                   '..ssss..',
                   '...ss...']}
CHILD['laugh'] = CHILD['plain'][:4] + ['hszsszsh', '.ssnsss.', '.ssssss.', '.ssooos.'] + CHILD['plain'][8:]
CHILD['pinch'] = ['..hHhh..',                                                 # turned to the pan, eyes shut
                  '.hHhhhh.',
                  'hhhhhhh.',
                  'hhhhsss.',
                  'hhhsszz.',
                  'hhhssss.',
                  '.hhssss.',
                  '..sssoo.',
                  '..ssss..',
                  '...ss...']


def child(T, t):
    """The child stands behind the end of the log with a tin plate, first with its nose in its fingers, later with a fork."""
    C = ink(HONEY, 6.2, ('nc_hair', .4), ('nc_hair', 1.6))
    for y in range(49, 53):
        for x in (2, 3, 5, 6):
            T.dot(x, y, 'nc_cloth_plum', 3.4)
    for y in range(41, 49):
        for x in range(1 + (y == 41), 8 - (y == 41)):
            T.dot(x, y, 'nc_cloth_yellow', 4.6 - .8 * (y > 47))
    how = at_pose(DOING, t)
    T.draw(CHILD[at_pose(MOOD, t)], 0, 31, C)
    arm(T, 'child left', (1.6, 42), (2, 47), 1, 'nc_cloth_yellow', 3.6, BONES['child'])
    for x in range(2, 7):
        T.dot(x, 46, 'nc_whitestone', 8.0)
        T.dot(x, 47, 'nc_cloth_yellow', 2.6)
    for x in (3, 4, 5) if t < 16 or t > 28 else (3, 4):
        T.dot(x, 45, 'nc_brownsugar' if x == 4 else 'nc_rampleaf', 3.4)
    fist(T, (2, 47), HONEY, 5.4, ((0, 0), (1, 0)))
    c = {'side': (7.6, 47), 'nose': (8, 39.4), 'fork': (7, 44), 'bite': (6.4, 40)}[how]
    arm(T, 'child right', (6, 42), c, -1 if how == 'side' else 1, 'nc_cloth_yellow', 6.0, BONES['child'])
    if how == 'side':
        fist(T, (7, 48), HONEY, 5.4, ((0, 0), (1, 0)))
    elif how == 'nose':
        fist(T, (7, 36), HONEY, 4.6, ((0, 0), (0, 1), (1, 1), (1, 2), (0, 2)))
    elif how == 'fork':
        for q in ((6, 43), (5, 44)):
            T.dot(*q, 'nc_steel', 8.0)
        fist(T, (7, 42), HONEY, 5.4, ((0, 0), (1, 0), (0, 1), (1, 1)))
    else:
        fist(T, (6, 38), HONEY, 5.4, ((0, 0), (1, 0), (0, 1), (1, 1)))
        T.dot(5, 38, 'nc_steel', 8.0)
        T.dot(4, 38, 'nc_brownsugar' if t < 20 else HONEY, 6.4 if t < 20 else 5.0)


MOOD = {0: 'plain', 5: 'pinch', 13: 'laugh', 16: 'plain', 18: 'laugh', 23: 'plain'}
DOING = {0: 'side', 5: 'nose', 13: 'side', 16: 'fork', 18: 'bite', 22: 'side'}


# ---- the hound, drawn facing right. S black saddle, s its light, o brown, O lit, d shaded, E hanging ear, m muzzle, M its shade, n nose, e eye, z shut
HOUND = {
    'body': ['.sssssssSo..',
             'oSSSSSSSSSoo',
             'ooSSSSSSoooo',
             'oooooooooooO',
             'ooo..oooooO.'],
    'lie': ['....ssssss..........',
            '..oSSSSSSSSo..ooo...',
            '.oooSSSSSSoooEoooo..',
            '.oOOooSSooooEEozommn',
            '.oOOooooooooEEoommm.',
            'dddooooddooo.E.ooooo'],
    'chest': ['....ssssss.oooo.',
              '..oSSSSSSSSoooo.',
              '.oooSSSSSSoooo..',
              '.oOOooSSooooooO.',
              '.oOOooooooooooO.',
              'dddooooddoooooooo'],
    'sit': ['...........oSo.',
            '.........SSSoo.',
            '.......SSSSooO.',
            '.....SSSSSoooO.',
            '....SSSSSSoooo.',
            '...ooSSSSoooo..',
            '..ooOoooo.doo..',
            '..oOOooo..doo..',
            'ddooooooo.dooo.'],
}
HEADS = {'up': ['..oooo....', '.EoooeoO..', 'EEooooommn', 'EEooommmm.', '.Eoooo....'],
         'shut': ['..oooo....', '.EooozoO..', 'EEooooommn', 'EEooommmm.', '.Eoooo....'],
         'high': ['......mn..', '..oooOmm..', '.EoooeoM..', 'EEooooM...', 'EEoooo....']}
COAT = dict(o=('nc_horsebay', 5.6), O=('nc_horsebay', 6.8), d=('nc_horsebay', 3.6), S=('nc_castiron', 1.6), E=('nc_horsebay', 3.2), m=('nc_horsebay', 7.6), M=('nc_horsebay', 6.6), s=('nc_castiron', 2.8), n=('nc_castiron', .4), e=('nc_castiron', .2), z=('nc_horsebay', 2.6))
STEPS = (((2, 0), (-2, 1)), ((-2, 0), (0, 1)), ((-1, 1), (2, 0)), ((0, 1), (-2, 0)))


def shank(T, x, top, n, dx, ink_):
    for j in range(n):
        T.dot(x + round(dx * (j + 1) / n), top + j, *ink_)
    T.dot(x + dx + 1, top + n - 1, *ink_)


def hound(T, x, foot, how, right, gait=None, look=True):
    """x: the column of the rump end on the plan when it faces right, or of the nose end when it faces left; foot: the row of the paws; look: the head points the way the body does."""
    M = Sheet()                                                               # drawn facing right from column 20, then turned if need be
    if how in ('lie', 'awake'):
        M.draw(HOUND['lie'], 20, foot - 5, dict(COAT, z=COAT['e']) if how == 'awake' else COAT)
    elif how in ('rise', 'sniff'):
        M.draw(HOUND['chest'], 20, foot - 5, COAT)
        M.draw(HEADS['high' if how == 'sniff' else 'shut'], 31 if look else 27, foot - 9, COAT, flip=not look)
    elif how == 'sit':
        M.draw(HOUND['sit'], 20, foot - 8, COAT)
        M.draw(HEADS['up' if look else 'shut'], 31 if look else 26, foot - 12, COAT, flip=not look)
    else:
        a, b = STEPS[gait % 4] if gait is not None else ((0, 0), (0, 0))
        top = foot - 8
        far = COAT['d']
        shank(M, 24, top + 5, 4 - a[1], a[0] + (gait is None), far)
        shank(M, 33, top + 5, 4 - b[1], b[0] + (gait is None), far)
        M.draw(HOUND['body'], 22, top, COAT)
        for i, j, c in ((21, 1, 'S'), (20, 0, 'S'), (19, -1, 'S'), (19, -2, 'o')):
            M.dot(i, top + j, *COAT[c])
        shank(M, 22, top + 5, 4 - b[1], b[0], COAT['o'])
        shank(M, 31, top + 5, 4 - a[1], a[0], COAT['o'])
        if how == 'eat':
            M.draw(HEADS['up'], 32, foot - 4, COAT)
            for i, j in ((32, 1), (33, 1), (32, 2), (33, 2), (34, 2), (33, 3), (34, 3)):
                M.dot(i, top + j, *COAT['o'])
        else:
            M.draw(HEADS['up'], 31, top - 4, COAT)
    on = M.name >= 0
    ys, xs = np.nonzero(on)
    for y, u in zip(ys, xs):
        v = x + (u - 20) if right else x + 40 - u
        if 0 <= v < N:
            T.step[y, v], T.name[y, v] = M.step[y, u], T.index(M.names[M.name[y, u]])


# pose: (how, faces right, column, row of the paws, step of the walk, looks ahead)
DOES = {0: ('lie', False, 37, 56, None, True), 8: ('sniff', False, 37, 56, None, True), 10: ('rise', False, 37, 56, None, False), 12: ('sit', True, 37, 56, None, True),
        13: ('stand', True, 37, 56, 0, True), 14: ('stand', True, 39, 55, 1, True), 15: ('stand', True, 41, 54, 2, True), 16: ('stand', True, 42, 53, 3, True), 17: ('sit', True, 42, 52, None, True),
        18: ('lie', True, 43, 52, None, True), 24: ('awake', True, 43, 52, None, True), 25: ('sit', True, 42, 52, None, False), 26: ('stand', False, 41, 53, 0, True), 27: ('stand', False, 40, 54, 1, True), 28: ('stand', False, 39, 55, 2, True),
        29: ('eat', False, 38, 56, None, True), 31: ('rise', False, 37, 56, None, True)}


def shadow(T, x, foot, wide):
    r = rows()
    T.step[(r >= foot) & (r <= foot + 1) & (XX >= x + 1) & (XX <= x + wide) & (T.name == T.index('nc_rampleaf'))] -= 1.0


# ---- the potato that hops out of the pan
HOP = {21: (36, 39), 22: (38, 45), 23: (37, 52), 24: (37, 55)}


def crumb(T, t):
    if 21 <= t < 30:
        x, y = at_pose(HOP, t)
        for i, j, s in ((0, 0, 7.6), (1, 0, 7.0), (0, 1, 6.0), (1, 1, 5.4)):
            T.dot(x + i, y + j, 'nc_brownsugar', s)


# ---- the steam: puffs that are born over the pan, rise, lean downwind, widen and thin out
PUFFS = [(2.2 + .75 * k, 1.0) for k in range(8)] + [(9 + 1.2 * k, .5) for k in range(20)]


def steam(im, t, her):
    """Wide and pale and soft at its edge, never a line. Above row 28 of the face there is none."""
    r = rows()
    d = np.zeros((N, N))
    for k, (born, much) in enumerate(PUFFS):
        u = ((t - born) % BEATS) / 12
        if u >= 1:
            continue
        x = 31 + 21.6 * u + 2 * (float(_hash(k, 1, 5)) - .5)
        y = 43 - 5 * np.sin(np.pi * min(1, u * 1.3) * .7) + 6 * u ** 1.5 + 3.4 * (float(_hash(k, 2, 5)) - .5) * min(1, 3 * u)
        a, b = 2.0 + 5.6 * u, 1.9 + 3.1 * u
        d += much * min(1, .75 + 3 * u) * (1 - u) ** .8 * np.exp(-(((XX - x) / a) ** 2 + ((r - y) / b) ** 2))
    d *= .2 + 1.6 * vn((XX - t * 1.2) / 3.6, (r + t * .5) / 2.2, 1.0, 33)
    d *= np.clip((r - 29) / 3, 0, 1) * np.where(her, .3, 1)                   # it drifts past the grandmother, a thin veil on her at most
    a = np.round(np.clip(0.86 * (1 - np.exp(-1.15 * d)), 0, .84) * 12)[..., None] / 12
    im[:] = im * (1 - a) + np.array(rgb('#EFEBDD'), float) * a


def scene(p, art):
    t = (p + START) % BEATS
    LIFT[0] = UP[art]
    ARMS.clear()
    im = np.zeros((N, N, 3))
    T = Sheet()
    wall(T, art)
    T.lay(im)
    slope(im, art)
    K = Sheet()
    wall(K, art)
    keep = K.step.copy()
    trunks(K, art)
    K.name[(K.step == keep) & (K.name == 0)] = -1
    if art:
        limbs(K)
    K.lay(im)
    T = Sheet()
    clumps(T)
    how, right, x, foot, gait, look = at_pose(DOES, t)
    shadow(T, x, foot, 18)
    gran(T, t, False)
    her = T.names and np.isin(T.name, [T.index(n) for n in (TAN, 'nc_parasolteal', 'nc_whitestone', 'nc_greybun')]) | ((XX >= 35) & (XX <= 38) & (rows() >= 42) & (rows() <= 45))
    child(T, t)
    stove(T, t)
    dad(T, t, False)
    if 5 <= t < 28:
        gran(T, t, True)
    skillet(T, t)
    dad(T, t, True)
    T.lay(im)
    steam(im, t, her)
    T = Sheet()
    if not 5 <= t < 28:                                                       # her hand and the leaves in it stand clear of the steam
        gran(T, t, True)
    crumb(T, t)
    hound(T, x, foot, how, right, gait, look)
    if art:
        board(T)
    front(T, art)
    T.lay(im)
    return im


START = 9                                                                     # the pose of the story that opens the film


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ramps')


if __name__ == '__main__':
    walls = {'the wood in shade': [(y, pk.shade('nc_barewoods', s)) for y, s in WALL[False][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
