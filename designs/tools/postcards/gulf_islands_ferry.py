"""gulf-islands-ferry: Active Pass, of the British Columbia series.

The picture. A clear bright afternoon in Active Pass, among the Gulf Islands. A broad white car ferry with a deep green band and a coral
funnel (our own colours, no operator's) comes out of the gap between two steep wooded islands, a soft blue range beyond. A
paler line of tide swirls through the blue-green water. On the right an arbutus leans out from a bluff over the pass, its smooth
trunk orange-red, with a green-gold patch where the bark has peeled. Three sea lions lie on a low reef near us.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the ferry is clear of the gap. She comes on
in whole-pixel steps and passes out of sight behind the bluff. Her wash crosses to the reef and breaks along it; the big sea lion
throws up its head and barks, twice, and another looks up. Two gulls wheel all the while. The next ferry shows in the gap, grows
through two smaller drawings and comes to the place of the first.

The face. The same pass drawn lower: the clock and the date sit on open sky, the arbutus keeps to the right side column, and nothing
at x 10-54 above row 28 changes. The text pair, Tones and the small helpers are the series opener's (stanley_park_seawall.py).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gulf-islands-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Active Pass", "category": "nature",
        "description": "A white ferry comes through Active Pass between the wooded Gulf Islands of British Columbia, past a reef of "
                       "sea lions and a red-barked arbutus leaning over the water. #britishcolumbia #ferry #pixelart"}
# the series' day pair, dark on pale: every pixel behind the text needs relative luminance TEXT_MIN_LUMA or more
TEXT = ('#06332C', '#5E1020')
TEXT_MIN_LUMA = 0.31

# shadow (0) .. full light (10). The first group is the series' own, set by its opener; bc_pass_* are this design's.
pk.register_ramps({
    # cedars and firs: blue shade (0-2), deep cedar green (3-5), lit needles (6-8), low sun on them (9-10)
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # granite: violet-black (0-2), slate grey (3-4), warm grey (5-6), grey-gold (7-8), sunlit (9-10)
    'bc_rock': pk.make_ramp(['#1C1A36', '#403C5A', '#6E6678', '#A2938E', '#D6C09C', '#FCE8BC']),
    # foam: blue shade (0-2), silver (3-6), rose-white (7-8), warm white (9-10)
    'bc_mist': pk.make_ramp(['#4A5E82', '#7C92B0', '#AEBECE', '#D4DADE', '#F2E4DE', '#FFF6E6']),
    # the afternoon sky: fresh blue (0-2), pale blue (3-6), cream haze over the sea (7-10); all of it safe behind the text from 1.5
    'bc_pass_sky': pk.make_ramp(['#5C9CDC', '#7CB6E8', '#9CCCF0', '#BCDFF4', '#DCEEF2', '#FAF4E0']),
    # tidal water: deep blue-green (0-2), teal blue (3-5), the paler tide (6-8), shine (9-10)
    'bc_pass_sea': pk.make_ramp(['#0C3458', '#125C80', '#2086A0', '#4CB0BC', '#96D8D4', '#EEFBEE']),
    # the range beyond the gap and the far island: blue to pale blue
    'bc_pass_range': pk.make_ramp(['#3E6C9C', '#5C8CBC', '#82ACD2', '#A8CAE4', '#CCE2EE', '#EEF4EC']),
    # arbutus bark: wine shade (0-1), cinnamon (2-3), orange-red (4-6), coral (7), peeled gold (8-9), green-gold (10)
    'bc_pass_bark': pk.make_ramp(['#48142E', '#8C2A2C', '#CC4628', '#F0703C', '#FCA860', '#F0DC8C']),
    # arbutus leaves: dark and glossy, with a yellow-green shine
    'bc_pass_leaf': pk.make_ramp(['#0C2C34', '#12463A', '#226A3C', '#4A9440', '#98C050', '#E8EC9C']),
    # dry grass on the bluffs: olive shade to straw gold
    'bc_pass_grass': pk.make_ramp(['#2C4038', '#5C6C3C', '#98984A', '#D0BC62', '#F2DC8C', '#FFF2C0']),
})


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


def smooth_path(pts, n=400):
    """A smooth line through any points (Catmull-Rom), as an array of n points evenly spaced along it."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, 60, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out + [p[-1]])
    at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])
    s = np.linspace(0, at[-1], n)
    return np.stack([np.interp(s, at, out[:, 0]), np.interp(s, at, out[:, 1])], axis=1)


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.70, -0.71)                  # toward the sun: an afternoon sun, high on the left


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
            im[on] = colours(name, whole(s, 4 if name in ('bc_sky', 'bc_dusk') else 2))[on]


