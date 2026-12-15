"""hot-chicken: Hot Chicken, for the Tennessee series.

The picture. A diner table by a wall in soft morning light. On an enamel plate lie two slices of soft white bread, and on
them a leg of fiery hot chicken: a thigh behind and a fat drumstick in front, its clean bone end out to the left. The
crust is deep red, craggy and glossy. Red oil has stained the bread. Crinkle-cut pickle rounds lean at the front. A tall
glass of sweet tea with ice and a lemon wedge stands beside the plate, beaded with water, in a small wet ring.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`), so there are 32 poses. Two
unlike threads of steam curl up all the while. The gloss on the crust slides along the leg and back. A bead gathers on
the glass, runs down and joins the ring, which shines a little wider and dries again. The top ice cube settles, tilts and
tips slowly back. Frame 0: all at rest.

How it is made. `Cut` is a canvas at 6 x 6 sub-pixels on which solids are cut out one over another; each pixel then goes
whole to the piece that covers most of it, so edges stay crisp. `leg` builds the crust from about a hundred overlapping
flakes laid on a rounded solid: each has a dark crevice below and to the right and a lit edge above and to the left,
and takes its tone from the way the solid faces the light. The face uses the same pieces, smaller and lower, under a
plain pale wall; its steam leans into the left column, and nothing at x 10-54 above row 28 moves.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hot-chicken'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Chicken", "category": "creative",
        "description": "Fiery red hot chicken steams on white bread with pickles, and a tall glass of sweet tea sweats "
                       "beside the plate. #tennessee #hotchicken #pixelart"}
# the series' day pair (smokies_wildflowers.py), dark on pale
TEXT = ('#06302E', '#581A08')

pk.register_ramps({
    # the series' ramps (smokies_wildflowers.py)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # this design's own: crust, from a maroon crevice through chilli red to oil in the light; pale warm plaster;
    # sweet tea with light through it; bread from oil-red stain to cream
    'tn_hot_crust': pk.make_ramp(['#2C0A20', '#5E0E20', '#981A1C', '#CC3018', '#EE5E20', '#FF9C3C', '#FFE08C']),
    'tn_hot_wall': pk.make_ramp(['#9C8C7C', '#C4AC88', '#E0CA9C', '#EEDDB0', '#F8ECC8']),
    'tn_hot_tea': pk.make_ramp(['#4C1A22', '#8C3418', '#C8601A', '#EE942C', '#FFC85C', '#FFF0B4']),
    'tn_hot_lemon': pk.make_ramp(['#8A6A1C', '#D8A41C', '#F8D838', '#FFF08C', '#FFFCE0']),
    'tn_hot_stain': pk.make_ramp(['#C83C1C', '#EE7434', '#FAAC6C', '#F8D4A8', '#F4EAD0']),
})
CRUST, WALL, TEA, STAIN, LEMON = 'tn_hot_crust', 'tn_hot_wall', 'tn_hot_tea', 'tn_hot_stain', 'tn_hot_lemon'
PETAL, TIMBER, HAZE, LEAF = 'tn_petal', 'tn_timber', 'tn_haze', 'tn_leaf'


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


S = 6                                 # sub-samples a pixel each way
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SY, SX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S - 0.5      # the sub-samples' places, in pixels
SUN = (-0.60, -0.80)                  # high on the left


class Cut:
    """Solids cut out at 6 x 6 sub-pixels, later ones over earlier. Every piece has a ramp and a step (a number or an
    array of sub-samples); a pixel goes whole to the piece that covers most of it, at that piece's mean step there."""

    def __init__(self):
        self.who = np.full((N * S, N * S), -1)
        self.step = np.zeros((N * S, N * S))
        self.ramps, self.per = [], []

    def put(self, on, name, step, per=1.0):
        self.who[on] = len(self.ramps)
        self.step[on] = np.broadcast_to(step, on.shape)[on]
        self.ramps.append(name)
        self.per.append(per)

    def pixels(self):
        """(piece or -1, step) for each pixel."""
        def cells(a):
            return a.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        who, step = cells(self.who), cells(self.step)
        best, out = np.full((N, N), -1), np.zeros((N, N))
        for y in range(N):
            for x in range(N):
                ids, n = np.unique(who[y, x], return_counts=True)
                i = ids[np.argmax(n)]
                if i >= 0:
                    best[y, x] = i
                    out[y, x] = np.round(step[y, x][who[y, x] == i].mean() * self.per[i]) / self.per[i]
        return best, out

    def crumb(self):
        """The sub-samples that show a slice's crumb: the last two pale pieces so far."""
        return np.isin(self.who, [i for i, n in enumerate(self.ramps) if n == PETAL][-2:])

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel to the ramp `only`."""
        best, step = self.pixels()
        for i in np.unique(best[best >= 0]):
            on, name = best == i, self.ramps[i]
            s = step + np.round(lift * 2) / 2 if lift is not None and name == only else step
            im[on] = colours(name, np.clip(s, 0, 10))[on]
        return best


def disc(x, y, rx, ry=None, turn=0.0):
    """Distance from the middle of an ellipse, 1 on its edge."""
    dx, dy = SX - x, SY - y
    c, s = math.cos(turn), math.sin(turn)
    return np.hypot((dx * c + dy * s) / rx, (-dx * s + dy * c) / (ry or rx))


def polygon(pts):
    """The sub-samples inside a polygon of (x, y) points."""
    on = np.zeros(SX.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((SY >= min(y0, y1)) & (SY < max(y0, y1)) & (SX < x0 + (SY - y0) * (x1 - x0) / (y1 - y0)))
    return on


# ---- the room

def room(P, art):
    """Wall, rail, panelling and table, as colours."""
    im = np.zeros((N, N, 3))
    s = 5.7 + 0.9 * np.exp(-((XX - 14) / 26) ** 2 - ((YY - 6) / 16) ** 2) - 0.8 * ease((XX - 34) / 34)
    im[:] = colours(WALL, np.round(s * 2) / 2)
    rail, edge = P['rail'], P['table']
    if art:
        x0, x1, sill = P['window']
        pane = (XX >= x0) & (XX <= x1) & (YY < sill)
        im[pane] = colours(HAZE, np.round((8.6 - 0.05 * YY) * 2) / 2)[pane]
        for base, wave, step, seed in ((8, 3.4, 6.6, 1), (13, 3.0, 5.0, 2), (18, 2.6, 3.6, 5)):
            top = base + wave * np.sin(XX / 8.0 + seed * 1.9) + 1.5 * (vn(XX, 0 * XX, 2.6, seed) - 0.5)
            hill = pane & (YY >= np.round(top))
            im[hill] = colours(HAZE, np.round((step + 1.0 * ease((YY - top) / 9)) * 2) / 2)[hill]
        for a, b, v in ((x0 - 2, x0 - 2, 5.0), (x0 - 1, x0 - 1, 8.4), (x1 + 1, x1 + 1, 6.6), (x1 + 2, x1 + 2, 4.0)):
            on = (XX >= a) & (XX <= b) & (YY < sill)
            im[on] = colours(PETAL, v * np.ones((N, N)))[on]
        for row, v in ((sill, 8.6), (sill + 1, 6.6), (sill + 2, 3.6)):
            on = (YY == row) & (XX >= x0 - 3) & (XX <= x1 + 3)
            im[on] = colours(PETAL, v * np.ones((N, N)))[on]
    low = (YY >= rail) & (YY < edge)
    board = np.mod(XX + 2, 7)
    v = 3.0 - 0.9 * ease((XX - 30) / 34) - 1.0 * (board < 1) + 0.6 * (board == 1)
    im[low] = colours(HAZE, np.round(v * 2) / 2)[low]
    for row, v in ((rail, 5.2), (rail + 1, 3.8), (rail + 2, 1.4)):
        on = (YY == row) & low
        im[on] = colours(HAZE, v * np.ones((N, N)))[on]
    d = YY - edge
    plank = np.digitize(d, (4, 10, 18))
    seam = np.isin(d, (4, 10, 18))
    grain = vn(XX * 0.22 + 9 * plank, YY, 1.0, 40)
    v = 6.0 - 0.6 * ease((XX - 30) / 34) + 1.3 * (grain - 0.5) + 0.5 * (plank % 2) - 1.8 * seam + 1.4 * (d == 0)
    v = v - 0.035 * np.maximum(0, d)
    on = d >= 0
    im[on] = colours(TIMBER, np.round(v * 2) / 2)[on]
    return im


def shade(im, d, amount):
    """Darken the table along its own ramp under a thing: d, distance (1 on the edge); amount, steps."""
    tab = np.array([colours(TIMBER, np.array(i / 2.0)) for i in range(21)])
    near = np.abs(im[:, :, None] - tab[None, None]).sum(-1)
    s = near.argmin(-1) / 2.0
    on = (near.min(-1) < 3) & (d < 1)
    im[on] = colours(TIMBER, np.clip(s - amount, 0, 10))[on]


def small(a):
    return a.reshape(N, S, N, S).mean((1, 3))


# ---- the plate and what lies on it

def plate(C, P):
    x, y, rx, ry = P['plate']
    C.put(disc(x, y + 1.6, rx, ry) < 1, PETAL, 2.6)                    # its side, in shade
    C.put(disc(x, y, rx, ry) < 1, HAZE, 1.6)                           # the enamel's green edge
    d = disc(x, y, rx - 1.1, ry - 0.9)
    lit = 6.8 - 0.9 * (SX - x) / rx - 0.7 * (SY - y) / ry
    C.put(d < 1, PETAL, lit)
    C.put(disc(x, y + 0.2, rx * 0.76, ry * 0.74) < 1, PETAL, 4.6)      # the step down into the well
    C.put(disc(x + 0.5, y + 0.8, rx * 0.74, ry * 0.71) < 1, PETAL, 6.0)


def slice_pts(x, y, size, turn, flat):
    """A slice of bread's outline lying flat: a square with rounded corners and a slight waist."""
    out = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        c, s = math.cos(a), math.sin(a)
        r = 1 / (abs(c) ** 5 + abs(s) ** 5) ** 0.2
        u, v = size * r * c, size * r * s * 0.94
        out.append((x + u * math.cos(turn) - v * math.sin(turn), y + flat * (u * math.sin(turn) + v * math.cos(turn))))
    return out


