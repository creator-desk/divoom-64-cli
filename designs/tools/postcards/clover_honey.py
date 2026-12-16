"""clover-honey: painted beehives in a field of sweet clover on a Manitoba morning, on a 64x64 LED panel.

The picture. Five box hives in sky blue, soft pink, butter yellow, mint and white stand in a loose curve round a beekeeper in a cream suit, a narrow-brimmed hat and a dark veil, who lifts a golden frame of honeycomb out of
the open one. Around them grows sweet clover, white and pale yellow on slim upright sprays over blue-green leaf, with pink clover low in front. Beyond it lie level drifts of bloom, a white two-storey farmhouse with a green
roof half behind poplars, and a clear blue sky that is gold along the horizon on the left, where the sun has just come up.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The frame glows in the sun, is turned to its other face and back, goes down into the hive and is lifted again; a breath of wind crosses the clover;
seven bees leave their hives, stay at a blossom and go home another way, three or four in sight at a time; two soft puffs rise from the smoker on the blue hive's lid.

The face. The horizon is nine rows lower, the figures a little smaller, and the clock stands on plain morning sky in the series' dark pair. Nothing at x 10-54 above row 28 changes.

How it is made. Everything is kept as ramp and step (Tones), so shade and wind move along each material's own ramp. Helpers: hive (a box hive at a slight angle, any size, with or without its lid), clover and spray (a field
of sweet clover from haze to separate sprays), sprig and low (near plants by hand), keeper, comb and arms (the beekeeper and the frame by POSES), smoker, bee_at, poplar, house. Tones, sky, breath, uncross and the mb_ ramps
without `honey` come from canola_horizon.py, the opener of the series."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'clover-honey'
FRAMES, SPEED = 48, 200
META = {"title": "Clover Honey", "category": "nature",
        "description": "Painted beehives stand in a field of sweet clover beside a white farmhouse in Manitoba. In gold morning light a beekeeper lifts a frame of honey from an open hive while the bees come and go. "
                       "#manitoba #bees #pixelart"}
# the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT_PALE = ('#101E5A', '#5C0E34')

# Ramps: shadow .. full light, 11 steps (0-10). The mb_ ramps without `honey` are the series' own (canola_horizon.py).
pk.register_ramps({
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # prairie grass and canola leaf: night blue (0-1), blue green (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # canola in bloom, gold: russet (0-1), amber (2-3), gold (4-5), canola yellow (6-7), lemon (8), pale (9-10)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    # pink granite: violet shade (0-2), mauve (3-4), rose brown (5), pink granite (6-7), sunlit (8-10)
    'mb_granite': pk.make_ramp(['#34285C', '#64487C', '#A46C8C', '#DC989A', '#FAC6B0', '#FFEED8']),
    # old concrete, steel: navy shade (0-2), blue slate (3-4), blue grey (5-6), silver lilac (7-8), cream (9-10)
    'mb_concrete': pk.make_ramp(['#26306A', '#4C5C94', '#7A8AB4', '#AAB2CE', '#DCD4D4', '#FAF0DA']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the hives' paint, violet-blue in shade and warm in the sun: sky blue, soft pink, butter yellow, mint
    'mb_honey_blue': pk.make_ramp(['#24408E', '#3E72C0', '#68A8E6', '#A4D4F6', '#EEFAF4']),
    'mb_honey_pink': pk.make_ramp(['#64327C', '#B0568E', '#F08CA6', '#FFBEB8', '#FFEEDC']),
    'mb_honey_butter': pk.make_ramp(['#8A4C48', '#D0903C', '#FACC54', '#FFE68C', '#FFF9D6']),
    'mb_honey_mint': pk.make_ramp(['#1C4C74', '#34868C', '#6CC8A8', '#AEEAC6', '#F4FEE2']),
    # sweet clover leaf: deep blue-green (0-3), sea green (4-6), pale sage in the sun (7-10)
    'mb_honey_leaf': pk.make_ramp(['#0E2C58', '#145464', '#2C8270', '#6CB27C', '#BCDC94', '#F6F6B4']),
    # white sweet clover in bloom: blue-green shade (0-2), pale green (3-5), sunlit cream (6-8), warm white (9-10)
    'mb_honey_white': pk.make_ramp(['#2A6C78', '#62A08C', '#B4CCA0', '#FBE8BA', '#FFFAE6']),
    # yellow sweet clover in bloom: leaf (0-1), lime (2-3), pale lemon (5-7), cream (8-10)
    'mb_honey_yellow': pk.make_ramp(['#3C8A64', '#A4C458', '#F2E264', '#FFF09A', '#FFFCDC']),
    # honeycomb with the sun through it: rust (0-1), amber (3-4), honey gold (5-7), cream glow (8-10)
    'mb_honey_comb': pk.make_ramp(['#7C3420', '#C86A14', '#F8A41C', '#FFD048', '#FFF6BC']),
    # the beekeeper's cream suit: violet-blue shade (0-3), lilac cream (4-6), cream (7-9)
    'mb_honey_suit': pk.make_ramp(['#44509C', '#8488C4', '#CCBED4', '#FBE6C4', '#FFFBEA']),
    # morning haze over the far field and the far trees: blue-green (0-2), soft green (3-5), pale lemon (6-7), cream (8-10)
    'mb_honey_haze': pk.make_ramp(['#2E7488', '#54A48C', '#9CD09C', '#F4EEA8', '#FFF6DC']),
    # early gold morning sky: blue (0-2), pale blue (3-4), rose pearl (5-6), gold (7-8), pale gold (9-10)
    'mb_honey_sky': pk.make_ramp(['#3A70CC', '#6CA0E8', '#A8CCF2', '#F0D8DA', '#FFD994', '#FFF0B0']),
})
FINE = ('mb_honey_sky',)          # ramps laid in quarter steps; the others in half steps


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


def breath(p, x, start=9, cross=9.0, rise=2.5, fall=4.5):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right, up quickly and back slowly."""
    t = p - start - cross * np.asarray(x, float) / N
    return np.where(t < rise, ease(t / rise), 1 - ease((t - rise) / fall))


