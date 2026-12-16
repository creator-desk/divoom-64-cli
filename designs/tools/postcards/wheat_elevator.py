"""wheat-elevator: a tall white grain elevator over ripe wheat in Oklahoma, late on a clear afternoon.

The picture. A concrete elevator stands to the right, seen from near its corner: a rank of joined round silos of one height in cream light, the end of the building in lilac-blue shade, and a
taller square headhouse on top. Gold wheat runs level to the horizon in wind-combed folds; near us a few single bearded ears show what it is. A pale dirt road crosses the middle distance. The sky
goes from slate blue to peach behind one or two long soft clouds. The sun is low on the left.

Something alive. A scissor-tailed flycatcher, pale grey with salmon flanks and a very long forked tail, sits on a fence post at the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two slow waves of wind cross the wheat and the near ears nod as each passes. The red pickup drives off to the left with
a long plume of lit dust that swells, thins and fades. While the road is empty the flycatcher lifts off, opens its tail, loops once and lands. Then the pickup comes in from the right and reaches the
place where it began.

The face. Plain soft sky lies behind the clock and the date. The headhouse stands in the side column at x 55 and beyond; the silos lie below row 28. Nothing at x 10-54 above row 28 changes.

The sky has a ramp of its own, ok_wheat_sky, deeper than ok_sky at the dark end so that the white stands out; it is safe behind the day pair from step 3.45. ok_wheat_dust is dust over wheat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wheat-elevator'
FRAMES, SPEED = 48, 200
META = {"title": "Wheat Country", "category": "nature",
        "description": "A tall white grain elevator stands over ripe Oklahoma wheat while the wind runs through it in waves, a pickup raises dust on a "
                       "dirt road and a scissor-tailed flycatcher loops from its post. #oklahoma #wheat #pixelart"}
TEXT = ('#0B3A22', '#6A0E1C')          # the series' day pair: a prairie-green clock and an oxblood date

# The series' ramps (from tallgrass_bison.py), shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # far prairie and fields in morning or evening haze: slate-teal (0-2), sage (3-5), pale sage (6-7), straw light (8-10)
    'ok_haze': pk.make_ramp(['#3E6E84', '#5E9090', '#8AB096', '#BACA9C', '#E6DEAA', '#FFF0C0']),
    # ripe wheat and dry grass: plum shade (0-2), bronze (3-4), gold (5-6), pale gold (7-8), cream (9-10)
    'ok_wheat': pk.make_ramp(['#52305A', '#8A5048', '#BE803A', '#E4AC46', '#F8D272', '#FFF2B8']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # a clear late-afternoon sky: deep slate blue (0-2), soft blue (3), lilac (4-5), rose (6), peach (7-8), pale gold (9-10)
    'ok_wheat_sky': pk.make_ramp(['#3C5C96', '#6488BE', '#98ACD2', '#D8B6C2', '#F8BE9C', '#FFDCA0']),
    # white concrete in late sun: ok_white a little deeper and warmer, for a wall that fills a third of the panel: blue shade (0-4), lilac (5-6), warm white (7-10)
    'ok_wheat_concrete': pk.make_ramp(['#38487E', '#6274AA', '#94A0C6', '#CCC6D2', '#F5E0C8', '#FFF4DC']),
    # dust raised from a pale dirt road into low sun: gold where it is thin (0-3), apricot (4-6), cream where it is thick (7-10)
    'ok_wheat_dust': pk.make_ramp(['#A86C4C', '#C88A5C', '#E2A66E', '#F2C48C', '#FCE0B4', '#FFF2D8']),
})
FINE = ('ok_wheat_sky',)                     # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='ok_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- the elevator

def elevator(T, P):
    """A slip-form concrete grain elevator seen from near its corner. P: silos (columns of the edges between them, far left to near right), end (edges of the silos on the
    shaded end), top and foot (row at the far end, row at the near corner), head (the headhouse: left, corner and right column, top row)."""
    e, q = P['silos'], P['end']
    a, b, c = e[0], e[-1], q[-1]
    near = np.clip((XX - a) / (b - a), 0, 1) - np.clip((XX - b) / (c - b), 0, 1) * P['turn']
    top = np.round(P['top'][0] + (P['top'][1] - P['top'][0]) * near)
    foot = np.round(P['foot'][0] + (P['foot'][1] - P['foot'][0]) * near)
    # the headhouse first: it stands behind the front rank of silos
    h0, h1, h2, ht = P['head']
    hd = (XX >= h0) & (XX < h2) & (YY >= ht) & (YY <= top)
    lit = XX < h1
    s = np.where(lit, 8.5 - 0.5 * (XX >= h1 - 2), 3.0 - 0.5 * (XX >= h2 - 1))
    T.put(hd, 'ok_wheat_concrete', s)
    T.put(hd & (YY == ht), 'ok_wheat_concrete', np.where(lit, 9.5, 4.0))
    T.put(hd & (YY == ht + 1), 'ok_wheat_concrete', np.where(lit, 6.0, 1.8))
    for x, y, w, h in P['panes']:
        T.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'ok_wheat_concrete', np.where(lit, 3.6, 1.2))
    # the long low gallery over the silos
    g = P['gallery']
    gal = (XX >= a + 2) & (XX < b) & (YY >= top - g) & (YY < top) & ~hd
    T.put(gal, 'ok_wheat_concrete', np.where(XX < b, np.where(YY == top - g, 9.0, 7.0), 3.8))
    # the silos: each a round tube in soft light, all alike in height
    tone = np.zeros((N, N))
    for i, (l, r) in enumerate(zip(e, e[1:])):
        for k in range(5):
            x = XX + (k + .5) / 5 - .5
            u = (x - (l + r - 1) / 2) / ((r - l) / 2)
            on = np.abs(u) <= 1
            th = np.arcsin(np.clip(u, -1, 1))
            tone += on * np.clip(5.0 + 3.4 * np.cos(th + 0.55), 0, 10) / 5
    for i, (l, r) in enumerate(zip(q, q[1:])):
        for k in range(5):
            x = XX + (k + .5) / 5 - .5
            u = (x - (l + r - 1) / 2) / ((r - l) / 2)
            on = np.abs(u) <= 1
            tone += on * np.clip(1.3 + 2.0 * np.cos(np.arcsin(np.clip(u, -1, 1)) + 0.5), 0, 10) / 5
    body = (XX >= a) & (XX < c) & (YY >= top) & (YY <= foot)
    up = (foot - YY) / np.maximum(1, foot - top)
    tone = np.where(tone > 5.0, tone, np.where((XX < b) & (tone < 5.0), 5.0, tone))
    tone = tone + 0.5 * (vn(XX * 1.4, YY * 0.16, 1.0, 3) > 0.72) * -1 + np.where(up < 0.16, -0.5, 0)
    T.put(body, 'ok_wheat_concrete', whole(np.clip(tone, 1.4, 9.6), 2))
    T.put(body & (YY == top), 'ok_wheat_concrete', np.where(XX < b, 9.4, 4.0))          # the slab on top, and its thin shade
    T.put(body & (YY == top + 1), 'ok_wheat_concrete', np.where(XX < b, 5.6, 1.8))


def far_trees(T, P):
    """A low windbreak far off on the horizon, hazy blue-green: how many rows each column stands, by hand."""
    for x, tall in enumerate(P['trees']):
        for j in range(tall):
            T.dot(x, P['horizon'] - j, 'ok_haze', 1.8 if j == tall - 1 else 0.8 if j else 0.4)


def cloud(T, parts, seed=0):
    """One long soft cloud: parts (column, half length, rows above the base, row of the base). Cream top, rose body, lilac underside, flat base, tapering ends."""
    high = np.zeros((N, N))
    base = parts[0][3]
    for x, half, tall, _ in parts:
        u = np.clip(1 - ((XX - x) / half) ** 2, 0, 1)
        high = np.maximum(high, tall * u ** 0.6)
    high = np.round(high)
    d = base - YY
    on = (d >= 0) & (d < high)
    s = np.where(d >= high - 1, 9.0, np.where(d >= high * 0.45, 7.6, 5.6))
    T.put(on, 'ok_mist', s)


# ---- the wheat

def field(T, P):
    """The wheat from the horizon to us, as one level field: folds combed by the wind, thin and pale far off, broad and deep near us."""
    h = P['horizon']
    d = YY - h
    on = d >= 1
    size = np.clip(d / (63 - h), 0.05, 1)
    bow = d - 0.16 * XX * size + 2.2 * size * np.sin(XX / 10.0 + 0.6)
    fold = vn(XX / (30 * (0.35 + size)), np.log(np.maximum(bow + 3, 0.5)) * 4.6, 1.0, P['seed']) - 0.5
    comb = vn(XX / (4 + 8 * size), bow / (0.8 + 0.6 * size), 1.0, P['seed'] + 5) - 0.5
    s = 4.4 - 1.5 * size ** 0.6 + 5.0 * fold * np.clip(d / 4, 0.3, 1) + 2.0 * comb * np.clip(d / 6, 0.2, 1)
    s = s - 0.9 * (YY < curve(P['road'], XX)) * np.clip((d - 1) / 2, 0, 1)       # a shade deeper behind the dust
    T.put(on, 'ok_wheat', whole(np.clip(s - 0.7 * ease((size - 0.6) / 0.4), P['deep'], 7.2), 1))
    T.put(on & (d < 2), 'ok_wheat', 6.0)


def road(T, P):
    """The pale dirt road, a narrow band a little aslant, with a bronze verge on our side."""
    mid = np.round(curve(P['road'], XX))
    T.put((YY >= mid - 1) & (YY <= mid), 'ok_wheat_dust', np.where(YY == mid, 5.4, 7.0) + 0.6 * (vn(XX / 5, YY, 1.0, 4) > 0.6))
    T.put(YY == mid + 1, 'ok_wheat', 3.4 + 0.8 * (vn(XX / 3, YY, 1.0, 8) > 0.5))
    T.put(YY == mid - 2, 'ok_wheat', 5.0 + 0.8 * (vn(XX / 4, YY, 1.0, 9) > 0.5))
    return mid


# an ear of bearded wheat bowed to the right, upright and nodding: j .. s steps 0 .. 9 of ok_wheat
EARS = {
    'big': (['.....r...r',
             '..r..r..r.',
             '...r.r.r..',
             '...r.srr.r',
             '....srqr..',
             '....srp...',
             '...rsrqo..',
             '...srqo...',
             '..rsrpo...',
             '..srqo....',
             '..srpo....',
             '...qo.....',
             '...o......'],
            ['..........',
             '......r..r',
             '...r..r.r.',
             '....r.rr..',
             '.....srr.r',
             '....rsrp..',
             '....srqo..',
             '...rsrqo..',
             '..rsrpo...',
             '..srqo....',
             '..srpo....',
             '...qo.....',
             '...o......']),
    'mid': (['...r..r',
             '.r.r.r.',
             '..rsrr.',
             '..rsqr.',
             '..srpo.',
             '.rsrqo.',
             '.srqo..',
             '..rpo..',
             '..o....'],
            ['.......',
             '...r..r',
             '..r.rr.',
             '...rsqr',
             '..rsrpo',
             '.rsrqo.',
             '.srqo..',
             '..rpo..',
             '..o....']),
    'small': (['..r.r', '.r.r.', '..sr.', '.srp.', '.srp.', '.rqo.', '..o..'],
              ['.....', '..r.r', '..srr', '.ssp.', '.srp.', '.rqo.', '..o..']),
}


def ear(T, kind, x, foot, nod, light=0.0):
    """One ear whose last row is `foot`, its stem running down from there, a dark gap round it."""
    rows = EARS[kind][nod]
    px = {(x + i, foot - len(rows) + 1 + j): ch for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.'}
    bottom = min(a for a, b in px if b == foot)
    for a, b in px:
        if (a + 1, b) not in px and px[a, b] in 'opq':
            T.dot(a + 1, b, 'ok_wheat', 1.8)
    for y in range(foot + 1, N):
        T.dot(bottom - (y - foot) // 4, y, 'ok_wheat', 5.5 - 0.2 * (y - foot))
        T.dot(bottom + 1 - (y - foot) // 4, y, 'ok_wheat', 1.8)
    for (a, b), ch in px.items():
        T.dot(a, b, 'ok_wheat', 'jklmnopqrs'.index(ch) + light)


# ---- what moves

TRUCK = ['..lll......',
         '.lvggr.....',
         'llllrrlllll',
         'orrrrdrrrrd',
         'rkkrddddkkd',
         '.kk.....kk.']
TRUCK_INK = dict(l='#F08C64', r='#C23C32', d='#8A2438', g='#2C3458', v='#8CA8C0', k='#2A1830', o='#FFF0C0')

# the scissor-tailed flycatcher: g pale grey, G its shade, w dark wing, W wing edge, p salmon, t black tail, u pale tail edge, b bill, e eye
BIRD = {
    'sit': ['..gg......',
            'begGg.....',
            '.gggwG....',
            '.ggwWww...',
            '.gpwwWw...',
            '..ppwww...',
            '...p.tw...',
            '.....utt..',
            '......ut..',
            '......ut..',
            '.......ut.'],
    'ready': ['.gg.......',
              'begGg.....',
              '.ggwwG....',
              '.gpwWwww..',
              '..ppwwwtt.',
              '...p..uttt',
              '.......u.t'],
    'up': ['......w.....',
           '.....wW.....',
           '....wWw.....',
           '.g.wWw......',
           'begGwwpttt..',
           '.ggppppuuttt',
           '..gg........'],
    'down': ['.g..........',
             'begGGpptttt.',
             '.ggwwpp.uutt',
             '...Wwwp.....',
             '...wWw......',
             '....Ww......',
             '....w.......'],
    'open': ['......w.....',
             '.....wW...tt',
             '.g..wWw.ttuu',
             'begGwwpttu..',
             '.gggppptuu..',
             '..gg...uttt.',
             '..........tt'],
}
BIRD_INK = dict(g='#DCE0EC', G='#A4ACC8', w='#3C3450', W='#7C7490', p='#F4805C', t='#241C38', u='#F4ECE4', b='#241C38', e='#241C38')


def lay_sprite(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    wide = max(len(q) for q in rows)
    for j, row in enumerate(rows):
        row = row.ljust(wide, '.')
        for i, ch in enumerate(row[::-1] if flip else row):
            a, b = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= a < N and 0 <= b < N:
                im[b, a] = rgb(ink[ch])


LAP, STEP = 96, 3                      # the pickup drives 3 px a pose and comes round every 96 px, once a loop


def truck_at(p, P):
    """The column of the pickup's front at pose p; it drives to the left."""
    return (P['truck'] - STEP * p + 30) % LAP - 30


