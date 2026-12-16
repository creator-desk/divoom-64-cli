"""grain-elevator-row: a row of old wooden grain elevators over a prairie railway siding at sunset.

Five elevators go away from us along the track: faded red, faded green, silver tin, bare grey timber and one more red. Each is a tall plain box with sloped shoulders and a narrow cupola under its own low gable.
Their tops and their feet lie on lines that fall toward the low sun on the left, so every left edge is warm and every right wall and roof is in shade. A rust brown freight car stands on the siding, a drive shed at the foot of the nearest elevator, and ripe wheat fills the near corner.
There are no names, marks or numbers on anything.

The loop (48 frames at 200 ms, on a three-frame beat): swallows sweep round the cupolas in one loose ring, and each comes back to the place it left; one breath of wind crosses the wheat; the lamp in the drive shed warms up, throws a little light on the ground and fades.
The clock face is the same place seen from farther off, with the tallest elevator at the right and the row stepping down under the text.

Land holds the one vanishing point that the rails, sleepers and freight car share. elevator(), shed() and boxcar() draw the buildings and the car, swallows() the birds over the open sky, and wheat() the crop and the wind. PLAN holds the places for both versions.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grain-elevator-row'
FRAMES, SPEED = 48, 200
META = {"title": "Elevator Row", "category": "nature",
        "description": "A row of old wooden grain elevators, faded red and green, stands over a prairie railway siding in Alberta at sunset, as swallows sweep round the rooftops and a freight car waits on the rails. "
                       "#alberta #prairie #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')
FINE = ('ab_evening',)                         # ramps laid in quarter steps; the others in half steps


# The ramps copied from the opener of the series (moraine_lake_canoes.py), shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # golden prairie evening: blue (0-1), lilac (2-3), rose (4-5), gold peach (6-7), gold (8-9), pale gold (10)
    'ab_evening': pk.make_ramp(['#4A78D2', '#8A94DC', '#D8A2C8', '#FFB488', '#FFCC66', '#FFF0A8']),
    # prairie night and the Milky Way: ink (0-1), deep blue (2-4), blue (5-6), lilac blue (7-8), star cream (9-10)
    'ab_night': pk.make_ramp(['#040A28', '#081B4C', '#133876', '#3456A4', '#8C96D2', '#FFF4DE']),
    # ripe wheat: plum (0-1), copper (2-3), amber (4-5), gold (6-7), straw (8-10)
    'ab_wheat': pk.make_ramp(['#5C3254', '#A45E48', '#E0983E', '#FAC856', '#FFE48E', '#FFF8D4']),
    # faded red paint of an elevator or a barn: plum (0-1), maroon (2-3), faded red (4-6), chalky rose (7-8), pale (9-10)
    'ab_barn_red': pk.make_ramp(['#321240', '#6A2246', '#A64248', '#D0705E', '#F0AC8E', '#FFE4CC']),
    # faded green paint: ink green (0-1), bottle (2-3), faded green (4-6), chalky green (7-8), pale (9-10)
    'ab_barn_green': pk.make_ramp(['#12284A', '#1E4C58', '#3E7864', '#78A47E', '#B8CE9E', '#F2F2D0']),
    # oxide-brown freight car: ink plum (0-1), brown (2-3), oxide (4-5), dusty oxide (6-7), peach (8-10)
    'ab_boxcar': pk.make_ramp(['#28143A', '#5A2A3C', '#904A3E', '#BE7A58', '#E8B48C', '#FFE6C8']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'ab_lamp': pk.make_ramp(['#1A205C', '#5C2C68', '#BC524E', '#FF9A3E', '#FFD470', '#FFF8D8']),
})


# ---- helpers copied from the opener

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


def sky(T, stops, glow=None, ramp='ab_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


pk.register_ramps({
    # tin cladding at sunset: ink violet (0-1), slate blue (2-3), blue silver (4-5), lilac silver (6-7), warm silver (8), sun cream (9-10)
    'ab_row_tin': pk.make_ramp(['#23265C', '#465288', '#7C8CB8', '#B0B4D0', '#E6D2C8', '#FFF0D2']),
    # gravel and sleepers in evening shade: ink violet (0-1), plum (2-3), mauve (4-5), rose sand (6-7), peach (8-10)
    'ab_row_ballast': pk.make_ramp(['#22204E', '#48386C', '#7A5C82', '#B08A90', '#E4B898', '#FFE0B4']),
    # dry prairie grass at evening: violet shade (0-1), slate green (2-3), olive (4-5), straw gold (6-8), pale (9-10)
    'ab_row_grass': pk.make_ramp(['#2A2C5E', '#4A5468', '#7E7C54', '#C2A24E', '#F2D27C', '#FFF2BE']),
})

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the land: everything along the track runs to one vanishing point, off the panel on the left

class Land:
    """A small camera over level prairie. vx: the column where the track and the row vanish; hy: the horizon's row; far, near: how many rows the far and the near rail fall for each column away from vx."""

    def __init__(self, vx, hy, far, near):
        self.vx, self.hy, self.far, self.near = vx, hy, far, near

    def row(self, x, k):
        return self.hy + k * (x - self.vx)

    def slope(self):
        """For each pixel, how many rows it lies below the horizon for each column from the vanishing point: one number for each line along the track, larger toward us."""
        return (YY - self.hy) / (XX - self.vx)


