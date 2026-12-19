"""Wild Rice Lake: tall gold-green wild rice fills a quiet Minnesota lake at sunrise, and four wood ducks rise from its open channel.

The picture: late August, a low sun behind the pines on the left. Wild rice stands in the water in broad beds on both sides of a narrow channel that winds away to a low pine shore: large tufts in front with loose, open, drooping heads on slim stems of unlike height and lean, finer and paler ranks behind. The water holds the sunrise from butter and rose under the shore to lake blue in front, with a few lily pads at the edges and thin mist over the far channel. The ducks are two drakes (green crested head with white lines, chestnut breast, buff flank) and two grey-brown hens with a white eye ring.

The scale: (row - water) / eye gives the pixels to the metre at a row: 19 to 24 where the two nearest ducks float, 13 to 15 where the two farther ones do, about 25 at the feet of the front tufts. All four ducks share one set of sprites, 10 to 12 px from bill to tail, true for a bird of half a metre at the nearest two and about 1.6 times life at the farther two, where a true duck would be 6 or 7 px and lose its markings. The front tufts stand 1.2 to 2.1 m above the water; the middle ranks are kept near 1 m so that the channel stays open to the eye.

The story, one a loop: the ducks swim in the channel, the first lifts its head, they run, take off one after another and fly out over the rice on the right; rings spread and fade; a soft breath of wind crosses the rice from the left and the mist thins; then, when all have gone, they swim out again from behind the rice on the left to where they were. Rice, mist and wind take the poses of the shared three-frame beat; each duck takes the same beat a frame or two later than another (P['phase']), so that the four never all move in one step. The loop opens at START, with the ducks on the wing.

The face: plain sky for the clock and date; nothing changes at columns 10 to 54 above row 28, so its ducks climb less steeply and leave on the right below that row.

The ramps and the helpers from beat to along are the series' own, as the opener has them; the ramps mn_rice_pine, mn_rice_far, mn_rice_shade and mn_rice_drake are this picture's.
"""
import copy
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wild-rice-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Wild Rice Lake", "category": "nature",
        "description": "Wood ducks rise from a narrow channel between tall beds of wild rice on a quiet Minnesota lake at sunrise, mist low on the water. #minnesota #woodduck #pixelart"}
TEXT = ('#083426', '#6A1E0C')         # the series' dark pair, for pale skies

# The series' ramps, as the opener has them, then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # misty sunrise: hazy blue (0-1), lilac blue (2-3), shell pink (4-5), peach (6-7), butter (8-10)
    'mn_sunrise': pk.make_ramp(['#7E9EDA', '#AEB4E2', '#E2BED0', '#FBCCB4', '#FFE0B2', '#FFF4D6']),
    # a lake like glass at dawn: slate navy (0-1), blue (2-3), lilac (4-5), rose (6-7), peach (8), pale butter (9-10)
    'mn_glass': pk.make_ramp(['#1B2F5E', '#40609C', '#8494C8', '#D2ACC2', '#FBD0AC', '#FFF0CC']),
    # wild rice: teal (0-1), reed green (2-3), green gold (4-5), straw gold (6-8), pale gold (9-10)
    'mn_rice': pk.make_ramp(['#1E4650', '#4A7044', '#8E9A40', '#CEB44C', '#F6D87C', '#FFF4C6']),
    # lily pads: deep teal (0-1), pad green (2-4), fresh green (5-6), sheen (7-8), pale (9-10)
    'mn_lily': pk.make_ramp(['#0E3C50', '#1C6450', '#3A9256', '#80BE70', '#C6E4AC', '#F8FCDC']),
    # wood duck's crest, green and bronze sheen: ink violet (0-1), deep green (2-3), duck green (4-6), pale (7-10)
    'mn_duck': pk.make_ramp(['#1A1440', '#123F50', '#1E7C5C', '#62B878', '#C0E4AC', '#FFFBE0']),
    # eagle, duck's breast, brown feathers: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8), white head (9-10)
    'mn_eagle': pk.make_ramp(['#1A1230', '#3E2A3C', '#6C4A44', '#A47A5A', '#E2C49C', '#FFFCF0']),
    # grey-brown chick, squirrel grey, moth: ink (0-1), brown slate (2-3), grey brown (4-5), dove (6-7), pale (8-10)
    'mn_chick': pk.make_ramp(['#1E1E38', '#443E50', '#746A72', '#A89C98', '#D8CCBC', '#FFF6E6']),
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # ---- this picture's own
    # far pines in mist: deep blue green (0-1), slate green (2-3), slate lilac (4-5), rose haze (6-8), warm mist (9-10)
    'mn_rice_pine': pk.make_ramp(['#173A4C', '#2C5660', '#5F7C90', '#A79CB4', '#E4BCC0', '#FBDCC8']),
    # far beds in mist: blue green (0-1), sage (2-3), green gold (4-5), straw (6-7), rose cream (8-10)
    'mn_rice_far': pk.make_ramp(['#3E6A72', '#6E8C6A', '#A8A45E', '#DABA74', '#F6D6A4', '#FFE8CE']),
    # the beds' own shade and mirror in the water: ink blue (0-1), deep teal (2-3), blue green (4-5), sage (6-7), pale (8-10)
    'mn_rice_shade': pk.make_ramp(['#1C3A5C', '#28566A', '#3F7470', '#6E9478', '#B0BC8C', '#F0E4B4']),
    # a drake's breast and flank: plum (0-1), chestnut (2-3), russet (4-5), buff (6-8), cream (9-10)
    'mn_rice_drake': pk.make_ramp(['#2A1430', '#6A2832', '#9C5038', '#D4A46C', '#F2DCAC', '#FFF6DC']),
})
FINE = ('mn_sunrise', 'mn_glass', 'mn_rice_far', 'mn_rice_pine')          # ramps laid in quarter steps; the others in half steps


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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the still picture

