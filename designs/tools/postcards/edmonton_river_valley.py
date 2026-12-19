"""edmonton-river-valley: Edmonton's towers above a deep wooded river valley at blue hour, with a lit footbridge, cyclists and a paddle raft, for the Alberta series on a 64x64 LED panel.

The picture. Three layers. On the far bank's top edge stands a cluster of plain towers, concrete, glass and brick, unlike in height, width and top, with warm windows in small uneven groups and, to the right, one pale slab that stands apart.
Below them the valley side is all trees, soft round masses going down to the water, with three path lamps among them. In front lies the river, the last peach of the sky on its far reach, crossed by a slim footbridge, dead level, with a small
warm lamp at every post. Cyclists ride over it, and a raft with five people in life jackets goes by below. The skyline is invented: it keeps only the mix, the flat tops and the gap that the real one shows from the valley.

Scale. On the bridge and the river a metre is about 5 pixels: a cyclist is 9 px high with the bicycle, the rail 4 px, the raft 27 px long, and someone sitting in it shows 5 px above the tube. The far trees and the towers are small by distance.

The story, once a loop (48 frames at 200 ms). Three cyclists cross from trees to trees, and the bridge lies empty for a moment before they come in again. The raft crosses the other way with slow paddle strokes. Four windows warm or dim, one
after another, and the lamps' light rocks on the river. Every rider and the raft is back in its own place as the loop ends.

The face. The towers stand in the side columns and only low blocks lie under the date. Nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'edmonton-river-valley'
FRAMES, SPEED = 48, 200
META = {"title": "Edmonton River Valley", "category": "creative",
        "description": "Edmonton's towers light up above the deep green river valley at blue hour, as cyclists cross a lit footbridge and a paddle raft drifts by below. "
                       "#edmonton #alberta #pixelart"}
# the series' light pair, for dusk and night: a clock in cream and a date in canola gold
TEXT = ('#FFF4DC', '#FFD68C')

# Shadow (0) to full light (10). The first five belong to this design, the others are the series' own (moraine_lake_canoes.py).
pk.register_ramps({
    # blue hour over the valley: deep blue (0-2), clear blue (3-4), pale blue (5-6), peach (7-8), apricot gold (9-10); safe behind the light pair to step 3.5
    'ab_edmonton_sky': pk.make_ramp(['#0A1A5C', '#143C9A', '#2A68BE', '#7CA0D2', '#F4BCA4', '#FFC982']),
    # the river under it: deep blue (0-2), blue (3-4), pale blue (5-6), peach (7-8), lamp gold (9-10)
    'ab_edmonton_river': pk.make_ramp(['#071C4E', '#0E3C7E', '#2464A8', '#6C96C8', '#F0B09C', '#FFD88A']),
    # concrete at dusk: indigo (0-1), slate violet (2-3), mauve grey (4-5), warm stone (6-7), cream (8-10)
    'ab_edmonton_stone': pk.make_ramp(['#1A1E56', '#3A3C7A', '#6C6496', '#A894A6', '#E0C0AE', '#FFE8C8']),
    # brick at dusk: plum (0-1), wine (2-3), brick rose (4-5), clay (6-7), apricot (8-10)
    'ab_edmonton_brick': pk.make_ramp(['#22184E', '#4E2A5C', '#85465E', '#B86C64', '#EEA882', '#FFDCB4']),
    # the valley's trees at dusk: ink blue green (0-1), deep green (2-4), green (5-6), leaf in the last light (7-10)
    'ab_edmonton_wood': pk.make_ramp(['#061F40', '#0A4048', '#12624A', '#2E8A52', '#78B466', '#CCDC94']),
    # the series' ramps
    # city glass and concrete: deep blue (0-1), glass blue (2-4), blue grey (5-6), pale glass (7-8), cream (9-10)
    'ab_tower': pk.make_ramp(['#14205A', '#264488', '#4C74B0', '#86A6CE', '#C6D4E2', '#FFF0D8']),
    # poplar and river-valley wood: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'ab_poplar': pk.make_ramp(['#0A2E4C', '#105856', '#24844E', '#62B04C', '#B4D862', '#F4F8AC']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'ab_plank': pk.make_ramp(['#321842', '#6A3444', '#A86644', '#DC9C5C', '#FACC90', '#FFF0D0']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'ab_lamp': pk.make_ramp(['#1A205C', '#5C2C68', '#BC524E', '#FF9A3E', '#FFD470', '#FFF8D8']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'ab_teal': pk.make_ramp(['#10325E', '#127088', '#22A8A4', '#60D6C2', '#B2F0DC', '#F4FEF0']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
FINE = ('ab_edmonton_sky',)                                               # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='ab_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the towers

PAINT = {'s': ('ab_edmonton_stone', 4.8, 2.6, 6.8), 'p': ('ab_edmonton_stone', 6.2, 3.6, 7.8), 'g': ('ab_tower', 4.4, 2.2, 6.4), 'd': ('ab_tower', 3.2, 1.6, 5.2), 'b': ('ab_edmonton_brick', 4.6, 2.4, 6.6)}


def tower(T, x, w, top, foot, paint, side, cap=(), seed=1):
    """One plain block: a front, `side` columns turned away from the last light on its right, and a 1 px lit edge on its left. cap: (first column from x, columns, rows) pieces on its roof, which is flat otherwise.
    Lit windows lie on every second or third row in unlike runs of one to three, with dark floors between."""
    ramp, front, shade, edge = PAINT[paint]
    for dx, long, high in ((0, w, 0),) + tuple(cap):
        here = (XX >= x + dx) & (XX < x + dx + long) & (YY >= top - high) & (YY <= foot)
        turned = XX >= x + w - side
        T.put(here, ramp, np.where(turned, shade, front))
        T.put(here & (XX == x + dx) & ~turned, ramp, edge)
    y = top + 2
    while y < foot - 1:
        a, b, c = (float(_hash(float(y), k, float(seed))) for k in (1.0, 2.0, 3.0))
        long = 1 + int(a * 2.4)
        at = x + 1 + int(b * max(1, w - side - long))
        if c < 0.62:
            for i in range(long):
                if at + i < x + w - side:
                    T.dot(at + i, y, 'ab_lamp', 8.2 if a > 0.4 else 7.0)
        y += 2 + (c > 0.3)
    T.put((YY > foot) & (XX >= x) & (XX < x + w) & (YY < foot + 3), ramp, shade)


def panes(T, rows, p):
    """Lit windows: (column, row, how many side by side, warmth, what it does). The last is None, or (pose, 1 or -1): a window that warms or dims from that pose on and goes back 14 poses later, through rose, over five poses each way."""
    for x, y, long, warm, does in rows:
        s = warm
        if does:
            at, way = does
            q = (p - at) % BEATS
            much = min(1, q / 5) if q < 14 else max(0, 1 - (q - 14) / 5)
            s = warm + way * 6.2 * much
        for i in range(long):
            T.dot(x + i, y, 'ab_lamp', s)


# ---- the valley's trees

def wood(T, line, foot, ranks, light=0.0, seed=2):
    """A wooded slope. line: (column, row) of its crest; foot: its last row; ranks: (share of the way down, half width of a crown, tone). Round, overlapping crowns, far ranks first, each lit from the upper left in three flat tones."""
    crest = np.interp(np.arange(-8, N + 8), [q[0] for q in line], [q[1] for q in line])
    edge = np.interp(XX, [q[0] for q in line], [q[1] for q in line])
    T.put((YY >= edge - 1) & (YY <= foot), 'ab_edmonton_wood', 0.8 + light)
    for n, (share, big, tone) in enumerate(ranks):
        x = -4.0 + 2.1 * float(_hash(float(n), 1.0, seed))
        i = 0
        while x < N + 4:
            a, b = (float(_hash(float(i), float(n) + k, seed)) for k in (5.0, 9.0))
            r = big * (0.82 + 0.42 * a)
            top = crest[int(np.clip(x + 8, 0, N + 15))]
            y = top + share * (foot - top) + 1.5 * (b - 0.5) + 0.35 * r
            u, v = (XX - x) / r, (YY - y) / (0.86 * r)
            d = np.hypot(u, v) + 0.10 * (vn(XX, YY, 1.6, seed + n) - 0.5)
            own = np.hypot(u + 0.34, v + 0.50)
            here = (d < 1) & (YY <= foot)
            T.put(here, 'ab_edmonton_wood', np.select([own < 0.55, own < 1.0], [tone + 1.3, tone], tone - 1.2) + 0.5 * (a > 0.66) + light)
            x += r * (1.25 + 0.35 * b)
            i += 1
    fold = vn(XX + 1.1 * YY, 0.45 * YY, 9.0, seed + 30)                        # two or three ravines, aslant, in shade
    T.step = np.where((T.name == T.index('ab_edmonton_wood')) & (fold < 0.36), np.clip(T.step - 0.9, 0.5, 10), np.where((T.name == T.index('ab_edmonton_wood')) & (fold > 0.68), T.step + 0.6, T.step))


def lamps(T, at):
    """Path lamps among the trees: (column, row), a warm pixel over a little light on the leaves below and beside it."""
    for x, y in at:
        for dx, dy, up in ((-1, 1, 2.2), (0, 1, 3.4), (1, 1, 2.2), (-1, 2, 1.0), (0, 2, 1.6), (2, 1, 1.0), (1, 2, 1.0)):
            T.step[y + dy, x + dx] = min(8, T.step[y + dy, x + dx] + up)
        T.dot(x, y, 'ab_lamp', 8.4)


# ---- the river

def river(T, top, deck, pieces, p):
    """The river from the row `top`: the sky's last light on the far reach behind the bridge, deep blue below it, and level pieces of peach sky laid by hand: (rows below the top, first column, last column, step)."""
    far = np.interp(YY, [top, top + 4, deck, deck + 4, deck + 9, N], [4.9, 4.6, 4.2, 3.5, 2.9, 2.2])
    wander = 1.6 * (vn(XX / 8.0, YY / 1.6, 1.0, 5) - 0.5)
    roll = np.sin(2 * math.pi * (0.30 * (YY - top) + wander - p / BEATS))
    s = far + np.where(roll > 0.62, 0.7, np.where((roll < -0.7) & (YY > deck), -0.6, 0.0))
    T.put(YY >= top, 'ab_edmonton_river', whole(s, 2))
    T.put((YY >= top) & (YY < top + 1 + (vn(XX, 0 * XX, 5.0, 8) > 0.52)), 'ab_edmonton_wood', 0.9)                  # the woods' dark foot and image, ragged below
    for dy, a, b, step in pieces:
        T.put((YY == top + dy) & (XX >= a) & (XX <= b), 'ab_edmonton_river', step)


