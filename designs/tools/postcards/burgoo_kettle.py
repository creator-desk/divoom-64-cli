"""burgoo-kettle: Burgoo, in the Kentucky series.

The picture. Supper on a town square at dusk. A great round-bellied black iron kettle stands over a wood fire in a low ring of
bricks, seen from a little above, so that the stew shows as a broad ellipse: red-brown, with corn, carrot, green beans and
potato. A neighbour in a denim shirt and an apron, cropped by the panel's edge, stirs it with a long wooden paddle. On a trestle
table with a blue checked cloth stand enamel bowls in a row, two of them full and steaming, and a square of cornbread. Behind,
small and soft: brick shopfronts with warm windows, a round tree, a string of bulbs and a few neighbours at a table.

The story, once a loop (48 frames at 200 ms). The paddle makes one slow turn and the stew goes round with it. A ladle comes in
from the right, dips, and fills the next bowl, which begins to steam. The row slides along by one place, an empty bowl takes
the place of the full one, and the fire flares, sends up three sparks and settles.

The face. The same supper lower and smaller, under plain dusk sky: nothing at x 10-54 above row 28 changes.

How it is drawn. Solids are numpy masks in flat whole steps of one ramp per material; the bowls, the cornbread and the neighbours
are sprites of letters. Light from the fire is added as steps.

Helpers to copy: kettle (a round pot from above, dusk on one side and fire below), stew (pieces carried round an ellipse in
whole pixels), limb (a thick line with a lit and a shaded side), flames (tongues with three slow poses each), steam (broad
wisps that rise and close the loop).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'burgoo-kettle'
FRAMES, SPEED = 48, 200
META = {"title": "Burgoo", "category": "creative",
        "description": "A great iron kettle of burgoo, Kentucky's thick stew, steams over a fire at a town-square supper while a "
                       "ladle fills the bowls. #kentucky #food #pixelart"}
TEXT = ('#E2F6E2', '#FFD45E')          # the series' pair for dusk, light on dark

pk.register_ramps({
    # the series' ramps: evening sky, spring trees, wood, lamp and fire light
    'ky_dusk': pk.make_ramp(['#0C1C44', '#1C3C74', '#4A5A9C', '#96688E', '#DC8460', '#FDB850', '#FFE9A4']),
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    'ky_lamp': pk.make_ramp(['#3A1420', '#80301E', '#C8601C', '#F59A2A', '#FFCC60', '#FFF1BC']),
    # black iron under a dusk sky: near black (0-2), slate (3-5), blue sheen (6-8)
    'ky_burgoo_iron': pk.make_ramp(['#0F0E1A', '#1C1D30', '#2D3450', '#4A5A82', '#7E98BC', '#C4D6E4']),
    # black iron over a fire: near black (0-2), maroon (3-4), ember (5-7), amber (8-10)
    'ky_burgoo_ember': pk.make_ramp(['#14101C', '#301822', '#622622', '#A84820', '#E88432', '#FFC86C']),
    # the stew: dark gravy (0-2), red-brown (3-6), glossy orange-red (7-10)
    'ky_burgoo_stew': pk.make_ramp(['#3A1218', '#66201C', '#943620', '#BC5226', '#E07E38', '#FFC27A']),
    # brick fronts: plum dusk (0-2), rose brick (3-6), lamplit (7-10)
    'ky_burgoo_brick': pk.make_ramp(['#2C2248', '#4A2E54', '#743E56', '#A05650', '#CC7E50', '#F4B873']),
    # the square's paving: violet dusk (0-3), mauve (4-5), firelit (6-10)
    'ky_burgoo_paving': pk.make_ramp(['#262244', '#403258', '#664860', '#98645A', '#D0925C', '#F8CE88']),
    # blue checked cloth: navy (0-2), blue (3-5), pale blue (6-8)
    'ky_burgoo_cloth': pk.make_ramp(['#1C2A58', '#2C4884', '#4A72AE', '#82A6CE', '#BCD2E2', '#F0F0E4']),
    # cream enamel: lilac shade (0-3), cream (6-10)
    'ky_burgoo_enamel': pk.make_ramp(['#5C4C70', '#8C7890', '#BCA8A8', '#E6D2B8', '#FAEBCE', '#FFF9E8']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0, wrap=None):
    """Smooth value noise in 0..1 on arrays, features about `scale` across; wrap: its period down the rows, in features."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    y1 = y0 + 1
    if wrap:
        y0, y1 = y0 % wrap, y1 % wrap
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y1, seed), _hash(x0 + 1, y1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def tone(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def whole(step, per=1.0):
    return np.round(step * per) / per


def lay(im, on, name, step, per=1.0):
    """Paint the mask `on` with a ramp at a step (a number or an array), in whole steps."""
    im[on] = colours(name, np.broadcast_to(whole(np.asarray(step, float), per), (N, N)))[on]


def dot(im, x, y, c, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + np.asarray(c, float) * a


def sprite(im, rows, x0, y0, legend):
    """A hand-drawn sprite of letters, its top left at (x0, y0)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                dot(im, x0 + i, y0 + j, legend[ch])


def limb(im, a, b, wide, lit, mid, dark):
    """A thick straight line with a lit upper edge and a shaded lower one: an arm, a handle, a log."""
    (x0, y0), (x1, y1) = a, b
    d = np.array([x1 - x0, y1 - y0], float)
    n = max(np.hypot(*d), 1e-6)
    d /= n
    t = (XX - x0) * d[0] + (YY - y0) * d[1]
    off = -(XX - x0) * d[1] + (YY - y0) * d[0]
    if d[0] < 0:
        off = -off
    on = (t >= -0.5) & (t <= n + 0.5) & (np.abs(off) <= wide / 2)
    im[on] = mid
    if wide >= 2:
        im[on & (off < -wide / 2 + 1)] = lit
        im[on & (off > wide / 2 - 1)] = dark


# ---- the two views

PLAN = {
    True: dict(
        sky=[(0, 1.8), (8, 2.8), (16, 3.8), (24, 5.0), (34, 6.6)],
        rim=(26.5, 17.0, 15.5, 7.0), belly=[(17, 14.0), (22, 13.8), (25, 15.6), (28, 16.8), (31, 17.0), (34, 16.4), (37, 14.6), (40, 11.4), (42, 7.6), (43, 5.0)], base=42,
        stew=(13.0, 4.8, 0.5), table=51, fire=(26.5, 48), flame=1.0,
        cook=dict(hand=(11.5, 6.0), reach=0.22, long=33, elbows=((-1, 13), (-2, 5)), body=8, top=0),
        slots=16, first=12, bowl=50, pour=44, bread=(52, 56),
        ladle=dict(dip=(34, 18), hand=(13, -7), lift=1.0),
        steam=[(24, 18, 24, 1.4, 7.0, 0.0), (35, 17, 17, 2.2, 4.0, 0.45)], quiet=0),
    False: dict(
        sky=[(0, 1.8), (10, 2.5), (20, 3.0), (27, 3.4), (32, 5.2), (40, 6.6)],
        rim=(28.5, 36.0, 13.5, 5.4), belly=[(36, 12.0), (40, 12.0), (42, 13.4), (44, 14.6), (46, 14.7), (48, 13.8), (50, 11.4), (52, 7.8), (53, 5.0)], base=52,
        stew=(11.4, 3.6, 0.4), table=57, fire=(28.5, 55), flame=0.75,
        cook=dict(hand=(7.0, 28.5), reach=0.16, long=25, elbows=((-2, 33), (-3, 27)), body=6, top=22),
        slots=16, first=9, bowl=56, pour=41, bread=(51, 58),
        ladle=dict(dip=(37, 37), hand=(15, -3), lift=0.5),
        steam=[(26, 37, 10, 1.0, 4.5, 0.0), (36, 36, 8, 2.0, 3.0, 0.45)], quiet=28),
}


# ---- the square behind

WINDOW, GLASS = '#FFD27A', '#F2A04C'


def front(im, x0, x1, top, foot, step, shop, rooms, cornice=1.5):
    """One plain brick shopfront: its cornice, a row of unlike upstairs windows and one wide lit shop window under an awning.
    shop: (first column, last, top row, last row, awning ramp step or None); rooms: (column, row, width, height, lit)."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    course = np.floor(YY / 2)
    s = step + 0.5 * (_hash(np.floor((XX + 2 * (course % 2)) / 4), course, 5) > 0.72) + 0.06 * (YY - top)
    lay(im, on, 'ky_burgoo_brick', s, 2)
    lay(im, on & (YY == top), 'ky_burgoo_brick', step + cornice)
    lay(im, on & (YY == top + 1), 'ky_burgoo_brick', step - 1.5)
    for x, y, w, h, lit in rooms:
        for j in range(h):
            for i in range(w):
                dot(im, x + i, y + j, rgb(WINDOW if j else GLASS) if lit else tone('ky_burgoo_brick', 0.6))
    if shop:
        a, b, y0, y1 = shop
        for y in range(y0, y1 + 1):
            for x in range(a, b + 1):
                dot(im, x, y, rgb('#FFE2A0') if y > y0 + 1 else rgb(WINDOW))
        for x in range(a - 1, b + 2):
            dot(im, x, y0 - 2, tone('ky_leaf', 3.2))
            dot(im, x, y0 - 1, tone('ky_leaf', 3.2 if (x - a) % 4 < 2 else 5.4))
            dot(im, x, y0, tone('ky_leaf', 1.6))


TUFTS = [(-0.6, 0.35, 0.42), (0.6, 0.3, 0.42), (0.0, 0.4, 0.45), (-0.45, -0.15, 0.45), (0.45, -0.2, 0.45), (0.0, -0.45, 0.45)]


def tree(im, cx, cy, size, foot):
    """A round tree in the dusk, its underside warmed by the shop windows."""
    on = (np.abs(XX - cx) <= 0.8) & (YY >= cy) & (YY <= foot)
    lay(im, on, 'ky_oak', 2)
    for n, (u, v, r) in enumerate(TUFTS):
        d = np.hypot(XX - cx - u * size, (YY - cy - v * size) * 1.1) / (r * size) + 0.5 * (vn(XX, YY, 1.6, 60 + n) - 0.5)
        lay(im, d <= 1, 'ky_leaf', 1.2 - 0.9 * v + 1.0 * u + 1.2 * (vn(XX, YY, 1.6, 70 + n) - 0.3))


def bulbs(im, x0, y0, x1, y1, sag, gap, skip=()):
    """A string of warm bulbs: a thin wire, and under it 2 px lamps with a faint glow."""
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        if 0 <= x < N:
            dot(im, x, y, tone('ky_dusk', 0.6), 0.85)
    for x in range(x0 + gap // 2, x1, gap):
        if x in skip:
            continue
        t = (x + 0.5 - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)) + 1
        d = np.hypot(XX - x - 0.5, YY - y - 0.5)
        a = 0.30 * np.clip(1 - d / 4.2, 0, 1)[..., None]
        im[:] = im * (1 - a) + np.array(rgb('#FFB45C'), float) * a
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            dot(im, x + i, y + j, rgb('#FFF0B8' if j == 0 else '#FFC85C'))


FOLK = {'h': '#3A2430', 'H': '#C89858', 'g': '#8C8494', 's': '#C88460', 'S': '#8A5440', 'R': '#C24C50', 'T': '#3C8C8C', 'Y': '#E0A840', 'V': '#7C5C9C',
        'w': '#F4E2C0', 'W': '#C8AC98', 'l': '#3A2840'}


def square(art):
    """Everything behind the kettle: sky, shops, tree, bulbs, paving, the neighbours' table."""
    V = PLAN[art]
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in V['sky']], [v for _, v in V['sky']])
    im[:] = colours('ky_dusk', whole(s, 4))
    F = {k: np.array(rgb(c), float) for k, c in FOLK.items()}
    if art:
        front(im, -2, 16, 6, 37, 2.6, None, [(8, 12, 3, 5, True), (13, 12, 2, 5, False)])
        front(im, 37, 50, 9, 37, 3.6, (40, 48, 26, 33), [(40, 14, 3, 5, False), (45, 14, 3, 5, True)])
        front(im, 51, 66, 14, 37, 2.8, None, [(56, 18, 3, 4, True), (61, 18, 2, 4, False)])
        ground = 35
    else:
        front(im, -2, 17, 28, 46, 2.4, None, [(12, 33, 2, 4, True)])
        front(im, 18, 43, 30, 46, 3.2, None, [(20, 33, 2, 3, False), (38, 33, 2, 3, True)], 1.0)
        front(im, 44, 54, 29, 46, 3.6, (46, 52, 38, 43), [])
        front(im, 55, 66, 21, 46, 2.8, None, [(57, 25, 2, 4, True), (61, 25, 2, 4, False)])
        ground = 45
    fx, fy = V['fire']
    d = np.hypot(XX - fx, (YY - fy) * 1.6)
    lay(im, YY >= ground, 'ky_burgoo_paving', 2.8 + 4.2 * np.clip(1 - d / 34, 0, 1) + 0.6 * (_hash(np.floor((XX + 3 * np.floor(YY / 2)) / 6), np.floor(YY / 2), 3) - 0.5), 2)
    if art:
        tree(im, 60, 25, 7.5, 37)
        bulbs(im, 4, 2, 64, 3, 2.6, 9)
        sprite(im, ['.hh...HH...gg..', '.ss...SS...ss..', 'RRR..TTTT.YYY..', 'RRR..TTTT.YYY..', 'wwwwwwwwwwwwwww', 'WWWWWWWWWWWWWWW', '.l...........l.', '.l...........l.'], 47, 35, F)
    else:
        tree(im, 61, 38, 5.5, 46)
        bulbs(im, 40, 29, 66, 28, 2.6, 8)
        sprite(im, ['.hh..HH..', '.ss..SS..', 'RRR.TTT.Y', 'wwwwwwwww', 'WWWWWWWWW', '.l.....l.'], 49, 44, F)
    return im


# ---- the fire

def flames(im, V, p, front_only):
    """Tongues of flame, each with three slow poses, held two poses each and taking turns. They stand higher in the middle of
    the loop, when a log settles."""
    cx, foot = V['fire']
    q = V['flame']
    flare = ease((p - 14) / 4) * (1 - ease((p - 22) / 6))
    for n, (dx, tall, wide, lean, ahead) in enumerate(TONGUES):
        if ahead != front_only:
            continue
        pose = (0, 1, 2, 1)[((p + n * 3) // 4) % 4]
        h = (tall + (0, 1.6, 2.8)[pose] + 1.4 * flare) * q
        lx = (lean + (-1, 0.4, 1.4)[(pose + n) % 3]) * q
        u = np.clip((foot - YY) / h, 0, 1)
        half = wide * q * (1 - u) ** 0.75 * (1 + 0.25 * np.sin(u * 5 + n))
        off = np.abs(XX - (cx + dx * q * 1.0 + lx * u * u + 0.0))
        on = (YY <= foot - np.round(3 * q * ((XX - cx) / (20 * q)) ** 2)) & (u < 1) & (off <= half + 0.2)
        s = 9.0 - 3.4 * u - 2.8 * off / np.maximum(half, 0.8)
        lay(im, on, 'ky_lamp', np.clip(s, 4, 9))


# right of the middle, height, half width, lean, in front of the kettle's foot
TONGUES = [(-13.5, 8, 2.8, -2.2, False), (14, 11, 3.4, 1.8, False), (-8, 7, 3.6, -2.4, True), (6.5, 4.5, 2.8, 1.2, True), (-1, 3.4, 4.2, 0.8, True),
           (3.5, 5.5, 3.2, -0.8, True)]


def hearth(im, V):
    """The bed of the fire: embers and two logs inside the far side of the brick ring."""
    cx, foot = V['fire']
    q = V['flame']
    bricks(im, cx, foot - 4 * q, 19 * q, -3 * q, q, 4.6)
    on = (np.abs(XX - cx) < 16 * q) & (YY > foot - 4 * q) & (YY <= foot - 1)
    lay(im, on, 'ky_lamp', 4.6 + 2.4 * vn(XX, YY, 2.6, 9))
    L = [tone('ky_lamp', s) for s in (5.4, 4.2, 3.4)]
    limb(im, (cx - 13 * q, foot - 1), (cx - 1 * q, foot - 5 * q), 3 * q, *L)
    limb(im, (cx + 14 * q, foot - 2 * q), (cx + 2 * q, foot - 3 * q), 3 * q, *L)


def bricks(im, cx, row, wide, bend, q, step):
    """One course of the low ring, curving away from us: a tone to a brick, dark joints. bend: rows its ends stand higher (+) or lower."""
    size = 5 if q == 1 else 4
    x = XX - cx
    y = np.round(row - bend * (x / wide) ** 2)
    tall = 3 if q == 1 else 2
    on = (np.abs(x) <= wide) & (YY >= y) & (YY < y + tall)
    n = np.floor((x + 100) / size)
    joint = np.floor(x + 100) % size == 0
    lay(im, on, 'ky_burgoo_brick', np.where(joint, 1.2, step + 1.3 * (_hash(n, row, 12) - 0.5) + 1.2 * (YY == y)))


# ---- the kettle and the stew

def kettle(im, V, glow):
    """A great round iron pot: a blue dusk sheen on its left shoulder, the fire's warmth creeping up from below."""
    cx, cy, rx, ry = V['rim']
    ys, ws = [a for a, _ in V['belly']], [b for _, b in V['belly']]
    half = np.interp(YY, ys, ws)
    on = (YY >= cy) & (YY <= ys[-1]) & (np.abs(XX - cx) <= half)
    u, v = (XX - cx) / np.maximum(half, 1), (YY - cy) / (ys[-1] - cy)
    iron = 2.0 + 1.0 * (u < -0.2) + 1.6 * np.exp(-((u + 0.62) / 0.16) ** 2) * (v > 0.2) * (v < 0.72) + 3.2 * (u < -0.91) * (v < 0.75) - 0.8 * (v < 0.14)
    lay(im, on, 'ky_burgoo_iron', iron)
    warm = 17 * (v - 0.66 + 0.10 * u * u + 0.07 * u) + glow
    hot = on & (warm > 1.4)
    lay(im, hot, 'ky_burgoo_ember', np.clip(1.6 + 0.8 * warm, 2, 6))
    lay(im, on & (u > 0.92) & (v > 0.12), 'ky_burgoo_ember', 5.5 + 2 * v)
    # its lip: a thick ring, pale toward the sky at the back left, warm at the front right
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    a, b, down = V['stew']
    inner = np.hypot((XX - cx) / (a + 0.6), (YY - cy - down * 0.3) / (b + 0.9))
    ring = d <= 1
    s = 4.4 - 1.8 * (XX - cx) / rx + 1.4 * (YY > cy) * (d < 0.90)
    lay(im, ring, 'ky_burgoo_iron', np.clip(s, 2, 7.0))
    lay(im, (YY > cy + 1) & (np.abs(XX - cx) < rx - 1.5) & (d > 1) & (np.hypot((XX - cx) / rx, (YY - 1 - cy) / ry) <= 1), 'ky_burgoo_iron', 0.4)
    lay(im, ring & (inner <= 1), 'ky_burgoo_iron', 0.6)
    return np.hypot((XX - cx) / a, (YY - cy - down) / b)


# the pieces: kind, share of the way out, angle in thirds of a turn. They repeat every third of a turn, so a third closes the loop
PIECES = [('corn', 0.90, 0.02), ('carrot', 0.74, 0.17), ('bean', 0.92, 0.30), ('potato', 0.62, 0.45), ('corn', 0.88, 0.53), ('carrot', 0.93, 0.70),
          ('potato', 0.88, 0.88), ('corn', 0.50, 0.84), ('carrot', 0.36, 0.10)]
SHAPES = {'corn': ['YY', 'yy'], 'carrot': ['.OO', 'OOo'], 'bean': ['GG.', '.Gg'], 'potato': ['PPP', 'ppp']}
PIECE = {'Y': '#FFD84A', 'y': '#E09A28', 'O': '#FF8E2C', 'o': '#CC5A1C', 'G': '#8CBC4A', 'g': '#4E7C38', 'P': '#FFE9B8', 'p': '#D8A878'}
TURN = 3                               # looks repeat this many times round


def stew(im, V, d, p):
    """The surface: red-brown with a slow swirl, its pieces carried round in whole pixels."""
    cx, cy, _, _ = V['rim']
    a, b, down = V['stew']
    on = d <= 1
    ang = np.arctan2((YY - cy - down) / b, (XX - cx) / a)
    turn = 2 * math.pi / TURN * p / BEATS
    s = 5.0 + 1.1 * np.sin(TURN * (ang - turn) + 5.0 * d) - 1.6 * (d > 0.86) * (YY < cy) + 0.8 * (YY > cy + down) * (d > 0.7)
    lay(im, on, 'ky_burgoo_stew', s)
    P = {k: np.array(rgb(c), float) for k, c in PIECE.items()}
    for t in range(TURN):
        for kind, out, third in PIECES:
            w = 2 * math.pi * (t + third) / TURN + turn
            x, y = cx + out * a * math.cos(w), cy + down + out * b * math.sin(w)
            rows = SHAPES[kind]
            x0, y0 = int(round(x - len(rows[0]) / 2)), int(round(y - 1))
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch in P and 0 <= x0 + i < N and on[y0 + j, x0 + i]:
                        im[y0 + j, x0 + i] = P[ch]


# ---- hands and tools

DENIM = [tone('ky_burgoo_cloth', s) for s in (4.6, 3.2, 1.6)]
APRON = [np.array(rgb(c), float) for c in ('#F6E6CC', '#D2BCB4', '#8E7C92')]
SKIN = [np.array(rgb(c), float) for c in ('#E8A878', '#C47C54', '#8C4C40')]
DARK = [np.array(rgb(c), float) for c in ('#B87850', '#8A5038', '#5A3034')]
PLAID = [np.array(rgb(c), float) for c in ('#F0B040', '#CC8030', '#8C4C30')]
WOOD = [tone('ky_oak', s) for s in (9, 7, 4.4)]


def fist(im, x, y, skin):
    """A closed hand on a handle: three by three with one corner off and a shaded knuckle row."""
    x, y = int(round(x)), int(round(y))
    for j, row in enumerate(['LLM', 'LMM', 'MDD']):
        for i, ch in enumerate(row):
            dot(im, x - 1 + i, y - 1 + j, skin['LMD'.index(ch)])


def stir(im, V, p):
    """The paddle's blade at pose p, round the stew once a loop, and the two hands that follow it."""
    cx, cy, _, _ = V['rim']
    a, b, down = V['stew']
    w = math.pi * (p - 8) / 16 + math.pi
    tip = np.array([cx + 0.60 * a * math.cos(w), cy + down + 0.52 * b * math.sin(w)])
    C = V['cook']
    hand = np.array(C['hand']) + C['reach'] * np.array([a * math.cos(w), b * math.sin(w)]) * np.array([0.6, 1.0])
    d = tip - hand
    n = np.hypot(*d)
    d /= n
    end = hand - d * max(2.0, C['long'] - n)
    # the body at the panel's edge: denim shirt, oat apron tied at the waist, dark trousers
    top, wide, q = C['top'], C['body'], V['flame']
    y = (YY - top) / q
    edge = wide + np.interp(y, [0, 3, 10, 18, 24, 34, 35, 60], [-4, -2, -1, -1.6, -0.4, 0, -2.2, -2.8]) * q
    on = (XX < np.round(edge)) & (YY >= top) & (YY < V['table'])
    lay(im, on, 'ky_burgoo_cloth', 2.8 + 1.6 * (XX >= np.round(edge) - 1))
    lay(im, on & (y >= 35), 'ky_burgoo_iron', 2.0 + 1.6 * (XX >= np.round(edge) - 1))
    bib = on & (y >= 9) & (y < 35)
    im[bib] = APRON[1]
    im[bib & (XX >= np.round(edge) - 1)] = APRON[0]
    im[bib & (XX < np.round(edge) - 4)] = (APRON[1] + APRON[2]) / 2
    lay(im, on & (XX < np.round(edge) - 3 * q - 1) & (y >= 9) & (y < 18), 'ky_burgoo_cloth', 2.4)
    lay(im, bib & (np.round(y) == 18), 'ky_burgoo_cloth', 3.0)               # the waist string
    im[bib & (np.round(y) == 23) & (XX < np.round(edge) - 2)] = APRON[2]     # a pocket's edge
    k = np.round
    q = 3.2 if V['flame'] == 1 else 2.6
    far, near = hand - d * 5.5 * V['flame'], hand
    e0, e1 = C['elbows']
    limb(im, e1, k(far), q, *SKIN)
    limb(im, e1, k(far * 0.35 + np.array(e1) * 0.65), q + 1, *DENIM)
    # a soft furrow round the blade, then the paddle: shaft, shoulder, blade down into the stew
    ring = np.hypot((XX - tip[0]) / 4.4, (YY - tip[1]) / 1.9)
    surf = np.hypot((XX - cx) / a, (YY - cy - down) / b) <= 1
    lay(im, surf & (ring <= 1), 'ky_burgoo_stew', 2.6)
    lay(im, surf & (ring <= 1.25) & (ring > 0.95) & (YY > tip[1]), 'ky_burgoo_stew', 7.5)
    limb(im, k(end), k(tip), 2, *WOOD)
    limb(im, k(tip - d * 6 * V['flame']), k(tip), 4 if V['flame'] == 1 else 3, *WOOD)
    fist(im, *far, SKIN)
    limb(im, e0, k(near), q, *SKIN)
    limb(im, e0, k(near * 0.4 + np.array(e0) * 0.6), q + 1, *DENIM)
    fist(im, *near, SKIN)


# the ladle's way: the place it has reached (see `ladle`) at each pose; it dips at f, carries stew from g to k and pours at k
WAY = {1: 'b', 2: 'c', 3: 'd', 4: 'e', 5: 'f', 6: 'f', 7: 'g', 8: 'h', 9: 'i', 10: 'j', 11: 'k', 12: 'k', 13: 'k', 14: 'l', 15: 'n', 16: 'o'}


def ladle(im, V, p):
    """A neighbour's forearm from the right with a ladle: in, down into the stew, across to the bowl, tipped, and away."""
    if p not in WAY:
        return None
    L = V['ladle']
    dx, dy = L['dip']
    q = V['flame']
    z = q * L['lift']
    bx, by = V['pour'], V['bowl'] - 5 * q
    path = {'b': (57, dy - 9 * z), 'c': (49, dy - 8 * z), 'd': (42, dy - 6 * z), 'e': (37, dy - 3 * z), 'f': (dx, dy),
            'g': (dx + 1, dy - 3 * z), 'h': (40, dy - 5 * z), 'i': (44, dy + 1), 'j': (bx, (dy + by) / 2 + 2), 'k': (bx, by), 'l': (bx + 3, by - 3 * q),
            'm': (bx + 8, by - 7 * q), 'n': (bx + 14, by - 10 * q), 'o': (bx + 21, by - 12 * q)}
    s = WAY[p]
    x, y = (int(round(c)) for c in path[s])
    hx, hy = x + L['hand'][0] * q, y + L['hand'][1] * q
    steel, shine, shade = (np.array(rgb(c), float) for c in ('#9AA2B8', '#E6E4E0', '#565878'))
    limb(im, (x + 2, y - 1), (hx, hy), 1.2, steel, steel, steel)
    limb(im, (hx + 1, hy), (70, hy + 4 * q), 3.2 * q ** 0.5, *DARK)
    limb(im, (hx + 8 * q, hy + 2 * q), (72, hy + 5 * q), 4.4 * q ** 0.5, *PLAID)
    fist(im, hx, hy, DARK)
    full = s in 'ghijk'
    if s == 'f':                                         # only the far lip shows above the stew
        for i in range(-2, 3):
            dot(im, x + i, y - 1, shine)
        return s
    for i in range(-2, 4):
        dot(im, x + i, y - 1, rgb('#D86A30') if full and -2 < i < 3 else shine)
        dot(im, x + i, y, steel if i < 2 else shade)
        dot(im, x + i, y + 1, steel if i < 1 else shade)
    for i in range(-1, 3):
        dot(im, x + i, y + 2, shade)
    if s == 'k':
        for j in range(0, int(6 * q)):                   # the stew runs into the bowl, two pixels wide
            dot(im, x - 3, y + j, tone('ky_burgoo_stew', 7))
            dot(im, x - 2, y + j, tone('ky_burgoo_stew', 5))
    return s


# ---- the table

BOWL = {
    True: ['...RRRRRRR...', '.RRiiiiiiiRR.', 'RiijjjjjjjiiR', 'RijjjjjjjjjiR', '.RRjjjjjjjRR.', '.CCRRRRRRRcd.', '.CCCCCCCCccd.', '..CCCCCCccd..', '....ccccd....'],
    False: ['..RRRRRRR..', 'RRiiiiiiiRR', 'RijjjjjjjiR', '.RRjjjjjRR.', '.CCRRRRRcd.', '..CCCCCcd..', '...cccdd...'],
}
FOOD = {True: {(4, 2): 'O', (5, 2): 'O', (8, 2): 'Y', (3, 3): 'G', (4, 3): 'G', (7, 3): 'P', (8, 3): 'P'},
        False: {(3, 2): 'O', (4, 2): 'O', (6, 2): 'P', (7, 2): 'G'}}
ENAMEL = {'R': np.array(rgb('#2F7C78'), float), 'i': tone('ky_burgoo_enamel', 6), 'j': tone('ky_burgoo_enamel', 3.4), 'C': tone('ky_burgoo_enamel', 9),
          'c': tone('ky_burgoo_enamel', 6), 'd': tone('ky_burgoo_enamel', 3)}
BREAD = {True: ['..LLLLLLLLL.', '.LLBLLLLLBLL', '.LLLLLBLLLLL', 'LLBLLLLLLBL.', 'SSSSSSSSSSDS', 'SsSSSsSSSsD.', 'ssssssssssD.', 'WWWWWWWWWWWW'],
         False: ['.LLLLLLLL', '.LLBLLLBL', 'LLLLLLLL.', 'SSSSSSSSD', 'ssSsssSsD', 'WWWWWWWWW']}
CRUMB = {'L': '#FFDC78', 'B': '#F0B448', 'S': '#E8A040', 's': '#C87C34', 'D': '#A05C34', 'W': '#E6D2B8'}


def cloth(im, V):
    """The trestle table's top under a blue checked cloth; the checks grow toward us."""
    top = V['table']
    on = YY >= top
    deep = YY - top
    row = np.floor(deep / 2 + deep * deep / 400)
    wide = 3 + 0.04 * deep
    col = np.floor((XX - 32) / wide)
    lay(im, on, 'ky_burgoo_cloth', np.where((row + col) % 2 == 0, 5.6, 3.6))
    lay(im, YY == top, 'ky_burgoo_cloth', 6.4)


def bowl(im, art, cx, top, level):
    """One enamel bowl with a red rim, its middle column at cx; level: how far it is filled, 0..1."""
    rows = BOWL[art]
    x0 = cx - len(rows[0]) // 2
    n = len(rows[0])
    for j in (0, 1):                                     # its shadow on the cloth, falling away from the fire
        for i in range(3, n - 1):
            x, y = x0 + i + j, top + len(rows) - 1 + j
            if 0 <= x < N and y < N:
                im[y, x] = tone('ky_burgoo_cloth', 1.4)
    sprite(im, rows, x0, top, ENAMEL)
    if level > 0:
        P = {k: np.array(rgb(c), float) for k, c in PIECE.items()}
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'j' and (level >= 1 or abs(i - n // 2) <= 5 * level):
                    f = FOOD[art].get((i, j)) if level >= 1 else None
                    dot(im, x0 + i, top + j, P[f] if f else tone('ky_burgoo_stew', 6 if j > 2 else 5))


def steam(im, plumes, p, strong, quiet=0, soft=0.4):
    """Broad soft wisps: (column, row it rises from, how high, lean, half width at the top, phase). Each bends slowly and its
    ragged edge climbs with it; one full climb of the pattern closes the loop."""
    u = 2 * math.pi * p / BEATS
    a = np.zeros((N, N))
    for n, (x0, y0, high, lean, wide, ph) in enumerate(plumes):
        h = (y0 - YY) / high
        mid = x0 + lean * 4 * np.clip(h, 0, 1.2) ** 1.3
        mid = mid + min(2.6, 0.6 * wide) * np.clip(0.3 + h, 0, 1) * np.sin(4.0 * h - u + 2 * math.pi * ph)
        half = 0.9 + wide * (0.45 + 0.55 * np.clip(h, 0, 1))
        rag = vn(XX, YY + 24 * p / BEATS, 4.0, 30 + n, wrap=6)
        s = np.clip(1.5 * (1 - np.abs(XX - mid) / half) * (0.45 + 1.1 * rag), 0, 1) * np.clip((h + 0.06) / soft, 0, 1) * np.clip(1.15 - h, 0, 1) ** 0.7
        a = np.maximum(a, np.where((h > -0.06) & (h < 1.15), s, 0))
    if quiet:
        a = a * np.where((XX > 8) & (XX < 56), np.clip((YY - quiet + 1) / 4, 0, 1), 1)
    a = whole(a * strong, 8)[..., None]
    im[:] = im * (1 - a) + np.array(rgb('#F2E2E0'), float) * a


SPARKS = [(15, 16.0, -4), (18, -17.5, -2), (20, 18.5, -6)]    # first pose, column from the fire's middle, start row


def sparks(im, V, p):
    cx, foot = V['fire']
    q = V['flame']
    for n, (first, dx, dy) in enumerate(SPARKS):
        k = p - first
        if 0 <= k < 6:
            x, y = cx + dx * q + (0, 0, 1, 1, 1, 2)[k] * (1 if dx > 0 else -1), foot - 9 * q + dy * q - 2 * k
            dot(im, x, y, rgb('#FFD468' if k < 4 else '#F08038'), 1 if k < 5 else 0.6)


# ---- one pose

_STILL = {}


def frame_at(p, art):
    V = PLAN[art]
    if art not in _STILL:
        _STILL[art] = square(art)
    im = _STILL[art].copy()
    hearth(im, V)
    flames(im, V, p, False)
    for dx in (-11, 11):                                 # two of its short legs, down among the logs
        cx = V['rim'][0] + dx * V['flame']
        on = (np.abs(XX - cx) <= 1.2) & (YY >= V['base'] - 6 * V['flame']) & (YY <= V['fire'][1] - 1)
        lay(im, on, 'ky_burgoo_ember', 1.6)
    flare = float(ease((p - 14) / 4) * (1 - ease((p - 22) / 6)))
    d = kettle(im, V, 0.5 * round(2 * flare))
    flames(im, V, p, True)
    fx, fy, q = *V['fire'], V['flame']
    for course in (1, 0):                                # the near side of the ring, two courses
        bricks(im, fx + 2 * course, fy + (3 if art else 2) * course - (0 if art else 1), 20 * q, 3 * q, q, 5.4 - 1.2 * course)
    stew(im, V, d, p)
    steam(im, V['steam'], p, 0.56, V['quiet'])
    stir(im, V, p)
    sparks(im, V, p)
    cloth(im, V)
    # the row of bowls: it slides along by one place while the ladle is away
    # every second bowl moves on every second pose, so the row never jumps as one
    puffs = []
    for n in range(5):
        x = V['first'] + n * V['slots'] - min(2 * ((max(p - 15, 0) + n % 2) // 2), V['slots'])
        level = 1.0 if n < 2 else (0, 0.45, 0.8, 1.0)[min(max(p - 10, 0), 3)] if n == 2 else 0.0
        bowl(im, art, x, V['bowl'], level)
        if n < 2 or (n == 2 and p >= 14):
            grown = 1 if n < 2 else min(1, (p - 13) / 5)
            puffs.append((x - 1 + (n % 2), V['bowl'] + 2, (9 if art else 6) * (0.8 + 0.2 * (n % 2)) * (0.5 + 0.5 * grown), 0.5, 1.2, 0.0, grown))
    for x, y, h, lean, w, ph, grown in puffs:
        steam(im, [(x, y, h, lean, w, ph)], p, 0.6 * grown, soft=0.2)
    sprite(im, BREAD[art], *V['bread'], {k: np.array(rgb(c), float) for k, c in CRUMB.items()})
    ladle(im, V, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'supper')


if __name__ == '__main__':
    tones = sorted({float(t) for t in whole(np.interp(np.arange(4, 27), [r for r, _ in PLAN[False]['sky']], [s for _, s in PLAN[False]['sky']]), 4)})
    skies = {'dusk sky': [(i, pk.shade('ky_dusk', t)) for i, t in enumerate(tones)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 background=pk.shade('ky_dusk', 3), keep={PIECE['Y'], PIECE['G'], '#FFF0B8'})
    pk.finish(problems, code)
