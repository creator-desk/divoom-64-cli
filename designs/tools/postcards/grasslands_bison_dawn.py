"""grasslands-bison-dawn: bison walk a ridge of native prairie at sunrise in Grasslands National Park, dew on the grass, a swift fox trotting home; Saskatchewan on a 64x64 LED panel.

The picture. Sunrise in the West Block of Grasslands National Park, in September. We stand low on the short-grass prairie and look up at a long, bare ridge that makes the skyline. The sun has just cleared the ridge on the
left: a pale gold half disc sitting on the crest, with a warm glow round it. Above, a very large dawn sky runs from deep blue at the top through periwinkle and rose to peach and gold at the ridge, crossed by a few thin
level streaks of cloud lit rose from below. Along the crest a small herd of plains bison walks left toward the sun in single file, dark against the bright sky, each rimmed in gold along its hump and back: a bull, a cow
and her calf, at unlike gaps. The near slope of the ridge lies in the long blue shade of dawn: tawny tufts of blue grama and wheatgrass with gold tips, a few silver sagebrush clumps, and dew that glints. Across the
foot of the slope a faint game trail runs to a low mound of pale earth with a dark burrow, and a swift fox trots along it, home from the night: a small buff fox with a grey back, big ears and a long bushy tail with
a black tip.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The herd walks left the whole time, 2 px a pose: the file repeats every 64 px, so each animal walks exactly into the place of the one ahead
and the loop has no seam. The fox trots in from the left, along the trail to its den, and goes down into the burrow; the slope is quiet for a few seconds, and frame 0 shows it again mid-trot. Dew drops brighten and
fade one after another, each slowly.

The face. The clock and date sit on plain dawn sky (periwinkle to rose), with no cloud near them; the herd walks below row 30, so nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m; a plains bison bull 1.8 m at the hump and 3 m long, a cow 1.5 m, a calf of the spring 1.0 m; a swift fox 0.3 m at the shoulder and 0.8 m long with its tail). The herd walks the crest
about 250 m away at 5.5 px a metre: the bull is 10 px to the hump and 16 px long, the cow 8 px and 14 px, the calf 5 px and 9 px; a person there would be 9 px. The fox trots about 85 m away, three times nearer, at
16 px a metre: 5 px at the shoulder with its ears 7 px up, 14 px from nose to tail tip. Its den mound, 0.4 m high, stands 6 px. The face uses the same scale.

Ramps and helpers are the series' own, copied from prairie_grain_train.py (saskatchewan-g); this design adds sk_grasslands_grass (short-grass prairie at dawn: violet shade to tawny gold), sk_grasslands_sage (silver
sagebrush), sk_grasslands_bison (the herd, ink brown to a gold rim) and sk_grasslands_fox (the swift fox, ink to cream)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grasslands-bison-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Grasslands", "category": "nature",
        "description": "Bison walk a ridge of native prairie at sunrise in Grasslands National Park, Saskatchewan, dew shining on the grass, while a swift fox trots home to its den. "
                       "#saskatchewan #bison #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')

# The series' ramps used here (from the opener), and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # golden evening, here the dawn: blue (0-1), periwinkle (2-3), rose (4-5), peach (6-7), gold (8-9), pale gold (10)
    'sk_evening': pk.make_ramp(['#4A70C8', '#8C8ED6', '#D898BE', '#FFB080', '#FFCC64', '#FFF0B0']),
    # ripe wheat and stubble gold: plum (0-1), copper (2-3), amber (4-5), gold (6-7), straw (8-9), pale straw (10)
    'sk_wheat': pk.make_ramp(['#5A2E50', '#9C5844', '#D48E40', '#F2BC52', '#FCDC8C', '#FFF4CE']),
    # pale badlands clay, here the den's bare earth: violet (0-1), mauve (2-3), rose tan (4-5), buff (6-7), cream (8-9), pale (10)
    'sk_clay': pk.make_ramp(['#463C6C', '#7E6488', '#B48E92', '#DEBC9E', '#F6DEBE', '#FFF6E2']),
    # short-grass prairie at dawn: violet shade (0-1), plum olive (2-3), olive tawny (4-5), tawny (6-7), gold (8-9), pale gold (10)
    'sk_grasslands_grass': pk.make_ramp(['#2C2850', '#4E4258', '#76664E', '#A8884E', '#DDB462', '#FFE6A4']),
    # silver sagebrush at dawn: blue violet (0-1), slate sage (2-3), sage (4-5), silver sage (6-7), pale silver (8-9), lit (10)
    'sk_grasslands_sage': pk.make_ramp(['#2A3058', '#4A5A6E', '#6E8678', '#9EAE96', '#CCD2B8', '#FFF4D8']),
    # plains bison against the dawn: ink (0-1), dark brown (2-3), brown (4-5), russet (6-7), tan gold (8-9), pale gold rim (10)
    'sk_grasslands_bison': pk.make_ramp(['#160C1E', '#341A28', '#5A3030', '#8A5236', '#D49450', '#FFDC92']),
    # swift fox: ink (0-1), dark brown (2-3), rust (4-5), tawny (6-7), buff (8-9), cream (10)
    'sk_grasslands_fox': pk.make_ramp(['#20142A', '#4E3238', '#8C5A44', '#C88E5A', '#EEC48E', '#FFF2DC']),
})
FINE = ('sk_evening',)                # ramps laid in quarter steps; the others in half steps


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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0, hide=None):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. hide(x, y): True where something nearer covers it."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = x0 + i, foot - len(rows) + 1 + j
                    if hide is None or not hide(x, y):
                        self.dot(x, y, legend[ch][0], legend[ch][1] + light)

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


# ---- sky

def sky(T, stops, glow=None, ramp='sk_evening'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round the low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def wisps(T, streaks, ramp='sk_evening'):
    """Thin level streaks of cloud lit from below by the sun under the horizon: (column from, column to, row, lift). Each is two rows: a body a little lighter than the sky, a lit lower edge lighter still, with
    tapered, uneven ends; level drifts, never fanning out from the sun."""
    for a, b, y, up in streaks:
        for x in range(int(a), int(b) + 1):
            if not 0 <= x < N:
                continue
            u = (x - a) / max(1.0, b - a)
            taper = min(u, 1 - u) * (b - a)                          # pixels from the nearer end
            jag = _hash(float(x), float(y), 7.0)
            if taper >= 1.5 or jag > 0.4:
                T.dot(x, y + 1, ramp, T.step[y + 1, x] + up)          # the lit underside
            if taper >= 3 + 3 * jag:
                T.dot(x, y, ramp, T.step[y, x] + 0.5 * up)            # the body above it, shorter


def sun(T, x, y, r=4.4, ramp='sk_evening'):
    """The sun just risen on the crest: a pale gold disc on the sky's own ramp, its lower part hidden by the ridge laid after it."""
    d = np.hypot(XX - x, YY - y)
    T.put(d < r, ramp, np.where(d < r - 1.2, 10.0, 9.25))


