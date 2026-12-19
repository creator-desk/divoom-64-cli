"""cruise-night: old cars in candy colours roll past a neon diner at dusk, for the Michigan series on a 64x64 LED panel.

The picture. A summer evening after sunset. A low streamlined diner with rounded ends, a roof slab that hangs over its walls, a stepped top above the door and a short canopy; a pink and an aqua tube run level along the roof, and
guests sit at the counter behind wide warm panes. Coral is left on the horizon beside it, behind dark trees. On the wet street, where the tubes lie in broken dashes, three cars roll to the left: a long low cherry hardtop, a turquoise
coupe and a butter wagon. All three are invented and carry no badge, name, grille or fin. On the near kerb neighbours in today's clothes watch from folding chairs, with a child and a cooler.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cars pass at a walking pace, and the neon slides along each chrome strip as it goes by: its pink and aqua keep their place in the air (NEON) while the
car moves under them. One neighbour waves twice as the cherry car leaves. Each car makes one whole round of 128 columns a loop, so the loop closes with every car where it began, and none is ever in the picture twice.

Comfort. The cars take turns to rest (TURN), so all three never step together, and the lower half of each body, the tyres and the shadow stay within 20 L* of the wet road: that keeps the panel's jumps under 5% at 4 columns a step.

The face. The same street with a lower, wider diner, all of it below row 25; nothing above row 28 changes.

Helpers to reuse: HERO, COUPE and WAGON with car and traffic, chrome, diner, BACK, SIDE and CHILD (people of 9 to 12 px on chairs and beside them), COOLER."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cruise-night'
FRAMES, SPEED = 48, 200
META = {"title": "Cruise Night", "category": "creative",
        "description": "Old cars in candy colours roll past a neon diner at dusk on a Michigan summer night, the glow sliding along their chrome, while neighbours watch from folding chairs and wave. "
                       "#michigan #cars #pixelart"}
# the series' light pair, for dusk: a clock in pale turquoise and a date in honey
TEXT = ('#DCFCFF', '#FFD690')
SAFE_LIGHT = {'mi_dusk': 4.9}         # the highest step of the sky behind the text

pk.register_ramps({
    # blue dusk behind neon: night blue (0-1), dusk blue (2-4), violet (5-6), orchid (7-8), rose peach (9-10)
    'mi_dusk': pk.make_ramp(['#0E1650', '#1E2E86', '#3C46B4', '#7A5CC8', '#C878C4', '#FFA8A6']),
    # dark night water and the lights in it: ink (0-2), night blue (3-4), blue (5-6), violet rose (7), amber (8-9), cream (10)
    'mi_river': pk.make_ramp(['#050C2C', '#0C1C50', '#1A3A80', '#6E52A0', '#F2946A', '#FFEBB4']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # stone and brick of towers: violet (0-1), plum (2-3), dusty rose (4-5), rosy stone (6-7), warm stone (8-10)
    'mi_stone': pk.make_ramp(['#24184E', '#54306A', '#965070', '#CC8076', '#F0B898', '#FFE6C8']),
    # warm lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mi_lamp': pk.make_ramp(['#1E1C5C', '#622A6C', '#C2504E', '#FF963A', '#FFD06A', '#FFF8D4']),
    # neon pink: plum dark (0-2), magenta (3-5), neon pink (6-7), pink light (8-9), white heart (10)
    'mi_pink': pk.make_ramp(['#2A0E50', '#6A1678', '#C41E90', '#FF4CAE', '#FF9ED2', '#FFF0F6']),
    # neon aqua: night blue (0-2), deep teal (3-4), aqua (5-7), aqua light (8-9), white heart (10)
    'mi_aqua': pk.make_ramp(['#0A1A54', '#0A4A84', '#069CB4', '#24E0DA', '#94FAEC', '#F2FFFA']),
    # chrome: ink blue (0-1), blue (2-3), sky blue (4-5), silver lilac (6-7), white (8-10)
    'mi_chrome': pk.make_ramp(['#141A4C', '#32509A', '#6C9ADA', '#B6C6F0', '#F0F0FC', '#FFFFFF']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # wet asphalt at dusk: ink violet (0-1), blue violet (2-4), mauve (5-6), lilac shine (7-10)
    'mi_cruise_road': pk.make_ramp(['#12123E', '#23245A', '#383A7A', '#5C5298', '#9478B4', '#D4B0CE']),
    # the near pavement: violet (0-2), dusty mauve (3-5), rose (6-8), peach (9-10)
    'mi_cruise_walk': pk.make_ramp(['#231C50', '#443468', '#6A4C82', '#966C96', '#C898A4', '#F4CCB4']),
    # the diner's enamel and steel after sunset: night blue (0-1), blue violet (2-4), lilac blue (5-7), pale (8-10)
    'mi_cruise_steel': pk.make_ramp(['#151748', '#2A3478', '#4656A4', '#7484C8', '#AEB6E4', '#EEE8F6']),
    # the sunset left on the horizon: violet (0-2), orchid (3-4), coral (5-7), apricot (8-10)
    'mi_cruise_coral': pk.make_ramp(['#3C46B4', '#7A5CC8', '#C870B8', '#FF8480', '#FFA878', '#FFD08C']),
    # the wagon's paint, a warmer butter: plum (0-1), amber (2-3), butter yellow (4-6), pale (7-10)
    'mi_cruise_butter': pk.make_ramp(['#6A2A4C', '#BE6222', '#F6AC34', '#FFD052', '#FFEC98', '#FFFBD8']),
})
FINE = ('mi_dusk', 'mi_cruise_coral')          # ramps laid in quarter steps; the others in half steps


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the cars: three invented bodies, no make and no badge, all rolling to the left on the same six-pixel wheels
# c paint, C its lit upper edge, d its lower half, e the sill, q the shade of the wheel arch; g glass, G glass with sky in it, p pillar; o a head inside; s the chrome strip, b a bumper; h head lamp, t tail lamp;
# k tyre, W whitewall, w hub cap, x the shadow underneath
HERO = [
    '................CCCCCCC...........',
    '..............CCggpggggCC.........',
    '.............CGGoopgGGgggC........',
    '....CCCCCCCCCCGgoopGggggggCCCC....',
    '..CCccccccccccccccccccccccccccCC..',
    '.hccccccccccccccccccccccccccccccc.',
    '.hsssssssssssssssssssssssssssssst.',
    'bddddqqqqqqdddddddddddddqqqqqqdddb',
    'bbdddkVWWVkdddddddddddddkVWWVkddbb',
    '.bdddkWwwWkeeeeeeeeeeeeekWwwWkddb.',
    '.xxxxkYwwYkxxxxxxxxxxxxxkYwwYkxxx.',
    '..xxxkVYYVkxxxxxxxxxxxxxkVYYVkxx..',
    '......kkkk...............kkkk.....']
COUPE = [
    '...........CCCCCC.........',
    '.........CCccccccCC.......',
    '........CGGggpgggggC......',
    '........CgoopGGggggcC.....',
    '..CCCCCCCgoopGgggggccCCC..',
    '.CcccccccccccccccccccccccC',
    '.hsssssssssssssssssssssst.',
    'bddqqqqqqddddddddqqqqqqddb',
    'bddkVWWVkddddddddkVWWVkddb',
    '.ddkWwwWkeeeeeeeekWwwWkdd.',
    '.xxkYwwYkxxxxxxxxkYwwYkxx.',
    '..xkVYYVkxxxxxxxxkVYYVkx..',
    '....kkkk..........kkkk....']
WAGON = [
    '..........CCCCCCCCCCCCCC...',
    '........CCggpgggpggggggCC..',
    '.......CGGoopGGggpGggggggC.',
    '..CCCCCCGgoopGgggpggggggCC.',
    '.CccccccccccccccccccccccccC',
    'hcccccccccccccccccccccccccc',
    'hssssssssssssssssssssssssst',
    'bdddqqqqqqddddddddqqqqqqddb',
    'bdddkVWWVkddddddddkVWWVkddb',
    '.dddkWwwWkeeeeeeeekWwwWkdd.',
    '.xxxkYwwYkxxxxxxxxkYwwYkxx.',
    '..xxkVYYVkxxxxxxxxkVYYVkx..',
    '.....kkkk..........kkkk....']
CARS = [(HERO, 'mi_cherry', (6.2, 4.6, 3.6, 2.4)), (COUPE, 'mi_teal', (5.8, 4.4, 3.0, 2.2)), (WAGON, 'mi_cruise_butter', (6.8, 4.8, 2.5, 1.5))]
PLACES = (8, 53, 97)                  # the column of each car's front in frame 0
LAP, STEP = 128, 4                    # the round each car makes in a loop, and the columns it moves a step
TURN = (0, 1, 2)                      # which frame of the beat each car rests on, so that the three never all step together
NEON = [(3, 12, 'mi_pink'), (22, 32, 'mi_aqua'), (43, 52, 'mi_pink')]          # where the tubes' light falls on passing chrome, as panel columns


def chrome(x, dim=0.0):
    """The tone of chrome at a panel column: silver, with the tubes' pink and aqua standing still in the air, so that the light slides along each strip as its car goes by."""
    for a, b, ramp in NEON:
        if a <= x <= b:
            return ramp, (8.6 if abs(x - (a + b) / 2) < 1.6 else 7.2 if a < x < b else 6.0) - dim
    return 'mi_chrome', 6.2 - dim


