"""grey-whale-lagoon: a grey whale breathes out a tall heart of mist and her calf tries until, lifted on her back, it blows a small one of its own; a desert lagoon in Baja California, Mexico, for 14 March 2028, on a 64x64 LED panel.

The picture. Wide still water just after sunrise, seen from a low rise on the shore. Rose and pale gold dunes lie in one low line with a few salt bushes at their foot, and stand upside down in the water. The mother lies long and low, looking left: a bowed head with the long mouth and two blowholes, a dip behind them, the highest point of the back over the front third, barnacles in uneven patches, then a long fall with low knuckles where other whales have a fin; the back slides under, and some way on the tip of a fluke shows. The calf is darker, smooth and never still. Two brown pelicans glide in front, a third comes after them, higher. No boat and no people.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Pose 0: the calf lies on its mother's back and has just blown a small, perfect heart. The heart drifts off, the third pelican flies straight through it and comes out wet, shakes itself, and the drops rain on the calf, which rolls on its side with one flipper up and its pale throat toward us, then on its back, then on over, and slides into the water on our side with a small splash. The pelican drops into line behind the others. The mother breathes out, a tall heart; the calf tries it and gets a puff like a hiccup. It climbs up over her back and down behind her with a splash, comes up there and tries again: a lopsided one. She sinks a little, her flukes come up, she lifts the calf on her back, and out comes the small heart again.

How the loop closes. Everything happens in view. The calf comes back to its mother's back because she lifts it there. Each breath thins away in the air. The pelicans leave at the right edge and a line of three comes in at the left; nothing says that they are the same birds.

The face. The sky takes the upper half: the far shore lies on row 31, the whales nine rows lower than in the art, both hearts lower and a little smaller. Only the pelican that goes through the heart is near here; the others are a line of three small dark shapes gliding along before the dunes, once around in a loop. Clock and date stand on plain sky with the dark text pair, and nothing changes at x 10-54 above row 28.

Facts, each from a page that was read. NOAA Fisheries: a mottled grey body, calves born dark grey, barnacles most of all on head and tail, no back fin but a low hump about two thirds of the way back and 6 to 12 knuckles behind it, up to about 49 feet long, newborn calves 14 to 16 feet, and shallow lagoons of Baja California as nurseries. National Park Service: the blow is heart-shaped seen from ahead or behind. Aquarium of the Pacific: up to about 15 feet high, heart-shaped in calm air; the upper jaw is arched and longer than the lower. Wikipedia on the brown pelican: 2.0 to 2.3 m across the wings, 1.0 to 1.5 m long, head drawn back on the shoulders with the bill along the folded neck, flying in single file low over the water; breeds on the coasts of Baja California; pale head and yellowish crown, dark nape. That calves roll along and rest on their mothers' backs, and that dunes line the lagoons, was seen in search summaries only.

Sizes. The mother is 44 px from snout to fluke tip, 3.4 px to the metre at 13 m, and stands 7 rows out of the water; the calf 17 to 19 px, about 5.5 m; her breath about 4 m high, the calf's 2.7 m.

Where it departs from them. The calf is somewhat longer than a newborn, so that its eye and flipper can be read. A resting whale shows less of herself: here eye and mouth stand clear of the water, and her reflection is only a broken patch. We see the whales from the side and the hearts from the front, where the shape shows. A heart of mist would not keep its shape for two seconds, and one so clean is rare. The pelicans are drawn two to three times as large as they would look at their distance, 17 px from bill to tail, so that the bill on the folded neck and the bent wings can be read. A pelican would hardly fly through a whale's breath on purpose; this one has fallen behind and takes the straight way.

New in the series here: the ramps mx_lagoondawn, mx_glasswater, mx_palesand, mx_saltbush, mx_pelican; the helpers `heart`, `mist`, `mother`, `flukes`, `lapping`, `double`, `rings`, `splash`, `pelicans` with VIEWS, `far_line`; `mirror` with a squeeze, a drop and a ceiling.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grey-whale-lagoon'
FRAMES, SPEED = 48, 200
META = {"title": "Whale Nursery", "category": "nature",
        "description": "A grey whale and her calf rest in a glassy desert lagoon in Baja California, pale dunes behind them. She breathes out a tall heart of mist; the calf tries, rolls over her back, tries again, and with a lift from below at last blows a small one of its own, just as three pelicans glide past. "
                       "#greywhale #bajacalifornia #mexico #pixelart"}
# the series' text pair for pale skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'mx_whalegrey': pk.make_ramp(['#1E2436', '#3C4658', '#66727E', '#94A0A2', '#C4C8BC', '#F2EEDA']),
    'mx_lagoondawn': pk.make_ramp(['#6C86B4', '#A2AECA', '#D8BCB6', '#E8CC9E', '#F4DEA8', '#FFF0CC']),
    'mx_pelican': pk.make_ramp(['#1E1A2C', '#443A44', '#76685F', '#A8967E', '#DCC89C', '#FFF6DC']),
    'mx_glasswater': pk.make_ramp(['#0C2E48', '#165066', '#2E7E86', '#6CAAA0', '#B8CCB0', '#F6EACC']),
    'mx_palesand': pk.make_ramp(['#6A5478', '#A4808E', '#D0A8A0', '#E8C8AA', '#F8E4C2', '#FFF8E8']),
    'mx_saltbush': pk.make_ramp(['#26343E', '#41544E', '#66745A', '#929870', '#C2BE92', '#EEE6C2']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
})
# drawn in quarter steps
FINE = ('mx_lagoondawn', 'mx_glasswater', 'mx_pearl',)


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

# shore: the far waterline; crest: how far the dunes rise above it; mum, calf, bird: the waterlines of the mother, of the calf when it lies on our side of her, and of the pelicans; high: how far above that the last pelican comes in; far, near: the water's step at the far shore and at the lower edge
PLAN = {
    True: dict(shore=15, mum=41, calf=50, bird=59, high=31, far=5.4, near=1.3, sky=[(0, 2.4), (6, 3.8), (12, 5.8)]),
    False: dict(shore=31, mum=50, calf=57, bird=64, high=26, far=4.8, near=.7, sky=[(0, 2.0), (12, 3.0), (22, 4.4), (31, 6.2)]),
}
MUM_X = 9                                                                      # the column of the mother's snout


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def mirror(T, B, w, k=.75, drop=1.5, reach=22, loose=5, top=10):
    """What is painted on B upside down in the water under the waterline w: the same ramp per pixel, a lower step, squeezed to k of its height; from `loose` rows down some rows are pushed aside by a column."""
    d = YY - w
    src = np.round(w - 1 - d / k).astype(int)
    push = np.where((d >= loose) & (_hash(YY, 3, 7) > .6), np.where(_hash(YY, 5, 7) > .5, 1, -1), 0)
    cols = np.clip(XX + push, 0, 63).astype(int)
    ok = (d >= 0) & (d <= reach) & (src >= 0)
    src = np.where(ok, src, 0)
    st, nm = B.step[src, cols], B.name[src, cols]
    for i, n in enumerate(B.names):
        m = ok & (st >= 0) & (nm == i)
        if m.any():
            T.put(m, n, np.maximum(.3, np.minimum(st, top) - drop))


# ---- sky, dunes and the still water
# crests of the dunes: (column, rows above the shore), farthest range first
RANGES = [
    (4.6, [(0, 4.2), (9, 5.2), (20, 4.4), (31, 5.6), (41, 4.4), (52, 5.4), (64, 4.6)]),
    (5.6, [(0, 2.0), (7, 3.2), (15, 5.0), (19, 5.4), (24, 3.6), (31, 1.8), (38, 2.4), (47, 4.2), (51, 4.4), (56, 2.8), (64, 1.6)]),
]


def smooth(pts):
    x = np.arange(N, dtype=float)
    v = np.interp(np.arange(-6, N + 6), [a for a, _ in pts], [b for _, b in pts])
    k = np.array([1, 2, 3, 4, 3, 2, 1], float)
    return np.convolve(v, k / k.sum(), 'same')[6:-6][:len(x)]


def backdrop(T, art):
    P = PLAN[art]
    s = P['shore']
    T.put(YY >= 0, 'mx_lagoondawn', whole(sky_steps(P['sky'], YY), 4))
    big = 1.35 if art else .92
    for tone, pts in RANGES:
        h = smooth(pts) * big
        slope = np.gradient(h)[None, :]
        top = s - np.round(h)[None, :]
        on = (YY >= top) & (YY < s)
        # the low sun stands at the left: slopes that rise to the right are lit, the lee sides lie in rose shade
        lit = np.clip(slope * 6.5, -2.4, 1.2)
        T.put(on, 'mx_palesand', whole(np.clip(tone + lit - .16 * (YY - top), 2.6, 7.4), 2))
    # salt bushes along the foot, in loose clumps, and the wet edge of the sand
    bush = vn(XX / 3.4, 0 * XX, 1.0, 12)
    T.put((YY == s - 1) & (bush > .58), 'mx_saltbush', 2.6)
    T.put((YY == s - 2) & (bush > .8), 'mx_saltbush', 4.0)


def water(T, art):
    """The lagoon: the dunes upside down under the far shore, then the sky's own light sinking into deep blue green toward us; a few long level strokes, no glitter."""
    P = PLAN[art]
    s = P['shore']
    d = YY - s
    on = d >= 0
    t = np.clip(d / (63.0 - s), 0, 1)
    tone = P['far'] + (P['near'] - P['far']) * t ** .6
    long_ = vn(XX / 13.0, YY * .9, 1.0, 31)
    tone = tone + np.where(long_ > .74, .5, 0) - np.where(long_ < .22, .5, 0)
    T.put(on, 'mx_glasswater', whole(tone, 4))
    src = np.clip(s - 1 - np.round(d / .8), 0, 63).astype(int)
    c = XX.astype(int)
    for r, drop in (('mx_palesand', 2.3), ('mx_saltbush', 1.0)):
        T.put(on & (d < (7 if art else 4)) & (T.name == T.index(r))[src, c], r, np.maximum(1.4, T.step[src, c] - drop))
    T.put(YY == s, 'mx_glasswater', 6.4)


