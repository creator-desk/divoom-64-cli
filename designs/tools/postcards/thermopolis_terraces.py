"""thermopolis-terraces: hot spring terraces of cream and green travertine above a river at sunrise, for the Wyoming series on a 64x64 LED panel.

The picture. Wide rounded terraces spill from the upper left down to a calm green-blue river: cream lips that curve round and climb away at the right, pools that mirror the sunrise, and curtains of cream and copper-green stone with rust
where the warm water runs. Steam leans off the pools over a low red-brown hill. Behind, a light swinging footbridge crosses the river at a slant from the hill to a red bluff, under a pale blue and peach sky.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The sun warms the lips from rose to gold and softly back, the highest first; small glints slide down the water over the edges; steam climbs and thins; two walkers
cross the bridge, stop in its middle while it sways by a row, and go on behind the hill; swallows come in low over the river one after another, one leaves a ring, and each climbs away before the next pass.

The face. The same terraces at four fifths of the height, lower down, with plain sky behind the clock. Nothing at x 10-54 above row 28 changes.

Helpers: Terraces (rounded, scalloped levels as a small solid), folds and stone (curtains, lips, pools), span, bridge, posts (a hanging footbridge), steam and steamed (one field of steam that never greys), strolls (a walk with a stop)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'thermopolis-terraces'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Springs Terraces", "category": "nature",
        "description": "Steam lifts off terraces of cream and green travertine above a Wyoming river at sunrise, as walkers cross a swinging footbridge and swallows dip over the water. "
                       "#wyoming #hotsprings #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')
SAFE_DAWN = 0.9                       # the lowest step of wy_dawn that is safe behind TEXT

# Ramps: shadow .. full light, 11 steps (0-10). The first ones are the series' own.
pk.register_ramps({
    # dawn sky: clear morning blue (0-2), pale blue (3-4), lilac (5-6), alpenglow pink (7-8), peach cream (9-10)
    'wy_dawn': pk.make_ramp(['#4C84DE', '#78AAF0', '#A6CCF8', '#D2D2F2', '#F8C6D0', '#FFE0BC']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # the wet lips: violet shade (0-1), mauve (2-3), rose (4-5), rose white (6-7), gold (8), gold cream (9-10)
    'wy_thermo_lip': pk.make_ramp(['#5E4C86', '#A0709C', '#E0949C', '#FFC4B0', '#FFE2A0', '#FFF6CE']),
    # cream stone: violet shade (0-1), mauve (2-3), rose cream (4-5), cream (6-8), pale gold (9-10)
    'wy_thermo_cream': pk.make_ramp(['#5E5092', '#A282AA', '#E2AEA8', '#FAD0B2', '#FFE6B8', '#FFF8DC']),
    # green stone: deep teal (0-1), copper green (2-4), sage (5-6), pale sage (7-8), cream (9-10)
    'wy_thermo_green': pk.make_ramp(['#1C4460', '#2C6E72', '#4E9A82', '#88BE94', '#C8DCAE', '#FFF4D0']),
    # rust where the warm water runs: plum (0-1), rust (2-4), orange (5-6), amber (7-8), pale (9-10)
    'wy_thermo_rust': pk.make_ramp(['#5C2850', '#9C4246', '#D46A3C', '#F29A50', '#FFCC84', '#FFF0C8']),
    # the pools: deep teal (0-1), green blue (2-4), aqua (5), lilac rose (6-7), peach (8), gold (9-10)
    'wy_thermo_pool': pk.make_ramp(['#1E5C84', '#2F8C9E', '#6CBCBC', '#DCB8CC', '#FFC8A8', '#FFEAB0']),
    # the low red-brown hills, against the sunrise: plum (0-1), wine brown (2-4), red brown (5-6), rose (7-8), peach (9-10)
    'wy_thermo_hill': pk.make_ramp(['#4C2E62', '#7C4468', '#AC5E66', '#D88474', '#FAB48E', '#FFDCB4']),
    # the river: deep green-blue (0-2), green-blue (3-4), pale aqua (5-6), rose (7), peach (8), gold (9-10)
    'wy_thermo_river': pk.make_ramp(['#1C4480', '#2A6C9C', '#4C98B4', '#92C6CC', '#FFCCB0', '#FFECB4']),
})
FINE = ('wy_dawn',)                   # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the terraces

TILT = 0.40                           # how much of the ground's depth shows as rows: seen from about 24 degrees above


class Terraces:
    """Travertine terraces as a small solid. Each terrace is a level with a front made of round lobes: (column, lowest row of its lip, radius); so the lip is scalloped by itself and each lobe hangs as its own curtain.
    steps: (height above the river in rows, lobes, drift: columns the lobe moves left per unit of depth behind its front). For each pixel it keeps what is seen there: kind (1 pool, 2 curtain), level, how many rows below the lip (down) or
    behind it (back), and how far round the lobe it lies (side, -1 to 1)."""

    def __init__(self, steps):
        self.kind, self.level = np.zeros((N, N), int), np.full((N, N), -1)
        self.down, self.back, self.side = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
        self.tall = np.zeros((N, N))
        zs = np.arange(-60, 190, 0.25)
        for x in range(N):
            H, L, S, K = np.zeros(len(zs)), np.full(len(zs), -1), np.zeros(len(zs)), np.zeros(len(zs))
            for i, (h, cx, row, r, lobes) in enumerate(steps):              # lowest first
                cz = (row + h) / TILT - r
                parts = [(cx, cz, r)] + [(cx + (r - 0.25 * q) * math.sin(math.radians(a)), cz + (r - 0.25 * q) * math.cos(math.radians(a)), q) for a, q in lobes]
                for k, (mx, mz, q) in enumerate(parts):
                    off = (x - mx) / q
                    if abs(off) >= 1:
                        continue
                    on = np.abs(zs - mz) < q * math.sqrt(1 - off * off)
                    new = on & ((L != i) | (K == 0) & (zs > mz))
                    S[new] = off if k else 0.6 * off
                    H[on], L[on] = h, i
                    K[on] = k
            lip = None
            for j in range(len(zs)):                                        # from far to near
                if L[j] < 0:
                    continue
                row = TILT * zs[j] - H[j]
                r0 = int(math.floor(row))
                front = j + 1 == len(zs) or L[j + 1] != L[j]
                if 0 <= r0 < N:
                    self.kind[r0, x], self.level[r0, x], self.side[r0, x] = 1, L[j], S[j]
                    self.back[r0, x] = 0
                if front:
                    under = H[j + 1] if j + 1 < len(zs) else 0
                    deep = int(round(H[j] - under)) if under < H[j] else 0
                    for d in range(0, deep + 1):
                        if 0 <= r0 + d < N:
                            q = (r0 + d, x)
                            self.kind[q], self.level[q], self.down[q], self.side[q], self.tall[q] = 2, L[j], d, S[j], deep
        for x in range(N):                                                  # rows behind the lip
            b = 0
            for y in range(N - 1, -1, -1):
                if self.kind[y, x] == 2:
                    b = 0
                elif self.kind[y, x] == 1:
                    b += 1
                    self.back[y, x] = b


PLAN = {
    True: dict(
        sky=[(0, 0.5), (10, 2.25), (18, 4.5), (26, 7.0), (34, 9.0)],
        steps=[
            (3, 20, 65, 28, [(-36, 10), (-4, 11), (30, 9), (58, 10), (84, 8)]),
            (8, 13, 57, 27, [(-20, 10), (9, 11), (40, 10), (70, 9)]),
            (13, 35, 43, 6.5, [(-14, 5), (58, 4)]),
            (21, 3, 41, 25, [(-6, 10), (20, 9), (46, 11), (76, 8)]),
            (26, 14, 32, 12, [(-20, 6), (24, 8), (74, 6)]),
            (34, -1, 21, 15, [(4, 7), (36, 8), (72, 6)])],
        streams=[(3, 5, 2), (3, 13, 1), (3, 24, 2), (5, 8, 2), (1, 20, 2), (1, 33, 1), (4, 17, 1), (2, 37, 1)],
        glow=(46, 33, 26, 2.0),
        hill=[(0, 6), (7, 9), (15, 14), (24, 20), (31, 25), (35, 27), (38, 30), (41, 36)], far=[(30, 33), (40, 33), (48, 34), (56, 33), (63, 32)], shore=36,
        bluff=[(54, 40), (56, 33), (57, 30.6), (60, 30), (63, 29)], bank=41,
        towers=((35, 27, 17), (57, 30, 13)), sag=6.6, stay=(66, 23), stay2=(30, 23), sway={4: 1, 5: 1, 6: 1, 9: -1, 10: -1, 11: -1, 14: 1, 15: 1}, stop=44, first=24,
        vents=[(6, 17, 6, 15, 1.0), (21, 28, 4.5, 17, 0.9), (33, 37, 3.5, 11, 0.7), (10, 58, 6, 11, 0.75), (28, 50, 4, 9, 0.6)],
        birds=[(28, [(61, 48, 'down', False), (59, 50, 'up', False), (57, 52, 'down', False), (55, 53, 'up', False), (54, 50, 'down', False), (53, 48, 'turn', True), (55, 47, 'up', True), (58, 48, 'down', True), (61, 47, 'up', True)]),
               (9, [(61, 51, 'up', False), (59, 54, 'down', False), (57, 57, 'up', False), (56, 54, 'turn', True), (58, 51, 'up', True), (61, 49, 'down', True)]),
               (18, [(61, 48, 'down', False), (57, 49, 'up', False), (53, 49, 'down', False), (50, 48, 'up', False), (49, 47, 'turn', True), (51, 47, 'down', True), (54, 49, 'up', True), (58, 50, 'down', True), (61, 51, 'up', True)]),
               (29, [(50, 8, 'far', False), (47, 9, 'far2', False), (44, 9, 'far', False), (41, 8, 'far2', False), (38, 6, 'far', False), (35, 4, 'far2', False), (32, 2, 'far', False)])],
        rings=[(31, 56, 55)],
        path=[(37, [(43, 7, 9)]), (39, [(45, 6, 9), (53, 2, 8)]), (41, [(44, 5, 9), (51, 3, 8.4)]), (43, [(46, 4, 8.4)]), (46, [(45, 2, 7.6)])]),
}


def smaller(steps):
    """The same terraces for the face: four fifths as high, lower on the panel and 2 px further left."""
    return [(0.8 * h, cx - 2, 31 + 0.78 * (row - 21), 0.92 * r, [(a, 0.95 * q) for a, q in lobes]) for h, cx, row, r, lobes in steps]


PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.0), (12, 2.0), (22, 4.0), (30, 6.25), (38, 8.25), (44, 9.0)], steps=smaller(PLAN[True]['steps']),
    streams=[(3, 4, 2), (3, 11, 1), (3, 21, 2), (5, 5, 2), (1, 17, 2), (1, 30, 1), (4, 14, 1), (2, 34, 1)],
    glow=(46, 43, 20, 1.2), hill=[(0, 18), (6, 20), (13, 25), (18, 28), (25, 31), (32, 36), (35, 38), (38, 41), (41, 46)], far=[(30, 43), (40, 43), (48, 44), (56, 43), (63, 42)], shore=46,
    bluff=[(54, 50), (56, 44), (57, 41.6), (60, 41), (63, 40)], bank=50, towers=((34, 38, 29), (57, 41, 25)), sag=5.6, stay=(66, 34), stay2=(29, 34),
    vents=[(5, 27, 5, 14, 1.0), (30, 43, 4, 13, 0.95), (9, 60, 6, 9, 0.75), (26, 53, 4, 8, 0.6)],
    birds=[(28, [(61, 56, 'down', False), (58, 57, 'up', False), (55, 59, 'down', False), (53, 60, 'up', False), (53, 57, 'down', False), (53, 56, 'turn', True), (55, 56, 'up', True), (58, 57, 'down', True), (61, 57, 'up', True)]),
           (9, [(61, 57, 'up', False), (59, 59, 'down', False), (57, 61, 'up', False), (56, 58, 'turn', True), (58, 57, 'up', True), (61, 56, 'down', True)]),
           (18, [(61, 56, 'down', False), (58, 57, 'up', False), (55, 57, 'down', False), (53, 57, 'up', False), (52, 56, 'turn', True), (54, 56, 'down', True), (57, 58, 'up', True), (60, 58, 'down', True), (62, 59, 'up', True)])],
    rings=[(31, 54, 62)],
    path=[(47, [(43, 6, 9)]), (49, [(45, 5, 9), (52, 2, 8)]), (51, [(43, 4, 8.6)])])


def folds(level, d, seed=0):
    """The folds of a curtain: for each pixel which fold it belongs to and its place in the fold (0 left, 1 right). Folds are 3 to 6 columns wide and wander a column as they fall."""
    edges, x, i = [], -6, 0
    while x < N + 8:
        x += (3, 3, 4, 5, 6)[int(5 * float(_hash(float(i), float(level), seed + 31)))]
        edges.append(x)
        i += 1
    edges = np.array(edges)
    at = XX + np.round(1.6 * (vn(XX, d, 5.0, 60 + level) - 0.5))
    k = np.searchsorted(edges, at.ravel(), side='right').reshape(N, N)
    left = edges[np.maximum(k - 1, 0)]
    return k, (at - left) / np.maximum(1, edges[k] - left - 1)


def stone(S, streams):
    """Colour the terraces: cream lips, curtains of cream and green stone with rust where warm water runs, pools that mirror the sunrise. Gives the painting in its first rose light, the steps the risen sun adds at each pixel, and the
    stream each pixel belongs to (-1: none)."""
    T, sun, flow = Tones(), np.zeros((N, N)), np.full((N, N), -1)
    cur, d = S.kind == 2, S.down
    round_ = 1.5 * S.side + 0.6                            # the sun is low on the right
    for i in range(S.level.max() + 1):
        on = cur & (S.level == i)
        k, u = folds(i, d)
        zone = vn(k * 1.0, 0 * k + i * 9, 1.8, 41)                                       # several folds together are cream, or green
        low = 0.10 + 0.20 * _hash(k, i, 43)
        ridge = np.where(u < 0.01, -0.8, np.where(u > 0.99, 0.6, 0.1)) + 0.5 * (_hash(k, i, 47) - 0.5)
        T.put(on, 'wy_thermo_green', whole(4.4 + round_ + ridge - low * d, 1))
        T.put(on & (zone > np.where(S.tall > 8, 0.36, 0.46)) & ((S.tall > 8) | (S.side < 0.45)) & (d < S.tall * (0.55 + 0.6 * _hash(k, i, 44))), 'wy_thermo_cream', whole(4.5 + 0.9 * round_ + ridge - low * d, 1))
    sun[cur] = 0.4
    for i, (level, x, w) in enumerate(streams):
        on = cur & (S.level == level) & (XX >= x) & (XX < x + w) & (d < S.tall * 0.92)
        T.put(on, 'wy_thermo_rust', whole(5.0 + 0.6 * round_ + 1.2 * (XX == x + w - 1) - 0.12 * d, 1))
        flow[on & (XX == x + w - 1) & (d > 0)] = i
    lip = cur & (d == 0)
    side = np.zeros((N, N), bool)                          # where the lip climbs a row or more at a column, it stays one unbroken line
    up = np.zeros((N, N), bool)
    for x in range(1, N):
        for y in range(N):
            if lip[y, x]:
                for q in range(1, 6):
                    if y + q < N and lip[y + q, x - 1] and S.level[y + q, x - 1] == S.level[y, x]:
                        side[y + 1:y + q, x] = True
                        up[y + 1:y + q, x] = True
    T.put(cur & (d == 1) & ~up, 'wy_thermo_green', whole(2.0 + 0.6 * round_, 1))
    lips = lip | side & cur
    T.put(lips, 'wy_thermo_lip', whole(5.8 + 0.4 * round_, 2))
    sun[lips] = 3.0
    pool, k = S.kind == 1, S.back
    T.put(pool, 'wy_thermo_pool', whole(np.where(k == 1, 3.6, 3.6 - 0.35 * np.minimum(k, 6)), 1))
    turn = np.zeros((N, N), bool)                          # no gleam where the rim turns away up the side
    for q in range(0, 3):
        turn[:N - q] |= side[q:]
    turn |= np.roll(turn, 1, 1) | np.roll(turn, -1, 1)
    shine = vn(XX * 0.40 + 9 * S.level, YY * 1.3, 2.2, 5) - 0.12 * np.abs(k - 2.6)
    for least, step, rows, long in ((0.24, 4.0, (3, 4, 5), 5), (0.40, 7.2, (3, 5), 4), (0.50, 8.0, (3, 5), 4)):     # the sunrise in them: pale aqua, then rose, then peach
        on = pool & np.isin(k, rows) & (shine > least) & ~turn
        for y in range(N):                                 # level gleams only
            x = 0
            while x < N:
                q = x
                while q < N and on[y, q]:
                    q += 1
                if 0 < q - x < long:
                    on[y, x:q] = False
                x = q + 1
        T.put(on, 'wy_thermo_pool', step)
        sun[on] = 0.8 * (step > 5)
    T.step[pool & (k > 5) & (S.level == S.level.max())] = -1                             # behind the highest pool the hill shows
    uncross(T)
    full = copy(T)                                         # and no small plus shape in the full sun either
    full.step = np.where(T.step >= 0, T.step + sun, -1)
    was = full.step.copy()
    uncross(full)
    for y, x in zip(*np.where(full.step != was)):
        T.step[y, x], T.name[y, x], sun[y, x], flow[y, x] = T.step[y - 1, x], T.name[y - 1, x], sun[y - 1, x], -1
    return T, sun, flow


def sunlight(p, level, x):
    """How far the sun has warmed the terraces at pose p, 0 rose to 1 gold: once up and once back a loop, the highest terraces first."""
    return 0.5 - 0.5 * np.cos(2 * math.pi * (p + 7 - 0.7 * (5 - level) - x / 40) / BEATS)


def trickle(T, S, flow, p):
    """Water over the lips: in each stream a small soft glint that slides down a row a pose, two to three steps lighter at its middle."""
    for i in range(flow.max() + 1):
        on = flow == i
        t = (S.down - p - 5.3 * i) % 16
        T.step[on] = np.clip(T.step[on] + np.interp(t, [0, 1, 2, 3, 16], [1.2, 2.6, 1.2, 0, 0])[on], 0, 9.6)


def span(P, p):
    """The footbridge at pose p: for each column between its towers the row of the deck and of the cable. It hangs, so it sways: its middle dips and lifts by less than a pixel."""
    (xa, fa, ta), (xb, fb, tb) = P['towers']
    x = np.arange(xa, xb + 1)
    u = (x - xa) / (xb - xa)
    bell = 4 * u * (1 - u)
    s = P['sway'].get(p, 0) * 0.6
    deck = np.round(fa + (fb - fa) * u + (0.9 + s) * bell)
    hang = ta + (tb - ta) * u + P['sag'] * bell
    cable = np.round(np.where(np.round(hang) < 30, hang, hang + s * bell))
    return x, deck.astype(int), cable.astype(int)


def rope(T, a, b, step):
    for x, y in pk.line(*a, *b):
        T.dot(x, y, 'wy_steel', step)


def bridge(T, P, p):
    """A light swinging footbridge seen at a slant, its near end on the right: two slim posts that stand on the land at its ends, one sagging cable, thin hangers 4 px apart and a narrow deck. Nothing crosses the posts."""
    (xa, fa, ta), (xb, fb, tb) = P['towers']
    x, deck, cable = span(P, p)
    rope(T, (xb + 1, tb), P['stay'], 3.0)
    rope(T, (xa - 1, ta + 2), P['stay2'], 4.0)
    for i in range(1, len(x) - 1):
        if (xb - x[i]) % 4 == 0 and deck[i] - cable[i] > 2:
            for y in range(cable[i] + 1, deck[i]):
                T.dot(x[i], y, 'wy_steel', 6.0)
    for i in range(len(x)):
        T.dot(x[i], deck[i], 'wy_log', 6.4)
        T.dot(x[i], deck[i] + 1, 'wy_log', 1.6)
        T.dot(x[i], cable[i], 'wy_steel', 2.4)
        if i and abs(cable[i] - cable[i - 1]) > 1:
            for y in range(min(cable[i], cable[i - 1]) + 1, max(cable[i], cable[i - 1])):
                T.dot(x[i], y, 'wy_steel', 2.4)


def posts(T, P):
    """The two slim posts of the bridge, laid over whoever passes them."""
    (xa, fa, ta), (xb, fb, tb) = P['towers']
    for y in range(ta, fa + 2):
        T.dot(xa, y, 'wy_steel', 2.6)
    for y in range(tb, fb + 2):
        T.dot(xb, y, 'wy_steel', 1.6)
        T.dot(xb + 1, y, 'wy_steel', 4.6)


# small walkers on the bridge, 2 to 3 px wide and 5 high: h hair, s skin, c coat, d its shade, t legs
WALK = {'step': ['sh', 'cd', 'cd', 't.t'], 'pass': ['sh', 'cd', 'cd', 'tt'], 'stand': ['sh', 'cd', 'cd', 'tt']}
WALKERS = [dict(h=('wy_coat', 0.8), s=('wy_skin', 8.0), c=('wy_warm', 5.0), d=('wy_warm', 3.6), t=('wy_cool', 1.8)),
           dict(h=('wy_coat', 2.0), s=('wy_skin', 5.6), c=('wy_cool', 5.4), d=('wy_cool', 3.8), t=('wy_coat', 1.2))]


def walker(T, P, p, who):
    """One walker at pose p. They come along the near bank from the panel's right edge, stop in the middle of the bridge to look at the river while it sways, go on and leave behind the terraces."""
    x = P['walk'][who].get(p)
    if x is None:
        return
    xs, deck, _ = span(P, p)
    (xa, fa, _), (xb, fb, _) = P['towers']
    if x > xb:
        foot = int(round(np.interp(x, *zip(*P['bluff'])))) - 1
    elif x < xa:
        foot = fa - 1 + (xa - x)
    else:
        foot = deck[min(len(deck) - 1, int(x - xa))] - 1
    still = P['walk'][who].get(p + 1) == x or P['walk'][who].get(p - 1) == x
    rows = WALK['stand' if still else 'step' if p % 2 else 'pass']
    T.sprite(rows, x, foot, WALKERS[who])


