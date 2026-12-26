"""grizzly-estuary: Grizzly Estuary, in the British Columbia series.

The picture. A soft bright morning in May on the tidal flats at the head of a fjord. Vivid light-green sedge spreads right across, cut by
one winding silver channel with dark mud in its banks. Straight behind the flats stand very steep forested mountains. A broad soft mist
lies across them, their summits show faintly above it, and one thin waterfall comes down out of it. The sun comes through a gap
and lights one wide patch of the sedge.

Something alive. A grizzly sow grazes with her head low, small in the valley, her shoulder hump higher than her rump. One cub is close behind
her. The other, a little darker, feeds on its own in front. Two gulls stand on a low bar of mud in the channel and another sails over the wood.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: all three graze. The mother feeds where she stands all
the while; only her head moves. The cub wanders off behind her, stands up on its hind legs, looks to one side and the other, drops and
bounds back to its place at her side while she lifts her head, and both graze on. The gull at the far end of the mud lifts off, climbs over the channel,
circles in front of the mountains and lands where it stood. The mist slides by in one slow swell.

The face. The same flats drawn lower: the clock and the date sit on plain pale mist, the mountains reach above row 28 only toward the
panel's sides, and nothing at x 10-54 above that row changes.

The helpers Tones, smooth_path, vn, whole, colours and beat are the series' own, from its opener (stanley_park_seawall.py). The ramps
bc_estuary_* belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grizzly-estuary'
FRAMES, SPEED = 48, 200
META = {"title": "Grizzly Estuary", "category": "nature",
        "description": "A grizzly and her two cubs graze the bright green sedge of a fjord estuary under steep misty mountains, with gulls "
                       "along the tidal channel. #grizzly #estuary #pixelart"}
# the series' day and sunset pair: a deep spruce clock and an arbutus-red date, dark on pale
TEXT = ('#06332C', '#5E1020')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # morning sky and mist: blue shade (0-1), soft blue (2-4), silver (5-6), pearl (7-8), warm white (9-10)
    'bc_estuary_mist': pk.make_ramp(['#5C86A4', '#7EA6BE', '#A0C0CE', '#BFD4D8', '#DCE6DE', '#FBF4DE']),
    # forest on steep slopes: blue-black shade (0-2), deep cedar (3-5), green in the light (6-8), far haze (9-10)
    'bc_estuary_wood': pk.make_ramp(['#0C2A3A', '#123C46', '#1E5450', '#357060', '#5C9074', '#90B494']),
    # spring sedge: blue-green shade (0-2), leaf (3-5), vivid new sedge (6-8), the sun through it (9-10)
    'bc_estuary_sedge': pk.make_ramp(['#14483E', '#26703E', '#4A9A38', '#7EC23C', '#B4DE4C', '#EEF488']),
    # the tidal channel: the mountains in it (0-3), blue silver (4-6), silver and pearl light (7-10)
    'bc_estuary_tide': pk.make_ramp(['#24505E', '#447886', '#74A2AE', '#A6C8CE', '#D2E4E0', '#FBF8E6']),
    # wet tidal mud: violet shade (0-2), brown (3-5), wet shine (6-8), dry light (9-10)
    'bc_estuary_mud': pk.make_ramp(['#2C2634', '#463A40', '#66564E', '#8A7A68', '#B4A68C', '#DCD2B4']),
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
            im[on] = colours(name, whole(s, 4 if name == 'bc_estuary_mist' else 2))[on]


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


# ---- mountains, mist

def mountain(T, M):
    """One steep forested mountain. M: its skyline by hand (column, row), its foot, the spurs (lists of (column, row) from where each
    leaves the crest to the foot), its step of bc_estuary_wood, a seed. The sun is on the right: each spur is lit on that side."""
    cols = np.arange(N)
    top = np.interp(cols, *zip(*M['line'])) + M.get('rag', 1.6) * (_hash(cols, 0 * cols, M['seed']) - 0.5)
    on = (YY >= np.round(top)[None]) & (YY <= M['foot']) & (XX >= M['line'][0][0]) & (XX <= M['line'][-1][0])
    rag = 2.6 * (vn(XX, YY, 1.8, M['seed'] + 1) - 0.5)
    ribs = []
    for s in M['spurs']:                                                # each spur's column on every row
        xs, ys = zip(*s)
        ribs.append((np.interp(YY, ys, xs), ys[0]))
    ribs.sort(key=lambda q: q[0][M['foot'], 0])
    tone = np.full((N, N), 0.0)
    x = XX + rag
    last = np.full((N, N), -40.0)                                       # the spur to the left of each pixel and the one to its right
    nxt = np.full((N, N), 110.0)
    for c, start in ribs:
        here = YY >= start - 1
        last = np.where(here & (c <= x), np.maximum(last, c), last)
        nxt = np.where(here & (c > x), np.minimum(nxt, c), nxt)
    t = (x - last) / np.maximum(1, nxt - last)                          # 0 on the spur at our left, 1 on the next one
    sunny = t < np.where(last < -30, 0.0, 0.52)
    tone = np.where(sunny, M['lit'] - 1.6 * t, M['shade'] + 1.3 * (t - 0.5))
    tone = tone + 1.5 * (vn(XX, YY, 2.6, M['seed'] + 2) - 0.5) + 0.8 * ((_hash(XX, YY, M['seed'] + 3) > 0.74) & sunny)
    T.put(on, 'bc_estuary_wood', whole(np.clip(tone, 0.2, 9)))
    return on


def waterfall(T, pts):
    """One thin fall down a gully, by hand: (row it starts at, column, pixels wide), the last entry its foot. It slips sideways from
    ledge to ledge, with the gully's shade on its left."""
    for (y0, x, w), (y1, _, _) in zip(pts, pts[1:]):
        for y in range(y0, y1):
            T.dot(x - 1, y, 'bc_estuary_wood', 0.8)
            for i in range(w):
                T.dot(x + i, y, 'bc_estuary_mist', (9.4 if y == y0 else 8.0) - 2.0 * i)


