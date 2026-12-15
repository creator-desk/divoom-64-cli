"""seattle-ferry: Ferry to the Islands, of the Washington series.

The picture. Early dusk over Elliott Bay just after rain. A big double-ended car ferry, cream with a plum hull and a rust
band, crosses away from us toward the city, seen from a little above her top deck: the open end of the car deck with the
lamps lit inside and the last cars aboard, two long rows of warm windows, a wheelhouse at each end and two plum funnels
amidships. The city is a cluster of plain invented towers on the far shore with dark hills behind it. The sky is still
bright, lilac through rose to pale gold, while land and water have gone violet, so the lights glow. The water carries the
broken reflections of the ferry's windows and of the towers, and her pale wake runs back to the near corner. Gulls ride
alongside.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): more windows come up across the
city a few at a time, hold, and ease back to the few of frame 0; the gulls rise, glide and settle beside the rail; the
wake slides astern and the ripples pass through the reflections. The hull never moves: a boat this large cannot bob a
row within the flash limit.

The face. The same scene, lower and smaller: only sky behind the clock, the tall towers in the right side column, and
nothing at x 10-54 above row 28 changes. The art version comes closer, with the skyline up in the sky.

The ferry is a small model in metres: upright solids (`Solid`), one ray per sample, each pixel taking the one material it
shows most of.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'seattle-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Ferry to the Islands", "category": "creative",
        "description": "A lit ferry crosses Elliott Bay at dusk toward the towers of Seattle as more windows come on "
                       "along the shore and gulls ride alongside. #washington #seattle #pixelart"}
TEXT = ('#0A2440', '#520832')         # the series' pair, dark on a pale sky: relative luminance 0.275 or more behind it

# shadow (0) .. full light (10)
pk.register_ramps({
    # the dusk sky: lilac-blue (0-2), lilac (3-4), rose (5-6), peach (7-8), pale gold (9-10); all of it safe behind the text
    'wa_ferry_sky': pk.make_ramp(['#8C9CDC', '#A6A6E2', '#C6B0E2', '#E8BAD4', '#FFC8BC', '#FFDDAE', '#FFF0C0']),
    # the bay: violet depths (0-2), violet-blue (3-5), silver-lilac (6-7), the sky's rose and gold on it (8-10)
    'wa_ferry_bay': pk.make_ramp(['#1E1F52', '#34357A', '#5654A0', '#8482C2', '#B6B2DC', '#E6CCDC', '#FFE6D2']),
    # painted steel: plum shade, lilac shade, rose, cream
    'wa_ferry_paint': pk.make_ramp(['#33285A', '#5E4E88', '#9480B2', '#CDB2CA', '#F6DCCC', '#FFF4DE']),
    # the hull and funnels: plum
    'wa_ferry_plum': pk.make_ramp(['#1C1038', '#35184E', '#5A2466', '#86397A', '#B86494']),
    # the band: rust
    'wa_ferry_rust': pk.make_ramp(['#4A1C3C', '#82303E', '#BC4C3C', '#E67C4C', '#FFB47C']),
    # lamplight: dark glass (0-1), rose (2-3), orange (4-5), amber (6-8), cream (9-10)
    'wa_ferry_lamp': pk.make_ramp(['#2E2658', '#6A3A6C', '#B4585C', '#F08C48', '#FFC050', '#FFE08A', '#FFF6D0']),
    # the towers: night violet to the lilac of their lit sides
    'wa_ferry_tower': pk.make_ramp(['#262456', '#383874', '#545292', '#7C74AE', '#AC98C4', '#DDB8CC']),
})


# ---- helpers, as the series' opener has them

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

# ---- the picture's plan, for the art version and the face
# sky: (row, step of wa_ferry_sky); hor: the horizon's row; eye: metres above the water; f: pixels per metre at one metre;
# at: the ferry's middle (right of the view's axis, away) in metres; turn: her heading, degrees away from square on.
# towers: (left column, width, top row, tone, roof), back to front; hills: the far shore's line (column, rows above hor)
PLAN = {
    False: dict(
        sky=[(0, 0.6), (10, 2.6), (20, 5.0), (28, 7.4), (36, 9.6)],
        clouds=[(-2, 3, 11, 2.4), (5, 7, 6, 1.6), (64, 1, 9, 2.2), (60, 6, 5, 1.4)],
        hor=36, eye=29, f=106, at=(7, 170), turn=47,
        hills=[(0, 4), (8, 5.6), (18, 4.2), (30, 6), (42, 7.5), (54, 6), (64, 8)],
        towers=[(22, 4, 32, 2.2, 'flat'), (34, 4, 31, 2.8, 'flat'), (47, 5, 30, 2.6, 'flat'), (28, 5, 29, 1.6, 'step'), (39, 6, 27, 1.2, 'step'),
                (59, 5, 18, 2.4, 'slant'), (50, 5, 27, 1.4, 'flat'), (55, 6, 13, 1.2, 'step'), (61, 4, 25, 1.8, 'flat')],
        gulls=[('mid', 5, 27, 0, 'dark'), ('mid', 6, 43, 9, 'pale'), ('big', 56, 59, 30, 'pale'), ('far', 5, 17, 14, 'dark')]),
    True: dict(
        sky=[(0, 0.8), (7, 3.0), (14, 5.4), (20, 7.6), (27, 9.6)],
        clouds=[(6, 1, 13, 2.2), (18, -1, 10, 2.8), (-2, 7, 8, 1.4)],
        hor=27, eye=30.5, f=131, at=(5, 170), turn=47,
        hills=[(0, 4), (10, 6.5), (20, 5), (32, 7), (44, 9), (54, 7.5), (64, 10)],
        towers=[(28, 6, 16, 2.6, 'flat'), (48, 6, 10, 2.4, 'flat'), (33, 6, 11, 1.6, 'step'), (58, 6, 9, 2.4, 'slant'), (39, 5, 14, 2.2, 'flat'),
                (43, 6, 5, 1.2, 'step'), (53, 6, 13, 1.5, 'flat'), (36, 4, 19, 1.0, 'flat'), (61, 5, 17, 1.2, 'flat'), (24, 5, 21, 1.8, 'flat')],
        gulls=[('big', 9, 14, 0, 'dark'), ('mid', 21, 13, 9, 'dark'), ('big', 56, 57, 30, 'pale'), ('mid', 7, 35, 16, 'pale')]),
}


# ---- the ferry, in metres: s along her (the far bow positive), t across (toward us positive), z up

class Solid:
    """An upright solid with straight walls: plan, its corners (s, t) counter-clockwise; z0..z1; paint(wall, s, t, z):
    the ramp and step of each sample on a wall (-1: the roof)."""

    def __init__(self, plan, z0, z1, paint):
        self.walls = []
        for (a, b), (c, d) in zip(plan, plan[1:] + plan[:1]):
            n = (d - b, a - c)
            size = math.hypot(*n)
            self.walls.append((n[0] / size, n[1] / size, (n[0] * a + n[1] * b) / size))
        self.z0, self.z1, self.paint = z0, z1, paint

    def hit(self, o, d):
        """Where rays from o (s, t, z) along d first meet it: distance (inf: they miss) and wall."""
        near, far = np.full(d[0].shape, 1e-6), np.full(d[0].shape, np.inf)
        wall = np.full(d[0].shape, -2)
        planes = [(nx, ny, 0, c, i) for i, (nx, ny, c) in enumerate(self.walls)]
        planes += [(0, 0, 1, self.z1, -1), (0, 0, -1, -self.z0, -3)]
        for nx, ny, nz, c, i in planes:
            rate = nx * d[0] + ny * d[1] + nz * d[2]
            gap = c - (nx * o[0] + ny * o[1] + nz * o[2])
            safe = np.where(np.abs(rate) < 1e-9, 1e-9, rate)
            t = gap / safe
            into = rate < 0
            wall = np.where(into & (t > near), i, wall)
            near = np.where(into, np.maximum(near, t), near)
            far = np.where(~into, np.minimum(far, t), far)
        return np.where((near < far) & (wall > -2), near, np.inf), wall


def box(s0, s1, half, cut=0.0):
    """A plan: s0..s1 long, 2 * half wide, its corners cut by `cut` metres along her and 0.45 of it across."""
    c = 0.45 * cut
    if not cut:
        return [(s0, -half), (s1, -half), (s1, half), (s0, half)]
    return [(s0, -half + c), (s0 + cut, -half), (s1 - cut, -half), (s1, -half + c),
            (s1, half - c), (s1 - cut, half), (s0 + cut, half), (s0, half - c)]


P_, U_, R_, L_ = 'wa_ferry_paint', 'wa_ferry_plum', 'wa_ferry_rust', 'wa_ferry_lamp'
MATERIALS = [P_, U_, R_, L_]


def mat(name, step):
    return MATERIALS.index(name) * 100 + np.round(np.asarray(step, float) * 2) / 2


def facing(wall, plan):
    """Tone by wall: the stern end takes the sky's light, the long side is in lilac shade, the cut corner between."""
    eight = {7: 8.0, 6: 6.4, 5: 5.6, 4: 4.4}
    four = {3: 8.0, 2: 5.8, 1: 4.4}
    return eight.get(wall, 5) if plan == 8 else four.get(wall, 5)


