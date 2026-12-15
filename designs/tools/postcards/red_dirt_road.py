"""red-dirt-road: a red dirt road in Oklahoma after the rain, a box turtle crossing it.

The picture. The storm has moved off to the right, a slate-blue cloud with peach edges over a pale curtain of rain and a short piece of rainbow; the sky is clear and peach over the low sun on
the left. A road of wet red earth lies flat and straight to a level horizon, filling the panel's foot and ending 3 px wide in pale haze: wine-dark in its two broken wheel ruts, red-orange on the crown, with level wet bands and a few
tufts. Long level puddles lie across the ruts, each a mirror: peach or lilac at its far edge, blue near us, the cloud as broken dashes, a blade of grass upside down. Green fields on both sides, a few pink and yellow flowers,
a fence of posts and one wire going back with the road, one far line of trees.

Something alive. A box turtle on the crown: a high dark shell with amber rays, a moss-green head and legs flecked with orange.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the turtle stands half-way over with its head up. It walks six slow steps to the near puddle and stretches its
neck over the water to look. Two late drops ring the puddle and it draws its head in; then it looks out, turns round, walks the six steps back and turns again, which closes the loop. A pixel's
drift of the clouds in the water is undone under the second ring. One breath of wind crosses the grass.

The face. Plain sky lies behind the clock and the date, the same cloud, smaller, with its rain and rainbow stands right of column 46, the horizon is at row 32. Nothing at x 10-54 above row 28 changes.

To copy: ground (the place across a straight road that flares toward us), road (level shading over ruts), puddles (hand-laid rows), drops (open rings),
cloud (four tones by depth inside each head, counted toward the sun), turtle with BIG and SMALL.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-dirt-road'
FRAMES, SPEED = 48, 200
BEATS = 32                            # poses a loop on the shared beat
META = {"title": "Red Dirt Road", "category": "nature",
        "description": "A box turtle crosses a wet red dirt road in Oklahoma after the rain, puddles full of sky between green fields. "
                       "#oklahoma #turtle #pixelart"}
# the series' day pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps, as the opener (tallgrass_bison.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # far prairie and fields in morning or evening haze: slate-teal (0-2), sage (3-5), pale sage (6-7), straw light (8-10)
    'ok_haze': pk.make_ramp(['#3E6E84', '#5E9090', '#8AB096', '#BACA9C', '#E6DEAA', '#FFF0C0']),
    # prairie and field green: blue-green shade (0-2), grass (3-5), fresh green (6-7), sun through it (8-10)
    'ok_prairie': pk.make_ramp(['#123A48', '#1B5E48', '#348444', '#70AC42', '#BCCE58', '#F6E896']),
    # red earth and red rock: wine shade (0-2), brick red (3-4), red-orange (5-6), apricot (7-8), pale sand (9-10)
    'ok_earth': pk.make_ramp(['#34123C', '#6A2040', '#A63C36', '#D06840', '#EE9E60', '#FFDCA4']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # river and puddle water: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # moss and mossy rock: blue-black (0-1), dark moss (2-3), moss (4-5), gold-green (6-8), light through it (9-10)
    'ok_moss': pk.make_ramp(['#14263E', '#234A40', '#466E36', '#7E943A', '#BEBC54', '#F2EA94']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # dark umber coats: near black (0-1), dark umber (2-3), umber (4-5), brown (6), gold rim (7-8), bright rim (9-10)
    'ok_umber': pk.make_ramp(['#140C26', '#2E1C34', '#52302E', '#82502F', '#D8923E', '#FFD88C']),
    # yellow flowers and a meadowlark's breast: bronze (0-1), ochre (2-3), gold (4-5), yellow (6-8), pale (9-10)
    'ok_gold': pk.make_ramp(['#6A3A28', '#A8641E', '#DC9614', '#FAC820', '#FFE45C', '#FFF6BC']),
    # orange flowers (butterfly weed, paintbrush): rust (0-2), red-orange (3-4), orange (5-6), amber (7-8), pale (9-10)
    'ok_orange': pk.make_ramp(['#74242C', '#B83C1E', '#EE6418', '#FF9026', '#FFBE4A', '#FFE898']),
    # violet flowers (coneflower, thistle, verbena): plum (0-2), violet (3-5), pale violet (6-7), blush (8-10)
    'ok_violet': pk.make_ramp(['#46286A', '#7C489C', '#B07AC4', '#DAAADC', '#F4D2EA', '#FFF2F2']),
    # cream flowers (wild indigo, yucca): olive shade (0-2), straw (3-5), cream (6-8), white (9-10)
    'ok_cream': pk.make_ramp(['#5C6450', '#989468', '#CCC08C', '#F0E2AC', '#FCF2CC', '#FFFCEC']),
})
FINE = ('ok_sky',)          # laid in quarter steps; the others in half steps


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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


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


# the big bison facing left, by hand, without her head: the shaggy cape of the forequarters is the lighter part, the hindquarters small and dark


# ---- the sky after the storm

def sky(T, P):
    """Plain sky: soft blue above, lilac, then clear peach toward the low sun on the left."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, reach, up = P['glow']
    s = s + up * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (0.36 * reach)) ** 2)
    T.put(YY < P['hy'], 'ok_sky', whole(np.clip(s, 0, 9.4), 4))


