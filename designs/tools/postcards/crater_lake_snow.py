"""crater-lake-snow: Crater Lake in May, for the Oregon series.

The picture. A clear gold evening high on the snowy rim of Crater Lake. Far below us the lake fills its ring of cliffs, the deepest blue there is: almost
ink under our feet, bright cobalt at the far shore, where the cliffs stand in it upside down. The low sun on the right turns the left wall gold and leaves
the right one blue-lilac, with snow in every gully. Wizard Island stands off centre, a neat cone of firs with a small dimple in its bare top and a
thread of turquoise round its foot. A deep white snowbank curls along the bottom edge, and an old whitebark pine, silver and bent by the wind, leans in
from the left.

Something alive. A Clark's nutcracker on the pine's long limb: pale grey, with a black wing, a white patch and a strong black bill.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The bird looks down, hops out along the limb in two hops, pecks at the cone
there, tips its head back and hops home. A crumb of snow falls from the limb. Meanwhile one cat's-paw of wind slides in from the right as a patch of darker
water, passes the island and fades.

The face. Plain evening sky behind the clock and the date; the rim starts below them, the pine keeps to the left column, and nothing at x 10-54 above
row 28 changes. No boats: none run on the lake in 2027.

Helpers of its own: rim (a ring of cliffs between a crest and a shore line, with leaning ribs and snow in the gullies), lake (deep water seen from
above, with the cliffs' and the island's reflections), cone (a small wooded cinder cone), drift (a snowbank of swells), trunk and tufts (a silver pine),
BIRD. The or_ ramps, Tones and the small helpers are copied from gorge_wildflowers.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'crater-lake-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Crater Lake", "category": "nature",
        "description": "Crater Lake lies impossibly blue inside its snowy ring of cliffs, round the dark cone of Wizard Island. A Clark's nutcracker "
                       "hops along a bent pine. #craterlake #oregon #pixelart"}
TEXT = ('#4C0A2C', '#06325A')         # the series' day pair: a marionberry clock and a lake-blue date

# The series' ramps from its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # the deep blue of a volcano's lake: ink (0-2), cobalt (3-5), bright blue (6-7), turquoise at the shore (8), shine (9-10)
    'or_crater': pk.make_ramp(['#080E48', '#0C2484', '#1446BE', '#2A7CDC', '#6CC0E4', '#DCF2EC']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # snow and glacier: blue shade (0-2), ice blue (3-5), lilac-white (6), rose cream (7-8), cream (9-10)
    'or_snow': pk.make_ramp(['#4860A8', '#7896D0', '#AAC6E8', '#DCDEEE', '#FEE4CA', '#FFF8E2']),
    # this design's own: cliffs of a caldera, violet-blue shade (0-2), mauve (3-4), rose-tan (5-6), gold (7-8), cream (9-10)
    'or_crater_rock': pk.make_ramp(['#2C2E66', '#545490', '#86709A', '#C08C80', '#EEB86E', '#FFE6AC']),
    # the shallows round the island: or_crater's cobalt (0-2), blue-green (3-5), turquoise (6-8), pale (9-10)
    'or_crater_shoal': pk.make_ramp(['#1238A4', '#1870C0', '#22A0C4', '#44CCC6', '#8CE8D2', '#DCF8E8']),
    # the dead silver wood of a whitebark pine: plum shade (0-2), lilac-grey (3-5), silver (6-7), sunlit cream (8-10)
    'or_crater_silver': pk.make_ramp(['#2A2048', '#5A4E78', '#9088A4', '#C8BCC0', '#F4DCC0', '#FFF4DC']),
})
FINE = ('or_sky',)                     # laid in quarter steps; the others in half steps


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


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on the
    left of the way), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i], (s, x, y, w)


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


# ---- the lake in its ring of cliffs

def span(line, x):
    return np.interp(x, *zip(*line))


# the wall by hand, from the left to the right, columns at the crest: buttresses (left foot, ridge, right foot, how far down its sheer rock reaches,
# tone) and the snow in the gullies (column and half width at the top, the same at the bottom, from, to; 0 the crest .. 1 the shore)
BUTTRESS = [(-6, 1, 8, .5, .3), (8, 10.5, 17, .62, .5), (17, 19, 27, .74, -.2), (27, 30, 33, .4, .4), (33, 35, 43, .55, 0), (43, 47.5, 50, .7, -.1), (50, 55.5, 58, .55, .4), (58, 60.5, 62.5, .7, .2), (62.5, 65.5, 72, .6, .5)]
CHUTES = [(8, .8, 9, 2.0, 0, .95), (17, 1.6, 15.5, .7, 0, .62), (22.5, .5, 24, 1.0, .1, .5), (27, .9, 27.5, 2.6, .12, 1), (33, 1.8, 33, .8, 0, .8), (39, .5, 40, 2.1, .4, .98),
          (43, 1.0, 43, 2.0, 0, .84), (50, 2.1, 48, 1.1, 0, .9), (57.5, .9, 55, 2.2, 0, .96), (62.5, 1.5, 60.5, .8, 0, .7)]


def rim(T, crest, shore, light, seed=0):
    """The broken wall round the lake. crest, shore: its upper and lower line (column, row); light: (column, steps), how much the wall as a whole looks at
    the low sun. Each buttress has a gold face on the right of its ridge and a blue one on the left, sheer rock above a paler slope of scree."""
    top = np.round(span(crest, XX) + 0.8 * (vn(XX, 0 * XX, 2.3, seed) - 0.5))
    foot = np.round(span(shore, XX) + 0.5 * (vn(XX, 0 * XX, 2.8, seed + 9) - 0.5))
    on = (YY >= top) & (YY < foot)
    v = np.clip((YY - top + 0.5) / np.maximum(1, foot - top), 0, 1)
    c = XX - (32 - XX) * 0.10 * v + 1.5 * (vn(XX * 0.5, YY, 2.4, seed + 1) - 0.5)
    sunny = span(light, XX)
    for i, (a, r, b, sheer, tone) in enumerate(BUTTRESS):
        here = on & (c >= a) & (c < b)
        face = np.where(c >= r, 1.0, -1.0)
        ledge = sheer + 0.16 * np.sin(c * 1.1 + i)
        rock = v < ledge
        slab = np.floor((c - r + 0.5 * v) / 2.6)
        s = 4.7 + tone + sunny + face * np.where(rock, 1.9, 0.8) + np.where(rock, 1.2 * (_hash(slab, np.floor(v * 2.4 + 2 * _hash(slab, i, 3)), seed) - 0.5), 0.5)
        s = s - 0.9 * ((v >= ledge - 0.12) & rock)                     # the dark foot of the sheer part
        T.put(here, 'or_crater_rock', whole(np.clip(s, 0.6, 9.4), 2))
        lies = here & (np.abs(v - ledge - 0.04) < 0.07) & (_hash(np.floor(c / 2.4), i, seed + 4) > 0.62) & (foot - top > 10)
        T.put(lies, 'or_snow', whole(np.clip(5.4 + 2.0 * sunny + 1.2 * face, 3.4, 9), 2))
    for i, (x0, w0, x1, w1, a, b) in enumerate(CHUTES):
        t = np.clip((v - a) / (b - a), 0, 1)
        off = c - (x0 + (x1 - x0) * t)
        lies = on & (v >= a) & (v <= b) & (np.abs(off) <= (w0 + (w1 - w0) * t) * (0.8 + 0.5 * vn(XX, YY, 1.6, seed + 20 + i)))
        T.put(lies, 'or_snow', whole(np.clip(5.8 + 1.6 * sunny + np.where(off < 0.2, 1.1, -1.4), 3.0, 9.2), 2))
    cap = on & (YY - top < np.round(1.9 * vn(XX, 0 * XX, 3.1, seed + 7) + 0.15))
    T.put(cap, 'or_snow', whole(np.clip(7.2 + 1.6 * sunny, 4.6, 9.4), 2))
    return foot


def lake(T, crest, foot, stops, island):
    """The water, every pixel below its shore line `foot`: stops of (row, step of or_crater), light far off and dark under us, in long level bars that
    grow toward us. The cliffs stand in it as a darker, broken band under the far shore; the island's cone hangs below the island, softer."""
    near = np.clip((YY - stops[0][0]) / (stops[-1][0] - stops[0][0]), 0, 1)
    s = np.interp(YY, *zip(*stops)) + (0.5 + 0.7 * near) * (vn(XX * (0.36 - 0.2 * near), YY, 1.2, 41) - 0.5) * 1.6
    tall = np.clip(0.6 * (foot - span(crest, XX)), 3, 8)            # the cliffs' mirror image, shortened by the steep view
    d = YY - foot
    slip = 2.6 * (_hash(0 * YY, YY, 8) - 0.5)
    edge = tall * (0.5 + 0.9 * vn(XX + slip, 0 * XX, 4.0, 43))
    s = s - 2.1 * (d < edge) * (1 - 0.4 * np.clip(d / np.maximum(1, edge), 0, 1))
    cx, base, half, high = island
    u = np.abs(XX + slip * 0.5 - cx) / half
    e = YY - base
    s = s - 1.8 * ((e >= 0) & (e < 0.95 * high * np.clip(1 - u, 0, 1) ** 1.15)) * (1 - 0.45 * np.clip(e / high, 0, 1))
    T.put(YY >= foot, 'or_crater', whole(np.clip(s, 1.2, 7.2), 2))