# ---- the mother: rows her back stands above the water, column by column: the bowed head, the dip behind the blowholes, the highest point, the long fall; then water, and the last knuckle by itself
BACK = [1, 2, 3, 4, 4, 5, 5, 5, 5, 5, 4, 4, 4, 5, 6, 6, 7, 7, 7, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 1, 0, 0, 0, 1, 2, 1]
STOCK = {33: 4, 34: 4, 35: 4, 36: 3, 37: 3, 38: 3, 39: 2, 40: 1, 41: 0, 42: 0, 43: 0}          # the same end of her when the flukes are up
KNUCKLES = (26, 29, 32, 35)                                                    # low bumps behind the hump, where other whales have a fin
JAW = {0: 1, 1: 1, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 1}                   # the mouth: up from the tip, along, and down before the eye
LAP = '00000000000011111111111100000000000000000000'
WET = ((3, 3), (14, 2), (22, 4), (34, 3))                                       # short lights along the edge: (column, columns long)                          # where the water stands a row lower on her side
# barnacles in three uneven patches: (column, rows above the water, columns wide)
BARNACLES = [(2, 3, 3), (4, 4, 2), (6, 4, 1), (15, 6, 3), (14, 5, 5), (15, 4, 3), (20, 5, 1), (18, 3, 1), (26, 4, 2), (25, 3, 2)]


