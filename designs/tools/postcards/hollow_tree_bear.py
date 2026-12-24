"""hollow-tree-bear: a black bear looks out of a hole high in a huge hollow cypress in the flooded Delta woods, her cub's nose beside her, a wood duck passing below; Mississippi, held for 23 February 2029, on a 64x64 LED panel.

The picture. One immense silver-grey cypress fills the frame. Its swollen, fluted foot stands in level brown water, dark up to the line of an earlier flood, with a few knees beside it; paler trunks go back into the rain. A long tear left by a broken limb opens into the hollow, and there is the bear: blue-black coat with a cool rim, brown muzzle, both forepaws over the worn lower edge. The hollow behind her is warm brown, so that she shows. Single drops fall and open thin rings, few at first, then more, then few again.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A drake wood duck swims in from the left. The bear watches him, and a small nose at her elbow comes up over the edge to watch too. That is far enough: she puts her chin down over it, and it is gone. She turns after the duck, and up comes the nose on her other side.

How the loop closes. The duck swims out at the right. The bear finds the nose, shuts her eyes for a moment, the nose goes down by itself, she moves back to her place, the next duck comes in at the left and the nose is up on that side again. The rings and drops each have their own birth and end.

The face. The same tree, broader and seen from nearer, so that clock and date stand on plain bark with the dark text pair; the hole lies below them, to the right of the date. Nothing changes at x 10-54 above row 28.

Facts, each from a page that was read. Ursus 23(1), on dens in Mississippi: 10 of 20 den trees were bald cypress, these on average 1.67 m and at most 2.92 m through at breast height; the openings lay 2.7 to 17.7 m up, 11.5 m on average, on average 1.90 m high and 0.47 m wide, at most 0.85 m wide; mothers left their dens from 18 March on; one mother with two cubs left a tree den because of a flood. Proceedings of the Southeastern Association of Fish and Wildlife Agencies, 1990, on the Tensas River in Louisiana: bears denned in hollow cypresses over water, 5 to 15 m above it, had to wade or swim there, and the cavities came from broken limbs and tops. Delta Wildlife: black coat, brown muzzle, cubs born in January. The North American Bear Center: at the end of February cubs are four to six weeks old, weigh two to three pounds, their eyes are opening or open, and they crawl but cannot walk yet. Wikipedia, American black bear: head and body 1.20 to 1.88 m, skull 0.26 to 0.32 m; Wood duck: 0.47 to 0.54 m. Audubon and Alabama's extension service: wood ducks live in wooded swamps, pair by midwinter and nest from early February.

Sizes, at 12 px to the metre. The trunk above its flare is 35 px or 2.9 m through in the art version, as the largest den cypress measured in Mississippi, and 45 px or 3.7 m on the face. The hole's lower edge is 33 px or 2.7 m above the water in the art version, as low as the lowest one measured, and 17 px or 1.4 m on the face, lower than any: the panel has no room for the usual 11 m.

Where it departs from them. The bears are larger than life, or they would be dots: the head is 9 px wide, two and a half times its size, and the hole 15 px or 1.25 m wide, one and a half times the widest measured. The duck is 11 px long, nearly twice its size. His mate is not in the picture. A cub of this age would crawl round its mother more slowly.

Set here for the series: the ramps ms_silverbark, ms_hollowwood, ms_blackbear, ms_drakegreen, ms_dullwater; the dark text pair on ms_silverbark; the bear's head in three views, the cub's nose, the drake, the grooved trunk and the rings.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hollow-tree-bear'
FRAMES, SPEED = 48, 200
META = {"title": "Bear in the Hollow Tree", "category": "nature",
        "description": "High in an enormous hollow cypress in the flooded Delta woods, a black bear watches the rain and a passing wood duck. Her tiny cub wants to see the duck too, so a chin comes down and tucks it back in. A moment later, up comes the nose on her other side. "
                       "#mississippi #blackbear #pixelart"}
# the text pair, dark on silver bark
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'ms_cypress': pk.make_ramp(['#1C1A28', '#3C3642', '#66605E', '#96907E', '#C4BEA2', '#EEEACE']),
    'ms_silverbark': pk.make_ramp(['#1E1B2A', '#45414C', '#716C6E', '#9F9C97', '#C9C8BE', '#F0EEE0']),
    'ms_hollowwood': pk.make_ramp(['#20151C', '#3E2A2A', '#684839', '#A07654', '#CEAC82', '#F2E0BA']),
    'ms_blackbear': pk.make_ramp(['#0A0B16', '#161A2A', '#2C3548', '#54647A', '#8E9FAE', '#D2DEE0']),
    'ms_drakegreen': pk.make_ramp(['#08202A', '#0E4440', '#1C7058', '#4AA67C', '#9AD6A8', '#E6F6DC']),
    'ms_dullwater': pk.make_ramp(['#201C24', '#40372F', '#6C5E4E', '#938A7A', '#B9BBAC', '#E4E8DA']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_redearth': pk.make_ramp(['#301030', '#642430', '#9C4030', '#CC6C40', '#EAA470', '#FCDCB0']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ms_cardinal': pk.make_ramp(['#2E0A1E', '#6C1222', '#B41E26', '#E23E2C', '#F88058', '#FFD0A8']),
})
# drawn in quarter steps
FINE = ('ms_rainlight', 'ms_silverbark', 'ms_dullwater',)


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


# ---- the plan of each version
# left, right: the tree's two outlines as (row, column); foot: row of the water at the trunk's middle and at its sides; hole: column and row of the lip's left end; far: row where the flooded woods meet the water
PLAN = {
    True: dict(left=[(0, 14), (12, 13.4), (24, 12.6), (34, 11), (42, 8), (48, 4), (52, -1), (56, -5)], right=[(0, 45.6), (12, 46.4), (24, 47.4), (34, 49.4), (42, 52.6), (48, 56.6), (52, 61), (56, 66)],
               foot=(55, 49), hole=(23, 21), far=43, stain=39),
    False: dict(left=[(0, 10.6), (14, 10.2), (28, 9.4), (36, 8), (44, 5), (50, 1), (54, -4), (58, -8)], right=[(0, 53.4), (14, 53.8), (28, 54.8), (36, 56), (44, 59), (50, 62.6), (54, 67), (58, 71)],
                foot=(56, 51), hole=(35, 38), far=46, stain=46),
}
# the grooves between the buttresses: (row, column) points from where each begins to the water, and how deep it is; the first point of a fork lies on another groove
GROOVES = {
    True: [([(27, 20), (36, 19), (45, 15), (56, 9)], 2.6), ([(39, 18.4), (47, 19), (56, 20)], 2.0), ([(33, 30), (42, 29), (50, 30.6), (57, 31)], 2.4), ([(29, 42), (37, 42.6), (46, 47), (56, 53)], 2.6), ([(41, 44), (48, 43), (57, 42)], 1.9),
           ([(0, 21), (9, 20), (17, 18.4), (25, 18)], .9), ([(0, 41), (8, 42), (16, 42.6)], .8)],
    False: [([(29, 17), (38, 16), (47, 12), (58, 5)], 2.6), ([(41, 15), (49, 16.4), (58, 18)], 1.9), ([(33, 27), (43, 26), (51, 27.4), (59, 28)], 2.3), ([(40, 46.6), (48, 49), (58, 54)], 2.5), ([(45, 47.6), (52, 44), (59, 42)], 1.8)],
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def edge(pts):
    """A soft curve through (row, column) points, as one column for every row."""
    r, c = zip(*pts)
    e = np.interp(np.arange(-3, N + 3), r, c)
    return np.convolve(e, np.ones(7) / 7, 'valid')


# ---- the woods in the rain, and the water
# far trees: step of the haze (paler is farther), rows the foot stands below the far shore, then the trunk and its limbs, each from (column, row) to (column, row) with its half width at both ends; a trunk's first row is measured from its foot
TREES = {True: [(5.2, 0, [((11, 0), (10.2, 0), .9, .62)]),
                (4.5, 2, [((4.4, 0), (5.4, 24), 1.9, 1.3), ((5.4, 24), (1.2, 0), 1.1, .7), ((5.6, 25), (8.8, 0), .8, .62), ((3.9, 32), (.4, 24), .75, .62)]),
                (5.2, 0, [((54.6, 0), (51, 0), .9, .6), ((53.4, 22), (55.8, 7), .75, .62)]),
                (4.5, 1, [((61.2, 0), (60.4, 17), 2.1, 1.5), ((60.4, 17), (58, 0), 1.2, .8), ((60.6, 18), (64, 3), 1.0, .7), ((60, 30), (56.4, 20), .75, .62)])],
         False: [(4.5, 0, [((1.8, 0), (3.4, 21), 1.7, 1.1), ((3.4, 21), (.6, 0), 1.0, .7), ((3.5, 22), (7.6, 0), .8, .62), ((2.8, 35), (6, 26), .75, .62)]),
                 (4.5, 0, [((62.2, 0), (61, 19), 1.7, 1.2), ((61, 19), (62.6, 0), 1.1, .7), ((61, 20), (57.8, 4), .7, .62)])]}


def woods(T, art):
    P = PLAN[art]
    T.put(YY < P['far'], 'ms_rainlight', whole(6.0 - .5 * np.clip((YY - 14) / 30, 0, 1), 4))
    T.put(box(0, P['far'] - 5, 63, P['far'] - 1) & (YY > P['far'] - 3 - 3 * vn(XX, 0 * YY, 5, 3)), 'ms_rainlight', 5.6)
    for s, d, parts in TREES[art]:
        f = P['far'] + d
        on = np.zeros((N, N), bool)
        for i, (a, b, r, tip) in enumerate(parts):
            on |= along((a[0], f if i == 0 else a[1]), b, r, tip)
        x, r = parts[0][0][0], parts[0][2]
        on |= (np.abs(XX + .5 - x) <= r + (.6 + 1.2 * r) * np.clip(1 - (f - YY) / 8, 0, 1) ** 2) & (YY > f - 8)    # wider at the water
        on &= YY <= f
        T.put(on, 'ms_rainlight', s)
        T.put(on & ~shifted(on, 1, 0) & shifted(on, -1, 0), 'ms_rainlight', s + .4)


def flood(T, art, p):
    """Level brown water: the dull sky in it far off, darker near, with quiet dashes; each dash stands still for eight poses and then moves on by one pixel."""
    P = PLAN[art]
    w = YY >= P['far']
    T.put(w, 'ms_dullwater', whole(4.3 + 3.2 * np.clip(1 - (YY - P['far']) / 15, 0, 1) ** 1.6, 4))
    for i in range(9):                                                        # level dashes, most of them the pale sky, a darker one here and there
        y = P['far'] + 2 + int((N - P['far'] - 3) * (i + .7 * _hash(i, 1, 5)) / 9)
        n = 5 + int(_hash(i, 2, 5) * 8)
        x = int(_hash(i, 3, 5) * 60) + (1 if (p + 5 * i) % 32 < 16 else 0)
        T.lift(box(x, y, x + n, y) & w, .75 if i % 4 else -.75)
    for i, (_, d, parts) in enumerate(TREES[art]):                            # the far trunks again, broken, in the water under them
        x, wide = parts[0][0][0], parts[0][2]
        for y in range(P['far'] + d + 1, P['far'] + d + 6, 2):
            T.lift(box(round(x - wide) + i % 2, y, round(x + wide) + (y + i) % 3 - 1, y), -.9)


def foot_row(art):
    """The row at which each column of the tree goes into the water: it stands round, its near side lower, each buttress with its own bulge."""
    P = PLAN[art]
    a, b = P['foot']
    t = (XX[0] - 31) / 34
    row = a - (a - b) * t ** 2
    for pts, deep in GROOVES[art]:
        if pts[-1][0] > 54:
            row = row - .55 * deep * np.exp(-((XX[0] - pts[-1][1]) / 1.7) ** 2)
    return np.round(row)


def tree(T, art):
    P = PLAN[art]
    L, R = edge(P['left'])[:, None], edge(P['right'])[:, None]
    foot = foot_row(art)[None, :]
    on = (XX + .5 >= L) & (XX + .5 <= R) & (YY < foot)
    t = np.clip((XX + .5 - L) / (R - L), 0, 1)
    low = np.clip((YY - 28) / 24, 0, 1)
    if art:
        round_ = 1.3 * np.clip(1 - t / .13, 0, 1) + 3.0 * np.clip((t - .62) / .38, 0, 1) ** 1.5
    else:                                                                     # an even tone behind the clock, the tree's roundness only beside it
        round_ = 1.3 * np.clip((15 - XX) / 5, 0, 1) + 2.4 * np.clip((XX - 47) / 8, 0, 1) ** 1.3 + low * 1.4 * np.clip((t - .55) / .45, 0, 1)
    step = (5.7 if art else 5.9) - round_ - 1.5 * low
    rough = 1.0 if art else np.maximum(np.clip((YY - 25) / 5, .16, 1), .8 * np.clip((np.abs(XX - 31) - 15) / 3, 0, 1))
    step = step + rough * (1.5 * (vn(XX, YY / 6, 1.35, 8) - .5) + .9 * (vn(XX, YY / 3, 2.6, 2) - .5))
    for pts, deep in GROOVES[art]:
        r0 = pts[0][0]
        c = np.interp(YY[:, 0], *zip(*pts))[:, None]
        far = np.clip((YY - r0 + 1) / 7, 0, 1) * (YY >= r0) * deep
        if pts[-1][0] < 40:
            far = far * np.clip((pts[-1][0] - YY) / 5, 0, 1)
        d = XX + .5 - c
        wide = .8 + 1.1 * np.clip((YY - 34) / 20, 0, 1)
        step = step - far * np.exp(-(d / wide) ** 2) - .35 * far * np.exp(-((d + 2.6) / 2.2) ** 2) + .38 * far * np.exp(-((d - 3.1) / 1.6) ** 2)
    step = step - .5 * (YY > P['stain'] + 1.5 * np.abs(t - .5)) * rough                       # wet and dark up to the line of an earlier, higher flood
    T.put(on, 'ms_silverbark', whole(np.clip(step, .8, 8), 4))
    T.put(on & (YY > P['stain'] + 1 + 1.5 * np.abs(t - .5)) & (vn(XX, YY, 3, 6) > .42), 'ms_cypress', whole(np.clip(step, .8, 8), 2))
    # the broken reflection: the tree upside down, its edges and its light cut into level dashes
    back = np.clip(2 * foot - 1 - YY, 0, N - 1).astype(int)
    lit = np.take_along_axis(np.where(on, step, 0), back, 0)
    ragged = np.array([0, 2, -1, 3, 1, -2, 2, 4, -1, 2, 0, 1])[YY.astype(int) % 12]
    deep = (YY >= foot) & (XX > L[back, 0] + ragged) & (XX < R[back, 0] - np.roll(ragged, 5, 0))
    T.put(deep, 'ms_dullwater', whole(np.clip(2.0 + .4 * lit, 2.3, 3.6), 2))
    T.lift(deep & (YY % 3 == 1) & (vn(XX, YY * 9, 7, 12) > .5), 1.2)
    T.put(deep & (YY % 2 == 0) & (vn(XX, YY * 9, 3.4, 21) > .52) & (lit > 3.4), 'ms_silverbark', whole(np.clip(.8 * lit, 3, 4.5), 2))


LIMBS = {True: [((9.6, 9.6), (9.2, 3.4), 1.0, .7, 5.0), ((15, 14.4), (3, 6), 2.4, 1.3, 5.2), ((46, 20), (50, 18.4), 1.7, 1.3, 3.0)], False: [((11, 19), (3, 12.6), 2.1, 1.2, 5.0), ((54, 27), (58, 25.4), 1.6, 1.2, 3.0)]}


def limbs(T, art):
    """Broken limbs: short, thick at the tree, their ends torn."""
    for a, b, r, e, s in LIMBS[art]:
        on = along(a, b, r, e)
        T.put(on, 'ms_silverbark', s)
        T.put(on & ~shifted(on, 0, 1), 'ms_silverbark', s + 1.4)
        T.put(on & ~shifted(on, 0, -1), 'ms_silverbark', s - 1.6)
        T.dot(b[0] + (1 if b[0] > 32 else -1.6), b[1] - 1.8, 'ms_silverbark', s)


def knees(T, art):
    """Cypress knees: a few blunt cones of unlike height, dark at the water."""
    for x, foot, high, half in KNEES[art]:
        on = (np.abs(XX + .5 - x - .06 * (foot - YY)) <= .7 + (half - .7) * np.clip((YY - foot + high) / high, 0, 1) ** .8) & (YY > foot - high) & (YY <= foot)
        T.put(on, 'ms_silverbark', whole(4.6 - 1.6 * np.clip((YY - foot + 4) / 4, 0, 1), 2))
        T.put(on & ~shifted(on, -1, 0), 'ms_silverbark', 2.6)
        T.put(on & ~shifted(on, 0, 1), 'ms_silverbark', 5.8)
        T.lift(box(x - half, foot + 1, x + half, foot + 1), -1.0)


KNEES = {True: [(3.4, 53, 6, 1.6), (59.6, 57, 4, 1.4), (62.4, 55, 8, 1.8)], False: [(1.6, 57, 5, 1.5), (62, 58, 4, 1.5)]}

# the hole a broken limb left, a tall leaning tear: '#' the hollow
HOLE = ['...........#....',
        '..........##....',
        '.........###....',
        '.........###....',
        '........####....',
        '......#######...',
        '....#########...',
        '...###########..',
        '...############.',
        '..#############.',
        '.##############.',
        '.###############',
        '.###############',
        '################',
        '################',
        '.###############',
        '...###########..']


def hole(T, art):
    """The hollow: its edge a shade darker than the bark around it, its worn lower edge pale."""
    x, y = PLAN[art]['hole']
    rows = HOLE if art else HOLE[2:]                                          # two rows less, to stay clear of the date
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c == '#':
                on[y + 2 - len(rows) + j, x + i] = True
    T.lift((shifted(on, -1, 0) | shifted(on, 0, -1) | shifted(on, -1, -1)) & ~on, -1.4)
    T.put(on, 'ms_hollowwood', whole(1.0 + 1.3 * np.clip((YY - y + 12) / 11, 0, 1) + .5 * (vn(XX, YY / 4, 1.6, 3) > .6), 2))
    T.put(on & ~shifted(on, 1, 0), 'ms_hollowwood', .5)
    low = shifted(on, 0, 1) & ~on & (YY > y - 1)
    T.put(low, 'ms_silverbark', whole(7.6 - .22 * np.abs(XX - x - 7), 2))
    T.put(shifted(low, 0, 1) & ~low, 'ms_silverbark', whole(6.2 - .2 * np.abs(XX - x - 7), 2))


# ---- the bears. r rim, l lit coat, k coat, M muzzle, m its shade, n nose, e eye, z closed eye
FRONT = ['.rr...rr.',
         'rkkrrrkkr',
         'lkkkkkkkl',
         '.kkkkkkk.',
         '.kekkkek.',
         '.kkkMkkk.',
         '.kkMnMkk.',
         '.kkMMMkk.',
         '..kmmmk..']
SHUT = [r.replace('e', 'z') for r in FRONT]
SIDE = ['....rr.rr.',
        '..rrkkrkkr',
        '.rkkkkkkkl',
        '.kkkkkkkkk',
        '.kkkekkkkk',
        '.kkkkkkkkk',
        'nnMMMkkkkk',
        '.MMMMkkkk.',
        '..mmmkkk..']
CUB = ['.rrk',
       'nMMk',
       '.Mkk',
       '.kkk',
       '.kkk']
CROWN = ['.rrk', '.kkk']                                                      # the cub when only the top of its head shows
PAW = ['rrl',
       'kkk',
       'lkl']
BEAR = dict(r=('ms_blackbear', 6.0), l=('ms_blackbear', 4.2), k=('ms_blackbear', 2.0), M=('ms_hollowwood', 7.0), m=('ms_hollowwood', 5.4), n=('ms_blackbear', .3), e=('ms_hollowwood', 5.4), z=('ms_blackbear', .2))


def den(T, art, p):
    """The two in the hollow. She: where she looks, columns from the hole's left end to her head, rows her chin goes down. The cub: columns, rows above the lip, looking left or right."""
    x, y = PLAN[art]['hole']
    how, at, down = at_pose(SHE, p)
    small = at_pose(CUB_IS, p)
    inside = T.isa('ms_hollowwood')
    B = Tones()
    if small:
        cx, up, right = small
        B.sprite(CUB[:up] if up > 2 else CROWN, x + cx, y + 1, BEAR, right)
    B.step[~inside] = -1
    B.put(box(x + at + 1, y - 4, x + at + 7, y + 1) & inside, 'ms_blackbear', 1.2)
    rows = {'front': FRONT, 'shut': SHUT}.get(how, SIDE)
    B.sprite(rows, x + at - (1 if how == 'left' else 0), y - 2 + down, BEAR, how == 'right')
    lap = B.step >= 0
    for i, n in enumerate(B.names):
        k = lap & (B.name == i)
        if k.any():
            T.put(k, n, B.step)
    for px in (at - 1, at + 7):
        T.sprite(PAW, x + px, y + 3, BEAR)


