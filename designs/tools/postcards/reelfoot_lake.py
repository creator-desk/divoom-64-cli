"""reelfoot-lake: Reelfoot Lake, in the Tennessee series.

The picture. Sunrise on Reelfoot Lake, wide and still. The sun has just cleared the low woods on the far shore and lays
a broken gold path on the water between teal sides. All over the lake stand the dark stumps and knees of old bald
cypresses, knobbly and leaning, no two of a size, each seated in a ripple over its own broken reflection; moss and young
grass grow on the largest. One bare broken snag stands tall on the right, and a bald eagle lifts off it. A flat,
square-ended wooden fishing boat drifts among the stumps with one small angler in it.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the eagle has just left the snag, its wings up. It drops and
flies low across the lake with its reflection under it, and out past the left edge; a faint ripple rocks the boat. It
comes back round, flares and lands on the snag, turns to face the lake, sits, leans forward, and is off again.

How it is drawn. `stump` builds each stump, knee and the snag from a hand-placed outline with ridges and hollows that
run down to the toes, lit on the side toward the sun; `mirrored` turns it over in the water. The eagle is a set of
hand-drawn poses (`EAGLE`), placed pose by pose (`FLIGHT`).

The face. The same lake lower down, with plain pale sky behind the text and the snag in the right-hand column. Here the
eagle rests on the sawn stump in front of the snag, where it has room to land and rise: it comes down to it with its
wings open and its feet forward, stands, folds its wings, turns, crouches and is up with one stroke, so that frame 0
finds it just off the stump. The angler looks round at it with a small smile while it lands, rests and leaves, sitting
still with both hands at the rod, and by frame 0 watches the float again. The eagle keeps 2 px clear of the rod. It stays below row 28, and nothing at x 10-54 above that row changes.

The text pair, the tn_* ramps and the small helpers (Tones, curve, beat, vn, ease, whole, colours) are the series' own,
from its opener, Trillium Creek.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'reelfoot-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Reelfoot Lake", "category": "nature",
        "description": "A bald eagle lifts from a snag at sunrise and flies low over Reelfoot Lake, past dark cypress "
                       "stumps and a flat fishing boat on gold water. #tennessee #eagle #pixelart"}
# the series' day pair, dark on pale: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # mountain and forest layers: near blue-green (0-2), middle (3-5), far soft green (6-8), sunlit haze (9-10)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    # white petals, paint, feathers: blue-violet shade (0-3), lilac (4-5), soft white (6-8), cream (9-10)
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    # old timber, bark, wooden rooms, horses: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # this design's own. The sunrise sky from the top down: soft green (0-3), green-gold (4-6), gold to peach (7-10)
    'tn_reelfoot_sky': pk.make_ramp(['#6CACA6', '#98C6AA', '#C8DCAA', '#E9E2A8', '#FCD79C', '#FFC08E']),
    # the lake: deep teal (0-2), teal (3-4), silver-green (5-6), the sun's gold (7-8), its glare (9-10)
    'tn_reelfoot_water': pk.make_ramp(['#103E54', '#246E7C', '#58A69E', '#A8CFA0', '#F8D886', '#FFF3C4']),
    # old cypress wood against the sun: plum-black (0-2), umber (3-5), low sun on it (6-8), its gold edge (9-10)
    'tn_reelfoot_bark': pk.make_ramp(['#241A34', '#433040', '#6C4A48', '#A06E50', '#DDA468', '#FFDC98']),
    # the same wood upside down in the water: deep blue-green (0-3), dull violet-brown (4-7), amber (8-10)
    'tn_reelfoot_mirror': pk.make_ramp(['#15344A', '#2A4454', '#4C5A60', '#86806A', '#C8AC78']),
    # moss and young grass on the stumps
    'tn_reelfoot_moss': pk.make_ramp(['#12383A', '#245E44', '#4C8A3C', '#96B440', '#E2DC70']),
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


def curve2(pts, y):
    """A column for every row, through (column, row) points."""
    return curve([(b, a) for a, b in pts], y)


# ---- air and water

def sky(P):
    """The sunrise sky: soft green high up, green-gold, then peach, with a cream sun and its glow low over the woods."""
    im = colours('tn_reelfoot_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 2))
    x, y, r = P['sun']
    d = np.hypot(XX - x, (YY - y) * 1.15)
    g = whole(0.8 * np.exp(-(d / (3.4 * r)) ** 2), 8)[..., None]
    im = im * (1 - g) + arr('#FFEBB0') * g
    for x0, x1, row, up in P['wisps']:                                 # thin level wisps lit peach from below
        on = (YY == row) & (XX >= x0) & (XX <= x1)
        im[on] = colours('tn_reelfoot_sky', np.clip(np.interp(row, [q for q, _ in P['sky']], [v for _, v in P['sky']]) + up, 0, 10)
                         + 0 * XX)[on]
    im[np.hypot(XX - x, YY - y) <= r] = arr('#FFFBE2')
    return im


def woods(im, P):
    """The far shore: two low soft lines of woods with rounded crowns, sunk in gold haze near the sun."""
    for line, step, seed in P['woods']:
        top = np.round(P['shore'] - curve(line, XX) - 0.9 * np.abs(np.sin(XX / 2.7 + 2.2 * vn(XX, 0 * XX, 6, seed))))
        near = 2.6 * np.exp(-((XX - P['sun'][0]) / 12) ** 2)
        s = step + near - 0.25 * (YY - top)
        on = (YY >= top) & (YY < P['shore'])
        im[on] = colours('tn_haze', whole(np.clip(s, 0, 9.4), 1))[on]


def lake(P, p):
    """The still water as steps of tn_reelfoot_water: silver-green far off to teal near us, and the sun's broken gold path
    down it in level bars, over which a slow brightness slides toward the viewer."""
    shore = P['shore']
    d = np.clip((YY - shore) / (63.0 - shore), 0, 1)
    s = np.interp(d, [0, 0.12, 0.40, 0.75, 1], [6.4, 5.2, 4.0, 3.0, 2.2])
    band = np.floor((YY - shore) / 2)
    # long level strokes of paler and deeper water
    s = s + 1.5 * (vn(XX / (5 + 9 * d) + 31 * band, 0 * XX + band, 1.0, 7) - 0.5)
    # the sun's path: the odd rows carry broken bars, the even ones are darker and narrower
    cx = P['sun'][0] + P['lean'] * (YY - shore)
    half = P['path'][0] + (P['path'][1] - P['path'][0]) * d ** 0.8
    wander = 2.4 * (vn(0 * XX + 3.0 * band, band, 1.0, 11) - 0.5) * (0.3 + d)
    odd = (YY - shore).astype(int) % 2
    reach = half * np.where(odd == 0, 1.0, 0.62) * (0.65 + 0.7 * vn(0 * XX + 7.7 * YY, YY, 1.0, 12))
    u = np.abs(XX - cx - wander) / reach
    gap = vn(XX / (2.2 + 2.5 * d) + 17 * YY, 0 * XX + YY, 1.0, 13)
    gold = np.where(u < 0.55, 1.0, np.where(u < 1.0, 0.62, np.where((u < 1.75) & (gap > 0.60), 0.45, 0)))
    gold = np.where((gap < 0.24) & (d > 0.12), gold * 0.45, gold)
    glide = 0.5 + 0.5 * np.sin(2 * math.pi * (2 * p / BEATS - band / 7.0))
    top = np.where(odd == 0, 8.4, 6.8) - 0.9 * d + 0.9 * glide
    return whole(np.clip(s + (top - s) * gold, 0.6, 9.8), 2)


# ---- stumps, knees and the snag

def stump(T, W, sun):
    """One stump, knee or snag. W: left and right, its outline as (x, row) points from the top down; top, the broken top as
    (x, row) points; foot, the waterline; ribs, (x at the top, x at the foot) of each dark hollow. The side toward the
    sun (column `sun`) has a gold edge, the crests between the hollows catch a little light, and the far side is dark."""
    xl = np.round(curve2(W['left'], YY))
    xr = np.round(curve2(W['right'], YY))
    top = np.round(np.interp(XX, [a for a, _ in W['top']], [b for _, b in W['top']]))
    foot = W['foot']
    w = np.maximum(1, xr - xl)
    u = (XX - xl) / w
    toe = np.round(w / 11.0 * np.abs(2 * u - 1) ** 2 + 0.55 * np.abs(np.sin(2.1 * XX + foot)))
    on = (XX >= xl) & (XX <= xr) & (YY >= top) & (YY <= foot - np.where(w > 6, toe, 0))
    t = u if sun > W['left'][-1][0] + 0.5 * w[foot, 0] else 1 - u                # 1 on the sunlit side
    f = np.clip((YY - W['left'][0][1]) / max(1, foot - W['left'][0][1]), 0, 1)
    s = 1.2 + 2.9 * ease((t - 0.15) / 0.85) + W.get('light', 0)
    s = s + 1.5 * (vn(XX * 1.3, YY * 0.5, 1.5, foot + 3) - 0.5)
    for a, b in W.get('ribs', ()):
        x = a + (b - a) * f ** 1.6
        s = np.where(np.abs(XX - x) <= 0.5, s - 1.8, s)
        s = np.where(np.abs(XX - x - (1 if sun < W['left'][-1][0] else -1)) <= 0.5, s + 1.4, s)
    pad = np.pad(on, 1)
    side = pad[1:-1, 2:] if sun > W['left'][-1][0] + 0.5 * w[foot, 0] else pad[1:-1, :-2]
    s = np.where(on & ~side, 6.6 + W.get('light', 0) + 1.6 * (vn(XX, YY, 1.7, 5) - 0.3), s)
    s = np.where(on & ~pad[:-2, 1:-1] & (t > 0.35), 6.2 + 1.6 * t, s)          # the broken top catches it too
    s = np.where(YY == foot - np.where(w > 6, toe, 0), np.minimum(s, 1.4), s)
    T.put(on, 'tn_reelfoot_bark', whole(np.clip(s, 0.4, 9)))
    if 'grass' in W:
        T.sprite(SMALL[W['grass'][0]], *W['grass'][1:], TUFT)
    if 'cut' in W:                                                    # the sawn or broken face, seen from a little above
        cx, cy, rx, ry, tilt = W['cut']
        r = np.hypot((XX - cx) / rx, (YY - cy - tilt * (XX - cx)) / ry)
        T.put(r <= 1.0, 'tn_reelfoot_bark', whole(np.where(r > 0.80, 8.6, np.where(r > 0.36, 7.2, 5.2))
                                                  + 0.9 * (vn(XX, YY * 2, 1.6, foot + 1) - 0.5)))
    if 'moss' in W:
        a, b, deep = W['moss']
        d = YY - top - np.round(deep * vn(XX, 0 * XX, 1.6, foot))
        T.put(on & (XX >= a) & (XX <= b) & (d <= 0), 'tn_reelfoot_moss', whole(4.6 + 2.4 * t - 1.1 * (YY - top)))


SMALL = {                                                              # small knees and stubs, lit on the left
    'knee': ['..a..', '.abc.', '.abd.', 'abcdd', 'abdcd'],
    'nub': ['.ab', 'abc', 'bcd'],
    'stub': ['.a..b.', '.abac.', 'abccdd', 'bcdcdd'],
    'pair': ['..a....', '.abc...', '.acd.a.', '.abdabd', 'abcdbcd', 'bcddcdd'],
    'tall': ['.a....', '.ab.b.', '.abcbd', '.abcbd', '.abcd.', '.abcd.', 'abcdcd', 'abdcdd'],
    'big': ['..a.....', '..ab....', '.abcd...', '.abcd...', '.abdcd..', '.abdcd..', 'abcdcd..', 'abcdccd.', 'abdccdcd'],
    'sprig': ['.g..', '.G.g', 'gGgG', 'kgGk'],
    'tuft': ['..g...G.', 'g.g.gG.g', 'gGgGgGgg', 'kgGggGgk', 'kkgkgkkk'],
}
WOOD = {'a': 6.8, 'b': 3.9, 'c': 2.6, 'd': 1.0, 'k': 1.0}
TUFT = {'G': ('tn_reelfoot_moss', 7.4), 'g': ('tn_reelfoot_moss', 5.0), 'k': ('tn_reelfoot_bark', 1.4)}


def mirrored(im, T, foot, p, depth, seed, strength=0.86):
    """The thing over in the water below row `foot`: pairs of rows slip sideways a pixel, gaps of water open between them
    and it fades with depth."""
    on = T.step >= 0
    low = np.where(on.any(0), N - 1 - np.argmax(on[::-1], 0), -9)
    pair = np.floor((YY - foot) / 2)
    ph = _hash(pair, 0 * pair, seed)
    slip = np.round(1.3 * np.sin(2 * math.pi * (p / BEATS + ph))) * (_hash(pair, 1 + 0 * pair, seed) < 0.5) \
        + np.round(1.6 * (_hash(pair, 2 + 0 * pair, seed) - 0.5)) * (pair > 0)
    col = np.clip((XX + slip).astype(int), 0, N - 1)
    turn = np.where(low[col] >= 0, np.maximum(low[col], foot - 2), -99)
    j = YY - turn - 1
    src = np.clip(np.round(turn - j * 1.15).astype(int), 0, N - 1)
    ok = (YY > foot - 2) & (j >= 0) & (turn >= 0) & (T.step[src, col] >= 0) & (turn - j * 1.15 >= 0) & (j < depth)
    ok &= ~on
    fade = np.clip(1.15 - j / depth, 0, 1)
    hole = ((YY - foot).astype(int) % 4 == 3) & (vn(XX / 2.0, YY, 1.0, seed + 5) > 0.34)
    a = whole(strength * fade * np.where(hole, 0.35, 1), 6)[..., None]
    c = colours('tn_reelfoot_mirror', whole(0.8 + 0.62 * T.step[src, col], 1))
    im[ok] = (im * (1 - a) + c * a)[ok]


def ripple(im, base, x0, x1, row, far=3):
    """A short broken light ripple just off each side of a foot, and a dark line under it."""
    for x, dy, up in ((x0 - 1, 0, 2.0), (x0 - 2, 0, 1.6), (x0 - 3, 1, 1.0), (x1 + 1, 0, 2.0), (x1 + 2, 1, 1.6),
                      (x1 + 3, 1, 1.0), (x1 + 4, 1, 0.7))[:7 if far > 2 else 0]:
        y = row + dy
        if 0 <= x < N and 0 <= y < N:
            im[y, int(x)] = colours('tn_reelfoot_water', np.array([min(9.0, base[y, int(x)] + up)]))[0]


# ---- the boat and its angler

BOAT = {
    'big': ['......................',
            'h..................hhh',
            'GHHHHHHHHHHHHHHHHHHHHG',
            'gmmmmmmmmmmmmmmmmmmmmg',
            '.gmmdmmmmmmmdmmmmmmdg.',
            '..kkkkkkkkkkkkkkkkkk..'],
}
BOAT_INK = {'h': ('tn_timber', 8.4), 'H': ('tn_timber', 8.6), 'G': ('tn_timber', 9.2), 'g': ('tn_timber', 4.6),
            'm': ('tn_timber', 5.6), 'd': ('tn_timber', 4.0), 'k': ('tn_timber', 0.8)}
MAN = ['..ccc..',
       '.bcccc.',
       '..saa..',
       '...sa..',
       '..vvvv.',
       'ssvvvvb',
       '..vvvvb',
       '.nnnnn.']
# On the face the angler lifts the head and turns it to the eagle on the stump: half way, then all the way, with an eye (e)
# and a small closed smile; the body, the hands and the rod stay as they are. LOOKS: the poses.
HEADS = {
    'half': ['..ccc..',
             '.bccccb',
             '..sesa.',
             '..sssa.',
             '..smsa.'],
    'bird': ['..ccc..',
             '..ccccb',
             '..ases.',
             '..amsss',
             '..asms.'],
}
LOOKS = {22: 'half', 23: 'half', **{p: 'bird' for p in range(24, 31)}, 31: 'half'}
MAN_INK = {'c': '#2E5C8C', 'b': '#1E3A66', 's': '#E8A878', 'a': '#8A4A34', 'v': '#F0702C', 'n': '#2A3A5C', 'e': '#1E1626', 'm': '#9C5E48'}


def boat(im, base, P, p):
    """The flat boat, its angler and rod at pose p; it drops a row while the eagle's ripple passes under it."""
    x0, foot = P['boat']
    dip = 1 if p in ROCK[P['boat'][1] < 52] else 0
    rows = BOAT['big']
    T = Tones()
    T.sprite(rows, x0, foot + dip, BOAT_INK)
    mirrored(im, T, foot + dip, p, 6, 41, 0.8)
    ripple(im, base, x0 + 1, x0 + len(rows[0]) - 2, foot + dip + 1)
    for x, y, when in ((-5, 1, (9, 12)), (-4, 3, (10, 14)), (-8, 2, (11, 15)), (-7, 4, (12, 16))):     # the ripple, going out
        if when[0] <= p < when[1]:
            for q in (x0 + x, x0 + x + 1, x0 + x + 2, x0 + 19 - x, x0 + 20 - x, x0 + 21 - x):
                if 0 <= q < N and foot + y < N:
                    im[foot + y, q] = colours('tn_reelfoot_water', np.array([min(9.0, base[foot + y, q] + 1.4)]))[0]
    T.lay(im)
    mx, my = x0 + P['man'], foot + dip - 4
    man = HEADS[LOOKS[p]] + MAN[4:] if P.get('watch') and p in LOOKS else MAN
    for j, row in enumerate(man):
        for i, ch in enumerate(row):
            if ch in MAN_INK:
                im[my - len(man) + 1 + j, mx + i] = arr(MAN_INK[ch])
    hx, hy = mx - 1, my - 3                                           # the rod leaves his hands up and out
    for i in range(P['rod']):
        x, y = hx - i, int(round(hy - 0.5 * i))
        im[y, x] = arr('#4A2C38')
    tip = (hx - P['rod'] + 1, int(round(hy - 0.5 * (P['rod'] - 1))))
    for y in range(tip[1] + 1, foot + 3):
        if (y - tip[1]) % 2 == 1:                                     # a broken line, so it makes no cross on the gold bars
            im[y, tip[0] - 1] = im[y, tip[0] - 1] * 0.72 + arr('#F8F6E4') * 0.28


