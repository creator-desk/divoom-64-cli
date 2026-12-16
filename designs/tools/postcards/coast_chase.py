"""coast-chase: a coral convertible drifts round a hairpin on a cliff road above a summer sea while a small helicopter keeps pace, on a 64x64 LED panel.

The picture. A still from a chase film that never existed. A pale road bends round a spur of ochre and pink rock, with a low wall of white stones along its edge and stone pines leaning out on both sides. Far below lie a bay of blue and
turquoise, two small sails and a green cape with a village of colour blocks and the same road climbing it in a hairpin. On the road an open two-seater of our own design, 4 m long and 1.7 m wide, slides with its nose turned into the bend and its
tail out, the front wheels turned the other way and pale dust curling from the back ones. A woman drives, her hair streaming; her friend holds on to his hat. A plain white and yellow helicopter follows over the sea.

The view is from outside the bend, 10 m ahead of the car and 4 m up: only from there do the curve of the road, the drop, the sea and the sky all show, and the car is seen from its front corner, where a slide is plainest.

The camera goes round the bend with the car, so the car stays large and well placed in every frame and the loop closes by construction: the rock, the wall, the pines and the dust go round the spur by exactly one lap of their pattern, and the
bay slides past by exactly its own width.

The story, once a loop (48 frames at 200 ms). The car slides; the tail comes in and the dust thins; on the quiet stretch the friend waves at the helicopter, which has levelled out; the tail swings out again, dust flies, and the helicopter banks.

On the face the clear sky holds the text in a light pair; the cliff keeps to the side column and the helicopter flies below row 28. Nothing at x 10-54 above row 28 changes.

Helpers to copy: View, rays, cliff and spur (a bend of road round a spur, seen by a camera that goes round it), Solid (a small z-buffer for faces given in metres), car (a rounded body from a few cross-sections), strip (a far coast that slides
past), umbrella (a stone pine), steady (calms pixels where two movers meet)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'coast-chase'
FRAMES, SPEED = 48, 200
META = {"title": "Coastal Chase", "category": "creative", "description": "A coral convertible drifts round a hairpin high above a blue summer sea, dust curling from its wheels, while a small helicopter keeps pace and the passenger waves. #car #summer #pixelart"}
TEXT = ('#FFFDF0', '#FFEFA6')

pk.register_ramps({
    # summer sky: azure (0-2), clear blue (3-5), pale blue (6-7), cream haze (8-10)
    'fm_coast_sky': pk.make_ramp(['#1C58B0', '#2E7CD2', '#62ACE8', '#AEDCF0', '#F4F4DC']),
    # sea: navy (0-1), ultramarine (2-3), blue (4-5), turquoise (6-8), foam (9-10)
    'fm_coast_sea': pk.make_ramp(['#10307C', '#1A50A8', '#1C7CC4', '#28B8C8', '#86E6D4', '#F2FFF2']),
    # sunlit cliff: plum (0-1), terracotta (2-3), ochre (4-6), apricot (7-8), cream (9-10)
    'fm_coast_ochre': pk.make_ramp(['#5C3458', '#9C5458', '#D08850', '#F0B468', '#FFDC9C', '#FFF2CC']),
    # pink beds: plum (0-1), rose brown (2-4), coral pink (5-7), shell (8-10)
    'fm_coast_rose': pk.make_ramp(['#583460', '#94506C', '#C87468', '#E89A80', '#F8C6A2', '#FFEED8']),
    # the road: violet shade (0-2), mauve sand (3-5), pale sand (6-8), cream (9-10)
    'fm_coast_road': pk.make_ramp(['#5E4C78', '#9080A0', '#C8AEB0', '#EAD2BC', '#FCEED4']),
    # white stones: blue violet shade (0-3), lilac (4-6), white (7-10)
    'fm_coast_white': pk.make_ramp(['#40447C', '#7880B4', '#B8BEDC', '#EEEAEC', '#FFFEF4']),
    # pines and scrub
    'fm_coast_pine': pk.make_ramp(['#0C2E3C', '#145044', '#2C7C48', '#6CAC4C', '#C0D468']),
    'fm_coast_bark': pk.make_ramp(['#3C2438', '#6C4038', '#A06A44', '#D09C60', '#F0D094']),
    # the car's coral paint
    'fm_coast_coral': pk.make_ramp(['#5A1040', '#A42048', '#EE5048', '#FF7858', '#FFA684', '#FFE0B8']),
    'fm_coast_yellow': pk.make_ramp(['#6A3030', '#B05A20', '#EC9818', '#FFC82C', '#FFE468', '#FFF8C8']),
    # cream leather, hats
    'fm_coast_cream': pk.make_ramp(['#6A4A60', '#A8846C', '#DCBC8C', '#F8E4B8', '#FFFAE4']),
    # tyres, glass, shadow
    'fm_coast_dark': pk.make_ramp(['#15163A', '#2A3058', '#4A6488', '#84B4CC', '#D6F2F0']),
    'fm_coast_skin': pk.make_ramp(['#3A1C24', '#703C30', '#A86444', '#DC9C70', '#FFD4AC']),
    'fm_coast_teal': pk.make_ramp(['#0C3C5C', '#14707C', '#24A89C', '#70D8BC', '#D8F8E0']),
    # far hills in haze
    'fm_coast_far': pk.make_ramp(['#3A5CA4', '#5C82C0', '#8CACD6', '#BCD0E4', '#E8E8E4']),
    'fm_coast_dust': pk.make_ramp(['#A88CA4', '#CEB0B0', '#E8D0BC', '#F8E8D0', '#FFF8E8']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0, round_x=None):
    """Smooth value noise in 0..1 on arrays. round_x: it repeats after this many features along x."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / (1.0 if round_x else scale)
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    x1 = x0 + 1
    if round_x:
        x0, x1 = np.mod(x0, round_x), np.mod(x1, round_x)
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


