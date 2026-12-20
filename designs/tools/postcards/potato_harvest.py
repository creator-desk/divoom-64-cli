"""potato-harvest: a harvester lifts a stream of potatoes from dark soil into a truck, dust in the low sun, blue mountains, gulls following; for the Idaho series on a 64x64 LED panel.

The picture: late afternoon in a potato field on the Snake River plain, seen from beside the rows, the sun low beyond the machines toward the panel's right edge. A wide flat field of dark
loam runs away to a range of blue mountains that pale into the gold haze at their foot. Across the middle the harvest passes from left to right: a cream tractor in front (a big rear wheel under
its glass cab, a long hood, a small front wheel, the exhaust stack) draws an invented two-row harvester behind it on a drawbar, plain galvanised grey with no badge, colours or lettering of any
maker: a long low body on two wheels a side, its front sloping down to the digging share in the soil, a short sorting deck on top at the back. From the deck the closed elevator rises at a
clear slope over an open teal truck keeping pace on the far side, its cab and window in front; a line of potatoes rides up the belt, drops off its head and lands on the rounded heap in the
bed. Potatoes the share has spilled lie in a loose row on the soil beside and behind the harvester. The low sun rims the machines' tops; gold dust hangs behind the harvester, backlit, and puffs
rise from the share and the wheels. Gulls follow: one wheels high over the field, one stands on the turned soil, and one drops in beside it. The two drivers show only as a head and
shoulders in their cabs.

The story, once a loop on the shared beat of three frames: the potatoes climb the boom and fall into the truck all the time; the field slides back under the machines, which hold their place;
the dust puffs roll back and thin; the high gull glides a wide circle; the other gull glides in low, lands, stands and pecks, and lifts off out of the panel's left edge before the loop ends. The
field moves one period of its texture a loop and the belt six potato spacings, so the loop has no seam.

The face: the same field from farther back, so the rose-and-gold sky holds the clock and date (id_golden 2.75 and up there, the sun's glow only adding light); everything that moves lies below
row 28.

One true scale. Every machine is laid out in metres (`machines`) and seen through one camera (`Cam`), the eye 8 m over the field (from the top of a potato cellar's earth bank), so that
people, machines and birds share it. The truck runs 9 m out on the far side, so that from this height a strip of soil shows between it and the harvester. In the art the harvester is 25 m off
at 4.5 px a metre (its 1.55 m body 7 rows), the tractor 24 m off at 4.6 (its cab roof 3.1 m, 14 rows), the truck 34 m off at 3.2 (its cab 3 m, 10 rows); a driver's head and shoulders,
0.7 m, are 2 to 3 rows. On the face the same machines are 3 m farther off: 3.6, 3.7 and 2.7 px a metre. A standing gull, 0.6 m long, is drawn 5 px long at the panel's foot, where a metre is
5 px: a little over life size, the least that reads; the high gull, 1.2 m across the wings, is 10 px at about 12 m from us.

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn (given a period here, so the field loops), ease, colours, whole, curve, Tones, uncross, sky, veil, and the
series' ramps used here. Its own: the camera and the solids it sees (Cam, Solids, machines), the range, the field and its clods, the potato belt and fall, the dust and the gulls."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'potato-harvest'
FRAMES, SPEED = 48, 200
META = {"title": "Potato Harvest", "category": "nature",
        "description": "A harvester lifts a stream of potatoes from dark Idaho soil into a truck driving alongside, gold dust in the low sun, blue mountains behind and gulls following. "
                       "#idaho #harvest #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')
# the lowest step of the sky's ramp safe behind TEXT (from the opener; checked in __main__)
SAFE = {'id_golden': 2.7}

pk.register_ramps({
    # ---- from the opener
    # golden hour: blue (0-1), periwinkle (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'id_golden': pk.make_ramp(['#3E5CB0', '#7C88C8', '#C89AB8', '#FFB884', '#FFD27A', '#FFF0C0']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # fieldstone, walls: here galvanised steel: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # aqua cloth: here the truck's paint: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # wool, grey and white: here the gulls: slate (0-1), grey violet (2-3), grey (4-5), silver (6-7), pale (8-9), cream (10)
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # snow on the far peaks: blue shade (0-3), lilac (4-6), rose white (7-8), white (9-10)
    'id_snow': pk.make_ramp(['#28326C', '#5664A4', '#8C98CA', '#C6C6E4', '#F6D6DC', '#FFF6EE']),
    # ---- this design's own
    # the blue range in the evening: deep blue shade (0-2), blue (3-4), haze blue (5-6), lilac haze (7-8), rose haze (9-10)
    'id_potato_range': pk.make_ramp(['#1E2C6A', '#34509A', '#5676BA', '#8498CC', '#B4AED6', '#E6C6D2']),
    # dust in the low sun: umber (0-1), brown gold (2-3), ochre (4-5), gold (6-7), pale gold (8-9), cream (10)
    'id_potato_dust': pk.make_ramp(['#4A3424', '#7E5C34', '#B88A46', '#E2B260', '#F6D48E', '#FFF0CC']),
    # the field's loam in the low sun: ink (0-1), dark brown (2-3), umber (4-5), warm brown (6-7), gold brown on lit crests (8-9), dust gold (10)
    'id_potato_soil': pk.make_ramp(['#1A1016', '#38241E', '#5C3C2A', '#8C5C38', '#C08C4E', '#ECC27C']),
    # potato skins: dark (0-1), russet (2-3), tan (4-5), buff (6-7), pale (8-9), cut white (10)
    'id_potato_spud': pk.make_ramp(['#2E1E1C', '#5E3E2E', '#8E6A48', '#B8946A', '#DCC09A', '#F6EAD0']),
})
FINE = ('id_golden', 'id_potato_range', 'id_potato_dust')                     # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0, period=None):
    """Smooth value noise in 0..1 on arrays, features about `scale` across; period: lattice cells after which it repeats along x."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    x1 = x0 + 1
    if period:
        x0, x1 = np.mod(x0, period), np.mod(x1, period)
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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4, only=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on still parts only (only: a mask it may change)."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        if only is not None:
            whole_ &= only[1:-1, :-2]
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, glow=None, ramp='id_golden'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round the low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the camera and what it sees

