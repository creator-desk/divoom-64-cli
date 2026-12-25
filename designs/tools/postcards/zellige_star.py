"""zellige-star: Face Down, a mosaic that is laid blind, tipped up and turns out to be a great blue and green star with one piece the wrong way round; a tile workshop in Fez, Morocco, for the week of 10 May 2029, on a 64x64 LED panel.

The picture. A plastered hall in cool shade, with daylight on the foot of the wall and on the floor. On the floor lies a square frame of pale laths, filled with some two hundred small pieces of clay in unlike browns, all of them face down. A woman of about 45 with short dark hair and a brick-red shirt kneels at its left edge; her helper, a young man with black curls, a grey overall and ochre trousers, stands on the right. Standing up, the same square shows an eight-pointed star of cobalt and emerald with lime joints on a green ground, with a bit of saffron in each corner.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One gap is left. She sets the last piece and pats it level; its blue side is up, and among nothing but brown backs neither of them minds. They take the frame by its two sides and tip it up in seven shapes: the clay grows narrower, then only a lath is to be seen, then a strip of blue and green, then the whole star. Its left point is brown. He points at it, she looks at the ceiling. She takes the piece out, turns it over and presses it in from the front, and for two seconds the star is whole.

How the loop closes. Nothing holds a piece that was only pressed in from the front. It drops out and lies on the floor beside her shoe. So the panel has to go down on its face again, both of them at the edge as before; she kneels, picks the piece up and holds it over the gap, blue side up once more, as in the first frame.

The panel is one drawing of 25 by 25 pixels. Its far edge lies on two clay bricks, seen at its corners in every frame, and on them it stands, leaning on the wall; the near edge swings up and over, 10, 5, 0, 6, 13, 19 and 25 rows from it, and stands out two pixels on each side while it is near to us. The star is two squares over each other, one straight and one on its corner; what they have in common, an eight-sided piece, is its middle. It is an arrangement of our own and no copy of a known wall.

The face. The clock and the date stand on the shaded upper wall, which is plain and still; the panel's top edge comes to row 28 and no higher, and the people stay below it. The art version lifts panel and people by six rows and has the window the light comes from, a shelf of uncut tiles, a loose heap of cut pieces and a bucket of plaster.

Facts, each from a page that was read. Wikipedia, Zellij: baked and cut, the pieces are laid face down on the ground and put together there, then coated with plaster or whitewash on the back, which makes larger panels of them; the glazed squares they are cut from measure about 10 cm. Worcester Polytechnic Institute, a study of zellige workshops: the pieces are placed next to each other face down, put in a frame and cemented over. My Moroccan Tile, a maker in Fez: cut pieces are assembled face down on a template; copper gives the greens, cobalt the blues. Houzz: a wall mosaic came in panels of about 1.2 by 2.1 m, each piece laid face down. Wikipedia, Islamic geometric patterns: the eight-pointed star is made of two squares, one turned by 45 degrees. El Fenn: panels in deep blue, green and ochre are usual in the old buildings, and common pieces are 2.5 to 5 cm wide.

Sizes, at 13 px to the metre. The people are 22 px high, 1.7 m. The panel is 25 px, 1.9 m square: larger than the usual metre or metre and a half, so that a star can be seen at all, but inside the range above. A single pixel is 8 cm, so the clay pieces are two to three times as large as in life; the point of the star that goes in the wrong way, 3 by 5 px, is some six times too large, because the story turns on it.

Where it departs from them. By the time a real panel is raised, plaster covers the clay backs, and no loose piece could be turned; here the backs stay bare so that both sides can be told apart. No page read gives the weight of such a panel or shows two people raising one. That study met only men at this work; the woman is the series' choice.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'zellige-star'
FRAMES, SPEED = 48, 200
META = {"title": "Face Down", "category": "creative",
        "description": "A tile workshop in Fez, Morocco. She lays the whole mosaic face down on the floor and sees nothing but plain clay backs. Then the two of them take the panel by its edges and tip it up, and a great blue and green star looks back at them. One of its points is still brown. She turns that piece round, and for a moment the star is perfect. "
                       "#morocco #tiles #mosaic #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'ma_fossilpale': pk.make_ramp(['#544840', '#8C7A66', '#C2AE8E', '#E4D6B6', '#F8F0DA', '#FFFEF6']),
    'ma_wetclod': pk.make_ramp(['#26161E', '#50302A', '#865440', '#BA805A', '#E4B68A', '#FBE8C8']),
    'ma_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'ma_vatsaffron': pk.make_ramp(['#5C3408', '#A06808', '#DCA010', '#F8CC3C', '#FFE88C', '#FFFCE0']),
    'ma_tilehall': pk.make_ramp(['#1C2A3A', '#3A4C5C', '#68798A', '#A2AEB4', '#D8DCD6', '#FBFAF2']),
    'ma_tilecobalt': pk.make_ramp(['#081646', '#103488', '#1E5CC4', '#5A92E4', '#A8CCF6', '#F2FAFF']),
    'ma_tileemerald': pk.make_ramp(['#062A2A', '#0C5444', '#1A8660', '#5AB688', '#AAE0BC', '#F2FEF2']),
    'ma_clayback': pk.make_ramp(['#4C2A2A', '#85504A', '#BC8068', '#DEAE90', '#F4D8BE', '#FFF6EA']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('ma_tilehall',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


# ---- the plan: the row on which the panel's far edge lies and stands, the only edge that never moves
PIVOT = {False: 52, True: 46}
LEFT, SIDE = 20, 25                                                           # the panel's first column, and its side in pixels
WIDER = {10: 2, 5: 2, 0: 2, -6: 1.6, -13: 1, -19: .5, -25: 0}                  # rows covered: columns by which the lifted edge stands out on each side, because it is nearer to us


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the panel: one drawing of 25 by 25 pieces, seen from its glazed side and from its clay side
_v, _u = np.mgrid[0:SIDE, 0:SIDE] - SIDE // 2
_big, _sum = np.maximum(abs(_u), abs(_v)), abs(_u) + abs(_v)


def star(a, b):
    """Two squares over each other, one straight and one on its corner: together eight points."""
    return (_big <= a) | (_sum <= b)


def eight(a, b):
    """What the two squares have in common: eight sides."""
    return (_big <= a) & (_sum <= b)


def around(m):
    """The joint: the pixels that touch the outside of m."""
    q = np.pad(m, 1)
    return (q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~m


POINT = (_u < -7) & star(7, 10)                                               # the left point of the star: the piece that goes in the wrong way round
FRAME = ('ma_darkwood', 6.6)                                                  # the laths the panel is laid and cast in
SHARD = ('ma_tilecobalt', 5)
LIME, BLUE, GREEN, LEAF, GOLD = ('ma_limewhite', 2.5), ('ma_tilecobalt', 4), ('ma_tileemerald', 4.6), ('ma_tileemerald', 3.4), ('ma_vatsaffron', 3.4)


def glazes():
    """The glazed side: {(ramp, step): mask}, later ones on top."""
    bits = (abs(_u) % 3 == 1) & (abs(_v) % 3 == 1)
    corner = np.minimum(abs(_u), abs(_v)) >= 10
    return [(_big <= 12, LEAF), (bits & (_big < 12), ('ma_tileemerald', 4.4)), (corner, GOLD), (_big == 12, FRAME), (around(star(7, 10)), LIME), (star(7, 10), BLUE),
            (star(7, 10) & ~eight(7, 10), ('ma_tilecobalt', 4.8)), (around(star(4, 6)), LIME), (star(4, 6), GREEN), (around(eight(2, 3)), LIME), (eight(2, 3), BLUE)]


def backs(n, wide):
    """The clay side seen in n rows, `wide` columns wider at the near edge: the ramp and step of each pixel, and which belong to the left point. Pieces of unlike size in unlike clays, and the star faint in the joints."""
    out = {}
    joint = (around(star(7, 10)) | around(star(4, 6))).astype(float)
    for r in range(n):
        more = wide * (r + .5) / n
        a, b = int(np.floor((n - 1 - r) / n * SIDE)), int(np.ceil((n - r) / n * SIDE))    # the rows of the drawing under this row; the near edge is its top
        first, last = int(np.floor(LEFT - more + .5)), int(np.floor(LEFT + SIDE + more + .5)) - 1
        for x in range(first, last + 1):
            u = min(SIDE - 1, max(0, int((x + .5 - LEFT + more) / (SIDE + 2 * more) * SIDE)))
            t, k = float(_hash(x, r, 5)), float(_hash(x, r, 9))
            step = 4.4 + 2.0 * (t - .5) - 2.8 * float(joint[a:b, u].mean())
            c = ('ma_fossilpale', step - 1.7) if k > .82 else ('ma_wetclod', step + 1.6) if k < .2 else ('ma_clayback', step)
            if r in (0, n - 1) or x in (first, last):
                c = FRAME
            out[x, r] = c, bool(POINT[a:b, u].any())
    return out


GLAZE = glazes()
CLAY = {n: backs(n, 2.0) for n in (5, 10)}


def blocks(T, P):
    """Two clay bricks on the floor. The panel's far edge lies on them all the time, and it stands on them."""
    under = (XX >= LEFT) & (XX < LEFT + SIDE)
    T.step[under & (YY == P + 1)] -= 1.8                                      # the dark gap below the panel, between the blocks
    T.step[under & (YY == P + 2)] -= 1.0
    for x in (LEFT - 2, LEFT + SIDE - 2):
        on = (XX >= x) & (XX < x + 4)
        T.step[on & (YY == P + 3)] -= 1.6
        T.put(on & (YY > P) & (YY <= P + 2), 'ma_clayback', 3.0 - 1.1 * (YY - P - 1))


