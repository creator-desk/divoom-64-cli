"""whiteshell-canoe: a red canoe among wild rice and water lilies on a Shield lake in the Whiteshell, in the Manitoba series on a 64x64 LED panel.

The picture. Late afternoon on a small, dark, clear lake, seen from above at a slant, so that the near water is the stage. White water lilies stand among round notched leaves in green and bronze green; a painted turtle suns
itself on a half-sunken log, in a patch of water that mirrors the pale sky; a stand of wild rice rises at the right, thin stalks with open, feathery heads. A red canoe with two paddlers in life jackets has just come through it.
Behind lie low slabs of pink granite with jack pines and spruces.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Frame 0: the canoe in open water. It leaves at the left, and the leaves rock one after another as its ripples reach them; the turtle
stretches its neck, slips into the water with a ring and climbs out again; a blue dragonfly comes in from the left, hovers and goes home; the canoe comes in from the right through the rice, back to its place. There is one
canoe, with no double: it is out of sight for eight poses.

The face. The same lake from lower down: the clock and the date stand on open evening sky, and everything that moves lies below row 28.

Helpers of its own: granite (slabs from a crest line and hand-set faces), pine (hand-drawn), lake, stand_in_water (the shore's mirror), rice, pad, lily, canoe with its crew, log, ring, wake, passed (poses since the stern went
by a column, which drives the wake and the rocking leaves). The rest is copied from canola_horizon.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whiteshell-canoe'
FRAMES, SPEED = 48, 200
META = {"title": "Whiteshell", "category": "nature",
        "description": "A red canoe slips through the wild rice on a dark Shield lake in the Whiteshell in Manitoba, past white water lilies, pink granite and a painted turtle on its log. "
                       "#manitoba #canoe #pixelart"}
TEXT = ('#101E5A', '#5C0E34')          # the series' dark pair, for pale skies

# The series' ramps, as in canola_horizon.py: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), peach rose (6), gold (7-8), pale yellow (9-10)
    'mb_evening': pk.make_ramp(['#3C66C4', '#7C98DE', '#BCB8E0', '#F6C4B8', '#FFD884', '#FFEE9C']),
    # dark Shield lake: ink (0-2), blue black (3-4), deep teal blue (5-6), blue (7-8), silver (9-10)
    'mb_shield': pk.make_ramp(['#081434', '#0E2850', '#18466E', '#347496', '#78AAC4', '#D8EAEA']),
    # pink granite: violet shade (0-2), mauve (3-4), rose brown (5), pink granite (6-7), sunlit (8-10)
    'mb_granite': pk.make_ramp(['#34285C', '#64487C', '#A46C8C', '#DC989A', '#FAC6B0', '#FFEED8']),
    # prairie grass and canola leaf: night blue (0-1), blue green (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # marsh reeds and cattails, dry grass: violet (0-1), plum brown (2-3), russet (4-5), straw gold (6-7), pale (8-10)
    'mb_reed': pk.make_ramp(['#2C2A5C', '#62446A', '#A46A56', '#DCA04C', '#F8D070', '#FFF2B6']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # river water: deep teal blue (0-2), teal (3-4), green blue (5-6), pale jade (7-8), cream shine (9-10)
    'mb_river': pk.make_ramp(['#103458', '#185C7C', '#328A9C', '#6CB8B8', '#B4DECC', '#FCF6D6']),
    # canola in bloom, gold: russet (0-1), amber (2-3), gold (4-5), canola yellow (6-7), lemon (8), pale (9-10)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    # young and old lily leaves: plum (0-1), wine (2), copper (3-4), bronze green (5-6), fresh green (7-8), pale (9-10)
    'mb_whiteshell_bronze': pk.make_ramp(['#341E50', '#74384C', '#A86A3C', '#A8B43A', '#BCCC50', '#F2F0A0']),
})
FINE = ('mb_evening',)                 # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sky(T, stops, glow=None, ramp='mb_storm'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the far shore

def granite(T, pts, foot, faces, light=0.0):
    """A low whaleback of pink granite: pts, its crest as (column, row) points; foot: its waterline row; faces, left to right, as (first column at the crest, tone): each runs down to the right to the water as one
    slab, with a dark crack where a shaded one begins. Grey-violet only at the cracks and the waterline."""
    crest = np.round(np.interp(XX, *zip(*pts)))
    on = (XX >= pts[0][0]) & (XX <= pts[-1][0]) & (YY >= crest) & (YY <= foot)
    down = YY - crest
    at = XX - np.floor(down * 0.7 + 0.35 * (down // 2 % 2))
    tone = np.full((N, N), float(faces[0][1]))
    for (x, t), before in zip(faces[1:], faces):
        tone = np.where(at >= x, t, tone)
        if t < before[1]:
            tone = np.where((at == x) & (down > 0), t - 1.6, tone)
    tone = tone + 1.0 * (down == 0) - 1.0 * (down >= 3) - 1.6 * (YY == foot)
    T.put(on, 'mb_granite', whole(np.clip(tone + light, 2.0, 8.8), 1))


# a spruce and a jack pine by hand, the sun on their left: k dark, n body, s sunlit, t brown stem
PINES = {'spruce': ['..s..', '..n..', '.sn..', '..nk.', '.snk.', 'snnk.', '.snnk', '.snk.', 'ssnkk', '.snnk', 'snnkk', '..t..'],
         'slim': ['.s.', '.n.', 'sn.', '.nk', 'snk', 'snk', '.nk', 'snk', '.t.'],
         'jack': ['...ss...', '..snnk..', '...nk.s.', '.s..tsnk', 'ssnkt.k.', '.nkkt...', '...tsnk.', '.ssntnnk', 'snnkt.k.', '.k..t...', '....t...', '....t...'],
         'old': ['...ss.', '.ssnnk', '..nnk.', '.s.t..', 'snnksn', '.kktnk', '.ssnk.', 'snnnkk', '..kt..', '...t..'],
         'low': ['.ss.', 'snnk', 'snnk', '.nk.']}


def pine(T, x, foot, kind, light=0.0, flip=False):
    rows = PINES[kind]
    if flip:
        rows = [r[::-1].translate(str.maketrans('sk', 'ks')) for r in rows]
    T.sprite(rows, x, foot, dict(k=('mb_spruce', 2.6), n=('mb_spruce', 4.4), s=('mb_spruce', 6.8), t=('mb_wood', 3.6)), light=light)


def lake(T, P):
    """Clear dark water, seen from above at a slant: pale blue under the far shore, ink near us, in broad level bands with broken edges; `gleam` is a calm patch of mirrored sky."""
    top = P['shore']
    s = np.interp(YY, [r for r, _ in P['water']], [v for _, v in P['water']])
    s = s + 0.9 * (vn(XX / 9.0, YY / 1.7, 1.0, 12) - 0.5) + 0.5 * (vn(XX / 4.0, YY, 1.0, 14) - 0.5)
    for x, y, a, b, up in P['gleam']:
        u = np.hypot((XX - x + 0.8 * (YY - y)) / a, (YY - y) / b) + 0.5 * (vn(XX / 6.0, YY, 1.0, 15) - 0.5)
        s = s + up * np.clip(1.6 - 1.5 * u, 0, 1)
    T.put(YY >= top, 'mb_shield', whole(s, 1))


def stand_in_water(T, src, top, deep, seed=3):
    """The shore turned over in the water: darker, bluer, in level pieces that thin out toward us; granite keeps its own pink."""
    for y in range(top, min(N, top + deep)):
        d = y - top
        for x in range(N):
            c = min(N - 1, max(0, x + int(round(1.4 * math.sin(y // 2 * 2.3 + seed))) * (d > 1)))
            up = top - 1 - int(d * 1.25)
            if up < 0 or src.step[up, c] < 0 or _hash(float((x + 3 * (y % 5)) // 4), float(y), seed) < 0.35 + 0.75 * d / deep:
                continue
            if src.names[src.name[up, c]] == 'mb_granite':
                T.dot(x, y, 'mb_granite', 3.4 if src.step[up, c] > 5 else 2.2)
            else:
                T.dot(x, y, 'mb_shield', 3.2 if src.step[up, c] < 5 else 4.4)


# ---- wild rice

def rice(T, stems, sway=0.0, light=0.0):
    """Wild rice: stems of (column, foot row, height, lean in columns at the top, tone 0 or 1), each a thin stalk that bends more toward its top, with a long ribbon leaf arching off it and an open, feathery head: a
    slim pale brush at the tip and loose sprays that droop from the stalk below it. sway: columns the tops lean further in the wind."""
    def head(step):
        return ('mb_reed', step) if light > -1 else ('mb_aspen', step - 1.6)

    for i, (x, foot, tall, lean, gold) in enumerate(stems):
        bend = lean + sway
        at = [x + int(round(bend * (j / tall) ** 1.8)) for j in range(tall)]
        long = 9 if tall > 17 else 6
        side = 1 if bend > 0 else -1
        for n, (start, reach) in enumerate(((0.12, 4), (0.30, -5))):
            if long < 9 or (i + n) % 3 == 2:
                continue
            j0 = int(tall * start)
            y = foot - j0
            for q, rise in enumerate((2, 2, 1, 0, -1)[:abs(reach)]):
                for h in range(max(1, rise)):
                    y -= rise > 0
                    T.dot(at[j0] + int(math.copysign(q + 1, reach * side)), y - min(0, rise), 'mb_aspen', 3.6 + 0.5 * q + light)
        for j in range(tall):
            q = tall - 1 - j                                         # rows below the tip
            if q >= long:
                T.dot(at[j], foot - j, 'mb_aspen', 3.0 + 3.6 * j / tall + light + 0.5 * gold)
            else:
                T.dot(at[j], foot - j, *head(8.4 - 0.2 * q - 0.6 * (1 - gold)))
        tip = foot - tall + 1
        for q, marks in ((1, ((-side, 0),)), (2, ((-side, 0),)), (3, ((side, 0), (2 * side, 1))), (5, ((-side, 0), (-2 * side, 1), (-2 * side, 2))), (6, ((side, 0), (2 * side, 1), (3 * side, 2)))):
            if q < long - 1:
                for a, b in marks:
                    T.dot(at[tall - 1 - q] + a, tip + q + b, *head(6.6 + 0.6 * gold))


# ---- water lilies

def pad(T, x, y, r, notch=0.6, kind='green', turn=0, light=0.0, flat=0.46):
    """One floating leaf, a flattened disc with a notch: (x, y) its middle, r its half width, notch the notch's direction in turns, turn: -1 or 1 for a side that curls up and shows its wine underside."""
    ramp, body = {'green': ('mb_aspen', 4.6), 'deep': ('mb_prairie', 4.4), 'bronze': ('mb_whiteshell_bronze', 6.0), 'gold': ('mb_aspen', 6.0)}[kind]
    u, v = (XX - x) / r, (YY - y) / (r * flat)
    d = np.hypot(u, v)
    on = d <= 1.02
    below = (np.hypot(u, (YY - 1 - y) / (r * flat)) <= 1.02) & ~on
    T.put(below & (T.name == T.index('mb_shield')), 'mb_shield', 0.6)
    ang = np.arctan2(v, u) / (2 * math.pi)
    cut = np.abs((ang - notch + 0.5) % 1.0 - 0.5) < (0.05 if kind == 'bronze' else 0.035 if r > 4 else 0.06)
    cut &= d > 0.12
    lit = np.select([(u + 1.1 * v < -0.75), (u + 0.7 * v > 0.55)], [1.6, -1.4] if kind != 'bronze' else [2.0, -2.2], 0.0)
    T.put(on & ~cut, ramp, whole(body + lit + light, 1))
    T.put(on & cut, 'mb_shield', 1.0)
    if turn:
        T.put(on & (turn * u > 0.72), 'mb_red', 2.6 + light)
        T.put((np.hypot(u, (YY + 1 - y) / (r * flat)) <= 1.02) & ~on & (turn * u > 0.45), ramp, whole(body + 1.8 + light, 1))


