"""daintree-cassowary: Cassowary Crossing. A cassowary leads two striped chicks over a creek in the Daintree rainforest in Queensland; Australia, the tenth design, on a 64x64 LED panel.

The picture. We stand in the creek and look across it from the side. The forest is closed: no sky, only a pale green glade far in between slender stems, and three slanting shafts of sun through the roof. Fan palm leaves hang over the water, round and pleated. A ford of dark wet stones
crosses in front. Wild ginger stands at the left, ferns at the right. The black bird walks before the pale glade, so that casque, blue neck and wattles are clear.

The story, once a loop (48 frames at 200 ms, 32 poses on a three-frame beat). The father stops halfway over, his chicks behind him. A blue butterfly settles on top of his casque. One chick stares up at it; he looks round to see what keeps them, and has no idea what he is wearing. He
walks on, one chick close behind; the other is still staring and has to run for it, straight through the water. They go in behind the ferns, the butterfly riding along above the leaves. The creek is empty for a moment. Then the butterfly flies back and waits on a leaf, for the next one.

How the loop closes. The three go out behind the ferns and past the edge at the right, and three come out from behind the wild ginger at the left: the next family, or the same one gone round. The butterfly is in sight nearly all the time and goes back by its own way. Nobody is cut, faded or put back.
The water's light drifts by a whole number of its repeats.

Steps. Father and chicks cover four columns a pose; a stone lies under every eighth column, near and far ones in turn, one for each foot. Feet stand still on the panel while the body passes over them, and the lifted leg folds with its joint pointing back. The chicks move a frame before and a frame after
him, so that the three never step together: no step makes more than 5% of the panel jump by 20 L*.

The face. The clock and date stand on still dark canopy with the light text pair; nothing changes at columns 10 to 54 above row 28. The butterfly on his casque reaches up to row 29.

Facts, from written sources. The southern cassowary stands 1.5 to 1.8 m tall, females sometimes to 2 m; coarse black hair-like plumage, a blue neck, two red wattles to about 18 cm, a horn-brown casque of 13 to 20 cm, strong legs with three toes. The male sits on the eggs and raises the chicks alone.
Chicks are striped cream and brown for their first three to six months. The fan palm Licuala ramsayi has round pleated leaves up to 2 m across on a slender stem. The Ulysses butterfly, bright blue with black margins, measures about 10 to 14 cm across.

Scale. The father is 31 rows from casque to toes in the art and 28 on the face, for about 1.75 m: 18 and 16 px a metre. The chicks are 10 rows, 0.55 to 0.65 m, half as large again as small ones are, so that their stripes and faces read. Whole fan leaves are 20 to 25 px, 1.1 to 1.6 m. The butterfly
is 7 px, about three times life size; at its true size it would be two pixels.

New here: the ramps au_glade, au_clearcreek, au_creekstone, au_junglebark, au_cassblue, au_wattle, au_casque, au_chick and au_ulysses; `fan`, `shafts`, `stone`, `flow`, `frond`, `paddle`, `leg`, `father`, `chick`, `butterfly`, `seen`, `hold`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'daintree-cassowary'
FRAMES, SPEED = 48, 200
META = {"title": "Cassowary Crossing", "category": "nature",
        "description": "A cassowary leads two striped chicks over a creek in the Daintree rainforest, under dripping fan palms. A blue butterfly rides across on the tall bird's casque, then flies back for the next one. #australia #cassowary #pixelart"}
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')         # the series' light pair, for deep shade

pk.register_ramps({
    # ---- from the opener of the series
    'au_rainforest': pk.make_ramp(['#0A1E26', '#12382F', '#24603C', '#4E8C48', '#96BC64', '#E0EEA6']),
    'au_fanpalm': pk.make_ramp(['#0E2A22', '#1E5230', '#458238', '#84B046', '#C6DA70', '#F6F8BC']),
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    'au_cassowary': pk.make_ramp(['#0A0C1C', '#161A32', '#2A3450', '#56627A', '#98A0A6', '#DEDCCE']),
    # ---- new here
    'au_glade': pk.make_ramp(['#0B2228', '#143F38', '#2C6648', '#5C9258', '#A4C37C', '#EDF3BC']),
    'au_clearcreek': pk.make_ramp(['#0C2028', '#173A40', '#2C5F5C', '#5A9080', '#A2C8A6', '#F0F8DC']),
    'au_creekstone': pk.make_ramp(['#111822', '#25303A', '#424C50', '#6E7670', '#A8AC92', '#ECEAC8']),
    'au_junglebark': pk.make_ramp(['#131A20', '#28302E', '#4A4E40', '#7C7A5C', '#B0AC82', '#E8E2B8']),
    'au_cassblue': pk.make_ramp(['#121650', '#1B3A9C', '#2070D2', '#46AAE6', '#98D8F0', '#E6F8F6']),
    'au_wattle': pk.make_ramp(['#4C1030', '#8E1C3A', '#D03044', '#EE6460', '#F9A08E', '#FFDCCA']),
    'au_casque': pk.make_ramp(['#33201F', '#64402E', '#9C7042', '#CCA260', '#EACE92', '#FDF2CC']),
    'au_chick': pk.make_ramp(['#2C1814', '#5A3420', '#985F32', '#CE9C5A', '#F2DCA8', '#FFF8E0']),
    'au_ulysses': pk.make_ramp(['#090B20', '#0E2468', '#105AC8', '#1CA0F4', '#7CDAFE', '#E6FCFF']),
})
FINE = ('au_glade', 'au_clearcreek')          # quarter steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))




# ---- the cassowary, facing right. r rim of light, q dim rim, k black, K sheen, g the lowest strands
# u blue, U deep blue, p pale blue face, e eye, b bill, c casque, C its shaded side, h its lit edge, R r wattles

BODY = {
    True: ['.......qrrrrq.......',
           '....qrrkkkkkkrq.....',
           '..qrkkkkkkkkkkkkk...',
           '.rkkkkkkkkkkkkkkkkk.',
           '.rkkkkkkkkkkkkkkkkkk',
           'rkkkkkkkkkkkkkkkkkkk',
           'qkkkkkkkkkkkkkkkkkkk',
           'kkkkkkkkkkkkkkkkkkk.',
           'kkkkkkkkkkkkkkkkkkk.',
           'kkkkkkkkkkkkkkkkkk..',
           'kk.kkkkkkkkkkkkk.k..',
           'k.kkk.kkkkk.kkk.....',
           'k..k..kk.k..k.k.....'],
    False: ['......qrrrrq.....',
            '...qrrkkkkkkrq...',
            '..rkkkkkkkkkkkkk.',
            '.rkkkkkkkkkkkkkkk',
            'rkkkkkkkkkkkkkkkk',
            'qkkkkkkkkkkkkkkkk',
            'kkkkkkkkkkkkkkkk.',
            'kkkkkkkkkkkkkkkk.',
            'kkkkkkkkkkkkkk.k.',
            'k.kkk.kkkk.kkk...',
            'k..k..kk.k..k....'],
}
# neck and head: 'on' looks where it walks, 'back' over its shoulder. The last rows lie over the front of the body
NECK = {
    True: {
        'on': ['...cc......',
               '..hccc.....',
               '..hcccC....',
               '..hcccC....',
               '..hccccC...',
               '..uuupppb..',
               '..uuupepbbb',
               '..Uuuppbbb.',
               '..Uuu......',
               '..UuuuR....',
               '..kUuuRW...',
               '..kUuuRW...',
               '.kkkUu.W...',
               'kkkkkk.....'],
        'back': ['.....cc....',
                 '....ccch...',
                 '...Cccch...',
                 '...Cccch...',
                 '..Ccccch...',
                 '.bpppuuu...',
                 'bbbpepuuu..'[1:] + '.',
                 '.bbppuuU...',
                 '.....uuU...',
                 '...RuuuU...',
                 '..WRuuU....',
                 '..WRuuUk...',
                 '..W.uUkk...',
                 '...kkkk....']},
    False: {
        'on': ['...cc.....',
               '..hcc.....',
               '..hccC....',
               '..hcccC...',
               '..hcccC...',
               '..uuupp...',
               '..uuupepbb',
               '..Uuuppbb.',
               '..Uuu.....',
               '..UuuuR...',
               '..kUuuRW..',
               '..kUuuRW..',
               '.kkkUu.W..',
               'kkkkkk....'],
        'back': ['....cc....',
                 '....cch...',
                 '...Ccch...',
                 '..Cccch...',
                 '..Cccch...',
                 '..ppuuu...',
                 'bpepuuu...',
                 'bbppuuU...',
                 '....uuU...',
                 '..RuuuU...',
                 '.WRuuU....',
                 '.WRuuUk...',
                 '.W.uUkk...',
                 '..kkkk....']},
}
COAT = {'r': ('au_fanpalm', 6.4), 'q': ('au_fanpalm', 4.2), 'k': ('au_cassowary', 0.6), 'K': ('au_cassowary', 3.4), 'g': ('au_cassowary', 1.6),
        'u': ('au_cassblue', 4.6), 'U': ('au_cassblue', 2.6), 'p': ('au_cassblue', 7.2), 'e': ('au_cassowary', 0.0), 'b': ('au_cassowary', 5.0),
        'c': ('au_casque', 5.4), 'C': ('au_casque', 3.4), 'h': ('au_casque', 7.8), 'R': ('au_wattle', 4.4), 'W': ('au_wattle', 5.6)}

# ---- a chick, facing right: s brown stripe, c cream stripe, o rusty head, d its shade, e eye, b bill, l leg
CHICK = {
    'stand': ['.....oo..',
              '....ooeb.',
              '....ooo..',
              '..cccoo..',
              '.csssc...',
              '.cccss...',
              '..sscc...',
              '...l.l...',
              '...l.l...',
              '...ll.ll.'],
    'stare': ['.....oob.',
              '....oeo..',
              '....ooo..',
              '..cccoo..',
              '.csssc...',
              '.cccss...',
              '..sscc...',
              '...l.l...',
              '...l.l...',
              '...ll.ll.'],
    'hop': ['......oo.',
            '.....ooeb',
            '..cccooo.',
            '.csssco..',
            '.cccsss..',
            '..sscc...',
            '..l...l..',
            '.l.....l.'],
    'run': ['......oo.',
            '.....ooeb',
            '.....oo..',
            '..cccoo..',
            '.csssco..',
            '.cccss...',
            '..sss....',
            '..l..ll..',
            '.l.....l.'],
}
DOWN = {'c': ('au_chick', 7.8), 's': ('au_chick', 2.2), 'o': ('au_chick', 5.0), 'e': ('au_chick', 0.0), 'b': ('au_chick', 6.4), 'l': ('au_chick', 5.6)}

# ---- the butterfly: B bright blue, b blue, k dark margin
WINGS = {
    'up': ['kBk.kBk', 'kBB.BBk', '.kBkBk.', '..b.b..'],
    'flat': ['kBB.BBk', 'kBBkBBk', '.kbkbk.'],
    'down': ['..bkb..', '.BBkBB.', 'kBk.kBk', 'k.....k'],
    'open': ['kBk.kBk', 'kBBkBBk', '.kBkBk.'],
    'half': ['.kBkBk.', '.kBkBk.', '..kkk..'],
    'shut': ['..kbk..', '..kbk..', '..kk...'],
}
SCALES = {'B': ('au_ulysses', 6.6), 'b': ('au_ulysses', 4.6), 'k': ('au_ulysses', 1.0)}


# ---- the plan of each version

PLAN = {
    True: dict(bank=45, foot=59, hip=(10, 11), neck=(13, 10), lift=22, home=36, glade=(39, 33)),
    False: dict(bank=47, foot=59, hip=(8, 9), neck=(11, 9), lift=19, home=36, glade=(38, 38)),
}


def seg(T, a, b, ramp, step, wide=1):
    """A line from a to b, `wide` pixels across."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        for w in range(wide):
            T.dot(np.floor(a[0] + (b[0] - a[0]) * i / n + 0.5) + w, np.floor(a[1] + (b[1] - a[1]) * i / n + 0.5), ramp, step)


