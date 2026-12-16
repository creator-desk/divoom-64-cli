"""Ship Coming In: a huge ore ship slides under the raised lift bridge at Duluth, Minnesota, while a few people wave from the canal wall.

The picture: a warm late-summer afternoon, the sun on the left. Two plumb, matching steel towers joined at the top by a fixed truss; between them the lift span, raised to just below it. Only the right half of the bridge is laid out and
each piece is copied to the left, so the two sides mirror each other; every chord lies on one row for its whole width, the posts stand at one spacing and each bay has one brace leaning toward the middle. Chords and tower ties meet a leg
on different rows, so that nothing makes a cross. In life the upper chords are gently arched and the towers' outer legs lean; here they are level and plumb.

Scale: the opening is about 90 m and 42 px in the art version (0.47 px to the metre), 40 px on the face. The bridge is about 70 m high: 43 px in the art version, a third too tall, and 22 px on the face, where it has to stay below the
date. The ship is about 300 m, drawn 68 px: we look along it at a slant, and its height does not shrink, so it looks shorter and stouter than it is. Its side above the water is 11 rows in the art version, about 1.6 times too high for the
opening, and 6 on the face, which is right. The people are 15 to 17 px because they stand a few metres from us.

The story, one a loop: the ship slides through at 3 px a frame, a lap of 144 px in 48 frames, about sixteen times as fast as in life. It leaves the panel wholly, the canal lies empty with a fading wake and the arms come down; then the bow
comes in again and they wave. The side is plain and the hatches few, so that little of the panel changes at a time.

The face: the whole bridge stands below the date, with plain sky behind the text; nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'duluth-lift-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Ship Coming In", "category": "creative",
        "description": "A huge ore ship slides under the raised steel lift bridge at Duluth on a late summer afternoon, as people wave from the pier and gulls wheel over its bow wave. #minnesota #ship #pixelart"}
# the series' dark pair, for pale skies: a clock in deep pine green and a date in red pine bark
TEXT = ('#083426', '#6A1E0C')

# The series' ramps, from its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # white summer cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mn_cloud': pk.make_ramp(['#7C9ED2', '#A8C2E4', '#D2DEEE', '#F2EEE6', '#FFF9EC', '#FFFFFC']),
    # blue lake by day: navy (0-1), deep blue (2-3), lake blue (4-5), bright blue (6), pale sky (7-8), sun (9-10)
    'mn_lake': pk.make_ramp(['#0E2E66', '#18529C', '#2E82CC', '#62B0E6', '#B6DEF2', '#FFF8DC']),
    # falling water, foam: deep teal blue (0-1), blue (2-3), glass (4-5), pale blue (6-7), white (8-10)
    'mn_fall': pk.make_ramp(['#1E4468', '#3C749C', '#78AECA', '#B8D8E4', '#EEF4EE', '#FFFFF8']),
    # bur oak: blue green (0-1), dark green (2-3), olive green (4-5), moss gold (6-7), pale (8-10)
    'mn_oak': pk.make_ramp(['#142C40', '#24503E', '#4A7638', '#86A044', '#CCC866', '#FFF0B0']),
    # purple coneflower petals: plum (0-1), magenta violet (2-3), orchid (4-6), pink (7-8), pale (9-10)
    'mn_coneflower': pk.make_ramp(['#4A1A5C', '#8A2E88', '#C858AC', '#EC8CC6', '#FFC2E0', '#FFECF4']),
    # bridge steel, silver grey: ink blue (0-1), blue slate (2-3), steel (4-5), silver (6-7), pale (8-10)
    'mn_steel': pk.make_ramp(['#142040', '#304468', '#5C7494', '#94A8BC', '#CCD6DC', '#FAF6EA']),
    # its deck and hatches: ink (0-1), slate brown (2-3), red grey (4-5), dusty rose (6-7), pale (8-10)
    'mn_deck': pk.make_ramp(['#241E3C', '#4C3A50', '#7C5C60', '#AC8A80', '#DCBEA6', '#FFF0D8']),
    # mill brick and barn red: plum (0-1), wine (2-3), brick (4-5), warm brick (6-7), lit (8-10)
    'mn_mill_brick': pk.make_ramp(['#30183E', '#642E42', '#A04E46', '#CC7C58', '#F0B484', '#FFE6C0']),
    # pale dressed stone, concrete: violet grey (0-1), mauve grey (2-3), stone (4-5), warm stone (6-8), pale (9-10)
    'mn_stone': pk.make_ramp(['#3C3E66', '#6C6A88', '#A09AA2', '#CEC0B2', '#F0E0C6', '#FFF8E8']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # fair hair, then grey: use 3 to 6 for fair; umber (0-1), honey brown (2-3), fair (4-6), pale (7-10)
    'mn_fair_hair': pk.make_ramp(['#4C3040', '#8E6040', '#CC9A50', '#F0CC7C', '#FFE8B0', '#FFF8DE']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'mn_grey_hair': pk.make_ramp(['#3C4058', '#686C82', '#989CAC', '#C4C8D0', '#E6E8E8', '#FFFEF8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # yellow cloth and raincoats: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'mn_yellow_cloth': pk.make_ramp(['#4E2C4C', '#9C5E3C', '#DC9C38', '#FCCC50', '#FFE998', '#FFFBE0']),
    # orange life jackets and cloth: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_orange_cloth': pk.make_ramp(['#481840', '#A4382E', '#F06A28', '#FF9E48', '#FFCC90', '#FFF2DA']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
    # ---- this design's own
    # late-afternoon sky over the lake: clear blue (0-2), pale blue (3-5), pearl (6), peach cream (7-10)
    'mn_duluth_sky': pk.make_ramp(['#3C84D4', '#66A2E0', '#98C2E8', '#CBD4D8', '#F6CFA0', '#FFE4B8']),
    # the ship's plain side: plum (0-1), maroon (2-3), rust red (4-5), warm rust (6-8), lit edge (9-10)
    'mn_duluth_hull': pk.make_ramp(['#2C1438', '#64203A', '#A43634', '#C8503A', '#E88258', '#FFD2A4']),
})
FINE = ('mn_duluth_sky',)          # laid in quarter steps; the other ramps in half steps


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


# ---- sky, lake and shore

def sky(T, stops):
    """The sky: stops of (row, step), laid in quarter steps."""
    T.put(YY < N, 'mn_duluth_sky', whole(np.interp(YY, *zip(*stops)), 4))


def cloud(T, bars):
    """Thin level fair-weather cloud, laid by hand: (row, first column, last column, step)."""
    for y, a, b, step in bars:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'mn_cloud', step)


def water(T, top, foot, far, near, p, seed=4):
    """The lake or the canal from the row `top` to `foot`: level bands from the step `far` to `near`, broken into long pieces, a few of which brighten and fade once a loop."""
    s = np.interp(YY, [top, foot], [far, near])
    n = vn(XX / 7.0, YY * 1.1, 1.0, seed)
    late = vn(XX / 6.0, YY * 1.3 + 9, 1.0, seed + 1)
    s = s + 0.5 * (n > 0.72) - 0.5 * (n < 0.24) + 0.8 * (np.sin(2 * math.pi * (p / FRAMES + 3 * late)) > 0.72) * (n > 0.5)
    T.put((YY >= top) & (YY <= foot), 'mn_lake', whole(s, 2))


def hill(T, crest, foot, seed=3):
    """The harbour's low wooded hill: a hand-laid crest of (first column, row) steps, round crowns lit from the left."""
    at = [c for c, _ in crest]
    top = np.array([r for _, r in crest], float)[np.clip(np.searchsorted(at, XX, side='right') - 1, 0, len(at) - 1)]
    a, b = vn(XX, YY * 1.3, 2.4, seed), vn(XX + 0.9, YY * 1.3 + 1.0, 2.4, seed)
    T.put((YY >= top) & (YY <= foot), 'mn_oak', whole(4.2 + 4.0 * (a - b) + 1.0 * (YY - top < 1), 1))


