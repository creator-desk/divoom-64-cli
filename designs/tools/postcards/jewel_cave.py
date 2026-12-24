"""jewel-cave: three visitors on a stair lift a lantern to a wall of calcite crystal, for the South Dakota series on a 64x64 LED panel.

The picture. A chamber of Jewel Cave is crusted all over with blunt, stubby crystals in honey, amber, rose and pale violet, large and bright by the lantern, small and dark away from it. A plain stair climbs from the lower left to a
landing. On it stand three visitors in modern coats; the first holds up a lantern, the second, a child, points, and the third looks. Under a smooth ledge at the left hangs one small bat, asleep.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The lantern rises two rows; a soft wave of glints runs out from it along the edges of a few unlike crystals; the child points, the tall visitor tilts their
head back; the bat shifts one wing and settles; the lantern comes down and all is as it was.

The face. The crystals surround an even patch of night with the clock and the date in it, light on dark. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: spar and head (a blunt crystal from the side and from the front, each with a lit, a middle and a shaded face), grow (fills a chamber's walls with them, all pointing into its dark opening), Crust (paints them
back to front, whole pixels to a face), glints (the wave of light), leader, child and tall (people of 9 to 13 px), stair and rail.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jewel-cave'
FRAMES, SPEED = 48, 200
META = {"title": "Jewel Cave", "category": "nature",
        "description": "Visitors on a stair lift a lantern to walls of glittering calcite crystal in Jewel Cave, South Dakota, while a small bat sleeps under a ledge. "
                       "#southdakota #cave #pixelart"}
TEXT = ('#FFF2DC', '#FFB4A4')          # the series' dusk and night pair, light on dark

# The series' ramps used here, as the opener sets them, and this cave's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # June grass, here a green coat: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # ground, boards and walls near a lamp by night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'sd_lamplit': pk.make_ramp(['#141850', '#3C2C6C', '#7C4272', '#C46C5C', '#F8AC5C', '#FFEAAC']),
    # cave rock and the dark of the chamber: ink (0-1), blue violet (2-4), violet (5-6), mauve (7-8), rose (9-10)
    'sd_jewel_rock': pk.make_ramp(['#0E0E34', '#1C1A56', '#34287A', '#5C3C92', '#92589E', '#D48CA4']),
    # calcite in four colours, all from the same blue violet dark to the lantern's cream
    'sd_jewel_honey': pk.make_ramp(['#14123E', '#34205E', '#7E3462', '#D26A46', '#FCB04C', '#FFF0B4']),
    'sd_jewel_amber': pk.make_ramp(['#14123E', '#3A1C5C', '#8A2C58', '#D8503C', '#FA9040', '#FFDC94']),
    'sd_jewel_rose': pk.make_ramp(['#14123E', '#361E66', '#7C347E', '#C85C88', '#F69C9C', '#FFE2D0']),
    'sd_jewel_violet': pk.make_ramp(['#14123E', '#2C2470', '#58409C', '#9468BC', '#D0A0D4', '#FFE6EE']),
})
FINE = ('sd_jewel_rock',)              # ramps laid in quarter steps; the others in half steps
CALCITE = ('sd_jewel_honey', 'sd_jewel_amber', 'sd_jewel_rose', 'sd_jewel_violet')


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


def over(A, B):
    """Lay the painting B over A."""
    on = B.step >= 0
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- the crystal crust

Q = 5                                  # samples a pixel, each way


def inside(px, py, pts):
    """Which samples lie inside a convex or concave polygon of (x, y) corners."""
    on = np.zeros(px.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > py) != (yj > py)) & (px < (xj - xi) * (py - yi) / (yj - yi) + xi)
        j = i
    return on


def spar(x, y, way, w, long, turn=0.0, blunt=0.22):
    """A blunt calcite crystal seen from the side: its foot at (x, y), pointing `way` (degrees, 0 right, 90 up), w wide and `long` long. turn (-1 to 1): how far it is turned about its own length, which sets the widths of its
    three faces. Returns its faces, each (corners, the way the face looks)."""
    a = math.radians(way)
    ax, ay, nx, ny = math.cos(a), -math.sin(a), -math.sin(a), -math.cos(a)      # along the crystal, and to its left
    def at(t, s):
        return x + ax * t * long + nx * s * w, y + ay * t * long + ny * s * w
    s1, s2 = 0.17 + 0.2 * turn, -0.17 + 0.2 * turn                  # the two long edges between its faces
    e1, e2 = 0.5 * blunt + 0.10 * turn, -0.5 * blunt + 0.10 * turn      # and where they end at the tip
    k1, k2 = 0.56 + 0.12 * turn, 0.56 - 0.12 * turn                   # its shoulders
    return [([at(0, 0.42), at(k1, 0.5), at(1, e1), at(0.72, s1), at(0, s1)], (nx, ny, 0.25)),
            ([at(0, s1), at(0.72, s1), at(1, e1), at(1.0, e2), at(0.72, s2), at(0, s2)], (0.15 * ax, 0.15 * ay, 0.95)),
            ([at(0, s2), at(0.72, s2), at(1, e2), at(k2, -0.5), at(0, -0.42)], (-nx, -ny, 0.25))]


def head(x, y, r, way, push=0.3):
    """A crystal pointing at us: three unlike faces that meet in a point pushed off its middle."""
    a = [math.radians(way + d) for d in (0, 52, 128, 178, 236, 300)]
    q = [(x + r * m * math.cos(t), y - r * m * math.sin(t)) for t, m in zip(a, (1.0, 0.92, 1.06, 0.95, 1.05, 0.9))]
    c = (x + push * r * math.cos(a[1]), y - push * r * math.sin(a[1]))
    out = []
    for i in (0, 2, 4):
        n, m = q[i], q[(i + 2) % 6]
        dx, dy = (n[0] + m[0]) / 2 - c[0], (n[1] + m[1]) / 2 - c[1]
        d = math.hypot(dx, dy)
        out.append(([c, n, q[i + 1], m], (0.8 * dx / d, 0.8 * dy / d, 0.5)))
    return out


class Crust:
    """A wall crusted with crystals, painted back to front. crystals: (faces, colour 0-3, (x, y) of its middle, the way it points). Each pixel goes whole to the face that covers most of it, or to the dark seam left round every crystal.
    Of a crystal's faces the one turned most toward the lamp is lit, the one turned most away is in shade and the other lies between. Keeps per pixel: who (-1 for none), tone (1, 0, -1), edge (the bright line between its
    lit face and the next) and seam."""

    def __init__(self, crystals, lamp, ring=0.3):
        g = (np.arange(N * Q) + 0.5) / Q - 0.5
        X, Y = np.meshgrid(g, g)
        key = np.full(X.shape, -1)
        self.mid = [c[2] for c in crystals] + [(0, 0)]
        self.colour = np.array([c[1] for c in crystals] + [0])
        rank = {}
        for n, (faces, _, (mx, my), _) in enumerate(crystals):
            to = np.array([lamp[0] - mx, lamp[1] - my, 9.0])
            to /= np.linalg.norm(to)
            order = sorted(range(len(faces)), key=lambda i: -float(np.dot(faces[i][1], to)))
            hull = np.zeros(X.shape, bool)
            for i, (pts, _) in enumerate(faces):
                on = inside(X, Y, pts)
                hull |= on
                key[on] = n * 4 + i
                rank[n * 4 + i] = order.index(i)
            wide = hull.copy()                                      # the dark seam round it, over what lies behind
            for k in range(1, int(round(ring * Q)) + 1):
                for dy, dx in ((0, k), (0, -k), (k, 0), (-k, 0)):
                    wide |= np.roll(np.roll(hull, dy, 0), dx, 1)
            key[wide & ~hull] = -2 - n
        K = key.reshape(N, Q, N, Q).swapaxes(1, 2).reshape(N, N, Q * Q)
        self.key = np.full((N, N), -1)
        for y in range(N):
            for x in range(N):
                k = np.where(K[y, x] < -1, -2, K[y, x])
                vals, count = np.unique(k, return_counts=True)
                best = vals[np.argmax(count)]
                self.key[y, x] = K[y, x][K[y, x] < -1][0] if best == -2 else best
        for _ in range(3):                                          # no pinholes: a lone pixel of seam or of one face takes the key most of its neighbours have
            for y in range(1, N - 1):
                for x in range(1, N - 1):
                    near = [self.key[y, x - 1], self.key[y, x + 1], self.key[y - 1, x], self.key[y + 1, x]]
                    same = [k == self.key[y, x] or (k < 0 and self.key[y, x] < 0) for k in near]
                    if not any(same):
                        self.key[y, x] = max(sorted(near), key=near.count)
        self.seam = self.key < -1
        self.who = np.where(self.seam, -2 - self.key, np.where(self.key < 0, -1, self.key // 4))
        self.tone = np.vectorize(lambda k: (1, 0, -1)[rank[k]] if k >= 0 else 0)(self.key)
        W, K2 = np.pad(self.who, 1, mode='edge'), np.pad(self.key, 1, mode='edge')
        self.edge = np.zeros((N, N), bool)
        for n, c in enumerate(crystals):                            # on one side of the lit face only: on both, a narrow face is a checkerboard
            steep = abs(math.sin(math.radians(c[3]))) > 0.7
            for dy, dx in (((0, 1), (0, -1)) if steep else ((1, 0), (-1, 0))):
                sl = (slice(1 + dy, N + 1 + dy), slice(1 + dx, N + 1 + dx))
                line = (self.who == n) & (self.tone > 0) & (W[sl] == n) & (K2[sl] >= 0) & (K2[sl] != self.key)
                if line.sum() > 1:
                    self.edge |= line
                    break


def grow(hole, lamp, size, seed, gap=0.43, drop=(), more=(), down=0):
    """The crystals of a chamber seen like the inside of a geode: they grow from its walls and point, each a little its own way, into the dark opening `hole` (column, row, half width, half height). The innermost are painted
    first, so every crystal hides the foot of the one beyond it. size: (distance from the lamp, width) points."""
    rnd = np.random.RandomState(seed)
    hx, hy, hw, hh = hole
    ds, ws = zip(*size)
    spots = []
    for _ in range(6000):
        x, y, *r = rnd.uniform(0, 1, 9)
        x, y = -5 + x * (N + 10), -5 + y * (N + 10)
        u = math.hypot((x - hx) / hw, (y - hy) / hh)
        if u < 1:
            continue
        w = float(np.interp(math.hypot(x - lamp[0], y - lamp[1]), ds, ws)) * (0.78 + 0.5 * r[0])
        if any(math.hypot(x - q[0], y - q[1]) < gap * (w + q[2]) for q in spots):
            continue
        spots.append((x, y, w, u, r))
    out = []
    spots = [q for q in spots if not any(math.hypot(q[0] - a, q[1] - b) < 2.5 for a, b in drop)]
    for x, y, w, u, r in sorted(spots, key=lambda q: q[3]):
        way = math.degrees(math.atan2(y - hy, hx - x)) + 110 * (r[1] - 0.5)
        hue = float(vn(x, y, 9.0, seed + 5)) + 0.3 * (r[2] - 0.5)
        y += down
        colour = 0 if hue < 0.40 else 1 if hue < 0.45 else 2 if hue < 0.63 else 3
        a, long = math.radians(way), w * (1.4 + 0.5 * r[3])
        if r[4] < 0.2:
            out.append((head(x, y, 0.72 * w, 360 * r[5], 0.35), colour, (x, y), 90))
        else:
            fx, fy = x - math.cos(a) * long * 0.4, y + math.sin(a) * long * 0.4
            out.append((spar(fx, fy, way, w, long, 1.6 * (r[5] - 0.5), 0.10 + 0.16 * r[6]), colour, (x, y), way))
    return out + list(more)


# ---- the lantern, the stair and the people

LANTERN = ['..k..', '.kkk.', 'kyYyk', 'kYWYk', 'kyYyk', '.kkk.']
LANTERN_INKS = dict(k=('sd_steel', 1.0), y=('sd_lamp', 8.4), Y=('sd_lamp', 9.2), W=('sd_lamp', 10.0))

# the visitors, all facing the lamp on the right. h hair, H its lit edge, s skin, S skin in shade, c coat, C its lit edge, d its shade, t leg, q far leg, b boot
WHO = [dict(h=('sd_hide', 1.0), H=('sd_hide', 4.4), s=('sd_skin', 8.6), S=('sd_skin', 6.6), c=('sd_cool', 5.4), C=('sd_cool', 8.0), d=('sd_cool', 3.4), t=('sd_hide', 2.4), q=('sd_hide', 1.2), b=('sd_hide', 0.4)),
       dict(h=('sd_hide', 0.2), H=('sd_hide', 2.6), s=('sd_skin', 4.8), S=('sd_skin', 3.4), c=('sd_grass', 5.6), C=('sd_grass', 7.6), d=('sd_grass', 3.6), t=('sd_cool', 3.6), q=('sd_cool', 2.0), b=('sd_hide', 0.4)),
       dict(h=('sd_hide', 4.2), H=('sd_hide', 6.4), s=('sd_skin', 8.6), S=('sd_skin', 7.0), c=('sd_warm', 3.8), C=('sd_warm', 5.8), d=('sd_warm', 2.0), t=('sd_cool', 2.8), q=('sd_cool', 1.4), b=('sd_hide', 0.4))]
LEADER = ['.hhH.', '.hhs.', '.hss.', '..S..', '.dcC.', 'ddccC', 'ddccC', 'ddccC', '.dcC.', '.q.t.', '.q.t.', '.b.bb']
CHILD = ['.hhH.', '.hhs.', '.hss.', '.dcC.', 'ddccC', 'ddccC', '.dcC.', '.q.t.', '.b.bb']
TALL = {'level': ['.hhH.', 'hhhs.', 'hhss.', 'hhS..'], 'up': ['.hHs.', 'hhss.', 'hhS..', 'hhS..']}
TALL_BODY = ['.dcC.', 'ddccC', 'ddccC', 'ddccC', 'ddccC', '.dcC.', '.q.t.', '.q.t.', '.b.bb']


def arm(T, x, y, elbow, wrist, ink):
    """A sleeve from the shoulder (x, y) to the elbow, two pixels deep with its upper row lit, and on to the wrist, one pixel wide."""
    for a, b in pk.line(x, y, *elbow):
        T.dot(a, b + 1, *ink['c'])
    for a, b in pk.line(x, y, *elbow) + pk.line(*elbow, *wrist)[1:]:
        T.dot(a, b, *ink['C'])


def leader(T, x, foot, up=0):
    """The first visitor, 12 px, with a lantern held out to the right and lifted `up` rows; the arm keeps its length: the elbow rises with
    the hand, and for the second row the visitor leans a pixel nearer. Returns the middle of the flame."""
    ink, lean = WHO[0], int(up == 2)
    T.sprite(LEADER[-4:], x, foot, ink)
    T.sprite(LEADER[:-4], x + lean, foot - 4, ink)
    hx, hy = x + 8, foot - 10 - up
    T.sprite(LANTERN, hx - 2, hy + 6, LANTERN_INKS)
    arm(T, x + 4 + lean, foot - 7, (x + 6, foot - 7 - up), (hx - 1, hy + 1), ink)
    T.dot(hx - 1, hy, *ink['s'])
    T.dot(hx, hy, *ink['s'])
    return hx, hy + 4


def child(T, x, foot, point=0):
    """The child, 9 px. point 1: the arm half way up, folded at the elbow; 2: straight out at the crystals."""
    ink = WHO[1]
    T.sprite(CHILD, x, foot, ink)
    if point == 2:
        arm(T, x + 4, foot - 5, (x + 6, foot - 7), (x + 6, foot - 7), ink)
        T.dot(x + 7, foot - 8, *ink['s'])
    elif point == 1:
        arm(T, x + 4, foot - 5, (x + 6, foot - 4), (x + 7, foot - 5), ink)
        T.dot(x + 7, foot - 6, *ink['s'])


def tall(T, x, foot, head='level'):
    ink = WHO[2]
    T.sprite(TALL_BODY, x, foot, ink)
    T.sprite(TALL[head], x, foot - len(TALL_BODY), ink)


# hanging head down: a foot on the ledge, two folded wings with a strip of fur between them, the head and its two ears below. e is the wing's edge on the lantern's side
BAT = {'asleep': ['..k..', '.kkk.', '.kfk.', 'kkfke', 'kkfke', 'kkkke', 'khhhk', '.r.r.'],
       'wing': ['..k...', '.kkk..', '.kfkk.', 'kkfkke', 'kkfkke', 'kkkkke', 'khhhk.', '.r.r..']}
BAT_INKS = dict(k=('sd_jewel_rose', 0.5), e=('sd_jewel_rose', 5.0), f=('sd_hide', 3.2), h=('sd_hide', 4.2), r=('sd_hide', 2.8))


def stair(T, P, light):
    """The stair in side view: a flight of level treads climbing to the right onto a landing. A far rail runs behind the people, a dark string carries the treads."""
    x0, y0, run, rise, x1 = P['stair']
    def foot(x):
        n = min((x1 - x0) // run, max(-1, math.floor((x - x0) / run)))
        return y0 - rise * n
    for x in range(N):
        y = foot(x)
        s = light[min(y, N - 1), x]
        T.dot(x, y, 'sd_lamplit', 5.2 + s)
        T.dot(x, y + 1, 'sd_lamplit', 2.6 + 0.5 * s)
        T.dot(x, y + 2, 'sd_lamplit', 1.2)
    return foot


def rail(T, P, light):
    x0, y0, run, rise, x1 = P['stair']
    def top(x):
        return int(math.floor(y0 - P['rail'] - rise * min((x1 - x0) / run, max(-1.0, (x - x0) / run - 0.5)) + 0.5))
    def ink(x, y):
        s = light[min(N - 1, max(0, y)), x]
        return ('sd_steel', 0.8) if s > 1.2 else ('sd_lamplit', 4.4 + 0.8 * s)      # dark against the lit wall, pale against the dark one
    for x in range(N):
        T.dot(x, top(x), *ink(x, top(x)))
    for x in P['posts']:
        for y in range(top(x) + 1, min(N, top(x) + P['rail'] + 1)):
            T.dot(x, y, *ink(x, y))


# ---- the picture

# crystals placed by hand behind the landing, where only their feet show under the rail: (foot column, row, way, width, length, turn, colour)
LOW = [(47, 50, 112, 6, 11, 0.3, 2), (64, 50, 118, 6.4, 13, 0.4, 2), (54, 51, 78, 6, 12, -0.3, 0), (59, 51, 98, 5.4, 10, 0.2, 3), (50, 52, 100, 4.6, 8, 0.4, 3)]

PLAN = {
    True: dict(stair=(2, 62, 5, 2, 37), rail=7, posts=(6, 21, 36, 58), leader=(38, 47), child=(26, 51), tall=(13, 57), bat=(4, 17), ledge=[(-1, 12), (3, 11), (8, 13), (13, 14), (15, 16), (12, 18), (5, 18), (-1, 19)], niche=((3, 21), (10, 7)),
               hole=(25, 8, 21, 15), seed=25, far=3, drop=[(47.1, 43.0), (56.6, 45.0), (66.3, 42.3), (34.8, 34.0), (22.1, 32.4), (27.3, 40.7), (16.9, 28.9)],
               near=[(24, 41, 128, 6.4, 12, 0.3, 1), (36, 42, 112, 7.4, 14, -0.3, 2), (29, 45, 124, 6.8, 12, 0.3, 3), (36, 46, 100, 5.6, 9, 0.2, 3)], glint=0.42, size=[(4, 8.4), (16, 8.2), (30, 6.4), (60, 4.6)]),
    False: dict(stair=(2, 62, 5, 2, 37), rail=7, posts=(6, 21, 36, 58), leader=(38, 47), child=(26, 51), tall=(13, 57), bat=(2, 32), ledge=[(-1, 27), (3, 26), (7, 28), (9, 30), (6, 32), (-1, 33)], niche=((2, 36), (10, 7)),
                hole=(31, 10, 20, 17), down=5, seed=25, drop=[(47.1, 43.0), (56.6, 45.0), (42.3, 46.9)], near=[], glint=0.3, size=[(4, 7.2), (16, 7), (34, 5.2), (60, 4.2)]),
}
RISE = [(0, 0), (5, 0), (8, 1), (9, 1), (12, 2), (20, 2), (22, 1), (23, 1), (26, 0), (32, 0)]      # the lantern by pose: rows it is lifted
GLINT = (4, 29)                        # the wave of glints: its first and last pose
POINT = {9: 1, 10: 1, **{q: 2 for q in range(11, 20)}, 20: 1, 21: 1}      # the child's arm
TILT = range(14, 24)                   # the poses in which the tall visitor tilts their head back
STIR = range(23, 27)                   # and those in which the bat shifts a wing
_CRUST = {}


def lamp_at(art, up=2):
    """The middle of the flame; the crystals are cut, and the wave of glints runs, as seen from its highest place."""
    x, foot = PLAN[art]['leader']
    return x + 8, foot - 10 - up + 4


def crust(art):
    if art not in _CRUST:
        _CRUST[art] = Crust(grow(PLAN[art]['hole'], lamp_at(art), PLAN[art]['size'], PLAN[art]['seed'], drop=PLAN[art]['drop'], more=[(spar(x, y, way, w, long, turn), hue, (x, y - 4), way) for x, y, way, w, long, turn, hue in PLAN[art]['near'] + LOW], down=PLAN[art].get('down', 0)), lamp_at(art))
    return _CRUST[art]


def far_wall(T, P):
    """The chamber's far wall in the dark of the art version: the same crystals, small and barely told from the night around them."""
    if 'far' not in _CRUST:
        _CRUST['far'] = Crust(grow((P['hole'][0], -20, 1, 1), (40, 40), [(0, 5.0), (60, 5.0)], P['far']), (40, 40))
    C = _CRUST['far']
    T.put(C.who >= 0, 'sd_jewel_rock', whole(1.9 + 0.75 * C.tone + 0.03 * (YY - 8) - 0.75 * C.seam, 4))


