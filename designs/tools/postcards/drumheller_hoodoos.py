"""drumheller-hoodoos: short sandstone pillars under wide flat caps in striped badlands at sunset, for the Alberta series on a 64x64 LED panel.

The picture. The last sun comes in low from the right over the badlands near Drumheller. A group of hoodoos of unlike height and girth stands on a low bank of brown clay: pale cream sandstone, thick and flared at the base, each with a
dark slab of harder rock lying across its top and jutting out over it. Their left sides are grey-blue, and their long shade lies to the left. Behind them run low hills whose cream, grey-violet and rust beds are level from one hill to
the next. In front, on clay already in the evening shade, a prickly pear is in yellow flower and a cottontail sits up. Cliff swallows turn over the hills in a clear sky that goes from blue through rose to gold. The rocks are invented.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cottontail drops to all fours and goes to the prickly pear in three hops, nibbles the grass beside it, looks round, comes back in three hops, turns and sits up as
before. The swallows swing round once, and the edge of the valley's shade climbs the feet of the rocks a little and sinks again.

The face. The tall hoodoo stands in the left column and the others stay low, so the clock has plain sky. Nothing at x 10-54 above row 28 changes.

hoodoo() draws one pillar from hand-laid edges, hills() the striped hills, cactus() the prickly pear, rabbit() and swallows() the animals. PLAN holds the places for both versions.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'drumheller-hoodoos'
FRAMES, SPEED = 48, 200
META = {"title": "Drumheller Hoodoos", "category": "nature",
        "description": "Sandstone hoodoos with wide flat caps stand in the striped badlands near Drumheller, Alberta, at sunset, while a cottontail hops to a prickly pear in flower and swallows circle. "
                       "#alberta #badlands #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')

# Ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- from the opener of the series (moraine_lake_canoes.py)
    # badlands clay, buff: violet (0-1), mauve brown (2-3), tan (4-5), buff (6-7), cream (8-10)
    'ab_clay': pk.make_ramp(['#4A3A72', '#86608A', '#C8927E', '#EEC08A', '#FFE0AE', '#FFF6DA']),
    # badlands clay, grey bentonite: indigo (0-1), slate violet (2-4), grey lilac (5-7), pale (8-10)
    'ab_bentonite': pk.make_ramp(['#242452', '#48487E', '#7674A6', '#A8A2C4', '#D8CEDC', '#FCF0EA']),
    # ironstone beds: wine (0-1), maroon (2-3), rust (4-5), terracotta (6-7), apricot (8-10)
    'ab_iron': pk.make_ramp(['#34163C', '#6C2C46', '#A84C42', '#DA7C50', '#F8B47E', '#FFE6C0']),
    # prairie grass: teal shade (0-1), green (2-3), sage gold (4-5), straw gold (6-7), pale straw (8-10)
    'ab_grass': pk.make_ramp(['#16505C', '#347C54', '#82A654', '#CCC464', '#F4E08C', '#FFF8C8']),
    # yellow: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # night blue for the birds: ink (0-1), deep blue (2-4), blue (5-6), lilac blue (7-8), star cream (9-10)
    'ab_night': pk.make_ramp(['#040A28', '#081B4C', '#133876', '#3456A4', '#8C96D2', '#FFF4DE']),
    # ---- this picture's own
    # sunset after a clear day: blue (0-2), cornflower (3), lilac (4), rose (5-6), peach (7), gold (8-9), pale gold (10)
    'ab_hoodoo_sky': pk.make_ramp(['#3474D4', '#6CA2EC', '#B4A8E4', '#FA9CA4', '#FFBE6E', '#FFE89C']),
    # pale sandstone: blue violet (0-1), grey blue (2-3), lilac grey (4-5), warm stone (6), gold cream (7-8), pale cream (9-10)
    'ab_hoodoo_stone': pk.make_ramp(['#34386E', '#5E6CA2', '#969CC0', '#E2C4AE', '#FFE4A8', '#FFF8D8']),
    # the caps and the hard brown beds: ink plum (0-1), dark brown (2-3), brown (4-5), ochre brown (6-7), amber (8-10)
    'ab_hoodoo_cap': pk.make_ramp(['#24163A', '#44263C', '#70403E', '#A86844', '#E2A25C', '#FFDC9C']),
    # the clay near us in the evening's shade: violet (0-1), plum brown (2-3), dusty rose brown (4-5), tan (6-7), cream (8-10)
    'ab_hoodoo_ground': pk.make_ramp(['#2E2650', '#5C4062', '#8C6068', '#C08E78', '#EEC8A0', '#FFE8C4']),
    # prickly pear: ink teal (0-1), blue green (2-3), green (4-5), sunlit (6-8), pale (9-10)
    'ab_hoodoo_pear': pk.make_ramp(['#12284C', '#1C565C', '#3C8C62', '#86BC64', '#D2E288', '#FAF8CC']),
    # cottontail: plum (0-1), umber (2-3), grey brown (4-5), tan (6-7), pale (8), white (9-10)
    'ab_hoodoo_rabbit': pk.make_ramp(['#22183A', '#553C48', '#906C5C', '#C89E76', '#F4D8AC', '#FFFCF0']),
})
FINE = ('ab_hoodoo_sky',)                # ramps laid in quarter steps; the others in half steps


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='ab_hoodoo_sky'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- rock

def hills(T, P):
    """The striped hills, far ones first: each rank a haze, a hand-laid skyline and its spurs, (row the spur starts at, column of its crest there, columns the crest moves per row, column of the gully on its right, columns that moves per row).
    The face between a crest and its gully is sunny, the rest is in shade. The beds are counted by panel row, so they run level through all the hills."""
    edges = np.cumsum([0] + [b[0] for b in BEDS])
    bed = np.clip(np.searchsorted(edges, np.mod(YY - P['bed0'], edges[-1]), side='right') - 1, 0, len(BEDS) - 1)
    lit, dark = np.array([b[2] for b in BEDS], float)[bed], np.array([b[3] for b in BEDS], float)[bed]
    for haze, line, spurs in P['hills']:
        top = np.round(np.interp(XX, [q[0] for q in line], [q[1] for q in line]))
        on = YY >= top
        s = dark.copy()
        for y, c, dc, g, dg in spurs:
            w = 1.5 * (vn(YY, 0 * YY + c, 2.0, 3) - 0.5)
            a, z = c + dc * (YY - y) + w, g + dg * (YY - y) + w
            s = np.where((YY >= y) & (XX >= a) & (XX <= z), np.where(XX < a + 1, (lit + dark) / 2, lit), s)
        s = s * (1 - haze) + 5.6 * haze
        for name in ('ab_clay', 'ab_bentonite', 'ab_iron'):
            T.put(on & np.array([b[1] == name for b in BEDS])[bed], name, whole(s, 1))


def steps_at(rows, y, k):
    """Value k of the last hand-laid row at or above y: edges that stand straight and then step."""
    for q in rows[::-1]:
        if y >= q[0]:
            return q[k]
    return rows[0][k]


def hoodoo(T, H):
    """One pillar of sandstone and its cap. edge: (row, left, right) steps from the neck down to `base`; ribs: (share of the width from the left, tone) of its upright faces, so that they fan out with the foot; cracks: (share, first row, last
    row); bands: rows of a faint level bed, (row, from share, to share); slabs: the cap, corners of flat broken slabs, each with its light, the lowest first."""
    top = H['edge'][0][0]
    for y in range(top, H['base'] + 1):
        a, b = steps_at(H['edge'], y, 1), steps_at(H['edge'], y, 2)
        jog = 0.07 * (_hash((y + H['seed']) // 4, H['seed'], 2) - 0.5)
        for x in range(a, b + 1):
            u = (x - a + 0.5) / (b - a + 1)
            t = [v for q, v in H['ribs'] if u >= q + (jog if q else 0)][-1]
            for y1, q0, q1 in H['bands']:
                if y == y1 and q0 <= u <= q1:
                    t -= 0.9
            if y == top or (y == top + 1 and u < 0.72):                     # the cap's shadow on the neck
                t = min(t, 1.2 if u < 0.6 else 2.6)
            T.dot(x, y, 'ab_hoodoo_stone', t)
    for q, y0, y1 in H['cracks']:
        for y in range(y0, y1 + 1):
            a, b = steps_at(H['edge'], y, 1), steps_at(H['edge'], y, 2)
            x = a + int(q * (b - a + 1))
            T.dot(x, y, 'ab_hoodoo_stone', 4.4 if T.step[y, x] > 5.5 else 1.4)
    for light, pts in H['slabs']:
        on = poly(pts)
        left, right = min(q[0] for q in pts), max(q[0] for q in pts)
        for x in range(N):
            ys = np.nonzero(on[:, x])[0]
            for d, y in enumerate(ys):
                t = (6.2, 4.6, 2.8, 4.2, 3.2)[min(d, 4)]                    # a lit top, a face with one dark bedding line, and a dark underside
                if d and d == len(ys) - 1:
                    t = 1.6
                if x > right - 4:
                    t += 2.6 if d < len(ys) - 1 else 1.6                    # the broken end toward the sun
                elif x < left + 4:
                    t -= 1.2
                T.dot(x, y, 'ab_hoodoo_cap', t + light)
    for x, y0, y1 in H['joints']:
        for y in range(y0, y1 + 1):
            if T.name[y, x] == T.index('ab_hoodoo_cap'):
                T.dot(x, y, 'ab_hoodoo_cap', 1.4)


CLAY = ((2, 'ab_hoodoo_ground', 6.2, 3.0), (1, 'ab_hoodoo_cap', 5.6, 3.0), (1, 'ab_hoodoo_ground', 5.6, 2.6), (1, 'ab_iron', 4.8, 2.6), (2, 'ab_hoodoo_ground', 6.0, 2.8), (1, 'ab_hoodoo_cap', 6.0, 3.2))      # the bank's beds: rows deep, ramp, in the sun, in shade


def bank(T, P):
    """The bank of brown clay the hoodoos stand on, rising to the foot of each. Its beds are thin and level; folds: (crest, gully) columns, sunny from a crest to the gully on its right, shaded from there to the next crest."""
    top = np.round(np.interp(XX, [q[0] for q in P['bank']], [q[1] for q in P['bank']]))
    on = YY >= top
    edges = np.cumsum([0] + [b[0] for b in CLAY])
    at = YY + np.round(1.2 * (vn(XX, 0 * XX, 9.0, 6) - 0.5))
    bed = np.clip(np.searchsorted(edges, np.mod(at, edges[-1]), side='right') - 1, 0, len(CLAY) - 1)
    sun = np.zeros((N, N), bool)
    for crest, gully in P['folds']:
        d = YY - P['bank'][0][1]
        w = 1.8 * (vn(YY, 0 * YY + crest, 2.0, 3) - 0.5)
        sun |= (XX >= crest + 0.30 * d + w) & (XX <= gully + 0.15 * d + w)
    s = np.where(sun, np.array([b[2] for b in CLAY], float)[bed], np.array([b[3] for b in CLAY], float)[bed])
    for name in ('ab_hoodoo_ground', 'ab_hoodoo_cap', 'ab_iron'):
        T.put(on & np.array([b[1] == name for b in CLAY])[bed], name, s)


def near_ground(T, P):
    """The clay near us, already in the evening's shade, with a few flat stones."""
    top = np.round(np.interp(XX, [q[0] for q in P['near']], [q[1] for q in P['near']]))
    d = YY - top
    n = vn(XX / 2.4 + 0.5 * YY, YY, 2.0, 4)
    T.put(d >= 0, 'ab_hoodoo_ground', np.where(d < 1, 3.8, np.select([n > 0.70, n < 0.22], [3.2, 2.0], 2.6) - 0.04 * d))
    for x, y, w in P['stones']:
        for i in range(w):
            T.dot(x + i, y, 'ab_hoodoo_ground', 4.4 if i < w - 1 else 6.4)
            T.dot(x + i - 1, y + 1, 'ab_hoodoo_ground', 1.4)


