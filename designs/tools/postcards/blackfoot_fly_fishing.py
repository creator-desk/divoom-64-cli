"""blackfoot-fly-fishing: a fly line unrolls in one long gold loop over a clear green river at evening, for the Montana series on a 64x64 LED panel.

The picture. Late sun on a wide, clear river between dark wooded hills. An angler in a cap, a brick-red shirt and waders stands thigh deep on the left, seen from the side, with a slim rod; from its tip a thin golden line runs out low over the water,
turns over at its far end and comes back above itself. Cottonwoods with pale trunks stand on the bank, smooth boulders lie in the stream, a riffle breaks the light, and a few mayflies drift over the water.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The loop rolls forward, turns over and the line lies down on the water. It drifts. A trout rises beside the fly, nose, then back, then tail, and the ring it leaves
spreads. The angler lifts the line off the water and throws it out behind, waits for it to straighten, and casts again. The trout is not caught.

The line is drawn in fixed poses (CAST), each a few hand-laid points joined by one smooth curve that starts at the rod's tip.

The face. The same river lies lower, and the whole cast happens below row 28: nothing at x 10-54 above that row changes. The clock stands on the evening sky in the series' dark pair."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blackfoot-fly-fishing'
FRAMES, SPEED = 48, 200
META = {"title": "Trout River", "category": "nature",
        "description": "Evening on a clear Montana river: a fly line loops gold over the green water, mayflies drift, and a trout rises beside the fly. "
                       "#montana #flyfishing #pixelart"}
TEXT = ('#08244A', '#561804')             # the series' dark pair, for pale skies

# The series' ramps used here: shadow .. full light, 11 steps (0-10); the last ones are this design's own.
pk.register_ramps({
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # old brick: ink plum (0-1), plum red (2-3), brick (4-5), rosy brick (6-7), peach (8-10)
    'mt_brick': pk.make_ramp(['#2A1448', '#5C2454', '#98404E', '#CC6C5A', '#F4A888', '#FFE2C8']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # cottonwood leaf: deep teal (0-1), green (2-4), yellow green (5-6), gold green (7-8), pale gold (9-10)
    'mt_cottonwood': pk.make_ramp(['#0C3850', '#18624E', '#4C9444', '#9CC248', '#E6E068', '#FFF8BA']),
    # apricot evening: blue violet (0-1), lilac (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'mt_evening': pk.make_ramp(['#4C6CCC', '#9088DC', '#E298C4', '#FFA688', '#FFC474', '#FFEAAA']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # the far range in haze: blue (0-1), slate lilac (2-4), mauve (5), rose apricot (6-7), apricot light (8-10)
    'mt_range': pk.make_ramp(['#34509C', '#5870B8', '#8C8AC8', '#CCA0B8', '#FCC6A0', '#FFEAC4']),
    # green river with gold evening light: deep green-blue (0-2), river green (3-4), lilac blue (5), rose lilac (6), apricot (7-8), pale gold (9-10)
    'mt_river': pk.make_ramp(['#0A3450', '#0E6068', '#26907E', '#B492D0', '#FFBE8A', '#FFF0BC']),
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # white sandstone: violet (0-1), lilac (2-3), rose cream (4-5), cream (6-8), white (9-10)
    'mt_sandstone': pk.make_ramp(['#4A4488', '#887CB8', '#CCACC0', '#F2D2B8', '#FFECCC', '#FFFDF0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # wheat, hay and dry grass: plum (0-1), copper (2-3), amber gold (4-5), gold (6-7), straw (8-10)
    'mt_wheat': pk.make_ramp(['#5E3058', '#A85A4C', '#E49440', '#FCC354', '#FFE28C', '#FFF8D2']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # a trout: deep olive (0-1), green bronze (2-4), green gold (5-7), pale gold (8-10)
    'mt_trout_back': pk.make_ramp(['#14323C', '#3C5A34', '#7C8A34', '#C0B444', '#F0DC7C', '#FFF6CC']),
    # the fly line in the last sun: copper (0-2), gold (3-6), bright gold (7-10)
    'mt_trout_line': pk.make_ramp(['#8C5438', '#D08C3C', '#F8BE40', '#FFD858', '#FFE87C', '#FFF4B0']),
})
FINE = ('mt_evening',)                    # laid in quarter steps; the others in half steps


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


def outline(pts):
    """For every column the row of a line through (column, row) points."""
    e = sorted(pts)
    return np.interp(XX, [q[0] for q in e], [q[1] for q in e])


def path(pts):
    """The pixels of a smooth curve through hand-laid (column, row) points, one pixel thin and without a gap or a corner."""
    q = np.array(pts, float)
    q = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]])
    out = []
    for i in range(1, len(q) - 2):
        for u in np.linspace(0, 1, 60):
            c = 0.5 * (2 * q[i] + (q[i + 1] - q[i - 1]) * u + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * u * u + (3 * q[i] - q[i - 1] - 3 * q[i + 1] + q[i + 2]) * u ** 3)
            a = (math.floor(c[0] + 0.5), math.floor(c[1] + 0.5))
            if not out or a != out[-1]:
                if len(out) > 1 and abs(a[0] - out[-2][0]) <= 1 and abs(a[1] - out[-2][1]) <= 1:
                    out.pop()
                out.append(a)
    return out


# ---- sky, hills and trees

def sky(T, stops):
    T.put(YY < N, 'mt_evening', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


def hill(T, line_, ramp, top, low, deep, fir=0.0, seed=1):
    """A wooded hill under the hand-laid skyline `line_`: `top` its step at the crest, `low` the step `deep` rows further down; broad slanting folds, and, with fir, the fine uneven points of conifers along the crest."""
    crest = outline(line_) - fir * np.maximum(0, vn(XX, 0 * XX, 1.5, seed) - 0.45) * 3.2
    d = YY - np.round(crest)
    fold = vn(XX - 0.7 * YY, YY * 0.5, 6.0, seed + 1) - 0.5
    grain = vn(XX, YY * 0.7, 1.7, seed + 2)
    s = np.interp(d, [0, deep], [top, low]) + 1.1 * fold + np.select([grain > 0.74, grain < 0.2], [0.5, -0.5], 0.0)
    T.put(d >= 0, ramp, whole(np.clip(s, 0.5, 10), 2))


def cottonwood(T, trunks, lobes, light=0.0, seed=1, bark=5.6, shade=64):
    """A cottonwood. trunks: (points, width) pale limbs from the foot up; lobes: (column, row, reach across, reach up) of its broad, uneven crown. The crown is one dark body with a ragged edge first, then some forty small flat clumps of leaf, each
    lit on its upper left, the whole crown gold toward the low sun at the left and deep green away from it; below the row `shade` the hill's shadow lies on it."""
    for pts, wide in trunks:
        for x, y in path(pts):
            for i in range(wide):
                T.dot(x + i, y, 'mt_sandstone', bark + light - 1.9 * i - 1.6 * (wide == 1) - 0.9 * (float(_hash(float(y), 3.0, seed)) > 0.72))
    rough = 0.42 * (vn(XX, YY, 1.7, seed) - 0.5) + 0.34 * (vn(XX, YY, 3.4, seed + 1) - 0.5)
    body = np.zeros((N, N), bool)
    side = np.full((N, N), -9.0)
    for x, y, a, b in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        on = np.hypot(u, v) + rough < 1
        side = np.where(on, np.maximum(side, -0.75 * u - 0.75 * v), side)
        body |= on
    T.put(body, 'mt_cottonwood', whole(1.5 + light + 0.8 * np.clip(side, -1, 1), 1))
    k = 0
    for y in np.arange(-2, 60, 1.7):
        for x in np.arange(-2, 66, 2.9):
            k += 1
            cx, cy = x + 2.2 * float(_hash(float(k), 1.0, seed)), y + 1.2 * float(_hash(float(k), 2.0, seed))
            i, j = int(round(cx)), int(round(cy))
            if not (0 <= i < N and 0 <= j < N and body[j, i]) or float(_hash(float(k), 3.0, seed)) < 0.25:
                continue
            s = 2.5 + light - 1.8 * float(np.clip((j - shade) / 4, 0, 1)) + 2.5 * float(side[j, i]) + 1.5 * (float(_hash(float(k), 4.0, seed)) - 0.5)
            for dx, dy, t in ((0, 0, 0.8), (1, 0, 0.2), (-1, 1, 0.2), (0, 1, -0.4), (1, 1, -1.0)):
                if 0 <= i + dx < N and 0 <= j + dy < N and body[j + dy, i + dx]:
                    T.dot(i + dx, j + dy, 'mt_cottonwood', whole(min(6.5, max(0.8, s + t)), 1))