# ---- the forest

def fan(T, x, y, rx, ry, turn, n, tone, seed=0, stalk=None, gap=0.0):
    """A fan palm's leaf: a round pleated disc seen at a slant, its rim notched between the pleats, split to the hub in a few places. `stalk`: where its stem comes from."""
    if stalk:
        seg(T, stalk, (x, y), 'au_fanpalm', tone - 0.4)
    c, s = np.cos(turn), np.sin(turn)
    u, v = ((XX - x) * c + (YY - y) * s) / rx, (-(XX - x) * s + (YY - y) * c) / ry
    r, a = np.hypot(u, v), (np.arctan2(v, u) / (2 * np.pi) * n + seed * 0.37) % n
    i, f = np.floor(a), a % 1
    long = 1.0 - 0.08 * _hash(i, 0 * i, seed + 3)                             # pleats of unlike length
    edge = np.abs(2 * f - 1) > 0.66
    on = (r < long - 0.09 * edge) & ~((np.abs(2 * f - 1) > 0.8) & (_hash(np.round(a) % n, 0 * a, seed + 9) > 0.72) & (r > 0.45))
    if gap:                                                                 # the wedge that is open at the stem
        on &= ~((np.abs((np.arctan2(v, u) - np.pi / 2 + np.pi) % (2 * np.pi) - np.pi) < gap) & (r > 0.2))
    fold = np.where(f < 0.5, 1.0, -0.9) * np.clip((r - 0.12) / 0.32, 0, 1)
    T.put(on, 'au_fanpalm', whole(tone + fold - 0.9 * v + 0.5 * (r > 0.8 * long) - 0.5 * (r < 0.18), 2))
    return on


