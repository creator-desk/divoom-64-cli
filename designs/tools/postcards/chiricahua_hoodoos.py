"""chiricahua-hoodoos: Chiricahua, a design of the Arizona series.

The picture. Late afternoon in the Chiricahua Mountains: rank behind rank of tall stone columns fill a valley. Each is
a pile of two to five rounded rhyolite blocks of unlike width, tilted and cracked across, pinkish tan and gold where
the low sun strikes from the left, mauve and violet in the shade, with crusts of yellow-green lichen. The nearest
stand large and overlapping on both sides; the middle rank is paler; the far ranks rise in clumps of unlike height out
of hazy trees and melt into a violet range under the series' deep blue sky. Pines and oaks grow at their feet. Across
the front climbs a sloping ledge, striped by the long shadows of columns beyond the panel.

Something alive. A troop of five coatis, three grown and two young, crosses the ledge in file: long low umber bodies,
dark masks, long brown snouts turned up a little, and thin tails ringed in buff and dark brown, held straight up, each
with its own lean and curl. The last one stops to nose in a crack, then hurries after the others. A hawk circles in
the open sky, a thin band of haze slides through the far ranks, and the warm light slides slowly along the columns.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the whole troop on the ledge, standing. Each coati walks
LAP columns in a loop, off the right edge and in again from the left, so the troop is back in its places as the loop
ends. The animals are fixed hand-drawn sprites moved by whole pixels, never turned; their feet stay planted from one
step to the next.

The face. The clock and the date sit on still blue sky. Above row 28 the near columns and the hawk keep to the side
columns (x 0-9 and 55-63), and nothing changes at x 10-54 above row 28. The art version raises the valley and brings a
great group of columns in on the right.

Its own ramps, beside the series': az_rhyolite (the stone), az_rhyolite_lichen (the stone under lichen) and
az_rhyolite_pine (the pines and oaks).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chiricahua-hoodoos'
FRAMES, SPEED = 48, 200
META = {"title": "Chiricahua", "category": "nature",
        "description": "Forests of stacked stone spires fill a valley in the Chiricahua Mountains in late golden "
                       "light, while a troop of coatis crosses a ledge, tails in the air. #arizona #coati #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' clear desert sky: deep blue overhead, periwinkle, a breath of rose, a warm pale horizon
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # the series' far mountains: violet in shade, hazy mauve, rose where the sun strikes
    'az_far': pk.make_ramp(['#33285E', '#4A3A7C', '#665298', '#866EAE', '#AA8CBE', '#D0ACC4', '#F0CCC4']),
    # Chiricahua's rhyolite: violet and mauve-brown in shade, pinkish tan, warm cream where the low sun strikes
    'az_rhyolite': pk.make_ramp(['#2C1E44', '#4A3456', '#6E4E64', '#986C6A', '#C4926E', '#E6BC86', '#FFE6B4']),
    # the same stone under crusts of yellow-green lichen
    'az_rhyolite_lichen': pk.make_ramp(['#2C2644', '#464250', '#646050', '#8C8850', '#B8B056', '#DCD272', '#F8F0A8']),
    # pines and oaks at the columns' feet: blue-green shade, deep green, olive gold where the sun rakes the crowns
    'az_rhyolite_pine': pk.make_ramp(['#0E1E38', '#14343E', '#1E4C42', '#366848', '#648A4A', '#A4AC58', '#E6D486']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    """Top to bottom: deep blue overhead and behind the clock and date, then warming quickly to the pale horizon."""
    if art:
        return [(0, ramp('az_sky', 0.8)), (7, ramp('az_sky', 1.8)), (12, ramp('az_sky', 3.2)),
                (16, ramp('az_sky', 5.4)), (20, ramp('az_sky', 7.4)), (25, ramp('az_sky', 8.4)),
                (63, ramp('az_sky', 8.6))]
    return [(0, ramp('az_sky', 1.0)), (10, ramp('az_sky', 1.5)), (19, ramp('az_sky', 2.1)), (25, ramp('az_sky', 2.8)),
            (27, ramp('az_sky', 4.6)), (30, ramp('az_sky', 6.8)), (33, ramp('az_sky', 8.0)), (63, ramp('az_sky', 8.6))]


# ---- noise and arrays

def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)
MATS = ['az_rhyolite', 'az_rhyolite_lichen', 'az_rhyolite_pine', 'az_far']
ROCK, LICHEN, PINE, FAR = range(4)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)
HAZE = '#A488C6'


class Picture:
    """The land as materials: each pixel a ramp, a step on it, how much the sliding light warms it, how much violet
    haze lies over it, and which rank of the valley it belongs to (0 the nearest). `on` marks the painted pixels."""

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step = np.zeros((N, N))
        self.sun = np.zeros((N, N))
        self.haze = np.zeros((N, N))
        self.rank = np.full((N, N), 9)
        self.on = np.zeros((N, N), bool)

    def put(self, x, y, mat, step, sun=0.0, haze=0.0, rank=0):
        if 0 <= x < N and 0 <= y < N:
            self.mat[y, x], self.step[y, x], self.sun[y, x] = mat, step, sun
            self.haze[y, x], self.rank[y, x], self.on[y, x] = haze, rank, True

    def render(self, sky, warm, mist):
        s = np.clip(self.step + self.sun * warm, 0, 9.9999)
        i = np.floor(s).astype(int)
        t = (s - i)[..., None]
        c = _TABLE[self.mat, i] * (1 - t) + _TABLE[self.mat, i + 1] * t
        c = c + (arr(HAZE) - c) * self.haze[..., None]
        c = c + (arr(MIST) - c) * mist[..., None]
        return np.where(self.on[..., None], c, sky)


MIST = '#DCB8D4'


# ---- the standing rocks

def column(P, x, foot, blocks, lean=0.0, haze=0.0, rank=0, seed=0, lichen=0.0, dim=0.0, clip=None):
    """One standing rock: blocks (rows, width, shift) piled from its foot at column x, row `foot`, up. Each is a
    rounded boulder of its own width with a tilted top and foot, so that the crack under it is a hair in the middle
    and a notch at the sides; the column leans `lean` columns a row. The low sun comes from the left: a gold edge, a
    broad tan face, a mauve side and a violet far edge, met at a wandering line."""
    def rnd(b, k):
        return pk.noise(b, seed, k) - 0.5

    def centre(y):
        return x + lean * (foot - y)

    def put(q, y, m, s, sun):
        if not clip or clip(q, y):
            P.put(q, y, m, max(0.4, s - dim), sun, haze, rank)

    joints, y1 = [], foot
    for h, w, dx in blocks:
        joints.append((y1 - h + 1, y1, w, dx))
        y1 -= h
    # the dark heart that shows in the cracks
    for (t0, b0, w0, d0), (t1, b1, w1, d1) in zip(joints, joints[1:]):
        w = min(w0, w1) - (1.0 if (t1, b1) == joints[-1][:2] else 2.4 if min(w0, w1) > 6 else 1.2)
        for y in range(b1 - 2, t0 + 3):
            cx = centre(y) + (d0 + d1) / 2
            for q in range(int(round(cx - w / 2)), int(round(cx + w / 2))):
                put(q, y, ROCK, 2.7 if q + 0.5 < cx - 0.1 * w else 1.0, 0.2)
    for b, (y0, y1, w, dx) in enumerate(joints):
        last = b == len(joints) - 1
        big = w >= 6
        tilt = (0.30 * rnd(b, 5) if not last else (0.34 if rnd(0, 5) > -0.2 else -0.2)) if big else 0.0
        under = 0.30 * rnd(b - 1, 5) if big else 0.0
        turn = 0.5 * rnd(b, 3)
        joint = rnd(b, 7) * 0.9                                # where an upright joint runs, if this block has one
        mid = (y0 + y1) / 2
        for q in range(int(centre(mid) + dx - w), int(centre(mid) + dx + w) + 1):
            for y in range(y0 - 2, y1 + 3):
                cx = centre(y) + dx
                u = (q + 0.5 - cx) / (w / 2)
                if big:
                    u *= 1.0 + 0.16 * (float(vn(y, b * 9, 2.6, seed)) - 0.5)
                if abs(u) >= 1:
                    continue
                edge = (1 - abs(u)) * w / 2                      # columns in from the block's side
                r = (2.3 if last else 1.8) if big else 1.0
                side = r - math.sqrt(max(0.0, r * r - max(0.0, r - edge) ** 2))
                top = y0 + tilt * (q + 0.5 - cx) + side
                bot = y1 + under * (q + 0.5 - cx) - (side * (0.5 if last else 0.8) if b else -3)
                if not top - 0.5 <= y < bot + (0.5 if not b else -0.5):
                    continue
                v = u + turn * 0.5
                if big:
                    v += 0.5 * (float(vn(q, y, 3.2, seed + b)) - 0.5)
                    s = 7.4 if v < -0.12 else 5.4 if v < 0.28 else 3.4 if v < 0.68 else 2.2
                    s += 1.0 * (float(vn(q * 0.8, y * 1.5, 2.4, seed + b + 9)) - 0.5)
                    if h_(joints[b]) > 6 and abs(u - joint) < 1.0 / w and y > y0 + h_(joints[b]) * 0.35:
                        s -= 1.7
                else:
                    s = 7.0 if v < -0.1 else 4.6 if v < 0.45 else 2.6
                if y - 0.5 < top and v < 0.5:
                    s += 1.2                                    # the top edge catches the sun
                if u - 2.0 / w < -1:
                    s = max(s, 8.8 if big else 7.8)
                elif u + 2.0 / w > 1 and w >= 3.5:
                    s = min(s, 1.8)
                if big and b and y + 1.6 > bot:
                    s -= 1.4                                    # the undercut foot of the block
                m = ROCK
                if lichen and v < 0.6 and float(vn(q, y * 1.2, 2.6, seed + 40)) > 1.0 - lichen:
                    m = LICHEN
                put(q, y, m, s, 1.0 if v < 0.28 else 0.35)


def h_(joint):
    return joint[1] - joint[0] + 1


def crown(P, cx, cy, rx, ry, haze=0.0, rank=0, seed=0, dim=0.0):
    """An oak's or a pine's round crown: a ragged dark mass, lit on its left shoulder."""
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        for x in range(int(cx - rx - 1), int(cx + rx + 2)):
            u, v = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            if u * u + v * v < 0.8 + 0.5 * float(vn(x, y, 1.7, seed)):
                s = 3.6 - 1.9 * u - 1.9 * v + 1.6 * (float(vn(x, y, 1.6, seed + 5)) - 0.5)
                P.put(x, y, PINE, min(7.0, max(0.6, s - dim)), 0.3, haze, rank)


PINES = [['..l..', '..m..', '.lm..', '.lmd.', '..md.', 'llmd.', '.lmmd', '.mmd.', 'lmmdd', '.mmdd'],
         ['.l..', '.md.', 'lm..', '.md.', 'lmmd', '.mdd', 'lmmd'],
         ['.l.', '.m.', 'lmd', '.md', 'mmd'],
         ['l.', 'md', 'md']]


def pine(P, x, foot, kind, haze=0.0, rank=0, dim=0.0):
    rows = PINES[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                P.put(x + i, foot - len(rows) + 1 + j, PINE, {'l': 6.0, 'm': 3.6, 'd': 1.8}[ch] - dim, 0.3, haze, rank)


def curve(pts, x):
    return float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))


def woods(P, pts, size, floor, haze, rank, seed, dim=0.0):
    """A belt of trees along the curve `pts`, its crowns overlapping and of unlike size, filled down to `floor`."""
    rnd = np.random.RandomState(seed)
    for x in range(N):
        for y in range(int(curve(pts, x)), floor + 1):
            P.put(x, y, PINE, 1.8 + 1.4 * (float(vn(x, y, 2.4, seed)) - 0.5) - dim, 0, haze, rank)
    for row in range(3):
        x = rnd.uniform(-2, 1)
        while x < N + 2:
            r = size * rnd.uniform(0.7, 1.25)
            crown(P, x, curve(pts, x) + row * size * 1.1 + rnd.uniform(-0.6, 0.6), r, r * 0.8, haze, rank,
                  seed + int(x) % 7, dim)
            x += r * rnd.uniform(1.4, 2.4)


def slim(P, x, foot, blocks, lean, haze, rank, seed, dim=0.0):
    """A far column, too slim for notches: a lit left side, a mauve right one, its cracks only a tone darker."""
    y1 = foot
    for b, (h, w, dx) in enumerate(blocks):
        for y in range(y1 - h + 1, y1 + 1):
            cx = x + dx + lean * (foot - y)
            top = b == len(blocks) - 1 and y == y1 - h + 1 and w >= 2.6
            lo, hi = int(round(cx - w / 2)), int(round(cx + w / 2)) - 1
            for q in range(lo, hi if top else hi + 1):
                u = (q - lo + 0.5) / max(1, hi - lo + 1)
                s = 8.2 if u < 0.4 else 5.0 if u < 0.7 else 2.6
                if y == y1 and b:
                    s = min(s, 3.4 if rank < 4 else 5.4) if u < 0.7 else 1.8
                P.put(q, y, ROCK, s - dim + 0.6 * (float(vn(q, y, 3.0, seed)) - 0.5), 0.3, haze, rank)
        y1 -= h


def rank_of(P, tops, foot, width, haze, rank, seed, dim=0.0):
    """A far rank of columns: clumps of two to five shoulder to shoulder, tops at unlike heights along the curve
    `tops`, with uneven gaps between the clumps, thinning into haze at their feet."""
    rnd = np.random.RandomState(seed)
    x, i = -1.0, 0
    while x < N + 1:
        crest = rnd.uniform(-3.5, 1.0)
        n = rnd.randint(2, 6)
        for q in range(int(x), int(x + n * sum(width) / 2) + 1):      # the rock the clump rises from
            for y in range(int(curve(tops, x) + crest + 7 + 3 * rnd.rand()), foot + 1):
                P.put(q, y, ROCK, 3.2 - dim, 0.1, haze, rank)
        for _ in range(n):
            w = rnd.uniform(*width)
            h = max(5.0, foot - curve(tops, x) - crest - rnd.uniform(0, 6.0))
            cut = np.sort(rnd.uniform(0.35, 0.85, rnd.randint(1, 4 if rank < 4 else 2)))
            hs = np.diff(np.concatenate([[0], cut, [1]])) * h
            blocks = [(max(2, int(round(hh))), max(1.6, w * rnd.uniform(0.72, 1.25)), rnd.uniform(-0.5, 0.5))
                      for hh in hs]
            slim(P, x + w / 2, foot, blocks, rnd.uniform(-0.05, 0.05), haze, rank, seed + i, dim)
            x += w * rnd.uniform(0.8, 1.0)
            i += 1
        x += rnd.uniform(0.8, 3.0)


# ---- the land of each version

def mountains(P, art):
    """The far violet range behind the valley."""
    far = FAR_CREST[art]
    for x in range(N):
        t = curve(far, x) + 1.2 * (float(vn(x, 1, 2.6, 4)) - 0.5)
        for y in range(int(round(t)), N):
            P.put(x, y, FAR, 4.0 + 2.2 * (float(vn(x + 0.8 * (y - t), y * 0.5, 2.8, 8)) - 0.5), 0, 0.30, 5)


FAR_CREST = {True: [(0, 17), (9, 14), (16, 16), (24, 18.5), (34, 17), (42, 19), (63, 16)],
             False: [(0, 30), (9, 28.5), (16, 30), (24, 31.5), (34, 30), (42, 31.5), (63, 29)]}


def land(P, art):
    """Back to front: the far range, two hazy ranks, the middle rank, the near columns, the trees at their feet and
    the ledge."""
    mountains(P, art)
    if art:
        rank_of(P, [(0, 21), (14, 19.5), (26, 22), (40, 20), (63, 20)], 33, (2.0, 3.2), 0.50, 4, 12)
        woods(P, [(0, 30), (20, 31), (34, 30), (63, 29)], 1.5, 34, 0.50, 4, 31)
        rank_of(P, [(0, 26), (14, 25), (26, 27.5), (40, 25), (63, 26)], 42, (3.0, 4.6), 0.30, 3, 27)
        woods(P, [(0, 39), (20, 40), (34, 39), (63, 38)], 2.0, 46, 0.28, 3, 33)
    else:
        rank_of(P, [(0, 33), (14, 31), (22, 34), (30, 32.5), (41, 35), (48, 32), (63, 33)], 41, (2.2, 3.6), 0.46, 4, 12)
        woods(P, [(0, 40), (20, 41), (34, 40), (63, 39)], 1.4, 43, 0.46, 4, 31)
        rank_of(P, [(0, 37), (20, 39), (28, 35), (34, 38), (42, 40), (63, 35)], 49, (2.8, 4.4), 0.28, 3, 27)
        woods(P, [(0, 46), (20, 47), (34, 46), (63, 45)], 1.8, 52, 0.26, 3, 33)
    ok = (lambda x, y: y >= 28 or x >= 55 or x <= 9)
    for c in MID[art]:
        column(P, *c[:4], haze=0.20, rank=2, seed=c[4], lichen=0.18, dim=0.2)
    woods(P, WOODS[art], 2.6, 60, 0.04, 1, 35, -0.6)
    for c in NEAR[art]:
        column(P, *c[:4], rank=0, seed=c[4], lichen=c[5], clip=None if art else ok)
    for x, y, r, seed in OAKS[art]:
        crown(P, x, y, r, r * 0.85, 0, 0, seed, -0.7)
    for x, foot, kind in TREES[art]:
        pine(P, x, foot, kind, dim=-1.0)
    ledge(P, art)


WOODS = {True: [(0, 45), (14, 45), (26, 46), (40, 45), (63, 42)],
         False: [(0, 49), (14, 49), (26, 50), (40, 49), (63, 46)]}
# (foot column, foot row, blocks from the foot up (rows, width, shift), lean, seed)
MID = {True: [
    (17.5, 50, [(12, 6, 0), (11, 5.4, .5), (5, 5, 0)], -0.04, 3),
    (23, 50, [(8, 6, 0), (10, 5, .4)], 0.04, 5),
    (35, 50, [(13, 7, 0), (4, 6, -.5), (10, 6, .3)], -0.02, 7),
], False: [
    (17.5, 54, [(11, 6, 0), (9, 5.4, .5), (4, 5, 0)], -0.04, 3),
    (23, 54, [(8, 6, 0), (8, 5, .4)], 0.04, 5),
    (38, 54, [(13, 6, 0), (5, 5, .4)], 0.05, 15),
    (33.5, 54, [(8, 7, 0), (7, 6, .4), (9, 6.6, -.5)], -0.04, 7),
]}
NEAR = {True: [
    (10.5, 57, [(9, 9, 0), (12, 8, .5), (8, 8.6, -.4)], 0.03, 22, .20),
    (2, 57, [(14, 12, 0), (6, 10, 0), (12, 11, .8), (7, 11, -.6)], -0.02, 21, .18),
    (47, 57, [(16, 9, 0), (12, 9, 0), (7, 8, 0), (9, 8.4, .3)], 0.0, 27, .16),
    (61.5, 57, [(16, 12, 0), (8, 10, .5), (13, 12, 0), (11, 11.4, -.5)], 0.0, 23, .18),
    (42, 57, [(14, 9, 0), (6, 8, -.5), (8, 9, .4), (5, 8.6, -.4)], -0.02, 25, .18),
    (53, 57, [(13, 12, 0), (11, 10.6, .3), (7, 12, -.4), (12, 11, .4), (9, 11.4, -.2)], 0.02, 24, .20),
], False: [
    (10.5, 59, [(8, 8, 0), (10, 7, .5), (7, 7.6, -.4)], 0.03, 22, .20),
    (2, 59, [(13, 12, 0), (5, 10, 0), (9, 11, .8), (6, 10.6, -.5)], -0.02, 21, .18),
    (49, 59, [(11, 9, 0), (5, 8, -.5), (8, 9, .4), (5, 8.6, -.2)], 0.0, 25, .18),
    (61.5, 59, [(13, 10, 0), (14, 9, .3), (6, 10, 0), (12, 8, .6), (8, 8.6, .3)], 0.0, 24, .18),
    (57.5, 59, [(11, 9, 0), (12, 7, 0), (5, 6, 0), (10, 6, .2)], -0.02, 26, .20),
]}
# the oaks and pines at the near columns' feet: (column, row, radius, seed) and (column, foot, kind)
OAKS = {True: [(7, 52, 3.4, 1), (14, 51, 2.8, 2), (0, 54, 3.0, 3), (39, 49, 3.2, 4), (47.5, 47, 2.6, 5),
               (57, 44, 3.0, 6), (63, 43, 2.4, 7), (44, 49, 2.2, 8), (52, 47, 2.2, 9)],
        False: [(7, 54, 3.2, 1), (14, 53, 2.8, 2), (0, 56, 2.8, 3), (43.5, 51, 2.8, 4), (54, 49, 2.8, 5),
                (63, 47, 2.4, 7), (48, 51, 2.2, 8)]}
TREES = {True: [(20, 52, 0), (27, 51, 1), (39, 47, 1)], False: [(20, 55, 0), (28, 54, 1), (41, 51, 1)]}


# ---- the ledge

LEDGE = {True: dict(back=[(0, 54.5), (14, 53.5), (30, 51), (46, 49), (63, 45.5)], deep=8.0),
         False: dict(back=[(0, 55.5), (14, 54.5), (30, 52.5), (46, 51), (63, 48)], deep=7.5)}


SHADE = [(9, 3.0), (33, 4.0)]


def feet_at(art, x):
    """The row of a coati's feet at column x: along the ledge, a little behind its broken front edge."""
    return int(round(curve(LEDGE[art]['back'], min(63, max(0, x))) + 4.6))


