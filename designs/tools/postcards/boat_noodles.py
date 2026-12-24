"""boat-noodles: a cook in a narrow wooden boat hands tiny bowls of noodle soup up to a landing, and the empty ones grow into a leaning tower; Boat Noodles, for the Thailand series, 13 April 2029, on a 64x64 LED panel.

The picture. A canal in green shade, the far bank in the sun with a wooden house on stilts. A long slim boat with raised ends lies in still water: a basket of greens, the cook, brown, black hair in a net with a low knot, maroon shirt, and a steaming pot. On the other side, a few boards on posts: a young man with wavy dark hair and a mint shirt sits on them cross-legged, and beside him, against the dark trees, stands a tower of tiny bowls.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He drinks a bowl empty, stretches, and sets it on the tower as the tenth. It sways by a pixel. The cook has filled the next one and hands it up; for one pose both hands are on it. While he drinks, the tower leans toward him, and he puts one finger against it without looking. Then a hand in a yellow sleeve comes in from the edge with one more empty bowl and sets it on top, slowly. Now he does look. Everybody holds still. It stands. The cook lifts the ladle: one more? He shuts his eyes and nods.

How the loop closes. A cook needs bowls. He sets his half-full one on the boards, takes the top two off the tower with one hand, brings them before his chest, and hands them down; she lowers them behind the boat's side and dips the ladle for the next, while he takes up his own again and drinks. The tower is back at nine, he has a bowl at his mouth, she has an empty one in her hand, as in frame 0. The sum comes out: each time round two bowls are added, his and the stranger's, and two go back.

The tower. Nine to eleven bowls, each five pixels wide and two high, a light rim over a narrower body in blue, teal, green or orange. Every bowl has its own column; the build stops if the middle of the weight leaves the lowest bowl, or if one bowl stands more than two pixels beside the one below.

The face. Clock and date stand on the shaded trees in the light text pair. Everything that moves lies below row 27, or to the right of column 54, where only the stranger's hand comes in. The art version stands eight rows higher, opens the trees to a pale sky with two coconut palms, and shows more of the canal in front.

Facts, from pages that were read unless it says otherwise. Wikipedia on boat noodles: they were first sold from boats on Bangkok's canals; one person paddled, cooked, served, took the money and washed the bowls; a large bowl would have been hard to hand to a customer on land without a spill (marked there as lacking a source). The Thaiger: vendors ladled soup and handed bowls to customers on the riverbank or between boats; many people eat five, ten or more in a sitting; empty bowls stay on the table, so that the stack is seen to rise. Thairath: small bowls, because the boat rocked and hot soup would have run over the hands. The Thai Junior Encyclopedia: a small paddled sampan is 2 to 5 m long and built of five planks. Shop listings of small bowls, seen in search results only: 11 cm across and 5.5 cm high.

Sizes. He sits 20 px high from the boards to the hair, she shows 18 above the boat's side, which makes some 23 px to the metre. The boat's 59 px are then 2.6 m, at the short end of the range. The landing's boards lie 12 px above the water, half a metre; we found no source for that height. A bowl of 11 cm comes to 2.5 px and is drawn 5 px wide, twice life size, because the tower is what the picture is about.

Where it departs from them. Nobody balances eleven bowls rim on foot; at a table they are nested or stand in several piles. Boat, landing, people and clothes are our own and copy no real ones, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boat-noodles'
FRAMES, SPEED = 48, 200
META = {"title": "Boat Noodles", "category": "creative",
        "description": "Green shade on a canal in Thailand. A cook in a long wooden boat ladles noodle soup into tiny bowls and hands them up to the landing, and the empty ones go on a tower. It leans, one finger holds it. Then somebody adds one more, very slowly, and everybody stops breathing. It stands. One more helping? He nods, and gives the top two bowls back. "
                       "#thailand #noodles #canal #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_palmroof': pk.make_ramp(['#241C28', '#4C3A36', '#7E6248', '#B09262', '#DEC68E', '#FAEEC6']),
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_mangoflesh': pk.make_ramp(['#8C3C10', '#D27412', '#F8A420', '#FFC842', '#FFE684', '#FFFAD8']),
    'th_coconutrice': pk.make_ramp(['#5E5468', '#948A92', '#C6BCB2', '#E8E0CE', '#FAF6E6', '#FFFFFA']),
    'th_dryfield': pk.make_ramp(['#3E2C32', '#74563E', '#AE8850', '#D8B870', '#F2DDA4', '#FFF8DC']),
    'th_teakshade': pk.make_ramp(['#1C121E', '#40262A', '#6E4236', '#A26C4A', '#D8A876', '#FAE2B6']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'th_canalgreen': pk.make_ramp(['#0C2028', '#1A4038', '#386A4C', '#72986A', '#B8CA92', '#F6F4CE']),
    'th_noodleboat': pk.make_ramp(['#1A1220', '#422428', '#74402E', '#AE7244', '#E2B274', '#FCEBC0']),
    'th_noodlebroth': pk.make_ramp(['#2A1218', '#5A2A1E', '#985026', '#D08A3C', '#F4C676', '#FFF2CC']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skindark': pk.make_ramp(['#1A0E1C', '#3C2026', '#66402E', '#946442', '#C49870', '#F2D6B2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('th_leafmorning',)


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. All is laid out in the rows of the face, down to row 72; the art version stands UP rows higher and shows more of the canal in front
UP = {True: 8, False: 0}
LIFT = [0]
FAR = 37                                                                      # the row where the far bank ends and the water begins
DECK = 49                                                                     # the lit row of the landing's boards
RIM = 56                                                                      # the boat's side amidships
SHADE, WATER, WOOD, BOARDS = 'th_jungleshade', 'th_canalgreen', 'th_noodleboat', 'th_raftwood'


class Sheet(Tones):
    """Tones whose single pixels and sprites are given in the rows of the face."""

    def dot(self, x, y, name, step):
        Tones.dot(self, x, y - LIFT[0], name, step)


def bx(x0, y0, x1, y1):
    """A box in the rows of the face, wherever the version puts it."""
    return box(x0, y0 - LIFT[0], x1, y1 - LIFT[0])


# ---- the canal: trees in deep shade above and on the right, the far bank in the sun, green water
PALM = ['....bb.aa...', '.bbbbbaaaa..', 'bba.bbba.aa.', 'b.abb.tba.a.', '.ab...t.ba..', '.b...t...b..', '.....t......', '.....t......', '....t.......', '....t.......', '....t.......', '....t.......']


def bank(T, art):
    r = YY + LIFT[0]
    # the far bank in the sun: pale sky, round trees, grass; on the face the trees reach up behind the near ones
    T.put(YY >= 0, 'th_leafmorning', whole(np.interp(r, (8, 22, 30), (8.4, 8.0, 7.6)), 4))
    top = 31 - 2.6 * vn(XX / 5.5, 0 * XX, 1.0, 3) - 1.6 * vn(XX / 2.2, 0 * XX, 1.0, 4) - (6 if art else 1) * vn(XX / 9.0, 0 * XX, 1.0, 8) - (0 if art else 4)
    mass = vn(XX / 3.4, r / 2.4, 1.0, 5)
    T.put(r >= np.round(top), 'th_leafmorning', whole((4.8 if art else 5.2) + 1.2 * (mass > .58) - 1.1 * (mass < .34), 2))
    if art:                                                                   # two coconut palms stand out over them, pale with distance
        T.sprite(PALM, 14, 31, dict(a=('th_leafmorning', 4.4), b=('th_leafmorning', 5.4), t=('th_dryfield', 4.6)))
        T.sprite(PALM[:-3], 24, 31, dict(a=('th_leafmorning', 5.0), b=('th_leafmorning', 5.8), t=('th_dryfield', 5.2)), True)
    T.put((r >= 35) & (r < FAR), 'th_leafmorning', 6.2)
    T.put(r == FAR - 1, 'th_dryfield', 4.0)
    # a wooden house on stilts over there, in the sun
    T.put(bx(0, 25, 4, 26), 'th_palmroof', 6.4)
    T.put(bx(0, 27, 7, 28), 'th_palmroof', 5.6)
    T.put(bx(0, 29, 11, 30), 'th_palmroof', whole(5.0 - .8 * (r == 30), 2))
    T.put(bx(0, 31, 9, 33), 'th_teakshade', whole(6.4 - 1.0 * (r == 31), 2))
    T.put(bx(3, 32, 5, 33), 'th_teakshade', 3.0)
    T.put(bx(0, 34, 11, 34), 'th_raftwood', 7.0)
    for x in (2, 7, 11):
        T.put(bx(x, 35, x, FAR), 'th_teakshade', 3.6)
    # the water: the bright bank upside down in it, greener and darker toward the front, a few soft level lines
    s = np.interp(r, (FAR, 42, 50, 58, 72), (8.4, 7.8, 6.8, 5.0, 3.6))
    line = vn(XX / 9.0, r * 1.7, 1.0, 21)
    T.put(r >= FAR, WATER, whole(s + .7 * (line > .74) - .6 * (line < .24), 2))


CROWN = {False: ((0, 28), (5, 27), (9, 29), (14, 27), (19, 28), (24, 27), (29, 29), (33, 28), (38, 29), (43, 28), (48, 29), (50, 34), (52, 39), (64, 41)),
         True: ((0, 17), (4, 18), (9, 15), (14, 16), (19, 13), (25, 14), (30, 13), (35, 17), (40, 19), (44, 23), (47, 28), (50, 34), (52, 39), (64, 41))}


def shade(T, art):
    """The near trees: a roof of leaves over the top, and down the right side behind the landing."""
    r = YY + LIFT[0]
    edge = np.interp(XX, *zip(*CROWN[art])) + (2.2 - 1.6 * ((XX > 36) & (XX < 50) & (not art))) * (vn(XX / 1.5, 0 * XX, 1.0, 31) - .5)
    on = r <= np.round(edge)
    s = np.interp(YY if not art else r, (0, 12, 25, 32, 44), (1.5, 1.9, 2.6, 2.8, 2.2))
    mass = vn(XX / 7.0, r / 4.4 + XX / 40, 1.0, 46)
    T.put(on, SHADE, whole(s + .3 * (mass > .6) - .3 * (mass < .36), 4))
    rim = on & (r > np.round(edge) - 1.5) & (vn(XX / 1.3, r / 1.3, 1.0, 35) > .5) & (r > 27 - 20 * art) & (art | (XX < 37) | (XX > 49))
    T.put(rim, SHADE, 4.0)
    side = (XX >= 51 + 1.6 * (vn(0 * XX, r / 2.0, 1.0, 37) - .5)) & (r > 34) & (r < DECK)
    T.put(side, SHADE, whole(1.6 + .5 * (vn(XX / 3.0, r / 3.0, 1.0, 39) > .62), 2))


# ---- the landing: boards on posts, low over the water
def landing(T):
    r = YY + LIFT[0]
    T.put(bx(34, DECK + 3, 63, 61), WATER, whole(1.4 + .3 * (np.mod(r, 3) == 0), 2))
    for x in (35, 48, 61):
        T.put(bx(x, DECK + 3, x + 1, 61), BOARDS, 2.0)
    T.put(bx(33, DECK, 63, DECK), BOARDS, 7.6)
    T.put(bx(33, DECK + 1, 63, DECK + 1), BOARDS, 4.6)
    T.put(bx(34, DECK + 2, 63, DECK + 2), BOARDS, 2.4)
    for x in (39, 45, 53, 60):
        T.put(bx(x, DECK, x, DECK + 1), BOARDS, 3.6)


# ---- the boat
def sheer(x):
    """The row of the boat's side at column x: level amidships, sweeping up at both ends."""
    d = np.maximum(0, np.maximum(13 - x, x - 47)) / 12
    return np.round(RIM - 3.4 * d ** 1.7)


