"""lower-falls-yellowstone: the Lower Falls at the head of Yellowstone's yellow canyon, with a rainbow in the spray and ospreys on a pinnacle, for a 64x64 LED panel.

The picture. A clear mountain morning, the sun on the left and behind us. The canyon is one deep V: its right wall is canyon yellow, cream, ochre and rust rose in steep ribs that all run down to the river, its
left wall the same rock in blue-violet shade with a gold edge on every rib. At its head one tall white fall drops out of a dark green notch into a cloud of spray, and the river winds out of it toward us. On a thin
yellow pinnacle on the left stands an osprey's nest.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fall's strands slide and the spray billows; the rainbow fades to a breath of colour and comes back. The osprey on the nest looks up as
its mate glides in from down the canyon with a stick, flares, lands, rests beside it and leaves the way it came.

The face. The rim lies below the date, the two walls climb in the side columns and the fall stands under the clock. Nothing at x 10-54 above row 28 changes.

The ribs (`wall`): each is a crest line laid by hand from the rim to the river and everything below it, far ones first, so that the next rib cuts it off and the dark gully between them follows by itself. Streaks of
colour run down each rib's own slope."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lower-falls-yellowstone'
FRAMES, SPEED = 48, 200
META = {"title": "Yellowstone Canyon", "category": "nature",
        "description": "The Lower Falls plunge into Yellowstone's yellow canyon in Wyoming, with a rainbow in the spray and an osprey bringing a stick to the nest on its pinnacle. "
                       "#yellowstone #waterfall #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')

# The series' ramps (teton_meadow.py) and this canyon's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # high clear day sky: deep blue (0-1), sky blue (2-4), pale blue (5-6), silver (7-8), cream (9-10)
    'wy_day': pk.make_ramp(['#2E74D0', '#509AE8', '#82BEF6', '#B4DCFA', '#DEEEF8', '#FFF6E2']),
    # cloud, mist and steam: blue shade (0-2), silver blue (3-5), pearl (6-7), rose white (8), warm white (9-10)
    'wy_cloud': pk.make_ramp(['#5C74BC', '#86A0DA', '#B2C2EC', '#DCDAF2', '#FBE4E2', '#FFFAEE']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # yellow canyon rock and ochre earth: plum shade (0-1), rust rose (2-3), ochre (4-5), canyon yellow (6-7), pale (8-10)
    'wy_canyon': pk.make_ramp(['#5A2C64', '#9C4C62', '#DA8448', '#F8BC50', '#FFDE88', '#FFF6D2']),
    # canvas and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), canvas cream (7-8), white (9-10)
    'wy_white': pk.make_ramp(['#4C66B0', '#8098D2', '#B6C4EA', '#E6DEEE', '#FFEEDA', '#FFFEF4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # the same canyon rock in morning shade: indigo (0-1), blue violet (2-3), mauve (4-5), rose (6), honey (8), pale gold (10)
    'wy_yellowstone_shade': pk.make_ramp(['#322C6C', '#57509C', '#8A6CAC', '#C0849C', '#EEB47C', '#FFE09A']),
    # the river below the fall: deep blue green (0-2), jade blue (3-5), aqua (6-7), foam (8-10)
    'wy_yellowstone_river': pk.make_ramp(['#0C3A6C', '#12648E', '#1E92A8', '#56C0C0', '#B0E6DC', '#FAFFF4']),
})
FINE = ('wy_day',)                    # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the canyon's walls

def wall(T, ribs, ramp, seed=1):
    """One wall of the canyon. ribs, far ones first: dict(crest=[(column, row), ...] laid by hand from the river to the rim or the other way, run: the way its streaks fall, (columns, rows);
    tone: its middle step; deep: rows over which it darkens toward the gully below;
    edge: (row below the crest, step) of its sunlit top; gully: the step under which the rock goes into violet shade; sun: how deep the sun reaches on a shaded rib; fold, at: the width and place of the small ribs down its flank)."""
    for i, r in enumerate(ribs):
        pts = sorted(r['crest'])
        top = np.interp(XX, [q[0] for q in pts], [q[1] for q in pts]) + np.round(1.3 * (_hash(np.floor(XX / 2), 0 * XX, seed + i) - 0.5))
        on = (YY >= top) & (XX >= pts[0][0]) & (XX <= pts[-1][0])
        d = YY - top
        a, b = r['run']
        long = math.hypot(a, b)
        across, along = (XX * b - YY * a) / long, (XX * a + YY * b) / long
        wander = 1.6 * (vn(along, 0 * XX, 6.0, seed + i) - 0.5) + r.get('chip', 0.5) * np.round(2.6 * (_hash(np.floor((YY + 0.3 * XX) / 3), np.floor(across / 5), seed + 11 * i) - 0.5))
        strand = np.floor(across / 1.6 + wander)
        piece = np.floor((along + 14 * _hash(strand, 0 * XX, seed + 3 * i)) / (6 + 5 * _hash(strand, 1 + 0 * XX, seed + 3 * i)))
        tint = _hash(strand, piece, seed + 5 * i)
        # smaller ribs down the flank: each rises on a sunny side and breaks off sharply into its own gully, deeper the further down it runs
        wide = r.get('fold', 6.5)
        f = (across + 1.4 * wander) / wide + r.get('at', 0.0) + 0.25 * np.sin(along / 5.0 + i)
        f = f - np.floor(f)
        fold = np.where(f < 0.16, -3.6, np.where(f < 0.42, 1.5, np.where(f < 0.68, 0.3, -1.6))) * np.clip(0.35 + d / 12, 0, 1) * r.get('cut', 1.0)
        tone = r['tone'] + fold + np.select([tint > 0.86, tint > 0.62, tint > 0.26, tint > 0.10], [0.9, 0.5, 0.0, -0.4], -0.9) * r.get('grain', 1.0)
        tone = tone - r.get('fall', 2.2) * np.clip(d / r['deep'], 0, 1) ** 1.6
        bed = (np.mod(np.round(YY + 0.12 * XX + 1.5 * wander), 13) == r.get('bed', 5)) & (_hash(np.floor(XX / 5), 0 * XX, seed + 7 * i) > 0.35) & (d > 4)
        tone = tone - 1.3 * bed
        rust = (f >= 0.68) & (_hash(np.floor((across + 1.4 * wander) / wide + r.get('at', 0.0)), np.floor(along / 11), seed + 13 * i) < r.get('rust', 0.5)) & (d > 3)
        tone = np.where(rust, np.minimum(tone, 3.4 + (tint > 0.5)), tone)
        for least, step in r['edge']:
            tone = np.where((d >= least) & (d < least + 1 + (tint > 0.5)), np.maximum(tone, step), tone)
        T.put(on, ramp, whole(tone, 2))
        if 'gully' in r:                                                # the dark foot of the flank, where the next rib rises in front of it
            T.put(on & (tone < r['gully']), 'wy_yellowstone_shade', whole(np.clip(tone, 0, 10), 2))
        if 'sun' in r:                                                  # the crest of a shaded rib still has the sun, in the canyon's own yellow, then a rose half-light
            deep = np.where((f > 0.16) & (f < 0.56), r['sun'] * (1.6 + 2.2 * _hash(np.floor((across + 1.4 * wander) / wide + r.get('at', 0.0)), 0 * XX, seed + 9 * i)), 1.2) + 1.2 * (tint - 0.5)
            T.put(on & (d < deep), 'wy_canyon', whole(np.maximum(7.6 - 0.34 * d, 5.0) + 1.0 * (tint - 0.5), 2))
            T.put(on & (d >= deep) & (d < deep + 1.6), 'wy_yellowstone_shade', whole(5.4 + 1.0 * (tint - 0.5), 2))


def pine(T, x, foot, tall, light=0.0):
    """A small dark pine of 3 to 7 rows on a ledge or the rim: boughs on alternate sides, the sun on its left."""
    for j in range(tall):
        w = (j + 1) * 0.30
        for q in range(-int(round(w + 0.3 * (j % 2))), int(round(w - 0.3 * (j % 2))) + 1):
            T.dot(x + q, foot - tall + 1 + j, 'wy_pine', (3.6 if q < 0 else 1.8) + light)


def forest(T, line, foot, step=2.6, seed=1, lumps=3.0):
    """The wooded plateau behind the rim: a soft dark mass from a hand-laid skyline down to `foot`, paler toward the top, with rounded crowns."""
    top = np.round(np.interp(XX, *zip(*line)) + 1.2 * (vn(XX, 0 * XX, 2.6, seed) - 0.5))
    on = (YY >= top) & (YY <= foot)
    n = vn(XX, YY * 1.5, lumps, seed + 2)
    T.put(on, 'wy_pine', whole(step + 1.0 * (n > 0.62) - 0.8 * (n < 0.35) + 0.6 * (YY == top), 2))


# ---- the water

def fall(T, P, p):
    """The fall: threads one pixel wide from a bent lip to the spray, each with its own tone and phase, sliding two rows a pose along a run of sixteen. Each thread keeps within a narrow band of light, so nothing
    blinks. It is narrower at the lip than at its foot, and the two edges step out on different rows."""
    lip, foot = P['lip'], P['foot']
    for x, start, kind in P['threads']:
        a = lip + start
        for y in range(a, foot + 1):
            wave = math.cos(2 * math.pi * ((y - 2 * p) / 16.0 + 0.618 * x * x))
            v = (y - lip) / (foot - lip)
            T.dot(x, y, 'wy_white', whole(np.array(kind + (0.9 if kind < 7.5 else 0.6) * wave - 0.6 * v + (0.8 if y == a and start < 3 else 0)), 2))


def river(T, P, p):
    """The river from the spray to the panel's foot: its two banks laid by hand, deep by the banks, foam in short leaning dashes that brighten one after another as the water runs."""
    left = np.interp(YY, [q[0] for q in P['river']], [q[1] for q in P['river']])
    right = np.interp(YY, [q[0] for q in P['river']], [q[2] for q in P['river']])
    on = (XX >= np.round(left)) & (XX <= np.round(right)) & (YY >= P['river'][0][0])
    u = (XX - left) / np.maximum(1, right - left)
    tone = 4.4 + 1.2 * (vn(XX, YY * 1.6, 2.6, 5) - 0.5) - 1.6 * (u > 0.72) - 0.8 * (u < 0.12)
    n = _hash(np.floor((XX + 2 * np.floor(YY / 2)) / 3), np.floor(YY / 1.0), 11)
    foam = (n > 0.46) & (YY % 2 == 0) | (n > 0.92)
    run = 0.7 * np.cos(2 * math.pi * (YY / 14.0 - p / 16.0) + 5 * n)
    tone = np.where(foam, 7.8 + run, tone + 0.35 * run)
    T.put(on, 'wy_yellowstone_river', whole(tone, 2))
    return on


