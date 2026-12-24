"""Where It Starts: a child hops across stepping stones where the Mississippi leaves a pine-ringed lake in Minnesota.

The picture: a bright morning at the end of August, the sun high on the left. The lake lies flat and blue behind a loose line of thirteen boulders, unlike in size, gap and tone; pines ring it in one low level shore, with reeds and lily pads at the edge. Between the stones the young river slips out and runs toward us, shallow and clear over sand, between two grassy banks. A mother stands a stone behind with her hand out, the child is in mid-hop over the widest gap, and a grandparent in a straw hat wades at the far end with the water at the shins.

Scale: 11.2 px to the metre at the stones. The mother is 19 px (1.7 m), the child 13 px (1.15 m), the stones 4 to 11 px (0.4 to 1 m), and the panel's width 5.7 m of a stream about 6 m wide. The dragonflies are close to us and drawn large: at the stones one would be under 1 px.

The story, one a loop: the child, in the air at frame 0, lands, wobbles, steadies, turns and waves to the mother, hops back to her hand, looks round and jumps again. One dragonfly sits on a reed, the others hang and dart. The water slides between the stones in slow steps, each piece moving into the next one's place.

The face: the same people and stones six rows lower under plain sky for the clock and date; nothing moves at columns 10 to 54 above row 28. One dragonfly fewer: there is no room over the lake.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'headwaters-stones'
FRAMES, SPEED = 48, 200
META = {"title": "Where It Starts", "category": "nature",
        "description": "A child hops across stepping stones where the Mississippi leaves a pine-ringed lake in Minnesota, a parent's hand held out behind and dragonflies over the clear brook. #minnesota #river #pixelart"}
TEXT = ('#083426', '#6A1E0C')         # the series' dark pair: a clock in deep pine green, a date in red pine bark

# The series' ramps used here, copied from its opener (boundary_waters_portage.py), then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear late-summer day: strong blue (0-1), clear blue (2-3), pale blue (4-5), haze (6-7), warm cream over the trees (8-10)
    'mn_day': pk.make_ramp(['#4A94E2', '#74B4EE', '#A4D2F6', '#CFE8F4', '#F6F0DA', '#FFF8E4']),
    # white summer cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mn_cloud': pk.make_ramp(['#7C9ED2', '#A8C2E4', '#D2DEEE', '#F2EEE6', '#FFF9EC', '#FFFFFC']),
    # blue lake by day: navy (0-1), deep blue (2-3), lake blue (4-5), bright blue (6), pale sky (7-8), sun (9-10)
    'mn_lake': pk.make_ramp(['#0E2E66', '#18529C', '#2E82CC', '#62B0E6', '#B6DEF2', '#FFF8DC']),
    # granite shelves, pink-grey: slate blue (0-1), mauve grey (2-3), grey (4-5), pink grey (6-7), warm pale (8-10)
    'mn_granite': pk.make_ramp(['#343C5E', '#5E6282', '#8E8A9C', '#BCACAC', '#E4CDBC', '#FFF2DE']),
    # wet river stones: slate green (0-1), grey (2-3), taupe (4-5), tan grey (6-7), pale (8-10)
    'mn_stones': pk.make_ramp(['#22344A', '#455668', '#78807E', '#AAA392', '#D8CBB0', '#FFF4DC']),
    # North Shore rock, black and red-brown: ink (0-1), plum slate (2-3), brown slate (4-5), red brown (6-7), lit edge (8-10)
    'mn_basalt': pk.make_ramp(['#10142E', '#2A2A46', '#4C4256', '#7E5A58', '#BC8A70', '#F6CFA4']),
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # moss, blueberry bushes, undergrowth: blue green (0-1), deep green (2-3), moss (4-5), bright moss (6-7), pale (8-10)
    'mn_moss': pk.make_ramp(['#123A46', '#1E5C46', '#3E8446', '#78B04C', '#BCD46C', '#F4F4B4']),
    # wild rice: teal (0-1), reed green (2-3), green gold (4-5), straw gold (6-8), pale gold (9-10)
    'mn_rice': pk.make_ramp(['#1E4650', '#4A7044', '#8E9A40', '#CEB44C', '#F6D87C', '#FFF4C6']),
    # lily pads: deep teal (0-1), pad green (2-4), fresh green (5-6), sheen (7-8), pale (9-10)
    'mn_lily': pk.make_ramp(['#0E3C50', '#1C6450', '#3A9256', '#80BE70', '#C6E4AC', '#F8FCDC']),
    # corn on the cob: brown (0-1), amber (2-3), corn yellow (4-6), butter (7-8), shine (9-10)
    'mn_corn': pk.make_ramp(['#6A3640', '#C07A2C', '#F4B42C', '#FFD54E', '#FFEC96', '#FFFCE0']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'mn_grey_hair': pk.make_ramp(['#3C4058', '#686C82', '#989CAC', '#C4C8D0', '#E6E8E8', '#FFFEF8']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # yellow cloth and raincoats: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'mn_yellow_cloth': pk.make_ramp(['#4E2C4C', '#9C5E3C', '#DC9C38', '#FCCC50', '#FFE998', '#FFFBE0']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
    # the young river over its bed: lake blue (0-1), clear blue (2-3), aqua (4-5), pale sand under water (6), sand gold (7-8), cream (9-10)
    'mn_headwaters_brook': pk.make_ramp(['#1E5C9C', '#2F86B8', '#5CB2B8', '#C4C29C', '#E8C486', '#FFEABC']),
    # a darner's body: ink (0-1), deep blue (2-3), bright blue (4-5), aqua shine (6-10)
    'mn_headwaters_fly': pk.make_ramp(['#0A1038', '#1C3A9C', '#2468E8', '#3CB4F0', '#A0F0F0', '#F0FFF8']),
    # rounded stone with iron in it: slate (0-1), plum grey (2-3), rose grey (4-5), warm grey (6-7), pale (8-10)
    'mn_headwaters_rust': pk.make_ramp(['#2A2E4C', '#56495E', '#8A6E6C', '#B89484', '#DEC2A6', '#FFF0D8']),
})
FINE = ('mn_day',)          # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mn_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def lake(T, rows, ramp='mn_lake', seed=4, on=None):
    """Calm water: rows of (first row, step), each a level band whose edge is broken into long pieces; far bands thin, near ones deep."""
    ys, ss = zip(*rows)
    at = YY + 1.5 * (vn(XX / 7.0, YY * 1.3, 1.0, seed) - 0.5) * np.clip((YY - ys[0]) / 8, 0, 1)
    s = np.interp(at, ys, ss)
    n = vn(XX / 8.0, YY * 1.1, 1.0, seed + 1)
    T.put((YY >= ys[0]) if on is None else on, ramp, whole(s + 0.5 * (n > 0.76) - 0.5 * (n < 0.2), 2))


def dashes(T, pieces, ramps=('mn_lake',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def pad(T, x, y, half, light=0.0, bloom=False):
    """A lily pad on still water: a flat disc `half` px to each side with a notch toward us, a pale far edge and a dark row below; bloom: a small white flower on its far edge."""
    d = np.hypot((XX - x) / half, (YY - y) / (0.42 * half))
    T.put((np.hypot((XX - x) / half, (YY - y - 1) / (0.42 * half)) < 1), 'mn_lily', 0.8)
    T.put(d < 1, 'mn_lily', whole(4.6 + 1.6 * (YY < y - 0.2 * half) - 1.0 * (XX > x + 0.4 * half) + light, 1))
    T.put((np.abs(XX - x - 1) < 0.6) & (YY > y) & (d < 1), 'mn_lily', 1.4)
    if bloom:
        T.sprite(['.W.w.', 'WWyWw', '.wWw.'], int(x) - 2, int(y) - int(0.4 * half), dict(W=('mn_white', 8.6), w=('mn_white', 4.4), y=('mn_corn', 5.0)))


# ---- the lake's far side, its reeds and the brook

def shore(T, trees, water, seed=3):
    """The pines round the lake, one low level wood: trees as hand-laid (column, rows tall, spread), far ones first, no two alike, each a narrow crown with a lit left side; a dark foot and a thin broken line of reeds on the one level row above `water`."""
    low = water - 3 - (vn(XX, 0 * XX, 5.0, seed) > 0.5)
    T.put((YY >= low) & (YY < water), 'mn_pine', 1.8)
    for k, (x, tall, wide) in enumerate(trees):
        d = YY - (water - tall)
        half = np.minimum(d * wide + 0.3, 3.4) - 0.8 * ((d % 3 == 2) & (d > 2))
        on = (d >= 0) & (YY < water) & (np.abs(XX - x) <= half)
        T.put(on, 'mn_pine', np.where(XX < x - 0.2 * half, 4.6, 2.8) - 0.6 * (k % 3 == 1) - 1.0 * (water - YY < 3))
    T.put((YY == water - 1) & (vn(XX, 0 * XX, 3.4, seed + 5) > 0.42), 'mn_rice', 4.4)


def mirrored(T, trees, water):
    """The wood in the calm lake: level pieces of dark blue-green under the shore, thinning out below."""
    for j, share in enumerate((1.0, 0.8, 0.62, 0.42, 0.25)):
        for x, tall, wide in trees:
            if tall > 3 + j * 1.1:
                for c in range(x - 2, x + 3):
                    if float(_hash(float(c // 3), float(j), 9)) < share and 0 <= c < N:
                        T.dot(c, water + j, 'mn_lake', 3.4 + 0.5 * j)


def grass(T, edge, seed=6):
    """The brook's own bank: short grass and moss below the hand-laid (column, row) line, a dark wet foot along the water."""
    top = np.floor(np.interp(XX, *zip(*edge)) + 1.2 * (vn(XX, 0 * XX, 1.6, seed) - 0.5) + 0.5)
    a, b = vn(XX, YY * 1.2, 2.3, seed), vn(XX + 0.9, YY * 1.2 + 1.1, 2.3, seed)
    T.put(YY >= top, 'mn_moss', whole(4.8 + 4.4 * (a - b) - 2.6 * (YY - top < 1) + 1.0 * (YY - top > 3), 1))


