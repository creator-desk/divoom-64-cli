"""potato-blossom-field: potato rows in flower over a hill of red soil to the sea, for the Prince Edward Island series on a 64x64 LED panel.

The picture. Ridges of potato plants with brick-red soil between them start wide at our feet and sweep together over the shoulder of a round hill; beyond it lies a strip of pale blue sea under a cream cloud. Some rows flower
white and some mauve. In the near corner one plant is large enough to show open flowers, five blunt petals round a yellow heart, over oval leaves. A small red tractor works along the crest by a windbreak of spruce, and three
bees go from flower to flower. The late sun stands on the right: each ridge is lit on that side and throws a plum shade on the soil beyond it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The tractor drives along the crest, a little red dust behind it, goes down behind the far side of the hill and comes in again past the spruces. One
slow wave of wind lightens the leaves from left to right. A bee flies to a big flower, which dips a pixel under it, works there and goes back.

The face. The same rows, pressed into the lower 27 rows; the sky behind the clock is plain, and the tractor stays below row 27.

How the rows are drawn. Rows lays every row smoothly between five hand-laid ones (MASTERS) and gives each part of a pixel its row, its place across the row and the number of plants along it. plants() paints leaf and soil
from that, blossom() puts a cluster on each plant. Text pair, ramps and the helpers down to cloud() are the series' own, from red_cliffs_cavendish.py."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'potato-blossom-field'
FRAMES, SPEED = 48, 200
META = {"title": "Potato Blossom", "category": "nature",
        "description": "Potato rows in white and mauve flower curve over a hill of red soil to the sea on Prince Edward Island, while a small tractor works along the crest and bees visit the blossom. "
                       "#pei #farm #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')

# The series' ramps, as its opener sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red clay, dry: earth banks and roads: plum (0-1), wine (2-3), red clay (4-5), clay rose (6-7), dusty rose (8-10)
    'pe_clay': pk.make_ramp(['#48183E', '#862C42', '#BA463C', '#DE7054', '#F4A282', '#FFD8BC']),
    # red soil in rows, freshly turned: ink plum (0-2), wine (3-4), red brown (5-6), red earth (7-8), sunlit (9-10)
    'pe_soil': pk.make_ramp(['#2A103C', '#561C44', '#84293E', '#B04438', '#D8704C', '#F8B28C']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
})
FINE = ('pe_day',)                    # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='pe_cloud', sun=1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


# ---- the rows

class Rows:
    """Rows of potatoes over a rounded hill. masters: a few hand-laid rows, each (row number, [(column, row) near .. far]); every other row lies smoothly between them, so all are one family of lines. For each part of a
    pixel: `n` the row number (its whole part names the row, its fraction the place across it, 0 left .. 1 right), `t` how far along it is (0 near, 1 at the brow), `v` the plants counted along it, `wide` pixels from row
    to row."""
    SUB = 5

    def __init__(self, masters):
        S = self.SUB
        ns = np.array([m[0] for m in masters], float)
        P = np.array([m[1] for m in masters], float)                          # rows x points x 2
        tk = np.linspace(0, 1, P.shape[1])
        nn, tt = np.linspace(ns[0], ns[-1], 141), np.linspace(0, 1, 101)
        Q = np.stack([np.stack([curve(list(zip(tk, P[i, :, c])), tt) for c in (0, 1)], -1) for i in range(len(ns))])
        G = np.stack([np.stack([curve(list(zip(ns, Q[:, j, c])), nn) for c in (0, 1)], -1) for j in range(len(tt))], 1)     # nn x tt x 2
        y, x = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S - 0.5
        flat = G.reshape(-1, 2)
        best, far = np.zeros(x.size, int), np.full(x.size, 1e9)
        for a in range(0, x.size, 4096):
            px, py = x.ravel()[a:a + 4096], y.ravel()[a:a + 4096]
            d = (px[:, None] - flat[None, :, 0]) ** 2 + (py[:, None] - flat[None, :, 1]) ** 2
            best[a:a + 4096], far[a:a + 4096] = d.argmin(1), d.min(1)
        i, j = np.divmod(best, len(tt))
        gi, gj = np.clip(i, 1, len(nn) - 2), np.clip(j, 1, len(tt) - 2)
        a, b = (G[gi + 1, gj] - G[gi - 1, gj]) / 2, (G[gi, gj + 1] - G[gi, gj - 1]) / 2
        dx, dy = x.ravel() - flat[best, 0], y.ravel() - flat[best, 1]
        det = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
        det = np.where(np.abs(det) < 1e-6, 1e-6, det)
        u = np.clip((dx * b[:, 1] - dy * b[:, 0]) / det, -1.5, 1.5)
        w = np.clip((dy * a[:, 0] - dx * a[:, 1]) / det, -1.5, 1.5)
        self.n = (ns[0] + (i + u) * (nn[1] - nn[0])).reshape(x.shape)
        self.t = ((j + w) * (tt[1] - tt[0])).reshape(x.shape)
        step = nn[1] - nn[0]
        along = np.hypot(*np.moveaxis(np.gradient(G, axis=1), -1, 0))
        cross = np.abs(np.gradient(G[..., 0], axis=0) * np.gradient(G[..., 1], axis=1) - np.gradient(G[..., 1], axis=0) * np.gradient(G[..., 0], axis=1)) / np.maximum(along, 1e-6) / step
        V = np.cumsum(along / np.maximum(cross, 0.6), 1)
        self.v = V[i, j].reshape(x.shape) + (w * (along / np.maximum(cross, 0.6))[i, j]).reshape(x.shape)
        self.wide = cross[i, j].reshape(x.shape)
        self.on = (far < 1.2).reshape(x.shape)


def per_pixel(a, how=np.mean):
    S = Rows.SUB
    return how(a.reshape(N, S, N, S).swapaxes(1, 2).reshape(N, N, S * S), -1)


def plants(T, R, below, lift, soil_lift=0.0):
    """The crop on its ridges: leaf lit from the right and dark on the left, bare red soil between, brick in the sun and plum where the next ridge shades it. below: the mask of the hill."""
    k = np.floor(R.n)
    f = R.n - k                                                            # leaf from 0 to about 0.68, then soil
    v = R.v + 0.5 * (k % 2) + 0.3 * _hash(k, 0 * k, 3)
    m = np.abs((v % 1.0) - 0.5) * 2                                        # 0 in the middle of a plant, 1 between two
    near = np.clip((R.wide - 4) / 5, 0, 1)
    rag = (vn(R.n * 7, v * 5, 1.0, 5) - 0.5) * 0.16 * near
    lo, hi = 0.02 + 0.17 * near * m ** 2 + rag, 0.72 - 0.21 * near * m ** 2 + rag
    leaf = (f > lo) & (f < hi)
    c = (f - 0.36) / 0.34
    s = 5.3 + 2.2 * c + 2.6 * near * (vn(R.n * 6.0, v * 4.0, 1.0, 9) - 0.5) - 2.0 * near * m ** 2
    e = np.where(f > 0.5, f, 1.0)
    d = 6.8 - 3.8 * (e > 0.86) + 1.6 * near * (vn(R.n * 9, v * 7, 1.0, 11) - 0.5)
    share = per_pixel(leaf)
    ls = per_pixel(np.where(leaf, s, 0)) / np.maximum(share, 1e-6)
    ds = per_pixel(np.where(leaf, 0, d)) / np.maximum(1 - share, 1e-6)
    here = below
    T.put(here, 'pe_field', whole(ls + lift, 1))
    T.put(here & (share < 0.5), 'pe_soil', whole(ds + soil_lift + 0.4 * lift, 1))
    return share



# small clusters of blossom on the rows, by size: W open flower, w its shade, y a yellow heart
CLUSTERS = {4: (['.Ww.', 'WWyW', '.wWw'], ['WW..', 'WyWw', '.wW.'], ['..Ww', 'WWyw', 'wW..'], ['.WW', 'WyW', 'Ww.', '.w.']), 3: (['WW.', 'wWw'], ['.Ww', 'WWw'], ['W.', 'Ww', '.w'], ['.W', 'Ww']), 2: (['Ww'], ['W', 'w'], ['WW']), 1: (['W'],)}
COLOUR = 'wmwwmwmmwmwwmwm'                 # which rows flower white and which mauve


def blossom(T, R, brow, keep):
    """Clusters of flowers along the tops of the ridges, one to a plant, some plants without; larger near us. keep: where they may stand."""
    S = Rows.SUB
    k = np.floor(R.n)
    v = R.v + 0.5 * (k % 2) + 0.3 * _hash(k, 0 * k, 3)
    for row in range(0, len(COLOUR)):
        here = (k == row) & R.on
        if not here.any():
            continue
        for j in range(2 * int(v[here].min()) - 2, 2 * int(v[here].max()) + 2):
            off = np.where(here, np.abs(R.n - row - 0.40 - 0.16 * (_hash(row, j, 5) - 0.5)) * 3 + np.abs(v - j / 2 - 0.5 - 0.2 * (_hash(row, j, 4) - 0.5)), 99)
            q = int(off.argmin())
            if off.flat[q] > 0.2:
                continue
            y, x = (int(c) // S for c in divmod(q, N * S))
            wide = R.wide.flat[q]
            size = 4 if wide > 9 else 3 if wide > 6.2 else 2 if wide > 4.2 else 1
            h = float(_hash(row, j, 7))
            if j % 2 and size > 2:
                size, h = size - 1, h * 1.7
            if h > (0.94 if size > 2 else 0.60 if size == 2 else 0.58) or y < brow[0, x] + 1 or not keep[y, x] or (size < 3 and (T.name[y, max(0, x - 2):x + 3] == T.index('pe_blossom')).any()):
                continue
            shapes = CLUSTERS[size]
            rows = shapes[int(h * 97) % len(shapes)]
            hi, lo = ((9.2, 7.4) if COLOUR[row] == 'w' else (6.2, 4.4))
            x0, y0 = x - len(rows[0]) // 2, y - len(rows) // 2
            T.sprite(rows, x0, y0 + len(rows) - 1, dict(W=('pe_blossom', hi), w=('pe_blossom', lo), y=('pe_butter', 5.6)))


def flower(T, x, y, turn, mauve=False, r=3.05):
    """One open potato flower, 6 px across, its middle at (x, y): five blunt petals, each one flat tone by its side toward the sun, notched between, round an uneven yellow heart. turn: degrees."""
    S = 8
    yy, xx = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S - 0.5
    dx, dy = xx - x, (yy - y) * 1.04
    a = (np.degrees(np.arctan2(dy, dx)) - turn) / 72.0
    i = np.round(a)
    edge = r * (1.0 - 1.5 * np.clip(np.abs(a - i) - 0.30, 0, 1))            # blunt ends, a notch between two petals
    on = np.hypot(dx, dy) < edge
    cover = on.reshape(N, S, N, S).mean((1, 3))
    which = np.round((np.degrees(np.arctan2(YY - y, XX - x)) - turn) / 72.0)
    mid = np.radians(turn + 72 * which)
    tone = 8.0 + 1.5 * (0.86 * np.cos(mid) - 0.5 * np.sin(mid))
    T.put(cover > 0.5, 'pe_blossom', whole(tone - (2.9 if mauve else 0), 1))
    cx, cy = int(np.floor(x)), int(np.floor(y))
    for a, b, s in ((0, 0, 6.4), (1, 0, 7.2), (0, 1, 4.0), (1, 1, 5.4)):
        T.dot(cx + a, cy + b, 'pe_butter', s)


def leaf(T, x, y, a, b, turn, light=0.0):
    """A smooth oval leaf: half length a, half width b, turned by degrees; its sunny half light, the other dark, a pale rib between."""
    c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
    u, v = (XX - x) * c + (YY - y) * s, -(XX - x) * s + (YY - y) * c
    on = (u / a) ** 2 + (v / b) ** 2 < 1
    up = v * (1 if c >= 0 else -1) < 0
    T.put(((u / (a + 0.9)) ** 2 + (v / (b + 0.9)) ** 2 < 1) & ~on & ~up, 'pe_field', 1.0)
    T.put(on, 'pe_field', np.where(up, 7.2, 4.8) + light)


# a small tractor of no make, heading left: R red paint, L lit, D shaded, r roof, g glass, d posts, e exhaust, k tyre, u its shade, y hub
TRACTOR = ['.....rrrrr.', '.....dggdg.', '..e..dggdg.', '..e..dggdg.', 'LLLLLRRRRR.', 'RRRRRRDkkk.', 'RRRRDDkkkkk', '.kkkDukkykk', '.kykuukkkkk', '.kkk...kkk.']
TRACTOR_INK = dict(R=('pe_berry', 5.0), L=('pe_berry', 7.0), D=('pe_berry', 3.0), r=('pe_berry', 6.0), g=('pe_white', 4.6), d=('pe_mussel', 2.4), e=('pe_mussel', 2.4), k=('pe_mussel', 1.2), u=('pe_mussel', 2.6), y=('pe_butter', 6.0))
# a bee, 3 px: a dark stripe between gold, a pale wing that changes between two drawings
BEE = (['.w.', 'ykY'], ['ww.', 'ykY'])
BEE_INK = dict(w=('pe_white', 8.0), y=('pe_butter', 4.6), k=('pe_mussel', 0.6), Y=('pe_butter', 6.6))

PLAN = {
    True: dict(H=13, sky=[(0, 0.0), (6, 0.75), (10, 2.5), (14, 5.5)], brow=[(-4, 26), (8, 23), (22, 20), (38, 18), (52, 17.5), (68, 18.5)], squash=lambda y: y,
               cloud=[(4, 9, 5), (12, 6, 6), (20, 8, 5), (27, 10, 3)], cloud_base=11, hedge=[('low', 51, 1), ('mid', 58, 1), ('tall', 57, 2), ('mid', 54, 1), ('low', 60, 1)]),
    False: dict(H=30, sky=[(0, 0.5), (4, 0.9), (14, 1.5), (23, 2.75), (30, 6.0)], brow=[(-4, 43), (8, 40.5), (22, 38.5), (38, 37.4), (52, 37), (68, 37)], squash=lambda y: 37 + (y - 18) * 0.66,
                cloud=[(1, 24, 5), (7, 26, 4), (12, 27, 2)], cloud_base=28, hedge=[('low', 51, 1), ('mid', 58, 1), ('tall', 57, 4), ('mid', 54, 1), ('low', 60, 1)]),
}
MASTERS = [(0, [(-32, 70), (-18, 48), (-9, 34), (-6, 23)]), (3, [(7, 70), (12, 50), (11, 35), (4, 21)]), (6, [(47, 70), (42, 48), (32, 32), (15, 17)]), (9, [(90, 70), (74, 45), (53, 28), (27, 15)]),
           (12, [(146, 62), (106, 36), (70, 20.5), (36, 17)])]
FLOWERS = [(5.5, 47.5, 20, False), (13.5, 51.5, -15, False), (3.5, 56.5, 50, True), (11.5, 59.5, 5, False)]
LEAVES = [(1, 43, 3.4, 1.8, -30), (9, 44, 3.6, 1.9, -50), (17, 47, 3.8, 1.9, -20), (20, 53, 3.8, 2.0, 10), (-1, 51, 3.4, 1.9, 20), (9, 53, 3.4, 1.8, 30), (20, 60, 4.0, 2.1, 25), (1, 60, 3.6, 2.0, -20), (9, 61, 3.8, 2.0, 10)]

_ROWS, _STILL = {}, {}


# spruces by hand, unlike each other, lit from the right: j to s are steps of pe_field
SPRUCES = {
    'tall': ['....m...', '....m...', '...lo...', '...lop..', '..klm...', '...lop..', '..jlopp.', '.jkln...', '..kllop.', '.jklmopp', '..jklo..', '.jkklopp', 'jjkllmop', '.jjkllo.', '.jjkkllo', 'jjjkklll'],
    'mid': ['...m..', '...m..', '..lo..', '..lop.', '.kln..', '..lop.', '.jlmop', 'jkllo.', '.jklop', 'jkllmo', '.jjkl.', 'jjkkll'],
    'low': ['..m..', '..l..', '.klo.', '..lop', '.jln.', 'jkllo', '.jklp', 'jjkll', 'jjkkl'],
}


def hedge(T, brow, spots):
    """A windbreak of spruce along the skyline at the right: (kind, first column, rows its foot lies lower) far ones first, a low dark thicket between them. Returns everything from its left edge rightward, where nothing behind it shows."""
    S = Tones()
    for kind, x, low in spots:
        S.sprite(SPRUCES[kind], x, int(brow[0, min(63, x + 3)]) - 1 + low, dict(inks('pe_field'), j=('pe_field', 1.2), k=('pe_field', 1.8)))
    on = S.step >= 0
    T.put(on, 'pe_field', S.step)
    return np.maximum.accumulate(on, 1)


def still(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    cloud(T, P['cloud'], P['cloud_base'])
    _ROWS[art] = R = Rows([(n, [(x, P['squash'](y)) for x, y in pts]) for n, pts in MASTERS])
    T.put(YY >= P['H'], 'pe_sea', whole(np.interp(YY, [P['H'], P['H'] + 8], [6.6, 4.4]), 2))
    brow = np.floor(curve(P['brow'], XX) + 0.5)
    trees = hedge(T, brow, P['hedge'])
    lift = 0.9 * np.clip((XX - 18) / 46, -0.4, 1) - 0.5 * np.clip((YY - 44) / 20, 0, 1)      # the hill's own light: brightest on the shoulder toward the sun
    plants(T, R, YY >= brow, lift)
    corner = np.hypot((XX - 8) / 15.0, (YY - 56) / 13.0) < 1
    blossom(T, R, brow, ~corner)
    bush = np.hypot((XX - 7) / 14.5, (YY - 56) / 12.5) + 0.3 * (vn(XX, YY, 3.0, 21) - 0.5)              # the near plant's own dark leaves
    T.put((YY > brow + 1) & ((bush < 1.0) | ((bush < 1.8) & (T.name == T.index('pe_soil')) & (XX < 24) & (YY > 44))), 'pe_field', whole(2.0 + 1.2 * (vn(XX, YY, 2.4, 22) > 0.6), 1))
    uncross(T)
    T.brow, T.hedge = brow, trees
    return T


def tractor_at(p):
    """The tractor's first column at pose p, 3 px in every two poses, heading left; None while it is behind the hill. It leaves over the far side of the shoulder and comes in again past the hedge."""
    x = 35 - 1.5 * p
    if x < 15:
        x += 48
    return None if x > 64 else int(np.floor(x + 0.5))


