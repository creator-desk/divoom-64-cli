"""missouri-river-bluffs: the Missouri swinging through green bluffs in South Dakota at golden hour, on a 64x64 LED panel.

The picture. From high on a bluff, a wide blue river comes out of the far plains in one great S: round a low point on the left, across behind a long tongue of folded green hills, round the hills' tip on the right and
back under us. The bluffs are treeless June grass cut by deep draws, gold-green where they face the low sun on the left and blue-violet where they turn away, with tufts of cottonwood in the draws and a few pale chalk
cuts at the water. Six white pelicans follow the river in a slanting line, and one paddler in an orange kayak is down in the near bend. Thunderheads stand low and far off.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The pelicans cross in their line, each wingbeat passing back from bird to bird, then they glide; the paddler goes out of sight on the
left; a cloud's shadow slides over the bluffs; the gold path on the far reach glints. Then the kayak comes out from behind the hills and works round the bend as the birds come in again from the left, each to its own
place, so neither is ever seen twice.

The face. The same land seen from lower down, with the horizon below the date. Nothing at x 10-54 above row 28 changes.

How it is made. `Bluffs` is a small height model in metres: the river's middle line is laid by hand on the panel and carried to the ground, and the land rises from the river and from every draw at one rounded slope, as
water cuts real hills. Draws are laid by hand near us and by a fixed rule (`far_draws`) far off. One ray per quarter pixel finds what each pixel sees; tones are whole steps of one ramp. The series' ramps and painting helpers
come from badlands_sunrise.py, the opener."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'missouri-river-bluffs'
FRAMES, SPEED = 48, 200
META = {"title": "Missouri River Bluffs", "category": "nature",
        "description": "White pelicans follow the wide blue Missouri through the green bluffs of South Dakota at golden hour, as a paddler works round the bend. "
                       "#southdakota #missouririver #pixelart"}
TEXT = ('#1C1250', '#520A30')         # the series' day pair: a clock in night violet and a date in deep wine
TEXT_MIN_LUMA = 0.29                  # the lowest relative luminance allowed behind it
SKY_SAFE = 0.75                       # the lowest step of sd_missouri_sky that is safe behind it

# The ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # badlands cream beds, sand and gravel: violet shade (0-2), mauve (3-4), rose (5-6), peach cream (7-8), cream (9-10)
    'sd_cream': pk.make_ramp(['#544A9C', '#8672BC', '#BE92C2', '#F0B4AE', '#FFDCAE', '#FFF8DA']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # lake and river by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'sd_water': pk.make_ramp(['#143070', '#1E5498', '#3280C0', '#66AEDC', '#AED8F0', '#FAF8EC']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # golden-hour sky, safe behind the text from step 0.75: soft blue (0-2), lilac (3-4), pale rose (5-6), apricot (7-8), gold (9-10)
    'sd_missouri_sky': pk.make_ramp(['#5C8ADC', '#829EE6', '#B4B0E6', '#EEBECA', '#FFC894', '#FFE08A']),
    # bluffs in June grass: blue violet in shade (0-2), teal (3), green (4-5), gold green (6-8), pale gold (9-10)
    'sd_missouri_bluff': pk.make_ramp(['#2C2C78', '#2A5484', '#2C8466', '#66B04C', '#BAD850', '#F8EC8C']),
    # the same bluffs through some miles of evening air
    'sd_missouri_far': pk.make_ramp(['#4C5CA4', '#5084A8', '#62A68C', '#94C47C', '#D0DC7C', '#FCECA0']),
    # the sun's path on the water: pale blue (0-3), cream (4-6), gold (7-10)
    'sd_missouri_gold': pk.make_ramp(['#92C8F0', '#C4DEEE', '#F0ECDC', '#FFEDBC', '#FFE08C', '#FFCC6C']),
    # the plains at the horizon
    'sd_missouri_plain': pk.make_ramp(['#7C8CC4', '#86A4BC', '#9CBCA4', '#BCD098', '#E2DE94', '#FFECAC']),
})
FINE = ('sd_missouri_sky',)            # laid in quarter steps; the others in half steps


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

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0, only=None):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}; only: the ramp's number it may cover."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                x, y = x0 + i, foot - len(rows) + 1 + j
                if ch in legend and (only is None or 0 <= x < N and 0 <= y < N and self.name[y, x] == only):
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


def sky(T, stops, glow=None, ramp='sd_dawn'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def thunderhead(T, lobes, base, ramp='sd_cloud', lit=8.0, dark=3.4, sun=-1):
    """A far thunderhead on a level base row: lobes of (column, row, radius across, radius up), back ones first, few, large and unlike. Each is shaded as its own ball, lit on the sun's side (-1 left, 1 right), and
    every lobe away from the sun lies a tone lower."""
    cols = [x for x, _, _, _ in lobes]
    for x, y, a, b in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        on = (u * u + v * v <= 0.98 + 0.55 * (vn(XX, YY, 2.6, 41) - 0.5)) & (YY <= base)        # a little ragged, or it is a ball
        far = (x - min(cols)) / max(1, max(cols) - min(cols))
        far = far if sun < 0 else 1 - far
        ball = 1.25 - np.hypot(u - 0.45 * sun, v + 0.5)          # 1.25 at the brightest spot, high on the sunny side, falling evenly round it
        tone = np.select([ball > 0.62, ball > 0.2, ball > -0.2], [lit, lit - 1.2, (lit + dark) / 2], dark)
        T.put(on, ramp, np.clip(tone - 1.5 * far - 1.0 * (YY >= base), 0, 9.5))


# ---- the land

LOW_SUN = (-0.80, -0.42, 0.62)        # toward the sun (right, away from us, up): low on the left, off the panel, a little toward us
Q = 4                                 # rays to a pixel, each way


class Camera:
    """hor: the horizon's row; high: metres above the river; F: pixels to a unit of slope."""

    def __init__(self, hor, high, F=62.0):
        self.hor, self.high, self.F = hor, high, F

    def ground(self, c, r):
        """The place on the river's level (right, away) seen at column c and row r."""
        z = self.F * self.high / (r - self.hor)
        return (c - 32) / self.F * z, z


