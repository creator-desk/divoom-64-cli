"""ile-dorleans: Île d'Orléans, a design of the Québec series.

The picture. Dusk in deep winter on Île d'Orléans, in the St. Lawrence below Québec. Two old farmhouses stand in deep
snow in the middle distance: whitewashed fieldstone walls, steep roofs that flare out at the eaves (bell-cast), red on
the near house and blue-grey on the far one, both under thick rounded snow, big stone chimneys at the gable ends, a
single dormer centred on the near roof and one warm window lit on each front wall. Between them, further back, a barn
of weathered wood with a long snowy roof stands by a windbreak of dark spruce and a pair of bare maples. The snow
fields run down past them to the frozen river, which lies pink and gold under the sky, with the far shore's low violet
hills beyond and a few lights in its villages. The sky runs from deep blue overhead through violet and rose to gold.
The fields are blue in their hollows and pink-cream on the crests the last light reaches; a split-rail fence runs up
the field toward the river from the near corner, and a smaller line of old posts runs down beside the near house.

Something alive. A snowy owl, about 7 px tall, on the nearest fence post, seen from the side: white with a few dark
bars, a round head with no ear tufts. Three snow buntings in the field.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds. Frame 0: the farm at rest, smoke rising straight up from both chimneys, the owl looking
ahead across the field. The buntings lift from the snow, wheel over the field and settle again. The owl turns its head
slowly across the field and back over its shoulder, ruffles its feathers, and turns back to look ahead. A lamp is lit
behind the near house's dormer and its window warms, holds and dims again before the loop's end. All the while the
smoke curls slowly upward, swelling and thinning, and a few flakes drift down.

How it is drawn. Every shape is a polygon filled with its coverage (4x4 samples a pixel), so roofs, rakes and the
eaves' flare are smooth. Every material is a ramp from the blue of the dusk shade to its lit colour: the series'
qc_dusk, qc_snow, qc_window, qc_lamp and qc_river (from dufferin_slide.py), and this picture's qc_orleans_* ramps for
whitewash, the red and blue-grey roofs, fieldstone, barn wood, spruce, the far hills, the owl and the fence. The owl
and the buntings are fixed hand-drawn sprites, never rotated.

The face. The clock and the date sit on the still deep-blue sky in the series' cream and peach. The roofs stay below
row 28 between the side columns; the two smoking chimneys stand in the side columns, the near house's at the left edge
and the far house's at the right, and their smoke rises only there. Everything else that moves is below row 28. The
art version lifts the farm four rows, lets both maples and the windbreak rise into the sky, lights a few clouds and
lets the snow fall everywhere.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'ile-dorleans'
FRAMES, SPEED = 48, 200
META = {"title": "Île d'Orléans", "category": "nature",
        "description": "Old stone farmhouses in deep snow at dusk on Île d'Orléans, smoke rising from their chimneys, "
                       "the frozen river beyond and a snowy owl on a fence post. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
})

# ---- this picture's materials

pk.register_ramps({
    # whitewashed fieldstone in the dusk: a little darker and greyer than snow, so walls stand off the drifts
    'qc_orleans_wash': pk.make_ramp(['#262862', '#43437E', '#6A6296', '#9A86B0', '#C6A8C4', '#E8CCD2']),
    # the near house's red roof, under its snow
    'qc_orleans_roof': pk.make_ramp(['#240E2E', '#461634', '#72203A', '#9E323C', '#C8524A', '#EC8668']),
    # the far house's blue-grey roof
    'qc_orleans_slate': pk.make_ramp(['#121838', '#222C52', '#36426C', '#52608A', '#7A88AC', '#AAB6CE']),
    # chimney fieldstone
    'qc_orleans_stone': pk.make_ramp(['#1A1638', '#302A52', '#4E4268', '#6E5C7E', '#927890', '#BC9CA4']),
    # the barn's weathered boards
    'qc_orleans_barn': pk.make_ramp(['#160F24', '#281A30', '#40283A', '#5C3A44', '#7C5450', '#A27A68']),
    # spruce in the dusk
    'qc_orleans_spruce': pk.make_ramp(['#08101E', '#0E1C2C', '#16303A', '#204446', '#325C58', '#5A8678']),
    # bare maple twigs against the sky
    'qc_orleans_maple': pk.make_ramp(['#1A1232', '#2A1E44', '#3E2C56', '#584068', '#76587A']),
    # the far shore's low hills
    'qc_orleans_hill': pk.make_ramp(['#1C1C58', '#2C2C6C', '#443E80', '#604E92', '#82649E', '#A880AA']),
    # the snowy owl: lilac shade to warm white, and its dark bars
    'qc_orleans_owl': pk.make_ramp(['#4A3E6A', '#7A6E96', '#ACA2C4', '#D8CEE2', '#F6EEF0', '#FFFCF4']),
    # fence rails and posts: old grey wood
    'qc_orleans_post': pk.make_ramp(['#140E26', '#241A36', '#3A2C46', '#564256', '#76606C', '#9C8488']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- polygons with smooth edges

SS = 4
_G = (np.arange(N * SS) + 0.5) / SS


def cover(pts):
    """How much of each pixel the polygon pts [(x, y)] covers (pixel (x, y) spans x..x+1, y..y+1), as an N x N array."""
    px, py = np.meshgrid(_G, _G)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside.reshape(N, SS, N, SS).mean(axis=(1, 3))


def paint(im, cov, colour):
    """Lay colour (a colour, or colour(x, y)) where cov > 0, by coverage."""
    ys, xs = np.nonzero(cov > 0.02)
    for y, x in zip(ys, xs):
        put(im, x, y, colour(x, y) if callable(colour) else colour, cov[y, x])


def band(pts_top, pts_bottom):
    """A polygon between two polylines that run the same way."""
    return list(pts_top) + list(reversed(pts_bottom))


def curve(f, x0, x1, step=0.5):
    out = []
    x = x0
    while x < x1:
        out.append((x, f(x)))
        x += step
    out.append((x1, f(x1)))
    return out


# ---- layout: the face keeps the clock's space; the art version lifts the farm four rows

def layout(art):
    o = -4 if art else 0
    return {'art': art, 'o': o, 'hz': 30 + o}


# ---- sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (7, d[1]), (13, d[2]), (18, d[3]), (21, d[4]), (23, d[5]), (24, d[7]), (25, d[9]),
                (27, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (26, d[4]), (27, d[5]), (28, d[7]), (29, d[9]),
            (31, d[10]), (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, L):
    for y in range(N):
        im[y, :] = arr(sky_colour(L['art'], y))
    if not L['art']:
        return
    for cx, cy, w in ((33, 12, 11), (16, 16, 7), (50, 8, 6)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.6) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    put(im, x, y, ramp('qc_dusk', 6.6 if y >= cy else 4.4), 0.7)
    for x, y in ((27, 3), (45, 5), (11, 8), (58, 2), (38, 7), (21, 4)):
        put(im, x, y, '#8C90D8', 0.6)


# ---- the far shore and the frozen river

def far_top(x, L):
    """The far shore's skyline: low hills, and a higher mountain at the left edge (in the side column on the face)."""
    hz = L['hz']
    low = hz - 0.6 - 1.4 * vnoise(x, 0, 9, 31) - 0.6 * vnoise(x, 5, 3, 32)
    mount = hz - 1.0 - 8.5 * smoothstep((11.5 - x) / 11.5) ** 0.8 - 0.6 * vnoise(x, 2, 2, 34)
    return min(low, mount)


