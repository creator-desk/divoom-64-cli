"""jerome-hillside: Jerome, a design of the Arizona series.

The picture. The end of golden hour over the Verde Valley. An old copper town climbs a steep hillside on the right in
stepped tiers, its houses invented: the nearest is a large cream boarded one with a balcony and a tin roof, and above
it stand brick, ochre and faded green ones, each smaller and higher, on stone terraces. An ochre house on leaning
props hangs out over the valley. One pale, dusty switchback road climbs between the tiers in two bends, a low stone
wall along its outer edge and the bank in violet shade under it. On the left the ground falls away to the wide hazy
valley, a line of red cliffs and violet mountains, under a still sky that goes from deep blue to violet to a warm
rim. The low sun comes from the left: every wall has a gold left edge and a violet right side. No window bars, no
signs, no steeple, and nothing on the hill above the town.

Something alive. A small dark burro, seen against a plain pale bank, plods up the near stretch of the road, carrying
nothing: a few steps, a stop, two flicks of its ears, and on. Four windows light one at a time through dark rose and
amber to gold, stay lit, and fade slowly before the loop joins. In the art version a thin curl of smoke leans from a
chimney. The light on the far cliffs warms and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the burro in the open, three windows already lit. The
burro walks LAP columns in a loop: it passes behind the juniper at the left as a fresh one comes in at the right
edge, beyond the tin roof, so it stands in its first place as the loop ends.

The face. The town keeps below row 28 except in the side column (x 55-63), where the hillside climbs to the panel's
edge with two houses stepping up it; no chimney smokes there. The clock and the date sit on the still sky. The art
version raises the valley and stacks the whole town up the panel.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'jerome-hillside'
FRAMES, SPEED = 48, 200
META = {"title": "Jerome", "category": "creative",
        "description": "An old copper town clings to a steep Arizona hillside above the Verde Valley at the end of "
                       "golden hour, and a burro plods up the switchback road. #arizona #jerome #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # shared with the series: dusk, red sandstone, bare ground, leaves and far mountains
    'az_rock': pk.make_ramp(['#321634', '#5C2440', '#8E3640', '#BE5040', '#E07448', '#F69E62', '#FFCE92']),
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    'az_far': pk.make_ramp(['#33285E', '#4A3A7C', '#665298', '#866EAE', '#AA8CBE', '#D0ACC4', '#F0CCC4']),
    # the end of golden hour: deep blue overhead, violet, then quickly rose, apricot and pale gold
    'az_jerome_sky': pk.make_ramp(['#101C5C', '#1E2470', '#34307E', '#543C8C', '#8A5498', '#CC7C94', '#F4A888',
                                   '#FFD09A']),
    # the town's walls: brick, cream boards, faded green boards, ochre plaster; violet in shade, gold in the sun
    'az_jerome_brick': pk.make_ramp(['#2E1640', '#56204A', '#8A3246', '#B84C42', '#DC7450', '#F8A868', '#FFD898']),
    'az_jerome_cream': pk.make_ramp(['#342858', '#5C4878', '#927890', '#C8A898', '#ECCEA4', '#FCE6BC', '#FFF6DC']),
    'az_jerome_green': pk.make_ramp(['#1A2448', '#2A4058', '#3E6460', '#62886C', '#92AC7C', '#C6CC92', '#F4EAB4']),
    'az_jerome_ochre': pk.make_ramp(['#38204A', '#683650', '#9C5848', '#CC8444', '#ECAE58', '#FCD080', '#FFEBB4']),
    # tin roofs: violet-blue in shade, a pale rose sheen; and the rusted ones
    'az_jerome_tin': pk.make_ramp(['#241E4C', '#3C3868', '#5A5A88', '#8484A8', '#B4ACBE', '#E4CCC4', '#FFECCC']),
    'az_jerome_rust': pk.make_ramp(['#2C1838', '#502644', '#7C3C46', '#A45A4C', '#CC8460', '#F0B884', '#FFE0B0']),
    # rough field stone: retaining walls and the road's low wall
    'az_jerome_stone': pk.make_ramp(['#30244C', '#4C3C60', '#746072', '#A08880', '#CAAE92', '#ECD4AC', '#FFF0CE']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def col(name, step):
    return arr(ramp(name, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = math.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - math.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1, features about `scale` pixels across."""
    fx, fy = x / scale, y / scale
    x0, y0 = math.floor(fx), math.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def put(im, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = c if isinstance(c, np.ndarray) else arr(c)


def lerp(pts, x):
    return float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))