def reeds(T, blades, dy=0):
    """Reeds at the lake's edge: (column, foot row, rows tall, lean at the tip, step), separate stiff blades, dark at the foot."""
    for x, foot, tall, lean, step in blades:
        for j in range(tall):
            T.dot(math.floor(x + lean * (j / tall) ** 2 + 0.5), foot + dy - j, 'mn_rice', step - 2.0 * (j < 2) + 1.0 * (j > tall - 3))


def brook(T, top, low=64):
    """The young river: clear shallow water running toward us from the row `top`: lake blue between the stones, then aqua, then sand gold where it is thin, in long soft patches."""
    q = np.clip((YY - top) / (low - top), 0, 1)
    n = vn(XX / 3.2 + 0.05 * YY, YY / 1.1, 2.6, 11)
    channel = np.exp(-((XX - (30 - 9 * q)) / (9 + 7 * q)) ** 2)          # the deeper run down the middle, bending to the left
    s = np.interp(q, [0, 0.15, 0.30, 0.5, 1], [0.8, 2.2, 4.0, 5.2, 6.4]) - 2.2 * channel * np.clip(q * 2.2, 0, 1) + 3.4 * (n - 0.5)
    T.put(YY >= top, 'mn_headwaters_brook', whole(np.clip(s, 0.6, 8.6), 1))