# white water lilies by hand, the sun on their left: W white petal, w petal in half light, s lilac shade, y yellow heart, o its gold side
LILIES = {'big': ['.....W.....', '..W.WWw.w..', '..WWsWsww..', 'W.WWyyyww.s', 'WWsyyyoosww', '.WWWsWswww.', '..sWWWwws..', '....sws....'],
          'mid': ['....W....', '.W.WWw.w.', '.WWsWsww.', 'WWyyyowws', '.WWsWsws.', '..sWwws..'],
          'small': ['...W...', 'W.WWw.w', 'WWyyows', '.sWwws.']}
LILY_INK = dict(W=('mb_white', 8.6), w=('mb_white', 6.4), s=('mb_white', 4.2), S=('mb_white', 4.2), y=('mb_lemon', 5.6), o=('mb_canola', 3.6), g=('mb_aspen', 4.0))


def lily(T, x, foot, kind='mid'):
    T.sprite(LILIES[kind], x, foot, LILY_INK)


# ---- the canoe and its paddlers

CANOE = ['.L........................R.',
         'LLL......................RRR',
         'LLLLiiiiiiiiiiiiiiiiiiiiRRRR',
         '.LLLLLLLLLLLLLLLLLLLLLRRRRR.',
         '..RRRRRRRRRRRRRRRRRRRRRRRk..',
         '....kkkkkkkkkkkkkkkkkkkk....']
