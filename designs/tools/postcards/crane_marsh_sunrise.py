"""crane-marsh-sunrise: two sandhill cranes and their rusty chick wade through a lily-filled marsh at sunrise, part of the Michigan series on a 64x64 LED panel.

The picture. A wide marsh in southern Michigan just before the sun is up: a plum sky that turns rose and apricot only in a low patch at the left, dark wooded islands with ragged tamaracks, and still water that holds the sky, mauve in the middle
and deep teal at our feet. A few thin threads of fog lie along the islands' feet. Lily pads float in unlike groups, with a few white and pink water lilies; reeds and cattails stand at the right; two painted turtles sit on a half-sunk log.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The family wades to the right in a line. An adult takes a step of six pixels every second pose; the chick takes two steps of three in the same time. The first adult
leaves behind the reeds. The one at the back stops, dips its bill into the water once, and follows. A turtle slips off the log, a ring spreads, and it climbs out again. The fog drifts a little and back. The family comes in again from the left,
each bird only once it has gone from the picture at the right, and stands where it began when the loop closes.

The face. The horizon lies lower and the sky behind the clock is plain plum; the series' light pair of colours stands on it. Nothing at x 10-54 above row 28 changes.

The light comes from the left, low, as in the rest of the series."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'crane-marsh-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "Sandhill Marsh", "category": "nature",
        "description": "Two sandhill cranes and their rusty chick wade through a Michigan marsh at sunrise, past water lilies, threads of fog and painted turtles on a log. "
                       "#michigan #cranes #pixelart"}
TEXT_LIGHT = ('#DCFCFF', '#FFD690')    # the series' light pair: a clock in pale turquoise and a date in honey
TEXT_LIGHT_MAX_LUMA = 0.116

pk.register_ramps({
    'mi_crane': pk.make_ramp(['#1E1E50', '#424A82', '#6E80B4', '#A0B2D8', '#D2DCEE', '#FAFAF4']),
    'mi_rust': pk.make_ramp(['#461436', '#8A2A34', '#CC4C2A', '#F47E34', '#FFB26A', '#FFE2B4']),
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    'mi_marram': pk.make_ramp(['#0E3C56', '#1C6660', '#4E9A66', '#A0C86C', '#E2E48C', '#FCF8C6']),
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # the sky before sunrise: deep plum (0-2), plum (3-4), rose (5-6), coral rose (7), apricot (8-9), pale gold (10)
    'mi_marsh_sky': pk.make_ramp(['#2A1C5C', '#4C2A74', '#843C84', '#D8648A', '#FA9E7C', '#FFDCA0']),
    # the same light in still water: deep teal (0-2), slate blue (3-4), mauve (5-6), rose (7-8), apricot (9-10)
    'mi_marsh_water': pk.make_ramp(['#0A2440', '#143E5C', '#3C4E80', '#78609C', '#C07C9C', '#F8BC98']),
    # wooded islands: plum black (0-1), plum teal (2-4), mauve haze (5-7), rose rim (8-10)
    'mi_marsh_wood': pk.make_ramp(['#141634', '#1E2A4C', '#3C3868', '#684C80', '#A8648C', '#F09C8C']),
    # rusty feathers and wet bark, quieter than mi_fur: plum brown (0-2), brown mauve (3-4), russet rose (5-6), warm tan (7-8), cream (9-10)
    'mi_marsh_plume': pk.make_ramp(['#22183A', '#4C3048', '#86525A', '#BC8070', '#E2B294', '#FFE8CC']),
    # fog: what lies under it (0-3), lilac (4-6), rose pearl (7-10)
    'mi_marsh_fog': pk.make_ramp(['#4A4680', '#70609C', '#9C80B0', '#C8A0BC', '#ECC4C4', '#FFE8D4']),
})
FINE = ('mi_marsh_sky', 'mi_marsh_water')          # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


# ---- the family

# L grey in the light, g grey, d grey in shade, r rusty wash, R rust in shade, p dark plumes of the bustle, c red crown, W white cheek, e eye, k bill
CRANE_INK = dict(L=('mi_crane', 8.0), g=('mi_crane', 6.2), d=('mi_crane', 4.2), r=('mi_marsh_plume', 7.0), R=('mi_marsh_plume', 5.8), p=('mi_crane', 2.4), c=('mi_cherry', 5.4), W=('mi_white', 9.0), e=('mi_ink', 0.4), k=('mi_ink', 1.0))
# Every crane faces right. The body's last row stands just above the legs; the hips are at columns 7 to 9.
CRANE = {
    'tall': ['............cc.....',
             '...........Lcekkkk.',
             '...........LWW.....',
             '...........Lg......',
             '...........Lg......',
             '...........Lg......',
             '...........Lg......',
             '..........LLg......',
             '....LLLLLLLLg......',
             '..LLrrLLrLLgg......',
             '.LrrrgrrrgLgd......',
             'LgRrgRrrggggd......',
             'gp.pRggRgddd.......',
             'p..p..ddd..........'],
    'stride': ['.............cc....',
               '............Lcekkkk',
               '............LWW....',
               '...........Lg......',
               '...........Lg......',
               '...........Lg......',
               '..........Lg.......',
               '..........Lgg......',
               '....LLrrLLLgg......',
               '..LrrrLrrrLgg......',
               '.LrrRrrrgrrgd......',
               'LgRrrRrrRgggd......',
               'gp.pRrgRgddd.......',
               'p..p..ddd..........'],
    'bend': ['....LLrrLLLLLg.....',
             '..LrrrLrrrLgggLg...',
             '.LrrRrrrgrrgd.gLg..',
             'LgRrrRrrRgggd..gLcc',
             'gp.pRrgRgddd....Wcek',
             'p..p..ddd.......WWkk',
             '...................kk',
             '....................k'],
    'dip': ['.....LLrrLLLLL......',
            '...LrrrLrrrLggLg....',
            '.LLrrRrrrgrgd.gLg...',
            'LgRrrRrrRgggd..gLg..',
            'gp.pRrgRgddd....Lg..',
            'p..p..ddd.......Lg..',
            '................Lg..',
            '................Lg..',
            '................gLc.',
            '................Wec.',
            '................WWk.',
            '.................kk.',
            '..................k.',
            '..................k.',
            '..................k.'],
}
HIGH = 8                                # rows of leg between the body and the water
# A leg as (column of the sprite, row below the body) points; the joint bends back. The forward leg leaves the body in front of the other one, so that the two never cross.
LEGS = {
    'fore': [(9, 0), (9, 1), (9, 2), (9, 3), (10, 4), (10, 5), (11, 6), (11, 7)],
    'under': [(8, 0), (8, 1), (7, 2), (7, 3), (7, 4), (8, 5), (8, 6), (8, 7)],
    'back': [(7, 0), (7, 1), (6, 2), (6, 3), (5, 4), (5, 5), (5, 6), (5, 7)],
    'lift': [(9, 0), (10, 1), (11, 2), (10, 3), (11, 4), (12, 5), (12, 6)],
}
GAIT = [('fore', 'back'), ('under', 'lift'), ('back', 'fore'), ('lift', 'under')]          # near leg, far leg: a foot stands for three poses, 3 px further back each time, and is in the air for one
FOOT = {'fore': 11, 'under': 8, 'back': 5}


def ring(T, x, wl, wide=1, lift=1.0):
    """The broken ring round a leg at the waterline: a pale stroke on each side, never touching both sides of the leg on its own row, and a longer one below."""
    for a, b, s in ((-2 - wide, 0, 0.8), (-1 - wide, 0, 1.0), (2 + wide, 0, 0.8), (-1, 1, 1.0), (0, 1, 1.2), (1, 1, 1.0)):
        i, j = x + a, wl + b
        if 0 <= i < N and 0 <= j < N and T.names[T.name[j, i]] == 'mi_marsh_water':
            T.dot(i, j, 'mi_marsh_water', min(7.6, T.step[j, i] + 1.7 * s * lift))


def crane(T, x, wl, pose='tall', step=0, light=0.0):
    """A crane wading right. x: the column of its tail; wl: the waterline's row; step: 0 to 3 of GAIT."""
    rows = CRANE[pose]
    near, far = GAIT[step % 4]
    for a, b, s in ((3, 3, 1.0), (4, 3, 1.2), (5, 3, 1.2), (6, 3, 1.2), (7, 3, 1.0), (5, 5, 0.8), (6, 5, 1.0), (7, 5, 1.0), (8, 5, 0.8), (7, 7, 0.6), (8, 7, 0.6)):          # the pale body in the water, a few level strokes
        i, j = x + a, wl + b
        if 0 <= i < N and T.names[T.name[j, i]] == 'mi_marsh_water':
            T.dot(i, j, 'mi_marsh_water', T.step[j, i] + s)
    for name in (near, far):
        if name in FOOT:
            ring(T, x + FOOT[name], wl)
    for name, tone in ((far, 2.6), (near, 0.6)):
        for a, b in LEGS[name]:
            T.dot(x + a, wl - HIGH + b, 'mi_ink', tone)
    if pose == 'dip':
        ring(T, x + 18, wl)
    T.sprite(rows, x, wl - HIGH - 1 + {'bend': 2, 'dip': 9}.get(pose, 0), CRANE_INK, light=light)


