"""Bluff Country: a towboat pushes six barges down the wide Mississippi below Minnesota's limestone bluffs at sunset, two bald eagles on a snag over a backwater of white lilies.

The picture: the big river in the south-east of the state, seen from a low bank. On the right the bluffs step back into the haze, wooded and rounded, each with a broken brow of pale limestone near its top and a long concave slope to the water (about 150 m high in life). No one bluff is meant, and nothing has a name. The near one is blue green, the next sea green, the last only haze; what faces the sunset is gold at its edge. In front is still water holding the sky.

Sizes: the eagles are 9 px from crown to feet for 80 cm, 11 px to the metre, so only the top 4 to 5 m of a snag of 10 to 15 m fits; in flight they are a little farther off, about 17 px for 2 m of wings. The boat is 13 px for some 30 m. The barges are drawn at about a third of their length beside it, or the tow would be wider than the panel: three long, two wide. The lilies are a little larger than life.

The story, one a loop: the tow runs down the river to the left, goes in behind a wooded island and is wholly gone before its bow comes round again from the right; 3 px a pose and 96 columns a lap close in 32 poses. Meanwhile one eagle leans out, opens its wings, drops off its limb, glides low over the backwater, turns and climbs back; the other looks round twice. Two rings widen among the lilies. The eagles step a frame after the tow, so that the two never all change at once.

The face: plain sky for the clock and date; the snag and the upper eagle stay left of column 10 above row 28, the bluffs right of the digits, and nothing moves at columns 10 to 54 there.

Helpers: the mn_ ramps and Tones, poly, vn, sky, along, dashes and uncross as the series' opener has them (boundary_waters_portage.py); bluff, brow, island, pad, tow, wake, ring, trunk, limb, perched and flying are this picture's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bluff-country-river'
FRAMES, SPEED = 48, 200
META = {"title": "Bluff Country", "category": "nature",
        "description": "A towboat pushes its barges down the wide Mississippi under Minnesota's limestone bluffs at sunset, as a bald eagle drops from its snag to glide over the lilies. #minnesota #mississippi #pixelart"}
TEXT = ('#083426', '#6A1E0C')          # the series' dark pair: pine green clock, red pine bark date

# The series' ramps used here, as the opener has them, then this place's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # lily pads: deep teal (0-1), pad green (2-4), fresh green (5-6), sheen (7-8), pale (9-10)
    'mn_lily': pk.make_ramp(['#0E3C50', '#1C6450', '#3A9256', '#80BE70', '#C6E4AC', '#F8FCDC']),
    # corn on the cob: brown (0-1), amber (2-3), corn yellow (4-6), butter (7-8), shine (9-10)
    'mn_corn': pk.make_ramp(['#6A3640', '#C07A2C', '#F4B42C', '#FFD54E', '#FFEC96', '#FFFCE0']),
    # bridge steel, silver grey: ink blue (0-1), blue slate (2-3), steel (4-5), silver (6-7), pale (8-10)
    'mn_steel': pk.make_ramp(['#142040', '#304468', '#5C7494', '#94A8BC', '#CCD6DC', '#FAF6EA']),
    # an ore ship's hull, rust red: plum (0-1), maroon (2-3), rust red (4-5), brick orange (6-7), lit (8-10)
    'mn_ore': pk.make_ramp(['#2C1438', '#5E2340', '#983A3C', '#C65E48', '#EC9C74', '#FFDEB8']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # eagle, duck's breast, brown feathers: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8), white head (9-10)
    'mn_eagle': pk.make_ramp(['#1A1230', '#3E2A3C', '#6C4A44', '#A47A5A', '#E2C49C', '#FFFCF0']),
    # ---- this place's own
    # a hazy sunset over the valley: lake blue (0-1), blue lilac (2-3), lilac rose (4-5), peach (6-7), gold (8-9), pale gold (10)
    'mn_bluff_sky': pk.make_ramp(['#4E90D6', '#86AEE2', '#C8B4DC', '#F6B2AC', '#FFC884', '#FFE9AE']),
    # thin cloud in it: lilac (0-2), rose (3-5), coral peach (6-8), cream (9-10)
    'mn_bluff_cloud': pk.make_ramp(['#9C9CD4', '#CCA2CC', '#F2A0A8', '#FFB890', '#FFDCA4', '#FFF2CC']),
    # wooded bluffs close by: ink blue (0-1), blue green (2-3), green (4-5), olive (6-7), sunset gold (8-10)
    'mn_bluff_near': pk.make_ramp(['#10284A', '#17485A', '#2A6C5C', '#5C8C56', '#B0A85C', '#F2D07C']),
    # the next bluffs, in the first haze: slate blue (0-1), blue (2-3), sea green grey (4-5), sage (6-7), peach gold (8-10)
    'mn_bluff_mid': pk.make_ramp(['#2C4A78', '#3E6A8A', '#5E8C96', '#8CA898', '#D0B894', '#F8D4A0']),
    # far bluffs and river flats, only haze: blue (0-1), lilac blue (2-4), mauve (5-6), rose (7-8), peach (9-10)
    'mn_bluff_far': pk.make_ramp(['#4C6EA6', '#6C88BC', '#9298C6', '#BCA4C2', '#E8B4B0', '#FFD0A4']),
    # limestone in the last light: violet (0-1), mauve (2-3), rose buff (4-5), peach (6-7), cream gold (8-10)
    'mn_bluff_rock': pk.make_ramp(['#50507E', '#82749A', '#B8959C', '#E8BFA0', '#FCE0B8', '#FFF4D8']),
    # the river and the backwater at sunset: ink blue (0-1), blue (2-3), violet (4-5), rose (6), peach (7-8), gold (9-10)
    'mn_bluff_river': pk.make_ramp(['#142C5C', '#2E549A', '#6E74B8', '#C88CB0', '#FCB890', '#FFE6A6']),
    # the bluffs turned over in the river: ink teal (0-1), deep blue green (2-4), slate (5-7), lilac (8-10)
    'mn_bluff_shade': pk.make_ramp(['#0F2848', '#164058', '#2A5C74', '#4C7694', '#7C90B4', '#B8A8C8']),
    # a dead tree's bare silver wood: ink violet (0-1), slate (2-3), grey (4-5), silver (6-7), warm cream (8-10)
    'mn_bluff_snag': pk.make_ramp(['#2A2A50', '#4E5478', '#7E84A0', '#B4B2BC', '#ECDCC8', '#FFF6E0']),
})
FINE = ('mn_bluff_sky',)          # laid in quarter steps; the other ramps in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def dashes(T, pieces, ramps=('mn_lake',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


# ---- the valley

def haze(T, top, water, steps):
    """The far flats: wooded river bottoms, a low hazy band with an uneven top down to the water."""
    at = np.interp(XX, *zip(*top)) + 0.9 * (vn(XX, 0 * XX, 4.0, 2) > 0.6)
    T.put((YY >= np.floor(at + 0.5)) & (YY < water), 'mn_bluff_far', np.where(YY - at < 1, steps[0], steps[1]))


def bluff(T, B, water):
    """One river bluff, big and rounded: wooded slopes with spurs and draws, a brow of pale limestone near its top where it faces the river.
    B: crest, (column, row) points from its foot in the water up over the nose and back inland; ramp and light of its woods; size, the radius
    of a tree's crown in px; draws, hand-laid lines of shade running down to the river; rock, hand-laid pieces of cliff, each (polygon, step); gaps, the trees that break them."""
    top = np.interp(XX, *zip(*B['crest']))
    top = top + B['rough'] * (vn(XX, 0 * XX, 1.9, B['seed']) - 0.5)
    x0, x1 = B['crest'][0][0], B['crest'][-1][0]
    on = (XX >= x0) & (XX <= x1) & (YY >= np.floor(top + 0.5)) & (YY < water)
    form = np.interp(XX, *zip(*B['form']))                                  # broad light across it: the side toward the sunset is brighter
    for pts, deep, wide in B['draws']:
        x = np.interp(YY, [p[1] for p in pts], [p[0] for p in pts])
        d = XX - x
        live = (YY >= pts[0][1]) * np.clip((YY - pts[0][1]) / 4.0, 0, 1)
        form = form - deep * live * np.clip(1 - np.abs(d - 0.6) / wide, 0, 1) + 0.5 * deep * live * np.clip(1 - np.abs(d - wide * 1.7) / wide, 0, 1)
    s = form + 0.0
    if B['size']:                                                           # crowns: each pixel belongs to the nearest tree of a jittered lattice
        r = B['size']
        best, own = np.full((N, N), 99.0), np.zeros((N, N))
        gx, gy = np.floor(XX / (1.7 * r)), np.floor(YY / (1.15 * r))
        for i in (-1, 0, 1):
            for j in (-1, 0, 1, 2):
                a, b = gx + i, gy + j
                cx = (a + 0.5 + 0.5 * np.mod(b, 2) + 0.5 * (_hash(a, b, B['seed']) - 0.5)) * 1.7 * r
                cy = (b + 0.5 + 0.5 * (_hash(a, b, B['seed'] + 1) - 0.5)) * 1.15 * r
                inside = np.hypot(XX - cx, YY - cy) < r
                take = inside & (cy > -best + 198 * 0) & ((best > 90) | (cy > own))
                best = np.where(take, np.hypot(XX - cx, YY - cy), best)
                own = np.where(take, cy, own)
                lit = -(0.75 * (XX - cx) + 0.75 * (YY - cy)) / r
                s = np.where(take, form + 1.15 * lit + 0.8 * (_hash(a, b, B['seed'] + 2) - 0.5), s)
    s = s + B['rim'] * (YY - top < 1.2) * np.clip((B['shade'] - XX) / 6.0, 0, 1)
    T.put(on, B['ramp'], whole(np.clip(s, B['low'], 9), B['per']))
    if B['rock']:
        brow(T, B['rock'])
    for x, y, r, step in B['trees']:
        d = np.hypot(XX - x, YY - y) / r + 0.3 * (vn(XX, YY, 1.2, 8) - 0.5)
        T.put(d < 1, B['ramp'], whole(step - 1.2 * ((XX - x) + (YY - y)) / r, 1))