def shafts(art):
    """0 to 1: the light that comes through the roof, in three slanting bars of unlike width with soft edges."""
    out = np.zeros((N, N))
    for x0, wide, much in (((33, 6.0, 1.0), (47, 2.6, 0.6), (17, 3.0, 0.55)) if art else ((36, 5.0, 1.0), (49, 2.4, 0.6), (21, 2.6, 0.5))):
        d = np.abs(XX - (x0 + 0.42 * (YY - 26))) / wide
        out = np.maximum(out, much * ease((1.25 - d) / 0.6))
    return out


def forest(T, art):
    P = PLAN[art]
    gx, gy = P['glade']
    far = np.exp(-(((XX - gx) / 21.0) ** 2 + ((YY - gy) / 11.0) ** 2))
    n = vn(XX / 7.0, YY / 5.0, 1.0, 5) * 0.65 + vn(XX / 2.6, YY / 2.2, 1.0, 6) * 0.35
    T.put(YY >= 0, 'au_glade', whole((2.4 if art else 2.7) + 4.2 * far + 1.3 * (n - 0.5), 2))
    # slender trunks in the haze
    for x, w, lean, tone in ((24, 1.2, 0.03, -1.3), (30, 0.8, -0.04, -0.8), (45, 1.6, 0.02, -1.5), (51, 0.8, 0.05, -1.0), (17, 1.7, -0.02, -1.2)):
        on = np.abs(XX - x - lean * (YY - 40)) < w
        T.lift(on & (YY < P['bank']) & (YY > (8 if art else 26)), tone)
    # leaves that hang into the light from above, and undergrowth on the far bank
    top = (16 if art else 27.5) + (7.0 if art else 5.0) * (vn(XX / 6.0, 0 * XX, 1.0, 14) - 0.5) + 2.6 * (vn(XX / 1.7, 0 * XX, 1.0, 15) - 0.5) + 6.0 * np.abs(XX - gx) / 32
    m = vn(XX / 4.2, YY / 2.6, 1.0, 16)
    T.put(YY < top, 'au_glade', whole(2.7 + 0.9 * (m - 0.5) + 0.5 * (YY > top - 1.6), 2))
    low = P['bank'] - 5.0 - 4.0 * vn(XX / 4.0, 0 * XX, 1.0, 21) - 2.0 * (vn(XX / 1.3, 0 * XX, 1.0, 22) - 0.5) - 3.0 * np.abs(XX - gx) / 32
    m = vn(XX / 1.8, YY / 1.5, 1.0, 23)
    T.put((YY > low) & (YY < P['bank']), 'au_rainforest', whole(3.4 + 2.4 * (m - 0.5) + 1.2 * far, 2))