# the chick: o rusty down in the light, r rust, R rust in shade, b bill, e eye, l near leg, m far leg
CHICK_INK = dict(o=('mi_rust', 7.2), r=('mi_rust', 5.6), R=('mi_rust', 4.0), b=('mi_fur', 2.6), e=('mi_ink', 0.4), l=('mi_fur', 1.6), m=('mi_fur', 3.4))
CHICK = ['....oo..',
         '....oebb',
         '....or..',
         '..ooor..',
         'oorrrr..',
         '.rRRr...']
CHICK_LEGS = [['..m.l...', '.m...l..', '.m...l..'], ['...lm...', '...l.m..', '...l....']]


def chick(T, x, wl, step=0, light=0.0):
    """The chick, 8 px long and 9 tall, wading right on short sturdy legs; step: 0 or 1."""
    for a in (0, 2, 4, 6) if step % 2 == 0 else (2, 4):
        if 0 <= x + a < N and T.names[T.name[wl, x + a]] == 'mi_marsh_water':
            T.dot(x + a, wl, 'mi_marsh_water', min(7.6, T.step[wl, x + a] + 1.6))
    for a in (2, 3, 4):
        if 0 <= x + a < N and T.names[T.name[wl + 2, x + a]] == 'mi_marsh_water':
            T.dot(x + a, wl + 2, 'mi_marsh_water', T.step[wl + 2, x + a] + 1.0)
    T.sprite(CHICK_LEGS[step % 2], x, wl - 1, CHICK_INK)
    T.sprite(CHICK, x, wl - 4, CHICK_INK, light=light)