STEM, STERN = 59, 1


def boat(T):
    r = YY + LIFT[0]
    top = sheer(XX)
    keel = np.round(60 - 5.0 * (np.maximum(0, np.maximum(7 - XX, XX - 51)) / 8) ** 1.6)
    on = (XX >= STERN) & (XX <= STEM) & (r >= top) & (r <= np.maximum(keel, top + 1))
    # its reflection, darker than the water and broken by level gaps
    gap = vn(XX / 6.0, r * 1.9, 1.0, 51)
    depth = r - 61
    T.put((depth >= 0) & (depth < 7) & (XX > 5 + depth * .8) & (XX < 55 - depth * .8) & (gap > np.where(depth < 2, 0, .16 + .09 * depth)), WATER, whole(1.4 + .22 * depth, 2))
    T.put(on, WOOD, whole(3.6 - .5 * (r - top > 2) - .7 * (r - top > 3), 2))
    T.put(on & (r == top), WOOD, 6.4)
    T.put(on & (r == top + 1), WOOD, 2.6)
    T.put((r == 61) & (XX >= 6) & (XX <= 54), WATER, 1.0)


POT = (28, 48)                                                                # its middle column and the row of its rim


def pot(T, p):
    x, y = POT
    T.sprite(['.kkkkkkkkk.', 'RRRRRRRRRRR', '.sSSssssdd.', '.sSSssssdd.', '.sSSssssdd.', '.sSssssddd.', '.ssssssddd.', '.ssssssddd.', '.sssssdddd.'], x - 5, y + 8,
             dict(k=('th_noodlebroth', 1.6), R=('th_railshine', 7.4), s=('th_railshine', 4.4), S=('th_railshine', 6.2), d=('th_railshine', 3.2)))