class Cam:
    """A pinhole camera `eye` metres over the field, its horizon on row `horizon`, `f` px a radian, looking level. The machines' own frame is laid on the field: u along the rows (the way they drive),
    w across them (to the right of the way they drive), y up; `at` is its origin (metres right, metres ahead of the camera) and `turn` the rows' heading, radians to the left of straight ahead."""

    def __init__(self, horizon, f, eye, at, turn, cx=31.5):
        self.horizon, self.f, self.eye, self.cx = horizon, f, eye, cx
        sa, ca = np.sin(turn), np.cos(turn)
        self.U = np.array([-sa, ca])            # (x right, z ahead) of u
        self.W = np.array([ca, sa])             # and of w
        self.at = np.array(at, float)
        dx, dy, dz = (XX + 0.5 - cx) / f, -(YY + 0.5 - horizon) / f, np.ones((N, N))
        n = np.sqrt(dx * dx + dy * dy + dz * dz)
        dx, dy, dz = dx / n, dy / n, dz / n
        o = -self.at
        self.o = np.array([o @ self.U, eye, o @ self.W])                                         # the eye in the machines' frame (u, y, w)
        self.d = np.stack([dx * self.U[0] + dz * self.U[1], dy, dx * self.W[0] + dz * self.W[1]])  # each pixel's ray, (3, N, N)

    def screen(self, u, y, w):
        """The pixel (column, row) and px a metre of a point in the machines' frame."""
        X = self.at[0] + u * self.U[0] + w * self.W[0]
        Z = self.at[1] + u * self.U[1] + w * self.W[1]
        return self.cx - 0.5 + self.f * X / Z, self.horizon - 0.5 + self.f * (self.eye - y) / Z, self.f / Z

    def world(self, v):
        """A direction in the machines' frame from one given as (x right, y up, z ahead)."""
        x, y, z = v
        return np.array([x * self.U[0] + z * self.U[1], y, x * self.W[0] + z * self.W[1]])