CANOE_INK = dict(L=('mb_red', 6.4), R=('mb_red', 4.8), k=('mb_red', 3.0), i=('mb_wood', 1.6))
# the paddlers face left: h hair, n cap, s skin, v life jacket, V its sunlit front, u sleeve
CREW = [['.hhh.', '.sshh', '.ssh.', '..VVv', 'uuVVv', 's.VVv'], ['.nnn.', 'nnnn.', '.ssh.', '..VVv', 'uuVVv', 's.VVv']]
WEAR = [dict(h=('mb_bison', 1.0), s=('mb_skin', 6.4), V=('mb_lemon', 4.6), v=('mb_canola', 3.4), u=('mb_cool', 5.6)),
        dict(h=('mb_bison', 3.6), n=('mb_white', 6.6), s=('mb_skin', 7.8), V=('mb_river', 6.4), v=('mb_river', 4.0), u=('mb_mist', 7.0))]
SEATS = (5, 17)
# a paddle by pose: columns and rows from the paddler's lower hand, down to the blade (the last three marks)
STROKE = [[(-1, 0), (-2, 1), (-3, 2), (-4, 3), (-5, 4), (-6, 5), (-6, 6)], [(-1, 0), (-1, 1), (-2, 2), (-2, 3), (-3, 4), (-3, 5), (-4, 6)], [(0, 0), (0, 1), (-1, 2), (-1, 3), (-1, 4), (0, 5), (0, 6)], [(-1, -1), (-2, 0), (-3, 1), (-4, 1), (-5, 2), (-6, 3), (-7, 3)]]
# the canoe's way round the loop: columns to the left of its place in frame 0, by pose; None while it is out of sight
GO = [0, 1, 2, 4, 7, 11, 15, 19, 23, 27, 31, 35]
BACK = {20: 46, 21: 42, 22: 38, 23: 34, 24: 30, 25: 26, 26: 21, 27: 16, 28: 11, 29: 7, 30: 4, 31: 2}


