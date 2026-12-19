"""jasper-elk-river: elk wading the green Athabasca in morning mist below a pyramid peak in yellow light, for the Alberta series on a 64x64 LED panel.

The picture. Early morning in a broad valley near Jasper. A bull with thick, rounded antlers in brown velvet leads a file of elk through shallow jade water: cows with dark necks, tan coats and pale rumps, and a calf. Their legs end at one level row with a pale lip
of water at each pair. Mist lies in two level banks over the far bank and hides part of the spruce wood. Behind it a grey pyramid of rock stands yellow on the side turned to the sun and blue on the other, with level beds and a few ledges of snow; its details are
invented. A near spruce hangs in from the left, and a bar of river gravel shows in the near right corner.

The story, once a loop (48 frames at 200 ms). The file stands: the bull lifts his head to look, the cow behind him bends to drink, the calf looks up. Then they wade on to the right. The bull leaves, a second cow comes out from behind the spruce, and after her the bull
comes out again, and the file is back where it stood as the loop ends. Meanwhile the light on the peak reaches a little lower and goes back, and the mist slides along.

Motion. Light, water and mist move on the series' shared three-frame beat. Each elk takes 18 steps of 4 columns, one every second frame, round a lap of 72 columns. The cows step on even frames and the bull and the calf on odd ones, so that few pixels change at once.

The face. The peak stands at the right, beside the text, and the sky behind the text is plain. Nothing at x 10-54 above row 28 changes. The clock is deep lake blue and the date canoe wine, the series' dark pair.

The helpers and the first ramps come from the series' opener, moraine_lake_canoes.py. This design's own are peak, wood, river, shingle, thickness and veil (mist), elk, ripples and near_spruce."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jasper-elk-river'
FRAMES, SPEED = 48, 200
META = {"title": "Jasper Morning", "category": "nature",
        "description": "Elk wade the green Athabasca River in single file on a misty Alberta morning, the bull's antlers still in velvet, as yellow light warms a grey pyramid peak. "
                       "#alberta #elk #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')
# the lowest step of the sky that may lie behind TEXT (4.55:1 or more)
SAFE = 1.0

# Ramps: shadow .. full light, 11 steps (0-10). The first group is the series' own, set by its opener; the ab_jasper_ ones are this design's.
pk.register_ramps({
    # river mist, steam and spray: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'ab_mist': pk.make_ramp(['#4E70AC', '#7E9ECC', '#AEC6E2', '#D6E2EC', '#F6EEDE', '#FFFCF0']),
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # scree and river gravel: violet grey (0-2), taupe (3-5), sand grey (6-7), cream (8-10)
    'ab_scree': pk.make_ramp(['#3C406E', '#646490', '#988CA0', '#C6B0A6', '#E8D2B4', '#FFF2D6']),
    # sunrise over the valley: clear blue (0-2), pale blue (3-4), pearl (5), peach (6-7), yellow (8-9), pale yellow (10)
    'ab_jasper_sky': pk.make_ramp(['#5C9CE4', '#86BCF0', '#B8D8F2', '#F2DCCC', '#FFD698', '#FFEFB0']),
    # the grey peak: blue shade (0-2), slate (3-4), warm grey (5), straw grey (6), yellow light (7-8), pale yellow (9-10)
    'ab_jasper_rock': pk.make_ramp(['#263870', '#46609C', '#7C8CB2', '#C4B298', '#F6D06C', '#FFF2B4']),
    # the silty green river: deep teal (0-1), green teal (2-3), jade (4-5), pale jade (6-7), pearl green (8), yellow light (9-10)
    'ab_jasper_river': pk.make_ramp(['#0A3C56', '#12666A', '#2C9686', '#7CC8AE', '#D4ECC8', '#FFF0B4']),
    # elk: ink plum neck and legs (0-1), dark brown (2-3), brown (4), tan (5-7), cream rump (8-10)
    'ab_jasper_elk': pk.make_ramp(['#24142E', '#4E2C34', '#85553F', '#B98A5E', '#E4BE8C', '#FFF0CE']),
})
FINE = ('ab_jasper_sky',)                                                # ramps laid in quarter steps; the others in half steps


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


# ---- the far side of the river

def peak(T, outline_, ridge, foot, ribs=(), snow=(), line_=((0, 24), (63, 24)), soft=3.0, warm=0.0, only=None, seed=5, light=0.0):
    """A grey pyramid of rock in the first sun. outline_: (column, row) corners from left to right over the summit, steeper toward the top, with a shoulder on each flank; ridge: the crooked edge from the summit down that parts the face turned to the sun
    from the one in shade; foot: the row it stands on; ribs: (polygon, steps) lesser ribs and gullies that start part-way down; snow: (polygon, steps) on the ledges. line_: (column, row) points down to which the sun has come: above it the turned face is
    yellow, below it plain grey, over `soft` ragged rows between. warm: 0 to 1, how far the sun has climbed: it reaches 4 rows lower and is half a step brighter; only: where that may show."""
    jog = np.round(1.2 * (vn(XX * 0, YY, 1.6, seed) - 0.5) * np.clip((YY - ridge[0][1] - 2) / 3, 0, 1))
    on = poly(list(outline_) + [(outline_[-1][0], foot + 1), (outline_[0][0], foot + 1)], jog) & (YY <= foot)
    mid = np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge]) + jog
    sunny = on & (XX < mid)
    s = np.where(sunny, 4.6, 2.2) + light
    for pts, step in ribs:
        s = s + step * poly(pts, jog)
    bed = np.floor(YY + np.where(XX < mid, 0.12, -0.14) * (XX - mid) + 1.2 * (vn(XX, 0 * XX, 7.0, seed + 2) - 0.5) + 0.5)      # level beds, dipping a little away from the ridge
    run = vn(XX, bed * 7.0, 3.0, seed)
    s = s - 0.7 * ((np.mod(bed, 4) == 1) & (run > 0.45)) + 0.5 * ((np.mod(bed, 4) == 2) & (run > 0.55))
    low = np.interp(XX, *zip(*line_)) + 3.0 * (vn(XX, YY, 3.0, seed + 4) - 0.5)
    lift = warm * (1 if only is None else only)
    sun = np.clip((low + 4.0 * lift - YY) / soft + 0.5, 0, 1)
    s = s + sunny * sun * (2.7 + 0.6 * lift)
    T.put(on, 'ab_jasper_rock', whole(s, 2))
    for pts, step in snow:
        here = on & poly(pts)
        T.put(here, 'ab_snow', np.where(sunny, 5.4 + 3.2 * sun, 3.0) + step)


def wood(T, line_, foot, tips=(), light=0.0, seed=2):
    """Far spruce wood along the shore: its crest by hand as (column, row) points, a dark ragged mass; tips: (column, row of the tip, half width) single spruces that stand out of it."""
    crest = np.round(np.interp(XX, *zip(*line_)) + 1.6 * (vn(XX, 0 * XX, 1.3, seed) - 0.5))
    on = (YY >= crest) & (YY <= foot)
    for x, y, w in tips:
        half = np.minimum((YY - y) * 0.30 + 0.2 + 0.7 * (np.mod(YY - y, 3) == 2), w)
        on |= (YY >= y) & (YY <= foot) & (np.abs(XX - x) <= half)
    up = np.vstack([np.zeros((1, N), bool), on[:-1]])
    n = vn(XX, YY * 0.7, 1.7, seed + 3)
    T.put(on, 'ab_spruce', whole(2.2 + 1.2 * (n > 0.62) - 0.8 * (n < 0.3) + 1.4 * ~up + light, 1))


def river(T, top, far=5.8, near=2.4, p=0, seed=4, gleam=()):
    """The broad shallow river from the row `top` down: one jade, deeper toward us, with long level streaks of sky that slip a pixel and back; gleam: hand-laid pieces of the peak's yellow light in it, (row, first column, last column, step)."""
    q = (YY - top) / (N - top)
    s = np.interp(q, [0, 0.15, 0.4, 0.7, 1], [far, far - 0.5, (far + near) / 2 + 0.2, (far + near) / 2 - 0.5, near])
    slip = np.round(1.2 * np.sin(2 * math.pi * (p / BEATS + 0.17 * np.floor(YY / 2))))
    n = vn((XX + slip) / 8.0, YY, 1.0, seed)
    T.put(YY >= top, 'ab_jasper_river', whole(s, 2) + 1.6 * (n > 0.80) + 0.5 * (n > 0.66) - 0.7 * (n < 0.20))
    for y, a, b, step in gleam:
        for x in range(a, b + 1):
            T.dot(x + int(slip[y, 0]), y, 'ab_jasper_river', step)


