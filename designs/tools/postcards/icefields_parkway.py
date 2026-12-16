"""icefields-parkway: a small camper on a long mountain road between peaks hung with glaciers, for the Alberta series on a 64x64 LED panel.

The picture. A clear summer day on the Icefields Parkway. The road comes in at the near right, swings left round a wide bend and back, and narrows up the valley; the dashes of its yellow middle line shorten as it goes. A cream camper with
one orange stripe drives away along it. Limestone peaks with tilted beds stand on both sides, with hanging glaciers that end in thick blue lips, and one more glacier closes the valley. Left of the road a braided river runs in pale turquoise
threads over grey gravel flats, and across it, at the far edge of the spruces, a black bear feeds. The outlines of the mountains are invented.

The story, once a loop (48 frames at 200 ms, on a beat of three frames, 32 poses). The camper drives up the road, smaller in thirteen hand-drawn sizes, and sinks behind the last rise. The road lies empty for a moment, then the camper comes in
again at the near right and is back where it began. The bear lifts its head as the camper rounds the bend, then lowers it. Short glints slip along the river.

The face. The tall peaks stand at the sides and the glacier between them is low, so the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers to copy: Ground (a camera in metres, so that road, vehicle and animal share one scale), Road (a road from a hand-laid middle line, its width and dashes in metres), braid (a thread of a braided river), mountain, glacier, forest, spruce,
camper (thirteen sizes of one vehicle driving away). Tones, poly, uncross, sky, along and the ab_ ramps come from moraine_lake_canoes.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'icefields-parkway'
FRAMES, SPEED = 48, 200
META = {"title": "Icefields Parkway", "category": "nature",
        "description": "A small camper follows the long road through Alberta's Rockies between glacier-hung peaks, beside a braided turquoise river, while a black bear looks up at the far edge of the trees. "
                       "#alberta #roadtrip #pixelart"}
TEXT = ('#06264E', '#5A1030')         # the series' dark pair, for pale skies

pk.register_ramps({
    # clear mountain day: strong blue (0-2), azure (3-4), light blue (5-6), pearl (7-8), cream haze over the peaks (9-10)
    'ab_day': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#DCF0F6', '#FFF6DC']),
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # glacier ice: deep blue (0-1), glacier blue (2-4), aqua ice (5-6), pale ice (7-8), white (9-10)
    'ab_ice': pk.make_ramp(['#145494', '#2A88C2', '#5AB6DC', '#9CDAEA', '#DAF2F4', '#FFFFFA']),
    # limestone, one ramp from shade to sun: blue violet (0-1), blue grey (2-3), grey (4-5), warm grey (6), cream (7-8), pale cream (9-10)
    'ab_lime': pk.make_ramp(['#263468', '#4C609A', '#8090B8', '#BEB2B2', '#F0D6B4', '#FFF4DA']),
    # far peaks in haze: blue (0-1), hazy blue (2-4), lilac grey (5-6), cream rose (7-8), cream (9-10)
    'ab_range': pk.make_ramp(['#4472B4', '#668EC8', '#8FACD8', '#BCC4DC', '#ECD8CC', '#FFF0D8']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),    # fossil bone and field plaster: violet shade (0-1), mauve brown (2-3), tan (4-5), bone (6-7), cream (8-10)
    'ab_bone': pk.make_ramp(['#4A3862', '#84607A', '#C2967E', '#ECC89A', '#FFE8C2', '#FFFBEA']),
    # ---- this picture's own
    # asphalt in sun: ink (0-1), slate (2-4), warm grey violet (5-6), pale (7-8), edge line (9-10)
    'ab_icefields_road': pk.make_ramp(['#22264E', '#3E4470', '#5E6690', '#8A8EAE', '#C2C0CC', '#FFF6E4']),
    # mountain meadow: deep teal green (0-1), green (2-4), sage (5-6), pale gold green (7-10)
    'ab_icefields_meadow': pk.make_ramp(['#104450', '#1E6C56', '#4E9454', '#93B75E', '#D2D67C', '#F8F2BC']),
    # braided river on gravel: wet grey blue (0-1), glacial teal (2-4), pale turquoise (5-7), glint (8-10)
    'ab_icefields_river': pk.make_ramp(['#3A6C98', '#3C9CC0', '#5CC4D6', '#98E0E2', '#D2F4EC', '#FFFFF6']),
    # river gravel, grey: slate (0-1), grey violet (2-4), silver grey (5-7), pale (8-10)
    'ab_icefields_gravel': pk.make_ramp(['#4A5078', '#72769A', '#9C9CB2', '#C0BAC0', '#DED4CC', '#F8F0E0']),
})
FINE = ('ab_day',)                    # laid in quarter steps; every other ramp in half steps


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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

# ---- the mountains

def mountain(T, outline_, ridge, foot, lit=6.7, dark=2.6, faces=(), tilt=0.25, light=0.0, beds=1.0, snow=0.0, gap=5, ramp='ab_lime', seed=5):
    """A broad limestone mountain of thick beds that all dip one way. outline_: (column, row) corners from left to right; ridge: the crooked line from the summit down between its sunny left side and its shaded right one; foot: the row it stands on;
    faces: (polygon, step) planes over it; tilt: rows the beds fall a column; snow: how far down, in rows under the summit, snow lies on the ledges."""
    top = min(q[1] for q in outline_)
    jog = np.round(1.7 * (vn(XX * 0.2, YY, 2.3, seed) - 0.5))
    on = poly(list(outline_) + [(outline_[-1][0], foot + 1), (outline_[0][0], foot + 1)], jog * (YY > top + 2)) & (YY <= foot)
    T.put(on, ramp, np.where(XX < np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge]) + jog, lit, dark))
    for pts, step in faces:
        T.put(on & poly(pts, jog), ramp, step)
    v = YY - tilt * XX + 1.2 * vn(XX, YY, 9.0, seed + 1)
    at, run = np.mod(np.floor(v), gap), vn(XX, np.floor(v / gap) * 7.0, 4.0, seed + 2)
    sun = T.step > 4.4
    T.step = np.where(on & (at == 2) & (run > 0.34), T.step - beds * np.where(sun, 1.6, 0.9), T.step)
    T.step = np.where(on & (at == 3) & (run > 0.50), T.step + beds * np.where(sun, 0.6, 0.9), T.step)
    if snow:
        lies = on & (at == 1) & (run > 0.34 + 0.5 * (YY - top) / snow) & (YY > top + 1)
        T.put(lies & sun, 'ab_snow', 8.8)
        T.put(lies & ~sun, 'ab_snow', 4.6)
    T.step = np.where(on, np.clip(T.step + light, 0, 10), T.step)


def glacier(T, pts, lip=3, light=0.0, shade=('ab_lime', 0.8), seed=4, ragged=2.2):
    """A hanging glacier: snow-white where it lies in its hollow, broken by a few curved crevasses, ending in a thick blue lip with ragged feet of unlike length and a line of shade on the rock below."""
    body = poly(pts)
    foot = np.where(body, YY, -99).max(0)
    hang = np.where(foot > 0, np.round(ragged * (_hash(np.floor(XX[0] / 2), 3.0, seed) - 0.35)), 0)
    foot = foot + hang
    top = np.where(body, YY, 99).min(0)
    on = (YY >= top) & (YY <= foot)
    up = foot - YY
    crack = (np.mod(np.floor(YY - 0.06 * (XX - 30) ** 2 * 0.1 + 1.6 * vn(XX, YY, 4.0, seed)), 3) == 0) & (vn(XX, YY * 2.0, 2.4, seed + 1) > 0.46)
    s = np.where(up < 1, 3.0, np.where(up < lip, 5.2 + 0.8 * (np.mod(XX, 3) == 1), 9.2 - 2.2 * crack))
    T.put(on, 'ab_ice', s + light)
    T.put((YY == foot + 1) & (foot > 0), *shade)


def forest(T, crest, foot, light=0.0, tall=3.0, far=False, seed=2):
    """Spruce wood on a slope: its crest by hand as (column, row) points with narrow tips of unlike height, lit on their left; rows of lower tips show through it, or only soft mottling when it is far off."""
    line_ = np.interp(XX, *zip(*crest))
    tip = np.floor(line_ - tall * (vn(XX, 0 * XX, 1.3, seed) - 0.5) + 0.5)
    on = (YY >= tip) & (YY <= foot)
    if far:
        s = 4.2 + 0.9 * (vn(XX, YY, 3.0, seed + 2) > 0.58) - 0.7 * (vn(XX, YY, 3.4, seed + 3) > 0.64)
    else:
        s = np.full((N, N), 1.6)
        for k in range(12):                                                # rank behind rank, each a ragged line of tips lit on the left
            edge = np.floor(line_ + 4.2 * k - (tall + 1.0) * (vn(XX, 0 * XX, 1.4, seed + 7 * k) - 0.5) + 0.5)
            s = np.where(YY >= edge, np.select([YY - edge < 1, YY - edge < 2], [3.9, 2.9], 1.5 + 0.7 * (vn(XX, YY, 1.6, seed + k) > 0.62)), s)
    T.put(on, 'ab_spruce', whole(s + light, 2))


# ---- the valley floor: one small camera, so that road, camper and bear share one scale

class Ground:
    """Level ground seen from `high` metres up, the horizon on the row `sky`: a thing on the row y measures (y - sky) / high pixels a metre there."""
    LENS = 60.0

    def __init__(self, sky_, high):
        self.sky, self.high = sky_, high

    def scale(self, row):
        return (row - self.sky) / self.high

    def out(self, x, row):
        """The place on the ground, metres to the right and away, seen at (x, row)."""
        z = self.LENS * self.high / np.maximum(np.asarray(row, float) - self.sky, 0.05)
        return (np.asarray(x, float) - 32) * z / self.LENS, z

    def seen(self, X, Z):
        return 32 + self.LENS * X / Z, self.sky + self.LENS * self.high / Z


class Road:
    """The road, its middle line laid by hand on the panel as (column, row) points from near to far and carried to the ground, so that its width, its lines and the length of every dash follow from the distance."""
    HALF = 3.7                                                            # metres from the middle to the edge of the asphalt

    def __init__(self, ground, pts):
        self.g = ground
        P = along(pts, 40)
        X, Z = ground.out(P[:, 0], P[:, 1])
        self.X, self.Z = X, Z
        self.S = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Z)))])
        yy, xx = np.mgrid[0:N * 4, 0:N * 4]
        fx, fy = (xx + 0.5) / 4 - 0.5, (yy + 0.5) / 4 - 0.5
        self.d, self.s = np.full(fx.shape, 99.0), np.zeros(fx.shape)
        low = np.where((fy > ground.sky + 0.6))
        gx, gz = ground.out(fx[low], fy[low])
        for a in range(0, len(gx), 4096):
            q = slice(a, a + 4096)
            D = np.hypot(gx[q][:, None] - X[None], gz[q][:, None] - Z[None])
            i = D.argmin(1)
            t = np.stack([np.gradient(X)[i], np.gradient(Z)[i]], 1)
            side = np.sign(t[:, 1] * (gx[q] - X[i]) - t[:, 0] * (gz[q] - Z[i]))        # right of the way it runs: positive
            self.d[low[0][q], low[1][q]] = side * D[np.arange(len(i)), i]
            self.s[low[0][q], low[1][q]] = self.S[i]

    def share(self, on):
        """How much of each pixel a fine mask covers."""
        return on.reshape(N, 4, N, 4).mean((1, 3))

    def at(self, s, lane=1.85):
        """Where a vehicle s metres along stands in its lane: column, row, pixels a metre, the way it heads in degrees from straight away (left negative)."""
        x, z = np.interp(s, self.S, self.X), np.interp(s, self.S, self.Z)
        a, b = np.interp([s - 2, s + 2], self.S, self.X), np.interp([s - 2, s + 2], self.S, self.Z)
        dx, dz = a[1] - a[0], b[1] - b[0]
        r = math.hypot(dx, dz)
        c, row = self.g.seen(x + lane * dz / r, z - lane * dx / r)
        return float(c), float(row), float(self.g.scale(row)), math.degrees(math.atan2(dx, dz))

    def paint(self, T):
        a = np.abs(self.d)
        T.put(self.share(a < self.HALF + 2.2) >= 0.5, 'ab_icefields_meadow', whole(4.6 + 1.0 * (vn(XX, YY * 2.2, 3.0, 8) > 0.55), 1))
        T.put(self.share(a < self.HALF + 0.7) >= 0.5, 'ab_icefields_gravel', 5.4)
        on = self.share(a < self.HALF) >= 0.5
        mid = self.d.reshape(N, 4, N, 4)[:, 1:3, :, 1:3].mean((1, 3))
        run = self.s.reshape(N, 4, N, 4)[:, 1:3, :, 1:3].mean((1, 3))
        size = (YY - self.g.sky) / self.g.high                             # pixels a metre
        T.put(on, 'ab_icefields_road', np.where(size > 1.0, 4.6, 5.2) + 0.5 * ((np.abs(np.abs(mid) - 1.85) < 0.75) & (size > 1.4)))
        edge = on & ~(np.roll(on, 1, 0) & np.roll(on, -1, 0) & np.roll(on, 1, 1) & np.roll(on, -1, 1))
        T.put(edge & (size > 0.9), 'ab_icefields_road', 8.2)
        gy, gx = np.gradient(mid)
        near = np.abs(mid) / np.maximum(np.hypot(gx, gy), 0.02) < 0.56
        T.put(on & ~edge & near & np.any([(run >= a) & (run < b) for a, b in self.DASHES], 0), 'ab_yellow', 6.4)

    # where each dash of the middle line starts and ends, in metres; far off they stand wider apart than in life, or they would join into one line
    DASHES = ((5.4, 8.8), (13.4, 16.2), (20.2, 23.0), (27.6, 31.0), (36.0, 40.0), (46.0, 51.0), (61.0, 70.0), (88.0, 104.0))


def braid(T, pts, on, p=0, light=0.0, seed=1):
    """One thread of the braided river, along hand-laid (column, row, width) points, far to near: pale turquoise, a deeper line under its far bank, and short soft glints that slip along it, two places a loop."""
    P = along([q[:2] for q in pts], 30)
    W = np.interp(np.linspace(0, len(pts) - 1, len(P)), range(len(pts)), [q[2] for q in pts])
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    d = np.full((N, N), 99.0)
    run = np.zeros((N, N))
    for (x, y), w, r in zip(P, W, s):
        e = np.hypot((XX - x) / (w / 2 + 0.05), (YY - y) / max(0.5, w * 0.24))
        c = e < d
        d, run = np.where(c, e, d), np.where(c, r, run)
    wet = (d < 1) & on
    T.put(wet, 'ab_icefields_river', 5.4 + light)
    T.put(wet & ~np.roll(wet, 1, 0), 'ab_icefields_river', 3.4 + light)
    n = np.mod(run - p + 5.0 * _hash(YY, 1.0, seed), 16)
    T.step = np.where(wet & (n < 4) & (vn(XX, YY * 3.0, 2.0, seed) > 0.35), T.step + 1.6, T.step)


def spruce(T, x, foot, tall, light=0.0, seed=0):
    """A near spruce, narrow, drooping boughs out of step on its two sides, lit on the left."""
    wide = tall * 0.36
    for j in range(tall):
        u = (j + 1) / tall
        for side in (-1, 1):
            k, part = divmod(j + (1 if side > 0 else 0) + seed, 3)
            reach = wide / 2 * u ** 0.75 * (0.50 + 0.30 * part) * (0.8 + 0.5 * float(_hash(float(k), float(side), seed + x)))
            for q in range(int(round(reach)) + 1):
                T.dot(x + side * q, foot - tall + 1 + j, 'ab_spruce', 2.2 + (1.9 if side < 0 else -0.8) + (0.8 if part == 0 else -0.6 if part == 2 else 0) + light)


# ---- the camper and the bear

INK = dict(W=('ab_white', 8.6), w=('ab_bone', 8.4), v=('ab_bone', 7.0), g=('ab_white', 4.2), G=('ab_white', 2.6), b=('ab_steel', 5.0), B=('ab_steel', 4.0), s=('ab_orange', 4.4), S=('ab_orange', 3.4), k=('ab_steel', 1.4), t=('ab_orange', 2.0),
           h=('ab_icefields_road', 1.4))
# the camper driving away, every size drawn by hand, large to small: first its sunny left side and its back, then the back alone, then the back and a strip of its right side. In the largest the roof is level and the front wheel stands a row higher
# than the rear one, since the road climbs the panel as it leaves
VANS = {
    'a': ['.......vvv......', '..WWWWWWWWWWWW..', '.wwwwwwwwwwwwggg', '.wwwwbbbwwbbwgBg', '.bbwwbbbwwbbwgBg', 'bbbwwwwwwwwwwggg', 'wsssssswwwwwwggg', 'wwwwwwwsssssssSS', 'wvkkvvvwwwwwwggg', 'hhkkhhvvvvkkvgtg', '......hhhhkkhhhh'],
    'b': ['......vv......', '..WWWWWWWWWW..', '.wwwwwwwwwgggg', '.wwbbbwbbwgBBg', '.bwbbbwbbwgBBg', 'bbwwwwwwwwgggg', 'wssssswwwwgggg', 'wwwwwwssssSSSS', 'wkkvvvwkkwgttg', 'hkkhhhhkkhhhhh'],
    'c': ['.....vv.....', '..WWWWWWWW..', '.wwwwwwwgggg', '.wbbwbbwgBBg', 'bwwwwwwwgggg', 'wsssssssSSSS', 'wkkvvkkwgttg', 'hkkhhkkhhhhh'],
    'd': ['.WWWWWWWW.', '.wwwwggggg', '.wbbwgBBBg', 'bwwwwggggg', 'wssssSSSSS', 'wkkwkgtggt', 'hkkhkhhkkh'],
    'e': ['.WWWWWW.', '.wwggggg', 'bbwgBBBg', 'wwwggggg', 'sssSSSSS', 'wkkktggt', 'hkkkhhkk'],
    'f': ['WWWWWW', 'gggggg', 'gBBBBg', 'gggggg', 'SSSSSS', 'tkggkt'],
    'g': ['WWWWW', 'gBBgG', 'ggggG', 'SSSSS', 'kggkk'],
    'h': ['WWWWW', 'gBBgG', 'SSSSS', 'kggkk'],
    'i': ['WWWW', 'gBgG', 'SSSS', 'kgkk'],
    'j': ['WWWW', 'gBgG', 'SSSS'],
    'k': ['WWW', 'gBG', 'SSS'],
    'l': ['WWW', 'SSS'],
    'm': ['WW', 'SS'],
}


def camper(T, x, row, size, what):
    """The camper `what` of VANS with its middle over the place (x, row) in its lane, where a metre is `size` pixels."""
    rows = VANS[what]
    T.sprite(rows, math.floor(x - len(rows[0]) / 2 + 0.5), math.floor(row + 0.45 * size + 0.5), INK)


BEAR_INK = dict(k=('ab_fur', 0.3), r=('ab_steel', 2.8), n=('ab_fur', 7.0))
BEARS = {'down': ['..rr.', '.kkkr', 'kkkkk', 'n.k.k'], 'mid': ['..rr.', 'kkkkr', 'nkkkk', '..k.k'], 'up': ['.kk..', 'nkkrr', '.kkkk', '.k..k']}

# ---- the picture

P_FOOT = np.interp(XX, [0, 14, 22, 46, 54, 63], [33, 32, 30, 30, 32, 33])

PLAN = {
    True: dict(
        sky=[(0, 0.0), (6, 1.0), (12, 2.75), (20, 6.0)],
        horizon=28, high=8.0,
        far=(dict(outline_=((16, 31), (20, 24), (23, 19), (25.6, 16), (28, 11), (29.4, 8.6), (31, 11.4), (34, 13.6), (37.6, 14), (40, 18), (43, 24), (47, 31)), ridge=((29.4, 8), (29, 14), (31, 20), (30, 31)), lit=7.0, dark=4.0, beds=0.5, ramp='ab_range', seed=3, tilt=-0.2),),
        far_ice=((((30, 10), (31.6, 11.6), (34, 13.4), (38, 13.6), (40, 17), (37.6, 18.6), (36.6, 21), (35, 22.4), (34, 25), (32.4, 26), (31.4, 22), (29.8, 17), (29, 13)), 2, 11),),
        near=(
            dict(outline_=((-8, 14), (-2, 9), (2, 6), (5, 5.5), (8, 2.5), (11, 2.5), (13, 6), (16, 8.5), (18, 13), (21, 17), (24, 23), (29, 31)), ridge=((9.5, 2), (9, 8), (11, 13), (9, 20), (12, 31)), seed=4, tilt=0.35, snow=14,
                 faces=((((-4, 12), (2, 10), (5, 16), (3, 31), (-4, 31)), 5.2), (((14, 18), (18, 19), (22, 31), (16, 31)), 3.6))),
            dict(outline_=((34, 31), (38, 24), (41, 18), (43, 16), (46, 10), (48, 7.5), (50, 2.5), (53, 1), (55, 3.5), (58, 5), (61, 9), (70, 15)), ridge=((53, 1), (52, 8), (55, 14), (53, 20), (56, 31)), seed=8, tilt=-0.3, snow=14, lit=7.0,
                 faces=((((41, 20), (45, 14), (46, 20), (44, 31), (38, 31)), 5.4), (((58, 9), (62, 14), (62, 31), (58, 31), (59, 18)), 3.8))),
        ),
        ice=((((12, 4.5), (14, 6.6), (16.4, 8.6), (18, 13), (20.4, 16), (19.6, 19), (17, 18), (16, 21.4), (13.4, 22), (12.6, 17), (11, 13), (11.4, 8)), 3, 4),
             (((58, 5), (61, 9), (64, 11), (64, 19), (61, 18), (59.6, 20), (57, 17), (56, 11), (55, 6)), 3, 9)),
        woods=(dict(crest=((0, 25), (10, 26), (20, 27.5), (30, 28.5), (40, 28), (50, 26.5), (64, 22)), foot=P_FOOT, far=True, tall=2.0, light=0.8),
               dict(crest=((0, 27), (3, 27), (4, 31), (7, 30), (9, 30), (10, 34), (13, 33.4), (14, 37), (15, 40), (16, 99)), foot=42, tall=4.0)),
        glade=(6, 46.5), right=dict(crest=((42, 99), (43, 38), (47, 34), (52, 31), (58, 28), (64, 25)), foot=45, tall=4.0, seed=6),
        flats=((0, 52), (6, 50.4), (11, 47.6), (14.4, 43), (18, 37), (23, 34), (29, 32), (31, 32.4), (28, 34.4), (23, 38), (22, 43), (24, 47), (31, 51), (42, 55), (53, 59), (62, 66), (0, 66)),
        threads=(((31, 32.4, 1), (25, 34.8, 1.8), (20.6, 38.2, 2.2), (18, 43, 3), (13, 49, 3), (5, 52.4, 3.4), (-6, 54.4, 4)), ((18.6, 43, 2), (19, 47.6, 3), (12, 53.6, 4), (2, 57, 4.4), (-8, 59, 5)),
                 ((19.6, 45, 2), (22.6, 50, 3), (20, 56.4, 4), (10, 61, 5), (-4, 64, 5)), ((23, 51, 2), (30, 55, 3.4), (33, 59, 4.4), (27, 63, 5), (18, 67, 5)), ((31, 55.6, 2), (40, 58.4, 3), (48, 62, 4), (54, 66, 4))),
        road=((34, 29.8), (36.6, 30.6), (39.6, 32.0), (40.6, 33.8), (38, 36.2), (32.4, 39.2), (29.4, 42.6), (32, 46.2), (40, 49.6), (52, 52.8), (66, 56), (84, 59.6)),
        rise=dict(crest=((29, 99), (30, 30), (33, 28.6), (36, 29), (38, 30.4), (38.5, 99)), foot=30.6, far=True, tall=1.0, light=0.2, seed=9),
        spruces=((46, 45, 9, 0.4), (49, 47, 12, 0.2), (14, 41, 8, 0.4), (12, 43, 11, 0.2)),
        bear=(4, 48),
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.0), (4, 2.0), (14, 2.25), (22, 3.5), (28, 5.5), (34, 7.25)],
    horizon=36, high=7.0,
    far=(dict(outline_=((14, 39), (19, 34), (22, 31), (25, 29), (27, 25.6), (28.4, 24.6), (30, 26.6), (33, 28), (37, 28.4), (40, 31), (44, 35), (48, 39)), ridge=((28, 24), (28, 29), (30, 33), (29, 41)), lit=7.0, dark=4.0, beds=0.5, ramp='ab_range', seed=3, tilt=-0.2),),
    far_ice=((((28.6, 26), (30, 26.4), (33, 27.8), (37, 28), (38, 29.6), (36, 31), (35, 32.6), (34, 33), (33, 35), (31, 36), (30, 32), (28.4, 29)), 2, 11),),
    near=(
        dict(outline_=((-8, 18), (-2, 12), (1, 8), (3, 4.5), (5, 2.5), (7, 2.5), (9, 6.5), (11, 10), (13, 14), (15, 19), (16.4, 25), (20, 31), (26, 39)), ridge=((5.6, 2), (5, 8), (7, 15), (5, 22), (8, 39)), seed=4, tilt=0.35, snow=16,
             faces=((((-4, 18), (1, 14), (2, 24), (1, 39), (-4, 39)), 5.2), (((10, 25), (14, 27), (18, 39), (12, 39)), 3.6))),
        dict(outline_=((34, 39), (40, 32), (45, 26), (47, 22), (48.4, 15), (51, 12), (53, 6), (55.4, 4), (57, 2), (58.6, 2), (60, 5), (62, 8), (70, 18)), ridge=((58, 2), (57, 10), (59.4, 17), (57, 26), (60, 39)), seed=8, tilt=-0.3, snow=16, lit=7.0,
             faces=((((44, 28), (49, 18), (50, 27), (48, 39), (40, 39)), 5.4), (((61, 14), (64, 18), (64, 39), (61, 39)), 3.8))),
    ),
    ice=((((8, 4.8), (10, 8.6), (12, 12), (14, 16), (15.6, 21), (14.6, 24), (13, 23), (12, 27), (9.6, 27), (9, 21), (7.4, 16), (7.6, 9)), 3, 4),
         (((52.6, 13), (54, 8), (56, 10), (57.4, 15), (58, 19), (56.6, 20), (55.4, 22.6), (53.4, 24), (52, 26), (50.6, 24), (51, 19)), 3, 12)),
    woods=(dict(crest=((0, 33), (10, 34), (20, 35), (30, 35.6), (40, 34.8), (50, 34.5), (64, 31)), foot=P_FOOT + 8, far=True, tall=2.0, light=0.8),
           dict(crest=((0, 35), (3, 35), (4, 38.4), (7, 38), (9, 38), (10, 41), (12.4, 41), (14, 45), (15, 99)), foot=48, tall=4.0)),
    glade=(6, 52.5), right=dict(crest=((46, 99), (47, 45), (50, 42), (54, 39), (59, 36), (64, 34)), foot=51, tall=4.0, seed=6),
    flats=((0, 57.4), (6, 56), (11, 53.4), (14.4, 49.6), (18, 44.6), (23, 41.8), (29, 40), (31, 40.4), (28, 42.2), (23, 45.6), (21.6, 50), (23, 54), (30, 58), (39, 62), (46, 66), (0, 66)),
    threads=(((31, 40.4, 1), (25, 42.6, 1.8), (20.6, 45.6, 2.2), (18, 50, 3), (13, 54.6, 3), (5, 57.8, 3.4), (-6, 59.6, 4)), ((18.6, 50, 2), (18.6, 54, 3), (12, 59, 4), (2, 62.4, 4.4), (-8, 64.4, 5)),
             ((19.6, 51, 2), (22, 56, 3), (19, 61.4, 4), (8, 66, 5)), ((23, 56.6, 2), (29, 60.4, 3.4), (33, 66, 4.4))),
    road=((34, 37.6), (36.6, 38.4), (39.6, 39.8), (40.6, 41.4), (38, 43.6), (32.4, 46.4), (29.4, 49.4), (32, 52.6), (40, 55.6), (52, 58.4), (66, 61.2), (84, 64.4)),
    rise=dict(crest=((29, 99), (30, 37.6), (33, 36.4), (36, 36.8), (38, 38.2), (38.5, 99)), foot=38.4, far=True, tall=1.0, light=0.2, seed=9),
    spruces=((49, 50, 8, 0.4), (52, 52, 10, 0.2), (13, 47, 8, 0.4), (11, 49, 10, 0.2)),
    bear=(4, 54),
)
# pose by pose, how many metres along the road the camper is and which drawing it is; None: out of sight behind the rise. Then it comes in again at the right, on the same lap
LAP = {True: [(8.4, 'a'), (9.3, 'a'), (10.2, 'b'), (11.2, 'b'), (12.3, 'c'), (13.5, 'c'), (14.8, 'd'), (16.2, 'd'), (18, 'e'), (20, 'e'), (22.5, 'f'), (25.5, 'g'), (29, 'g'), (33, 'h'), (37, 'i'), (41, 'i'), (46, 'j'), (52, 'j'), (59, 'k'), (67, 'k'), (78, 'l'),
              (92, 'l'), (110, 'm'), (136, 'm'), (175, 'm'), None, None, (3.8, 'a'), (4.7, 'a'), (5.6, 'a'), (6.5, 'a'), (7.5, 'a')]}
LAP[False] = LAP[True]
HEAD = ['down'] * 9 + ['mid'] + ['up'] * 12 + ['mid'] + ['down'] * 9        # the bear lifts its head as the camper rounds the bend, and lowers it when it has gone
ROADS = {}


def scene(art, p=0, van=True):
    P = PLAN[art]
    T = Tones()
    g = Ground(P['horizon'], P['high'])
    if art not in ROADS:
        ROADS[art] = Road(g, P['road'][::-1])
    road = ROADS[art]
    sky(T, P['sky'])
    for q in P['far']:
        mountain(T, foot=P['horizon'] + 5, **q)
    for pts, lip, seed in P['far_ice']:
        glacier(T, pts, lip, 0.3, ('ab_range', 2.6), seed, 0.0)
    for q in P['near']:
        mountain(T, foot=P['horizon'] + 6, **q)
    for pts, lip, seed in P['ice']:
        glacier(T, pts, lip, seed=seed)
    forest(T, **P['woods'][0])
    land = YY >= P['horizon'] + 2
    n = vn(XX, YY * 2.2, 5.0, 21)
    T.put(land, 'ab_icefields_meadow', whole(4.5 + 1.0 * (n > 0.62) - 1.0 * (n < 0.34), 2))
    x, y = P['glade']                                                  # a sunny opening behind the bear
    T.put(land & (np.hypot(np.clip(XX - x, 0, 99) / 8.6, (YY - y + 0.22 * (XX - x)) / 3.4) < 1.1 - 0.6 * vn(XX, YY * 1.6, 2.4, 5)), 'ab_icefields_meadow', 6.5)
    forest(T, **P['woods'][1])
    forest(T, **P['right'])
    for x, y, tall, light in P['spruces']:
        spruce(T, x, y, tall, light, seed=x)
    uncross(T)                                                         # everything so far stands still
    flats = poly(P['flats'], 1.4 * (vn(XX, YY, 2.6, 31) - 0.5))
    n = vn(XX, YY * 2.4, 4.0, 22)
    T.put(flats, 'ab_icefields_gravel', whole(4.2 + 1.0 * (n > 0.62) - 1.0 * (n < 0.34), 1))
    for i, q in enumerate(P['threads']):
        braid(T, q, flats, p, seed=i)
    road.paint(T)
    if van and LAP[art][p]:
        at, what = LAP[art][p]
        camper(T, *road.at(at)[:3], what)
    forest(T, **P['rise'])
    T.sprite(BEARS[HEAD[p]], *P['bear'], BEAR_INK)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley road')


if __name__ == '__main__':
    skies = {'clear day': [(y, pk.shade('ab_day', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems_, code_ = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems_, code_)
