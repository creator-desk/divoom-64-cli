"""quilt-porch: Quilts on the Line, a day design of the Tennessee series.

The picture. A late April morning beside a mountain cabin. Three big patchwork quilts hang on one line that runs from
the porch post at the left to a dogwood at the right: rows of red and plum sawtooth triangles on cream, big cream,
gold and rose diamonds on blue, and a zigzag in green, cream, rose and gold. Of the cabin only a corner shows: weathered logs
with their notched ends, the porch roof of shakes, the post and a rocking chair. A dogwood branch in white and pink
bloom reaches in at the top right, soft green ridges stand behind, and a russet hen walks in the grass under the line.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A breath of wind runs along the line and the quilts lift one after
another, their hems trailing and their folds catching the light. A petal drops from the dogwood. The hen, strolling
under the quilts, stops, looks up, pecks at the petal and walks back the other way. The quilts settle.

The face. The same line lower down under an open hazy sky, the cabin and the dogwood in the side columns; nothing at
x 10-54 above row 28 moves.

Cloth. A quilt is a grid of patches, (column, row) giving a ramp and a step. `swing` says how far the wind has each
column, and `quilt` slides each row of the cloth sideways and shortens each column by whole pixels, so a patch keeps its
edges. The folds are steps added along each patch's own ramp. No pattern makes a cross, a star, a flag or a letter.

The ramps tn_sky, tn_haze, tn_moss, tn_leaf, tn_petal, tn_timber and tn_lamp, the text pair and the helpers come from
the series' opener (smokies_wildflowers.py), tn_cove_log and tn_cove_shake from cades_cove.py; tn_quilt_* belong to
this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'quilt-porch'
FRAMES, SPEED = 48, 200
META = {"title": "Quilts on the Line", "category": "nature",
        "description": "Bright patchwork quilts lift in the wind on a line beside a mountain cabin, a dogwood in bloom "
                       "and a hen strolling under. #tennessee #quilts #pixelart"}
# the series' day pair, dark on pale haze: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # hazy day sky: teal far up (0-2), soft green haze (3-6), green-gold (7-8), sun in haze (9-10)
    'tn_sky': pk.make_ramp(['#2C6480', '#5496A0', '#8CC0A8', '#BCDAA4', '#E2EAAE', '#FFF2C0']),
    # mountain and forest layers: near blue-green (0-2), middle (3-5), far soft green (6-8), sunlit haze (9-10)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    # moss, pasture, sunny woods: hemlock shade (0-2), moss (3-5), sunlit moss (6-8), glow (9-10)
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    # new leaves: teal shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    # white petals: blue-violet shade (0-3), lilac (4-5), soft white (6-8), cream (9-10)
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    # old timber, bark, rocking chair: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # a beak, a flower's heart: plum and rust (0-3), orange (4-5), amber (6-7), gold to cream (8-10)
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    # weathered shakes: violet-grey in shade (0-4), silver-tan (5-7), first sun (8-10)
    'tn_cove_shake': pk.make_ramp(['#2C2748', '#564C6C', '#8A7A88', '#C4A68C', '#F0CE92', '#FFECBC']),
    # weathered logs: plum shade (0-2), grey-brown (3-5), tan in the sun (6-8)
    'tn_cove_log': pk.make_ramp(['#261A36', '#4C3848', '#7E5E54', '#B08A66', '#DCB882', '#FAE6B4']),
    # the quilts' cloth, each from the shade of a fold (2-4) through plain daylight (6) to a lit fold (8)
    'tn_quilt_cream': pk.make_ramp(['#6A5E86', '#A08CA0', '#D0B8AA', '#F0DCBC', '#FFF0D2', '#FFF8E4']),
    'tn_quilt_red': pk.make_ramp(['#4A1238', '#7C1C3C', '#B02C3C', '#DC4440', '#F47254', '#FFA67C']),
    'tn_quilt_blue': pk.make_ramp(['#1C1C58', '#26347E', '#3454A8', '#4C7CCC', '#78A6E4', '#B0D0F4']),
    'tn_quilt_gold': pk.make_ramp(['#6C3034', '#A45A30', '#D88C30', '#F8B840', '#FFD66C', '#FFEEA8']),
    'tn_quilt_rose': pk.make_ramp(['#5C1C54', '#943468', '#CC5482', '#F0809C', '#FFAAB4', '#FFD4D0']),
    'tn_quilt_green': pk.make_ramp(['#0C3444', '#125854', '#1E8068', '#38A67C', '#74CA94', '#B8E8B4']),
    'tn_quilt_plum': pk.make_ramp(['#2A1450', '#46226E', '#683692', '#8C54B4', '#B27ED0', '#DAB2E8']),
    # the hen: plum shade (0-2), russet (3-5), copper back (6-8)
    'tn_quilt_hen': pk.make_ramp(['#2A1030', '#5A2030', '#96382A', '#CC6030', '#F09450', '#FFCC8C']),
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
            im[on] = colours(name, whole(s, 2))[on]


# ---- sky, ridges, grass

def sky(T, stops, warm):
    """Lit haze: stops of (row, step of tn_sky); warm: (x, row, reach, lift), where the sun comes through."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.7 * r)) ** 2)
    T.put(YY < N, 'tn_sky', whole(s, 2))