def tuft(T, x, foot, blades, light=0.0):
    """A tuft of grass: blades as (column at the foot, height, columns it leans at the tip)."""
    for c, h, lean in blades:
        for j in range(h):
            T.dot(x + c + math.floor(lean * (j / max(1, h - 1)) ** 1.6 + 0.5), foot - j, 'ab_grass', (2.0 if j == 0 else 4.0 if j < h - 1 else 6.0) + light)


def cactus(T, x, foot):
    """A low prickly pear: flat oval pads, each (column, row, half width, half height, lean), the far ones first, a dark line where one stands before another, pale tufts of spines in slanting rows, and flowers on the rims."""
    green = np.zeros((N, N), bool)
    for cx, cy, a, b, lean in PADS:
        u, v = XX - x - cx, YY - foot - cy
        c, s = math.cos(math.radians(lean)), math.sin(math.radians(lean))
        p, q = (u * c + v * s) / a, (-u * s + v * c) / b
        p = p * (1 + 0.18 * q)                                              # a little narrower at the foot
        on = np.hypot(p, q) < 1
        T.put((np.hypot(p * a / (a + 1.0), q * b / (b + 1.0)) < 1) & green, 'ab_hoodoo_pear', 1.2)
        T.put(on, 'ab_hoodoo_pear', np.where(p - 0.35 * q > 0.62, 7.4, np.where(p - 0.3 * q > -0.35, 5.4, 3.6)))
        i, j = np.round(u - 0.5 * v), np.round(v)
        T.put(on & (np.hypot(p, q) < 0.72) & (np.mod(i, 3) == 0) & (np.mod(j, 2) == 0), 'ab_hoodoo_pear', 8.4)
        green |= on
    for q in BLOOMS:
        T.sprite(BLOOM[q[2]], x + q[0], foot + q[1], BLOOM_INK)


