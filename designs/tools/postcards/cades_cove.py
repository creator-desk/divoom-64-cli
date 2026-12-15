"""cades-cove: Cades Cove, a day design of the Tennessee series.

The picture. Sunrise in a wide mountain valley in late April. Four layers of rounded ridges stand behind, from far soft
green to near blue-green, over a flat green meadow. One small cabin of squared logs, with a shake roof and a stone
chimney, stands right of the middle under a dark oak, and a zigzag split-rail fence comes up to it from the near corner.
White-tailed deer graze on the open grass, and mist lies in low flat banks along the far side of the meadow. The cabin
is our own, not a portrait of one that stands there.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The sun comes over the ridge on the left and its light creeps across
the grass and up the cabin's roof. The mist lifts off the meadow, rises across the dark ridge and thins away. One deer
raises its head, flicks its white tail, takes a few steps, grazes, and comes back. The light eases, and new mist gathers
on the grass. Frame 0: mist low, the nearest deer looking up.

The face. The same valley drawn again lower down, under an open hazy sky; nothing at x 10-54 above row 28 moves.

The ramps tn_sky, tn_haze, tn_moss and tn_timber, the text pair and the helpers come from the series' opener
(smokies_wildflowers.py); tn_cove_* belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cades-cove'
FRAMES, SPEED = 48, 200
META = {"title": "Cades Cove", "category": "nature",
        "description": "Mist lifts off the green floor of Cades Cove at sunrise as white-tailed deer graze by a log "
                       "cabin, the Smokies behind. #tennessee #smokymountains #pixelart"}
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
    # old timber, bark, wooden rooms, horses: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # weathered shakes: violet-grey in shade (0-4), silver-tan (5-7), first sun (8-10)
    'tn_cove_shake': pk.make_ramp(['#2C2748', '#564C6C', '#8A7A88', '#C4A68C', '#F0CE92', '#FFECBC']),
    # weathered squared logs: plum shade (0-2), grey-brown (3-5), tan in the sun (6-8)
    'tn_cove_log': pk.make_ramp(['#261A36', '#4C3848', '#7E5E54', '#B08A66', '#DCB882', '#FAE6B4']),
    # fieldstone: violet-grey (0-3), warm grey (4-6), buff (7-9)
    'tn_cove_stone': pk.make_ramp(['#342E4C', '#625C70', '#948A86', '#C2B294', '#E6D6A8', '#FFF2CC']),
    # the deer's spring coat: plum-brown legs and shade (0-3), russet (4-6), sunlit back (7-8)
    'tn_cove_deer': pk.make_ramp(['#2A1430', '#5A2A34', '#92482E', '#C07038', '#E6A460', '#FCE0A8']),
    # mist: blue-green in shade (0-3), soft silver green (4-7), sunlit cream (8-10)
    'tn_cove_mist': pk.make_ramp(['#6FA6A4', '#93C0B2', '#B4D6BE', '#D2E6C8', '#EAF0CC', '#FFF6D2']),
})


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


# ---- light and time

def span(p, a, b):
    """0 before pose a, 1 after pose b, easing between."""
    return float(ease((p - a) / (b - a)))


def sun(p):
    """The sunrise, 0..1: comes up, holds, and eases off behind the haze."""
    return span(p, 2, 13) * (1 - span(p, 19, 31))


def creep(p, P):
    """Steps of sunlight to add on the ground: its edge slides in from the left, soft and slanting."""
    edge = P['sunlit'][0] + (P['sunlit'][1] - P['sunlit'][0]) * sun(p)
    d = (edge + 0.9 * (YY - P['floor']) + 5 * (vn(XX, 3 * YY, 9, 33) - 0.5) - XX) / 13
    return 1.7 * ease(d)


# ---- sky and mountains

def sky(T, stops, warm):
    """Lit haze: stops of (row, step of tn_sky); warm: (x, row, reach, lift), where the sun is about to show."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    T.put(YY < N, 'tn_sky', whole(s, 2))