def air(P):
    """The tone of the sky and of the mist in front of the mountains: soft blue above, pearl below, warm where the sun comes through."""
    x, y, r, up = P['warm']
    return whole(np.interp(YY, *zip(*P['sky'])) + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.4 * r)) ** 2), 4)


def veil(M, p):
    """The mist at pose p: how thick it is, in tenths. M: the row where it begins and the row where it is full, per column by hand,
    the puffs along its lower edge (column, row, half width, half height), and how far it swells. One slow swell a loop."""
    u = 2 * math.pi * p / BEATS
    swell = M['swell'] * np.cos(2 * math.pi * XX / 64 - u)
    x = XX
    low = np.interp(x, *zip(*M['low'])) + 4.0 * (vn(x, 0 * x, 6.5, 91) - 0.5) + swell
    full = np.interp(x, *zip(*M['full'])) + swell
    a = np.clip((low - YY) / (low - full), 0, 1)
    a = a * a * (3 - 2 * a)
    for i, (cx, cy, rx, ry, most) in enumerate(M['puffs']):
        r = np.hypot((x - cx - 1.6 * math.sin(u + i)) / rx, (YY - cy) / (ry * (0.8 + 0.5 * vn(x, 0 * x, 4.0, 95 + i))))
        a = np.maximum(a, most * np.clip(1.7 * (1 - r), 0, 1))
    if 'open' in M:                                                     # over the bank the summits show again, through thinner mist
        top = np.interp(x, *zip(*M['open'])) + 3.0 * (vn(x, 0 * x, 5.0, 97) - 0.5) + 0.6 * swell
        a = np.where(YY < low - 2, a * (1 - (1 - M['haze']) * np.clip((top - YY) / 4 + 0.5, 0, 1)), a)
    return np.round(np.clip(a, 0, 1) * 10) / 10


# ---- the flats