# ---- the bend: a ring of road round a spur, and a camera that goes round it with the car

TURN = 0.90                           # radians the car goes round in one loop; everything on the spur repeats after this
INNER, OUTER = 11.0, 17.2             # metres from the bend's centre to the cliff's foot and to the wall
WALL, THICK = 0.72, 0.50              # the wall's height and thickness
STONES = 8                            # stones in the wall in one loop


class View:
    """A level camera outside the bend that keeps its place beside the car. deg: how far round ahead of the car it is, r: metres from the bend's centre, z: its height; look: degrees turned from straight at the car, outward positive."""

    def __init__(self, deg, r, z, focal, middle, horizon, look):
        a = math.radians(deg)
        self.x, self.y, self.z, self.focal, self.middle, self.horizon = r * math.cos(a), r * math.sin(a), z, focal, middle, horizon
        b = math.atan2(-self.y, 14.2 - self.x) + math.radians(look)
        self.ahead, self.right = (math.cos(b), math.sin(b)), (-math.sin(b), math.cos(b))

    def at(self, x, y, z):
        """(column, row, depth) of a point in metres."""
        dx, dy = np.asarray(x, float) - self.x, np.asarray(y, float) - self.y
        deep = np.maximum(dx * self.ahead[0] + dy * self.ahead[1], 0.05)
        side = dx * self.right[0] + dy * self.right[1]
        return self.middle + self.focal * side / deep, self.horizon + self.focal * (self.z - np.asarray(z, float)) / deep, deep

    def ring(self, r, u, z):
        """The same for a point on the spur: r from the centre, u radians round, from the car."""
        return self.at(r * np.cos(u), r * np.sin(u), z)


SUB = 3


def rays(V):
    """Samples along every ray that may meet the spur, worked out once: the camera does not move against the bend, only the rock does."""
    g = (np.arange(N * SUB) + 0.5) / SUB
    X, Y = np.meshgrid(g, g)
    X, Y = X.ravel(), Y.ravel()
    t = np.concatenate([np.arange(1.2, 14, 0.07), np.arange(14, 40, 0.14)])
    sx, sz = (X - V.middle) / V.focal, (V.horizon - Y) / V.focal
    out = []
    for i in range(0, len(X), 4096):
        s, z = sx[i:i + 4096, None], sz[i:i + 4096, None]
        x = V.x + t * (V.ahead[0] + s * V.right[0])
        y = V.y + t * (V.ahead[1] + s * V.right[1])
        h = V.z + t * z
        r = np.hypot(x, y)
        ok = ((r < INNER + 1.6) & (h > -0.1) & (h < 16)) | ((r > OUTER - 0.1) & (r < OUTER + 9) & (h < WALL + 0.1) & (h > -30)) | ((h <= 0) & (h > -0.4) & (r < OUTER + 0.2))
        a, b = np.nonzero(ok)
        out.append(np.stack([a + i, t[b], r[a, b], np.arctan2(y[a, b], x[a, b]), h[a, b]], 1).astype(np.float32))
    q = np.concatenate(out)
    ray = q[:, 0].astype(int)
    return dict(ray=ray, t=q[:, 1], r=q[:, 2], u=q[:, 3], z=q[:, 4])


# the spur's cliff, by hand: upright folds (share of the lap at the foot, at 10 m up, metres out), crests and hollows by turns
FOLDS = ((0.04, 0.10, 0.75), (0.19, 0.15, -0.55), (0.33, 0.38, 0.45), (0.45, 0.43, -0.25), (0.58, 0.52, 0.95), (0.74, 0.78, -0.65), (0.88, 0.90, 0.10))
LEDGES = ((1.7, 0.30), (3.6, 1.70), (6.4, 0.45), (9.2, 0.5))            # height, how far the rock steps back there; the second is a terrace


def cliff(u, z, step):
    """Metres from the centre to the rock, its tone and its bed, at u radians round and z metres up. step: how deep the terrace is."""
    c = np.mod(u / TURN, 1.0)
    h = np.clip(z / 10.0, 0, 1.4)
    at = np.array([a + (b - a) * h for a, b, _ in FOLDS] + [1 + FOLDS[0][0] + (FOLDS[0][1] - FOLDS[0][0]) * h])
    d = np.array([f[2] for f in FOLDS] + [FOLDS[0][2]])
    c = np.where(c < at[0], c + 1, c)
    i = np.clip((c[None] >= at).sum(0) - 1, 0, len(FOLDS) - 1)
    lo, hi = np.take_along_axis(at, i[None], 0)[0], np.take_along_axis(at, i[None] + 1, 0)[0]
    k = (c - lo) / np.maximum(hi - lo, 1e-3)
    out = d[i] + (d[i + 1] - d[i]) * k
    sun = np.where(d[i + 1] > d[i], -1.0, 1.0) * np.clip(np.abs(d[i + 1] - d[i]), 0, 1.2)
    dip = 0.55 * np.sin(2 * math.pi * (u / TURN + 0.1)) + 0.9 * (vn(u / TURN * 9, 0 * u, 1.0, 3, 9) - 0.5) + 0.35 * d[i]
    bed, back, top = np.zeros_like(u), np.zeros_like(u), np.full_like(u, 9.0)
    for n, (lz, lb) in enumerate(LEDGES):
        e = z - (lz + dip * (0.7 + 0.15 * n))
        bed += e > 0
        back += (step if n == 1 else lb) * (e > 0)
        top = np.where(e > 0, np.minimum(top, e), top)
    # each bed is split into upright blocks of unlike width, each a little in or out of line, with a crack between two
    many = np.array([11, 13, 12, 12, 9])[bed.astype(int)]
    v = (np.mod(u / TURN, 1.0) + 0.006 * z) * many + 0.37 * bed
    b0 = np.floor(v)
    j0, j1 = 0.55 * _hash(np.mod(b0, many), bed, 5), 1 + 0.55 * _hash(np.mod(b0 + 1, many), bed, 5)
    b0 = np.where(v - b0 < j0, b0 - 1, b0)
    j0, j1 = b0 + 0.55 * _hash(np.mod(b0, many), bed, 5), b0 + 1 + 0.55 * _hash(np.mod(b0 + 1, many), bed, 5)
    edge = np.minimum(v - j0, j1 - v) * TURN * INNER / many
    block = _hash(np.mod(b0, many), bed, 6)
    return INNER - 0.16 * z + out - back + 0.36 * (block - 0.5), sun, bed, top, block, edge