# ---- the sky, the islands and the pass

def polygon(pts):
    """The pixels inside a ring of corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def faces(T, rock, ramp='bc_rock'):
    """Rock as hand-placed flat faces, far ones first: (its corners (x, row), step)."""
    for pts, step in rock:
        T.put(polygon(pts), ramp, step)


def sky(T, stops):
    """The clear afternoon: stops of (row, step of the ramp)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, 'bc_pass_sky', whole(s, 4))


def far_range(T, line, foot, step, seed):
    """One soft blue range in haze, a little paler toward its foot."""
    top = np.round(curve(line, XX) + 0.7 * (vn(XX, 0 * XX, 3.0, seed) - 0.5))
    d = YY - top
    s = step + 1.6 * np.clip(d / np.maximum(1, foot - top), 0, 1) + 0.8 * np.round(vn(XX + 0.8 * d, 0.6 * YY, 4.0, seed + 1) - 0.1)
    T.put((d >= 0) & (YY <= foot), 'bc_pass_range', whole(np.clip(s, 0, 10), 2))


def fir(T, x, foot, tall, half, step, ramp, seed):
    """One small fir: a ragged narrow cone, lit on the left."""
    for j in range(tall):
        w = 0.35 + (half - 0.35) * (j / max(1, tall - 1)) ** 0.9
        for side in (-1, 1):
            reach = w + 0.8 * (float(_hash(side, j, seed)) - 0.5) * (j > 1)
            for i in range(0, int(round(reach)) + 1):
                tone = step + (0.9 if not i else 1.8 if side < 0 else -1.2) + 0.8 * (j < 2) - 1.6 * (j >= tall - 2)
                T.dot(x + side * i, foot - tall + 1 + j, ramp, whole(np.clip(tone, 0.4, 9)))


def island(T, line, shore, size, step, seed, ramp='bc_cedar', edge=99):
    """A steep wooded island. line: its skyline (x, row); shore: the last row of its rock (x, row); size: the height of its
    firs (far up the slope, at the shore); step: its middle tone; edge: the last column."""
    rnd = np.random.RandomState(seed)
    top, foot = curve(line, XX), np.interp(XX, *zip(*shore))
    on = (YY >= np.round(top)) & (YY <= np.round(foot)) & (XX <= edge)
    T.put(on, ramp, max(0.6, step - 1.8))
    rows = []
    y = 0.0
    while y < 1.0:                                              # ranks of firs from the crest down to the shore
        x = line[0][0] + 3 * rnd.rand()
        while x <= min(edge, line[-1][0]):
            a, b = float(curve(line, x)), float(np.interp(x, *zip(*shore))) - 1.6
            rows.append((a + 1.5 + (b - a - 1.5) * min(1, y + 0.09 * rnd.rand()), x, rnd.uniform(0.75, 1.3), rnd.randint(1 << 20), y))
            x += (2.4 + 1.9 * y) * rnd.uniform(0.7, 1.35)
        y += 0.17
    for foot_, x, big, s, y in sorted(rows):
        tall = max(3, int(round((size[0] + (size[1] - size[0]) * y) * big)))
        lit = 2.6 * (float(vn(np.array(x + 0.5 * foot_), np.array(foot_), 6.5, seed + 5)) - 0.5)
        fir(T, int(round(x)), int(round(foot_)), tall, 1.0 + 0.26 * tall, step + lit, ramp, s)


def shoreline(T, shore, deep, step, seed, edge=99):
    """The pale rock along an island's foot, broken, with a dark wet line under it."""
    foot = np.round(np.interp(XX, *zip(*shore)))
    d = foot - YY
    high = np.round(deep * (0.45 + 1.1 * vn(XX, 0 * XX, 2.6, seed)))
    on = (d >= 0) & (d <= high) & (XX <= edge)
    T.put(on, 'bc_rock', whole(np.clip(step + 1.5 * (d >= high) - 1.4 * (vn(XX, 0 * XX, 1.6, seed + 1) > 0.6), 2, 9)))
    T.put((d == 0) & (XX <= edge), 'bc_rock', 1.6)