def tone(wall, plan):
    out = np.full(wall.shape, 5.0)
    for i in range(plan):
        out = np.where(wall == i, facing(i, plan), out)
    return np.where(wall == -1, 3.4, out)


def hull(wall, s, t, z):
    out = mat(U_, np.where(wall == 7, 5.0, np.where(wall == 6, 3.6, 2.8)))
    return np.where(wall == -1, mat(P_, 4), out)


def cardeck(wall, s, t, z):
    """Cream steel with long openings along the side, and the open end: lamps inside and the last cars."""
    out = mat(P_, tone(wall, 8))
    out = np.where(z > 8.2, mat(R_, np.where(wall == 7, 7.0, np.where(wall == 6, 5.8, 5.0))), out)
    slot = (wall == 5) & (z > 4.4) & (z < 6.9) & ((s + 70) % 13.0 < 10.0)
    out = np.where(slot, mat(L_, np.where(z > 5.9, 4.0, 2.4)), out)
    mouth = (wall == 7) & (np.abs(t) < 8.0) & (z < 7.6)
    out = np.where(mouth, mat(L_, np.where(z > 6.2, 9.0, 6.0)), out)
    car = mouth & (((t > -5.4) & (t < -0.8) & (z < 4.6 + 0.2 * (t + 3))) | ((t > 1.6) & (t < 6.2) & (z < 5.9)))
    return np.where(car, np.where(t < 0, mat(L_, 0.0), mat(P_, np.where(z > 4.4, 1.0, 5.0))), out)