def car(T, rows, paint, tone, x0, foot):
    """One car, its front bumper at column x0 and its tyres on row `foot`."""
    ink = dict(c=(paint, tone[1]), C=(paint, tone[0]), d=(paint, tone[2]), e=(paint, tone[3]), q=(paint, tone[3] - 0.4), p=(paint, tone[0]), g=('mi_ink', 4.0), G=('mi_ink', 5.4), o=('mi_ink', 0.6),
               h=('mi_lamp', 9.4), t=('mi_cherry', 6.4), k=('mi_ink', 3.5), W=('mi_white', 7.0), Y=('mi_cruise_steel', 6.4), V=('mi_ink', 4.6), w=('mi_chrome', 2.4), x=('mi_cruise_road', 3.5))
    T.sprite(rows, x0, foot, ink)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in 'sb':
                T.dot(x0 + i, foot - len(rows) + 1 + j, *chrome(x0 + i, 0.0 if ch == 's' else 1.0))


def traffic(T, k, foot):
    for (rows, paint, tone), at, turn in zip(CARS, PLACES, TURN):
        x = (at - STEP * (beat(k + turn) - beat(turn)) + 40) % LAP - 40
        if -len(rows[0]) + 4 < x < N - 3:             # nothing until a few columns show
            car(T, rows, paint, tone, x, foot)