class Solids:
    """Simple solids in the machines' frame, each with a material, found along each pixel's ray: boxes (turned about any axes), wheels (round along w) and lumps (ellipsoids). trace() keeps for each pixel
    the nearest: its distance, normal, material and the hit point."""

    def __init__(self):
        self.items = []

    def box(self, mat, c, half, axes=None):
        A = np.eye(3) if axes is None else np.array(axes, float)
        A = A / np.linalg.norm(A, axis=1, keepdims=True)
        self.items.append(('box', mat, np.array(c, float), np.array(half, float), A))

    def slab(self, mat, a, b, wide, thick):
        """A box from point a to point b (u, y, w), `wide` across in w-ish, `thick` deep: a boom or a drawbar."""
        a, b = np.array(a, float), np.array(b, float)
        ax = (b - a) / np.linalg.norm(b - a)
        side = np.cross(ax, [0, 1, 0])
        if np.linalg.norm(side) < 1e-6:
            side = np.array([1.0, 0, 0])
        side /= np.linalg.norm(side)
        up = np.cross(side, ax)
        self.box(mat, (a + b) / 2, (np.linalg.norm(b - a) / 2, wide / 2, thick / 2), (ax, side, up))

    def wheel(self, mat, u, y, r, w0, w1):
        self.items.append(('wheel', mat, (u, y, r, w0, w1)))

    def lump(self, mat, c, radii):
        self.items.append(('lump', mat, np.array(c, float), np.array(radii, float)))

    def hits(self, o, d):
        """Each solid's hit along rays from o (3,) or (3, ...) in directions d: a list of (t, normal (3, ...), material, point)."""
        out = []
        O = o.reshape(3, *([1] * (d.ndim - 1))) if o.ndim == 1 else o
        for item in self.items:
            kind, mat = item[0], item[1]
            if kind == 'box':
                c, h, A = item[2], item[3], item[4]
                oo = np.tensordot(A, O - c.reshape(3, *([1] * (d.ndim - 1))), 1)
                dd = np.tensordot(A, d, 1)
                with np.errstate(divide='ignore', invalid='ignore'):
                    inv = 1.0 / np.where(np.abs(dd) < 1e-9, 1e-9, dd)
                t1, t2 = (-h.reshape(3, *([1] * (d.ndim - 1))) - oo) * inv, (h.reshape(3, *([1] * (d.ndim - 1))) - oo) * inv
                tn, tf = np.minimum(t1, t2), np.maximum(t1, t2)
                t0, t9 = tn.max(0), tf.min(0)
                ok = (t9 >= t0) & (t0 > 1e-4)
                k = tn.argmax(0)
                sgn = -np.sign(np.take_along_axis(dd, k[None], 0)[0])
                nrm = np.zeros_like(d)
                for i in range(3):
                    nrm += (k == i) * sgn * A[i].reshape(3, *([1] * (d.ndim - 1)))
                t = np.where(ok, t0, np.inf)
            elif kind == 'wheel':
                u, y, r, w0, w1 = item[2]
                ou, oy, ow = O[0] - u, O[1] - y, O[2]
                du, dy, dw = d[0], d[1], d[2]
                a = du * du + dy * dy
                b = 2 * (ou * du + oy * dy)
                cc = ou * ou + oy * oy - r * r
                disc = b * b - 4 * a * cc
                with np.errstate(invalid='ignore', divide='ignore'):
                    tc = (-b - np.sqrt(np.where(disc > 0, disc, 0))) / (2 * np.where(a > 1e-9, a, 1e-9))
                wc = ow + tc * dw
                ok_c = (disc > 0) & (tc > 1e-4) & (wc >= w0) & (wc <= w1)
                t = np.where(ok_c, tc, np.inf)
                nrm = np.stack([(ou + tc * du) / r, (oy + tc * dy) / r, 0 * du])
                for wp, sg in ((w0, -1.0), (w1, 1.0)):
                    with np.errstate(divide='ignore', invalid='ignore'):
                        tp = (wp - ow) / np.where(np.abs(dw) < 1e-9, 1e-9, dw)
                    pu, py = ou + tp * du, oy + tp * dy
                    ok_p = (tp > 1e-4) & (pu * pu + py * py <= r * r) & (tp < t)
                    t = np.where(ok_p, tp, t)
                    nrm = np.where(ok_p[None], np.stack([0 * du, 0 * du, sg + 0 * du]), nrm)
            else:
                c, rad = item[2], item[3]
                oo = (O - c.reshape(3, *([1] * (d.ndim - 1)))) / rad.reshape(3, *([1] * (d.ndim - 1)))
                dd = d / rad.reshape(3, *([1] * (d.ndim - 1)))
                a = (dd * dd).sum(0)
                b = 2 * (oo * dd).sum(0)
                cc = (oo * oo).sum(0) - 1
                disc = b * b - 4 * a * cc
                tl = (-b - np.sqrt(np.where(disc > 0, disc, 0))) / (2 * a)
                ok = (disc > 0) & (tl > 1e-4)
                t = np.where(ok, tl, np.inf)
                p = oo + tl * dd
                nrm = p / rad.reshape(3, *([1] * (d.ndim - 1)))
                nrm = nrm / np.maximum(np.linalg.norm(nrm, axis=0), 1e-9)
            out.append((t, nrm, mat))
        return out

    def trace(self, o, d):
        best_t = np.full(d.shape[1:], np.inf)
        best_n = np.zeros_like(d)
        best_m = np.full(d.shape[1:], '', dtype=object)
        for t, nrm, mat in self.hits(o, d):
            near = t < best_t
            best_t = np.where(near, t, best_t)
            best_n = np.where(near[None], nrm, best_n)
            best_m = np.where(near, mat, best_m)
        O = o.reshape(3, *([1] * (d.ndim - 1))) if o.ndim == 1 else o
        return best_t, best_n, best_m, O + d * np.where(np.isfinite(best_t), best_t, 0)

    def blocked(self, o, d):
        """Whether anything lies along rays from points o (3, ...) toward d (3,)."""
        D = np.broadcast_to(d.reshape(3, *([1] * (o.ndim - 1))), o.shape)
        t = np.full(o.shape[1:], np.inf)
        for tt, _, _ in self.hits(o, D):
            t = np.minimum(t, tt)
        return np.isfinite(t)


# ---- the machines, in metres: u along the rows (forward), y up, w across (right); the harvester's axle at u = 0 on its lane's middle

BOOM = ((0.3, 2.0, -1.2), (2.0, 4.4, -8.4))          # the side elevator's belt: from its foot at the back of the sorting deck to its head over the truck's bed
BOOM_WIDE, BOOM_THICK = 0.9, 0.4
TRUCK_W = -9.0                                         # the truck's lane, alongside on the harvester's far side, on the lifted rows
BED = dict(u=(-1.4, 3.6), y=(1.15, 2.45), w=(TRUCK_W - 1.2, TRUCK_W + 1.2))
HEAP = ((1.6, 2.4, TRUCK_W), (2.3, 0.6, 1.05))         # the heap of potatoes above the bed's rim: highest under the boom's head
TRACTOR_W = 1.9                                        # the tractor runs offset on the near side, in the furrows beside the two rows being lifted
HEADS = {'tractor': (8.8, 2.4, TRACTOR_W + 0.8), 'truck': (4.75, 2.35, TRUCK_W + 1.25)}   # where each driver's head shows, on the near glass


