"""fall-creek-falls: Fall Creek Falls, in the Tennessee series.

The picture. Late April in a deep round gorge on the Cumberland Plateau, seen from the pool. One thin white ribbon leaves
a notch in the wooded rim and falls clear of the rock for almost the whole height of the panel. Behind it the sandstone
curves round like a bowl: broad buff beds with broken, shaded ledges that climb toward both near sides, stained dark and
wet beside the water, then a deep mossy hollow under the overhang. The fall lands in a round teal pool in a bloom of
mist, with a short soft rainbow in the spray on its left. Two visitors, five pixels tall, stand on a boulder by the pool
for scale. Pink-purple rhododendron frames the rim and the near corner on the right.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
Frame 0 has the rainbow whole. The sun leaves the spray and the rainbow fades; a petal drops from the rim, rocks on the
air down the dark hollow and circles once on the pool; meanwhile the sun comes back and the rainbow grows from its foot
on the water up toward the fall, and holds. The ribbon slides and the mist drifts all the while.

How it is drawn. `Bowl` gives each pixel its height on the wall (H) and its way along it (A) from a curve of depth, so level
beds bend the way they do in a round gorge; `wall` colours by bed and then darkens the rock beside the water. `fall` is six
threads with fixed tones and their own starts, ends and softness, and long dashes that slide down them; the left edge never
changes, and the right one feathers. `mist` and `rainbow` are laid over that as soft cover.

The face. The same place: the cliff stands highest on the right, where the ribbon falls at x 56-61 almost the whole height
of the panel, and its wooded rim (RIM) steps down to the left in uneven drops, so plain hazy sky lies behind the text.
Nothing at x 10-54 above row 28 changes; the petal drops from the low rim on the left.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fall-creek-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Fall Creek Falls", "category": "nature",
        "description": "Fall Creek Falls drops in one long white ribbon into a round plunge pool, with rhododendrons on "
                       "the rim and a rainbow in the spray. #tennessee #waterfall #pixelart"}
# the series' day pair, dark on pale: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

# The series' ramps used here (from smokies_wildflowers.py) and the place's own (tn_falls_*), 11 steps, shadow to light.
pk.register_ramps({
    'tn_sky': pk.make_ramp(['#2C6480', '#5496A0', '#8CC0A8', '#BCDAA4', '#E2EAAE', '#FFF2C0']),
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    'tn_stone': pk.make_ramp(['#1A2242', '#2E3C66', '#486890', '#6E9E9C', '#ACBC88', '#F0E0AC']),
    'tn_rust': pk.make_ramp(['#3A1238', '#7A1E34', '#C03A28', '#EE6A30', '#FFA45C', '#FFDCA4']),
    'tn_water': pk.make_ramp(['#0C2C4C', '#12566C', '#2A8894', '#66B8B4', '#B0DECC', '#F8F6DC']),
    # sandstone: wet blue-violet shade (0-2), rust (3-4), buff (5-7), buff in soft haze (8-10)
    'tn_falls_rock': pk.make_ramp(['#1C2848', '#46405A', '#8A5A54', '#BE946A', '#DCCA96', '#F0F0C6']),
    # the hollow behind the fall: wet slate (0-3), mossy grey (4-6), hazy buff (7-10)
    'tn_falls_wet': pk.make_ramp(['#10203C', '#1C3A50', '#32585E', '#5C806C', '#98A87C', '#D6D29C']),
    # the fall and its mist: blue shade (0-3), pale aqua (4-6), soft white (7-10)
    'tn_falls_white': pk.make_ramp(['#2E6084', '#5E96B0', '#98C4CC', '#CCE4DA', '#EEF4E2', '#FFFCEA']),
    # rhododendron: plum shade (0-2), purple-pink (3-5), pink (6-7), pale lip of the flower (8-10)
    'tn_falls_rhodo': pk.make_ramp(['#4A1C62', '#86308E', '#C04CAA', '#E67EC0', '#F8B2D4', '#FFE2E6']),
})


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
            im[on] = colours(name, whole(s, 2))[on]


def boulder(T, cx, cy, rx, ry, seed=0, moss=0.5, step=3.0, foot=None, square=2.6, dim=0.0):
    """A rounded wet stone lit from the sun's side, with moss on its top. moss 0..1; foot: the waterline's row."""
    a = np.arctan2((YY - cy) / ry, (XX - cx) / rx)
    wob = 1 + 0.16 * (vn(3 + 2.2 * np.cos(a), 3 + 2.2 * np.sin(a), 1.0, seed) - 0.5) * 2
    d = (np.abs((XX - cx) / rx) ** square + np.abs((YY - cy) / ry) ** square) ** (1 / square) / wob
    on = d <= 1
    if foot is not None:
        on &= YY <= foot
    nx, ny = (XX - cx) / rx, (YY - cy) / ry
    nz = np.sqrt(np.clip(1.15 - nx ** 2 - ny ** 2, 0.05, 1))
    light = nx * SUN[0] + ny * SUN[1] + 0.35 * nz
    s = step + 2.6 * light + 0.9 * (vn(XX, YY * 1.4, 2.6, seed + 1) - 0.5)
    T.put(on, 'tn_stone', whole(np.clip(s, 0.4, 7.0)))
    top = on & (ny < -1 + 2 * moss + 0.55 * (vn(XX, 0 * YY, 2.6, seed + 2) - 0.5) - 0.25 * nx)
    m = 4.0 - dim + 2.8 * light + 1.5 * (vn(XX, YY, 1.9, seed + 3) - 0.5)
    if moss > 0:
        T.put(top, 'tn_moss', whole(np.clip(m, 1, 8)))
    return on

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.60, -0.80)                  # toward the sun: high on the left


# ---- the bowl

class Bowl:
    """The round rock bowl seen from its floor. Beds are level, so above the eye they climb toward the near sides, and
    the pool's shore drops toward them. H: height on the wall, in rows at the fall; A: the way along the wall."""

    def __init__(self, P):
        self.P = P
        x = XX - P['fall']
        u = np.where(x < 0, x / P['reach'][0], x / P['reach'][1])
        self.z = 1 - P['near'] * (1 - np.sqrt(np.clip(1 - u * u, 0.02, 1)))
        self.H = (P['eye'] - YY) * self.z
        self.A = P['fall'] + np.arcsin(np.clip(u, -0.98, 0.98)) * np.where(x < 0, P['reach'][0], P['reach'][1])
        self.u = u