# ---- the land

def ridge(T, crest, shade=0.0, calm=None, seed=21):
    """The near slope of the ridge, from its crest line (column, row points) down to the panel's foot, in the long shade of dawn: tufts of short grass in leaning streaks, tawny tips caught by the low sun from the
    left, a 1 px gold rim along the crest where the sun grazes it, shade deepening toward us. Returns the crest row for each column."""
    top = np.round(curve(crest, XX[0]))
    on = YY >= top[None, :]
    depth = YY - top[None, :]
    base = np.interp(depth, [0, 1, 2, 7, 14, 24], [7.0, 5.0, 4.6, 3.8, 3.2, 2.6])                   # the sun grazes the crest; the slope below lies in shade
    base = base + 0.8 * (vn(XX, YY, 9.0, seed + 5) - 0.5) * (depth > 2) + shade * (depth > 1)                             # broad soft patches
    size = 1.0 + np.clip(depth / 14.0, 0, 1.2)                                                     # tufts grow toward us
    along, across = (3 * XX + YY) / 3.16, (3 * YY - XX) / 3.16                                     # streaks falling one row in three columns, down to the right, away from the sun
    n = vn(along / (2.6 * size), across / (0.55 * size), 1.0, seed)
    lit = vn(along / (2.6 * size), (across - 0.6) / (0.55 * size), 1.0, seed)                       # the streak's upper edge, toward the sun
    tex = 1.0 if calm is None else 1.0 - 0.6 * np.clip(1 - np.abs(YY - curve(calm, XX)) / 5.0, 0, 1)    # a calmer strip of grass where the fox trots
    s = base + (depth > 2) * tex * (1.2 * ((n > 0.62) & (lit <= 0.62)) + 0.6 * (n > 0.62) - 0.9 * (n < 0.28))
    T.put(on, 'sk_grasslands_grass', whole(np.clip(s, 1.0, 8.0), 2))
    return top


