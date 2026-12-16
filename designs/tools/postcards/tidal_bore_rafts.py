"""tidal-bore-rafts: a rubber raft bounces over the incoming tidal bore on a red river, for the Nova Scotia series.

The picture. A bright June midday, the sun high on the right. One long low wave, the front of the tide coming up the river, runs right across a wide red-brown river: a smooth steep front with a band of sky along it,
curling over at the top into white water that spills down it in uneven tongues. Behind it the river is higher, with long low swells and streaks of foam; ahead of it, near us, it lies flat and shines with the sky. A fat yellow raft with four people in plain helmets and life jackets rides up over the foam, nose in the
air. Red mud banks rise to green marsh, and on the right bank a bald eagle sits on top of a spruce.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The raft hangs on the crest with its nose up (frame 0), tips over while water flies from its bow, slaps down behind the wave in a second
burst, bounces twice, slides back down the front of the wave to its foot and climbs again. The white water slides down the wave, its tongues reach and draw back, and spray leaps from the crest in three places. The eagle lowers its head when the raft comes near and lifts it again.

The face. The horizon lies lower and the raft is a little smaller; the spruce and the eagle stand in the right side column, and clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

How it is drawn. The raft is a small solid, a rounded ring of tube with a floor and two dark bands, turned to each pose (raft_points, turn, raft): each pixel takes the one tone it shows most of. The people are drawn by
hand (PEOPLE) and sit where the turned raft puts them; the near tube is laid over their legs. The wave is a red front laid first, then strands of white water over it (TONGUES, breaker); the swells behind it follow its line (SWELLS, water). The raft moves on the first two frames of a beat and the
water on the third, except close round the raft, where it waits for the raft's next step (film): no step changes much of the panel, and the raft's edge never flickers.

Ramps of its own: ns_bore_river (the wave's red front), ns_bore_glass (the river behind and ahead of it, brick through rose and lilac to sky blue), ns_bore_foam, ns_bore_raft. The other ramps and the helpers are the opener's
(lupin_road.py)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tidal-bore-rafts'
FRAMES, SPEED = 48, 200
META = {"title": "Tidal Bore", "category": "nature",
        "description": "A rubber raft bounces over the incoming tidal bore on a red-brown river in Nova Scotia, mud flying, while a bald eagle "
                       "watches from a spruce. #novascotia #rafting #pixelart"}
# the series' day pair, dark on pale: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft June day sky: sea blue (0-2), pale blue (3-4), silver lilac (5-6), pearl rose (7-8), cream (9-10)
    'ns_day': pk.make_ramp(['#6CA2E2', '#92C0F0', '#BAD8F6', '#DEE4F6', '#F8E4E8', '#FFF2DA']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # lupin purple: deep violet (0-2), violet (3-4), lupin purple (5-6), lavender (7-8), pale tip (9-10)
    'ns_lupin': pk.make_ramp(['#281450', '#482490', '#6E3CC4', '#986CE8', '#C8A8F8', '#F6E8FF']),
    # lupin pink: deep plum (0-2), magenta (3-4), lupin pink (5-6), rose (7-8), pale tip (9-10)
    'ns_pink': pk.make_ramp(['#4A1250', '#8C2472', '#D0448E', '#F47CB0', '#FFB4CE', '#FFEAEC']),
    # summer meadow: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    # spruce: ink violet (0-1), blue spruce (2-3), spruce (4-5), light green (6-7), sunlit tips (8-10)
    'ns_spruce': pk.make_ramp(['#121C4C', '#143C5C', '#1C605C', '#40885C', '#8CB86C', '#E8E29C']),
    # apple leaf, new and soft: teal (0-2), green (3-4), new leaf (5-6), light leaf (7-8), sunlit (9-10)
    'ns_apple': pk.make_ramp(['#1A4258', '#24785A', '#54AC50', '#98CE5C', '#D2EA88', '#FCFCCC']),
    # red mud, dry, and red rock: plum (0-2), brick (3-4), red earth (5-6), rose clay (7-8), sunlit (9-10)
    'ns_mud': pk.make_ramp(['#4A1C48', '#883A4C', '#BE5E4A', '#E48C62', '#FABC8C', '#FFEACC']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # blue paint: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # this river, where the wave stands up: wine (0-2), brick (3-4), red brown (5-6), rose clay (7-8), cream rose (9-10)
    'ns_bore_river': pk.make_ramp(['#4C1C40', '#863446', '#B8524C', '#DC8068', '#F6B89C', '#FFEAD6']),
    # the same river lying flat: brick (0-2), rose (3-4), lilac rose (5-6), sky blue (7-8), pale shine (9-10)
    'ns_bore_glass': pk.make_ramp(['#8A3848', '#B45A5C', '#CC8488', '#AC9CCC', '#7CAEEA', '#D8EAFA']),
    # its white water: brick (0-2), rose (3-4), pale rose (5-6), cream (7-8), white (9-10)
    'ns_bore_foam': pk.make_ramp(['#A04C58', '#CC7A78', '#EAAA9E', '#F8D6C8', '#FFF2E6', '#FFFEFA']),
    # the raft's rubber: plum (0-1), rust (2-3), orange (4-5), yellow (6-7), pale (8-10)
    'ns_bore_raft': pk.make_ramp(['#6A2440', '#B4482C', '#F08C1C', '#FFC02C', '#FFE470', '#FFF8CC']),
})
FINE = ('ns_day', 'ns_evening', 'ns_night')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='ns_day'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud_bars(T, bars, ramp='ns_fog'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, lit on top."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.2 * (YY <= row - tall + 1) * (tall > 1), 2))


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def grid(rows):
    return [r for r in rows.strip('\n').split('\n')]


# ---- the layout of each version

# horizon: the row where the river goes out of sight. crest: the wave's upper edge, (column, row); roller: how many rows its front drops to the flat water, (column, rows).
# left, right: where the water meets the mud on each bank, (column, row); turf: how many rows of mud lie above that on the right bank, (column, rows). tree: the spruce's leader
# (column, row of its tip, row of its foot, half width at the foot). size: the raft's scale. track: the raft's middle and its tilt, nose up, by pose: (pose, column, row, degrees).
PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 1.0), (12, 2.75), (16, 5.25), (19, 7.5)], horizon=20, clouds=[(3, 22, 5, 2, 7.0), (21, 38, 9, 2, 7.5)],
        crest=[(0, 43), (14, 42), (30, 39), (46, 35.6), (63, 33)], roller=[(0, 14), (30, 11), (63, 5)],
        rise=13.0, tree=(55, 11, 26, 7.0), size=1.03,
        track=[(0, 29, 36.4, 28), (2, 27.4, 34.8, 22), (4, 25, 33.4, 5), (6, 22, 34.2, -17), (8, 20, 36.6, -20), (11, 20, 35.4, 5), (13, 20, 34.6, 10), (16, 20.4, 35.8, -5),
               (19, 22.6, 35.4, 5), (21, 25.4, 36.8, 10), (23, 28.6, 39.5, 12), (25, 31.2, 41.6, 12.5), (27, 32.6, 42.2, 15), (29, 31.6, 40.2, 20.5), (30.5, 30.4, 38.3, 24.5), (32, 29, 36.4, 28)]),
    False: dict(
        sky=[(0, 0.0), (14, 0.75), (23, 2.0), (28, 4.5), (31, 7.0)], horizon=31,
        crest=[(0, 49), (14, 48), (30, 45.4), (46, 43), (63, 41.5)], roller=[(0, 11), (30, 9), (63, 4.5)],
        rise=10.5, tree=(59, 14, 36, 6.0), size=0.9,
        track=[(0, 28, 43.6, 27), (2, 26, 42, 21), (4, 24, 41, 4), (6, 21.6, 41.8, -16), (8, 20, 44, -19), (11, 19.6, 43.2, 6), (13, 19.8, 42.2, 11), (16, 20.4, 43.4, -5),
               (19, 22.6, 43, 4), (21, 25, 43.8, 9), (23, 28, 45.6, 11), (25, 30.8, 48, 11), (27, 32, 49, 12), (29, 31.4, 47.6, 18), (30.5, 30, 45.6, 23), (32, 28, 43.6, 27)]),
}


def at(points, p):
    """The raft at pose p: (column, row, tilt)."""
    q = [a[0] for a in points]
    return tuple(float(np.interp(p, q, [a[i] for a in points])) for i in (1, 2, 3))


# ---- the land

def banks(T, art):
    """The far reach of the river between two mud banks, and the marsh on top of them."""
    h = PLAN[art]['horizon']
    hill = np.round(h - 2.6 - 1.6 * np.sin(XX / 13.0 + 1.1) - 1.4 * vn(XX, 0 * XX, 5.0, 3))      # a far wooded hill in the haze; it runs off both edges
    T.put((YY >= hill) & (YY <= h), 'ns_fog', 1.5)
    for side, far, drop in ((1, 46, PLAN[art]['rise']), (-1, 25, 5.0)):                                         # the right bank, nearer and higher, then the left one in front of its far end
        x = XX if side < 0 else 63 - XX
        t = np.clip(1 - x / far, 0, 1)
        line = np.round(h + 1 + drop * t ** 1.25 + 0.7 * (vn(x, 0 * x, 5.0, 11 + side) - 0.5))      # where the mud meets the water
        mud = np.round((4.2 if side < 0 else 7.4) * t ** 0.8)
        grass = np.round((3.6 if side < 0 else 5.0) * t ** 0.6 + 1.1 * np.minimum(1, 4 * t) * vn(x, 0 * x, 8.0, 21 + side))
        here, top = x <= far, line - mud
        edge = top - grass
        edge = np.median(np.stack([np.roll(edge, q, 1) for q in (-2, -1, 0, 1, 2)]), 0)     # no lone tufts on the skyline
        on = here & (YY >= edge) & (YY < top)
        T.put(on, 'ns_meadow', whole(6.0 + 1.2 * (YY == edge) - 1.5 * (YY == top - 1) - 1.2 * (vn(XX + 2 * YY, YY * 2, 4.0, 5) > 0.62), 2))
        on = here & (YY >= top) & (YY < line)
        u = (YY - top) / np.maximum(1, mud)
        gully = vn(XX + 0.8 * side * (YY - top), 0 * XX, 3.2, 31 + side)
        T.put(on, 'ns_mud', whole(5.9 - 1.2 * u + 1.4 * (gully > 0.6) - 1.4 * (gully < 0.3), 2))
        T.put(here & (YY == line) & (t > 0.1), 'ns_bore_river', 2)


def spruce(T, x, tip, foot, half, seed=1):
    """A tall spruce: boughs droop from the stem, left and right at unlike heights, each lit along its upper edge toward the sun and ragged beneath."""
    for y in range(foot, tip - 1, -1):
        t = (y - tip) / (foot - tip)
        for side in (-1, 1):
            j = y - tip + (1 if side > 0 else 3)
            k, n = j % 4, j // 4                           # k: 0 at the top of a bough, 3 at its ragged hem
            reach = half * (0.04 + 1.0 * t ** 0.9) * (0.55, 0.8, 1.0, 0.72)[k] * (0.80 + 0.40 * _hash(float(n), float(side), seed))
            for q in range(0, int(round(reach)) + 1):
                out = q / max(1.0, reach)
                tone = 3.4 + 1.3 * side * out + (1.9 if k == 0 and side > 0 else 0.9 if k <= 1 and out > 0.5 else -1.2 if k == 3 else 0)
                T.dot(x + side * q, y, 'ns_spruce', whole(np.clip(tone, 0.8, 7), 1))


# ---- the river

# the long low swells that follow the wave, far to near: (how far from the far bank to the wave, where along the river each is highest, half its length, its strength)
SWELLS = [(0.20, 40, 34, 0.7), (0.38, 12, 34, 0.9), (0.57, 44, 32, 1.0), (0.78, 10, 36, 1.0)]
# broken streaks of foam left behind the wave: (first column, length, how far from the far bank to the wave)
STREAKS = [(1, 6, 0.80), (9, 3, 0.74), (16, 3, 0.83), (3, 4, 0.60), (43, 5, 0.80), (50, 3, 0.70), (54, 5, 0.82), (38, 3, 0.64), (33, 4, 0.83), (24, 4, 0.72)]


def water(T, art, p):
    """The river on both sides of the wave, all on one ramp: behind it long low swells with a sky-blue back and a red hollow, paler and bluer toward the far bank; ahead of it flat water that shines with the sky."""
    P = PLAN[art]
    h = P['horizon']
    crest = curve(P['crest'], XX)
    free = T.name == -1
    behind = free & (YY >= h) & (YY < crest + 2)
    t = (YY - h) / (crest - h)                            # 0 at the far bank, 1 at the wave
    sway = 2 * math.pi * p / BEATS
    s = 2.3 + 4.6 * np.clip(1 - t / 0.5, 0, 1) + 1.0 * (vn(XX * 0.35, YY * 1.4, 3.0, 41) - 0.5)
    for i, (place, x, half, strong) in enumerate(SWELLS):
        row = h + (crest - h) * place + 0.7 * np.sin(XX / 7.0 + 2.1 * i - sway) + 0.5 * vn(XX, 0 * XX, 4.0, 43 + i)
        size = np.clip(1.25 - np.abs((XX - x) / half) ** 2, 0, 1) * strong
        d = (YY - row) / (0.55 + 0.75 * place)            # rows below its top, smaller far off
        s = s + size * np.interp(d, [-3.2, -1.6, -0.6, 0.4, 1.3, 2.6, 4.2], [0, 1.4, 3.8, 4.8, -0.6, -1.6, 0])
    T.put(behind, 'ns_bore_glass', whole(np.clip(s, 1, 8), 1))
    for x, long, place in STREAKS:
        for q in range(long):
            c = x + q + int(round(1.4 * math.sin(sway + 5 * place)))
            if 0 <= c < N:
                y = int(round(h + (crest[0, c] - h) * place))
                if free[y, c]:
                    T.dot(c, y, 'ns_bore_foam', 8 if 0 < q < long - 1 else 6)
    ahead = free & (YY >= crest + 2)
    d = YY - crest - curve(P['roller'], XX)               # rows below the foot of the wave
    long = vn(XX / 11.0 + 3 * _hash(0 * YY, YY, 3.0), YY * 5.0, 1.0, 51)      # level streaks, each row its own
    s = (4.3 if art else 5.3) + 4.6 * (long - 0.34) + 1.2 * np.sin(YY / 2.6 + 0.5)
    s = np.minimum(s, np.interp(d + 1.5 * vn(XX, 0 * XX, 5.0, 52), [0, 1.5, 4, 7], [2.6, 3.4, 5.4, 8.4]))
    T.put(ahead, 'ns_bore_glass', whole(np.clip(s, 1, 8.4), 1))


# white water spilling down the front: (column at the crest, half width, how far down it reaches, its place in the loop). Only the first reaches the foot: between two that do, the front is an arch or an eye.
TONGUES = [(-1, 6.0, 1.0, 0.0), (9, 3.0, 0.62, 0.35), (17, 3.6, 0.46, 0.7), (26, 5.4, 0.84, 0.15), (37, 3.4, 0.56, 0.5), (46, 6.5, 0.74, 0.85), (59, 5.0, 0.60, 0.25)]
LEAN = 0.45                                           # columns that falling water moves to the right for each row
# where spray leaps from the crest: (column, rows high, place in the loop), and its water: (sideways, share of that height, joined to the crest or a loose drop)
LEAPS = [(8, 6.0, 0.10), (41, 4.4, 0.55), (56, 3.0, 0.30)]
FLING = [(-1, 0.5, True), (0, 0.75, True), (1, 0.45, True), (-3, 0.7, False), (1, 1.0, False), (4, 0.8, False)]


def breaker(T, art, p):
    """The wave: a smooth steep front, dark red under its lip, red brown where the light comes through, a band of sky along its middle; on its crest a ragged cap of white water that spills down it in uneven tongues of
    separate strands. Their water slides down a pixel a step. Where the front meets the flat river, a thin broken white line, heaped up where a tongue lands."""
    P = PLAN[art]
    crest, deep = curve(P['crest'], XX), curve(P['roller'], XX)
    top = np.round(crest)
    d = YY - top                                          # rows below the crest
    q = d / deep                                          # 0 at the crest, 1 at the foot
    k = deep / 11.0
    front = (d >= 0) & (q < 1)
    wave = q + 0.10 * (vn(XX, 0 * XX, 6.0, 71) - 0.5)
    T.put(front, 'ns_bore_river', whole(np.interp(wave, [0, 0.25, 0.42, 0.6, 0.8, 1.0], [1.6, 2.2, 4.0, 5.6, 4.6, 3.0]), 1))
    T.put(front & (wave > 0.50) & (wave < 0.50 + 0.17), 'ns_bore_glass', whole(5.6 + 1.4 * (vn(XX, 0 * XX, 7.0, 72) > 0.55), 1))
    strand = np.floor(XX - LEAN * d + 0.5)                # which strand of falling water a pixel belongs to
    one = _hash(strand, 1.0, 5.0)
    two = _hash(np.floor(strand / 2), 2.0, 5.0)
    fall = (d - p / 2 + 16 * one) % 16                    # 16 steps a loop, a pattern 16 rows long
    cap = np.maximum(1.6, k * (1.8 + 2.0 * vn(XX, 0 * XX, 3.4, 75)) + 1.2 * (two - 0.5))
    reach = cap.copy()
    for x, half, down, when in TONGUES:
        swing = 1 if down == 1 else 0.82 + 0.20 * math.sin(2 * math.pi * (p / BEATS - when))
        side = np.abs(strand - x) / (half * (0.5 + 0.5 * k))
        reach = np.maximum(reach, np.where(side < 1, deep * down * swing * (1.1 - 0.75 * side ** 1.5 - 0.35 * two), 0))
    white = (d >= 0) & (d < reach) & (q < 1)
    gap = (d > cap) & (one < 0.26)                        # red water shows between the strands
    tone = 9.4 - 0.9 * q - 2.4 * (vn(strand, d * 1.3, 2.6, 82) < 0.36) * (d > 0.5) - 1.2 * (d > cap - 1.2) - 2.8 * (fall > 11) * (d > 1.5)
    T.put(white & ~gap, 'ns_bore_foam', whole(tone, 1))
    tip = 1.4 + 1.2 * k
    toss = 0.8 + 0.5 * np.sin(2 * math.pi * p / BEATS - XX / 5.0)                                    # ragged tips above the crest, tossing one after another
    up = np.round(tip * vn(XX, 0 * XX, 2.3, 76) * toss)
    T.put((d < 0) & (d >= -up), 'ns_bore_foam', 9)
    for x, tall, when in LEAPS:
        u = (p / BEATS - when) % 1.0
        rise = math.sin(math.pi * u / 0.55) if u < 0.55 else 0
        for side, share, joined in FLING:
            c, high = x + side, int(round(tall * share * rise))
            if high >= 1 and 0 <= c < N:
                for j in range(1, high + 1):
                    if joined or (j == high and high > 1):
                        T.dot(c, top[0, c] - j, 'ns_bore_foam', 9 if j > 1 else 8)
    foot = np.round(crest + deep)                         # the white line where the wave runs out
    broken = vn(XX + 40, 0 * XX, 2.6, 79)
    edge = YY - foot - np.round(0.7 * np.sin(XX / 5.0 + 1.0))
    T.put((edge == 0) & (broken > 0.42) & (XX < 57), 'ns_bore_foam', whole(9 - 2 * (broken < 0.52), 1))


# ---- the raft

def turn(v, pitch, yaw=20.0, lift=27.0):
    """From the raft's own axes (toward its bow, up, toward us) to the panel: (across, down, nearness). The bow points left and a little away from us."""
    a, b, e = (math.radians(q) for q in (pitch, yaw, lift))
    x, y, z = v
    x, y = x * math.cos(a) - y * math.sin(a), y * math.cos(a) + x * math.sin(a)
    x, z = x * math.cos(b) + z * math.sin(b), z * math.cos(b) - x * math.sin(b)
    return -x, -(y * math.cos(e)) + z * math.sin(e), z * math.cos(e) + y * math.sin(e)


