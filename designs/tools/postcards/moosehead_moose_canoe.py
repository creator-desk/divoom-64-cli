"""moosehead-moose-canoe: a bull moose feeding among lily pads on Moosehead Lake, for the Maine series on a 64x64 LED panel.

The picture. Early morning, the sun just up on the right. A bull in summer velvet, dark chocolate with paler legs, a heavy hump, a drooping muzzle and a small bell, stands knee-deep near us on the right, facing left, weed
and water running from his mouth. Lily pads lie flat round him, with yellow pond lilies and one white water lily, dark water between. Well away on the left two people in life jackets have paused a cedar canoe. Behind them
one dark round-shouldered mountain runs down a long wooded slope on the left and drops in a cliff on the right (Mount Kineo's outline, from photographs, for its shape only), thin silver mist at its foot. The sky, salt blue
over rose and butter, lies turned over in the lake in broad broken bands.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The bull chews, the weed grows shorter and he flicks an ear; in the canoe the bow paddler dips once; his head goes down into the water and rings
spread; it comes up with a streaming mouthful. The mist slides two or three pixels and comes back.

The face. The lake begins seven rows lower under a lower mountain, so that the clock and date stand on plain sky. Nothing at x 10-54 above row 28 changes.

Ramps and the helpers Tones, sky, poly, curve, vn and beat come from the series' opener (lobster_boat_dawn.py); me_moosehead_water (a sunrise in still water), me_moosehead_hill (woods and cliff in clear haze) and
me_moosehead_coat (a moose) are this design's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'moosehead-moose-canoe'
FRAMES, SPEED = 48, 200
META = {"title": "Moosehead Lake", "category": "nature",
        "description": "A bull moose in summer velvet feeds knee-deep among lily pads while two paddlers pause their canoe well away, mist at the foot of a dark round mountain, on Moosehead Lake in Maine. "
                       "#maine #moose #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')         # the series' dark pair for pale skies: a clock in deep sea blue and a date in lobster red
SAFE = 1.3                            # the lowest step of me_sunrise behind it

# the series' ramps, as the opener (lobster_boat_dawn.py) sets them, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise sky: salt blue (0-2), pale blue (3-4), rose (5-6), peach (7-8), butter yellow (9-10)
    'me_sunrise': pk.make_ramp(['#3F7CC6', '#74AAE2', '#B0CDEC', '#F4C6D0', '#FFCBA2', '#FFE99C']),
    # silver fog: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'me_fog': pk.make_ramp(['#6C8CC0', '#94AED4', '#B8CAE4', '#D6E0EE', '#F0EEF2', '#FFFAEE']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # lily pads: deep water green (0-2), pad green (3-5), light green (6-7), shine (8-10)
    'me_lily': pk.make_ramp(['#0C2E48', '#145A5C', '#268A62', '#5EB674', '#A8DC98', '#ECF8CC']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # this lake: the morning sky turned over in it. Deep blue (0-2), lake blue (3-4), salt blue (5-6), rose (7-8), butter (9-10)
    'me_moosehead_water': pk.make_ramp(['#0A2440', '#17466E', '#3D78AC', '#8FB2DC', '#F0C2CC', '#FFE3A2']),
    # the mountain in clear morning haze: dark blue woods (0-2), blue-green (3-4), violet rock (5), rose cliff in the sun (6-8), peach (9-10)
    'me_moosehead_hill': pk.make_ramp(['#112C4A', '#1D4660', '#356678', '#7C7C98', '#C8969C', '#FFD2AE']),
    # a moose's dark chocolate coat, its velvet and pale legs: near black (0-1), chocolate (2-3), brown (4-5), tan (6-7), buff in the sun (8-10)
    'me_moosehead_coat': pk.make_ramp(['#170F1A', '#3B231E', '#62402E', '#94683F', '#CFA068', '#FFE0A6']),
})
FINE = ('me_sunrise',)          # the sky is laid in quarter steps, everything else in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the mountain, its shore and the mist

# the skyline as (column, share of its height): a long wooded slope from the left, a broad round shoulder, and a cliff that drops to the water on the right
SKYLINE = [(-2, 0.36), (3, 0.43), (8, 0.56), (13, 0.75), (18, 0.91), (23, 0.99), (27, 1.0), (30, 0.95), (32, 0.86), (33, 0.74), (34, 0.56), (35, 0.38), (37, 0.22), (40, 0.10), (44, 0.0)]
# wooded folds that fall from the crest, each (column, share) from its top down: lit on the sunny side, dark on the other
FOLDS = [[(11, 0.56), (13, 0.34), (17, 0.08)], [(17, 0.80), (19, 0.52), (24, 0.12)], [(23, 0.80), (24, 0.56), (28, 0.22)]]
# the cliff's bare faces: corners as (column, share), then the step of me_moosehead_hill
FACES = [([(27, 0.90), (30, 0.88), (30, 0.50), (28, 0.42), (26, 0.60)], 4.6), ([(30, 0.90), (32.5, 0.80), (33, 0.52), (31, 0.34), (30, 0.48)], 7.0), ([(32.5, 0.82), (34.6, 0.54), (35.6, 0.32), (33.6, 0.26), (33, 0.50)], 8.6)]
CRACKS = [(29, 0.80, 3)]


def height(P):
    """The mountain's height above the waterline in rows, at every column."""
    return curve(SKYLINE, np.arange(N)) * P['tall']