def flats(T, P):
    """The sedge, the tidal channel winding through it and its mud. Returns the mask of open water."""
    hor = P['hor']
    d = np.maximum(0, YY - hor)
    near = np.clip(d / 30, 0, 1)
    tall = 1.6 + 3.4 * near                                             # rows to a blade
    drift = vn(XX * (0.20 + 0.10 * (1 - near)), YY * (0.75 - 0.35 * near), 2.6, 12) - 0.5     # broad darker and lighter swathes
    part = (YY + 5.0 * _hash(XX, 0 * XX, 3)) / tall
    row = np.floor(part)
    blade = 0.62 - (part - row) + 0.7 * (_hash(XX, row, 4) - 0.5)       # each blade: a light tip, a dark foot
    x, y, rx, ry = P['sun']
    sun = np.clip(1.5 * (1 - np.hypot((XX - x) / rx, (YY - y) / ry) + 0.5 * (vn(XX, YY, 7, 14) - 0.5)), 0, 1)
    step = P['green'] - 0.9 * near + 2.6 * drift + (0.5 + 1.9 * near) * blade + 2.3 * sun
    T.put(YY >= hor, 'bc_estuary_sedge', whole(np.clip(step, 0.5, 9.4)))

    path = smooth_path([(a, b) for a, b, _ in P['channel']])
    half = np.interp(np.linspace(0, 1, len(path)), np.linspace(0, 1, len(P['channel'])), [c for _, _, c in P['channel']])
    gap = (np.hypot(XX[..., None] - path[:, 0], (YY[..., None] - path[:, 1]) * 1.7) - half)
    at = np.argmin(gap, axis=2)
    gap = np.min(gap, axis=2) + (1.2 * vn(XX, YY, 2.6, 16) - 0.6) * np.clip(half[at] / 2, 0.2, 1)
    wet = (gap <= 0) & (YY >= hor)
    up = np.zeros((N, N), int)                                          # rows of mud showing in the far bank, above the water
    for k in (3, 2, 1):
        up = np.where(np.roll(wet, -k, 0) & ~wet & (YY < N - k), k, up)
    deep = np.where(half[at] > 3.2, 2, np.where(half[at] > 0.9, 1, 0))
    bank = (up > 0) & (up <= deep) & ((up == 1) | (vn(XX, YY, 2.2, 27) > 0.45))      # sedge hangs over it here and there
    T.put(bank, 'bc_estuary_mud', whole(3.4 - 0.9 * (up == 1) + 1.8 * (vn(XX, YY, 2, 17) - 0.5)))
    s = np.interp(d, [0, 5, 12, 30], [8.2, 7.2, 5.6, 4.6]) + 2.2 * (vn(XX * 0.22, YY, 1.2, 18) - 0.5)
    T.put(wet, 'bc_estuary_tide', whole(np.clip(s, 3, 9)))
    under = wet & (np.roll(bank & (up == 1), 1, 0) | (np.roll(bank & (up == 1), 2, 0) & (half[at] > 3.2)))
    T.put(under, 'bc_estuary_tide', 3.0)
    for pts, tone in P['bar']:                                          # a low bar of mud where the gulls stand
        ring = smooth_path(pts)
        on = np.zeros((N, N), bool)
        for y in range(N):
            hit = ring[np.abs(ring[:, 1] - y) < 0.6, 0]
            if len(hit):
                on[y] = (XX[y] >= hit.min()) & (XX[y] <= hit.max())
        T.put(on, 'bc_estuary_mud', whole(tone + 1.4 * (vn(XX * 0.4, YY, 1.4, 19) - 0.5) + 1.2 * ~np.roll(on, 1, 0)))
    return T.name == T.index('bc_estuary_tide')


# ---- the bears, drawn by hand, facing left. G the sun's rim, g lit fur, c coat, b shade, d dark, k the far legs, m muzzle,
# n nose, e eye, r and R ears

TRUNK = ['.......GGGG.....',
         '......GggggG....',
         '.....GgccccGGG..',
         '.....gcccccccgG.',
         '......rccccccccg',
         '......rccccccccb',
         '......rbccccbbbb',
         '......rbbbbbbbbd',
         '......bdbbbdbbbd',
         '.......dbbddkbbd',
         '.......dbbd.kdbb',
         '.......kbbd.kdbb']
HEAD = ['..rr.g',
        '..Rggc',
        '.ggccc',
        '.gcccc',
        'mgeccc',
        'mmgccb',
        'nmmcc.',
        '.nm...']


def bear(low):
    """The mother, standing, with her head `low` rows down from level (4: in the grass)."""
    rows = [list(r) for r in TRUNK]
    for j, r in enumerate(HEAD):
        for i, ch in enumerate(r):
            if ch != '.' and (rows[j + low][i] == '.' or i < 6):
                rows[j + low][i] = ch
    return [''.join(r) for r in rows]