def panel(T, P, e, piece):
    """The panel tipped so far that it covers e rows: e > 0 lying or half raised, its clay backs up; e < 0 raised, its glazed side to us; e = 0 only its edge. piece: how the left point is set: 'back', 'blue' or None."""
    if e == 0:
        on = (XX >= LEFT - 2) & (XX < LEFT + SIDE + 2)
        T.put(on & (YY >= P - 1) & (YY <= P + 1), 'ma_darkwood', 6.6 - .5 * (YY - P + 1))
        T.step[on & (YY > P + 3) & (YY < P + 9)] -= .4
        return
    n = abs(e)
    if e < 0:                                                                 # it leans against the wall: a soft shade on it to the right
        T.step[(XX >= LEFT + SIDE) & (XX <= LEFT + SIDE + 1) & (YY > P - n + 3) & (YY <= P)] -= 1.0
    if e == 5:
        T.step[(XX >= LEFT) & (XX < LEFT + SIDE + 1) & (YY > P + e) & (YY <= P + e + 3)] -= 1.2
    if e > 0:
        for (x, r), (c, spot) in CLAY[e].items():
            T.dot(x, P + 1 + r, *({'back': c, 'blue': BLUE, None: ('ma_clayback', .4)}[piece] if spot else c))
        T.put((XX >= LEFT - 2) & (XX < LEFT + SIDE + 2) & (YY == P + e + 1), 'ma_darkwood', 5.6)      # the side of the near lath
        return
    for r in range(n):
        v = int((r + .5) / n * SIDE)                                          # rows from the edge that stays on the floor
        row, wide = SIDE - 1 - v, WIDER[e] * (v + .5) / SIDE                  # what is nearer to us is a little wider
        for x in range(int(round(LEFT - wide)), int(round(LEFT + SIDE + wide))):
            u = min(SIDE - 1, max(0, int((x + .5 - LEFT + wide) / (SIDE + 2 * wide) * SIDE)))
            c = [q for m, q in GLAZE if m[row, u]][-1]
            if POINT[row, u] and piece != 'blue':
                c = ('ma_clayback', 3.4 if piece else .2)
            T.dot(x, P - r, *(FRAME if r in (0, n - 1) else c))