def creek(T, art):
    """Clear water over dark stones: the bed shows through, the sky's light lies on it in broken level strokes."""
    P = PLAN[art]
    b = P['bank'] + 0.8 * (vn(XX / 5.0, 0 * XX, 1.0, 31) - 0.5)
    on, d = YY >= b, YY - b
    beam = shafts(art)
    T.put(on, 'au_clearcreek', whole(4.6 + 0.04 * d + 1.0 * beam, 4))
    k = vn(XX / (3.4 + 0.12 * d), YY / 1.9, 1.0, 33)
    T.lift(on & (k > 0.56), -1.1)                                           # stones on the bed
    T.lift(on & (k > 0.70), -0.7)
    T.put((YY >= b - 1) & ~on, 'au_creekstone', whole(2.0 + 1.6 * vn(XX / 2.0, 0 * XX, 1.0, 36), 2))


def stone(T, x, y, w, h, tone, seed):
    """A low wet river stone: a flat lit top, dark sides that go into the water, a broken pale line where the stream meets it. `y` is the row of its top."""
    n = vn(XX / 1.8, YY / 1.3, 1.0, seed)
    u, v = (XX - x) / w, (YY - y + 0.4) / h
    on = (YY >= y) & (YY <= y + h - 1) & (np.abs(u) < np.sqrt(np.clip(1.12 - np.clip(v, 0, 1) ** 3 * 0.35 - 0.22 * (YY == y), 0, 2)))
    T.put(shifted(on, 0, 1) & ~on, 'au_clearcreek', 1.8)
    T.put(on, 'au_creekstone', whole(tone - 1.9 * (YY > y) - 0.8 * (YY > y + 1) + 1.4 * (n - 0.5) - 0.5 * u, 2))
    foot = y + h
    T.put(((YY == foot) & (np.abs(XX - x) < w + 1.4) & (vn(XX / 2.6, 0 * XX, 1.0, seed + 2) > 0.5)), 'au_clearcreek', 6.2)
    for i in range(2):
        T.dot(x - round(w * 0.4) + i, y, 'au_creekstone', tone + 2.2 - i)