def foot_at(brow, x):
    """The row its wheels stand on: the crest, then down behind it."""
    return int(round(float(np.interp(x, [12, 17, 23, 28, 32], [13, 11, 5, 1, 0])))) + int(brow[0, min(63, max(0, x + 6))])


# the bees: (pose, column, row) of the middle of each body in the art version, and on the face; level stretches are visits
BEES = {True: [[(0, 25, 43), (5, 25, 43), (11, 15, 48), (21, 15, 48), (28, 25, 43)], [(0, 37, 49), (9, 37, 49), (14, 45, 42), (25, 45, 42), (31, 37, 49)], [(0, 60, 47), (2, 60, 47), (9, 48, 52), (17, 48, 52), (24, 60, 47)]],
        False: [[(0, 24, 47), (5, 24, 47), (11, 15, 48), (21, 15, 48), (28, 24, 47)], [(0, 34, 51), (7, 34, 51), (15, 48, 42), (23, 48, 42), (31, 34, 51)], [(0, 57, 54), (3, 57, 54), (9, 46, 54), (17, 46, 54), (24, 57, 54)]]}
NOD = (12, 22)                         # the poses between which the first bee's weight bends the big flower


def bee_at(path, p):
    """A bee's place at pose p and whether it flies: a soft arc from flower to flower."""
    for (a, x0, y0), (b, x1, y1) in zip(path, path[1:] + [(BEATS,) + path[0][1:]]):
        if a <= p < b:
            u = float(ease((p - a) / (b - a)))
            move = (x0, y0) != (x1, y1)
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - (2.5 * np.sin(np.pi * u) if move else 0), move