def ridge(T, line, foot, top, low, folds=0.0, rough=0.0, seed=0):
    """One rounded ridge: a nearly flat tone, paler toward its foot where haze lies; folds: how strongly its spurs
    show, each lit on the left; rough: a tree-covered crest."""
    c = curve(line, XX)
    t = np.round(c + rough * (vn(XX, 0 * XX, 2.2, seed) - 0.5) * 2)
    d = np.clip((YY - c) / max(1.0, foot - np.min(c)), 0, 1)
    s = top + (low - top) * d ** 1.3
    u = XX + (0.9 + 0.3 * np.sin(XX / 9 + seed)) * (YY - c) * np.where(vn(XX, 0 * XX, 16, seed + 4) > 0.5, 1, -0.8)
    s = s + folds * 2 * (vn(u, 0.25 * YY, 6.5, seed + 1) - 0.5)
    T.put((YY >= t) & (YY <= foot), 'tn_haze', whole(s, 2))


# ---- the meadow

def meadow(T, P):
    """The valley floor: long flat streaks of grass that widen toward us."""
    f = P['floor']
    top = np.round(f + 0.8 * (vn(XX, 0 * XX, 12, 40) - 0.5))
    wood = np.round(f - 1.2 - 2.6 * vn(XX, 0 * XX, 3.2, 47))                    # the far edge's line of trees
    T.put((YY >= wood) & (YY < top), 'tn_moss', whole(1.7 + 1.1 * (YY == wood) + 0.9 * (vn(XX, YY, 2.2, 48) - 0.5)))
    z = np.clip((YY - f) / (63.0 - f), 0, 1)
    w = 1.2 + 5.0 * z
    s = 5.1 - 1.2 * z + 2.0 * (vn(XX / (2.4 + 2 * z), YY / w * 2.2, 3.4, 41) - 0.5)
    s = s + 0.9 * z * (vn(XX, YY * 0.7, 1.7, 42) - 0.5)
    for (x, y, a, b, v) in P['patches']:                # broad swells, pale or dark
        s = s + v * ease(1.5 - np.hypot((XX - x) / a, (YY - y) / b) * 1.2)
    T.put(YY >= top, 'tn_moss', whole(np.clip(s, 1.5, 7.6)))


def mist(im, p, bank, warm):
    """One flat bank of mist over im. It lies on its row, lifts and thins away, and gathers again on the grass."""
    x0, x1, row, deep, rise, strong, seed, late = bank
    for low, a in ((False, span(p, 2 + late, 22 + late)), (True, span(p, 17 + late, 30))):
        if low:
            up, force, deepen = 0.0, max(a, 0.45 * span(p, 9 + late, 16 + late)), 1.0      # a thin film stays low
            if force <= 0:
                continue
        else:
            up, force, deepen = rise * a ** 1.2, (1 - a) ** 0.8, 1 + 0.35 * a
            if p == 31 or a >= 1:
                continue
        y = row - up
        ends = ease((XX - x0) / 9 + 0.5) * ease((x1 - XX) / 9 + 0.5)
        lump = vn(XX + 0.5 * up, 0 * XX + seed, 8.5, seed) * 0.65 + 0.35 * vn(XX, 0 * XX, 3.7, seed + 1)
        tall = deep * deepen * (0.15 + 1.6 * lump) * ends
        over, under = (y - YY) / np.maximum(0.6, tall), (YY - y) / (1.3 + 1.1 * a * (not low))
        d = np.where(YY <= y, ease(1.35 - over), ease(1.2 - under)) * ends
        d = d * (1 - 0.35 * a * (not low) * vn(XX, 2.2 * YY, 5, seed + 2))
        alpha = np.round(np.clip(strong * force * d, 0, 0.92) * 8) / 8
        tone = whole(5.4 + 2.6 * ease(1.3 - np.abs(over - 0.75) * 1.6) * (YY <= y) + warm * (1.6 - XX / 50.0) - (0 if low else 4.0 * a), 2)
        c = colours('tn_cove_mist', tone)
        im[:] = im * (1 - alpha[..., None]) + c * alpha[..., None]


# ---- the oak, the cabin, the fence