HULL = dict(half=11.0, beam=5.0, tube=2.05, rise=1.7)
_RAFT = {}


def raft_points(size):
    """The raft as points with normals and a part: 0 its round tube, 1 the floor, 2 a thwart."""
    if size not in _RAFT:
        L, B, r = (HULL[k] * size for k in ('half', 'beam', 'tube'))
        u = np.linspace(0, 2 * np.pi, 900, endpoint=False)
        q = 3.4                                           # a rounded oblong: blunt ends
        cx = L * np.sign(np.cos(u)) * np.abs(np.cos(u)) ** (2 / q)
        cz = B * np.sign(np.sin(u)) * np.abs(np.sin(u)) ** (2 / q)
        run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(cx, append=cx[0]), np.diff(cz, append=cz[0])))])
        even = np.linspace(0, run[-1], 600, endpoint=False)
        cx, cz = np.interp(even, run, np.append(cx, cx[0])), np.interp(even, run, np.append(cz, cz[0]))
        lift = (lambda x: HULL['rise'] * size * np.clip(x / L, 0, 1) ** 2.6 + 0.8 * size * np.clip(-x / L, 0, 1) ** 4)
        tx, tz = np.roll(cx, -1) - np.roll(cx, 1), np.roll(cz, -1) - np.roll(cz, 1)
        n = np.hypot(tx, tz)
        nx, nz = tz / n, -tx / n
        flip = np.where(nx * cx + nz * cz < 0, -1, 1)
        nx, nz = nx * flip, nz * flip
        out = []
        for w in np.linspace(0, 2 * np.pi, 72, endpoint=False):
            c, s = math.cos(w), math.sin(w)
            out.append(np.stack([cx + r * c * nx, lift(cx) + r * s, cz + r * c * nz, c * nx, 0 * cx + s, c * nz, np.where((np.abs(np.abs(cx / L) - 0.56) < 0.07) & (np.abs(cz) > 0.9 * B), 2, 0)], 1))
        gx, gz = np.meshgrid(np.linspace(-1, 1, 110), np.linspace(-1, 1, 60))
        m = np.abs(gx) ** q + np.abs(gz) ** q < 1
        gx, gz = gx[m] * L * 0.95, gz[m] * B * 0.95
        out.append(np.stack([gx, lift(gx) - 0.7 * r, gz, 0 * gx, 0 * gx + 1, 0 * gx, 0 * gx + 1], 1))
        _RAFT[size] = np.concatenate(out)
    return _RAFT[size]