# ---- the diner: low, streamlined, with rounded ends, a stepped top, a door under a canopy; every line level

PLAN = {
    True: dict(sky=[(0, 0.5), (8, 2.0), (16, 4.0), (23, 6.0)], glow=24, stars=[(9, 3, 6.0), (21, 6, 5.0), (49, 2, 6.0), (57, 9, 5.5), (5, 11, 5.0)], x0=0, x1=54, road=39, wheels=48, kerb=52, feet=62, door=34, canopy=19,
               tower=[(7, 4), (8, 4), (9, 4), (10, 6), (11, 6), (12, 6), (13, 12), (14, 12)],
               roof=[(15, 3, 'mi_pink', 7.2), (16, 1, 'mi_pink', 2.6), (17, 0, 'mi_pink', 2.2), (18, 1, 'mi_aqua', 6.6)], win=(20, 28), bands=[(32, 'mi_cruise_coral', 5.6), (34, 'mi_cruise_steel', 2.4)],
               panes=[(3, 4), (6, 16), (18, 28), (42, 49), (51, 51)], guests=[(8, 4, 'mi_teal', 2.0), (13, 4, 'mi_cherry', 2.6), (20, 6, 'mi_white', 2.0), (26, 4, 'mi_denim', 2.0), (46, 4, 'mi_bloom', 1.5)], hedge=[(4, 11, 3.0), (15, 25, 5.0), (42, 50, 8.0)]),
    False: dict(sky=[(0, 0.25), (12, 1.75), (22, 3.75), (27, 5.5)], glow=28, stars=[(5, 4, 5.5), (60, 9, 5.5), (2, 15, 5.0)], x0=3, x1=60, road=44, wheels=51, kerb=54, feet=63, door=39, canopy=32,
                tower=[(26, 4), (27, 4), (28, 12)], roof=[(29, 3, 'mi_pink', 7.2), (30, 1, 'mi_pink', 2.4), (31, 0, 'mi_aqua', 6.6)], win=(33, 38), bands=[(41, 'mi_cruise_coral', 5.4)],
                panes=[(6, 7), (9, 19), (21, 33), (47, 55), (57, 57)], guests=[(11, 3, 'mi_teal', 2.0), (16, 3, 'mi_cherry', 2.6), (24, 5, 'mi_white', 2.0), (30, 3, 'mi_denim', 2.0), (51, 3, 'mi_bloom', 1.5)], hedge=[(7, 14, 3.0), (20, 30, 5.0), (48, 56, 8.0)]),
}