# ---- the sky

def sky_stops(art):
    s = [(0, 0.3), (5, 1.6), (8, 2.6), (11, 4.2), (14, 6.4), (17, 8.4), (63, 9.0)] if art else \
        [(0, 0.2), (10, 1.2), (20, 2.5), (24, 3.1), (26, 5.2), (28, 7.4), (30, 8.8), (63, 9.4)]
    return [(y, ramp('az_jerome_sky', v)) for y, v in s]


# ---- the layout of each version

LAY = {
    True: dict(
        hill=[(-2, 52), (6, 48.5), (12, 44), (18, 38), (24, 31), (30, 24.5), (36, 20), (42, 14), (48, 10.5), (54, 6.5),
              (59, 3.5), (66, 1)],
        mount=[(-2, 18), (4, 15.5), (9, 17), (14, 14.4), (19, 13), (23, 15), (28, 17), (34, 16), (44, 18)],
        cliff=21.5, floor=26.0),
    False: dict(
        hill=[(-2, 54), (6, 51), (12, 47), (18, 42.5), (24, 37), (30, 32), (37, 29.5), (44, 28.4), (49, 26.2),
              (52.5, 23.4), (55, 20), (58, 12), (61, 6.5), (63, 3.5), (66, 0)],
        mount=[(-2, 29.4), (4, 28.6), (10, 30), (15, 29), (20, 28.4), (25, 30), (31, 31), (44, 31)],
        cliff=33.0, floor=36.6),
}


# ---- the valley, far below

def valley(im, warm, art):
    """Violet mountains, a line of red cliffs before them, and the wide hazy floor of the valley."""
    L = LAY[art]
    for x in range(N):
        t = lerp(L['mount'], x) + 0.8 * (vn(x, 3, 2.4, 41) - 0.5)
        for y in range(int(round(t)), N):
            d = y - t
            rise = lerp(L['mount'], x - 0.6 * d - 1.5) - lerp(L['mount'], x - 0.6 * d + 1.5)
            put(im, x, y, col('az_far', min(7.0, 3.0 + 1.3 * max(-1, min(1, rise)) + 0.25 * d
                                            + 1.2 * (vn(x + d, y, 2.6, 42) - 0.5))))
        # the cliffs: flat-topped blocks of unlike width and height over a sloping skirt of fallen rock
        left, rim, wide = next((c for c in CLIFFS if c[0] <= x < c[0] + c[2]), (x, 9, 1))
        rim = L['cliff'] + rim
        foot = L['floor'] + 0.8 * (vn(x, 8, 4.0, 45) - 0.5)
        skirt = foot - 1.6 - 1.3 * vn(x, 2, 3.0, 48)
        for y in range(int(round(rim)), int(round(foot)) + 1):
            e = (x - left) / max(1, wide - 1)
            s = 6.6 - 2.6 * e + 1.1 * (vn(x, 1, 1.7, 49) - 0.5) - (0.8 if (y - int(rim)) == 2 else 0)
            if y == int(round(rim)):
                s += 1.2
            if y > skirt:
                s = 4.0 + 0.8 * (vn(x + y, y, 2.5, 50) - 0.5)
            c = col('az_rock', s + 1.9 * warm)
            put(im, x, y, c + (arr('#B080B0') - c) * (0.30 - 0.16 * warm))
        # the floor: long level swells in haze, clearer and darker as they come nearer, with thin lines of far trees
        for y in range(int(round(foot)) + 1, N):
            v = (y - foot) / (54 - foot)
            g = vn(x / 4.0, y * 1.1, 2.2, 46)
            c = col('az_sand', 3.5 - 2.4 * v + 1.8 * (g - 0.5))
            t = vn(x / 3.2 + 0.4 * y, y * 1.3, 1.9, 47)
            if t > 0.62:
                c = col('az_scrub', 4.2 - 2.2 * v)
            hz = max(0.10, 0.60 - 0.62 * v)
            put(im, x, y, c + (arr('#9670A8') - c) * hz)