def far_shore(im, L):
    hz = L['hz']
    pts = curve(lambda x: far_top(x, L), 0, 64) + [(64, hz + 0.5), (0, hz + 0.5)]
    paint(im, cover(pts), lambda x, y: ramp('qc_orleans_hill', 3.6 - 1.6 * (y - far_top(x, L)) / 4.0 +
                                                  0.5 * (vnoise(x, y, 3, 33) - 0.5)))
    for x in range(N):                                    # the last light along the skyline
        y = far_top(x, L)
        put(im, x, int(y + 0.5), ramp('qc_orleans_hill', 5.2), 0.45)
    for x in (13, 27, 46, 60):                            # a few lights in the far villages, never in pairs
        put(im, x, hz, ramp('qc_lamp', 6.0), 0.7)


def river(im, L):
    """The frozen St. Lawrence: gold under the far shore, rose, then violet toward the island; pale pressure ridges."""
    hz = L['hz']
    for y in range(hz + 1, hz + 8):
        for x in range(N):
            t = (y - hz - 1) / 5.0
            s = 9.0 - 6.0 * t + 0.6 * (vnoise(x * 0.4, y * 3, 3, 35) - 0.5)
            put(im, x, y, ramp('qc_river', s))
    for x0, y, w in ((15, 2, 6), (30, 3, 9), (44, 2, 5), (52, 4, 8), (21, 4, 4)):
        for x in range(x0, x0 + w):
            put(im, x, hz + y, ramp('qc_snow', 9.4), 0.5 * (1 - abs(x - x0 - w / 2) / w))


# ---- the fields

def field_top(x, L):
    return L['hz'] + 5.6 + 0.8 * vnoise(x, 1, 6, 40)