def wall(T, B):
    """Sandstone above, in broad beds of uneven thickness with broken ledges, over the dark wet hollow."""
    P, H, A = B.P, B.H, B.A
    dip = 1.5 * (vn(A, 0 * A, 13, 5) - 0.5) + 0.7 * (vn(A, 0 * A, 4.5, 6) - 0.5)
    h = H + dip
    s = np.full((N, N), 6.0)
    for i, (top, tone) in enumerate(P['beds']):
        edge = top + 1.5 * (vn(A, 0 * A + 9 * i, 8, 10 + i) - 0.5)
        s = np.where(h <= edge, tone, s)
        # the ledge: a lit lip and a shadow under it, both broken
        there = vn(A, 0 * A + 5 * i, 7, 30 + i)
        s = np.where((h > edge) & (h <= edge + 1.0) & (there > 0.50), s + 1.0, s)
        s = np.where((h <= edge) & (h > edge - 1.0 - 0.9 * (there > 0.66)) & (there > 0.40), s - 1.9, s)
    # broad leaning faces, and the turn of the bowl: shade on the left, sun on the right
    face = vn(A + 0.30 * H, 0.12 * H, 6.5, 44) - 0.5
    s = s + 2.0 * face + P['turn'] * np.clip(B.u * 1.5, -1, 1) + 0.9 * (vn(A, 2.2 * H, 2.4, 45) - 0.5)
    # dark wet rock beside the fall
    side = 0.62 + 0.75 * vn(0 * XX + 3 * (XX > P['fall']), H, 6.0, 49) + 0.25 * vn(0 * XX, H, 1.7, 43)
    wet = np.exp(-(np.abs(XX - P['fall'] - 1.5) / (P['wet'] * side)) ** 2.4)
    s = s + wet * (P['stain'] - s) * (0.85 + 0.3 * (vn(A, 0.15 * H, 2.2, 46) - 0.5))
    on = (YY >= P['skyline'][0]) if P['skyline'] else (H <= P['rim'])
    T.put(on, 'tn_falls_rock', whole(np.clip(s, 0.6, 9.4), 2))
    # the hollow under the overhang
    lip = P['hollow'](XX) + 1.6 * (vn(A, 0 * A, 5, 50) - 0.5)
    d = lip - H
    w = P['gloom'] + 2.6 * ease(d / 16) + 1.8 * (vn(A + 0.4 * H, 1.5 * H, 4.2, 51) - 0.5) + 0.9 * (vn(A, 2.6 * H, 2.6, 52) - 0.5)
    w = w + 0.8 * np.clip(B.u, -1, 1)
    for j, (top, a0) in enumerate(P['seams']):
        e = H + 2.2 * (vn(A, 0 * A, 9, 55 + j) - 0.5) - top
        there = vn(A, 0 * A, 6, 58 + j) > a0
        w = w + there * (1.5 * ((e >= 0) & (e < 1)) - 1.2 * ((e < 0) & (e > -1.6)))
    T.put(d > 0, 'tn_falls_wet', whole(np.clip(w, 0.3, 5.5), 2))
    tuft = vn(A, 0.45 * H, 4.2, 53) + 0.34 * (vn(A, 0.6 * H, 1.3, 54) - 0.5)
    T.put((d > 1.5) & (tuft > 0.70), 'tn_moss', whole(np.clip(w - 0.3 + 2.4 * (vn(A, H, 1.6, 57) - 0.5), 0.8, 4.2)))


