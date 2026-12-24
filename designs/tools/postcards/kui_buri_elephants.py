"""kui-buri-elephants: a family of wild elephants comes out of dark trees at Kui Buri in Thailand into the last gold of the day; two of them throw dust over their backs, and the calf, hidden among the legs, tries it with a very small trunk; a wide view for the Thailand series, held for 9 April 2029, on a 64x64 LED panel.

The picture. A dry grassy clearing lies between a dark forest on the left and low violet hills on the right. A warm band stands low in the west; there is no sun disc. Six elephants stand in one loose group: a mother with her calf, her sister, an aunt, a half-grown one and a young one, no two alike in size. Each has the domed head of an Asian elephant one row above a long shallow back, a dip of one row between them, a back that falls to the tail, an ear one step lighter than the hide and a trunk that reaches the grass. Dust hangs low round their feet in two close steps. The forest is a few round crowns of unlike size on dark trunks, with dim gaps between them. Far off on a hill three people watch in muted clothes, two close together on the ridge and one sitting lower on the slope, to be found at second sight.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The sister has filled her trunk and throws it over her back. That brings the calf out from between its mother's legs. While it walks round her trunk the aunt throws too. Each throw leaves the tip as a few specks, runs in a thin arc over the head and falls on the back and behind it. The calf scoops, lifts its trunk, blows, and a puff of a few specks comes down on its own head. The mother lays her trunk over its back. On the hill one of the watchers has slowly sat down.

How the loop closes. The dust sinks, the light goes out of the grass, and the family walks on into the dark, the calf beside its mother. In the two darkest poses hide and grass have one tone and nobody can be seen; only there does the family change its place. Then the next dusk stands in the west: from between the trunks on the left they come again, one behind another, trunk near tail, the calf under its mother, and each stops at its place; the two in front, the young one and the aunt, turn round to the others. The sister, who came third, already has her trunk down, and the last frame hands her over to the first.

The face. The clock and the date stand on the plain violet of the high sky, with the light text pair; hills, watchers and warm band lie below row 28, the elephants on the same pixels as on the art version. When the light goes, only what lies below row 28 darkens. There the hills are a step paler than in the art, so that a raised trunk stands out against them. The art version lifts the hills by some ten rows, which gives a deeper clearing and a taller sky with two thin streaks of cloud.

Facts, each from a page that was read. Thai National Parks: around 320 elephants in the park by 2016, herds seen daily at the one watching area, open from two to six in the afternoon, animals becoming active from about three; forest with several grasslands, two of them with viewpoints. Thai PBS World: a small herd came out of the tree line into an open meadow with a baby beside its mother. Wikipedia on the Asian elephant: cows stand about 2.40 m at the shoulder; the highest point is the head, the back is convex or level, the ears are small, the forehead has two bulges; cows usually lack tusks; units are commonly three adults and their offspring. National Zoo of the Smithsonian: they cover themselves with dirt and sand against sun and insects. Discover: watchers of Asian elephants found that dust baths are not mainly for cooling. National Geographic: a calf stands about three feet tall at birth. sunrise-sunset.org: on 9 April the sun sets at Prachuap Khiri Khan at 18:32 and civil twilight ends at 18:54.

Sizes. About 4.6 px to the metre in the clearing. The mother is 12 px to the top of her head and 11 to her back, 2.4 m; aunt and sister 11 px, the half-grown one 9, the young one 8. The calf is 7 px to the top of its head and 6 at the back, 1.3 m, where a newborn has 0.9: almost half as large again, or it would have no legs. The watchers are 4 px high, 3 when sitting, and 2 wide; on so far a hill a person would be 1 or 2, so they are still drawn too large, to be seen at all.

Where it departs from them. The watching area closes at six, half an hour before sunset; the people on the hill stay a little longer here. The night is left out but for a second. The clearing, the hill and the forest are our own and copy no real view.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kui-buri-elephants'
FRAMES, SPEED = 48, 200
META = {"title": "Elephants at Dusk", "category": "nature",
        "description": "Dusk over a grassy clearing at Kui Buri in Thailand. A family of wild elephants has come out of the forest in a slow line and gathers in the last gold. One throws a trunkful of dust over its back, then another. The calf comes out from between the big legs, tries it too, and a very small puff lands on its own head. Far off on a hill a few watchers keep still, and one sits down. "
                       "#thailand #elephants #wildlife #dusk #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_violetdusk': pk.make_ramp(['#1E1C44', '#403668', '#745488', '#B87C8C', '#F0B684', '#FFECB8']),
    'th_elephanthide': pk.make_ramp(['#1C1A32', '#3C384E', '#665E6C', '#98888A', '#CCB4A4', '#F6E4CA']),
    'th_golddust': pk.make_ramp(['#3C2636', '#704A48', '#AC7A58', '#DEB072', '#F8DCA0', '#FFF6DA']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_duskgrass': pk.make_ramp(['#1E1A38', '#403C48', '#6C6846', '#A6924E', '#DEC47A', '#FAEABC']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('th_violetdusk',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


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


# ---- the plan of each version: the rows where the far clearing begins, and the sky's stops (row, step). Elephants stand on the same pixels in both
FAR = {True: 32, False: 39}
SKY = {True: ((0, .8), (9, 1.8), (16, 3.4), (21, 5.4), (25, 7.4), (28, 8.4)), False: ((0, .4), (12, 1.0), (25, 2.0), (28, 2.5), (31, 4.6), (34, 6.8), (37, 7.8))}


def lay_down(T, R, on=True):
    """Everything painted in R over T, where the mask `on` allows it."""
    for i, n in enumerate(R.names):
        T.put((R.step >= 0) & (R.name == i) & on, n, R.step)


def ground_line(x, line):
    """The height of a line of (column, row) points at column x."""
    return np.interp(x, [a for a, _ in line], [b for _, b in line])


# ---- light. How far the last gold has gone from the grass, by pose: 0 the gold is there, 1 night in the clearing
NIGHT = {14: .15, 15: .42, 16: .6, 17: .78, 18: .92, 19: 1, 20: .92, 21: .76, 22: .58, 23: .4, 24: .24, 25: .1}
# how much of the family is left to see in the dark; in the two poses without any the next evening's line takes its place
SEEN = {17: .9, 18: .4, 19: 0, 20: 0, 21: .4, 22: .9}
# the step each ramp sinks to at night, 1 where it is not named
LOW = {'th_elephanthide': 1.0, 'th_violetdusk': 2.5, 'th_jungleshade': .8}


def dusk(T, d, on):
    """Take the light away: every step goes down its own ramp toward the same dark tone, nothing gets lighter."""
    for i, n in enumerate(T.names if d else ()):
        m = on & (T.name == i)
        to = np.minimum(T.step, LOW.get(n, 1.0) + .12 * (T.step - LOW.get(n, 1.0)))
        T.step[m] = (T.step + (to - T.step) * d)[m]


# ---- the land
# the forest's crowns, unlike in size: middle column, top row, half width, height of the round part
CROWNS = {True: ((0, 14, 7, 8), (10, 6, 6.5, 7), (16.5, 13, 3.5, 5), (21, 20, 4, 4), (28.5, 16, 5.5, 7), (33, 23, 2.6, 4)),
          False: ((1, 11, 7, 9), (8, 19, 4, 6), (14, 27, 4.5, 5), (20.5, 32, 3.5, 3), (28, 26, 5.5, 7), (32.5, 31, 2.6, 4))}
STEMS = ((1, 2), (6, 1), (10, 2), (14, 1), (20, 1), (22, 1), (28, 2))         # its trunks along the clearing: column, width
FOOT = ((-1, 62), (4, 55), (8, 49), (12, 45), (18, 42), (24, 40), (33, 39))
RIDGE = {True: ((0, 25), (22, 25), (28, 23), (34, 24), (40, 21), (45, 23), (50, 25), (56, 25), (64, 24)), False: ((0, 36), (26, 36), (32, 35), (38, 36), (44, 34), (50, 35), (64, 34))}
HILL = {True: ((30, 33), (36, 31), (42, 28), (45, 24), (48, 23), (51, 22), (55, 22), (58, 23), (64, 25)), False: ((30, 40), (36, 39), (42, 37), (46, 36), (50, 35.4), (60, 35.4), (64, 36))}


def grass(T, art):
    """The clearing: dry grass in broad soft patches, lighter far away and to the west, tufts that grow toward us."""
    far = FAR[art]
    u = np.clip((YY - far) / (N - far), 0, 1)
    broad = vn(XX / 9.0, YY / 2.6, 1.0, 31)
    s = 5.0 - 1.1 * u + .5 * (broad > .58) - .5 * (broad < .34)
    s -= 1.0 * np.clip((14 - XX + (YY - far) * -.25) / 14, 0, 1)
    T.put(YY >= far, 'th_duskgrass', whole(s, 2))
    for j in range(150):                                                      # tufts: two or three blades, a light tip
        x, y = 64 * _hash(j, 1, 4), far + 2 + (N - far - 1) * _hash(j, 2, 4) ** .8
        x, y = int(x), int(y)
        if y > 62 or _hash(j, 3, 4) < .3:
            continue
        T.dot(x, y, 'th_duskgrass', float(s[y, x]) - .8)
        if y > far + 9:
            T.dot(x + 1, y, 'th_duskgrass', float(s[y, min(63, x + 1)]) - .8)
            T.dot(x + (j % 2), y - 1, 'th_duskgrass', float(s[y, x]) + .6)


def foot_line(art):
    """The row where forest floor turns into clearing, by column."""
    return ground_line(XX, FOOT) - (6.5 * np.clip((XX - 4) / 22, 0, 1) if art else 0)


def forest(T, art):
    """The dark forest on the left: a few round crowns with dips between them, and below them trunks with dim gaps."""
    top = np.full((N, N), 99.0)
    for cx, y, rx, ry in CROWNS[art]:
        u = np.abs(XX - cx) / rx
        top = np.where(u < 1, np.minimum(top, y + ry * (1 - np.sqrt(np.clip(1 - u ** 2, 0, 1)))), top)
    top = np.round(top + 1.4 * (vn(XX / 1.8, 0 * XX, 1.0, 12) - .5))
    foot = foot_line(art)
    under = foot - np.interp(XX, (0, 12, 22, 34), (17, 10, 7, 5.5)) + 2.4 * (vn(XX / 2.4, 0 * XX, 1.0, 14) - .5)
    low = (YY > under) & (YY <= foot) & (XX < 25)                         # farther right one looks out between the trunks
    T.put(low, 'th_duskgrass', whole(np.where(YY > foot - (foot - under) * .6, 2.6, 1.8), 2))
    on = (YY >= top) & (YY <= under)
    T.put(on, 'th_jungleshade', whole(1.1 + .5 * (YY < top + 3) * (vn(XX / 3, YY / 3, 1.0, 13) > .4) - .5 * (YY > under - 3), 2))
    for i in range(len(STEMS)):
        T.put(stem(i, art), 'th_jungleshade', .4)


def stem(i, art):
    """The pixels of one trunk, from the crowns down to its foot."""
    x, w = STEMS[i]
    f = foot_line(art)[0, x]
    return box(x, f - np.interp(x, (0, 12, 22, 34), (20, 12, 9, 7)), x + w - 1, f + 1)


def curtain():
    """The undergrowth in the near corner, in front of whoever comes out."""
    R = Tones()
    bush = ground_line(XX, ((-1, 57), (3, 58), (7, 61), (10, 64), (64, 70))) + 3.5 * (vn(XX / 1.6, 0 * XX, 1.0, 24) - .5)
    R.put(YY >= np.round(bush), 'th_jungleshade', whole(1.2 + .5 * (YY < np.round(bush) + 1), 2))
    return R


def land(art):
    T = Tones()
    T.put(YY >= 0, 'th_violetdusk', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:                                                                   # two thin streaks of cloud, high up
        for x0, x1, y, much in ((26, 47, 10, .8), (30, 40, 11, .5), (44, 63, 15, .7), (50, 60, 16, .5)):
            on = box(x0, y, x1, y)
            T.step[on] += much
    T.put(YY >= np.round(ground_line(XX, RIDGE[art])), 'th_hillside', whole(5.4 + .6 * (not art) - .06 * (YY - 24) + .4 * (vn(XX / 5, YY / 2, 1.0, 3) > .6), 2))
    h = np.round(ground_line(XX, HILL[art]))
    on = (YY >= h) & (XX > 30) & (YY <= FAR[art] + 1)
    T.put(on, 'th_hillside', whole(4.2 + 1.0 * (not art) + .5 * (vn(XX / 4, YY / 1.6, 1.0, 5) > .56) + .8 * (YY == h), 2))
    grass(T, art)
    # a low dark line of far trees at the foot of the hills
    t = FAR[art] - 1 + np.round(1.7 * vn(XX / 1.7, 0 * XX, 1.0, 41))
    T.put((YY >= t - 1) & (YY <= FAR[art]) & (XX > 24), 'th_jungleshade', whole(2.4 + .5 * (vn(XX / 2, YY, 1.0, 42) > .5), 2))
    forest(T, art)
    return T


# ---- the elephants, facing right. o hide, B the last gold on back and head, b half of it, d shade below, e ear, f the calf's, k eye, j jaw
BODY = {
    'mother': ['..........BBb.',
               '..BBBBBb.Boobb',
               '.Booooooooooob',
               'Boooooooeeooko',
               'oooooooeeeoooo',
               'dooooooeeeoooo',
               '.dddddddedojo.'],
    'cow': ['.........BBb.',
            '..BBBBb.Boobb',
            '.Boooooooooob',
            'Boooooooeeoko',
            'oooooooeeeooo',
            'dooooooeeeooo',
            '.dddddddedjo.'],
    'half': ['.......BBb.',
             '.BBBBb.Boob',
             'Boooooeeoko',
             'ooooooeeooo',
             'doooooddooo',
             '.ddddddd.jo'],
    'young': ['......BB.',
              '.BBBb.Bob',
              'Booooeeko',
              'oooooeeoo',
              'dddddd.jo'],
    'calf': ['....BBb.',
             '.BBbooob',
             'Booffoko',
             'oooffooo',
             'doodd.jo'],
}
# for each size: rows of leg below the belly, leg width, the hips (hind, fore), where the trunk leaves the face (column, row), its length, the tail's root (row, length), poses in a step
BUILD = {'mother': (5, 2, (1, 8), (13, 4), 9.4, (4, 5), 4), 'cow': (4, 2, (1, 7), (12, 4), 8.6, (4, 4), 4), 'half': (3, 2, (0, 5), (9, 4), 5.2, (3, 3), 3),
         'young': (3, 2, (0, 4), (8, 3), 4.8, (3, 3), 3), 'calf': (2, 2, (0, 4), (7, 3), 4.2, (2, 2), 3)}
HEIGHT = {k: len(BODY[k]) + BUILD[k][0] for k in BODY}
# trunks as the points a curve runs through from the root, scaled so that each has the elephant's one length; what would go into the ground lies along it
TRUNK = {'down': ((0, 0), (1.0, 1.6), (1.2, 3.4), (.7, 5.0), (-.9, 5.8)),
         'back': ((0, 0), (.8, 2.6), (.2, 5.2), (-1.0, 6.0), (-2.2, 5.4)),
         'fore': ((0, 0), (1.6, 2.5), (2.6, 5.0), (4.4, 5.6), (5.4, 4.8)),
         'scoop': ((0, 0), (1.4, 2.6), (1.8, 5.4), (.4, 6.2), (-1.0, 5.6)),
         'lift': ((0, 0), (1.6, .8), (3.0, -.4), (3.7, -2.6), (4.7, -4.6)),
         'high': ((0, -1), (1.8, -1.8), (2.6, -4.2), (3.6, -7.0), (5.0, -8.0)),
         'over': ((0, -1), (1.8, -1.8), (2.4, -4.4), (1.2, -6.6), (-1.0, -7.4)),
         'lay': ((0, 0), (1.3, 1.5), (3.3, .9), (5.3, 1.7), (6.8, 3.4), (7.0, 4.4))}


def bend(points, length, size):
    """Pixels of a trunk: along the curve through its points, two pixels wide at the root (three on the largest) to one at the tip."""
    P = np.array(points, float)
    way = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    P, way = P[0] + (P - P[0]) * length / way[-1], way / way[-1]
    return [(np.interp(u, way, P[:, 0]), np.interp(u, way, P[:, 1]), 1 + min(1.4, .3 + .4 * size) * (1 - u) ** .8) for u in np.linspace(0, 1, 60)]


GAIT = {4: ((2, 0), (0, 0), (-2, 0), (0, 1)), 3: ((1, 0), (-1, 0), (0, 1))}       # foot before or behind the hip and lifted: on the ground it goes back as fast as the body goes on


class Beast:
    """One elephant on sheets of its own: far legs and tail, then body, near legs and trunk, so that a calf can stand between the two."""

    def __init__(self, size, x, foot, left=False, walk=None, trunk='down', tone=0.0, thin=0):
        self.far, self.near, self.legs, self.left, self.x, self.foot = Tones(), Tones(), Tones(), left, x, foot
        rows, (leg, w, hips, root, length, tail, cycle) = [r[:3] + r[3 + thin:] for r in BODY[size]], BUILD[size]
        hips, root = (hips[0], hips[1] - thin), (root[0] - thin, root[1])
        self.wide, self.top = len(rows[0]), foot - HEIGHT[size] + 1
        hide = {'o': 3.0, 'B': 7.0, 'b': 4.8, 'd': 2.4, 'e': 4.5, 'f': 3.6, 'k': .4, 'j': 2.2}
        belly, step = self.top + len(rows) - 1, GAIT[cycle]
        for R, near in ((self.far, False), (self.legs, True)):                # pillars, the foot led by the step
            for i, h in enumerate(hips):
                dx, up = (0, 0) if walk is None else step[(walk + (2 * near + i) * cycle // 4) % cycle]
                h += not near and size != 'calf' and not thin
                for r in range(-1, leg - up):
                    sh = int(round(dx * (r + 1) / leg))
                    for c in range(w):
                        self.dot(R, h + c + sh, belly + 1 + r, (2.8 if c < w - 1 else 3.6) + tone if near else 1.9 + tone)
        for r in range(tail[1]):
            self.dot(self.far, -1, self.top + tail[0] + r, 2.2 + tone)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in hide:
                    self.dot(self.near, i, self.top + j, hide[ch] + (tone if ch not in 'Bk' else 0))
        for x0, y0, wd in bend(TRUNK[trunk], length, w - (size == 'calf')):
            n = int(round(wd))
            a, y0 = root[0] + x0 - (wd - 1) / 2, min(foot, self.top + root[1] + y0)
            for c in range(n):
                self.dot(self.near, a + c, y0, 3.0 + tone + (.9 if c == n - 1 and trunk not in ('lift', 'high', 'over') else 0))

    def at(self, c):
        """The panel's column of a column of the drawing."""
        return self.x + (self.wide - 1 - c if self.left else c)

    def dot(self, R, c, y, step):
        R.dot(self.at(np.floor(c + .5)), np.floor(y + .5), 'th_elephanthide', step)