def bread(C, P):
    for x, y, size, turn, thick, light in P['bread']:
        for i in range(6, -1, -1):
            C.put(polygon(slice_pts(x, y + thick * i / 6, size, turn, P['flat'])), TIMBER, 6.2 if i < 4 else 5.0)
        C.put(polygon(slice_pts(x, y, size, turn, P['flat'])), TIMBER, 7.6)
        crumb = 7.6 + light + 1.0 * (vn(SX, SY * 1.5, 2.6, 8) - 0.5)
        C.put(polygon(slice_pts(x - 0.1, y - 0.1, size - 1.1, turn, P['flat'])), PETAL, crumb)


def stain(C, P):
    """Red oil soaked into the crumb: deepest against the crust, thinning in ragged tongues toward the corner."""
    L = Cut()
    leg(L, P)
    near = (L.who >= 0).astype(float)
    reach = int(P['soak'] * S)
    for axis in (0, 1):
        near = sum(np.roll(near, d, axis) for d in range(-reach, reach + 1, 3)) / len(range(-reach, reach + 1, 3))
    near = near + 0.28 * (vn(SX, SY * 1.3, 2.3, 12) - 0.5)
    on = C.crumb()
    C.put(on & (near > 0.10), STAIN, 5.6)
    C.put(on & (near > 0.24), STAIN, 3.2)
    C.put(on & (near > 0.42), STAIN, 1.2)


