"""stone-post-scratch: one of the Kansas series, held for 16 June 2029.

The picture. Evening over the green hills near Lincoln, Kansas, seen from far enough off to show the hills. The sun is low on the left, outside the picture. An old fence of cut limestone posts, honey-coloured on the lit side and violet grey on the other, runs from the foreground up the near hill, over the next and along the last to the horizon. A cow stands close to the end post, her head over the top of it, and rubs neck and shoulder on its edge with her eyes shut. Every cow has a white face, the two black ones as well. Four more stand in line behind her along the slope, each wholly apart from the next, and every other post of the fence is empty.

The story (48 frames of 200 ms, 32 poses, beats of three frames). Frames 0-14: the first cow rubs; her body and legs stand still, only neck and head go down along the post and up again, and every second time up she tilts her head back; now and then the post gives a little. The third cow looks up at the spare post that stands right in front of her, the best lit of all; then she looks ahead at the first cow again, sinks her head and stays. The second stamps a forefoot, the last swishes her tail. Frame 15: the first cow opens her eyes, and a little later she steps back from the post and looks at it. Every head in the line comes up, one after the other, the second lifts a foot and the three behind her move up. Then the first steps up to the post and rubs again (frame 36), all have stepped back, and the heads sink. The third looks up at the spare post, and that is where the loop began.

The face has the clock and the date on the violet evening sky with the hills below it; the art looks from higher up, with four hills and the fence over all of them. Nothing moves above the queue in either.

What the pages say. The Kansas Geological Survey (GeoKansas, Post Rock Country): the stone is the Fencepost limestone at the top of the Greenhorn Limestone; the prairie had hardly any wood for posts, so settlers cut them from the rock and strung barbed wire from one to the next; a post may weigh 400 pounds; Lincoln County lies in the region. The Kansas Historical Society (Kansapedia, post rock cutting): posts stood about 10 steps or more apart, the edges were notched to hold the wire, and the stone is soft when fresh and hardens in the air. The Post Rock Museum in Rush County: an average post is six feet long with some 18 inches in the ground, so about 1.37 m stands out. A survey report for the state's historical society: the bed is 8 to 12 inches thick. The University of Arkansas extension service gives a middling mature cow 52 inches at the hip, 1.32 m. The University of Missouri extension service writes that cattle rub on posts, trees and wire.

Sizes on the panel. The four in line are 7 px at the back and 9 long with the head, the first one 9 px at the back, so about 5.5 px to the metre for the line and 7 for her. The good post is 7 px, where life would have 9, so that her head shows whole above it. The posts are 3 px thick, about twice life, so that the two sides show. In life the posts stand some 9 m apart, about 50 px here; the nearest are drawn 8 to 20 px apart so that a stranger sees at once how many there are. The two strands of wire are thinner in life. No page says that cows stand in line for one post: that is the joke.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stone-post-scratch'
FRAMES, SPEED = 48, 200
META = {"title": "The Good Post", "category": "nature",
        "description": "Evening over the green hills near Lincoln, Kansas. An old fence of cut limestone posts runs up one hill and down the next, all the way to the horizon. A cow rubs her shoulder on one of them with her eyes shut. Four more stand in line behind her and wait their turn. Every other post is empty. "
                       "#kansas #cows #limestone #evening #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_supperlight': pk.make_ramp(['#3C3460', '#74527A', '#B87868', '#E8A048', '#FCCB60', '#FFF2BC']),
    'ks_eveninghill': pk.make_ramp(['#26304E', '#345C58', '#5E8C50', '#A4B250', '#E0D27C', '#FBF2C2']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_calfred': pk.make_ramp(['#26101E', '#582620', '#92482C', '#C47C4C', '#EAB488', '#FEE8CE']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_honeyice': pk.make_ramp(['#4A2E3E', '#8A5A40', '#C8904A', '#E8BC6C', '#F8E2A8', '#FFF8E4']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('ks_supperlight', 'ks_eveninghill',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY, HILL, STONE = 'ks_supperlight', 'ks_eveninghill', 'ks_honeyice'

# ---- the story, pose by pose (32 poses, two to a beat of three frames). The loop opens while the third cow looks at the spare post
#      the first cow stands behind the good post, her head over the top of it. Neck and head go down along the stone and up again, a beat each, and every second time up her head tilts back. Trunk and legs stand still
RUB = ('rub', 'push', 'bliss', 'push')
HOME = (0, 0, 0, 0)
#      then she seems to have had enough: how far back from the post she is, how far each hoof (near fore, far fore, near hind, far hind), her head; she looks, thinks, and steps up to it again
FIRST = {10: (0, HOME, 'wake'), 14: (1, (0, 1, 0, 1), 'raise'), 15: (1, (1, 1, 1, 1), 'raise'), 18: (1, (1, 1, 1, 1), 'wake'), 21: (1, (0, 1, 0, 1), 'wake'), 22: (0, HOME, 'wake')}
STOPS, AGAIN = 10, 24
#      the four who wait: where in the step up (0 home, 1 half a step, 2 a step of two columns, 3 of one column; the second has no room), and the head
STEP = ({0: 0}, {0: 0, 16: 1, 17: 3, 20: 1, 21: 0}, {0: 0, 17: 1, 18: 2, 19: 1, 20: 0}, {0: 0, 17: 1, 18: 2, 19: 1, 20: 0})
#      the third looks up at the spare post before her while the others have their heads down
LOOKS = ({0: 'low', 11: 'up', 23: 'level', 25: 'low'}, {0: 'gaze', 5: 'level', 8: 'low', 12: 'up', 24: 'level', 26: 'low', 28: 'gaze'},
         {0: 'low', 13: 'up', 24: 'level', 26: 'low'}, {0: 'low', 13: 'up', 25: 'level', 27: 'low'})
#      the second stamps a forefoot, the last one swishes
STAMP = {0: 0, 6: 1, 7: 0, 8: 1, 9: 0, 17: 1, 18: 0}
SWISH = ({0: 0}, {0: 0}, {0: 0}, {0: 0, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1, 11: 0})
#      the good post gives a little when she leans in
WOBBLE = {0: 0, 6: 1, 7: 0, 30: 1, 31: 0}


# ---- the hills, from the farthest to the nearest: the crest as (column, row) points, the tone of the grass, how much lighter the crest is than the foot, and over how many rows
HILLS = {
    False: (dict(crest=((0, 32.6), (10, 31), (22, 30.4), (36, 31.6), (50, 33), (63, 32)), tone=3.2, rim=.8, fade=5),
            dict(crest=((0, 39.4), (14, 38), (30, 35.4), (43, 33.8), (54, 34.2), (63, 36.6)), tone=5.5, rim=1.0, fade=7),
            dict(crest=((0, 46.4), (12, 46), (28, 43.6), (44, 41), (55, 40.4), (63, 41.6)), tone=4.4, rim=1.0, fade=9)),
    True: (dict(crest=((0, 15), (10, 12.4), (22, 10.6), (36, 12.8), (50, 15.6), (63, 14)), tone=2.9, rim=.6, fade=4),
           dict(crest=((0, 17), (16, 18.4), (34, 19), (50, 16.4), (63, 18.4)), tone=3.6, rim=.6, fade=8),
           dict(crest=((0, 23), (10, 21.4), (24, 23.4), (42, 28), (63, 30.4)), tone=4.7, rim=.7, fade=12),
           dict(crest=((0, 42.4), (12, 41.4), (28, 38), (44, 34.6), (55, 33.8), (63, 35)), tone=3.9, rim=1.0, fade=12)),
}
# ---- the fence, post by post from the good one to the horizon: column and row of its foot, height, width
FENCE = {
    False: ((3, 61, 7, 3), (24, 51, 8, 3), (39, 48, 7, 3), (51, 45, 6, 2), (59, 42, 5, 2),
            (55, 37, 4, 2), (50, 34, 3, 1), (45, 34, 3, 1), (40, 34, 2, 1), (36, 32, 1, 1), (31, 32, 1, 1), (26, 31, 1, 1), (22, 31, 1, 1)),
    True: ((3, 61, 7, 3), (24, 51, 8, 3), (39, 47, 7, 3), (51, 42, 6, 2), (59, 37, 5, 2),
           (55, 31, 4, 2), (49, 29, 4, 2), (43, 28, 3, 1), (37, 27, 3, 1), (31, 25, 3, 1), (25, 23, 2, 1),
           (22, 20, 2, 1), (27, 19, 2, 1), (33, 19, 2, 1), (39, 18, 1, 1), (44, 17, 1, 1), (48, 16, 1, 1)),
}


def crest(h):
    """The row of a hill's skyline in every column, a smooth curve through its points."""
    x, y = zip(*h['crest'])
    g = np.arange(-8, N + 8)
    r = np.interp(g, x, y)
    return np.convolve(np.pad(r, 5, 'edge'), np.hanning(13)[1:-1] / np.hanning(13).sum(), 'valid')[8:8 + N]