def track(T, L, start, gap, shade):
    """The siding: a calm bed of gravel, sleepers evenly spaced along the ground and all leaning one way, then two 1 px rails with a dark row under the near one. shade: the columns on which the freight car's long shadow lies."""
    k, wide = L.slope(), L.near - L.far
    T.put((k > L.far - 0.60 * wide) & (k < L.near + 0.85 * wide) & (YY >= L.hy), 'ab_row_ballast', whole(4.8 - 1.0 * ((k > L.far - 0.60 * wide) & (XX > shade[0]) & (XX < shade[1] + 0.8 * (YY - L.hy))), 1))
    at = start
    while at < N + 16:
        y0, y1 = L.row(at, L.far - 0.45 * wide), L.row(at, L.near + 0.60 * wide)
        for y in range(math.floor(y0 + 0.5), math.floor(y1 + 0.5) + 1):
            x = math.floor(at - 0.8 * (y - y0) + 0.5)
            for i in range(2 if at > 44 else 1):
                T.dot(x + i, y, 'ab_row_ballast', 2.4 if at > 12 else 3.4)
        at += gap * (at - L.vx)
    for x in range(N):
        a, b = math.floor(L.row(x, L.far) + 0.5), math.floor(L.row(x, L.near) + 0.5)
        T.dot(x, a, 'ab_steel', 8.2)
        if b > a + 1:
            T.dot(x, b, 'ab_steel', 9.0)
            T.dot(x, b + 1, 'ab_steel', 2.6)


def boxcar(T, L, x0, x1, end, roof, paint='ab_boxcar'):
    """One plain freight car standing on the siding, its long side from column x0 to x1 and `end` columns of its shaded end at the right. The roof stays level on the row `roof`, at the height of our eyes, and the wheels stand on the near rail, so the side
    grows taller toward us: ribs, a sliding door off the middle, a pale roof edge; no badge, no lettering."""
    rail = [math.floor(L.row(x, L.near) + 0.5) for x in range(N + 8)]
    long = x1 - x0 + 1
    for x in range(x0, x1 + end + 1):
        side, i = x <= x1, x - x0
        floor = rail[min(x, x1)] - 3
        for y in range(roof, floor + 1):
            if side:
                door = 0.46 < i / long < 0.72
                s = 5.4 - (1.1 if not door and i % 3 == 2 else 0) + (0.9 if door else 0) - (1.2 if y == floor else 0)
                s = 2.6 if 0.42 < i / long <= 0.46 or 0.72 <= i / long < 0.76 else s
            else:
                s = 2.4 - 0.5 * (y == floor)
            T.dot(x, y, paint, 8.6 if y == roof and side else 4.0 if y == roof else s)
        for y in range(floor + 1, rail[min(x, x1)]):                       # under the floor: shade
            T.dot(x, y, 'ab_row_ballast', 3.0)
    for x, w in ((x0 + 1, 2), (x0 + 4, 2), (x1 - 7, 3), (x1 - 3, 3)):           # two pairs of wheels on the near rail
        for i in range(w):
            for y in range(rail[x] - w, rail[x]):
                T.dot(x + i, y, 'ab_steel', 3.6 if (i, y) == (0, rail[x] - w) else 0.6)


