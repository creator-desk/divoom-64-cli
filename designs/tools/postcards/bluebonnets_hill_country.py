"""bluebonnets-hill-country: Bluebonnets, the opener of the Texas series.

The picture. Late evening light on a slope in the Texas Hill Country, solid with bluebonnets.
Near us single plants stand clear: tapering spikes of small blue pea flowers with a pale tip, over leaves spread like an open
hand, and a few ragged scarlet paintbrush. Further up the slope the plants grow smaller and closer until they close into a carpet, in
drifts of lighter and darker blue with a few green gaps. One broad, low live oak stands at the crest, leaning a little,
with its shade on the flowers. Behind it lie green-gold hills with small dark cedars, a mauve range, and a band of gold
and rose that keeps the blue of the flowers apart from the deep blue-violet of the upper sky. A wire runs on weathered
cedar posts up the slope, and a scissor-tailed flycatcher sits on it: pale grey, salmon flanks, black wings, and a
forked tail much longer than its body.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The bird tips its tail while a breeze crosses the flowers from the
left, one soft band of light in which the near plants lean a pixel. It sees an insect, darts out low over the flowers,
catches it, turns, comes back over the wire and settles on the same spot, tips its tail once more, and the slope is
still. Frame 0: the bird on the wire.

The face. The same scene, lower: the oak's crown starts at row 26 under the open sky, and nothing at x 10-54 above row
28 moves. The art version comes closer, with a larger oak, more of the near flowers and two drifts of evening cloud.

For the rest of the series.

Text: TEXT, a warm white clock and a gold date, on the deep upper sky. Keep every pixel behind the text at TEXT_MAX_LUMA
or darker in relative luminance; SAFE gives the highest step of each ramp that does (checked in __main__).

Ramps, shadow (0) to full light (10):
- tx_sky: deep blue-violet (0-2), violet (3-4), rose (5-6), peach to gold (7-8), pale gold (9-10);
- tx_bluebonnet: indigo shade (0-2), clear violet-blue (3-5), periwinkle (6-7), pale tips (8-10);
- tx_grass: gold grass, desert scrub and dust, plum-brown to pale gold;
- tx_oak: live oak, cedar, cypress, agave, blue-black to olive gold;
- tx_limestone: limestone, adobe, concrete, white paint and steel, violet in shade to cream;
- tx_canyon: red canyon rock, ploughed earth and brick, plum to peach;
- tx_water: river, spring and Gulf, night blue (0-2), river blue (3-4), turquoise (5-7), pale shine (8-10);
- tx_wood: weathered cedar, bark, planks and dark animals, plum-black to bleached grey-gold;
- tx_haze: distance, smoke and dust, blue hills (0-2), mauve (3-5), rose to peach (6-10);
- tx_lamp: embers, lamplight and lit windows, plum and rust (0-3), orange (4-6), amber to cream (7-10).
tx_bonnet_leaf (spring green) and tx_bonnet_paintbrush (scarlet) are this design's own.

Helpers: Tones (a painting kept as ramp and step, so that light can be laid on later), Tones.sprite (a hand-drawn
sprite of letters that can lean), sky and cloud, hills and cedars, clumps and close_pinholes (leaves), stroke (a trunk,
limb or post), oak (one live oak), field, SPIKES and ground (a flower carpet in perspective), fence, gust (a band
of breeze), bird (a pose laid at its feet), curve, vn, ease, whole, colours, ramp and beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bluebonnets-hill-country'
FRAMES, SPEED = 48, 200
META = {"title": "Bluebonnets", "category": "nature",
        "description": "A Hill Country slope solid with bluebonnets and a few red paintbrush below one old live oak, "
                       "where a scissor-tailed flycatcher darts from the fence wire. #texas #bluebonnets #pixelart"}
# the series' pair: a warm white clock and a gold date, for deep blue-violet upper skies
TEXT = ('#FFF6E0', '#FFD080')
# the highest relative luminance behind the text for 4.5:1 (the date is the darker of the two), and the highest step of
# each ramp that stays under it
TEXT_MAX_LUMA = 0.112
SAFE = {'tx_sky': 3.7, 'tx_bluebonnet': 3.7, 'tx_grass': 2.6, 'tx_oak': 5.9, 'tx_limestone': 1.8, 'tx_canyon': 4.0,
        'tx_water': 3.4, 'tx_wood': 4.3, 'tx_haze': 2.4, 'tx_lamp': 2.6}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: 0-2 deep blue-violet, 3-4 violet, 5-6 rose, 7-8 peach to gold, 9-10 pale gold
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # bluebonnet and other violet-blue flowers: indigo shade, clear violet-blue, pale tips
    'tx_bluebonnet': pk.make_ramp(['#1A1450', '#28268C', '#3A42C6', '#5570F0', '#8FA6FA', '#CDD2FC', '#FCF8F0']),
    # gold grass: plains, desert scrub, dust, ploughed edges
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # live oak, cedar, cypress, agave: blue-black to olive gold
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    # limestone, adobe, concrete, white paint, steel: violet in shade, cream in the sun
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    # red canyon rock, ploughed red earth, brick
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    # river, spring and Gulf water: night blue, river blue, spring turquoise, pale shine
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    # weathered wood, bark, dark animals: plum-black to bleached cedar
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    # distance, smoke and dust: blue hills, mauve, rose, peach haze
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # lamplight, embers, a lit window: plum, rust, orange, amber, cream
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: spring leaves, and scarlet paintbrush
    'tx_bonnet_leaf': pk.make_ramp(['#0E2440', '#184642', '#2F7046', '#62A04A', '#AECC62', '#EEF0A8']),
    'tx_bonnet_paintbrush': pk.make_ramp(['#4A1038', '#A01C34', '#EA402C', '#FF7C40', '#FFC888']),
})


# ---- helpers the series shares

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
SUN = (-0.80, -0.60)                  # toward the sun: low on the left


def curve(pts, x):
    """A smooth line through (x, row) points (a cosine ease between them)."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breeze, a lamp, a cloud's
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

    def sprite(self, rows, x0, foot, legend, lean=0, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. lean: the top
        rows shift that many pixels, the middle rows half as many."""
        for j, row in enumerate(rows):
            up = 1 - (j + 0.5) / len(rows)
            dx = int(math.copysign(math.floor(abs(lean) * min(1.0, 1.7 * up) + 0.35), lean)) if lean else 0
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i + dx, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


def clumps(t, name, blobs, seed=0, base=3.0, lift=2.4, rag=0.4, top=8.6, low=0.4, flat=1.25, whole_form=0.0):
    """Leaves as overlapping ragged rounds, back to front, each lit from the sun's side. blobs: (x, y, radius, brighter
    by). whole_form > 0 also shades the whole crown as one round form."""
    mx, my = np.mean([b[0] for b in blobs]), np.mean([b[1] for b in blobs])
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * flat) < r * (1 - rag / 2 + rag * g)
        s = base + more + lift * (ux * SUN[0] + uy * SUN[1]) / r + 0.9 * (g - 0.5)
        s = s + whole_form * ((XX - mx) * SUN[0] + 1.6 * (YY - my) * SUN[1])
        t.put(on, name, whole(np.clip(s, low, top)))


def close_pinholes(t, name, step, above):
    """Fill the specks of sky inside a crown: one lone pale pixel among leaves reads as a fault."""
    for _ in range(2):
        full = np.pad(t.step >= 0, 1, mode='edge').astype(int)
        around = sum(np.roll(np.roll(full, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1]
        t.put((t.step < 0) & (around >= 6) & (YY < above), name, step)


def sky(stops, low):
    """The evening sky: stops of (row, step of tx_sky), and the glow where the sun has gone down, left, at row low."""
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    glow = 1.5 * np.exp(-(XX / 34) ** 2 - ((YY - low) / 6.0) ** 2) * ease((YY - low + 9) / 4)
    im[:] = colours('tx_sky', whole(s + glow, 4))
    return im


def cloud(im, x0, x1, row, deep=2, seed=0, lit=1.6, stops=None):
    """One long drift of evening cloud: a ragged level streak, rose-lit underneath and violet above, as steps of the
    sky's own ramp above the sky behind it."""
    for x in range(x0, x1 + 1):
        u = (x - x0) / max(1, x1 - x0)
        h = deep * math.sin(math.pi * min(1, max(0, u))) ** 0.6 * (0.6 + 0.8 * float(vn(x, 0, 5.0, seed)))
        top = row - int(round(h)) + 1
        for y in range(top, row + 1):
            if 0 <= x < N and 0 <= y < N and h > 0.5:
                s = float(np.interp(y, [r for r, _ in stops], [v for _, v in stops]))
                im[y, x] = arr(ramp('tx_sky', round(2 * (s + lit * (0.55 if y < row else 1.0))) / 2))