def sage(T, clumps, seed=31):
    """Silver sagebrush: low rounded clumps, wider than tall, lit at the upper left, a dark foot; (column, foot row, half width, height)."""
    for x, foot, w, h in clumps:
        u, v = (XX - x) / w, (YY - foot) / (h + 0.6 * vn(XX, 0 * XX, 1.3, seed + x))
        on = (u * u + v * v < 1) & (YY <= foot)
        s = 4.6 + 1.8 * (-u - v > 0.8) - 1.2 * (u - v * 0.5 > 0.5) - 1.6 * (YY == foot)
        T.put(on, 'sk_grasslands_sage', whole(s, 2))


def trail(T, pts, seed=41):
    """A faint game trail across the foot of the slope: a band 2 rows deep along a hand-laid line, bare dusty earth in shade, its edges broken by tufts."""
    line_ = np.round(curve(pts, XX[0]))
    for x in range(N):
        y = int(line_[x])
        for dy, s in ((0, 5.0), (1, 4.4)):
            if _hash(float(x // 2), float(dy), 3.0) > (0.15 if dy == 0 else 0.55):
                T.dot(x, y + dy, 'sk_grasslands_grass', s)
    return line_


def den(T, x, foot, hole):
    """The fox's den: a low mound of bare earth, the trail's own thrown out of the burrow, lit on its left, with a dark burrow mouth at `hole` (column) on its front. Returns the mound's mask, which hides the fox going in."""
    w, h = 9.0, 4.2
    u, v = (XX - x) / w, (YY - foot) / (h * (1 - 0.25 * np.clip(XX - x, 0, None) / w) + 0.8 * vn(XX, 0 * XX, 1.6, 4))
    on = (u * u + v * v < 1) & (YY <= foot)
    s = 5.4 + 1.2 * (-u - 0.6 * v > 0.6) - 1.4 * (u > 0.4) - 0.6 * (YY >= foot - 1) - 0.5 * (vn(XX, YY, 1.4, 4) > 0.7)
    T.put(on, 'sk_grasslands_grass', whole(s, 2))
    mouth = (((XX - hole - 0.5) / 2.0) ** 2 + ((YY - foot + 0.6) / 2.4) ** 2 < 1) & (YY <= foot - 1)
    T.put(mouth, 'sk_grasslands_grass', 0.4)
    T.put(mouth & (YY == foot - 1) & (XX > hole), 'sk_grasslands_grass', 1.4)
    return on & ~mouth


# ---- the herd

BISON_INK = {k: ('sk_grasslands_bison', s) for k, s in dict(r=8.6, R=9.6, c=3.4, C=4.4, d=2.2, k=0.8, o=6.0, b=0.4, t=1.2).items()}

# plains bison side on, facing left, walking toward the sun, without legs (laid by `legs`). r the low sun's rim along the hump and back, C c the lighter shaggy cape over hump and shoulder, d the body, k the
# near-black head and hindquarters, o a dull horn on top of the brow, b the beard, t the short tail joined to the rump. A high hump right over the forelegs, a steep brow under it, the back dropping 3 rows to
# smaller hindquarters, the big head hanging low with its muzzle near the hooves and a beard below, ground between beard and foreleg.
BULL = ['......rRr........',
        '....rrCCCrr......',
        '...rcCCCCccrr....',
        '..okcCCCcccddrrr.',
        '.kkkkcCCcccdddddk',
        'kkkkkcCccccdddddk',
        'kkkkkccccdddddkkt',
        'kkkkk.cccdddddkkt',
        '.kkbb............',
        '..bb.............']
COW = ['.....rRr.......',
       '...rrCCCrr.....',
       '..rcCCCccdrrr..',
       '.okcCCcccdddddr',
       'kkkkcCccddddddk',
       'kkkkccccdddddkt',
       'kkkk.cccddddkkt',
       '.kbb...........',
       '..b............']
CALF = ['..rrrrr..',
        '.rcCcccd.',
        'rkcccdddd',
        'kkkcdddd.',
        '.k.......']
CALF_INK = {k: ('sk_grasslands_bison', s) for k, s in dict(r=8.6, c=4.8, C=5.6, d=3.8, k=1.6).items()}
# legs: rows of leg under the body, and per leg (column it leaves the body, near or far); feet change between two poses, legs apart and legs passing
LEGS = {'bull': (3, ((6, 1), (8, 0), (13, 1), (15, 0))),
        'cow': (3, ((5, 1), (7, 0), (11, 1), (13, 0))),
        'calf': (2, ((2, 1), (3, 0), (6, 1), (7, 0)))}


def legs(T, kind, x, foot, pose):
    """Thin straight legs under a walking bison, its feet on row `foot`: near legs dark brown, far legs near black. In the apart pose each pair opens from one column (fore near forward, far back; hind the other way);
    in the passing pose the legs hang straight, so each pair shows as two columns."""
    rows, ls = LEGS[kind]
    apart = pose % 2 == 0
    for i, (c, near) in enumerate(ls):
        dx = 0
        if apart:
            dx = (-1 if near else 1) * (1 if i < 2 else -1)
        for j in range(rows):
            t = j / max(1, rows - 1)
            T.dot(x + c + (dx if t > 0.5 else 0), foot - rows + 1 + j, 'sk_grasslands_bison', 1.8 if near else 0.6)


HERD = (('bull', 18), ('cow', 42), ('calf', 61))      # the file's animals and their columns in its 64 px lap: gaps of 7, 5 and 12 px
LAP = 64
STEP = 2                                              # px a pose


def bison(T, kind, x, top_of):
    """One animal of the file at column x (its left edge), its feet on the crest under its middle."""
    rows, ink = {'bull': (BULL, BISON_INK), 'cow': (COW, BISON_INK), 'calf': (CALF, CALF_INK)}[kind]
    w = len(rows[0])
    mid = int(np.clip(x + w // 2, 0, N - 1))
    foot = int(top_of[mid]) - 1
    leg_rows = LEGS[kind][0]
    beard = {'bull': 2, 'cow': 2, 'calf': 1}[kind]                  # rows of head and beard that hang below the belly
    T.sprite(rows, x, foot - leg_rows + beard, ink)
    return foot


def herd(T, top_of, p):
    for kind, x0 in HERD:
        x = (x0 - STEP * p) % LAP
        for k in (-1, 0):
            xx = x + k * LAP + (LAP if x + k * LAP + 20 < 0 else 0)
            if -20 < xx < N:
                foot = bison(T, kind, xx, top_of)
                legs(T, kind, xx, foot, p)


# ---- the fox

FOX_INK = dict({k: ('sk_grasslands_fox', s) for k, s in dict(k=0.8, e=6.0, b=7.6, B=6.8, u=9.0, m=9.4, n=0.4, i=1.2, T=0.6, l=4.4, L=3.0).items()},
               g=('sk_clay', 6.0), t=('sk_grasslands_fox', 6.0))
# a swift fox trotting right, 16 x 8 px: two ears with a gap and dark tips, a buff head with one dark eye, a cream muzzle and throat, a dark nose, a grizzled grey-buff back, a long bushy grey-buff tail held
# low behind with a black tip near the ground, thin tawny legs (the far pair darker); two trot poses
FOX = [['............k.k.',
        '............eee.',
        '...........bbib.',
        '......gggggbbbmn',
        '....ttggggggbuu.',
        '..tttttBBBBBBu..',
        'TTttt.l.L...lL..',
        'TT...l...L....lL'],
       ['............k.k.',
        '............eee.',
        '...........bbib.',
        '......gggggbbbmn',
        '....ttggggggbuu.',
        '..tttttBBBBBBu..',
        'TTttt..lL...Ll..',
        'TT.....lL...Ll..']]
FOX_SPEED = 3                                         # px a pose: a trot
FOX_SHIFT = 10                                        # the story's pose shown at frame 0: the fox mid-trot


def fox(T, line_, p, den_on, hole):
    """The fox trots in from the left along the trail to the den and dips head first into the burrow: whatever passes the burrow's mouth is inside.
    Then the slope is still until it comes again."""
    s = (p + FOX_SHIFT) % BEATS
    end = hole - 16                                    # where its nose reaches the burrow's mouth
    last = (end + 15) // FOX_SPEED                     # the pose it arrives there
    x, dip = min(-15 + FOX_SPEED * s, end), 0
    if s > last:
        if s > last + 1:
            return                                     # inside: more than half of it would be hidden
        x, dip = end + 2, 2                            # head first into the mouth, the body lowered after it
    foot = int(line_[int(np.clip(x + 9, 0, N - 1))]) + dip

    def hide(cx, cy):
        return cx >= hole - 1 - (dip > 0) and (dip or cy >= int(line_[hole]) - 4)      # past the mouth, in the mound's rows (all rows once it dips): inside the burrow
    T.sprite(FOX[s % 2], x, foot, FOX_INK, hide=hide)


# ---- dew

DEW_PERIOD = 16                                       # poses between one drop's glints: 5 s
DEW_SHAPE = (0.0, 0.5, 1.0, 1.0, 0.5, 0.0)           # a glint brightens and fades over six poses


def dew(T, drops, p):
    """Dew on the grass tips, backlit by the low sun: single drops that each brighten to pale gold and fade over six poses, at their own times."""
    for i, (x, y) in enumerate(drops):
        k = (p + 5 * i) % DEW_PERIOD
        if k < len(DEW_SHAPE) and DEW_SHAPE[k] > 0:
            base = T.step[y, x]
            T.dot(x, y, 'sk_grasslands_grass', base + (9.8 - base) * DEW_SHAPE[k])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (8, 1.75), (18, 2.75), (28, 4.0), (36, 6.0), (42, 7.75)],
        glow=(9, 41, 14, 2.6, 0.7),
        wisps=((-4, 30, 6, 1.6), (34, 66, 11, 1.4), (4, 26, 17, 1.4), (40, 60, 21, 1.2), (18, 40, 27, 1.0)),
        sun=(10, 39.0),
        shade=0.0,
        crest=[(0, 43.4), (10, 42.6), (22, 41.2), (34, 40.0), (46, 39.6), (56, 40.4), (64, 41.6)],
        sage=((7, 51, 2.6, 1.6), (36, 48, 2.0, 1.2)),
        trail=[(0, 58), (16, 57), (34, 56), (50, 56), (64, 57)],
        den=(54, 57, 51),
        dew=((3, 48), (14, 54), (22, 47), (37, 52), (45, 61), (9, 61), (27, 60), (41, 46), (60, 50), (33, 63), (17, 50), (48, 51)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.75), (4, 2.75), (16, 2.75), (25, 3.25), (32, 4.5), (38, 6.25), (43, 7.75)],
    glow=(6, 42, 12, 2.4, 0.7),
    wisps=((-4, 8, 3, 1.6), (56, 68, 5, 1.4), (-2, 9, 24, 1.2), (54, 66, 26, 1.2), (14, 34, 31, 1.0)),
    sun=(7, 40.0),
    shade=-0.5,
    crest=[(0, 44.4), (10, 43.6), (22, 42.2), (34, 41.0), (46, 40.6), (56, 41.4), (64, 42.6)],
    sage=((7, 52, 2.6, 1.6), (36, 49, 2.0, 1.2)),
    trail=[(0, 59), (16, 58), (34, 57), (50, 57), (64, 58)],
    den=(54, 58, 51),
    dew=((3, 49), (14, 55), (22, 48), (37, 53), (45, 62), (9, 62), (27, 61), (41, 47), (60, 51), (33, 63), (17, 51), (48, 52)),
)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], glow=P['glow'])
    wisps(T, P['wisps'])
    sun(T, *P['sun'])
    top_of = ridge(T, P['crest'], P['shade'], calm=[(x, y - 4) for x, y in P['trail']])
    line_ = trail(T, P['trail'])
    x, foot, hole = P['den']
    den_on = den(T, x, foot, hole)
    uncross(T)                                          # the land and the sky stand still, so this is safe here
    herd(T, top_of, p)
    fox(T, line_, p, den_on, hole)
    dew(T, P['dew'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bison ridge')


if __name__ == '__main__':
    skies = {'prairie dawn': [(y, pk.shade('sk_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
