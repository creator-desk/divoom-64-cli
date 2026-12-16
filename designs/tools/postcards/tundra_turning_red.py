"""tundra-turning-red: the low tundra of Nunavut in scarlet and gold by a still lake, a few caribou on the far ridge, for a 64x64 LED panel.

The picture. A clear evening in the second half of August, the sun low and far out on the left. At our feet lie the twigs of dwarf plants, none taller than a hand: scarlet, crimson, gold and rust leaves with pale ribs over their own deep shade, a little green
and two clusters of dusty blue berries. Behind them the ground runs on in broad low patches to a lake like glass, which holds the ridge, the herd and the sky upside down in level pieces. On the crest of the low far ridge five caribou walk in file: a bull
with his head up, a cow with her calf close behind, a smaller one and a bull with his head down, with pale necks and rumps. There is no tree. The place is invented from what such country has in common.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The herd walks left along the crest, 3 px a step, and one after another goes down behind the near shoulder. A light wind crosses the leaves, twig by twig. When the ridge is empty
a fish rises and its ring spreads and fades; then the first bull comes up at the other end and the rest follow him back to where the loop began. A lap is 96 columns, so 32 steps close it exactly.

The face. The ridge, the lake and the leaves lie lower and the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Ramps and helpers named nu_*, Tones, sky, vn and beat come from the opener, narwhal_sound.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tundra-turning-red'
FRAMES, SPEED = 48, 200
META = {"title": "Red Tundra", "category": "nature",
        "description": "Autumn comes early to Nunavut: low leaves in scarlet and gold, ripe blueberries, a lake like glass, and a small herd of caribou crossing the far ridge. #nunavut #tundra #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps used here: shadow .. full light, 11 steps (0-10); the last ones are this picture's own.
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # white cloud in low sun: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'nu_cloud': pk.make_ramp(['#7896CE', '#A6B4DE', '#D4CCE0', '#F6DED2', '#FFF2DC', '#FFFFF8']),
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in scarlet, bearberry: wine violet (0-1), crimson (2-3), scarlet (4-6), coral (7-8), pale (9-10)
    'nu_scarlet': pk.make_ramp(['#3A1644', '#7C1C44', '#C42C3C', '#EE5A40', '#FF9C6C', '#FFDCB0']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # tundra in rust, lichen, iron stone: plum (0-1), brown red (2-3), rust (4-5), orange (6-7), peach (8-10)
    'nu_rust': pk.make_ramp(['#30183E', '#6A3042', '#A85038', '#DA8044', '#F8B880', '#FFE6C2']),
    # blueberries and their leaves' shade: ink violet (0-1), indigo (2-3), blue (4-5), dusty blue (6-8), bloom (9-10)
    'nu_berry': pk.make_ramp(['#161446', '#2A2A7C', '#4452B0', '#7C8CD6', '#BCC6EE', '#F2F4FA']),
    # tusk ivory, pale horn, antler: violet brown (0-1), brown gold (2-3), gold (4-6), pale gold (7-8), ivory (9-10)
    'nu_ivory': pk.make_ramp(['#4A3A60', '#96704E', '#DCA850', '#FFD678', '#FFEFB4', '#FFFDEC']),
    # caribou, dog, brown fur and wood bark: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'nu_fur': pk.make_ramp(['#1E1436', '#4A2E42', '#7E5446', '#B4845E', '#E6BE90', '#FFF0D4']),
    # the still lake, the same sky a little deeper: lake blue (0-2), clear blue (3-4), pale blue (5-6), pearl (7), apricot cream (8-10)
    'nu_red_lake': pk.make_ramp(['#1E4C8C', '#3C78BC', '#74A8DA', '#B2CCE4', '#EBD6C4', '#FFE6BC']),
    # the far ridge and the herd in that lake: deep violet (0-1), plum (2-3), russet (4-5), tan (6-8), pearl (9-10)
    'nu_red_mirror': pk.make_ramp(['#2E2450', '#58345A', '#84505E', '#A87268', '#C4A294', '#DCD0CC']),
})
FINE = ('nu_day', 'nu_red_lake')          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the herd: each animal goes left, its hooves on the last row; two poses of the same walk, legs apart and legs together

WALK = (['..k.l..k', '.k..l.k.'], ['..k...kl', '..k...k.'])
HERD = {
    'bull': (['..aaa...', '.....aa.', '.a...a..', '..aaa...', '.mm.....', 'mmWnnoo.', '..Wlmmnw', '..Wkllmw'], WALK),
    'bull low': (['..aa....', '....aa..', '.a.annn.', '.mmWlmnw', 'mm.Wllmw'], WALK),
    'cow': (['..aa....', '...a....', '.mm.....', 'mmWnnon.', '..Wlmmnw', '...kllm.'], WALK),
    'small': (['.a.....', '..a....', 'mm.....', 'mWnnon.', '.Wllmw.'], (['.k.l.k.', 'k..l..k'], ['..k..k.', '..k..k.'])),
    'calf': (['.mm....', 'mmWnno.', '..Wmmw.'], (['..k.lk.', '.k..l.k'], ['..k..k.', '..k..k.'])),
}
LAP, STRIDE = 96, 3                   # columns a lap and a step: 32 steps bring every animal back to its own place


def crest(P):
    return np.floor(np.interp(XX, *zip(*P['crest'])) + 0.5)


def herd(T, P, p, mirror=False):
    """The herd at the pose p (mirror: only what its image in the lake shows, no antlers and shorter legs). Each animal walks left along the crest; past P['rise'] on either side its path dips behind the nearer shoulder, so it goes down, is gone for a while and comes up on the other side, the first one only after the last has gone."""
    top, (a, b) = crest(P)[0], P['rise']
    for i, (kind, x0) in enumerate(P['herd']):
        body, legs = HERD[kind]
        wide = len(body[0])
        x = (x0 - STRIDE * p + 20) % LAP - 20
        mid = x + wide / 2
        dip = max(0, math.ceil(0.9 * (a - mid)), math.ceil(0.9 * (mid - b)))
        if dip > 12:
            continue
        foot = int(max(top[max(0, x):max(1, min(N, x + wide))], default=0)) - 1 if dip == 0 else int(top[int(a if mid < a else b)]) - 1 + dip
        T.sprite(body + ([legs[1][0], '.' * wide] if mirror else legs[(p + i) % 2]), x, foot, inks('nu_fur', 0.0, W=('nu_fur', 8.4), w=('nu_fur', 9.4), **({} if mirror else dict(a=('nu_ivory', 1.8)))))


# ---- the ridge, the lake

def ridge(T, P):
    """The low far ridge, one long crest between two nearer shoulders: soft level patches of colour on it, warm toward the sun and violet away from it."""
    top = crest(P)
    on = (YY >= top) & (YY < P['shore'])
    n = vn(XX - 1.2 * YY, YY * 2.4, 5.0, 4)
    T.put(on, 'nu_cliff', whole(5.0 + 1.2 * (n > 0.6) - 1.2 * (n < 0.36) - 0.25 * (YY - top), 1))
    for x, y, rx, ry, ramp, step in P['slopes']:
        d = np.hypot((XX - x - 1.2 * (YY - y)) / rx, (YY - y) / ry) + 0.9 * (vn(XX, YY * 2.6, 2.6, int(x)) - 0.5)
        T.put(on & (d < 1), ramp, whole(step - 1.0 * (d > 0.62), 1))
    T.put(on & (YY == top), 'nu_cliff', whole(6.6 + 1.4 * (vn(XX, 0 * XX, 6.0, 2) - 0.5), 1))
    T.put(on & (YY == P['shore'] - 1), 'nu_cliff', whole(6.2 + 1.6 * (vn(XX, 0 * XX, 5.0, 12) - 0.5), 1))


def lake(T, P, H, p):
    """Still water from the far shore's one row down: the ridge and the herd H upside down in broad level pieces, then the sky, pale at first and bluer toward us."""
    y0 = P['shore']
    on = YY >= y0
    T.put(on, 'nu_red_lake', whole(np.interp(YY + 0.9 * (vn(XX / 9.0, YY * 1.7, 1.0, 5) - 0.5), *zip(*P['water'])), 2))
    slip = np.round(1.4 * (_hash(np.floor(YY / 2), 0 * YY, 3) - 0.5) * 2)
    c = np.clip(XX + slip, 0, N - 1).astype(int)
    r = np.clip(np.round(y0 - 0.5 - (YY - y0 + 0.5) / P['squash']), 0, N - 1).astype(int)
    n = vn(XX / 5.0, YY * 1.3, 1.0, 9)
    for q in range(len(H.names)):
        T.put(on & (H.name[r, c] == q) & (n > 0.12), 'nu_red_mirror', whole(7.2 + 0.16 * H.step[r, c], 1))
    land = np.zeros((N, N, 3))
    T.lay(land)
    lum = (land @ np.array([0.299, 0.587, 0.114]))[r, c]
    here = on & (r >= crest(P)[r, c])
    T.put(here, 'nu_red_mirror', whole(np.interp(lum, [50, 170], [2.0, 6.6]) + 1.6 * (n - 0.5) - 0.8 * (YY == y0), 1))
    for y, a, b, step in P['breaks']:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'nu_red_lake', step)
    x, y, start = P['fish']                                               # a fish rises: one ring that spreads and fades
    age = p - start
    if 0 <= age < 2:
        for k in range(3):
            T.dot(x - 1 + k, y, 'nu_red_mirror', 3.0 + k - 1.0 * (k == 1))
    if 0 < age < 11:
        half, much = 2.0 + 1.15 * age, 1 - age / 11
        for k in range(int(x - half), int(x + half) + 2):
            v = 1 - ((k - x) / half) ** 2
            for side in (-1, 1):
                q = math.floor(y + side * half * P['flat'] * math.sqrt(max(v, 0)) + 0.5)
                if v >= 0 and 0 <= k < N and y0 < q < N and abs(k - x) < half - 0.6 * (age > 2) and float(vn(k / 2.6, 3.0 * side, 1.0, 2)) > 0.22:
                    T.step[q, k] = np.clip(T.step[q, k] + whole(np.array((2.4 if side > 0 else -1.8) * much), 2), 0.5, 9.5)


