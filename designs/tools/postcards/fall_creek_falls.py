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

The face. The same bowl with the fall down the right side at x 56-61, from the rim to the pool, and a plain sunlit wall
washed by pale mist behind the text; nothing at x 10-54 above row 28 changes.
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
    calm = P['calm'](XX, YY) if P['calm'] else np.zeros((N, N))
    if P['calm']:
        soft = np.zeros((N, N))                         # faint wandering beds, all pale enough for the text
        for i, (top, tone) in enumerate(P['faint']):
            edge = top + 2.4 * (vn(A, 0 * A + 9 * i, 11, 90 + i) - 0.5) + 0.8 * (vn(A, 0 * A, 3.6, 91 + i) - 0.5)
            soft = np.where(h <= edge, tone, soft)
        away = np.maximum(ease((16 - XX) / 5), np.maximum(ease((XX - 46) / 5), ease((YY - 25) / 3)))
        soft = soft * (1 + 2.6 * away * (soft < -0.5))  # its ledges show clearly only away from the text
        s = s * (1 - calm) + calm * (P['pale'] + soft + 0.5 * np.clip(B.u + 0.4, -0.6, 0.4))
    on = H <= P['rim']
    B.calm = calm * on
    T.put(on, 'tn_falls_rock', np.where(calm > 0.6, whole(s, 8), whole(np.clip(s, 0.6, 9.4), 2)))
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
       'b': ('tn_stone', 1.0), 'o': ('tn_falls_rock', 4.0), 'w': ('tn_falls_white', 7.5)}


def canopy(T, B):
    """The wooded rim: hazy crowns behind, dark leafy edge hanging over the rock."""
    P, H, A = B.P, B.H, B.A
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
        s = np.interp(YY, [0, 8, 16], [5.6, 7.2, 8.2])
        W.put(YY < N, 'tn_sky', whole(s, 2))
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
        haze = whole(0.45 * B.calm * (W.name == W.index('tn_falls_rock')), 16)[..., None]
        im = im * (1 - haze) + colours('tn_sky', np.array(8.2)) * haze         # the mist that washes the face's wall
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


TWO = [(['h.', 's.', 'rr', 'rr', 'b.'], INK), (['.h', '.s', 'yy', 'yy', 'b.'], INK)]