def place(p):
    """Columns the canoe is from its place in frame 0 at pose p (left is negative), or None."""
    p %= BEATS
    return -GO[p] if p < len(GO) else BACK.get(p)


def canoe(T, x, y, p):
    """The canoe with its left end at column x and its rail on row y. The stern paddler paddles on the far side, so the hull hides that blade; the bow paddler's goes in on our side, ahead of the knees."""
    def paddle(seat, m):
        for j, (a, b) in enumerate(STROKE[m % 4]):
            T.dot(x + seat + a, y - 1 + b, 'mb_wood', 7.2 if j < 4 else 8.4)
            if j > 4:
                T.dot(x + seat + a + 1, y - 1 + b, 'mb_wood', 6.4)

    T.sprite(CREW[1], x + SEATS[1], y - 1, WEAR[1])
    for j, (a, b) in enumerate(STROKE[(p + 1) % 4][:3]):
        T.dot(x + SEATS[1] - 1 + a, y - 1 + b, 'mb_wood', 7.2)
    T.sprite(CREW[0], x + SEATS[0], y - 1, WEAR[0])
    T.sprite(CANOE, x, y + 2, CANOE_INK)
    for q in range(4, 24):
        T.dot(x + q, y + 3, 'mb_shield', 0.4)
    for a, long, d in ((6, 5, 5), (13, 8, 5), (9, 3, 6), (18, 4, 6)):              # its broken red mirror
        for q in range(long):
            if 0 <= x + a + q < N and T.name[y + d, x + a + q] == T.index('mb_shield'):
                T.dot(x + a + q, y + d, 'mb_red', 3.0 - 0.6 * (d - 5))
    paddle(SEATS[0], p)