def stern_goods(T):
    """Behind the cook: a basket of greens, and clean bowls waiting in a low pile."""
    T.sprite(['..g.G..', '.gGgGg.', 'gGgGgGg', 'WwWwWwW', 'wWwWwWw', 'WwWwWwW'], 2, 56, dict(g=('th_awninglime', 3.0), G=('th_awninglime', 4.6), W=('th_dryfield', 5.6), w=('th_dryfield', 3.8)))


# ---- bowls. W rim, b body, o its shaded side; full ones: s soup, n noodles, g a leaf
GLAZE = (('th_awningsky', 4.0), ('th_awningsky', 4.0), ('th_mangoflesh', 2.4), ('th_awninglime', 3.0), ('th_parasolteal', 4.6))
RIMS = ('th_coconutrice', 7.4)


def bowl(T, x, foot, kind=0, full=0, wide=0):
    """One tiny bowl, five wide and two high, x its first column; full: what stands in it, up to the rim; wide: a pixel wider on the left."""
    ramp, s = GLAZE[kind % 5]
    ink = dict(W=RIMS, w=(RIMS[0], 5.0), b=(ramp, s), o=(ramp, s - 1.0), s=('th_noodlebroth', 5.0), n=('th_mangoflesh', 8.0), g=('th_awninglime', 4.2))
    rows = (['.ngs.'] if full else []) + ['WssnW' if full else 'WWWWw', '.bbo.']
    T.sprite([q[0] + q[1] + q[1:] for q in rows] if wide else rows, x - wide, foot, ink)