def machines():
    S = Solids()
    # the harvester, plain galvanised grey: a long low body on two wheels a side, its front sloping down to the digging share in the soil, a short sorting deck on top at the back
    S.box('harvester', (2.4, 1.05, 0), (2.4, 0.5, 1.4))
    S.slab('harvester', (4.5, 1.3, 0), (6.1, 0.45, 0), 2.8, 0.55)
    S.slab('dark', (5.8, 0.45, 0), (7.0, -0.05, 0), 1.4, 0.22)
    S.box('deck', (1.55, 1.85, 0), (1.25, 0.3, 1.2))
    S.box('web', (1.55, 2.17, 0), (1.15, 0.03, 1.05))
    S.slab('dark', (6.0, 0.9, 0.4), (8.0, 0.75, TRACTOR_W), 0.2, 0.18)
    for u in (0.9, 3.2):
        for w0, w1 in ((-1.8, -1.42), (1.42, 1.8)):
            S.wheel('tyre', u, 0.6, 0.6, w0, w1)
    # its side elevator, swung out over the truck: a closed belt casing, dark below, its top carrying the potatoes; a strut under it from the body
    a, b = (np.array(q, float) for q in BOOM)
    S.slab('belt', a, b, BOOM_WIDE, BOOM_THICK)
    S.slab('dark', (0.6, 1.5, -1.3), (1.3, 3.4, -5.2), 0.12, 0.12)
    # the truck: an open box bed heaped with potatoes, the cab in front with a window, in a faded teal
    (u0, u1), (y0, y1), (w0, w1) = BED['u'], BED['y'], BED['w']
    S.box('bed', ((u0 + u1) / 2, (y0 + y1) / 2, TRUCK_W), ((u1 - u0) / 2, (y1 - y0) / 2, (w1 - w0) / 2))
    S.lump('heap', *HEAP)
    S.box('dark', (1.6, 0.95, TRUCK_W), (3.8, 0.2, 0.75))
    S.box('cab', (4.8, 1.95, TRUCK_W), (1.0, 1.05, 1.15))
    S.box('truck', (6.35, 1.35, TRUCK_W), (0.6, 0.45, 1.05))
    S.box('glass', (4.85, 2.4, TRUCK_W + 1.17), (0.6, 0.38, 0.03))
    S.box('glass', (5.82, 2.4, TRUCK_W), (0.03, 0.38, 0.95))
    for u in (-0.85, 6.0):
        S.wheel('tyre', u, 0.55, 0.55, TRUCK_W - 1.1, TRUCK_W + 1.1)
    # the tractor ahead: a big rear wheel under the glass cab and its roof, a long hood ahead of it, a small front wheel, the exhaust stack
    S.box('glass', (8.7, 2.25, TRACTOR_W), (0.75, 0.65, 0.8))
    S.box('tractor', (8.7, 2.98, TRACTOR_W), (0.88, 0.08, 0.92))
    S.box('tractor', (8.7, 1.48, TRACTOR_W), (0.78, 0.14, 0.82))
    S.box('tractor', (10.85, 1.3, TRACTOR_W), (1.45, 0.42, 0.45))
    S.box('dark', (10.7, 0.75, TRACTOR_W), (1.2, 0.16, 0.3))
    S.box('dark', (10.3, 2.05, TRACTOR_W + 0.25), (0.2, 0.42, 0.06))
    S.wheel('tyre', 8.6, 0.88, 0.88, TRACTOR_W - 1.1, TRACTOR_W + 1.1)
    S.box('tractor', (8.6, 1.9, TRACTOR_W), (0.9, 0.06, 1.12))
    S.wheel('tyre', 11.8, 0.5, 0.5, TRACTOR_W - 0.85, TRACTOR_W + 0.85)
    return S


# each material: (ramp, step in shade, steps the sun adds at full face-on light)
MATS = {
    'harvester': ('id_stone', 4.4, 4.0), 'rail': ('id_steel', 2.6, 3.0), 'web': ('id_steel', 1.4, 1.0), 'dark': ('id_steel', 1.0, 2.2), 'tyre': ('id_steel', 0.6, 1.4),
    'belt': ('id_steel', 1.0, 0.8), 'deck': ('id_stone', 5.0, 3.6), 'bed': ('id_teal', 2.8, 3.0), 'heap': ('id_potato_spud', 3.4, 3.4), 'truck': ('id_teal', 3.2, 3.6), 'cab': ('id_teal', 3.8, 3.6), 'glass': ('id_steel', 2.2, 1.6),
    'tractor': ('id_white', 4.2, 4.6),
}
SUN = (0.36, 0.14, 0.92)                                # toward the sun (x right, y up, z ahead): low ahead, just off the panel's right edge


# ---- the picture's parts