# ---- the eagle

INK = {'b': '#33202E', 'm': '#54363A', 'l': '#80543E', 'W': '#FFFFF6', 'w': '#C2D2DE', 'y': '#FFB81E', 'e': '#1E1626', 'f': '#D8A878'}
EAGLE = {                                                              # all face left
    'up': ['...........b..b...',
           '.m..m.....bb.bb.b.',
           '.mm.mm...bbbbbbb..',
           '..mmmm...bbbbbb...',
           '..mmmmm.bbbbbbl...',
           '...mmmm.bbbbbl....',
           '....mmmbbbbbl.....',
           '.WWWmmmbbbbb......',
           'WWeWWbbbbbbbl.....',
           'yyWWWbbbbbbbbb....',
           'y..wbbbbbbbbbbWW..',
           '.....lbbbbbbbWWWW.',
           '.......yylbb.wWWWW',
           '........yy....wwWw'],
    'mid': ['............mm.mm.',
            '..........mmmmmm..',
            '........mmmmmmm...',
            '.WWW...mmmmmm.....',
            'WWeWWbbmmmmb......',
            'yyWWWbbbbbbbbbWWW.',
            'y..wbbbbbbbbbbWWWW',
            '....bbbbbbbbbb.wWw',
            '....lbbbbbbbbb....',
            '.....lbbbbbbbbbb..',
            '.......lbbbbbbbbb.',
            '.........llbbb.bbb',
            '............bb..b.'],
    'down': ['.......mmmmm......',
             '.WWW..mmmmmmm.....',
             'WWeWWbbmmmmmb.....',
             'yyWWWbbbbbbbbbWWW.',
             'y..wbbbbbbbbbbWWWW',
             '....bbbbbbbbb..wWw',
             '...lbbbbbbb.......',
             '..lbbbbbbb........',
             '..lbbbbbb.........',
             '.lbbbbbb..........',
             '.lbbbbb...........',
             '.bb.bb............',
             '.b..b.............'],
    'flare': ['..........b..b...',
              '..m......bb.bb.b.',
              '.mmm....bbbbbbb..',
              '.mmmm...bbbbbb...',
              '..mmmm.bbbbbbl...',
              '..WWWmmbbbbbl....',
              '.WeWWmbbbbbb.....',
              '.yyWWbbbbbb......',
              '.y.wbbbbbbbb.....',
              '...lbbbbbbbb.....',
              '....lbbbbbbWW....',
              '..yyy.bbbWWWWW...',
              '.yy.yy..wWWWWw...',
              '..........www....'],
    'sit': ['..WWW...',
            '.WeWWW..',
            'yyWWWW..',
            'y.wWWbb.',
            '..bbbbb.',
            '..bbbbbb',
            '..lbbbbb',
            '..lbbbbb',
            '...lbbbb',
            '...lbbbb',
            '....yybb',
            '....yyWW',
            '......WW',
            '......wW'],
    'lean': ['..............mm.',
             '...........mmmmm.',
             '.WWW....mmbbbbbb.',
             'WWeWW.bbbbbbbbb..',
             'yyWWWbbbbbbbbb...',
             'y..wbbbbbbbbbW...',
             '....lbbbbbbbWWW..',
             '.....lbbbb.wWWWw.',
             '......yy....www..'],
    # the stump on the face: feet just down, wings still open; wings half folded; at rest; ready to spring
    'touch': ['..........b.b....',
              '.m.......bb.bb...',
              '.mm.....bbbbbb...',
              '..mm...bbbbbl....',
              '..WWWmbbbbbl.....',
              '.WeWWmbbbbb......',
              'yyWWWbbbbbb......',
              'y.wWbbbbbb.......',
              '...lbbbbbbb......',
              '...lbbbbbbb......',
              '....lbbbbbWW.....',
              '....yylbbWWWw....',
              '....yy..wWWw.....'],
    'fold': ['..WWW......',
             '.WeWWW..bb.',
             'yyWWWWbbbbb',
             'y.wWWbbbbbb',
             '..bbbbbbbl.',
             '..bbbbbbl..',
             '..bbbbbb...',
             '..lbbbbb...',
             '...lbbbb...',
             '...lbbbb...',
             '....yybbW..',
             '....yyWWw..'],
    'perch': ['..WWW...',
              '.WeWWW..',
              'yyWWWW..',
              'y.wWWbb.',
              '..bbbbb.',
              '..bbbbbb',
              '..lbbbbb',
              '..lbbbbb',
              '...lbbbb',
              '...lbbbb',
              '....yybW',
              '....yyWw'],
    'crouch': ['.........bb..',
               '.WWW...bbbbb.',
               'WWeWWbbbbbbbb',
               'yyWWWbbbbbbb.',
               'y..wbbbbbbb..',
               '...lbbbbbbWW.',
               '....lbbbbbWWW',
               '.....yy..wWw.',
               '.....yy......'],
}