# the ford: a stone under every step, eight columns apart, every other one two rows farther off; a few more lie about in the stream
def ford(T, art):
    F = PLAN[art]['foot']
    for x, y, w, h in ((20, F - 8, 2.4, 2), (47, F - 9, 3.0, 2), (31, F - 10, 1.8, 1), (54, F - 6, 2.4, 2)):
        stone(T, x, y, w, h, 4.4, x)
    for k in (0, 1):                                                        # the farther ones first
        for i, x in enumerate(range(0, 72, 8)):
            if i % 2 != k:
                stone(T, x, F - 1 + 2 * k, (3.6, 3.2, 3.8, 3.4, 3.2)[i % 5], 3, 5.4, 40 + i)


FANS = {
    True: [  # x, y, half width, half height, turn, pleats, tone, seed, stalk from, open wedge
        (47, 4, 12, 7.0, 0.25, 14, 3.4, 4, (62, 12), 0.0), (28, 2, 9, 5.4, -0.2, 13, 2.6, 2, (12, 0), 0.0), (12, 13, 12.6, 9.4, -0.35, 15, 5.4, 1, (1, 27), 0.0), (57, 20, 9.6, 7.4, 0.5, 13, 4.8, 6, (63, 32), 0.0)],
    False: [
        (-1, 13, 10.4, 8.8, 0.3, 15, 4.0, 3, None, 0.0), (65, 9, 10.4, 8.2, -0.3, 15, 3.8, 5, None, 0.0), (2, 34, 10.4, 8.6, -0.2, 13, 5.4, 1, (3, 47), 0.0), (62, 34, 9.8, 7.8, 0.3, 13, 5.0, 6, (60, 47), 0.0)],
}


def roof(T, art):
    for a in FANS[art]:
        on = fan(T, *a)
        T.lift(shifted(on, 1, 1) & ~on & T.isa('au_glade', 'au_rainforest'), -0.8)


def frond(T, x, y, dx, tall, tone):
    """An arching fern frond: a pale rib that climbs and falls over, and under it a saw-edged web of leaflets that narrows to the tip."""
    n = int(abs(dx))
    for i in range(n + 1):
        t = i / n
        px, py = round(x + np.sign(dx) * i), round(y - tall * np.sin(np.pi * 0.74 * t))
        deep = int(round(4.4 * np.sin(np.pi * (0.25 + 0.72 * t)))) + (i % 2)
        for j in range(1, deep + 1):
            T.dot(px, py + j, 'au_rainforest', tone + 0.3 - 0.35 * j + 0.5 * (i % 2))
        T.dot(px, py, 'au_rainforest', tone + 2.2)


def paddle(T, x, y, turn, size, wide, tone):
    """A broad wild ginger leaf from its foot at (x, y), pointing along `turn` (radians, up is -pi/2), with a pale midrib and one side in the light."""
    c, s = np.cos(turn), np.sin(turn)
    u, v = ((XX - x) * c + (YY - y) * s) / size, -(XX - x) * s + (YY - y) * c
    w = wide * np.sqrt(np.clip(np.sin(np.pi * np.clip(u, 0, 1) ** 0.8), 0, 1))
    on = (u > 0) & (u < 1) & (np.abs(v) < w)
    T.put(on, 'au_rainforest', whole(tone + np.where(v * np.sign(c + 1e-9) < 0, 0.9, -0.7), 2))
    T.put(on & (np.abs(v) < 0.5), 'au_rainforest', tone + 2.0)