def strolls(start, middle, stop, go, end, first):
    """Columns by pose: from column start at 2 px a pose to the middle, a stand of so many poses, then on to the end."""
    out, x, p = {}, start, first
    while x > end:
        out[p % BEATS] = x
        p += 1
        if x <= middle and stop:
            stop -= 1
        else:
            x -= 2
    return out


def river(T, P):
    """The calm river: peach where the far water lies under the low sun, then clear green-blue in level bands, with a broken path of light below the glow."""
    y0 = P['shore']
    d = YY - y0
    band = vn(XX / 9.0, YY * 1.0, 1.0, 3) - 0.5
    step = np.interp(d, [0, 2, 5, 12, 28], [7.4, 6.0, 4.8, 3.9, 2.6]) + 1.0 * band
    T.put(YY >= y0, 'wy_thermo_river', whole(step, 1))
    for row, marks in P['path']:
        for x, long, s in marks:
            for q in range(x, x + long):
                T.dot(q, row, 'wy_thermo_river', s)


def lapped(x, y, across, down, rise, seed=0):
    """Smooth noise whose pattern climbs `rise` rows and comes round again after `down` * 4 rows, so that rising steam closes its loop."""
    fx, fy = np.asarray(x, float) / across, (np.asarray(y, float) + rise) / down
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0 % 4, seed), _hash(x0 + 1, y0 % 4, seed)
    c, e = _hash(x0, (y0 + 1) % 4, seed), _hash(x0 + 1, (y0 + 1) % 4, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (e - c) * tx) * ty


