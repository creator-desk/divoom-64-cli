"""okanagan-vineyard: Okanagan Vineyard, in the British Columbia series.

The picture. Golden hour in May on a slope above Okanagan Lake. Long rows of vines in new yellow-green leaf run down the hill from
near us, drawing together until they are soft ribbons at the brow, with bare pale earth and tufts of dry grass between them. The sun
is low on the right: it shines through the leaves on that side, leaves the other side blue-green and lays a violet scalloped shadow on
the earth. Below lies the lake, long, narrow and deep blue, winding away between dry hills of gold, rose-brown and sage with a few
dark pines, under a pink and apricot sky. One small white sail is out. No building and no post or wire is drawn.

Something alive. A family of California quail is crossing the open row: the cock, blue-grey with a black face edged in white and a
forward-curling plume, and four buff chicks with dark stripes strung out behind him. The hen keeps watch farther up the row.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the family in the middle of the row. The cock
looks round, then runs, and the chicks run after him under the vines on the left. The last chick stops half-way, alone, and then hurries
to catch up. For a moment the row is empty but for the hen. Then the family comes out from the vines on the right and stands where it began.
A breeze passes down the vines as one slow wave of light, and the glints on the lake slip and brighten.

The face. The same slope drawn lower: the clock and the date sit on plain evening sky, the hills, lake, vines and quail lie
below row 28 at x 10-54, and nothing there changes above that row.

How it is made. `Land` is a small landscape in metres: one ray at a time finds the earth, the leaves or a trunk, and a pixel takes what
most of its rays find. `leaves` sets single leaves along the near rows. `hill` lays gold and rose-brown on hand-placed spurs. `stand`
hides a bird behind any vine nearer than its feet.

The ramps bc_sky, bc_mount, bc_cedar and bc_wood and the helpers Tones, sky, vn, whole, colours and beat are the series' own, from
its opener (stanley_park_seawall.py); `Land` grew out of virginia_vineyard.py. The bc_okanagan_* ramps belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'okanagan-vineyard'
FRAMES, SPEED = 48, 200
META = {"title": "Okanagan Vineyard", "category": "nature",
        "description": "Vines in new leaf slope down to long blue Okanagan Lake at golden hour, dry hills across the water, "
                       "as a quail family hurries across the row. #okanagan #vineyard #pixelart"}
# the series' day and sunset pair: a deep spruce clock and an arbutus-red date, dark on pale
TEXT = ('#06332C', '#5E1020')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # evening sky: slate blue (0-1), periwinkle (2-3), lilac (4), pink (5-6), apricot (7-8), pale gold (9-10)
    'bc_sky': pk.make_ramp(['#5878B4', '#8EA4D2', '#C6B2DA', '#F2B6C6', '#FFC8A2', '#FFEABC']),
    # slate mountains: near blue (0-3), middle slate (4-5), far lilac (6-8), rose haze (9-10)
    'bc_mount': pk.make_ramp(['#20304E', '#3A5274', '#627E9E', '#96A6C2', '#CCBED0', '#F8D6CA']),
    # firs and pines: blue shade (0-2), deep green (3-5), lit needles (6-8), low sun on them (9-10)
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # weathered wood and bark: violet-brown (0-2), grey-brown (3-5), silver (6-8), bleached (9-10)
    'bc_wood': pk.make_ramp(['#221A32', '#48343E', '#7C5C54', '#AE8E78', '#DAC2A2', '#FAECD0']),
    # vines in new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), low sun shining through it (8-10)
    'bc_okanagan_leaf': pk.make_ramp(['#143A46', '#225C48', '#4C8638', '#98B234', '#DED250', '#FFEE9C']),
    # the dry earth between the rows: violet shade (0-3), rose-brown (4-5), warm sand (6-8), sunlit (9-10)
    'bc_okanagan_earth': pk.make_ramp(['#4A3E66', '#765878', '#A67874', '#D29E74', '#F0C684', '#FFE6AE']),
    # dry hills: violet-brown shade (0-2), rose-brown (3-4), sage (5), gold (6-8), sunlit (9-10)
    'bc_okanagan_hill': pk.make_ramp(['#4E4474', '#7C5A7C', '#A87A78', '#CE9C6C', '#EEC274', '#FFE4A0']),
    # sagebrush on them: violet-green shade (0-2), grey-green (3-6), sunlit (7-10)
    'bc_okanagan_sage': pk.make_ramp(['#3E4C6A', '#4E6A70', '#6E8A74', '#9CAC7A', '#D6D08C']),
    # the lake: deep blue (0-3), clear blue (4-6), sky blue (7-8), gold light (9-10)
    'bc_okanagan_lake': pk.make_ramp(['#123468', '#1A4E92', '#2C70B8', '#5C9AD2', '#B4BEDC', '#FFE2B0']),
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
            im[on] = colours(name, whole(s, 4 if name in ('bc_sky', 'bc_dusk') else 2))[on]


# ---- sky and far ridges

def sky(T, stops, warm, clouds=(), ramp='bc_sky'):
    """The evening: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.0 + 1.0 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.6), 4))


