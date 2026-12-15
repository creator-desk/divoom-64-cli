"""stone-fence-lane: Stone Fence Lane, for the Kentucky series.

The picture. Evening near Lexington. A narrow earth lane with grass down its middle runs in from the bottom between two old
dry-stone fences, bends to the right and goes over a soft rise. The left-hand fence stands near us with the sun on it: flat grey
limestone slabs in uneven courses, and along the top the leaning row of stones on edge that marks a Kentucky rock fence. The
right-hand one is in its own blue shade. Two tall sycamores lean over the lane, olive-plated below and cream-white above, and the
low sun comes through them in long gold bars.

The story, once a loop (48 frames at 200 ms). Frame 0: a red cardinal sits on the near fence. It sings, stops, and sings again,
hops twice along the coping, flies over the lane to the other fence, turns and answers itself, and flies home. Sycamore seeds
drift down, a gust goes through the leaves, and the bars of sun slide along the lane and back.

The face. The same lane with a lower horizon; the clock and the date sit on open evening sky between the two trees, and nothing
at x 10-54 above row 28 changes.

How it is made.
- look(): the lane, its bend and its rise in metres, seen by one small camera; scene() turns that into materials, tones and places.
- near_fence(): the near part of each fence laid by hand (LAID, EDGE) along the same perspective, so that its slabs stay whole.
- limb() and leaves(): sycamore trunks with plates of old bark, and crowns of ragged tufts.
- sunlit(): bars of low sun laid out in metres, so that they slant and narrow with the lane and can slide.
- ky_lane_sky is an evening sky, mauve to gold, safe behind the series' day text pair from step 2 up.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stone-fence-lane'
FRAMES, SPEED = 48, 200
META = {"title": "Stone Fence Lane", "category": "nature",
        "description": "Evening sun lies in gold bars across a Kentucky lane between old dry-stone fences and tall pale sycamores, "
                       "and a red cardinal sings on the wall. #kentucky #cardinal #pixelart"}
# the series' day pair, dark on pale: an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # this lane's evening sky: dusty mauve (0-2), rose-apricot (3-5), gold (6-8), the sun's side (9-10)
    'ky_lane_sky': pk.make_ramp(['#8878AC', '#B48CAA', '#E09E8C', '#F8BC78', '#FFD684', '#FFEFB4']),
    # bluegrass: blue shade (0-2), blue-green (3-5), fresh green (6-7), low sun on it (8-10)
    'ky_grass': pk.make_ramp(['#082A3C', '#0E4A54', '#1C7264', '#3E9C6C', '#8CC676', '#EEF0A4']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # this lane's own: pale packed earth, blue-green shade (0-3) through rose-tan (4-6) to evening gold (7-10)
    'ky_lane_track': pk.make_ramp(['#2C4460', '#5C6678', '#97827E', '#CE9C74', '#F6C678', '#FFE8A8']),
    # grey limestone slabs: slate shade (0-2), plain grey (3-6), cream where the low sun strikes (7-10)
    'ky_lane_slab': pk.make_ramp(['#1E2640', '#44506C', '#78808E', '#AAA8A0', '#DCCDA6', '#FFEFC0']),
    # sycamore bark: slate (0-1), grey-olive plates (2-5), cream (6-8), sunlit white (9-10)
    'ky_lane_bark': pk.make_ramp(['#343E50', '#625F58', '#8E8A68', '#C0BA98', '#EADFC0', '#FFF9E2']),
    # the cardinal: wine shade to scarlet
    'ky_lane_red': pk.make_ramp(['#4A1028', '#8C1428', '#CC1C28', '#EC3428', '#FF6A48', '#FFA878']),
})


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name == 'ky_lane_sky' else 2))[on]


def sky(T, stops, warm):
    """The evening sky: stops of (row, step of ky_lane_sky); warm: (x, row, reach, lift) round the sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    T.put(YY < N, 'ky_lane_sky', whole(np.clip(s, 0, 9.4), 4))