# the far cliffs: (left column, rows from the line of their rims, width)
CLIFFS = [(-3, 0.0, 7), (4, 1.6, 3), (7, -1.2, 6), (13, 0.6, 4), (17, 2.4, 2), (19, -0.4, 8), (27, 1.4, 4),
          (31, 0.2, 9), (40, 1.0, 30)]


# ---- the hillside and the road

def hill_top(art, x):
    return lerp(LAY[art]['hill'], x) + 1.2 * (vn(x, 5, 3.0, 51) - 0.5)


def hill(im, art):
    """Steep dry ground, rust and tan, with low rounded scrub; warm where it turns to the sun, violet in its folds."""
    for x in range(N):
        t = hill_top(art, x)
        for y in range(max(0, int(round(t))), N):
            d = y - t
            g = vn(x + 0.7 * y, y * 0.6, 5.0, 52)
            s = 4.2 + 3.0 * (g - 0.5) - 0.02 * d + (1.6 if d < 1 else 0)
            c = col('az_rock', s) * 0.55 + col('az_sand', s - 0.6) * 0.45
            b = vn(x, y * 1.4, 2.7, 53) if art or x < 55 or y > 27 else 0      # bare above the face's side column
            if b > (0.63 if y < ROAD[art]['near'][1][1] - 13 or x < 16 else 2):
                c = col('az_scrub', 2.6 + 6 * (b - 0.63) + (1.4 if vn(x - 1, (y - 1) * 1.4, 2.7, 53) < b - 0.06 else 0))
            put(im, x, y, c)


# each stretch: centre-line points (x, row, half-thickness in rows), from its lower end to its upper
ROAD = {
    True: dict(
        near=[(70, 60.4, 3.0), (48, 58.8, 2.9), (28, 57.2, 2.7), (14, 54.8, 2.0), (6.5, 51.8, 1.7), (4, 48.8, 1.5)],
        mid=[(4, 48.8, 1.5), (7, 46.0, 1.4), (20, 43.2, 1.5), (32, 40.2, 1.3), (38, 38.2, 1.2), (40, 36.6, 1.1)],
        up=[(40, 36.6, 1.1), (38, 35.0, 1.0), (31, 33.4, 0.9), (24, 31.8, 0.8)]),
    False: dict(
        near=[(70, 60.8, 3.0), (48, 59.4, 2.9), (28, 58.0, 2.7), (14, 55.8, 2.0), (6.5, 53.6, 1.7), (4, 51.0, 1.5)],
        mid=[(4, 51.0, 1.5), (7, 48.2, 1.4), (20, 46.2, 1.4), (32, 43.8, 1.2), (38, 42.2, 1.1), (40, 40.8, 1.0)],
        up=[(40, 40.8, 1.0), (38, 39.4, 0.9), (31, 38.0, 0.8), (25, 36.6, 0.8)]),
}


def road_cells(art, name):
    """The pixels of one stretch, as a set."""
    out = set()
    pts = ROAD[art][name]
    for (x0, y0, r0), (x1, y1, r1) in zip(pts, pts[1:]):
        n = int(math.hypot(x1 - x0, y1 - y0) * 4) + 1
        for i in range(n + 1):
            u = i / n
            cx, cy, r = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r0 + (r1 - r0) * u
            rx = r * 1.7
            for y in range(int(cy - r - 1), int(cy + r + 2)):
                for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                    if 0 <= x < N and 0 <= y < N and ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / r) ** 2 <= 1:
                        out.add((x, y))
    return out


