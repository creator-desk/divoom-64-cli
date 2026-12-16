"""mount-whitney-dawn: First Light on the Sierra, in the California series.

The picture. First light on the Sierra Nevada, seen from the Alabama Hills. Two kinds of rock face each other: above, the long
jagged crest of granite, rose and gold where it looks at the low sun on the left, violet-blue where it turns away, with the last
snow in its gullies; below, big round boulders in plum and brown, still in cool shadow but for a warm rim. Mount Whitney is the
broad slanting face, with two thin needles stepping down on its left. Sage and dry grass grow between the boulders.

Something alive. A black-tailed jackrabbit feeds on the open ground, 10 or 11 pixels high with its ears.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the crest in full rose. The light slips a
little way down the faces and reaches the tops of the boulders one after another; then the shade of a thin cloud crosses from the
left and eases everything back. The jackrabbit stops feeding, sits up, turns its ears, takes two hops and comes back.

The face. The same view from further back: the crest starts below row 28 and climbs only in the side columns. The clock and the
date sit on plain dawn sky in the series' day pair; nothing at x 10-54 above row 28 changes.

The sky, the crest, the snow, the stone and the sage have ramps of their own; Tones, poly and the small helpers are the opener's
(yosemite_falls_spring.py). This design's own:
- crest: summits as hand-laid faces on either side of one leaning ridge each, every pixel with its step in the shade and the
  steps that the sun adds, so that the light can move down them;
- STONES, boulders: weathered boulders as a few flat hand-laid planes each, with lips, pits, flakes and cracks, again as shade and sun;
- sage, grass; HARE and TALE, the jackrabbit's poses and what it does.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-whitney-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "First Light on the Sierra", "category": "nature",
        "description": "The jagged crest of the Sierra Nevada glows rose at dawn above the round brown boulders of the Alabama Hills, "
                       "as a jackrabbit feeds in the sage. #sierranevada #mountains #pixelart"}
# the series' day and sunset pair, dark on pale
TEXT = ('#2C1660', '#581E08')

pk.register_ramps({
    # the opener's dry grass
    'ca_sand': pk.make_ramp(['#4A3458', '#846070', '#B89078', '#DCBC84', '#F4DEA4', '#FFF6D4']),
    # the dawn sky opposite the sun, from its foot up: soft blue (0-4), lilac (5-6), rose (7-8), peach (9-10)
    'ca_whitney_sky': pk.make_ramp(['#7CA6DC', '#8AAAE0', '#9DADDF', '#B4B0DC', '#CDB2D4', '#E2BCCC']),
    # the crest's granite: blue-violet shade (0-3), mauve (4-5), rose (6), coral (7-8), peach gold (9), cream (10)
    'ca_whitney_crest': pk.make_ramp(['#2F3070', '#4A4A90', '#6E64AA', '#B0689E', '#EC768C', '#FFA07E', '#FFE0A6']),
    # old snow: blue shade (0-3), lilac (4-6), rose to cream in the light (7-10)
    'ca_whitney_snow': pk.make_ramp(['#6E80C4', '#8E9AD6', '#B4B0E0', '#E6B8D4', '#FFCFC4', '#FFF0D8']),
    # the boulders: plum shade (0-2), cool brown (3-5), rust (6-7), ochre in the light (8-9), cream for a thin rim (10)
    'ca_whitney_stone': pk.make_ramp(['#2C1E4A', '#50365A', '#784E52', '#A2633E', '#CB8B46', '#F6D28E']),
    # sage: blue-green shade (0-2), grey-green (3-5), silver green (6-8), first sun on it (9-10)
    'ca_whitney_sage': pk.make_ramp(['#22324E', '#3C5566', '#637F7C', '#92A890', '#C2CBA4', '#F2E4AC']),
})
FINE = ('ca_whitney_sky',)            # ramps laid in quarter steps; the others in half steps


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- the crest: hand-laid flat faces, lit on the left of one leaning ridge for each summit

def slabs(pts, lean, wide, seed):
    """Long leaning slabs inside one face, -1..1, with slanting breaks at unlike heights."""
    y = YY - min(r for _, r in pts)
    u = (XX - lean * y) / wide + 0.5 * (vn(XX, YY, 6.0, seed) - 0.5)
    c = np.floor(u)
    v = y + 0.9 * (u - c) * wide * np.where(_hash(c, 2, seed) > 0.5, 1, -1) + 30 * _hash(c, 1, seed)
    long = 4 + 6 * _hash(c, 3, seed)
    return 2 * _hash(c, np.floor(v / long), seed + 1) - 1


def crest(art):
    """The range as three arrays: its mask, its step in the blue shade before sunrise, and how many steps the sun adds."""
    P = PLAN[art]
    T, gain = Tones(), np.zeros((N, N))
    for i, m in enumerate(P['peaks']):
        sun = m['left'] + m['ridge']
        dark = m['ridge'] + m['right'][::-1]
        lean = m.get('lean', 0.15)
        for pts, step, up, grain, seed in ((sun, 2.4, m.get('up', 5.4), 0.9, 3 * i + 5), (dark, 1.2, m.get('dim', 0.9), 0.5, 3 * i + 6)):
            on = poly(pts)
            tex = slabs(pts, lean, m.get('slab', 2.6), seed)
            T.put(on, 'ca_whitney_crest', step + m.get('far', 0) + 0.5 * tex)
            gain[on] = (up + grain * tex)[on]
    for pts, wide in P['snow']:
        x = np.interp(YY, [r for _, r in pts], [x for x, _ in pts])
        w = np.interp(YY, [r for _, r in pts], wide)
        on = (YY >= pts[0][1]) & (YY <= pts[-1][1]) & (np.abs(XX - x) <= 0.5 * w) & (T.step >= 0)
        T.put(on, 'ca_whitney_snow', 3.6 - 1.4 * (XX > x + 0.2))
        gain[on] = 4.4
    return T, gain


def lay_hills(T, P):
    """Low dark foothills along the foot of the range, and the haze that lies in front of them."""
    for line, step in P['hills']:
        top = np.round(np.interp(XX, *zip(*line)) + 0.9 * (vn(XX, 0 * XX, 3.0, 17) - 0.5))
        d = YY - top
        T.put((d >= 0) & (YY < P['ground'] + 3), 'ca_whitney_crest', step + 0.16 * d + 0.7 * (vn(XX + d, YY, 4.0, 19) - 0.5))


# ---- the boulders: each a few flat planes laid by hand

# the planes a stone can turn: their step in the cool shade, and the steps the sun adds
PLANE = dict(top=(4.0, 4.0), sun=(3.2, 4.0), half=(2.8, 3.0), front=(2.4, 1.7), shade=(1.2, 0.7), foot=(0.7, 0.3))
# Far to near, as (column, row) in the art version. planes: (which way it looks, its corners); cracks: lines that run off the stone;
# lips: an overhanging edge; pits: shallow hollows (column, row, width) under a dark lip; flakes: a scaled-off patch, paler, with a dark lower edge; lichen: dark specks;
# when: how far the light has come when it reaches this stone.
STONES = [
    # a low far one, lopsided, higher on the left
    dict(planes=[('front', [(18.4, 41), (20, 38), (24, 37), (28, 39.4), (30.4, 42), (29.6, 44.6), (20, 45), (18.4, 43.6)]),
                 ('sun', [(18.4, 41), (20, 37.6), (22.4, 39), (22, 42), (23, 45), (20, 45), (18.4, 43.6)]), ('top', [(19.6, 38.6), (21.4, 36), (24.6, 36), (28.4, 39.4), (25, 39.8), (22, 39.4)]),
                 ('shade', [(28, 39.4), (30.4, 42), (29.6, 45), (25, 45), (26.6, 42)])],
         cracks=[], pits=[(24, 41, 2)], flakes=[], lichen=[(23, 37)], when=0.50),
    # at the left edge, a long one that slopes away to the right, cracked across
    dict(planes=[('front', [(-2, 35.6), (4, 34.2), (9, 36.6), (13, 40.6), (13, 43.6), (10, 46.2), (-2, 46.2)]), ('top', [(-2, 33), (2, 32.2), (6.4, 33.6), (10.6, 37.2), (6, 37.4), (2, 36), (-2, 36.2)]),
                 ('half', [(-2, 36.2), (2, 36), (6, 37.4), (5, 40.6), (6, 46.2), (-2, 46.2)]), ('shade', [(10, 37), (13.4, 40.6), (13.4, 43.6), (10, 46.2), (8, 46.2), (9.4, 41.6)]),
                 ('foot', [(-2, 44.6), (6, 44.2), (13, 43), (10, 46.6), (-2, 46.6)])],
         cracks=[[(4.6, 32.6), (3.6, 36.6), (0.6, 40.6), (-1, 43.6)]], pits=[(8, 39.6, 2)], flakes=[], lichen=[(8, 35.6), (3, 42.6)], when=0.34),
    # the great one: a tilted, nearly flat top jutting over its walls
    dict(planes=[('front', [(43, 38), (58, 39), (66, 42), (66, 60), (43, 60)]), ('half', [(40.4, 41), (44, 38), (49, 39), (48, 44), (49.6, 50), (48, 60), (42, 60), (40.4, 50)]),
                 ('front', [(49, 39), (56, 40.4), (55, 45), (57, 51), (56, 60), (48, 60), (49.6, 50), (48, 44)]),
                 ('shade', [(61, 41), (66, 43), (66, 60), (60, 60), (62, 51), (60, 46)]), ('shade', [(43, 53), (50, 51), (58, 49.4), (66, 48), (66, 60), (43, 60)]),
                 ('top', [(39.4, 40), (40.4, 36.6), (43.6, 33.6), (48, 32.4), (53, 33.4), (59, 36.4), (64, 40), (66, 42.6), (61, 42), (56, 40.4), (49, 39), (44, 38.4), (41, 41)])],
         cracks=[[(55, 34), (53.4, 38), (54.4, 41), (52, 45), (50.6, 49), (47, 54)]], pits=[(57, 44, 2)], lips=[[(40, 44), (43, 42.6), (47, 40.4), (49, 40.2)], [(48, 48), (51, 46.6)]],
         flakes=[], lichen=[(57, 38), (58, 38), (43, 37), (47, 50), (59, 45), (54, 48)], when=0.04),
    # a small one perched on the low end of its top
    dict(planes=[('half', [(57.6, 33), (60, 31), (64, 32), (65.4, 35), (64.4, 38.6), (60, 38), (57.4, 36)]), ('top', [(57.8, 33.4), (59.4, 30.6), (62.4, 30), (64.4, 31.8), (61, 33.4)]),
                 ('shade', [(63, 32.4), (65, 32.4), (66, 35), (65, 39), (60.6, 38.4), (62.4, 36)])],
         cracks=[], pits=[], flakes=[], lichen=[(60, 35)], when=0.0),
    # a narrow, squarer block leaning back against it
    dict(planes=[('sun', [(29.6, 48), (31, 46), (38, 48), (38.6, 53), (41, 61), (32.6, 61), (32, 56), (30.4, 52)]), ('front', [(37.6, 47.6), (42.4, 45), (44.4, 50), (46.4, 57), (46, 61), (41, 61), (39, 54)]),
                 ('top', [(29.4, 47.6), (30, 44.4), (32, 43.4), (41, 42.4), (43, 43.6), (42.4, 46.4), (38, 48.6), (33, 47.4)]),
                 ('foot', [(32.4, 59.4), (40, 59.6), (46.4, 58), (46.4, 62), (32.4, 62)])],
         cracks=[], pits=[], flakes=[[(30, 49), (33, 50.4), (34.6, 53), (33.4, 55), (31, 53)]], lichen=[(36, 45), (38, 57), (42, 52)], when=0.24),
    # in front, a low one split right through, its halves slipped apart
    dict(planes=[('front', [(45, 60), (48, 56.4), (53, 55), (56, 56), (54, 66), (44.6, 66)]), ('sun', [(44.6, 61.6), (46.6, 57.6), (50, 58), (49, 62), (50, 66), (44.6, 66)]),
                 ('top', [(45.6, 59), (48, 55.6), (52, 53.6), (56.4, 54.4), (55.8, 56.6), (51, 58.2)])], cracks=[], pits=[(52, 60, 2)], flakes=[], lichen=[(53, 55), (47, 63)], when=0.46),
    dict(planes=[('foot', [(55.6, 57), (57.4, 52), (60, 55), (58, 66), (54, 66)]), ('half', [(57.8, 53), (66, 53), (66, 66), (56, 66), (57, 59)]), ('top', [(57.4, 53.4), (59, 50.4), (62.6, 48.8), (66, 49.4), (66, 53), (61.6, 54.4)]),
                 ('shade', [(63, 56), (66, 54), (66, 66), (61, 66)])], cracks=[], pits=[], flakes=[], lichen=[(63, 51), (59, 61)], when=0.32),
    # a low wedge at the foot of the block
    dict(planes=[('front', [(38, 61), (41, 58.6), (45, 59), (48, 61.6), (49, 66), (37, 66)]), ('top', [(38, 61.4), (40.4, 58), (43, 57.4), (46, 59), (43, 60.8), (40, 61.8)]),
                 ('sun', [(37.6, 61.4), (40, 61.4), (41.4, 66), (37, 66)])], cracks=[], pits=[], flakes=[], lichen=[(44, 59)], when=0.50),
]


def boulders(art):
    """Which stone each pixel shows (-1: none), its step in the cool shade, the steps the sun adds, and its height on the stone (0 top ..
    1 foot)."""
    sx, sy = PLAN[art]['fit']
    ids, tone, gain, down = np.full((N, N), -1), np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for i, S in enumerate(STONES):
        mine = np.zeros((N, N), bool)
        edge = 0 if i < 2 else 63                        # the face draws them smaller, toward the panel's nearer side
        place = lambda x, y: (edge + (x - edge) * sx, 63 - (63 - y) * sy)  # noqa: E731
        for kind, pts in S['planes']:
            on = poly([place(*q) for q in pts])
            mine |= on
            tone[on], gain[on] = PLANE[kind]
        ids[mine] = i
        coarse = vn(XX, YY * 1.5, 2.3, 60 + i)           # the rock's grain: a few small patches a step apart, never a gradient
        tone[mine] += (0.8 * (coarse > 0.80) - 0.8 * (coarse < 0.17))[mine]
        for pts in S['flakes']:
            on = mine & poly([place(*q) for q in pts])
            low = mine & np.roll(on, 1, 0) & ~on
            gain[on] += 0.9
            tone[low], gain[low] = tone[low] - 1.4, gain[low] * 0.35
        for x, y, w in S['pits']:
            x, y = (int(round(v)) for v in place(x, y))
            for c in range(w):
                if mine[min(63, y + 1), min(63, x + c)]:
                    tone[y, x + c], gain[y, x + c] = 0.8, 0.6
                    if c:
                        gain[y + 1, x + c] += 0.8
        for pts in S.get('lips', ()):                    # an overhanging lip: a dark run under it, the worn wall paler below
            pts = [place(*q) for q in pts]
            for x in range(int(round(pts[0][0])), int(round(pts[-1][0])) + 1):
                y = int(round(np.interp(x, *zip(*pts))))
                tone[y, x], gain[y, x] = 0.8, 0.8
                gain[y + 1, x] *= 0.75
        for pts in S['cracks']:
            pts = [place(*q) for q in pts]
            for y in range(int(round(pts[0][1])), min(N, int(round(pts[-1][1])) + 1)):
                x = int(round(np.interp(y, [q[1] for q in pts], [q[0] for q in pts])))
                if 0 <= x < N and mine[y, x]:
                    tone[y, x], gain[y, x] = 0.5, 0.3
        for x, y in S['lichen']:
            x, y = (int(round(v)) for v in place(x, y))
            if y < N and mine[y, x]:
                tone[y, x], gain[y, x] = tone[y, x] - 1.2, gain[y, x] * 0.5
        rim = mine & ~np.roll(mine, 1, 0) & (YY > 0) & (gain >= 4)
        gain[rim] += 1.4
        rows = np.where(mine.any(1))[0]
        down[mine] = ((YY - rows[0]) / max(1, rows[-1] - rows[0]))[mine]
    return ids, tone, gain, down


# ---- sage and grass

def sage(T, x, foot, wide, tall, seed, step=4.4):
    """One sagebrush: a low ragged mound of small tufts, dark at its foot, each tuft two or three pale strokes fanning up and out."""
    rnd = np.random.RandomState(seed)
    top = tall * np.sqrt(np.clip(1 - ((XX - x) / (wide + 0.4)) ** 2, 0, 1)) * (0.72 + 0.5 * vn(XX, 0 * XX, 1.7, seed))
    h = foot - YY
    T.put((h >= 0) & (h < np.round(top)), 'ca_whitney_sage', np.clip(step - 2.4 + 2.2 * h / max(1, tall) - 0.7 * (XX > x + 0.3 * wide), 0.6, 9))
    tufts = []
    for i in range(int(round(wide * tall / 3.6)) + 1):
        a = rnd.uniform(-0.9, 0.9)
        tufts.append((foot - 0.4 - rnd.uniform(0.2, 0.98) * tall * math.sqrt(1 - a * a), x + a * wide, rnd.uniform(0.9, 1.5)))
    for y, bx, r in sorted(tufts):                       # the nearer tufts lie over the ones behind
        u, v = XX - bx, YY - y
        s = step - 0.7 * u - 1.0 * v + 0.6 * (bx < x) - 0.6 * (bx > x + 0.3 * wide)
        T.put((u ** 2 + (0.85 * v) ** 2 <= r * r) & (YY <= foot), 'ca_whitney_sage', whole(np.clip(s, 1.5, 9)))


def grass(T, x, foot, wide, tall, seed, step=5.4):
    """A clump of dry grass: one blade to a column, unlike in height, the outer ones leaning out, pale tips over a dark root."""
    rnd = np.random.RandomState(seed)
    for c in range(-wide, wide + 1):
        u = c / wide
        h = max(1, int(round(tall * (1 - 0.6 * abs(u)) * rnd.uniform(0.6, 1.15))))
        for j in range(h):
            T.dot(x + c + round(0.8 * u * (j >= h - 1 and j > 1)), foot - j, 'ca_sand', step - 1.6 + 2.8 * j / tall - 0.9 * rnd.uniform())


# ---- the jackrabbit, facing left: k black ear tip and tail, e ear, a its amber inside with the light through it, b coat, l its
# pale back edge, d shade, w pale belly and eye ring, o eye, n nose, f near leg, q far leg

HARE = dict(
    feed=['..kk.k.....',
          '..ea.k.....',
          '..ea.e.....',
          '..eaee.....',
          '...eeblll..',
          '..bbbbbbbl.',
          '.bobbbbbbbl',
          'nbbbbbbdbbd',
          '.w.f..dbbdk',
          '...f.wfff..'],
    half=['...kk.k....',
          '...ea.k....',
          '...ea.e....',
          '...eaee....',
          '...eeb.....',
          '..bbbbll...',
          '.bobbbbbll.',
          'nbbbbbbbbbl',
          '..wbbbbbbdb',
          '...f..dbbdk',
          '...f.wffd..'],
    alert=['..kk.k...',
           '..ea.e...',
           '..eaee...',
           '..eae....',
           '..bbbb...',
           '.bobbb...',
           'nbbbbl...',
           '..wbbbl..',
           '..wbbbbl.',
           '..fqbbbbl',
           '..f.wffdk'],
    listen=['.kk...k..',
            '.eaa.ee..',
            '..eaee...',
            '...eee...',
            '..bbbb...',
            '.bobbb...',
            'nbbbbl...',
            '..wbbbl..',
            '..wbbbbl.',
            '..fqbbbbl',
            '..f.wffdk'],
    front=['..kk.k..',
           '..ea.e..',
           '..eaee..',
           '...ee...',
           '..bbbb..',
           '..obbb..',
           '..nbbl..',
           '..wbbbl.',
           '.wbbbbbl',
           '.fbbbbbb',
           '.f.wfffk'],
    crouch=['...kk.k....',
            '...eakk....',
            '...eaee....',
            '...eeb.lll.',
            '..bbbbbbbbl',
            '.bobbbbbbbb',
            'nbbbbbbdbbd',
            '..w.ff.dbdk',
            '....ff.wfff'],
    fly=['......ekk.....',
         '...eaeek......',
         '...eee.lll....',
         '..bbbbbbbbbl..',
         '.bobbbbbbbbbb.',
         'nbbbbbbbbdbbdk',
         '..wwbww..dbdd.',
         '.ff........ff.',
         'ff..........ff'],
    land=['.....ekk...',
          '...eaek....',
          '...eee.....',
          '..bbbblll..',
          '.bobbbbbbl.',
          'nbbbbbbbbbl',
          '..wbbbbbbdk',
          '...ffwffdd.',
          '..ff..fff..'],
)
INK = dict(k='#1E1630', e='#624850', a='#BC8468', b='#6A5050', l='#A88474', d='#483648', w='#D8C0AC', o='#140E20', n='#2A1E34', f='#59434A', q='#77605E')
# what it does: (from this pose on, its drawing, pixels from its place, rows up, turned to the right)
TALE = [(0, 'feed', 0, 0, 0), (4, 'half', 0, 0, 0), (5, 'alert', 0, 0, 0), (8, 'listen', 0, 0, 0), (10, 'alert', 0, 0, 0), (12, 'front', 1, 0, 0),
        (13, 'crouch', 0, 0, 1), (14, 'fly', 3, 1, 1), (15, 'land', 5, 0, 1), (16, 'fly', 8, 1, 1), (17, 'land', 10, 0, 1), (18, 'alert', 10, 0, 1),
        (21, 'front', 10, 0, 0), (22, 'crouch', 10, 0, 0), (23, 'fly', 6, 1, 0), (24, 'land', 5, 0, 0), (25, 'fly', 1, 1, 0), (26, 'land', 0, 0, 0),
        (27, 'half', 0, 0, 0), (28, 'feed', 0, 0, 0)]


def hare(im, P, p):
    _, name, dx, up, right = [q for q in TALE if q[0] <= p][-1]
    rows = HARE[name]
    x0, foot = P['hare'][0] + dx, P['hare'][1]
    if right:
        x0 += 11 - len(rows[0])
    for i in range(2, len(rows[0])):                     # its shadow on the grass, away from the light
        x = x0 + i + 1
        if 0 <= x < N and foot + 1 < N:
            im[foot + 1, x] = im[foot + 1, x] * (0.66, 0.64, 0.78)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if right else row):
            x, y = x0 + i, foot - up - len(rows) + 1 + j
            if ch in INK and 0 <= x < N and 0 <= y < N:
                im[y, x] = rgb(INK[ch])


# ---- the light

def light(p):
    """How far the light has come down (0 at the start .. 1), and how far the thin cloud's shade has crossed (0..1)."""
    return float(ease((p - 3) / 12)), float(ease((p - 19) / 11))