# the tower: how far each bowl stands beside the lowest one, foot first, when nothing leans (each keeps it when the tower sways); and how far the top leans
CROOKED = (0, 1, 1, 0, 1, 2, 2, 1, 1, 0, 1)
STACK = (0, 4, 0, 2, 3, 0, 2, 0, 4, 0, 2)                                       # the glaze of each, foot first
FOOT = 56                                                                     # first column of the lowest bowl
LEAN = {0: 0, 6: 1, 7: -1, 8: 0, 10: -1, 12: -2, 13: -3, 16: -2, 18: -1, 19: -2, 20: -1, 22: 0}
COUNT = {0: 9, 6: 10, 18: 11, 27: 9}


def tower_at(p):
    """First column of every bowl, foot first. The middle of the weight stays over the foot of the lowest bowl, or the build stops."""
    n, lean = at_pose(COUNT, p), at_pose(LEAN, p)
    xs = [FOOT + CROOKED[i] + int(np.sign(lean) * np.floor(abs(lean) * (i / 10) ** 1.2 + .5)) for i in range(n)]
    if abs(np.mean(xs) - xs[0]) > 1.5 or max(abs(a - b) for a, b in zip(xs, xs[1:])) > 2:
        raise ValueError(f'the tower would fall at pose {p}: {xs}')
    return xs