CRACK = 31                                        # its column
SCRUB = {True: [(59, 62, 3.6, 3), (64, 59, 3.4, 5)], False: [(60, 63, 3.4, 3), (64, 60, 3.0, 5)]}


def ledge(P, art):
    """The sloping ledge the troop crosses: a pale slab climbing to the right, its back edge ragged, cracked across,
    broken off in front into blocks that stand in mauve shade."""
    L = LEDGE[art]
    for x in range(N):
        b = curve(L['back'], x) + 1.6 * (float(vn(x, 2, 4.0, 61)) - 0.5)
        f = curve(L['back'], x) + L['deep'] + 3.0 * (float(vn(x, 7, 5.5, 62)) - 0.5)
        for y in range(int(round(b)), N):
            if y < f:
                s = 6.1 + 1.4 * (float(vn(x, y * 2.4, 6.0, 63)) - 0.5) + (1.6 if y > f - 1.2 else 0)
                for at, w in SHADE:                        # long violet shadows of columns beyond the panel
                    if abs(x - 1.1 * (y - b) - at) < w:
                        s -= 1.1
                P.put(x, y, ROCK, s, 0.2)
            else:
                d = y - f
                j = float(vn(x + 0.25 * d, 3 + int((y + 0.12 * x) / 5.5), 4.5, 65))
                crack = (y + int(0.2 * x)) % 7 == 5 and float(vn(x, y, 6.0, 66)) > 0.45
                s = 3.5 - 0.10 * d + 2.6 * (j - 0.5) - (1.5 if crack else 0)
                P.put(x, y, ROCK, max(0.5, s), 0.1)
    # the crack the last coati stops to nose in
    x, y = CRACK, feet_at(art, CRACK - 4)
    for dx, dy, s in ((0, 0, 1.0), (1, 0, 1.2), (1, 1, 0.8), (2, 2, 0.8), (2, 3, 1.4), (3, 4, 2.4)):
        P.put(x + dx, y + dy, ROCK, s, 0)
    # oak scrub in the corner
    for x, y, r, seed in SCRUB[art]:
        crown(P, x, y, r, r * 0.8, 0, 0, seed, 0.2)