def water(T, P):
    """The pass: blue-green, deeper toward us, with long level ripples; the islands' green lies in it under their shores."""
    d = YY - P['hor']
    s = np.interp(d, [r for r, _ in P['sea']], [v for _, v in P['sea']])
    near = np.clip(d / 34, 0, 1)
    bar = vn(XX * (0.30 - 0.17 * near), YY, 1.15, 21) - 0.5
    T.put(d >= 0, 'bc_pass_sea', whole(np.clip(s + (1.0 + 1.0 * near) * bar, 0, 10), 2))
    for shore, deep, edge in P['shade']:
        foot = np.round(np.interp(XX, *zip(*shore)))
        j = YY - foot
        on = (j > 0) & (j <= deep * (0.5 + 0.9 * vn(XX * 0.4, YY, 1.3, 23))) & (XX <= edge) & (d >= 0)
        T.put(on, 'bc_pass_sea', whole(np.clip(1.2 + 0.35 * j, 0, 4), 2))


# ---- the arbutus

def limb(T, pts, seed, peel=(), foot=N):
    """A smooth limb, a round solid along (x, row, width) points: coral toward the sun, wine shade away from it; peel: where the
    bark has come off and shows green-gold (how far along, 0..1; how long, in pixels)."""
    p = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))])
    t = np.linspace(0, d[-1], int(d[-1] * 5))
    cx, cy, w = (curve(list(zip(d, p[:, i])), t) for i in range(3))
    gap = np.hypot(XX[..., None] - cx, YY[..., None] - cy) / (w / 2)
    i = np.argmin(gap, -1)
    r = np.take_along_axis(gap, i[..., None], -1)[..., 0]
    side = ((XX - cx[i]) * SUN[0] + (YY - cy[i]) * SUN[1]) / (w[i] / 2)
    along = np.stack([np.gradient(cx), np.gradient(cy)])
    along /= np.maximum(1e-9, np.hypot(*along))
    face = np.where(along[1] * SUN[0] - along[0] * SUN[1] > 0, 1.0, -1.0)          # which flank of the limb meets the sun
    side = ((XX - cx[i]) * along[1][i] - (YY - cy[i]) * along[0][i]) * face[i] / (w[i] / 2)
    s = 4.7 + 2.7 * side
    for at, long in peel:
        bare = (np.abs(t[i] - at * d[-1]) < long / 2 + 0.8 * (vn(XX, YY, 1.4, seed) - 0.5) + 2.2 * side) & (side > -0.2)
        s = np.where(bare, np.where(side > 0.35, 10, 8.6), s)
    T.put((r <= 1.0) & (YY <= foot), 'bc_pass_bark', whole(np.clip(s, 0.8, 10)))


def crown(T, tufts, seed, gust=0.0):
    """Clumps of dark glossy leaves, back to front: (x, row, radius). Each has a ragged edge, a shine on top and deep shade
    beneath, and whole leaves two pixels long pointing out of it. gust: steps of light from the breeze, per pixel."""
    for i, (cx, cy, r) in enumerate(tufts):
        ux, uy = (XX - cx) / (1.25 * r), (YY - cy) / (0.78 * r)
        d = np.hypot(ux, uy) + 0.9 * (vn(XX - cx, YY - cy, 1.5, seed + i) - 0.5)
        s = 3.0 + 2.7 * (ux * SUN[0] + uy * SUN[1]) + 1.6 * (vn(XX - cx, YY - cy, 1.3, seed + 40 + i) - 0.5)
        T.put(d < 1.0, 'bc_pass_leaf', whole(np.clip(s, 0.6, 8)))
        n = int(2.4 * r)
        for k in range(n):
            a = 6.283 * (k + 0.8 * float(_hash(k, i, seed))) / n
            out, down = math.cos(a), math.sin(a)
            q = 0.72 + 0.3 * float(_hash(i, k, seed + 1))
            tone = float(whole(3.8 + 3.2 * (out * SUN[0] + down * SUN[1]), 2))
            for far in (0, 1.2):
                T.dot(cx + out * (1.25 * r * q + far), cy + down * (0.78 * r * q + 0.6 * far), 'bc_pass_leaf', max(1.0, tone))


# ---- what moves, drawn by hand