# ---- the marsh

def sky(T, stops, glow, until):
    """The sky down to the row `until`: stops of (row, step), laid in quarter steps, and a low patch of sunrise: (column, row, half width, half height, steps)."""
    x, y, a, b, up = glow
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    s = s + up * np.exp(-((XX - x) / a) ** 2 - ((YY - y) / b) ** 2)
    T.put(YY <= until, 'mi_marsh_sky', whole(np.clip(s, 0, 10), 4))


def streak(T, marks):
    """Thin cloud lit from below: hand-laid (column, row, length, steps added to the sky)."""
    for x, y, long, up in marks:
        for i in range(long):
            if 0 <= x + i < N:
                T.dot(x + i, y, 'mi_marsh_sky', T.step[y, x + i] + up * (0.6 if i in (0, long - 1) else 1))


# tamaracks and spruces by hand: ragged cones, widening downward, the boughs on the two sides out of step
CONES = {12: ['..#...', '..#...', '..##..', '.##...', '.###..', '..###.', '.###..', '####..', '.####.', '.#####', '#####.', '.####.'],
         9: ['..#..', '..#..', '.##..', '..##.', '.###.', '####.', '.####', '####.', '.###.'],
         7: ['.#..', '.#..', '##..', '.##.', '###.', '.###', '####'],
         5: ['.#.', '.#.', '##.', '.##', '###']}


def grove(T, foot, trees, tone, rim=1.0, seed=1):
    """A wooded island, its trees laid one by one, the ones behind first: (column of the middle, half width, height, step added) for a round crown, (first column, height of a cone, step added) for a tamarack."""
    for t in trees:
        if len(t) == 3:
            T.sprite(CONES[t[1]], t[0], foot, {'#': ('mi_marsh_wood', tone + t[2])})
            continue
        x, a, h, up = t
        u, v = (XX - x) / (a + 0.3), (YY - foot) / h
        r = np.hypot(u, np.minimum(v, 0)) + 0.30 * (vn(XX, YY, 2.0, seed) - 0.5)
        on = (r < 1) & (YY <= foot)
        lit = (-0.55 * u - 0.85 * v) + 0.5 * (vn(XX, YY, 1.8, seed + 4) - 0.5)
        T.put(on, 'mi_marsh_wood', whole(tone + up + np.where(lit > 0.62, rim, np.where(lit < 0.1, -0.6, 0)), 2))