def lay_eagle(im, name, x0, y0, right, trunk=None):
    """The eagle in a pose. Where a wing ends on the dark `trunk` (a mask), its last feathers there are light (f)."""
    rows = EAGLE[name]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if right else row):
            x, y = x0 + i, y0 + j
            if ch in INK and 0 <= x < N and 0 <= y < N:
                ends = not (row[::-1] if right else row)[i + 1:i + 2].strip('.')
                edge = trunk is not None and ch in 'bml' and ends and x + 1 < N and trunk[y, x + 1]
                im[y, x] = arr(INK['f' if edge else ch])


def lay_shadow(im, name, x0, row, right):
    """Its reflection: the pose upside down and a third of its height, in a few broken level strokes."""
    rows = EAGLE[name][::-1]
    for j in range(4):
        cells = [rows[q] for q in range(3 * j, min(len(rows), 3 * j + 3))]
        for i in range(len(rows[0])):
            chs = [(r[::-1] if right else r)[i] for r in cells]
            ink = [c for c in chs if c != '.']
            x, y = x0 + i + (j % 2), row + j
            if ink and 2 * len(ink) >= len(chs) and 0 <= x < N and 0 <= y < N:
                pale = sum(c in 'Ww' for c in ink) * 2 > len(ink)
                c = arr('#E8ECD8') if pale else arr('#2C5464')
                im[y, x] = im[y, x] * 0.52 + c * 0.48