def cone(T, C):
    """Wizard Island: a cone with hollow flanks on a low apron of old lava, firs all over it, bare cinders round a small dimple at the top."""
    cx, base, half, high = C['at']
    left, right = C['skirt']
    u = np.where(XX < cx, (cx - 2 - XX) / (left - 2), (XX - cx - 2) / (right - 2)).clip(0, None)
    top = base - np.round((high - 1) * np.clip(1 - u, 0, 1) ** 1.7 + 0.9 * (vn(XX, 0 * XX, 1.4, 50) - 0.4) * (u > 0.1))
    low = base + np.round(C['belly'] * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + 1.6 * (vn(XX, 0 * XX, 2.4, 51) - 0.5))
    on = (u < 1) & (YY >= top) & (YY <= low)
    ring = np.zeros((N, N), bool)                                    # the turquoise shallows, a broken thread along the near shore
    for dx, dy in ((0, 1), (-1, 0), (1, 0), (1, 1)):
        ring |= np.roll(np.roll(on, dy, 0), dx, 1)
    ring &= ~on & (YY > base) & (vn(XX, YY, 1.9, 55) > 0.3)
    T.put(ring, 'or_crater_shoal', whole(4.2 + 3.4 * vn(XX, YY, 2.6, 52), 2))
    face = np.clip((XX - cx - 0.2 * (YY - base + high)) / (0.34 * half), -1, 1)
    s = 2.6 + 1.8 * face + 0.8 * (vn(XX, YY, 2.6, 53) - 0.5)
    T.put(on, 'or_fir', whole(np.clip(s, 0.8, 8)))
    rnd = np.random.RandomState(C['seed'])                           # single firs, from the far ones to the near: a lit tip over a dark foot
    for r in range(int(base - high) + 4, int(base + C['belly']) + 1, 2):
        x = cx - left + rnd.uniform(0, 4)
        while x < cx + right:
            q, y = int(round(x)), r + rnd.randint(0, 2)
            if 0 <= q < N and y + 1 < N and on[y, q] and on[y + 1, q]:
                f = face[y, q]
                T.dot(q, y, 'or_fir', 3.8 + 2.4 * f + rnd.uniform(-0.8, 0.8))
                T.dot(q, y + 1, 'or_fir', 1.4 + 1.0 * f)
                if rnd.uniform() < 0.5:
                    T.dot(q - 1, y + 1, 'or_fir', 1.2 + 1.0 * f)
            x += rnd.uniform(2.6, 6.0)
    shore = on & (np.roll(~on, -1, 0)) & (YY >= base)
    T.put(shore, 'or_crater_rock', whole(2.4 + 2.6 * face + 1.6 * (vn(XX, YY, 1.5, 54) - 0.5), 2))
    for x, r, name, step in C['bare']:
        T.dot(cx + x, base - high + r, name, step)