def pickle(C, x, y, r, flat, turn, light=0.0):
    """A crinkle-cut pickle round: a dark waved rim, ridged wet flesh and a paler heart."""
    dx, dy = SX - x, (SY - y) / flat
    a = np.arctan2(dy, dx)
    d = np.hypot(dx, dy) / (r * (1 + 0.05 * np.cos(9 * a + turn)))
    up = np.hypot(dx, (SY - y - 1.2) / flat) / (1.06 * r)
    C.put(up < 1, LEAF, 1.0)
    C.put(d < 1, LEAF, 3.2 + light)
    ridge = np.sin((dx * math.cos(turn) + dy * math.sin(turn)) * 1.9)
    C.put(d < 0.78, LEAF, 6.6 + light + 0.55 * np.sign(ridge))
    C.put(d < 0.40, LEAF, 7.9 + light)


def pickles(C, P):
    for q in P['pickles']:
        pickle(C, *q)


# ---- the chicken

def leg(C, P):
    """Thigh and drumstick, each a rounded solid covered in overlapping flakes of crust, and the bone's clean end."""
    rnd = np.random.RandomState(P['seed'])
    k = P['k']
    ox, oy = P['leg']

    def at(x, y):
        return ox + k * x, oy + k * y

    ax, ay = at(*P['ham'])
    bx, by = at(*P['ankle'])
    ux, uy = bx - ax, by - ay
    long = math.hypot(ux, uy)
    ux, uy = ux / long, uy / long

    # the bone first: the crust ends over it
    nx, ny = -uy, ux
    e = P['bone'] * k
    ex, ey = bx + ux * e, by + uy * e
    w = 1.5 * max(k, 0.9)
    shaft = polygon([(bx - ux * 3 + nx * w, by - uy * 3 + ny * w), (ex + nx * w, ey + ny * w),
                     (ex - nx * w, ey - ny * w), (bx - ux * 3 - nx * w, by - uy * 3 - ny * w)])
    knob = [(ex + ux * 0.2 + nx * 2.0 * k, ey + uy * 0.2 + ny * 2.0 * k, 2.35 * k),
            (ex + ux * 1.0 - nx * 1.9 * k, ey + uy * 1.0 - ny * 1.9 * k, 2.6 * k)]
    side = (SX - ex) * nx + (SY - ey) * ny
    side = side * (1 if ny > 0 else -1)
    out = shaft.copy()
    for x, y, r in knob:
        out |= disc(x, y, r) < 1
    C.put(out, STAIN, 9.6 - 0.55 * np.maximum(0, side + 0.6))

    def thigh(x, y):
        best = np.zeros(np.shape(x))
        for cx, cy, rx, ry in P['thigh']:
            qx, qy = at(cx, cy)
            best = np.maximum(best, 1 - ((x - qx) / (rx * k)) ** 2 - ((y - qy) / (ry * k)) ** 2)
        return np.sqrt(np.maximum(0, best)) * 9 * k

    def drum(x, y):
        t = ((x - ax) * ux + (y - ay) * uy) / long
        q = (x - ax) * nx + (y - ay) * ny
        tt = np.clip(t, 0, 1)
        r = k * np.interp(tt, (0, 0.2, 0.45, 0.7, 0.88, 1), P['girth'])
        off = np.where(t < 0, t * long, np.where(t > 1, (t - 1) * long, 0))
        return np.sqrt(np.maximum(0, r ** 2 - q ** 2 - off ** 2))

    for solid, base, n in ((thigh, P['tone'] - 0.5, 1), (drum, P['tone'], 2)):
        z = solid(SX, SY)
        on = z > 0.4
        if n == 2:                                     # a dark seam where the drumstick lies on the thigh
            C.put(solid(SX - 0.9, SY + 0.5) + solid(SX + 0.5, SY - 1.0) + solid(SX, SY + 1.0) > 0.4, CRUST, 0.6)
        C.put(on, CRUST, 1.8)
        step = P['flake']                              # the flakes keep their places on the leg at any size
        cells = []
        for j in range(int(70 / step) + 1):
            for i in range(int(70 / step) + 2):
                x = (i + 0.5 * (j % 2)) * step + (rnd.rand() - 0.5) * step * 0.8
                y = j * step * 0.86 + (rnd.rand() - 0.5) * step * 0.7
                cells.append((ox + k * (x - 26.74), oy + k * (y - 50.0), *rnd.rand(4)))
        cells.sort(key=lambda c: -(c[0] + 1.4 * c[1]) + 6 * c[2])
        for x, y, _, a, b, c in cells:
            h = float(solid(np.array(x), np.array(y)))
            if h < 1.1:
                continue
            g = 0.6
            gx = float(solid(np.array(x + g), np.array(y)) - solid(np.array(x - g), np.array(y))) / (2 * g)
            gy = float(solid(np.array(x), np.array(y + g)) - solid(np.array(x), np.array(y - g))) / (2 * g)
            m = math.sqrt(gx * gx + gy * gy + 1)
            lit = (-gx * SUN[0] * 0.62 - gy * SUN[1] * 0.62 + 0.62) / m
            tone = base + 4.6 * max(0.0, lit) ** 1.5 + 1.1 * (b - 0.5)
            r = k * step * (0.62 + 0.30 * c)
            turn = a * math.pi
            edge = 1 + 0.35 * (vn(np.arctan2(SY - y, SX - x) * 1.6 + 9, 0 * SX + 7 * b, 1.0, 3) - 0.5)
            C.put(disc(x + 0.55, y + 0.65, r * 1.08, r * 0.84, turn) < edge, CRUST, max(0.8, tone - 2.4))
            body = disc(x, y, r, r * 0.76, turn) < edge
            C.put(body, CRUST, tone)
            lip = body & (disc(x + 0.75, y + 0.85, r, r * 0.76, turn) >= edge)
            C.put(lip, CRUST, tone + (3.6 if lit > 0.93 else 2.4 if lit > 0.78 else 1.5 if lit > 0.45 else 0.9))