def spray(im, P, p):
    """The cloud at the fall's foot: unlike puffs over one low bank, each breathing once a loop. It is laid over the finished picture in four strengths, so that rock and river show through its ragged edge."""
    thick = np.zeros((N, N))
    for i, (x, y, a, b, k) in enumerate(P['spray']):
        t = 2 * math.pi * (p / BEATS + 0.17 * i)
        thick += k * (1 + 0.14 * math.sin(t)) * np.exp(-((XX - x - 0.6 * math.cos(t)) / a) ** 2 * 1.3 - ((YY - y + 0.8 * math.sin(t)) / b) ** 2 * 1.3)
    thick += 0.5 * (vn(XX, YY, 3.0, 3) - 0.5) * (thick > 0.08)
    for least, most, k, step in ((0.22, 0.40, 0.30, 5.6), (0.40, 0.60, 0.55, 6.4), (0.60, 0.86, 0.80, 7.4), (0.86, 9.0, 0.95, 8.8)):
        on = (thick > least) & (thick <= most)
        im[on] = im[on] * (1 - k) + colours('wy_cloud', np.array(step)) * k


BOW = ['#FF7E8C', '#FFC068', '#FFF090', '#7CE0A8', '#7CA8FF']


def bow(im, P, p):
    """The short rainbow standing in the spray: five bands one pixel wide, partly clear, the ends fading out; from a breath of colour half-way through the loop to clear at its start."""
    x, y, r, a0, a1 = P['bow']
    power = 0.20 + 0.56 * ease(0.5 + 0.62 * math.cos(2 * math.pi * (p - 1) / BEATS))
    d = np.hypot(XX - x, YY - y)
    ang = np.degrees(np.arctan2(y - YY, XX - x))
    ends = ease((ang - a0) / 22) * ease((a1 - ang) / 22)
    for i, c in enumerate(BOW):
        k = (np.floor(r - d + 0.5) == i) * ends * power
        im[:] = im * (1 - k[..., None]) + np.array(rgb(c), float) * k[..., None]