def still_water(T, top, stops, glow, calm):
    """Still water from the row `top`: the sky upside down on the water's own ramp, mauve in the middle and teal near us, with long level pieces a little lighter or darker; glow as in sky(), calm the same for a paler patch."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, a, b, up = glow
    s = s + up * np.exp(-((XX - x) / a) ** 2 - ((YY - y) / b) ** 2)
    x, y, a, b, up = calm
    s = s + up * np.exp(-((XX - x) / a) ** 4 - ((YY - y) / b) ** 4)
    grain = vn(XX / 9.0, YY * 1.0, 1.0, 5)
    s = s + np.where(grain > 0.72, 0.5, np.where(grain < 0.24, -0.5, 0))
    T.put(YY >= top, 'mi_marsh_water', whole(np.clip(s, 0, 10), 4))


def mirror(T, foot, trees, deep=0.7, tone=3.0, seed=1):
    """An island in the water: level pieces with ragged breaks that open toward us, never one closed shape."""
    for x in range(N):
        h = 0
        for t in trees:
            x0, half, tall = (t[0] + 2, 1.6, t[1]) if len(t) == 3 else t[:3]
            if abs(x - x0) <= half:
                h = max(h, tall * math.sqrt(1 - (abs(x - x0) / (half + 0.5)) ** 2) * deep)
        for j in range(1, min(5, int(round(h))) + 1):
            y = foot + j
            if float(vn(x / 4.5, y * 1.7, 1.0, seed + 9)) > 0.10 + 0.5 * j / max(h, 1):
                T.dot(x, y, 'mi_marsh_water', min(T.step[y, x], tone + 0.2 * j))


def fog(T, threads, p):
    """Threads of fog: hand-laid (column of the middle, row, half length, strength 0 to 1, columns it drifts, share of the loop it starts at). Each slides a little one way and back once a loop, thins toward both ends and breaks where the noise
    that travels with it is low; a fainter thread lies under it. Every pixel takes a step of the fog's own ramp, so nothing goes grey."""
    for k, (x, y, half, much, drift, at) in enumerate(threads):
        mid = x + drift * math.sin(2 * math.pi * (p / BEATS + at))
        for dy, off, w in ((0, 0, 1.0), (1, 3, 0.62)):
            for i in range(int(mid - half) - 4, int(mid + half) + 5):
                if not 0 <= i < N:
                    continue
                u = abs(i - mid - off) / half
                a = w * much * (1 - u * u) * (0.05 + 1.45 * float(vn(i - mid, dy * 7.0, 3.8, 40 + k)))
                if a > 0.24:
                    T.dot(i, y + dy, 'mi_marsh_fog', whole(2.6 + 4.6 * min(1.0, a), 2))


# lily pads: P the leaf, l its pale far edge toward the light, d its shaded side, w dark water under it; the notch faces us or to one side, unlike from pad to pad
PADS = {'a': ['...llllll...', '.lllPPPPPPd.', 'lPPPPPPPPPdd', '.PPPPP.Pddd.', '...wwww.ww..'],
        'b': ['..lllll..', 'lllPPPPd.', 'PPP..PPdd', '.PPPPddd.', '..wwwww..'],
        'c': ['.llll..', 'lPPPPPd', '.PP.dd.', '..ww.w.'],
        'd': ['.lll.', 'lPPPd', '.w.w.'],
        'e': ['lPP', '.w.']}
# water lilies: W petal in the light, w petal in shade, v lilac seam, y heart; m the pink ones' deeper petal
LILIES = {'big': ['...w.....', '.W.WW.w..', '.WwWWvWv.', 'WWvyyWvww', '.wWWwwwv.', '..vwwvv..'],
          'mid': ['..Ww...', 'W.WwvW.', 'wWvyWwv', '.vwwvv.'],
          'far': ['Ww', 'vw']}
WHITE_LILY = dict(W=('mi_bloom', 9.6), w=('mi_bloom', 8.2), v=('mi_bloom', 5.6), y=('mi_butter', 6.4))
PINK_LILY = dict(W=('mi_bloom', 8.0), w=('mi_bloom', 6.6), v=('mi_bloom', 4.2), y=('mi_butter', 6.8))