# ---- the two people, each drawn facing right; the helper is mirrored
BONE = 3.4                                                                    # every bone of all four arms
SKIN = {'her': ('ma_skinolive', 5.2), 'him': ('ma_skincoffee', 5.0)}
CLOTH = {'her': ('ma_vatred', 3.4), 'him': ('ma_donkeygrey', 5.6)}
LEGS = {'her': ('ma_denim', 2.2), 'him': ('ma_mustard', 3.0)}
HEAD = {('her', 'on'): ['..hhhh..', '.hhHgHh.', 'hhhhhhh.', 'hhghsss.', 'hhhsses.', 'hhhsssss', 'hhhsmms.', '.hhssss.'],
        ('her', 'down'): ['..hhhh..', '.hhHgHh.', 'hhhhhhh.', 'hhghsss.', 'hhhssss.', 'hhhssess', 'hhhsmms.', '.hhssss.'],
        ('her', 'up'): ['..hhhh..', '.hhHgHh.', 'hhhhhss.', 'hhghses.', 'hhhssss.', 'hhhsssss', 'hhhsmms.', '.hhssss.'],
        ('him', 'on'): ['..hHhh..', '.hhhhHh.', 'hHhhhhh.', 'hhhhsss.', 'hHhsses.', '.hhsssss', '..hsmms.', '..sssss.'],
        ('him', 'down'): ['..hHhh..', '.hhhhHh.', 'hHhhhhh.', 'hhhhsss.', 'hHhssss.', '.hhssess', '..hsmms.', '..sssss.']}