# ---- the hills across the water

def hill(T, line, foot, spurs, seed, tone=(3.0, 7.6), ramp='bc_okanagan_hill', haze=0.0):
    """One dry hill. line: its skyline (column, row); foot: its shoreline (column, row); spurs: crests that fall from the
    skyline to the shore as (top column, foot column), left to right. The sun stands on the right, so each spur is gold on its
    right and rose-brown on its left. haze: steps that the shade is lifted toward the light."""
    top = np.round(np.interp(XX, *zip(*line)) + 0.8 * (vn(XX, 0 * XX, 2.6, seed) - 0.5))
    low = np.round(np.interp(XX, *zip(*foot)))
    on = (YY >= top) & (YY <= low) & (XX >= line[0][0]) & (XX <= line[-1][0])
    t = np.clip((YY - top) / np.maximum(1, low - top), 0, 1)
    wob = 1.6 * (vn(XX, YY, 3.0, seed + 1) - 0.5)
    s = np.full((N, N), tone[0] + haze)
    edge = [(-30, -30)] + list(spurs) + [(96, 96)]
    for (a, b), (c, d) in zip(edge, edge[1:]):
        left, right = a + (b - a) * t ** 0.8 + wob, c + (d - c) * t ** 0.8 + wob
        u = (XX - left) / np.maximum(1.0, right - left)
        here = (XX >= left) & (XX < right)
        s = np.where(here, np.where(u < 0.34, tone[1], np.where(u < 0.58, 0.5 * sum(tone) + 0.6, tone[0] + haze)), s)
    s = s + 1.0 * (vn(XX + YY, YY, 2.4, seed + 2) - 0.5) + 0.8 * (YY == top)
    T.put(on, ramp, whole(np.clip(s, 0, 10), 2))
    sage = on & (t > 0.35) & (vn(XX + 0.6 * YY, 1.6 * YY, 4.6, seed + 4) + 0.35 * t > 0.80)
    T.put(sage, 'bc_okanagan_sage', whole(np.clip(s - 0.6, 0, 10), 2))
    return on


PINE = {'a': ['.k.', 'kk.', 'kkl', '.kl', 'kkl', '.k.'], 'b': ['.k.', '.kl', 'kkl', 'kl.'], 'c': ['.k', 'kl', 'kl'],
        'd': ['.k..', '.kk.', 'kkl.', 'kkkl', '.kkl', 'kkkl', '.kk.']}


def pines(T, spots):
    """A few dark ponderosas on the dry slopes, hand-drawn and unlike: (kind, left column, foot row)."""
    for kind, x, foot in spots:
        T.sprite(PINE[kind], x, foot, {'k': ('bc_cedar', 2.4), 'l': ('bc_cedar', 5.4)})


# ---- the vineyard, as a small landscape in metres