def ridge(T, line, foot, top, low, rough=0.0, seed=0):
    """One rounded ridge in haze: nearly flat, paler toward its foot; rough: a tree-covered crest."""
    c = curve(line, XX)
    t = np.round(c + rough * (vn(XX, 0 * XX, 2.2, seed) - 0.5) * 2)
    d = np.clip((YY - c) / max(1.0, foot - np.min(c)), 0, 1)
    s = top + (low - top) * d ** 1.3 + 0.8 * (vn(XX + 0.6 * YY, YY * 0.7, 5.0, seed + 1) - 0.5)
    T.put((YY >= t) & (YY <= foot), 'tn_haze', whole(s, 2))


def grass(T, P):
    """The yard: a dark hedge of woods at its far side, then long soft streaks, sunniest where the hen walks."""
    f = P['floor']
    wood = np.round(f - 2.5 - 3.4 * vn(XX, 0 * XX, 4.2, 47) - 1.2 * vn(XX, 0 * XX, 1.9, 46))
    T.put((YY >= wood) & (YY < f), 'tn_moss', whole(3.0 + 1.3 * (YY <= wood + 1) + 1.1 * (vn(XX, YY, 2.2, 48) - 0.5)))
    z = np.clip((YY - f) / (63.0 - f), 0, 1)
    s = 5.0 + 1.7 * ease(1.5 - np.abs(YY - P['run']) / 5.0) + 1.7 * (vn(XX / (2.2 + 2 * z), YY / (1.2 + 1.6 * z), 2.6, 41) - 0.5)
    s = s - 1.6 * ease((YY - 60) / 3.0)
    T.put(YY >= f, 'tn_moss', whole(np.clip(s, 2.5, 7.6)))


# ---- the cabin's corner

CHAIR = ['t.........',
         'tT........',
         '.tT.......',
         '.tT.......',
         '.tTTTTTT..',
         '..tT...t..',
         '..tT...t..',
         '..tTTTTTT.',
         '..ttttttt.',
         '..t....t..',
         't.t....t.t',
         '.TTTTTTTT.']