PLAN = {
    True: dict(sky=[(0, 3.7), (6, 4.2), (14, 5.0), (22, 5.9)], horizon=22, glow=(70, 7, 24, 4.0, 0.9),
               cam=dict(horizon=22, f=110, eye=8.0, at=(-5.66, 24.28), turn=-1.4),
               range=dict(peaks=[(-6, 11, 0.55, 0.6), (6, 13, 0.7, 0.45), (17, 9, 0.6, 0.5), (29, 12, 0.45, 0.7), (40, 8, 0.65, 0.5), (52, 12, 0.5, 0.6), (63, 10, 0.6, 0.5)],
                          hills=[(0, 19), (12, 18), (24, 20), (36, 18.5), (48, 19.5), (63, 18)], snow=3),
               haze=1.0, gulls=((30, 5, 14, 2), (6, 63), ((-9, 57), (23, 62), (-14, 55))),
               dust=[(6.6, -0.8, -0.45, 0.10, 1.6), (0.9, -1.6, -0.5, 0.12, 1.8), (-0.85, TRUCK_W - 0.8, -0.4, 0.10, 1.4)]),
    False: dict(sky=[(0, 2.2), (4, 2.75), (16, 2.75), (26, 3.0), (32, 3.9)], horizon=32, glow=(66, 20, 18, 3.6, 0.9),
                cam=dict(horizon=32, f=100, eye=8.0, at=(-5.2, 27.56), turn=-1.4),
                range=dict(peaks=[(-4, 27, 0.5, 0.55), (7, 28, 0.6, 0.45), (56, 26, 0.55, 0.5), (66, 27, 0.5, 0.5), (22, 29, 0.45, 0.55), (36, 28, 0.5, 0.45), (46, 29, 0.5, 0.5)],
                           hills=[(0, 31), (14, 30.5), (28, 31.2), (42, 30.5), (54, 31), (63, 30.5)], snow=2),
                haze=0.6, gulls=((30, 31.5, 18, 1.0), (6, 63), ((-9, 58), (22, 62), (-14, 56))),
                dust=[(6.6, -0.8, -0.4, 0.08, 1.6), (0.9, -1.6, -0.45, 0.10, 1.8), (-0.85, TRUCK_W - 0.8, -0.35, 0.08, 1.4)]),
}


def ranges(T, peaks, hills, horizon, snow=3, seed=3):
    """The blue range across the far end of the field, against the low sun: peaks (column, summit row, fall a column to the left, to the right), each a hazy blue silhouette, its sunward right face a
    step paler with a thin bright rim along the ridge, a few gullies leaning down on the left faces; old snow on the highest summits in lilac shade; paler and warmer toward the foot in the haze;
    a nearer line of low blue foothills in front."""
    rows = np.stack([y + np.where(XX < x, (x - XX) * l, (XX - x) * r) for x, y, l, r in peaks])
    rows = rows + 0.8 * (vn(XX * 1.6, 0 * XX, 1.6, seed) - 0.5)
    top = rows.min(0)
    owner = rows.argmin(0)
    px = np.array([p[0] for p in peaks], float)[owner]
    py = np.array([p[1] for p in peaks], float)[owner]
    on = (YY >= np.round(top)) & (YY < horizon)
    sunny = XX > px - 0.15 * (YY - py)
    gully = (vn(XX * 2.2 - 0.6 * YY, YY * 0.35, 1.0, seed + 1) > 0.74) & ~sunny
    base = np.clip((YY - py) / 12.0, 0, 1)
    s = np.where(sunny, 3.4, 2.6) - 0.8 * gully + 2.4 * base
    mist = np.clip((YY - (horizon - 9)) / 9.0, 0, 1) ** 1.4          # the air between: the range pales toward its foot until it is the haze itself
    s = s + 4.2 * mist
    T.put(on, 'id_potato_range', whole(s, 4))
    edge = on & (YY - np.round(top) < 1) & sunny
    T.put(edge, 'id_potato_range', whole(s + 2.0, 4))
    hi = np.array([p[1] for p in peaks]).min() + 1
    cap = on & (YY - top < snow) & (py <= hi + 2) & (vn(XX * 1.3, YY * 2.0, 1.0, seed + 4) > 0.42)
    T.put(cap, 'id_snow', np.where(sunny, 5.2, 4.2))
    hl = curve(hills, XX) + 0.9 * (vn(XX * 1.1, 0 * XX, 2.4, seed + 5) - 0.5)
    on2 = (YY >= np.round(hl)) & (YY < horizon)
    T.put(on2, 'id_potato_range', whole(3.6 + 1.0 * (vn(XX * 0.7, YY, 3.0, seed + 6) - 0.5) + 4.2 * mist, 4))


SCROLL = 6.4                       # metres the field slides back under the machines in a loop: one period of its noise


def clods(u, w):
    """The turned soil's height (in noise units) at (u, w): clods of two sizes, repeating every SCROLL metres along the rows."""
    return vn(u / 0.32, w / 0.32, 1.0, 23, period=20) + 0.5 * vn(u / 0.16, w / 0.16, 1.0, 24, period=40)