def brow(T, C, seed=3):
    """The limestone near a bluff's top: between two hand-laid (column, row) lines, cut into upright faces (first column, step) that lean a little, those turned to the sunset bright, the others in mauve shade; a pale lip, thin broken level beds, and a ragged foot where the trees begin."""
    top, low = np.interp(XX, *zip(*C['top'])), np.interp(XX, *zip(*C['low'])) + 1.6 * (vn(XX, 0 * XX, 1.5, seed) - 0.5)
    on = (XX >= C['top'][0][0]) & (XX <= C['top'][-1][0]) & (YY >= np.floor(top + 0.5)) & (YY <= np.floor(low + 0.5))
    at = XX + 0.22 * (YY - top)
    edges = np.array([f[0] for f in C['faces']], float)
    k = np.clip(np.searchsorted(edges, at, side='right') - 1, 0, len(edges) - 1)
    s = np.array([f[1] for f in C['faces']])[k]
    bed = np.mod(np.floor(YY - top + 0.5), 3) == 2
    s = s + 0.9 * (YY - top < 0.6) - C['beds'] * (bed & (vn(XX, YY * 7.0, 2.4, seed) > 0.36))
    T.put(on, 'mn_bluff_rock', whole(s, 2))


def island(T, top, foot, ramp, steps, seed=4):
    """A level river island or spit of willows and cottonwoods: its ragged hand-laid top from left to right, round crowns lit from the left, its foot on one row."""
    xs, ys = zip(*top)
    at = np.interp(XX, xs, ys)
    on = (XX >= xs[0]) & (XX <= xs[-1]) & (YY >= np.floor(at + 0.5)) & (YY <= foot)
    n = vn(XX, YY * 1.2, 2.1, seed + 1) - vn(XX + 1.1, YY * 1.2 + 1.1, 2.1, seed + 1)
    T.put(on, ramp, whole(np.where(YY - at < 1.4, steps[0], steps[1]) - 2.6 * n - 0.9 * (YY == foot), 1))