def mother(B, w, sink, up, blink=False):
    n = len(BACK)
    back = [STOCK.get(x, h) if up else h for x, h in enumerate(BACK)]
    for x, h in enumerate(back):
        soft = np.mean([back[min(max(x + i, 0), n - 1)] for i in range(-3, 4)])
        lean = (back[min(x + 2, n - 1)] - back[max(x - 2, 0)]) / 4.0
        if h <= sink:
            continue
        for k in range(sink + 1 - int(LAP[x]), h + 1):                         # k: rows above her resting waterline, so that her marks sink with her
            t = 5.9 - .7 * (soft - k) + .5 * np.clip(lean, -1, 1)
            t += 1.1 * (vn(x / 4.2 + 4, k / 2.2, 1.0, 71) - .5)
            B.dot(MUM_X + x, w - k + sink, 'mx_whalegrey', whole(np.clip(t, 2.4, 6.2), 2))

    def put(x, k, step):
        if sink < k <= back[x]:
            B.dot(MUM_X + x, w - k + sink, 'mx_whalegrey', step)
    for x, k, long_ in BARNACLES:
        for i in range(long_):
            put(x + i, k, 7.2 if (x * 2 + i + k) % 4 else 6.4)
    for x, k in JAW.items():
        put(x, k, 1.2)
    put(10, 2, .4 if not blink else 3.0)                                       # a small dark eye
    put(8, 5, .8), put(9, 5, 6.6), put(7, 5, 6.6)                              # the blowholes on the crown
    for x in KNUCKLES:
        put(x, back[x], 6.8), put(x + 1, back[x + 1], 3.0)