def cloud(T, heads, base, rain=None):
    """The storm that has moved off, in broad flat planes. heads: (column, row, half width, half height, tone) by hand, far ones first; base: its level foot. How deep a pixel lies inside its
    own head, counted toward the low sun, picks one of four tones: peach rim, rose, mauve, slate. rain: (column, lean, step), the pale curtain under it."""
    if rain:
        x0, lean, step = rain
        on = (YY > base - 1) & (YY < N) & (XX > x0 + lean * (YY - base) + 1.6 * (vn(XX * 0, YY, 3.0, 5) - 0.5))
        T.put(on, 'ok_storm', whole(step + 0.14 * (YY - base) - 0.8 * np.clip((XX - x0) / 14, 0, 1), 2))
    for i, (cx, cy, rx, ry, up) in enumerate(heads):
        def inside(x, y):
            wob = 1 + 0.16 * (vn(x, y, 2.6, i) - 0.5)
            return (((x - cx) / (rx * wob)) ** 2 + ((y - cy) / (ry * wob)) ** 2 <= 1) & (y <= base)
        on = inside(XX, YY)
        s = np.full((N, N), 3.2)
        for reach, tone in ((9.0, 4.6), (5.2, 6.4), (2.4, 8.6)):
            s = np.where(~inside(XX - 0.70 * reach, YY - 0.72 * reach), tone, s)
        s = np.where(YY > base - 1.5, 2.6, s)
        T.put(on, 'ok_storm', whole(np.clip(s + up, 1.6, 9.2)))


def rainbow(im, P):
    """A short soft piece of rainbow low against the slate cloud, on the side away from the sun."""
    cx, cy, r, top, low, strength = P['bow']
    d = np.hypot(XX - cx, YY - cy) - r
    for i, c in enumerate(('#B48CD8', '#7CB4D8', '#A8D8A0', '#F8DC94', '#F8A48C')):
        on = (np.round(d) == i) & (YY < P['hy']) & (XX > cx)
        a = strength * ease((YY - top) / 5.0) * on * np.clip((low - YY) / 3.0, 0.3, 1)
        im[:] = im * (1 - a[..., None]) + np.array(rgb(c), float) * a[..., None]


# ---- the land, laid out from one vanishing point

def ground(P):
    """For each pixel below the horizon: rows below it (d), the place across the road (f: 0 at its left edge, 1 at its right) and the road's width there in pixels. The sides flare: the
    road narrows fast near us and then slowly, which lays it flat; straight sides running to a point stand up like a roof."""
    d = np.maximum(YY - P['hy'] + 0.6, 0.6)
    left, right = (P['vx'] + side * (0.8 + q * d ** 1.85) for side, q in zip((-1, 1), P['flare']))
    return d, (XX - left) / (right - left), right - left


def fields(T, P):
    """Rain-washed grass on both sides: long level swells that close up toward the horizon, brighter toward the sun, with short upright tufts near us."""
    d = ground(P)[0]
    on = YY >= P['hy']
    band = vn(XX * 0.35 / np.sqrt(d / 8) + 9, 9.0 * np.log(d + 1.5), 2.6, 3)
    tuft = vn(XX / (0.5 + d / 22), YY / (0.9 + d / 11), 1.0, 7)
    s = P['lush'] + 2.6 * (band - 0.5) + 1.8 * (tuft - 0.5) * np.clip(d / 12, 0, 1) - 2.6 * np.clip((d - 8) / 26, 0, 1)
    s = s + 0.7 * np.clip((P['vx'] - XX) / 30, -1, 1)
    T.put(on, 'ok_prairie', whole(np.clip(s, 1.6, 8.6)))
    T.put(on & (d < 2), 'ok_haze', 5.0)


