"""glowing-bay: two kayaks on a dark calm bay at night, their paddles stirring up blue-green light, on a 64x64 LED panel, in the Prince Edward Island series.

The picture. A red kayak comes toward the left with its bow up the panel, 28 px long, seen a little from behind; its paddler wears a yellow life jacket and a small warm light stands on the deck behind the seat. Where the
blade goes through the water the tiny living things in it shine: a bright curl winds up at the blade, spreads, breaks into sparks and fades into the blue-black. The same light runs as a thin edge under the hull and as
broken sparks behind the stern. A second, smaller kayak with its own small glow passes far off. On the right a low cliff of red sandstone stands dark, with a brick edge toward the open bay, grass and three spruces on top
and a thin line of glowing lap at its foot. Above are stars of unlike brightness and a faint Milky Way.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0 is the height of a stroke on the near side. One more on the far side follows, then the paddle is laid across the deck, the kayak glides,
and the paddler trails a hand in the water with sparks running off the fingers. The far kayak goes off the panel at the left and comes out from behind the cliff again; two fish dart by as short glowing streaks. Two more
strokes lead back to the beginning.

The face. The horizon lies eight rows lower and the cliff keeps to the right-hand side. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: `curl` (the light a blade leaves, by age), `wake` (sparks carried back with the water, which closes exactly over a loop), `HULL`, `PADDLER`, `PADDLE` and `near_kayak`, `cliff` (a dark headland from a
hand-laid outline). Ramps, text pair and the other helpers are the opener's (red_cliffs_cavendish.py); `pe_glow_bay` is the bay and its light on one bluer ramp."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'glowing-bay'
FRAMES, SPEED = 48, 200
META = {"title": "Glowing Bay", "category": "nature",
        "description": "A summer night on a calm Prince Edward Island bay: every paddle stroke of two kayaks stirs up blue-green light, under the stars and a dark red cliff. "
                       "#pei #kayak #pixelart"}
# the series' light pair, for dusk and night: a clock in pale mint and a date in dusty clay rose
TEXT_LIGHT = ('#E4FFEA', '#FFC6A4')
TEXT_LIGHT_MAX_LUMA = 0.101

# The series' ramps, as the opener has them, and this design's own, pe_glow_*: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'pe_night': pk.make_ramp(['#050A28', '#0C1846', '#1A2E6C', '#3E4C90', '#8884C0', '#F6EEE6']),
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    'pe_lamp': pk.make_ramp(['#1C1E5A', '#5C2C68', '#BC5450', '#FF983E', '#FFD270', '#FFF6D2']),
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the bay at night and the living light in it: ink (0-1), night blue (2-3), blue (4-5), blue-green (6-7), pale aqua (8), near white (9-10)
    'pe_glow_bay': pk.make_ramp(['#081234', '#10285C', '#165088', '#2296B4', '#66E0D6', '#E6FFF4']),
})
FINE = ('pe_night',)          # ramps laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the story: 32 poses, four paddle strokes of four poses each, and a long rest between them

# what the near paddler does in each pose
DOING = (['pull', 'late', 'over', 'fcatch', 'fpull', 'flate', 'stow', 'rest', 'rest', 'lean', 'dip'] + ['trail'] * 7 + ['dip', 'lean', 'rest', 'rest', 'stow', 'catch', 'pull', 'late', 'over', 'fcatch', 'fpull', 'flate', 'over', 'catch'])
NEAR, FAR = [0, 24], [4, 28]          # the poses in which a stroke is at its full length, near side and far side
# how many pixels the water slips back past the kayak in each pose; they add up to SLIP
SPEED_AT = [2, 2, 1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 2, 2, 1, 2, 2, 2, 1, 2]
SLIP = sum(SPEED_AT)
DRIFT = [-1] + [-2] * 10 + [-1] * 4 + [0] * 10 + [-1] * 7          # the near kayak creeps ahead as it is paddled and drops back with the swell
HAND = (11, 17)                       # the first and the last pose with the fingers in the water


def slipped(a, b):
    """How far the water has slipped back from pose a to the later pose b."""
    return sum(SPEED_AT[q % BEATS] for q in range(a + 1, b + 1))


# ---- the two versions

PLAN = {
    False: dict(horizon=30, hull=(6, 44), far=35, seed=23),
    True: dict(horizon=22, hull=(6, 38), far=27, seed=4),
}
TILT = 0.20                           # rows the water's slip falls for each column it goes back


# ---- living light: steps added to the water's own ramp

def soft(x, y, rx, ry):
    """A round patch lying on the water, 1 in the middle and 0 at its rim."""
    return np.clip(1 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1)


# one stirred curl by age in poses: how bright, its size across, how far it has wound up (turns), how much of it has broken
CURL = [(5.0, 5.2, 0.35, 0.0), (7.2, 8.4, 0.90, 0.0), (6.8, 9.8, 1.05, 0.16), (5.9, 11.0, 1.15, 0.28), (5.0, 12.0, 1.25, 0.38), (4.2, 13.0, 1.30, 0.46), (3.4, 13.8, 1.35, 0.50),
        (2.7, 14.4, 1.4, 0.56), (2.1, 15.0, 1.4, 0.62), (1.5, 15.4, 1.4, 0.68), (1.0, 15.8, 1.4, 0.72), (0.5, 16.0, 1.4, 0.75)]


def curl(E, x, y, age, strength=1.0, size=1.0, turn=1, seed=1):
    """The light a blade leaves: a soft pool with one open curl winding up in it, which widens, breaks into sparks and goes out."""
    if not 0 <= age < len(CURL):
        return
    bright, r, turns, worn = CURL[age]
    bright, r = bright * strength, r * size
    best = np.zeros((N, N))
    n = 90
    for i in range(n + 1):
        u = i / n                                                     # 0 at the heart, 1 at the tail
        a = turn * (2 * math.pi * turns * u) + 0.5
        q = r * (0.10 + 0.90 * u ** 0.8)
        px, py = x + q * math.cos(a), y + 0.42 * q * math.sin(a)
        best = np.maximum(best, np.clip(1.4 - np.hypot(XX - px, (YY - py) * 1.4) / (1.8 - 0.7 * u), 0, 1) * (1 - 0.35 * u))
    torn = vn(XX, YY * 1.9, 2.6, seed + 7)
    best *= np.clip((torn - worn * 0.75) * 6 + (1 if worn == 0 else 0), 0, 1)
    far = np.hypot((XX - x) / (1.15 * r), (YY - y) / (0.52 * r)) + 0.5 * (vn(XX, YY * 2.2, 3.2, seed) - 0.5)
    pool = np.select([far < 0.42, far < 0.68, far < 0.92, far < 1.18], [0.56, 0.46, 0.32, 0.16], 0)
    np.maximum(E, bright * best, out=E)
    np.maximum(E, bright * pool * (0.8 if age == 1 else 1.0), out=E)
    for i in range(int(11 * size)):                                   # loose sparks thrown clear of it
        a, q = 2 * math.pi * float(_hash(float(i), 1.0, seed)), r * (0.75 + 0.55 * float(_hash(float(i), 2.0, seed)))
        cx, cy = int(x + q * math.cos(a)), int(y + 0.45 * q * math.sin(a))
        if age and 0 <= cx < N and 0 <= cy < N:
            E[cy, cx] = max(E[cy, cx], bright * (0.45 + 0.4 * float(_hash(float(i), 3.0, seed))))


def streak(E, x0, y0, x1, y1, bright, fat=1.0):
    """The light along a blade's way through the water, brightest where the blade is now."""
    for i in range(25):
        u = i / 24
        px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 1.2 * math.sin(math.pi * u)
        np.maximum(E, bright * (0.25 + 0.75 * u) * np.clip(1.3 - np.hypot((XX - px) / 1.6, YY - py) / fat, 0, 1), out=E)