FLUKES = {1: ['LLL...LLL.', '.kLLLLkk..', '..kkkk....'],
          2: ['LL........LL', 'kLLL....LLLk', '.kkLLLLLLkk.', '...kkLLkk...', '....kkk.....', '...kkk......']}


def flukes(B, w, up):
    """Her flukes, lifted for balance while she pushes, on the end of the tail stock."""
    if up:
        B.sprite(FLUKES[up], MUM_X + (38 if up == 1 else 36), w - 1, dict(k=('mx_whalegrey', 3.4), L=('mx_whalegrey', 6.0)))


# ---- the calf, drawn looking left. L wet light, m skin, c cheek, d shade, k deepest, n blowhole, j mouth, e eye, B pale belly, g grooves of the throat, f flipper, F its lit edge
CALF = dict(L=('mx_whalegrey', 5.6), m=('mx_whalegrey', 2.6), c=('mx_whalegrey', 3.8), d=('mx_whalegrey', 1.8), k=('mx_whalegrey', 1.2), n=('mx_whalegrey', 0), j=('mx_whalegrey', .4), e=('mx_whalegrey', 0), B=('mx_whalegrey', 7.6), b=('mx_whalegrey', 5.6), g=('mx_whalegrey', 4.8), f=('mx_whalegrey', 1.6), F=('mx_whalegrey', 5.0))
POSES = {
    # afloat at her side
    'float': ['.....nLL.........',
              '..LLLmmmLLLL.....',
              '.LcccccmmmmmLL...',
              'LcccccemmmmmddL.L',
              'jjjjjcccmmdddd.kL'],
    # up on her back, whole and dry, a flipper hanging down her side
    'high': ['.....nLL...........',
             '..LLLmmmLLLL.......',
             '.LcccccmmmmmLL.....',
             'LcccccemmmmmmmLL.LL',
             'jjjjjcccmmmmmdddLL.',
             '.bbbbbbFfmddddd.kL.',
             '.......Fff.........'],
    # the last push: head up a little
    'push': ['....LnLL...........',
             '.LLLcccmLLLL.......',
             'LcccccmmmmmLL......',
             'jccccemmmmmmmLL..LL',
             'bjjjjccmmmmmmdddLL.',
             '..bbbbbFfmddddd.kL.',
             '.......Fff.........'],
    # nose up against her side, the eye ahead
    'climb': ['...LLnL.........',
              '.LLcccmL........',
              'LccccecmmL......',
              'jjjjcccmmmL.....',
              '.BBBBBcmmmmL....',
              '...ddBBmmmmmL...',
              '.....dFfmmmmmL..',
              '......Fffmmmmdd.',
              '......Ff.ddddddd'],
    # over the top: head first, the tail in the air
    'over': ['...............LL.LL',
             '................LL..',
             '.....nLLLLLL...LdL..',
             '..LLLmmmmmmmLLLmd...',
             '.LcccccmmmmmmmdF....',
             'LcccccemmmmdddF.....',
             'jjjjjcccmmddd.......',
             '.bbbbb..............'],
    # only head and back show behind her
    'peek': ['.....nLL.....',
             '..LLLmmmLL...',
             '.LcccccmmmLL.',
             'LcccccemmmmmL',
             'jjjjjcccmmmmm'],
    # rolling: on its side, one broad flipper up, the pale throat toward us
    'side': ['..........LF.......',
             '.........Lff.......',
             '.........Lff.......',
             '..LLLLLmLffLL......',
             '.LcccceccmmmmLL...L',
             'jjjjjccmmmmmmmddLL.',
             'BBggggBbbbbbbddd.LL',
             'BBBBggggBBBbbdd....',
             '.BBBBBBBBbb........'],
    # on its back: the pale belly up, the grooves running back from the chin, a flipper fallen to our side
    'belly': ['..BBBBBBBB........L',
              '.BggggBBBBBBB....L.',
              'BBBBggggBBBBBBBbdL.',
              'jjjjjcBBBBFbbbbdd.L',
              '.ccccceccFffmddd...',
              '..cccccmFfddd......'],
    # on over: the other side, the head already going down
    'over again': ['...........LLL......',
                   '......LLLLLmmmLLL..L',
                   '..LLLLmmmmmmmmmmdLL.',
                   '.LccccemmmmmmmddddLL',
                   'LcccccccBBBBBBBdd...',
                   'jjjjjjBBBBBBBb......',
                   '.BBggggBBB..........'],
}