# ---- the family, from the farthest to the nearest: size, column and foot row in the gathering, whether it turns round there, how much lighter or darker, the pose in which it arrives, the pose in which it goes on
FAMILY = {'aunt': ('cow', 33, 46, True, -.2, 26, 15), 'sister': ('cow', 14, 48, False, .1, 27, 16), 'young': ('young', 45, 51, True, .5, 26, 15),
          'half': ('half', 8, 53, False, .3, 31, 17), 'mother': ('mother', 23, 57, False, 0, 30, 15)}
# what a trunk does, by pose, where it does not hang
ACTS = {'sister': {30: 'scoop', 31: 'lift', 0: 'over', 1: 'over', 2: 'high', 3: 'fore'}, 'aunt': {31: 'back', 0: 'back', 1: 'back', 2: 'back', 3: 'scoop', 4: 'lift', 5: 'over', 6: 'over', 7: 'high', 8: 'fore'},
        'mother': {4: 'back', 5: 'back', 11: 'fore', 12: 'lay', 13: 'lay', 14: 'lay'}, 'young': {1: 'fore', 2: 'scoop', 9: 'fore', 10: 'scoop'}, 'half': {4: 'back', 5: 'scoop', 6: 'scoop', 11: 'back'}}
PACE = 2                                                                      # columns an elephant walks in one pose