def raft(T, x, y, pitch, size, near=False):
    """The raft itself, each pixel whole to the part and the tone it shows most of. near: only the tube on our side, which hides the people's legs."""
    q = raft_points(size)
    sx, sy, sz = turn((q[:, 0], q[:, 1], q[:, 2]), pitch)
    nx, ny, nz = turn((q[:, 3], q[:, 4], q[:, 5]), pitch)
    light = 0.46 * nx - 0.84 * ny + 0.28 * nz             # the sun high on the right
    tone = np.where(q[:, 6] == 1, 0, np.where(q[:, 6] == 2, np.where(light > 0.3, 6, 5), np.where(light > 0.86, 4, np.where(light > 0.30, 3, np.where(light > -0.30, 2, 1)))))
    S = 4
    px, py = np.floor((sx + x + 0.5) * S).astype(int), np.floor((sy + y + 0.5) * S).astype(int)
    ok = (px >= 0) & (px < N * S) & (py >= 0) & (py < N * S)
    order = np.argsort(sz[ok], kind='stable')
    big, side = np.full((N * S, N * S), -1), np.full((N * S, N * S), -99.0)
    big[py[ok][order], px[ok][order]] = tone[ok][order]
    side[py[ok][order], px[ok][order]] = (q[:, 2] * (q[:, 6] != 1))[ok][order]
    cells = big.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    votes = np.stack([(cells == t).sum(-1) for t in range(7)], -1)
    on = votes.sum(-1) >= S * S / 2
    if near:
        ours = side.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        on &= (ours > 0.55 * HULL['beam'] * size).sum(-1) >= S * S / 2
    best = votes.argmax(-1)
    for t, (name, step) in enumerate([('ns_roof', 2.4), ('ns_bore_raft', 2.6), ('ns_bore_raft', 5.2), ('ns_bore_raft', 6.8), ('ns_bore_raft', 8.4), ('ns_roof', 3.0), ('ns_roof', 5.4)]):
        T.put(on & (best == t), name, step)
    return on