def hills(im, line, name, top_step, foot_step, deep=9, seed=0, ragged=0.0):
    """A rank of low rounded hills: line is its skyline, hazier toward its foot."""
    top = np.round(curve(line, XX) - ragged * vn(XX, 0 * XX, 1.7, seed))
    on = YY >= top
    down = np.clip((YY - top) / deep, 0, 1)
    s = top_step + (foot_step - top_step) * down + 0.9 * (vn(XX + 1.5 * YY, 2 * YY, 6, seed + 1) - 0.5)
    im[on] = colours(name, whole(s))[on]
    return on


def stroke(t, pts, name, step, wide=1.0, edge=None):
    """A tapering limb, trunk or post: pts (x, y, width); lit on the sun's side by `edge` steps."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            u = i / n
            x, y, w = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, (w0 + (w1 - w0) * u) * wide
            k = max(1, int(round(w)))
            a = int(round(x - (k - 1) / 2))
            for j in range(k):
                lit = edge if edge and j == 0 else 0
                t.dot(a + j, y, name, step + lit - (0.8 if k > 2 and j == k - 1 else 0))


def cedars(im, P, seed=11):
    """Small dark cedars in loose clumps along a hill's skyline and down its side, wider than tall."""
    rnd = np.random.RandomState(seed)
    for x, dy, w in P['cedars']:
        y = int(round(float(curve(P['near'], x)))) + dy
        for j in range(2):
            for i in range(w - (j == 0) * 2):
                px, py = x + i + (j == 0), y - 1 + j
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(ramp('tx_oak', 5.0 - 1.2 * (i > w / 2) - 0.6 * j + 0.4 * rnd.rand()))


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 0.8), (6, 2.3), (11, 4.2), (15, 5.9), (19, 7.6), (24, 9.2)],
        far=[(0, 21), (12, 19), (26, 21.4), (40, 19.4), (54, 18), (64, 19)],
        near=[(0, 24.6), (10, 25), (24, 24), (38, 23), (50, 21), (64, 22)],
        crest=[(0, 30), (16, 29), (30, 27.4), (44, 24.6), (64, 22)],
        cedars=[(1, 1, 4), (40, 0, 5), (44, 1, 3), (52, 0, 4), (59, 0, 5)],
        oak=(20, 29.5, 1.0),
        posts=[(60, 38, 63, 3), (32, 35, 45, 2), (22, 33.4, 38, 1)],
        perch=(42, 37), ranks=54, gaps=[(9, 36, 9, 1.8), (58, 30, 8, 1.6), (34, 43, 9, 1.7)],
        reds=[(8, 41), (12, 43), (61, 34), (28, 47), (33, 49), (24, 37), (41, 46)],
    ),
    False: dict(
        sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 5.2), (32, 7.4), (37, 9.2)],
        far=[(0, 34), (12, 32.4), (26, 34.4), (40, 33), (54, 31), (64, 32)],
        near=[(0, 37), (10, 37.4), (24, 36.6), (38, 35.6), (50, 34), (64, 35)],
        crest=[(0, 41), (16, 40.4), (30, 39), (44, 37), (64, 34.6)],
        cedars=[(34, 0, 4), (49, 0, 5), (58, 0, 4)],
        oak=(17, 41, 0.82),
        posts=[(60, 46, 63, 3), (33, 43, 52, 2), (23, 41.6, 46, 1)],
        perch=(42, 45), ranks=59, gaps=[(7, 46, 8, 1.5), (58, 41, 8, 1.4), (33, 50, 8, 1.4)],
        reds=[(6, 50), (11, 52), (62, 42), (27, 53), (16, 47)],
    ),
}