# the eagle by pose: (which, left column, top row, facing right, first row of its reflection); None: beyond the edge
def flight(art):
    F = {}
    if art:
        way = [('up', 27, 0), ('up', 27, 0), ('mid', 24, 4), ('down', 22, 10), ('up', 17, 14), ('mid', 13, 18), ('down', 9, 20),
               ('up', 4, 20), ('mid', 0, 20), ('down', -5, 20)]
        back = [('mid', -8, 21), ('down', -3, 21), ('up', 2, 19), ('mid', 7, 18), ('down', 11, 18), ('up', 16, 14),
                ('mid', 22, 10), ('flare', 27, 5), ('flare', 31, 1)]
        perch, surf = (42, 1), 36
    else:
        way = [('up', 37, 29), ('up', 37, 29), ('mid', 33, 30), ('down', 29, 31), ('up', 24, 30), ('mid', 19, 31), ('down', 14, 31),
               ('up', 9, 31), ('mid', 4, 31), ('down', 0, 32), ('up', -4, 29)]
        back = [('down', -6, 30), ('up', -1, 29), ('mid', 5, 30), ('down', 9, 31), ('up', 15, 30), ('mid', 21, 30),
                ('down', 27, 31), ('up', 33, 29)]
        surf = 46
        # down to the stump, at rest on it, and off again: the feet stay on two columns of the wood while it stands
        rest = {21: ('flare', 35, 35, True), 22: ('flare', 38, 39, True), 23: ('touch', 40, 43, True), 24: ('fold', 46, 44, True),
                25: ('perch', 49, 44, True), 26: ('perch', 49, 44, True), 27: ('perch', 47, 44, False),
                28: ('perch', 47, 44, False), 29: ('crouch', 46, 47, False), 30: ('up', 42, 38, False), 31: ('down', 40, 39, False)}
    for i, (n, x, y) in enumerate(way):
        F[i] = n, x, y, False
    first = 13
    for i, (n, x, y) in enumerate(back):
        F[first + i] = n, x, y, True
    if art:
        rest = {p: ('sit', perch[0] + 2 * (p < 24), perch[1], p < 24) for p in range(first + len(back), 30)}
        rest.update({p: ('lean', perch[0] - 4, perch[1] + 4, False) for p in (30, 31)})
    F.update(rest)
    out = {}
    for p, (n, x, y, r) in F.items():
        low = y + len(EAGLE[n])
        out[p] = n, x, y, r, (surf + max(1, (surf - low) // 3) if p not in rest and n != 'flare' and low > surf - 14 else None)
    return out


ROCK = {True: (10, 11, 12), False: (10, 11)}                                        # poses at which the ripple lowers the boat a row

ON_STUMP = range(21, 32)                                              # poses at which the face's eagle is in front of the stump and the knee

PLAN = {
    True: dict(
        sky=[(0, 1.4), (6, 2.8), (12, 4.8), (18, 7.8), (23, 10)], sun=(15.5, 21.5, 4.7), shore=26, path=(3.5, 13), lean=0.10,
        wisps=[(0, 13, 6, 3.4), (5, 21, 7, 4.2), (0, 7, 11, 3.0), (53, 63, 5, 3.4), (57, 63, 6, 4.2), (27, 38, 18, 1.8), (55, 63, 19, 1.8)],
        woods=[([(0, 4.4), (12, 4.0), (26, 4.0), (44, 4.8), (64, 5.4)], 5.6, 1),
               ([(0, 2.6), (12, 2.2), (24, 2.0), (40, 2.4), (52, 3.0), (64, 3.8)], 2.8, 2)],
        boat=(12, 49), man=12, rod=13, over=46,
        small=[('nub', 33, 30, 1.2), ('stub', 1, 33, 0.9), ('knee', 37, 37, 0.7), ('pair', 56, 35, 0.6), ('nub', 24, 35, 0.9),
               ('tall', 1, 45, 0.3), ('knee', 31, 59, 0), ('big', 37, 61, 0)],
        wood=[
            # the snag
            dict(left=[(45, 13), (46, 20), (46, 30), (44, 38), (41, 43)], right=[(48, 13), (50, 20), (51, 31), (53, 39), (57, 43)],
                 top=[(44, 16), (45, 14.6), (46, 15), (47, 12.6), (48, 13), (51, 18)], foot=43,
                 ribs=[(47, 45), (49, 50)], limbs=[[(50, 23, 2), (54, 19, 2), (56, 14, 1)], [(46, 31, 2), (43, 29, 1), (42, 28, 1)]]),
            dict(left=[(2, 52), (1, 56), (-3, 61)], right=[(9, 52), (9, 56), (14, 61)], top=[(0, 52), (2, 49), (3, 51), (12, 51)],
                 foot=61, ribs=[(4, 3), (6, 8)], cut=(5.6, 52, 3.7, 1.5, 0.08)),
            # the great stump
            dict(left=[(49, 48), (49, 53), (47, 58), (42, 63)], right=[(62, 48), (62, 53), (64, 58), (70, 63)],
                 top=[(48, 48), (50, 46), (56, 46), (64, 47)], foot=63,
                 ribs=[(52, 48), (55, 53), (59, 60)], cut=(55.4, 48.4, 6.4, 2.3, 0.05), grass=('tuft', 56, 47)),
        ]),
    False: dict(
        sky=[(0, 1.0), (10, 2.2), (20, 4.0), (27, 6.8), (33, 10)], sun=(11.5, 31.5, 4.7), shore=36, path=(3, 11), lean=0.12,
        wisps=[(25, 41, 28, 2.4), (30, 46, 29, 2.8)],
        woods=[([(0, 4.2), (12, 3.8), (26, 3.8), (44, 4.4), (64, 5.0)], 5.6, 1),
               ([(0, 2.6), (12, 2.0), (24, 1.8), (40, 2.2), (52, 2.8), (64, 3.4)], 2.8, 2)],
        boat=(11, 58), man=12, rod=13, over=51, stump=63, watch=True,
        small=[('nub', 27, 41, 1.2), ('stub', 1, 42, 0.9), ('nub', 1, 51, 0.4), ('tall', 42, 52, 0.2), ('big', 35, 63, 0),
               ('nub', 4, 61, 0)],
        wood=[
            # the snag
            dict(left=[(57, 28), (57, 35), (56, 43), (52, 49)], right=[(60, 28), (61, 35), (63, 43), (67, 49)],
                 top=[(56, 31), (57, 29), (58, 29.4), (59, 27), (60, 28), (62, 32)], foot=49,
                 ribs=[(58, 57), (60, 61)], limbs=[[(61, 34, 2), (64, 29, 2)], [(57, 40, 2), (55, 38, 1), (54, 37, 1)]]),
            dict(left=[(47, 55), (47, 58), (44, 63)], right=[(56, 55), (57, 59), (61, 63)],
                 top=[(45, 55), (48, 53), (57, 53)], foot=63,
                 ribs=[(49, 48), (53, 54)], cut=(51.2, 55, 4.8, 1.7, 0.05), grass=('sprig', 54, 53)),
        ]),
}


def limb(T, pts):
    """A short broken limb: (x, row, thickness) points, lit on top."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            f = i / n
            x, y, k = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, int(round(w0 + (w1 - w0) * f))
            for j in range(max(1, k)):
                T.dot(x, round(y) + j, 'tn_reelfoot_bark', 4.4 - 2.2 * j)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        woods(im, P)
        things = []
        for W in P['wood']:
            T = Tones()
            for pts in W.get('limbs', ()):
                limb(T, pts)
            stump(T, W, P['sun'][0])
            things.append((W['foot'], W['foot'] - W['left'][0][1], W['left'][-1][0], W['right'][-1][0], T))
        for name, x, foot, light in P['small']:
            T = Tones()
            rows, flip = SMALL[name], x + 2 < P['sun'][0]
            T.sprite(rows, x, foot, {c: ('tn_reelfoot_bark', v + light) for c, v in WOOD.items()}, flip=flip)
            things.append((foot, len(rows), x, x + len(rows[0]) - 1, T))
        things.sort(key=lambda q: q[0])
        _STILL[art] = im, things
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, things = still(art)
    im = back.copy()
    base = lake(P, p)
    wet = YY >= P['shore']
    im[wet] = colours('tn_reelfoot_water', base)[wet]
    for x in range(N):                                                # the far woods' own dark edge on the water
        im[P['shore'], x] = im[P['shore'], x] * 0.5 + im[P['shore'] - 1, x] * 0.5
    bird = flight(art).get(p)
    if bird and bird[4] is not None:
        lay_shadow(im, bird[0], bird[1], bird[4], bird[3])
    for foot, h, x0, x1, T in things:
        mirrored(im, T, foot, p, 0.85 * h + 2, int(foot + 3 * x0))
    stage = sorted([(q[0], i, q) for i, q in enumerate(things)] + [(P['boat'][1], -1, None)], key=lambda q: q[:2])
    flown = bird is None
    over = P['stump'] if not art and p in ON_STUMP else P['over']
    for foot, i, thing in stage:
        if not flown and foot > over:
            lay_eagle(im, *bird[:4])
            flown = True
        if i < 0:
            boat(im, base, P, p)
            continue
        _, h, x0, x1, T = thing
        ripple(im, base, x0, x1, foot, 3 if foot > P['shore'] + 8 else 0)
        T.lay(im)
    if not flown:
        lay_eagle(im, *bird[:4], trunk=things[[q[0] for q in things].index(P['wood'][0]['foot'])][4].step >= 0)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


# The colours the picture had when it was approved, each as whole.fraction (RRGGBB.rrggbb, the fraction in 256ths). The
# kit fits a palette at every build, so the eagle in a new place would shift sky and water by a level; with these the
# scenery keeps the approved colours to the last pixel.
PALETTE = """
7FB99F.FEFF00 33202E.000000 FFFFF6.000000 FFB81E.000000 F7D886.FC091C B27844.000000 478981.000000 BBD19A.FEFF00
58A69D.1A0CFF 2D4F5C.26CCD6 F0702C.000000 C2D2DE.000000 80543E.000000 54363A.000000 E8A878.000000 E0E0A8.000000
2E5C8C.000000 94C4A0.000000 AEA075.000000 729181.14D8BF 72AD8E.000000 A8CFA0.020000 5C6863.622F61 FCE6A5.000000
4A9795.FEFEFF D0D493.000000 E8C07F.080001 CE9662.000000 34767A.000000 5A9C88.000000 6BAF9E.FFFF00 E3D68C.F40006
C8DCAA.000000 9A623C.000000 432538.000000 FADF96.00040D FFFBE2.000000 8ABE94.000000 4C8A3C.000000 909D7F.000000
445D61.78C1B1 96B444.000000 FFC08E.000000 A7BC8F.000000 2A3A5C.000000 624446.000000 7B7D69.7A9C43 3E8A8D.000000
AFD0AA.D0A030 865C4C.000000 BCD6AA.000000 BE895C.000000 1E1626.000000 98C5AA.0BFC00 246E7C.000000 67766E.375C30
FDD198.1ACC00 5D8780.6E256E A4CBAA.10F010 8BAD8A.F3E604 8DC0A9.000000 214657.9C65A0 DDA468.000000 317C84.000000
EEDFA5.BD5F5B 433040.000000 8A4A34.000000 B5C18A.A52500 1E3A66.000000 DBC78C.000000 4B6F71.ABB710 BAD8A2.000000
6EA18C.00FCFF EECB8E.000000 2E616D.F2C780 A2CB9B.000000 4A2C38.000000 8E5638.000000 FBEAB7.000000 34545F.2986EF
395E68.40DADA 516665.89007D 415458.4CEA6C 82A586.2F002F 7BB2AB.000000 D6DFAB.00A040 FDDBA1.B98C45 34253A.000000
97BE94.19E20C 8E896F.6B4604 583D44.000000 80957B.4FF6A7 241A34.000000 417C80.B0DE32 6C4A48.000000 D9C27F.000000
81B694.000000 79534A.000000 3B777E.BF5916 577673.63595C 78A38A.49C900 56807D.7E0003 3D5962.A7EF02 9DC8BA.000000
999D7C.4C8878 CFDDAA.3EBEA7 C8C084.000000 6F8274.A4AEB3 8BB691.0AEC33 E7E3AB.7C8A1A A06E50.000000 9FB98A.000000
869C82.000000 688C81.000000 255967.D427C5 82B9A8.000000 78AC90.000000 96C0B5.000000 F2E4AA.19F5BE 639F92.F8FCFC
B6C692.000000 95B88E.000000 F7DA9F.33868D B2D1BB.008743 82AD8D.000000 678076.021117 A4A078.000000 43656C.000000
3A6972.31BB00 C7DDBB.000000 4F908D.000000 559893.7EE07C B7CA9A.000000 F8E5AA.2241D3 AEA47D.000000 85BCB2.000000
5C918A.05F6F1 538885.1F2F00 FCD69C.B77214 FEDFA5.1D636B 245060.720000 486166.64C41F FDE5AA.FA9999 7C9782.000000
85A89E.000000 4C8381.7846C5 F4E0A5.4E15E8 FFC490.00EBF6 F2DCA2.000000 A8CDBA.000000 A2CBB2.000000 BEDAB3.000000
2A5563.9B0000 5E6E69.1C02F5 BBB082.000000 B1B396.4D9A80 ECE3A9.82A3F7 90B9B1.000000 719B9A.000000 B0D2B3.000000
75A894.000000 C4D8AB.00DE22 4E3642.000000 254A5A.CAC05E 3C2A3D.000000 368288.000000 B8CDA1.000000 838C75.DB7A0C
51605F.46656D 9FA880.000000 85B093.8FCFC8 92A785.000000 D8DFA9.000000 ABC28D.000000 566764.000000 32515C.339B3A
509E99.000000 969976.000000 A9BA87.000000 456A6E.30E8C4 6C786D.F9A858 204154.17EF27 2E6974.CB5873 5E7A74.B5E65A
357078.65E5E7 738878.291100 FECC95.000000 99C7A0.A2D100 2F717B.0AE6E6 526F6F.000000 3A7E83.C66363 305966.FC8B00
D8D590.000000 F9DFA3.372E3D 3E7076.000000 95B994.BCBC00 958F71.000080 DCE0AA.9EA7B7 D5E4C6.000000 E2E2AA.DC3B5F
628E83.000000 498C8C.305918 1F4B5D.000000 A1C090.000000 6AA495.000000 448184.09EF2E D1DEB8.000000 779580.000000
4C5F60.000000 F1E7BB.D1E98C FBE2A8.000000 98A086.000000 4C6468.99E648 3A747B.000000 FDE3A8.88E5AF 509591.8A4545
6B9483.F60F19 38535A.4852B6 33757E.030100 405D65.76763B FBE29C.000000 ECD78A.000000 2A4D5B.00B947 53696A.251C13
8A9E8F.000000 395861.082977 7C806E.CF0A1E 3A656C.A110BC 72A8A5.000000 BCD7BB.000000 E8E1A7.F4FAFA F9DB8C.000000
588983.000000 8C9879.000000 7BAC95.000000 BAD3AB.02FE02 1F6272.000000 717C6E.E5A0DA B0D09D.000000 93C4B2.000000
"""


def approved(dicts):
    """Give every pixel of `dicts` ({(x, y): colour} each, edited in place) the approved colour nearest to its own."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    to = {c: hexc(pal[np.argmin(((pal - arr(c)) ** 2).sum(-1))]) for c in {c for d in dicts for c in d.values()}}
    for d in dicts:
        d.update({q: to[c] for q, c in d.items()})


def paint_version(v):
    fr = film(v.art)
    frames = [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr]
    pk.press(v, frames, 'reelfoot')
    back = {q: p[1] for q, p in v.back.px.items()}
    approved([back] + [f for _, moving, _ in v.anims for f in moving])
    for q, c in back.items():
        v.back.put(*q, pk.C(c))


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('tn_reelfoot_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
