"""salt-plains-shorebirds: avocets and a stilt feed on the flooded Great Salt Plains of Oklahoma at dawn, the seventh design of the Oklahoma series.

The picture. We stand low among the birds on a white salt flat under a shallow sheet of water. A black-necked stilt, black above and white below, stands tall on long pink legs in front of the last
storm; to its left an American avocet with a rust-orange neck sweeps its upturned bill through the water, and a smaller one stands beyond on the right. The flat runs to a dead-level horizon.
A long slate-blue bank of cloud with peach-lit heads leaves across the sky, one curtain of rain hanging far off at the left, and clear gold opens under it. The water mirrors all of it, broken by bars of bare salt.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: quiet. The avocet takes three steps, its bill swinging far and near, a small ring at each foot; it lifts its head,
looks back, turns and feeds its way home. A breath of wind ruffles one band of the mirror as it crosses. Then the stilt lifts one leg, looks up and behind it, and lowers it. The rain drifts two pixels and back.

The face. Plain soft sky lies behind the clock and the date; the cloud is a lower, longer bank and every bird stands below row 28.

Helpers worth copying: BIRDS and bird (a wading bird from a drawn body and head, with legs laid from its hips to feet that keep their own panel columns), walk (a walk out, a turn and a walk back that ends
on the first stance), bank (a cloud bank in planes by depth below its skyline), rain, mirror, salt (bars by hand), reflect (a broken reflection that leaves out the bill and stops at bare salt), breath, ring.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salt-plains-shorebirds'
FRAMES, SPEED = 48, 200
META = {"title": "Great Salt Plains", "category": "nature",
        "description": "Avocets and black-necked stilts feed at dawn on the flooded white flats of the Great Salt Plains in Oklahoma as the last "
                       "storm cloud leaves. #oklahoma #avocet #pixelart"}
# the series' day and sunset pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps used here (from tallgrass_bison.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # salt flat and shallow water over it: slate-violet (0-2), lilac-blue (3-5), pearl (6), rose cream (7-8), white (9-10)
    'ok_salt': pk.make_ramp(['#4C5A92', '#7A8ABA', '#A8B4D4', '#D6D0DE', '#F6E0D2', '#FFF8E6']),
})
FINE = ('ok_sky',)          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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


# ---- the sky, the storm and the water

def bank(T, top, base, tones, seed=0, bumps=()):
    """One long bank of storm cloud, painted in broad planes by depth below its own skyline. top, base: hand-laid (column, row) lines; tones: (depth, step) pairs from the lit rim down;
    bumps: (column, half width, rows) of unlike heads that swell its top."""
    a = curve(top, XX)
    for x, w, up in bumps:
        a = a - up * np.sqrt(np.clip(1 - ((XX - x) / w) ** 2, 0, 1))
    a, b = np.round(a), np.round(curve(base, XX))
    on = (YY >= a) & (YY <= b)
    d = YY - a + 1.6 * (vn(XX, YY, 7.0, seed) - 0.5) * (YY > a)
    s = np.full((N, N), float(tones[-1][1]))
    for deep, step in reversed(tones[:-1]):
        s = np.where(d < deep, step, s)
    sun = np.clip(1 - (XX + 0.8 * (YY - a) - 6) / 64, 0, 1)                           # the sunny end is warmer
    s = s + np.where(s > 4.5, 1.2 * (sun - 0.5), 0)
    T.put(on, 'ok_storm', whole(np.clip(s, 0.5, 9.6), 2))
    return on


def rain(T, cloud, P, shift):
    """The far curtain of rain below the cloud's base: one width and one strength down to the horizon, in two flat tones of the cloud with a soft lilac edge."""
    x0, x1, lean, deep = P['rain']
    H = P['horizon']
    x = XX - shift - np.round(lean * (YY - H))
    edge = np.minimum((x - x0), (x1 - x)) + 1.4 * (vn(x, 0 * YY, 2.2, 5) - 0.5)
    on = (YY < H) & ~cloud & np.maximum.accumulate(cloud, axis=0)      # only under the base
    fall = np.clip((YY - H + 9) / 9, 0, 1)                     # dark where it hangs from the cloud, paler toward the ground
    T.put(on & (edge > 0), 'ok_storm', 5.0 + 0.6 * fall)
    T.put(on & (edge > 1.2), 'ok_storm', whole(deep + 1.6 * fall, 2))