def water(T, rows, seed=5):
    """The wide river and the backwater holding the sunset: hand-set rows of (row, step), in level bands with ragged ends."""
    ys, ss = zip(*rows)
    at = YY + 1.3 * (vn(XX / 6.0, YY * 1.3, 1.0, seed) - 0.5)
    T.put(YY >= ys[0], 'mn_bluff_river', whole(np.interp(at, ys, ss), 2))


def mirror(T, pieces):
    """What the bluffs lay on the water: level pieces by hand, (row, first column, last column, step), in the bluffs' own deep water tones."""
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            T.dot(x, y, 'mn_bluff_shade', step)


PADS = {7: ['.hhhhh.', 'hhhhm..', '.mmmmm.'], 6: ['.hhhh.', 'hhhm..', '.mmmm.'], 5: ['.hhh.', 'hhmmm'], 4: ['.hh.', 'hhm.'], 3: ['hhm']}
BLOOMS = {5: ['..W..', 'w.WW.', 'WWyWw', '.WWw.'], 4: ['.W..', 'WyWw', '.Ww.'], 3: ['.W.', 'wyW']}


def pad(T, x, y, size, flip=False, light=0.0):
    """A lily pad flat on the water: a pale far edge, a notch toward us, a dark row of its own shade below."""
    rows = PADS[size]
    for i in range(1, size):
        T.dot(x + i - flip, y + 1, 'mn_bluff_river', 0.8)
    T.sprite(rows, x, y, dict(h=('mn_lily', 6.2), m=('mn_lily', 4.0)), flip=flip, light=light)


def bloom(T, x, y, size, flip=False):
    """A white water lily, its cup of broad petals round an off-centre yellow heart."""
    T.sprite(BLOOMS[size], x, y, dict(W=('mn_white', 8.0), w=('mn_white', 4.2), y=('mn_corn', 5.4)), flip=flip)


# ---- the tow

BOAT = ['..WWWWw......',
        '..gGgGw......',
        '..WWWWw..k...',
        '.WWWWWWw.kk..',
        '.WgggWWw.kk..',
        'WWWWWWWWWWWWw',
        'WgGWgGWgGWgGw',
        'WWWWWWWWWWWWw',
        'NNNNNNNNNNNNN',
        'nnnnnnnnnnnnn']