def bar(T, y, x0, x1, ramp, step, curve=0.0):
    """One level row of the building; curve: steps it darkens toward the two rounded ends."""
    for x in range(x0, x1 + 1):
        e = min(x - x0, x1 - x)
        T.dot(x, y, ramp, step - curve * max(0, 4 - e) / 4)


def diner(T, art, P):
    a, b = P['x0'], P['x1']
    tower, roof, win, base = P['tower'], P['roof'], P['win'], P['road'] - 2
    sill, d = win[1] + 1, P['door']
    for r, half in tower:                                        # the stepped top over the door, its tiers level and square
        first = r == min(q for q, h in tower if h == half)
        bar(T, r, d - half, d + 1 + half, 'mi_aqua' if half < 8 else 'mi_cruise_steel', (6.8 if half < 8 else 5.4) if first else (2.4 if half < 8 else 3.2))
    for r, inset, ramp, step in roof:                            # the roof slab hangs over the walls, its ends rounded
        bar(T, r, a + inset, b - inset, ramp, step)
    a, b = a + 2, b - 2
    for r in range(win[0] - 1, base + 1):
        bar(T, r, a, b, 'mi_cruise_steel', 4.0 if r <= win[1] else 3.6, 2.0)
    bar(T, sill, a, b, 'mi_cruise_steel', 6.4, 2.4)
    for r, ramp, step in P['bands']:
        bar(T, r, a, b, ramp, step, 1.6)
    bar(T, base, a, b, 'mi_cruise_steel', 1.0)
    for x0, x1 in P['panes']:
        for x in range(x0, x1 + 1):
            for r in range(win[0], win[1] + 1):
                end = 5 - min(5, x - a, b - x)
                T.dot(x, r, 'mi_lamp', 8.6 - 0.6 * end - (1.0 if r == win[0] else 0) - (0.7 if r >= win[1] - 1 else 0))
    for x0, x1 in P['panes']:                                    # the counter runs behind all the panes
        for x in range(x0, x1 + 1):
            T.dot(x, win[1], 'mi_lamp', 4.4)
    for x, up, cloth, step in P['guests']:                       # heads and shoulders along it; the taller one works behind it
        for r in range(win[1] - up, win[1] + (up > 4)):
            j = r - (win[1] - up)
            for i in range(2) if j < 2 else range(0, 3) if j == 2 and up > 3 else range(-1, 3):
                T.dot(x + i, r, *(('mi_fur', 1.0) if j < 2 else (cloth, step)))
    for x in range(d - 2, d + 4):                                # the door, its frame and the canopy
        for r in range(win[0] - 1, base + 1):
            frame = x in (d - 2, d + 3) or r == win[0] - 1 or r >= base - 2
            T.dot(x, r, *(('mi_cherry', 3.0) if frame else ('mi_lamp', 9.0)))
    c = P['canopy']
    bar(T, c, d - 6, d + 7, 'mi_aqua', 8.0)
    bar(T, c + 1, d - 5, d + 6, 'mi_aqua', 3.0)
    for x0, x1, seed in P['hedge']:                              # clipped shrubs at its foot
        for x in range(x0, x1 + 1):
            h = 1 + (x0 < x < x1) + (float(_hash(float(x), 1.0, seed)) > 0.6)
            for j in range(h):
                T.dot(x, base + 1 - j, 'mi_forest', 2.0 + 1.4 * (j == h - 1) + 0.6 * (j > 0))