STRENGTHS = (0.0, 0.30, 0.52, 0.68, 0.78, 0.84)


def steam(art, p):
    """How thick the steam is at each pixel at pose p, 0 to 5. One field over the whole panel: plumes born on the pools (vents: column, row, reach across, how high it climbs, thickness) lean left as they climb, widen and thin out;
    their body and their ragged edge climb at two speeds, each a whole turn a loop."""
    thick = np.zeros((N, N))
    for x, y, wide, high, k in PLAN[art]['vents']:
        rise = (y - YY) / high
        lean = x - 0.30 * np.maximum(0, y - YY) + 1.6 * np.sin(YY / 3.6 + x)
        reach = wide * (0.8 + 0.5 * np.maximum(0, rise))
        thick = np.maximum(thick, k * np.exp(-((XX - lean) / reach) ** 2) * np.where(rise < 0, np.exp(-((y - YY) / 1.2) ** 2), np.clip(1.25 - 0.85 * rise, 0, 1)))
    q = p / BEATS
    at = XX + 0.30 * YY
    body = lapped(at, YY, 5.0, 8.0, 32 * q, 3)
    edge = lapped(at, YY, 2.4, 4.0, 32 * q, 9)
    dens = thick * (0.25 + 1.45 * body) + 0.30 * (edge - 0.5) * (thick > 0.2)
    if not art:                                             # on the face nothing moves round the clock: the steam fades out below it
        dens = dens * np.where(XX < 10, np.clip((10 - XX) / 3, np.clip((YY - 28) / 5, 0, 1), 1), np.clip((YY - 28) / 5, 0, 1))
    return np.clip(np.round(dens * 5.6 - 0.8), 0, 5).astype(int)