def rabbit(T, foot, p):
    """The cottontail at a pose. STORY gives its column, drawing and which way it faces; in the air it is two rows up, over its shadow. The sun stays on the right, so its lit side changes as it turns."""
    x, pose, left = STORY[p]
    rows = RABBIT[pose]
    x0 = x - len(rows[0]) // 2 + (1 if left else 0)
    if pose == 'leap':
        for i in range(2, 9):
            T.dot(x0 + i, foot, 'ab_hoodoo_ground', 1.2)
    T.sprite(rows, x0, foot - (2 if pose == 'leap' else 0), RABBIT_LEFT if left else RABBIT_RIGHT, flip=left)


def evening(T, P, p):
    """The edge of the valley's shade on the rocks: it climbs to `climb` rows above its resting row and sinks again. Every sunny tone goes down its own ramp, through a half-shade three rows deep."""
    edge = P['shade'] - P['climb'] * 0.5 * (1 - math.cos(2 * math.pi * p / BEATS)) + 1.6 * (vn(XX, 0 * XX, 5.0, 8) - 0.5)
    deep = np.clip((YY - edge) / 3.0, 0, 1)
    for name in ('ab_hoodoo_stone', 'ab_hoodoo_cap', 'ab_hoodoo_ground', 'ab_clay', 'ab_iron', 'ab_bentonite'):
        on = (T.name == T.index(name)) & (T.step > 3.8)
        T.step = np.where(on, np.maximum(T.step - 4.0 * deep, 3.2), T.step)