class Land:
    """A slope planted with rows: x to the right, y away from us, heights in metres over the slope. Each ray finds the ground, a
    vine's leaves, a trunk or a post; a pixel takes whichever most of its rays find."""
    SUB = 4

    def __init__(self, P):
        self.P = P
        self.render()

    def ground(self, x, y):
        z = 0 * x
        for hx, hy, rx, ry, h in self.P['hills']:
            z = z + h * np.exp(-((x - hx) / rx) ** 2 - ((y - hy) / ry) ** 2)
        return z

    def across(self, x, y):
        """Which row a place is nearest, and how far it lies from that row's middle (positive: the sunny side)."""
        P = self.P
        u = (x - P['first'] - P['bend'] * (y / 30.0) ** 2) / P['gap']
        n = np.round(u)
        return n, (u - n) * P['gap']

    def render(self):
        P, S = self.P, self.SUB
        n = N * S
        py, px = np.mgrid[0:n, 0:n].astype(float)
        sx, sy = (px + 0.5) / S, (py + 0.5) / S
        f = P['focal']
        dx, dz = (sx - P['centre']) / f, (P['horizon'] - sy) / f
        ez = P['eye']
        t = np.full((n, n), P['near'])
        kind = np.zeros((n, n), int)          # 0 beyond, 1 ground, 2 leaf, 3 trunk
        for _ in range(900):
            go = (kind == 0) & (t < P['end'] + 2)
            if not go.any():
                break
            x, y, z = dx * t, t, ez + dz * t
            h = z - self.ground(x, y)
            row, off = self.across(x, y)
            k = y / P['vine'] + 0.37 * row
            c = np.round(k)
            bush = np.abs(np.cos(math.pi * (k - c))) ** 0.8              # 1 at each vine's middle, 0 between two vines
            rag = vn(y * 2.6 + 7 * row, row, 1.0, 5)
            top = P['tall'] * (0.70 + 0.14 * bush + 0.34 * rag)
            under = P['tall'] * (0.58 - 0.08 * bush + 0.20 * (rag - 0.5))
            wide = P['wide'] * (0.55 + 0.45 * bush + 0.35 * (vn(y * 1.6, row, 1.0, 12) - 0.5))
            inside = y < P['end'] + 1.5 * np.sin(0.5 * x)
            lean = 0.10 * np.sin(5.2 * h + 2.3 * c + row) + 0.12 * (_hash(c, row, 9) - 0.5)        # each trunk twists its own way
            leaf = inside & (h > under) & (h < top) & (np.abs(off) < wide)
            trunk = inside & (h > 0) & (h <= under + 0.25) & (np.abs((k - c) * P['vine'] - lean) < 0.07 + 0.003 * y) \
                & (np.abs(off - 0.5 * lean) < 0.07 + 0.003 * y) & (y < 26)
            hit = np.where(inside & (h <= 0), 1, 0)
            hit = np.where(leaf, 2, np.where(trunk, 3, hit))
            kind = np.where(go, hit, kind)
            t = np.where(go & (kind == 0), t + 0.015 + 0.004 * t, t)
        x, y, z = dx * t, t, ez + dz * t
        row, off = self.across(x, y)
        h = z - self.ground(x, y)
        far = np.clip(y / P['end'], 0, 1)
        k = y / P['vine'] + 0.37 * row
        bush = np.cos(math.pi * (k - np.round(k)))
        leaf = np.where(off > 0.08, 6.9, 2.4) + 2.0 * np.clip((h / P['tall'] - 0.6) / 0.4, -0.6, 1)
        leaf = leaf + 1.2 * (bush - 0.75) * (1 - far) + 3.0 * (vn(y * 2.6 + 5 * row, h * 3.2 + row, 1.0, 21) - 0.5) * np.clip(1.15 - 1.5 * far, 0.15, 1)
        k = (y + 0.5) / P['vine'] + 0.37 * row
        long = P['shade'] * (0.74 + 0.34 * np.cos(math.pi * (k - np.round(k))) + 0.36 * (vn(y * 2.2, row, 1.0, 41) - 0.5))
        shade = (off < 0.1) & (off > -long)
        earth = np.where(shade, 2.4, 6.5) + 1.2 * (vn(x * 1.3, y * 0.9, 1.0, 31) - 0.5)
        weed = (np.abs(off) < 0.42 + 0.35 * (vn(y * 2.4, row, 1.0, 51) - 0.5))
        self_kind = np.where((kind == 1) & weed, 4, kind)                # 4: grass at the vines' feet
        grass = np.where(shade, 2.0, 5.6) + 1.4 * (vn(x * 3, y * 3, 1.0, 71) - 0.5)
        dry = (kind == 1) & (y > 8) & (vn(x * 2.2, y * 0.7, 1.0, 81) > 0.62)
        self_kind = np.where(dry & (self_kind == 1), 5, self_kind)       # 5: dry grass down the middle of an aisle
        straw = np.where(shade, 3.0, 6.4)
        tone = np.select([kind == 2, self_kind == 4, self_kind == 5, kind == 1], [leaf, grass, straw, earth], 1.0)

        def cells(a):
            return a.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, -1)
        K, V, D = cells(self_kind), cells(tone), cells(t)
        count = np.stack([(K == i).sum(-1) for i in range(6)], -1).astype(float)
        count[..., 3] *= 1.6
        self.kind = count.argmax(-1)
        mine = K == self.kind[..., None]
        self.tone = (V * mine).sum(-1) / np.maximum(1, mine.sum(-1))
        self.depth = np.where(self.kind == 0, 999, (D * mine).sum(-1) / np.maximum(1, mine.sum(-1)))

    def at(self, x, y, h):
        """Where a place in metres falls on the panel: column, row, and pixels to a metre."""
        P = self.P
        z = float(self.ground(np.array(float(x)), np.array(float(y)))) + h
        return P['centre'] + P['focal'] * x / y, P['horizon'] - P['focal'] * (z - P['eye']) / y, P['focal'] / y