# ---- the tale, by pose: (drawing, column of the snout, rows its foot stands above the mother's waterline, where: on our side of her, on her back, or behind her)
CALF_AT = {0: ('push', 24, 5, 'on'), 2: ('high', 24, 5, 'on'), 6: ('side', 24, 4, 'on'), 7: ('belly', 24, 3, 'on'), 8: ('over again', 23, -3, 'near'), 9: ('float', 23, 0, 'near'), 10: ('float', 22, 0, 'near'),
           17: ('climb', 25, 1, 'on'), 18: ('climb', 23, 3, 'on'), 19: ('over', 21, 5, 'on'), 20: ('over', 17, 4, 'behind'), 21: None, 22: ('peek', 21, 7, 'behind'), 24: ('peek', 21, 6, 'behind'), 25: ('peek', 21, 5, 'behind'), 26: ('high', 23, 3, 'on'), 27: ('high', 24, 4, 'on'), 29: ('push', 24, 5, 'on')}
SINK = {0: 0, 24: 1, 25: 2, 27: 1, 28: 0}
TAIL = {0: 0, 24: 1, 25: 2, 30: 1, 31: 0}
BLINK = {0: 0, 11: 1, 13: 0}


# ---- the breath. (pose: middle column, middle row above the mother's waterline, half width, half height, strength, how lopsided, how far torn)
BIG = {12: (0, 11, 2.0, 2.4, .7, 0, 0), 13: (0, 13, 4.0, 4.4, .85, 0, 0), 14: (0, 14, 5.6, 5.8, .9, 0, 0), 15: (0, 14.5, 6.0, 6.2, .8, 0, .15), 16: (1, 15, 6.4, 6.4, .5, 0, .4), 17: (2, 15.5, 6.8, 6.6, .22, 0, .7)}
SMALL = {29: (0, 14.5, 1.6, 1.6, .8, 0, 0), 30: (0, 16, 2.6, 2.6, .85, 0, 0), 31: (0, 17.5, 3.5, 3.4, .9, 0, 0), 0: (0, 18.5, 4.2, 4.0, .95, 0, 0), 1: (1, 19, 4.4, 4.2, .95, 0, 0), 2: (2, 19.5, 4.6, 4.4, .92, 0, 0), 3: (3, 20, 4.8, 4.6, .88, 0, .05), 4: (4, 20, 4.9, 4.7, .85, 0, .1), 5: (5, 20.5, 5.4, 4.9, .62, 0, .5), 6: (7, 20.5, 6.0, 5.0, .36, 0, .75), 7: (8, 21, 6.4, 5.2, .15, 0, .9)}
WONKY = {23: (0, 15.5, 2.2, 2.2, .8, .5, 0), 24: (0, 16.5, 3.6, 3.4, .72, .9, .1), 25: (1, 16.5, 4.0, 3.6, .46, 1.0, .4), 26: (2, 17, 4.4, 3.8, .2, 1.0, .7)}