# ---- the pinnacle, the nest and the ospreys

NEST = ['t.....b...',
        '.tb..t..tb',
        'bttbbktbbt',
        '.bbkttbkb.',
        't.kbbkkbk.',
        '...kkb...b']
NEST_INK = dict(t=('wy_log', 7.8), b=('wy_log', 5.6), k=('wy_log', 1.6))


def pinnacle(T, P):
    """One thin pinnacle: its two edges by hand, the left face in the sun, a slanting line to the violet side, and broken ledges that shift a pixel."""
    ys = [q[0] for q in P['rock']]
    l, m, r = (np.round(np.interp(YY, ys, [q[k] for q in P['rock']])) for k in (1, 2, 3))
    bed = np.floor((YY + 0.35 * XX) / 4.0)
    j = np.round(1.4 * (_hash(bed, 0 * XX, 21) - 0.5))
    on = (YY >= ys[0]) & (XX >= l + j) & (XX <= r + j)
    g = _hash(bed, np.floor((XX - l) / 2), 5) - 0.5
    T.put(on & (XX < m + j), 'wy_canyon', whole(7.2 + 1.8 * g + 1.2 * (XX == l + j), 2))
    T.put(on & (XX >= m + j), 'wy_canyon', whole(2.8 + 1.4 * g - 1.0 * (XX == r + j), 2))