# ---- the tea

def tea_box(P):
    x, top, foot, w, taper = P['glass']
    half = w / 2 - taper * np.clip((SY - top) / (foot - top), 0, 1)
    return x, top, foot, w, half


def glass(C, P, tilt):
    """A tall tumbler: clear walls, amber tea with light through it, ice, a lemon wedge on the rim. tilt: 0..1, how far
    the top cube has settled."""
    x, top, foot, w, half = tea_box(P)
    u = (SX - x) / half
    e = 1.2                                           # half the height of the rim's ellipse
    bow = e * np.sqrt(np.clip(1 - u ** 2, 0, 1))
    body = (np.abs(u) < 1) & (SY >= top - bow) & (SY <= foot + bow * 0.9)
    C.put(body & (np.abs(u) > 0.84), PETAL, 5.8 - 1.2 * u)      # clear walls; above the tea the room shows through
    C.put(body & (SY > foot - 2), PETAL, 5.6 - 1.0 * u)
    line = top + P['fill']
    inner = np.abs(SX - x) < half - 1.0
    tea = inner & (SY >= line - bow * 0.8) & (SY <= foot - 1.6 + bow * 0.7)
    v = (SY - line) / (foot - line)
    through = 4.2 + 3.2 * np.exp(-((u - 0.30 + 0.25 * (v - 0.6)) / 0.36) ** 2) * ease(1.5 * v)
    through = through - 1.6 * np.exp(-((u + 0.62) / 0.3) ** 2)
    through = through - 1.2 * np.exp(-((v - 0.16) / 0.12) ** 2)
    C.put(tea, TEA, through)
    C.put(inner & (np.abs(SY - line) < 0.7), TEA, 7.4)
    for i, (cx, cy, r, turn) in enumerate(P['ice']):
        if i == 0:
            cy, turn = cy + 1.2 * tilt, turn + 0.5 * tilt
        cx, cy = x + cx, top + cy
        c, s = math.cos(turn), math.sin(turn)
        a, b = (SX - cx) * c + (SY - cy) * s, -(SX - cx) * s + (SY - cy) * c
        cube = (np.maximum(np.abs(a), np.abs(b)) < r) & inner
        wet = SY > line + 0.8
        C.put(cube & ~wet, PETAL, 6.4 + 1.8 * (b < -r * 0.3) - 1.2 * (a > r * 0.4))
        C.put(cube & wet, TEA, 7.6 + 1.3 * (b < -r * 0.35) - 1.4 * (a > r * 0.4))
    C.put(body & (np.abs(u + 0.80) < 0.10) & (SY > top + 2) & (SY < foot - 3), PETAL, 8.8)