def field(T, cam, S, p, sun):
    """The field where the rays meet the ground: ridged rows (0.9 m apart) running away toward the range, their tops lit gold on the sunward side and the furrows in brown shade, averaged over each
    pixel's width so that far rows close into one band; the lifted rows on the near left as loose, paler turned soil with the tracks of the last pass; the machines' long shadows; haze toward the
    foot of the range. The soil slides back under the machines, SCROLL metres a loop."""
    o, d = cam.o, cam.d
    down = d[1] < -1e-4
    t = np.where(down, -o[1] / np.where(down, d[1], -1), np.inf)
    u = o[0] + t * d[0]
    w = o[2] + t * d[2]
    t = np.where(down, t, 3000.0)
    on = YY >= cam.horizon
    du = u + SCROLL * p / BEATS
    # each pixel's footprint across the rows, for the average
    fw = np.abs(np.gradient(np.where(on, w, 0), axis=1)) + np.abs(np.gradient(np.where(on, w, 0), axis=0))
    fw = np.clip(fw, 0.05, 3.0)
    P, A = 0.9, 0.12
    lit = np.zeros((N, N))
    for k in np.linspace(-0.5, 0.5, 7):
        q = 2 * np.pi * (w + k * fw) / P
        slope = -A * 2 * np.pi / P * np.sin(q)                     # the ridge's rise across the rows
        lam = (sun[1] - slope * sun[2]) / np.sqrt(1 + slope ** 2)  # the low sun on each side of a ridge
        lit += np.clip(lam, 0, 1) * 0.5 + 0.5 * np.clip(np.cos(q), 0, 1) ** 3      # the side the sun reaches, and the crest's rim against the low sun
    lit /= 7
    ridged = (w > 1.0) | ((np.abs(w) <= 1.0) & (u > 6.9))
    clod = vn(du / 0.4, w / 0.4, 1.0, 21, period=int(round(SCROLL / 0.4)))
    ridge = 2.0 + 7.4 * lit + 0.6 * (clod - 0.5)
    # turned soil: clods whose sunward faces catch the low light
    e = 0.05
    gu = (clods(du + e, w) - clods(du - e, w)) / (2 * e) * 0.06
    gw = (clods(du, w + e) - clods(du, w - e)) / (2 * e) * 0.06
    cl = (sun[1] - gu * sun[0] - gw * sun[2]) / np.sqrt(1 + gu * gu + gw * gw)
    loose = 3.4 + 4.6 * np.clip(cl, 0, 1) + 0.4 * (clod - 0.5)
    # the last pass's tyre tracks, and the truck's own behind it
    for c in (-3.4, -4.4, -5.9, -6.9):
        loose = np.where(np.abs(w - c) < 0.22, loose - 0.9, loose)
    for c in (TRUCK_W - 0.8, TRUCK_W + 0.8):
        loose = np.where((np.abs(w - c) < 0.24) & (u < 3.5), loose - 1.0, loose)
    s = np.where(ridged, ridge, loose) + 1.1
    far = np.clip((t - 25) / 160.0, 0, 1) ** 0.7
    s = s * (1 - far) + 5.8 * far
    # the low sun's sheen on the soil below it, strongest far off toward the right
    s = s + 1.4 * np.exp(-((XX - cam.sun_x) / 30.0) ** 2) * np.clip(1.2 - (YY - cam.horizon) / 30.0, 0, 1)
    # shadows of the machines, toward the right and away from us
    pts = np.stack([u, 0 * u + 0.02, w])
    sh = S.blocked(pts, sun) & on & (t < 60)
    s = np.where(sh, s - 1.6, s)
    T.put(on, 'id_potato_soil', whole(s, 2))
    # the potatoes the share has just lifted, lying in a loose row on the soil behind the harvester before the gulls find them
    cu, cw = np.mod(np.floor(du / 0.4), 16), np.floor(w / 0.35)
    row = on & (((np.abs(w) < 0.75) & (u < -0.3) & (u > -14)) | ((w > 1.5) & (w < 2.2) & (u < 6.2) & (u > -14))) & (_hash(cu, cw, 31) > 0.55)
    T.put(row, 'id_potato_spud', whole(np.where(sh, 4.4, 6.2) + 1.0 * _hash(cu, cw, 32), 2))
    return on


SPACE = 0.55                       # metres between potatoes on the belt
BELT = 6 * SPACE / BEATS           # the belt moves six potatoes a loop
WEB = 4 * 0.6 / BEATS              # the sieve web four of its 0.6 m spacings


def spuds(s, c, p, speed, space, seed):
    """Potatoes riding a belt at (along, across) metres: 0..1, how much potato each point shows, the belt moving `speed` metres a pose; rows `space` apart, each potato a little off its row."""
    k = np.floor((s - speed * p) / space)
    f = (s - speed * p) / space - k
    lane = np.floor(c / 0.32)
    jit = _hash(k, lane, seed)
    on = np.abs(f - 0.4 - 0.2 * jit) < 0.34
    return on & (_hash(k, lane, seed + 1) > 0.12)


