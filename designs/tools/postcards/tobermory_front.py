"""tobermory-front: Tobermory's painted houses in one curving row along the harbour street at dusk, whole and upside down in the still water, a fishing boat coming in, an otter on the slip; United Kingdom, on a 64x64
LED panel.

The picture. Seen from above the slip in the near corner: the street runs away from us round the bay, largest at the left edge and turning to face us as it shrinks. Tall, plain, flat fronts of two and three storeys stand wall to
wall, each its own strong colour, with rows of plain windows, a few lit, slate roofs, gabled dormers at the wall head and brick stacks on the party walls. A dark wooded hill rises steeply behind; past its shoulder the last light
lies low, lemon under blue-green under violet. Below the quay the row hangs upside down in the harbour, darker and softer, breaking into level dashes toward us, each lamp a string of short gold dashes straight under itself.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The boat comes in at the right edge (pose 19), crosses at 3 px a pose with her deck light on and one person on the deck, and goes out at the
left (pose 16) to a berth out of the picture; a lap of 96 columns brings her round to frame 0. Her wake opens in a V and shakes the reflections, which settle in about ten poses (`stir`). The otter eats a fish from its paws (poses
20-27), looks up as she passes (28-3), slides off the slip (4-5), leaves a ring of ripples, swims (8-12), climbs out with another fish (13-15), shakes (16-19) and eats again. Five windows go out and come on again, each at its own
time (`LIGHTS`); the lamps stay lit.

The face. The clock and the date stand on plain violet and blue sky (uk_tobermory_sky steps 0.8-3.4). The row stands in rows 32 to 43 with its double below, the hill's top on row 28 and below under the text; only its shoulder at the
left edge (columns 0-9) rises to row 24.

The place. Main Street's older buildings are listed as two to three and a half storeys, painted rubble or harl under slate, with gabled dormers (Historic Environment Scotland's entries for the Mishnish Hotel, Black's Land and the
old post office). The picture is an invented row in that manner, not a survey: no real building, its colour or its place is copied, and the clock tower, the churches, every sign and every name are left out.

Scale. The eye is 8 m over the water. Art: horizon row 22; the front at 1.92 px a metre at the left edge falling to 0.80 (a three-storey house 12 m to its ridge is 24 rows, then 10); the boat 25 px at 3.4 px a metre, so about
7.5 m, a small creel boat; the person's head and chest over the rail, drawn a quarter larger so that they read. Face: horizon row 38, 1.10 to 0.585 px a metre, the boat 17 px for about 9 m. The otter is 17 px in the art and 11 on
the face, nose to tail, for its 1.1 m: the slip stands well above the water and close to us, and the animal is drawn about twice as large as the water beside it would give.

From the series' opener (cotswold_frost.py): the uk_* ramps, the light text pair, beat, vn, ease, whole, colours, Tones, box, shifted. Its own: five ramps, `scale` and `row_of` (a street round a bay from one curve), `house`,
`hill`, `front`, `lamps`, `mirror`, `harbour`, `stir`, `wake`, `boat`, `slip`, `otter`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tobermory-front'
FRAMES, SPEED = 48, 200
META = {"title": "Tobermory", "category": "creative",
        "description": "Dusk on the Isle of Mull: Tobermory's painted houses curve round the harbour and hang upside down in the still water, while a fishing boat comes in and an otter watches. "
                       "#tobermory #isleofmull #pixelart"}
# the series' light text pair, for dusk, sunset and lamplight
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_basalt': pk.make_ramp(['#0C1018', '#1E2630', '#38424A', '#62645E', '#9E947C', '#DECCA2']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    'uk_pantile': pk.make_ramp(['#2A1A2E', '#5A2C3A', '#94423A', '#C46444', '#E69260', '#FACC9C']),
    'uk_brick': pk.make_ramp(['#28182A', '#522A38', '#80423E', '#AC6450', '#D29272', '#F2C8A4']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    'uk_paint_red': pk.make_ramp(['#2A1230', '#661C34', '#A4302E', '#D25440', '#F08E68', '#FFCCA8']),
    'uk_paint_yellow': pk.make_ramp(['#3A3048', '#7A6048', '#BC9038', '#E8BC48', '#FADC84', '#FFF4C8']),
    'uk_paint_blue': pk.make_ramp(['#141E48', '#243E7A', '#3E68A8', '#6E98C4', '#AACADC', '#E8F0EA']),
    'uk_paint_green': pk.make_ramp(['#10242E', '#1E4844', '#357058', '#669A70', '#A6C69A', '#E4EECC']),
    'uk_paint_rose': pk.make_ramp(['#34223E', '#6A425E', '#A66A7C', '#D49894', '#F2C4B0', '#FFE8D4']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    # this dusk: violet overhead (0-3), blue (4-5), blue-green (6-7), the last light, pale lemon to peach (8-10)
    'uk_tobermory_sky': pk.make_ramp(['#1E1C48', '#353670', '#456698', '#64A0A8', '#C8CCA4', '#FFD49A']),
    # the still harbour at dusk, blue-green
    'uk_tobermory_water': pk.make_ramp(['#0A1630', '#142A4A', '#23486A', '#3E7088', '#74A2A8', '#BCD2C4']),
    # Scottish slate at dusk, blue-violet grey
    'uk_tobermory_slate': pk.make_ramp(['#161830', '#2C3352', '#4A5474', '#727C96', '#A2A8B4', '#D8D4CC']),
    # the wooded hill against the light
    'uk_tobermory_wood': pk.make_ramp(['#0A1420', '#14262E', '#22403C', '#3A5E48', '#648058', '#A4AE78']),
    # wet otter fur: near black, umber, a sheen; the pale throat at 7-9
    'uk_otter': pk.make_ramp(['#120C12', '#2E1E1E', '#523628', '#7E563A', '#B48E66', '#E8D2AC']),
})
FINE = ('uk_tobermory_sky', 'uk_tobermory_water', 'uk_foam')   # quarter steps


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


# ---- the plan of each version

RED, YELLOW, BLUE, WHITE, BLACK, PINK, GREEN = (('uk_paint_red', 3.6), ('uk_paint_yellow', 4.6), ('uk_paint_blue', 5.4), ('uk_white', 5.4), ('uk_iron', 1.7), ('uk_paint_rose', 5.2),
                                                       ('uk_paint_green', 4.6))
# A house: (first column, last column, storeys, colour, window columns (dx, width), door dx, dormers dx, chimney dx and width, lit windows {(storey, window): light}).
# Storey 0 is the street's. A light: '+' always lit, else a letter of LIGHTS.
PLAN = {
    True: dict(
        horizon=22, eye=8.0, near=1.92, far=0.80, bend=(52, 1.7), quay=2.0, sky=[(0, 1.6), (5, 3.6), (10, 5.8), (15, 7.8), (22, 9.4)], glow=(60, 16, 0.8),
        hill=[(0, 4), (7, 2), (15, 2), (22, 5), (29, 6), (36, 6), (43, 8.6), (49, 12), (54, 13.6), (59, 16.5), (63, 19)], hill_mirror=26.5,
        houses=[(0, 7, 3, WHITE, [(0, 2), (4, 2)], 7, [3], (6, 2), {(2, 1): 'a', (0, 0): '+'}),
                (8, 18, 3, YELLOW, [(1, 2), (5, 2), (8, 2)], 5, [4], (9, 3), {(1, 0): '+', (0, 2): 'b'}),
                (19, 27, 2, BLACK, [(1, 2), (4, 1), (7, 1)], 4, [3], (7, 2), {(1, 2): 'c', (0, 0): '+'}),
                (28, 35, 3, BLUE, [(1, 2), (5, 1)], 5, [3], (6, 2), {(2, 0): '+', (0, 0): 'd'}),
                (36, 42, 3, RED, [(1, 1), (4, 1)], 1, [], (5, 2), {(1, 1): '+', (2, 0): '+'}),
                (43, 48, 2, PINK, [(1, 1), (4, 1)], 4, [2], (4, 2), {(1, 0): '+'}),
                (49, 54, 3, GREEN, [(1, 1), (4, 1)], 1, [], (4, 2), {(1, 1): 'e'}),
                (55, 60, 2, YELLOW, [(1, 1), (4, 1)], 4, [2], (4, 1), {(1, 1): '+'})],
        lamps=[7, 18, 27, 35, 42, 48, 54], boat=dict(at=24, foot=49), slip=[(64, 49), (45, 54), (37, 64), (64, 64)], otter=(46, 62), edge=(39, 62), swim=(22, 60)),
    False: dict(
        horizon=38, eye=8.0, near=1.10, far=0.585, bend=(52, 1.75), quay=1.7, sky=[(0, 0.8), (12, 1.9), (25, 3.4), (29, 5.0), (34, 8.0), (39, 9.4)], glow=(60, 34, 0.8),
        hill=[(0, 25), (5, 26), (10, 28.6), (18, 28.2), (25, 29.6), (33, 29.4), (41, 31), (47, 33), (53, 33.4), (59, 35), (63, 36.5)], hill_mirror=41.0,
        houses=[(0, 4, 3, PINK, [(0, 1), (2, 1)], 4, [2], (4, 2), {(1, 0): '+'}),
                (5, 11, 3, WHITE, [(1, 1), (3, 1), (5, 1)], 1, [3], (5, 2), {(2, 2): 'a', (0, 1): '+'}),
                (12, 18, 3, YELLOW, [(1, 1), (3, 1), (5, 1)], 3, [], (5, 2), {(1, 0): '+', (0, 2): 'b'}),
                (19, 24, 2, BLACK, [(1, 1), (4, 1)], 4, [2], (4, 2), {(1, 1): 'c', (0, 0): '+'}),
                (25, 30, 3, BLUE, [(1, 1), (4, 1)], 5, [], (4, 2), {(2, 0): '+', (0, 1): 'd'}),
                (31, 36, 3, RED, [(1, 1), (4, 1)], 1, [], (4, 2), {(1, 1): '+'}),
                (37, 42, 2, PINK, [(1, 1), (4, 1)], 4, [2], (4, 2), {(1, 0): '+'}),
                (43, 47, 3, GREEN, [(0, 1), (3, 1)], None, [], (3, 2), {(1, 1): 'e'}),
                (48, 52, 2, YELLOW, [(0, 1), (3, 1)], None, [], (3, 1), {(1, 1): '+'}),
                (53, 57, 2, WHITE, [(0, 1), (3, 1)], None, [], (3, 1), {(1, 0): '+'})],
        lamps=[4, 11, 18, 24, 30, 36, 42, 47], boat=dict(at=30, foot=53), slip=[(64, 54), (51, 57), (45, 64), (64, 64)], otter=(52, 62), edge=(47, 62), swim=(35, 61)),
}
LIGHTS = dict(a=(2, 14), b=(11, 22), c=(6, 25), d=(17, 28), e=(20, 9))
FADE = 3.0
X = np.arange(N, dtype=float)


def light(name, p):
    """How bright a window is at pose p, 0 to 1: it goes out at one pose and comes on again at another, over three poses each, round the loop."""
    if name == '+':
        return 1.0
    off, on = LIGHTS[name]
    lit = (p - on) % BEATS
    out = (p - off) % BEATS
    return float(ease(lit / FADE)) if lit < out else float(1 - ease(out / FADE))


def scale(P, x):
    """Pixels to a metre along the front at column x: largest at the left edge, falling away as the street bends round the bay, and level where it faces us."""
    end, power = P['bend']
    return P['far'] + (P['near'] - P['far']) * np.clip(1 - np.asarray(x, float) / end, 0, 1) ** power


def row_of(P, x, h):
    """The row of a point h metres over the water on the front at column x."""
    return P['horizon'] - scale(P, x) * (h - P['eye'])


def waterline(P):
    """For each column, the first row of water."""
    return np.round(row_of(P, X, 0.0)).astype(int)


def span(P, a, b, top, foot):
    """The columns a to b between two heights (metres over the water, or arrays by column), stepped row by row as they recede."""
    t = np.round(row_of(P, X, top))
    f = np.round(row_of(P, X, foot))
    return (XX >= a) & (XX <= b) & (YY >= t[None, :]) & (YY < f[None, :])


STOREY = 3.0


def house(T, P, spec, p):
    """One tall plain house: a flat painted front with its windows in rows, a slate roof, dormers, a big stack at the party wall."""
    a, b, n, (wall, tone), wins, door, dormers, (cx, cw), lit = spec
    q = P['quay']
    eave = q + n * STOREY + 0.5
    ridge = eave + 2.9
    s = float(scale(P, (a + b) / 2))
    roof = span(P, a, b, ridge, eave)
    T.put(roof, 'uk_tobermory_slate', 3.4 + 0.7 * (vn(XX / 2.0, YY * 1.4, 1.0, 11) - 0.5))
    top = np.round(row_of(P, X, ridge))
    T.put(roof & (YY == top), 'uk_tobermory_slate', 5.4)
    front = span(P, a, b, eave, q)
    T.put(front, wall, tone)
    et = np.round(row_of(P, X, eave))
    T.put(front & (YY == et), wall, tone - 1.3 if wall != 'uk_iron' else 0.8)
    T.put(front & (XX == b), wall, tone - 1.2 if wall != 'uk_iron' else 0.8)
    wh = max(1, int(round(1.6 * s)))
    for k in range(n):
        for i, (dx, w) in enumerate(wins):
            x = a + dx
            if k == 0 and (door is not None and x <= a + door < x + w or s < 0.7 and (k, i) not in lit):
                continue
            mid = x + (w - 1) / 2
            t = int(round(float(row_of(P, mid, q + k * STOREY + 2.35))))
            on = box(x, t, x + w - 1, t + wh - 1) & front
            v = light(lit[(k, i)], p) if (k, i) in lit else 0.0
            if v > 0.02:
                T.put(on, 'uk_lamp', 0.4 + 5.6 * v)
            elif wall == 'uk_iron':
                T.put(on, 'uk_tobermory_slate', 6.0)
            else:
                T.put(on, 'uk_iron', 1.6)
    if door is not None:
        x = a + door
        foot = int(round(float(row_of(P, x, q))))
        T.put(box(x, foot - max(2, int(round(2.1 * s))), x, foot - 1), 'uk_wood' if wall != 'uk_iron' else 'uk_cloth_red', 2.0 if wall != 'uk_iron' else 3.6)
    for dx in dormers:
        x = a + dx
        e = int(round(float(row_of(P, x, eave)))) - (2 if s > 1.4 else 1)
        face = (wall, tone + 0.4) if wall != 'uk_iron' else ('uk_white', 4.4)
        if s > 1.0:                                                       # a gabled dormer that rises from the wall head
            T.put(box(x - 1, e, x + 1, e + 2) & (YY <= et), *face)
            T.put(box(x, e - 1, x, e - 1), *face)
            T.put(box(x, e, x, e + (s > 1.4)), 'uk_iron', 1.4)
            for u, v in ((x - 1, e - 1), (x + 1, e - 1), (x, e - 2)):
                T.dot(u, v, 'uk_tobermory_slate', 5.6)
        else:
            T.put(box(x, e, x + 1, e), *face)
            T.put(box(x, e, x, e), 'uk_iron', 1.4)
    x = a + cx
    r = int(round(float(row_of(P, x, ridge))))
    tall = max(2, int(round(1.7 * s)))
    T.put(box(x, r - tall, x + cw - 1, r), 'uk_brick', 2.8)
    T.put(box(x, r - tall, x, r), 'uk_brick', 4.4)
    T.put(box(x, r - tall, x + cw - 1, r - tall), 'uk_granite', 4.0)
    T.put(box(x, r - tall - 1, x, r - tall - 1), 'uk_pantile', 5.0)
    if cw > 2:
        T.put(box(x + 2, r - tall - 1, x + 2, r - tall - 1), 'uk_pantile', 4.4)


def hill(P):
    """The wooded hill's top row by column, ragged with crowns."""
    top = np.interp(X, [c for c, _ in P['hill']], [r for _, r in P['hill']])
    return np.round(top + 1.7 * (vn(X / 3.0, 0 * X, 1.0, 3) - 0.5) + 0.9 * (vn(X / 1.3, 0 * X, 1.0, 8) - 0.5))