def swallows(T, P, p):
    n = len(P['way'])
    for i, start in enumerate(P['birds']):
        x, y = P['way'][(start + p) % n][:2]
        x2, y2 = P['way'][(start + p + 1) % n][:2]
        x0, y0 = P['way'][(start + p - 1) % n][:2]
        dx, dy = x2 - x0, y2 - y0
        pose = 'up' if dy < -abs(dx) * 0.8 else 'down' if dy > abs(dx) * 0.8 else ('glide', 'flat')[((p + 3 * i) // 4) % 2]
        rows = P['flock'][pose]
        T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, BIRD_INK, flip=dx < 0)


# ---- the things drawn by hand

BEDS = ((3, 'ab_clay', 5.8, 2.6), (1, 'ab_iron', 4.8, 2.2), (3, 'ab_bentonite', 5.8, 2.8), (2, 'ab_clay', 5.0, 2.2), (2, 'ab_iron', 4.4, 2.0), (2, 'ab_bentonite', 5.4, 2.4))        # rows deep, ramp, in the sun, in shade
PADS = ((13.2, -8.4, 3.0, 3.9, 22), (3.0, -5.6, 3.1, 3.9, -30), (15.2, -2.6, 2.9, 2.5, 4), (8.4, -4.4, 3.8, 4.6, -4))
BLOOMS = ((-1, -9, 0), (13, -12, 1))
BLOOM = (('.f.ff', 'ffffF', 'ffgfF', '.FgF.'), ('ff.f', 'ffgF', '.gF.'))
BLOOM_INK = dict(f=('ab_yellow', 7.6), g=('ab_yellow', 3.4), F=('ab_yellow', 5.4))
# the cottontail, facing right: b its rump, c coat, l breast and face, p pale, w white, d dark line, i eye, n nose
RABBIT = {
    'sit': [
        '.....c.l.',
        '.....c.l.',
        '....ccll.',
        '....cicln',
        '...bcclp.',
        '..bbccl..',
        '.bbbccpl.',
        'wbbcccll.',
        'wbddccpp.'],
    'turn': [
        '..c.l..',
        '..c.l..',
        '..ccl..',
        '..cicn.',
        '.bcclp.',
        '.bbccl.',
        '.bbccp.',
        '.bbccl.',
        '.bddcp.'],
    'four': [
        '......c.l.',
        '......c.l.',
        '......ccl.',
        '..bbbccicn',
        '.bbbcccclp',
        'wbbccccll.',
        'wbbdcccl..',
        '..ddd.cpp.'],
    'leap': [
        '....e.l....',
        '.....e.l...',
        '.....eccl..',
        '..bbbcccicl',
        'wbbbccccccn',
        'wbbccccll..',
        '.dd....cl..',
        'dd......pp.'],
    'nibble': [
        '......c.l.',
        '......ccl.',
        '..bbb..cc.',
        '.bbbbccccl',
        'wbbbcccicl',
        'wbbdcccclp',
        '..ddd.cppn'],
}
_COAT = dict(e=('ab_hoodoo_rabbit', 4.2), c=('ab_hoodoo_rabbit', 5.8), p=('ab_hoodoo_rabbit', 8.4), w=('ab_hoodoo_rabbit', 10), d=('ab_hoodoo_rabbit', 2.6), i=('ab_hoodoo_rabbit', 0.4), n=('ab_hoodoo_rabbit', 2.6))
RABBIT_RIGHT = dict(_COAT, b=('ab_hoodoo_rabbit', 4.6), l=('ab_hoodoo_rabbit', 7.4))
RABBIT_LEFT = dict(_COAT, b=('ab_hoodoo_rabbit', 7.2), l=('ab_hoodoo_rabbit', 5.0))


def story(home, hop=6):
    """The cottontail's loop, a (column, drawing, facing left) for each pose: it sits, goes to the grass in three hops, nibbles, looks round, comes back in three hops and turns."""
    there = home + 3 * hop
    out = [(home, 'sit', False)] * 5 + [(home, 'four', False)]
    for i in range(3):
        out += [(home + hop * i + hop // 2, 'leap', False), (home + hop * (i + 1), 'four', False)]
    out += [(there, q, False) for q in ('nibble', 'nibble', 'four', 'nibble', 'nibble', 'four', 'sit', 'sit')] + [(there, 'turn', True), (there, 'four', True)]
    for i in range(3):
        out += [(there - hop * i - hop // 2, 'leap', True), (there - hop * (i + 1), 'four', True)]
    return out + [(home, 'turn', False)] + [(home, 'sit', False)] * (BEATS - len(out) - 1)


STORY = story(16)
SWALLOW = {                                # flying right: thin wings in a V, a small body, a forked tail
    'glide': ['w.....w', '.w...w.', '..w.wb.', 'ttbbb..'],
    'flat': ['w......', '.ww..ww', '...bb..', 'ttbb...'],
    'up': ['w.....', '.w..bw', '..wbb.', '..bb..', '.t....', 't.....'],
    'down': ['t...ww', 'tb.w..', '.bbw..', '...b..'],
}
FAR_SWALLOW = {                            # the same from farther off, for the face
    'glide': ['w...w', '.w.w.', 'tbb..'],
    'flat': ['w....', '.w.ww', 'tbb..'],
    'up': ['w..b', '.wb.', '.t..'],
    'down': ['t..w', '.bw.', '..b.'],
}
BIRD_INK = dict(w=('ab_night', 2.4), b=('ab_night', 1.0), t=('ab_night', 2.4))


def ring(pts, n=32):
    """n whole-pixel places, evenly spaced, along a closed smooth path through hand-laid points."""
    q = np.array(pts, float)
    m = len(q)
    out = []
    for i in range(m):
        a, b, c, d = q[i - 1], q[i], q[(i + 1) % m], q[(i + 2) % m]
        for t in np.linspace(0, 1, 40, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out)
    far = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.vstack([out, out[:1]]), axis=0).T))])
    at = np.interp(np.arange(n) * far[-1] / n, far[:-1], np.arange(len(out)))
    return [(int(math.floor(out[int(j)][0] + 0.5)), int(math.floor(out[int(j)][1] + 0.5))) for j in at]