def spur(R, p, step_):
    """What every sample of the panel sees of the spur in pose p: material, ramp step and depth."""
    run = TURN * p / BEATS
    r, z, u = R['r'], R['z'], R['u'] + run
    rock, sun, bed, top, block, edge = cliff(u, np.maximum(z, 0), step_)
    c = np.mod((u / TURN) * STONES, 1.0)
    high = np.where(c < 0.72, WALL, 0.18)
    rough = 0.9 * (vn(u / TURN * 10, z / 2.6, 1.0, 9, 10) - 0.5)
    hit = np.select([(z >= 0) & (r < rock), (z < 0) & (r < OUTER), (r >= OUTER) & (r < OUTER + THICK) & (z < high), (z < 0) & (r < OUTER + THICK + 0.1 - 0.22 * z + rough)], [1, 4, 5, 7], 0)
    n = N * SUB * N * SUB                                                  # materials: 1 rock, 3 scrub, 4 road, 5 wall, 7 the cliff below the road
    on = np.nonzero(hit)[0]
    first = np.full(n, len(hit))
    np.minimum.at(first, R['ray'][on], on)
    got = first < len(hit)
    j = first[got]
    mat, step, deep = np.zeros(n, int), np.zeros(n), np.full(n, 999.0)
    h, zz, uu, rr = hit[j], z[j], u[j], r[j]
    tone = np.zeros(len(j))
    grain = vn((uu / TURN + 0.02 * zz) * 22, zz / 1.5, 1.0, 21, 22)
    rocky = 4.4 + 1.8 * sun[j] + 2.2 * (block[j] - 0.5) + 0.6 * (grain > 0.74) - 0.8 * (grain < 0.20) - 1.7 * (edge[j] < 0.10) * (vn(uu / TURN * 22, zz / 0.8, 1.0, 23, 22) > 0.25) - 0.4 * (zz < 0.5)
    tone = np.where(h == 1, rocky, tone)
    m = h.copy()
    flat = (h == 1) & (top[j] < 0.22)
    tuft = vn(uu / TURN * 9, bed[j] * 3.0, 1.0, 33, 9) > 0.55
    tone = np.where(flat, 7.0, tone)
    m = np.where((h == 1) & (top[j] < 0.55) & tuft, 3, m)
    tone = np.where(m == 3, 3.0 + 4 * np.clip(0.55 - top[j], 0, 0.5), tone)
    # the road: plain and pale, shaded along the cliff's foot, two faint lines where wheels have polished it
    rut = np.abs(np.abs(rr - 14.2) - 0.85) < 0.28
    patch = vn(uu / TURN * 9, rr / 1.1, 1.0, 41, 9)
    tone = np.where(h == 4, 5.0 - 2.1 * (rr < INNER + 1.2 + 0.5 * vn(uu / TURN * 7, 0 * uu, 1.0, 5, 7)) - 0.7 * rut - 0.6 * (patch > 0.74), tone)
    inside = rr < OUTER + 0.12
    cc = np.mod(uu / TURN * STONES, 1.0)
    tone = np.where(h == 5, np.where(zz > WALL - 0.16, 8.0, np.where(inside, 5.8, 7.4)) - 1.6 * (cc > 0.60) * (cc < 0.72), tone)
    tone = np.where((h == 5) & (zz < WALL - 0.10) & ((cc < 0.05) | (cc > 0.68)), 4.0, tone)      # a stone's end
    tone = np.where((h == 5) & (cc >= 0.72), 2.4, tone)
    tone = np.where(h == 7, 5.6 + 2.6 * (vn(uu / TURN * 12, zz / 1.6, 1.0, 51, 12) - 0.5), tone)
    mat[got], step[got], deep[got] = m, tone, R['t'][j]
    bedding = np.zeros(n)
    bedding[got] = bed[j]
    return mat, step, deep, bedding


LOOK = {1: ('fm_coast_ochre', 'fm_coast_rose'), 3: ('fm_coast_pine',), 4: ('fm_coast_road',), 5: ('fm_coast_white',), 7: ('fm_coast_ochre',)}


def lay_spur(im, R, p, terrace):
    """Each pixel takes the one material that covers most of it, at that material's mean step, rounded, so shapes stay crisp and nothing greys."""
    mat, step, deep, bed = spur(R, p, terrace)

    def cells(a):
        return a.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, SUB * SUB)
    mat, step, deep, bed = (cells(a) for a in (mat, step, deep, bed))
    count = np.stack([(mat == i).sum(-1) for i in range(8)], -1)
    best = count.argmax(-1)
    for y, x in zip(*np.nonzero(best == 1)):                               # a lip seen edge-on breaks into single pixels: drop them, or they are battlements
        if 0 < x < N - 2 and y > 0 and best[y - 1, x] == best[y - 1, x + 1] == 0 and best[y, x - 1] == 0 and 0 in (best[y, x + 1], best[y, x + 2]):
            best[y, x:x + 2] = 0
    on = (mat == best[..., None])
    mean = (step * on).sum(-1) / on.sum(-1)
    pink = ((np.mod(bed, 2) == 1) & on).sum(-1) * 2 > on.sum(-1)
    for i, names in LOOK.items():
        for n, name in enumerate(names):
            here = (best == i) & ((pink == bool(n)) if len(names) > 1 else True)
            im[here] = colours(name, np.round(mean))[here]
    return np.where(best > 0, np.median(deep, -1), 999.0)