def road(im, art, name, wall, bank):
    """One stretch: pale dust with two faint wheel ruts, a low stone wall along its outer, downhill edge, and under that
    the rough bank, in shade."""
    cells = road_cells(art, name)
    for (x, y) in cells:
        up = next((j for j in range(1, 9) if (x, y - j) not in cells), 9)
        dn = next((j for j in range(1, 9) if (x, y + j) not in cells), 9)
        s = 5.9 + 1.1 * (vn(x / 2.0, y, 2.2, 61) - 0.5)
        if up == 1 or name == 'near' and up == 2:
            s -= 2.2 if up == 1 else 0.8                                   # the shade under the bank above
        if name == 'near' and up in (3, 5) and vn(x, up, 4.0, 62) > 0.35:
            s -= 0.9
        if dn == 2 and name != 'up':
            s -= 1.6                                    # the wall's own shade on the dust
        put(im, x, y, col('az_sand', s))
        if dn == 1 or (x - 1, y) not in cells and x < 14 and name != 'up':
            put(im, x, y, col('az_jerome_stone', 8.6 if (x * 5 + 3) % 7 else 6.4))      # the wall's top
        if dn == 1:
            for j in range(1, wall + bank + 1):
                if (x, y + j) in cells or y + j >= N:
                    continue
                if j <= wall:
                    s = 5.0 - 1.5 * ((x + 2 * j) % 4 == 0)
                    put(im, x, y + j, col('az_jerome_stone', s))
                else:
                    c = col('az_jerome_stone', 2.5 + 2.0 * (vn(x / 1.6, y + j, 1.7, 63) - 0.5))
                    im[y + j, x] += (c - im[y + j, x]) * (1 - 0.5 * (j - wall - 1) / max(1, bank))


def near_bank(im, art):
    """The cut bank behind the near stretch: plain pale earth, warm rose going to ochre, from the shade of the walls
    above it down to the road. It is the calm light ground the burro is seen against."""
    mid = road_cells(art, 'mid')
    for x in range(20, N):
        under = [y for (q, y) in mid if q == x]
        top = max(under) + (4 if art else 3) if under else 0
        if x >= NEAR_HOUSE[art][0]:
            top = NEAR_HOUSE[art][1] + (1 if x < 61 else -1)
        elif not under:
            top = NEAR_HOUSE[art][1] - 5
        for y in range(top, N):
            d = y - top
            c = col('az_sand', 6.1 + 0.6 * (vn(x / 2.2, y, 4.0, 64) - 0.5) - (2.6 if d == 0 else 0.9 if d == 1 else 0))
            put(im, x, y, c + (arr('#E08C80') - c) * 0.5)


# ---- the houses

NEAR_HOUSE = {True: (43, 45), False: (43, 47)}         # the nearest house's left column and lowest row

WALL = {'brick': 'az_jerome_brick', 'cream': 'az_jerome_cream', 'green': 'az_jerome_green',
        'ochre': 'az_jerome_ochre'}
ROOF = {'tin': 'az_jerome_tin', 'rust': 'az_jerome_rust'}
PANE, PANE_SKY = arr('#2C2350'), arr('#5E5088')
LIT = [arr('#2C2350'), arr('#6A2C50'), arr('#B85A40'), arr('#F2A040'), arr('#FFD468')]


def lit_colour(u):
    """A window warming: blue-violet, dark rose, amber, gold."""
    u = max(0.0, min(1.0, u)) * (len(LIT) - 1)
    i = min(len(LIT) - 2, int(u))
    return LIT[i] + (LIT[i + 1] - LIT[i]) * (u - i)