def pad(T, kind, x, foot, flip=False, light=0.0):
    """A lily pad, the row of dark water under it on row `foot`."""
    T.sprite(PADS[kind], x, foot, dict(P=('mi_leaf', 3.0 + light), l=('mi_leaf', 5.0 + light), d=('mi_leaf', 1.6 + light), w=('mi_marsh_water', 1.0)), flip=flip)


def lily(T, kind, x, foot, pink=False, flip=False):
    T.sprite(LILIES[kind], x, foot, PINK_LILY if pink else WHITE_LILY, flip=flip)


# the log, half sunk: o its broken end, pale in the middle, h bark in the light, b bark, B bark in shade, w dark water. It rises a little to the left, with a stub of a bough, and goes under at the right
LOG = ['.ohhhhhhh...............',
       'ooBbbbhbhhhhhhhhh.......',
       'OoBbBbbbbbBbbbbhhhhhhh..',
       '.OwBBBBwBBBBBBbbBbbbbbhw',
       '...wwww.wwwwwwwBBBwwBBw.']
# a painted turtle: s the shell's lit edge, K shell, k its dark side, n head, y the yellow line down the neck, f a foot
TURTLES = {'look': ['......yn', '..ss..n.', '.sKKKnn.', 'sKKKKKk.'],
           'small': ['.ss..yn', 'sKKKnn.', 'KKKKk..'],
           'tip': ['..ss....', '.sKKK...', 'sKKKKKn.', '..KKKkyn'],
           'climb': ['......yn', '...ssnn.', '.sKKKk..', 'sKKKk...', '.K......'],
           'head': ['yn', 'n.']}
TURTLE_INK = dict(K=('mi_marram', 0.6), s=('mi_marram', 3.4), k=('mi_ink', 0.8), n=('mi_marram', 1.8), y=('mi_butter', 5.4), f=('mi_marram', 2.2))


def turtle(T, pose, x, foot, flip=False):
    T.sprite(TURTLES[pose], x, foot, TURTLE_INK, flip=flip)


def drop_ring(T, x, y, age):
    """The ring a turtle leaves: a near and a far arc that part over six ages and fade."""
    if not 0 <= age < 6:
        return
    half, rise = (1, 2, 3, 5, 6, 7)[age], (0, 1, 1, 2, 2, 2)[age]
    for side, cut in ((1, 0), (-1, 1)):
        for i in range(-half + cut, half + 1 - cut):
            a, b = x + i, y + (rise if side > 0 else -rise) - (1 if side > 0 and abs(i) > half * 0.7 and rise > 1 else 0)
            if 0 <= a < N and 0 <= b < N and T.names[T.name[b, a]] == 'mi_marsh_water':
                T.dot(a, b, 'mi_marsh_water', min(8.2, T.step[b, a] + (4.0 - 0.45 * age) * (1 if side > 0 else 0.8)))


def reeds(T, blades, heads, foot):
    """Reeds and cattails at the side. blades: (column at the foot, columns the tip leans, height, step), far ones first; heads: the same with a brown cattail on a stiff stem."""
    for x, lean, tall, step in blades:
        for j in range(tall):
            u = j / max(1, tall - 1)
            T.dot(math.floor(x + lean * u ** 1.8 + 0.5), foot - j, 'mi_marram', step + 2.0 * u)
    for x, lean, tall, step in heads:
        for j in range(tall):
            a = math.floor(x + lean * j / tall + 0.5)
            T.dot(a, foot - j, 'mi_marram', step)
            if tall - 7 <= j < tall - 2:
                a = math.floor(x + lean * (tall - 5) / tall + 0.5)
                T.dot(a, foot - j, 'mi_fur', 4.4)
                T.dot(a + 1, foot - j, 'mi_fur', 2.6)


# ---- the two layouts

BLADES = [(49, -2, 9, 0.4), (52, -2, 14, 0.4), (54, 2, 20, 0.4), (56, -1, 17, 0.6), (58, 2, 25, 0.4), (60, -2, 23, 0.6), (62, 1, 29, 0.4), (63, -1, 20, 0.8), (50, 1, 7, 1.2), (53, -3, 17, 1.4), (55, 3, 13, 1.6), (57, -3, 24, 1.4),
          (59, 2, 18, 1.8), (61, -3, 31, 1.4), (63, -2, 26, 2.0), (51, 0, 5, 2.0), (56, 2, 9, 2.2), (60, -1, 12, 2.2), (62, 2, 15, 2.4)]
