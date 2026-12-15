"""norfolk-tugs: Norfolk Tugs, of the Virginia series.

The picture. Sunrise in Norfolk harbour. A huge container ship, blue-green with her boxes stacked high, comes in from the left
past hazy cranes, and two tugs have their bows against her side: near us a sturdy yellow one with a cream wheelhouse and a
fat coral funnel, and by the ship's bow a smaller red one with a blue funnel, seen more from astern. The sun stands low on
the right beyond the far shore and lays a peach path on cool blue water. Gulls wheel over the open water.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the yellow tug puffs, the water boils up
white behind her, and the ship gives way by a pixel, then another; a low wave runs forward along the hull and lifts the red
tug, who answers with a small puff; the wash thins, the ship eases back, and the water is as calm as it began. The gulls
go round once.

The face. The same scene, lower: the ship's top stays under the date, the cranes stand in the right side column, and nothing
at x 10-54 above row 28 changes. The art version comes closer.

The boats are small models in metres (`Mesh`): quads with a material each, drawn through one camera with a depth buffer, each
pixel taking the one tone it shows most of. Colours are invented; nobody's livery, no names, marks or flags.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'norfolk-tugs'
FRAMES, SPEED = 48, 200
META = {"title": "Norfolk Tugs", "category": "creative",
        "description": "Two tugboats nudge a huge container ship past the cranes of Norfolk harbor at sunrise as gulls "
                       "wheel over the water. #virginia #tugboat #pixelart"}
TEXT = ('#083624', '#600840')         # the series' pair: relative luminance 0.312 or more behind it

# the series' ramps, as its opener sets them, and this design's own (va_norfolk_*): shadow (0) .. full light (10)
pk.register_ramps({
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # the harbour: deep blue (0-2), morning blue (3-5), silver-blue (6-7), rose and peach shine (8-10)
    'va_norfolk_bay': pk.make_ramp(['#1C3C78', '#2E5C9C', '#4A82BC', '#74A8D4', '#A6CAE4', '#E4D6E0', '#FFE2BC']),
    # the ship's hull: blue-green
    'va_norfolk_ship': pk.make_ramp(['#0C2A48', '#12405C', '#1C5C70', '#2E7E88', '#5CA8A4', '#A6D4C0']),
    # the near tug's yellow
    'va_norfolk_gold': pk.make_ramp(['#5A2C48', '#9C5038', '#D88A2C', '#F8B838', '#FFDA6C', '#FFF2B8']),
    # the far tug's red, and the near one's funnel
    'va_norfolk_red': pk.make_ramp(['#3E1038', '#7C1C40', '#B8303C', '#E4503E', '#FF8660', '#FFC4A0']),
    # rubber, glass and soot
    'va_norfolk_dark': pk.make_ramp(['#14122E', '#1E2044', '#2E3560', '#4A5684', '#7C8CB4']),
    # cranes and shore in haze
    'va_norfolk_haze': pk.make_ramp(['#4E64AC', '#6E84C4', '#92A4D6', '#B8BEE2', '#DACEE2', '#F6DCD8']),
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


def vn(x, y, scale=4.0, seed=0, wrap=None):
    """Smooth value noise in 0..1 on arrays, features about `scale` across; wrap: cells after which x repeats."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    x1 = x0 + 1
    if wrap:
        x0, x1 = x0 % wrap, x1 % wrap
    a, b = _hash(x0, y0, seed), _hash(x1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x1, y0 + 1, seed)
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


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + arr(c) * a


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the plan, for the art version and the face
# sky: (row, step of va_sky); sun: (x, row, radius); hor: the horizon's row; eye: metres above the water; f: pixels per
# metre at one metre; ship: her stem (right of the axis, away) in metres; deep: how much the long lens's flat view of
# the foam on the water is opened out; tiers: boxes high; mix: the draw of their colours; tugs: (stem's place along the
# ship, metres aft of her stem; heading against the ship's side, degrees; size; colours); cranes: (kind, x, foot's row,
# size); ring: the middle of the gulls' ring, its half width and half height; marks: (boat, x, y, wide, high, ramp,
# step) painted by hand on the ship (0), the yellow tug (1) or the red one (2)
PLAN = {
    False: dict(sky=[(0, 2.9), (10, 4.0), (20, 5.2), (28, 6.6), (36, 7.6), (42, 8.4)], sun=(51.5, 37.5, 2.9),
                hor=42, eye=13.5, f=590, ship=(19, 620), deep=0.25, tiers=4, mix=31, cranes=[('up', 57, 42, 1.0), ('level', 41, 42, 0.75)],
                tugs=[(22, 50, 0.98, 'gold'), (5, 57, 0.72, 'red')], ring=None, gulls=2,
                marks=[(0, 32, 41, 3, 1, 'va_white', 4.5), (1, 15, 50, 2, 3, 'va_bluebell', 3.0)]),
    True: dict(sky=[(0, 2.6), (8, 4.2), (16, 5.6), (22, 7.2), (28, 8.0), (33, 8.6)], sun=(50.5, 28.0, 3.6),
               hor=33, eye=14, f=280, ship=(20.5, 248), deep=0.6, tiers=5, mix=12, cranes=[('up', 56, 33, 1.25), ('level', 39, 33, 0.85)],
               tugs=[(21, 50, 0.95, 'gold'), (5, 57, 0.68, 'red')], ring=(25, 7, 18, 4), gulls=3,
               marks=[(1, 14, 44, 2, 3, 'va_bluebell', 3.0), (1, 18, 44, 3, 1, 'va_norfolk_dark', 4.0), (2, 39, 44, 10, 1, 'va_bluebell', 5.4)]),
}