# ---- the ground: low plants, nothing taller than a hand

def mounds(T, P):
    """The ground between the lake and our feet: low cushions of plants in broad patches of one colour, small and close far off, wider toward us, each with a lit top and a dark foot."""
    y0 = np.floor(np.interp(XX, *zip(*P['bank'])) + 0.5)
    on = YY >= y0
    T.put(on, 'nu_rust', 2.0)
    top, y, k = P['bank'][0][1], P['bank'][0][1] - 1.0, 0
    while y < 72:
        u = max(0.0, (y - top) / 22)
        wide, tall = 4.0 + 4.0 * u, 1.3 + 1.5 * u
        x = -4 + wide * float(_hash(float(k), 1.0, 3))
        while x < 68:
            a, b = float(_hash(x, float(k), 11)), float(_hash(x, float(k), 12))
            ramp, step = P['mats'][0][4:]
            for px, py, rx, ry, *what in P['mats'][1:]:
                if math.hypot((x - px) / rx, (y - py) / ry) < 1 + 0.4 * (a - 0.5):
                    ramp, step = what
            if y > P['deep']:
                ramp, step = ('nu_scarlet', 2.0) if b > 0.4 else ('nu_rust', 1.8)
            half, high = wide * (0.5 + 0.22 * b), tall * (0.9 + 0.5 * a)
            d = (XX - x) / half
            crown = y - high * np.sqrt(np.clip(1 - d ** 2, 0, 1))
            here = on & (np.abs(d) < 1) & (YY >= np.floor(crown + 0.5)) & (YY <= y + 1)
            s = np.where(YY < crown + 0.9, 1.0, 0.0) - 1.4 * (YY >= y + 0.4) - 0.8 * (d > 0.55)
            T.put(here, ramp, whole(step + s + 0.8 * (b - 0.5), 1))
            x += wide * (0.62 + 0.3 * b)
        y += tall * 0.85
        k += 1
    T.put(on & (YY == y0), 'nu_gold', whole(2.6 + 2.4 * vn(XX, YY, 3.0, 4), 1))