def back(P):
    """The sky and the hill, which stand far behind the street."""
    gx, gy, up = P['glow']
    halo = up * np.clip(1 - np.hypot((XX - gx) / 26, (YY - gy) / 12), 0, 1)
    im = colours('uk_tobermory_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]) + halo, 4))
    T = Tones()
    top = hill(P)
    on = (YY >= top[None, :]) & (YY < P['horizon'] + 12)
    T.put(on, 'uk_tobermory_wood', 1.4)
    for i in range(150):                                                  # rounded crowns, the farthest first, each a little lit on the side of the last light
        cx, v = 66 * float(_hash(i, 1, 5)) - 1, (i + float(_hash(i, 2, 5))) / 150
        cy = float(np.interp(cx, X, top)) + 1.6 + v * 20
        r = 1.9 + 1.7 * float(_hash(i, 3, 5))
        e = np.hypot((XX - cx) / r, (YY - cy) / (0.85 * r))
        T.put(on & (e < 1), 'uk_tobermory_wood', 1.7 + 0.9 * float(_hash(i, 4, 5)) + 1.0 * np.clip(((XX - cx) * 0.6 - (YY - cy)) / r, -0.7, 1))
    T.put(on & (YY == top[None, :]), 'uk_tobermory_wood', 3.2)
    T.lay(im)
    return im


def front(P, p):
    """The street: houses, quay and lamps, as tones; what is not painted is open to the hill."""
    T = Tones()
    for spec in P['houses']:
        house(T, P, spec, p)
    end = P['houses'][-1][1]
    q = P['quay']
    w = waterline(P)[None, :]
    wall = span(P, 0, end + 2, q, 0.0)
    T.put(wall, 'uk_granite', 2.3 + 0.9 * (vn(XX, YY * 2, 2.6, 3) - 0.5))
    along = XX <= end + 2
    lip = np.minimum(np.round(row_of(P, X, q))[None, :], w - 2)
    T.put(along & (YY == lip), 'uk_granite', 4.4)
    T.put(along & (YY == w - 1), 'uk_granite', 1.2)
    shore = (XX > end + 2) & (YY >= w - 2 - 1.0 * (vn(XX, 0 * XX, 1.6, 4) > 0.5)) & (YY < w)
    T.put(shore, 'uk_basalt', 2.4 + 2.0 * (vn(XX, YY, 1.5, 9) - 0.5))
    return T


def lamps(im, P):
    """The street lamps on the quay's edge, each with its own small pool on the wall behind."""
    for x in P['lamps']:
        s = float(scale(P, x))
        foot = int(round(float(row_of(P, x, P['quay']))))
        tall = max(3, int(round(4.2 * s)))
        far = np.hypot((XX - x), (YY - (foot - tall)) * 0.9)
        k = (0.30 * np.clip(1 - far / (2.0 + 2.2 * s), 0, 1) * (YY <= foot))[..., None]
        im[:] = im * (1 - k) + colours('uk_lamp', np.array(5.4)) * k
        im[box(x, foot - tall + 1, x, foot)] = colours('uk_iron', np.array(1.0))
        im[box(x, foot - tall, x, foot - tall + (s > 1.2))] = colours('uk_lamp', np.array(8.6))


def mirror(P, far, near, on):
    """The still water: the street upside down about its own waterline, column by column, and the hill and sky, far behind, about their own."""
    w = waterline(P)
    out = np.zeros((N, N, 3))
    hm = P['hill_mirror']
    for y in range(N):
        r = 2 * w - 1 - y
        ok = (r >= 0) & (r < N)
        rr = np.clip(r, 0, N - 1)
        b = int(np.clip(round(2 * hm - y), 0, N - 1))
        line = far[b].copy()
        hit = ok & on[rr, X.astype(int)]
        line[hit] = near[rr, X.astype(int)][hit]
        out[y] = line
    return out


STEP, LAP = 3, 3 * BEATS               # the boat's way in pixels a pose, and once round


def boat_x(art, p):
    """The column of the boat's bow at pose p: she comes in at the right edge and goes out at the left, to a berth out of the picture; a lap of 96 columns brings her round to frame 0."""
    n = len(BOAT[art][0])
    return (PLAN[art]['boat']['at'] - STEP * p + n) % LAP - n


def passed(art, p):
    """For each pixel, how many poses ago the boat's bow went by its column."""
    return ((XX - boat_x(art, p)) % LAP) / STEP


def stir(art, p):
    """How strongly the boat's wake still shakes the water: full in the V behind her, dying away in about ten poses."""
    foot = PLAN[art]['boat']['foot']
    age = passed(art, p)
    near = 1.0 if art else 0.7
    inside = (YY > foot - 1 - near * 0.45 * age) & (YY < foot + 2 + near * 0.9 * age)
    return np.where(inside & (age > 0.5), np.exp(-age / 6.0), 0.0)


def harbour(P, art, m, p):
    """The still water: the mirrored picture softened, darkened toward blue-green, and near us broken into level dashes; the wake throws the dashes about and they settle."""
    w = waterline(P)[None, :]
    d = np.maximum(YY - w, 0)
    wide = np.pad(m, ((1, 1), (2, 2), (0, 0)), mode='edge')
    soft = 0.5 * wide[1:-1, 2:-2] + 0.25 * (wide[1:-1, 1:-3] + wide[1:-1, 3:-1])
    far = 0.34 * wide[1:-1, 2:-2] + 0.21 * (wide[1:-1, 1:-3] + wide[1:-1, 3:-1]) + 0.12 * (wide[1:-1, :-4] + wide[1:-1, 4:])
    u = np.clip((d - 8) / 12.0, 0, 1)[..., None]
    soft = soft * (1 - u) + far * u
    keep = np.clip(1 - (d - 2) / (8.0 if art else 6.0), 0, 1)[..., None]
    m = m * keep + soft * (1 - keep)
    pair = YY // 2
    late = pair % 4                                                       # a quarter of the pairs of rows move at a time
    t = (p + late) // 4 * 4 - late
    s = np.clip((d - (4 if art else 3)) / (14.0 if art else 9.0), 0, 1.2) * np.sin(2.4 * pair + 0.8 * np.sin(2 * np.pi * t / BEATS + 1.7 * pair))
    s = s + 3.0 * stir(art, p) * np.sin(2.6 * pair + 0.12 * XX + 1.3 * (p // 2))
    col = np.clip(XX + np.round(s), 0, N - 1).astype(int)
    m = m[YY.astype(int), col]
    sky = colours('uk_tobermory_water', whole(4.6 - 0.035 * d, 4))
    gap = vn(XX / 5.5 + 0.9 * np.sin(1.7 * pair), pair * 1.0, 1.0, 41)      # level slots of open water, more of them near us
    k = 0.55 * np.clip((gap - (0.92 - 0.018 * d)) * 7, 0, 1)[..., None]
    m = m * (1 - k) + sky * k
    a = np.clip((0.27 if art else 0.36) + 0.006 * d + 0.03 * np.maximum(d - 2 * STOREY * 1.9 * scale(P, XX) - 4, 0), 0, 0.72)[..., None]
    return m * (1 - a) + colours('uk_tobermory_water', whole(2.6 - 0.02 * d, 4)) * a


def lamp_dashes(im, P, art, p):
    """Each lamp doubled in the water straight under itself, as short level dashes that spread and fade toward us."""
    w = waterline(P)
    shake = stir(art, p)
    for i, x in enumerate(P['lamps']):
        s = float(scale(P, x))
        up = 2 + int(round(4.2 * s))
        for j in range(min(5, 2 + int(round(1.7 * s)))):
            y = int(w[x] + up - 1 + j * (2 if j < 3 else 3) - (j > 3))
            if y >= N:
                continue
            half = (0.4, 0.4, 0.9, 0.4, 1.0, 0.4)[j]
            off = int(round((0.55 if j > 1 else 0) * np.sin(2.2 * j + i) + 2.4 * shake[y, x] * np.sin(2.6 * (y // 2) + 1.3 * (p // 2))))
            on = (YY == y) & (np.abs(XX - x - off) <= half)
            k = 0.85 - 0.11 * j
            im[on] = im[on] * (1 - k) + colours('uk_lamp', np.array(6.4 - 0.5 * j)) * k


def wake(im, art, p):
    """The V: a pale edge on either side that opens behind her and fades, and a churned line at her stern."""
    foot = PLAN[art]['boat']['foot']
    n = len(BOAT[art][0])
    age = passed(art, p)
    back = age * STEP
    r = vn((back + 3 * (p % 2)) / 4.0, YY, 1.0, 31)
    near = 1.0 if art else 0.7
    for arm, a in ((foot - 1 - near * 0.115 * back, 0.7), (foot + 1.5 + near * 0.24 * back, 0.9)):
        for shift, ramp, step in ((0, 'uk_foam', 5.4), (1, 'uk_tobermory_water', 1.0)):
            on = (np.round(arm) + shift == YY) & (back > 1) & (back < 58) & (r > 0.22)
            k = (a * (0.8 if shift else 1) * np.exp(-back / 30.0))[..., None]
            im[on] = (im * (1 - k) + colours(ramp, np.full((N, N), step)) * k)[on]
    on = (back > n - 2) & (back < n + 12) & (np.abs(YY - foot) <= 0.5) & (r > 0.3)
    k = (0.7 * np.clip(1 - (back - n) / 12, 0, 1))[..., None]
    im[on] = (im * (1 - k) + colours('uk_foam', np.full((N, N), 5.0)) * k)[on]


BOAT = {True: ['........l................',
               '........m................',
               '........m................',
               '.....WWWWWWWW............',
               '.....gvLLLvv.............',
               '.....gvLLLvv.............',
               'c....vvvvvvv.............',
               'ccc..vvvvvvv...........cc',
               '.HcccvvvvvvvccccccccccccH',
               '.HHHHccccccccHHHHHHHHHHHh',
               '..HHHHHHHHHHHHHHHHHHHHHHh',
               '..hHHHHHHHHHHHHHHHHHHHhh.',
               '...rrrrrrrrrrrrrrrrrrrr..'],
        False: ['......l..........',
                '......m..........',
                '...WWWWWW........',
                '...vgvLLv........',
                'c..vgvLLv........',
                'cc.vvvvvv.......c',
                '.HccccccccccccccH',
                '.HHHHHHHHHHHHHHHh',
                '..rrrrrrrrrrrrrr.']}
SKIPPER = {True: ['..nnn.', '..sSj.', '.sSSj.', '..oooo', '.oOooo', 'So.ooo', '...ooo'], False: ['.nn', 'sSj', 'ooo', 'Ooo', 'ooo']}
INK = dict(l=('uk_lamp', 9.4), m=('uk_iron', 5.0), W=('uk_white', 7.4), v=('uk_white', 5.6), g=('uk_iron', 1.6), L=('uk_lamp', 6.2), c=('uk_white', 6.8), H=('uk_hull', 2.6), h=('uk_hull', 1.4), r=('uk_paint_red', 3.0),
           j=('uk_hair', 4.4), n=('uk_white', 6.0), S=('uk_skin', 4.0), s=('uk_skin', 5.6), o=('uk_cloth_red', 5.0), O=('uk_cloth_red', 3.4), k=('uk_jackdaw', 0.4))


def boat(im, art, p):
    """The fishing boat bound to the left, her wheelhouse forward, the deck light on a short mast behind it, one person on the lit deck; and her own dark double in the water."""
    P = PLAN[art]
    x0, foot = boat_x(art, p), P['boat']['foot']
    T = Tones()
    T.sprite(BOAT[art], x0, foot, INK)
    body = SKIPPER[art]
    T.sprite(body, x0 + (15 if art else 11), foot - (5 if art else 3), INK)
    keep = T.copy()
    hull = Tones()
    hull.sprite(BOAT[art], x0, foot, INK)
    T = keep
    draw = im.copy()
    T.lay(draw)
    for y in range(foot + 1, min(N, foot + (11 if art else 7))):          # her double, softer with depth
        src = 2 * foot + 1 - y
        s = int(round((0.6 + 0.10 * (y - foot)) * np.sin(2.2 * y + 1.3 * (p // 2))))
        on = np.roll(T.step[src] >= 0, s)
        k = 0.62 - 0.035 * (y - foot)
        im[y][on] = im[y][on] * (1 - k) + (np.roll(draw[src], s, axis=0)[on] * 0.62 + colours('uk_tobermory_water', np.array(1.4)) * 0.2) * k
    T.lay(im)
    lx, ly = x0 + (14 if art else 10), foot - (7 if art else 5)              # the deck light falls aft, on the deck and the one who stands there
    far = np.hypot((XX - lx) / 1.5, YY - ly)
    k = (0.16 * np.clip(1 - far / (6 if art else 4), 0, 1) * ((T.step >= 0) & (XX > x0 + (8 if art else 6))))[..., None]
    im[:] = im * (1 - k) + colours('uk_lamp', np.array(7.0)) * k


def slip(im, art):
    """The near corner: a stone slip running down into the water, wet and weedy at its foot."""
    pts = PLAN[art]['slip']
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY + 0.5) != (yj > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    T = Tones()
    (ax, ay), (bx, by), (cx, cy) = pts[0], pts[1], pts[2]
    wet = np.minimum(XX - (bx + (cx - bx) * (YY - by) / (cy - by)), 99)      # how far up from the water's edge
    slope = (ay - by) / (ax - bx)
    course = (YY - slope * (XX - bx) - by)                                 # rows of setts, running down the slip
    stone = vn(XX / 3.0 + 3.1 * np.floor(course / 2), np.floor(course / 2) * 1.0, 1.0, 13)
    base = np.clip(2.2 + 0.16 * wet, 0, 4.4)
    T.put(on, 'uk_granite', base + 0.9 * (stone - 0.5))
    line = np.floor(course / 2)
    joint = (np.floor(course) % 3 == 2) & (vn(XX / 2.2, line * 3.0, 1.0, 17) > 0.42)
    T.lift(on & joint, -0.8)
    T.put(on & ~shifted(on, 0, 1), 'uk_granite', np.clip(3.4 + 0.13 * wet, 0, 5.0))
    T.put(on & (wet < 2.2), 'uk_tobermory_wood', 2.6)
    T.lay(im)


# The otter, facing left: long and low, a broad flat head with one small round ear, a pale throat, a thick tail that tapers. A second letter case is the wet sheen along its back.
OTTER = {
    True: {'look': ['.BBBE............',
                    '.fefbb...........',
                    'ktttbbb..........',
                    '..ttbbbBBBB......',
                    '..tbbbbbbbbBBB...',
                    '.Fpbbbbbbbbbbbb..',
                    'GFFpp.dbbb.bbbTTT',
                    '...........ddd.TT'],
           'eat': ['.......BBBB......',
                   '.BBBE.BbbbbBB....',
                   '.fefbbbbbbbbbB...',
                   'kttbbbbbbbbbbbb..',
                   'GFFpbbb.dbb.bbTTT',
                   '...pp......ddd.TT'],
           'chew': ['.......BBBB......',
                    '......BbbbbBB....',
                    '.BBBEbbbbbbbbB...',
                    '.fefbbbbbbbbbbb..',
                    'kttpbbb.dbb.bbTTT',
                    'GFFpp......ddd.TT'],
           'down': ['.........BBBB...',
                    '.....BBBBbbbbB..',
                    '.BBEBbbbbbbbbbTT',
                    '.febbbbbb.dbb.TT',
                    'kttbpp....dd....'],
           'rump': ['.....BBBB.....',
                    '...BBbbbbTT...',
                    '..bbbbbbb.TTT.'],
           'swim': ['.BBE.........',
                    '.fefb..BBB...',
                    'kttbbbbbbbbTT'],
           'rise': ['.BBE......',
                    '.fefb.....',
                    'kttbbB....',
                    'FFbbbbB...',
                    'G.pbbbbb..'],
           'out': ['.BBBE..........',
                   '.fefbbBBBB.....',
                   'kttbbbbbbbBB...',
                   'FFbbbbbbbbbbTT.',
                   'G..pp..ddbb..TT'],
           'shake': ['....BB..B......',
                     '.BBEbbBbbBB....',
                     '.fefbbbbbbbB...',
                     'kttbbbbbbbbbTT.',
                     '.t.pp..ddbb..TT'],
           'shook': ['.......BB......',
                     '..BEBBbbbbB.B..',
                     '.BfbbbbbbbbbTT.',
                     '.febbbbbbbbb.TT',
                     '.kttpp.ddbb....']},
    False: {'look': ['.BE........',
                     '.feb.......',
                     'kttbBBB....',
                     '.pbbbbbbB..',
                     'FFp.db.bbTT'],
            'eat': ['....BBB....',
                    '.BEBbbbbB..',
                    '.febbbbbb..',
                    'ktpp.db.bTT',
                    'FF.........'],
            'chew': ['....BBB....',
                     '..BBbbbbB..',
                     '.BEbbbbbb..',
                     '.fepbdb.bTT',
                     'FF.........'],
            'down': ['.....BBB...',
                     '.BEBbbbbT..',
                     '.febbb.bbTT',
                     'kt.p...d...'],
            'rump': ['...BBB...',
                     '..bbbbTT.',
                     '.bbbb..T.'],
            'swim': ['.BE......',
                     '.feb.BB..',
                     'ktbbbbbTT'],
            'rise': ['.BE....',
                     '.feb...',
                     'kttbB..',
                     'F.pbbb.'],
            'out': ['.BE......',
                    '.febBBB..',
                    'kttbbbbTT',
                    'F.p.db..T'],
            'shake': ['...B.BB..',
                      '.BEbbbbB.',
                      '.febbbbTT',
                      'ktp.db..T'],
            'shook': ['....BB...',
                      '.BBbbbbB.',
                      '.febbbbbT',
                      '.ktp.db.T']}}
FUR = dict(b=('uk_otter', 2.6), B=('uk_otter', 5.0), d=('uk_otter', 1.4), p=('uk_otter', 1.6), f=('uk_otter', 4.6), t=('uk_otter', 7.4), E=('uk_otter', 3.6), e=('uk_otter', 0.0), k=('uk_otter', 0.2), T=('uk_otter', 2.2), F=('uk_gull', 6.8), G=('uk_gull', 4.6))
# what it does at each pose: (sprite, where: s its place on the slip, e the water's edge, w the water; columns moved; facing right)
ACTS = {**{p: ('look', 's', 0, False) for p in (28, 29, 30, 31, 0, 1, 2, 3)}, 4: ('down', 's', -4, False), 5: ('rump', 'e', 0, False),
        8: ('swim', 'w', 1, False), 9: ('swim', 'w', -1, False), 10: ('swim', 'w', -3, False), 11: ('swim', 'w', -1, True), 12: ('swim', 'w', 2, True),
        13: ('rise', 'e', -1, True), 14: ('out', 'e', 2, True), 15: ('out', 's', 1, True), 16: ('shake', 's', 2, True), 17: ('shook', 's', 2, True), 18: ('shake', 's', 2, True), 19: ('shook', 's', 1, False),
        **{p: ('chew' if p % 4 == 2 else 'eat', 's', 0, False) for p in range(20, 28)}}


def rings(im, art, x, y, age, strong=1.0):
    """A ring of ripples that widens and fades on the water about (x, y); its near and far arcs only."""
    if age < 0 or age > 6:
        return
    r = (2.5 + 1.7 * age) * (1.0 if art else 0.7)
    e = np.hypot((XX - x) / r, (YY - y) / (0.36 * r + 0.3))
    on = (np.abs(e - 1) < 0.9 / (0.36 * r + 1.2)) & (np.abs(YY - y) > 0.4)
    k = strong * 0.62 * (1 - age / 7.0)
    im[on] = im[on] * (1 - k) + colours('uk_foam', np.array(5.4)) * k


def otter_water(im, art, p):
    """Its rings on the water, laid before the slip so that they stop at the stone."""
    ex, ey = PLAN[art]['edge']
    wx, wy = PLAN[art]['swim']
    if 5 <= p <= 11:
        rings(im, art, ex - 2, ey - 1, p - 5)
    if 13 <= p <= 18:
        rings(im, art, ex - 2, ey - 1, p - 13, 0.8)
    if 8 <= p <= 12:
        n = len(OTTER[art]['swim'][0])
        x0 = wx + ACTS[p][2]
        for dy, a, b in ((1, -2, n - 1), (2, 2, n + 3)):
            on = box(x0 + a, wy + dy, x0 + b, wy + dy) & (vn(XX + 2 * p, YY, 1.6, 7) > 0.35)
            im[on] = 0.6 * im[on] + 0.4 * colours('uk_foam', np.array(5.0))


def otter(im, art, p):
    """The otter on the slip: it eats a fish held in its paws, looks up at the boat, slides in, swims, climbs out with another and shakes."""
    if p not in ACTS:
        return
    P = PLAN[art]
    act, where, dx, flip = ACTS[p]
    x, foot = {'s': P['otter'], 'e': P['edge'], 'w': P['swim']}[where]
    ink = dict(FUR)
    if act == 'look' and p in (2, 3):
        del ink['F'], ink['G']
    rows = OTTER[art][act]
    n = max(len(r) for r in rows)
    rows = [r.ljust(n, '.') for r in rows]
    T = Tones()
    T.sprite(rows, x + (dx if art else round(dx * 0.7)), foot, ink, flip=flip)
    own = T.step >= 0
    if where != 'w':                                                      # its wet shadow on the stone
        under = shifted(own, 0, 1) & ~own & (YY >= foot - 1)
        im[under] = im[under] * 0.6
    T.lay(im)
    if act in ('shake', 'shook'):
        for i, (ux, uy) in enumerate(((-2, 3), (1, -2), (5, -3), (9, -2), (13, 1), (15, 4))):
            if (i + (act == 'shook')) % 2 == 0:
                ux, uy = x + (ux if art else round(ux * 0.7)), foot - (5 if art else 3) + (uy if art else round(uy * 0.7))
                if 0 <= ux < N and 0 <= uy < N:
                    im[uy, ux] = 0.35 * im[uy, ux] + 0.65 * colours('uk_foam', np.array(7.0))


def scene(art, p=0):
    P = PLAN[art]
    far = back(P)
    T = front(P, p)
    on = T.step >= 0
    near = far.copy()
    T.lay(near)
    im = near.copy()
    lamps(im, P)
    stone = T.isa('uk_granite')                                            # the quay's own double is dark, a gap between the street and its picture
    near[stone] = 0.45 * near[stone] + 0.25 * colours('uk_tobermory_water', np.array(2.0))
    sea = YY >= waterline(P)[None, :]
    im[sea] = harbour(P, art, mirror(P, far, near, on & ~T.isa('uk_pantile')), p)[sea]
    lamp_dashes(im, P, art, p)
    wake(im, art, p)
    boat(im, art, p)
    otter_water(im, art, p)
    slip(im, art)
    otter(im, art, p)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_tobermory_sky', i / 10))) for t in TEXT_LIGHT for i in range(0, 35)) >= 4.55
    skies = {'mull dusk': [(y, pk.shade('uk_tobermory_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