# the oak: crown clumps (x, y, radius, brighter by), about its foot, wider than tall and leaning to the right
OAK = [(-10, -8.6, 3.8, -1), (-4, -8.4, 3.8, -1.2), (3, -8.6, 4.2, -1.2), (10, -8, 4, -1), (16.4, -6.6, 3, -1),
       (-13, -9.4, 3, 0), (-8, -11.8, 4, .2), (-2, -11.4, 4.2, 0), (5, -12, 4.2, 0), (12, -10.4, 4, 0),
       (18, -7.6, 2.8, .1), (-6.4, -14.6, 3.4, .7), (0, -16, 3.8, .8), (6.4, -14.6, 3.4, .5), (-11.4, -12, 3, .6),
       (12.4, -13, 2.8, .3),
       (-3, -13, 2.4, .9), (3.6, -13.2, 2.2, .7), (-14.4, -8.2, 2, .7), (9.6, -11, 2.4, .9), (-7, -9.4, 2.2, .9),
       (1, -9.6, 2.2, .7), (15, -8.4, 2.2, .9)]


def oak(t, at):
    """One broad, low live oak: a short thick trunk leaning a little, boughs that leave at unlike heights, and a crown
    of overlapping clumps lit from the left."""
    x, y, z = at
    for pts in ([(x - .6, y + .4, 4.2), (x + .2, y - 3, 3), (x + 1.6, y - 6, 2.4), (x + 4, y - 9, 2)],
                [(x, y - 2.8, 2.2), (x - 4, y - 5.6, 1.8), (x - 8, y - 8, 1)],
                [(x + 1.2, y - 4.4, 2), (x + 7, y - 6.4, 1.6), (x + 12, y - 8, 1)]):
        stroke(t, [(x + (a - x) * z, y + (b - y) * z, w * z) for a, b, w in pts], 'tx_wood', 1.4, edge=1.8)
    clumps(t, 'tx_oak', [(x + a * z, y + b * z, r * z, m) for a, b, r, m in OAK], 5, base=3.2, lift=2.1,
           rag=0.32, top=8, whole_form=0.055)
    close_pinholes(t, 'tx_oak', 2.5, y - 5 * z)