def pool_mask(P):
    cx, cy, rx, ry = P['pool']
    a = np.arctan2((YY - cy) / ry, (XX - cx) / rx)
    wob = 1 + 0.10 * (vn(3 + 2.4 * np.cos(a), 3 + 2.4 * np.sin(a), 1.0, 7) - 0.5) * 2
    return np.hypot((XX - cx) / rx, (YY - cy) / ry) / wob


def pool(p, P, sun):
    """The round pool: deep teal, paler where the fall lands, with level gleams that drift."""
    T = Tones()
    d = pool_mask(P)
    row = np.floor(YY / 1.0)
    s = 3.5 + 1.6 * ease((d - 0.45) / 0.6)
    drift = 2 * math.pi * p / BEATS
    s = s + 0.6 * np.sin(XX * 0.36 + 2.3 * row + drift) * (np.mod(row, 2) == 0)
    fx, fy = P['fall'] + 1.5, P['land']
    r = np.hypot((XX - fx) / 10, (YY - fy) / 3.4)
    s = s + (3.4 + 0.8 * sun) * ease(1.25 - r)
    T.put(d <= 1, 'tn_water', whole(np.clip(s, 1.5, 8.5), 2))
    return T


def floor(T, B):
    """Fallen rock between the wall and the pool, and the near shore."""
    P = B.P
    foot = P['eye'] + P['foot'] / B.z
    top = np.round(foot + 1.8 * (vn(XX, 0 * XX, 3.4, 60) - 0.5))
    on = YY >= top
    s = 2.6 + 2.4 * (vn(XX + 0.5 * YY, YY * 1.5, 2.8, 61) - 0.5) + 1.2 * (YY <= top) + P['shore'] * ease((YY - 52) / 8)
    T.put(on, 'tn_falls_wet', whole(np.clip(s, 1, 7.5)))
    d = pool_mask(P)                                    # a pale wet rim of gravel round the pool
    edge = on & (d > 1) & (d < 1.0 + 0.16 * (0.5 + vn(XX, YY, 3.0, 62)))
    T.put(edge, 'tn_falls_wet', whole(6.2 + 2.0 * (vn(XX, YY, 1.8, 63) - 0.5)))
    for cx, cy, rx, ry, seed, moss, step in P['rocks']:
        boulder(T, cx, cy, rx, ry, seed, moss, step, dim=2.4)


# ---- the fall