# broken sparks in the wake: (place along the slip, -1 .. 1 across it, length, brightness)
SPARKS = [(float((i * 7.31) % SLIP), float(2 * _hash(float(i), 1.0, 5) - 1), 1 + int(2.6 * _hash(float(i), 2.0, 5) ** 1.5), 0.55 + 0.45 * float(_hash(float(i), 3.0, 5))) for i in range(46)]


def wake(E, x, y, p, reach, wide, bright, share=1.0):
    """Sparks left behind a stern or a hand: a field that widens and goes out, never two lines."""
    for i, (a, v, long_, b) in enumerate(SPARKS):
        if i >= share * len(SPARKS):
            break
        s = (a + slipped(0, p % BEATS)) % SLIP
        if s > reach:
            continue
        q = 0                                                         # the pose in which this spark was stirred
        while q < BEATS and slipped(p - q, p) < s:
            q += 1
        made = sum(SPEED_AT[(p - q - j) % BEATS] for j in range(3)) / 6
        e = bright * b * (0.25 + 0.75 * made) * (1 - s / reach) ** 0.8
        cx, cy = int(x + s + 0.5), int(math.floor(y + TILT * s + v * wide * (0.25 + s / reach) + 0.5))
        for j in range(long_):
            if 0 <= cx + j < N and 0 <= cy < N:
                E[cy, cx + j] = max(E[cy, cx + j], e * (1 - 0.25 * j))