# ---- the slope of flowers

# a bluebonnet's leaf: leaflets spread like the fingers of an open hand
HAND = ['...d.....',
        '.c.cc..cd',
        '.cc.c.cc.',
        '..ccbcc..',
        'dcccbb...',
        '....bcccd']
HANDS = {True: [(11, 63), (30, 64), (50, 63), (-3, 64)], False: [(9, 64), (28, 64), (49, 64)]}

TUFT = {'a': ('tx_bonnet_leaf', 2.6), 'b': ('tx_bonnet_leaf', 4.2), 'c': ('tx_bonnet_leaf', 6.2),
        'd': ('tx_bonnet_leaf', 7.4)}
BLOOM = {**TUFT, '0': ('tx_bluebonnet', 1.0), '1': ('tx_bluebonnet', 2.4), '2': ('tx_bluebonnet', 3.8),
         '3': ('tx_bluebonnet', 5.0), '4': ('tx_bluebonnet', 6.4), '5': ('tx_bluebonnet', 8.0),
         'w': ('tx_bluebonnet', 9.6), 'v': ('tx_limestone', 8.6)}
BRUSH = {**TUFT, 'r': ('tx_bonnet_paintbrush', 3.0), 'R': ('tx_bonnet_paintbrush', 4.8),
         'o': ('tx_bonnet_paintbrush', 6.6), 'O': ('tx_bonnet_paintbrush', 8.2)}