# one leaf by the way it points from its twig, for a twig running right: a its half in the sun, b its own tone, c in shade, r the pale rib; its foot is marked by the first or last r
LEAVES = {
    'big': dict(up=['..a..', '.aab.', 'aarbb', 'aarbb', 'aarbc', '.arc.', '..r..'], slant=['.....ab', '...aarb', '..aarbb', '.aarbbc', '.arbbc.', '.rbc...', 'r......'],
                level=['...aaa...', '.aaaaaab.', 'rrrrrrrrb', '..bbbbbc.', '...ccc...'], down=['r.aa...', '.raaa..', '.braaa.', '.bbraab', '..bbrab', '...cbrb', '.....cb']),
    'mid': dict(up=['.a.', 'aab', 'arb', 'arc', '.r.'], slant=['..aab', '.aarb', '.arbb', '.rbc.', 'r....'], level=['.aaa..', 'rrrrab', '.bbbc.'], down=['r.a..', '.raa.', '.braa', '.cbrb', '..ccc']),
    'round': dict(up=['.aa.', 'aabb', 'arbb', '.rc.'], slant=['.aab', 'aabb', 'arbc', 'rcc.'], level=['.aab', 'aabb', 'rrbc', '.cc.'], down=['raa.', 'arab', 'bbrb', '.ccc']),
}
FOOT = {'up': lambda w, h: (w // 2, h - 1), 'slant': lambda w, h: (0, h - 1), 'level': lambda w, h: (0, h // 2), 'down': lambda w, h: (0, 0)}
# a twig lying low and running right: each leaf as (how far along, the way it points), the hindmost first; its nodes alternate
TWIGS = {
    5: ((2, 'slant'), (5, 'down'), (8, 'slant'), (11, 'down'), (14, 'level')),
    4: ((1, 'up'), (3, 'down'), (6, 'slant'), (9, 'level')),
    3: ((1, 'up'), (3, 'down'), (5, 'slant')),
}


def twig(T, n, x, y, way, size, ramp, step, lean=0):
    """A leafy twig from its foot at (x, y), running right (way 1) or left (-1) and rising one row in five, with n leaves, each over a dark line of shade; lean: a breath of wind lifts the leaves of its outer half a row."""
    k = {'big': 1.0, 'mid': 0.8, 'round': 0.85}[size]
    long = TWIGS[n][-1][0]
    for i in range(int(long * k) + 1):
        T.dot(x + way * i, y - i // 5, 'nu_rust', 3.0)
    for j, (along_, how) in enumerate(TWIGS[n]):
        rows = LEAVES[size][how]
        w, h = len(rows[0]), len(rows)
        fx, fy = FOOT[how](w, h)
        i = int(round(along_ * k))
        left = x + way * i - (fx if way > 0 else w - 1 - fx)
        foot = y - i // 5 - fy + h - 1 - (1 if lean and along_ * 2 >= long else 0)
        T.sprite(rows, left, foot + 1, {q: ('nu_scarlet', 0.6) for q in 'abcr'}, flip=way < 0)
        T.sprite(rows, left, foot, dict(a=(ramp, step + 0.8), b=(ramp, step - 0.6), c=(ramp, step - 2.0), r=(ramp, step + 2.8)), flip=way < 0, light=(0.8, -0.8, 0.2, 0.6, -1.0)[(j + x) % 5] + 0.6 * bool(lean))


def near(T, P, p):
    """The twigs at our feet, set by hand, far to near. A light wind crosses from the left and lifts them one after another, each for three poses."""
    for n, x, y, way, *what in P['twigs']:
        start = 3 + int((x + 5 * way) / 3.4 + (N - y) / 5)
        twig(T, n, x, y, way, *what, lean=int(start <= p < start + 3))


def berries(T, P):
    """Ripe blueberries: 3 px, dusty blue, one pale pixel, a dark line under each."""
    for x, y in P['berries']:
        T.sprite(['kkk', 'kkk', 'kkk'], x + 1, y + 1, dict(k=('nu_berry', 0.2)))
        T.sprite(['oqn', 'oon', 'nml'], x, y, dict(q=('nu_berry', 9.6), o=('nu_berry', 6.8), n=('nu_berry', 5.6), m=('nu_berry', 4.2), l=('nu_berry', 2.6)))


def veil(T, pieces):
    """One long thin cloud: level pieces by hand, (row, first column, last column, step)."""
    for y, a, b, step in pieces:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'nu_cloud', step)


PLAN = {
    True: dict(
        sky=[(0, 0.25), (6, 1.5), (12, 3.5), (17, 5.75), (24, 8.0)], glow=(-4, 17, 24, 2.0, 0.5),
        cloud=((1, 40, 49, 7.2), (2, 33, 55, 7.6), (3, 27, 60, 6.4), (4, 36, 63, 4.4), (5, 50, 58, 3.4)),
        crest=((0, 12), (3, 12.4), (8, 16), (12, 17), (22, 16.6), (30, 17.4), (40, 17), (51, 17.4), (55, 15), (59, 12.6), (63, 12)), shore=22, squash=0.7, rise=(11, 53),
        slopes=((18, 19, 11, 1.8, 'nu_rust', 4.6), (40, 20, 12, 1.4, 'nu_scarlet', 3.4), (58, 17, 8, 2.6, 'nu_rust', 4.2), (3, 17, 6, 2.6, 'nu_scarlet', 3.4)),
        water=((22, 7.6), (27, 7.0), (31, 5.0), (37, 2.6)), breaks=((24, 14, 22, 6.4), (25, 34, 45, 7), (25, 0, 5, 6), (23, 52, 57, 6)), fish=(40, 32, 13), flat=0.28,
        bank=((0, 36), (20, 37), (40, 38), (63, 37)), deep=48,
        mats=((0, 0, 0, 0, 'nu_rust', 4.0), (12, 38, 14, 2.4, 'nu_gold', 3.6), (50, 40, 12, 2.0, 'nu_tundra', 4.0), (30, 41, 10, 2.4, 'nu_scarlet', 3.6), (4, 45, 12, 4, 'nu_scarlet', 4.2), (46, 45, 11, 3.0, 'nu_gold', 4.2), (62, 46, 9, 5, 'nu_scarlet', 4.0), (24, 47, 7, 2.4, 'nu_tundra', 4.2)),
        twigs=((4, 10, 51, 1, 'mid', 'nu_scarlet', 5.0), (3, 36, 51, -1, 'round', 'nu_rust', 5.0), (4, 58, 50, -1, 'mid', 'nu_gold', 4.6), (3, 1, 54, 1, 'round', 'nu_rust', 5.0), (4, 40, 55, 1, 'mid', 'nu_scarlet', 3.8),
               (3, 48, 54, 1, 'mid', 'nu_tundra', 4.4), (5, 14, 60, 1, 'big', 'nu_scarlet', 3.8), (4, 66, 58, -1, 'big', 'nu_scarlet', 5.0), (5, -3, 62, 1, 'big', 'nu_gold', 4.8), (4, 28, 61, 1, 'big', 'nu_scarlet', 5.2), (4, 50, 64, 1, 'big', 'nu_gold', 4.8), (3, 26, 65, -1, 'mid', 'nu_tundra', 4.4)),
        berries=((15, 57), (19, 59), (22, 56), (44, 58), (48, 60), (43, 62)),
        herd=(('bull', 10), ('cow', 20), ('calf', 28), ('small', 37), ('bull low', 46))),
    False: dict(
        sky=[(0, 0.0), (5, 1.0), (22, 1.0), (28, 1.5), (34, 3.2), (38, 7.0)], glow=(-4, 37, 20, 1.8, 0.5),
        cloud=(),
        crest=((0, 33), (3, 33.4), (8, 37), (12, 38), (22, 37.6), (30, 38.4), (40, 38), (51, 38.4), (55, 36), (59, 33.6), (63, 33)), shore=42, squash=0.7, rise=(11, 53),
        slopes=((18, 40, 11, 1.6, 'nu_rust', 4.6), (42, 40.5, 12, 1.2, 'nu_scarlet', 3.4), (58, 38, 8, 2.4, 'nu_rust', 4.2), (3, 38, 6, 2.4, 'nu_scarlet', 3.4)),
        water=((42, 7.0), (45, 6.2), (48, 4.4), (51, 2.8)), breaks=((43, 14, 21, 6.4), (44, 34, 44, 7), (43, 52, 57, 6)), fish=(42, 47, 13), flat=0.22,
        bank=((0, 48), (20, 49), (40, 50), (63, 48)), deep=54,
        mats=((0, 0, 0, 0, 'nu_rust', 4.0), (10, 49, 16, 1.6, 'nu_gold', 3.6), (48, 51, 9, 2.0, 'nu_tundra', 4.0), (34, 52, 10, 2.4, 'nu_scarlet', 4.0), (2, 53, 12, 3, 'nu_scarlet', 4.2), (20, 54, 8, 2, 'nu_tundra', 4.0), (62, 53, 10, 4, 'nu_gold', 4.2)),
        twigs=((4, 8, 56, 1, 'mid', 'nu_scarlet', 5.0), (3, 36, 56, -1, 'round', 'nu_rust', 5.0), (4, 58, 55, -1, 'mid', 'nu_gold', 4.6), (3, -1, 59, 1, 'round', 'nu_rust', 5.0),
               (3, 47, 57, 1, 'mid', 'nu_tundra', 4.4), (5, 14, 62, 1, 'big', 'nu_scarlet', 3.8), (4, 67, 61, -1, 'big', 'nu_scarlet', 5.0), (4, -2, 64, 1, 'big', 'nu_gold', 4.8), (4, 28, 62, 1, 'big', 'nu_scarlet', 5.2), (3, 25, 66, -1, 'mid', 'nu_tundra', 4.4), (4, 50, 65, 1, 'big', 'nu_gold', 4.8)),
        berries=((14, 59), (18, 61), (22, 58), (43, 60), (48, 59)),
        herd=(('bull', 10), ('cow', 20), ('calf', 28), ('small', 37), ('bull low', 46))),
}


def scene(art, p=0):
    P = PLAN[art]
    T, H = Tones(), Tones()
    sky(T, P['sky'], P['glow'])
    veil(T, P['cloud'])
    herd(T, P, p)
    herd(H, P, p, mirror=True)
    ridge(T, P)
    lake(T, P, H, p)
    mounds(T, P)
    near(T, P, p)
    berries(T, P)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'red tundra')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