# the people, by hand, facing left: h helmet, H its sunny side, s skin, d skin in shade, j life jacket, J its sunny side
PEOPLE = {'up': ['s.......', '.J......', '.J.hhH..', '.JhhHH.s', '..JssdJ.', '...ssd..', '...jjJ..', '...jjJ..', '...jjJ..'],
          'one': ['.......s', '......J.', '...hhHJ.', '..hhHHJ.', '...ssd..', '...ssJ..', '..jjjJ..', '..sjjJ..', '...jjJ..'],
          'fore': ['........', 's..hhH..', '.JhhHH..', '..jssd..', '...ssd..', '...jjJ..', '...jjJs.', '...jjJ..'],
          'hold': ['........', '...hhH..', '..hhHH..', '...ssd..', '...ssd..', '..jjjJ..', '.sjjjJ..', '...jjJ..']}
# each one's place in the raft (toward the bow, toward us), helmet, jacket and skin: unlike neighbours
CREW = [(7.6, -1.8, 'ns_white', 'ns_lupin', 8.0), (-2.6, -1.8, 'ns_blue', 'ns_pink', 7.0), (2.6, 2.2, 'ns_apple', 'ns_white', 4.2), (-7.8, 2.2, 'ns_white', 'ns_meadow', 2.8)]
# what each one does: (from pose, drawing)
DOES = [[(0, 'up'), (7, 'hold'), (20, 'one'), (30, 'up')], [(0, 'up'), (9, 'one'), (13, 'hold'), (27, 'up')], [(0, 'hold'), (6, 'fore'), (14, 'hold'), (24, 'fore'), (29, 'hold')],
        [(0, 'one'), (8, 'hold'), (20, 'fore'), (28, 'one')]]


