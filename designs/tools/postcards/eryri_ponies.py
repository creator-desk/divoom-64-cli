"""eryri-ponies: wild ponies with frosted manes cross a snowy ridge in Eryri in single file, a small lake far below them catching the low sun; United Kingdom, on a 64x64 LED panel.

The picture. We walk behind the file, just above the crest of a rocky ridge, and look along it and down past it. The ponies go away from us to the left, toward the sun: nearest a red bay with a black mane, then a grey, a foal of last
spring, a dark bay mare and a near black one in the lead. Thin snow lies on the crest, honey where the low sun grazes it, blue in the ponies' long shadows; heather stands out of it, and dark fins of slate break off below us. Beyond the
crest the ground falls away into a deep glaciated valley in blue shade, craggy walls on both sides with the sun on their left-hand faces, two layers of hills behind, and on its floor a small lake, a bright honey shape with a dark
headland and a dark shore.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The file walks on. At pose 7 the bay trots up two strides, at pose 9 she stops on a flat rock, lifts her head and shakes her mane; grains of frost
fly off it, glitter and fall. She trots three strides to catch up. Then a cloud's shadow crosses the valley from left to right, and the lake dims and lights again (poses 20-27). Two gusts run back along the file and lift tails and manes.
Frame 0: all of them walking, the lake bright.

How the loop closes. We go along with the ponies, so each keeps its place on the panel while the ridge goes by under it. The ground has a pattern that repeats after exactly the distance we go in a loop, so after 48 frames every slab, tuft
and patch of snow lies where the one before it lay. Every stride is 4 or 8 poses, both of which go into 32; what the bay gains and loses on the others comes to nothing (2 poses gained, 5 lost, 3 won back); the cloud and the frost are
gone before the end. Nobody turns round or leaves. The mountains are too far away to move.

Planted hooves. Everybody faces left, the way the view travels. Along the ridge everything runs to one point: a place of size z goes back at GO_PX * z * z columns a pose, and a hoof that is down goes back by just that much (`steps`).

Scale. A pony of the Carneddau is 10 to 11 hands, 1.02-1.12 m at the shoulder. The bay is 12 rows at the shoulder (11 px a metre) and 18 columns from nose to tail; the grey 10 rows, the foal 8, the mare 7, the lead 6. By their distance the four would be 9.3,
6, 6.2 and 5.1: the far ones are drawn up to a row larger and the foal two, so that they read as ponies. The lake lies about 500 m below.

The sun is low, to the left and beyond the ridge, out of the picture: each pony has a rim of honey and frost along its back and mane, and its shadow comes toward us down the slope.

The face. Clock and date stand on plain sky; the hills begin at row 28 and nothing above that changes. The lake lies between the grey and the bay, above their backs, in both versions.

Own here: the ramps uk_eryri_*, `crag` (a mountainside from ribs and gullies), `cloud`, `far_view`, `lake`, `Ridge` (a ridge in perspective whose ground repeats after a loop), `ringed` (noise that closes round a lap), `slope`, `rocks`,
`steps` and `legs` (a planted walk and trot), `blown`, `straggler`, `lay_pony`, `glitter`. Copied from the opener (cotswold_frost.py): uk_frost, uk_pony, TEXT, and the helpers from `beat` to `tidy`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'eryri-ponies'
FRAMES, SPEED = 48, 200
META = {"title": "Mountain Ponies", "category": "nature",
        "description": "Wild ponies with frosted manes cross a rocky, snowy ridge in Eryri in low sun, one of them stopping to shake the frost off, a small lake far below catching the light. "
                       "#eryri #wales #pixelart"}
# the series' dark text pair
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- the series' ramps used here, copied from the opener
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    'uk_pony': pk.make_ramp(['#1A121A', '#3A2428', '#643E30', '#926042', '#C49668', '#F0D2A4']),
    # ---- this design's own
    # winter blue overhead through a pale warm grey to honey low down
    'uk_eryri_sky': pk.make_ramp(['#3E5C90', '#6284B4', '#8FAED0', '#C2CACE', '#F2DCAA', '#FFEFC2']),
    # slate: blue-black in shade (0-3), grey-plum, warm where the sun is on it (6-8)
    'uk_eryri_slate': pk.make_ramp(['#141A30', '#2A3450', '#4A5472', '#80727A', '#C2966A', '#F4D294']),
    # heather and bracken under thin snow: aubergine to russet and tawny
    'uk_eryri_heather': pk.make_ramp(['#201C34', '#3E3048', '#664650', '#986452', '#CC9660', '#F2D092']),
    # a bay's red-brown coat
    'uk_eryri_bay': pk.make_ramp(['#1C101C', '#44201F', '#7C3C26', '#B46632', '#E6A65C', '#FFE0A4']),
    # a grey, and a near black one
    'uk_eryri_grey': pk.make_ramp(['#2A2E42', '#4C5268', '#787E90', '#A8A8AC', '#DCD0B8', '#FFF0CE']),
    'uk_eryri_black': pk.make_ramp(['#0C0C18', '#1C1C2E', '#34303E', '#5E5254', '#A88868', '#F0D09A']),
    # the lake: dark steel in shade (0-3), the low sun on it (7-10)
    'uk_eryri_lake': pk.make_ramp(['#28406C', '#44648E', '#7E94AC', '#D0B88A', '#FFD070', '#FFF0B0']),
})
FINE = ('uk_eryri_sky', 'uk_frost', 'uk_eryri_lake')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



SKY, SNOW, SLATE, HEATH, LAKE = 'uk_eryri_sky', 'uk_frost', 'uk_eryri_slate', 'uk_eryri_heather', 'uk_eryri_lake'
AIR = np.array(rgb('#8FAED0'), float)     # what distance turns everything toward


# ---- the mountains beyond the ridge, which stay still

def unspeckled(m):
    """A mask without its lone pixels and lone holes, its ragged edges kept."""
    n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
    return (m & (n >= 1)) | (~m & (n == 4))


def crag(T, sky, lines, seed, sunline, clean, rock=0.5, lit=7.2, shade=3.2, low=64, dark=None, grain=1.0):
    """A craggy mountainside. sky: its skyline as (column, row) points. lines: ribs ('r') and gullies ('g') by turns from left to right, each a line of (column, row) points from the skyline down.
    What lies left of a rib faces the sun on our left, what lies right of it looks away. Snow lies thin on both, slate and heather show through where it is steep."""
    top = np.round(curve(sky, XX) + 0.9 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5))
    on = (YY >= top) & (YY < low) & (XX >= sky[0][0] if sky[0][0] < sky[-1][0] else XX >= sky[-1][0]) & (XX <= max(sky[0][0], sky[-1][0]))
    wob = 1.7 * grain * (vn(XX / 3.0, YY / 1.7, 1.0, seed + 1) - 0.5)
    sun = np.zeros((N, N), bool)
    close = np.full((N, N), 9.0)
    for kind, pts in lines:
        at = curve([(r, c) for c, r in pts], YY) + wob
        right = XX + 0.5 >= at
        sun = np.where(right, kind == 'g', sun)
        if kind == 'r':
            close = np.minimum(close, np.abs(XX + 0.5 - at))
    first = curve([(r, c) for c, r in lines[0][1]], YY) + wob
    sun = np.where(XX + 0.5 < first, lines[0][0] == 'r', sun)
    sun &= YY < sunline + 5 * (vn(XX / 5.0, 0 * XX, 1.0, seed + 4) - 0.5)            # the low sun does not reach the valley's foot
    sun = clean(sun)
    n = vn((XX + np.where(sun, 0.7, -0.7) * YY) / 2.1, YY / 3.6, 1.0, seed + 2)
    m = vn(XX / 2.4, YY / 2.0, 1.0, seed + 3)
    down = np.clip((YY - top) / 16.0, 0, 1)
    s = np.where(sun, np.maximum(7.2, lit - 0.8 * down + 0.9 * (m - 0.5)), shade - 0.6 * down + 0.9 * (m - 0.5))
    T.put(on, SNOW, whole(s, 2))
    bare = on & clean(n > 1 - rock * (0.85 + 0.35 * (close < 1.6)))
    T.put(bare, SLATE, whole(np.where(sun, 5.6 - 0.8 * down, 2.4) + 1.6 * (m - 0.5), 2))
    if dark is not None:
        T.lift(on, -dark)
    return on, sun


def cloud(P, p):
    """A cloud's shadow over the valley: 0 none to 1 full, soft at its edges, crossing once a loop from left to right."""
    x = P['cloud'][0] + P['cloud'][1] * (p - 12)
    d = np.abs(XX + 0.55 * (YY - 28) - x) + 5 * (vn(XX / 7, YY / 5, 1.0, 91) - 0.5)
    return ease((P['cloud'][2] - d) / 13.0)