# the ferry from ahead on her port side, heading right. W white side, w white in shade (her bow end), k window band,
# j the same in shade, g green band, h green in shade, r coral funnel, s funnel in shade, n dark waterline
FERRY = {
    'big': ['.......ss.................',
            '......rrrs.........WWWWww.',
            '......rrrs........Wkkkkjj.',
            '......WWWw..WWWWWWWWWWWww.',
            '....WWWWWWWWWWWWWWWWWWWww.',
            '....kkkkkkkkkkkkkkkkkkkjjj',
            '..WWWWWWWWWWWWWWWWWWWWWwww',
            '..WkkkkkkkkkkkkkkkkkkWWjjw',
            '.WWWWWWWWWWWWWWWWWWWWWWwww',
            '.ggggggggggggggggggggggHHH',
            '.ggggggggggggggggggggggHHH',
            '..WWWWWWWWWWWWWWWWWWWWWww.',
            '..nnnnnnnnnnnnnnnnnnnnnn..'],
    'mid': ['....rs........WWWw..',
            '....rs........kkkj..',
            '...WWWWWWWWWWWWWWww.',
            '...kkkkkkkkkkkkkkjj.',
            '.WWWWWWWWWWWWWWWWww.',
            '.WkkkkkkkkkkkkkkWjj.',
            '.ggggggggggggggggghh',
            '.WWWWWWWWWWWWWWWWww.',
            '..nnnnnnnnnnnnnnnn..'],
    'small': ['...r......Www..',
              '...r......kkj..',
              '..WWWWWWWWWWww.',
              '..kkkkkkkkkkjj.',
              '.WWWWWWWWWWWww.',
              '.gggggggggggghh',
              '..nnnnnnnnnnn..'],
}
FERRY_INK = dict(W='#FFFBF0', w='#B8CCE4', k='#2C4C70', j='#24406A', g='#1C8C64', h='#12665A', H='#12665A', r='#F4684C', s='#B83C40', n='#14243C')

# sea lions on the reef. l lit wet back, m brown, s its shade, n pale muzzle, k dark: eye, nose and flippers
LION = {
    'up': ['..lll........',
           '.mkmm........',
           'knnmmm.......',
           '..nmmm.......',
           '..mmmmm......',
           '..mmmmml.....',
           '..mmmmmmll...',
           '.smmmmmmmmml.',
           '.ssmmmmmmmmmk',
           'kkk.sssssssk.'],
    'bark': ['.k...........',
             'k.nml........',
             '.nnkmm.......',
             '...mmm.......',
             '..nmmm.......',
             '..mmmmm......',
             '..mmmmml.....',
             '..mmmmmmll...',
             '.smmmmmmmmml.',
             '.ssmmmmmmmmmk',
             'kkk.sssssssk.'],
    'rest': ['..ll........',
             '.mkmllll....',
             'knnmmmmmll..',
             '..smmmmmmmmk',
             '.kk.sssssk..'],
    'look': ['..ll........',
             '.mkmm.......',
             'knnmml......',
             '..mmmmll....',
             '..mmmmmmll..',
             '..smmmmmmmmk',
             '.kk.sssssk..'],
}
LION_INK = dict(l='#F2C48C', m='#A4643C', s='#6C3A34', n='#E8B884', k='#2C1C30')

GULL = {
    'up': ['d.....d', '.w...w.', '..wWw..', '...Wy..'],
    'flat': ['.ww.ww.', 'd..W..d', '...Wy..'],
}
GULL_INK = dict(d='#4C5878', w='#E8F0F8', W='#FFFDF4', y='#F4B050')