def sky(T, stops, sun, reach=22.0):
    """The sunrise: stops of (row, step), warmer round the low sun at (column, row)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    s = s + 1.5 * np.exp(-((XX - sun[0]) / reach) ** 2 - ((YY - sun[1]) / 8.0) ** 2)
    T.put(YY < N, 'mn_sunrise', whole(np.clip(s, 0, 9.5), 4))
    T.put(np.hypot(XX - sun[0] - 0.5, YY - sun[1] + 0.5) < 3.1, 'mn_sunrise', 10)          # an even disc: a top of two pixels is a pyramid


def streaks(T, bars):
    """Thin level clouds by hand: (row, first column, last column, steps added)."""
    for y, a, b, up in bars:
        T.step[y, max(a, 0):b + 1] += up


def pines(T, crest, water):
    """The low far shore: hand-laid (first column, row) steps of a dark wood, paler toward its foot, where the mist begins."""
    at = [c for c, _ in crest]
    top = np.array([r for _, r in crest], float)[np.clip(np.searchsorted(at, XX, side='right') - 1, 0, len(at) - 1)]
    on = (YY >= top) & (YY < water)
    T.put(on, 'mn_rice_pine', whole(1.4 + 0.5 * (vn(XX, YY * 1.5, 2.6, 4) > 0.6) + 2.2 * np.clip((YY - water + 2.5) / 2.0, 0, 1), 2))


def open_water(P):
    """(XX by YY) how far inside the channel each place on the lake's surface is, in pixels; below 0 the rice stands."""
    ys, mid, half = zip(*P['channel'])
    m, h = curve(list(zip(ys, mid)), YY), np.interp(YY, ys, half)
    rag = (vn(XX, YY * 1.4, 2.6, 21) - 0.5) * np.clip((YY - P['water']) / 9, 0.1, 1) * 3.0
    return h - np.abs(XX - m) + rag


def lake(T, P):
    """Glassy water: the sunrise turned over, gold far off and blue-lilac near us, in broad bands with ragged ends."""
    h = P['water']
    at = YY + 3.4 * (vn(XX / 7.0, YY * 1.3, 1.0, 4) - 0.5) * np.clip((YY - h) / 8, 0, 1)
    T.put(YY >= h, 'mn_glass', whole(np.interp(at, *zip(*P['rows'])), 1))


def gold_path(T, P):
    """The sun's path and the still light on the water, by hand: (row, first column, last column, step)."""
    for y, a, b, step in P['path'] + P['glints']:
        for x in range(a, b + 1):
            if T.name[y, x] == T.index('mn_glass'):
                T.dot(x, y, 'mn_glass', step)