TUFT = {'a': ['.s.s.', 'sssds', '.sdd.'], 'b': ['s.s.', 'ssds', '.dd.'], 'c': ['.s.', 'ssd']}


def tufts(T, L, spots):
    """Small fans of dry grass on the earth between the rows: (kind, left column, foot row)."""
    for kind, x, foot in spots:
        if L.kind[foot, x + 1] not in (2, 3):
            T.sprite(TUFT[kind], x, foot, {'s': ('bc_okanagan_sage', 7.0), 'd': ('bc_okanagan_sage', 4.6)})


def leaves(T, L, seed=3):
    """Single young leaves along the near rows, the farthest first: gold where the low sun shines through them, mid-green on
    the cool side, with a dark gap beside the larger ones."""
    P = L.P
    rnd = np.random.RandomState(seed)
    out = []
    for row in range(-3, 9):
        y = 1.9
        while y < 24:
            for _ in range(3):
                off, h, d = rnd.uniform(-0.6, 0.6), rnd.uniform(0.5, 1.1), rnd.uniform(-0.2, 0.2)
                yy = y + d
                out.append((yy, P['first'] + row * P['gap'] + off + P['bend'] * (yy / 30.0) ** 2, off, h * P['tall'], rnd.rand()))
            y += 0.26 + 0.012 * y
    for y, x, off, h, pick in sorted(out, reverse=True):
        px, py, size = L.at(x, y, h)
        ix, iy = int(round(px)), int(round(py))
        if not (0 <= ix < N and 0 <= iy < N) or L.depth[iy, ix] < y - 0.9:
            continue
        sun = off > -0.1
        if L.kind[iy, ix] != 2 and h < 0.86 * P['tall']:
            continue
        hi, mid, low = (9.4, 7.4, 4.4) if sun else (6.0, 4.2, 1.4)
        hi += 1.2 * (pick - 0.5)
        way = 1 if pick > 0.5 else -1
        if size > 6.5:
            for dx, dy, t in ((0, 0, hi), (way, 0, mid), (0, 1, mid), (way, 1, low), (way, -1, hi if pick > 0.75 else None)):
                if t is not None:
                    T.dot(ix + dx, iy + dy, 'bc_okanagan_leaf', t)
        elif size > 4.6:
            T.dot(ix, iy, 'bc_okanagan_leaf', hi)
            T.dot(ix + way, iy + 1, 'bc_okanagan_leaf', mid if pick > 0.3 else low)


# ---- the quail