def dust(im, p, P, mid, tower):
    """Dust hangs where it was raised: every second pose the pickup leaves a ball behind it that swells, climbs and thins for 18 poses. The balls overlap into one long soft plume
    with a lumpy crown, cream where the low sun catches each top and apricot below. It is laid over the wheat in five strengths: both are gold, so nothing turns grey. In front of the
    elevator (tower: its step at each pixel, -1 elsewhere) it lifts the concrete along its own ramp instead."""
    veil = np.zeros((N, N))
    for age in range(18, -1, -1):
        x = truck_at(p - age, P) + 11
        born = (p - age) % BEATS
        if born % 2 or x > N + 8 or x < -12:
            continue
        a, b = _hash(born, 1, 5), _hash(born, 2, 9)
        big = (1.6 + 3.0 * ease(age / 12.0)) * P['puff'] * (0.85 + 0.35 * a)
        cx, cy = x + 0.2 * age, float(curve(P['road'], np.clip(x, 0, 63))) - 0.3 - (0.22 + 0.20 * b) * age * P['puff']
        u, v = (XX - cx) / (1.35 * big), (YY - cy) / big
        q = u * u + v * v + 0.5 * (vn(XX, YY, 2.2, 11) - 0.5)
        thick = np.clip(1.5 * (1.05 - q), 0, 1) * (1 - ease((age - 5) / 14.0)) * 0.97
        thick = np.ceil(thick * 5 - 0.35) / 5 * (YY <= mid)
        c = colours('ok_wheat_dust', whole(np.clip(8.2 - 2.4 * v - 0.8 * u, 5.5, 9.6), 1))
        veil = 1 - (1 - veil) * (1 - np.clip(thick, 0, 1))
        im[:] = im + (c - im) * np.clip(thick, 0, 1)[..., None]
    on = (tower >= 0) & (veil > 0)
    im[on] = colours('ok_wheat_concrete', whole(tower + (8.8 - tower) * veil, 2))[on]