def steamed(im, level):
    """Lay steam over a finished picture: every pixel goes toward a pale tint of its own colour, warmed by the sun behind, gold to the right and rose to the left, so that it never greys."""
    k = np.array(STRENGTHS)[level][..., None]
    warm = np.clip(XX / 34, 0, 1)[..., None]
    light = np.array(rgb('#FFD6CC'), float) * (1 - warm) + np.array(rgb('#FFE0C2'), float) * warm
    own = 0.65 - 0.65 * k                                   # where it is thin it is a paler tone of what lies under it
    tint = own * (im + 0.62 * (255 - im)) + (1 - own) * light
    return im * (1 - k) + tint * k


# a swallow of 6 px, facing left: b blue back, w wing, r rust throat, p pale breast, t forked tail
SWALLOW = {'up': ['.....w', '...ww.', 'bbbb.t', '.rpbt.'], 'down': ['bbbb.t', '.rpbt.', '...ww.', '.....w'], 'turn': ['...w', '.bww', 'bbb.', '.pt.'],
           'far': ['w..', '.bw'], 'far2': ['.bw', 'w..']}
SWALLOW_INK = dict(b=('wy_steel', 2.0), w=('wy_steel', 1.0), r=('wy_warm', 2.0), p=('wy_steel', 8.0), t=('wy_steel', 1.6))