def shade_machines(T, cam, S, sun, p=0):
    """The machines through the camera: each solid's face in its material, lit by the low sun along its own ramp; the belt's top and the sieve web carry potatoes; the cab glass holds the sky's light."""
    t, n, m, pt = S.trace(cam.o, cam.d)
    hit = np.isfinite(t)
    lam = np.clip(np.tensordot(sun, n, 1), 0, 1)
    up = np.clip(n[1], 0, 1)
    for mat, (ramp, base, gain) in MATS.items():
        here = hit & (m == mat)
        if here.any():
            T.put(here, ramp, whole(base + gain * lam + 0.9 * up, 2))
    # the low sun ahead rims each machine's edges that face it (up and to the right), where the sky or the field shows past them
    farther = np.where(hit, t, np.inf)
    rim = np.zeros((N, N), bool)
    for dx, dy in ((1, 0), (1, -1), (0, -1)):
        nb = np.roll(np.roll(farther, -dy, 0), -dx, 1)
        rim |= hit & (nb > farther + 1.5)
    rim[:, -1] = rim[-1, :] = False
    rim &= (m != 'rail') & (m != 'belt')
    T.step[rim] = np.clip(T.step[rim] + 2.6, 0, 10)
    # wheel hubs on the tyres' outer faces
    hub = hit & (m == 'tyre') & (np.abs(n[2]) > 0.9)
    if hub.any():
        for u, y, r in [(it[2][0], it[2][1], it[2][2]) for it in S.items if it[0] == 'wheel']:
            near = hub & (np.hypot(pt[0] - u, pt[1] - y) < 0.5 * r)
            T.put(near, 'id_stone', whole(3.6 + 3.0 * lam, 2))
    # the harvester's body: a pale top rail along its flank, catching the sky
    flank = hit & (m == 'harvester') & (up < 0.5)
    T.step[flank & (pt[1] > 1.36)] = np.clip(T.step + 1.2, 0, 10)[flank & (pt[1] > 1.36)]
    # potatoes on the sorting deck's web, moving back to the elevator's foot
    web = hit & (m == 'web')
    T.put(web, 'id_potato_spud', 3.4)
    T.put(web & spuds(-pt[0], pt[2], p, WEB, 0.6, 7), 'id_potato_spud', 5.6)
    # the elevator: its casing dark, the belt on top lit by the sky, a line of potatoes riding up it
    a, b = (np.array(q, float) for q in BOOM)
    ax = (b - a) / np.linalg.norm(b - a)
    rel = pt - a.reshape(3, 1, 1)
    along = np.tensordot(ax, rel, 1)
    belt = hit & (m == 'belt') & (up > 0.3)
    T.put(belt, 'id_steel', whole(2.4 + 1.0 * lam, 2))
    f = np.mod((along - BELT * p) / SPACE, 1.0)
    T.put(belt & (f < 0.42), 'id_potato_spud', 7.4)
    # the bed's top rail, and the heap as separate potatoes with dark gaps between
    rim = hit & (m == 'bed') & (pt[1] > BED['y'][1] - 0.2)
    T.put(rim, 'id_teal', whole(3.0 + 2.4 * lam, 2))
    heap = hit & (m == 'heap')
    lumps = vn(pt[0] / 0.16, pt[2] / 0.16, 1.0, 11)
    T.step[heap] = np.clip(T.step + 1.4 * up + np.where(lumps < 0.3, -1.0, np.where(lumps > 0.7, 0.8, 0)), 0, 10)[heap]      # rounded: lit on its crown
    glass = hit & (m == 'glass')
    T.put(glass, 'id_steel', whole(np.where(pt[1] > 2.45, 5.4, 4.0) + 1.0 * lam, 2))      # the glass gives back the evening sky, paler in its upper half
    return hit, m, pt, n


def falling(T, cam, p):
    """The potatoes leaving the belt's head: each carried on a little and dropping into the heap, drawn as one pixel with a softer one above it."""
    a, b = (np.array(q, float) for q in BOOM)
    L = np.linalg.norm(b - a)
    ax = (b - a) / L
    flat = np.array([ax[0], 0, ax[2]]) / np.hypot(ax[0], ax[2])
    first = int(np.ceil((L - BELT * p) / SPACE))
    for j in range(first, first + 4):
        s = j * SPACE + BELT * p
        k = (s - L) / SPACE                      # potatoes' spacings since it left the head
        q = b + flat * 0.25 * k + np.array([0, -0.10 - 0.55 * k * k, 0])
        if q[1] < HEAP[0][1] + HEAP[1][1] * 0.6:
            continue
        x, y, _ = cam.screen(*q)
        T.dot(x, y, 'id_potato_spud', 7.0)
        T.dot(x + 1, y, 'id_potato_spud', 5.0)


# ---- what lives and moves over the field

def dust_at(cam, p, sources, life=24, every=4):
    """Gold dust as a thickness 0..1 per pixel: puffs born every `every` poses at each source (u, w on the ground, and the screen drift (right, up) a pose), each a soft round that swells, climbs,
    drifts downwind and thins over `life` poses. Births repeat each loop, so the dust loops with no seam."""
    thick = np.zeros((N, N))
    for j, (u, w, dx, dy, big) in enumerate(sources):
        x0, y0, sc = cam.screen(u, 0.3, w)
        for b in range(0, BEATS, every):
            age = (p - b - 2 * j) % BEATS
            if age >= life:
                continue
            q = age / life
            r = big * sc * (0.25 + 0.75 * q ** 0.6)
            x, y = x0 + dx * age, y0 - dy * age - 0.4 * r
            a = 0.9 * (1 - q) ** 1.2 * min(1.0, age / 3.0 + 0.3)
            thick += a * np.exp(-((XX - x) ** 2 + ((YY - y) * 1.3) ** 2) / (r * r))
    return np.clip(thick, 0, 1)