def wave(p, x, y, P):
    """The steps the wind adds at a place and pose: a bright crest with a soft trough behind it, two of them a loop, running to the right and toward us."""
    d = y - P['horizon']
    u = (x * 0.9 + d * 2.6 + 5 * np.sin(x / 13.0 + 1)) / 78.0 - p / (BEATS / 2)
    u = u - np.floor(u)
    v = np.where(u < 0.5, 2.0 * np.sin(u / 0.5 * math.pi) ** 2, -0.8 * np.sin((u - 0.5) / 0.5 * math.pi) ** 2)
    return v * np.clip(d / 5, 0.35, 1)


# ---- the picture

PLAN = {
    True: dict(
        horizon=39, seed=2, deep=2.0, sky=[(0, 0), (10, 0.5), (20, 1.6), (28, 3.0), (34, 4.75), (39, 7.0)], dark=None,
        clouds=[[(4, 20, 3, 30), (12, 8, 4.4, 30), (-2, 8, 3.6, 30)], [(8, 12, 2.0, 21), (10, 6, 3, 21)]],
        trees=[4, 5, 5, 5, 4, 4, 3, 3, 4, 4, 3, 3, 2, 2, 2, 1],
        tower=dict(silos=[17, 20.5, 24, 28, 32.5, 38, 44], end=[44, 49.5, 54.5, 59], turn=0.3, top=(18, 12), foot=(40, 42), head=(35, 42, 49, 3), gallery=2,
                   panes=[(37, 7, 3, 1)]),
        road=[(0, 49.4), (63, 46.6)], truck=20, puff=1.0,
        ears=[('small', 20, 58, 0), ('small', 35, 57, 0), ('small', 59, 57, 0), ('mid', 47, 60, 0), ('mid', 28, 62, 0), ('big', 14, 66, 0), ('big', 37, 66, 0), ('big', 53, 66, 0)],
        post=(8, 59), bird=(1, 58)),
    False: dict(
        horizon=45, seed=2, deep=3.0, sky=[(0, 2.5), (4, 3.45), (22, 3.45), (29, 3.6), (35, 4.5), (40, 5.75), (45, 7.25)], dark=(76, 4, 13.5, -3.4, 2.4),
        clouds=[[(6, 18, 2.4, 37), (12, 8, 3.4, 37)]], trees=[3, 4, 4, 4, 3, 3, 2, 2, 3, 3, 2, 2, 2, 1, 1],
        tower=dict(silos=[27, 30.5, 34.5, 39, 44, 49.5, 55], end=[55, 59.5, 63.5], turn=0.2, top=(33, 29), foot=(46, 48), head=(55, 59, 63, 19), gallery=1,
                   panes=[(56, 22, 2, 1)]),
        road=[(0, 52.4), (63, 50.0)], truck=20, puff=0.8,
        ears=[('small', 17, 60, 0), ('small', 31, 59, 0), ('small', 43, 61, 0), ('small', 57, 59, 0), ('mid', 24, 65, 0), ('mid', 37, 66, 0), ('mid', 51, 65, 0)],
        post=(8, 62), bird=(1, 61)),
}
_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], P['dark'], 'ok_wheat_sky')
    far_trees(A, P)
    for c in P['clouds']:
        cloud(A, c)
    elevator(A, P['tower'])
    field(B, P)
    mid = road(B, P)
    # the elevator's shade along its foot and over the wheat on the far side of it from the sun
    foot = np.array([np.where(A.name[:, x] == A.index('ok_wheat_concrete'))[0].max(initial=-1) for x in range(N)])
    low = foot.max()
    on = ((YY - foot == 1) & (foot > 0)) | ((XX > P['tower']['end'][-1] - 1) & (YY > low - 1) & (YY <= low + 1))
    B.put(on & (YY < mid - 1), 'ok_wheat', 2.5)
    uncross(B, 9)
    # the elevator's foot stands a row or two into the wheat
    t = A.name == A.index('ok_wheat_concrete')
    B.step[t], B.name[t] = -1, -1
    _STILL[art] = A, B, mid
    return _STILL[art]