def swallows(T, P, p):
    for start, path in P['birds']:
        i = (p - start) % BEATS
        if i < len(path):
            x, y, pose, flip = path[i]
            T.sprite(SWALLOW[pose], x, y, SWALLOW_INK, flip=flip)


RING = [[(0, -1, 2), (0, 1, 2)], [(-1, -1, 3), (-1, 1, 4)], [(-2, -1, 4), (-2, 1, 5)], [(-2, -1, 3), (-3, 2, 6)], [(-3, 2, 4)]]


def ring(T, P, p):
    """The ring a swallow leaves where it dips: a pale near arc and a dark far one, open at its sides."""
    for start, x, y in P['rings']:
        i = (p - start) % BEATS
        if i < len(RING):
            for dx, dy, long in RING[i]:
                for q in range(long):
                    T.dot(x + dx + q, y + dy, 'wy_thermo_river', (6.6 - 0.4 * i) if dy > 0 else 2.4)


def land(art):
    """All that stands still behind the bridge: sky, hills and river."""
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    gx, gy, gr, up = P['glow']
    s = s + up * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.5 * gr)) ** 2)
    T.put(YY < N, 'wy_dawn', whole(np.clip(s, 0, 10), 4))
    far = np.round(np.interp(XX, *zip(*P['far'])))
    T.put((YY >= far) & (YY < P['shore']), 'wy_thermo_hill', 6.6)
    river(T, P)
    line = np.round(np.interp(XX, *zip(*P['hill']), right=99) + 0.8 * (vn(XX, 0 * XX, 3, 8) - 0.5))
    slope = vn(XX + 1.2 * YY, YY * 0.7, 5.0, 2) - 0.5
    T.put((YY >= line) & (YY < P['shore'] + 1), 'wy_thermo_hill', whole(2.2 + 1.8 * slope + 1.6 * (YY == line), 1))
    b = np.round(np.interp(XX, *zip(*P['bluff']), left=99))
    edge = P['bank'] + np.round(1.6 * (vn(XX, 0 * XX, 3, 5) - 0.5)) + (XX - 63) * -0.1
    T.put((YY >= b) & (YY < edge), 'wy_thermo_hill', whole(2.8 + 1.6 * (vn(XX - YY, YY * 0.8, 4.0, 12) - 0.5) + 1.6 * (YY == b) - 0.14 * (YY - b), 1))
    return T


