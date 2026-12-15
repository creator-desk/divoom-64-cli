"""route-66-neon: Route 66, the last design of the Arizona series.

The picture. Blue hour on the main street of a small desert town, seen from across the road. The sky is huge and
clear, deep blue going violet, with a thin line of rose and amber left along the horizon. Low fronts stand on the
left: a motel wing under a flat overhanging roof, its doors each with a lamp, and a small diner with one wide lit
window. Big neon shapes glow over them: a green saguaro on a tall post, a pink arrow that swoops over and down, and an
amber coffee cup with turquoise steam; a row of bulbs runs along the motel's eave. Their colours lie in pools on the
road. On the right the town stops: a side road sweeps out past a street lamp to a low line of mesas. The buildings,
the signs and the car are invented; there is no name, number, lettering, shield or badge anywhere.

Something alive. A rounded old pickup, turquoise with a cream roof, an open bed behind its small cab and a long bonnet
before it, rolls through once from left to right, its hubs turning and its headlight sliding along the road before it.
A tumbleweed hops along the street behind it. The signs come on one at a time, each in three slow steps, hold
together, and ease off; the last colour fades from the horizon while they shine, and comes back softly.

The loop. 48 frames at 200 ms on the shared beat of three frames (`beat`), two that may change and one that holds, so
there are 32 poses. Frame 0: the car in the middle of the street, the saguaro and the cup fully lit and the arrow half
awake. The car runs LAP columns a loop, four a pose, so it is out of sight for nine poses and back in its place as the
loop ends. WAKE and EASE hold each sign's times.

How it is drawn. The still town is painted once, as it looks with every sign dark. Each sign then has its own map of
light: a halo round its tubes, a wash on the roofs and walls near it and a pool on the road, all added to the dusk by
how bright the sign is (`level`). A dark tube still shows as dull glass, so each shape can be read before it wakes.

The face. The clock and the date sit on still blue sky. The saguaro's sign, small and whole, stands in the left
column, the other signs start under row 29, and every light fades out before x 10-54 above row 28, where nothing
changes. The art version brings the signs closer and larger, up into the sky.

The series' clock and date pair (TEXT) comes from superbloom_saguaro.py; the az_route_ ramps are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'route-66-neon'
FRAMES, SPEED = 48, 200
META = {"title": "Route 66", "category": "creative",
        "description": "Neon signs come on one by one over an old desert main street at dusk as a vintage pickup "
                       "rolls past. #route66 #arizona #neon #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # blue hour: deep blue overhead, violet, then a thin rose and amber horizon
    'az_route_sky': pk.make_ramp(['#16246C', '#1D2C84', '#313692', '#54409C', '#9454A8', '#D46C92', '#F89C74',
                                  '#FFCB84']),
    # the mesas, dark against the last light, and hazier ones behind
    'az_route_mesa': pk.make_ramp(['#33265E', '#4A3272', '#6C4284', '#96588E', '#BE7292']),
    # bare desert at dusk: plum shade, dusty rose
    'az_route_sand': pk.make_ramp(['#3E2E5C', '#5E4672', '#866280', '#AE8088', '#D0A090']),
    # old asphalt under a blue sky, kept purple-grey
    'az_route_road': pk.make_ramp(['#2A2650', '#3E3A68', '#565280', '#746F9A', '#9A95B8']),
    # painted stucco in the evening: violet shade, dusty pink, lamplit cream
    'az_route_wall': pk.make_ramp(['#3A2A62', '#644678', '#966884', '#CC9484', '#F6C88E', '#FFE8B4']),
    # the lit window of the diner
    'az_route_glow': pk.make_ramp(['#8E3C4C', '#D0683C', '#F89C3C', '#FFC860', '#FFE8A4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the layout of each version

# horizon: the far ground's first row; road: the road's first row; foot: the last row of the buildings; motel and
# diner: their columns and roof row; away: the side road's columns at the main road's edge, and its vanishing column
LAY = {
    False: dict(horizon=46, road=54, foot=52, motel=(5, 29, 44), diner=(31, 47, 43), away=(56, 69, 50.0)),
    True: dict(horizon=42, road=49, foot=47, motel=(0, 29, 36), diner=(31, 50, 35), away=(56, 69, 51.5)),
}


def sky_stops(art, fade=0.0):
    """The sky, top to bottom. fade (0..1): the last colour sinking out of the horizon; it moves only the rows below
    the clock's space."""
    h = LAY[art]['horizon']
    f = 1.7 * fade
    s = 'az_route_sky'
    if art:
        return [(0, ramp(s, 0.2)), (14, ramp(s, 0.9)), (26, ramp(s, 2.1)), (32, ramp(s, 3.6 - 0.4 * f)),
                (35, ramp(s, 4.8 - 0.8 * f)), (38, ramp(s, 7.6 - f)), (40, ramp(s, 9.2 - f)),
                (h, ramp(s, 9.8 - f)), (63, ramp(s, 9.8 - f))]
    return [(0, ramp(s, 0.2)), (14, ramp(s, 1.4)), (27, ramp(s, 2.9)), (34, ramp(s, 4.2 - 0.4 * f)),
            (39, ramp(s, 6.0 - 0.8 * f)), (43, ramp(s, 8.4 - f)), (h, ramp(s, 9.8 - f)), (63, ramp(s, 9.8 - f))]