def crew(T, x, y, pitch, size, p):
    """The people, each sitting in the raft and leaning with its tilt, the far side first."""
    for (along, side, hat, coat, skin), does in zip(CREW, DOES):
        sx, sy, _ = turn((along * size, 0.9 * HULL['tube'] * size + HULL['rise'] * size * max(0, along / HULL['half']) ** 2.6, side * size), pitch)
        fx, fy = int(math.floor(x + sx + 0.5)), int(math.floor(y + sy + 0.5))
        rows = PEOPLE[[d for a, d in does if a <= p][-1]]
        pale = hat in ('ns_white', 'ns_apple', 'ns_pink')
        ink = dict(h=(hat, 7.0 if pale else 5.6), H=(hat, 9.2 if pale else 7.4), s=('ns_skin', skin), d=('ns_skin', skin - 1.6), j=(coat, 4.4 if coat != 'ns_white' else 6.0), J=(coat, 6.4 if coat != 'ns_white' else 8.6))
        for j, row in enumerate(rows):
            up = len(rows) - 1 - j
            lean = int(math.floor(up * math.sin(math.radians(pitch)) * 0.3 + 0.5))
            for i, ch in enumerate(row):
                if ch in ink:
                    T.dot(fx - 4 + i + lean, fy - up, *ink[ch])