def bank(T, top, deep, seed=5):
    """The far bank: a low uneven strip of grass and willow over a dark wet edge on the level waterline `top`."""
    h = deep + 3.4 * (vn(XX, 0 * XX, 4.6, seed) - 0.45) + 1.2 * (vn(XX, 0 * XX, 1.6, seed + 1) - 0.5)
    d = top - 1 - YY
    on = (d >= 0) & (d < h)
    T.put(on, 'mt_cottonwood', whole(np.where(d < 1, 0.6, 1.8 + 1.9 * (d > h - 1.5) * (vn(XX, 0 * XX, 5.0, seed + 2) > 0.36) + 0.9 * (vn(XX, YY, 1.6, seed + 3) - 0.5)), 1))


# ---- the river

def drift(p, y, seed):
    """Noise along one row that travels one pixel downstream a pose and repeats every 32 columns, so that it closes with the loop."""
    f = (XX - p) / 3.2
    i = np.floor(f)
    t = f - i
    t = t * t * (3 - 2 * t)
    a, b = _hash(np.mod(i, 10), y, seed), _hash(np.mod(i + 1, 10), y, seed)
    return a + (b - a) * t


ROWS = (0.12, -0.3, 0.04, -0.2, 0.12, -0.34, -0.16, 0.08, -0.3, 0.1, -0.24)