# the osprey on the nest, facing right: w white, g its shade, k eye stripe and bill, b back in the sun, d dark wing
_BACK = ['.bbwww..', 'bddwww..', 'bddbww..', 'dddbwg..', 'dddbg...', '.dd.....']
SITTING = {'rest': ['...ww...', '..wwww..', '..kkkwk.', '.bkwwwk.'] + _BACK,
           'look': ['....wwkk', '...wkwwk', '..kkwww.', '.bkwww..'] + _BACK}
# its mate on the nest's edge, facing right too but leaning out over the canyon, so that the two never look alike; as it lays its stick down it bends
MATE = {'rest': ['.....ww..', '....wwww.', '...kkkwk.', '..bkwwwk.', '.bbwww...', 'bbdwww...', 'bddbw....', 'ddd.k....', 'dd.......'],
        'bow': ['.........', '.....ww..', '....wwww.', '..bbkkwk.', '.bbkwwwk.', 'bbdwww...', 'bddbw....', 'ddd.k....', 'dd.......']}
# in flight, facing left: a long level line with a small round head, the far wing up and back, the near one broad and bent at the wrist, dark above with a pale
# underside (c), so that it shows on yellow rock as well as on violet; the stick is held along under the body
FLYING = {'up': ['...........ddd',
                 '.ff......dddc.',
                 '..fff..dddcc..',
                 '...cffdddc....',
                 '.ww..fdddc....',
                 'kwkkwwddwwtt..',
                 'k..wwwwwwttdt.',
                 '..ss..k.......',
                 '....sssss.....'],
          'glide': ['..............',
                    '..............',
                    '..fff.....dddd',
                    '...cfff.ddddcc',
                    '.ww..fddddcc..',
                    'kwkkwwdddwwtt.',
                    'k..wwwwwwwttdt',
                    '..ss..k.......',
                    '....sssss.....'],
          'flare': ['........ddd..',
                    '.ff...dddddd.',
                    '..ffcddddcdd.',
                    '.wwcfdddcc...',
                    'kwkkwddc.....',
                    'k.wwwwd......',
                    '..wwwwwt.....',
                    'ss.wwwtdt....',
                    '..ssk..tdt...',
                    '....sss......']}