def veil(im, thick, ramp='id_potato_dust', step=8.4, most=0.6, levels=5):
    """Lay the dust over a coloured picture as a veil: each pixel mixed toward one gold step by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# gulls, flying right (mirrored to fly left): w white, W shaded white, g grey wing, G darker grey, k black tip, y bill, l legs
GULL = {
    'glide': ['kgG....Ggk',
              '..gGwwGg..',
              '....WWwy..'],
    'glide2': ['.gG....Gg.',
               'k.gGwwGg.k',
               '....WWwy..'],
    'stand': ['...ww',
              'kgGwy',
              '.WWw.',
              '..l..'],
    'peck': ['.....',
             'kgGww',
             '.WWwy',
             '..l..'],
    'land': ['k.......k',
             '.gG...Gg.',
             '...gww...',
             '...Wwy...',
             '...l.l...'],
}
GULL_INK = dict(w=('id_wool', 9.4), W=('id_wool', 6.8), g=('id_wool', 5.6), G=('id_wool', 4.2), k=('id_wool', 0.8), y=('id_potato_dust', 7.0), l=('id_potato_dust', 5.0))


def gull_at(p, wheel, rest, lander):
    """Where each gull is at pose p, as (drawing, column, foot row, flip): one wheels a wide flat circle on the shared beat; one stands on the turned soil, pecking now and then; one glides in, lands
    beside it, stands, and lifts off again out of the panel's left edge before the loop ends."""
    out = []
    cx, cy, rx, ry = wheel
    a = 2 * np.pi * p / BEATS
    x, y = cx + rx * np.cos(a), cy + ry * np.sin(a)
    out.append(('glide' if p % 8 < 5 else 'glide2', int(round(x)) - 5, int(round(y)), np.sin(a) < 0))
    x, y = rest
    out.append(('peck' if p % 10 in (6, 7) else 'stand', x, y, False))
    (x0, y0), (x1, y1), (x2, y2) = lander
    if p < 10:
        q = ease(p / 10)
        out.append(('glide' if p < 7 else 'land', int(round(x0 + (x1 - x0) * q)) - 4, int(round(y0 + (y1 - y0) * q ** 0.8)), False))
    elif p < 24:
        out.append(('peck' if p in (16, 17) else 'stand', x1 - 2, y1, True))
    elif p < 30:
        q = ease((p - 24) / 6)
        out.append(('land' if p < 26 else 'glide', int(round(x1 + (x2 - x1) * q)) - 4, int(round(y1 + (y2 - y1) * q ** 0.7)), True))
    return out


def drivers(T, cam, S):
    """The two drivers, seen only as a head and shoulders through their cabs' glass: the tractor's from behind, the truck's through its side window."""
    looks = {'tractor': [('id_fur', 0.8), ('id_fur', 1.4), ('id_denim', 2.4)], 'truck': [('id_fur', 1.0), ('id_skin', 3.0), ('id_denim', 3.0)]}
    for who, (u, y, w) in HEADS.items():
        x, r, _ = cam.screen(u, y, w)
        x, r = int(round(x)), int(round(r))
        hair, face, shirt = looks[who]
        for dx, dy, (ramp, step) in ((0, 0, hair), (0, 1, face if who == 'truck' else hair), (-1, 2, shirt), (0, 2, shirt), (1, 2, shirt)):
            if T.name[r + dy, x + dx] == T.index('id_steel') and T.step[r + dy, x + dx] >= 3.4:
                T.dot(x + dx, r + dy, ramp, step)


_SOLIDS = {}


def setup(art):
    if art not in _SOLIDS:
        P = PLAN[art]
        cam = Cam(**P['cam'])
        cam.sun_x = P['glow'][0]
        _SOLIDS[art] = (cam, machines(), cam.world(np.array(SUN) / np.linalg.norm(SUN)))
    return _SOLIDS[art]


def scene(art, p=0):
    P = PLAN[art]
    cam, S, sun = setup(art)
    T = Tones()
    sky(T, P['sky'], P['glow'])
    ranges(T, horizon=P['horizon'], **P['range'])
    uncross(T)                     # the sky and the range stand still, so this is safe here
    field(T, cam, S, p, sun)
    hit = shade_machines(T, cam, S, sun, p)[0]
    falling(T, cam, p)
    drivers(T, cam, S)
    G = Tones()
    for pose, x, foot, flip in gull_at(p, *P['gulls']):
        G.sprite(GULL[pose], x, foot, GULL_INK, flip=flip)
    h = P['horizon']
    # the day's dust lying low over the far field, gold toward the sun: still, so laid in fine levels
    haze = 0.55 * np.exp(-((YY - h + 0.5) / np.where(YY < h, 4.5, 5.5)) ** 2) * (0.4 + 0.6 * np.exp(-((XX - 66) / 34.0) ** 2)) * np.where(hit, 0.3, 1.0)
    # the day's dust behind the harvester, lit from behind: a soft still trail over the lifted ground, thickest by the share and thinning back and up
    x0, y0, sc = cam.screen(5.6, 0.6, -1.0)
    x1, _, _ = cam.screen(-6.0, 0.6, -2.0)
    along = np.clip((XX - x1) / (x0 - x1), 0, 1.15)
    rise = (y0 - YY) / (sc * (0.7 + 1.2 * (1 - along)))
    trail = 0.4 * along ** 0.8 * np.exp(-np.clip(rise, -3, 9) ** 2 / 2.0) * (along < 1.12) * (rise > -1.4)
    haze = np.clip(haze + trail * np.where(hit, 0.25, 1.0), 0, 0.9) * P['haze']
    dust = dust_at(cam, p, P['dust']) * np.where(hit, 0.2, 1.0) * (YY >= h - 4)
    T.haze = haze
    return T, G, dust


def frame_at(p, art):
    T, G, dust = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = veil(im, T.haze, most=1.0, levels=17)
    im = veil(im, dust, step=9.2, most=0.55)
    G.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harvest')


if __name__ == '__main__':
    steps = {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, r in steps.items() for i in r) >= 4.55
    skies = {'harvest evening': [(y, pk.shade('id_golden', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