def tower(T, p):
    for i, x in enumerate(tower_at(p)):
        bowl(T, x, DECK - 1 - 2 * i, STACK[i], wide=int(i == 0))               # the lowest is a little larger


# ---- arms: two bones of one length for each person, two pixels thick
def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def limb(T, a, b, ink, dark):
    """A line two pixels thick: its lower or right-hand pixel is the darker one."""
    flat = abs(b[0] - a[0]) > abs(b[1] - a[1])
    for x, y in stroke(a, b):
        T.dot(x + (not flat), y + flat, *dark)
    for x, y in stroke(a, b):
        T.dot(x, y, *ink)


BONE = {'cook': 5.2, 'man': 5.8}


def arm(T, who, a, c, side, hand=('ss', 'ss'), folded=False):
    """An arm from shoulder a to hand c: a sleeve over most of the upper arm, elbow, forearm, and a hand wider than the wrist. Folded: the forearm comes back up in front of the sleeve."""
    C, b = WHO[who], elbow(a, c, BONE[who], side)
    ramp, s = C['s']
    skin, dark = (ramp, s + .5), (ramp, s - .6)
    limb(T, b, c, skin, dark)
    t = .9 if who == 'cook' else .7
    end = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    limb(T, end, b, skin, dark)
    limb(T, a, end, C['C'], C['d'])
    if folded:                                                                # the loose sleeve shows a row above it
        limb(T, (a[0], a[1] - 1), (end[0], end[1] - 1), C['C'], C['d'])
        limb(T, b, c, skin, dark)
    grip(T, who, c, hand)


def grip(T, who, c, hand=('ss', 'ss')):
    """A hand by itself, its first pixel at c."""
    ramp, s = WHO[who]['s']
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for j, row in enumerate(hand):
        for i, ch in enumerate(row):
            if ch == 's':
                T.dot(x + i, y + j, ramp, s + .8 - .5 * j)


# ---- the people. h hair, H its light, s skin, S lit, n nose, m mouth, e eye, c shirt, C lit, d shade, t trousers
def ink(ramp, skin, hair, shirt, tone, legs, lt):
    return dict(s=(ramp, skin), S=(ramp, skin + .6), n=(ramp, skin + .5), m=(ramp, skin - .7), z=(ramp, skin - 2.2), e=('th_hair', 0), h=('th_hair', hair), H=('th_hair', hair + 1.4),
                c=(shirt, tone), C=(shirt, tone + 1.0), d=(shirt, tone - 1.2), t=(legs, lt), u=(legs, lt + 1.0), T=(legs, lt - 1.0))


WHO = {'cook': ink('th_skinbrown', 5.4, .5, 'th_parasolred', 1.6, 'th_denim', 2.0),
       'man': ink('th_skinfair', 5.8, 1.4, 'th_parasolteal', 6.4, 'th_denim', 2.4),
       'other': ink('th_skindark', 5.4, .5, 'th_showergold', 4.4, 'th_denim', 2.4)}

# heads three quarters to the right; turned round they look to the left
COOK = {'pot': ['..hhhhh..', '.hHHhhhh.', 'hhHhhhhhh', 'hhhhsssSh', 'hhsssssSs', '.hsesseS.', '.ssssnSs.', '.sssmmS..', '..ssss...'],
        'him': ['..hhhhh..', '.hHHhhhh.', 'hhHhhhhhh', 'hhhhsssSh', 'hhsesseSs', '.hsssssS.', '.ssssnSs.', '.sssmmS..', '..ssss...'],
        'grin': ['..hhhhh..', '.hHHhhhh.', 'hhHhhhhhh', 'hhhhsssSh', 'hhsesseSs', '.hsssssS.', '.ssssnSs.', '.ssmmmS..', '..ssss...']}