def house(im, lights, x, foot, w, h, side=2, wall='brick', roof='tin', rh=3, kind='hip', wins=(), balcony=None,
          stilts=0, dim=0.0, stone=0, terrace=0):
    """One old building: a front turned half to the low sun with a gold left edge, its far side in violet shade, and a
    tin roof.

    x, foot: the front's left column and lowest row; w, h: its size; side: columns of its shaded side; kind: 'hip',
    'gable' (its peak to the front), 'front' (a false front with a cornice),
    'flat' (a plain parapet) or 'shed' (one slope of tin, high at the right). wins: (dx, dy, w, h, state)
    from the front's top left: None a dark pane, 'on' always lit, 'door', 'shutter', or the number of one that lights.
    balcony: (dx, dy, w) a level rail and deck with the wall in shade behind it.
    stilts: rows of leaning props under it; stone: rows of field stone at its foot; terrace: rows of stone wall under
    it; dim: how far up the slope's haze it sits."""
    W, R = WALL[wall], ROOF[roof]
    top = foot - h + 1
    boards = wall in ('cream', 'green')

    def front(i, j):
        s = 6.6 - 1.5 * i / w - 0.9 * j / h - dim
        if i == 0:
            s += 1.7
        if j == 0 and kind != 'front':
            s -= 2.4
        if boards and j % 2:
            s -= 0.5
        if wall == 'brick':
            s += 0.9 * (_hash(x + i, top + j, 71) - 0.5)
        return s

    for i in range(side):                               # the shaded side, stepping back up the slope
        up = (i + 1) // 2
        for y in range(top - up + (0 if kind == 'front' else 1), foot - up + 1):
            put(im, x + w + i, y, col(W, 2.5 - 0.25 * i - 0.4 * dim + (0.35 if (y % 2 and boards) else 0)))
    for j in range(h):
        for i in range(w):
            if j >= h - stone:
                put(im, x + i, top + j, col('az_jerome_stone', 5.2 - 1.4 * i / w - 1.4 * ((i + 2 * j) % 4 == 0) - dim))
            else:
                put(im, x + i, top + j, col(W, front(i, j)))
    if kind == 'hip':
        for j in range(rh):
            y = top - 1 - j
            a, b = x - 1 + j, x + w + side - 1 - max(0, j - 1)
            for q in range(a, b + 1):
                s = 6.4 - dim - (0.9 if (q - x) % 3 == 0 else 0)
                if j == 0:
                    s = 4.6 - dim
                if q >= x + w - (j + 1) // 2:
                    s = 2.9 - 0.3 * dim
                if j == rh - 1:
                    s += 1.6
                if q == a:
                    s = 8.8 - dim
                put(im, q, y, col(R, s))
    elif kind == 'gable':
        mid = (w - 1) / 2
        for i in range(-1, w + 1):
            e = int(round(rh * (1 - abs(i - mid) / (mid + 1.2))))
            for j in range(e):
                put(im, x + i, top - 1 - j, col(W, front(max(0, i), 0.2) - (0.6 if i > mid else 0)))
            put(im, x + i, top - 1 - e, col(R, 8.6 - dim if i <= mid else 5.4 - dim))
        for i in range(side):
            for j in range(rh):
                put(im, x + w + i, top - 1 - j, col(R, 3.0 + 0.5 * (j == rh - 1) - dim * 0.3))
    elif kind == 'front':
        for i in range(-1, w + 1):
            put(im, x + i, top - 1, col(W, 8.8 - dim - 1.6 * i / w))
            if 0 <= i < w:
                put(im, x + i, top, col(W, 3.4 - dim * 0.5))
        for i in range(2, w - 2):
            put(im, x + i, top - 2, col(W, 7.6 - dim - 1.4 * i / w))
    elif kind == 'flat':
        for i in range(w + side):
            put(im, x + i, top - 1, col(W, 9.0 - dim - 2.0 * i / w))
            put(im, x + i, top, col(W, 4.4 - dim))
    elif kind == 'shed':
        for i in range(-1, w + side):
            up = int(round(rh * max(0, i) / (w + side - 1)))
            for j in range(up):
                put(im, x + i, top - 1 - j, col(W, (4.8 if i < w else 2.6) - dim))
            put(im, x + i, top - 1 - up, col(R, 8.8 - 0.25 * max(0, i) - dim))
    for j in range(1, terrace + 1):                     # the stone wall that holds its tier up
        for i in range(-1, w + side):
            put(im, x + i, foot + j, col('az_jerome_stone', (6.2 if j == 1 else 3.4) - 2.0 * (i + 1) / (w + side)
                                         - 0.9 * ((i + 2 * j) % 4 == 0) - dim))
    if balcony:
        bx, by, bw = balcony
        for i in range(bw):
            q = x + bx + i
            for j in range(-2, 0):
                if 0 <= bx + i < w:
                    im[top + by + j, q] = im[top + by + j, q] * 0.86 + arr('#3A2050') * 0.14
            put(im, q, top + by, col('az_jerome_cream', 8.4 - 1.8 * i / bw - dim))          # rail
            put(im, q, top + by + 1, col(W, 2.6))                                           # the gap behind it
            put(im, q, top + by + 2, col('az_jerome_cream', 5.2 - 1.0 * i / bw - dim))      # deck
            if 0 <= bx + i < w:
                put(im, q, top + by + 3, col(W, 2.8))                                       # its shadow
    for dx, dy, ww, wh, state in wins:
        for j in range(wh):
            for i in range(ww):
                q = (x + dx + i, top + dy + j)
                if not (0 <= q[0] < N and 0 <= q[1] < N):
                    continue
                if state == 'door':
                    put(im, *q, col(W, 1.4 if i else 1.9))
                elif state == 'shutter':
                    put(im, *q, col('az_jerome_green', 5.6 - 0.5 * j))
                elif state == 'on':
                    put(im, *q, lit_colour(1.0 if j < wh - 1 or wh < 3 else 0.86))
                else:
                    put(im, *q, PANE_SKY if j == 0 and wh > 1 else PANE)
                    if state:
                        lights[q] = (state, 1.0 if j < wh - 1 or wh < 3 else 0.86)
    for i in range(stilts and w + 1):                   # shade, then plain props leaning back into the slope
        for j in range(1, stilts + 1):
            put(im, x + i, foot + j, arr('#33204E'))
    if stilts:
        for i in (0, 4, w - 3):
            for j in range(1, stilts + 1):
                put(im, x + i + j // 4, foot + j, col('az_jerome_rust', 7.6 - 0.2 * i))


def chimney(im, x, y, h):
    for j in range(h):
        put(im, x, y - j, col('az_jerome_brick', 6.6 if j < h - 1 else 8.4))
        put(im, x + 1, y - j, col('az_jerome_brick', 3.0 if j < h - 1 else 5.6))


# a shrub on the bare slope between the face's two top houses: (column, row, step)
SHRUB = [(61, 17, 6.4), (62, 17, 4.6), (60, 18, 5.6), (61, 18, 4.4), (62, 18, 3.4), (63, 18, 2.4), (61, 19, 2.6),
         (62, 19, 2.0)]


def town(im, art):
    """Draw the tiers, from the top of the town to the bottom, with the road's stretches between them. Returns the
    panes that light, {(x, y): (which, strength)}."""
    L = {}
    if art:
        house(im, L, 56, 10, 6, 5, 2, 'brick', 'tin', 2, 'hip', [(1, 1, 2, 2, None)], dim=0.9, terrace=2)
        house(im, L, 47, 15, 6, 5, 2, 'green', 'rust', 3, 'gable', [(1, 0, 2, 2, 3)], dim=0.7, terrace=2)
        chimney(im, 40, 14, 3)
        house(im, L, 38, 23, 9, 7, 2, 'cream', 'rust', 2, 'hip', [(1, 1, 3, 2, None), (6, 2, 1, 2, None)], dim=0.6)
        house(im, L, 51, 22, 10, 8, 3, 'ochre', 'tin', 3, 'front', [(1, 1, 3, 2, 'on'), (7, 1, 1, 3, None)], dim=0.5)
        house(im, L, 30, 32, 9, 9, 3, 'green', 'tin', 3, 'gable', [(1, 3, 3, 3, 1),
                                                                  (6, 4, 2, 5, 'door')], dim=0.2)
        house(im, L, 44, 32, 13, 11, 4, 'brick', 'tin', 3, 'front', [(2, 2, 1, 3, None), (4, 2, 1, 3, None),
                                                                   (8, 2, 3, 3, 'on')], dim=0.1)
        road(im, art, 'up', 1, 3)
        house(im, L, 14, 37, 11, 10, 2, 'ochre', 'rust', 3, 'hip',
              [(3, 1, 4, 4, 2), (2, 1, 1, 4, 'shutter'), (7, 1, 1, 4, 'shutter')],
              balcony=(-1, 6, 13), stilts=7)
        road(im, art, 'mid', 1, 3)
        near_bank(im, art)
        house(im, L, *NEAR_HOUSE[art], 18, 15, 3, 'cream', 'tin', 4, 'hip',
              [(2, 1, 1, 3, None), (4, 1, 1, 3, None), (8, 1, 3, 3, 4), (14, 1, 2, 3, None),
               (3, 9, 5, 3, 'on'), (12, 9, 3, 6, 'door')], balcony=(-1, 5, 20), stone=1, dim=0.9)
        road(im, art, 'near', 2, 4)
    else:
        house(im, L, 60, 13, 5, 5, 0, 'cream', 'tin', 1, 'flat', [(1, 1, 2, 2, None)], dim=0.9)
        house(im, L, 55, 26, 5, 6, 1, 'ochre', 'tin', 2, 'shed', [(1, 1, 2, 2, 3)], dim=0.4)
        for x, y, v in SHRUB:
            put(im, x, y, col('az_scrub', v))
        house(im, L, 31, 38, 8, 7, 2, 'green', 'tin', 2, 'hip', [(1, 1, 3, 2, 1), (5, 2, 2, 5, 'door')], dim=0.2)
        house(im, L, 43, 36, 12, 9, 3, 'brick', 'tin', 2, 'front', [(2, 1, 1, 3, None), (4, 1, 1, 3, None),
                                                                   (7, 1, 3, 3, 'on')], dim=0.1)
        road(im, art, 'up', 1, 2)
        house(im, L, 14, 41, 11, 8, 2, 'ochre', 'rust', 3, 'hip',
              [(3, 0, 4, 3, 2), (2, 0, 1, 3, 'shutter'), (7, 0, 1, 3, 'shutter')],
              balcony=(-1, 4, 13), stilts=6)
        road(im, art, 'mid', 1, 1)
        near_bank(im, art)
        house(im, L, *NEAR_HOUSE[art], 18, 13, 3, 'cream', 'tin', 3, 'hip',
              [(2, 1, 1, 3, None), (4, 1, 1, 3, None), (8, 1, 3, 3, 4), (14, 1, 2, 3, None),
               (3, 9, 5, 2, 'on'), (12, 9, 3, 4, 'door')], balcony=(-1, 5, 20), stone=0, dim=0.3)
        road(im, art, 'near', 2, 4)
    return L


# ---- the foreground: what the burro passes behind

def foreground(im, art):
    """A juniper on the road's outer edge and, at the other end, the tin roof of a house below the road. Returns the
    mask of both."""
    m = np.zeros((N, N), bool)
    dy = 0 if art else 1
    for cx, cy, r in [(19.6, 47.2, 4.0), (16.6, 50.6, 4.0), (22.4, 50.6, 4.4), (19.6, 54.0, 5.4), (15.4, 57.0, 4.0),
                      (24.4, 56.4, 3.6), (20.4, 60.6, 5.2), (14.6, 62.6, 3.4), (25.6, 62.2, 3.4)]:
        cy += dy
        for y in range(N):
            for x in range(N):
                d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy) * 1.1) + 1.1 * (vn(x, y, 1.6, 81) - 0.5)
                if d < r:
                    u = ((x + 0.5 - cx) + (y + 0.5 - cy)) / r
                    put(im, x, y, col('az_scrub', max(0.9, 3.6 - 2.7 * u + 1.6 * (vn(x, y, 1.5, 82) - 0.5))))
                    m[y, x] = True
    for j in range(0, 8):                              # the roof: a ridge and a slope of tin sheets
        y = 58 + dy + j
        for x in range(53 - j, N):
            if y < N:
                s = 8.4 if j == 0 else 8.0 if x == 53 - j else 5.4 - 0.12 * j - (1.1 if (x + j) % 4 == 0 else 0)
                put(im, x, y, col('az_jerome_rust', s))
                m[y, x] = True
    return m