# ---- the coatis

# Hand-drawn, facing right, never turned. b the umber coat, h its lighter back, s the paler shoulder, B the shaded
# haunch, d the near-black feet, K the mask, e the pale spot over the eye, m the long brown-grey snout, turned up a
# little, w its one pale pixel, N the nose.
ADULT = {
    'walk1': ['bhhh........', 'bbbhhhes...N', 'bbbbbssKmmmw', 'Bbbbbbsbmm..', 'BbbbbbbB....', 'dd...dd.....'],
    'walk2': ['bhhh........', 'bbbhhhes...N', 'bbbbbssKmmmw', 'Bbbbbbsbmm..', 'BbbbbbbB....', '..dd...dd...'],
    'nose': ['bhhh........', 'bbbhhh......', 'bbbbbsse....', 'BbbbbbsKm...', 'BbbbbbbBmmw.', 'dd...dd...N.'],
}
KIT = {
    'walk1': ['bhhe...N', 'bbbsKmmw', 'Bbbbbm..', 'dd.dd...'],
    'walk2': ['bhhe...N', 'bbbsKmmw', 'Bbbbbm..', '.dd.dd..'],
}
# tails held up, each its own way: pixels (columns, rows up from the rump), root first
TAILS = [
    [(0, 1), (-1, 2), (-1, 3), (-1, 4), (-1, 5), (-1, 6), (0, 7), (1, 7)],
    [(0, 1), (0, 2), (-1, 3), (-1, 4), (-2, 5), (-2, 6), (-2, 7), (-1, 8)],
    [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (1, 6), (1, 7), (0, 8)],
]
KIT_TAILS = [[(0, 1), (-1, 2), (-1, 3), (-1, 4), (-1, 5), (0, 6)], [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (1, 6)]]
FUR = {'h': '#9A7658', 'b': '#664836', 'B': '#443030', 'd': '#33222A', 'K': '#2A1C22', 's': '#8A6850', 'e': '#E0C8A4',
       'm': '#6C5044', 'w': '#F0DEC0', 'N': '#1E141E'}