def lemon(C, P):
    """A wedge of lemon on the rim: yellow rind outside, pale pith, two segments."""
    x, y, r, turn = P['lemon']
    c, s = math.cos(turn), math.sin(turn)
    a, b = (SX - x) * c + (SY - y) * s, -(SX - x) * s + (SY - y) * c
    d = np.hypot(a, b) / r
    on = (b < 0.4) & (d < 1)
    C.put(on, LEMON, 4.8)
    C.put(on & (d < 0.80), LEMON, 9.6)
    C.put(on & (d < 0.64) & (b < -0.3), LEMON, 6.4)
    C.put(on & (d < 0.64) & (b < -0.3) & (np.abs(a + 0.45 * b) < 0.5), LEMON, 9.0)


def run(p):
    """The bead at pose p: (how big 0..1, how far down 0..1), or None."""
    if 5 <= p < 10:
        return (p - 4) / 5.0, 0.0
    if 10 <= p < 20:
        return 1.0, ((p - 9) / 10.0) ** 1.15
    return None


def ring(p):
    """How far the wet ring shines, 0..1: it takes the bead and dries again."""
    return float(ease((p - 18) / 3.0) * ease((31 - p) / 8.0))


def settled(p):
    """The top cube's tilt, 0..1: it settles slowly, rests and tips back."""
    return round(4 * float(ease((p - 11) / 5.0) * ease((30 - p) / 6.0))) / 4