def saloon(wall, s, t, z):
    """The passenger deck: one long row of warm windows, and the cabin's end windows."""
    out = mat(P_, tone(wall, 8))
    pane = (wall == 5) & (z > 10.8) & (z < 13.4) & ((s + 70) % 7.0 < 5.2)
    out = np.where(pane, mat(L_, 8.0), out)
    end = (wall == 7) & (z > 11.0) & (z < 13.4) & (np.abs(t) < 6.8)
    return np.where(end, mat(L_, 7.0), out)


def upper(wall, s, t, z):
    """The sun deck's house amidships: a second, shorter row."""
    out = mat(P_, np.where(wall == 3, 6.6, tone(wall, 4)))
    pane = (wall == 2) & (z > 15.8) & (z < 18.0) & ((s + 70) % 7.0 < 5.2)
    return np.where(pane, mat(L_, 7.0), out)


def wheelhouse(wall, s, t, z):
    out = mat(P_, tone(wall, 4))
    glass = (wall >= 0) & (z > 17.4) & (z < 19.8)
    out = np.where(wall == -1, mat(P_, 8.5), out)
    return np.where(glass, mat(L_, np.where(wall == 3, 1.5, 0.5)), out)


def funnel(wall, s, t, z):
    out = mat(U_, np.where(wall == 3, 7.6, 4.4))
    out = np.where((z > 22.6) & (z < 25.4), mat(R_, np.where(wall == 3, 8.0, 5.6)), out)
    return np.where(wall == -1, mat(U_, 1), out)


FERRY = [Solid(box(-44, 44, 11, 4.5), 0.0, 2.2, hull), Solid(box(-44, 44, 11, 4.5), 2.2, 9.6, cardeck),
         Solid(box(-41, 41, 11, 4), 9.6, 14.6, saloon), Solid(box(-19, 19, 7), 14.6, 19.0, upper),
         Solid(box(-38, -31, 4.6), 14.6, 21.4, wheelhouse), Solid(box(31, 38, 4.6), 14.6, 21.4, wheelhouse),
         Solid(box(-11, -5, 3), 19.0, 27, funnel), Solid(box(5, 11, 3), 19.0, 27, funnel)]


def trace(o, d):
    """The material each ray meets first (-1: none) and how far off."""
    best, what = np.full(d[0].shape, np.inf), np.full(d[0].shape, -1.0)
    for part in FERRY:
        t, wall = part.hit(o, d)
        with np.errstate(invalid='ignore'):
            at = [o[i] + np.where(np.isfinite(t), t, 0) * d[i] for i in range(3)]
        m = part.paint(wall, *at)
        take = t < best
        best, what = np.where(take, t, best), np.where(take, m, what)
    return what, best