def road(T, P):
    """The road, lying flat: wet red earth with two wheel ruts, a raised crown and soft shoulders. All its shading is level: wet bands and tyre ripples break the ruts' long lines."""
    d, f, wide = ground(P)
    n = vn(XX / (0.7 + d / 18), YY / (0.6 + d / 24), 1.0, 11) - 0.5
    g = f + n * 0.05
    on = (YY >= P['hy'] + 1) & (g > 0) & (g < 1)
    level = vn(XX / (3 + d / 5), YY, 1.15, 21) - 0.5                 # long level patches, never streaks that run up the road
    h = f + 0.05 * level
    s = np.where((h > 0.30) & (h < 0.62), 5.8, 5.0)
    for i, (a, b) in enumerate(P['ruts']):
        u = (h - a) / (b - a)
        px = 1.1 / np.maximum(wide * (b - a), 1)                    # one panel pixel across the rut
        worn = vn(0 * XX + 7 * i, YY, 2.3, 51) > 0.40               # where the rut is deep; between, the mud has closed
        s = np.where((u > 0) & (u < 1), np.where(worn, 2.8, 3.8), s)
        s = np.where((u > 0) & (u < px) & worn, 2.0, s)             # its bank away from the sun
        s = np.where((u > 1) & (u < 1 + px) & worn, 6.6, s)         # and the one that faces it
    s = s + 1.7 * level * np.clip(d / 8, 0.2, 1)
    s = s + 1.6 * np.clip((10 - d) / 10, 0, 1)                      # paler with distance
    T.put(on, 'ok_earth', whole(np.clip(s, 1.4, 8)))
    for y, a, b, step in P['ripples']:                               # faint level rows: wet bands and the marks of tyres
        T.put(on & (YY == y) & (XX >= a) & (XX <= b), 'ok_earth', step)
    for y, a, b in P['shine']:
        T.put(on & (YY == y) & (XX >= a) & (XX <= b), 'ok_river', 4.6)
    T.put(on & (d < 2), 'ok_haze', 6.0)                              # its far end sinks into the pale haze
    T.put(on & (d >= 2) & (d < 3), 'ok_earth', 8.4)
    T.put(on & (d >= 3) & (d < 5), 'ok_earth', 7.4)
    T.put((YY >= P['hy'] + 4) & (g >= -0.9 / wide) & (g < 0), 'ok_prairie', 3)   # the root of the verge


def grass(T, P):
    """Tufts by hand on the crown and along both edges: (column, foot row, rows tall, blades, step)."""
    rnd = np.random.RandomState(4)
    for x, foot, tall, blades, step in P['tufts']:
        for b in range(blades):
            u = (b + 0.5) / blades - 0.5
            h = max(1, int(round(tall * (1 - 1.1 * abs(u)) * rnd.uniform(0.75, 1.15))))
            lean = 1.7 * u * tall * 0.5
            for j in range(h):
                T.dot(x + u * blades * 0.9 + lean * (j / max(1, tall)) ** 1.5, foot - j, 'ok_prairie', 2.4 + (step + (b % 2) - 2.4) * min(1, 1.5 * j / max(1, h - 1) if h > 1 else 1))


def trees(T, P):
    """One far line of trees, a joined mass with unlike round tops, over a pale foot of mist."""
    for x, w, h, s in P['trees']:
        on = (np.hypot((XX - x) / w, (YY - P['hy'] - 0.4) / h) <= 1) & (YY <= P['hy'])
        T.put(on, 'ok_leaf', whole(s + 1.4 * ((XX - x) / w < -0.1) * (YY < P['hy'] - 0.3 * h), 2))


def fence(T, P):
    """Posts and one wire running back with the road; the wire rests on the tops, so nothing crosses."""
    u, tall = P['fence'][:2]
    for d in P['fence'][2]:
        x, foot = P['vx'] + u * d, P['hy'] + d
        h = max(1, int(round(tall * d)))
        wide = 2 if d > 11 else 1
        for j in range(h):
            for i in range(wide):
                T.dot(round(x) + i, round(foot) - j, 'ok_wood', (6.2 if i == 0 else 2.0) if wide == 2 else 2.4)
    far = min(P['fence'][2])
    for x in range(int(P['vx'] + u * far), N):
        d = (x - P['vx']) / u
        T.dot(x, round(P['hy'] + d) - max(1, int(round(tall * d))), 'ok_wood', 3.0)