def breeze(p):
    """The steps one slow wave of wind adds to the leaves, from left to right over the hill."""
    if not 3 <= p <= 29:
        return 0 * XX
    at = -24 + (p - 3) * 4.6
    return whole(1.6 * np.exp(-((XX + 0.5 * (YY - 40) - at + 3 * (vn(XX, YY, 7.0, 31) - 0.5)) / 9.0) ** 2), 2)


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    B = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = B.step.copy(), B.name.copy(), list(B.names)
    brow = B.brow
    T.step = np.where((T.name == T.index('pe_field')) & (YY >= brow), np.minimum(T.step + breeze(p), 8.5), T.step)
    x = tractor_at(p)
    if x is not None:
        M = Tones()
        M.sprite(TRACTOR, x, foot_at(brow, x), TRACTOR_INK)
        on = (M.step >= 0) & ((YY < brow) | ((YY <= brow) & (x > 31)))
        on &= ~B.hedge                                                      # it comes in from behind the hedge
        low = foot_at(brow, x) - int(brow[0, x + 6]) if x < 32 else 0
        on &= ~((XX < x + 4) & (low > 5))                                    # no lone exhaust over the crest
        on &= on.sum() > 8                                                  # and no scrap of it at the hedge
        T.step[on] = M.step[on]
        for i, n in enumerate(M.names):
            T.name[on & (M.name == i)] = T.index(n)
    for q in LEAVES:
        leaf(T, *q, light=0.0)
    nod = NOD[0] <= p < NOD[1]
    for i, (a, b, turn, mauve) in enumerate(FLOWERS):
        flower(T, a, b + (nod and i == 1), turn, mauve)
    for i, path in enumerate(BEES[art]):
        a, b, flies = bee_at(path, p)
        T.sprite(BEE[(p // 2 + i) % 2 if flies else 0], int(round(a)) - 1, int(round(b)) + (nod and i == 0), BEE_INK, flip=i == 1)
    return T


def dust(im, art, p):
    """A little red dust behind the wheels: each puff stays where it was raised, spreads, wears through and is gone after five poses; behind the hedge, in front of the sea and sky."""
    B = _STILL[art]
    for q in range(p - 5, p + 1):
        x = tractor_at(q % BEATS)
        if x is None or q % 2 or x < 24:
            continue
        age = p - q
        cx, cy = x + 11.0 + 0.3 * age, foot_at(B.brow, x) - 0.6 - 0.3 * age
        wide, high = (1.4, 1.9, 2.4, 2.7, 2.8, 2.8)[age], (0.9, 1.4, 1.8, 2.0, 2.0, 1.9)[age]
        u, v = (XX - cx) / wide, (YY - cy) / high
        on = (np.hypot(u, v) < 1) & (vn(XX + 5 * q, 1.4 * YY, 1.7, 41) > (0.0, 0.1, 0.22, 0.36, 0.5, 0.66)[age]) & (YY < B.brow) & ~B.hedge
        a = (0.95, 0.95, 0.9, 0.8, 0.66, 0.5)[age]
        im[on] = im[on] * (1 - a) + colours('pe_clay', np.where(u - v > 0.2, 9.0, 7.4))[on] * a


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    dust(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'field')


if __name__ == '__main__':
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