BIRD = dict(w=('wy_white', 9.0), g=('wy_white', 5.0), k=('wy_coat', 0.0), b=('wy_coat', 4.8), d=('wy_coat', 2.2), f=('wy_coat', 3.6), c=('wy_white', 6.4), t=('wy_white', 7.0), s=('wy_log', 5.0))

# what the mate does, by pose: in from the right with its stick, two poses of flare, a rest, and out to the right again
COMES = range(5, 12)
GOES = range(22, 29)


def ospreys(T, P, p):
    x, y = P['nest']
    up = 4 <= p <= 12 or p in (21, 22)
    T.sprite(SITTING['look' if up else 'rest'], x - 1, y, BIRD)
    if p in COMES or p in GOES:
        n = 11 - p if p in COMES else p - 22
        dx, dy = P['path'][n]
        bare = {k: v for k, v in BIRD.items() if k != 's'}
        T.sprite(FLYING['flare' if n == 0 else 'up' if n in (1, 4, 5) else 'glide'], x + 5 + dx, y + dy, BIRD if p in COMES else bare, flip=p in GOES)
    elif p in (12, 13):
        T.sprite(FLYING['flare'], x + 7, y + 1 - (p == 12), BIRD)
    elif 14 <= p <= 21:
        T.sprite(MATE['bow' if p in (15, 16) else 'rest'], x + 7, y, BIRD)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.5), (8, 4.0), (14, 6.0)],
        forest=[([(0, 5), (12, 6), (24, 8), (34, 9), (44, 7), (54, 4), (63, 2)], 24, 3.4, 3), ([(0, 8), (10, 10), (20, 13), (30, 15), (38, 14), (48, 10), (63, 5)], 26, 2.2, 8)],
        left=[dict(crest=[(-2, 8), (8, 10), (15, 12), (21, 16), (25, 24), (28, 34)], run=(2, 9), tone=3.2, deep=14, sun=2.4, edge=(), chip=0.15, grain=0.6, rust=0.0, fold=5.0),
              dict(crest=[(-2, 14), (5, 15), (10, 18), (17, 20), (21, 24), (24, 32), (29, 43)], run=(2, 9), tone=3.2, deep=16, sun=2.0, edge=(), chip=0.15, grain=0.6, rust=0.0, at=.55, fold=6.0),
              dict(crest=[(-2, 38), (7, 40), (13, 41), (18, 45), (23, 46), (28, 50), (34, 53)], run=(2, 9), tone=3.0, deep=14, sun=2.4, edge=(), chip=0.15, grain=0.6, rust=0.0, at=.7, fold=6.5),
              dict(crest=[(-2, 47), (6, 50), (13, 53), (18, 59), (26, 66)], run=(2, 9), tone=2.8, deep=14, sun=2.2, edge=(), chip=0.15, grain=0.6, rust=0.0, at=.2, fold=7.5)],
        right=[dict(crest=[(65, 6), (61, 6), (56, 7), (51, 10), (48, 15), (46, 24), (45, 36)], run=(-1, 9), tone=7.4, deep=18, fall=3.0, edge=((0, 9.6), (1, 9.0)), gully=3.0, fold=5.0, bed=3),
               dict(crest=[(65, 14), (60, 17), (55, 23), (50, 29), (44, 39), (35, 46)], run=(-2, 9), tone=6.4, deep=12, edge=((0, 9.0), (1, 8.0)), gully=3.4, at=.3, fold=6.0),
               dict(crest=[(65, 25), (59, 30), (54, 37), (46, 43), (38, 50), (30, 55)], run=(-2, 9), tone=6.8, deep=13, edge=((0, 9.6), (1, 8.6)), gully=3.4, at=.6, fold=7.5, bed=9),
               dict(crest=[(65, 39), (59, 43), (54, 49), (46, 55), (36, 66)], run=(-2, 9), tone=6.2, deep=20, edge=((0, 8.6), (1, 7.6)), gully=2.6, at=.1, fold=8.5, bed=11)],
        notch=[(22, 11), (28, 14), (37, 14), (43, 12), (50, 10), (50, 54), (26, 54), (22, 34)],
        lip=15, foot=40, threads=[(28, 12, 4.4), (29, 1, 5.6), (30, 0, 8.4), (31, 0, 9.2), (32, 0, 6.6), (33, 1, 8.8), (34, 1, 8.0), (35, 2, 5.4), (36, 6, 7.2), (37, 17, 4.8)],
        river=[(41, 30, 34), (45, 30, 33), (49, 32, 36), (53, 31, 37), (57, 27, 35), (61, 23, 33), (63, 21, 32)],
        spray=[(32, 41, 8, 3.4, 0.95), (26, 42, 4.5, 2.6, 0.5), (39, 41, 4.5, 3.4, 0.55), (36, 36, 3, 4.5, 0.5), (29, 36, 3, 3.6, 0.45), (33, 33, 3.5, 5, 0.35)],
        bow=(32, 46, 13.5, 8, 84),
        pines=[(3, 12, 6), (10, 14, 5), (19, 17, 4), (50, 10, 4), (61, 23, 5), (57, 26, 4), (49, 42, 4), (62, 41, 6), (21, 45, 4), (17, 44, 3)],
        rock=[(36, 6, 9, 11), (41, 6, 9, 12), (45, 5, 9, 12), (47, 4, 9, 13), (54, 4, 9, 13), (63, 2, 9, 15)], nest=(5, 32),
        path=[(4, 3), (8, 10), (14, 17), (21, 21), (29, 21), (37, 20), (46, 19)]),
}
LOW, HIGH = dict(edge=(), chip=0.15, grain=0.6, rust=0.0), dict(gully=3.2)
PLAN[False] = dict(
    PLAN[True],
    sky=[(0, 2.0), (12, 3.25), (22, 5.0), (30, 6.5)],
    forest=[([(0, 14), (6, 15), (11, 19), (15, 25), (24, 27), (34, 28), (44, 26), (49, 20), (54, 13), (63, 7)], 38, 3.4, 3), ([(0, 17), (8, 19), (13, 25), (20, 29), (30, 31), (40, 30), (47, 26), (52, 19), (63, 11)], 38, 2.2, 8)],
    left=[dict(LOW, crest=[(-2, 18), (5, 19), (8, 23), (12, 24), (15, 28), (20, 29), (23, 34), (25, 39), (28, 44)], run=(2, 9), tone=3.2, deep=14, sun=2.4, fold=5.0),
          dict(LOW, crest=[(-2, 22), (3, 25), (8, 25), (12, 28), (18, 28), (22, 33), (24, 41), (29, 51)], run=(2, 9), tone=3.2, deep=16, sun=2.0, at=.55, fold=6.0),
          dict(LOW, crest=[(-2, 46), (7, 48), (13, 49), (18, 52), (23, 53), (28, 56), (34, 60)], run=(2, 9), tone=3.0, deep=14, sun=2.4, at=.7, fold=6.5),
          dict(LOW, crest=[(-2, 53), (6, 56), (13, 59), (18, 63), (24, 70)], run=(2, 9), tone=2.8, deep=14, sun=2.2, at=.2, fold=7.5)],
    right=[dict(HIGH, crest=[(65, 9), (59, 12), (54, 17), (50, 23), (47, 29), (45, 36), (44, 45)], run=(-1, 9), tone=7.4, deep=20, fall=3.0, edge=((0, 9.6), (1, 9.0)), fold=5.0, bed=3),
           dict(HIGH, crest=[(65, 24), (60, 27), (55, 33), (50, 39), (44, 47), (35, 54)], run=(-2, 9), tone=6.4, deep=12, edge=((0, 9.0), (1, 8.0)), at=.3, fold=6.0),
           dict(HIGH, crest=[(65, 36), (59, 41), (54, 47), (46, 52), (38, 58), (30, 63)], run=(-2, 9), tone=6.8, deep=13, edge=((0, 9.6), (1, 8.6)), at=.6, fold=7.5, bed=9),
           dict(HIGH, crest=[(65, 49), (59, 53), (54, 58), (46, 64), (40, 70)], run=(-2, 9), tone=6.2, deep=20, edge=((0, 8.6), (1, 7.6)), at=.1, fold=8.5, bed=11)],
    notch=[(19, 29), (28, 31), (37, 31), (43, 30), (49, 28), (49, 62), (26, 62), (22, 46)],
    lip=32, foot=49, threads=[(28, 8, 4.4), (29, 1, 5.6), (30, 0, 8.4), (31, 0, 9.2), (32, 0, 6.6), (33, 1, 8.8), (34, 1, 8.0), (35, 5, 5.4), (36, 12, 6.6)],
    river=[(50, 30, 34), (53, 30, 33), (56, 32, 36), (59, 30, 36), (61, 28, 35), (63, 26, 34)],
    spray=[(32, 50, 7.5, 2.8, 0.95), (26, 51, 4, 2.2, 0.5), (38.5, 50, 4, 3.0, 0.55), (36, 46, 3, 4, 0.5), (29, 46, 3, 3.2, 0.4), (33, 43, 3.5, 4, 0.3)],
    bow=(32, 54, 12.5, 8, 84),
    pines=[(2, 18, 5), (8, 22, 5), (14, 27, 4), (51, 21, 4), (61, 34, 5), (57, 37, 4), (48, 51, 4), (62, 52, 5)],
    rock=[(45, 6, 9, 11), (50, 6, 9, 12), (53, 5, 9, 12), (55, 4, 9, 13), (63, 3, 9, 14)], nest=(5, 41),
    path=[(4, 2), (8, 8), (14, 14), (21, 19), (29, 19), (37, 18), (46, 17)])