def person(im, rows, x, foot, ink, flip=False, where=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            a, b = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= a < N and 0 <= b < N and (where is None or where[b, a]):
                im[b, a] = rgb(ink[ch])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        hor=29, sky=[(0, 0.8), (10, 2.2), (20, 4.6), (28, 7.4)],
        ranges=[dict(line=[(18, 22), (26, 19), (33, 21), (40, 18.4), (50, 21)], foot=29, step=4.4, seed=3),
                dict(line=[(18, 27), (27, 25.4), (34, 26.2), (42, 24), (52, 25)], foot=29, step=1.6, seed=8)],
        sea=[(0, 7.4), (3, 6.0), (9, 4.8), (20, 3.8), (35, 2.8)],
        right=dict(line=[(36, 29), (39, 25), (43, 19), (50, 15), (64, 13)], shore=[(0, 31), (64, 32)], size=(3, 4), step=3.8, seed=12),
        left=dict(line=[(-4, 13), (3, 10), (8, 11.6), (12, 17), (16, 22), (20, 28.5), (23, 33)], shore=[(0, 36), (12, 35), (23, 33)], size=(5, 8),
                  step=4.2, seed=5, edge=22),
        bluff=[([(66, 16), (57, 21), (51, 25), (47.6, 29), (46.4, 35), (44.6, 42), (43.6, 50), (40, 57), (37, 66), (66, 66)], 4.2),
               ([(47.6, 29), (53, 25), (52, 35), (48.6, 43), (44.2, 43), (46.4, 35)], 7.4),
               ([(53, 25), (60, 24), (57, 36), (54, 45), (48.6, 43), (52, 35)], 5.4),
               ([(44.4, 42.6), (48.8, 42.8), (49.4, 49), (46, 55), (41, 55.4), (43.6, 49)], 6.6),
               ([(41, 55.4), (46, 55), (44.6, 60), (45.6, 66), (36, 66), (40, 57)], 7.6),
               ([(49, 43), (56, 47), (54, 54), (51, 60), (46, 55), (49.4, 49)], 5.0),
               ([(46, 55), (51, 60), (52.4, 66), (45.6, 66), (44.6, 60)], 5.8),
               ([(60, 48), (66, 46), (66, 66), (61, 66), (58.6, 57)], 3.4),
               ([(48.8, 42.6), (49.8, 43), (50.4, 48.6), (47, 54.6), (46, 54), (49, 48.6)], 2.2),
               ([(51, 59.6), (52, 59), (53.6, 66), (52, 66)], 2.0), ([(58.4, 50), (59.4, 50), (59.4, 57), (61.4, 66), (60, 66), (58.2, 58)], 1.8)],
        turf=[([(47.6, 29), (51, 25), (57, 21), (66, 16)], 3.4), ([(50, 44.6), (54, 43), (60, 43.6), (66, 42)], 3.6)],
        trunk=[(58.4, 45.4, 6.0), (55, 41, 5.2), (49.5, 33, 4.8), (45, 24, 4.2), (44.6, 15, 3.6), (42, 7, 2.8), (37, 1, 2.2)], peel=[(0.36, 8), (0.72, 4)],
        limbs=[[(45, 24, 3.2), (39, 18, 2.4), (33, 16, 2.0), (27, 11, 1.6)], [(44.6, 15, 3.0), (51, 11, 2.4), (57, 10.6, 2.0), (63, 6, 1.6)]],
        back=[(38, 3, 5), (48, 3, 5), (58, 5, 5)], tufts=[(26, 10, 3.8), (33, 7, 3.4), (33.6, 15, 2.4), (44, 1.6, 4), (53, 5, 3.6), (63, 6, 4), (58, 12, 2.2)],
        reef=[([(1, 61), (4, 57), (10, 55), (20, 55), (30, 56), (37, 59), (39, 62), (30, 63), (8, 63)], 2.0),
              ([(3, 59), (5, 56.6), (11, 55), (14, 57), (10, 60)], 5.6), ([(14.6, 57), (12, 55), (22, 55), (23, 58), (16, 60)], 6.2),
              ([(23.6, 57.6), (23, 55.4), (31, 56), (36, 59), (27, 60)], 5.2), ([(11, 61), (20, 60), (26, 61), (22, 63)], 3.4),
              ([(28, 61), (35, 60), (37, 61.6), (30, 62.6)], 3.8)],
        lions=[('bull', 2, 56, False), ('rest', 16, 56, False), ('cow', 27, 57, True)],
        gulls=[(13, 6, 8, 2.6, 0.0), (19, 20, 7, 2.0, 0.45)],
        tide=[[(27, 31), (29, 35), (37, 38.6), (50, 41.6)], [(52, 43), (40, 44.6), (27, 47), (13, 46), (-8, 49)]], swell=(41, 53, 6, 42),
        big=(31, 38), mid=(30, 36), small=(17, 32)),
    False: dict(
        hor=40, sky=[(0, 0.9), (10, 1.9), (20, 3.4), (28, 5.4), (39, 8.2)],
        ranges=[dict(line=[(14, 34), (24, 31.4), (31, 33), (40, 30.4), (50, 32)], foot=40, step=4.4, seed=3),
                dict(line=[(14, 38), (24, 36.4), (32, 37.2), (40, 35), (50, 36)], foot=40, step=1.6, seed=8)],
        sea=[(0, 7.4), (3, 6.2), (8, 5.2), (16, 4.2), (24, 3.2)],
        right=dict(line=[(34, 40), (38, 36), (43, 32), (50, 30), (64, 29)], shore=[(0, 42), (64, 42.6)], size=(3, 4), step=3.8, seed=12),
        left=dict(line=[(-4, 31), (3, 29), (8, 30.4), (12, 34), (16, 37), (20, 41), (22, 43)], shore=[(0, 45), (12, 44.4), (22, 43)], size=(4, 6), step=4.2,
                  seed=5, edge=21),
        bluff=[([(66, 26), (57, 32), (51, 36), (47.6, 40), (46.4, 46), (44.6, 53), (43.6, 61), (40, 68), (37, 77), (66, 77)], 4.2),
               ([(47.6, 40), (53, 36), (52, 46), (48.6, 54), (44.2, 54), (46.4, 46)], 7.4),
               ([(53, 36), (60, 35), (57, 47), (54, 56), (48.6, 54), (52, 46)], 5.4),
               ([(44.4, 53.6), (48.8, 53.8), (49.4, 60), (46, 66), (41, 66.4), (43.6, 60)], 6.6),
               ([(41, 66.4), (46, 66), (44.6, 71), (45.6, 77), (36, 77), (40, 68)], 7.6),
               ([(49, 54), (56, 58), (54, 65), (51, 71), (46, 66), (49.4, 60)], 5.0),
               ([(46, 66), (51, 71), (52.4, 77), (45.6, 77), (44.6, 71)], 5.8),
               ([(60, 59), (66, 57), (66, 77), (61, 77), (58.6, 68)], 3.4),
               ([(48.8, 53.6), (49.8, 54), (50.4, 59.6), (47, 65.6), (46, 65), (49, 59.6)], 2.2),
               ([(51, 70.6), (52, 70), (53.6, 77), (52, 77)], 2.0), ([(58.4, 61), (59.4, 61), (59.4, 68), (61.4, 77), (60, 77), (58.2, 69)], 1.8)],
        turf=[([(47.6, 40), (51, 36), (57, 32), (66, 26)], 3.4), ([(52, 54), (56, 53), (61, 53), (66, 52)], 3.2)],
        trunk=[(60, 54.4, 6.0), (56.6, 49, 5.2), (53.4, 41, 4.6), (54.4, 33, 4.2), (58.4, 24, 3.8), (58.6, 13, 3.2), (62, 4, 2.4)], peel=[(0.34, 7), (0.68, 4)],
        limbs=[[(58.6, 15, 2.4), (62, 11, 1.8), (65, 9, 1.6)]],
        back=[(61, 3, 4), (63.4, 18, 3.4), (62, 10, 3.4)], tufts=[(60, 2, 3), (63, 8, 3), (59, 10, 1.6), (63, 20, 2)],
        reef=[([(1, 61), (4, 57), (10, 55), (20, 55), (30, 56), (37, 59), (39, 62), (30, 63), (8, 63)], 2.0),
              ([(3, 59), (5, 56.6), (11, 55), (14, 57), (10, 60)], 5.6), ([(14.6, 57), (12, 55), (22, 55), (23, 58), (16, 60)], 6.2),
              ([(23.6, 57.6), (23, 55.4), (31, 56), (36, 59), (27, 60)], 5.2), ([(11, 61), (20, 60), (26, 61), (22, 63)], 3.4),
              ([(28, 61), (35, 60), (37, 61.6), (30, 62.6)], 3.8)],
        lions=[('bull', 2, 57, False), ('rest', 16, 57, False), ('cow', 27, 58, True)],
        gulls=[(11, 35, 7, 2.0, 0.0), (41, 32, 6, 1.4, 0.45)],
        tide=[[(26, 42), (28, 45), (36, 47), (52, 49)], [(52, 51), (40, 51.6), (27, 53), (13, 52), (-8, 53)]], swell=(50, 58, 6, 42),
        big=(31, 48), mid=(30, 46), small=(16, 43)),
}
# the ferry's course: at each pose which drawing, and how far its middle has come since that drawing's first place. From pose 12
# to 17 she is out of sight; then the next one comes out from behind the left island's point.
COURSE = {0: ('big', 0), **{p: ('big', 2 * p - (p > 3)) for p in range(1, 13)}, **{p: ('small', 2 * (p - 18)) for p in range(19, 25)},
          25: ('mid', 0), 26: ('mid', 0), 27: ('mid', 1), 28: ('mid', 1), 29: ('big', -2), 30: ('big', -1), 31: ('big', -1)}