# ---- the bridge

def bridge(T, P):
    """The lift bridge seen square on, its span raised. Only the right half is laid out, as distances from the middle line (0 is column 32), and each piece is copied to the left half, so that the two sides mirror each other exactly.
    Both trusses lie level: an upper and a lower chord, posts at one spacing and in each bay one brace whose top leans toward the middle. The light falls from the left: the left column of each upright is lit, the other shaded."""
    def both(d, y, step):
        for x in (32 + d, 31 - d):
            T.dot(x, y, 'mn_steel', step)
    leg, gap, bay, foot = P['leg'], P['gap'], P['bay'], P['foot']
    far = leg + gap + 3                                  # the outer column of a tower
    top = P['trusses'][0][0]
    # the towers: two plumb legs of 2 px, level ties at one spacing, one brace in each bay
    for y in range(top, foot + 1):
        k = (P['tie'] - y) % 5
        for i in range(gap):
            if k == 0:
                both(leg + 2 + i, y, 4.6)
            elif k - 1 == i and top < y < foot:
                both(leg + 1 + gap - i, y, 3.6)
        for c in (leg, far - 1):
            for i in (0, 1):
                for x in (32 + c + i, 31 - c - i):
                    lit = (x % 2 == (32 + c) % 2) if x >= 32 else (x % 2 == (31 - c - 1) % 2)
                    T.dot(x, y, 'mn_steel', 8.0 if lit else 2.4)
    for n, (a, b) in enumerate(P['trusses']):
        for d in range(far + 1 if n == 0 else leg):
            both(d, a, 7.6)
        for d in range(leg):                             # a chord stops at the tower's inner leg, opposite no tie: no crosses
            both(d, b, 7.0 if n == 0 or P['road'] else 2.6)
            if n == 1 and P['road']:
                both(d, b + 1, 2.0)                      # the underside of the roadway
        for y in range(a + 1, b):
            for d in range(0, leg, bay):
                both(d, y, P['post'] if d else P['post'] + 0.8)
                if not d:
                    T.dot(32, y, 'mn_steel', 3.4)
            for d0 in range(0, leg, bay):
                inner, h = bay - 1, b - a - 1
                for i in range(inner):
                    if int(i * h / inner) == y - a - 1:
                        both(d0 + 1 + i, y, 3.2)