BOAT_INK = dict(W=('mn_white', 7.4), w=('mn_white', 3.6), g=('mn_iron', 2.4), G=('mn_iron', 3.6), k=('mn_iron', 1.4), N=('mn_steel', 2.6), n=('mn_iron', 0.6))
BARGE, RAFT = 9, 27


def tow(T, x, row):
    """The tow, its bow at the column x and its waterline on `row`, going left: six flat barges, three long and two wide, low in the water, and the square-fronted boat pushing from behind. Every deck lies on one row."""
    for c in range(RAFT):
        for r, step in ((3, 6.0), (2, 7.2), (1, 3.4)):
            u, k = (c + (r == 3)) % BARGE, (c + (r == 3)) // BARGE
            T.dot(x + c, row - r, 'mn_ore', (3.6 if r > 1 else 2.2) if u == BARGE - 1 else step + (0.0, -1.2, 0.2, 0.2)[k] * (r != 1))
        if c:
            T.dot(x + c, row, 'mn_iron', 0.8)
    T.sprite(BOAT, x + RAFT, row, BOAT_INK)


# ---- the snag and its eagles

def trunk(T, pts, wide):
    """The dead tree's bare trunk along (column, row) points from its broken top down: silver on the side of the sunset, slate on the other, a few long cracks."""
    ys = [q[1] for q in pts]
    mid = np.interp(YY, ys, [q[0] for q in pts])
    w = np.interp(YY, [ys[0], ys[-1]], wide)
    l_ = np.floor(mid - w / 2 + 0.5)
    r_ = np.maximum(np.floor(mid + w / 2 + 0.5), l_ + 1)
    on = (XX >= l_) & (XX < r_) & (YY >= ys[0])
    u = (XX - l_ + 0.5) / (r_ - l_)
    s = np.select([u < 0.34, u < 0.67], [7.6, 5.6], 3.0)
    T.put(on, 'mn_bluff_snag', whole(s - 2.0 * ((vn(XX * 1.9, YY / 4.0, 1.0, 6) > 0.7) & (u > 0.2)), 1))


def limb(T, pts, thick, light=0.0):
    """One bare limb, leaving the trunk and slanting up, along hand-laid (column, row) points: `thick` columns from the trunk it is two rows deep, pale above and slate below, then one row of grey wood."""
    x0, x1 = pts[0][0], pts[-1][0]
    way = 1 if x1 > x0 else -1
    last = None
    for c in range(abs(x1 - x0) + 1):
        x = x0 + way * c
        y = int(np.floor(np.interp(c, [abs(p[0] - x0) for p in pts], [p[1] for p in pts]) + 0.5))
        low = max(y + 1, last if last is not None else y + 1)
        for r in range(y, low + (c < thick)):
            T.dot(x, r, 'mn_bluff_snag', (2.6 if r == low else 6.6 if c < thick else 4.4 if c < thick + 4 else 3.4) + light)
        last = y


# the eagles, drawn by hand: perched, 9 px from crown to feet (a bird 80 cm tall at 11 px to the metre) with the tail hanging behind the limb; flying, about 17 px from tip to tip (2 m at 8 px to the metre, a little farther off)
PERCH = {
    'right': ['..WWW..', '.WWWey.', '.WWWWY.', '.bwWW..', 'dbBBW..', 'dbBBb..', 'dbBBb..', 'dbbbb..', '.dY.Y..'],
    'away': ['..WWW..', '.wWWWW.', '.wWWWW.', '.bwWW..', 'dbBBb..', 'dbBBb..', 'dbBBb..', 'dbbbb..', '.dY.Y..'],
    'back': ['..WWW..', '.yeWWW.', '.YWWWW.', '..bWWb.', 'dbBBbb.', 'dbBBbb.', 'dbBBb..', 'dbbbb..', '.dY.Y..'],
    'lean': ['.......', '..bWWW.', '.bBWWey.', 'dbBWWWY.', 'dbBBW..', 'dbBBb..', 'dbBb...', 'dbbb...', '.dY.Y..'],
}
TAIL = ['WW', 'Ww', '.w']
FLY = {
    'open': ['dd........dd.', 'dbd......dbd.', '.dbb....dbbd.', '.dbBb..dbbb..', '..dbBb.bBb...', '...dbBWWW....', '...bbBWWey...', '...dbBWWWY...', '...dbbBb.....', '..WdbbY......', '.Ww..Y.Y.....'],
    'drop': ['..........dd...', '.........dbd...', '........dbbd...', '.dd....dbbb....', '.dbbd..bBb.....', '..dbbbbBBb.....', '....WbbBBWW....', '...WWbbbBWWe...', '..Ww...bbbWWy..', '...........Y...'],
    'glide': ['..............ddd', '...........dbbbd.', '........dbbBBd...', '.....bbbBBBb.....', 'WW.bbbBBBBbWW....', '.WWwbbbbbbWWey...', '...dbbbb..WWWY...', '.dbbbbd..........', 'ddbbd............', 'dd...............'],
    'glide2': ['...............dd', '............dbbd.', '.......dbbbbBd...', 'WW..bbbBBBBb.....', 'WWWbbbBBBBbWW....', '.wwbbbbbbbWWey...', '.dbbbbb...WWWY...', 'dbbbd............', 'ddd..............'],
    'turn': ['ddd..............', '.dbbbd...........', '..dbbBBbWW.......', '....dbBBWWb......', '......bWWWBb.....', '.......WyWBBbbd..', '........y.dbbbbd.', '.............dbdd', '...............d.'],
    'rise': ['.dd...........', '.dbd......dd..', '.dbbd....dbd..', '..dbbb..dbbd..', '...bBBbbbbb...', '....bBBBbWW...', '..WbbbBBWWey..', '.WWbbbb.WWWY..', 'WWw...........'],
    'flare': ['..dd........dd', '.dbbd.....dbbd', '.dbbbd...dbbbd', '..dbbBb.dbbbd.', '...dbBBbbbbd..', '....bBBWWW....', '....bBWWWey...', '...dbbWWWWY...', '...dbbbb......', '..WWwbYY......', '.WWw....Y.....'],
    'fold': ['.........', '..dWWW...', '.dbWWey..', 'dbbWWWY..', 'dbbBWW...', 'ddbBBb...', '.dbBBb...', '.dbbbb...', '..dY.Y...'],
}
EAGLE_INK = dict(W=('mn_white', 8.0), w=('mn_white', 3.6), e=('mn_iron', 1.0), y=('mn_corn', 4.8), Y=('mn_corn', 3.0), b=('mn_eagle', 2.4), B=('mn_eagle', 4.0), d=('mn_eagle', 0.6))