_STILL = {}


def copy(T):
    out = Tones()
    out.step, out.name, out.names = T.step.copy(), T.name.copy(), list(T.names)
    return out


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        S = Terraces(P['steps'])
        _STILL[art] = (land(art), S) + stone(S, P['streams'])
    back, S, rock, sun, flow = _STILL[art]
    T = copy(back)
    bridge(T, P, p)
    for who in (1, 0):
        walker(T, P, p, who)
    posts(T, P)
    rock = copy(rock)
    light = sunlight(p, S.level, XX)
    if not art:                                             # the few pixels of stone beside the clock keep one light
        light, flow = np.where((YY < 29) & (XX > 8), 0.6, light), np.where(YY < 29, -1, flow)
    rock.step = np.where(rock.step >= 0, np.clip(rock.step + whole(sun * light, 2), 0, 9.8), -1)
    trickle(rock, S, flow, p)
    over(T, rock)
    ring(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = steamed(im, steam(art, p))
    B = Tones()
    swallows(B, P, p)
    B.lay(im)
    return im


for P_ in PLAN.values():
    P_['walk'] = [strolls(P_['towers'][1][0] + 8, P_['stop'], 9, 0, P_['towers'][0][0] - 5, P_['first']), strolls(P_['towers'][1][0] + 8, P_['stop'] + 4, 8, 0, P_['towers'][0][0] - 5, P_['first'] + 3)]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunrise')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('wy_dawn', i / 10))) for t in TEXT for i in range(round(SAFE_DAWN * 10), 101)) >= 4.55
    still = land(False)                 # nothing but safe sky within 2 px of any digit or date (columns 19-43, rows 6-22)
    near = (slice(4, 25), slice(17, 46))
    assert (still.name[near] == still.index('wy_dawn')).all() and still.step[near].min() >= SAFE_DAWN
    assert (film(False)[:, 4:25, 17:46] == colours('wy_dawn', still.step)[near].round()).all()
    skies = {'sunrise': [(y, pk.shade('wy_dawn', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