def drift(T, swells):
    """The near snowbank: swells of (column, row) crest lines from the far one to the near one, each with how many rows it falls through and how blue it
    gets. Where it looks at the sun it is cream; where it turns away it has one bright lip over a blue face."""
    for i, (line, reach, low) in enumerate(swells):
        fine = curve(line, XX)
        away = np.clip(-(curve(line, XX + 3) - curve(line, XX - 3)) / 6 / 0.34, 0, 1)
        d = YY - np.round(fine)
        t = np.clip(d / (reach * (0.75 + 0.5 * vn(XX, 0 * XX, 9.0, 60 + i))), 0, 1)
        s = 9.2 - (9.2 - low) * ease(t) - 4.4 * away * ease(d / 2.6) * (1 - 0.45 * t) + 0.5 * (vn(XX * 0.35 - 0.2 * YY, YY, 2.2, 63 + i) - 0.5)
        T.put(d >= 0, 'or_snow', whole(np.clip(s, 2.6, 9.6)))


# ---- the pine

def trunk(T, path, seed, light=0.0):
    """A silver limb along a hand-laid path of (x, row, width): bright on the sun's side, violet on the other, with grain that runs along it."""
    s, d, w, way = along(path)
    on = np.abs(d) <= np.maximum(0.5, w / 2)
    k = np.clip(np.searchsorted(way[0], s), 1, len(way[0]) - 2)
    dx, dy = np.gradient(way[1])[k], np.gradient(way[2])[k]
    n = np.hypot(dx, dy) + 1e-9
    across = d / np.maximum(0.5, w / 2) * ((-dy * 0.78 + dx * -0.62) / n)     # plus on the sun's side of the limb, whichever way it runs
    grain = vn(d * 0.9 + 0.12 * s + 40, s * 0.16, 1.0, seed) - 0.5        # it twists as it climbs
    T.put(on, 'or_crater_silver', whole(np.clip(5.0 + light + 2.9 * across + 4.6 * grain * np.clip((w - 1.8) / 2, 0, 1), 0.8, 9.6), 2))