def bed(T, P, gap, ranks):
    """The broad beds, in ranks from far to near: each stem outside the channel stands in the water on its rank's row, dark and blue-green below, straw at its nodding head; loose clumps of unlike height, thinning to single stems at the channel's edge, where water shows between them."""
    h, eye = P['water'], P['eye']
    for f in ranks:
        k = f % 13
        far = float(np.clip(1 - (f - h) / 13.0, 0, 1))
        for x in range(-1, N):
            c = min(max(x, 0), N - 1)
            row = f + int(round((1 - far) * 2.4 * (float(vn(x, f, 4.0, 11)) - 0.5) * 2))
            edge = gap[min(row, N - 1), c] + (min(row, N - 1) - row) * 0.35
            rnd = [float(_hash(float(x), float(f), i)) for i in (5, 6, 7)]
            if edge > 0 or rnd[0] < (1 - far) * (0.12 + 0.5 * np.clip(1 + edge / 3.0, 0, 1)):
                continue
            clump = float(vn(x + 5.3 * k, 3.0 * k, 3.6, 8))
            n = max(1, int(round((f - h) / eye * P['tall'] * (0.72 + 0.42 * clump + (0.2 + 0.3 * (f > 33)) * (rnd[1] - 0.5)))))
            ear = max(1, int(round(n * 0.26)))
            lit = P['lit'] - 2.0 * np.clip((f - 43) / 12, 0, 1) + 2.6 * clump + 1.2 * (rnd[2] - 0.5)
            for j in range(n):
                top = n - 1 - j
                if top < ear:
                    s, xx = lit + 0.8 * (top == 0) - 1.2 * (top == ear - 1), x + (top < ear / 2) * (n > 8)
                else:
                    s, xx = 0.6 + (2.9 - 1.3 * (f > 50)) * (j / max(n - ear, 1)) ** 1.5 + 0.8 * (rnd[2] > 0.72), x
                if far > 0.35:
                    T.dot(xx, row - j, 'mn_rice_far', whole(1.6 + 0.45 * s + 2.4 * far, 2))
                else:
                    T.dot(xx, row - j, 'mn_rice', whole(s + 1.6 * far, 1))


def mirror(T, P, gap):
    """The beds turned over in the channel's edge: green-blue shade below each foot, ragged, in broken level pieces, never right across."""
    glass = T.index('mn_glass')
    for x in range(N):
        run = 99
        for y in range(P['water'] + 2, N):
            if T.name[y, x] != glass:
                run = 0
                continue
            run += 1
            deep = (y - P['water']) * 0.15 * (0.5 + float(vn(x, y * 0.4, 2.2, 31)))
            if run <= deep and float(vn(x / 2.6, y * 1.1, 1.0, 33)) > 0.30:
                T.dot(x, y, 'mn_rice_shade', 3.4 - 1.6 * run / max(deep, 1) + 0.8 * (y % 2))


# a panicle of wild rice, pixel by pixel from where it leaves the stem: (columns downwind, rows up, tone). The top is a slim upright spike that nods, the lower branches spread and droop.
HEADS = {
    'big': ((0, 0, 5), (0, 1, 6), (-1, 1, 4), (1, 1, 7), (2, 0, 6), (3, -1, 5), (0, 2, 7), (-1, 3, 6), (-2, 2, 5), (-3, 1, 4), (0, 3, 6), (1, 3, 8), (2, 2, 7), (3, 2, 6), (4, 1, 5), (0, 4, 7), (1, 5, 8), (-1, 5, 6), (2, 5, 7), (3, 4, 7), (4, 3, 5), (1, 6, 8), (1, 7, 7), (2, 8, 8), (2, 9, 7), (3, 10, 8), (4, 11, 7)),
    'mid': ((0, 0, 5), (0, 1, 6), (1, 1, 7), (2, 0, 5), (-1, 2, 5), (-2, 1, 4), (0, 2, 7), (0, 3, 7), (1, 4, 8), (2, 3, 6), (3, 2, 5), (1, 5, 7), (2, 6, 8), (3, 7, 7)),
    'small': ((0, 0, 5), (0, 1, 7), (1, 1, 6), (-1, 1, 4), (0, 2, 7), (1, 3, 8), (2, 2, 5), (1, 4, 7)),
}