# the flycatcher: pose -> (drawing, columns and rows from its perch, mirrored)
FLIGHT = {12: ('ready', 0, 0, True), 13: ('up', 3, -8, True), 14: ('down', 4, -14, True), 15: ('open', 4, -20, True), 16: ('up', 2, -23, False), 17: ('open', -1, -19, False),
          18: ('down', 0, -14, False), 19: ('open', 2, -8, True), 20: ('ready', 0, 0, True)}


def frame_at(p, art):
    P = PLAN[art]
    A, B, mid = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    B.lay(im, whole(wave(p, XX, YY, P), 2), ('ok_wheat',))
    dust(im, p, P, mid, np.where(A.name == A.index('ok_wheat_concrete'), A.step, -1))
    x = truck_at(p, P)
    lay_sprite(im, TRUCK, x, int(mid[0, min(63, max(0, x + 5))]), TRUCK_INK)
    F = Tones()
    for kind, x, foot, _ in P['ears']:
        w = float(wave(p, np.array(x + 3.0), np.array(foot - 4.0), P))
        ear(F, kind, x, foot, 1 if w > 0.8 else 0, light=0.0)
    F.lay(im)
    x, y = P['post']
    W = Tones()
    for j in range(y, N):
        W.dot(x, j, 'ok_wood', 6.5)
        W.dot(x + 1, j, 'ok_wood', 3.0)
    W.lay(im)
    kind, dx, dy, flip = FLIGHT.get(p, ('sit', 0, 0, True))
    bx, by = P['bird']
    rows = BIRD[kind]
    if kind == 'sit':
        by += 4
    lay_sprite(im, rows, bx + dx, by + dy, BIRD_INK, flip)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'wheat')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ok_wheat_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