def ridge(T, line, step, rag, seed, gold=None, name='ky_hill'):
    """One hazy far ridge, paler toward its foot; rag: the depth of its rounded tree crowns; gold: the sun's column, where
    its crest is warmest."""
    top = np.round(curve(line, XX) - rag * np.abs(np.sin(XX / 2.7 + 2.6 * vn(XX, 0 * XX, 6, seed))))
    d = YY - top
    s = step + 0.35 * np.clip(d, 0, 8)
    if gold is not None:
        s = s + 1.6 * np.exp(-((XX - gold) / 15) ** 2)
    T.put(d >= 0, name, whole(s, 2))




# ---- the lane and its two fences, laid out in metres and seen by one small camera

NONE, FIELD, VERGE, TRACK, FACE, COPE = range(6)
HALF, THICK, HIGH = 1.95, 0.55, 1.25    # from the middle of the lane to a fence's face; how thick a fence is; its height to the coping
SS = 4                                # samples a side in each pixel
# the courses of slabs, from the ground up: each one's foot, never two neighbours alike
COURSES = [0.0, 0.26, 0.42, 0.66, 0.82, 1.04, HIGH]


def cells(u, seed, short, long):
    """Cut a line into pieces of unlike length: for each u, the piece's number, its start and its length."""
    rng = np.random.RandomState(seed)
    ends = np.cumsum(np.concatenate([[-2.0], rng.uniform(short, long, 400)]))
    i = np.clip(np.searchsorted(ends, u, side='right') - 1, 0, len(ends) - 2)
    return i, ends[i], ends[i + 1] - ends[i]


def look(C):
    """What each sample of the picture sees. C: the camera and the lane: where the lane runs to (cx), the horizon's row (hor),
    the lens (lens), the eye's height (eye), the lane's bend (bend: where it starts, how fast) and its rise (rise: start, top, height)."""
    g = (np.arange(N * SS) + 0.5) / SS - 0.5
    x, r = np.meshgrid(g, g)
    mat = np.zeros(x.shape, int)
    zz, off, up = np.zeros(x.shape), np.zeros(x.shape), np.zeros(x.shape)
    for z in np.geomspace(90, 1.6, 900):                 # far to near, so that the nearest thing is what stays
        X, Y = (x - C['cx']) * z / C['lens'], C['eye'] - (r - C['hor']) * z / C['lens']
        mid = C['bend'][1] * max(0, z - C['bend'][0]) ** 2 - C['aside']
        a, b, top = C['rise']
        ground = top * math.sin(math.pi / 2 * min(2, max(0, (z - a) / (b - a))))
        o, h = X - mid, Y - ground
        n, start, wide = cells(z - 0.30 * (h - HIGH), 7, 0.24, 0.40)
        tall = HIGH + 0.27 + 0.16 * _hash(n, 3, 5)
        tall = np.where(z < C['near'], HIGH, tall)          # that coping is laid by hand, in near_fence()
        wall = (np.abs(o) >= HALF) & (np.abs(o) < HALF + THICK) & (h >= 0) & (h < tall)
        under = h < 0
        edge = np.abs(o) > HALF - C['verge'] * (0.6 + 0.9 * vn(z * 5.0 + 0 * o, o * 0, 1.0, 77))              # ragged grass at the walls' feet
        crown = (z < 14) & (np.abs(o) < 0.10 + 0.16 * vn(o * 7.0, z * 3.2 + 0 * o, 1.0, 71))                  # and between the wheel tracks
        mat = np.where(under, np.where(np.abs(o) > HALF, FIELD, np.where(edge | crown, VERGE, TRACK)), mat)
        mat = np.where(wall, np.where(h < HIGH, FACE, COPE), mat)
        new = under | wall
        zz, off, up = np.where(new, z, zz), np.where(new, o, off), np.where(new, h, up)
    return mat, zz, off, up


def slabs(z, h, side):
    """The tone of a dry-stone face: flat slabs in uneven wandering courses, every joint broken, each slab one
    flat tone. For the far part of a fence and the one in shade; near_fence() draws the part that shows its craft."""
    v = h + 0.030 * np.sin(1.9 * z + side) + 0.018 * np.sin(5.3 * z)
    k = np.clip(np.searchsorted(COURSES, v, side='right') - 1, 0, len(COURSES) - 2)
    n, start, wide = np.zeros(z.shape, int), np.zeros(z.shape), np.ones(z.shape)
    for i in range(len(COURSES) - 1):
        on = k == i
        n[on], start[on], wide[on] = cells(z[on], 20 + i + (50 if side > 0 else 0), 0.34, 0.95)
    tone = 3.4 * (_hash(n, k, 3 + side) - 0.5)
    return (0.55 if side > 0 else 0.7) * tone