ROCK = (0, 0, 0, 1, 1, 1, 1, 0, 0, 0, -1, -1, -1, -1, 0, 0)                  # how far a pair of rows of lamplight leans, by every second pose
# the light of one lamp on the water: (rows below the deck, first column from the lamp, columns, step); every second row only, so that no two pieces join into a letter
GLEAM = ((2, 0, 1, 10), (4, 0, 2, 9.4), (6, -1, 2, 9.0), (8, 0, 3, 8.4), (10, -1, 2, 7.4), (12, 0, 2, 6.4), (14, -1, 2, 5.6))


def gleams(T, at, deck, p, deep=16):
    for n, x in enumerate(at):
        for dy, dx, long, step in GLEAM[:len(GLEAM) - (n % 2)]:
            if dy < deep:
                lean = ROCK[(p // 2 + 3 * (dy // 3) + 5 * n) % 16]
                for i in range(long):
                    if T.names[T.name[min(N - 1, deck + dy), min(N - 1, max(0, x + dx + lean + i))]] == 'ab_edmonton_river':
                        T.dot(x + dx + lean + i, deck + dy, 'ab_edmonton_river', step)


# ---- the footbridge

def bridge(T, deck, first, piers):
    """The footbridge, dead level: posts every 10 columns, 6 rows high, each with a lamp on top; a rail 3 rows up, open on the left of each post; a pale lit deck on the row `deck` over a dark beam, and slim piers midway between two posts. Returns the lamps' columns."""
    at = list(range(first, N, 10))
    near = np.min([np.hypot(XX - x, 1.2 * (YY - deck + 6)) for x in at], 0)
    woods = T.name == T.index('ab_edmonton_wood')
    T.step = np.where(woods & (near < 3.6), T.step + np.where(near < 2.1, 1.6, 0.8), T.step)
    side = np.min([np.abs(XX - x) for x in at], 0)
    T.put((YY == deck - 3) & ~np.isin(XX, [x - 1 for x in at]), 'ab_plank', 4.4)
    for x in at:
        for y in range(deck - 4, deck):
            T.dot(x, y, 'ab_steel', 3.6)
        T.dot(x, deck - 6, 'ab_lamp', 9.8)
        T.dot(x, deck - 5, 'ab_lamp', 7.4)
    T.put(YY == deck, 'ab_plank', np.where(side < 1, 8.8, np.where(side < 3, 7.8, 6.6)))
    T.put(YY == deck + 1, 'ab_edmonton_stone', 1.6)
    for x in piers:
        T.put((YY > deck + 1) & (YY <= deck + 4) & (XX >= x) & (XX < x + 2), 'ab_edmonton_stone', np.where(XX == x, 4.0, 2.0))
    return at


# ---- the cyclists: m helmet, M its lit top, s skin, c jacket, d its shaded back, t trousers, u shoe, b bicycle, w tyre, L white lamp, R red lamp. They ride to the right
CYCLIST = [['....Mmm...',
            '....mss...',
            '...ccs....',
            '..dcccss..',
            'R.dcc...bL',
            '.wwttbbww.',
            'w..wtbw..w',
            'w..wt.w..w',
            '.ww.u..ww.'],
           ['....Mmm...',
            '....mss...',
            '...ccs....',
            '..dcccss..',
            'R.dcct..bL',
            '.wwbttbww.',
            'w..wbtw..w',
            'w..w.uw..w',
            '.ww....ww.']]
RIDERS = [dict(M=('ab_white', 8), m=('ab_white', 5), s=('ab_skin', 7.6), c=('ab_red', 6.0), d=('ab_red', 4.4), t=('ab_denim', 4.4), b=('ab_teal', 6)),
          dict(M=('ab_yellow', 7), m=('ab_yellow', 5), s=('ab_skin', 4.8), c=('ab_teal', 6.6), d=('ab_teal', 5.0), t=('ab_plum', 4.4), b=('ab_orange', 6)),
          dict(M=('ab_red', 6.6), m=('ab_red', 5), s=('ab_skin', 8.2), c=('ab_yellow', 6.4), d=('ab_yellow', 4.4), t=('ab_denim', 3.6), b=('ab_orange', 4.6))]
RIDE, STRIDE = 120, 5                                                      # a lap and a step: 24 steps on the even frames, so that the bridge lies empty for a moment once a loop


def cyclist(T, x, foot, look, turn=0):
    if x < 2 or x > 53:                                                   # nothing until four or more columns are clear of the trees at either end
        return
    ink = dict(RIDERS[look], w=('ab_steel', 1.8), u=('ab_white', 6), L=('ab_white', 10), R=('ab_red', 6))
    T.sprite(CYCLIST[turn % 2], x, foot, ink)


# ---- the raft, going left, drawn by hand, its last row the dark waterline: H and h helmets, s z skin, the life jackets c (its shade d), e, i, k, g; T tube, l its lit top, o its shade, f the dark floor, b a band round the tube, q water in its shade
RAFT = ['........HH........HH.......',
        '...hh...zz...hh...ss...HH..',
        '...ss..eee...zz..kkk...ss..',
        '..cccd.eeE..iiij.kkK..gggG.',
        'll.ccdfeeEff.iijfkkKff.ggll',
        'TTlllbllllllblllllllblllTTT',
        'TTTTTbTTTTTTbTTTTTTTbTTTTTT',
        '.ooooboooooobooooooobooooo.',
        '..qqqqqqqqqqqqqqqqqqqqqqq..']
CREW = dict(H=('ab_red', 6.0), h=('ab_white', 7.6), s=('ab_skin', 8.0), z=('ab_skin', 5.0), c=('ab_yellow', 6.6), d=('ab_yellow', 4.0), e=('ab_teal', 6.4), E=('ab_teal', 4.8), i=('ab_yellow', 7.0), j=('ab_yellow', 4.4),
            k=('ab_teal', 6.6), K=('ab_teal', 5.0), g=('ab_yellow', 6.2), G=('ab_yellow', 4.0), T=('ab_red', 4.8), l=('ab_red', 6.8), o=('ab_red', 2.6), b=('ab_red', 1.8), f=('ab_steel', 1.0), q=('ab_edmonton_river', 0.4))
HANDS = (2, 12, 22)                                                       # the columns of the three near paddles' upper hands
# a stroke: how far back along the raft the paddle has come, how high it is lifted, and whether its blade is in the water
STROKE = ((0, 0, True), (1, 0, True), (2, 0, True), (2, 1, False), (1, 1, False), (0, 1, False), (0, 0, True), (0, 0, True))
DRIFT, SLIDE = 96, 4                                                        # 24 steps on the odd frames, so that raft and riders never change together


def raft(T, x, y, stroke=0):
    """The raft, its first column at x and its waterline on the row y; stroke: 0 to 7. All paddles keep one slant."""
    T.sprite(RAFT, x, y, CREW)
    back, up, wet = STROKE[stroke % 8]
    for n, hand in enumerate(HANDS):
        at = x + hand + back
        for i in range(5):
            T.dot(at - i, y - 5 - up + i, 'ab_plank' if i < 4 else 'ab_yellow', 4.6 if i < 4 else 8.0)
        T.dot(at - 5, y - up, 'ab_yellow', 8.0)
        if wet:
            T.dot(at - 6, y, 'ab_edmonton_river', 6.2)


# ---- the two pictures. Towers: (first column, columns, roof row, paint, columns of side, pieces on the roof), far ones first

PLAN = {
    True: dict(
        sky=((0, 0.75), (7, 2.0), (12, 3.5), (16, 5.0), (19, 7.0), (25, 9.25)), stars=((5, 3, 5.0), (36, 3, 4.6), (58, 5, 5.2), (46, 8, 4.4), (9, 9, 4.6)),
        towers=((2, 5, 20, 'd', 2, ()), (21, 5, 15, 'd', 2, ()), (35, 5, 17, 'b', 2, ()), (46, 4, 21, 'd', 1, ()), (59, 6, 23, 'b', 2, ()),
                (7, 6, 16, 'b', 2, ()), (14, 7, 10, 's', 2, ((0, 3, -2),)), (26, 7, 6, 'g', 2, ((1, 3, 2),)), (40, 6, 14, 's', 2, ()), (51, 7, 11, 'p', 2, ()),
                (0, 5, 23, 's', 1, ()), (11, 6, 22, 'g', 2, ()), (20, 7, 21, 's', 2, ((1, 2, 1),)), (34, 5, 23, 'g', 1, ())),
        panes=((41, 17, 2, 2.0, (4, 1)), (28, 11, 2, 8.0, (10, -1)), (16, 20, 2, 2.0, (14, 1)), (53, 13, 2, 8.0, (19, -1))),
        crest=((0, 26), (10, 28), (24, 26.5), (38, 29), (50, 28), (63, 25)), bank=39, deck=47, ranks=((0.0, 2.8, 4.2), (0.20, 3.6, 3.4), (0.44, 4.4, 2.8), (0.74, 5.0, 2.2)),
        trail=((20, 33), (37, 33), (54, 33)), posts=6, piers=(20, 41),
        pieces=((3, 19, 23, 8.0), (3, 39, 43, 8.2), (4, 30, 33, 7.4), (4, 51, 53, 7.2)), clumps=((0, 37, 4.2, 3.2), (63, 37, 3.8, 3.2), (0, 42, 4.6, 3.2), (1, 48, 6.0, 2.6), (-1, 54, 5.0, 2.0), (62, 43, 4.2, 3.0), (63, 49, 5.0, 2.4), (64, 55, 3.6, 1.8)),
        riders=((0, 8), (1, 27), (2, 47)), raft=(24, 60)),
    False: dict(
        sky=((0, 0.75), (10, 1.75), (23, 2.9), (26, 4.75), (29, 7.0), (33, 9.5)), stars=((3, 4, 5.0), (60, 3, 5.0)),
        towers=((1, 5, 23, 'd', 2, ()), (10, 5, 22, 'b', 2, ()), (48, 5, 17, 'd', 2, ()), (59, 5, 15, 'b', 2, ()),
                (5, 6, 14, 's', 2, ((0, 3, -2),)), (53, 7, 8, 'g', 2, ((1, 3, 2),)),
                (0, 4, 27, 'g', 1, ()), (14, 6, 28, 's', 2, ()), (22, 5, 27, 'g', 2, ()), (29, 6, 29, 'b', 2, ()), (37, 5, 27, 's', 2, ()), (44, 6, 26, 'p', 2, ()), (60, 4, 25, 's', 1, ())),
        panes=((55, 16, 2, 2.0, (4, 1)), (6, 20, 2, 8.0, (10, -1)), (7, 24, 2, 2.0, (15, 1)), (55, 22, 2, 8.0, (20, -1))),
        crest=((0, 30.5), (10, 32.5), (24, 31.5), (38, 33.5), (50, 33), (63, 30)), bank=41, deck=49, ranks=((0.0, 2.6, 4.2), (0.24, 3.3, 3.4), (0.50, 4.0, 2.8), (0.76, 4.6, 2.2)),
        trail=((20, 36), (37, 37), (54, 37)), posts=6, piers=(20, 41),
        pieces=((3, 19, 23, 8.0), (3, 39, 43, 8.2), (4, 30, 33, 7.4), (4, 51, 53, 7.2)), clumps=((0, 39, 4.2, 3.2), (63, 39, 3.8, 3.2), (0, 44, 4.4, 3.2), (1, 50, 6.0, 2.6), (-1, 56, 5.0, 2.0), (62, 45, 4.0, 3.0), (63, 51, 5.0, 2.4), (64, 57, 3.6, 1.8)),
        riders=((0, 8), (1, 27), (2, 47)), raft=(24, 61)),
}


def clump(T, x, y, r, tone, seed):
    """One round tree of the near bank, in four flat tones with a ragged edge."""
    u, v = (XX - x) / r, (YY - y) / (0.92 * r)
    d = np.hypot(u, v) + 0.30 * (vn(XX, YY, 1.5, seed) - 0.5)
    own = np.hypot(u + 0.30, v + 0.45) + 0.45 * (vn(XX, YY, 2.2, seed + 7) - 0.5)
    T.put(d < 1, 'ab_edmonton_wood', np.select([own < 0.40, own < 0.80, own < 1.15], [tone + 1.4, tone + 0.4, tone - 0.8], tone - 1.8))


_STILL = {}


def backdrop(art):
    """What never moves: sky, stars, towers and woods."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P['sky'], ramp='ab_edmonton_sky')
        for x, y, s in P['stars']:
            T.dot(x, y, 'ab_white', s)
        for i, (x, w, top, paint, side, cap) in enumerate(P['towers']):
            tower(T, x, w, top, int(np.interp(x + w / 2, [q[0] for q in P['crest']], [q[1] for q in P['crest']])) - 1, paint, side, cap, seed=i + 1)
        wood(T, P['crest'], P['bank'] - 1, P['ranks'])
        _STILL[art] = T
    return _STILL[art]


def scene(art, k=0):
    P = PLAN[art]
    p = beat(k)
    S, T = backdrop(art), Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    panes(T, P['panes'], p)
    lamps(T, P['trail'])
    river(T, P['bank'], P['deck'], P['pieces'], p)
    at = bridge(T, P['deck'], P['posts'], P['piers'])
    gleams(T, at, P['deck'], p)
    for look, start in P['riders']:
        x = (start + STRIDE * (k // 2) + 12) % RIDE - 12
        if x < N:
            cyclist(T, x, P['deck'] - 1, look, k // 2 + look)
    for i, q in enumerate(P['clumps']):
        clump(T, *q, seed=i + 3)
    x, y = P['raft']
    x = (x - SLIDE * ((k + 1) // 2) + 28) % DRIFT - 28
    if -22 <= x < N - 5:                                                  # no scrap of it at the panel's edges
        raft(T, x, y, (k + 1) // 2)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river valley')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('ab_edmonton_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