def beast(who, p):
    size, x, foot, turns, tone, comes, goes = FAMILY[who]
    walk, left, thin = None, turns, 0
    if p >= 20:
        if p < comes:
            x, walk = x - PACE * (comes - p), -(comes - p)
        left = turns and p > comes + 1
        thin = 3 if turns and p in (comes + 1, comes + 2) else 0
    elif p >= goes:
        x, walk, left = x + PACE * (p - goes + 1), p - goes + 1, False
    elif turns and p in (goes - 1, goes - 2):
        thin, left = 3, p == goes - 2
    trunk = ACTS[who].get(p, 'down') if walk is None else ('down', 'down', *(('back',) * 2 if size in ('half', 'young') else ('fore',) * 2))[walk % 4]
    return Beast(size, x + (thin and (3 if p == goes - 1 else 1)), foot, left, walk, trunk, tone, thin)


def calf(p):
    """The calf: under its mother, then out in front of her, then beside her as they go."""
    walk, trunk, x, foot = None, 'down', 23, 57
    if p >= 20:
        d = max(0, 30 - p)
        x, walk = x - PACE * d, -d if d else None
    elif 1 <= p < 9:
        x, walk, foot = x + PACE * p, p, 57 + (p > 5)
    elif p >= 9:
        x, foot = 39, 58
        trunk = {9: 'scoop', 10: 'high', 11: 'high', 12: 'down'}.get(p, 'down')
        if p >= 15:
            x, walk = x + PACE * (p - 14), p - 14
    return Beast('calf', x, foot, False, walk, trunk, 1.0)