# ---- models in metres

TURN = math.radians(17)               # the ship heads right and this much toward us
AHEAD = np.array([math.cos(TURN), -math.sin(TURN), 0.0])
OUT = np.array([-math.sin(TURN), -math.cos(TURN), 0.0])      # out of the side we see
LIGHT = np.array([0.80, 0.18, 0.57])  # toward the sun: low on the right, a little beyond the ship


class Mesh:
    """Quads in metres, each with a ramp and a step."""

    def __init__(self):
        self.quads, self.names = [], []

    def mat(self, name, step):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name) * 1000 + int(round(min(10, max(0, step)) * 10))

    def quad(self, pts, name, step, lit=2.2, flat=False):
        """A quad; its tone is `step` plus `lit` times how squarely it faces the sun."""
        p = np.array(pts, float)
        n = np.cross(p[2] - p[0], p[3] - p[1])
        size = np.linalg.norm(n)
        if size < 1e-9:
            return
        n = n / size
        if n @ (p.mean(0) - np.array([0, 0, 14.0])) > 0:              # light the side we see
            n = -n
        s = step if flat else step + lit * float(n @ LIGHT)
        self.quads.append((p, self.mat(name, round(s * 2) / 2)))

    def box(self, place, s0, s1, t0, t1, z0, z1, name, step, top=None, front=None, rake=0.0, lit=2.2):
        """An upright box in a boat's own frame: s along her, t out to our side. rake: its front's top leans back."""
        def q(s, t, z):
            return place(s - (rake * (z - z0) / (z1 - z0) if s == s1 else 0), t, z)
        a, b = front or (name, step)
        self.quad([q(s0, t0, z0), q(s1, t0, z0), q(s1, t0, z1), q(s0, t0, z1)], name, step, lit)
        self.quad([q(s1, t1, z0), q(s0, t1, z0), q(s0, t1, z1), q(s1, t1, z1)], name, step, lit)
        self.quad([q(s1, t0, z0), q(s1, t1, z0), q(s1, t1, z1), q(s1, t0, z1)], a, b, lit)
        self.quad([q(s0, t1, z0), q(s0, t0, z0), q(s0, t0, z1), q(s0, t1, z1)], name, step, lit)
        a, b = top or (name, step)
        self.quad([q(s0, t0, z1), q(s1, t0, z1), q(s1, t1, z1), q(s0, t1, z1)], a, b, lit)

    def draw(self, P):
        """The picture: colour and cover. Every sample goes to the nearest quad, every pixel to its commonest tone."""
        S = 7
        M = N * S
        depth, seen = np.full((M, M), np.inf), np.full((M, M), -1)
        for p, m in self.quads:
            if p[:, 1].min() < 5:
                continue
            u = (32 + P['f'] * p[:, 0] / p[:, 1] + 0.5) * S - 0.5
            v = (P['hor'] - P['f'] * (p[:, 2] - P['eye']) / p[:, 1] + 0.5) * S - 0.5
            w = 1 / p[:, 1]
            for a, b, c in ((0, 1, 2), (0, 2, 3)):
                area = (u[b] - u[a]) * (v[c] - v[a]) - (u[c] - u[a]) * (v[b] - v[a])
                if abs(area) < 1e-9:
                    continue
                x0, x1 = max(0, math.ceil(min(u[a], u[b], u[c]))), min(M - 1, math.floor(max(u[a], u[b], u[c])))
                y0, y1 = max(0, math.ceil(min(v[a], v[b], v[c]))), min(M - 1, math.floor(max(v[a], v[b], v[c])))
                if x0 > x1 or y0 > y1:
                    continue
                gy, gx = np.mgrid[y0:y1 + 1, x0:x1 + 1]
                lb = ((gx - u[a]) * (v[c] - v[a]) - (u[c] - u[a]) * (gy - v[a])) / area
                lc = ((u[b] - u[a]) * (gy - v[a]) - (gx - u[a]) * (v[b] - v[a])) / area
                la = 1 - lb - lc
                far = 1 / np.maximum(1e-9, la * w[a] + lb * w[b] + lc * w[c])
                d = depth[y0:y1 + 1, x0:x1 + 1]
                on = (la >= -1e-9) & (lb >= -1e-9) & (lc >= -1e-9) & (far < d)
                d[on] = far[on]
                seen[y0:y1 + 1, x0:x1 + 1][on] = m
        col, cov = np.zeros((N, N, 3)), np.zeros((N, N), bool)
        for y in range(N):
            for x in range(N):
                v, n = np.unique(seen[y * S:(y + 1) * S, x * S:(x + 1) * S], return_counts=True)
                on = v >= 0
                if n[on].sum() * 2 >= S * S:
                    pick = int(v[on][np.argmax(n[on])])
                    col[y, x], cov[y, x] = colours(self.names[pick // 1000], np.array(pick % 1000 / 10)), True
        lone = cov & ~np.roll(cov, 1, 1) & ~np.roll(cov, -1, 1)       # no single pixel stands out of a top line
        cov[lone] = False
        return col, cov


def place_at(origin, ahead, size=1.0):
    """A boat's own frame: s metres forward of her stem, t out toward our side of her, z up."""
    side = np.array([ahead[1], -ahead[0], 0.0])
    if side[1] > 0:
        side = -side
    o = np.array([origin[0], origin[1], 0.0])
    return lambda s, t, z: o + size * (s * ahead + t * side + np.array([0, 0, z]))


def loft(M, place, stations, levels, half, stem, name_at):
    """A hull's skin: half(s, z) its half width; stem(z): how far forward it reaches there;
    name_at(i, s): ramp and step of the panel at level i."""
    for s0, s1 in zip(stations, stations[1:]):
        for i in range(len(levels(s0)) - 1):
            a, b = levels(s0)[i], levels(s0)[i + 1]
            c, d = levels(s1)[i], levels(s1)[i + 1]
            for way in (1, -1):
                q = [place(min(s, stem(z)), way * half(s, z), z) for s, z in ((s0, a), (s1, c), (s1, d), (s0, b))]
                M.quad(q if way == 1 else q[::-1], *name_at(i, (s0 + s1) / 2))


BOXES = [('va_brick', 5.0), ('va_white', 5.0), ('va_norfolk_ship', 6.4), ('va_marsh', 5.6), ('va_bluebell', 4.8),
         ('va_redbud', 5.0), ('va_norfolk_ship', 5.0)]
COOL = [('va_white', 3.0), ('va_norfolk_ship', 5.8), ('va_bluebell', 4.2), ('va_marsh', 4.6)]


def ship(P):
    """The container ship: a flared bow, a plum boot stripe, a pale rail, and boxes in stacks of unlike height."""
    M = Mesh()
    place = place_at(P['ship'], AHEAD)

    def deck(s):
        return 11.5 + 4.0 * ease((s + 26) / 12)

    def stem(z):
        return -8.5 + 8.5 * z / 15.5                                  # it rakes forward as it rises

    def half(s, z):
        full = 32 - 12 * z / 15.5
        return 14.0 * math.sin(math.pi / 2 * min(1, max(0, (stem(z) - s) / full))) ** 0.8

    def skin(i, s):
        return [('va_norfolk_red', 1.8), ('va_norfolk_ship', 3.0), ('va_norfolk_ship', 3.6), ('va_white', 4.6)][i] + (2.6,)
    stations = [-190, -120, -80, -60, -45, -36, -30, -26, -22, -18, -15, -12, -9, -7, -5, -3, -1.5, 0]
    loft(M, place, stations, lambda s: [0, 2.0, 7.0, deck(s) - 1.0, deck(s)], half, stem, skin)
    for a, b in zip(stations, stations[1:]):
        M.quad([place(a, half(a, 15), deck(a) - 1), place(b, half(b, 15), deck(b) - 1),
                place(b, -half(b, 15), deck(b) - 1), place(a, -half(a, 15), deck(a) - 1)], 'va_brick', 3.0)
    long, high, used = 8.6, 3.3, {}
    for i in range(22):                                               # bays, from the bow aft, nearly all of one height
        s1 = -26 - i * (long + 0.3)
        tiers = P['tiers'] - (2 if i == 0 else 1 if i in (4, 5) else 0)
        for j in range(tiers):
            for row, (t0, t1) in enumerate(((4.7, 14), (-4.6, 4.7), (-14, -4.6))):
                kinds = COOL if j < 2 and row == 0 else BOXES          # calm colours behind the near tug's roof
                near = {used.get(q, ('',))[0] for q in ((i - 1, j, row), (i, j - 1, row), (i, j, row - 1), (i - 1, j - 1, row),
                                                        (i, j - 1, row - 1), (i - 1, j + 1, row), (i, j - 1, row + 1))}
                start = int(97 * _hash(i, 3 * j + row, P['mix']))
                name, step = next((b for b in (kinds[(start + n) % len(kinds)] for n in range(len(kinds))) if b[0] not in near),
                                  kinds[start % len(kinds)])
                used[i, j, row] = name, step
                z = 11.5 + j * high
                M.box(place, s1 - long, s1, t0, t1, z, z + high, name, step)
    M.half = half
    return M


TUGS = {'gold': dict(hull='va_norfolk_gold', step=5.2, rail='va_white', house='va_white', roof=('va_norfolk_red', 5.4),
                     funnel='va_norfolk_red', deck=('va_brick', 4.0)),
        'red': dict(hull='va_norfolk_red', step=5.0, rail='va_white', house='va_white', roof=('va_bluebell', 4.4),
                    funnel='va_bluebell', deck=('va_marsh', 4.6))}


def tug(P, spec, ship_half):
    """A harbour tug, 23 m by 10: high bow, dark fender all round, a house, a tall wheelhouse forward, a fat funnel aft."""
    along, angle, size, kind = spec
    K = TUGS[kind]
    M = Mesh()
    a = math.radians(angle)
    ahead = math.cos(a) * AHEAD - math.sin(a) * OUT
    touch = np.array([*P['ship'], 0.0]) - along * AHEAD + (ship_half(-along, 5.0) + 0.6) * OUT
    place = place_at(touch[:2], ahead, size)

    def deck(s):
        return 3.2 + 3.0 * max(0, (s + 17) / 17) ** 1.6

    def half(s, z):
        fore = math.sqrt(max(0, 1 - ((s + 7.5) / 7.5) ** 2)) if s > -7.5 else 1
        aft = math.sqrt(max(0, 1 - ((-19 - s) / 5.0) ** 2)) if s < -19 else 1
        return 4.9 * min(fore, aft) * (0.86 + 0.14 * min(1, z / 2.5))

    def skin(i, s):
        return [('va_norfolk_dark', 1.6, 1.0), (K['hull'], K['step'], 2.6), ('va_norfolk_dark', 2.0, 2.0)][i]
    stations = [-23.9, -23, -21.5, -19, -15, -11, -7.5, -5.5, -3.5, -2, -1, -0.3, 0]
    loft(M, place, stations, lambda s: [0, 0.75 if size > 0.8 else 1.1, deck(s) - 0.95, deck(s)], half, lambda z: -0.9 + 0.2 * z, skin)
    for p, q in zip(stations, stations[1:]):
        M.quad([place(p, half(p, 3), deck(p) - 0.5), place(q, half(q, 3), deck(q) - 0.5),
                place(q, -half(q, 3), deck(q) - 0.5), place(p, -half(p, 3), deck(p) - 0.5)], *K['deck'])
    M.box(place, -17.0, -4.6, -3.3, 3.3, 2.6, 6.7, K['house'], 5.4, top=('va_white', 5.4))
    M.box(place, -17.4, -4.0, -3.7, 3.7, 6.7, 7.5, *K['roof'])
    M.box(place, -10.9, -5.2, -2.8, 2.8, 7.5, 9.0, K['house'], 7.0)
    M.box(place, -10.9, -5.2, -2.8, 2.8, 9.0, 11.3, 'va_norfolk_dark', 2.4, front=('va_norfolk_dark', 4.0))
    M.box(place, -11.7, -4.4, -3.4, 3.4, 11.3, 12.5, *K['roof'])
    M.box(place, -16.6, -12.6, -1.9, 1.9, 7.4, 11.6, K['funnel'], 5.0)
    M.box(place, -16.8, -12.4, -2.1, 2.1, 11.6, 12.8, 'va_norfolk_dark', 1.6)
    M.funnel = place(-14.6, 0, 13.0)
    M.mast = place(-8.6, 0, 12.5), place(-9.3, 0, 17.0)
    M.stern, M.stem, M.ahead = place(-24, 0, 0), place(0, 0, 0), ahead
    M.size = size
    return M


def pixel(P, p):
    return 32 + P['f'] * p[0] / p[1], P['hor'] - P['f'] * (p[2] - P['eye']) / p[1]


# ---- sky, shore and cranes

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['sun']
    s = s + 1.6 * np.exp(-((XX - x) / (4.2 * r)) ** 2 - ((YY - y) / (2.4 * r)) ** 2)
    im = colours('va_sky', whole(s, 3))
    disc = (np.hypot(XX - x, YY - y) < r)
    im[disc] = arr('#FFF9DC')
    return im


def stroke(im, x0, y0, x1, y1, c):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) or 1
    for i in range(n + 1):
        dot(im, int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), c)