BUFF, DARK = '#F0D29C', '#452A2A'
RINGS = (FUR['b'], BUFF, BUFF, DARK, DARK, BUFF, BUFF, DARK)          # two pixels each, with a dark tip
KIT_RINGS = (FUR['b'], BUFF, BUFF, DARK, DARK, DARK)

# (sprites, tail, left column at frame 0), from the leader back
TROOP = [(ADULT, TAILS[0], 51), (KIT, KIT_TAILS[0], 41), (ADULT, TAILS[1], 25), (KIT, KIT_TAILS[1], 15),
         (ADULT, TAILS[2], 0)]
LAP, STRIDE = 84, 3
REST = (0, 1, 15, 16)                             # poses in which the whole troop stands


def walked(p, late):
    """(pixels walked, the pose) of a coati at pose p. The last one (`late`) stops at a crack in the rock to nose in
    it, then hurries after the others in longer steps."""
    if not late:
        n = sum(1 for q in range(1, p + 1) if q not in REST)
        return n * STRIDE, 'walk2' if n % 2 else 'walk1'
    steps = [0 if q in REST or 9 <= q < 16 else 5 if 17 <= q else 3 for q in range(BEATS)]
    steps[0] = 0
    d = 0
    for q in range(1, p + 1):
        d = min(d + steps[q], walked(q, False)[0])
    if 9 <= p < 16:
        return d, 'nose'
    return d, 'walk2' if p % 2 and steps[p] else 'walk1'