MAN = {'look': ['..hHhhhh.', '.hHhhHhhh', 'hhhhhhhhh', 'hhhsshsSh', 'hsssssssh', '.sesseSs.', '.ssssnSs.', '.sssmmS..', '..sssS...'],
       'grin': ['..hHhhhh.', '.hHhhHhhh', 'hhhhhhhhh', 'hhhsshsSh', 'hsssssssh', '.sesseSs.', '.ssssnSs.', '.ssmmmS..', '..sssS...'],
       'front': ['..hHhhhh.', '.hHhhHhh.', 'hhhhhhhhh', 'hhshssshh', 'hsssssssh', '.sesssesS', '.sssnsss.', '.ssmmsss.', '..sssss..']}

MAN['nod'] = [q.replace('e', 'z') for q in MAN['grin']]
MAN['side'] = ['..HHhhh..', '.hHhhHhh.', 'hhhhhhhhh', '.SShshhhh', '.Sesshhhh', 'nSsssshhh', '.mmssssh.', '.Ssssss..', '...ssss..']
COOK['up'] = ['..hhhhh..', '.hHHhhhh.', 'hhHhhhhhh', 'hhhhsssSh', 'hhsesseSs', '.hsssssS.', '.ssssnSs.', '.ssssmS..', '..ssss...']
GAZE = {0: 'pot', 6: 'him', 11: 'pot', 14: 'up', 23: 'grin', 26: 'him', 31: 'pot'}
COOK_X, COOK_NECK = 10, 46                                                    # first column of the cook's trunk, and its first row


def cook(T, p):
    x, y = COOK_X, COOK_NECK
    T.sprite(['..CCccccd.', '.CCccccccd', 'CCccccccdd', 'CCccccccdd', 'CCccccccdd', 'CCccccccdd', 'CCccccccdd', '.CcccccCd.', '.Ccccccdd.', '.Ccccccdd.', '.Ccccccdd.'], x, y + 10, WHO['cook'])
    T.sprite(['.hh', 'hHh', '.hh'], x - 1, y - 3, WHO['cook'])
    T.sprite(COOK[at_pose(GAZE, p)], x + 1, y - 1, WHO['cook'])


# the ladle by pose: where the hand is, where the ladle's bowl is, what it does
LADLE = {0: ((27, 44), (30, 48), 'in'), 2: ((27, 42), (29, 46), 'full'), 3: ((25, 41), (22, 46), 'pour'), 5: ((27, 44), (30, 48), 'in'), 6: (None, None, 'rest'),
         12: ((27, 44), (30, 48), 'in'), 14: ((27, 43), (29, 47), 'full'), 23: ((26, 41), (28, 45), 'full'), 26: (None, None, 'rest')}


def ladle(T, hand, end, how):
    metal, light = ('th_railshine', 6.0), ('th_railshine', 8.0)
    if how == 'rest':
        T.dot(32, 47, *metal)
        T.dot(33, 46, *metal)
        return
    for q in stroke((hand[0] + 1, hand[1] - 1), (end[0] + (how != 'pour'), end[1] - 1)):
        T.dot(*q, *metal)
    if how != 'in':
        T.sprite(['Lssl', '.ll.'], end[0] - 1, end[1] + 1, dict(L=light, l=metal, s=('th_noodlebroth', 5.4)))


def cook_arms(T, p):
    x, y = COOK_X, COOK_NECK
    L, R = (x - .5, y + 1.5), (x + 8.9, y + 1.5)
    hand, end, how = at_pose(LADLE, p)
    # what she holds up on the left hand: the bowl she is filling
    if p < 6:
        arm(T, 'cook', L, (17, 51), 1, ('ss', 'ss'))
        bowl(T, 18, 51, 0, p >= 4)
        grip(T, 'cook', (17, 51))
    else:
        arm(T, 'cook', L, (x, 55), 1)
    ladle(T, hand, end, how)
    if hand:
        arm(T, 'cook', R, hand, 1)
        if how == 'pour':                                                     # tipped over the bowl, in front of the sleeve
            ladle(T, hand, end, how)
            grip(T, 'cook', hand)
            for q in (48, 49):
                T.dot(21, q, 'th_noodlebroth', 5.4)
    else:
        give = {6: (22, 47), 7: (24, 46), 8: (27, 44), 9: (28, 43), 10: (27, 46), 11: (24, 48), 26: (24, 48), 28: (27, 45), 29: (28, 43), 30: (25, 47), 31: (21, 51)}
        c = at_pose(give, p)
        arm(T, 'cook', R, c, 1)
        if p < 10:
            bowl(T, c[0] + 1, c[1], 0, 1)
            grip(T, 'cook', c)
        if p in (30, 31):
            for k in (0, 1):
                bowl(T, c[0] + 1, c[1] - 2 * k, 2 * k)
            grip(T, 'cook', c)