def footing(T, P):
    """The concrete that each tower stands on, level on one row and alike on both sides: a lit top, a plain front, a dark foot in the water."""
    a, b, top, low = P['footing']
    for d in range(a, b + 1):
        for x in (32 + d, 31 - d):
            for y in range(top, low + 1):
                T.dot(x, y, 'mn_stone', 8.4 if y == top else 2.0 if y == low else 5.6)


# ---- the ship

def ship(T, bow, P):
    """The ore ship, its stem's top at the column `bow`, sailing right: a long low hull, the wheelhouse on the raised bow, hatches along the flat deck, the engine house and one plain stack at the stern."""
    S = P['ship']
    L, deck, line, up = S['long'], S['deck'], S['line'], S['up']
    stern = bow - L + 1
    for x in range(max(stern, 0), min(bow, N - 1) + 1):
        q, r = bow - x, x - stern                        # px from the bow, from the stern
        for y in range(deck - up, line + 1):
            if y < deck and not (q < S['fore'] or r < S['aft']):
                continue
            rake = (y - (deck - up)) * S['rake']
            if q < rake or (r == 0 and y > line - 2) or (r < 1 and y < deck - up + 1):
                continue
            if y == deck - up or (y == deck and not (q < S['fore'] or r < S['aft'])):
                T.dot(x, y, 'mn_duluth_hull', 8.4)
            elif y == line:
                T.dot(x, y, 'mn_iron', 0.8)
            elif y == line - 1:
                T.dot(x, y, 'mn_duluth_hull', 1.6)
            else:
                T.dot(x, y, 'mn_duluth_hull', 5.4 if q - rake < 2 else 4.6 if y < line - 3 else 4.0)
        if q >= S['fore'] and r >= S['aft'] and (q - S['fore'] - 3) % 22 < 14 and S['fore'] + 3 <= q < L - S['aft'] - 2:
            T.dot(x, deck - 1, 'mn_deck', 5.2)           # a hatch cover
    for rows, at, foot in S['houses']:
        T.sprite(rows, (bow + at) if at < 0 else stern + at, foot, HOUSE)


HOUSE = dict(W=('mn_white', 8.4), w=('mn_white', 6.6), v=('mn_white', 3.2), g=('mn_iron', 2.4), k=('mn_iron', 1.4), K=('mn_iron', 3.4), b=('mn_canvas', 6.4), t=('mn_steel', 3.0), r=('mn_duluth_hull', 4.2))