def flowers(T, P):
    """Roadside flowers in unlike groups."""
    for kind, x, y in P['flowers']:
        ramp, rows = BLOOMS[kind]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    T.dot(x + i, y + j, *({'g': ('ok_prairie', 2.4), 'G': ('ok_prairie', 5), 'c': ('ok_gold', 5)}.get(ch) or (ramp, 'jklmnopqrs'.index(ch))))


BLOOMS = {'pink': ('ok_violet', ['.qr.', 'qcrq', '.qpg', '..g.']), 'pink2': ('ok_violet', ['qr', 'pq', 'g.']),
          'gold': ('ok_gold', ['.rs.', 'rnqg', '.qp.', '.g..']), 'gold2': ('ok_gold', ['rq', 'qg']), 'dotp': ('ok_violet', ['q']), 'doty': ('ok_gold', ['q'])}


# ---- puddles: hand-laid level rows of (row, first column, last column), pointed at both ends

def rows_mask(rows):
    on = np.zeros((N, N), bool)
    for y, a, b in rows:
        on[y, max(0, a):b + 1] = True
    return on


def puddles(T, P, drift=0):
    """Water lying flat, with no outline: a broken darker bank along the far edge only, and one row of wet wine-red with a glint on the near side. In it the sky turned over: peach at the far
    edge, blue near us, the cloud as broken level dashes with soft ends, and short upright reflections of the grass behind. drift: columns the mirrored cloud has moved."""
    for rows, stops, dashes, blades, glints in P['puddles']:
        on = rows_mask(rows)
        near, far = np.zeros_like(on), np.zeros_like(on)
        near[1:], far[:-1] = on[:-1], on[1:]
        T.put(near & ~on, 'ok_earth', 2.4)
        T.put(far & ~on & (vn(XX, YY, 2.2, 61) > 0.42), 'ok_earth', 2.0)
        for x, y, long in glints:
            T.put((YY == y) & (XX >= x) & (XX < x + long), 'ok_river', 4.4)
        T.put(on, 'ok_sky', whole(np.interp(YY - rows[0][0], range(len(stops)), stops), 4))
        T.put(on & (YY == rows[0][0]), 'ok_river', stops[0])     # the low peach sky, dimmed: cream here makes the water a slab
        for x, y, long in dashes:
            at = XX - x - drift
            T.put(on & (YY == y) & (at >= -1) & (at <= long), 'ok_mist', 5.0)
            T.put(on & (YY == y) & (at >= 0) & (at < long), 'ok_mist', 8.4)
        for x, y, long in blades:
            T.put(on & (XX == x) & (YY >= y) & (YY < y + long), 'ok_pool', 2.6)


# ---- the turtle, by hand, facing right: # dark shell, y and Y its bright and dull rays, e the flared edge

# each head: its first column and row on the shell, then its drawing; h skin, k its shade, o orange fleck, i the eye, g the pale jaw
BIG = {
    'shell': ['....####....',
              '..########..',
              '.##y##y##y#.',
              '.#y##y###y##',
              '#Y##y####Y##',
              '####Y##y##y#',
              'eeeeeeeeeeee'],
    'up': (11, -2, ['.hhh.', 'hhhhh', 'hhihg', 'khohg', 'kohh.', 'kohh.', 'kkh..', 'kk...']),
    'out': (11, 1, ['...hhh.', '.hhhihh', 'kohhohg', 'kohhgg.', 'kkk....']),
    'low': (11, 2, ['....hhh.', '.hhhhihh', 'kohhhohg', 'kkoh.gg.']),
    'in': (11, 4, ['hh', 'kg', 'k.']),
    'peep': (11, 3, ['.hh.', 'hhih', 'kohg', 'kk..']),
    # half-way round, seen shortened, the head in front of the shell
    'turn': ['...####...',
             '.###y###..',
             '.#y##Y##..',
             '#y##y##y#.',
             '#Y##y#hhh.',
             '#####hhihh',
             'eeeekhohhg',
             '.HH.kohhg.',
             '.HH..kh...']}