KNEEL = ['..jjjjj.', '.jjjjjjj', 'jJJJJjjj', 'bbbjjjj.']


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def arm(S, who, a, c, far, side, hand):
    b = joint(a, c, side)
    n, s = CLOTH[who]
    if not far:
        S.put((along(a, b, 1.7) | along(b, c, 1.6)) & (S.step >= 0) & (S.name == S.index(n)), n, s - .9)
    S.put(along(a, b, .8) | along(b, c, .98), n, s - 1.2 if far else s + 1.0)
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in hand:
        S.dot(x + i, y + j, SKIN[who][0], SKIN[who][1] - .5 * far)


GRIP = ((1, 0), (2, 0), (1, 1), (2, 1), (2, -1))
OPEN = ((0, 0), (1, 0), (0, -1), (1, -1), (0, -2), (1, -2), (2, 0))
REST = ((0, 0), (1, 0), (0, 1), (1, 1))
FINGER = ((1, 0), (1, 1), (2, 1), (2, 0), (3, 0))


def person(T, who, x, foot, h, lean, look, near, far, hold=None):
    """One person. x: the column of the hips; foot: the row of the shoes; h: the hips above it, 'kneel' for folded legs; lean: columns the shoulders are ahead of the hips; near, far: (wrist, elbow side, hand),
    the wrist from the shoulder; hold: the ramp and step of the piece between the fingers."""
    S, flip = Tones(), who == 'him'
    J, C = LEGS[who], CLOTH[who]
    kneel = h == 'kneel'
    hip = foot - (3.5 if kneel else h)
    sy = hip - float(np.sqrt(6.0 ** 2 - lean ** 2))
    sx = x + lean
    if far:
        arm(S, who, (sx + .6, sy), (sx + .6 + far[0][0], sy + far[0][1]), True, far[1], far[2])
    if kneel:
        S.sprite(KNEEL, x - 3, foot, {'j': J, 'J': (J[0], J[1] - .8), 'b': ('ma_hair', 1.4)})
    else:
        for q, d in ((-1.4, -.9), (.9, 0)):
            knee = (x + q * .6 + (6.5 - h) * 1.0, (hip + foot) / 2)
            S.put((along((x + q * .5, hip), knee, .95) | along(knee, (x + q, foot - 1), .85)) & (YY < foot), J[0], J[1] + d)
            S.put((YY == foot) & (XX >= round(x + q) - 1) & (XX <= round(x + q) + (1 if d else 2)), 'ma_hair', 1.0 if d else 1.8)
    top, low = int(round(sy - 1)), int(round(hip)) - (1 if kneel else 0)
    for y in range(top, low + 1):
        t = (y - top) / max(1, low - top)
        mid = sx + (x - sx) * t
        w = 2.4 + .1 * abs(lean) * (0 < t < 1)
        on = (YY == y) & (XX >= round(mid - w + (y == top) * .8)) & (XX <= round(mid + w - (y == top) * .8))
        S.put(on, C[0], C[1] - 1.0 * (XX <= round(mid - w) + 1) - .4 * (y == low))
    rows = HEAD[who, look]
    s = SKIN[who]
    ink = {'h': ('ma_hair', .8), 'H': ('ma_hair', 2.4), 'g': ('ma_donkeygrey', 3.2), 's': s, 'm': (s[0], s[1] - .8), 'e': ('ma_hair', 0)}
    S.sprite(rows, int(round(sx)) - 4, top - 1 + (abs(lean) > 3.4), ink)
    if near:
        arm(S, who, (sx - .4, sy + .4), (sx - .4 + near[0][0], sy + .4 + near[0][1]), False, near[1], near[2])
        if hold:
            a, b = int(np.floor(sx - .4 + near[0][0] + .5)), int(np.floor(sy + .4 + near[0][1] + .5))
            for i, j in ((3, 0), (4, 0), (3, 1), (4, 1)) if near[2] is GRIP else ((0, -3), (1, -3), (0, -4)):
                S.dot(a + i, b + j, *hold)
    ys, xs = np.nonzero(S.step >= 0)
    for y, c in zip(ys, xs):
        T.dot(64 - c if flip else c, y, S.names[S.name[y, c]], S.step[y, c])