# ---- the dust. A throw, by the poses since the trunk went over: specks as column and row from the tip of the trunk or from the top of the back, and how thick
THROW = (((11, -5, .6), (10, -5, .7), (9, -5, .6), (8, -4, .5)),
         ((9, -4, .5), (8, -4, .6), (7, -4, .7), (6, -3, .7), (5, -3, .7), (4, -2, .7), (3, -2, .6), (2, -1, .6), (1, 0, .5)),
         ((5, 0, .5), (4, 0, .7), (3, 0, .8), (3, -1, .5), (2, 0, .8), (1, 1, .8), (1, 0, .5), (0, 1, .7), (0, 2, .7), (-1, 2, .6), (-1, 3, .5), (-2, 4, .5)),
         ((3, 1, .7), (2, 1, .7), (1, 2, .7), (0, 3, .7), (-1, 5, .5), (-2, 5, .6), (-2, 6, .6), (-3, 7, .5), (-3, 8, .5)),
         ((-2, 10, .5), (-3, 10, .5), (-1, 9, .4), (-4, 9, .4)))
THROWS = (('sister', 0), ('aunt', 5))


def thrown(cloud, who, b, p):
    """A trunkful of dust: a few specks at the tip, a thin arc over the head, then down on the back and behind it."""
    for w, start in THROWS:
        if w == who and start <= p < start + len(THROW):
            for i, j, a in THROW[p - start]:
                cloud[b.top + j, b.at(i)] = a


