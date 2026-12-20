"""Bait Ball: a silver ball of sardines twists and splits off South Africa as dolphins cut through and gannets dive in from above. Below the Surface.

The picture: clear water off the Wild Coast in the southern winter (the sardine run passes between May and July), bright teal under a broken surface and dark blue below, with soft shafts of sun from the upper left to the lower right. One great ball of sardines leans in the middle: dark backs above, bright
sides below, its edge loose. It is drawn as short marks that all lie along the turn, on rings 2 px apart, with bands of glint that run round it. Three long-beaked common dolphins swim up through it and two Cape gannets plunge, one on each side.

Scale: 6.5 px to the metre for everything. A dolphin is 15 px, 2.3 m; a gannet 6 px, 0.9 m, its wings folded back; the ball about 51 px, 8 m. A sardine is about 20 cm, 1.3 px long and a third of a pixel deep, so a mark of 3 or 4 px is a small group of fish, not one.

The story, one a loop: the ball turns; a gannet plunges on the left, levels out and swims up again; the ball dents at both ends, thins to a waist and parts into two lobes; the dolphins curve through the gap from the lower right to the upper left while a second gannet plunges on the right; the lobes
close behind them. Frame 0 is the pass.

How the ball is made (`Ball`): a closed ball in its own two directions, U along the dolphins' lane and V across it, and one function that opens the lane and presses each half outward. Every mark keeps its ring and goes round it; the rings repeat six times round, so a sixth of a turn closes the loop.

The motion: the upper half of the ball is drawn anew on even frames and the lower on odd ones; each dolphin moves 8 px on every second frame, its tail beating up and down; a bird changes its stroke every fourth frame.

The face: plain teal for the clock and date, the same ball turned flatter below them, and the gannets in the side columns. Nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sardine-run'
FRAMES, SPEED = 48, 200
META = {"title": "Bait Ball", "category": "nature",
        "description": "A silver ball of sardines twists and splits off South Africa as dolphins cut through it and gannets dive in from above in trails of bubbles. #ocean #dolphins #pixelart"}
# the series' dark pair, for sunlit water
TEXT = ('#06164A', '#4A0840')

# The series' ramps this picture uses, as the opener (jellyfish_drift.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    'uw_skin_grey': pk.make_ramp(['#122048', '#304672', '#5C7698', '#92A8BA', '#CCD8DA', '#FBFAF0']),
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
})
FINE = ('uw_teal', 'uw_surface')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time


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
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)
LEAN = 0.50                           # columns a shaft of sun moves for each row down: from the upper left to the lower right, the other way from the opener's


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- water and light

def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def shafts(beams, p=0, lean=LEAN, seed=6):
    """The steps that shafts of sun add to the water at each pixel. beams: hand-laid (column at row 0, half width there, columns wider for each row, strength in steps, last row it reaches, share of a loop it lags). Each is a broad soft band
    that leans with `lean`, strongest near the surface. Once a loop it drifts 1.2 px to the side and back and breathes by a tenth, so no pixel changes by more than a small step at a time."""
    out = np.zeros((N, N))
    for k, (x, half, grow, strong, reach, lag) in enumerate(beams):
        turn = TURN * p - 2 * math.pi * lag
        mid = x + lean * YY + 1.2 * math.sin(turn)
        wide = half + grow * YY
        core = ease((wide + 1.4 - np.abs(XX - mid)) / 2.8)
        grain = 0.82 + 0.36 * (vn((XX - mid) / np.maximum(wide, 1) * 3.0, 0 * XX, 1.0, seed + k) - 0.5)
        out = np.maximum(out, core * grain * strong * (1 + 0.10 * math.sin(turn + 0.9)) * ease(1.25 * (1 - YY / reach)))
    return out


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


# ---- the bait ball

LIGHT, DARK = 4.5, 1.4          # the tone of the ball's marks in uw_silver, and how many steps darker the dark backs among them are: close, so that a turning ball never jumps 20 L* over much of the panel
STORY = 28          # the story's own frame shown as frame 0: the dolphins in the gap, a gannet at the end of its plunge
DOLPHINS = (0.0, 20.0, 41.0)          # px each swims behind the first
PACE = 4.0          # px a frame


def steady(t):
    """0 to 1 at nearly one speed, its ends a little eased, so that no step moves much more than the next."""
    t = np.clip(t, 0, 1)
    return 0.6 * t + 0.4 * ease(t)


def story(k):
    """The story's own time at frame k, 0 to 48."""
    return (k + STORY) % FRAMES