# ---- the wood duck. G crest, g its sheen, w white, e eye, R bill, c breast, t flank, d back
DRAKE = ['.....GGGG..',
         '...GGwwGeG.',
         '..GGGGwGGRR',
         '..gG.Gwww..',
         'd...dddccc.',
         'dddddddwccc',
         '.dtttttwccc',
         '...tttwccc.']
DUCK = dict(G=('ms_drakegreen', 2.6), g=('ms_drakegreen', 5.0), w=('ms_cloth_white', 9.0), e=('ms_cardinal', 5.0), R=('ms_cardinal', 6.4), c=('ms_redearth', 3.2), t=('ms_hollowwood', 7.4), d=('ms_blackbear', 2.0))


def drake(T, art, p):
    q = (p - DUCK_IN) % BEATS
    x = -11 + int(2.5 * q + .5)
    y = 61
    if x >= N:
        return
    T.put(box(x - 6 - q % 2, y, x - 2, y) | box(x - 9, y + 1, x + 1 - q % 2, y + 1), 'ms_dullwater', 5.4)
    T.put(box(x + 2, y + 1, x + 8, y + 1), 'ms_dullwater', 1.6)
    T.sprite(DRAKE, x, y, DUCK)


# ---- the rain. Rings: column, row, pose of the drop
RINGS = {True: [(52, 59, 1), (46, 61, 4), (6, 58, 7), (57, 50, 8), (15, 61, 11), (5, 49, 12), (9, 60, 14), (27, 59, 16), (7, 57, 18), (37, 60, 19), (18, 61, 22), (44, 59, 25), (56, 53, 27), (30, 61, 30)],
         False: [(51, 61, 1), (45, 60, 4), (7, 60, 7), (59, 54, 8), (15, 61, 11), (5, 54, 12), (8, 61, 14), (27, 60, 16), (6, 58, 18), (37, 61, 19), (18, 60, 22), (44, 61, 25), (57, 56, 27), (30, 60, 30)]}