def mountain(T, P):
    """One dark round-shouldered mountain: blue-green woods in soft patches, three folds, and a broken rose cliff at its sunny end over a skirt of trees."""
    top, tall, h = P['top'], P['tall'], np.round(height(P))
    up = (top - YY) / tall
    on = (YY < top) & (YY >= top - h[None, :])
    s = 1.9 + 1.5 * (vn(XX + YY * 0.6, YY * 1.7, 4.6, 5) - 0.5) + 0.9 * (1 - up)
    for fold in FOLDS:
        rows = [q for _, q in fold]
        line_ = np.interp(up, rows[::-1], [c for c, _ in fold][::-1], left=-99, right=-99)
        d = XX - line_
        s = s + np.where((d >= 0) & (d < 3), 1.0, np.where((d < 0) & (d > -3), -0.7, 0))
    T.put(on, 'me_moosehead_hill', whole(s, 1))
    T.put(on & (YY == top - h[None, :]) & (XX > 16) & (XX < 31), 'me_moosehead_hill', 4.2)
    for pts, step in FACES:
        T.put(on & poly([(x, top - q * tall - 0.5) for x, q in pts], 0.5 * (_hash(0 * XX, YY, 9) - 0.5)), 'me_moosehead_hill', step)
    for x, q, long in CRACKS:
        for j in range(max(2, round(long * tall / 16))):
            T.dot(x + j // 2, top - q * tall + j, 'me_moosehead_hill', 2.4)


SHORE = [0, 0, 1, 1, 2, 2, 2, 3, 3, 2, 3, 3, 4, 4, 3, 3, 4, 4, 5, 5, 4, 4, 5, 6, 6]        # the far wooded shore from column 39: its height in rows, rounded and uneven


def shore(T, P):
    """A low spruce shore beyond the lake on the sunny side, its crowns run together, one step lighter along the top."""
    for i, tall in enumerate(SHORE):
        for j in range(tall):
            T.dot(39 + i, P['top'] - 1 - j, 'me_moosehead_hill', 3.8 if j == tall - 1 else 2.8)


MIST = [(6, 0.2, 13, 1.3, 1.0), (27, 0.9, 13, 1.3, 1.0), (43, 0.0, 10, 1.0, 0.95), (58, 0.7, 8, 0.8, 0.8), (30, -3.8, 11, 1.2, 0.85), (3, -3.2, 12, 1.3, 0.85), (17, -1.9, 8, 0.8, 0.7)]   # (column, row from the waterline, half length, half depth, strength)


def mist(P, p):
    """Thin silver bands at the mountain's foot: how much of each pixel they cover, in four strengths. They slide two or three pixels once a loop and come back."""
    cover = np.zeros((N, N))
    for i, (x, y, a, b, strong) in enumerate(MIST):
        go = 2.6 * math.sin(2 * math.pi * p / BEATS) * (1 if i % 2 else -1)
        d = np.sqrt(((XX - x - go) / a) ** 2 + ((YY - P['top'] - y * P['tall'] / 16) / b) ** 2)
        cover = np.maximum(cover, strong * np.clip(1.45 - d + 1.1 * (vn((XX - go) / 8.0, YY / 1.7, 1.0, 20 + i) - 0.5), 0, 1))
    return np.round(np.clip(cover, 0, 1) * 4) / 4 * 0.94


# ---- the lake

def lake(T, P, p):
    """Still water: the morning sky turned over, butter and rose far off, salt blue and then deep blue toward us, in broad broken level bands; the mountain stands in it as a ragged blue patch."""
    top = P['top']
    q = YY - top
    wander = 2.8 * (vn(XX / 11.0, YY / 1.6, 1.0, 3) - 0.5) + 1.2 * (vn(XX / 4.0, YY, 1.0, 4) - 0.5)
    s = np.interp(q + wander, *zip(*P['water']))
    s = s + 1.0 * np.exp(-((XX - P['sun'][0]) / 13) ** 2) * np.exp(-(q / 15) ** 2)
    T.put(q >= 0, 'me_moosehead_water', whole(s, 2))
    h = height(P)[None, :] * 0.42
    edge = h + 2.6 * (vn(XX / 5.0, YY, 1.0, 8) - 0.5)
    dark = (q >= 0) & (q < edge) & (vn(XX / 7.0, YY / 1.1, 1.0, 11) > 0.16 + 0.34 * np.clip(q / np.maximum(h, 1), 0, 1))
    T.put(dark, 'me_moosehead_water', whole(3.5 + 0.25 * q + 0.8 * (vn(XX / 6.0, YY, 1.0, 12) > 0.55), 2))


def ripple(T, x, y, age, big=1.0):
    """Rings from something in the water at (x, y), `age` poses ago: pale near arcs and fainter far ones, open at the sides, that widen and fade over 8 poses."""
    for lag in (0, 3, 6):
        t = age - lag
        if not 0 <= t <= 7:
            continue
        a, b = (3.4 + 1.5 * t) * big, (1.1 + 0.42 * t) * big
        for c in range(int(-a), int(a) + 1):
            if abs(c) > 0.79 * a:
                continue
            for side in (-1, 1):
                r, q = int(math.floor(y + side * b * math.sqrt(1 - (c / a) ** 2) + 0.5)), x + c
                if 0 <= q < N and 0 <= r < N:
                    T.dot(q, r, 'me_moosehead_water', whole(T.step[r, q] + (3.0 if side > 0 else 1.8) * min(1, big ** 2 * 1.2) * (1 - t / 8.5), 2))


# lily pads lying flat, seen low across the water: t the far edge shining with sky, g leaf, l its sunny side, d the near edge in shade, k the notch; `.` is open water
PADS = {
    'tiny': ['.tt.', 'dggl'],
    'small': ['..tt..', 'gggkk.', '.ddgl.'],
    'slit': ['..t.tt.', 'dgg.ggl', '..dddg.'],
    'mid': ['...ttt...', '.ggggggl.', 'dgggkk...', '..dddggl.'],
    'wide': ['...ttt.tt..', '.ttggg.gggl', 'dggggggggll', '..ddddddg..'],
    'big': ['....ttttt....', '..ttggggggl..', '.gggggkk.....', 'dgggggggggll.', '..dddgggggl..', '....dddd.....'],
}


def pad(T, x, y, kind, tone=0.0, flip=False):
    """One lily pad of PADS, its left column x, its lowest row y, with a dark line of water under its near edge."""
    rows = PADS[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch not in '.k':
                T.dot(x + i, y - len(rows) + 2 + j, 'me_moosehead_water', 0.6)
    ink = dict(t=6.6, g=4.6, l=5.6 if not flip else 4.0, d=3.4)
    T.sprite(rows, x, y, dict({k: ('me_lily', v + tone) for k, v in ink.items()}, k=('me_moosehead_water', 0.8)), flip=flip)


BUD = ['yY', 'oy']                                              # the same farther off
YELLOW = ['y.Y.', 'yYoY', 'oyyo']                               # a yellow pond lily: a fat round cup standing just clear of its leaf
WHITE = ['..w.W..', '.lWwWw.', 'wlWyyWl', '.lwwwl.']               # a white water lily, half open


def flower(T, x, foot, kind):
    if kind != 'white':
        T.sprite(BUD if kind == 'bud' else YELLOW, x, foot, dict(y=('me_oilskin', 7.4), Y=('me_oilskin', 8.8), o=('me_oilskin', 5.8)))
    else:
        T.sprite(WHITE, x, foot, dict(W=('me_white', 9.6), w=('me_white', 7.0), l=('me_white', 4.8), y=('me_oilskin', 7.4)))


# ---- the moose

# a bull in summer velvet facing left, 24 px long, its last row the last one above the water. b coat, d its shade, h the sky's light on hump and back, r the sun's rim, n muzzle, m mouth, k eye, e ear, i its inside,
# A near antler, a its sunny edge, F far antler, p near legs, q far legs, g weed, G its wet shine
BODY = [
    '............hhh..........',
    '..........hBBBBh.........',
    '.........bBBBBBBhh.......',
    '.........bbBBBBBBBhh.....',
    '.........bbBBBBbbBBBhhr..',
    '.........bbbBBbbbbBBBBBr.',
    '.........dbbbbbbbbbBBBBBr',
    '.........dbbbbbbbbbbBBBBr',
    '..........dbbbbbbbbbbBBBr',
    '..........dbbbddbbbbbBBb.',
    '...........bbbd.dddd.bBb.',
    '...........bbd.......dbb.',
    '...........pbq......q.pb.',
    '...........p.q......q.p..',
    '...........p.q......q.p..',
    '...........p.q......q.p..']
HEADS = {
    'up': (0, [
        '............A..a.........',
        '.F.F.....A.AA.Aa.........',
        '.FFF.F...AAAAAAa.........',
        '..FFFF....AAAAa..........',
        '...FFF..CAAAA............',
        '.....bbbbeee.............',
        '....bbbbbbieb............',
        '...bbkbbbbbbbb...........',
        '..nnbbbbbbbbbb...........',
        '.nnnnbbdbbbbb............',
        '.nnnn.ddbbbbb............',
        '.mnn.dd..dbbb............',
        '......d..................']),
    'flick': (0, [
        '............A..a.........',
        '.F.F.....A.AA.Aa.........',
        '.FFF.F...AAAAAAa.........',
        '..FFFF....AAAAa..........',
        '...FFF..CAAAA............',
        '.....bbbbb...............',
        '....bbbbbbb.b............',
        '...bbkbbbeebbb...........',
        '..nnbbbbbbieeb...........',
        '.nnnnbbdbbbbb............',
        '.nnnn.ddbbbbb............',
        '.mnn.dd..dbbb............',
        '......d..................']),
    'mid': (4, [
        '...........A..a..........',
        'F.F.....A.AA.Aa..........',
        'FFF.F...AAAAAAa..........',
        '.FFFF....AAAAa...........',
        '..FFF..CAAAAb............',
        '....bbbbeeebbb...........',
        '...bbbbbbiebbb...........',
        '..bbkbbbbbbbbb...........',
        '..bbbbbbbbbbb............',
        '.nnbbbbddbbbb............',
        '.nnnnb.dddbb.............',
        '.nnnn..d.................',
        '.mnn.....................']),
    'down': (8, [
        '..........A..a...........',
        'F.F....A.AA.Aa...........',
        'FFF.F..AAAAAAa...........',
        '.FFFF...AAAAabb..........',
        '..FFF.CAAAAbbbb..........',
        '....bbbbeeebbb...........',
        '...bbbbbbiebbb...........',
        '...bkbbbbbbb.............',
        '...bbbbbbdd..............',
        '..nbbbb.d................',
        '..nnnb...................',
        '..nnnn...................',
        '..nnnn...................'])}
WEED = {3: ['gGgGg', 'g.Gg.', 'g..gG', '.G..g', '.g...', 'g....'], 2: ['gGgG.', '.g.g.', '.G...', '.g...'], 1: ['gG.g.', '.g...'], 0: []}         # what hangs from the mouth, less and less as it chews
MOOSE_INK = dict({k: ('me_moosehead_coat', v) for k, v in dict(b=2.2, B=2.8, d=1.2, h=4.2, r=7.2, n=4.6, m=1.0, k=0.0, e=3.8, i=5.6, A=5.8, a=8.2, C=4.6, F=4.8, p=6.0, q=4.2).items()}, g=('me_lily', 5.6), G=('me_lily', 8.2))


def moose(T, x, foot, pose='up', weed=0):
    """The bull moose, its last row on row `foot`: pose of HEADS over the one fixed body; weed: how much hangs from its mouth."""
    T.sprite(BODY, x, foot, MOOSE_INK)
    down, rows = HEADS[pose]
    T.sprite(rows, x, foot - 20 + down + len(rows) - 1, MOOSE_INK)
    if weed and pose != 'down':
        hang = WEED[weed]
        T.sprite(hang, x, foot - 20 + down + len(rows) - 2 + len(hang), MOOSE_INK)


# the moose in the water, as (first column, length, rows below his waterline, ramp, step): broken pale ripples where each pair of legs goes in, hiding the sprite's last row, so that he stands in the lake and not on it
WATERLINE = [(10, 2, 0, 'me_moosehead_water', 5.6), (13, 3, 0, 'me_moosehead_water', 5.6), (18, 3, 0, 'me_moosehead_water', 5.6), (22, 2, 0, 'me_moosehead_water', 5.6)]
# and his legs turned over below it, dark and broken
LEGS_MIRROR = [(c + a, long, row, name, step) for c in (11, 20) for a, long, row, name, step in (
    (0, 1, 1, 'me_moosehead_water', 0.0), (2, 1, 1, 'me_moosehead_water', 0.0), (1, 1, 2, 'me_moose', 1.4), (3, 1, 2, 'me_moosehead_water', 0.0), (0, 2, 3, 'me_moosehead_water', 0.0), (2, 1, 3, 'me_moose', 1.0), (0, 1, 4, 'me_moosehead_water', 0.0))]
MUZZLE_LINE = [(0, 2, 0, 'me_moosehead_water', 5.0), (6, 3, 0, 'me_moosehead_water', 5.0), (2, 4, 0, 'me_moosehead_water', 0.6), (1, 4, 1, 'me_moosehead_water', 0.4)]


def wade(T, x, foot, marks):
    """Lay the marks of WATERLINE, LEGS_MIRROR or MUZZLE_LINE for a moose whose sprite starts at column x and ends on row `foot`."""
    for c, long, row, name, step in marks:
        for q in range(x + c, x + c + long):
            if 0 <= q < N and foot + row < N:
                T.dot(q, foot + row, name, step)


DROPS = [(2, 0), (5, 3), (3, 6)]                                  # water running off the weed: (column, the pose at which each drop lets go)


def drip(T, x, y, foot, p, strong):
    """Drops falling from the weed to the lake, two rows a pose, one after another; fewer as `strong` falls from 3 to 1."""
    for c, start in DROPS[:strong]:
        row = y + 2 * ((p - start) % 8)
        for k, step in ((0, 9.0), (-1, 6.4)):
            if y <= row + k < foot:
                T.dot(x + c, row + k, 'me_foam', step)


# ---- the canoe

# 16 px, seen from the side: g the pale rail, c the cedar hull, d its shade, w the dark waterline
CANOE = ['g..............g', '.gggggggggggggg.', '..cccccccccccc..', '....dddddddd....']
# the two paddlers, sitting low and facing left: h hair, s skin, v life jacket, u its shade, a arm
BOW, STERN = ['.hh', '.sh', 'vvu', 'avu'], ['.hh', '.sh', 'vvu', 'avu']
PADDLE = {'rest': [(5, -4), (4, -3), (3, -2), (2, -1)], 'reach': [(3, -4), (2, -3), (1, -2), (0, -1)], 'dip': [(5, -5), (4, -4), (4, -3), (3, -2), (2, -1), (2, 0), (1, 1)]}


def canoe(T, x, wl, stroke='rest'):
    """A cedar canoe well away, two people in life jackets, its last row just above the waterline `wl`; stroke: what the bow paddler's paddle does."""
    T.sprite(BOW, x + 3, wl - 4, dict(h=('me_moose', 3.0), s=('me_skin', 8.0), v=('me_oilskin', 8.0), u=('me_oilskin', 6.0), a=('me_skin', 7.4)))
    T.sprite(STERN, x + 9, wl - 4, dict(h=('me_moose', 4.4), s=('me_skin', 6.0), v=('me_red', 5.4), u=('me_red', 4.0), a=('me_skin', 5.2)))
    T.sprite(CANOE, x, wl - 1, dict(g=('me_wood', 8.4), c=('me_wood', 5.6), d=('me_moosehead_water', 0.8)))
    for i, (c, r) in enumerate(PADDLE[stroke]):
        T.dot(x + c, wl + r, 'me_wood', 9.4 if i >= len(PADDLE[stroke]) - 2 else 6.8)


# the canoe in the water: (first column from its left end, length, rows below the waterline, ramp, step)
CANOE_MIRROR = [(1, 6, 0, 'me_moosehead_water', 2.6), (9, 5, 0, 'me_moosehead_water', 2.6), (4, 3, 1, 'me_wood', 4.0), (9, 3, 1, 'me_wood', 3.4), (6, 5, 2, 'me_moosehead_water', 3.4)]


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 1.0), (7, 2.4), (13, 4.0), (19, 6.0), (24, 8.0), (29, 9.2)], top=30, tall=17, sun=(56, 21), moose=(38, 54), canoe=(7, 43),
               water=[(0, 8.8), (4, 7.6), (8, 6.6), (13, 5.4), (18, 4.2), (23, 2.6), (28, 1.5), (34, 0.8)],
               pads=[(24, 46, 'tiny', 0, 0), (30, 47, 'tiny', 1, 1), (1, 47, 'tiny', 1, 0), (6, 49, 'small', 0, 0), (19, 50, 'small', 1, 1), (25, 53, 'mid', 0, 0), (-3, 54, 'mid', 0, 1), (8, 56, 'wide', 0, 0),
                     (21, 61, 'big', 0, 0), (36, 62, 'mid', 1, 1), (2, 62, 'mid', 1, 0), (47, 63, 'wide', 0, 1), (60, 62, 'mid', 0, 0), (12, 64, 'slit', 0, 1)],
               flowers=[(22, 47, 'bud'), (13, 53, 'yellow'), (27, 57, 'white'), (5, 60, 'bud')]),
    False: dict(sky=[(0, 1.4), (6, 1.8), (14, 2.4), (22, 3.2), (27, 5.0), (32, 7.4), (37, 9.2)], top=37, tall=12, sun=(57, 29), moose=(38, 59), canoe=(7, 49),
                water=[(0, 8.8), (3, 7.8), (6, 6.6), (10, 5.4), (15, 4.2), (19, 2.8), (23, 1.5), (27, 0.8)],
                pads=[(25, 51, 'tiny', 0, 0), (1, 52, 'tiny', 1, 0), (6, 54, 'small', 0, 0), (20, 55, 'small', 1, 1), (26, 58, 'mid', 0, 0), (-3, 59, 'mid', 0, 1), (8, 60, 'wide', 0, 0),
                      (36, 65, 'mid', 1, 1), (21, 65, 'big', 0, 0), (2, 65, 'mid', 1, 0)],
                flowers=[(23, 52, 'bud'), (13, 57, 'yellow'), (27, 61, 'white')]),
}