# ---- the burro

BODY = ['....E.e......',
        '....E.e......',
        '....Ehe......',
        '..hhrkh......',
        '.hhhhhntt....',
        'mmhh.nntttt..',
        'mmh..bbbbbbb.',
        '.....bbbbbbdu',
        '.....bwwwbbdu']
BURRO = {
    'stand': BODY + ['.....l.l..l.u', '.....l.l..l.l', '.....l.l..l.l'],
    'walk1': BODY + ['.....l.l..l.u', '....l..l.l..l', '....l.l..l..l'],
    'walk2': BODY + ['.....l.l..l.u', '.....ll...ll.', '......l...l..'],
    'flick': ['......e......', '..EE..e......'] + BODY[2:] + ['.....l.l..l.u', '.....l.l..l.l', '.....l.l..l.l'],
}
# a dark chocolate-grey coat, its back a little lighter, with a pale muzzle (m), eye ring (r) and belly (w)
COAT = {'E': '#75615F', 'e': '#54444C', 'h': '#69575A', 'r': '#D8C0A8', 'k': '#140E20', 'n': '#5A4A50', 't': '#75625F',
        'b': '#5E4E53', 'd': '#4C3E48', 'u': '#4C3E48', 'm': '#F4E4CE', 'w': '#E0CCB4', 'l': '#463844'}