# a drop's ring as it widens: thin, flat, open
WIDE = [['#'],
        ['.##.', '#..#', '.##.'],
        ['..####.', '#.....#', '.####..'],
        ['..######..', '#........#', '..........', '.#####.##.'],
        ['...####.....', '...........#', '#...........', '.....#####..']]


def rain(T, art, p):
    water = T.isa('ms_dullwater') | ((YY >= foot_row(art)) & (np.abs(XX - 31) < 25))
    for x, y, p0 in RINGS[art]:
        q = (p - p0) % BEATS
        if q < 5:
            on = np.zeros((N, N), bool)
            for j, r in enumerate(WIDE[q]):
                for i, c in enumerate(r):
                    a, b = x - len(r) // 2 + i, y - len(WIDE[q]) // 2 + j
                    if c == '#' and 0 <= a < N and 0 <= b < N:
                        on[b, a] = True
            T.put(on & water, 'ms_dullwater', (9, 8.4, 7.8, 7.0, 6.2)[q])


def strokes(T, art, p):
    """The drops on their way down: single short strokes. On the face none falls before the clock."""
    free = (art | (YY >= 28) | (XX < 10) | (XX > 54)) & ~T.isa('ms_hollowwood', 'ms_blackbear')
    for x, y, p0 in RINGS[art]:
        q = (p0 - p) % BEATS
        if 0 < q < 4:
            T.lift(box(x, y - 9 * q, x, y - 9 * q + 2) & free, 1.6)
    for i in range(12):
        q = (p - int(32 * _hash(i, 5, 9))) % BEATS
        if q < 6 and (i < 7 or 6 < p < 22):
            x = [2, 60, 6, 55, 9, 63, 58, 4, 53, 61, 0, 8][i]
            T.lift(box(x, 8 * q - 2 + i % 5, x, 8 * q + i % 5) & free & T.isa('ms_rainlight'), 1.6)


# ---- the tale, by pose
DUCK_IN = 26
SHE = {0: ('left', 6, 0), 6: ('front', 6, 0), 9: ('left', 5, 1), 10: ('left', 4, 3), 13: ('front', 3, 0), 15: ('right', 2, 0), 23: ('front', 2, 0), 24: ('right', 2, 1), 25: ('shut', 2, 0), 28: ('front', 4, 0), 29: ('left', 6, 0)}
CUB_IS = {0: (1, 4, False), 9: (1, 2, False), 10: None, 16: (12, 2, True), 17: (12, 3, True), 20: (12, 4, True), 26: (12, 3, True), 27: None, 30: (1, 2, False), 31: (1, 3, False)}


def scene(p, art):
    p %= BEATS
    T = Tones()
    woods(T, art)
    flood(T, art, p)
    limbs(T, art)
    tree(T, art)
    knees(T, art)
    hole(T, art)
    den(T, art, p)
    rain(T, art, p)
    strokes(T, art, p)
    drake(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hollow tree bear')


if __name__ == '__main__':
    bark = {'silver bark': [(0, pk.shade('ms_silverbark', 5.9)), (27, pk.shade('ms_silverbark', 5.9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=bark)
    pk.finish(problems, code)