def shingle(T, line_, seed=4):
    """A low bar of river gravel in the near corner: its far edge by hand as (column, row) points, a wet dark row at the water, level pale stones of unlike length."""
    edge = np.round(np.interp(XX, *zip(*line_)) + 0.9 * (vn(XX, 0 * XX, 2.2, seed) - 0.5))
    n = vn(XX / 1.9, YY, 1.0, seed + 1)
    T.put(YY >= edge, 'ab_scree', whole(4.0 + 2.2 * (n > 0.56) - 2.2 * (n < 0.34), 1))
    T.put(YY == edge, 'ab_scree', whole(5.4 + 1.6 * (n > 0.5), 1))
    T.put(YY == edge - 1, 'ab_jasper_river', 1.4)


# ---- mist

DRIFT = 16                                                              # columns the mist slides in a loop


def thickness(banks, p):
    """The morning mist as one field of thickness, 0 to 1, over the panel: level banks (row of the middle, rows up, rows down, strength, seed, columns where it ends on the left and right), lumpy on top, ragged and thin below. It slides DRIFT columns a loop:
    each bank passes between two copies that far apart, so the loop closes."""
    out, u = np.zeros((N, N)), p / BEATS
    for row, up, down, much, seed, left, right in banks:
        for k, share in ((0, 1 - ease(u)), (1, ease(u))):
            x = XX - round(DRIFT * (u - k))
            lump = vn(x, 0 * x, 7.0, seed + 2)
            body = 0.44 + 0.58 * lump + 0.45 * (vn(x, YY * 1.5, 7.0, seed) - 0.5) + 0.60 * (vn(x / 5.0, YY, 1.0, seed + 1) - 0.5)
            v = (YY - row) / np.where(YY < row, up * (0.40 + 1.15 * lump), down * (0.5 + 1.1 * vn(x, 0 * x, 9.0, seed + 5)))
            end = np.clip(np.minimum(x - left, right - x) / 14 + 0.5, 0, 1)
            out = out + share * much * np.clip(1.15 - v * v, 0, 1) * np.clip(body, 0, 1.1) * end
    return np.clip(out, 0, 1)