def look(P):
    """Her picture: colour and cover per pixel, each pixel the material most of its samples show."""
    S = 6
    th = math.radians(P['turn'])
    ax, ay = math.cos(th), math.sin(th)
    X0, Y0 = P['at']
    seen = []
    for j in range(S):
        for i in range(S):
            dx = (XX + (i + .5) / S - .5 - 32) / P['f']
            dz = (P['hor'] - (YY + (j + .5) / S - .5)) / P['f']
            dy = np.ones_like(dx)
            d = [dx * ax + dy * ay, dx * ay - dy * ax, dz]
            o = [-X0 * ax - Y0 * ay, -X0 * ay + Y0 * ax, P['eye']]
            what, _ = trace(o, d)
            seen.append(what)
    seen = np.stack(seen)
    col, cov = np.zeros((N, N, 3)), np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            v, n = np.unique(seen[:, y, x], return_counts=True)
            on = v >= 0
            if n[on].sum() * 2 >= S * S:
                pick = v[on][np.argmax(n[on])]
                col[y, x] = colours(MATERIALS[int(pick // 100)], np.array(pick % 100))
                cov[y, x] = 1
    for s0 in (-34, 34):                                              # a bare mast on each wheelhouse
        X, Y = X0 + s0 * ax, Y0 + s0 * ay
        x = int(round(32 + P['f'] * X / Y))
        rows = [int(round(P['hor'] - P['f'] * (z - P['eye']) / Y)) for z in (28.0, 21.4)]
        for y in range(rows[0], rows[1] + 1):
            if not cov[y, x]:
                col[y, x], cov[y, x] = colours(P_, np.array(1.0)), 1
    return col, cov


# ---- the sky, the shore and the city

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im = colours('wa_ferry_sky', whole(s, 3))
    for i, (cx, cy, r, more) in enumerate(P['clouds']):               # the last of the rain, lit from low down
        ux, uy = (XX - cx) / r, (YY - cy) / (0.45 * r)
        d = np.hypot(ux, uy) + 0.3 * (vn(XX, 1.6 * YY, 3.2, 11 + i) - 0.5)
        on = d < 1
        im[on] = colours('wa_ferry_sky', whole(np.clip(3.2 + more + 2.6 * uy * d, 1.5, 8)))[on]
    return im


def shore(P):
    """The far hills and the towers. Gives their picture, where they stand, and the windows: (x, y, when it lights;
    0 for one that is always lit)."""
    im, on = np.zeros((N, N, 3)), np.zeros((N, N), bool)
    h = P['hor']
    line = np.interp(XX, [a for a, _ in P['hills']], [b for _, b in P['hills']]) + 1.4 * (vn(XX, 0 * XX, 3.4, 4) - 0.5)
    for lift, step in ((0, 3.4), (-2.4, 1.8)):
        back = (YY >= np.round(h - line - lift)) & (YY < h)
        im[back], on[back] = colours('wa_ferry_tower', np.array(step)), True
    lamps = {}
    for n, (x0, wide, top, step, roof) in enumerate(P['towers']):
        for x in range(x0, min(N, x0 + wide)):
            i = x - x0
            cut = {'flat': 0, 'step': 2 if i < 2 else 0, 'slant': i // 2}[roof]
            for y in range(top + cut, h):
                lit = 3.6 if i == 0 else 1.2 if i == 1 and wide > 4 else 0
                im[y, x], on[y, x] = colours('wa_ferry_tower', np.array(step + lit - 0.5 * (i == wide - 1))), True
                lamps.pop((x, y), None)
                if 0 < i < wide - 1 and (y - top) % 2 == 1 and y > top + cut + 1 and y < h - 1:
                    r = float(_hash(x, y, 31 + n))
                    if r < 0.72 and (i + n + (y - top) // 2) % 2 == 0:
                        lamps[x, y] = 0 if r < 0.34 else 1 + int(r * 997) % 6
    for x, y in sorted(lamps):                                        # four lamps round one bit of wall would make a plus
        if all(q in lamps for q in ((x, y), (x + 2, y), (x, y + 2), (x + 2, y + 2))):
            del lamps[(x + 2, y + 2) if lamps[x + 2, y + 2] else (x, y + 2)]
    for x in range(int(P['towers'][0][0]) - 22, N):                   # lamps along the waterfront
        if x >= 0 and _hash(x, 5, 8) < 0.3 and (x - 1, h - 1) not in lamps:
            lamps[x, h - 1] = 0
    return im, on, [(x, y, w) for (x, y), w in sorted(lamps.items())]


def evening(p, when):
    """How brightly a window of group `when` (1-6) glows at pose p, 0..1: each group comes up over six poses, a pose
    and a half after the last; all hold; they go in the same order."""
    up, down = 1 + 1.6 * (when - 1), 18 + 1.4 * (when - 1)
    return float(ease((p - up) / 6.0) * (1 - ease((p - down) / 6.0)))


# ---- the bay

def bay(P, p):
    """The water's step of wa_ferry_bay: the sky's light far off, violet near us, long flat ripples that drift."""
    h = P['hor']
    down = YY - h
    s = np.interp(down, [0, 2, 6, 13, 24, 37], [7.8, 6.8, 5.0, 3.5, 2.5, 1.7])
    long = 4.0 + 0.10 * down
    lap = 96.0
    ripple = vn(XX / long * 4 + 0 * p, YY * 2.1, 4.0, 60) - 0.5
    moving = vn(XX + lap * p / BEATS / 2, YY // 2 * 7.0, 6.0, 61, wrap=8) - 0.5
    return s + 1.5 * ripple + 1.5 * moving * ease(down / 6)


def wake(P, p):
    """The wake behind her stern, 0..1 per pixel, laid out on the water in metres and sliding astern."""
    th = math.radians(P['turn'])
    ax, ay = math.cos(th), math.sin(th)
    down = np.maximum(YY - P['hor'], 0.5) / P['f']
    far = P['eye'] / down
    X, Y = (XX - 32) / P['f'] * far - P['at'][0], far - P['at'][1]
    s, t = X * ax + Y * ay, X * ay - Y * ax
    back = -44 - s                                                    # metres astern
    half = 9 + 0.28 * np.maximum(back, 0)
    slide = 56.0 * p / BEATS
    foam = vn(back - slide, t * 1.5, 3.5, 71, wrap=8)
    core = ease((half - np.abs(t)) / 4) * ease((back + 3) / 4) * np.exp(-np.maximum(back, 0) / 70)
    edge = np.exp(-((np.abs(t) - half) / 2.0) ** 2) * ease((back + 2) / 6) * np.exp(-np.maximum(back, 0) / 90)
    run = vn(s + slide + 100, 0 * s, 7.0, 72, wrap=4)
    side = np.exp(-((t - 12.4) / 1.2) ** 2) * ((s > -43) & (s < 42)) * ease((run - 0.25) / 0.3)
    a = np.maximum(core * (0.45 + 1.0 * foam), np.maximum(0.9 * edge * (0.4 + foam), side))
    return np.where(YY > P['hor'] + 3, np.clip(a, 0, 1), 0)


# ---- the gulls: long narrow wings in a shallow M seen a little from ahead, the near (left) wing longer

GULL = {'pale': {'g': '#DAD6F0', 'd': '#8C86BC', 'w': '#FFFAF0', 'b': '#FFB04C'},
        'dark': {'g': '#565090', 'd': '#2A2454', 'w': '#6E649E', 'b': '#B86A5C'}}
GULLS = {
    'big': {'up': (['d........d',
                    'gg......g.',
                    '.gg...gg..',
                    '..ggwgg...',
                    '....wwwb..',
                    '...ww.....'], 3),
            'mid': (['.ggg...ggg.',
                     'd..ggwgg..d',
                     '....wwwb...',
                     '...ww......'], 1),
            'down': (['..gg...gg..',
                      '.g.ggwgg.g.',
                      'd...wwwb..d',
                      '...ww......'], 1)},
    'mid': {'up': (['d.....d.',
                    'gg...g..',
                    '.ggwgg..',
                    '...wwb..',
                    '..w.....'], 2),
            'mid': (['.gg...gg.',
                     'd..gwg..d',
                     '...wwb...',
                     '..w......'], 1),
            'down': (['..g...g..',
                      '.g.gwg.g.',
                      'd..wwb..d',
                      '..w......'], 1)},
    'far': {'up': (['d...d', '.g.g.', '..g..'], 2), 'mid': (['.g.g.', 'd.g.d'], 1), 'down': (['.ggg.', 'd...d'], 0)},
}


def gulls(im, P, p):
    """Each gull beats twice to rise, glides, and settles back to its place beside the rail, on its own time."""
    for kind, x, y, lag, colour in P['gulls']:
        q = (p + lag) % BEATS
        pose = (['up', 'up', 'mid', 'mid', 'down', 'down', 'mid', 'mid'] * 2)[q] if q < 16 else 'mid'
        rows, mid = GULLS[kind][pose]
        rise = int(round((2 if kind != 'big' else 3) * float(ease(q / 14) - ease((q - 17) / 14))))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    dot(im, x + i - len(row) // 2, y - rise + j - mid, GULL[colour][ch])


# ---- composing

_STILL, FOOT = {}, {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        ship, cover = look(P)
        FOOT[art] = [int(np.nonzero(cover[:, x])[0].max()) if cover[:, x].any() else N for x in range(N)]
        _STILL[art] = sky(P), shore(P), (ship, cover)
    return _STILL[art]


def frame_at(p, art, birds=True):
    P = PLAN[art]
    above, (land, on, lamps), (ship, cover) = still(art)
    h = P['hor']
    im = above.copy()
    im[on] = land[on]
    glow = {}
    for x, y, when in lamps:
        fixed = when == 0 or (not art and y < 30 and x <= 56)         # none changes beside the clock
        g = 1.0 if fixed and when % 2 == 0 else 0.0 if fixed else evening(p, when)
        glow[x, y] = g
        if g > 0:
            c = colours('wa_ferry_lamp', np.array(1.2 + 6.6 * g if y < h - 1 else 8.0))
            im[y, x] = im[y, x] * (1 - min(1, 2 * g)) + c * min(1, 2 * g)
    sea = YY >= h
    s = bay(P, p)
    for x in range(N):                                                # the towers' dark reflection, broken by ripples
        tall = int(on[:h, x].sum())
        for j in range(min(N - h, int(tall * 0.62) + 1)):
            s[h + j, x] -= 2.6 * (1 - 0.6 * j / (tall * 0.62 + 1))
    im[sea] = colours('wa_ferry_bay', whole(s, 1.5))[sea]
    for (x, y), g in glow.items():                                    # their lights on the water: short level dashes
        row = h + int(round((h - 1 - y) * 0.62))
        if g <= 0 or row % 2 or cover[max(0, row - 2):row + 3, max(0, x - 3):x + 5].any() or _hash(x, row, 9) < 0.35:
            continue
        sway = int(round(0.8 * math.sin(2 * math.pi * (p / BEATS * 2 + row * 0.21))))
        for i in (0, 1):
            dot(im, x + sway + i, row, colours('wa_ferry_lamp', np.array(4.8)), 0.62 * g)
    # the ferry's broken reflection, each column turned over at her own waterline and pressed shorter: rows in pairs,
    # shifted a pixel as the ripples pass
    trail = np.clip(wake(P, p), 0, 1)
    for x in range(N):
        foot = FOOT[art][x]
        for y in range(foot + 1, N):
            q = x + int(round(1.1 * math.sin(2 * math.pi * (y // 2 * 0.31 + p * 2 / BEATS))))
            if not 0 <= q < N or not cover[:, q].any():
                continue
            src = FOOT[art][q] + 1 - int(round((y - foot) * 1.5))
            if src < 0 or not cover[src, q]:
                continue
            c = np.mean([ship[src, i] for i in (q - 1, q, q + 1) if 0 <= i < N and cover[src, i]], axis=0)
            warm = c[0] - c[2] > 45 and c[0] > 200
            a = (0.8 if warm else 0.5) * (1 if (y - foot) % 2 else 0.4) * (0.35 if _hash(q // 5, y, 5) > 0.74 else 1)
            a = a * (1 - 0.35 * (y - foot) / 14) * (1 - ease(2.5 * trail[y, x]))
            c = colours('wa_ferry_lamp', np.array(5.4)) if warm else c
            im[y, x] = im[y, x] * (1 - a) + (c * (0.95 if warm else 0.5) + arr('#24246A') * (0.05 if warm else 0.5)) * a
    a = whole(trail, 5)[..., None]
    im = im * (1 - 0.85 * a) + arr('#F6E8F0') * 0.85 * a
    im = np.where(cover[..., None] > 0, ship, im)
    if birds:
        gulls(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'crossing')


if __name__ == '__main__':
    assert all(pk.contrast(rgb(t), rgb(hexc(c))) >= 4.5 for t in TEXT for c in sky(PLAN[False])[4:26, 17:46].reshape(-1, 3))
    skies = {'dusk': [(y, pk.shade('wa_ferry_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
