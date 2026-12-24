"""willow-river-swans: a swan drifts round an eddy fast asleep, between two who are bowing to each other; Wisconsin, held for 25 January 2029, on a 64x64 LED panel.

The picture. The mouth of the Willow River at Hudson, on a clear January morning. The sky is pale gold, a wooded bluff and a paler one behind it stand bare over the far bank, and between two shelves of ice lies black open water with the light on it and a little thin mist, low and level, along its far side. Trumpeter swans, white with black bills, crowd the open patch: two large ones face each other, a grey young one floats before them, small ones lie beyond.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two swans greet each other, necks going up and down in turn. A third comes drifting between them, asleep, its neck laid along its back and its bill under a wing. Both stop, draw back their necks and make room; the one at the right helps with its breast, and the sleeper turns, drifts on toward us and out at the right. The two bow again. The grey young one has watched all this: it tucks its own bill under a wing to try it, and drifts off the other way. Meanwhile a newcomer glides in over the far ice, feet first, skids along the whole shelf and drops off its end into the water.

How the loop closes. The sleeper is in a back eddy, which takes it once round behind the swan at the right in one loop, turning it once about itself as it goes, and brings it back between the two, still asleep. The young one wakes, finds itself somewhere else and paddles back. The newcomer takes the place of the first small bird at the right, which has moved on one place, and the one before that has swum out of the picture.

The face. The bluffs stand in the outer columns, the bank lies lower and the birds are a little smaller; nothing changes at x 10-54 above row 28. The dark text pair stands on plain sky.

Facts, from written sources (a news site of the St. Croix valley, Hudson's birding guide, the federal and state wildlife services, a bird guide). Several hundred trumpeter swans have wintered at Hudson, where the outlet of the Willow River keeps the St. Croix open. A trumpeter is 1.4 to 1.6 m long and about 2 m or more across the wings; its bill is black, and the black runs to a point at the eye. Birds in their first winter are grey, with a bill partly pink and black at its base.

Sizes. The two who greet are drawn at 17 px to the metre (15.5 on the face): 21 px from breast to tail, with the head 17 px above the water. The sleeper goes from 8.5 px to the metre on the far side to 18 on the near one. The small birds are at 6.4, the newcomer about 9.

Where it departs from them. The river is much narrower than it is, the bluff nearer and barer. The young bird's bill is drawn all black. An eddy that takes a swan round in ten seconds is the tale's.

New here: `wi_goldmorning`, `wi_bluffwood`, `wi_cygnet`, `wi_swanbill`; `swan` (a small model in metres, seen from any side, awake with a neck from `NECKS` or asleep), `flock`, `adrift`, `mirror`, `rings`, `newcomer`, `bluff`, `banks`, `near_shelf`, `mist`. The other ramps and the drawing kit are those of `mendota_iceboats.py`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'willow-river-swans'
FRAMES, SPEED = 48, 200
META = {"title": "Winter Swans", "category": "nature",
        "description": "Trumpeter swans crowd a patch of open river between shelves of ice at Hudson, Wisconsin. Two are bowing to each other when a third drifts through between them, fast asleep, again and again. "
                       "#swans #wisconsin #pixelart"}
# the series' text pair for light skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'wi_goldmorning': pk.make_ramp(['#5A6EA0', '#A89AA6', '#CBAE6E', '#EACF90', '#FAE2A2', '#FFF4D0']),  # pale gold winter morning: grey blue (0-2), rose grey (2-3), dull gold (4-5), pale gold (6-8), cream at the horizon (10)
    'wi_bluffwood': pk.make_ramp(['#2A2440', '#4C4060', '#75647C', '#A08C92', '#CDB8A6', '#F4E2C0']),  # bare woods on a bluff in haze: plum shade (0-2), violet brown (3-5), rose grey (6-7), snow and sunlit twigs (8-10)
    'wi_cygnet': pk.make_ramp(['#2C2E44', '#525064', '#7C7680', '#A69C98', '#CEC2B4', '#F2E8D8']),  # a young swan in its first winter, grey brown: slate shade (0-2), ash brown (4-6), pale ash (8-10)
    'wi_swanbill': pk.make_ramp(['#08080E', '#14141E', '#2A2C3A', '#4C5262', '#868E9C', '#C8CED4']),  # a trumpeter's black bill: black (0-2), blue sheen (6-10)
    # ---- from the opener of Wisconsin, unchanged
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'wi_openwater': pk.make_ramp(['#060E1C', '#0E2034', '#1E3C54', '#4A6A7C', '#A89E88', '#F2DCA8']),
})
# drawn in quarter steps
FINE = ('wi_goldmorning', 'wi_whiteice', 'wi_openwater')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# bank: the row where the far bank meets ice and water; shelf: the ice's last column, its upper row and the row of its foot; px: pixels to the metre for the near birds, by the row of their waterline
# bow, nod: middle and waterline of the two who greet; young: the grey one; far: the waterline of the small birds
PLAN = {
    True: dict(bank=25, shelf=(47, 27, 31), left=(10.5, 46), right=(53.5, 47), young=(13, 61), far=33, px=((33, 6.4), (37, 8.5), (46, 17.0), (62, 18.5)), sky=[(0, 3.9), (10, 5.2), (18, 6.6), (25, 8.0)],
               track=dict(near=57, far=37, mid=46), crest=[(0, 8), (8, 6), (17, 8), (26, 13), (35, 19), (43, 25), (64, 27)], ridge=[(0, 14), (26, 15), (38, 16), (48, 14), (57, 15), (64, 17)], fly=22),
    False: dict(bank=33, shelf=(47, 35, 38), left=(11, 51), right=(53, 52), young=(13, 63), far=40, px=((40, 6.2), (43, 8.2), (51, 15.5), (63, 16.5)), sky=[(0, 3.8), (12, 3.95), (24, 4.6), (28, 5.8), (33, 7.4)],
                track=dict(near=60, far=43, mid=51), crest=[(0, 9), (4, 10), (8, 15), (11, 22), (17, 27), (26, 33), (64, 35)], ridge=[(0, 27), (12, 28), (26, 28), (40, 27.5), (52, 26), (56, 21), (60, 17), (64, 15)], fly=31),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


# ---- morning, bluff and banks
def sky(T, art):
    T.put(YY < N, 'wi_goldmorning', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def bluff(T, art):
    """Two wooded bluffs, the farther one paler: bare trunks stand upright on them, snow lies between, the haze thickens toward the river."""
    P = PLAN[art]
    b = P['bank']
    for far in (True, False):
        c = P['ridge'] if far else P['crest']
        x = XX[0]
        top = np.round(np.interp(x, [q for q, _ in c], [q for _, q in c]) + 1.7 * (vn(x / 1.8, 0 * x, 1.0, 3 + far) - .5))
        on = (YY >= top) & (YY < b)
        deep = np.clip((YY - top) / np.maximum(5, b - top), 0, 1)
        trunk = _hash(XX, np.floor((YY + 3 * _hash(XX, 0 * YY, 8)) / 5), 5)
        lit = vn(XX / 7.0 + .25 * YY, YY / 9.0, 1.0, 6)
        T.put(on, 'wi_bluffwood', whole(((5.9 if art else 5.0) if far else 3.1) + (1.0 if far else 2.4) * deep + (.8 if far else 1.7) * (trunk - .5) + (1.0 if far else 2.0) * (lit - .5), 2))
        if not far:
            snow = (vn(XX / 3.4 + .9 * YY, YY / 1.3, 1.0, 9) > .70) & (deep > .3) & (trunk > .3)
            T.put(on & snow, 'wi_bluffwood', 7.6)
        T.put((YY == top) & (YY < b), 'wi_bluffwood', 7.2 if far else 5.4)


TREES = {True: [(57, 0), (50, 1), (3, 1)], False: [(59, 0), (3, 1)]}
TREE = [['....t......t.', '.t..t...t..t.', '..t.tt..t.t..', 't..t.t.t..t.t', '.t.tt.tt.t.t.', '..ttt.t.tt.t.', '...tt.t.t.t..', '.t..ttttt.t..', '..tt.ttt.t...', '....tttt.....', '.....tT......', '.....tT......', '.....tT......', '.....tT......', '....ttT......', '....tTT......'],
        ['...t.....', 't..t..t..', '.t.tt.t.t', '..tt.t.t.', '.t.ttt.t.', '..t.tt.t.', '...ttt...', '....tT...', '....tT...', '....tT...', '...ttT...']]


def trees(T, art):
    for x, kind in TREES[art]:
        T.sprite(TREE[kind], x - 5, PLAN[art]['bank'] + 1, dict(t=('wi_bluffwood', 1.6), T=('wi_bluffwood', 4.6)))


def banks(T, art):
    """Snow on the far bank, and before it the shelf of ice the river has left standing: pale above, a cut blue edge below."""
    P = PLAN[art]
    b = P['bank']
    end, top, foot = P['shelf']
    line = b + np.round(1.2 * vn(XX / 7.0, 0 * YY, 1.0, 21) - .4)
    T.put((YY >= line) & (YY < top + 1), 'wi_whiteice', whole(4.2 + 1.5 * vn(XX / 6.0, YY / 1.2, 1.0, 22) - .02 * XX, 2))
    edge = end + np.round(1.5 * (vn(YY * 1.3, 0 * XX, 1.0, 24) - .5)) - 2 * np.maximum(0, YY - foot + 1)
    front = foot - np.round(1.4 * vn(XX / 5.0, 0 * YY, 1.0, 26))
    ice = (YY >= top) & (YY <= front) & (XX <= edge)
    T.put(ice, 'wi_whiteice', whole((3.7 if art else 3.2) + .9 * vn(XX / 8.0, YY / .9, 1.0, 23), 2))
    T.put(ice & ((YY == front) | (XX >= edge - 0)), 'wi_whiteice', 1.6)


def near_shelf(T, art):
    """The corner of the near shelf, low at the right, with snow on it."""
    top = np.interp(XX, [40, 46, 52, 64], [65, 62.6, 61, 59.6] if art else [66, 64, 62.6, 61.4]) + .8 * vn(XX / 3.0, 0 * YY, 1.0, 31)
    top = np.round(top)
    T.put((YY >= top) & (XX > 40), 'wi_whiteice', 3.4)
    T.put((YY == top) & (XX > 40), 'wi_whiteice', 6.0)


# ---- the river
def water(T, art, p):
    """Black open water: the gold sky lies on it far off, in level strokes that thin out toward us."""
    P = PLAN[art]
    b = P['bank'] + 2
    d = (YY - b) / (N - b)
    on = YY >= b
    a = vn(XX / 6.5 + 1.2 * np.sin(2 * np.pi * p / BEATS + YY * .9), YY / .95, 1.0, 41)
    glow = np.interp(d, [0, .12, .3, .55, 1], [8.0, 7.0, 5.0, 3.3, 2.4])
    mid = np.exp(-((XX - 36) / 22.0) ** 2)
    T.put(on, 'wi_openwater', whole(glow + (1.8 - .8 * d) * (a - .5) * (.6 + .6 * mid) + .5 * mid - .3, 4))


def mist(im, art, p):
    """Thin gold mist, low and level over the far water: long veils with torn ends that creep along and never climb into columns."""
    b = PLAN[art]['shelf'][2]
    for y, deep, k, way, seed in MIST:
        u = (XX + way * N * p / BEATS) % N / N * 6
        n = _hash_ring(u, 6, seed)
        a = np.clip(n * 2.4 - .75, 0, 1) * np.clip(1.3 - np.abs(YY - b - y - .7 * np.sin(u * np.pi / 3 + seed)) / deep, 0, 1) * k * (YY > b - 9)
        a = np.round(a * 6)[..., None] / 6
        im[:] = im * (1 - a) + np.array(rgb('#FBE6B8')) * a


MIST = [(-3.5, 2.6, .85, -1, 55), (.8, 1.8, .85, 1, 51), (4.5, 1.2, .62, -1, 57), (8.5, .9, .40, 1, 53)]


def _hash_ring(u, n, seed):
    """Smooth noise along a ring of n cells."""
    i = np.floor(u)
    t = u - i
    t = t * t * (3 - 2 * t)
    return _hash(i % n, 0 * i, seed) * (1 - t) + _hash((i + 1) % n, 0 * i, seed) * t


# ---- a swan as a small model in metres: forward, to its left, up; the water is at 0
def curve3(pts, n=15):
    """Points along a smooth line through pts."""
    q = np.array([2 * np.array(pts[0]) - pts[1], *pts, 2 * np.array(pts[-1]) - pts[-2]], float)
    out = []
    for s in np.linspace(0, len(pts) - 1, n):
        i = min(int(s), len(pts) - 2)
        t = s - i
        a, b, c, d = q[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


# the neck as (forward, up), the last point the middle of the head; then where the bill points, up or down
NECKS = {'tall': ([(.40, .20), (.47, .40), (.40, .66), (.42, .88), (.50, .99)], -.05),
         'mid': ([(.40, .20), (.50, .38), (.42, .58), (.45, .76), (.55, .85)], -.10),
         'low': ([(.40, .20), (.54, .34), (.55, .52), (.64, .64), (.76, .66)], -.22),
         'bow': ([(.40, .20), (.58, .32), (.70, .44), (.82, .46), (.93, .39)], -.45),
         'back': ([(.38, .20), (.42, .40), (.29, .60), (.28, .82), (.37, .94)], -.12),
         'down': ([(.40, .20), (.50, .42), (.48, .64), (.55, .76), (.66, .72)], -.60)}
BODY = [((0, 0, .12), (.47, .25, .23), 0), ((.28, 0, .12), (.25, .21, .21), 0), ((-.36, 0, .20), (.28, .17, .13), -.20), ((-.62, 0, .29), (.17, .09, .045), -.30)]
WINGS = [((-.10, .16, .25), (.43, .10, .15), -.12), ((-.10, -.16, .25), (.43, .10, .15), -.12)]
TILT = .27
SUN = np.array([-.74, .30, .60])                                              # right, toward us, up


def swan(T, x, y, px, yaw, neck, ramp='wi_swan', dim=0.0):
    """One bird at column x with its waterline on row y. yaw: 0 looks to the right, 90 toward us, 180 to the left. neck: a name from NECKS, two names and a share between, or None: asleep, neck laid back and the bill under a wing."""
    a = np.radians(yaw)
    fwd, left = np.array([np.cos(a), np.sin(a), 0]), np.array([np.sin(a), -np.cos(a), 0])      # in (right, toward us, up)
    parts = [(c, r, t, 0) for c, r, t in BODY] + [(c, r, t, 1) for c, r, t in WINGS]
    thin = .95 / px
    if neck is None:
        line = curve3([(.40, 0, .20), (.45, 0, .36), (.30, .02, .47), (.12, .05, .47), (-.02, .07, .45)])
        size = np.interp(np.linspace(0, 1, len(line)), [0, .3, 1], [.13, .085, .075])
        parts += [((-.07, .08, .455), (.12, .075, .075), .25, 2)]
        bill = [(-.17, .09, .43), (-.22, .10, .41)]
        eye = (-.10, .135, .49)
    else:
        if isinstance(neck, str):
            neck = (neck, neck, 0)
        (n0, d0), (n1, d1), k = NECKS[neck[0]], NECKS[neck[1]], neck[2]
        pts = np.array(n0) * (1 - k) + np.array(n1) * k
        dip = d0 * (1 - k) + d1 * k
        line = curve3([(u, 0, z) for u, z in pts])
        size = np.interp(np.linspace(0, 1, len(line)), [0, .25, 1], [.13, .08, .06])
        hu, hz = pts[-1]
        parts += [((hu + .02, 0, hz), (.115, .07, .075), -dip * .8, 2)]
        bill = [(hu + s * np.cos(dip), 0, hz - .015 + s * np.sin(dip)) for s in (.13, .18, .23, .27)]
        eye = (hu + .05, .06, hz + .025)
    parts += [(tuple(c), (max(r, thin),) * 3, 0, 2) for c, r in zip(line, size)]
    S = 4                                                                      # samples a side
    x0, y0, w, h = int(x - 1.3 * px) - 1, int(y - 1.4 * px) - 1, int(2.6 * px) + 3, int(1.9 * px) + 3
    gx, gy = np.meshgrid((np.arange(w * S) + .5) / S + x0 - .5, (np.arange(h * S) + .5) / S + y0 - .5)
    sx, sy = (gx - x) / px, -(gy - y) / px
    ct, st = np.cos(TILT), np.sin(TILT)
    # a ray: origin sx along right, sy along the screen's up; it runs away from us and down
    up, ray = np.array([0, -st, ct]), np.array([0, -ct, -st])
    O = sx[..., None] * np.array([1., 0, 0]) + sy[..., None] * up
    best, mat, lit = np.full(sx.shape, 1e9), np.full(sx.shape, -1), np.zeros(sx.shape)
    for c, r, t, m in parts:
        C = c[0] * fwd + c[1] * left + np.array([0, 0, c[2]])
        e0, e2 = np.cos(t) * fwd - np.array([0, 0, np.sin(t)]), np.sin(t) * fwd + np.array([0, 0, np.cos(t)])
        B = np.stack([e0 / r[0], left / r[1], e2 / r[2]])
        o, v = (O - C) @ B.T, B @ ray
        qa, qb, qc = v @ v, o @ v, (o * o).sum(-1) - 1
        D = qb * qb - qa * qc
        hit = D > 0
        s = np.where(hit, (-qb - np.sqrt(np.maximum(D, 0))) / qa, 1e9)
        z = O[..., 2] + s * ray[2]
        hit &= (z > 0) & (s < best)
        n = (o + s[..., None] * v) @ B
        n /= np.maximum(1e-9, np.linalg.norm(n, axis=-1))[..., None]
        best[hit], mat[hit], lit[hit] = s[hit], m, (n @ (SUN / np.linalg.norm(SUN)))[hit]
    grid = lambda q: q.reshape(h, S, w, S)
    on = grid((mat >= 0).astype(float)).mean((1, 3))
    tone = grid(np.where(mat >= 0, 4.6 + 5.0 * np.clip(lit, -.6, 1) - 1.3 * (mat == 0), 0)).mean((1, 3)) / np.maximum(on, 1e-9)
    kind = np.where(on >= .5, np.array([grid((mat == m).astype(float)).mean((1, 3)) for m in (0, 1, 2)]).argmax(0), -1)
    if px > 8:                                                                 # a crease of shade where a wing lies on the flank, and round a neck that lies on the back
        above = np.vstack([np.full((1, w), -1), kind[:-1]])
        tone -= 1.6 * ((kind == 0) & (above == 1)) + (2.6 if neck is None else 1.0) * ((kind != 2) & (kind >= 0) & (above == 2))
        if neck is None:
            for q in (np.hstack([np.full((h, 1), -1), kind[:, :-1]]), np.hstack([kind[:, 1:], np.full((h, 1), -1)])):
                tone -= 1.8 * ((kind != 2) & (kind >= 0) & (q == 2) & (above != 2))
            tone += .9 * (kind == 2)
    # no lone pixel on the back or at the side of the neck, no pinhole between neck and wing
    side = np.hstack([np.zeros((h, 1), int), (on >= .5)[:, :-1]]) + np.hstack([(on >= .5)[:, 1:], np.zeros((h, 1), int)])
    pile = np.vstack([np.zeros((1, w), int), (on >= .5)[:-1]]) + np.vstack([(on >= .5)[1:], np.zeros((1, w), int)])
    on[(on >= .5) & (((side == 0) & (pile == 1) & (kind != 2)) | ((side == 1) & (pile == 0) & (kind == 2)))] = 0
    hole = (on < .5) & (side + pile == 4)
    on[hole], tone[hole] = 1, 3.5
    full = np.zeros((N, N), bool)
    for j in range(h):
        for i in range(w):
            if on[j, i] >= .5 and 0 <= x0 + i < N and 0 <= y0 + j < N:
                T.dot(x0 + i, y0 + j, ramp, whole(tone[j, i] - dim, 1))
                full[y0 + j, x0 + i] = True

    def place(q):
        P3 = q[0] * fwd + q[1] * left + np.array([0, 0, q[2]])
        return x + px * P3[0], y - px * (P3 @ up)
    u, v = place(eye)
    if neck is None:                                                           # the root of the bill peeps out from under the wing
        a, b = place(bill[0])
        u, v = round(u), round(v)
        way = int(np.sign(round(a) - u))
        T.dot(u, v, 'wi_swanbill', .5)
        T.dot(u + way, v + (way == 0), 'wi_swanbill', 1.0)
        if px > 12 and way:
            T.dot(u + way, v + 1, 'wi_swanbill', 1.4)
        return full
    a, b = place(bill[-1] if px > 12 else bill[1])
    way = np.sign(round(a) - round(u)) or 1
    for i in range(1, abs(round(a) - round(u)) + 1):
        c, k = round(u) + way * i, round(v)
        if px > 12:                                                            # black from the eye down to the bill, and the bill deep at its root
            if i == 1:
                T.dot(c, k, 'wi_swanbill', 1.0)
            T.dot(c, k + 1 + (i > 2 and dip < -.2), 'wi_swanbill', 1.0)
        else:
            T.dot(c, k, 'wi_swanbill', 1.0)
    T.dot(u, v, 'wi_swanbill', .5)
    return full


# ---- one that comes in to land: gliding, braking, sitting back on the ice, tipping over its edge
GLIDE = ['..ww..............', '..www.............', '...wwwW...........', '.s..wwwW..........', '.ss..wwwW......WW.', '..sss.wwWW...WWWWkk', '....ssWWWWWWWWW....', '.wwWWWWWWWWWW.....', 'wwwwWWWWWWw.......', '.....wwwkkk.......', '...........kk.....']
BRAKE = ['...ww.............', '...www............', '....wwW......WW...', '..s..wwW.....WWkk.', '..ss.wwwW....W....', '...ss.wwWW...W....', '....sswwWW..WW....', '.....WWWWWWWWW....', '....WWWWWWWWW.....', '...wWWWWWWWw......', '..ww..wwwww.ff....', '............fff...']
SKID = ['.....ww...........', '...wwww......WW...', '..swwwwW.....WWkk.', '...swwwWW....W....', '....swwWW...WW....', '....WWWWWWWWWW....', '...WWWWWWWWWW.....', '.wwwwWWWWWWw......', '....wwwwwwf.fff...']
PLOP = ['...ww.......WW...', '..wwwwW.....WWkk.', '...swwWW...WW....', '..WWWWWWWWWWW....', '.wwWWWWWWWWW.....']
WHITE = dict(W=('wi_swan', 8.4), w=('wi_swan', 5.8), s=('wi_swan', 3.0), k=('wi_swanbill', 1.0), f=('wi_swanbill', 4.0))
# pose: drawing, column of its tail, rows its feet are above the ice
LANDS = {15: (GLIDE, -13, 7), 16: (GLIDE, -8, 5), 17: (GLIDE, -4, 4), 18: (BRAKE, 0, 1), 19: (BRAKE, 4, 0), 20: (SKID, 9, 0), 21: (SKID, 13, 0), 22: (SKID, 17, 0), 23: (SKID, 21, 0), 24: (SKID, 25, 0), 25: (BRAKE, 30, 0), 26: (PLOP, 42, -3)}


def newcomer(T, art, p):
    if p in LANDS:
        rows, x, up = LANDS[p]
        ice = ice_row(art)
        if rows is BRAKE and not art:                                          # below the clock's box
            rows, up = rows[2:], 0
        T.sprite(rows, x, ice - (up if art else min(up, 3 if x > -6 else 4)), WHITE)
        if rows is SKID:                                                       # ice dust before the feet, two grooves behind
            for dx, dy in ((15, 0), (16, -1), (18, -1)):
                T.dot(x + dx, ice + dy, 'wi_whiteice', 7.4)
    for a, b in ((20, 14), (21, 19), (22, 24), (23, 28), (24, 32)):
        if a < p < a + 7:
            T.put(box(b - 5, ice_row(art), b, ice_row(art)) & T.isa('wi_whiteice'), 'wi_whiteice', 5.6 if p < a + 4 else 4.8)


def ice_row(art):
    return PLAN[art]['shelf'][1] + 2


# ---- the tale
# the sleeper: column, how far round the eddy (0 the far side, 1 the near side), heading
SLEEP = {0: (31, 0, 210), 4: (33, .30, 170), 6: (33, .47, 142), 9: (33, .50, 132), 10: (32, .54, 112), 11: (32, .60, 74), 12: (34, .68, 50), 15: (40.5, .92, 20), 23: (58, 1.0, -28), 24: (60, 1.0, -30), 25: (65, .95, -45), 26: (71, .78, -70), 27: (74, .30, -136), 28: (57.5, .08, -138), 29: (50, .02, -140), 31: (36, 0, -148), 32: (31, 0, -150)}
# the two who greet: neck (two poses and a share) and columns to the right of their place
LEFT = {0: 'tall', 1: 'mid', 3: 'tall', 6: 'back', 7: ('back', -1), 8: ('back', -2), 11: ('back', -1), 12: 'tall', 17: 'mid', 19: 'low', 22: 'mid', 30: 'tall'}
RIGHT = {0: 'mid', 2: 'tall', 4: 'mid', 5: 'tall', 7: 'back', 8: ('back', 1), 9: ('mid', 0), 10: ('mid', -2), 11: ('mid', -3), 14: ('mid', -1), 16: 'mid', 18: 'tall', 24: 'low', 27: 'mid', 28: 'tall', 31: 'tall'}
# the grey young one: neck, columns to the right of its place, heading
YOUNG = {0: ('mid', 0, 15), 5: ('tall', 0, 15), 13: ('mid', 0, 12), 15: ('back', 0, 12), 16: (None, 0, 12), 20: (None, -1, 22), 23: (None, -2, 32), 27: (None, -6, 48), 28: ('back', -7, 48), 29: ('mid', -5, 35), 30: ('mid', -3, 22), 31: ('mid', -1, 15)}
# small birds beyond: column at pose 0 and at pose 32, neck, heading; the one that lands takes the first one's place, and the first one the second's
BEYOND = [(2, 2, 0), (11, 11, 0), (51, 61, 0), (61, 71, 0)]


def scale_at(art, y):
    return float(np.interp(y, [a for a, _ in PLAN[art]['px']], [b for _, b in PLAN[art]['px']]))


def adrift(art, p):
    """Where the sleeper lies: column, waterline, heading."""
    q = sorted(SLEEP)
    x, d, yaw = (np.interp(p, q, [SLEEP[k][i] for k in q]) for i in range(3))
    t = PLAN[art]['track']
    return x, np.interp(d, [0, .5, 1], [t['far'], t['mid'], t['near']]), yaw


def flock(art, p):
    """Every bird on the water at a pose: column, waterline, pixels to the metre, heading, neck, ramp."""
    P = PLAN[art]
    x, y, yaw = adrift(art, p)
    out = [(x, round(y), scale_at(art, y), yaw, None, 'wi_swan')]
    for table, (x, y), yaw in ((LEFT, P['left'], 8), (RIGHT, P['right'], 172)):
        n = at_pose(table, p)
        n, dx = n if isinstance(n, tuple) else (n, 0)
        out.append((x + dx, y, scale_at(art, y), yaw, n, 'wi_swan'))
    x, y = P['young']
    n, dx, yaw = at_pose(YOUNG, p)
    out.append((x + dx, y, .82 * scale_at(art, y), yaw, n, 'wi_cygnet'))
    f = P['far']
    small = scale_at(art, f)
    go = float(np.clip((p - 22) / 4, 0, 1))
    for i, (a, b, yaw) in enumerate(BEYOND):
        n = ('tall', 'mid', 'tall', 'mid')[(p // 2 + 2 * i) % 4] if i < 2 else 'tall' if i == 2 else 'mid'
        out.append((round(a + (b - a) * go), f + 2 * (i == 0), small, yaw, n, 'wi_swan'))
    if p >= 27:
        out.append((50 + (p > 28), f, small, 0, 'tall', 'wi_swan'))
    return sorted(out, key=lambda b: b[1])


def mirror(im, on, y, px, p):
    """What the water gives back of a bird: a few broken level strokes under its body, fainter downward, never its neck."""
    deep = int(round(px * .34))
    for k in range(1, deep + 1):
        r, src = y + k, y - int(round(k * .8))
        if not (0 <= r < N and 0 <= src < N):
            continue
        row = shifted(on, int(round(1.3 * np.sin(k * 2.1 + 2 * np.pi * p / BEATS * 2))), 0)[src]
        keep = row & (vn(XX[0] / 3.1, k * 1.7 + 0 * XX[0], 1.0, 71) > .22 + .30 * k / deep)
        a = .46 * (1 - .75 * k / deep)
        im[r][keep] = im[r][keep] * (1 - a) + np.array(rgb('#C8CCD6')) * a


def rings(T, art, p):
    """Rings on the water: round the sleeper when it has been pushed, and where the newcomer dropped off the ice."""
    x, y, _ = adrift(art, p)
    for start, cx, cy, big in ((10, x, y, 1.0), (26, 50, PLAN[art]['far'], .55)):
        k = p - start
        if 0 <= k < 5:
            r = (7 + 2.6 * k) * big
            q = np.hypot(XX - cx, (YY - cy) * 3.2)
            T.put((np.abs(q - r) < 1.5) & (np.abs(XX - cx) < r * .86) & T.isa('wi_openwater'), 'wi_openwater', 5.6 - .4 * k)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    bluff(T, art)
    trees(T, art)
    water(T, art, p)
    banks(T, art)
    rings(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, art, p)
    ice = Tones()
    ice.names, ice.name, ice.step = T.names, np.where(T.isa('wi_whiteice') & (YY < PLAN[art]['shelf'][2] + 1), T.name, -1), T.step.copy()
    newcomer(ice, art, p)
    ice.lay(im)
    for x, y, px, yaw, neck, ramp in flock(art, p):
        T = Tones()
        on = swan(T, x, y, px, yaw, neck, ramp)
        mirror(im, on, y, px, p)
        T.lay(im)
    T = Tones()
    near_shelf(T, art)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the swans on the river')


if __name__ == '__main__':
    skies = {'gold morning': [(y, pk.shade('wi_goldmorning', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