# Hand-drawn, facing left, never turned. K black, C chestnut, g blue-grey, G darker wing, w cream, v pale scales, b bill, l leg
COCK = {
    'stand': ['.KK......',
              '...K.....',
              '..CCCw...',
              '.bKKwg...',
              '..wwgggg.',
              '..ggggGGG',
              '..gvgvGGGG',
              '...gvgG.G',
              '....www...',
              '....l.l...'],
    'look': ['.....KK..',
             '....K....',
             '..wCCC...',
             '..gwKKb..',
             '..gggwwg.',
             '..ggggGGG',
             '..gvgvGGGG',
             '...gvgG.G',
             '....www...',
             '....l.l...'],
    'run1': ['KK.......',
             '..K......',
             '.CCCw....',
             'bKKwg....',
             '.wwggggg.',
             '.ggggGGGGG',
             '.gvgvGGG.G',
             '..gvgvG...',
             '..l...l...'],
    'run2': ['KK.......',
             '..K......',
             '.CCCw....',
             'bKKwg....',
             '.wwggggg.',
             '.ggggGGGGG',
             '.gvgvGGG.G',
             '..gvgvG...',
             '....ll....'],
}
HEN = {                                                                  # farther up the row, so smaller
    'stand': ['k.....', '.k....', '.hh...', 'bKwh..', '.hhhH.', '.whHHH', '..whH.', '..l.l.'],
    'look': ['..k...', '.k....', '.hh...', '.wKb..', '.hhhH.', '.whHHH', '..whH.', '..l.l.'],
}
CHICK = {'stand': ['mk..', 'mkkc', '.mmm', '.l.l'], 'run1': ['mk..', 'mkkc', '.mmm', 'l..l'], 'run2': ['mk..', 'mkkc', '.mmm', '.ll.'],
         'peck': ['.kkc', 'mkmm', 'mmm.', '.l.l']}
INK = {'K': '#16162A', 'C': '#96482E', 'g': '#7690B4', 'G': '#48587E', 'w': '#FFF0D4', 'v': '#B8C2D2', 'b': '#4A4048', 'l': '#5A3C44',
       'h': '#A08A84', 'H': '#6E5C68', 'k': '#3E2430', 'm': '#FFDC9C', 'c': '#8E5638'}


def stand(im, L, rows, x, foot):
    """A bird on the earth, its first column at x and its feet on row `foot`. Vines nearer than its feet hide it, and once a third
    of it is hidden (or its head) nothing is drawn, so no scraps show between the leaves. Its shadow falls to the left."""
    P = L.P
    far = P['focal'] * P['eye'] / (foot - P['horizon'])
    free = ((L.kind != 2) & (L.kind != 3)) | (L.depth > far + 0.15)
    body = [(foot - len(rows) + 1 + j, x + i, ch) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in INK]
    seen = [(r, c, ch) for r, c, ch in body if 0 <= r < N and 0 <= c < N and free[r, c]]
    brow = foot - len(rows) + 1 + len(rows) // 2                         # no bird goes on without its head
    head = [sum(r < brow for r, _, _ in q) for q in (body, seen)]
    if len(seen) < 0.66 * len(body) or head[1] < 0.75 * head[0]:
        return False
    wide = len(rows[0])
    for i in range(-wide // 4, wide - 2):
        r, c = foot + 1, x + i
        if 0 <= r < N and 0 <= c < N and free[r, c]:
            im[r, c] = im[r, c] * (0.62, 0.58, 0.76)
    for r, c, ch in seen:
        im[r, c] = rgb(INK[ch])
    return True


# ---- the story

STRIDE = 4


def family(P, p):
    """Every bird at pose p, the farthest first: (rows, column, foot row)."""
    out = []
    hx, hy = P['hen']
    out.append((HEN['look' if 6 <= p <= 12 or 19 <= p <= 22 else 'stand'], hx, hy))
    for i, (x0, dy, go, back) in enumerate(P['family']):
        kin = COCK if i == 0 else CHICK
        late = i == len(P['family']) - 1                                 # the last chick stops half-way, then hurries after the others
        ran = p - go
        if late:
            ran = min(ran, 4) if p < 15 else 4 + 1.5 * (p - 14)
        if p < (23 if late else 18):
            d, moving = -int(STRIDE * max(0, ran)), p > go and not (late and go + 4 < p < 15)
        else:
            d, moving = STRIDE * max(0, back - p), p < back
        x = x0 + d
        pose = ('run1' if (p + i) % 2 else 'run2') if moving else 'stand'
        if i == 0 and not moving and p in (2, 3):
            pose = 'look'
        if i and not moving and (p + i) % 8 in (2, 3):
            pose = 'peck'
        if -9 < x < N:
            out.append((kin[pose], x, int(round(np.interp(x, *zip(*P['path'])))) + dy))
    return sorted(out, key=lambda b: b[2])


def stir(p):
    """The breeze at pose p, in ramp steps: one soft wave that passes down the rows once a loop."""
    d = (XX + 0.8 * (64 - YY) - (-28 + 5.6 * p)) / 20.0
    return 1.5 * np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)


