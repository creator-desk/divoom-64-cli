"""waterton-prairie-wind: one kite strains over windy prairie at Waterton, where the grass runs straight up to a wall of mountains. Alberta series, a 64x64 LED panel.

The picture. A bright windy day. Gold-green prairie grass in broad slanting waves runs to the very foot of the mountains, with no foothills between. The mountains are broad blue-grey
masses with rust and green beds that dip a little, a few streaks of snow, and green skirts at the foot. A strip of deep blue lake lies against them, level along its whole length, with short
broken whitecaps. One person in a blue jacket leans back against the pull of a red and yellow delta kite with a long tail. The wind blows from left to right: the grass, the tail, the
hair, the jacket's hem, the whitecaps and the long streaks of cloud all lean that way. The skyline is invented; there is no building.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A strong gust crosses the grass from the left. When it reaches the flyer the kite surges up and away and the
flyer sits back on their heels; it swings over, dips while the flyer straightens, and climbs back to its place on a closed path as the last of the gust leaves on the right.

The face. The tall mountain stands in the left column, the kite flies in the right one, and the line comes up to it from below row 28, so nothing at x 10-54 above row 28 changes.

How the grass moves. `grass` gives each pixel its place along the wind in a world that shrinks with distance. Three waves of unlike strength share a lap of 96 steps and all move 3 steps a
pose, so the field closes exactly after 32 poses. The blades themselves stay where they are: only the light on them and the lean of the tips pass along."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'waterton-prairie-wind'
FRAMES, SPEED = 48, 200
META = {"title": "Waterton", "category": "nature",
        "description": "A red and yellow kite strains over windy prairie at Waterton in Alberta, where the grass runs in waves right up to a wall of mountains and a blue lake with whitecaps. "
                       "#alberta #kite #pixelart"}
# the series' dark pair, for pale skies
TEXT = ('#06264E', '#5A1030')

# Ramps, 11 steps, 0 shadow to 10 light: the opener's first, then this design's own (ab_waterton_*). The light comes from the left and high.
pk.register_ramps({
    # clear mountain day: strong blue (0-2), azure (3-4), light blue (5-6), pearl (7-8), cream haze over the peaks (9-10)
    'ab_day': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#DCF0F6', '#FFF6DC']),
    # clean white cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), white (7-10)
    'ab_cloud': pk.make_ramp(['#78A0DE', '#A4C2EE', '#CEDFF6', '#ECF0F6', '#FFFAF0', '#FFFFFC']),
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # prairie grass in wind: blue green (0-1), green (2-3), gold green (4-5), straw gold (6-7), pale straw (8-10)
    'ab_waterton_grass': pk.make_ramp(['#14504E', '#2F7A48', '#78A040', '#C2B848', '#F0DC7C', '#FFF6C0']),
    # the mountains' own rock: ink blue (0-1), slate blue (2-4), blue grey (5-6), warm silver (7-8), cream (9-10)
    'ab_waterton_rock': pk.make_ramp(['#1E2C5E', '#34487E', '#5670A4', '#8C9CBE', '#C6C6CE', '#F6EAD8']),
    # rust beds: wine blue (0-1), plum rust (2-4), rust (5-6), rose rust (7-8), pale (9-10)
    'ab_waterton_rust': pk.make_ramp(['#33244E', '#5C3A5C', '#8A4E58', '#B86E5E', '#DA9C80', '#F4D0B4']),
    # green beds and the grassy skirts: ink teal (0-1), shaded green (2-4), sage (5-6), sunlit sage (7-8), pale (9-10)
    'ab_waterton_sage': pk.make_ramp(['#153A56', '#1F5A5C', '#3C8062', '#78A670', '#B0C684', '#E2E4B0']),
    # the lake in wind: ink blue (0-1), deep blue (2-4), blue (5-6), pale blue (7-8), foam (9-10)
    'ab_waterton_lake': pk.make_ramp(['#0A2A6E', '#0E429A', '#1C62C0', '#4C92DC', '#A4CEF2', '#FAFDFC']),
})

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
            im[on] = colours(name, whole(s, 4 if name == 'ab_day' else 2))[on]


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


# ---- sky

def sky(T, stops):
    """The sky from (row, step) stops, in quarter steps."""
    T.put(YY < N, 'ab_day', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


def streaks(T, rows):
    """Long clouds combed by the wind, by hand: (row, first column, last column, step)."""
    for y, a, b, s in rows:
        for x in range(max(0, a), min(N - 1, b) + 1):
            T.dot(x, y, 'ab_cloud', s - 1.6 * (x - a < 2) - 2.6 * (b - x < 3) - 1.0 * (b - x < 1))


# ---- the mountains and the lake

BEDS = ((3, 'ab_waterton_rock', 0.4), (1, 'ab_waterton_rust', 0.2), (4, 'ab_waterton_rock', -0.2), (2, 'ab_waterton_rust', -0.2), (3, 'ab_waterton_rock', 0.5), (1, 'ab_waterton_sage', 0.0))


def mountain(T, outline, faces, foot, start=0, skirt=(), snow=(), seed=5):
    """One broad mountain. outline: (column, row) corners from left to right over the summit; faces: (polygon, step, dip) laid in order, the first None for the whole mountain: each face a flat tone, with BEDS running through
    it at its own dip (rows a column), so the beds fold at every rib; the coloured beds are broken. skirt: (column, row) corners of the line where grass and scrub begin; snow: (top, foot, step) streaks down a gully, 1 to 2 px wide."""
    rough = 0.9 * (vn(XX * 0, YY, 1.6, seed) - 0.5)
    on = poly(list(outline) + [(outline[-1][0], foot + 1), (outline[0][0], foot + 1)], rough) & (YY <= foot)
    s, deep = np.zeros((N, N)), np.zeros((N, N))
    for pts, step, dip in faces:
        here = on if pts is None else on & poly(pts, rough)
        middle = XX[here].mean() if here.any() else 0
        s = np.where(here, step, s)
        deep = np.where(here, np.floor(YY - dip * (XX - middle) + start + 0.5), deep)
    deep = deep % sum(b[0] for b in BEDS)
    top = 0
    for thick, ramp, lift in BEDS:
        here = on & (deep >= top) & (deep < top + thick)
        if ramp != 'ab_waterton_rock':
            T.put(here, 'ab_waterton_rock', whole(s - 0.6, 2))
            here = here & (vn(XX + 3 * start, YY * 0 + top, 3.2, seed + 1) > 0.34)
        T.put(here, ramp, whole(s + lift, 2))
        top += thick
    if skirt:
        line = np.interp(XX, *zip(*skirt)) + 1.6 * (vn(XX, 0 * XX, 1.7, seed + 2) - 0.5)
        T.put(on & (YY >= line), 'ab_waterton_sage', whole(np.where(s > 4.4, 5.6, 3.4) + 0.8 * (vn(XX + YY, YY, 2.6, seed + 4) > 0.62) - 0.8 * (foot - YY < 1.5), 1))
    for (xa, ya), (xb, yb), step in snow:
        for y in range(ya, yb + 1):
            x = math.floor(xa + (xb - xa) * (y - ya) / (yb - ya) + 0.5)
            for i in range(2 if ya < y < yb - 1 else 1):
                if on[y, x + i]:
                    T.dot(x + i, y, 'ab_snow', step)


CAPS = {                                                               # whitecaps: hand-drawn, each a short leaning crest with a tail of foam torn off to the right; every one comes and goes at its own time
    'long': ('kkkk..', '..jjjj'), 'short': ('kk.', '.jj'), 'mid': ('kkk.', '..jj'), 'dash': ('kkj',), 'dot': ('kj',),
}


def lake(T, top, foot, left, caps, p):
    """The strip of lake: deep blue, a paler line under the far shore, level streaks of wind, and the whitecaps (column, row, shape, pose at which it breaks)."""
    on = (YY >= top) & (YY <= foot) & (XX >= left)
    n = vn(XX / 5.0, YY, 1.0, 4)
    T.put(on, 'ab_waterton_lake', whole(3.4 - 0.45 * (YY - top) + 0.8 * (n > 0.66) - 0.6 * (n < 0.25), 2))
    for x, y, kind, at in caps:
        age = (p - at) % BEATS
        light = (5.6, 8.0, 9.4, 9.4, 9.0, 8.0, 6.6, 5.4)[age] if age < 8 else None
        if light is not None:
            x = x + age // 2
            rows = CAPS[kind]
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.' and x + i < N:
                        T.dot(x + i, y - len(rows) + 1 + j, 'ab_waterton_lake', light if ch == 'k' else light - 2.4)


# ---- the grass

LAP = 96.0                                                             # steps of wind in one lap: three waves
WAVES = (1.0, 0.42, 0.62)                                              # how strong each of the three is: the first is the gust


def wind(x, y, top, p, view):
    """Where (x, y) lies along the wind, in waves (the whole part says which wave, the fraction how far behind its crest); the fronts fall gently to the right, across the lean of the blades, and crowd together toward the mountains."""
    q = np.clip((y - top) / (N - 1.0 - top), 0, 1.3)
    size = view['far'] + (1 - view['far']) * q ** 0.9
    away = np.log((q + view['lens']) / view['lens'])
    u = (x - 10) / size - view['skew'] * away - 3.0 * p + view['start']
    return np.mod(u, LAP) / (LAP / 3)


def strong(w):
    """How strong the wave at w is, passing smoothly from one to the next."""
    i = np.floor(w).astype(int) % 3
    return np.array(WAVES)[i]


def grass(T, on, top, p, view):
    """Prairie grass in wind on the mask `on`. Each wave: ragged pale tips along its crest, gold just behind them, then falling through green to the shaded hollow before the next."""
    q = np.clip((YY - top) / (N - 1.0 - top), 0, 1)
    blade = np.floor((XX + 0.7 * YY) / np.where(q > 0.5, 2, 1))        # one number for every leaning blade, two pixels wide near us
    tall = (0.6 + 4.6 * q) * _hash(blade, 0 * YY, 3)            # how far each blade stands over the crest, in rows
    w = wind(XX - 0.7 * tall, YY + tall, top, p, view)
    back = np.mod(w, 1.0)                                              # 0 at the crest, 1 just before the next
    s = np.interp(back, [0, 0.12, 0.30, 0.55, 0.80, 1.0], [1.5, 1.2, 0.6, -0.2, -0.9, -1.2]) * (0.45 + 0.95 * strong(w))
    grain = _hash(blade, np.floor((YY + 5 * _hash(blade, 0 * YY, 9)) / (2.0 + 5.0 * np.round(q, 1))), 7)
    s = view['base'] + s + (0.6 * (grain > 0.78) - 0.6 * (grain < 0.22)) * (0.3 + 0.7 * q) - 2.0 * np.clip((q - 0.72) / 0.28, 0, 1)
    T.put(on, 'ab_waterton_grass', whole(np.clip(s, 1.0, 9.0), 2))


# ---- the kite, its line and its flyer

KITE = {                                                               # j, k red (sun, shade); y, o yellow (sun, shade); the nose always points into the wind or up it
    True: {
        'fly': ['....ky.........', '....kyyy.......', '...jkkyyyo.....', '...jjkyyyyoo...', '..jjjkkyyyyoo..', '..jjjkkkyyyyooo', '..jjjjkkyyo....', '.jjjjjkkyo.....', '.jjjjkkkk......', 'jjj............', 'j..............'],
        'surge': ['......ky.......', '......kyy......', '.....jkkyyo....', '....jjkkyyyo...', '...jjjkkyyyoo..', '..jjjjkkyyyyoo.', '.jjjjkkkyyyyooo', 'jjj...kkyy...oo', 'j.............o'],
        'over': ['.........jk..', '.......jjjky.', '....jjjjjkyy.', '.jjjjjjjkkyy.', 'jjjjjjjkkyyo.', '...jjjkkyyyo.', '.....kkkyyyo.', '.....kkyyyoo.', '.....kkyyyoo.', '..........oo.', '...........oo', '............o'],
        'dip': ['.......y........', '......kyy.......', '.....jkkyyo.....', '....jjkkyyyoo...', '...jjjkkkyyyyoo.', '..jjjjkkkyyy...o', '.jjjjkkkkyy.....', 'jj..............'],
        'climb': ['.kyyo.......', '.kkyyyoo....', '.jkkyyyyooo.', '.jjkkyyyo...', '.jjkkkyy....', '.jjjkkyy....', 'jjjjkkk.....', 'jjjkkkk.....', 'jjj.........', 'jj..........', 'j...........'],
    },
    False: {
        'fly': ['..ky....', '.jkyyo..', '.jkkyyoo', 'jjkkyy..', 'jjkkk...', 'j.......'],
        'surge': ['....y....', '...kyy...', '..jkkyo..', '.jjkkyyo.', 'jjjkkyyoo', 'j..kky..o'],
        'over': ['.....ky.', '..jjjky.', 'jjjjkyyo', '..jkkyyo', '...kkyo.', '....kyo.', '......o.'],
        'dip': ['....y....', '..jkkyo..', '.jjkkyyoo', 'jjjkkk..o'],
        'climb': ['.kyo...', '.kyyyo.', '.jkyyyo', '.jkky..', 'jjkk...', 'jj.....', 'j......'],
    },
}
KNOT = {                                                               # where the line meets the keel, and where the tail leaves, from the sprite's upper left corner
    True: {'fly': ((5, 6), (9, 9)), 'surge': ((6, 5), (7, 8)), 'over': ((7, 6), (5, 9)), 'dip': ((7, 5), (8, 7)), 'climb': ((3, 5), (7, 8))},
    False: {'fly': ((3, 3), (5, 5)), 'surge': ((4, 3), (5, 6)), 'over': ((4, 4), (5, 6)), 'dip': ((4, 2), (5, 4)), 'climb': ((2, 3), (4, 5))},
}
KITE_INK = dict(j=('ab_red', 6.4), k=('ab_red', 4.6), y=('ab_yellow', 7.0), o=('ab_yellow', 5.0))

#    h hair, i hair's lit edge, s skin, e eye, c jacket in the sun, d jacket in shade, t, q trousers, u boots
FLYER = {
    True: {
        'lean': ['..ihhhh.h......', '.ihhhhhg.......', '.ihses.........', '..hsss......ss.', '..ccs.....ddss.', '.ccccccdddd....', '.cccccddd......', '..cccd.........', '..cccdd..d.....', '...cccdddd.....', '....ttqq.......', '....tttqq......', '.....tt.qq.....', '......tt.qq....', '.......tt.qq...', '.......uuu.uuu.'],
        'pull': ['.ihhhhgh.......', 'ihhhhh..g......', 'ihses..........', '.hsss..........', '.ccs........ss.', 'ccccc....dddss.', 'cccccddddd.....', '.ccccddd.......', '.cccdd..dd.....', '..cccddddd.....', '...ccddd.......', '....tttqqq.....', '.....tttqqq....', '.......tt.qq...', '........tt.qq..', '........uuu.uuu'],
        'stand': ['....ihhhh......', '...ihhhhhg.....', '...ihses.......', '....hsss.......', '....ccs...ss...', '...cccccddss...', '...cccccddd....', '...cccdd.......', '...cccdd.d.....', '...cccdddd.....', '....ttqq.......', '....ttqq.......', '....tt.qq......', '.....tt.qq.....', '.....tt..qq....', '.....uuu.uuu...'],
    },
    False: {
        'lean': ['...hhgg....', '.ihhhh.....', '.ihse......', '..hss....s.', '.ccs...dds.', '.ccccddd...', '.cccdd.....', '..ccdd.d...', '..cccddd...', '...ttqq....', '....tt.q...', '.....tt.q..', '.....uu.uu.'],
        'pull': ['..hhgg.....', 'ihhhh......', 'ihse.......', '.hss.....s.', 'ccs....dds.', 'cccccddd...', '.cccdd.....', '.cccdd.dd..', '..ccdddd...', '...tttqq...', '....tt.qq..', '.....tt.qq.', '......uu.uu'],
        'stand': ['....hhg....', '..ihhhh....', '..ihse.....', '...hss.....', '..ccs..s...', '..cccdds...', '..cccdd....', '..cccdd....', '..cccddd...', '...ttqq....', '...tt.q....', '....tt.q...', '....uu.uu..'],
    },
}
HANDS = {True: {'lean': (13, 3), 'pull': (13, 4), 'stand': (11, 4)}, False: {'lean': (9, 3), 'pull': (9, 3), 'stand': (7, 4)}}
FLYER_INK = dict(h=('ab_fur', 1.6), i=('ab_fur', 3.6), g=('ab_fur', 3.0), s=('ab_skin', 7.2), e=('ab_fur', 2.6), c=('ab_denim', 6.4), d=('ab_denim', 4.4), t=('ab_steel', 4.6), q=('ab_steel', 3.0), u=('ab_fur', 3.0))


def thin(points):
    """Pixels of a line through dense points: one clean run, each pixel touching the next by a side or a corner only."""
    run = []
    for x, y in points:
        c = (math.floor(x + 0.5), math.floor(y + 0.5))
        if not run or run[-1] != c:
            run.append(c)
    out = []
    for c in run:
        while len(out) > 1 and max(abs(out[-2][0] - c[0]), abs(out[-2][1] - c[1])) <= 1:
            out.pop()
        out.append(c)
    return out


def string(T, hand, knot, sag):
    """The taut line: one curve from the hands to the keel that hangs a little below straight."""
    a, b = np.array(hand, float), np.array(knot, float)
    c = (a + b) / 2 + np.array(sag)
    t = np.linspace(0, 1, 400)[:, None]
    for x, y in thin((1 - t) ** 2 * a + 2 * t * (1 - t) * c + t ** 2 * b)[1:-1]:
        T.dot(x, y, 'ab_white', 7.4)


def tail(T, at, long, fall, p, size):
    """The tail: a 1 px ribbon streaming downwind from `at`, rippling as the pose goes on, in lengths of red and yellow."""
    t = np.linspace(0, 1, 200)
    x = at[0] + long[0] * t
    y = at[1] + long[1] * t + fall * t ** 2
    side = size * np.sin(2 * math.pi * (1.5 * t - p / 8.0)) * t ** 0.6
    along_ = math.hypot(*long)
    x, y = x - side * long[1] / along_, y + side * long[0] / along_
    for i, (a, b) in enumerate(thin(zip(x, y))):
        T.dot(a, b, *(('ab_red', 5.4) if i // 3 % 2 == 0 else ('ab_yellow', 7.0)))


# ---- near grass

def stems(T, plants, p, top, view):
    """Near plants, by hand: (foot column, foot row, height, rest lean, seed head or not, tone). Each bends in three steps with the wave passing its foot."""
    for x, foot, tall, lean, head, tone in plants:
        w = float(wind(np.array(float(x)), np.array(float(min(foot, N - 1))), top, p, view))
        force = float(strong(np.array(w)))
        bend = lean + math.floor(2.99 * force * math.exp(-((w % 1.0) / 0.5) ** 2))
        pts = [(x + bend * (t / 20) ** 1.7, foot - tall * (t / 20) ** (1 + 0.05 * bend) + 0.12 * bend * (t / 20) ** 3) for t in range(21)]
        run = thin(pts)
        for i, (a, b) in enumerate(run):
            T.dot(a, b, 'ab_waterton_grass', tone + 3.5 * i / len(run))
        if head:
            a, b = run[-1]
            for i, (dx, dy) in enumerate(((0, 0), (1, 0), (1, -1), (2, 0), (2, -1), (3, 0))[:head]):
                T.dot(a + dx, b + dy, 'ab_waterton_grass', 8.6 if i % 2 == 0 else 7.0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (8, 2.2), (14, 4.2), (20, 6.0)],
        clouds=((2, 4, 15, 8.6), (3, -1, 25, 9.4), (4, 9, 21, 6.4), (7, 15, 27, 8.6), (8, 19, 35, 7.4), (0, 24, 38, 8.0), (1, 30, 41, 6.4)),
        foot=30,
        mountains=(
            dict(outline=((14, 30), (21, 19), (25, 15), (28, 12.4), (30.6, 11.4), (34, 13), (38, 16.6), (42, 18), (46, 18.6), (54, 25), (60, 30)), start=3, seed=3, skirt=((20, 26), (27, 27.6), (33, 25), (40, 28), (48, 27), (62, 28)),
                 faces=((None, 5.4, 0.10), (((31, 10), (30.6, 16), (33.6, 21), (32, 31), (64, 31), (46, 16)), 3.2, 0.22), (((20, 20), (26, 14), (27, 20), (25.6, 31), (12, 31)), 6.2, -0.16), (((38, 15), (48, 17), (49, 24), (50, 31), (38, 31), (40, 23)), 4.8, 0.0)),
                 snow=(((26, 15), (23, 20), 8.0), ((34, 15), (36, 20), 5.4))),
            dict(outline=((38, 30), (45, 22), (50, 18.6), (53, 16), (56, 15.4), (60, 17.6), (64, 18.6), (68, 22)), start=9, seed=8, skirt=((40, 28), (47, 26), (54, 28), (64, 25.6)),
                 faces=((None, 5.6, 0.08), (((56, 14), (55, 19), (58, 24), (56.6, 31), (70, 31), (66, 16)), 3.2, 0.2), (((61, 17), (66, 18), (66, 31), (62, 31), (62.6, 24)), 5.0, 0.0)), snow=()),
            dict(outline=((-12, 24), (-4, 14), (0, 11), (4, 8), (7, 7), (10, 8.4), (14, 12), (18, 14), (23, 18), (32, 30)), start=0, seed=5, skirt=((0, 24), (6, 27), (13, 24.6), (19, 27.6), (25, 26.6), (33, 28)),
                 faces=((None, 5.4, 0.06), (((7, 5), (7.4, 10), (10.6, 15), (9, 21), (12, 31), (34, 31), (18, 12)), 3.2, 0.2), (((-6, 14), (1, 10.6), (2.4, 16), (1, 22), (3.4, 31), (-6, 31)), 6.4, -0.14), (((14, 11.6), (18, 14), (20.4, 20), (19, 31), (14, 31), (15.4, 21)), 5.0, 0.04)),
                 snow=(((4, 10), (2, 17), 8.2), ((11, 12), (14, 19), 5.4))),
        ),
        lake=(31, 35, 24), bank=((24, 31), (30, 36)),
        caps=((38, 33, 'mid', 1), (41, 35, 'long', 27), (47, 32, 'dash', 14), (52, 34, 'mid', 30), (59, 32, 'dash', 28), (38, 32, 'dot', 19), (45, 34, 'short', 9), (57, 35, 'long', 18), (39, 34, 'short', 12), (50, 33, 'dash', 23), (58, 34, 'mid', 6)),
        view=dict(far=0.42, lens=0.30, skew=62.0, start=4.1, base=5.0),
        flyer=(6, 57),
        kite=((42, 2, 'fly'), (6, 4)),
        sag=(2.4, 2.4), tail=((15, 5), 3.0, 1.5),
        stems=((1, 65, 12, 4, 5, 4.6), (4, 66, 9, 3, 0, 4.0), (27, 66, 11, 4, 4, 4.6), (31, 67, 15, 5, 5, 4.8), (35, 66, 9, 4, 0, 4.0), (47, 66, 10, 4, 4, 4.4), (50, 67, 16, 5, 6, 5.0), (55, 66, 11, 4, 4, 4.4), (61, 67, 13, 4, 0, 4.4)),
        tufts=((11, 58), (14, 58), (17, 58), (20, 58)),
    ),
}
PLAN[False] = dict(PLAN[True],
    sky=[(0, 1.4), (4, 2.0), (22, 2.5), (28, 4.0), (35, 6.0)],
    clouds=((1, -1, 12, 8.6), (2, 3, 14, 7.0), (2, 40, 52, 8.6), (1, 34, 47, 7.0), (25, 24, 41, 7.4), (26, 30, 47, 8.6)),
    foot=40,
    mountains=(
        dict(outline=((12, 40), (20, 32), (25, 29), (28, 27.6), (30, 27.6), (34, 29.6), (38, 31.6), (44, 33), (50, 40)), start=3, seed=3, skirt=((14, 37), (24, 38.4), (32, 36.6), (40, 38.4), (50, 38)),
             faces=((None, 5.4, 0.10), (((29.4, 26), (29, 31), (31.6, 35), (30.6, 41), (52, 41), (44, 31)), 3.2, 0.2), (((36, 30), (41, 32), (40.6, 36), (42, 41), (36, 41), (37, 35)), 5.0, 0.0)), snow=(((25, 30), (23, 35), 8.0),)),
        dict(outline=((34, 40), (42, 33), (47, 30.6), (50, 29.6), (54, 31), (58, 32.6), (62, 33), (68, 36)), start=9, seed=8, skirt=((36, 38.4), (46, 37), (54, 38.4), (64, 36.6)),
             faces=((None, 5.6, 0.08), (((50.4, 28), (50, 33), (52.4, 36), (51.6, 41), (70, 41), (66, 32)), 3.2, 0.16), (((57, 32), (64, 32.4), (66, 41), (57, 41), (58.4, 36)), 5.0, 0.0)), snow=()),
        dict(outline=((-12, 28), (-4, 17), (0, 13), (3, 11), (5, 10.6), (7.6, 13), (10.6, 17.6), (13, 20.6), (16, 26), (21, 32.6), (30, 40)), start=0, seed=5, skirt=((0, 33), (5, 36.4), (11, 34), (17, 37.4), (30, 38.6)),
             faces=((None, 5.4, 0.06), (((5, 8), (5.2, 14), (8.4, 20), (7, 28), (10, 41), (34, 41), (12, 14)), 3.2, 0.2), (((-6, 18), (0, 12), (1.4, 20), (0.4, 28), (3, 41), (-6, 41)), 6.4, -0.14), (((10.8, 17), (13.4, 20.6), (16, 26), (18, 41), (13, 41), (13.6, 29)), 5.0, 0.04)),
             snow=(((3, 14), (0, 22), 8.2), ((8, 17), (11, 26), 5.4))),
    ),
    lake=(41, 44, 27), bank=((27, 41), (32, 45)),
    caps=((34, 42, 'dash', 1), (35, 44, 'mid', 28), (53, 42, 'dash', 14), (56, 44, 'mid', 30), (33, 43, 'short', 19), (54, 43, 'short', 9), (59, 43, 'dash', 5), (36, 43, 'short', 11), (58, 44, 'mid', 21)),
    view=dict(far=0.5, lens=0.34, skew=52.0, start=58.5, base=5.0),
    flyer=(29, 60),
    kite=((55, 9, 'fly'), (6, 4)),
    sag=(9.0, 3.0), tail=((3, 11), 0.0, 1.1),
    stems=((2, 66, 11, 4, 5, 4.6), (6, 66, 8, 3, 0, 4.0), (14, 67, 13, 5, 5, 4.8), (18, 66, 8, 4, 4, 4.2), (48, 66, 10, 4, 4, 4.6), (52, 67, 13, 5, 5, 4.8), (57, 66, 8, 3, 0, 4.2)),
    tufts=((33, 61), (36, 61), (39, 61)),
)

# The kite's round, pose by pose: columns and rows from its resting place, and its drawing. It ends where it began.
ROUND = {
    True: (((0, 0, 'fly'),) * 5 + ((1, -1, 'fly'), (2, -1, 'surge'), (3, -1, 'surge'), (4, 0, 'surge'), (5, 0, 'surge'), (6, 1, 'over'), (7, 2, 'over'), (7, 4, 'over'), (6, 6, 'over'), (5, 8, 'dip'), (4, 9, 'dip'), (3, 10, 'dip'), (2, 10, 'dip'),
            (1, 9, 'climb'), (0, 8, 'climb'), (-1, 6, 'climb'), (-2, 5, 'climb'), (-2, 3, 'climb'), (-1, 2, 'climb'), (-1, 1, 'fly'), (0, 1, 'fly')) + ((0, 0, 'fly'),) * 6),
    False: (((0, 0, 'fly'),) * 5 + ((0, -1, 'fly'), (0, -2, 'surge'), (0, -3, 'surge'), (0, -4, 'surge'), (0, -4, 'surge'), (0, -3, 'over'), (0, -1, 'over'), (0, 1, 'over'), (0, 3, 'over'), (0, 6, 'dip'), (0, 7, 'dip'), (0, 8, 'dip'), (0, 8, 'dip'),
             (0, 6, 'climb'), (0, 5, 'climb'), (0, 4, 'climb'), (0, 3, 'climb'), (0, 2, 'climb'), (0, 1, 'climb'), (0, 1, 'fly'), (0, 0, 'fly')) + ((0, 0, 'fly'),) * 6),
}
STANCE = ('lean',) * 7 + ('pull',) * 7 + ('lean',) * 1 + ('stand',) * 4 + ('lean',) * 13  # the flyer's drawing, pose by pose

_STILL = {}


def still(art):
    """What never changes: sky, clouds and mountains."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        streaks(T, P['clouds'])
        for q in P['mountains']:
            mountain(T, foot=P['foot'], **q)
        uncross(T)
        _STILL[art] = T
    S, T = _STILL[art], Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    return T