PLAN = {
    True: dict(
        fall=39, reach=(52, 40), near=0.55, eye=45, rim=38.5, lip=6, land=50,
        threads=[8.2, 9.9, 7.6, 9.5, 6.4, 5.6], soft=[0.45, 0.25, 1.0, 0.6, 1.0, 0.8], land_at=[2, 0, 1, 0, 2, 3], starts=[0, 0, 0, 0.0, 0.12, 0.5],
        ends=[2, 2, 2, 2, 0.86, 0.93],
        beds=[(40, 7.1), (33.0, 5.2), (31.4, 7.5), (25.6, 4.4), (23.8, 6.7), (19.4, 3.8)], seams=[(12, 0.45), (6.5, 0.5)], gloom=2.6, turn=1.6,
        wet=5.0, stain=2.0,
        calm=None, pale=0, hollow=lambda x: 18.5 - 0.0075 * (x - 34) ** 2,
        crown=2.6, hang=1.0,
        foot=1.0, shore=1.6, pool=(34, 53, 25, 7.6),
        rocks=[(6, 47, 6, 3, 1, 0.4, 2.6), (15, 46, 4, 2, 2, 0.3, 3.0), (57, 47, 5, 3, 3, 0.4, 3.4), (49, 45.6, 3, 1.6, 4, 0.2, 3.2)],
        near_rocks=[(13, 57, 7, 4, 5, 0.2, 4.2), (2, 61, 8, 6, 6, 0.5, 3.0), (27, 63, 8, 3.6, 8, 0.45, 3.4), (42, 64, 7, 3, 9, 0.3, 3.2)],
        people=[(14, 53, TWO[0]), (17, 53, TWO[1])],
        bushes=[(4, 4, 3.6, 1, 0.2), (13, 7, 2.6, 2, 0), (55, 6, 3.4, 3, 0.6), (62, 9, 3, 4, 0.2),
                (60, 53, 4.6, 5, 0.6), (51, 60, 4.8, 6, 0.8), (62, 63, 4.2, 7, 0)],
        mist=[(0, 0.6, 5.5, 2.6, 0.85, 0.0), (-5, 2.5, 4.4, 2.6, 0.55, 1.7), (5, 4, 4.4, 3.4, 0.6, 3.6), (-2, 7, 3.6, 4, 0.36, 5.0),
              (9, 8, 4.5, 3.6, 0.34, 0.8), (-11, 1, 5, 1.8, 0.35, 2.6), (12, 1, 5, 1.6, 0.35, 4.4)],
        bow=(39, 52, 17, 88, 172), band=1.0, bowlight=0.62, petal=((10, 10), (14, 50)), ring=(26, 54, 11, 2.6)),
    False: dict(
        fall=56, reach=(66, 30), near=0.5, eye=49, rim=45.5, lip=2, land=53,
        threads=[8.2, 9.9, 7.6, 9.5, 6.4, 5.6], soft=[0.45, 0.25, 1.0, 0.6, 1.0, 0.8], land_at=[2, 0, 1, 0, 2, 3],
        starts=[0, 0, 0, 0.0, 0.12, 0.5], ends=[2, 2, 2, 2, 0.86, 0.93],
        beds=[(50, 7.6), (24.6, 5.0), (23.4, 7.2), (19.0, 4.4), (17.6, 6.2), (14.4, 3.6)], seams=[(8, 0.45), (4.5, 0.5)],
        gloom=2.4, turn=1.0,        faint=[(60, -0.1), (43.4, -0.6), (42.2, 0.2), (37, -0.15), (33.4, -0.65), (32.2, 0.3), (28.4, -0.1)], wet=4.2, stain=1.6,
        calm=lambda x, y: ease((36 - y - 0.10 * (56 - x)) / 8) * ease((53.5 - x - 1.5 * np.sin(y / 3.1)) / 6), pale=8.3,
        hollow=lambda x: 14.5 - 0.0035 * (x - 44) ** 2, crown=2.4, hang=0.2,
        foot=0.5, shore=1.6, pool=(38, 56, 27, 6.4),
        rocks=[(6, 50, 6, 3, 1, 0.4, 2.6), (11, 49, 3, 1.6, 2, 0.3, 3.0), (63, 50.6, 4, 2.4, 3, 0.4, 3.4)],
        near_rocks=[(13, 59, 6.5, 3.6, 5, 0.2, 4.2), (2, 62, 7, 5, 6, 0.5, 3.0), (27, 65, 8, 3.4, 8, 0.45, 3.4), (42, 65, 7, 2.6, 9, 0.3, 3.2)],
        people=[(14, 55, TWO[0]), (17, 55, TWO[1])],
        bushes=[(3, 3, 3.8, 1, 0.2), (4, 11, 2.8, 2, 0), (49, 0, 2.6, 3, 0.4), (64, 12, 2.4, 4, 0.2),
                (61, 57, 4.2, 5, 0.6), (53, 62, 4.2, 6, 0.8), (63, 64, 3.4, 7, 0)],
        mist=[(0, 0.6, 5.5, 2.6, 0.85, 0.0), (-5, 2.5, 4.4, 2.6, 0.55, 1.7), (5, 4, 4.4, 3.4, 0.55, 3.6), (-2, 7, 3.6, 4, 0.36, 5.0),
              (-11, 1, 5, 1.8, 0.35, 2.6)],
        bow=(56, 55, 16, 88, 172), band=1.0, bowlight=0.62, petal=((6, 14), (10, 54)), ring=(27, 57, 11, 2.2)),
}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    skies = {'wall': [(y, pk.shade('tn_falls_rock', PLAN[False]['pale'])) for y in (0, 14, 28)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