# ---- the near kayak, its bow up and to the left: W pale ends, r R hull in light and shade, d deck, k cockpit, o deck light

HULL = ['WW..........................',
        'wWdd........................',
        '.wrrdddd....................',
        '..Rrrrrrddddd...............',
        '...RRrrrrrrrkkkkkk..........',
        '......RRrrrrrkkkkkkdd.....WW',
        '.........RRRrrrrrrrrrddddWWw',
        '..............RRRRrrrrrrrrw.',
        '....................RRRRRR..']
HULL_INK = dict(W=('pe_white', 5.4), w=('pe_white', 2.6), d=('pe_berry', 5.6), r=('pe_berry', 4.0), R=('pe_berry', 2.0), k=('pe_mussel', 0.6))
SEAT = (12, 4)                        # the cockpit's left end from the hull's upper left corner
# the paddler from a little behind: h hair, b head band, s skin, v life jacket, V its shade, a sleeve
PADDLER = {
    'up': ['..hhh..', '.shhhh.', '.sshhh.', '..sss..', '.vvvVV.', 'avvvVVa', 'avvvVVa', '.vvvVV.'],
    'lean': ['.......', '...hhh.', '..shhhh', '..sshhh', '..vsss.', '.vvvVVa', 'avvvVVa', '.vvvVV.'],
}
PADDLER_INK = dict(h=('pe_fox', 1.6), s=('pe_skin', 6.0), v=('pe_butter', 5.4), V=('pe_butter', 3.4), a=('pe_blue', 4.6))
# the paddle: the ends of its shaft from the seat's middle, the near blade first
PADDLE = {
    'catch': ((-11, 5), (6, -4)),
    'pull': ((9, 8), (-10, -6)),
    'late': ((10, 6), (-10, -6)),
    'over': ((11, 5), (-10, -6)),
    'fcatch': ((9, -6), (-8, -1)),
    'fpull': ((-8, -6), (8, -3)),
    'flate': ((-8, -7), (8, -4)),
    'stow': ((-13, 4), (4, -2)),
    'rest': ((-14, 3), (2, 0)),
}
for _pose in ('lean', 'dip', 'trail'):
    PADDLE[_pose] = PADDLE['rest']

WET = {'catch': 0, 'pull': 0, 'late': 0, 'fcatch': 1, 'fpull': 1}          # which blade is in the water
LAID = ('rest', 'lean', 'dip', 'trail')                                  # the paddle lies across the deck


def paddle(T, x, y, pose):
    """The paddle in front of the paddler, who hides its middle; (x, y): the middle of the seat."""
    a, b = PADDLE[pose]
    for c, r in pk.line(x + a[0], y + a[1], x + b[0], y + b[1]):
        T.dot(c, r, 'pe_wood', 5.6)
    for end, (c, r) in enumerate((a, b)):
        o = b if end == 0 else a
        out, down = (1 if c > o[0] else -1), (1 if r > o[1] else -1)
        wet = pose in WET and end == WET[pose]
        if pose in LAID and end == 1:
            continue                                                      # behind the paddler
        for dx, dy, s in ((1, 0, 6.8), (2, 0, 6.8), (1, down, 4.8), (2, down, 5.8), (3, down, 5.8)):       # a blade of two rows along the shaft
            T.dot(x + c + out * dx, y + r + dy, *(('pe_glow_bay', 9.6 if dy == 0 else 9.0) if wet else ('pe_white', s)))


