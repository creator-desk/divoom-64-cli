"""isle-royale-moose: a bull moose swims between rocky islets at dawn in a harbour of Isle Royale, Lake Superior, on a 64x64 LED panel.

The picture. From a low rock on the shore, over a long narrow harbour. The island's ridges run side by side, so its islets lie in ranks: two near ones frame the water, low backs of bare basalt with rust-orange lichen that slope down into
the lake, under ragged dark spruces; behind lie a longer islet and the wooded shore, then a far blue ridge and the open horizon of Superior under the first light. A moose swims across the middle: head, velvet antlers and the hump of the
shoulder above the water, a long V behind it. Across the harbour a small yellow high-wing plane lies on its floats at the end of a wooden dock where one person in a life vest stands. Threads of mist hang over the still rose water.

Sizes. The eye is 3.3 m above the water; the moose, about 10 m away, is 6.4 px to the metre, and plane, person and dock, some 27 m away, about 2.4.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The moose comes out from behind the right islet, swims steadily to the left at 2 px a pose, twice pricks up its ears and goes behind the left islet. Its wake
spreads to the dock, lifts the plane a pixel twice and rings the posts. While the water is empty a gull crosses the sky (art only); then the moose comes out on the right again. Its lap is 64 px, the panel's width, so the loop closes
exactly and there is never a second one. The mist drifts 2 or 3 px and back.

The face. The horizon lies nine rows lower, under plain lilac sky; nothing at x 10-54 above row 28 changes.

The light comes from low on the left of the gap. Helpers and the mi_ ramps without `royale` are the Michigan opener's (sleeping_dunes_overlook.py).

Drawn here: SPRUCES and tree (five spruces by hand), filled (closes specks between boughs), ROCKS, harbour (still dawn water), image (trees turned over in it), MOOSE, wake, PLANE, dock."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'isle-royale-moose'
FRAMES, SPEED = 48, 200
META = {"title": "Isle Royale", "category": "nature",
        "description": "A bull moose swims across a quiet harbour of Isle Royale at dawn, from one spruce islet to the next, and its wake rocks a small seaplane at the dock. "
                       "#michigan #moose #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
SAFE = {'mi_royale_sky': 3.4}         # the lowest step of the sky behind the text

# Ramps: shadow .. full light, 11 steps (0-10). The first ones are the opener's (sleeping_dunes_overlook.py); mi_royale_* are this picture's own.
pk.register_ramps({
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # dawn over the lake, deeper than mi_dawn: blue violet (0-1), lilac (2-3), orchid rose (4-5), rose coral (6-7), peach (8), pale gold (9-10)
    'mi_royale_sky': pk.make_ramp(['#4E5AB6', '#8A7ECE', '#D094C6', '#F8A4A6', '#FFC48E', '#FFE8B4']),
    # the same light in still water: ink blue (0-1), violet blue (2-3), lilac (4-5), orchid (6-7), rose (8), peach (9-10)
    'mi_royale_water': pk.make_ramp(['#141C4A', '#323E7E', '#6A66AC', '#AE86C0', '#EEA6B0', '#FFD2A4']),
    # bare basalt: ink violet (0-1), slate violet (2-3), mauve grey (4-5), rose grey (6-7), dawn light (8-10)
    'mi_royale_rock': pk.make_ramp(['#1C1A3E', '#423A64', '#746284', '#AC8C98', '#E6BCA6', '#FFE6C4']),
    # far wooded ridges in haze: blue (0-2), violet (3-5), lilac rose (6-8), peach (9-10)
    'mi_royale_haze': pk.make_ramp(['#24346A', '#48568E', '#7A7AB4', '#B294C4', '#E6AEC0', '#FFD0B4']),
    # threads of mist: violet (0-2), lilac (3-5), rose pearl (6-8), cream (9-10)
    'mi_royale_mist': pk.make_ramp(['#6C6CB0', '#9C90CC', '#CAB0D8', '#F0C8D0', '#FFE0CC', '#FFF4E0']),
    # the moose, wet coat and velvet antlers: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), lit edge (8-10)
    'mi_royale_moose': pk.make_ramp(['#1A1230', '#3A2236', '#664038', '#9C6A48', '#DCA474', '#FFE0B0']),
})
FINE = ('mi_royale_sky',)             # the ramp laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- spruce, rock and water

# northern spruces by hand: l a bough tip toward the glow, m its needles, d the heart, k the side turned away. Boughs droop, the two sides never level with each other, sky between their tips
SPRUCES = {
    7: ['..d..', '..d..', '.ld..', '..dk.', '.ldk.', 'l.mdk', '.lmk.'],
    10: ['...d...', '...d...', '..ld...', '...dk..', '..ldk..', '.l.d.k.', '..lmdk.', '.lmdk..', 'l.mdkk.', '.lmmdkk'],
    14: ['....d....', '....d....', '...ld....', '....dk...', '...ld.k..', '..l.dk...', '...lmdk..', '..lmd.kk.', '.l.mdk...', '..lmmdk..', '.lm.ddkk.', 'l..mdkk.k', '.llmmdkk.', 'lmmmddkkk'],
    19: ['.....d.....', '.....d.....', '....ld.....', '.....dk....', '....ldk....', '...l.d.k...', '....lmdk...', '...lmdk....', '..l.mdkk...', '....mmd.kk.', '..llmddk...', '.l..mmdkk..', '...lmmdk.k.', '.llmm.dkk..',
         'l..lmmddkk.', '..lmmmdk..k', '.lmm.mddkk.', 'l.llmmddkkk', '.lmmmmddkk.'],
    26: ['......d......', '......d......', '.....ld......', '......d......', '.....ldk.....', '....l.dk.....', '.....ld.k....', '....lmdk.....', '...l.mdkk....', '.....mmd.k...', '...llmdkk....', '..l..mmdkk...', '....lmmd..k..', '..llmmddkk...',
         '.l..lmmdkkk..', '...lmm.ddk.k.', '..lmmmmddkk..', 'll..lmmdd.kk.', '...llmmddkk..', '.llmmm.ddkkk.', 'l..lmmmddk..k', '..lmmmmdddkk.', '.lmm.mmddkkk.', 'l.llmmmddk.kk', '.lmmmmmdddkk.', 'llmm.mmddkkkk'],
}


def tree(T, x, foot, tall, light=0.0, ramp='mi_spruce', turned=False):
    """A northern spruce of SPRUCES about the column x; turned: the other way round, still lit on the left."""
    rows = SPRUCES[tall]
    if turned:
        rows = [r[::-1].translate(str.maketrans('lmk', 'kkl')) for r in rows]
    T.sprite(rows, x - len(rows[0]) // 2, foot, {'l': (ramp, 3.6 + light), 'm': (ramp, 2.2 + light), 'd': (ramp, 1.2 + light), 'k': (ramp, 0.5 + light)})


def wood(T, x0, x1, foot, tops, seed=1, ramp='mi_spruce', light=0.0, base=0.8, fuzz=1.6):
    """The dark mass of a spruce wood under its spires, from the line `tops` (column, row) down to the row `foot`."""
    top = np.interp(XX, *zip(*tops)) + fuzz * (vn(XX, 0 * XX, 1.4, seed) - 0.5) * 2
    on = (XX >= x0) & (XX <= x1) & (YY >= np.round(top)) & (YY <= foot)
    T.put(on, ramp, whole(base + light + 0.9 * (vn(XX, YY, 2.4, seed + 3) > 0.62) + 0.5 * (YY < top + 2), 2))


# bare basalt, its back sloping down into the water as the island's ridges do: j .. s are steps 0 .. 9 of the rock ramp, O a crust of orange lichen
ROCKS = {
    'far': ['ppppoppp................',
            'nopponnqppqpp...........',
            'mmnOOnmnnonoppqq........',
            'lmlmmllmmmlmnnonpqq.....',
            'kkklkkkkkklkkkklklmopp..'],
    'left': ['ppoppp............',
             'oonppopqp.........',
             'nmnoOnnppqpp......',
             'mmlmOOmmnoonpqp...',
             'lmlllmllmmnmnnopq.',
             'kkkkklkkkkklkkklmp'],
    'right': ['..........ppqppopp',
              '......pqpponoonnoo',
              '....qponnmmnOmmnnm',
              '..qpnmmlmmlOOmmlml',
              '.pnmllkllllkllllll',
              'mlkkkkkkkkkkkkkkkk'],
}


def rock(T, kind, x, foot, light=0.0):
    T.sprite(ROCKS[kind], x, foot, inks('mi_royale_rock', light, O=('mi_butter', 2.6 + light)))


def filled(T, rounds=2):
    """Close the lone specks of sky or water between boughs: a pixel with three or more spruce neighbours becomes spruce."""
    n = T.index('mi_spruce')
    for _ in range(rounds):
        on = np.pad(T.name == n, 1)
        near = on[:-2, 1:-1].astype(int) + on[2:, 1:-1] + on[1:-1, :-2] + on[1:-1, 2:]
        T.put((near >= 3) & (T.step < 0), 'mi_spruce', 1.2)


def harbour(T, top, bands, p=0, ramp='mi_royale_water', seed=4):
    """Still water that holds the dawn: bands of (row, step), their edges broken into long level pieces."""
    r = YY + 2.2 * (vn(XX / 7.0, YY * 1.0, 1.0, seed) - 0.5) * np.clip((YY - top) / 8, 0.1, 1)
    s = np.interp(r, [a for a, _ in bands], [b for _, b in bands])
    T.put(YY >= top, ramp, whole(s, 2))


def image(T, src, line_, deep, squash, low, high, fade, seed=3, on=None, ramp='mi_royale_water'):
    """Dark trees turned over in still water about the row line_: a source painting (Tones) read upside down, on the water's own ramp from `low` to `high`, rows slipped in pairs, its end worn into level pieces."""
    tone = np.full((N, N), -1.0)
    for d in range(1, deep):
        y, up, u = line_ + d, line_ - int(round(d * squash)), d / deep
        if not (0 <= y < N and up >= 0):
            continue
        slip = int(round((0.6 + 1.6 * u) * (float(_hash(float(d // 2), 5.0, seed)) - 0.5) * 2))
        for x in range(N):
            c = x + slip
            if 0 <= c < N and src.step[up, c] >= 0 and (on is None or on[y, x]):
                if float(vn(x / 5.0, d * 1.0, 1.0, seed)) >= (u - fade) / (1 - fade) * 0.9:
                    tone[y, x] = whole(low + (high - low) * min(1, src.step[up, c] / 6), 2)
    for _ in range(2):                                                  # no loose scraps
        q = np.pad(tone >= 0, 1)
        tone[q[1:-1, :-2].astype(int) + q[1:-1, 2:] + q[:-2, 1:-1] < 2] = -1
    T.put(tone >= 0, ramp, tone)


# ---- the moose

# the moose from its side, swimming to the left, the last row at the waterline: j .. s are steps 0 .. 9 of its ramp. The near antler (a), a broad palm in velvet, has a lit upper edge (R, r) and points of unlike height; the far one
# is darker and shorter. A long drooping nose, one eye, an ear laid back, and behind a dip in the water the hump of the shoulder
MOOSE = ['..........R..R.',
         '......r.R.ra.rr',
         '.r..r.rRaaraaaa',
         '.ll.ll.aaaaaaa.',
         '..lllll.aaaa...',
         '...llll.l......',
         '...onmlkkEE....',
         '..onmjlkkkE....',
         '.onmmlkkkk.....',
         'onnmllkkkk..kk.',
         'onml.kkkk.kkkkk',
         'nm..jjjjjjjjjjj']
EAR_UP = {5: '...llll.k.E....', 6: '...onmlkkEE....', 7: '..onmjlkkk.....'}     # the same rows with the ear pricked up


def moose(T, x, wl, pricked=False):
    rows = [EAR_UP.get(j, r) if pricked else r for j, r in enumerate(MOOSE)]
    T.sprite(rows, x, wl, inks('mi_royale_moose', R=('mi_royale_moose', 8.0), r=('mi_royale_moose', 6.0), E=('mi_royale_moose', 4.4), a=('mi_royale_moose', 4.4)))


def wake(T, x, wl):
    """The long V behind the moose, whose nose is at column x: the near arm falls one row in 7 columns, the far arm rises one in 9; each is a pale crest over a dark trough, broken here and there, fading with distance. Between them the
    water it has just left lies in short level pieces."""
    def mark(a, b, up):
        if 0 <= a < N and 0 <= b < N and T.names[T.name[b, a]] == 'mi_royale_water':
            T.dot(a, b, 'mi_royale_water', whole(np.clip(T.step[b, a] + up, 0.6, 9.4), 2))
    for i in range(36):
        k = 1 - max(0, i - 8) / 30
        if i % 11 != 8:
            mark(x + 4 + i, wl + 1 + i // 7, 2.2 * k)
            mark(x + 5 + i, wl + 2 + i // 7, -1.6 * k)
    for i in range(30):
        k = 1 - max(0, i - 6) / 26
        if i % 10 != 7:
            mark(x + 15 + i, wl - 1 - i // 9, 1.8 * k)
            mark(x + 16 + i, wl - i // 9, -1.8 * k)
    for a, b, long in ((16, 1, 4), (22, 1, 3), (24, 2, 5), (31, 2, 4)):
        for i in range(long):
            mark(x + a + i, wl + b, -1.0)
    for i in range(4):                                                  # the water pushed up round the nose
        mark(x - 1 + i, wl + 1, 2.4)


# ---- gull

GULL = {0: ['gg...gg', '..gWg..', '...WW..'], 1: ['..g....', '..gg.gg', '..WWg..', '...WW..'], 2: ['.......', '.ggWgg.', 'g..WW.g']}


# ---- the seaplane, the dock and the person on it

# a small high-wing plane on two floats, its nose to the left: W wing, w its underside, Y body, y its shade, d glass, s strut, P float, p float in shade, B the still blade
PLANE = ['...................YY.',
         '..................YYY.',
         '.WWWWWWWWWWWWW....YYY.',
         '..wwwwwwwwwwwww..YYYY.',
         '...dddYddYdsYYY..YYy..',
         'B.dddYYddYsYYYYYYYYYWW',
         'BYYYYYYYYYYYYYYYYYyy..',
         'b.yyyyyyyyyyyyyyy.....',
         '....s..yy..s..........',
         '.....s....s...........',
         'PPPPPPPPPPPPPPPPP.....',
         '.pppppppppppppp.......']
PLANE_INK = dict(W=('mi_white', 8.0), w=('mi_white', 3.6), Y=('mi_butter', 6.0), y=('mi_butter', 3.4), d=('mi_ink', 4.6), s=('mi_white', 4.4), P=('mi_white', 7.0), p=('mi_white', 3.0), B=('mi_white', 6.0), b=('mi_white', 4.6))
PERSON = ['.h.', '.k.', 'vvc', 'vvc', '.tq', '.tq']
PERSON_INK = dict(h=('mi_fur', 2.0), k=('mi_skin', 7.0), v=('mi_coral', 5.6), c=('mi_denim', 4.6), t=('mi_denim', 2.4), q=('mi_denim', 1.6))


def plane(T, x, wl, dy=0):
    T.sprite(PLANE, x, wl + dy, PLANE_INK)


def dock(T, x0, x1, deck, posts, wl):
    for x in range(x0, x1 + 1):
        T.dot(x, deck, 'mi_wood', 8.0)
        T.dot(x, deck + 1, 'mi_wood', 3.4)
    for x in posts:
        for y in range(deck + 2, wl + 1):
            T.dot(x, y, 'mi_wood', 4.6)


# ---- the picture

# trees: (column, foot, height, turned round), the far ones first; wood: the dark mass under them, (first column, last, foot, its top line). mist: (column, row, length, step, how far it drifts)
PLAN = {
    True: dict(H=22, sky=[(0, 1.0), (5, 2.25), (11, 4.0), (16, 6.0), (19, 7.75), (21, 9.0)], glow=(24, 22, 15, 1.3, 0.6),
               bands=[(22, 6.0), (23.4, 6.4), (25, 8.0), (28, 8.2), (33, 7.5), (46, 7.0), (50, 5.2), (55, 3.6), (63, 2.0)],
               ridge=[(27, 22.2), (30, 20.6), (34, 19.4), (38, 19), (43, 19.6), (50, 18.4)],
               haze=((33, 26, 7, 0), (38, 27, 10, 0), (44, 27, 14, 1), (51, 27, 19, 0)),
               far=((0, 18, 25, [(0, 19), (6, 19), (13, 21), (18, 24)]), ((5, 25, 14, 0), (14, 25, 10, 1), (0, 25, 19, 1), (19, 25, 7, 0), (9, 25, 19, 0))),
               shore=((36, 63, 28, [(36, 26), (42, 24), (50, 21), (63, 19)]), ((37, 28, 7, 0), (53, 28, 14, 1), (60, 28, 14, 0), (42, 28, 14, 1), (47, 28, 19, 0), (64, 28, 26, 1), (57, 28, 26, 0))),
               left=((0, 14, 51, [(0, 39), (8, 38), (12, 40), (14, 47)]), ((4, 50, 14, 1), (0, 50, 19, 0), (12, 54, 19, 0), (7, 57, 26, 1))),
               right=((53, 63, 52, [(53, 47), (56, 46), (63, 43)]), ((60, 52, 14, 0), (64, 52, 26, 1), (56, 52, 14, 1))),
               farrock=(0, 28), leftrock=(0, 54), rightrock=(46, 55),
               plane=(33, 31), dock=(52, 63, 28, (54, 58, 62), 31), person=(58, 27), lane=47,
               mist=((18, 24, 12, 5.0, 3), (25, 25, 14, 6.4, 3), (15, 26, 11, 7.0, -2), (2, 30, 13, 5.4, 2), (12, 31, 17, 6.6, 2), (40, 33, 12, 4.4, -3), (50, 34, 14, 5.4, -3))),
}
PLAN[False] = dict(
    H=31, sky=[(0, 3.5), (12, 3.75), (22, 4.5), (26, 6.5), (29, 8.5), (30, 9.25)], glow=(24, 31, 14, 1.0, 0.35),
    bands=[(31, 6.0), (32.4, 6.4), (34, 8.0), (38, 8.0), (42, 7.4), (53, 6.8), (57, 4.8), (63, 2.6)],
    ridge=[(27, 31.2), (30, 29.6), (34, 28.6), (38, 28.2), (43, 28.4), (50, 28)],
    haze=((33, 35, 7, 0), (38, 36, 7, 1), (44, 36, 10, 1)),
    far=((0, 18, 34, [(0, 28), (6, 28), (13, 30), (18, 33)]), ((5, 34, 14, 0), (14, 34, 7, 1), (0, 34, 19, 1), (19, 34, 7, 0), (8, 34, 19, 0), (11, 34, 10, 0))),
    shore=((36, 63, 37, [(36, 35), (42, 33), (50, 31), (63, 27)]), ((37, 37, 7, 0), (53, 37, 14, 1), (42, 37, 7, 1), (50, 37, 10, 0), (64, 37, 26, 1), (59, 37, 26, 0))),
    left=((0, 14, 57, [(0, 45), (8, 44), (12, 46), (14, 53)]), ((4, 56, 14, 1), (0, 56, 19, 0), (12, 60, 19, 0), (7, 63, 26, 1))),
    right=((53, 63, 58, [(53, 53), (56, 52), (63, 49)]), ((60, 58, 14, 0), (64, 58, 19, 1), (56, 58, 14, 1))),
    farrock=(0, 37), leftrock=(0, 60), rightrock=(46, 61), plane=(33, 40), dock=(52, 63, 37, (54, 58, 62), 40), person=(58, 36), lane=53,
    mist=((18, 33, 12, 5.0, 3), (25, 34, 14, 6.4, 3), (15, 35, 11, 7.0, -2), (2, 39, 13, 5.4, 2), (12, 40, 17, 6.6, 2), (40, 42, 12, 4.4, -3), (50, 43, 14, 5.4, -3)))


# the near islets' dark images as level pieces laid by hand: (column from the rock's first, rows below its foot, length, step)
IMAGE = {'left': ((0, 1, 16, 1.0), (0, 2, 6, 1.5), (8, 2, 7, 1.0), (2, 3, 11, 1.0), (0, 4, 4, 1.5), (7, 4, 8, 1.5), (3, 5, 5, 1.5), (9, 6, 5, 1.5), (1, 7, 4, 1.5)),
         'right': ((2, 1, 16, 1.0), (6, 2, 5, 1.5), (12, 2, 6, 1.0), (4, 3, 10, 1.0), (9, 4, 9, 1.5), (5, 5, 5, 1.5), (13, 6, 5, 1.5), (8, 7, 4, 1.5))}


def grove(woods, light=0.0, foot=N):
    """A painting of one islet's wood alone, down to the row `foot`."""
    A = Tones()
    (x0, x1, foot, tops), trees = woods
    wood(A, x0, x1, foot, tops, x0 + 3, light=light, fuzz=1)
    for x, f, tall, turned in trees:
        tree(A, x, f, tall, light, turned=turned)
    filled(A)
    A.step[YY > foot] = -1                                              # the rock hides the rest
    return A


def still(art):
    """Everything that never moves, behind the moose."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'], 'mi_royale_sky')
    harbour(T, P['H'], P['bands'])
    top = np.interp(XX, *zip(*P['ridge'])) + 1.1 * (vn(XX, 0 * XX, 3.2, 3) - 0.5)
    T.put((XX >= P['ridge'][0][0]) & (YY >= np.round(top)) & (YY <= P['H']), 'mi_royale_haze', whole(3.8 + 1.0 * (YY > top + 1.5), 1))
    L, R = grove(P['far'], 0.2), grove(P['shore'])
    image(T, L, P['far'][0][2] + 2, 12, 1.2, 1.6, 4.2, 0.35, 3)
    image(T, R, P['shore'][0][2] + 1, 13, 1.5, 1.4, 4.0, 0.25, 21)
    over(T, L)
    over(T, R)
    rock(T, 'far', *P['farrock'])
    dock(T, *P['dock'])
    T.sprite(PERSON, *P['person'], PERSON_INK)
    return T


def near(art):
    """The two islets in front of the moose, and their images."""
    P = PLAN[art]
    T = Tones()
    for side in ('left', 'right'):
        x0, foot = P[side + 'rock']
        for x, down, long, s in IMAGE[side]:
            for i in range(long):
                T.dot(x0 + x + i, foot + down, 'mi_royale_water', s)
        over(T, grove(P[side], -0.3, foot - 2))
        rock(T, side, x0, foot, -0.4)
    return T


def swing(p, late=0.0):
    return math.sin(2 * math.pi * (p - late) / BEATS)


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art), near(art)
    T = Tones()
    over(T, _STILL[art][0])
    W = P['lane']
    px, pw = P['plane']
    # the swell the moose leaves spreads over to the plane and dies among the posts
    if 1 <= p <= 9:
        y = int(round(W - 4 - (W - 4 - pw - 2) * (p - 1) / 8))
        for x, long, off in ((22, 5, 0), (29, 8, 0), (39, 6, -1), (47, 5, -1)):
            for i in range(long):
                if T.names[T.name[y + off, x + i]] == 'mi_royale_water':
                    T.dot(x + i, y + off, 'mi_royale_water', whole(T.step[y + off, x + i] + (1.4 if T.step[y + off, x + i] < 6 else 1.0), 2))
    for x, y, long, s, far in P['mist']:
        a = x + int(round(far * swing(p, y * 3)))
        for i in range(long):
            if 0 <= a + i < N and T.names[T.name[y, a + i]] in ('mi_royale_water', 'mi_royale_haze'):
                end = min(i, long - 1 - i)
                dark = T.step[y, a + i] < 5 and T.names[T.name[y, a + i]] == 'mi_royale_water'
                T.dot(a + i, y, 'mi_royale_mist', (min(s, 1.6 + 0.8 * end) if dark else s - (0.5 if end > 1 else 1.0)))
    if 11 <= p <= 17:                                                   # rings at the posts
        wide = 1 + (p - 11) // 2
        for x in P['dock'][3]:
            for i in range(-wide, wide + 1):
                T.dot(x + i, pw + 1 + (p > 13), 'mi_royale_water', 5.4 - 0.4 * (p - 11))
    plane(T, px, pw, -1 if p in (9, 10, 13, 14) else 0)
    x = (24 - 2 * p + 8) % 64 - 8
    for a in (x - 64, x):
        wake(T, a, W)
    M = Tones()
    moose(M, x, W, p in (3, 4, 5, 6, 26, 27, 28, 29))
    if ((M.step >= 0) & (_STILL[art][1].step < 0)).sum() >= 8:          # behind an islet it is drawn only while enough of it is clear
        over(T, M)
    if art and 10 <= p <= 26:
        u = p - 10
        G = Tones()                                                     # it comes out from behind the spruces
        G.sprite(GULL[(0, 1, 0, 2)[u // 2 % 4]], 58 - 4 * u, 8 - int(round(2 * math.sin(u / 5))), dict(g=('mi_white', 5.0), W=('mi_white', 8.6)))
        over(T, G, T.name == T.index('mi_royale_sky'))
    over(T, _STILL[art][1])
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    for n, low in SAFE.items():
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 20))) for t in TEXT for i in range(round(low * 20), 201)) >= 4.55
    skies = {'dawn': [(y, pk.shade('mi_royale_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