# ---- the car, in metres: s forward, t toward us, z up

class Solid:
    """A small z-buffer: flat faces given in metres, each with a ramp and a step; every panel pixel takes the one tone that covers most of it."""
    S = 6

    def __init__(self, V):
        self.V, self.tones = V, []
        m = N * self.S
        self.who, self.deep = np.zeros((m, m), int), np.full((m, m), 1e9)

    def face(self, pts, ramp, step, near=0.0):
        """A convex face; near: metres it is brought forward, for a thing painted on another."""
        key = (ramp, float(step))
        if key not in self.tones:
            self.tones.append(key)
        label = self.tones.index(key) + 1
        x, y, d = self.V.at(*np.array(pts, float).T)
        x, y, w = x * self.S, y * self.S, 1 / d
        for i in range(1, len(pts) - 1):
            self._tri(x[[0, i, i + 1]], y[[0, i, i + 1]], w[[0, i, i + 1]], label, near)

    def _tri(self, x, y, w, label, near):
        m = N * self.S
        x0, x1 = max(0, int(x.min())), min(m, int(x.max()) + 2)
        y0, y1 = max(0, int(y.min())), min(m, int(y.max()) + 2)
        area = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
        if x0 >= x1 or y0 >= y1 or abs(area) < 1e-9:
            return
        gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
        b = ((gx - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (gy - y[0])) / area
        c = ((x[1] - x[0]) * (gy - y[0]) - (gx - x[0]) * (y[1] - y[0])) / area
        a = 1 - b - c
        z = 1 / np.maximum(a * w[0] + b * w[1] + c * w[2], 1e-6) - near
        box = np.s_[y0:y1, x0:x1]
        on = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6) & (z < self.deep[box])
        self.deep[box][on] = z[on]
        self.who[box][on] = label

    def lay(self, im):
        S = self.S
        big = self.who.reshape(N, S, N, S).swapaxes(1, 2).reshape(N, N, S * S)
        count = np.stack([(big == i).sum(-1) for i in range(len(self.tones) + 1)], -1)
        solid = count[..., 0] < 0.5 * S * S
        best = np.argmax(count[..., 1:], -1)
        for i, (ramp, step) in enumerate(self.tones):
            on = solid & (best == i)
            im[on] = colours(ramp, np.array(step))


PAINT = 'fm_coast_coral'
#        s      half width  shoulder  middle  sill
BODY = ((-2.02, 0.46, 0.56, 0.56, 0.40), (-1.90, 0.66, 0.66, 0.66, 0.30), (-1.55, 0.79, 0.76, 0.72, 0.24), (-1.15, 0.85, 0.80, 0.74, 0.22), (-0.96, 0.85, 0.77, 0.72, 0.22), (-0.75, 0.84, 0.74, 0.70, 0.22), (-0.20, 0.82, 0.66, 0.66, 0.22),
        (0.40, 0.82, 0.70, 0.74, 0.22), (0.85, 0.84, 0.76, 0.75, 0.22), (1.20, 0.84, 0.77, 0.72, 0.22), (1.60, 0.78, 0.69, 0.64, 0.24), (1.88, 0.64, 0.58, 0.55, 0.28), (2.02, 0.46, 0.48, 0.48, 0.34))
SUN = np.array([0.62, -0.10, 0.78])    # toward the sun, in the bend's own metres: from the sea's side, high


class Car:
    """Where the car stands and how it is turned. drift: degrees its nose points into the bend; out: metres off the road's middle toward the wall; roll: degrees it leans outward; up: metres it rides up."""

    def __init__(self, drift, out=0.0, roll=3.0, up=0.0):
        d = math.radians(drift)
        self.nose, self.side = (-math.sin(d), math.cos(d)), (math.cos(d), math.sin(d))
        self.x, self.y, self.roll, self.up = 14.2 + out, 0.0, math.radians(roll), up

    def __call__(self, s, t, z, body=True):
        if body:
            t, z = t * math.cos(self.roll) + z * math.sin(self.roll), z * math.cos(self.roll) - t * math.sin(self.roll) + self.up
        return self.x + s * self.nose[0] + t * self.side[0], self.y + s * self.nose[1] + t * self.side[1], z


def section(b):
    """One cut through the body: from the near sill over the shoulder to the middle, as (t, z)."""
    _, w, sh, mid, sill = b
    return [(0.90 * w, sill), (1.0 * w, sill + 0.35 * (sh - sill)), (0.985 * w, sill + 0.72 * (sh - sill)), (0.90 * w, sh - 0.02), (0.74 * w, sh + 0.02), (0.45 * w, 0.5 * (sh + mid)), (0.0, mid)]