MOTHER = {'graze': bear(3), 'chew': bear(2), 'look': bear(1)}
CUB = {
    'graze': ['....GGG.', '.r.Ggccg', '.Rgccccb', 'gccrcccb', 'mecrbbbb', 'nmb.db.d', '....kb.d'],
    'stand': ['.r.rGG..', '.Rgggcg.', 'gcccccgg', 'mecrcccb', 'nmcrbbbb', '...db.db', '...kb.kb'],
    'walk': ['.r.rGG..', '.Rgggcg.', 'gcccccgg', 'mecrcccb', 'nmcrbbbb', '..db.bb.', '..k..db.'],
    'rise': ['..r.r...', '.ggcgG..', 'gecccgG.', 'mmccccg.', 'nm.bcccg', '..bbcccb', '...bbbbb', '....dbbb'],
    'up': ['..r.r.', '.ggcg.', 'gecccG', 'mmcccG', 'nmrccg', '..ccccg', '.bccbcg', '.bbdbcb', '..bbbbb', '..db.bb'],
    'bound': ['..r.r...', '.ggcgGG.', 'gecccccg', 'mmccccbb', 'nbbbbbbb', 'db...dbb', '......db'],
    'land': ['....GGG.', '.r.gcccg', '.Rgccccb', 'geccccbb', 'mmccbbbd', 'n.dbkbd.', '..kb.d..'],
}
COAT = dict(G='#FFD488', g='#D08E48', c='#9C5E32', b='#744228', d='#4A281E', k='#2E1A1C', m='#CC9C68', n='#140C10', e='#140C10', r='#5A3222', R='#E0A860')
DARK = dict(COAT, G='#EDB674', g='#A8683A', c='#7A482C', b='#5C3622', d='#3C221B', r='#42241A', R='#B07844', m='#B88656')