def perched(T, kind, x, foot, flip=False):
    """An eagle standing on its limb, its feet on the row `foot`, just on top of the wood."""
    rows = PERCH[kind]
    wide = len(rows[0])
    T.sprite(TAIL, x + (wide - 2 if flip else 0), foot + 2, EAGLE_INK, flip=flip)
    T.sprite(rows, x - (len(rows[2]) - wide if flip else 0), foot, EAGLE_INK, flip=flip)


def flying(T, kind, x, y, flip=False):
    """An eagle on the wing, the middle of its drawing at (x, y)."""
    rows = FLY[kind]
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, EAGLE_INK, flip=flip)


# ---- what moves

LAP = 96                      # columns the tow travels in a loop, 3 a pose: the 40 px tow has gone in behind the island before its bow comes round again


def bow_at(p, start):
    """The column of the tow's bow at pose p."""
    x = start - 3 * (p % BEATS)
    return x + LAP if x + RAFT + len(BOAT[0]) < 10 else x


def wake(T, x, row):
    """What the tow leaves on the water: its own broken dark image just under it, the boat's paler, and a soft wake on water the stern has crossed, fading behind it. The pieces keep their places on the panel; only their tones change."""
    stern = x + RAFT + len(BOAT[0])
    ok = T.name == T.index('mn_bluff_river')
    shade = T.name == T.index('mn_bluff_shade')
    for r, keep in ((1, 0.0), (2, 0.42), (3, 0.62)):
        here = (YY == row + r) & ok & (vn(XX / 3.2, YY * 5.0, 1.0, 21) >= keep)
        T.step = np.where(here & (XX > x) & (XX < x + RAFT), np.maximum(T.step - 2.2 + 0.5 * r, 1), T.step)
        T.step = np.where(here & (r > 1) & (XX >= x + RAFT) & (XX < stern), np.minimum(T.step + 1.4, 8.5), T.step)
    for r, reach, much in ((-1, 12, 1.2), (0, 17, 1.8), (1, 24, 1.6), (2, 15, 1.0)):
        back = XX - stern
        here = (YY == row + r) & (ok | shade) & (back >= 0) & (vn(XX / 3.6, YY * 3.0, 1.0, 27) > 0.34)
        T.step = np.where(here, np.clip(T.step + whole(much * np.clip(1 - back / reach, 0, 1), 2), 0, 9), T.step)


def ring(T, x, y, age):
    """A ring widening on the still backwater: two unlike open arcs of a flat ellipse, fading as they go."""
    if not 0 <= age < 8:
        return
    a, b = 2.0 + 1.15 * age, 0.8 + 0.42 * age
    much = whole(1.8 * min(1, (age + 1) / 2) * (1 - age / 8.5), 2)
    for c in range(int(-a), int(a) + 1):
        dy = b * math.sqrt(max(0, 1 - (c / a) ** 2))
        for sy, on in ((-1, c < 0.72 * a), (1, -0.5 * a < c)):
            X, Y = x + c, int(math.floor(y + sy * dy + 0.5))
            if on and 0 <= X < N and 0 <= Y < N and T.names[T.name[Y, X]] == 'mn_bluff_river':
                T.step[Y, X] = min(9, T.step[Y, X] + much)