# ---- the turtle

# k the near-black shell, T its sunlit edge, m a seam between scutes, r its red rim, G olive skin, y yellow stripe
TURTLE = {'rest': ['GGG.TTTT..', 'yGGTkmkkT.', '.yGkkkmkkk', '..Grrrrrrr', '..GG...GG.'],
          'long': ['GGG.......', 'yGG.TTTT..', '.yGTkmkkT.', '..Gkkkmkkk', '...rrrrrrr', '..GG...GG.'],
          'lean': ['....TTTT..', '...TkmkkT.', 'GGGkkkmkkk', 'GyyGrrrrrr', '.GG...GG..'],
          'half': ['....TTTT..', '...TkmkkT.', 'GGGkkkmkkk', 'GyyGrrrrr.'],
          'head': ['GGG.......', 'Gyy.......']}
TURTLE_INK = dict(T=('mb_spruce', 4.6), k=('mb_spruce', 1.0), m=('mb_spruce', 3.2), r=('mb_red', 5.0), G=('mb_spruce', 5.2), y=('mb_lemon', 4.6))


def log(T, pts):
    """A half-sunken log: (column, row, thickness) from end to end, pale on top, dark at the waterline."""
    for x in range(pts[0][0], pts[-1][0] + 1):
        y = int(round(np.interp(x, [q[0] for q in pts], [q[1] for q in pts])))
        deep = int(round(np.interp(x, [q[0] for q in pts], [q[2] for q in pts])))
        for j in range(deep):
            T.dot(x, y + j, 'mb_wood', 7.2 if j == 0 else 4.6 if j == 1 else 3.0)
        T.dot(x, y + deep, 'mb_shield', 0.6)


def ring(T, x, y, r, step):
    """An opening ring on the water: a near and a far arc, open at the sides."""
    for a in range(-r, r + 1):
        b = r * 0.42 * math.sqrt(max(0.0, 1 - (a / (r + 0.4)) ** 2))
        if abs(a) < r * 0.75:
            for s, up in ((1, 0.0), (-1, -0.8)):
                xx, yy = int(round(x + a)), int(round(y + s * b))
                if 0 <= xx < N and 0 <= yy < N and T.name[yy, xx] == T.index('mb_shield'):
                    T.dot(xx, yy, 'mb_shield', step + up)


DRAGONFLY = [['.vv.l', '..vb.', '..bvv', '.b...', 'b....'], ['..vvl', '.vvb.', '..bv.', '.b...', 'b....']]
DRAGONFLY_INK = dict(v=('mb_river', 6.6), b=('mb_cool', 6.6), l=('mb_cool', 8.0))


