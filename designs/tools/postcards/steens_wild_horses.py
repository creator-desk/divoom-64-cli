"""steens-wild-horses: Steens Mountain at golden hour, from the Oregon series.

The picture. Out on the sagebrush desert east of Steens Mountain, looking west at its fault scarp: one long, level, steep wall that fills the whole width, its
crest nearly straight but for a few deep notches, snow streaked down its upper gullies. A low sun on the right gilds one side of each rib and leaves the
gullies violet. Between the wall and us lies flat silver-green sagebrush with yellow flowers and long blue shadows.

Something alive. Five wild horses gallop from left to right: a pinto and a bay near us, a buckskin, a black and a red roan beyond. A long plume of dust trails
behind them and glows gold against the wall's violet foot.

The story, once a loop (48 frames at 200 ms). Frame 0: the band fills the picture, its dust behind it. The horses run off at the right; the dust rolls, thins
and settles, and the desert lies quiet for a moment. Then the next band gallops in from the left and comes to the places of the first.

The gallop. Four hand-drawn moments (gathered, pushing off, stretched, landing) in two sizes. A horse goes six pixels a step, on every second frame; some step
on the even frames and the others on the odd, so no more than three move at once. The dust changes on the odd frames, by a small step of lightness at a time.

The face. The same wall stands lower, under plain soft sky; nothing at x 10-54 above row 28 changes.

The ramps `or_*` and the small painting helpers are those of the series' opener, gorge_wildflowers.py. New here, for others to copy: scarp (a long level
mountain wall), sagebrush, the galloping horses (BIG, MID), and puffs, dusty and dust (a plume left behind by movers).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'steens-wild-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Steens Mountain", "category": "nature",
        "description": "Wild horses gallop through green sagebrush below the long snowy wall of Steens Mountain at golden hour, with gold dust behind "
                       "them. #oregon #wildhorses #pixelart"}
TEXT = ('#4C0A2C', '#06325A')          # the series' day pair: a marionberry clock and a lake-blue date

# The series' ramps: those this picture uses, shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # snow: blue shade (0-2), ice blue (3-5), lilac-white (6), rose cream (7-8), cream (9-10)
    'or_snow': pk.make_ramp(['#4860A8', '#7896D0', '#AAC6E8', '#DCDEEE', '#FEE4CA', '#FFF8E2']),
    # balsamroot and other gold flowers: brown (0-1), ochre (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'or_gold': pk.make_ramp(['#58302A', '#9C5A1E', '#DC9212', '#FAC41E', '#FFE250', '#FFF6B4']),
    # the scarp's rock in low sun: violet shade (0-3), rose-brown (4-5), copper (6-7), gold (8-10)
    'or_steens_rock': pk.make_ramp(['#33306A', '#4E4684', '#7C5A88', '#B87C74', '#E8AE6C', '#FFDC98']),
    # sagebrush: blue shade (0-2), grey-green (3-4), silver-green (5-6), green-gold (7-8), pale gold (9-10)
    'or_steens_sage': pk.make_ramp(['#2C4068', '#42646A', '#648660', '#9CAA72', '#D6C87E', '#FFEBAC']),
    # dust with the sun in it: violet-brown (0-2), copper (3-4), amber (5-6), gold (7-8), cream (9-10)
    'or_steens_dust': pk.make_ramp(['#6C5484', '#A87878', '#DC9E62', '#F6C064', '#FFDC8A', '#FFF4CC']),
})
FINE = ('or_sky',)                     # ramps laid in quarter steps; the others in half steps


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.90, -0.44)                   # toward the sun: low on the right, as in the whole series


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def flecks(on, least):
    """The mask without its patches of fewer than `least` joined pixels."""
    out, seen = on.copy(), np.zeros((N, N), bool)
    for y, x in zip(*np.nonzero(on)):
        if seen[y, x]:
            continue
        patch, todo = [], [(y, x)]
        seen[y, x] = True
        while todo:
            b, a = todo.pop()
            patch.append((b, a))
            for q in ((b + 1, a), (b - 1, a), (b, a + 1), (b, a - 1)):
                if 0 <= q[0] < N and 0 <= q[1] < N and on[q] and not seen[q]:
                    seen[q] = True
                    todo.append(q)
        if len(patch) < least:
            for q in patch:
                out[q] = False
    return out


# ---- the place

def scarp(T, line, foot, spurs, gully, strata, seed=0, lit=7.2, shade=2.2):
    """A fault scarp: one long steep wall from its crest (column, row) down to row `foot`. Snow lies along the whole crest; out of it stand buttresses of bare
    rock that start as points at unlike heights, widen downward and run together, so that the snow between them ends in tapering tongues. spurs, by hand from
    left to right: (column of the point, rows below the crest, pixels it widens a row to the left and to the right, lean of its ridge in columns a row). The flank toward the sun is
    lit, the other violet. gully: how many rows below the crest thin snow still lies where two buttresses meet. strata: (rows below the crest, how much
    darker) of the level lava beds that run right across and hold the wall together. Returns the mask of the sunny flanks."""
    top = np.round(np.interp(XX, *zip(*line)))
    level = float(np.median(top))
    on = (YY >= top) & (YY <= foot)
    d = YY - level
    high, side = [], []
    for i, (x0, r0, wl, wr, lean) in enumerate(spurs):
        x = x0 + lean * (d - r0) + 1.8 * (vn(YY, 0 * YY, 2.6, seed + 7 * i) - 0.5)
        wide = np.where(XX < x, wl, wr) * (0.8 + 0.4 * vn(YY, XX * 0.3, 2.0, seed + 50 + i))
        high.append(d - r0 - np.abs(XX - x) / wide)
        side.append(XX >= np.round(x))
    high = np.array(high)
    best = np.argmax(high, axis=0)
    ranked = np.sort(high, axis=0)
    sunny = np.take_along_axis(np.array(side), best[None], axis=0)[0]
    sunny = flecks(sunny, 12)
    sunny = ~flecks(~sunny, 12)
    deep = ranked[-1]
    rock = np.where(sunny, lit - 0.07 * d, shade + 0.06 * d)
    for rows, dark in strata:                                                # each bed wanders by a row and breaks off here and there
        bed = np.round(rows + 1.6 * (vn(XX, 0 * YY + rows, 7.0, seed + 13) - 0.5)) == np.round(d)
        rock = rock - dark * (bed & (vn(XX, 0 * YY + rows, 5.0, seed + 14) > 0.3))
    rock = rock + 1.1 * (vn(XX + 0.3 * YY, YY * 0.6, 2.2, seed + 11) - 0.5)
    T.put(on, 'or_steens_rock', whole(np.clip(rock, 0.8, 8.4), 2))
    thin = (ranked[-1] - ranked[-2] < 1.1) & (d < gully + 5 * (vn(XX, 0 * YY, 6.0, seed + 4) - 0.5))
    snow = on & ((YY < top + 1) | (deep < 0) | thin)
    snow = on & flecks(snow, 9)
    snow = on & ~flecks(on & ~snow, 6)
    white = np.where(sunny, 7.9 - 0.06 * d, 2.4 + 0.10 * d)
    T.put(snow, 'or_snow', whole(np.where(YY < top + 1, 8.6, white), 2))
    return sunny


def fans(T, line, foot, sunny, seed=0):
    """Where the wall runs out into the plain: low brushy fans under a ragged line, with the wall's own light and shade dying away in them."""
    top = np.interp(XX, *zip(*line)) + 2.0 * (vn(XX, 0 * YY, 2.2, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    t = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
    s = np.where(sunny, 5.6 - 1.0 * t, 2.8 + 1.6 * t) + 1.0 * (vn(XX, YY * 0.7, 2.4, seed + 1) - 0.5)
    T.put(on, 'or_steens_sage', whole(np.clip(s, 1, 8), 2))


# one sagebrush by its size, lit from the right: letters are steps of the sage's ramp (j: 0 to s: 9), the last row its shade, reaching away from the sun
SAGE = {1: [['oq'], ['np']],
        2: [['..pq', '.nor', 'klmm'], ['.oq', 'moq', 'kll']],
        3: [['...pqr.', '.mnooqr', 'klmnnpq', 'kkllm..'], ['..oq...', '.mnp.qr', 'klmnoqr', 'kkllmm.']],
        4: [['....pq.qr..', '..nopqrqsr.', '.mnonopqpqr', 'klmmnoopnpq', 'kklllmmn...'], ['...oq..pr..', '..moprnpqs.', '.lmnopoqrqr', 'klmmnnooppq', '.kklllmm...']]}


def sagebrush(T, hor, rows, quiet=(), seed=3):
    """The plain from row `hor` down: combed silver-green ground and rounded sagebrush on a jittered lattice, 2 px wide far off and 8 px near us, each with
    its shade lying toward the left. rows: (row, size, spacing across); quiet: (first row, last row, share of brush kept) where the horses run."""
    d = (YY - hor) / (N - hor)
    swell = vn(XX * 0.35 + 0.5 * YY, YY * 0.8, 4.0, seed) - 0.5
    tuft = vn(XX, YY * 0.5, 1.1, seed + 1) - 0.5                                   # short upright blades, so that the plain is never level like water
    T.put(YY >= hor, 'or_steens_sage', whole(np.clip(3.5 - 0.3 * d + 1.2 * swell + 1.5 * tuft, 2, 8), 2))
    rnd = np.random.RandomState(seed)
    for r, size, gap in rows:
        x = -rnd.uniform(0, gap)
        while x < N:
            keep = min([q for a, b, q in quiet if a <= r <= b] or [1.0])
            kind = SAGE[size][rnd.randint(2)]
            y, use = r + rnd.randint(-1, 2), rnd.uniform() < keep
            if use:
                for j, row in enumerate(kind):
                    for i, ch in enumerate(row):
                        if ch != '.' and y - len(kind) + 1 + j >= hor:
                            T.dot(x + i, y - len(kind) + 1 + j, 'or_steens_sage', 'jklmnopqrs'.index(ch))
            x += gap * rnd.uniform(0.7, 1.4)


def flowers(T, spots):
    """Yellow flowers in the brush: loose heads of one or two pixels at unlike heights, dark leaf under each. spots: (column, row, how many)."""
    for x, y, many in spots:
        for i, j, wide in [(0, 0, 2), (3, 1, 1), (4, -1, 2), (-3, 1, 1), (7, 1, 1)][:many]:
            for q in range(wide):
                T.dot(x + i + q, y + j, 'or_gold', (6.6, 8.6)[q] if wide > 1 else 7.6)
            T.dot(x + i, y + j + 1, 'or_steens_sage', 1.6)


# ---- the horses, by hand, facing right. B coat, L back in the light, P second colour of a pinto, D belly in shade, H head, l brow in the light, h muzzle, e ear,
# m mane, t tail, K near leg, F far leg

BIG = {
    'gather': ['............m.e...',
               '..........mmmHl...',
               '.........mmBBHHl..',
               '.tt.....mmBBBHHHh.',
               'tttLLLLLLBBBB..hh.',
               'tt.BBBBBBBBBBL....',
               'tt.BBBBBBBBBBL....',
               't..BBBBBBBBBB.....',
               '...BBDDDDDBB......',
               '....BKF..FKK......',
               '.....KKFF..KK.....',
               '......KKF.KK......',
               '.......K.KK.......'],
    'push': ['.............m.e..',
             '...........mmmHl..',
             '..........mmBBHHl.',
             '.........mmBBBHHHh',
             '.ttLLLLLLBBBBB..hh',
             'ttBBBBBBBBBBBL....',
             'tt.BBBBBBBBBBL....',
             't..BBBBBBBBBBKK...',
             '..BBBDDDDDFF..KK..',
             '..BKF......FF.K...',
             '..KK.FF.....F.....',
             '.KK...FF..........',
             '.K................'],
    'stretch': ['..................',
                '.............m.e..',
                '..........mmmmHHl.',
                't.......mmmBBBHHHl',
                'tttLLLLLmBBBBB.HHh',
                '.ttBBBBBBBBBBL..hh',
                '...BBBBBBBBBBL....',
                '..BBBBBBBBBBBB....',
                '..BBBDDDDDBBBKK...',
                '.KKFF......FFFKKK.',
                'KK..FF........FFKK',
                'K.....F..........F'],
    'land': ['..................',
             '.............m.e..',
             't..........mmmHHl.',
             'ttt......mmmBBHHHl',
             '.ttLLLLLmmBBBB.HHh',
             '..BBBBBBLBBBBL..hh',
             '..BBBBBBBBBBBL....',
             '..BBBBBBBBBBB.....',
             '.BBBDDDDDBBBB.....',
             'KKFF......FKK.....',
             '.KKFF......FKK....',
             '..K.........FK....',
             '............FK....'],
}
MID = {
    'gather': ['..........me..',
               '........mmHl..',
               '.......mmBHHl.',
               '.tt...mmBBBHHh',
               'tt.LLLLLBBB.h.',
               't.BBBBBBBBL...',
               't.BBBBBBBB....',
               '..BBDDDDBB....',
               '...BKF.FKK....',
               '....KKF..K....',
               '.....KK.KK....'],
    'push': ['...........me.',
             '.........mmHl.',
             '........mBBHHl',
             '.......mBBB.Hh',
             '.ttLLLLBBBB..h',
             'ttBBBBBBBBL...',
             't.BBBBBBBBKK..',
             '.BBBDDDDFF.K..',
             '.BKF.....F....',
             '.KK.FF........',
             'KK............'],
    'stretch': ['..............',
                '..........me..',
                '........mmHHl.',
                't.....mmBBHHHl',
                'ttLLLLmBBBB.Hh',
                '.tBBBBBBBBL..h',
                '..BBBBBBBBL...',
                '.BBBDDDDBBKK..',
                'KKFF....FFFKK.',
                'K..FF......FFK'],
    'land': ['..............',
             '..........me..',
             't.......mmHHl.',
             'tt....mmBBHHHl',
             '.tLLLLmBBBB.Hh',
             '..BBBBBBBBL..h',
             '.BBBBBBBBBB...',
             '.BBBDDDDBBB...',
             'KKFF....FKK...',
             '.KKF.....FK...',
             '.........FK...'],
}
STRIDE = ('gather', 'push', 'stretch', 'land')
COAT = {
    'bay': dict(B='#984428', L='#D88444', H='#984428', l='#E88C50', h='#4A2634', m='#3A2438', t='#3A2438', e='#5A2A2A', D='#6C3230', K='#563246', F='#684254'),
    'black': dict(B='#423A60', L='#8E7C92', H='#423A60', l='#9C8894', h='#2C2648', m='#2C2648', t='#2C2648', e='#2C2648', D='#322B50', K='#383054', F='#4C4468'),
    'buckskin': dict(B='#DC9E4C', L='#FFE29C', H='#DC9E4C', l='#FFE29C', h='#54384A', m='#4A2E42', t='#4A2E42', e='#6A4038', D='#A8703C', K='#50344A', F='#684A54'),
    'roan': dict(B='#C27878', L='#F4B69C', H='#943E3E', l='#E88E6C', h='#5C2C3A', m='#7A3038', t='#7A3038', e='#7A3038', D='#985C6C', K='#743848', F='#7E5064'),
    'pinto': dict(B='#EEDACA', L='#FFF2DC', H='#A04C28', l='#F0A45C', h='#FFEEDA', m='#5A2A2A', t='#D4B8B4', e='#6A3028', D='#A48CB0', K='#DCC4C0', F='#8E7CA0', P='#A04C28', p='#E89850', q='#783C3C'),
}
# the pinto's brown patches: columns of the body (from the withers back) by rows below the back
PATCH = {'BIG': [(3, 0), (4, 0), (5, 0), (6, 0), (3, 1), (4, 1), (5, 1), (6, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (3, 3), (4, 3), (5, 3), (10, 0), (11, 0), (9, 1), (10, 1), (11, 1), (10, 2), (11, 2), (12, 2), (10, 3), (11, 3), (12, 3)]}


def horse(size, pose, coat, x, foot):
    """One horse as {(column, row): colour}: x the column of its tail's tip, foot the row of the ground."""
    rows, ink = size[pose], COAT[coat]
    lift = {'gather': 1, 'push': 0, 'stretch': 0, 'land': 0}[pose]
    out = {}
    back = next(j for j, r in enumerate(rows) if 'LLLL' in r)
    top = foot - len(rows) + 1 - lift
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[x + i, top + j] = ink[ch]
    if coat == 'pinto':
        for i, j in PATCH['BIG']:
            ch = rows[back + j][i]
            if ch in 'BLD':
                out[x + i, top + back + j] = ink[{'B': 'P', 'L': 'p', 'D': 'q'}[ch]]
    return out


# ---- the plan

STEP, STEPS = 6, FRAMES // 2
LAP = STEP * STEPS                     # a horse comes back to its own place after one loop

PLAN = {
    True: dict(
        sky=[(0, 0.4), (5, 1.4), (9, 2.6), (14, 3.8)], clouds=[(9, 17, 2, 5.2), (4, 24, 3, 7.0), (20, 31, 4, 6.0), (0, 8, 4, 5.4), (47, 56, 4, 5.2), (41, 60, 5, 7.0), (36, 45, 6, 5.6), (57, 63, 6, 6.0)],
        crest=[(-1, 9.4), (6, 9), (11, 10), (13, 12.6), (16, 13.4), (18, 10.4), (23, 9), (33, 8.6), (41, 9.4), (43, 10.6), (45, 14.6), (47, 14.2), (49, 10), (54, 8.6), (65, 9)],
        spurs=[(1, 4, 0.8, 0.6, -0.10), (7.5, 1.6, 0.5, 0.8, 0.12), (15, 7, 0.6, 0.5, -0.1), (20.5, 2.4, 0.7, 0.5, -0.16), (28, 4.6, 0.5, 0.7, 0.1), (34, 1.4, 0.6, 0.5, -0.06), (41, 5.4, 0.6, 0.5, -0.14),
               (49.5, 2.2, 0.5, 0.8, 0.1), (60.5, 3.2, 0.8, 0.7, 0.1)],
        strata=[(6, 0.5), (11, 0.6)], gully=15, wall_foot=31,
        fans=[(-2, 27), (5, 25.6), (13, 28.6), (20, 27), (28, 28.6), (36, 26.4), (46, 29), (55, 26), (66, 28.4)], hor=32,
        brush=[(33, 1, 3.4), (35, 1, 4), (38, 2, 5.5), (41, 2, 8), (45, 2, 9), (49, 3, 13), (54, 3, 15), (63, 4, 15)], quiet=[(42, 58, 0.5)],
        flowers=[(5, 36, 1), (23, 35, 1), (36, 34, 2), (51, 34, 1), (61, 51, 2), (3, 48, 3), (44, 60, 1), (6, 60, 3), (24, 61, 3), (39, 60, 3), (55, 61, 3)],
        band=[dict(x=14, foot=45, size=MID, first=1, coat='roan', odd=1), dict(x=47, foot=44, size=MID, first=3, coat='black', odd=1), dict(x=31, foot=47, size=MID, first=0, coat='buckskin', odd=0),
              dict(x=42, foot=56, size=BIG, first=2, coat='bay', odd=1), dict(x=21, foot=58, size=BIG, first=2, coat='pinto', odd=0)],
        dust=1.0, climb=17.0, dust_top=13),
    False: dict(
        sky=[(0, 1.1), (16, 1.2), (24, 1.8), (32, 3.2)], clouds=[],
        crest=[(-1, 28.4), (6, 28), (11, 28.8), (13, 31), (16, 31.4), (18, 29), (23, 28), (33, 27.6), (41, 28.4), (43, 29.6), (45, 32.6), (47, 32.4), (49, 29), (54, 27.6), (65, 28)],
        spurs=[(1, 4, 1.0, 0.8, -0.2), (8, 1.4, 0.8, 1.2, 0.3), (19, 2.4, 1.1, 0.8, -0.35), (25, 4.4, 0.8, 0.9, 0.3), (34, 1.4, 1.1, 0.9, -0.3), (41, 4.6, 0.9, 0.8, -0.2),
               (50, 1.8, 0.8, 1.2, 0.3), (61, 2.4, 1.2, 1.1, 0.2)],
        strata=[(5, 0.5)], gully=7, wall_foot=42,
        fans=[(-2, 39.6), (5, 38.6), (13, 41), (20, 39.6), (28, 41), (36, 39), (46, 41.4), (55, 38.8), (66, 40.6)], hor=43,
        brush=[(44, 1, 3.4), (46, 1, 4), (48, 2, 6), (52, 2, 9), (56, 3, 13), (65, 4, 15)], quiet=[(50, 60, 0.5)],
        flowers=[(5, 46, 1), (22, 45, 1), (37, 45, 1), (62, 46, 1), (61, 53, 2), (3, 53, 2),  (6, 62, 2), (24, 63, 2), (39, 62, 2), (55, 63, 2)],
        band=[dict(x=14, foot=50, size=MID, first=1, coat='roan', odd=1), dict(x=47, foot=49, size=MID, first=3, coat='black', odd=1), dict(x=31, foot=51, size=MID, first=0, coat='buckskin', odd=0),
              dict(x=42, foot=59, size=BIG, first=2, coat='bay', odd=1), dict(x=21, foot=61, size=BIG, first=2, coat='pinto', odd=0)],
        dust=0.85, climb=10.0, dust_top=28),
}


def slot(k, odd):
    """The steps a horse has taken by frame k: each steps on every second frame, some on the even ones and the others on the odd."""
    return (k + 1 - odd) // 2


def place(H, n):
    """A horse's column at step n; it comes round again LAP pixels behind."""
    x = H['x'] + n * STEP
    return (x + 24) % LAP - 24


AGES = 11                              # steps that a puff of dust lives


def puffs(P, n):
    """The puffs of dust hanging at step n, oldest first: (column, row of the middle, half width, half height, strength, age 0..1). Each step of each horse
    leaves one where its hooves were; it stays there, swells, climbs and thins."""
    out = []
    for i, H in enumerate(P['band']):
        for age in range(AGES):
            x = H['x'] + (n - age) * STEP
            x = (x + 24 + age * STEP) % LAP - 24 - age * STEP
            j, t = (n - age) % STEPS, age / (AGES - 1)
            big = P['dust'] * len(H['size']['push'][0]) / 16 * (0.75 + 0.5 * _hash(j, i, 5))
            rx, ry = (2.8 + 5.4 * t ** 0.7) * big, (2.2 + 4.2 * t ** 0.7) * big
            cy = H['foot'] - 0.7 * ry - P['climb'] * t ** 0.8 * (0.35 + 1.0 * _hash(j, i, 8))
            out.append((x + 1.5 + 3 * (_hash(j, i, 11) - 0.5), cy, rx, ry, (0.1, 0.3, 0.6, 0.9, 1, 1, 0.9, 0.75, 0.55, 0.35, 0.2)[age], t))
    return sorted(out, key=lambda q: -q[5])


def dusty(im, P, n):
    """The picture with the dust of step n over it. A puff is a ball with the sun behind it: cream along its crown, gold inside, copper below. Thick dust is
    the dust's own ramp and thin dust one of two mixes, so that billows keep an edge."""
    thick, tone = np.zeros((N, N)), np.full((N, N), 6.0)
    for x, y, rx, ry, much, t in puffs(P, n):
        rag = 1 + 0.6 * (vn(XX + 7 * x, YY, 2.6, 41) - 0.5)
        u, v = (XX - x) / (rx * rag), (YY - y) / (ry * rag)
        q = np.sqrt(u ** 2 + v ** 2)
        s = 5.9 + 3.0 * np.clip(0.5 * u - 1.0 * v, -1, 1) - 0.7 * t
        a = np.clip(2.6 * (1 - q), 0, 1) * much * np.clip((YY - P['dust_top']) / 3.0, 0, 1)
        tone = np.where(a > 0.4 * thick, tone + (s - tone) * np.clip(a * 1.5, 0, 1), tone)
        thick = np.maximum(thick, a) + 0.18 * np.minimum(thick, a)
    w = np.select([thick > 0.72, thick > 0.45, thick > 0.2], [0.92, 0.62, 0.3], 0.0)[..., None]
    return im * (1 - w) + colours('or_steens_dust', whole(np.clip(tone, 3.4, 9.2), 1)) * w


_DUST = {}


def dust(art, k):
    """The ground with its dust at frame k. It changes on the odd frames only, and no pixel by more than 11 L* at a time."""
    if art not in _DUST:
        base, P = still(art)[0], PLAN[art]
        want = [dusty(base, P, n) for n in range(STEPS)]
        now = want[0]
        for _ in range(2):
            laid = []
            for w in want:
                gap = np.abs(np.diff(pk.lightness([now, w]), axis=0)[0])
                now = now + (w - now) * np.minimum(1, 11 / np.maximum(gap, 1e-6))[..., None]
                laid.append(now)
        _DUST[art] = laid
    return _DUST[art][(k + 1) // 2 % STEPS]


_STILL = {}


def still(art):
    """Everything that never moves: sky, wall, fans, plain."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        for x0, x1, y, step in P['clouds']:                   # thin high streaks of cloud with the sun in them
            T.put((YY == y) & (XX >= x0) & (XX <= x1), 'or_sky', step)
        sunny = scarp(T, P['crest'], P['wall_foot'], P['spurs'], P['gully'], P['strata'], seed=6)
        fans(T, P['fans'], P['hor'], sunny, seed=12)
        sagebrush(T, P['hor'], P['brush'], P['quiet'])
        flowers(T, P['flowers'])
        uncross(T, 9)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = im, T
    return _STILL[art]


def frame_at(k, art):
    P, base = PLAN[art], still(art)[0]
    im = dust(art, k).copy()
    herd = []
    for H in P['band']:
        n = slot(k, H['odd'])
        x = place(H, n)
        if 4 - len(H['size']['push'][0]) <= x < N - 3:         # no lone scrap of a muzzle or a tail at the edge
            herd.append((H, x, horse(H['size'], STRIDE[(n + H['first']) % 4], H['coat'], x, H['foot'])))
    for H, x, _ in herd:                                       # long blue shade on the ground, thrown away from the sun
        w = len(H['size']['push'][0])
        on = (np.abs(XX - (x + w * 0.22)) / (0.62 * w)) ** 2 + (np.abs(YY - H['foot'] - 0.3 - 0.06 * (x + w * 0.2 - XX)) / 1.3) ** 2 <= 1
        on &= np.abs(im - base).sum(-1) < 24                    # none on the dust itself
        im[on] = im[on] * 0.5 + colours('or_steens_sage', np.array(0.8)) * 0.5
    for H, x, px in sorted(herd, key=lambda q: q[0]['foot']):
        for (a, b), c in px.items():
            if 0 <= a < N and 0 <= b < N:
                im[b, a] = rgb(c)
    return im


def joined(fr):
    """Where one horse's tail leaves a pixel a frame before the next one's nose reaches it, the ground would blink there: the pixel keeps the colour
    of the frame before instead."""
    weights = np.array([0.299, 0.587, 0.114])
    L, count, zero = pk.lightness(fr), 0, 0
    for y in range(N):
        for x in range(N):
            peaks = pk._peaks(L[:, y, x], 8.0)
            quick = len(peaks) > 1 and any(b - a < 3 for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]))
            if not quick and not pk._flickers(fr[:, y:y + 1, x:x + 1] @ weights, SPEED / 1000.0, pk.FLICKER_DELTA, pk.FLICKER_SECONDS):
                continue
            for k in range(1, FRAMES):
                a, b, c = L[k - 1, y, x], L[k, y, x], L[(k + 1) % FRAMES, y, x]
                if min(abs(b - a), abs(c - b)) > 5 and (b - a) * (c - b) < 0:
                    fr[k, y, x], L[k, y, x] = fr[k - 1, y, x], a
                    count += 1
    print('joined:', count, 'pixel-frames')
    return fr


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = joined(np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'band')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = {c for coat in COAT.values() for c in coat.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