# ---- far things: the farmhouse, its windbreak, the far field

def poplar(T, x, foot, tall, wide, seed=1, light=0.0):
    """A windbreak poplar: one tall narrow crown of upright tufts, gold-green on the sun's side and blue-green on the other, with a ragged edge."""
    for j in range(tall):
        y, u = foot - tall + 1 + j, (j + 0.5) / tall
        half = wide / 2 * min(1.0, (u / 0.34) ** 0.7) * (1.0 if u < 0.8 else 1 - 0.5 * (u - 0.8) / 0.2)
        l, r = (half + 0.9 * (float(_hash(float(j // 2), float(k), seed)) - 0.5) for k in (1, 2))
        for q in range(int(round(x - l)), int(round(x + r)) + 1):
            at = (q - x) / max(1.0, wide / 2)
            tuft = float(vn(q * 1.0, y * 0.45, 1.7, seed + 5)) - 0.5
            T.dot(q, y, 'mb_aspen', whole(np.interp(at + 0.5 * tuft, [-0.9, -0.2, 0.25, 0.9], [6.6, 5.2, 3.0, 1.8]) + 2.4 * tuft + light, 1))


# the farmhouse by hand: W sunlit white, w white in shade, u under the eaves, G lit roof edge, g roof, r its darker foot, n panes, P porch roof, o porch shade, i posts, c chimney and its shade C
HOUSE = ['...........cC.....',
         '...........cC.....',
         '...Gggggggggggg...',
         '..GWggggggggggg...',
         '.GWWWggggggggggg..',
         'GWWWWWrrrrrrrrrrr.',
         '.WWWWWuuuuuuuuuuu.',
         '.WnnWWwnwwwwnwnww.',
         '.WnnWWwnwwwwnwnww.',
         '.WWWWWwwwwwwwwwww.',
         '.WWWWPPPPPPPPPPPPP',
         '.WWWWWiooooiooooio',
         '.WWnWWiooooiooooio',
         '.WWnWWiooooiooooio',
         '.WWWWWiooooiooooio']


def house(T, x, foot):
    """A white farmhouse of two storeys, 18 px wide and 15 high: its sunlit gable end on the left, the long front in soft shade under a green roof, a porch along it, plain panes without bars."""
    T.sprite(HOUSE, x, foot, dict(W=('mb_white', 7.6), w=('mb_white', 5.0), u=('mb_white', 4.2), G=('mb_prairie', 6.4), g=('mb_prairie', 4.0), r=('mb_prairie', 2.6), n=('mb_prairie', 1.0), P=('mb_prairie', 5.0),
                                  o=('mb_white', 2.2), i=('mb_white', 7.6), c=('mb_red', 5.6), C=('mb_red', 3.0)))


def far_belt(T, foot, x0=0, x1=N, tall=3.4, seed=12, step=2.6):
    """A far shelterbelt in morning haze: a closed band with a soft uneven top."""
    tops = [int(round(tall * (0.5 + 0.8 * float(vn(x, 0.0, 5.5, seed))))) for x in range(x0 - 2, x1 + 2)]
    for x in range(x0, x1):
        h = sorted(tops[x - x0:x - x0 + 5])[2]                       # no notch or tip narrower than three columns
        for j in range(h):
            T.dot(x, foot - j, 'mb_honey_haze', step + 0.9 * (j == h - 1) + 1.2 * (j < 1))


# ---- sweet clover

def drifts(top, seed=3):
    """What blooms where on the field: the distance drawn together, the side, a drift value 0 to 1 (leaf, white, yellow) and the density of bloom."""
    q = np.clip(YY - top, 0, None)
    deep, side = 9.0 * np.log(q + 2.2), (XX - 30) / (q + 6.0) * 10.0
    return vn(side * 0.30 + deep * 0.16, deep * 0.36, 1.0, seed), vn(side * 0.42 + 9, deep * 0.50, 1.0, seed + 6)


def clover(T, top, calm=(), seed=3, wind=None, near=50):
    """Sweet clover from the horizon row `top` toward us: pale level drifts in haze far off, then slim upright sprays, white or pale yellow, in clumps that grow toward us over blue-green leaf; from the row `near`
    on only dark leaf, for plants laid by hand. calm: ellipses (column, row, across, up, how much) of plain dark leaf behind the small figures; wind: 0 to 1 at each pixel."""
    wind = np.zeros((N, N)) if wind is None else wind
    kind, thick = drifts(top, seed)
    q = YY - top
    still = np.zeros((N, N))
    for x, y, a, b, k in calm:
        still = np.maximum(still, k * (1 - ease((np.hypot((XX - x) / a, (YY - y) / b) + 0.5 * (vn(XX, YY, 4.0, seed + 12) - 0.5) - 0.65) / 0.35)))
    ground = YY >= top
    leaf = 3.9 - 0.075 * q + 1.8 * (vn(XX * 0.8, YY * 1.5, 3.2, seed + 1) - 0.5) - 0.7 * still + 0.6 * wind
    T.put(ground, 'mb_honey_leaf', whole(np.clip(leaf, 1.6, 6.0), 1))
    far = ground & (q < 7 + 2.0 * vn(XX, 0 * XX, 5.0, seed + 2))                                # the far field, in haze: level drifts that tighten toward the horizon
    T.put(far, 'mb_honey_haze', whole(2.5 - 0.12 * q + (4.5 - 0.06 * XX) * np.exp(-np.clip(q, 0, 20) / 1.1) + 1.6 * (vn(XX * 0.12, q * 0.8, 1.0, seed + 3) - 0.5) + 0.4 * wind, 1))
    deep = np.maximum(q, 0)
    for k, name, step, least in ((4, 'mb_honey_white', 5.7, 0.60), (9, 'mb_honey_yellow', 5.0, 0.74)):           # blossom far off: long thin level drifts
        band = vn(XX * (0.11 + 0.16 / (1 + 0.5 * deep)), deep * 1.1 + 0.03 * XX, 1.0, seed + k)
        T.put(far & (band > least), name, whole(step - 0.18 * q + 1.6 * (band - 0.75) + 0.4 * wind, 1))
    y, row = top + 6.0, 0
    while y < near:
        d = (y - top) / 30.0
        gap = 1.5 + 1.5 * d
        for i in range(int(N / gap) + 2):
            a, b, c, e = (float(_hash(float(i), float(row), seed + k)) for k in (21, 22, 23, 24))
            x, r = int(round((i + 0.5 * (row % 2) + 0.8 * (a - 0.5)) * gap)), int(round(y + (b - 0.5) * (1 + 2 * d)))
            if not (0 <= x < N and top + 4 <= r < near + 2):
                continue
            full = float(ease((float(thick[r, x]) - 0.20) / 0.30))                              # clumps of bloom with leaf between them
            if e > 0.08 + 0.80 * full or e < 1.1 * float(still[r, x]):
                continue
            w = float(wind[r, x])
            spray(T, x, r, d, yellow=float(kind[r, x]) + 0.10 * (c - 0.5) > 0.60, nod=int(round(w)) if d > 0.3 else 0, light=0.8 * round(w) + 1.0 * round(2 * (c - 0.5)) / 2)
        y += 1.3 + 1.5 * d
        row += 1


def spray(T, x, foot, d, yellow=False, nod=0, light=0.0):
    """One spray of sweet clover in the middle distance: a slim column of bloom on a leaf-green stem, 2 to 6 px high with the nearness d, its top the palest."""
    name, n = ('mb_honey_yellow' if yellow else 'mb_honey_white'), 2 + int(round(4.2 * min(1.0, d) + 1.5 * (float(_hash(float(x), float(foot), 8)) - 0.5)))
    for j in range(n):
        u = j / max(1, n - 1)
        T.dot(x + (nod if u > 0.4 else 0), foot - 1 - j, name, 3.6 + 3.0 * u + light - (0.2 if yellow else 0))
    if d > 0.45:
        side = 1 if _hash(float(x), float(foot), 9) > 0.45 else -1                               # a floret or two to one side, at no fixed height
        T.dot(x + side, foot - 2 - int(2.4 * float(_hash(float(x), float(foot), 10))), name, 3.0 + light)
        T.dot(x, foot, 'mb_honey_leaf', 4.6)


# near plants by hand. w warm white or pale yellow, p its palest, s its shade, g stem, l leaf, d dark leaf
SPRIG = {'tall': ['...p...', '...w...', '...pw..', '.p.ws..', '.w.pw..', '.pwws..', '.ws.g.p', '.wp.g.w', '..g.gpw', 'l..ggws', 'llg.g..', '.ldg.l.', '...g.ll', '...gdl.'],
         'mid': ['..p...', '..w...', '..pw..', 'p.ws..', 'w.pw.p', 'pw.g.w', 'ws.gws', '.g.gg.', 'l.gg.l', '.llgll', '...gd.'],
         'small': ['.p..', '.w.p', '.pww', 'w.gs', 'ws.g', '.gg.', 'l.gl', '.lg.']}
LOW = {'big': ['.ppp.', 'ppwpw', 'wpwws', '.wws.', '..g..'], 'small': ['.pp.', 'pwws', '.ws.', '..g.'], 'leaf': ['ll.ll', 'lldll', '.gdg.', '..g..'], 'trefoil': ['.ll.', 'llll', '.gd.']}


def sprig(T, x, foot, size='tall', yellow=False, nod=0, flip=False, light=0.0):
    """One near sweet clover plant, its lowest row on row foot; nod: columns its upper part leans in the wind."""
    name = 'mb_honey_yellow' if yellow else 'mb_honey_white'
    ink = dict(p=(name, 9.0), w=(name, 7.0), s=(name, 4.0), g=('mb_honey_leaf', 6.4), l=('mb_honey_leaf', 5.4), d=('mb_honey_leaf', 3.4))
    rows = SPRIG[size]
    for j, row in enumerate(rows):
        T.sprite([row], x + (nod if j < len(rows) * 0.55 else 0), foot - len(rows) + 1 + j, ink, flip=flip, light=light)


def low(T, x, foot, kind='big', pink=True, nod=0, light=0.0):
    """Low pink or white clover in front: a round head of florets on a short stem, or a pair of its leaves."""
    name = 'mb_honey_pink' if pink else 'mb_honey_white'
    ink = dict(p=(name, 8.2), w=(name, 5.6 if pink else 6.8), s=(name, 3.4), g=('mb_honey_leaf', 5.4), l=('mb_honey_leaf', 5.8), d=('mb_honey_leaf', 3.2))
    rows = LOW[kind]
    T.sprite(rows[:-1], x + nod, foot - 1, ink, light=light)
    T.sprite(rows[-1:], x, foot, ink)


# ---- the hives

def hive(T, x, foot, w, d, boxes, lid=True, slot=0.6, hand=(), p=0):
    """A painted box hive seen at a slight angle from a little above: a sunlit front `w` px wide and a shaded side of `d`, which goes back uphill. boxes: from the bottom up (rows, ramp, change of step), with a
    dark seam between; a low wooden stand, a dark entrance slot over a small landing board; a flat pale lid that juts out all round, or an open top with the frames' edges showing. hand: the boxes with one
    short hand hold. Returns the row of its top edge."""
    rise = [int(round((q + 1) * 0.42)) for q in range(d)]
    big = w > 9
    for q in (0, w - 1):                                             # the stand's legs and beam
        T.dot(x + q, foot, 'mb_wood', 1.8)
    T.dot(x + w + d - 1, foot - rise[-1], 'mb_wood', 1.0)
    y = foot - 1
    for q in range(w + d):
        T.dot(x + q, y - (rise[q - w] if q >= w else 0), 'mb_wood', 3.4 if q < w else 1.6)
    for i, (rows, ramp, more) in enumerate(boxes):
        for j in range(rows):
            y -= 1
            for q in range(w):
                T.dot(x + q, y, ramp, 5.5 + more + (1.4 if q == 0 else 0) - (2.4 if j == 0 and i else 0) + (0.8 if j == rows - 1 and i < len(boxes) - 1 else 0))
            for q in range(d):
                T.dot(x + w + q, y - rise[q], ramp, 2.2 + 0.5 * more - (1.0 if j == 0 and i else 0))
        if i in hand:
            c, n = x + w // 2 - (1 if big else 0), 3 if big else 2
            for q in range(n):
                T.dot(c + q, y + rows // 2, ramp, 2.2)
        if i == 0:
            n = int(round(w * slot))
            a = x + (w - n) // 2
            for q in range(n):
                T.dot(a + q, foot - 2, 'mb_wood', 0.2)
            for q in range(-1, n + 1):                               # the landing board, out in front of the stand
                T.dot(a + q, foot - 1, 'mb_wood', 8.4)
                if big:
                    T.dot(a + q, foot, 'mb_wood', 4.0)
    if not lid:
        for q in range(w + d - 1):                                   # looking in over the rim: frames side by side in the dark
            T.dot(x + 1 + q, y - 1, 'mb_wood', (6.4 if q % 2 else 1.0) if q < w - 1 else 1.4)
        T.dot(x, y - 1, boxes[-1][1], 7.0)
        return y - 1
    for q in range(-1, w + d + 1):                                   # the lid: its edge, then its top, pale with sky
        T.dot(x + q, y - 1 - (rise[min(q - w, d - 1)] if q >= w else 0), 'mb_white', 6.4 if q < w else 2.6)
    for j in range(1, 3 if big else 2):
        for q in range(-1 + j, w + d + j - (0 if j == 1 else 1)):
            T.dot(x + q, y - 1 - j - (rise[min(q - w, d - 1)] - j if q - w >= 0 and rise[min(q - w, d - 1)] > j else 0), 'mb_white', 6.8)
    return y - 2


def shadow(T, x, foot, long, deep, only=('mb_honey_leaf', 'mb_honey_white', 'mb_honey_yellow')):
    """A long blue morning shadow on the ground, away from the sun: level to the right, its far end ragged."""
    for j in range(deep):
        y = foot - deep + 1 + j
        n = long - int(3 * float(_hash(float(j), float(x), 5)))
        for q in range(n):
            a = x + q
            if 0 <= a < N and 0 <= y < N and T.names[T.name[y, a]] in only:
                T.name[y, a], T.step[y, a] = T.index('mb_honey_leaf'), max(1.0, 2.6 - 0.2 * j + 1.6 * (q / long) ** 2)


# ---- the beekeeper, by hand, facing the sun at the left. H h the hat, b its brim, v the dark veil, f the face behind it, c cream cloth, e its sunlit edge, d its shade, k boots
BODY = ['..hhH..',
        '..hhH..',
        '.bbbbB.',
        '.vffvV.',
        '.vffvV.',
        '.vvvvV.',
        '..eccd.',
        '.eccccd',
        '.eccccd',
        '.eccccd',
        '.eccccd',
        '..eccd.',
        '..ecdd.',
        '..ec.d.',
        '..ec.d.',
        '.kkk.kk']


def keeper(T, x, foot, pose, squeeze=(), up=2):
    """The beekeeper, 16 px tall (less the rows left out by `squeeze`), feet on row foot; the frame is held `up` rows above the hat, over the hive on the left. pose: (rows the frame is lowered, its width in px, which side shows); up: rows between the lifted bar and the hat's top."""
    rows = [r for j, r in enumerate(BODY) if j not in squeeze]
    ink = dict(h=('mb_honey_butter', 7.6), H=('mb_honey_butter', 4.6), b=('mb_honey_butter', 9.2), B=('mb_honey_butter', 3.6), v=('mb_granite', 1.0), V=('mb_granite', 0.0), f=('mb_skin', 4.2),
               e=('mb_honey_suit', 9.0), c=('mb_honey_suit', 7.2), d=('mb_honey_suit', 4.0), k=('mb_bison', 1.4))
    T.sprite(rows, x, foot, ink)

    down, wide, side = pose
    head, shoulder = foot - len(rows) + 1, foot - len(rows) + 8
    bar, mid = head - up + down, x - 6                                    # the frame's top bar and its middle column
    a, b = mid - wide // 2, mid - wide // 2 + wide - 1
    return bar, a, b, shoulder


def comb(T, bar, a, b, side, foot, rows=6, glow=0.0):
    """A frame of honeycomb between the columns a and b, hanging from its wooden top bar on row `bar`; nothing of it shows below the row `foot` (the hive's rim). side: which of its two faces we see."""
    for x in range(a - 1, b + 2):
        if bar <= foot:
            T.dot(x, bar, 'mb_wood', 8.0 if x <= b else 5.0)
    for j in range(1, rows + 1):
        for x in range(a, b + 1):
            if bar + j > foot:
                continue
            u, v = (x - a) / max(1, b - a), j / rows
            rim = x in (a, b) or j == rows
            if b - a <= 2:
                step = 7.4
            else:                                                    # capped honey, pale toward the sun, over open cells in deeper amber
                lit = 9.0 - 2.4 * u - 2.6 * v + (1.2 if side else 0) * (u - 0.5)
                step = 4.6 if rim else lit - (1.4 if (x + j) % 2 and v > 0.4 else 0)
            T.dot(x, bar + j, 'mb_honey_comb', whole(step + glow))


def arms(T, x, shoulder, right, left, y, rim):
    """Both hands on the ends of the frame's top bar at row y: the near arm, 2 px thick, from the shoulder to the column `right`; of the far one only the glove shows, at the column `left`."""
    for c, r in pk.line(x + 2, shoulder + 1, right + 1, y + 2):
        T.dot(c, r, 'mb_honey_suit', 9.0)
        T.dot(c + 1, r, 'mb_honey_suit', 5.6)
    for c, r, step in ((right, y, 5.4), (right + 1, y, 4.0), (right, y + 1, 4.4), (right + 1, y + 1, 3.4), (left, y, 4.6), (left, y - 1, 5.4)):
        T.dot(c, r, 'mb_wood', step)


# rows lowered, width, side by pose: lifted and glowing, turned to its other face and back, lowered into the hive, lifted again
POSES = ([(0, 8, 0)] * 5 + [(0, 5, 0), (0, 2, 0), (0, 5, 1)] + [(0, 8, 1)] * 4 + [(0, 5, 1), (0, 2, 1), (0, 5, 0)] + [(0, 8, 0)] * 2
         + [(3, 8, 0), (6, 8, 0)] + [(9, 8, 0)] * 6 + [(6, 8, 0), (3, 8, 0)] + [(0, 8, 0)] * 5)
GLOW = {1: 0.5, 2: 1.0, 3: 1.0, 4: 0.5, 8: 0.5, 9: 1.0, 10: 0.5}                     # the sun through the comb while it is held up: steps added


def smoker(T, x, foot, rise=1.15, p=0, puffs=((1, -1), (15, 1))):
    """A beekeeper's small smoker on a hive's lid: a steel can with a slanted spout and red-brown bellows; a soft puff leaves it at each pose of `puffs`, swells, leans downwind and thins away."""
    for start, lean in puffs:
        age = (p - start) % BEATS
        if age < 9:
            cx, cy, r = x + 1.0 + 0.35 * age + 0.06 * age * age, foot - 6.5 - rise * age, 1.4 + 0.28 * age
            d = np.hypot((XX - cx) / r, (YY - cy) / (0.8 * r)) + 0.5 * (vn(XX - round(cx), YY - round(cy), 1.8, 3 + start) - 0.5)
            lift = (2.6, 2.6, 2.4, 2.1, 1.8, 1.4, 1.0, 0.7, 0.4)[age]
            SMOKE.append((d < 1, lift))
    T.sprite(['ss...', '.sS..', 'ccCC.', 'cCCDb', 'cCCDb', 'cCCDb'], x, foot, dict(s=('mb_concrete', 6.4), S=('mb_concrete', 3.0), c=('mb_concrete', 7.6), C=('mb_concrete', 4.0), D=('mb_concrete', 1.4), b=('mb_wood', 3.4)))


SMOKE = []                            # this pose's puffs: (mask, strength)


# ---- bees

BEE = {'fly': ['..ww', '.ww.', 'gakk'], 'down': ['.ww.', 'gakk'], 'rest': ['.ww', 'gak']}


def bee(T, x, y, pose='fly', flip=False):
    """A bee of 3 to 4 px, gold-lit amber and dark with a white wing, its lowest row on row y."""
    T.sprite(BEE[pose], x, y, dict(g=('mb_canola', 6.4), a=('mb_canola', 3.4), k=('mb_bison', 0.6), w=('mb_mist', 9.0)), flip=flip)


def bee_at(b, p):
    """Where a bee is at pose p: out of its hive along `out`, at its blossom, home along `back`; (column, row, drawing, flipped) or None inside the hive. b['off']: the pose it leaves; b['stay']: poses at the blossom."""
    t = (p - b['off']) % BEATS
    way = b['out'] + [b['out'][-1]] * b['stay'] + b['back']
    if t >= len(way):
        return None
    (x, y), n = way[t], len(b['out'])
    if n - 1 <= t < n + b['stay']:
        return x, y, 'rest', b['out'][-1][0] > b['out'][-2][0]
    x0 = way[t + 1][0] - x if t + 1 < len(way) else x - way[t - 1][0]
    return x, y, 'fly' if t % 2 else 'down', x0 > 0


# ---- the picture

B_, K_, Y_, M_, W_ = 'mb_honey_blue', 'mb_honey_pink', 'mb_honey_butter', 'mb_honey_mint', 'mb_white'
PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 0.75), (12, 2.5), (16, 5.0), (19, 7.2), (21, 8.0)], top=22, belt=22, house=(39, 22), poplars=[(58, 23, 20, 5.4), (63, 23, 16, 5)],
        calm=[(40, 38, 15, 11, 1.0), (7, 30, 11, 8, 0.8), (30, 60, 22, 6, 0.8)], bed=55, up=2, rows=6, smoker=(5, 36, 1.15), keeper=(42, 49), squeeze=(),
        hives=[dict(x=17, foot=38, w=6, d=2, boxes=[(4, K_, 0), (3, W_, 0.8)]), dict(x=52, foot=45, w=8, d=3, boxes=[(5, Y_, 0), (4, Y_, 0.6)], hand=(0,)),
               dict(x=29, foot=49, w=8, d=3, boxes=[(4, M_, 0), (3, M_, 0.6)], lid=False, open=True),
               dict(x=2, foot=56, w=11, d=4, boxes=[(7, B_, 0), (6, B_, 0.6), (4, W_, 0.2)], hand=(1,)), dict(x=46, foot=62, w=11, d=4, boxes=[(7, K_, 0)])],
        near=[(20, 60, 'mid', True, False), (40, 60, 'small', False, True), (-2, 64, 'mid', False, False), (27, 63, 'tall', False, False), (36, 64, 'mid', True, True), (14, 65, 'tall', False, True), (60, 64, 'small', True, False), (8, 65, 'small', True, False)],
        low=[(22, 63, 'big', True), (33, 63, 'small', False), (42, 63, 'big', True), (3, 63, 'small', True), (25, 57, 'small', True), (35, 57, 'small', True)],
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.75), (16, 1.75), (22, 2.75), (26, 5.5), (30, 8.0)], top=31, belt=31, house=(46, 31), poplars=[(61, 32, 19, 5), (65, 32, 14, 5)],
    calm=[(37, 45, 14, 10, 1.0), (6, 38, 10, 7, 0.8), (28, 62, 22, 5, 0.8)], bed=59, up=3, rows=5, smoker=(3, 42, 0.5), keeper=(37, 54), squeeze=(10, 14),
    hives=[dict(x=14, foot=44, w=5, d=2, boxes=[(3, K_, 0), (2, W_, 0.8)]), dict(x=51, foot=50, w=7, d=3, boxes=[(4, Y_, 0), (3, Y_, 0.6)], hand=(0,)),
           dict(x=25, foot=54, w=7, d=3, boxes=[(4, M_, 0), (3, M_, 0.6)], lid=False, open=True),
           dict(x=1, foot=59, w=10, d=3, boxes=[(6, B_, 0), (4, B_, 0.6), (3, W_, 0.2)], hand=(1,)), dict(x=48, foot=63, w=10, d=4, boxes=[(6, K_, 0)])],
    near=[(17, 63, 'mid', True, False), (41, 63, 'small', False, True), (26, 66, 'mid', False, False), (34, 65, 'small', True, True), (12, 66, 'small', False, True)],
    low=[(21, 63, 'big', True), (37, 63, 'small', True), (3, 64, 'small', True), (29, 61, 'small', True)],
    bees=[dict(off=18, out=[(8, 57), (12, 54), (16, 53), (21, 58)], stay=11, back=[(17, 61), (14, 59), (10, 58)]),
          dict(off=3, out=[(28, 53), (32, 56), (36, 59)], stay=10, back=[(36, 55), (32, 53)]),
          dict(off=31, out=[(53, 50), (49, 52), (46, 55), (42, 58)], stay=11, back=[(45, 53), (49, 49), (53, 51)]),
          dict(off=17, out=[(47, 61), (42, 59), (37, 57), (34, 59)], stay=10, back=[(36, 61), (40, 62), (46, 62)]),
          dict(off=21, out=[(14, 45), (18, 48), (21, 51)], stay=11, back=[(23, 47), (21, 44), (17, 44)]),
          dict(off=5, out=[(30, 53), (33, 51), (29, 57)], stay=9, back=[(24, 55), (26, 53)]),
          dict(off=8, out=[(6, 60), (2, 60)], stay=9, back=[(6, 62), (8, 59)])],
)
PLAN[True]['bees'] = [
    dict(off=11, out=[(9, 53), (15, 50), (20, 48), (25, 52)], stay=11, back=[(21, 56), (16, 58), (11, 55)]),
    dict(off=23, out=[(33, 47), (39, 51), (43, 54), (41, 58)], stay=10, back=[(39, 53), (35, 49)]),
    dict(off=29, out=[(55, 44), (59, 47), (60, 51), (60, 56)], stay=9, back=[(60, 52), (58, 48), (54, 45)]),
    dict(off=5, out=[(46, 60), (42, 56), (37, 54), (33, 59)], stay=10, back=[(37, 62), (42, 63), (46, 61)]),
    dict(off=20, out=[(19, 37), (22, 40), (21, 45)], stay=11, back=[(25, 44), (25, 40), (20, 37)]),
    dict(off=8, out=[(34, 47), (38, 50), (35, 53)], stay=13, back=[(31, 51), (30, 48)]),
    dict(off=27, out=[(7, 57), (3, 59)], stay=9, back=[(8, 61), (9, 57)]),
]


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    SMOKE.clear()
    top = P['top']
    sky(T, P['sky'], (-2, top - 1, 26, 1.5, 0.35), ramp='mb_honey_sky')
    far_belt(T, P['belt'])
    for q in P['poplars'][1:]:
        poplar(T, *q, seed=int(q[0]))
    house(T, *P['house'])
    poplar(T, *P['poplars'][0], seed=7)
    wind = breath(p, XX)
    clover(T, top, P['calm'], wind=np.where(YY > top + 4, wind, 0), near=P['bed'])
    for h in P['hives']:
        shadow(T, h['x'] + h['w'] + h['d'] - 1, h['foot'], 12 + h['w'], 3)
    x, foot = P['keeper']
    shadow(T, x + 5, foot + 1, 14, 2)
    for h in P['hives']:
        hh = {k: v for k, v in h.items() if k != 'open'}
        rim = hive(T, **hh)
        if h is P['hives'][3]:
            smoker(T, *P['smoker'], p)
        if h.get('open'):
            bar, a, b, sh = keeper(T, x, foot, POSES[p], P['squeeze'], P['up'])
            comb(T, bar, a, b, POSES[p][2], rim, P['rows'], GLOW.get(p, 0.0))
            arms(T, x, sh, b + 1, a - 1, bar, rim)
    for a, b, kind, yellow, flip in P['near']:
        sprig(T, a, b, kind, yellow, nod=int(round(float(breath(p, a + 3)))), flip=flip)
    for a, b, kind, pink in P['low']:
        low(T, a, b, kind, pink)
    uncross(T)
    for b in P['bees']:
        at = bee_at(b, p)
        if at:
            bee(T, *at)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    for on, k in SMOKE:                                              # smoke: the picture behind it, paler and bluer
        im[on] = im[on] * (1 - 0.34 * k) + np.array([226, 232, 250.0]) * 0.34 * k
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'field')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('mb_honey_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_PALE, skies=skies)
    pk.finish(problems, code)