def tufts(T, clumps, seed=0):
    """Dense tufts of needles at the ends of the limbs, far ones first: (column, row of the middle, half width, half height, step). Each is a handful of
    small brushes swept up and away from the wind, dark underneath, with lit tips toward the sun."""
    for i, (x, y, rx, ry, step) in enumerate(clumps):
        rnd = np.random.RandomState(seed + i)
        n = max(3, int(rx * ry * 0.55))
        at = [(x + rx * 0.72 * math.cos(2.4 * k + i) * math.sqrt((k + 0.5) / n), y + ry * 0.66 * math.sin(2.4 * k + i) * math.sqrt((k + 0.5) / n)) for k in range(n)]
        for k, (bx, by) in enumerate(sorted(at, key=lambda q: q[1])):
            w, h = rnd.uniform(1.7, 2.6), rnd.uniform(1.3, 1.9)
            ux, uy = (XX - bx - 0.5 * (by - YY)) / w, (YY - by) / h
            on = np.hypot(ux, uy) < 1
            s = step + 1.5 * ux - 1.5 * uy - 0.4 + 0.6 * ((by - y) / ry < 0) + 0.8 * (_hash(XX, YY, seed + 30 + i) - 0.5)
            T.put(on, 'or_fir', whole(np.clip(s, 0.6, 7.2)))


# The nutcracker, by hand, facing the lake. g pale grey in the sun, G grey, s its shade, d black wing, w white, b bill, k eye, l leg
BIRD = {
    'stand': ['......ggg...',
              '.....gGkGbbb',
              '....gGGGg...',
              '..dddGGGg...',
              '.dddddGGg...',
              'dddwwdGs....',
              'wdd..Gs.....',
              'w....l.l....'],
    'hop': ['......ggg...',
            '.dd..gGkGbbb',
            '.ddddGGGg...',
            '.dddddGGg...',
            '.dddwwGGg...',
            'wddd.GGs....',
            'wd...Gs.....',
            'w.....l.....',
            '............'],
    'look': ['............',
             '............',
             '....gGGgg...',
             '..dddGGGkg..',
             '.dddddGGGGb.',
             'dddwwdGg...b',
             'wdd..Gs.....',
             'w....l.l....'],
    'down': ['.w..........',
             '.wdd........',
             '..dddd......',
             '...ddddGg...',
             '...wwdGGGg..',
             '.....dGGGGg.',
             '.....GsGkGg.',
             '.....l.l.gb.',
             '.....l.l..bb'],
    'up': ['..........bb',
           '......ggGb..',
           '.....gGkG...',
           '....gGGGg...',
           '..dddGGGg...',
           '.dddddGGg...',
           'dddwwdGs....',
           'wdd..Gs.....',
           'w....l.l....'],
}
BIRD_INK = dict(g='#E6E0E0', G='#B2B0C8', s='#7C7EA8', d='#12102A', w='#FFF8E6', b='#0C0A1C', k='#0C0A1C', l='#1A1630')