def copes(z, h, side, px):
    """The coping: flat stones set on edge, all leaning one way, one pale, the next darker, a seam between."""
    n, start, wide = cells(z - 0.30 * (h - HIGH), 7, 0.24, 0.40)
    t = (z - 0.30 * (h - HIGH) - start) / wide
    return np.where((t < 0.30) & (px > 5), -3.0, 1.6 * (_hash(n, 2, 11) - 0.4))


def scene(C):
    """Everything on the ground as pixels: the material, its tone in shade, its distance, and where the low sun reaches it
    from (the place along the lane its ray passed the right-hand fence, and how high)."""
    mat, z, o, h = look(C)
    px = C['lens'] / np.maximum(z, 0.5)
    tone = np.zeros(z.shape)
    left, right = (mat == FACE) & (o < 0), (mat == FACE) & (o > 0)
    tone[left], tone[right] = slabs(z[left], h[left], -1), slabs(z[right], h[right], 1)
    on = mat == COPE
    tone[on] = copes(z[on], h[on], 1, px[on])
    on = mat == TRACK
    tone[on] = (1.5 * (vn(o * 2.6, z * 1.1, 1.0, 31) - 0.5) - 0.9 * np.exp(-((np.abs(o) - 0.75) / 0.22) ** 2))[on]
    on = (mat == FIELD) | (mat == VERGE)
    tone[on] = (1.8 * (vn(o * 1.6, z * 0.5, 1.0, 37) - 0.5))[on]
    tone = np.where(((mat == FACE) | (mat == COPE)) & (z > C['near']), 0.5 * tone, tone)         # far stones only just differ
    f = lambda a: a.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N, N, SS * SS)
    m = f(mat)
    count = np.stack([(m == i).sum(-1) for i in range(6)], -1)
    best = count.argmax(-1)
    own = m == best[..., None]
    mean = lambda a: (f(a) * own).sum(-1) / own.sum(-1)
    crisp = np.nanmedian(np.where(own, f(tone), np.nan), -1)                    # slabs stay whole: no half tones on them
    return near_fence(C, near_fence(C, (best, np.where((best == FACE) | (best == COPE), crisp, mean(tone)), mean(z), mean(o), mean(h)), True), False)


# The near part of each fence, laid by hand. LAID: for the left-hand fence (True) and the right-hand one, seen from its near end:
# from which column, then its courses from the top down, each with its depth (shares of the face), the columns where one slab ends
# and the next begins, and the slabs' tones. No joint stands over another, and farther off the courses are fewer, or they would
# shrink to stripes.
LAID = {
    True: [(0, [(0.16, [7], [0.8, -0.8, 0.4]), (0.24, [3, 11], [-1.4, 1.2, -0.2]), (0.15, [9], [0.2, -1.2, 1.0]), (0.25, [4, 12], [1.2, -0.6, 0.8]),
                (0.20, [8], [-0.4, 1.0, 0.0])]),
           (14, [(0.36, [19, 25], [1.0, -1.0, 0.6]), (0.27, [16, 22], [-1.2, 0.8, -0.6]), (0.37, [20, 24], [-0.2, 1.0, 0.0])])],
    False: [(0, [(0.22, [4], [0.6, -0.8, 0.4]), (0.30, [2, 7], [-0.8, 0.8, -0.2]), (0.18, [5], [0.6, -0.6, 0.6]), (0.30, [3], [-0.4, 0.8, 0.0])]),
            (8, [(0.5, [11], [0.6, -0.4]), (0.5, [10], [-0.4, 0.4])])],
}
# the coping stones from the near end on: how wide, how far each stands above the next ones (rows), its tone
EDGE = [(4, 1, 0.6), (3, 0, -0.8), (4, 1, 1.2), (3, 0, 0.2), (3, 1, -0.6), (4, 0, 0.8), (3, 1, 1.4), (3, 0, -0.4), (3, 0, 0.6), (2, 1, 1.0),
        (3, 0, 0.0), (2, 0, 1.0)]