def veil(im, thick, crest, low):
    """Lay the mist over a finished picture in five strengths: silver blue where it is thin, so that dark trees never turn grey in it, and warm pearl where it is thick, a little bluer low down."""
    k = np.clip(np.floor(thick * 5.6), 0, 5).astype(int)
    body = np.array([3.4, 3.4, 4.4, 5.6, 6.6, 7.6])[k] - np.clip((YY - crest) / (low - crest), 0, 1) * 1.4
    a = np.array([0, 0.26, 0.48, 0.66, 0.80, 0.90])[k][..., None]
    return im * (1 - a) + colours('ab_mist', whole(body, 2)) * a


# ---- elk

# h the dark neck, H its lit side, m the muzzle, e an ear, T the lit back, t the tan coat, d its shade, b the belly, R and r the pale rump, v antler in velvet, V its lit side
COAT = {k: ('ab_jasper_elk', s) for k, s in dict(h=1.4, H=2.5, n=3.0, m=0.6, e=4.0, T=6.5, t=5.5, d=4.4, b=3.6, R=7.6, r=9.0, v=3.4, V=4.6).items()}
# Each animal goes right. wide: its length; deep: rows of leg that show above the water; legs: the left column of its hind and of its fore pair; body: fixed, its last row stands on the legs; heads: laid over the body, their last row on the body's last row.
BULL = dict(wide=18, deep=4, legs=(2, 9), body=['..TTTTTTT...', '.RTTTTTtt...', 'rRttttttt...', 'rrttttttt...', '.rdtttttttdd', '..dddbbbbddd'], heads=dict(
    walk=['.......v..........', '......vV...v......', '......v...vV......', '......vVvvv...v...', '.......vv....vV...', '.......vVv..vv..v.', '........vvvvv..vV.', '..........vvvvvv..', '...........ehnn...', '..........hhhnnnm.', '..........hhhHnnm.',
          '.........hhhn.....', '.........hhhn.....', '.........hhhn.....', '.........thhn.....', '..........dh......', '..................'],
    high=['....v.............', '...vV..v..........', '...v..vV...v......', '...vVvvv..vV......', '....vVv..vv..v....', '.....vvvvv..vV....', '.......vvvvvv..m..', '..........ehnnnm..', '.........hhhnnn...', '.........hhhHn....', '.........hhhn.....',
          '.........hhhn.....', '.........hhhn.....', '.........hhhn.....', '.........thhn.....', '..........dh......', '..................']))