# ---- the room
def room(T, art):
    """A plastered hall in shade; daylight falls on the lower wall and the floor. On the art version the window it comes from, a shelf and the things of the trade."""
    P = PIVOT[art]
    low = np.clip((YY - P + 8) / 8, 0, 1)                                     # daylight on the foot of the wall: no hard line where the floor begins, it would end at a head
    if art:
        wall = 2.3 + 1.6 * np.clip(YY / 38, 0, 1) + 1.3 * low + .9 * np.clip(1 - abs(XX - 4 - .75 * YY) / 13, 0, 1) * (YY < P - 3)
    else:
        wall = np.interp(YY, (0, 12, 25, 31, 37, 44), (.3, .8, 1.6, 2.6, 3.7, 4.1)) + 1.1 * low
    floor = 5.4 + 1.0 * np.clip((YY - P) / 6, 0, 1)
    T.put(YY >= 0, 'ma_tilehall', np.where(YY < P, wall, floor) + .35 * (vn(XX, YY * 1.5, 9, 3) - .5) * (YY > 27 - 27 * art))
    if art:
        T.put((XX >= 5) & (XX <= 17) & (YY >= 3) & (YY <= 18), 'ma_tilehall', 1.6)
        T.put((XX >= 6) & (XX <= 16) & (XX != 11) & (YY >= 4) & (YY <= 17), 'ma_limewhite', 6.4 - (YY - 4) * .12)
        T.put((XX >= 4) & (XX <= 18) & (YY == 19), 'ma_limewhite', 2.8)
        T.put((XX >= 43) & (XX <= 60) & (YY == 17), 'ma_darkwood', 4.6)
        T.put((XX >= 43) & (XX <= 60) & (YY == 18), 'ma_darkwood', 2.6)
        for x, n, w in ((44, 4, 4), (50, 2, 4), (56, 5, 4)):                  # uncut tiles in piles, clay edges out
            for k in range(n):
                T.put((XX >= x + (k * 7 % 3 == 1)) & (XX < x + w + (k * 7 % 3 == 1)) & (YY == 16 - k), 'ma_clayback', 3.4 + (k * 5 % 3) * .7)
        T.sprite(BUCKET, 54, 62, {'r': ('ma_steel', 5.8), 'p': ('ma_limewhite', 5.0), 'q': ('ma_limewhite', 3.6), 'b': ('ma_steel', 4.4), 'd': ('ma_steel', 3.0)})
        T.sprite(CHIPS, 2, 63, {'a': ('ma_clayback', 5.2), 'k': ('ma_clayback', 4.0), 'o': ('ma_clayback', 2.8), 'w': ('ma_wetclod', 5.0), 'p': ('ma_fossilpale', 3.2)})


BUCKET = ['.qqqqq.', 'rpppppr', 'brrrrrd', 'bbbbbdd', '.bbbbd.', '.bbbdd.']   # plaster for the back
CHIPS = ['......kkp.......', '...waakopka.....', '.pkkaowaakkwo..w', 'aakwkkpaokkaak..', '..............ka']          # a heap of cut pieces, clay side up


# ---- what happens, pose by pose
#         first pose: rows the panel covers, how the left point is set
PANEL_AT = {0: (10, None), 1: (10, 'blue'), 4: (5, 'blue'), 5: (0, 'back'), 6: (-6, 'back'), 7: (-13, 'back'), 8: (-19, 'back'), 9: (-25, 'back'), 13: (-25, None), 15: (-25, 'blue'), 22: (-25, None),
            25: (-19, None), 26: (-13, None), 27: (-6, None), 28: (0, None), 29: (5, None), 30: (10, None)}