# The face has its own walls: fewer, larger slabs, in courses that fall only gently toward us. For each fence: the row its courses
# are counted from at the near end, how many rows they rise a column, and the courses from the top down: rows deep (the last one is
# the dark joint), then the slabs from the near end on: the column each ends at, its tone, whether the joint below it shows.
WALL = {
    True: dict(row=47, rise=0.16, courses=[
        (4, [(6, 0.8, 1), (14, -0.8, 1), (20, 1.0, 1), (27, 0.2, 1)]), (3, [(3, -0.8, 1), (11, 1.4, 1), (17, 0.0, 1), (23, 1.0, 0), (27, -0.4, 1)]),
        (3, [(4, 1.0, 1), (12, 0.0, 1), (19, -0.8, 1), (27, 0.8, 1)]), (4, [(8, -0.6, 1), (15, 0.6, 1), (27, 0.0, 0)]),
        (3, [(5, 1.4, 1), (12, -0.2, 1), (27, 0.4, 1)]), (4, [(9, 0.2, 1), (27, 0.8, 1)])]),
    False: dict(row=40, rise=0.20, courses=[
        (4, [(5, 0, 1), (11, 1, 1), (17, 0, 1)]), (4, [(4, 1, 1), (8, 0, 1), (13, 1, 1), (17, 0, 0)]), (3, [(6, 0, 1), (11, 1, 0), (17, 0, 1)]),
        (4, [(3, 1, 0), (9, 0, 1), (17, 1, 1)]), (4, [(7, 1, 1), (17, 0, 0)]), (4, [(4, 0, 0), (17, 1, 1)]), (4, [(6, 1, 1), (17, 0, 1)])]),
}


def laid_stone(left, k, y):
    """The tone of the face's wall k columns from its near end, at row y."""
    w = WALL[left]
    at = y - (w['row'] - int(round(k * w['rise'])))
    for i, (deep, stones) in enumerate(w['courses']):
        if at < deep or i == len(w['courses']) - 1:
            break
        at -= deep
    end, tone, below = [q for q in stones if k < q[0] or q is stones[-1]][0]
    if (below and at == deep - 1) or (k == end - 1 and end < stones[-1][0]):
        return -2.6 if left else -1.7 if k < 11 else -0.8
    return tone if left else 1.6 * tone - 0.3


def near_fence(C, got, left):
    """Lay the near part of a fence over scene()'s pixels: flat slabs with a dark seam below and at one end, and on top the leaning
    row of stones on edge."""
    mat, tone, z, o, h = got
    reach = HALF + (C['aside'] if left else -C['aside'])
    edges = np.concatenate([[0], np.cumsum([c[0] for c in EDGE])])
    for k in range(N):
        x = k if left else N - 1 - k
        d = C['lens'] * reach / max(abs(C['cx'] - x), 1)
        if d >= C['near']:
            break

        def row(y):
            return C['hor'] + (C['eye'] - y) * C['lens'] / d
        head, foot = row(HIGH), row(0)
        laid = [c for start, c in LAID[left] if k >= start][-1]
        for y in range(int(round(head)), min(N, int(round(foot)))):
            if mat[y, x] not in (FACE, COPE) and y > foot - 2:
                continue
            t = (y + 0.5 - head) / (foot - head)
            at = 0
            for c, (deep, ends, tones) in enumerate(laid):
                if t <= at + deep or c == len(laid) - 1:
                    break
                at += deep
            b = int(round(head + (at + deep) * (foot - head)))
            s = tones[sum(k >= e for e in ends)]
            if (y == b - 1 and k % 13 != 4) or (k in ends and k < 18):
                s = (-2.4 if k < 16 else -1.6) if left else -0.9
            if C['laid']:
                s = laid_stone(left, k, y)
            mat[y, x], tone[y, x], z[y, x], o[y, x], h[y, x] = FACE, s, d, (-HALF if left else HALF), (1 - t) * HIGH
        rise = 0.34 * C['lens'] / d
        top = int(round(head))
        for up in range(1, int(round(rise)) + 2):
            u = k + (-up * 0.34 + 1.5 if left else up * 0.34)           # they all lean the same way
            i = int(np.clip(np.searchsorted(edges, u, side='right') - 1, 0, len(EDGE) - 1))
            if up > int(round(rise)) + EDGE[i][1] - (1 if rise < 4 else 0) or top - up < 0:
                continue
            s = (-2.6 if left else -1.6) if u - edges[i] < 1 else EDGE[i][2] + (0.8 if u - edges[i] >= EDGE[i][0] - 1 else 0)
            mat[top - up, x], tone[top - up, x], z[top - up, x], h[top - up, x] = COPE, s, d, HIGH + 0.1
            o[top - up, x] = -HALF if left else HALF
    return got