# near plants: a tapering spike of pea flowers, white at the tip, over leaves like an open hand
BONNET = {
    'tall': ['....w....',
             '...5v....',
             '...5w4...',
             '..4543...',
             '..3443...',
             '..43231..',
             '.432432..',
             '.23143311',
             '43242132.',
             '.2134321.',
             '43213243.',
             '321.3212.',
             '.11b.11..',
             '...bb....',
             '....b....',
             '....b..cc',
             'cc..bbcc.',
             '.ccbbbb..',
             '..bbb.bcc',
             'ccb.b....'],
    'mid': ['...w...',
            '..5v...',
            '..w43..',
            '.4432..',
            '.23431.',
            '4321432',
            '.143213',
            '3421321',
            '.21b11.',
            '...b...',
            'cc.b..c',
            '.cbbbcc',
            '..abb..'],
    'small': ['..w..',
              '.vw..',
              '.443.',
              '43231',
              '32132',
              '.121.',
              '..b..',
              'cbbc.',
              '.abbd'],
}
BRUSHES = {
    'mid': ['..o....',
            '.oR.o..',
            '..RrO..',
            'oRrR...',
            '.rRrR..',
            '.oRr...',
            '..rRrO.',
            '...r...',
            '...b...',
            '..cb...',
            '...bc..'],
    'small': ['.o...',
              '.Ro..',
              'ORr.o',
              '.rRO.',
              '.oRr.',
              '..b..',
              '.cb..'],
}


def ground(P):
    """For each pixel of the slope: how near it is (0 at the crest, 1 at the bottom edge) and where it lies on the
    ground (across, away), so that drifts close up with distance."""
    crest = curve(P['crest'], XX)
    t = np.clip((YY - crest) / (63 - crest), 0, 1)
    away = 1 / (t + 0.16)
    return crest, t, (XX - 24) * away * 0.34, away * 9


# plants in the middle of the slope, too small for petals: a pale tip, a lit side and a dark foot
SPIKES = {
    1: ['4', '2'],
    2: ['.5', '42', '21'],
    3: ['..5.', '.43.', '.432', '4321', '.21.'],
    4: ['..5..', '..54.', '.443.', '.4321', '43432', '34321', '.121.'],
}
REDS = {1: ['o', 'r'], 2: ['O.', 'oR', '.r'], 3: ['..O.', 'oRR.', '.rRO', '.Rr.']}