PEBBLES = ((6, 58, 3, 5.0), (14, 61, 4, 4.0), (23, 59, 2, 5.6), (33, 61, 3, 4.4), (40, 57, 3, 5.4), (46, 61, 4, 4.4), (10, 55, 2, 5.4), (50, 56, 2, 5.0), (29, 56, 2, 4.8))

# the current: lanes from the gaps between the stones toward us, each a row of (column, row) points
LANES = (((28, 42), (27.5, 47), (25, 53), (20, 64)), ((14.4, 48), (13, 53), (8, 64)), ((42, 46), (42, 52), (39, 58), (36, 66)), ((51, 46), (52, 52), (52, 58), (49, 66)), ((30, 45), (32, 51), (31, 57), (28, 66)), ((2, 51), (0, 60), (-2, 66)))


def current(T, p, dy, where):
    """Where the water slips between the stones it breaks into a short white dash; each dash then slides toward us half a row or so a pose, longer and fainter as it goes, with a shorter one trailing at its side, and moves into the next one's place in a loop."""
    for k, lane in enumerate(LANES):
        ys = [q[1] + dy for q in lane]
        for i in range(3):
            u = (p / BEATS + i + 0.37 * k) / 3 % 1
            row = math.floor(ys[0] + (ys[-1] - ys[0]) * u)
            x = math.floor(np.interp(row, ys, [q[0] for q in lane]))
            long = 2 + int(4 * u)
            side = -1 if k % 2 else 1
            for c, r, up in [(x - long // 2 + j, row, 0.0) for j in range(long)] + [(x + side * (long // 2 + 1) + j, row - 1, 0.8) for j in range(long // 2)]:
                if 0 <= c < N and 0 <= r < N and where[r, c]:
                    if u < 0.3:
                        T.dot(c, r, 'mn_lake', 8.0 - 4.0 * u - up)
                    else:
                        T.step[r, c] = min(8.4, T.step[r, c] + 1.8 - up)


# ---- the stones: every one drawn by hand, j .. s the steps 0 .. 9 of its own ramp. (ramp, light, column, row of its top, rows)
STONES = (
    ('mn_stones', -0.2, 41, 35, ['.qqp..', 'onmmml']),
    ('mn_granite', -1.0, 12, 38, ['.ppoo..', 'onnnml.', '.llkkkk']),
    ('mn_headwaters_rust', -0.4, 58, 37, ['...qqp', '.qqqpp', 'qqpnnn', 'onnnmm', 'nmmmll', '.lkkkk']),
    ('mn_granite', -0.2, 43, 39, ['..rrqq..', '.rqqqqp.', 'qponnnml', 'onnmmmlk', '.lllkkk.']),
    ('mn_stones', 0.0, -3, 43, ['.qqqq..', 'qqqppo.', 'qpnnnnm', 'onnmmml', '.lllkk.']),
    ('mn_granite', 0.2, 3, 42, ['.rrrrrrqq..', 'qrrrqqqqqp.', 'pqqqqpponnm', 'onnlonnmmml', 'onnlmnmmmlk', '.mmmlmllkk.', '..kkkkkk...']),
    ('mn_headwaters_rust', 0.4, 17, 42, ['...rrqqq.', '.rrrrrqqp', 'rqqqqonnm', 'onnnlnnmm', 'onnmlmmlk', '.kkkkkk..']),
    ('mn_stones', 0.6, 33, 41, ['.rrrrrq..', 'rrrrqqqp.', 'qqqpponnm', 'onnnlnnml', '.nmmlmmlk', '..kkkkkk.']),
    ('mn_basalt', 0.0, 13, 47, ['.qqo.', 'onnml', '.lkk.']),
    ('mn_granite', -0.6, 40, 45, ['.rrq...', 'qqqqpo.', 'onnmmml', 'nnmmllk', '.kkkk..']),
    ('mn_stones', -0.4, 27, 47, ['.qqp.', 'onnml', '.kkk.']),
    ('mn_granite', -0.8, 60, 45, ['.rrr', 'qqqq', 'onnn', 'nmmm', '.lkk']),
    ('mn_stones', -0.2, 47, 52, ['.rqqp..', 'qponnm.', '.nmmllk']),
)


def stone(T, ramp, light, x, top, rows):
    """One wet boulder in the water: a dark shade of the water at its foot, then the stone."""
    foot = top + len(rows) - 1
    for i in range(1, len(rows[-2]) - 1):
        if 0 <= x + i + 1 < N and foot + 1 < N:
            T.step[foot + 1, x + i + 1] = max(0.6, T.step[foot + 1, x + i + 1] - 2.0)
    T.sprite(rows, x, foot, inks(ramp, light))


# ---- the people: 11.2 px to the metre: the parent 19 px (1.7 m), the child 13 px (1.15 m), the stones 4 to 11 px.
# Arms are as long in every pose, from the shoulder to the middle of the hand: 3.8 to 4.5 px on the child, 5.1 to 5.6 on the two grown-ups.

CHILD = {
    'stand': ['...kkkk...', '..kkkkkS..', '..kkkSeS..', '..kkSSSS..', '....SS....', '..cCCCC...', '.ScCCCCS..', '.s.cCCCS..', '.s.tTTTS..', '.sstTTTSS.', '...s.S....', '...s.S....', '...oo.OO..'],
    'bend': ['....kkkk...', '...kkkkkS..', '...kkkSeS..', '...kkSSSS..', '..cCCCS....', '.scCCCC..S.', 's.cCCCCSSS.', 's..tTTTTT..', '....tt.SS..', '....ss.S...', '....oo.OO..'],
    'leap': ['.....kkkk......', '....kkkkkS..S..', '....kkkSeS.SS..', '.S..kkSSSS.S...', '.SS...sS..CS...', '..sscCCCCCC....', '....cCCCCC.....', '....cCCCC......', '....tTTTTTT....', '...ttT..TTSS...', '..ss......SSS..', '.ss.........SO.', 'oo..........OO.'],
    'land': ['....kkkk......', '...kkkkkS..S..', '...kkkSeS.SS..', '...kkSSSS.S...', 'S...cCCCCC....', 'SssccCCCC.....', '....cCCCC.....', '....tTTTTT....', '.....tt.SS....', '.....ss.S.....', '.....oo.OO....'],
    'wobble': ['..kkkk......', '.kkkkkS.....', '.kkkSeS...S.', '.kkSSSS.SS..', '...sS.CCS...', '..cCCCCC....', 'S.cCCCC.....', '.ssCCCC.....', '....tTTT....', '....tTTTSS..', '....ss...SO.', '....ss......', '....oo......'],
    'sway': ['....kkkk...', '...kkkkkS..', 'SS.kkkSeS..', '.S.kkSSSS..', '.SS..sS....', '..scCCCC...', '...cCCCCS..', '...cCCC..S.', '...tTTT.SS.', '...tTTT....', '...s.S.....', '...s.S.....', '...oo.OO...'],
    'back': ['...kkkk...', '..Skkkkk..', '..SeSkkk..', '..SSSSkk..', '....SS....', '..CCCCc...', '.SCCCCcs..', '.S.CCCcs..', '.S.TTTts..', 'SS.TTTss..', '...S.s....', '...S.s....', '..OO.oo...'],
    'wave': ['....kkkk....', '...Skkkkk...', 'SS.SeSkkk...', '.S.SSSSkk...', '.S...SS.....', '..CCCCCc....', '....CCCcs...', '....CCCcs...', '....TTTts...', '....TTTss...', '....S.s.....', '....S.s.....', '...OO.oo....'],
}
CHILD_INK = dict(k=('mn_hair', 1.4), S=('mn_skin', 6.2), s=('mn_skin', 4.8), e=('mn_skin', 1.6), C=('mn_yellow_cloth', 7.0), c=('mn_yellow_cloth', 5.0), T=('mn_red_cloth', 5.0), t=('mn_red_cloth', 3.6), o=('mn_iron', 1.6), O=('mn_iron', 2.6))

# the child's part, pose by pose: (first pose, drawing, columns from the first stone, rows up, looking left)
HOP = ((0, 'leap', 6, 4, 0), (1, 'leap', 10, 3, 0), (2, 'land', 14, 0, 0), (4, 'wobble', 14, 0, 0), (6, 'sway', 14, 0, 0), (8, 'stand', 14, 0, 0), (10, 'wave', 15, 0, 0), (14, 'back', 15, 0, 0), (16, 'bend', 16, 0, 1),
       (18, 'leap', 8, 4, 1), (19, 'leap', 4, 3, 1), (20, 'land', 1, 0, 1), (22, 'back', 1, 0, 0), (25, 'stand', 0, 0, 0), (29, 'bend', 0, 0, 0), (31, 'leap', 3, 2, 0))

_LOW = ['.sstTTTT.....', '...tTTTT.....', '...tT.TT.....', '...ss.SS.....', '...ss.SS.....', '...s..S......', '...oo.OOO....']
_HEAD = ['...kkkk......', '..kkkkkk.....', '..kkkSSS.....', '.kkkSSeS.....', 'kkk.SSSS.....', 'kk..sSS......', '.k..sS.......']
PARENT = {
    'reach': _HEAD + ['..cCCCCC.....', '.ccCCCCCCC...', '.scCCCC.CCSS.', '.s.CCCC....SS', '.s.cCCC......'] + _LOW,
    'rest': _HEAD + ['..cCCCCC.....', '.ccCCCCCC....', '.scCCCC.CC...', '.s.CCCC..SS..', '.s.cCCCSSS...'] + _LOW,
    'wave': ['...kkkk......', '..kkkkkk.....', '..kkkSSS.....', '.kkkSSeS.SS..', 'kkk.SSSS.SS..', 'kk..sSS..S...', '.k..sS..CC...', '..cCCCCCCC...', '.ccCCCCCC....', '.scCCCC......', '.s.CCCC......', '.s.cCCC......'] + _LOW,
}
PARENT_INK = dict(k=('mn_hair', 0.8), S=('mn_skin', 5.2), s=('mn_skin', 3.8), e=('mn_skin', 1.0), C=('mn_white', 7.4), c=('mn_white', 4.0), T=('mn_canoe', 4.4), t=('mn_canoe', 3.0), o=('mn_iron', 1.4), O=('mn_iron', 2.2))
WAITS = ((0, 'reach'), (6, 'rest'), (11, 'wave'), (15, 'rest'), (17, 'reach'))

# the one who wades, the water at the shins: 15 of 19 rows show
WADER = {
    'look': ['......YYY....', '.....YYYYy...', '...YYYYYYYyy.', '.....SSSSg...', '.....eSSSg...', '.....SSSs....', '....CCCCCc...', '...CCCCCCcc..', '.S.S.CCCCcs..', '.SSS.CCCCcs..', '.....CCCCcs..', '.....TTTTss..', '.....TT.tt...', '.....SS.ss...', '.....SS.ss...'],
    'down': ['.............', '.....YYY.....', '....YYYYy....', '..YYYYYYYyy..', '....SSSSg....', '....eSSSg....', '....CCCCCc...', '...CCCCCCcc..', '...S.CCCCcs..', '...S.CCCCcs..', '...S.CCCCcs..', '..SS.TTTTss..', '.....TT.tt...', '.....SS.ss...', '.....SS.ss...'],
    'cheer': ['......YYY....', '.....YYYYy...', 'SS.YYYYYYYyy.', '.S...SSSSg...', '..S..eSSSg...', '..CC.SSSs....', '...CCCCCCc...', '....CCCCCcc..', '.....CCCCcs..', '.....CCCCcs..', '.....CCCCcs..', '.....TTTTss..', '.....TT.tt...', '.....SS.ss...', '.....SS.ss...'],
}
WADER_INK = dict(y=('mn_canvas', 5.4), Y=('mn_canvas', 8.0), g=('mn_grey_hair', 4.6), S=('mn_skin', 7.6), s=('mn_skin', 6.0), e=('mn_skin', 3.4), C=('mn_violet_cloth', 6.4), c=('mn_violet_cloth', 4.4), T=('mn_blue_cloth', 2.6), t=('mn_blue_cloth', 1.4))
WADES = ((0, 'look'), (3, 'cheer'), (9, 'look'), (14, 'down'), (24, 'look'))

# ---- dragonflies, near to us: a thin body on a slant, two pairs of pale wings all swept back above it, so that none makes a cross
FLY = {
    'hang': ['........e.', 'WWW....B..', '..WWWWBB..', '.wwwwBBW..', 'ww..b.wW..', '...b..w.W.', '..b...w.W.', '.b....w...'],
    'dart': ['........e.', '.......B..', '.WWWWWBB..', '..wwwBBW..', '....b.wW..', '...b..wW..', '..b....W..', '.b........'],
    'far hang': ['......e.', 'WW...B..', '..WWBB..', '.wwbBW..', '..b.wW..', '.b..w...'],
    'far dart': ['......e.', '.....B..', '.WWWBB..', '..wbBW..', '..b.W...', '.b..W...'],
}
SITS = ['...W.w....', '...W.w....', '.e.Ww.....', '..BB......', 'WWWBB.....', '.wwwbb....', '......b...', '.......bb.']
BLUE = dict(B=('mn_headwaters_fly', 4.4), b=('mn_headwaters_fly', 2.6), e=('mn_headwaters_fly', 0.8), W=('mn_white', 7.6), w=('mn_white', 4.4))

# the one that flies over the brook: (first pose, drawing, column, foot row)
FLIES = ((0, 'hang', 27, 62, 0), (8, 'dart', 31, 60, 0), (9, 'dart', 35, 59, 0), (10, 'hang', 37, 58, 0), (21, 'hang', 37, 58, 1), (23, 'dart', 33, 59, 1), (24, 'dart', 29, 61, 1), (25, 'hang', 27, 62, 1), (28, 'hang', 27, 62, 0))
# in the art, another over the lake
OVER = ((0, 'far hang', 39, 24, 0), (4, 'far dart', 35, 24, 1), (5, 'far dart', 31, 25, 1), (6, 'far hang', 29, 25, 1), (15, 'far hang', 29, 25, 0), (17, 'far dart', 32, 25, 0), (18, 'far dart', 36, 24, 0), (19, 'far hang', 39, 24, 0))


def now(table, p):
    return [v[1:] for v in table if v[0] <= p][-1]


REEDS = dict(far=((63, 37, 13, 0, 5.0), (61, 37, 10, -2, 4.4), (62, 38, 7, 1, 5.6), (59, 38, 8, -1, 5.0), (57, 38, 5, -1, 4.2), (0, 42, 12, -1, 4.6), (2, 43, 8, 1, 5.2)),
             near=((63, 62, 12, -1, 5.6), (61, 63, 9, -2, 4.8), (59, 63, 6, 1, 5.6), (0, 62, 8, 1, 5.4), (9, 63, 9, 3, 5.8)))
WOOD = ((1, 8, 1.2), (6, 6, 1.3), (4, 7, 0.9), (10, 5, 1.2), (14, 6, 1.0), (18, 7, 0.9), (21, 4, 1.4), (25, 5, 1.1), (30, 4, 1.4), (33, 5, 1.0), (37, 4, 1.4), (40, 6, 0.9), (43, 4, 1.4), (47, 5, 1.1), (50, 7, 0.9), (53, 5, 1.3), (56, 8, 0.9), (59, 6, 1.2), (62, 9, 1.0))
PLAN = {
    True: dict(dy=0, pads=((51, 20, 2.8, False), (59, 22, 3.0, False), (54, 24, 3.2, True)), water=15, sky=[(0, 1.0), (4, 2.0), (8, 4.0), (12, 7.0), (15, 8.0)], wood=WOOD, clouds=(),
               rows=[(15, 6.6), (18, 6.0), (22, 5.4), (28, 5.0), (34, 4.4), (43, 3.6)], brook=43,
               glints=((19, 22, 29, 7.6), (20, 37, 44, 7.6), (22, 14, 19, 7.0), (23, 29, 33, 7.2), (26, 44, 48, 7.0), (29, 17, 20, 6.4), (32, 40, 43, 6.4)),
               banks=(((-1, 52.6), (3, 54), (7, 57.4), (9, 61), (11, 65)), ((47, 66), (50, 61), (54, 57.6), (59, 54), (64, 52)))),
    False: dict(dy=6, pads=((42, 33, 2.8, False), (47, 35, 3.0, False), (60, 34, 3.0, True)), water=30, sky=[(0, 0.25), (4, 1.25), (16, 1.5), (22, 2.75), (25, 4.5), (29, 7.5)], wood=tuple((x, min(h, 5) if 9 < x < 55 else h, w) for x, h, w in WOOD),
                clouds=((55, 17, 3.0), (59, 15.6, 4.4), (64, 17, 4)),
                rows=[(30, 6.6), (33, 6.0), (37, 5.4), (41, 4.8), (45, 4.2), (49, 3.6)], brook=49,
                glints=((34, 22, 29, 7.6), (35, 37, 44, 7.6), (37, 14, 19, 7.0), (38, 29, 33, 7.0), (40, 44, 47, 6.6)),
                banks=(((-1, 57), (3, 58), (7, 61), (9, 65)), ((50, 66), (53, 62), (58, 59), (64, 57)))),
}
_STILL = {}


def still(art):
    """Everything that never moves: the lake, the shore, the brook's bed and the stones."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    dy = P['dy']
    T = Tones()
    sky(T, P['sky'])
    if P['clouds']:
        cloud(T, P['clouds'], 20)
    shore(T, P['wood'], P['water'])
    lake(T, P['rows'])
    mirrored(T, P['wood'], P['water'])
    dashes(T, P['glints'])
    brook(T, P['brook'])
    reeds(T, REEDS['far'], dy)
    for x, y, half, bloom in P['pads']:
        pad(T, x, y, half, bloom=bloom)
    for x, y, w, step in PEBBLES:
        for c in range(w):
            T.dot(x + c, y + dy, 'mn_headwaters_brook', step - 0.8)
            if 0 < c < w - 1 or w < 4:
                T.dot(x + c, y + dy - 1, 'mn_headwaters_brook', step + 0.8)
    for s in STONES:
        stone(T, s[0], s[1], s[2], s[3] + dy, s[4])
    for edge in P['banks']:
        grass(T, edge)
    reeds(T, REEDS['near'], dy)
    uncross(T)
    _STILL[art] = T
    return T


def scene(art, p=0, q=0):
    P, S = PLAN[art], still(art)
    dy = P['dy']
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    wet = (T.name == T.index('mn_headwaters_brook')) | (T.name == T.index('mn_lake'))
    current(T, p, dy, wet & (YY >= P['brook'] + 1))
    kind, dx, up, left = now(HOP, p)
    at = 21 + dx                                                       # the middle of the child's body
    for c in range(-4, 5):                                             # the shadow on the water and the stones
        y = 45 + dy + (abs(c) < 2)
        if wet[y, at + 1 + c]:
            T.step[y, at + 1 + c] = max(0.4, T.step[y, at + 1 + c] - 2.8)
    T.sprite(PARENT[now(WAITS, p)[0]], 4, 42 + dy, PARENT_INK)
    T.sprite(WADER[now(WADES, p)[0]], 46, 46 + dy, WADER_INK)
    for c, step in ((50, 7.4), (51, 7.4), (52, 8.2), (54, 7.4), (55, 7.4)):
        T.dot(c, 47 + dy, 'mn_lake', step)
    rows = CHILD[kind]
    T.sprite(rows, at - len(rows[0]) // 2, 42 + dy - up - (dx >= 14), CHILD_INK, flip=bool(left))
    for table in (FLIES, OVER) if art else (FLIES,):
        kind, x, y, flip = now(table, p)
        T.sprite(FLY[kind], x, y if art else 63 - (kind == 'dart'), BLUE, flip=bool(flip))
    T.sprite(SITS, 9, 59 if art else 63, BLUE)
    return T


def frame_at(p, art, q=0):
    im = np.zeros((N, N, 3))
    scene(art, p, q).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, (k + 1) // 3 % 16), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crossing')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('mn_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