def fall(p, P, sun):
    """One thin ribbon. Its left edge stays clear; smooth threads slide down it, thin out and feather on the right."""
    T = Tones()
    x0, top, land = P['fall'], P['lip'], P['land']
    v = np.clip((YY - top) / (land - top), 0, 1)
    x = XX - x0
    phase = 9 * vn(XX, 0 * XX, 1.5, 70)
    i = np.clip(np.round(x).astype(int), 0, len(P['threads']) - 1)
    dash = 0.5 + 0.5 * np.cos(2 * math.pi * (YY - 2 * p + phase) / 16)
    thin = ease((v - 0.30) / 0.60)                      # the threads part as they fall
    s = np.array(P['threads'])[i] + 0.3 * sun - (0.5 + (1.6 + 3.0 * thin) * np.array(P['soft'])[i]) * dash
    s = np.where(YY > land - 4, np.minimum(s, 8.4), s)
    s = s + 1.2 * (YY == top) - 1.6 * ((YY >= top + 2) & (YY <= top + 3) & (i > 1))
    on = (x > -0.5) & (YY >= top) & (YY <= land)
    start, end = np.array(P['starts'])[i], np.array(P['ends'])[i]
    on &= (x < len(P['threads']) - 0.5) & (v >= start) & (v <= end)
    s = s - 3.5 * ease((v - end + 0.16) / 0.16) * (end < 1) - 2.5 * ease((start + 0.14 - v) / 0.14) * (start > 0)
    on &= YY <= land - np.array(P['land_at'])[i]
    T.put(on, 'tn_falls_white', whole(np.clip(s, 1, 9.8), 2))
    return T


def mist(p, P, sun):
    """How much mist lies over each pixel, 0..1, in level steps: it blooms where the fall lands and drifts off."""
    fx, fy = P['fall'] + 2, P['land']
    t = 2 * math.pi * p / BEATS
    m = np.zeros((N, N))
    for dx, up, rx, ry, a, ph in P['mist']:
        cx, cy = fx + dx + 1.5 * math.sin(t + ph), fy - up - 0.8 * math.cos(t + ph)
        m = 1 - (1 - m) * (1 - a * np.exp(-((XX - cx) / rx) ** 2 - ((YY - cy) / ry) ** 2))
    return np.clip(m * (1 + 0.12 * sun), 0, 0.92)


BOW = [(0, '#E88A8E', 1.0), (1, '#F0BE78', 1.0), (2, '#D8DE90', 0.9), (3, '#86C8B4', 0.9), (4, '#9A9AD8', 0.85)]


def rainbow(im, P, p):
    """A short soft arc in the spray at one side of the fall: it grows from its foot on the pool, holds and fades."""
    grow, strength = bow_at(p)
    if strength <= 0:
        return
    cx, cy, r, a0, a1 = P['bow']
    d = r - np.hypot(XX - cx, YY - cy)
    a = np.degrees(np.arctan2(cy - YY, XX - cx))
    q = (a - a0) / (a1 - a0)
    along = ease(q / 0.5) * ease((1 - q) / 0.25) * ease((grow * 1.3 - 1 + q) / 0.3)
    col, cover = np.zeros((N, N, 3)), np.zeros((N, N))
    for i, c, w in BOW:
        k = np.clip(1.0 - np.abs(d - i * P['band']) / P['band'], 0, 1) * w
        col += k[..., None] * np.array(rgb(c), float)
        cover += k
    c = col / np.maximum(cover, 1e-6)[..., None]
    k = np.clip(cover, 0, 1) * along * strength * P['bowlight']
    im[:] = im * (1 - k[..., None]) + c * k[..., None]


def bow_at(p):
    """(how much of the arc is out, its strength) at pose p: full at frame 0, gone by 11, back from 18 to 29."""
    if p <= 3:
        return 1.0, 1.0
    if p < 12:
        return 1.0, 1 - ease((p - 3) / 8.0)
    if p < 17:
        return 0.0, 0.0
    return ease((p - 16) / 12.0), float(ease((p - 15) / 7.0))


# ---- rhododendrons, people, petal

def leaves(T, x, y, r, seed, light=0.0):
    """The bush under a flower cluster: a dark ragged mass of foliage with broad blunt leaves at its edge."""
    a = np.arctan2(YY - y - 0.8, XX - x)
    lobes = 1.5 * np.abs(np.sin(a * 2.5 + seed)) + 1.1 * vn(3 + 3 * np.cos(a), 3 + 3 * np.sin(a), 1.0, seed)
    d = np.hypot((XX - x) / 1.15, YY - y - 0.8) - r - lobes
    s = 2.6 + light - 1.1 * ((XX - x) * 0.4 + (YY - y)) / r + 2.2 * (vn(XX + 0.6 * YY, YY - 0.5 * XX, 1.7, seed + 8) - 0.5)
    T.put(d <= 0, 'tn_leaf', whole(np.clip(s + 1.2 * (d > -1.0) * (YY < y + 1), 0.6, 5.4)))


