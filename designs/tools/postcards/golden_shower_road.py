"""golden-shower-road: a street sweeper in Khon Kaen has just finished a perfectly clean piece of road under trees in full yellow blossom, a cyclist rolls by with a basket full of it, the whole tree lets go, and the sweeper puts the broom away and sits down in it; Golden Rain, for the Thailand series, 12 April 2029, on a 64x64 LED panel.

The picture. A soft golden morning. A road leads away under two rows of ratchaphruek trees to a bright end, and at the bottom of the picture it opens into a crossing. The crowns are a wall of deep green shade with an uneven lower edge, and long loose clusters of yellow blossom hang out of it, three to five pixels wide, broken in outline, in three close yellows, uneven in length and in number, smaller and duller far off. Fallen petals lie along the kerbs like fresh snow: thin, flat, uneven, with gaps. The road is a plain warm grey with lighter patches where the sun comes through, without lines or writing. On the right, before a thick trunk, stands the sweeper: black hair, a small brown moustache under the nose, a green work shirt, slate trousers, and a long bamboo broom that stands with its brush on the ground. From the left comes a teenager on a teal bicycle: short black hair, white blouse, navy trousers, both hands on the bar, and before the bar a woven basket heaped with yellow.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The road is clean and he is pleased with it. A bicycle is coming, so he has stepped back onto the kerb, the broom upright and close to him. One petal lands in the very middle. He looks down at it. The cyclist rolls past below him and out on the right, the clusters stir one after the other as if greeting the basket, and then the petals come down everywhere, slowly, each on its own slanting way. He looks up into the tree, he looks at the road, and he gives up: he leans the broom against the trunk, steps down, sits on the kerb and holds out a hand. A petal lands in it, two more in his hair and one on his shoulder, and he shuts his eyes and smiles.

How the loop closes. Once he has given up, the breeze does the work: the clusters lean to the left, and the petals on the road are lifted and carried to the kerb, where the drifts lie. He gets up, takes the broom, draws one last stroke that nobody needs, sees the next basket coming in from the left, and steps back onto the kerb before a clean road, as pleased as before; the lone petal is on its way down.

The face. Clock and date stand on the shade of the crowns, in the light text pair; there the shade does not change, no cluster hangs and no petal falls. The clusters hang to both sides of the text and below row 27. The art version stands five rows higher, so that the near edge of the road with its own drift is seen and the bicycle rides nearer to it, and clusters hang all across the shade.

Facts, from pages that were read unless it says otherwise. Pl@ntUse, from the PROTA handbook on Cassia fistula: a tree to 15 m; the blossom hangs in loose clusters of 20 to 40 cm, at times 60, one to three together, with petals of 30 to 35 mm, golden yellow; the whole crown can be covered with it; it is often planted along roads. Wikipedia on the same tree: the national tree and flower of Thailand, there called ratchaphruek; and on Khon Kaen: its blossom is the flower of the province. The public radio of Khon Kaen, 7 April 2022, and Korat Daily, 9 April 2022: on Kanlapaphruek, known for these trees, over 400 of them stand on both sides and in the middle for about 3 km, and they bloom in April, before Songkran. The maker Masswell on its garden broom: ribs of the coconut leaf on a bamboo handle, 180 cm in all. Wikipedia on bicycle wheels: a 26-inch wheel is about 67 cm across with its tyre. From search results only: other such brooms are 160 to 170 cm; a grown-up's bicycle is 1.8 to 1.95 m long.

Sizes, at about 12 px to the metre where the two people are. The sweeper stands 23 px high, with a head of 8 px, about twice life size, so that the face can be read; without that he would be about 20 px, 1.7 m. An arm is 8.8 px, 0.73 m, in every pose, the cyclist's 8.4 px, 0.70 m. The bicycle is 23 px long, 1.9 m, its wheels 9 px, 0.75 m. The broom is 17.5 px, 1.46 m, shorter than the ones that are sold, so that its top stays clear of his face; where the cyclist passes before it, one pixel is left out between the two.

Where it departs from them. The clusters are 8 to 14 px, which beside the people would be 0.7 to 1.2 m, about twice the longest in the books: they hang nearer to us than the people stand, and they are what the picture is about. The place is no particular corner: the real road has several lanes and a strip in the middle, ours is a quiet one. No tree drops so many petals within seconds, and no breeze clears a road so well. The leaves are fuller than on many of these trees in April, because the text needs the shade.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'golden-shower-road'
FRAMES, SPEED = 48, 200
META = {"title": "Golden Rain", "category": "nature",
        "description": "A soft golden morning in Khon Kaen. The ratchaphruek trees hang full of yellow blossom, and under them a street sweeper has just finished a perfectly clean piece of road. One petal lands. Then a cyclist rolls by with a basket full of flowers, and the whole tree lets go. The sweeper looks at the road, looks at the tree, puts the broom away and sits down to enjoy it. "
                       "#thailand #khonkaen #flowers #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_yardstone': pk.make_ramp(['#161830', '#2E304A', '#4E5068', '#7C7A88', '#B8AC9E', '#F2DEB6']),
    'th_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'th_wallgreen': pk.make_ramp(['#123A44', '#22665C', '#4A9A74', '#8AC48C', '#C6E0AE', '#F6F6D8']),
    'th_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'th_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'th_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
})
# drawn in quarter steps
FINE = ('th_leafmorning',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay, bx, by = *a, *b
    d2 = max((bx - ax) ** 2 + (by - ay) ** 2, 1e-9)
    t = np.clip(((XX + .5 - ax) * (bx - ax) + (YY + .5 - ay) * (by - ay)) / d2, 0, 1)
    return np.hypot(XX + .5 - ax - t * (bx - ax), YY + .5 - ay - t * (by - ay)) <= r


# ---- the plan. Everything is drawn in the rows of the face; the art version stands UP rows higher and shows more road in front
UP = {True: 5, False: 0}
KERB = 51                                                                     # the row where the pavement at the corner ends and the crossing road begins
GOLD, LEAF, SHADE, ROAD = 'th_showergold', 'th_leafmorning', 'th_jungleshade', 'th_elmbark'
VX, VY = 25, 37                                                               # where the avenue comes to its end


def edges(y):
    """First and last column of the avenue at row y; at the corner its kerbs bend away to both sides."""
    s = (y - VY) / (KERB - 1 - VY)
    bend = np.maximum(0, y - KERB + 4) ** 2 * .9
    return VX - 1 - 13 * s - bend, VX + 1 + 13 * s + bend


# ---- the flowers. W wide top, each row: first column and width, drawn by hand; loose, with holes, thin below
BUNCH = {'a': ['.yY..', 'yYyy.', 'oyYyy', '.yoyY', '.yYy.', 'yYyo.', 'oyoYy', '.yYy.', '..yyo', '.Yy..', '.oy..', '..Y..', '..o..'],
         'b': ['.Yy.', 'yyYy', 'oYyo', '.yyY', 'yYo.', '.yYy', '.oy.', '..Yy', '..y.', '..o.'],
         'c': ['.yY.', 'yYyy', '.oyY', 'yYy.', '.yyo', '.Yyy', 'oy..', '.yYy', '.yo.', '.Yy.', '..y.', '.oY.', '..y.', '..o.'],
         'd': ['yY.', 'yyY', 'oy.', '.Yy', 'yo.', '.y.', '.Y.', '.o.'],
         'e': ['yYy', '.oy', '.Yo', '.y.', '.o.'],
         'f': ['Yy', 'yo', '.y']}
# where they hang: kind, first column, first row, how far off (0 near, 1, 2)
FAR = (('d', 12, 30, 1), ('e', 16, 30, 1), ('f', 21, 30, 2), ('f', 28, 29, 2), ('e', 32, 28, 1), ('d', 35, 28, 1), ('f', 41, 31, 1))
RISE = 4                                                                      # how much higher the far ones hang on the art version, whose crowns end higher
HANG = {False: (('c', -1, 3, 0), ('a', 3, 9, 0), ('d', 9, 1, 0), ('b', 0, 20, 0), ('d', 6, 24, 1),
                ('b', 57, 0, 0), ('c', 60, 7, 0), ('a', 54, 12, 0), ('d', 61, 24, 0)) + FAR,
        True: (('c', -1, 2, 0), ('a', 4, 9, 0), ('b', 8, -2, 0), ('b', 0, 20, 0), ('d', 7, 25, 1), ('a', 15, 6, 0), ('d', 19, 3, 1), ('d', 12, 19, 1),
               ('c', 27, -3, 0), ('d', 25, 17, 1), ('b', 32, 5, 0), ('e', 36, 15, 1), ('c', 42, 4, 0), ('d', 46, -1, 1), ('d', 40, 21, 1),
               ('b', 57, 0, 0), ('c', 60, 7, 0), ('a', 53, 11, 0), ('d', 61, 25, 0)) + tuple((k, x, y - RISE, far) for k, x, y, far in FAR)}
TONES = {0: (3.2, 5.2, 7.0), 1: (2.8, 4.6, 6.0), 2: (3.4, 4.8, 5.8)}


def sway(p, i):
    """How far cluster i leans, one after the other: they stir when the cyclist has passed, and lean left in the breeze that clears the road."""
    return 1 if i % 3 == 1 and 0 <= p - 2 - i % 5 < 3 else -1 if 0 <= p - 19 - i * 7 % 6 < 4 else 0


def flowers(T, p, art):
    for i, (kind, x, y, far) in enumerate(HANG[art]):
        lo, mid, hi = TONES[far]
        rows, dx = BUNCH[kind], sway(p, i) if i < len(HANG[art]) - len(FAR) else 0
        if not art and 10 <= x + 3 and x <= 54 and y < 28:
            dx = 0
        T.dot(x + len(rows[0]) // 2, y - 1, SHADE, 4.0)
        for j, row in enumerate(rows):                                        # the top holds, the lower half swings
            T.sprite([row], x + (dx if 5 * j >= 3 * len(rows) else 0), y + j, dict(o=(GOLD, lo), y=(GOLD, mid), Y=(GOLD, hi)))


# ---- the trees. The crowns: a wall of deep shade with an uneven lower edge over the bright end of the avenue
CROWN = ((0, 33), (5, 32), (9, 34), (12, 31), (15, 32), (18, 30), (21, 31), (23, 29), (27, 30), (30, 29), (33, 31), (37, 30), (40, 33), (44, 31), (48, 33), (53, 32), (57, 34), (64, 32))
# trunks: column at the foot, width there, foot row, lean to the top, tone
TRUNKS = ((22, 1, 39, 0, 3.2), (28, 1, 39, 0, 3.4), (18.6, 1, 41, -1, 2.8), (33, 1, 41, 1, 3.0), (14, 2, 44, 0, 2.6), (37, 2, 44, 1, 2.6), (6, 3, 48, -1, 2.4))


def avenue(T, art):
    """The light at the end, the verges, the road with its kerbs, and the trunks, far ones first."""
    r = YY + UP[art]
    d = np.hypot((XX - VX) / 1.7, r - 35)
    T.put(YY >= 0, LEAF, whole(np.interp(d, (0, 4, 9, 16, 26), (8.4, 7.2, 4.8, 3.2, 2.2)), 2))
    n = vn(XX, YY, 3.2, 7)
    far = (r >= 30) & (r < VY + 1) & (d > 5) & (n > .5)                      # leaves of the farther trees against the light
    T.put(far, LEAF, whole(np.interp(d, (5, 9, 16, 26), (5.0, 3.4, 2.4, 1.6)), 2))
    a, b = edges(r)
    ground = r >= VY
    verge = ground & (r < KERB) & ((XX < a) | (XX > b))
    T.put(verge, LEAF, whole(np.interp(r, (VY, 43, KERB), (5.4, 3.4, 2.4)) + (vn(XX, YY * 2, 4, 3) > .62) * .9, 2))
    road = ground & ~verge
    light = vn(XX + r * .6, r * 3.2, 9, 11)
    T.put(road, ROAD, whole(np.interp(r, (VY, 42, KERB, 60, 70), (6.8, 5.6, 4.6, 4.2, 3.8)), 2))
    T.put(road & (light > .62), ROAD, whole(np.interp(r, (VY, 42, KERB, 60, 70), (7.4, 6.4, 5.3, 4.8, 4.4)), 2))
    kerb = verge & (shifted(road, 1, 0) | shifted(road, -1, 0) | shifted(road, 0, -1))
    T.put(kerb, ROAD, 7.0)
    side = (r == KERB) & shifted(kerb, 0, 1)
    T.put(side, ROAD, 2.6)


def trunks(T, art):
    """The trunks along the avenue, far ones first."""
    r = YY + UP[art]
    for x, w, foot, lean, tone in TRUNKS:
        for y in range(24, foot + 1):
            q = x + lean * (foot - y) / 14
            T.put((r == y) & (XX >= np.floor(q)) & (XX < np.floor(q) + w), 'th_oakbark', tone)
            if w > 1:
                T.put((r == y) & (XX == np.floor(q) + w - 1), 'th_oakbark', tone + 1.0)


def trunk(T, art):
    """The near tree at the corner, on the right."""
    r = YY + UP[art]
    for y in range(20, 51):
        q = 56 + (y < 40) + (y < 31) - (y > 48)
        w = 5 + (y > 48) * 2
        T.put((r == y) & (XX >= q) & (XX < q + w), 'th_oakbark', 2.4)
        T.put((r == y) & (XX >= q) & (XX < q + 2), 'th_oakbark', 3.8 + (y % 7 < 2) * .5)
        T.put((r == y) & (XX == q + w - 1), 'th_oakbark', 1.4)


def crowns(T, art):
    r = YY + UP[art]
    low = np.interp(XX, [x for x, _ in CROWN], [y for _, y in CROWN]) + 1.6 * (vn(XX, XX * 0, 1.7, 5) - .5)
    on = r < np.round(low)
    s = np.interp(YY, (0, 12, 25, 37), (1.2, 1.6, 2.4, 3.2))
    n = vn(XX, YY * 1.3, 5.0, 21)
    s = s + np.where(n > .58, .5, 0) - np.where(n < .36, .4, 0)
    T.put(on, SHADE, whole(s, 2))
    rim = on & ~shifted(on, 0, -1) & (vn(XX, YY, 2.0, 9) > .45)
    T.put(rim, SHADE, 4.6)


# ---- petals that lie. Like fresh snow: a drift all along the kerbs, thin and uneven, a few on the verge
HEAP = ['..............yy.y..',
        '........yy.yyy......',
        'yYy...yyYyyo.o......',
        '.oyyo..oyo.....yy...',
        '...o....o....yyo.o..',
        '..............o.....']                                                # the left corner, by hand: heaps of unlike length with road between, darker below
HEAPS = ['...yy.y...............',
         '.yYyyYyo..........yy..',
         'yo.yyoyyo..yy....yYyo.',
         '..oyo.oo..yyoo.....o..',
         '...o..................']                                             # and the right one, down to the trunk


def drifts(T, art):
    r = YY + UP[art]
    a, b = edges(r)
    n = _hash(XX, r, 5)
    depth = 60 / np.maximum(1, r - VY + 2)                                    # so that the drifts shrink with distance
    for edge, sign, seed in ((a, 1, 31), (b, -1, 47)):
        wide = 7.0 * (vn(depth, depth * 0, 1.3, seed) - .30) * np.clip((r - VY) / 11, .12, 1)
        d = (XX - edge) * sign
        T.put((r >= VY + 2) & (r < (47 if sign > 0 else KERB)) & (d >= -.6 * wide) & (d < wide), GOLD, whole(3.4 + 1.8 * n, 2))
    T.sprite(HEAP, 0, KERB + 3 - UP[art], dict(o=(GOLD, 3.2), y=(GOLD, 4.2), Y=(GOLD, 5.0)))
    T.sprite(HEAPS, 34, KERB + 3 - UP[art], dict(o=(GOLD, 3.2), y=(GOLD, 4.2), Y=(GOLD, 5.0)))
    T.put((r >= 42) & (r < KERB) & ((XX < a - 2) | (XX > b + 2)) & (n > .90) & ((XX < 49) | (XX > 57)), GOLD, 3.8)
    near = 69.5 - 5.0 * (vn(XX, XX * 0, 7.0, 61) - .38) * np.clip(np.abs(XX - 34) / 15, 0, 1.3)      # the near edge of the road, seen only on the art version
    T.put((r > near) & (n > .10), GOLD, whole(3.8 + 1.8 * n, 2))
    T.put((r > near - 2) & (r > 64) & (n > .84), GOLD, 4.4)


def still(art):
    T = Tones()
    avenue(T, art)
    drifts(T, art)
    trunks(T, art)
    crowns(T, art)
    trunk(T, art)
    return T


# ---- petals that fall and lie
FALL = 2                                                                      # rows a petal sinks in a pose
MIDDLE = (34, 57)                                                             # where the one petal lands on the clean piece


def rain(art):
    """Every petal of a loop: first pose, column and row, columns and rows a pose, the row where it lands, the pose in which the breeze takes it. The shower follows the cyclist from left to right; what falls nearer to us sinks a row more in a pose."""
    out = []
    for i in range(MANY):
        h = [float(_hash(i, k, 77)) for k in range(6)]
        x = 1 + 66 * ((i * .618034) % 1)
        y = 28 + int(4 * h[2]) if not art or h[5] < .75 else 16 + int(10 * h[2])
        start = int(min((x - 14) / 4, 7) + 2 + 5 * h[1]) if i < MANY // 2 else 8 + int(4 * h[1])
        land = KERB + 1 + int((11 + UP[art]) * h[4])
        fall = FALL + (land > 57)
        slant, need = -.15 - .35 * h[3], int(np.ceil((land - y) / fall))
        if any(41 < x + slant * q < 48 and 33 < y + fall * q < 45 for q in range(need)):
            continue                                                          # none comes near his face
        out.append((start, x, y, slant, fall, land, 22 + int((64 - x) / 30 + 2.0 * h[0])))
    return out


MANY = 96


def petals(T, p, art):
    up = UP[art]
    lie, fly = [], []
    for i, (start, x, y, slant, fall, land, blow) in enumerate(rain(art)):
        q = (p - start) % BEATS if p - start > -3 or p >= start else -1
        if p < start and p - start + BEATS > BEATS - 4:
            q = -1
        need = int(np.ceil((land - y) / fall))
        gone = max(blow - start, need + 1)
        if q < 0:
            continue
        end = x + slant * need
        if q < need:
            fly.append((x + slant * q + .8 * np.sin(q * .9 + i) * (1 - q / need), y + fall * q))
        elif q < gone:
            lie.append((end, land, i))
        elif land - 4 * (q - gone + 1) > KERB:                                # the breeze lifts it and carries it to the kerb
            fly.append((end - 4 * (q - gone + 1), land - 4 * (q - gone + 1)))
    q = (p - 2) % BEATS                                                       # the first petal, alone
    if q < 22:
        lie.append((*MIDDLE, 0))
    elif BEATS - q <= 14:
        fly.append((MIDDLE[0] + .3 * (BEATS - q) + .8 * np.sin(q * .9), MIDDLE[1] - FALL * (BEATS - q)))
    for x, y, i in lie:
        x = int(np.floor(x))
        T.dot(x, y - up, GOLD, 5.4)
        T.dot(x + 1, y - up, GOLD, 4.4 + (i % 3 == 0))
    for x, y in fly:
        T.dot(int(np.floor(x)), y - up, GOLD, 6.0)


# ---- the two people, 12 pixels to the metre
def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


SHIRT, BLOUSE, NAVY, SLATE = 'th_wallgreen', 'th_sailcloth', 'th_denim', 'th_yardstone'
MAN = dict(s=('th_skintan', 5.8), n=('th_skintan', 6.3), M=('th_hair', 5.6), m=('th_skintan', 5.3), g=('th_skintan', 4.6), e=('th_hair', 0), z=('th_skintan', 3.0), h=('th_hair', .8), H=('th_hair', 2.0),
           c=(SHIRT, 4.0), C=(SHIRT, 5.0), d=(SHIRT, 2.8), j=(SLATE, 3.4), J=(SLATE, 4.6), i=(SLATE, 2.2), k=('th_hair', 1.0), K=('th_hair', 3.0))
YOUNG = dict(s=('th_skinbrown', 5.4), n=('th_skinbrown', 6.0), m=('th_skinbrown', 4.4), e=('th_hair', 0), h=('th_hair', .4), H=('th_hair', 1.8),
             c=(BLOUSE, 4.4), C=(BLOUSE, 5.6), d=(BLOUSE, 3.2))
BONE = {'man': 4.4, 'young': 4.2}


def arm(T, who, a, c, bone, side, far=False, thumb=(0, -1), cuff=.08):
    """An arm from shoulder a to hand c: two bones of one length in a sleeve, a hand of two by two pixels with a thumb. far: behind the body, darker."""
    ink, b = MAN if who == 'man' else YOUNG, elbow(a, c, bone, side)
    ramp, tone = ink['c']
    on = along(a, b, 1.0) | along(b, (c[0] + cuff * (b[0] - c[0]), c[1] + cuff * (b[1] - c[1])), .85)
    if not far and who == 'man':
        T.put((shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & T.isa(ramp), ramp, tone - 1.8)
    T.put(on, ramp, tone - 1.6 if far else tone + .6)
    n, s = ink['s']
    bare = along(b, c, .85) & ~along(a, b, .9) if who == 'young' else on & False
    T.put(on & ~shifted(on, 0, 1), ramp, tone - 1.0 if far else tone + 1.6)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(bare, n, s - .8 if far else s + .3)
    for u, v in ((0, 0), (-1, 0), (0, 1), (-1, 1), thumb):
        T.dot(x + u, y + v, n, s - .8 if far else s + .4)


# his head, looking left: hair, brow, eye, nose, moustache, mouth, chin
HEAD = {'look': ['..hhhh.', '.hhHHhh', '.sshhhh', '.sesshh', 'nssssss', '.MMsss.', '.smmss.', '..sss..'],
        'down': ['..hhhh.', '.hhHHhh', '.hshhhh', '.sssshh', '.sessss', 'nssssss', '.MMsss.', '.smmss.', '..sss..'],
        'up': ['..hhhh.', '.ssHHhh', '.seshhh', 'nssshhh', '.MMssss', '.smmss.', '..ssss.', '..sss..'],
        'glad': ['..hhhh.', '.hhHHhh', '.sshhhh', '.szsshh', 'nssssss', '.MMsgs.', '.sggss.', '..sss..']}
TRUNK = ['..cCCc.', '.cCCCcd', '.cCCccd', '.cCCccd', '.cCCccd', '.ccccdd', '.cccddd']
STEP = ['.jJJ.ii', '.jJJ.ii', '.jJj.ii', '.jJ..ii', '.jJ..ii', '.jJ..kk', '.jJ.kkk', '.jJ....', '.kK....', 'kkK....']      # one foot on the kerb, one on the road
STAND = ['.jJJjii', '.jJJ.ii', '.jJj.ii', '.jJ..ii', '.jJ..ii', '.jJ..ii', '.kK..kk', 'kkK.kkk']
FOOT = 54                                                                     # the row his shoes stand on
BROOM = 17.5
# what he does, his head, and the foot of the broom, pose by pose
DO = {0: ('stand', 'look', 43), 2: ('stand', 'down', 43), 5: ('stand', 'look', 43), 7: ('stand', 'up', 43), 13: ('stand', 'down', 43), 14: ('put', 'look', 0), 15: ('off', 'down', 0),
      16: ('low', 'look', 0), 17: ('sit', 'down', 0), 18: ('sit', 'up', 0), 20: ('sit', 'glad', 0), 24: ('sit', 'down', 0), 26: ('low', 'look', 0), 27: ('put', 'look', 0),
      28: ('stand', 'down', 37), 29: ('stand', 'down', 33.6), 30: ('stand', 'look', 43), 31: ('step', 'look', 43)}
# his column and the row his shoes stand on: when the bicycle comes he steps back onto the kerb, and down again when it has passed
PLACE = {0: (47, FOOT - 4), 15: (46, FOOT - 2), 16: (45, FOOT), 30: (45, FOOT - 1), 31: (46, FOOT - 3)}
LEANT = ((55.9, 36.4), (53.4, 54.4))                                          # the broom against the trunk
WOOD = 'th_greystone'


def broom(T, top, foot, clear):
    """A long bamboo handle and a brush of coconut ribs that stands on the ground and spreads. clear: pixels it leaves out."""
    x0, y0, x1, y1 = *top, *foot
    d = float(np.hypot(x1 - x0, y1 - y0))
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    n = (x1 - ux * 5.5, y1 - uy * 5.5)
    for y in range(int(np.floor(y0)), int(np.ceil(n[1]))):                    # one pixel in each row
        T.put((YY == y) & (XX == np.floor(x0 + (y + .5 - y0) * ux / uy)) & ~clear, WOOD, 7.2)
    t = (XX + .5 - n[0]) * ux + (YY + .5 - n[1]) * uy                         # along the brush and across it: it spreads toward the ground
    w = (XX + .5 - n[0]) * uy - (YY + .5 - n[1]) * ux
    ribs = (t >= -.4) & (np.abs(w) <= .8 + .36 * t) & (YY < np.ceil(y1)) & (t < 7) & ~clear
    T.put(ribs, 'th_marshstraw', np.where(np.floor(w + .5) % 2 < 1, 4.8, 3.6))
    T.put(ribs & (w > .3 + .3 * t), 'th_marshstraw', 2.8)
    T.put(ribs & (t < 1.2), 'th_marshstraw', 1.0)


def limb(T, a, b, c, r, tone):
    """A leg from hip a over knee b to ankle c, and a shoe that points left."""
    T.put(along(a, b, r), SLATE, tone)
    T.put(along(b, c, r - .2), SLATE, tone - .4)
    x, y = int(np.floor(c[0])), int(np.floor(c[1])) + 1
    T.put(box(x - 2, y, x, y) | box(x - 1, y - 1, x, y - 1), 'th_hair', 2.0 if tone > 3 else .8)


def man(T, p, up, clear):
    do, face, bx = at_pose(DO, p)
    x, f = at_pose(PLACE, p)
    f -= up
    if do in ('stand', 'step'):
        near = bx > 41                                                         # while the bicycle passes: the broom close and upright
        lean = max(0, 38 - bx) * .25                                           # he bends a little after a long stroke
        d = round(lean)
        hand = (bx + .5 if near else x - 3.0 - d * .6, f - (12.6 if near else 11.2) + d * .3)                                # the upper hand; the lower one further down the handle
        ux, uy = bx + .5 - hand[0], f + 1 - hand[1]
        q = float(np.hypot(ux, uy))
        ux, uy = ux / q, uy / q
        foot = (bx + .5, f + 1)
        top = (foot[0] - ux * BROOM, foot[1] - uy * BROOM)
        low = (hand[0] + ux * 3.8, hand[1] + uy * (3.4 if near else 3.8))
        T.sprite(STAND if do == 'stand' else STEP, x, f + 2 * (do == 'step'), MAN)
        arm(T, 'man', (x + 2.4 - d, f - 12.4), low, BONE['man'], -1, far=True, thumb=(-1, -1))
        for j, row in enumerate(TRUNK):
            T.sprite([row], x - round(d * (1 - j / 7)), f - 14 + j, MAN)
        T.sprite(HEAD[face], x - d, f - 15 + 2 * (face == 'down'), MAN)
        broom(T, top, foot, clear)
        arm(T, 'man', (x + 4.0 - d, f - 12.4), hand, BONE['man'], -1, thumb=(-1, -1))
        return
    broom(T, *((q[0], q[1] - up) for q in LEANT), clear)
    if do == 'put':
        T.sprite(STAND, x, f, MAN, True)
        arm(T, 'man', (x + 4.6, f - 12.4), (54.0, 44.6 - up), BONE['man'], 1, far=True)
        T.sprite(TRUNK, x, f - 8, MAN, True)
        T.sprite(HEAD[face], x, f - 15, MAN, True)
        arm(T, 'man', (x + 3.0, f - 12.4), (54.2, 41.0 - up), BONE['man'], 1)
        return
    if do == 'off':                                                            # down from the kerb, his hands out for balance
        T.sprite(STEP, x, f + 2, MAN)
        arm(T, 'man', (x + 2.4, f - 12.4), (x - 3.2, f - 13.2), BONE['man'], -1, far=True, thumb=(-1, -1))
        T.sprite(TRUNK, x, f - 8, MAN)
        T.sprite(HEAD[face], x, f - 13, MAN)
        arm(T, 'man', (x + 4.0, f - 12.4), (x - 2.4, f - 9.4), BONE['man'], -1, thumb=(-1, -1))
        return
    k = 3 if do == 'low' else 4
    dx = 0 if do == 'low' else 1
    hx, hy = x + dx + 4.0, f - 6.6 + k * .6                                   # the hips, over the kerb or on it
    if do == 'low':
        limb(T, (hx, hy), (hx - 3.6, hy + 1.2), (hx - 2.2, f - 1.0), 1.3, 3.0)
        limb(T, (hx - .6, hy), (hx - 5.0, hy + .8), (hx - 4.0, f - 1.0), 1.3, 4.6)
    else:
        limb(T, (hx, hy), (hx - 3.8, hy - 1.6), (hx - 3.4, f - 1.4), 1.3, 3.0)
        limb(T, (hx - .4, hy + .2), (hx - 5.2, hy - 1.8), (hx - 6.0, f - 1.0), 1.3, 4.6)
    y = f - 14 + k
    if do == 'low':
        arm(T, 'man', (x + dx + 2.4, y + 1.6), (x - 3.2, y + .8), BONE['man'], -1, far=True, thumb=(-1, -1))
    else:
        arm(T, 'man', (x + dx + 2.4, y + 1.6), (hx - 5.0, hy - 3.0), BONE['man'], -1, far=True, thumb=(1, -1))
    T.sprite(TRUNK[:6], x + dx, y + 5, MAN)
    T.sprite(HEAD[face], x + dx, y - 1 + 2 * (face == 'down'), MAN)
    if do == 'low':
        arm(T, 'man', (x + dx + 4.0, y + 1.6), (x - 2.4, y + 4.6), BONE['man'], -1, thumb=(-1, -1))
    else:
        arm(T, 'man', (x + dx + 4.0, y + 1.6), PALM(up), BONE['man'], -1, thumb=(-2, 0), cuff=.2)
        T.dot(x + dx - 5, 42 - up, *MAN['n'])


def PALM(up):
    return 42.6, 43.0 - up


def settled(T, p, up):
    """Petals that come to rest on him while he sits: two on his hair, one on a shoulder, one in the open palm. The breeze takes them off again."""
    for first, x, y in ((19, 50, 35), (22, 52, 43), (22, 41, 42), (23, 48, 35)):
        q, k = max(0, first - p), max(0, p - 24)
        if 16 <= p < 27 and y - FALL * q >= 28 and not (k and x == 52):
            y += p >= 24 and y == 35                                          # his hair is a row lower when he looks down
            T.dot(x - 4 * k + (q if x == 52 else 0), y - FALL * q - 3 * k - up, GOLD, 6.2)


# ---- the cyclist, riding to the right; the wheels stand on row GROUND
GROUND, SPEEDX = {True: 61, False: 63}, 4                                       # the row the wheels stand on, on the panel
YOUTH = ['..hhhh.', '.hhHHhh', '.hhhsss', '.hhsses', '.hsssssn', '..sssmm', '..ssss.']
RIDE = {q: 3 + SPEEDX * (q if q < 20 else q - 32) for q in range(32)}


def ring(T, x, y):
    """A thin wheel, 9 pixels across."""
    d = np.hypot(XX - x, YY - y)
    T.put((d < 4.6) & (d > 3.5), 'th_hornblack', 3.0)
    T.dot(x, y, 'th_hornblack', 5)


def beside(p, art):
    """The cyclist's face and one pixel round it: the broom behind it leaves these out, so that the two never touch."""
    return rim(Tones().sprite(YOUTH, RIDE[p] + 9, GROUND[art] - 16, {c: YOUNG[c] for c in 'smen'}))