def wake(T, P, p):
    """Two lines of broken dashes part behind the canoe and die away: each column lights when the stern has passed it."""
    cx, rail = P['canoe']
    for x in range(N):
        since = passed(P, p, x)
        if 0 <= since < 7 and (x + 2) // 4 % 3:
            for row, up in ((rail + 4 + int(round(0.8 * since)), 2.6), (rail + 1 - int(round(0.4 * since)), 2.0)):
                if T.name[row, x] == T.index('mb_shield'):
                    T.step[row, x] = min(7.6, T.step[row, x] + whole(up * (1 - since / 7.5), 2))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 4.0), (5, 6.25), (9, 8.0), (14, 9.0)], shore=15, water=[(15, 7.4), (19, 6.0), (26, 4.4), (36, 3.4), (50, 2.4), (63, 1.6)], gleam=[(42, 48.5, 16, 6, 5.4), (20, 20, 16, 3, 1.5)],
        rocks=[([(-1, 9), (3, 8), (7, 8), (9, 9), (14, 9), (16, 11), (20, 12), (24, 15)], 14, [(-20, 7), (4, 5), (8, 7.6), (14, 5), (18, 7)]), ([(20, 14), (22, 13), (30, 12), (36, 12), (38, 13), (45, 13)], 14, [(0, 7), (28, 5.4), (33, 7.4)]),
               ([(40, 14), (43, 12), (47, 12), (49, 9), (55, 9), (57, 7), (64, 7)], 14, [(0, 7), (45, 5), (49, 7.6), (55, 5), (59, 7)])],
        trees=[(0, 9, 'jack', 0, False), (8, 10, 'slim', 0, False), (12, 10, 'old', 0, False), (19, 13, 'low', -0.6, False), (23, 13, 'slim', -0.6, False), (26, 13, 'low', -0.6, False), (30, 12, 'spruce', -0.4, False),
               (35, 12, 'low', -0.6, False), (38, 12, 'slim', -0.6, False), (42, 13, 'old', 0, False), (48, 10, 'spruce', 0, False), (53, 9, 'jack', 0, True), (59, 8, 'slim', 0, False)],
        canoe=(13, 32),
        far=[(42, 27, 10, 1.5, 1), (47, 28, 12, 2, 0), (52, 28, 10, 1, 1), (57, 29, 12, 2.5, 0), (61, 28, 10, 1.5, 1)],
        near=[(54, 44, 24, -4, 1), (57, 46, 30, -1, 0), (59, 47, 13, 2, 1), (61, 48, 31, 1, 1), (53, 47, 10, -2, 0)],
        pads=[(4, 43, 4.4, 0.1, 'green', 0), (14, 46, 4.8, 0.17, 'bronze', 0), (2, 50, 5, 0.9, 'deep', 0), (32, 43, 3.4, 0.6, 'gold', 0), (25, 47, 3.4, 0.2, 'green', 0),
              (18, 53, 6.4, 0.08, 'gold', 0), (27, 58, 5.4, 0.4, 'green', -1), (6, 60, 6.6, 0.95, 'green', 0), (17, 62, 5, 0.62, 'bronze', 0), (47, 59, 6, 0.12, 'green', 0), (57, 61, 5, 0.4, 'deep', 0), (35, 63, 4.4, 0.6, 'bronze', 0)],
        lilies=[(4, 55, 'big', 5), (37, 60, 'mid', 9), (24, 44, 'small', 3)],
        log=[(35, 53, 1), (41, 52, 2), (56, 50, 3)], turtle=(40, 51), fly=(27, 31)),
    False: dict(
        sky=[(0, 2.5), (12, 4.0), (22, 6.0), (28, 8.0), (33, 9.0)], shore=34, water=[(34, 7.0), (37, 5.4), (41, 4.2), (50, 3.0), (63, 1.8)], gleam=[(42, 53, 15, 5, 5.2)],
        rocks=[([(-1, 28), (3, 27), (7, 27), (9, 28), (14, 28), (16, 30), (20, 31), (24, 34)], 33, [(-20, 7), (4, 5), (8, 7.6), (14, 5), (18, 7)]), ([(20, 33), (22, 32), (30, 31), (36, 31), (38, 32), (45, 32)], 33, [(0, 7), (28, 5.4), (33, 7.4)]),
               ([(40, 33), (43, 31), (47, 31), (49, 28), (55, 28), (57, 26), (64, 26)], 33, [(0, 7), (45, 5), (49, 7.6), (55, 5), (59, 7)])],
        trees=[(-1, 29, 'jack', 0, False), (6, 29, 'slim', 0, False), (11, 29, 'low', 0, False), (26, 32, 'low', -0.6, False), (29, 32, 'low', -0.2, True), (40, 33, 'low', -0.6, False),
               (48, 31, 'low', 0, False), (52, 29, 'old', 0, True), (57, 28, 'spruce', 0, False)],
        canoe=(14, 44),
        far=[],
        near=[(53, 54, 21, -3, 1), (56, 56, 26, -1, 0), (59, 57, 12, 2, 1), (61, 58, 29, 1, 1), (63, 59, 20, 2, 0)],
        pads=[(3, 53, 3.4, 0.1, 'green', 0), (28, 53, 3, 0.6, 'gold', 0), (13, 53, 4.4, 0.17, 'bronze', 0), (15, 60, 6, 0.08, 'gold', 0), (28, 61, 5, 0.4, 'green', -1), (3, 62, 4.4, 0.9, 'deep', 0), (49, 63, 5, 0.12, 'green', 0)],
        lilies=[(3, 62, 'big', 3), (20, 54, 'small', 1), (40, 64, 'mid', 6)],
        log=[(35, 58, 1), (41, 57, 2), (56, 55, 3)], turtle=(40, 56), fly=(27, 42)),
}
_STILL = {}