def glow(x, y, lamp):
    """The step of a surface at (x, y) by its distance from the lamp."""
    return np.interp(np.hypot(x - lamp[0], 1.1 * (y - lamp[1])), [3, 10, 20, 32, 46, 60], [7.0, 6.6, 5.0, 3.0, 1.9, 1.4])


def still(art):
    """Where nothing may change on the face: beside the clock and the date."""
    return np.zeros((N, N), bool) if art else (XX >= 9) & (XX <= 55) & (YY <= 28)


def glints(art, p):
    """Steps added at pose p: the wave of glints that runs out from the lantern over the crystals. A few unlike crystals flash along their bright edge, each once a loop, the farther ones later."""
    C, lamp = crust(art), lamp_at(art)
    up = np.zeros((N, N))
    if not GLINT[0] <= p <= GLINT[1]:
        return up
    for n in sorted(set(C.who.ravel().tolist()) - {-1}):
        mine = (C.who == n) & (C.tone > 0)
        x, y = C.mid[n]
        if mine.sum() < 4 or x < 10 and y > 36 or still(art)[mine].any() or _hash(float(n), 1.0, 4) > PLAN[art]['glint']:
            continue
        if any(math.hypot(x - a - 2, y - b + 9) < 9 for a, b in (PLAN[art]['tall'], PLAN[art]['child'])):
            continue                                                 # none right beside a head
        d = math.hypot(x - lamp[0], y - lamp[1])
        t = p - GLINT[0] - 0.24 * d - 1.5 * float(_hash(float(n), 2.0, 4))
        s = float(ease(t / 2.5)) if t < 2.5 else 1 - float(ease((t - 2.5) / 4.0))
        line = mine & C.edge
        if line.sum() < 2:
            line = mine
        up[line] += (3.2 if d < 26 else 2.4) * s
    return up