def river(T, P, p):
    """Clear green water from the level row `top`: dark with the hills' image under the far bank, then broken evening light in level dashes that slide downstream through fixed pools of light (glow: column, row, reach across, reach down, strength,
    step), and near us the bed's dull stones."""
    top = P['top']
    q = YY - top
    s = np.interp(q, [0, 1, 4, 9, 15, 24], [0.8, 1.4, 2.2, 2.9, 2.6, 1.7]) + 0.9 * (vn(XX / 5.0, YY, 1.5, 21) - 0.5)
    T.put(q >= 0, 'mt_river', whole(s, 2))
    for x, y, a, b, t in P['bed']:                                   # stones on the bed
        on = np.hypot((XX - x) / a, (YY - y) / b) + 0.2 * (vn(XX, YY, 2.0, 22) - 0.5) < 1
        T.put(on, 'mt_river', t)
        T.put(on & (YY < y), 'mt_river', t + 0.8)
    much, tone = np.zeros((N, N)), np.zeros((N, N))
    for x, y, a, b, k, t in P['glow']:
        e = k * np.exp(-np.abs((XX - x) / a) ** 2.2 - np.abs((YY - y) / b) ** 2.2)
        tone = np.where(e > much, t, tone)
        much = np.maximum(much, e)
    n = drift(p, YY, 23)
    row = np.array(ROWS)[(q % len(ROWS)).astype(int)]                # some rows hold more light than others, so that the dashes stay thin
    edge = 1.0 - 0.62 * much - row
    on = (q >= 1) & (much > 0.08) & (n > edge)
    T.put(on, 'mt_river', whole(tone - 1.3 * (n < edge + 0.07) - 1.4 * (row < 0), 2))


def boulder(T, x, y, a, b, light=0.0, seed=1):
    """A smooth boulder in the stream, its middle column x, its level waterline row y, a columns to each side, b rows high: a rounded top lit from the left in three flat tones, a wet dark foot, broken pale water at its upstream side."""
    u = (XX - x) / a
    top = y + 1 - b * np.clip(1 - np.abs(u * 0.94 + 0.08) ** 2.2, 0, 1) ** 0.6
    on = (np.abs(u) < 1) & (YY >= np.round(top)) & (YY <= y)
    d = YY - np.round(top)
    own = -0.9 * u - 0.5 * d / max(1, b) * 2 + 0.5 * (vn(XX, YY, 2.4, seed) - 0.5)
    T.put(on, 'mt_rock', whole(np.select([own > 0.45, own > -0.25, own > -0.9], [6.6, 5.0, 3.4], 2.2) + light, 1))
    T.put(on & (YY == y), 'mt_rock', 1.2)