def truss(T, x, y, r, seed, light=0.0):
    """One big cluster of pink-purple flowers: a low dome of open florets, each a pale lip over a deeper throat, with
    plum shade between them and at the foot."""
    k = max(5, int(0.62 * r * r + 2))
    best, tone = np.full((N, N), 9.0), np.zeros((N, N))
    for i in sorted(range(k), key=lambda i: math.sin(i * 2.39996 + seed) * math.sqrt(i + 0.5)):
        q, a = math.sqrt((i + 0.5) / k) * r * 0.9, i * 2.39996 + seed
        fx, fy = x + 1.12 * q * math.cos(a), y + 0.8 * q * math.sin(a)
        d = np.hypot(XX - fx, YY - fy)
        size = 1.15 + 0.5 * _hash(i, 3, seed)
        lit = 5.2 + light - 2.7 * ((fx - x) * 0.5 + (fy - y) * 0.95) / r
        on = d <= size
        tone = np.where(on, lit + 1.5 * (-(XX - fx) * 0.5 - (YY - fy) * 0.8), tone)
        rim = (d > size) & (d <= size + 0.8) & (best < 1) & (YY > fy)
        tone = np.where(rim, np.minimum(tone, lit - 1.7), tone)
        best = np.where(on, 0.0, best)
    T.put(best < 1, 'tn_falls_rhodo', whole(np.clip(tone, 1.5, 9.5)))


def bushes(T, P):
    for x, y, r, seed, light in P['bushes']:
        leaves(T, x, y, r, seed, light)
    for x, y, r, seed, light in P['bushes']:
        truss(T, x, y, r, seed, light)


def visitors(T, P):
    for x, foot, look in P['people']:
        T.sprite(look[0], x, foot, look[1])


INK = {'h': ('tn_falls_rock', 1.2), 's': ('tn_falls_rock', 6.6), 'r': ('tn_rust', 4.6), 'y': ('tn_sky', 8.6),
       'b': ('tn_stone', 0.8),
       'H': ('tn_rust', 1.2), 'S': ('tn_falls_rock', 5.6), 'R': ('tn_rust', 3.4), 'Y': ('tn_sky', 6.8)}


def canopy(T, B):
    """The wooded rim: hazy crowns behind, dark leafy edge hanging over the rock."""
    P, H, A = B.P, B.H, B.A
    if P['skyline']:
        rock, tree = P['skyline']
        low = rock + 1.2 + 2.2 * (vn(XX, 0 * XX, 2.6, 81) - 0.35)
        s = 3.4 + 2.8 * (vn(XX + 0.3 * YY, YY * 1.3, 2.7, 84) - 0.5) + 1.6 * (YY <= tree + 1) - 1.8 * ease((YY - low + 3) / 3)
        T.put((YY >= tree) & (YY <= low), 'tn_moss', whole(np.clip(s, 0.8, 6.6)))
        return
    hang = P['rim'] - P['hang'] - 2.4 * (vn(A, 0 * A, 2.6, 81) - 0.35)
    crown = P['rim'] + P['crown'] + 1.8 * np.abs(np.sin(A * 0.52 + 2 * vn(A, 0 * A, 6, 82))) + 1.4 * (vn(A, 0 * A, 2.2, 83) - 0.5)
    crown = crown - P['crown'] * ease(1.5 - np.abs(XX - P['fall'] - 1.5) / 5)     # a gap where the creek comes out
    s = 3.4 + 2.8 * (vn(XX + 0.3 * YY, YY * 1.3, 2.7, 84) - 0.5) + 1.6 * (H >= crown - 1.2) - 1.8 * ease((hang - H + 3) / 3)
    T.put((H >= hang) & (H <= crown), 'tn_moss', whole(np.clip(s, 0.8, 6.6)))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        B = Bowl(P)
        W = Tones()
        W.put(YY < N, 'tn_sky', whole(np.interp(YY, *P['sky']), P['skystep']))
        if P['ridge']:
            W.put(YY >= np.round(curve(P['ridge'], XX)), 'tn_haze', whole(7.6 + 0.9 * ease((YY - 24) / 8), 4))
        wall(W, B)
        canopy(W, B)
        F = Tones()
        floor(F, B)
        R = Tones()
        for cx, cy, rx, ry, seed, moss, step in P['near_rocks']:
            boulder(R, cx, cy, rx, ry, seed, moss, step, dim=1.6)
        visitors(R, P)
        bushes(R, P)
        im = np.zeros((N, N, 3))
        W.lay(im)
        F.lay(im)
        _STILL[art] = im, R
    return _STILL[art]