def hollow(x, y, L):
    """0..1: the shadowed hollow the owl's fence crosses, a long blue fold from the barn's foot to the right corner."""
    o = L['o']
    ax, ay, bx, by = 30.0, 41.0 + o, 72.0, 62.0
    dx, dy = bx - ax, by - ay
    u = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
    d = math.hypot(x - ax - u * dx, y - ay - u * dy)
    w = 2.5 + 9.0 * u
    return smoothstep((w - d) / (0.8 * w)) * smoothstep(u * 4)


def field(im, L):
    """Snow from the river bank to the panel's foot: long folds, pink-cream where the last light reaches the crests and
    blue in the hollows, a deep blue fold behind the owl."""
    for x in range(N):
        top = field_top(x, L)
        for y in range(int(top), N):
            d = (y - top) / (N - top)
            fold = math.sin(x * 0.09 + y * 0.5 - 2.4 * vnoise(x, y, 14, 41))
            s = 7.0 + 1.9 * fold - 1.2 * d + 0.5 * (vnoise(x, y, 5, 42) - 0.5)
            s -= 4.2 * hollow(x + 0.5, y + 0.5, L)
            s -= 1.0 * smoothstep((y - 58) / 6)
            put(im, x, y, ramp('qc_snow', s), min(1.0, y + 1 - top))
        put(im, x, int(top), ramp('qc_snow', 9.2), 0.6)        # the bank's lit lip over the river


# ---- trees

def woods(im, L, xa, xb, foot, heights, seed, art):
    """A windbreak of dark spruce along the island's edge: narrow trees close together, each widening only from its
    tip down, so the snowy roofs stand out against them. Taller in the art version."""
    rnd = random.Random(seed)
    o = L['o']
    x = xa + rnd.uniform(0, 1.5)
    trees = []
    while x < xb:
        h = rnd.uniform(*heights) + (4 if art else 0)
        trees.append((x, foot + o + rnd.uniform(-0.6, 0.6), h, rnd.randint(0, 999)))
        x += rnd.uniform(1.3, 2.0)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        top = f - h
        if not art and 10 <= x <= 54:
            top = max(top, 28.6)                 # below the clock's space on the face
        spruce(im, x, f, f - top, 1.8 + 0.16 * h, sd, tone=rnd.uniform(-0.3, 0.3))
    for x in range(int(xa), min(N, int(xb) + 1)):       # the trees' feet merge into one dark mass
        for y in range(int(foot + o - 3), int(foot + o) + 1):
            put(im, x, y, ramp('qc_orleans_spruce', 1.4 + 0.6 * noise(x, y, seed)), 0.9)