def lay_wall(T, art, lamp, p=0):
    C = crust(art)
    (cx, cy), col = np.array(C.mid, float)[C.who].transpose(2, 0, 1), C.colour[C.who]
    base = np.where(still(art), glow(cx, cy, lamp_at(art)), glow(cx, cy, lamp))
    part = np.clip(base / 5.5, 0.3, 1)                             # contrast falls with the light
    s = base + part * (np.where(C.tone > 0, 2.0, np.where(C.tone < 0, -1.9, 0)) + 0.9 * C.edge - 2.6 * C.seam) + glints(art, p)
    T.put((C.who < 0) & (YY > 29) & (glow(XX, YY, lamp_at(art)) > 3.4), 'sd_jewel_rose', 2.0)      # the gaps between lit crystals are plum, not night
    for i, r in enumerate(CALCITE):
        T.put((C.who >= 0) & (col == i), r, whole(s, 2))


def bat(T, P, p):
    """A smooth ledge of plain rock jutting from the side, the quiet dark under it, and the small bat that hangs there asleep."""
    d = 1.6 * (vn(XX, YY, 2.6, 8) - 0.5)
    niche, ledge = P['niche'], P['ledge']
    (x, y), (a, b) = niche
    T.put(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 < 1 + 0.5 * d, 'sd_jewel_rock', 6.0)
    on = poly(ledge)
    T.put(on, 'sd_jewel_rock', 7.25)
    top = on & ~np.roll(on, 1, 0)
    T.put(top, 'sd_jewel_rock', 8.75)
    T.put(on & ~np.roll(on, -1, 0), 'sd_jewel_rock', 2.0)
    T.sprite(BAT['wing' if p in STIR else 'asleep'], P['bat'][0], P['bat'][1] + 7, BAT_INKS)