# ---- sycamores

def limb(T, pts, seed, plates, hidden):
    """One trunk or limb through points (x, row, width): a rounded cream shaft lit from the right, with grey-olive plates of
    old bark still on it. plates: how much of it they cover at its foot and its tip (two numbers, or one). hidden: what stands in front."""
    P = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))])
    t = np.linspace(0, d[-1], int(d[-1] * 6) + 2)
    px, py, pw = (curve(list(zip(d, P[:, i])), t) for i in range(3))
    far = np.hypot(XX[..., None] - px, YY[..., None] - py) - pw / 2
    i = far.argmin(-1)
    on = np.take_along_axis(far, i[..., None], -1)[..., 0] <= 0.0
    tx, ty = np.gradient(px), np.gradient(py)
    q = np.hypot(tx, ty)
    nx, ny = (-ty / q)[i], (tx / q)[i]
    nx, ny = np.where(nx < 0, -nx, nx), np.where(nx < 0, -ny, ny)
    s = ((XX - px[i]) * nx + (YY - py[i]) * ny) / (pw[i] / 2 + 0.3)           # -1 shaded side .. 1 sunlit side
    along = t[i] / d[-1]
    cover = plates[0] + (plates[1] - plates[0]) * along if isinstance(plates, tuple) else plates
    old = vn(XX + 0.4 * YY, 0.62 * YY, 2.3, seed) + 0.25 * (vn(XX, YY, 1.3, seed + 1) - 0.5) < cover
    step = np.where(old, 3.6 + 1.6 * s, 7.3 + 2.2 * s) - 1.8 * (s < -0.45)
    T.put(on & ~hidden, 'ky_lane_bark', whole(np.clip(step, 1.6, 9.6)))


def leaves(T, tufts, seed, hidden, high=8.6):
    """Overlapping ragged tufts of new leaf: (x, row, radius, tone), far ones first. Each is lit on its upper right."""
    for n, (x, y, q, tone) in enumerate(tufts):
        a = np.arctan2(YY - y, XX - x)
        d = np.hypot(XX - x, (YY - y) * 1.3) / (q * (1 + 0.7 * (vn(4 + 4 * np.cos(a), 4 + 4 * np.sin(a), 1.0, seed + n) - 0.5)))
        light = 0.62 * (XX - x) / q - 0.8 * (YY - y) / q
        s = tone + 1.7 * light + 1.6 * (vn(XX, YY, 1.6, seed + 41 + n) - 0.5)
        T.put((d <= 1) & ~hidden, 'ky_leaf', whole(np.clip(s, 1, high)))


# ---- the cardinal

# Drawn by hand, facing right. R red, L the lighter breast, W wing, K mask, B bill, T tail, F leg. Perched, the legs stand on the
# last row but one and the tail's end hangs below them.
BIRD = {
    'sit': ['...LR....',
            '....RRR..',
            '....RRKBB',
            '...RRRKB.',
            '..WWRLLL.',
            '.WWWRLLL.',
            '.TWWRLL..',
            'TT..F.F..',
            'T........'],
    'sing': ['...LR....',
             '....RRKBB',
             '....RRK..',
             '....RRRB.',
             '...RRRLL.',
             '..WWRLLL.',
             '.WWWRLLL.',
             '.TWWRLL..',
             'TT..F.F..',
             'T........'],
    'crouch': ['.........',
               '...LR....',
               '....RRR..',
               '....RRKBB',
               '..WWRRKB.',
               '.WWWRLLL.',
               'TTWWRLL..',
               'T...F.F..',
               '.........'],
    'hop': ['...LR....',
            '....RRR..',
            '....RRKBB',
            '..WWRRKB.',
            '.WWWRLLL.',
            'TWWWRLL..',
            'T...F....',
            '.........',
            '.........'],
    'up': ['..WW......',
           '..WWW..L..',
           '...WW.RRK.',
           'TTRRRRRRKB',
           '...RRLL...'],
    'down': ['.......L..',
             '......RRK.',
             'TTRRRRRRKB',
             '...WWRL...',
             '..WWW.....',
             '..WW......'],
}
RED = dict(R=('ky_lane_red', 5), L=('ky_lane_red', 7.4), W=('ky_lane_red', 3), T=('ky_lane_red', 3), K=('ky_lane_red', -1),
           F=('ky_lane_red', 0.4))