def puff(cloud, c, p):
    """The calf's own: a few specks above its head, and then they lie on it."""
    dots = {11: ((4, -3, .9), (4, -4, .7), (2, -4, .6), (3, -3, .7), (2, -2, .6)), 12: ((4, -1, .9), (5, -1, .9), (3, 0, .7), (6, 0, .8), (4, 0, .9), (5, 0, .9), (2, -1, .4), (7, -1, .4))}
    for i, j, a in dots.get(p, ((4, 0, .95), (5, 0, .95), (3, 1, .6), (6, 1, .75)) if 13 <= p < 20 else ()):
        cloud[c.top + j, c.at(i)] = a


HANG = {**{q: 1 for q in range(14)}, 14: .9, 15: .75, 16: .6, 17: .4, 18: .2, 22: .15, 23: .3, 24: .45, 25: .58, 26: .7, 27: .8, 28: .88, 29: .95, 30: 1, 31: 1}


def veil(im, p, ground, legs, cloud):
    """The dust that hangs low round the family: the last gold mixed over grass in two close steps, less over legs, never over a body."""
    much = HANG.get(p, 0)
    a = 1.05 - ((XX - 29 + (YY - 51) * .5) / 28) ** 2 - ((YY - 51.5) / 8.5) ** 2
    a = a + .8 * (vn(XX / 4.5 + YY / 9, YY / 2.4, 1.0, 61) - .5) + .45 * (vn(XX / 1.7, YY / 1.3, 1.0, 62) - .5)
    day = 1 - NIGHT.get(p, 0)
    lit, gold = (np.array(rgb(pk.shade('th_golddust', 3 + s * day)), float) for s in (2.8, 3.4))
    for edge, part in ((.6, .4), (1.0, .4)):
        on = a > edge + .9 * (1 - much)
        for where, share in ((ground, 1.0), (legs, .6)):
            m = on & where
            im[m] = im[m] * (1 - part * day * share) + lit * part * day * share
    cloud = cloud * day * np.where(im.mean(2) < 75, .55, .8)                    # thinner before the dark trees
    im[:] = im * (1 - cloud[..., None]) + gold * cloud[..., None]