MAN_X, MAN_NECK = 39, 39


UPRIGHT = {0: 0, 5: 1, 7: 0, 26: 1, 27: 0}                                      # he straightens up by a row for the top of the tower


def man(T, p):
    up = at_pose(UPRIGHT, p)
    x, y = MAN_X, MAN_NECK - up
    T.sprite(['..CCccccd.', '.CCccccccd', 'CCccccccdd', 'CCccccccdd', 'CCccccccdd', 'CCccccccdd', '.CcccccCd.', '.Ccccccdd.', '.Ccccccdd.', '.Ccccccdd.', '.Ccccccdd.'][:10 + up], x, DECK - 1, WHO['man'])
    # he sits cross-legged on the boards: two knees and the shins folded in front; under both forearms the right knee lies a row lower
    T.sprite(['..uut..........' if p == 27 else '..uut.....ttt..', '.uuttttttttttT.', 'uttttttTTttttTT', '.TTTTTTttTTTTT.'], x - 2, DECK - 1, WHO['man'])
    face, turned = at_pose({0: ('side', 1), 3: ('look', 0), 8: ('look', 1), 12: ('side', 1), 18: ('look', 0), 23: ('look', 1), 24: ('nod', 1), 25: ('grin', 1), 26: ('look', 0), 27: ('front', 0), 28: ('look', 1), 31: ('side', 1)}, p)
    T.sprite(MAN[face], x + (0 if turned else 1), y - 1 + (p == 24), WHO['man'], bool(turned) and face != 'side')


def man_arms(T, p):
    up = at_pose(UPRIGHT, p)
    x, y = MAN_X, MAN_NECK - up
    L, R = (x - .5, y + 1.5), (x + 8.9, y + 1.5)
    rest_l, rest_r = (39, 47), (48, 47)
    if 26 <= p < 30:                                                          # the half-full bowl waits beside him on the boards
        bowl(T, 33, DECK - 1, 1, 1)
    if p < 3 or 12 <= p < 18 or p == 31:                                      # drinks out of the bowl in his left hand
        c = (36, 40)
        arm(T, 'man', L, c, -1)
        ramp, s = GLAZE[1]
        T.sprite(['WW...', 'bbW..', 'bbbW.', '.oobW'], 35, 38, dict(W=RIMS, b=(ramp, s), o=(ramp, s - 1)))
        grip(T, 'man', c)
        hold(T, R, p, rest_r)
    elif p < 8:
        if p == 3:                                                            # the empty bowl lowered to his chest, the elbow beside the trunk
            arm(T, 'man', L, (39, 41), 1, folded=True)
        else:
            arm(T, 'man', L, rest_l, 1)
        c = {3: rest_r, 4: (50, 35), 5: (54, 30), 6: (54, 30), 7: (51, 33)}[p]
        if p == 3:
            bowl(T, 41, 42, 0)
            grip(T, 'man', (39, 41), ('ss.', 'sss'))
        elif p < 6:
            bowl(T, c[0] + 1, c[1], 0)
        arm(T, 'man', R, c, -1 if p == 3 else 1)
    elif p < 12:
        c = {8: (33, 41), 9: (33, 42), 10: (33, 41), 11: (34, 40)}[p]
        arm(T, 'man', R, rest_r, -1)
        if p > 8:
            bowl(T, c[0] - 4, c[1] + (p == 9), 1, 1)
        arm(T, 'man', L, c, -1)
    elif p < 26 or p == 30:                                                   # the bowl lowered, half full
        c = (33, 41)
        bowl(T, c[0] - 4, c[1], 1, 1)
        arm(T, 'man', L, c, -1)
        hold(T, R, p, rest_r)
    elif p == 26:
        arm(T, 'man', L, (37, 46), 1)
        arm(T, 'man', R, (54, 30), 1)
    elif p == 27:                                                             # the two from the top, in both hands before his chest
        arm(T, 'man', L, (39, 41), 1, folded=True)
        arm(T, 'man', R, (47.6, 41.1), -1, folded=True)
        bowl(T, 42, 44, 0)
        bowl(T, 42, 42, 2)
        grip(T, 'man', (39, 41), ('sss.', 'sss.', '...s'))                    # a finger of each hand under the rim of the lower one
        grip(T, 'man', (46, 41), ('.ss', '.ss', 's..'))
    else:
        arm(T, 'man', R, rest_r, -1)
        c = (33, 41) if p == 28 else (33, 42)
        bowl(T, c[0] - 4, c[1] + (p == 29), 0)
        bowl(T, c[0] - 4, c[1] - 2 + (p == 29), 2)
        arm(T, 'man', L, c, -1)