def shed(T, mid, half, top, foot, lamp=0.0):
    """The little drive shed at the foot of the near elevator: a low gabled end, three columns of shaded side under a slab of roof, a wide doorway and a lamp beside it. lamp: 0 dark to 1 full."""
    edge = [(0, 1), (2, 3), (4, half + 1)] if half > 3 else [(0, 1), (2, half + 1)]
    for y in range(top, foot + 1):
        j = y - top
        for i in range(3, 0, -1):
            if j < len(edge):
                for c in range(edge[j][0], edge[j][1] + 1):
                    T.dot(mid + c + i, y, 'ab_row_tin', 4.2)
            else:
                T.dot(mid + half + i, y, 'ab_timber', 1.4 if j == len(edge) else 2.2)
        r = edge[j][1] if j < len(edge) else half
        for c in range(-r, r + 1):
            if j < len(edge) and abs(c) >= edge[j][0]:
                T.dot(mid + c, y, 'ab_timber', 8.8 if c <= 0 else 4.4)
            else:
                T.dot(mid + c, y, 'ab_timber', 6.0 - 1.0 * (c % 2 == 0))
    for y in range(top + 4, foot + 1):
        for c in range(-half + 3, half):
            T.dot(mid + c, y, 'ab_lamp', 1.2 + lamp * (6.0 - 0.6 * abs(c - 1)))
    T.dot(mid - half + 2, top + 4, 'ab_lamp', 2.2 + 7.4 * lamp)


# ---- the elevators