def car(S, C, steer):
    """The two-seater: round wings, low middle, an open cabin with cream seats, a low screen. steer: degrees the front wheels point back out of the bend."""
    cuts = []
    for b in BODY:
        half = section(b)
        cuts.append([(b[0], t, z) for t, z in half] + [(b[0], -t, z) for t, z in reversed(half[:-1])])
    for a, b in zip(cuts, cuts[1:]):
        for i in range(len(a) - 1):
            q = [a[i], b[i], b[i + 1], a[i + 1]]
            ms, mt = sum(v[0] for v in q) / 4, sum(v[1] for v in q) / 4
            if -0.96 < ms < 0.42 and abs(mt) < 0.62 and q[0][2] > 0.5:
                continue                                                   # the open cabin
            w = np.array([C(*v) for v in q])
            n = np.cross(w[2] - w[0], w[3] - w[1])
            n = n / max(np.linalg.norm(n), 1e-9)
            c = np.array([*C(ms, 0, 0.45)])
            if np.dot(n, w.mean(0) - c) < 0:
                n = -n
            S.face(w, PAINT, round(3.4 + 4.3 * max(-0.5, float(np.dot(n, SUN)))))
    cream, dark = 'fm_coast_cream', 'fm_coast_dark'

    def face(pts, ramp, step, near=0.0, body=True):
        S.face([C(*q, body) for q in pts], ramp, step, near)
    # the cabin
    face([(-0.95, -0.62, 0.42), (0.42, -0.62, 0.42), (0.42, 0.62, 0.42), (-0.95, 0.62, 0.42)], dark, 1)
    face([(-0.95, -0.64, 0.74), (0.42, -0.64, 0.74), (0.42, -0.64, 0.40), (-0.95, -0.64, 0.40)], cream, 5)
    face([(-0.78, -0.61, 0.45), (-0.78, 0.61, 0.45), (-0.94, 0.60, 0.94), (-0.94, -0.60, 0.94)], cream, 8)
    face([(-0.94, -0.60, 0.94), (-0.94, 0.60, 0.94), (-1.06, 0.58, 0.80), (-1.06, -0.58, 0.80)], cream, 6)
    face([(-0.77, -0.03, 0.45), (-0.77, 0.05, 0.45), (-0.93, 0.05, 0.94), (-0.93, -0.03, 0.94)], cream, 5, 0.04)
    # the screen: pale glass in a thin cream frame
    a, b, lo, hi = 0.46, 0.22, 0.72, 1.12
    face([(a, -0.66, lo), (a, 0.66, lo), (b, 0.58, hi), (b, -0.58, hi)], cream, 9)
    face([(a - 0.04, -0.58, lo + 0.05), (a - 0.04, 0.58, lo + 0.05), (b + 0.05, 0.51, hi - 0.07), (b + 0.05, -0.51, hi - 0.07)], dark, 7, 0.06)
    # the door's two seams
    for s in (-0.62, 0.36):
        face([(s, 0.845, 0.28), (s + 0.05, 0.845, 0.28), (s + 0.05, 0.83, 0.62), (s, 0.83, 0.62)], PAINT, 2, 0.05)
    # lamps: one round pale glass at the front of each wing; a plain low slot for air; a thin bumper
    for t in (-0.52, 0.52):
        face([(1.82 + 0.05 * math.sin(i), t + 0.15 * math.cos(i), 0.56 + 0.12 * math.sin(i)) for i in np.linspace(0, 2 * math.pi, 14, endpoint=False)], cream, 10, 0.30)
    face([(2.04, -0.34, 0.42), (2.04, 0.34, 0.42), (2.02, 0.30, 0.34), (2.02, -0.30, 0.34)], dark, 1, 0.12)
    # wheels
    for s, st in ((1.22, steer), (-1.18, 0.0)):
        for t in (-0.74, 0.79):
            if t > 0:
                face([(s + 0.41 * math.cos(i), 0.835, 0.30 + 0.40 * math.sin(i)) for i in np.linspace(0, math.pi, 12)], dark, 0, 0.10)
            g = math.radians(st)

            def ring(q, r):
                w = np.linspace(0, 2 * math.pi, 22, endpoint=False)
                return [(s + r * math.cos(i) * math.cos(g) - q * math.sin(g), t + r * math.cos(i) * math.sin(g) + q * math.cos(g), 0.31 + r * math.sin(i)) for i in w]
            face(ring(-0.16, 0.31), dark, 0, 0.10, False)
            face(ring(0.02, 0.31), dark, 2, 0.14, False)
            face(ring(0.04, 0.19), cream, 7, 0.16, False)
    # its shadow
    S.face([C(s, t, 0.015, False) for s, t in ((-2.0, -0.95), (2.0, -0.95), (2.0, 0.82), (-2.0, 0.82))], 'fm_coast_road', 2)


# ---- what is far away: one strip of coast and sea, as wide as the panel, that slides past behind the spur