def riffle(T, marks, p):
    """Quick shallow water: short leaning crests (column, row, length, step) that slide to and fro by a pixel, each in its own time."""
    for i, (x, y, long, t) in enumerate(marks):
        at = x + int(round(1.0 * math.sin(2 * math.pi * (p / BEATS * 2 + 0.37 * i))))
        for j in range(long):
            T.dot(at + j, y + (j * 2 >= long and long > 3), 'mt_river', t - 0.8 * (j == 0 or j == long - 1))


# ---- the angler, facing right, from the cap to the waterline. C c cap, B its peak, h hair, s skin, S shaded skin, e the eye, R r shirt, W w waders, k belt and straps
ANGLER = {
    17: ['..CCCC....', '.CCCCCBBB.', '.hhsss....', '.hhses....', '.hhssss...', '..hssS....', '...sS.....', '.RRRRr....', 'RRRrRRr...', 'RRRrRRr...', 'RRWWWWr...', '.WWWWWw...', '.kkkkkk...', '.WWWWww...', '.WWWWww...', '.WWW.ww...', '.WW..ww...'],
    14: ['..CCC...', '.CCCCBB.', '.hhsss..', '.hhses..', '..hssss.', '...sS...', '.RRRRr..', 'RRRrRRr.', 'RRWWWWr.', '.WWWWw..', '.kkkkk..', '.WWWww..', '.WW.ww..', '.WW.ww..'],
}
WEAR = dict(C=('mt_sandstone', 7.6), c=('mt_sandstone', 5.4), B=('mt_sandstone', 3.2), h=('mt_bison', 1.6), s=('mt_skin', 7.4), S=('mt_skin', 5.4), e=('mt_bison', 1.0), R=('mt_brush', 4.2), r=('mt_brush', 2.6),
            W=('mt_wheat', 3.2), w=('mt_wheat', 1.6), k=('mt_bison', 1.4))

# The cast. All places are (columns to the right of the angler's back, rows above the waterline) in the art version's pixels; the face takes SMALL of them.
SMALL = 0.80
BONE = 3.5                                # the casting arm's upper arm, and as long the forearm
# the rod by pose: the hand, the middle of the rod (it bends under load), its tip
RODS = {
    'fish': ((10, 8), (18, 10.6), (26, 13)),
    'lift': ((10, 10), (17, 18), (23, 24)),
    'load': ((9.8, 12), (14, 22), (20, 29)),
    'back': ((9, 13), (8.4, 22), (4.6, 30.6)),
    'stop': ((9, 13), (8.2, 22.8), (4, 31)),
    'push': ((9, 13), (10.2, 22), (8, 31)),
    'cast': ((9.6, 12.2), (17, 20), (23, 26)),
    'down': ((10.4, 10), (18, 15), (26, 19)),
}
OPEN = [(33, 26.4), (40, 27), (42, 29.4), (40, 32), (33, 33.4), (21, 34.2), (9, 35)]
# the line by pose: the rod, then points from the rod's tip to the fly
CAST = {
    0: ('cast', OPEN),
    1: ('cast', [(34, 25.6), (41.4, 26), (43.4, 28.2), (41, 30.6), (33, 32), (22, 33)]),
    2: ('down', [(34, 20.4), (41.4, 22), (43.4, 24.4), (41, 26.8), (34, 28)]),
    3: ('down', [(33, 18), (39, 16), (43, 12), (44, 8)]),
    4: ('fish', [(29, 8), (32, 4), (37, 3), (42, 4)]),
    19: ('lift', [(28, 13), (33, 4.6), (38, 1), (43, 0.6)]),
    20: ('load', [(26, 22), (31, 12), (36, 5), (42, 2)]),
    21: ('back', [(12, 29.6), (22, 24), (30, 16), (36, 8)]),
    22: ('stop', [(-4, 31.2), (-8.4, 32.8), (-8, 35), (0, 36.2), (12, 34.8), (23, 30), (31, 23.4)]),
    23: ('stop', [(-7, 31.2), (-13.4, 33), (-13, 35), (-5, 36.4), (8, 35.4), (19, 31.8)]),
    24: ('stop', [(-4, 33), (-12, 35), (-19, 36)]),
    25: ('stop', [(-4, 32.6), (-12, 34), (-19, 34.6)]),
    26: ('push', [(1, 33), (-8, 34), (-19, 33.4)]),
    27: ('cast', [(26.6, 27.4), (27.4, 30), (24, 32.4), (14, 34.4), (2, 34.6), (-8, 33.6), (-18, 32)]),
    28: ('cast', [(28, 26.6), (31, 28.4), (30, 31), (24, 33), (12, 35), (0, 35), (-12, 33.4)]),
    29: ('cast', [(29, 26.4), (34, 27.4), (35, 29.6), (32, 32), (24, 33.6), (12, 35), (-5, 34.6)]),
    30: ('cast', [(30, 26.4), (36, 27), (38, 29.2), (35.6, 32), (27, 33.6), (14, 35), (0, 35)]),
    31: ('cast', [(32, 26.4), (38, 27), (40, 29.4), (38, 32), (30, 33.6), (18, 34.6), (5, 35)]),
}
LAID = [(28, 7), (30, 2.6), (35, 1), (42, 1.6)]               # just laid on the water
GONE = [(28.6, 6.4), (31.6, 0.6), (38, -1), (44, 0.4)]               # after its drift, the belly a little ahead