def figure(im, rows, x, foot, ink):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the two pictures

# the bare top of the cone: the far lip of its little crater, the shaded hollow, the near lip. (columns from its middle, rows down, ramp, step)
SUMMIT = [(x - 2, r, 'or_crater_rock', t) for r, row in enumerate([[None, 4.4, 5.4, 6.6, None], [3.4, 1.8, 2.4, 4.6, 7.2], [None, 3.6, 4.6, 6.0, 6.6], [None, None, 3.8, None, 5.6], [None, None, None, None, 4.8]])
          for x, t in enumerate(row) if t is not None]

PLAN = {
    True: dict(
        sky=[(0, 1.4), (5, 3.2), (9, 5.2), (14, 8.4)],
        crest=[(-1, 5), (6, 7), (11, 10), (15, 8.4), (23, 8), (27, 11), (32, 12.4), (37, 11), (40, 9), (44, 11), (49, 10), (54, 6), (59, 5), (64, 1)],
        shore=[(-1, 33), (6, 28), (14, 24), (24, 21.4), (34, 21), (44, 22), (52, 25), (58, 30), (62, 37), (64, 43)],
        light=[(0, 0.5), (20, 0.5), (36, 0.1), (48, -0.7), (64, -1.2)],
        water=[(21, 7.2), (27, 5.8), (36, 4.2), (46, 3.2), (56, 2.2)],
        isle=dict(at=(45, 37, 15, 11), skirt=(16, 14), belly=3.0,
                  bare=SUMMIT, seed=4),
        swells=[([(-1, 47), (10, 49), (22, 54.5), (33, 58), (43, 57), (53, 51), (64, 47)], 8, 4.2),
                ([(-1, 57), (10, 56), (22, 59), (33, 63), (64, 78)], 7, 4.6), ([(30, 78), (40, 63), (50, 59), (64, 57)], 7, 4.6)],
        limbs=[[(3, 62, 8), (4, 52, 6.4), (8, 43, 5.2), (7, 33, 4.2), (3, 24, 3.4), (4, 14, 2.6), (9, 6, 1.6)],
               [(7, 42, 3.4), (13, 44, 2.6), (20, 43.6, 2.2), (26, 45.2, 1.6), (29, 45.6, 1)],
               [(8, 35, 2), (12, 35, 1.4), (15, 33, 1)],
               [(4, 25, 2.4), (10, 21, 1.8), (16, 20, 1.2)]],
        tufts=[(1, 17, 5, 3.6, 2.6), (7, 6, 6, 4, 3.0), (15, 2, 7, 3, 3.6), (13, 18, 5, 3, 3.0), (20, 17, 5, 2.8, 3.6), (28, 45.4, 3.4, 2.6, 3.6)],
        bird=(12, 42), hop=4, snow=[(10, 42), (11, 43), (12, 43), (21, 42), (22, 42)], cone=[(26, 43, 'or_crater_rock', 3.6), (27, 43, 'or_crater_rock', 5.4), (26, 44, 'or_crater_rock', 1.6), (27, 44, 'or_crater_rock', 2.6)], crumb=(22, 45), paw=47),
    False: dict(
        sky=[(0, 1.2), (10, 2.0), (18, 3.3), (24, 5.0), (30, 8.2)],
        crest=[(-1, 20), (6, 22), (11, 25.6), (15, 26), (23, 26), (27, 27.6), (32, 28.6), (37, 27.6), (40, 26), (44, 27.4), (49, 25.4), (54, 21), (59, 19), (64, 15)],
        shore=[(-1, 43), (6, 39.5), (14, 37), (24, 35.4), (34, 35), (44, 35.6), (52, 38), (58, 42), (62, 47), (64, 51)],
        light=[(0, 0.5), (20, 0.5), (36, 0.1), (48, -0.7), (64, -1.2)],
        water=[(35, 7.0), (40, 5.6), (47, 4.0), (58, 2.6)],
        isle=dict(at=(45, 47, 13, 9), skirt=(14, 12), belly=2.4,
                  bare=SUMMIT, seed=9),
        swells=[([(-1, 55), (10, 56), (22, 59), (33, 61.4), (43, 60.6), (53, 56.4), (64, 53)], 7, 3.6)],
        limbs=[[(2, 64, 7), (3, 57, 5.6), (6, 50, 4.6), (5, 42, 3.6), (1, 33, 3), (2, 24, 2.2), (5, 17, 1.4)],
               [(5, 51, 3), (11, 52.6, 2.2), (18, 52, 2), (24, 52.6, 1.4), (27, 52, 1)]],
        tufts=[(1, 26, 4.6, 3.2, 2.8), (5, 16, 4.4, 3.4, 3.4), (0, 11, 4, 2.6, 3.0), (26, 51.4, 3, 2.4, 3.6)],
        bird=(9, 50), hop=4, snow=[(8, 51), (9, 51), (19, 51)], cone=[(24, 50, 'or_crater_rock', 3.6), (25, 50, 'or_crater_rock', 5.4), (24, 51, 'or_crater_rock', 1.6), (25, 51, 'or_crater_rock', 2.6)], crumb=(19, 54), paw=54),
}