class Ball:
    """The bait ball at one moment: a flattened ball of fish that spins about a leaning axis. U runs along its long axis (right and down on the panel), V across it (down). The dolphins' lane lies along U through its middle; `gap` is the lane's half width at each U, opening ahead of the first
    dolphin and closing behind the last."""

    def __init__(self, P, t):
        turn = 2 * math.pi * t / FRAMES
        self.P, self.t = P, t
        self.a, self.b = P['size']
        self.x, self.y = P['ball']
        self.lean = math.radians(P['lean'] + 3.5 * math.sin(turn + 2.2))
        self.bend = P['bend'] + 1.0 * math.sin(turn + 0.6)
        self.shear = 2.6 * math.sin(turn + 3.6)

    def gap(self, U):
        return self.P['gap'] * np.clip(self.open(U) * 1.5 - 0.5 * (1 - np.clip(np.abs(U) / self.a, 0, 1) ** 2), 0, 1)

    def open(self, U):
        """How far the ball has given way at U, 0 to 1: a little sooner on the side the dolphins come from. It parts as a drop does, dented at both ends, then a thin waist, then two lobes."""
        lead = 0.06 * np.clip(np.asarray(U, float) / self.a, -1, 1)
        return steady((self.t - self.P['part']) / 15.0 + lead) * steady((self.P['join'] - self.t) / 18.0 - lead)

    def uv(self, x, y):
        dx, dy = x - self.x, y - self.y
        c, s = math.cos(self.lean), math.sin(self.lean)
        U, V = dx * c + dy * s, -dx * s + dy * c
        return U, V - self.bend * (1 - (U / self.a) ** 2)

    def xy(self, U, V):
        V = V + self.bend * (1 - (U / self.a) ** 2)
        c, s = math.cos(self.lean), math.sin(self.lean)
        return self.x + U * c - V * s, self.y + U * s + V * c

    def body(self, U, V):
        """For panel places: (how far out, 1 at the edge; v in the closed ball, -b to b; u in the closed ball)."""
        g = self.gap(U)
        o = g / self.P['gap']
        side = np.where(V < 0, -1.0, 1.0)
        v = side * (np.abs(V) - g) * self.b / (self.b + self.P['grow'] * o - g)
        u = U - side * -self.P['slip'] * o - self.shear * v / self.b
        r = np.hypot(u / (self.a - self.P['narrow'] * o), v / self.b)
        inner = g + 8.0 * o * (np.abs(u) / self.a) ** 2.5
        r = np.where(np.abs(V) < inner, 9.0, r)
        return r, v, u

    def place(self, u, v, side):
        """A fish's place on the panel from its place in the closed ball; side: -1 above the fish's path, 1 below it."""
        U = u + self.shear * v / self.b
        o = self.gap(U) / self.P['gap']
        U = U * (1 - self.P['narrow'] * o / self.a) - side * self.P['slip'] * o
        g = self.gap(U)
        V = side * g + v * (self.b + self.P['grow'] * o - g) / self.b
        return self.xy(U, V)


def fish(P):
    """The ball's marks, each a group of fish: (v of its ring, angle round the ring, its number, how long). The rings lie 2 px apart along the turn, and each repeats six times round, so that a sixth of a turn a loop brings every mark to the place of another."""
    a, b = P['size']
    out = []
    for j, v in enumerate(np.arange(-b + 1.0, b, 2.0)):
        R = a * math.sqrt(max(0.05, 1 - (v / b) ** 2))
        n = max(1, int(round(R * math.pi / 3 / P['pitch'])))
        at = [(i + 0.5 * (j % 2) + 0.42 * (_hash(float(i), float(j), 3) - 0.5)) / n * math.pi / 3 for i in range(n)]
        for turn in range(6):
            for i, th in enumerate(at):
                out.append((float(v), th + turn * math.pi / 3, i + 40 * j, 3 if _hash(float(i), float(j), 8) < 0.62 else 4))
    return out


_FISH = {}