def rim(on):
    return on | shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)


def cyclist(T, p, art):
    x, g = RIDE[p], GROUND[art]
    if x > 64 or x < -23:
        return
    T.put(box(x + 1, g + 1, x + 21, g + 1), ROAD, 2.8)
    rear, front, crank = (x + 4, g - 4), (x + 18, g - 4), (x + 10.0, g - 3.2)
    hip, neck, grip = (x + 8.6, g - 10.4), (x + 11.4, g - 15.6), (x + 16.4, g - 12.0)
    turn = np.pi / 4 * p

    def leg(a, dim):
        ped = (crank[0] + 2.0 * np.cos(a), crank[1] + 2.0 * np.sin(a))
        ank = (ped[0] - .4, ped[1] - 1.9)
        k = elbow(hip, ank, 4.9, -1)
        T.put(along(hip, k, 1.3), NAVY, 3.0 - dim)
        T.put(along(k, ank, .9), NAVY, 2.6 - dim)
        X, Y = int(np.floor(ped[0])), int(np.floor(ped[1]))
        T.put(box(X - 1, Y - 1, X + 1, Y - 1), 'th_hornblack', 7.4 - 2 * dim)
    leg(turn + np.pi, 1.2)
    ring(T, *rear)
    ring(T, *front)
    c = lambda q: (q[0] + .5, q[1] + .5)
    for u, v in ((c(rear), crank), (crank, (x + 8.4, g - 8)), (crank, (x + 15.6, g - 9)), (c(rear), (x + 8.4, g - 7.6)), ((x + 15.4, g - 11.5), c(front))):
        T.put(along(u, v, .55), 'th_cloth_teal', 4.0)
    T.put(box(x + 7, g - 10, x + 10, g - 10), 'th_hornblack', 1.6)            # the saddle
    T.put(box(x + 17, g - 10, x + 22, g - 8), 'th_marshstraw', np.where(YY == g - 10, 6.0, np.where((XX + YY) % 2 < 1, 4.0, 3.2)))
    T.sprite(['..yY..', 'yYyyYy', 'oyYyyo'], x + 17, g - 11, dict(o=(GOLD, 3.6), y=(GOLD, 5.2), Y=(GOLD, 6.8)))
    T.put(box(x + 14, g - 12, x + 16, g - 12), 'th_hornblack', 3.0)
    arm(T, 'young', (neck[0] + .6, neck[1] + 1.2), (grip[0] + .6, grip[1] - .4), BONE['young'], 1, far=True, thumb=(0, 0))
    leg(turn, 0)
    T.sprite(['..cCCC.', '.cCCCCC', '.cCCCCC', 'dcCCCC.', 'dcCCCc.', 'ddcccc.'], x + 7, g - 10, YOUNG)
    by = rim(Tones().sprite(YOUTH, x + 9, g - 16, {c: YOUNG[c] for c in 'hH'}))                      # light on the sweeper's legs beside the dark hair, so that they do not read as hair
    T.put(by & T.isa(SLATE), SLATE, 5.6)
    T.put(rim(by) & T.isa('th_hair'), 'th_hair', 4.6)
    T.sprite(YOUTH, x + 9, g - 16, YOUNG)
    arm(T, 'young', (neck[0] - 1.0, neck[1] + 1.8), grip, BONE['young'], 1, thumb=(0, -1))


_STILL = {}


def scene(p, art):
    p %= BEATS
    if art not in _STILL:
        _STILL[art] = still(art)
    T, up = _STILL[art].copy(), UP[art]
    flowers(T, p, art)
    petals(T, p, art)
    man(T, p, up, beside(p, art))
    settled(T, p, up)
    cyclist(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'golden rain')


if __name__ == '__main__':
    walls = {'the shade': [(y, pk.shade('th_jungleshade', s)) for y, s in ((0, 1.2), (12, 1.6), (25, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