def strip(P):
    """The bay seen from high up, as (ramp, step) per pixel, 64 columns round. Rows count from the horizon down."""
    h = int(P['horizon'])
    im = np.zeros((N, N, 3))
    low = P['low']
    d = YY - h
    im[:] = colours('fm_coast_sky', np.round(np.interp(YY, *zip(*P['sky'])) * 4) / 4)
    sea = np.interp(d, (0, 2, 5, 12, 26, 44), (6.2, 4.9, 3.8, 3.0, 3.9, 6.6))
    swell = vn(XX / 8.0, YY / 1.0, 1.0, 61, 8)
    sea = np.round(sea * 2) / 2 + 0.7 * ((swell > 0.74) & (d > 3)) - 0.5 * ((swell < 0.20) & (d > 3))
    on = d >= 0
    im[on] = colours('fm_coast_sea', sea)[on]

    def put(x, y, ramp, step):
        if 0 <= y < N:
            im[y, x % N] = colours(ramp, np.array(float(step)))
    # far hills, two ranks, hazy
    for x in range(N):
        for pts, tone in zip(P['hills'], (4.0, 6.0)):
            top = min(np.interp(x, *zip(*pts)), max(np.interp(x + q, *zip(*pts)) for q in (-2, 2)))      # no summit one pixel wide
            for y in range(int(round(h - top)), h + 1):
                if top > 0.4:
                    put(x, y, 'fm_coast_far', tone)
    before = im.copy()
    # the headland: hand-laid top and waterline (rows below the horizon), by column
    for x in range(N):
        up, down = np.interp(x, *zip(*P['cape'])), np.interp(x, *zip(*P['shore']))
        if down <= up:
            continue
        a, b = int(round(h + up * low)), int(round(h + down * low))
        for y in range(a, b + 1):
            k = (y - a) / max(1, b - a)
            face = math.sin(x * 0.9 + 0.8 * math.sin(x * 0.37)) * 1.3
            green = k < (0.34 if x < 18 else 0.75) + 0.10 * math.sin(x * 1.7)
            if green:
                put(x, y, 'fm_coast_pine', 5.0 + (1.5 if y == a else 0) - (_hash(x // 2, y, 3) > 0.7))
            else:
                put(x, y, 'fm_coast_rose' if (y - int(0.2 * x)) % 5 < 2 else 'fm_coast_ochre', round(6 + face))
        for q, st in ((1, 7.5), (2, 6.5)):                                  # turquoise over the shallows at its foot
            put(x, b + q, 'fm_coast_sea', st)
        if x % 7 not in (0, 4):
            put(x, b + 1, 'fm_coast_sea', 9)
    for x, y, w, t, ramp, st in P['village']:
        for j in range(t):
            for i in range(w):
                put(x + i, h + y + j, ramp, st - (1.6 if i == 0 and w > 1 else 0))
        for i in range(w):
            put(x + i, h + y - 1, 'fm_coast_coral', 5)
    for path in P['zig']:                                                  # the same road, on the next cape
        for (x0, y0), (x1, y1) in zip(path, path[1:]):
            for x, y in pk.line(x0, y0, x1, y1):
                put(x, h + y, 'fm_coast_road', 9)
    land = (im != before).any(-1)
    im[land] = im[land] + (np.array(rgb('#7FB0E6'), float) - im[land]) * 0.36
    for x, y in P['sails']:
        for dx, dy, r, st in ((0, -3, 'fm_coast_white', 9.5), (0, -2, 'fm_coast_white', 9.5), (1, -2, 'fm_coast_white', 8), (0, -1, 'fm_coast_white', 10), (1, -1, 'fm_coast_white', 9), (2, -1, 'fm_coast_white', 7), (0, 0, 'fm_coast_dark', 2), (1, 0, 'fm_coast_dark', 2), (2, 0, 'fm_coast_dark', 3),
                              (3, 1, 'fm_coast_sea', 8), (4, 1, 'fm_coast_sea', 9), (5, 1, 'fm_coast_sea', 8), (7, 2, 'fm_coast_sea', 7), (8, 2, 'fm_coast_sea', 7)):
            put(x + dx, h + y + dy, r, st)
    return im


def puff(im, cx, cy, r, tone, strength, seed, keep):
    """One soft ball of dust over the picture, in four strengths, lit from the upper right."""
    u, v = (XX + 0.5 - cx) / (1.25 * r), (YY + 0.5 - cy) / r
    q = u * u + v * v + 1.0 * (vn(XX - round(cx), YY - round(cy), 2.2, seed) - 0.5)
    thick = np.ceil(np.clip(2.2 * (1.0 - q), 0, 1) * strength * 4 - 0.4) / 4
    thick = np.where(thick < 0.5, 0, thick)
    thick = thick * keep
    c = colours('fm_coast_dust', np.round(np.clip(tone + 1.2 * u - 1.8 * v, 0, 9.6)))
    im[:] = im + (c - im) * np.clip(thick, 0, 1)[..., None]


def sprite(im, rows, x0, y0, legend):
    """A hand-drawn sprite of letters, its top left pixel at (x0, y0)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch in legend and 0 <= x < N and 0 <= y < N:
                im[y, x] = colours(legend[ch][0], np.array(float(legend[ch][1])))


def umbrella(im, V, u, r, foot, tall, wide, lean, deep, seed):
    """A stone pine outside the wall or on the rock: a bare stem that leans away from the rock, and a low broad crown of overlapping tufts, lit on top."""
    c, s = math.cos(u), math.sin(u)

    def at(out, z):
        return V.at((r + out) * c, (r + out) * s, z)
    x1, y1, d = (float(v) for v in at(lean, foot + tall))
    if d < 2.5 or d > 900:
        return
    k = V.focal / d
    show = deep > d
    for i in range(90):
        f = i / 89
        x, y, _ = (float(v) for v in at(lean * f ** 1.6, foot + tall * f))
        for w in range(max(1, int(round(0.20 * k)))):
            a, b = int(math.floor(x)) + w, int(math.floor(y + 0.5))
            if 0 <= a < N and 0 <= b < N and show[b, a]:
                im[b, a] = colours('fm_coast_bark', np.array(2.5 + 3 * (w > 0)))
    tufts = ((-0.62, 0.10, 0.36), (0.66, 0.14, 0.34), (-0.25, 0.22, 0.46), (0.28, 0.24, 0.46), (0.0, 0.02, 0.50), (-0.45, 0.30, 0.34), (0.50, 0.34, 0.30), (0.05, 0.44, 0.42))
    for n, (a, b, q) in enumerate(tufts):
        X, Y, rr = x1 + a * wide * k, y1 - b * wide * k * 0.62, q * wide * k
        e = ((XX + 0.5 - X) / rr) ** 2 + ((YY + 0.5 - Y) / (0.52 * rr)) ** 2 + 0.5 * (vn(XX - round(x1), YY - round(y1), 2.0, seed + n) - 0.5)
        v = (YY + 0.5 - Y) / (0.52 * rr) - 0.5 * (XX + 0.5 - X) / rr
        on = (e < 1) & show
        im[on] = colours('fm_coast_pine', np.where(v < -0.45, 6.5, np.where(v < 0.25, 4.5, 2.5)))[on]


HELI = ('.......m.......', '..wwWWWw.......', '.ggwwwwww.....t', 'gggGwwwwwwwwwtt', 'gGGwyyyyyyyy..t', '.yyyyyyy.......', '..k...k........', '.kkkkkkkk......')
HELI_TONES = dict(m=('fm_coast_dark', 3), w=('fm_coast_white', 8), W=('fm_coast_white', 10), g=('fm_coast_dark', 4), G=('fm_coast_dark', 7.5), y=('fm_coast_yellow', 6), t=('fm_coast_yellow', 6), k=('fm_coast_dark', 2))


def helicopter(im, x, y, tilt, p):
    """A small plain machine of our own. tilt: rows the tail is raised over its length. The rotor is one pale soft ellipse whose tone drifts once a loop."""
    def drop(i):
        return -int(math.floor(tilt * (i - 7) / 14 + 0.5))
    t = -tilt / 14.0
    u, v = (XX + 0.5 - x - 7.5), (YY + 0.5 - y)
    u, v = u + v * t, v - u * t
    a = np.clip((1 - np.sqrt((u / 9.2) ** 2 + (v / 1.35) ** 2)) * 2.2, 0, 1)
    a = np.ceil(a * 3) / 3 * (0.66 + 0.10 * np.sin(2 * math.pi * p / BEATS + u / 5.0))
    im[:] = im + (colours('fm_coast_white', np.array(8.0)) - im) * a[..., None]
    for j, row in enumerate(HELI):
        for i, ch in enumerate(row):
            X, Y = x + i, y + 1 + j + drop(i)
            if ch in HELI_TONES and 0 <= X < N and 0 <= Y < N:
                im[Y, X] = colours(HELI_TONES[ch][0], np.array(float(HELI_TONES[ch][1])))


CREW = dict(h=('fm_coast_dark', 0.6), H=('fm_coast_skin', 1.6), b=('fm_coast_skin', 4.4), B=('fm_coast_skin', 5.6), e=('fm_coast_dark', 0), W=('fm_coast_white', 10), w=('fm_coast_white', 8), o=('fm_coast_white', 6),
            s=('fm_coast_skin', 7), S=('fm_coast_skin', 8.6), y=('fm_coast_cream', 8), Y=('fm_coast_cream', 10), n=('fm_coast_teal', 2), t=('fm_coast_teal', 4), T=('fm_coast_teal', 6), r=('fm_coast_bark', 3), l=('fm_coast_yellow', 7), L=('fm_coast_yellow', 5))
DRIVER = ('..hhhh....', '.hhhhhhhhh', '.BBBhhhhh.', '.BeBbhh.hh', 'BBBBbhh...', '.BWbbh....', '..Bb......', '.lllL.....')
FRIEND = {0: ('..yYYYs...', '.yYYYYSs..', '..nnnn.s..', 'yYYYYYyS..', '.SSSrr.T..', '.SeSsrTt..', 'SSSSsTT...', '.SWSsT....', '..Ss......', '.tTTTt....'),
          1: ('..yYYY..SS', '.yYYYY..Ss', '..nnnn..s.', 'yYYYYYyss.', '.SSSrr.T..', '.SeSsrTt..', 'SSSSsTT...', '.SWSsT....', '..Ss......', '.tTTTt....'),
          2: ('..yYYY....', '.yYYYY..SS', '..nnnn..Ss', 'yYYYYYy.s.', '.SSSrr.ss.', '.SeSsrTT..', 'SSSSsTT...', '.SWSsT....', '..Ss......', '.tTTTt....')}


def curve(p, keys):
    """A smooth value through (pose, value) pairs round the loop."""
    ks = [k for k, _ in keys] + [keys[0][0] + BEATS]
    vs = [v for _, v in keys] + [keys[0][1]]
    p = (p - ks[0]) % BEATS + ks[0]
    i = max(j for j in range(len(keys)) if ks[j] <= p)
    return vs[i] + (vs[i + 1] - vs[i]) * float(ease((p - ks[i]) / (ks[i + 1] - ks[i])))


DRIFT = ((0, 38), (5, 38), (13, 15), (17, 16), (27, 43), (31, 38))         # degrees the nose points into the bend
OUT = ((0, 0.45), (5, 0.45), (13, -0.35), (17, -0.35), (27, 0.55), (31, 0.45))
DUST = ((0, 1.0), (4, 0.9), (9, 0.0), (19, 0.0), (23, 1.0))


def car_at(p):
    return Car(curve(p, DRIFT), curve(p, OUT), 3.0 * curve(p, DRIFT) / 38)


def dust(im, V, p, deep):
    """Every pose a puff leaves each back wheel and stays over the road where it was raised, so it goes back round the bend, swells, lifts and thins."""
    for age in range(15, -1, -1):
        born = (p - age) % BEATS
        power = curve(born, DUST)
        C = car_at(born)
        for n, t in enumerate((0.85, -0.6)):
            a, b = float(_hash(born, n, 7)), float(_hash(born, n, 8))
            x, y, _ = C(-1.5, t, 0)
            u, r = math.atan2(y, x) - TURN * age / BEATS, math.hypot(x, y) + 0.10 * age * (0.4 + b)
            big = (0.22 + 0.55 * float(ease(age / 10.0))) * (0.75 + 0.5 * a)
            X, Y, d = (float(v) for v in V.ring(r, u, big * 0.7 + 0.05 * age * a))
            k = V.focal / d
            puff(im, X, Y, max(1.2, big * k), 6.6, 0.95 * power * (1 - float(ease((age - 3) / 12.0))), 70 + born * 2 + n, deep > d - 1.0)


PLAN = {
    True: dict(view=(30, 20.5, 4.0, 86, 31, 21, 2), horizon=21, low=1.0, start=4, terrace=1.7, ledge=((0.45, 1.0),), sky=((0, 0.25), (8, 1.0), (15, 2.5), (21, 4.75)),
               hills=(((0, 0), (6, 3.4), (12, 2.2), (20, 5.0), (27, 3.4), (36, 1.0), (40, 0)), ((20, 0), (30, 2.4), (38, 1.6), (48, 2.6), (58, 0))),
               cape=((0, 12), (3, 8), (6, 4), (11, 0), (15, 0.6), (20, 3), (25, 4), (31, 8), (35, 12)), shore=((0, 11), (6, 13), (14, 15), (24, 14), (35, 11)),
               village=((4, 9, 3, 3, 'fm_coast_white', 9), (7, 8, 2, 5, 'fm_coast_rose', 7), (9, 10, 3, 4, 'fm_coast_yellow', 7), (12, 9, 2, 5, 'fm_coast_white', 9), (14, 11, 3, 3, 'fm_coast_ochre', 9)),
               zig=(((33, 10), (27, 9), (18, 6), (17, 5), (23, 4)),), sails=((42, 9), (53, 13)), heli=(43, 5), pines=1.0),
    False: dict(view=(30, 20.5, 3.5, 70, 34, 36, 2), horizon=36, low=0.8, start=4, terrace=2.8, ledge=(), sky=((0, 1.0), (24, 1.25), (30, 2.75), (36, 5.5)),
                hills=(((0, 0), (8, 2.6), (14, 1.6), (22, 3.0), (30, 1.4), (36, 0)), ((20, 0), (30, 1.4), (40, 1), (48, 1.6), (58, 0))),
                cape=((0, 12), (3, 8), (6, 4), (11, 0), (15, 0.6), (20, 3), (25, 4), (31, 8), (35, 12)), shore=((0, 11), (6, 13), (14, 14), (24, 13), (35, 11)),
                village=((4, 7, 3, 3, 'fm_coast_white', 9), (7, 6, 2, 4, 'fm_coast_rose', 7), (9, 8, 3, 3, 'fm_coast_yellow', 7), (12, 7, 2, 4, 'fm_coast_white', 9), (14, 9, 3, 2, 'fm_coast_ochre', 9)),
                zig=(((33, 8), (27, 7), (18, 5), (17, 4), (22, 3)),), sails=((42, 8), (53, 11)), heli=(45, 30), pines=0.35),
}
PINES = ((0.10, 1.25), (0.62, 0.95))                                       # outside the wall: place in the lap, size
_RAYS, _STRIP = {}, {}


def scene(im, art, p, q):
    P = PLAN[art]
    V = View(*P['view'])
    if art not in _RAYS:
        _RAYS[art], _STRIP[art] = rays(V), strip(P)
    im[:] = np.roll(_STRIP[art], P['start'] - 2 * p, axis=1)
    hx, hy = P['heli']
    helicopter(im, hx + int(round(curve(q, ((0, 0), (5, -3), (13, -3), (18, 0))))), hy + int(round(curve(q, ((0, 0), (5, 2), (13, 2), (18, 0))))), int(round(curve(q, ((0, 3), (5, 0), (13, 0), (18, 3))))), p)
    near = np.zeros((N, N, 3)) - 1
    deep = lay_spur(near, _RAYS[art], p, P['terrace'])
    for lap in (1, 0, -1, -2):                                             # pines beyond the wall, far ones first
        for place, size in PINES[::-1]:
            u = place * TURN - TURN * p / BEATS - lap * TURN
            if -1.6 < u < 0.15:
                umbrella(im, V, u, OUTER + 1.3, -1.5, 1.5 + 2.6 * P['pines'] * size, 1.5 * size * (0.5 + 0.5 * P['pines']), 0.7, deep, 90)
    for place, size in P['ledge']:                                         # pines on the terrace, leaning out over the road
        for lap in (0, -1, 1):
            u = place * TURN - TURN * p / BEATS - lap * TURN
            if -1.2 < u < 0.4:
                umbrella(near, V, u, INNER - 2.0, 3.4, 2.6 * size, 1.7 * size, 1.5, deep + 1.5, 95)
    on = near[..., 0] >= 0
    im[on] = near[on]
    dust(im, V, p, deep)
    C = car_at(q)
    S = Solid(V)
    car(S, C, -0.8 * curve(q, DRIFT))
    S.lay(im)
    x, y, _ = V.at(*C(-0.15, -0.34, 0.80))
    sprite(im, DRIVER, int(round(float(x))) - 4, int(round(float(y))) - 7, CREW)
    x, y, _ = V.at(*C(-0.80, 0.34, 0.95))
    pose = 0 if not 11 <= q <= 20 else 1 + (q - 11) // 2 % 2
    sprite(im, FRIEND[pose], int(round(float(x))) - 2, int(round(float(y))) - 10, CREW)


def frame(k, art):
    """Frame k. The spur, the bay and the dust change on two steps of the three-frame beat; the car and the helicopter on the third, so the two never add up to a flash."""
    im = np.zeros((N, N, 3))
    scene(im, art, beat(k), (k + 1) // 3 * 2 % BEATS)
    return im


def steady(F):
    """Calm the few pixels where the car's edge and the bay behind it change by turns: average them over time, 1-2-1 round the loop, until none goes on and off faster than the comfort rule allows."""
    weights = np.array([0.299, 0.587, 0.114])
    touched = set()
    for _ in range(20):
        L = pk.lightness(list(F))
        bad = set(pk._flickers(F @ weights, SPEED / 1000, 11, 0.5))
        for y, x in zip(*np.nonzero(L.max(0) - L.min(0) >= 8)):
            at = pk._peaks(L[:, y, x], 7.0)
            gaps = [b - a for a, b in zip(at, at[1:] + [at[0] + FRAMES])] if len(at) > 1 else [FRAMES]
            if min(gaps) < 3:
                bad.add((int(x), int(y)))
        if not bad:
            break
        touched |= bad
        for x, y in bad:
            s = F[:, y, x]
            F[:, y, x] = ((np.roll(s, 1, 0) + 2 * s + np.roll(s, -1, 0)) / 4).round()
    print('steadied', len(touched), 'px')
    return F


_CACHE = {}


def film(art):
    """All the frames of one version."""
    if art not in _CACHE:
        _CACHE[art] = steady(np.stack([np.clip(frame(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bend and car')


if __name__ == '__main__':
    skies = {'sky': [(y, pk.shade('fm_coast_sky', step)) for y, step in PLAN[False]['sky'][:2]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