def mirror(im, P):
    """The sheet of water: what stands above turned over in it, on the salt's own ramp by brightness so that gold and slate never go khaki. Returns the step of every pixel."""
    H = P['horizon']
    d = YY - H
    up = np.clip(H - 1 - d, 0, N - 1).astype(int)
    slip = np.round(1.3 * np.clip(d / 8, 0, 1) * np.sin(np.floor(YY / 2) * 2.4 + 1))
    col = np.clip(XX + slip, 0, N - 1).astype(int)
    g = (im @ np.array([0.299, 0.587, 0.114]))[up, col] / 255
    s = np.interp(g, [0.20, 0.40, 0.52, 0.66, 0.80, 0.90], P['tones'])
    return s - P['near_dark'] * np.clip((d - 5) / 14, 0, 1) + 0.9 * (vn(XX * 0.14, YY, 1.1, 3) - 0.5) * np.clip(d / 4, 0, 1)


def salt(T, bars, wet):
    """Bars of bare salt that break the water, laid by hand: {row: [(from column, to column), ...]}. White, a little duller far off, with lilac shade in the water right under each.
    wet: the mask of open water, from which they are taken."""
    top = min(bars)
    for row, runs in sorted(bars.items()):
        for a, b in runs:
            on = (YY == row) & (XX >= a) & (XX <= b)
            T.put(on, 'ok_salt', 8.8 if row < top + 4 else 9.4)
            wet &= ~on
            if row > top + 4:
                under = (YY == row + 1) & (XX >= a) & (XX <= b + 1) & wet
                T.put(under, 'ok_salt', 4.0)


# ---- the birds. Letters: k black, w white, v its lilac shade, o r R rust in light, plain and shade, b bill, e eye

INK = dict(k='#1B1736', w='#FFF8EA', v='#C9C4E2', o='#F09048', r='#CE6230', R='#97402E', b='#15122C', e='#15122C')
LEG = {'avocet': ('#2A3A6E', '#43558E'), 'far avocet': ('#D2DCF2', '#AAB8DE'), 'stilt': ('#F0487A', '#B83468')}
# all face left. Each: rows of head and body, the two hip columns, (near, far)
BIRDS = {
    'A': dict(kind='avocet', hips=(9, 11), legs=7, poses={
        'up': ['......ooo...........',
               '.....oorrr..........',
               'bb..oorerrR.........',
               '..bbborrrR..........',
               '.......orR..........',
               '.......orrR.........',
               '.......owrrRkkk.....',
               '......wwwrrwkkkkk...',
               '......wwwwwwwkkkkk..',
               '......wwwwwkkwwwwwkk',
               '......vwwwwwkkkkkkkk',
               '.......vwwwwwwkkvv..',
               '........vvvvvvv.....'],
        'back': ['.......ooo..........',
                 '......orroo.........',
                 '......Rrreroo..bb...',
                 '.......Rrrobbbb.....',
                 '.......orR..........',
                 '.......orrR.........',
                 '.......owrrRkkk.....',
                 '......wwwrrwkkkkk...',
                 '......wwwwwwwkkkkk..',
                 '......wwwwwkkwwwwwkk',
                 '......vwwwwwkkkkkkkk',
                 '.......vwwwwwwkkvv..',
                 '........vvvvvvv.....'],
        'far': ['..........kkkk......',
                '........wwwkkkkk....',
                '......owwwwwkkkkk...',
                '.....orwwwwkwwwwkkk.',
                '....orrwwwwwkkkkkkkk',
                '...orrRvwwwwwwkkvv..',
                '..orrR..vvvvvvv.....',
                '.orerR..............',
                '.orrR...............',
                '.brR................',
                '.b..................',
                '.b..................',
                'bb..................'],
        'near': ['..........kkkk......',
                 '........wwwkkkkk....',
                 '......owwwwwkkkkk...',
                 '.....orwwwwkwwwwkkk.',
                 '....oorwwwwwkkkkkkkk',
                 '....orRvwwwwwwkkvv..',
                 '....orR.vvvvvvv.....',
                 '...orerR............',
                 '...orrrR............',
                 '....brR.............',
                 '....b...............',
                 '....b...............',
                 '...bb...............'],
    }),
    'S': dict(kind='stilt', hips=(10, 12), legs=10, poses={
        'rest': ['.......kkk..........',
                 '.....wwkkkk.........',
                 'bbbbbwwekkk.........',
                 '.....wwwkkk.........',
                 '......wwwkk.........',
                 '.......wwkk.........',
                 '.......wwkkk........',
                 '......wwwkkkkk......',
                 '......wwwwkkkkkk....',
                 '......wwwwwkkkkkkk..',
                 '.......wwwwwwkkkkkkk',
                 '........vvwwvv....k.'],
        'up': ['......kkk...........',
               'bb..wwkkkk..........',
               '..bbbwwekk..........',
               '.....wwwkkk.........',
               '......wwwkk.........',
               '.......wwkk.........',
               '.......wwkkk........',
               '......wwwkkkkk......',
               '......wwwwkkkkkk....',
               '......wwwwwkkkkkkk..',
               '.......wwwwwwkkkkkkk',
               '........vvwwvv....k.'],
        'back': ['........kkk.........',
                 '.......kkkkww.......',
                 '.......kkkewwbbbbb..',
                 '........kkwww.......',
                 '.......wwkk.........',
                 '.......wwkk.........',
                 '.......wwkkk........',
                 '......wwwkkkkk......',
                 '......wwwwkkkkkk....',
                 '......wwwwwkkkkkkk..',
                 '.......wwwwwwkkkkkkk',
                 '........vvwwvv....k.'],
    }),
    'a': dict(kind='far avocet', hips=(6, 8), legs=6, poses={
        'up': ['.....oo.......',
               'b..oorrR......',
               '.bboerrR......',
               '.....orR......',
               '.....orRkk....',
               '....wwrwkkkk..',
               '....wwwwkwwwkk',
               '....vwwwwkkkk.',
               '.....vvvvvv...'],
        'look': ['.....ooo......',
                 '.....Rrroo..b.',
                 '.....Rrreobb..',
                 '.....orR......',
                 '.....orRkk....',
                 '....wwrwkkkk..',
                 '....wwwwkwwwkk',
                 '....vwwwwkkkk.',
                 '.....vvvvvv...'],
    }),
}