SMALL = {
    'shell': ['....###....',
              '..#######..',
              '.##y##y##y.',
              '.#y##y##y##',
              '#Y##y###Y##',
              '####Y##y##y',
              'eeeeeeeeeee'],
    'up': (10, -2, BIG['up'][2]),
    'out': (10, 1, ['..hhh.', 'hhhihh', 'ohhohg', 'kohgg.', 'kkk...']),
    'low': (10, 2, ['...hhh.', 'hhhhihh', 'ohhhohg', 'kko.gg.']),
    'in': (10, 4, BIG['in'][2]),
    'peep': (10, 3, BIG['peep'][2]),
    'turn': BIG['turn']}


def turtle(T, x, foot, head='up', walk=0, flip=False, K=BIG):
    """The turtle with its shell's first column at x and its soles on row foot. walk: 0 stands, 1 .. 4 the four poses of a stride, each foot keeping its ground while the body goes on."""
    px = {}
    shell = K['shell']
    wide, tall = len(shell[0]), len(shell)
    y0 = -1 - tall                                                # the shell stands two rows clear of the ground
    if head == 'turn':
        for j, row in enumerate(K['turn']):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[i + 1, j - len(K['turn']) + 1] = ch
    else:
        swing = {0: (0, 0), 1: (1, -1), 2: (0, 0), 3: (-1, 1), 4: (0, 0)}[walk]
        for (c, near), go in (((wide - 5, 0), swing[1]), ((3, 0), swing[0])):      # the far pair, darker
            for j in range(3):
                for i in range(2):
                    px[c + i + (go if j > 0 else 0), j - 2] = 'K'
        for (c, near), go in (((wide - 4, 1), swing[0]), ((1, 1), swing[1])):
            for j in range(3):
                for i in range(3 if j < 2 else 2):
                    px[c + i + (go if j > 0 else 0), j - 2] = 'o' if (i, j) == (1, 1) and c > 4 else 'H'
        hx, hy, rows = K[head]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[hx + i, y0 + hy + j] = ch
        for j, row in enumerate(shell):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[i, y0 + j] = ch
    if flip:
        px = {(wide - 1 - a, b): ch for (a, b), ch in px.items()}
    ink = {'#': ('ok_umber', 2.0), 'y': ('ok_gold', 4.4), 'Y': ('ok_gold', 2.4), 'e': ('ok_umber', 4.0), 'h': ('ok_moss', 4.4), 'H': ('ok_moss', 4.2), 'k': ('ok_moss', 2.0), 'K': ('ok_moss', 1.2),
           'o': ('ok_orange', 5.4), 'g': ('ok_wood', 7.0), 'i': ('ok_umber', 0)}
    for (a, b), ch in px.items():
        ramp, s = ink[ch]
        if ch in '#e':
            if (a, b - 1) not in px or (a - 1, b) not in px:      # the rim toward the low sun
                s = 2.8 if a < 0.62 * wide else 1.6
            elif ch == '#' and 0.15 * wide < a < 0.45 * wide and b < y0 + 0.5 * tall and ((a, b - 2) not in px or (a - 2, b) not in px):
                s = 5.4                                            # the wet shine, one pixel inside the outline
        T.dot(x + a, foot + b, ramp, s)


# ---- the picture