def scene(art, p=0):
    P = PLAN[art]
    up = int(round(float(np.interp(p, *zip(*RISE)))))
    lamp = lamp_at(art, up)
    T = Tones()
    T.put(YY < N, 'sd_jewel_rock', whole(1.0 + 1.0 * YY / 30, 4))
    if art:
        far_wall(T, P)
    lay_wall(T, art, lamp, p)
    light = glow(XX, YY, lamp) - 3.4
    bat(T, P, p)
    x0, y0, run, rise, x1 = P['stair']
    under = YY > np.interp(XX, [x0, x1], [y0, y0 - rise * (x1 - x0) / run])
    T.step[under] = whole(np.minimum(0.5 + 0.5 * T.step[under], 2.5), 2)
    F = Tones()                                                    # the people, painted apart: the wall right round them stays dark
    tall(F, *P['tall'], 'up' if p in TILT else 'level')
    child(F, *P['child'], POINT.get(p, 0))
    leader(F, *P['leader'], up)
    body = F.step >= 0
    flame = np.hypot(XX - lamp[0], YY - lamp[1]) < 5
    ring = np.zeros((N, N), bool)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        ring |= np.roll(np.roll(body, dy, 0), dx, 1)
    T.step[ring & ~body] = np.minimum(T.step[ring & ~body], np.where(flame, 6.0, 2.2)[ring & ~body])
    (x, foot), (cx, cfoot) = P['leader'], P['child']
    hair = (np.hypot(XX - x - 2 - (up == 2), YY - foot + 11) < 4.5) | (np.hypot(XX - cx - 2, YY - cfoot + 8) < 4)      # nothing bright against the hair, where it would read as a hat
    hair &= ~flame & ~body
    T.step[hair] = np.minimum(T.step[hair], 4.0)
    rail(T, P, light)
    stair(T, P, light)
    over(T, F)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cavern')


if __name__ == '__main__':
    skies = {'cave': [(y, pk.shade('sd_jewel_rock', round(4 * (1.0 + y / 30)) / 4)) for y in (0, 12, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