def elevator(T, q, paint, roof, air=0.0, lit=5.6, seed=1, door=None, worn=()):
    """One wooden grain elevator, its gabled end toward the track. q: the middle column, half the wall's width, half the cupola's, how many columns of side wall show, the ridge's row, the half widths of the cupola's gable row by row, the row where the
    shoulders begin, their half widths row by row, the foot. The front is symmetrical: a tall plain box, two straight shoulders and the narrower cupola under its own low gable, both roofs jutting out 1 px. The right side lies in shade, and there the two
    roofs show as slabs. roof: (ramp, its lit edge, its shaded edge, the slab). No window near the top, no lettering. air: how much the evening air lifts its shaded side, more for the far ones."""
    mid, wall, cup, d, ridge, gable, top, slope, foot = q
    out, tiled = {}, {}                                                   # for each row: the reach of the wall, and the first and last reach of the roof's edge
    for y in range(ridge, foot + 1):
        if y < ridge + len(gable):
            j = y - ridge
            out[y], tiled[y] = gable[j], (gable[j - 1] + 1 if j else 0, gable[j])
        elif y < top:
            out[y] = cup
        elif y < top + len(slope):
            j = y - top
            out[y], tiled[y] = slope[j], ((slope[j - 1] if j else cup) + 1, slope[j])
        else:
            out[y] = wall
    for y in range(ridge, foot + 1):                                       # the shaded side, behind the front
        r = out[y]
        for i in range(d, 0, -1):
            if y in tiled:
                for c in range(tiled[y][0], tiled[y][1] + 1):
                    T.dot(mid + c + i, y, roof[0], roof[3])
            elif not (y == foot and i > d // 2):
                under = (y - 1) in tiled
                T.dot(mid + r + i, y, paint, air - 0.5 * ((y - top) % 3 == 1 and not under) + (1.4 if under else 2.6 if y < top else 2.2 if (y - top) / (foot - top) < 0.5 else 1.6))
    for y in range(ridge, foot + 1):                                       # the front
        r, u = out[y], (y - ridge) / (foot - ridge)
        for c in range(-r, r + 1):
            if y in tiled and abs(c) >= tiled[y][0]:
                T.dot(mid + c, y, roof[0], roof[1] if c <= 0 else roof[2])
                continue
            s = lit + (0.8 if u < 0.30 else 0.0 if u < 0.62 else -0.8 if u < 0.84 else -1.5)
            if (y - top) % 3 == 1 and float(vn(c / 3.2 + 9 * seed, float(y), 1.0, seed)) > 0.36:
                s -= 0.5                                                  # a board's lower edge
            if c == -r and y not in tiled:
                s += 1.8
            T.dot(mid + c, y, paint, s)
    for dx, up, long in worn:                                              # boards where the old paint is paler
        for i in range(long):
            T.dot(mid + dx + i, foot - up, paint, lit + 0.4)
    if door:
        for c in range(door[0], door[1] + 1):
            for y in range(foot - door[2], foot + 1):
                T.dot(mid + c, y, paint, 1.4 if y > foot - door[2] else 2.4)


# the swallows, flying right, drawn by hand: two thin bowed wings of unlike length, a small body, a forked tail; h the rust throat
SWALLOW = {
    'glide': ['w....w', '.w.ww.', '..bb..', 'tt....'],
    'bank': ['w.....', '.ww..w', '...bw.', '.tb...', 't.....'],
    'flat': ['ww....', '..w.ww', '..bbw.', 'tt....'],
    'low': ['tt....', '..bbbh', '...w..', '..w...', '.w....'],
    'climb': ['....h.', 'w..b..', '.wwb..', '..b...', '.t....', 'tt....'],
    'dive': ['t.t...', '.t..w.', '..bww.', '...b..', '....h.'],
    'far': ['w..w', '.bb.', 't...'],
}
INK = dict(w=('ab_night', 1.6), b=('ab_night', 1.0), t=('ab_night', 2.2), h=('ab_barn_red', 1.6))


def loop(pts, per=40):
    """A closed smooth path through (column, row) points, as evenly spaced places, with the direction at each."""
    q = along(list(pts[-2:]) + list(pts) + list(pts[:2]), per)[2 * per:-(1 + per)]
    d = np.hypot(*np.diff(np.vstack([q, q[:1]]), axis=0).T)
    s = np.concatenate([[0], np.cumsum(d)])
    at = np.linspace(0, s[-1], 480, endpoint=False)
    q = np.vstack([q, q[:1]])
    return np.stack([np.interp(at, s, q[:, 0]), np.interp(at, s, q[:, 1])], 1)


def swallows(T, P, k):
    """The swallows on frame k. Each flies the whole loop once, so it ends where it began; on the far part of it (back) it is smaller. They pass behind whatever stands in `cover`, a mask of the buildings, and a bird with any part hidden is left out, so no scraps show.
    Half of them move on other frames than the rest."""
    way = loop(P['way'])
    n = len(way)
    cover = T.name != T.index('ab_evening')
    for i, (start, odd) in enumerate(P['birds']):
        j = (k + odd) % FRAMES
        u = (start + beat(j) / BEATS) % 1.0
        x, y = way[int(u * n) % n]
        ex, ey = way[int((u + 0.02) * n) % n] - way[int((u - 0.02) * n) % n]
        steep = ey / max(0.01, abs(ex))
        turn = (beat(j) + 5 * i) % 11
        far = P['back'][0] <= u < P['back'][1]
        pose = 'far' if far else 'climb' if steep < -0.9 else 'dive' if steep > 0.9 else 'low' if turn == 1 else ('glide', 'bank', 'flat')[(i + (turn > 5)) % 3]
        rows = [r[::-1] if ex < 0 else r for r in SWALLOW[pose]]
        x, y = int(round(x)) - len(rows[0]) // 2, int(round(y)) - len(rows) // 2
        spots = [(x + c, y + r, ch) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in INK]
        free = [q for q in spots if 0 <= q[0] < N and 0 <= q[1] < N and not cover[q[1], q[0]]]
        if len(free) == len(spots):
            for c, r, ch in free:
                T.dot(c, r, INK[ch][0], INK[ch][1] + (1.6 if far else 0.0))


def verge(T, L):
    """The ground between the horizon and the siding: far ripe wheat, then dry grass at the elevators' feet, nearly all of it in the long evening shadow of the row, with the sun between one building and the next."""
    k = L.slope()
    T.put(YY >= L.hy, 'ab_wheat', whole(np.interp(YY, [L.hy, L.hy + 3, N], [7.6, 6.4, 5.0]), 1))
    far = (k < L.far) & (YY > L.hy + 1)
    n = vn(XX / 2.2, YY, 1.4, 4)
    T.put(far, 'ab_row_grass', whole(3.8 + 1.2 * (n > 0.62) - 1.0 * (n < 0.3) - 1.6 * (k > 0.08), 1))


EAR = {2: ['...e.', '..eeo', '..eod', '.eeo.', '.eod.', '.sd..', '.s...'], 1: ['..e.', '.eeo', '.eod', '.sd.', '.s..']}


def wheat(T, L, p, ears=(), gust=1.7):
    """Ripe wheat between us and the siding: level drifts far off, leaning ears near us, and one slanting breath of wind that crosses it once a loop."""
    k = L.slope()
    on = k > L.near + 0.85 * (L.near - L.far)
    q = np.clip((YY - 50) / 14, 0, 1)
    at = np.mod(XX + 1.1 * YY + 10 * (vn(XX, YY, 7.0, 3) - 0.5) - 112 * p / BEATS + 30, 112) - 56
    n = vn(XX + 0.55 * YY, YY / (1.2 + 2.6 * q), 1.25, 6)                  # leaning stalks, short far off and longer near us
    s = 5.6 - 1.6 * q + 1.3 * (n > 0.64) - 1.3 * (n < 0.32) + gust * np.exp(-(at / 11.0) ** 2)
    T.put(on, 'ab_wheat', whole(np.clip(s, 1, 9), 1))
    for x, foot, big in ears:                                              # single leaning ears near us, dark on the side away from the sun
        for c, ch, r in ((c, ch, r) for r, row in enumerate(EAR[big]) for c, ch in enumerate(row)):
            xx, y = x + c, foot - len(EAR[big]) + 1 + r
            if ch != '.' and 0 <= xx < N and 0 <= y < N and on[y, xx]:
                T.dot(xx, y, 'ab_wheat', whole({'e': 7.4, 'o': 5.6, 's': 4.0, 'd': 1.8}[ch] + 0.8 * gust * math.exp(-(at[y, xx] / 11.0) ** 2), 1))


def scene(art, k=0):
    P, p = PLAN[art], beat(k % FRAMES)
    L = Land(*P['land'])
    T = Tones()
    sky(T, P['sky'], glow=P['glow'], ramp='ab_evening')
    for y, a, b, up in P['cloud']:
        for x in range(max(0, a), min(N, b + 1)):
            T.step[y, x] = min(9.8, T.step[y, x] + up)
    verge(T, L)
    for i, (q, paint, roof) in enumerate(P['row']):
        elevator(T, q, paint, roof, air=P['air'][i], seed=i + 1, **P['more'].get(i, {}))
    lamp = float(ease(min((p - 8) / 6, (27 - p) / 6)))                     # the lamp on the drive shed warms up, holds and fades
    shed(T, *P['shed'], lamp)
    track(T, L, *P['ties'], (P['car'][1], P['car'][1] + P['car'][2] + 2))
    x, y = P['shed'][0] + 1, P['shed'][3] + 1                             # its light on the gravel and the grass in front of the door
    near = np.hypot((XX - x) / 7.0, (YY - y) / 3.2) + 0.25 * (vn(XX, YY, 2.0, 8) - 0.5)
    lit = np.isin(T.name, [T.index('ab_row_ballast'), T.index('ab_row_grass')]) & (YY > y - 1)
    T.step = np.where(lit, T.step + whole(2.6 * lamp * np.clip(1.15 - near, 0, 0.8) / 0.8, 2), T.step)
    boxcar(T, L, *P['car'])
    wheat(T, L, p, P['ears'])
    swallows(T, P, k)
    return T


TIN, CEDAR = ('ab_row_tin', 9.0, 5.0, 4.2), ('ab_timber', 8.8, 4.4, 3.6)
PLAN = {
    True: dict(
        land=(-26.0, 43.0, 0.160, 0.218), ties=(-3.0, 0.074),
        sky=[(0, 0.75), (8, 1.75), (17, 3.25), (26, 5.25), (34, 7.25), (42, 9.0)], glow=(-4, 42, 30, 1.2, 0.5),
        cloud=((9, 4, 15, 1.2), (10, 8, 24, 1.6), (11, 14, 21, 1.0), (17, 0, 9, 1.4), (18, 2, 13, 1.8)),
        row=(((0, 2, 1, 1, 29, (0, 2), 34, (2,), 47), 'ab_barn_red', CEDAR),
             ((7, 3, 1, 2, 25, (0, 2), 30, (2, 3, 4), 47), 'ab_timber', CEDAR),
             ((17, 4, 2, 3, 19, (0, 2, 3), 26, (3, 4, 5), 48), 'ab_row_tin', TIN),
             ((30, 5, 3, 5, 12, (0, 2, 4), 20, (4, 5, 6), 50), 'ab_barn_green', TIN),
             ((47, 7, 4, 8, 3, (1, 3, 5), 13, (5, 6, 7, 8), 52), 'ab_barn_red', CEDAR)), air=(1.6, 1.2, 0.8, 0.4, 0.0),
        way=((4, 15), (9, 8), (19, 4), (29, 4), (36, 7), (37, 11), (31, 15), (22, 15), (13, 19), (6, 21)), back=(0.46, 0.80),
        birds=((0.094, 1), (0.25, 0), (0.406, 0), (0.578, 0), (0.75, 0), (0.859, 1), (0.969, 1)),
        more={4: dict(door=(1, 4, 5), worn=((-6, 8, 3), (3, 11, 3), (-1, 14, 2))), 3: dict(worn=((0, 11, 3),))},
        shed=(37, 4, 44, 52), car=(2, 24, 4, 42),
        ears=((1, 58, 1), (7, 59, 1), (14, 60, 1), (22, 61, 1), (-1, 64, 2), (4, 65, 2), (10, 64, 2), (17, 66, 2), (25, 66, 2), (32, 65, 1)),
    ),
    False: dict(
        land=(-26.0, 50.0, 0.160, 0.218), ties=(-3.0, 0.074),
        sky=[(0, 0.75), (4, 1.9), (15, 1.9), (24, 2.5), (31, 3.5), (40, 4.75), (49, 6.75)], glow=(-4, 49, 24, 1.2, 0.5),
        cloud=((27, 0, 12, 1.0), (28, 3, 20, 1.2)),
        row=(((4, 2, 1, 1, 40, (0, 2), 44, (2,), 52), 'ab_barn_red', CEDAR),
             ((13, 2, 1, 2, 37, (0, 2), 41, (2, 3), 53), 'ab_timber', CEDAR),
             ((24, 3, 1, 3, 33, (0, 2), 38, (2, 3, 4), 54), 'ab_row_tin', TIN),
             ((37, 4, 2, 4, 28, (0, 2, 3), 34, (3, 4, 5), 55), 'ab_barn_green', TIN),
             ((53, 5, 3, 6, 22, (1, 3, 4), 29, (4, 5, 6), 56), 'ab_barn_red', CEDAR)), air=(1.6, 1.2, 0.8, 0.4, 0.0),
        way=((3, 34), (8, 31), (16, 30), (24, 30), (30, 31), (32, 35), (28, 37), (20, 37), (12, 38), (4, 38)), back=(0.50, 0.90),
        birds=((0.0, 1), (0.172, 1), (0.344, 1), (0.547, 0), (0.672, 1), (0.844, 1)),
        more={4: dict(door=(1, 3, 4), worn=((0, 12, 3),)), 3: dict(worn=((0, 8, 2),))},
        shed=(45, 3, 50, 56), car=(4, 23, 3, 49),
        ears=((0, 62, 1), (6, 63, 1), (2, 67, 2), (11, 66, 1)),
    ),
}


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'prairie evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ab_evening', i / 10))) for t in TEXT for i in range(19, 101)) >= 4.5      # 1.9: the lowest step of the sky behind the text
    skies = {'evening': [(y, pk.shade('ab_evening', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