def heart(cx, cy, a, b, skew, torn, seed=0):
    """How thick a heart of mist stands at each pixel, 0 to 1: full inside, soft at the rim; skew: one side small and low; torn: holes that open as it goes."""
    u = (XX - cx) / a
    u = u * np.where(u > 0, 1 + .75 * skew, 1.0)
    v = -(YY - cy) / b * np.where(XX > cx, 1 + .35 * skew, 1.0) + .18 + .25 * skew * (XX > cx)
    d = 1 - np.hypot(u, v * .92 - .62 * np.sqrt(np.abs(u)) + .1)
    k = np.clip(.42 + d * a * .5, 0, 1)
    k = k * (.74 + .4 * vn(XX / 2.0 + seed, YY / 2.0 + cy, 1.0, 45))
    if torn:
        k = k * np.clip(1 - 2.0 * torn * vn(XX / 1.9 + seed, YY / 1.9, 1.0, 44) - .3 * torn, 0, 1)
    return k


def mist(im, art, p, still_water):
    """The three breaths, laid over the finished picture, each with a faint double in the water."""
    w = PLAN[art]['mum']
    c = np.array(rgb('#FFF8E8'), float)
    for table, x in ((BIG, MUM_X + 8), (SMALL, 29), (WONKY, 26)):
        if p in table:
            dx, up, a, b, s, skew, torn = table[p]
            up -= 2.0 if table is BIG else 0                                  # her crown lies lower than the calf's
            if not art:
                up, a, b = (min(up, 13.4), min(a, 5.8), min(b, 5.4)) if table is BIG else (min(up, 16.2), a, min(b, 4.1))
            k = heart(x + dx, w - up, a, b, skew, torn)
            # shaded on the side away from the sun, so that it stands off pale water
            shade = np.clip((XX - x - dx) / a * .5 + (YY - w + up) / b * .4, 0, 1)
            col = c - shade[..., None] * np.array([46, 34, 14.0])
            k = np.round(k * 6) / 6 * s * (YY < w - 5) * (art | (YY > 27))
            im += (col - im) * k[..., None]
            r = np.round(heart(x + dx, w + up * .8, a, b * .8, 0, torn) * 4) / 4 * .16 * s * (YY > w + 6) * still_water
            im += (c - im) * r[..., None]
    # the first try: a puff like a hiccup
    puff = {15: (1.5, .95, 7), 16: (2.2, .7, 8.5), 17: (2.6, .3, 10)}.get(p)
    if puff:
        r, s, up = puff
        k = np.clip(1.3 - np.hypot(XX - 27.5, YY - PLAN[art]['calf'] + up) / r, 0, 1) * s
        im += (c - im) * (np.round(k * 5) / 5)[..., None]


# ---- the pelicans, drawn by hand, flying right. H pale head, Y its nape, e eye at the front of it, K bill, q its root, N folded neck, B back, b belly, W near wing, w its trailing edge, f far wing, P dark finger tips
BIRD = dict(H=('mx_pelican', 8.6), Y=('mx_pelican', 7.2), e=('mx_pelican', 0), N=('mx_pelican', 1.6), K=('mx_pelican', 5.5), q=('mx_pelican', 4.0), B=('mx_pelican', 2.8), b=('mx_pelican', 2.0), W=('mx_pelican', 4.0), w=('mx_pelican', 2.8), f=('mx_pelican', 2.6), P=('mx_pelican', .6))
VIEWS = {
    # the glide: the far wing a thin strip above the back, the near one forward to the wrist and back to the finger tips; the head drawn back on the folded neck, the long bill before it
    'glide': ['PPPff..............',
              '...Pffff...........',
              '......ff.YH........',
              '........YHHe.......',
              '....BBBBNNqKK......',
              '..BBBBBBBNNqKKK....',
              '....bbbPWNN..KKKKK.',
              '.....PwWWWWWW......',
              'PP.PPwwWWWWW.......',
              '.PPPwWWW...........',
              'PP.................'],
    # lower and flatter
    'low': ['PPPPfff............',
            '.....fff.YH........',
            '........YHHe.......',
            '....BBBBNNqKK......',
            '..BBBBBPWNNqKKK....',
            '....bPwWWWN..KKKKK.',
            'PP.PPwwWWWWWW......',
            '.PPPwWWWWW.........',
            'PP.................'],
    # a slow beat: up
    'up': ['PP.................',
           '.PP.P..............',
           '..PPwW.............',
           '...PwWW............',
           '....PwWW.YH........',
           '.....wWWYHHe.......',
           '....BBWWNNqKK......',
           '..BBBBBBBNNqKKK....',
           '....bbbbbNN..KKKKK.'],
    # and down
    'down': ['.........YH........',
             '........YHHe.......',
             '....BBBBNNqKK......',
             '..BBBBPWWNNqKKK....',
             '....bPwWWNN..KKKKK.',
             '.....PwWWW.........',
             '....PwWWW..........',
             '...PPwWW...........',
             '..PP.PW............',
             '.PP.PP.............'],
    # wet: feathers on end, the bill tossed up
    'shake': ['.................KK',
              'PP..P..........KK..',
              '.PPPff.......KK....',
              '...Pfff.YHHeK......',
              '.....ff.YHHKq......',
              '...BBBBBNNHN.......',
              '..B.BBBPWNN........',
              '....PwwWWWWW.b.....',
              'PP.PwwWWWW.........',
              '.PPPwW.............',
              'PP..P..............'],
    # dropping back to the water on bowed wings
    'sink': ['PP.................',
             '..PPff.............',
             '....Pfff.YH........',
             '........YHHe.......',
             '....BBBBNNqKK......',
             '..BBBBBPWNNqKK.....',
             '....bPwWWWN..KKK...',
             '.....PwWWWWWW..KK..',
             '..PPPwwWWWW........',
             '.PP.PwW............',
             'PP..P..............'],
}
# a line of them far off, before the dunes: nothing but wings
FAR = [(40, 0, ['P...PP', '.PPP..']), (50, 1, ['PP..P', '..PP.']), (59, 0, ['.P.PP.', 'P.P..P'])]