def coatis(im, art, p):
    for who, tail, x0 in TROOP:
        d, pose = walked(p, x0 == 0)
        x = (x0 + d + 16) % LAP - 16
        rows = who[pose]
        top = feet_at(art, x + len(rows[0]) // 2) - len(rows) + 1

        def dot(q, y, c):
            if 0 <= q < N and 0 <= y < N:
                im[y, q] = arr(c)

        for i in range(1, len(rows[0]) - 2):                # its shadow on the stone, away from the sun
            q, y = x + i + 1, top + len(rows)
            if 0 <= q < N and y < N:
                im[y, q] += (arr(ramp('az_rhyolite', 2.2)) - im[y, q]) * 0.5
        for (dx, up), c in zip(tail, RINGS if who is ADULT else KIT_RINGS):
            dot(x + dx, top - up, c)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in FUR:
                    dot(x + i, top + j, FUR[ch])


# ---- a hawk, the haze and the light

# D the dark body and wings, T the fanned tail, l the light under the near wing. At each end of its circle it glides
# with both wings in a shallow V; going round it banks, the long near wing held level and the short far one raised.
HAWK = {'level': ['DD.....DD', '.DDD.DDD.', '..DDDDD..', '...lDD...', '...TT....'],
        'left': ['.......DD', '......DD.', 'DD..DDDD.', '.DDDDDD..', '...lDDD..', '.....TTT.']}
HAWK['right'] = [row[::-1] for row in HAWK['left']]
PLUME = {'D': '#22141C', 'T': '#4A2C28', 'l': '#C08A58'}
ORBIT = {True: (20.0, 6.6, 8.0, 2.0), False: (0.4, 12.0, 0.5, 4.0)}


def hawk(im, art, p):
    """A hawk circling on the warm air, once round a loop: fixed sprites, moved on whole pixels, and on the face
    whole within the side column."""
    cx, cy, rx, ry = ORBIT[art]
    a = 2 * math.pi * p / BEATS
    x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
    c = math.sin(a)
    rows = HAWK['level' if abs(c) < 0.5 else 'left' if c > 0 else 'right']
    y -= len(rows) // 2
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PLUME:
                im[y + j, x + i] = arr(PLUME[ch])


def drift(P, art, p):
    """A thin band of haze sliding through the far ranks, one length a loop; on the face it keeps below the text."""
    mid = (27.5 if art else 37.5) + 1.6 * np.sin(XX / 9.0)
    row = np.clip(1 - np.abs(YY - mid) / 4.0, 0, 1)
    wave = 0.5 + 0.5 * np.cos(2 * math.pi * (XX / 64.0 - p / BEATS))
    return np.where((P.rank >= 3) & (P.rank < 9) & (YY >= (0 if art else 32)), 0.55 * row * wave, 0)


def sunlight(p):
    """The low sun sliding along the columns: a wide warm band that passes each place once a loop."""
    return 1.4 * (0.5 + 0.5 * np.cos(2 * math.pi * ((XX + 0.5 * YY) / 110.0 - p / BEATS - 0.35))) - 0.8


_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        P = Picture()
        land(P, art)
        _STILL[art] = (sky, P)
    return _STILL[art]


def frame_at(p, art):
    sky, P = still(art)
    im = P.render(sky, sunlight(p), drift(P, art, p))
    hawk(im, art, p)
    coatis(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'hoodoos')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