def glints(P, p):
    """Level dashes of low sun on the lake: {(x, row): step of the lake's ramp}. Each slips a pixel out and back and brightens once a loop."""
    out = {}
    for n, (x, y, long) in enumerate(P['glints']):
        h = float(_hash(n, 3, 8))
        slip = int(round(1.2 * math.sin(2 * math.pi * (p / BEATS + h))))
        a = round(3 * (0.5 + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.29 * n)))) / 3
        for i in range(long):
            out[x + i + slip, y] = 6.4 + 3.0 * a
    return out


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 3.2), (4, 4.8), (8, 6.6), (13, 8.4)], warm=(56, 10, 22, 1.2), clouds=[(18, 4, 12, 1.6), (45, 2.4, 9, 1.2)],
        far=[(0, 11), (12, 9), (24, 10.4), (36, 8), (44, 10.5), (52, 9.4), (64, 11)],
        hills=[
            dict(line=[(0, 8), (8, 9), (16, 8), (26, 10.6), (34, 11.8), (42, 15), (48, 16.4)], foot=[(0, 18), (48, 16.4)],
                 spurs=[(4, -3), (17, 9), (27, 26), (36, 38)], seed=3, tone=(4.4, 7.2)),
            dict(line=[(42, 17.6), (47, 14), (53, 12), (60, 9), (64, 9)], foot=[(42, 17.6), (64, 18.6)],
                 spurs=[(49, 45), (60, 53)], seed=5, tone=(3.8, 7.4)),
            dict(line=[(0, 12.6), (6, 12), (13, 15), (19, 16.4), (25, 19.6), (32, 22.4)], foot=[(0, 23), (32, 22.4)],
                 spurs=[(6, 1), (19, 13)], seed=7, tone=(2.8, 7.0)),
            dict(line=[(34, 26.4), (38, 23.4), (43, 21.6), (49, 17.6), (54, 17), (60, 13.4), (64, 13)], foot=[(34, 26.4), (64, 31)],
                 spurs=[(43, 39), (50, 45), (61, 54)], seed=9, tone=(2.2, 7.4)),
        ],
        pines=[('c', 7, 17), ('b', 17, 20), ('a', 24, 22), ('b', 54, 22), ('d', 46, 25), ('a', 52, 26), ('c', 58, 21)],
        shore=16, lake=[(16, 7.6), (19, 5.4), (24, 3.8), (33, 2.4)],
        glints=[(38, 17, 5), (43, 18, 4), (36, 20, 4), (34, 22, 4), (27, 24, 5), (10, 25, 4), (20, 26, 5), (4, 27, 5), (30, 28, 3), (17, 29, 4)],
        sail=(11, 27),
        land=dict(eye=3.4, horizon=27, centre=24, focal=60, near=1.8, end=34, gap=4.5, first=-2.25, bend=0.0, tall=1.65, wide=0.42,
                  shade=1.0, vine=1.35, hills=[(22, 26, 14, 18, 2.0)]),
        family=[(13, 0, 4, 28), (23, 0, 5, 28), (28, 1, 5, 29), (33, -1, 6, 29), (38, 1, 6, 30)], path=[(0, 59), (64, 57)],
        tufts=[('a', 11, 51), ('b', 15, 45), ('c', 18, 40), ('c', 27, 38), ('b', 31, 52), ('a', 23, 63)], hen=(24, 46)),
    False: dict(
        sky=[(0, 1.6), (12, 2.4), (22, 3.8), (28, 6.0), (34, 7.8)], warm=(56, 31, 18, 1.0), clouds=[],
        far=[(0, 30), (12, 29), (24, 30.4), (36, 29), (44, 30.5), (52, 29.6), (64, 30)],
        hills=[
            dict(line=[(0, 26), (8, 28), (18, 29), (28, 31), (38, 33), (46, 34.4)], foot=[(0, 35), (46, 34.4)],
                 spurs=[(4, -3), (17, 9), (27, 26), (36, 38)], seed=3, tone=(4.4, 7.2)),
            dict(line=[(43, 35), (48, 32), (54, 29), (60, 26), (64, 25)], foot=[(43, 35), (64, 35.6)],
                 spurs=[(49, 45), (60, 53)], seed=5, tone=(3.8, 7.4)),
            dict(line=[(0, 30), (6, 30.6), (13, 33), (20, 35), (30, 38.4)], foot=[(0, 39), (30, 38.4)],
                 spurs=[(6, 1), (19, 13)], seed=7, tone=(2.8, 7.0)),
            dict(line=[(34, 42), (38, 39.4), (43, 37.6), (49, 34.6), (55, 32), (60, 28), (64, 27)], foot=[(34, 42), (64, 45)],
                 spurs=[(43, 39), (50, 45), (61, 54)], seed=9, tone=(2.2, 7.4)),
        ],
        pines=[('c', 7, 34), ('b', 18, 38), ('d', 48, 41), ('a', 52, 41), ('c', 58, 35)],
        shore=34, lake=[(34, 7.6), (36, 5.4), (41, 3.8), (47, 2.4)],
        glints=[(38, 35, 5), (34, 37, 4), (31, 39, 4), (24, 40, 5), (4, 41, 4), (30, 42, 5), (17, 43, 4)],
        sail=(11, 42),
        land=dict(eye=2.7, horizon=41, centre=24, focal=60, near=1.8, end=34, gap=4.7, first=-2.4, bend=0.0, tall=1.5, wide=0.4,
                  shade=1.0, vine=1.35, hills=[(22, 26, 14, 18, 1.4)]),
        family=[(14, 0, 4, 28), (24, 0, 5, 28), (29, 1, 5, 29), (33, -1, 6, 29), (38, 1, 6, 30)], path=[(0, 61), (64, 61)],
        tufts=[('c', 16, 51), ('b', 31, 56)], hen=(22, 51)),
}
# a white sail far out: W in the light, S in shade, h the hull
SAIL = ['.W.', 'SW.', 'SWW', 'hhh']
SAIL_INK = {'W': '#FFF4DC', 'S': '#D8C4D4', 'h': '#3A3A5C'}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['warm'], P['clouds'])
        top = np.round(np.interp(XX, *zip(*P['far'])) + vn(XX, 0 * XX, 2.4, 2) - 0.5)
        T.put((YY >= top) & (YY <= P['shore'] + 1), 'bc_mount', whole(8.0 + 0.6 * (YY - top > 3), 2))
        lake = YY >= P['shore']
        s = np.interp(YY, *zip(*P['lake'])) + 1.2 * (vn(XX * 0.16, YY, 1.15, 21) - 0.5)
        T.put(lake, 'bc_okanagan_lake', whole(s, 2))
        for h in P['hills']:
            on = hill(T, **h)
            foot = np.round(np.interp(XX, *zip(*h['foot'])))             # the hill's broken reflection, and a pale line of shore
            under = (YY > foot) & (YY <= foot + 2) & on.any(0)[None] & (T.name == T.index('bc_okanagan_lake'))
            T.put(under & (_hash(XX // 2, YY, h['seed']) > 0.25), 'bc_okanagan_lake', 1.6)
        pines(T, P['pines'])
        water = T.name == T.index('bc_okanagan_lake')
        L = Land(P['land'])
        V = Tones()
        V.put(L.kind == 1, 'bc_okanagan_earth', whole(L.tone, 2))
        V.put(L.kind == 4, 'bc_okanagan_leaf', whole(L.tone, 2))
        V.put(L.kind == 5, 'bc_okanagan_hill', whole(L.tone, 2))
        clump = np.round(2.2 * (vn(XX + 0.4 * YY, YY, 2.3, 91) - 0.5)) * 1.5 * np.clip((9 - L.depth) / 4, 0, 1)
        V.put(L.kind == 2, 'bc_okanagan_leaf', whole(L.tone + clump, 2))
        V.put(L.kind == 3, 'bc_wood', 1.0)
        tufts(V, L, P['tufts'])
        leaves(V, L)
        _STILL[art] = T, V, L, water & (V.name < 0)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T, V, L, water = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for (x, y), a in glints(P, p).items():
        if 0 <= x < N and water[y, x]:
            im[y, x] = colours('bc_okanagan_lake', np.array(a))
    sx, sy = P['sail']
    for j, row in enumerate(SAIL):
        for i, ch in enumerate(row):
            if ch in SAIL_INK:
                im[sy - 3 + j, sx + i] = rgb(SAIL_INK[ch])
    V.lay(im, stir(p), ('bc_okanagan_leaf',))
    for rows, x, foot in family(P, p):
        stand(im, L, rows, x, foot)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'vineyard')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('bc_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(INK.values()) | set(SAIL_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