def oak(T, crowns, trunks):
    """A dark spring oak: overlapping ragged tufts, each tuft lit on its upper left. crowns: (x, row, radius, lift)."""
    for x0, y0, x1, y1, w in trunks:
        for y in range(int(y0), int(y1) + 1):
            x = x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0)
            for i in range(w):
                T.dot(x + i, y, 'tn_timber', 2.4 if i == 0 else 0.9)
    for n, (x, y, r, up) in enumerate(crowns):
        a = np.arctan2(YY - y, XX - x)
        d = np.hypot(XX - x, (YY - y) * 1.25) / (r * (1 + 0.5 * (vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, 60 + n) - 0.5)))
        light = -0.65 * (XX - x) / r - 0.8 * (YY - y) / r
        s = 1.9 + up + 1.9 * light + 1.1 * (vn(XX, YY, 1.8, 81 + n) - 0.5)
        T.put(d <= 1, 'tn_moss', whole(np.clip(s, 0.3, 5.4)))


def cabin(T, P, lit):
    """The cabin, its chimney end to the left in the light and its long wall toward us. lit: 0..1, the sun on it."""
    x0, foot, G, L, wall, high = P['cabin']             # corner, ground row, gable width, length, wall and roof rows
    eave, top = foot - wall, foot - wall - high          # the first row of the roof's edge, and the ridge's row
    peak = x0 + (G - 1) / 2.0

    def logs(x, y, base):
        k = (foot - y) % 3                               # two rows of log, one of pale chinking
        return ('tn_cove_log', base + (0.9 if k == 1 else 0.0)) if k != 2 else ('tn_cove_shake', base + 1.6)
    for y in range(top, foot + 1):                       # the gable end
        half = (G - 1) / 2.0 if y > eave else (G - 1) / 2.0 * (y - top) / high
        for x in range(int(math.ceil(peak - half)), int(math.floor(peak + half)) + 1):
            if y > eave:
                T.dot(x, y, *logs(x, y, 4.6 + 1.5 * lit))
            else:
                T.dot(x, y, 'tn_cove_log', 4.2 + 1.5 * lit)
    for y in range(eave + 1, foot + 1):                  # the long wall, in half shade
        for x in range(x0 + G, x0 + G + L):
            T.dot(x, y, *logs(x, y, 2.7 + 0.7 * lit))
        T.dot(x0 + G, y, 'tn_cove_log', 3.4 if (foot - y) % 3 else 1.2)      # the corner's log ends
        T.dot(x0 + G + L - 1, y, 'tn_cove_log', 2.2 if (foot - y) % 3 else 0.8)
    for i in range(L + 1):                               # the shade under the eaves
        T.dot(x0 + G + i - 1, eave + 1, 'tn_cove_log', 0.8)
    dx, dw, dh = P['door']
    for y in range(foot - dh + 1, foot + 1):
        for x in range(dx, dx + dw):
            T.dot(x, y, 'tn_cove_log', 0.2 if x > dx else 1.2)
    wx, wy = P['window']
    for x in range(wx, wx + 3):
        for y in (wy, wy + 1):
            T.dot(x, y, 'tn_cove_log', 0.4)
    for y in range(top, eave + 1):                       # the roof: rows of shakes, each with its own ragged foot
        t = (y - top) / high
        a, b = peak + t * ((G - 1) / 2.0 + 1), peak + L + 0.5 + t * ((G - 1) / 2.0 + 1)
        for x in range(int(round(a)), int(round(b)) + 1):
            row = y - top
            s = 5.2 + 2.3 * lit + (0.8 if row == 0 else 0.0)
            s += 1.5 * (float(_hash(x // 2 + (row // 2) * 7, row // 2, 8)) - 0.5) - (1.1 if row % 2 else 0.0)
            T.dot(x, y, 'tn_cove_shake', whole(s))
        left = peak - t * ((G - 1) / 2.0 + 1)            # the near edge of the far slope
        T.dot(left, y, 'tn_cove_shake', 4.0 + 2.6 * lit)
    for x in range(x0, x0 + G + L + 5):                  # its shade on the grass, away from the sun
        T.dot(x, foot + 1, 'tn_moss', 2.6 if x > x0 + 3 else 4.0)
        if x >= x0 + G:
            T.dot(x + 1, foot + 2, 'tn_moss', 3.4)
    cw = P['chimney']                                    # a fieldstone chimney against the gable, wider at its foot
    cx = int(round(peak)) - cw // 2 - 1
    for y in range(top - 3, foot + 1):
        wide = 1 if y > foot - wall * 0.62 else 0
        for x in range(cx - wide, cx + cw + wide):
            u = (x - cx) / max(1, cw - 1)
            course = (y + (x // 2) % 2) // 2
            s = 6.2 - 2.6 * u + 1.4 * lit + 3.0 * (float(_hash(x // 2, course, 17)) - 0.5)
            T.dot(x, y, 'tn_cove_stone', whole(np.clip(s, 1.5, 9)))
    for x in range(cx, cx + cw):
        T.dot(x, top - 3, 'tn_cove_stone', 1.6)


def fence(T, panels, lit):
    """A split-rail zigzag: no posts, each panel of three rails leaning the other way from the last. panels: from far to
    near, (x, row, x, row, gap) for the top rail, gap between rails."""
    for n, (x0, y0, x1, y1, gap) in enumerate(panels):
        way = 1 if x1 > x0 else -1
        for j in (2, 1, 0):                              # each rail runs a pixel past its corners
            for i in range(-1, int(abs(x1 - x0)) + 1):
                t = i / abs(x1 - x0)
                y = round(y0 + (y1 - y0) * t) + j * gap - n % 2
                T.dot(x0 + way * i, y, 'tn_cove_shake', (4.6 if n % 2 else 7.0) - 0.6 * j + 1.2 * lit)
                if j == 2:
                    T.dot(x0 + way * i, y + 1, 'tn_moss', 2.4)


# ---- white-tailed deer: small, whole, seen from the side; drawn heading left

COAT = {'b': 4.0, 'B': 5.8, 'd': 2.9, 'l': 2.7, 'L': 3.6, 'e': 1.8, 'E': 7.2, 'k': 0.0, 'm': 8.4, 'w': 9.8, 't': 3.0}
DOE = {
    'stand': ['.e..e.......',
              '.eEee.......',
              '.bbbb.......',
              'mbkbb.......',
              'km.bb.......',
              '...mbBBBBBb.',
              '...bbbbbbbbt',
              '...bbbbbbbbt',
              '...dbbbbbbdw',
              '...l.L..lL..',
              '...l.L..l.L.',
              '...l.L..l.L.',
              '...l.L..l.L.'],
    'flick': ['.e..e.......',
              '.eEee.......',
              '.bbbb.......',
              'mbkbb......w',
              'km.bb.....ww',
              '...mbBBBBBw.',
              '...bbbbbbbb.',
              '...bbbbbbbb.',
              '...dbbbbbbd.',
              '...l.L..lL..',
              '...l.L..l.L.',
              '...l.L..l.L.',
              '...l.L..l.L.'],
    'walk1': ['.e..e.......',
              '.eEee.......',
              '.bbbb.......',
              'mbkbb.......',
              'km.bb.......',
              '...mbBBBBBb.',
              '...bbbbbbbbt',
              '...bbbbbbbbt',
              '...dbbbbbbdw',
              '...lL...lL..',
              '..l..L..L.l.',
              '..l..L.L..l.',
              '..l..L.L...l'],
    'walk2': ['.e..e.......',
              '.eEee.......',
              '.bbbb.......',
              'mbkbb.......',
              'km.bb.......',
              '...mbBBBBBb.',
              '...bbbbbbbbt',
              '...bbbbbbbbt',
              '...dbbbbbbdw',
              '...lL...lL..',
              '...lL...lL..',
              '...L.l..l.L.',
              '...L.l..l.L.'],
    'lower': ['.....BBBBBb.',
              'e..bbbbbbbbt',
              '.eebbbbbbbbt',
              '.bbbbbbbbbdw',
              'mbkb.L..lL..',
              'km.l.L..l.L.',
              '...l.L..l.L.',
              '...l.L..l.L.'],
    'graze': ['.....BBBBBb.',
              '...bbbbbbbbt',
              '..bbbbbbbbbt',
              'e.bbdbbbbbdw',
              '.ebb.L..lL..',
              '.bkb.L..l.L.',
              '.bbl.L..l.L.',
              'km.l.L..l.L.'],
    'turn': ['.e..e....',
             '.eEee....',
             '.bbbb....',
             'mbkbb....',
             'km.bb....',
             '...mbBBb.',
             '...bbbbbt',
             '...bbbbbt',
             '...dbbbdw',
             '...l.LlL.',
             '...l.Ll.L',
             '...l.Ll.L',
             '...l.Ll.L'],
}
FAWN = {
    'graze': ['...BBBB.',
              '..bbbbbt',
              'ebbbbbdw',
              '.bb.L.l.',
              '.bl.L.l.',
              'm.l.L.l.'],
    'stand': ['e.e.....',
              '.ebb....',
              'mkbb....',
              '..bbBBB.',
              '..bbbbbt',
              '..bbbbdw',
              '..l.L.l.',
              '..l.L.l.',
              '..l.L.l.'],
}


def walk(start, steps, way, right):
    return [('walk1' if i % 2 == 0 else 'walk2', start + way * (i + 1), right) for i in range(steps)]


# pose by pose: (drawing, columns from where it begins, heading right)
FIRST = ([('stand', 0, False)] * 5 + [('lower', 0, False)] + [('graze', 0, False)] * 17 + [('lower', 0, False)]
         + [('stand', 0, False)] * 8)
SECOND = ([('graze', 0, False)] * 5 + [('lower', 0, False), ('stand', 0, False)] + [('flick', 0, False)] * 2
          + walk(0, 4, -1, False) + [('stand', -4, False), ('lower', -4, False)] + [('graze', -4, False)] * 6
          + [('lower', -4, False), ('turn', -3, True)] + walk(-4, 4, 1, True) + [('turn', 1, False), ('lower', 0, False)]
          + [('graze', 0, False)] * 3)
THIRD = ['graze'] * 14 + ['stand'] * 6 + ['graze'] * 12


def deer(T, rows, x, foot, right, lit):
    w = max(len(r) for r in rows)
    for i in range(w - 4):                               # a soft shadow on the side away from the sun
        T.dot(x + i + 5, foot + 1, 'tn_moss', 3.2)
    T.sprite([r.ljust(w, '.') for r in rows], x, foot, {c: ('tn_cove_deer', s) for c, s in COAT.items()}, flip=right, light=0.5 * lit)


def herd(T, P, p, lit):
    (ax, ay), (bx, by), (cx, cy, cr) = P['deer']
    deer(T, FAWN[THIRD[p]], cx, cy, cr, lit)
    for (x, y), (pose, dx, right) in (((bx, by), SECOND[p]), ((ax, ay), FIRST[p])):
        deer(T, DOE[pose], x + dx, y, right, lit)


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 4.2), (10, 5.6), (20, 7.4), (30, 8.0)], warm=(9, 13, 20, 2.2), floor=33,
        ridges=[dict(line=[(0, 15), (12, 12), (24, 7), (34, 8.6), (46, 12), (56, 11), (64, 13)], foot=34, top=6.2, low=8.2),
                dict(line=[(0, 12), (8, 14), (20, 18.5), (32, 17), (44, 14), (54, 17), (64, 19)], foot=34, top=4.8, low=7.4, folds=0.35, seed=3),
                dict(line=[(0, 18), (10, 19), (22, 23), (34, 24), (48, 21), (64, 17)], foot=34, top=3.2, low=6.0, folds=0.6, seed=7),
                dict(line=[(0, 25), (14, 27), (30, 29), (44, 28), (64, 25)], foot=34, top=1.5, low=2.8, folds=0.6, rough=1.0, seed=12)],
        patches=[(16, 41, 30, 4, 0.9), (20, 55, 26, 7, 1.2), (58, 50, 12, 3, -1.8), (40, 62, 30, 4, -1.2)],
        sunlit=(4, 74),
        behind=[(-8, 72, 34, 5.6, 11, 0.95, 5, 0)],
        over=[(-8, 27, 39.4, 3.6, 7, 0.85, 9, 2)],
        cabin=(29, 46, 11, 18, 9, 8), door=(45, 4, 7), window=(52, 40), chimney=4,
        oak=[(57, 18, 7, 0.0), (50, 20, 6, 0.2), (63, 21, 7, -0.3), (65, 13, 5, 0.2), (54, 25, 6, -0.3), (60, 28, 6, -0.6), (53, 14, 5, 0.6), (59, 12, 4.6, 0.5)],
        trunks=[(60, 28, 61, 45, 3)],
        fence=[(66, 49, 57, 52, 3), (57, 52, 47, 51, 3), (47, 51, 36, 55, 3)],
        deer=[(2, 58), (19, 61), (16, 45, True)]),
    False: dict(
        sky=[(0, 3.6), (10, 4.6), (24, 6.6), (36, 8.0)], warm=(6, 27, 20, 1.6), floor=40,
        ridges=[dict(line=[(0, 24), (12, 24), (24, 27), (36, 28), (48, 26), (56, 21), (64, 18)], foot=41, top=6.4, low=8.2),
                dict(line=[(0, 21), (8, 25), (20, 30), (32, 30.4), (44, 28.6), (54, 28), (64, 25)], foot=41, top=4.8, low=7.4, folds=0.35, seed=3),
                dict(line=[(0, 29), (10, 30), (22, 33), (34, 34), (48, 32), (64, 29)], foot=41, top=3.2, low=6.0, folds=0.6, seed=7),
                dict(line=[(0, 33), (14, 35), (30, 36.4), (44, 36), (64, 34)], foot=41, top=1.5, low=2.8, folds=0.6, rough=1.0, seed=12)],
        patches=[(16, 46, 30, 3, 0.9), (20, 57, 26, 6, 1.2), (58, 54, 12, 3, -1.8), (40, 63, 30, 3, -1.2)],
        sunlit=(4, 74),
        behind=[(-8, 72, 41, 4.6, 6, 0.95, 5, 0)],
        over=[(-8, 28, 45, 2.8, 5, 0.8, 9, 2)],
        cabin=(33, 51, 9, 15, 6, 6), door=(47, 3, 5), window=(52, 47), chimney=3,
        oak=[(60, 29, 6, 0.0), (55, 32, 5, 0.2), (63, 34, 5, -0.3), (58, 37, 5, -0.4)],
        trunks=[(61, 36, 62, 50, 2)],
        fence=[(66, 53, 58, 55, 3), (58, 55, 48, 54, 3), (48, 54, 37, 57, 3)],
        deer=[(2, 60), (19, 62), (9, 47, True)]),
}

_STILL = {}


def still(art):
    """The parts that never move, as layers: mountains and sky, meadow, oak."""
    if art not in _STILL:
        P = PLAN[art]
        B, G, O = Tones(), Tones(), Tones()
        sky(B, P['sky'], P['warm'])
        for r in P['ridges']:
            ridge(B, **r)
        meadow(G, P)
        oak(O, P['oak'], P['trunks'])
        _STILL[art] = B, G, O
    return _STILL[art]


def frame_at(p, art):
    P, lit = PLAN[art], sun(p)
    B, G, O = still(art)
    im = np.zeros((N, N, 3))
    B.lay(im)
    G.lay(im, creep(p, P))
    for bank in P['behind'] + P['over']:
        mist(im, p, bank, lit)
    O.lay(im, 0.8 * lit * ease((40 - YY) / 14))
    C = Tones()
    cabin(C, P, lit)
    fence(C, P['fence'], lit)
    herd(C, P, p, lit)
    C.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'valley')


if __name__ == '__main__':
    assert len(FIRST) == len(SECOND) == len(THIRD) == BEATS, (len(FIRST), len(SECOND), len(THIRD))
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