def land(T, art):
    T.put(YY < 40, SKY, whole(np.interp(YY, *zip(*((0, .1), (12, .3), (25, .7), (29, 3.0), (33, 5.6)))) if not art else np.interp(YY, (0, 5, 10, 16), (.4, 1.3, 3.0, 5.4)), 4))
    for i, h in enumerate(HILLS[art]):
        c = crest(h)
        d = YY - np.round(c)
        slope = np.gradient(c)                                                  # falling to the left: turned to the sun
        s = h['tone'] + h['rim'] * np.clip(1 - d / h['fade'], 0, 1) - (1.2 if i == 0 else 2.2) * slope + (.3 if i == 0 else .9) * (vn(XX, YY * 2.2, 6, 20 + i) - .5) - .5 * np.clip(d / 24, 0, 1)
        T.put(d >= 0, HILL, whole(s, 2))
        T.put(d == 0, HILL, h['tone'] + h['rim'] + .7)


def leans(k, h):
    """How far the upper half of post k stands out of the plumb line."""
    return (0, 0, -1, 0, 1, 0)[k % 6] if h > 5 else 0


def post(T, k, x, foot, h, w, push=0):
    """A hewn post: square, a lit side and a shaded one, its top broken off a little on one side, grass at its foot."""
    for j in range(h):
        y, dx = foot - j, leans(k, h) * (j >= h // 2) - push
        for i in range(w):
            if j == h - 1 and w > 1 and i == (w - 1 if k % 3 != 1 else 0):
                continue
            s = (7.4, 6.2, 3.4)[i] if w == 3 else (7.2, 4.0)[i] if w == 2 else 6.8
            s += .6 * (float(_hash(x + i, y, 5) > .66) - 1.4 * float(_hash(x + i, y, 9) > .76)) * (w > 1)
            s += .9 * (k == 1 and i < w - 1)                                    # the spare one nearest to the queue has the best of the sun
            T.dot(x + i + dx, y, *(('ks_lastsnow', s - .6) if w > 1 and i == w - 1 else (STONE, s)))
    if h > 3:
        for i in range(h):                                                      # the low sun lays its shadow over the grass to the right
            y = foot + (i + 1) // 3
            if y < N and x + w + i < N:
                T.step[y, x + w + i] -= 1.2
        for i, s in ((-1, 6.0), (1 if w == 3 else 0, 5.4)):
            T.dot(x + i, foot, HILL, s)


def wires(T, art):
    """Two strands from post to post, one farther off; each hangs a little and ends at the edge of the stone."""
    F = FENCE[art]
    for k, ((x0, f0, h0, w0), (x1, f1, h1, w1)) in enumerate(zip(F, F[1:])):
        right = x1 > x0
        for n, part in enumerate((.8, .42) if h0 > 5 else (.7,) if h0 > 3 else ()):
            up = part > .5
            a = x0 + (w0 if right else -1) + up * leans(k, h0), f0 - round(h0 * part)
            b = x1 + (-1 if right else w1) + up * leans(k + 1, h1), f1 - round(h1 * part)
            m = max(abs(b[0] - a[0]), 1)
            for i in range(m + 1):
                t = i / m
                T.dot(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 4 * t * (1 - t) * (1.6 if h0 > 5 else .5), HILL, (2.2, 3.0)[n] if h0 > 5 else 3.2)


def fence(T, art, p):
    for k, f in reversed(list(enumerate(FENCE[art]))):
        post(T, k, *f, push=0 if k else at_pose(WOBBLE, p))


# ---- the cows, seen from the side, facing left. Heads are laid over the front corner of the trunk
def hide(ramp, b, black=False):
    white = 'ks_lastsnow'
    c = dict(b=(ramp, b), B=(ramp, b + 2.4), d=(ramp, b - 1.2), t=(ramp, b - 1.8), r=(ramp, b - 1.4), n=(ramp, b - 1.1), l=(ramp, b - .6), L=(ramp, b - 2.0), h=('ks_hair', .6), H=('ks_hair', .3),
             w=(white, 8.2), W=(white, 6.0), e=('ks_calfred', 1.6), E=('ks_calfred', 2.4), m=('ks_skinlight', 3.6), T=(ramp, b - 2.0))
    if black:
        c.update(e=('ks_hair', .6), B=(ramp, b + 1.9), L=(ramp, 0), l=(ramp, 2.6), d=(ramp, .3), t=(ramp, 3.2), T=(ramp, 2.6), r=(ramp, .8), n=(ramp, b + 1.2))
    return c


RED, BLACK = hide('ks_calfred', 3.6), hide('ks_hair', 1.0, True)
#      a trunk: long level back, deep chest, dark belly line; the tail hangs behind it
TRUNK = {'first': ['.BBBBBB', 'bbbbbbb', 'bbbbbbb', 'dbbbbbb', 'dddddbb'], 'near': ['BBBBBB', 'bbbbbb', 'bbbbbb', 'dddddb']}
#      head sprites: rows, and where their first pixel lies from the trunk's upper left corner. The first four are the first cow's, with the neck down to her shoulder
HEAD = {'rub': (['..ww.r.', 'mwEEwn.', 'mwwwnnn', '....nnn', '.....nn', '.....nn'], -5, -3), 'push': (['..ww.r.', 'mwEEwn.', 'mwwwnnn', '....nnn', '.....nn', '.....nn'], -5, -2),
        'bliss': (['mwww.r.', 'mwEEwn.', '..wwnnn', '....nnn', '.....nn', '.....nn'], -5, -3),
        'wake': (['..wwr.', 'mwewn.', 'mwwnnn', '...nnn'], -4, -3), 'raise': (['.wwr..', 'wewnn.', 'mmwnnn', '...nnn'], -3, -3),
        'low': (['...r', '.wwn', 'wewn', 'mmw.'], -2, -1), 'level': (['.wwr', 'wewn', 'mmwn', '..nn'], -2, -1), 'up': (['.wwr', 'wewn', 'mmnn', '.nnn'], -1, -2),
        'gaze': (['mwwr', 'mewn', '.wnn', '..nn'], -2, -2)}


class Cow:
    """One of the five: its build, its coat, the left column of its trunk at rest, the row of its hooves, the rows of its legs, and the legs as columns of the trunk (near fore, far fore, near hind, far hind)."""

    def __init__(self, build, coat, x, foot, long, legs):
        self.build, self.coat, self.x, self.foot, self.long, self.legs = build, coat, x, foot, long, legs

    def leg(self, T, k, shift, dx, lifted=False):
        """A straight leg, hoof and all, that stands on the grass and ends under the trunk; or as many pixels with the hoof lifted forward."""
        c = self.legs[k] + shift
        if not 0 <= c - dx < len(TRUNK[self.build][0]):
            raise ValueError(f'leg {k} does not reach the trunk')
        for j in range(self.long):
            T.dot(self.x + c - (lifted and j == 0), self.foot - j + (lifted and j == 0) * -1, *self.coat[('hH' if j == 0 else 'lL')[k % 2]])

    def draw(self, T, dx, shifts, head, tail=0, stamp=0):
        rows, coat, x = TRUNK[self.build], self.coat, self.x + dx
        n, top = len(rows[0]), self.foot - self.long + 1 - len(rows)
        T.lift(box(x, self.foot, x + n - 1, self.foot + 1), -1.0)
        for k in (1, 3, 0, 2):                                                  # the far legs first
            self.leg(T, k, shifts[k], dx, stamp and k == 0)
        T.sprite(rows, x, top + len(rows) - 1, coat)
        hair = [(n + (tail > 0 and j >= 3 - tail), j) for j in range(len(rows) + 1 - tail)]          # it hangs behind the body and swings away from it
        for i, j in hair:
            T.dot(x + i, top + j, *coat['T' if (i, j) == hair[-1] else 't'])
        face, i, j = HEAD[head]
        T.sprite(face, x + i, top + j + len(face) - 1, coat)


LEGS = 0, 2, 5, 4
QUEUE = (Cow('first', RED, 6, 61, 4, (1, 2, 5, 6)), Cow('near', BLACK, 19, 61, 3, LEGS), Cow('near', RED, 31, 60, 3, LEGS), Cow('near', BLACK, 43, 58, 3, LEGS), Cow('near', RED, 55, 56, 3, LEGS))


def herd(T, p, only=None):
    """All five, or only one of them."""
    if only in (None, 0):
        QUEUE[0].draw(T, *(at_pose(FIRST, p) if STOPS <= p < AGAIN else (0, HOME, RUB[p // 2 % 4])))
    for k, c in enumerate(QUEUE[1:]):
        dx, shifts = ((0, HOME), (-1, (-1, 0, -2, 0)), (-2, (-2, -2, -2, -2)), (-1, (-1, -1, -1, -1)))[at_pose(STEP[k], p)]
        if only in (None, k + 1):
            c.draw(T, dx, shifts, at_pose(LOOKS[k], p), at_pose(SWISH[k], p), k == 0 and at_pose(STAMP, p))


def apart(p):
    """The clear columns between each cow and the next at pose p."""
    ends = []
    for only in range(5):
        T = Tones()
        herd(T, p, only)
        x = np.nonzero((T.step >= 0).any(0))[0]
        ends.append((x.min(), x.max()))
    return [int(b[0] - a[1] - 1) for a, b in zip(ends, ends[1:])]


def scene(p, art):
    T = Tones()
    land(T, art)
    wires(T, art)
    fence(T, art, p)
    herd(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the good post')


if __name__ == '__main__':
    if min(min(apart(p)) for p in range(BEATS)) < 3:
        raise ValueError('two cows stand too close')
    skies = {'the evening sky': [(y, pk.shade(SKY, s)) for y, s in ((0, .1), (12, .3), (24, .7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