def hold(T, a, p, rest):
    """His right arm: one finger against the tower as long as it leans on him, else the hand on his knee."""
    if 13 <= p < 22:
        arm(T, 'man', a, (tower_at(p)[8] - 3, 31), 1, ('sss', 'ss.', 'ss.'))
    else:
        arm(T, 'man', a, rest, -1)


def guest(T, p):
    """The second customer: one hand, forearm and sleeve from the edge of the picture, with one more empty bowl."""
    if not 15 <= p <= 20:
        return
    x, y = {15: (62, 24), 16: (61, 24), 17: (59, 25), 18: (59, 28), 19: (60, 27), 20: (62, 25)}[p]
    if p < 18:
        bowl(T, x - 4, y, 2)
    skin, C = WHO['other']['s'], WHO['other']
    T.dot(x + 1, y, skin[0], skin[1] + .5)
    T.dot(x + 1, y + 1, skin[0], skin[1] - .5)
    for k in range(1, 8):                                                     # the sleeve, three rows deep, falls away toward the edge
        for j, part in enumerate('Ccd'):
            T.dot(x + 1 + k, y + (k + 1) // 3 + j, *C[part])
    grip(T, 'other', (x, y - 1), ('ss', 'ss', 'ss'))


# ---- steam: wide pale wafts that rise from the pot, grow and dissolve
def steam(T, p):
    r = YY + LIFT[0]
    lift = np.zeros((N, N))
    for i in range(4):
        t = np.mod(p / 32 * 2 + i / 4, 1)
        cx, cy = POT[0] + (i % 2 * 2 - 1) * 1.5 + 2.2 * np.sin(i * 2 + t * 3), 46 - 13 * t
        d = ((XX - cx) / (2.6 + 3.2 * t)) ** 2 + ((r - cy) / (1.4 + 1.6 * t)) ** 2
        lift = np.maximum(lift, np.clip(1.25 - d, 0, 1) * np.sin(np.pi * min(1, t * 1.08)) * 3.4)
    on = (lift > .4) & (XX > 21) & (XX < 38) & (r > 28) & (r < 48)
    T.step[on] = np.minimum(9.6, T.step + whole(lift, 2))[on]


def scene(p, art):
    p %= BEATS
    LIFT[0] = UP[art]
    T = Sheet()
    bank(T, art)
    shade(T, art)
    steam(T, p)
    landing(T)
    tower(T, p)
    guest(T, p)
    man(T, p)
    stern_goods(T)
    cook(T, p)
    pot(T, p)
    boat(T)
    man_arms(T, p)
    cook_arms(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'boat noodles')


if __name__ == '__main__':
    walls = {'the trees': [(y, pk.shade(SHADE, s)) for y, s in ((0, 1.5), (12, 1.9), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