def animal(im, rows, x, foot, coat, flip=False):
    """Lay a bear on the flats with its feet in the sedge: blades hide up to two rows of its legs, always in the same columns."""
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        for i, ch in enumerate(row[::-1] if flip else row):
            a, b = x + i, foot - up
            if ch in coat and 0 <= a < N and 0 <= b < N and up >= min(len(rows) // 5, (0, 0, 1, 2)[int(4 * _hash(a, 1, 8))]):
                im[b, a] = rgb(coat[ch])


# ---- the gulls. w white, s shade, a grey wing, k wing end and eye, b bill, l leg

GULL = {
    'sit': ['.ww.....', 'bww.....', '.wwaaa..', '.wwwaaak', '..sss...', '...l....'],
    'crouch': ['........', '.ww.....', 'bwwwaa..', '.wwwwaak', '..sss...', '..l.....'],
    'lift': ['k.......k', 'as.....sa', '.ws...sw.', '..wwwww..', '...www...', '..bww....'],
    'up': ['a.......a', '.s.....s.', '..ws.sw..', '...www...', '..bww....'],
    'level': ['.sw...ws.', 'a..www..a', '..bww....'],
    'down': ['...ww....', '.swwwwws.', 'a.bw....a'],
    'far_up': ['s.....w', '.ss.ww.', '..www..', '.ww....'],
    'far_level': ['.ss.ww.', 's..w..w', '..ww...'],
}
GULL_INK = dict(w='#FFFDF2', s='#C4D2DA', a='#8094AC', k='#35404E', b='#F2C05A', l='#E09048')


def gull(im, pose, x, foot, flip=False):
    rows = GULL[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            a, b = x + i, foot - len(rows) + 1 + j
            if ch in GULL_INK and 0 <= a < N and 0 <= b < N:
                im[b, a] = rgb(GULL_INK[ch])


# ---- the story: from this pose on, (pose, pixels from its place[, rows]); a pose that ends in > faces right

MOTHERS = [(0, 'graze', 0), (3, 'chew', 0), (5, 'graze', 0), (9, 'chew', 0), (11, 'graze', 0), (14, 'look', 0), (21, 'graze', 0), (23, 'chew', 0),
           (26, 'graze', 0), (28, 'chew', 0), (30, 'graze', 0)]
CUBS = [(0, 'stand', 0), (2, 'graze', 0), (4, 'stand>', 1), (5, 'walk>', 3), (6, 'stand>', 5), (8, 'rise>', 5), (9, 'up>', 6), (12, 'up', 6), (15, 'up>', 6),
        (17, 'rise', 5), (18, 'bound', 3), (19, 'land', 1), (20, 'stand', 0), (23, 'graze', 0), (26, 'stand', 0)]
DARKS = [(0, 'graze', 0), (12, 'stand', 0), (17, 'graze', 0), (27, 'stand', 0), (29, 'graze', 0)]
# the gull that flies: at each pose from LIFT on its wings and its place, in pixels from the near end of the mud. It goes up and comes
# down along the panel's right edge, well clear of the standing cub; it crouches on its own perch
LIFT = 10
FLIGHT = [('crouch', 0, 0), ('lift', 5, -8), ('down', 5, -13), ('up', 5, -18), ('level', 5, -23), ('down', 3, -28), ('level', -1, -31), ('up', -6, -33),
          ('level', -11, -35), ('up', -14, -37), ('down', -10, -38), ('level', -5, -37), ('up', 0, -34), ('level', 3, -29), ('level', 5, -23), ('up', 5, -16),
          ('up', 5, -10), ('up', 5, -5), ('crouch', 0, 0)]


def now(story, p):
    return [q for q in story if q[0] <= p][-1][1:]


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        hor=30, sky=[(0, 2.0), (8, 4.2), (13, 6.6), (20, 7.2), (30, 7.8)], warm=(40, 17, 18, 1.8),
        hills=[dict(line=[(30, 30), (38, 18), (44, 10), (50, 7), (55, 1), (59, 3), (64, -2)], foot=30, lit=7.4, shade=4.6, seed=8,
                    spurs=[[(55, 1), (48, 14), (38, 31)], [(50, 7), (55, 18), (52, 31)], [(59, 3), (64, 16), (63, 31)]]),
               dict(line=[(0, 6), (6, 9), (12, 4), (17, -1), (22, 1), (27, 7), (31, 10), (36, 17), (41, 22), (47, 30)], foot=30, lit=5.6, shade=1.8, seed=3,
                    spurs=[[(0, 6), (-3, 31)], [(13, 3), (8, 14), (2, 31)], [(18, -1), (17, 12), (12, 31)], [(22, 14), (23, 22), (21, 31)],
                           [(23, 2), (30, 16), (33, 31)], [(31, 10), (38, 21), (43, 31)]])],
        fall=[(4, 21, 1), (7, 20, 1), (14, 23, 1), (17, 24, 1), (20, 25, 2), (23, 26, 1), (25, 26, 2), (28, 0, 0)],
        mist=dict(low=[(0, 19), (12, 21), (30, 18), (44, 20), (64, 18)], full=[(0, 13), (30, 12), (64, 12)], swell=1.7,
                  open=[(0, 9), (20, 8), (40, 10), (64, 8)], haze=0.5,
                  puffs=[(50, 28, 13, 2.4, .6), (6, 28, 12, 2.0, .4), (8, 15, 15, 5, .8), (33, 14, 12, 4.5, .7), (56, 15, 17, 5.5, .8)]),
        green=5.9, sun=(34, 46, 34, 11),
        channel=[(2, 32, .5), (20, 33.2, .7), (40, 34.6, 1.1), (56, 37.6, 1.8), (61, 42.5, 3), (59, 49, 4.2), (54, 56, 6), (49, 66, 9)],
        bar=[([(67, 55), (59, 56), (51, 58), (49, 59.5), (53, 61), (60, 60.5), (67, 62), (67, 55)], 3.0)],
        mother=(18, 51), cub=(36, 50), dark=(3, 57), gulls=[(50, 60)], perch=(57, 58), lift=(50, 60), climb=1.0, far=(7, 23)),
    False: dict(
        hor=41, sky=[(0, 2.0), (12, 3.4), (24, 5.8), (41, 7.4)], warm=(40, 29, 22, 1.8),
        hills=[dict(line=[(28, 41), (34, 35), (42, 30), (48, 25), (54, 17), (58, 9), (61, 11), (64, 5)], foot=41, lit=7.4, shade=4.6, seed=8,
                    spurs=[[(57, 10), (48, 28), (38, 42)], [(54, 20), (55, 32), (51, 42)], [(60, 10), (64, 28), (62, 42)]]),
               dict(line=[(0, 4), (4, 8), (8, 16), (13, 22), (20, 27), (27, 31), (34, 36), (42, 41)], foot=41, lit=5.6, shade=1.8, seed=3,
                    spurs=[[(0, 4), (0, 20), (-4, 42)], [(5, 10), (8, 26), (4, 42)], [(13, 22), (17, 31), (15, 42)], [(21, 27), (27, 35), (27, 42)],
                           [(30, 33), (36, 38), (39, 42)]])],
        fall=[(28, 21, 1), (31, 22, 1), (34, 23, 1), (36, 24, 2), (38, 24, 1), (40, 0, 0)],
        mist=dict(low=[(0, 18), (6, 23), (14, 31), (24, 35), (40, 35), (48, 33), (55, 28), (60, 20), (64, 17)],
                  full=[(0, 2), (5, 8), (12, 23), (20, 28), (42, 29), (50, 26), (56, 14), (64, 4)], swell=0.0,
                  puffs=[(48, 39, 13, 2.2, .6), (4, 39, 11, 2.0, .4)]),
        green=5.9, sun=(34, 54, 34, 9),
        channel=[(2, 43, .5), (20, 44, .7), (40, 45, 1.0), (56, 47.4, 1.6), (61, 51, 2.4), (60, 55.6, 3.6), (56, 61, 5), (53, 67, 7)],
        bar=[([(67, 58), (59, 59), (51, 61), (49, 62.5), (53, 64), (60, 64), (67, 64), (67, 58)], 3.0)],
        mother=(18, 60), cub=(36, 59), dark=(3, 63), gulls=[(50, 63)], perch=(57, 61), lift=(50, 63), climb=0.74, far=(7, 35)),
}