def far_view(P, p):
    """Sky, three layers of hills and the valley with its lake, as colours."""
    im = np.zeros((N, N, 3))
    T = Tones()
    T.put(YY < N, SKY, whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    T.lay(im)
    cl = cloud(P, p)
    for h in P['hills']:
        T = Tones()
        top = np.round(curve(h['sky'], XX) + 0.8 * (vn(XX / 1.8, 0 * XX, 1.0, h['seed']) - 0.5))
        on = YY >= top
        n = vn((XX - 0.8 * YY) / 2.6, YY / 2.2, 1.0, h['seed'] + 1)
        s = np.where(n > 0.58, h['lit'], h['shade']) - 0.05 * (YY - top)
        s = np.where((YY == top) & (vn(XX / 3, 0 * XX, 1.0, h['seed'] + 5) > 0.35), h['lit'], s)
        T.put(on, SNOW, whole(s - 0.8 * cl * (s > 5), 2))
        part = np.zeros((N, N, 3))
        T.lay(part)
        im[on] = (part * (1 - h['air']) + AIR * h['air'])[on]
    # the valley floor and the ground that falls away under us
    T = Tones()
    v = P['floor']
    n = vn(XX / 4.5, YY / 1.6, 1.0, 41)
    f = YY >= curve(v['sky'], XX)
    T.put(f, SNOW, whole(2.6 + 1.4 * (n - 0.5) - 0.05 * (YY - v['row']), 2))
    T.put(f & (vn((XX + 1.5 * YY) / 5.2, YY / 1.7, 1.0, v['seed']) > 0.55), SLATE, whole(2.3 + 1.0 * (n - 0.5), 2))
    for w in P['walls']:
        on, sun = crag(T, **w)
        T.lift(on & sun, -2.6 * cl)
        T.lift(on & ~sun, -0.5 * cl)
    lake(T, P, cl)
    part = np.zeros((N, N, 3))
    T.lay(part)
    on = T.step >= 0
    a = (P['air'] * np.clip(1 - (YY - v['row']) / 40, 0.5, 1))[..., None]
    a = np.where((T.name == T.index(SNOW)) & (T.step > 5.4), 0.15 * a[..., 0], a[..., 0])[..., None]      # the sunlit snow keeps its honey
    im[on] = (part * (1 - a) + AIR * 0.92 * a)[on]
    glow = T.isa(LAKE)
    im[glow] = part[glow]
    return im


def lake(T, P, cl):
    """The small lake: hand-laid rows, wide and thin as water far below lies, its shore wandering; the far edge dark with the mountain's reflection."""
    x0, y0, rows = P['lake']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + i < N:
                s = {'d': 2.0, 's': 4.6, 'o': 7.5, 'O': 8.6, 'W': 9.6, 'b': 1.2}[ch]
                c = cl[y0 + j, x0 + i]
                T.dot(x0 + i, y0 + j, LAKE if ch != 'b' else SLATE, s - c * max(0, s - 2.8) * 0.8)


# ---- the ridge we walk along, in perspective
# Along the ridge everything runs to one point. Of a place on it: `size` is its scale (1 at the panel's right edge), `far` = 1 / size its distance, `u` how far down the near slope it lies, in
# pixels at scale 1. We go forward GO of distance a pose, and the ground repeats after LAP, what we go in a loop.

GO_PX = 1.75                              # pixels a pose at scale 1


class Ridge:
    def __init__(self, vx, vy, right):
        self.vx, self.vy, self.c, self.h = vx, vy, 64 - vx, right - vy
        self.go = GO_PX / self.c
        self.lap = self.go * BEATS

    def size(self, x):
        return np.maximum((x - self.vx) / self.c, 0.05)

    def col(self, size):
        return self.vx + self.c * size

    def speed(self, size):
        return GO_PX * size ** 2

    def rise(self, q):
        """The crest's own height at q of the way round a lap, in pixels at scale 1."""
        a = 2 * np.pi * q
        return 1.3 * np.sin(a + 0.6) + 0.5 * np.sin(2 * a + 2.0)

    def lapped(self, far, p):
        return ((far + self.go * p) / self.lap) % 1.0

    def crest(self, x, p):
        z = self.size(x)
        return self.vy + z * (self.h - self.rise(self.lapped(1 / z, p)))


def ringed(q, u, across, tall, seed):
    """Noise that closes round a lap: `across` features round it, each `tall` pixels high."""
    fx, fy = q * across, np.asarray(u, float) / tall
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    h = lambda i, j: _hash(i % across, j, seed)
    a, b, c, d = h(x0, y0), h(x0 + 1, y0), h(x0, y0 + 1), h(x0 + 1, y0 + 1)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def slope(T, R, p):
    """The near side of the ridge: thin snow, honey where the sun grazes it below the crest, blue where it turns down, heather and stones showing through."""
    z = R.size(XX + 0.5)
    q = R.lapped(1 / z, p)
    u = (YY + 0.5 - R.vy) / z - R.h + R.rise(q)
    on = u >= 0
    n = ringed(q, u, 5, 7.0, 51)
    edge = 19 + 12 * (ringed(q, u, 4, 40.0, 52) - 0.5)          # where the ground turns down out of the sun
    s = np.where(u < 1.6, 8.5, np.where(u < edge, 7.6 + 0.6 * (n - 0.5) - 0.02 * u, np.where(u < edge + 2.0, 4.6, 2.6 + 0.8 * (n - 0.5) - 0.014 * u)))
    T.put(on, SNOW, whole(s, 2))
    return on, u, u < edge


# slabs of slate, each a few faces of (across, up) corners in pixels at scale 1: L faces the sun, D looks away, M between, S the snow lying on it
ROCKS = {
    # fins of slate leaning one way, as the cleavage does, in unlike sizes
    'fins': [('D', [(-1, -6), (4, 10), (7, 7), (9, -3), (6, -9)]), ('L', [(-3, -4), (3, 10), (4.6, 9), (1, -7)]), ('S', [(4, 10.4), (7.4, 7.4), (6, 7), (4, 8.6)]),
             ('D', [(-7, -3), (-3, 5), (-1, 3.4), (0, -5), (-4, -7)]), ('L', [(-9, -2), (-4, 5), (-2.6, 4.4), (-6, -6)]), ('S', [(-4, 5.2), (-1, 3.8), (-2, 3), (-3.6, 4.2)]),
             ('D', [(8, -4), (11, 4.4), (14, 2), (16, -2), (12, -6)]), ('L', [(7, -5), (10, 4.4), (11.6, 4), (10, -6)]), ('S', [(10.4, 4.8), (14, 2.4), (13, 2), (11, 3.4)])],
    'pair': [('D', [(0, -1), (3, 6.4), (7, 4), (9, -1)]), ('L', [(-2, -1), (2, 6.4), (3.8, 5.8), (1, -1)]), ('S', [(3, 6.8), (7.4, 4.4), (6, 4), (3.4, 5.4)]),
             ('D', [(-6, -1), (-3, 3.4), (-1, 2), (0, -1)]), ('L', [(-8, -1), (-4, 3.6), (-2.6, 3), (-5, -1)])],
    # the flat rock she stops on
    'slab': [('D', [(-9, -1), (-7, -4), (-1, -4.6), (4, -3.4), (9, -4), (11, -1)]), ('L', [(-11, -1), (-9, 1.4), (9, 1.6), (12, -0.6), (8, -2), (2, -1.4), (-4, -2.4)]), ('S', [(-6, 0.6), (-4, 1.8), (6, 1.6), (4, 0.8)])],
    # a low broken outcrop along the crest
    'crest': [('D', [(-2, -1), (0, 5), (3, 6), (6, 3), (10, 3.6), (13, -1)]), ('L', [(-7, -1), (-4, 3.4), (-1, 5), (1, 5.6), (1, 2), (-1, -1)]), ('L', [(5, 1), (6, 3.4), (8, 4), (8, 1)]), ('S', [(0, 5.4), (3, 7), (5, 4.6), (3, 4.8)])],
}


# heather where the wind has cleared the snow, in three sizes: s sprig, S its lit tip, q the dark of the plant, f frost on it
HEATHER = [['...S......f..', '.f.s.S.S.s...', '.sSsqs.sSsqS.', 'sqsqsqqsqsqss', '.qqsqqqqsqqq.'],
           ['..S...f..', '.fs.Ss.s.', 'sqsqqsqsS', '.qqsqqqq.'],
           ['S..f.', 'sqsqs', 'qqsqq']]
SPRIG = dict(s=(HEATH, 4.4), S=(HEATH, 7.0), q=(HEATH, 2.2), f=(SNOW, 8.6))


def rocks(T, R, P, p, behind):
    """The slabs standing on the ridge at pose p, farthest first; those behind the ponies' path, or those before it."""
    todo = []
    for kind, at, u, big, flip in P['rocks']:
        if (u < 0) != behind:
            continue
        base = at * R.lap - (R.go * p) % R.lap
        for lap in range(-1, 5):
            far = 1 + base + (lap) * R.lap
            if 0.6 < far < 4.2:
                todo.append((-far, u, kind, big, flip))
    for nf, u, kind, big, flip in sorted(todo):
        z = -1 / nf
        q = R.lapped(-nf, p)
        x, y = R.col(z), R.vy + z * (R.h - R.rise(q) + u)
        sunny = u < 14
        if kind == 'heath':
            T.sprite(HEATHER[0 if z * big > 0.9 else 1 if z * big > 0.6 else 2], round(x) - 4, round(y), {c: (n, v if sunny else 0.8 * v) for c, (n, v) in SPRIG.items()})
            continue
        for face, pts in ROCKS[kind]:
            on = poly([(x + z * big * a * (-1 if flip else 1), y - z * big * b) for a, b in pts])
            f = face if not flip else {'L': 'D', 'D': 'L'}.get(face, face)
            if f == 'S':
                T.put(on, SNOW, 8.4 if sunny else 5.6)
            else:
                T.put(on, SLATE, {'L': 3.8 if u < 0 else 5.6 if sunny else 4.6, 'D': 3.8 if kind == 'slab' else 1.8}[f] + whole(1.0 * (_hash(np.floor((XX - x) / 2.2), np.floor((YY - y + 0.5 * (XX - x)) / 2), 7) - 0.5), 2))


# ---- the ponies, hand-drawn, facing left, the way they and we go; the legs apart, from the belly to where each hoof stands
# r the rim of low sun and frost on back and rump, R the same on the mane; e ear, f forelock, H lit face, h face, k eye, z muzzle; m mane, M mane where the light comes through; B lit coat, b coat, d its shade; t tail, T its lit edge

BIG = {
    'walk': ['....e.e...........',
             '....eRRR..........',
             '...fRRmmR.........',
             '..HffmmmmR........',
             '..HkhbmmmmR.......',
             '.HHhhbbmMmmrrrrr..',
             '.HhhbbbbMmmBBBBBr.',
             'zhh.bbbbmMmbbbbBBT',
             'zz...bbbbmbbbbbbbt',
             '.....BbbbbbbbbbbbtT',
             '.....BbbbbbbbbbbdtT',
             '......bbbbbbbbbd.tT',
             '.......ddddddd..tT.'],
    'up': ['..e.e.............',
           '..eRRR............',
           '.fRRmmR...........',
           'HHffmmmR..........',
           'HkhbmmmmR.........',
           'Hhhbbmmmm.rrrrr...',
           'zh.bbbMmmmBBBBBr..',
           '...bbbbMmmbbbbBBT.',
           '....bbbbmbbbbbbbtT',
           '.....BbbbbbbbbbbbtT',
           '.....BbbbbbbbbbbdtT',
           '......bbbbbbbbbd.tT',
           '.......ddddddd..tT.'],
    'left': ['....mR............',
             '.e.mmR.R..........',
             '.eRmmmmR..........',
             '.HfmmmmmR.........',
             'HHkhmmmmR.........',
             'HhhhbmmmmR.rrrr...',
             'zhh.bbmmmMBBBBBr..',
             'z...bbbmmmbbbbBBT.',
             '....bbbbmbbbbbbbtT',
             '.....BbbbbbbbbbbbtT',
             '.....BbbbbbbbbbbdtT',
             '......bbbbbbbbbd.tT',
             '.......ddddddd..tT.'],
    'right': ['.......mR.........',
              '...e.emmR.R.......',
              '...eRmmmmmmR......',
              '..HfRmmmmmR.......',
              '.HHkhmmmmmmmR.....',
              '.HhhhbmmmmmR.rrr..',
              'zhhh.bbmmMmBBBBBr.',
              'zz..bbbbmmmbbbbBBT',
              '.....bbbbmbbbbbbbt',
              '.....BbbbbbbbbbbbtT',
              '.....BbbbbbbbbbbdtT',
              '......bbbbbbbbbd.tT',
              '.......ddddddd..tT.'],
}
MID = ['...e.e........',
       '...eRRR.......',
       '..HffmmR......',
       '..HkhmmmR.....',
       '.HHhbbmmmrrrr.',
       '.HhbbbbMmBBBBr',
       'zhh.bbbMmbbbBt',
       'zz..Bbbbmbbbbt',
       '....Bbbbbbbbdt',
       '.....dddddd.tt']
FOAL = ['...e......',
        '..HRR.....',
        '.HkhmR....',
        'HHhhmR....',
        'zz.hbRrrr.',
        '...bbBBBBr',
        '...bbbbbbt',
        '....bddb.t']
FIVE = ['..e.e....',
        '.fRRR....',
        'HfkmmRrr.',
        'HHhbmMBBr',
        'z.bbbMbbt',
        '..bdddd.t']
SIX = ['..eR....',
       '.HkmR...',
       'HHbmmrrr',
       'z.bbmbbt',
       '..bddd.t']


def blown(rows, gust):
    """The same pony with the wind in its hair: the lower half of the tail and two locks of the mane stand out a column further."""
    if not gust:
        return rows
    out = []
    for j, row in enumerate(rows):
        b = row.rstrip('.')
        if j > len(rows) // 2 and b[-1] in 'tT' and '.' in b[-4:]:
            i = b.rindex('.')
            row = b[:i] + '.' + b[i:]
        elif 2 <= j <= len(rows) // 2 and j % 2 and 'mR' in row and row[row.rindex('mR') + 2:][:1] == '.':
            i = row.rindex('mR')
            row = row[:i] + 'mm' + 'R' + row[i + 3:]
        out.append(row)
    return out


def windy(at, p):
    """Two gusts a loop run back along the file from its head."""
    return np.cos(2 * np.pi * (2 * p / BEATS - at / 90.0 - 0.35)) > 0.25


def coat(ramp, up=0.0, mane=(None, 1.2), rim=9.0, face=0.0):
    """The colours of one pony: its coat's ramp, `up` steps lighter or darker, its mane as (ramp, step)."""
    c = lambda s: (ramp, min(9.8, max(0.2, s)))
    r, m = mane[0] or ramp, mane[1]
    f = lambda s: (r, min(9.8, max(0.2, s)))
    return dict(r=(SNOW, rim), R=(SNOW, rim), e=c(3.4 + up), f=(SNOW, rim - 0.8), H=c(6.4 + up + face), h=c(4.4 + up + face), k=('uk_eryri_black', 0.0), z=c(2.0 + 0.6 * up), m=f(m), M=f(m + 1.8),
                B=c(6.0 + up), b=c(4.2 + up), d=c(2.4 + up), t=f(m + 0.6), T=f(m + 3.4), l=c(2.6 + 0.7 * up), L=(SLATE, 1.6), o=('uk_eryri_black', 0.8))


def steps(v, q, beats, trot=False):
    """The four hooves (near hind, near fore, far hind, far fore) at pose q of a walk of `beats` poses a stride: (columns from under the hip, rows lifted). Each hoof is down for three quarters
    of the stride and goes back with the ground, v columns a pose (we face left, so back is right); then it swings forward. A trot goes in crossed pairs, half the stride down."""
    down = beats // 2 if trot else beats * 3 // 4
    out = []
    for late in ((0, 0.5, 0.5, 0) if trot else (0, 0.25, 0.5, 0.75)):
        t = (q - late * beats) % beats
        half = v * (down - 1) / 2
        if t < down:
            out.append((-half + v * t, 0))
        else:
            k = (t - down + 1) / (beats - down + 1)
            out.append((half - 2 * half * k, 1))
    return out


def legs(T, x, foot, hips, long, feet, ink, near=2, far=1):
    """Four short legs from the belly (columns of the sprite: fore, hind) down `long` rows to their hooves; the far pair darker, drawn first."""
    for i, hip, w, ch in ((2, hips[1] - 1, far, 'L'), (3, hips[0] + 1, far, 'L'), (0, hips[1], near, 'l'), (1, hips[0], near, 'l')):
        off, up = feet[i]
        for j in range(long - up):
            u = (j + 1) / long
            hock = 0.5 if i in (0, 2) and 0 < j < long - 1 else 0.0
            c = hip + off * u + hock
            for e in range(w):
                T.dot(x + round(c) + e, foot - long + 1 + j, *ink['o' if j == long - 1 - up and long > 2 and i < 2 else ch])


# the walk of the straggler, the nearest pony: poses 7 and 8 she trots up, 9-13 she stands and shakes, 14-16 she trots after the others
def straggler(p):
    """(how many poses of ground she is ahead of her place in the file, gait, pose of it)."""
    p %= BEATS
    if p < 7:
        return 0, 'walk', p + 15
    if p < 9:
        return p - 6, 'trot', p - 7
    if p < 14:
        return 2 - (p - 8), 'stand', p - 9
    if p < 17:
        return p - 16, 'trot', p - 14
    return 0, 'walk', p - 17


SHAKE = ('up', 'left', 'right', 'left', 'up')


def lay_pony(T, R, rows, x, foot, ink, hips, long, feet, land, near=2, far=1, rest=None):
    """One pony with its long shadow, which starts at its hooves and lies down the slope toward us, away from the sun."""
    A = Tones()
    if long:
        legs(A, x, foot, hips, long, feet, ink, near, far)
    A.sprite(rows, x, foot - long, ink)
    on = A.step >= 0
    dark = np.zeros((N, N), bool)
    for y, c in zip(*np.nonzero(on)):
        h = foot - y
        for e in (0.0, 0.5):
            sx, sy = int(round(c + 0.4 * (h + e))), int(round(foot + 0.7 * (h + e)))
            if 0 <= sx < N and 0 <= sy < N:
                dark[sy, sx] = True
    dark = tidy(dark) & land & T.isa(SNOW, HEATH, SLATE)
    snow = dark & T.isa(SNOW)
    T.step[snow] = np.minimum(T.step[snow], 4.4)
    T.step[dark & ~snow] = np.minimum(T.step, 3.0)[dark & ~snow]
    for n in A.names:
        m = A.name == A.index(n)
        T.put(m, n, A.step)


BAY, BROWN, GREY, BLACK = 'uk_eryri_bay', 'uk_pony', 'uk_eryri_grey', 'uk_eryri_black'
HERD = [   # farthest first: sprite, coat, hips (fore, hind), leg rows, stride in poses, its place in the stride
    (SIX, coat(BLACK, 0.6, (BLACK, 0.8), 8.0, 1.0), (3, 6), 3, 8, 6, 1, 1),
    (FIVE, coat(BAY, -0.9, (BLACK, 1.4), 8.4), (3, 6), 3, 8, 3, 1, 1),
    (FOAL, coat(BROWN, 1.8, (BROWN, 3.0), 8.6), (4, 7), 4, 8, 5, 1, 1),
    (MID, dict(coat(GREY, 1.3, (GREY, 0.6), 9.6), l=(GREY, 4.4), z=(GREY, 1.0), d=(GREY, 3.4)), (5, 10), 4, 8, 3, 2, 1),
]


def herd(T, R, P, p, land):
    for (rows, ink, hips, long, beats, late, near, far), at in zip(HERD, P['file']):
        z = R.size(at)
        foot = int(round(R.vy + z * (R.h + 1.6)))                       # the ground's rise is under a pixel this far off
        rows = blown(rows, windy(at, p))
        lay_pony(T, R, rows, at - len(rows[-1]) // 2, foot, ink, hips, long, steps(R.speed(z), p + late, beats), land, near, far)
    at = P['last']
    ahead, gait, r = straggler(p)
    v = R.speed(R.size(at))
    x = int(round(at - ahead * v))
    rows = BIG['up' if p % BEATS in (8, 14) else 'walk']               # her head comes up a pose before she stops and goes down a pose after
    if gait == 'stand':
        rows, feet = BIG[SHAKE[r]], [(1, 0), (0, 0), (-1, 0), (-3, 0)]
    else:
        rows, feet = blown(rows, windy(at, p)), steps(v * (2 if gait == 'trot' else 1), r, 4, gait == 'trot')
    foot = int(round(R.crest(x, p) + 2.0 * R.size(x)))
    lay_pony(T, R, rows, x - 9, foot, coat(BAY, 0.0, (BLACK, 1.4)), (6, 13), 4, feet, land, 2, 1)


PLAN = {
    True: dict(
        sky=[(0, 2.0), (6, 3.2), (12, 5.4), (19, 8.0)],
        hills=[dict(sky=[(0, 13), (10, 15), (20, 14), (27, 16), (36, 14.5), (46, 16), (64, 13)], seed=11, lit=6.6, shade=4.6, air=0.55),
               dict(sky=[(14, 17), (22, 18.5), (29, 17), (33, 19.5), (38, 21), (43, 18.5), (48, 17), (54, 18)], seed=13, lit=6.8, shade=3.4, air=0.32)],
        floor=dict(sky=[(0, 24), (30, 25), (64, 24)], row=25, seed=43), air=0.2,
        walls=[dict(sky=[(-2, 8), (2, 5), (5, 7), (8, 6), (11, 10), (15, 12), (18, 16), (22, 19), (25, 23), (30, 26), (33, 28)], seed=21, sunline=25, clean=unspeckled, rock=0.52, lit=7.4, shade=2.8, low=36,
                    lines=[('r', [(2, 5), (4, 16), (2, 40)]), ('g', [(6, 7), (9, 18), (8, 40)]), ('r', [(8, 6), (14, 16), (17, 40)]), ('g', [(14, 12), (19, 22), (24, 40)]), ('r', [(16, 13), (24, 24), (32, 40)])]),
               dict(sky=[(66, 6), (62, 9), (59, 9), (56, 13), (53, 14), (51, 18), (48, 20), (46, 24), (43, 27), (41, 30)], seed=31, sunline=25, clean=unspeckled, rock=0.42, lit=7.6, shade=3.2, low=34,
                    lines=[('r', [(51, 18), (49, 24), (48, 40)]), ('g', [(55, 13), (54, 24), (56, 40)]), ('r', [(60, 9), (60, 20), (63, 40)])])],
        lake=(26, 27, ['........bbbbbb........',
                       '..bbbdddssdbbbbbb.....',
                       'bdsoOWWOsdbbddssdbb...',
                       '.bdsoOOWWWOosOWWOsdb..',
                       '...bbdsooOWWWWWOOosdb.',
                       '......bbbdssooOosddb..',
                       '..........bbbddddbb...']),
        cloud=(-42, 6.5, 21.0),
        ridge=Ridge(-31.5, 19, 61), last=52, file=[4, 12, 22, 33],
        rocks=[('crest', 0.44, -1, 1.0, False), ('crest', 0.90, -1, 0.8, False), ('fins', 0.70, 44, 2.2, False), ('slab', 0.589, 3, 1.0, False), ('heath', 0.32, 15, 0.7, False), ('pair', 0.10, 50, 1.9, False), ('heath', 0.95, 34, 1.5, False)]),
    False: dict(
        sky=[(0, 2.75), (8, 2.75), (24, 3.25), (32, 7.4)],
        hills=[dict(sky=[(0, 29.5), (10, 30), (20, 29.5), (27, 31), (36, 30), (46, 31), (64, 29)], seed=11, lit=6.6, shade=4.6, air=0.55),
               dict(sky=[(14, 31), (22, 32), (29, 31), (33, 33), (38, 34), (43, 32), (48, 31), (54, 31)], seed=13, lit=6.8, shade=3.4, air=0.32)],
        floor=dict(sky=[(0, 35), (30, 36), (64, 35)], row=36, seed=46), air=0.2,
        walls=[dict(sky=[(-2, 28.5), (2, 27), (5, 28), (8, 28), (11, 30), (15, 31), (18, 33), (22, 34), (25, 36), (30, 38), (33, 40)], seed=25, sunline=37, clean=tidy, rock=0.52, lit=7.4, shade=2.8, low=46,
                    lines=[('r', [(2, 27), (4, 36), (2, 50)]), ('g', [(6, 28), (9, 37), (8, 50)]), ('r', [(8, 28), (14, 36), (17, 50)]), ('g', [(14, 31), (19, 38), (24, 50)]), ('r', [(16, 31), (24, 38), (32, 50)])]),
               dict(sky=[(66, 24), (62, 26), (59, 27), (56, 29), (53, 30), (51, 33), (48, 35), (46, 38), (44, 40)], seed=35, sunline=37, clean=tidy, rock=0.42, lit=7.6, shade=3.2, low=44,
                    lines=[('r', [(51, 33), (49, 38), (48, 50)]), ('g', [(55, 29), (54, 38), (56, 50)]), ('r', [(60, 26), (60, 36), (63, 50)])])],
        lake=(31, 36, ['.....bbbddbbbbb.....',
                       '.bdsoOWOsdbbdssdb...',
                       'bdsoOWWWOosOWWOosdb.',
                       '..bbdsooOWWWWOOosdb.',
                       '......bbddssoosdbb..']),
        cloud=(-42, 6.5, 21.0),
        ridge=Ridge(-31.5, 31, 64), last=52, file=[4, 12, 22, 33],
        rocks=[('crest', 0.44, -1, 0.9, False), ('crest', 0.90, -1, 0.7, False), ('fins', 0.70, 38, 1.9, False), ('slab', 0.589, 3, 1.0, False), ('heath', 0.32, 15, 0.7, False), ('pair', 0.10, 46, 1.7, False), ('heath', 0.95, 30, 1.4, False)]),
}


# grains of frost: the pose they leave the mane, columns and rows from her middle and her hooves, their speed across and up
GRAINS = ((13, -6, 17, -1.3, 1.5), (13, -3, 18, -0.5, 2.0), (13, 1, 17, 0.9, 1.6), (13, 2, 16, 1.5, 1.2), (13, -5, 17, -1.7, 0.9), (13, 0, 18, 0.4, 2.2),
          (14, -4, 18, -0.9, 1.7), (14, 3, 15, 1.9, 0.9), (14, 1, 18, 1.1, 1.9), (15, -6, 16, -1.5, 1.1))


def glitter(im, P, p):
    """Frost shaken from the mane: a few grains that fly off to both sides, fall in the still air and thin out, catching the sun."""
    R = P['ridge']
    v = R.speed(R.size(P['last']))
    for t, dx, up, vx, vy in GRAINS:
        a = p - t
        if 0 <= a < 6:
            x0 = P['last'] - straggler(t)[0] * v
            x, y = int(round(x0 + dx + vx * a + v * a * 0.5)), int(round(R.crest(P['last'], t) - up - vy * a + 0.42 * a * a))
            if 0 <= x < N and 0 <= y < N:
                k = (0.95, 1.0, 0.9, 0.75, 0.55, 0.3)[a]
                im[y, x] = im[y, x] * (1 - k) + np.array(rgb('#FFF3D4'), float) * k


def frame_at(p, art):
    P = PLAN[art]
    R = P['ridge']
    im = far_view(P, p)
    T = Tones()
    rocks(T, R, P, p, True)
    ground, u, sunny = slope(T, R, p)
    rocks(T, R, P, p, False)
    herd(T, R, P, p, ground)
    T.lay(im)
    glitter(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ponies')


if __name__ == '__main__':
    skies = {'eryri morning': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