# ---- the spray

# bursts of water: (pose it leaves the bow, strength), and each drop in them: (sideways speed, speed up, poses late, size, ramp, step)
BURSTS = {True: [(-2, 0.98), (7, 0.88), (30, 0.98)], False: [(-2, 0.85), (7, 0.85), (30, 0.85)]}
DROPS = [(-1.5, 3.4, 0, 2, 'ns_bore_foam', 9), (-0.8, 4.2, 0, 2, 'ns_bore_foam', 9), (-2.3, 2.8, 0, 2, 'ns_bore_foam', 9), (-2.9, 3.6, 0, 1, 'ns_bore_foam', 9), (-1.9, 4.1, 1, 2, 'ns_bore_foam', 8),
         (-3.3, 2.4, 1, 2, 'ns_bore_river', 8), (-1.1, 3.4, 1, 2, 'ns_bore_river', 8), (-2.5, 3.7, 2, 1, 'ns_bore_river', 8), (-0.4, 3.5, 1, 1, 'ns_bore_foam', 8), (-1.8, 2.2, 1, 2, 'ns_bore_foam', 8)]
FALL = 0.62                                           # how much slower up, each pose


def spray(T, art, p, busy):
    """The water the bow throws up: a low fan of foam at its root, and drops that fly off on their own curves, never over the clock's ground nor across the people (busy)."""
    P = PLAN[art]
    for start, force in BURSTS[art]:
        x, y, tilt = at(P['track'], start % BEATS + 1)
        x, y = x - 10.5 * P['size'], y + 3.5
        for i, (across, up, late, size, name, step) in enumerate(DROPS):
            t = p - start - late
            if t < 0:
                continue
            px, py = x + across * force * t, y - up * force * t + FALL * force * t * t / 2
            if py > y + 2 or (not art and py < 30):
                continue
            px, py = int(math.floor(px + 0.5)), int(math.floor(py + 0.5))
            big = size if t < 5 else 1
            if 0 <= px < N - 1 and 0 <= py < N - 1 and not busy[py:py + big, px:px + big].any():
                for j in range(big):
                    for q in range(big):
                        T.dot(px + q, py + j, name, step - 1.5 * j)
        t = p - start
        if 0 <= t <= 7:                                   # the fan at its root: up in three poses, down in five
            tall = force * 7.4 * (ease((t + 1) / 3) if t < 3 else 1 - ease((t - 2) / 6))
            for q, share in ((-5, 0.35), (-4, 0.75), (-3, 0.55), (-2, 1.0), (-1, 0.75), (0, 0.5), (1, 0.6), (2, 0.35)):
                top = int(round(tall * share))
                for j in range(top):
                    T.dot(x + q + 1 - 0.35 * j, y + 1 - j, 'ns_bore_foam', 9 if j >= top - 2 else 7.5 if j > 1 else 6)