def sun_at(p):
    return bow_at(p)[0] * bow_at(p)[1]


def petal_at(P, p):
    """The petal: (x, row, tone) or None. It drops from the rim, rocks on the air, and circles once on the pool."""
    if not 6 <= p <= 29:
        return None
    if p <= 15:
        t = (p - 6) / 9
        (x0, y0), (x1, y1) = P['petal']
        return x0 + (x1 - x0) * t ** 1.4 + 1.2 * math.sin(p * 1.1), y0 + (y1 - y0) * t
    t = (p - 15) / 14
    cx, cy, rx, ry = P['ring']
    a = math.pi + 2 * math.pi * t * 0.98
    return cx + rx * math.cos(a), cy - ry * math.sin(a)


def frame_at(p, art):
    P = PLAN[art]
    base, R = still(art)
    im = base.copy()
    sun = sun_at(p)
    pool(p, P, sun).lay(im)
    fall(p, P, sun).lay(im)
    m = mist(p, P, sun)
    k = np.round(m * 16) / 16
    light = colours('tn_falls_white', np.clip(5.6 + 2.6 * m + 0.6 * sun, 0, 9.4))
    im[:] = im * (1 - k[..., None]) + light * k[..., None]
    rainbow(im, P, p)
    q = petal_at(P, p)
    if q:
        x, y = int(round(q[0])), int(round(q[1]))
        im[y, x] = colours('tn_falls_rhodo', np.array(7.0))
        im[y, x + 1] = colours('tn_falls_rhodo', np.array(5.0))
    R.lay(im)
    return im


# two visitors: one stands, one sits with the knees out over the boulder's edge
TWO = [(['hh', 'ss', 'rr', 'rR', 'bb', '.b'], INK), (['HH', 'SS', 'yy', 'yYb', '..b'], INK)]

def rim(steps, seed, rough):
    """The face's rim: level shelves of unlike length joined by short drops, as a row for every column."""
    return np.round(np.interp(XX, [a for a, _ in steps], [b for _, b in steps]) + rough * (vn(XX, 0 * XX, 2.3, seed) - 0.5))


# the cliff is highest on the right, where the creek goes over, and steps down to the left: the rock's top, the trees' top
RIM = (rim([(0, 35), (11, 34.4), (15, 31), (28, 30.4), (32, 28.4), (44, 28), (46, 25), (47, 18), (49, 15.6), (50, 8), (53, 6), (54, 3),
            (56, 2), (61, 2), (62, 3), (64, 3)], 85, 1.0),
       rim([(0, 31), (10, 30.6), (14, 27.4), (28, 27.2), (32, 26), (45, 25.6), (46, 21), (47, 14.6), (48.6, 12.4), (49.4, 5.4), (52, 3.4),
            (53, 0), (55, 0), (56, 2), (61, 2), (62, 0), (64, 0)], 86, 1.8))