def spline(pts, m=10):
    """A smooth line through points, as many short straight pieces."""
    P, out = np.array(pts, float), []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for t in np.arange(m) / m:
            out.append(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    return np.array(out + [P[-1]])


def away(X, Z, P):
    """Distance to a bent line, and how far along it the nearest place lies (0 to 1)."""
    best, at = np.full(X.shape, 1e9), np.zeros(X.shape)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for i, ((x0, z0), (x1, z1)) in enumerate(zip(P, P[1:])):
        t = np.clip(((X - x0) * (x1 - x0) + (Z - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2 + 1e-9), 0, 1)
        d = np.hypot(X - x0 - t * (x1 - x0), Z - z0 - t * (z1 - z0))
        best, at = np.where(d < best, d, best), np.where(d < best, (L[i] + t * (L[i + 1] - L[i])) / L[-1], at)
    return best, at


def h1(n, q, s):
    return float(_hash(float(n), float(q), s))


def far_draws(R, half, every, beyond, seed):
    """Draws running up from both banks by a fixed rule, unlike in length, lean and spacing, each with a side branch or two; only farther off than `beyond`."""
    L, out, n = np.r_[0, np.cumsum(np.hypot(*np.diff(R, axis=0).T))], [], 0
    for side in (1, -1):
        s = 20 + 40 * h1(side, 1, seed)
        while s < L[-1]:
            n += 1
            i = min(max(1, int(np.searchsorted(L, s))), len(R) - 1)
            p, t = R[i], (R[i] - R[i - 1]) / np.hypot(*(R[i] - R[i - 1]))
            a, c, d = (h1(n, q, seed) for q in (1, 2, 3))
            wide = half(p[1])
            g, th = wide / 58, (a - 0.5) * 0.9
            nx, nz = -t[1] * side, t[0] * side
            v = np.array([nx * np.cos(th) - nz * np.sin(th), nx * np.sin(th) + nz * np.cos(th)])
            o, long = np.array([-v[1], v[0]]), wide + (90 + 130 * c) * g
            p1, p2, p3 = p + v * wide * 0.8, p + v * (wide + 0.5 * (long - wide)) + o * 36 * (d - 0.5) * g, p + v * long + o * 80 * (a - 0.5) * g
            if p[1] > beyond:
                out.append((np.array([p1, p2, p3]), 0, 0.62, 1.0))
                for w in (0.9, -0.9):
                    if c > 0.25:
                        q, u = p1 + (p2 - p1) * (0.55 + 0.3 * d), np.array([v[0] * np.cos(w) - v[1] * np.sin(w), v[0] * np.sin(w) + v[1] * np.cos(w)])
                        out.append((np.array([q, q + u * (35 + 40 * a) * g]), 0.24, 0.68, 1.0))
            s += every * (0.75 + 0.6 * d) * g
    return out


class Bluffs:
    """The river and its hills. river: the river's middle line as (column, row) on the panel; half: metres from its middle to its bank near us, growing by `grow` a metre beyond 350 m; top: the hills' height; tops:
    (column, row, reach in pixels, share) raises or lowers them round a place; draws: hand-laid draws as (points on the panel, start and end as shares of the height, how broad).
    Keeps per quarter pixel: seen, f (how squarely the land faces the sun), lit, h (height), e (metres from the bank, under 0 in the water), x and z (the place)."""

    def __init__(self, cam, river, half, top, draws=(), tops=(), grow=0.0009, every=130, beyond=900, bank=24, lap=56, seed=5, near=110, far=14000, left=-60, right=110):
        R = spline([cam.ground(*p) for p in river])

        def wide(z):
            return half * (1 + grow * np.maximum(0, z - 350))
        D = far_draws(R, wide, every, beyond, seed) + [(spline([cam.ground(*q) for q in pts], 4), a, b, w) for pts, a, b, w in draws]
        col, z = (np.arange((right - left) * Q) + 0.5) / Q + left, np.geomspace(near, far, 1000)
        C, Z = np.meshgrid(col, z)
        X = (C - 32) / cam.F * Z
        tall = top * (1 + 0.42 * (vn(X, Z, 260, seed + 9) - 0.5)) * np.interp(Z, [1300, 2600], [1, 0.45])
        for c, r, reach, share in tops:
            x0, z0 = cam.ground(c, r)
            tall = tall * (1 + (share - 1) * np.exp(-((X - x0) ** 2 + (Z - z0) ** 2) / (reach * z0 / cam.F) ** 2))
        g = wide(Z) / half
        e = (away(X, Z, R)[0] - wide(Z)) / g + 8 * (vn(X, Z, 45, 3) - 0.5)
        H, k = tall * (1 - np.exp(-np.maximum(e, 0) / bank)), 5.0
        for P, z0, z1, w in D:
            m = (np.abs(X - P[:, 0].mean()) < 420 * g) & (np.abs(Z - P[:, 1].mean()) < 420 * g)
            if m.any():
                d, t = away(X[m], Z[m], P)
                G = tall[m] * (z0 + (z1 - z0) * t + 1 - np.exp(-(d / g[m] / (lap * w)) ** 1.3))
                q = np.clip(0.5 + 0.5 * (H[m] - G) / k, 0, 1)      # the lower of the two, rounded where they meet
                H[m] = H[m] * (1 - q) + G * q - k * q * (1 - q)
        H = np.where(e < 0, 0, np.maximum(H, 0.5))
        gx = np.gradient(H, axis=1) / np.gradient(X, axis=1)
        gz = np.gradient(H, axis=0) / np.gradient(Z, axis=0) - gx * (C - 32) / cam.F
        sx, sz, sy = LOW_SUN
        f = (-gx * sx - gz * sz + sy) / np.sqrt(gx ** 2 + gz ** 2 + 1) / np.sqrt(sx * sx + sz * sz + sy * sy)
        flat, above = np.hypot(sx, sz), np.full(H.shape, -9.0)
        for q in np.arange(8, 200, 7):                             # what stands between each place and the sun
            x, zz = X + sx / flat * q, np.maximum(Z + sz / flat * q, near)
            j = np.clip((np.log(zz / near) / np.log(far / near) * 999).round().astype(int), 0, 999)
            i = np.clip(((x / zz * cam.F + 32 - left) * Q).astype(int), 0, len(col) - 1)
            above = np.maximum(above, H[j, i] - sy / flat * q)
        lit = above < H + 0.5
        on = slice(-left * Q, (N - left) * Q)
        row = (cam.hor + cam.F * (cam.high - H) / Z)[:, on]
        first, low = np.full((N * Q, N * Q), -1), np.full(N * Q, N * Q * 1.0)
        for j in range(len(z)):                                  # nearest first: each column keeps what rises above all before it
            r = np.ceil(row[j] * Q)
            for x in np.nonzero(r < low)[0]:
                first[max(0, int(r[x])):int(low[x]), x] = j
            low = np.minimum(low, r)
        ii, jj = np.broadcast_to(np.arange(N * Q), first.shape), np.maximum(first, 0)
        self.seen = first >= 0
        self.f, self.lit, self.h, self.e, self.z, self.x = (a[:, on][jj, ii] for a in (f, lit, H, e, Z, X))


def cells(a):
    """Quarter pixels gathered by pixel."""
    return a.reshape(N, Q, N, Q).swapaxes(1, 2).reshape(N, N, Q * Q)


# ---- pelicans, flying right and a little away from us: w white, c in shade, k black wing tips, o and O the bill. Three drawings a size: gliding, wings up, wings down

PELICAN = {
    'near': [['..kk......', '..kww.....', '...www....', '.ccwwwwoo.', '...wwww.oO', '..wwc.....', '.kwc......', 'kk........'],
             ['kk........', '.kkw......', '..www.....', '...www....', '.ccwwwwoo.', '...cwww.oO', '..........', '..........'],
             ['..........', '..........', '....ww....', '.ccwwwwoo.', '...wwww.oO', '...wwc....', '..kwc.....', '..kk......']],
    'mid': [['..k.....', '..kw....', '...ww...', '.cwwwoo.', '..www..O', '.ww.....', 'kk......'],
            ['.kk.....', '..kww...', '...ww...', '.cwwwoo.', '...cw..O', '........', '........'],
            ['........', '........', '...ww...', '.cwwwoo.', '..www..O', '..kw....', '..k.....']],
    'far': [['.k....', '..w...', 'cwwoo.', '.w....', 'k.....'], ['.kw...', '..w...', 'cwwoo.', '......', '......'], ['......', '......', 'cwwoo.', '.ww...', '.k....']]}
MIDDLE = {'near': (5, 3), 'mid': (4, 3), 'far': (2, 2)}          # the column and row of each drawing's own place
PELICAN_INK = dict(w=('sd_white', 9.2), c=('sd_white', 4.6), k=('sd_steel', 0.8), o=('sd_warm', 6.0), O=('sd_warm', 4.6))
# the line's way over the panel: poses since a bird came in, and its column; the birds slow and draw together as they go away from us
WAY = [(0, -9), (4, 12), (8, 31), (12, 46), (16, 59), (19, 68)]
BIRDS, LAG, LEAD = 6, 2.5, 15.5       # six birds, each 2.5 poses behind the one ahead; the first is 15.5 poses on its way in frame 0
BEAT_AT = 4                           # the pose of its way at which each bird beats its wings, so the beat passes back along the line
WINGS = [1, 0, 2, 0, 1, 0, 2, 2]      # the drawings of two beats


def pelicans(T, P, p):
    """The line at pose p, farthest first; returns the pixels each bird covers."""
    for n in range(BIRDS):
        u = (p + LEAD - LAG * n) % BEATS
        x = float(np.interp(u, *zip(*WAY)))
        if u >= WAY[-1][0] or not 0 <= x <= 63:                # no scraps of a bird at the panel's edges
            continue
        y = float(curve(P['line'], np.clip(x, *(P['line'][0][0], P['line'][-1][0]))))
        size = 'near' if x < P['sizes'][0] else 'mid' if x < P['sizes'][1] else 'far'
        q = int(u - BEAT_AT)
        pose = WINGS[q] if 0 <= q < len(WINGS) else 0
        a, b = MIDDLE[size]
        rows = PELICAN[size][pose]
        T.sprite(rows, int(round(x)) - a, int(round(y)) - b + len(rows) - 1, PELICAN_INK)


# ---- the paddler, coming down round the bend toward us: y hull, Y its sunny rim, d its shade, h hair, s skin, v vest, p paddle, b blade. The side drawing is flipped to head left

KAYAK = {
    'side': [['............', '.....hh.....', '.....hs.....', '....vvvs....', 'Y...Vvv.pp.Y', '.YYYYVVYYYY.', '..ydddddddy.', '...wwwwwww..'],
             ['............', '.....hh...bb', '.....hs.pp..', '....vvss....', 'Y...Vvv....Y', '.YYYYVVYYYY.', '..ydddddddy.', '...wwwwwww..']],
    'turn': [['...hh....', '...sh....', '..svvv..Y', '..YVVYYY.', 'YYydddd..', '.ddwww...'], ['...hh....', 'bb.sh....', '..pvvv..Y', '..YVVYYY.', 'YYydddd..', '.ddwww...']],
    'away': [['..h..', '..v.Y', '.YVY.', 'Yyd..'], ['p.h..', '..v.Y', '.YVY.', 'Yyd..']],
    'far': [['.v.', 'yYY'], ['.v.', 'yYY']]}
KAYAK_INK = dict(y=('sd_warm', 4.6), Y=('sd_warm', 6.4), d=('sd_warm', 3.0), h=('sd_hide', 1.6), s=('sd_skin', 7.6), v=('sd_clover', 7.0), V=('sd_clover', 5.0), p=('sd_cream', 8.0), b=('sd_cream', 9.4), w=('sd_water', 1.6))


def kayak(T, P, p):
    u = (p + P['start']) % BEATS
    way = P['paddle']
    if u > way[-1][0]:
        return
    x, y = (float(np.interp(u, [w[0] for w in way], [w[i] for w in way])) for i in (1, 2))
    size = [w for w in way if w[0] <= u][-1][3]
    x, y = int(round(x)), int(round(y))
    if x < -6:
        return
    wake(T, x, y, size)
    rows = KAYAK[size][int(u) // 2 % 2]
    T.sprite(rows, x, y + (1 if size == 'side' else 0), KAYAK_INK, flip=size == 'side', only=T.index('sd_water'))


WAKE = {'side': [(13, 0), (14, 0), (15, -1), (16, -1), (17, -1), (14, 1), (16, 2), (17, 2), (19, -2), (20, -2), (20, 3), (21, 3), (23, -3), (24, -3)],
        'turn': [(9, -3), (10, -4), (11, -4), (10, -1), (11, -2), (13, -2), (13, -5)], 'away': [(5, -2), (6, -3), (5, 0), (7, -1)], 'far': []}


def wake(T, x, y, size):
    """Two thin ripples parting behind the stern."""
    for a, b in WAKE[size]:
        q = x + a, y + b
        if 0 <= q[0] < N and 0 <= q[1] < N and T.names[T.name[q[1], q[0]]] == 'sd_water':
            T.dot(*q, 'sd_water', T.step[q[1], q[0]] + 2.0 - 0.08 * abs(a - 12))


# ---- light on the land and the water

def gold(T, P, p):
    """The low sun's path on the far reach: level dashes that swell one after another once a loop."""
    for i, (y, marks) in enumerate(P['gold']):
        for j, (x, long, step) in enumerate(marks):
            up = step + 0.7 * np.sin(2 * np.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                if T.names[T.name[y, q]] == 'sd_water':
                    T.dot(q, y, 'sd_missouri_gold', up)


SHADE = dict(start=2, way=(-1.5, 1.6), deep=1.6, soft=0.5)


def cloud_shade(G, p):
    """A cloud's shadow crossing the bluffs from left to right: the steps it takes away, with a wide soft edge, laid on the ground and measured there."""
    t = (p - SHADE['start']) / (BEATS - 3.0)
    if not 0 <= t <= 1:
        return np.zeros((N, N))
    x = SHADE['way'][0] + (SHADE['way'][1] - SHADE['way'][0]) * t
    d = np.abs(G['across'] - x - 0.34 * (vn(XX, YY * 1.6, 7.0, 8) - 0.5) - 0.006 * (YY - 40)) / 0.46
    return -SHADE['deep'] * ease((1 - d) / SHADE['soft'])


# ---- the picture

PLAN = {}
PLAN[True] = dict(
    cam=Camera(12, 205), sky=[(0, 0.75), (4, 3.0), (8, 5.75), (12, 8.25)], glow=(-4, 12, 24, 1.6, 0.5),
    clouds=[([(46, 8, 5, 2.6), (62, 7, 6, 4), (54, 6, 5, 4)], 9)],
    river=[(-30, 70), (-8, 60), (14, 55.5), (36, 52), (55, 45.5), (63, 37.5), (50, 30.8), (28, 28.2), (6, 25.4), (0, 22.4), (12, 20.2), (34, 19.2), (48, 17.8), (38, 16.2), (24, 15.2), (30, 14.4)],
    land=dict(half=84, top=62, grow=0.0016, every=150, bank=34, tops=[(46, 38, 9, 0.1), (10, 40, 5, 1.9), (19, 37, 4, 0.6), (25, 39, 4, 1.2), (35, 38, 4, 0.8)], draws=[
        ([(58, 29.6), (55, 26.5), (56, 23)], 0, 0.6, 0.8), ([(45, 28), (46, 25), (43, 22.5)], 0, 0.6, 0.9), ([(31, 25.6), (33, 23.6), (30, 21.8)], 0, 0.6, 0.8), ([(20, 24), (21, 22.6)], 0, 0.6, 0.6),
        ([(38, 62), (44, 68)], 0, 0.5, 0.5), ([(56, 57), (60, 64)], 0, 0.5, 0.5), ([(12, 66), (20, 72)], 0, 0.5, 0.5),
        ([(0, 49), (3, 43), (0, 37)], 0, 0.55, 0.55), ([(14, 46), (14, 42), (19, 37), (20, 32)], 0, 0.35, 0.6), ([(14, 42), (9, 38.5)], 0.2, 0.7, 0.4), ([(17, 38.5), (13, 35)], 0.2, 0.7, 0.35),
        ([(30, 43.5), (27, 40), (31, 36), (30, 31.5)], 0, 0.35, 0.55), ([(27, 40), (22, 39)], 0.2, 0.7, 0.3), ([(30, 37), (35, 35)], 0.2, 0.7, 0.3), ([(22, 45), (21, 42)], 0.1, 0.8, 0.25),
        ([(8, 47.5), (8, 44)], 0.1, 0.8, 0.25), ([(37, 41.5), (36, 38.5)], 0.1, 0.6, 0.3)]),
    mid=1000, plain=2600, shore=280, water=([12, 18, 25, 32, 40, 50, 63], [7.4, 6.6, 6.0, 5.3, 4.7, 3.9, 2.9]),
    chalk=[(5, 10, 40, 2.0), (23, 26, 38, 1.4), (52, 63, 24, 2.2), (34, 39, 22, 1.4)], trees=[(17, 45, 'mid'), (15, 42, 'low'), (33, 42, 'low'), (30, 39, 'far'), (41, 38, 'mid'), (45, 37, 'low'), (39, 41, 'low'), (45, 25, 'low'), (57, 26, 'low'), (30, 22, 'far')], gold=[(18, [(0, 5, 8.6), (9, 4, 7.0)]), (20, [(0, 9, 9.4), (11, 2, 7.0)]), (22, [(0, 7, 9.4), (9, 3, 7.6)]), (24, [(1, 9, 8.8), (13, 5, 7.4)]), (25, [(21, 4, 6.4)])], shine=(2, 21, 15, 6), line=[(-9, 53), (12, 51), (31, 46.5), (46, 40), (59, 33), (68, 29)], sizes=(16, 42),
    start=19, paddle=[(0, 45, 32, 'far'), (4.5, 56, 39, 'away'), (8.5, 51, 45, 'turn'), (12.5, 42, 53, 'side'), (20, 22, 60, 'side'), (30, -10, 62, 'side')])


def down(r):
    """A row of the art version's land, carried to the face, whose land is pressed into the rows below the date."""
    return 29 + (r - 12) * 0.68


PLAN[False] = dict(
    PLAN[True], cam=Camera(29, 150), sky=[(0, 1.0), (12, 2.75), (22, 5.0), (29, 8.25)], glow=(-4, 29, 24, 1.6, 0.5), clouds=[([(52, 27, 5, 2.4), (61, 26, 6, 4)], 28)],
    river=[(-30, 72), (-8, 63), (14, 58.5), (36, 55.5), (55, 50.3), (63, 44.6)] + [(c, down(r)) for c, r in PLAN[True]['river'][6:]],
    land=dict(PLAN[True]['land'], half=90, top=42, tops=[(c, down(r), a, b) for c, r, a, b in PLAN[True]['land']['tops']], draws=[([(c, down(r)) for c, r in q], a, b, w * 0.85) for q, a, b, w in PLAN[True]['land']['draws']]),
    shore=230, water=([29, 33, 38, 42, 48, 55, 63], PLAN[True]['water'][1]), shine=(2, 35.5, 15, 4.5),
    gold=[(33, [(0, 5, 8.6), (9, 4, 7.0)]), (35, [(0, 9, 9.4), (11, 2, 7.0)]), (37, [(1, 9, 8.8), (13, 5, 7.4)]), (38, [(21, 4, 6.4)])],
    trees=[(45, 38, 'far'), (56, 38, 'low')], chalk=[(52, 63, 36, 1.6)],
    line=[(-9, 53), (12, 52.5), (31, 49.5), (46, 45), (59, 41), (68, 39)],
    paddle=[(0, 45, 42, 'far'), (4.5, 56, 47, 'away'), (8.5, 51, 53, 'turn'), (12.5, 42, 59, 'side'), (20, 22, 61, 'side'), (30, -10, 62, 'side')])


LAND = ('sd_missouri_bluff', 'sd_missouri_far', 'sd_missouri_plain', 'sd_pine', 'sd_cream')
_GROUND = {}


def ground(art):
    """What never changes: the land and water as a painting, and where each pixel lies across the valley."""
    if art in _GROUND:
        return _GROUND[art]
    P = PLAN[art]
    G = Bluffs(P['cam'], P['river'], **P['land'])
    water = cells((G.e < 0) & G.seen).mean(2) >= 0.5
    seen = (cells(G.seen).mean(2) >= 0.5) | (YY >= P['cam'].hor + 1)
    on = cells(G.e >= 0) * cells(G.seen)
    tone = np.where(G.lit, 4.0 + 5.4 * np.clip((G.f - 0.3) / 0.66, 0, 1), 1.3 + 2.4 * np.clip(G.f + 0.3, 0, 1))
    tone = (cells(tone) * on).sum(2) / np.maximum(on.sum(2), 1)
    far = cells(np.log(G.z)).mean(2)
    T = Tones()
    sky(T, P['sky'], P['glow'], 'sd_missouri_sky')
    for lobes, base in P['clouds']:
        thunderhead(T, lobes, base, lit=8.4, dark=4.4)
    hill = seen & ~water
    T.put(hill, 'sd_missouri_bluff', whole(tone, 1))
    T.put(hill & (far > np.log(P['mid'])), 'sd_missouri_far', whole(tone, 1))
    T.put(hill & (far > np.log(P['plain'])), 'sd_missouri_plain', whole(4.5 + 0.5 * (tone - 5), 1))
    rows, steps = P['water']
    T.put(seen & water, 'sd_water', whole(np.interp(YY + 3.0 * (vn(XX / 9, YY * 0.5, 1.0, 2) - 0.5), rows, steps), 2))
    x, y, a, b = P['shine']                                    # the water pales toward the low sun's path
    T.put(seen & water, 'sd_water', np.maximum(T.step, whole(9.2 - 3.0 * np.hypot((XX - x) / a, (YY - y) / b), 2)))
    bank = hill & (far < np.log(P['shore']))                   # our own side: long grass, darker than the bluffs, with a lit rim
    rim = bank & np.roll(water, 1, 0)
    T.put(bank, 'sd_missouri_bluff', whole(3.4 + 1.9 * vn(XX + 0.7 * YY, YY * 0.4, 2.4, 12), 1))
    T.put(rim, 'sd_missouri_bluff', whole(6.4 + 1.6 * (_hash(np.floor(XX / 2), 0 * XX, 4) > 0.5), 1))
    T.put(np.roll(rim, -1, 0) & water & (_hash(XX, 0 * XX, 9) > 0.62), 'sd_missouri_bluff', 5.0)           # blades standing up over the rim
    for x0, x1, y0, deep in P['chalk']:                        # pale cuts just above the water
        for x in range(x0, x1 + 1):
            col = np.nonzero(water[y0:, x])[0]
            if len(col):
                y = y0 + int(col[0]) - 1
                for j in range(max(1, int(round(deep * (0.5 + float(_hash(float(x // 2), 3.0, 6))))))):
                    if not water[y - j, x]:
                        T.dot(x, y - j, 'sd_cream', 8.0 - 1.4 * j - (2.6 if T.step[y - j, x] < 4 else 0))
    for x, y, kind in P['trees']:
        T.sprite(TREES[kind], x, y, TREE_INK)
    uncross(T)
    _GROUND[art] = T, dict(across=cells(G.x / G.z).mean(2) * 1.9 + 0.0 * far)
    return _GROUND[art]


# tufts of cottonwood: a lit, b leaf, c shade
TREES = {'big': ['.ab..', 'abbc.', 'bbccc', '.ccc.'], 'mid': ['.ab.', 'abcc', 'bcc.'], 'low': ['ab.', 'bcc'], 'far': ['bc']}
TREE_INK = dict(a=('sd_pine', 6.8), b=('sd_pine', 4.6), c=('sd_pine', 2.4))


def scene(art, p=0):
    S, G = ground(art)
    P = PLAN[art]
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    shade = cloud_shade(G, p)
    for n in LAND:
        if n in T.names:
            on = T.name == T.index(n)
            T.step[on] = np.maximum(0, whole(T.step + shade, 2))[on]
    gold(T, P, p)
    kayak(T, P, p)
    pelicans(T, P, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sd_missouri_sky', i / 10))) for t in TEXT for i in range(round(SKY_SAFE * 10), 101)) >= 4.55
    skies = {'river sky': [(y, pk.shade('sd_missouri_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