def wet(im, P, p):
    """Beads on the glass, the one that runs, and the ring on the wood."""
    x, top, foot, w, taper = P['glass']

    def dab(px, py, name, step, part=1.0):
        px, py = int(round(px)), int(round(py))
        if 0 <= px < N and 0 <= py < N:
            im[py, px] = im[py, px] * (1 - part) + colours(name, np.array(float(step))) * part
    l, r, row = int(round(x - w / 2 + 0.5)), int(round(x + w / 2 - 0.5)), int(round(top))      # the rim: far lip, near lip
    for px in range(l + 1, r):
        dab(px, row - 1, PETAL, 5.4 - 1.6 * (px - l) / (r - l), 0.8)
        dab(px, row + 1, PETAL, 9.2 - 3.0 * (px - l) / (r - l))
    dab(l, row, PETAL, 8.6)
    dab(r, row, PETAL, 5.6)
    for dx, dy, big in P['beads']:
        dab(x + dx, top + dy, PETAL, 8.6)
        if big:
            dab(x + dx, top + dy + 1, TEA, 3.0)
    b = run(p)
    if b:
        size, down = b
        dx, dy = P['run']
        y = top + dy + down * (foot - top - dy + 0.5)
        dab(x + dx, y, PETAL, 9.4, size)
        dab(x + dx, y + 1, PETAL, 6.6, size)
        if down > 0.08:
            dab(x + dx, y - 1, PETAL, 7.4, 0.5)


def puddle(im, P, p):
    """The wet ring: wood a little darker, with a lit lip in front that the bead widens."""
    x, top, foot, w, taper = P['glass']
    shade(im, small(disc(x + 0.3, foot + 0.6, w / 2 + 1.9, 3.1)), 1.6)
    g = ring(p)
    lip = np.abs(disc(x + 0.3, foot + 0.6, w / 2 + 1.5, 2.8) - 1) < 0.17
    lip = small(lip.astype(float)) > 0.36
    for row in range(N):
        for col in range(N):
            if lip[row, col] and row > foot + 1:
                turn = (col - x) / (w / 2)
                v = 0.35 + 0.45 * float(ease((0.3 - turn) / 0.6)) + 0.65 * g * float(ease(1.2 - abs(turn) / 0.9))
                im[row, col] = im[row, col] * (1 - min(0.9, v)) + min(0.9, v) * colours(PETAL, np.array(7.6))


# ---- steam

def steam(P, p):
    """The steam's strength 0..1 at every pixel: two unlike threads along wandering lines, with waves that climb."""
    t = p / BEATS
    out = np.zeros((N, N))
    for x, foot, head, lean, quick, amp, wide, strength, off in P['steam']:
        h = (foot - YY) / (foot - head)                # 0 at the crust, 1 at the top
        swing = np.sin(2 * math.pi * (h * 1.25 - t + off))
        cx = x + lean * ease(h / quick) + amp * (0.25 + h) * swing
        ww = wide * (0.75 + 0.9 * h)
        body = np.exp(-(np.abs(XX - cx) / np.maximum(0.3, ww)) ** 2.4)
        dense = 0.80 + 0.20 * np.sin(2 * math.pi * (h * 1.1 - t + off + 0.3))
        a = strength * body * dense * ease(h / 0.14) * ease((1.0 - h) / 0.45)
        out = np.maximum(out, np.where((h > 0) & (h < 1), a, 0))
    return out


# ---- the plan