PLAN = {
    True: dict(
        H=17, sky=[(0, 1.6), (6, 2.6), (11, 4.0), (15, 5.4), (17, 6.2)], glow=(15, 17, 20, 7, 4.0), streaks=((20, 6, 9, 1.0), (27, 7, 8, 0.8), (3, 9, 8, 1.0), (40, 11, 7, 0.6)),
        far=((1, 4, 3, 0.4), (10, 5, 3, 0), (18, 5, 2, 0.4), (25, 4, 3, 0), (34, 6, 4, 0.5)),
        near=((37, 5, 6, 0.6), (32, 4, 4, 0), (48, 5, 9, 0.5), (59, 7, 10, 0.4), (45, 4, 5, 0), (55, 5, 6, 0), (63, 5, 7, 0), (30, 9, 0.4), (34, 7, 0), (42, 12, 0.5), (52, 9, 0.2)),
        water=[(17, 6.6), (24, 5.8), (34, 5.25), (44, 4.5), (52, 3.0), (63, 1.4)], wglow=(13, 18, 17, 8, 2.8),
        calm=(11, 50, 19, 5, 1.9), fog=((14, 18, 13, 0.9, 5, 0.0), (38, 18, 9, 0.8, -5, 0.1), (56, 19, 9, 0.7, 4, 0.45), (31, 21, 10, 0.5, 5, 0.3), (6, 22, 7, 0.4, -4, 0.2)),
        wl=45, birds=(-1, 23, 36), log=(1, 58), turtles=(('small', 3, 53), ('look', 14, 54)),
        far_pads=((0, 26, 4, 1.8), (6, 26, 3, 1.4), (2, 27, 5, 1.2), (0, 28, 2, 1.6), (5, 28, 5, 1.8), (25, 27, 3, 1.2), (23, 28, 4, 1.8), (29, 28, 3, 1.4), (26, 29, 5, 1.6), (47, 26, 4, 1.2), (44, 27, 3, 1.6), (49, 27, 6, 1.6), (46, 28, 4, 1.2)),
        pads=(('c', 29, 52, 0), ('d', 37, 51, 1), ('b', 33, 59, 0), ('a', 21, 63, 1), ('b', 43, 62, 1), ('d', 2, 63, 0), ('c', 44, 54, 0), ('d', 41, 58, 1)),
        lilies=(('big', 33, 57, False, False), ('mid', 24, 61, True, False), ('far', 31, 49, False, False)), reeds=(63, 0)),
}
PLAN[False] = dict(
    PLAN[True], H=30, sky=[(0, 1.0), (12, 2.0), (22, 3.0), (24, 3.4), (27, 5.0), (30, 6.2)], glow=(13, 31, 20, 4.4, 4.2), streaks=((0, 8, 7, 0.8), (54, 13, 9, 0.8), (0, 26, 6, 0.8)),
    far=((1, 4, 3, 0.4), (10, 5, 3, 0), (18, 5, 2, 0.4), (25, 4, 2, 0), (34, 6, 3, 0.5)),
    near=((36, 4, 4, 0.6), (31, 5, 0.4), (43, 5, 4, 0.5), (40, 5, 0), (50, 5, 6, 0.5), (47, 5, 0), (54, 12, 0.2), (61, 5, 9, 0.4), (57, 4, 6, 0), (63, 5, 7, 0)),
    water=[(30, 6.6), (36, 5.8), (44, 5.25), (54, 4.5), (59, 3.0), (63, 1.8)], wglow=(13, 31, 17, 7, 2.8),
    calm=(10, 57, 18, 4, 1.7), fog=((14, 31, 13, 0.9, 5, 0.0), (36, 32, 8, 0.8, -3, 0.1), (57, 33, 8, 0.7, 3, 0.45), (30, 34, 9, 0.6, 5, 0.3), (6, 35, 7, 0.5, -4, 0.2)),
    wl=54, log=(0, 63), turtles=(('small', 2, 58), ('look', 13, 59)), far_pads=((0, 38, 4, 1.8), (6, 38, 3, 1.4), (2, 39, 5, 1.2), (24, 39, 3, 1.2), (22, 40, 4, 1.8), (27, 40, 4, 1.4), (46, 36, 4, 1.2), (43, 37, 3, 1.6), (47, 37, 5, 1.6), (45, 38, 3, 1.2)),
    pads=(('c', 28, 61, 0), ('b', 43, 63, 1), ('b', 34, 64, 0)), lilies=(('mid', 36, 62, False, False),), reeds=(63, 1))