# its left column at frame 0; how far it walks in a loop, from the panel's right edge to behind the juniper; its step
START, LAP, STEP = 34, 54, 3
WALKS = [(3, 2), (10, 16)]             # (first pose, poses) of each walk: between them it stops and flicks its ears


def burro_at(p):
    d, walking = 0, False
    for a, n in WALKS:
        d += STEP * min(n, max(0, p - a + 1))
        walking = walking or 0 <= p - a < n
    return d, walking


def feet_row(art, x):
    return int(round(lerp(sorted((q[0], q[1]) for q in ROAD[art]['near'][:4]), x) + 0.6))


def burro(im, art, p):
    """The burro at pose p: a fixed sprite moved by whole pixels along the road's near stretch."""
    d, walking = burro_at(p)
    x = (START - d - 13) % LAP + 13
    pose = ('walk1', 'walk2')[p % 2] if walking else ('flick' if p in (6, 8, 28) else 'stand')
    feet = feet_row(art, x + 5)
    rows = BURRO[pose]
    for i in range(2, 12):                              # its shadow on the dust
        q = x + i + 2
        if 0 <= q < N:
            im[feet + 1, q] += (col('az_sand', 3.0) - im[feet + 1, q]) * 0.6
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in COAT:
                deep = 0.88 if art and ch not in 'mrw' else 1.0        # the art version's ground is dimmer
                put(im, x + i, feet - len(rows) + 1 + j, arr(COAT[ch]) * deep)