def spruce(im, cx, foot, height, width, seed, tone=0.0):
    """A narrow far spruce: widening only from the tip down, ragged, a little snow on its lit shoulders."""
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / height
        w = width * (0.12 + 0.88 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.0 + tone + 0.8 * (noise(x, y, seed) - 0.5) - 0.8 * t
            put(im, x, y, ramp('qc_orleans_spruce', s), a)
            if x + 0.5 < cx - w * 0.3 and noise(x, y, seed + 3) > 0.55 and y % 2 == seed % 2:
                put(im, x, y, ramp('qc_snow', 5.6), 0.7 * a)


def twig(im, x, y, ang, length, depth, seed, alpha):
    if depth == 0 or length < 0.8:
        return
    x1, y1 = x + math.cos(ang) * length, y - math.sin(ang) * length
    steps = max(2, int(length * 3))
    for i in range(steps + 1):
        px, py = x + (x1 - x) * i / steps, y + (y1 - y) * i / steps
        put(im, int(px), int(py), ramp('qc_orleans_maple', 1.4 + 0.5 * depth), alpha * (0.3 + 0.12 * depth))
    rnd = random.Random(seed)
    for k in (-1, 1):
        twig(im, x1, y1, ang + k * rnd.uniform(0.3, 0.6), length * rnd.uniform(0.6, 0.78), depth - 1,
             seed * 3 + k + 7, alpha)


def maple(im, x, foot, height, seed, alpha=1.0):
    """A bare maple: a short dark trunk that forks into a soft, rounded haze of twigs."""
    trunk = height * 0.35
    for y in range(int(foot - trunk), int(foot) + 1):
        put(im, int(x), y, ramp('qc_orleans_maple', 1.2), alpha)
    twig(im, x + 0.5, foot - trunk, math.pi / 2 + 0.35, height * 0.36, 5, seed, alpha)
    twig(im, x + 0.5, foot - trunk, math.pi / 2 - 0.4, height * 0.34, 5, seed + 1, alpha)


# ---- the farmhouses

def offset(line, d):
    """A polyline moved d px along its left-hand normal (up, for a line drawn left to right)."""
    out = []
    for i, (x, y) in enumerate(line):
        xa, ya = line[max(0, i - 1)]
        xb, yb = line[min(len(line) - 1, i + 1)]
        tx, ty = xb - xa, yb - ya
        n = math.hypot(tx, ty) or 1.0
        out.append((x + ty / n * d, y - tx / n * d))
    return out


def stroke(line, d_up, d_down):
    return offset(line, d_up) + list(reversed(offset(line, -d_down)))


def rake(apex, corner, tip):
    """A bell-cast rake: straight and steep from the apex two thirds of the way to the wall's corner, then flaring out
    along a shallower curve to the eave's tip."""
    (ax, ay), (cx, cy), (tx, ty) = apex, corner, tip
    kx, ky = ax + 0.56 * (cx - ax), ay + 0.56 * (cy - ay)
    pts = [(ax, ay)]
    for i in range(1, 7):
        u = i / 6
        pts.append((ax + (kx - ax) * u, ay + (ky - ay) * u))
    for i in range(1, 7):            # a quadratic from the knee, through toward the corner, out to the tip
        u = i / 6
        qx = (1 - u) ** 2 * kx + 2 * u * (1 - u) * cx + u * u * tx
        qy = (1 - u) ** 2 * ky + 2 * u * (1 - u) * cy + u * u * ty
        pts.append((qx, qy))
    return pts


def house(im, spec, L):
    """A Québec farmhouse in three-quarter view: a long front wall, one gable end receding to the side (`side`: +1 the
    right gable shows, -1 the left), a steep roof under deep snow whose eaves flare out (bell-cast), its own red or
    blue-grey showing only in the flare, stone chimneys on the gable ends, windows and a door. Drawn for side +1 and
    mirrored about the front wall's middle for -1."""
    o, side = L['o'], spec['side']
    x0, x1, t, b = spec['x0'], spec['x1'], spec['top'] + o, spec['base'] + o
    g, dg, h, roof = spec['g'], spec['dg'], spec['h'], spec['roof']
    xm = (x0 + x1) / 2

    def X(pts):
        return [(xm + side * (x - xm), y) for x, y in pts]

    nx, fx = x1, x1 + g                       # the gable's near and far edge (local, side +1)
    ay = t - dg / 2 - h                       # the ridge
    A_r, A_l = (x1 + g / 2, ay), (x0 + g / 2, ay)
    # ---- the gable wall in shade, its fieldstone mottled
    gable = [(nx, b), (nx, t), (A_r[0], ay + 0.9), (fx, t - dg), (fx, b - dg)]
    paint(im, cover(X(gable)), lambda x, y: ramp('qc_orleans_wash', 3.8 + 0.6 * (vnoise(x, y, 1.5, 61) - 0.5)))
    # ---- the front wall, lit by the sky
    front = [(x0, t), (x1, t), (x1, b), (x0, b)]
    paint(im, cover(X(front)), lambda x, y: ramp('qc_orleans_wash', 6.6 + 0.8 * (vnoise(x, y, 1.4, 62) - 0.5)
                                                     - 1.0 * smoothstep((y - t) / (b - t))))
    # ---- windows and the door (screen columns)
    spill = []
    for wx, wy, ww, wh, kind in spec['openings']:
        wy += o
        for y in range(wy, wy + wh):
            for x in range(wx, wx + ww):
                if kind == 'lit':
                    put(im, x, y, ramp('qc_window', 8.4 - 1.6 * (y - wy) / max(1, wh - 1)))
                elif kind == 'glass':
                    put(im, x, y, ramp('qc_dusk', 3.6 + 0.6 * (y - wy)))
                elif kind == 'door':
                    put(im, x, y, ramp('qc_orleans_barn', 2.4 if x == wx else 3.2))
        if kind != 'door':
            for x in range(wx - 1, wx + ww + 1):              # a snowy sill
                put(im, x, wy + wh, ramp('qc_snow', 8.8), 0.85)
        if kind == 'lit':
            spill.append((wx + ww / 2, b + 0.5, ww))
    # ---- the roof's front plane: its own colour in the flare, snow above
    tip_l, tip_r = (x0 - 1.5, t + 1.1), (x1 + 0.3, t + 1.1)
    rake_l = rake(A_l, (x0, t), tip_l)
    rake_r = rake(A_r, (x1, t), tip_r)
    plane = list(reversed(rake_l)) + rake_r
    paint(im, cover(X(plane)), lambda x, y: ramp(roof, 4.6 if y > t - 0.2 else 3.0))
    snowline = t - 0.6
    sn = [p for p in plane if p[1] <= snowline]
    sn = [(min(p[0] for p in sn) + 0.2, snowline), (max(p[0] for p in sn) - 0.2, snowline)] + \
        [p for p in reversed(rake_r) if p[1] <= snowline] + [p for p in rake_l if p[1] <= snowline]
    sn = [(x0 - 0.3, snowline)] + [p for p in reversed(rake_l) if p[1] <= snowline][::-1][::-1]
    snow_poly = [p for p in reversed(rake_l) if p[1] <= snowline] + [p for p in rake_r if p[1] <= snowline]
    snow_poly = [(snow_poly[0][0] - 0.1, snowline)] + snow_poly + [(snow_poly[-1][0] + 0.1, snowline)]
    paint(im, cover(X(snow_poly)), lambda x, y: ramp('qc_snow', 8.6 - 1.4 * (y - ay) / (snowline - ay)
                                                         + 0.5 * (vnoise(x, y, 3, 63) - 0.5)))
    # the snow's rounded lip over the flare
    for x in range(int(xm - (x1 - x0) / 2) - 1, int(xm + (x1 - x0) / 2) + 2):
        put(im, x, int(snowline), ramp('qc_snow', 9.4), 0.55)
    # the shadow under the flared eave
    for x in range(int(x0) + 1, int(x1)):
        put(im, x, int(t + 1.2), ramp('qc_orleans_wash', 1.4), 0.7)
    # ---- the far rake over the gable: snow on top, the roof's edge under it, flaring out at the foot
    far = rake(A_r, (fx, t - dg), (fx + 2.2, t - dg + 1.1))
    paint(im, cover(X(stroke(far, 0.1, 0.8))), ramp(roof, 3.0))
    paint(im, cover(X(stroke(far, 1.3, -0.1))), ramp('qc_snow', 8.2))
    near = rake_r
    paint(im, cover(X(stroke(near, 0.0, 0.7))), ramp(roof, 2.6))
    paint(im, cover(X(stroke(near, 0.9, 0.0))), ramp('qc_snow', 9.2))
    # ---- chimneys on the gable ends: stone, with a cap of snow
    for cx, top in spec['chimneys']:
        top += o
        for y in range(int(top), int(ay + 2)):
            for x in (cx, cx + 1):
                s = 4.2 if x == cx else 2.6
                put(im, x, y, ramp('qc_orleans_stone', s + 0.7 * (noise(x, y, 64) - 0.5)))
        put(im, cx, int(top), ramp('qc_snow', 9.4))
        put(im, cx + 1, int(top), ramp('qc_snow', 7.8))
    # ---- the dormer: one, centred
    if spec.get('dormer'):
        dx, dy = spec['dormer']
        dy += o
        for y in range(dy, dy + 3):
            for x in range(dx - 1, dx + 3):
                put(im, x, y, ramp('qc_orleans_wash', 4.4 if x < dx + 2 else 3.0))
        pts = [(dx - 2.0, dy + 0.4), (dx + 1.0, dy - 2.2), (dx + 4.0, dy + 0.4), (dx + 3.2, dy + 0.9),
               (dx + 1.0, dy - 0.8), (dx - 1.2, dy + 0.9)]
        paint(im, cover(pts), lambda x, y: ramp('qc_snow', 9.0 if x <= dx + 1 else 7.6))
        for x in range(dx - 1, dx + 3):
            put(im, x, dy + 3, ramp('qc_snow', 8.4), 0.9)
    # ---- drifts against the walls, blue in their hollows
    lo, hi = min(X([(x0 - 2, 0), (fx + 2, 0)])[0][0], X([(x0 - 2, 0), (fx + 2, 0)])[1][0]), \
        max(X([(x0 - 2, 0), (fx + 2, 0)])[0][0], X([(x0 - 2, 0), (fx + 2, 0)])[1][0])
    drift = curve(lambda x: b - 1.0 - 1.2 * vnoise(x, 3, 2.5, spec['seed']), lo, hi)
    paint(im, cover(drift + [(hi, b + 2.5), (lo, b + 2.5)]),
          lambda x, y: ramp('qc_snow', 8.2 - 1.6 * smoothstep((y - b + 1.5) / 2.5)))
    for sx, sy, sw in spill:                                  # the windows' warm light on the drift below
        for y in range(int(sy) - 1, int(sy) + 2):
            for x in range(int(sx - sw - 2), int(sx + sw + 2)):
                g = max(0.0, 1 - ((x + 0.5 - sx) / (sw + 1.0)) ** 2 - ((y + 0.5 - sy + 0.6) / 1.5) ** 2)
                if g > 0 and y >= b - 2:
                    put(im, x, y, ramp('qc_lamp', 7.0), 0.32 * g)


def dormer_glass(L, spec):
    dx, dy = spec['dormer']
    dy += L['o']
    return [(dx, dy + 1), (dx + 1, dy + 1), (dx, dy + 2), (dx + 1, dy + 2)]


HOUSE_A = {'x0': 3, 'x1': 19, 'top': 40, 'base': 47, 'g': 5, 'dg': 1.0, 'h': 7.0, 'side': 1, 'roof': 'qc_orleans_roof',
           'chimneys': [(5, 27), (21, 30)], 'dormer': (11, 35), 'seed': 70,
           'openings': [(14, 42, 3, 3, 'lit'), (6, 42, 2, 5, 'door')]}
HOUSE_B = {'x0': 49, 'x1': 61, 'top': 39, 'base': 45, 'g': 4, 'dg': 0.8, 'h': 6.0, 'side': -1,
           'roof': 'qc_orleans_slate', 'chimneys': [(58, 27), (46, 31)], 'seed': 71,
           'openings': [(52, 41, 2, 2, 'lit'), (57, 40, 2, 5, 'door')]}


# ---- the barn

def barn(im, L):
    o = L['o']
    x0, x1, t, b = 37, 45, 38 + o, 42 + o
    for y in range(t, b + 1):                          # weathered boards, the planks as faint upright lines
        for x in range(x0, x1 + 1):
            s = 4.6 + (0.4 if x % 3 == 0 else 0.0) + 0.5 * (vnoise(x, y, 2, 81) - 0.5) - 0.6 * (y - t) / (b - t)
            put(im, x, y, ramp('qc_orleans_barn', s))
    for y in range(t + 2, b + 1):                      # the big door
        for x in (40, 41, 42):
            put(im, x, y, ramp('qc_orleans_barn', 1.6 if x == 40 else 2.2))
    gable = [(x0, b), (x0, t), (x0 - 2.0, t - 3.6), (x0 - 4.0, t - 0.5), (x0 - 4.0, b - 0.5)]
    paint(im, cover(gable), lambda x, y: ramp('qc_orleans_barn', 3.0))
    roof = [(x0 - 0.5, t + 0.4), (x1 + 1.2, t + 0.4), (x1 - 0.8, t - 3.8), (x0 - 2.0, t - 3.8)]
    paint(im, cover(roof), lambda x, y: ramp('qc_snow', 8.0 - 0.9 * (y - t + 3.8) / 4 + 0.4 * (vnoise(x, y, 3, 82) - .5)))
    rk = [(x0 - 2.0, t - 4.4), (x0 - 4.6, t - 0.2), (x0 - 3.8, t + 0.3), (x0 - 1.8, t - 2.9)]
    paint(im, cover(rk), ramp('qc_snow', 8.6))
    drift = curve(lambda x: b - 0.8 - 0.8 * vnoise(x, 2, 3, 83), x0 - 5, x1 + 2)
    paint(im, cover(drift + [(x1 + 2, b + 2), (x0 - 5, b + 2)]), lambda x, y: ramp('qc_snow', 8.0))


# ---- the fence

# The split-rail fence, its posts from the river end down to the near corner: (column, foot row, height)
FENCE = [(29.0, 46.0, 1.8), (32.6, 48.2, 2.4), (37.2, 51.2, 3.2), (42.8, 55.0, 4.2), (50.0, 60.0, 5.6),
         (59.0, 66.5, 7.2)]
OWL_POST = 4                    # the owl sits on this post


def fence(im, L):
    o = L['o']
    posts = [(x, y + o * max(0.0, 1 - i / 4), h) for i, (x, y, h) in enumerate(FENCE)]
    w_of = lambda h: 1.0 if h < 4 else (2.0 if h < 7 else 2.6)
    for (xa, ya, ha), (xb, yb, hb) in zip(posts, posts[1:]):         # two thin rails between posts
        for frac in (0.7,):
            pa = (xa + w_of(ha) - 0.2, ya - ha * frac)
            pb = (xb + 0.2, yb - hb * frac)
            th = 0.5 + 0.2 * (pb[1] - 44) / 20
            paint(im, cover(stroke([pa, pb], th, th)), ramp('qc_orleans_post', 3.4))
            paint(im, cover(stroke([(pa[0], pa[1] - th), (pb[0], pb[1] - th)], 0.45, 0.0)), ramp('qc_snow', 8.8))
    for x, foot, h in posts:
        w = w_of(h)
        paint(im, cover([(x, foot - h), (x + w, foot - h - 0.2), (x + w, foot), (x, foot)]),
              lambda px, py: ramp('qc_orleans_post', 4.6 if px < x + w / 2 else 3.0))
        if h > 3:
            paint(im, cover([(x - 0.3, foot - h - 0.1), (x + w + 0.3, foot - h - 0.3), (x + w + 0.2, foot - h + 0.5),
                             (x - 0.2, foot - h + 0.6)]), ramp('qc_snow', 9.0))
        mound = curve(lambda px: foot - 0.9 * max(0.0, 1 - ((px - x - w / 2) / (w + 1.8)) ** 2), x - w - 2,
                      x + 2 * w + 2)
        paint(im, cover(mound + [(x + 2 * w + 2, foot + 1.5), (x - w - 2, foot + 1.5)]),
              lambda px, py: ramp('qc_snow', 6.6 if px < x + w else 4.6))
    return posts


# ---- the still picture

_STILL = {}


def still(art):
    if art not in _STILL:
        L = layout(art)
        o = L['o']
        im = np.zeros((N, N, 3))
        sky(im, L)
        far_shore(im, L)
        river(im, L)
        field(im, L)
        woods(im, L, 0, 21, 36.0, (5.5, 8.0), 100, art)
        woods(im, L, 35, 64, 35.5, (5.0, 7.5), 200, art)
        if art:
            maple(im, 14.0, 37.0 + o, 16.0, 7, 0.85)
            maple(im, 41.0, 37.0 + o, 13.0, 11, 0.8)
        barn(im, L)
        house(im, HOUSE_B, L)
        house(im, HOUSE_A, L)
        _STILL[art] = (im, fence(im, L))
    return _STILL[art]


# ---- the moving things: smoke, the owl, the buntings, the dormer's lamp, flakes

def still_fade(x, y, art):
    """How much a moving thing may show at (x, y): nothing beside the clock on the face."""
    if art:
        return 1.0
    if 10 <= x <= 54 and y <= 27:
        return 0.0
    return 1.0


def smoke(im, L, b, cx, top, seed, side):
    """Smoke rising from a chimney into the still air: a soft unbroken column, dense and pale at the chimney, widening
    and thinning as it climbs, its curls drifting up half a row a pose (16 rows a loop, so the pattern repeats each
    loop) and the whole plume swelling and thinning once a loop. side: the way it leans as it thins, toward the edge."""
    art = L['art']
    rise = 0.5 * b
    swell = 0.86 + 0.14 * math.cos(2 * math.pi * (b / BEATS + seed * 0.13))
    H = 26 if art else 23
    for y in range(max(0, int(top - H)), int(top)):
        up = top - y
        w = 0.9 + 0.11 * up
        lean = side * 0.008 * up * up
        drift = 0.7 * math.sin(2 * math.pi * ((y + rise) / 16.0 + seed * 0.3))
        mid = cx + lean + drift * smoothstep(up / 8)
        curl = 0.78 + 0.22 * math.cos(2 * math.pi * ((y + rise) / 8.0 + seed * 0.21))
        fade = smoothstep((up + 0.6) / 1.6) * (1 - smoothstep((up - 0.35 * H) / (0.65 * H)))
        for x in range(int(mid - w - 2), int(mid + w + 3)):
            d = abs(x + 0.5 - mid) / (w + 0.35)
            a = math.exp(-2.2 * d * d) * curl * fade * swell * 0.92
            if a < 0.04:
                continue
            if not art and y <= 27:                      # fade out well before the clock's still space
                a *= smoothstep((9.6 - (x + 0.5)) / 3.0) if side < 0 else smoothstep(((x + 0.5) - 55.4) / 3.0)
                if a < 0.04:
                    continue
            lit = smoothstep((mid - (x + 0.5)) / w * 0.8 + 0.4)       # the side toward the light is rose
            c = mix(ramp('qc_snow', 9.4 - 2.0 * smoothstep(up / 14)), ramp('qc_dusk', 8.2), 0.3 * lit)
            put(im, x, y, c, a)


# The snowy owl, side view facing left, 6 x 8: W lit white, w its shade, v the shaded back edge, b dark bars (never two
# in a row), e the eye (one dark-gold pixel inside the head's outline, never a round dark dot), k the beak, f feet.
# Head poses: 'ahead' (profile left), 'half' (head turned away, the back of its head toward us: no eye, no beak),
# 'back' (profile right, looking over its shoulder), and 'ruffle' (ahead, feathers puffed out).
OWL = {
    'ahead':  ['.WWW..',
               'WWWWv.',
               'WeWWv.',
               'kWWWWv',
               '.WWbWv',
               '.WWWbv',
               '.WbWv.',
               '..ffv.'],
    'half':   ['.WWWv.',
               'WWWbWv',
               'WWWWwv',
               'wWWWWv',
               '.WWbWv',
               '.WWWbv',
               '.WbWv.',
               '..ffv.'],
    'back':   ['..WWW.',
               '.WWWWW',
               '.vWWeW',
               '.WWWWk',
               '.WWbWv',
               '.WWWbv',
               '.WbWv.',
               '..ffv.'],
    'ruffle': ['.WWW..',
               'WWWWv.',
               'WeWWvv',
               'kWWWWv',
               'WWWbWWv',
               'WWWWbWv',
               '.WbWWv.',
               '..ffv.'],
}


def owl_legend():
    return {'W': ramp('qc_orleans_owl', 9.6), 'w': ramp('qc_orleans_owl', 6.6), 'v': ramp('qc_orleans_owl', 4.4),
            'b': ramp('qc_orleans_owl', 3.4), 'e': '#D0A040', 'k': ramp('qc_orleans_owl', 1.6),
            'f': ramp('qc_orleans_post', 4.6)}


def owl_pose(b):
    """The owl's pose at beat b: ahead, then a slow turn away and back, a ruffle, and ahead again."""
    seq = {12: 'half', 13: 'half', 14: 'back', 15: 'back', 16: 'back', 17: 'back', 18: 'back', 19: 'half',
           20: 'ahead', 21: 'ruffle', 22: 'ruffle', 23: 'ahead'}
    return seq.get(b, 'ahead')


def owl(im, L, posts, b):
    x, foot, h = posts[OWL_POST]
    rows = OWL[owl_pose(b)]
    x0 = int(round(x)) - 2
    y0 = int(round(foot - h)) - len(rows) + 2
    pk_sprite(im, x0, y0, rows, owl_legend())


def pk_sprite(im, x0, y0, rows, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


# Snow buntings: three tiny birds. On the snow: a 2 px body (warm back, pale front); flying: a shallow, uneven V.
BUNT_REST = [(21.0, 51.0), (27.0, 53.0), (32.0, 50.5)]
# each bird's own loop: (first beat aloft, beats aloft, sideways reach (negative: to the left), height)
BUNT_PATH = [(5, 10, 9.0, 7.0), (8, 9, -7.0, 4.5), (6, 11, 11.0, 10.0)]
BUNT_SPRITES = {'up': ['b.b', '.b.'], 'level': ['bbb']}


def bunting_at(i, b):
    """Where bunting i is at beat b, and its sprite: hidden in the snow, then lifting at its own beat, a wide loop
    over the field, and settling back where it began (None: on the snow, out of sight in a furrow)."""
    x0, y0 = BUNT_REST[i]
    start, length, reach, height = BUNT_PATH[i]
    u = (b - start) / length
    if u <= 0 or u >= 1:
        return x0, y0, None
    x = x0 + reach * math.sin(2 * math.pi * u)
    y = y0 - height * math.sin(math.pi * u) - 1.2 * math.sin(2 * math.pi * u)
    return x, y, ('up' if (b - start) % 2 == 0 else 'level')


def buntings(im, L, b):
    o = L['o'] * 0.5
    for i in range(3):
        x, y, s = bunting_at(i, b)
        if s is None:
            continue
        rows = BUNT_SPRITES[s]
        legend = {'b': '#7E6680'}
        pk_sprite(im, int(round(x)), int(round(y + o)), rows, legend)


def lamp_level(b):
    """0 dim .. 1 lit: the dormer's lamp is lit at beat 8, holds, and dims away before the loop's end."""
    return pk.hold(b, BEATS, (8, 13), (25, 31))


def dormer(im, L, b):
    lv = lamp_level(b)
    glass = dormer_glass(L, HOUSE_A)
    for (x, y) in glass:
        low = y > glass[0][1]
        dim = ramp('qc_dusk', 3.2 + (0.6 if low else 0.0))
        lit = ramp('qc_window', 1.0 + 7.2 * lv - (1.0 if low else 0.0) * lv)
        put(im, x, y, mix(dim, lit, smoothstep(lv * 2.5)))


def flakes(depth):
    rnd = random.Random(140 + depth)
    period, count = ((32, 5), (64, 4))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snow(im, L, b, depth):
    art = L['art']
    for x0, ph, sw, sp, period in FLAKES[depth]:
        y = (ph + b / BEATS) * period - period
        while y < N + 2:
            x = x0 + sw * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = '#A8B0E8' if depth == 0 else '#E4E2FA'
                put(im, *q, c, a * (.5 if depth == 0 else .8) * still_fade(*q, art))
            y += period


def frame_at(b, art):
    L = layout(art)
    base, posts = still(art)
    im = base.copy()
    smoke(im, L, b, HOUSE_A['chimneys'][0][0] + 1.0, HOUSE_A['chimneys'][0][1] + L['o'], 1, -1)
    smoke(im, L, b, HOUSE_B['chimneys'][0][0] + 1.0, HOUSE_B['chimneys'][0][1] + L['o'], 2, 1)
    snow(im, L, b, 0)
    dormer(im, L, b)
    buntings(im, L, b)
    owl(im, L, posts, b)
    snow(im, L, b, 1)
    return im


def frame(k, art):
    return frame_at(beat(k), art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {b: np.clip(frame_at(b, art), 0, 255).round() for b in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'farm')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