# ---- the plan, for the art version and the face. Every summit: its outline on the sunny left side from the foot up, its ridge from the top
# down (leaning its own way), and its outline on the far side from the top down, as (column, row).

PLAN = {
    True: dict(
        sky=[(0, 7.4), (6, 6.4), (14, 4.2), (22, 2.2), (30, 1.4)],
        peaks=[
            # the crest's own wall, which joins the summits: broken, never level
            dict(left=[(-2, 40), (-2, 22), (6, 21), (9, 18.6), (11, 19.4), (14, 17), (15.4, 17.6), (17.6, 15.4), (24, 15), (25.6, 12.6), (27, 13.4), (30, 12)], ridge=[(30, 12), (44, 13), (44, 40)],
                 right=[(44, 12), (46, 13.4), (47.6, 12.6), (49, 15), (51, 14.4), (53, 17), (56, 40)], lean=0.2, far=0.6, up=4.0, dim=2.6),
            # the far one on the right, and its long shoulder with a last crag
            dict(left=[(45, 40), (47, 20), (50, 17), (51, 14), (53, 12.6), (54.4, 10)], ridge=[(54.4, 10), (55.4, 15), (58, 22), (59, 40)],
                 right=[(54.4, 10), (56.4, 11.4), (57.4, 14.6), (60, 16), (62, 19), (65, 20), (65, 40)], lean=0.3, far=0.4, up=4.8),
            dict(left=[(58, 40), (59.4, 22), (60.6, 18.4), (62, 16.4)], ridge=[(62, 16.4), (63.4, 22), (64, 40)], right=[(62, 16.4), (63.4, 17.4), (66, 20), (66, 40)], lean=0.3, far=0.4, up=4.6),
            # the second needle, then the first: thin, sheer on the left, at unlike heights
            dict(left=[(9, 40), (10, 22), (11.4, 18), (12, 15.6), (13.4, 14.4)], ridge=[(13.4, 14.4), (14.4, 18), (14.6, 24), (17, 40)],
                 right=[(13.4, 14.4), (15, 16), (16, 19), (17.4, 21.4), (20, 40)], lean=0.1, slab=2.0),
            dict(left=[(16, 40), (17.4, 21), (18.6, 14), (19, 9.6), (20.4, 7.4)], ridge=[(20.4, 7.4), (21.6, 12), (22.4, 20), (26, 40)],
                 right=[(20.4, 7.4), (21.6, 8.4), (22.6, 12.4), (24, 14), (25, 17.4), (30, 40)], lean=0.1, slab=2.0),
            # Mount Whitney: one broad slanting face, sheer on its left, with a lesser crag on its shoulder
            dict(left=[(24, 40), (25.4, 21), (27, 15), (28.4, 12.4), (28.8, 8.4), (30.6, 7.4), (31.6, 4.6), (34, 3)], ridge=[(34, 3), (37.4, 8), (39, 16), (43, 24), (45, 40)],
                 right=[(34, 3), (37, 3.8), (39.4, 6.4), (42, 7), (44.4, 9.6), (47, 14), (51, 22), (54, 40)], lean=0.28, slab=3.0, up=5.8, dim=1.6),
            dict(left=[(41, 34), (41.4, 15), (42, 10), (43, 7.6)], ridge=[(43, 7.6), (44.6, 13), (47, 20), (49, 34)], right=[(43, 7.6), (45, 10), (48, 15.4), (51, 22), (54, 34)], lean=0.28, slab=2.4, up=4.6),
            # the near buttresses below them
            dict(left=[(26, 44), (29, 33), (32, 28), (35, 22)], ridge=[(35, 22), (37.6, 29), (39, 44)], right=[(35, 22), (38, 26), (42, 33), (47, 44)], lean=0.3, up=5.0),
            dict(left=[(44, 44), (48, 34), (50, 28.6), (53, 25)], ridge=[(53, 25), (55, 32), (57, 44)], right=[(53, 25), (57, 28.6), (61, 33), (66, 36), (66, 44)], lean=0.4, up=5.0),
            dict(left=[(12, 44), (15, 34), (19, 28), (20, 24)], ridge=[(20, 24), (22.4, 31), (25, 44)], right=[(20, 24), (24, 28), (28, 35), (32, 44)], lean=0.2, up=5.0),
            # the big near mountain at the left edge
            dict(left=[(-2, 44), (-2, 12), (0, 11), (1.4, 8.6), (3, 8)], ridge=[(3, 8), (5, 16), (5.4, 25), (10, 44)], right=[(3, 8), (5, 10), (6.4, 14), (9, 17.4), (10, 23), (14, 30), (19, 44)], lean=0.3, up=5.2),
        ],
        snow=[([(25.6, 19), (27, 23), (29, 27), (30, 30)], [1, 2.6, 2.2, 1]), ([(46.4, 17), (47.4, 22), (49, 27)], [1, 2.8, 1]),
              ([(15.4, 22), (16, 26), (17, 29)], [1, 2.4, 1]), ([(7.4, 25), (9, 29), (12, 33)], [1, 2.6, 1])],
        line=[(0, 21.6), (8, 26), (15, 24.6), (24, 29), (34, 30), (44, 26), (54, 27.4), (63, 23)], slip=7.0,
        hills=[([(0, 36), (9, 34.6), (18, 37), (30, 38), (42, 36), (52, 35), (64, 37)], 1.0)], ground=41,
        fit=(1.0, 1.0),
        far_sage=[(13, 43, 3, 2, 3, 3.6), (30, 44, 3, 2, 4, 3.6), (17, 46, 3, 2, 5, 4.0), (1, 51, 4, 4, 6, 4.4), (28, 50, 3, 3, 7, 4.2)],
        sage=[(33, 60, 5, 5, 11, 4.8), (2, 63, 6, 7, 12, 5.0), (53, 63, 4, 4, 14, 4.8)],
        grass=[(11, 63, 4, 5, 3), (29, 62, 4, 6, 8), (25, 46, 3, 3, 5)],
        hare=(7, 57)),
    False: dict(
        sky=[(0, 7.4), (10, 6.4), (20, 4.2), (28, 2.2), (36, 1.4)],
        peaks=[
            dict(left=[(-2, 50), (6, 40), (12, 36.6), (14, 37.4), (17, 35.6), (20, 36), (22, 34), (27, 34.4), (29, 32.6), (32, 32)], ridge=[(32, 32), (46, 33), (46, 50)],
                 right=[(46, 32.6), (48, 34), (49.6, 33), (51, 34.6), (54, 33.4), (56, 36), (58, 50)], lean=0.2, far=0.6, up=4.0, dim=2.6),
            dict(left=[(46, 50), (48, 37), (51, 34), (53, 31), (55, 30), (57.4, 25.6)], ridge=[(57.4, 25.6), (58.4, 31), (60, 37), (61, 50)],
                 right=[(57.4, 25.6), (59.4, 26.6), (60.6, 29.4), (65, 31), (65, 50)], lean=0.3, far=0.4, up=4.8),
            dict(left=[(13, 50), (14.4, 39), (15.4, 36), (16, 33.6), (17.4, 32.6)], ridge=[(17.4, 32.6), (18.4, 36), (18.6, 41), (20, 50)],
                 right=[(17.4, 32.6), (19, 34), (20, 37), (22, 39), (24, 50)], lean=0.1, slab=2.0),
            dict(left=[(19, 50), (21, 38.4), (22, 33), (22.4, 30.6), (24, 29.6)], ridge=[(24, 29.6), (25, 33), (25.6, 39), (28, 50)],
                 right=[(24, 29.6), (25.4, 31), (26.6, 33.6), (28.6, 36), (32, 50)], lean=0.1, slab=2.0),
            dict(left=[(27, 50), (28.6, 38), (30, 34.6), (31, 33.6), (31.4, 31), (33.6, 30), (34.4, 28.6), (36, 28)], ridge=[(36, 28), (38.6, 32), (39.6, 37), (43, 50)],
                 right=[(36, 28), (39, 28.6), (41, 30), (43, 30.4), (45, 32.4), (47, 35), (50, 38), (53, 50)], lean=0.28, up=5.8, dim=1.6),
            dict(left=[(42, 48), (42.4, 36), (43, 32), (44, 30.6)], ridge=[(44, 30.6), (45.4, 35), (47.4, 40), (49, 48)], right=[(44, 30.6), (46, 32.6), (48, 36), (51, 40), (54, 48)], lean=0.28, slab=2.4, up=4.6),
            dict(left=[(26, 50), (31, 43), (34, 39)], ridge=[(34, 39), (36, 44), (38, 50)], right=[(34, 39), (37.4, 41), (42, 45), (46, 50)], lean=0.3, up=5.0),
            dict(left=[(44, 50), (49, 43), (53, 39)], ridge=[(53, 39), (55, 44), (57, 50)], right=[(53, 39), (57, 42), (61, 44.4), (66, 46), (66, 50)], lean=0.4, up=5.0),
            dict(left=[(-2, 50), (-2, 31), (0, 27.6), (1, 25), (2.6, 22)], ridge=[(2.6, 22), (5.4, 29), (6, 35), (9, 50)], right=[(2.6, 22), (4.4, 24.6), (7, 26.6), (10, 29.4), (12, 33), (15, 37), (18, 43), (22, 50)], lean=0.3, up=5.2),
        ],
        snow=[([(28, 37), (29.4, 40), (31, 43)], [1, 2.4, 1]), ([(47, 35), (48, 38), (49.4, 41)], [1, 2.4, 1]), ([(8, 34), (10, 37), (12, 40)], [1, 2.4, 1])],
        line=[(0, 33.6), (8, 37), (15, 37), (24, 40), (34, 40.6), (44, 38), (54, 38.6), (63, 35)], slip=5.0,
        hills=[([(0, 45), (9, 43.6), (18, 45.4), (30, 46), (42, 44.6), (52, 44), (64, 45)], 1.0)], ground=48,
        fit=(0.88, 0.76),
        far_sage=[(14, 49, 3, 2, 3, 3.6), (31, 50, 2, 2, 4, 3.6), (19, 51, 2, 2, 5, 4.0), (1, 55, 3, 3, 6, 4.4)],
        sage=[(34, 63, 4, 4, 11, 4.8), (1, 63, 5, 5, 12, 5.0), (54, 63, 3, 3, 14, 4.8)],
        grass=[(10, 63, 4, 4, 3), (30, 63, 4, 5, 8), (24, 52, 2, 2, 5)],
        hare=(7, 61)),
}

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S = Tones()
    S.put(YY < N, 'ca_whitney_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    C, gain = crest(art)
    H = Tones()
    lay_hills(H, P)
    G = Tones()
    top = np.round(P['ground'] + 1.2 * (vn(XX, 0 * XX, 9, 3) - 0.5))
    d = YY - top
    G.put(d >= 0, 'ca_sand', np.clip(2.7 + 0.15 * d + 1.5 * (vn(XX * 0.45, YY, 1.7, 5) - 0.5), 2.2, 7))
    for a in P['far_sage']:
        sage(G, *a)
    F = Tones()
    for a in P['sage']:
        sage(F, *a)
    for a in P['grass']:
        grass(F, *a)
    _STILL[art] = S, C, gain, H, G, boulders(art), F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, C, gain, H, G, (ids, tone, sun, down), F = still(art)
    reach, veil = light(p)
    # the thin cloud's shade comes in from the left with an edge 26 px wide
    left = reach * (1 - ease((veil * 92 - XX) / 26 + 0))
    im = np.zeros((N, N, 3))
    S.lay(im)
    row = np.interp(XX, *zip(*P['line'])) + P['slip'] * left
    C.lay(im, gain * ease((row - YY) / 7 + 0.5))
    H.lay(im)
    G.lay(im, 1.6 * left)
    B = Tones()
    for i, R in enumerate(STONES):
        on = ids == i
        mine = np.clip((left - R['when']) / 0.42, 0, 1)
        edge = 0.10 + 0.62 * mine                          # how far down this boulder the light has come
        s = tone + sun * whole(ease((edge - down + 0.16 * (vn(XX, YY, 4.0, 60 + i) - 0.5)) / 0.30 + 0.5), 3)
        B.put(on, 'ca_whitney_stone', whole(np.clip(s, 0.3, 9.8)))
    B.lay(im)
    F.lay(im, 0.8 * left)
    hare(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dawn')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('ca_whitney_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(INK.values()))
    pk.finish(problems, code)