# each sea lion's story: (from this pose on, its drawing)
STORY = {'bull': [(0, 'up'), (13, 'bark'), (16, 'up'), (18, 'bark'), (21, 'up')], 'rest': [(0, 'rest'), (15, 'look'), (26, 'rest')],
         'cow': [(0, 'look'), (9, 'rest'), (20, 'look')]}


def at_sea(P, p):
    """The ferry at pose p: (drawing, left column, foot row), or None while she is out of sight."""
    if p % BEATS not in COURSE:
        return None
    kind, run = COURSE[p % BEATS]
    x, foot = P[kind]
    return kind, x + run - len(FERRY[kind][0]) // 2, foot


_STILL = {}


def turf(T, line, deep, seed):
    """Dry grass over a rock's brow, hanging in uneven tongues."""
    d = YY - np.round(curve(line, XX))
    on = (d >= -1 * (vn(XX, 0 * XX, 1.3, seed + 3) > 0.62)) & (d < deep * (0.35 + 1.1 * vn(XX, 0 * XX, 1.9, seed)))
    on &= (XX >= line[0][0]) & (XX <= line[-1][0])
    T.put(on, 'bc_pass_grass', whole(np.clip(7.4 - 1.5 * d + 1.4 * (_hash(XX, YY, seed + 1) - 0.5), 1.5, 8.6)))