def scene(art, p=0, only=None):
    P = PLAN[art]
    T = still(art)
    top, foot, left = P['lake']
    lake(T, top, foot, left, P['caps'], p)
    (xa, ya), (xb, yb) = P['bank']
    field = (YY > foot) | ((YY >= top) & (XX < np.floor(xa + (xb - xa) * (YY - ya) / (yb - ya) + 0.5)))
    grass(T, field, top, p, P['view'])
    stance = STANCE[p]
    x, y = P['flyer']
    rows = FLYER[art][stance]
    hand = (x + HANDS[art][stance][0], y - len(rows) + 1 + HANDS[art][stance][1])
    kx, ky, _ = P['kite'][0]
    dx, dy, pose = ROUND[art][p]
    kx, ky = kx + dx, ky + dy
    knot, end = KNOT[art][pose]
    string(T, hand, (kx + knot[0], ky + knot[1]), P['sag'])
    tail(T, (kx + end[0], ky + end[1]), *P['tail'][:2], p, P['tail'][2])
    rows_ = KITE[art][pose]
    for i, j in ((5, 1), (6, 1), (8, 1), (9, 1), (10, 2), (11, 1), (12, 2), (14, 2)) if art else ((4, 1), (5, 1), (7, 1), (8, 2), (9, 1)):
        T.dot(x + i, y + j, 'ab_waterton_grass', 2.4)
    T.sprite(rows_, kx, ky + len(rows_) - 1, KITE_INK)
    T.sprite(rows, x, y, FLYER_INK)
    for i, (a, b) in enumerate(P['tufts']):
        for j in range(3 if art else 2):
            T.dot(a + j, b - j, 'ab_waterton_grass', 4.0 + 1.2 * j)
    stems(T, P['stems'], p, top, P['view'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'windy prairie')


if __name__ == '__main__':
    skies = {'windy day': [(y, pk.shade('ab_day', s)) for y, s in PLAN[False]['sky'][:4]]}
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ab_day', i / 10))) for t in TEXT for i in range(19, 101)) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