COW = dict(wide=14, deep=3, legs=(2, 8), body=['.TTTTTTT..', 'RTTTTTtt..', 'rRtttttt..', 'rrttttttd.', '.rdtttttdd', '..ddbbbbdd'], heads=dict(
    walk=['........e.e....', '.........enn...', '.........hnnnm.', '........hhnn...', '.......hhhn....', '.......hhhn....', '.......hhhn....', '........thn....', '...............', '...............'],
    down=['.......hh..e.e..', '.......hhhhhnn..', '.......hhhhhnnn.', '........hhh.nnnm', '................', '................'],
    drink=['.......hh.......', '.......hhh......', '.......hhhh.....', '........hhhh.e..', '.........hhhne..', '.........ennnn..', '...........nnn..', '...........nnn..', '............mm..']), under=3)
CALF = dict(wide=10, deep=2, legs=(1, 5), body=['.TTTTTt.', 'rTTTTTtt', 'rttttttt', '.dbbbbd.'], heads=dict(
    walk=['......e.e.', '......eHH.', '......HHHm', '......tH..', '......tt..', '..........', '..........'],
    up=['.....e.e..', '......eHHm', '......HHH.', '......tH..', '......tt..', '..........', '..........']))

LAP, STRIDE, STEPS = 72, 4, 18                                          # columns round which the file wades, columns a step, and steps a loop: every elk comes back to its own place
SETS_OFF = 10                                                           # the frame at which the file wades on, after it has stood a while
# the file from its leader back: (the animal, its place counted from the leader, which foot of the time it steps on, its name). The cows step on even frames, the bull and the calf on odd ones, so the file ripples along and never jumps as one.
FILE = ((BULL, 0, 1, 'bull'), (COW, -20, 0, 'cow'), (CALF, -32, 1, 'calf'), (COW, -52, 0, 'cow behind'))


def dawn(p):
    """How far the early light has warmed the peak: it rises over the first half of the loop and goes back as a thin cloud passes."""
    return float(ease(0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)))