PLAN = {
    True: dict(
        fall=39, reach=(52, 40), near=0.55, eye=45, rim=38.5, lip=6, land=50,
        threads=[8.2, 9.9, 7.6, 9.5, 6.4, 5.6], soft=[0.45, 0.25, 1.0, 0.6, 1.0, 0.8], land_at=[2, 0, 1, 0, 2, 3], starts=[0, 0, 0, 0.0, 0.12, 0.5],
        ends=[2, 2, 2, 2, 0.86, 0.93],
        beds=[(40, 7.1), (33.0, 5.2), (31.4, 7.5), (25.6, 4.4), (23.8, 6.7), (19.4, 3.8)], seams=[(12, 0.45), (6.5, 0.5)], gloom=2.6, turn=1.6,
        wet=5.0, stain=2.0,
        skyline=None, ridge=None, sky=([0, 8, 16], [5.6, 7.2, 8.2]), skystep=2,
        hollow=lambda x: 18.5 - 0.0075 * (x - 34) ** 2,
        crown=2.6, hang=1.0,
        foot=1.0, shore=1.6, pool=(34, 53, 25, 7.6),
        rocks=[(6, 47, 6, 3, 1, 0.4, 2.6), (15, 46, 4, 2, 2, 0.3, 3.0), (57, 47, 5, 3, 3, 0.4, 3.4), (49, 45.6, 3, 1.6, 4, 0.2, 3.2)],
        near_rocks=[(13, 57, 7, 4, 5, 0.2, 4.2), (2, 61, 8, 6, 6, 0.5, 3.0), (27, 63, 8, 3.6, 8, 0.45, 3.4), (42, 64, 7, 3, 9, 0.3, 3.2)],
        people=[(14, 53, TWO[0]), (17, 53, TWO[1])],
        bushes=[(4, 4, 3.6, 1, 0.2), (13, 7, 2.6, 2, 0), (55, 6, 3.4, 3, 0.6), (62, 9, 3, 4, 0.2),
                (60, 53, 4.6, 5, 0.6), (51, 60, 4.8, 6, 0.8), (62, 63, 4.2, 7, 0)],
        mist=[(0, 0.6, 5.5, 2.6, 0.85, 0.0), (-5, 2.5, 4.4, 2.6, 0.55, 1.7), (5, 4, 4.4, 3.4, 0.6, 3.6), (-2, 7, 3.6, 4, 0.36, 5.0),
              (9, 8, 4.5, 3.6, 0.34, 0.8), (-11, 1, 5, 1.8, 0.35, 2.6), (12, 1, 5, 1.6, 0.35, 4.4)],
        bow=(39, 52, 17, 88, 172), band=1.0, bowlight=0.62, petal=((10, 10), (8, 50)), ring=(26, 54, 11, 2.6)),
    False: dict(
        fall=56, reach=(66, 30), near=0.5, eye=49, rim=45.5, lip=2, land=53,
        threads=[8.2, 9.9, 7.6, 9.5, 6.4, 5.6], soft=[0.45, 0.25, 1.0, 0.6, 1.0, 0.8], land_at=[2, 0, 1, 0, 2, 3],
        starts=[0, 0, 0, 0.0, 0.12, 0.5], ends=[2, 2, 2, 2, 0.86, 0.93],
        beds=[(60, 7.2), (41.5, 5.2), (40, 7.5), (32, 4.6), (30.2, 7.0), (24.4, 5.0), (23, 7.4), (17.4, 4.4), (15.8, 6.9), (11.0, 4.0), (9.8, 6.7), (6.6, 4.2)],
        seams=[(8.5, 0.45), (3.4, 0.5)], gloom=2.4, turn=1.4, wet=4.2, stain=1.8,
        skyline=RIM, ridge=[(0, 24), (9, 25.4), (20, 27), (34, 26), (48, 27), (64, 27)],
        sky=([0, 10, 24, 34], [4.6, 5.6, 7.0, 7.8]), skystep=8,
        hollow=lambda x: np.interp(x, [0, 10, 30, 46, 56, 64], [4.2, 5.2, 8.2, 12.8, 15.0, 14]),
        foot=0.5, shore=1.6, pool=(38, 56, 27, 6.4),
        rocks=[(4, 50, 6, 3, 1, 0.4, 2.6), (8, 49, 3, 1.6, 2, 0.3, 3.0), (63, 50.6, 4, 2.4, 3, 0.4, 3.4)],
        near_rocks=[(13, 59, 6.5, 3.6, 5, 0.2, 4.2), (2, 62, 7, 5, 6, 0.5, 3.0), (27, 65, 8, 3.4, 8, 0.45, 3.4), (42, 65, 7, 2.6, 9, 0.3, 3.2)],
        people=[(14, 55, TWO[0]), (17, 55, TWO[1])],
        bushes=[(5, 33, 3.2, 1, 0.3), (25, 31, 2.4, 2, 0.2), (50, 15, 1.9, 4, 0.3), (51.4, 4, 1.8, 3, 0.5),
                (61, 57, 4.2, 5, 0.6), (53, 62, 4.2, 6, 0.8), (63, 64, 3.4, 7, 0)],
        mist=[(0, 0.6, 5.5, 2.6, 0.85, 0.0), (-5, 2.5, 4.4, 2.6, 0.55, 1.7), (5, 4, 4.4, 3.4, 0.55, 3.6), (-2, 7, 3.6, 4, 0.36, 5.0),
              (-11, 1, 5, 1.8, 0.35, 2.6)],
        bow=(56, 55, 16, 88, 172), band=1.0, bowlight=0.62, petal=((7, 34), (7, 54)), ring=(27, 57, 11, 2.2)),
}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