def plant(T, x, foot, tall, lean, head='mid', leaves=(), sway=0, light=0.0):
    """One stem of rice standing in the water: foot on the row `foot`, its top `lean` columns over; head: a key of HEADS or None; leaves: (rows up the stem, columns out, rows up at the bend, rows up at the tip), long and narrow, arching over. sway: whole columns the top is pushed by the breath of wind."""
    way = 1 if lean >= 0 else -1
    at = lambda j: x + math.floor(lean * (j / tall) ** 1.8 + sway * (j / tall) ** 1.6 + 0.5)
    for j in range(tall):
        T.dot(at(j), foot - j, 'mn_rice', 1.0 + 3.6 * min(1, j / (0.7 * tall)) + light)
    for up, out, bend, tip in leaves:
        push = sway * (up / tall)
        for i, (c, r) in enumerate(along([(0, up), (out * 0.45, up + bend), (out + (sway if abs(out) > 3 else 0), up + tip)], 14)):
            T.dot(math.floor(at(up) + c + push * 0 + 0.5), foot - math.floor(r + 0.5), 'mn_rice', (3.4 if (out > 0) else 5.0) + 1.0 * (i > 8) - 1.4 * (i > 22) + light)
    if head:
        for c, r, tone in HEADS[head]:
            T.dot(at(tall - 1) + way * c, foot - tall + 1 - r, 'mn_rice', tone + 0.6 * (c * way < 0) + light)


def specks(T):
    """Tidy the still picture: single strands of mirrored shade in the open water go back to the water's own tone, single pixels of water inside the beds to the stem on their left, and single dark pixels there to the tone of the stems beside them."""
    glass, shade, rice, far = (T.index(n) for n in ('mn_glass', 'mn_rice_shade', 'mn_rice', 'mn_rice_far'))
    for y in range(1, N - 1):
        for x in range(1, N - 1):
            near = T.name[y, x - 1], T.name[y, x + 1], T.name[y - 1, x]
            if T.name[y, x] != glass and near[0] == near[1] == glass and (near[2] == glass or T.name[y, x] == shade):
                T.dot(x, y, 'mn_glass', T.step[y, x - 1])
            elif T.name[y, x] not in (rice, far) and all(n in (rice, far) for n in near):
                T.dot(x, y, T.names[near[0]], T.step[y, x - 1])
            elif near == (rice,) * 3 and (T.name[y, x] != rice or T.step[y, x] < min(T.step[y, x - 1], T.step[y, x + 1]) - 1.4) and T.step[y, x - 1] > 1.8:
                T.dot(x, y, 'mn_rice', min(T.step[y, x - 1], T.step[y, x + 1]) - 0.5)