def far_line(T, s, p):
    """The line in the distance, two columns a pose: once around the picture in one loop."""
    for x0, low, rows in FAR:
        x = (x0 + 2 * p) % N
        for q in (x, x - N):
            T.sprite(rows, q, s - 2 + low, dict(P=('mx_pelican', 2.2)))


SPEED_X = 4                                                                    # columns a pose
# pose 0: column of the tail of each; the third has fallen behind and comes in higher, straight through the small heart, then drops into line
FIRST, SECOND, THIRD = 44, 21, -2
HEIGHT = {-9: 1.0, 7: .94, 8: .8, 9: .6, 10: .38, 11: .18, 12: .06, 13: 0}          # share of `high`
THIRD_VIEW = {-9: 'low', 6: 'shake', 8: 'sink', 12: 'glide', 14: 'low'}
BEATS_AT = ({21: 'up', 22: 'down'}, {4: 'up', 5: 'down'})                      # one slow wingbeat each


def pelicans(T, art, p):
    """The near ones with their doubles, on the face the third alone; returns where the third one is wet."""
    w = PLAN[art]['bird']
    wet = None
    for i, x0 in enumerate((FIRST, SECOND, THIRD)):
        if i < 2 and not art:
            continue
        for q in (p, p - BEATS):
            x = x0 + SPEED_X * q
            if not -19 <= x < N:
                continue
            up = 0
            view = 'low' if i == 1 else 'glide'
            if i == 2:
                up = int(round(at_pose(HEIGHT, q) * PLAN[art]['high']))
                view = at_pose(THIRD_VIEW, q)
                view = 'low' if view == 'glide' and not art else view
                if not art:                                                    # nothing of it above row 28 under the clock
                    up = min(up, w - 30 - len(VIEWS[view]))
            else:
                view = BEATS_AT[i].get(q % BEATS, view)
            B = Tones()
            B.sprite(VIEWS[view], x, w - 2 - up, BIRD)
            if up < 8 and art:                                                 # on the face their doubles lie below the picture
                mirror(T, B, w, .8, 2.0, 9, 3, 4.4)
            stack(T, B)
            if i == 2 and q in (6, 7, 8):
                wet = (q, x + 8, w - 7 - up)
    return wet


def drops(T, art, wet):
    """What the wet feathers throw off: a few drops that fall and are gone."""
    if wet:
        q, x, y = wet
        for dx, dy in {6: ((-6, -3), (-2, -5), (5, -4), (8, 2)), 7: ((-10, -1), (-5, 5), (1, -5), (6, 5)), 8: ((-13, 4), (-6, 6), (0, 4))}[q]:
            if art or y + dy >= 28:
                T.dot(x + dx, y + dy, 'mx_pearl', 8.6)