# The fitted colours of the art version (first) and those only the face needs, kept here so that a change to one version
# never shifts the other's.
PALETTE = """
#0E4A47 #12604E #132641 #14403C #162D46 #19344B #1C3A50 #1C5240 #1E6F80 #207950 #224254 #247C8A #252E4F #274957
#295645 #297686 #2A8894 #2C505A #2E3C66 #2E9252 #2F828F #30673A #313451 #32575F #348E98 #384B6D #396E44 #39949C
#3A8893 #3B527B #3C3A56 #3C5A61 #3C6263 #4299A0 #445B81 #447C34 #459098 #46405A #466063 #46696E #467659 #467B9A
#476B66 #486890 #4999A1 #49A0A4 #4D5D7C #4D833E #4EA853 #4F7176 #4F736D #506685 #517094 #51979E #536065 #536965
#53737E #537668 #5488A4 #54A2A7 #568949 #574658 #57ABAC #587B76 #597899 #597D70 #5B7C7F #5B8395 #5C9EA5 #5D6669
#5D748A #5D7F6C #5D8FA7 #5E8760 #5E96B0 #5F6E64 #5F9053 #5FA29C #60A8AB #618478 #627993 #62809E #62899A #62918A
#639234 #63AFAF #648482 #657F6D #684D57 #68636B #687169 #68975E #6A7F96 #6A8C80 #6A973E #6A97AC #6AAB9B #6BAFB1
#6C86A2 #6D919C #6DA3B7 #6E8C89 #6F9D99 #70706F #709D8A #719D49 #729385 #729E69 #7393A5 #75938C #75B6B5 #767768
#76886F #77AD99 #78A253 #795456 #7A9BAB #7BADBE #7BBBA7 #7C998E #7D987A #7DA5B3 #7DA674 #7EA085 #7F9C93 #7FBDBA
#82A834 #846F73 #85886C #85AEB8 #86308E #877D73 #87A398 #88A586 #88AD7F #89A2B1 #89C4BE #8A5A54 #8AB8C5 #8E9170
#8E9D76 #8F8478 #917677 #91AA8F #91AB9F #92ACB6 #92BD9B #92C8C2 #93866D #93AA7F #93B589 #94BDC6 #97685A #99C4CC
#9A7575 #9AB096 #9AB2A5 #9BCEC6 #9C9971 #9DB7BC #9DBC94 #A27A7B #A2916C #A33E9C #A37760 #A3BAAA #A4D2C9 #A5CCD0
#A69B71 #A78A75 #A7A475 #A7BFC1 #AAC59F #AC9373 #ADC1B1 #AED8CD #B18765 #B1D3A4 #B2C7C5 #B2D4D3 #B5CAAD #B8C9B9
#B9DDD0 #BCDAA4 #BE946A #C04CAA #C0D1BA #C0D1CC #C0DED5 #C5A275 #C5DAA8 #C8D5C4 #CBDAD1 #CC462A #CCE4D9 #CDAF80
#D365B5 #D3BD8B #D4E8DC #DBCA96 #DDECDE #E0D8A1 #E5E1AF #E67EC0 #E6F0E0 #EAE9B6 #EDF4E2 #EF98CA #F2F6E4 #F6F8E6
#F8B2D4 #FAFAE8 #FCCADD #FFFCEA #242F54 #5A1836 #AE332B #B18664 #C6A275 #CFE2A9 #E9ECB2
""".split()
FACE_EXTRA = """
#A4CDA6 #98C6A7 #C6DEA6 #7A9474 #B4A372 #DCE6CE #B0887D #AED29E #9DA97A #4F829E #D0DEC2 #8EB373 #72666E #1A2242
#435F73 #5D8A8E #79A490 #3A566C #806C6B
""".split()


def snapped(frames, names):
    """Frames with each colour replaced by the nearest one named."""
    table = np.array([rgb(c) for c in names], float)
    seen, back = np.unique(frames.reshape(-1, 3), axis=0, return_inverse=True)
    near = np.argmin(((seen[:, None] - table[None]) ** 2).sum(-1), axis=1)
    return table[near][back.reshape(-1)].reshape(frames.shape)


def paint_version(v):
    fr = snapped(film(v.art), PALETTE if v.art else PALETTE + FACE_EXTRA)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in list(zip(*PLAN[False]['sky']))[:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