def bait_ball(T, P, t, art, half):
    """One half of the ball, half: -1 above the fish's path, 1 below it."""
    B = Ball(P, t)
    if art not in _FISH:
        _FISH[art] = fish(P)
    a, b = P['size']
    U, V = B.uv(XX, YY)
    r, v, u = B.body(U, V)
    turned = t / FRAMES
    # the mass: dark backs above, bright sides and bellies below, darker toward the side away from the sun
    down = np.clip((YY - B.y) / (b * 1.15), -1, 1)
    mass = 3.1 + 1.5 * down - 0.9 * np.clip(u / a, -0.2, 1) ** 2
    rough = 0.16 * (vn(XX, YY, 3.0, 21) - 0.5)
    R = np.sqrt(np.clip(1 - (v / b) ** 2, 0.02, 1)) * a
    ang = np.arcsin(np.clip(u / R, -1, 1))
    shine = 1.4 - 0.4 * float(B.open(0.0))          # the bands are brightest while the ball is whole
    band = shine * glint(ang, v / b, turned)
    inside = (r + rough < 0.93) & (YY >= P['top']) & ((V < 0) == (half < 0))
    T.put(inside, 'uw_silver', whole(mass + 0.7 * band, 2))
    for vj, th, num, long in _FISH[art]:
        th = (th - turned * math.pi / 3 + math.pi) % (2 * math.pi) - math.pi
        if abs(th) > 1.36 or (vj < 0) != (half < 0):
            continue
        loose = _hash(float(num), 5.0, 2)
        R = a * math.sqrt(max(0.05, 1 - (vj / b) ** 2)) * (1.0 + 0.07 * loose)
        uu, vv = R * math.sin(th), vj * 1.03 + P['bow'] * (math.cos(th) - 0.6)
        x, y = B.place(uu, vv, -1 if vj < 0 else 1)
        if not -3 < x < N + 3 or not -3 < y < N + 3:
            continue
        g = shine * float(glint(np.array(th), vj / b, turned))
        dn = min(1, max(-1, (y - B.y) / (b * 1.15)))
        step = LIGHT + 1.5 * dn - 0.9 * max(0, math.sin(th)) ** 2 + 2.2 * g + 0.5 * (loose - 0.5)
        dark = _hash(float(num), 7.0, 4) < 0.5
        slope = math.tan(B.lean) - 2 * B.bend * uu / a ** 2
        x0 = int(math.floor(x + 0.5))
        for c in range(-1, long + (1 if dark else -1)):
            row = math.floor(y + (x0 + c - x) * slope + 0.5)
            if row < P['top']:
                continue
            T.dot(x0 + c, row, 'uw_silver', whole(step - (DARK if c > long - 2 else 0.8 if c == long - 2 else 0), 2))


def glint(ang, high, turned):
    """Bands of glint that run round the ball, a quarter of a turn a loop: 0 to 1."""
    out = 0.0
    for q in range(4):
        at = q * math.pi / 2 - turned * math.pi / 2 + 0.5 * high
        d = (ang - at + math.pi) % (2 * math.pi) - math.pi
        out = out + np.exp(-(d / 0.26) ** 2)
    return out


# ---- dolphins: b back, g grey flank, p pale side, w belly, f fin and flukes, d flipper, k beak

DOLPHIN = {          # 15 px from beak to flukes, heading left: (rows, the beak's column and row in them); the tail beats up and down
    'level': {
        'up': (['.......f........',
                '......ff......ff',
                '..bbbbbbbb...ff.',
                'kkbppbbbbbbbbf..',
                '..wpppgggggg....',
                '...wwwwwww......',
                '....dd..........'], 0, 3),
        'mid': (['.......f........',
                 '......ff........',
                 '..bbbbbbbb......',
                 'kkbppbbbbbbb....',
                 '..wpppggggggbff.',
                 '...wwwwwww....ff',
                 '....dd..........'], 0, 3),
        'down': (['.......f.......',
                  '......ff.......',
                  '..bbbbbbbb.....',
                  'kkbppbbbbbb....',
                  '..wpppgggggb...',
                  '...wwwwwwwgb...',
                  '....dd.....ff..',
                  '...........fff.'], 0, 3)},
    'climb': {
        'up': (['..bbb..........',
                'kkbbbb..f......',
                '..ppbbbff......',
                '..wpppbbbb.....',
                '...wwpgggbb..ff',
                '....dwwwggbbff.',
                '....d..wwggbf..'], 0, 1),
        'mid': (['..bbb..........',
                 'kkbbbb..f......',
                 '..ppbbbff......',
                 '..wpppbbbb.....',
                 '...wwpgggbb....',
                 '....dwwwggbb...',
                 '....d..wwggbb..',
                 '..........gbff.',
                 '............fff'], 0, 1),
        'down': (['..bbb.........',
                  'kkbbbb..f.....',
                  '..ppbbbff.....',
                  '..wpppbbbb....',
                  '...wwpgggbb...',
                  '....dwwwggb...',
                  '....d..wwgbb..',
                  '.........wgb..',
                  '..........ff..',
                  '..........fff.'], 0, 1)}}