# ---- the water moved by the whales
def lapping(T, w, body, x0, lap=LAP):
    """Where skin meets water, and what stands of it in the water: no ruled line and no second body: a few short wet lights along the lapping edge, some shade between them, then a broken patch under the highest part and two or three loose level dashes."""
    cols = [x for x in range(N) if body[int(w) - 1, x]]
    if not cols:
        return
    for x in cols:
        low = int(w) + (lap[(x - x0) % len(lap)] == '1')
        lit = any(a <= x - x0 < a + n for a, n in WET)
        T.dot(x, low, 'mx_glasswater', 4.4 if lit else 1.4)
    for x in (cols[0] - 1, cols[-1] + 1):
        if 0 <= x < N:
            T.dot(x, w, 'mx_glasswater', 5.4)


def double(T, w, dashes):
    for x, d, n in dashes:
        T.lift((YY == w + d) & (XX >= x) & (XX < x + n) & T.isa('mx_glasswater'), -1.1)


def rings(T, cx, w, r, by, flat=3.2):
    """One slow ring on the water, thin and broken."""
    if r > 0:
        d = np.hypot(XX - cx, (YY - w) * flat) - r
        on = T.isa('mx_glasswater')
        T.lift(on & (np.abs(d) < 1.0) & (vn(XX / 3.0, YY * 1.3, 1.0, 81) > .3), by)
        T.lift(on & (np.abs(d + 2.2) < .9), -.4 * by)


SPLASH = {1: ['..o...o..', '.oo.o.oo.', 'oo.ooo.oo'], 2: ['.o......o.', '..o.oo...o', 'oo.ooooo.o'], 3: ['..o....o..', '.ooo.ooo..']}


def splash(T, x, w, k, name='mx_pearl'):
    if k in SPLASH:
        T.sprite(SPLASH[k], x, w, {'o': (name, 8.0 - .8 * k)})


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        water(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


# her double in the still water: (column, rows below the waterline, columns long)
DOUBLE = [(20, 2, 14), (23, 3, 4), (28, 3, 6), (18, 4, 5), (31, 4, 4)]


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    w, near = P['mum'], P['calf']
    T = still(art)
    rings(T, 34, near, {9: 9, 10: 13, 11: 17, 12: 21, 13: 25}.get(p, 0), 1.0)
    rings(T, 30, w - 3, {21: 10, 22: 15, 23: 20, 24: 25}.get(p, 0), .9)
    sink = at_pose(SINK, p)
    act = at_pose(CALF_AT, p)
    BIGONE = Tones()
    M, C = Tones(), Tones()
    mother(M, w, sink, at_pose(TAIL, p), bool(at_pose(BLINK, p)))
    flukes(M, w, at_pose(TAIL, p))
    if act:
        view, x, up, where = act
        C.sprite(POSES[view], x, (near if where == 'near' else w) - 1 - up, CALF)
        if where != 'near':
            C.step[YY >= w] = -1
        else:
            C.step[YY >= near] = -1
    if act and where == 'behind':
        stack(BIGONE, C)
        splash(BIGONE, 20, w - 9, {20: 1}.get(p))
    stack(BIGONE, M)
    if p == 21:
        splash(BIGONE, 19, w - 9, 2)
    if p == 22:
        splash(BIGONE, 17, w - 9, 3)
    if act and where == 'on':
        lies = C.step >= 0
        BIGONE.lift(shifted(lies, 0, 1) | shifted(lies, 1, 1), -1.6)            # its shade on her back
        stack(BIGONE, C)
    double(T, w, DOUBLE)
    lapping(T, w, BIGONE.step >= 0, MUM_X)
    stack(T, BIGONE)
    if act and where == 'near':
        double(T, near, [(x + 3, 1, 9), (x + 6, 2, 5)])
        lapping(T, near, C.step >= 0, x, '0')
        stack(T, C)
        splash(T, 27, near, {8: 1, 9: 2, 10: 3}.get(p))
    if not art:
        far_line(T, P['shore'], p)
    wet = pelicans(T, art, p)
    drops(T, art, wet)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, art, p, T.isa('mx_glasswater'))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'whale nursery')


if __name__ == '__main__':
    skies = {'lagoon dawn': [(y, pk.shade('mx_lagoondawn', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