def leg(f, hx, hy, fx, fy, colour):
    """A thin leg from the hip (column, row) to its foot, 1 px wide: straight to the joint, then out to the foot."""
    n = fy - hy
    for j in range(n + 1):
        f[(int(round(hx + (fx - hx) * min(1, max(0, (j / n - 0.25) / 0.5)))), hy + j)] = colour


FOLD = {1: [(0, 1), (0, 2), (1, 3), (1, 4), (1, 5), (0, 6), (0, 7)], 2: [(0, 1), (1, 2), (2, 3), (2, 4), (1, 5), (0, 6)]}


def bird(size, pose, x, foot, feet, right=False, fold=None):
    """One bird as {(column, row): colour}. x: the panel's column of its body's middle; foot: the row of its feet; feet: the panel's columns of its near and far foot; right: it faces right;
    fold: (which foot is off the water: 0 near, 1 far; 1 half, 2 fully lifted)."""
    B = BIRDS[size]
    rows = B['poses'][pose]
    h = B['hips']
    mid = (h[0] + h[1]) // 2
    way = -1 if right else 1                                  # the drawings face left
    low = foot - B['legs']                                    # the row of the belly
    f = {}
    ahead = (feet[0] - feet[1]) * way <= 0                    # the foot that stands further forward hangs from the front hip, so the legs never cross
    for i in (1, 0):
        c = rgb(LEG[B['kind']][i])
        hx = x + way * (h[i if ahead else 1 - i] - mid)
        if fold and fold[0] == i:
            for dx, dy in FOLD[fold[1]]:
                f[(hx + way * dx, low + dy)] = c
        else:
            leg(f, hx, low + 1, feet[i], foot, c)
    top = low - belly(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in INK:
                f[(x + way * (i - mid), top + j)] = rgb(INK[ch])
    return f


def belly(rows):
    """The index of a drawing's lowest row of body (lilac shade), above which the legs begin."""
    return max(j for j, row in enumerate(rows) if 'vv' in row)


# ---- the picture

PLAN = {
    True: dict(
        horizon=41, tones=[0.9, 1.5, 2.3, 3.5, 6.2, 8.2], near_dark=1.6,
        sky=[(0, 0.0), (6, 0.7), (12, 2.2), (18, 3.8), (26, 5.6), (33, 7.2), (40, 9.0)],
        far=dict(top=[(0, 25), (8, 21), (20, 17), (36, 13), (50, 10), (66, 9)], base=[(0, 25), (10, 28), (30, 30), (46, 31), (66, 32)], bumps=[(17, 8, 2.6), (37, 11, 5), (58, 10, 3.4)],
                 tones=[(1, 8.8), (3, 7.4), (6, 6.2), (99, 5.2)]),
        near=dict(top=[(-2, 31), (8, 29), (22, 26), (40, 23), (66, 19)], base=[(-2, 32), (10, 35), (30, 36), (46, 37), (66, 37)], bumps=[(9, 8, 2), (28, 11, 4.4), (51, 13, 5)],
                  tones=[(1, 7.4), (3, 5.2), (7, 3.8), (99, 2.8)]),
        rain=(10, 21, -0.5, 3.6),
        bars={43: [(0, 9), (12, 13)], 44: [(22, 33), (36, 37)], 46: [(58, 63)], 48: [(0, 3)], 49: [(0, 6), (8, 8)], 58: [(21, 27)], 59: [(19, 30), (33, 33)], 60: [(57, 63)], 61: [(52, 63)], 62: [(0, 7), (54, 63)], 63: [(0, 11), (47, 63)]}, wind=(49, 5),
        avocet=(11, 56), stilt=(39, 53), mid=(56, 50)),
    False: dict(
        horizon=43, tones=[0.5, 1.0, 1.5, 1.8, 5.2, 7.2], near_dark=2.8,
        sky=[(0, 0.3), (4, 1.75), (21, 1.75), (25, 2.2), (29, 3.8), (35, 5.6), (42, 7.5)],
        far=dict(top=[(0, 33), (12, 31), (30, 29.5), (46, 28.5), (66, 28)], base=[(0, 33), (14, 34), (30, 35), (46, 36), (66, 37)], bumps=[(19, 7, 1.4), (37, 9, 2.4), (57, 8, 1.6)],
                 tones=[(1, 8.6), (2, 7.0), (3, 5.8), (99, 4.4)]),
        near=dict(top=[(-2, 36), (10, 34), (30, 32), (46, 30.6), (66, 29.6)], base=[(-2, 37), (14, 39), (30, 39), (46, 40), (66, 40)], bumps=[(10, 7, 1), (29, 10, 2), (51, 11, 2)],
                  tones=[(1, 7.2), (2, 5.2), (3, 3.8), (99, 2.4)]),
        rain=(10, 21, -0.5, 3.6),
        bars={45: [(0, 9), (12, 13)], 46: [(22, 33), (36, 37)], 48: [(58, 63)], 50: [(0, 3)], 51: [(0, 6), (8, 8)], 60: [(21, 27)], 61: [(19, 30), (33, 33)], 62: [(57, 63)], 63: [(0, 3), (52, 63)]}, wind=(51, 5),
        avocet=(11, 57), stilt=(39, 55), mid=(56, 52)),
}


_STILL = {}


def above(p, art):
    """What stands over the horizon at pose p."""
    P = PLAN[art]
    if art not in _STILL:
        T = Tones()
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        s = s + 0.9 * np.exp(-((XX - 4) / 22) ** 2 - ((YY - P['horizon']) / 9) ** 2)
        T.put(YY < N, 'ok_sky', whole(np.clip(s, 0, 9.8), 4))
        cloud = bank(T, seed=3, **P['far'])
        cloud |= bank(T, seed=8, **P['near'])
        _STILL[art] = (T, cloud)
    S, cloud = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    rain(T, cloud, P, 1 - math.cos(2 * math.pi * p / BEATS))          # it drifts two pixels down the wind and back, once a loop
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


# ---- the story

OUT, BACK = 2, 12                     # the poses at which the near avocet's walks out and back begin
STEPS = 3                             # steps each way, 3 px and two poses each


def walk(p):
    """The near avocet at pose p: (its drawing, how far it has gone, facing right, its near and far foot, the foot off the water, rings as (column, age))."""
    feet, at, rings = [1, -2], 0, []
    pose, right, fold = 'far', True, None
    for start, way, turn in ((OUT, 1, OUT + 6), (BACK, -1, BACK + 6)):
        for i in range(STEPS):
            q = p - start - 2 * i
            if q < 0:
                break
            foot = 1 - i % 2                                  # far, near, far
            at += way * (1 if q == 0 else 3)
            pose = 'near' if i % 2 == 0 else 'far'
            if q == 0:
                fold = (foot, 1)
                break
            fold = None
            feet[foot] = at + way * 2
            if q <= 4:
                rings.append((feet[foot], q - 1))
        q = p - turn
        if q >= 0:                                            # it lifts its head, looks back over its shoulder and turns round
            pose = ('up', 'back', 'up', 'far')[min(q, 3)]
            right = (way > 0) == (q < 2)
        if p < start + 6:
            right = way > 0
        if p < BACK:
            break
    return pose, at, right, feet, fold, rings


STILT = {23: ('rest', 1), 24: ('up', 2), 25: ('up', 2), 26: ('back', 2), 27: ('back', 2), 28: ('rest', 1)}       # the stilt lifts its far leg, looks round and lowers it
MID = {9: 'look', 10: 'look', 11: 'look'}


def flock(p, art):
    """The birds at pose p, far ones first: [(pixels, foot row)], and the rings on the water as (column, row, age)."""
    P = PLAN[art]
    out = []
    x, y = P['mid']
    out.append((bird('a', MID.get(p, 'up'), x, y, (x - 2, x + 2)), y))
    x, y = P['stilt']
    pose, up = STILT.get(p, ('rest', 0))
    out.append((bird('S', pose, x, y, (x - 1, x + 2), fold=(1, up) if up else None), y))
    rings = [(x + 2, y, p - 29)] if 29 <= p < 32 else []
    x, y = P['avocet']
    pose, at, right, feet, fold, r = walk(p)
    out.append((bird('A', pose, x + at, y, (x + feet[0], x + feet[1]), right=right, fold=fold), y))
    return out, rings + [(x + c, y, a) for c, a in r]


def ring(im, x, y, age):
    """A small ring round a foot: a near and a far arc only, paler as it spreads."""
    rx, ry = (3.6, 4.8, 6.4, 8.2)[age], (1, 1, 2, 2)[age]
    k = (0.5, 0.5, 0.38, 0.22)[age]
    for dx in range(-int(rx), int(rx) + 1):
        u = dx / rx
        for side in ((1,) if age == 0 else (-1, 1)):
            if abs(dx) < 2 or abs(u) > (0.85 if side > 0 else 0.7):      # open at the leg, or leg and ring make a cross
                continue
            q = (int(x + dx), int(round(y + side * ry * math.sqrt(1 - u * u))))
            if 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = im[q[1], q[0]] * (1 - k) + np.array(rgb('#FFF3E2'), float) * k


def breath(p, P):
    """A breath of wind crossing one band of the mirror from right to left: the steps it adds, short level dashes that darken and lighten once as it passes."""
    row, deep = P['wind']
    up = np.cos(np.clip((XX - (74 - 5.0 * (p - 7))) / 16, -1, 1) * math.pi / 2) ** 2
    band = np.clip(1.6 - np.abs(YY - row - 0.18 * (XX - 32) / 8) / (deep / 2), 0, 1)
    dash = vn(XX * 0.42, YY * 1.0, 1.0, 40)
    return np.round(2 * up * band * np.where(dash > 0.56, 1.5, np.where(dash < 0.42, -1.3, 0))) / 2


def reflect(im, f, foot, water, wet):
    """A bird's broken reflection: turned over at its feet, on the water's own tones, slipped in pairs of rows and fading away from it; the bill is left out."""
    for r in range(foot + 1, N):
        j = int(round((r - foot - 1) / 0.72))
        slip = int(round(0.9 * math.sin((r // 2) * 2.2))) if j > 1 else 0
        if r - foot in (4, 7, 10):
            continue
        for x in range(N):
            c = f.get((x - slip, foot - j))
            if c is not None and wet[r, x] and c != rgb(INK['b']):
                k = 0.64 - 0.02 * j
                im[r, x] = np.array(c, float) * k + water[r, x] * (1 - k)


def frame_at(p, art):
    P = PLAN[art]
    H = P['horizon']
    im = above(p, art)
    W = Tones()
    w = mirror(im, P) + breath(p, P)
    W.put(YY >= H, 'ok_salt', whole(np.clip(w, 0.5, 9.4), 2))
    W.put((YY >= H) & (YY < H + 9) & (w > 5.4), 'ok_sky', np.clip(5.2 + 1.1 * (w - 5.4), 0, 9))
    W.put(YY == H, 'ok_salt', whole(np.clip(w - 2.4, 1.5, 5.0), 2))
    salt(W, P['bars'], wet := YY >= H)
    W.lay(im)
    water = im.copy()
    birds, rings = flock(p, art)
    for f, foot in birds:
        reflect(im, f, foot, water, wet)
    for x, y, age in rings:
        ring(im, x, y, age)
    for f, foot in birds:
        for (x, y), c in f.items():
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = c
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'birds')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('ok_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