def field(P, seed=4):
    """The carpet far off, in smooth drifts of lighter and darker blue with a few green gaps; then plants in loose
    ranks, back to front, that grow from a tip and a foot to small tapering spikes over dark leaves."""
    T = Tones()
    crest, t, gx, gz = ground(P)
    on = YY >= np.round(crest)
    drift = ease((vn(gx + 0.6 * gz, gz, 8.0, seed) - 0.22) / 0.56)
    bare = np.zeros((N, N))
    for x, y, rx, ry in P['gaps']:
        d = np.hypot((XX - x) / rx, (YY - y + 0.12 * (XX - x)) / ry)
        bare = np.maximum(bare, ease((1.25 - d - 0.5 * vn(XX, YY * 1.5, 3, seed + 2)) / 0.4))
    carpet = 5.2 - 1.9 * (1 - drift) - 2.6 * ease((t - 0.10) / 0.3)
    T.put(on, 'tx_bluebonnet', whole(carpet))
    leafy = on & (t > 0.3) & (vn(XX, YY, 2.6, seed + 3) > 0.66 - 0.5 * ease((t - 0.4) / 0.4))
    T.put(leafy, 'tx_bonnet_leaf', whole(1.8 + 1.2 * vn(XX, YY, 3.4, seed + 8)))
    T.put(on & (bare > 0.5), 'tx_bonnet_leaf', whole(4.6 - 1.4 * t + 1.6 * (vn(XX, 2 * YY, 3, seed + 6) - 0.5)))
    bx, by = P['perch']
    calm = ease(1.6 - np.hypot((XX - bx - 4) / 13, (YY - by + 1) / 7.5))          # deeper blue behind the bird
    T.step = np.where(T.step >= 0, np.maximum(0, T.step - 0.8 * np.round(calm)), T.step)
    rnd = np.random.RandomState(seed)
    y, row = float(crest.min()) + 3, 0
    while y < P['ranks']:
        near0 = (y - float(crest.min())) / (63 - float(crest.min()))
        step = 2.4 + 4.6 * near0
        x = -1.0 + (row % 2) * step / 2
        while x < N + 2:
            px, py = x + 0.9 * (rnd.rand() - 0.5), y + (0.7 + 1.2 * near0) * (rnd.rand() - 0.5)
            ix, iy = int(min(63, max(0, px))), int(min(63, max(0, py)))
            near = t[iy, ix]
            size = 0 if near < 0.10 else 1 if near < 0.25 else 2 if near < 0.42 else 3 if near < 0.6 else 4
            thin = rnd.rand()
            if py >= crest[iy, ix] + 2 and size and not (bare[iy, ix] > 0.4 and thin < 0.85):
                light = 1.7 * (drift[iy, ix] - 0.62) + 0.9 * (thin - 0.5) - 1.7 * calm[iy, ix]
                T.sprite(SPIKES[size], ix, int(round(py)), BLOOM, light=float(whole(light, 2)))
            x += step
        y += 1.1 + 3.6 * near0
        row += 1
    for x, y in P['reds']:
        near = t[int(y), int(x)]
        T.sprite(REDS[1 if near < 0.25 else 2 if near < 0.5 else 3], x, y, BRUSH)
    return T