def steps_at(k, foot):
    """Steps an elk has taken by the frame k, and the frames since the last one."""
    n = min(STEPS, max(0, (k - SETS_OFF - foot) // 2 + 1))
    return n, (k - SETS_OFF - foot - 2 * (n - 1)) if n else k + FRAMES - (SETS_OFF + foot + 2 * (STEPS - 1))


def head_at(who, k):
    """Which head an animal shows: while the file stands the bull lifts his to look, the cow behind him bends to drink and the calf looks up."""
    if who == 'bull':
        return 'high' if 3 <= k <= 8 else 'walk'
    if who == 'cow':
        return 'drink' if 4 <= k <= 6 else 'down' if 2 <= k <= 8 else 'walk'
    return 'up' if who == 'calf' and 4 <= k <= 9 else 'walk'


def elk(T, animal, x, water, head, step):
    """One elk, its rump at the column x, its legs cut off level by the water at the row `water`. step: how many strides it has made."""
    foot = water - animal['deep']                                        # the body's last row
    for c, near in ((animal['legs'][0], 0), (animal['legs'][1], 1)):       # two close pairs that open and close; the far leg is paler
        out = (1, 0, 1, 0)[(step + near) % 4]
        swap = (step + near) % 4 == 2
        for j in range(animal['deep']):
            lean = out if j >= animal['deep'] - 2 else 0
            T.dot(x + c + 1 + lean * (not near), foot + j, 'ab_jasper_elk', 1.0 if swap else 3.6)
            T.dot(x + c - lean * near, foot + j, 'ab_jasper_elk', 3.6 if swap else 1.0)
    T.sprite(animal['body'], x, foot - 1, COAT)
    T.sprite(animal['heads'][head], x, foot - 1 + (animal.get('under', 0) if head == 'drink' else 0), COAT)


def ripples(T, animal, x, water, head, still):
    """The water round one elk: a small pale lip where each pair of legs goes in, broken dark pieces of its image beneath, and ripples that trail behind it, or spread and fade while it stands. All but the lip stay near the river's own tone, so that a step never flashes."""
    wide = animal['wide']
    for row, (a, b) in enumerate(((0.10, 0.62), (0.16, 0.52), (0.30, 0.66), (0.22, 0.40))):      # its image, out of line from row to row
        for c in range(round(wide * a), round(wide * b) + 1):
            T.dot(x + c, water + 1 + row, 'ab_jasper_river', (2.2, 2.4, 2.4, 2.6)[row])
    for c in animal['legs']:
        for i, step in ((-1, 5.0), (0, 6.6), (1, 6.6), (2, 5.0)):
            T.dot(x + c + i, water, 'ab_jasper_river', step)
    grow, fade = min(still // 2, 4), 0.15 * still
    for row, a, b in ((1, -3 - grow, -1 - grow), (1, wide - 5 + grow, wide - 3 + grow), (2, 1 - grow, 3 - grow), (2, wide - 8 + grow, wide - 6 + grow), (3, 4 - grow, 7 - grow)):
        for c in range(a, b + 1):
            if fade < 1.6:
                T.dot(x + c, water + row, 'ab_jasper_river', 4.9 - 0.4 * row - fade)
    if head == 'drink':
        for i in (-2, -1, 1, 2):
            T.dot(x + 13 + i, water, 'ab_jasper_river', 7.0)


# ---- the near spruces that hide the file's way in

def near_spruce(T, x, top, foot, reach, light=0.0):
    """A tall near spruce by hand: reach: columns its boughs stand out to the (left, right) of the stem, row by row from the tip. A bough droops from the stem to each place where the reach is greatest: paler toward its tip, a dark ragged underside below."""
    rows = reach[:foot - top + 1]
    for j, (a, b) in enumerate(rows):
        for i in range(-a, b + 1):
            T.dot(x + i, top + j, 'ab_spruce', whole(0.9 + 0.9 * (float(vn(x + i, top + j, 1.6, 9)) > 0.62) + light, 1))
    for side in (0, 1):
        for j in range(1, len(rows)):
            r = rows[j][side]
            if r >= 2 and r > rows[j - 1][side] and (j + 1 == len(rows) or r >= rows[j + 1][side]):
                for i in range(1, r + 1):
                    y = top + j - math.floor(0.62 * (r - i) + 0.5)
                    T.dot(x + (i if side else -i), y, 'ab_spruce', (2.0 + 2.2 * i / r if side else 1.8 + 1.4 * i / r) + light)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='ab_jasper_sky')
    for q in P['peaks']:
        peak(T, foot=P['shore'], warm=dawn(p), only=None if art else np.where(YY >= 29, 1.0, np.clip((XX - 54) / 4, 0, 1)), **q)
    for q in P['woods']:
        wood(T, foot=P['shore'], **q)
    river(T, P['shore'] + 1, near=P['near'], p=p, gleam=P['gleam'])
    shingle(T, P['bar'])
    return T


def in_one(on):
    """The largest piece of a mask, its pixels joined by sides or corners: what is loose of it is left out."""
    left, best = {(int(x), int(y)) for y, x in zip(*np.nonzero(on))}, []
    while left:
        piece = [left.pop()]
        for x, y in piece:
            for q in [(x + i, y + j) for j in (-1, 0, 1) for i in (-1, 0, 1)]:
                if q in left:
                    left.remove(q)
                    piece.append(q)
        best = max(best, piece, key=len)
    out = np.zeros((N, N), bool)
    for x, y in best:
        out[y, x] = True
    return out


def near(art, k=0):
    """What stands in front of the mist at the frame k: the elk, their ripples and the spruce point they come out from."""
    P = PLAN[art]
    T = Tones()
    herd = []
    for animal, at, foot, who in FILE:
        n, still = steps_at(k, foot)
        x = (P['lead'] + at + STRIDE * n + 18) % LAP - 18
        if x < N - 2 and x + animal['wide'] >= P['clear']:
            herd.append((animal, x, head_at(who, k), n, still))
    for animal, x, head, n, still in herd:
        ripples(T, animal, x, P['water'], head, still)
    tree = Tones()
    for q in P['point']:
        near_spruce(tree, **q)
    for animal, x, head, n, still in herd:
        one = Tones()
        elk(one, animal, x, P['water'], head, n)
        if x < 12:                                                       # still coming out: no loose ear or antler tip between the boughs
            one.step[~in_one((one.name >= 0) & (tree.name < 0))] = -1
        T.put(one.step >= 0, 'ab_jasper_elk', one.step)
    T.put(tree.name >= 0, 'ab_spruce', tree.step)
    return T


def far(p, art):
    """Everything behind the elk at the pose p: sky, peak, woods and river under the mist."""
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return veil(im, thickness(P['mist'], p), *P['tint'])


def frame_at(k, art):
    """The frame k: light, water and mist move on the shared beat, the elk on frames of their own."""
    im = far(beat(k), art)
    near(art, k).lay(im)
    return im


REACH = [(a, b) for a, b in zip((0, 0, 1, 1, 2, 1, 2, 3) + (4,) * 60, (0, 0, 0, 1, 1, 0, 1, 2, 1, 1, 2, 3, 2, 1, 2, 3, 4, 2, 2, 3, 4, 5, 3, 2, 4, 5, 6, 4, 3, 5, 6, 7, 5, 4, 6, 7, 8, 6, 6, 8, 9, 7, 7, 9, 10, 8, 8, 10, 11, 9, 7, 8, 9, 8, 6, 5, 4))]

PLAN = {
    True: dict(
        sky=[(0, 0.25), (8, 1.5), (16, 3.5), (22, 5.5), (28, 8.0)], shore=36, near=2.4,
        peaks=(dict(outline_=((-6, 24), (0, 22), (4, 23), (9, 26), (14, 29), (20, 33)), ridge=((1, 21), (2, 26), (1, 37)), ribs=((((4, 24), (8, 27), (10, 37), (6, 37)), 0.8),), line_=((0, 10), (63, 10)), seed=3, light=-0.6),
               dict(outline_=((2, 37), (7, 30), (11, 26), (15, 24), (19, 21.6), (22, 18), (25, 14.6), (28, 11), (30, 9.4), (32, 6), (34, 3.4), (35.6, 3.4), (37, 6), (39.6, 8.6), (42, 12), (45, 14.6), (49, 16), (52, 19.4), (56, 23), (60, 24.4), (64, 27), (70, 31)),
                    ridge=((35, 3), (36, 7), (34.6, 11), (37, 16), (35.4, 21), (38, 27), (37, 37)), seed=5, line_=((4, 25), (20, 25), (30, 23), (38, 21)),
                    ribs=((((31, 10), (32.4, 14), (29, 19), (27, 25), (26, 37), (21, 37), (24, 25), (28, 17)), -1.5), (((25, 16), (26, 18), (20, 25), (17, 37), (12, 37), (17, 25)), -1.2), (((35, 13), (36, 18), (34, 24), (35, 37), (31, 37), (32, 24), (34, 18)), -1.0),
                          (((37, 8), (40, 12), (43, 18), (47, 26), (49, 37), (45, 37), (43, 26), (40, 18)), 1.0), (((48, 17), (51, 21), (55, 27), (57, 37), (53, 37), (51, 27)), 1.0)),
                    snow=((((31, 9.2), (35.4, 8), (35.4, 9.2), (31, 10.4)), 0), (((36, 10), (39, 11), (41, 12.6), (37, 12)), 0.6), (((25, 15.4), (32, 13.8), (31, 15), (24, 17)), 0), (((18, 23.4), (26, 21), (25, 22.6), (18, 24.4)), 0), (((38, 18), (42, 19), (46, 21), (40, 20)), 0.6),
                          (((47, 19), (51, 21), (53, 23.2), (48, 20.6)), 0.6), (((29, 20.4), (35, 19), (34, 20.4), (29, 21.4)), 0))),),
        woods=(dict(line_=((0, 26), (8, 27), (18, 30), (30, 31), (42, 30), (52, 27), (63, 24)), tips=((12, 23, 2), (17, 26, 2), (24, 28, 2), (32, 28, 2), (44, 26, 2), (49, 24, 2), (54, 21, 3), (59, 19, 3), (63, 16, 3))),),
        gleam=((43, 27, 34, 7.0), (44, 22, 27, 6.6), (45, 30, 35, 7.4), (47, 25, 31, 7.0), (49, 31, 36, 7.0), (50, 24, 28, 6.2), (52, 29, 33, 6.6), (41, 24, 31, 8.4), (42, 29, 37, 8.0), (59, 24, 30, 6.0), (60, 28, 36, 6.6), (62, 20, 27, 5.8)),
        bar=((0, 70), (36, 66), (42, 62.4), (50, 60.4), (58, 59), (63, 58.4)), lead=44, water=54, clear=14,
        point=(dict(x=2, top=7, foot=63, reach=REACH),),
        mist=((39, 6.5, 4.0, 1.15, 3, -40, 110), (30, 2.4, 2.0, 0.9, 8, 2, 54)), tint=(32, 44),
    ),
}
PLAN[False] = dict(
    sky=[(0, 0.25), (6, 1.0), (14, 2.0), (22, 4.0), (28, 6.25), (34, 8.75)], shore=39, near=1.8,
    peaks=(dict(outline_=((-6, 27), (0, 25), (5, 26), (10, 28.6), (16, 32), (24, 37)), ridge=((1, 24), (2, 29), (1, 40)), ribs=((((4, 27), (8, 30), (10, 40), (6, 40)), 0.8),), line_=((0, 10), (63, 10)), seed=3, light=-0.6),
           dict(outline_=((20, 40), (25, 35), (30, 32.6), (34, 30.6), (38, 29), (42, 27.2), (45, 25.2), (47, 22), (48.6, 17.6), (50.4, 14.6), (51.6, 10.6), (54, 7), (55.6, 4), (57, 4), (58.4, 7), (60.6, 10), (62.4, 14), (66, 17)),
                ridge=((56.4, 3), (57.6, 8), (56, 13), (58, 18), (56, 24), (58.6, 31), (57, 40)), seed=5, line_=((20, 29), (40, 29), (50, 27), (58, 25)),
                ribs=((((52, 13), (54, 17), (51, 22), (49, 29), (48, 40), (42, 40), (45, 29), (49, 21)), -1.5), (((45, 26), (46, 28), (40, 33), (36, 40), (30, 40), (38, 33)), -1.2), (((56, 17), (57, 22), (55, 28), (56, 40), (52, 40), (53, 28), (55, 22)), -1.0),
                      (((58, 9), (61, 14), (63, 20), (66, 30), (64, 40), (61, 40), (61, 28), (59, 18)), 1.0)),
                snow=((((52.6, 10.4), (56.6, 9), (56.6, 10.2), (52, 11.6)), 0), (((57.6, 11.6), (60, 12.6), (62, 14.4), (58, 13.6)), 0.6), (((48.6, 18.4), (54, 16.8), (53, 18), (48, 20)), 0), (((42, 27.4), (48.6, 25), (47.6, 26.6), (42, 28.6)), 0), (((59, 21), (62, 22), (65, 24), (60, 23)), 0.6), (((51, 23.4), (56, 22), (55, 23.4), (51, 24.4)), 0)))),
    woods=(dict(line_=((0, 30), (8, 31), (18, 33), (30, 34), (42, 33), (52, 31), (63, 29)), tips=((11, 28, 2), (16, 30, 2), (23, 32, 2), (33, 32, 2), (45, 30, 2), (50, 29, 2), (55, 27, 2), (59, 25, 3), (63, 23, 3))),),
    gleam=((46, 47, 54, 7.0), (47, 43, 48, 6.6), (48, 50, 56, 7.4), (50, 46, 52, 7.0), (52, 51, 56, 7.0), (53, 44, 48, 6.2), (55, 49, 53, 6.6), (44, 48, 55, 7.0), (45, 43, 48, 6.6), (61, 38, 45, 6.4), (62, 31, 36, 5.8)),
    bar=((0, 72), (40, 68), (46, 64.4), (54, 62.4), (63, 61)),
    lead=44, water=57, clear=13,
    point=(dict(x=1, top=14, foot=63, reach=REACH),),
    mist=((42, 6.5, 4.0, 1.1, 3, -40, 110), (33, 2.2, 2.0, 0.9, 8, 2, 50)), tint=(35, 47),
)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'elk and mist')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ab_jasper_sky', i / 10))) for t in TEXT for i in range(round(SAFE * 10), 101)) >= 4.55
    skies = {'sunrise': [(y, pk.shade('ab_jasper_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