def crane(im, kind, x, foot, z):
    """A hazy quay crane. Legs end under the beam and the boom leaves from its end, so that nothing crosses."""
    c, d = colours('va_norfolk_haze', np.array(2.0)), colours('va_norfolk_haze', np.array(3.2))
    top = foot - int(round(13 * z))
    if kind == 'up':                                                  # the boom stands raised, leaning over the water
        for i in (0, int(round(5 * z))):
            stroke(im, x + i, foot - 1, x + i, top + 1, c)
        stroke(im, x - 1, top, x + int(round(7 * z)), top, c)
        for i in (0, 1):
            stroke(im, x - 1 + i, top - 1, x - 1 + i - int(round(5 * z)), top - int(round(13 * z)), c if i == 0 else d)
        stroke(im, x + 1, top - 1, x + int(round(4 * z)), top - int(round(5 * z)), d)
        stroke(im, x + 1, foot - 4, x + int(round(4 * z)), foot - 4, d)
    else:                                                             # the boom lies level, held by one stay
        for i in (0, int(round(4 * z))):
            stroke(im, x + i, foot - 1, x + i, top + 1, d)
        stroke(im, x - int(round(8 * z)), top, x + int(round(6 * z)), top, d)
        stroke(im, x - int(round(6 * z)), top - 1, x, top - int(round(4 * z)), d)