def trunks(T, art):
    """The palm's own stem at the left and a big trunk at the right, both behind the way across."""
    if art:
        on = np.abs(XX - 1.5 - 0.03 * (40 - YY)) < 1.6
        T.put(on & (YY > 24), 'au_junglebark', whole(3.6 - 1.0 * (XX > 2) - 0.8 * (YY % 5 == 2), 2))
    x1 = 58.2 - 5.0 * np.clip((YY - 47) / 17, 0, 1) ** 2 - 0.6 * np.sin(YY / 5.0)
    on = (XX > x1) & (YY >= 0)
    m = vn(XX / 1.5, YY / 5.0, 1.0, 61)
    T.put(on, 'au_junglebark', whole(3.0 + 1.8 * (m - 0.5) + 1.6 * (XX < x1 + 1.2) - 0.4 * (XX - 58) / 3, 2))
    T.put(on & (vn(XX / 2.4, YY / 3.0, 1.0, 62) > 0.74), 'au_rainforest', 3.0)


def front(T, art):
    """What stands before the creek at both sides: wild ginger at the left, ferns at the right. The family comes out from behind the one and goes in behind the other."""
    y0 = 0 if art else 1
    # left
    edge = 43 + y0 + 0.28 * XX ** 2 + 2.2 * (vn(XX / 1.6, 0 * XX, 1.0, 51) - 0.5)
    T.put((YY > edge) & (XX < 12), 'au_rainforest', whole(1.7 + 1.2 * (vn(XX / 2.0, YY / 2.0, 1.0, 52) - 0.5), 2))
    for a in ((5, 64, -1.3, 16, 2.4, 2.6), (2, 64, -1.75, 22, 2.6, 2.4), (4, 63, -1.35, 23, 2.7, 3.4), (0, 62, -1.0, 16, 2.3, 3.0), (5, 66, -1.0, 8, 2.0, 3.8)):
        paddle(T, a[0], a[1] + y0, *a[2:])
    # right
    edge = 36 + 2 * y0 + 0.15 * np.clip(58 - XX, 0, 20) ** 2 + 2.0 * (vn(XX / 1.4, 0 * XX, 1.0, 63) - 0.5)
    T.put((YY > edge) & (XX > 44), 'au_rainforest', whole(2.2 + 1.6 * (vn(XX / 1.8, YY / 1.8, 1.0, 64) - 0.5), 2))
    for a in ((67, 53, -14, 16, 2.8), (55, 58, 9, 18, 3.0), (67, 59, -17, 18, 3.4), (54, 66, 11, 18, 3.7), (67, 65, -16, 13, 4.2), (52, 68, 9, 11, 4.0)):
        frond(T, a[0], a[1] + y0, *a[2:])


# ---- the story, pose by pose

GO, BACK = 6, 19          # he walks on from pose 6; the next three come out from pose 19 and stand at pose 31


def father_at(p):
    """The column of his hip, None while he is out of sight."""
    if p < GO:
        return 0
    if p <= 14:
        return 4 * (p - GO + 1)
    return 4 * (p - 31) if p >= BACK - 1 else None


SHY = 2                   # columns the chicks keep clear of his tail
HOP = (0, 1)              # how high the two chicks hop


def first_at(p):
    """The chick that keeps close behind him: column, height above the stone, drawing, whether it looks back. None while it is out of sight."""
    if p < GO:
        return 24, 0, 'stand', p in (2, 3, 4)
    if 15 < p < 21:
        return None
    x = 24 + 4 * (p - GO + 1 if p <= 15 else p - 31)
    return x, HOP[0] * (p % 2 == 0), 'stand' if p % 2 else 'hop', False


def second_at(p):
    """The chick that stops to stare at the butterfly, and then has to run."""
    if p < 8:
        return 16, 0, 'stare', False
    if p <= 16:
        return 16 + 5 * (p - 7), p % 2, 'run' if p % 2 else 'stand', False
    if p < 23:
        return None
    return 16 + 4 * (p - 31), HOP[1] * (p % 2 == 0), 'hop' if p % 2 == 0 else 'stare' if p == 31 else 'stand', False


def leg(T, hip, foot, step, lifted, tall):
    """One leg, two pixels thick: the joint points back. `lifted`: the foot is drawn up under him as he steps over."""
    if lifted:
        j = (hip[0] + 1, hip[1] + round(tall * 0.3))
        a = (hip[0] - 3, hip[1] + round(tall * 0.62))
        seg(T, hip, j, 'au_cassowary', step, 2)
        seg(T, j, a, 'au_cassowary', step, 2)
        seg(T, (a[0], a[1] + 1), (a[0] + 2, a[1] + 1), 'au_cassowary', step - 0.8)
        return
    j = (round((hip[0] + foot[0]) / 2) - 1, round(hip[1] + (foot[1] - hip[1]) * 0.45))
    seg(T, hip, j, 'au_cassowary', step - 0.5, 2)
    seg(T, j, (foot[0], foot[1] - 1), 'au_cassowary', step, 2)
    T.put(box(j[0], j[1], j[0] + 1, j[1]), 'au_cassowary', step + 1.0)
    T.put(box(foot[0] - 1, foot[1], foot[0] + 3, foot[1]), 'au_cassowary', step - 0.4)