def collar(T, hull, x, tilt):
    """Where the raft sits in the water: foam piled against the low end of its tube, a dark line of shade beneath the rest."""
    for c in range(N):
        rows = np.nonzero(hull[:, c])[0]
        if not len(rows):
            continue
        low, u = rows.max(), (c - x) / 12.0               # u: -1 at the bow, 1 at the stern
        if u > -0.1 or tilt < 9:
            deep = 1 + (_hash(float(c - int(x)), 1.0, 3.0) > 0.55) + (u > 0.55 and tilt > 9)
            for j in range(int(deep)):
                T.dot(c, low + 1 - j, 'ns_bore_foam', 8 if j == deep - 1 else 5)
        else:
            T.dot(c, low + 1, 'ns_bore_river', 1.5)


EAGLE = {'left': grid('''
..ww....
.wkww...
ywwwb...
y..bbb..
..bbbbb.
..cbbbd.
..cbbbd.
...bbdd.
....yww.
.....ww.'''),
         'down': grid('''
........
..www...
.wkwwb..
ywwbbb..
y.bbbbb.
..cbbbd.
..cbbbd.
...bbdd.
....yww.
.....ww.''')}
EAGLE_INKS = dict(w=('ns_white', 8.8), k=('ns_roof', 0.6), y=('ns_ochre', 6.6), b=('ns_wharf', 2.6), c=('ns_wharf', 3.8), d=('ns_wharf', 1.4))