#         the hands on the edge: rows covered: hips' column, shoe row below the pivot, hips above it, lean, wrist row below the pivot
LIFT = {10: (10, 9, 4.6, 4.2, 6), 5: (10, 9, 5.0, 3.8, 3), 0: (10, 9, 5.8, 3, 0), -6: (11, 7, 6.3, 1.6, -4), -13: (12, 6, 6.5, 1, -6), -19: (13, 5, 6.5, .8, -7), -25: (13, 5, 6.5, .8, -7)}
CHEST = ((2.0, 2.0), 1, REST)
HANG = ((-1.2, 6.5), 1, REST)
#         first pose: hips' column, shoe row below the pivot, hips, lean, look, near arm, far arm
HER_AT = {0: 'set', 1: 'press', 2: 'pat', 3: 'lift', 10: 'back', 11: 'ceiling', 12: 'reach', 13: 'out', 15: 'reach', 16: 'proud', 23: 'floor', 24: 'lift', 31: 'pick'}
HIM_AT = {0: 'wait', 3: 'lift', 10: 'back', 11: 'point', 13: 'back', 17: 'praise', 22: 'back', 23: 'floor', 24: 'lift', 31: 'wait'}


def lifting(P, e):
    x, f, h, lean, y = LIFT[e]
    sy = P + f - h - float(np.sqrt(36 - lean ** 2))
    dx = 18.4 - WIDER[e] - (x + lean)
    return dict(x=x, foot=P + f, h=h, lean=lean, look='down' if e >= 0 else 'on', near=((dx + .4, P + y - sy - .4), 1, GRIP), far=((dx - .6, P + y - 1 - sy), 1, GRIP))


def her(P, p, e):
    s = at_pose(HER_AT, p)
    if s == 'lift':
        return lifting(P, e)
    if s in ('set', 'press', 'pat', 'pick'):
        w = {'set': (5.6, 1.2), 'press': (5.6, 2.8), 'pat': (5.4, .6), 'pick': (3.4, 5.2)}[s]
        return dict(x=12, foot=P + 9, h='kneel', lean=2.4, look='down', near=(w, 1, GRIP), far=((3.4, 5.4), 1, GRIP), hold=SHARD if s in ('set', 'pick') else None)
    if s == 'reach':
        return dict(x=13, foot=P + 4, h=6.5, lean=1, look='on', near=((6.0, -1.8), 1, GRIP), far=None)
    if s == 'out':
        return dict(x=11, foot=P + 5, h=6.5, lean=0, look='down', near=((3.6, .4), 1, GRIP), far=None, hold=('ma_clayback', 3.4) if p == 13 else SHARD)
    return dict(x=11, foot=P + 6, h=6.5, lean=0, look={'ceiling': 'up', 'floor': 'down'}.get(s, 'on'), near=CHEST if s in ('proud', 'back') else HANG, far=None)


def him(P, p, e):
    s = at_pose(HIM_AT, p)
    if s == 'lift':
        return lifting(P, e)
    near = {'wait': CHEST, 'back': HANG, 'point': ((5.8, -1.0), 1, FINGER), 'praise': ((6.2, -2.4), 1, OPEN), 'floor': HANG}[s]
    return dict(x=10 if s != 'wait' else 9, foot=P + 6, h=6.5, lean=0, look='down' if s in ('floor', 'wait') else 'on', near=near, far=None)


def scene(p, art):
    p %= BEATS
    P = PIVOT[art]
    T = Tones()
    room(T, art)
    e, piece = at_pose(PANEL_AT, p)
    blocks(T, P)
    panel(T, P, e, piece)
    if 22 <= p <= 30:
        T.sprite(['tt', 'tt'] if p == 22 else ['tt.', 'ttt'], 17, P - 3 if p == 22 else P + 9, {'t': SHARD})
    person(T, 'him', **him(P, p, e))
    person(T, 'her', **her(P, p, e))
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'face down')


if __name__ == '__main__':
    walls = {'the shaded wall': [(y, pk.shade('ma_tilehall', s)) for y, s in ((0, .3), (12, .8), (25, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