def moose_at(p):
    """The moose at pose p: (pose of the head, weed in its mouth)."""
    if p <= 4:
        return 'up', 3
    if p <= 8:
        return 'up', 2
    if p <= 14:
        return ('flick' if p in (10, 11) else 'up'), 1 if p <= 12 else 0
    if p in (15, 16):
        return 'mid', 0
    if p <= 24:
        return 'down', 0
    if p <= 26:
        return 'mid', 3
    return 'up', 3


def scene(art, p=0):
    P = PLAN[art]
    B, T = Tones(), Tones()
    sx, sy = P['sun']
    sky(B, P['sky'], glow=(sx, sy, 15, 1.2, 0.5))
    B.put(np.hypot(XX - sx, YY - sy) < 3.5, 'me_sunrise', 10)
    mountain(B, P)
    shore(B, P)
    lake(B, P, p)
    mx, my = P['moose']
    cx, cy = P['canoe']
    pose, weed = moose_at(p)
    if 17 <= p <= 27:
        ripple(B, mx + 4, my, p - 17)
    wade(B, mx, my, LEGS_MIRROR)
    ripple(B, cx + 2, cy + 1, p - 12, 0.6)
    for x, y, kind, tone, flip in P['pads']:
        pad(T, x, y, kind, tone, flip)
    for x, y, kind in P['flowers']:
        flower(T, x, y, kind)
    for c, long, row, name, step in CANOE_MIRROR:
        for q in range(cx + c, cx + c + long):
            B.dot(q, cy + row, name, step)
    canoe(T, cx, cy, {10: 'reach', 11: 'dip', 12: 'dip', 13: 'reach'}.get(p, 'rest'))
    if pose == 'up' and weed > 1 or pose == 'mid' and weed:
        drip(T, mx + 1, my - 6 + (4 if pose == 'mid' else 0), my + 1, p, weed)
    moose(T, mx, my, pose, weed)
    wade(T, mx, my, WATERLINE + (MUZZLE_LINE if pose == 'down' else []))
    return B, T


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    B, T = scene(art, p)
    B.lay(im)
    c = mist(P, p)[..., None]
    im = im * (1 - c) + colours('me_fog', 6.6 + 0.3 * (YY - P['top'] < -1)) * c
    T.lay(im)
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
    assert min(s for _, s in PLAN[False]['sky']) >= SAFE
    skies = {'sunrise': [(y, pk.shade('me_sunrise', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