def line_at(p):
    """The rod's name and the line's points at pose p; while it lies on the water it goes with the stream by whole steps."""
    if p in CAST:
        return CAST[p]
    u = round((p - 5) / 13 * 4) / 4
    return 'fish', [(a + (c - a) * u, b + (d - b) * u) for (a, b), (c, d) in zip(LAID, GONE)]


def elbow(a, b, bone):
    """The elbow of an arm of two equal bones between shoulder and hand, below the line between them; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(math.hypot(dx, dy), 0.1)
    if far > 2 * bone + 0.05:
        raise ValueError(f'out of reach: {a} to {b} is {far:.1f}')
    out = math.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def angler(T, P, p):
    """The angler, the rod and the line at pose p."""
    x, foot, tall = P['angler']
    k = 1.0 if tall == 17 else SMALL

    def at(q):
        return x + k * q[0], foot - k * q[1]
    name, pts = line_at(p)
    hand, mid, tip = (at(q) for q in RODS[name])
    T.sprite(ANGLER[tall], x, foot, WEAR)
    rod = path([hand, mid, tip])
    for i, (a, b) in enumerate(rod):
        T.dot(a, b, 'mt_plank', 7.0 if i > 3 else 4.0)
    for a, b in path([rod[-1]] + [at(q) for q in pts])[1:]:
        T.dot(a, b, 'mt_trout_line', 8.4)
    shoulder = at((4.0, 8.6))
    joint = elbow(shoulder, hand, BONE * k)
    for lower, step in ((1, 3.0), (0, 5.2)):                                        # the sleeve, two pixels thick
        for a, b in ((shoulder, joint), (joint, hand)):
            steep = abs(b[1] - a[1]) > abs(b[0] - a[0])
            for u, v in pk.line(*a, *b)[:-1]:
                T.dot(u + lower * steep, v + lower * (not steep), 'mt_brush', step)
    x, y = rod[0]
    for a, b, step in ((0, 0, 7.8), (0, 1, 7.8), (1, 1, 6.4)):                      # the fist, a finger round the rod
        T.dot(x + a, y + b, 'mt_skin', step)


def wading(T, P, p):
    """The water closes round the waders on one row, and runs on behind them."""
    x, foot, tall = P['angler']
    w = 7 if tall == 17 else 6
    s = (p // 4) % 2
    for a, b, long, t in ((-2 + s, 1, 4, 6.4), (3 + s, 1, 5, 5.4), (w + 1 - s, 2, 4, 5.8), (0, 3, 3, 4.6)):
        for i in range(long):
            T.dot(x + a + i, foot + b, 'mt_river', t)


# ---- the trout, facing upstream. g its back, G the green-gold flank, o a spot, r the rosy side, p its pale jaw and belly, e the eye, f the fin, w white water, u its lilac shade, d dark water
TROUT = {
    0: ['..gg......', '..pGeg....', '...pGGog..', '....prGGg.', '....dprrGG', '...wwdddww'],
    1: ['....gg.....', '.ggGGGgg..G', 'gGeGoGoGgGG', 'pGGrrrrrrGG', '.wwdddddwwG'],
    2: ['....gg....G', '..gGGGggG.G', '.GGoGoGoGGG', 'wGerrrrrGG.', '.wwddddwww.'],
    3: ['......G..G', '......GG.G', '.......GGg', '..gggggGG.', 'wgGoGGoGr.', 'wwrrrrrdww'],
    4: ['......w...', '..w....w..', '...uwwu.w.', '.uwwuwwwu.', 'uu.uddu.uu'],
}
FISH = dict(g=('mt_trout_back', 3.4), G=('mt_trout_back', 6.4), o=('mt_trout_back', 1.0), r=('mt_brick', 7.0), p=('mt_trout_back', 8.6), e=('mt_bison', 0.0), f=('mt_trout_back', 2.4), w=('mt_river', 9.2), u=('mt_river', 6.2), d=('mt_river', 1.0))
RISE = 9                                  # the pose in which it comes up
# the ring by its age: rows from its middle, a near and a far arc, open at both sides
RINGS = (['.xxx.', '.....', 'xx.xx'], ['..xxxx..', '........', 'x......x', '.xxx.xx.'], ['...xxxxx...', '...........', 'x.........x', '.xxxx.xxx..'],
         ['....xxxxxx....', '..............', '..............', 'x............x', '..xxxxx.xxxx..'], ['......xxxxx.....', '................', '................', 'x..............x', '...xxxxxx..xxx..'])


def trout(T, P, p):
    x, y = P['trout']
    age = p - RISE + 2
    if 0 <= age < 2 or 6 <= age < 13:
        rows = RINGS[(0, 1)[age] if age < 2 else (1, 2, 2, 3, 3, 4, 4)[age - 6]]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'x':
                    T.dot(x + 5 - len(row) // 2 + i, y - len(rows) // 2 + j, 'mt_river', (7.4, 8.2, 0, 0, 0, 0, 8.2, 8.0, 7.6, 7.0, 6.4, 5.8, 5.2)[age])
    if p - RISE in TROUT:
        T.sprite(TROUT[p - RISE], x, y + 1, FISH)


# ---- the mayflies: two upright wings over a thin body with its tail up
FLY = [['w.v', '.b.'], ['v.w', '.b.']]


def mayflies(T, P, p):
    """A loose hatch: each fly goes slowly round a small uneven path of its own, a pixel at a time."""
    for i, (x, y, a, b, ph) in enumerate(P['flies']):
        t = 2 * math.pi * (p / BEATS + ph)
        u, v = math.floor(x + a * math.sin(t) + 0.5), math.floor(y + b * math.cos(t) + 0.8 * b * math.sin(2 * t) + 0.5)
        T.sprite(FLY[i % 2], u, v, dict(w=('mt_white', 6.6), v=('mt_white', 2.6), b=('mt_sandstone', 4.0)))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (5, 2.0), (10, 4.25), (15, 6.75), (20, 8.75)],
        far=[(-1, 12), (6, 10), (14, 13), (22, 15), (30, 12), (38, 9), (46, 8), (54, 11), (64, 14)],
        near=[(-1, 13), (8, 16), (16, 19), (24, 19), (34, 17), (44, 16), (52, 13), (58, 11), (64, 9)],
        top=40, angler=(17, 54, 17), trout=(47, 60),
        trees=(dict(trunks=(), lobes=((53, 33, 4, 3.2), (58, 32, 4.6, 3.8), (63, 31, 4.4, 5)), light=-0.7, seed=4),
               dict(trunks=(([(4, 41), (5, 34), (4, 27), (4, 24)], 2),), lobes=((2, 8, 8, 6.4), (10, 13, 5.4, 4.4), (2, 18, 8, 6), (10, 21.6, 6, 4.4), (3, 26, 6.6, 4), (6, 31, 5, 3.4)), light=1.2, seed=9, bark=2.1, shade=19)),
        bed=[(8, 61, 4, 1.6, 1.6), (36, 62, 4.6, 1.8, 1.8), (24, 62.4, 3.4, 1.4, 2.0), (62, 58, 4, 1.6, 1.8)],
        glow=[(3, 47, 12, 6, 1.0, 8.2), (30, 48, 13, 4.0, 0.95, 6.2), (31, 59, 14, 3, 0.9, 6.6), (12, 58, 12, 3.4, 0.95, 7.8), (52, 43, 12, 2.0, 0.8, 6.4)],
        rocks=[(49, 43, 3, 2.4, -0.4, 2), (8, 43, 3.4, 2.6, 0.0, 3), (58.5, 48, 4.6, 5, 0.2, 4), (1, 63, 8, 7, -0.4, 5)],
        riffle=[(44, 43, 4, 6.0), (49, 44, 5, 7.0), (44, 46, 4, 6.4), (51, 42, 3, 5.4), (50, 47, 4, 6.0)],
        flies=[(17, 32, 1.8, 1.4, 0.0), (47, 33, 1.4, 1.2, 0.28), (57, 37, 1.4, 1.2, 0.21), (37, 50, 1.8, 1.4, 0.0), (9, 44, 1.8, 1.4, 0.0)]),
    False: dict(
        sky=[(0, 1.75), (4, 2.25), (14, 3.25), (20, 4.75), (25, 7.0), (30, 8.75)],
        far=[(-1, 22), (5, 22), (12, 26), (20, 28), (28, 27.4), (36, 25.6), (44, 25), (52, 25.4), (64, 27)],
        near=[(-1, 25), (8, 27), (16, 29), (26, 29), (36, 28.4), (46, 28), (53, 27), (58, 23.6), (64, 20)],
        top=45, angler=(17, 58, 14), trout=(52, 61),
        trees=(dict(trunks=(), lobes=((57, 38, 3.4, 3), (61, 35, 4, 4.6), (64, 32, 4, 6)), light=-0.7, seed=4),
               dict(trunks=(([(3, 46), (4, 39), (3, 32), (4, 24)], 2),), lobes=((0, 15, 5, 7), (4, 20, 5, 6), (1, 27, 6, 5), (6, 28, 4.4, 4), (4, 33, 5.6, 3.6), (6, 36, 4.6, 3.2)), light=1.0, seed=9, bark=2.3, shade=31)),
        bed=[(34, 62, 4.6, 1.6, 1.8), (62, 62, 4, 1.6, 1.8)],
        glow=[(2, 52, 11, 5, 1.0, 8.2), (30, 52, 13, 3.4, 0.95, 6.2), (30, 62, 12, 2, 0.9, 6.6), (52, 48, 12, 2.0, 0.8, 6.4)],
        rocks=[(48, 48, 3, 2.4, -0.4, 2), (9, 48, 3.2, 2.6, 0.0, 3), (58.5, 53, 4.4, 4.4, 0.2, 4), (1, 63, 7, 5, -0.4, 5)],
        riffle=[(44, 48, 4, 6.0), (49, 49, 5, 7.0), (45, 51, 4, 6.4), (52, 47, 3, 5.4)],
        flies=[(13, 38, 1.8, 1.4, 0.0), (52, 40, 1.8, 1.4, 0.14), (57, 46, 1.4, 1.2, 0.5), (34, 56, 1.8, 1.4, 0.35)]),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    hill(T, P['far'], 'mt_range', 2.4, 1.6, 10, seed=31)
    hill(T, P['near'], 'mt_spruce', 3.0, 1.2, 20, fir=1.0, seed=33)
    cottonwood(T, **P['trees'][0])
    bank(T, P['top'], 3)
    cottonwood(T, **P['trees'][1])
    river(T, P, p)
    for x, y, a, b, light, seed in P['rocks']:
        boulder(T, x, y, a, b, light, seed)
    uncross(T)
    riffle(T, P['riffle'], p)
    wading(T, P, p)
    trout(T, P, p)
    mayflies(T, P, p)
    angler(T, P, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cast')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('mt_evening', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