MASK, BILL = '#1C1220', '#F89A2C'


def bird(im, pose, x, foot, flip=False):
    rows = BIRD[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            X, Y = x + i, foot - len(rows) + 1 + j
            if ch != '.' and 0 <= X < N and 0 <= Y < N:
                im[Y, X] = rgb(MASK) if ch == 'K' else rgb(BILL) if ch == 'B' else colours(RED[ch][0], np.array(RED[ch][1]))


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.6), (8, 4.0), (17, 5.8), (27, 7.8)], warm=(46, 24, 20, 0.8),
        ridges=[('ky_hill', [(0, 24.6), (9, 25.4), (22, 26.6), (34, 24.6), (46, 26.2), (64, 25)], 6.0, 0.4, 30),
                ('ky_grass', [(0, 28.8), (11, 26.6), (24, 28.4), (33, 29), (44, 27), (64, 29)], 4.6, 0.5, 31)], hedge=30.4,
        cam=dict(cx=42, hor=31, lens=50, eye=1.88, aside=0.6, bend=(8, 0.02), rise=(9, 24, 1.7), verge=0.4, near=8, laid=False),
        bars=[(4.3, 5.5), (7.6, 10.4), (14.5, 40)],
        behind=[(4, 8, 9, 3.0), (16, 5, 9, 3.2), (27, 2, 7, 3.4), (8, 18, 6, 3.2), (40, 1, 7, 3.0), (50, 4, 9, 2.8), (61, 8, 8, 2.8), (62, 20, 6, 2.8), (55, 10.5, 3.4, 3.4)],
        limbs=[[(20, 24, 2.6), (14, 15, 2.2), (7, 8, 1.6), (2, 4, 1.2)], [(16.5, 38, 5.4), (18.5, 27, 4.4), (22, 15, 3.4), (25, 5, 2.6), (27, -2, 2)],
               [(52.5, 20, 4.4), (58, 10, 3.4), (64, 4, 2.6)], [(50, 15, 4.4), (42, 8, 3.4), (34, 3.5, 2.4), (29, 1, 1.6)],
               [(58, 42, 11), (55.5, 30, 8.6), (51.5, 17, 7), (49, 6, 5.4), (48, -3, 4.4)]],
        front=[(2, 12, 5, 5.2), (11, 11, 4, 5.6), (17, 8, 4.4, 5.4), (30, 4, 4.6, 5.8), (37, 2, 4, 5.8), (4, 22, 4, 5), (44, 4, 3.6, 5.6),
               (57, 5, 4.4, 5.6), (62, 13, 4.4, 5.8), (60, 24, 3.6, 5.2), (21, 1, 4, 5.8)],
        far_perch=54, perch=6, over=22,
        seeds=[(40, 14, 2, 0.6, 1.1), (33, 22, 10, 0.5, 1.0), (47, 27, 16, 0.6, 1.0), (26, 18, 21, 0.5, 1.1)]),
}
PLAN[False] = dict(
    sky=[(0, 2.2), (12, 3.5), (24, 5.3), (36, 7.8)], warm=(46, 34, 20, 0.8),
    ridges=[('ky_hill', [(0, 35), (14, 35), (27, 35.8), (39, 34.7), (52, 35.4), (64, 35)], 6.0, 0.4, 30),
                ('ky_grass', [(0, 37), (14, 37.6), (25, 35.6), (36, 37.8), (48, 35.8), (64, 37)], 4.6, 0.5, 31)], hedge=39.4,
    cam=dict(cx=41, hor=40, lens=43, eye=1.88, aside=0.6, bend=(8, 0.02), rise=(9, 24, 1.7), verge=0.4, near=8, laid=True),
    bars=[(4.6, 5.9), (7.8, 10.6), (14.5, 40)],
    behind=[(4, 14, 5, 3.0), (2, 22, 6, 3.0), (6, 31, 7, 3.2), (8, 35, 5, 2.8), (1, 35, 5, 2.8), (15, 31, 6.4, 3.0), (22, 32, 5, 3.2),
            (62, 3, 6.4, 2.8), (62, 13, 6, 2.8), (62, 25, 6, 2.8)],
    limbs=[[(15, 35, 2), (9, 29.6, 1.8), (4, 25, 1.4), (2, 16, 1.2)], [(15.2, 47, 4.6), (15.8, 38, 3.8), (17.6, 31, 2.6), (19.4, 28, 1.8)],
           [(60, 33, 4), (53, 30, 2.8), (46, 30.4, 2.2), (41, 33.4, 1.4)], [(60, 54, 12), (59.6, 38, 8.6), (58.8, 22, 6.6), (59.6, 8, 5.4), (61, -3, 4.6)]],
    front=[(3, 10, 4.4, 5.4), (6, 19, 3.8, 5.6), (2, 27, 4.6, 5.2), (9, 29.8, 4, 5.8), (12.4, 32, 2.4, 5.2), (24, 32.2, 3.4, 5.6), (18.6, 28.4, 3.6, 5.4),
           (41, 33.4, 3, 5.6), (46, 32.2, 2.4, 5.0), (37.6, 32.6, 2, 6.0),
           (62, 9, 4, 5.6), (63, 30, 4.4, 5.6), (59, 1, 4, 5.8)],
    far_perch=54, perch=6, over=34,
    seeds=[(40, 31, 4, 0.55, 0.9), (30, 36, 13, 0.6, 0.8), (48, 34, 20, 0.5, 0.9)])

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S = Tones()
        sky(S, P['sky'], P['warm'])
        for name, line, step, rag, seed in P['ridges']:
            ridge(S, line, step, rag, seed, P['warm'][0], name)
        top = P['hedge'] - 3.6 * vn(XX, 0 * XX, 5.0, 90) - 1.4 * vn(XX, 0 * XX, 2.2, 91)     # the trees along the far side of the fields
        S.put(YY >= np.round(top), 'ky_leaf', whole(np.clip(5.6 - 1.0 * (YY - top) + 1.2 * (vn(XX, YY, 1.8, 92) - 0.5), 2.4, 6)))
        _STILL[art] = (S, scene(P['cam']))
    return _STILL[art]


