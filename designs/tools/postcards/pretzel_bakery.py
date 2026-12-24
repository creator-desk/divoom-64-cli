"""pretzel-bakery: three bakers at a long floury table before sunrise, twisting soft pretzels, with a brick oven glowing at one side and snow falling past a frosted window; Pennsylvania, on a 64x64 LED panel.

The picture. A warm plaster room, still dark under the ceiling. At the left edge the round mouth of a brick oven, its embers low; at the right a tall window with frost grown in from its corners and a blue street under snow. A pale maple table fills the lower half.
Behind it stand a white-haired man, a young apprentice and a white-haired woman with a bun, in small white caps, rolled sleeves and denim aprons. In front lies one steel tray on the blade of a long wooden peel, with three golden pretzels and coarse salt.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). The two old bakers swing their ropes up, over and down in one go, she a pose behind him. The apprentice watches, lifts a rope, flings it, and drops a hopeless knot on the table. The other two look at it, then at each other.
The man lifts his hand high and salts it like the best thing he ever saw. The tray of warm ones is shared out, and the first one taken is this morning's other knot. They eat while the raw three go on the tray and into the oven.

How the loop closes. There are always three pretzels on the tray or three empty places: the raw left one, the knot and the raw right one take the places of the three that were eaten, go into the oven past the panel's edge, and come out golden and salted in the same order. New dough comes up from under the table and is rolled to ropes meanwhile,
so the tray that ends the loop is the tray that begins it, and the knot on it is the one the apprentice will make.

The face. The bakers stand 16 to 20 rows lower than in the art and smaller, the window is a narrow strip outside the date, and nothing changes at x 10-54 above row 28: clock and date stand on plain shaded plaster with the light text pair.

Facts, from written sources (the Wikipedia articles on the pretzel and on the baker's peel, and pages on the first pretzel bakery at Lititz): immigrants from southern Germany and Switzerland brought the pretzel to Pennsylvania in the 1700s; a long strip of dough is twisted back on itself; an alkaline dip gives the brown skin, and coarse
salt is the usual topping; until the machines of the 1930s all were twisted by hand; bakers laid them on a hearth of stone or brick with long wooden peels, whose handles run from a hand's width to more than 1.5 m and whose blades reach a metre square.

Where it departs from them. The people are about 55 px a metre in the art, cut off by the table, and 40 in the face. A pretzel is 13 px across there, 24 cm, about half as large again as a soft pretzel sold by hand, so that its strands show. The tray is 78 cm long and its rim square. The bake takes two poses instead of a quarter of an hour, the dip is left out,
and nobody waits for the dough to rise. The pretzels lie with one hole over two, seen from the side of their loops, because raw dough with two holes over one is a skull at this size. The bakery is invented.

Who touches what. The tray moves only on its peel, by the pole; pretzels are taken by hand only when the tray has been out of the oven since before the loop's beginning. An arm has one length in every pose (`ARM`): to reach the tray or the pole a baker
drops that shoulder and the apron's bib hangs with it (`BOW`).

New here for the series: the ramps pa_ovenwall, pa_floury, pa_blueglass and pa_frost; the helpers `oven`, `window`, `table`, `pretzel` with `_lean` and `_lit`, `tray`, `peel`, `head`, `bow`, `torso`, `arm`, `tidy`, `held`, `rope`, `ball`, `bite`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pretzel-bakery'
FRAMES, SPEED = 48, 200
META = {"title": "Pretzel Twist", "category": "creative",
        "description": "Before sunrise in a Pennsylvania bakery, two old hands twist pretzels in one swing, the apprentice ties a hopeless knot, and that is the one they eat first. "
                       "#pretzel #baking #pixelart"}
# the series' text pairs: light for dusk, blue hour, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener
    'pa_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_fire': pk.make_ramp(['#38122C', '#8A2428', '#DC4C28', '#FA9032', '#FFD060', '#FFF6C4']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'pa_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'pa_pretzel': pk.make_ramp(['#2E1424', '#60281E', '#98481E', '#C87630', '#EAB06A', '#FEE4B4']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    # ---- new here
    # the back wall: warm clay plaster in lamplight, plum in the shade under the ceiling
    'pa_ovenwall': pk.make_ramp(['#2A1A32', '#48293A', '#744240', '#A86C4C', '#D49E6C', '#F2D2A0']),
    # a long maple table white with flour
    'pa_floury': pk.make_ramp(['#3C2A38', '#6E5048', '#9C785E', '#C2A080', '#DCC4A4', '#F4E8D0']),
    # the street before sunrise through the pane, and the frost on it
    'pa_blueglass': pk.make_ramp(['#0E1B46', '#1D3570', '#34589A', '#6A90BE', '#A8C4D8', '#E8EFE8']),
    'pa_frost': pk.make_ramp(['#27488A', '#4A72AC', '#7A9EC8', '#A8C4DA', '#D0E0E8', '#F4F8F4']),
})
FINE = ('pa_ovenwall', 'pa_frost', 'pa_blueglass', 'pa_fire')          # quarter steps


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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))




# ---- heads: c, C, a the cap; h, H hair; s, l, S skin, lit and shaded; e eye; b brow; n the one pixel of nose; m mouth; d a lowered eyelid
FRONT = {True: ['....cccC....',
                '..cccccccC..',
                '.ccccccccCC.',
                '.aaaaaaaaaa.',
                '.hsssllsssh.',
                '.hsbbllbbsh.',
                'SssesllsessS',
                'SsssslnssssS',
                '.ssssllssss.',
                '.ssssllsssS.',
                '.SssssssssS.',
                '..SssssssS..',
                '...SSssSS...'],
         False: ['..cccC...',
                 '.cccccCC.',
                 '.aaaaaaa.',
                 '.hsslssh.',
                 'SseslsesS',
                 'SssslnssS',
                 '.ssslsss.',
                 '.SssssssS',
                 '..SssSS..']}
SIDE = {True: ['...ccccc.....',
               '..cccccccC...',
               '.ccccccccCC..',
               '.aaaaaaaaaa..',
               '.hhhssssll...',
               '.hhhsssbbl...',
               '..hSssssesl..',
               '..hSssssslln.',
               '..hsssssssl..',
               '...sssssssl..',
               '...sssssssl..',
               '...Ssssssss..',
               '....Sssssl...'],
        False: ['..cccC...',
                '.cccccCC.',
                '.aaaaaaa.',
                '.hhssssl.',
                '.hSssesl.',
                '..hssssln',
                '..hssssl.',
                '...sssss.',
                '...Ssss..']}
# where the mouth goes, by its mood: (column, row)
MOUTH = {(True, 'front'): {'flat': [(5, 10), (6, 10)], 'glad': [(4, 9), (5, 10), (6, 10), (7, 9)], 'worry': [(5, 10), (6, 10), (4, 10), (7, 11)], 'chew': [(5, 10)]},
         (False, 'front'): {'flat': [(4, 7)], 'glad': [(3, 6), (4, 7), (5, 6)], 'worry': [(4, 7), (3, 7)], 'chew': [(4, 7)]},
         (True, 'side'): {'flat': [(9, 10), (8, 10)], 'glad': [(9, 10), (8, 9)], 'worry': [(9, 10), (8, 11)], 'chew': [(9, 10)]},
         (False, 'side'): {'flat': [(7, 7), (6, 7)], 'glad': [(7, 7), (6, 6)], 'worry': [(7, 7), (6, 8)], 'chew': [(7, 7)]}}


def skin(v):
    return dict(s=('pa_skin', v), l=('pa_skin', v + 0.7), S=('pa_skin', v - 0.9), n=('pa_skin', v + 1.2), m=('pa_skin', v - 2.0), d=('pa_skin', v - 2.8), e=('pa_hair', 0.0))


INK = {'man': dict(skin(7.2), c=('pa_cloth_white', 4.8), C=('pa_cloth_white', 4.0), a=('pa_cloth_white', 4.5), h=('pa_hair', 8.6), b=('pa_hair', 8.4)),
       'boy': dict(skin(5.2), c=('pa_cloth_white', 4.8), C=('pa_cloth_white', 4.0), a=('pa_cloth_white', 4.4), h=('pa_hair', 3.0), b=('pa_skin', 4.4), j=('pa_hair', 4.2)),
       'woman': dict(skin(3.0), c=('pa_cloth_white', 4.8), C=('pa_cloth_white', 4.0), a=('pa_cloth_white', 4.5), h=('pa_hair', 8.4), b=('pa_hair', 7.4))}
INK['woman'].update(d=('pa_skin', 0.6), e=('pa_hair', 0.0), m=('pa_skin', 1.2), n=('pa_skin', 4.4), l=('pa_skin', 3.8), S=('pa_skin', 2.3))


def head(T, art, who, x, y, turn=0, mood='flat', eyes='open'):
    """One head: x its middle, y the row of its cap's top. turn: -1 to the left, 0 to us, 1 to the right."""
    kind = 'side' if turn else 'front'
    rows = [list(r) for r in (SIDE if turn else FRONT)[art]]
    if eyes == 'low':                                     # looking down: the eye a row lower, lids over it
        for j in range(len(rows) - 1, 0, -1):
            for i, ch in enumerate(rows[j]):
                if ch == 'e':
                    rows[j][i] = 'd'
                    if art:
                        rows[j][i + (1 if i < 5 else -1)] = 'd'
    if eyes == 'shut':
        rows = [['d' if ch == 'e' else ch for ch in r] for r in rows]
    if eyes in ('left', 'right') and not turn:
        j = next(j for j, r in enumerate(rows) if 'e' in r)
        at = [i for i, ch in enumerate(rows[j]) if ch == 'e']
        for i in at:
            rows[j][i] = 's'
        for i in at:
            rows[j][i + (1 if eyes == 'right' else -1)] = 'e'
    for i, j in MOUTH[art, kind][mood]:
        rows[j][i] = 'm'
    if who == 'boy' and not turn and not art:              # so near the eyes at this size black hair is a frown
        rows = [['S' if ch == 'h' else ch for ch in r] for r in rows]
    if who == 'boy' and turn:                             # no black hair on the eye's row: it would be a second eye
        for r in rows:
            if 'e' in r or 'd' in r:
                r[:] = ['.' if ch == 'h' else ch for ch in r]
        for r in rows[(7 if art else 5):]:
            r[:] = ['j' if ch == 'h' else ch for ch in r]
    rows = [''.join(r) for r in rows]
    w = len(rows[0])
    x0 = x - (w // 2 if turn >= 0 else w - 1 - w // 2)
    if who == 'woman':                                    # her bun shows behind
        k = (5 if art else 3)
        for i, j in (((-1, k), (0, k), (-1, k + 1), (0, k + 1), (1, k + 1), (0, k + 2), (-1, k + 2)) if art else ((0, k), (0, k + 1), (0, k + 2), (1, k + 2))):
            if turn:
                T.dot(x0 + i if turn > 0 else x0 + w - 1 - i, y + j, 'pa_hair', 8.4 if j == k else 7.8)
    T.sprite(rows, x0, y + len(rows) - 1, INK[who], flip=turn < 0)
    if who == 'boy':                                      # curls under the cap
        a, b = (4, 5) if art else (3, 3)
        for i, j in (((0, 4), (0, 5), (11, 4), (11, 5), (2, 4), (9, 4)) if art else ((0, 3), (8, 3))):
            if not turn:
                T.dot(x0 + i, y + j, 'pa_hair', (2.4 if (i + j) % 2 else 3.6) if art else 4.0)
        if turn:
            for i, j in (((0, 4), (0, 5), (4, 4)) if art else ((0, 3), (1, 3))):
                T.dot(x0 + i if turn > 0 else x0 + w - 1 - i, y + j, 'pa_hair', 3.6 if (i + j) % 2 else 2.4)


# ---- the room. middle: the three bakers' columns; cap: the rows their caps begin on; board: the table's back edge; work: the row dough lies on; front: the tray's last row; pitch: from pretzel to pretzel on the tray
PLAN = {True: dict(man=18, boy=37, woman=55, cap=dict(man=8, boy=12, woman=8), neck=dict(man=21, boy=25, woman=21), wide=9, board=37, work=47, front=59, tray=12, pitch=14, k=1.0),
        False: dict(man=20, boy=35, woman=50, cap=dict(man=28, boy=31, woman=28), neck=dict(man=37, boy=40, woman=37), wide=7, board=46, work=53, front=62, tray=11, pitch=12, k=0.78)}
WHO = ('man', 'boy', 'woman')


def wall(T, art):
    if art:
        v = np.interp(YY, [0, 12, 26, 37], [1.7, 2.4, 3.2, 3.8])
    else:
        v = np.interp(YY, [0, 14, 26, 32, 46], [2.0, 2.6, 3.4, 4.4, 5.0])
    near = np.clip(1 - np.hypot(XX - 4, (YY - (36 if art else 40)) * 0.9) / 24, 0, 1)
    v = v + near * (1.2 if art else np.clip((YY - 24) / 8, 0, 1) * 1.4)
    T.put(np.ones((N, N), bool), 'pa_ovenwall', whole(v, 4))


def window(T, art, p):
    """A wide pane onto the street: snow on the roofs and the ground, frost grown in from the corners."""
    x0, x1, y0, y1 = (28, 63, 0, 24) if art else (56, 63, 3, 42)
    T.put(box(x0 - 1, y0, x1, y1 + 1), 'pa_timber', 4.4)
    T.put(box(x0 - 1, y1 + 1, x1, y1 + 1), 'pa_timber', 6.4)
    pane = box(x0, y0 + (0 if art else 1), x1, y1)
    T.put(pane, 'pa_blueglass', whole(np.interp(YY, [y0, y1], [1.0, 2.6]), 4))
    # the street: roofs under snow, dark walls, the white ground
    if art:
        T.put(poly([(24, 15), (31, 6), (38, 15)]) & pane, 'pa_frost', 1.3)
        T.put(box(26, 15, 36, 19) & pane, 'pa_blueglass', 1.2)
        T.put(poly([(38, 17), (41, 13), (55, 13), (59, 17)]) & pane, 'pa_frost', 1.2)
        T.put(box(39, 17, 57, 19) & pane, 'pa_blueglass', 0.8)
        T.put(box(28, 20, 63, 24) & pane, 'pa_frost', 1.3)
        T.put(box(28, 20, 63, 20) & pane, 'pa_frost', 1.7)
    else:
        T.put(poly([(55, 27), (60, 21), (66, 21), (66, 27)]) & pane, 'pa_frost', 1.3)
        T.put(box(57, 27, 63, 33) & pane, 'pa_blueglass', 1.0)
        T.put(box(56, 34, 63, 42) & pane, 'pa_frost', 2.6)
    # frost: ferns from the edges
    ex = np.minimum(XX - x0, 99) if not art else np.minimum(XX - x0, x1 - XX)
    if not art:
        ex = np.minimum(XX - x0 + 1, 9)
    edge = np.minimum(ex, np.minimum((YY - y0) * (1.0 if art else 0.45), (y1 - YY) * (0.9 if art else 0.5)))
    rag = vn(XX + 5, YY, 2.4, 3) * 2.6 + vn(XX, YY, 6.0, 5) * 3.0
    ice = pane & (edge < rag - (1.2 if art else 1.6))
    T.put(ice, 'pa_frost', whole(1.1 + 2.0 * vn(XX * 1.3, YY, 1.7, 9) - 0.35 * np.clip(edge, 0, 6), 2))
    if art:                                               # one bar, off the middle
        T.put(box(49, 0, 49, y1), 'pa_timber', 4.8)


FLAKES = {True: [(31, 3), (36, 11), (40, 6), (44, 15), (46, 2), (52, 8), (57, 13), (60, 5)], False: [(59, 8), (62, 19), (58, 31)]}


def snowfall(T, art, p):
    """A few flakes that sink a row a pose and a half; after 32 poses each stands where another began."""
    span = 16
    for i, (x, y) in enumerate(FLAKES[art]):
        r = (y + p / 2) % span if art else 5 + (y + p / 2 * (32 / 16)) % 32
        r = int(r) + (2 if art else 0)
        if 0 <= x < N and r < N and T.isa('pa_blueglass', 'pa_frost')[r, x]:
            T.dot(x, r, 'pa_frost', 7.0)


def oven(T, art, glow):
    """A brick oven at the panel's left edge, its mouth turned toward the table; what goes in passes the edge."""
    top, side = (17, 9) if art else (32, 8)
    work = PLAN[art]['board']
    ring = 3 if art else 2
    edge = side + ring
    row = np.floor(YY / 3)
    seam = (YY % 3 == 2) | ((XX + 3 * (row % 2)) % 6 == 5)
    T.put(box(0, 0, edge, work), 'pa_brick', whole(2.5 - 0.7 * (YY < top - 8) + 0.6 * vn(XX // 4, row, 1.0, 4) - 0.7 * seam, 2))
    T.put(box(edge, 0, edge, work), 'pa_brick', 1.6)
    # the arch of set bricks round the mouth
    mid = top + 8
    out = np.hypot((XX + 3) / (side + 5.0), (YY - mid) / 11.0)
    inn = np.hypot((XX + 3) / (side + 2.0), (YY - mid) / 8.0)
    rim = ((YY <= mid) & (out <= 1)) | ((YY > mid) & (XX <= edge - 1) & (YY <= work))
    ang = np.arctan2(mid - YY, XX + 3)
    T.put(rim, 'pa_brick', whole(np.where(YY <= mid, 4.8 - 1.2 * (np.floor(ang * 6.5) % 2 == 0), 4.8 - 1.2 * (np.floor((YY - mid) / 3) % 2 == 0)), 2))
    wall_ = ((YY <= mid) & (inn <= 1)) | ((YY > mid) & (XX <= side - 1) & (YY < work))
    floor = (YY >= work) & (XX <= side - 1 - (YY - work) * 0.2)
    # inside: a dark vault, the heat low at the back, embers in a ragged line
    T.put(wall_, 'pa_fire', whole(np.interp(YY, [top, mid, work - 5, work], [0.8, 1.7, 3.4, 4.4]) + glow - 0.10 * np.clip(XX, 0, 12), 4))
    lump = 3.0 * vn(XX, 0 * YY, 2.2, 31) + (2.2 if art else 1.2)
    T.put(wall_ & (YY > work - lump), 'pa_fire', whole(5.2 + glow + 1.6 * (vn(XX, YY, 1.6, 7) - 0.4), 4))
    # its floor of tiles, lit by the embers, runs out to the lip where the table begins
    T.put(floor, 'pa_brick', whole(np.interp(YY, [work, 63], [3.8, 2.2]) + 0.6 * glow - 0.8 * ((YY - work) % 6 == 5), 2))
    lip = (YY >= work) & ~floor & (XX <= side + 1 - (YY - work) * 0.2)
    T.put(lip, 'pa_steel', 5.0)
    return floor | wall_ | lip


def table(T, art, hole):
    P = PLAN[art]
    b = P['board']
    on = (YY >= b) & ~hole
    v = 3.3 + 0.5 * (vn(XX, YY * 2.2, 9.0, 12) - 0.5) + 0.9 * np.clip(vn(XX, YY * 1.8, 5.0, 21) - 0.62, 0, 1) * 3
    v = v - 0.55 * np.clip((YY - P['work']) / 12, 0, 1)
    # flour, thickest where they work
    dust = sum(np.clip(1.15 - np.hypot((XX - P[who]) / (11.0 * P['k']), (YY - P['work'] + 2) / (5.5 * P['k'])), 0, 1) for who in WHO)
    v = v + 1.5 * np.clip(dust, 0, 1) * (0.35 + 0.9 * vn(XX, YY * 1.7, 2.6, 40))
    T.put(on, 'pa_floury', whole(v, 2))
    for r in ((b + 9, b + 18) if art else (b + 8,)):     # the joints between its boards
        T.lift(on & (YY == r), -0.6)
    T.put(on & (YY == b), 'pa_floury', 5.6)
    T.put(on & (YY == 63), 'pa_floury', 3.6)


# ---- pretzels, seen from above at a slant from behind the loops, so that one hole lies over two: with two over one a raw pretzel is a skull. l lit, m plain, d shaded
ROUND = {True: ['...mmmmmm....',
                '..mmmmmmmmm..',
                '.mmmm...mmmm.',
                'mmm.mm.mm.mmm',
                'mm...mmm...mm',
                'mm....m....mm',
                'mmm..mmm..mmm',
                '.mmmmmmmmmmm.',
                '...mmm.mmm...'],
         False: ['...mmmm....',
                 '..mmmmmmm..',
                 '.mmm...mmm.',
                 'mm.mm.mm.mm',
                 'mm..mmm..mm',
                 'mm..mmm..mm',
                 '.mmmmmmmmm.',
                 '..mmm.mmm..']}
KNOT = {True: ['.ll..........',
               'lmml..llll...',
               '.dmmllmmmmml.',
               '...mmmmd..mml',
               '.lmmmmm...dmm',
               'lmmd.mmml.lmd',
               'mm..lmmmmmmd.',
               'mmmmmmddd....',
               '.dddd........'],
        False: ['.ll........',
                '.dml..lll..',
                '..dmlmmmml.',
                '..lmmmd.mml',
                '.lmmmm...mm',
                'lmd.mmml.md',
                'mm.lmmmmmd.',
                '.mmmmddd...']}


def _lean(rows, k):
    """A drawing sheared up and down along its width, its light and shade drawn again."""
    h, w = len(rows), len(rows[0])
    s = [int(round((i - (w - 1) / 2) * k)) for i in range(w)]
    lo, hi = min(s), max(s)
    g = [['.'] * w for _ in range(h + hi - lo)]
    for j in range(h):
        for i in range(w):
            if rows[j][i] != '.':
                g[j + s[i] - lo][i] = rows[j][i]
    return [''.join(r) for r in g if any(ch != '.' for ch in r)]


def _lit(rows):
    """The same drawing lit again from above, for one that lies the other way round."""
    at = lambda i, j: 0 <= j < len(rows) and rows[j][i] != '.'        # noqa: E731
    return [''.join('.' if ch == '.' else 'l' if not at(i, j - 1) else 'd' if not at(i, j + 1) else 'm' for i, ch in enumerate(r)) for j, r in enumerate(rows)]


SHAPES = {art: {'left': _lit(_lean(ROUND[art], -0.22 if art else -0.11)), 'right': _lit(_lean(ROUND[art], 0.18 if art else 0.11)), 'knot': KNOT[art]} for art in (True, False)}
RAW = dict(l=('pa_dough', 6.2), m=('pa_dough', 5.1), d=('pa_dough', 3.6))
GOLD = dict(l=('pa_pretzel', 7.4), m=('pa_pretzel', 5.2), d=('pa_pretzel', 3.2))
SALT = {True: [(3, 1), (8, 1), (0, 4), (12, 3), (4, 7), (8, 6), (6, 2), (10, 6)], False: [(3, 1), (7, 1), (0, 3), (9, 4), (4, 6), (6, 2)]}


def pretzel(T, art, shape, x, foot, ink, salt=False, shade=1.6):
    """One pretzel lying down: x its middle, foot its last row."""
    rows = SHAPES[art][shape]
    w = len(rows[0])
    x0 = int(round(x - (w - 1) / 2))
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            a, b = x0 + i, foot - len(rows) + 1 + j
            if ch != '.' and 0 <= a < N and 0 <= b < N:
                on[b, a] = True
    inside = np.logical_or.accumulate(on, 0) & np.logical_or.accumulate(on[::-1], 0)[::-1] & ~on     # no shade in the holes: dark ones are eyes
    T.lift((shifted(on, 1, 1) | shifted(on, 0, 1)) & ~on & ~inside, -shade)
    T.sprite(rows, x0, foot, ink)
    if salt:
        for i, j in SALT[art]:
            for r in range(j, min(j + 3, len(rows))):
                if rows[r][i] == 'm':
                    T.dot(x0 + i, foot - len(rows) + 1 + r, 'pa_dough', 9.4)
                    break


def tray(T, art, at, load):
    """The one tray: at its left column, load: (shape, baked) from left to right, None for an empty place."""
    P = PLAN[art]
    w, h = 3 * P['pitch'] + 1, (12 if art else 10)
    x1, y0 = at + w - 1, P['front'] - h + 1
    on = box(at, y0, x1, P['front'])
    T.lift(box(at + 1, P['front'] + 1, x1 + 1, P['front'] + 1), -1.4)
    T.put(on, 'pa_steel', 5.4)
    T.put(box(at, y0, x1, y0), 'pa_steel', 6.6)
    T.put(box(at, P['front'], x1, P['front']), 'pa_steel', 4.0)
    T.put(box(at + 1, y0 + 1, x1 - 1, P['front'] - 1), 'pa_paint_cream', 2.95)
    for i, s in enumerate(load):
        if s:
            s, baked = s
            rows = SHAPES[art][s]
            pretzel(T, art, s, at + P['pitch'] * (i + 0.5), P['front'] - 1 - (1 if len(rows) < h - 1 else 0), GOLD if baked else RAW, baked, 1.0)


# ---- the bakers
CLOTH = dict(man=('pa_cloth_red', 4.0), boy=('pa_cloth_yellow', 3.2), woman=('pa_cloth_teal', 3.4))
SHADE = dict(man=7.4, boy=5.2, woman=3.0)                 # skin
REACH = dict(man=6.4, boy=5.2, woman=3.6)                 # their forearms, a little nearer the table's tone, so that a reach is no flash
HANDS = {True: {'grip': ['.ll.', 'llss', 'lssS', '.SS.'], 'flat': ['.lll.', 'lsssl', 'sSsSs'], 'open': ['l.l.l', 'lsssl', '.sss.', '..S..']},
         False: {'grip': ['ll.', 'lsS', '.SS'], 'flat': ['.ll.', 'lsss', 'sSsS'], 'open': ['l.l', 'lss', '.S.']}}


ARM = {True: dict(man=19.5, boy=14.5, woman=19.5), False: dict(man=12.5, boy=10.0, woman=12.5)}       # shoulder to hand, one length in every pose
# how each bends to the tray or the peel at a pose: columns to the side, and rows down of the head, the left and the right shoulder, in the art and in the face
UPRIGHT = (0, 0, 0, 0)
PEEL = ((0, 0, 0, 6), (0, 0, 0, 3))
BOW = {
    'man': {15: ((0, 0, 0, 6), (0, 0, 0, 5)), 17: ((0, 0, 6, 0), (0, 0, 3, 0))},
    'boy': {16: ((0, 0, 0, 6), (0, 0, 0, 2)), 18: ((0, 0, 6, 0), (0, 0, 2, 0))},
    'woman': {14: ((-1, 0, 7, 0), (-3, 1, 5, 0)), 19: ((0, 0, 0, 7), (-1, 0, 0, 4)), 20: ((0, 0, 0, 7), (0, 0, 0, 4)), **{p: PEEL for p in (21, 22, 23, 25, 26, 27, 28, 29)}},
}


def bow(art, who, p):
    return BOW[who].get(p, (UPRIGHT, UPRIGHT))[0 if art else 1]


def torso(T, art, who, bent=UPRIGHT):
    P = PLAN[art]
    x, n, w, b = P[who] + bent[0], P['neck'][who] + bent[1], P['wide'], P['board']
    nl, nr = P['neck'][who] + bent[2], P['neck'][who] + bent[3]          # the shoulders
    name, v = CLOTH[who]
    body = poly([(x - 2, n), (x + 3, n), *([(x + w - 3, n + 2)] if nr > n + 2 else []), (x + w - 1, nr + 1), (x + w + 1, nr + 4), (x + w + 1, b), (x - w, b), (x - w, nl + 4), (x - w + 2, nl + 1), *([(x - w + 4, n + 2)] if nl > n + 2 else [])])
    T.put(body, name, whole(v - 0.9 * (XX > x + w - 3) - 0.6 * (XX < x - w + 2) + 0.7 * (YY <= n + 1), 2))
    T.put(box(x - 1, n - 1, x + 1, n), 'pa_skin', SHADE[who] - 0.7)
    # the apron's bib on two bands
    a = w - (4 if art else 3)
    top = n + (4 if art else 3)
    dl, dr = (max(0, 0.35 * (m - n)) for m in (nl, nr))                     # the bib hangs with the shoulders
    bib = poly([(x - a, top + dl), (x + a + 1, top + dr), (x + a + 2, b), (x - a - 1, b)]) & (YY < b + 1)
    T.put(bib, 'pa_denim', whole(2.6 - 0.6 * (XX > x + a - 2), 2))
    T.put(bib & ~shifted(bib, 0, 1), 'pa_denim', 4.0)
    for u, r in dict(man=((-2, 7), (-1, 7), (2, 10)), boy=((1, 6), (2, 6), (2, 7), (-3, 9)), woman=((-3, 9), (-2, 9), (-2, 10), (1, 12)))[who]:      # flour on it
        if n + r < b:
            T.dot(x + u, n + r, 'pa_denim', 4.6)
    for u, m in ((1 - a, dl), (a - 1, dr)):
        for r in range(n + 1 + int(m / 3), int(round(top + m))):
            T.dot(x + u, r, 'pa_denim', 3.0)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


CAP = (4.0, 2.2)                                          # where the shoulder of the face begins: columns from the middle, rows below the neck


def arm(T, art, who, side, x, y, kind, bent=UPRIGHT):
    """One arm: a sleeve rolled above the elbow, the bare forearm and the whole hand at (x, y)."""
    P = PLAN[art]
    c, n, w = P[who] + bent[0], P['neck'][who] + bent[2 if side < 0 else 3], P['wide']
    name, v = CLOTH[who]
    s = SHADE[who]
    sh = np.array((c + side * (w - 1.5), n + (4.0 if art else 3.2)))
    to = np.array((x, y), float)
    # upper arm and forearm are equal; of the two ways an elbow can bend, down and out
    dx, dy = to - sh
    gap = max(float(np.hypot(dx, dy)), 0.1)
    assert gap <= ARM[art][who] + 0.3, (who, side, 'cannot reach', x, y, round(gap, 1))
    off = np.sqrt(max(0.0, ARM[art][who] ** 2 - gap * gap)) / 2 / gap
    el = max(((sh + to) / 2 + np.array((-dy, dx)) * off * u for u in (-1, 1)), key=lambda e: e[1] + 0.6 * side * e[0])
    r = 1.7 if art else 1.25
    f = REACH[who]
    fore = thick(tuple(el), tuple(to), r, r - 0.3)
    sl = thick(tuple(sh), tuple(el), 2.4 if art else 1.8, 2.1 if art else 1.6)
    parts = [(fore, 'pa_skin', f, 0.6, -0.9), (sl, name, v, 0.9, -1.0)]
    if n - P['neck'][who] - bent[1] > 2:                   # a dropped shoulder: a seam shows where the sleeve begins
        seam = thick(tuple(sh), tuple(el), 3.5 if art else 2.7, 2.2 if art else 1.7) & T.isa(name) & (YY < sh[1] + 5)
        if art:
            T.lift(seam & ~sl, -1.0)
        else:                                             # so small, the shoulder is drawn with the sleeve, over a neighbour's arm
            cap = thick((c + side * CAP[0], P['neck'][who] + bent[1] + CAP[1]), tuple(sh), 1.5, 1.8)
            T.put(cap, name, v)
            T.lift(cap & ~shifted(cap, 0, 1), 0.9)
    for on, what, tone, up, down in parts if to[1] > el[1] else parts[::-1]:      # a raised forearm lies over the sleeve
        T.put(on, what, tone)
        T.lift(on & ~shifted(on, 0, 1), up)
        T.lift(on & ~shifted(on, 0, -1), down)
    if kind is None:                                      # the hand is out of sight
        return
    rows = HANDS[art][kind]
    T.sprite(rows, int(round(x - (len(rows[0]) - 1) / 2)), int(round(y)) + len(rows) // 2, dict(s=('pa_skin', s + 0.2), l=('pa_skin', s + 0.9), S=('pa_skin', s - 0.9)), flip=side > 0)


def tidy(T, before):
    """Where a neighbour's sleeve lies across an arm, the bit of cloth that shows on its far side is taken out: it would float."""
    cloth = {who: T.isa(CLOTH[who][0]) for who in WHO}
    for who in WHO:
        others = np.any([cloth[o] for o in WHO if o != who], axis=0)
        y = PLAN[False]['neck'][who]
        left = cloth[who] & ((YY > y + 3) | (np.abs(XX - PLAN[False][who]) > PLAN[False]['wide']))
        own = cloth[who] & ~left
        while left.any():
            bit = np.zeros((N, N), bool)
            bit[np.unravel_index(np.argmax(left), left.shape)] = True
            while True:
                more = left & np.any([shifted(bit, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0)
                if (more == bit).all():
                    break
                bit = more
            left &= ~bit
            near = np.any([shifted(bit, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0)
            wide = np.any([shifted(bit, i, j) for i in range(-3, 4) for j in range(-3, 4)], axis=0) if bit.sum() > 4 else near
            if bit.sum() <= 16 and (wide & others).any() and not (near & own).any():
                for now, was in zip((T.step, T.name), before):
                    now[bit] = was[bit]


def smooth(pts, n=60):
    """A round curve through points (Catmull and Rom)."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, max(4, n // (len(p) - 3))):
            a, b, c, d = p[i - 1:i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def rope(T, art, pts, on_table):
    """A rope of dough of one thickness along a curve; where it passes over itself the upper strand keeps a shaded edge."""
    q = smooth(pts)
    r = 1.25 if art else 1.0
    d = np.hypot(XX[..., None] - q[:, 0], YY[..., None] - q[:, 1])
    on = d.min(-1) <= r
    if on_table:
        T.lift((shifted(on, 1, 1) | shifted(on, 0, 1)) & ~on, -1.6)
    T.put(on, 'pa_dough', 6.4)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.lift(on & ~shifted(on, 0, -1), -1.6)
    # the strand that comes last lies on top
    half = len(q) * 3 // 5
    top = d[..., half:].min(-1) <= r
    low = d[..., :half - 6].min(-1) <= r
    cross = top & low
    T.lift(shifted(cross, 1, 1) & low & ~top, -2.4)


def held(art, what, x, neck):
    """The rope's course for each stage of the twist, and where the two hands hold it: (points, left hand, right hand)."""
    P = PLAN[art]
    k, w = P['k'] - (0 if art else 0.06 if what == 'twist' else 0.13), P['work']
    a = neck + {21: 8, 25: 8, 37: 6, 40: 6}.get(neck, 0) # the hands' row in the air
    if what == 'curve':
        pts = [(-7.5, w - 4), (-5, w - 1.5), (0, w - 0.5), (5, w - 1.5), (7.5, w - 4)]
        L, R = (-8, w - 5), (8, w - 5)
    elif what == 'hang':
        pts = [(-4.5, a), (-6, a + 6 * k), (0, a + 13 * k), (6, a + 6 * k), (4.5, a)]
        L, R = (-4.5, a - 1), (4.5, a - 1)
    elif what == 'kick':                                  # the loop flung out to one side
        pts = [(-4.5, a - 1), (-1, a + 6 * k), (5, a + 11 * k), (10, a + 8 * k), (8, a + 3 * k), (4.5, a)]
        L, R = (-4.5, a - 1), (4.5, a - 1)
    elif what == 'twist':                                 # and swung back, the strands crossed above it
        pts = [(-4.5, a - 1), (-2, a + 2 * k), (3, a + 6 * k), (4, a + 10 * k), (-1, a + 13 * k), (-7.5, a + 12 * k), (-9, a + 8 * k), (-4, a + 5 * k), (1, a + 1.5 * k), (4.5, a - 1)]
        L, R = (-4.5, a - 1), (4.5, a - 1)
    elif what == 'tangle':
        pts = [(-4.5, a), (-2, a + 5 * k), (5, a + 5 * k), (6, a + 10 * k), (-1, a + 11 * k), (-5, a + 8 * k), (1, a + 2 * k), (4.5, a - 1)]
        L, R = (-4.5, a), (4.5, a - 1)
    return [(x + u * (1 if art else 0.84), v) for u, v in pts], (L[0] * (1 if art else 0.84), L[1]), (R[0] * (1 if art else 0.84), R[1])


def ball(T, art, what, x):
    """Dough on the board before it is a rope: the big piece, a ball, a short roll, a rope in a shallow bend."""
    w = PLAN[art]['work']
    big = {'lump': (3.9, 2.2), 'ball': (3.6, 2.6), 'roll': (5.6, 1.5)}
    if what == 'rope':
        rope(T, art, held(art, 'curve', x, 0)[0], True)
        return
    a, b = big[what]
    k, tall = (1, 1) if art else (0.85, 0.7)
    on = np.abs((XX - x) / (a * k)) ** 3 + np.abs((YY - (w - 2)) / (b * tall)) ** 3 <= 1.0       # squarer than an ellipse, whose lone end pixels make a cross
    T.lift((shifted(on, 1, 1) | shifted(on, 0, 1)) & ~on, -1.6)
    T.put(on, 'pa_dough', 6.4)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.lift(on & ~shifted(on, 0, -1), -1.6)


# the baked ones in a hand, bite by bite
BITES = {(True, 'pretzel'): [['.ll.ll..', 'lm.mm.l.', 'mm.lm.md', '.mlmmmd.', '..ddd...'], ['....ll..', '..mm.l..', 'mmlm.md.', '.mmmmd..', '..dd....'], ['...ll', '.mmmd', '.ddd.'], ['ll', 'md']],
         (True, 'knot'): [['......ll', '.lll.md.', 'lm.mmm..', 'mmlm.mm.', '.ddmmmd.'], ['.....ll.', '..l.md..', '.mmmm...', 'mmm.mm..', '.dddd...'], ['..ll', 'mmmd', '.dd.'], ['ll', 'md']],
         (False, 'pretzel'): [['.l.ll.', 'm.mm.l', 'mm.mmd', '.dddd.'], ['...ll.', '.mm.d.', '.mmd..'], ['.ll', 'mmd'], ['ld']],
         (False, 'knot'): [['....ll', '.ll.m.', 'm.mmm.', 'mmd.d.'], ['...ll', '.mmm.', 'mdd..'], ['.ll', 'mmd'], ['ld']]}


def bite(T, art, kind, n, x, y, flip=False):
    rows = BITES[art, kind][n]
    x0 = int(round(x - (len(rows[0]) - 1) / 2))
    T.sprite(rows, x0, int(round(y)), GOLD, flip)
    if n < 2:
        j = 1 if art else 1
        i = next(i for i, ch in enumerate(rows[j]) if ch in 'lm')
        i = len(rows[0]) - 1 - i if flip else i
        T.dot(x0 + i, int(round(y)) - len(rows) + 1 + j, 'pa_dough', 9.4)


# ---- the story: 32 poses
def act(art, who, p):
    """What one baker does at pose p: (look, left hand, right hand, dough in the hands, bread). Hands are (column from the baker's middle, row, kind)."""
    P = PLAN[art]
    aside, down = bow(art, who, p)[:2]
    b, w, f, n, cap = P['board'], P['work'], P['front'], P['neck'][who] + down, P['cap'][who] + down
    k = 1 if art else 0.8
    x = P[who]
    flat = ((-8 * k, w - 4, 'flat'), (8 * k, w - 4, 'flat'))
    by = lambda slot: P['tray'] + P['pitch'] * (slot + 0.5) - x       # noqa: E731
    on_tray = f - (10 if art else 8)                       # the back edge of what lies there
    pole = (5, f - (9 if art else 8), 'grip')
    look, L, R, dough, bread = dict(turn=0), *flat, None, None

    def hold(what):
        _, l, r = held(art, what, x, n)
        return (l[0], l[1], 'grip'), (r[0], r[1], 'grip'), what

    def eat(side, stage, kind):
        """Bread at the mouth in the hand on `side`, or held at the chest (stage -1)."""
        if stage < 0:
            return (aside + side * 4 * k, n + (6 if art else 4), 'grip'), (aside + side * 4 * k, n + (4 if art else 2), 0, kind)
        y = cap + (14 if art else 9)
        return (aside + side * 3.5 * k, y + 4 * k, 'grip'), (aside + side * 3.5 * k, y + 1 + (0 if stage < 2 else 1 if art else -1), stage, kind)

    t = {'man': 1, 'woman': -1, 'boy': 0}[who]            # toward the middle
    stage = p - {'man': 17, 'woman': 17, 'boy': 18}[who]  # how far the bread is eaten
    kind = 'knot' if who == 'woman' else 'pretzel'
    if t:
        # the swing, hers a pose behind his: up, a breath, twisted, down
        q = (p - (29 if who == 'man' else 30)) % 32
        if q <= 3:
            L, R, dough = hold('twist' if q > 1 else 'hang')
            look = dict(turn=-1 if p == 30 - (who == 'man') else 0, mood='glad' if q > 1 or p in (29, 30) else 'flat')
        elif q == 4:
            L, R = (-6 * k, w - 5 * k, 'grip'), (6 * k, w - 5 * k, 'grip')
            look = dict(turn=0, eyes='low')
        elif p in (2, 3):                                      # he admires his own
            look = dict(turn=0, eyes='low')
        elif p <= 6:
            look = dict(turn=t)
        elif p == 7:
            look = dict(turn=t, mood='worry', eyes='low', dy=1, dx=t)
        elif p in (8, 9):
            look = dict(turn=t)
        elif p <= 14:
            look = dict(turn=t, mood='glad')
        elif p in (15, 16):
            look = dict(turn=0, mood='glad')
        elif 17 <= p <= 21:
            look = dict(turn=0, mood='chew' if p % 4 < 2 else 'glad')
        elif 27 <= p <= 28 or p in (26, 29) and who == 'woman':
            look = dict(turn=-1, mood='glad')
    if who == 'man':
        if p == 10:
            R = (9, n - 12, 'grip') if art else (6, n - 6, 'grip')
        elif 11 <= p <= 13:                               # his hand over the knot
            R = (P['boy'] - x - (1 if p == 12 else 2), P['neck']['boy'] + (5 if art else 3), 'grip')
        elif p == 15:
            R = (by(0), on_tray, 'grip')
        elif 16 <= p <= 20:
            R, bread = eat(1, stage, kind)
        elif p == 21:                                     # his hands go down behind the table for more dough
            look = dict(turn=0, eyes='low')
            L, R = (-6 * k, w - 4, None), (6 * k, w - 4, None)
        elif p == 22:
            L, R = (-6 * k, w - 3, 'grip'), (6 * k, w - 3, 'grip')
        if p == 17:
            L = (by(0) - 3, on_tray, 'flat')
    elif who == 'woman':
        if p == 14:
            L = (by(1) + 4, on_tray, 'grip')
        elif 15 <= p <= 20:
            L, bread = eat(-1, -1 if p == 15 else max(0, stage), kind)
        if p == 19:
            R = (by(2) + 6, on_tray, 'grip')
        elif 20 <= p <= 23 or 25 <= p <= 29:
            R = (pole[0] - 5, *pole[1:]) if p == 20 else pole
    else:
        if p >= 30 or p <= 2:
            L, R, dough = hold('curve')
            look = dict(turn=-1)
        elif p <= 5:
            L, R, dough = hold({3: 'hang', 4: 'kick', 5: 'tangle'}[p])
            look = dict(turn=0, eyes='low') if p == 3 else dict(turn=0, mood='worry')
        elif p == 6:
            L, R = (-4.5 * k, n + (7 if art else 5), 'open'), (4.5 * k, n + (7 if art else 5), 'open')
            look = dict(turn=0, mood='worry', eyes='low')
        elif p <= 9:
            look = dict(turn=0, mood='worry', eyes='low', dy=1)
        elif p == 10:
            look = dict(turn=-1)
        elif p <= 13:
            look = dict(turn=0, mood='glad')
        elif p <= 17:
            look = dict(turn=1, mood='glad' if p > 14 else 'flat')
        elif p <= 21:
            look = dict(turn=0, mood='glad' if p % 4 < 2 else 'chew')
        elif p == 22:
            look = dict(turn=0, mood='glad')
            R = eat(1, 3, kind)[0]                        # the last crumb
        elif 26 <= p <= 29:
            look = dict(turn=-1, mood='glad' if p > 27 else 'flat')
        if p == 16:
            R = (by(2) - 1, on_tray, 'grip')
        elif 17 <= p <= 21:
            R, bread = eat(1, stage, kind)
        if p == 18:
            L = (by(1) - 2, on_tray, 'flat')
    at = ROLL[who]
    if p in (at, at + 1):
        a = (5 if p == at else 8) * k
        L, R = (-a, w - 4, 'flat'), R if p == 25 and t < 0 else (a, w - 4, 'flat')
        look = dict(turn=0, eyes='low')
    return look, L, R, dough, bread


ROLL = dict(man=23, boy=25, woman=24)                     # the pose each begins to roll a rope
DOWN = dict(man=2, boy=6, woman=3)                        # the pose their dough lies twisted on the board
LIFT = dict(man=29, boy=30, woman=30)                     # the pose they pick the rope up
FILL = dict(man=17, boy=18, woman=19)                     # the pose it goes onto the tray


def lying(who, p):
    """What lies on the board in front of a baker at pose p."""
    if DOWN[who] - (who != 'boy') <= p < FILL[who]:
        return {'man': 'left', 'boy': 'knot', 'woman': 'right'}[who]
    if p == 22 and who == 'man':
        return 'lump'
    at = ROLL[who]
    if {'man': 23, 'boy': 23, 'woman': 23}[who] <= p < at:
        return 'ball'
    if p == at:
        return 'roll'
    if at < p < LIFT[who]:
        return 'rope'
    return None


LOAD = ('left', 'knot', 'right')
TAKE = (16, 15, 17)                                       # the pose each place on the tray is found empty
GIVE = (17, 18, 19)                                       # and the pose raw dough lies there


def on_front(art, p):
    """The tray at pose p: (left column, what is on it and whether it is baked). It goes in over poses 20 to 23 and comes out over 25 to 28, a whole pretzel's pitch a pose."""
    P = PLAN[art]
    go = {20: 1, 21: 2, 22: 3, 25: 3, 26: 2, 27: 1}.get(p, 4 if 23 <= p <= 24 else 0)
    load = [None if a <= p < b else (s, not b <= p <= 24) for s, a, b in zip(LOAD, TAKE, GIVE)]
    return P['tray'] - go * P['pitch'], load


def peel(T, art, at):
    """A long wooden peel: the tray lies on its blade, square and straight, whose end shows behind it; the pole runs along the table to her hand."""
    P = PLAN[art]
    y = P['front'] - (8 if art else 7)                    # toward the back of the tray, where her hand reaches the pole
    x0 = at + 3 * P['pitch'] + 1
    h = 3 if art else 2
    blade = box(x0 - 3, y - h, x0 + 2, y + h + 1)
    pole = box(max(0, x0), y, 63, y + 1)
    T.lift((shifted(blade | pole, 0, 1) | shifted(blade, 1, 1)) & ~blade & ~pole, -1.2)
    T.put(blade, 'pa_timber', 7.0)
    T.put(blade & (YY == y - h), 'pa_timber', 8.0)
    T.put(blade & (YY == y + h + 1), 'pa_timber', 5.6)
    T.put(pole & (YY == y), 'pa_timber', 7.8)
    T.put(pole & (YY == y + 1), 'pa_timber', 6.0)


# salt that falls from his hand onto the knot: (pose, column from the hand, share of the way down)
GRAINS = [(11, 0, .15), (11, 2, .45), (12, -1, .2), (12, 1, .5), (12, 3, .8), (12, -2, .75), (13, 0, .3), (13, 3, .55), (13, -1, .85), (13, 5, .95)]


def scene(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    wall(T, art)
    window(T, art, p)
    snowfall(T, art, p)
    glow = 0.5 * swell(p, 18, 22, 24, 28)
    hole = oven(T, art, glow)
    acts = {who: act(art, who, p) for who in WHO}
    for who in WHO:
        look = dict(acts[who][0])
        dy, dx = look.pop('dy', 0), look.pop('dx', 0)
        bent = bow(art, who, p)
        torso(T, art, who, bent)
        head(T, art, who, P[who] + dx + bent[0], P['cap'][who] + dy + bent[1], **look)
        for side, h in zip((-1, 1), acts[who][1:3]):
            if not h[2]:
                arm(T, art, who, side, P[who] + h[0], h[1], h[2], bent)
    table(T, art, hole)
    for who in WHO:
        what = lying(who, p)
        if what in ('left', 'right', 'knot'):
            pretzel(T, art, what, P[who], P['work'], RAW)
        elif what:
            ball(T, art, what, P[who])
    at, load = on_front(art, p)
    peel(T, art, at)
    if at + 3 * P['pitch'] > 0:
        tray(T, art, at, load)
        lit = hole & (YY > P['front'] - (12 if art else 10)) & (YY <= P['front'])              # in the mouth the embers warm it
        for name, by in (('pa_paint_cream', 2.7), ('pa_dough', 2.0)):
            m = lit & T.isa(name)
            T.put(m, 'pa_ovenwall', T.step + by)
    before = T.step.copy(), T.name.copy()
    for who in ('boy', 'man', 'woman') if 10 <= p <= 13 or p == 15 and not art else WHO:   # his hand over the knot, and to the tray, is in front
        _, L, R, dough, bread = acts[who]
        x = P[who]
        if dough:
            rope(T, art, held(art, dough, x, P['neck'][who])[0], dough == 'curve')
        for side, h in ((-1, L), (1, R)):
            if h[2]:
                arm(T, art, who, side, x + h[0], h[1], h[2], bow(art, who, p))
        if bread:
            u, y, stage, kind = bread
            bite(T, art, kind, stage, x + u, y, flip=u > 0)
    if not art:
        tidy(T, before)
    if 11 <= p <= 13:
        top = P['neck']['boy'] + (8 if art else 5)
        for q, u, v in GRAINS:
            if q == p:
                T.dot(P['boy'] - 1 + u, top + v * (P['work'] - 4 - top), 'pa_dough', 9.6)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bakers')


if __name__ == '__main__':
    skies = {'wall': [(y, pk.shade('pa_ovenwall', s)) for y, s in ((0, 2.0), (14, 2.6), (26, 3.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