PLAN = {
    True: dict(hy=23, vx=40, flare=(0.053, 0.032), ruts=((0.08, 0.26), (0.68, 0.86)), lush=6.0, main=3,
               sky=[(0, 1.0), (7, 2.2), (13, 4.2), (18, 6.0), (23, 7.6)], glow=(4, 22, 26, 1.8),
               cloud=([(36, 10, 9, 5, 0.2), (46, 5, 11, 9, 0.4), (63, 4, 13, 12, 0), (55, 11, 12, 6, -0.2), (41, 12, 8, 4, -0.2)], 15, (43, 0.25, 4.6)),
               bow=(28, 33, 24, 14, 24, 0.8),
               trees=[(3, 5, 1.2, 3.6), (8, 3.4, 2.7, 3.0), (14, 5, 1.8, 3.4), (20, 5, 1.1, 3.6), (50, 4, 1.6, 2.8), (57, 6, 3.2, 2.6), (64, 5, 2.4, 2.4)],
               fence=(1.05, 0.40, (3, 4, 5.6, 8.2, 12.6, 20)),
               tufts=[(17, 43, 3, 4, 6), (13, 47, 4, 5, 6.4), (8, 51, 5, 6, 6), (3, 55, 6, 6, 6.6), (0, 57, 7, 4, 6), (57, 49, 4, 5, 6), (61, 53, 5, 6, 5.6), (63, 57, 7, 5, 6), (26, 36, 2, 4, 6.4), (49, 40, 3, 4, 6),
                      (38, 41, 2, 6, 6), (34, 44, 2, 8, 5.6), (39, 36, 2, 4, 6)],
               flowers=[('pink', 2, 47), ('pink2', 7, 45), ('pink2', 0, 52), ('gold2', 12, 42), ('gold', 59, 46), ('gold2', 56, 43), ('pink2', 61, 52), ('doty', 18, 38), ('dotp', 9, 41)],
               ripples=[(41, 24, 33, 4.4), (48, 14, 24, 2.6), (49, 33, 41, 5.0), (56, 43, 55, 4.6), (58, 40, 49, 2.4), (59, 22, 37, 5.0), (60, 45, 58, 4.8), (62, 24, 46, 5.0)], shine=[(49, 19, 22), (58, 50, 53), (41, 44, 46)],
               puddles=[([(31, 36, 39)], [7.2], [], [], []),
                        ([(36, 41, 43), (37, 39, 45)], [7.0, 2.4], [], [], []),
                        ([(44, 25, 29), (45, 20, 32), (46, 23, 28)], [6.8, 1.8, 0.8], [(29, 45, 2)], [(25, 45, 1)], []),
                        ([(50, 47, 52), (51, 43, 57), (52, 41, 60), (53, 45, 55)], [6.8, 2.0, 1.0, 0.4], [(52, 51, 3), (55, 52, 2)], [(49, 51, 2), (58, 52, 1)], [(48, 55, 3)]),
                        ([(59, 5, 12), (60, 0, 18), (61, 0, 15)], [6.6, 1.4, 0.4], [(12, 60, 3), (5, 61, 2)], [(8, 60, 1)], [])],
               drops=[(46, 52), (49, 52)], turtle=(21, 58), K=BIG),
    False: dict(hy=32, vx=40, flare=(0.084, 0.051), ruts=((0.08, 0.26), (0.68, 0.86)), lush=4.7, main=3,
                sky=[(0, 1.75), (12, 2.0), (20, 2.75), (25, 4.0), (29, 5.4), (32, 6.6)], glow=(4, 31, 22, 1.6),
                cloud=([(67, 11, 9, 11, -0.2), (57, 17, 5, 6, 0.2), (62, 22, 9, 4, -0.4), (51, 22, 4, 3, 0)], 24, (51, 0.25, 4.6)),
                bow=(32, 43, 26, 23, 33, 0.8),
                trees=[(3, 5, 1.2, 3.6), (8, 3.4, 2.7, 3.0), (14, 5, 1.8, 3.4), (20, 5, 1.1, 3.6), (50, 4, 1.6, 2.8), (57, 6, 2.9, 2.6), (64, 5, 2.2, 2.4)],
                fence=(1.05, 0.40, (3, 4, 5.6, 8.2, 12.6, 20)),
                tufts=[(17, 48, 3, 4, 6), (10, 52, 4, 5, 6.4), (4, 55, 5, 6, 6), (0, 57, 6, 4, 6.6), (57, 51, 4, 5, 6), (62, 55, 5, 5, 5.6), (25, 42, 2, 4, 6.4), (52, 46, 3, 4, 6), (36, 48, 2, 7, 6), (38, 43, 2, 4, 6)],
                flowers=[('pink', 2, 49), ('pink2', 7, 47), ('pink2', 0, 54), ('gold2', 13, 45), ('gold', 57, 48), ('gold2', 53, 45), ('doty', 19, 42), ('dotp', 10, 43)],
                ripples=[(49, 19, 28, 2.8), (50, 33, 43, 5.0), (58, 45, 58, 4.6), (59, 40, 49, 2.6), (61, 24, 38, 5.0), (62, 45, 60, 4.8)], shine=[(51, 20, 23), (60, 50, 53)],
                puddles=[([(38, 36, 39)], [7.2], [], [], []),
                         ([(41, 41, 43), (42, 39, 45)], [7.0, 2.4], [], [], []),
                         ([(46, 26, 30), (47, 22, 33)], [6.8, 1.6], [(30, 47, 1)], [(26, 47, 1)], []),
                         ([(52, 47, 52), (53, 43, 57), (54, 41, 59), (55, 45, 54)], [6.8, 2.0, 1.0, 0.4], [(52, 53, 3), (54, 54, 2)], [(49, 53, 2), (57, 54, 1)], [(48, 57, 3)]),
                         ([(61, 4, 12), (62, 0, 17), (63, 0, 13)], [6.6, 1.4, 0.4], [(12, 62, 3), (5, 63, 2)], [(8, 62, 1)], [])],
                drops=[(46, 54), (49, 54)], turtle=(23, 60), K=SMALL),
}