# the bird's loop at each pose: (share of the way along the branch 0..2, its drawing)
ACT = {7: (0, 'look'), 8: (0, 'look'), 10: (1, 'hop'), 11: (1, 'stand'), 13: (2, 'hop'), 14: (2, 'stand'), 15: (2, 'look'), 16: (2, 'look'), 17: (2, 'down'), 18: (2, 'look'),
       19: (2, 'down'), 20: (2, 'down'), 21: (2, 'look'), 22: (2, 'stand'), 23: (2, 'up'), 24: (2, 'up'), 25: (2, 'stand'), 26: (1, 'hop'), 27: (1, 'stand'), 28: (0, 'hop')}
ACT.update({9: (0, 'stand'), 12: (1, 'stand')})


def paw(P, p):
    """The cat's-paw at pose p: steps taken from the water at each pixel. One patch of ruffled dark water slides in from the right, past the foot of
    the island, and fades out in front of us."""
    t = (p - 3) / 25
    if not 0 < t < 1:
        return np.zeros((N, N))
    cx, cy = 66 - 46 * t, P['paw'] - 3 + 3 * t
    u = (XX - cx - 0.8 * (YY - cy)) / 17
    v = (YY - cy) / 4.4
    body = np.clip(1.5 * (1 - np.hypot(u, v)), 0, 1)
    ruffle = 0.75 + 0.5 * vn((XX - cx) * 0.4 + 60, YY, 1.2, 71)
    return -2.6 * whole(np.clip(body * ruffle, 0, 1), 4) * min(1, 5 * t) * ease((1 - t) * 2.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        A, W, B = Tones(), Tones(), Tones()
        sky(A, P['sky'])
        foot = rim(A, P['crest'], P['shore'], P['light'], seed=5)
        lake(W, P['crest'], foot, P['water'], P['isle']['at'])
        cone(B, P['isle'])
        drift(B, P['swells'])
        for i, path in enumerate(P['limbs'][::-1]):
            trunk(B, path, 80 + i)
        tufts(B, P['tufts'], 90)
        for x, r, name, step in P['cone']:
            B.dot(x, r, name, step)
        for x, r in P['snow']:
            B.dot(x, r, 'or_snow', 8.6)
        for T in (A, B):
            uncross(T)
        _STILL[art] = A, W, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, W, B = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    W.lay(im, np.maximum(paw(P, p), np.minimum(0, 1.4 - W.step)))
    B.lay(im)
    if 13 <= p <= 20:                                                # a crumb of snow, shaken off as the bird lands, falls past the dark water
        x, y = P['crumb'][0], P['crumb'][1] + (p - 13) * 2 + (p - 13) ** 2 // 4
        if y < curve(P['swells'][0][0], np.array([float(x)]))[0]:
            im[int(y), x] = colours('or_snow', np.array(7.4))
    way, pose = ACT.get(p, (0, 'stand'))
    figure(im, BIRD[pose], P['bird'][0] + round(way * P['hop'] / 2), P['bird'][1], BIRD_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'rim_view')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(BIRD_INK.values()))
    pk.finish(problems, code)