# ---- slow light and smoke

# the pose each of the four windows starts to light at
ONS = {1: 4, 2: 9, 3: 14, 4: 18}


def lamp(which, p):
    """How bright window `which` is at pose p: up over four poses, held, and down slowly before the loop joins."""
    a = ONS[which]
    return smoothstep((p - a + 1) / 4.0) * (1 - smoothstep((p - 24) / 7.0))


def warmth(p):
    """The light on the far cliffs: it warms and eases, once a loop."""
    return 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)


# the curl of smoke: its chimney's column and the row above its top, how many rows it climbs, its drift a row
SMOKE = (41.0, 11, 11, -0.35)


def smoke(im, p):
    """One thin unbroken curl from a chimney, widening and fading as it climbs; its bends travel slowly up it."""
    x0, y0, rows, drift = SMOKE
    for j in range(rows):
        u = j / rows
        cx = x0 + drift * j + (0.2 + 1.3 * u) * math.sin(2 * math.pi * (j / 9.0 - 2 * p / BEATS))
        half = 0.7 + 0.7 * u
        for x in range(int(cx - 4), int(cx + 5)):
            a = min(1.0, max(0.0, half + 0.5 - abs(x + 0.5 - cx))) * 0.62 * (1 - u) ** 0.7
            if a > 0.03 and 0 <= x < N and y0 - j >= 0:
                im[y0 - j, x] += (arr('#D8B8CC') - im[y0 - j, x]) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        ims = []
        for warm in (0.0, 1.0):
            im = sky.copy()
            valley(im, warm, art)
            hill(im, art)
            lights = town(im, art)
            m = foreground(im, art)
            if art:
                im *= 0.915                             # less sky, more lit walls: hold it to its neighbours' level
            ims.append(im)
        _STILL[art] = (ims[0], ims[1], lights, m)
    return _STILL[art]


def frame_at(p, art):
    a, b, lights, m = still(art)
    im = a + (b - a) * warmth(p)
    for (x, y), (which, s) in lights.items():
        u = lamp(which, p)
        if u > 0 and not m[y, x]:
            im[y, x] = lit_colour(u * s)
    if art:
        smoke(im, p)
    before = im.copy()
    burro(im, art, p)
    im[m] = before[m]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'jerome')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