def father(T, art, p):
    dx = father_at(p)
    if dx is None:
        return
    P = PLAN[art]
    h, F = P['home'] + dx, P['foot']
    rows = BODY[art]
    top = F - P['lift'] + 1
    belly = top + len(rows) - 4
    tall = F - belly
    m = (dx // 4) % 4                                                       # 0: far foot ahead, near behind; 1: near swings; 2: near ahead; 3: far swings
    near, far = {0: (-4, 4), 1: (None, 0), 2: (4, -4), 3: (0, None)}[m]
    leg(T, (h + 1, belly), (h + (far or 0), F - 2), 5.2, far is None, tall - 2)
    leg(T, (h - 1, belly), (h + (near or 0), F), 6.8, near is None, tall)
    x0 = h - P['hip'][0]
    coat = T.sprite(rows, x0, top + len(rows) - 1, COAT)
    look = 'back' if 2 <= p <= 5 else 'on'
    u, v = XX - x0, YY - top                                                 # long hairy plumes: strands that hang back and down, catching a little light
    strand = np.floor(u + 0.45 * v)
    T.put((strand % 3 != 1) & (_hash(strand, np.floor((v + 4 * _hash(strand, 0 * v, 72)) / 5), 71) > 0.62) & coat & (T.step < 1) & (v > 1), 'au_cassowary', 2.9)
    neck = NECK[art][look]
    nx, ny = x0 + P['neck'][0], top + 4
    T.sprite(neck, nx, ny, COAT)


def crown(art, p):
    """Where the butterfly's feet are when it sits on his casque."""
    P = PLAN[art]
    x0 = P['home'] + father_at(p) - P['hip'][0] + P['neck'][0]
    top = P['foot'] - P['lift'] + 1 + 4 - len(NECK[art]['on']) + 1
    return x0 + (5 if 2 <= p <= 5 else 3), top - 1


def chick(T, art, at):
    if at:
        x, up, kind, turned = at
        far = ((x - 12) // 8) % 2 == 1                                      # which row of stones
        T.sprite(CHICK[kind], x - 4 - SHY, PLAN[art]['foot'] - 2 * far - up, DOWN, turned)
        if kind == 'run':                                                   # it does not wait for the stones: rings where its feet go in
            wet, y = T.isa('au_clearcreek'), PLAN[art]['foot'] - 2 * far - up + 1
            T.put(wet & (box(x - 7, y, x - 4, y) | box(x + 2, y, x + 5, y) | box(x - 3, y + 1, x + 1, y + 1)), 'au_clearcreek', 7.6)


# the butterfly's way home, over the fern and up the creek: pose, column, row in the art, row on the face
FLIGHT = [(13, 60, 30, 32), (15, 62, 27, 30), (16, 57, 26, 31), (18, 49, 30, 35), (20, 42, 36, 40), (22, 36, 39, 42), (24, 41, 33, 38), (25, 47, 30, 35), (26, 52, 26, 33), (27, 55, 24, 31), (31, 55, 24, 31)]


def butterfly(T, art, p):
    if p == 0:
        (x, y), kind = ((53, 27) if art else (54, 32)), 'up'
    elif p <= 12:
        x, y = crown(art, p)
        kind = ('up', 'open', 'open', 'half', 'half', 'shut', 'shut', 'half', 'half', 'open', 'open', 'half', 'half')[p]
    else:
        q = [f[0] for f in FLIGHT]
        x, y = np.interp(p, q, [f[1] for f in FLIGHT]), np.interp(p, q, [f[2 if art else 3] for f in FLIGHT])
        kind = ('up', 'flat', 'down', 'flat')[p % 4] if p < 27 else 'open' if p in (27, 31) else 'half'      # it waits on a leaf for the next one
        if p == 14:
            return
    T.sprite(WINGS[kind], round(float(x)) - 3, round(float(y)), SCALES)


# drips: column, row of the leaf's tip, row of the water, the pose at which the drop lets go
DRIPS = {True: [(21, 21, 50, 9), (52, 27, 49, 17), (5, 23, 60, 25)], False: [(11, 39, 50, 9), (53, 38, 50, 17)]}


def drips(T, art, p):
    for x, y0, y1, go in DRIPS[art]:
        t = (p - go) % BEATS
        if t >= BEATS - 4:
            T.dot(x, y0, 'au_clearcreek', 7.0 + 0.6 * (t - BEATS + 4))
            continue
        y = y0 + 1.2 * t * t + 2 * t
        if y < y1:
            T.dot(x, y, 'au_clearcreek', 8.6)
            T.dot(x, y - 1, 'au_clearcreek', 6.6)
            continue
        r = t - next(i for i in range(12) if y0 + 1.2 * i * i + 2 * i >= y1)
        if r < 4:                                                           # a small ring that opens and fades
            for s in (-1, 1):
                T.put(box(*sorted((x + s * (r + 1), x + s * (r + 1 + (r > 0))))[:1], y1, max(x + s * (r + 1), x + s * (r + 1 + (r > 0))), y1), 'au_clearcreek', 7.6 - r)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        forest(T, art)
        lit = shafts(art) * (np.clip((YY + 6) / 24, 0.4, 1) if art else np.clip((YY - 20) / 10, 0.3, 1))
        T.lift(T.isa('au_glade', 'au_rainforest'), whole(2.4 * lit, 4))
        creek(T, art)
        trunks(T, art)
        roof(T, art)
        ford(T, art)
        G = Tones()
        front(G, art)
        _STILL[art] = T, G
    return _STILL[art]


def flow(T, art, p):
    """The sky's broken light drifting down the creek, four cells of the noise in a loop, so that it comes round again."""
    on = T.isa('au_clearcreek') & (YY > PLAN[art]['bank'])
    g = pvn(XX / 8.0 - 4.0 * p / BEATS, YY * 1.0, 4, 35)
    T.lift(on, whole(1.7 * np.clip((g - 0.6) / 0.2, 0, 1), 2))


def seen(T, G, draw, least):
    """T with somebody drawn on it, or T as it was when no more than `least` pixels of them would show beside the leaves in front: no loose crumbs of a bird."""
    new = T.copy()
    draw(new)
    shows = ((new.step != T.step) | (new.name != T.name)) & (G.step < 0)
    return new if shows.sum() > least else T


def scene(p, art, ahead=None, late=None):
    """The picture at pose p; `ahead` and `late` are the poses of the two chicks, a frame before and a frame after their father's."""
    B, G = still(art)
    T = B.copy()
    flow(T, art, p)
    drips(T, art, p)
    T = seen(T, G, lambda t: father(t, art, p), 14)
    T = seen(T, G, lambda t: chick(t, art, second_at(p if late is None else late)), 6)
    T = seen(T, G, lambda t: chick(t, art, first_at(p if ahead is None else ahead)), 6)
    im = np.zeros((N, N, 3))
    T.lay(im)
    G.lay(im)
    W = Tones()
    butterfly(W, art, p)
    W.lay(im)
    return im


def hold(F):
    """A pixel that the chicks' legs and stripes would turn on and off faster than twice a second keeps, for one frame, the colour it had: the middle one of three frames by luma. A handful of pixels."""
    near = [np.roll(F, 1, 0), F, np.roll(F, -1, 0)]
    order = np.argsort(np.stack(near) @ np.array([0.299, 0.587, 0.114]), axis=0, kind='stable')[1]
    mid = np.choose(order[..., None], near)
    dt = SPEED / 1000.0
    L = pk.lightness(F)
    for y, x in np.argwhere(np.ptp(L, axis=0) >= 7):
        at = pk._peaks(L[:, y, x], 7.0)
        if len(at) > 1 and min([b - a for a, b in zip(at, at[1:])] + [len(F) - at[-1] + at[0]]) * dt * pk.MAX_HZ < 1 - 1e-9:
            F[:, y, x] = mid[:, y, x]
    return F


_CACHE = {}


def film(art):
    if art not in _CACHE:
        # each of the three moves on two of the beat's three frames, never all at once: the steps stay small and the feet out of time
        _CACHE[art] = hold(np.stack([np.clip(scene(beat(k), art, beat((k + 1) % FRAMES), beat((k - 1) % FRAMES)), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'creek')


if __name__ == '__main__':
    shade = {'canopy': [(0, pk.shade('au_glade', 1.0)), (25, pk.shade('au_glade', 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=shade)
    pk.finish(problems, code)