def pad(T, x, y, half):
    """A lily pad lying flat: a level leaf with a notch toward us, a pale far edge and a dark row under it."""
    for c in range(-half, half + 1):
        T.dot(x + c, y + 1, 'mn_rice_shade', 1.0)
    for c in range(-half, half + 1):
        if c != half // 2:
            T.dot(x + c, y, 'mn_lily', 4.0 if c < half // 2 else 3.2)
    for c in range(1 - half, half):
        T.dot(x + c, y - 1, 'mn_lily', 6.6 if c < 0 else 5.4)


# ---- the wood ducks, facing right

DUCK = {
    'swim': ['.....GGG...',
             '....GWleG..',
             '...GGGWwrR.',
             '...KnGWwC..',
             'nn.nnnCCCC.',
             '.nnbbbWCCC.',
             '..bbbbWCC..'],
    'hen': ['.....GGG...',
            '....GGleG..',
            '....GGGwrR.',
            '.....GGwC..',
            'nn.nnnCCCC.',
            '.nnbbbCCCC.',
            '..bbbbbCC..'],
    'look': ['......GGG..',
             '.....GleG..',
             '....GGWwrR.',
             '....K.Ww...',
             '......CC...',
             'nn.nnnCCC..',
             '.nnbbbWCCC.',
             '..bbbbWCC..'],
    'run': ['..NN........',
            '..NNN.F.....',
            '...NNNFF.GG.',
            '...sNNNFGWlk',
            '....sNNNGGwR',
            '.....NNNCCw.',
            '...nbbbCCC..',
            '..nbbbbCC...',
            '.nnbbbb.....',
            'nn..o.o.....'],
    'up': ['..NN........',
           '..NNN.F.....',
           '...NNNFF.GG.',
           '...sNNNFGWlk',
           '....sNNNGGwR',
           '.....NNNCCw.',
           '...nbbbCCC..',
           '..nbbbbCC...',
           'nnnbbb......',
           '.n..........'],
    'half': ['..........GG.',
             'NNN......GWlk',
             '.NNNNN..GGGwR',
             '..sNNNNNNCCw.',
             '....ssNNNCC..',
             '....nbbbCCC..',
             '..nnbbbbC....',
             '.nnn.........'],
    'down': ['.........GG.',
             '........GWlk',
             '.......GGGwR',
             '..nnnnnnCCw.',
             '.nnbbNNNNC..',
             'nn.bbNNNNF..',
             '.....sNNNF..',
             '......NNN...',
             '.......NN...'],
}
DRAKE = dict(G=('mn_duck', 2.4), l=('mn_duck', 4.6), k=('mn_duck', 2.4), K=('mn_duck', 0.8), W=('mn_loon', 9.4), w=('mn_loon', 9.0), e=('mn_red_cloth', 4.0), r=('mn_red_cloth', 5.0), R=('mn_red_cloth', 6.4),
             C=('mn_rice_drake', 2.6), b=('mn_rice_drake', 7.4), n=('mn_loon', 1.7), N=('mn_loon', 2.8), s=('mn_glass', 2.0), F=('mn_loon', 3.8), o=('mn_rice_drake', 5.6))
HEN = dict(G=('mn_chick', 2.8), l=('mn_chick', 9.4), k=('mn_chick', 0.8), K=('mn_chick', 2.0), W=('mn_chick', 3.6), w=('mn_chick', 5.6), e=('mn_chick', 0.6), r=('mn_chick', 1.2), R=('mn_chick', 1.6),
           C=('mn_eagle', 4.2), b=('mn_eagle', 5.8), n=('mn_eagle', 1.8), N=('mn_eagle', 3.1), s=('mn_glass', 2.0), F=('mn_eagle', 4.2), o=('mn_rice_drake', 5.6))


def duck(T, kind, x, foot, hen=False, light=0.0):
    """A wood duck, its sprite's left edge at the column x and its lowest row on `foot`: green, chestnut and buff for a drake, grey-brown with a white eye ring for a hen."""
    T.sprite(DUCK['hen' if hen and kind == 'swim' else kind], x, foot, HEN if hen else DRAKE, light=light)


# ---- what the ducks do, pose by pose

FLIGHT = (('run', 2, 0), ('run', 5, 1), ('up', 7, 4), ('half', 10, 9), ('down', 13, 14), ('half', 16, 19), ('up', 19, 24), ('half', 22, 29), ('down', 25, 34), ('half', 28, 39), ('up', 32, 44), ('half', 36, 49), ('down', 40, 54))
SWIM = (-27, -24, -21, -18, -15, -12, -10, -8, -6, -4, -2, -1)          # columns short of its place, pose by pose, as a duck swims out from behind the rice


def duck_at(D, p):
    """Where a duck of P['ducks'] is at the pose p: (kind, left edge, lowest row) or None while it is away. Its part: take off at the pose `go`, climb away, and from the pose `back` swim out of the rice again to where it was."""
    x, foot, go, back, _, rise, look, speed = D
    t = (p - go) % BEATS
    if t < len(FLIGHT):
        kind, dx, up = FLIGHT[t]
        return kind, x + math.floor(dx * speed + 0.5), foot - math.floor(up * rise + 0.5)
    t = (p - back) % BEATS
    if t >= (go - back) % BEATS:
        return None
    short = SWIM[t] if t < len(SWIM) else 0
    return 'look' if (p - look[0]) % BEATS < look[1] else 'swim', x + short, foot


def swimmer(T, D, p):
    """A swimming duck with its dark broken image and a small wake, drawn only once 5 columns of it are clear of the rice."""
    at = duck_at(D, p)
    if not at or at[0] not in ('swim', 'look') or at[1] + 11 < D[4][1] + 5:
        return
    kind, x, foot = at
    glass = T.index('mn_glass')
    for c, r, up in [(c, 1, -1.6) for c in range(1, 10)] + [(c, 2, -0.8) for c in (2, 3, 4, 6, 7)] + ([(-1 - c, 0, 1.4) for c in range(3)] + [(-3 - c, 1, 1.0) for c in range(3)] if x < D[0] else []):
        if 0 <= x + c < N and foot + r < N and T.name[foot + r, x + c] == glass:
            T.dot(x + c, foot + r, 'mn_glass', T.step[foot + r, x + c] + up)
    duck(T, kind, x, foot, D[4][0])


def rings(T, D, p):
    """What a take-off leaves on the water: two open arcs, the near one longer and brighter, that spread and fade."""
    glass, x, foot, t = T.index('mn_glass'), D[0], D[1], (p - D[2] - 2) % BEATS
    if t > 9:
        return
    a, cx = 2.0 + 1.1 * t, x + 6
    for c in range(-int(a), int(a) + 1):
        h = 0.42 * a * math.sqrt(max(0.0, 1 - (c / a) ** 2))
        for side, left, right in ((1, -0.82, 0.70), (-1, -0.45, 0.80)):
            xx, yy = cx + c, math.floor(foot + side * h + 0.5)
            if left * a <= c <= right * a and 0 <= xx < N and 0 <= yy < N and T.name[yy, xx] == glass:
                T.dot(xx, yy, 'mn_glass', T.step[yy, xx] + (1.9 if side > 0 else 1.3) * (1 - t / 10.5))


SPLASH = {1: ((-1, 0), (-2, -1), (-4, 0), (-3, 0)), 2: ((0, 0), (1, 0), (-2, -2), (0, -2)), 3: ((3, 0), (4, 0), (2, -2), (5, -1)), 4: ((5, -1), (6, -3))}          # pose after take-off: drops and broken water (columns, rows), only where the duck has been gone for a pose


def flier(T, D, p):
    """A running or flying duck, with the drops it throws up behind."""
    at = duck_at(D, p)
    t = (p - D[2]) % BEATS
    for c, r in SPLASH.get(t, ()):
        if D[0] + c < N and T.name[D[1] + r, D[0] + c] == T.index('mn_glass'):
            T.dot(D[0] + c, D[1] + r, 'mn_glass', 9.6 if r else 8.0)
    if at and at[0] not in ('swim', 'look') and at[1] <= N - 4 and at[2] >= 3:          # no lone scrap of a wing at the panel's edge
        duck(T, at[0], at[1], at[2], D[4][0])


PLAN = {
    True: dict(
        water=19, eye=1.8, tall=1.0, lit=4.3, ranks=(20, 21, 22, 23, 25, 27, 30, 34, 39), front=(46, 54, 64, 76), sun=(21, 14),
        sky=[(0, 0.0), (6, 0.8), (11, 2.6), (15, 5.0), (19, 7.8)], streaks=((4, 27, 47, 0.8), (5, 33, 60, 0.8), (9, 0, 9, 1.0), (8, 46, 63, 0.8)),
        crest=((0, 14), (4, 13), (9, 14), (13, 15), (17, 16), (26, 16), (29, 15), (33, 16), (39, 15), (42, 14), (46, 15), (50, 14), (52, 13), (57, 14), (61, 13)),
        rows=[(19, 9.0), (23, 8.0), (28, 7.0), (34, 6.0), (42, 4.4), (52, 2.8), (63, 1.6)],
        channel=((19, 22, 9), (21, 24, 6), (24, 31, 4), (27, 35, 4), (31, 34, 6), (36, 30, 9), (42, 31, 13), (50, 34, 16), (56, 36, 18), (63, 38, 20)),
        path=((20, 19, 24, 9.6), (22, 24, 31, 9.4)),
        glints=((30, 31, 37, 8), (33, 26, 30, 7), (36, 33, 38, 7), (38, 24, 28, 6), (41, 36, 44, 6), (44, 22, 27, 6), (47, 41, 47, 5), (49, 24, 30, 5), (53, 33, 40, 5), (58, 26, 31, 4), (60, 40, 49, 4)),
        pads=((47, 60, 3), (42, 62, 2), (24, 59, 2), (28, 62, 3)),
        near=((2, 63, 46, 3, 'big', ((12, 8, 9, 3), (22, -6, 8, 2))), (9, 66, 34, -3, 'mid', ((10, -6, 7, 2), (18, 7, 7, 0))), (12, 65, 45, 5, 'big', ((8, 9, 10, 2), (22, -8, 9, 3), (27, 7, 6, 1))),
              (6, 64, 52, 2, 'big', ((16, 8, 8, 2), (30, -5, 6, 2))), (17, 66, 27, 4, 'mid', ((8, 8, 8, 1), (14, -5, 6, 1))),
              (61, 64, 33, -3, 'big', ((10, -8, 9, 2), (18, 5, 6, 2))), (57, 66, 27, -3, 'mid', ((16, -5, 4, 0), (12, 5, 6, 1))), (63, 66, 20, 1, 'mid', ())),
        # (left edge, waterline, the pose it takes off, the pose it starts back, (a hen, the rice's edge), how steeply it climbs, (pose, poses) with its head up, how fast it goes along)
        phase=(0, 1, 2, 0), ducks=((29, 46, 25, 12, (False, 18), 1.15, (22, 2), 1.0), (21, 42, 28, 14, (True, 20), 1.07, (0, 0), 1.0), (21, 53, 29, 15, (False, 23), 0.97, (0, 0), 1.0), (35, 56, 31, 12, (True, 20), 0.95, (0, 0), 1.0)),
        mist=((28, 20, 30, 1.8, 1.6), (4, 26, 17, 1.7, 1.6), (54, 28, 20, 2.0, 1.6), (34, 31, 12, 1.6, 1.4), (29, 37, 14, 1.5, 1.2)),
    ),
    False: dict(
        water=28, eye=1.35, tall=0.78, lit=2.4, ranks=(29, 30, 31, 32, 34, 36, 39, 43), front=(48, 55, 64, 75), sun=(11, 24),
        sky=[(0, 0.5), (12, 0.75), (19, 1.75), (24, 4.5), (28, 7.8)], streaks=((2, 20, 40, 0.5), (25, 24, 44, 0.8), (14, 56, 63, 0.8), (17, 50, 60, 0.8)),
        crest=((0, 24), (4, 23), (8, 24), (14, 25), (26, 26), (31, 25), (38, 26), (43, 25), (50, 25), (52, 24), (56, 23), (61, 24)),
        rows=[(28, 8.8), (31, 7.4), (35, 6.3), (40, 5.0), (46, 3.2), (54, 1.8), (63, 1.0)],
        channel=((28, 14, 9), (30, 17, 6), (33, 26, 5), (36, 33, 5), (40, 32, 8), (46, 31, 13), (52, 34, 16), (57, 36, 18), (63, 38, 20)),
        path=((29, 9, 15, 9.6), (31, 15, 22, 9.4)),
        glints=((37, 30, 36, 8), (40, 26, 30, 7), (42, 34, 39, 7), (44, 22, 26, 6), (47, 36, 43, 6), (50, 23, 28, 5), (55, 33, 40, 5), (60, 26, 31, 4), (61, 40, 49, 4)),
        pads=((53, 61, 2), (22, 63, 2), (29, 63, 2)),
        near=((2, 63, 46, 2, 'big', ((12, 8, 9, 3), (22, -6, 8, 2))), (9, 66, 29, -3, 'mid', ((10, -6, 7, 2), (18, 7, 7, 0))), (4, 64, 30, 0, 'big', ((16, 8, 8, 2), (26, -5, 5, 1))), (13, 65, 24, 4, 'mid', ((8, 9, 10, 2), (17, -8, 8, 2))),
              (61, 64, 38, -2, 'big', ((10, -8, 9, 2), (18, 5, 6, 2))), (57, 66, 25, -2, 'mid', ((15, -5, 4, 0), (11, 5, 6, 1))), (63, 66, 24, 1, 'mid', ()), (17, 66, 16, 3, 'mid', ()), (59, 66, 18, 2, 'big', ()), (7, 66, 17, -1, 'big', ())),
        phase=(2, 0, 1, 0), ducks=((33, 47, 27, 12, (False, 18), 0.38, (24, 2), 1.15), (20, 45, 28, 14, (True, 20), 0.27, (0, 0), 1.15), (21, 55, 32, 15, (False, 23), 0.38, (0, 0), 1.15), (37, 60, 31, 13, (True, 20), 0.34, (0, 0), 1.0)),
        mist=((28, 30, 30, 1.2, 1.4), (4, 34, 17, 1.7, 1.6), (54, 37, 20, 2.0, 1.6), (33, 39, 12, 1.6, 1.4), (30, 45, 14, 1.4, 1.2)),
    ),
}

_STILL = {}


def still(art):
    """What never moves, and a mask of where the near ranks of rice stand, which hide a duck swimming out."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['sun'])
        streaks(T, P['streaks'])
        pines(T, P['crest'], P['water'])
        lake(T, P)
        gap = open_water(P)
        gold_path(T, P)
        bed(T, P, gap, P['ranks'])
        F = copy.deepcopy(T)
        bed(F, P, gap, P['front'])
        on = (F.name != T.name) | (F.step != T.step)
        mirror(F, P, gap)
        for q in P['pads']:
            pad(F, *q)
        specks(F)
        uncross(F)
        _STILL[art] = F, on
    return _STILL[art]


def veil(P, p):
    """The mist as steps added at each pixel: hand-laid thin wisps that drift a pixel and wear thin while the lake lies empty."""
    s = np.zeros((N, N))
    for k, (x, y, a, b, much) in enumerate(P['mist']):
        x = x + 1.5 * math.sin(2 * math.pi * (p / BEATS) + 1.9 * k)
        d = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 + 0.9 * (vn((XX - x) / 3.0, YY, 1.6, 40 + k) - 0.5)
        s = np.maximum(s, much * np.clip(1.5 * (1 - d), 0, 1))
    return whole(s * (1.0 - 0.6 * float(ease(math.sin(math.pi * np.clip((p - 5) / 17, 0, 1))))), 2)


def breath(x, p):
    """The soft breath of wind, 0..1 at the column x: one broad front that crosses from the left once a loop, while the lake lies empty."""
    u = (6.0 * (p - 4) - x) / 34.0
    return np.where((u > 0) & (u < 1), np.sin(math.pi * np.clip(u, 0, 1)) ** 2, 0.0)


def scene(art, p=0, k=None):
    """The picture at the pose p of rice and mist; k: the frame, from which each duck takes its own pose of the beat: P['phase'] sets on which frame of the three it holds still, so that the four never all move at once."""
    P = PLAN[art]
    birds = sorted(((D, p if k is None else beat(k + P['phase'][i]) % BEATS) for i, D in enumerate(P['ducks'])), key=lambda b: b[0][1])
    F, on = still(art)
    T = copy.deepcopy(F)
    for D, q in birds:
        rings(T, D, q)
    for D, q in birds:
        swimmer(T, D, q)
    T.step, T.name = np.where(on, F.step, T.step), np.where(on, F.name, T.name)
    mist = veil(P, p)
    reeds = (T.name == T.index('mn_rice')) & (mist >= 0.5) & (YY < P['water'] + 17)
    T.step = np.where(reeds, 1.8 + 0.5 * T.step + 1.6 * mist, T.step + mist * np.isin(T.name, [T.index(n) for n in ('mn_glass', 'mn_rice_far', 'mn_rice_pine')])).clip(0, 10)
    T.name = np.where(reeds, T.index('mn_rice_far'), T.name)
    T.step = np.where(T.name == T.index('mn_rice'), np.clip(T.step + whole(1.3 * breath(XX + 0.5 * (YY - 40), p), 2), 0, 10), T.step)
    for q in P['near']:
        plant(T, *q, sway=1 if breath(q[0] + q[3], p) > 0.45 else 0)
    for D, q in birds:
        flier(T, D, q)
    return T


def frame_at(p, art, k=None):
    im = np.zeros((N, N, 3))
    scene(art, p, k).lay(im)
    return im


START = 46          # the frame of the story that the loop opens on: all four ducks in sight, two of them well up
_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, k), 0, 255).round() for k in [(START + i) % FRAMES for i in range(FRAMES)]])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ducks')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('mn_sunrise', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