def eagle(T, x, foot, p):
    T.sprite(EAGLE['left' if p < 18 or p > 29 else 'down'], x, foot, EAGLE_INKS)


_STILL = {}


def still(art):
    if art not in _STILL:
        A = Tones()
        sky(A, PLAN[art]['sky'])
        cloud_bars(A, PLAN[art].get('clouds', []))
        land = Tones()
        banks(land, art)
        _STILL[art] = A, land
    return _STILL[art]


BOAT = {}                                             # where the raft, its people and its spray are, by (pose, version)


def frame_at(p, art, w=None):
    """One picture: the raft, its people, the spray and the eagle at pose p, the wave and the water at pose w."""
    w = p // 2 * 2 if w is None else w
    P = PLAN[art]
    A, land = still(art)
    T = Tones()
    over(T, land)
    water(T, art, w // 4 * 4)
    B = Tones()
    over(B, A)
    over(B, T)
    T = B
    breaker(T, art, w)
    x, tip, foot, half = P['tree']
    spruce(T, x, tip, foot, half)
    for q, up in zip(range(-7, 8), (1, 2, 1, 1, 2, 3, 1, 2, 1, 1, 3, 2, 1, 2, 1)):           # marsh grass round its foot
        for j in range(up):
            T.dot(x + q, foot + 1 - j, 'ns_meadow', 6.5 if j == up - 1 else 4)
    eagle(T, x - 4, tip + 1, p)
    rx, ry, pitch = at(P['track'], p)
    bare = T.step.copy(), T.name.copy()
    hull = raft(T, rx, ry, pitch, P['size'])
    before = T.step.copy(), T.name.copy()
    crew(T, rx, ry, pitch, P['size'], p)
    busy = (T.step != before[0]) | (T.name != before[1])
    raft(T, rx, ry, pitch, P['size'], near=True)
    collar(T, hull, rx, pitch)
    spray(T, art, p, busy)
    BOAT[p, art] = np.pad((T.step != bare[0]) | (T.name != bare[1]), 4)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    """The 48 frames. On the first two frames of each beat the raft moves; on the third it rests and the wave and the water move, so that no step changes much of the panel.
    Close round the raft the water waits for the raft's next step, so that its edge never flickers."""
    if art not in _CACHE:
        out = []
        for k in range(FRAMES):
            p = beat(k)
            im = np.clip(frame_at(p, art, (k + 1) // 3 * 2 % BEATS), 0, 255).round()
            if k % 3 == 2:
                on = BOAT[p, art]
                near = np.any([np.roll(on, (a, b), (0, 1)) for a in range(-3, 4) for b in range(-3, 4)], axis=0)[4:-4, 4:-4]
                im[near] = out[-1][near]
            out.append(im)
        _CACHE[art] = np.stack(out)
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bore')


if __name__ == '__main__':
    skies = {'June midday': [(y, pk.shade('ns_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
