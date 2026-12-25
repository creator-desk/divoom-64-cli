"""paper-umbrellas: high noon in a yard at Bo Sang; dozens of paper umbrellas dry open like a field of flowers, a painter puts a bird on one with three strokes, and a black cat goes from shade to shade. Part of the Thailand series, for 11 April 2029, on a 64x64 LED panel.

The picture. We look down into the yard from above, southward. Round umbrellas in red, teal, violet, yellow and pink lie open on pale hot earth, each on one point of its rim and the end of its handle, each with its own round shadow in a bit of its own colour. The farther they lie, the smaller and flatter they look and the closer their rows, as far as the trees behind the yard. On the right, against the dark teak wall of the house, a woman of about sixty with white hair in a low knot and an indigo shirt sits on a low stool. A plain straw-coloured umbrella stands before her with its paper toward us. One hand holds its rim, the other a short brush; beside the stool stand the water pot and two folded umbrellas.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; frame 0 shows pose 10). The cat comes in under the violet umbrella, tries the hot earth with a paw, thinks better of it, then runs across to the red one. Meanwhile the brush makes three strokes: a body, a wing, a tail, and it is a bird. At the edge of the red shade the cat tries the ground again. The next shade is too far. It sits down and waits. The painter stands the finished umbrella on its low bamboo post to dry; its shadow spreads over the hot ground until one hurried step will do, and the cat walks in under it and falls asleep beneath the bird.

How the loop closes. The noon sun dries it. The painter folds the umbrella, bird and all, and with it the shade folds away: the cat wakes in the sun and runs back the way it came, from shade to shade and out at the left. The painter leans the folded umbrella on the wall in the place of a plain one, opens that, takes her brush out of the water, and the cat looks in again from the left. One umbrella goes to the wall and one comes from it; the row of folded ones runs on beyond the edge of the picture.

The umbrellas are solids, not stamps. A rim and a tip are placed in three dimensions, turned to their lean, projected and shaded by the noon sun; ribs show as wedges of one colour, seven tenths of a step apart at most on the large ones, and the shadow is the outline of the same rim thrown on the ground. The painter's umbrella is the same solid in four attitudes: on its rim for painting, then lifted onto its post in three moves; half open and folded it is drawn by hand. The umbrellas behind the front row on the art version are plain ovals, half lit and half in shade, each on its strip of shadow, the nearer ones over the farther.

The face. The teak wall of the house in shade stands behind the yard as well and carries the clock and the date with the light text pair; nothing on it moves. The painter, her umbrella, the cat and the two large umbrellas at the left keep the size and place they have on the art version; the field behind them has fewer rows.

Facts, each from a page that was read. Wikipedia on the oil-paper umbrella: Bo Sang's village cooperative made umbrellas of 14, 16, 18, 20, 35 and 40 inches and larger; the paper comes from the bark of the sa tree, a kind of mulberry; every umbrella is painted by hand, with scenery, animals, people and flowers. The travel pages of Outlook India: the frame is bamboo, the paper is put on it and gets a moment in the sun before it is painted, oil polish keeps the rain out, and the colours are purple, pink, lime, blue, yellow, white, red and green. The travel site thrillingtravel.in: the umbrellas are left in the sun to dry, and acrylic paint has replaced the natural colours. Wikipedia on the cat: 46 cm from head to rump on average, 23 to 25 cm high, with a tail of 30 cm. The sun of 11 April at 19 degrees north stands about ten degrees south of the zenith at noon, by our own reckoning, so the shadows fall almost straight down and a little toward us.

Sizes. Seated on a low stool the painter is 20 px high, about 19 px to the metre. The large umbrellas in the yard are 18 px across, 0.95 m, between the 35 and the 40 inch size; the one she paints is 21 px, 1.1 m, a little over the 40 inch size. The cat is 11 px long as it walks with its tail up, a little over half a metre, and 4 px high at the back; its head is 4 px long. The bird is 9 by 6 px, about 47 cm.

Where it departs from them. An umbrella dries, folds and makes way for the next in seconds. The water pot stands for all the paints. Real umbrellas have far more ribs than the ten shown here. The bird, the colours, the yard and the painter are ours and copy nobody's; there is no writing anywhere.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'paper-umbrellas'
FRAMES, SPEED = 48, 200
META = {"title": "Paper Umbrellas", "category": "creative",
        "description": "High noon in a yard at Bo Sang, near Chiang Mai in Thailand. Dozens of round paper umbrellas dry open in the sun like a field of flowers. A painter puts a bird on one of them with three strokes of her brush. A small black cat goes from shade to shade and tries the hot ground with a paw. At the last gap it is stuck, until the painter lets the finished umbrella down to dry and its shadow reaches over. The cat naps under the bird, until the umbrella is folded. "
                       "#thailand #umbrellas #cat #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_palmroof': pk.make_ramp(['#241C28', '#4C3A36', '#7E6248', '#B09262', '#DEC68E', '#FAEEC6']),
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_yardnoon': pk.make_ramp(['#503C46', '#8A6C60', '#C09E80', '#E4CAA4', '#F8EACA', '#FFFDF0']),
    'th_teakshade': pk.make_ramp(['#1C121E', '#40262A', '#6E4236', '#A26C4A', '#D8A876', '#FAE2B6']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_shadered': pk.make_ramp(['#4E303D', '#8C5653', '#C7856C', '#E9B58F', '#FADDBC', '#FFF9EA']),
    'th_shadeteal': pk.make_ramp(['#3C3A46', '#676A62', '#949D84', '#C1C9A7', '#E6E9CB', '#FCFDEE']),
    'th_shadeviolet': pk.make_ramp(['#453249', '#7A5B6A', '#B08A90', '#D8B9B2', '#F1E0D3', '#FEFAF2']),
    'th_shadegold': pk.make_ramp(['#543E38', '#917149', '#CBA662', '#EBCF89', '#FAECB9', '#FFFDE9']),
    'th_plainpaper': pk.make_ramp(['#7A5638', '#B88C54', '#E0BC78', '#F6DE9E', '#FFF0C6', '#FFFCEC']),
    'th_birdblue': pk.make_ramp(['#0E1434', '#1E3068', '#2C5C9C', '#5C94C4', '#A8CCDE', '#EAF4F2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


# ---- an umbrella as a solid: x to the right, y toward us, z up, seen from 50 degrees above the ground
DOWN, UP = .766, .643                                                         # how many rows a pixel toward us, and a pixel up, comes to
SUN = np.array([.08, -.18, .98])                                              # the noon sun of April at Chiang Mai stands ten degrees off the zenith; we look south
PAPER = {'red': ('th_parasolred', 5.0, 'th_shadered'), 'teal': ('th_parasolteal', 4.6, 'th_shadeteal'), 'violet': ('th_parasolviolet', 5.2, 'th_shadeviolet'),
         'gold': ('th_showergold', 5.0, 'th_shadegold'), 'pink': ('th_awningpink', 5.4, 'th_shadered'), 'plain': ('th_plainpaper', 6.6, 'th_shadegold')}


class Umbrella:
    """An open paper umbrella that lies on one point of its rim and the end of its handle. x, g: the ground under its middle; r: its radius; way: the side it leans to, in degrees (0 right, 90 toward us, 180 left);
    tilt: how far it leans; lift: how far it stands off the ground."""

    def __init__(self, x, g, r, way, paper, tilt=46, lift=0.0, ribs=10, eye=(DOWN, UP), flat=72, stem=1.35):
        self.x, self.g, self.r, self.paper, self.ribs, self.eye, self.stem = x, g, r, paper, ribs, eye, stem
        a, t = np.radians(way), np.radians(tilt)
        self.n = np.array([np.sin(t) * np.cos(a), np.sin(t) * np.sin(a), np.cos(t)])
        rib, spread = r * 1.05, np.radians(flat)
        self.rim, self.tall = rib * np.sin(spread), rib * np.cos(spread)
        u = np.cross(self.n, [0, 0, 1.0])
        u = u / np.hypot(*u[:2]) if np.hypot(*u[:2]) > 1e-6 else np.array([1.0, 0, 0])
        self.u, self.v = u, np.cross(self.n, u)
        self.c = np.array([0, 0, self.rim * np.sin(t) + lift])

    def point(self, q):
        return self.x + q[0], self.g + q[1] * self.eye[0] - q[2] * self.eye[1]

    def around(self, k):
        a = 2 * np.pi * (k + .25) / self.ribs
        return np.cos(a) * self.u + np.sin(a) * self.v

    def shadow(self, T, deep=2.4):
        """Straight below, a hand's width toward us: the outline of the rim on the ground, with a bit of the paper's colour."""
        flat = lambda q: (self.x + q[0] - q[2] * SUN[0] / SUN[2], self.g + (q[1] - q[2] * SUN[1] / SUN[2]) * self.eye[0])
        on = poly([flat(self.c + self.rim * self.around(k / 2)) for k in range(2 * self.ribs)])
        T.put(on, PAPER[self.paper][2], deep)

    def draw(self, T, soft=.35, knob=True, pale=0.0):
        ramp, tone, _ = PAPER[self.paper]
        tone += pale
        foot = self.c - self.n * min(self.c[2] / self.n[2], self.stem * self.r)            # the end of the handle, on the ground or in the air
        for x, y in stroke(self.point(self.c), self.point(foot)):
            T.dot(x, y, 'th_raftwood', 3.0)
        top = self.c + self.tall * self.n
        slope = np.arctan2(self.tall, self.rim)
        on = np.zeros((N, N), bool)
        for k in range(self.ribs):
            pts = [self.point(top)] + [self.point(self.c + self.rim * self.around(k + i / 3) * (1 if i in (0, 3) or self.r < 6 else .94)) for i in range(4)]
            out = self.around(k + .5) * np.sin(slope) + self.n * np.cos(slope)
            if out[1] * self.eye[1] + out[2] * self.eye[0] <= 0:                              # this side of it is turned away from us
                continue
            part = poly(pts) & ~on
            T.put(part, ramp, whole(tone + 3.0 * (float(out @ SUN) - .72) + (soft if k % 2 else -soft), 4))
            on |= part
        T.step[on & ~shifted(on, 0, -1)] -= .8                                # the rim's thickness along its lower edge
        if knob:
            x, y = self.point(top)
            T.dot(x, y, 'th_raftwood', 1.6)
            T.dot(x, y + 1, 'th_raftwood', 2.6)
        return on


# ---- the yard
FIELD = {True: [(2, 44, 'pink', 20), (18, 44, 'teal', 170), (31, 44, 'gold', 165)],
         False: [(1, 32, 'red', 30), (7, 31, 'gold', 170), (13, 32, 'violet', 10), (19, 31, 'teal', 150), (25, 32, 'pink', 40), (31, 31, 'gold', 190), (36, 32, 'red', 20), (41, 31, 'violet', 160),
                 (-2, 36, 'teal', 20), (7, 37, 'pink', 160), (16, 36, 'gold', -10), (25, 37, 'red', 150), (33, 36, 'violet', 30), (40, 37, 'pink', 200),
                 (3, 43, 'gold', 170), (18, 44, 'violet', 10), (31, 43, 'teal', 165)]}
# behind them on the art version: (left column, top row, width, height, paper, tilt, the side its light comes from), far to near; the farther, the smaller and flatter
FAR = [(-1, 17, 5, 2, 'gold', 0, 1), (10, 17, 6, 2, 'red', 0, 1), (17, 17, 5, 2, 'gold', 0, -1), (27, 17, 4, 2, 'violet', 0, -1), (32, 17, 6, 2, 'teal', 0, 1),
       (42, 17, 4, 2, 'red', 0, 1), (5, 18, 4, 2, 'teal', 0, -1), (23, 18, 5, 2, 'pink', 0, -1), (38, 18, 4, 2, 'gold', 0, 1), (14, 19, 6, 3, 'violet', 0, 1),
       (1, 20, 7, 3, 'violet', 0, -1), (28, 20, 5, 3, 'red', 0, 1), (33, 20, 7, 3, 'pink', 0, -1), (8, 21, 6, 3, 'pink', 1, 1), (20, 21, 7, 3, 'teal', -1, -1),
       (40, 21, 6, 3, 'violet', 0, -1), (13, 23, 8, 4, 'gold', 0, -1), (-4, 24, 8, 4, 'pink', 0, -1), (28, 24, 7, 4, 'gold', 0, 1), (4, 24, 9, 5, 'red', -1, -1),
       (20, 25, 9, 5, 'pink', 1, 1), (35, 25, 9, 5, 'teal', -1, -1), (8, 29, 10, 5, 'teal', 0, -1), (-2, 30, 10, 6, 'violet', 1, 1), (28, 30, 10, 6, 'violet', 0, -1),
       (17, 31, 11, 7, 'red', -1, -1), (37, 32, 10, 6, 'red', 1, 1), (6, 35, 11, 7, 'gold', 0, 1)]
# their outlines: how many pixels each row has
OVAL = {(4, 2): (2, 4), (5, 2): (3, 5), (6, 2): (4, 6), (5, 3): (3, 5, 3), (6, 3): (4, 6, 4), (7, 3): (5, 7, 5), (7, 4): (3, 7, 7, 3), (8, 4): (4, 8, 8, 4),
        (9, 5): (5, 7, 9, 7, 5), (10, 5): (6, 8, 10, 8, 6), (10, 6): (4, 8, 10, 10, 8, 4), (11, 7): (5, 9, 11, 11, 11, 9, 5)}
HORIZON = {True: -2, False: 20}
BIG = 9.0


def near(g, art):
    return (g - HORIZON[art]) / (55 - HORIZON[art])


def far_off(T, x, y, w, h, paper, tilt, lean):
    """An umbrella far off: a clean oval on its strip of shadow, one half lit and one in shade, with a tone between them where there is room."""
    ramp, tone, shade = PAPER[paper]
    on = np.zeros((N, N), bool)
    for j, n in enumerate(OVAL[w, h]):
        x0 = x + (w - n) // 2 + (tilt * int(np.sign((h - 1) / 2 - j)) if h > 2 else 0)
        on |= (YY == y + j) & (XX >= x0) & (XX < x0 + n) & (XX < 44)
    T.put(shifted(on, 0, 1), shade, 3.0)
    u, v = (XX - x - (w - 1) / 2) / (w / 2), (YY - y - (h - 1) / 2) / (h / 2)
    light = u * lean * .8 - v * .7
    T.put(on, ramp, tone + np.where(light > .2, 1.0, np.where(light < -.2, -.5, .25)) if h > 2 else tone + 1.0 - 1.25 * (v > 0))
    if w >= 9:
        T.step[on & (XX == x + w // 2) & (YY == y + h // 2)] -= 1.0


def yard(T, art):
    """Pale swept earth in the noon sun, and the teak house: behind the yard, and on the right close to us."""
    grain = vn(XX / 3.2, YY / 1.3, 1.0, 5)
    T.put(YY >= 0, 'th_yardnoon', whole(5.0 + .25 * (grain > .66) - .25 * (grain < .3), 4))


def wall(T, art):
    """The teak house in shade: close to us on the right; on the face it also stands behind the yard, as the quiet ground of the clock. On the art version a hedge closes the yard."""
    s = np.interp(YY, (0, 12, 25, 31, 50), (1.4, 1.8, 2.4, 2.6, 2.8))
    side = (XX >= 44) & (YY <= 50)
    if art:
        T.put(YY <= 15, 'th_yardnoon', np.where(YY < 4, 8.4, 9.0))
        for ramp, tone, foot, trees in (('th_jungleshade', 5.4, 12, ((-1, 8, 6), (9, 6, 6), (19, 9, 6), (30, 6, 7), (41, 8, 6))),
                                        ('th_jungleshade', 3.4, 14, ((3, 12, 5), (14, 11, 6), (25, 13, 5), (36, 11, 6)))):       # round trees, lit from above
            crown = np.zeros((N, N), bool)
            for x, y, r in trees:
                on = (np.hypot(XX - x, (YY - y) * 1.15) < r) & (YY <= foot)
                T.put(on, ramp, np.where(YY < y - r * .3, tone + 1.0, tone))
                crown |= on
            T.put((YY > foot - 4) & (YY <= foot) & ~crown, ramp, tone - .6)
        T.put(YY == 15, 'th_jungleshade', 1.8)
        T.put(YY == 16, 'th_yardnoon', 3.2)
    else:
        T.put(YY <= 27, 'th_teakshade', whole(s, 4))
        T.step[(YY <= 27) & np.isin(XX, (3, 9))] -= .5
        T.put(YY == 27, 'th_teakshade', 4.2)
        T.put(YY == 28, 'th_yardnoon', 2.6)
    T.put(side, 'th_teakshade', whole(s, 4))
    T.step[side & np.isin(XX, (44, 50, 56, 62))] -= .5
    if art:                                                                  # its roof of old palm leaf, seen from above, and the shade under the eave
        eave = 13 + np.round((XX - 44) / 6)
        roof = (XX >= 42) & (YY <= eave)
        row = np.mod(YY - np.round((XX - 44) / 6), 4)
        T.put(roof, 'th_palmroof', whole(3.5 + .4 * (row == 1) - .9 * ((row == 3) | ((row == 0) & (vn(XX / 1.6, YY // 4 * 7, 1.0, 8) > .62))), 2))
        T.put(roof & (YY >= eave - 1), 'th_palmroof', 4.6 - 1.2 * (YY == eave))
        T.step[side & (YY > eave) & (YY <= eave + 2)] -= .7
    T.put(side & (YY == 50), 'th_teakshade', 4.2)
    T.put((XX >= 44) & (YY > 50) & (YY <= 57), 'th_yardnoon', 2.8)


# ---- the painter, drawn facing left
def ink():
    return dict(s=('th_skintan', 5.6), n=('th_skintan', 6.0), m=('th_skintan', 5.0), e=('th_hair', .2), h=('th_hair', 9.8), H=('th_hair', 7.8),
                c=('th_denim', 3.2), C=('th_denim', 4.2), p=('th_cloth_plum', 5.0), q=('th_cloth_plum', 4.0), f=('th_raftwood', 2.2), w=('th_raftwood', 4.6), W=('th_raftwood', 6.4))


HEAD = ['...hhhh...',
        '..hhhhhh..',
        '..ssshhhh.',
        '..sesshhh.',
        '.nssssshHH',
        '..smmssHHh',
        '...ssss.H.']
BODY = ['...Cccc...',
        '..CcccccC.',
        '..Ccccccc.',
        '..Ccccccc.',
        '...cccccc.',
        '...cccccc.',
        '...cccccc.',
        'pppppppcc.',
        'ppppppppp.',
        'pp.qqWWWWW',
        'pp.qq.w..w',
        'pp.qq.w..w',
        'ff.ff.w..w']
BONE = 5.2
PX, PFOOT = 48, 57                                                            # her left column and the row of her feet
SHOULDER, FARSHOULDER = (53.4, 46.0), (51.6, 45.8)


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, far=False, thumb=(0, -1)):
    """An arm from shoulder a to hand c: two bones, the elbow found, a sleeve to past the elbow, two pixels wide, a bare wrist and a hand with a thumb. who: 'near' or 'far', for the checks."""
    b = elbow(a, c, bone, side)
    m = (b[0] + (c[0] - b[0]) * .55, b[1] + (c[1] - b[1]) * .55)
    skin, sleeve = ('th_skintan', 4.6 if far else 6.2), ('th_denim', 2.4 if far else 5.0)
    for x, y in stroke(m, c):
        T.dot(x, y, *skin)
        T.dot(x, y + 1, *skin)
    for x, y in stroke(a, b) + stroke(b, m):
        T.dot(x, y, *sleeve)
        T.dot(x, y + 1, *sleeve)
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), (0, 1), (-1, 0), (-1, 1), thumb):
        T.dot(x + i, y + j, *skin)


# ---- the work: the states of the umbrella before her
OWN = 10.5                                                                    # its radius: a size larger than the ones in the yard
WORK = dict(x=36.0, g=54.6, r=OWN, way=90, tilt=55)
W1 = dict(x=36.0, g=54.6, r=OWN, way=88, tilt=46, lift=2.0, stem=1.5)
W2 = dict(x=36.0, g=54.6, r=OWN, way=86, tilt=41, lift=4.6, stem=1.5)
DRY = dict(x=36.0, g=54.6, r=OWN, way=85, tilt=36, lift=7.2, stem=1.5)
STATE = {0: WORK, 12: W1, 13: W2, 14: DRY, 25: None, 30: WORK}
BIRDS = {0: (31, 42, ['......WW.', '.....WW..', '.bb.WWW..', 'bbbbbW...', '..bbbbbtt', '...bbb...']),
         12: (31, 41, ['......WW.', '.....WW..', '.bb.WWW..', 'bbbbbW...', '..bbbbbtt', '...bbb...']),
         13: (32, 40, ['.....WW..', '.bb.WW...', 'bbbbbW...', '..bbbbbtt', '...bbb...']),
         14: (32, 39, ['.....WW..', '.bb.WW...', 'bbbbbW...', '..bbbbbtt', '...bbb...'])}
STROKES = {0: '', 3: 'b', 6: 'bW', 9: 'bWt'}
# the brush: where its tip is and whether it is lifted, by pose: the hand holds it four or five pixels behind the tip
LIFT, POT, GRIP = (49.2, 47.6), (60.4, 49.4), (45.6, 51.0)
NEARHAND = {0: LIFT, 2: (44.0, 45.6), 3: (43.4, 45.0), 4: LIFT, 5: (43.6, 43.6), 6: (43.6, 42.8), 7: LIFT, 8: (43.6, 45.4), 9: (45.0, 45.0), 10: LIFT, 15: POT, 16: (60.4, 50.4), 17: POT, 18: (60.4, 50.4), 19: POT,
            23: GRIP, 25: (45.4, 51.6), 27: (60.6, 47.0), 28: (45.4, 51.6), 30: POT, 31: LIFT}
FARHAND = {0: (44.8, 43.6), 12: (45.4, 44.4), 13: (45.8, 45.0), 14: (45.8, 45.6), 25: (44.8, 49.0), 27: (46.6, 47.6), 28: (44.8, 49.0), 30: (44.8, 43.6)}


def bird(T, p):
    if not 2 < p < 25:
        return
    x, y, rows = at_pose(BIRDS, p)
    done = at_pose(STROKES, p)
    T.sprite([''.join(c if c in done else '.' for c in r) for r in rows], x, y + len(rows) - 1, dict(b=('th_birdblue', 1.0), W=('th_birdblue', 4.8), t=('th_birdblue', 1.0)))


def brush(T, hand, down):
    """A short brush: a thin handle behind the fist, a dark tip before it."""
    x, y = int(np.floor(hand[0] + .5)), int(np.floor(hand[1] + .5))
    if down:
        T.dot(x, y + 2, 'th_raftwood', 6.0)
        T.dot(x, y + 3, 'th_birdblue', 1.2)
        T.dot(x + 1, y - 1, 'th_raftwood', 6.0)
        return
    T.dot(x + 1, y - 1, 'th_raftwood', 6.0)
    T.dot(x - 2, y + 1, 'th_raftwood', 4.4)
    n = 5 if x < 47 else 4                                                    # held toward us when it is lifted, so it looks shorter
    for i in range(3, n):
        T.dot(x - i, y + 1, 'th_raftwood', 4.4)
    T.dot(x - n, y + 1, 'th_birdblue', 1.2)


def things(T, p):
    """At her side: folded umbrellas that lean on the wall, a low box with the water pot."""
    for x, y, paper in ((62, 35, 'teal'), (60, 36, 'plain')):
        ramp, tone, _ = PAPER[paper]
        T.put(box(x, y, x, y + 15), ramp, tone - 1.8)
        T.put(box(x, y + 3, x + 1, y + 11), ramp, tone - 1.2)
        T.put(box(x, y + 3, x, y + 11), ramp, tone - .4)
        T.dot(x, y + 1, 'th_raftwood', 3.0)
    T.put(box(59, 55, 63, 57), 'th_raftwood', 4.4)
    T.put(box(59, 55, 63, 55), 'th_raftwood', 6.0)
    T.put(box(60, 52, 62, 54), 'th_awningsky', 5.0)
    T.put(box(60, 52, 62, 52), 'th_awningsky', 7.4)


def painter(T, p):
    C = ink()
    things(T, p)
    T.sprite(BODY, PX, PFOOT, C)
    T.sprite(HEAD, PX - 1, PFOOT - len(BODY), C)
    st = at_pose(STATE, p)
    if st:
        U = Umbrella(paper='plain', **st)
        U.shadow(T, 2.8)
        if U.c[2] > 9:                                                        # off the ground: the low bamboo post it stands on
            for x, y in stroke(U.point(U.c), (U.x, U.g + 3)):
                T.dot(x, y, 'th_raftwood', 3.0)
        U.draw(T)
        bird(T, p)
    paper = dict(P=('th_plainpaper', 6.4), p=('th_plainpaper', 3.4), q=('th_plainpaper', 5.0), w=('th_raftwood', 1.8), W=('th_birdblue', 4.8), b=('th_birdblue', 1.0))
    if p in (25, 29):                                                         # half open: a pointed bell in her fists
        T.put(((XX - 43) / 4.6) ** 2 + ((YY - 57) / 1.6) ** 2 <= 1, 'th_shadegold', 2.8)
        rows = ['...w....', '...w....', '...Pp...', '...Pp...', '..PPqp..', '..PPqp..', '..PPqp..', '.PPPqqp.', '.PPPqqp.', '.PPPqqp.', 'PPPPqqpp', 'PPPPqqpp', 'P.PP.q.p']
        if p == 25:
            rows[8], rows[9], rows[10] = '.PPWWqp.', '.PbbWqp.', 'PPPbbbpp'
        T.sprite(rows + ['....w...'] * 9, 40, 56, paper)
    if p in (26, 28):                                                         # folded: slim, pointed, its handle held below the paper
        T.sprite(['.w..', '.w..', '.Pp.', '.Pp.', '.PPp', '.PPp', '.PPp', '.PPp', '.PPp', '.PPp', '..Pp', '...w', '...w', '...w', '...w', '...w', '...w', '...w', '...w'], 41, 56, paper)
        if p == 26:                                                           # the wing still shows in its folds
            T.dot(43, 43, 'th_birdblue', 4.8)
            T.dot(43, 44, 'th_birdblue', 1.0)
    arm(T, 'far', FARSHOULDER, at_pose(FARHAND, p), BONE, -1, far=True)
    h = at_pose(NEARHAND, p)
    brush(T, h if p < 23 or p > 29 else POT, 15 <= p < 31)
    arm(T, 'near', SHOULDER, h, BONE, 1 if h[0] > SHOULDER[0] else -1)


# ---- the cat, in profile. k black, K its lit back, e eye, p muzzle, z the closed eye
CATINK = dict(k=('th_hornblack', 1.2), K=('th_hornblack', 2.6), e=('th_awninglime', 6.0), p=('th_hornblack', 5.0), z=('th_hornblack', 3.8))
CAT = {'walk': ['......k..k.',
                'k.....kkkk.',
                'k.....kkek.',
                'kk.....kkkp',
                '.kkKKKkkk..',
                '..kkkkkkk..',
                '..k.k.k.k..',
                '..k.k.k.k..'],
       'step': ['......k..k.',
                'k.....kkkk.',
                'k.....kkek.',
                'kk.....kkkp',
                '.kkKKKkkk..',
                '..kkkkkkk..',
                '..kk...kk..',
                '..k.....k..'],
       'paw': ['......k..k.',
               'k.....kkkk.',
               'k.....kkek.',
               'kk.....kkkp',
               '.kkKKKkkk..',
               '..kkkkkkkk.',
               '..k.k.k..kk',
               '..k.k.k....'],
       'run': ['.......k..k.',
               '.......kkkk.',
               'k......kkek.',
               'kk......kkkp',
               '.kkKKKKkkk..',
               '..kkkkkkkk..',
               '.kk.....kkk.',
               'kk........k.'],
       'sit': ['.k...k..',
               '.kkkkk..',
               '.kekek..',
               '..kpk...',
               '..kkk...',
               '..kkk...',
               '.kkkkk..',
               '.kkkkk.k',
               '.kkkkkkk'],
       'rest': ['......k..k.',
                '......kkkk.',
                '......kkek.',
                '..KKK..kkkp',
                'kkkkkkkkkk.',
                '.kkkkkkk...'],
       'nap': ['......k..k.',
               '..KKK.kkkk.',
               '.kkkkkkkzk.',
               'kkkkkkkkkkp',
               '.kkkkkkk...']}
LANE = 61
PATH = {0: ('walk', -6), 1: ('step', -2), 2: ('paw', -2), 3: ('walk', -2), 4: ('run', 3), 5: ('run', 8), 6: ('walk', 12), 7: ('step', 12), 8: ('walk', 13), 9: ('paw', 13), 10: ('walk', 12), 11: ('sit', 14), 15: ('walk', 14), 16: ('step', 18), 17: ('walk', 23), 18: ('step', 28),
        19: ('walk', 30), 20: ('rest', 30), 21: ('nap', 30), 25: ('rest', 30), 27: ('walk', -30), 28: ('run', -22), 29: ('run', -13), 30: ('run', -4), 31: ('run', 5)}


def cat(T, p):
    how, x = at_pose(PATH, p)
    back = p >= 27                                                            # the way home, to the left
    T.sprite(CAT[how], -x if back else x, LANE - (17 <= p < 28), CATINK, flip=back)


PHASE = 10                                                                    # the pose of the story that frame 0 shows


def scene(p, art):
    p = (p + PHASE) % BEATS
    T = Tones()
    yard(T, art)
    wall(T, art)
    if art:
        for one in FAR:
            far_off(T, *one)
    for x, g, paper, way in sorted(FIELD[art], key=lambda q: q[1]):
        far = 1 - near(g, art)
        U = Umbrella(x, g, BIG * near(g, art), way, paper, tilt=34 - 12 * far, eye=(.66, .75), flat=76)
        U.shadow(T, 2.4 + 1.2 * far)
        U.draw(T, soft=.3 if U.r > 5 else 0, knob=U.r > 5, pale=1.2 * far)
    for U in (Umbrella(0, 53, BIG, 192, 'violet', 41), Umbrella(17, 54, BIG, 186, 'red', 41)):
        U.shadow(T)
        U.draw(T)
    painter(T, p)
    cat(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'paper umbrellas')


if __name__ == '__main__':
    walls = {'the teak wall': [(y, pk.shade('th_teakshade', s)) for y, s in ((0, 1.4), (12, 1.8), (25, 2.4), (27, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