def scene(art, p=0, q=0):
    """The still valley, then what moves: the tow and the rings at pose p, the eagles at pose q of the same 32."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'], ramp='mn_bluff_sky')
    for y, a, b, step in P['cloud']:
        for x in range(a, b + 1):
            T.dot(x, y, 'mn_bluff_cloud', step)
    haze(T, *P['flats'])
    for B in P['bluffs']:
        bluff(T, B, P['water'])
    water(T, P['rows'])
    mirror(T, P['mirror'])
    dashes(T, P['gold'], ('mn_bluff_river', 'mn_bluff_shade'))
    uncross(T)
    x, row = bow_at(p, P['tow'][0]), P['tow'][1]
    wake(T, x, row)
    tow(T, x, row)
    island(T, *P['island'])
    island(T, *P['spit'])
    for x, y, start in P['rings']:
        ring(T, x, y, (p - start) % BEATS)
    for x, y, size, flip, light in P['pads']:
        pad(T, x, y, size, flip, light)
    for x, y, size, flip in P['blooms']:
        bloom(T, x, y, size, flip)
    trunk(T, *P['trunk'])
    for pts, thick, light in P['limbs']:
        limb(T, pts, thick, light)
    kind = [k for at, k in LOOKS if at <= q][-1]
    perched(T, kind, *P['looker'])
    kind, x, y, flip = P['flight'].get(q) or [v for at, v in ((0, ('right', *P['perch'], 0)), (26, ('back', *P['perch'], 0)), (30, ('right', *P['perch'], 0))) if at <= q][-1]
    (perched if kind in PERCH else flying)(T, kind, x, y, flip)
    return T


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.25), (9, 1.25), (17, 2.75), (24, 4.75), (30, 6.75), (36, 8.5)], glow=(12, 34, 16, 1.25, 0.5), water=37,
        cloud=((5, 24, 33, 2.4), (6, 20, 29, 3.4), (17, 18, 24, 4.0), (18, 15, 21, 5.0)),
        flats=(((0, 34.6), (14, 35), (30, 35), (63, 35)), 37, (3.6, 2.4)),
        bluffs=(
            dict(crest=((2, 36.4), (7, 34.8), (9.6, 33), (10.6, 31.4), (11, 28), (13, 27.2), (18, 27), (30, 28.6)), form=((0, 5.4), (12, 4.2), (30, 3.0)), draws=(), size=0, seed=3, rough=0.6, rim=1.0, shade=20, low=2, per=1,
                 ramp='mn_bluff_far', rock=None, trees=()),
            dict(crest=((9, 37), (15, 35.2), (19, 32.4), (21.6, 29.4), (23, 26.4), (23.6, 23.4), (25, 21.2), (28, 19.8), (33, 19.2), (38, 19.8), (44, 21.4), (50, 24)), form=((10, 6.0), (22, 5.4), (30, 4.0), (42, 2.8)), draws=((((31, 26), (25, 37)), 1.8, 2.0),), size=1.5, seed=5, rough=0.7, rim=1.2, shade=34, low=1.6, per=1,
                 ramp='mn_bluff_mid', rock=dict(top=((23, 24), (26, 22.8), (30, 22.2), (36, 22.6)), low=((23, 27), (26, 26), (30, 24.4), (36, 23.4)), faces=((20, 7.0), (25.4, 5.6), (27, 6.8), (31, 5.4), (33, 6.2)), beds=0.9), trees=((31.4, 24, 1.1, 4.4),)),
            dict(crest=((24, 37), (30, 35.4), (35, 32), (38.6, 27.4), (40.6, 22.4), (41.6, 17.4), (43.2, 13.6), (46, 10.6), (50, 8.6), (55, 7.8), (60, 8.2), (64, 9.2)), form=((24, 5.4), (38, 4.8), (48, 3.4), (63, 2.4)),
                 draws=((((50, 20), (46, 28), (38, 37)), 2.0, 2.4), (((61, 17), (59, 27), (53, 37)), 2.2, 2.8)), size=2.3, seed=11, rough=1.0, rim=1.6, shade=58, low=0.6, per=1,
                 ramp='mn_bluff_near', rock=dict(top=((41, 17), (43.4, 14.6), (47, 12.8), (52, 12), (57, 12.2), (63, 13.4)), low=((41, 22.4), (44, 20.6), (47, 18.8), (51, 17), (55, 15.4), (59, 15), (63, 15.4)), faces=((36, 7.4), (45, 5.6), (46.4, 7.0), (50, 5.2), (51.4, 6.6), (56, 5.4), (58, 6.6)), beds=1.2),
                 trees=((49.4, 18, 1.9, 3.8), (55.6, 13.2, 1.9, 4.0), (46, 13.4, 1.3, 4.8), (61, 12.8, 1.5, 3.4), (44, 21, 1.4, 4.4))),
        ),
        rows=[(37, 8.5), (39, 8.0), (42, 7.0), (46, 5.8), (50, 5.0), (54, 4.0), (58, 3.0), (63, 1.8)],
        mirror=tuple((y, a, b, s) for y, a, b, s in ((37, 24, 63, 2.5), (38, 26, 63, 2.5), (39, 31, 63, 3.0), (40, 36, 63, 3.0), (41, 41, 60, 3.5), (42, 46, 63, 4.0), (43, 50, 58, 4.5), (44, 55, 63, 5.0), (40, 28, 32, 5.0), (41, 33, 37, 5.0))),
        gold=((39, 15, 24, 9.5), (41, 17, 27, 9.0), (43, 15, 22, 8.5), (47, 17, 25, 7.5), (49, 20, 27, 7.0), (53, 17, 26, 6.0), (56, 22, 29, 5.0)),
        tow=(18, 46), island=(((0, 36.6), (3, 35.2), (7, 35.6), (9, 36.6), (12, 36.4), (14, 38.4), (16, 41), (17.4, 43.4), (20, 45), (23, 46.4)), 47, 'mn_bluff_near', (3.8, 2.0)), spit=(((46, 53), (50, 51.6), (54, 50), (58, 49.4), (63, 48.6)), 53, 'mn_bluff_near', (4.6, 2.4), 9),
        pads=((53, 56, 4, 0, -0.6), (59, 57, 5, 1, -0.4), (26, 58, 4, 1, -0.6), (44, 59, 5, 0, -0.2), (51, 61, 7, 1, 0), (31, 61, 6, 0, 0), (59, 62, 6, 0, 0), (38, 63, 7, 0, 0.2), (22, 63, 6, 1, 0.2), (47, 64, 5, 0, 0.2)),
        blooms=((53, 59, 5, 0), (33, 59, 4, 1)),
        trunk=(((8, 10), (6.8, 22), (6.2, 34), (4.6, 47), (4, 64)), (2, 5)),
        limbs=((((6, 34), (9, 31), (12, 27), (16, 27), (17, 26), (20, 21)), 6, 0), (((5, 25), (3, 22), (0, 17)), 3, -0.6), (((7, 21), (9, 18), (11, 15), (15, 15), (17, 11)), 4, 0), (((4, 43), (1, 39), (0, 36)), 2, -0.8)),
        rings=((43, 58, 3), (30, 59, 20)),
        looker=(10, 14), perch=(11, 26),
        flight={9: ('lean', 11, 26, 0), 10: ('open', 14, 22, 0), 11: ('open', 16, 22, 0), 12: ('drop', 19, 27, 0), 13: ('drop', 24, 33, 0), 14: ('glide2', 30, 40, 0), 15: ('glide', 36, 46, 0), 16: ('glide', 43, 49, 0), 17: ('glide2', 50, 50, 0), 18: ('turn', 53, 52, 0),
                19: ('glide', 48, 53, 1), 20: ('glide', 41, 53, 1), 21: ('glide2', 34, 52, 1), 22: ('rise', 28, 47, 1), 23: ('rise', 24, 40, 1), 24: ('rise', 21, 32, 1), 25: ('flare', 17, 23, 1)}),
    False: dict(
        sky=[(0, 1.0), (4, 1.625), (16, 2.5), (24, 3.75), (29, 5.0), (35, 7.0), (42, 8.5)], glow=(21, 40, 12, 0.75, 0.6), water=43,
        cloud=((30, 22, 28, 6.5), (31, 19, 24, 7.5)),
        flats=(((0, 40.6), (14, 41), (30, 41), (63, 41)), 43, (3.6, 2.4)),
        bluffs=(
            dict(crest=((-2, 30.6), (4, 29.8), (9, 30.4), (11, 31.4), (14, 32), (15.4, 33.6), (18, 35), (20, 37.4), (23, 39.4), (26, 41.4), (29, 42.6)), form=((0, 2.6), (10, 3.2), (14, 4.2), (24, 5.0)), draws=((((10, 33), (7, 43)), 1.2, 2.2),), size=0, seed=3, rough=0.9, rim=0.8, shade=26, low=2, per=1,
                 ramp='mn_bluff_far', rock=None, trees=()),
            dict(crest=((13, 43), (18, 41.6), (22, 39), (24.8, 35.6), (26, 33), (27.6, 31.2), (30, 30), (35, 29.6), (40, 30.2), (46, 31.6), (52, 34)), form=((14, 6.0), (25, 5.4), (33, 4.0), (45, 2.8)), draws=((((34, 35), (29, 43)), 1.8, 2.0),), size=1.5, seed=5, rough=0.5, rim=1.2, shade=37, low=1.6, per=1,
                 ramp='mn_bluff_mid', rock=dict(top=((26, 33.6), (29, 32.2), (33, 31.8), (39, 32.4)), low=((26, 36.4), (29, 35.4), (33, 34), (39, 33.2)), faces=((20, 7.0), (28.4, 5.6), (30, 6.8), (34, 5.4), (36, 6.2)), beds=0.9), trees=((34.4, 33.6, 1.1, 4.4),)),
            dict(crest=((25, 43), (32, 41.2), (38, 38), (43, 33.4), (46.6, 29), (49.4, 24.4), (50.6, 20), (52, 16.6), (54.4, 14), (58, 12.4), (64, 12.2)), form=((26, 5.4), (44, 4.8), (54, 3.4), (63, 2.6)),
                 draws=((((56, 25), (51, 34), (43, 43)), 2.0, 2.4), (((63, 24), (61, 33), (56, 43)), 2.2, 2.8)), size=2.3, seed=11, rough=0.9, rim=1.6, shade=62, low=0.6, per=1,
                 ramp='mn_bluff_near', rock=dict(top=((49.6, 21.4), (52, 18.6), (55, 16.6), (59, 15.6), (64, 15.6)), low=((49.6, 26), (52, 24.6), (55, 22.8), (59, 20.4), (64, 19.4)), faces=((44, 7.4), (53.4, 5.6), (55, 7.0), (58.4, 5.2), (59.6, 6.6)), beds=1.2),
                 trees=((57.4, 21.8, 1.7, 3.8), (62.6, 16, 1.7, 4.0), (54, 17.2, 1.2, 4.8), (52, 25.4, 1.4, 4.4))),
        ),
        rows=[(43, 6.8), (45, 6.4), (47, 5.8), (50, 4.8), (53, 4.0), (56, 3.4), (59, 2.5), (63, 1.5)],
        mirror=tuple((y, a, b, s) for y, a, b, s in ((43, 28, 63, 2.5), (44, 30, 63, 2.5), (45, 35, 63, 3.0), (46, 40, 63, 3.0), (47, 46, 61, 3.5), (48, 51, 63, 4.5), (46, 32, 36, 5.0), (47, 37, 41, 5.0))),
        gold=((45, 18, 27, 9.5), (47, 20, 30, 9.0), (49, 17, 24, 8.0), (52, 20, 28, 7.0), (54, 25, 31, 6.5), (57, 18, 25, 5.5)),
        tow=(18, 51), island=(((0, 41.6), (3, 40.4), (7, 41), (9, 41.8), (12, 41.6), (14, 43.4), (16, 46), (17.4, 48.4), (20, 50), (23, 51.4)), 52, 'mn_bluff_near', (3.8, 2.0)), spit=(((49, 57), (52, 55.8), (56, 54.6), (60, 54), (63, 53.6)), 57, 'mn_bluff_near', (4.6, 2.4), 9),
        pads=((57, 59, 4, 0, -0.6), (27, 60, 4, 1, -0.6), (46, 60, 5, 0, -0.2), (52, 62, 7, 1, 0), (32, 62, 6, 0, 0), (60, 63, 6, 0, 0), (39, 64, 7, 0, 0.2), (22, 64, 6, 1, 0.2)),
        blooms=((54, 60, 5, 0), (34, 60, 4, 1)),
        trunk=(((6, 16), (5.4, 26), (5, 38), (4, 50), (3.6, 64)), (2, 5)),
        limbs=((((5, 45), (8, 42), (11, 41), (15, 41), (17, 38), (18, 35)), 6, 0), (((4, 30), (2, 27), (0, 23)), 2, -0.6), (((5, 33), (8, 30.4), (9, 28), (10, 25)), 2, 0)),
        rings=((44, 60, 3), (31, 60, 20)),
        looker=(3, 15), perch=(10, 40),
        flight={9: ('lean', 10, 40, 0), 10: ('open', 14, 36, 0), 11: ('open', 16, 35, 0), 12: ('drop', 20, 38, 0), 13: ('drop', 25, 42, 0), 14: ('glide2', 30, 47, 0), 15: ('glide', 36, 51, 0), 16: ('glide', 42, 54, 0), 17: ('glide2', 48, 54, 0), 18: ('turn', 51, 54, 0),
                19: ('glide', 46, 54, 1), 20: ('glide', 40, 54, 1), 21: ('glide2', 34, 53, 1), 22: ('rise', 29, 51, 1), 23: ('rise', 25, 46, 1), 24: ('rise', 21, 40, 1), 25: ('flare', 17, 36, 1)}),
}
# which way the eagle on the top limb looks: (first pose, head)
LOOKS = ((0, 'right'), (5, 'away'), (6, 'back'), (12, 'away'), (13, 'right'), (27, 'away'), (28, 'back'), (30, 'away'), (31, 'right'))



def frame_at(p, art, q=None):
    im = np.zeros((N, N, 3))
    scene(art, p, p if q is None else q).lay(im)
    return im


_CACHE = {}


def film(art):
    """The loop's frames. The tow steps on the beat's first two frames, the eagles a frame later, so that the two never all change at once."""
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, beat((k - 1) % FRAMES)), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('mn_bluff_sky', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
