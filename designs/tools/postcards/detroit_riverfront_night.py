"""detroit-riverfront-night: Detroit's towers shine on the river at night while a saxophonist plays on the riverwalk beside a lit carousel, on a 64x64 LED panel.

The picture. A summer night of deep indigo and violet with a rose glow over the city. From the riverwalk we look across a bend of the water to downtown: a cluster of round glass towers, one much taller in the middle with a lit ring under its
narrower crown, and beside it brick and stone towers of unlike height, stepped and plain. A few steady windows are lit and nothing on any building is a sign. The towers' light lies in the river in long broken dashes of amber, rose and aqua.
Near us on the paving stands a man in a teal T-shirt and jeans, eyes closed, playing a saxophone under a lamp; beside him a round carousel turns under a cream and aqua tent. Its riders are river creatures: a heron, a frog and a sturgeon.

The place. The towers are known by their shape alone and no name, letter or mark is drawn. The carousel on the real riverwalk stands on the same bank as the towers; here the bank bends, so that the river can carry their light between us and them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The player leans into a phrase, rises with the horn lifted, holds it and settles back. The carousel turns half way round, three places of six; its riders repeat
every third place, so they line up again at the join. Far off a long low freighter slides from the left edge to the trees behind the carousel, and is out of sight when its lap closes. The dashes in the river sway a pixel and back.

The face. The city lies lower with its tall tower in the left column, and the sky behind the clock is plain. Nothing at x 10-54 above row 28 changes. Light pair: TEXT_LIGHT.

Light: a warm lamp at the left edge and the carousel on the right; the towers take theirs from the left."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'detroit-riverfront-night'
FRAMES, SPEED = 48, 200
META = {"title": "Detroit Riverfront", "category": "creative",
        "description": "Detroit's round glass towers shine on the river at night as a saxophonist plays on the riverwalk, a carousel of river creatures turns and a freighter's lights slide by. "
                       "#detroit #michigan #pixelart"}
# the series' light pair, for dusk and night: a clock in pale turquoise and a date in honey
TEXT_LIGHT = ('#DCFCFF', '#FFD690')
# the highest step of each ramp allowed behind that pair
SAFE_LIGHT = {'mi_ink': 5.5, 'mi_spruce': 4.5, 'mi_leaf': 1.6, 'mi_stone': 3.6, 'mi_lamp': 3.2, 'mi_aqua': 2.6, 'mi_butter': 1.0, 'mi_teal': 1.9, 'mi_coral': 2.5, 'mi_fur': 4.3, 'mi_skin': 3.3, 'mi_denim': 3.1}
SAFE_LIGHT.update({'mi_detroit_sky': 7.9, 'mi_detroit_water': 6.5, 'mi_detroit_glass': 3.5})

# The ramps used here: shadow .. full light, 11 steps (0-10). The first group is the opener's, the second this picture's own.
pk.register_ramps({
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # stone and brick of towers: violet (0-1), plum (2-3), dusty rose (4-5), rosy stone (6-7), warm stone (8-10)
    'mi_stone': pk.make_ramp(['#24184E', '#54306A', '#965070', '#CC8076', '#F0B898', '#FFE6C8']),
    # warm lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mi_lamp': pk.make_ramp(['#1E1C5C', '#622A6C', '#C2504E', '#FF963A', '#FFD06A', '#FFF8D4']),
    # neon aqua: night blue (0-2), deep teal (3-4), aqua (5-7), aqua light (8-9), white heart (10)
    'mi_aqua': pk.make_ramp(['#0A1A54', '#0A4A84', '#069CB4', '#24E0DA', '#94FAEC', '#F2FFFA']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),

})
pk.register_ramps({
    # night over the city: deep indigo (0-2), violet (3-5), orchid (6-8), rose glow (9-10)
    'mi_detroit_sky': pk.make_ramp(['#150E48', '#22175F', '#3A2280', '#5C2F96', '#8E4098', '#D0607E']),
    # the river under it: indigo (0-2), violet (3-5), orchid (6-7), rose (8-10)
    'mi_detroit_water': pk.make_ramp(['#100C42', '#1E1764', '#352688', '#54349E', '#8448A4', '#C87096']),
    # round glass towers: indigo shade (0-2), deep blue (3-4), glass blue (5-6), aqua gleam (7-8), pale (9-10)
    'mi_detroit_glass': pk.make_ramp(['#120D42', '#1E1C68', '#2C4098', '#3C7AC4', '#78C4DC', '#DCF8F0']),
    # paving in lamplight: indigo (0-1), violet (2-3), mauve (4-5), rose honey (6-7), honey (8-9), cream (10)
    'mi_detroit_stone': pk.make_ramp(['#191250', '#35226E', '#643A82', '#A65E78', '#E29C70', '#FFDCA0']),
    # cream cloth in warm light: violet shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-10)
    'mi_detroit_cloth': pk.make_ramp(['#3A2A78', '#7458A4', '#B88CBC', '#F0C4B8', '#FFE8C4', '#FFFBEA']),
    # lacquered brass: plum (0-1), brown (2-3), amber (4-5), gold (6-7), pale gold (8-9), white gleam (10)
    'mi_detroit_gold': pk.make_ramp(['#3A1440', '#7E3430', '#D07420', '#FFB42C', '#FFE070', '#FFFBDC']),
})
FINE = ('mi_detroit_sky',)              # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the night sky and the towers

def sky(T, stops):
    """Deep indigo over violet, warming to the city's rose glow behind the towers."""
    T.put(YY < N, 'mi_detroit_sky', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


# how a round glass tower takes the light across its width, from its left edge to its right: a bright flank a third of the way in, falling into shade, with a thin gleam on the far edge
ROUND = [(0.0, 2.2), (0.12, 4.0), (0.28, 6.4), (0.42, 5.2), (0.58, 3.4), (0.75, 1.8), (0.90, 1.0), (1.0, 2.6)]


def drum(T, x0, wide, top, foot, light=0.0):
    """A round glass tower: shaded across like a column, its top edge bowed up in the middle with a thin lit rim."""
    for i in range(wide):
        u = (i + 0.5) / wide
        s = whole(np.interp(u, [a for a, _ in ROUND], [b for _, b in ROUND]), 2) + light
        edge = i in (0, wide - 1)
        for y in range(top + edge, foot + 1):
            T.dot(x0 + i, y, 'mi_detroit_glass', s)
        T.dot(x0 + i, top + edge, 'mi_detroit_glass', min(9, s + 1.6))


def lit(T, marks, ramp='mi_lamp'):
    """Sparse lit windows: (column, row, width, step)."""
    for x, y, w, s in marks:
        for i in range(w):
            T.dot(x + i, y, ramp, s)


def block(T, steps, foot, shade=2, tone=4.6, dark=2.0, ramp='mi_stone', crown=None):
    """A brick or stone tower with setbacks. steps: (left, right, top) boxes from the widest to the narrowest; its left side is lit, its last `shade` columns dark; crown: how many rows down from its top the floodlight reaches."""
    for j, (a, b, top) in enumerate(steps):
        for x in range(a, b + 1):
            for y in range(top, foot + 1):
                s = tone if x <= b - shade else dark
                if x == a:
                    s += 0.8
                if crown:
                    s += 3.0 * max(0, 1 - (y - steps[-1][2]) / float(crown))
                T.dot(x, y, ramp, s + (0.9 if y == top and x <= b - shade else 0))


# ---- the river

def water(T, top, foot):
    """Violet water: the glow of the sky far out, deep indigo nearer, in level bands with ragged ends."""
    on = (YY > top) & (YY <= foot)
    u = (YY - top) / float(foot - top)
    T.put(on, 'mi_detroit_water', whole(6.0 - 4.2 * np.sqrt(np.clip(u, 0, 1)) + 1.6 * (vn(XX / 3.2, YY * 1.3, 2.4, 5) - 0.5), 1))


def streaks(T, lights, top, p):
    """The towers' lights lying in the river: each a long column of level dashes, (column, width, ramp, step, rows, seed), bright and dim by turns and shorter toward us. Pairs of rows sway a pixel to one side and back once a loop,
    each pair a little after the one above."""
    for x, w, ramp, s, rows, seed in lights:
        for j in range(rows):
            h, g = float(_hash(j, seed, 3)), float(_hash(j, seed, 11))
            dim = j % 2
            if dim and g < 0.55 or j > 0.75 * rows and g < 0.4:
                continue
            wide = w + (w > 3 and h > 0.66) - (h < 0.30 and w > 2) - (w > 2 and j > 0.6 * rows) - (1 + (w > 3) if dim else 0)
            sway = 0.8 * math.sin(2 * math.pi * (p / BEATS - 0.045 * (j // 2) + 0.31 * seed))
            x0 = int(math.floor(x - wide / 2.0 + 0.5 + sway))
            t = max(3.0, s - 2.0 * (j / rows) ** 1.2 - (2.4 if dim else 0))
            for i in range(max(1, wide)):
                T.dot(x0 + i, top + 1 + j, ramp, whole(t - (0.8 if i == 0 and wide > 2 else 0), 2))


SHIP = ['.ll...........cl.',
        '.cc...........cc.',
        'hhhhhhhhhhhhhhhhh',
        '.rrrrrrrrrrrrrrr.']


def ship(T, x, deck, to):
    """A long low lake freighter far off: the wheelhouse forward, the engine house aft, a lamp on each, its deck on one row."""
    ink = dict(c=('mi_detroit_cloth', 5.6), l=('mi_lamp', 8.6), h=('mi_ink', 0.6), r=('mi_stone', 3.6))
    A = Tones()
    A.sprite(SHIP, x, deck + 1, ink)
    near = A.step >= 0
    near = (near | np.roll(near, 1, 1) | np.roll(near, -1, 1) | np.roll(near, 1, 0)) & (YY <= deck) & (XX < to)
    T.put(near & (T.step >= 0) & (YY > deck - 4), 'mi_detroit_water', 4)          # plain water round it, so that its lamps stand clear of the city's
    over(T, A, XX < to)


# ---- the riverwalk

def trees(T, clumps, light=0.0):
    """Dark round park trees behind the carousel: (column, row, radius), each a ragged crown with a few lamplit leaves."""
    for n, (x, y, r, warm) in enumerate(clumps):
        d = np.hypot(XX - x, (YY - y) * 1.1) + 1.5 * (vn(XX, YY, 2.1, n + 4) - 0.5)
        s = 1.4 + 1.6 * vn(XX, YY, 2.4, n + 9) + 1.1 * ((YY - y) / r < -0.35) + warm * ((XX - x) / r > 0.2)
        T.put(d < r, 'mi_spruce', whole(s + light, 1))


def walk(T, edge, lamp, ring):
    """The paved riverwalk: violet stone, honey in the pool under the lamp and beside the carousel, with a pale kerb along the water."""
    on = YY >= edge
    d1 = np.hypot((XX - lamp[0]) / 15.0, (YY - lamp[1]) / 5.4)
    d2 = np.hypot((XX - ring[0]) / 21.0, (YY - ring[1]) / 7.0)
    s = 2.1 + 4.4 * np.exp(-d1 ** 2) + 3.6 * np.exp(-d2 ** 2) + 0.9 * (vn(XX / 3.0, YY * 1.0, 2.0, 8) - 0.5)
    T.put(on, 'mi_detroit_stone', whole(s, 1))
    T.put(YY == edge, 'mi_detroit_stone', whole(s + 1.8, 1))
    T.put(YY == edge + 1, 'mi_detroit_stone', 0.8)


def lamp(T, x, foot, top):
    """A slim lamp post with a flat shade and one warm light under it."""
    for y in range(top + 2, foot + 1):
        T.dot(x, y, 'mi_ink', 4.2 if y < top + 9 else 2.6)
    near = 1.8 * np.exp(-(((XX - x - 1) / 4.0) ** 2 + ((YY - top - 2) / 3.4) ** 2))
    on = T.name == T.index('mi_detroit_water')
    T.step[on] += whole(near, 1)[on]
    for i, s in ((-1, 2.6), (0, 3.4), (1, 3.4), (2, 2.6)):
        T.dot(x + i, top, 'mi_ink', s)
    for i, s in ((0, 8.0), (1, 9.4), (2, 7.4)):
        T.dot(x + i, top + 1, 'mi_lamp', s)


# ---- the carousel

# its riders are creatures of the river: a heron, a frog and a sturgeon, each facing the way the ring turns
RIDERS = {
    'heron': ['....kqq..', '...k.qeyy', '.....q...', '..ssqq...', '.sssqq...', 'ksssq....', '.kk......'],
    'frog': ['....gg..', '...gegg.', '..gggGGl', '.ggGGGl.', 'ggg.gg..', '.gg..gg.', '........'],
    'fish': ['r...rr...', 'rr.rrrrr.', '.rrrrrrer', 'rr.RRRRR.', 'r...RR...', '.........', '.........'],
}
RIDER_INK = dict(k=('mi_denim', 4.4), q=('mi_detroit_cloth', 9.2), s=('mi_denim', 7.4), y=('mi_lamp', 7.0), g=('mi_leaf', 6.0), G=('mi_leaf', 7.6), l=('mi_leaf', 8.8), e=('mi_ink', 0.6),
                 r=('mi_coral', 6.0), R=('mi_coral', 8.4))
LOOKS = ('heron', 'frog', 'fish')


def rider(T, look, x, foot, turn, dim=False):
    """One rider, its middle on column x; turn: how square to us it stands, 1 side on, less at the ring's two ends; dim: one on the far side, a plum shape."""
    rows = RIDERS[look]
    wide = max(len(r) for r in rows)
    show = max(4, int(round(wide * min(1.0, 0.35 + 0.9 * turn))))
    for i in range(show):
        c = int((i + 0.5) * wide / show)
        for j, row in enumerate(rows):
            if c < len(row) and row[c] in RIDER_INK:
                ramp, s = ('mi_lamp', 3.2) if dim else RIDER_INK[row[c]]
                T.dot(math.floor(x - show / 2.0 + i + 0.5), foot - len(rows) + 1 + j, ramp, s)


def carousel(T, C, p):
    """A lit round carousel: a concave cream tent with one aqua band, a deep aqua valance with a scalloped hem, six riders on brass poles. It turns half way round a loop, which is three places, and the riders repeat every third place,
    so the ring closes on itself."""
    cx, eave, foot, R, rise, deep = C
    turn = math.pi * p / BEATS
    for x in range(int(cx - R), int(cx + R) + 1):                       # inside: warm under the ceiling, plum at the back
        u = abs(x - cx) / R
        for y in range(eave, foot + 1):
            t = (y - eave) / float(foot - eave)
            T.dot(x, y, 'mi_lamp', whole(max(1.8, 6.8 - 11.0 * t) - 0.9 * u ** 2, 1))
    rx = R - 2.5

    def draw(front):
        for i in range(6):
            a = turn + i * math.pi / 3 + 0.80
            z, x = math.cos(a), cx + rx * math.sin(a)
            if (z > 0) != front:
                continue
            up = int(round(0.8 * math.sin(2 * math.pi * 2 * p / BEATS + 2 * math.pi * (i % 3) / 3)))
            base = foot - 2 - up - (0 if front else 1)
            col = int(round(x))
            for y in range(eave, base - 3):
                T.dot(col, y, 'mi_butter', 6.4 if front else 3.4)
            if front:
                rider(T, LOOKS[i % 3], x, base, abs(z))
            elif abs(x - cx) > 3:
                rider(T, LOOKS[i % 3], x, base, abs(z) * 0.5, dim=True)
    draw(False)
    for x in range(int(cx) - 2, int(cx) + 3):                           # the middle drum, painted deep aqua and lit from above
        for y in range(eave + 1, foot):
            T.dot(x, y, 'mi_teal', whole(3.4 - 0.35 * (x - cx + 1) ** 2 * 0.6 + 2.2 * max(0, 1 - (y - eave) / 4.0), 1))
    draw(True)
    for x in range(int(cx - R), int(cx + R) + 1):                       # the round deck
        u = abs((x - cx) / (R + 0.5))
        dip = int(round(2.0 * math.sqrt(max(0, 1 - u * u))))
        for y in range(foot - 1, foot + dip + 1):
            T.dot(x, y, 'mi_stone', 8.0 if y < foot + dip - 0 and y <= foot + dip - 2 else 5.0 if y < foot + dip else 2.4)
    top = eave - deep - rise
    for y in range(top, eave - deep + 1):                               # the tent
        t = (y - top) / float(rise)
        w = 1.2 + (R - 0.7) * t ** 1.8
        for x in range(int(math.ceil(cx - w)), int(math.floor(cx + w)) + 1):
            u = (x - cx) / w
            s = 8.4 - 3.4 * max(0, u) ** 1.2 - 1.0 * max(0, -u - 0.5)
            band = 0.44 < t - 0.07 * (1 - u * u) < 0.68
            T.dot(x, y, 'mi_teal' if band else 'mi_detroit_cloth', whole(s - (2.6 if band else 0), 2))
    for j, s in enumerate((9.0, 8.0, 6.6)):                             # the finial
        T.dot(cx, top - 3 + j, 'mi_teal', s)
    e0 = eave - deep + 1
    for x in range(int(cx - R) - 1, int(cx + R) + 2):                   # the valance, its hem in scallops
        u = (x - cx) / (R + 1.0)
        sag = int(round(1.4 * math.sqrt(max(0, 1 - u * u)))) - 1
        s = 6.2 - 3.0 * max(0, u + 0.1) ** 1.3 - 1.4 * max(0, -u - 0.6)
        for j in range(deep):
            T.dot(x, e0 + j + sag, 'mi_teal', whole(s - (1.0 if j == deep - 1 else 0), 2))
        T.dot(x, e0 + sag, 'mi_lamp', whole(9.0 - 1.6 * abs(u), 2))
        T.dot(x, e0 + deep + sag, 'mi_teal', whole(s - 1.6 if int(x - cx + 60) % 4 != 2 else 0.8, 2))


# ---- the player

UPPER = {
    'rest': ['....hhhhh..........', '...Hhhhhhh.........', '...Hhhhhss.........', '...Hhhsssss........', '...Hhdsslls........', '....hdssssS........', '....ddsssmgG.......', '.....dds...gG......', '...tttdd...gG......',
             '...Ttttttt.gG......', '...Tttttudds.G.....', '...Ttttttu.gG..GGG.', '...TttuSsu.gG.gGGo.', '...TtttsSSsgG.gGo..', '...Ttttuusssg.gG...', '...ttttttu.sggGo...', '...tttttt...ogo....'],
    'low': ['...................', '.....hhhhh.........', '....Hhhhhhh........', '....Hhhhhss........', '....Hhhsssss.......', '....Hhdsslls.......', '.....hdssssS.......', '.....ddsssmgG......', '...ttttdd..gG......',
            '...Ttttttt..gG.....', '...Tttttudds.G.....', '...Ttttttu..gG..GGG', '...TttuSsu..gG.gGGo', '...TtttsSSsg.G.gGo.', '...Ttttuusssg.gG...', '...ttttttu.sggGo...', '...tttttt...ogo....'],
    'high': ['..hhhhh............', '.Hhhhhhh...........', '.Hhhhssss..........', '.Hhhsslls..........', '.Hhdsssss..........', '..hddsssmgG........', '...ddss...gG.......', '...ddd....gGG......', '..tttt.....gG....GG',
             '...Ttttttdds.G..gGG', '...Tttttt..sgG..gGo', '...Ttttttu..gGG.gG.', '...TttuSsu...gG.gG.', '...TtttsSSsss.GgGo.', '...Ttttuu.sssggGo..', '...ttttttu...ogo...', '...tttttt..........'],
}
LEGS = ['...Bbbbbbb', '...Bbbbbbb', '...Bbbcbbb', '...Bbb.bbb', '...Bbb..bb', '...Bbc..bb', '...www..www']
PLAYER_INK = dict(h=('mi_fur', 0.6), H=('mi_fur', 2.4), s=('mi_skin', 4.4), S=('mi_skin', 5.6), d=('mi_skin', 2.8), l=('mi_skin', 1.8), m=('mi_skin', 3.0), t=('mi_teal', 4.6), T=('mi_teal', 7.2), u=('mi_teal', 2.6),
                  g=('mi_detroit_gold', 6.0), G=('mi_detroit_gold', 8.0), o=('mi_detroit_gold', 3.4), b=('mi_denim', 2.4), B=('mi_denim', 5.2), c=('mi_denim', 1.0), w=('mi_detroit_cloth', 7.0))
PHRASE = [(0, 'rest'), (6, 'low'), (13, 'rest'), (15, 'high'), (24, 'rest')]     # one phrase a loop: he leans into it, rises with the horn and settles back


def player(T, x, foot, p):
    for i in range(4, 15):                                              # his shadow, away from the lamp
        for j in range(1 + (i < 12)):
            if foot + j < N:
                T.dot(x + i + j, foot + j, 'mi_detroit_stone', 1.8)
    pose = [n for a, n in PHRASE if p >= a][-1]
    T.sprite(LEGS, x, foot, PLAYER_INK)
    T.sprite(UPPER[pose], x, foot - len(LEGS), PLAYER_INK)


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 1.0), (10, 2.6), (19, 4.6), (25, 6.6), (30, 8.2)], shore=29, edge=45,
               trees=[(36, 37, 4.6, 0.8), (40, 34, 4.4, 0.4), (60, 33, 5.4, 0), (64, 38, 5.0, 0)],
               lights=[(8, 2, 'mi_lamp', 6.0, 7, 2), (17, 5, 'mi_lamp', 7.6, 10, 3), (22.5, 2, 'mi_aqua', 5.6, 12, 4), (27, 3, 'mi_lamp', 6.4, 14, 5), (32.5, 3, 'mi_coral', 6.6, 14, 6)],
               lamp=(1, 58, 32), pool=(9, 61), ring=(47, 55), carousel=(48, 39, 53, 13, 9, 3), player=(3, 62), ship=33, to=36),
    False: dict(sky=[(0, 1.0), (10, 2.4), (22, 4.4), (30, 6.2), (38, 8.2)], shore=39, edge=50,
                trees=[(39, 45, 4.0, 0.8), (42, 42, 4.0, 0.4), (61, 40, 5.0, 0)],
                lights=[(7, 4, 'mi_lamp', 7.2, 6, 3), (23, 3, 'mi_coral', 6.4, 9, 6), (28.5, 2, 'mi_aqua', 5.6, 9, 4), (34, 3, 'mi_lamp', 6.6, 9, 8)],
                lamp=(1, 60, 41), pool=(12, 61), ring=(49, 57), carousel=(50, 45, 57, 11, 8, 3), player=(8, 62), ship=43, to=37),
}