PLAN = {
    True: dict(
        window=(5, 44, 19), rail=22, table=39, plate=(24.5, 51.5, 25.5, 9.6), flat=0.46,
        bread=[(17.5, 50.6, 12.6, -0.35, 2.4, -0.9), (24, 47.2, 13, -0.75, 2.4, 0.2)],
        pickles=[(44.6, 51.8, 4.7, 0.74, 2.2, -0.5), (37.6, 54.4, 5.0, 0.74, 0.4, 0.0), (29.6, 56.2, 5.2, 0.74, 1.5, 0.3)],
        seed=1, k=1.03, leg=(25.0, 40), ham=(4.5, 2.4), ankle=(-12.6, -5.8), bone=7.0, girth=(9.0, 9.0, 7.4, 4.6, 3.1, 2.7),
        thigh=[(9.5, -3.6, 12, 8), (13, 2.4, 9.6, 8)], tone=2.8, flake=3.913,
        glass=(55, 16, 53, 14.5, 1.3), fill=5.0, ice=[(-2.2, 5.2, 2.7, 0.35), (3.1, 7.8, 2.4, -0.3), (-2.4, 12.4, 2.5, 0.9)],
        lemon=(50.0, 15.6, 5.2, -0.45),
        beads=[(0, 13, 0), (4, 11, 0), (5, 17, 1), (1, 21, 1), (3, 27, 1), (6, 24, 0), (-5, 28, 0), (0, 32, 1), (5, 33, 0)],
        run=(-2, 13), soak=3.6,
        steam=[(21, 29, -4, -4, 1.1, 2.2, 1.7, 0.90, 0.0), (34, 27, 4, 3, 1.1, 1.5, 1.3, 0.80, 0.45)]),
    False: dict(
        rail=27, table=45, plate=(23.5, 55.2, 24, 7.6), flat=0.42,
        bread=[(16.5, 54.3, 11.1, -0.35, 2.0, -0.9), (22.6, 51.6, 11.4, -0.75, 2.0, 0.2)],
        pickles=[(42.6, 55.4, 4.3, 0.72, 2.2, -0.5), (36.2, 57.6, 4.6, 0.72, 0.4, 0.0), (28.8, 58.9, 4.8, 0.72, 1.5, 0.3)],
        seed=1, k=0.92, leg=(24.6, 46.0), ham=(4.5, 2.4), ankle=(-12.6, -5.8), bone=7.0, girth=(9.0, 9.0, 7.4, 4.6, 3.1, 2.7),
        thigh=[(9.5, -3.6, 12, 8), (13, 2.4, 9.6, 8)], tone=2.8, flake=3.913,
        glass=(55.5, 31, 57, 13, 1.2), fill=4.0, ice=[(-1.9, 4.2, 2.4, 0.35), (2.7, 6.6, 2.1, -0.3), (-2.2, 10.2, 2.1, 0.9)],
        lemon=(51.0, 31.4, 4.4, -0.45), beads=[(4, 9, 0), (0, 11, 0), (5, 14, 1), (1, 17, 1), (3, 21, 1), (-5, 22, 0)],
        run=(-2, 11), soak=3.0,
        steam=[(12.5, 38, 3, -7, 0.27, 1.2, 1.4, 0.90, 0.0), (21, 38, 27.2, 1, 1.0, 0.8, 1.2, 0.8, 0.45)]),
}

_STILL = {}


def still(art):
    """What never moves: the room with the plate's shadow, and the plate with everything on it."""
    if art not in _STILL:
        P = PLAN[art]
        im = room(P, art)
        x, y, rx, ry = P['plate']
        shade(im, small(disc(x + 2.0, y + 2.6, rx + 0.6, ry + 0.4)), 2.5)
        C = Cut()
        plate(C, P)
        bread(C, P)
        stain(C, P)
        leg(C, P)
        pickles(C, P)
        _STILL[art] = im, C
    return _STILL[art]


def gloss(P, p):
    """Steps the oil's shine adds, a soft patch that slides along the leg and back."""
    go = math.sin(2 * math.pi * p / BEATS)
    x, y = P['leg'][0] + P['k'] * (1 + 7 * go), P['leg'][1] - P['k'] * (3 - 3 * go)
    return 2.4 * np.exp(-((XX - x) / (7 * P['k'])) ** 2 - ((YY - y) / (6 * P['k'])) ** 2)


def frame_at(p, art):
    P = PLAN[art]
    im0, C = still(art)
    im = im0.copy()
    puddle(im, P, p)
    a = steam(P, p)
    G = Cut()
    glass(G, P, settled(p))
    G.lay(im)
    wet(im, P, p)
    L = Cut()
    lemon(L, P)
    L.lay(im)
    if not art:
        a[:28, 10:55] = 0
    a = np.round(a * 8)[..., None] / 8                 # the steam rises behind the crust, or it turns the red pink
    im = im * (1 - a) + colours(PETAL, 7.6 * np.ones((N, N))) * a
    C.lay(im, gloss(P, p), CRUST)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'plate')


if __name__ == '__main__':
    skies = {'wall': [(y, hexc(film(False)[0][y, 32])) for y in (0, 12, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