# ---- the still town, every sign dark

STARS = {True: [(17, 3, 0.5), (34, 6, 0.7), (57, 4, 0.8), (49, 2, 0.4), (61, 15, 0.4), (27, 1, 0.35)],
         False: [(60, 5, 0.8), (57, 14, 0.45), (62, 22, 0.4), (28, 1, 0.35), (46, 1, 0.45)]}

# the mesas' skyline, rows over the horizon: flat tops of unequal width, stepped shoulders, sheer sides
MESA = {False: [(46, 1), (47, 2), (48, 3), (49, 5), (56, 4), (58, 3), (60, 2)],
        True: [(51, 2), (53, 3), (54, 4), (59, 3), (60, 2)]}


def steps(pts, x):
    """The last point's height at or before column x: a skyline in sheer steps."""
    h = 0
    for px, v in pts:
        if x >= px:
            h = v
    return h


def put(im, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = arr(c)


def box(im, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(im, x, y, c(x, y) if callable(c) else c)


def land(im, art):
    """The mesas, the open desert, the side road running out to them, and the main road."""
    L = LAY[art]
    h, r = L['horizon'], L['road']
    far = [(0, 1), (8, 2), (20, 1), (33, 2), (44, 3), (64, 2)]
    for x in range(N):
        for y in range(h - steps(far, x), h):
            put(im, x, y, ramp('az_route_mesa', 7.4))
        m = steps(MESA[art], x)
        for y in range(h - m, h):
            put(im, x, y, ramp('az_route_mesa', 6.0 if y == h - m else 4.4 - 0.2 * (y - h + m)))
        for y in range(h, r):
            t = (y - h) / (r - h)
            put(im, x, y, ramp('az_route_sand', 5.2 - 1.8 * t + 1.0 * (pk.vnoise(x, y * 2.5, 5.0, 3) - 0.5)))
        for y in range(r, N):
            t = (y - r) / (N - 1 - r)
            s = (1.3 if art else 2.2) + 1.0 * (1 - t) + 1.0 * (pk.vnoise(x * 0.5, y * 1.6, 4.0, 9) - 0.5)
            put(im, x, y, ramp('az_route_road', s))
    a, b, v = L['away']
    for y in range(h, r + 1):                      # the side road, sweeping away to the mesas' foot
        t = (y + 0.6 - h) / (r - h)
        mid = v + ((a + b) / 2 - v) * t ** 1.25
        half = 0.6 + (b - a) / 2 * t ** 1.5
        for x in range(N):
            if abs(x + 0.5 - mid) < half:
                put(im, x, y, ramp('az_route_road', 8.4 - 4.4 * t ** 2))
        if t > 0.3 and (y - h) % 3 != 2:           # its centre line, in short dashes
            put(im, int(mid), y, ramp('az_route_glow', 6.0))
    for x in range(N):                             # the kerb: a pale worn edge, open where the side road joins
        if not a - 1 <= x <= b + 1:
            put(im, x, r, ramp('az_route_sand', 7.4))
            put(im, x, r - 1, ramp('az_route_sand', 5.4))
    y = r + (N - r) // 2 + (2 if art else 1)
    for x in range(N):                             # the worn centre line, in long dashes
        if (x + 3) % 16 < 8:
            put(im, x, y, ramp('az_route_glow', 5.0) if (x + 3) % 16 not in (0, 7) else ramp('az_route_road', 7.5))


DOORS = ['#2E8C92', '#B8485C', '#2E8C92', '#B8485C']


def town(im, art):
    """The motel wing and the diner: low, plain fronts with warm lamps."""
    L = LAY[art]
    foot = L['foot']
    x0, x1, top = L['motel']
    doors = [3, 12, 21] if art else [8, 15, 22]
    w = 4 if art else 3
    lamps = [(d + w + 1, top + 4) for d in doors]
    for y in range(top + 2, foot + 1):
        for x in range(x0, x1 + 1):
            s = (1.4 if art else 1.9) - (0.9 if y == top + 2 else 0)
            for lx, ly in lamps:
                d = math.hypot((x - lx) * 1.15, (y - ly) * 0.75)
                s += 4.6 * max(0.0, 1 - d / 5.5)
            put(im, x, y, ramp('az_route_wall', min(8.2, s)))
    for i, d in enumerate(doors):
        box(im, d, top + 4, d + w - 1, foot, lambda x, y: pk.mix(DOORS[i], '#FFD890' if x == d + w - 1 else '#2A2256',
                                                                0.34 if x == d + w - 1 else 0.22))
    for lx, ly in lamps:
        put(im, lx, ly, '#FFF6D0')
        put(im, lx, ly + 1, '#FFD880')
    # the flat roof, reaching out over the doors
    box(im, x0 - 2, top, x1 + 1, top, '#5E5290')
    box(im, x0 - 2, top + 1, x1 + 1, top + 1, '#352A60')
    # the diner: a rounded parapet, one wide window, a band of tile, a door at its end
    a, b, t = L['diner']
    for y in range(t, foot + 1):
        for x in range(a, b + 1):
            if y == t and x in (a, b):
                continue
            s = 2.4 if y > t + 1 else 3.6
            put(im, x, y, ramp('az_route_wall', s - (1.2 if x == b else 0)))
    box(im, a, t + 2, b, t + 2, '#3CA6A4')
    wy0, wy1 = t + 4, foot - (4 if art else 3)
    wx1 = b - (6 if art else 5)
    for y in range(wy0, wy1 + 1):
        for x in range(a + 2, wx1 + 1):
            put(im, x, y, ramp('az_route_glow', 8.6 - 1.1 * (y - wy0) + 0.8 * (pk.vnoise(x, y, 3.0, 5) - 0.5)))
    for i, x in enumerate(range(a + 3, wx1, 4 if art else 3)):      # stools' round tops along the counter
        put(im, x, wy1, '#7E3048')
        put(im, x + 1, wy1, '#7E3048')
    box(im, a, foot - 1, b, foot, '#40407E')
    box(im, b - (4 if art else 3), wy0, b - 2, foot, lambda x, y: ramp('az_route_glow', 6.8 - 0.35 * (y - wy0)))
    # their light on the forecourt
    for y in range(foot + 1, L['road']):
        for x in range(N):
            g = max(0.0, 1 - abs(x - (a + wx1) / 2) / 10.0) * 0.5
            for lx, _ in lamps:
                g = max(g, 0.42 * max(0.0, 1 - abs(x - lx) / 4.0))
            im[y, x] += (arr('#FFC078') - im[y, x]) * g


# the street lamp at the corner of the side road, on a curved arm: (column, foot, height, reach)
POST = {False: (50, 53, 20, 6), True: (52, 48, 18, 6)}


def post(im, art):
    x, foot, h, reach = POST[art]
    c = '#3A3062'
    box(im, x, foot - h + 2, x, foot, c)
    put(im, x + 1, foot - h + 1, c)
    box(im, x + 2, foot - h, x + reach, foot - h, c)
    lx, ly = x + reach, foot - h + 1
    put(im, lx, ly, '#FFF2C4')
    put(im, lx + 1, ly, '#FFE09A')
    for y in range(ly, ly + 8):
        for xx in range(lx - 5, min(N, lx + 7)):
            if (xx, y) not in ((lx, ly), (lx + 1, ly)) and xx != x:
                d = math.hypot(xx - lx - 0.5, (y - ly) * 0.8)
                im[y, xx] += (arr('#FFC890') - im[y, xx]) * 0.42 * max(0.0, 1 - d / 5.5) ** 1.3


# ---- the neon

# tubes drawn by hand: g the saguaro, f its filled middle on the face, c the cup, s steam, u the saucer
SAGUARO = {
    False: ['..ggg..', '..gfg..', '..gfg..', '..gfg.g', '..gfg.g', '..gfg.g', '..gfg.g', 'g.gfgg.', 'g.gfg..',
            'g.gfg..', 'g.gfg..', '.ggfg..', '..gfg..', '..gfg..', '..gfg..', '..gfg..', '..gfg..'],
    True: ['.....ggg.....', '....g...g....', '....g...g....', '....g...g....', '....g...g....', '....g...g..g.',
           '....g...g.g.g', '....g...g.g.g', '....g...g.g.g', '....g...g.g.g', '....g...ggg.g', '.g..g.......g',
           'g.g.g......g.', 'g.g.g...ggg..', 'g.ggg...g....', 'g.......g....', '.g......g....', '..ggg...g....',
           '....g...g....', '....g...g....', '....g...g....', '....g...g....'],
}
CUP = {
    False: ['...s..........', '....s..s......', '....s...s.....', '...s...s......', '..............', 'ccccccccccc...',
            'c.........ccc.', 'c.........c..c', 'c.........c..c', '.c.......cccc.', '..c.....c.....', '...ccccc......',
            '.uuuuuuuuuu...'],
    True: ['......s...........', '.......s..........', '.......s..........', '......s...s.......', '.....s.....s......',
           '.....s.....s......', '......s...s.......', '..................', 'ccccccccccccccc...', 'c.............ccc.',
           'c.............c..c', 'c.............c..c', 'c.............c..c', '.c...........c..c.', '.c...........ccc..',
           '..c.........c.....', '...c.......c......', '....ccccccc.......', '..................',
           '.uuuuuuuuuuuuu....'],
}
TUBE = {            # core, the glow's colour, the dull glass of a dark tube
    'g': ('#D2FFC8', '#3CF07C', '#3C7C70'),
    'c': ('#FFF0B4', '#FFA028', '#94684E'),
    's': ('#D4FFF6', '#34DCE0', '#4A7C96'),
    'u': ('#D4FFF6', '#34DCE0', '#4A7C96'),
    'p': ('#FFD8EC', '#FF3C9C', '#94487C'),
    'f': ('#30C870', None, '#2C5668'),
    'q': ('#D43A98', None, '#6A3468'),
    'b': ('#FFF0A8', '#FFA838', '#8A6A70'),
}
SIGN_AT = {False: dict(saguaro=(1, 10), cup=(33, 29)), True: dict(saguaro=(0, 3), cup=(34, 12))}


def arrow_mask(art):
    """The swooping arrow: a band that rises from its tail, bends over and comes down into a broad head."""
    n = 6
    m = np.zeros((N, N))
    if art:
        path = [(11.5, 29.5), (14, 24.6), (18, 21.8), (22.5, 21.8), (25.4, 24), (26.6, 27)]
        head, half = [(19.6, 26.6), (33.6, 26.6), (27.2, 34.8)], (0.9, 2.6)
    else:
        path = [(9.5, 35), (13, 32.4), (18, 31.6), (22, 33), (23.6, 36)]
        head, half = [(17.4, 35.8), (30, 35.8), (23.8, 43)], (0.8, 1.9)
    pts = []
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        for i in range(12):
            pts.append((ax + (bx - ax) * i / 12, ay + (by - ay) * i / 12))
    pts.append(path[-1])
    for y in range(N):
        for x in range(N):
            c = 0
            for j in range(n):
                for i in range(n):
                    px, py = x + (i + 0.5) / n, y + (j + 0.5) / n
                    ok = any(math.hypot(px - qx, py - qy) <= half[0] + (half[1] - half[0]) * k / (len(pts) - 1)
                             for k, (qx, qy) in enumerate(pts))
                    if not ok and head[0][1] <= py <= head[2][1]:
                        t = (py - head[0][1]) / (head[2][1] - head[0][1])
                        ok = (head[0][0] + (head[2][0] - head[0][0]) * t <= px
                              <= head[1][0] + (head[2][0] - head[1][0]) * t)
                    c += ok
            m[y, x] = c / n / n
    return m > 0.5


def outline(m):
    q = np.pad(m, 1)
    inner = q[:-2, 1:-1] & q[2:, 1:-1] & q[1:-1, :-2] & q[1:-1, 2:]
    return m & ~inner


def eave_bulbs(art):
    x0, x1, top = LAY[art]['motel']
    return [(x, top) for x in range(max(1, x0 - 1), x1 + 1, 3)]


def tubes(art):
    """Every sign's tubes: {sign: [(x, y, kind)]}."""
    out = {}
    for sign, rows in (('saguaro', SAGUARO[art]), ('cup', CUP[art])):
        x0, y0 = SIGN_AT[art][sign]
        out[sign] = [(x0 + i, y0 + j, ch) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.']
    # the arrow is filled with rosy glass: an empty outline this bent reads as a figure 2
    m = arrow_mask(art)
    rim = outline(m)
    out['arrow'] = [(int(x), int(y), 'p' if rim[y, x] else 'q') for y, x in zip(*np.nonzero(m))]
    out['bulbs'] = [(x, y, 'b') for x, y in eave_bulbs(art)]
    return out


def frames_of_signs(im, art):
    """What holds the signs up: the tall post, and short struts from the roofs. Nothing crosses a strut."""
    L = LAY[art]
    c = '#3A3062'
    if art:
        box(im, 6, 25, 6, L['motel'][2] - 1, c)
        box(im, 12, 31, 12, L['motel'][2] - 1, c)
        box(im, 27, 35, 27, L['motel'][2] - 1, c)
        box(im, 38, 32, 38, L['diner'][2] - 1, c)
        box(im, 44, 32, 44, L['diner'][2] - 1, c)
    else:
        box(im, 4, 27, 4, L['foot'], c)
        box(im, 10, 36, 10, L['motel'][2] - 1, c)
        box(im, 23, 43, 23, L['motel'][2] - 1, c)
        box(im, 36, 42, 36, L['diner'][2] - 1, c)
        box(im, 41, 42, 41, L['diner'][2] - 1, c)


def allowed(art):
    """Where light may change: everywhere on the art version; on the face it fades out before the clock's space."""
    if art:
        return np.ones((N, N))
    below = np.clip((YY - 27) / 4.0, 0, 1)
    side = np.clip((10 - XX) / 3.0, 0, 1)
    return np.maximum(below, side)


POOL = {False: dict(saguaro=(5, 8.0, 0.42), arrow=(19, 10.0, 0.50), cup=(39, 10.0, 0.42)),
        True: dict(saguaro=(6, 8.5, 0.40), arrow=(23, 10.5, 0.48), cup=(42, 10.5, 0.38))}


def light_maps(art, T):
    """For each sign the light it adds, full on: a halo round the tubes, and a wash and a pool in front of it."""
    L = LAY[art]
    ok = allowed(art)
    maps = {}
    for sign, px in T.items():
        g = np.zeros((N, N, 3))
        near = {}
        for x, y, kind in px:
            if kind in 'fq':
                continue
            d = np.hypot(XX - x, YY - y)
            v = near.setdefault(kind, np.zeros((N, N)))
            wide = (0.11 if art else 0.17) * np.exp(-((d / 4.0) ** 2))
            np.maximum(v, 0.62 * np.exp(-((d / 1.35) ** 2)) + wide, out=v)
        for kind, v in near.items():
            if sign == 'bulbs':
                v = v * 0.9
            g += v[..., None] * arr(TUBE[kind][1])
        if sign in POOL[art]:
            cx, w, s = POOL[art][sign]
            c = arr(TUBE[{'saguaro': 'g', 'arrow': 'p', 'cup': 'c'}[sign]][1])
            # on the road: a soft pool, broken into level streaks like worn, polished asphalt
            t = (YY - L['road']) / (N - 1 - L['road'])
            wide = w * (0.8 + 0.35 * np.clip(t, 0, 1))
            streak = np.array([[0.72 + 0.56 * pk.vnoise(x * 0.35, y * 1.0, 1.6, 17) for x in range(N)]
                               for y in range(N)])
            pool = s * np.exp(-(((XX - cx) / wide) ** 2)) * (1.0 - 0.45 * np.clip(t, 0, 1)) * streak
            pool[YY < L['road']] = 0
            wall = 0.16 * np.exp(-(((XX - cx) / (w * 0.9)) ** 2))
            wall[(YY < L['motel'][2]) | (YY >= L['road'])] = 0
            g += (pool + wall)[..., None] * c
        maps[sign] = g * ok[..., None]
    return maps


# the times, in poses: three steps up for each sign, then a long ease back, all of it once a loop
WAKE = {'saguaro': (21, 23, 25), 'cup': (24, 26, 28), 'arrow': (29, 32, 35), 'bulbs': (36, 38, 40)}
EASE = {'saguaro': (17, 21), 'cup': (16, 20), 'arrow': (48, 52), 'bulbs': (48, 52)}
UP = (0.36, 0.68, 1.0)


def level(sign, p):
    """How bright a sign is at pose p, 0..1. Counted in two laps, as some signs wake before the join."""
    best = 0.0
    for q in (p, p + BEATS, p + 2 * BEATS):
        a = WAKE[sign]
        off = EASE[sign][0] + (BEATS if EASE[sign][0] < a[0] else 0)
        end = EASE[sign][1] + (BEATS if EASE[sign][0] < a[0] else 0)
        if a[0] <= q < end:
            v = UP[sum(q >= t for t in a) - 1]
            if q >= off:
                v *= 1 - (q - off + 1) / (end - off + 1)
            best = max(best, v)
    return best


def horizon_fade(p):
    """The last colour sinking away while the signs shine, and coming back: 0 at frame 0, once a loop."""
    return round(8 * smoothstep(min((p - 3) / 9.0, (28 - p) / 9.0))) / 8


# ---- the pickup, drawn by hand, facing right

# r cream roof, R its shade, k glass, K its glint, t lit turquoise, T the body, d its shade, c chrome, h headlight,
# w tyre, o hub, x its darker centre, e a red tail lamp
PICKUP = ['.........rrrrrr.............',
          '........rrrrrrrr............',
          '........RkkkkkkKr...........',
          '........RkkkkkkkR...........',
          '........TTTTTTTTTttttttt....',
          'ccccccccTTTTTTTTTTTTTTTTt...',
          'TTTTTTTdTTTTTTTTTTdddttttt..',
          'dttttttdTTTTTTTTTdtttttTTThh',
          'ettTwwwtdcccccccddtTTwwwTThh',
          'cTTwooowTdTTTTTTdTTTwooowTTc',
          'ccdwoxowddddddddddddwoxowdcc',
          '....www..............www....']
CAR = {'r': '#FFF2D2', 'R': '#D8BCB0', 'k': '#1E2858', 'K': '#8CA8DC', 't': '#9CF4E4', 'T': '#4CCCC4', 'd': '#268C9C',
       'c': '#E8ECF4', 'h': '#FFF6C8', 'w': '#1C1838', 'o': '#D8D4E4', 'x': '#5C5482', 'e': '#F0485C'}
CAR_AT = {False: (18, 61), True: (17, 61)}         # left column at frame 0, the tyres' last row
LAP, STRIDE = BEATS * 4, 4
HUBS = [(4, 9), (21, 9)]
LONG = len(PICKUP[0])


def car_x(art, p):
    return (CAR_AT[art][0] + STRIDE * p + 40) % LAP - 40


def pickup(im, art, p, glow):
    x0, foot = car_x(art, p), CAR_AT[art][1]
    y0 = foot - len(PICKUP) + 1
    # the headlight on the road: a warm wedge, brightest near the lamp
    for y in range(foot - 5, min(N, foot + 2)):
        for x in range(max(0, x0 + LONG), min(N, x0 + LONG + 23)):
            d = x - x0 - LONG
            spread = 0.8 + 0.16 * d
            v = y - (foot - 3.2 + 0.11 * d)
            if abs(v) < spread and y >= LAY[art]['road']:
                a = 0.62 * (1 - d / 23.0) * smoothstep((spread - abs(v)) / 1.4)
                im[y, x] += (arr('#FFDC8C') - im[y, x]) * a
    for x in range(x0 + 1, x0 + LONG - 1):               # its shadow
        if 0 <= x < N:
            for y, a in ((foot, 0.55), (foot + 1, 0.4)):
                if y < N:
                    im[y, x] += (arr('#221C44') - im[y, x]) * a
    for j, row in enumerate(PICKUP):
        for i, ch in enumerate(row):
            if ch in CAR:
                c = arr(CAR[ch])
                if j < 7 and 0 <= x0 + i < N:          # the signs' colours slide over its roof and back
                    c = 255 - (255 - c) * (1 - np.clip(0.55 * glow[LAY[art]['road'] + 1, x0 + i], 0, 255) / 255)
                put(im, x0 + i, y0 + j, c)
    for hx, hy in HUBS:                            # a shadow goes round the hub as it rolls
        i, j = ((0, 1), (0, 0), (2, 0), (2, 1))[p % 4]
        put(im, x0 + hx + i, y0 + hy + j, '#9C90B4')


# ---- the tumbleweed

# a, b straw, d the dark between the twigs; a twig or two sticks out, so that it is no ball
WEED = [['...ab.a', '.abada.', 'adbaab.', 'babdaba', '.abbdb.', 'b.bab..'],
        ['a.aba..', '.badab.', 'abaadba', '.dbabab', '.abdba.', '..ab..b']]
STRAW = {'a': '#E0B07C', 'b': '#B08070', 'd': '#5E4258'}
WEED_FROM = 9


def tumbleweed(im, art, p):
    q = p - WEED_FROM
    x = -6 + 4 * q
    if not 0 <= q <= 17:
        return
    hop = (0, 1, 2, 1)[q % 4]
    foot = LAY[art]['road'] + (7 if art else 5)
    for i in range(1, 6):
        if 0 <= x + i < N:
            im[foot + 1, x + i] += (arr('#2C2650') - im[foot + 1, x + i]) * 0.4
    for j, row in enumerate(WEED[q % 2]):
        for i, ch in enumerate(row):
            if ch in STRAW:
                put(im, x + i, foot - 5 - hop + j, STRAW[ch])


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        sky = {}
        for f in {horizon_fade(p) for p in range(BEATS)}:
            im = np.zeros((N, N, 3))
            for y in range(N):
                im[y, :] = arr(pk.stops_colour(sky_stops(art, f), y))
            for x, y, a in STARS[art]:
                im[y, x] += (arr('#FFF4E0') - im[y, x]) * a
            land(im, art)
            town(im, art)
            frames_of_signs(im, art)
            post(im, art)
            sky[f] = im
        T = tubes(art)
        _STILL[art] = (sky, T, light_maps(art, T))
    return _STILL[art]


def frame_at(p, art):
    sky, T, maps = still(art)
    im = sky[horizon_fade(p)].copy()
    glow = np.zeros((N, N, 3))
    for sign, m in maps.items():
        glow += m * level(sign, p)
    im = 255 - (255 - im) * (1 - np.clip(glow, 0, 255) / 255)       # light laid on light, never past white
    for sign, px in T.items():
        v = level(sign, p)
        for x, y, kind in px:
            core, _, dull = TUBE[kind]
            put(im, x, y, pk.mix(dull, core, v))
    tumbleweed(im, art, p)
    pickup(im, art, p, glow)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'neon')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'blue hour': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