def frame_at(p, art):
    P = PLAN[art]
    T, wet = still(art)
    im = np.zeros((N, N, 3))
    shine = 0.8 * np.round(2 * np.sin(2 * math.pi * (p / BEATS + _hash(0 * XX, YY, 23) + XX / 48))) / 2       # light slipping along the channel
    T.lay(im, np.where(T.step > 3.2, shine, 0), only=('bc_estuary_tide',))
    a = veil(P['mist'], p)[..., None] * (YY < P['hor'])[..., None]
    sky = colours('bc_estuary_mist', air(P))
    im[:] = im * (1 - a) + sky * a
    u = 2 * math.pi * p / BEATS                                         # the far gull sails one slow round over the dark wood
    gull(im, 'far_up' if math.cos(u) > 0 else 'far_level', round(P['far'][0] + 5 * math.cos(u)), round(P['far'][1] - 1.5 * math.sin(u)), flip=p > 16)
    for story, who, coat, (x, f) in ((CUBS, CUB, COAT, P['cub']), (MOTHERS, MOTHER, COAT, P['mother']), (DARKS, CUB, DARK, P['dark'])):
        pose, dx = now(story, p)
        rows = who[pose.rstrip('>')]
        for i in range(x + dx + len(rows[0]) // 3, x + dx + len(rows[0])):      # its soft shade on the sedge
            im[min(N - 1, f), i] *= (0.66, 0.78, 0.84)
        animal(im, rows, x + dx, f, coat, flip=pose[-1] == '>')
    for x, f in P['gulls']:
        gull(im, 'sit', x, f)
    pose, dx, dy = FLIGHT[p - LIFT] if LIFT <= p < LIFT + len(FLIGHT) else ('sit', 0, 0)
    if pose in ('sit', 'crouch'):
        gull(im, pose, *P['perch'])
    else:
        x, f = P['lift']
        gull(im, pose, x + dx, f + round(dy * P['climb']), flip=p < LIFT + 5 or LIFT + 10 <= p < LIFT + 15)
    return im


_STILL = {}


def still(art):
    """The parts that never change, without the mist: sky, mountains, the fall and the flats; and the mask of open water."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY < N, 'bc_estuary_mist', air(P))
        for M in P['hills']:
            mountain(T, M)
        waterfall(T, P['fall'])
        shrubs = (YY == P['hor']) & (vn(XX, 0 * XX, 2.4, 29) > 0.52)
        wet = flats(T, P)
        T.put(shrubs & ~wet, 'bc_estuary_wood', whole(4.5 + 2 * _hash(XX, YY, 30)))
        _STILL[art] = T, wet
    return _STILL[art]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


# The palette the pictures were approved in. It was fitted to them once; it is written down so that a change to one bear cannot shift
# a colour anywhere else. TIES holds the colours that lay between two of its entries.
PALETTE = """
    0F3340 123C46 18484B 1E5450 234550 264D55 2A6258 2B5759 31625E 31782F 357060 37565F 395E64 3B6F65 3E6768 428831 44716C 457C6D
    463A40 48806A 4A9A38 4B686F 4B6D73 4D7583 4D7C73 4E6E73 507676 507D73 517074 539732 558779 564847 567986 578A76 59838C 598979
    5A7E8A 5C8D9A 5C9074 5D8880 5D898E 5E818C 5F7D82 618485 618E91 628082 628B80 648795 64AE3A 659193 659286 659481 65A239 66564E
    678183 678B98 6898A4 699696 69997F 6A8D98 6A9486 6C969C 6D948D 6D9897 6E909A 70968D 729A9F 738E91 739E8D 739F9B 74A2AE 7597A4
    75988E 759D92 759EA1 769192 76A18A 77AD40 789AA6 78A29D 7A9B97 7AA1A2 7BA4A6 7BA59F 7C9492 7CA192 7D9FA8 7EA19A 7EA5AB 7EA6BE
    7EC23C 80A893 80ACB6 81A39B 81A5A4 82A1AA 82A898 82A9A8 82A9C0 84A8AD 859EA0 86AA96 86ACC2 86ADA8 87A69B 87A8B4 87AA9F 88ACAF
    88ADB6 8AB659 8BA2A1 8BB0B1 8BB0C4 8DADA7 8DADB6 8DB19E 8DB5BE 8EAAA5 8EB3AD 8FB3C6 90A4A1 90B0B1 90B2A4 92B0A8 92B0B8 92B3B9
    92B49E 92B6BC 93B3B3 93B6C8 96B5A4 97AEAF 97B5AB 97B8B5 98B6BB 98B9C3 98BACA 99B3A8 99BAA9 99D044 9ABEC6 9CBDCC 9DB8AC 9DBAC4
    9DBBBD 9EB9B4 9FB3B0 9FBCAF 9FBDA9 9FBDC6 A0C0CE A1BFC0 A2BCB5 A3BFC6 A4C2CF A5BBBD A5C0B2 A6B9B2 A6C8CE A7C1C0 A8BDBD A8BFB6
    A8C2C8 A8C5D0 AAC3C0 ACC5B4 ACC8D2 ADC0BE ADC4B8 ADC4C1 ADC6CA B0C6C1 B0CAD3 B1CFD2 B2C8CA B2C9BB B3C8C2 B3CBCC B4CCD4 B4DE4C
    B6CBC4 B7CDCD B8CBCB B8CDBE B8CFD6 B9CEC6 BBCECD BBD2D7 BCCCC3 BCD6D7 BED0C6 BED1CE BFD4D8 C1D2C7 C1D3CF C3D6D9 C6D6D0 C6D8DA
    C7D6C9 C7DDDC CAD9D1 CADBDA CEDBD1 CEDDDB D1E96A D2DDD1 D2DFDC D2E4E0 D5E2DC D8E4DD DCE6DE DCE9E2 E0E8DE E6EEE3 E9ECDE F4F0DE
""".split()
TIES = {'84ABB5': '87A8B4', '74A196': '759D92', '4D7E7B': '507D73', '4C8177': '507D73', '538875': '578A76', '6C998B': '6D948D', '739A97':
        '6D9897', 'ADC7C3': 'B0C6C1', '7CA692': '7CA192', '528089': '5A7E8A', 'B4C9CB': 'B3CBCC', '95B7BC': '98B6BB', 'B4C4C0': 'B3C8C2',
        'BFCEC3': 'BED0C6', 'A0BAAC': '9FBCAF', '578879': '598979'}
INKS = {c.upper() for ink in (COAT, DARK, GULL_INK) for c in ink.values()}
_NEAR = {'#' + a: '#' + b for a, b in TIES.items()}


def approved(c):
    """A colour's place in the approved palette; the bears' and gulls' own inks stay as they are."""
    if c.upper() in INKS:
        return c
    if c not in _NEAR:
        here = rgb(c)
        _NEAR[c] = '#' + min(PALETTE, key=lambda q: sum((a - b) ** 2 for a, b in zip(here, rgb(q))))
    return _NEAR[c]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): approved(hexc(im[y, x])) for y in range(N) for x in range(N)} for im in fr], 'estuary')


if __name__ == '__main__':
    skies = {'mist': [(y, pk.shade('bc_estuary_mist', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep={c for ink in (COAT, DARK, GULL_INK) for c in ink.values()})
    pk.finish(problems, code)