def still(art):
    """The parts that never change: the view, the left island (the far ferry passes behind it), and what stands nearest us."""
    if art not in _STILL:
        P = PLAN[art]
        A, L, B = Tones(), Tones(), Tones()
        sky(A, P['sky'])
        for r in P['ranges']:
            far_range(A, **r)
        P['shade'] = [(P['right']['shore'], 3, 99), (P['left']['shore'], 5, P['left']['edge'])]
        water(A, P)
        sea = A.name == A.index('bc_pass_sea')
        ways = [smooth_path(q) for q in P['tide']]
        paler = np.zeros((N, N))
        for way in ways:
            gap = np.min(np.hypot(XX[..., None] - way[:, 0], 1.7 * (YY[..., None] - way[:, 1])), -1)
            near = gap + 1.2 * (vn(0.5 * XX, YY, 1.2, 51) - 0.5) - 0.11 * (YY - P['hor'])
            paler = np.maximum(paler, np.where(near < 1.0, 1.8, np.where(near < 2.6, 0.8, 0)))
        A.step[sea] += paler[sea]
        for T, q, deep, pale in ((A, 'right', 1.2, 6.0), (L, 'left', 2.4, 7.4)):
            island(T, **P[q])
            shoreline(T, P[q]['shore'], deep, pale, 31, P[q].get('edge', 99))
        faces(B, P['bluff'])
        for i, (line, deep) in enumerate(P['turf']):
            turf(B, line, deep, 61 + i)
        faces(B, P['reef'])
        crown(B, P['back'], 120)
        for pts in P['limbs']:
            limb(B, pts, 80)
        limb(B, P['trunk'], 81, peel=P['peel'], foot=round(P['trunk'][0][1]) - 2)
        x, y, w = P['trunk'][0]
        turf(B, [(x - 4, y - 1), (x, y - 1.6), (x + 5, y - 2.4)], 3.2, 66)
        crown(B, P['tufts'], 100)
        rock = polygon(P['reef'][0][0])                        # the water's edge round the reef
        beside = sum(np.roll(rock, q, a).astype(int) for q, a in ((1, 1), (-1, 1), (2, 1), (-2, 1), (-1, 0), (1, 0))) > 0
        _STILL[art] = A, L, B, ways, sea, beside & ~rock & sea & (YY > np.min(YY[rock]) + 2)
    return _STILL[art]