def fence(T, P):
    """Weathered cedar posts going away up the slope, and one wire that rests on their tops: no rail, no crossing."""
    posts = P['posts']
    for (xa, ya, _, _), (xb, yb, _, _) in zip(posts, posts[1:]):
        for x in range(int(round(xb)), int(round(xa)) + 1):
            u = (x - xb) / (xa - xb)
            y = yb + (ya - yb) * u + (3.84 * u * (1 - u) if xa > 50 else 0)
            T.dot(x, y, 'tx_wood', 1.2)
    for x, top, foot, w in posts:
        for y in range(int(round(top)), int(round(foot)) + 1):
            for i in range(w):
                s = (7.4 if i == 0 else 5.0 if i == 1 and w > 2 else 3.0) if w > 1 else 4.4
                s += 0.8 * (float(_hash(i, y // 3, x)) - 0.5) - (1.0 if y > foot - 3 else 0)
                T.dot(x + i, y, 'tx_wood', whole(s))


# ---- the flycatcher

BIRD = {'g': '#DAD9E6', 'G': '#B0AEC6', 'w': '#F4F0F0', 'k': '#16121E', 'd': '#3C3648', 's': '#FF9A78', 'S': '#E06A58',
        'e': '#16121E', 'b': '#2A2430'}
POSES = {
    'sit': ['...ggg..............',
            '.bgegGG.............',
            '...ggGd.............',
            '...wgGdd............',
            '..wwwGddd...........',
            '...wsSdddk..........',
            '...wsSSddkG.........',
            '....sSS.kkGG........',
            '.....f...kkGG.......',
            '..........kkGGG.....',
            '...........kkkGGk...',
            '.............kk.GGk.',
            '..............kkk.kk'],
    'level': ['...ggg..............',
              '.bgegGG.............',
              '...ggGd.............',
              '...wgGdd............',
              '..wwwGddd...........',
              '...wsSdddkGG........',
              '...wsSSddkkkGGGG....',
              '....sSS..kkkkkkGGGk.',
              '.....f.........kkkkk'],
    'tip': ['..............GGkk..',
            '...ggg......GGGk....',
            '.bgegGG...GGGk..kkk.',
            '...ggGd.GGGk.kkkk...',
            '...wgGddGkkkkk......',
            '...wwGdddkkk........',
            '...wsSdddk..........',
            '...wsSSdd...........',
            '....sSS.............',
            '.....f..............'],
    'up': ['.......dk.............',
           '..d...ddk.............',
           '..dd.sdd..............',
           '..gggsdk..............',
           'bkegggGdkkGGGGG.......',
           '.wwwwgssdkkkk..GGGGk..',
           '...wwsS......kkkkkk.kk'],
    'down': ['....d.................',
             '..ggdd...........GGkk.',
             'bkegggGdkkGGGGGGG.....',
             '.wwwwgsddkkkkkkk......',
             '...wwssddd.....kkkkkk.',
             '......sddk............',
             '.......ddk............',
             '........k.............'],
    'catch': ['.ggg....dk..........',
              'bkegg..ddk..........',
              '.wwgg.sdd...........',
              '..wwgGddkGG.........',
              '...wwgddkkGGG.......',
              '..dssSk.kk...GGG....',
              '.ddk.....kkk...GGk..',
              '.dk........kk.....kk',
              '............kkk.....',
              '..............kk....'],
    'turn': ['..dd..gg..',
             '...dd.gkeb',
             '...sdsggw.',
             '....Gdgww.',
             '....gdsw..',
             '....Gkd...',
             '...GGkd...',
             '...Gkk....',
             '..GGk.....',
             '..Gk.k....',
             '..k...k...'],
    'land': ['.......dk.......',
             '.d....ddk.......',
             '.ddgg.sdd.......',
             '.bkeggsdk.......',
             '..wwggGdd.......',
             '..wwwgsddk......',
             '...wwsSdkGG.....',
             '....sS..kkGG....',
             '....f....kk.GGk.',
             '..........kk..kk',
             '...........kk...'],
}
# the pixel of each pose that its place is measured from: the feet when it sits, the breast when it flies
MIDDLE = {'sit': (5, 8), 'level': (5, 8), 'tip': (5, 9), 'up': (5, 5), 'down': (5, 3), 'catch': (4, 3), 'turn': (6, 4),
          'land': (4, 8)}
# the short flight, from pose 12: (pose, columns and rows from the perch, heading right)
FLIGHT = {4: ('level', 0, 0, 0), 5: ('tip', 0, 0, 0), 6: ('tip', 0, 0, 0), 7: ('level', 0, 0, 0),
          12: ('up', -6, -6, 0), 13: ('down', -11, -9, 0), 14: ('up', -16, -7, 0), 15: ('catch', -19, -6, 0),
          16: ('turn', -16, -8, 0), 17: ('up', -10, -10, 1), 18: ('down', -4, -11, 1), 19: ('up', 2, -9, 1),
          20: ('turn', 6, -7, 1), 21: ('land', 0, -1, 0), 22: ('level', 0, 0, 0), 23: ('tip', 0, 0, 0),
          24: ('level', 0, 0, 0)}
# the insect it is after: columns and rows from the perch
INSECT = {8: (-30, 2), 9: (-28, 0), 10: (-29, -2), 11: (-27, -4), 12: (-28, -6), 13: (-26, -7), 14: (-24, -7)}


def bird(im, pose, x, y, right=False):
    """Lay a hand-drawn pose so that its MIDDLE falls on (x, y). It is only ever mirrored, never turned."""
    rows, (ax, ay) = POSES[pose], MIDDLE[pose]
    if pose == 'turn':
        right = not right
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in BIRD:
                px, py = x + (ax - i if right else i - ax), y + j - ay
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(BIRD[ch])


def flycatcher(im, P, p):
    x, y = P['perch']
    if p in INSECT:
        dx, dy = INSECT[p]
        im[y + dy, x + dx] = arr('#FFE9A0')
        im[y + dy - 1, x + dx + 1] = arr(ramp('tx_bluebonnet', 7.6))
    pose, dx, dy, right = FLIGHT.get(p, ('sit', 0, 0, 0))
    bird(im, pose, x + dx, y + dy, bool(right))


# ---- the breeze

def gust(p):
    """The breeze at pose p, 0..1 per pixel: one soft band crossing from the left, once a loop."""
    c = -26 + 6.4 * (p - 2)
    d = (XX + 0.35 * (YY - 40) - c) / 22.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)


NEAR = {True: [('small', 'B', 10, 56), ('small', 'R', 38, 57), ('small', 'B', 29, 57), ('mid', 'B', 49, 59),
               ('tall', 'B', 1, 64), ('mid', 'R', 13, 60), ('tall', 'B', 21, 65), ('mid', 'B', 33, 63),
               ('tall', 'B', 43, 66), ('small', 'B', 54, 63)],
        False: [('small', 'B', 9, 58), ('small', 'R', 36, 60), ('small', 'B', 50, 60), ('mid', 'B', 1, 64),
                ('mid', 'R', 11, 66), ('mid', 'B', 19, 65), ('small', 'B', 29, 64), ('mid', 'B', 41, 66),
                ('small', 'B', 52, 67)]}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P['sky'], float(P['far'][0][1]))
        if art:
            cloud(im, 36, 60, 7, 2, 3, stops=P['sky'])
            cloud(im, 46, 70, 11, 2, 5, stops=P['sky'])
        hills(im, P['far'], 'tx_haze', 3.6, 6.4, 5, 2)
        hills(im, P['near'], 'tx_oak', 8.6, 6.6, 6, 7)
        top = YY == np.round(curve(P['near'], XX))
        im[top] = colours('tx_grass', 7.2 - 1.6 * XX / N)[top]
        cedars(im, P)
        T = field(P)
        x, y, z = P['oak']
        shade = np.hypot((XX - x - 5) / (17 * z), (YY - y - 2.4 * z) / (3.4 * z)) < 1
        T.step[shade & (T.name >= 0)] -= 2.4
        T.step = np.where((T.name >= 0), np.maximum(T.step, 0), T.step)
        tree = Tones()
        oak(tree, P['oak'])
        F = Tones()
        fence(F, P)
        _STILL[art] = (im, T, tree, F)
    return _STILL[art]


FLOWERS = ('tx_bluebonnet', 'tx_bonnet_paintbrush', 'tx_bonnet_leaf')


def frame_at(p, art):
    P = PLAN[art]
    ground_im, T, tree, F = still(art)
    im = ground_im.copy()
    g = gust(p)
    T.lay(im, 1.3 * g, FLOWERS)
    tree.lay(im)
    F.lay(im)
    plants = Tones()
    for x, foot in HANDS[art]:
        plants.sprite(HAND, x, foot, TUFT)
    for size, kind, x, foot in NEAR[art]:
        rows = (BONNET if kind == 'B' else BRUSHES)[size]
        lean = 1 if g[min(63, foot - 6), min(63, max(0, x + 4))] > 0.5 else 0
        plants.sprite(rows, x, foot, BLOOM if kind == 'B' else BRUSH, lean)
    rim = plants.step >= 0
    rim = (np.roll(rim, 1, 1) | np.roll(rim, -1, 1) | np.roll(rim, -1, 0)) & ~rim & (F.step < 0)
    im[rim] = colours('tx_bonnet_leaf', 1.4 + 0 * XX)[rim]
    plants.lay(im, 0.8 * g, FLOWERS)
    flycatcher(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'slope')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp(name, i / 10))) for t in TEXT
               for name, top in SAFE.items() for i in range(round(top * 10) + 1)) >= 4.5
    skies = {'evening': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], 40)[0:28, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