RIBS = ((0, 3.6), (0.14, 2.4), (0.28, 3.4), (0.44, 5.0), (0.54, 7.2), (0.68, 8.2), (0.92, 7.0))          # upright faces from the shaded side to the sunny one
SLIM = ((0, 3.4), (0.3, 2.6), (0.48, 5.0), (0.6, 8.0))
PLAN = {
    True: dict(
        sky=[(0, 0.25), (9, 1.5), (17, 3.25), (24, 5.25), (30, 7.0), (37, 8.25)],
        bed0=28,
        hills=((0.55, ((0, 34), (12, 32), (20, 34), (33, 33), (40, 34), (52, 35), (64, 33)), ((32, 12, 0, 16, 0.6), (33, 34, 0, 37, 0.4))),
               (0.0, ((0, 38), (9, 37), (14, 39), (30, 39), (36, 36), (46, 32), (49, 29), (54, 28), (57, 30), (61, 31), (64, 30)),
                ((37, 9, -0.1, 12, 0.5), (36, 35, -0.2, 37, 0.2), (28, 51, -0.15, 54, 0.45), (31, 61, -0.1, 64, 0.5), (36, 57, -0.1, 58, 0.5)))),
        bank=((0, 43), (9, 43), (12, 47), (13, 46), (15, 43), (31, 43), (33, 45), (35, 48), (37, 45), (48, 45), (51, 48), (53, 47), (60, 47), (64, 50)), folds=((5, 11), (22, 34), (43, 51), (57, 64)),
        near=((0, 50), (14, 51), (28, 50), (40, 51), (52, 51), (64, 50)),
        rocks=(
            dict(seed=1, edge=((31, 2, 7), (36, 1, 8), (41, 0, 9)), base=43, ribs=SLIM, cracks=((0.3, 35, 40),), bands=((37, 0, 1),), joints=(),
                 slabs=((-1.2, ((0, 29.6), (9, 29.6), (8.6, 31), (1, 31))), (0.2, ((-2, 27.4), (3, 26.6), (10, 27.6), (11, 29.4), (9, 30), (-2, 30))))),
            dict(seed=5, edge=((38, 54, 58), (41, 53, 59), (45, 52, 60)), base=47, ribs=SLIM, cracks=(), bands=((42, 0, 1),), joints=(),
                 slabs=((-0.8, ((53, 36.6), (60, 36.6), (59, 38), (54, 38))), (0.3, ((51, 35.6), (55, 34.4), (61, 35.2), (62, 36.6), (60, 37.2), (52, 37.2))))),
            dict(seed=3, edge=((26, 39, 46), (31, 38, 46), (36, 38, 47), (41, 37, 48), (44, 36, 49)), base=45, ribs=RIBS, cracks=((0.62, 34, 42), (0.3, 29, 37)), bands=((30, 0.4, 1), (37, 0, 1)), joints=((43, 23, 24),),
                 slabs=((-0.8, ((37.6, 24), (49, 24), (48, 26.4), (38.6, 26.4))), (0.3, ((35, 22.4), (41, 21.6), (42, 20.4), (48, 20.5), (51, 22.6), (51, 24.6), (44, 25), (36, 24.4))))),
            dict(seed=4, edge=((13, 18, 28), (18, 17, 28), (24, 17, 29), (30, 16, 30), (35, 14, 31), (40, 13, 32)), base=43, ribs=RIBS, cracks=((0.32, 17, 30), (0.63, 22, 33), (0.2, 34, 42), (0.8, 33, 41)),
                 bands=((19, 0.3, 1), (27, 0, 0.8), (36, 0.4, 1)), joints=((20, 8, 9), (27, 9, 10)),
                 slabs=((-1.0, ((14, 9), (31, 11), (30, 13.6), (16, 12))), (0.2, ((9, 8.4), (8, 6.4), (16, 5.6), (19, 5.8), (20, 5), (28, 6), (33, 8.2), (33, 11), (24, 10.8), (12, 9.2))))),
        ),
        pear=(45, 62), tufts=((40, 61, ((0, 5, -1), (1, 7, 0), (2, 4, 1), (3, 6, 2))), (3, 60, ((0, 3, -1), (1, 4, 0), (2, 3, 2)))),
        foot=60, stones=((27, 55, 3), (6, 57, 2), (33, 62, 4)), shade=48, climb=8, flock=SWALLOW, birds=(2, 10, 18, 26), way=ring(((40, 10), (48, 5), (57, 7), (59, 13), (53, 17), (44, 16)))),
    False: dict(
        sky=[(0, 0.0), (4, 1.75), (20, 1.75), (25, 3.0), (30, 5.0), (36, 6.5), (42, 7.5)],
        bed0=36,
        hills=((0.55, ((0, 40), (18, 38), (26, 40), (36, 39), (44, 40), (64, 39)), ((38, 17, 0, 20, 0.6), (39, 35, 0, 38, 0.4))),
               (0.0, ((0, 44), (15, 43), (22, 45), (30, 43), (35, 42), (40, 44), (48, 42), (52, 41), (56, 40), (59, 41), (62, 42), (64, 41)),
                ((43, 15, -0.1, 18, 0.5), (42, 34, -0.2, 36, 0.4), (40, 54, -0.15, 56, 0.45), (42, 62, -0.1, 64, 0.5), (43, 58, -0.1, 59, 0.5), (44, 46, -0.2, 47, 0.4)))),
        bank=((0, 47), (13, 47), (15, 49), (17, 51), (19, 49), (29, 49), (32, 52), (37, 50), (46, 50), (50, 53), (64, 52)), folds=((7, 17), (25, 33), (42, 50), (58, 64)),
        near=((0, 54), (14, 55), (28, 54), (40, 55), (52, 54), (64, 53)),
        rocks=(
            dict(seed=5, edge=((39, 39, 43), (43, 38, 44), (47, 37, 45)), base=50, ribs=SLIM, cracks=(), bands=((44, 0, 1),), joints=(),
                 slabs=((-0.8, ((38, 37.6), (45, 37.6), (44, 39), (39, 39))), (0.3, ((36, 36.6), (40, 35.4), (46, 36.2), (47, 37.6), (45, 38.2), (37, 38.2))))),
            dict(seed=3, edge=((34, 21, 27), (38, 20, 27), (43, 20, 28), (47, 19, 29)), base=49, ribs=RIBS, cracks=((0.62, 40, 47), (0.3, 37, 44)), bands=((38, 0.4, 1), (44, 0, 1)), joints=((25, 31, 32),),
                 slabs=((-0.8, ((19.6, 32), (30, 32), (29, 34.4), (20.6, 34.4))), (0.3, ((17, 30.4), (23, 29.6), (24, 28.4), (30, 28.5), (33, 30.6), (33, 32.6), (26, 33), (18, 32.4))))),
            dict(seed=4, edge=((19, 3, 10), (25, 2, 10), (32, 2, 11), (38, 1, 12), (43, 0, 13)), base=47, ribs=RIBS, cracks=((0.32, 22, 34), (0.63, 27, 38), (0.2, 37, 45)),
                 bands=((24, 0.3, 1), (32, 0, 0.8), (40, 0.4, 1)), joints=((4, 15, 16), (9, 15, 16)),
                 slabs=((-1.0, ((1, 16), (12, 17), (11, 19.6), (2, 18.6))), (0.2, ((-3, 13.4), (3, 13.2), (4, 12.4), (10, 13.2), (14, 14.6), (14, 17.2), (8, 17.4), (-3, 16))))),
        ),
        pear=(45, 63), tufts=((40, 62, ((0, 5, -1), (1, 7, 0), (2, 4, 1), (3, 6, 2))),),
        foot=61, stones=((30, 57, 3), (4, 59, 2), (33, 63, 4)), shade=52, climb=8, flock=FAR_SWALLOW, birds=(1, 11, 21), way=[(min(x, 60), y) for x, y in ring(((39, 30), (47, 29), (58, 29), (62, 26), (60, 30), (62, 35), (47, 34)))]),
}

_STILL = {}


def still(art):
    """Everything that never moves."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='ab_hoodoo_sky')
    hills(T, P)
    for H in P['rocks']:
        hoodoo(T, H)
    bank(T, P)
    near_ground(T, P)
    uncross(T)
    for t in P['tufts']:
        tuft(T, *t)
    cactus(T, *P['pear'])
    return T


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    S, T = _STILL[art], Tones()
    T.names, T.name, T.step = list(S.names), S.name.copy(), S.step.copy()
    swallows(T, P, p)
    evening(T, P, p)
    rabbit(T, P['foot'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hoodoos')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('ab_hoodoo_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