def tone(im, x, y, name, step, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (colours(name, np.array(float(step))) - im[y, x]) * a


def wake(P, p, far):
    """The ferry's foam at pose p, {(x, row): strength}: laid where her stern has been and fading there. far: while she is the
    small one, beyond the left island's point."""
    out = {}
    for age in range(0, 11):
        here, ahead = at_sea(P, p - age), at_sea(P, p - age + 1)
        if not here or (here[0] == 'small') != far:
            continue
        kind, x, foot = here
        stop = ahead[1] + 2 if age and ahead and ahead[0] == kind else x + 2
        for c in range(x - 1, max(stop, x) + 1):
            for j in range(0, 1 if kind == 'small' else 2):
                if float(_hash(c, foot + j, 5)) < (0.95 if j == 0 else 0.7) - 0.05 * age:
                    out[c, foot + j] = max(out.get((c, foot + j), 0), (1 - age / 11) * (1 if j == 0 else 0.75))
    return out


# the bow wave: (columns from her right end, rows below her foot)
BOW = {'big': [(-4, 0), (-3, 0), (-2, 0), (-1, 0), (-2, -1), (-1, -1), (-6, 1), (-5, 1), (-3, 1), (-2, 1), (0, 1)],
       'mid': [(-3, 0), (-2, 0), (-1, 0), (-4, 1), (-3, 1)], 'small': [(-2, 0), (-3, 0)]}


def frame_at(p, art):
    P = PLAN[art]
    A, L, B, ways, sea, edge = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    for n, way in enumerate(ways):                              # the tide's broken foam lines, carried along with it
        size = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
        for side in (-1, 1):
            for q in np.arange(0, size[-1], 0.5):
                run = (q - 16 * p / BEATS + 7 * (side > 0) + 4 * n) % 16
                if run < 5 or 9 < run < 11:
                    i = int(np.searchsorted(size, q))
                    x, y = int(round(way[i, 0])), int(round(way[i, 1] + side * (0.4 + 0.05 * (way[i, 1] - P['hor']))))
                    if 0 <= x < N and 0 <= y < N and sea[y, x]:
                        tone(im, x, y, 'bc_pass_sea', 8.8, 0.8)
    first, last, x0, x1 = P['swell']                            # the ferry's wash, one low swell coming in to the reef
    for back, a in ((0, 0.85), (1, 0.45)):
        y = first + (p - 5) - back
        if first <= y <= last and p >= 5:
            for x in range(x0, x1):
                r = int(round(y - 0.10 * (x - x0)))
                if 0 <= r < N and sea[r, x] and vn(np.array(float(x)), np.array(0.0), 2.6, 44) > 0.30:
                    tone(im, x, r, 'bc_pass_sea', 8.6, a)
    surge = float(ease(min((p - 13) / 3, (26 - p) / 7)))        # and it breaks along the rock
    for y, x in zip(*np.nonzero(edge)):
        h = float(_hash(x, y, 12))
        tone(im, x, y, 'bc_mist', 8.8, round(5 * (0.35 * (h < 0.55) + surge * (0.62 - 0.3 * (h > 0.75)))) / 5)
    ship = at_sea(P, p)
    for far in (True, False):
        for (x, y), a in wake(P, p, far).items():
            tone(im, x, y, 'bc_mist', 9, round(a * 5) / 5)
        if ship and (ship[0] == 'small') == far:
            kind, x, foot = ship
            person(im, FERRY[kind], x, foot, FERRY_INK)
            grown = kind == 'big' and at_sea(P, p - 1)[0] == 'mid'     # the second row of foam follows a pose after she has grown
            for i, j in BOW[kind]:
                if grown and j > 0:
                    continue
                tone(im, x + len(FERRY[kind][0]) + i, foot + j, 'bc_mist', 10 if j < 1 else 8)
        if far:
            L.lay(im)
    B.lay(im)
    for who, x, foot, flip in P['lions']:
        pose = [q for q in STORY[who] if q[0] <= p][-1][1]
        person(im, LION[pose], x, foot, LION_INK, flip)
    for cx, cy, rx, ry, late in P['gulls']:
        a = 2 * math.pi * (p / BEATS + late)
        x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
        rows = GULL['flat' if math.sin(a + 0.6) > -0.2 else 'up']
        person(im, rows, x - 3, y + len(rows) - 2, GULL_INK, flip=math.sin(a) > 0)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'strait')


if __name__ == '__main__':
    lit = film(False)[0][4:26, 10:55] / 255.0                  # the sky behind the text
    lit = np.where(lit <= 0.04045, lit / 12.92, ((lit + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    assert lit.min() >= TEXT_MIN_LUMA, lit.min()
    skies = {'afternoon': [(y, pk.shade('bc_pass_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    kept = {c for ink in (FERRY_INK, LION_INK, GULL_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=kept)
    pk.finish(problems, code)