def backdrop(T, art, P):
    sky(T, P['sky'], ramp='mi_dusk')
    for x, y, step in P['stars']:
        T.dot(x, y, 'mi_dusk', step)
    g = P['glow']
    s = np.interp(YY, [g, g + 4, g + 9, g + 12], [2.0, 4.0, 6.4, 7.6])
    T.put(YY >= g, 'mi_cruise_coral', whole(s, 4))
    for x, h, w in ((-1, 5, 3), (2, 3, 2), (55, 4, 3), (59, 6, 3), (63, 3, 3)):          # low dark trees along the horizon
        for c in range(x - w, x + w + 1):
            for r in range(P['road'] - 1 - int(h - 0.6 * abs(c - x) ** 1.3), P['road']):
                T.dot(c, r, 'mi_forest', 1.0)
    T.put((YY >= P['road'] - 2) & (YY < P['road']), 'mi_forest', 1.0)


WET = [(0, [(5, 9, 'mi_aqua', 3.6), (17, 12, 'mi_aqua', 3.6), (33, 5, 'mi_lamp', 5.0), (41, 9, 'mi_aqua', 3.6)]),
       (-3, [(1, 6, 'mi_pink', 4.2), (12, 9, 'mi_pink', 4.2), (35, 5, 'mi_lamp', 4.6), (43, 8, 'mi_pink', 4.2)]), (-1, [(6, 8, 'mi_aqua', 3.6), (20, 9, 'mi_aqua', 3.6), (36, 4, 'mi_lamp', 4.0), (45, 8, 'mi_aqua', 3.6)])]


def street(T, art, P):
    T.put(YY >= P['road'], 'mi_cruise_road', whole(np.interp(YY, [P['road'], P['kerb'] - 4, P['kerb']], [6.0, 6.0, 4.0]), 2))
    T.put(YY == P['road'] - 1, 'mi_cruise_walk', 5.0)
    k = P['kerb']
    T.put(YY >= k, 'mi_cruise_walk', whole(4.4 - 0.06 * (YY - k), 2))
    T.put(YY == k, 'mi_cruise_walk', 7.0)
    for r, marks in WET if art else WET[:2]:                                      # the tubes' light in the wet asphalt: long level pieces, the roof's order upside down
        for x, n, ramp, step in marks:
            for i in range(n):
                T.dot(x + i, P['road'] if r == 0 else k + r + (not art), ramp, step)


# ---- the people on the near kerb, in today's plain clothes
# h hair, s skin, z skin in shade, c top, d its shade, B chair cloth, v its shade, f the chair's frame, t legs, u shoes
BACK = [
    '....HHH...',
    '...hhhhh..',
    '...hhhhh..',
    '....hzh...',
    '..cccccc..',
    '.ccccccccd',
    '.cfBBBBfd.',
    '.sfBBBBfs.',
    '..fvvvvf..',
    '..ffffff..',
    '..f.tt.f..',
    '.f..uu..f.']