def towers(T, art):
    if art:
        block(T, [(31, 35, 19), (32, 34, 17)], 29, 1, 4.0, 2.0)
        block(T, [(36, 43, 16), (37, 42, 11), (38, 41, 8)], 29, 2, 4.8, 2.2, crown=10)
        block(T, [(45, 51, 18), (46, 51, 13)], 29, 2, 4.2, 1.8)
        block(T, [(53, 59, 12), (54, 58, 9), (55, 57, 7)], 29, 2, 5.0, 2.4)
        block(T, [(60, 63, 20)], 29, 1, 3.8, 2.0)
        drum(T, 4, 7, 14, 29)
        drum(T, 22, 7, 13, 29)
        drum(T, 12, 9, 8, 29)
        drum(T, 13, 7, 3, 9, 1.2)
        lit(T, [(13, 10, 7, 8.6)])
        lit(T, [(14, 14, 3, 8.0), (13, 18, 2, 7.0), (16, 17, 2, 6.4), (14, 22, 4, 7.6), (18, 25, 2, 6.2), (15, 6, 2, 7.0), (5, 18, 2, 7.6), (7, 22, 3, 7.0), (5, 25, 2, 6.4), (23, 17, 3, 7.6), (25, 21, 2, 6.6), (23, 24, 2, 7.8)])
        lit(T, [(38, 14, 1, 7.6), (40, 18, 1, 7.0), (38, 21, 1, 6.8), (47, 16, 1, 7.6), (49, 21, 1, 6.6), (55, 13, 1, 7.4), (57, 17, 1, 7.4), (54, 20, 1, 6.4), (33, 21, 1, 7.2), (61, 23, 1, 7.4)])
        T.put((YY == 28) & (XX < 36), 'mi_stone', 3.4)
        T.put(YY == 29, 'mi_stone', 1.4)
        lit(T, [(2, 28, 3, 7.4), (8, 28, 5, 6.4), (15, 28, 4, 8.0), (21, 28, 2, 6.4), (26, 28, 5, 7.4), (33, 28, 2, 6.4)])
    else:
        block(T, [(20, 25, 34), (21, 25, 32)], 39, 1, 3.8, 1.8)
        block(T, [(26, 33, 31), (27, 32, 28), (28, 31, 26)], 39, 2, 4.8, 2.2, crown=10)
        block(T, [(34, 40, 33)], 39, 2, 3.8, 1.8)
        block(T, [(42, 48, 30), (43, 47, 27)], 39, 2, 5.0, 2.4)
        block(T, [(57, 63, 24), (58, 62, 21), (59, 61, 19)], 39, 2, 4.8, 2.2, crown=10)
        drum(T, -2, 5, 25, 39)
        drum(T, 12, 6, 25, 39)
        drum(T, 4, 7, 17, 39)
        drum(T, 5, 5, 12, 18, 1.2)
        lit(T, [(5, 19, 5, 8.6)])
        lit(T, [(5, 23, 3, 7.8), (7, 27, 2, 6.6), (5, 31, 3, 7.4), (8, 35, 2, 6.4), (13, 29, 2, 7.6), (14, 33, 2, 6.6), (0, 30, 2, 7.0), (22, 35, 1, 7.2), (28, 31, 1, 7.4), (30, 35, 1, 6.8), (36, 35, 1, 7.4), (38, 36, 1, 6.4), (59, 26, 1, 7.4), (61, 30, 1, 6.6)])
        T.put((YY == 38) & (XX < 42), 'mi_stone', 3.4)
        T.put(YY == 39, 'mi_stone', 1.4)
        lit(T, [(1, 38, 3, 7.4), (7, 38, 4, 8.0), (13, 38, 3, 6.4), (20, 38, 3, 7.4), (27, 38, 4, 6.4), (35, 38, 2, 7.4)])


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    towers(T, art)
    water(T, P['shore'], P['edge'])
    streaks(T, P['lights'], P['shore'], p)
    ship(T, (2 * p + 42) % 64 - 18, P['ship'], P['to'])
    trees(T, P['trees'])
    walk(T, P['edge'], P['pool'], P['ring'])
    lamp(T, *P['lamp'])
    carousel(T, P['carousel'], p)
    player(T, *P['player'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'riverfront')


if __name__ == '__main__':
    for name, top in SAFE_LIGHT.items():
        if top is not None:
            assert min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in TEXT_LIGHT for i in range(round(top * 10) + 1)) >= 4.55, name
    skies = {'night': [(y, pk.shade('mi_detroit_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