def cabin(T, P):
    """A corner of the cabin: the porch roof, the log wall in its shade, the post, the floor and a rocking chair."""
    c = P['cabin']
    wall, eave, floor, post = c['wall'], c['eave'], c['floor'], c['post']
    for y in range(eave + 1, floor):                     # logs of three rows, the fourth is pale chinking
        k = (y - eave - 1) % 4
        out = 2 if ((y - eave - 1) // 4) % 2 == 0 else 1  # every other log runs on past the corner
        for x in range(0, wall + (out if k < 3 else 0)):
            s = {0: 4.4, 1: 3.4, 2: 2.0, 3: 1.4}[k] + 0.6 * (float(vn(x, (y - eave - 1) // 4 * 9, 5.0, 5)) - 0.5) * 2
            if k < 3 and x >= wall - 1:
                s = 6.6 - k                              # the log's sawn end, in the light
            s -= 1.6 * max(0.0, 1 - (y - eave - 1) / 5.0)  # the roof's shade
            if k == 3:
                T.dot(x, y, 'tn_cove_shake', 4.2 if y > eave + 5 else 3.2)
            else:
                T.dot(x, y, 'tn_cove_log', whole(s))
    for x in range(0, post + 3):                         # the floor's edge and the dark under it
        T.dot(x, floor, 'tn_cove_shake', 7.6)
        T.dot(x, floor + 1, 'tn_cove_shake', 4.6)
        for y in range(floor + 2, floor + c['under'] + 2):
            T.dot(x, y, 'tn_moss', 1.0)
    for y in range(floor + 2, floor + c['under'] + 2):   # the stone the post stands on
        for x in range(post - 1, post + 3):
            T.dot(x, y, 'tn_cove_shake', 6.0 - 1.4 * (x - post) / 2 - (y % 2))
    T.sprite(CHAIR, c['chair'], floor - 1, {'t': ('tn_timber', 7.4), 'T': ('tn_timber', 8.8)})
    for y in range(eave, floor):                         # the post
        for x, s in ((post, 7.0), (post + 1, 4.8)):
            T.dot(x, y, 'tn_cove_log', s - (1.6 if y < eave + 2 else 0))
    for y in range(c['top'], eave + 1):                  # the roof comes down toward us in rows of shakes
        row = y - c['top']
        edge = c['edge'] + row * c['slope']
        for x in range(0, int(round(edge)) + 1):
            k = row % 3
            cut = (x + (row // 3) * 2) // 3
            s = 7.0 + 1.9 * (float(_hash(cut * 1.0, row // 3 * 1.0, 8)) - 0.5) - (1.9 if k == 2 else 0.0)
            T.dot(x, y, 'tn_cove_shake', whole(s) if y < eave else 2.0)


# ---- the quilts

def triangles(u, v):
    """Rows of sawtooth triangles on cream, a red row and a plum row by turns."""
    a, b = (u - 1) % 5, v % 5
    if a + b >= 4:
        return ('tn_quilt_plum', 4.8) if (v // 5) % 2 else ('tn_quilt_red', 6.0)
    return 'tn_quilt_cream', 7.4


def diamonds(u, v):
    """Big plain diamonds on blue, cream, gold and rose by turns. Eight wide, two at the tips, so none is a plus."""
    i, j = (u - 1) // 9, (v - 1) // 9
    a, b = (u - 1) % 9, (v - 1) % 9
    if a < 8 and b < 8 and abs(a - 3.5) + abs(b - 3.5) <= 4:
        return (('tn_quilt_cream', 7.4), ('tn_quilt_gold', 6.6), ('tn_quilt_rose', 6.4))[(i + 2 * j) % 3]
    return 'tn_quilt_blue', 4.6


def zigzag(u, v):
    """Bands of zigzag, four rows deep."""
    a = (u + 1) % 8
    k = (v + (a if a < 4 else 7 - a)) // 4 % 4
    return (('tn_quilt_green', 5.2), ('tn_quilt_cream', 7.4), ('tn_quilt_rose', 6.0), ('tn_quilt_gold', 6.6))[k]


def swing(x, p):
    """How far the breath of wind has the cloth at column x, 0..1. It runs along the line once a loop."""
    c = -26 + 4.2 * (p - 1)
    d = (np.asarray(x, float) - c) / 24.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)


def hang(P, Q):
    """The row a quilt hangs from: one for its whole width, so that its patches stay square."""
    return int(round(float(curve(P['line'], Q[0] + Q[1] / 2.0))))


def quilt(T, P, Q, p):
    """One quilt over the line. Each row slides by whole pixels and each column shortens by whole rows."""
    x0, w, h, pattern, hem, seed = Q
    mid = float(swing(x0 + w / 2.0, p))
    top = hang(P, Q)
    for y in range(top, N):
        for x in range(max(0, x0 - 2), min(N, x0 + w + 8)):
            v = float(y - top)
            for _ in range(2):
                t = min(1.2, v / h)
                u = x - x0 - round(P['trail'] * mid * t ** 1.5)
                g = float(swing(x0 + u, p))
                up = round(P['lift'] * (0.55 * mid + 0.45 * g))
                v = (y - top) * h / float(h - up)
            u, v = int(u), int(v)
            low = h - (1 if math.sin(2 * math.pi * 1.5 * u / w + seed) > 0.2 else 0)      # the hem's own waves
            if not (0 <= u < w and 0 <= v < low):
                continue
            t = v / h
            ph = 2 * math.pi * (u / 7.4 + 0.10 * t) + seed
            a = ph - 2.6 * mid
            fold = math.sin(a) - 0.3 * math.cos(2 * a)
            s = 0.95 * fold * (0.8 + 0.8 * g) * (0.45 + 0.8 * t) + 0.9 * g * (t - 0.35)
            if u in (0, w - 1) or v >= h - 2:
                name, base = hem
            else:
                name, base = pattern(u, v)
            if v == 0 and 4 <= u < w - 4:                # it sags between its pegs, and the line shows
                T.dot(x, y, 'tn_cove_log', 1.6)
                continue
            T.dot(x, y, name, base + whole(s))


def rope(T, P):
    """The line itself, and the pegs: two pixels wide and astride the top hem, so that none makes a cross."""
    for x in range(P['tie'][0], P['tie'][1] + 1):
        T.dot(x, round(float(curve(P['line'], x))), 'tn_cove_log', 1.6)


def pegs(T, P):
    for x0, w, h, pattern, hem, seed in P['quilts']:
        for x in (x0 + 1, x0 + w - 3):
            for i in (0, 1):
                y = hang(P, (x0, w))
                T.dot(x + i, y - 1, 'tn_timber', 8.0 - 2 * i)
                T.dot(x + i, y, 'tn_timber', 6.4 - 2 * i)


# ---- the dogwood

BLOOM = {'W': ('tn_petal', 9.6), 'w': ('tn_petal', 8.0), 's': ('tn_petal', 5.6), 'p': ('tn_quilt_rose', 8.6),
         'P': ('tn_quilt_rose', 7.0), 'h': ('tn_lamp', 7.6), 'g': ('tn_leaf', 6.0), 'G': ('tn_leaf', 3.6)}
HEADS = {
    'a': ['.WW..pp.',
          'WWWwppww',
          'pWWhgwww',
          '.wwhhWWp',
          '..WWWWW.',
          '..pWWs..'],
    'b': ['..pWW..',
          '.WWWWww',
          'pWwhgws',
          'WWshWWp',
          '.ss.WW.'],
    'c': ['.WWp.',
          'WWhWW',
          'pWgws',
          '..ss.'],
    'd': ['.pW..',
          'WWhwp',
          '.swWW',
          '...s.'],
    'e': ['Wp.', 'WWw', '.sp'],
}


def dogwood(T, P, p):
    """The branch: dark limbs, then leaves, then flowers tilted each its own way, overlapping."""
    for pts in P['limbs']:
        for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
            n = int(2 * max(abs(x1 - x0), abs(y1 - y0), 1))
            for i in range(n + 1):
                t = i / n
                x, y, w = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w0 + (w1 - w0) * t
                for j in range(max(1, int(round(w)))):
                    if abs(x1 - x0) > abs(y1 - y0):
                        T.dot(x, y + j, 'tn_timber', 3.6 if j == 0 else 1.6)
                    else:
                        T.dot(x + j, y, 'tn_timber', 3.6 if j == 0 else 1.6)
    for x, y, flip in P['leaves']:
        T.sprite(['.gg', 'ggG', 'G..'], x, y + 1, BLOOM, flip=flip)
    for i, (kind, x, y, flip) in enumerate(P['heads']):
        rows = HEADS[kind]
        dip = 1 if i in P['nods'] and 21 + i % 2 <= p <= 26 + i % 3 else 0     # the wind's end
        T.sprite(rows, x, y + dip + len(rows) - 1, BLOOM, flip=flip)


VIOLET = {'b': ['v.w', 'wyv', 'uv.'], 'c': ['vw', 'uv']}
VIOLET_INK = {'u': ('tn_quilt_plum', 3.4), 'v': ('tn_quilt_plum', 5.6), 'w': ('tn_quilt_plum', 8.0), 'y': ('tn_lamp', 7.6)}


def violets(T, spots):
    """Small violets low in the grass, each over a round dark leaf."""
    for x, y, kind in spots:
        for dx, dy in ((-1, 1), (0, 1), (1, 1), (2, 1), (-1, 0), (2, 0), (0, 2), (1, 2)):
            T.dot(x + dx, y + dy, 'tn_leaf', 2.0 if dy < 2 else 3.6)
        T.sprite(VIOLET[kind], x - 1, y + 1, VIOLET_INK)


# ---- the hen, heading right

INK = {'b': ('tn_quilt_hen', 4.2), 'B': ('tn_quilt_hen', 5.8), 'C': ('tn_quilt_hen', 7.4), 'd': ('tn_quilt_hen', 2.4),
       't': ('tn_quilt_hen', 1.4), 'r': ('tn_quilt_red', 6.4), 'y': ('tn_lamp', 7.4), 'e': ('tn_quilt_hen', 0.0),
       'l': ('tn_lamp', 4.6)}
HEN = {
    'stand': ['......rr.',
              't.....CC.',
              'tt...CCey',
              'tdb.bBBr.',
              '.dbCCCBb.',
              '.dbBBBBb.',
              '..dbbbb..',
              '...l.l...',
              '...ll.ll.'],
    'walk': ['......rr.',
             't.....CC.',
             'tt...CCey',
             'tdb.bBBr.',
             '.dbCCCBb.',
             '.dbBBBBb.',
             '..dbbbb..',
             '...l..l..',
             '..ll..ll.'],
    'up': ['......rr.',
           '......Cey',
           't.....CCr',
           'tt....CC.',
           'tdb.bBBb.',
           '.dbCCCBb.',
           '.dbBBBBb.',
           '..dbbbb..',
           '...l.l...',
           '...ll.ll.'],
    'down': ['tt.......',
             'ttdb.....',
             '.dbCCCb..',
             '.dbBBBBb.',
             '..dbbbBCr',
             '...l.lCer',
             '...l.l.yr',
             '...ll.ll.'],
    'turn': ['...rr..',
             '...CC..',
             't..Cey.',
             'tb.Br..',
             'dbCBb..',
             'dbBBb..',
             '.dbb...',
             '..l.l..',
             '..llll.'],
}


def hen(T, P, p):
    pose, dx, left = STROLL[p]
    x, foot = P['hen']
    rows = HEN[pose]
    for i in range(1, 8):
        T.dot(x + dx + i, foot + 1, 'tn_moss', 3.2)
    T.sprite(rows, x + dx + (1 if pose == 'turn' else 0), foot, INK, flip=left)


def steps(start, n, way):
    return [('walk' if i % 2 == 0 else 'stand', start + 2 * way * (i + 1), way < 0) for i in range(n)]


# pose by pose: (drawing, columns from its spot, heading left)
STROLL = ([('stand', 0, False)] * 4 + steps(0, 5, 1) + [('down', 10, False)] * 2 + steps(10, 3, 1)
          + [('stand', 16, False)] + [('up', 16, False)] * 3 + [('stand', 16, False), ('down', 16, False), ('down', 16, False)]
          + [('stand', 16, False), ('turn', 16, True)] + steps(16, 8, -1) + [('turn', 0, False)])


def petal(T, P, p):
    """One petal falls from the dogwood on a swaying path and lies in the grass until the hen picks it up."""
    if not P['fall'][0] <= p < 20:
        return
    a, b = P['fall']
    t = min(1.0, (p - a) / (b - a))
    (x0, y0), (x1, y1) = P['from'], P['to']
    x, y = x0 + (x1 - x0) * t + 1.6 * math.sin(2 * math.pi * 1.5 * t), y0 + (y1 - y0) * t
    T.dot(x, y, 'tn_petal', 10)
    T.dot(x + 1, y, 'tn_quilt_rose', 8.6)


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 3.8), (10, 5.0), (22, 6.6), (34, 7.6)], warm=(16, 4, 20, 1.6), floor=43, run=56,
        ridges=[dict(line=[(0, 14), (14, 13), (25, 8), (36, 10.5), (46, 14), (64, 10)], foot=44, top=5.4, low=8.0),
                dict(line=[(0, 19), (14, 17), (22, 15), (34, 18), (50, 16), (64, 19)], foot=44, top=4.2, low=6.8, seed=3),
                dict(line=[(0, 30), (16, 31), (32, 33), (48, 31), (64, 28)], foot=44, top=3.4, low=5.6, rough=0.8, seed=7)],
        cabin=dict(wall=10, top=-1, eave=14, floor=50, post=12, under=4, chair=0, edge=7, slope=0.72),
        line=[(13, 18), (36, 20), (64, 17)], tie=(13, 63),
        quilts=[(15, 16, 27, triangles, ('tn_quilt_red', 4.0), 0.3), (32, 20, 29, diamonds, ('tn_quilt_blue', 3.6), 2.0),
                (53, 13, 27, zigzag, ('tn_quilt_green', 4.0), 4.1)],
        trail=4.4, lift=6.0,
        limbs=[[(66, 3, 3), (56, 5, 2), (46, 4, 1.4), (38, 7, 1)], [(57, 5, 1.6), (50, 10, 1), (45, 12, 1)]],
        leaves=[(36, 9, False), (42, 1, True), (53, 12, False), (47, 14, False)],
        heads=[('a', 55, 0, False), ('b', 47, 1, True), ('c', 40, 3, False), ('b', 57, 8, False), ('c', 50, 8, True),
               ('d', 43, 10, False), ('e', 36, 6, False)],
        nods=(2, 5, 6), violets=[(2, 60, 'b'), (60, 59, 'b'), (57, 62, 'c')],
        hen=(24, 60), fall=(6, 14), **{'from': (45, 15), 'to': (49, 60)}),
    False: dict(
        sky=[(0, 3.3), (10, 4.1), (24, 5.5), (36, 6.5)], warm=(30, 17.5, 24, 0.85), floor=49, run=58,
        ridges=[dict(line=[(0, 28), (14, 29), (28, 29), (40, 30), (52, 30), (64, 27)], foot=50, top=6.6, low=8.4),
                dict(line=[(0, 33), (12, 35), (26, 34), (40, 36), (54, 35), (64, 32)], foot=50, top=5.0, low=7.4, seed=3),
                dict(line=[(0, 40), (16, 41), (32, 42), (48, 41), (64, 38)], foot=50, top=3.4, low=5.6, rough=0.8, seed=7)],
        cabin=dict(wall=8, top=16, eave=24, floor=55, post=10, under=3, chair=0, edge=4, slope=0.9),
        line=[(11, 30), (36, 32), (64, 30)], tie=(11, 63),
        quilts=[(12, 16, 22, triangles, ('tn_quilt_red', 4.0), 0.3), (29, 20, 20, diamonds, ('tn_quilt_blue', 3.6), 2.0),
                (50, 13, 19, zigzag, ('tn_quilt_green', 4.0), 4.1)],
        trail=3.4, lift=5.0,
        limbs=[[(66, 7, 2.4), (59, 10, 2), (53, 9, 1), (49, 11, 1)], [(60, 11, 1.4), (57, 16, 1), (56, 21, 1)]],
        leaves=[(47, 13, False), (54, 5, True), (54, 22, False)],
        heads=[('a', 57, 3, False), ('c', 51, 6, True), ('e', 47, 9, False), ('b', 58, 12, True), ('b', 55, 18, False)],
        nods=(3, 4), violets=[(3, 61, 'b'), (60, 61, 'b')],
        hen=(22, 62), fall=(6, 14), **{'from': (58, 23), 'to': (47, 62)}),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        B = Tones()
        sky(B, P['sky'], P['warm'])
        for r in P['ridges']:
            ridge(B, **r)
        grass(B, P)
        x0, d = P['quilts'][0][0], YY - P['floor'] - 4 - np.round(1.2 * vn(XX, 0 * XX, 6.0, 19))
        on = (B.name == B.index('tn_moss')) & (d >= 0) & (d <= 1) & (XX > x0 + 2)    # the quilts' soft shade
        B.step[on] -= 1.3
        cabin(B, P)
        violets(B, P['violets'])
        _STILL[art] = B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    B = still(art)
    im = np.zeros((N, N, 3))
    B.lay(im)
    C = Tones()
    rope(C, P)
    for Q in P['quilts']:
        quilt(C, P, Q, p)
    pegs(C, P)
    C.lay(im)
    F = Tones()
    dogwood(F, P, p)
    F.lay(im)
    H = Tones()
    petal(H, P, p)
    hen(H, P, p)
    H.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'quilts')


if __name__ == '__main__':
    assert len(STROLL) == BEATS, len(STROLL)
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