SIDE = [
    '...HHHH...',
    '..hhhhs...',
    '..hhhss...',
    '....zz....',
    '.Bcccc....',
    '.Bccccc...',
    '.Bcccdss..',
    '.Bctttttt.',
    '.vvvvvvtt.',
    '..f..f.tt.',
    '...ff..tt.',
    '..f..f.uuu']
CHILD = [
    '.hhh.',
    '.hhh.',
    '.zhz.',
    '.ccc.',
    'ccccd',
    'zccdz',
    '.ttt.',
    '.t.t.',
    '.u.u.']
COOLER = ['.WWWWWW.', 'WWWWWWWW', 'ccccccdd', 'ccccccdd', 'ccccccdd']
ARM = {0: [], 1: [(8, 4, 1), (9, 4, 1), (10, 4, 0), (10, 3, 0), (11, 3, 0), (10, 2, 0), (11, 2, 0)],
       2: [(8, 4, 1), (8, 3, 1), (9, 3, 1), (9, 2, 0), (9, 1, 0), (10, 1, 0), (9, 0, 0), (10, 0, 0), (11, 0, 0), (9, -1, 0), (10, -1, 0)]}          # (column, row, 1 in the sleeve)
LOOKS = [dict(h=('mi_fur', 1.2), H=('mi_fur', 2.8), c=('mi_butter', 5.2), d=('mi_butter', 3.8), B=('mi_denim', 4.2), v=('mi_denim', 3.0), t=('mi_denim', 2.0)),
         dict(h=('mi_fur', 4.4), H=('mi_fur', 6.0), c=('mi_white', 6.0), d=('mi_white', 4.0), B=('mi_coral', 4.2), v=('mi_coral', 3.0), t=('mi_ink', 2.0)),
         dict(h=('mi_ink', 0.8), H=('mi_ink', 2.4), c=('mi_bloom', 6.0), d=('mi_bloom', 4.4), B=('mi_leaf', 3.4), v=('mi_leaf', 2.4), t=('mi_ink', 2.4))]
WAVE = {3: 1, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 2, 10: 2, 11: 2, 12: 1}


def crowd(T, art, p, P):
    f = P['feet']
    base = dict(s=('mi_skin', 6.6), z=('mi_skin', 5.4), f=('mi_chrome', 5.0), u=('mi_white', 5.0))
    T.sprite(BACK, 1, f, dict(base, **LOOKS[0]))
    T.sprite(COOLER, 13, f, dict(W=('mi_white', 6.4), c=('mi_teal', 4.4), d=('mi_teal', 3.2)))
    T.sprite(BACK, 23, f, dict(base, **LOOKS[1]))
    for i, j, sleeve in ARM[WAVE.get(p, 0)]:
        T.dot(23 + i, f - 11 + j, *(('mi_white', 6.0) if sleeve else ('mi_skin', 7.0)))
    T.sprite(CHILD, 45, f, dict(base, h=('mi_fur', 2.4), c=('mi_coral', 5.4), d=('mi_coral', 4.0), t=('mi_denim', 3.4)))
    T.sprite(SIDE, 52, f, dict(base, s=('mi_skin', 4.8), z=('mi_skin', 3.8), **LOOKS[2]), flip=True)


def scene(art, k=0, only=None):
    P = PLAN[art]
    T = Tones()
    backdrop(T, art, P)
    diner(T, art, P)
    street(T, art, P)
    uncross(T)
    if only != 'place':
        traffic(T, k, P['wheels'])
        crowd(T, art, beat(k), P)
    return T


def frame_at(k, art, only=None):
    im = np.zeros((N, N, 3))
    scene(art, k, only).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cars')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE_LIGHT.items() for i in range(round(v * 10) + 1)) >= 4.55
    skies = {'dusk': [(y, pk.shade('mi_dusk', np.interp(y, *zip(*PLAN[False]['sky'])))) for y in (4, 12, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