def sunlit(P, z, o, h, sway):
    """How much of the low sun reaches each pixel, 0..1: it comes in gold bars between the trees."""
    q = z + (HALF - o) * 0.42 + sway + 0.5 * h
    q = q * (1 + 0.10 * (vn(o * 1.3, z * 1.2, 1.0, 61) - 0.5))
    out = np.zeros(z.shape)
    for a, b in P['bars']:
        soft = 0.10 * a ** 0.6
        out = np.maximum(out, ease((q - a) / soft + 0.5) * ease((b - q) / soft + 0.5))
    fleck = vn(o * 2.4 + 0.5 * sway, (z + sway) * 3.2, 1.0, 83)
    return np.maximum(out, 0.75 * ease((fleck - 0.76) / 0.10) * (z < 6))


def perch(art, x):
    """The row a bird's feet take on the coping under column x."""
    mat, _, z, _, _ = still(art)[1]
    return int(np.nonzero((mat[:, x] == COPE) & (z[:, x] < PLAN[art]['cam']['near']))[0][0]) - 1


def flight(art, a, b, n):
    """n poses on the wing from one perch to another (columns), in an arc that clears both fences."""
    y0, y1, top = perch(art, a), perch(art, b), PLAN[art]['over']
    out = []
    for i in range(1, n + 1):
        t = i / (n + 1)
        y = y0 + (y1 - y0) * t
        y = y + 4 * t * (1 - t) * (top - (y0 + y1) / 2)
        out.append(('up' if i % 2 else 'down', int(round(a + (b - a) * t)) - 4, int(round(y)), b < a))
    return out