def near_kayak(T, x, y, p):
    """The near kayak with the upper left corner of its hull at (x, y), lit from below by the light it stirs."""
    pose = DOING[p % BEATS]
    sx, sy = x + SEAT[0] + 3, y + SEAT[1]
    if pose[0] == 'f':
        paddle(T, sx, sy, pose)                                           # a stroke on the far side: beyond the hull
    T.sprite(HULL, x, y + len(HULL) - 1, HULL_INK)
    T.dot(x + 22, y + 5, 'pe_lamp', 8.2)                                  # the warm deck light
    T.dot(x + 23, y + 5, 'pe_lamp', 5.6)
    under = {'pull': 1.0, 'late': 0.8, 'over': 0.5}.get(pose, 0.0)
    for i in range(8, 26):       # its lowest row takes the glow
        rows = [j for j, row in enumerate(HULL) if row[i] in 'rR']
        if rows and under:
            T.dot(x + i, y + max(rows), 'pe_glow_bay', 3.6 + 2.6 * under)
    if pose[0] != 'f':
        paddle(T, sx, sy, pose)
    leaning = pose in ('dip', 'trail', 'lean')
    T.sprite(PADDLER['lean' if leaning else 'up'], sx - 3, sy + 1, PADDLER_INK)
    ink = PADDLER_INK['a']
    a, b = PADDLE[pose]
    if leaning:
        for c, r in [(3, -1), (4, 0), (5, 1)] + ([(5, 2), (6, 3)] if pose != 'lean' else []):
            T.dot(sx + c, sy + r, *ink)
        if pose != 'lean':
            T.dot(sx + 6, sy + 4, 'pe_skin', 7.0)
    else:
        for side in (-1, 1):                                              # each arm from its shoulder to a hand on the shaft
            at = [q for q in pk.line(sx + a[0], sy + a[1], sx + b[0], sy + b[1]) if q[0] == sx + 5 * side]
            if at:
                for c, r in pk.line(sx + 3 * side, sy - 2, *at[0]):
                    T.dot(c, r, *ink)
                T.dot(*at[0], 'pe_skin', 6.6)
    if pose in ('pull', 'late'):                                          # and so do the paddler's elbow and back
        for c, r, s in ((3, 0, 6.4), (2, 1, 5.6), (3, -1, 5.0)):
            T.dot(sx + c, sy + r, 'pe_glow_bay', s)


# the far kayak, 11 px, its bow to the left
FAR_KAYAK = ['.....hh....', '.....ss....', '....vvVa...', 'W...vvV...W', '.rrrrrrrrr.']
FAR_INK = dict(h=('pe_fox', 1.0), s=('pe_skin', 5.0), v=('pe_berry', 4.6), V=('pe_berry', 3.0), a=('pe_blue', 3.4), W=('pe_white', 6.0), r=('pe_butter', 3.4))
FAR_PADDLE = [((0, 0), (10, -3)), ((1, -3), (10, 0))]


def far_place(p):
    """The far kayak's left end: out from behind the cliff and off the panel at the left, two pixels a pose."""
    return 15 - 2 * p if p <= 13 else 15 + 64 - 2 * p