GREY = dict(b=('uw_skin_grey', 2.5), f=('uw_skin_grey', 1.5), g=('uw_skin_grey', 6.0), p=('uw_sand', 7.0), w=('uw_white', 7.0), k=('uw_skin_grey', 3.5), d=('uw_skin_grey', 2.0))
TAIL = ('up', 'mid', 'down', 'mid')


def dolphins(T, P, t):
    """The three of them, in file along the lane."""
    for i, back in enumerate(DOLPHINS):
        own = (t - i % 2) // 2 * 2 + i % 2          # each is drawn anew on every second frame, the middle one on the even ones
        U = P['enter'] - PACE * (own - 12) + back
        if not -5 < P['ball'][0] + lane(P, U)[0] < 58:          # no loose tail or beak at the panel's edge
            continue
        # the way they swim: in from the lower right, up through the gap, level toward the upper left
        x, y = P['ball'][0] + lane(P, U)[0], P['ball'][1] + lane(P, U)[1]
        x2, y2 = lane(P, U + 12)
        rise = math.degrees(math.atan2(y2 - lane(P, U)[1], x2 - lane(P, U)[0]))
        pose = 'climb' if rise > 17 else 'level'
        rows, hx, hy = DOLPHIN[pose][TAIL[(int(own) // 2 + 2 * i) % 4]]
        T.sprite(rows, int(math.floor(x + 0.5)) - hx, int(math.floor(y + 0.5)) - hy, GREY)


def lane(P, U):
    """The dolphins' way, from the ball's middle: one long curve."""
    c, s = math.cos(math.radians(P['lean'])), math.sin(math.radians(P['lean']))
    V = P['curve'] * (U / 30.0) ** 2
    return U * c - V * s, U * s + V * c


# ---- gannets

GANNET = {
    'dive': ['.k...',
             'kkw..',
             '.wwwk',
             '.wwwk',
             '..ww.',
             '...y.',
             '...yn'],
    'glide': ['kk....', '.wwk..', '..www.', '...wyn'],
    'up1': ['....yn', 'kk.wy.', '.kwww.', '..ww..', '.k....'],
    'up2': ['....yn', '...wy.', '.wwww.', 'kkww..', '.k....'],
}
BIRD = dict(w=('uw_white', 9.0), k=('uw_black', 1.5), y=('uw_fin_yellow', 7.0), n=('uw_suit', 3.0))


def gannet(T, D, t, flip):
    """One plunge. D: hit, the story frame on which it breaks the surface; path, the (column, row) of its breast frame by frame; glide and rise, the columns where it levels out and swims up again; fade, the frames its trail lasts. The trail is the air it took down: a white thread that breaks into
    single bubbles from the top and thins out."""
    s = (t - D['hit']) % FRAMES
    path = D['path']
    n, deep = len(path), path[-1]
    (xa, ya), (xb, yb) = path[0], deep
    if s < D['fade']:
        tip = path[int(min(s, n - 1))][1] - (6 if s < n else 3)
        for y in range(D['top'], int(tip) + 1):
            age = s - np.interp(y, [q[1] for q in path], range(n))
            life = age / (D['fade'] - n)
            h = _hash(float(y), 1.0, D['seed'])
            x = int(math.floor(xa + (xb - xa) * (y - ya) / (yb - ya) + 0.5))
            if life < 0.5 + 0.5 * h and not (life > 0.3 and y % 3 == 0):
                T.dot(x, y, 'uw_white', whole(9.0 - 5.0 * life, 2))
            if 2.5 < age and life < 0.25 + 0.6 * h and y % 3 != 1:
                T.dot(x + (1 if h < 0.5 else -1), y, 'uw_white', whole(6.5 - 4.0 * life, 2))
    if s < n + 1:
        x, y = path[min(int(s), n - 1)]
        if y > 2:
            T.sprite(GANNET['dive'], x - 2, y - 5, BIRD, flip=flip)
    elif s < n + 3:
        T.sprite(GANNET['glide'], D['glide'], deep[1] - 2, BIRD, flip=flip)
    else:
        u = (s - n - 3) // 2 * 2          # two frames to a stroke
        y = deep[1] - 2 - 1.5 * u
        if y > 1:
            T.sprite(GANNET['up1' if (u // 2) % 2 else 'up2'], D['rise'], int(y) - 2, BIRD, flip=flip)


def splash(T, D, t):
    """The ring a bird leaves in the bright surface, seen from below: a white hole that opens into two unlike level arcs and thins out."""
    s = (t - D['hit'] + 1) % FRAMES
    x = D['path'][0][0] + (2 if D['flip'] else -2)          # beside the trail, not across its top
    if s >= 14:
        return
    wide, tone = min(6, 1 + s // 2), 10 - 0.35 * s
    for c in range(-wide, wide + 1):
        if s < 3 or abs(c) > wide - 3:
            T.dot(x + c, 2, 'uw_white', whole(tone, 2))
        if abs(c) < wide - 1 and (s < 3 or c % 4):
            T.dot(x + c, 1 if s > 2 else 3, 'uw_white', whole(tone - 1, 2))


# ---- the picture

PLAN = {
    True: dict(water=[(0, 8.5), (6, 7.25), (16, 6.0), (30, 4.75), (44, 3.5), (63, 1.75)], depth=4, beams=((-2, 4.0, 0.06, 1.2, 60, 0.0), (19, 2.5, 0.05, 0.9, 50, 0.3), (38, 5.0, 0.08, 1.1, 62, 0.6)),
               top=0, ball=(32.0, 38.0), size=(23.5, 17.0), lean=24.0, bend=1.0, gap=6.0, slip=2.0, grow=2.5, narrow=2.5, pitch=6.4, bow=2.2,
               enter=38.0, part=6.0, join=48.0, curve=2.0,
               dives=(dict(hit=24, path=((58, 2), (56, 8), (54, 15), (52, 20), (51, 23)), glide=44, rise=44, top=5, fade=19, seed=2, flip=True), dict(hit=45, path=((6, 2), (8, 8), (10, 14), (11, 17)), glide=13, rise=13, top=5, fade=17, seed=5, flip=False))),
    False: dict(water=[(0, 8.5), (5, 6.75), (16, 6.25), (25, 6.0), (33, 4.75), (46, 3.25), (63, 1.5)], depth=3, beams=((-2, 4.0, 0.06, 0.6, 60, 0.0), (38, 5.0, 0.08, 0.5, 62, 0.6)),
                top=28, ball=(32.0, 46.5), size=(24.5, 13.0), lean=20.0, bend=1.0, gap=5.2, slip=2.0, grow=3.0, narrow=2.5, pitch=6.4, bow=2.0,
                enter=38.0, part=6.0, join=48.0, curve=2.0,
                dives=(dict(hit=24, path=((63, 2), (62, 8), (61, 15), (60, 20), (59, 23)), glide=55, rise=55, top=5, fade=19, seed=7, flip=True), dict(hit=45, path=((0, 2), (1, 8), (2, 14), (3, 17)), glide=4, rise=4, top=5, fade=17, seed=5, flip=False))),
}
WATER = 'uw_teal'


def scene(art, k=0):
    """One frame as a picture."""
    P, p, t = PLAN[art], beat(k), story(k)
    T = Tones()
    T.put(YY < N, WATER, whole(np.clip(water(P['water'], 0.6) + shafts(P['beams'], p if art else 0), 0, 10), 4))
    surface(T, P['depth'], p)
    if not art:          # nothing changes over the clock: there the surface stands as it does at pose 0
        still = Tones()
        surface(still, P['depth'], 0)
        over = (XX >= 10) & (XX <= 54) & (still.step >= 0)
        T.put(over, 'uw_surface', still.step)
        T.put((XX >= 10) & (XX <= 54) & (YY < 6) & ~over, WATER, whole(np.clip(water(P['water'], 0.6) + shafts(P['beams'], 0), 0, 10), 4))
    for half in (-1, 1):          # the halves turn by turns, so that no one step redraws the whole ball
        bait_ball(T, P, story(((k + (half > 0)) // 2 * 2 - (half > 0)) % FRAMES), art, half)
    dolphins(T, P, t)
    for D in P['dives']:
        splash(T, D, t)
        gannet(T, D, t, D['flip'])
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sardines')


if __name__ == '__main__':
    skies = {'sunlit water': [(y, pk.shade(WATER, s)) for y, s in PLAN[False]['water'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