def song(art):
    """Where the cardinal is at each pose of the loop: (drawing, left column, foot's row, facing left)."""
    P = PLAN[art]
    a, c, far = P['perch'], P['perch'] + 8, P['far_perch']

    def on(pose, x, left=False):
        return pose, x - 4, perch(art, x) + 1, left
    out = [on('sit', a)] * 2 + [on('sing', a)] * 2 + [on('sit', a)] + [on('sing', a)] * 2 + [on('sit', a)] * 2
    for x in (a + 4, c):
        out += [('hop', x - 6, min(perch(art, x), perch(art, x - 4)) + 1, False), on('sit', x)]
    out += [on('crouch', c)] + flight(art, c, far, 5) + [on('sit', far)] * 2 + [on('sit', far, True)] + [on('sing', far, True)] * 2
    out += [on('crouch', far, True)] + flight(art, far, a, 6) + [on('sit', a, True)]
    assert len(out) == BEATS, len(out)
    return out


def frame_at(p, art):
    P = PLAN[art]
    S, (mat, tone, z, o, h) = still(art)
    im = np.zeros((N, N, 3))
    S.lay(im)
    T = Tones()
    sun = sunlit(P, z, o, h, 0.28 * math.sin(2 * math.pi * p / BEATS))
    haze = np.clip((z - 8) / 30, 0, 1)
    T.put(mat == FIELD, 'ky_grass', whole(np.clip(6.6 + tone + 1.0 * haze, 1, 9)))
    T.put(mat == VERGE, 'ky_grass', whole(np.clip(3.2 + 0.6 * tone + 3.6 * sun, 1, 9)))
    T.put(mat == TRACK, 'ky_lane_track', whole(np.clip(2.4 + 0.7 * tone + 4.9 * sun, 0, 9)))
    lit = (mat == FACE) & (o < 0)
    T.put(lit, 'ky_lane_slab', whole(np.clip(5.2 + tone + 2.2 * sun + haze, 0, 9.4)))
    T.put((mat == FACE) & (o > 0), 'ky_lane_slab', whole(np.clip(2.6 + 0.8 * tone + haze, 0, 9)))
    T.put((mat == COPE) & (o < 0), 'ky_lane_slab', whole(np.clip(6.6 + tone + 1.6 * sun, 0, 9.6)))
    T.put((mat == COPE) & (o > 0), 'ky_lane_slab', whole(np.clip(4.6 + tone, 0, 9.6)))
    T.lay(im)
    if art not in _TREES:
        _TREES[art] = trees(P, mat, z)
    _TREES[art].lay(im, breeze(p, art), ('ky_leaf',))
    for x, y, start, dx, dy in P['seeds']:               # the sycamores' seeds, drifting down
        t = p - start
        if 0 <= t < 12:
            X, Y = int(round(x - dx * t + 1.2 * math.sin(0.9 * t))), int(round(y + dy * t))
            im[Y, X] = colours('ky_lane_sky', np.array(9.6))
    bird(im, *song(art)[p])
    return im


_TREES = {}


def breeze(p, art):
    """A soft gust through the leaves, one long swell a loop, in half steps; still near the clock on the face."""
    s = whole(0.9 * np.cos(2 * math.pi * ((XX + 0.4 * YY) / 64 - p / BEATS)), 2)
    return s if art else np.where((XX > 8) & (XX < 56) & (YY < 29), 0, s)


def trees(P, mat, z):
    """Both sycamores, with whatever the fences hide of them left out."""
    T = Tones()
    far, near = mat >= VERGE, (mat >= VERGE) & (z < P['cam']['near'] + 0.5)
    leaves(T, P['behind'], 5, near, high=5.0)
    for i, pts in enumerate(P['limbs']):
        w = pts[0][2]
        limb(T, pts, 80 + 3 * i, (0.62, 0.34) if w > 5 else (0.9, 0.6) if w > 3.5 else 0.25, far if pts[0][0] < 30 else near)
    leaves(T, P['front'], 25, near)
    return T


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lane')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ky_lane_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {MASK, BILL} | {hexc(colours(*[RED[c][0], np.array(RED[c][1])])) for c in 'RLWT'}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