def ground(art):
    """All that never moves: sky, plateau, the two walls, the dark rock round the fall and the pines."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='wy_day')
    for line, foot, step, seed in P['forest']:
        forest(T, line, foot, step, seed)
    T.put(poly(P['notch']), 'wy_yellowstone_shade', whole(1.5 + 2.6 * (vn(XX * 1.4, YY * 0.45, 2.0, 4) - 0.5), 2))
    x, y = P['threads'][0][0], P['lip']
    T.put((XX >= x) & (XX <= x + 8) & (YY >= y - 2) & (YY <= y + np.abs(XX - x - 4) // 3), 'wy_pine', whole(1.4 + 1.4 * (_hash(XX, YY, 3) > 0.7), 1))
    wall(T, P['left'], 'wy_yellowstone_shade', 31)
    wall(T, P['right'], 'wy_canyon', 47)
    return T


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = ground(art)
    T = Tones()
    T.step, T.name, T.names = _STILL[art].step.copy(), _STILL[art].name.copy(), list(_STILL[art].names)
    river(T, P, p)
    fall(T, P, p)
    for x, foot, tall in P['pines']:
        pine(T, x, foot, tall)
    U = Tones()
    pinnacle(U, P)
    x, y = P['nest']
    ospreys(U, P, p)
    U.sprite(NEST, x - 1, y + 4, NEST_INK)
    return T, U


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T, U = scene(art, p)
    uncross(T)
    T.lay(im)
    spray(im, PLAN[art], p)
    bow(im, PLAN[art], p)
    U.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canyon')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('wy_day', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