def shore(im, P):
    h = P['hor']
    top = np.round(h - 1.6 - 1.5 * vn(XX, 0 * XX, 5.0, 3) - 0.8 * (XX < 50))
    for c in P['cranes']:
        crane(im, c[0], c[1], h, c[3])
    on = (YY >= top) & (YY < h)
    im[on] = colours('va_norfolk_haze', np.array(2.6))


# ---- the water

def bay(P, p):
    """The harbour's step: pale far off, blue near us, long level ripples, the sun's path on the right."""
    down = np.maximum(YY - P['hor'], 0)
    s = np.interp(down, [0, 3, 8, 16, 30], [7.0, 6.0, 4.9, 4.0, 3.0])
    still_ = vn(XX / (1 + 0.05 * down), YY * 2.3, 5.0, 60) - 0.5
    moving = vn(XX + 96.0 * p / BEATS / 2, YY // 2 * 7.0, 6.0, 61, wrap=8) - 0.5
    s = s + 1.5 * still_ + 1.2 * moving * ease(down / 6)
    x = P['sun'][0]
    wide = 2.6 + 0.16 * down
    path = np.exp(-((XX - x - 3.0 * (_hash(0 * XX, YY, 8) - 0.5)) / wide) ** 2)
    return np.where((YY.astype(int) - P['hor']) % 2 == 0, s + 4.6 * path, s + 1.2 * path)


def bump(p, a, b, c, d):
    """Up over poses a-b, held, down over c-d."""
    return float(ease((p - a) / (b - a)) * (1 - ease((p - c) / (d - c))))


def pushed(p):
    """How far the ship and tugs have gone, in whole pixels."""
    return int(p >= 8) + int(p >= 13) - int(p >= 24) - int(p >= 28)


def lifted(p):
    """The red tug's rise as the low wave passes under her."""
    return int(15 <= p < 20)


def wash(P, M, p, way):
    """White water behind a tug: 0..1 per pixel, laid out in metres astern of her, sliding away."""
    down = np.maximum(YY - P['hor'], 0.5) / P['f']
    far = P['eye'] / down
    X, Y = (XX - 32) / P['f'] * far - M.stern[0], P['deep'] * (far - M.stern[1])
    back = -(X * M.ahead[0] + Y * M.ahead[1]) / M.size
    side = (X * M.ahead[1] - Y * M.ahead[0]) / M.size
    half = 7.0 + 0.9 * np.maximum(back, 0)
    foam = vn(back - 42.0 * p / BEATS * 2, side * 1.3, 3.5, 71, wrap=12)
    reach = 6 + 26 * way
    a = ease((half - np.abs(side)) / 2.2) * ease((back + 2.5) / 2) * ease((reach - back) / 9)
    churn = np.exp(-((np.abs(side) - 6.4) / 1.5) ** 2) * ease((back + 23) / 14) * (back < 1)     # and along her side
    a = np.maximum(a, churn * ease(way * 1.6))
    return np.where(YY > P['hor'] + 3, np.clip(a * (0.45 + 1.25 * foam) * (0.3 + 0.85 * way), 0, 1), 0)


def swell(P, p):
    """The low wave that runs forward along the ship's side from the yellow tug to the red one: 0..1."""
    if not 9 <= p <= 24:
        return 0 * XX
    down = np.maximum(YY - P['hor'], 0.5) / P['f']
    far = P['eye'] / down
    X, Y = (XX - 32) / P['f'] * far - P['ship'][0], P['deep'] * (far - P['ship'][1])
    s, t = X * AHEAD[0] + Y * AHEAD[1], X * OUT[0] + Y * OUT[1]
    mid = -50 + 5.0 * (p - 9) - 0.35 * (t - 14)
    a = np.exp(-((s - mid) / 3.0) ** 2) * ease((46 - t) / 22) * (t > 10)
    return a * bump(p, 8, 11, 20, 25)


# ---- smoke and gulls

PUFF = [(0.0, 0.0, 1.2), (-2.6, -2.0, 1.9), (-5.6, -3.2, 2.5), (-9.0, -4.0, 2.9)]


def puff(im, P, x, y, p, start, size, top):
    """One soft puff that leaves a funnel, drifts astern, widens and thins; it stays under row `top`."""
    q = p - start
    if not 0 <= q <= 14:
        return
    a = np.zeros((N, N))
    for i in range(3):                                                # three billows, each leaving a pose and a half later
        u = (q - 1.5 * i) / 11.0
        if not 0 < u < 1:
            continue
        k = [np.interp(u * 3, range(4), [b[j] for b in PUFF]) for j in range(3)]
        d = np.hypot((XX - x - k[0] * size) / 1.15, YY - max(top + 1 + k[2] * size, y - 1.5 + k[1] * size)) / (k[2] * size)
        a = np.maximum(a, ease(1.45 - d * 1.15) * ease(u * 5) * (1 - ease((u - 0.45) / 0.55)) * (1 - 0.1 * i))
    a = np.round(a * 5) / 5 * (YY >= top)
    im[:] = im * (1 - 0.92 * a[..., None]) + arr('#F0ECF6') * 0.92 * a[..., None]


# wings in a shallow M, one longer; seen side on, banking, and with the wings down
GULL = {'w': '#FFFCF2', 'g': '#A9B6DA', 'd': '#3E4678', 'b': '#F0984C'}
GULLS = {'up': ['d.....d.', '.gg..g..', '..gwwwb.', '..ww....'], 'mid': ['.gg..gg..', 'd..gg..d.', '...wwwb..', '..ww.....'],
         'bank': ['......d', '....gg.', '..wgwwb', '.wgg...', '.d.....']}


def gulls(im, P, p, art):
    for i in range(P['gulls']):
        # on the face each has its own narrow ring in a side column, clear of the clock
        cx, cy, rx, ry = P['ring'] or ((4, 14, 0.4, 6), (59, 6, 0.4, 3))[i]
        u = 2 * math.pi * (p / BEATS + i / P['gulls'] + 0.06)
        x, y = cx + rx * math.cos(u), cy + ry * math.sin(u)
        rows = GULLS['bank' if abs(math.cos(u)) > 0.86 else 'up' if (p + 5 * i) % 8 < 3 else 'mid']
        right = math.sin(u) < 0                                       # above the middle they fly right, below it left
        for j, row in enumerate(rows):
            row = row if right else row[::-1]
            for k, ch in enumerate(row):
                if ch != '.':
                    dot(im, int(round(x)) + k - 4, int(round(y)) + j - 2, GULL[ch])


# ---- composing

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        back = sky(P)
        shore(back, P)
        hull = ship(P)
        boats = [tug(P, s, hull.half) for s in P['tugs']]
        parts = [hull.draw(P)]
        for M in boats:
            col, cov = M.draw(P)
            (x0, y0), (x1, y1) = pixel(P, M.mast[0]), pixel(P, M.mast[1])
            n = int(round(y0 - y1))
            for i in range(n + 1):                                    # a bare raked mast
                x, y = int(round(x0 + (x1 - x0) * i / n)), int(round(y0 - i))
                if 0 <= x < N and 0 <= y < N and not cov[y, x]:
                    col[y, x], cov[y, x] = colours('va_norfolk_dark', np.array(3.0)), True
            parts.append((col, cov))
        for b, x, y, wide, high, name, step in P['marks']:            # a door, a window, a clean deck edge
            parts[b][0][y:y + high, x:x + wide] = colours(name, np.array(step))
        _STILL[art] = back, parts, boats
    return _STILL[art]


def slid(part, dx, dy):
    """A boat's picture moved by whole pixels; the ship's cut end is carried on to the panel's edge."""
    col, cov = np.roll(part[0], (dy, dx), (0, 1)), np.roll(part[1], (dy, dx), (0, 1))
    for i in range(dx):
        col[:, i], cov[:, i] = col[:, dx], cov[:, dx]
    if dy < 0:
        cov[dy:] = False
    return col, cov


def mirrored(im, part, P, p, strength, squash, reach, tint):
    """A boat's broken reflection: each column turned over at its own waterline, rows in pairs that sway a pixel."""
    col, cov = part
    feet = [int(np.nonzero(cov[:, x])[0].max()) if cov[:, x].any() else -1 for x in range(N)]
    low = int(np.argmax(feet))
    feet = [max(feet[low], v) if v >= 0 and x > low and reach < 20 else v for x, v in enumerate(feet)]
    for x in range(N):
        for y in range(P['hor'] + 2, N):
            q = x + int(round(1.1 * math.sin(2 * math.pi * (y // 2 * 0.31 + p * 2 / BEATS))))
            if not 0 <= q < N or feet[q] < 0 or y <= feet[q]:
                continue
            d = y - feet[q]
            src = feet[q] + 1 - int(round(d * squash))
            if src < 0 or not cov[src, q]:
                continue
            a = strength * (1 if d % 2 else 0.6) * max(0, 1 - d / reach)
            im[y, x] = im[y, x] * (1 - a) + (0.72 * col[src, q] + 0.28 * arr(tint)) * a


def frame_at(p, art):
    P = PLAN[art]
    back, parts, boats = still(art)
    im = back.copy()
    dx = pushed(p)
    moved = [slid(parts[0], dx, 0), slid(parts[1], dx, 0), slid(parts[2], dx, -lifted(p))]
    sea = YY >= P['hor']
    s = bay(P, p) + 2.0 * whole(swell(P, p), 4)
    water = colours('va_norfolk_bay', whole(s, 2))
    im[sea] = water[sea]
    for part, a, sq, reach in zip(moved, (0.62, 0.66, 0.66), (1.2, 1.2, 1.2), (14, 22, 22)):
        mirrored(im, part, P, p, a, sq, reach, '#2A5698')
    push = [bump(p, 4, 10, 17, 27), 0.55 * bump(p, 15, 19, 22, 29)]
    ship_col, ship_cov = moved[0]
    im[ship_cov] = ship_col[ship_cov]
    for M, way in zip(boats, push):
        a = whole(wash(P, M, p, way), 4) * ~ship_cov
        im = im * (1 - a[..., None]) + arr('#F4F4F2') * a[..., None]
    order = (2, 1)
    for i in order:
        col, cov = moved[i]
        im[cov] = col[cov]
    for M, start, size, _ in ((boats[0], 4, 1.25, 0), (boats[1], 16, 0.95, 0)):
        x, y = pixel(P, M.funnel)
        puff(im, P, x + 1, y, p, start, size, 0 if art else 29)
    gulls(im, P, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'harbour')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