def bow_wave(T, bow, P, k):
    """A small bow wave and the wake: foam at the stem, a thin broken white line along the hull, flat paler water behind the stern."""
    S = P['ship']
    line, stern = S['line'], bow - S['long'] + 1
    foot = bow - int((line - S['deck'] + S['up']) * S['rake'])
    for dx, dy, step in ((1, 0, 8.6), (2, 0, 7.6), (0, 1, 8.6), (1, 1, 8.6), (2, 1, 8.0), (3, 1, 7.4), (-1, 1, 8.0), (-2, 1, 7.4), (-3, 1, 7.4), (-5, 1, 6.8), (-6, 1, 6.8), (-4, 2, 6.6), (-5, 2, 6.6), (3, 2, 6.8), (4, 2, 6.6)):
        T.dot(foot + dx, line + dy, 'mn_fall', step)
    for i in range(1, 34):                               # the wake: level pieces that wear away with distance
        if (i * 7) % 11 < 8 - i / 6:
            T.dot(stern - i, line + (i % 13 > 6), 'mn_lake', 6.8 - i / 14)


# ---- people and gulls

def cast(T, wide, x, foot):
    """The long soft shadow of a figure on the walk, falling right and a little away from us."""
    for up, a, b in ((0, 1, 4), (1, 3, 8), (2, 7, 11)):
        for at in range(x + wide // 2 + a, min(x + wide // 2 + b + 1, N)):
            if T.names[T.name[foot - up, at]] == 'mn_stone':
                T.dot(at, foot - up, 'mn_stone', 1.8)


def wear(skin, hair, top, low, shoes=('mn_iron', 2.0), **more):
    """A figure's colours: capitals in the sun, small letters in shade."""
    up = lambda c, d: (c[0], c[1] + d)                  # noqa: E731
    return dict(S=up(skin, 0.8), s=up(skin, -0.6), H=up(hair, 0.9), h=hair, C=up(top, 0.8), c=up(top, -1.0), B=up(low, 0.8), b=up(low, -0.8), O=shoes, e=up(skin, -2.4), **more)


# each: up to three poses, (an arm up, the arm waved across, arms down), and the colours
PEOPLE = {
    # a tall man seen from behind, one arm high
    'man': ((('......S.', '..Hh..S.', '.HHhh.s.', '.HHhh.C.', '.SHhs.c.', '..Ss.Cc.', '.CCCCcc.', 'CCCCcc..', 'C.CCcc..', 'S.CCcc..', 'S.CCcc..', '..BBbb..', '..BBbb..', '..B..b..', '..S..s..', '..S..s..', '..O..O..'),
             ('........', '..Hh....', '.HHhh..S', '.HHhh.Ss', '.SHhs.C.', '..Ss.Cc.', '.CCCCcc.', 'CCCCcc..', 'C.CCcc..', 'S.CCcc..', 'S.CCcc..', '..BBbb..', '..BBbb..', '..B..b..', '..S..s..', '..S..s..', '..O..O..'),
             ('........', '..Hh....', '.HHhh...', '.HHhh...', '.SHhs...', '..Ss....', '.CCCcc..', 'CCCCccc.', 'C.CCcc.c', 'S.CCcc.s', 'S.CCcc.s', '..BBbb..', '..BBbb..', '..B..b..', '..S..s..', '..S..s..', '..O..O..')),
            wear(('mn_skin', 3.6), ('mn_hair', 1.0), ('mn_yellow_cloth', 6.4), ('mn_blue_cloth', 2.4))),
    # a woman in a straw hat and a long summer dress, from behind
    'hat': ((('..YYy..', '..YYy..', 'YYYYyyy', '..hhh..', '..Ss...', '.CSsc..', 'SCCccs.', 'SCCccs.', 'SCCccs.', '..Ccc..', '.CCCcc.', '.CCCcc.', '.CCCccc', '..S.s..', '..O.O..'),),
            wear(('mn_skin', 7.0), ('mn_hair', 4.0), ('mn_coneflower', 5.6), ('mn_coneflower', 5.0), Y=('mn_canvas', 8.4), y=('mn_canvas', 6.2))),
    # a small boy with both arms up
    'boy': ((('S....s', 'S.Hh.s', 'CHHhhc', 'CHHhhc', '.CSsc.', '.CCcc.', '.CCcc.', '.BBbb.', '.S..s.', '.O..O.'),
             ('......', 'S.Hh.s', 'SHHhhs', 'CHHhhc', 'CCSscc', '.CCcc.', '.CCcc.', '.BBbb.', '.S..s.', '.O..O.'),
             ('......', '..Hh..', '.HHhh.', '.HHhh.', '.CSsc.', 'CCCccc', 'S.Cc.s', '.BBbb.', '.S..s.', '.O..O.')),
            wear(('mn_skin', 6.4), ('mn_fair_hair', 3.0), ('mn_teal', 5.0), ('mn_blue_cloth', 3.0))),
    # an older woman in profile, looking along the pier at the bow
    'gran': ((('..GGg..', '.GGGSS.', '.GGSeS.', '.ggSSS.', '...Ss..', '..CCCc.', '.CCCCc.', '.cCCcc.', '.cCCcSs', '..CCCc.', '..BBbb.', '..BBbb.', '..BBbb.', '..Bbb..', '..OOO..'),),
             wear(('mn_skin', 7.4), ('mn_grey_hair', 5.0), ('mn_white', 5.6), ('mn_violet_cloth', 4.0), G=('mn_grey_hair', 6.6), g=('mn_grey_hair', 4.2))),
    # a girl with bunches, waving
    'girl': ((('.hh..S', 'HHhh.S', 'HHhhhc', '.HhhCc', '..Ss..', '.CCcc.', '.CCcc.', 'SCCcc.', '.CCccc', '.S..s.', '.O..O.'),
              ('.hh...', 'HHhh.S', 'HHhhhS', '.Hhhcc', '..Sscc', '.CCcc.', '.CCcc.', 'SCCcc.', '.CCccc', '.S..s.', '.O..O.'),
              ('......', '.hh...', 'HHhh..', 'HHhhh.', '.Hhhh.', '..Ss..', '.CCcc.', 'CCCccc', 'S.Cc.s', '.CCcc.', '.S..s.', '.O..O.')),
             wear(('mn_skin', 2.6), ('mn_hair', 0.6), ('mn_orange_cloth', 5.0), ('mn_orange_cloth', 4.0))),
    # a young woman with a ponytail, from behind, a hand to her brow
    'teen': ((('..HHh..', '.HHHhs.', '.HHHhsc', '..hhhcc', '..Shcc.', '.CCCcc.', 'CCCCcc.', 'S.CCc..', 'S.CCc..', 'S.BBb..', '..BBb..', '..B.b..', '..S.s..', '..S.s..', '..S.s..', '..O.O..'),),
             wear(('mn_skin', 5.2), ('mn_hair', 2.6), ('mn_red_cloth', 5.0), ('mn_white', 5.0))),
}
# flying right, seen from the side: one near wing, raised or lowered, a tail and a bill
GULLS = {
    'up': ('gv.......', '.WWv.....', '..WWw.WW.', 'vvWWWWWWb', '...vvv...'),
    'down': ('......WW.', 'vvWWWWWWb', '..wWWvv..', '.vWw.....', 'gv.......'),
    'small_up': ('gv....', '.WW.W.', 'vWWWWb', '......'),
    'small_down': ('....W.', 'vWWWWb', '.Ww...', 'gv....'),
}
GULL = dict(W=('mn_white', 9.4), w=('mn_white', 7.0), v=('mn_white', 4.4), g=('mn_loon', 3.6), b=('mn_yellow_cloth', 5.6))


def gull(T, kind, x, y, a, b, late, turns, k):
    """One gull on a closed oval path round (x, y), a columns and b rows wide, moving on every second frame; it faces the way it goes."""
    t = 2 * math.pi * (turns * (k // 2 * 2 + late) / FRAMES)
    at, row = math.floor(x + a * math.cos(t) + 0.5), math.floor(y + b * math.sin(t) + 0.5)
    pose = kind + ('up' if (k // 6 + late) % 2 else 'down')
    T.sprite(GULLS[pose], at, row, GULL, flip=turns * math.sin(t) > 0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.25), (12, 1.25), (24, 2.75), (33, 5.5), (41, 7.6)], horizon=41, quay=54, wall=36,
        clouds=(),
        homes=((12, 37, 'mn_mill_brick'), (17, 40, 'mn_steel')),
        hill=((0, 33), (4, 32), (9, 33), (13, 34), (17, 36), (21, 37), (25, 40), (28, 42)),
        bridge=dict(leg=21, gap=4, bay=7, tie=42, foot=45, trusses=((3, 10), (13, 20)), post=4.6, road=True, footing=(19, 31, 45, 49)),
        ship=dict(long=68, deck=37, line=47, up=2, fore=14, aft=12, rake=0.5, start=47, houses=(
            (('...KKKKK..', '..WWWWWWW.', '..ggggggk.', '..WWWWwwv.', '.vvvvvvvv.', '.WWWWWwwv.', '.WWWWWwwv.'), -15, 34),
            (('..kkkk....', '..ttKK....', '..ttKK....', 'WWWWWWWwv.', 'vvvvvvvvv.', 'WWWWWWWwwv', 'WWWWWWWwwv'), 1, 34))),
        # (who, column, foot row, frames later than the first to wave)
        crowd=(('hat', 2, 62, 0), ('boy', 11, 61, 1), ('man', 22, 63, 0), ('gran', 34, 62, 0), ('girl', 46, 61, 2), ('teen', 54, 63, 0)),
        # (size, middle column, middle foot row, half width and half height of the path, start, direction)
        gulls=(('', 22, 27, 7, 0.4, 32, 1), ('small_', 44, 41, 2, 1.6, 0, 1), ('small_', 41, 26.5, 4, 0.8, 31, 1)),
    ),
    False: dict(
        sky=[(0, 1.75), (3, 2.5), (24, 2.5), (36, 3.0), (43, 5.75)], horizon=43, quay=54, wall=36,
        clouds=(),
        homes=((13, 43, 'mn_mill_brick'), (19, 43, 'mn_steel')),
        hill=((0, 38), (4, 37), (9, 38), (13, 39), (17, 40), (21, 41), (25, 42), (28, 44)),
        bridge=dict(leg=20, gap=4, bay=5, tie=43, foot=46, trusses=((25, 30), (31, 36)), post=5.0, road=False, footing=(18, 31, 46, 49)),
        ship=dict(long=68, deck=43, line=48, up=1, fore=11, aft=9, rake=0.5, start=44, houses=(
            (('.WWWWWW.', '.gggggk.', '.WWWwwv.'), -11, 41), (('.kkk...', '.ttK...', 'WWWWWv.', 'WWWWWwv'), 1, 41))),
        # (who, column, foot row, frames later than the first to wave)
        crowd=(('hat', 2, 62, 0), ('boy', 11, 61, 1), ('man', 22, 63, 0), ('gran', 34, 62, 0), ('girl', 46, 61, 2), ('teen', 54, 63, 0)),
        # (size, middle column, middle foot row, half width and half height of the path, start, direction)
        gulls=(('small_', 57, 17, 1, 2, 4, 1), ('small_', 44.4, 44, 1.6, 1, 0, 1), ('small_', 2, 11, 1.5, 3, 12, -1)),
    ),
}
LAP = 144                                                # px the ship moves in a loop: 3 a frame


def quay(T, top):
    """Our own canal wall: a lit kerb, level on one row for its whole width, one shaded row under it and the pale walk we stand on."""
    T.put(YY >= top, 'mn_stone', 3.2 - 0.4 * (YY > top + 5))
    T.put(YY == top, 'mn_stone', 7.6)
    T.put(YY == top + 1, 'mn_stone', 2.8)


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    S = P['ship']
    sky(T, P['sky'])
    cloud(T, P['clouds'])
    water(T, P['horizon'], P['quay'], 5.0, 2.6, k)
    hill(T, P['hill'], P['horizon'])
    for x, foot, roof in P['homes']:
        T.sprite(('rRR', 'WWv', 'WWv'), x, foot, dict(HOUSE, r=(roof, 5.6), R=(roof, 3.6)))
    y = P['horizon'] + 2                              # the far canal wall
    T.put((YY == y) & (XX <= P['wall']), 'mn_stone', 7.4)
    T.put((YY == y + 1) & (XX <= P['wall']), 'mn_stone', 3.0)
    bow = (S['start'] + 3 * k + 4) % LAP - 4
    for b in (bow, bow - LAP):
        ship(T, b, P)
        bow_wave(T, b, P, k)
    footing(T, P['bridge'])
    bridge(T, P['bridge'])
    quay(T, P['quay'])
    for who, x, foot, late in P['crowd']:
        poses, ink = PEOPLE[who]
        cast(T, len(poses[0][0]), x, foot)
    for who, x, foot, late in P['crowd']:
        poses, ink = PEOPLE[who]
        busy = (k + 12 - late) % FRAMES < 33             # they wave from the bow's coming until the stern has gone
        T.sprite(poses[min(((k + late) // 3) % 2 if busy else 2, len(poses) - 1)], x, foot, ink)
    for kind, x, y, a, b, late, turns in P['gulls']:
        gull(T, kind, x, y, a, b, late, turns, k)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'duluth')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('mn_duluth_sky', s)) for y, s in PLAN[False]['sky'][1:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