_STILL = {}


def still(art):
    """What never moves: the sky, and the land as tones, so that a breath of wind can lift its greens."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P)
        cloud(T, *P['cloud'])
        im = np.zeros((N, N, 3))
        T.lay(im)
        rainbow(im, P)
        B = Tones()
        for part in (fields, trees, road, fence, grass, flowers):
            part(B, P)
        _STILL[art] = im, B
    return _STILL[art]


# the turtle at each pose: (columns from where it stands at frame 0, head, leg pose, facing left)
WAY = {1: (1, 'up', 1), 2: (2, 'up', 2), 3: (3, 'up', 3), 4: (4, 'up', 4), 5: (5, 'up', 1), 6: (6, 'up', 2), 7: (6, 'up', 0), 8: (6, 'out', 0), 9: (6, 'low', 0), 10: (6, 'low', 0),
       11: (6, 'low', 0), 12: (6, 'peep', 0), 13: (6, 'in', 0), 14: (6, 'in', 0), 15: (6, 'in', 0), 16: (6, 'in', 0), 17: (6, 'in', 0), 18: (6, 'in', 0), 19: (6, 'peep', 0), 20: (6, 'peep', 0),
       21: (6, 'up', 0), 22: (6, 'turn', 0), 23: (6, 'turn', 0, True), 24: (5, 'up', 1, True), 25: (4, 'up', 2, True), 26: (3, 'up', 3, True), 27: (2, 'up', 4, True), 28: (1, 'up', 1, True),
       29: (0, 'up', 2, True), 30: (0, 'turn', 0, True), 31: (0, 'turn', 0)}
DRIFT = {p: 1 for p in range(5, 17)}          # the clouds in the water slide a pixel; the second ring breaks them up and they settle back
LANDS = (12, 16)                                                # the poses at which the two late drops reach the water


def gust(p, x):
    """The one breath of wind, 0 .. 1 at column x: a soft swell that runs through the grass from left to right once a loop."""
    return np.cos(np.clip((x + 24 - 5.6 * (p - 2)) / 22, -1, 1) * math.pi / 2) ** 2


def drops(T, P, p):
    """Two late drops: each falls one pose, then its ring spreads as a far and a near arc, never closed at the sides."""
    water = rows_mask(P['puddles'][P['main']][0])
    for (x, y), at in zip(P['drops'], LANDS):
        age = p - at
        if age == -1:
            T.dot(x, y - 9, 'ok_mist', 8)
            T.dot(x, y - 8, 'ok_mist', 9)
        elif age == 0:
            T.dot(x, y, 'ok_mist', 9.6)
            T.dot(x + 1, y, 'ok_mist', 9.6)
        elif age in (1, 2, 3):
            half, up = {1: (1.6, 1), 2: (2.6, 1), 3: (3.6, 2)}[age]
            for side in (-1, 1):
                arc = (YY == y + side * up) & (np.abs(XX - x - 0.5 - 0.5 * side) <= half - (0.6 if side < 0 else 0)) & water
                pale = (T.name == T.index('ok_mist')) & (T.step > 6)
                T.put(arc & ~pale, 'ok_mist', {1: 9.4, 2: 8.2, 3: 5.6}[age])
                T.put(arc & pale, 'ok_sky', {1: 1.0, 2: 1.4, 3: 3.0}[age])   # over the mirrored cloud a ring is blue


def frame_at(p, art):
    P = PLAN[art]
    sky_, B = still(art)
    im = sky_.copy()
    B.lay(im, 0.9 * gust(p, XX), ('ok_prairie',))
    C = Tones()
    puddles(C, P, DRIFT.get(p, 0))
    drops(C, P, p)
    x, foot = P['turtle']
    go, head, walk, *flip = WAY.get(p, (0, 'up', 0))
    turtle(C, x + go, foot, head, walk, bool(flip), P['K'])
    C.lay(im)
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
    skies = {'after the storm': [(y, pk.shade('ok_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