# ---- the watchers on the far hill, to be found at second sight: h dark hair, s a brown face, c cloth, l legs, k knees
POST = {'stand': ('.h', 'cc', 'cc', 'l.'), 'near': ('s.', 'cc', 'cc', '.l'), 'sit': ('s..', 'cc.', 'cck'), 'low': ('.h', 'cc', 'cc')}
WATCH = ((48, 0, 'stand', ('th_cloth_teal', 2.4)), (51, 0, 'near', ('th_golddust', 2.8)), (59, 2, 'low', ('th_golddust', 4.6)))     # column, rows below the ridge, how, cloth


def watchers(T, p, art):
    """Two who stand close together, one of whom sits down, and a third sitting lower on the slope."""
    on = np.zeros((N, N), bool)
    for x, down, how, cloth in WATCH:
        rows = POST['sit' if how == 'near' and 10 <= p < 20 else how]
        foot = int(ground_line(x, HILL[art])) - 1 + down
        for j, row in enumerate(rows):
            for c, ch in enumerate(row):
                if ch != '.':
                    y = foot - len(rows) + 1 + j
                    T.dot(x + c, y, *{'h': ('th_hair', 2.0), 's': ('th_skinbrown', 4.6), 'c': cloth, 'l': ('th_hair', 1.6), 'k': ('th_hair', 2.2)}[ch])
                    on[y, x + c] = True
    return on


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = land(art), curtain()
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    B, C = still(art)
    T = B.copy()
    far = watchers(T, p, art)
    ground, legs = (T.name == T.index('th_duskgrass')) & (YY > foot_line(art)), np.zeros((N, N), bool)
    herd, cloud = np.zeros((N, N), bool), np.zeros((N, N))
    for who in FAMILY:
        b = beast(who, p)
        out = np.ones((N, N), bool)
        for i, (x, _) in enumerate(STEMS):                                    # a trunk whose foot is nearer than the elephant's stands before it
            if ground_line(x, FOOT) > b.foot:
                out &= ~stem(i, art)
        c = calf(p) if who == 'mother' else None
        hers, its = (b.far, b.near, b.legs), (c.far, c.near, c.legs) if c else ()
        # the calf looks out from between her legs, walks round before her, and then has her trunk over its back
        for R in hers[:2] + its + hers[2:] if c and c.x < b.x + 5 else hers + its if p < 12 else its + hers:
            lay_down(T, R, out)
        for a in (c, b) if c else (b,):
            on = ((a.far.step >= 0) | (a.near.step >= 0) | (a.legs.step >= 0)) & out
            ground &= ~on
            legs = legs & ~on | on & (YY > a.foot - 2) & (a.near.step < 0) & (a is b)
            shade = on & (foot_line(False) > b.foot)                          # still among the trees
            T.step[shade] = .35 * T.step[shade] + .5
            herd |= on
            cloud[on] = 0                                                     # dust thrown farther off never lies over a nearer one
        thrown(cloud, who, b, p)
        if c:
            puff(cloud, c, p)
    lay_down(T, C)
    ground &= C.step < 0
    legs &= C.step < 0
    dusk(T, NIGHT.get(p, 0), YY >= (0 if art else 28))
    im = np.zeros((N, N, 3))
    T.lay(im)
    if p in SEEN:                                                             # night takes the family: hide and grass become one tone
        bare, B = np.zeros((N, N, 3)), B.copy()
        dusk(B, NIGHT[p], YY >= (0 if art else 28))
        B.lay(bare)
        herd &= C.step < 0
        im[herd] = (im * SEEN[p] + bare * (1 - SEEN[p]))[herd]
    far &= ~herd
    im[far] = .65 * im[far] + .35 * np.array(rgb(pk.shade('th_violetdusk', 3.8 - 2.2 * NIGHT.get(p, 0))))
    veil(im, p, ground, legs, cloud * (C.step < 0))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'elephant family')


if __name__ == '__main__':
    walls = {'the dusk sky': [(y, pk.shade('th_violetdusk', s)) for y, s in ((0, .4), (12, 1.0), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