# ---- the story

LAP = 84                                # a crane is 20 px long: once it has gone at the right it may come in at the left
WALK = {'last': [(8, 12)], 'chick': [(8, 12)], 'first': [(8, 12)]}          # the four poses in which each stands still: the first crane's while it is off the panel


def place(who, x0, p):
    """Where a bird is at pose p: (column of its tail, poses walked). Every bird walks 28 poses of 3 px and stands for four."""
    a, b = WALK[who][0]
    gone = p - min(max(p - a, 0), b - a)
    x = x0 + 3 * gone
    return (x - LAP if x >= N else x), gone


def shows(x, long, least=7):
    """Whether enough of a bird is on the panel: a bill or the last plumes alone are a loose scrap."""
    return x + long >= least and x < N - 4


def family(T, P, k):
    """The three at frame k. Each keeps its own phase of the beat, so that no step moves all of them at once."""
    last, young, first = P['birds']
    wl, p = P['wl'], beat(k)
    x, n = place('first', first, p)
    if shows(x, 18):
        crane(T, x, wl, 'tall', n)
    x, n = place('chick', young, beat((k + 1) % FRAMES))
    if shows(x, 8, 5):
        chick(T, x, wl + 1, n)
    p = beat((k + 2) % FRAMES)
    x, n = place('last', last, p)
    if shows(x, 19):
        crane(T, x, wl + 1, {8: 'bend', 9: 'dip', 10: 'dip', 11: 'bend'}.get(p, 'stride'), n)


def turtles(T, P, p):
    """Two on the log; the front one slips off as the cranes pass and climbs out again."""
    one, two = P['turtles']
    turtle(T, *one)
    _, x, y = two
    if p < 13 or p >= 27:
        turtle(T, 'look', x, y, p == 27)
    elif p == 13:
        turtle(T, 'tip', x + 3, y + 1)
    elif p in (21, 22, 23):
        turtle(T, 'head', x + 12, y - 1, True)
    elif p in (25, 26):
        turtle(T, 'climb', x + 3, y + 2, True)
    drop_ring(T, x + 13, y - 1, p - 14)


_STILL = {}


def still(art):
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        H = P['H']
        sky(T, P['sky'], P['glow'], H)
        streak(T, P['streaks'])
        still_water(T, H + 1, P['water'], P['wglow'], P['calm'])
        mirror(T, H, P['far'], 1.0, 5.0, 2)
        mirror(T, H + 1, P['near'], 1.0, 3.4, 4)
        grove(T, H, P['far'], 4.8, 1.5, 2)
        grove(T, H + 1, P['near'], 2.0, 1.4, 4)
        for x, y, long, tone in P['far_pads']:                              # leaves far off lie flat: level pieces
            for i in range(long):
                T.dot(x + i, y, 'mi_leaf', tone + (i == 0))
        for kind, x, foot, flip in P['pads']:
            pad(T, kind, x, foot, flip)
        for kind, x, foot, pink, flip in P['lilies']:
            lily(T, kind, x, foot, pink, flip)
        x, foot = P['log']
        T.sprite(LOG, x, foot, dict(o=('mi_marsh_plume', 7.4), O=('mi_marsh_plume', 4.6), h=('mi_marsh_plume', 5.6), b=('mi_marsh_plume', 3.4), B=('mi_marsh_plume', 1.6), w=('mi_marsh_water', 0.8)))
        uncross(T)
        _STILL[art] = T
    S, T = _STILL[art], Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    return T


def scene(art, k=0):
    P, T, p = PLAN[art], still(art), beat(k)
    fog(T, P['fog'], p)
    turtles(T, P, p)
    family(T, P, k)
    reeds(T, [(x, lean, tall, s) for x, lean, tall, s in BLADES], ((59, 1, 35, 1.2), (54, -1, 25, 1.0), (62, 0, 29, 1.6)), P['reeds'][0])
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'family')


if __name__ == '__main__':
    face = film(False)[:, 4:25, 17:46].reshape(-1, 3) / 255.0
    lin = np.where(face <= 0.04045, face / 12.92, ((face + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    assert lin.max() <= TEXT_LIGHT_MAX_LUMA, lin.max()
    skies = {'sunrise': [(y, pk.shade('mi_marsh_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