def still(art):
    """Everything that never moves: the sky, the shore and the lake."""
    if art not in _STILL:
        P = PLAN[art]
        T, S = Tones(), Tones()
        sky(T, P['sky'], ramp='mb_evening')
        for x, foot, kind, light, flip in P['trees']:
            pine(S, x, foot, kind, light, flip)
        for pts, foot, faces in P['rocks']:
            granite(S, pts, foot, faces)
        over(T, S)
        lake(T, P)
        stand_in_water(T, S, P['shore'], 9)
        _STILL[art] = T
    return _STILL[art]


def stern(p):
    """Columns the stern is from its place in frame 0, also while it is beyond the panel's edges."""
    p %= BEATS
    return -(GO + [39, 43, 47])[p] if p < len(GO) + 3 else BACK.get(p, 60)


def passed(P, p, x):
    """Poses since the canoe's stern went by column x, or -1 while it has not."""
    cx, _ = P['canoe']
    for q in range(BEATS):
        a, b = stern(p - q), stern(p - q - 1)
        if cx + 27 + b >= x > cx + 27 + a:
            return q
    return -1


def rocked(P, p, x, y):
    """Rows a leaf at (x, y) is lifted at pose p: the canoe's ripples reach it once its stern has passed, the later the nearer it lies to us."""
    since = (passed(P, p, x) - (y - P['canoe'][1] - 5) / 4.0)
    return -1 if 0 <= since < 3 else 0


# the turtle by pose: (first pose, drawing, columns, rows) from its place; None: under water
DIVE = [(0, 'rest', 0, 0), (4, 'long', 0, 0), (8, 'lean', -1, 0), (9, 'half', -3, 1), (10, 'head', -4, 2), (11, None, 0, 0), (17, 'head', -4, 2), (18, 'half', -3, 1), (19, 'lean', -1, 0), (20, 'long', 0, 0), (23, 'rest', 0, 0)]
RINGS = {10: (3, 6.4), 11: (4, 6.0), 12: (6, 5.4), 13: (7, 4.8), 17: (3, 6.0), 18: (5, 5.6), 19: (6, 5.0)}
FLIGHT = [(-30, 3), (-22, 1), (-14, 2), (-7, 0), (0, 0), (0, 1), (0, 0), (-1, 1), (-1, 0), (-7, 1), (-14, 1), (-22, 2), (-30, 2)]     # the dragonfly from pose 12
FLY = 12


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    over(T, still(art))
    wake(T, P, p)
    sway = math.sin(2 * math.pi * p / BEATS) * 1.5
    rice(T, P['far'], 0.7 * sway, light=-1.4)
    cx, rail = P['canoe']
    at = place(p)
    if at is not None:
        canoe(T, cx + at, rail, p)
    lift = [rocked(P, p, q[0], q[1]) for q in P['pads']]
    for (x, y, r, notch, kind, turn), up in zip(P['pads'], lift):
        pad(T, x, y + up, r, notch, kind, turn, light=-0.8 * up)
    for x, foot, kind, i in P['lilies']:
        lily(T, x, foot + lift[i], kind)
    log(T, P['log'])
    tx, ty = P['turtle']
    if p in RINGS:
        ring(T, tx - 2, ty + 2, *RINGS[p])
    _, pose, a, b = [d for d in DIVE if d[0] <= p][-1]
    if pose:
        T.sprite(TURTLE[pose], tx + a, ty + b, TURTLE_INK)
        if pose in ('half', 'head'):                                 # the water closes over what is below it
            for x in range(tx + a - 1, tx + a + (3 if pose == 'head' else 5)):
                T.dot(x, ty + b + 1, 'mb_shield', 6.0)
    if FLY <= p < FLY + len(FLIGHT):
        a, b = FLIGHT[p - FLY]
        T.sprite(DRAGONFLY[p % 2], P['fly'][0] + a, P['fly'][1] + b, DRAGONFLY_INK, flip=p - FLY > 8)
    rice(T, P['near'], sway)
    uncross(T)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('mb_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