def far_kayak(T, x, wl, p):
    a, b = FAR_PADDLE[(p // 4) % 2]
    for c, r in pk.line(x + a[0], wl - 2 + a[1], x + b[0], wl - 2 + b[1]):
        T.dot(c, r, 'pe_wood', 5.0)
    T.sprite(FAR_KAYAK, x, wl - 1, FAR_INK)
    for c, r in (a, b):
        T.dot(x + c, wl - 2 + r, 'pe_white', 6.4)


# ---- land and sky

CLIFF = {       # crest and nose, from the panel's right edge to the water: (column, rows above the foot)
    True: dict(foot=30, line=[(64, 18), (58, 18), (53, 17), (49, 17), (46, 15), (45, 12), (46, 10), (44, 8), (43, 5), (44, 3), (41, 2), (39, 1), (39, 0)], trees=[(50, 'low'), (56, 'tall'), (61, 'mid')]),
    False: dict(foot=38, line=[(64, 18), (60, 18), (57, 17), (54, 15), (53, 13), (54, 10), (52, 8), (51, 6), (52, 4), (49, 2), (47, 1), (47, 0)], trees=[(57, 'low'), (61, 'mid')]),
}
# the rock's planes: (share of the way from the nose to the panel's edge, tone), and long thin joints: (row above the foot, from, to)
FACES = [(0.0, 1.0), (0.14, 1.9), (0.30, 0.5), (0.40, 1.1), (0.62, 1.7), (0.70, 0.4), (0.82, 1.0)]
JOINTS = [(3, 0.0, 0.5), (5, 0.36, 1.0), (8, 0.05, 0.62), (11, 0.5, 1.0), (12, 0.0, 0.3), (14, 0.2, 0.8)]


# the spruces on top, drawn by hand: g needles, l the side toward the open sky, t trunk
TREES = {
    'tall': ['...g...', '...g...', '..lg...', '...gg..', '..lgg..', '.l.ggg.', '..lgg..', '.llggg.', 'l.lggg.', '.llgg.g', 'l.lgggg', '...t...'],
    'mid': ['...g..', '...g..', '..lgg.', '...gg.', '.l.gg.', '..lggg', '.llgg.', 'l.lggg', '...t..'],
    'low': ['..g..', '..g..', '.lg..', '..gg.', '.lgg.', 'l.ggg', '..t..'],
}


def cliff(T, art):
    P = CLIFF[art]
    foot = P['foot']
    pts = [(x, foot - h + 0.5) for x, h in P['line']] + [(64, foot + 0.5)]
    on = poly(pts)
    nose = np.array([min([x for x in range(N) if on[y, x]], default=64) for y in range(N)])[:, None]
    top = np.array([min([y for y in range(N) if on[y, x]], default=64) for x in range(N)])[None, :]
    wide = 64 - P['line'][-1][0]
    u = (XX - 64 + wide) / wide
    s = np.full((N, N), 1.0)
    for a, tone in FACES:
        s = np.where(u + 0.012 * (foot - YY) >= a, tone * 0.7, s)
    for h, a, b in JOINTS:
        row = foot - h - (u > (a + b) / 2)                                     # each joint steps up a row half way along
        s = np.where((YY == row) & (u >= a) & (u <= b), s - 0.6, s)
    T.put(on, 'pe_cliff', np.clip(s, 0.2, 2.0))
    T.put(on & (XX == nose), 'pe_cliff', 3.8)                               # the faint brick edge toward the open bay
    T.put(on & (XX == nose) & ((foot - YY) % 5 == 2), 'pe_cliff', 2.6)
    hang = 1 + (vn(XX, YY * 0, 2.0, 4) > 0.5)
    turf = on & (top < foot - 10)
    T.put(turf & (YY < top + hang), 'pe_field', 0.8)
    T.put(turf & (YY == top), 'pe_field', 2.0)
    T.put(on & (top >= foot - 10) & (YY == top), 'pe_cliff', 2.9)
    for x, tall in P['trees']:
        rows = TREES[tall]
        T.sprite(rows, x - len(rows[0]) // 2, int(top[0, x]), dict(g=('pe_field', 0.8), l=('pe_field', 2.4), t=('pe_wood', 0.6)))
    return on


# hand-placed stars: (column, row, step)
STARS = {
    True: [(3, 3, 8.6), (9, 10, 6.4), (14, 2, 7.0), (20, 8, 9.6), (27, 4, 6.6), (31, 12, 7.4), (36, 2, 8.8), (41, 9, 6.6), (45, 4, 9.2), (5, 17, 7.2), (16, 15, 6.6), (24, 17, 8.2), (38, 16, 6.4), (11, 6, 6.2), (52, 2, 6.8), (33, 7, 6.2), (1, 12, 6.6), (62, 1, 7.4), (41, 13, 8.0)],
    False: [(2, 3, 8.6), (7, 9, 6.6), (13, 2, 7.4), (4, 15, 9.4), (11, 19, 6.6), (2, 23, 7.2), (15, 11, 8.0), (48, 2, 8.4), (53, 7, 6.6), (59, 3, 9.4), (62, 10, 6.8), (49, 13, 7.2), (10, 26, 8.0), (47, 22, 6.4), (30, 27, 6.6), (39, 26, 7.6), (21, 26, 7.0), (27, 1, 7.4), (36, 2, 6.6)],
}
# the stars that show again in the bay: (column, row, step added)
MIRRORED = {True: [(3, 32, 2.0), (29, 33, 2.4), (33, 31, 2.0)], False: [(4, 41, 2.6), (39, 34, 2.2), (2, 58, 2.2), (30, 37, 2.2)]}


def milky(T, art):
    """A faint Milky Way, a step and a half at most, leaning up to the right clear of the text."""
    pts = [(-6, 25), (10, 16), (26, 6), (40, -6)] if art else [(-8, 30), (2, 20), (9, 8), (14, -6)]
    xs = [a for a, _ in pts]
    if art:
        d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / 5.5
    else:
        d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / 9.0
    band = np.exp(-(d * 1.2) ** 2) * (0.45 + 0.9 * vn(XX + YY * 0.8, YY - XX * 0.3, 5.0, 12)) - 0.5 * np.exp(-((d - 0.2) / 0.25) ** 2)
    lift = whole(1.9 * np.clip(band, 0, 1), 2)
    if not art:
        lift = np.where((XX > 15) & (YY < 26), 0, lift)
    T.step = np.where(T.name == T.index('pe_night'), T.step + lift, T.step)


def bay(T, top, p):
    """The calm bay: the night sky's blue at the horizon sinking to blue-black near us, with a few long level swells that roll one place nearer in a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 4.6 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 10.0, YY / 2.2, 1.0, 2) - 0.5) + 0.4 * (vn(XX / 4.0, YY, 1.0, 3) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.6 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 2, 8, 18, 42], [4.0, 3.4, 2.5, 1.7, 1.2]) + np.where(roll > 0.5, 0.5, np.where(roll < -0.6, -0.5, 0))
    T.put(YY >= top, 'pe_glow_bay', s)


FISH = [(13, 0, 0), (15, -9, 4)]      # the pose each starts in, and its place beside the first


def scene(art, p=0):
    P = PLAN[art]
    top = P['horizon']
    T = Tones()
    stops = [(0, 2.5), (10, 3.25), (top - 4, 5.0), (top, 6.0)]
    sky(T, stops, ramp='pe_night')
    milky(T, art)
    for x, y, s in STARS[art]:
        T.dot(x, y, 'pe_night', s)
    bay(T, top, p)
    foot = CLIFF[art]['foot']
    nose = CLIFF[art]['line'][-1][0]
    far = np.select([XX < 9, XX < 27, XX < 46], [1, 2, 1], 0)                      # the low far shore
    T.put((YY >= top - far) & (YY < top) & (XX < 46), 'pe_mussel', 3.4)
    # the cliff's dark image in the bay
    inside = XX - nose - 1 - 0.9 * (YY - foot) - 7 * (vn(XX * 0, YY, 1.0, 9) - 0.3)
    T.step = np.where(YY > foot, np.clip(T.step - whole(1.4 * np.clip(inside / 8, 0, 1) * np.clip((foot + 10 - YY) / 6, 0, 1), 2), 0.4, 9), T.step)
    for x, y, s in MIRRORED[art]:
        T.dot(x, y, 'pe_glow_bay', T.step[y, x] + s)

    hx, hy = P['hull']
    E = np.zeros((N, N))
    sx, sy = hx + SEAT[0] + 3, hy + SEAT[1]
    # the curls of every stroke, carried back by the slip
    for q in NEAR:
        for lap in (BEATS, 0, -BEATS):
            age = p - (q + lap) + 1
            if 0 <= age < len(CURL):
                back = slipped(q + lap, p) if p >= q + lap else 0
                cx, cy = (sx + 13, sy + 10) if age else (sx - 13, sy + 6)
                curl(E, cx + back, cy + TILT * back, age, seed=q + P['seed'])
                if 1 <= age <= 3:
                    streak(E, sx - 9 + back * 0.6, sy + 7, sx + 11 + back, sy + 10, [0, 4.6, 3.0, 1.5][age], 1.3)
    for q in FAR:
        for lap in (BEATS, 0, -BEATS):
            age = p - (q + lap) + 1
            if 0 <= age < len(CURL):
                back = slipped(q + lap, p) if p >= q + lap else 0
                cx, cy = (sx + 14, sy - 4) if age else (sx - 9, sy - 4)
                curl(E, cx + back, cy + TILT * back, age, strength=0.8, size=0.72, turn=-1, seed=q + 5)
    go = sum(SPEED_AT[(p - j) % BEATS] for j in range(3)) / 6
    hx += DRIFT[p]
    # the thin lit edge under the hull
    for i in range(len(HULL[0])):
        rows = [j for j, row in enumerate(HULL) if row[i] != '.']
        x, y = hx + i, hy + max(rows) + 1
        if y < N and i > 1:
            E[y, x] = max(E[y, x], (3.2 + 1.8 * go) * (0.65 + 0.5 * float(vn((i + slipped(0, p)) % SLIP, 0.0, 2.5, 4))))
            if y + 1 < N:
                E[y + 1, x] = max(E[y + 1, x], 0.4 + 0.9 * go)
    wake(E, hx - DRIFT[p] + 26, hy + 8, p, 28, 5.5, 5.8)
    if HAND[0] <= p <= HAND[1] + 5:
        a = min(1.0, (p - HAND[0] + 1) / 2) if p <= HAND[1] else 1 - (p - HAND[1]) / 6
        sx += DRIFT[p]
        E = np.maximum(E, 7.6 * a * soft(sx + 8, sy + 6, 6.5, 3.2))
        wake(E, sx + 8, sy + 6, p, 4 + 5 * min(5, p - HAND[0]), 2.8, 10.0 * a)
    for q, dx, dy in FISH:                                                  # a fish: a short bright head and a tail that fades
        a = p - q
        if 0 <= a < 6:
            b = [0.5, 0.9, 1, 1, 0.7, 0.35][a]
            x, y = P['hull'][0] + 4 + dx + 5 * a, hy + 14 + dy - [0, 1, 1, 1, 0, 0][a]
            for j in range(7):
                if 0 <= x - j < N and 0 <= y < N:
                    E[y, x - j] = max(E[y, x - j], b * (6.8 - 0.9 * j))
    wl, fx = P['far'], far_place(p)
    for i in range(11):
        if 0 <= fx + i < N:
            E[wl, fx + i] = max(E[wl, fx + i], 4.0 if (i + p) % 5 else 2.8)
    for i, e in ((12, 3.0), (13, 2.4), (15, 2.6), (18, 1.8), (19, 1.4), (22, 1.0)):
        if 0 <= fx + i < N:
            E[wl + (i % 2), fx + i] = max(E[wl + (i % 2), fx + i], e)
    for i, e in ((2 if (p // 4) % 2 == 0 else 9, 4.6),):
        for d, f in ((0, 1.0), (1, 0.7), (2, 0.5), (-1, 0.4)):
            if 0 <= fx + i + d < N:
                E[wl + 1, fx + i + d] = max(E[wl + 1, fx + i + d], e * f)
    # the lap along the cliff's foot: one brighter place wanders along it
    for x in range(nose - 1, N):
        y = foot + 1 + (1 if vn(float(x), 0.0, 4.0, 6) > 0.6 else 0)
        e = 2.2 + 1.8 * math.cos(2 * math.pi * ((x - nose) / 24 - p / BEATS))
        if vn(float(x), 3.0, 1.6, 8) > 0.28:
            E[y, x] = max(E[y, x], e)
    wet = T.name == T.index('pe_glow_bay')
    T.step = np.where(wet, np.minimum(T.step + E, 9.5), T.step)
    uncross(T)
    far_kayak(T, fx, wl, p)
    cliff(T, art)
    near_kayak(T, hx, hy, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('pe_night', s)) for y, s in [(0, 2.5), (10, 3.25), (26, 5.0)]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
